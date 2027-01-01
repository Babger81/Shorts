"""Story: he shoveled the whole street.
On New Year's morning the snow is too deep for old Mr. Walt, 81, who tries to shovel his path and
gets stuck after two scoops. Jack, 10, sees him from his window, grabs his shovel ("I got it, Mr. Walt!")
and clears his path - then the next house, and the next, until he has done the whole street. A neighbor
offers him coins but he won't take a single one ("No thanks! Happy New Year!"). The next morning it
snowed again, but Jack's own path is already clear, with a "THANK YOU JACK!" sign: the whole street
shoveled for him.
Usage: python3 he-shoveled-the-whole-street.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_shovel")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-shoveled-the-whole-street"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


SL = _load("he-shared-his-sled")       # winter_kid(), beanie(), bubble(), pop(), PORCH, DOOR
SC = _load("scarf-for-the-mailman")    # snowy street BG with Jack's house, window_view()
LS, SW = SL.LS, SL.SW
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, text_surface = (LS.kid, LS.adult, LS.hearts_up, LS.label_at,
                                                       LS.scr, LS.text_surface)
winter_kid, bubble, pop = SL.winter_kid, SL.bubble, SL.pop

CAPY = 1700
GY = SW.GY            # 1250, winter_bg ground line (Mr. Walt's house)
WF = 1420             # Mr. Walt's feet line in the yard
PF = 1228             # porch feet line
JACK = dict(skin="#F1C27D", hair="#6B3E26", shirt="#E63946", stripe="#FFFFFF", pants="#264653", boy=True)
JACK_HAT = "#4D96FF"
WALT = dict(skin="#F6D3B3", hair="#D9D9D9", shirt="#2A9D8F", pants="#3D405B", style="bald",
            glasses=True, moustache=True)
ROSA = dict(skin="#C68C53", hair="#E8E8E8", shirt="#B388EB", pants="#4A4E69", style="bun")
NB1 = dict(skin="#8D5524", hair="#1B1212", shirt="#F4A261", pants="#264653")
NB2 = dict(skin="#F6C89F", hair="#C8553D", shirt="#90BE6D", pants="#3D405B", style="long")
NKID = dict(skin="#E0AC69", hair="#3B2A20", shirt="#FFB703", stripe="#FFFFFF", pants="#5E60CE", bow="#FF6B8B")


def cap(lines, size=84):
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


# ------------------------------------------------------------------ props
def scarf(c, x, y, w, col, t, side=1):
    src(c, col)
    rr(c, x - w / 2, y - 14, w, 30, 14)
    c.fill()
    sw = math.sin(t * 3) * 4
    rr(c, x + side * w * 0.22 - 14 + sw, y, 28, 80, 12)
    c.fill()
    src(c, "#FFFFFF", 0.6)
    c.rectangle(x + side * w * 0.22 - 14 + sw, y + 56, 28, 8)
    c.fill()


def shovel(c, x0, y0, x1, y1, col="#E63946", s=1.0):
    """handle from hand (x0,y0) to blade at (x1,y1)"""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, "#8B5A2B")
    c.set_line_width(12 * s)
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    src(c, col)
    c.save(); c.translate(x1, y1); c.rotate(math.atan2(y1 - y0, x1 - x0) - math.pi / 2)
    c.scale(s, s)
    rr(c, -44, -6, 88, 70, 10); c.fill()
    src(c, "#FFFFFF"); rr(c, -40, 44, 80, 20, 8); c.fill()
    c.restore()


def mound(c, x, y, w, h, col="#FFFFFF", shade=True):
    """soft snow mound, base centre (x, y)"""
    if shade:
        c.save(); c.translate(x, y + 4); c.scale(1, 0.18)
        circ(c, 0, 0, w * 0.55, "#B9CFE0", 0.6); c.restore()
    c.save(); c.translate(x, y); c.scale(1, h / (w * 0.5))
    c.arc(0, 0, w * 0.5, math.pi, 2 * math.pi); c.close_path()
    c.restore()
    src(c, col)
    c.fill()


def puffs(c, x, y, t, d=1, s=1.0, n=6):
    for i in range(n):
        u = (t * 1.5 + i / n) % 1.0
        px = x + d * u * 170 * s
        py = y - math.sin(u * math.pi) * 130 * s
        circ(c, px, py, (16 - 7 * u) * s, "#FFFFFF", 1 - u * 0.8)


def sweat(c, x, y, t):
    u = (t * 0.9) % 1
    src(c, "#7CC4EE", 1 - u)
    yy = y + u * 30
    c.move_to(x, yy - 14)
    c.curve_to(x - 11, yy + 6, x + 11, yy + 6, x, yy - 14)
    c.fill()


def coins(c, x, y, s=1.0):
    for i, (dx, dy) in enumerate(((-14, 4), (10, 0), (0, -14))):
        circ(c, x + dx * s, y + dy * s, 17 * s, "#E9A23B")
        circ(c, x + dx * s, y + dy * s, 12 * s, "#FFD166")


def sign(c, x, y, s=1.0, rot=-0.05):
    """wooden sign stuck in snow; (x, y) = bottom of the stake"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    c.rotate(rot)
    src(c, "#8B5A2B")
    rr(c, -10, -260, 20, 260, 6); c.fill()
    src(c, "#F4E1C1")
    rr(c, -275, -400, 550, 170, 20); c.fill()
    src(c, "#A0693E")
    c.set_line_width(8)
    rr(c, -275, -400, 550, 170, 20); c.stroke()
    c.set_source_surface(THANKS, -THANKS.get_width() / 2, -345 - THANKS.get_height() / 2)
    c.paint()
    heart(c, -150, -270, 18, "#E63946")
    heart(c, 150, -270, 18, "#E63946")
    c.restore()


