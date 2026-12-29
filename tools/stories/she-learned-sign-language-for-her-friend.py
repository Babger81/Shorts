"""Story: she learned sign language for her new friend.
The new girl, Mei, 7, always sits alone on the bench at recess. The other kids call "wanna play?" but
Mei is deaf and can't hear them. Ruby, 8, notices, and practices sign language every night on her
tablet. Next day she walks up to the bench and signs "want to play?". Mei's whole face lights up and she
signs back. They play all recess, and now the whole class is learning to sign.
Usage: python3 she-learned-sign-language-for-her-friend.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_sign")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-learned-sign-language-for-her-friend"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


SL = _load("he-shared-his-sled")  # bubble(), pop(), sit_kid(), room_bg(), desk()
FN = _load("they-painted-his-old-fence")  # handprint()
LS = SL.LS
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, hearts_up, label_at, scr, confetti, text_surface = (LS.kid, LS.hearts_up, LS.label_at, LS.scr,
                                                         LS.confetti, LS.text_surface)
bubble, pop, sit_kid, handprint = SL.bubble, SL.pop, SL.sit_kid, FN.handprint

CAPY = 1700
YG = 1460            # playground feet line
SEAT = 1350          # bench seat
MEI = dict(skin="#F1C27D", hair="#1B1212", shirt="#4CC9F0", stripe="#FFFFFF", pants="#3D405B", bow="#FF6B8B")
RUBY = dict(skin="#E0AC69", hair="#6B3E26", shirt="#FFC300", stripe="#FFFFFF", pants="#5E60CE", bow="#E63946")
KIDS = [
    dict(skin="#8D5524", hair="#1B1B1B", shirt="#E63946", stripe="#FFD6D9", pants="#335C67", boy=True),
    dict(skin="#F6C89F", hair="#C8553D", shirt="#90BE6D", stripe="#E9F5DB", pants="#3D405B", boy=True),
    dict(skin="#C68642", hair="#2B1B17", shirt="#B388EB", stripe="#EBDDFF", pants="#3D405B", bow="#FFB703"),
    dict(skin="#F1C27D", hair="#A0522D", shirt="#2A9D8F", stripe="#BFE8E1", pants="#264653", boy=True),
]


def cap(lines, size=84):
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


# ------------------------------------------------------------------ helpers
def aid(c, x, feet, s=1.0, side=1, lift=0.0):
    """little blue hearing aid tucked behind the ear"""
    hy = feet - 285 * s - lift
    ex, ey = x + side * 57 * s, hy + 10 * s
    src(c, "#2E86DE")
    c.save()
    c.translate(ex + side * 6 * s, ey - 6 * s)
    c.rotate(side * 0.3)
    c.scale(1, 1.6)
    c.arc(0, 0, 9 * s, 0, 2 * math.pi)
    c.restore()
    c.fill()
    circ(c, ex, ey, 5 * s, "#9AD0F5")


def palms(c, hands, t, col, s=1.0, wig=1.0, ph=0.0):
    for i, (px, py) in enumerate(hands):
        sd = -1 if i == 0 else 1
        rot = sd * 0.25 + math.sin(t * 6 + i * 1.7 + ph) * 0.25 * wig
        c.save()
        c.translate(px, py)
        if sd < 0:
            c.scale(-1, 1)
        handprint(c, 0, 8 * s, 1.05 * s, col, rot=rot)
        c.restore()


def sparkles(c, x, y, t, n=4, r0=70):
    for k in range(n):
        a = t * 2 + k * 2 * math.pi / n
        sx, sy = x + math.cos(a) * r0, y + math.sin(a) * r0 * 0.6
        sz = 10 + 5 * math.sin(t * 8 + k)
        src(c, "#FFE135")
        c.move_to(sx, sy - sz * 1.6); c.line_to(sx + sz * 0.4, sy - sz * 0.4); c.line_to(sx + sz * 1.6, sy)
        c.line_to(sx + sz * 0.4, sy + sz * 0.4); c.line_to(sx, sy + sz * 1.6); c.line_to(sx - sz * 0.4, sy + sz * 0.4)
        c.line_to(sx - sz * 1.6, sy); c.line_to(sx - sz * 0.4, sy - sz * 0.4); c.close_path(); c.fill()


def signer(c, x, feet, t, L, mood="laugh", s=1.0, ph=0.0, high=True, face=0):
    hands = kid(c, x, feet, t, L, pose="cheer" if high else "reach", face=face, mood=mood, s=s, ph0=ph)
    palms(c, hands, t, L["skin"], s, ph=ph)
    return hands


def bench_back(c, x0, x1):
    src(c, "#7A4E33")
    for x in (x0 + 30, x1 - 30):
        rr(c, x - 12, SEAT - 190, 24, YG - SEAT + 190, 8)
    c.fill()
    src(c, "#E07A5F")
    for y in (SEAT - 180, SEAT - 120):
        rr(c, x0, y, x1 - x0, 40, 12)
    c.fill()


def bench_seat(c, x0, x1):
    src(c, "#C8553D")
    rr(c, x0 - 10, SEAT - 6, x1 - x0 + 20, 30, 12)
    c.fill()


def ball(c, x, y, r, rot):
    circ(c, x, y, r, "#FF6B8B")
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    src(c, "#FFFFFF")
    c.set_line_width(r * 0.22)
    c.arc(0, 0, r * 0.7, -0.6, 0.6)
    c.stroke()
    c.arc(0, 0, r * 0.7, math.pi - 0.6, math.pi + 0.6)
    c.stroke()
    c.restore()


# ------------------------------------------------------------------ backgrounds
def playground_bg(kind="day"):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    if kind == "eve":
        sky = [(0, "#F7B267"), (0.6, "#F9C7A0"), (1, "#FDE7CF")]
        sun = (250, 700, "#FFE8A3")
    else:
        sky = [(0, "#4FB3E8"), (0.6, "#9BE0F5"), (1, "#E0F7FF")]
        sun = (870, 280, "#FFF4B0")
    g = cairo.LinearGradient(0, 0, 0, 1150)
    for o, col in sky:
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    rg = cairo.RadialGradient(sun[0], sun[1], 40, sun[0], sun[1], 400)
    rg.add_color_stop_rgba(0, *hx(sun[2], 0.9))
    rg.add_color_stop_rgba(1, *hx(sun[2], 0))
    c.set_source(rg)
    c.paint()
    circ(c, sun[0], sun[1], 80, sun[2])
    for cx, cy, sc in ((140, 260, 1.0), (560, 400, 0.8)):
        for dx, dy, r in ((0, 0, 50), (50, -20, 62), (105, 5, 46), (50, 22, 46)):
            circ(c, cx + dx * sc, cy + dy * sc, r * sc, "#FFFFFF", 0.85)
    # school building
    src(c, "#D9776A")
    c.rectangle(120, 700, 840, 420)
    c.fill()
    src(c, "#B85C50")
    c.move_to(90, 700); c.line_to(540, 560); c.line_to(990, 700); c.close_path(); c.fill()
    circ(c, 540, 650, 44, "#FFFFFF")
    src(c, "#2B2D42"); c.set_line_width(5)
    c.move_to(540, 650); c.line_to(540, 622); c.move_to(540, 650); c.line_to(560, 660); c.stroke()
    for i in range(5):
        wx = 170 + i * 160
        if i == 2:
            continue
        for wy in (760, 930):
            src(c, "#FFFFFF"); rr(c, wx - 6, wy - 6, 112, 112, 10); c.fill()
            src(c, "#BDE7F7"); rr(c, wx, wy, 100, 100, 6); c.fill()
    src(c, "#7A4E33")
    rr(c, 480, 960, 120, 160, 14); c.fill()
    # fence
    src(c, "#9AA5B1")
    c.set_line_width(5)
    for x in range(0, W + 40, 40):
        c.move_to(x, 1040); c.line_to(x + 40, 1120); c.move_to(x + 40, 1040); c.line_to(x, 1120)
    c.stroke()
    c.set_line_width(10)
    c.move_to(0, 1040); c.line_to(W, 1040); c.stroke()
    # grass
    g = cairo.LinearGradient(0, 1110, 0, H)
    g.add_color_stop_rgba(0, *hx("#8BCF6A"))
    g.add_color_stop_rgba(1, *hx("#5DB443"))
    c.set_source(g)
    c.rectangle(0, 1110, W, H)
    c.fill()
    rnd = random.Random(4)
    R.tree(c, 40, 1130, 380, ["#5DB443", "#6FBF4F", "#4E9F3D"], rnd)
    R.tree(c, 1040, 1130, 320, ["#5DB443", "#6FBF4F", "#4E9F3D"], rnd)
    # slide (left, far)
    src(c, "#4D96FF")
    c.set_line_width(14)
    c.move_to(160, 1200); c.line_to(160, 1000); c.move_to(240, 1200); c.line_to(240, 1000); c.stroke()
    for y in range(1030, 1200, 40):
        c.move_to(160, y); c.line_to(240, y)
    c.set_line_width(8); c.stroke()
    src(c, "#FFD166")
    c.move_to(240, 1000); c.line_to(270, 1000); c.curve_to(330, 1080, 360, 1190, 420, 1200)
    c.line_to(400, 1222); c.curve_to(340, 1210, 300, 1100, 240, 1030); c.close_path(); c.fill()
    # sand path
    src(c, "#E9D8A6", 0.8)
    c.move_to(0, 1520)
    c.curve_to(300, 1440, 700, 1600, W, 1500)
    c.line_to(W, 1640); c.curve_to(700, 1720, 300, 1580, 0, 1660); c.close_path(); c.fill()
    for i in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(1250, H)
        src(c, "#4E9F3D", 0.7)
        c.set_line_width(5)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx in (-10, 0, 10):
            c.move_to(x, y)
            c.line_to(x + dx * 1.5, y - 22)
        c.stroke()
    return s


def tablet(c, x, y, t):
    src(c, "#2B2D42")
    rr(c, x - 110, y - 160, 220, 160, 16); c.fill()
    src(c, "#E0F2FF")
    rr(c, x - 96, y - 146, 192, 132, 8); c.fill()
    handprint(c, x - 30, y - 70, 1.0, "#F6C89F", rot=math.sin(t * 4) * 0.3)
    put(c, ABC, x + 45, y - 80, 0.9)
    src(c, "#6E4429")
    c.move_to(x - 30, y); c.line_to(x + 30, y); c.line_to(x + 50, y + 26); c.line_to(x - 50, y + 26)
    c.close_path(); c.fill()


def world(c, bg):
    c.set_source_surface(bg, 0, 0)
    c.paint()


def runners(c, t, n=3, x0=0):
    for i in range(n):
        L = KIDS[i]
        x = (x0 + 150 + i * 260 + t * 220) % (W + 300) - 150
        kid(c, x, YG - 120 - (i % 2) * 40, t, L, walk=True, face=1, mood="laugh", s=0.7, ph0=i)


# ------------------------------------------------------------------ scenes
MEI_X = 820


def mei_bench(c, t, mood="sad", face=-1, s=1.0):
    sit_kid(c, MEI_X, SEAT, t, MEI, None, face=face, mood=mood, s=s)
    aid(c, MEI_X, SEAT + 86, s, side=1)


def p1(c, t):
    z = lerp(1.1, 1.25, ease(t / 4.5))
    cx, cy = 600, 1200
    c.save()
    camera(c, cx, cy, z)
    world(c, BG)
    runners(c, t)
    bx = 1.5 * math.sin(t * 2)
    ball(c, 300 + bx * 40, 1300 - abs(math.sin(t * 4)) * 120, 34, t * 3)
    bench_back(c, 660, 1000)
    mei_bench(c, t)
    bench_seat(c, 660, 1000)
    c.restore()
    sx, sy = scr(MEI_X, SEAT - 280, cx, cy, z)
    label_at(c, t, LAB[0], 700, 560, sx, sy - 10)
    overlay(c, t, CAP[0], cap_y=CAPY)


def p2(c, t):
    z = 1.25
    cx, cy = 560, 1200
    c.save()
    camera(c, cx, cy, z)
    world(c, BG)
    for i in range(2):
        kid(c, 200 + i * 150, YG, t, KIDS[i], pose="cheer" if i == 0 else "stand", face=1, mood="open",
            s=0.9, ph0=i)
    bench_back(c, 660, 1000)
    mei_bench(c, t)
    bench_seat(c, 660, 1000)
    c.restore()
    pop(c, CALL, 360, 640, t, 0.5)
    sx, sy = scr(MEI_X + 66, SEAT + 86 - 290, cx, cy, z)
    label_at(c, t, LAB[1], 900, 640, sx + 8, sy - 20, t0=1.6)
    overlay(c, t, CAP[1], cap_y=CAPY)


def p3(c, t):
    z = lerp(1.2, 1.3, ease(t / 4.5))
    cx, cy = 560, 1100
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_ROOM)
    signer(c, 640, 1385, t, RUBY, mood="happy")
    SL.desk(c)
    tablet(c, 420, 1180, t)
    c.restore()
    sx, sy = scr(640, 1385 - 360, cx, cy, z)
    label_at(c, t, LAB[2], 880, 520, sx + 30, sy - 10)
    overlay(c, t, CAP[2], cap_y=CAPY)


def p4(c, t):
    z = 1.3
    cx, cy = 640, 1200
    c.save()
    camera(c, cx, cy, z)
    world(c, BG)
    bench_back(c, 660, 1000)
    mei_bench(c, t, mood="sad" if t < 2.0 else "open")
    bench_seat(c, 660, 1000)
    k = ease(t / 1.4)
    x = lerp(150, 470, k)
    if t < 1.4:
        kid(c, x, YG + 20, t, RUBY, walk=True, face=1, mood="happy")
    else:
        hs = signer(c, x, YG + 20, t, RUBY, mood="laugh", ph=0.5)
        sparkles(c, x, YG + 20 - 420, t, r0=110)
    c.restore()
    overlay(c, t, CAP[3], cap_y=CAPY)


def p5(c, t):
    z = lerp(1.35, 1.5, ease(t / 4.0))
    cx, cy = 660, 1150
    c.save()
    camera(c, cx, cy, z)
    world(c, BG)
    bench_back(c, 660, 1000)
    bench_seat(c, 660, 1000)
    signer(c, 470, YG + 20, t, RUBY, mood="laugh", high=False, face=1, ph=0.3)
    up = ease(t / 0.6)
    feet = lerp(SEAT + 86, YG + 10, up)
    signer(c, MEI_X, feet, t, MEI, mood="laugh", ph=1.2)
    aid(c, MEI_X, feet, 1.0, side=1, lift=abs(math.sin(t * 7 + 1.2)) * 10)
    sparkles(c, MEI_X, feet - 420, t, r0=120)
    c.restore()
    hearts_up(c, t, y0=1050, n=9, seed=4, x0=320, x1=980)
    overlay(c, t, CAP[4], cap_y=CAPY)


def p6(c, t):
    z = lerp(1.2, 1.3, ease(t / 4.5))
    cx, cy = 540, 1200
    c.save()
    camera(c, cx, cy, z)
    world(c, BG)
    bx = lerp(260, 820, (math.sin(t * 2.2) + 1) / 2)
    by = 1150 - abs(math.sin(t * 4.4)) * 220
    ball(c, bx, by, 40, t * 4)
    kid(c, 330, YG + 10, t, RUBY, pose="jump", face=1, mood="laugh", ph0=0)
    kid(c, 750, YG + 10, t, MEI, pose="jump", face=-1, mood="laugh", ph0=1.6)
    aid(c, 750, YG + 10, 1.0, side=1, lift=abs(math.sin(t * 6 + 1.6)) * 30)
    c.restore()
    confetti(c, t, seed=9)
    overlay(c, t, CAP[5], cap_y=CAPY)


def p7(c, t):
    z = lerp(1.15, 1.05, ease(t / 5.5))
    cx, cy = 540, 1200
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_E)
    row = [(KIDS[0], 140, 0.85), (KIDS[2], 340, 0.85), (MEI, 540, 0.95), (RUBY, 740, 0.95), (KIDS[1], 940, 0.85)]
    for i, (L, x, s) in enumerate(row):
        f = YG - (60 if s < 0.9 else 0)
        signer(c, x, f, t, L, mood="laugh", s=s, ph=i * 0.9, high=(i % 2 == 0) ^ (int(t / 1.2) % 2 == 0))
        if L is MEI:
            aid(c, x, f, s, side=1)
    c.restore()
    hearts_up(c, t, y0=1000, n=10, seed=11)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    cap([("THE NEW GIRL ALWAYS", WHT), ("SAT ALONE*", YEL)], 80),
    cap([("SHE COULDN'T HEAR", WHT), ("THEM CALLING*", YEL)]),
    cap([("SO RUBY LEARNED", WHT), ("SIGN LANGUAGE", WHT), ("EVERY NIGHT*", YEL)], 80),
    cap([("THEN SHE SIGNED", WHT), ("\"WANT TO PLAY?\"*", YEL)]),
    cap([("MEI'S WHOLE FACE", WHT), ("LIT UP*", YEL)]),
    cap([("THEY PLAYED", WHT), ("ALL RECESS*", YEL)]),
    cap([("NOW THE WHOLE CLASS", WHT), ("IS LEARNING TO SIGN*", YEL)], 80),
]
LAB = [label_img("*mei, 7*"), label_img("*hearing aid*"), label_img("*ruby, 8*"), None, None, None, None]

SCENES = [("p1", 4.5, p1), ("p2", 4.5, p2), ("p3", 4.5, p3), ("p4", 4.5, p4), ("p5", 4.0, p5),
          ("p6", 4.5, p6), ("p7", 5.5, p7)]

MUSIC = dict(bpm=88, dur=32.0,
             prog=[[57, 60, 64, 69], [53, 57, 60, 65], [48, 52, 55, 60], [55, 59, 62, 67]],
             mel=[76, 72, 74, 76, 79, 76, 74, 72, 77, 76, 74, 72, 69, 72, 74, 76,
                  72, 74, 76, 79, 81, 79, 76, 74, 74, 76, 74, 72, 71, 72, 74, 71])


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


ABC = text_surface("ABC", 40, "#4D96FF")
CALL = bubble("Wanna play?!", size=58, tail="left")
BG = playground_bg("day")
BG_E = playground_bg("eve")
BG_ROOM = SL.room_bg()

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
