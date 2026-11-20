#!/bin/bash
# LUCERNA  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED.
# Builds Lucerna.app on this Mac (GitHub builds it too, and puts it on the Releases page). Needs Python 3.
cd "$(dirname "$0")" || exit 1
echo "Building Lucerna for this Mac..."
python3 -m venv .buildenv && . .buildenv/bin/activate || { echo "Python 3 is needed: https://www.python.org/downloads/"; exit 1; }
python -m pip install --quiet --upgrade pip pyinstaller pywebview || exit 1
python -m PyInstaller --noconfirm --clean lucerna.spec > build_log.txt 2>&1 || { tail -n 15 build_log.txt; exit 1; }
cp -R "dist/Lucerna.app" "$HOME/Desktop/" && echo "Lucerna.app is on your Desktop. Drag it to Applications."
