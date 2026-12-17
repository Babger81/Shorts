"""Story: he secretly watered her garden every day.
Usage: python3 secret-garden-helper.py stills | render | mux
"""
import sys, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_garden")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-secretly-watered-her-garden"
GY = 1180  # base of houses
FENCE_Y = GY + 40


def mixc(a, b, k):
    a, b = hx(a), hx(b)
    return "#%02x%02x%02x" % tuple(int(255 * lerp(a[i], b[i], k)) for i in range(3))


# ------------------------------------------------------------------ background
def yard_bg(kind="day"):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    if kind == "dawn":
        sky = [(0, "#7B6CC4"), (0.5, "#F2A1A8"), (1, "#FFD6A5")]
        sun = (200, 880, "#FFE3A3")
    else:
        sky = [(0, "#62C3F0"), (0.7, "#B5E8FF"), (1, "#E8F8FF")]
        sun = (870, 300, "#FFF4B0")
    g = cairo.LinearGradient(0, 0, 0, GY)
    for o, col in sky:
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    rg = cairo.RadialGradient(sun[0], sun[1], 30, sun[0], sun[1], 400)
    rg.add_color_stop_rgba(0, *hx(sun[2], 0.9))
    rg.add_color_stop_rgba(1, *hx(sun[2], 0))
    c.set_source(rg)
    c.paint()
    circ(c, sun[0], sun[1], 85, sun[2])
    # clouds
    for cx, cy, sc in ((300, 330, 1.0), (760, 520, 0.8)):
        for dx, dy, r in ((0, 0, 55), (55, -20, 65), (110, 5, 50), (55, 22, 50)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.85 if kind == "day" else 0.5)
    # left house (Leo's) - blue
    house(c, 30, 410, 430, "#8ECAE6", "#5A7D9A", kind)
    # right house (Mrs. Rose) - peach
    house(c, 560, 490, 470, "#F7C59F", "#B5654A", kind)
    # lawn
    g = cairo.LinearGradient(0, GY, 0, H)
    g.add_color_stop_rgba(0, *hx("#8BCF6A" if kind == "day" else "#79B98A"))
    g.add_color_stop_rgba(1, *hx("#5FAF48" if kind == "day" else "#4F8F66"))
    c.rectangle(0, GY, W, H)
    c.set_source(g)
    c.fill()
    # path to Mrs Rose's door
    src(c, "#E9D8B8")
    c.move_to(760, GY)
    c.line_to(860, GY)
    c.line_to(950, H)
    c.line_to(700, H)
    c.close_path()
    c.fill()
    # grass tufts
    rnd = random.Random(3)
    for i in range(60):
        x = rnd.uniform(0, W)
        y = rnd.uniform(GY + 250, H)
        src(c, "#4E9A3A", 0.7)
        c.set_line_width(5)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx in (-10, 0, 10):
            c.move_to(x, y)
            c.line_to(x + dx * 1.5, y - 22)
        c.stroke()
    return s


def house(c, x, w, h, wall, roof, kind):
    top = GY - h
    src(c, wall)
    c.rectangle(x, top, w, h)
    c.fill()
    src(c, roof)
    c.move_to(x - 30, top)
    c.line_to(x + w / 2, top - 170)
    c.line_to(x + w + 30, top)
    c.close_path()
    c.fill()
    lit = "#FFE8A3" if kind == "dawn" else "#DFF4FF"
    for wx in (x + 50, x + w - 150):
        src(c, "#FFFFFF")
        rr(c, wx - 8, top + 72, 116, 126, 10)
        c.fill()
        src(c, lit)
        rr(c, wx, top + 80, 100, 110, 6)
        c.fill()
        src(c, "#FFFFFF")
        c.rectangle(wx + 46, top + 80, 8, 110)
        c.rectangle(wx, top + 131, 100, 8)
        c.fill()
    # door
    src(c, "#7A4E33")
    rr(c, x + w / 2 - 60, GY - 210, 120, 210, 14)
    c.fill()
    circ(c, x + w / 2 + 35, GY - 105, 9, "#FFD166")


