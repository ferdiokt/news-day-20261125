"""Draw entry.png (the 25 Nov 2026 day sheet) and SOURCES.md from stories.py.

Build-time only (needs Pillow and the URW Base35 fonts); main.py just copies the result.
Layout is in 1024-px units, drawn at 2x and downsampled once for clean edges.
"""
import math
from PIL import Image, ImageDraw, ImageFont

import stories as S

K = 2  # supersampling factor
W = H = 1024
FONTDIR = "/usr/share/fonts/opentype/urw-base35/"

PAPER = (233, 237, 240)
INK = (20, 35, 59)
MUTED = (78, 90, 108)
RULE = (196, 204, 212)
PANEL = (24, 42, 70)
PANEL_TXT = (200, 212, 226)
SEA = (205, 218, 228)
LAND = (171, 184, 198)
WHITE = (255, 255, 255)
TAGC = {"REPORTED": (14, 124, 116), "CLAIM": (201, 138, 0), "FORECAST": (106, 76, 156)}
FIRE = (226, 92, 38)
FIRE2 = (248, 176, 54)
SMOKE = (74, 76, 86)

_fonts = {}


def F(name, size):
    key = (name, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(FONTDIR + name + ".otf", int(size * K))
    return _fonts[key]


NB = "NimbusSansNarrow-Bold"
NR = "NimbusSansNarrow-Regular"
SB = "NimbusSans-Bold"
BK = "URWBookman-Demi"

img = Image.new("RGB", (W * K, H * K), PAPER)
d = ImageDraw.Draw(img)
PROBLEMS = []


def s(v):
    return int(round(v * K))


def rect(x0, y0, x1, y1, fill=None, outline=None, width=1, r=0):
    box = [s(x0), s(y0), s(x1), s(y1)]
    if r:
        d.rounded_rectangle(box, radius=s(r), fill=fill, outline=outline, width=s(width))
    else:
        d.rectangle(box, fill=fill, outline=outline, width=s(width) if outline else 0)


def text(x, y, t, font, fill=INK, anchor="la"):
    d.text((s(x), s(y)), t, font=font, fill=fill, anchor=anchor)


def tw(t, font):
    return font.getlength(t) / K


def wrap(t, font, width):
    lines, cur = [], ""
    for w in t.split():
        cand = (cur + " " + w).strip()
        if tw(cand, font) <= width or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(x, y, t, font, width, lh, fill=INK, max_lines=9, bottom=None, who=""):
    """Wrapped text; records a problem when it overflows its lines, width or panel bottom."""
    lines = wrap(t, font, width)
    if len(lines) > max_lines:
        PROBLEMS.append(f"{who}: {len(lines)} lines > {max_lines}: {t}")
    for i, ln in enumerate(lines):
        if tw(ln, font) > width + 0.5:
            PROBLEMS.append(f"{who}: word too wide: {ln}")
        text(x, y + i * lh, ln, font, fill)
    end = y + len(lines) * lh
    if bottom is not None and end > bottom + 0.5:
        PROBLEMS.append(f"{who}: ends at {end:.0f} > {bottom:.0f}")
    return end


def fit(x, y, t, font, width, fill=INK, who="", anchor="la"):
    if tw(t, font) > width + 0.5:
        PROBLEMS.append(f"{who}: {tw(t, font):.0f} > {width:.0f}: {t}")
    text(x, y, t, font, fill, anchor)


def poly(pts, fill):
    d.polygon([(s(px), s(py)) for px, py in pts], fill=fill)


def circle(cx, cy, r, fill=None, outline=None, width=1):
    d.ellipse([s(cx - r), s(cy - r), s(cx + r), s(cy + r)], fill=fill, outline=outline,
              width=s(width) if outline else 0)


def line(pts, fill, width=1):
    d.line([(s(px), s(py)) for px, py in pts], fill=fill, width=max(1, s(width)), joint="curve")


def num_disc(cx, cy, n, r=9, fill=INK, fg=WHITE, size=None):
    circle(cx, cy, r, fill=fill)
    text(cx, cy + 0.5, str(n), F(SB, size or r * 1.15), fg, "mm")


def tag_chip(x, y, tag, size=10):
    f = F(SB, size)
    wdt = tw(tag, f) + 8
    rect(x, y, x + wdt, y + size + 5, fill=TAGC[tag], r=2)
    text(x + 4, y + 2.5, tag, f, WHITE)
    return wdt


def burst(cx, cy, r_out, r_in, n, fill, squash=1.0):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n
        rr = r_out if i % 2 == 0 else r_in
        pts.append((cx + rr * math.cos(a), cy + rr * squash * math.sin(a)))
    poly(pts, fill)


# ---------------------------------------------------------------- icons (22 px box)
def icon(kind, x, y, c=INK, sz=22):
    u = sz / 22.0

    def P(pts):
        return [(x + px * u, y + py * u) for px, py in pts]

    if kind == "conflict":
        burst(x + 11 * u, y + 11 * u, 11 * u, 5 * u, 8, c)
    elif kind == "politics":  # pillared building
        poly(P([(1, 8), (11, 1), (21, 8)]), c)
        for i in range(4):
            rect(x + (3 + i * 5) * u, y + 9 * u, x + (5.5 + i * 5) * u, y + 18 * u, fill=c)
        rect(x + 1 * u, y + 19 * u, x + 21 * u, y + 21.5 * u, fill=c)
    elif kind == "diplomacy":  # two speech balloons
        circle(x + 8 * u, y + 9 * u, 7 * u, fill=c)
        circle(x + 15 * u, y + 13 * u, 6.5 * u, outline=c, width=2 * u, fill=WHITE)
        poly(P([(3, 13), (2, 19), (8, 15)]), c)
    elif kind in ("economy", "markets"):  # bars with a trend line
        for i, h in enumerate((7, 12, 9, 17)):
            rect(x + (1 + i * 5.3) * u, y + (21 - h) * u, x + (5 + i * 5.3) * u, y + 21 * u, fill=c)
        line(P([(1, 9), (8, 4), (13, 7), (21, 1)]), c, 1.6 * u)
    elif kind == "disaster":  # warning triangle
        poly(P([(11, 1), (22, 21), (0, 21)]), c)
        rect(x + 10 * u, y + 7 * u, x + 12 * u, y + 15 * u, fill=WHITE)
        rect(x + 10 * u, y + 17 * u, x + 12 * u, y + 19 * u, fill=WHITE)
    elif kind == "science":  # rocket
        poly(P([(11, 0), (15, 6), (15, 16), (7, 16), (7, 6)]), c)
        poly(P([(7, 11), (3, 18), (7, 16)]), c)
        poly(P([(15, 11), (19, 18), (15, 16)]), c)
        poly(P([(9, 17), (13, 17), (11, 22)]), FIRE)
        circle(x + 11 * u, y + 8 * u, 1.8 * u, fill=WHITE)
    elif kind == "law":  # gavel
        line(P([(4, 20), (13, 11)]), c, 2.6 * u)
        poly(P([(9, 5), (15, 0), (22, 7), (16, 12)]), c)
        rect(x + 1 * u, y + 19.5 * u, x + 12 * u, y + 22 * u, fill=c)
    elif kind == "society":  # two people
        circle(x + 7 * u, y + 5 * u, 3.5 * u, fill=c)
        circle(x + 15.5 * u, y + 6 * u, 3 * u, fill=c)
        poly(P([(1, 21), (2, 12), (12, 12), (13, 21)]), c)
        poly(P([(11, 21), (12, 13), (20, 13), (21, 21)]), c)
    elif kind == "sport":
        circle(x + 11 * u, y + 11 * u, 10 * u, outline=c, width=2 * u)
        poly(P([(11, 6), (15.5, 9.5), (14, 15), (8, 15), (6.5, 9.5)]), c)
    elif kind == "health":
        rect(x + 7.5 * u, y + 1 * u, x + 14.5 * u, y + 21 * u, fill=c)
        rect(x + 1 * u, y + 7.5 * u, x + 21 * u, y + 14.5 * u, fill=c)
    elif kind == "tech":  # chip
        rect(x + 5 * u, y + 5 * u, x + 17 * u, y + 17 * u, fill=c)
        for i in range(3):
            o = (7.5 + i * 3.5) * u
            rect(x + o, y + 1 * u, x + o + 1.5 * u, y + 5 * u, fill=c)
            rect(x + o, y + 17 * u, x + o + 1.5 * u, y + 21 * u, fill=c)
            rect(x + 1 * u, y + o, x + 5 * u, y + o + 1.5 * u, fill=c)
            rect(x + 17 * u, y + o, x + 21 * u, y + o + 1.5 * u, fill=c)
    else:
        circle(x + 11 * u, y + 11 * u, 9 * u, fill=c)


# ---------------------------------------------------------------- lead scenes
def scene_tariff(x, y, w, h):
    """Container ship stopped at a lowered red-and-white trade barrier."""
    rect(x, y, x + w, y + h, fill=(34, 56, 90))
    rect(x, y + h * 0.74, x + w, y + h, fill=(40, 74, 116))
    for i in range(7):
        yy = y + h * 0.80 + (i % 3) * 6
        line([(x + 8 + i * 38, yy), (x + 30 + i * 38, yy)], (82, 118, 160), 1)
    hx = x + w * 0.06
    poly([(hx, y + h * 0.58), (hx + w * 0.58, y + h * 0.58), (hx + w * 0.52, y + h * 0.80),
          (hx + w * 0.05, y + h * 0.80)], (196, 64, 52))
    cols = [(232, 172, 52), (70, 150, 160), (236, 236, 236), (120, 160, 210), (150, 196, 120)]
    cw = w * 0.085
    for row in range(3):
        for i in range(5 - row):
            cx0 = hx + w * 0.07 + i * (cw + 2) + row * (cw / 2)
            cy0 = y + h * 0.58 - (row + 1) * (h * 0.12)
            rect(cx0, cy0, cx0 + cw, cy0 + h * 0.11, fill=cols[(i + row) % 5])
    rect(hx + w * 0.47, y + h * 0.30, hx + w * 0.54, y + h * 0.58, fill=(236, 236, 236))
    # barrier: post plus striped arm across the ship's path
    bx = x + w * 0.80
    rect(bx, y + h * 0.20, bx + 8, y + h * 0.80, fill=(232, 236, 240))
    for i in range(6):
        c = (220, 50, 50) if i % 2 == 0 else (240, 240, 240)
        x0 = bx - w * 0.20 + i * (w * 0.035)
        rect(x0, y + h * 0.40, x0 + w * 0.035, y + h * 0.40 + 9, fill=c)
    circle(bx + 4, y + h * 0.20, 6, fill=FIRE2)
    text(x + w * 0.92, y + h * 0.36, "%", F(BK, 30), FIRE2, "mm")


def scene_refinery(x, y, w, h):
    """Refinery towers and tanks under a smoke plume, a blast and incoming drones."""
    rect(x, y, x + w, y + h, fill=(54, 50, 62))
    rect(x, y + h * 0.82, x + w, y + h, fill=(70, 60, 54))
    for cx, r in ((0.62, 0.11), (0.84, 0.09)):
        rect(x + w * (cx - r), y + h * 0.60, x + w * (cx + r), y + h * 0.82, fill=(196, 200, 206))
        rect(x + w * (cx - r), y + h * 0.58, x + w * (cx + r), y + h * 0.62, fill=(150, 156, 164))
    for tx, th in ((0.10, 0.62), (0.21, 0.46), (0.33, 0.70)):
        rect(x + w * tx, y + h * (0.82 - th), x + w * tx + 12, y + h * 0.82, fill=(170, 176, 186))
        for k in range(3):
            yy = y + h * (0.82 - th) + 10 + k * 15
            rect(x + w * tx - 3, yy, x + w * tx + 15, yy + 3, fill=(120, 126, 136))
    for i, r in enumerate((14, 19, 23, 18)):
        circle(x + w * 0.26 + i * 22, y + h * 0.20 - i * 3, r, fill=SMOKE)
    burst(x + w * 0.62, y + h * 0.40, 30, 13, 9, FIRE, 0.8)
    circle(x + w * 0.62, y + h * 0.40, 9, fill=FIRE2)
    for dx, dy in ((0.86, 0.14), (0.93, 0.26)):
        px, py = x + w * dx, y + h * dy
        poly([(px - 8, py), (px + 6, py - 4), (px + 2, py), (px + 6, py + 4)], (226, 228, 234))


def scene_fire(x, y, w, h):
    """Burning fuel tanker on an elevated ring road."""
    rect(x, y, x + w, y + h, fill=(58, 46, 52))
    rect(x, y + h * 0.70, x + w, y + h * 0.78, fill=(120, 126, 134))
    for i in range(7):
        rect(x + 8 + i * (w / 7), y + h * 0.78, x + 18 + i * (w / 7), y + h, fill=(92, 98, 108))
    for i in range(10):
        rect(x + 4 + i * (w / 10), y + h * 0.735, x + 14 + i * (w / 10), y + h * 0.745, fill=(236, 236, 236))
    tx, ty = x + w * 0.20, y + h * 0.50
    d.rounded_rectangle([s(tx), s(ty), s(tx + w * 0.42), s(ty + h * 0.18)], radius=s(h * 0.08),
                        fill=(214, 218, 224))
    rect(tx + w * 0.42, ty + h * 0.03, tx + w * 0.54, ty + h * 0.18, fill=(196, 64, 52), r=3)
    for cx in (0.06, 0.30, 0.48):
        circle(tx + w * cx, ty + h * 0.20, 6, fill=(30, 30, 36))
    for fx, fh in ((0.08, 0.36), (0.20, 0.52), (0.32, 0.34), (0.44, 0.48), (0.58, 0.40), (0.70, 0.26)):
        bx = x + w * fx
        poly([(bx - 15, y + h * 0.70), (bx, y + h * (0.70 - fh)), (bx + 15, y + h * 0.70)], FIRE)
        poly([(bx - 7, y + h * 0.70), (bx, y + h * (0.70 - fh * 0.6)), (bx + 7, y + h * 0.70)], FIRE2)
    for i, r in enumerate((13, 17, 21)):
        circle(x + w * 0.80 + i * 11, y + h * 0.30 - i * 8, r, fill=SMOKE)


SCENES = {"tariff": scene_tariff, "refinery": scene_refinery, "fire": scene_fire}


# ---------------------------------------------------------------- map
LANDS = [
    [(-166, 68), (-156, 71), (-140, 70), (-128, 70), (-115, 68), (-95, 72), (-80, 73), (-62, 66), (-56, 52),
     (-66, 45), (-70, 42), (-76, 35), (-81, 31), (-80, 25), (-83, 29), (-90, 30), (-97, 27), (-97, 21),
     (-92, 18), (-87, 21), (-88, 15), (-83, 10), (-78, 8), (-80, 7), (-86, 12), (-92, 14), (-105, 20),
     (-110, 23), (-112, 29), (-117, 33), (-124, 40), (-124, 48), (-130, 55), (-140, 60), (-152, 59),
     (-158, 56), (-165, 60)],
    [(-55, 60), (-44, 60), (-20, 70), (-18, 77), (-30, 83), (-60, 82), (-72, 78), (-58, 70)],
    [(-78, 8), (-72, 12), (-62, 11), (-52, 5), (-50, 0), (-35, -5), (-38, -13), (-40, -22), (-48, -26),
     (-53, -34), (-58, -38), (-65, -41), (-68, -50), (-70, -55), (-74, -50), (-73, -40), (-71, -30),
     (-70, -18), (-76, -14), (-81, -5), (-80, 0), (-77, 4)],
    [(-10, 36), (-9, 43), (-2, 44), (-5, 48), (2, 51), (8, 54), (8, 57), (5, 62), (14, 68), (25, 71),
     (40, 68), (45, 66), (60, 70), (70, 73), (90, 76), (110, 74), (130, 72), (150, 71), (170, 70),
     (180, 66), (170, 60), (162, 58), (156, 51), (140, 52), (135, 43), (129, 35), (126, 38), (122, 40),
     (118, 38), (122, 31), (120, 23), (110, 20), (108, 16), (106, 10), (103, 8), (100, 3), (98, 8),
     (98, 16), (94, 17), (92, 22), (88, 22), (80, 15), (77, 8), (73, 17), (72, 21), (67, 24), (61, 25),
     (57, 26), (59, 22), (55, 17), (44, 12), (43, 15), (39, 21), (35, 28), (34, 31), (35, 36), (30, 36),
     (27, 37), (23, 36), (22, 40), (20, 40), (16, 38), (12, 44), (8, 44), (3, 43), (0, 39), (-6, 36)],
    [(-17, 21), (-17, 15), (-12, 7), (-8, 4), (5, 5), (9, 4), (10, -2), (13, -10), (12, -18), (15, -27),
     (18, -34), (26, -34), (33, -26), (35, -20), (41, -15), (40, -5), (42, 0), (51, 11), (44, 11),
     (39, 17), (36, 22), (33, 28), (32, 31), (20, 32), (11, 34), (10, 37), (0, 36), (-6, 36), (-10, 30),
     (-13, 27)],
    [(114, -22), (122, -18), (130, -12), (137, -12), (142, -11), (146, -19), (153, -27), (150, -37),
     (141, -38), (131, -31), (116, -35), (114, -26)],
    [(-5, 50), (1, 51), (0, 54), (-2, 57), (-5, 58), (-6, 55), (-3, 54)],
    [(130, 31), (135, 34), (140, 35), (142, 40), (141, 45), (139, 40), (133, 35)],
    [(95, 5), (105, -6), (115, -8), (120, -9), (110, -3), (104, 1)],
    [(109, 1), (118, 7), (119, 1), (116, -4), (110, -3)],
    [(131, -1), (141, -3), (150, -10), (141, -9), (135, -4)],
    [(172, -34), (178, -38), (174, -42), (167, -46), (170, -44), (174, -39)],
    [(44, -25), (47, -15), (50, -15), (48, -25)],
    [(120, 18), (124, 13), (126, 8), (122, 9)],
]
SEAS = [
    [(28, 42), (28, 46), (33, 46), (37, 45), (41, 41), (35, 42)],
    [(47, 45), (52, 47), (54, 42), (53, 37), (49, 38), (49, 42)],
    [(10, 54), (14, 55), (19, 58), (22, 60), (24, 65), (20, 63), (17, 60), (16, 57), (12, 56)],
    [(48, 30), (50, 27), (56, 26), (57, 24), (52, 24), (50, 25)],
]


def draw_map(x, y, w, h, lon0, lon1, lat0, lat1, pins, pin_r=7):
    sub = Image.new("RGB", (s(w), s(h)), SEA)
    sd = ImageDraw.Draw(sub)

    def P(lon, lat):
        return (s((lon - lon0) / (lon1 - lon0) * w), s((lat1 - lat) / (lat1 - lat0) * h))

    for shift in (0, 360):  # second copy lets a window east of 180 wrap round to the Americas
        for pts in LANDS:
            sd.polygon([P(a + shift, b) for a, b in pts], fill=LAND)
        for pts in SEAS:
            sd.polygon([P(a + shift, b) for a, b in pts], fill=SEA)
    img.paste(sub, (s(x), s(y)))
    for n, lon, lat, tag in pins:
        px = x + (lon - lon0) / (lon1 - lon0) * w
        py = y + (lat1 - lat) / (lat1 - lat0) * h
        if not (x + pin_r <= px <= x + w - pin_r and y + pin_r <= py <= y + h - pin_r):
            PROBLEMS.append(f"pin {n} outside map")
        circle(px, py, pin_r + 1.2, fill=WHITE)
        num_disc(px, py, n, r=pin_r, fill=TAGC[tag], size=pin_r * 1.25)


# ---------------------------------------------------------------- page
def build():
    leads = [st for st in S.STORIES if st["kind"] == "lead"]
    cards = [st for st in S.STORIES if st["kind"] == "card"]
    briefs = [st for st in S.STORIES if st["kind"] == "brief"]
    total = len(S.STORIES)
    regions = S.region_counts()
    M = 14

    # masthead: the day, stacked, then the dek naming the leads
    fit(M, 8, S.DATE_DAY, F(BK, 28), 600, INK, "day")
    fit(M - 1, 40, S.DATE_LINE, F(BK, 56), 610, INK, "date")
    fit(M + 1, 99, S.DEK, F(NB, 15.5), 612, INK, "dek")
    cx0, cx1 = 640, W - M
    rect(cx0, 10, cx1, 116, fill=PANEL, r=4)
    fit(cx0 + 12, 14, f"{total} stories", F(NB, 30), 150, WHITE, "count")
    fit(cx0 + 12, 47, f"from {len(regions)} regions", F(NB, 15), 150, PANEL_TXT, "count2")
    fit(cx0 + 178, 15, "Colour shows the tag", F(NR, 11.5), 180, PANEL_TXT, "lg0")
    lx = cx0 + 178
    for tag in S.TAGS:
        lx += tag_chip(lx, 32, tag, 9) + 5
    if lx > cx1 - 6:
        PROBLEMS.append("tag legend overflow")
    # proportional strip by region, then the region counts
    sx, sw = cx0 + 12, (cx1 - 12) - (cx0 + 12)
    shades = [(236, 240, 245), (176, 194, 214), (120, 146, 178), (232, 214, 170), (178, 156, 110)]
    acc = 0
    for i, (reg, c) in enumerate(regions):
        x0 = sx + sw * acc / total
        acc += c
        rect(x0, 70, sx + sw * acc / total - 1.5, 78, fill=shades[i])
    chip_f = F(NB, 12.5)
    cxp, cyp = sx, 84
    for i, (reg, c) in enumerate(regions):
        t = f"{reg} {c}"
        wdt = tw(t, chip_f) + 12
        if cxp + wdt > cx1 - 10:
            cxp, cyp = sx, cyp + 15
        rect(cxp, cyp + 3, cxp + 8, cyp + 11, fill=shades[i])
        text(cxp + 11, cyp, t, chip_f, WHITE)
        cxp += wdt + 8
    if cyp > 100:
        PROBLEMS.append("region chips overflow")

    # leads
    LY0, LY1 = 124, 410
    gap = 10
    lw = (W - 2 * M - 2 * gap) / 3
    # the drawing takes whatever the tallest text block leaves, so no panel ends in empty space
    hf, ff = F(NB, 31), F(NR, 15.5)
    text_h = max(20 + 31 * len(wrap(st["head"], hf, lw - 24)) + 6 + 17.5 * len(wrap(st["fact"], ff, lw - 24))
                 for st in leads)
    scene_h = (LY1 - LY0) - text_h - 6 - 8 - 8
    for st, i in zip(leads, range(3)):
        x0 = M + i * (lw + gap)
        rect(x0, LY0, x0 + lw, LY1, fill=PANEL, r=4)
        SCENES[st["scene"]](x0 + 6, LY0 + 6, lw - 12, scene_h)
        circle(x0 + 22, LY0 + 22, 15, fill=PANEL)
        num_disc(x0 + 22, LY0 + 22, st["n"], r=13, fill=WHITE, fg=PANEL, size=17)
        yy = LY0 + 6 + scene_h + 8
        wdt = tag_chip(x0 + 12, yy, st["tag"], 10)
        fit(x0 + 18 + wdt, yy + 1, st["place"], F(NB, 13), lw - 30 - wdt, PANEL_TXT, "leadplace")
        yy = para(x0 + 12, yy + 20, st["head"], F(NB, 31), lw - 24, 31, WHITE, 3, None, f"lead{st['n']}")
        para(x0 + 12, yy + 6, st["fact"], F(NR, 15.5), lw - 24, 17.5, (222, 230, 238), 3, LY1 - 4,
             f"leadfact{st['n']}")

    # key numbers strip: how big
    KY0, KY1 = 418, 466
    kn = S.KEY_NUMBERS
    kw = (W - 2 * M) / len(kn)
    rect(M, KY0, W - M, KY1, fill=WHITE, r=3)
    for i, (val, lab, n) in enumerate(kn):
        x0 = M + i * kw
        if i:
            line([(x0, KY0 + 8), (x0, KY1 - 8)], RULE, 1)
        fit(x0 + 10, KY0 + 4, val, F(NB, 24), kw - 20, INK, "kn")
        fit(x0 + 10, KY0 + 31, f"{lab}  ({n})", F(NR, 12), kw - 16, MUTED, "knl")

    # cards 3 x 4: what else
    CY0 = 474
    cols, cgap, CW, ch = 3, 8, 672, 86
    cw = (CW - (cols - 1) * cgap) / cols
    for k, st in enumerate(cards):
        r_, c_ = divmod(k, cols)
        x0 = M + c_ * (cw + cgap)
        y0 = CY0 + r_ * (ch + cgap)
        rect(x0, y0, x0 + cw, y0 + ch, fill=WHITE, r=3)
        rect(x0, y0, x0 + 4, y0 + ch, fill=TAGC[st["tag"]])
        num_disc(x0 + 18, y0 + 14, st["n"], r=9, fill=TAGC[st["tag"]], size=11)
        fit(x0 + 32, y0 + 7, st["place"], F(NB, 12), cw - 64, MUTED, f"cardplace{st['n']}")
        icon(st["field"], x0 + cw - 27, y0 + 5, TAGC[st["tag"]], 19)
        yy = para(x0 + 10, y0 + 25, st["head"], F(NB, 16.5), cw - 18, 16.5, INK, 2, None, f"card{st['n']}")
        para(x0 + 10, max(yy, y0 + 58) + 2, st["fact"], F(NR, 12.5), cw - 18, 13, MUTED, 2, y0 + ch,
             f"cardfact{st['n']}")
    cards_bottom = CY0 + 4 * ch + 3 * cgap

    # right column: where (map + inset), when (dial), not today (date check)
    RX = M + CW + 10
    RW = W - M - RX
    pinned = leads + cards
    in_box = lambda st: 10 <= st["lon"] <= 62 and 24 <= st["lat"] <= 56
    nud = lambda st: S.NUDGE.get(st["n"], (0, 0))
    world = [(st["n"], st["lon"] + nud(st)[0], st["lat"] + nud(st)[1], st["tag"]) for st in pinned if not in_box(st)]
    near = [(st["n"], st["lon"] + nud(st)[0], st["lat"] + nud(st)[1], st["tag"]) for st in pinned if in_box(st)]
    MH = 124
    # window runs 95W..280E so the empty South Pacific sits under the inset, bottom right
    draw_map(RX, CY0, RW, MH, -95, 280, -42, 70, world)
    IW, IH = 106, 84
    rect(RX + RW - IW - 1.5, CY0 + MH - IH - 1.5, RX + RW, CY0 + MH, fill=INK)
    draw_map(RX + RW - IW, CY0 + MH - IH, IW, IH, 10, 62, 24, 56, near, 6)
    for n, px_lon, _, _ in world:  # no world pin may hide under the inset
        if RX + (px_lon + 95) / 375 * RW + 7 > RX + RW - IW and n:
            lat = [p[2] for p in world if p[0] == n][0]
            if CY0 + (70 - lat) / 112 * MH + 7 > CY0 + MH - IH:
                PROBLEMS.append(f"pin {n} under inset")
    rect(RX, CY0, RX + RW, CY0 + MH, outline=RULE, width=1)
    f = F(NB, 11)
    rect(RX + 3, CY0 + 3, RX + 9 + tw("Where: story numbers", f), CY0 + 18, fill=PAPER)
    text(RX + 6, CY0 + 4.5, "Where: story numbers", f, INK)
    tab = "Europe, Mideast"
    rect(RX + RW - tw(tab, F(NB, 10)) - 10, CY0 + MH - IH - 15, RX + RW, CY0 + MH - IH, fill=INK)
    text(RX + RW - 5, CY0 + MH - IH - 13, tab, F(NB, 10), WHITE, "ra")

    DY0, DY1 = CY0 + MH + 8, CY0 + MH + 8 + 158
    rect(RX, DY0, RX + RW, DY1, fill=WHITE, r=3)
    fit(RX + 10, DY0 + 6, "When: the day on a 24-hour clock", F(NB, 14), RW - 20, INK, "dialt")
    fit(RX + 10, DY0 + 23, "selected reported times, in UTC", F(NR, 11.5), RW - 20, MUTED, "dials")
    dcx, dcy, R = RX + 70, DY0 + 98, 50
    circle(dcx, dcy, R, outline=INK, width=2)
    for hr in range(24):
        a = math.radians(hr * 15 - 90)
        r0 = R - (7 if hr % 6 == 0 else 3.5)
        line([(dcx + r0 * math.cos(a), dcy + r0 * math.sin(a)),
              (dcx + R * math.cos(a), dcy + R * math.sin(a))], INK, 1.4 if hr % 6 == 0 else 0.8)
        if hr % 6 == 0:
            text(dcx + (R - 15) * math.cos(a), dcy + (R - 15) * math.sin(a), f"{hr:02d}", F(NB, 10), MUTED, "mm")
    text(dcx, dcy, "UTC", F(NB, 11), MUTED, "mm")
    timed = sorted([st for st in S.STORIES if st.get("utc") is not None], key=lambda st: st["utc"])
    for st in timed:
        a = math.radians(st["utc"] * 15 - 90)
        px, py = dcx + R * math.cos(a), dcy + R * math.sin(a)
        circle(px, py, 8.4, fill=WHITE)
        num_disc(px, py, st["n"], r=7.2, fill=TAGC[st["tag"]], size=8.5)
    lx, ly = dcx + R + 22, DY0 + 46
    for st in timed:
        hh, mm = divmod(int(round(st["utc"] * 60)), 60)
        text(lx, ly, f"{hh:02d}:{mm:02d}", F(NB, 12), INK)
        num_disc(lx + 41, ly + 6.5, st["n"], r=7, fill=TAGC[st["tag"]], size=8.5)
        fit(lx + 52, ly, st["short"], F(NR, 12), RX + RW - lx - 58, MUTED, f"tl{st['n']}")
        ly += 20
    if ly > DY1 - 4:
        PROBLEMS.append("timeline list overflow")

    QY0 = DY1 + 8
    rect(RX, QY0, RX + RW, cards_bottom, fill=(244, 236, 220), outline=TAGC["CLAIM"], width=1, r=3)
    fit(RX + 10, QY0 + 5, "Date check: left out as other days' news", F(NB, 12.5), RW - 16, INK, "dct")
    yy = QY0 + 21
    for item in S.DROPPED_SHORT:
        fit(RX + 10, yy, item, F(NR, 11.5), RW - 18, INK, "dropped")
        yy += 11.5
    if yy > cards_bottom:
        PROBLEMS.append(f"date check ends {yy:.0f} > {cards_bottom}")

    # briefs, 4 columns across the page
    BY0 = cards_bottom + 8
    bcols = 4
    per = math.ceil(len(briefs) / bcols)
    BY1 = BY0 + 24 + per * 14.5 + 3
    rect(M, BY0, W - M, BY1, fill=WHITE, r=3)
    fit(M + 10, BY0 + 5, "Also on 25 November", F(NB, 14), 300, INK, "brieft")
    bw = (W - 2 * M - 20) / bcols
    for k, st in enumerate(briefs):
        c_, r_ = divmod(k, per)
        x0 = M + 10 + c_ * bw
        y0 = BY0 + 24 + r_ * 14.5
        num_disc(x0 + 7, y0 + 7, st["n"], r=7, fill=TAGC[st["tag"]], size=8.5)
        fit(x0 + 18, y0, st["brief"], F(NR, 12), bw - 24, INK, f"brief{st['n']}")

    # footer: the date claim, the tag legend, the sources
    fy = BY1 + 6
    fit(M, fy, S.FOOTER1, F(NB, 12.5), W - 2 * M, INK, "foot1")
    fit(M, fy + 16, S.FOOTER2, F(NR, 12), W - 2 * M, MUTED, "foot2")
    fit(M, fy + 31, S.FOOTER3, F(NR, 12), W - 2 * M, MUTED, "foot3")
    if fy + 46 > H - 4:
        PROBLEMS.append(f"footer ends {fy + 46:.0f} > {H - 4}")

    out = img.resize((W, H), Image.LANCZOS)
    out.save("entry.png", optimize=True)


def write_sources():
    L = ["# Sources: Wednesday 25 November 2026", "",
         "Every story below happened, or was first reported, on 25 November 2026 (local time at the place named).",
         "Tags: REPORTED = named outlets report it as fact; CLAIM = one side's unconfirmed claim, attributed; "
         "FORECAST = proposed or planned, not yet in force.", "",
         "Region counts: " + ", ".join(f"{r} {c}" for r, c in S.region_counts()) + ".", ""]
    for st in S.STORIES:
        L.append(f"## {st['n']}. {st['head']} ({st['kind']})")
        L.append(f"- Place: {st['place']} ({st['region']}); field: {st['field']}; tag: {st['tag']}")
        L.append(f"- Time: {st['time']}" + (f"; plotted at {st['utc']:.2f} h UTC" if st.get("utc") is not None else ""))
        L.append(f"- Fact: {st['fact']}")
        for u in st["urls"]:
            L.append(f"- <{u}>")
        L.append("")
    L.append("## Left out as other days' news (date check)")
    for dd in S.DROPPED:
        L.append(f"- {dd['real_date']}: {dd['story']} ({dd['why']})")
    L.append("")
    with open("SOURCES.md", "w") as fh:
        fh.write("\n".join(L))


if __name__ == "__main__":
    build()
    write_sources()
    if PROBLEMS:
        print("PROBLEMS:")
        for p in PROBLEMS:
            print(" -", p)
        raise SystemExit(1)
    print("ok", len(S.STORIES), "stories")
