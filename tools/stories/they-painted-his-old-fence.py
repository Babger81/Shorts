"""Story: they painted their old neighbor's fence.
Mr. Lou, 82, looks at his old fence - it has lost all its color. He tries to paint it but gets too
tired after one board. Ana, 9, and Jay, 8, see it all from next door. The next morning they show up
with paint cans: "we'll help, Mr. Lou!" They paint all day, every board a different color, and then
they all add their handprints - Mr. Lou too. Now it's the happiest fence on the street.
Usage: python3 they-painted-his-old-fence.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_fence")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "they-painted-his-old-fence"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), adult(), hearts_up(), label_at(), scr(), text_surface(), confetti()
SL = _load("he-shared-his-sled")  # bubble(), pop()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, text_surface, confetti = (LS.kid, LS.adult, LS.hearts_up, LS.label_at,
                                                              LS.scr, LS.text_surface, LS.confetti)
bubble, pop = SL.bubble, SL.pop

CAPY = 1690
FEET = 1440        # characters' feet on the lawn in front of the fence
F_TOP, F_BOT = 930, 1330
N_PICK = 11
PW, GAP = 72, 22
F_X0 = (W - (N_PICK * PW + (N_PICK - 1) * GAP)) / 2

LOU = dict(skin="#F1C27D", hair="#E5E5E5", shirt="#8D99AE", pants="#5C4B51", style="bald", glasses=True,
           moustache=True)
ANA = dict(skin="#C68642", hair="#2B1B17", shirt="#FFB703", stripe="#FFFFFF", pants="#2EC4B6", bow="#FF6B8B")
JAY = dict(skin="#F6C89F", hair="#C8553D", shirt="#2EC4B6", stripe="#CBF3F0", pants="#3D405B", boy=True)
RAIN = ["#FF6B6B", "#FF9F43", "#FFD93D", "#6BCB77", "#4D96FF", "#9B5DE5", "#FF6B6B", "#FF9F43", "#FFD93D",
        "#6BCB77", "#4D96FF"]


def pick_x(i):
    return F_X0 + i * (PW + GAP)


# ------------------------------------------------------------------ background
def yard_bg(kind="day"):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, F_BOT)
    sky = [("#6EC6F0", "#D6F1FF"), ("#F9C784", "#FCE3C0")][kind == "eve"]
    g.add_color_stop_rgba(0, *hx(sky[0]))
    g.add_color_stop_rgba(1, *hx(sky[1]))
    c.set_source(g)
    c.paint()
    sun = (840, 300) if kind == "day" else (820, 560)
    rg = cairo.RadialGradient(sun[0], sun[1], 30, sun[0], sun[1], 380)
    rg.add_color_stop_rgba(0, *hx("#FFF4B0", 0.9))
    rg.add_color_stop_rgba(1, *hx("#FFF4B0", 0))
    c.set_source(rg)
    c.paint()
    circ(c, sun[0], sun[1], 85, "#FFF1A8" if kind == "day" else "#FFD08A")
    for cx_, cy_, sc in ((220, 260, 1.0), (620, 420, 0.7)):
        for dx, dy, r in ((0, 0, 60), (55, -20, 70), (115, 5, 55), (55, 25, 55)):
            circ(c, cx_ + dx * sc, cy_ + dy * sc, r * sc, "#FFFFFF", 0.85)
    # Mr. Lou's house behind the fence (left) and neighbor's house (right)
    for (x0, w, wall, roof) in ((40, 470, "#F6E7CB", "#B5524B"), (640, 400, "#BDE0FE", "#5E60CE")):
        src(c, wall)
        c.rectangle(x0, 640, w, F_BOT - 640)
        c.fill()
        src(c, roof)
        c.move_to(x0 - 40, 650); c.line_to(x0 + w / 2, 470); c.line_to(x0 + w + 40, 650)
        c.close_path(); c.fill()
        for wx in (x0 + 60, x0 + w - 170):
            src(c, "#FFFFFF")
            rr(c, wx - 8, 712, 126, 126, 8); c.fill()
            src(c, "#9AD1F5")
            c.rectangle(wx, 720, 110, 110); c.fill()
            src(c, "#FFFFFF")
            c.rectangle(wx + 51, 720, 8, 110); c.rectangle(wx, 771, 110, 8); c.fill()
    # lawn
    g = cairo.LinearGradient(0, F_BOT - 40, 0, H)
    g.add_color_stop_rgba(0, *hx("#7CCB5B"))
    g.add_color_stop_rgba(1, *hx("#58AE3F"))
    c.set_source(g)
    c.rectangle(0, F_BOT - 40, W, H)
    c.fill()
    rnd = random.Random(4)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(60):
        x, y = rnd.uniform(0, W), rnd.uniform(F_BOT + 160, H)
        src(c, "#4C9A35", 0.8)
        c.set_line_width(5)
        for dx in (-10, 0, 10):
            c.move_to(x, y); c.line_to(x + dx * 1.5, y - 22)
        c.stroke()
    return s


def picket(c, i, col, fill=1.0, grey="#A8A29E"):
    """one picket board, painted from the bottom up to `fill`"""
    x = pick_x(i)
    top = F_TOP + (i % 2) * 14

    def shape():
        c.move_to(x, F_BOT)
        c.line_to(x, top + 34)
        c.line_to(x + PW / 2, top)
        c.line_to(x + PW, top + 34)
        c.line_to(x + PW, F_BOT)
        c.close_path()
    shape()
    src(c, grey)
    c.fill()
    if fill < 1:  # peeling cracks on the old grey wood
        src(c, "#8A847F")
        c.set_line_width(4)
        rnd = random.Random(i)
        for k in range(3):
            yy = rnd.uniform(top + 60, F_BOT - 40)
            c.move_to(x + 12, yy); c.line_to(x + 30, yy + 14); c.line_to(x + 50, yy + 4)
            c.stroke()
    if fill > 0:
        c.save()
        shape()
        c.clip()
        yfill = F_BOT - (F_BOT - top) * fill
        src(c, col)
        c.rectangle(x - 2, yfill, PW + 4, F_BOT - yfill + 2)
        c.fill()
        if fill < 1:  # wet edge
            src(c, col)
            for k in range(3):
                circ(c, x + 14 + k * 22, yfill + 4, 9, col)
        c.restore()
    src(c, "#000000", 0.12)
    c.rectangle(x + PW - 10, top + 30, 10, F_BOT - top - 30)
    c.fill()


def fence(c, painted, rails_col="#9C958F", lou_patch=False):
    """painted: float number of painted boards (from the left)"""
    for y in (F_TOP + 110, F_BOT - 110):
        src(c, rails_col)
        c.rectangle(F_X0 - 20, y, N_PICK * (PW + GAP), 34)
        c.fill()
    for i in range(N_PICK):
        f = max(0.0, min(1.0, painted - i))
        picket(c, i, RAIN[i], f)
    if lou_patch and painted < 1:
        x = pick_x(5)
        c.save()
        src(c, RAIN[5])
        c.arc(x + PW / 2, F_BOT - 150, 26, 0, 2 * math.pi)
        c.fill()
        c.restore()


def handprint(c, x, y, s, col, rot=0.0, a=1.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    src(c, col, a)
    c.save(); c.scale(1, 1.1); c.arc(0, 0, 20, 0, 2 * math.pi); c.restore(); c.fill()
    for k, (dx, dy, r) in enumerate(((-17, -30, 7), (-6, -38, 7.5), (6, -38, 7.5), (17, -31, 7), (26, -2, 7))):
        c.arc(dx, dy, r, 0, 2 * math.pi)
        c.fill()
        c.move_to(dx * 0.6, dy * 0.5)
        c.set_line_width(r * 2)
        c.line_to(dx, dy)
        c.stroke()
    c.restore()


def brush(c, x, y, col, ang=-0.4):
    c.save()
    c.translate(x, y)
    c.rotate(ang)
    src(c, "#A0522D")
    rr(c, -6, -10, 12, 60, 6)
    c.fill()
    src(c, "#C0C0C0")
    c.rectangle(-14, -30, 28, 22)
    c.fill()
    src(c, col)
    rr(c, -14, -62, 28, 36, 6)
    c.fill()
    c.restore()


def can(c, x, y, col, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    src(c, "#B0B7BF")
    rr(c, -40, -70, 80, 70, 8)
    c.fill()
    src(c, col)
    c.rectangle(-40, -52, 80, 30)
    c.fill()
    c.save(); c.translate(0, -70); c.scale(40, 11); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    src(c, col)
    c.fill()
    src(c, "#5C6770")
    c.set_line_width(4)
    c.arc(0, -70, 40, math.pi, 2 * math.pi)
    c.stroke()
    c.restore()


def sweat(c, x, y, t):
    for k in range(2):
        u = (t * 1.4 + k * 0.5) % 1.0
        src(c, "#7CC4EE", 1 - u)
        yy = y + u * 40
        xx = x + k * 26
        c.move_to(xx, yy - 14)
        c.curve_to(xx - 10, yy + 4, xx + 10, yy + 4, xx, yy - 14)
        c.fill()


def bush(c, x, y, w):
    rnd = random.Random(int(x))
    for k in range(9):
        circ(c, x + rnd.uniform(-w / 2, w / 2), y + rnd.uniform(-30, 40), rnd.uniform(60, 90),
             ["#3E8E41", "#4CAF50", "#367C39"][k % 3])


# ------------------------------------------------------------------ scenes
def f1(c, t):
    z = lerp(1.05, 1.22, ease(t / 4.5))
    cx, cy = 600, 1100
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0); c.paint()
    fence(c, 0)
    adult(c, 640, FEET, t, LOU, face=-1, mood="busy")
    c.restore()
    lx, ly = scr(640, FEET - 520, cx, cy, z)
    label_at(c, t, LAB[0], 330, 470, lx - 30, ly - 20)
    overlay(c, t, CAP[0], cap_y=CAPY)


def f2(c, t):
    z = lerp(1.45, 1.55, ease(t / 4.5))
    cx, cy = 560, 1150
    tired = t > 2.4
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0); c.paint()
    fence(c, 0, lou_patch=False)
    # small painted patch growing slowly on board 5
    px = pick_x(5)
    patch = min(1.0, t / 2.4)
    src(c, RAIN[5])
    rr(c, px + 8, F_BOT - 120 - 90 * patch, PW - 16, 90 * patch + 10, 14)
    c.fill()
    can(c, 380, FEET, RAIN[5])
    h = adult(c, 660, FEET, t, LOU, face=-1 if not tired else 0, mood="busy",
              pose="cup" if not tired else "stand")
    if not tired:
        bx, by = h[1]
        brush(c, bx - 6, by - 10 + math.sin(t * 5) * 16, RAIN[5], -0.9)
    else:
        bx, by = h[0]
        brush(c, bx, by + 40, RAIN[5], math.pi)
        sweat(c, 720, FEET - 500, t)
    c.restore()
    overlay(c, t, CAP[1], cap_y=CAPY)


def f3(c, t):
    z = lerp(1.15, 1.25, ease(t / 4))
    cx, cy = 560, 1150
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0); c.paint()
    fence(c, 0)
    adult(c, 330, FEET, t, LOU, face=0, mood="busy")
    peek = ease((t - 0.3) / 0.6) * 90
    kid(c, 720, FEET + 140 - peek, t, ANA, face=-1, mood="worried")
    kid(c, 890, FEET + 160 - peek, t, JAY, face=-1, mood="worried")
    bush(c, 800, FEET + 10, 330)
    c.restore()
    ax, ay = scr(720, FEET + 140 - 90 - 330, cx, cy, z)
    jx, jy = scr(890, FEET + 160 - 90 - 330, cx, cy, z)
    label_at(c, t, LAB[2], 640, 620, ax, ay - 30, t0=0.9)
    label_at(c, t, LAB[3], 900, 760, jx + 20, jy - 30, t0=1.1)
    overlay(c, t, CAP[2], cap_y=CAPY)


def f4(c, t):
    z = 1.2
    cx, cy = 560, 1140
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0); c.paint()
    fence(c, 0)
    surprised = t > 2.0
    adult(c, 820, FEET, t, LOU, face=-1, mood="open" if surprised else "busy")
    k = ease(t / 2.0)
    ax = lerp(-150, 330, k)
    jx = lerp(-300, 520, k)
    walking = t < 2.0
    for (x, L, col, ph) in ((ax, ANA, RAIN[0], 0.0), (jx, JAY, RAIN[4], 1.4)):
        h = kid(c, x, FEET, t, L, face=1, walk=walking, pose="carry", ph0=ph)
        cxn = (h[0][0] + h[1][0]) / 2
        can(c, cxn, h[0][1] + 60, col, 0.9)
    c.restore()
    if t > 1.6:
        bx, by = scr(330, FEET - 380, cx, cy, z)
        pop(c, SAY, 420, 640, t, 1.6)
    overlay(c, t, CAP[3], cap_y=CAPY)


def f5(c, t):
    z = 1.18
    cx, cy = 560, 1130
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0); c.paint()
    painted = lerp(0.6, 9.0, ease(t / 4.2))
    fence(c, painted)
    can(c, 560, FEET + 40, RAIN[2])
    # Ana paints the board that is filling now, Jay a little ahead
    i = min(N_PICK - 1, int(painted))
    ax = pick_x(min(i, 9)) + PW / 2 - 60
    jx = min(pick_x(min(i + 1, 10)) + PW / 2 + 70, 980)
    h = kid(c, ax, FEET, t, ANA, face=1, pose="reach")
    brush(c, h[0][0] + 6, h[0][1] - 10 + math.sin(t * 8) * 20, RAIN[min(i, 10)], 0.5)
    h2 = kid(c, jx, FEET, t, JAY, face=-1, pose="reach", ph0=1)
    brush(c, h2[0][0] - 6, h2[0][1] - 10 + math.sin(t * 8 + 2) * 20, RAIN[min(i + 1, 10)], -0.5)
    adult(c, 940 if jx < 820 else 200, FEET + 20, t, LOU, face=-1 if jx < 820 else 1, mood="laugh")
    c.restore()
    overlay(c, t, CAP[4], cap_y=CAPY)


PRINTS = [(1, 0.55, "#FFFFFF"), (2, 0.4, "#FF6B6B"), (4, 0.6, "#FFFFFF"), (6, 0.45, "#FFD93D"),
          (8, 0.62, "#FFFFFF"), (9, 0.4, "#9B5DE5"), (3, 0.3, "#4D96FF"), (7, 0.32, "#FF9F43")]


def prints(c, t, upto):
    for k, (i, fy, col) in enumerate(PRINTS[:upto]):
        st = 0.3 + k * 0.28
        if t > st:
            sc = back_out((t - st) / 0.3)
            handprint(c, pick_x(i) + PW / 2, F_BOT - (F_BOT - F_TOP) * fy, 0.95 * sc, col, (k % 3 - 1) * 0.25)


def f6(c, t):
    z = lerp(1.28, 1.38, ease(t / 4.5))
    cx, cy = 570, 1120
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0); c.paint()
    fence(c, N_PICK)
    prints(c, t, len(PRINTS))
    press = t > 2.4
    if press:  # Lou's big handprint on the middle board
        sc = back_out((t - 2.4) / 0.35)
        handprint(c, pick_x(5) + PW / 2, F_BOT - 230, 1.35 * sc, "#FFFFFF", 0.1)
    kid(c, 270, FEET, t, ANA, face=1, pose="cheer" if press else "stand", mood="laugh" if press else "happy")
    h = adult(c, 700, FEET + 20, t, LOU, face=-1, pose="cup" if not press else "stand",
              mood="laugh" if press else "happy")
    kid(c, 870, FEET, t, JAY, face=-1, pose="cheer" if press else "stand", mood="laugh" if press else "happy")
    c.restore()
    if press:
        hx_, hy_ = scr(pick_x(5) + PW / 2, F_BOT - 270, cx, cy, z)
        label_at(c, t, LAB[5], 380, 560, hx_ - 10, hy_ - 50, t0=2.8)
    overlay(c, t, CAP[5], cap_y=CAPY)


def f7(c, t):
    z = lerp(1.28, 1.08, ease(t / 5.5))
    cx, cy = 540, 1100
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(BG_E, 0, 0); c.paint()
    fence(c, N_PICK)
    prints(c, 10, len(PRINTS))
    handprint(c, pick_x(5) + PW / 2, F_BOT - 230, 1.35, "#FFFFFF", 0.1)
    kid(c, 250, FEET, t, ANA, face=1, pose="jump", mood="laugh")
    adult(c, 730, FEET + 20, t, LOU, face=0, mood="laugh")
    kid(c, 920, FEET, t, JAY, face=-1, pose="jump", mood="laugh", ph0=1.2)
    c.restore()
    hearts_up(c, t, y0=1250, n=9, seed=6)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("MR. LOU'S FENCE", WHT), ("HAD LOST ALL", WHT), ("ITS COLOR*", YEL)]),
    caption_img([("HE TRIED TO PAINT IT", WHT), ("BUT GOT TOO TIRED*", YEL)], size=78),
    caption_img([("TWO KIDS NEXT DOOR", WHT), ("SAW EVERYTHING*", YEL)], size=80),
    caption_img([("THE NEXT MORNING", WHT), ("THEY SHOWED UP*", YEL)]),
    caption_img([("THEY PAINTED", WHT), ("ALL DAY LONG*", YEL)]),
    caption_img([("THEN MR. LOU ADDED", WHT), ("HIS HANDPRINT TOO*", YEL)], size=78),
    caption_img([("NOW IT'S THE HAPPIEST", WHT), ("FENCE ON THE STREET*", YEL)], size=74),
]
LAB = [label_img("*mr. lou, 82*"), None, label_img("*ana, 9*"), label_img("*jay, 8*"), None,
       label_img("*his handprint*"), None]

SCENES = [("f1", 4.5, f1), ("f2", 4.5, f2), ("f3", 4.0, f3), ("f4", 4.5, f4), ("f5", 4.5, f5),
          ("f6", 4.5, f6), ("f7", 5.5, f7)]

MUSIC = dict(bpm=80, dur=32.5,
             prog=[[55, 59, 62, 67], [52, 55, 59, 64], [48, 52, 55, 60], [50, 54, 57, 62]],
             mel=[74, 76, 79, 76, 74, 71, 74, 76, 76, 74, 72, 71, 72, 76, 74, 72,
                  71, 72, 74, 79, 78, 76, 74, 72, 72, 74, 76, 74, 71, 69, 66, 67])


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


BG = yard_bg("day")
BG_E = yard_bg("eve")
SAY = bubble("We'll help, Mr. Lou!", size=54)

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
