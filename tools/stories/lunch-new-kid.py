"""Story: she shared her lunch with the new kid.
Usage: python3 lunch-new-kid.py stills | render | mux
"""
import sys, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_lunch")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-shared-her-lunch-with-the-new-kid"
FLOOR = 1060          # wall / floor line
BT, FT = 960, 1190    # back table top, front table top
CAPY = 1640

BEN = dict(skin="#C68C53", hair="#2B1B17", shirt="#4D96FF", stripe="#FFFFFF", pants="#3D405B",
           boy=True)
LILY = dict(skin="#F6C89F", hair="#D9682B", shirt="#FF7AA2", stripe="#FFD1DC", pants="#5E60CE",
            bow="#FFD166")
KIDS_BG = [dict(skin="#8D5524", hair="#1B1B1B", shirt="#2EC4B6", stripe="#CBF3F0", pants="#335C67", boy=True),
           dict(skin="#F1C27D", hair="#6B4226", shirt="#FFB703", stripe="#FFE8A3", pants="#3D405B",
                bow="#E63946"),
           dict(skin="#E0AC69", hair="#3B2A20", shirt="#90BE6D", stripe="#D8F3DC", pants="#3D405B", boy=True)]


# ------------------------------------------------------------------ background
def cafeteria(next_day=False):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#FCEBC4")
    c.paint()
    src(c, "#8EC5C1")
    c.rectangle(0, 760, W, FLOOR - 760)
    c.fill()
    src(c, "#6FA8A3")
    c.rectangle(0, 752, W, 16)
    c.fill()
    # windows
    for wx in (90, 610):
        src(c, "#FFFFFF")
        rr(c, wx - 14, 196, 408, 388, 18)
        c.fill()
        g = cairo.LinearGradient(0, 210, 0, 570)
        g.add_color_stop_rgba(0, *hx("#7EC8F2"))
        g.add_color_stop_rgba(1, *hx("#D8F1FF"))
        c.set_source(g)
        rr(c, wx, 210, 380, 360, 10)
        c.fill()
        circ(c, wx + 90, 470, 90, "#7CCB5B")
        circ(c, wx + 220, 500, 110, "#6DB05A")
        circ(c, wx + 330, 480, 80, "#7CCB5B")
        for dx, dy, r in ((0, 0, 30), (32, -12, 36), (66, 2, 28)):
            circ(c, wx + 220 + dx, 300 + dy, r, "#FFFFFF", 0.95)
        src(c, "#FFFFFF")
        c.rectangle(wx + 183, 210, 14, 360)
        c.rectangle(wx, 383, 380, 14)
        c.fill()
    # clock
    circ(c, 540, 150, 64, "#2F3E46")
    circ(c, 540, 150, 54, "#FFFFFF")
    src(c, "#2F3E46")
    c.set_line_width(8)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(540, 150); c.line_to(540, 110)
    c.move_to(540, 150); c.line_to(568, 158)
    c.stroke()
    # bunting
    cols = ["#E63946", "#FFB703", "#4D96FF", "#2EC4B6", "#FF7AA2"]
    c.set_line_width(4)
    src(c, "#7A5C3E")
    c.move_to(0, 60); c.curve_to(300, 110, 780, 110, W, 60)
    c.stroke()
    for i in range(12):
        u = (i + 0.5) / 12
        x = u * W
        y = 60 + math.sin(u * math.pi) * 38 + 4
        c.move_to(x - 30, y); c.line_to(x + 30, y); c.line_to(x, y + 56); c.close_path()
        src(c, cols[i % 5])
        c.fill()
    # floor tiles
    src(c, "#F3E3D3")
    c.rectangle(0, FLOOR, W, H - FLOOR)
    c.fill()
    src(c, "#E3CDB8")
    rows = [FLOOR, 1110, 1180, 1270, 1390, 1540, 1730, 1960]
    for i in range(len(rows) - 1):
        y0, y1 = rows[i], rows[i + 1]
        for j in range(-8, 9):
            if (i + j) % 2:
                xa0, xa1 = 540 + j * 130, 540 + (j + 1) * 130
                k0, k1 = (y0 - 700) / 360, (y1 - 700) / 360
                c.move_to(540 + (xa0 - 540) * k0, y0)
                c.line_to(540 + (xa1 - 540) * k0, y0)
                c.line_to(540 + (xa1 - 540) * k1, y1)
                c.line_to(540 + (xa0 - 540) * k1, y1)
                c.close_path()
                c.fill()
    src(c, "#C9AD92")
    c.rectangle(0, FLOOR - 6, W, 12)
    c.fill()
    return s