def fence(c, x0, x1, y, alpha=1.0):
    src(c, "#FFFFFF", alpha)
    c.rectangle(x0, y - 100, x1 - x0, 18)
    c.rectangle(x0, y - 45, x1 - x0, 18)
    c.fill()
    x = x0
    while x < x1:
        c.move_to(x, y)
        c.line_to(x, y - 140)
        c.line_to(x + 20, y - 165)
        c.line_to(x + 40, y - 140)
        c.line_to(x + 40, y)
        c.close_path()
        src(c, "#FFFFFF", alpha)
        c.fill_preserve()
        src(c, "#C9C2B8", alpha)
        c.set_line_width(3)
        c.stroke()
        x += 62


# ------------------------------------------------------------------ props
FL_COLS = ["#FF6B8B", "#FFB703", "#B388EB", "#FF8C42", "#F72585"]


def flower(c, x, base, h, col, bloom, t, i=0):
    """bloom 0 = wilted (drooping, brown), 1 = fresh."""
    sway = math.sin(t * 2 + i) * 0.04 * bloom
    droop = (1 - bloom)
    stem = mixc("#8A7A4A", "#3E9B3E", bloom)
    pet = mixc("#A68A6D", col, bloom)
    # stem as curve, tip bends sideways/down when wilted
    tipx = x + droop * 70 + sway * h
    tipy = base - h * (1 - 0.45 * droop)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, stem)
    c.set_line_width(10)
    c.move_to(x, base)
    c.curve_to(x, base - h * 0.6, x + droop * 30, tipy - 30 * droop, tipx, tipy)
    c.stroke()
    # leaves
    for sd, fy in ((-1, 0.3), (1, 0.45)):
        c.save()
        c.translate(x + sd * 4, base - h * fy)
        c.rotate(sd * (0.9 + droop * 0.8))
        c.scale(1, 0.45)
        circ(c, sd * 24, 0, 26, stem)
        c.restore()
    # head
    c.save()
    c.translate(tipx, tipy)
    c.rotate(droop * 1.6 + sway)
    s = lerp(0.6, 1.0, bloom)
    c.scale(s, s)
    for k in range(6):
        a = k * math.pi / 3 + t * 0.2 * bloom
        c.save()
        c.rotate(a)
        c.translate(0, -26)
        c.scale(0.7, 1)
        circ(c, 0, 0, 22, pet)
        c.restore()
    circ(c, 0, 0, 16, mixc("#6B5B3E", "#FFD166", bloom))
    c.restore()


def flower_bed(c, x0, x1, base, bloom, t, n=6, hmin=140, hmax=200):
    r = random.Random(12)
    src(c, "#7A5230")
    rr(c, x0 - 30, base - 30, x1 - x0 + 60, 70, 30)
    c.fill()
    for i in range(n):
        x = lerp(x0, x1, i / (n - 1))
        h = r.uniform(hmin, hmax)
        b = max(0, min(1, bloom * 1.4 - (i % 3) * 0.2)) if 0 < bloom < 1 else bloom
        flower(c, x, base - 10, h, FL_COLS[i % len(FL_COLS)], b, t, i)


def watering_can(c, x, y, tilt, t, pouring=False):
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    src(c, "#2A9D8F")
    rr(c, -45, -40, 90, 80, 16)
    c.fill()
    # spout
    c.move_to(40, 10)
    c.line_to(110, -40)
    c.line_to(118, -30)
    c.line_to(45, 28)
    c.close_path()
    c.fill()
    rr(c, 104, -52, 26, 30, 8)
    c.fill()
    # handle
    c.set_line_width(12)
    c.arc(-10, -40, 34, math.pi, 2 * math.pi)
    c.stroke()
    src(c, "#FFFFFF", 0.35)
    rr(c, -35, -28, 18, 50, 9)
    c.fill()
    c.restore()
    if pouring:
        sx = x + math.cos(tilt) * 118 - math.sin(tilt) * -37
        sy = y + math.sin(tilt) * 118 + math.cos(tilt) * -37
        for k in range(10):
            u = ((t * 2.2 + k / 10) % 1)
            for j in (-1, 0, 1):
                dx = sx + 50 * u + j * 10
                dy = sy + 280 * u * u + 30 * u
                circ(c, dx, dy, 6, "#7FD1F5", 0.85 * (1 - u * 0.5))


