"""Story: he made a thank-you card for the garbage truck driver.
Every Tuesday Ollie, 5, waits at the window for the garbage truck, and driver Mr. Gus always honks and
waves back. So Ollie draws him a thank-you card and, with Mom, tapes it to the bin. Mr. Gus finds it and
reads it again and again. Next Tuesday he brings Ollie a little toy truck with a bow, and now Ollie's
card rides in the window of the big truck every day.
Usage: python3 he-made-a-card-for-the-garbage-truck-driver.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_truck")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-made-a-card-for-the-garbage-truck-driver"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")          # kid(), adult(), hearts_up(), label_at(), scr(), text_surface(), confetti()
SL = _load("he-shared-his-sled")      # bubble(), pop(), desk(), bow()
SC = _load("scarf-for-the-mailman")   # room_bg()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, confetti, text_surface = (LS.kid, LS.adult, LS.hearts_up, LS.label_at,
                                                                LS.scr, LS.confetti, LS.text_surface)
bubble, pop = SL.bubble, SL.pop

CAPY = 1700
SW_Y = 1255        # sidewalk / curb feet line
ROAD = 1540        # truck wheel base line
WIN = (220, 620, 340, 320)   # house window x, y, w, h
OLLIE = dict(skin="#F6D3B3", hair="#E0A040", shirt="#4D96FF", stripe="#FFFFFF", pants="#3D405B", boy=True)
MOM = dict(skin="#F6D3B3", hair="#C8553D", shirt="#B388EB", pants="#3D405B", style="long")
GUS = dict(skin="#8D5524", hair="#1B1212", shirt="#F77F00", pants="#2F4858", moustache=True,
           shoes="#2B2D42")


def cap(lines, size=84):
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


# ------------------------------------------------------------------ background
def street_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, 700)
    for o, col in ((0, "#6EC6F0"), (1, "#D7F1FB")):
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    rg = cairo.RadialGradient(880, 200, 30, 880, 200, 330)
    rg.add_color_stop_rgba(0, *hx("#FFF4B0", 0.9))
    rg.add_color_stop_rgba(1, *hx("#FFF4B0", 0))
    c.set_source(rg)
    c.paint()
    circ(c, 880, 200, 70, "#FFF4B0")
    for cx, cy, sc in ((150, 180, 1.0), (520, 300, 0.75)):
        for dx, dy, r in ((0, 0, 50), (50, -20, 62), (105, 5, 46), (50, 22, 46)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.9)
    rnd = random.Random(7)
    R.tree(c, 1010, 1130, 420, ["#5DB443", "#6FBF4F", "#4E9F3D"], rnd)
    # house
    src(c, "#F4D6A0")
    c.rectangle(90, 470, 860, 660)
    c.fill()
    src(c, "#E9C285")
    c.set_line_width(4)
    for y in range(500, 1130, 50):
        c.move_to(90, y); c.line_to(950, y)
    c.stroke()
    src(c, "#C8553D")
    c.move_to(50, 480); c.line_to(520, 250); c.line_to(990, 480); c.close_path(); c.fill()
    src(c, "#A8432F")
    c.rectangle(50, 470, 940, 24)
    c.fill()
    # window
    wx, wy, ww, wh = WIN
    src(c, "#FFFFFF")
    rr(c, wx - 22, wy - 22, ww + 44, wh + 44, 14)
    c.fill()
    src(c, "#FBE7C6")
    c.rectangle(wx, wy, ww, wh)
    c.fill()
    # door
    src(c, "#FFFFFF")
    rr(c, 680, 780, 200, 350, 12)
    c.fill()
    src(c, "#2A9D8F")
    rr(c, 696, 796, 168, 334, 8)
    c.fill()
    circ(c, 838, 970, 10, "#FFD166")
    # bushes
    for bx in (120, 600, 920):
        for dx, r in ((-40, 44), (0, 56), (44, 44)):
            circ(c, bx + dx, 1120, r, "#4E9F3D")
    # lawn, sidewalk, curb, road
    src(c, "#7CCB5B")
    c.rectangle(0, 1120, W, 80)
    c.fill()
    src(c, "#E8E3D8")
    c.rectangle(0, 1190, W, 70)
    c.fill()
    src(c, "#CFC8BA")
    c.set_line_width(4)
    for x in range(60, W, 180):
        c.move_to(x, 1190); c.line_to(x - 20, 1260)
    c.stroke()
    src(c, "#B9B2A4")
    c.rectangle(0, 1258, W, 16)
    c.fill()
    src(c, "#5B6770")
    c.rectangle(0, 1274, W, 300)
    c.fill()
    src(c, "#FFD166")
    for x in range(-40, W, 200):
        rr(c, x, 1555, 110, 12, 6)
    c.fill()
    src(c, "#B9B2A4")
    c.rectangle(0, 1574, W, 16)
    c.fill()
    g = cairo.LinearGradient(0, 1590, 0, H)
    g.add_color_stop_rgba(0, *hx("#8BCF6A"))
    g.add_color_stop_rgba(1, *hx("#5DB443"))
    c.set_source(g)
    c.rectangle(0, 1590, W, H)
    c.fill()
    return s


def window_frame(c):
    wx, wy, ww, wh = WIN
    src(c, "#BDE7F7", 0.25)
    c.rectangle(wx, wy, ww, wh)
    c.fill()
    src(c, "#FFFFFF")
    c.rectangle(wx + ww / 2 - 7, wy, 14, wh)
    c.rectangle(wx, wy + wh * 0.42 - 7, ww, 14)
    c.fill()
    src(c, "#FFFFFF")
    rr(c, wx - 40, wy + wh, ww + 80, 30, 10)
    c.fill()


def ollie_window(c, t, mood="laugh", pose="cheer"):
    wx, wy, ww, wh = WIN
    c.save()
    c.rectangle(wx, wy, ww, wh)
    c.clip()
    kid(c, wx + ww * 0.62, wy + wh + 120, t, OLLIE, pose=pose, face=1, mood=mood, s=1.0)
    c.restore()
    window_frame(c)


# ------------------------------------------------------------------ props
def bin_(c, x, feet, s=1.0, card=0.0):
    c.save()
    c.translate(x, feet)
    c.scale(s, s)
    src(c, "#2B2D42")
    circ(c, -50, -18, 20, "#2B2D42")
    src(c, "#1D6F42")
    c.move_to(-80, -250); c.line_to(80, -250); c.line_to(66, -20); c.line_to(-66, -20); c.close_path(); c.fill()
    src(c, "#26874F")
    rr(c, -90, -275, 180, 32, 10)
    c.fill()
    src(c, "#1D6F42")
    rr(c, -30, -290, 60, 20, 8)
    c.fill()
    circ(c, -50, -18, 20, "#2B2D42")
    circ(c, -50, -18, 8, "#9AA5B1")
    if card > 0:
        c.save()
        c.translate(0, -150)
        c.scale(card, card)
        card_small(c)
        c.restore()
    c.restore()


def card_small(c, w=120, h=90):
    src(c, "#000000", 0.2)
    rr(c, -w / 2 + 4, -h / 2 + 4, w, h, 6); c.fill()
    src(c, "#FFFFFF")
    rr(c, -w / 2, -h / 2, w, h, 6); c.fill()
    heart(c, -w * 0.22, -h * 0.05, w * 0.3, "#E63946")
    mini_truck(c, w * 0.2, h * 0.3, 0.06)
    # tape strips
    src(c, "#FFF3B0", 0.9)
    for sd in (-1, 1):
        c.save()
        c.translate(sd * w * 0.45, -h * 0.5)
        c.rotate(sd * 0.6)
        c.rectangle(-16, -7, 32, 14)
        c.fill()
        c.restore()


def mini_truck(c, x, y, s):
    """simplified toy-ish truck, origin bottom-center"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    src(c, "#3FA34D")
    rr(c, -140, -420, 520, 360, 30); c.fill()
    src(c, "#F1FAEE")
    rr(c, -380, -340, 250, 280, 30); c.fill()
    src(c, "#9ED8F0")
    rr(c, -350, -310, 150, 110, 14); c.fill()
    for wx_ in (-260, 180, 300):
        circ(c, wx_, -50, 62, "#2B2D42")
        circ(c, wx_, -50, 26, "#C9CED6")
    c.restore()