def table(c, x0, x1, top, s=1.0):
    th, ph, leg = 28 * s, 80 * s, 150 * s
    src(c, "#5C6B73")
    for lx in (x0 + 40 * s, x1 - 60 * s):
        c.rectangle(lx, top + th, 20 * s, ph + leg)
    c.fill()
    src(c, "#E9C893")
    rr(c, x0, top, x1 - x0, th, 10 * s)
    c.fill()
    src(c, "#C99A5B")
    rr(c, x0 + 6 * s, top + th - 4 * s, x1 - x0 - 12 * s, ph, 8 * s)
    c.fill()
    src(c, "#B5874E")
    c.rectangle(x0 + 6 * s, top + th - 4 * s, x1 - x0 - 12 * s, 8 * s)
    c.fill()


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


# ------------------------------------------------------------------ props
def lunchbox(c, x, y, s=1.0, col="#E63946", open_=False, empty=False, lid=1.0):
    """x,y = bottom centre"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if open_:
        c.save()
        c.translate(0, -76)
        c.scale(1, max(0.05, lid))
        src(c, col)
        rr(c, -60, -78, 120, 80, 12)
        c.fill()
        src(c, "#000000", 0.15)
        rr(c, -52, -70, 104, 64, 8)
        c.fill()
        c.restore()
        src(c, "#B0BEC5" if empty else "#ECEFF1")
        rr(c, -56, -88, 112, 26, 8)
        c.fill()
        if not empty:
            circ(c, -26, -84, 20, "#E63946")
            src(c, "#5C3317"); c.set_line_width(4); c.move_to(-26, -104); c.line_to(-22, -114); c.stroke()
            c.move_to(4, -72); c.line_to(48, -72); c.line_to(26, -116); c.close_path()
            src(c, "#E8B86D"); c.fill()
            c.move_to(12, -72); c.line_to(42, -72); c.line_to(26, -104); c.close_path()
            src(c, "#FFF1D6"); c.fill()
    src(c, col)
    rr(c, -60, -76, 120, 76, 12)
    c.fill()
    src(c, "#000000", 0.12)
    c.rectangle(-60, -44, 120, 6)
    c.fill()
    if not open_:
        src(c, "#2B2D42")
        c.set_line_width(7)
        c.arc(0, -76, 22, math.pi, 2 * math.pi)
        c.stroke()
    heart(c, 0, -20, 14, "#FFFFFF", 0.85)
    c.restore()


def sandwich_half(c, x, y, s, rot):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)

    def tri(dx, dy, col, ins=0):
        c.move_to(-80 + ins + dx, -80 + ins * 2 + dy)
        c.line_to(-80 + ins + dx, 80 - ins + dy)
        c.line_to(80 - ins * 2 + dx, 80 - ins + dy)
        c.close_path()
        src(c, col)
        c.fill()
    tri(0, 8, "#D9A55B")
    tri(-6, 4, "#7CB518")
    tri(0, 0, "#FFD23F")
    tri(4, -4, "#F28482")
    tri(0, -10, "#E8B86D")
    tri(0, -10, "#FFF1D6", 9)
    c.restore()


def cookie(c, x, y, s=1.0, rot=0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    heart(c, 0, 0, 60 * s, "#C68642")
    heart(c, 0, -3 * s, 50 * s, "#E0A458")
    for dx, dy in ((-18, -14), (14, -10), (0, 6), (-6, -26), (22, -26)):
        circ(c, dx * s, dy * s, 5 * s, "#5C3317")
    c.restore()


def cookie_tin(c, x, y, s=1.0):
    """x,y bottom centre"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    cookie(c, -34, -86, 0.9, -0.25)
    cookie(c, 34, -90, 0.9, 0.25)
    src(c, "#4D96FF")
    rr(c, -90, -70, 180, 70, 16)
    c.fill()
    src(c, "#FFFFFF", 0.9)
    for i in range(5):
        circ(c, -60 + i * 30, -35, 8, "#FFFFFF", 0.8)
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


