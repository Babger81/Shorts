"""Story: they made pancakes for their tired mom.
Mom, a nurse, comes home from her night shift and falls asleep on the couch. Leo, 7, and Ivy, 5,
make a secret plan: with Dad's help at the stove they make pancakes, add a strawberry smile, a flower
and a handmade "best mom" card, then tiptoe in with the tray. Mom cries happy tears, and now every
Saturday is pancake day.
Usage: python3 pancakes-for-mom.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_pancakes")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "they-made-pancakes-for-their-tired-mom"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), adult(), hearts_up(), label_at(), scr(), text_surface()
SC = _load("scarf-for-the-mailman")  # room_bg()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, confetti = LS.kid, LS.adult, LS.hearts_up, LS.label_at, LS.scr, LS.confetti

CAPY = 1680
SEAT = 1300          # couch seat line
COUCH_X = 600
FLOOR = 1520         # feet line in the living room
COUNTER = 1360       # kitchen counter top
KFEET = 1600         # feet line in the kitchen

MOM = dict(skin="#F1C27D", hair="#4A2C1A", shirt="#2EC4B6", pants="#2EC4B6", style="bun")
DAD = dict(skin="#F1C27D", hair="#2B1B17", shirt="#F4A261", pants="#3D405B", moustache=True)
LEO = dict(skin="#F1C27D", hair="#4A2C1A", shirt="#4D96FF", stripe="#FFFFFF", pants="#3D405B",
           boy=True)
IVY = dict(skin="#F1C27D", hair="#4A2C1A", shirt="#FF6B8B", stripe="#FFFFFF", pants="#7B2CBF",
           bow="#FFE135")


# ------------------------------------------------------------------ backgrounds
def sunrise_window(c, wx, wy, ww, wh):
    g = cairo.LinearGradient(0, wy, 0, wy + wh)
    g.add_color_stop_rgba(0, *hx("#FFB7A0"))
    g.add_color_stop_rgba(0.6, *hx("#FFD6A0"))
    g.add_color_stop_rgba(1, *hx("#FFF1C9"))
    c.set_source(g)
    c.rectangle(wx + 9, wy + 9, ww - 18, wh - 18)
    c.fill()
    c.save()
    c.rectangle(wx + 9, wy + 9, ww - 18, wh - 18)
    c.clip()
    circ(c, wx + ww * 0.68, wy + wh * 0.72, 70, "#FFF6D8")
    for hx_, r in ((wx + 40, 90), (wx + 170, 120), (wx + 300, 80)):
        circ(c, hx_, wy + wh + 30, r, "#A7C98B")
    c.restore()
    src(c, "#FFFFFF")
    c.set_line_width(18)
    c.rectangle(wx, wy, ww, wh)
    c.stroke()
    c.set_line_width(10)
    c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh)
    c.move_to(wx, wy + wh / 2); c.line_to(wx + ww, wy + wh / 2)
    c.stroke()


def living_bg():
    s = SC.room_bg()
    c = cairo.Context(s)
    sunrise_window(c, 620, 420, 340, 400)
    # soft morning light
    rg = cairo.RadialGradient(790, 620, 50, 790, 620, 700)
    rg.add_color_stop_rgba(0, *hx("#FFE3B0", 0.35))
    rg.add_color_stop_rgba(1, *hx("#FFE3B0", 0))
    c.set_source(rg)
    c.paint()
    return s


def kitchen_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#DFF3E4")
    c.paint()
    # tiles
    src(c, "#FFFFFF")
    for y in range(COUNTER - 300, COUNTER, 60):
        for x in range(0, W, 60):
            rr(c, x + 3, y + 3, 54, 54, 6)
            c.fill()
    sunrise_window(c, 120, 560, 360, 380)
    # shelf with jars
    src(c, "#A0522D")
    rr(c, 600, 740, 380, 22, 8)
    c.fill()
    for i, (col, hgt) in enumerate((("#FFD166", 90), ("#EF476F", 70), ("#06D6A0", 100), ("#118AB2", 80))):
        x = 630 + i * 88
        src(c, col)
        rr(c, x, 740 - hgt, 60, hgt, 12)
        c.fill()
        src(c, "#FFFFFF", 0.5)
        rr(c, x + 10, 740 - hgt + 14, 14, hgt - 30, 7)
        c.fill()
    # hood over stove
    src(c, "#B8C0C8")
    c.move_to(700, 880); c.line_to(980, 880); c.line_to(1010, 1000); c.line_to(670, 1000)
    c.close_path(); c.fill()
    rr(c, 790, 500, 100, 390, 10)
    c.fill()
    # cabinets below counter
    src(c, "#7FB7BE")
    c.rectangle(0, COUNTER, W, H - COUNTER)
    c.fill()
    src(c, "#6AA3AA")
    c.set_line_width(6)
    for x in range(0, W, 270):
        rr(c, x + 20, COUNTER + 70, 230, 330, 14)
        c.stroke()
        circ(c, x + 215, COUNTER + 120, 10, "#F1FAEE")
    # stove front
    src(c, "#2B2D42")
    rr(c, 680, COUNTER + 60, 320, 300, 18)
    c.fill()
    src(c, "#4A4E69")
    rr(c, 710, COUNTER + 130, 260, 200, 14)
    c.fill()
    for i in range(4):
        circ(c, 720 + i * 80, COUNTER + 95, 12, "#ADB5BD")
    # counter top
    src(c, "#F1E3C8")
    rr(c, -20, COUNTER - 24, W + 40, 44, 12)
    c.fill()
    src(c, "#2B2D42")
    rr(c, 680, COUNTER - 30, 320, 14, 6)
    c.fill()
    # floor
    src(c, "#E9C46A")
    c.rectangle(0, KFEET - 40, W, H)
    c.fill()
    src(c, "#D4AE55")
    for y in range(KFEET - 40, H, 90):
        for x in range(((y // 90) % 2) * 90, W, 180):
            c.rectangle(x, y, 90, 90)
    c.fill()
    return s


def table_bg():
    """kitchen with the breakfast table in front"""
    s = kitchen_bg()
    c = cairo.Context(s)
    # sign on the wall
    src(c, "#FFFFFF")
    rr(c, 600, 380, 380, 180, 18)
    c.fill()
    src(c, "#E76F51")
    c.set_line_width(6)
    rr(c, 600, 380, 380, 180, 18)
    c.stroke()
    t1 = LS.text_surface("SATURDAY =", 44, "#3D405B", path=HAND)
    t2 = LS.text_surface("PANCAKE DAY", 50, "#E63946", path=HAND)
    c.set_source_surface(t1, 790 - t1.get_width() / 2, 400); c.paint()
    c.set_source_surface(t2, 790 - t2.get_width() / 2, 470); c.paint()
    return s


# ------------------------------------------------------------------ props
def couch_back(c):
    x = COUCH_X
    src(c, "#E07A5F")
    rr(c, x - 400, SEAT - 300, 800, 320, 60)
    c.fill()
    src(c, "#EB9A80")
    for dx in (-195, 195):
        rr(c, x + dx - 185, SEAT - 270, 370, 260, 46)
        c.fill()


def couch_front(c):
    x = COUCH_X
    src(c, "#D06A50")
    rr(c, x - 400, SEAT - 10, 800, 190, 40)
    c.fill()
    src(c, "#E58A6E")
    rr(c, x - 380, SEAT - 30, 760, 70, 30)
    c.fill()
    src(c, "#C25B42")
    for sd in (-1, 1):
        rr(c, x + sd * 400 - 60, SEAT - 170, 120, 330, 50)
        c.fill()
    src(c, "#7A4E33")
    for sd in (-1, 1):
        rr(c, x + sd * 340 - 16, SEAT + 170, 32, 50, 8)
        c.fill()


def mom_on_couch(c, t, mood="sleep", tilt=0.0, x=COUCH_X - 120, tears=False):
    """Mom sitting on the couch (legs hidden by the couch front)."""
    feet = SEAT + 170
    br = math.sin(t * 2.0) * 4 if mood == "sleep" else 0
    c.save()
    c.translate(x, SEAT - 160)
    c.rotate(tilt)
    c.translate(-x, -(SEAT - 160))
    hs = adult(c, x, feet + br, t, MOM, face=0, mood="happy" if mood == "sleep" else mood)
    hy = feet + br - 430
    # name badge on the scrubs
    src(c, "#FFFFFF")
    rr(c, x + 18, feet + br - 330, 34, 22, 4)
    c.fill()
    src(c, "#E63946")
    c.rectangle(x + 31, feet + br - 327, 8, 16)
    c.rectangle(x + 27, feet + br - 323, 16, 8)
    c.fill()
    if mood == "sleep":
        for sd in (-1, 1):
            circ(c, sd * 22 + x, hy + 12, 12, MOM["skin"])
        src(c, "#2B2D42")
        c.set_line_width(5)
        for sd in (-1, 1):
            c.arc(x + sd * 22, hy + 10, 9, 0.15 * math.pi, 0.85 * math.pi)
            c.stroke()
    if tears:
        for i, sd in enumerate((-1, 1)):
            k = (t * 0.9 + i * 0.5) % 1
            src(c, "#7CC4EE", 1 - k * 0.6)
            yy = hy + 26 + k * 50
            c.move_to(x + sd * 30, yy)
            c.curve_to(x + sd * 30 - 8, yy + 16, x + sd * 30 + 8, yy + 16, x + sd * 30, yy)
            c.fill()
    c.restore()
    return x, hy


def zzz(c, x, y, t):
    for i in range(3):
        k = (t * 0.5 + i / 3) % 1
        put(c, ZZ, x + k * 80 + i * 10, y - k * 160, 0.6 + 0.5 * k, min(1, 3 * (1 - k)))


def pancake(c, x, y, r=70, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(1, 0.32)
    circ(c, 0, 8, r, "#C98A3A")
    circ(c, 0, 0, r, "#E9B872")
    circ(c, -r * 0.2, -r * 0.15, r * 0.55, "#F2CC8F")
    c.restore()


def stack(c, x, y, n=4, r=90, smile=0.0, syrup=0.0, butter=True):
    """pancake stack on a plate; y = plate line"""
    c.save(); c.translate(x, y + 6); c.scale(1, 0.3)
    circ(c, 0, 0, r * 1.45, "#DEE2E6")
    circ(c, 0, -6, r * 1.3, "#FFFFFF")
    c.restore()
    for i in range(n - 1):
        pancake(c, x, y - 8 - i * 24, r)
    top = y - 8 - (n - 1) * 24
    c.save(); c.translate(x, top); c.scale(1, 0.5)
    circ(c, 0, 10, r, "#C98A3A")
    circ(c, 0, 0, r, "#E9B872")
    circ(c, -r * 0.2, -r * 0.15, r * 0.55, "#F2CC8F")
    c.restore()
    if syrup > 0:
        src(c, "#B5651D", 0.9)
        c.save(); c.translate(x, top - 2); c.scale(1, 0.5)
        c.arc(0, 0, r * 0.75 * syrup, 0, 2 * math.pi)
        c.restore()
        c.fill()
        for dx in (-50, 10, 55):
            if syrup > 0.5:
                rr(c, x + dx - 7, top + 4, 14, 30 * (syrup - 0.5) * 2, 7)
                c.fill()
    if butter and smile == 0:
        src(c, "#FFE8A3")
        rr(c, x - 18, top - 22, 36, 22, 5)
        c.fill()
    # strawberry smile (eyes + mouth appear one by one)
    pts = [(-30, -22), (30, -22), (-44, 6), (-22, 18), (0, 22), (22, 18), (44, 6)]
    k = int(smile * len(pts) + 0.001)
    f = r / 90
    for i in range(min(k, len(pts))):
        sx, sy = pts[i]
        strawberry(c, x + sx * f, top + sy * f - 4, 0.6 * f)


def strawberry(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    src(c, "#E63946")
    c.move_to(0, 22)
    c.curve_to(-26, 4, -20, -16, 0, -14)
    c.curve_to(20, -16, 26, 4, 0, 22)
    c.fill()
    src(c, "#2D6A4F")
    for a in (-0.6, 0, 0.6):
        c.save(); c.translate(0, -14); c.rotate(a)
        c.move_to(-5, 0); c.line_to(0, -14); c.line_to(5, 0); c.close_path(); c.fill()
        c.restore()
    for dx, dy in ((-7, -2), (7, -2), (0, 8)):
        circ(c, dx, dy, 2, "#FFE8A3")
    c.restore()


def flower_glass(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    src(c, "#2D6A4F")
    c.set_line_width(7)
    c.move_to(0, 0); c.curve_to(-6, -60, 8, -100, 0, -150)
    c.stroke()
    src(c, "#52B788")
    c.save(); c.translate(4, -80); c.rotate(0.6); c.scale(1, 0.45)
    c.arc(18, 0, 20, 0, 2 * math.pi); c.restore(); c.fill()
    for i in range(6):
        a = i * math.pi / 3
        circ(c, math.cos(a) * 22, -150 + math.sin(a) * 22, 17, "#FFD166")
    circ(c, 0, -150, 14, "#F4A261")
    src(c, "#BDE0FE", 0.75)
    rr(c, -30, -70, 60, 80, 12)
    c.fill()
    src(c, "#FFFFFF", 0.6)
    rr(c, -20, -60, 10, 54, 5)
    c.fill()
    c.restore()


def card(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    src(c, "#FFF4D6")
    rr(c, -110, -80, 220, 160, 12)
    c.fill()
    src(c, "#F4A261")
    c.set_line_width(5)
    rr(c, -110, -80, 220, 160, 12)
    c.stroke()
    c.set_source_surface(CARD_TXT, -CARD_TXT.get_width() / 2, -72)
    c.paint()
    heart(c, -40, 46, 30, "#E63946")
    heart(c, 10, 52, 22, "#FF6B8B")
    heart(c, 52, 44, 26, "#E63946")
    c.restore()


def tray(c, x, y, s=1.0, flip=False):
    """breakfast tray carried at (x, y) = handles line"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    src(c, "#A0522D")
    rr(c, -170, -14, 340, 28, 10)
    c.fill()
    d = -1 if flip else 1
    stack(c, -40 * d, -10, n=3, r=62, smile=1.0, syrup=1.0)
    flower_glass(c, 110 * d, -12, 0.55)
    c.restore()