def banner(c, x0, y0, x1, y1):
    """banner held between two points (hands)"""
    src(c, "#FFFFFF")
    c.move_to(x0, y0 - 70)
    c.curve_to((x0 + x1) / 2, y0 - 50, (x0 + x1) / 2, y1 - 50, x1, y1 - 70)
    c.line_to(x1, y1 + 60)
    c.curve_to((x0 + x1) / 2, y1 + 80, (x0 + x1) / 2, y0 + 80, x0, y0 + 60)
    c.close_path()
    c.fill()
    src(c, "#E63946")
    c.set_line_width(6)
    c.move_to(x0, y0 - 70)
    c.curve_to((x0 + x1) / 2, y0 - 50, (x0 + x1) / 2, y1 - 50, x1, y1 - 70)
    c.line_to(x1, y1 + 60)
    c.curve_to((x0 + x1) / 2, y1 + 80, (x0 + x1) / 2, y0 + 80, x0, y0 + 60)
    c.close_path()
    c.stroke()
    put(c, THANKS, (x0 + x1) / 2, (y0 + y1) / 2 + 6, min(1.0, (x1 - x0 - 30) / THANKS.get_width()))


# ------------------------------------------------------------------ walt's yard (winter_bg)
DX0, DX1 = 735, 845       # door of Mr. Walt's house
PB0, PB1 = 560, 1020      # path width at the bottom of the frame


def _path_x(y):
    u = (y - GY) / (H - GY)
    return lerp(DX0, PB0, u), lerp(DX1, PB1, u)


def yard_path(c, k):
    """k = 0..1 how much of the path (from the bottom up to the door) is cleared"""
    yc = lerp(H, GY + 4, k)
    if k > 0.001:
        l0, r0 = _path_x(yc)
        l1, r1 = _path_x(H)
        src(c, "#AEBBC8")
        c.move_to(l0, yc); c.line_to(r0, yc); c.line_to(r1, H); c.line_to(l1, H); c.close_path()
        c.fill()
        src(c, "#9AA8B6")
        c.set_line_width(4)
        y = yc + 40
        while y < H:
            l, r = _path_x(y)
            c.move_to(l, y); c.line_to(r, y)
            y += 90 + (y - GY) * 0.12
        c.stroke()
        # snow banks on both sides of the cleared part
        y = H - 20
        while y > yc:
            l, r = _path_x(y)
            sc = 0.6 + 0.6 * (y - GY) / (H - GY)
            mound(c, l - 30 * sc, y + 10, 120 * sc, 44 * sc)
            mound(c, r + 30 * sc, y + 10, 120 * sc, 44 * sc)
            y -= 70 * sc
    if k < 0.98:
        # the deep, untouched snow ahead of the cleared part
        l, r = _path_x(yc)
        sc = 0.6 + 0.6 * (yc - GY) / (H - GY)
        for i in range(5):
            xx = lerp(l - 10, r + 10, i / 4)
            mound(c, xx, yc + 8, 130 * sc, 60 * sc, "#FFFFFF" if i % 2 else "#F4F9FD")
    # drift against the door
    if k < 0.97:
        for dx, w_, h_ in ((-30, 200, 110), (60, 180, 90), (140, 160, 70)):
            mound(c, (DX0 + DX1) / 2 + dx - 40, GY + 6, w_, h_, shade=False)


