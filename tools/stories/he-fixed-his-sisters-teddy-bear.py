"""Story: he fixed his little sister's teddy bear.
June, 5, takes her teddy Mr. Buttons everywhere - until one day his arm rips off and she can't stop
crying. Her big brother Theo, 10, has a plan. He stays up almost until midnight teaching himself to
sew, stitches the arm back on and even adds a little heart patch. June wakes up to Mr. Buttons on
her pillow with a note: "all better! - theo". Now she calls him the teddy doctor.
Usage: python3 he-fixed-his-sisters-teddy-bear.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_teddy")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-fixed-his-sisters-teddy-bear"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), hearts_up(), label_at(), scr(), text_surface()
SL = _load("he-shared-his-sled")  # sit_kid(), bubble(), pop(), room_bg()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, hearts_up, label_at, scr, text_surface = LS.kid, LS.hearts_up, LS.label_at, LS.scr, LS.text_surface
sit_kid, bubble, pop = SL.sit_kid, SL.bubble, SL.pop

CAPY = 1700
FLOOR = 1400
BED_TOP = 1150
DESK_TOP = 1180

JUNE = dict(skin="#F6C89F", hair="#3B2A20", shirt="#FF8FA3", stripe="#FFFFFF", pants="#7B6CD9", bow="#FFE135")
JUNE_PJ = dict(skin="#F6C89F", hair="#3B2A20", shirt="#FFD166", stripe="#FFFFFF", pants="#FF8FA3", bow="#4D96FF")
THEO = dict(skin="#F6C89F", hair="#3B2A20", shirt="#2EC4B6", stripe="#CBF3F0", pants="#3D405B", boy=True)
FUR, FUR_L, FUR_D = "#B07A4A", "#E2B98A", "#8A5A33"


# ------------------------------------------------------------------ teddy
def _ell(c, x, y, rx, ry, col, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(rx, ry)
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()
    src(c, col)
    c.fill()


def teddy_arm(c, x, y, s=1.0, rot=0.0):
    _ell(c, x, y, 18 * s, 36 * s, FUR, rot)
    _ell(c, x + math.sin(-rot) * 22 * s, y + math.cos(rot) * 22 * s, 11 * s, 11 * s, FUR_L)


def fluff(c, x, y, s=1.0):
    for dx, dy, r in ((0, 0, 12), (10, -8, 9), (-9, -6, 9), (4, 9, 8)):
        circ(c, x + dx * s, y + dy * s, r * s, "#FFFFFF")


def teddy(c, x, y, s=1.0, t=0.0, rot=0.0, arm="on", mood="happy", wave=False):
    """Sitting teddy, front view. y = bottom."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    # legs
    for sd in (-1, 1):
        _ell(c, sd * 30 * s, -22 * s, 28 * s, 22 * s, FUR)
        _ell(c, sd * 34 * s, -20 * s, 14 * s, 12 * s, FUR_L)
    # body
    _ell(c, 0, -78 * s, 50 * s, 58 * s, FUR)
    _ell(c, 0, -70 * s, 30 * s, 36 * s, FUR_L)
    # the button
    circ(c, 0, -64 * s, 9 * s, "#4D96FF")
    circ(c, -3 * s, -64 * s, 2 * s, "#1D4ED8")
    circ(c, 3 * s, -64 * s, 2 * s, "#1D4ED8")
    # arms
    wv = math.sin(t * 8) * 0.25 if wave else 0.0
    teddy_arm(c, 50 * s, -92 * s, s, -0.5 - wv)
    if arm in ("on", "fixed"):
        teddy_arm(c, -50 * s, -92 * s, s, 0.5)
    else:
        fluff(c, -42 * s, -110 * s, s)
    if arm == "fixed":
        src(c, "#2B2D42")
        src(c, "#E63946")
        c.set_line_width(2.2 * s)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(4):
            a = math.pi * (0.75 + k * 0.17)
            px, py = -50 * s + math.cos(a) * -14 * s, -118 * s + math.sin(a) * -14 * s
            c.move_to(px - 3 * s, py - 3 * s); c.line_to(px + 3 * s, py + 3 * s)
            c.move_to(px + 3 * s, py - 3 * s); c.line_to(px - 3 * s, py + 3 * s)
        c.stroke()
        heart(c, -16 * s, -92 * s, 18 * s, "#E63946")
        src(c, "#FFFFFF")
        c.set_line_width(2 * s)
        c.set_dash([4 * s, 4 * s])
        c.save(); c.translate(-16 * s, -92 * s); c.scale(14 * s, 14 * s)
        c.move_to(0, 0.25); c.curve_to(-0.85, -0.3, -0.4, -0.9, 0, -0.4)
        c.curve_to(0.4, -0.9, 0.85, -0.3, 0, 0.25); c.close_path(); c.restore()
        c.stroke()
        c.set_dash([])
    # head
    for sd in (-1, 1):
        circ(c, sd * 36 * s, -194 * s, 18 * s, FUR)
        circ(c, sd * 36 * s, -194 * s, 9 * s, FUR_L)
    circ(c, 0, -152 * s, 48 * s, FUR)
    _ell(c, 0, -136 * s, 22 * s, 17 * s, FUR_L)
    _ell(c, 0, -144 * s, 8 * s, 6 * s, "#3B2A20")
    for sd in (-1, 1):
        circ(c, sd * 17 * s, -162 * s, 6.5 * s, "#1B1B1B")
        circ(c, sd * 17 * s + 2 * s, -164 * s, 2 * s, "#FFFFFF")
    src(c, "#3B2A20")
    c.set_line_width(3 * s)
    if mood == "sad":
        c.arc(0, -120 * s, 8 * s, math.pi * 1.2, math.pi * 1.8)
    else:
        c.arc(0, -134 * s, 8 * s, 0.2 * math.pi, 0.8 * math.pi)
    c.stroke()
    if mood != "sad":
        circ(c, -30 * s, -140 * s, 7 * s, "#F28482", 0.55)
        circ(c, 30 * s, -140 * s, 7 * s, "#F28482", 0.55)
    c.restore()


