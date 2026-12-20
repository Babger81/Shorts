"""Story: she knitted a scarf for the mailman.
Ava, 8, sees mailman Mr. Sam shivering on his snowy route without a scarf. Grandma teaches her
to knit, she works on it for three days, hides it in the mailbox, and now he waves at her window
every day wearing it.
Usage: python3 scarf-for-the-mailman.py stills | render [scene..] | mux | at <scene> <t>
"""
import sys, os, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_scarf")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-knitted-a-scarf-for-the-mailman"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), adult(), hearts_up(), label_at(), scr()
SW = _load("snowman-window")  # pine(), Snow
kid, adult, hearts_up, label_at, scr = LS.kid, LS.adult, LS.hearts_up, LS.label_at, LS.scr

CAPY = 1650
YG = 1300  # top of sidewalk
FEET = YG + 100  # feet line on the sidewalk
WIN = (150, 0, 300, 230)  # set in street_bg
MB_X, MB_Y = 800, YG - 150  # mailbox centre

AVA = dict(skin="#F6C89F", hair="#5A3825", shirt="#FF6B8B", stripe="#FFFFFF", pants="#3D405B",
           bow="#FFE135")
AVA_OUT = dict(AVA, shirt="#4CC9F0", stripe="#FFFFFF")
SAM = dict(skin="#C68C53", hair="#2B1B17", shirt="#3E5C8A", pants="#2B3A55", moustache=True)
GRAN = dict(skin="#F1C27D", hair="#E0E0E0", shirt="#9B5DE5", pants="#4A4E69", style="bun",
            glasses=True)
SCARF_A, SCARF_B = "#E63946", "#FFFFFF"


# ------------------------------------------------------------------ backgrounds
def street_bg():
    global WIN
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, YG)
    for o, col in ((0, "#9CC9E8"), (0.6, "#CFE6F5"), (1, "#EEF6FB")):
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    for cx, cy, sc in ((180, 300, 1.0), (700, 420, 0.8)):
        for dx, dy, r in ((0, 0, 50), (50, -20, 62), (105, 5, 46), (50, 22, 46)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.85)
    for i, col in enumerate(("#E3EEF7", "#F1F7FC")):
        y0 = 980 + i * 80
        c.move_to(0, YG)
        c.line_to(0, y0)
        c.curve_to(300, y0 - 120 + i * 40, 700, y0 + 60, W, y0 - 70)
        c.line_to(W, YG)
        c.close_path()
        src(c, col)
        c.fill()
    SW.pine(c, 1000, YG - 120, 380)
    SW.pine(c, 650, YG - 140, 300)
    # Ava's house
    x0, x1, top = 40, 560, YG - 700
    src(c, "#FFD6A5")
    c.rectangle(x0, top, x1 - x0, YG - 120 - top)
    c.fill()
    src(c, "#F4C28B")
    for yy in range(int(top) + 40, YG - 120, 60):
        c.rectangle(x0, yy, x1 - x0, 4)
    c.fill()
    src(c, "#6D4C41")
    c.move_to(x0 - 40, top)
    c.line_to((x0 + x1) / 2, top - 200)
    c.line_to(x1 + 40, top)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF")
    c.move_to(x0 - 50, top + 4)
    c.line_to((x0 + x1) / 2, top - 212)
    c.line_to(x1 + 50, top + 4)
    c.curve_to(x1 - 40, top + 30, x1 - 100, top - 10, x1 - 160, top + 18)
    c.curve_to(x0 + 200, top + 30, x0 + 100, top - 6, x0 - 50, top + 4)
    c.fill()
    WIN = (x0 + 50, top + 90, 260, 220)
    src(c, "#7A4E33")
    rr(c, 400, YG - 120 - 240, 110, 240, 14)
    c.fill()
    circ(c, 488, YG - 240, 8, "#FFD166")
    c.set_line_width(14)
    src(c, "#2E7D5B")
    c.arc(455, YG - 300, 28, 0, 2 * math.pi)
    c.stroke()
    circ(c, 455, YG - 272, 9, "#E63946")
    # snowy lawn
    src(c, "#F4F9FD")
    c.rectangle(0, YG - 130, W, 130)
    c.fill()
    # sidewalk
    src(c, "#C9D3DD")
    c.rectangle(0, YG - 4, W, 150)
    c.fill()
    src(c, "#B3BEC9")
    c.set_line_width(4)
    for x in range(80, W, 170):
        c.move_to(x, YG - 4)
        c.line_to(x - 24, YG + 146)
    c.stroke()
    src(c, "#FFFFFF", 0.7)
    for x in range(0, W, 90):
        c.save()
        c.translate(x + 30, YG + 2)
        c.scale(1, 0.25)
        circ(c, 0, 0, 40, "#FFFFFF", 0.8)
        c.restore()
    g = cairo.LinearGradient(0, YG + 146, 0, H)
    g.add_color_stop_rgba(0, *hx("#F4F9FD"))
    g.add_color_stop_rgba(1, *hx("#DCE9F4"))
    c.set_source(g)
    c.rectangle(0, YG + 146, W, H)
    c.fill()
    rnd = random.Random(5)
    for i in range(24):
        x, y = rnd.uniform(0, W), rnd.uniform(YG + 200, H)
        c.save()
        c.translate(x, y)
        c.scale(1, 0.25)
        circ(c, 0, 0, rnd.uniform(40, 90), "#C9DCEB", 0.5)
        c.restore()
    return s


