# THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
# NO LICENCE IS GRANTED. See LICENCE.txt.
"""Her apps always carry the Offline Project's Author Studio (1 January 2027).

Her words (1 January 2027): "You hid the Author Studio in your last build and it was really hard to find and made it impossible to
edit the app, I had to fix it in another session, please make sure that this does not happen again. I should be able to freely edit
the Offline Project and generate new versions at my leisure with no issues."

Every build of her apps runs this on the packed hall, right after pack_site.py (the four pipelines in .github/workflows). A hall that
lacks the studio, its Author key, or its safekeeping (every edit kept off the main version, Undo and Redo, the history and its
restore) stops the build, so no release can carry one.

usage: check_studio.py PACKED_INDEX_HTML"""
import sys

if len(sys.argv) != 2:
    sys.exit(__doc__)
hall = open(sys.argv[1], encoding="utf-8").read()
NEED = [
    ('"author": true', "the author's switch, on"),
    ('id="ops-css"', "the studio's look"),
    ('id="ops-js"', "the studio's script"),
    ('akey.id = "authorKey"', "the Author key in the top bar"),
    ("state: function () { return { apps: APPS", "the hall's window the studio reads through"),
    ("function fixedMode()", "the editing rules, strict and flexible"),
    ("function toCopy()", "every edit kept off the main version, in a copy"),  # (flexible editing)
    ("function undo()", "Undo"),
    ("function redo()", "Redo"),
    ("function restorePoint(", "the history, every point restorable"),
    ("function bringBack(", "deleted versions brought back"),
]
missing = [what for mark, what in NEED if mark not in hall]
if missing:
    print("check_studio: the packed hall lacks " + "; ".join(missing) + ". Her apps must always carry the Author Studio (her words, 1 January 2027).")
    sys.exit(1)
print("check_studio: the Author Studio is in the hall, with its Author key and its safekeeping (%d checks)" % len(NEED))
