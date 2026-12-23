"""Story: he held his umbrella over a tiny kitten.
On a pouring-rain day everyone hurries past a tiny soaked kitten by a lamp post. Owen, 8, stops,
holds his umbrella over her and gets soaked himself. He tucks her in his jacket and runs home,
asks Mom one big question - "can we keep her?" - and Mom says yes. Her name is Puddle, and now she
sleeps on his pillow every night.
Usage: python3 umbrella-kitten.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_kitten")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-held-his-umbrella-over-a-kitten"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), adult(), hearts_up(), label_at(), scr(), text_surface(), house()
SC = _load("scarf-for-the-mailman")  # room_bg()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, confetti = LS.kid, LS.adult, LS.hearts_up, LS.label_at, LS.scr, LS.confetti

CAPY = 1660
YG = 1300            # sidewalk top
FEET = 1400          # feet line on the sidewalk
LAMP_X = 820
KIT_X = 740          # kitten sits next to the lamp post

OWEN = dict(skin="#E0AC69", hair="#3B2416", shirt="#FFC93C", stripe="#FFE89A", pants="#3D5A80",
            boy=True)
MOM = dict(skin="#E0AC69", hair="#3B2416", shirt="#9B5DE5", pants="#3D405B", style="long")
WALK1 = dict(skin="#F1C27D", hair="#6B4226", shirt="#577590", pants="#2F3E46", tie="#F94144")
WALK2 = dict(skin="#8D5524", hair="#1B1212", shirt="#43AA8B", pants="#3D405B", style="bun")
CAT = ("#F4A261", "#D9773A", "#FFE8D1")       # orange tabby
CAT_WET = ("#D98B4E", "#B8622C", "#EBCDB2")


# ------------------------------------------------------------------ kitten
def kitten(c, x, y, t, s=1.0, mood="sad", wet=False, shiver=False, face=0):
    """Sitting kitten, front view, origin at the ground under it."""
    body, dark, belly = CAT_WET if wet else CAT
    jit = math.sin(t * 42) * 3 if shiver else 0
    c.save()
    c.translate(x + jit, y)
    c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    # tail
    wag = math.sin(t * (5 if mood != "sad" else 1.5)) * (0.25 if mood != "sad" else 0.05)
    c.save()
    c.translate(34, -16)
    c.rotate(wag)
    src(c, body)
    c.set_line_width(15)
    c.move_to(0, 0)
    c.curve_to(40, 0, 56, -30, 44, -62)
    c.stroke()
    c.restore()
    # body
    c.save(); c.translate(0, -46); c.scale(1, 1.12)
    circ(c, 0, 0, 42, body)
    c.restore()
    c.save(); c.translate(0, -36); c.scale(1, 1.25)
    circ(c, 0, 0, 23, belly)
    c.restore()
    for sd in (-1, 1):
        circ(c, sd * 17, -8, 12, belly)
    # head
    hy = -112
    for sd in (-1, 1):
        src(c, body)
        c.move_to(sd * 18, hy - 36); c.line_to(sd * 40, hy - 74); c.line_to(sd * 44, hy - 18)
        c.close_path(); c.fill()
        src(c, "#FFB3C1")
        c.move_to(sd * 24, hy - 36); c.line_to(sd * 38, hy - 62); c.line_to(sd * 40, hy - 30)
        c.close_path(); c.fill()
    circ(c, 0, hy, 46, body)
    src(c, dark)
    c.set_line_width(6)
    for dx in (-12, 0, 12):
        c.move_to(dx, hy - 44); c.line_to(dx, hy - 30)
    c.stroke()
    for sd in (-1, 1):
        c.move_to(sd * 46, hy - 2); c.line_to(sd * 34, hy + 2)
    c.stroke()
    if wet:  # spiky wet fur tufts
        src(c, body)
        for sd in (-1, 1):
            c.move_to(sd * 40, hy + 18); c.line_to(sd * 58, hy + 30); c.line_to(sd * 36, hy + 32)
            c.close_path(); c.fill()
        c.move_to(-10, hy - 44); c.line_to(0, hy - 62); c.line_to(10, hy - 44); c.close_path(); c.fill()
    ex = face * 6
    if mood == "sleep":
        src(c, "#2B2D42")
        c.set_line_width(4.5)
        for sd in (-1, 1):
            c.arc(ex + sd * 17, hy + 2, 8, 0.15 * math.pi, 0.85 * math.pi)
            c.stroke()
    else:
        big = 10 if mood == "sad" else 9
        for sd in (-1, 1):
            circ(c, ex + sd * 17, hy + 2, big, "#2B2D42")
            circ(c, ex + sd * 17 + 3, hy - 2, 3.4, "#FFFFFF")
            circ(c, ex + sd * 17 - 3, hy + 5, 1.6, "#FFFFFF")
        if mood == "sad":
            src(c, dark)
            c.set_line_width(4)
            for sd in (-1, 1):
                c.move_to(ex + sd * 8, hy - 14); c.line_to(ex + sd * 24, hy - 10)
            c.stroke()
    circ(c, ex - 28, hy + 16, 8, "#FF8FA3", 0.55)
    circ(c, ex + 28, hy + 16, 8, "#FF8FA3", 0.55)
    src(c, "#FF7A93")
    c.move_to(ex - 6, hy + 12); c.line_to(ex + 6, hy + 12); c.line_to(ex, hy + 19); c.close_path(); c.fill()
    src(c, "#7A3E2B")
    c.set_line_width(3)
    if mood in ("happy", "sleep"):
        for sd in (-1, 1):
            c.arc(ex + sd * 6, hy + 20, 6, 0.1 * math.pi, 0.9 * math.pi)
            c.stroke()
    else:
        c.arc(ex, hy + 30, 6, 1.2 * math.pi, 1.8 * math.pi)
        c.stroke()
    src(c, "#FFFFFF", 0.8)
    c.set_line_width(2.5)
    for sd in (-1, 1):
        for dy in (-4, 6):
            c.move_to(ex + sd * 24, hy + 14 + dy * 0.3); c.line_to(ex + sd * 58, hy + 10 + dy)
    c.stroke()
    if wet:  # drips
        for i, (dx, dy) in enumerate(((-30, -40), (36, -60), (-8, -150), (20, -20))):
            k = (t * 1.3 + i * 0.37) % 1
            src(c, "#7CC4EE", 1 - k)
            yy = hy - dy * -1 if False else dy + k * 40
            c.move_to(dx, yy)
            c.curve_to(dx - 6, yy + 12, dx + 6, yy + 12, dx, yy)
            c.fill()
    c.restore()


def kitten_curled(c, x, y, t, s=1.0):
    """Sleeping kitten curled in a ball (origin = ground)."""
    body, dark, belly = CAT
    br = 1 + math.sin(t * 2.2) * 0.03
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.save(); c.scale(1, 0.62 * br)
    circ(c, 0, -60, 70, body)
    c.restore()
    src(c, dark)
    c.set_line_width(6)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-30, -10, 10):
        c.move_to(dx, -78); c.line_to(dx + 6, -56)
    c.stroke()
    src(c, body)
    c.set_line_width(16)
    c.move_to(60, -30); c.curve_to(40, 8, -30, 8, -46, -12)
    c.stroke()
    hx_, hy_ = -46, -46
    for sd in (-1, 1):
        src(c, body)
        c.move_to(hx_ + sd * 14, hy_ - 26); c.line_to(hx_ + sd * 30, hy_ - 54); c.line_to(hx_ + sd * 34, hy_ - 12)
        c.close_path(); c.fill()
    circ(c, hx_, hy_, 34, body)
    src(c, "#2B2D42")
    c.set_line_width(4)
    for sd in (-1, 1):
        c.arc(hx_ + sd * 13, hy_ + 2, 6, 0.15 * math.pi, 0.85 * math.pi)
        c.stroke()
    circ(c, hx_, hy_ + 12, 4, "#FF7A93")
    circ(c, hx_ - 22, hy_ + 12, 6, "#FF8FA3", 0.55)
    circ(c, hx_ + 22, hy_ + 12, 6, "#FF8FA3", 0.55)
    c.restore()


# ------------------------------------------------------------------ props
def umbrella(c, hx_, hy_, ang, s=1.0, cols=("#E63946", "#FFFFFF"), length=300):
    """Umbrella held at hand (hx_, hy_); ang = tilt (0 = straight up). Returns canopy centre."""
    c.save()
    c.translate(hx_, hy_)
    c.rotate(ang)
    c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, "#3D2B1F")
    c.set_line_width(9)
    c.move_to(0, 0); c.line_to(0, -length)
    c.stroke()
    c.arc(-14, 0, 14, 0, math.pi)
    c.stroke()
    r = 190
    cy_ = -length
    n = 6
    for i in range(n):
        a0 = math.pi + i * math.pi / n
        a1 = a0 + math.pi / n
        src(c, cols[i % 2])
        c.move_to(0, cy_)
        c.arc(0, cy_, r, a0, a1)
        c.close_path()
        c.fill()
    # scalloped rim (cut-outs)
    for i in range(n):
        x0 = -r + (i + 0.5) * 2 * r / n
        src(c, cols[i % 2])
        c.save(); c.translate(x0, cy_); c.scale(1, 0.35)
        c.arc(0, 0, r / n, 0, math.pi)
        c.restore()
        c.fill()
    src(c, "#3D2B1F")
    c.move_to(0, cy_ - r); c.line_to(0, cy_ - r - 24)
    c.stroke()
    c.restore()
    ca, sa = math.cos(ang), math.sin(ang)
    return hx_ + length * s * sa, hy_ - length * s * ca


class Rain:
    def __init__(self, n, seed, speed=1500):
        r = random.Random(seed)
        self.p = [(r.uniform(-200, W + 200), r.uniform(0, H), r.uniform(0.8, 1.2) * speed, r.uniform(36, 70))
                  for _ in range(n)]

    def draw(self, c, t, a=0.55, x0=0, x1=W, y1=H):
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_width(4)
        src(c, "#DDEBFF", a)
        for x, y, v, ln in self.p:
            yy = (y + v * t) % (H + 100) - 50
            xx = x - (yy * 0.12)
            if x0 <= xx <= x1 and yy < y1:
                c.move_to(xx, yy)
                c.line_to(xx - ln * 0.12, yy + ln)
        c.stroke()


def splashes(c, t, y, seed=3, n=10, x0=0, x1=W):
    r = random.Random(seed)
    src(c, "#E8F1FF", 0.8)
    c.set_line_width(3)
    for i in range(n):
        ph = r.uniform(0, 1)
        xx = r.uniform(x0, x1)
        k = (t * 2.2 + ph) % 1
        c.save(); c.translate(xx, y + r.uniform(-10, 60)); c.scale(1, 0.35)
        c.arc(0, 0, 8 + k * 34, 0, 2 * math.pi)
        c.restore()
        src(c, "#E8F1FF", 0.8 * (1 - k))
        c.stroke()


def drops_on(c, x, y, t, n=5, spread=70):
    """water drops sliding off someone soaked"""
    for i in range(n):
        k = (t * 1.6 + i * 0.29) % 1
        dx = (i - n / 2) * spread / n * 2
        yy = y + k * 90
        src(c, "#7CC4EE", 1 - k)
        c.move_to(x + dx, yy)
        c.curve_to(x + dx - 7, yy + 14, x + dx + 7, yy + 14, x + dx, yy)
        c.fill()


def lamp_post(c, x, base):
    src(c, "#3D405B")
    rr(c, x - 12, base - 720, 24, 720, 8)
    c.fill()
    rr(c, x - 30, base - 30, 60, 30, 8)
    c.fill()
    c.set_line_width(14)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x, base - 716); c.curve_to(x, base - 790, x - 90, base - 790, x - 100, base - 740)
    c.stroke()
    src(c, "#2B2D42")
    c.move_to(x - 140, base - 720); c.line_to(x - 60, base - 720); c.line_to(x - 80, base - 750)
    c.line_to(x - 120, base - 750); c.close_path(); c.fill()
    rg = cairo.RadialGradient(x - 100, base - 700, 10, x - 100, base - 700, 160)
    rg.add_color_stop_rgba(0, *hx("#FFE9A8", 0.75))
    rg.add_color_stop_rgba(1, *hx("#FFE9A8", 0))
    c.set_source(rg)
    c.arc(x - 100, base - 700, 160, 0, 2 * math.pi)
    c.fill()
    circ(c, x - 100, base - 716, 20, "#FFF3C4")


def puddle(c, x, y, w):
    c.save(); c.translate(x, y); c.scale(1, 0.2)
    circ(c, 0, 0, w, "#9DB4CF")
    circ(c, -w * 0.15, -w * 0.1, w * 0.6, "#B9CCE2")
    c.restore()


def street_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, YG)
    g.add_color_stop_rgba(0, *hx("#5F6F8C"))
    g.add_color_stop_rgba(0.6, *hx("#8E9BB4"))
    g.add_color_stop_rgba(1, *hx("#B9C3D3"))
    c.set_source(g)
    c.paint()
    for cx, cy, sc in ((180, 260, 1.4), (700, 380, 1.2), (980, 200, 1.0), (420, 520, 0.9)):
        for dx, dy, r in ((0, 0, 60), (60, -26, 74), (125, 6, 56), (60, 26, 56)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#76839C", 0.9)
    lawn = YG - 120
    LS.house(c, 40, 460, 420, "#9FB8CC", "#4E6378", lawn)
    LS.house(c, 640, 400, 370, "#D7B6BE", "#8E4C47", lawn)
    # soft wet tint over houses
    src(c, "#5F6F8C", 0.22)
    c.rectangle(0, 0, W, lawn)
    c.fill()
    src(c, "#6FA05A")
    c.rectangle(0, lawn, W, 120)
    c.fill()
    src(c, "#E5E5E5")
    c.rectangle(0, lawn + 40, W, 12)
    c.rectangle(0, lawn + 80, W, 12)
    c.fill()
    for x in range(0, W, 56):
        c.move_to(x, lawn + 116); c.line_to(x, lawn + 10); c.line_to(x + 16, lawn - 8)
        c.line_to(x + 32, lawn + 10); c.line_to(x + 32, lawn + 116); c.close_path()
        c.fill()
    # wet sidewalk
    src(c, "#B7B3AC")
    c.rectangle(0, YG - 4, W, 170)
    c.fill()
    src(c, "#A19C94")
    c.set_line_width(4)
    for x in range(80, W, 170):
        c.move_to(x, YG - 4); c.line_to(x - 24, YG + 166)
    c.stroke()
    puddle(c, 260, YG + 120, 120)
    puddle(c, 600, YG + 60, 70)
    src(c, "#8F8A82")
    c.rectangle(0, YG + 166, W, 18)
    c.fill()
    # street
    src(c, "#4A4E5A")
    c.rectangle(0, YG + 184, W, H)
    c.fill()
    src(c, "#E9C46A", 0.8)
    for x in range(-40, W, 220):
        rr(c, x, YG + 330, 120, 16, 8)
        c.fill()
    return s


def home_bg():
    """Mom's living room, rainy window."""
    s = SC.room_bg()
    c = cairo.Context(s)
    wx, wy, ww, wh = 620, 420, 340, 400
    g = cairo.LinearGradient(0, wy, 0, wy + wh)
    g.add_color_stop_rgba(0, *hx("#6E7F9C"))
    g.add_color_stop_rgba(1, *hx("#A9B6CA"))
    c.set_source(g)
    c.rectangle(wx + 9, wy + 9, ww - 18, wh - 18)
    c.fill()
    rnd = random.Random(8)
    src(c, "#DDEBFF", 0.7)
    for i in range(26):
        x, y = wx + rnd.uniform(20, ww - 20), wy + rnd.uniform(20, wh - 40)
        c.arc(x, y, rnd.uniform(3, 6), 0, 2 * math.pi)
        c.fill()
    src(c, "#FFFFFF")
    c.set_line_width(18)
    c.rectangle(wx, wy, ww, wh)
    c.stroke()
    c.set_line_width(10)
    c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh)
    c.move_to(wx, wy + wh / 2); c.line_to(wx + ww, wy + wh / 2)
    c.stroke()
    # door mat
    src(c, "#6A994E")
    rr(c, 160, 1450, 300, 40, 14)
    c.fill()
    return s