def room_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#F6E7CB")
    c.paint()
    src(c, "#EFD9B4")
    for x in range(0, W, 80):
        c.rectangle(x, 0, 30, 1420)
    c.fill()
    # window with snow outside
    wx, wy, ww, wh = 620, 420, 340, 400
    src(c, "#BFE0F5")
    c.rectangle(wx, wy, ww, wh)
    c.fill()
    src(c, "#F1F7FC")
    c.move_to(wx, wy + wh)
    c.curve_to(wx + 100, wy + wh - 90, wx + 220, wy + wh - 40, wx + ww, wy + wh - 80)
    c.line_to(wx + ww, wy + wh)
    c.close_path()
    c.fill()
    SW.pine(c, wx + 250, wy + wh - 40, 220)
    src(c, "#FFFFFF")
    c.set_line_width(18)
    c.rectangle(wx, wy, ww, wh)
    c.stroke()
    c.set_line_width(10)
    c.move_to(wx + ww / 2, wy)
    c.line_to(wx + ww / 2, wy + wh)
    c.move_to(wx, wy + wh / 2)
    c.line_to(wx + ww, wy + wh / 2)
    c.stroke()
    rr(c, wx - 30, wy + wh, ww + 60, 26, 10)
    c.fill()
    # framed picture
    src(c, "#A0522D")
    rr(c, 150, 380, 220, 170, 10)
    c.fill()
    src(c, "#FFF4D6")
    c.rectangle(166, 396, 188, 138)
    c.fill()
    heart(c, 260, 470, 50, "#FF6B8B")
    # floor + rug
    src(c, "#C08552")
    c.rectangle(0, 1420, W, H - 1420)
    c.fill()
    src(c, "#A86F42")
    c.set_line_width(4)
    for y in range(1460, H, 70):
        c.move_to(0, y)
        c.line_to(W, y)
    c.stroke()
    src(c, "#8D6E63")
    c.rectangle(0, 1405, W, 20)
    c.fill()
    c.save()
    c.translate(540, 1560)
    c.scale(1, 0.28)
    circ(c, 0, 0, 470, "#E5989B")
    circ(c, 0, 0, 380, "#F4ACB7")
    circ(c, 0, 0, 280, "#E5989B")
    c.restore()
    # lamp
    src(c, "#6D4C41")
    c.rectangle(80, 900, 14, 520)
    c.fill()
    src(c, "#FFD166")
    c.move_to(30, 900)
    c.line_to(144, 900)
    c.line_to(116, 790)
    c.line_to(58, 790)
    c.close_path()
    c.fill()
    return s


