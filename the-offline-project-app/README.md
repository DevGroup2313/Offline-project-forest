THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
NO LICENCE IS GRANTED. See LICENCE.txt.

# The Offline Project: its apps for every device

**Made on 28 December 2026.** The owner's words: "The whole point of this was to also download its ready-made apps directly
from GitHub onto all of my devices." Each app below carries the site exactly as this repository publishes it, the hall and
the five apps it carries (Carpe Diem 1093, its Public sample; The Forge 673, its demonstration; Ingenium 8.94, its demo
edition; Inkwell 7.56; Clavis 214), and opens with no connection. What you make in them stays on your device.

| Device | File on the Releases page | How it is installed |
|---|---|---|
| Mac (Intel and Apple silicon) | The-Offline-Project-Mac.zip | unzip, drag The Offline Project to Applications; the first time, right-click it, Open, Open |
| Windows | The-Offline-Project-Windows-Setup.exe | run it; no administrator password |
| iPhone and iPad | TheOfflineProject.ipa | with Sideloadly and your Apple ID, over the cable |
| Fire tablet and Android | the-offline-project.apk | open it from Downloads, Install |

## How each is made

GitHub builds every app from this repository alone (`.github/workflows/offline-project-*.yml`), whenever the site or this
kit changes on the work branch, and puts it on the Releases page under a name that never changes, so a link to it always
gives the newest build.

- `pack_site.py` packs the site into an app: the hall, its manifest, `assets/` and `apps/`, with the hall's own type kept in
  `fonts/` (Cinzel, Cormorant and Gelasio, SIL Open Font Licence, `fonts/OFL.txt`) in place of Google's fonts. The website's
  offline keeper (`sw.js`) is left out: an app keeps its own files.
- `desktop/`: the Mac and Windows app, one Python program (`offline_app.py`) that shows the site in the system's own web
  view, served from the computer itself at the app's own address (127.0.0.1:42093). The window opens again at the size and
  place it had. On a Mac the Dock shows the shield by Day or by Night, as the computer is set. `mac.spec` and
  `windows.spec` are the PyInstaller recipes; `windows.iss` is the Windows installer.
- `fire/`: the Fire tablet and Android app, one web view serving the site from inside the app at a fixed secure address.
  The window behind the hall takes the hall's Day or Night ground with the tablet, and the hall's Auto look follows it.
- `iphone-ipad/`: the iPhone and iPad app (the Xcode project from this repository's Lucerna kit, renamed), serving the site
  from inside the app at its own address (offline-project://hall/). Its icon has a Day look and a Night look.
- `icons/`: the shield of the master seal, drawn from the hall's own crest, by Day and by Night.

The kit began as this repository's own Lucerna kit (commit 4696109, November 2026). It reads nothing of another app.

## The Fire tablet's key

Android installs a new APK over an old one only when both carry the same signing key, and no key is kept in this public
repository. Until the secrets OFFLINE_PROJECT_KEYSTORE_B64 and OFFLINE_PROJECT_KEYSTORE_PASSWORD are set, each build is
signed with a test key made for it alone, and its release says so: remove the earlier build before installing a later one.
