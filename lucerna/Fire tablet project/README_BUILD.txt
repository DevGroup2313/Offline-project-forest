LUCERNA  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved. NO LICENCE IS GRANTED.

Lucerna for Fire tablet and Android
=====================================

INSTALL. On the tablet, open the Releases page of this repository ("lucerna-apk"), tap lucerna.apk, then open it
from Downloads and press Install. The first time, the tablet asks to allow installs from the browser (Silk): allow
it. Each new build installs over the old one and keeps your library.

UNINSTALL. Hold the seal on the home screen, then Uninstall (or Settings, Apps & Notifications, Lucerna, Uninstall).

EN FRANÇAIS. Sur la tablette, téléchargez lucerna.apk depuis la page Releases, ouvrez-le depuis Téléchargements et
appuyez sur Installer. Pour désinstaller : maintenez le sceau appuyé, puis Désinstaller.

HOW IT IS MADE. A web view holds the page the app carries (app/src/main/assets/lucerna.html), served from the app at
https://appassets.androidplatform.net, so the library persists on the tablet. GitHub builds it with Gradle 8.7
(.github/workflows/lucerna-apk.yml). The app is signed with app/app.keystore, the same key every time, so updates
install over each other.
