"""Story: they built a snowman outside her window.
Usage: python3 snowman-window.py stills | render | mux
"""
import sys, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_snow")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "they-built-a-snowman-outside-her-window"
GY = 1250
WIN = (380, GY - 440, 320, 260)  # x, y, w, h of Mia's window
FEET = GY + 250


# ------------------------------------------------------------------ background
def pine(c, x, base, h, snow=True):
    src(c, "#5B3A29")
    c.rectangle(x - 14, base - 50, 28, 50)
    c.fill()
    for i in range(3):
        y0 = base - 40 - i * h * 0.27
        w = h * (0.42 - i * 0.1)
        c.move_to(x - w, y0)
        c.line_to(x, y0 - h * 0.42)
        c.line_to(x + w, y0)
        c.close_path()
        src(c, "#2E7D5B")
        c.fill()
        if snow:
            c.move_to(x - w * 0.45, y0 - h * 0.23)
            c.line_to(x, y0 - h * 0.42)
            c.line_to(x + w * 0.45, y0 - h * 0.23)
            c.curve_to(x + w * 0.2, y0 - h * 0.19, x - w * 0.2, y0 - h * 0.26, x - w * 0.45, y0 - h * 0.23)
            src(c, "#FFFFFF")
            c.fill()


def winter_bg(kind="day"):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    if kind == "eve":
        sky = [(0, "#2C3E7A"), (0.6, "#6A6FB8"), (1, "#C7B8E8")]
    else:
        sky = [(0, "#9CC9E8"), (0.6, "#CFE6F5"), (1, "#EEF6FB")]
    g = cairo.LinearGradient(0, 0, 0, GY)
    for o, col in sky:
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    if kind == "eve":
        circ(c, 850, 300, 70, "#FFF6D5")
        rnd = random.Random(2)
        for i in range(40):
            circ(c, rnd.uniform(0, W), rnd.uniform(0, 800), rnd.uniform(2, 4), "#FFFFFF", 0.8)
    # snowy hills
    for i, col in enumerate(("#E3EEF7", "#F1F7FC")):
        y0 = 1010 + i * 80
        c.move_to(0, GY)
        c.line_to(0, y0)
        c.curve_to(300, y0 - 120 + i * 40, 700, y0 + 60, W, y0 - 70)
        c.line_to(W, GY)
        c.close_path()
        src(c, col)
        c.fill()
    pine(c, 90, GY - 10, 380)
    pine(c, 990, GY - 20, 330)
    pine(c, 1060, GY - 10, 260)
    # house
    x0, x1, top = 200, 880, GY - 600
    src(c, "#E07A5F")
    c.rectangle(x0, top, x1 - x0, GY - top)
    c.fill()
    src(c, "#C96A50")
    for yy in range(int(top) + 40, GY, 60):
        c.rectangle(x0, yy, x1 - x0, 4)
    c.fill()
    # roof with snow
    src(c, "#6D4C41")
    c.move_to(x0 - 50, top)
    c.line_to((x0 + x1) / 2, top - 220)
    c.line_to(x1 + 50, top)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF")
    c.move_to(x0 - 60, top + 4)
    c.line_to((x0 + x1) / 2, top - 232)
    c.line_to(x1 + 60, top + 4)
    c.curve_to(x1, top + 30, x1 - 60, top - 10, x1 - 120, top + 20)
    c.curve_to(x1 - 200, top - 10, x0 + 200, top + 30, x0 + 100, top + 10)
    c.curve_to(x0 + 40, top + 30, x0 - 20, top + 30, x0 - 60, top + 4)
    c.fill()
    # chimney
    src(c, "#8D6E63")
    c.rectangle(720, top - 200, 60, 120)
    c.fill()
    src(c, "#FFFFFF")
    rr(c, 712, top - 214, 76, 26, 13)
    c.fill()
    # door
    src(c, "#5B8E7D")
    rr(c, 735, GY - 250, 110, 250, 14)
    c.fill()
    circ(c, 820, GY - 125, 8, "#FFD166")
    # wreath
    c.set_line_width(14)
    src(c, "#2E7D5B")
    c.arc(790, GY - 190, 30, 0, 2 * math.pi)
    c.stroke()
    circ(c, 790, GY - 160, 9, "#E63946")
    # small upstairs window
    src(c, "#FFE8A3" if kind == "eve" else "#DDEFFB")
    rr(c, 480, top - 110, 120, 90, 45)
    c.fill()
    # snow ground
    g = cairo.LinearGradient(0, GY - 20, 0, H)
    g.add_color_stop_rgba(0, *hx("#F4F9FD"))
    g.add_color_stop_rgba(1, *hx("#DCE9F4"))
    c.move_to(0, GY + 10)
    c.curve_to(300, GY - 30, 700, GY + 20, W, GY - 10)
    c.line_to(W, H)
    c.line_to(0, H)
    c.close_path()
    c.set_source(g)
    c.fill()
    rnd = random.Random(5)
    for i in range(30):
        x, y = rnd.uniform(0, W), rnd.uniform(GY + 120, H)
        c.save()
        c.translate(x, y)
        c.scale(1, 0.25)
        circ(c, 0, 0, rnd.uniform(40, 90), "#C9DCEB", 0.5)
        c.restore()
    return s


