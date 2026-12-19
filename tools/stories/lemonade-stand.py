"""Story: nobody came to her lemonade stand.
Usage: python3 lemonade-stand.py stills | render [scene..] | mux | at <scene> <t>
"""
import sys, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_lemon")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "nobody-came-to-her-lemonade-stand"
CAPY = 1650
YG = 1330  # sidewalk feet line


# ------------------------------------------------------------------ characters
def kid(c, x, feet, t, L, pose="stand", walk=False, face=0, mood="happy", s=1.0, ph0=0.0):
    ph = t * 9 + ph0
    lift = 0
    if pose == "jump":
        lift = abs(math.sin(t * 6 + ph0)) * 30
    elif walk:
        lift = abs(math.sin(ph)) * 12
    c.save()
    c.translate(x, feet - lift * s)
    c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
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
        src(c, "#E63946" if L.get("boy") else "#7B2CBF")
        c.rectangle(sd * 20 + sw - 24, -8, 48, 8)
        c.fill()
    src(c, L["shirt"])
    if L.get("boy"):
        rr(c, -56, -222, 112, 136, 36)
    else:  # dress-like tunic
        c.move_to(-46, -222)
        c.line_to(46, -222)
        c.line_to(70, -92)
        c.curve_to(30, -80, -30, -80, -70, -92)
        c.close_path()
    c.fill()
    src(c, L["stripe"])
    c.rectangle(-50, -170, 100, 16)
    c.fill()
    c.set_line_width(22)
    hands = []
    if pose in ("cheer", "jump"):
        for sd in (-1, 1):
            p = (sd * 80, -292 + math.sin(t * 7 + sd + ph0) * 10)
            src(c, L["shirt"]); c.move_to(sd * 44, -200); c.line_to(*p); c.stroke()
            hands.append(p)
    elif pose == "carry":  # both arms forward at chest
        for sd in (-1, 1):
            p = (face * 62 + sd * 34, -150)
            src(c, L["shirt"]); c.move_to(sd * 42, -200); c.line_to(*p); c.stroke()
            hands.append(p)
    elif pose == "reach":  # arms out toward face direction
        for sd in (-1, 1):
            p = (face * 96, -190 + sd * 26)
            src(c, L["shirt"]); c.move_to(sd * 30, -200); c.line_to(*p); c.stroke()
            hands.append(p)
    elif pose == "poster":
        for sd in (-1, 1):
            p = (sd * 62, -160)
            src(c, L["shirt"]); c.move_to(sd * 42, -200); c.line_to(*p); c.stroke()
            hands.append(p)
    elif pose == "leash":  # one arm forward-down holding leash
        src(c, L["shirt"])
        c.move_to(-face * 44, -200); c.line_to(-face * 58 + math.sin(ph) * 10, -116); c.stroke()
        p = (face * 86, -140)
        c.move_to(face * 44, -200); c.line_to(*p); c.stroke()
        hands += [(-face * 58, -112), p]
    else:
        for i, sd in enumerate((-1, 1)):
            sw = math.sin(ph + i * math.pi + math.pi) * 14 if walk else 0
            p = (sd * 58 + sw, -116)
            src(c, L["shirt"]); c.move_to(sd * 44, -200); c.line_to(*p); c.stroke()
            hands.append(p)
    if pose not in ("carry", "poster"):
        for p in hands:
            circ(c, p[0], p[1], 14, L["skin"])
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
    ex = face * 8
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
    if mood in ("sad", "worried"):
        src(c, L["hair"])
        c.set_line_width(6)
        for sd in (-1, 1):
            c.move_to(ex + sd * 12, hy - 6)
            c.line_to(ex + sd * 32, hy + 0)
            c.stroke()
    if mood == "sad":  # tear
        src(c, "#7CC4EE")
        c.move_to(ex + 24, hy + 26)
        c.curve_to(ex + 14, hy + 44, ex + 34, hy + 44, ex + 24, hy + 26)
        c.fill()
    else:
        circ(c, ex - 36, hy + 34, 11, "#F28482", 0.65)
        circ(c, ex + 36, hy + 34, 11, "#F28482", 0.65)
    src(c, "#7A3E2B")
    c.set_line_width(5)
    if mood in ("sad", "worried"):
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


