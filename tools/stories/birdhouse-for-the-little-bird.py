"""Story: they built a new home for the little bird.
A storm knocks a little bird's nest out of the old tree. Noah, 7, finds her alone in the grass;
he and Dad build a birdhouse, Noah paints it with hearts, they hang it in the tree, she moves in
right away, and now her babies sing to him every morning.
Usage: python3 birdhouse-for-the-little-bird.py stills | render [scene..] | mux | at <scene> <t>
"""
import sys, os, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_bird")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "they-built-a-new-home-for-the-little-bird"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), adult(), hearts_up(), label_at(), scr(), text_surface()
kid, adult, hearts_up, label_at, scr = LS.kid, LS.adult, LS.hearts_up, LS.label_at, LS.scr

CAPY = 1650
YG = 1330  # fence base / lawn line
FEET = 1430  # feet line on the grass
TRUNK_X = 840
BRANCH_Y = 760
BH_X, BH_TOP = 560, 800  # birdhouse apex when hanging

NOAH = dict(skin="#E0AC69", hair="#3B2416", shirt="#FFB703", stripe="#FB8500", pants="#3D405B",
            boy=True)
NOAH_PJ = dict(NOAH, shirt="#8ECAE6", stripe="#FFFFFF", pants="#8ECAE6")
DAD = dict(skin="#E0AC69", hair="#3B2416", shirt="#2A9D8F", pants="#3D405B", moustache=True)
WOOD, WOOD_D = "#D9A066", "#B57F45"
PAINT = "#4D96FF"


