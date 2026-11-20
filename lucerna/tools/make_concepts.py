"""Six choices of name, seal and colours for the search engine, struck by the seal engine (seal_engine.py) with the
emblems of emblems.py and emblems2.py, each by day and by night, and a page that sets them side by side with the app's
own colours. The owner chooses; any name can go with any seal, and any seal with another's colours.

    python3 -I tools/make_concepts.py        (from the lucerna folder): concepts/*.svg, concepts/concepts.json
    node tools/render_seals.js concepts 640 concepts/*.svg          the pictures
    then open concepts/index.html
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from seal_engine import seal  # noqa: E402
import emblems  # noqa: E402
import emblems2  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "concepts")
GOLD = ("#f7e7b0", "#d6ae5c", "#946a28")

C = [
    dict(id="vade-mecum", name="Vade Mecum", carve="VADE MECVM", emblem=emblems.compass,
         en="“Go with me”: the handbook you carry everywhere, ready with or without a connection.",
         fr="« Viens avec moi » : le vade-mecum, le guide qu’on garde toujours sur soi.",
         ht="« Vin avè m » : ti liv gid ou pote toupatou avè w.",
         why="Two Latin words, like Carpe Diem, in Carpe Diem’s own blue: the sister app. A compass rose finds the way.",
         clash="Several Brazilian law-reference apps share the name; no search engine does.",
         day=dict(rim=("#4f9fcb", "#1b6b93", "#0b3a52", "#0d3d55"), face=("#ffffff", "#f4f7fa", "#dce6ee"), ink=("#55aed8", "#1b6b93", "#0b3046", "#082636"),
                  emb=("#4aa3cf", "#1b6b93", "#0b3a52"), gold=GOLD, shadow="#0b2233",
                  app=dict(bg="#f4f6f8", paper="#ffffff", text="#1d1d1f", accent="#1b6b93", accent2="#145671", gold="#b88a3a")),
         night=dict(rim=("#5baedb", "#1f6e98", "#0a2a3b", "#0a2433"), face=("#26384a", "#1b2a38", "#111a23"), ink=("#a8daf3", "#5baedb", "#0a1c28", "#06121b"),
                    emb=("#7cc0e6", "#3f93c0", "#123f58"), gold=GOLD, shadow="#000000",
                    app=dict(bg="#0f1820", paper="#16222c", text="#e6eef4", accent="#5baedb", accent2="#3f93c0", gold="#e3bd69"))),
    dict(id="sapere-aude", scale=1.18, cy=290, dy=30, name="Sapere Aude", carve="SAPERE AVDE", emblem=emblems2.owl,
         en="“Dare to know”: Horace’s words, as Carpe Diem is; the motto of the Enlightenment.",
         fr="« Ose savoir » : les mots d’Horace, comme Carpe Diem ; la devise des Lumières.",
         ht="« Oze konnen » : pawòl Horas, menm jan ak Carpe Diem ; deviz Limyè yo.",
         why="Carpe Diem’s twin: two Latin words from the same poet. Minerva’s owl of wisdom on three bound books, in plum and gold.",
         clash="A well-known motto (schools, societies); no search engine uses it.",
         day=dict(rim=("#a85a9a", "#5a2350", "#2c0f27", "#3a1434"), face=("#fffdfa", "#f7f1f4", "#e6dbe3"), ink=("#b56aa7", "#5a2350", "#2a0d25", "#1d0819"),
                  emb=("#8a3d7e", "#5a2350", "#2c0f27"), gold=GOLD, shadow="#2a0d25", spines=("#7a1f33", "#1f3a68", "#8a5a2b"),
                  app=dict(bg="#f7f3f6", paper="#ffffff", text="#241a22", accent="#5a2350", accent2="#451a3d", gold="#b88a3a")),
         night=dict(rim=("#c06aaf", "#6d2a61", "#250b20", "#2a0d25"), face=("#3a2537", "#2b1b29", "#1b1019"), ink=("#f0bfe4", "#c06aaf", "#1a0717", "#120510"),
                    emb=("#c87ab9", "#8a3d7e", "#3a1434"), gold=GOLD, shadow="#000000", spines=("#a8384f", "#3e5f9e", "#a8743d"),
                    app=dict(bg="#140c13", paper="#1f141d", text="#f3e8f0", accent="#d58ac6", accent2="#b866a8", gold="#e3bd69"))),
    dict(id="clavis", scale=1.12, cy=301, dy=19, name="Clavis", carve="CLAVIS", emblem=emblems2.key,
         en="“The key”. In scholarship a clavis is a key to the sources: the guide that says where everything is.",
         fr="« La clé ». Pour les savants, une clavis est la clé des sources : le guide qui dit où tout se trouve.",
         ht="« Kle a ». Pou moun ki etidye, yon clavis se kle sous yo : gid ki di kote tout bagay ye.",
         why="One Latin word, like Ingenium. A jewelled gold key on an open book, in onyx black and gold on ivory.",
         clash="No search engine has it; a few small unrelated products do.",
         day=dict(rim=("#62626e", "#26262e", "#0b0b0e", "#18181d"), face=("#fffdf6", "#f8f1e3", "#ebdfc6"), ink=("#6a6a76", "#26262e", "#0b0b0e", "#050507"),
                  emb=("#4a4a55", "#26262e", "#0e0e12"), gold=GOLD, shadow="#0b0b0e", gem=("#ff9a9a", "#b3152a", "#5a0612"),
                  app=dict(bg="#f6f3ec", paper="#fffdf8", text="#1c1b1f", accent="#26262e", accent2="#121216", gold="#a8792c")),
         night=dict(rim=("#77778a", "#34343e", "#0e0e12", "#121216"), face=("#2b2a30", "#202024", "#141417"), ink=("#f3ead2", "#d4c49c", "#0b0b0e", "#060608"),
                    emb=("#5a5a66", "#34343c", "#121216"), gold=GOLD, shadow="#000000", gem=("#ffb0b0", "#d2283f", "#6a0815"),
                    app=dict(bg="#0f0f12", paper="#18181c", text="#efe9dc", accent="#e3c27a", accent2="#c9a55a", gold="#e3bd69"))),
    dict(id="pharos", scale=1.08, cy=283, dy=37, name="Pharos", carve="PHAROS", emblem=emblems2.pharos,
         en="The lighthouse of Alexandria, beside its Great Library: the light that guided ships to the world’s knowledge.",
         fr="Le phare d’Alexandrie, près de sa Grande Bibliothèque ; le mot « phare » vient de lui.",
         ht="Fa Aleksandri a, bò kote Gran Bibliyotèk li a ; mo « fa » a soti nan non li.",
         why="One Greek name, short and strong. The lighthouse of Alexandria with its fire and beams, in lapis blue and gold.",
         clash="A few companies use the name (print software, a tracking app); no search engine does.",
         day=dict(rim=("#5a83d6", "#22468f", "#0f2250", "#142a5c"), face=("#ffffff", "#f3f6fb", "#dfe6f2"), ink=("#5f8be0", "#22468f", "#0d1f47", "#091634"),
                  emb=("#4a7bd0", "#22468f", "#10265a"), gold=GOLD, shadow="#0d1f47",
                  app=dict(bg="#f3f5fa", paper="#ffffff", text="#1a2133", accent="#22468f", accent2="#183575", gold="#b88a3a")),
         night=dict(rim=("#7a9de6", "#2a4f9c", "#0b1a40", "#0d1d45"), face=("#1f2a44", "#172036", "#0e1527"), ink=("#bcd0f7", "#7a9de6", "#0a1430", "#060d22"),
                    emb=("#7a9de6", "#4a72c4", "#152c66"), gold=GOLD, shadow="#000000", stone=("#e8dcc0", "#c7b48a", "#8c7650"),
                    app=dict(bg="#0b1020", paper="#141b30", text="#e6ebf6", accent="#8eabea", accent2="#6f91dc", gold="#e3bd69"))),
    dict(id="ariadne", name="Ariadne", carve="ARIADNE", emblem=emblems2.labyrinth,
         en="Ariadne’s thread led Theseus out of the labyrinth: however far a search goes, you can always find your way back.",
         fr="Le fil d’Ariane guida Thésée hors du labyrinthe ; le « fil d’Ariane » est aussi le chemin qui ramène en arrière.",
         ht="Fil Aryàn nan te mennen Teze soti nan labirent la : kèlkeswa jan yon rechèch ale lwen, ou ka toujou jwenn chemen retou a.",
         why="Made for an AuDHD mind: the thread is your search’s trail. A labyrinth of raised walls with a gold thread, in Minoan terracotta.",
         clash="Some research software uses the name; no consumer search engine does. In French: Ariane.",
         day=dict(rim=("#d98a62", "#a8492a", "#5c2412", "#6b2a15"), face=("#fffaf4", "#f8eee3", "#ebdac6"), ink=("#dc8058", "#a8492a", "#4d1d0c", "#3a1408"),
                  emb=("#cf6e45", "#a8492a", "#5c2412"), gold=("#f7dca0", "#d4a347", "#8f6420"), shadow="#4d1d0c",
                  app=dict(bg="#f8f2ec", paper="#fffcf8", text="#2b1d16", accent="#a8492a", accent2="#8a3a20", gold="#b88a3a")),
         night=dict(rim=("#e0805a", "#a8492a", "#3d170a", "#45190b"), face=("#33221b", "#271a15", "#1a110d"), ink=("#f6c2a6", "#e0805a", "#2a0f06", "#1d0a04"),
                    emb=("#e0805a", "#b8582f", "#5c2412"), gold=("#f7dca0", "#d4a347", "#8f6420"), shadow="#000000",
                    app=dict(bg="#160e0a", paper="#211611", text="#f4e9e2", accent="#e8946c", accent2="#d27650", gold="#e6c070"))),
    dict(id="quaestio", scale=1.06, cy=318, name="Quaestio", carve="QVAESTIO", emblem=emblems2.lens,
         en="“The question”, the scholar’s way of seeking. Every search begins with one: the one the app keeps in view.",
         fr="« La question », la manière savante de chercher. Toute recherche commence par une question.",
         ht="« Kesyon an », jan moun save yo chèche. Tout rechèch kòmanse ak yon kesyon.",
         why="One Latin word for what you came to find. A lens on an open book, gold-rimmed with a leather handle, in claret and gold.",
         clash="Two academic yearbooks use the name; no app or search engine does.",
         day=dict(rim=("#bf5a72", "#7a1f33", "#3f0b17", "#4a0f1c"), face=("#fffdf9", "#f8f1ec", "#ebddd2"), ink=("#c65f79", "#7a1f33", "#3a0a15", "#2a060f"),
                  emb=("#a33c55", "#7a1f33", "#3f0b17"), gold=GOLD, shadow="#3a0a15",
                  app=dict(bg="#f8f3f1", paper="#fffdfb", text="#2a1a1d", accent="#7a1f33", accent2="#5e1727", gold="#b88a3a")),
         night=dict(rim=("#d9708a", "#8e2c42", "#3a0a15", "#3f0b17"), face=("#33181f", "#271218", "#1a0b0f"), ink=("#f6bccb", "#d9708a", "#2a0710", "#1d040b"),
                    emb=("#d9708a", "#a33c55", "#4a0f1c"), gold=GOLD, shadow="#000000",
                    app=dict(bg="#150c0e", paper="#211317", text="#f4e7ea", accent="#e48aa0", accent2="#cf6b84", gold="#e3bd69"))),
]


def nbsp(t):
    """French typography: a space that never breaks inside « » and before : ; ? ! (so no line starts with one)."""
    import re
    t = t.replace("« ", "«\u00a0").replace(" »", "\u00a0»")
    return re.sub(r" ([:;?!])", "\u00a0\\1", t)


def build():
    os.makedirs(OUT, exist_ok=True)
    meta = []
    for c in C:
        for dress in ("day", "night"):
            pal = dict(c[dress])
            k = c["id"][:2] + dress[0]
            em = c["emblem"](k, pal)
            sc = c.get("scale", 1.0)
            if sc != 1.0:
                em = f'<g transform="translate(0,{c.get("dy", 0)}) translate(320,{c.get("cy", 318)}) scale({sc}) translate(-320,-{c.get("cy", 318)})">{em}</g>'
            svg = seal(pal, em, c["carve"], k=k, night=(dress == "night"))
            with open(os.path.join(OUT, f'{c["id"]}-{dress}.svg'), "w", encoding="utf-8") as f:
                f.write(svg)
        m = {x: c[x] for x in ("id", "name", "carve", "en", "fr", "ht", "why", "clash")} | {"day": c["day"]["app"], "night": c["night"]["app"]}
        m["fr"], m["ht"] = nbsp(m["fr"]), nbsp(m["ht"])
        meta.append(m)
    with open(os.path.join(OUT, "concepts.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    print("written:", ", ".join(c["id"] for c in C))


if __name__ == "__main__":
    build()