# ------------------------------------------------------------------ scene pieces
BG = None
BGK = 0.7
KS = 1.3
BACK_KIDS_X = [640, 790, 940]
BEN_X = 300
LILY_SEAT_X = 610
BEN_FEET = FT - 150 + 215 * KS
BOX_X = BEN_X + 175


def back_row(c, t, lily=True, lily_mood="happy", lily_face=0):
    feet = BT - 60 + 215 * BGK
    for i, (kx, L) in enumerate(zip(BACK_KIDS_X, KIDS_BG)):
        if i == 1:
            if lily:
                kid(c, kx, feet, t, LILY, seated=True, s=BGK, face=lily_face, mood=lily_mood, ph0=1)
            continue
        m = "laugh" if math.sin(t * 2 + i) > 0.3 else "open"
        kid(c, kx, feet, t, L, seated=True, s=BGK, face=1 if i == 0 else -1, mood=m, ph0=i)
    table(c, 540, 1060, BT, BGK)
    lunchbox(c, 690, BT + 10, 0.5, "#2EC4B6")
    lunchbox(c, 990, BT + 10, 0.5, "#FFB703")
    if lily:
        lunchbox(c, 840, BT + 10, 0.5, "#FF7AA2")


def front_table(c):
    table(c, 20, 800, FT, 1.2)


def bg(c):
    c.set_source_surface(BG, 0, 0)
    c.paint()


# ------------------------------------------------------------------ scenes
def s1(c, t):
    c.save()
    z = lerp(1.04, 1.16, ease(t / 4.0))
    camera(c, 500, 980, z)
    bg(c)
    back_row(c, t)
    kid(c, BEN_X, BEN_FEET, t, BEN, seated=True, s=KS, mood="sad")
    front_table(c)
    lunchbox(c, BOX_X, FT + 14, 1.1, "#4D96FF")
    c.restore()
    overlay(c, t, CAP[0], LAB[0], (320, 540), (320, 600, 320, 780), cap_y=CAPY)


def s2(c, t):
    c.save()
    z = lerp(1.65, 1.8, ease(t / 4.5))
    camera(c, 390, 1080, z)
    bg(c)
    back_row(c, t)
    lid = ease((t - 0.6) / 0.6)
    kid(c, BEN_X, BEN_FEET, t, BEN, seated=True, s=KS, mood="open" if t < 1.1 else "sad", face=1)
    front_table(c)
    if t < 0.6:
        lunchbox(c, BOX_X, FT + 14, 1.1, "#4D96FF")
    else:
        lunchbox(c, BOX_X, FT + 14, 1.1, "#4D96FF", open_=True, empty=True, lid=lid)
    c.restore()
    overlay(c, t, CAP[1], LAB[1], (820, 720), (800, 780, 720, 990), cap_y=CAPY)