def adult(c, x, feet, t, L, walk=False, face=0, mood="happy", s=1.0, pose="stand", ph0=0.0):
    ph = t * 8 + ph0
    lift = abs(math.sin(ph)) * 10 if walk else 0
    c.save()
    c.translate(x, feet - lift * s)
    c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, sd in enumerate((-1, 1)):
        sw = math.sin(ph + i * math.pi) * 26 if walk else 0
        src(c, L["pants"])
        c.set_line_width(30)
        c.move_to(sd * 24, -170)
        c.line_to(sd * 24 + sw, -18)
        c.stroke()
        src(c, L.get("shoes", "#3B2A20"))
        rr(c, sd * 24 + sw - 26 + face * 6, -30, 52, 30, 12)
        c.fill()
    src(c, L["shirt"])
    rr(c, -64, -360, 128, 205, 40)
    c.fill()
    if L.get("tie"):
        src(c, L["tie"])
        c.move_to(-10, -350); c.line_to(10, -350); c.line_to(14, -260); c.line_to(0, -244)
        c.line_to(-14, -260); c.close_path(); c.fill()
    c.set_line_width(24)
    hands = []
    if pose == "cup":  # one hand up holding a cup
        src(c, L["shirt"])
        c.move_to(-face * 50, -330); c.line_to(-face * 64, -200); c.stroke()
        p = (face * 70, -300)
        c.move_to(face * 50, -330); c.line_to(*p); c.stroke()
        hands = [(-face * 64, -196), p]
    else:
        for i, sd in enumerate((-1, 1)):
            sw = math.sin(ph + i * math.pi + math.pi) * 16 if walk else 0
            p = (sd * 66 + sw, -200)
            src(c, L["shirt"]); c.move_to(sd * 52, -330); c.line_to(*p); c.stroke()
            hands.append(p)
    for p in hands:
        circ(c, p[0], p[1], 15, L["skin"])
    hy = -430
    circ(c, -56, hy + 10, 13, L["skin"])
    circ(c, 56, hy + 10, 13, L["skin"])
    circ(c, 0, hy, 58, L["skin"])
    hair = L["hair"]
    style = L.get("style", "short")
    if style == "bald":
        for sd in (-1, 1):
            circ(c, sd * 52, hy - 10, 18, hair)
    else:
        src(c, hair)
        c.arc(0, hy - 8, 60, math.pi, 2 * math.pi)
        c.close_path()
        c.fill()
        for bx in (-30, 0, 30):
            circ(c, bx, hy - 20, 18, hair)
        if style == "bun":
            circ(c, 0, hy - 72, 26, hair)
        if style == "long":
            for sd in (-1, 1):
                rr(c, sd * 58 - 18, hy - 20, 36, 110, 18)
            c.fill()
    if L.get("glasses"):
        src(c, "#2B2D42")
        c.set_line_width(4)
        for sd in (-1, 1):
            c.arc(face * 8 + sd * 22, hy + 12, 16, 0, 2 * math.pi)
            c.stroke()
    ex = face * 8
    if mood == "laugh":
        src(c, "#2B2D42")
        c.set_line_width(6)
        for sd in (-1, 1):
            c.arc(ex + sd * 22, hy + 16, 9, math.pi * 1.1, math.pi * 1.9)
            c.stroke()
    else:
        for sd in (-1, 1):
            circ(c, ex + sd * 22, hy + 12, 8, "#2B2D42")
            circ(c, ex + sd * 22 + 3, hy + 9, 2.6, "#FFFFFF")
    circ(c, ex - 36, hy + 32, 11, "#F28482", 0.5)
    circ(c, ex + 36, hy + 32, 11, "#F28482", 0.5)
    if L.get("moustache"):
        src(c, hair)
        c.save(); c.translate(ex, hy + 34); c.scale(1, 0.45)
        c.arc(-12, 0, 14, 0, 2 * math.pi); c.arc(12, 0, 14, 0, 2 * math.pi)
        c.restore(); c.fill()
    src(c, "#7A3E2B")
    c.set_line_width(5)
    if mood in ("open", "laugh"):
        c.arc(ex, hy + 32, 13, 0, math.pi)
        c.close_path()
        c.fill()
    elif mood == "busy":
        c.move_to(ex - 10, hy + 38); c.line_to(ex + 10, hy + 38); c.stroke()
    else:
        c.arc(ex, hy + 28, 12, 0.15 * math.pi, 0.85 * math.pi)
        c.stroke()
    c.restore()
    return [(x + px * s, feet - lift * s + py * s) for px, py in hands]


