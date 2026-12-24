"""Story: she ran the rest of the race with her little brother.
It's Max's first big race at school field day. Max, 6, trips and falls while everyone runs ahead.
In the bleachers his big sister Hana, 10, jumps up, runs onto the track and helps him up -
"let's finish together!" They run the rest of the way hand in hand and the whole crowd cheers for
him. At home she makes him his own cardboard gold medal, and he wears it every day.
Usage: python3 she-ran-the-race-with-him.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_race")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-ran-the-race-with-him"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), adult(), hearts_up(), label_at(), scr(), text_surface(), confetti()
SL = _load("he-shared-his-sled")  # sit_kid(), bubble(), pop()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, hearts_up, label_at, scr, text_surface, confetti = (LS.kid, LS.hearts_up, LS.label_at, LS.scr,
                                                         LS.text_surface, LS.confetti)
sit_kid, bubble, pop = SL.sit_kid, SL.bubble, SL.pop

CAPY = 1700
ROWS = [780, 890, 1000, 1110]        # bleacher seat lines
LANES = [1310, 1380, 1450]          # feet lines on the track
FIN_X = 760

MAX = dict(skin="#F6C89F", hair="#E9B949", shirt="#4D96FF", stripe="#FFFFFF", pants="#2B2D42", boy=True)
HANA = dict(skin="#F6C89F", hair="#B5651D", shirt="#FF6B8B", stripe="#FFD6E0", pants="#3D405B", bow="#FFE135")
RUNNERS = [dict(skin="#8D5524", hair="#1B1B1B", shirt="#E63946", stripe="#FFD6D9", pants="#335C67", boy=True),
           dict(skin="#E0AC69", hair="#3B2A20", shirt="#90BE6D", stripe="#E6F4D7", pants="#3D405B", bow="#FF6B8B"),
           dict(skin="#F1C27D", hair="#6B4226", shirt="#FFB703", stripe="#FFF1C1", pants="#2F3E46", boy=True)]
SKINS = ["#F6C89F", "#E0AC69", "#C68C53", "#8D5524", "#F1C27D"]
HAIRS = ["#2B1B17", "#6B4226", "#B5651D", "#1B1B1B", "#D9D9D9", "#E9B949"]
SHIRTS = ["#E63946", "#4D96FF", "#2EC4B6", "#FFB703", "#B388EB", "#FF8C42", "#90BE6D", "#F15BB5"]
HANA_ROW, HANA_X = 2, 330


# ------------------------------------------------------------------ props
def bib(c, x, feet, s=1.0, num="7"):
    src(c, "#FFFFFF")
    rr(c, x - 30 * s, feet - 205 * s, 60 * s, 50 * s, 6 * s)
    c.fill()
    put(c, NUMS[num], x, feet - 180 * s, s)


def runner(c, x, feet, t, L, s=1.0, num=None, ph0=0.0, mood="happy", speed=1.7):
    hands = kid(c, x, feet, t * speed, L, walk=True, face=1, mood=mood, s=s, ph0=ph0)
    if num:
        lift = abs(math.sin(t * speed * 9 + ph0)) * 12 * s
        bib(c, x, feet - lift, s, num)
    return hands


def medal(c, x, y, s=1.0, t=0.0, ribbon_to=None):
    if ribbon_to:
        src(c, "#4D96FF")
        c.set_line_width(14 * s)
        for p in ribbon_to:
            c.move_to(x, y - 30 * s)
            c.line_to(*p)
            c.stroke()
    circ(c, x, y, 46 * s, "#C98A00")
    circ(c, x, y, 40 * s, "#FFD166")
    put(c, ONE, x, y + 2 * s, s)
    # sparkle
    k = (math.sin(t * 5) + 1) / 2
    src(c, "#FFFFFF", 0.4 + 0.5 * k)
    c.set_line_width(5 * s)
    for a in range(4):
        ang = a * math.pi / 2
        c.move_to(x + 50 * s + math.cos(ang) * 6 * s, y - 40 * s + math.sin(ang) * 6 * s)
        c.line_to(x + 50 * s + math.cos(ang) * 20 * s, y - 40 * s + math.sin(ang) * 20 * s)
    c.stroke()


def dust(c, x, y, t, t0):
    if t < t0 or t > t0 + 0.9:
        return
    u = (t - t0) / 0.9
    for i in range(6):
        a = math.pi + i * math.pi / 5
        circ(c, x + math.cos(a) * 90 * u, y + math.sin(a) * 30 * u - 10, 24 * (1 - u) + 4, "#E4C9A6", 1 - u)


# ------------------------------------------------------------------ crowd + background
def field_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, 800)
    g.add_color_stop_rgba(0, *hx("#5BC0EB"))
    g.add_color_stop_rgba(1, *hx("#C9EEFF"))
    c.set_source(g)
    c.paint()
    circ(c, 880, 250, 90, "#FFF4B0")
    for cx, cy, sc in ((200, 230, 1.0), (620, 380, 0.75)):
        for dx, dy, r in ((0, 0, 60), (55, -20, 70), (115, 5, 55), (55, 25, 55)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.9)
    rnd = random.Random(5)
    for i in range(8):
        x = i * 150 + rnd.uniform(-20, 20)
        for k in range(5):
            circ(c, x + rnd.uniform(-50, 50), 600 + rnd.uniform(-40, 30), rnd.uniform(50, 80),
                 ["#6DB05A", "#86C46B", "#5A9E48"][k % 3])
    # bleacher frame
    src(c, "#9AA5B1")
    c.rectangle(0, 660, W, 520)
    c.fill()
    src(c, "#7D8792")
    c.rectangle(250, 566, 14, 100)
    c.rectangle(816, 566, 14, 100)
    c.fill()
    # banner
    src(c, "#E63946")
    rr(c, 260, 470, 560, 96, 14)
    c.fill()
    put(c, BANNER, W / 2, 518)
    # grass strip + rail
    src(c, "#7CCB5B")
    c.rectangle(0, 1160, W, 100)
    c.fill()
    src(c, "#FFFFFF")
    c.rectangle(0, 1200, W, 14)
    c.fill()
    for x in range(20, W, 120):
        c.rectangle(x, 1200, 12, 50)
    c.fill()
    # track
    src(c, "#D9653B")
    c.rectangle(0, 1250, W, 230)
    c.fill()
    src(c, "#FFFFFF", 0.9)
    for y in (1250, 1340, 1410, 1478):
        c.rectangle(0, y, W, 6)
    c.fill()
    # foreground grass
    g = cairo.LinearGradient(0, 1480, 0, H)
    g.add_color_stop_rgba(0, *hx("#7CCB5B"))
    g.add_color_stop_rgba(1, *hx("#5DB443"))
    c.set_source(g)
    c.rectangle(0, 1484, W, H)
    c.fill()
    for i in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(1530, H)
        src(c, "#4E9C38", 0.7)
        c.set_line_width(5)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx in (-10, 0, 10):
            c.move_to(x, y)
            c.line_to(x + dx * 1.5, y - 22)
        c.stroke()
    return s


def make_crowd():
    r = random.Random(12)
    crowd = []
    for ri, y in enumerate(ROWS):
        x = r.uniform(30, 80)
        while x < W:
            if not (ri == HANA_ROW and abs(x - HANA_X) < 90):
                crowd.append((ri, x + r.uniform(-8, 8), y, r.choice(SKINS), r.choice(HAIRS), r.choice(SHIRTS),
                              r.uniform(0.85, 1.05), r.uniform(0, 6)))
            x += r.uniform(130, 165)
    return crowd


def plank(c, y):
    src(c, "#C7D0D9")
    c.rectangle(0, y - 6, W, 20)
    c.fill()
    src(c, "#7D8792")
    c.rectangle(0, y + 14, W, 6)
    c.fill()


def person(c, x, y, skin, hair, shirt, s, ph, cheer, t):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    bounce = abs(math.sin(t * 6 + ph)) * 10 * cheer
    c.translate(0, -bounce)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if cheer > 0:
        src(c, shirt)
        c.set_line_width(16)
        for sd in (-1, 1):
            hxp = sd * 52
            hyp = -150 - 40 * cheer + math.sin(t * 8 + ph + sd) * 10 * cheer
            c.move_to(sd * 30, -96); c.line_to(hxp, hyp); c.stroke()
            circ(c, hxp, hyp, 10, skin)
    src(c, shirt)
    rr(c, -38, -100, 76, 104, 26)
    c.fill()
    circ(c, 0, -134, 36, skin)
    src(c, hair)
    c.arc(0, -140, 37, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    circ(c, -12, -130, 5, "#2B2D42")
    circ(c, 12, -130, 5, "#2B2D42")
    src(c, "#7A3E2B")
    c.set_line_width(4)
    if cheer > 0:
        c.arc(0, -118, 9, 0, math.pi)
        c.close_path()
        c.fill()
    else:
        c.arc(0, -120, 8, 0.15 * math.pi, 0.85 * math.pi)
        c.stroke()
    c.restore()


def bleachers(c, t, cheer=0.0, hana=None):
    """hana: callable drawn after her row"""
    for ri, y in enumerate(ROWS):
        plank(c, y)
        for p in CROWD:
            if p[0] == ri:
                person(c, p[1], p[2], p[3], p[4], p[5], p[6], p[7], cheer, t)
        if ri == HANA_ROW and hana:
            hana()


def world(c, t, cheer=0.0, hana_seat=True):
    c.set_source_surface(BG, 0, 0)
    c.paint()

    def h():
        if hana_seat:
            sit_kid(c, HANA_X, ROWS[HANA_ROW], t, HANA, None, face=0, mood="happy", s=0.62)
    bleachers(c, t, cheer, h)


# ------------------------------------------------------------------ scenes
def r1(c, t):
    c.save()
    z = 1.05
    cx, cy = 540, 1080
    camera(c, cx, cy, z)
    world(c, t)
    for i, L in enumerate(RUNNERS):
        x = -120 + t * 300 + i * 70
        runner(c, x, LANES[i % 2], t, L, s=0.85, num=str(i + 3), ph0=i)
    mx = -140 + t * 210
    runner(c, mx, LANES[2], t, MAX, s=0.75, num="7", ph0=2)
    c.restore()
    tx, ty = scr(mx, LANES[2] - 290, cx, cy, z)
    label_at(c, t, LAB[0], max(200, tx + 40), 520, tx, ty, t0=0.9)
    overlay(c, t, CAP[0], cap_y=CAPY)


def r2(c, t):
    c.save()
    z = lerp(1.45, 1.6, ease(t / 4))
    cx, cy = 520, 1120
    camera(c, cx, cy, z)
    world(c, t)
    mx = 470
    for i, L in enumerate(RUNNERS):
        x = 700 + t * 320 + i * 80
        runner(c, x, LANES[i % 2], t, L, s=0.85, num=str(i + 3), ph0=i)
    if t < 0.55:
        runner(c, lerp(360, mx, t / 0.55), LANES[2], t, MAX, s=0.75, num="7")
    else:
        sit_kid(c, mx, LANES[2] - 6, t, MAX, None, face=1, mood="sad", s=0.75)
        bib(c, mx, LANES[2] - 6 + 86 * 0.75, 0.75)
        dust(c, mx + 40, LANES[2], t, 0.55)
    c.restore()
    overlay(c, t, CAP[1], cap_y=CAPY)


def r3(c, t):
    c.save()
    z = lerp(1.8, 1.95, ease(t / 4))
    cx, cy = HANA_X + 60, 900
    camera(c, cx, cy, z)
    up = ease((t - 0.7) / 0.35)

    def hana():
        if up <= 0:
            sit_kid(c, HANA_X, ROWS[HANA_ROW], t, HANA, None, face=0, mood="happy", s=0.62)
        else:
            feet = ROWS[HANA_ROW] + 86 * 0.62 * (1 - up)
            kid(c, HANA_X, feet, t, HANA, pose="jump" if t > 1.4 else "stand", face=1,
                mood="open" if t < 1.4 else "worried", s=0.62)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    bleachers(c, t, 0.0, hana)
    c.restore()
    if t > 1.0:
        ex, ey = scr(HANA_X, ROWS[HANA_ROW] - 290, cx, cy, z)
        pop(c, EXCL, ex + 70, ey - 40, t, 1.0)
    tx, ty = scr(HANA_X - 45, ROWS[HANA_ROW] - 215, cx, cy, z)
    label_at(c, t, LAB[2], 260, 330, tx, ty, t0=0.9)
    overlay(c, t, CAP[2], cap_y=CAPY)


def r4(c, t):
    c.save()
    z = 1.4
    cx, cy = 480, 1150
    camera(c, cx, cy, z)
    world(c, t, hana_seat=False)
    mx = 560
    hx_ = lerp(80, 440, ease(t / 1.8))
    if t < 1.8:
        runner(c, hx_, LANES[1], t, HANA, s=0.85, mood="worried", speed=1.5)
    else:
        kid(c, hx_, LANES[1], t, HANA, pose="reach", face=1, mood="happy", s=0.85)
    if t < 2.7:
        sit_kid(c, mx, LANES[2] - 6, t, MAX, None, face=1, mood="sad" if t < 2.0 else "open", s=0.75)
        bib(c, mx, LANES[2] - 6 + 86 * 0.75, 0.75)
    else:
        hands = kid(c, mx - 20, LANES[2], t, MAX, face=-1, mood="happy", s=0.75)
        bib(c, mx - 20, LANES[2], 0.75)
    c.restore()
    bx, by = scr(hx_, LANES[1] - 330, cx, cy, z)
    pop(c, TOGETHER, bx + 60, by - 120, t, 2.2)
    overlay(c, t, CAP[3], cap_y=CAPY)


def pair(c, x, t, mood_m="happy", mood_h="happy", jump=False):
    hh = kid(c, x, LANES[1], t * 1.3, HANA, walk=not jump, face=1, mood=mood_h, s=0.85,
             pose="jump" if jump else "stand")
    mh = kid(c, x + 120, LANES[2], t * 1.3, MAX, walk=not jump, face=1, mood=mood_m, s=0.75, ph0=1.5,
             pose="jump" if jump else "stand")
    bib(c, x + 120, LANES[2] - (abs(math.sin(t * 1.3 * 9 + 1.5)) * 12 * 0.75 if not jump else
                                abs(math.sin(t * 1.3 * 6 + 1.5)) * 30 * 0.75), 0.75)
    if not jump:
        src(c, HANA["skin"])
        c.set_line_width(14)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(*hh[1])
        c.line_to(*mh[0])
        c.stroke()
        circ(c, (hh[1][0] + mh[0][0]) / 2, (hh[1][1] + mh[0][1]) / 2, 13, HANA["skin"])


def r5(c, t):
    c.save()
    z = 1.3
    x = lerp(80, 460, t / 4.5)
    cx, cy = x + 140, 1130
    camera(c, cx, cy, z)
    world(c, t, cheer=ease((t - 0.8) / 0.6), hana_seat=False)
    pair(c, x, t)
    c.restore()
    tx, ty = scr(x - 20, LANES[1] - 330, cx, cy, z)
    label_at(c, t, LAB[4], max(240, tx - 60), 560, tx, ty - 10, t0=1.0)
    overlay(c, t, CAP[4], cap_y=CAPY)


def r6(c, t):
    c.save()
    z = 1.15
    cx, cy = 560, 1100
    camera(c, cx, cy, z)
    world(c, t, cheer=1.0, hana_seat=False)
    # finish line
    src(c, "#FFFFFF")
    for k in range(10):
        if k % 2 == 0:
            c.rectangle(FIN_X, 1250 + k * 23, 26, 23)
            c.rectangle(FIN_X + 26, 1250 + (k + 1) * 23, 26, 23)
    c.fill()
    src(c, "#2B2D42")
    c.rectangle(FIN_X - 10, 1050, 12, 200)
    c.fill()
    put(c, FINISH, FIN_X, 1030)
    x = lerp(380, 780, ease(t / 2.2))
    pair(c, x, t, mood_m="laugh", mood_h="laugh", jump=t > 2.3)
    c.restore()
    if t > 1.6:
        confetti(c, t - 1.6)
    label_at(c, t, LAB[5], W / 2, 420, W / 2 - 60, 640, t0=1.6)
    overlay(c, t, CAP[5], cap_y=CAPY)


def room_day():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#CDEBD9")
    c.paint()
    src(c, "#BFE3CE")
    for x in range(0, W, 100):
        c.rectangle(x, 0, 46, 1300)
    c.fill()
    # window
    wx, wy, ww, wh = 600, 330, 380, 420
    src(c, "#FFFFFF")
    rr(c, wx - 20, wy - 20, ww + 40, wh + 40, 14)
    c.fill()
    g = cairo.LinearGradient(0, wy, 0, wy + wh)
    g.add_color_stop_rgba(0, *hx("#5BC0EB"))
    g.add_color_stop_rgba(1, *hx("#C9EEFF"))
    c.set_source(g)
    c.rectangle(wx, wy, ww, wh)
    c.fill()
    circ(c, wx + 280, wy + 110, 50, "#FFF4B0")
    circ(c, wx + 90, wy + 330, 90, "#6DB05A")
    circ(c, wx + 200, wy + 380, 80, "#86C46B")
    src(c, "#FFFFFF")
    c.rectangle(wx + ww / 2 - 7, wy, 14, wh)
    c.rectangle(wx, wy + wh / 2 - 7, ww, 14)
    c.fill()
    # little star poster
    src(c, "#FFFFFF")
    rr(c, 120, 360, 260, 320, 10)
    c.fill()
    src(c, "#FFE135")
    c.move_to(250, 420)
    for i in range(1, 10):
        a = -math.pi / 2 + i * math.pi / 5
        rad = 110 if i % 2 == 0 else 45
        c.line_to(250 + math.cos(a) * rad, 530 + math.sin(a) * rad)
    c.close_path()
    c.fill()
    # floor
    src(c, "#C89B6D")
    c.rectangle(0, 1300, W, H)
    c.fill()
    src(c, "#B08257")
    for y in range(1350, H, 90):
        c.rectangle(0, y, W, 6)
    c.fill()
    # rug
    src(c, "#FF8FA3")
    c.save(); c.translate(540, 1480); c.scale(1, 0.25); c.arc(0, 0, 420, 0, 2 * math.pi); c.restore(); c.fill()
    return s


def r7(c, t):
    c.save()
    z = lerp(1.25, 1.35, ease(t / 5.5))
    cx, cy = 540, 1100
    camera(c, cx, cy, z)
    c.set_source_surface(ROOM, 0, 0)
    c.paint()
    hx_, mx = 380, 660
    hh = kid(c, hx_, 1470, t, HANA, pose="carry" if t < 1.6 else "cheer", face=1, mood="happy", s=1.0)
    mood = "open" if t < 1.6 else "laugh"
    kid(c, mx, 1470, t, MAX, face=-1, mood=mood, s=0.85,
        pose="jump" if t > 2.6 else "stand")
    lift = abs(math.sin(t * 6)) * 30 * 0.85 if t > 2.6 else 0
    if t < 1.6:
        # holding the medal out toward him
        mx_, my_ = lerp(hh[0][0] + 40, mx - 20, ease(t / 1.4)), lerp(hh[0][1] - 10, 1470 - 340, ease(t / 1.4))
        medal(c, mx_, my_ + 40, 0.9, t, ribbon_to=[(mx_ - 40, my_ - 60), (mx_ + 40, my_ - 60)])
    else:
        neck_y = 1470 - lift - 225 * 0.85
        src(c, "#4D96FF")
        c.set_line_width(12)
        c.move_to(mx - 30, neck_y); c.line_to(mx, neck_y + 70); c.line_to(mx + 30, neck_y); c.stroke()
        medal(c, mx, neck_y + 100, 0.8, t)
    c.restore()
    if t > 1.6:
        hearts_up(c, t - 1.6, y0=1100, n=9)
    tx, ty = scr(mx + 44, 1470 - 225 * 0.85 + 100, cx, cy, z)
    label_at(c, t, LAB[6], 760, 960, tx + 6, ty - 20, t0=2.0)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("IT WAS MAX'S", WHT), ("FIRST BIG RACE*", YEL)]),
    caption_img([("BUT HE TRIPPED", WHT), ("AND FELL BEHIND*", YEL)]),
    caption_img([("HIS BIG SISTER", WHT), ("JUMPED UP*", YEL)]),
    caption_img([("SHE RAN ONTO THE", WHT), ("TRACK TO HELP HIM*", YEL)], size=74),
    caption_img([("THEY RAN THE REST", WHT), ("HAND IN HAND*", YEL)], size=78),
    caption_img([("AND THE WHOLE CROWD", WHT), ("CHEERED FOR HIM*", YEL)], size=74),
    caption_img([("SHE MADE HIM HIS", WHT), ("OWN GOLD MEDAL*", YEL)]),
]
LAB = [label_img("*max, 6*"), None, label_img("*hana, 10*"), None, label_img("*together*"),
       label_img("*loudest cheer of the day*"), label_img("*he wears it every day*")]

SCENES = [("r1", 4.5, r1), ("r2", 4.0, r2), ("r3", 4.0, r3), ("r4", 4.5, r4), ("r5", 4.5, r5),
          ("r6", 4.5, r6), ("r7", 5.5, r7)]

MUSIC = dict(bpm=80, dur=31.5,
             prog=[[55, 59, 62, 67], [52, 55, 59, 64], [48, 52, 55, 60], [50, 54, 57, 62]],
             mel=[74, 76, 79, 76, 74, 71, 74, 76, 76, 74, 71, 74, 79, 78, 76, 74,
                  72, 74, 76, 79, 76, 72, 71, 72, 74, 76, 78, 81, 79, 78, 74, 74])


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


NUMS = {str(n): text_surface(str(n), 34, "#2B2D42") for n in range(10)}
ONE = text_surface("#1", 40, "#9D6B00")
BANNER = text_surface("FIELD DAY", 64, "#FFFFFF")
FINISH = text_surface("FINISH", 40, "#FFFFFF", stroke=6)
EXCL = text_surface("!", 120, "#FFE135", stroke=10)
TOGETHER = bubble("Let's finish together!", size=52)
BG = field_bg()
ROOM = room_day()
CROWD = make_crowd()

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
