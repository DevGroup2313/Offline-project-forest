LUCERNA  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED. See LICENCE.txt.

# Lucerna for Windows

**Install.** Download Lucerna-<build>-Windows-Setup.exe from the Releases page ("lucerna-windows") and run it.
It installs for you alone, with no administrator password, adds Lucerna to the Start menu (and to the Desktop if you
tick it). If Windows SmartScreen says it protected your PC: More info, Run anyway (it is not signed by Microsoft).

**Uninstall.** Settings, Apps, Lucerna, Uninstall. Your library stays in %LOCALAPPDATA%\Lucerna until you delete
that folder too; a copy of it is made before every install, in %LOCALAPPDATA%\Lucerna\backups.

**Installer en français.** Téléchargez Lucerna-<build>-Windows-Setup.exe et lancez-le : l'installation se
fait pour vous seul, sans mot de passe administrateur. Pour désinstaller : Paramètres, Applications, Lucerna, Désinstaller.

**The single program.** Lucerna-Windows.zip holds Lucerna.exe, which opens from anywhere you put it.

**How it is made.** lucerna_app.py opens lucerna.html (the whole app) in a native window (Edge WebView2), served from this
PC only at 127.0.0.1:42071. GitHub builds it (.github/workflows/lucerna-windows.yml), installs it, opens it,
uninstalls it, checks the library folder was untouched, and publishes it.