ROSIE = dict(skin="#F6C89F", hair="#C8553D", shirt="#FFC300", stripe="#FFFFFF", pants="#2EC4B6",
             bow="#FF6B8B")
THEO = dict(skin="#F6C89F", hair="#8A3B26", shirt="#2EC4B6", stripe="#CBF3F0", pants="#3D405B",
            boy=True)
WALKER = dict(skin="#E0AC69", hair="#2B1B17", shirt="#5E60CE", pants="#2F3E46", tie="#FFB703")
QUEUE = [
    ("kid", dict(skin="#8D5524", hair="#1B1B1B", shirt="#E63946", stripe="#FFD6D9", pants="#335C67",
                 boy=True)),
    ("adult", dict(skin="#F1C27D", hair="#6B4226", shirt="#90BE6D", pants="#3D405B", style="bun")),
    ("kid", dict(skin="#E0AC69", hair="#3B2A20", shirt="#B388EB", stripe="#EBDDFF", pants="#3D405B",
                 bow="#FFB703")),
    ("adult", dict(skin="#F1C27D", hair="#D9D9D9", shirt="#8B5A3C", pants="#4A4E69", style="bald",
                   glasses=True, moustache=True)),
    ("adult", dict(skin="#C68C53", hair="#2B1B17", shirt="#FF8C42", pants="#3D405B", style="long")),
]

STAND_X0, STAND_X1 = 470, 920
TOP = YG - 210
ROSIE_X = 600
ROSIE_F = YG - 150


# ------------------------------------------------------------------ background
def house(c, x, w, h, wall, roof, base):
    top = base - h
    src(c, wall)
    c.rectangle(x, top, w, h)
    c.fill()
    src(c, roof)
    c.move_to(x - 30, top)
    c.line_to(x + w / 2, top - 160)
    c.line_to(x + w + 30, top)
    c.close_path()
    c.fill()
    for wx in (x + 40, x + w - 150):
        src(c, "#FFFFFF")
        rr(c, wx - 10, top + 60, 130, 130, 10)
        c.fill()
        src(c, "#DFF4FF")
        rr(c, wx, top + 70, 110, 110, 6)
        c.fill()
    src(c, "#7A4E33")
    rr(c, x + w / 2 - 50, base - 180, 100, 180, 12)
    c.fill()
    circ(c, x + w / 2 + 28, base - 90, 8, "#FFD166")


WIN = (110, 0, 110, 110)  # set in street_bg (theo's window glass rect)


