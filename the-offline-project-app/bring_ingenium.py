# THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
# NO LICENCE IS GRANTED. See LICENCE.txt.
"""bring_ingenium.py : brings Ingenium's newest committee demo into both halls, as its own step (never part of a build).

By the working rule "Every edition follows every build" (CLAUDE.md): each hall opens each app's committee demo at its newest build.
Ingenium's committee demo (copy IN-YMBQY5) is made by Ingenium from its released demo edition (its own make_committee.py). Since
Ingenium 9.17, every edition keeps its largest parts beside its page, in files of their own (carried-ing-*.txt: its street of Babylon,
its instruments, its citadel, its flowers), which the page reads the first time it wants them and checks by their length and
fingerprint. So the page comes in with those files beside it, in apps/ and in without-inkwell/apps/.

  1. the page must be Ingenium's committee demo (its demo edition, with the committee's terms and its copy code) at a version;
  2. every file the page names beside it (data-side) must be in CARRIED_DIR, at the length and fingerprint the page names;
  3. it wears the hall's shim exactly as Ingenium's page wears it now in both halls (taken from the page it replaces: the same in both);
  4. the page and its files go into both halls; files of an earlier page that the new one does not name are taken away;
  5. each hall's list of apps (BUILD in index.html) names the page's size, and each hall's keeper (sw.js) takes a new name: the
     versions it carries, with Ingenium's new one, and a short fingerprint of the hall's files, as the builder names it.
usage: python3 -I bring_ingenium.py COMMITTEE_DEMO.html CARRIED_DIR"""
import hashlib, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
if len(sys.argv) != 3:
    sys.exit(__doc__)
page_p, carried_dir = sys.argv[1:3]
s = open(page_p, encoding="utf-8").read()
if 'var ING_EDITION="demo";' not in s or 'id="ing-committee-js"' not in s or "IN-YMBQY5" not in s:
    sys.exit("give Ingenium's committee demo (its demo edition, with the committee's terms and the copy code IN-YMBQY5)")
v = re.search(r'var ING_VERSION="([0-9.]+)",ING_PAGE_DATE="([^"]*)";', s)
if not v:
    sys.exit("the page names no version")
version = v.group(1)
if 'id="op-shim"' in s:
    sys.exit("the page wears a shim already")
d = re.match(r"\s*<!doctype html>", s, re.I)
if not d or s[d.end():d.end() + 6] != "\n<html":
    sys.exit("the page does not begin as Ingenium's pages do")

# 2. the files it names beside it
names = []
for m in re.finditer(r"<[^>]*\bdata-side=\"([^\"]+)\"[^>]*>", s):
    tag = m.group(0)
    bytes_ = re.search(r'data-defer-bytes="(\d+)"', tag)
    sha = re.search(r'data-side-sha256="([0-9a-f]{64})"', tag)
    for n in m.group(1).split(","):
        n = n.strip()
        if n and n not in [x[0] for x in names]:
            names.append((n, int(bytes_.group(1)) if bytes_ else None, sha.group(1) if sha else None))
if not names:
    sys.exit("the page names no files beside it (expected from Ingenium 9.17 on)")
texts = {}
for n, _b, _sha in names:
    if "/" in n or n.startswith(".") or not re.fullmatch(r"carried-[a-z0-9.-]+\.txt", n):
        sys.exit("a file the page names is not a carried file of its own: %r" % n)
    texts[n] = open(os.path.join(carried_dir, n), "rb").read()
# a block in parts names each part; its length and fingerprint are those of the whole text, the parts joined in order
groups = {}
for m in re.finditer(r"<[^>]*\bdata-side=\"([^\"]+)\"[^>]*>", s):
    tag = m.group(0)
    bb = re.search(r'data-defer-bytes="(\d+)"', tag); sh = re.search(r'data-side-sha256="([0-9a-f]{64})"', tag)
    parts = [x.strip() for x in m.group(1).split(",") if x.strip()]
    whole = b"".join(texts[p] for p in parts)
    if bb and len(whole) != int(bb.group(1)):
        sys.exit("%s: %d bytes, not the %s the page names" % (",".join(parts), len(whole), bb.group(1)))
    if sh and hashlib.sha256(whole).hexdigest() != sh.group(1):
        sys.exit("%s: its fingerprint is not the one the page names" % ",".join(parts))
    groups[",".join(parts)] = len(whole)

