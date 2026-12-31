"""Story: she built a warm little house for the stray cat.
A tiny orange stray cat shivers in the snow on the sidewalk while everyone hurries past. Emma, 7,
sees her from the window. She and Dad build a cozy cardboard house with a blanket inside and
"PUMPKIN" written over the door, and put it on the porch. The cat tiptoes inside. Emma brings her
breakfast every single day, until one morning Pumpkin walks out with 3 tiny kittens behind her.
Mom says they can all stay, and now Emma has four cats sleeping by her bed.
Usage: python3 she-built-a-house-for-the-stray-cat.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_cat")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-built-a-house-for-the-stray-cat"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")          # kid(), adult(), hearts_up(), label_at(), scr(), text_surface()
SC = _load("scarf-for-the-mailman")   # street_bg (snowy day), room_bg, window_view(), beanie(), shiver_marks()
SL = _load("he-shared-his-sled")      # porch_bg(), door_panel(), bubble(), pop()
SW = SC.SW
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, text_surface = (LS.kid, LS.adult, LS.hearts_up, LS.label_at,
                                                       LS.scr, LS.text_surface)
pop = SL.pop

CAPY = 1680
YG = SC.YG            # 1300 sidewalk top
FEET = SC.FEET        # 1400
PF = 1232             # porch floor feet line
ROOMF = 1560          # feet line on the living-room rug

EMMA = dict(skin="#F6C89F", hair="#C1440E", shirt="#7B2CBF", stripe="#E0C3FC", pants="#3D405B", bow="#FFD166")
EMMA_OUT = dict(EMMA, shirt="#F28482", stripe="#FFFFFF")
DAD = dict(skin="#F6C89F", hair="#8C3B12", shirt="#457B9D", pants="#2B3A55", glasses=True)
MOM = dict(skin="#F6C89F", hair="#5A3825", shirt="#90BE6D", pants="#3D405B", style="bun")
PUMPKIN = ("#F4A261", "#D9733B", "#FFF1E0")
KITS = [("#ADB5BD", "#6C757D", "#F8F9FA"), ("#3A3A3A", "#1F1F1F", "#FFFFFF"), ("#F6BD60", "#E09F3E", "#FFF5E1")]


def cap(lines, size=84):
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


# ------------------------------------------------------------------ cat
def _ell(c, x, y, rx, ry, col, a=1.0):
    c.save()
    c.translate(x, y)
    c.scale(rx, ry)
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()
    src(c, col, a)
    c.fill()


def cat_head(c, hx_, hy_, s, cols, face, mood, ear_drop=0.0):
    fur, dark, light = cols
    r = 46 * s
    for sd in (-1, 1):
        ex = hx_ + sd * 30 * s
        src(c, fur)
        c.move_to(ex - 20 * s, hy_ - 26 * s)
        c.line_to(ex + sd * (8 + ear_drop * 14) * s, hy_ - (66 - ear_drop * 20) * s)
        c.line_to(ex + 22 * s * sd * -1 + sd * 2 * s, hy_ - 30 * s)
        c.close_path()
        c.fill()
        src(c, "#FFB4C2")
        c.move_to(ex - 10 * s, hy_ - 32 * s)
        c.line_to(ex + sd * (6 + ear_drop * 12) * s, hy_ - (56 - ear_drop * 18) * s)
        c.line_to(ex + 10 * s, hy_ - 32 * s)
        c.close_path()
        c.fill()
    _ell(c, hx_, hy_, r * 1.08, r, fur)
    # forehead stripes
    src(c, dark)
    c.set_line_width(6 * s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for dx in (-12, 0, 12):
        c.move_to(hx_ + dx * s, hy_ - 42 * s)
        c.line_to(hx_ + dx * s, hy_ - 26 * s)
    c.stroke()
    _ell(c, hx_ + face * 4 * s, hy_ + 16 * s, 26 * s, 18 * s, light)
    ex = hx_ + face * 6 * s
    if mood == "happy_closed":
        src(c, "#2B2D42")
        c.set_line_width(5 * s)
        for sd in (-1, 1):
            c.arc(ex + sd * 18 * s, hy_ - 2 * s, 8 * s, math.pi * 1.1, math.pi * 1.9)
            c.stroke()
    else:
        for sd in (-1, 1):
            circ(c, ex + sd * 18 * s, hy_ - 2 * s, 8.5 * s, "#2B2D42")
            circ(c, ex + sd * 18 * s + 2.5 * s, hy_ - 5 * s, 3 * s, "#FFFFFF")
        if mood == "sad":
            src(c, dark)
            c.set_line_width(4 * s)
            for sd in (-1, 1):
                c.move_to(ex + sd * 8 * s, hy_ - 18 * s)
                c.line_to(ex + sd * 26 * s, hy_ - 13 * s)
                c.stroke()
    if mood != "sad":
        circ(c, ex - 30 * s, hy_ + 14 * s, 7 * s, "#F28482", 0.6)
        circ(c, ex + 30 * s, hy_ + 14 * s, 7 * s, "#F28482", 0.6)
    src(c, "#FF8FA3")
    c.move_to(ex - 6 * s, hy_ + 8 * s)
    c.line_to(ex + 6 * s, hy_ + 8 * s)
    c.line_to(ex, hy_ + 15 * s)
    c.close_path()
    c.fill()
    src(c, "#7A3E2B")
    c.set_line_width(3 * s)
    if mood == "sad":
        c.arc(ex, hy_ + 28 * s, 7 * s, math.pi * 1.2, math.pi * 1.8)
    else:
        c.arc(ex - 6 * s, hy_ + 16 * s, 6 * s, 0.1 * math.pi, 0.9 * math.pi)
        c.new_sub_path()
        c.arc(ex + 6 * s, hy_ + 16 * s, 6 * s, 0.1 * math.pi, 0.9 * math.pi)
    c.stroke()
    src(c, "#FFFFFF", 0.8)
    c.set_line_width(2 * s)
    for sd in (-1, 1):
        for dy in (-3, 5):
            c.move_to(ex + sd * 22 * s, hy_ + 12 * s + dy * s)
            c.line_to(ex + sd * 50 * s, hy_ + 8 * s + dy * 2 * s)
    c.stroke()


def cat(c, x, feet, t, s=1.0, face=1, mood="happy", cols=PUMPKIN, shiver=False, walk=False, ph=0.0):
    fur, dark, light = cols
    if shiver:
        x += math.sin(t * 45 + ph) * 3 * s
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if walk:
        bob = abs(math.sin(t * 10 + ph)) * 5 * s
        by = feet - 62 * s - bob
        # legs
        src(c, dark)
        c.set_line_width(14 * s)
        for i, lx in enumerate((-46, -26, 30, 50)):
            sw = math.sin(t * 10 + ph + i * math.pi / 2 + (math.pi if i % 2 else 0)) * 12 * s
            c.move_to(x + lx * s * face, by + 10 * s)
            c.line_to(x + lx * s * face + sw, feet - 4 * s)
        c.stroke()
        # tail up
        src(c, fur)
        c.set_line_width(14 * s)
        tx = x - face * 70 * s
        c.move_to(tx + face * 10 * s, by)
        c.curve_to(tx - face * 40 * s, by - 20 * s, tx - face * 10 * s + math.sin(t * 4 + ph) * 8 * s,
                   by - 90 * s, tx - face * 30 * s, by - 110 * s)
        c.stroke()
        _ell(c, x, by, 78 * s, 40 * s, fur)
        src(c, dark)
        c.set_line_width(6 * s)
        for dx in (-30, -10, 10):
            c.move_to(x + dx * s, by - 38 * s)
            c.line_to(x + dx * s - 4 * s, by - 20 * s)
        c.stroke()
        cat_head(c, x + face * 74 * s, by - 46 * s, s * 0.95, cols, face, mood)
        return (x + face * 74 * s, by - 46 * s)
    # sitting
    tail_sw = math.sin(t * 3 + ph) * 10 * s
    src(c, fur)
    c.set_line_width(16 * s)
    c.move_to(x - face * 40 * s, feet - 14 * s)
    c.curve_to(x - face * 100 * s, feet - 10 * s, x - face * 110 * s + tail_sw, feet - 60 * s,
               x - face * 90 * s + tail_sw, feet - 90 * s)
    c.stroke()
    _ell(c, x, feet - 62 * s, 56 * s, 64 * s, fur)
    _ell(c, x + face * 8 * s, feet - 52 * s, 28 * s, 42 * s, light)
    for sd in (-1, 1):
        _ell(c, x + sd * 22 * s + face * 6 * s, feet - 8 * s, 17 * s, 11 * s, light)
    hy_ = feet - (150 if mood != "sad" else 140) * s
    cat_head(c, x + face * 8 * s, hy_, s, cols, face, mood, ear_drop=0.6 if mood == "sad" else 0.0)
    return (x + face * 8 * s, hy_)


def bowl(c, x, y, s=1.0, full=True):
    if full:
        for i in range(7):
            circ(c, x - 30 * s + i * 10 * s, y - 12 * s - (i % 2) * 6 * s, 8 * s, "#A0522D")
    src(c, "#4D96FF")
    c.move_to(x - 50 * s, y - 12 * s)
    c.line_to(x + 50 * s, y - 12 * s)
    c.line_to(x + 36 * s, y + 18 * s)
    c.line_to(x - 36 * s, y + 18 * s)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF", 0.8)
    c.set_line_width(4 * s)
    c.move_to(x - 30 * s, y + 2 * s)
    c.line_to(x + 30 * s, y + 2 * s)
    c.stroke()


def cat_house(c, x, base, s=1.0, build=1.0, t=0.0, name=True):
    """cardboard cat house; base = floor line. build 0..1 grows decorations."""
    w, h = 250 * s, 170 * s
    x0, top = x - w / 2, base - h
    src(c, "#000000", 0.15)
    _ell(c, x, base, w * 0.6, 14 * s, "#000000", 0.15)
    src(c, "#D4A373")
    c.rectangle(x0, top, w, h)
    c.fill()
    src(c, "#C08A5B")
    c.rectangle(x0, top, w, 10 * s)
    c.fill()
    # peaked roof flaps
    src(c, "#BC8A5F")
    c.move_to(x0 - 24 * s, top + 6 * s)
    c.line_to(x, top - 110 * s)
    c.line_to(x0 + w + 24 * s, top + 6 * s)
    c.close_path()
    c.fill()
    src(c, "#A9744F")
    c.set_line_width(4 * s)
    c.move_to(x, top - 108 * s)
    c.line_to(x, top + 4 * s)
    c.stroke()
    # tape
    src(c, "#E9D8A6", 0.9)
    c.rectangle(x - 14 * s, top - 4 * s, 28 * s, 34 * s)
    c.fill()
    # arched door
    dw, dh = 96 * s, 104 * s
    src(c, "#3B2A20")
    c.move_to(x - dw / 2, base)
    c.line_to(x - dw / 2, base - dh + dw / 2)
    c.arc(x, base - dh + dw / 2, dw / 2, math.pi, 2 * math.pi)
    c.line_to(x + dw / 2, base)
    c.close_path()
    c.fill()
    # blanket edge inside
    src(c, "#E63946")
    c.rectangle(x - dw / 2, base - 18 * s, dw, 18 * s)
    c.fill()
    src(c, "#FFFFFF", 0.7)
    for i in range(4):
        c.rectangle(x - dw / 2 + 6 * s + i * 24 * s, base - 18 * s, 8 * s, 18 * s)
    c.fill()
    if build > 0.3:
        for i, (hx_, hy_) in enumerate(((x0 + 34 * s, top + 60 * s), (x0 + w - 34 * s, top + 60 * s),
                                        (x0 + 40 * s, top + 130 * s), (x0 + w - 40 * s, top + 130 * s))):
            if build > 0.3 + i * 0.12:
                heart(c, hx_, hy_, 13 * s, ["#FF6B8B", "#FFD166", "#B388EB", "#4CC9F0"][i])
    if name and build > 0.85:
        c.save()
        c.translate(x, top - 40 * s)
        c.scale(s, s)
        c.set_source_surface(NAME, -NAME.get_width() / 2, -NAME.get_height() / 2)
        c.paint()
        c.restore()


def peek(c, x, base, s, t, cols=PUMPKIN):
    """cat head peeking out of the house door"""
    c.save()
    dw = 96 * s
    c.rectangle(x - dw / 2 - 40 * s, base - 200 * s, dw + 80 * s, 200 * s - 18 * s)
    c.clip()
    cat_head(c, x, base - 46 * s + math.sin(t * 2) * 2, s * 0.85, cols, 0, "happy")
    c.restore()


def day_tiles(c, t, y=330, t0=0.5, step=0.45):
    n = len(DAY_TXT)
    for i, surf in enumerate(DAY_TXT):
        tt = t - t0 - i * step
        if tt <= 0:
            continue
        x = 540 + (i - (n - 1) / 2) * 190
        k = back_out(min(1, tt / 0.3))
        c.save()
        c.translate(x, y)
        c.scale(0.5 + 0.5 * k, 0.5 + 0.5 * k)
        src(c, "#000000", 0.25)
        rr(c, -78, -62, 166, 136, 22); c.fill()
        src(c, "#FFFFFF")
        rr(c, -84, -70, 168, 136, 22); c.fill()
        src(c, "#4D96FF")
        rr(c, -84, -70, 168, 40, 20); c.fill()
        c.rectangle(-84, -50, 168, 20); c.fill()
        c.set_source_surface(surf, -surf.get_width() / 2, 12 - surf.get_height() / 2)
        c.paint()
        heart(c, 52, -50, 12, "#FFFFFF")
        c.restore()


def emma_out(c, x, feet, t, s=1.0, **kw):
    hands = kid(c, x, feet, t, EMMA_OUT, s=s, **kw)
    walk = kw.get("walk", False)
    SC.beanie(c, x, feet - (abs(math.sin(t * 9 + kw.get("ph0", 0))) * 12 * s if walk else 0), s, "#FFD166")
    return hands


# ------------------------------------------------------------------ scenes
CAT_X = 800


def street(c):
    c.set_source_surface(STREET, 0, 0)
    c.paint()


def c1(c, t):
    z = lerp(1.15, 1.45, ease(t / 4.5))
    cx, cy = 700, 1150
    c.save()
    camera(c, cx, cy, z)
    street(c)
    # people hurrying past
    px = lerp(-200, 1300, t / 4.5)
    adult(c, px, FEET + 60, t, dict(skin="#C68C53", hair="#2B1B17", shirt="#6D597A", pants="#355070"),
          walk=True, face=1, mood="busy", s=1.05)
    cat(c, CAT_X, YG + 20, t, s=0.85, face=-1, mood="sad", shiver=True)
    SC.shiver_marks(c, CAT_X, YG - 80, t, 0.8)
    c.restore()
    SNOW.draw(c, t)
    sx, sy = scr(CAT_X, YG - 150, cx, cy, z)
    label_at(c, t, LAB[0], 760, 640, sx, sy - 20, t0=1.0)
    overlay(c, t, CAP[0], cap_y=CAPY)


def c2(c, t):
    wx, wy, ww, wh = SC.WIN
    z = lerp(1.6, 1.75, ease(t / 4.5))
    cx, cy = wx + ww / 2 + 120, wy + wh / 2 + 180
    c.save()
    camera(c, cx, cy, z)
    street(c)
    SC.AVA = EMMA
    SC.window_view(c, t, "worried" if t < 2.2 else "open", face=1)
    cat(c, CAT_X - 230, YG + 20, t, s=0.7, face=-1, mood="sad", shiver=True)
    c.restore()
    SNOW.draw(c, t + 3)
    ex, ey = scr(wx + ww / 2, wy + 40, cx, cy, z)
    label_at(c, t, LAB[1], 600, 380, ex + 20, ey + 10, t0=0.9)
    overlay(c, t, CAP[1], cap_y=CAPY)


def c3(c, t):
    z = lerp(1.2, 1.3, ease(t / 4.5))
    cx, cy = 540, 1250
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(ROOM, 0, 0)
    c.paint()
    adult(c, 830, ROOMF, t, DAD, face=-1, mood="laugh")
    build = min(1, max(0, (t - 0.4) / 3.0))
    cat_house(c, 560, ROOMF - 10, s=1.0, build=build, t=t)
    kid(c, 280, ROOMF, t, EMMA, pose="reach", face=1, mood="laugh")
    # crayon in Emma's hand drawing
    src(c, "#FF6B8B")
    c.set_line_width(10)
    c.move_to(380, ROOMF - 210 + math.sin(t * 12) * 8)
    c.line_to(410, ROOMF - 180 + math.sin(t * 12) * 8)
    c.stroke()
    c.restore()
    overlay(c, t, CAP[2], cap_y=CAPY)


HOUSE_X = 840


def porch(c, t, door=1.0):
    c.set_source_surface(PORCH, 0, 0)
    c.paint()
    SL.door_panel(c, door, t)


def c4(c, t):
    z = lerp(1.4, 1.5, ease(t / 4.5))
    cx, cy = 660, 1080
    c.save()
    camera(c, cx, cy, z)
    porch(c, t)
    cat_house(c, HOUSE_X, PF, s=0.95, t=t)
    emma_out(c, 470, PF, t, face=1, mood="open" if t < 3.2 else "laugh", pose="stand")
    # cat walks from the right towards the door
    k = min(1, t / 3.0)
    if t < 3.0:
        cat(c, lerp(1250, HOUSE_X + 40, ease(k)), PF + 4, t, s=0.62, face=-1, walk=True)
    else:
        peek(c, HOUSE_X, PF, 0.95, t)
    c.restore()
    if t > 3.2:
        hearts_up(c, t - 3.2, y0=1100, n=6, seed=8, x0=600, x1=1000)
    overlay(c, t, CAP[3], cap_y=CAPY)


def c5(c, t):
    z = 1.45
    cx, cy = 620, 1080
    c.save()
    camera(c, cx, cy, z)
    porch(c, t)
    cat_house(c, HOUSE_X, PF, s=0.95, t=t)
    bowl(c, 640, PF - 10, 0.9)
    cat(c, 700, PF + 4, t, s=0.62, face=-1, mood="happy_closed" if int(t * 2) % 2 else "happy")
    emma_out(c, 450, PF, t, face=1, mood="laugh", pose="reach")
    c.restore()
    day_tiles(c, t, y=420)
    overlay(c, t, CAP[4], cap_y=CAPY)


def c6(c, t):
    z = lerp(1.5, 1.4, ease(t / 4.5))
    cx, cy = 680, 1080
    c.save()
    camera(c, cx, cy, z)
    porch(c, t)
    cat_house(c, HOUSE_X, PF, s=0.95, t=t)
    surprised = t > 1.2
    emma_out(c, 430, PF, t, face=1, mood="open" if not surprised else "laugh",
             pose="cheer" if t > 2.0 else "stand")
    # mama walks out, kittens follow in a line
    mk = ease(min(1, t / 1.4))
    cat(c, lerp(HOUSE_X, 640, mk), PF + 4, t, s=0.62, face=-1, walk=mk < 1, mood="happy")
    for i, cols in enumerate(KITS):
        t0 = 0.9 + i * 0.45
        if t < t0:
            continue
        kk = ease(min(1, (t - t0) / 1.2))
        kx = lerp(HOUSE_X, 760 + i * 95, kk)
        cat(c, kx, PF + 4, t, s=0.42, face=-1, walk=kk < 1, mood="happy", cols=cols, ph=i)
    c.restore()
    if t > 2.6:
        kx, ky = scr(855, PF + 10, cx, cy, z)
        label_at(c, t, LAB[2], 820, ky + 230, kx, ky + 20, t0=2.6)
    overlay(c, t, CAP[5], cap_y=CAPY)


def cat_bed(c, x, y, s=1.0):
    _ell(c, x, y, 190 * s, 46 * s, "#B5838D")
    _ell(c, x, y - 12 * s, 160 * s, 32 * s, "#FFCAD4")


def c7(c, t):
    z = lerp(1.15, 1.05, ease(t / 4.5))
    cx, cy = 540, 1230
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(ROOM, 0, 0)
    c.paint()
    adult(c, 150, ROOMF - 40, t, MOM, face=1, mood="laugh")
    adult(c, 940, ROOMF - 40, t, DAD, face=-1, mood="laugh")
    cat_bed(c, 600, ROOMF - 10, 1.1)
    cat(c, 600, ROOMF - 24, t, s=0.7, face=-1, mood="happy_closed")
    for i, cols in enumerate(KITS):
        kx = [470, 720, 780][i]
        cat(c, kx, ROOMF - 18 + (i == 0) * 6, t, s=0.42, face=1 if i == 0 else -1, mood="happy", cols=cols, ph=i)
    kid(c, 330, ROOMF + 30, t, EMMA, pose="cheer", face=1, mood="laugh")
    c.restore()
    hearts_up(c, t, y0=1350, n=10, seed=21)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    cap([("A TINY CAT WAS", WHT), ("SHIVERING IN", WHT), ("THE SNOW*", YEL)]),
    cap([("EMMA, 7, SAW HER", WHT), ("FROM THE WINDOW*", YEL)]),
    cap([("SO SHE BUILT HER A", WHT), ("WARM LITTLE HOUSE*", YEL)]),
    cap([("THE CAT TIPTOED", WHT), ("RIGHT INSIDE*", YEL)]),
    cap([("SHE BROUGHT HER", WHT), ("BREAKFAST", WHT), ("EVERY DAY*", YEL)]),
    cap([("THEN ONE MORNING...", WHT), ("SURPRISE!*", YEL)]),
    cap([("NOW THEY ALL", WHT), ("LIVE WITH EMMA*", YEL)]),
]
LAB = [label_img("*stray cat*"), label_img("*emma, 7*"), label_img("*3 kittens!*")]

SCENES = [("c1", 4.5, c1), ("c2", 4.5, c2), ("c3", 4.5, c3), ("c4", 4.5, c4), ("c5", 4.5, c5),
          ("c6", 4.5, c6), ("c7", 5.0, c7)]

MUSIC = dict(bpm=92, dur=32.0,
             prog=[[62, 65, 69, 74], [55, 59, 62, 67], [60, 64, 67, 72], [57, 60, 64, 69]],
             mel=[74, 76, 77, 79, 77, 76, 74, 72, 71, 72, 74, 76, 74, 72, 71, 67,
                  72, 74, 76, 79, 81, 79, 76, 74, 72, 71, 69, 71, 72, 74, 72, 69])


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


NAME = text_surface("PUMPKIN", 40, "#E63946", path=HAND)
DAY_TXT = [text_surface(d, 44, "#2B2D42") for d in ["MON", "TUE", "WED", "THU", "FRI"]]
STREET = SC.BG
ROOM = SC.ROOM
PORCH = SL.PORCH
SNOW = SW.Snow(60, 14)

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