def street_bg(kind="day"):
    global WIN
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    if kind == "eve":
        sky = [(0, "#F7B267"), (0.5, "#F4845F"), (1, "#F9C7A0")]
        sun = (260, 820, "#FFE8A3")
    else:
        sky = [(0, "#4FB3E8"), (0.6, "#9BE0F5"), (1, "#E0F7FF")]
        sun = (860, 300, "#FFF4B0")
    g = cairo.LinearGradient(0, 0, 0, YG)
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
    for cx, cy, sc in ((160, 280, 1.0), (620, 420, 0.8)):
        for dx, dy, r in ((0, 0, 50), (50, -20, 62), (105, 5, 46), (50, 22, 46)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.85)
    lawn = YG - 120
    house(c, 40, 460, 420, "#B5E2FA", "#5A7D9A", lawn)
    WIN = (40 + 40, lawn - 420 + 70, 110, 110)
    house(c, 620, 420, 380, "#FFD6E0", "#C0574A", lawn)
    rnd = random.Random(2)
    R.tree(c, 560, lawn, 220, ["#5DB443", "#6FBF4F", "#4E9F3D"], rnd)
    src(c, "#8BCF6A")
    c.rectangle(0, lawn, W, 120)
    c.fill()
    # picket fence
    src(c, "#FFFFFF")
    c.rectangle(0, lawn + 40, W, 14)
    c.rectangle(0, lawn + 80, W, 14)
    c.fill()
    for x in range(0, W, 56):
        c.move_to(x, lawn + 116)
        c.line_to(x, lawn + 10)
        c.line_to(x + 16, lawn - 8)
        c.line_to(x + 32, lawn + 10)
        c.line_to(x + 32, lawn + 116)
        c.close_path()
        c.fill()
    # sidewalk
    src(c, "#E7E1D6")
    c.rectangle(0, YG - 4, W, 150)
    c.fill()
    src(c, "#CFC7B8")
    c.set_line_width(4)
    for x in range(80, W, 170):
        c.move_to(x, YG - 4)
        c.line_to(x - 24, YG + 146)
    c.stroke()
    src(c, "#BDB6A8")
    c.rectangle(0, YG + 146, W, 18)
    c.fill()
    g = cairo.LinearGradient(0, YG + 164, 0, H)
    g.add_color_stop_rgba(0, *hx("#7CCB5B"))
    g.add_color_stop_rgba(1, *hx("#5DB443"))
    c.set_source(g)
    c.rectangle(0, YG + 164, W, H)
    c.fill()
    for i in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(YG + 220, H)
        src(c, "#4E9F3D", 0.8)
        c.set_line_width(5)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx in (-10, 0, 10):
            c.move_to(x, y)
            c.line_to(x + dx * 1.5, y - 22)
        c.stroke()
    return s


# ------------------------------------------------------------------ props
def cup(c, x, y, s=1.0, full=True):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    src(c, "#FFFFFF", 0.9)
    c.move_to(-20, -56); c.line_to(20, -56); c.line_to(15, 0); c.line_to(-15, 0); c.close_path()
    c.fill()
    if full:
        src(c, "#FFE135")
        c.move_to(-18, -46); c.line_to(18, -46); c.line_to(15, -3); c.line_to(-15, -3); c.close_path()
        c.fill()
        circ(c, 10, -56, 10, "#B5E48C")
    src(c, "#C9C2B8")
    c.set_line_width(2)
    c.move_to(-20, -56); c.line_to(20, -56); c.line_to(15, 0); c.line_to(-15, 0); c.close_path()
    c.stroke()
    c.restore()


