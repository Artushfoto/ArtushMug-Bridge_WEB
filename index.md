---
title: "ArtushMug Bridge – SmugMug Metadata & File Synchronizer"
description: "Synchronize photo and video titles, descriptions, keywords, and missing files both ways between your local PC archive and SmugMug web galleries."
---

# ArtushMug Bridge: Two-Way SmugMug Metadata & File Synchronizer

<div class="hero-brand-bar">
  <a href="https://software.artushfoto.eu">← Back to Artush Software Hub</a>
  <div class="hero-meta-badges">
    <span class="meta-pill">Windows 64-bit</span>
    <span class="meta-pill">Photos &amp; Videos</span>
    <span class="meta-pill meta-pill-green">100% Local &amp; Free Utility</span>
  </div>
</div>

**Keep your local photo archive and your online SmugMug galleries perfectly in sync — without re-uploading original files or losing updated keywords.**

Photographers who maintain both a local archive (tagged in **ArtushVision AI**, Adobe Lightroom, or Bridge) and online **SmugMug** galleries often end up with mismatched titles, captions, and keywords across the two locations. Editing metadata locally doesn't update SmugMug automatically, and edits made online on SmugMug never flow back to your local files.

**ArtushMug Bridge** solves this by comparing your local folders (via **ExifTool**) against your SmugMug folders and albums (via the official **SmugMug REST API v2**), highlighting every difference clearly, and letting you synchronize metadata or missing files in either direction with a single click.

---

## 1. Key Features & Capabilities

Whether you are updating SEO keywords across thousands of portfolio images or checking which local photos haven't been uploaded to SmugMug yet, ArtushMug Bridge gives you full control.

- **Two-Way Metadata Sync (`PC → Web`, `Web → PC`, or `Both Sides`):** Synchronize **Titles**, **Descriptions**, and **Keywords** directly between local files (EXIF/IPTC/XMP via ExifTool) and SmugMug without re-uploading original media.
- **Two-Way Missing File Sync:** Automatically detects files missing on SmugMug or missing on your PC. Upload missing files to SmugMug, download missing ones back to your drive (including metadata), or run a full two-way file sync.
- **Full Photo & Video Support:** Supports images (`.jpg`, `.jpeg`, `.png`) as well as videos (`.mp4`, `.mov`, `.m4v`, `.avi`, `.mkv`, `.wmv`, `.mpg`, `.mpeg`, `.mts`) with ExifTool and FFmpeg integration.
- **Smart Folder Matching & Manual Pairing:** Recursively compares local folders against SmugMug album trees. When folder names differ between PC and SmugMug, an interactive pairing dialog lets you link them manually and remember the mapping for future sessions.
- **Side-by-Side Detail View & Inline Editing:** Inspect local vs. web thumbnails side by side, edit Title, Description, and Keywords directly inside the app, view complete EXIF/IPTC/XMP tags, or sync individual items on the spot.
- **Secure OAuth 1.0a Sign-In:** Connects directly to your SmugMug account using the official browser-based OAuth 1.0a PIN flow — your SmugMug password is never entered or stored in the app.
- **Bilingual UI (English / Czech):** Switch instantly between English and Czech right from the top toolbar.

---

## 2. Installation & SmugMug OAuth Setup

ArtushMug Bridge is a standalone Windows desktop application (built with PySide6 / Qt6 and bundled with ExifTool).

### How to Get a SmugMug API Key & Secret

Before signing in for the first time, you need your own personal **SmugMug API Key** and **API Secret** (included free with any active SmugMug account):

