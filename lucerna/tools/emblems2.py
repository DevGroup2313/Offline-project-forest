"""The five other emblems: a key on an open book (Clavis), Minerva's owl on a stack of books (Sapere Aude), the lighthouse
of Alexandria (Pharos), a labyrinth with Ariadne's thread (Ariadne) and a lens over an open book (Quaestio). Each is
drawn flat in its metals and enamels; the seal engine's light raises it."""
import math
from seal_engine import P, polar, star4


def _book(k, pal, cx=320, y=372, w=118, h=44, sag=12, lines=4, cover=None):
    """An open book seen from the front: a leather cover, two ivory pages with a gilt edge, lines of text."""
    cov = cover or pal["emb"][1]
    ivory = pal.get("paper", ("#fffaf0", "#f3e8d2"))
    L, R = cx - w, cx + w
    out = [f'<path d="M{cx},{y + 8} C{cx - 28},{y - 4} {L + 30},{y - 8} {L - 8},{y} L{L - 8},{y + h + 8} C{L + 30},{y + h} {cx - 28},{y + h + 2} {cx},{y + h + 16} '
           f'C{cx + 28},{y + h + 2} {R - 30},{y + h} {R + 8},{y + h + 8} L{R + 8},{y} C{R - 30},{y - 8} {cx + 28},{y - 4} {cx},{y + 8} Z" fill="{cov}"/>',
           f'<path d="M{cx},{y} C{cx - 26},{y - sag} {L + 34},{y - sag - 4} {L},{y - 4} L{L},{y + h - 4} C{L + 34},{y + h - sag - 4} {cx - 26},{y + h - sag} {cx},{y + h} Z" fill="{ivory[0]}"/>',
           f'<path d="M{cx},{y} C{cx + 26},{y - sag} {R - 34},{y - sag - 4} {R},{y - 4} L{R},{y + h - 4} C{R - 34},{y + h - sag - 4} {cx + 26},{y + h - sag} {cx},{y + h} Z" fill="{ivory[1]}"/>',
           f'<path d="M{L},{y + h - 4} C{L + 34},{y + h - sag - 4} {cx - 26},{y + h - sag} {cx},{y + h} C{cx + 26},{y + h - sag} {R - 34},{y + h - sag - 4} {R},{y + h - 4}" fill="none" stroke="url(#{k}-gold)" stroke-width="3"/>',
           f'<path d="M{cx},{y} L{cx},{y + h}" stroke="{pal["emb"][2]}" stroke-width="2" opacity=".6"/>']
    for i in range(lines):
        yy = y + 8 + i * (h - 16) / max(1, lines - 1)
        out.append(f'<path d="M{L + 16},{yy - 2:.1f} C{L + 50},{yy - sag + 2:.1f} {cx - 40},{yy - sag + 4:.1f} {cx - 12},{yy:.1f}" fill="none" stroke="{pal["emb"][2]}" stroke-width="1.6" opacity=".38"/>')
        out.append(f'<path d="M{R - 16},{yy - 2:.1f} C{R - 50},{yy - sag + 2:.1f} {cx + 40},{yy - sag + 4:.1f} {cx + 12},{yy:.1f}" fill="none" stroke="{pal["emb"][2]}" stroke-width="1.6" opacity=".38"/>')
    return "".join(out)