def s3(c, t):
    c.save()
    z = lerp(1.75, 1.9, ease(t / 4.0))
    camera(c, 760, 860, z)
    bg(c)
    lf = 0 if t < 1.0 else -1
    back_row(c, t, True, "happy" if t < 1.0 else "open", lf)
    kid(c, BEN_X, BEN_FEET, t, BEN, seated=True, s=KS, mood="sad")
    front_table(c)
    lunchbox(c, BOX_X, FT + 14, 1.1, "#4D96FF", open_=True, empty=True)
    c.restore()
    overlay(c, t, CAP[2], LAB[2], (595, 470), (595, 530, 595, 740), cap_y=CAPY)


def s4(c, t):
    c.save()
    z = lerp(1.12, 1.2, ease(t / 4.5))
    camera(c, 480, 1000, z)
    bg(c)
    back_row(c, t, lily=False)
    walk_end = 2.8
    ben_face = 1 if t > 1.2 else 0
    ben_mood = "sad" if t < walk_end else "open"
    kid(c, BEN_X, BEN_FEET, t, BEN, seated=True, s=KS, mood=ben_mood, face=ben_face)
    if t < walk_end:
        lx = lerp(1250, LILY_SEAT_X, ease(t / walk_end))
        hands = kid(c, lx, FT + 150, t, LILY, walk=True, face=-1, pose="hold", mood="happy", s=KS)
        front_table(c)
        lunchbox(c, BOX_X, FT + 14, 1.1, "#4D96FF", open_=True, empty=True)
        hx_ = (hands[0][0] + hands[1][0]) / 2
        lunchbox(c, hx_, hands[0][1] + 40, 1.0, "#FF7AA2")
    else:
        kid(c, LILY_SEAT_X, BEN_FEET, t, LILY, seated=True, s=KS, face=-1, mood="happy", ph0=1)
        front_table(c)
        lunchbox(c, BOX_X - 40, FT + 14, 1.0, "#4D96FF", open_=True, empty=True)
        lunchbox(c, LILY_SEAT_X + 130, FT + 14, 1.0, "#FF7AA2", open_=True)
    c.restore()
    overlay(c, t, CAP[3], cap_y=CAPY)


def s5(c, t):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hx("#F2D4A2"))
    g.add_color_stop_rgba(1, *hx("#E0B77A"))
    c.set_source(g)
    c.paint()
    src(c, "#D4A867", 0.6)
    c.set_line_width(6)
    for i in range(9):
        y = 120 + i * 210
        c.move_to(0, y)
        c.curve_to(300, y + 30, 700, y - 30, W, y + 10)
        c.stroke()
    c.save()
    c.translate(540, 900)
    c.rotate(0.05)
    src(c, "#000000", 0.08)
    rr(c, -400, -330, 820, 680, 24)
    c.fill()
    src(c, "#FFFFFF")
    rr(c, -410, -340, 820, 680, 24)
    c.fill()
    src(c, "#FF7AA2", 0.5)
    c.set_line_width(10)
    rr(c, -380, -310, 760, 620, 16)
    c.stroke()
    c.restore()
    k = ease((t - 0.7) / 0.9)
    k2 = ease((t - 2.0) / 1.1)
    sc = 2.0
    sandwich_half(c, 540 - 14 - 110 * k, 900 + 20 * k, sc, -0.1 * k)
    sandwich_half(c, 540 + 14 + 110 * k + 120 * k2, 900 - 20 * k - 200 * k2, sc, math.pi + 0.12 * k)
    if t > 0.9:
        r = random.Random(3)
        u = t - 0.9
        for i in range(12):
            circ(c, 540 + r.uniform(-50, 50) + r.uniform(-1, 1) * u * 60, 900 + r.uniform(-140, 140) + u * 50,
                 r.uniform(5, 10), "#D9A55B", max(0, 1 - u / 2))
    overlay(c, t, CAP[4], LAB[4] if t > 2.3 else None, (830, 340), (830, 400, 810, 520), cap_y=CAPY)


