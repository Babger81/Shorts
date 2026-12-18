"""Story: he built a tiny ramp for the ducklings.
Usage: python3 duckling-ramp.py stills | render | mux | at <scene> <t>
"""
import sys, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_duck")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-built-a-tiny-ramp-for-the-ducklings"
LOW, HIGH, CURB = 1330, 1250, 600   # path level, pond-side level, curb x
CAPY = 1650
SAM = dict(skin="#F1C27D", hair="#6B4226", shirt="#2EC4B6", stripe="#CBF3F0", pants="#3D405B",
           boy=True, cap="#E63946", straps="#FFB703")


# ------------------------------------------------------------------ characters
def kid(c, x, feet, t, L, pose="stand", walk=False, face=0, mood="happy", s=1.0, seated=False,
        hold=None, ph0=0.0):
    ph = t * 9 + ph0
    lift = 0
    if pose == "jump":
        lift = abs(math.sin(t * 6 + ph0)) * 30
    elif walk:
        lift = abs(math.sin(ph)) * 12
    elif seated:
        lift = math.sin(t * 2 + ph0) * 3
    c.save()
    c.translate(x, feet - lift * s)
    c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if not seated:
        for i, sd in enumerate((-1, 1)):
            sw = math.sin(ph + i * math.pi) * 20 if walk else 0
            src(c, L["pants"])
            c.set_line_width(26)
            c.move_to(sd * 20, -100)
            c.line_to(sd * 20 + sw, -16)
            c.stroke()
            src(c, "#FFFFFF")
            rr(c, sd * 20 + sw - 24, -28, 48, 30, 12)
            c.fill()
            src(c, "#E63946")
            c.rectangle(sd * 20 + sw - 24, -8, 48, 8)
            c.fill()
    # shirt
    src(c, L["shirt"])
    rr(c, -56, -222, 112, 136, 36)
    c.fill()
    src(c, L["stripe"])
    c.rectangle(-54, -170, 108, 16)
    c.fill()
    if L.get("straps"):
        src(c, L["straps"])
        for sd in (-1, 1):
            rr(c, sd * 30 - 9, -220, 18, 110, 8)
        c.fill()
    # arms
    c.set_line_width(22)
    hands = []
    if pose == "cheer":
        for sd in (-1, 1):
            p = (sd * 80, -292 + math.sin(t * 7 + sd + ph0) * 10)
            src(c, L["shirt"]); c.move_to(sd * 44, -200); c.line_to(*p); c.stroke()
            hands.append(p)
    elif pose == "hold":  # both hands forward holding something
        for sd in (-1, 1):
            p = (face * 70 + sd * 26, -150)
            src(c, L["shirt"]); c.move_to(sd * 42, -200); c.line_to(*p); c.stroke()
            hands.append(p)
    elif pose == "wave":
        src(c, L["shirt"])
        c.move_to(-44, -200); c.line_to(-58, -118); c.stroke()
        p = (78 + math.sin(t * 9 + ph0) * 16, -290)
        c.move_to(44, -200); c.line_to(*p); c.stroke()
        hands += [(-58, -112), p]
    else:
        for i, sd in enumerate((-1, 1)):
            sw = math.sin(ph + i * math.pi + math.pi) * 14 if walk else 0
            p = (sd * 58 + sw, -116)
            src(c, L["shirt"]); c.move_to(sd * 44, -200); c.line_to(*p); c.stroke()
            hands.append(p)
    for p in hands:
        circ(c, p[0], p[1], 14, L["skin"])
    # head
    hy = -285
    if not L.get("boy"):
        for sd in (-1, 1):
            circ(c, sd * 62, hy + 6 + math.sin(t * 5 + sd) * 2, 27, L["hair"])
            circ(c, sd * 46, hy - 10, 10, L["bow"])
    circ(c, -57, hy + 10, 13, L["skin"])
    circ(c, 57, hy + 10, 13, L["skin"])
    circ(c, 0, hy, 58, L["skin"])
    src(c, L["hair"])
    c.arc(0, hy - 6, 60, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    for bx in (-36, -12, 12, 36):
        circ(c, bx, hy - 14, 16, L["hair"])
    if L.get("boy"):
        circ(c, 10, hy - 62, 16, L["hair"])
        circ(c, 28, hy - 56, 12, L["hair"])
    if L.get("cap"):
        src(c, L["cap"])
        c.arc(0, hy - 18, 60, math.pi, 2 * math.pi)
        c.close_path()
        c.fill()
        rr(c, (-20 if face >= 0 else -96), hy - 30, 116, 18, 9)
        c.fill()
        circ(c, 0, hy - 78, 8, "#FFFFFF")
    ex = face * 8
    # eyes
    if mood == "laugh":
        src(c, "#2B2D42")
        c.set_line_width(6)
        for sd in (-1, 1):
            c.arc(ex + sd * 22, hy + 18, 9, math.pi * 1.1, math.pi * 1.9)
            c.stroke()
    else:
        for sd in (-1, 1):
            circ(c, ex + sd * 22, hy + 14, 9, "#2B2D42")
            circ(c, ex + sd * 22 + 3, hy + 10, 3, "#FFFFFF")
    if mood == "sad":
        src(c, L["hair"])
        c.set_line_width(6)
        for sd in (-1, 1):
            c.move_to(ex + sd * 12, hy - 6)
            c.line_to(ex + sd * 32, hy + 0)
            c.stroke()
    else:
        circ(c, ex - 36, hy + 34, 11, "#F28482", 0.65)
        circ(c, ex + 36, hy + 34, 11, "#F28482", 0.65)
    src(c, "#7A3E2B")
    c.set_line_width(5)
    if mood == "sad":
        c.arc(ex, hy + 46, 12, math.pi * 1.2, math.pi * 1.8)
        c.stroke()
    elif mood in ("open", "laugh"):
        c.arc(ex, hy + 30, 14, 0, math.pi)
        c.close_path()
        c.fill()
    else:
        c.arc(ex, hy + 28, 12, 0.15 * math.pi, 0.85 * math.pi)
        c.stroke()
    c.restore()
    return [(x + px * s, feet - lift * s + py * s) for px, py in hands]


# ------------------------------------------------------------------ background
def park(kind="day"):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    rnd = random.Random(4)
    if kind == "morning":
        sky = [(0, "#FFB4A2"), (0.5, "#FFD6A5"), (1, "#FFF1C1")]
        sun = (230, 640, "#FFF4C2")
    else:
        sky = [(0, "#5BC0EB"), (0.6, "#9BE0F5"), (1, "#D8F3FF")]
        sun = (860, 300, "#FFF4B0")
    g = cairo.LinearGradient(0, 0, 0, HIGH)
    for o, col in sky:
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    rg = cairo.RadialGradient(sun[0], sun[1], 40, sun[0], sun[1], 420)
    rg.add_color_stop_rgba(0, *hx(sun[2], 0.9))
    rg.add_color_stop_rgba(1, *hx(sun[2], 0))
    c.set_source(rg)
    c.paint()
    circ(c, sun[0], sun[1], 90, sun[2])
    for cx, cy, sc in ((220, 260, 1.0), (700, 480, 0.8)):
        for dx, dy, r in ((0, 0, 50), (50, -20, 62), (105, 5, 46), (50, 22, 46)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.9)
    hills = ["#9ED27F", "#86C46B"] if kind == "day" else ["#B9C98A", "#9DB877"]
    for i, col in enumerate(hills):
        y0 = 980 + i * 80
        c.move_to(0, HIGH)
        c.line_to(0, y0)
        c.curve_to(300, y0 - 120 + i * 40, 650, y0 + 70, W, y0 - 80)
        c.line_to(W, HIGH)
        c.close_path()
        src(c, col)
        c.fill()
    # trees
    leaves = ["#5DB443", "#6FBF4F", "#4E9F3D"]
    R.tree(c, 110, HIGH - 30, 300, leaves, rnd)
    R.tree(c, 1000, HIGH - 60, 260, leaves[::-1], rnd)
    # fence
    src(c, "#FFFFFF", 0.9)
    for x in range(0, W, 70):
        rr(c, x, 1110, 18, 120, 6)
    c.rectangle(0, 1140, W, 12)
    c.rectangle(0, 1190, W, 12)
    c.fill()
    # back lawn
    src(c, "#7CCB5B")
    c.rectangle(0, 1220, W, LOW - 1220)
    c.fill()
    # pond on the upper level
    c.save()
    c.translate(850, 1222)
    c.scale(1, 0.17)
    c.arc(0, 0, 250, 0, 2 * math.pi)
    c.restore()
    src(c, "#4FA3D9")
    c.fill()
    c.save()
    c.translate(850, 1222)
    c.scale(1, 0.12)
    c.arc(-30, -40, 190, 0, 2 * math.pi)
    c.restore()
    src(c, "#7CC4EE")
    c.fill()
    # cattails
    for x in (630, 1050, 1075):
        src(c, "#3E8E41")
        c.set_line_width(6)
        c.move_to(x, HIGH - 10)
        c.line_to(x + 4, HIGH - 120)
        c.stroke()
        src(c, "#7A4E2D")
        rr(c, x - 4, HIGH - 125, 16, 44, 8)
        c.fill()
    # upper grass top (x > CURB)
    src(c, "#6DB05A")
    c.rectangle(CURB, HIGH - 6, W - CURB, 14)
    c.fill()
    # lower path (left)
    src(c, "#E8D3A9")
    c.rectangle(0, LOW - 40, CURB, 40)
    c.fill()
    # curb block face
    src(c, "#B8B8B0")
    c.rectangle(CURB, HIGH + 6, W - CURB, LOW - HIGH - 6)
    c.fill()
    src(c, "#9A9A92")
    c.set_line_width(4)
    for x in range(CURB + 110, W, 120):
        c.move_to(x, HIGH + 6)
        c.line_to(x, LOW)
    c.stroke()
    src(c, "#D0D0C8")
    c.rectangle(CURB, HIGH + 6, W - CURB, 8)
    c.rectangle(CURB, HIGH + 6, 8, LOW - HIGH - 6)
    c.fill()
    # foreground lawn
    g = cairo.LinearGradient(0, LOW, 0, H)
    g.add_color_stop_rgba(0, *hx("#7CCB5B"))
    g.add_color_stop_rgba(1, *hx("#5DB443"))
    c.set_source(g)
    c.rectangle(0, LOW, W, H - LOW)
    c.fill()
    src(c, "#4E9F3D", 0.8)
    c.set_line_width(5)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(60):
        x = rnd.uniform(0, W)
        y = rnd.uniform(LOW + 60, H)
        for dx in (-10, 0, 10):
            c.move_to(x, y)
            c.line_to(x + dx * 1.5, y - 22)
        c.stroke()
    for i in range(14):
        x, y = rnd.uniform(0, W), rnd.uniform(LOW + 80, H)
        for k in range(5):
            a = k * 2 * math.pi / 5
            circ(c, x + math.cos(a) * 9, y + math.sin(a) * 9, 7, "#FFFFFF")
        circ(c, x, y, 6, "#FFD166")
    return s


# ------------------------------------------------------------------ ducks
def duckling(c, x, y, t, s=1.0, face=1, ph=0.0, hop=0.0, quack=False):
    wob = math.sin(t * 10 + ph) * 0.08
    c.save()
    c.translate(x, y - hop)
    c.rotate(wob)
    c.scale(s * face, s)
    # feet
    src(c, "#F4A261")
    for dx in (-10, 10):
        rr(c, dx - 9, -8, 20, 8, 4)
    c.fill()
    # body
    c.save()
    c.translate(0, -34)
    c.scale(1.25, 1)
    c.arc(0, 0, 28, 0, 2 * math.pi)
    c.restore()
    src(c, "#FFD93D")
    c.fill()
    # tail
    c.move_to(-30, -42); c.line_to(-46, -56); c.line_to(-30, -30); c.close_path()
    c.fill()
    # wing
    c.save()
    c.translate(-4, -34)
    c.rotate(0.3 + math.sin(t * 12 + ph) * (0.15 if hop else 0.03))
    c.scale(1.4, 0.8)
    c.arc(0, 0, 14, 0, 2 * math.pi)
    c.restore()
    src(c, "#F6C42C")
    c.fill()
    # head
    circ(c, 22, -70, 22, "#FFD93D")
    circ(c, 30, -74, 4.5, "#2B2D42")
    circ(c, 31.5, -75.5, 1.6, "#FFFFFF")
    circ(c, 20, -62, 5, "#F28482", 0.6)
    src(c, "#F4A261")
    if quack:
        c.move_to(40, -72); c.line_to(58, -78); c.line_to(42, -68); c.close_path(); c.fill()
        c.move_to(40, -66); c.line_to(56, -60); c.line_to(42, -62); c.close_path(); c.fill()
    else:
        c.move_to(40, -72); c.line_to(58, -68); c.line_to(40, -62); c.close_path(); c.fill()
    c.restore()


def mama(c, x, y, t, s=1.0, face=-1, quack=False):
    c.save()
    c.translate(x, y + math.sin(t * 3) * 2)
    c.scale(s * face, s)
    src(c, "#F4A261")
    for dx in (-16, 16):
        rr(c, dx - 14, -10, 30, 10, 5)
    c.fill()
    c.save()
    c.translate(0, -62)
    c.scale(1.55, 1)
    c.arc(0, 0, 52, 0, 2 * math.pi)
    c.restore()
    src(c, "#A47148")
    c.fill()
    c.move_to(-70, -80); c.line_to(-108, -104); c.line_to(-74, -48); c.close_path()
    c.fill()
    # chest
    c.save()
    c.translate(40, -60)
    c.scale(0.8, 1)
    c.arc(0, 0, 40, -0.5 * math.pi, 0.5 * math.pi)
    c.restore()
    src(c, "#C89B6D")
    c.fill()
    # wing
    c.save()
    c.translate(-14, -66)
    c.rotate(0.2)
    c.scale(1.6, 0.8)
    c.arc(0, 0, 34, 0, 2 * math.pi)
    c.restore()
    src(c, "#7F5539")
    c.fill()
    src(c, "#3A6EA5")
    rr(c, -44, -60, 40, 12, 6)
    c.fill()
    # neck + head
    src(c, "#A47148")
    rr(c, 38, -140, 36, 80, 18)
    c.fill()
    circ(c, 60, -144, 36, "#A47148")
    src(c, "#5C3D24")
    c.set_line_width(5)
    c.move_to(46, -150); c.line_to(92, -150)
    c.stroke()
    circ(c, 70, -156, 6.5, "#2B2D42")
    circ(c, 72, -158, 2.2, "#FFFFFF")
    src(c, "#F4A261")
    if quack:
        c.move_to(88, -146); c.line_to(122, -156); c.line_to(90, -136); c.close_path(); c.fill()
        c.move_to(88, -134); c.line_to(118, -122); c.line_to(90, -128); c.close_path(); c.fill()
    else:
        rr(c, 84, -148, 36, 16, 8)
        c.fill()
    c.restore()


def plank(c, x0, y0, x1, y1):
    ang = math.atan2(y1 - y0, x1 - x0)
    L = math.hypot(x1 - x0, y1 - y0)
    c.save()
    c.translate(x0, y0)
    c.rotate(ang)
    src(c, "#A0522D")
    rr(c, -10, -22, L + 20, 24, 6)
    c.fill()
    src(c, "#C47A45")
    rr(c, -10, -22, L + 20, 9, 5)
    c.fill()
    src(c, "#6E3A1F")
    c.set_line_width(4)
    for k in range(1, 6):
        c.move_to(k * L / 6, -20)
        c.line_to(k * L / 6, -1)
    c.stroke()
    c.restore()


RAMP = (420, LOW, 660, HIGH)
RAMP_LEN = math.hypot(RAMP[2] - RAMP[0], RAMP[1] - RAMP[3])


def along(d):
    """position along: lower path -> ramp -> upper level"""
    if d < 0:
        return RAMP[0] + d, LOW
    if d < RAMP_LEN:
        u = d / RAMP_LEN
        return lerp(RAMP[0], RAMP[2], u), lerp(RAMP[1], RAMP[3], u) - 6
    return RAMP[2] + (d - RAMP_LEN), HIGH


BABY_X = [230, 300, 370, 440, 520]
BABY_S = [1.0, 1.0, 1.0, 1.0, 0.8]   # the last one is the tiny one


def hearts_up(c, t, y0=1300, seed=5, n=9, x0=140, x1=940):
    r = random.Random(seed)
    for i in range(n):
        st = r.uniform(0, 2.5)
        xx = r.uniform(x0, x1)
        sz = r.uniform(40, 70)
        col = r.choice(["#E63946", "#FF6B8B", "#FF8FA3"])
        if t > st:
            u = t - st
            y = y0 - u * 260
            if y > -100:
                heart(c, xx + math.sin(u * 3 + i) * 30, y, sz, col, max(0, min(1, 1 - u / 4)))


def notes(c, x, y, t, seed=1):
    r = random.Random(seed)
    for i in range(3):
        st = i * 0.6 + r.uniform(0, 0.3)
        u = (t - st) % 1.8
        a = max(0, 1 - u / 1.8)
        nx, ny = x + u * 40 + i * 10, y - u * 90
        circ(c, nx, ny, 9, "#2B2D42", a)
        src(c, "#2B2D42", a)
        c.set_line_width(4)
        c.move_to(nx + 8, ny)
        c.line_to(nx + 8, ny - 34)
        c.line_to(nx + 22, ny - 26)
        c.stroke()


# ------------------------------------------------------------------ scenes
BG = None
BG_M = None


def bg(c, b=None):
    c.set_source_surface(b or BG, 0, 0)
    c.paint()


def s1(c, t):
    c.save()
    z = lerp(1.45, 1.55, ease(t / 4.0))
    camera(c, 560, 1180, z)
    bg(c)
    mama(c, 760, HIGH, t, 0.9, face=-1, quack=(t % 1.2) < 0.4)
    for i, (bx, bs) in enumerate(zip(BABY_X, BABY_S)):
        duckling(c, bx + math.sin(t * 2 + i) * 6, LOW, t, bs, 1, i)
    c.restore()
    overlay(c, t, CAP[0], LAB[0], (800, 560), (790, 620, 760, 800), cap_y=CAPY)


def s2(c, t):
    c.save()
    z = lerp(2.1, 2.25, ease(t / 4.5))
    camera(c, 520, 1210, z)
    bg(c)
    mama(c, 760, HIGH, t, 0.9, face=-1, quack=(t % 1.0) < 0.35)
    for i, (bx, bs) in enumerate(zip(BABY_X, BABY_S)):
        x = bx + 45
        hop = 0
        if i == 4:
            x = 560
            hop = abs(math.sin(t * 3.2)) * 48
        elif i == 3:
            x = 480
            hop = abs(math.sin(t * 3.2 + 1.4)) * 38
        duckling(c, x, LOW, t, bs, 1, i, hop=hop)
    c.restore()
    overlay(c, t, CAP[1], LAB[1], (870, 1420), (850, 1370, 790, 1210), cap_y=CAPY)


def s3(c, t):
    c.save()
    z = lerp(1.2, 1.3, ease(t / 4.0))
    camera(c, 420, 1120, z)
    bg(c)
    mama(c, 760, HIGH, t, 0.9, face=-1)
    for i, (bx, bs) in enumerate(zip(BABY_X, BABY_S)):
        duckling(c, bx + 80, LOW, t, bs, 1 if i > 1 else -1, i,
                 hop=abs(math.sin(t * 3 + i)) * 20 if i == 4 else 0)
    walk_end = 2.2
    sx = lerp(-120, 200, ease(t / walk_end))
    kid(c, sx, LOW + 20, t, SAM, walk=t < walk_end, face=1, mood="happy" if t < walk_end else "open", s=1.15)
    c.restore()
    overlay(c, t, CAP[2], LAB[2], (250, 470), (250, 530, 250, 690), cap_y=CAPY)


def s4(c, t):
    c.save()
    z = lerp(1.25, 1.32, ease(t / 4.5))
    camera(c, 470, 1130, z)
    bg(c)
    mama(c, 800, HIGH, t, 0.9, face=-1)
    for i, (bx, bs) in enumerate(zip(BABY_X, BABY_S)):
        duckling(c, bx - 120 + (60 if i > 2 else 0), LOW, t, bs, 1, i)
    walk_end = 1.8
    sx = lerp(80, 300, ease(t / walk_end))
    put_t = ease((t - 1.9) / 0.9)
    if t < 1.9:
        hands = kid(c, sx, LOW + 20, t, SAM, walk=t < walk_end, face=1, pose="hold", s=1.15)
    else:
        hands = kid(c, sx, LOW + 20, t, SAM, face=1, pose="hold" if t < 2.8 else "cheer",
                    mood="open" if t < 2.8 else "laugh", s=1.15)
    hx_ = (hands[0][0] + hands[1][0]) / 2
    hy_ = hands[0][1]
    if t < 2.8 or put_t < 1:
        x0 = lerp(hx_ - 110, RAMP[0], put_t)
        y0 = lerp(hy_ + 10, RAMP[1], put_t)
        x1 = lerp(hx_ + 130, RAMP[2], put_t)
        y1 = lerp(hy_ + 10, RAMP[3], put_t)
        plank(c, x0, y0, x1, y1)
    else:
        plank(c, *RAMP)
    if t > 2.8:
        r = random.Random(2)
        u = t - 2.8
        for i in range(8):
            a = r.uniform(0, 2 * math.pi)
            circ(c, 650 + math.cos(a) * u * 120, HIGH - 10 + math.sin(a) * u * 60, 6, "#FFE135", max(0, 1 - u))
    c.restore()
    overlay(c, t, CAP[3], cap_y=CAPY)


def s5(c, t):
    c.save()
    z = lerp(1.55, 1.65, ease(t / 4.5))
    camera(c, 560, 1200, z)
    bg(c)
    mama(c, 880, HIGH, t, 0.9, face=-1, quack=(t % 1.0) < 0.3)
    plank(c, *RAMP)
    kid(c, 330, LOW + 20, t, SAM, face=1, pose="cheer", mood="laugh", s=1.15)
    for i, bs in enumerate(BABY_S):
        d = t * 115 - i * 78 + 20
        d = min(d, RAMP_LEN + 150 - i * 0)
        x, y = along(d)
        x = min(x, 800 - (4 - i) * 0)
        duckling(c, x, y, t, bs, 1, i)
    c.restore()
    # label on the tiny one
    if t > 0.7:
        a = min(1, (t - 0.7) / 0.2)
        put(c, LAB[4], 470, 640, 0.8 + 0.2 * back_out((t - 0.7) / 0.3), a)
        d = t * 115 - 4 * 78 + 20
        x, y = along(d)
        zz = lerp(1.55, 1.65, ease(t / 4.5))
        sxp = (x - 560) * zz + W / 2
        syp = (y - 90 - 1200) * zz + H / 2
        arrow(c, 470, 700, sxp, syp - 20, a=a)
    overlay(c, t, CAP[4], cap_y=CAPY)


def swim(c, x, wl, t, draw):
    c.save()
    c.rectangle(x - 200, 0, 400, wl)
    c.clip()
    draw()
    c.restore()
    src(c, "#FFFFFF", 0.7)
    c.set_line_width(4)
    for k in (0, 1):
        r = 30 + ((t * 25 + k * 20) % 40)
        c.save()
        c.translate(x, wl)
        c.scale(1, 0.18)
        c.arc(0, 0, r, 0, 2 * math.pi)
        c.restore()
        c.stroke()


def s6(c, t):
    c.save()
    z = lerp(1.45, 1.55, ease(t / 4.5))
    camera(c, 680, 1170, z)
    bg(c)
    plank(c, *RAMP)
    wl = 1236
    mx = 860 + t * 16
    swim(c, mx, wl, t, lambda: mama(c, mx, wl + 40, t, 0.75, face=1))
    for i, bs in enumerate(BABY_S):
        bx = mx - 92 - i * 44
        yy = wl + (i % 2) * 5
        swim(c, bx, yy, t, lambda bx=bx, bs=bs, i=i, yy=yy: duckling(c, bx, yy + 24, t, bs * 0.85, 1, i))
    kid(c, 470, LOW + 20, t, SAM, face=1, pose="wave", mood="laugh", s=1.15)
    c.restore()
    hearts_up(c, t, 1250, 6, 8, 450, 1000)
    overlay(c, t, CAP[5], LAB[5], (330, 400), (320, 460, 250, 590), cap_y=CAPY)


def s7(c, t):
    c.save()
    z = lerp(1.2, 1.28, ease(t / 5.5))
    camera(c, 520, 1130, z)
    bg(c, BG_M)
    plank(c, *RAMP)
    mama(c, 820, HIGH, t, 0.9, face=-1, quack=(t % 1.1) < 0.35)
    for i, bs in enumerate(BABY_S):
        bx = 680 + i * 30 if False else 640 + i * 0
    xs = [520, 580, 640, 700, 470]
    ys = [None, None, None, None, None]
    for i, bs in enumerate(BABY_S):
        x = xs[i]
        y = along(x - RAMP[0])[1] if x < RAMP[2] else HIGH
        if i == 4:
            x, y = along(40)
        duckling(c, x, y, t, bs, -1, i, hop=abs(math.sin(t * 4 + i)) * 14, quack=(t * 2 + i) % 1.5 < 0.4)
    kid(c, 260, LOW + 20, t, SAM, face=1, pose="cheer" if t > 1.2 else "wave", mood="laugh",
        s=1.15, walk=False)
    c.restore()
    notes(c, 900, 900, t, 1)
    if t > 2.2:
        hearts_up(c, t - 2.2, 1250, 8, 7)
    overlay(c, t, CAP[6], LAB[6], (700, 560), (680, 620, 620, 1050), cap_y=CAPY)


CAP = [
    caption_img([("MAMA DUCK WAS", WHT), ("TAKING HER", WHT), ("BABIES HOME*", YEL)]),
    caption_img([("BUT THE CURB WAS", WHT), ("TOO HIGH*", YEL)], size=78),
    caption_img([("THEN A BOY", WHT), ("WALKING BY", WHT), ("STOPPED*", YEL)]),
    caption_img([("HE FOUND AN OLD", WHT), ("BOARD FOR A RAMP*", YEL)], size=76),
    caption_img([("ONE BY ONE", WHT), ("THEY WADDLED UP*", YEL)], size=78),
    caption_img([("THEY MADE IT", WHT), ("HOME SAFE*", YEL)]),
    caption_img([("NOW THEY GREET", WHT), ("HIM EVERY MORNING*", YEL)], size=74),
]
LAB = [label_img("*mama duck*"), label_img("*too tall*"), label_img("*sam, 8*"), None,
       label_img("*the tiny one*"), label_img("*so proud*"), label_img("*good morning!*")]

SCENES = [("d1", 4.0, s1), ("d2", 4.5, s2), ("d3", 4.0, s3), ("d4", 4.5, s4), ("d5", 4.5, s5),
          ("d6", 4.5, s6), ("d7", 5.5, s7)]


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
    BG = park("day")
    BG_M = park("morning")
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
    if mode == "mux":
        mux()
        sys.exit()
    if mode == "at":  # python3 script.py at <scene> <time>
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
