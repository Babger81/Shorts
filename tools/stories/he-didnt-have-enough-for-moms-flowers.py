"""Story: he didn't have enough for mom's flowers.
It's Mom's birthday. Milo, 7, empties his piggy bank and walks to the flower shop, but he only has
3 coins and the bouquet costs $20. He turns to leave... then the florist, Mrs. Bell, smiles, wraps
the biggest bouquet in the shop and says "pay me with a hug!". He gives her the biggest hug, runs
home, and Mom cries happy tears. Now he helps Mrs. Bell water the flowers every Saturday.
Usage: python3 he-didnt-have-enough-for-moms-flowers.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_flowers")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-didnt-have-enough-for-moms-flowers"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


SL = _load("he-shared-his-sled")  # bubble(), pop(), coin(), piggy()
LS = SL.LS
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, confetti, text_surface = (LS.kid, LS.adult, LS.hearts_up, LS.label_at,
                                                                LS.scr, LS.confetti, LS.text_surface)
bubble, pop, coin, piggy = SL.bubble, SL.pop, SL.coin, SL.piggy

CAPY = 1700
YG = 1470          # street feet line
FEET = 1500        # shop floor feet line
CTOP = 1280        # counter top
MILO = dict(skin="#8D5524", hair="#1B1212", shirt="#FF8C42", stripe="#FFFFFF", pants="#3D405B", boy=True)
BELL = dict(skin="#F1C27D", hair="#D9D9D9", shirt="#2A9D8F", pants="#4A4E69", style="bun", glasses=True)
MOM = dict(skin="#8D5524", hair="#2B1B17", shirt="#B388EB", pants="#3D405B", style="long")
FLOWER_COLS = ["#FF6B8B", "#FFD166", "#E63946", "#B388EB", "#FF8C42", "#FFFFFF", "#FF9EBB"]


def cap(lines, size=84):
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


# ------------------------------------------------------------------ props
def flower(c, x, y, r, col, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    for k in range(5):
        a = k * 2 * math.pi / 5
        circ(c, math.cos(a) * r * 0.62, math.sin(a) * r * 0.62, r * 0.55, col)
    circ(c, 0, 0, r * 0.38, "#FFB703" if col != "#FFD166" else "#E76F51")
    c.restore()


def leaf(c, x, y, l, ang, col="#4E9F3D"):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    src(c, col)
    c.move_to(0, 0)
    c.curve_to(l * 0.3, -l * 0.25, l * 0.7, -l * 0.25, l, 0)
    c.curve_to(l * 0.7, l * 0.25, l * 0.3, l * 0.25, 0, 0)
    c.fill()
    c.restore()


def bouquet(c, x, y, s=1.0, t=0.0, big=True, rot=0.0):
    """(x, y) = where the hand holds it (bottom of the flowers)."""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    n = 9 if big else 5
    rnd = random.Random(3)
    for k in range(7):
        leaf(c, 0, -60, rnd.uniform(70, 110), -math.pi / 2 + (k - 3) * 0.45, "#5DB443" if k % 2 else "#4E9F3D")
    pts = [(0, -150), (-55, -125), (55, -125), (-90, -80), (90, -80), (-30, -85), (30, -85), (-60, -170),
           (60, -170)][:n]
    for i, (px, py) in enumerate(pts):
        sw = math.sin(t * 2.5 + i) * 3
        flower(c, px + sw, py, 36 if big else 30, FLOWER_COLS[i % len(FLOWER_COLS)], rot=i)
    # kraft paper cone
    src(c, "#E8C9A0")
    c.move_to(-110, -70); c.line_to(110, -70); c.line_to(14, 90); c.line_to(-14, 90); c.close_path(); c.fill()
    src(c, "#D4A373")
    c.move_to(-110, -70); c.line_to(-20, -70); c.line_to(0, 90); c.line_to(-14, 90); c.close_path(); c.fill()
    # ribbon
    src(c, "#E63946")
    rr(c, -34, 6, 68, 18, 8); c.fill()
    for sd in (-1, 1):
        c.move_to(0, 14); c.line_to(sd * 40, -8); c.line_to(sd * 40, 36); c.close_path(); c.fill()
    circ(c, 0, 14, 10, "#C1121F")
    c.restore()


def bucket(c, x, y, col, s=1.0, seed=1, t=0.0):
    rnd = random.Random(seed)
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    for k in range(5):
        leaf(c, 0, -80, rnd.uniform(50, 80), -math.pi / 2 + (k - 2) * 0.5)
    for k in range(5):
        fx = rnd.uniform(-60, 60)
        fy = rnd.uniform(-150, -100)
        flower(c, fx + math.sin(t * 2 + k + seed) * 2, fy, rnd.uniform(24, 32), rnd.choice([col, col, "#FFFFFF"]), k)
    src(c, "#7D8597")
    c.move_to(-70, -90); c.line_to(70, -90); c.line_to(55, 0); c.line_to(-55, 0); c.close_path(); c.fill()
    src(c, "#979DAC")
    rr(c, -76, -98, 152, 18, 8); c.fill()
    c.restore()


def price_tag(c, x, y, s=1.0):
    src(c, "#6E4429")
    c.set_line_width(6 * s)
    c.move_to(x, y); c.line_to(x, y - 150 * s); c.stroke()
    src(c, "#FFFFFF")
    rr(c, x - 70 * s, y - 250 * s, 140 * s, 100 * s, 14 * s); c.fill()
    src(c, "#2B2D42")
    c.set_line_width(4 * s)
    rr(c, x - 70 * s, y - 250 * s, 140 * s, 100 * s, 14 * s); c.stroke()
    put(c, PRICE, x, y - 200 * s, s)


def apron(c, x, feet, s=1.0):
    src(c, "#FFB4C2")
    rr(c, x - 46 * s, feet - 310 * s, 92 * s, 160 * s, 18 * s)
    c.fill()
    src(c, "#FF8FA3")
    rr(c, x - 26 * s, feet - 250 * s, 52 * s, 36 * s, 8 * s)
    c.fill()
    flower(c, x, feet - 280 * s, 12 * s, "#FFFFFF")


def tears(c, x, hy, t):
    for sd in (-1, 1):
        u = (t * 0.9 + (0.5 if sd > 0 else 0)) % 1.0
        src(c, "#5AB4E8", 1 - u * 0.7)
        yy = hy + 26 + u * 50
        xx = x + sd * 26
        c.move_to(xx, yy - 16)
        c.curve_to(xx - 15, yy + 12, xx + 15, yy + 12, xx, yy - 16)
        c.fill()


def watering_can(c, x, y, tilt=0.0, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    c.scale(s, s)
    src(c, "#4CC9F0")
    rr(c, -40, -40, 90, 80, 16); c.fill()
    c.set_line_width(14)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(40, 10); c.line_to(110, -40); c.stroke()
    circ(c, 112, -42, 14, "#3AA8D0")
    src(c, "#3AA8D0")
    c.set_line_width(10)
    c.arc(5, -40, 34, math.pi, 2 * math.pi); c.stroke()
    c.restore()


# ------------------------------------------------------------------ backgrounds
def shop_bg(kind="day"):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    sky = [(0, "#6CC3EE"), (1, "#D9F2FF")] if kind == "day" else [(0, "#F7B267"), (1, "#FCE1C2")]
    g = cairo.LinearGradient(0, 0, 0, 600)
    for o, col in sky:
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    for cx, cy in ((180, 170), (760, 260)):
        for dx, dy, r in ((0, 0, 46), (46, -18, 56), (96, 4, 42), (46, 20, 42)):
            circ(c, cx + dx, cy + dy, r, "#FFFFFF", 0.85)
    # facade
    src(c, "#FFF1D6")
    c.rectangle(0, 380, W, YG - 380)
    c.fill()
    src(c, "#F4DDB5")
    for y in range(420, YG, 70):
        c.rectangle(0, y, W, 4)
    c.fill()
    # sign board
    src(c, "#2A9D8F")
    rr(c, 170, 440, 740, 160, 30); c.fill()
    src(c, "#FFFFFF")
    c.set_line_width(8)
    rr(c, 186, 456, 708, 128, 24); c.stroke()
    put(c, SIGN, 540, 520)
    flower(c, 240, 520, 30, "#FF6B8B")
    flower(c, 840, 520, 30, "#FFD166")
    # awning
    for i in range(12):
        x0 = i * 90
        src(c, "#FF6B8B" if i % 2 == 0 else "#FFFFFF")
        c.move_to(x0, 650); c.line_to(x0 + 90, 650); c.line_to(x0 + 90, 760)
        c.arc(x0 + 45, 760, 45, 0, math.pi)
        c.close_path(); c.fill()
    src(c, "#E05275")
    c.rectangle(0, 640, W, 16); c.fill()
    # shop window
    src(c, "#7A4E33")
    rr(c, 50, 850, 560, 470, 16); c.fill()
    g = cairo.LinearGradient(0, 870, 0, 1300)
    g.add_color_stop_rgba(0, *hx("#CDEFFB"))
    g.add_color_stop_rgba(1, *hx("#9ED8EE"))
    c.set_source(g)
    c.rectangle(70, 870, 520, 430); c.fill()
    for i, col in enumerate(("#FF6B8B", "#FFD166", "#B388EB", "#E63946")):
        bucket(c, 140 + i * 125, 1290, col, 0.8, seed=i + 10)
    src(c, "#FFFFFF", 0.5)
    c.set_line_width(14)
    c.move_to(110, 1000); c.line_to(220, 900); c.stroke()
    c.move_to(150, 1040); c.line_to(250, 950); c.stroke()
    src(c, "#7A4E33")
    c.rectangle(40, 1310, 580, 30); c.fill()
    # door
    src(c, "#7A4E33")
    rr(c, 690, 880, 280, YG - 880 + 6, 18); c.fill()
    src(c, "#2A9D8F")
    rr(c, 710, 900, 240, YG - 900, 12); c.fill()
    src(c, "#CDEFFB")
    rr(c, 740, 930, 180, 220, 12); c.fill()
    circ(c, 920, 1220, 12, "#FFD166")
    put(c, OPEN, 830, 1040, 0.8)
    # sidewalk
    src(c, "#E7E1D6")
    c.rectangle(0, YG - 6, W, H)
    c.fill()
    src(c, "#CFC7B8")
    c.set_line_width(4)
    for x in range(60, W, 200):
        c.move_to(x, YG); c.line_to(x - 40, H)
    c.stroke()
    src(c, "#BDB6A8")
    c.rectangle(0, YG - 6, W, 12)
    c.fill()
    return s


def interior_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#FDE2E4")
    c.paint()
    rnd = random.Random(5)
    for y in range(60, 1350, 120):
        for x in range(60 + (y // 120 % 2) * 60, W, 120):
            circ(c, x, y, 8, "#FAD2D6")
    # shelves of potted flowers
    for sy, seed in ((620, 1), (930, 2)):
        src(c, "#A0693F")
        rr(c, 40, sy, 1000, 24, 8); c.fill()
        for i in range(6):
            px = 110 + i * 170
            col = FLOWER_COLS[(i + seed) % len(FLOWER_COLS)]
            for k in range(3):
                leaf(c, px, sy - 60, rnd.uniform(40, 60), -math.pi / 2 + (k - 1) * 0.7)
            flower(c, px, sy - 110, 30, col)
            flower(c, px - 34, sy - 80, 22, col)
            src(c, "#E07A5F")
            c.move_to(px - 50, sy - 70); c.line_to(px + 50, sy - 70); c.line_to(px + 38, sy); c.line_to(px - 38, sy)
            c.close_path(); c.fill()
            src(c, "#C8553D")
            rr(c, px - 56, sy - 78, 112, 18, 6); c.fill()
    # hanging string of flowers
    for i in range(10):
        flower(c, 50 + i * 110, 150 + math.sin(i * 0.8) * 25, 22, FLOWER_COLS[i % len(FLOWER_COLS)])
    # floor
    src(c, "#D8B48A")
    c.rectangle(0, 1320, W, H)
    c.fill()
    src(c, "#C9A176")
    for y in range(1380, H, 90):
        c.rectangle(0, y, W, 6)
    c.fill()
    return s


def counter_front(c):
    src(c, "#8B5A3C")
    rr(c, 520, CTOP - 10, 600, 30, 10); c.fill()
    src(c, "#A0693F")
    c.rectangle(540, CTOP + 20, 560, FEET + 10 - CTOP - 20)
    c.fill()
    src(c, "#8B5A3C")
    for x in range(580, W, 130):
        rr(c, x, CTOP + 60, 90, 150, 10)
    c.fill()


def porch_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#B5E2FA")
    c.paint()
    src(c, "#9CCBE6")
    for x in range(0, W, 80):
        c.rectangle(x, 0, 8, YG)
    c.fill()
    # door frame + open door
    src(c, "#FFFFFF")
    rr(c, 560, 780, 400, YG - 780, 14); c.fill()
    src(c, "#FFE8B8")
    c.rectangle(590, 810, 340, YG - 810); c.fill()
    rg = cairo.RadialGradient(760, 1100, 20, 760, 1100, 420)
    rg.add_color_stop_rgba(0, *hx("#FFF3C4", 0.9))
    rg.add_color_stop_rgba(1, *hx("#FFF3C4", 0))
    c.set_source(rg)
    c.paint()
    src(c, "#E63946")
    c.move_to(930, 810); c.line_to(1040, 760); c.line_to(1040, YG + 40); c.line_to(930, YG)
    c.close_path(); c.fill()
    # birthday banner inside
    for i in range(7):
        bx = 610 + i * 46
        src(c, FLOWER_COLS[i % 5])
        c.move_to(bx, 850); c.line_to(bx + 40, 850); c.line_to(bx + 20, 900); c.close_path(); c.fill()
    # window with plant
    src(c, "#FFFFFF")
    rr(c, 60, 840, 340, 320, 12); c.fill()
    src(c, "#DFF4FF")
    c.rectangle(80, 860, 300, 280); c.fill()
    src(c, "#FFFFFF")
    c.rectangle(222, 860, 16, 280); c.fill()
    # porch floor
    src(c, "#C9A176")
    c.rectangle(0, YG - 6, W, H)
    c.fill()
    src(c, "#B08A62")
    for y in range(YG + 60, H, 80):
        c.rectangle(0, y, W, 6)
    c.fill()
    return s


def world(c, bg):
    c.set_source_surface(bg, 0, 0)
    c.paint()


# ------------------------------------------------------------------ scenes
def f1(c, t):
    z = lerp(1.15, 1.25, ease(t / 4.5))
    x = lerp(120, 520, ease(t / 4.5))
    cx, cy = 560, 1180
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_SHOP)
    for i, col in enumerate(("#FF6B8B", "#FFD166")):
        bucket(c, 470 + i * 150, YG + 20, col, 0.9, seed=i + 3, t=t)
    kid(c, x, YG + 30, t, MILO, pose="carry", walk=True, face=1, mood="happy")
    piggy(c, x + 70, YG + 30 - 160, math.sin(t * 9) * 0.05, 0.55)
    c.restore()
    sx, sy = scr(x, YG + 30 - 360, cx, cy, z)
    label_at(c, t, LAB[0], 300, 600, sx, sy)
    overlay(c, t, CAP[0], cap_y=CAPY)


def shop_people(c, t, milo_x=420, milo_face=1, milo_mood="happy", milo_pose="reach", milo_walk=False,
                bell_mood="happy", bell_pose="stand", bell_x=800):
    adult(c, bell_x, FEET, t, BELL, face=-1, mood=bell_mood, pose=bell_pose)
    apron(c, bell_x, FEET)
    counter_front(c)


def coins_on_counter(c, n, t0, t):
    for k in range(n):
        tk = t0 + k * 0.35
        if t > tk:
            u = ease((t - tk) / 0.25)
            coin(c, 590 + k * 54, lerp(CTOP - 60, CTOP - 12, u), 1.0)


def f2(c, t):
    z = 1.2
    cx, cy = 600, 1150
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_IN)
    shop_people(c, t, bell_mood="happy")
    bouquet(c, 950, CTOP - 20, 0.9, t)
    price_tag(c, 925, CTOP - 120, 0.8)
    coins_on_counter(c, 3, 0.6, t)
    kid(c, 470, FEET, t, MILO, pose="reach", face=1, mood="happy" if t < 2.4 else "worried")
    c.restore()
    sx, sy = scr(644, CTOP - 20, cx, cy, z)
    label_at(c, t, LAB[1], 400, 560, sx, sy - 30, t0=1.3)
    overlay(c, t, CAP[1], cap_y=CAPY)


def f3(c, t):
    z = lerp(1.25, 1.35, ease(t / 4.0))
    cx, cy = 590, 1170
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_IN)
    shop_people(c, t, bell_mood="busy")
    bouquet(c, 950, CTOP - 20, 0.9, t)
    price_tag(c, 925, CTOP - 120, 0.8)
    for k in range(3):
        coin(c, 590 + k * 54, CTOP - 12)
    x = lerp(470, 330, ease((t - 0.8) / 2.5))
    kid(c, x, FEET, t, MILO, face=-1, walk=0.8 < t < 3.3, mood="sad")
    c.restore()
    overlay(c, t, CAP[2], cap_y=CAPY)


def f4(c, t):
    z = 1.2
    cx, cy = 600, 1150
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_IN)
    hands = adult(c, 800, FEET, t, BELL, face=-1, mood="laugh", pose="cup")
    apron(c, 800, FEET)
    counter_front(c)
    for k in range(3):
        coin(c, 590 + k * 54, CTOP - 12)
    hx_, hy_ = hands[1]
    u = back_out(t / 0.6)
    bouquet(c, hx_ - 60, hy_ + 40, 0.8 + 0.2 * u, t, rot=-0.75)
    kid(c, 330, FEET, t, MILO, face=1, mood="worried" if t < 1.2 else "open")
    c.restore()
    pop(c, SAY, 700, 520, t, 1.0)
    overlay(c, t, CAP[3], cap_y=CAPY)


def f5(c, t):
    z = lerp(1.35, 1.5, ease(t / 4.0))
    cx, cy = 540, 1180
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_IN)
    counter_front(c)
    bob = math.sin(t * 3) * 0.03
    c.save()
    c.translate(540, FEET)
    c.rotate(bob)
    c.translate(-540, -FEET)
    adult(c, 600, FEET, t, BELL, face=-1, mood="laugh")
    apron(c, 600, FEET)
    kid(c, 500, FEET, t, MILO, pose="reach", face=1, mood="laugh")
    # her arms wrapped around him
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, BELL["shirt"])
    c.set_line_width(24)
    for k, yy in enumerate((FEET - 230, FEET - 190)):
        c.move_to(600 + 50, FEET - 320 + k * 20)
        c.curve_to(560, yy - 40, 470, yy - 20, 450, yy)
        c.stroke()
        circ(c, 450, yy, 15, BELL["skin"])
    c.restore()
    bouquet(c, 760, CTOP - 20, 0.85, t, rot=-0.15)
    c.restore()
    hearts_up(c, t, y0=1150, n=10, seed=3, x0=260, x1=820)
    overlay(c, t, CAP[4], cap_y=CAPY)


def f6(c, t):
    z = lerp(1.2, 1.3, ease(t / 4.5))
    cx, cy = 560, 1170
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_PORCH)
    adult(c, 760, YG + 20, t, MOM, face=-1, mood="laugh" if t > 1.0 else "open")
    if t > 1.0:
        tears(c, 760 - 8, YG + 20 - 430, t)
    x = 420
    kid(c, x, YG + 40, t, MILO, pose="carry", face=1, mood="laugh", ph0=1)
    bouquet(c, x + 80, YG + 40 - 160, 0.95, t, rot=0.75 + math.sin(t * 4) * 0.04)
    c.restore()
    if t > 1.0:
        hearts_up(c, t - 1.0, y0=1100, n=9, seed=8, x0=300, x1=900)
    overlay(c, t, CAP[5], cap_y=CAPY)


class Drops:
    def draw(self, c, x, y, t):
        for k in range(8):
            u = (t * 1.6 + k / 8) % 1
            src(c, "#4CC9F0", 1 - u * 0.6)
            circ(c, x + math.sin(k * 2.3) * 16 + u * 20, y + u * 120, 6, "#4CC9F0", 1 - u * 0.6)


DROPS = Drops()


def f7(c, t):
    z = lerp(1.3, 1.15, ease(t / 5.5))
    cx, cy = 540, 1150
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_SHOP_E)
    adult(c, 880, YG + 10, t, BELL, face=-1, mood="laugh", pose="cup")
    apron(c, 880, YG + 10)
    for i, col in enumerate(("#FF6B8B", "#FFD166", "#B388EB")):
        bucket(c, 470 + i * 150, YG + 40, col, 0.9, seed=i + 3, t=t)
    hands = kid(c, 280, YG + 40, t, MILO, pose="reach", face=1, mood="laugh")
    hx_, hy_ = hands[0]
    watering_can(c, hx_ + 20, hy_ + 10, 0.35 + math.sin(t * 2) * 0.05, 1.1)
    DROPS.draw(c, hx_ + 150, hy_ - 10, t)
    c.restore()
    hearts_up(c, t, y0=1050, n=8, seed=12)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    cap([("IT WAS HIS MOM'S", WHT), ("BIRTHDAY*", YEL)]),
    cap([("BUT HE ONLY", WHT), ("HAD 3 COINS*", YEL)]),
    cap([("IT WASN'T", WHT), ("ENOUGH...*", YEL)]),
    cap([("THEN THE FLOWER LADY", WHT), ("SMILED*", YEL)], 80),
    cap([("SO HE GAVE HER", WHT), ("THE BIGGEST HUG*", YEL)]),
    cap([("MOM CRIED", WHT), ("HAPPY TEARS*", YEL)]),
    cap([("NOW HE HELPS HER", WHT), ("EVERY SATURDAY*", YEL)]),
]
LAB = [label_img("*milo, 7*"), label_img("*all his savings*"), None, None, None, None, None]

SCENES = [("f1", 4.5, f1), ("f2", 4.5, f2), ("f3", 4.0, f3), ("f4", 4.5, f4), ("f5", 4.0, f5),
          ("f6", 4.5, f6), ("f7", 5.5, f7)]

MUSIC = dict(bpm=80, dur=31.5,
             prog=[[55, 59, 62, 67], [52, 55, 59, 64], [48, 52, 55, 60], [50, 54, 57, 62]],
             mel=[79, 78, 76, 74, 76, 79, 81, 79, 76, 74, 71, 74, 76, 74, 71, 72,
                  72, 76, 79, 76, 74, 72, 74, 76, 74, 76, 78, 81, 79, 78, 79, 74])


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


SIGN = text_surface("FLOWERS", 96, "#FFFFFF", stroke=0)
OPEN = text_surface("OPEN", 50, "#E63946")
PRICE = text_surface("$20", 64, "#E63946")
SAY = bubble("Pay me with a hug!", size=56, tail="right")
BG_SHOP = shop_bg("day")
BG_SHOP_E = shop_bg("eve")
BG_IN = interior_bg()
BG_PORCH = porch_bg()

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
