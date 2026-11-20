LUCERNA  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED. See LICENCE.txt.

# Lucerna for Mac

**Install.** Download Lucerna-Mac.zip from the Releases page ("lucerna-mac"), open it, and drag Lucerna.app to
Applications. The first time, right-click Lucerna.app, Open, Open (macOS asks once for any app not notarised by Apple;
MACOS_IF_BLOCKED.txt has the other ways). One app for Intel and Apple silicon Macs.

**Uninstall.** Drag Lucerna.app to the Bin. Your library stays in ~/Library/Application Support/Lucerna until you
delete that folder too.

**Installer en français.** Téléchargez Lucerna-Mac.zip, ouvrez-le et glissez Lucerna.app dans Applications.
La première fois : clic droit sur Lucerna.app, Ouvrir, Ouvrir. Pour le désinstaller, glissez-le dans la Corbeille.

**How it is made.** lucerna_app.py opens lucerna.html (the whole app) in a native window, served from this Mac only at
127.0.0.1:42071, Lucerna's own address. GitHub builds it (.github/workflows/lucerna-mac.yml) with lucerna.spec, opens
it once as Apple silicon and as Intel, and publishes it. "Build Mac App.command" builds it on your own Mac.
