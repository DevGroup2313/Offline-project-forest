"""Lucerna's seal, drawn as the family's seals are drawn: a raised rim, a pale face, a fine gold ring, gold rays, the
name arched over the top in carved capitals and the day the app was made arched beneath, with a small gold star on
either side. Its emblem is a lantern: the lamp Diogenes carried in daylight, looking. Two dresses, day and night.

    python3 -I tools/make_seal.py OUT_DIR      writes seal-day.svg and seal-night.svg
"""
import math
import os
import sys

NAME = "LVCERNA"
DATE = "XIX · NOVEMBRIS · MMXXVI"   # 19 November 2026, the day Lucerna was made

DRESS = {
    "day": dict(
        rim_a="#3f9a78", rim_b="#1f6b52", rim_c="#0f3f30", rim_edge="#0b2f24",
        face_a="#ffffff", face_b="#f1f5f0", face_c="#e3ebe4",
        ink_a="#2c8a68", ink_b="#155c45", ink_shadow="#0b3125", ink_hi="rgba(255,255,255,.85)",
        gold_a="#f6e3a4", gold_b="#d4ac55", gold_c="#9c7230", ray="#c99a45",
        glass_a="#fffbe9", glass_b="#ffe6a0", glass_c="#f4bf52", frame="#1f6b52", frame_hi="#3f9a78", frame_lo="#0f3f30",
        glow="rgba(255,214,120,.55)", cast="rgba(15,50,38,.22)"),
    "night": dict(
        rim_a="#4cae8a", rim_b="#24785c", rim_c="#103d2f", rim_edge="#081f18",
        face_a="#24332c", face_b="#1a2721", face_c="#121c18",
        ink_a="#7fd0ad", ink_b="#4cae8a", ink_shadow="#06140f", ink_hi="rgba(255,255,255,.18)",
        gold_a="#f8e6ad", gold_b="#e0b964", gold_c="#a87b34", ray="#d8b05c",
        glass_a="#fff6d6", glass_b="#ffd979", glass_c="#f0a93a", frame="#d9b25e", frame_hi="#f6e3a4", frame_lo="#8a6426",
        glow="rgba(255,200,90,.50)", cast="rgba(0,0,0,.45)"),
}


def arc(cx, cy, r, a0, a1, sweep):
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    return f"M{x0:.2f},{y0:.2f} A{r},{r} 0 0 {sweep} {x1:.2f},{y1:.2f}"


def star(cx, cy, r, inner, fill):
    pts = []
    for i in range(8):
        a = math.radians(-90 + i * 45)
        rr = r if i % 2 == 0 else inner
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"/>'


def rays(cx, cy, d):
    out = []
    for i in range(64):
        a = math.radians(i * 360 / 64)
        long_ = i % 2 == 0
        r0, r1 = 96, (186 if long_ else 150)
        w = 3.2 if long_ else 2.0
        ax, ay = math.cos(a), math.sin(a)
        px, py = -ay * w, ax * w
        x0, y0 = cx + ax * r0, cy + ay * r0
        x1, y1 = cx + ax * r1, cy + ay * r1
        out.append(f'<polygon points="{x0 + px:.2f},{y0 + py:.2f} {x0 - px:.2f},{y0 - py:.2f} {x1:.2f},{y1:.2f}" '
                   f'fill="{d["ray"]}" opacity="{0.95 if long_ else 0.7}"/>')
    return "\n    ".join(out)