def key(k, pal):
    """An ornate gold key, set with a gem, standing on an open book."""
    g, e = pal["gold"], pal["emb"]
    gem = pal.get("gem", ("#ff8a8a", "#b3152a", "#5a0612"))
    book = f'<g filter="url(#{k}-bevel)">{_book(k, pal, y=372, w=122, h=46)}</g>'
    bow = (f'<circle cx="320" cy="198" r="44" fill="url(#{k}-gold)"/>'
           + "".join(f'<circle cx="{polar(22, a, 320, 198)[0]:.1f}" cy="{polar(22, a, 320, 198)[1]:.1f}" r="11" fill="{pal["face"][1]}"/>' for a in (-90, 0, 90, 180))
           + "".join(f'<circle cx="{polar(22, a, 320, 198)[0]:.1f}" cy="{polar(22, a, 320, 198)[1]:.1f}" r="11" fill="none" stroke="{g[2]}" stroke-width="1.4" opacity=".7"/>' for a in (-90, 0, 90, 180))
           + f'<circle cx="320" cy="148" r="9" fill="url(#{k}-gold)"/><path d="M312,156 L320,140 L328,156 Z" fill="url(#{k}-gold)"/>'
           + f'<circle cx="270" cy="198" r="7" fill="url(#{k}-gold)"/><circle cx="370" cy="198" r="7" fill="url(#{k}-gold)"/>')
    shaft = (f'<rect x="298" y="238" width="44" height="12" rx="5" fill="url(#{k}-gold)"/><rect x="304" y="254" width="32" height="9" rx="4" fill="url(#{k}-gold)"/>'
             f'<rect x="310" y="262" width="20" height="112" rx="7" fill="url(#{k}-goldv)"/>'
             f'<rect x="304" y="300" width="32" height="8" rx="4" fill="url(#{k}-gold)"/>'
             f'<path d="M330,318 H370 V334 H361 V345 H374 V361 H353 V351 H344 V370 H330 Z" fill="url(#{k}-gold)"/>'
             f'<rect x="330" y="300" width="14" height="10" rx="3" fill="url(#{k}-gold)"/>')
    stone = (f'<circle cx="320" cy="198" r="12" fill="url(#{k}-gemfill)"/><path d="M313,193 Q317,187 324,188" stroke="#fff" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".9"/>')
    defs = (f'<defs><radialGradient id="{k}-gemfill" cx="38%" cy="32%" r="70%"><stop offset="0" stop-color="#ffffff"/><stop offset=".22" stop-color="{gem[0]}"/>'
            f'<stop offset=".7" stop-color="{gem[1]}"/><stop offset="1" stop-color="{gem[2]}"/></radialGradient></defs>')
    return f'{defs}{book}<g filter="url(#{k}-bevel-hi)">{bow}{shaft}</g><g filter="url(#{k}-bevel)">{stone}</g>'