# ------------------------------------------------------------------ backgrounds
def yard_bg(kind="day"):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    if kind == "storm":
        sky = [(0, "#8FA3B8"), (0.6, "#B8C7D6"), (1, "#DCE4EC")]
    elif kind == "morning":
        sky = [(0, "#FFD6A5"), (0.5, "#FFE8C2"), (1, "#FFF6E0")]
    else:
        sky = [(0, "#4FB3E8"), (0.6, "#9BE0F5"), (1, "#E0F7FF")]
    g = cairo.LinearGradient(0, 0, 0, YG)
    for o, col in sky:
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    if kind != "storm":
        sx, sy = (220, 420) if kind == "morning" else (200, 300)
        rg = cairo.RadialGradient(sx, sy, 40, sx, sy, 400)
        rg.add_color_stop_rgba(0, *hx("#FFF4B0", 0.9))
        rg.add_color_stop_rgba(1, *hx("#FFF4B0", 0))
        c.set_source(rg)
        c.paint()
        circ(c, sx, sy, 85, "#FFF4B0")
    ccol = "#9AA9B8" if kind == "storm" else "#FFFFFF"
    for cx, cy, sc in ((420, 260, 1.0), (760, 180, 0.9), (60, 520, 0.7)):
        for dx, dy, r in ((0, 0, 50), (50, -20, 62), (105, 5, 46), (50, 22, 46)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, ccol, 0.9)
    # house corner on the left
    src(c, "#F7EDE2")
    c.rectangle(0, 820, 230, YG - 820)
    c.fill()
    src(c, "#E9DCCB")
    for yy in range(840, YG, 50):
        c.rectangle(0, yy, 230, 4)
    c.fill()
    src(c, "#9C6644")
    c.move_to(-40, 820)
    c.line_to(270, 820)
    c.line_to(120, 700)
    c.line_to(-40, 700)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF")
    rr(c, 50, 900, 130, 140, 8)
    c.fill()
    src(c, "#FFE8A3" if kind == "morning" else "#DFF4FF")
    rr(c, 60, 910, 110, 120, 6)
    c.fill()
    # fence
    src(c, "#C68B59")
    c.rectangle(230, YG - 200, W, 18)
    c.rectangle(230, YG - 90, W, 18)
    c.fill()
    for x in range(240, W, 70):
        src(c, "#D9A066")
        c.move_to(x, YG)
        c.line_to(x, YG - 230)
        c.line_to(x + 28, YG - 256)
        c.line_to(x + 56, YG - 230)
        c.line_to(x + 56, YG)
        c.close_path()
        c.fill()
    # tree trunk + canopy + branch
    src(c, "#7A4E33")
    c.move_to(TRUNK_X - 50, FEET - 30)
    c.curve_to(TRUNK_X - 30, 1000, TRUNK_X - 40, 700, TRUNK_X - 30, 420)
    c.line_to(TRUNK_X + 40, 420)
    c.curve_to(TRUNK_X + 40, 700, TRUNK_X + 30, 1000, TRUNK_X + 60, FEET - 30)
    c.close_path()
    c.fill()
    rnd = random.Random(4)
    cols = ["#5DB443", "#6FBF4F", "#4E9F3D", "#7CCB5B"]
    for i in range(22):
        ang = rnd.uniform(0, 2 * math.pi)
        d = rnd.uniform(0, 210)
        circ(c, TRUNK_X - 60 + math.cos(ang) * d * 1.4, 430 + math.sin(ang) * d * 0.7,
             rnd.uniform(80, 130), cols[i % 4])
    src(c, "#7A4E33")
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(34)
    c.move_to(TRUNK_X, BRANCH_Y + 60)
    c.curve_to(TRUNK_X - 120, BRANCH_Y + 10, 560, BRANCH_Y - 10, 400, BRANCH_Y - 30)
    c.stroke()
    for lx, ly in ((410, BRANCH_Y - 60), (470, BRANCH_Y - 50), (440, BRANCH_Y - 80)):
        circ(c, lx, ly, 34, "#6FBF4F")
    # grass
    g = cairo.LinearGradient(0, YG, 0, H)
    g.add_color_stop_rgba(0, *hx("#8BCF6A"))
    g.add_color_stop_rgba(1, *hx("#5DB443"))
    c.set_source(g)
    c.rectangle(0, YG, W, H)
    c.fill()
    src(c, "#7A4E33")
    c.move_to(TRUNK_X - 70, FEET - 20)
    c.curve_to(TRUNK_X - 40, FEET - 60, TRUNK_X + 50, FEET - 60, TRUNK_X + 80, FEET - 20)
    c.fill()
    for i in range(45):
        x, y = rnd.uniform(0, W), rnd.uniform(YG + 40, H)
        src(c, "#4E9F3D", 0.8)
        c.set_line_width(5)
        for dx in (-10, 0, 10):
            c.move_to(x, y)
            c.line_to(x + dx * 1.5, y - 22)
        c.stroke()
    if kind == "storm":
        for i in range(6):
            x, y = rnd.uniform(60, W - 60), rnd.uniform(YG + 160, H - 80)
            c.save()
            c.translate(x, y)
            c.scale(1, 0.22)
            circ(c, 0, 0, rnd.uniform(60, 110), "#9EC9E2", 0.7)
            c.restore()
        src(c, "#7A4E33")
        c.set_line_width(8)
        for i in range(7):
            x, y = rnd.uniform(60, W - 60), rnd.uniform(YG + 100, H - 60)
            a = rnd.uniform(0, math.pi)
            c.move_to(x, y)
            c.line_to(x + math.cos(a) * 60, y + math.sin(a) * 20)
            c.stroke()
    else:
        for i in range(14):
            x, y = rnd.uniform(40, W - 40), rnd.uniform(YG + 80, H - 40)
            for k in range(5):
                a = k * 2 * math.pi / 5
                circ(c, x + math.cos(a) * 10, y + math.sin(a) * 10, 8, rnd.choice(["#FFFFFF", "#FFD6E0"]))
            circ(c, x, y, 6, "#FFD166")
    return s