def sparkle(c, x, y, s, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.move_to(0, -1)
    for k in range(4):
        ang = k * math.pi / 2
        c.line_to(math.cos(ang + math.pi / 4) * 0.25, math.sin(ang + math.pi / 4) * 0.25 - 0)
        c.line_to(math.cos(ang + math.pi / 2), math.sin(ang + math.pi / 2))
    c.close_path()
    c.restore()
    src(c, "#FFFFFF", a)
    c.fill()


# ------------------------------------------------------------------ characters
LEO = dict(skin="#D9A066", hair="#2B1B12", top="#4CC9F0", bottom="#33507A")


def kid(c, x, feet, t, look, pose="stand", walk=False, face=0):
    ph = t * 9
    lift = 0
    if pose == "jump":
        lift = abs(math.sin(t * 6)) * 34
    elif walk:
        lift = abs(math.sin(ph)) * 12
    y = feet - lift
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, sd in enumerate((-1, 1)):
        sw = math.sin(ph + i * math.pi) * 20 if walk else 0
        src(c, look["skin"])
        c.set_line_width(20)
        c.move_to(x + sd * 20, y - 95)
        c.line_to(x + sd * 20 + sw, y - 14)
        c.stroke()
        src(c, "#2B2D42")
        rr(c, x + sd * 20 + sw - 22, y - 22, 44, 24, 11)
        c.fill()
    src(c, look["bottom"])
    rr(c, x - 48, y - 125, 96, 60, 14)
    c.fill()
    src(c, look["top"])
    rr(c, x - 50, y - 215, 100, 100, 26)
    c.fill()
    src(c, look["skin"])
    c.set_line_width(18)
    hand = None
    if pose in ("cheer", "jump"):
        for sd in (-1, 1):
            c.move_to(x + sd * 40, y - 200)
            c.line_to(x + sd * 78, y - 285 + math.sin(t * 7 + sd) * 10)
            c.stroke()
    elif pose == "can":
        c.move_to(x - 40, y - 200)
        c.line_to(x - 56, y - 120)
        c.stroke()
        c.move_to(x + 40, y - 200)
        c.line_to(x + 85, y - 150)
        c.stroke()
        hand = (x + 95, y - 150)
    elif pose == "hold":
        for sd in (-1, 1):
            c.move_to(x + sd * 40, y - 200)
            c.line_to(x + sd * 25 + 20, y - 145)
            c.stroke()
        hand = (x + 20, y - 150)
    elif pose == "wave":
        c.move_to(x - 40, y - 200)
        c.line_to(x - 56, y - 120)
        c.stroke()
        c.move_to(x + 40, y - 200)
        c.line_to(x + 85 + math.sin(t * 9) * 18, y - 290)
        c.stroke()
    else:
        for sd in (-1, 1):
            c.move_to(x + sd * 40, y - 200)
            c.line_to(x + sd * 56, y - 120)
            c.stroke()
    hy = y - 282
    circ(c, x, hy, 58, look["skin"])
    src(c, look["hair"])
    c.arc(x, hy - 6, 60, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    for bx in (-34, -11, 11, 34):
        circ(c, x + bx, hy - 14, 16, look["hair"])
    ex = face * 8
    for sd in (-1, 1):
        circ(c, x + ex + sd * 22, hy + 14, 9, "#2B2D42")
        circ(c, x + ex + sd * 22 + 3, hy + 10, 3, "#FFFFFF")
    circ(c, x + ex - 36, hy + 34, 10, "#F28482", 0.55)
    circ(c, x + ex + 36, hy + 34, 10, "#F28482", 0.55)
    src(c, "#7A3E2B")
    if pose in ("cheer", "jump"):
        c.arc(x + ex, hy + 30, 14, 0, math.pi)
        c.close_path()
        c.fill()
    else:
        c.set_line_width(5)
        c.arc(x + ex, hy + 28, 12, 0.15 * math.pi, 0.85 * math.pi)
        c.stroke()
    return hand


def grandma(c, x, feet, t, mood="sad", cane=True, face=0, hold=None):
    bob = math.sin(t * 2) * 3
    y = feet
    sad = mood == "sad"
    skin = "#F3C9A6"
    # legs / shoes under skirt
    for sd in (-1, 1):
        src(c, skin)
        rr(c, x + sd * 26 - 12, y - 70, 24, 60, 10)
        c.fill()
        src(c, "#5C3A2E")
        rr(c, x + sd * 26 - 24, y - 22, 48, 24, 11)
        c.fill()
    # skirt
    src(c, "#7D5BA6")
    c.move_to(x - 60, y - 200)
    c.line_to(x + 60, y - 200)
    c.line_to(x + 85, y - 62)
    c.curve_to(x + 30, y - 52, x - 30, y - 52, x - 85, y - 62)
    c.close_path()
    c.fill()
    # cardigan
    src(c, "#F28CA8")
    rr(c, x - 70, y - 330 + bob, 140, 160, 40)
    c.fill()
    src(c, "#FFF3E6")
    c.move_to(x - 25, y - 326 + bob)
    c.line_to(x + 25, y - 326 + bob)
    c.line_to(x, y - 270 + bob)
    c.close_path()
    c.fill()
    for by in (-250, -215):
        circ(c, x, y + by + bob, 6, "#C2577A")
    # arms
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, "#F28CA8")
    c.set_line_width(30)
    if mood == "cry" or hold == "note":
        for sd in (-1, 1):
            c.move_to(x + sd * 58, y - 310 + bob)
            c.line_to(x + sd * 30, y - 240 + bob)
            c.stroke()
            circ(c, x + sd * 22, y - 236 + bob, 17, skin)
        if hold == "note":
            c.save()
            c.translate(x, y - 250 + bob)
            c.rotate(-0.06)
            src(c, "#FFFDF2")
            rr(c, -48, -34, 96, 68, 4)
            c.fill()
            heart(c, 0, 10, 20, "#E63946")
            c.restore()
    else:
        c.move_to(x - 58, y - 310 + bob)
        c.line_to(x - 75, y - 210 + bob)
        c.stroke()
        circ(c, x - 76, y - 200 + bob, 17, skin)
        c.move_to(x + 58, y - 310 + bob)
        c.line_to(x + 95, y - 215 + bob)
        c.stroke()
        circ(c, x + 100, y - 205 + bob, 17, skin)
    if cane and hold != "note":
        src(c, "#8B5A2B")
        c.set_line_width(12)
        c.move_to(x + 104, y - 205 + bob)
        c.line_to(x + 118, y - 4)
        c.stroke()
        c.arc(x + 88, y - 210 + bob, 18, math.pi * 1.0, math.pi * 2.0)
        c.stroke()
        circ(c, x + 100, y - 205 + bob, 17, skin)
    # head
    hy = y - 400 + bob + (6 if sad else 0)
    circ(c, x, hy - 72, 38, "#DADADA")  # bun
    circ(c, x, hy, 64, skin)
    src(c, "#E3E3E3")
    c.arc(x, hy - 8, 66, math.pi * 1.02, math.pi * 1.98)
    c.close_path()
    c.fill()
    for sd in (-1, 1):
        circ(c, x + sd * 56, hy - 4, 22, "#E3E3E3")
    ex = face * 8
    # glasses + eyes
    for sd in (-1, 1):
        exx = x + ex + sd * 25
        if sad:
            circ(c, exx, hy + 18, 6, "#2B2D42")
        else:
            src(c, "#2B2D42")
            c.set_line_width(5)
            c.arc(exx, hy + 22, 8, math.pi * 1.1, math.pi * 1.9)
            c.stroke()
        src(c, "#9C6B3F")
        c.set_line_width(5)
        c.arc(exx, hy + 18, 18, 0, 2 * math.pi)
        c.stroke()
    c.move_to(x + ex - 7, hy + 16)
    c.line_to(x + ex + 7, hy + 16)
    c.stroke()
    circ(c, x + ex, hy + 36, 7, "#E0A98A")
    src(c, "#9B3D3D")
    c.set_line_width(5)
    if sad:
        c.arc(x + ex, hy + 66, 13, math.pi * 1.2, math.pi * 1.8)
        c.stroke()
    else:
        c.arc(x + ex, hy + 42, 17, 0.1 * math.pi, 0.9 * math.pi)
        c.close_path()
        src(c, "#FFFFFF")
        c.fill_preserve()
        src(c, "#9B3D3D")
        c.stroke()
        circ(c, x + ex - 42, hy + 40, 12, "#F28482", 0.55)
        circ(c, x + ex + 42, hy + 40, 12, "#F28482", 0.55)
    if mood == "cry":
        for sd in (-1, 1):
            c.save()
            c.translate(x + ex + sd * 46, hy + 32 + (t * 40) % 34)
            c.scale(0.7, 1)
            circ(c, 0, 0, 8, "#8ECAE6")
            c.restore()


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


# ------------------------------------------------------------------ scenes
BG_DAY = yard_bg("day")
BG_DAWN = yard_bg("dawn")
GM_X, GM_F = 690, GY + 420
BED = (560, 1020, GY + 190)


def world(c, bg, t, bloom):
    c.set_source_surface(bg, 0, 0)
    c.paint()
    fence(c, -10, W + 10, FENCE_Y)


def s1(c, t):
    c.save()
    camera(c, 700, 1300, lerp(1.25, 1.35, ease(t / 4.5)))
    world(c, BG_DAY, t, 0)
    flower_bed(c, *BED, 0, t)
    grandma(c, 470, GY + 330, t, "sad", face=1)
    c.restore()
    overlay(c, t, CAP[0], LAB[0], (290, 560), (290, 615, 290, 710), cap_y=1570)


def s2(c, t):
    c.save()
    camera(c, 330, 1150, lerp(1.7, 1.8, ease(t / 4)))
    c.set_source_surface(BG_DAY, 0, 0)
    c.paint()
    peek = 30 + math.sin(t * 2) * 10
    kid(c, 330, FENCE_Y - 10 - peek, t, LEO, "stand", face=1)
    fence(c, -10, W + 10, FENCE_Y)
    c.restore()
    overlay(c, t, CAP[1], LAB[1], (300, 300), (330, 355, 440, 430), cap_y=1560)


def s3(c, t):
    c.save()
    camera(c, 620, 1300, 1.3)
    world(c, BG_DAWN, t, 0.2)
    flower_bed(c, *BED, lerp(0.1, 0.35, ease(t / 4.5)), t)
    kx = lerp(120, 470, ease(t / 2.0))
    pouring = t > 2.1
    hand = kid(c, kx, GY + 330, t, LEO, "can", walk=t < 2.0, face=1)
    watering_can(c, hand[0] + 10, hand[1] + 10, 0.55 if pouring else 0.05, t, pouring)
    c.restore()
    # dawn tint + stars
    overlay(c, t, CAP[2], None, cap_y=1560)


def s4(c, t):
    c.save()
    camera(c, 790, 1250, lerp(2.0, 2.15, ease(t / 4.5)))
    c.set_source_surface(BG_DAY, 0, 0)
    c.paint()
    fence(c, -10, W + 10, FENCE_Y)
    b = ease((t - 0.4) / 2.6)
    flower_bed(c, *BED, b, t)
    c.restore()
    r = random.Random(8)
    if b > 0.6:
        for i in range(10):
            x, y, ph = r.uniform(120, 960), r.uniform(500, 1300), r.uniform(0, 6)
            a = max(0, math.sin(t * 4 + ph))
            sparkle(c, x, y, 26 * a + 4, a)
    overlay(c, t, CAP[3], cap_y=1580)


NOTE = None
BLUR = None


def make_note():
    pw, ph = 720, 640
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, pw, ph)
    c = cairo.Context(s)
    src(c, "#FFF8DC")
    c.paint()
    src(c, "#BFD7EA")
    c.set_line_width(3)
    for y in range(120, ph, 80):
        c.move_to(30, y)
        c.line_to(pw - 30, y)
    c.stroke()
    img = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(R.HAND, 66)
    for i, (txt, col) in enumerate((("dear mrs. rose,", "#3A86FF"), ("your flowers", "#3A86FF"),
                                    ("missed you!", "#3A86FF"), ("- your secret", "#E63946"),
                                    ("  garden helper", "#E63946"))):
        d.text((50, 40 + i * 80), txt, font=f, fill=col)
    c.set_source_surface(pil_to_surface(img), 0, 0)
    c.paint()
    # crayon flower doodle
    flower(c, 600, 600, 150, "#FFB703", 1, 0, 0)
    return s