def sparkle(c, x, y, r, t, ph=0.0):
    k = (math.sin(t * 5 + ph) + 1) / 2
    src(c, "#FFE135", 0.4 + 0.6 * k)
    rr_ = r * (0.6 + 0.4 * k)
    c.move_to(x, y - rr_)
    c.curve_to(x, y, x, y, x + rr_, y)
    c.curve_to(x, y, x, y, x, y + rr_)
    c.curve_to(x, y, x, y, x - rr_, y)
    c.curve_to(x, y, x, y, x, y - rr_)
    c.fill()


def needle_thread(c, hx_, hy_, tx_, ty_, t):
    src(c, "#E63946")
    c.set_line_width(3)
    c.move_to(hx_, hy_)
    c.curve_to(hx_ + 20, hy_ + 40, tx_ - 20, ty_ + 30, tx_, ty_)
    c.stroke()
    src(c, "#C0C7D1")
    c.set_line_width(4)
    c.move_to(hx_ - 6, hy_ - 26)
    c.line_to(hx_ + 4, hy_ + 10)
    c.stroke()


def note_card(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    src(c, "#000000", 0.15)
    rr(c, -86, -54, 180, 116, 6)
    c.fill()
    src(c, "#FFFDF2")
    rr(c, -90, -58, 180, 116, 6)
    c.fill()
    c.set_source_surface(NOTE, -NOTE.get_width() / 2, -48)
    c.paint()
    c.restore()


# ------------------------------------------------------------------ backgrounds
def bedroom_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#FFE3EC")
    c.paint()
    src(c, "#FFD3E1")
    for x in range(0, W, 110):
        c.rectangle(x, 0, 50, FLOOR)
    c.fill()
    # window (day)
    wx, wy, ww, wh = 600, 330, 380, 420
    src(c, "#FFFFFF")
    rr(c, wx - 22, wy - 22, ww + 44, wh + 44, 14)
    c.fill()
    g = cairo.LinearGradient(0, wy, 0, wy + wh)
    g.add_color_stop_rgba(0, *hx("#5BC0EB"))
    g.add_color_stop_rgba(1, *hx("#C9EEFF"))
    c.set_source(g)
    c.rectangle(wx, wy, ww, wh)
    c.fill()
    circ(c, wx + 290, wy + 100, 46, "#FFF4B0")
    for dx, dy, r in ((60, 330, 90), (170, 380, 80), (300, 360, 70)):
        circ(c, wx + dx, wy + dy, r, "#7CCB5B")
    src(c, "#FFFFFF")
    c.rectangle(wx + ww / 2 - 7, wy, 14, wh)
    c.rectangle(wx, wy + wh / 2 - 7, ww, 14)
    c.fill()
    # curtains
    for cx_, sd in ((wx - 30, 1), (wx + ww + 30, -1)):
        src(c, "#B388EB")
        c.move_to(cx_, wy - 40)
        c.line_to(cx_ + sd * 70, wy - 40)
        c.curve_to(cx_ + sd * 40, wy + 200, cx_ + sd * 70, wy + 380, cx_ + sd * 40, wy + wh + 40)
        c.line_to(cx_, wy + wh + 40)
        c.close_path()
        c.fill()
    # shelf with toys
    src(c, "#C08552")
    rr(c, 90, 560, 360, 26, 8)
    c.fill()
    for i, col in enumerate(["#E63946", "#4D96FF", "#FFB703", "#2EC4B6"]):
        rr(c, 110 + i * 38, 450, 30, 110, 4)
        src(c, col)
        c.fill()
    circ(c, 330, 520, 40, "#FF8C42")
    circ(c, 420, 534, 26, "#90BE6D")
    # bunting
    for i in range(10):
        x0 = 30 + i * 105
        src(c, ["#FF6B8B", "#FFD166", "#4CC9F0", "#90BE6D"][i % 4])
        c.move_to(x0, 150 + math.sin(i) * 8); c.line_to(x0 + 80, 150 + math.sin(i + 1) * 8)
        c.line_to(x0 + 40, 230); c.close_path(); c.fill()
    # floor + rug
    src(c, "#D9A86C")
    c.rectangle(0, FLOOR, W, H - FLOOR)
    c.fill()
    src(c, "#C4925A")
    for y in range(FLOOR + 50, H, 90):
        c.rectangle(0, y, W, 6)
    c.fill()
    src(c, "#BDE0FE")
    c.save(); c.translate(560, 1600); c.scale(1, 0.25); c.arc(0, 0, 430, 0, 2 * math.pi); c.restore(); c.fill()
    src(c, "#A2D2FF")
    c.save(); c.translate(560, 1600); c.scale(1, 0.25); c.arc(0, 0, 300, 0, 2 * math.pi); c.restore(); c.fill()
    return s


def bed_back(c):
    src(c, "#C08552")
    rr(c, 40, BED_TOP - 300, 70, 470, 24)
    c.fill()
    rr(c, 40, BED_TOP - 270, 260, 60, 24)
    c.fill()
    src(c, "#A86F42")
    rr(c, 40, BED_TOP + 120, 620, 70, 16)
    c.fill()
    rr(c, 600, BED_TOP - 40, 60, 240, 20)
    c.fill()
    rr(c, 60, BED_TOP + 180, 40, FLOOR - BED_TOP - 170, 8)
    rr(c, 600, BED_TOP + 180, 40, FLOOR - BED_TOP - 170, 8)
    c.fill()
    src(c, "#FFFFFF")
    rr(c, 90, BED_TOP + 10, 520, 120, 30)
    c.fill()
    src(c, "#E8F0FF")
    rr(c, 110, BED_TOP - 70, 230, 110, 50)
    c.fill()


def blanket(c):
    src(c, "#FF8FA3")
    rr(c, 180, BED_TOP - 10, 440, 150, 36)
    c.fill()
    src(c, "#FFFFFF", 0.5)
    for k in range(4):
        circ(c, 260 + k * 100, BED_TOP + 60, 14, "#FFFFFF", 0.5)
    src(c, "#FFC2CF")
    rr(c, 180, BED_TOP - 10, 440, 34, 17)
    c.fill()


def night_room_bg():
    s = SL.room_bg()
    c = cairo.Context(s)
    # wall clock: almost midnight
    cx_, cy_ = 230, 560
    circ(c, cx_, cy_, 86, "#F6E7CB")
    circ(c, cx_, cy_, 74, "#FFFFFF")
    src(c, "#2B2D42")
    for k in range(12):
        a = k * math.pi / 6
        circ(c, cx_ + math.cos(a) * 60, cy_ + math.sin(a) * 60, 4, "#2B2D42")
    c.set_line_width(8)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    a_h = -math.pi / 2 - 0.06
    a_m = -math.pi / 2 - 0.9
    c.move_to(cx_, cy_); c.line_to(cx_ + math.cos(a_h) * 38, cy_ + math.sin(a_h) * 38); c.stroke()
    c.set_line_width(5)
    c.move_to(cx_, cy_); c.line_to(cx_ + math.cos(a_m) * 56, cy_ + math.sin(a_m) * 56); c.stroke()
    circ(c, cx_, cy_, 7, "#E63946")
    return s


def desk_front(c):
    src(c, "#8B5A3C")
    rr(c, 220, DESK_TOP, 700, 40, 10)
    c.fill()
    src(c, "#76482D")
    c.rectangle(240, DESK_TOP + 40, 660, 200)
    c.fill()
    src(c, "#8B5A3C")
    rr(c, 600, DESK_TOP + 70, 260, 70, 8)
    c.fill()
    circ(c, 730, DESK_TOP + 105, 9, "#FFD166")


def lamp(c, t, glow=True):
    if glow:
        g = cairo.RadialGradient(760, 1000, 20, 760, 1000, 520)
        g.add_color_stop_rgba(0, *hx("#FFE29A", 0.55))
        g.add_color_stop_rgba(1, *hx("#FFE29A", 0))
        c.set_source(g)
        c.move_to(720, 930); c.line_to(820, 930); c.line_to(1000, DESK_TOP); c.line_to(480, DESK_TOP)
        c.close_path(); c.fill()
    src(c, "#2B2D42")
    rr(c, 820, DESK_TOP - 18, 120, 18, 8)
    c.fill()
    c.set_line_width(12)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(880, DESK_TOP - 12); c.line_to(900, 980); c.line_to(800, 900); c.stroke()
    src(c, "#FFB703")
    c.move_to(740, 930); c.line_to(800, 870); c.line_to(840, 900); c.line_to(820, 960); c.close_path(); c.fill()


# ------------------------------------------------------------------ scenes
def room(c):
    c.set_source_surface(BED, 0, 0)
    c.paint()


def b1(c, t):
    c.save()
    z = lerp(1.25, 1.35, ease(t / 4.5))
    cx, cy = 540, 1230
    camera(c, cx, cy, z)
    room(c)
    bed_back(c)
    bounce = abs(math.sin(t * 5)) * 22
    jx = lerp(360, 620, ease(t / 3.0))
    hands = kid(c, jx, 1600 - bounce, t, JUNE, pose="carry", face=1, mood="laugh", s=0.85)
    hx_ = (hands[0][0] + hands[1][0]) / 2
    teddy(c, hx_, hands[0][1] + 70, 0.75, t, rot=0.1)
    c.restore()
    tx, ty = scr(hx_, hands[0][1] - 80, cx, cy, z)
    label_at(c, t, LAB[0], 760, 640, tx + 30, ty - 20, t0=1.0)
    overlay(c, t, CAP[0], cap_y=CAPY)


def b2(c, t):
    c.save()
    z = lerp(1.5, 1.6, ease(t / 4.0))
    cx, cy = 520, 1380
    camera(c, cx, cy, z)
    room(c)
    bed_back(c)
    sit_kid(c, 380, 1600, t, JUNE, None, face=1, mood="sad", s=0.85)
    teddy(c, 640, 1610, 0.8, t, arm="off", mood="sad", rot=0.08)
    teddy_arm(c, 790, 1590, 0.8, 1.4)
    fluff(c, 770, 1580, 0.8)
    if t < 1.2:  # fluff puffs
        for i in range(6):
            u = t / 1.2
            a = i * math.pi / 3
            circ(c, 610 + math.cos(a) * 80 * u, 1530 + math.sin(a) * 50 * u - 40 * u, 10 * (1 - u) + 3,
                 "#FFFFFF", 1 - u)
    c.restore()
    tx, ty = scr(600, 1500, cx, cy, z)
    label_at(c, t, LAB[1], 730, 700, tx + 20, ty - 30, t0=1.2)
    overlay(c, t, CAP[1], cap_y=CAPY)


def b3(c, t):
    c.save()
    z = lerp(1.2, 1.28, ease(t / 4.5))
    cx, cy = 560, 1250
    camera(c, cx, cy, z)
    room(c)
    bed_back(c)
    sit_kid(c, 260, 1600, t, JUNE, None, face=1, mood="sad", s=0.8)
    teddy(c, 480, 1600, 0.7, t, arm="off", mood="sad")
    tx_ = lerp(1150, 820, ease(t / 1.6))
    kid(c, tx_, 1560, t, THEO, face=-1, walk=t < 1.6, mood="open" if t > 2.3 else "worried", s=1.0)
    c.restore()
    hx_, hy_ = scr(tx_, 1560 - 370, cx, cy, z)
    if t < 2.3:
        label_at(c, t, LAB[2], 700, 560, hx_ - 10, hy_ - 10, t0=1.0)
    else:
        pop(c, FIX, hx_ - 140, hy_ - 120, t, 2.3)
    overlay(c, t, CAP[2], cap_y=CAPY)


def b4(c, t):
    c.save()
    z = lerp(1.2, 1.3, ease(t / 4.5))
    cx, cy = 520, 1000
    camera(c, cx, cy, z)
    c.set_source_surface(NIGHT, 0, 0)
    c.paint()
    lamp(c, t)
    hands = kid(c, 450, 1350, t, THEO, pose="reach", face=1, mood="happy", s=1.0)
    teddy(c, 660, DESK_TOP + 4, 0.8, t, arm="fixed" if t > 3.6 else "off", rot=-0.05)
    if t <= 3.6:
        teddy_arm(c, 620, DESK_TOP - 80, 0.8, 0.5)
    hx_, hy_ = hands[0]
    stitch = math.sin(t * 6) * 18
    needle_thread(c, hx_ + 10, hy_ - 10 + stitch, 625, DESK_TOP - 90, t)
    circ(c, hx_ + 10, hy_ - 10 + stitch, 14, THEO["skin"])
    desk_front(c)
    c.restore()
    kx, ky = scr(230, 560, cx, cy, z)
    label_at(c, t, LAB[3], 470, 640, kx + 40, ky + 50, t0=1.0)
    overlay(c, t, CAP[3], cap_y=CAPY)


def b5(c, t):
    c.set_source_surface(BLUR_N, 0, 0)
    c.paint()
    src(c, "#000000", 0.15)
    c.paint()
    sc = lerp(3.0, 3.25, ease(t / 4.0))
    teddy(c, W / 2, 1480, sc, t, arm="fixed", rot=math.sin(t * 1.5) * 0.03)
    for i, (sx, sy, r) in enumerate(((260, 700, 30), (830, 760, 36), (220, 1150, 24), (880, 1180, 28),
                                     (540, 560, 22))):
        sparkle(c, sx, sy, r, t, i * 1.3)
    hx_, hy_ = W / 2 - 16 * sc, 1480 - 92 * sc
    label_at(c, t, LAB[4], 300, 470, hx_ - 30, hy_ - 50, t0=1.0)
    overlay(c, t, CAP[4], cap_y=CAPY)


def b6(c, t):
    c.save()
    z = lerp(1.45, 1.55, ease(t / 4.5))
    cx, cy = 360, 1080
    camera(c, cx, cy, z)
    room(c)
    bed_back(c)
    awake = t > 1.0
    sit_kid(c, 230, BED_TOP + 20, t, JUNE_PJ, None, face=1,
            mood="open" if 1.0 < t < 2.4 else ("laugh" if awake else "happy"), s=0.8,
            pose="cheer" if t > 2.4 else "stand")
    teddy(c, 420, BED_TOP + 20, 0.65, t, arm="fixed", rot=-0.05)
    blanket(c)
    note_card(c, 470, BED_TOP + 70, 0.9, 0.06)
    c.restore()
    if t > 1.0:
        ex, ey = scr(230, BED_TOP + 20 - 360, cx, cy, z)
        pop(c, EXCL, ex + 100, ey - 40, t, 1.0)
    nx, ny = scr(470, BED_TOP + 40, cx, cy, z)
    label_at(c, t, LAB[5], 800, 760, nx + 40, ny - 50, t0=1.6)
    overlay(c, t, CAP[5], cap_y=CAPY)


def b7(c, t):
    c.save()
    z = lerp(1.25, 1.32, ease(t / 5.5))
    cx, cy = 540, 1230
    camera(c, cx, cy, z)
    room(c)
    bed_back(c)
    kid(c, 680, 1600, t, THEO, face=-1, mood="laugh", s=1.0, pose="reach" if t < 2.0 else "stand")
    # heart sticker badge on his shirt
    heart(c, 700, 1600 - 165, 18, "#E63946")
    bounce = abs(math.sin(t * 5)) * 20
    hands = kid(c, 460, 1600 - bounce, t, JUNE, pose="carry", face=1, mood="laugh", s=0.85)
    hx_ = (hands[0][0] + hands[1][0]) / 2
    teddy(c, hx_, hands[0][1] + 70, 0.75, t, arm="fixed", wave=True)
    c.restore()
    if t > 0.8:
        hearts_up(c, t - 0.8, y0=1250, n=10)
    tx, ty = scr(700, 1600 - 380, cx, cy, z)
    label_at(c, t, LAB[6], 800, 600, tx + 20, ty - 20, t0=1.2)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("JUNE, 5, TOOK HER", WHT), ("TEDDY EVERYWHERE*", YEL)], size=78),
    caption_img([("UNTIL ONE DAY", WHT), ("HIS ARM RIPPED OFF*", YEL)], size=78),
    caption_img([("HER BIG BROTHER", WHT), ("HAD A PLAN*", YEL)]),
    caption_img([("HE STAYED UP LATE", WHT), ("LEARNING TO SEW*", YEL)], size=78),
    caption_img([("HE EVEN GAVE HIM", WHT), ("A LITTLE HEART*", YEL)]),
    caption_img([("SHE WOKE UP TO", WHT), ("A SURPRISE*", YEL)]),
    caption_img([("NOW SHE CALLS HIM", WHT), ("THE TEDDY DOCTOR*", YEL)], size=78),
]
LAB = [label_img("*mr. buttons*"), label_img("*her best friend*"), label_img("*theo, 10*"),
       label_img("*almost midnight*"), label_img("*a heart patch*"), label_img("*a note from theo*"),
       label_img("*the teddy doctor*")]