def garage_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#CDE3EA")
    c.paint()
    src(c, "#BCD5DE")
    for y in range(0, 1420, 120):
        c.rectangle(0, y, W, 6)
    c.fill()
    # pegboard
    src(c, "#D9B48F")
    rr(c, 150, 520, 780, 420, 16)
    c.fill()
    src(c, "#B8926B")
    for x in range(190, 900, 40):
        for y in range(550, 920, 40):
            circ(c, x, y, 4, "#B8926B")
    # tool silhouettes
    src(c, "#6C757D")
    c.set_line_width(14)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(260, 600); c.line_to(260, 820); c.stroke()
    rr(c, 220, 590, 80, 40, 8); c.fill()  # hammer
    c.move_to(420, 600); c.line_to(420, 840); c.stroke()  # screwdriver
    rr(c, 404, 580, 32, 90, 12); c.fill()
    src(c, "#E63946")
    rr(c, 404, 580, 32, 90, 12); c.fill()
    src(c, "#6C757D")
    c.arc(600, 700, 70, 0, 2 * math.pi); c.set_line_width(16); c.stroke()  # tape coil
    src(c, "#FFB703")
    rr(c, 720, 620, 150, 70, 14); c.fill()  # saw handle
    src(c, "#ADB5BD")
    c.move_to(780, 690); c.line_to(870, 690); c.line_to(860, 880); c.line_to(790, 880); c.close_path(); c.fill()
    # window
    src(c, "#FFFFFF")
    rr(c, 680, 200, 280, 220, 10)
    c.fill()
    src(c, "#9BE0F5")
    rr(c, 694, 214, 252, 192, 6)
    c.fill()
    circ(c, 760, 330, 60, "#6FBF4F")
    circ(c, 850, 300, 70, "#5DB443")
    # light
    src(c, "#495057")
    c.rectangle(300, 0, 6, 200)
    c.fill()
    c.move_to(240, 260); c.line_to(366, 260); c.line_to(330, 190); c.line_to(276, 190); c.close_path()
    c.fill()
    rg = cairo.RadialGradient(303, 280, 10, 303, 280, 300)
    rg.add_color_stop_rgba(0, *hx("#FFF4B0", 0.7))
    rg.add_color_stop_rgba(1, *hx("#FFF4B0", 0))
    c.set_source(rg)
    c.paint()
    # floor
    src(c, "#9AA5B1")
    c.rectangle(0, 1420, W, H - 1420)
    c.fill()
    src(c, "#8794A1")
    c.rectangle(0, 1420, W, 16)
    c.fill()
    return s


# ------------------------------------------------------------------ props
def bird(c, x, y, s=1.0, face=1, flap=0.0, mood="happy", perched=True, body="#8D6E63",
         belly="#FF8C42"):
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    if perched:
        src(c, "#E09F3E")
        c.set_line_width(5)
        for lx in (-8, 10):
            c.move_to(lx, 26)
            c.line_to(lx, 44)
            c.stroke()
    src(c, body)
    c.move_to(-38, -4)
    c.line_to(-80, -26 if mood != "sad" else 6)
    c.line_to(-74, 10 if mood != "sad" else 26)
    c.close_path()
    c.fill()
    c.save()
    c.scale(1.25, 1)
    circ(c, 0, 0, 36, body)
    c.restore()
    circ(c, 10, 8, 26, belly)
    circ(c, 30, -30, 28, body)
    circ(c, 30, -16, 18, belly)
    # wing
    c.save()
    c.translate(-8, -6)
    c.rotate(-flap * 1.1)
    c.scale(1, 0.6)
    circ(c, -10, 0, 30, "#6D4C41")
    c.restore()
    # beak + eye
    src(c, "#FFB703")
    c.move_to(54, -34)
    c.line_to(76, -28)
    c.line_to(54, -22)
    c.close_path()
    c.fill()
    if mood == "laugh":
        src(c, "#2B2D42")
        c.set_line_width(4)
        c.arc(38, -32, 6, math.pi * 1.1, math.pi * 1.9)
        c.stroke()
    else:
        circ(c, 38, -34, 7, "#2B2D42")
        circ(c, 40, -36, 2.5, "#FFFFFF")
    if mood == "sad":
        src(c, "#6D4C41")
        c.set_line_width(4)
        c.move_to(28, -48)
        c.line_to(46, -44)
        c.stroke()
        src(c, "#7CC4EE")
        c.move_to(36, -24)
        c.curve_to(30, -12, 42, -12, 36, -24)
        c.fill()
    else:
        circ(c, 28, -18, 6, "#F28482", 0.7)
    c.restore()