BED_TOP = 1240


def bedroom_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#3E4A7A")
    c.paint()
    src(c, "#46538A")
    for x in range(0, W, 90):
        c.rectangle(x, 0, 36, 1420)
    c.fill()
    # window with moon
    wx, wy, ww, wh = 560, 330, 380, 420
    src(c, "#1C2550")
    c.rectangle(wx, wy, ww, wh)
    c.fill()
    circ(c, wx + 270, wy + 110, 52, "#FFF3C4")
    circ(c, wx + 292, wy + 96, 46, "#1C2550")
    rnd = random.Random(5)
    for i in range(16):
        circ(c, wx + rnd.uniform(20, ww - 20), wy + rnd.uniform(20, wh - 20), rnd.uniform(2, 4.5), "#FFFFFF", 0.85)
    src(c, "#F1E3C8")
    c.set_line_width(18)
    c.rectangle(wx, wy, ww, wh)
    c.stroke()
    c.set_line_width(10)
    c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh)
    c.move_to(wx, wy + wh / 2); c.line_to(wx + ww, wy + wh / 2)
    c.stroke()
    # moonlight
    rg = cairo.RadialGradient(wx + ww / 2, wy + wh / 2, 50, wx + ww / 2, wy + wh / 2, 600)
    rg.add_color_stop_rgba(0, *hx("#C9D6FF", 0.25))
    rg.add_color_stop_rgba(1, *hx("#C9D6FF", 0))
    c.set_source(rg)
    c.paint()
    # star poster
    src(c, "#F4A261")
    rr(c, 120, 420, 220, 280, 12)
    c.fill()
    src(c, "#FFE8D1")
    rr(c, 136, 436, 188, 248, 8)
    c.fill()
    heart(c, 230, 560, 60, "#E63946")
    # floor
    src(c, "#8C5E3C")
    c.rectangle(0, 1420, W, H - 1420)
    c.fill()
    src(c, "#7A5034")
    c.set_line_width(4)
    for y in range(1460, H, 70):
        c.move_to(0, y); c.line_to(W, y)
    c.stroke()
    src(c, "#5E3F2A")
    c.rectangle(0, 1405, W, 20)
    c.fill()
    # bed: headboard + mattress
    src(c, "#C08552")
    rr(c, 80, BED_TOP - 260, 70, 470, 24)
    rr(c, 80, BED_TOP - 230, 220, 60, 24)
    c.fill()
    src(c, "#A86F42")
    rr(c, 80, BED_TOP + 120, 920, 70, 16)
    c.fill()
    rr(c, 940, BED_TOP - 60, 60, 260, 20)
    c.fill()
    rr(c, 100, BED_TOP + 180, 40, 90, 8)
    rr(c, 940, BED_TOP + 180, 40, 90, 8)
    c.fill()
    src(c, "#FFFFFF")
    rr(c, 130, BED_TOP + 20, 830, 110, 30)
    c.fill()
    # pillow
    src(c, "#E8F0FF")
    rr(c, 150, BED_TOP - 70, 300, 120, 50)
    c.fill()
    return s


