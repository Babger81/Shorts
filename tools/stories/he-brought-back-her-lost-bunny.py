"""Story: he raced two blocks to bring back her bunny.
Little Pia's favorite toy bunny, Mr. Hops, bounces out of her stroller on the sidewalk and her mom
doesn't notice. Kai, 9, on his scooter sees it happen, picks it up and races after them two blocks.
He reaches them just as Pia starts crying; her whole face lights up. Now every morning Pia and
Mr. Hops wave at Kai from her window as he scoots past.
Usage: python3 he-brought-back-her-lost-bunny.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_bunny")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-brought-back-her-lost-bunny"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), adult(), house(), hearts_up(), label_at(), text_surface()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up = LS.kid, LS.adult, LS.hearts_up

CAPY = 1660
YG = 1330            # sidewalk top
FEET = 1420          # feet line on the sidewalk
WW = 3600            # world width (the street scrolls)
CROSS = (1350, 2450)  # x of the two cross streets ("blocks")

KAI = dict(skin="#8D5524", hair="#1B1212", shirt="#4D96FF", stripe="#FFFFFF", pants="#2F3E46", boy=True)
MOM = dict(skin="#E0AC69", hair="#2B1B17", shirt="#FF8C42", pants="#3D405B", style="bun")
PIA = dict(skin="#E0AC69", hair="#2B1B17", shirt="#FFD166", bow="#FF6B8B")


# ------------------------------------------------------------------ camera for the wide street
def cam(c, cx, cy, z):
    cx = min(max(cx, W / (2 * z)), WW - W / (2 * z))
    cy = min(max(cy, H / (2 * z)), H - H / (2 * z))
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-cx, -cy)
    return cx, cy


def to_scr(x, y, cx, cy, z):
    cx = min(max(cx, W / (2 * z)), WW - W / (2 * z))
    cy = min(max(cy, H / (2 * z)), H - H / (2 * z))
    return (x - cx) * z + W / 2, (y - cy) * z + H / 2


def label_at(c, t, lab, lx, ly, tx, ty, t0=0.7):
    LS.label_at(c, t, lab, lx, ly, tx, ty, t0)


# ------------------------------------------------------------------ background
PIA_WIN = (0, 0, 0, 0)


def wide_bg():
    global PIA_WIN
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, WW, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, YG)
    for o, col in ((0, "#4FB3E8"), (0.6, "#9BE0F5"), (1, "#E0F7FF")):
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    for sx in (700, 2900):
        rg = cairo.RadialGradient(sx, 300, 40, sx, 300, 420)
        rg.add_color_stop_rgba(0, *hx("#FFF4B0", 0.9))
        rg.add_color_stop_rgba(1, *hx("#FFF4B0", 0))
        c.set_source(rg)
        c.paint()
    circ(c, 700, 300, 90, "#FFF4B0")
    rnd = random.Random(3)
    for i in range(10):
        cx, cy, sc = rnd.uniform(0, WW), rnd.uniform(200, 560), rnd.uniform(0.6, 1.0)
        for dx, dy, r in ((0, 0, 50), (50, -20, 62), (105, 5, 46), (50, 22, 46)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.85)
    lawn = YG - 120
    walls = [("#B5E2FA", "#5A7D9A"), ("#FFD6E0", "#C0574A"), ("#FFF1C1", "#8D6E63"),
             ("#CDEAC0", "#3D7A5A"), ("#E4D4F4", "#6A4C93")]
    x, i = 20, 0
    while x < WW - 300:
        if any(cx_ - 300 < x + 200 < cx_ + 260 for cx_ in CROSS):
            x += 140
            continue
        w = 420 + (i % 2) * 40
        wall, roof = walls[i % len(walls)]
        LS.house(c, x, w, 400, wall, roof, lawn)
        if 2500 < x < 3200 and PIA_WIN == (0, 0, 0, 0):
            PIA_WIN = (x + 40, lawn - 400 + 60, 230, 200)
        R.tree(c, x + w + 70, lawn, 200, ["#5DB443", "#6FBF4F", "#4E9F3D"], rnd)
        x += w + 160
        i += 1
    src(c, "#8BCF6A")
    c.rectangle(0, lawn, WW, 120)
    c.fill()
    # picket fence (gaps at the cross streets)
    for x in range(0, WW, 56):
        if any(abs(x + 16 - cx_) < 190 for cx_ in CROSS):
            continue
        src(c, "#FFFFFF")
        c.move_to(x, lawn + 116)
        c.line_to(x, lawn + 10)
        c.line_to(x + 16, lawn - 8)
        c.line_to(x + 32, lawn + 10)
        c.line_to(x + 32, lawn + 116)
        c.close_path()
        c.fill()
        c.rectangle(x, lawn + 40, 56, 14)
        c.rectangle(x, lawn + 80, 56, 14)
        c.fill()
    # cross streets
    for cx_ in CROSS:
        src(c, "#5C6770")
        c.move_to(cx_ - 150, YG - 4); c.line_to(cx_ - 110, lawn); c.line_to(cx_ + 110, lawn)
        c.line_to(cx_ + 150, YG - 4); c.close_path(); c.fill()
        src(c, "#FFE135")
        for k in range(3):
            c.rectangle(cx_ - 4, lawn + 8 + k * 40, 8, 22)
        c.fill()
        src(c, "#5C6770")
        c.rectangle(cx_ - 150, YG - 4, 300, 150)
        c.fill()
    # sidewalk
    src(c, "#E7E1D6")
    c.rectangle(0, YG - 4, WW, 150)
    c.fill()
    src(c, "#CFC7B8")
    c.set_line_width(4)
    for x in range(80, WW, 170):
        c.move_to(x, YG - 4)
        c.line_to(x - 24, YG + 146)
    c.stroke()
    for cx_ in CROSS:  # zebra crossing over the side street
        src(c, "#5C6770")
        c.rectangle(cx_ - 150, YG - 4, 300, 150)
        c.fill()
        src(c, "#FFFFFF")
        for k in range(6):
            c.rectangle(cx_ - 140 + k * 50, YG + 6, 30, 130)
        c.fill()
        # street sign
        src(c, "#6C757D")
        c.rectangle(cx_ - 196, YG - 330, 12, 330)
        c.fill()
        src(c, "#2A9D8F")
        rr(c, cx_ - 290, YG - 360, 200, 56, 8)
        c.fill()
    src(c, "#BDB6A8")
    c.rectangle(0, YG + 146, WW, 18)
    c.fill()
    g = cairo.LinearGradient(0, YG + 164, 0, H)
    g.add_color_stop_rgba(0, *hx("#7CCB5B"))
    g.add_color_stop_rgba(1, *hx("#5DB443"))
    c.set_source(g)
    c.rectangle(0, YG + 164, WW, H)
    c.fill()
    for i in range(110):
        x, y = rnd.uniform(0, WW), rnd.uniform(YG + 220, H)
        src(c, "#4E9F3D", 0.8)
        c.set_line_width(5)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx in (-10, 0, 10):
            c.move_to(x, y)
            c.line_to(x + dx * 1.5, y - 22)
        c.stroke()
    for k, cx_ in enumerate(CROSS):
        ts = LS.text_surface(["OAK ST", "ELM ST"][k], 34, "#FFFFFF")
        c.set_source_surface(ts, cx_ - 190 - ts.get_width() / 2 + 0, YG - 352)
        c.paint()
    return s


# ------------------------------------------------------------------ props & characters
def bunny(c, x, y, s=1.0, rot=0.0, wave=0.0):
    """toy bunny; (x, y) = centre of body"""
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    for sd in (-1, 1):  # ears
        c.save()
        c.translate(sd * 16, -78)
        c.rotate(sd * 0.18)
        c.save(); c.scale(0.42, 1); circ(c, 0, -30, 34, "#F8F4F0"); c.restore()
        c.save(); c.scale(0.22, 1); circ(c, 0, -28, 30, "#FFB5C5"); c.restore()
        c.restore()
    c.save(); c.scale(1, 1.05); circ(c, 0, 10, 40, "#F8F4F0"); c.restore()
    circ(c, 0, -46, 36, "#F8F4F0")
    circ(c, 0, 20, 22, "#FFE3EA")  # belly
    for sd in (-1, 1):
        circ(c, sd * 13, -50, 5.5, "#2B2D42")
        circ(c, sd * 24, -36, 7, "#FFB5C5", 0.8)
    circ(c, 0, -40, 5, "#FF8FA3")
    # paws (one can wave)
    circ(c, -38, 0, 13, "#F8F4F0")
    circ(c, 38 + wave * 6, 0 - wave * 40, 13, "#F8F4F0")
    for sd in (-1, 1):
        circ(c, sd * 20, 52, 15, "#F8F4F0")
    # bow
    src(c, "#4D96FF")
    c.move_to(0, -12); c.line_to(-18, -22); c.line_to(-18, -2); c.close_path()
    c.move_to(0, -12); c.line_to(18, -22); c.line_to(18, -2); c.close_path()
    c.fill()
    circ(c, 0, -12, 5, "#3A7BD5")
    c.restore()


def toddler(c, x, y, t, mood="happy", s=1.0, hug=False, face=1):
    """head centre (x, y); torso drawn below (cropped by stroller or window)"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    src(c, PIA["shirt"])
    rr(c, -46, 30, 92, 110, 34)
    c.fill()
    circ(c, -43, 4, 11, PIA["skin"])
    circ(c, 43, 4, 11, PIA["skin"])
    circ(c, 0, 0, 46, PIA["skin"])
    src(c, PIA["hair"])
    c.arc(0, -6, 47, math.pi * 1.05, math.pi * 1.95)
    c.close_path()
    c.fill()
    circ(c, 0, -52, 14, PIA["hair"])  # top curl
    circ(c, 14, -56, 8, PIA["bow"])
    circ(c, -14, -56, 8, PIA["bow"])
    ex = face * 6
    if mood in ("cry", "laugh"):
        src(c, "#2B2D42")
        c.set_line_width(5)
        for sd in (-1, 1):
            if mood == "laugh":
                c.arc(ex + sd * 17, 10, 7, math.pi * 1.1, math.pi * 1.9)
            else:
                c.arc(ex + sd * 17, 4, 7, math.pi * 0.1, math.pi * 0.9)
            c.stroke()
    else:
        for sd in (-1, 1):
            circ(c, ex + sd * 17, 8, 7, "#2B2D42")
            circ(c, ex + sd * 17 + 2, 5, 2.4, "#FFFFFF")
    if mood != "cry":
        circ(c, ex - 28, 24, 9, "#F28482", 0.6)
        circ(c, ex + 28, 24, 9, "#F28482", 0.6)
    src(c, "#7A3E2B")
    if mood == "cry":
        c.save(); c.translate(ex, 28); c.scale(1, 0.8); c.arc(0, 0, 13, 0, 2 * math.pi); c.restore()
        c.fill()
        src(c, "#7CC4EE")
        for sd in (-1, 1):
            ty = 12 + (t * 60 + sd * 15) % 40
            c.move_to(ex + sd * 22, ty)
            c.curve_to(ex + sd * 22 - 7, ty + 12, ex + sd * 22 + 7, ty + 12, ex + sd * 22, ty)
            c.fill()
    elif mood == "laugh":
        c.arc(ex, 22, 11, 0, math.pi)
        c.close_path()
        c.fill()
    else:
        c.set_line_width(4)
        c.arc(ex, 20, 9, 0.15 * math.pi, 0.85 * math.pi)
        c.stroke()
    c.restore()


