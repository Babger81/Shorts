"""Story: he shared his sled with the kid who had none.
Every kid on the snowy hill has a sled except Sami, 7, who watches alone at the bottom. Finn, 9,
notices him, walks down with his red sled and asks "wanna ride with me?". They fly down the hill
together all day. That night Finn opens his piggy bank, and on Christmas morning Sami finds a
brand-new sled with a big red bow on his porch - "from Finn". Now they race every snow day.
Usage: python3 he-shared-his-sled.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_sled")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-shared-his-sled"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), adult(), hearts_up(), label_at(), scr(), text_surface(), confetti()
SW = _load("snowman-window")  # pine(), Snow
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, text_surface = LS.kid, LS.adult, LS.hearts_up, LS.label_at, LS.scr, LS.text_surface

CAPY = 1700
FEET = 1520          # foreground feet line (flat snow)
TOP_Y, BOT_Y = 860, 1380
X0, X1 = 180, 960    # slope start / end

FINN = dict(skin="#F1C27D", hair="#A0522D", shirt="#2A9D8F", stripe="#BFE8E1", pants="#264653", boy=True)
SAMI = dict(skin="#8D5524", hair="#1B1212", shirt="#F4A261", stripe="#FFE0C2", pants="#3D405B", boy=True)
SAMI_PJ = dict(skin="#8D5524", hair="#1B1212", shirt="#90CAF9", stripe="#FFFFFF", pants="#5C7AEA", boy=True)
MOM = dict(skin="#F1C27D", hair="#A0522D", shirt="#E76F51", pants="#3D405B", style="long")
OTHERS = [dict(skin="#E0AC69", hair="#3B2A20", shirt="#B388EB", stripe="#EBDDFF", pants="#3D405B", bow="#FFB703"),
          dict(skin="#F6C89F", hair="#C8553D", shirt="#FFC300", stripe="#FFFFFF", pants="#E63946", boy=True),
          dict(skin="#C68C53", hair="#2B1B17", shirt="#FF6B8B", stripe="#FFD6E0", pants="#335C67", bow="#4D96FF")]
RED, BLUE = ("#D62828", "#9D0208"), ("#3A86FF", "#1D4ED8")


def hill_y(x):
    u = max(0.0, min(1.0, (x - X0) / (X1 - X0)))
    return TOP_Y + (BOT_Y - TOP_Y) * (0.5 - 0.5 * math.cos(math.pi * u))


def hill_ang(x):
    return math.atan2(hill_y(x + 4) - hill_y(x - 4), 8)


# ------------------------------------------------------------------ props
def beanie(c, x, feet, s, col, lift=0.0):
    hy = feet - 285 * s - lift
    src(c, col)
    c.arc(x, hy - 10 * s, 64 * s, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF")
    rr(c, x - 68 * s, hy - 22 * s, 136 * s, 24 * s, 12 * s)
    c.fill()
    circ(c, x, hy - 80 * s, 18 * s, "#FFFFFF")


def winter_kid(c, x, feet, t, L, hat, s=1.0, **kw):
    lift = 0
    if kw.get("pose") == "jump":
        lift = abs(math.sin(t * 6 + kw.get("ph0", 0))) * 30
    elif kw.get("walk"):
        lift = abs(math.sin(t * 9 + kw.get("ph0", 0))) * 12
    hands = kid(c, x, feet, t, L, s=s, **kw)
    beanie(c, x, feet, s, hat, lift * s)
    return hands


def sit_kid(c, x, seat, t, L, hat, face=1, mood="happy", s=1.0, pose="stand"):
    """Kid sitting with legs forward; seat = y of the bottom."""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, L["pants"])
    c.set_line_width(28 * s)
    for k in (0, 1):
        c.move_to(x + face * (k * 10) * s, seat - 16 * s)
        c.line_to(x + face * (92 + k * 14) * s, seat - (14 - k * 6) * s)
        c.stroke()
    src(c, "#FFFFFF")
    rr(c, x + face * 104 * s - 16 * s, seat - 34 * s, 32 * s, 40 * s, 12 * s)
    c.fill()
    c.save()
    c.rectangle(x - 400, seat - 800, 800, 800 - 4 * s)
    c.clip()
    feet = seat + 86 * s
    hands = kid(c, x, feet, t, L, pose=pose, face=face, mood=mood, s=s)
    if hat:
        beanie(c, x, feet, s, hat)
    c.restore()
    return hands


def sled_body(c, cols, s=1.0):
    """local: bottom at y=0, runs x -120..120, front (curl) at +x"""
    main, dark = cols
    c.save()
    c.scale(s, s)
    src(c, dark)
    c.move_to(-125, -4)
    c.line_to(110, -4)
    c.curve_to(160, -4, 170, -70, 130, -92)
    c.line_to(118, -76)
    c.curve_to(140, -60, 134, -26, 104, -22)
    c.line_to(-125, -22)
    c.close_path()
    c.fill()
    src(c, main)
    rr(c, -130, -52, 248, 46, 18)
    c.fill()
    c.move_to(100, -52)
    c.curve_to(150, -54, 150, -100, 118, -112)
    c.line_to(108, -96)
    c.curve_to(126, -86, 124, -60, 96, -6)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF", 0.35)
    rr(c, -112, -46, 190, 10, 5)
    c.fill()
    c.restore()


def sled_with(c, x, y, ang, cols, riders, t, s=1.0):
    """riders: list of (dx, L, hat, mood, pose)"""
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    hands = []
    for dx, L, hat, mood, pose in riders:
        hands.append(sit_kid(c, dx * s, -28 * s, t, L, hat, face=1, mood=mood, s=0.78 * s, pose=pose))
    sled_body(c, cols, s)
    c.restore()
    return hands


def bow(c, x, y, s=1.0):
    src(c, "#E63946")
    for sd in (-1, 1):
        c.move_to(x, y)
        c.curve_to(x + sd * 70 * s, y - 60 * s, x + sd * 90 * s, y + 30 * s, x, y)
        c.fill()
        c.move_to(x, y)
        c.line_to(x + sd * 50 * s, y + 80 * s)
        c.line_to(x + sd * 30 * s, y + 86 * s)
        c.close_path()
        c.fill()
    circ(c, x, y, 16 * s, "#9D0208")


class Spray:
    def __init__(self, seed):
        r = random.Random(seed)
        self.p = [(r.uniform(0, 1), r.uniform(-1, 1), r.uniform(6, 14)) for _ in range(26)]

    def draw(self, c, x, y, t, k=1.0):
        for ph, dy, sz in self.p:
            u = (t * 2.2 + ph) % 1.0
            circ(c, x - 40 - u * 170, y - 10 - u * (60 + dy * 40) + u * u * 90, sz * (1 - u * 0.6), "#FFFFFF", (1 - u) * 0.9 * k)


def coin(c, x, y, s=1.0, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s * 0.55)
    circ(c, 0, 0, 22, "#E9A400")
    circ(c, 0, -4, 20, "#FFD166")
    c.restore()


def piggy(c, x, y, rot, s=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    pink, dark = "#FF9EBB", "#F06E95"
    for lx in (-50, -20, 25, 55):
        src(c, dark)
        rr(c, lx - 12, 40, 24, 36, 8)
        c.fill()
    c.save()
    c.scale(1.25, 1)
    circ(c, 0, 0, 72, pink)
    c.restore()
    c.move_to(-30, -58); c.line_to(-8, -100); c.line_to(6, -62); c.close_path()
    src(c, dark); c.fill()
    rr(c, 80, -24, 34, 46, 16)
    src(c, dark); c.fill()
    circ(c, 92, -6, 5, "#9D3C5C"); circ(c, 102, -6, 5, "#9D3C5C")
    circ(c, 50, -22, 7, "#2B2D42")
    src(c, "#9D3C5C")
    rr(c, -16, -70, 34, 8, 4)
    c.fill()
    c.restore()


def bubble(txt, size=58, col="#E63946", tail="left"):
    ts = text_surface(txt, size, col, path=HAND)
    w, h = ts.get_width() + 60, ts.get_height() + 40
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h + 36)
    c = cairo.Context(s)
    src(c, "#FFFFFF")
    rr(c, 4, 4, w - 8, h - 8, 30)
    c.fill()
    tx = 50 if tail == "left" else w - 90
    c.move_to(tx, h - 10); c.line_to(tx - 16, h + 32); c.line_to(tx + 40, h - 10)
    c.close_path(); c.fill()
    src(c, "#2B2D42")
    c.set_line_width(5)
    rr(c, 4, 4, w - 8, h - 8, 30)
    c.stroke()
    c.set_source_surface(ts, 30, 20)
    c.paint()
    return s


def pop(c, surf, x, y, t, t0):
    if t > t0:
        put(c, surf, x, y, 0.6 + 0.4 * back_out((t - t0) / 0.3), min(1, (t - t0) / 0.15))


# ------------------------------------------------------------------ backgrounds
def hill_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, 1300)
    g.add_color_stop_rgba(0, *hx("#7EC8F2"))
    g.add_color_stop_rgba(1, *hx("#DDF3FF"))
    c.set_source(g)
    c.paint()
    rg = cairo.RadialGradient(860, 330, 30, 860, 330, 360)
    rg.add_color_stop_rgba(0, *hx("#FFF6CC", 0.9))
    rg.add_color_stop_rgba(1, *hx("#FFF6CC", 0))
    c.set_source(rg)
    c.paint()
    circ(c, 860, 330, 80, "#FFF6CC")
    for cx, cy, sc in ((220, 300, 1.0), (640, 520, 0.8)):
        for dx, dy, r in ((0, 0, 60), (55, -20, 70), (115, 5, 55), (55, 25, 55)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.85)
    # far snowy hills + pines
    for y0, col in ((980, "#E3EEF8"), (1060, "#D2E3F2")):
        c.move_to(0, H)
        c.line_to(0, y0)
        c.curve_to(350, y0 - 120, 700, y0 + 60, W, y0 - 80)
        c.line_to(W, H)
        c.close_path()
        src(c, col)
        c.fill()
    rnd = random.Random(3)
    for i in range(9):
        px = 420 + i * 80 + rnd.uniform(-20, 20)
        SW.pine(c, px, 1110 + rnd.uniform(-20, 20) - (i < 3) * 20, rnd.uniform(120, 170))
    # main hill
    c.move_to(-10, H)
    c.line_to(-10, TOP_Y)
    for x in range(0, W + 20, 20):
        c.line_to(x, hill_y(x))
    c.line_to(W + 10, H)
    c.close_path()
    src(c, "#F8FBFF")
    c.fill()
    # slope shading + sled tracks
    src(c, "#DCE9F5")
    c.set_line_width(6)
    for off in (40, 90):
        c.move_to(X0, hill_y(X0) + off)
        for x in range(X0, W + 20, 20):
            c.line_to(x, hill_y(x) + off * (1 - 0.3 * (x - X0) / 900))
        c.stroke()
    # foreground drift
    c.move_to(0, H)
    c.line_to(0, 1420)
    c.curve_to(300, 1380, 700, 1440, W, 1400)
    c.line_to(W, H)
    c.close_path()
    src(c, "#EEF5FC")
    c.fill()
    for i in range(30):
        x, y = rnd.uniform(0, W), rnd.uniform(1450, H)
        src(c, "#D6E4F1", 0.8)
        c.save(); c.translate(x, y); c.scale(1, 0.3); c.arc(0, 0, rnd.uniform(20, 50), 0, 2 * math.pi)
        c.restore(); c.fill()
    return s


def room_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#3E4C7A")
    c.paint()
    src(c, "#4A5A8C")
    for x in range(0, W, 90):
        c.rectangle(x, 0, 40, 1350)
    c.fill()
    # window with night snow
    wx, wy, ww, wh = 560, 380, 420, 460
    src(c, "#F6E7CB")
    rr(c, wx - 24, wy - 24, ww + 48, wh + 48, 16)
    c.fill()
    g = cairo.LinearGradient(0, wy, 0, wy + wh)
    g.add_color_stop_rgba(0, *hx("#1B2A4A"))
    g.add_color_stop_rgba(1, *hx("#36518A"))
    c.set_source(g)
    c.rectangle(wx, wy, ww, wh)
    c.fill()
    circ(c, wx + 320, wy + 100, 46, "#FFF6CC")
    circ(c, wx + 340, wy + 88, 40, "#2A3D66")
    rnd = random.Random(8)
    for i in range(30):
        circ(c, wx + rnd.uniform(10, ww - 10), wy + rnd.uniform(10, wh - 10), rnd.uniform(2, 5), "#FFFFFF", 0.8)
    src(c, "#F8FBFF")
    c.move_to(wx, wy + wh)
    c.curve_to(wx + 140, wy + wh - 70, wx + 280, wy + wh - 20, wx + ww, wy + wh - 60)
    c.line_to(wx + ww, wy + wh)
    c.close_path()
    c.fill()
    src(c, "#F6E7CB")
    c.rectangle(wx + ww / 2 - 8, wy, 16, wh)
    c.rectangle(wx, wy + wh / 2 - 8, ww, 16)
    c.fill()
    # string lights
    for i in range(12):
        lx = 40 + i * 90
        ly = 150 + math.sin(i * 0.9) * 18
        circ(c, lx, ly, 13, ["#FFD166", "#FF6B8B", "#4CC9F0", "#90BE6D"][i % 4])
    # floor
    src(c, "#B5835A")
    c.rectangle(0, 1350, W, H)
    c.fill()
    src(c, "#9C6B45")
    for y in range(1400, H, 90):
        c.rectangle(0, y, W, 6)
    c.fill()
    # lamp glow
    rg = cairo.RadialGradient(200, 900, 20, 200, 900, 700)
    rg.add_color_stop_rgba(0, *hx("#FFD58A", 0.45))
    rg.add_color_stop_rgba(1, *hx("#FFD58A", 0))
    c.set_source(rg)
    c.paint()
    return s


def desk(c):
    src(c, "#8B5A3C")
    rr(c, 300, 1180, 560, 40, 10)
    c.fill()
    src(c, "#6E4429")
    c.rectangle(330, 1220, 30, 200)
    c.rectangle(800, 1220, 30, 200)
    c.fill()


DOOR = (420, 700, 260, 520)  # x, y, w, h on porch


def porch_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#BFE3F7")
    c.paint()
    # house wall siding
    src(c, "#F2D7B6")
    c.rectangle(0, 380, W, 860)
    c.fill()
    src(c, "#E4C29C")
    for y in range(400, 1240, 46):
        c.rectangle(0, y, W, 5)
    c.fill()
    src(c, "#B5523B")
    c.move_to(-40, 400); c.line_to(W / 2, 120); c.line_to(W + 40, 400); c.close_path(); c.fill()
    src(c, "#FFFFFF")
    c.move_to(-40, 400); c.line_to(W / 2, 120); c.line_to(W + 40, 400)
    c.line_to(W + 40, 420); c.line_to(W / 2, 145); c.line_to(-40, 420); c.close_path(); c.fill()
    # window right
    src(c, "#FFFFFF")
    rr(c, 760, 640, 230, 260, 10)
    c.fill()
    src(c, "#FFE8A3")
    rr(c, 774, 654, 202, 232, 6)
    c.fill()
    src(c, "#FFFFFF")
    c.rectangle(868, 654, 14, 232)
    c.rectangle(774, 762, 202, 14)
    c.fill()
    # door frame
    x, y, w, h = DOOR
    src(c, "#FFFFFF")
    rr(c, x - 22, y - 22, w + 44, h + 22, 10)
    c.fill()
    src(c, "#FFE8A3")  # warm light inside
    c.rectangle(x, y, w, h)
    c.fill()
    src(c, "#F5C77E")
    c.rectangle(x, y + h - 120, w, 120)
    c.fill()
    # porch + steps
    src(c, "#A0693E")
    c.rectangle(0, 1220, W, 50)
    c.fill()
    src(c, "#8B5A3C")
    c.rectangle(0, 1270, W, 30)
    c.fill()
    src(c, "#F8FBFF")
    c.move_to(0, 1300)
    c.curve_to(300, 1270, 700, 1320, W, 1290)
    c.line_to(W, H)
    c.line_to(0, H)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF")
    c.move_to(0, 1226); c.curve_to(200, 1206, 300, 1230, 380, 1222); c.line_to(380, 1232); c.line_to(0, 1236)
    c.close_path(); c.fill()
    # little pine in a pot
    SW.pine(c, 140, 1220, 300)
    return s


def door_panel(c, open_k, t):
    x, y, w, h = DOOR
    ww = w * (1 - 0.82 * open_k)
    src(c, "#2A9D8F")
    c.rectangle(x, y, ww, h)
    c.fill()
    src(c, "#21867A")
    if ww > 60:
        rr(c, x + ww * 0.15, y + 40, ww * 0.7, 180, 8)
        rr(c, x + ww * 0.15, y + 270, ww * 0.7, 200, 8)
        c.fill()
        # wreath
        cx_, cy_ = x + ww / 2, y + 130
        for i in range(14):
            a = i * 2 * math.pi / 14
            circ(c, cx_ + math.cos(a) * 52 * ww / w, cy_ + math.sin(a) * 52, 20, "#2E7D5B")
        circ(c, cx_, cy_ + 50, 14, "#E63946")
        circ(c, x + ww - 26, y + 290, 10, "#FFD166")


# ------------------------------------------------------------------ scenes
def hill(c, t):
    c.set_source_surface(BG, 0, 0)
    c.paint()


def bg_sledders(c, t, n=2):
    for i in range(n):
        u = (t * 0.28 + i * 0.5) % 1.0
        x = lerp(X0 - 40, 720, ease(u))
        y = hill_y(x) + 14
        L = OTHERS[i % 3]
        c.push_group()
        sled_with(c, x, y, hill_ang(x), (RED, BLUE, ("#2EC4B6", "#168A80"))[i % 3],
                  [(-10, L, ["#FFB703", "#4D96FF", "#FF6B8B"][i % 3], "laugh", "cheer")], t, s=0.5)
        c.pop_group_to_source()
        c.paint_with_alpha(max(0.0, min(1.0, u / 0.08, (1 - u) / 0.15)))


def h1(c, t):
    c.save()
    z = lerp(1.0, 1.08, ease(t / 4.5))
    cx, cy = 600, 1100
    camera(c, cx, cy, z)
    hill(c, t)
    bg_sledders(c, t, 2)
    winter_kid(c, 860, FEET, t, SAMI, "#4D96FF", face=-1, mood="worried")
    SNOW.draw(c, t)
    c.restore()
    tx, ty = scr(860, FEET - 360, cx, cy, z)
    label_at(c, t, LAB[0], 800, 820, tx, ty)
    overlay(c, t, CAP[0], cap_y=CAPY)


def h2(c, t):
    c.save()
    z = lerp(1.7, 1.85, ease(t / 4))
    cx, cy = 320, 740
    camera(c, cx, cy, z)
    hill(c, t)
    fx = 110
    sled_with(c, 270, hill_y(270) + 10, hill_ang(270), RED, [], t)
    hands = winter_kid(c, fx, TOP_Y + 6, t, FINN, "#E63946", face=1, mood="happy" if t < 1.2 else "open", s=0.9)
    # rope from hand to sled curl
    src(c, "#2B2D42")
    c.set_line_width(4)
    hx_, hy_ = hands[1]
    c.move_to(hx_, hy_)
    c.curve_to(hx_ + 60, hy_ + 80, 300, hill_y(300) - 20, 390, hill_y(390) - 90)
    c.stroke()
    SNOW.draw(c, t + 3)
    c.restore()
    if t > 1.2:
        ex, ey = scr(fx + 10, TOP_Y - 400, cx, cy, z)
        pop(c, EXCL, ex, ey, t, 1.2)
    tx, ty = scr(fx - 20, TOP_Y - 330, cx, cy, z)
    tx, ty = scr(fx + 60, TOP_Y - 250, cx, cy, z)
    label_at(c, t, LAB[1], 720, 520, tx, ty, t0=0.5)
    overlay(c, t, CAP[1], cap_y=CAPY)


def h3(c, t):
    c.save()
    z = 1.3
    cx, cy = lerp(520, 600, ease(t / 4.5)), 1250
    camera(c, cx, cy, z)
    hill(c, t)
    fx = lerp(120, 470, ease(t / 2.6))
    walking = t < 2.5
    sx_ = fx - 230
    sled_with(c, sx_, FEET - 6, 0, RED, [], t, s=0.85)
    hands = winter_kid(c, fx, FEET, t, FINN, "#E63946", face=1, walk=walking, mood="happy")
    src(c, "#2B2D42")
    c.set_line_width(4)
    hx_, hy_ = hands[0]
    c.move_to(hx_, hy_)
    c.curve_to(hx_ - 40, hy_ + 60, sx_ + 160, FEET - 120, sx_ + 104, FEET - 92)
    c.stroke()
    winter_kid(c, 820, FEET, t, SAMI, "#4D96FF", face=-1, mood="worried" if t < 3.0 else "open")
    SNOW.draw(c, t + 7)
    c.restore()
    bx, by = scr(fx + 60, FEET - 470, cx, cy, z)
    pop(c, ASK, bx + 40, by - 60, t, 2.4)
    overlay(c, t, CAP[2], cap_y=CAPY)


def h4(c, t):
    u = ease(min(1, t / 3.8))
    x = lerp(150, 860, u * u * 0.4 + u * 0.6)
    y = hill_y(x) + 12
    c.save()
    z = 1.35
    cx, cy = x, y - 180
    camera(c, cx, cy, z)
    hill(c, t)
    ang = hill_ang(x)
    speed = 1 - u
    SPRAY.draw(c, x - 60, y, t, k=min(1, speed * 2 + 0.2))
    sled_with(c, x, y, ang, RED, [(-60, FINN, "#E63946", "laugh", "stand"),
                                  (30, SAMI, "#4D96FF", "laugh", "cheer")], t)
    SNOW.draw(c, t + 11)
    c.restore()
    if t > 3.6:
        hearts_up(c, t - 3.6, y0=900, n=5)
    tx, ty = scr(x - 20, y - 260, cx, cy, z)
    label_at(c, t, LAB[3], W / 2, 420, tx, ty, t0=0.9)
    overlay(c, t, CAP[3], cap_y=CAPY)


def h5(c, t):
    c.save()
    z = lerp(1.15, 1.25, ease(t / 4.5))
    cx, cy = 560, 1050
    camera(c, cx, cy, z)
    c.set_source_surface(ROOM, 0, 0)
    c.paint()
    adult(c, 220, 1420, t, MOM, face=1, mood="happy")
    desk(c)
    # coin pile on desk
    n = int(min(14, max(0, (t - 0.6) * 5)))
    r = random.Random(2)
    for i in range(n):
        coin(c, 610 + r.uniform(-70, 70), 1170 - (i // 4) * 12, 1.0, r.uniform(-0.2, 0.2))
    hands = kid(c, 520, 1420, t, FINN, pose="carry", face=1, mood="happy" if t < 2.5 else "laugh")
    shake = math.sin(t * 16) * 0.12
    px, py = hands[0][0] + 40, hands[0][1] - 20
    piggy(c, px + 30, py, math.pi + shake, 0.85)
    for i in range(3):
        k = (t * 2.5 + i / 3) % 1.0
        if t > 0.6:
            coin(c, px + 30 + math.sin(i * 2) * 10, py + 60 + k * 120, 0.9, k * 6)
    c.restore()
    tx, ty = scr(px + 30, py - 60, cx, cy, z)
    label_at(c, t, LAB[4], 760, 360, tx, ty - 30)
    overlay(c, t, CAP[4], cap_y=CAPY)


def h6(c, t):
    c.save()
    z = lerp(1.2, 1.3, ease(t / 4.5))
    cx, cy = 560, 1000
    camera(c, cx, cy, z)
    c.set_source_surface(PORCH, 0, 0)
    c.paint()
    x, y, w, h = DOOR
    open_k = ease((t - 0.5) / 0.6)
    if open_k > 0:
        jump = t > 2.2
        winter_kid(c, x + w / 2 + 20, y + h - 8, t, SAMI_PJ, "#FFFFFF" if False else "#4D96FF", face=1,
                   mood="open" if not jump else "laugh", pose="jump" if jump else "stand")
    door_panel(c, open_k, t)
    # new sled on the porch with a bow + tag
    c.save()
    c.translate(740, 1236)
    sled_body(c, BLUE, 0.95)
    c.restore()
    bow(c, 720, 1170, 0.8)
    src(c, "#2B2D42")
    c.set_line_width(3)
    c.move_to(730, 1175); c.line_to(815, 1100); c.stroke()
    c.save()
    c.translate(830, 1075)
    c.rotate(0.12)
    src(c, "#FFFFFF")
    rr(c, -84, -32, 168, 64, 8)
    c.fill()
    c.set_source_surface(TAG, -TAG.get_width() / 2, -TAG.get_height() / 2 + 2)
    c.paint()
    c.restore()
    SNOW_LIGHT.draw(c, t)
    c.restore()
    tx, ty = scr(830, 1045, cx, cy, z)
    label_at(c, t, LAB[5], 820, 330, tx, ty - 20, t0=1.2)
    overlay(c, t, CAP[5], cap_y=CAPY)


def h7(c, t):
    c.save()
    z = 1.08
    cx, cy = 560, 1080
    camera(c, cx, cy, z)
    hill(c, t)
    u = (t / 5.5)
    xa = lerp(260, 900, ease(u * 1.1))
    xb = lerp(0, 640, ease(u * 1.1))
    for x, cols, L, hat, dy in ((xb, RED, FINN, "#E63946", 0), (xa, BLUE, SAMI, "#4D96FF", 90)):
        y = hill_y(x) + 12 + dy
        SPRAY.draw(c, x - 40, y, t + dy, k=0.8)
        sled_with(c, x, y, hill_ang(x), cols, [(-20, L, hat, "laugh", "cheer")], t)
    SNOW.draw(c, t + 15)
    c.restore()
    hearts_up(c, t, y0=1100, n=8)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("EVERY KID HAD", WHT), ("A SLED EXCEPT", WHT), ("SAMI*", YEL)]),
    caption_img([("BUT FINN, 9,", WHT), ("NOTICED HIM*", YEL)]),
    caption_img([("HE WALKED DOWN", WHT), ("AND ASKED HIM*", YEL)]),
    caption_img([("THEY FLEW DOWN THE", WHT), ("HILL TOGETHER*", YEL)], size=76),
    caption_img([("THAT NIGHT HE OPENED", WHT), ("HIS PIGGY BANK*", YEL)], size=74),
    caption_img([("ON CHRISTMAS MORNING", WHT), ("SAMI FOUND THIS*", YEL)], size=74),
    caption_img([("NOW THEY RACE", WHT), ("EVERY SNOW DAY*", YEL)]),
]
LAB = [label_img("*sami, 7*"), label_img("*finn, 9*"), None, label_img("*best day ever*"),
       label_img("*saved all year*"), label_img("*from finn*"), None]

SCENES = [("h1", 4.5, h1), ("h2", 4.0, h2), ("h3", 4.5, h3), ("h4", 4.5, h4), ("h5", 4.5, h5),
          ("h6", 4.5, h6), ("h7", 5.5, h7)]

MUSIC = dict(bpm=90, dur=32.0,
             prog=[[53, 57, 60, 65], [50, 53, 57, 62], [46, 50, 53, 58], [48, 52, 55, 60]],
             mel=[77, 76, 74, 72, 74, 77, 81, 79, 77, 74, 72, 74, 77, 74, 72, 69,
                  70, 72, 74, 77, 74, 72, 70, 69, 72, 74, 76, 79, 77, 76, 72, 72])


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


BG = hill_bg()
ROOM = room_bg()
PORCH = porch_bg()
SNOW = SW.Snow(70, 5)
SNOW_LIGHT = SW.Snow(35, 9)
SPRAY = Spray(4)
EXCL = text_surface("!", 120, "#FFE135", stroke=10)
ASK = bubble("Wanna ride with me?", size=54)
TAG = text_surface("From Finn", 30, "#E63946", path=HAND)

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
