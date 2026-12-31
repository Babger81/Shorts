"""Story: they brought new year's eve to grandma's window.
Grandma Lou, 84, has a cold on New Year's Eve and has to stay home alone, so her armchair at the
family party is empty. Mia, 8, has a big idea: she makes a giant "HAPPY NEW YEAR GRANDMA!" sign.
The whole family walks through the snow with the sign and balloons and stands outside Grandma's
window. Grandma can't believe it; they count down to midnight together through the glass while
the town fireworks go off, and she says it was her best New Year ever.
Usage: python3 new-years-eve-at-grandmas-window.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_nye")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "new-years-eve-at-grandmas-window"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")              # kid(), adult(), hearts_up(), label_at(), scr(), text_surface()
TR = _load("a-little-tree-for-mrs-june")  # night street with grandma's house, glass(), frame(), table()
SC = _load("scarf-for-the-mailman")       # beanie(), armchair_back/front()
BA = _load("he-gave-her-his-balloon")     # balloon()
SW = TR.SW
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, text_surface = (LS.kid, LS.adult, LS.hearts_up, LS.label_at,
                                                       LS.scr, LS.text_surface)

CAPY = 1680
FEET = TR.FEET        # 1430 sidewalk feet
JWIN = TR.JWIN        # grandma's window (615, 800, 250, 230)

LOU = dict(skin="#F1C27D", hair="#EDEDED", shirt="#C77DFF", pants="#4A4E69", style="bun", glasses=True)
MIA = dict(skin="#E0AC69", hair="#3B2A20", shirt="#E63946", stripe="#FFFFFF", pants="#3D405B", bow="#FFE135")
BEN = dict(skin="#E0AC69", hair="#3B2A20", shirt="#4D96FF", stripe="#BDE0FE", pants="#2B3A55", boy=True)
DAD = dict(skin="#E0AC69", hair="#2B1B17", shirt="#2A9D8F", pants="#3D405B")
MOM = dict(skin="#F1C27D", hair="#A0522D", shirt="#F4A261", pants="#3D405B", style="long")
BCOLS = ["#FFD166", "#FF6B8B", "#4D96FF", "#B388EB"]
FW_COLS = ["#FFD166", "#FF6B8B", "#4CC9F0", "#B5E48C", "#F15BB5", "#FFFFFF"]


def cap(lines, size=84):
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


# ------------------------------------------------------------------ helpers
def shawl(c, x, feet, s, col="#FFB4A2"):
    src(c, col)
    c.move_to(x - 62 * s, feet - 380 * s)
    c.curve_to(x - 40 * s, feet - 300 * s, x + 40 * s, feet - 300 * s, x + 62 * s, feet - 380 * s)
    c.line_to(x + 50 * s, feet - 395 * s)
    c.line_to(x - 50 * s, feet - 395 * s)
    c.close_path()
    c.fill()


def red_nose(c, x, feet, s, face=0):
    circ(c, x + face * 8 * s, feet - 430 * s + 26 * s, 9 * s, "#F25C54")


def mug(c, x, y, s=1.0, t=0.0):
    src(c, "#FFFFFF")
    rr(c, x - 22 * s, y - 30 * s, 44 * s, 52 * s, 8 * s)
    c.fill()
    c.set_line_width(7 * s)
    c.arc(x + 24 * s, y - 4 * s, 12 * s, -math.pi / 2, math.pi / 2)
    c.stroke()
    src(c, "#E63946")
    heart(c, x, y - 4 * s, 10 * s, "#E63946")
    src(c, "#FFFFFF", 0.6)
    c.set_line_width(4 * s)
    for k in (-1, 1):
        c.move_to(x + k * 8 * s, y - 40 * s)
        c.curve_to(x + k * 8 * s + math.sin(t * 3 + k) * 8, y - 60 * s, x + k * 8 * s - 8, y - 70 * s,
                   x + k * 8 * s, y - 86 * s)
        c.stroke()


def lou_window(c, t, mood="busy", wave=False, sign=0.0, cold=True):
    """grandma inside her lit window; sign = 0..1 holding up her own LOVE YOU sign"""
    wx, wy, ww, wh = JWIN
    TR.glass(c, JWIN, True)
    c.save()
    c.rectangle(wx, wy, ww, wh)
    c.clip()
    s = 0.62
    gx, gf = wx + ww / 2, wy + 115 + 430 * s
    adult(c, gx, gf, t, LOU, s=s, mood=mood, face=0)
    shawl(c, gx, gf, s)
    if cold:
        red_nose(c, gx, gf, s)
    if mood == "busy" and sign == 0:
        mug(c, gx + 60, wy + wh - 30, 0.9, t)
    if mood == "laugh":  # happy tears
        for sd in (-1, 1):
            src(c, "#7CC4EE")
            ex, ey = gx + sd * 24 * s + 14 * sd, gf - 430 * s + 30 * s
            c.move_to(ex, ey)
            c.curve_to(ex - 8, ey + 18, ex + 8, ey + 18, ex, ey)
            c.fill()
    if wave:
        hx_, hy_ = wx + 210, wy + 60 + math.sin(t * 7) * 10
        src(c, LOU["shirt"])
        c.set_line_width(15)
        c.move_to(wx + 175, wy + 150)
        c.line_to(hx_, hy_)
        c.stroke()
        circ(c, hx_, hy_, 11, LOU["skin"])
    if sign > 0:
        k = back_out(min(1, sign))
        sy = lerp(wy + wh + 80, wy + wh - 62, k)
        src(c, "#FFF6D5")
        rr(c, wx + 22, sy, ww - 44, 66, 10)
        c.fill()
        src(c, "#E63946")
        c.set_line_width(4)
        rr(c, wx + 22, sy, ww - 44, 66, 10)
        c.stroke()
        c.set_source_surface(LOVE, wx + ww / 2 - LOVE.get_width() / 2, sy + 33 - LOVE.get_height() / 2)
        c.paint()
        for sd in (-1, 1):
            circ(c, wx + ww / 2 + sd * 70, sy + 6, 11, LOU["skin"])
    c.restore()
    TR.frame(c, JWIN)


def grandma_house_lit(c, t):
    x0, x1, top = 570, 1070, 720
    TR.bulb_string(c, TR.roof_line(x0, x1, top, top - 190), t, seed=3)


def street(c, t, mood="busy", wave=False, sign=0.0, lights=False):
    c.set_source_surface(TR.BG, 0, 0)
    c.paint()
    if lights:
        grandma_house_lit(c, t)
    lou_window(c, t, mood=mood, wave=wave, sign=sign)


def big_sign(c, x0, y0, w, h, reveal=1.0):
    src(c, "#000000", 0.2)
    rr(c, x0 + 6, y0 + 8, w, h, 14)
    c.fill()
    src(c, "#FFFDF4")
    rr(c, x0, y0, w, h, 14)
    c.fill()
    src(c, "#FF6B8B")
    c.set_line_width(6)
    rr(c, x0, y0, w, h, 14)
    c.stroke()
    c.save()
    c.rectangle(x0, y0, w * reveal, h)
    c.clip()
    sc = min((w - 30) / SIGN1.get_width(), (h * 0.42) / SIGN1.get_height())
    for i, surf in enumerate((SIGN1, SIGN2)):
        c.save()
        c.translate(x0 + w / 2, y0 + h * (0.3 + 0.42 * i))
        c.scale(sc, sc)
        c.set_source_surface(surf, -surf.get_width() / 2, -surf.get_height() / 2)
        c.paint()
        c.restore()
    for i in range(3):
        heart(c, x0 + 26 + i * 18, y0 + h - 22, 8, "#FF6B8B")
        heart(c, x0 + w - 26 - i * 18, y0 + h - 22, 8, "#FF6B8B")
    c.restore()


def kid_pair_with_sign(c, x, t, walk=False, mood="laugh", pose="reach"):
    """Mia (left) and Ben (right) carrying the big sign between them, facing camera-ish."""
    lift = 0
    if walk:
        lift = abs(math.sin(t * 9)) * 10
    ben_s = 0.85
    kid(c, x, FEET, t, MIA, pose=pose, face=1, walk=walk, mood=mood)
    SC.beanie(c, x, FEET - (abs(math.sin(t * 9)) * 12 if walk else 0), 1.0, "#FFE135")
    kid(c, x + 330, FEET, t, BEN, pose=pose, face=-1, walk=walk, mood=mood, s=ben_s, ph0=1.3)
    SC.beanie(c, x + 330, FEET - (abs(math.sin(t * 9 + 1.3)) * 12 if walk else 0), ben_s, "#4CC9F0")
    sx0, sy0 = x + 20, FEET - 300 - lift
    big_sign(c, sx0, sy0, 290, 150)
    circ(c, sx0 + 12, sy0 + 70, 14, MIA["skin"])
    circ(c, sx0 + 278, sy0 + 80, 13, BEN["skin"])


def dad_with_balloons(c, x, t, walk=False, mood="laugh", face=1):
    hands = adult(c, x, FEET, t, DAD, walk=walk, face=face, mood=mood)
    hx_, hy_ = hands[1] if face >= 0 else hands[0]
    for i, col in enumerate(BCOLS[:3]):
        bx = hx_ + (i - 1) * 70 + math.sin(t * 2 + i) * 8
        by = hy_ - 380 - (i % 2) * 60
        BA.balloon(c, hx_, hy_, bx, by, col, s=0.8, t=t + i)
    circ(c, hx_, hy_, 14, DAD["skin"])
    return hands


def firework(c, x, y, t, t0, col, r=160, seed=1):
    u = t - t0
    if u <= 0 or u > 1.6:
        return
    if u < 0.35:  # rising trail
        k = u / 0.35
        src(c, "#FFF3B0", 0.8)
        c.set_line_width(5)
        c.move_to(x, y + 400 * (1 - k) + 60)
        c.line_to(x, y + 400 * (1 - k))
        c.stroke()
        return
    v = (u - 0.35) / 1.25
    rad = r * ease(min(1, v * 1.6))
    a = max(0, 1 - v)
    n = 16
    for i in range(n):
        ang = i * 2 * math.pi / n + seed
        px, py = x + math.cos(ang) * rad, y + math.sin(ang) * rad + v * v * 40
        src(c, col, a)
        c.set_line_width(6)
        c.move_to(x + math.cos(ang) * rad * 0.55, y + math.sin(ang) * rad * 0.55 + v * v * 30)
        c.line_to(px, py)
        c.stroke()
        circ(c, px, py, 7, col, a)
        circ(c, x + math.cos(ang + 0.2) * rad * 0.75, y + math.sin(ang + 0.2) * rad * 0.75, 4, "#FFFFFF", a)
    rg = cairo.RadialGradient(x, y, 5, x, y, r * 1.3)
    rg.add_color_stop_rgba(0, *hx(col, 0.25 * a))
    rg.add_color_stop_rgba(1, *hx(col, 0))
    c.set_source(rg)
    c.arc(x, y, r * 1.3, 0, 2 * math.pi)
    c.fill()


def bunting(c, x0, x1, y, sag=50):
    src(c, "#7A4E33")
    c.set_line_width(3)
    c.move_to(x0, y)
    c.curve_to(x0 + (x1 - x0) * 0.3, y + sag, x0 + (x1 - x0) * 0.7, y + sag, x1, y)
    c.stroke()
    n = 9
    for i in range(n):
        u = (i + 0.5) / n
        px = lerp(x0, x1, u)
        py = y + sag * 4 * u * (1 - u) * 0.75
        src(c, BCOLS[i % 4] if i % 2 else "#FFFFFF")
        c.move_to(px - 22, py)
        c.line_to(px + 22, py)
        c.line_to(px, py + 46)
        c.close_path()
        c.fill()


def lightbulb(c, x, y, t, t0):
    if t < t0:
        return
    k = max(0.02, back_out(min(1, (t - t0) / 0.35)))
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    rg = cairo.RadialGradient(0, 0, 10, 0, 0, 110)
    rg.add_color_stop_rgba(0, *hx("#FFE135", 0.6))
    rg.add_color_stop_rgba(1, *hx("#FFE135", 0))
    c.set_source(rg)
    c.arc(0, 0, 110, 0, 2 * math.pi)
    c.fill()
    circ(c, 0, 0, 46, "#FFE135")
    src(c, "#ADB5BD")
    rr(c, -22, 40, 44, 36, 8)
    c.fill()
    src(c, "#2B2D42")
    c.set_line_width(5)
    c.arc(0, 0, 46, 0, 2 * math.pi)
    c.stroke()
    src(c, "#FFFFFF", 0.8)
    c.arc(-14, -12, 16, math.pi, 1.6 * math.pi)
    c.stroke()
    c.restore()


def crayon(c, x, y, rot, col="#FF6B8B"):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    src(c, col)
    rr(c, -8, -50, 16, 60, 4)
    c.fill()
    c.move_to(-8, 10); c.line_to(8, 10); c.line_to(0, 26); c.close_path(); c.fill()
    src(c, "#FFFFFF", 0.6)
    c.rectangle(-8, -30, 16, 10)
    c.fill()
    c.restore()


# ------------------------------------------------------------------ scenes
def n1(c, t):
    z = lerp(1.35, 1.7, ease(t / 4.5))
    cx, cy = 740, 950
    c.save()
    camera(c, cx, cy, z)
    street(c, t)
    c.restore()
    SNOW.draw(c, t)
    wx, wy = scr(JWIN[0] + JWIN[2] / 2, JWIN[1] + 70, cx, cy, z)
    label_at(c, t, LAB[0], 300, 380, wx - 40, wy - 40, t0=1.0)
    overlay(c, t, CAP[0], cap_y=CAPY)


CHAIR_X, SEAT = 760, 1180


def party_room(c, t, cheer=False):
    c.set_source_surface(LIVING, 0, 0)
    c.paint()
    bunting(c, 60, 1020, 300, 70)
    for i, (bx, by) in enumerate(((120, 640), (960, 600), (1010, 700))):
        BA.balloon_float(c, bx, by + math.sin(t * 2 + i) * 8, BCOLS[i], 0.8, t + i)


def n2(c, t):
    z = lerp(1.05, 1.15, ease(t / 4.5))
    cx, cy = 540, 1100
    c.save()
    camera(c, cx, cy, z)
    party_room(c, t)
    adult(c, 150, 1500, t, MOM, face=1, mood="happy")
    adult(c, 330, 1510, t, DAD, face=1, mood="happy")
    SC.armchair_back(c, CHAIR_X, SEAT)
    SC.armchair_front(c, CHAIR_X, SEAT)
    kid(c, 520, 1530, t, MIA, face=1, mood="worried")
    c.restore()
    ax, ay = scr(CHAIR_X, SEAT - 150, cx, cy, z)
    label_at(c, t, LAB[1], 820, 560, ax + 20, ay - 30, t0=0.8)
    mx, my = scr(520, 1530 - 360, cx, cy, z)
    label_at(c, t, LAB[2], 300, 700, mx - 20, my - 10, t0=1.8)
    overlay(c, t, CAP[1], cap_y=CAPY)


def n3(c, t):
    z = lerp(1.15, 1.25, ease(t / 4.5))
    cx, cy = 540, 1100
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(KITCHEN, 0, 0)
    c.paint()
    kid(c, 300, 1385, t, MIA, face=1, mood="laugh" if t > 1.0 else "open")
    TR.table(c)
    # sign propped on the table, letters appearing
    rev = min(1, max(0.0, (t - 0.8) / 2.6))
    big_sign(c, 430, TR.TABLE_TOP - 300, 470, 290, reveal=rev)
    hx_ = 430 + 470 * rev
    crayon(c, min(hx_, 880), TR.TABLE_TOP - 150 + math.sin(t * 14) * 14, 0.5)
    circ(c, min(hx_, 880) - 6, TR.TABLE_TOP - 190 + math.sin(t * 14) * 14, 15, MIA["skin"])
    for i, col in enumerate(("#4D96FF", "#FFD166", "#06D6A0")):
        crayon(c, 200 + i * 40, TR.TABLE_TOP - 6, 1.57, col)
    c.restore()
    lightbulb(c, 260, 640, t, 0.4)
    overlay(c, t, CAP[2], cap_y=CAPY)


def n4(c, t):
    z = 1.12
    k = ease(min(1, t / 4.5))
    x = lerp(-120, 320, k)
    cx, cy = x + 10, 1100
    c.save()
    camera(c, cx, cy, z)
    street(c, t)
    adult(c, x - 330, FEET, t, MOM, walk=True, face=1, mood="laugh", ph0=0.6)
    dad_with_balloons(c, x - 160, t, walk=True, face=1)
    kid_pair_with_sign(c, x + 20, t, walk=True)
    c.restore()
    SNOW.draw(c, t + 5)
    overlay(c, t, CAP[3], cap_y=CAPY)


FAM_X = 300  # family positions in front of grandma's house


def family_front(c, t, pose="reach", mood="laugh"):
    adult(c, FAM_X - 60, FEET, t, MOM, face=1, mood=mood)
    dad_with_balloons(c, FAM_X + 110, t, face=1, mood=mood)
    kid_pair_with_sign(c, FAM_X + 300, t, pose=pose, mood=mood)


def n5(c, t):
    z = lerp(1.15, 1.25, ease(t / 4.5))
    cx, cy = 690, 1050
    c.save()
    camera(c, cx, cy, z)
    happy = t > 1.4
    street(c, t, mood="laugh" if happy else "open", wave=happy, lights=False)
    family_front(c, t)
    c.restore()
    SNOW.draw(c, t + 9)
    if happy:
        hearts_up(c, t - 1.4, y0=900, n=7, seed=4, x0=560, x1=1000)
    wx, wy = scr(JWIN[0] + JWIN[2] / 2 + 20, JWIN[1] + 90, cx, cy, z)
    label_at(c, t, LAB[3], 780, 400, wx + 10, wy - 40, t0=1.6)
    overlay(c, t, CAP[4], cap_y=CAPY)


def n6(c, t):
    z = 1.0
    cx, cy = 540, 960
    c.save()
    camera(c, cx, cy, z)
    street(c, t, mood="laugh", wave=t > 3.0, lights=t > 3.0)
    family_front(c, t, pose="cheer" if t > 3.0 else "reach", mood="laugh" if t > 3.0 else "open")
    c.restore()
    for i, (fx, fy, t0) in enumerate(((300, 300, 3.0), (780, 240, 3.25), (540, 420, 3.6), (180, 520, 3.9),
                                      (900, 470, 4.1))):
        firework(c, fx, fy, t, t0, FW_COLS[i % len(FW_COLS)], r=150 + 20 * (i % 2), seed=i)
    for i, num in enumerate(NUMS):
        t0 = 0.4 + i * 0.85
        if t0 <= t < t0 + 0.85:
            u = t - t0
            put(c, num, 540, 560, 0.5 + 0.6 * back_out(min(1, u / 0.25)), min(1, u / 0.1) * (1 - max(0, u - 0.65) / 0.2))
    if t > 3.0:
        put(c, HNY, 540, 560, 0.6 + 0.4 * back_out(min(1, (t - 3.0) / 0.3)), min(1, (t - 3.0) / 0.15))
    SNOW_L.draw(c, t)
    overlay(c, t, CAP[5], cap_y=CAPY)


def n7(c, t):
    z = lerp(1.75, 1.5, ease(t / 4.5))
    cx, cy = 740, 880
    c.save()
    camera(c, cx, cy, z)
    street(c, t, mood="laugh", sign=max(0, (t - 0.6) / 0.5), lights=True)
    c.restore()
    for i, (fx, fy, t0) in enumerate(((220, 260, 0.1), (860, 220, 0.9), (520, 180, 1.8), (240, 420, 2.6),
                                      (880, 400, 3.3))):
        firework(c, fx, fy, t, t0, FW_COLS[(i + 2) % len(FW_COLS)], r=140, seed=i * 2)
    hearts_up(c, t, y0=1350, n=6, seed=12, x0=40, x1=330)
    hearts_up(c, t, y0=1350, n=5, seed=13, x0=800, x1=1040)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    cap([("GRANDMA LOU HAD", WHT), ("A COLD ON", WHT), ("NEW YEAR'S EVE*", YEL)]),
    cap([("SO SHE HAD TO MISS", WHT), ("THE FAMILY PARTY*", YEL)]),
    cap([("THEN MIA HAD", WHT), ("A BIG IDEA*", YEL)]),
    cap([("SO THE WHOLE FAMILY", WHT), ("WALKED TO", WHT), ("HER WINDOW*", YEL)]),
    cap([("GRANDMA COULDN'T", WHT), ("BELIEVE IT*", YEL)]),
    cap([("THEY COUNTED DOWN", WHT), ("TO MIDNIGHT", WHT), ("TOGETHER*", YEL)]),
    cap([("SHE SAID IT WAS HER", WHT), ("BEST NEW YEAR EVER*", YEL)]),
]
LAB = [label_img("*grandma lou, 84*"), label_img("*grandma's chair*"), label_img("*mia, 8*"),
       label_img("*happy tears*")]

SCENES = [("n1", 4.5, n1), ("n2", 4.5, n2), ("n3", 4.5, n3), ("n4", 4.5, n4), ("n5", 4.5, n5),
          ("n6", 5.0, n6), ("n7", 4.5, n7)]

MUSIC = dict(bpm=88, dur=32.0,
             prog=[[57, 60, 64, 69], [53, 57, 60, 65], [60, 64, 67, 72], [55, 59, 62, 67]],
             mel=[76, 72, 74, 76, 79, 76, 74, 72, 72, 69, 72, 74, 77, 76, 74, 72,
                  76, 79, 81, 79, 76, 74, 72, 74, 74, 76, 77, 76, 74, 71, 72, 74])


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


SIGN1 = text_surface("HAPPY NEW YEAR", 64, "#E63946", path=HAND)
SIGN2 = text_surface("GRANDMA!", 72, "#4D96FF", path=HAND)
LOVE = text_surface("LOVE YOU!", 34, "#E63946", path=HAND)
NUMS = [text_surface(n, 260, "#FFE135", stroke=14) for n in ("3", "2", "1")]
HNY = text_surface("HAPPY NEW YEAR!", 92, "#FFFFFF", stroke=10)
KITCHEN = TR.KITCHEN
LIVING = TR.LIVING
SNOW = SW.Snow(55, 7)
SNOW_L = SW.Snow(25, 3)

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
