# THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
# NO LICENCE IS GRANTED. See LICENCE.txt.
"""Packs The Offline Project's site into one of its apps (28 December 2026).

The owner's words: "The whole point of this was to also download its ready-made apps directly from GitHub onto all of my
devices." Each app (Mac, Windows, iPhone and iPad, Fire tablet) carries the site exactly as this repository publishes it:
the hall (index.html), its manifest, its pictures and icons (assets/) and the five apps it carries (apps/), so that it opens
with no connection and nothing a visitor makes leaves the device.

Four things differ from the website, and only these:
  1. the hall's own type (Cinzel, Cormorant and Gelasio) travels with the app in fonts/ (each under the SIL Open Font
     Licence, fonts/OFL.txt), so the hall's three links to Google's fonts become one link to fonts/fonts.css;
  2. the website's offline keeper (sw.js) is left out: an app keeps its own files, and a keeper inside an app would only
     store a second copy of every app it opens;
  4. (30 December 2026, build 4) the hall's parts as tabs in its own top bar (tabs/), one part at a time: her words, "I also don't
     like how the Offline Project is just a long page that I have to tediously continously scroll through with no end", and of a
     side bar tried first, "I want the previous design restored please but fix the long page scrolling and give them tabs";
  3. (30 December 2026) the apps are the owner's own copies, so they carry the Offline Project's own Author Studio (studio/):
     the author's switch on, the studio's look and its script laid in at the end of the hall. Her words: "It is supposed to be
     downloadable from GitHub with the ready-made apps and have the Author Studio fully built-in". The website stays as
     readers see it.
Every other file is copied byte for byte; each change is found exactly once, or the pass stops.

usage: pack_site.py REPO_ROOT OUT_DIR
It reads nothing outside this repository, and writes OUT_DIR/app-build.json: the build, the files and the hall's fingerprint."""
import hashlib, json, os, re, shutil, sys

if len(sys.argv) != 3:
    sys.exit(__doc__)
ROOT, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
HERE = os.path.dirname(os.path.abspath(__file__))
info = open(os.path.join(HERE, "BUILD_INFO.txt"), encoding="utf-8").read()
PASS = re.search(r"^Pass:\s*(\d+)", info, re.M).group(1)
DATE = re.search(r"^Build:\s*(\d{4}-\d{2}-\d{2})", info, re.M).group(1)

GOOGLE = ['<link rel="preconnect" href="https://fonts.googleapis.com">\n',
          '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n',
          '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600&family=Cormorant:ital,wght@0,500;'
          '0,600;0,700;1,500&family=Gelasio:ital,wght@0,400;0,700;1,400&display=swap">']
LOCAL = '<link rel="stylesheet" href="fonts/fonts.css">'

hall = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
for g in GOOGLE:
    if hall.count(g) != 1:
        sys.exit("pack_site: the hall's link %r was not found once" % g[:70])
hall = hall.replace(GOOGLE[0], "", 1).replace(GOOGLE[1], "", 1).replace(GOOGLE[2], LOCAL, 1)
if "fonts.googleapis.com" in hall or "fonts.gstatic.com" in hall:
    sys.exit("pack_site: the hall still names Google's fonts")

# the Author Studio, the Offline Project's own: the author's switch on, its look and its script at the end of the hall
AUTHOR_OFF = '"author": false'
if hall.count(AUTHOR_OFF) != 1:
    sys.exit("pack_site: the hall's author switch was not found once")
hall = hall.replace(AUTHOR_OFF, '"author": true', 1)
studio_css = open(os.path.join(HERE, "studio", "op_studio.css"), encoding="utf-8").read()
studio_js = open(os.path.join(HERE, "studio", "op_studio.js"), encoding="utf-8").read()
if "</style" in studio_css or "</script" in studio_js:
    sys.exit("pack_site: the studio holds a closing tag")
if hall.count("</body>") != 1:
    sys.exit("pack_site: the hall's end was not found once")