def owl(k, pal):
    """Minerva's owl, gold-eyed, perched on a stack of three bound books."""
    g, e = pal["gold"], pal["emb"]
    spines = pal.get("spines", ("#7b2335", "#1f3a68", "#8a5a2b"))
    books = []
    for i, (x0, x1, y0, col) in enumerate([(228, 412, 398, spines[0]), (242, 398, 372, spines[1]), (236, 404, 346, spines[2])][::-1]):
        pass
    stack = [(236, 404, 400, spines[0]), (248, 392, 374, spines[1]), (240, 400, 348, spines[2])]
    for x0, x1, y0, col in stack:
        books.append(f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="25" rx="5" fill="{col}"/>'
                     f'<rect x="{x1 - 22}" y="{y0 + 3}" width="18" height="19" rx="3" fill="{pal.get("paper", ("#fffaf0", "#f3e8d2"))[0]}"/>'
                     f'<path d="M{x1 - 20},{y0 + 8} h14 M{x1 - 20},{y0 + 12.5} h14 M{x1 - 20},{y0 + 17} h14" stroke="{g[2]}" stroke-width="1" opacity=".5"/>'
                     f'<rect x="{x0 + 14}" y="{y0 + 2}" width="5" height="21" fill="url(#{k}-gold)"/><rect x="{x0 + 24}" y="{y0 + 2}" width="3" height="21" fill="url(#{k}-gold)"/>'
                     f'<rect x="{x0 + 40}" y="{y0 + 9}" width="{(x1 - x0) - 90}" height="6" rx="2" fill="url(#{k}-gold)" opacity=".9"/>')
    body = (f'<path d="M320,176 C372,176 398,214 398,262 C398,312 380,348 320,352 C260,348 242,312 242,262 C242,214 268,176 320,176 Z" fill="url(#{k}-emb)"/>'
            f'<path d="M256,206 L264,156 L296,186 Z" fill="{e[1]}"/><path d="M384,206 L376,156 L344,186 Z" fill="{e[1]}"/>'
            f'<path d="M244,262 C232,300 244,336 278,352 C262,322 258,292 262,262 Z" fill="{e[2]}"/>'
            f'<path d="M396,262 C408,300 396,336 362,352 C378,322 382,292 378,262 Z" fill="{e[2]}"/>'
            f'<path d="M320,292 C346,292 364,310 364,330 C364,346 346,352 320,352 C294,352 276,346 276,330 C276,310 294,292 320,292 Z" fill="{pal["face"][1]}" opacity=".92"/>')
    feathers = "".join(f'<path d="M{300 + dx},{312 + row * 11} q8,8 16,0" fill="none" stroke="url(#{k}-gold)" stroke-width="2.2"/>'
                       for row in range(3) for dx in ((-14, 4, 22) if row % 2 == 0 else (-5, 13)))
    wingl = "".join(f'<path d="M{250 + i * 3},{272 + i * 16} q10,6 14,16" fill="none" stroke="url(#{k}-gold)" stroke-width="1.6" opacity=".8"/>' for i in range(4))
    wingr = "".join(f'<path d="M{390 - i * 3},{272 + i * 16} q-10,6 -14,16" fill="none" stroke="url(#{k}-gold)" stroke-width="1.6" opacity=".8"/>' for i in range(4))
    face = (f'<path d="M320,208 C352,196 378,212 380,240 C382,266 356,282 320,276 C284,282 258,266 260,240 C262,212 288,196 320,208 Z" fill="{pal["face"][0]}"/>'
            + "".join(f'<circle cx="{x}" cy="240" r="20" fill="url(#{k}-gold)"/><circle cx="{x}" cy="240" r="14" fill="url(#{k}-iris)"/>'
                      f'<circle cx="{x}" cy="241" r="6.5" fill="#110d08"/><circle cx="{x - 3.5}" cy="236" r="2.6" fill="#ffffff"/>' for x in (294, 346))
            + "".join(f'<path d="M{x0},{y0} q6,-5 12,0" fill="none" stroke="{e[2]}" stroke-width="1.6" opacity=".55"/>' for x0, y0 in [(282, 214), (300, 210), (328, 210), (346, 214), (270, 228), (358, 228)])
            + f'<path d="M320,254 L330,268 L320,286 L310,268 Z" fill="url(#{k}-gold)"/>')
    feet = "".join(f'<path d="M{x - 9},352 q4,-8 9,-1 q5,-7 9,1" fill="url(#{k}-gold)" stroke="url(#{k}-gold)" stroke-width="3" stroke-linejoin="round"/>' for x in (300, 340))
    defs = (f'<defs><radialGradient id="{k}-iris" cx="45%" cy="40%" r="60%"><stop offset="0" stop-color="#ffe9a8"/><stop offset=".6" stop-color="#e3a531"/><stop offset="1" stop-color="#9a5e10"/></radialGradient></defs>')
    return (f'{defs}<g filter="url(#{k}-bevel)">{"".join(books)}</g>'
            f'<g filter="url(#{k}-bevel-hi)">{body}</g><g filter="url(#{k}-bevel-soft)">{feathers}{wingl}{wingr}</g>'
            f'<g filter="url(#{k}-bevel)">{face}</g><g filter="url(#{k}-bevel-soft)">{feet}</g>')