def baby(c, x, y, t, i, s=1.0):
    open_ = (math.sin(t * 6 + i * 2) > 0)
    c.save()
    c.translate(x, y + math.sin(t * 6 + i * 2) * 3)
    c.scale(s, s)
    circ(c, 0, 0, 24, "#BCAAA4")
    for dx in (-10, 0, 10):
        circ(c, dx, -22, 6, "#BCAAA4")
    for sd in (-1, 1):
        circ(c, sd * 9, -4, 4.5, "#2B2D42")
    circ(c, -16, 6, 4, "#F28482", 0.7)
    circ(c, 16, 6, 4, "#F28482", 0.7)
    src(c, "#FFD166")
    if open_:
        c.move_to(-10, 6); c.line_to(10, 6); c.line_to(0, 14); c.close_path(); c.fill()
        c.move_to(-10, 8); c.line_to(10, 8); c.line_to(0, 22); c.close_path(); c.fill()
        src(c, "#E76F51")
        c.move_to(-6, 10); c.line_to(6, 10); c.line_to(0, 16); c.close_path(); c.fill()
    else:
        c.move_to(-9, 6); c.line_to(9, 6); c.line_to(0, 16); c.close_path(); c.fill()
    c.restore()


def nest(c, x, y, s=1.0, broken=True):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(0.5 if broken else 0)
    c.save()
    c.scale(1, 0.45)
    circ(c, 0, 0, 80, "#8B5A3C")
    circ(c, 0, -18, 60, "#5E3B26")
    c.restore()
    src(c, "#A0693E")
    c.set_line_width(5)
    r = random.Random(9)
    for i in range(14):
        a = r.uniform(0, math.pi)
        c.move_to(-80 + r.uniform(0, 160), r.uniform(-10, 30))
        c.line_to(-80 + r.uniform(0, 160) + math.cos(a) * 40, r.uniform(-10, 30))
        c.stroke()
    c.restore()
    if broken:
        src(c, "#A0693E")
        c.set_line_width(5)
        for dx, dy in ((-130, 20), (110, 30), (150, -6), (-90, 50)):
            c.move_to(x + dx, y + dy)
            c.line_to(x + dx + 40, y + dy - 10)
            c.stroke()


def birdhouse(c, x, top, s=1.0, paint=1.0, build=1.0, hearts=True, hole=None, string=False):
    """x centre, top = roof apex"""
    c.save()
    c.translate(x, top)
    c.scale(s, s)
    if string:
        src(c, "#5E3B26")
        c.set_line_width(4)
        c.move_to(0, 0)
        c.line_to(0, -(top - BRANCH_Y) / s)
        c.stroke()
    bw, by0, by1 = 150, 70, 240

    def body(col, col_d):
        src(c, col)
        c.rectangle(-bw / 2, by0, bw, by1 - by0)
        c.fill()
        src(c, col_d)
        c.rectangle(-bw / 2, by1 - 14, bw, 14)
        c.fill()

    walls = ease((build - 0.15) / 0.3)
    roof = ease((build - 0.55) / 0.35)
    if build < 1:
        # back panel (darker) always there while building
        src(c, WOOD_D)
        c.rectangle(-bw / 2 + 10, by0 + 10, bw - 20, by1 - by0 - 10)
        c.fill()
    if walls > 0:
        c.save()
        c.translate(0, (1 - walls) * 80)
        c.push_group()
        body(WOOD, WOOD_D)
        if paint > 0:
            c.save()
            c.rectangle(-bw / 2 - 40, -40, (bw + 80) * paint, by1 + 60)
            c.clip()
            body(PAINT, "#3A7BD5")
            if hearts:
                heart(c, -42, 200, 26, "#FF6B8B")
                heart(c, 44, 200, 26, "#FF6B8B")
                heart(c, 0, 116 + 92, 18, "#FFD166")
            c.restore()
        circ(c, 0, 140, 30, "#3B2416")
        c.pop_group_to_source()
        c.paint_with_alpha(min(1, walls * 1.5))
        if hole:
            hole(c)
        # perch
        src(c, "#7A4E33")
        rr(c, -8, 180, 16, 26, 4)
        c.fill()
        c.restore()
    if roof > 0:
        c.save()
        c.translate(0, -(1 - roof) * 160)
        col = "#E63946" if paint > 0.5 else WOOD_D
        src(c, col)
        c.move_to(-bw / 2 - 26, by0 + 16)
        c.line_to(0, 0)
        c.line_to(bw / 2 + 26, by0 + 16)
        c.line_to(bw / 2 + 26, by0 + 34)
        c.line_to(0, 18)
        c.line_to(-bw / 2 - 26, by0 + 34)
        c.close_path()
        c.fill()
        src(c, PAINT if paint > 0.5 else WOOD)
        c.move_to(-bw / 2, by0 + 22)
        c.line_to(0, 24)
        c.line_to(bw / 2, by0 + 22)
        c.close_path()
        c.fill()
        c.restore()
    c.restore()


