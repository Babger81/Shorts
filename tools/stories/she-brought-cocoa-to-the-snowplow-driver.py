"""Story: she brought hot cocoa to the snowplow driver on Christmas Eve.
On Christmas Eve, while every house on the street glows and everyone is home and warm, snowplow
driver Mr. Ray clears the roads all night, alone. Lucy, 7, sees his orange light from her window.
She and Dad make a thermos of hot cocoa and a plate of cookies and wait on the sidewalk to say
thank you. He gets happy tears - nobody had ever done that. Now he honks twice outside her house
every snow day, with her heart drawing taped to his door.
Usage: python3 cocoa-for-the-snowplow-driver.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_plow")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-brought-cocoa-to-the-snowplow-driver"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), adult(), hearts_up(), label_at(), scr(), text_surface()
SW = _load("snowman-window")  # pine(), Snow
SL = _load("he-shared-his-sled")  # beanie(), bubble(), pop(), room_bg()
TR = _load("a-little-tree-for-mrs-june")  # house(), distant_row(), kitchen_bg(), table()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, text_surface = (LS.kid, LS.adult, LS.hearts_up, LS.label_at,
                                                      LS.scr, LS.text_surface)
beanie, bubble, pop = SL.beanie, SL.bubble, SL.pop

CAPY = 1700
BASE = TR.BASE      # 1200 house base
FEET = 1310         # sidewalk feet line
ROADY = 1480        # truck wheel bottoms
LWIN = (70, 830, 210, 200)  # Lucy's window on her house

LUCY = dict(skin="#F6C89F", hair="#5A3825", shirt="#E63946", stripe="#FFFFFF", pants="#3D405B", bow="#FFE135")
LUCY_PJ = dict(skin="#F6C89F", hair="#5A3825", shirt="#B388EB", stripe="#FFFFFF", pants="#7B6CD9", bow="#FFE135")
DAD = dict(skin="#F6C89F", hair="#5A3825", shirt="#2A6F97", pants="#3D405B", moustache=True)
ORANGE, ORANGE_D = "#FF8C1A", "#D96C00"


# ------------------------------------------------------------------ props
def driver_head(c, x, y, r, t, mood="tired"):
    s = r / 58
    circ(c, x, y, r, "#E8B48A")
    circ(c, x - r * 0.95, y + 8 * s, 13 * s, "#E8B48A")
    ex = x + 10 * s
    if mood == "tired":
        src(c, "#2B2D42")
        c.set_line_width(5 * s)
        for sd in (-1, 1):
            c.move_to(ex + sd * 22 * s - 10 * s, y + 12 * s)
            c.line_to(ex + sd * 22 * s + 10 * s, y + 12 * s)
            c.stroke()
            circ(c, ex + sd * 22 * s, y + 17 * s, 5 * s, "#2B2D42")
    elif mood in ("happy", "tears"):
        src(c, "#2B2D42")
        c.set_line_width(6 * s)
        for sd in (-1, 1):
            c.arc(ex + sd * 22 * s, y + 16 * s, 9 * s, math.pi * 1.1, math.pi * 1.9)
            c.stroke()
        circ(c, ex - 34 * s, y + 32 * s, 11 * s, "#F28482", 0.6)
        circ(c, ex + 34 * s, y + 32 * s, 11 * s, "#F28482", 0.6)
    else:  # surprised
        for sd in (-1, 1):
            circ(c, ex + sd * 22 * s, y + 12 * s, 8 * s, "#2B2D42")
            circ(c, ex + sd * 22 * s + 3 * s, y + 9 * s, 2.6 * s, "#FFFFFF")
    # moustache
    src(c, "#8A8A8A")
    c.save(); c.translate(ex, y + 36 * s); c.scale(1, 0.45)
    c.arc(-12 * s, 0, 14 * s, 0, 2 * math.pi); c.arc(12 * s, 0, 14 * s, 0, 2 * math.pi)
    c.restore(); c.fill()
    src(c, "#7A3E2B")
    if mood == "tired":
        yawn = 0.5 + 0.5 * math.sin(t * 1.6)
        c.save(); c.translate(ex, y + 52 * s); c.scale(1, 0.6 + 0.6 * yawn)
        c.arc(0, 0, 10 * s, 0, 2 * math.pi); c.restore(); c.fill()
    elif mood == "surprised":
        c.arc(ex, y + 52 * s, 9 * s, 0, 2 * math.pi)
        c.fill()
    else:
        c.arc(ex, y + 44 * s, 14 * s, 0, math.pi)
        c.close_path()
        c.fill()
    if mood == "tears":
        for k, sd in enumerate((-1, 1)):
            u = (t * 0.8 + k * 0.5) % 1.0
            src(c, "#7CC4EE", 1 - u * 0.6)
            tx, ty = ex + sd * 30 * s, y + 26 * s + u * 26 * s
            c.move_to(tx, ty)
            c.curve_to(tx - 9 * s, ty + 16 * s, tx + 9 * s, ty + 16 * s, tx, ty)
            c.fill()
    # orange beanie
    src(c, ORANGE)
    c.arc(x, y - 10 * s, r + 4 * s, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    src(c, "#FFE8CC")
    rr(c, x - r - 8 * s, y - 22 * s, 2 * r + 16 * s, 22 * s, 11 * s)
    c.fill()
    circ(c, x, y - r - 20 * s, 16 * s, "#FFE8CC")


def wheel(c, x, y, r, t, spin):
    circ(c, x, y, r, "#22252B")
    circ(c, x, y, r * 0.52, "#9AA1AC")
    src(c, "#5C636E")
    c.set_line_width(5)
    for k in range(4):
        a = spin + k * math.pi / 2
        c.move_to(x, y)
        c.line_to(x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5)
    c.stroke()
    circ(c, x, y, r * 0.16, "#3A3F47")


def plow(c, x, y, t, mood="tired", moving=True, beacon=True, heart_door=False, arm=0.0, glow=True):
    """Snowplow facing right. x = cab front, y = road line (wheel bottoms)."""
    spin = -x / 48.0
    # headlight beam
    if glow:
        g = cairo.LinearGradient(x + 20, 0, x + 520, 0)
        g.add_color_stop_rgba(0, *hx("#FFF3C4", 0.45))
        g.add_color_stop_rgba(1, *hx("#FFF3C4", 0))
        c.set_source(g)
        c.move_to(x + 20, y - 150); c.line_to(x + 520, y - 230); c.line_to(x + 520, y + 10)
        c.line_to(x + 20, y - 120); c.close_path(); c.fill()
    # chassis
    src(c, "#3A3F47")
    rr(c, x - 440, y - 120, 470, 50, 10)
    c.fill()
    # dump bed with snow-salt
    src(c, ORANGE_D)
    rr(c, x - 445, y - 285, 265, 175, 14)
    c.fill()
    src(c, ORANGE)
    rr(c, x - 435, y - 275, 245, 40, 10)
    c.fill()
    src(c, "#B8C0CC")
    for k in range(3):
        rr(c, x - 425 + k * 80, y - 220, 60, 80, 8)
    c.fill()
    src(c, "#FFFFFF")
    c.move_to(x - 445, y - 285)
    c.curve_to(x - 400, y - 320, x - 300, y - 300, x - 180, y - 288)
    c.line_to(x - 180, y - 280); c.line_to(x - 445, y - 278); c.close_path(); c.fill()
    # cab
    src(c, ORANGE)
    rr(c, x - 185, y - 345, 210, 240, 26)
    c.fill()
    src(c, ORANGE_D)
    c.rectangle(x - 185, y - 160, 210, 14)
    c.fill()
    # window + driver
    wx, wy, ww, wh = x - 160, y - 322, 150, 115
    src(c, "#1F2A44")
    rr(c, wx, wy, ww, wh, 16)
    c.fill()
    rg = cairo.RadialGradient(wx + ww / 2, wy + wh, 10, wx + ww / 2, wy + wh, 140)
    rg.add_color_stop_rgba(0, *hx("#FFD58A", 0.55))
    rg.add_color_stop_rgba(1, *hx("#FFD58A", 0))
    c.save()
    rr(c, wx, wy, ww, wh, 16)
    c.clip()
    c.set_source(rg)
    c.paint()
    bob = math.sin(t * 6) * 2 if moving else 0
    driver_head(c, wx + 70, wy + 64 + bob, 40, t, mood)
    src(c, "#5A6B8C")
    rr(c, wx + 20, wy + 98 + bob, 100, 40, 18)  # shoulders
    c.fill()
    c.restore()
    src(c, "#FFFFFF", 0.18)
    c.move_to(wx + 100, wy); c.line_to(wx + 130, wy); c.line_to(wx + 70, wy + wh); c.line_to(wx + 40, wy + wh)
    c.close_path(); c.fill()
    # door + handle
    src(c, ORANGE_D)
    c.set_line_width(4)
    rr(c, wx - 6, wy + wh + 14, ww + 12, 120, 10)
    c.stroke()
    rr(c, wx + ww - 40, wy + wh + 40, 28, 10, 5)
    c.fill()
    if heart_door:
        src(c, "#FFFFFF")
        rr(c, wx + 18, wy + wh + 30, 88, 76, 4)
        c.fill()
        heart(c, wx + 62, wy + wh + 72, 26, "#E63946")
    # beacon
    src(c, "#3A3F47")
    rr(c, x - 112, y - 362, 56, 20, 6)
    c.fill()
    if beacon:
        k = (math.sin(t * 9) + 1) / 2
        rg = cairo.RadialGradient(x - 84, y - 372, 4, x - 84, y - 372, 110)
        rg.add_color_stop_rgba(0, *hx("#FFB703", 0.25 + 0.5 * k))
        rg.add_color_stop_rgba(1, *hx("#FFB703", 0))
        c.set_source(rg)
        c.arc(x - 84, y - 372, 110, 0, 2 * math.pi)
        c.fill()
    circ(c, x - 84, y - 372, 22, "#FFB703")
    circ(c, x - 90, y - 378, 7, "#FFF3C4")
    # headlight
    circ(c, x + 14, y - 140, 16, "#FFF3C4")
    # blade arm + blade
    src(c, "#3A3F47")
    c.rectangle(x + 20, y - 100, 60, 22)
    c.fill()
    c.save()
    c.translate(x + 110, y - 10)
    src(c, "#FFD23F")
    c.move_to(-30, -150)
    c.curve_to(10, -130, 30, -80, 40, 0)
    c.line_to(0, 0)
    c.curve_to(-6, -60, -20, -110, -46, -140)
    c.close_path()
    c.fill()
    src(c, "#2B2D42")
    for k in range(4):
        c.save()
        c.rectangle(-60, -150 + k * 40, 120, 16)
        c.clip()
        c.move_to(-30, -150); c.curve_to(10, -130, 30, -80, 40, 0); c.line_to(0, 0)
        c.curve_to(-6, -60, -20, -110, -46, -140); c.close_path(); c.fill()
        c.restore()
    c.restore()
    # wheels
    wheel(c, x - 60, y - 48, 50, t, spin)
    wheel(c, x - 360, y - 48, 50, t, spin)
    if moving:  # snow spray off the blade
        r = random.Random(int(t * 30))
        for i in range(14):
            u = ((t * 2.2 + i / 14.0) % 1.0)
            sx = x + 150 + u * 120 + r.uniform(-10, 10)
            sy = y - 30 - math.sin(u * math.pi) * 110 - i * 2
            circ(c, sx, sy, 10 * (1 - u) + 4, "#FFFFFF", 0.9 - 0.6 * u)
    # driver arm out of window with a mug
    if arm > 0:
        hxp, hyp = wx + ww + 30 * arm, wy + 70
        src(c, "#5A6B8C")
        c.set_line_width(26)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(wx + ww - 20, wy + wh - 10)
        c.line_to(hxp, hyp + 30)
        c.stroke()
        mug(c, hxp + 18, hyp + 10, 0.9, t)
        circ(c, hxp, hyp + 26, 16, "#E8B48A")


def mug(c, x, y, s, t, steam_on=True):
    """y = mug bottom"""
    src(c, "#FFFFFF")
    c.set_line_width(9 * s)
    c.arc(x + 34 * s, y - 34 * s, 16 * s, -math.pi / 2, math.pi / 2)
    c.stroke()
    src(c, "#E63946")
    rr(c, x - 30 * s, y - 70 * s, 64 * s, 70 * s, 10 * s)
    c.fill()
    heart(c, x + 2 * s, y - 30 * s, 14 * s, "#FFFFFF")
    if steam_on:
        steam(c, x, y - 76 * s, t, s)


def steam(c, x, y, t, s=1.0):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(7 * s)
    for k in range(3):
        u = (t * 0.7 + k / 3) % 1.0
        src(c, "#FFFFFF", 0.7 * (1 - u))
        bx = x + (k - 1) * 18 * s
        by = y - u * 60 * s
        c.move_to(bx, by)
        c.curve_to(bx - 12 * s, by - 20 * s, bx + 12 * s, by - 34 * s, bx, by - 54 * s)
        c.stroke()


def thermos(c, x, y, s=1.0):
    """y = bottom"""
    src(c, "#2A9D8F")
    rr(c, x - 34 * s, y - 170 * s, 68 * s, 170 * s, 18 * s)
    c.fill()
    src(c, "#21867A")
    c.rectangle(x - 34 * s, y - 110 * s, 68 * s, 18 * s)
    c.fill()
    src(c, "#D9D9D9")
    rr(c, x - 28 * s, y - 202 * s, 56 * s, 36 * s, 8 * s)
    c.fill()
    star_ = TR.star
    star_(c, x, y - 52 * s, 18 * s, "#FFE135")


def cookie_plate(c, x, y, n=5, s=1.0):
    src(c, "#FFFFFF")
    c.save(); c.translate(x, y); c.scale(1, 0.28); c.arc(0, 0, 110 * s, 0, 2 * math.pi); c.restore(); c.fill()
    src(c, "#D9E2EC")
    c.save(); c.translate(x, y); c.scale(1, 0.22); c.arc(0, 0, 80 * s, 0, 2 * math.pi); c.restore(); c.fill()
    pos = [(-50, -14), (0, -18), (50, -14), (-25, -40), (25, -40), (0, -62)]
    for i in range(min(n, 6)):
        px, py = pos[i]
        cx_, cy_ = x + px * s, y + py * s
        circ(c, cx_, cy_, 30 * s, "#D99A5B")
        circ(c, cx_, cy_, 26 * s, "#E8B072")
        for dx, dy in ((-10, -6), (8, -10), (2, 8), (12, 6)):
            circ(c, cx_ + dx * s, cy_ + dy * s, 4.5 * s, "#5A3825")


# ------------------------------------------------------------------ backgrounds
def street_bg(kind="night"):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    rnd = random.Random(2)
    if kind == "night":
        g = cairo.LinearGradient(0, 0, 0, BASE)
        for o, col in ((0, "#121838"), (0.6, "#26366E"), (1, "#4D529A")):
            g.add_color_stop_rgba(o, *hx(col))
        c.set_source(g)
        c.paint()
        for i in range(70):
            circ(c, rnd.uniform(0, W), rnd.uniform(0, 640), rnd.uniform(1.5, 4), "#FFFFFF", rnd.uniform(0.5, 0.95))
        rg = cairo.RadialGradient(880, 230, 30, 880, 230, 220)
        rg.add_color_stop_rgba(0, *hx("#FFF6D5", 0.5))
        rg.add_color_stop_rgba(1, *hx("#FFF6D5", 0))
        c.set_source(rg)
        c.paint()
        circ(c, 880, 230, 70, "#FFF6D5")
        TR.distant_row(c)
    else:
        g = cairo.LinearGradient(0, 0, 0, BASE)
        for o, col in ((0, "#6CC3F0"), (1, "#DDF3FF")):
            g.add_color_stop_rgba(o, *hx(col))
        c.set_source(g)
        c.paint()
        circ(c, 860, 260, 85, "#FFF6CC")
        for cx, cy, sc in ((200, 280, 1.0), (620, 430, 0.8)):
            for dx, dy, r in ((0, 0, 60), (55, -20, 70), (115, 5, 55), (55, 25, 55)):
                circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.9)
        src(c, "#E3EEF8")
        c.move_to(0, 760); c.curve_to(300, 650, 700, 720, W, 640); c.line_to(W, BASE); c.line_to(0, BASE)
        c.close_path(); c.fill()
        for i in range(10):
            SW.pine(c, 40 + i * 110 + rnd.uniform(-20, 20), 800 - i * 9, rnd.uniform(140, 190))
    SW.pine(c, 525, BASE - 10, 360)
    src(c, "#E6EEF8")
    c.rectangle(0, BASE - 10, W, 1260 - BASE + 10)
    c.fill()
    TR.house(c, 10, 470, 740, "#F2C894", "#E2B47E", "#6D4C41", True, LWIN, (330, 800, 120, 400),
             lights=True, wreath=True)
    TR.house(c, 590, 1070, 720, "#B5D3E7", "#A3C3DA", "#5C5470", True, (640, 800, 230, 220),
             (920, 790, 120, 410), lights=True)
    # sidewalk
    src(c, "#C9D3E6" if kind == "day" else "#9AA6C4")
    c.rectangle(0, 1250, W, 75)
    c.fill()
    src(c, "#AEB9D1" if kind == "day" else "#8792B3")
    c.rectangle(0, 1322, W, 14)
    c.fill()
    # road
    src(c, "#5E6680" if kind == "night" else "#7D869C")
    c.rectangle(0, 1336, W, 190)
    c.fill()
    src(c, "#FFFFFF", 0.35)
    for x in range(0, W, 140):
        c.rectangle(x + 20, 1440, 70, 10)
    c.fill()
    # snowbank in front
    src(c, "#EEF4FB")
    c.move_to(0, H)
    c.line_to(0, 1530)
    c.curve_to(250, 1500, 600, 1550, W, 1515)
    c.line_to(W, H)
    c.close_path()
    c.fill()
    for i in range(24):
        x, y = rnd.uniform(0, W), rnd.uniform(1580, H)
        c.save(); c.translate(x, y); c.scale(1, 0.25)
        circ(c, 0, 0, rnd.uniform(40, 90), "#C9D6E8", 0.5)
        c.restore()
    return s


def window_seat_bg():
    s = SL.room_bg()
    c = cairo.Context(s)
    # window seat
    src(c, "#8B5A3C")
    c.rectangle(360, 1150, 660, 200)
    c.fill()
    src(c, "#FF8FA3")
    rr(c, 350, 1120, 680, 44, 20)
    c.fill()
    return s


def win_plow(c, t):
    """tiny plow passing outside the bedroom window"""
    wx, wy, ww, wh = 560, 380, 420, 460
    c.save()
    c.rectangle(wx, wy, ww, wh)
    c.clip()
    x = lerp(wx - 60, wx + ww + 200, min(1.0, t / 3.6))
    c.translate(x, wy + wh - 40)
    c.scale(0.28, 0.28)
    plow(c, 0, 0, t, moving=False, glow=True)
    c.restore()
    src(c, "#F6E7CB")
    c.rectangle(wx + ww / 2 - 8, wy, 16, wh)
    c.rectangle(wx, wy + wh / 2 - 8, ww, 16)
    c.fill()


# ------------------------------------------------------------------ scenes
def street(c, t, bg=None):
    c.set_source_surface(bg or BG, 0, 0)
    c.paint()


def a1(c, t):
    c.save()
    z = lerp(1.0, 1.12, ease(t / 4.5))
    cx, cy = 540, 1000
    camera(c, cx, cy, z)
    street(c, t)
    px = lerp(-150, 780, t / 4.5)
    plow(c, px, ROADY, t)
    c.restore()
    SNOW.draw(c, t)
    tx, ty = scr(px - 85, ROADY - 400, cx, cy, z)
    label_at(c, t, LAB[0], min(max(tx + 60, 240), 840), 520, tx, ty, t0=1.0)
    overlay(c, t, CAP[0], cap_y=CAPY)


def a2(c, t):
    c.save()
    z = lerp(2.3, 2.45, ease(t / 4.0))
    px = 620
    cx, cy = px - 60, ROADY - 250
    camera(c, cx, cy, z)
    street(c, t)
    plow(c, px, ROADY, t, mood="tired")
    c.restore()
    SNOW.draw(c, t + 5)
    tx, ty = scr(px - 120, ROADY - 330, cx, cy, z)
    label_at(c, t, LAB[1], 300, 360, tx - 40, ty - 60, t0=1.1)
    overlay(c, t, CAP[1], cap_y=CAPY)


def a3(c, t):
    c.save()
    z = lerp(1.25, 1.35, ease(t / 4.5))
    cx, cy = 620, 820
    camera(c, cx, cy, z)
    c.set_source_surface(ROOM, 0, 0)
    c.paint()
    win_plow(c, t)
    kid(c, 440, 1130, t, LUCY_PJ, face=1, mood="open" if t > 1.2 else "happy",
        pose="reach" if 1.5 < t < 2.6 else "stand")
    c.restore()
    tx, ty = scr(440, 1130 - 360, cx, cy, z)
    if t < 2.6:
        label_at(c, t, LAB[2], 250, 330, tx - 30, ty - 10, t0=0.8)
    else:
        pop(c, IDEA, tx + 150, ty - 90, t, 2.6)
    overlay(c, t, CAP[2], cap_y=CAPY)


def a4(c, t):
    c.save()
    z = lerp(1.3, 1.4, ease(t / 4.5))
    cx, cy = 540, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(KITCHEN, 0, 0)
    c.paint()
    adult(c, 780, 1500, t, DAD, face=-1, mood="happy", pose="cup")
    mug(c, 780 - 70 + 4, 1500 - 300 + 30, 0.8, t)
    kid(c, 300, 1430, t, LUCY_PJ, face=1, mood="happy", pose="reach")
    TR.table(c)
    thermos(c, 540, TR.TABLE_TOP, 1.0)
    steam(c, 540, TR.TABLE_TOP - 215, t)
    n = min(6, 2 + int(t / 0.7))
    cookie_plate(c, 420, TR.TABLE_TOP + 4, n)
    c.restore()
    tx, ty = scr(440, TR.TABLE_TOP - 60, cx, cy, z)
    label_at(c, t, LAB[3], 620, 640, tx + 10, ty - 50, t0=1.4)
    overlay(c, t, CAP[3], cap_y=CAPY)


def a5(c, t):
    c.save()
    z = 1.25
    cx, cy = 600, 1100
    camera(c, cx, cy, z)
    street(c, t)
    adult(c, 240, FEET, t, DAD, face=1, mood="happy", s=0.95)
    beanie(c, 240, FEET - 145 * 0.95, 0.95, "#2A9D8F")
    arrive = ease(t / 2.6)
    px = lerp(-200, 1010, arrive)
    stopped = t > 2.6
    hands = kid(c, 420, FEET, t, LUCY, face=1, mood="happy", s=0.9,
                pose="cheer" if stopped else "carry")
    beanie(c, 420, FEET, 0.9, "#FFE135")
    if not stopped:
        thermos(c, 420 + 56, FEET - 100, 0.6)
    plow(c, px, ROADY, t, moving=not stopped, mood="surprised" if stopped else "tired")
    c.restore()
    SNOW.draw(c, t + 9)
    bx, by = scr(420, FEET - 360, cx, cy, z)
    pop(c, MERRY, min(bx + 220, W - 300), by - 140, t, 2.8)
    overlay(c, t, CAP[4], cap_y=CAPY)


def a6(c, t):
    c.save()
    z = lerp(2.2, 2.35, ease(t / 4.5))
    px = 700
    cx, cy = px - 10, ROADY - 250
    camera(c, cx, cy, z)
    street(c, t)
    plow(c, px, ROADY, t, mood="tears" if t > 1.0 else "happy", moving=False, arm=1.0, glow=False)
    c.restore()
    SNOW.draw(c, t + 13)
    if t > 1.2:
        hearts_up(c, t - 1.2, y0=1250, n=9)
    tx, ty = scr(px - 70, ROADY - 240, cx, cy, z)
    label_at(c, t, LAB[5], 300, 360, tx - 40, ty - 70, t0=1.4)
    overlay(c, t, CAP[5], cap_y=CAPY)


def a7(c, t):
    c.save()
    z = lerp(1.1, 1.18, ease(t / 5.0))
    cx, cy = 560, 1080
    camera(c, cx, cy, z)
    street(c, t, BG_DAY)
    # Lucy waving from her window
    wx, wy, ww, wh = LWIN
    c.save()
    c.rectangle(wx, wy, ww, wh)
    c.clip()
    kid(c, wx + ww / 2, wy + wh + 175, t, LUCY_PJ, face=1, mood="laugh" if t > 2.2 else "happy",
        pose="cheer", s=0.75)
    c.restore()
    TR.frame(c, LWIN)
    px = lerp(-250, 900, ease(t / 2.0))
    plow(c, px, ROADY, t, mood="happy", moving=t < 2.0, heart_door=True, glow=False, beacon=False)
    c.restore()
    hx_, hy_ = scr(px + 40, ROADY - 380, cx, cy, z)
    pop(c, HONK, min(hx_ - 40, W - HONK.get_width() / 2 - 30), hy_ - 60, t, 2.1)
    dx, dy = scr(px - 98, ROADY - 150, cx, cy, z)
    label_at(c, t, LAB[6], 330, 1160, dx - 50, dy + 10, t0=2.6)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("ON CHRISTMAS EVE", WHT), ("HE PLOWED ALL NIGHT*", YEL)], size=78),
    caption_img([("WHILE EVERYONE WAS", WHT), ("HOME AND WARM*", YEL)], size=78),
    caption_img([("LUCY, 7, SAW HIM", WHT), ("FROM HER WINDOW*", YEL)]),
    caption_img([("SHE MADE HIM", WHT), ("COCOA AND COOKIES*", YEL)]),
    caption_img([("AND WAITED OUTSIDE", WHT), ("TO SAY THANK YOU*", YEL)], size=78),
    caption_img([("NOBODY HAD EVER", WHT), ("DONE THAT FOR HIM*", YEL)]),
    caption_img([("NOW HE HONKS TWICE", WHT), ("EVERY SNOW DAY*", YEL)], size=78),
]
LAB = [label_img("*mr. ray, snowplow driver*"), label_img("*alone all night*"), label_img("*lucy, 7*"),
       label_img("*her best cookies*"), None, label_img("*happy tears*"), label_img("*her drawing*")]

SCENES = [("a1", 4.5, a1), ("a2", 4.0, a2), ("a3", 4.5, a3), ("a4", 4.5, a4), ("a5", 4.5, a5),
          ("a6", 4.5, a6), ("a7", 5.0, a7)]

MUSIC = dict(bpm=76, dur=31.5,
             prog=[[57, 60, 64, 69], [53, 57, 60, 65], [48, 52, 55, 60], [55, 59, 62, 67]],
             mel=[76, 72, 74, 76, 77, 76, 74, 72, 72, 69, 72, 74, 76, 74, 72, 69,
                  67, 72, 76, 79, 77, 76, 74, 72, 74, 76, 79, 78, 79, 74, 72, 71])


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


BG = street_bg("night")
BG_DAY = street_bg("day")
ROOM = window_seat_bg()
KITCHEN = TR.kitchen_bg()
SNOW = SW.Snow(60, 6)
IDEA = bubble("I have an idea!")
MERRY = bubble("Thank you, Mr. Ray!", size=52)
HONK = text_surface("HONK! HONK!", 70, "#FFE135", stroke=9)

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
