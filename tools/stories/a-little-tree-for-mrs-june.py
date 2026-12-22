"""Story: she brought a little tree to her lonely neighbor.
Every house on the snowy street glows with Christmas lights except Mrs. June's, 80, who lives alone.
Nora, 7, notices her dark window. She makes 20 paper stars at the kitchen table, then she and Mom
carry a little potted tree next door. Mrs. June hasn't had a tree in 10 years; they decorate it
together, and now her window glows the brightest on the street.
Usage: python3 a-little-tree-for-mrs-june.py stills | render [scene..] | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_tree")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "a-little-tree-for-mrs-june"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), adult(), hearts_up(), label_at(), scr(), text_surface()
SW = _load("snowman-window")  # pine(), Snow
SC = _load("scarf-for-the-mailman")  # room_bg(), beanie()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr = LS.kid, LS.adult, LS.hearts_up, LS.label_at, LS.scr

CAPY = 1660
BASE = 1200        # house base line
YG = 1330          # sidewalk top
FEET = 1430        # feet on the sidewalk
JWIN = (615, 800, 250, 230)   # Mrs. June's window
JDOOR = (905, 790, 140, 410)  # x, top, w, h
NWIN = (60, 820, 220, 210)

NORA = dict(skin="#F6C89F", hair="#7A4A2A", shirt="#E63946", stripe="#FFFFFF", pants="#3D405B",
            bow="#FFE135")
MOM = dict(skin="#F6C89F", hair="#7A4A2A", shirt="#2A9D8F", pants="#3D405B", style="long")
JUNE = dict(skin="#F1C27D", hair="#E8E8E8", shirt="#B56576", pants="#4A4E69", style="bun",
            glasses=True)
BULBS = ["#FF5D5D", "#FFD23F", "#3BCEAC", "#4D96FF", "#FF8FD8"]


# ------------------------------------------------------------------ helpers
def star(c, x, y, r, col, rot=0.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.move_to(0, -r)
    for i in range(1, 10):
        ang = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        c.line_to(math.cos(ang) * rad, math.sin(ang) * rad)
    c.close_path()
    src(c, col, a)
    c.fill_preserve()
    src(c, "#B8860B", 0.6 * a)
    c.set_line_width(max(2, r * 0.08))
    c.stroke()
    c.restore()


def bulb_string(c, pts, t, seed=1, step=46, glow=True, on=1.0):
    """string of twinkling bulbs along a polyline"""
    src(c, "#1F2A1F", 0.8)
    c.set_line_width(3)
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    c.stroke()
    k = seed
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0)
        n = max(1, int(L // step))
        for i in range(n):
            u = (i + 0.5) / n
            x, y = lerp(x0, x1, u), lerp(y0, y1, u) + 8
            col = BULBS[k % len(BULBS)]
            tw = 0.75 + 0.25 * math.sin(t * 4 + k * 1.7)
            if glow and on > 0:
                rg = cairo.RadialGradient(x, y, 2, x, y, 34)
                rg.add_color_stop_rgba(0, *hx(col, 0.55 * tw * on))
                rg.add_color_stop_rgba(1, *hx(col, 0))
                c.set_source(rg)
                c.arc(x, y, 34, 0, 2 * math.pi)
                c.fill()
            circ(c, x, y, 9, col if on > 0.5 else "#5C677D", 1.0)
            k += 1


def roof_line(x0, x1, top, peak):
    return [(x0 - 40, top + 6), ((x0 + x1) / 2, peak + 4), (x1 + 40, top + 6)]


def house(c, x0, x1, top, wall, siding, roof, lit, win, door, t=0.0, lights=True, wreath=False):
    peak = top - 190
    src(c, wall)
    c.rectangle(x0, top, x1 - x0, BASE - top)
    c.fill()
    src(c, siding)
    for yy in range(int(top) + 40, BASE, 56):
        c.rectangle(x0, yy, x1 - x0, 4)
    c.fill()
    src(c, roof)
    c.move_to(x0 - 40, top)
    c.line_to((x0 + x1) / 2, peak)
    c.line_to(x1 + 40, top)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF")
    c.move_to(x0 - 50, top + 4)
    c.line_to((x0 + x1) / 2, peak - 12)
    c.line_to(x1 + 50, top + 4)
    c.curve_to(x1 - 40, top + 30, x1 - 100, top - 10, x1 - 160, top + 18)
    c.curve_to(x0 + 200, top + 30, x0 + 100, top - 6, x0 - 50, top + 4)
    c.fill()
    wx, wy, ww, wh = win
    glass(c, win, lit)
    frame(c, win)
    dx, dy, dw, dh = door
    src(c, "#5B3A29")
    rr(c, dx, dy, dw, dh, 14)
    c.fill()
    src(c, "#4A2E20")
    rr(c, dx + 20, dy + 30, dw - 40, dh * 0.35, 8)
    rr(c, dx + 20, dy + dh * 0.48, dw - 40, dh * 0.4, 8)
    c.fill()
    circ(c, dx + dw - 24, dy + dh * 0.55, 9, "#FFD166")
    if wreath:
        c.set_line_width(16)
        src(c, "#2E7D5B")
        c.arc(dx + dw / 2, dy + 70, 34, 0, 2 * math.pi)
        c.stroke()
        circ(c, dx + dw / 2, dy + 104, 10, "#E63946")
    # door step
    src(c, "#B0B7C3")
    rr(c, dx - 20, BASE - 10, dw + 40, 26, 6)
    c.fill()
    if lights:
        bulb_string(c, roof_line(x0, x1, top, peak), t, seed=int(x0) % 5)


def glass(c, win, lit):
    wx, wy, ww, wh = win
    if lit:
        g = cairo.LinearGradient(0, wy, 0, wy + wh)
        g.add_color_stop_rgba(0, *hx("#FFE8A3"))
        g.add_color_stop_rgba(1, *hx("#FFC46B"))
        c.set_source(g)
    else:
        src(c, "#232B45")
    c.rectangle(wx, wy, ww, wh)
    c.fill()
    if lit:
        for sd, cx in ((1, wx), (-1, wx + ww)):
            src(c, "#C0392B")
            c.move_to(cx, wy)
            c.line_to(cx + sd * 56, wy)
            c.curve_to(cx + sd * 30, wy + wh * 0.5, cx + sd * 50, wy + wh * 0.8, cx + sd * 24, wy + wh)
            c.line_to(cx, wy + wh)
            c.close_path()
            c.fill()


def frame(c, win):
    wx, wy, ww, wh = win
    src(c, "#FFFFFF", 0.12)
    c.move_to(wx + 20, wy + wh); c.line_to(wx + 120, wy); c.line_to(wx + 160, wy)
    c.line_to(wx + 60, wy + wh); c.fill()
    src(c, "#F4F1EA")
    c.set_line_width(14)
    c.rectangle(wx, wy, ww, wh)
    c.stroke()
    c.set_line_width(8)
    c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh)
    c.move_to(wx, wy + wh / 2); c.line_to(wx + ww, wy + wh / 2)
    c.stroke()
    src(c, "#FFFFFF")
    rr(c, wx - 24, wy + wh + 2, ww + 48, 22, 10)
    c.fill()


def distant_row(c):
    rnd = random.Random(9)
    # snowy hill
    src(c, "#3E4C7A")
    c.move_to(0, 760); c.curve_to(300, 650, 700, 720, W, 640); c.line_to(W, BASE); c.line_to(0, BASE)
    c.close_path(); c.fill()
    x = -20
    while x < W:
        w = rnd.uniform(110, 160)
        base = 760 - (x / W) * 110 + 30
        h = rnd.uniform(70, 110)
        src(c, rnd.choice(["#56628F", "#4B5784", "#606C9A"]))
        c.rectangle(x, base - h, w, h + 40)
        c.fill()
        src(c, "#2F3A63")
        c.move_to(x - 10, base - h); c.line_to(x + w / 2, base - h - 50); c.line_to(x + w + 10, base - h)
        c.close_path(); c.fill()
        src(c, "#FFFFFF", 0.9)
        c.move_to(x - 10, base - h + 2); c.line_to(x + w / 2, base - h - 52); c.line_to(x + w + 10, base - h + 2)
        c.line_to(x + w / 2, base - h - 34); c.close_path(); c.fill()
        for k in range(2):
            src(c, "#FFD77A")
            c.rectangle(x + 18 + k * (w / 2), base - h + 24, 28, 26)
            c.fill()
        # tiny bulbs
        for k in range(6):
            bx = x + k * w / 5
            by = base - h + 4 - (min(k, 5 - k)) * 9
            circ(c, bx, by, 4, BULBS[(k + int(x)) % 5])
        x += w + rnd.uniform(10, 40)


def street_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, BASE)
    for o, col in ((0, "#151B3B"), (0.6, "#2C3E7A"), (1, "#5A5FA8")):
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    rnd = random.Random(2)
    for i in range(70):
        circ(c, rnd.uniform(0, W), rnd.uniform(0, 640), rnd.uniform(1.5, 4), "#FFFFFF", rnd.uniform(0.5, 0.95))
    rg = cairo.RadialGradient(170, 230, 30, 170, 230, 220)
    rg.add_color_stop_rgba(0, *hx("#FFF6D5", 0.5))
    rg.add_color_stop_rgba(1, *hx("#FFF6D5", 0))
    c.set_source(rg)
    c.paint()
    circ(c, 170, 230, 70, "#FFF6D5")
    distant_row(c)
    SW.pine(c, 520, BASE - 10, 380)
    # snowy yards
    src(c, "#E6EEF8")
    c.rectangle(0, BASE - 10, W, YG - BASE + 10)
    c.fill()
    # Nora's house (lit, lights)
    house(c, 10, 480, 740, "#F2C894", "#E2B47E", "#6D4C41", True, NWIN, (330, 800, 130, 400),
          lights=True, wreath=True)
    # Mrs. June's house (dark, drawn without lights; window content drawn per-scene)
    house(c, 570, 1070, 720, "#A9B8D0", "#97A7C2", "#5C5470", False, JWIN,
          (JDOOR[0], JDOOR[1], JDOOR[2], JDOOR[3]), lights=False)
    # sidewalk
    src(c, "#9AA6C4")
    c.rectangle(0, YG - 4, W, 150)
    c.fill()
    src(c, "#8792B3")
    c.set_line_width(4)
    for x in range(80, W, 170):
        c.move_to(x, YG - 4)
        c.line_to(x - 24, YG + 146)
    c.stroke()
    for x in range(0, W, 90):
        c.save(); c.translate(x + 30, YG + 2); c.scale(1, 0.25)
        circ(c, 0, 0, 40, "#FFFFFF", 0.7)
        c.restore()
    g = cairo.LinearGradient(0, YG + 146, 0, H)
    g.add_color_stop_rgba(0, *hx("#DDE6F3"))
    g.add_color_stop_rgba(1, *hx("#B9C6DE"))
    c.set_source(g)
    c.rectangle(0, YG + 146, W, H)
    c.fill()
    # walkway to June's door
    src(c, "#C7D1E3")
    c.move_to(JDOOR[0] - 10, BASE + 6); c.line_to(JDOOR[0] + JDOOR[2] + 10, BASE + 6)
    c.line_to(JDOOR[0] + JDOOR[2] + 50, YG); c.line_to(JDOOR[0] - 50, YG); c.close_path(); c.fill()
    for i in range(24):
        x, y = rnd.uniform(0, W), rnd.uniform(YG + 200, H)
        c.save(); c.translate(x, y); c.scale(1, 0.25)
        circ(c, 0, 0, rnd.uniform(40, 90), "#A9B8D3", 0.5)
        c.restore()
    return s


def mini_tree(c, x, base, h, t, lit=1.0, stars=0, topper=0.0, pot=True):
    """potted tree; base = bottom of pot"""
    ph = 70 if pot else 0
    SW.pine(c, x, base - ph + 40, h, snow=False)
    # ornaments / lights
    rnd = random.Random(3)
    pts = []
    for i in range(14):
        v = rnd.uniform(0.18, 0.85)
        yy = base - ph - v * h * 0.95
        half = (1 - v) * h * 0.36 + 10
        pts.append((x + rnd.uniform(-half * 0.8, half * 0.8), yy))
    if lit > 0:
        for i, (px, py) in enumerate(pts):
            col = BULBS[i % 5]
            tw = 0.7 + 0.3 * math.sin(t * 5 + i * 1.9)
            rg = cairo.RadialGradient(px, py, 1, px, py, 22)
            rg.add_color_stop_rgba(0, *hx(col, 0.6 * lit * tw))
            rg.add_color_stop_rgba(1, *hx(col, 0))
            c.set_source(rg)
            c.arc(px, py, 22, 0, 2 * math.pi)
            c.fill()
            circ(c, px, py, 6, col, lit)
    rnd = random.Random(8)
    for i in range(stars):
        v = 0.15 + (i * 0.37 % 0.7)
        yy = base - ph - v * h * 0.95
        half = (1 - v) * h * 0.34
        star(c, x + ((i * 0.618) % 1 - 0.5) * 1.6 * half, yy + 10, 18 * h / 520 + 6, "#FFE135",
             rot=math.sin(t * 2 + i) * 0.15)
    if topper > 0:
        k = back_out(topper)
        star(c, x, base - ph - h * 0.98 - 10, 40 * k * h / 520 + 1, "#FFE135", rot=math.sin(t * 2) * 0.1)
    if pot:
        src(c, "#C0392B")
        c.move_to(x - 70, base - ph); c.line_to(x + 70, base - ph); c.line_to(x + 52, base)
        c.line_to(x - 52, base); c.close_path(); c.fill()
        src(c, "#A93226")
        rr(c, x - 78, base - ph - 6, 156, 22, 8)
        c.fill()


def june_window(c, t, lit, who="sad", tree=False):
    wx, wy, ww, wh = JWIN
    glass(c, JWIN, lit)
    c.save()
    c.rectangle(wx, wy, ww, wh)
    c.clip()
    if tree:
        mini_tree(c, wx + 80, wy + wh + 20, 200, t, lit=1.0, stars=6, topper=1.0, pot=False)
    if who:
        mood = {"sad": "busy", "happy": "happy", "laugh": "laugh"}[who]
        hands = adult(c, wx + (175 if tree else ww / 2), wy + 115 + 430 * 0.62, t, JUNE, s=0.62,
                      mood=mood, face=0 if not tree else -1)
        if who == "laugh":
            # waving hand
            hx_, hy_ = wx + 225, wy + 70 + math.sin(t * 7) * 10
            src(c, JUNE["shirt"]); c.set_line_width(15)
            c.move_to(wx + 200, wy + 150); c.line_to(hx_, hy_); c.stroke()
            circ(c, hx_, hy_, 11, JUNE["skin"])
    if not lit:
        src(c, "#151B3B", 0.45)
        c.paint()
    c.restore()
    frame(c, JWIN)


SNOW = SW.Snow(55, 4)


def world(c, t, jlit=False, jwho="sad", jtree=False):
    c.set_source_surface(BG, 0, 0)
    c.paint()
    if jlit:
        x0, x1, top = 570, 1070, 720
        bulb_string(c, roof_line(x0, x1, top, top - 190), t, seed=3)
    june_window(c, t, jlit, jwho, jtree)


# ------------------------------------------------------------------ scenes
def t1(c, t):
    c.save()
    z = lerp(1.0, 1.25, ease(t / 4.5))
    cx, cy = lerp(540, 720, ease(t / 4.5)), lerp(960, 960, ease(t / 4.5))
    camera(c, cx, cy, z)
    world(c, t)
    c.restore()
    SNOW.draw(c, t)
    wx, wy = scr(JWIN[0] + JWIN[2] / 2, JWIN[1] + 40, cx, cy, z)
    label_at(c, t, LAB[0], 330, 470, wx - 40, wy - 40, t0=1.2)
    overlay(c, t, CAP[0], cap_y=CAPY)


def t2(c, t):
    c.save()
    z = lerp(1.3, 1.4, ease(t / 4.5))
    cx, cy = 480, 1100
    camera(c, cx, cy, z)
    world(c, t)
    adult(c, 170, FEET, t, MOM, face=1, mood="happy")
    kid(c, 340, FEET, t, NORA, face=1, mood="worried" if t < 2.6 else "happy")
    SC.beanie(c, 340, FEET, 1.0, "#FFE135")
    c.restore()
    SNOW.draw(c, t + 4)
    nx, ny = scr(340, FEET - 380, cx, cy, z)
    if t < 2.5:
        label_at(c, t, LAB[1], 200, 520, nx - 20, ny - 10, t0=0.9)
    if t > 2.6:
        k = back_out((t - 2.6) / 0.4)
        bx, by = scr(390, FEET - 470, cx, cy, z)
        put(c, IDEA, bx + 40, by - 60, k, min(1, (t - 2.6) / 0.15))
    overlay(c, t, CAP[1], cap_y=CAPY)


def kitchen_bg():
    s = SC.room_bg()
    c = cairo.Context(s)
    wx, wy, ww, wh = 620, 420, 340, 400
    g = cairo.LinearGradient(0, wy, 0, wy + wh)
    g.add_color_stop_rgba(0, *hx("#1C2550"))
    g.add_color_stop_rgba(1, *hx("#3D4F8F"))
    c.set_source(g)
    c.rectangle(wx + 9, wy + 9, ww - 18, wh - 18)
    c.fill()
    rnd = random.Random(4)
    for i in range(14):
        circ(c, wx + rnd.uniform(20, ww - 20), wy + rnd.uniform(20, wh * 0.6), rnd.uniform(2, 4), "#FFFFFF", 0.8)
    src(c, "#E6EEF8")
    c.move_to(wx + 9, wy + wh - 9)
    c.curve_to(wx + 100, wy + wh - 90, wx + 220, wy + wh - 40, wx + ww - 9, wy + wh - 80)
    c.line_to(wx + ww - 9, wy + wh - 9)
    c.close_path(); c.fill()
    src(c, "#FFFFFF")
    c.set_line_width(10)
    c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh)
    c.move_to(wx, wy + wh / 2); c.line_to(wx + ww, wy + wh / 2)
    c.stroke()
    return s


TABLE_TOP = 1250


def table(c):
    src(c, "#8D5B3A")
    rr(c, 90, TABLE_TOP, 900, 46, 12)
    c.fill()
    src(c, "#6E4429")
    c.rectangle(130, TABLE_TOP + 40, 36, 330)
    c.rectangle(914, TABLE_TOP + 40, 36, 330)
    c.fill()
    src(c, "#A06A45")
    rr(c, 90, TABLE_TOP, 900, 16, 8)
    c.fill()


def scissors(c, x, y, t):
    a = 0.25 + math.sin(t * 10) * 0.15
    src(c, "#ADB5BD")
    c.set_line_width(8)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        c.move_to(x, y)
        c.line_to(x + math.cos(-math.pi / 2 + sd * a) * 70, y + math.sin(-math.pi / 2 + sd * a) * 70)
    c.stroke()
    for sd in (-1, 1):
        src(c, "#E63946")
        c.set_line_width(7)
        c.arc(x - sd * 18, y + 26, 14, 0, 2 * math.pi)
        c.stroke()


def t3(c, t):
    c.save()
    z = lerp(1.15, 1.25, ease(t / 4.5))
    cx, cy = 540, 1150
    camera(c, cx, cy, z)
    c.set_source_surface(KITCHEN, 0, 0)
    c.paint()
    adult(c, 790, 1470, t, MOM, face=-1, mood="laugh")
    kid(c, 420, 1385, t, NORA, face=1, mood="happy")
    table(c)
    # paper sheets and hands
    src(c, "#FFF6D5")
    c.save(); c.translate(460, TABLE_TOP + 6); c.scale(1, 0.3); rr(c, -110, -120, 220, 240, 10); c.restore()
    c.fill()
    circ(c, 380, TABLE_TOP + 2, 15, NORA["skin"])
    circ(c, 500, TABLE_TOP - 6, 15, NORA["skin"])
    scissors(c, 520, TABLE_TOP - 10, t)
    # stars piling up on the table
    n = min(20, int(t / 4.0 * 20) + 2)
    rnd = random.Random(6)
    for i in range(n):
        sx = rnd.uniform(160, 920)
        if 330 < sx < 600:
            sx += 290
        sx = min(sx, 940)
        star(c, sx, TABLE_TOP - 18 - rnd.uniform(0, 12), 26, rnd.choice(["#FFE135", "#FFD166", "#FFF3B0"]),
             rot=rnd.uniform(-0.4, 0.4))
    c.restore()
    cnt = LS.text_surface(f"x{n}", 74, "#FFE135", stroke=9)
    put(c, cnt, 880, 430, 1.0 + 0.08 * math.sin(t * 8), 1.0)
    overlay(c, t, CAP[2], cap_y=CAPY)


def t4(c, t):
    c.save()
    z = 1.3
    walk = t < 3.0
    mx = lerp(80, 620, ease(min(1, t / 3.0)))
    cx, cy = mx + 230, 1100
    camera(c, cx, cy, z)
    world(c, t)
    # Mom carrying the tree
    adult(c, mx, FEET, t, MOM, walk=walk, face=1, mood="happy")
    mini_tree(c, mx + 105, FEET - 150, 200, t, lit=0, pot=True)
    # Nora carrying a box of stars
    nx = mx + 250
    hands = kid(c, nx, FEET, t, NORA, pose="carry", walk=walk, face=1, mood="happy", ph0=1.0)
    SC.beanie(c, nx, FEET - (abs(math.sin(t * 9 + 1.0)) * 12 if walk else 0), 1.0, "#FFE135")
    bx = (hands[0][0] + hands[1][0]) / 2
    by = hands[0][1]
    src(c, "#C08552")
    rr(c, bx - 60, by - 40, 120, 70, 8)
    c.fill()
    for k in range(4):
        star(c, bx - 40 + k * 27, by - 44, 16, "#FFE135", rot=k * 0.3)
    for p in hands:
        circ(c, p[0], p[1], 14, NORA["skin"])
    c.restore()
    SNOW.draw(c, t + 8)
    if t > 3.2:
        k = back_out((t - 3.2) / 0.35)
        dx, dy = scr(JDOOR[0] + JDOOR[2] / 2, JDOOR[1] + 120, cx, cy, z)
        put(c, KNOCK, min(dx, W - 200), dy - 60, k, min(1, (t - 3.2) / 0.15))
    overlay(c, t, CAP[3], cap_y=CAPY)


def t5(c, t):
    c.save()
    z = lerp(1.7, 1.8, ease(t / 4.5))
    cx, cy = 830, 1040
    camera(c, cx, cy, z)
    world(c, t, jwho=None)
    dx, dy, dw, dh = JDOOR
    # open doorway with warm light
    g = cairo.LinearGradient(0, dy, 0, dy + dh)
    g.add_color_stop_rgba(0, *hx("#FFE8A3"))
    g.add_color_stop_rgba(1, *hx("#FFC46B"))
    c.set_source(g)
    rr(c, dx, dy, dw, dh, 14)
    c.fill()
    adult(c, dx + dw / 2, BASE + 6, t, JUNE, s=0.82, face=-1, mood="open" if t > 0.5 else "happy")
    hy_ = BASE + 6 - 430 * 0.82 + 30
    # happy tears
    for sd in (-1, 1):
        ty = hy_ - 10 + ((t * 40) % 40)
        src(c, "#7CC4EE")
        c.move_to(dx + dw / 2 + sd * 18 - 6, ty)
        c.curve_to(dx + dw / 2 + sd * 18 - 14, ty + 14, dx + dw / 2 + sd * 18 + 2, ty + 14,
                   dx + dw / 2 + sd * 18 - 6, ty)
        c.fill()
    # open door panel
    src(c, "#5B3A29")
    c.move_to(dx + dw, dy); c.line_to(dx + dw + 40, dy + 20); c.line_to(dx + dw + 40, dy + dh - 10)
    c.line_to(dx + dw, dy + dh); c.close_path(); c.fill()
    # Nora + Mom on the walkway (seen from the side)
    adult(c, 640, 1335, t, MOM, s=0.85, face=1, mood="happy")
    mini_tree(c, 715, 1335 - 140, 180, t, lit=0)
    kid(c, 815, 1340, t, NORA, s=0.85, face=1, mood="laugh", pose="jump" if t > 1.4 else "stand")
    SC.beanie(c, 815, 1340 - (abs(math.sin(t * 6)) * 30 * 0.85 if t > 1.4 else 0), 0.85, "#FFE135")
    c.restore()
    SNOW.draw(c, t + 12)
    if t > 1.0:
        hearts_up(c, t - 1.0, 1250, 7, 6, 560, 1000)
    jx, jy = scr(dx + dw / 2 + 20, hy_ - 10, cx, cy, z)
    label_at(c, t, LAB[4], 300, 430, jx - 30, jy - 30, t0=1.3)
    overlay(c, t, CAP[4], cap_y=CAPY)


def living_bg():
    s = kitchen_bg()
    c = cairo.Context(s)
    # cover the framed picture with a different one: a cat portrait
    src(c, "#7D5A50")
    rr(c, 150, 380, 220, 170, 10)
    c.fill()
    src(c, "#E8F1F2")
    c.rectangle(166, 396, 188, 138)
    c.fill()
    circ(c, 260, 480, 40, "#F4A261")
    for sd in (-1, 1):
        c.move_to(260 + sd * 36, 460); c.line_to(260 + sd * 30, 420); c.line_to(260 + sd * 10, 448)
        c.close_path(); src(c, "#F4A261"); c.fill()
        circ(c, 260 + sd * 14, 478, 5, "#2B2D42")
    return s


def t6(c, t):
    c.save()
    z = lerp(1.1, 1.18, ease(t / 4.5))
    cx, cy = 540, 1080
    camera(c, cx, cy, z)
    c.set_source_surface(LIVING, 0, 0)
    c.paint()
    on = ease((t - 2.4) / 0.4) if t > 2.4 else 0
    if on > 0:
        rg = cairo.RadialGradient(540, 1100, 40, 540, 1100, 600)
        rg.add_color_stop_rgba(0, *hx("#FFD98A", 0.45 * on))
        rg.add_color_stop_rgba(1, *hx("#FFD98A", 0))
        c.set_source(rg)
        c.paint()
    adult(c, 840, 1480, t, JUNE, face=-1, mood="laugh" if t > 2.4 else "happy")
    stars = min(10, int(t / 2.2 * 10))
    mini_tree(c, 540, 1470, 560, t, lit=on, stars=stars, topper=min(1, max(0, (t - 2.6) / 0.5)))
    hands = kid(c, 330, 1480, t, NORA, pose="cheer" if t > 2.6 else "reach", face=1,
                mood="laugh" if t > 2.6 else "happy")
    if t <= 2.6:
        star(c, hands[0][0] + 10, hands[0][1] - 10, 20, "#FFE135", rot=math.sin(t * 6) * 0.2)
    c.restore()
    if t > 2.6:
        R.leaves  # noqa
        for i in range(8):
            a = i * math.pi / 4 + t
            sx, sy = scr(540 + math.cos(a) * 90, 1470 - 70 - 560 * 0.98 - 10 + math.sin(a) * 90, cx, cy, z)
            star(c, sx, sy, 10, "#FFFFFF", a=max(0, 1 - (t - 2.6) / 1.6))
    overlay(c, t, CAP[5], cap_y=CAPY)


def t7(c, t):
    c.save()
    z = lerp(1.05, 1.15, ease(t / 5))
    cx, cy = 600, 1000
    camera(c, cx, cy, z)
    world(c, t, jlit=True, jwho="laugh", jtree=True)
    # window glow spilling out
    wx, wy, ww, wh = JWIN
    rg = cairo.RadialGradient(wx + ww / 2, wy + wh / 2, 60, wx + ww / 2, wy + wh / 2, 330)
    rg.add_color_stop_rgba(0, *hx("#FFD98A", 0.35))
    rg.add_color_stop_rgba(1, *hx("#FFD98A", 0))
    c.set_source(rg)
    c.paint()
    adult(c, 260, FEET, t, MOM, face=1, mood="laugh")
    hands = kid(c, 430, FEET, t, NORA, face=1, mood="laugh", pose="cheer")
    SC.beanie(c, 430, FEET, 1.0, "#FFE135")
    c.restore()
    SNOW.draw(c, t + 16)
    if t > 1.2:
        hearts_up(c, t - 1.2, 1300, 4, 9, 200, 900)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("EVERY HOUSE ON", WHT), ("THE STREET GLOWED...", WHT), ("EXCEPT ONE*", YEL)], size=78),
    caption_img([("NORA, 7, KNEW SHE'D", WHT), ("BE ALONE FOR", WHT), ("CHRISTMAS*", YEL)], size=80),
    caption_img([("SO SHE MADE", WHT), ("20 PAPER STARS*", YEL)]),
    caption_img([("AND CARRIED A LITTLE", WHT), ("TREE NEXT DOOR*", YEL)], size=80),
    caption_img([("SHE HADN'T HAD A TREE", WHT), ("IN 10 YEARS*", YEL)], size=78),
    caption_img([("THEY DECORATED IT", WHT), ("TOGETHER*", YEL)]),
    caption_img([("NOW HER WINDOW", WHT), ("GLOWS THE BRIGHTEST*", YEL)], size=80),
]
LAB = [label_img("*mrs. june, 80*"), label_img("*nora, 7*"), None, None, label_img("*happy tears*"),
       None, None]

SCENES = [("t1", 4.5, t1), ("t2", 4.5, t2), ("t3", 4.5, t3), ("t4", 4.5, t4), ("t5", 4.5, t5),
          ("t6", 4.5, t6), ("t7", 5.0, t7)]


MUSIC = dict(bpm=78, dur=31.5,
             prog=[[65, 69, 72, 77], [62, 65, 69, 74], [58, 62, 65, 70], [60, 64, 67, 72]],
             mel=[81, 79, 77, 79, 81, 84, 81, 79, 77, 77, 74, 77, 79, 81, 79, 77,
                  74, 77, 79, 82, 81, 79, 77, 74, 76, 77, 79, 81, 79, 77, 76, 72])


def music():
    """tools/music.py with this story's tempo, chords and melody"""
    code = open(os.path.join(os.path.dirname(HERE), "music.py")).read()
    code = code.replace("DUR=31.5", f"DUR={MUSIC['dur']}")
    code = code.replace("bpm=84", f"bpm={MUSIC['bpm']}")
    code = re.sub(r"^prog=.*$", "prog=" + repr(MUSIC["prog"]), code, flags=re.M)
    code = re.sub(r"^mel=.*$", "mel=" + repr(MUSIC["mel"]), code, flags=re.M)
    os.environ["OUT"] = OUTDIR
    exec(compile(code, "music.py", "exec"), {"__name__": "music"})