def yard(c):
    c.set_source_surface(SW.BG, 0, 0)
    c.paint()


def walt(c, x, t, face=1, mood="busy", pose="stand", tired=False, feet=WF):
    h = adult(c, x, feet, t, WALT, face=face, mood=mood, pose=pose)
    scarf(c, x, feet - 362, 124, "#E76F51", t, side=-1 if face >= 0 else 1)
    if tired:
        sweat(c, x - face * 50, feet - 480, t)
    return h


def knee_snow(c, x, feet, w=260):
    for dx, ww, hh in ((-70, 170, 95), (40, 200, 110), (110, 140, 80)):
        mound(c, x + dx * w / 260, feet + 18, ww * w / 260, hh, "#FFFFFF" if dx else "#F4F9FD")


def jack_shovel(c, x, feet, t, face=-1, s=1.0, speed=1.0, mood="happy"):
    """Jack shovelling: blade digs then flicks snow to the side"""
    h = winter_kid(c, x, feet, t, JACK, JACK_HAT, s=s, pose="carry", face=face, mood=mood)
    ph = (t * 1.5 * speed) % 1.0
    dig = math.sin(ph * 2 * math.pi)
    hx_ = (h[0][0] + h[1][0]) / 2
    hy_ = (h[0][1] + h[1][1]) / 2
    bx = hx_ + face * (95 + 25 * dig) * s
    by = feet - (22 + max(0, dig) * 60) * s
    shovel(c, hx_ - face * 30 * s, hy_ - 20 * s, bx, by, col="#FFB703", s=s)
    for p in h:
        circ(c, p[0], p[1], 14 * s, JACK["skin"])
    puffs(c, bx, by - 20 * s, t * speed, d=face, s=s)
    return h


# ------------------------------------------------------------------ street of little houses
ROW = [(180, "#E07A5F", "#6D4C41", "#5B8E7D"), (540, "#81B29A", "#5C4033", "#E9C46A"),
       (900, "#F2CC8F", "#7A4E33", "#4D96FF")]
RF = 1300       # ground line of the row houses
SWY = 1620      # sidewalk line


def row_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, RF)
    for o, col in ((0, "#9CC9E8"), (0.6, "#CFE6F5"), (1, "#EEF6FB")):
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    for cx, cy, sc in ((160, 330, 0.9), (760, 250, 1.0)):
        for dx, dy, r in ((0, 0, 50), (50, -20, 62), (105, 5, 46), (50, 22, 46)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.85)
    src(c, "#E3EEF7")
    c.move_to(0, RF); c.line_to(0, 1060)
    c.curve_to(300, 960, 700, 1110, W, 1000); c.line_to(W, RF); c.close_path(); c.fill()
    for x, wall, roof, door in ROW:
        x0, x1, top = x - 150, x + 150, RF - 330
        src(c, wall)
        c.rectangle(x0, top, x1 - x0, RF - top)
        c.fill()
        src(c, "#000000", 0.06)
        for yy in range(int(top) + 30, RF, 44):
            c.rectangle(x0, yy, x1 - x0, 4)
        c.fill()
        src(c, roof)
        c.move_to(x0 - 30, top); c.line_to(x, top - 150); c.line_to(x1 + 30, top); c.close_path(); c.fill()
        src(c, "#FFFFFF")
        c.move_to(x0 - 36, top + 4); c.line_to(x, top - 158); c.line_to(x1 + 36, top + 4)
        c.curve_to(x1 - 20, top + 24, x + 40, top - 4, x, top + 14)
        c.curve_to(x - 40, top - 4, x0 + 20, top + 24, x0 - 36, top + 4)
        c.fill()
        src(c, "#DDEFFB")
        rr(c, x0 + 30, top + 60, 80, 80, 10); c.fill()
        src(c, "#FFFFFF"); c.set_line_width(6); rr(c, x0 + 30, top + 60, 80, 80, 10); c.stroke()
        src(c, door)
        rr(c, x + 20, RF - 170, 80, 170, 10); c.fill()
        circ(c, x + 85, RF - 85, 6, "#FFD166")
    # snowy front yards
    g = cairo.LinearGradient(0, RF, 0, H)
    g.add_color_stop_rgba(0, *hx("#F4F9FD"))
    g.add_color_stop_rgba(1, *hx("#DCE9F4"))
    c.set_source(g)
    c.rectangle(0, RF, W, H - RF)
    c.fill()
    src(c, "#C9D3DD", 0.6)
    c.rectangle(0, SWY, W, 110)
    c.fill()
    return s