1. **Sign in to SmugMug:** Log in to your SmugMug account in your web browser.
2. **Apply for an API Key:** Open the official SmugMug Developer application page:  
   👉 [**https://api.smugmug.com/api/developer/apply**](https://api.smugmug.com/api/developer/apply)
3. **Fill Out the Form Exactly Like This:**

   | Form Field | Recommended Value |
   | :--- | :--- |
   | **Name** | `ArtushMug Bridge Personal` *(or any name you recognize)* |
   | **Type** | **Desktop** *(or Desktop Application)* |
   | **Platform** | **Windows** |
   | **Use** | **Personal** *(non-commercial personal gallery management)* |
   | **Description** | `Personal Windows desktop tool (ArtushMug Bridge) used to synchronize photo & video metadata (titles, descriptions, keywords) and missing files between my local archive and my own SmugMug galleries via SmugMug API v2.` |

   - Check **"I have read and agree to the SmugMug API terms and conditions."** and click **APPLY**.
   - *(If an optional **Callback URL** field appears in your API Key settings later, leave it empty or set it to `oob` — ArtushMug Bridge uses the out-of-band 6-digit PIN flow.)*
4. **Copy Your API Key & API Secret:**
   - Once approved (typically instant or within a short time), open your **SmugMug Account Settings → Privacy / API Keys** (or the confirmation page) and copy both your **API Key** and **API Secret**.
   - Keep your **API Secret** private — do not share it publicly.

### Connecting ArtushMug Bridge to SmugMug

1. **Launch ArtushMug Bridge** on Windows 10 / 11 (64-bit).
2. **Open API Settings:** Click **API Settings** in the top navigation bar and paste your SmugMug **API Key** and **API Secret**.
3. **Authorize via Browser (OAuth 1.0a PIN):** Click **Sign in via Browser (Get PIN)**. Your browser opens the official SmugMug authorization page — approve access and copy the **6-digit PIN**.
4. **Confirm PIN:** Paste the 6-digit PIN back into ArtushMug Bridge and click **Confirm PIN & Authorize**. The top status indicator switches to **● Signed In**.
5. **External Tools (Optional):** ExifTool is detected automatically from the application folder or system `PATH`. You can also configure a custom path to `exiftool.exe` or `ffmpeg.exe` via the gear icon (**Tools Settings**).

<div class="notice-box">
  <strong>Privacy &amp; Security Note:</strong> ArtushMug Bridge runs 100% locally on your Windows PC. Your API credentials and OAuth tokens are encrypted using native <strong>Windows DPAPI</strong> (bound to your Windows user account) in a local file next to the application, and the app communicates exclusively with official SmugMug API endpoints (<code>api.smugmug.com</code> and <code>upload.smugmug.com</code>).
</div>

---

## 3. Sync Modes & Status Reference

After comparing a local folder tree with a SmugMug folder/album tree, every file is labeled with a clear color-coded status:

| Status | Meaning | Available Actions |
| :--- | :--- | :--- |
| <span class="status-pill status-ok">OK</span> | Local and SmugMug metadata (Title, Description, Keywords) match. | Inspect detail / EXIF |
| <span class="status-pill status-diff">DIFF</span> | One or more metadata fields differ between PC and SmugMug. | `PC → Web`, `Web → PC`, or `Both Sides (merge)` |
| <span class="status-pill status-missing">MISSING ON WEB</span> | File exists locally on your PC, but not in the matched SmugMug album. | Upload missing file to SmugMug |
| <span class="status-pill status-missing">MISSING ON PC</span> | File exists on SmugMug, but not in your local PC folder. | Download missing file to PC (with metadata) |

### Metadata Merge Behavior (`Both Sides`)
When using two-way metadata merge on selected items:
- **Keywords** from both PC and SmugMug are merged together so no tags are lost on either side.
- **Empty Title or Description** fields are automatically filled from the other side (local PC value takes priority if both sides differ).

---

## 4. Interface & Controls

ArtushMug Bridge is designed for fast, distraction-free batch work:

- **Dual Folder Panels:** Select a root folder on your PC on the left and browse your SmugMug folder/album tree on the right, with quick buttons to open either location directly in Explorer or your web browser.
- **Smart Filters:** Filter the comparison table by sync status (`All`, `OK`, `Different`, `Missing on Web`, `Missing on PC`) and by media type (`Photo + Video`, `Photos`, `Videos`).
- **Non-Blocking Progress with Pause / Resume:** Long comparisons and batch syncs run in background worker threads with live progress, elapsed time, and ETA — you can pause, resume, or stop at any time.
- **Synchronization Log:** Every operation is recorded in `sync_log.txt` for full traceability, accessible directly from the **Log** button in the top bar.

---

## 5. Recommended Synchronization Workflow

Tag Locally (ArtushVision AI / Lightroom) ➔ Select PC &amp; SmugMug Folders ➔ Compare ➔ Filter &amp; Review Diffs ➔ Sync Metadata or Files.

1. **Prepare Local Metadata:** Generate or refine your titles, captions, and keywords locally in [**ArtushVision AI**](https://vision.artushfoto.eu) or your preferred photo manager.
2. **Select Both Sides:** Choose your local root folder on the left panel and the matching SmugMug folder or album on the right panel.
3. **Run Compare:** Click **Compare (Refresh)**. If any folder names don't match automatically, pair them in the **Unmatched Folders** dialog.
4. **Inspect Differences:** Switch the filter to **Different** or **Missing** to focus only on items that need action. Double-click any row to inspect side-by-side previews and metadata.
5. **Synchronize:** Select the desired items and choose **Sync Metadata** (`PC → Web`, `Web → PC`, or `Both Sides`) or **Sync Files** (`Upload` / `Download`).

---

### Get Started &amp; Related Tools

- [Explore All Artush Travel, Photo &amp; Microstock Tools](https://software.artushfoto.eu)
- [ArtushVision AI – AI Metadata &amp; Microstock Workstation](https://vision.artushfoto.eu)
- [Artush GPX Tracker – Free Android GPS Logger for Photographers](https://gpxtracker.artushfoto.eu)
- [Contact Support (support@artushfoto.eu)](mailto:support@artushfoto.eu?subject=ArtushMug%20Bridge)

---

*ArtushMug Bridge — Built for photographers who want their local archives and SmugMug galleries in perfect harmony.*
