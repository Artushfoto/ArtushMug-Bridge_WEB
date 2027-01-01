@echo off
chcp 65001 >nul
title ArtushMug Bridge - Lokalni nahled webu

set "PY_EXE=Q:\ARTUSH SW projekty\Python\python\python.exe"
if not exist "%PY_EXE%" set "PY_EXE=python"

"%PY_EXE%" "%~dp0preview_server.py"
if errorlevel 1 (
    echo.
    echo Chyba pri spousteni preview serveru.
    pause
)
