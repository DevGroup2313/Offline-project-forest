# THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
# NO LICENCE IS GRANTED. See LICENCE.txt.
"""The Author Studio's own words in every language of the hall (1 January 2027).

Her words (28 December 2026): "translate the Offline Project apps into all 8 languages that the apps are available in as well as
both American English and British English for full parity and consistency". Until now the studio spoke English and French only,
so in a Spanish hall the studio still spoke English.

words/<lang>.json holds the studio's words for Spanish, Portuguese, Italian, Dutch, German and Kreyol; English (UK) and French stay
where they were, in op_studio.js. American English is made here from the English, with its spelling. Every file must hold every
word the English has, and each word the same {placeholders}; then the words are laid into op_studio.js between its markers, and the
studio speaks the hall's language (lang()). Run it after changing a word: python3 studio/words.py
The translations were made by Claude: a native reader should check them, Kreyol above all."""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, "op_studio.js")
LANGS = ["es", "pt", "it", "nl", "de", "ht"]
US = [("Colours", "Colors"), ("colours", "colors"), ("Colour", "Color"), ("colour", "color"), ("Centre", "Center"), ("centre", "center"),
      ("Favourite", "Favorite"), ("favourite", "favorite"), ("organis", "organiz"), ("recognis", "recogniz"), ("realis", "realiz"),
      ("catalogue", "catalog"), ("travell", "travel"), ("cancell", "cancel"), ("labelled", "labeled"), ("modelling", "modeling"),
      ("judgement", "judgment"), ("grey", "gray"), ("behaviour", "behavior"), ("programme", "program"), ("analyse", "analyze")]
A, Z = "/*@@STUDIO_WORDS@@*/", "/*@@STUDIO_WORDS_END@@*/"

s = open(P, encoding="utf-8").read()
i = s.index("var T = {")
depth, j = 0, i + len("var T = ")
while True:
    ch = s[j]
    if ch == "{": depth += 1
    elif ch == "}":
        depth -= 1
        if depth == 0: break
    elif ch == '"':
        j += 1
        while s[j] != '"':
            j += 2 if s[j] == "\\" else 1
    j += 1
end = s.index(";", j) + 1            # the end of var T = {...};
body = s[i:end]
en_at, fr_at = body.index("en: {"), body.index("fr: {")
EN = {k: json.loads('"' + v + '"') for k, v in re.findall(r'(\w+): "((?:[^"\\]|\\.)*)"', body[en_at:fr_at])}
ph = lambda x: sorted(re.findall(r"\{\w+\}", x))
bad = []
words = {}
for l in LANGS:
    w = json.load(open(os.path.join(HERE, "words", l + ".json"), encoding="utf-8"))
    miss, extra = sorted(set(EN) - set(w)), sorted(set(w) - set(EN))
    if miss: bad.append("%s lacks %s" % (l, ", ".join(miss)))
    if extra: bad.append("%s has words the English lacks: %s" % (l, ", ".join(extra)))
    for k in set(EN) & set(w):
        if ph(EN[k]) != ph(w[k]): bad.append("%s.%s: its placeholders differ from the English" % (l, k))
    words[l] = {k: w[k] for k in EN if k in w}
if bad:
    sys.exit("words.py: " + "; ".join(bad))
us = {}
for k, v in EN.items():
    u = v
    for a, b in US: u = u.replace(a, b)
    if u != v: us[k] = u
block = A + "\n  /* 1 January 2027: the studio's words in every language of the hall, laid in by studio/words.py from studio/words/ (American English\n     made from the English); a word missing from a language falls back to the English (t()) */\n"
block += '  T["en-US"] = ' + json.dumps(us, ensure_ascii=False) + ";\n"
for l in LANGS:
    block += "  T[" + json.dumps(l) + "] = " + json.dumps(words[l], ensure_ascii=False) + ";\n"
block += "  " + Z
if A in s:
    s = s[:s.index(A)] + block + s[s.index(Z) + len(Z):]
else:
    s = s[:end] + "\n  " + block + s[end:]
OLD = 'function lang() { try { return H.lang() === "fr" ? "fr" : "en"; } catch (e) { return "en"; } }'
NEW = 'function lang() { try { var l = H.lang(); return T[l] ? l : "en"; } catch (e) { return "en"; } }'
if OLD in s: s = s.replace(OLD, NEW)
if NEW not in s: sys.exit("words.py: the studio's lang() was not found")
open(P, "w", encoding="utf-8").write(s)
print("words.py: the studio speaks %d languages: English (UK), English (US, %d respelt), French, %s; %d words each"
      % (3 + len(LANGS), len(us), ", ".join(LANGS), len(EN)))
