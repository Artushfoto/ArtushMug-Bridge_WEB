import http.server
import re
import socket
import socketserver
import threading
import time
import urllib.parse
import webbrowser
from pathlib import Path
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_PORT = 4000

md_engine = MarkdownIt("commonmark", {"html": True, "linkify": False, "typographer": False})
md_engine.enable("table")
md_engine.enable("strikethrough")


def strip_front_matter(text: str):
    meta = {}
    if text.startswith("---"):
        m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
        if m:
            for line in m.group(1).splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip().strip('"').strip("'")
            text = text[m.end():]
    return meta, text


def slugify(text: str) -> str:
    clean = re.sub(r"<[^>]+>", "", text).lower().strip()
    clean = re.sub(r"[^\w\s-]", "", clean)
    return re.sub(r"\s+", "-", clean)


def add_heading_ids(html: str) -> str:
    def repl(m):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        if "id=" in attrs:
            return m.group(0)
        return f'<{tag}{attrs} id="{slugify(inner)}">{inner}</{tag}>'
    return re.sub(r"<(h[1-6])([^>]*)>(.*?)</\1>", repl, html, flags=re.S)


def render_style_css() -> bytes:
    scss_path = ROOT / "style.scss"
    raw = scss_path.read_text(encoding="utf-8", errors="replace") if scss_path.exists() else ""
    _, body = strip_front_matter(raw)
    body = re.sub(r'@import\s+"jekyll-theme-primer";', "", body)
    lines = []
    for line in body.splitlines():
        if line.lstrip().startswith("//"):
            continue
        lines.append(re.sub(r"(?<!:)//.*$", "", line))
    custom_css = "\n".join(lines)
    base_css = """
@import url("https://cdnjs.cloudflare.com/ajax/libs/github-markdown-css/5.5.1/github-markdown.min.css");
body { margin: 0; background-color: #ffffff; color: #24292f; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif; }
.container-lg { max-width: 1012px; margin: 0 auto; padding: 32px 16px; box-sizing: border-box; }
@media (prefers-color-scheme: dark) {
  body { background-color: #0d1117; color: #c9d1d9; }
}
"""
    return (base_css + "\n" + custom_css).encode("utf-8")


HTML_BLOCK_TAGS = (
    "div", "table", "style", "script", "details", "blockquote",
    "iframe", "section", "article", "nav", "header", "footer", "form", "ul", "ol", "figure",
)
_OPEN_TAG_RE = re.compile(r"<(" + "|".join(HTML_BLOCK_TAGS) + r")\b[^>]*(?<!/)>", re.I)
_CLOSE_TAG_RE = re.compile(r"</(" + "|".join(HTML_BLOCK_TAGS) + r")\s*>", re.I)


def normalize_html_blocks_for_commonmark(md_text: str) -> str:
    """Keep multi-line HTML blocks intact (matching Jekyll/Kramdown behavior)."""
    out = []
    depth = 0
    in_fence = False
    for line in md_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue

        opens = len(_OPEN_TAG_RE.findall(line))
        closes = len(_CLOSE_TAG_RE.findall(line))

        if depth > 0:
            if stripped == "":
                continue
            out.append(line.lstrip())
        else:
            out.append(line)

        depth = max(0, depth + opens - closes)
    return "\n".join(out)


def render_md_page(md_path: Path) -> bytes:
    raw = md_path.read_text(encoding="utf-8", errors="replace")
    meta, body = strip_front_matter(raw)
    title = meta.get("title", "ArtushMug Bridge")
    prepared = normalize_html_blocks_for_commonmark(body)
    html_content = add_heading_ids(md_engine.render(prepared))

    rel_name = md_path.relative_to(ROOT).as_posix()
    page_html = f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{title} (Local Preview)</title>
    <link rel="shortcut icon" type="image/x-icon" href="/favicon.ico">
    <link rel="stylesheet" href="/style.css">
  </head>
  <body>
    <nav class="av-topnav" aria-label="Primary navigation">
      <div class="av-topnav-inner">
        <a href="/" class="av-brand">ArtushMug Bridge</a>
        <div class="av-nav-links">
          <a href="#1-key-features--capabilities">Features</a>
          <a href="#how-to-get-a-smugmug-api-key--secret">API Key</a>
          <a href="#2-installation--smugmug-oauth-setup">Setup</a>
          <a href="#3-sync-modes--status-reference">Sync Modes</a>
          <a href="#5-recommended-synchronization-workflow">Workflow</a>
        </div>
        <div class="av-nav-cta">
          <a href="https://software.artushfoto.eu" target="_blank" rel="noopener noreferrer" class="av-nav-btn av-nav-btn-hub">All Tools</a>
          <a href="https://vision.artushfoto.eu" target="_blank" rel="noopener noreferrer" class="av-nav-btn av-nav-btn-dl">ArtushVision AI</a>
        </div>
      </div>
    </nav>
    <div style="background:#f6f8fa;color:#57606a;font-size:11px;padding:4px 14px;text-align:center;border-bottom:1px solid #d0d7de;font-family:sans-serif;">
      LOCAL PREVIEW &mdash; <strong>{rel_name}</strong>
    </div>
    <div class="container-lg px-3 my-5 markdown-body">
      {html_content}
    </div>
    <script src="https://cdn.jsdelivr.net/npm/anchor-js/anchor.min.js"></script>
    <script>
      document.addEventListener("DOMContentLoaded", function() {{
        if (window.anchors) {{
          anchors.options = {{ placement: 'left', icon: '#' }};
          anchors.add('.markdown-body h2, .markdown-body h3');
        }}
      }});
    </script>
  </body>
</html>
"""
    return page_html.encode("utf-8")


class JekyllPreviewHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def _send_bytes(self, data: bytes, content_type: str):
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        parsed = urllib.parse.urlsplit(self.path)
        clean_path = urllib.parse.unquote(parsed.path)

        if clean_path == "/style.css":
            self._send_bytes(render_style_css(), "text/css; charset=utf-8")
            return

        rel = clean_path.lstrip("/")
        if rel == "" or rel == "index.html":
            md_candidate = ROOT / "index.md"
        elif rel.endswith(".html"):
            md_candidate = ROOT / (rel[:-5] + ".md")
        elif rel.endswith(".md"):
            md_candidate = ROOT / rel
        else:
            md_candidate = None

        if md_candidate and md_candidate.is_file():
            self._send_bytes(render_md_page(md_candidate), "text/html; charset=utf-8")
            return

        super().do_GET()

    def log_message(self, format, *args):
        pass


class ReusableTCPServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True


def find_free_port(start_port: int) -> int:
    for port in range(start_port, start_port + 20):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
    return start_port


if __name__ == "__main__":
    port = find_free_port(DEFAULT_PORT)
    url = f"http://localhost:{port}/"
    print("=" * 60)
    print(" ArtushMug Bridge - Lokalni nahled webu")
    print(f" Slozka webu : {ROOT}")
    print(f" Adresa      : {url}")
    print(" Pro ukonceni stiskni Ctrl+C nebo zavri toto okno.")
    print("=" * 60, flush=True)

    threading.Thread(
        target=lambda: (time.sleep(0.8), webbrowser.open(url)),
        daemon=True,
    ).start()

    try:
        with ReusableTCPServer(("127.0.0.1", port), JekyllPreviewHandler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServer ukoncen.")