def hammer(c, hx_, hy_, ang):
    c.save()
    c.translate(hx_, hy_)
    c.rotate(ang)
    src(c, "#A0693E")
    rr(c, -8, -90, 16, 110, 6)
    c.fill()
    src(c, "#6C757D")
    rr(c, -34, -112, 68, 30, 6)
    c.fill()
    c.restore()


def brush(c, x, y, ang, col=PAINT):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    src(c, "#A0693E")
    rr(c, -6, -10, 12, 70, 5)
    c.fill()
    src(c, "#ADB5BD")
    c.rectangle(-10, 56, 20, 16)
    c.fill()
    src(c, col)
    rr(c, -10, 70, 20, 26, 6)
    c.fill()
    c.restore()


def paint_can(c, x, y, col):
    src(c, "#ADB5BD")
    rr(c, x - 40, y - 70, 80, 70, 8)
    c.fill()
    src(c, col)
    c.save()
    c.translate(x, y - 70)
    c.scale(1, 0.3)
    circ(c, 0, 0, 40, col)
    c.restore()
    c.rectangle(x - 40, y - 60, 80, 22)
    c.fill()


def bench(c, top=1150, x0=150, x1=930):
    src(c, "#8B5A3C")
    rr(c, x0, top, x1 - x0, 34, 6)
    c.fill()
    src(c, "#A0693E")
    c.rectangle(x0 + 20, top + 34, x1 - x0 - 40, 1430 - top - 34)
    c.fill()
    src(c, "#8B5A3C")
    c.set_line_width(5)
    for y in range(top + 100, 1420, 90):
        c.move_to(x0 + 20, y)
        c.line_to(x1 - 20, y)
    c.stroke()


def ladder(c, x, top, base):
    src(c, "#ADB5BD")
    c.set_line_width(14)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        c.move_to(x + sd * 30, top)
        c.line_to(x + sd * 70, base)
    c.stroke()
    c.set_line_width(10)
    n = 4
    for k in range(n + 1):
        y = lerp(top, base, k / n)
        w = lerp(30, 70, k / n)
        c.move_to(x - w, y)
        c.line_to(x + w, y)
    c.stroke()
    src(c, "#E63946")
    rr(c, x - 44, top - 12, 88, 22, 6)
    c.fill()


def note(c, x, y, s, a, col="#7B2CBF"):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    src(c, col, a)
    c.save()
    c.rotate(-0.4)
    c.scale(1.3, 1)
    c.arc(0, 0, 12, 0, 2 * math.pi)
    c.restore()
    c.fill()
    c.rectangle(10, -60, 6, 60)
    c.fill()
    c.move_to(16, -60)
    c.curve_to(36, -50, 40, -36, 30, -22)
    c.curve_to(32, -36, 26, -42, 16, -44)
    c.close_path()
    c.fill()
    c.restore()


def notes_up(c, t, x0, y0, n=6, seed=2):
    r = random.Random(seed)
    for i in range(n):
        st = r.uniform(0, 2.0)
        if t > st:
            u = t - st
            xx = x0 + r.uniform(-80, 140) + math.sin(u * 3 + i) * 30
            yy = y0 - u * 150
            note(c, xx, yy, r.uniform(0.9, 1.3), max(0, min(1, 1 - u / 3)),
                 r.choice(["#7B2CBF", "#E63946", "#4D96FF", "#FB8500"]))