def sleeping_head(c, x, y, L, t, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(-0.25)
    circ(c, -57, 10, 13, L["skin"])
    circ(c, 57, 10, 13, L["skin"])
    circ(c, 0, 0, 58, L["skin"])
    src(c, L["hair"])
    c.arc(0, -6, 60, math.pi, 2 * math.pi)
    c.close_path(); c.fill()
    for bx in (-36, -12, 12, 36):
        circ(c, bx, -14, 16, L["hair"])
    circ(c, 10, -62, 16, L["hair"])
    src(c, "#2B2D42")
    c.set_line_width(5)
    for sd in (-1, 1):
        c.arc(sd * 22, 14, 9, 0.15 * math.pi, 0.85 * math.pi)
        c.stroke()
    circ(c, -36, 34, 11, "#F28482", 0.65)
    circ(c, 36, 34, 11, "#F28482", 0.65)
    src(c, "#7A3E2B")
    c.arc(0, 28, 11, 0.15 * math.pi, 0.85 * math.pi)
    c.stroke()
    c.restore()


def blanket(c, t):
    br = math.sin(t * 2.2) * 4
    src(c, "#4D96FF")
    c.move_to(330, BED_TOP + 130)
    c.line_to(330, BED_TOP - 10 - br)
    c.curve_to(520, BED_TOP - 60 - br, 760, BED_TOP - 40, 960, BED_TOP + 10)
    c.line_to(970, BED_TOP + 200)
    c.line_to(330, BED_TOP + 200)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF", 0.35)
    for x in range(400, 960, 110):
        for y in (BED_TOP + 40, BED_TOP + 130):
            heart(c, x, y, 26, "#FFFFFF", 0.35)
    src(c, "#7DB3FF")
    c.set_line_width(26)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(340, BED_TOP + 4 - br)
    c.curve_to(520, BED_TOP - 46 - br, 760, BED_TOP - 26, 950, BED_TOP + 20)
    c.stroke()


def bubble(txt, size=58, col="#E63946", tail="left"):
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


def zzz(c, x, y, t):
    for i in range(3):
        k = (t * 0.5 + i / 3) % 1
        put(c, ZZ, x + k * 80 + i * 10, y - k * 160, 0.6 + 0.5 * k, min(1, 3 * (1 - k)))


# ------------------------------------------------------------------ scenes
def street(c, t):
    c.set_source_surface(BG, 0, 0)
    c.paint()
    lamp_post(c, LAMP_X, FEET - 40)


def k1(c, t):
    c.save()
    z = lerp(1.05, 1.22, ease(t / 4.5))
    cx, cy = 640, 1150
    camera(c, cx, cy, z)
    street(c, t)
    RAIN.draw(c, t, 0.45)
    kitten(c, KIT_X, FEET - 30, t, s=0.85, mood="sad", wet=True, shiver=True)
    # people hurry past without looking
    for x0, x1, L, col, ph in ((1250, -250, WALK1, ("#3D405B", "#577590"), 0.0),
                               (-300, 1300, WALK2, ("#F4A261", "#FFFFFF"), 1.3)):
        px = lerp(x0, x1, t / 4.5)
        fc = -1 if x1 < x0 else 1
        hs = adult(c, px, FEET + 60, t, L, walk=True, face=fc, mood="busy", s=0.95, ph0=ph)
        umbrella(c, hs[1][0], hs[1][1], 0.05 * fc, s=0.85, cols=col, length=330)
    c.restore()
    splashes(c, t, 1500, 3, 12)
    kx, ky = scr(KIT_X, FEET - 150, cx, cy, z)
    label_at(c, t, LAB[0], 330, 640, kx - 30, ky - 40, t0=0.9)
    overlay(c, t, CAP[0], cap_y=CAPY)


def k2(c, t):
    c.save()
    z = lerp(1.25, 1.32, ease(t / 4.0))
    cx, cy = 560, 1080
    camera(c, cx, cy, z)
    street(c, t)
    RAIN.draw(c, t + 3, 0.45)
    kitten(c, KIT_X, FEET - 30, t, s=0.75, mood="sad", wet=True, shiver=True)
    stop = ease(t / 1.6)
    ox = lerp(80, 480, stop)
    walking = t < 1.6
    hs = kid(c, ox, FEET + 40, t, OWEN, walk=walking, face=1,
             mood="happy" if t < 1.7 else "worried", s=0.95)
    umbrella(c, hs[1][0], hs[1][1], 0.0, s=0.8, length=300)
    c.restore()
    if t > 1.8:
        k = back_out((t - 1.8) / 0.35)
        ex, ey = scr(ox + 10, FEET + 40 - 420, cx, cy, z)
        put(c, EXCL, ex + 160, ey + 80, k, min(1, (t - 1.8) / 0.15))
    ox_s, oy_s = scr(ox - 50, FEET + 40 - 280, cx, cy, z)
    label_at(c, t, LAB[1], max(170, ox_s - 230), oy_s + 230, ox_s - 10, oy_s + 20, t0=1.7)
    overlay(c, t, CAP[1], cap_y=CAPY)


def k3(c, t):
    c.save()
    z = lerp(1.45, 1.55, ease(t / 4.5))
    cx, cy = 640, 1130
    camera(c, cx, cy, z)
    street(c, t)
    RAIN.draw(c, t + 6, 0.5)
    tilt = ease((t - 0.3) / 1.0)
    ox = 520
    hs = kid(c, ox, FEET + 40, t, OWEN, pose="reach", face=1, mood="laugh" if t > 2.2 else "happy",
             s=0.95)
    kitten(c, KIT_X, FEET - 30, t, s=0.75, mood="sad" if t < 1.6 else "happy", wet=True,
           shiver=t < 1.6)
    hand = hs[0]
    umbrella(c, hand[0], hand[1], lerp(0.1, 0.42, tilt), s=0.8, length=270)
    circ(c, hand[0], hand[1], 14 * 0.95, OWEN["skin"])
    # Owen getting soaked
    if t > 0.8:
        drops_on(c, ox, FEET + 40 - 340, t, n=6, spread=70)
    c.restore()
    ox_s, oy_s = scr(ox - 40, FEET + 40 - 330, cx, cy, z)
    label_at(c, t, LAB[2], 250, 560, ox_s - 10, oy_s - 60, t0=1.4)
    overlay(c, t, CAP[2], cap_y=CAPY)


def k4(c, t):
    c.save()
    z = 1.3
    ox = lerp(200, 900, t / 4.5)
    cx, cy = ox, 1100
    camera(c, cx, cy, z)
    street(c, t)
    RAIN.draw(c, t + 9, 0.45)
    # umbrella over his shoulder (behind him)
    umbrella(c, ox - 30, FEET + 40 - 200, -0.3, s=0.8, length=300)
    hs = kid(c, ox, FEET + 40, t, OWEN, pose="carry", walk=True, face=1, mood="laugh", s=0.95)
    mx = (hs[0][0] + hs[1][0]) / 2
    my = (hs[0][1] + hs[1][1]) / 2
    # kitten peeking out of his jacket
    kitten(c, mx, my + 24, t, s=0.5, mood="happy", wet=False)
    src(c, OWEN["shirt"])
    rr(c, mx - 50, my - 8, 100, 64, 26)
    c.fill()
    src(c, "#E9B020")
    c.set_line_width(5)
    c.move_to(mx, my - 4); c.line_to(mx, my + 50)
    c.stroke()
    for p in hs:
        circ(c, p[0], p[1], 13, OWEN["skin"])
    c.restore()
    splashes(c, t, 1500, 9, 10)
    kx, ky = scr(mx, my - 40, cx, cy, z)
    label_at(c, t, LAB[3], 800, 600, kx + 10, ky - 40, t0=1.2)
    overlay(c, t, CAP[3], cap_y=CAPY)


def home(c, t, mom_mood, owen_pose, kit_mood, cx, cy, z, omood="happy"):
    camera(c, cx, cy, z)
    c.set_source_surface(HOME, 0, 0)
    c.paint()
    adult(c, 760, 1480, t, MOM, face=-1, mood=mom_mood)
    hs = kid(c, 330, 1480, t, OWEN, pose=owen_pose, face=1,
             mood=omood)
    return hs


def k5(c, t):
    c.save()
    z = lerp(1.3, 1.38, ease(t / 4.5))
    cx, cy = 540, 1200
    hs = home(c, t, "open" if t > 1.6 else "happy", "carry", "happy", cx, cy, z)
    mx = (hs[0][0] + hs[1][0]) / 2
    my = (hs[0][1] + hs[1][1]) / 2
    kitten(c, mx, my + 40, t, s=0.55, mood="happy", wet=True)
    for p in hs:
        circ(c, p[0], p[1], 14, OWEN["skin"])
    drops_on(c, 330, 1480 - 340, t, n=5, spread=60)
    c.restore()
    if t > 1.0:
        k = back_out((t - 1.0) / 0.4)
        put(c, KEEP, 400, 760, k, min(1, (t - 1.0) / 0.15))
    overlay(c, t, CAP[4], cap_y=CAPY)


def k6(c, t):
    c.save()
    z = lerp(1.3, 1.4, ease(t / 4.0))
    cx, cy = 540, 1200
    hs = home(c, t, "laugh", "carry", "happy", cx, cy, z, omood="laugh" if t > 0.9 else "happy")
    mx = (hs[0][0] + hs[1][0]) / 2
    my = (hs[0][1] + hs[1][1]) / 2
    kitten(c, mx, my + 40, t, s=0.55, mood="happy", wet=False)
    for p in hs:
        circ(c, p[0], p[1], 14, OWEN["skin"])
    c.restore()
    if t > 0.5:
        k = back_out((t - 0.5) / 0.4)
        put(c, YES, 820, 560, k, min(1, (t - 0.5) / 0.15))
    if t > 0.9:
        confetti(c, t - 0.9, 7)
        hearts_up(c, t - 0.9, 1300, 21, 8, 180, 900)
    overlay(c, t, CAP[5], cap_y=CAPY)


def k7(c, t):
    c.save()
    z = lerp(1.18, 1.26, ease(t / 5.0))
    cx, cy = 440, 1150
    camera(c, cx, cy, z)
    c.set_source_surface(BEDROOM, 0, 0)
    c.paint()
    sleeping_head(c, 340, BED_TOP - 40, OWEN, t, s=0.95)
    kitten_curled(c, 205, BED_TOP + 10, t, s=0.72)
    blanket(c, t)
    c.restore()
    zx, zy = scr(380, BED_TOP - 140, cx, cy, z)
    zzz(c, zx, zy, t)
    kx, ky = scr(200, BED_TOP - 60, cx, cy, z)
    label_at(c, t, LAB[6], 300, 640, kx, ky - 40, t0=1.4)
    if t > 1.8:
        hearts_up(c, t - 1.8, 1300, 4, 6, 200, 900)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("EVERYONE WALKED", WHT), ("PAST THE TINY", WHT), ("KITTEN*", YEL)]),
    caption_img([("BUT OWEN, 8,", WHT), ("STOPPED*", YEL)]),
    caption_img([("HE HELD HIS", WHT), ("UMBRELLA OVER HER*", YEL)], size=76),
    caption_img([("AND CARRIED HER", WHT), ("HOME IN HIS JACKET*", YEL)], size=80),
    caption_img([("HE ASKED MOM", WHT), ("ONE BIG QUESTION*", YEL)]),
    caption_img([("AND MOM SAID", WHT), ("YES!*", YEL)], size=88),
    caption_img([("NOW SHE SLEEPS ON", WHT), ("HIS PILLOW EVERY", WHT), ("NIGHT*", YEL)]),
]
LAB = [label_img("*soaked & scared*"), label_img("*owen, 8*"), label_img("*getting soaked*"),
       label_img("*safe & warm*"), None, None, label_img("*her name is puddle*")]

SCENES = [("k1", 4.5, k1), ("k2", 4.0, k2), ("k3", 4.5, k3), ("k4", 4.5, k4), ("k5", 4.5, k5),
          ("k6", 4.0, k6), ("k7", 5.5, k7)]

MUSIC = dict(bpm=76, dur=31.5,
             prog=[[57, 60, 64, 69], [53, 57, 60, 65], [60, 64, 67, 72], [55, 59, 62, 67]],
             mel=[76, 72, 74, 76, 79, 76, 74, 72, 72, 69, 72, 74, 77, 76, 74, 72,
                  76, 79, 81, 79, 76, 74, 72, 74, 74, 71, 72, 74, 76, 74, 71, 67])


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


BG = street_bg()
HOME = home_bg()
BEDROOM = bedroom_bg()
RAIN = Rain(110, 7)
EXCL = LS.text_surface("!", 120, "#FFE135", stroke=10)
KEEP = bubble("Can we keep her?")
YES = bubble("Yes!", size=80, col="#2A9D8F", tail="right")
ZZ = LS.text_surface("z", 60, "#FFFFFF", path=HAND, stroke=5)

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