# the studio reads what the hall holds of the apps, their words and this version through one window the hall's own script opens
HALL_END = "build: BUILD, knock: knock, toast: null\n};"
if hall.count(HALL_END) != 1:
    sys.exit("pack_site: the hall's window for the studio was not found once")
hall = hall.replace(HALL_END, "build: BUILD, knock: knock, toast: null,\n  /* (the Author Studio, in the apps) what the hall holds of the apps, "
                    "their words and this version, read when it is wanted */\n  state: function () { return { apps: APPS, words: W, hidden: HIDDEN_APPS, "
                    "order: SEAL_ORDER, editionOf: EDITION_OF, editionOnly: EDITION_ONLY, meta: META }; } };", 1)
# (the tabs are the hall's own since her approval of 30 December 2026: the website carries them, and so every app; laid in here
# only for a hall from before them)
if 'id="opt-js"' not in hall:
    tabs_css = open(os.path.join(HERE, "tabs", "op_tabs.css"), encoding="utf-8").read()
    tabs_js = open(os.path.join(HERE, "tabs", "op_tabs.js"), encoding="utf-8").read()
    if "</style" in tabs_css or "</script" in tabs_js:
        sys.exit("pack_site: the tabs hold a closing tag")
    hall = hall.replace("</body>", '<style id="opt-css">\n' + tabs_css + '</style>\n<script id="opt-js">\n' + tabs_js + "</script>\n</body>", 1)
hall = hall.replace("</body>", '<style id="ops-css">\n' + studio_css + '</style>\n<script id="ops-js">\n' + studio_js + "</script>\n</body>", 1)

# the five apps the hall opens, and the parts The Forge's demonstration joins as it opens
forge = open(os.path.join(ROOT, "apps", "the-forge.html"), encoding="utf-8").read()
parts = sorted(set(re.findall(r"the-forge\.part(\d+)\.js", forge + hall)), key=int)
need = ["apps/carpe-diem.html", "apps/clavis.html", "apps/ingenium.html", "apps/inkwell.html", "apps/the-forge.html"]
need += ["apps/the-forge.part%s.js" % n for n in parts]
missing = [n for n in need if not os.path.isfile(os.path.join(ROOT, n))]
if missing or len(parts) < 2:
    sys.exit("pack_site: missing from the site: %s (parts named: %s)" % (missing, parts))

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
files = []


def put(rel, data=None, src=None):
    dst = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if data is not None:
        with open(dst, "wb") as fh:
            fh.write(data)
    else:
        shutil.copyfile(src, dst)
    files.append(rel.replace(os.sep, "/"))


put("index.html", hall.encode("utf-8"))
put("manifest.webmanifest", src=os.path.join(ROOT, "manifest.webmanifest"))
for top in ("apps", "assets"):
    for base, dirs, names in os.walk(os.path.join(ROOT, top)):
        dirs.sort()
        for n in sorted(names):
            if n.startswith("."):
                continue
            src = os.path.join(base, n)
            put(os.path.relpath(src, ROOT), src=src)
for n in sorted(os.listdir(os.path.join(HERE, "fonts"))):
    if n.endswith((".woff2", ".css", ".txt")):
        put(os.path.join("fonts", n), src=os.path.join(HERE, "fonts", n))
if os.path.exists(os.path.join(OUT, "sw.js")):
    sys.exit("pack_site: the website's keeper must not be in an app")

total = sum(os.path.getsize(os.path.join(OUT, f)) for f in files)
meta = {"app": "The Offline Project", "build": PASS, "date": DATE, "files": len(files), "bytes": total,
        "hall_sha256": hashlib.sha256(hall.encode("utf-8")).hexdigest(), "forge_parts": len(parts)}
with open(os.path.join(OUT, "app-build.json"), "w", encoding="utf-8") as fh:
    json.dump(meta, fh, indent=1)
print("pack_site: The Offline Project, build %s: %d files, %.1f MB, into %s" % (PASS, len(files), total / 1e6, OUT))