class Leaves(R.Leaves):
    pass


# ------------------------------------------------------------------ scenes
NEST_X, NEST_Y = 740, FEET + 40
BIRD_X, BIRD_Y = 600, FEET + 30


def b1(c, t):
    c.save()
    z = lerp(1.7, 1.85, ease(t / 4.5))
    cx, cy = 560, 1230
    camera(c, cx, cy, z)
    c.set_source_surface(BG_S, 0, 0)
    c.paint()
    nest(c, NEST_X, NEST_Y, 0.8)
    bird(c, BIRD_X, BIRD_Y + math.sin(t * 2) * 2, 0.8, face=-1, mood="sad", flap=0.05 * math.sin(t * 5))
    c.restore()
    LEAVES.draw(c, t)
    bx, by = scr(BIRD_X, BIRD_Y - 60, cx, cy, z)
    label_at(c, t, LAB[0], 760, 640, bx + 20, by - 20)
    overlay(c, t, CAP[0], cap_y=CAPY)


def b2(c, t):
    c.save()
    z = 1.45
    cx, cy = 560, 1180
    camera(c, cx, cy, z)
    c.set_source_surface(BG_S, 0, 0)
    c.paint()
    nest(c, NEST_X, NEST_Y, 0.8)
    nx = lerp(120, 440, ease(t / 1.6))
    walking = t < 1.6
    kid(c, nx, FEET + 20, t, NOAH, pose="reach" if t > 2.0 else "stand", walk=walking, face=1,
        mood="worried" if t < 2.0 else "open", s=1.0)
    hop = abs(math.sin(t * 4)) * 10 if t > 2.3 else 0
    bird(c, BIRD_X, BIRD_Y - hop, 0.8, face=-1, mood="sad" if t < 2.3 else "happy",
         flap=0.3 * math.sin(t * 12) if t > 2.3 else 0)
    c.restore()
    LEAVES.draw(c, t + 3)
    kx, ky = scr(nx, FEET + 20 - 360, cx, cy, z)
    label_at(c, t, LAB[1], 300, 520, kx - 10, ky - 20)
    overlay(c, t, CAP[1], cap_y=CAPY)


BENCH = 1150


def b3(c, t):
    c.save()
    z = lerp(1.15, 1.22, ease(t / 4.5))
    cx, cy = 540, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(GARAGE, 0, 0)
    c.paint()
    dh = adult(c, 330, 1430, t, DAD, face=1, mood="happy" if t < 3 else "laugh", s=1.05, pose="cup")
    kid(c, 780, 1330, t, NOAH, pose="carry", face=-1, mood="open" if t < 2.5 else "laugh", s=1.05)
    bench(c, BENCH)
    birdhouse(c, 560, BENCH - 240 * 0.9, 0.9, paint=0, build=0.3 + 0.7 * ease(t / 3.8), hearts=False)
    # Noah holds a plank
    src(c, WOOD)
    c.save()
    c.translate(700, BENCH - 20)
    c.rotate(-0.15)
    rr(c, -80, -18, 160, 36, 6)
    c.fill()
    c.restore()
    for dx in (-30, 30):
        circ(c, 700 + dx, BENCH - 16 - dx * 0.15, 15, NOAH["skin"])
    # dad's hammer swings
    p = dh[1]
    ang = 0.5 + 0.6 * abs(math.sin(t * 6))
    hammer(c, p[0], p[1], ang)
    circ(c, p[0], p[1], 16, DAD["skin"])
    if abs(math.sin(t * 6)) < 0.15 and t < 3.8:
        for k in range(5):
            a = k * 2 * math.pi / 5
            src(c, "#FFD166")
            c.set_line_width(5)
            c.move_to(470 + math.cos(a) * 20, BENCH - 120 + math.sin(a) * 20)
            c.line_to(470 + math.cos(a) * 40, BENCH - 120 + math.sin(a) * 40)
            c.stroke()
    c.restore()
    lx, ly = scr(330, 1430 - 500 * 1.05, cx, cy, z)
    label_at(c, t, LAB[2], 200, 420, lx - 10, ly - 10)
    overlay(c, t, CAP[2], cap_y=CAPY)


