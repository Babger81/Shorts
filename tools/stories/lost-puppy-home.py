"""Story: she walked the lost puppy all the way home.
Usage: python3 lost-puppy-home.py stills | render [scene..] | mux | at <scene> <t>
"""
import sys, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_puppy")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-walked-the-lost-puppy-home"
CAPY = 1650
SG = 1300  # street ground line
PORCH = 1340

ZOE = dict(skin="#C68C53", hair="#2B1B17", shirt="#FF7AA2", stripe="#FFD1DC", pants="#5E60CE",
           bow="#FFD166")
MAX = dict(skin="#F6D3B3", hair="#E0A040", shirt="#4D96FF", stripe="#FFFFFF", pants="#3D405B",
           boy=True)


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


def hands_on_top(c, hands, skin):
    for hx_, hy_ in hands:
        circ(c, hx_, hy_, 14 * 1.15, skin)


DOG, DOG_D, DOG_L = "#E2B27A", "#9C6B3E", "#FFF3E0"


def dog(c, x, y, t, s=1.0, face=1, mood="happy", hop=0.0, walk=False, shiver=False, ph=0.0):
    """Puppy standing, side view, origin at feet. Returns collar-tag position."""
    jit = math.sin(t * 40) * 3 if shiver else 0
    c.save()
    c.translate(x + jit, y - hop)
    c.scale(s * face, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    happy = mood == "happy"
    # tail
    wag = math.sin(t * (16 if happy else 2) + ph) * (0.5 if happy else 0.05)
    c.save()
    c.translate(-62, -78)
    c.rotate((-0.9 if happy else 0.9) + wag)
    src(c, DOG)
    c.set_line_width(16)
    c.move_to(0, 0)
    c.curve_to(-20, -10, -36, -20, -44, -40)
    c.stroke()
    c.restore()
    # legs
    for i, lx in enumerate((-44, -24, 30, 50)):
        sw = math.sin(t * 12 + i * 1.7 + ph) * 10 if walk else 0
        src(c, DOG_D if i in (0, 2) else DOG)
        rr(c, lx - 10 + sw, -58, 20, 58, 9)
        c.fill()
        src(c, DOG_L)
        rr(c, lx - 11 + sw, -14, 24, 14, 7)
        c.fill()
    # body
    c.save()
    c.translate(0, -74)
    c.scale(1.0, 0.56)
    c.arc(0, 0, 72, 0, 2 * math.pi)
    c.restore()
    src(c, DOG)
    c.fill()
    c.save()
    c.translate(6, -60)
    c.scale(1.0, 0.4)
    c.arc(0, 0, 50, 0, math.pi)
    c.restore()
    src(c, DOG_L)
    c.fill()
    # spot
    c.save()
    c.translate(-26, -92)
    c.scale(1.2, 0.8)
    c.arc(0, 0, 18, 0, 2 * math.pi)
    c.restore()
    src(c, DOG_D)
    c.fill()
    # head
    hdy = -128 + (10 if mood == "sad" else 0)
    circ(c, 60, hdy, 44, DOG)
    # snout
    c.save()
    c.translate(94, hdy + 14)
    c.scale(1.25, 0.9)
    c.arc(0, 0, 22, 0, 2 * math.pi)
    c.restore()
    src(c, DOG_L)
    c.fill()
    circ(c, 118, hdy + 6, 9, "#3A2618")
    # mouth
    src(c, "#3A2618")
    c.set_line_width(3.5)
    if happy:
        c.arc(104, hdy + 22, 9, 0.1 * math.pi, 0.9 * math.pi)
        c.stroke()
        src(c, "#FF6B8B")
        rr(c, 98, hdy + 28, 12, 16, 6)
        c.fill()
    else:
        c.arc(104, hdy + 34, 8, 1.2 * math.pi, 1.8 * math.pi)
        c.stroke()
    # eye
    if mood == "laugh":
        src(c, "#2B2D42")
        c.set_line_width(4)
        c.arc(74, hdy - 4, 7, math.pi * 1.1, math.pi * 1.9)
        c.stroke()
    else:
        circ(c, 74, hdy - 6, 7.5, "#2B2D42")
        circ(c, 76.5, hdy - 9, 2.6, "#FFFFFF")
    if mood == "sad":
        src(c, "#6E4A2A")
        c.set_line_width(4)
        c.move_to(64, hdy - 22)
        c.line_to(84, hdy - 16)
        c.stroke()
    else:
        circ(c, 82, hdy + 10, 7, "#F28482", 0.6)
    # ear (floppy)
    c.save()
    c.translate(42, hdy - 18)
    c.rotate((0.35 if mood == "sad" else 0.1) + (math.sin(t * 8 + ph) * 0.12 if (walk or hop) else 0))
    c.scale(0.6, 1.0)
    c.arc(0, 26, 30, 0, 2 * math.pi)
    c.restore()
    src(c, DOG_D)
    c.fill()
    # collar + tag
    src(c, "#E63946")
    c.save()
    c.translate(46, -98)
    c.rotate(-0.9)
    rr(c, -30, -8, 60, 16, 8)
    c.fill()
    c.restore()
    circ(c, 54, -80, 9, "#FFC93C")
    c.restore()
    return (x + 54 * s * face, y - hop - 80 * s)


def tag_closeup():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 700, 700)
    c = cairo.Context(s)
    # ring
    src(c, "#B08A2E")
    c.set_line_width(18)
    c.arc(350, 70, 46, 0, 2 * math.pi)
    c.stroke()
    # tag
    rg = cairo.RadialGradient(300, 300, 40, 350, 400, 300)
    rg.add_color_stop_rgba(0, *hx("#FFE38A"))
    rg.add_color_stop_rgba(1, *hx("#F2B705"))
    c.arc(350, 400, 270, 0, 2 * math.pi)
    c.set_source(rg)
    c.fill()
    src(c, "#C98F00")
    c.set_line_width(14)
    c.arc(350, 400, 262, 0, 2 * math.pi)
    c.stroke()
    circ(c, 350, 170, 24, "#FFFFFF", 0.0)
    src(c, "#8A6A00")
    c.arc(350, 160, 22, 0, 2 * math.pi)
    c.fill()
    # bone icon
    src(c, "#B88700")
    rr(c, 300, 230, 100, 24, 12)
    c.fill()
    for dx in (300, 400):
        for dy in (232, 252):
            circ(c, dx, dy, 15, "#B88700")
    img = Image.new("RGBA", (700, 380), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f1 = ImageFont.truetype(HAND, 96)
    f2 = ImageFont.truetype(HAND, 62)
    for txt, f, y in (("BISCUIT", f1, 30), ("12 MAPLE ST", f2, 170)):
        b = f.getbbox(txt)
        d.text(((700 - (b[2] - b[0])) / 2 - b[0], y), txt, font=f, fill="#5A4100")
    ts = pil_to_surface(img)
    c.set_source_surface(ts, 0, 290)
    c.paint()
    # shine
    src(c, "#FFFFFF", 0.35)
    c.save()
    c.translate(220, 260)
    c.rotate(-0.7)
    c.scale(1, 0.35)
    c.arc(0, 0, 70, 0, 2 * math.pi)
    c.restore()
    c.fill()
    return s


# ------------------------------------------------------------------ backgrounds
def house(c, x, w, h, wall, roof, base):
    top = base - h
    src(c, wall)
    c.rectangle(x, top, w, h)
    c.fill()
    src(c, roof)
    c.move_to(x - 30, top)
    c.line_to(x + w / 2, top - 150)
    c.line_to(x + w + 30, top)
    c.close_path()
    c.fill()
    for wx in (x + 40, x + w - 140):
        src(c, "#FFFFFF")
        rr(c, wx - 8, top + 62, 116, 116, 10)
        c.fill()
        src(c, "#DFF4FF")
        rr(c, wx, top + 70, 100, 100, 6)
        c.fill()
        src(c, "#FFFFFF")
        c.rectangle(wx + 46, top + 70, 8, 100)
        c.rectangle(wx, top + 116, 100, 8)
        c.fill()
    src(c, "#7A4E33")
    rr(c, x + w / 2 - 50, base - 180, 100, 180, 12)
    c.fill()
    circ(c, x + w / 2 + 28, base - 90, 8, "#FFD166")


def street_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, SG)
    g.add_color_stop_rgba(0, *hx("#FFB38A"))
    g.add_color_stop_rgba(0.55, *hx("#FFD6A5"))
    g.add_color_stop_rgba(1, *hx("#FFF1C1"))
    c.set_source(g)
    c.paint()
    rg = cairo.RadialGradient(820, 560, 40, 820, 560, 420)
    rg.add_color_stop_rgba(0, *hx("#FFF4C2", 0.9))
    rg.add_color_stop_rgba(1, *hx("#FFF4C2", 0))
    c.set_source(rg)
    c.paint()
    circ(c, 820, 560, 85, "#FFF4C2")
    for cx, cy, sc in ((180, 300, 1.0), (640, 380, 0.75)):
        for dx, dy, r in ((0, 0, 50), (50, -20, 62), (105, 5, 46), (50, 22, 46)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.85)
    rnd = random.Random(9)
    lawn = SG - 90
    house(c, -120, 380, 360, "#B5E2FA", "#5A7D9A", lawn)
    house(c, 340, 400, 400, "#FFE0A3", "#C0574A", lawn)
    house(c, 810, 360, 340, "#C8E7C1", "#6A8E5C", lawn)
    R.tree(c, 300, lawn, 230, ["#E76F51", "#F4A261", "#E9C46A"], rnd)
    # lawn strip
    src(c, "#8BCF6A")
    c.rectangle(0, lawn, W, 90)
    c.fill()
    # hedges
    for hxp in range(-20, W + 60, 70):
        circ(c, hxp, lawn + 18, 40, "#5FAF48")
    # sidewalk
    src(c, "#E7E1D6")
    c.rectangle(0, SG - 12, W, 130)
    c.fill()
    src(c, "#CFC7B8")
    c.set_line_width(4)
    for x in range(60, W, 160):
        c.move_to(x, SG - 12)
        c.line_to(x - 20, SG + 118)
    c.stroke()
    # curb + grass + road
    src(c, "#BDB6A8")
    c.rectangle(0, SG + 118, W, 18)
    c.fill()
    src(c, "#7CCB5B")
    c.rectangle(0, SG + 136, W, 80)
    c.fill()
    src(c, "#5C6770")
    c.rectangle(0, SG + 216, W, H)
    c.fill()
    src(c, "#F4D35E")
    for x in range(0, W, 180):
        rr(c, x, SG + 330, 100, 16, 8)
    c.fill()
    # street sign
    src(c, "#5C6770")
    c.rectangle(930, 860, 14, SG - 860)
    c.fill()
    src(c, "#2A9D8F")
    rr(c, 820, 820, 236, 70, 10)
    c.fill()
    src(c, "#FFFFFF")
    c.set_line_width(4)
    rr(c, 828, 828, 220, 54, 8)
    c.stroke()
    f = R.font(40, 900)
    img = Image.new("RGBA", (236, 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    b = f.getbbox("MAPLE ST")
    d.text(((236 - (b[2] - b[0])) / 2 - b[0], (70 - (b[3] - b[1])) / 2 - b[1]), "MAPLE ST", font=f,
           fill="white")
    c.set_source_surface(pil_to_surface(img), 820, 820)
    c.paint()
    return s


def porch_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#FFE0A3")
    c.paint()
    # siding lines
    src(c, "#F2CC85")
    c.set_line_width(4)
    for y in range(40, PORCH - 60, 56):
        c.move_to(0, y)
        c.line_to(W, y)
    c.stroke()
    # window left
    src(c, "#FFFFFF")
    rr(c, 90, 560, 300, 330, 14)
    c.fill()
    src(c, "#DFF4FF")
    rr(c, 106, 576, 268, 298, 8)
    c.fill()
    src(c, "#FFFFFF")
    c.rectangle(232, 576, 14, 298)
    c.rectangle(106, 718, 268, 14)
    c.fill()
    src(c, "#4D96FF")
    rr(c, 70, 540, 36, 370, 8)
    rr(c, 374, 540, 36, 370, 8)
    c.fill()
    # flower box
    src(c, "#A0522D")
    rr(c, 80, 890, 320, 50, 10)
    c.fill()
    for i, fx in enumerate(range(110, 390, 45)):
        circ(c, fx, 880, 22, ["#FF6B8B", "#FFB703", "#B388EB"][i % 3])
        circ(c, fx, 880, 8, "#FFF1C1")
    # door frame + doorway (dark interior)
    src(c, "#FFFFFF")
    rr(c, 560, 640, 340, PORCH - 640 + 10, 16)
    c.fill()
    src(c, "#6B4A3A")
    rr(c, 580, 660, 300, PORCH - 660, 10)
    c.fill()
    src(c, "#8A6450")
    c.rectangle(580, 660, 300, 40)
    c.fill()
    # open door (swung inward, seen edge-on at right)
    src(c, "#C0574A")
    c.move_to(880, 660)
    c.line_to(830, 690)
    c.line_to(830, PORCH - 20)
    c.line_to(880, PORCH)
    c.close_path()
    c.fill()
    # porch light
    src(c, "#2F3E46")
    rr(c, 470, 700, 50, 80, 10)
    c.fill()
    circ(c, 495, 740, 18, "#FFE8A3")
    # porch floor + steps
    src(c, "#B5835A")
    c.rectangle(0, PORCH, W, 120)
    c.fill()
    src(c, "#9A6B45")
    c.set_line_width(4)
    for x in range(0, W, 120):
        c.move_to(x, PORCH)
        c.line_to(x, PORCH + 120)
    c.stroke()
    src(c, "#8A5A3A")
    c.rectangle(0, PORCH + 120, W, 24)
    c.fill()
    src(c, "#C99B6D")
    c.rectangle(0, PORCH + 144, W, 110)
    c.fill()
    src(c, "#8A5A3A")
    c.rectangle(0, PORCH + 254, W, 20)
    c.fill()
    src(c, "#7CCB5B")
    c.rectangle(0, PORCH + 274, W, H)
    c.fill()
    # mat
    src(c, "#E76F51")
    rr(c, 610, PORCH + 10, 240, 60, 12)
    c.fill()
    # potted plant
    src(c, "#C0574A")
    c.move_to(960, PORCH)
    c.line_to(940, PORCH - 110)
    c.line_to(1060, PORCH - 110)
    c.line_to(1040, PORCH)
    c.close_path()
    c.fill()
    for dx, dy, r in ((0, -150, 50), (-40, -130, 36), (40, -130, 36)):
        circ(c, 1000 + dx, PORCH + dy, r, "#4E9F3D")
    return s


def poster(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    src(c, "#000000", 0.2)
    rr(c, -86, -104, 180, 220, 6)
    c.fill()
    src(c, "#FFFFFF")
    rr(c, -90, -110, 180, 220, 6)
    c.fill()
    c.set_source_surface(POSTER_TXT, -90, -110)
    c.paint()
    dog(c, -45, 80, 0, 0.62, face=1, mood="happy")
    c.restore()


def leash(c, x0, y0, x1, y1):
    src(c, "#E63946")
    c.set_line_width(6)
    c.move_to(x0, y0)
    c.curve_to(x0 + (x1 - x0) * 0.3, max(y0, y1) + 60, x0 + (x1 - x0) * 0.7, max(y0, y1) + 50, x1, y1)
    c.stroke()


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


def scr(x, y, cx, cy, z):
    cx = min(max(cx, W / (2 * z)), W - W / (2 * z))
    cy = min(max(cy, H / (2 * z)), H - H / (2 * z))
    return (x - cx) * z + W / 2, (y - cy) * z + H / 2


def label_at(c, t, lab, lx, ly, tx, ty, t0=0.7):
    if t > t0:
        a = min(1, (t - t0) / 0.2)
        put(c, lab, lx, ly, 0.8 + 0.2 * back_out((t - t0) / 0.3), a)
        ang = math.atan2(ty - ly, tx - lx)
        arrow(c, lx + math.cos(ang) * 60, ly + math.sin(ang) * 50, tx, ty, a=a)


# ------------------------------------------------------------------ scenes
PG = R.G + 50   # park feet line
BENCH_DOG = (540, R.G - 5)


def p1(c, t):
    c.save()
    z = lerp(1.5, 1.65, ease(t / 4.5))
    cx, cy = 540, 1080
    camera(c, cx, cy, z)
    c.set_source_surface(R.BG_E, 0, 0)
    c.paint()
    dog(c, *BENCH_DOG, t, 0.85, face=1, mood="sad", shiver=True)
    c.restore()
    LEAVES.draw(c, t)
    sx, sy = scr(BENCH_DOG[0] + 40, BENCH_DOG[1] - 140, cx, cy, z)
    label_at(c, t, LAB[0], 300, 560, sx, sy - 20)
    overlay(c, t, CAP[0], cap_y=CAPY)


def p2(c, t):
    c.save()
    z = 1.3
    cx, cy = 430, 1030
    camera(c, cx, cy, z)
    c.set_source_surface(R.BG_E, 0, 0)
    c.paint()
    dog(c, *BENCH_DOG, t, 0.85, face=-1 if t > 2.0 else 1, mood="sad", shiver=t < 2.0)
    stop = 2.0
    zx = lerp(-80, 210, ease(t / stop))
    kid(c, zx, PG, t, ZOE, walk=t < stop, face=1, mood="happy" if t < stop else "worried", s=1.1)
    c.restore()
    LEAVES.draw(c, t + 4)
    sx, sy = scr(zx, PG - 420, cx, cy, z)
    if t > 1.2:
        label_at(c, t, LAB[1], 260, 420, sx + 10, sy - 20, t0=1.2)
    overlay(c, t, CAP[1], cap_y=CAPY)


def p3(c, t):
    c.set_source_surface(BLUR_E, 0, 0)
    c.paint()
    src(c, "#000000", 0.25)
    c.paint()
    c.save()
    sc = lerp(0.95, 1.05, ease(t / 4.0))
    c.translate(W / 2, 820)
    c.rotate(math.sin(t * 2.2) * 0.06)
    c.scale(sc, sc)
    # fur + collar behind the tag
    src(c, DOG)
    rr(c, -560, -560, 1120, 330, 60)
    c.fill()
    src(c, "#E63946")
    rr(c, -560, -470, 1120, 90, 20)
    c.fill()
    src(c, "#B52B36")
    c.rectangle(-560, -400, 1120, 14)
    c.fill()
    c.set_source_surface(TAG, -350, -470)
    c.paint()
    c.restore()
    overlay(c, t, CAP[2], cap_y=CAPY)


def p4(c, t):
    c.save()
    z = 1.35
    zx = lerp(-60, 760, t / 4.5)
    cx, cy = zx + 60, 1050
    camera(c, cx, cy, z)
    c.set_source_surface(STREET, 0, 0)
    c.paint()
    hands = kid(c, zx, SG + 60, t, ZOE, pose="carry", walk=True, face=1, mood="happy", s=1.1)
    hxm = (hands[0][0] + hands[1][0]) / 2
    dog(c, hxm - 10, hands[0][1] + 40, t, 0.62, face=1, mood="happy")
    hands_on_top(c, hands, ZOE["skin"])
    c.restore()
    sx, sy = scr(940, 880, cx, cy, z)
    if t > 1.6:
        label_at(c, t, LAB[3], 820, 380, sx, sy - 70, t0=1.6)
    overlay(c, t, CAP[3], cap_y=CAPY)


def p5(c, t):
    c.save()
    z = lerp(1.15, 1.22, ease(t / 4.5))
    cx, cy = 560, 1080
    camera(c, cx, cy, z)
    c.set_source_surface(PORCH_BG, 0, 0)
    c.paint()
    mood = "sad" if t < 2.0 else "open"
    hands = kid(c, 730, PORCH + 30, t, MAX, pose="poster", face=-1, mood=mood, s=0.98)
    poster(c, 730, PORCH - 70, 0.8, 0.04)
    hands_on_top(c, [(730 - 72, PORCH - 40), (730 + 72, PORCH - 40)], MAX["skin"])
    zh = kid(c, 260, PORCH + 70, t, ZOE, pose="carry", face=1, mood="happy", s=1.1)
    hxm = (zh[0][0] + zh[1][0]) / 2
    dog(c, hxm - 10, zh[0][1] + 40, t, 0.62, face=1, mood="happy" if t > 2.0 else "open")
    hands_on_top(c, zh, ZOE["skin"])
    c.restore()
    sx, sy = scr(730, PORCH - 400, cx, cy, z)
    label_at(c, t, LAB[4], 820, 520, sx + 30, sy - 10)
    overlay(c, t, CAP[4], cap_y=CAPY)


def p6(c, t):
    c.save()
    z = lerp(1.3, 1.4, ease(t / 4.5))
    cx, cy = 540, 1100
    camera(c, cx, cy, z)
    c.set_source_surface(PORCH_BG, 0, 0)
    c.paint()
    kid(c, 300, PORCH + 70, t, ZOE, pose="cheer" if t > 1.4 else "stand", face=1, mood="laugh", s=1.1)
    jt = ease((t - 0.3) / 0.9)
    mh = kid(c, 680, PORCH + 30, t, MAX, pose="carry", face=-1, mood="laugh", s=0.98)
    if jt < 1:
        x = lerp(380, 640, jt)
        y = lerp(PORCH + 70, mh[0][1] + 40, jt) - math.sin(jt * math.pi) * 160
        dog(c, x, y, t, 0.62, face=1, mood="happy", hop=0)
    else:
        hxm = (mh[0][0] + mh[1][0]) / 2
        # licking/wiggling in Max's arms, facing him
        dog(c, hxm + 20, mh[0][1] + 40 + math.sin(t * 10) * 3, t, 0.62, face=-1, mood="happy")
    hands_on_top(c, mh, MAX["skin"])
    c.restore()
    hearts_up(c, t, 1250, 4, 9, 300, 1000)
    if t > 1.0:
        sx, sy = scr(680, PORCH - 420, cx, cy, z)
        label_at(c, t, LAB[5], 840, 420, sx + 40, sy, t0=1.0)
    overlay(c, t, CAP[5], cap_y=CAPY)


def p7(c, t):
    c.save()
    z = 1.25
    bx = lerp(120, 560, t / 5.5)
    cx, cy = bx + 60, 1050
    camera(c, cx, cy, z)
    c.set_source_surface(R.BG_D, 0, 0)
    c.paint()
    kid(c, bx - 200, PG + 30, t, ZOE, walk=True, face=1, mood="laugh", s=1.1, ph0=1.3)
    mh = kid(c, bx - 40, PG + 50, t, MAX, pose="leash", walk=True, face=1, mood="laugh", s=0.98)
    tag = dog(c, bx + 200, PG + 50, t, 0.7, face=1, mood="happy", walk=True,
              hop=abs(math.sin(t * 6)) * 10)
    leash(c, mh[1][0], mh[1][1], tag[0], tag[1])
    c.restore()
    if t > 2.5:
        hearts_up(c, t - 2.5, 1200, 8, 7)
    sx, sy = scr(bx - 120, PG - 420, cx, cy, z)
    label_at(c, t, LAB[6], 300, 470, sx, sy)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("THIS LITTLE PUPPY", WHT), ("WAS LOST AND", WHT), ("ALL ALONE*", YEL)]),
    caption_img([("UNTIL ZOE", WHT), ("HEARD HIM CRY*", YEL)]),
    caption_img([("HIS TAG HAD", WHT), ("AN ADDRESS*", YEL)]),
    caption_img([("SO SHE CARRIED HIM", WHT), ("ALL THE WAY THERE*", YEL)], size=74),
    caption_img([("A LITTLE BOY HAD", WHT), ("SEARCHED ALL DAY*", YEL)], size=78),
    caption_img([("BISCUIT WAS", WHT), ("FINALLY HOME*", YEL)]),
    caption_img([("NOW THEY WALK HIM", WHT), ("TOGETHER EVERY DAY*", YEL)], size=74),
]
LAB = [label_img("*lost*"), label_img("*zoe, 9*"), None, label_img("*12 maple st*"),
       label_img("*max, 6*"), label_img("*best friend*"), label_img("*new friends*")]

SCENES = [("p1", 4.5, p1), ("p2", 4.0, p2), ("p3", 4.0, p3), ("p4", 4.5, p4), ("p5", 4.5, p5),
          ("p6", 4.5, p6), ("p7", 5.5, p7)]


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
    LEAVES = R.Leaves(12, 5, R.LEAF_COLS)
    STREET = street_bg()
    PORCH_BG = porch_bg()
    TAG = tag_closeup()
    img = Image.new("RGBA", (180, 220), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = R.font(44, 900)
    b = f.getbbox("LOST")
    d.text(((180 - (b[2] - b[0])) / 2 - b[0], 12), "LOST", font=f, fill="#E63946")
    POSTER_TXT = pil_to_surface(img)
    buf = bytes(R.BG_E.get_data())
    im = Image.frombuffer("RGBA", (W, H), buf, "raw", "BGRA", 0, 1).convert("RGB")
    im = im.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    BLUR_E = pil_to_surface(im)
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