def mux():
    lst = f"{OUTDIR}/list.txt"
    with open(lst, "w") as f:
        for name, _, _ in SCENES:
            f.write(f"file '{OUTDIR}/{name}.mp4'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", f"{OUTDIR}/music.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", f"{OUTDIR}/{SLUG}.mp4"], check=True)
    print("muxed", f"{OUTDIR}/{SLUG}.mp4")


def _bubble(txt, size=58, col="#E63946"):
    ts = LS.text_surface(txt, size, col, path=HAND)
    w, h = ts.get_width() + 60, ts.get_height() + 40
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h + 36)
    c = cairo.Context(s)
    src(c, "#FFFFFF")
    rr(c, 4, 4, w - 8, h - 8, 30)
    c.fill()
    c.move_to(40, h - 10); c.line_to(24, h + 32); c.line_to(80, h - 10)
    c.close_path(); c.fill()
    src(c, "#2B2D42")
    c.set_line_width(5)
    rr(c, 4, 4, w - 8, h - 8, 30)
    c.stroke()
    c.set_source_surface(ts, 30, 20)
    c.paint()
    return s


BG = street_bg()
KITCHEN = kitchen_bg()
LIVING = living_bg()
IDEA = _bubble("I have an idea!")
KNOCK = LS.text_surface("knock knock!", 62, "#FFFFFF", path=HAND, stroke=7)

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
    if mode == "music":
        music()
        sys.exit()
    if mode == "mux":
        mux()
        sys.exit()
    if mode == "at":
        fn = dict((n, f) for n, _, f in SCENES)[sys.argv[2]]
        R.still(f"{sys.argv[2]}_at", float(sys.argv[3]), fn)
        sys.exit()
    for name, dur, fn in SCENES:
        if len(sys.argv) > 2 and name not in sys.argv[2:]:
            continue
        if mode == "stills":
            R.still(name, dur * 0.8, fn)
        else:
            R.render_scene(name, dur, fn)
            print("done", name, flush=True)