def lantern(d, k):
    """The lantern, centred at 320,330: a ring to hold it by, a domed cap, four panes of lit glass between green bars, a
    flame, and a footed base."""
    return f"""
  <g filter="url(#{k}-cast)" transform="translate(320,318) scale(1.22) translate(-320,-318)">
    <!-- the ring it hangs from -->
    <circle cx="320" cy="196" r="17" fill="none" stroke="url(#{k}-gold)" stroke-width="7"/>
    <rect x="313" y="208" width="14" height="14" rx="3" fill="url(#{k}-gold)"/>
    <!-- the cap: a dome with a gold lip -->
    <path d="M262,262 C266,236 290,220 320,220 C350,220 374,236 378,262 Z" fill="url(#{k}-frame)"/>
    <path d="M276,250 C284,236 300,229 320,229" fill="none" stroke="{d['frame_hi']}" stroke-width="3" stroke-linecap="round" opacity=".8"/>
    <rect x="252" y="258" width="136" height="14" rx="5" fill="url(#{k}-gold)"/>
    <!-- the glass, lit from within -->
    <path d="M266,272 L374,272 L366,392 L274,392 Z" fill="url(#{k}-glass)"/>
    <ellipse cx="320" cy="338" rx="64" ry="72" fill="url(#{k}-glow)"/>
    <!-- the flame -->
    <path d="M320,300 C334,322 342,336 338,352 C335,366 326,372 320,372 C314,372 305,366 302,352 C298,336 306,322 320,300 Z" fill="url(#{k}-flame)"/>
    <path d="M320,326 C327,338 330,346 328,354 C326,362 322,365 320,365 C318,365 314,362 312,354 C310,346 313,338 320,326 Z" fill="#fffdf3" opacity=".9"/>
    <rect x="314" y="370" width="12" height="16" rx="2" fill="{d['frame_lo']}"/>
    <!-- the bars between the panes -->
    <path d="M266,272 L274,392" stroke="url(#{k}-frame)" stroke-width="9" stroke-linecap="round"/>
    <path d="M374,272 L366,392" stroke="url(#{k}-frame)" stroke-width="9" stroke-linecap="round"/>
    <path d="M296,272 L299,392" stroke="url(#{k}-frame)" stroke-width="5" opacity=".85"/>
    <path d="M344,272 L341,392" stroke="url(#{k}-frame)" stroke-width="5" opacity=".85"/>
    <path d="M268,330 L372,330" stroke="url(#{k}-frame)" stroke-width="3.5" opacity=".55"/>
    <!-- the base -->
    <rect x="256" y="390" width="128" height="14" rx="5" fill="url(#{k}-gold)"/>
    <path d="M270,404 L370,404 L360,428 L280,428 Z" fill="url(#{k}-frame)"/>
    <rect x="262" y="426" width="116" height="10" rx="4" fill="url(#{k}-gold)"/>
  </g>"""