def b4(c, t):
    c.save()
    z = lerp(1.6, 1.7, ease(t / 4.5))
    cx, cy = 560, 1020
    camera(c, cx, cy, z)
    c.set_source_surface(GARAGE, 0, 0)
    c.paint()
    hands = kid(c, 760, 1330, t, NOAH, pose="reach", face=-1, mood="laugh" if t > 3.0 else "happy",
                s=1.05)
    bench(c, BENCH)
    paint_can(c, 380, BENCH, PAINT)
    paint_can(c, 300, BENCH, "#FF6B8B")
    pr = ease(t / 3.2)
    birdhouse(c, 560, BENCH - 240 * 0.9, 0.9, paint=pr, hearts=True)
    # brush follows the paint edge
    bx = 560 - 75 * 0.9 + 150 * 0.9 * pr + 10
    by = BENCH - 120 + math.sin(t * 9) * 40
    hx0, hy0 = hands[0]
    c.set_line_width(20)
    brush(c, bx, by - 70, 0.25)
    circ(c, bx + 6, by - 70, 15, NOAH["skin"])
    circ(c, hands[1][0], hands[1][1], 14, NOAH["skin"])
    c.restore()
    if t > 3.2:
        sparkle_t = t - 3.2
        for k, (sx_, sy_) in enumerate(((470, 820), (640, 860), (560, 760))):
            a = max(0, 1 - abs(math.sin(sparkle_t * 4 + k)))
            heart(c, sx_, sy_ - sparkle_t * 30, 30, "#FFD166", a)
    overlay(c, t, CAP[3], cap_y=CAPY)


def b5(c, t):
    c.save()
    z = lerp(1.3, 1.38, ease(t / 4.5))
    cx, cy = 540, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    hang = ease((t - 0.6) / 1.4)
    top = lerp(BH_TOP + 120, BH_TOP, hang)
    adult(c, 240, FEET + 10, t, DAD, face=1, mood="happy" if t < 2.4 else "laugh", s=1.0)
    ladder(c, 400, 1150, FEET + 10)
    birdhouse(c, BH_X, top, 0.8, paint=1, string=hang >= 1)
    hands = kid(c, 400, 1140, t, NOAH, pose="reach" if t < 2.4 else "cheer", face=1,
                mood="open" if t < 2.4 else "laugh", s=0.95)
    c.restore()
    lx, ly = scr(BH_X + 70, top + 60, cx, cy, z)
    if t > 2.4:
        label_at(c, t, LAB[4], 830, 560, lx + 10, ly - 20, t0=2.4)
    overlay(c, t, CAP[4], cap_y=CAPY)


def flight(t, t0, t1, p0, p1):
    u = ease((t - t0) / (t1 - t0))
    x = lerp(p0[0], p1[0], u)
    y = lerp(p0[1], p1[1], u) - math.sin(math.pi * u) * 160
    return x, y, u


def b6(c, t):
    c.save()
    z = lerp(1.3, 1.38, ease(t / 4.5))
    cx, cy = 520, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    hole_x, hole_y = BH_X, BH_TOP + 140 * 0.8
    peek = ease((t - 2.4) / 0.5)

    def hole(cc):
        if peek > 0:
            cc.save()
            cc.arc(0, 140, 30, 0, 2 * math.pi)
            cc.clip()
            bird(cc, -4, 150 + (1 - peek) * 60, 0.8, face=1, mood="laugh")
            cc.restore()
    birdhouse(c, BH_X, BH_TOP, 0.8, paint=1, string=True, hole=hole)
    kid(c, 390, FEET + 20, t, NOAH, pose="jump" if t > 2.4 else "stand", face=1,
        mood="laugh" if t > 2.4 else "open", s=1.0)
    adult(c, 230, FEET + 20, t, DAD, face=1, mood="laugh" if t > 2.4 else "happy", s=1.0)
    if t < 2.1:
        x, y, u = flight(t, 0.0, 2.1, (-60, 700), (hole_x - 40, hole_y + 40))
        bird(c, x, y, 0.75, face=1, flap=math.sin(t * 22), perched=False,
             mood="happy")
    c.restore()
    if t > 2.6:
        hearts_up(c, t - 2.6, 1300, 8, 7, 250, 850)
        bx, by = scr(hole_x, hole_y - 30, cx, cy, z)
        label_at(c, t, LAB[5], 300, 560, bx - 30, by - 10, t0=2.8)
    overlay(c, t, CAP[5], cap_y=CAPY)