SCENES = [("b1", 4.5, b1), ("b2", 4.0, b2), ("b3", 4.5, b3), ("b4", 4.5, b4), ("b5", 4.0, b5),
          ("b6", 4.5, b6), ("b7", 5.5, b7)]

MUSIC = dict(bpm=88, dur=31.5,
             prog=[[53, 57, 60, 65], [55, 59, 62, 67], [52, 55, 59, 64], [57, 60, 64, 69]],
             mel=[72, 74, 77, 76, 74, 72, 74, 72, 71, 72, 74, 79, 77, 76, 74, 71,
                  72, 76, 79, 77, 76, 72, 71, 72, 76, 74, 72, 69, 72, 76, 81, 76])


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


def _blurred(surf):
    buf = bytes(surf.get_data())
    im = Image.frombuffer("RGBA", (W, H), buf, "raw", "BGRA", 0, 1).convert("RGB")
    im = im.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    return pil_to_surface(im)


BED = bedroom_bg()
NIGHT = night_room_bg()
_nb = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
_c = cairo.Context(_nb)
_c.set_source_surface(NIGHT, 0, 0)
_c.paint()
lamp(_c, 0)
BLUR_N = _blurred(_nb)
def _note():
    l1 = text_surface("all better!", 34, "#E63946", path=HAND)
    l2 = text_surface("- theo", 30, "#3A86FF", path=HAND)
    w = max(l1.get_width(), l2.get_width())
    s_ = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, l1.get_height() + l2.get_height())
    c_ = cairo.Context(s_)
    c_.set_source_surface(l1, (w - l1.get_width()) / 2, 0)
    c_.paint()
    c_.set_source_surface(l2, (w - l2.get_width()) / 2, l1.get_height())
    c_.paint()
    return s_


NOTE = _note()
FIX = bubble("I can fix him!", tail="right")
EXCL = text_surface("!", 120, "#FFE135", stroke=10)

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
