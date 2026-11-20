"""The page that sets the six choices side by side: concepts/index.html (and, rendered, concepts/concepts.png)."""
import json
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(HERE, "concepts")


def mock(c, dress):
    a = c[dress]
    return f"""<div class="mock" style="background:{a['bg']};color:{a['text']}">
 <div class="mbar"><img src="{c['id']}-{dress}.png" alt=""><b>{c['name']}</b><span class="pill" style="background:{a['accent']};color:{a['bg']}">Everyday</span><span class="pill" style="background:{a['paper']};color:{a['text']}">Scholarly</span></div>
 <div class="mhome"><img class="mseal" src="{c['id']}-{dress}.png" alt=""><div class="mt">{c['name']}</div><div class="ms" style="color:{a['gold']}">AN OFFLINE SEARCH ENGINE</div>
  <div class="mbox" style="background:{a['paper']};border-color:{a['accent']}66"><span>Search the web…</span><span class="mgo" style="background:{a['accent']};color:{a['bg']}">Search</span></div>
  <div class="mtabs"><span style="background:{a['accent']};color:{a['bg']}">All</span><span>Web</span><span>Images</span><span>Books</span><span>Places</span></div></div></div>"""


def build():
    C = json.load(open(os.path.join(OUT, "concepts.json"), encoding="utf-8"))
    cards = []
    for i, c in enumerate(C, 1):
        sw = "".join(f'<i style="background:{c[d][x]}" title="{c[d][x]}"></i>' for d in ("day", "night") for x in ("accent", "accent2", "gold", "bg", "paper", "text"))
        cards.append(f"""<section class="card"><div class="num">{i}</div><h2>{c['name']}</h2>
 <div class="seals"><div class="s day"><img src="{c['id']}-day.png" alt="{c['name']} seal by day"></div><div class="s night"><img src="{c['id']}-night.png" alt="{c['name']} seal by night"></div></div>
 <p class="m"><b>EN</b> {c['en']}</p><p class="m"><b>FR</b> {c['fr']}</p><p class="m"><b>HT</b> {c['ht']}</p>
 <div class="sw">{sw}</div><div class="mocks">{mock(c, 'day')}{mock(c, 'night')}</div>
 <p class="why">{c['why']}</p><p class="clash">Name check: {c['clash']}</p></section>""")
    html = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Six choices: name, seal and colours</title>
<style>
@font-face{font-family:'C';src:url(../fonts/cormorant-700.woff2) format('woff2');font-weight:700}
@font-face{font-family:'I';src:url(../fonts/inter.woff2) format('woff2');font-weight:400 700}
body{margin:0;background:#ece9e3;font-family:'I',system-ui,sans-serif;color:#1d1d1f}
header{text-align:center;padding:30px 20px 4px}h1{font-family:'C',Georgia,serif;font-size:52px;margin:0}
header p{max-width:1000px;margin:8px auto 0;font-size:19px;color:#454549;line-height:1.45}
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px;padding:24px;max-width:1900px;margin:0 auto}
@media (max-width:1300px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:820px){.grid{grid-template-columns:1fr}}
.card{position:relative;background:#fff;border-radius:28px;padding:22px 24px 18px;box-shadow:0 0 0 1px rgba(0,0,0,.06),0 12px 32px -14px rgba(0,0,0,.28)}
.num{position:absolute;top:18px;left:20px;width:44px;height:44px;border-radius:50%;background:#1d1d1f;color:#fff;font-weight:700;font-size:22px;display:flex;align-items:center;justify-content:center}
h2{font-family:'C',Georgia,serif;font-size:44px;margin:0 0 10px;text-align:center}
.seals{display:flex;gap:12px}.s{flex:1;border-radius:20px;padding:10px;display:flex}.s img{width:100%;height:auto}
.s.day{background:#f6f4f0}.s.night{background:#0f1218}
.m{font-size:15.5px;line-height:1.42;margin:8px 0 0}.m b{display:inline-block;width:26px;font-size:12px;color:#8a8a92}
.sw{display:flex;gap:4px;justify-content:center;margin:14px 0 12px}.sw i{width:24px;height:16px;border-radius:5px;box-shadow:0 0 0 1px rgba(0,0,0,.14)}.sw i:nth-child(6){margin-right:16px}
.mocks{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.mock{border-radius:14px;overflow:hidden;box-shadow:0 0 0 1px rgba(0,0,0,.12);font-size:11px}
.mbar{display:flex;align-items:center;gap:5px;padding:6px 8px;border-bottom:1px solid rgba(127,127,127,.25)}.mbar img{width:22px;height:22px}
.mbar b{font-family:'C',Georgia,serif;font-size:15px;margin-right:auto}.pill{padding:2px 7px;border-radius:999px;font-weight:600;font-size:9px;box-shadow:0 1px 0 rgba(0,0,0,.25)}
.mhome{padding:10px 10px 12px;text-align:center}.mseal{width:52px;height:52px}.mt{font-family:'C',Georgia,serif;font-size:23px;font-weight:700;line-height:1;margin-top:2px}
.ms{font-family:'C',Georgia,serif;font-weight:700;font-size:7.5px;letter-spacing:.25em;margin:3px 0 8px}
.mbox{display:flex;align-items:center;justify-content:space-between;border:1px solid;border-radius:999px;padding:3px 3px 3px 10px;font-size:10px}.mbox span:first-child{opacity:.6}
.mgo{border-radius:999px;padding:3px 9px;font-weight:700}.mtabs{display:flex;gap:4px;justify-content:center;margin-top:8px;flex-wrap:wrap}.mtabs span{padding:2px 7px;border-radius:999px;font-size:9px;font-weight:600}
.why{font-size:15.5px;line-height:1.45;margin:12px 0 4px}.clash{font-size:13.5px;color:#6a6a72;margin:0}
footer{text-align:center;padding:4px 20px 26px;color:#6a6a72;font-size:15px}
</style></head><body>
<header><h1>Six choices: name, seal and colours</h1><p>Each is a name, a seal struck in the family’s style and the app’s colours by day and by night. Any name can go with any seal, and any seal can wear another’s colours: choose by number, or mix (“the name of 2 with the seal of 1”).</p></header>
<div class="grid">""" + "\n".join(cards) + """</div>
<footer>The Offline Project · © 2026 Yannie D. Forest. All rights reserved.</footer></body></html>"""
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    build()
    print("concepts/index.html")