def bowl(c, x, y, t, stir=True):
    src(c, "#FFFFFF")
    c.move_to(x - 90, y - 70)
    c.curve_to(x - 90, y + 10, x + 90, y + 10, x + 90, y - 70)
    c.close_path()
    c.fill()
    src(c, "#4D96FF")
    rr(c, x - 94, y - 78, 188, 16, 8)
    c.fill()
    c.save(); c.translate(x, y - 72); c.scale(1, 0.25)
    circ(c, 0, 0, 82, "#F6E2B3")
    c.restore()
    a = t * 9 if stir else 0
    wx_ = x + math.cos(a) * 30
    src(c, "#ADB5BD")
    c.set_line_width(6)
    c.move_to(wx_, y - 70)
    c.line_to(wx_ + 30, y - 190)
    c.stroke()
    return (wx_ + 26, y - 170)


def pan(c, x, y):
    src(c, "#2B2D42")
    c.save(); c.translate(x, y); c.scale(1, 0.3)
    circ(c, 0, 0, 100, "#2B2D42")
    circ(c, 0, -10, 86, "#4A4E69")
    c.restore()
    rr(c, x - 260, y - 12, 170, 24, 12)
    c.fill()


class Flour:
    def __init__(self, n, seed):
        r = random.Random(seed)
        self.p = [(r.uniform(-1, 1), r.uniform(0, 1), r.uniform(10, 26), r.uniform(0, 1)) for _ in range(n)]

    def draw(self, c, x, y, t, a=0.85):
        for dx, dy, sz, ph in self.p:
            k = (t * 0.6 + ph) % 1
            circ(c, x + dx * 110 * (0.4 + k), y - dy * 140 * k - 20, sz * (0.6 + k), "#FFFFFF", a * (1 - k))


