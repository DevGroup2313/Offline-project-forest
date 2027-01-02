THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
NO LICENCE IS GRANTED. See LICENCE.txt.

# The Offline Project: its apps for every device

**Made on 28 December 2026.** The owner's words: "The whole point of this was to also download its ready-made apps directly
from GitHub onto all of my devices." Each app below carries the site exactly as this repository publishes it, the hall and
the five apps it carries (Carpe Diem 1123, its committee demo; The Forge 677, its committee demo; Ingenium 9.19, its committee
demo; Inkwell 7.57; Clavis 224, its committee demo), and opens with no connection. What you make in them stays on your device.

| Device | File on the Releases page | How it is installed |
|---|---|---|
| Mac (Intel and Apple silicon) | The-Offline-Project-Mac.zip | unzip, drag The Offline Project to Applications; the first time, right-click it, Open, Open |
| Windows | The-Offline-Project-Windows-Setup.exe | run it; no administrator password |
| iPhone and iPad | TheOfflineProject.ipa | with Sideloadly and your Apple ID, over the cable |
| Fire tablet and Android | the-offline-project.apk | open it from Downloads, Install |

## The Author Studio (build 3, 30 December 2026)

Her words: "It is supposed to be downloadable from GitHub with the ready-made apps and have the Author Studio fully built-in ...
I am supposed to be able to freely edit and make changes inside of the app and have full authorship and control of the entire app
and the edit and create different versions and editions of the app for different audiences and so forth."

The apps are the owner's own copies, so each carries the Offline Project's own Author Studio (`studio/op_studio.js` and
`studio/op_studio.css`, laid into the hall by `pack_site.py` with the author's switch on); the website stays as readers see it.
Author, in the top bar beside the language and the light, opens it at the right with the page live beside it (on a phone, below).
Since build 4, her words: "I can't just directly click on a surface and make edits like the original preview did": while it is
open the page itself is the editor. A click on any words writes in them where they are, the caret where the click fell; the change is
kept when the click goes elsewhere (Escape leaves the words as they were); a click on a card, a picture or a section chooses it. In
an app's room it opens on that room's fields and words. What the studio holds:

- **The page**: choose any part of the page and rewrite its words on the page itself (bold, italic), change where a link leads or a
  picture, hide a part in this version (gone for readers, faded while editing), move it, delete it, or add a paragraph, a heading, a
  quotation, a picture with its Night picture, a divider or a footnote after it;
- **Rooms**: which apps a version shows and in what order; each app's name, line, about, Try this, where it runs and date, in
  English and French; the screen and the edition it opens on, and whether only that edition shows; the editions' names; every
  word of the rooms and the bar;
- **Look**: the colours by Day and by Night, the type, the depth, the size, the space and the corners; the page's title,
  description and loading line;
- **Versions**: the main version and any number of others (for a committee, for the public), each with its own changes;
- **Change log**: every change, newest first, each undone on its own;
- **Publish**: a version's changes saved as a file (by the Mac and Windows apps' Save dialog, the iPhone's and Fire tablet's save
  sheet) and brought back in; a copy of the page as readers will see it. `studio/bake_steps.py CHANGES.json .` lays a saved
  version into the website's hall, so that every reader sees it.

Every change is kept on the device as it is made, as a step laid over the page as built (the hall's own layer), so a later build
keeps it. `studio/t_studio.js` checks it (21 checks).

## The parts as tabs (build 4, 30 December 2026)

Her words: "I also don't like how the Offline Project is just a long page that I have to tediously continously scroll through with
no end"; and of a side bar tried first: "I want the previous design restored please but fix the long page scrolling and give them
tabs or different structure and layout that avoids that." The hall keeps its own design; the names in its top bar (and the
references, now the last) are tabs, each opening its part alone, each part ending with the way before and after (`tabs/`, laid in
by `pack_site.py`; `tabs/t_tabs.js`, 12 checks). Where the bar is too narrow for them, they stand on its second row.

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