def window(c, t, mia_mood=None, warm=False):
    """window glass + Mia bust + frame; drawn over the bg."""
    x, y, w, h = WIN
    src(c, "#FFE2A8" if warm else "#FBE3B8")
    c.rectangle(x, y, w, h)
    c.fill()
    # curtains
    for sd, cx in ((1, x), (-1, x + w)):
        src(c, "#E5989B")
        c.move_to(cx, y)
        c.line_to(cx + sd * 70, y)
        c.curve_to(cx + sd * 40, y + h * 0.5, cx + sd * 60, y + h * 0.8, cx + sd * 30, y + h)
        c.line_to(cx, y + h)
        c.close_path()
        c.fill()
    if mia_mood:
        c.save()
        c.rectangle(x, y, w, h)
        c.clip()
        mia_bust(c, x + w / 2, y + 140, t, mia_mood)
        c.restore()
    # glass shine + frame
    src(c, "#FFFFFF", 0.18)
    c.move_to(x + 30, y + h)
    c.line_to(x + 150, y)
    c.line_to(x + 200, y)
    c.line_to(x + 80, y + h)
    c.fill()
    src(c, "#FFFFFF")
    c.set_line_width(16)
    c.rectangle(x, y, w, h)
    c.stroke()
    c.set_line_width(10)
    c.move_to(x + w / 2, y)
    c.line_to(x + w / 2, y + h)
    c.move_to(x, y + h / 2)
    c.line_to(x + w, y + h / 2)
    c.stroke()
    # sill with snow
    src(c, "#FFFFFF")
    rr(c, x - 30, y + h + 2, w + 60, 26, 10)
    c.fill()
    src(c, "#F4F9FD")
    rr(c, x - 24, y + h - 14, w + 48, 22, 11)
    c.fill()


MIA = dict(skin="#F2C7A5", hair="#7A4A2A", top="#B388EB", ties="#FF6B8B",
           hat=None, scarf=None)