def bubble(txt, size=56, col="#E63946", tail="left"):
    ts = LS.text_surface(txt, size, col, path=HAND)
    w, h = ts.get_width() + 60, ts.get_height() + 40
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h + 36)
    c = cairo.Context(s)
    src(c, "#FFFFFF")
    rr(c, 4, 4, w - 8, h - 8, 30)
    c.fill()
    tx = 50 if tail == "left" else w - 90
    c.move_to(tx, h - 10); c.line_to(tx - 16, h + 32); c.line_to(tx + 40, h - 10)
    c.close_path(); c.fill()
    src(c, "#2B2D42")
    c.set_line_width(5)
    rr(c, 4, 4, w - 8, h - 8, 30)
    c.stroke()
    c.set_source_surface(ts, 30, 20)
    c.paint()
    return s


# ------------------------------------------------------------------ scenes
def living(c, t):
    c.set_source_surface(LIVING, 0, 0)
    c.paint()


def b1(c, t):
    c.save()
    z = lerp(1.15, 1.3, ease(t / 4.5))
    cx, cy = 520, 1150
    camera(c, cx, cy, z)
    living(c, t)
    couch_back(c)
    mx, hy = mom_on_couch(c, t, "sleep", tilt=-0.12)
    couch_front(c)
    c.restore()
    zx, zy = scr(mx + 80, hy - 60, cx, cy, z)
    zzz(c, zx, zy, t)
    mx_s, my_s = scr(mx - 40, hy - 70, cx, cy, z)
    label_at(c, t, LAB[0], 270, 520, mx_s - 20, my_s - 10, t0=1.0)
    overlay(c, t, CAP[0], cap_y=CAPY)