def seal(dress):
    d = DRESS[dress]
    k = "lv" + dress[0]
    cx = cy = 320
    top = arc(cx, cy, 232, 196, 344, 1)        # read left to right over the top
    bot = arc(cx, cy, 262, 158, 22, 0)         # read left to right under the bottom
    name_size, date_size = 78, 31
    text_common = 'font-family="\'Lucerna Cinzel\',Cinzel,\'Trajan Pro\',Georgia,serif" font-weight="600" text-anchor="middle"'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 640" width="640" height="640" role="img" aria-label="The seal of Lucerna">
  <defs>
    <radialGradient id="{k}-rim" cx="40%" cy="32%" r="75%">
      <stop offset="0" stop-color="{d['rim_a']}"/><stop offset=".55" stop-color="{d['rim_b']}"/><stop offset="1" stop-color="{d['rim_c']}"/>
    </radialGradient>
    <radialGradient id="{k}-face" cx="42%" cy="34%" r="75%">
      <stop offset="0" stop-color="{d['face_a']}"/><stop offset=".7" stop-color="{d['face_b']}"/><stop offset="1" stop-color="{d['face_c']}"/>
    </radialGradient>
    <linearGradient id="{k}-gold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{d['gold_a']}"/><stop offset=".5" stop-color="{d['gold_b']}"/><stop offset="1" stop-color="{d['gold_c']}"/>
    </linearGradient>
    <linearGradient id="{k}-goldring" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{d['gold_a']}"/><stop offset=".45" stop-color="{d['gold_b']}"/><stop offset="1" stop-color="{d['gold_c']}"/>
    </linearGradient>
    <linearGradient id="{k}-ink" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{d['ink_a']}"/><stop offset="1" stop-color="{d['ink_b']}"/>
    </linearGradient>
    <linearGradient id="{k}-frame" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{d['frame_hi']}"/><stop offset=".5" stop-color="{d['frame']}"/><stop offset="1" stop-color="{d['frame_lo']}"/>
    </linearGradient>
    <linearGradient id="{k}-glass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{d['glass_a']}"/><stop offset=".55" stop-color="{d['glass_b']}"/><stop offset="1" stop-color="{d['glass_c']}"/>
    </linearGradient>
    <radialGradient id="{k}-glow" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="{d['glow']}"/><stop offset="1" stop-color="{d['glow']}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="{k}-flame" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffd35a"/><stop offset=".6" stop-color="#f29a2e"/><stop offset="1" stop-color="#e06a1c"/>
    </linearGradient>
    <filter id="{k}-cast" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="5" stdDeviation="5" flood-color="{d['cast']}"/>
    </filter>
    <filter id="{k}-lift" x="-10%" y="-10%" width="120%" height="125%">
      <feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="{d['cast']}"/>
    </filter>
    <path id="{k}-top" d="{top}"/>
    <path id="{k}-bot" d="{bot}"/>
  </defs>
  <!-- the rim, raised -->
  <circle cx="{cx}" cy="{cy}" r="306" fill="url(#{k}-rim)" filter="url(#{k}-lift)"/>
  <circle cx="{cx}" cy="{cy}" r="304" fill="none" stroke="{d['rim_edge']}" stroke-width="3" opacity=".6"/>
  <circle cx="{cx}" cy="{cy}" r="300" fill="none" stroke="#ffffff" stroke-width="2" opacity=".35"/>
  <!-- the face -->
  <circle cx="{cx}" cy="{cy}" r="286" fill="url(#{k}-face)"/>
  <circle cx="{cx}" cy="{cy}" r="286" fill="none" stroke="{d['rim_edge']}" stroke-width="2" opacity=".35"/>
  <!-- the fine gold ring and the medallion inside it -->
  <circle cx="{cx}" cy="{cy}" r="200" fill="none" stroke="url(#{k}-goldring)" stroke-width="5"/>
  <circle cx="{cx}" cy="{cy}" r="191" fill="none" stroke="url(#{k}-goldring)" stroke-width="1.5" opacity=".8"/>
  <g>
    {rays(cx, cy, d)}
  </g>
  {lantern(d, k)}
  <!-- the stars either side -->
  {star(78, 320, 15, 4.5, f"url(#{k}-gold)")}
  {star(562, 320, 15, 4.5, f"url(#{k}-gold)")}
  <!-- the name, carved: a dark cut beneath, the ink, a light edge above -->
  <text {text_common} font-size="{name_size}" letter-spacing="8" fill="{d['ink_shadow']}" transform="translate(0,4)"><textPath href="#{k}-top" startOffset="50%">{NAME}</textPath></text>
  <text {text_common} font-size="{name_size}" letter-spacing="8" fill="url(#{k}-ink)" stroke="{d['ink_shadow']}" stroke-width="1.6"><textPath href="#{k}-top" startOffset="50%">{NAME}</textPath></text>
  <text {text_common} font-size="{name_size}" letter-spacing="8" fill="none" stroke="{d['ink_hi']}" stroke-width="1" transform="translate(0,-1.2)"><textPath href="#{k}-top" startOffset="50%">{NAME}</textPath></text>
  <text {text_common} font-size="{date_size}" letter-spacing="3" fill="{d['ink_shadow']}" transform="translate(0,1.6)"><textPath href="#{k}-bot" startOffset="50%">{DATE}</textPath></text>
  <text {text_common} font-size="{date_size}" letter-spacing="3" fill="url(#{k}-ink)"><textPath href="#{k}-bot" startOffset="50%">{DATE}</textPath></text>
</svg>
"""


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for dress in ("day", "night"):
        with open(os.path.join(out, f"seal-{dress}.svg"), "w", encoding="utf-8") as f:
            f.write(seal(dress))
    print("seal-day.svg and seal-night.svg written to", out)