def b7(c, t):
    c.save()
    z = lerp(1.32, 1.4, ease(t / 5.0))
    cx, cy = 560, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(BG_M, 0, 0)
    c.paint()

    def hole(cc):
        cc.save()
        cc.arc(0, 140, 30, 0, 2 * math.pi)
        cc.clip()
        circ(cc, 0, 140, 30, "#3B2416")
        cc.restore()

    birdhouse(c, BH_X, BH_TOP, 0.8, paint=1, string=True, hole=hole)
    # babies on the perch + mama on the roof
    for i, dx in enumerate((-46, 0, 46)):
        baby(c, BH_X + dx, BH_TOP + 0.8 * 210 - 8, t, i, 0.95)
    bird(c, BH_X + 10, BH_TOP - 34, 0.6, face=1, mood="laugh", flap=0.2 * math.sin(t * 4))
    kid(c, 420, FEET + 20, t, NOAH_PJ, pose="cheer" if t > 1.0 else "stand", face=1, mood="laugh",
        s=1.0)
    c.restore()
    notes_up(c, t, *scr(BH_X - 40, BH_TOP + 100, cx, cy, z))
    if t > 1.6:
        hearts_up(c, t - 1.6, 1350, 6, 7, 200, 900)
    bx, by = scr(BH_X + 50, BH_TOP + 0.8 * 210 + 10, cx, cy, z)
    label_at(c, t, LAB[6], 820, 1240, bx + 20, by + 20, t0=0.8)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("A STORM BLEW", WHT), ("DOWN THE LITTLE", WHT), ("BIRD'S NEST*", YEL)], size=80),
    caption_img([("NOAH, 7, FOUND", WHT), ("HER ALL ALONE*", YEL)]),
    caption_img([("SO HE AND DAD", WHT), ("BUILT HER A", WHT), ("BRAND NEW HOME*", YEL)], size=80),
    caption_img([("NOAH PAINTED IT", WHT), ("WITH HEARTS*", YEL)]),
    caption_img([("THEY HUNG IT IN", WHT), ("THE OLD TREE*", YEL)]),
    caption_img([("SHE MOVED IN", WHT), ("RIGHT AWAY*", YEL)]),
    caption_img([("NOW HER BABIES", WHT), ("SING TO HIM", WHT), ("EVERY MORNING*", YEL)]),
]
LAB = [label_img("*little bird*"), label_img("*noah, 7*"), label_img("*dad*"), None,
       label_img("*her new home*"), label_img("*so cozy*"), label_img("*3 babies*")]

SCENES = [("b1", 4.5, b1), ("b2", 4.5, b2), ("b3", 4.5, b3), ("b4", 4.5, b4), ("b5", 4.5, b5),
          ("b6", 4.5, b6), ("b7", 5.0, b7)]


def mux():
    lst = f"{OUTDIR}/list.txt"
    with open(lst, "w") as f:
        for name, _, _ in SCENES:
            f.write(f"file '{OUTDIR}/{name}.mp4'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", f"{OUTDIR}/music.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", f"{OUTDIR}/{SLUG}.mp4"], check=True)
    print("muxed", f"{OUTDIR}/{SLUG}.mp4")


BG = yard_bg("day")
BG_S = yard_bg("storm")
BG_M = yard_bg("morning")
GARAGE = garage_bg()
LEAVES = Leaves(18, 3, ["#6FBF4F", "#4E9F3D", "#8BCF6A"])

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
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