def b2(c, t):
    c.save()
    z = lerp(1.08, 1.14, ease(t / 4.0))
    cx, cy = 600, 1150
    camera(c, cx, cy, z)
    living(c, t)
    couch_back(c)
    mx, hy = mom_on_couch(c, t, "sleep", tilt=-0.12)
    couch_front(c)
    kx = lerp(1250, 790, ease(t / 1.2))
    kid(c, kx, FLOOR + 40, t, LEO, walk=t < 1.2, face=-1, mood="open" if t > 1.4 else "happy", s=0.9)
    kid(c, kx + 160, FLOOR + 50, t, IVY, walk=t < 1.2, face=-1, mood="laugh" if t > 1.6 else "happy",
        s=0.8, ph0=1.0)
    c.restore()
    zx, zy = scr(mx + 80, hy - 60, cx, cy, z)
    zzz(c, zx, zy, t)
    lx, ly = scr(kx, FLOOR + 40 - 285 * 0.9, cx, cy, z)
    ix, iy = scr(kx + 160, FLOOR + 50 - 285 * 0.8, cx, cy, z)
    if t > 1.5:
        k = back_out((t - 1.5) / 0.4)
        put(c, PLAN, min(lx + 30, 775), ly - 330, k, min(1, (t - 1.5) / 0.15))
    label_at(c, t, LAB[1][0], lx - 250, ly + 120, lx - 70, ly + 30, t0=1.3)
    label_at(c, t, LAB[1][1], min(ix + 20, 960), iy - 170, ix + 5, iy - 75, t0=1.5)
    overlay(c, t, CAP[1], cap_y=CAPY)