def gus_cap(c, x, feet, s=1.0, face=-1):
    hy = feet - 430 * s
    src(c, "#3FA34D")
    c.arc(x, hy - 18 * s, 62 * s, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    rr(c, x + (face * 30 - 45) * s, hy - 26 * s, 90 * s, 18 * s, 9 * s)
    c.fill()


def vest(c, x, feet, s=1.0):
    src(c, "#FFF3B0")
    c.rectangle(x - 64 * s, feet - 290 * s, 128 * s, 16 * s)
    c.rectangle(x - 64 * s, feet - 240 * s, 128 * s, 16 * s)
    c.fill()


def gus(c, x, feet, t, mood="happy", face=-1, s=1.0, pose="stand", walk=False):
    hands = adult(c, x, feet, t, GUS, mood=mood, face=face, s=s, pose=pose, walk=walk)
    vest(c, x, feet, s)
    gus_cap(c, x, feet, s, face)
    return hands


def truck(c, x, base, t, s=1.0, wave=0.0, driver_mood="laugh", card=False, moving=False, driver=True):
    """garbage truck facing left, origin bottom-center"""
    c.save()
    c.translate(x, base + (math.sin(t * 30) * 1.5 if moving else 0))
    c.scale(s, s)
    # body / compactor box
    src(c, "#3FA34D")
    rr(c, -140, -420, 520, 360, 30)
    c.fill()
    src(c, "#2E8B3E")
    rr(c, 330, -440, 70, 390, 20)
    c.fill()
    src(c, "#FFFFFF")
    c.rectangle(-140, -230, 520, 26)
    c.fill()
    src(c, "#FFE135")
    for lx in (-110, 340):
        circ(c, lx, -395, 12, "#FFB703")
    # cab
    src(c, "#F1FAEE")
    rr(c, -380, -350, 250, 290, 30)
    c.fill()
    src(c, "#D8E2DC")
    c.rectangle(-380, -110, 250, 50)
    c.fill()
    # cab window with driver
    wx0, wy0, ww_, wh_ = -350, -320, 170, 130
    src(c, "#BDE7F7")
    rr(c, wx0, wy0, ww_, wh_, 16)
    c.fill()
    c.save()
    rr(c, wx0, wy0, ww_, wh_, 16)
    c.clip()
    if driver:
        gus(c, wx0 + 80, wy0 + 120 + 430 * 0.62 - 50, t, mood=driver_mood, face=-1, s=0.62)
    src(c, "#FFFFFF", 0.18)
    c.move_to(wx0 + 20, wy0); c.line_to(wx0 + 70, wy0); c.line_to(wx0 + 10, wy0 + wh_); c.line_to(wx0 - 40, wy0 + wh_)
    c.close_path(); c.fill()
    c.restore()
    src(c, "#2B2D42")
    c.set_line_width(6)
    rr(c, wx0, wy0, ww_, wh_, 16)
    c.stroke()
    if card:
        c.save()
        c.translate(wx0 + 140, wy0 + 92)
        c.scale(0.45, 0.45)
        card_small(c)
        c.restore()
    # waving arm out of the window
    if wave > 0:
        ang = -2.2 + math.sin(t * 9) * 0.35
        sx_, sy_ = wx0 + 20, wy0 + 100
        ex, ey = sx_ + math.cos(ang) * 120 * wave, sy_ + math.sin(ang) * 120 * wave
        src(c, GUS["shirt"])
        c.set_line_width(26)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(sx_, sy_); c.line_to(ex, ey); c.stroke()
        circ(c, ex, ey, 20, GUS["skin"])
    # headlight, bumper
    circ(c, -372, -140, 16, "#FFD166")
    src(c, "#9AA5B1")
    rr(c, -400, -80, 120, 30, 10)
    c.fill()
    # wheels
    for wx_ in (-260, 180, 300):
        circ(c, wx_, -50, 62, "#2B2D42")
        circ(c, wx_, -50, 28, "#C9CED6")
        if moving:
            src(c, "#2B2D42")
            c.set_line_width(6)
            a = -t * 8
            c.move_to(wx_ + math.cos(a) * 26, -50 + math.sin(a) * 26)
            c.line_to(wx_ - math.cos(a) * 26, -50 - math.sin(a) * 26)
            c.stroke()
    c.restore()
    # screen-space info: card position in world coords
    return (x + (wx0 + 140) * s, base + (wy0 + 92) * s)


def tear(c, x, y, s=1.0):
    src(c, "#7CC4EE")
    c.move_to(x, y)
    c.curve_to(x - 10 * s, y + 18 * s, x + 10 * s, y + 18 * s, x, y)
    c.fill()


def big_card(c, x, y, rot=0.0, s=1.0, t=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    w, h = 380, 280
    src(c, "#000000", 0.2)
    rr(c, -w / 2 + 8, -h / 2 + 8, w, h, 12); c.fill()
    src(c, "#FFFFFF")
    rr(c, -w / 2, -h / 2, w, h, 12); c.fill()
    src(c, "#FFD6E0")
    rr(c, -w / 2 + 12, -h / 2 + 12, w - 24, h - 24, 8); c.fill()
    c.set_source_surface(THANKS, -THANKS.get_width() / 2, -h / 2 + 20)
    c.paint()
    mini_truck(c, 40, 110, 0.32)
    heart(c, -120, 60, 70, "#E63946")
    # crayon sun
    circ(c, 140, -10, 22, "#FFB703")
    c.restore()


def crayon(c, x, y, col="#E63946", rot=0.5):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    src(c, col)
    rr(c, -8, -50, 16, 60, 4)
    c.fill()
    c.move_to(-8, 10); c.line_to(8, 10); c.line_to(0, 26); c.close_path(); c.fill()
    c.restore()


def sparkle_star(c, x, y, sz, a=1.0):
    src(c, "#FFE135", a)
    c.move_to(x, y - sz * 1.6); c.line_to(x + sz * 0.4, y - sz * 0.4); c.line_to(x + sz * 1.6, y)
    c.line_to(x + sz * 0.4, y + sz * 0.4); c.line_to(x, y + sz * 1.6); c.line_to(x - sz * 0.4, y + sz * 0.4)
    c.line_to(x - sz * 1.6, y); c.line_to(x - sz * 0.4, y - sz * 0.4); c.close_path(); c.fill()


# ------------------------------------------------------------------ scenes
def world(c, bg):
    c.set_source_surface(bg, 0, 0)
    c.paint()


def t1(c, t):
    z = lerp(1.0, 1.08, ease(t / 4.5))
    cx, cy = 540, 1000
    c.save()
    camera(c, cx, cy, z)
    world(c, BG)
    ollie_window(c, t, mood="laugh", pose="cheer")
    bin_(c, 940, SW_Y)
    tx = lerp(1500, 760, ease(min(1, t / 2.6)))
    truck(c, tx, ROAD, t, moving=t < 2.6, driver_mood="happy")
    c.restore()
    sx, sy = scr(WIN[0] + WIN[2] * 0.62, WIN[1] + WIN[3] + 120 - 350, cx, cy, z)
    label_at(c, t, LAB[0], 760, 420, sx + 40, sy + 10)
    overlay(c, t, CAP[0], cap_y=CAPY)


def t2(c, t):
    z = lerp(1.35, 1.45, ease(t / 4.5))
    cx, cy = 480, 1150
    c.save()
    camera(c, cx, cy, z)
    world(c, BG)
    ollie_window(c, t, mood="laugh", pose="cheer")
    bin_(c, 940, SW_Y)
    truck(c, 760, ROAD, t, wave=min(1, t / 0.5), driver_mood="laugh")
    c.restore()
    if int(t * 3) % 2 == 0 or t > 2.0:
        pop(c, HONK, 300, 960, t, 0.4)
    sx, sy = scr(760 - 350 + 95, ROAD - 320 + 20, cx, cy, z)
    label_at(c, t, LAB[1], 830, 820, sx + 30, sy - 10, t0=1.2)
    overlay(c, t, CAP[1], cap_y=CAPY)


def t3(c, t):
    z = lerp(1.2, 1.3, ease(t / 4.5))
    cx, cy = 560, 1100
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_ROOM)
    hands = kid(c, 380, 1400, t, OLLIE, pose="reach", face=1, mood="happy", s=1.05)
    SL.desk(c)
    big_card(c, 640, 1060, rot=-0.06 + math.sin(t * 1.5) * 0.01, s=0.85)
    hx_, hy_ = hands[0]
    crayon(c, 560 + math.sin(t * 10) * 20, 1120 + math.cos(t * 10) * 8, rot=0.6)
    for i, col in enumerate(("#4D96FF", "#FFB703", "#3FA34D")):
        crayon(c, 360 + i * 34, 1170, col=col, rot=1.57)
    c.restore()
    sx, sy = scr(640, 960, cx, cy, z)
    label_at(c, t, LAB[2], 820, 520, sx + 60, sy - 70, t0=1.0)
    overlay(c, t, CAP[2], cap_y=CAPY)


def t4(c, t):
    z = lerp(1.3, 1.4, ease(t / 4.0))
    cx, cy = 640, 1020
    c.save()
    camera(c, cx, cy, z)
    world(c, BG)
    window_frame(c)
    adult(c, 860, SW_Y + 10, t, MOM, face=-1, mood="laugh")
    k = min(1, max(0, (t - 1.0) / 0.4))
    bin_(c, 650, SW_Y, card=back_out(k) if k > 0 else 0)
    kid(c, 460, SW_Y + 10, t, OLLIE, pose="reach" if t < 1.6 else "cheer", face=1, mood="laugh")
    c.restore()
    sx, sy = scr(650, SW_Y - 150, cx, cy, z)
    if t > 1.6:
        label_at(c, t, LAB[3], 760, 640, sx + 20, sy - 50, t0=1.6)
    overlay(c, t, CAP[3], cap_y=CAPY)


def t5(c, t):
    z = lerp(1.35, 1.5, ease(t / 4.5))
    cx, cy = 600, 1000
    c.save()
    camera(c, cx, cy, z)
    world(c, BG)
    truck(c, 1120, ROAD, t, driver=False)
    bin_(c, 330, SW_Y)
    hands = gus(c, 580, SW_Y + 20, t, mood="laugh" if t > 1.4 else "happy", face=-1)
    big_card(c, 580, SW_Y + 20 - 230, rot=math.sin(t * 2) * 0.04, s=0.42)
    if t > 1.4:
        hy = SW_Y + 20 - 430
        for sd in (-1, 1):
            tear(c, 580 - 8 + sd * 22, hy + 24 + ((t * 40) % 30), 1.0)
        for k in range(4):
            a = t * 2 + k * math.pi / 2
            sparkle_star(c, 580 + math.cos(a) * 140, hy - 40 + math.sin(a) * 70, 12 + 4 * math.sin(t * 8 + k))
    c.restore()
    hearts_up(c, t, y0=1150, n=7, seed=6, x0=740, x1=990)
    overlay(c, t, CAP[4], cap_y=CAPY)


def t6(c, t):
    z = lerp(1.3, 1.4, ease(t / 4.5))
    cx, cy = 560, 1020
    c.save()
    camera(c, cx, cy, z)
    world(c, BG)
    window_frame(c)
    truck(c, 1250, ROAD, t, driver=False)
    gus(c, 700, SW_Y + 20, t, mood="laugh", face=-1, pose="stand")
    k = ease(min(1, max(0, (t - 0.6) / 1.2)))
    # toy truck travels from Gus' hands to Ollie's hands
    tx = lerp(700 - 66, 400, k)
    ty = lerp(SW_Y + 20 - 200, SW_Y + 10 - 150 - (abs(math.sin(t * 6)) * 30 if k >= 1 else 0), k)
    hands = kid(c, 400, SW_Y + 10, t, OLLIE, pose="jump" if k >= 1 else "carry", face=1,
                mood="laugh" if k >= 1 else "open")
    if k >= 1:
        ty = hands[0][1] - 10
        tx = (hands[0][0] + hands[1][0]) / 2
    mini_truck(c, tx + 15, ty + 20, 0.16)
    SL.bow(c, tx - 20, ty - 55, 0.55)
    c.restore()
    if k >= 1:
        confetti(c, t - 1.8, seed=5)
    overlay(c, t, CAP[5], cap_y=CAPY)


def t7(c, t):
    z = lerp(1.15, 1.0, ease(t / 5.0))
    cx, cy = 560, 1050
    c.save()
    camera(c, cx, cy, z)
    world(c, BG)
    window_frame(c)
    hands = kid(c, 170, SW_Y + 10, t, OLLIE, pose="cheer", face=1, mood="laugh")
    mini_truck(c, hands[0][0] - 10, hands[0][1] - 6, 0.12)
    tx = lerp(900, 720, ease(t / 5.0))
    cardpos = truck(c, tx, ROAD, t, wave=1.0, card=True, moving=True, driver_mood="laugh")
    c.restore()
    sx, sy = scr(cardpos[0], cardpos[1], cx, cy, z)
    label_at(c, t, LAB[4], 700, 880, sx + 10, sy - 40, t0=1.0)
    hearts_up(c, t, y0=1050, n=10, seed=11)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    cap([("EVERY TUESDAY OLLIE", WHT), ("WAITED FOR THE TRUCK*", YEL)], 80),
    cap([("AND MR. GUS ALWAYS", WHT), ("WAVED BACK*", YEL)]),
    cap([("SO OLLIE MADE HIM", WHT), ("A THANK-YOU CARD*", YEL)]),
    cap([("AND TAPED IT", WHT), ("TO THE BIN*", YEL)]),
    cap([("MR. GUS READ IT", WHT), ("AGAIN AND AGAIN*", YEL)]),
    cap([("NEXT TUESDAY HE HAD", WHT), ("A SURPRISE FOR OLLIE*", YEL)], 80),
    cap([("NOW OLLIE'S CARD RIDES", WHT), ("IN HIS TRUCK EVERY DAY*", YEL)], 80),
]
LAB = [label_img("*ollie, 5*"), label_img("*mr. gus*"), label_img("*thank you!*"), label_img("*his card*"),
       label_img("*ollie's card*")]

SCENES = [("t1", 4.5, t1), ("t2", 4.5, t2), ("t3", 4.5, t3), ("t4", 4.0, t4), ("t5", 4.5, t5),
          ("t6", 4.5, t6), ("t7", 5.0, t7)]

MUSIC = dict(bpm=92, dur=31.5,
             prog=[[55, 59, 62, 67], [52, 55, 59, 64], [48, 52, 55, 60], [50, 54, 57, 62]],
             mel=[79, 78, 76, 74, 76, 79, 81, 79, 76, 74, 71, 74, 76, 74, 72, 71,
                  72, 76, 79, 76, 74, 72, 71, 72, 74, 76, 78, 81, 79, 78, 76, 74])


def music():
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


THANKS = text_surface("THANK YOU MR. GUS!", 40, "#E63946", path=HAND)
HONK = bubble("HONK HONK!", size=60, col="#3FA34D", tail="right")
BG = street_bg()
BG_ROOM = SC.room_bg()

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
