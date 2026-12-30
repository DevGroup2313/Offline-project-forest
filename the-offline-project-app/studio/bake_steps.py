# THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
# NO LICENCE IS GRANTED. See LICENCE.txt.
"""Publishes a version made in the Offline Project's Author Studio (30 December 2026).

The studio keeps the author's changes on her own device. Its Publish room saves a version's changes as a file
("The Offline Project - <version>.json"). This lays those changes into the website's hall, in the block the hall reads as it
starts (op-layer), so that every reader sees them; the apps carry the same hall the next time they are built.

usage: bake_steps.py CHANGES.json REPO_ROOT [--version NAME]
A file of every version names the one to publish with --version (the main version if none is named). The hall is changed in
that one block only; each change is checked, or nothing is written."""
import json, os, re, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
if len(args) != 2:
    sys.exit(__doc__)
want = None
if "--version" in sys.argv:
    want = sys.argv[sys.argv.index("--version") + 1]
    args = [a for a in args if a != want]
src, root = args[0], os.path.abspath(args[1])
data = json.load(open(src, encoding="utf-8"))
if not isinstance(data, dict) or data.get("kind") != "the-offline-project-author":
    sys.exit("bake_steps: this file holds no changes of the Offline Project")
if "versions" in data:
    vs = [v for v in data["versions"] if v and (v.get("name") == want if want else not v.get("id"))]
    if not vs:
        sys.exit("bake_steps: no version named %r in the file" % want)
    steps = vs[0].get("steps") or []
else:
    steps = data.get("steps") or []
OPS = {"html", "attr", "del", "ins", "move", "look", "app", "word", "hide", "seals", "edition", "meta", "reset"}
steps = [s for s in steps if isinstance(s, dict) and s.get("t") in OPS]
hall_p = os.path.join(root, "index.html")
hall = open(hall_p, encoding="utf-8").read()
m = re.search(r'<script type="application/json" id="op-layer">([\s\S]*?)</script>', hall)
old = json.loads(m.group(1)) if m else []
seen = {s.get("id") for s in old if isinstance(s, dict)}
merged = old + [s for s in steps if s.get("id") not in seen]
blk = '<script type="application/json" id="op-layer">' + json.dumps(merged, ensure_ascii=False).replace("</", "<\\/") + "</script>"
if m:
    hall = hall[:m.start()] + blk + hall[m.end():]
else:
    b = re.search(r"<body[^>]*>", hall)
    if not b:
        sys.exit("bake_steps: the hall has no body")
    hall = hall[:b.end()] + "\n" + blk + hall[b.end():]
open(hall_p, "w", encoding="utf-8").write(hall)
print("bake_steps: %d changes laid into %s (%d there before)" % (len(merged), hall_p, len(old)))
