"""Story: she gave her little brother the stars.
Toby, 4, is scared of the dark - at night the coat rack's shadow looks like a monster and he hides
under his blanket. Big sister Maya, 9, peeks in and has an idea. She spends her whole Saturday cutting
out glow-in-the-dark stars and sticks them all over his room. When the lights go off his room becomes a
sky - and now he says goodnight to his stars every night.
Usage: python3 she-gave-him-the-stars.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_stars")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-gave-him-the-stars"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), hearts_up(), label_at(), scr(), text_surface()
SL = _load("he-shared-his-sled")  # bubble(), pop()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, hearts_up, label_at, scr, text_surface = LS.kid, LS.hearts_up, LS.label_at, LS.scr, LS.text_surface
bubble, pop = SL.bubble, SL.pop

CAPY = 1700
FLOOR = 1320
MAT = 1150  # mattress top
BED_X0, BED_X1 = 60, 640

TOBY = dict(skin="#F6C89F", hair="#D08C3C", shirt="#4D96FF", stripe="#BDE0FE", pants="#4D96FF", boy=True)
MAYA = dict(skin="#F6C89F", hair="#8A4B22", shirt="#B388EB", stripe="#FFFFFF", pants="#5E60CE",
            bow="#FFE135")
GLOW = "#F7F48B"

rs = random.Random(11)
STARS = []  # glow stars on ceiling and upper wall (x, y, r, rot)
while len(STARS) < 46:
    x, y = rs.uniform(40, 1040), rs.uniform(40, 820)
    if 420 < x < 700 and 380 < y < 760:  # keep the window clear
        continue
    if all((x - a) ** 2 + (y - b) ** 2 > 95 ** 2 for a, b, _, _ in STARS):
        STARS.append((x, y, rs.uniform(16, 30), rs.uniform(0, 1.2)))
STARS.sort(key=lambda p: p[0] * 0.6 + p[1] * 0.4)


# ------------------------------------------------------------------ drawing helpers
def star(c, x, y, r, col, rot=0.0, a=1.0, glow=0.0):
    if glow > 0:
        g = cairo.RadialGradient(x, y, 0, x, y, r * 3.2)
        g.add_color_stop_rgba(0, *hx(col, 0.55 * glow * a))
        g.add_color_stop_rgba(1, *hx(col, 0))
        c.set_source(g)
        c.arc(x, y, r * 3.2, 0, 2 * math.pi)
        c.fill()
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.move_to(0, -r)
    for i in range(1, 10):
        rr_ = r if i % 2 == 0 else r * 0.45
        ang = -math.pi / 2 + i * math.pi / 5
        c.line_to(math.cos(ang) * rr_, math.sin(ang) * rr_)
    c.close_path()
    c.restore()
    src(c, col, a)
    c.fill()


def coat_rack(c, night):
    rx = 760
    src(c, "#7A4E33" if not night else "#3E2E24")
    c.rectangle(rx - 8, FLOOR - 560, 16, 560)
    c.fill()
    c.save(); c.translate(rx, FLOOR - 6); c.scale(60, 14); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.fill()
    src(c, "#2A9D8F" if not night else "#24524D")
    c.move_to(rx - 10, FLOOR - 540)
    c.curve_to(rx - 90, FLOOR - 500, rx - 80, FLOOR - 330, rx - 60, FLOOR - 280)
    c.line_to(rx + 50, FLOOR - 280)
    c.curve_to(rx + 70, FLOOR - 380, rx + 60, FLOOR - 510, rx + 10, FLOOR - 540)
    c.close_path()
    c.fill()
    src(c, "#E63946" if not night else "#6E2C33")
    c.save(); c.translate(rx + 4, FLOOR - 562); c.scale(44, 26); c.arc(0, 0, 1, math.pi, 2 * math.pi)
    c.restore(); c.fill()


def room_bg(kind):
    night = kind == "night"
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    wall = "#3A4A7A" if night else "#A8D8F0"
    src(c, wall)
    c.paint()
    # wallpaper dots
    for yy in range(300, FLOOR, 90):
        for xx in range(30 + (yy // 90 % 2) * 45, W, 90):
            circ(c, xx, yy, 6, "#FFFFFF", 0.06 if night else 0.25)
    src(c, "#2E3B66" if night else "#8CC6E3")
    c.rectangle(0, 0, W, 250)
    c.fill()
    src(c, "#28345A" if night else "#7AB5D3")
    c.rectangle(0, 240, W, 16)
    c.fill()
    # window
    wx, wy, ww, wh = 440, 400, 240, 320
    src(c, "#FFF8E7" if not night else "#C9C3B4")
    rr(c, wx - 18, wy - 18, ww + 36, wh + 36, 14)
    c.fill()
    g = cairo.LinearGradient(0, wy, 0, wy + wh)
    for o, col in ((0, "#0E1A3A"), (1, "#243A6B")) if night else ((0, "#4FB3E8"), (1, "#C9F0FF")):
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.rectangle(wx, wy, ww, wh)
    c.fill()
    if night:
        circ(c, wx + 160, wy + 80, 36, "#FFF4C2")
        circ(c, wx + 176, wy + 68, 32, "#0E1A3A")
        r2 = random.Random(3)
        for _ in range(14):
            circ(c, wx + r2.uniform(10, ww - 10), wy + r2.uniform(10, wh - 10), r2.uniform(2, 4), "#FFFFFF", 0.8)
    else:
        for dx, dy, r in ((60, 110, 30), (95, 98, 38), (130, 112, 28)):
            circ(c, wx + dx, wy + dy, r, "#FFFFFF", 0.9)
    src(c, "#FFF8E7" if not night else "#C9C3B4")
    c.rectangle(wx + ww / 2 - 7, wy, 14, wh)
    c.rectangle(wx, wy + wh / 2 - 7, ww, 14)
    c.fill()
    # curtains
    for sd in (-1, 1):
        src(c, "#E76F51" if not night else "#8C4A4A")
        x0 = wx - 50 if sd < 0 else wx + ww + 10
        c.move_to(x0, wy - 40)
        c.line_to(x0 + 40, wy - 40)
        c.curve_to(x0 + 50, wy + 150, x0 + 20, wy + 300, x0 + (40 if sd < 0 else 0), wy + wh + 60)
        c.line_to(x0, wy + wh + 60)
        c.close_path()
        c.fill()
    src(c, "#B08155" if not night else "#6B5444")
    rr(c, wx - 70, wy - 50, ww + 140, 14, 7)
    c.fill()
    # door on the right
    dx0, dy0 = 840, 760
    src(c, "#F2E2C6" if not night else "#8F8574")
    rr(c, dx0 - 14, dy0 - 14, 228, FLOOR - dy0 + 14, 10)
    c.fill()
    src(c, "#C68B59" if not night else "#5E4A3A")
    rr(c, dx0, dy0, 200, FLOOR - dy0, 6)
    c.fill()
    circ(c, dx0 + 30, dy0 + 300, 11, "#FFD166" if not night else "#B39B5A")
    # floor
    src(c, "#C68B59" if not night else "#5E4434")
    c.rectangle(0, FLOOR, W, H - FLOOR)
    c.fill()
    src(c, "#A87146" if not night else "#4A3529")
    c.set_line_width(4)
    for yy in range(FLOOR + 70, H, 90):
        c.move_to(0, yy)
        c.line_to(W, yy)
    c.stroke()
    # rug
    src(c, "#FF8FA3" if not night else "#7A4A5C")
    c.save(); c.translate(560, FLOOR + 150); c.scale(330, 70); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.fill()
    src(c, "#FFC2D1" if not night else "#94627A")
    c.save(); c.translate(560, FLOOR + 150); c.scale(250, 48); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.fill()
    coat_rack(c, night)
    return s


def bed_back(c, night):
    src(c, "#B08155" if not night else "#5C4434")
    rr(c, BED_X0, 900, 70, FLOOR + 40 - 900, 20)
    c.fill()
    for lx in (BED_X0 + 20, BED_X1 - 30):
        c.rectangle(lx, MAT + 80, 22, FLOOR + 40 - MAT - 80)
    c.fill()
    src(c, "#C89B6D" if not night else "#6B5040")
    rr(c, BED_X0 + 40, MAT + 50, BED_X1 - BED_X0 - 40, 70, 16)
    c.fill()
    src(c, "#FFFFFF" if not night else "#B9BCD0")
    rr(c, BED_X0 + 50, MAT, BED_X1 - BED_X0 - 50, 70, 22)
    c.fill()
    src(c, "#FFF8E7" if not night else "#C8C4D9")
    rr(c, BED_X0 + 80, MAT - 60, 190, 80, 36)
    c.fill()


def blanket(c, top_y, night, x0=230):
    col = "#FFB703" if not night else "#9C7A2E"
    src(c, col)
    c.move_to(x0, top_y + 30)
    c.curve_to(x0, top_y - 6, x0 + 30, top_y, x0 + 60, top_y)
    c.line_to(BED_X1 + 10, top_y + 20)
    c.line_to(BED_X1 + 20, MAT + 120)
    c.line_to(x0 - 10, MAT + 120)
    c.close_path()
    c.fill()
    r = random.Random(5)
    for i in range(7):
        star(c, x0 + 70 + i * 52, top_y + 40 + (i % 2) * 34, 12, "#FFFFFF", r.uniform(0, 1), 0.55)


def head(c, x, y, L, mood="happy", look=0.0, s=1.0, sleep=False):
    """a lying/sitting head with kid-style hair; look shifts the eyes left/right"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    circ(c, -57, 10, 13, L["skin"])
    circ(c, 57, 10, 13, L["skin"])
    circ(c, 0, 0, 58, L["skin"])
    src(c, L["hair"])
    c.arc(0, -6, 60, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    for bx in (-36, -12, 12, 36):
        circ(c, bx, -14, 16, L["hair"])
    circ(c, 10, -62, 16, L["hair"])
    ex = look * 12
    if sleep:
        src(c, "#2B2D42")
        c.set_line_width(6)
        for sd in (-1, 1):
            c.arc(ex + sd * 22, 12, 9, 0.1 * math.pi, 0.9 * math.pi)
            c.stroke()
    else:
        big = 12 if mood in ("scared", "wow") else 9
        for sd in (-1, 1):
            circ(c, ex + sd * 22, 14, big, "#FFFFFF" if mood == "scared" else "#2B2D42")
            circ(c, ex + sd * 22 + look * 3, 14, 7 if mood == "scared" else 0, "#2B2D42")
            circ(c, ex + sd * 22 + 3, 10, 3, "#FFFFFF")
    if mood == "scared":
        src(c, L["hair"])
        c.set_line_width(6)
        for sd in (-1, 1):
            c.move_to(ex + sd * 12, -8)
            c.line_to(ex + sd * 32, -2)
            c.stroke()
    circ(c, ex - 36, 34, 11, "#F28482", 0.65)
    circ(c, ex + 36, 34, 11, "#F28482", 0.65)
    src(c, "#7A3E2B")
    c.set_line_width(5)
    if mood == "wow":
        c.save(); c.translate(ex, 40); c.scale(10, 13); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.fill()
    elif mood == "scared":
        c.arc(ex, 48, 10, math.pi * 1.2, math.pi * 1.8)
        c.stroke()
    else:
        c.arc(ex, 28, 12, 0.15 * math.pi, 0.85 * math.pi)
        c.stroke()
    c.restore()


def darken(c, a=0.45):
    src(c, "#0B1030", a)
    c.paint()


def door_light(c, k):
    """light wedge from the opening door, drawn in world coords"""
    if k <= 0:
        return
    src(c, "#2A2416")
    c.rectangle(840, 760, 200 * k, FLOOR - 760)
    c.fill()
    g = cairo.LinearGradient(840, 0, 300, 0)
    g.add_color_stop_rgba(0, *hx("#FFE8A3", 0.55 * k))
    g.add_color_stop_rgba(1, *hx("#FFE8A3", 0))
    c.set_source(g)
    c.move_to(840, 760)
    c.line_to(840, FLOOR)
    c.line_to(380, H)
    c.line_to(840 + 120, H)
    c.line_to(840 + 200 * k, FLOOR)
    c.close_path()
    c.fill()


def bulb(c, x, y, s, a):
    g = cairo.RadialGradient(x, y, 0, x, y, 90 * s)
    g.add_color_stop_rgba(0, *hx("#FFE135", 0.6 * a))
    g.add_color_stop_rgba(1, *hx("#FFE135", 0))
    c.set_source(g)
    c.arc(x, y, 90 * s, 0, 2 * math.pi)
    c.fill()
    circ(c, x, y, 34 * s, "#FFE135", a)
    src(c, "#9AA0A6", a)
    rr(c, x - 16 * s, y + 26 * s, 32 * s, 24 * s, 6 * s)
    c.fill()


def sit_kid(c, x, t, L, mood="happy", pose="stand", face=0):
    """kid sitting up in bed: body hidden under the blanket"""
    h = kid(c, x, MAT + 110, t, L, face=face, mood=mood, pose=pose)
    return h


# ------------------------------------------------------------------ scenes
def n1(c, t):
    z = lerp(1.35, 1.5, ease(t / 4.5))
    cx, cy = 340, 1060
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(NIGHT, 0, 0)
    c.paint()
    bed_back(c, True)
    look = math.sin(t * 2.2)
    head(c, 190, MAT - 70, TOBY, mood="scared", look=look)
    blanket(c, MAT - 24, True, x0=150)
    c.restore()
    darken(c, 0.3)
    hx_, hy_ = scr(180, MAT - 110, cx, cy, z)
    label_at(c, t, LAB[0], 560, 760, hx_ + 40, hy_ - 30)
    overlay(c, t, CAP[0], cap_y=CAPY)


def n2(c, t):
    z = 1.1
    cx, cy = 560, 1000
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(NIGHT, 0, 0)
    c.paint()
    # the big wobbly shadow of the coat rack
    wob = math.sin(t * 2.5) * 10
    src(c, "#0A0F26", 0.75)
    c.move_to(700, FLOOR - 20)
    c.curve_to(520 + wob, FLOOR - 300, 560 - wob, 560, 640, 470)
    c.curve_to(650, 380, 700, 380, 720, 450)
    c.curve_to(760, 360, 810, 360, 810, 470)
    c.curve_to(860, 560, 830, 900, 830, FLOOR - 20)
    c.close_path()
    c.fill()
    coat_rack(c, True)  # rack drawn again in front of its shadow
    bed_back(c, True)
    hide = ease((t - 1.2) / 0.5)
    head(c, 190, MAT - 70 + hide * 20, TOBY, mood="scared", look=1.0)
    blanket(c, MAT - 24 - hide * 16, True, x0=150)
    c.restore()
    darken(c, 0.3)
    rx, ry = scr(760, FLOOR - 420, cx, cy, z)
    label_at(c, t, LAB[1], 820, 380, rx, ry - 40, t0=1.6)
    overlay(c, t, CAP[1], cap_y=CAPY)


def n3(c, t):
    z = 1.1
    cx, cy = 560, 1000
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(NIGHT, 0, 0)
    c.paint()
    k = ease(t / 0.8)
    door_light(c, k)
    kid(c, 920, FLOOR + 10, t, MAYA, face=-1, mood="open" if t > 2 else "happy", s=1.0)
    bed_back(c, True)
    head(c, 190, MAT - 50, TOBY, mood="scared", look=1.0)
    blanket(c, MAT - 40, True, x0=150)
    c.restore()
    darken(c, 0.22)
    mx, my = scr(920, FLOOR - 300, cx, cy, z)
    if t > 2.0:
        a = min(1, (t - 2.0) / 0.2)
        bulb(c, mx, my - 200 - math.sin(t * 4) * 6, 0.8 + 0.2 * back_out((t - 2.0) / 0.3), a)
    label_at(c, t, LAB[2], 520, 640, mx - 70, my - 60, t0=0.6)
    overlay(c, t, CAP[2], cap_y=CAPY)


def table(c, x, y):
    src(c, "#E9C46A")
    rr(c, x - 170, y, 340, 26, 10)
    c.fill()
    src(c, "#C9A54A")
    c.rectangle(x - 150, y + 26, 20, FLOOR + 60 - y - 26)
    c.rectangle(x + 130, y + 26, 20, FLOOR + 60 - y - 26)
    c.fill()


def n4(c, t):
    z = lerp(1.3, 1.45, ease(t / 4.5))
    cx, cy = 560, 1080
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(DAY, 0, 0)
    c.paint()
    h = kid(c, 500, FLOOR + 60, t, MAYA, face=1, mood="happy", pose="reach")
    table(c, 640, FLOOR - 160)
    n = int(min(18, t * 5))
    r = random.Random(4)
    for i in range(n):
        star(c, 560 + r.uniform(0, 150), FLOOR - 172 - (i // 5) * 14 - r.uniform(0, 8), 20, GLOW,
             r.uniform(0, 1.2))
    # the star being cut, in her hands
    hx_ = (h[0][0] + h[1][0]) / 2
    star(c, hx_ + 10, h[0][1] + 10, 26, GLOW, t * 0.5)
    src(c, "#9AA0A6")
    c.set_line_width(6)
    snip = math.sin(t * 14) * 0.25
    for sd in (-1, 1):
        c.move_to(hx_ + 40, h[0][1] + 16)
        c.line_to(hx_ + 90, h[0][1] + 16 + sd * (10 + snip * 30))
    c.stroke()
    c.restore()
    sx, sy = scr(640, FLOOR - 200, cx, cy, z)
    label_at(c, t, LAB[3], 780, 640, sx + 20, sy - 40, t0=1.2)
    overlay(c, t, CAP[3], cap_y=CAPY)


def n5(c, t):
    z = 1.0
    cx, cy = 540, 960
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(DAY, 0, 0)
    c.paint()
    bed_back(c, False)
    blanket(c, MAT - 10, False, x0=150)
    # stars appear one by one, in order
    n = len(STARS) * min(1, t / 3.8)
    for i, (x, y, r, rot) in enumerate(STARS):
        if i < n:
            k = min(1, (n - i) / 1.5)
            star(c, x, y, r * (0.5 + 0.5 * back_out(k)), GLOW, rot)
    # stool + maya reaching up
    mx = 300 + 400 * ease(t / 4.5)
    src(c, "#E76F51")
    rr(c, mx - 70, FLOOR - 120, 140, 24, 8)
    c.fill()
    c.rectangle(mx - 60, FLOOR - 100, 18, 140)
    c.rectangle(mx + 42, FLOOR - 100, 18, 140)
    c.fill()
    kid(c, mx, FLOOR - 120, t, MAYA, face=0, mood="laugh", pose="cheer")
    c.restore()
    overlay(c, t, CAP[4], cap_y=CAPY)


def n6(c, t):
    z = 1.0
    cx, cy = 540, 960
    off = ease((t - 0.6) / 0.6)  # lights go off
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(DAY, 0, 0)
    c.paint()
    if off > 0:
        c.set_source_surface(NIGHT, 0, 0)
        c.paint_with_alpha(off)
    bed_back(c, off > 0.5)
    sit_kid(c, 230, t, TOBY, mood="open" if t > 1.4 else "happy", face=1)
    blanket(c, MAT + 6, off > 0.5, x0=150)
    kid(c, 760, FLOOR + 40, t, MAYA, face=-1, mood="laugh" if t > 2 else "happy")
    c.restore()
    darken(c, 0.4 * off)
    for i, (x, y, r, rot) in enumerate(STARS):
        tw = 0.75 + 0.25 * math.sin(t * 3 + i * 1.7)
        star(c, x, y, r, GLOW, rot, a=lerp(1, tw, off), glow=off * tw)
    hx_, hy_ = scr(230, MAT - 300, cx, cy, z)
    label_at(c, t, LAB[5], 260, 700, hx_ + 5, hy_ + 45, t0=1.6)
    overlay(c, t, CAP[5], cap_y=CAPY)


def n7(c, t):
    z = lerp(1.25, 1.12, ease(t / 5))
    cx, cy = 380, 1000
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(NIGHT, 0, 0)
    c.paint()
    bed_back(c, True)
    head(c, 190, MAT - 66, TOBY, sleep=True)
    blanket(c, MAT - 4, True, x0=150)
    kid(c, 720, FLOOR + 20, t, MAYA, face=-1, mood="happy")
    c.restore()
    darken(c, 0.35)
    for i, (x, y, r, rot) in enumerate(STARS):
        sx, sy = scr(x, y, cx, cy, z)
        tw = 0.75 + 0.25 * math.sin(t * 3 + i * 1.7)
        star(c, sx, sy, r * z, GLOW, rot, a=tw, glow=tw)
    # zzz
    hx_, hy_ = scr(230, MAT - 120, cx, cy, z)
    for i in range(3):
        u = (t * 0.6 + i / 3) % 1
        put(c, ZZZ, hx_ + 40 + u * 120, hy_ - u * 220, 0.6 + 0.6 * u, min(1, (1 - u) * 3))
    hearts_up(c, t, y0=1400, n=7, seed=12)
    gx, gy = scr(200, MAT - 130, cx, cy, z)
    label_at(c, t, LAB[6], 420, 560, gx + 10, gy - 20, t0=1.2)
    overlay(c, t, CAP[6], cap_y=CAPY)


def cap(lines, size=86):
    """caption_img that shrinks until it fits the frame width"""
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


CAP = [
    cap([("TOBY WAS SO SCARED", WHT), ("OF THE DARK*", YEL)], 80),
    cap([("THE SHADOWS LOOKED", WHT), ("LIKE MONSTERS*", YEL)], 80),
    cap([("THEN HIS BIG SISTER", WHT), ("HAD AN IDEA*", YEL)], 80),
    cap([("SHE SPENT ALL SATURDAY", WHT), ("CUTTING GLOW STARS*", YEL)], 76),
    cap([("AND STUCK THEM", WHT), ("ALL OVER HIS ROOM*", YEL)], 80),
    cap([("LIGHTS OFF...", WHT), ("HIS ROOM BECAME A SKY*", YEL)], 78),
    cap([("NOW HE SAYS GOODNIGHT", WHT), ("TO HIS STARS*", YEL)], 78),
]
LAB = [label_img("*toby, 4*"), label_img("*just his coat*"), label_img("*maya, 9*"), label_img("*glow stars*"),
       None, label_img("*wow*"), label_img("*not scared anymore*")]

SCENES = [("n1", 4.5, n1), ("n2", 4.5, n2), ("n3", 4.0, n3), ("n4", 4.5, n4), ("n5", 4.5, n5),
          ("n6", 4.5, n6), ("n7", 5.0, n7)]

MUSIC = dict(bpm=76, dur=31.5,
             prog=[[53, 57, 60, 64], [52, 55, 60, 64], [50, 53, 57, 60], [55, 59, 62, 65]],
             mel=[77, 76, 72, 76, 77, 79, 81, 79, 76, 72, 74, 76, 72, 71, 72, 74,
                  74, 77, 76, 74, 72, 74, 72, 69, 71, 72, 74, 76, 79, 77, 76, 74])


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


NIGHT = room_bg("night")
DAY = room_bg("day")
ZZZ = text_surface("z", 60, "#FFFFFF", stroke=6)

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
