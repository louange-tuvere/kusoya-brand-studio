#!/usr/bin/env bash
# One-time setup for the KUSOYA Brand Studio build kit.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
PIP="pip install -q"
python3 -c "import sys" && { $PIP playwright python-pptx cairosvg pillow pypdf lxml 2>/dev/null || $PIP --break-system-packages playwright python-pptx cairosvg pillow pypdf lxml; }
python3 -c "from playwright.sync_api import sync_playwright as p; b=p().start().chromium.launch(); b.close()" 2>/dev/null || python3 -m playwright install chromium
python3 -c "import sys; sys.path.insert(0, '$HERE'); import kusoya; kusoya.install_fonts()" 2>/dev/null || true
command -v pdftoppm >/dev/null || echo "Note: install poppler-utils (pdftoppm) for previews."
command -v soffice >/dev/null || echo "Note: install LibreOffice (soffice) to preview PPTX/DOCX output."
echo "KUSOYA Brand Studio kit ready."