def row_path(c, x, k):
    """path from door (x+20..x+100) down to the sidewalk, cleared from the bottom"""
    l_top, r_top = x + 20, x + 100
    l_bot, r_bot = x - 10, x + 130
    yc = lerp(SWY, RF + 2, k)
    if k > 0.001:
        u = (yc - RF) / (SWY - RF)
        src(c, "#AEBBC8")
        c.move_to(lerp(l_top, l_bot, u), yc); c.line_to(lerp(r_top, r_bot, u), yc)
        c.line_to(r_bot, SWY); c.line_to(l_bot, SWY); c.close_path(); c.fill()
        y = SWY - 10
        while y > yc:
            u = (y - RF) / (SWY - RF)
            mound(c, lerp(l_top, l_bot, u) - 22, y + 8, 80, 30)
            mound(c, lerp(r_top, r_bot, u) + 22, y + 8, 80, 30)
            y -= 50
    if k < 0.98:
        u = (yc - RF) / (SWY - RF)
        for i in range(3):
            mound(c, lerp(lerp(l_top, l_bot, u), lerp(r_top, r_bot, u), i / 2), yc + 6, 90, 40,
                  "#FFFFFF" if i % 2 else "#F4F9FD")
        mound(c, x + 60, RF + 4, 150, 60, shade=False)


# ------------------------------------------------------------------ porch (sled story porch)
def porch(c, t, door_col="#2A9D8F", open_k=0.0):
    c.set_source_surface(SL.PORCH, 0, 0)
    c.paint()
    x, y, w, h = SL.DOOR
    ww = w * (1 - 0.82 * open_k)
    src(c, door_col)
    c.rectangle(x, y, ww, h)
    c.fill()
    src(c, "#000000", 0.12)
    if ww > 60:
        rr(c, x + ww * 0.15, y + 40, ww * 0.7, 180, 8)
        rr(c, x + ww * 0.15, y + 270, ww * 0.7, 200, 8)
        c.fill()
        circ(c, x + ww - 26, y + 290, 10, "#FFD166")


def porch_path(c, clear=True):
    """path from the porch steps to the bottom of the frame"""
    if not clear:
        return
    src(c, "#AEBBC8")
    c.move_to(430, 1300); c.line_to(670, 1300); c.line_to(820, H); c.line_to(300, H); c.close_path()
    c.fill()
    src(c, "#9AA8B6")
    c.set_line_width(4)
    for y in (1380, 1490, 1630, 1800):
        u = (y - 1300) / (H - 1300)
        c.move_to(lerp(430, 300, u), y); c.line_to(lerp(670, 820, u), y)
    c.stroke()
    for y in range(H - 20, 1300, -60):
        u = (y - 1300) / (H - 1300)
        sc = 0.7 + 0.6 * u
        mound(c, lerp(430, 300, u) - 40 * sc, y + 10, 130 * sc, 50 * sc)
        mound(c, lerp(670, 820, u) + 40 * sc, y + 10, 130 * sc, 50 * sc)


# ------------------------------------------------------------------ scenes
def a1(c, t):
    z = lerp(1.3, 1.45, ease(t / 4.5))
    cx, cy = 640, 1130
    c.save()
    camera(c, cx, cy, z)
    yard(c)
    yard_path(c, 0.0)
    tries = t < 2.4
    if tries:
        h = walt(c, 600, t, face=1, mood="busy", tired=True)
        bx, by = h[1]
        lift = max(0, math.sin(t * 3.0)) * 40
        shovel(c, bx, by, bx + 90, WF - 10 - lift)
        for p in h:
            circ(c, p[0], p[1], 15, WALT["skin"])
    else:
        h = walt(c, 600, t, face=1, mood="open", pose="cup", tired=True)
        shovel(c, h[0][0], h[0][1], h[0][0] + 50, WF - 30)
        circ(c, h[0][0], h[0][1], 15, WALT["skin"])
    knee_snow(c, 600, WF)
    c.restore()
    SNOW_L.draw(c, t)
    wx, wy = scr(600, WF - 500, cx, cy, z)
    label_at(c, t, LAB[0], 380, 430, wx - 20, wy - 10, t0=0.8)
    overlay(c, t, CAP[0], cap_y=CAPY)