def s5(c, t):
    c.set_source_surface(BLUR, 0, 0)
    c.paint()
    src(c, "#000000", 0.3)
    c.paint()
    c.save()
    c.translate(W / 2, 860)
    c.rotate(-0.035 + math.sin(t * 1.3) * 0.01)
    sc = lerp(0.96, 1.05, ease(t / 4.5))
    c.scale(sc, sc)
    src(c, "#000000", 0.25)
    rr(c, -360 + 14, -320 + 18, 720, 640, 6)
    c.fill()
    c.set_source_surface(NOTE, -360, -320)
    c.paint()
    # tape
    src(c, "#FFFFFF", 0.6)
    c.save()
    c.translate(0, -320)
    c.rotate(0.05)
    c.rectangle(-80, -22, 160, 44)
    c.fill()
    c.restore()
    c.restore()
    overlay(c, t, CAP[4], LAB[4], (W / 2, 330), None, cap_y=1560)


def s6(c, t):
    c.save()
    camera(c, 560, 1180, lerp(1.5, 1.62, ease(t / 4.5)))
    world(c, BG_DAWN, t, 1)
    flower_bed(c, *BED, 1, t)
    grandma(c, 420, GY + 330, t, "cry", cane=False, face=1)
    hand = kid(c, 680, GY + 330, t, LEO, "can", face=-1)
    watering_can(c, hand[0] + 10, hand[1] + 10, 0.05, t)
    c.restore()
    falling_hearts(c, t)
    overlay(c, t, CAP[5], LAB[5], (780, 760), (770, 815, 735, 920), cap_y=1590)