def pharos(k, pal):
    """The lighthouse of Alexandria: a square tower, an eight-sided storey and a round lantern with its fire, beams of
    light either side, on a rock in the waves."""
    g, e = pal["gold"], pal["emb"]
    stone = pal.get("stone", ("#fff6e6", "#e2c99a", "#9c7a44"))
    beams = (f'<path d="M320,170 L136,128 L136,226 Z" fill="url(#{k}-beam)"/><path d="M320,170 L504,128 L504,226 Z" fill="url(#{k}-beam2)"/>')
    tower = (f'<path d="M262,386 L272,278 L368,278 L378,386 Z" fill="url(#{k}-stone)"/>'
             f'<rect x="256" y="266" width="128" height="14" rx="4" fill="url(#{k}-gold)"/><rect x="250" y="380" width="140" height="12" rx="4" fill="url(#{k}-gold)"/>'
             f'<path d="M284,266 L291,214 L349,214 L356,266 Z" fill="url(#{k}-stone)"/>'
             f'<rect x="279" y="204" width="82" height="12" rx="4" fill="url(#{k}-gold)"/>'
             f'<path d="M299,204 L302,182 L338,182 L341,204 Z" fill="url(#{k}-stone)"/>'
             f'<rect x="294" y="174" width="52" height="10" rx="3" fill="url(#{k}-gold)"/>'
             + "".join(f'<rect x="{x}" y="{y}" width="9" height="20" rx="4.5" fill="{e[2]}"/>' for x, y in [(285, 300), (315.5, 300), (346, 300), (300, 340), (331, 340), (315.5, 228)])
             + "".join(f'<path d="M{272 + i * 2},{296 + i * 20} L{368 - i * 2},{296 + i * 20}" stroke="{stone[2]}" stroke-width="1.1" opacity=".45"/>' for i in range(5))
             + f'<path d="M290,232 L350,232 M292,250 L348,250" stroke="{stone[2]}" stroke-width="1" opacity=".45"/>')
    fire = (f'<circle cx="320" cy="150" r="40" fill="url(#{k}-glow)"/>'
            f'<path d="M320,118 C336,134 341,148 337,160 C333,170 326,174 320,174 C314,174 307,170 303,160 C299,148 304,134 320,118 Z" fill="url(#{k}-flame)"/>'
            f'<path d="M320,140 C327,150 329,157 326,164 C324,169 321,171 320,171 C319,171 316,169 314,164 C311,157 313,150 320,140 Z" fill="#fff8de"/>')
    rock = (f'<path d="M226,404 C244,384 276,380 296,388 C312,378 338,378 350,388 C370,380 400,386 414,404 Z" fill="{stone[2]}"/>')
    waves = "".join(f'<path d="M{x},{y} q14,-14 30,-2 q-12,-6 -18,4 q-4,10 8,10" fill="none" stroke="{c}" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round"/>'
                    for x, y, c in [(206, 418, e[0]), (246, 424, e[1]), (288, 428, e[0]), (330, 428, e[1]), (372, 424, e[0]), (412, 418, e[1]), (226, 440, e[2]), (268, 446, e[2]), (310, 448, e[2]), (352, 446, e[2]), (394, 440, e[2])])
    defs = (f'<defs><linearGradient id="{k}-stone" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{stone[1]}"/><stop offset=".32" stop-color="{stone[0]}"/><stop offset=".75" stop-color="{stone[1]}"/><stop offset="1" stop-color="{stone[2]}"/></linearGradient>'
            f'<linearGradient id="{k}-beam" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="{g[0]}" stop-opacity=".9"/><stop offset="1" stop-color="{g[0]}" stop-opacity="0"/></linearGradient>'
            f'<linearGradient id="{k}-beam2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{g[0]}" stop-opacity=".9"/><stop offset="1" stop-color="{g[0]}" stop-opacity="0"/></linearGradient>'
            f'<radialGradient id="{k}-glow"><stop offset="0" stop-color="#fff3c4" stop-opacity="1"/><stop offset=".55" stop-color="#ffd27a" stop-opacity=".55"/><stop offset="1" stop-color="#ffcc66" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{k}-flame" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd35a"/><stop offset=".6" stop-color="#f29a2e"/><stop offset="1" stop-color="#d9601a"/></linearGradient></defs>')
    return (f'{defs}<g opacity=".75">{beams}</g><g filter="url(#{k}-bevel)">{rock}</g><g filter="url(#{k}-bevel-soft)">{waves}</g>'
            f'<g filter="url(#{k}-bevel-hi)">{tower}</g><g filter="url(#{k}-bevel)">{fire}</g>')