def mia_bust(c, x, y, t, mood):
    """head centre x,y"""
    skin = MIA["skin"]
    src(c, MIA["top"])
    rr(c, x - 80, y + 55, 160, 200, 50)
    c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if mood in ("happy", "cry"):
        # hands up on the glass
        src(c, MIA["top"])
        c.set_line_width(30)
        for sd in (-1, 1):
            c.move_to(x + sd * 60, y + 90)
            c.line_to(x + sd * 105, y + 10 + math.sin(t * 6 + sd) * 6)
            c.stroke()
            circ(c, x + sd * 108, y + math.sin(t * 6 + sd) * 6, 20, skin)
    for sd in (-1, 1):
        circ(c, x + sd * 66, y + 10, 28, MIA["hair"])
        circ(c, x + sd * 52, y - 12, 10, MIA["ties"])
    circ(c, x, y, 60, skin)
    src(c, MIA["hair"])
    c.arc(x, y - 6, 62, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    for bx in (-36, -12, 12, 36):
        circ(c, x + bx, y - 12, 17, MIA["hair"])
    sad = mood == "sad"
    for sd in (-1, 1):
        if mood == "cry" or mood == "happy":
            src(c, "#2B2D42")
            c.set_line_width(6)
            c.arc(x + sd * 22, y + 20, 9, math.pi * 1.1, math.pi * 1.9)
            c.stroke()
        else:
            circ(c, x + sd * 22, y + 16, 9, "#2B2D42")
            circ(c, x + sd * 22 + 3, y + 12, 3, "#FFFFFF")
    circ(c, x - 36, y + 36, 11, "#F28482", 0.6)
    circ(c, x + 36, y + 36, 11, "#F28482", 0.6)
    src(c, "#7A3E2B")
    c.set_line_width(5)
    if sad:
        c.arc(x, y + 50, 12, math.pi * 1.2, math.pi * 1.8)
        c.stroke()
    else:
        c.arc(x, y + 32, 15, 0, math.pi)
        c.close_path()
        c.fill()
    if mood == "cry":
        for sd in (-1, 1):
            c.save()
            c.translate(x + sd * 40, y + 28 + (t * 40) % 30)
            c.scale(0.7, 1)
            circ(c, 0, 0, 7, "#8ECAE6")
            c.restore()


# ------------------------------------------------------------------ kids
KIDS = [
    dict(skin="#8D5524", hair="#1B1B1B", top="#E63946", bottom="#264653", boy=True, hat="#FFB703",
         scarf="#2A9D8F", ph=0.0),
    dict(skin="#F1C27D", hair="#D4A017", top="#4361EE", bottom="#3A3F58", ties="#FF6B8B", hat="#F72585",
         scarf="#FFD166", ph=1.3),
    dict(skin="#E0AC69", hair="#3B2416", top="#2A9D8F", bottom="#264653", boy=True, hat="#4CC9F0",
         scarf="#E63946", ph=2.2),
]


def kid(c, x, feet, t, look, pose="stand", walk=False, face=0):
    ph = t * 9 + look.get("ph", 0)
    lift = 0
    if pose == "jump":
        lift = abs(math.sin(t * 6 + look.get("ph", 0))) * 36
    elif walk:
        lift = abs(math.sin(ph)) * 12
    y = feet - lift
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, sd in enumerate((-1, 1)):
        sw = math.sin(ph + i * math.pi) * 20 if walk else 0
        src(c, look["bottom"])
        c.set_line_width(24)
        c.move_to(x + sd * 20, y - 100)
        c.line_to(x + sd * 20 + sw, y - 16)
        c.stroke()
        src(c, "#5B3A29")
        rr(c, x + sd * 20 + sw - 24, y - 28, 48, 30, 12)
        c.fill()
    # puffy coat
    src(c, look["top"])
    rr(c, x - 58, y - 222, 116, 130, 40)
    c.fill()
    src(c, "#FFFFFF", 0.25)
    c.rectangle(x - 3, y - 215, 6, 118)
    c.fill()
    c.set_line_width(24)
    src(c, look["top"])
    hand = None
    if pose in ("cheer", "jump"):
        pts = [(x + sd * 82, y - 292 + math.sin(t * 7 + sd + look.get("ph", 0)) * 10) for sd in (-1, 1)]
        for sd, p in zip((-1, 1), pts):
            c.move_to(x + sd * 44, y - 200)
            c.line_to(*p)
            c.stroke()
    elif pose == "point":
        c.move_to(x - 44, y - 200)
        c.line_to(x - 60, y - 120)
        c.stroke()
        pts = [(x - 60, y - 112)]
        c.move_to(x + 44, y - 200)
        c.line_to(x + 60 * face + 40, y - 290)
        c.stroke()
        pts.append((x + 60 * face + 40, y - 296))
        pts = pts
    elif pose == "push":
        for sd in (-1, 1):
            c.move_to(x + sd * 40, y - 190)
            c.line_to(x + face * 85, y - 150 + sd * 12)
            c.stroke()
        pts = [(x + face * 92, y - 150 + sd * 12) for sd in (-1, 1)]
        hand = (x + face * 92, y - 150)
    elif pose == "wave":
        c.move_to(x - 44, y - 200)
        c.line_to(x - 60, y - 120)
        c.stroke()
        p = (x + 80 + math.sin(t * 9 + look.get("ph", 0)) * 18, y - 296)
        c.move_to(x + 44, y - 200)
        c.line_to(*p)
        c.stroke()
        pts = [(x - 60, y - 112), p]
    else:
        pts = []
        for sd in (-1, 1):
            c.move_to(x + sd * 44, y - 200)
            c.line_to(x + sd * 60, y - 120)
            c.stroke()
            pts.append((x + sd * 60, y - 112))
    for p in pts:  # mittens
        circ(c, p[0], p[1], 16, look["hat"])
    hy = y - 285
    if not look.get("boy"):
        for sd in (-1, 1):
            circ(c, x + sd * 64, hy + 14, 26, look["hair"])
    circ(c, x, hy, 58, look["skin"])
    src(c, look["hair"])
    c.arc(x, hy - 6, 60, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    for bx in (-34, -11, 11, 34):
        circ(c, x + bx, hy - 14, 16, look["hair"])
    # beanie
    src(c, look["hat"])
    c.arc(x, hy - 22, 60, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF")
    rr(c, x - 64, hy - 34, 128, 26, 13)
    c.fill()
    circ(c, x, hy - 88, 20, "#FFFFFF")
    ex = face * 8
    for sd in (-1, 1):
        circ(c, x + ex + sd * 22, hy + 14, 9, "#2B2D42")
        circ(c, x + ex + sd * 22 + 3, hy + 10, 3, "#FFFFFF")
    circ(c, x + ex - 36, hy + 34, 11, "#F28482", 0.7)
    circ(c, x + ex + 36, hy + 34, 11, "#F28482", 0.7)
    src(c, "#7A3E2B")
    if pose in ("cheer", "jump", "wave", "point"):
        c.arc(x + ex, hy + 30, 14, 0, math.pi)
        c.close_path()
        c.fill()
    else:
        c.set_line_width(5)
        c.arc(x + ex, hy + 28, 12, 0.15 * math.pi, 0.85 * math.pi)
        c.stroke()
    # scarf
    src(c, look["scarf"])
    rr(c, x - 50, hy + 52, 100, 26, 12)
    c.fill()
    rr(c, x + 14, hy + 60, 24, 70, 10)
    c.fill()
    return hand


# ------------------------------------------------------------------ props
def snowball(c, x, y, r, rot=0):
    circ(c, x, y, r, "#FFFFFF")
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    src(c, "#C9DCEB")
    c.arc(0, 0, r, 0.1 * math.pi, 0.9 * math.pi)
    c.arc_negative(0, -r * 0.25, r * 0.95, 0.85 * math.pi, 0.15 * math.pi)
    c.close_path()
    c.fill()
    c.restore()
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    for k in range(3):
        circ(c, math.cos(k * 2.1) * r * 0.5, math.sin(k * 2.1) * r * 0.5, r * 0.07, "#DCE9F4")
    c.restore()


def snowman(c, x, feet, t, stage=3, wave=False, s=1.0):
    """stage 1..3 balls, 4 = face+arms+scarf+hat"""
    c.save()
    c.translate(x, feet)
    c.scale(s, s)
    r1, r2, r3 = 120, 88, 64
    y1 = -r1 + 10
    y2 = y1 - r1 - r2 + 30
    y3 = y2 - r2 - r3 + 24
    if stage >= 4:
        # stick arms behind middle ball
        src(c, "#6B4226")
        c.set_line_width(12)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-60, y2)
        c.line_to(-190, y2 - 70)
        c.move_to(-150, y2 - 50)
        c.line_to(-175, y2 - 100)
        c.stroke()
        ang = -0.9 + (math.sin(t * 6) * 0.35 if wave else 0)
        ex, ey = 60 + math.cos(ang) * 150, y2 + math.sin(ang) * 150
        c.move_to(60, y2)
        c.line_to(ex, ey)
        c.stroke()
        c.move_to(60 + math.cos(ang) * 110, y2 + math.sin(ang) * 110)
        c.line_to(60 + math.cos(ang - 0.6) * 150, y2 + math.sin(ang - 0.6) * 150)
        c.stroke()
    if stage >= 1:
        snowball(c, 0, y1, r1)
    if stage >= 2:
        snowball(c, 0, y2, r2)
    if stage >= 3:
        snowball(c, 0, y3, r3)
    if stage >= 4:
        for by in (y2 - 30, y2 + 10, y2 + 50):
            circ(c, 0, by, 9, "#2B2D42")
        for sd in (-1, 1):
            circ(c, sd * 22, y3 - 10, 9, "#2B2D42")
        # carrot
        src(c, "#FF8C42")
        c.move_to(0, y3 + 2)
        c.line_to(60, y3 + 12)
        c.line_to(0, y3 + 18)
        c.close_path()
        c.fill()
        for k in range(5):
            a = math.pi * (0.25 + k * 0.125)
            circ(c, math.cos(a) * 32, y3 + 10 + math.sin(a) * 20, 5, "#2B2D42")
        circ(c, -36, y3 + 18, 10, "#FF8FA3", 0.6)
        circ(c, 36, y3 + 18, 10, "#FF8FA3", 0.6)
        # scarf
        src(c, "#E63946")
        rr(c, -70, y3 + r3 - 24, 140, 30, 14)
        c.fill()
        rr(c, 26, y3 + r3 - 10, 30, 90, 12)
        c.fill()
        # hat
        src(c, "#2B2D42")
        rr(c, -60, y3 - r3 + 4, 120, 18, 8)
        c.fill()
        rr(c, -40, y3 - r3 - 70, 80, 80, 8)
        c.fill()
        src(c, "#E63946")
        c.rectangle(-40, y3 - r3 - 14, 80, 14)
        c.fill()
    c.restore()


def sign(c, x, feet, s=1.0):
    c.save()
    c.translate(x, feet)
    c.scale(s, s)
    src(c, "#8B5A2B")
    c.rectangle(-10, -260, 20, 260)
    c.fill()
    c.rotate(-0.04)
    src(c, "#C68B59")
    rr(c, -150, -400, 300, 160, 16)
    c.fill()
    src(c, "#A86F45")
    c.set_line_width(6)
    rr(c, -150, -400, 300, 160, 16)
    c.stroke()
    c.set_source_surface(SIGN_TXT, -SIGN_TXT.get_width() / 2, -320 - SIGN_TXT.get_height() / 2)
    c.paint()
    c.restore()


class Snow:
    def __init__(self, n, seed):
        r = random.Random(seed)
        self.p = [(r.uniform(0, W), r.uniform(0, H), r.uniform(60, 140), r.uniform(0, 6), r.uniform(4, 10))
                  for _ in range(n)]

    def draw(self, c, t):
        for x, y, v, ph, s in self.p:
            yy = (y + v * t) % (H + 40) - 20
            xx = x + math.sin(t * 1.2 + ph) * 30
            circ(c, xx, yy, s, "#FFFFFF", 0.9)


def falling_hearts(c, t, y0=1300, seed=5):
    r = random.Random(seed)
    for i in range(9):
        st = r.uniform(0, 2.5)
        x0 = r.uniform(140, 940)
        if t > st:
            u = t - st
            yy = y0 - u * 260
            heart(c, x0 + math.sin(u * 3 + i) * 30, yy, r.uniform(40, 70),
                  r.choice(["#E63946", "#FF6B8B", "#FF8FA3"]), max(0, min(1, 1 - u / 4)))


# ------------------------------------------------------------------ interior
def room_scene(c, t, mood):
    # wall
    src(c, "#F6E7CB")
    c.paint()
    src(c, "#EBD5AE")
    for x in range(0, W, 90):
        c.rectangle(x, 0, 40, 1350)
    c.fill()
    # window on back wall showing snow and playing kids
    wx, wy, ww, wh = 140, 380, 800, 560
    g = cairo.LinearGradient(0, wy, 0, wy + wh)
    g.add_color_stop_rgba(0, *hx("#BFDDF2"))
    g.add_color_stop_rgba(1, *hx("#EAF4FB"))
    c.rectangle(wx, wy, ww, wh)
    c.set_source(g)
    c.fill()
    c.save()
    c.rectangle(wx, wy, ww, wh)
    c.clip()
    src(c, "#FFFFFF")
    c.move_to(wx, wy + wh - 120)
    c.curve_to(wx + 300, wy + wh - 170, wx + 500, wy + wh - 90, wx + ww, wy + wh - 140)
    c.line_to(wx + ww, wy + wh)
    c.line_to(wx, wy + wh)
    c.close_path()
    c.fill()
    pine(c, wx + 110, wy + wh - 120, 260)
    # tiny kids sledding outside
    for i, k in enumerate(KIDS[:2]):
        c.save()
        kx = wx + 380 + i * 200 + math.sin(t * 1.5 + i) * 30
        c.translate(kx, wy + wh - 120)
        c.scale(0.45, 0.45)
        kid(c, 0, 0, t, k, "jump")
        c.restore()
    SNOW_IN.draw(c, t)
    c.restore()
    src(c, "#FFFFFF")
    c.set_line_width(22)
    c.rectangle(wx, wy, ww, wh)
    c.stroke()
    c.set_line_width(12)
    c.move_to(wx + ww / 2, wy)
    c.line_to(wx + ww / 2, wy + wh)
    c.stroke()
    # floor
    src(c, "#B07D56")
    c.rectangle(0, 1350, W, H)
    c.fill()
    src(c, "#9C6B48")
    for y in range(1400, H, 90):
        c.rectangle(0, y, W, 5)
    c.fill()
    # rug
    src(c, "#E5989B")
    c.save()
    c.translate(540, 1620)
    c.scale(1, 0.3)
    c.arc(0, 0, 420, 0, 2 * math.pi)
    c.restore()
    c.fill()
    # sofa
    src(c, "#5C7AEA")
    rr(c, 60, 1000, 960, 260, 60)
    c.fill()
    src(c, "#4A66D1")
    rr(c, 40, 1180, 1000, 220, 50)
    c.fill()
    rr(c, 20, 1080, 110, 320, 50)
    rr(c, 950, 1080, 110, 320, 50)
    c.fill()
    # Mia sitting, legs stretched to the right on sofa
    x, y = 360, 1190  # hip
    skin = MIA["skin"]
    # legs
    src(c, "#3A3F58")
    rr(c, x, y - 40, 260, 60, 28)
    c.fill()
    # cast leg (right)
    src(c, "#FFFFFF")
    rr(c, x + 200, y - 60, 300, 90, 40)
    c.fill()
    src(c, "#E3E3E3")
    for k in range(4):
        c.rectangle(x + 240 + k * 60, y - 58, 6, 86)
    c.fill()
    # doodles on cast
    heart(c, x + 330, y - 12, 26, "#FF6B8B")
    circ(c, x + 420, y - 20, 10, "#FFB703")
    # pillow under cast
    src(c, "#FFD166")
    rr(c, x + 300, y + 10, 220, 60, 28)
    c.fill()
    # torso
    src(c, MIA["top"])
    rr(c, x - 80, y - 230, 160, 230, 50)
    c.fill()
    # blanket on lap
    src(c, "#F4A261")
    rr(c, x - 90, y - 70, 330, 100, 30)
    c.fill()
    src(c, "#E76F51")
    for k in range(5):
        c.rectangle(x - 70 + k * 60, y - 70, 18, 100)
    c.fill()
    # arms
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, MIA["top"])
    c.set_line_width(30)
    for sd in (-1, 1):
        c.move_to(x + sd * 66, y - 200)
        c.line_to(x + sd * 40 + 20, y - 80)
        c.stroke()
        circ(c, x + sd * 40 + 20, y - 72, 18, skin)
    # head (looking back over shoulder toward window -> face up/left)
    mia_head(c, x, y - 300, t, mood)
    # mug on side table
    src(c, "#8B5A2B")
    rr(c, 860, 1250, 150, 20, 8)
    c.fill()


def mia_head(c, x, y, t, mood):
    for sd in (-1, 1):
        circ(c, x + sd * 66, y + 10, 28, MIA["hair"])
        circ(c, x + sd * 52, y - 12, 10, MIA["ties"])
    circ(c, x, y, 60, MIA["skin"])
    src(c, MIA["hair"])
    c.arc(x, y - 6, 62, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    for bx in (-36, -12, 12, 36):
        circ(c, x + bx, y - 12, 17, MIA["hair"])
    for sd in (-1, 1):
        circ(c, x + sd * 22, y + 12, 9, "#2B2D42")
        circ(c, x + sd * 22 + 3, y + 8, 3, "#FFFFFF")
    circ(c, x - 36, y + 36, 11, "#F28482", 0.5)
    circ(c, x + 36, y + 36, 11, "#F28482", 0.5)
    src(c, "#7A3E2B")
    c.set_line_width(5)
    c.arc(x, y + 50, 12, math.pi * 1.2, math.pi * 1.8)
    c.stroke()


# ------------------------------------------------------------------ scenes
BG = winter_bg("day")
BG_EVE = winter_bg("eve")
SNOW = Snow(70, 1)
SNOW_IN = Snow(30, 4)
SIGN_TXT = None


def s1(c, t):
    c.save()
    camera(c, 540, 1100, lerp(1.0, 1.08, ease(t / 4.5)))
    c.set_source_surface(BG, 0, 0)
    c.paint()
    window(c, t, None)
    # kids playing: one throws snowball, two jump
    kid(c, 200, FEET, t, KIDS[0], "jump", face=1)
    kid(c, 540, FEET + 60, t, KIDS[1], "cheer")
    kid(c, 880, FEET, t, KIDS[2], "jump", face=-1)
    u = (t * 0.8) % 1
    snowball(c, lerp(260, 820, u), FEET - 330 - math.sin(u * math.pi) * 260, 22, t)
    c.restore()
    SNOW.draw(c, t)
    overlay(c, t, CAP[0], cap_y=1700)


def s2(c, t):
    c.save()
    camera(c, 540, 1050, lerp(1.05, 1.15, ease(t / 4.5)))
    room_scene(c, t, "sad")
    c.restore()
    overlay(c, t, CAP[1], LAB[1], (820, 860), (790, 915, 780, 1020), cap_y=1620)


def s3(c, t):
    c.save()
    camera(c, 540, 1000, lerp(1.15, 1.22, ease(t / 4)))
    c.set_source_surface(BG, 0, 0)
    c.paint()
    window(c, t, "sad")
    kid(c, 230, FEET, t, KIDS[0], "point", face=1)
    kid(c, 860, FEET, t, KIDS[1], "stand", face=-1)
    c.restore()
    SNOW.draw(c, t + 3)
    overlay(c, t, CAP[2], LAB[2], (540, 470), (540, 525, 540, 610), cap_y=1640)


def s4(c, t):
    c.save()
    camera(c, 560, 1250, 1.25)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    window(c, t, "sad")
    # snowman being built at right; one kid pushes a growing snowball, others stack
    st = 1 if t < 1.6 else (2 if t < 3.0 else 3)
    snowman(c, 820, FEET + 20, t, st, s=0.9)
    r = lerp(30, 90, ease(t / 4.5))
    bx = lerp(80, 470, ease(t / 4.5))
    snowball(c, bx, FEET + 20 - r, r, t * 2)
    kid(c, bx - r - 60, FEET + 40, t, KIDS[2], "push", walk=True, face=1)
    kid(c, 680, FEET + 30, t, KIDS[0], "cheer" if t > 3 else "stand", face=1)
    c.restore()
    SNOW.draw(c, t + 6)
    overlay(c, t, CAP[3], cap_y=1700)


def s5(c, t):
    c.save()
    camera(c, 650, 1150, lerp(1.25, 1.15, ease(t / 4.5)))
    c.set_source_surface(BG, 0, 0)
    c.paint()
    window(c, t, "sad" if t < 1.2 else "happy")
    sign(c, 640, FEET + 30, 0.85)
    snowman(c, 900, FEET + 20, t, 4, wave=True, s=0.9)
    kid(c, 260, FEET + 60, t, KIDS[0], "jump")
    kid(c, 420, FEET + 90, t, KIDS[1], "jump")
    c.restore()
    SNOW.draw(c, t + 9)
    overlay(c, t, CAP[4], cap_y=1700)


def s6(c, t):
    c.save()
    camera(c, 540, 930, lerp(2.4, 2.65, ease(t / 4.5)))
    c.set_source_surface(BG, 0, 0)
    c.paint()
    window(c, t, "cry")
    c.restore()
    SNOW.draw(c, t + 12)
    falling_hearts(c, t)
    overlay(c, t, CAP[5], LAB[5], (300, 640), (330, 700, 400, 800), cap_y=1620)


def s7(c, t):
    c.save()
    camera(c, 540, 1100, lerp(1.0, 1.05, ease(t / 5)))
    c.set_source_surface(BG_EVE, 0, 0)
    c.paint()
    window(c, t, "happy", warm=True)
    sign(c, 680, FEET + 30, 0.85)
    snowman(c, 900, FEET + 20, t, 4, wave=True, s=0.9)
    for i, kx in enumerate((160, 320, 480)):
        kid(c, kx, FEET + 60, t, KIDS[i], "wave", face=1)
    c.restore()
    SNOW.draw(c, t + 15)
    if t > 2.6:
        k = back_out((t - 2.6) / 0.5)
        heart(c, W / 2, 330, 120 * k, "#E63946", 0.95)
    overlay(c, t, CAP[6], cap_y=1700)


CAP = [
    caption_img([("THE FIRST SNOW", WHT), ("OF THE YEAR*", YEL)]),
    caption_img([("BUT MIA HAD TO", WHT), ("STAY INSIDE*", YEL)]),
    caption_img([("HER FRIENDS SAW", WHT), ("HER IN THE WINDOW*", YEL)], size=78),
    caption_img([("SO THEY GOT", WHT), ("TO WORK*", YEL)]),
    caption_img([("A SNOWMAN", WHT), ("JUST FOR HER*", YEL)]),
    caption_img([("BEST VIEW", WHT), ("IN THE WHOLE TOWN*", YEL)], size=78),
    caption_img([("TRUE FRIENDS", WHT), ("ALWAYS FIND A WAY*", YEL)], size=78),
]
LAB = [None, label_img("*broken leg*"), label_img("*mia*"), None, None, label_img("*her reaction*")]

SCENES = [("w1", 4.0, s1), ("w2", 4.5, s2), ("w3", 4.0, s3), ("w4", 4.5, s4), ("w5", 4.5, s5),
          ("w6", 4.5, s6), ("w7", 5.0, s7)]


def mux():
    lst = f"{OUTDIR}/list.txt"
    with open(lst, "w") as f:
        for name, _, _ in SCENES:
            f.write(f"file '{OUTDIR}/{name}.mp4'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", f"{OUTDIR}/music.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", f"{OUTDIR}/{SLUG}.mp4"], check=True)
    print("muxed", f"{OUTDIR}/{SLUG}.mp4")


if __name__ == "__main__":
    f = R.font(52, 900)
    img = Image.new("RGBA", (290, 150), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, txt in enumerate(("GET WELL", "MIA!")):
        b = f.getbbox(txt)
        d.text(((290 - (b[2] - b[0])) / 2 - b[0], 8 + i * 68), txt, font=f, fill="#FFFFFF",
               stroke_width=4, stroke_fill="#7A3E2B")
    SIGN_TXT = pil_to_surface(img)
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
    if mode == "mux":
        mux()
        sys.exit()
    for name, dur, fn in SCENES:
        if len(sys.argv) > 2 and name not in sys.argv[2:]:
            continue
        if mode == "stills":
            R.still(name, dur * 0.8, fn)
        else:
            R.render_scene(name, dur, fn)
            print("done", name, flush=True)