def s6(c, t):
    c.save()
    z = lerp(1.75, 1.9, ease(t / 4.5))
    camera(c, 450, 1000, z)
    bg(c)
    back_row(c, t, lily=False)
    m = "laugh" if (t % 1.6) < 0.8 else "open"
    hb = kid(c, BEN_X, BEN_FEET, t, BEN, seated=True, s=KS, mood=m, face=1, pose="hold")
    kid(c, LILY_SEAT_X, BEN_FEET, t, LILY, seated=True, s=KS, face=-1,
        mood="laugh" if m == "open" else "open", ph0=1)
    front_table(c)
    lunchbox(c, BEN_X - 150, FT + 14, 1.0, "#4D96FF", open_=True, empty=True)
    lunchbox(c, LILY_SEAT_X + 140, FT + 14, 1.0, "#FF7AA2", open_=True)
    sandwich_half(c, (hb[0][0] + hb[1][0]) / 2, hb[0][1] - 20, 0.6, -0.3 + math.sin(t * 2) * 0.05)
    c.restore()
    hearts_up(c, t, 1350, 5)
    overlay(c, t, CAP[5], LAB[5], (270, 420), (270, 480, 270, 640), cap_y=CAPY)


def s7(c, t):
    c.save()
    z = lerp(1.25, 1.35, ease(t / 5.5))
    camera(c, 450, 1000, z)
    bg(c)
    back_row(c, t, lily=False)
    give = ease((t - 0.5) / 1.0)
    hb = kid(c, BEN_X, BEN_FEET, t, BEN, seated=True, s=KS, mood="laugh" if t > 2 else "open", face=1,
             pose="hold")
    kid(c, LILY_SEAT_X, BEN_FEET, t, LILY, seated=True, s=KS, face=-1, mood="laugh" if t > 2.0 else "open",
        pose="cheer" if t > 2.0 else "stand", ph0=1)
    front_table(c)
    lunchbox(c, BEN_X - 150, FT + 14, 1.0, "#4D96FF", open_=True)
    lunchbox(c, LILY_SEAT_X + 140, FT + 14, 1.0, "#FF7AA2", open_=True)
    hcx = (hb[0][0] + hb[1][0]) / 2
    cookie_tin(c, lerp(hcx, 455, give), lerp(hb[0][1] + 40, FT + 10, give), 1.15)
    c.restore()
    if t > 2.0:
        hearts_up(c, t - 2.0, 1300, 9, 7)
    if t > 0.7:
        a = min(1, (t - 0.7) / 0.2)
        put(c, LAB[6], 540, 420, 0.8 + 0.2 * back_out((t - 0.7) / 0.3), a)
        arrow(c, 540, 480, 540, 1060, a=a)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("IT WAS HIS FIRST", WHT), ("DAY AT A NEW", WHT), ("SCHOOL*", YEL)]),
    caption_img([("AND HE FORGOT", WHT), ("HIS LUNCH*", YEL)]),
    caption_img([("BUT ONE GIRL", WHT), ("NOTICED HIM*", YEL)]),
    caption_img([("SHE WALKED OVER", WHT), ("AND SAT WITH HIM*", YEL)], size=76),
    caption_img([("THEN SHE SPLIT HER", WHT), ("SANDWICH IN HALF*", YEL)], size=74),
    caption_img([("HE FINALLY", WHT), ("SMILED*", YEL)]),
    caption_img([("NOW HE BRINGS", WHT), ("COOKIES FOR TWO*", YEL)], size=78),
]
LAB = [label_img("*new kid*"), label_img("*empty*"), label_img("*lily*"), None,
       label_img("*his half*"), label_img("*his reaction*"), label_img("*heart cookies*")]

SCENES = [("l1", 4.0, s1), ("l2", 4.5, s2), ("l3", 4.0, s3), ("l4", 4.5, s4), ("l5", 4.5, s5),
          ("l6", 4.5, s6), ("l7", 5.5, s7)]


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
    BG = cafeteria()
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
