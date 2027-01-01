# The Offline Project's editions

Every build of The Offline Project is made into every edition below, in the same session (the working rule "Every edition follows every build", CLAUDE.md). The release that makes a build writes each row's new build here. A row marked behind or waiting is not done.

| Edition | Where it lives | Devices | Build | Made by | Checked by |
| --- | --- | --- | --- | --- | --- |
| The apps | Releases `the-offline-project-mac`, `-windows`, `-ios`, `-fire` | Mac, Windows, iPhone and iPad, Fire | build 14 (1 January 2027) | `the-offline-project-app/pack_site.py`, then the four builds | `tabs/t_tabs.js`, `studio/t_studio.js` |
| The website | branch `claude/magical-darwin-ppq4pn` (theofflineproject.ink) | web | its files at build 14 (1 January 2027); waiting: not online. Seen on 1 January 2027: GitHub Pages serves nothing for this repository (its github.io address answers 404), and theofflineproject.ink points to another web host, which shows that host's own default page over http and a certificate for another name over https. It waits for the owner to put it online as README.md says (Settings, Pages, then the domain's DNS) | the same `index.html` | `tabs/t_tabs.js`; once online, the site's own address |
| The demonstrations it carries | `apps/` and `without-inkwell/apps/`: each app's committee demo where it has one: Carpe Diem's (no access code), The Forge's (FG-4DU782), Ingenium's (IN-YMBQY5) and Clavis's (CV-JSZVXD); Inkwell; each with the hall's shim (`op-shim`, written as Ingenium's `build_master_demo.py` writes it). And `clavis/`: Clavis's own website, written by Clavis's `tools/make_apps.py` | (inside) | Carpe Diem 1123, The Forge 677, Ingenium 9.16, Clavis 224 (its committee demo in apps; the full Clavis in `clavis/`), Inkwell 7.57 (build 14, 1 January 2027) | copied in as their own step, each with its shim | `tabs/t_tabs.js` |
| Offline-pro | an older iPhone shell, not built | — | — | — | — |