def a2(c, t):
    wx, wy, ww, wh = SC.WIN
    z = lerp(1.9, 2.05, ease(t / 4.5))
    cx, cy = wx + ww / 2 + 60, wy + wh / 2 + 120
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(SC.BG, 0, 0)
    c.paint()
    SC.AVA = JACK
    SC.window_view(c, t, "worried" if t < 2.0 else "open", ava_pose="stand", face=1)
    c.restore()
    SNOW_L.draw(c, t + 3)
    ex, ey = scr(wx + ww / 2, wy + 40, cx, cy, z)
    label_at(c, t, LAB[1], 300, 330, ex - 40, ey + 20, t0=0.8)
    if t > 2.0:
        bx, by = scr(wx + ww / 2 + 80, wy + 10, cx, cy, z)
        put(c, EXCL, bx + 60, by - 60, back_out(min(1, (t - 2.0) / 0.3)), 1)
    overlay(c, t, CAP[1], cap_y=CAPY)


def a3(c, t):
    z = lerp(1.2, 1.3, ease(t / 4.5))
    cx, cy = 660, 1200
    c.save()
    camera(c, cx, cy, z)
    yard(c)
    k = lerp(0.3, 0.75, ease(t / 4.5))
    yard_path(c, k)
    walt(c, 560, t, face=1, mood="open" if t < 2.0 else "laugh", feet=1330)
    knee_snow(c, 560, 1330, 220)
    yc = lerp(H, GY + 4, k)
    jack_shovel(c, 790, min(yc + 70, 1600), t, face=1, s=0.95)
    c.restore()
    SNOW_L.draw(c, t + 6)
    pop(c, SAY1, 780, 1130, t, 1.0)
    overlay(c, t, CAP[2], cap_y=CAPY)


def a4(c, t):
    z = 1.0
    c.save()
    c.set_source_surface(ROW_BG, 0, 0)
    c.paint()
    seg = 1.45
    for i, (x, *_r) in enumerate(ROW):
        k = max(0.0, min(1.0, (t - i * seg) / (seg * 0.95)))
        row_path(c, x, k)
    i = min(2, int(t / seg))
    x = ROW[i][0]
    k = max(0.0, min(1.0, (t - i * seg) / (seg * 0.95)))
    yc = lerp(SWY, RF + 2, k)
    jack_shovel(c, x + 60 - 130, min(yc + 150, SWY - 30), t, face=1, s=0.58, speed=1.5)
    c.restore()
    SNOW_L.draw(c, t + 9)
    for j in range(3):
        if t > j * 1.45 + 1.2:
            xx = ROW[j][0] + 60
            a = min(1, (t - j * 1.45 - 1.2) / 0.3)
            put(c, CHECK, xx, RF - 420, 0.6 + 0.4 * back_out(a), a)
    label_at(c, t, LAB[2], 540, 480, 540, RF - 540, t0=3.2)
    overlay(c, t, CAP[3], cap_y=CAPY)


def a5(c, t):
    z = lerp(1.25, 1.32, ease(t / 4.5))
    cx, cy = 640, 1130
    c.save()
    camera(c, cx, cy, z)
    porch(c, t, door_col="#B5179E", open_k=1.0)
    porch_path(c)
    h = adult(c, 560, PF, t, ROSA, face=1, mood="happy", pose="cup")
    coins(c, h[1][0] + 10, h[1][1] - 24, 1.0)
    shake = math.sin(t * 10) * 10 if 1.2 < t < 2.6 else 0
    jx = 860
    jh = winter_kid(c, jx + shake, 1520, t, JACK, JACK_HAT, face=-1, mood="laugh", pose="stand")
    shovel(c, jh[1][0], jh[1][1], jh[1][0] + 40, 1540, col="#FFB703")
    c.restore()
    SNOW_L.draw(c, t + 2)
    pop(c, SAY2, 700, 880, t, 1.1)
    if t > 0.6:
        cx_s, cy_s = scr(h[1][0] + 10, h[1][1] - 24, cx, cy, z)
        label_at(c, t, LAB[3], 800, 430, cx_s + 30, cy_s - 20, t0=0.6)
    overlay(c, t, CAP[4], cap_y=CAPY)