def stroller(c, x, ground, t, s=1.0, spin=1.0, kid_mood="happy", has_bunny=True, hug=False):
    """x = handle side (rear); faces right. Returns handle point."""
    c.save()
    c.translate(x, ground)
    c.scale(s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    # frame
    src(c, "#495057")
    c.set_line_width(9)
    c.move_to(0, -205); c.line_to(40, -110); c.line_to(60, -30)
    c.move_to(40, -110); c.line_to(215, -40)
    c.stroke()
    # hood (back half)
    src(c, "#2A9D8F")
    c.move_to(40, -150)
    c.curve_to(40, -290, 170, -300, 175, -175)
    c.line_to(140, -170)
    c.curve_to(130, -250, 70, -245, 72, -150)
    c.close_path()
    c.fill()
    # child
    toddler(c, 140, -248, t, mood=kid_mood, s=0.85)
    if has_bunny and not hug:
        bunny(c, 205, -250, 0.55, rot=0.25 + math.sin(t * 5) * 0.08)
        circ(c, 192, -232, 10, PIA["skin"])
    if hug:
        bunny(c, 200, -215, 0.6, rot=0.3 + math.sin(t * 4) * 0.06)
        for sd in (-1, 1):
            circ(c, 200 + sd * 26, -205, 10, PIA["skin"])
    # basin
    src(c, "#2EC4B6")
    c.move_to(40, -175)
    c.line_to(250, -175)
    c.curve_to(250, -100, 220, -80, 150, -80)
    c.line_to(70, -80)
    c.curve_to(40, -80, 40, -120, 40, -175)
    c.close_path()
    c.fill()
    src(c, "#CBF3F0")
    c.rectangle(40, -175, 210, 14)
    c.fill()
    # handle
    src(c, "#2B2D42")
    c.set_line_width(14)
    c.move_to(-6, -210); c.line_to(10, -200)
    c.stroke()
    # wheels
    for wx, r in ((60, 28), (215, 24)):
        src(c, "#2B2D42")
        c.arc(wx, -r, r, 0, 2 * math.pi)
        c.fill()
        src(c, "#ADB5BD")
        c.set_line_width(3)
        for k in range(3):
            a = t * 8 * spin + k * math.pi / 3
            c.move_to(wx - math.cos(a) * (r - 6), -r - math.sin(a) * (r - 6))
            c.line_to(wx + math.cos(a) * (r - 6), -r + math.sin(a) * (r - 6))
        c.stroke()
    c.restore()
    return x, ground - 205 * s


def mom_push(c, mx, t, walk=True, mood="happy", s=1.0, ground=FEET, spin=1.0, kid_mood="happy",
             has_bunny=True, hug=False):
    adult(c, mx, ground, t, MOM, walk=walk, face=1, mood=mood, s=s)
    hx_, hy_ = stroller(c, mx + 110 * s, ground, t, s=s, spin=spin if walk else 0, kid_mood=kid_mood,
                        has_bunny=has_bunny, hug=hug)
    lift = abs(math.sin(t * 8)) * 10 * s if walk else 0
    src(c, MOM["shirt"])
    c.set_line_width(24 * s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(mx + 50 * s, ground - 330 * s - lift)
    c.line_to(hx_, hy_)
    c.stroke()
    circ(c, hx_, hy_, 15 * s, MOM["skin"])


def helmet(c, x, feet, s=1.0):
    hy = feet - 285 * s
    src(c, "#FF6B35")
    c.arc(x, hy - 8 * s, 66 * s, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF", 0.7)
    for k in (-1, 0, 1):
        rr(c, x + k * 26 * s - 6 * s, hy - 66 * s, 12 * s, 30 * s, 6 * s)
    c.fill()
    src(c, "#E85A2A")
    rr(c, x - 70 * s, hy - 16 * s, 140 * s, 14 * s, 7 * s)
    c.fill()


def scooter(c, x, ground, t, spin=1.0, s=1.0, lying=False):
    c.save()
    c.translate(x, ground)
    c.scale(s, s)
    if lying:
        c.rotate(-0.0)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for wx in (-82, 88):
        circ(c, wx, -20, 20, "#2B2D42")
        circ(c, wx, -20, 8, "#ADB5BD")
    src(c, "#E63946")
    rr(c, -100, -44, 190, 18, 9)
    c.fill()
    if not lying:
        src(c, "#ADB5BD")
        c.set_line_width(12)
        c.move_to(88, -20); c.line_to(76, -218)
        c.stroke()
        src(c, "#2B2D42")
        c.set_line_width(16)
        c.move_to(60, -222); c.line_to(92, -214)
        c.stroke()
    else:
        src(c, "#ADB5BD")
        c.set_line_width(12)
        c.move_to(88, -20); c.line_to(290, -26)
        c.stroke()
    c.restore()


def kai_ride(c, x, t, moving=True, mood="happy", bunny_held=False, ground=FEET, s=0.92, wave=False):
    """Kai standing on his scooter (scooter deck centre x)."""
    bob = abs(math.sin(t * 5)) * 6 if moving else 0
    scooter(c, x, ground, t)
    kx = x - 20
    kf = ground - 40 - bob
    pose = "reach"
    if wave:
        pose = "stand"
    hands = kid(c, kx, kf, t, KAI, pose=pose, face=1, mood=mood, s=s)
    helmet(c, kx, kf, s)
    if wave:
        hx_, hy_ = kx + 70, kf - 330 * s + math.sin(t * 8) * 12
        src(c, KAI["shirt"]); c.set_line_width(20); c.move_to(kx + 40 * s, kf - 200 * s)
        c.line_to(hx_, hy_); c.stroke()
        circ(c, hx_, hy_, 13, KAI["skin"])
    if bunny_held:
        bunny(c, kx + 50, kf - 175 * s, 0.5, rot=0.2)
        circ(c, kx + 72, kf - 160 * s, 13, KAI["skin"])
    return hands


def speed_lines(c, t, seed=3, n=14, y0=600, y1=1500):
    r = random.Random(seed)
    src(c, "#FFFFFF", 0.7)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        y = r.uniform(y0, y1)
        L = r.uniform(80, 220)
        x = (r.uniform(0, W + 400) - t * 1600) % (W + 400) - 200
        c.set_line_width(r.uniform(5, 10))
        c.move_to(x, y)
        c.line_to(x + L, y)
        c.stroke()


# ------------------------------------------------------------------ scenes
def world(c):
    c.set_source_surface(BG, 0, 0)
    c.paint()


BUNNY_LAND = (470, FEET - 30)


def bunny_fall(t, sx):
    """bunny position during the fall; sx = stroller x when it falls"""
    t0, t1 = 1.6, 2.3
    p0 = (sx + 110 + 205, FEET - 250)
    if t < t0:
        return None
    u = min(1, (t - t0) / (t1 - t0))
    x = lerp(p0[0], BUNNY_LAND[0], u)
    y = lerp(p0[1], BUNNY_LAND[1], u) - math.sin(u * math.pi) * 160
    rot = u * 3.6
    if t > t1:  # small bounce
        v = t - t1
        y = BUNNY_LAND[1] - abs(math.sin(min(v, 0.45) / 0.45 * math.pi)) * 30 * max(0, 1 - v)
        rot = 3.6 + min(v, 0.45) * 2.0
        rot = rot % (2 * math.pi)
        rot = lerp(rot, 0.0, min(1, v / 0.4)) if v < 0.4 else 0.25
    return x, y, rot


def b1(c, t):
    c.save()
    z = lerp(1.15, 1.25, ease(t / 4.5))
    cx, cy = cam(c, 620, 1080, z)
    world(c)
    mx = lerp(-60, 900, t / 4.5)
    sx_at_fall = lerp(-60, 900, 1.6 / 4.5)
    fell = t >= 1.6
    bp = bunny_fall(t, sx_at_fall)
    mom_push(c, mx, t, has_bunny=not fell)
    if bp:
        bunny(c, bp[0], bp[1], 0.55, rot=bp[2])
    c.restore()
    if t > 2.35 and t < 3.2:
        bx, by = to_scr(BUNNY_LAND[0], BUNNY_LAND[1] - 60, cx, cy, z)
        put(c, BOING, bx, by - 60, 1.0, max(0, 1 - (t - 2.8) / 0.4) if t > 2.8 else 1.0)
    bx, by = to_scr(BUNNY_LAND[0], BUNNY_LAND[1] - 50, cx, cy, z)
    label_at(c, t, LAB[0], 260, 600, bx - 10, by - 30, t0=2.5)
    overlay(c, t, CAP[0], cap_y=CAPY)


def b2(c, t):
    c.save()
    z = lerp(1.35, 1.42, ease(t / 4.0))
    cx, cy = cam(c, 420, 1120, z)
    world(c)
    bunny(c, BUNNY_LAND[0], BUNNY_LAND[1], 0.55, rot=0.25)
    kx = lerp(-200, 260, ease(min(1, t / 1.8)))
    kai_ride(c, kx, t, moving=t < 1.8, mood="open" if t > 1.8 else "happy")
    c.restore()
    if t > 1.9:
        k = back_out((t - 1.9) / 0.35)
        ex, ey = to_scr(kx - 20, FEET - 40 - 380 * 0.92, cx, cy, z)
        put(c, EXCL, ex + 20, ey - 30, k, 1.0)
    kx_s, ky_s = to_scr(kx - 20, FEET - 40 - 360 * 0.92, cx, cy, z)
    label_at(c, t, LAB[1], 760, 560, kx_s + 70, ky_s - 10, t0=2.2)
    overlay(c, t, CAP[1], cap_y=CAPY)


def b3(c, t):
    c.save()
    z = lerp(1.05, 1.1, ease(t / 4.5))
    cx, cy = cam(c, 640, 1060, z)
    world(c)
    # stroller far away (smaller = further down the street)
    fx = lerp(840, 960, t / 4.5)
    mom_push(c, fx, t, s=0.5, ground=YG + 20, has_bunny=False)
    scooter(c, 520, FEET, t, lying=True)
    hands = kid(c, 330, FEET, t, KAI, pose="carry", face=1, mood="worried")
    helmet(c, 330, FEET)
    bunny(c, (hands[0][0] + hands[1][0]) / 2, hands[0][1] - 10, 0.6, rot=0.0)
    for p in hands:
        circ(c, p[0], p[1], 14, KAI["skin"])
    c.restore()
    sx_, sy_ = to_scr(fx + 60, YG + 20 - 300, cx, cy, z)
    label_at(c, t, LAB[2], 820, 560, sx_, sy_, t0=1.0)
    overlay(c, t, CAP[2], cap_y=CAPY)


def b4(c, t):
    c.save()
    z = 1.2
    kx = lerp(700, 2350, ease(t / 4.0) * 0.6 + (t / 4.0) * 0.4)
    cx, cy = cam(c, kx + 150, 1080, z)
    world(c)
    kai_ride(c, kx, t, moving=True, mood="happy", bunny_held=True)
    c.restore()
    speed_lines(c, t)
    overlay(c, t, CAP[3], cap_y=CAPY)


STOP_X = 2950


def b5(c, t):
    c.save()
    z = 1.3
    cx, cy = cam(c, STOP_X + 40, 1100, z)
    world(c)
    mom_push(c, STOP_X, t, walk=False, mood="busy", kid_mood="cry", has_bunny=False)
    kx = lerp(STOP_X - 700, STOP_X - 200, ease(min(1, t / 1.8)))
    kai_ride(c, kx, t, moving=t < 1.8, mood="happy", bunny_held=t < 1.8)
    if t >= 1.8:  # holding the bunny up
        lift = ease((t - 1.8) / 0.4)
        bunny(c, kx + 80, FEET - 40 - 230 - 60 * lift, 0.55, rot=0.1 + math.sin(t * 6) * 0.1)
    c.restore()
    tx, ty = to_scr(STOP_X + 110 + 140, FEET - 270, cx, cy, z)
    label_at(c, t, LAB[4], 820, 560, tx + 10, ty - 50, t0=0.8)
    overlay(c, t, CAP[4], cap_y=CAPY)


def b6(c, t):
    c.save()
    z = lerp(1.6, 1.7, ease(t / 4.5))
    cx, cy = cam(c, STOP_X + 80, 1080, z)
    world(c)
    mom_push(c, STOP_X, t, walk=False, mood="laugh", kid_mood="laugh", hug=True)
    kai_ride(c, STOP_X - 200, t, moving=False, mood="laugh", wave=False)
    c.restore()
    if t > 0.6:
        hearts_up(c, t - 0.6, 1200, 6, 10, 300, 900)
    tx, ty = to_scr(STOP_X + 110 + 200, FEET - 280, cx, cy, z)
    label_at(c, t, LAB[5], 790, 470, tx + 20, ty - 40, t0=1.2)
    overlay(c, t, CAP[5], cap_y=CAPY)


def pia_window(c, t):
    wx, wy, ww, wh = PIA_WIN
    src(c, "#FFFFFF")
    rr(c, wx - 14, wy - 14, ww + 28, wh + 28, 12)
    c.fill()
    src(c, "#FFF1D0")
    c.rectangle(wx, wy, ww, wh)
    c.fill()
    c.save()
    c.rectangle(wx, wy, ww, wh)
    c.clip()
    toddler(c, wx + 80, wy + 100, t, mood="laugh", s=0.85)
    bunny(c, wx + 160, wy + 120, 0.55, rot=-0.1, wave=0.5 + 0.5 * math.sin(t * 7))
    circ(c, wx + 140, wy + 135, 10, PIA["skin"])
    c.restore()
    src(c, "#FFFFFF")
    c.set_line_width(10)
    c.rectangle(wx, wy, ww, wh)
    c.stroke()
    src(c, "#FFFFFF")
    rr(c, wx - 24, wy + wh + 6, ww + 48, 22, 10)
    c.fill()


def b7(c, t):
    c.save()
    z = lerp(1.3, 1.38, ease(t / 5))
    wx, wy, ww, wh = PIA_WIN
    cx, cy = cam(c, wx + 220, 1060, z)
    world(c)
    pia_window(c, t)
    kx = lerp(wx - 380, wx + 300, ease(min(1, t / 2.4)))
    kai_ride(c, kx, t, moving=t < 2.4, mood="laugh", wave=t > 1.6)
    c.restore()
    if t > 1.8:
        hearts_up(c, t - 1.8, 1200, 3, 8, 200, 900)
    put(c, NEXT, W / 2, 330, 1.0, min(1, t / 0.3))
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("HER FAVORITE BUNNY", WHT), ("FELL OUT*", YEL)], size=80),
    caption_img([("BUT KAI, 9,", WHT), ("SAW IT HAPPEN*", YEL)]),
    caption_img([("THEY WERE ALREADY", WHT), ("FAR DOWN THE STREET*", YEL)], size=78),
    caption_img([("SO HE RACED", WHT), ("TWO WHOLE BLOCKS*", YEL)]),
    caption_img([("SHE HAD JUST", WHT), ("STARTED CRYING*", YEL)]),
    caption_img([("HER WHOLE FACE", WHT), ("LIT UP*", YEL)]),
    caption_img([("NOW SHE AND MR. HOPS", WHT), ("WAVE AT HIM", WHT), ("EVERY MORNING*", YEL)], size=78),
]
LAB = [label_img("*mr. hops*"), label_img("*kai, 9*"), label_img("*her stroller*"), None,
       label_img("*no bunny*"), label_img("*reunited*"), None]

SCENES = [("b1", 4.5, b1), ("b2", 4.0, b2), ("b3", 4.5, b3), ("b4", 4.0, b4), ("b5", 4.5, b5),
          ("b6", 4.5, b6), ("b7", 5.5, b7)]

MUSIC = dict(bpm=92, dur=31.5,
             prog=[[62, 66, 69, 74], [59, 62, 66, 71], [55, 59, 62, 67], [57, 61, 64, 69]],
             mel=[78, 81, 78, 76, 74, 76, 78, 74, 74, 78, 79, 78, 76, 74, 71, 74,
                  71, 74, 76, 79, 78, 76, 74, 71, 73, 76, 78, 76, 73, 69, 71, 73])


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


BG = wide_bg()
BOING = LS.text_surface("boing!", 56, "#FFFFFF", path=HAND, stroke=7)
EXCL = LS.text_surface("!", 110, "#FFE135", stroke=10)
NEXT = LS.text_surface("THE NEXT MORNING", 60, "#FFFFFF", stroke=8)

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