# ------------------------------------------------------------------ props & extras
def beanie(c, x, feet, s, col, lift=0.0):
    hy = feet - 285 * s - lift
    src(c, col)
    c.arc(x, hy - 10 * s, 64 * s, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF")
    rr(c, x - 68 * s, hy - 22 * s, 136 * s, 24 * s, 12 * s)
    c.fill()
    circ(c, x, hy - 80 * s, 18 * s, "#FFFFFF")


def mail_cap(c, x, feet, s, face=0):
    hy = feet - 430 * s
    src(c, "#2B3A55")
    c.arc(x, hy - 14 * s, 62 * s, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    d = face if face else 1
    rr(c, x - 40 * s + d * 30 * s, hy - 22 * s, 90 * s, 18 * s, 9 * s)
    c.fill()
    circ(c, x, hy - 52 * s, 10 * s, "#FFD166")


def mail_bag(c, x, feet, s, face=0):
    d = -(face if face else 1)
    src(c, "#7A4E33")
    c.set_line_width(14 * s)
    c.move_to(x - d * 44 * s, feet - 350 * s)
    c.line_to(x + d * 50 * s, feet - 220 * s)
    c.stroke()
    src(c, "#A0693E")
    rr(c, x + d * 40 * s - 55 * s, feet - 250 * s, 110 * s, 90 * s, 16 * s)
    c.fill()
    src(c, "#8B5A3C")
    rr(c, x + d * 40 * s - 55 * s, feet - 250 * s, 110 * s, 34 * s, 12 * s)
    c.fill()
    # envelopes peeking out
    for i, col in enumerate(("#FFFFFF", "#FFF1C1")):
        src(c, col)
        c.rectangle(x + d * 40 * s - 40 * s + i * 34 * s, feet - 272 * s, 30 * s, 26 * s)
        c.fill()


def neck_scarf(c, x, feet, s, t=0.0):
    y = feet - 362 * s
    src(c, SCARF_A)
    rr(c, x - 60 * s, y - 16 * s, 120 * s, 34 * s, 16 * s)
    c.fill()
    sway = math.sin(t * 3) * 6 * s
    rr(c, x + 14 * s, y, 34 * s, 120 * s, 10 * s)
    c.fill()
    src(c, SCARF_B)
    for k in range(3):
        c.rectangle(x - 50 * s + k * 40 * s, y - 16 * s, 12 * s, 34 * s)
        c.rectangle(x + 14 * s, y + 24 * s + k * 30 * s, 34 * s, 10 * s)
    c.fill()
    src(c, SCARF_A)
    c.set_line_width(4 * s)
    for k in range(4):
        c.move_to(x + 18 * s + k * 9 * s, y + 118 * s)
        c.line_to(x + 18 * s + k * 9 * s + sway, y + 138 * s)
    c.stroke()


def shiver_marks(c, x, y, t, s=1.0):
    src(c, "#4D96FF", 0.9)
    c.set_line_width(6)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    j = math.sin(t * 40) * 3
    for sd in (-1, 1):
        for k in range(2):
            ox = x + sd * (90 + k * 22) * s + j
            c.move_to(ox, y - 30 * s + k * 10)
            c.line_to(ox + sd * 8, y - 10 * s + k * 10)
            c.line_to(ox, y + 10 * s + k * 10)
            c.line_to(ox + sd * 8, y + 30 * s + k * 10)
        c.stroke()


def breath(c, x, y, t, d=1):
    for k in range(3):
        u = (t * 0.9 + k / 3) % 1
        circ(c, x + d * (20 + u * 80), y - u * 30, 10 + u * 18, "#FFFFFF", 0.7 * (1 - u))


def mailbox(c, door=0.0, flag=0.0, inside=None):
    """side view; door on the left end opens downward (door 0..1)."""
    x, y = MB_X, MB_Y
    src(c, "#6D4C41")
    c.rectangle(x - 14, y + 50, 28, YG + 10 - (y + 50))
    c.fill()
    # body
    src(c, "#2B3A55")
    c.move_to(x - 110, y + 60)
    c.line_to(x - 110, y - 20)
    c.arc(x - 30, y - 20, 80, math.pi, 1.5 * math.pi)
    c.line_to(x + 30, y - 100)
    c.arc(x + 30, y - 20, 80, 1.5 * math.pi, 2 * math.pi)
    c.line_to(x + 110, y + 60)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF")
    c.set_line_width(6)
    c.move_to(x - 70, y + 10)
    c.line_to(x + 70, y + 10)
    c.stroke()
    # flag
    c.save()
    c.translate(x + 96, y - 10)
    c.rotate(-math.pi / 2 * flag)
    src(c, "#E63946")
    c.rectangle(-6, -6, 70, 12)
    c.rectangle(46, -6, 22, 32)
    c.fill()
    c.restore()
    # dark opening + door
    if door > 0:
        src(c, "#14213D")
        c.save()
        c.translate(x - 110, y + 20)
        c.scale(0.35, 1)
        c.arc(0, 0, 80, 0, 2 * math.pi)
        c.restore()
        c.fill()
        if inside:
            inside(c)
        c.save()
        c.translate(x - 110, y + 60)
        c.rotate(-math.pi / 2 * door)
        src(c, "#3E5C8A")
        rr(c, -14, -150, 18, 150, 6)
        c.fill()
        c.restore()
    else:
        src(c, "#3E5C8A")
        rr(c, x - 118, y - 90, 18, 150, 6)
        c.fill()


def package(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    src(c, "#E63946")
    rr(c, -55, -40, 110, 80, 12)
    c.fill()
    src(c, "#FFFFFF")
    for k in range(3):
        c.rectangle(-55 + 18 + k * 32, -40, 10, 80)
    c.fill()
    src(c, "#FFD166")
    c.rectangle(-55, -7, 110, 14)
    c.fill()
    c.arc(-14, -50, 16, 0, 2 * math.pi)
    c.arc(14, -50, 16, 0, 2 * math.pi)
    c.fill()
    # tag
    src(c, "#FFF4D6")
    c.save()
    c.translate(40, 30)
    c.rotate(0.3)
    rr(c, -2, -2, 64, 38, 6)
    c.fill()
    heart(c, 30, 20, 16, "#E63946")
    c.restore()
    c.restore()


def scarf_u(c, p0, p1, depth, t):
    """scarf hanging in a U between two hand points"""
    pts = []
    for i in range(41):
        u = i / 40
        x = lerp(p0[0], p1[0], u)
        y = lerp(p0[1], p1[1], u) + depth * math.sin(math.pi * u) + math.sin(t * 3 + u * 4) * 4
        pts.append((x, y))
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    for lw, col, dash in ((54, SCARF_A, None), (54, SCARF_B, [16, 44])):
        src(c, col)
        c.set_line_width(lw)
        if dash:
            c.set_dash(dash)
        c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
        c.stroke()
        c.set_dash([])
    # fringe at both ends
    src(c, SCARF_A)
    c.set_line_width(5)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for p in (p0, p1):
        for k in range(5):
            c.move_to(p[0] - 22 + k * 11, p[1] - 6)
            c.line_to(p[0] - 22 + k * 11 + math.sin(t * 4 + k) * 4, p[1] - 40)
    c.stroke()


def needles(c, hands, t, knit_len=60):
    (ax, ay), (bx, by) = hands
    mx, my = (ax + bx) / 2, (ay + by) / 2
    w = math.sin(t * 8) * 6
    # knitted piece hanging below
    src(c, SCARF_A)
    rr(c, mx - 34, my - 4, 68, knit_len, 8)
    c.fill()
    src(c, SCARF_B)
    for k in range(int(knit_len // 30)):
        c.rectangle(mx - 34, my + 10 + k * 30, 68, 8)
    c.fill()
    src(c, "#B0B7C3")
    c.set_line_width(6)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(ax - 10, ay + 20 + w)
    c.line_to(mx + 40, my - 60 - w)
    c.move_to(bx + 10, by + 20 - w)
    c.line_to(mx - 40, my - 60 + w)
    c.stroke()
    circ(c, mx + 40, my - 60 - w, 7, "#FFD166")
    circ(c, mx - 40, my - 60 + w, 7, "#FFD166")
    for p in hands:
        circ(c, p[0], p[1], 15, GRAN["skin"])


def yarn_ball(c, x, y, r, t, to=None):
    if to:
        src(c, SCARF_A)
        c.set_line_width(4)
        c.move_to(x, y - r * 0.6)
        c.curve_to(x + 40, y - 160, to[0] - 40, to[1] + 120, to[0], to[1])
        c.stroke()
    circ(c, x, y, r, SCARF_A)
    src(c, "#B5232F")
    c.set_line_width(3)
    for k in range(5):
        c.arc(x, y, r * (0.3 + k * 0.14), -1.2 + k * 0.4 + t, 0.6 + k * 0.4 + t)
        c.stroke()


def armchair_back(c, x, seat):
    src(c, "#2A9D8F")
    rr(c, x - 190, seat - 330, 380, 360, 70)
    c.fill()
    src(c, "#238A7E")
    rr(c, x - 150, seat - 290, 300, 300, 50)
    c.fill()


def armchair_front(c, x, seat):
    src(c, "#2A9D8F")
    rr(c, x - 170, seat - 10, 340, 250, 30)
    c.fill()
    for sd in (-1, 1):
        rr(c, x + sd * 175 - 50, seat - 80, 100, 320, 40)
    c.fill()
    src(c, "#6D4C41")
    for sd in (-1, 1):
        c.rectangle(x + sd * 150 - 12, seat + 230, 24, 40)
    c.fill()


def calendar(c, x, y, n):
    src(c, "#FFFFFF")
    rr(c, x - 90, y - 80, 180, 170, 16)
    c.fill()
    src(c, "#E63946")
    rr(c, x - 90, y - 80, 180, 52, 16)
    c.fill()
    c.rectangle(x - 90, y - 50, 180, 22)
    c.fill()
    put(c, DAYS[n], x, y + 40)
    for sd in (-1, 1):
        circ(c, x + sd * 50, y - 80, 10, "#2B2D42")


# ------------------------------------------------------------------ scenes
def sam_on_street(c, t, x, walk=True, face=-1, mood="busy", scarf=False, shiver=True, pose="stand"):
    jx = math.sin(t * 50) * 3 if shiver else 0
    hands = adult(c, x + jx, FEET, t, SAM, walk=walk, face=face, mood=mood, s=1.0, pose=pose)
    mail_bag(c, x + jx, FEET, 1.0, face)
    mail_cap(c, x + jx, FEET, 1.0, face)
    if scarf:
        neck_scarf(c, x + jx, FEET, 1.0, t)
    return hands


def m1(c, t):
    c.save()
    z = lerp(1.15, 1.25, ease(t / 4.5))
    sx_ = lerp(1000, 660, ease(t / 3.2))
    cx, cy = 600, 1080
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    mailbox(c)
    walking = t < 3.2
    sam_on_street(c, t, sx_, walk=walking, face=-1)
    shiver_marks(c, sx_, FEET - 330, t)
    breath(c, sx_ - 40, FEET - 400, t, d=-1)
    SNOW.draw(c, t)
    c.restore()
    hx_, hy_ = scr(sx_, FEET - 500, cx, cy, z)
    label_at(c, t, LAB[0], 330, 470, hx_ - 30, hy_ - 10)
    overlay(c, t, CAP[0], cap_y=CAPY)


def window_view(c, t, ava_mood, ava_pose="stand", face=1):
    wx, wy, ww, wh = WIN
    src(c, "#FBE3B8")
    c.rectangle(wx, wy, ww, wh)
    c.fill()
    for sd, ex in ((1, wx), (-1, wx + ww)):
        src(c, "#E5989B")
        c.move_to(ex, wy)
        c.line_to(ex + sd * 60, wy)
        c.curve_to(ex + sd * 34, wy + wh * 0.5, ex + sd * 50, wy + wh * 0.8, ex + sd * 26, wy + wh)
        c.line_to(ex, wy + wh)
        c.close_path()
        c.fill()
    c.save()
    c.rectangle(wx, wy, ww, wh)
    c.clip()
    kid(c, wx + ww / 2, wy + wh + 175, t, AVA, pose=ava_pose, face=face, mood=ava_mood, s=0.85)
    c.restore()
    src(c, "#FFFFFF", 0.2)
    c.move_to(wx + 30, wy + wh)
    c.line_to(wx + 140, wy)
    c.line_to(wx + 180, wy)
    c.line_to(wx + 70, wy + wh)
    c.fill()
    src(c, "#FFFFFF")
    c.set_line_width(14)
    c.rectangle(wx, wy, ww, wh)
    c.stroke()
    rr(c, wx - 26, wy + wh + 2, ww + 52, 24, 10)
    c.fill()


def m2(c, t):
    c.save()
    wx, wy, ww, wh = WIN
    z = lerp(2.0, 2.15, ease(t / 4.0))
    cx, cy = wx + ww / 2 + 40, wy + wh / 2 + 120
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    window_view(c, t, "worried" if t < 2.2 else "open", face=1)
    SNOW.draw(c, t)
    c.restore()
    kx, ky = scr(wx + ww / 2, wy + wh + 175 - 345 * 0.85, cx, cy, z)
    label_at(c, t, LAB[1], 800, 330, kx + 70, ky - 10)
    overlay(c, t, CAP[1], cap_y=CAPY)


GX, SEAT = 360, 1180


def m3(c, t):
    c.save()
    z = lerp(1.1, 1.18, ease(t / 4.5))
    cx, cy = 540, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(ROOM, 0, 0)
    c.paint()
    SNOW_IN.draw_clip(c, t)
    armchair_back(c, GX, SEAT)
    gs = 1.12
    gf = SEAT + 170 * gs
    gh = adult(c, GX, gf, t, GRAN, face=1, mood="happy", s=gs)
    armchair_front(c, GX, SEAT)
    needles(c, gh, t, 70 + t * 10)
    ah = kid(c, 760, 1440, t, AVA, pose="carry", face=-1, mood="laugh" if t > 2.2 else "open", s=1.12)
    knit_ax = [(p[0] - 6, p[1]) for p in ah]
    yarn_ball(c, 590, 1420, 46, t, to=((gh[0][0] + gh[1][0]) / 2, gh[0][1] + 40))
    src(c, "#B0B7C3")
    c.set_line_width(6)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    w = math.sin(t * 7) * 6
    (a0, a1) = knit_ax
    mx = (a0[0] + a1[0]) / 2
    src(c, SCARF_A)
    rr(c, mx - 28, a0[1] - 4, 56, 34, 6)
    c.fill()
    src(c, "#B0B7C3")
    c.move_to(a0[0], a0[1] + 10)
    c.line_to(mx + 30, a0[1] - 60 + w)
    c.move_to(a1[0], a1[1] + 10)
    c.line_to(mx - 30, a1[1] - 60 - w)
    c.stroke()
    for p in ah:
        circ(c, p[0], p[1], 15, AVA["skin"])
    c.restore()
    lx, ly = scr(GX, gf - 500 * gs, cx, cy, z)
    label_at(c, t, LAB[2], 220, 470, lx - 10, ly - 10)
    overlay(c, t, CAP[2], cap_y=CAPY)


def m4(c, t):
    c.save()
    z = 1.2
    cx, cy = 560, 1110
    camera(c, cx, cy, z)
    c.set_source_surface(ROOM, 0, 0)
    c.paint()
    SNOW_IN.draw_clip(c, t)
    day = 0 if t < 1.3 else (1 if t < 2.6 else 2)
    calendar(c, 260, 720, day)
    hands = kid(c, 560, 1440, t, AVA, pose="cheer", face=0, mood="laugh" if day == 2 else "happy",
                s=1.2)
    depth = [110, 220, 330][day] + 30 * ease((t % 1.3) / 0.4)
    scarf_u(c, hands[0], hands[1], depth, t)
    for p in hands:
        circ(c, p[0], p[1], 17, AVA["skin"])
    c.restore()
    if day == 2:
        sx_, sy_ = scr(hands[1][0] + 18, hands[1][1] + depth * 0.45, cx, cy, z)
        label_at(c, t, LAB[3], 850, 820, sx_ + 10, sy_, t0=2.7)
    overlay(c, t, CAP[3], cap_y=CAPY)


def m5(c, t):
    c.save()
    z = lerp(1.5, 1.6, ease(t / 4.5))
    cx, cy = 690, 1120
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    door = ease((t - 0.6) / 0.6) if t < 3.4 else 1 - ease((t - 3.4) / 0.4)
    push = ease((t - 1.3) / 1.2)
    ax = lerp(440, 560, ease(t / 1.2))
    pkx = lerp(ax + 110, MB_X - 60, push)
    pky = lerp(FEET - 210, MB_Y + 10, push)
    inside = None

    def inside(cc):
        pass
    mailbox(c, door=door, flag=ease((t - 3.6) / 0.4), inside=inside)
    hands = kid(c, ax, FEET, t, AVA_OUT, pose="reach", walk=t < 1.2, face=1,
                mood="laugh" if t > 3.6 else "happy", s=1.1)
    beanie(c, ax, FEET, 1.1, "#FFD166", lift=abs(math.sin(t * 9)) * 12 * 1.1 if t < 1.2 else 0)
    if push < 1:
        package(c, pkx, pky, 0.75 * lerp(1, 0.75, push))
    SNOW.draw(c, t)
    c.restore()
    if t < 2.6:
        tx, ty = scr(pkx + 30, pky - 10, cx, cy, z)
    else:
        tx, ty = scr(MB_X, MB_Y - 100, cx, cy, z)
    label_at(c, t, LAB[4], 760, 560, tx + 20, ty - 30, t0=0.6)
    overlay(c, t, CAP[4], cap_y=CAPY)


def m6(c, t):
    c.save()
    z = lerp(1.45, 1.55, ease(t / 4.5))
    cx, cy = 690, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    door = ease(t / 0.5)
    sx_ = 560
    on = t > 2.3

    def inside(cc):
        pass
    mailbox(c, door=door, flag=1 - ease((t - 0.6) / 0.4), inside=inside)
    mood = "busy" if t < 0.9 else ("open" if not on else "laugh")
    hands = sam_on_street(c, t, sx_, walk=False, face=1, mood=mood, scarf=on, shiver=not on,
                          pose="cup" if 0.9 <= t < 2.3 else "stand")
    if not on:
        shiver_marks(c, sx_, FEET - 330, t)
    if 0.9 <= t < 2.3:
        p = hands[1]
        package(c, p[0] + 10, p[1] - 30, 0.75, -0.1)
        circ(c, p[0], p[1], 15, SAM["skin"])
    SNOW.draw(c, t)
    c.restore()
    if on:
        hearts_up(c, t - 2.3, 1250, 7, 8, 200, 900)
        sx2, sy2 = scr(sx_ + 30, FEET - 330, cx, cy, z)
        label_at(c, t, LAB[5], 330, 560, sx2 - 30, sy2 - 10, t0=2.6)
    overlay(c, t, CAP[5], cap_y=CAPY)


def m7(c, t):
    c.save()
    z = lerp(1.22, 1.3, ease(t / 5.0))
    cx, cy = 520, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    window_view(c, t, "laugh", ava_pose="cheer", face=1)
    mailbox(c)
    sx_ = lerp(1150, 700, ease(t / 1.8))
    hands = sam_on_street(c, t, sx_, walk=t < 1.8, face=-1, mood="laugh", scarf=True, shiver=False,
                          pose="cup" if t >= 1.8 else "stand")
    if t >= 1.8:
        p = hands[1]
        circ(c, p[0] + math.sin(t * 9) * 12, p[1], 16, SAM["skin"])
    SNOW.draw(c, t)
    c.restore()
    if t > 1.8:
        hearts_up(c, t - 1.8, 1250, 3, 9, 150, 950)
        sx2, sy2 = scr(sx_ - 10, FEET - 330, cx, cy, z)
        label_at(c, t, LAB[6], 820, 560, sx2 + 20, sy2 - 30, t0=2.2)
    overlay(c, t, CAP[6], cap_y=CAPY)


class SnowIn(SW.Snow):
    def draw_clip(self, c, t):
        c.save()
        c.rectangle(620, 420, 340, 400)
        c.clip()
        self.draw(c, t)
        c.restore()


CAP = [
    caption_img([("MR. SAM DELIVERED", WHT), ("MAIL IN THE", WHT), ("FREEZING SNOW*", YEL)], size=78),
    caption_img([("AVA NOTICED HE", WHT), ("HAD NO SCARF*", YEL)]),
    caption_img([("SO GRANDMA", WHT), ("TAUGHT HER", WHT), ("HOW TO KNIT*", YEL)]),
    caption_img([("SHE KNITTED FOR", WHT), ("THREE WHOLE DAYS*", YEL)], size=78),
    caption_img([("THEN SHE HID IT", WHT), ("IN HIS MAILBOX*", YEL)]),
    caption_img([("HE COULDN'T", WHT), ("STOP SMILING*", YEL)]),
    caption_img([("NOW HE WAVES", WHT), ("AT HER WINDOW", WHT), ("EVERY DAY*", YEL)]),
]
LAB = [label_img("*mr. sam*"), label_img("*ava, 8*"), label_img("*grandma*"),
       label_img("*her first scarf*"), label_img("*for mr. sam*"), label_img("*so warm*"),
       label_img("*still wearing it*")]

SCENES = [("m1", 4.5, m1), ("m2", 4.0, m2), ("m3", 4.5, m3), ("m4", 4.5, m4), ("m5", 4.5, m5),
          ("m6", 4.5, m6), ("m7", 5.0, m7)]


def mux():
    lst = f"{OUTDIR}/list.txt"
    with open(lst, "w") as f:
        for name, _, _ in SCENES:
            f.write(f"file '{OUTDIR}/{name}.mp4'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", f"{OUTDIR}/music.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", f"{OUTDIR}/{SLUG}.mp4"], check=True)
    print("muxed", f"{OUTDIR}/{SLUG}.mp4")


BG = street_bg()
ROOM = room_bg()
SNOW = SW.Snow(60, 11)
SNOW_IN = SnowIn(18, 12)
DAYS = [LS.text_surface(f"DAY {i}", 50, "#2B2D42") for i in (1, 2, 3)]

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