def a6(c, t):
    z = lerp(1.15, 1.25, ease(t / 4.5))
    cx, cy = 560, 1120
    c.save()
    camera(c, cx, cy, z)
    open_k = ease(min(1, t / 0.8))
    porch(c, t, open_k=open_k)
    porch_path(c)
    sign(c, 790, 1600, 0.66, rot=-0.06)
    mound(c, 810, 1615, 240, 70)
    wow = t > 1.4
    winter_kid(c, 550, PF, t, JACK_PJ, JACK_HAT, face=1 if wow else 0, mood="open" if wow else "happy",
               pose="cheer" if t > 2.6 else "stand")
    c.restore()
    SNOW_L.draw(c, t + 5)
    if t > 2.6:
        hearts_up(c, t - 2.6, y0=1150, n=5, seed=4, x0=110, x1=330)
    overlay(c, t, CAP[5], cap_y=CAPY)


def a7(c, t):
    z = lerp(1.2, 1.08, ease(t / 5.0))
    cx, cy = 540, 1120
    F = SC.FEET
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(SC.BG, 0, 0)
    c.paint()
    hw = walt(c, 150, t, face=1, mood="laugh", pose="cup", feet=F)
    adult(c, 330, F - 20, t, NB2, face=1, mood="laugh")
    adult(c, 760, F - 20, t, NB1, face=-1, mood="laugh")
    hr = adult(c, 940, F, t, ROSA, face=-1, mood="laugh", pose="cup")
    banner(c, hw[1][0], hw[1][1], hr[1][0], hr[1][1])
    for p in (hw[1], hr[1]):
        circ(c, p[0], p[1], 15, "#F6D3B3" if p is hw[1] else ROSA["skin"])
    kid(c, 330 + 110, F + 120, t, NKID, face=1, mood="laugh", pose="cheer", ph0=1.0)
    winter_kid(c, 640, F + 130, t, JACK, JACK_HAT, face=0, mood="laugh", pose="jump")
    c.restore()
    SNOW_L.draw(c, t + 8)
    hearts_up(c, t, y0=1350, n=10, seed=12)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    cap([("THE SNOW WAS", WHT), ("TOO DEEP FOR", WHT), ("MR. WALT*", YEL)]),
    cap([("JACK, 10, SAW HIM", WHT), ("FROM HIS WINDOW*", YEL)]),
    cap([("SO HE GRABBED", WHT), ("HIS SHOVEL*", YEL)]),
    cap([("THEN HE DID", WHT), ("THE WHOLE STREET*", YEL)]),
    cap([("HE WOULDN'T TAKE", WHT), ("A SINGLE COIN*", YEL)]),
    cap([("NEXT MORNING HIS", WHT), ("PATH WAS ALREADY", WHT), ("CLEAR...*", YEL)], size=80),
    cap([("THE WHOLE STREET", WHT), ("SHOVELED FOR HIM*", YEL)]),
]
LAB = [label_img("*mr. walt, 81*"), label_img("*jack, 10*"), label_img("*every house*"),
       label_img("*for you!*")]

SCENES = [("a1", 4.5, a1), ("a2", 4.0, a2), ("a3", 4.5, a3), ("a4", 4.5, a4), ("a5", 4.5, a5),
          ("a6", 4.5, a6), ("a7", 5.0, a7)]

MUSIC = dict(bpm=88, dur=32.0,
             prog=[[57, 60, 64, 69], [53, 57, 60, 65], [60, 64, 67, 72], [55, 59, 62, 67]],
             mel=[72, 74, 76, 74, 72, 69, 72, 74, 77, 76, 74, 72, 74, 76, 72, 69,
                  76, 79, 76, 74, 72, 74, 76, 79, 74, 72, 71, 72, 74, 71, 67, 67])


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


JACK_PJ = dict(JACK, shirt="#90CAF9", stripe="#FFFFFF", pants="#5C7AEA")
THANKS = text_surface("THANK YOU JACK!", 60, "#E63946", path=HAND)
CHECK = text_surface("\u2714", 90, "#2EC4B6", stroke=8, path="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") \
    if os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf") else text_surface("OK", 70, "#2EC4B6", stroke=8)
EXCL = text_surface("!", 120, "#FFE135", stroke=10)
SAY1 = bubble("I got it, Mr. Walt!", size=54)
SAY2 = bubble("No thanks! Happy New Year!", size=48, tail="right")
ROW_BG = row_bg()
SNOW_L = SW.Snow(45, 21)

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