# 3. the hall's shim, as the page it replaces wears it, the same in both halls
prefix = None
for hall in ("", "without-inkwell"):
    old = open(os.path.join(ROOT, hall, "apps", "ingenium.html"), encoding="utf-8").read()
    od = re.match(r"\s*<!doctype html>", old, re.I)
    i = old.index("\n<html", od.end())
    p = old[od.end():i]
    if 'id="op-shim"' not in p or "__APP__" in p:
        sys.exit("the page it replaces in %s wears no shim of its own" % (hall or "the hall of five"))
    if prefix is None:
        prefix = p
    elif p != prefix:
        sys.exit("the two halls' Ingenium pages do not wear the same shim")
new = s[:d.end()] + prefix + s[d.end():]
nb = new.encode("utf-8")

# 4. into both halls
for hall in ("", "without-inkwell"):
    apps = os.path.join(ROOT, hall, "apps")
    for f in os.listdir(apps):
        if re.fullmatch(r"carried-ing-[a-z0-9.-]+\.txt", f) and f not in texts:
            os.remove(os.path.join(apps, f))
    open(os.path.join(apps, "ingenium.html"), "wb").write(nb)
    for n, t in texts.items():
        open(os.path.join(apps, n), "wb").write(t)

    # 5. the hall's list of apps, and its keeper's name
    ip = os.path.join(ROOT, hall, "index.html")
    h = open(ip, encoding="utf-8").read()
    h2, k = re.subn(r'("ingenium": \[\{"file": "apps/ingenium\.html", "mb": )[0-9.]+', lambda m: m.group(1) + str(round(len(nb) / 1e6, 1)), h)
    if k != 1:
        sys.exit("%s: the hall's list names Ingenium's page %d times, not once" % (ip, k))
    open(ip, "w", encoding="utf-8").write(h2)
    sp = os.path.join(ROOT, hall, "sw.js")
    sw = open(sp, encoding="utf-8").read()
    c = re.search(r'const CACHE = "offline-project-(\d)-([0-9.-]+)-([0-9a-f]{8})"', sw)
    if not c:
        sys.exit("%s: its keeper's name is not where it should be" % sp)
    vers = c.group(2).split("-")
    if len(vers) < 3:
        sys.exit("%s: its keeper's name carries no versions" % sp)
    vers[2] = version  # the builder names them Carpe Diem, The Forge, Ingenium, then Inkwell and Clavis where carried
    fp = hashlib.sha256()
    hall_root = os.path.join(ROOT, hall)
    for top in ("index.html", "manifest.webmanifest", "apps", "assets"):
        base = os.path.join(hall_root, top)
        paths = [base] if os.path.isfile(base) else [os.path.join(r, f) for r, _d, fs in sorted(os.walk(base)) for f in sorted(fs)]
        for f in paths:
            fp.update(os.path.relpath(f, hall_root).encode()); fp.update(open(f, "rb").read())
    name = "offline-project-%s-%s-%s" % (c.group(1), "-".join(vers), fp.hexdigest()[:8])
    open(sp, "w", encoding="utf-8").write(sw.replace(c.group(0), 'const CACHE = "%s"' % name, 1))
    print("%s: Ingenium %s's committee demo, %.1f MB, with %d files beside it; keeper %s" % (
        hall or "the hall of five", version, len(nb) / 1e6, len(texts), name))
print("beside the page: " + ", ".join("%s (%d bytes)" % (k2, n2) for k2, n2 in groups.items()))