def s7(c, t):
    c.save()
    camera(c, 560, 1300, lerp(1.2, 1.3, ease(t / 5)))
    world(c, BG_DAY, t, 1)
    flower_bed(c, *BED, 1, t)
    flower_bed(c, 80, 420, GY + 190, 1, t + 1, n=4)
    grandma(c, 470, GY + 350, t, "happy", face=1)
    hand = kid(c, 700, GY + 350, t, LEO, "can", face=-1)
    watering_can(c, hand[0] + 10, hand[1] + 10, 0.55, t, True)
    c.restore()
    if t > 2.6:
        k = back_out((t - 2.6) / 0.5)
        heart(c, W / 2, 600, 120 * k, "#E63946", 0.95)
    overlay(c, t, CAP[6], cap_y=1600)


CAP = [
    caption_img([("HER BACK HURT", WHT), ("TOO MUCH TO GARDEN*", YEL)], size=78),
    caption_img([("HER LITTLE NEIGHBOR", WHT), ("NOTICED*", YEL)], size=78),
    caption_img([("SO EVERY MORNING", WHT), ("HE SNUCK OVER*", YEL)]),
    caption_img([("AND HER FLOWERS", WHT), ("CAME BACK TO LIFE*", YEL)], size=78),
    caption_img([("THEN ONE DAY", WHT), ("SHE FOUND A NOTE*", YEL)]),
    caption_img([("SHE CAUGHT HER", WHT), ("SECRET HELPER*", YEL)]),
    caption_img([("NOW THEY GARDEN", WHT), ("TOGETHER*", YEL)]),
]
LAB = [label_img("*mrs. rose*"), label_img("*leo, 7*"), None, None, label_img("*taped to her fence*"),
       label_img("*leo*")]

SCENES = [("g1", 4.5, s1), ("g2", 4.0, s2), ("g3", 4.5, s3), ("g4", 4.0, s4), ("g5", 4.5, s5),
          ("g6", 4.5, s6), ("g7", 5.0, s7)]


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
    NOTE = make_note()
    buf = bytes(BG_DAY.get_data())
    im = Image.frombuffer("RGBA", (W, H), buf, "raw", "BGRA", 0, 1).convert("RGB")
    im = im.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    BLUR = pil_to_surface(im)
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
