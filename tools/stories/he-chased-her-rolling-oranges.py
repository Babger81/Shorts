"""Story: he chased every orange down the street for her.
Mrs. Pearl, 81, walks home with a heavy grocery bag. The bag rips and her oranges roll all over the
sidewalk. People hurry past and she can't bend down. Max, 8, drops his ball, chases every single orange
and carries her bag all the way home. The next day she bakes him a warm orange cake - and now they go
shopping together every Saturday.
Usage: python3 he-chased-her-rolling-oranges.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_oranges")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-chased-her-rolling-oranges"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")  # kid(), adult(), street_bg(), hearts_up(), label_at(), scr()
SL = _load("he-shared-his-sled")  # bubble(), pop()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, text_surface = (LS.kid, LS.adult, LS.hearts_up, LS.label_at, LS.scr,
                                                      LS.text_surface)
bubble, pop = SL.bubble, SL.pop

CAPY = 1700
FEET = 1420  # on the sidewalk
GROUND = FEET - 4

PEARL = dict(skin="#F6C89F", hair="#E5E5E5", shirt="#B56576", pants="#6D597A", style="bun", glasses=True,
             shoes="#4A3B47")
MAX = dict(skin="#E0AC69", hair="#3B2A20", shirt="#E63946", stripe="#FFD6D9", pants="#2B4C7E", boy=True)
WALK1 = dict(skin="#F1C27D", hair="#2B1B17", shirt="#5E60CE", pants="#2F3E46", tie="#FFB703")
WALK2 = dict(skin="#8D5524", hair="#1B1212", shirt="#2A9D8F", pants="#264653", style="long")

ORANGE, ORANGE_D = "#FF9F1C", "#E07A00"


# ------------------------------------------------------------------ props
def orange(c, x, y, r=26, rot=0.0):
    circ(c, x, y, r, ORANGE)
    circ(c, x - r * 0.3, y - r * 0.3, r * 0.3, "#FFFFFF", 0.35)
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    src(c, "#4E9F3D")
    c.save()
    c.translate(r * 0.15, -r * 0.95)
    c.rotate(0.5)
    c.scale(r * 0.42, r * 0.2)
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()
    c.fill()
    circ(c, 0, -r * 0.85, r * 0.12, "#6B4226")
    c.restore()


def paper_bag(c, x, y, s=1.0, n=5, ripped=0.0):
    """bag whose top centre is (x, y). oranges peek out of the top."""
    w, h = 150 * s, 170 * s
    for i in range(n):
        orange(c, x - 40 * s + (i % 3) * 40 * s, y - 6 * s - (i // 3) * 18 * s, 26 * s, i)
    src(c, "#C89B6D")
    c.move_to(x - w / 2, y)
    c.line_to(x + w / 2, y)
    c.line_to(x + w / 2 - 8 * s, y + h)
    c.line_to(x - w / 2 + 8 * s, y + h)
    c.close_path()
    c.fill()
    src(c, "#B08155")
    c.rectangle(x - w / 2, y, w, 14 * s)
    c.fill()
    if ripped > 0:
        src(c, "#6B4F3A")
        c.set_line_width(5 * s)
        c.move_to(x - 50 * s, y + h)
        for i in range(1, 6):
            c.line_to(x - 50 * s + i * 20 * s, y + h - (30 if i % 2 else 8) * s * ripped)
        c.stroke()


def cake(c, x, y, s=1.0, t=0.0):
    src(c, "#FFFFFF")
    c.save(); c.translate(x, y + 8 * s); c.scale(130 * s, 24 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.fill()
    src(c, "#F4A261")
    rr(c, x - 100 * s, y - 80 * s, 200 * s, 90 * s, 24 * s)
    c.fill()
    src(c, "#FFE8C2")
    c.move_to(x - 100 * s, y - 60 * s)
    for i in range(9):
        xx = x - 100 * s + i * 25 * s
        c.curve_to(xx + 4 * s, y - 30 * s, xx + 20 * s, y - 30 * s, xx + 25 * s, y - 60 * s)
    c.line_to(x + 100 * s, y - 80 * s)
    c.line_to(x - 100 * s, y - 80 * s)
    c.close_path()
    c.fill()
    for i in range(5):
        circ(c, x - 64 * s + i * 32 * s, y - 84 * s, 11 * s, ORANGE)
    # steam
    src(c, "#FFFFFF", 0.6)
    c.set_line_width(6 * s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in (-1, 0, 1):
        c.move_to(x + i * 50 * s, y - 110 * s)
        for k in range(1, 5):
            c.line_to(x + i * 50 * s + math.sin(t * 4 + k + i) * 10 * s, y - 110 * s - k * 22 * s)
        c.stroke()


def ball(c, x, y, r=34, rot=0.0):
    circ(c, x, y, r, "#4D96FF")
    c.save(); c.translate(x, y); c.rotate(rot)
    src(c, "#FFFFFF"); c.set_line_width(7)
    c.arc(0, 0, r * 0.7, 0.3, 2.0); c.stroke()
    c.restore()


def worried(c, x, feet, s=1.0, face=0, col="#BDBDBD"):
    """worried eyebrows on top of an adult face"""
    hy = feet - 430 * s
    ex = x + face * 8 * s
    src(c, col)
    c.set_line_width(6 * s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        c.move_to(ex + sd * 12 * s, hy - 14 * s)
        c.line_to(ex + sd * 32 * s, hy - 6 * s)
        c.stroke()


def world(c):
    c.set_source_surface(BG, 0, 0)
    c.paint()


# rolling oranges after the rip: start near the bag, roll out both ways and slow down
ROLL = [(-1, 300, 0), (1, 420, 1), (-1, 520, 2), (1, 250, 3), (1, 560, 4), (-1, 380, 5), (1, 330, 6),
        (-1, 200, 7)]


def orange_pos(i, u, x0):
    d, v, k = ROLL[i]
    dist = v * (1 - math.exp(-u * 1.3)) / 1.3
    x = x0 + d * (20 + dist) + (k - 3.5) * 8
    drop = min(1, u / 0.35)
    y = lerp(GROUND - 200, GROUND - 26, drop * drop) - abs(math.sin(u * 9)) * 30 * math.exp(-u * 3)
    return x, y, d * dist / 26


# ------------------------------------------------------------------ scenes
def o1(c, t):
    z = lerp(1.15, 1.3, ease(t / 4.5))
    cx, cy = 520, 1080
    c.save()
    camera(c, cx, cy, z)
    world(c)
    px = lerp(280, 560, t / 4.5)
    h = adult(c, px, FEET, t, PEARL, walk=True, face=1, mood="happy", s=0.95, ph0=0)
    paper_bag(c, h[1][0] + 30, h[1][1] - 60, 0.95)
    c.restore()
    lx, ly = scr(px - 20, FEET - 470, cx, cy, z)
    label_at(c, t, LAB[0], 300, 560, lx - 40, ly - 40)
    overlay(c, t, CAP[0], cap_y=CAPY)


def o2(c, t):
    z = 1.2
    cx, cy = 540, 1080
    c.save()
    camera(c, cx, cy, z)
    world(c)
    rip = 0.8
    h = adult(c, 520, FEET, t, PEARL, face=1, mood="open" if t > rip else "happy", s=0.95,
              pose="stand")
    bx, by = h[1][0] + 30, h[1][1] - 60
    if t < rip:
        paper_bag(c, bx, by, 0.95)
    else:
        paper_bag(c, bx, by, 0.95, n=0, ripped=1.0)
        u = t - rip
        for i in range(len(ROLL)):
            x, y, rot = orange_pos(i, u, bx)
            orange(c, x, y, 26, rot)
    c.restore()
    if t > rip:
        put(c, EXCL, 640, 640, 0.6 + 0.4 * back_out((t - rip) / 0.3), min(1, (t - rip) / 0.12))
    overlay(c, t, CAP[1], cap_y=CAPY)


def o3(c, t):
    z = 1.15
    cx, cy = 540, 1060
    c.save()
    camera(c, cx, cy, z)
    world(c)
    for i in range(len(ROLL)):
        x, y, rot = orange_pos(i, 9, 552)
        orange(c, x, y, 26, rot)
    adult(c, 520, FEET, t, PEARL, face=0, mood="busy", s=0.95)
    worried(c, 520, FEET, 0.95)
    adult(c, lerp(1200, -150, t / 4.5), FEET + 40, t, WALK1, walk=True, face=-1, mood="busy", s=1.02)
    adult(c, lerp(-250, 1250, t / 4.5), FEET + 60, t, WALK2, walk=True, face=1, mood="busy", s=1.0, ph0=1)
    c.restore()
    lx, ly = scr(520, FEET - 500, cx, cy, z)
    label_at(c, t, LAB[2], 540, 470, lx, ly - 10, t0=1.0)
    overlay(c, t, CAP[2], cap_y=CAPY)


def o4(c, t):
    z = 1.15
    cx, cy = 540, 1060
    c.save()
    camera(c, cx, cy, z)
    world(c)
    mx = lerp(-60, 980, ease(t / 4.0))
    got = 0
    for i in range(len(ROLL)):
        x, y, rot = orange_pos(i, 9, 552)
        if x < mx:
            got += 1
            continue
        orange(c, x, y, 26, rot)
    # the dropped ball rolls away behind him
    if t > 0.2:
        ball(c, 80 + (t - 0.2) * 40, GROUND - 34, rot=t * 2)
    adult(c, 520, FEET - 6, t, PEARL, face=1 if mx > 520 else -1, mood="open" if got > 3 else "busy",
          s=0.95)
    if got <= 3:
        worried(c, 520, FEET - 6, 0.95, face=1 if mx > 520 else -1)
    h = kid(c, mx, FEET + 50, t, MAX, walk=True, face=1, mood="happy", pose="carry")
    hx_ = (h[0][0] + h[1][0]) / 2
    for k in range(got):
        orange(c, hx_ - 30 + (k % 3) * 30, h[0][1] - 4 - (k // 3) * 26, 22, k)
    c.restore()
    lx, ly = scr(mx, FEET - 280, cx, cy, z)
    if t < 2.0:
        label_at(c, t, LAB[3], 260, 640, max(220, lx) - 20, ly, t0=0.4)
    overlay(c, t, CAP[3], cap_y=CAPY)


def o5(c, t):
    z = 1.3
    cx, cy = 560, 1080
    c.save()
    camera(c, cx, cy, z)
    world(c)
    k = t / 4.5
    px = lerp(380, 720, k)
    adult(c, px + 110, FEET - 10, t, PEARL, walk=True, face=1, mood="happy", s=0.95, ph0=1.5)
    h = kid(c, px - 120, FEET + 40, t, MAX, walk=True, face=1, mood="happy", pose="carry")
    paper_bag(c, (h[0][0] + h[1][0]) / 2, h[0][1] - 40, 0.8, n=6)
    c.restore()
    pop(c, SAY, 380, 720, t, 0.5)
    overlay(c, t, CAP[4], cap_y=CAPY)


def o6(c, t):
    z = lerp(1.35, 1.5, ease(t / 4.5))
    cx, cy = 540, 1100
    c.save()
    camera(c, cx, cy, z)
    world(c)
    h = adult(c, 640, FEET - 10, t, PEARL, face=-1, mood="laugh" if t > 2 else "happy", s=0.95, pose="cup")
    cake(c, h[1][0] - 40, h[1][1] - 4, 0.75, t)
    kid(c, 360, FEET + 40, t, MAX, face=1, mood="open" if t < 2 else "laugh",
        pose="jump" if t > 2.2 else "stand")
    c.restore()
    hearts_up(c, t, y0=1350, n=8, seed=3)
    lx, ly = scr(560, FEET - 470, cx, cy, z)
    label_at(c, t, LAB[5], 830, 520, lx, ly - 60, t0=0.8)
    overlay(c, t, CAP[5], cap_y=CAPY)


def o7(c, t):
    z = lerp(1.2, 1.08, ease(t / 5))
    cx, cy = 540, 1040
    c.save()
    camera(c, cx, cy, z)
    world(c)
    px = lerp(330, 640, t / 5)
    h1 = adult(c, px + 130, FEET - 10, t, PEARL, walk=True, face=1, mood="laugh", s=0.95, ph0=1.5)
    paper_bag(c, h1[1][0] + 30, h1[1][1] - 50, 0.7, n=3)
    h = kid(c, px - 110, FEET + 40, t, MAX, walk=True, face=1, mood="laugh", pose="carry")
    paper_bag(c, (h[0][0] + h[1][0]) / 2, h[0][1] - 40, 0.8, n=6)
    c.restore()
    hearts_up(c, t, y0=1300, n=8, seed=9)
    overlay(c, t, CAP[6], cap_y=CAPY)


def cap(lines, size=86):
    """caption_img that shrinks until it fits the frame width"""
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


CAP = [
    cap([("MRS. PEARL WAS", WHT), ("WALKING HOME*", YEL)]),
    cap([("THEN HER BAG RIPPED", WHT), ("ORANGES EVERYWHERE*", YEL)], 78),
    cap([("EVERYONE JUST", WHT), ("HURRIED PAST*", YEL)]),
    cap([("BUT MAX DROPPED", WHT), ("HIS BALL AND CHASED", WHT), ("EVERY ORANGE*", YEL)], 78),
    cap([("THEN HE CARRIED THEM", WHT), ("ALL THE WAY HOME*", YEL)], 78),
    cap([("THE NEXT DAY SHE", WHT), ("BAKED HIM A CAKE*", YEL)], 80),
    cap([("NOW THEY SHOP", WHT), ("TOGETHER EVERY", WHT), ("SATURDAY*", YEL)], 82),
]
LAB = [label_img("*mrs. pearl, 81*"), None, label_img("*she can't bend down*"), label_img("*max, 8*"), None,
       label_img("*still warm*"), None]

SCENES = [("o1", 4.5, o1), ("o2", 4.0, o2), ("o3", 4.5, o3), ("o4", 4.5, o4), ("o5", 4.5, o5),
          ("o6", 4.5, o6), ("o7", 5.0, o7)]

MUSIC = dict(bpm=88, dur=31.5,
             prog=[[50, 53, 57, 62], [55, 59, 62, 67], [48, 52, 55, 60], [53, 57, 60, 65]],
             mel=[74, 77, 76, 74, 72, 74, 76, 77, 79, 77, 76, 74, 71, 72, 74, 76,
                  76, 72, 74, 76, 77, 76, 74, 72, 72, 74, 77, 76, 74, 72, 71, 72])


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


BG = LS.street_bg("day")
SAY = bubble("I'll carry it home!", size=54)
EXCL = text_surface("!", 130, "#FFE135", stroke=10)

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