def pitcher(c, x, y, tilt=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(tilt)
    src(c, "#FFFFFF", 0.6)
    c.set_line_width(10)
    c.arc(44, -60, 26, -1.4, 1.4)
    c.stroke()
    src(c, "#DFF4FF", 0.85)
    c.move_to(-38, -120); c.line_to(38, -120); c.line_to(44, 0); c.line_to(-44, 0); c.close_path()
    c.fill()
    src(c, "#FFE135")
    c.move_to(-36, -90); c.line_to(36, -90); c.line_to(42, -4); c.line_to(-42, -4); c.close_path()
    c.fill()
    for lx, ly in ((-12, -50), (14, -30)):
        circ(c, lx, ly, 13, "#FFF59D")
        circ(c, lx, ly, 8, "#FFE135")
    c.restore()


def jar(c, x, y, fill):
    src(c, "#DFF4FF", 0.75)
    rr(c, x - 36, y - 90, 72, 90, 14)
    c.fill()
    r = random.Random(3)
    n = int(fill * 26)
    for i in range(n):
        cx = x - 22 + (i % 4) * 15 + r.uniform(-3, 3)
        cy = y - 12 - (i // 4) * 12
        circ(c, cx, cy, 9, "#FFC93C")
        circ(c, cx, cy, 5, "#F2B705")
    src(c, "#A0522D")
    rr(c, x - 40, y - 102, 80, 18, 6)
    c.fill()


def stand_back(c):
    # awning poles + striped awning
    src(c, "#A0522D")
    for px in (STAND_X0 + 12, STAND_X1 - 30):
        c.rectangle(px, TOP - 360, 18, 360)
    c.fill()
    n = 8
    w = (STAND_X1 - STAND_X0 + 40) / n
    for i in range(n):
        src(c, "#FF6B8B" if i % 2 == 0 else "#FFFFFF")
        x0 = STAND_X0 - 20 + i * w
        c.move_to(x0, TOP - 400)
        c.line_to(x0 + w, TOP - 400)
        c.line_to(x0 + w, TOP - 340)
        c.arc(x0 + w / 2, TOP - 340, w / 2, 0, math.pi)
        c.close_path()
        c.fill()


def stand_front(c, t, cups, jar_fill=0.15, sold_out=0.0, pour=False):
    # table top
    src(c, "#C47A45")
    rr(c, STAND_X0 - 20, TOP - 6, STAND_X1 - STAND_X0 + 40, 26, 8)
    c.fill()
    # front panel
    src(c, "#E9C46A")
    c.rectangle(STAND_X0, TOP + 20, STAND_X1 - STAND_X0, YG - TOP - 20)
    c.fill()
    src(c, "#D4A84B")
    c.set_line_width(4)
    for x in range(STAND_X0 + 60, STAND_X1, 60):
        c.move_to(x, TOP + 20)
        c.line_to(x, YG)
    c.stroke()
    c.set_source_surface(SIGN, (STAND_X0 + STAND_X1) / 2 - SIGN.get_width() / 2, TOP + 50)
    c.paint()
    for i in range(cups):
        cup(c, STAND_X0 + 30 + i * 44, TOP - 4, 0.8)
    pitcher(c, STAND_X1 - 130, TOP - 4, -0.5 if pour else 0.0)
    jar(c, STAND_X1 - 44, TOP - 4, jar_fill)
    if sold_out > 0:
        k = back_out(sold_out)
        c.save()
        c.translate((STAND_X0 + STAND_X1) / 2, TOP + 110)
        c.rotate(-0.08)
        c.scale(k, k)
        c.set_source_surface(SOLD, -SOLD.get_width() / 2, -SOLD.get_height() / 2)
        c.paint()
        c.restore()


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


def confetti(c, t, seed=4):
    r = random.Random(seed)
    cols = ["#FFE135", "#FF6B8B", "#4D96FF", "#2EC4B6", "#FF8C42"]
    for i in range(60):
        x = r.uniform(0, W)
        v = r.uniform(250, 450)
        y = -50 - r.uniform(0, 600) + t * v
        if y > H:
            continue
        c.save()
        c.translate(x + math.sin(t * 3 + i) * 30, y)
        c.rotate(t * 4 + i)
        src(c, cols[i % 5])
        c.rectangle(-10, -5, 20, 10)
        c.fill()
        c.restore()


def scr(x, y, cx, cy, z):
    cx = min(max(cx, W / (2 * z)), W - W / (2 * z))
    cy = min(max(cy, H / (2 * z)), H - H / (2 * z))
    return (x - cx) * z + W / 2, (y - cy) * z + H / 2


def label_at(c, t, lab, lx, ly, tx, ty, t0=0.7):
    if t > t0:
        a = min(1, (t - t0) / 0.2)
        put(c, lab, lx, ly, 0.8 + 0.2 * back_out((t - t0) / 0.3), a)
        ang = math.atan2(ty - ly, tx - lx)
        arrow(c, lx + math.cos(ang) * 60, ly + math.sin(ang) * 45, tx, ty, a=a)


def rosie_behind(c, t, mood="happy", pose="stand", face=0):
    # stands on a step stool behind the stand
    return kid(c, ROSIE_X, ROSIE_F, t, ROSIE, pose=pose, face=face, mood=mood, s=0.92)


# ------------------------------------------------------------------ scenes
def l1(c, t):
    c.save()
    z = lerp(1.4, 1.5, ease(t / 4.5))
    cx, cy = 660, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    stand_back(c)
    rosie_behind(c, t, "laugh" if t > 1.5 else "happy", "wave" if t > 1.5 else "stand")
    stand_front(c, t, 6)
    c.restore()
    sx, sy = scr(ROSIE_X, ROSIE_F - 360, cx, cy, z)
    label_at(c, t, LAB[0], 300, 430, sx - 30, sy - 10)
    overlay(c, t, CAP[0], cap_y=CAPY)


def l2(c, t):
    c.save()
    z = 1.25
    cx, cy = 560, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    stand_back(c)
    rosie_behind(c, t, "sad", face=-1 if t < 2.5 else 0)
    stand_front(c, t, 6)
    wx = lerp(1150, -200, t / 4.5)
    adult(c, wx, YG + 110, t, WALKER, walk=True, face=-1, mood="busy", s=1.05)
    c.restore()
    sx, sy = scr(STAND_X0 + 75, TOP - 60, cx, cy, z)
    label_at(c, t, LAB[1], 330, 640, sx - 20, sy - 30)
    overlay(c, t, CAP[1], cap_y=CAPY)


def l3(c, t):
    c.save()
    z = lerp(2.6, 2.8, ease(t / 4.0))
    wx, wy, ww, wh = WIN
    cx, cy = wx + ww / 2 + 60, wy + wh / 2 + 60
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    c.save()
    c.rectangle(wx, wy, ww, wh)
    c.clip()
    src(c, "#F4E1C1")
    c.paint()
    peek = ease(t / 0.8)
    kid(c, wx + ww / 2 + 6, wy + 290 - 53 * peek, t, THEO, face=1 if t < 2 else 1,
        mood="happy" if t < 1.8 else "open", s=0.62)
    c.restore()
    src(c, "#FFFFFF")
    c.rectangle(wx + ww / 2 - 4, wy, 8, wh)
    c.rectangle(wx, wy + wh / 2 - 4, ww, 8)
    c.fill()
    # glass shine
    src(c, "#FFFFFF", 0.25)
    c.move_to(wx + 8, wy + 40); c.line_to(wx + 40, wy + 8); c.line_to(wx + 56, wy + 8)
    c.line_to(wx + 8, wy + 56); c.close_path(); c.fill()
    c.restore()
    sx, sy = scr(wx + ww / 2, wy, cx, cy, z)
    label_at(c, t, LAB[2], 700, 330, sx + 60, sy - 20)
    overlay(c, t, CAP[2], cap_y=CAPY)


def l4(c, t):
    c.save()
    z = 1.3
    tx = lerp(-100, 1000, t / 4.0)
    cx, cy = min(max(tx, 420), 660), 1060
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    stand_back(c)
    rosie_behind(c, t, "open", face=-1)
    stand_front(c, t, 6)
    kid(c, tx, YG + 120, t * 1.4, THEO, pose="cheer", walk=True, face=1, mood="open", s=1.18)
    c.restore()
    # shout bubble
    bx, by = scr(tx, YG + 120 - 520, cx, cy, z)
    k = back_out((t % 1.3) / 0.3)
    put(c, SHOUT, min(max(bx, 260), 820), by - 40, 0.7 + 0.3 * k, 1.0)
    overlay(c, t, CAP[3], cap_y=CAPY)


def queue(c, t, served=0):
    xs = [385, 255, 125, -5, -135]
    for i, (kind, L) in enumerate(QUEUE):
        x = xs[i] + (60 if i < served else 0)
        feet = YG + 110
        if kind == "kid":
            kid(c, x, feet, t, L, face=1, mood="laugh" if i % 2 else "happy", s=1.0, ph0=i,
                pose="jump" if (t * 2 + i) % 3 < 0.6 else "stand")
        else:
            adult(c, x, feet, t, L, face=1, mood="happy", s=0.95, ph0=i)


def l5(c, t):
    c.save()
    z = 1.0
    cx, cy = 540, 980
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    stand_back(c)
    rosie_behind(c, t, "laugh", face=-1)
    cups = max(1, 6 - int(t / 0.8))
    stand_front(c, t, cups, jar_fill=0.15 + t / 4.5 * 0.5, pour=(t % 1.6) < 0.7)
    queue(c, t)
    c.restore()
    sx, sy = scr(125, YG + 110 - 380, cx, cy, z)
    label_at(c, t, LAB[4], 300, 520, sx, sy)
    overlay(c, t, CAP[4], cap_y=CAPY)


def l6(c, t):
    c.save()
    z = lerp(1.35, 1.45, ease(t / 4.5))
    cx, cy = 660, 1080
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    stand_back(c)
    rosie_behind(c, t, "laugh", pose="jump" if t > 0.9 else "cheer")
    stand_front(c, t, 0, jar_fill=1.0, sold_out=max(0, (t - 0.5) / 0.4))
    c.restore()
    confetti(c, t)
    sx, sy = scr(STAND_X1 - 44, TOP - 110, cx, cy, z)
    if t > 1.3:
        label_at(c, t, LAB[5], 860, 560, sx + 10, sy - 20, t0=1.3)
    overlay(c, t, CAP[5], cap_y=CAPY)


def l7(c, t):
    c.save()
    z = lerp(1.35, 1.45, ease(t / 5.5))
    cx, cy = 520, 1040
    camera(c, cx, cy, z)
    c.set_source_surface(BG_E, 0, 0)
    c.paint()
    stand_back(c)
    stand_front(c, t, 0, jar_fill=1.0)
    give = ease((t - 0.6) / 1.0)
    rh = kid(c, 330, YG + 110, t, ROSIE, pose="reach" if t < 2.6 else "cheer", face=1,
             mood="happy" if t < 1.6 else "laugh", s=0.92)
    th = kid(c, 560, YG + 110, t, THEO, pose="stand" if give < 1 else "carry", face=-1,
             mood="open" if t < 2.6 else "laugh", s=1.18)
    if t < 2.6:
        cx_, cy_ = rh[0][0] + 10, rh[0][1] + 30
    else:
        cx_, cy_ = (th[0][0] + th[1][0]) / 2, th[0][1] + 30
    cup(c, cx_, cy_, 1.1)
    if t >= 2.6:
        for p in th:
            circ(c, p[0], p[1], 16, THEO["skin"])
    c.restore()
    if t > 2.6:
        hearts_up(c, t - 2.6, 1250, 3, 8, 200, 900)
    sx, sy = scr(cx_, cy_ - 70, cx, cy, z)
    if t > 1.0:
        label_at(c, t, LAB[6], 300, 560, sx - 10, sy - 10, t0=1.0)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("ROSIE MADE", WHT), ("LEMONADE", WHT), ("ALL BY HERSELF*", YEL)]),
    caption_img([("BUT NOBODY", WHT), ("STOPPED BY*", YEL)]),
    caption_img([("HER BIG BROTHER", WHT), ("SAW FROM", WHT), ("THE WINDOW*", YEL)]),
    caption_img([("SO HE RAN TO", WHT), ("TELL THE", WHT), ("WHOLE STREET*", YEL)]),
    caption_img([("SOON THERE WAS", WHT), ("A LONG LINE*", YEL)]),
    caption_img([("SHE SOLD EVERY", WHT), ("SINGLE CUP*", YEL)]),
    caption_img([("BUT SHE SAVED THE", WHT), ("LAST ONE FOR HIM*", YEL)], size=76),
]
LAB = [label_img("*rosie, 6*"), label_img("*so many cups*"), label_img("*theo, 12*"), None,
       label_img("*the whole street*"), label_img("*full jar*"), label_img("*for theo*")]

SCENES = [("l1", 4.5, l1), ("l2", 4.5, l2), ("l3", 4.0, l3), ("l4", 4.0, l4), ("l5", 4.5, l5),
          ("l6", 4.5, l6), ("l7", 5.5, l7)]


def text_surface(txt, size, color, wght=900, stroke=0, path=None):
    f = ImageFont.truetype(path, size) if path else R.font(size, wght)
    b = f.getbbox(txt, stroke_width=stroke)
    img = Image.new("RGBA", (b[2] - b[0] + 20, b[3] - b[1] + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.text((10 - b[0], 10 - b[1]), txt, font=f, fill=color, stroke_width=stroke, stroke_fill="black")
    return pil_to_surface(img)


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
    BG = street_bg("day")
    BG_E = street_bg("eve")
    SIGN = text_surface("LEMONADE", 58, "#E63946", path=HAND)
    SOLD = text_surface("SOLD OUT!", 64, "#FFE135", stroke=8)
    SHOUT = text_surface("LEMONADE!!", 60, "#FFFFFF", stroke=8)
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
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