def b3(c, t):
    c.save()
    z = lerp(1.12, 1.2, ease(t / 4.5))
    cx, cy = 560, 1250
    camera(c, cx, cy, z)
    c.set_source_surface(KITCHEN, 0, 0)
    c.paint()
    # dad at the stove, flipping a pancake
    ph = (t % 1.5) / 1.5
    lift = math.sin(min(1, ph * 3) * math.pi) * 24
    pan_y = COUNTER - 34 - lift
    hs = adult(c, 640, KFEET, t, DAD, face=1, mood="laugh")
    src(c, "#FFFFFF")
    rr(c, 590, KFEET - 345, 100, 180, 20)   # apron
    c.fill()
    pan(c, 950, pan_y)
    src(c, DAD["shirt"])
    c.set_line_width(24)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(640 + 52, KFEET - 330); c.line_to(950 - 240, pan_y)
    c.stroke()
    circ(c, 950 - 240, pan_y, 15, DAD["skin"])
    jump = math.sin(min(1.0, ph * 1.6) * math.pi) if ph < 0.625 else 0
    pancake(c, 950, pan_y - 14 - jump * 260, 62, rot=jump * math.pi * (ph / 0.625))
    # kids on a stool at the counter
    src(c, "#8D5B3A")
    rr(c, 100, KFEET - 100, 380, 40, 10)
    c.fill()
    src(c, "#6E4429")
    c.rectangle(130, KFEET - 60, 26, 70)
    c.rectangle(424, KFEET - 60, 26, 70)
    c.fill()
    w = bowl(c, 300, COUNTER - 22, t)
    kid(c, 180, KFEET - 100, t, LEO, pose="reach", face=1, mood="laugh", s=0.9)
    circ(c, w[0], w[1], 14, LEO["skin"])
    kid(c, 400, KFEET - 100, t, IVY, pose="cheer" if (t % 1.2) < 0.6 else "stand", face=-1,
        mood="laugh", s=0.8, ph0=0.5)
    FLOUR.draw(c, 300, COUNTER - 110, t)
    c.restore()
    fx, fy = scr(290, COUNTER - 200, cx, cy, z)
    label_at(c, t, LAB[2], 300, 620, fx, fy, t0=1.3)
    overlay(c, t, CAP[2], cap_y=CAPY)


