"""The emblems at the centre of the seals, each drawn to be struck by the seal engine's light (seal_engine.py): flat
shapes in metal and enamel colours, which the engine's bevel filters raise, gloss and shade. Every emblem sits within a
radius of 185 around (320, 320) and uses the seal's ids (k-gold, k-goldv, k-emb, k-bevel, k-bevel-soft, k-bevel-hi).
"""
import math
from seal_engine import P, polar, star4


def _point(deg, length, half, lit, dark, cx=320, cy=320):
    tip = polar(length, deg, cx, cy)
    l = polar(half, deg - 90, cx, cy)
    r = polar(half, deg + 90, cx, cy)
    return (f'<polygon points="{P(cx, cy)} {P(*l)} {P(*tip)}" fill="{lit}"/>'
            f'<polygon points="{P(cx, cy)} {P(*r)} {P(*tip)}" fill="{dark}"/>')


def compass(k, pal):
    """A compass rose of enamel and gold: four long points and four short, each in a lit and a shaded facet, over an
    engraved ring of degrees, with a cut gem at its heart."""
    e = pal["emb"]
    g = pal["gold"]
    ring = [f'<circle cx="320" cy="320" r="168" fill="none" stroke="url(#{k}-gold)" stroke-width="5"/>',
            f'<circle cx="320" cy="320" r="150" fill="none" stroke="url(#{k}-gold)" stroke-width="2"/>']
    for i in range(72):
        x0, y0 = polar(150, i * 5)
        x1, y1 = polar(166 if i % 6 == 0 else 160, i * 5)
        ring.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="url(#{k}-gold)" stroke-width="{2.2 if i % 6 == 0 else 1.3}"/>')
    pts = []
    for deg in (-67.5, -22.5, 22.5, 67.5, 112.5, 157.5, 202.5, 247.5):
        pts.append(_point(deg, 92, 11, g[0], g[2]))
    for deg in (-45, 45, 135, 225):
        pts.append(_point(deg, 128, 21, g[0], g[1]))
    for deg in (-90, 0, 90, 180):
        pts.append(_point(deg, 182, 30, e[0], e[2]))
    pts.append(_point(-90, 182, 30, "#ffffff", e[1]).replace('fill="#ffffff"', f'fill="{e[0]}"'))
    gem = (f'<circle cx="320" cy="320" r="24" fill="url(#{k}-gold)"/>'
           f'<circle cx="320" cy="320" r="16" fill="url(#{k}-gem)"/>'
           f'<path d="M309,314 Q314,306 324,307" stroke="#ffffff" stroke-width="3.2" fill="none" stroke-linecap="round" opacity=".85"/>')
    defs = (f'<defs><radialGradient id="{k}-gem" cx="38%" cy="34%" r="70%"><stop offset="0" stop-color="#ffffff"/><stop offset=".25" stop-color="{e[0]}"/>'
            f'<stop offset=".8" stop-color="{e[1]}"/><stop offset="1" stop-color="{e[2]}"/></radialGradient></defs>')
    return (f'{defs}<g filter="url(#{k}-bevel-soft)">{"".join(ring)}</g>'
            f'<g filter="url(#{k}-bevel-hi)">{"".join(pts)}</g><g filter="url(#{k}-bevel)">{gem}</g>')
