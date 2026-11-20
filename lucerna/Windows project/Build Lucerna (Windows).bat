@echo off
rem LUCERNA  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED.
rem Builds Lucerna.exe on this PC (GitHub builds it too, with its installer, and puts both on the Releases page).
cd /d "%~dp0"
py -m pip install --quiet --upgrade pip pyinstaller pywebview pythonnet || goto :fail
py -m PyInstaller --noconfirm --clean lucerna.spec > build_log.txt 2>&1 || goto :fail
echo Lucerna.exe is in the dist folder.
pause
exit /b 0
:fail
echo The build did not finish. See build_log.txt.
pause
exit /b 1