def b4(c, t):
    c.save()
    z = lerp(1.62, 1.72, ease(t / 4.5))
    cx, cy = 480, COUNTER - 120
    camera(c, cx, cy, z)
    c.set_source_surface(KITCHEN, 0, 0)
    c.paint()
    kid(c, 220, KFEET - 100, t, IVY, pose="reach", face=1, mood="laugh", s=0.8)
    stack(c, 520, COUNTER - 10, n=4, r=80, smile=min(1, max(0, (t - 0.4) / 1.6)), syrup=min(1, t / 0.8))
    flower_glass(c, 700, COUNTER - 6, 0.8)
    if t > 1.6:
        ck = ease((t - 1.6) / 0.6)
        card(c, lerp(320, 380, ck), lerp(COUNTER + 40, COUNTER - 60, ck), 0.55, lerp(-0.3, -0.12, ck))
    c.restore()
    if t > 2.2:
        sx, sy = scr(380, COUNTER - 110, cx, cy, z)
        label_at(c, t, LAB[3], 260, 520, sx - 20, sy - 40, t0=2.2)
    overlay(c, t, CAP[3], cap_y=CAPY)


def b5(c, t):
    c.save()
    z = lerp(1.12, 1.2, ease(t / 4.5))
    cx, cy = 560, 1150
    camera(c, cx, cy, z)
    living(c, t)
    couch_back(c)
    wake = t > 2.6
    mx, hy = mom_on_couch(c, t, "open" if wake else "sleep", tilt=0.0 if wake else -0.12)
    couch_front(c)
    kx = lerp(1200, 760, ease(t / 2.4))
    tip = t < 2.4
    hs = kid(c, kx, FLOOR + 40, t, LEO, pose="carry", walk=tip, face=-1, mood="happy", s=0.9)
    tx = (hs[0][0] + hs[1][0]) / 2
    ty = (hs[0][1] + hs[1][1]) / 2
    tray(c, tx - 70, ty, 0.75, flip=True)
    for p in hs:
        circ(c, p[0], p[1], 13, LEO["skin"])
    kid(c, kx + 160, FLOOR + 50, t, IVY, pose="cheer" if wake else "stand", walk=tip, face=-1,
        mood="laugh" if wake else "happy", s=0.8, ph0=1.0)
    c.restore()
    if not wake:
        zx, zy = scr(mx + 80, hy - 60, cx, cy, z)
        zzz(c, zx, zy, t)
    else:
        k = back_out((t - 2.6) / 0.35)
        put(c, SURPRISE, 700, 620, k, min(1, (t - 2.6) / 0.12))
        confetti(c, t - 2.6, 5)
    overlay(c, t, CAP[4], cap_y=CAPY)


def b6(c, t):
    c.save()
    z = lerp(1.3, 1.4, ease(t / 4.5))
    cx, cy = 560, 1150
    camera(c, cx, cy, z)
    living(c, t)
    couch_back(c)
    mx, hy = mom_on_couch(c, t, "laugh", tears=True, x=COUCH_X - 60)
    couch_front(c)
    tray(c, COUCH_X - 60, SEAT + 30, 0.8)
    kid(c, 300, FLOOR + 40, t, LEO, pose="cheer", face=1, mood="laugh", s=0.9)
    kid(c, 860, FLOOR + 50, t, IVY, pose="jump", face=-1, mood="laugh", s=0.8)
    c.restore()
    hearts_up(c, t, 1350, 31, 10, 160, 920)
    tx, ty = scr(mx - 34, hy + 50, cx, cy, z)
    label_at(c, t, LAB[5], 280, 600, tx - 10, ty - 10, t0=1.2)
    overlay(c, t, CAP[5], cap_y=CAPY)