def labyrinth(k, pal):
    """A round labyrinth of raised walls and Ariadne's gold thread running from the way in to the heart."""
    e = pal["emb"]
    walls = []
    for r, gap in [(172, -90), (140, 90), (108, -90), (76, 90), (44, -90)]:
        x0, y0 = polar(r, gap + 12)
        x1, y1 = polar(r, gap + 348)
        walls.append(f'<path d="M{P(x0, y0)} A{r},{r} 0 1 1 {P(x1, y1)}" fill="none" stroke="url(#{k}-emb)" stroke-width="13" stroke-linecap="round"/>')
    for r0, r1, a in [(140, 172, 0), (140, 172, 180), (108, 140, -38), (108, 140, 218), (76, 108, 28), (76, 108, 152), (44, 76, 0), (44, 76, 180)]:
        x0, y0 = polar(r0, a)
        x1, y1 = polar(r1, a)
        walls.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="url(#{k}-emb)" stroke-width="13" stroke-linecap="round"/>')
    def corridor(r, a0, a1):
        n = max(8, int(abs(a1 - a0) / 5))
        return [polar(r, a0 + (a1 - a0) * i / n) for i in range(n + 1)]
    pts = [polar(196, -90)] + corridor(156, -90, -6) + corridor(156, -6, 90) + [polar(124, 90)] + corridor(124, 90, 210) + corridor(124, 210, 270)
    pts += [polar(92, 270)] + corridor(92, 270, 354) + corridor(92, -6, 90) + [polar(60, 90)] + corridor(60, 90, 170) + corridor(60, 170, 270) + [polar(26, 270), (320, 320)]
    thread = f'<path d="M{" L".join(P(x, y) for x, y in pts)}" fill="none" stroke="url(#{k}-gold)" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    ball = (f'<circle cx="320" cy="320" r="19" fill="url(#{k}-gold)"/>'
            + "".join(f'<path d="M{P(*polar(19, a))} Q320,{320 + (6 if i % 2 else -6)} {P(*polar(19, a + 150))}" fill="none" stroke="{pal["gold"][2]}" stroke-width="1.8" opacity=".7"/>' for i, a in enumerate((0, 50, 100, 150))))
    end = f'<circle cx="{polar(196, -90)[0]:.1f}" cy="{polar(196, -90)[1]:.1f}" r="6" fill="url(#{k}-gold)"/>'
    return f'<g filter="url(#{k}-bevel-hi)">{"".join(walls)}</g><g filter="url(#{k}-bevel)">{thread}{ball}{end}</g>'


def lens(k, pal):
    """A gold-rimmed lens, leather-handled, held over an open book whose lines it enlarges."""
    g, e = pal["gold"], pal["emb"]
    book = f'<g filter="url(#{k}-bevel)">{_book(k, pal, y=330, w=132, h=78, sag=14, lines=6)}</g>'
    cx, cy, r = 344, 262, 70
    # the handle, down to the lower left
    a = math.radians(135)
    hx0, hy0 = cx + (r + 4) * math.cos(a), cy + (r + 4) * math.sin(a)
    def rot(x, y, ang, ox, oy):
        c, s = math.cos(ang), math.sin(ang)
        return ox + x * c - y * s, oy + x * s + y * c
    ang = a
    def rect(x0, x1, w, fill, rx=6):
        pts = [rot(x0, -w, ang, hx0, hy0), rot(x1, -w, ang, hx0, hy0), rot(x1, w, ang, hx0, hy0), rot(x0, w, ang, hx0, hy0)]
        return f'<polygon points="{" ".join(P(*p) for p in pts)}" fill="{fill}" stroke-linejoin="round"/>'
    handle = rect(0, 26, 12, f"url(#{k}-gold)") + rect(24, 112, 14, f"url(#{k}-emb)") + rect(108, 122, 15, f"url(#{k}-gold)") + rect(40, 46, 14.5, f"url(#{k}-gold)") + rect(84, 90, 14.5, f"url(#{k}-gold)")
    inside = (f'<clipPath id="{k}-lensclip"><circle cx="{cx}" cy="{cy}" r="{r - 6}"/></clipPath>'
              f'<g clip-path="url(#{k}-lensclip)"><rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" fill="{pal.get("paper", ("#fffaf0",))[0]}"/>'
              + "".join(f'<path d="M{cx - 60},{cy - 24 + i * 22} C{cx - 20},{cy - 34 + i * 22} {cx + 20},{cy - 30 + i * 22} {cx + 64},{cy - 20 + i * 22}" stroke="{e[2]}" stroke-width="5" opacity=".42" fill="none" stroke-linecap="round"/>' for i in range(4))
              + f'<rect x="{cx - r}" y="{cy - r}" width="{2 * r}" height="{2 * r}" fill="url(#{k}-glass)"/></g>')
    rim = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="url(#{k}-gold)" stroke-width="13"/>'
           f'<path d="M{cx - 40},{cy - 36} A54,54 0 0 1 {cx + 8},{cy - 52}" stroke="#ffffff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".75"/>')
    defs = (f'<defs><radialGradient id="{k}-glass" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#ffffff" stop-opacity=".55"/><stop offset=".5" stop-color="#cfe6f5" stop-opacity=".18"/>'
            f'<stop offset="1" stop-color="#7fa8c4" stop-opacity=".35"/></radialGradient></defs>')
    return f'{defs}{book}<g filter="url(#{k}-bevel-hi)">{handle}</g><g filter="url(#{k}-bevel)">{inside}</g><g filter="url(#{k}-bevel-hi)">{rim}</g>'
