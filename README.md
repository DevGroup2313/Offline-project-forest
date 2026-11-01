THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
NO LICENCE IS GRANTED. No copying, adaptation, redistribution, reverse engineering or commercial use
without the author's written permission. Every distributed copy carries a build marker.

# The Offline Project: the master demonstration, as a website

**Built on 1 November 2026** from Carpe Diem 1080, The Forge 656 (9s88), Ingenium 6.9.2 and Inkwell 7.52.

This repository is the website itself. Its top level is the site of four apps; `without-inkwell/` is the site of three
(Carpe Diem, The Forge and Ingenium). Each opens with the master seal; each of its seals opens that app's live
demonstration in the page. Every app runs on the visitor's own device, and nothing a visitor makes leaves it.

## What each room carries

- **Carpe Diem 1080, the Committee demo.** It is sealed: it opens only with the access code the author gives to each
  committee.
- **The Forge 656, its demonstration.** It carries Carpe Diem's Public sample alone, makes no app and no install
  package, keeps its storage under a name of its own, and carries no signature of the author's.
- **Ingenium 6.9.2, its demo edition.** It has no Lector page, no app of the author's carried inside it, and no Ingenium
  of its own to package.
- **Inkwell 7.52.** Its word lists, citation styles and PDF reader are in `apps/vendor/`.

## To put it online with GitHub Pages

Settings, Pages, Build and deployment: Source "Deploy from a branch"; Branch `claude/magical-darwin-ppq4pn`, folder
`/ (root)`; Save. The address GitHub then shows serves the site of four apps, and the same address with
`without-inkwell/` the site of three. The `.nojekyll` file makes GitHub serve the files exactly as they are.

## Installing it

Opened in a browser, the site installs as an app named The Offline Project (in Chrome or Edge, the install key in the
address bar; on an iPhone or iPad, Share, Add to Home Screen). Once visited, it opens again with no connection: each app
is kept the first time it is opened.

## How it is built

`source/offline_project/master_demo/build_master_demo.py` in DevGroup2313/Ingenium-Mac-Mini, branch
`claude/magical-darwin-ppq4pn`, with `--mode site`; its test is `t_site_656.js` beside it.
