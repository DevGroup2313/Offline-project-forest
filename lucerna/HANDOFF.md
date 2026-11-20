# Lucerna: handoff for the next session

Paste the block below into a new Claude Code session to carry on exactly where this one stopped. It is updated at
every shipped stage.

```text
Continue building my search engine app (working name "Lucerna") for The Offline Project.

REPOSITORIES
- Work in DevGroup2313/Offline-project-forest, branch claude/offline-search-engine-scholarly-32qvhe, folder lucerna/.
  Commit and push to that branch only. Ship in verifiable stages: after each stage, commit, push, and give me a short
  release note plus an updated handoff prompt in the chat (and update lucerna/HANDOFF.md).
- Reference (clone read-only): DevGroup2313/Ingenium-Mac-Mini (source/build/thoughts = the shared thoughts panel,
  quiet screen and support module; source/offline_project/french = the family's French toolkit; master_demo = the
  website builder), DevGroup2313/Carpe-Diem-Gift, DevGroup2313/Forge-Mac, DevGroup2313/Inkwell-Mac-Mini. The website
  repo itself holds apps/carpe-diem.html and apps/inkwell.html to study the family's look and French.

WHAT I WANT
- My own alternative to Google with no AI at all, in the same family as Carpe Diem, The Forge, Ingenium and Inkwell
  (design, graphics, AuDHD accessibility), working offline with online access for searches, with its own Scholarly mode,
  at the same level of quality as my other apps.
- Fully translated to French and Haitian Creole, done the way Carpe Diem's French was done and verified so nothing is
  left untranslated or wrong (my parents are native French speakers).
- I disliked the first seal (a lantern) and its forest-green colours ("super basic compared to the rest of my other
  apps"), and asked for new name and seal choices. No green. The seals must match the richness of Carpe Diem's.
- I want a REAL app like my other apps: the Python wrap (pywebview), its icon on my devices, installed and
  uninstalled as an app on all my devices (Mac, Windows, Fire tablet, iPhone/iPad), not an HTML file.

STATE (see lucerna/README.md and the stage list below)
- Stage 1 shipped: the working app (provisional name, seal and colours), smoke test 73/73 passing
  (tests/t_smoke.js, every outside answer mocked by tests/mock.js), index.html works by double-click (vendor data
  embedded, gzip+base64, unpacked by LV.res in src/core.js).
- Stage 2 shipped: six choices of name + seal + colours in lucerna/concepts/ (index.html, concepts.png), drawn by
  lucerna/tools/seal_engine.py (lit SVG: carved Cinzel Black letters, enamel rim, bevelled gold) with
  emblems.py/emblems2.py, from tools/make_concepts.py. WAITING FOR MY CHOICE (a number, or a mix).
- Stage 2b shipped (first CI runs to check): lucerna/app.json (name, ids, data folder, port 42071, build) +
  lucerna/platforms/ (templates from Carpe-Diem-Gift and the-forge-ios) -> python3 lucerna/tools/make_apps.py writes
  "lucerna/Mac project", "lucerna/Windows project", "lucerna/Fire tablet project", "lucerna/iphone-ipad" and
  .github/workflows/lucerna-{mac,windows,apk,ios}.yml. Each workflow builds, opens/tests and publishes to Releases
  (tags lucerna-mac, lucerna-windows, lucerna-apk, lucerna-ios). Rename = edit app.json + icons/seal-1024.png, rerun.
- Next: Stage 3 (French + Haitian Creole, Carpe Diem's way:
  English at the call site, dictionaries keyed by the English line, number/plural patterns, a translation layer for the
  shared English-only panels, a Playwright harvest that fails on any English left in FR/HT, a review sheet for native
  speakers), Stage 4 (apply my chosen identity), Stage 5 (devices, polish, a link from the website's hall).

HOW IT IS BUILT AND TESTED
- Sources in lucerna/src (core, answers, web, scholar, offline, search, ui, ui2, support, app, lucerna.css, sw.js).
- python3 -I lucerna/tools/build.py  -> lucerna/index.html (one file) and lucerna/sw.js
- python3 lucerna/tools/make_apps.py -> the four app projects and their workflows (run after build.py)
- python3 -m http.server 8150 (in the repo folder), then
  node lucerna/tests/t_smoke.js http://127.0.0.1:8150/lucerna/index.html OUT_DIR
- Seal: lucerna/tools/make_seal.py; icons: node lucerna/tools/make_icons.js.

THE FAMILY'S CONVENTIONS (keep them)
- "© 2026 Yannie D. Forest. All rights reserved." and "Designed and built by Yannie D. Forest"; show only the build
  number, no build dates. Copyright header with NO LICENCE IS GRANTED in READMEs.
- No endless scrolling; settings in rooms with a plain line saying what each holds, a tip under every choice, a
  "find a setting" box and a "show every setting" key; a Refresh key; dropdowns legible in dark mode; fits an iPhone
  screen; raised keys (Depth: Raised/Flat); Day/Dusk/Night/Auto; the 💭 thoughts panel and the quiet screen carried whole.
```

## Stages

| Stage | What | State |
| --- | --- | --- |
| 1 | The working app, smoke-tested, works by double-click | shipped |
| 2 | New name, seal and colour choices | shipped, waiting for the owner's choice |
| 2b | Real installable apps: Mac, Windows, Fire tablet, iPhone/iPad | shipped; first builds running on GitHub |
| 3 | French and Haitian Creole, verified | to do |
| 4 | Apply the chosen name, seal and colours | waits for the owner's choice |
| 5 | Devices, polish, the website's hall | to do |
