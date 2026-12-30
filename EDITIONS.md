# The Offline Project's editions

Every build of The Offline Project is made into every edition below, in the same session (the working rule "Every edition follows every build", CLAUDE.md). The release that makes a build writes each row's new build here. A row marked behind or waiting is not done.

| Edition | Where it lives | Devices | Build | Made by | Checked by |
| --- | --- | --- | --- | --- | --- |
| The apps | Releases `the-offline-project-mac`, `-windows`, `-ios`, `-fire` | Mac, Windows, iPhone and iPad, Fire | build 5 (30 December 2026) | `the-offline-project-app/pack_site.py`, then the four builds | `tabs/t_tabs.js`, `studio/t_studio.js` |
| The website | branch `claude/magical-darwin-ppq4pn` (theofflineproject.ink) | web | build 5 (30 December 2026) | the same `index.html` | `tabs/t_tabs.js` |
| The demonstrations it carries | `apps/`: Carpe Diem's public sample, Ingenium's demo, Clavis, The Forge's demonstration, Inkwell | (inside) | Carpe Diem 1121, Ingenium 9.11, Clavis 221 (build 5, 30 December 2026); The Forge 674 and Inkwell behind | each app's own edition, copied in as its own step | the build's tests |
| Offline-pro | an older iPhone shell, not built | — | — | — | — |