def b7(c, t):
    c.save()
    z = lerp(1.05, 1.12, ease(t / 5.0))
    cx, cy = 540, 1150
    camera(c, cx, cy, z)
    c.set_source_surface(TABLE, 0, 0)
    c.paint()
    tt = 1380
    bob = lambda ph: math.sin(t * 3 + ph) * 6
    adult(c, 210, tt + 220 + bob(0), t, MOM, face=1, mood="laugh")
    kid(c, 430, tt + 60 + bob(1), t, IVY, pose="cheer" if (t % 2) > 1 else "stand", face=1,
        mood="laugh", s=0.8)
    kid(c, 640, tt + 80 + bob(2), t, LEO, face=-1, mood="laugh", s=0.9)
    adult(c, 870, tt + 220 + bob(3), t, DAD, face=-1, mood="laugh")
    # table
    src(c, "#8D5B3A")
    rr(c, 40, tt, 1000, 50, 14)
    c.fill()
    src(c, "#E76F51")
    c.rectangle(40, tt + 40, 1000, 40)
    c.fill()
    src(c, "#FFFFFF", 0.6)
    for x in range(60, 1040, 60):
        c.rectangle(x, tt + 40, 24, 40)
    c.fill()
    src(c, "#6E4429")
    c.rectangle(90, tt + 80, 36, 300)
    c.rectangle(954, tt + 80, 36, 300)
    c.fill()
    for x, n in ((210, 3), (430, 2), (640, 2), (870, 3)):
        stack(c, x, tt + 6, n=n, r=58, smile=1.0 if x == 210 else 0.0, syrup=1.0)
    flower_glass(c, 535, tt + 8, 0.6)
    c.restore()
    if t > 1.0:
        hearts_up(c, t - 1.0, 1300, 8, 7, 180, 900)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("MOM WORKED ALL", WHT), ("NIGHT AT THE", WHT), ("HOSPITAL*", YEL)]),
    caption_img([("SO LEO AND IVY", WHT), ("MADE A SECRET PLAN*", YEL)], size=74),
    caption_img([("WITH DAD'S HELP, THEY", WHT), ("MADE PANCAKES*", YEL)], size=70),
    caption_img([("A STRAWBERRY SMILE", WHT), ("AND A HANDMADE", WHT), ("CARD*", YEL)], size=76),
    caption_img([("THEY TIPTOED IN", WHT), ("AND...*", YEL)]),
    caption_img([("MOM CRIED", WHT), ("HAPPY TEARS*", YEL)]),
    caption_img([("NOW EVERY", WHT), ("SATURDAY IS", WHT), ("PANCAKE DAY*", YEL)]),
]
LAB = [label_img("*mom, a nurse*"), (label_img("*leo, 7*"), label_img("*ivy, 5*")),
       label_img("*flour everywhere*"), label_img("*ivy's card*"), None, label_img("*happy tears*"), None]

SCENES = [("b1", 4.5, b1), ("b2", 4.0, b2), ("b3", 4.5, b3), ("b4", 4.5, b4), ("b5", 4.5, b5),
          ("b6", 4.5, b6), ("b7", 5.0, b7)]

MUSIC = dict(bpm=92, dur=31.5,
             prog=[[62, 66, 69, 74], [59, 62, 66, 71], [55, 59, 62, 67], [57, 61, 64, 69]],
             mel=[78, 81, 78, 76, 74, 76, 78, 74, 74, 78, 79, 78, 76, 74, 71, 74,
                  71, 74, 76, 79, 78, 76, 74, 71, 73, 76, 78, 76, 73, 71, 69, 73])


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


LIVING = living_bg()
KITCHEN = kitchen_bg()
TABLE = table_bg()
FLOUR = Flour(14, 3)
ZZ = LS.text_surface("z", 60, "#2B2D42", path=HAND)
PLAN = bubble("Shh! I have a plan!", tail="right")
SURPRISE = LS.text_surface("SURPRISE!", 110, "#FFE135", stroke=12)
CARD_TXT = LS.text_surface("BEST MOM", 40, "#E63946", path=HAND)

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
