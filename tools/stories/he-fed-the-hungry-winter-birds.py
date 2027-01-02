"""Story: he made breakfast for the hungry winter birds.
After a big snowfall the little birds in the old tree can't find a single seed; they huddle on a branch,
shivering. Owen, 7, sees them from his window. He and Grandpa roll pinecones in seeds to make bird feeders
and hang them on the old tree. One by one the birds come. The next morning the whole tree is full of
singing birds, and now a little robin eats right out of Owen's mitten every morning.
Usage: python3 he-fed-the-hungry-winter-birds.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_birds")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-fed-the-hungry-winter-birds"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")          # kid(), adult(), hearts_up(), label_at(), scr(), text_surface()
SC = _load("scarf-for-the-mailman")   # snowy street BG with house window, window_view(), room_bg()
SL = _load("he-shared-his-sled")      # beanie(), bubble(), pop()
BH = _load("birdhouse-for-the-little-bird")  # bird(), notes_up()
SW = SC.SW
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, text_surface = (LS.kid, LS.adult, LS.hearts_up, LS.label_at,
                                                       LS.scr, LS.text_surface)
bubble, pop, beanie = SL.bubble, SL.pop, SL.beanie
bird, notes_up = BH.bird, BH.notes_up

CAPY = 1690
FEET = SC.FEET        # 1400 sidewalk feet line
OWEN = dict(skin="#E0AC69", hair="#3B2416", shirt="#4D96FF", stripe="#FFFFFF", pants="#3D405B", boy=True)
OWEN_COAT = dict(OWEN, shirt="#2A9D8F", stripe="#BFE8E1")
OWEN_HAT = "#E63946"
GRANDPA = dict(skin="#E0AC69", hair="#E8E8E8", shirt="#B5651D", pants="#3D405B", style="bald",
               glasses=True, moustache=True)
GRANDPA_COAT = dict(GRANDPA, shirt="#6A4C93")

BIRDS = [("#8D6E63", "#FF8C42"), ("#4D96FF", "#FFFFFF"), ("#E63946", "#C1121F"), ("#FFD166", "#FFF3C4"),
         ("#8D99AE", "#EDF2F4"), ("#2EC4B6", "#CBF3F0"), ("#B388EB", "#EBDDFF"), ("#F4A261", "#FFE8D1")]

TRUNK_X, TRUNK_BASE, TRUNK_TOP = 830, 1300, 470
BR = [((830, 1050), (520, 985), 34), ((830, 1010), (1090, 950), 32), ((830, 830), (590, 720), 28),
      ((830, 790), (1060, 690), 28), ((830, 640), (700, 520), 20), ((830, 620), (960, 500), 20)]
F1 = (620, 1110)
F2 = (890, 1110)


def cap(lines, size=84):
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


# ------------------------------------------------------------------ tree / props
def branch_y(i, x):
    (x0, y0), (x1, y1), _ = BR[i]
    u = (x - x0) / (x1 - x0)
    return lerp(y0, y1, u)


def branch_pt(i, u):
    (x0, y0), (x1, y1), _ = BR[i]
    return lerp(x0, x1, u), lerp(y0, y1, u)


def tree(c):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    # trunk
    src(c, "#7A5230")
    c.move_to(TRUNK_X - 46, TRUNK_BASE)
    c.curve_to(TRUNK_X - 30, 1000, TRUNK_X - 20, 700, TRUNK_X - 10, TRUNK_TOP)
    c.line_to(TRUNK_X + 10, TRUNK_TOP)
    c.curve_to(TRUNK_X + 20, 700, TRUNK_X + 30, 1000, TRUNK_X + 46, TRUNK_BASE)
    c.close_path()
    c.fill()
    src(c, "#000000", 0.1)
    c.rectangle(TRUNK_X + 12, 700, 14, 560)
    c.fill()
    for (x0, y0), (x1, y1), w in BR:
        steps = 10
        for k in range(steps):
            u0, u1 = k / steps, (k + 1) / steps
            src(c, "#7A5230")
            c.set_line_width(lerp(w, 9, u0))
            c.move_to(lerp(x0, x1, u0), lerp(y0, y1, u0))
            c.line_to(lerp(x0, x1, u1), lerp(y0, y1, u1))
            c.stroke()
        # twig
        tx_, ty_ = lerp(x0, x1, 0.7), lerp(y0, y1, 0.7)
        c.set_line_width(7)
        c.move_to(tx_, ty_)
        c.line_to(tx_ + (x1 - x0) * 0.12, ty_ - 60)
        c.stroke()
        # snow on top
        src(c, "#FFFFFF")
        for k in range(steps):
            u0, u1 = k / steps, (k + 1) / steps
            c.set_line_width(lerp(w, 9, u0) * 0.55)
            off = lerp(w, 9, u0) * 0.45
            c.move_to(lerp(x0, x1, u0), lerp(y0, y1, u0) - off)
            c.line_to(lerp(x0, x1, u1), lerp(y0, y1, u1) - off)
            c.stroke()
    # snow mound at base
    c.save()
    c.translate(TRUNK_X, TRUNK_BASE + 6)
    c.scale(1, 0.25)
    circ(c, 0, 0, 130, "#FFFFFF")
    c.restore()


def pinecone(c, x, y, s=1.0, seeds=True, rot=0.0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(s, s)
    src(c, "#8B5A2B")
    c.save()
    c.scale(0.7, 1)
    c.arc(0, 0, 44, 0, 2 * math.pi)
    c.restore()
    c.fill()
    src(c, "#6B4226")
    c.set_line_width(4)
    for k in range(4):
        yy = -28 + k * 18
        ww = 26 - abs(k - 1.5) * 4
        c.move_to(-ww, yy)
        c.curve_to(-ww / 2, yy + 10, ww / 2, yy + 10, ww, yy)
        c.stroke()
    if seeds:
        rnd = random.Random(7)
        for _ in range(26):
            a = rnd.uniform(0, 2 * math.pi)
            r_ = rnd.uniform(0, 1) ** 0.5
            sx_, sy_ = math.cos(a) * 28 * r_, math.sin(a) * 40 * r_
            src(c, rnd.choice(["#F4E1B0", "#E9C46A", "#3B2A20", "#FFF3D6"]))
            c.save()
            c.translate(sx_, sy_)
            c.rotate(a)
            c.scale(1.6, 1)
            c.arc(0, 0, 4, 0, 2 * math.pi)
            c.restore()
            c.fill()
    c.restore()


def feeder(c, pos, branch, t, s=0.9, sway=True):
    x, y = pos
    by = branch_y(branch, x)
    rot = math.sin(t * 2.2 + x) * 0.06 if sway else 0
    bx_ = x + math.sin(rot) * (y - by)
    src(c, "#E63946")
    c.set_line_width(4)
    c.move_to(x, by)
    c.line_to(bx_, y - 40 * s)
    c.stroke()
    # little bow on branch
    src(c, "#E63946")
    for sd in (-1, 1):
        c.move_to(x, by)
        c.line_to(x + sd * 14, by - 8)
        c.line_to(x + sd * 14, by + 8)
        c.close_path()
        c.fill()
    pinecone(c, bx_, y, s, True, rot)


def seed_bowl(c, x, y, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    src(c, "#F4E1B0")
    c.save()
    c.scale(1, 0.35)
    c.arc(0, -10, 80, 0, 2 * math.pi)
    c.restore()
    c.fill()
    rnd = random.Random(3)
    for _ in range(30):
        circ(c, rnd.uniform(-70, 70), rnd.uniform(-34, -4), 5, rnd.choice(["#E9C46A", "#3B2A20", "#FFF3D6"]))
    src(c, "#4D96FF")
    c.move_to(-90, -12)
    c.curve_to(-80, 60, 80, 60, 90, -12)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF", 0.6)
    c.set_line_width(6)
    c.move_to(-60, 14); c.curve_to(-30, 30, 30, 30, 60, 14)
    c.stroke()
    c.restore()


def perched(c, i, u, t, col=0, s=0.55, face=1, mood="happy", shiver=False, hop=0.0, peck=False):
    x, y = branch_pt(i, u)
    jx = math.sin(t * 45 + u * 9) * 3 if shiver else 0
    dy = -abs(math.sin(t * 5 + u * 7)) * hop
    rot_peck = abs(math.sin(t * 7 + u * 5)) * 10 if peck else 0
    body, belly = BIRDS[col % len(BIRDS)]
    bird(c, x + jx, y - 44 * s - 8 + dy + rot_peck, s, face=face, mood=mood, body=body, belly=belly)


def flyer(c, x, y, t, col, s=0.55, face=1):
    body, belly = BIRDS[col % len(BIRDS)]
    bird(c, x, y, s, face=face, flap=math.sin(t * 24), perched=False, body=body, belly=belly)


def fly_path(t, t0, t1, p0, p1):
    if t <= t0:
        return p0, False
    if t >= t1:
        return p1, True
    u = ease((t - t0) / (t1 - t0))
    x = lerp(p0[0], p1[0], u)
    y = lerp(p0[1], p1[1], u) - math.sin(u * math.pi) * 120
    return (x, y), False


def shiver_marks(c, x, y, t, s=1.0):
    SC.shiver_marks(c, x, y, t, s)


def yard(c):
    c.set_source_surface(SC.BG, 0, 0)
    c.paint()
    tree(c)


def window(c, t, mood, pose="stand", face=1):
    SC.AVA = OWEN
    SC.window_view(c, t, mood, ava_pose=pose, face=face)


def table(c, x0=150, x1=940, top=1300):
    src(c, "#A9714B")
    rr(c, x0, top - 20, x1 - x0, 40, 12)
    c.fill()
    src(c, "#FFFFFF")
    c.rectangle(x0 + 10, top + 10, x1 - x0 - 20, 290)
    c.fill()
    src(c, "#E63946")
    for k in range(int((x1 - x0 - 20) / 60) + 1):
        c.rectangle(x0 + 10 + k * 60, top + 10, 30, 290)
    c.fill()


# ------------------------------------------------------------------ scenes
def w1(c, t):
    z = lerp(1.7, 1.85, ease(t / 4.5))
    cx, cy = 720, 800
    c.save()
    camera(c, cx, cy, z)
    yard(c)
    for k, u in enumerate((0.45, 0.58, 0.71, 0.84)):
        perched(c, 2, u, t, col=k, face=-1 if k % 2 else 1, mood="sad", shiver=True)
    SNOW.draw(c, t)
    c.restore()
    bx, by = scr(branch_pt(2, 0.64)[0], branch_pt(2, 0.64)[1] - 60, cx, cy, z)
    label_at(c, t, LAB[0], 300, 380, bx - 30, by - 40, t0=0.8)
    overlay(c, t, CAP[0], cap_y=CAPY)


def w2(c, t):
    wx, wy, ww, wh = SC.WIN
    z = lerp(1.9, 2.05, ease(t / 4.0))
    cx, cy = wx + ww / 2 + 60, wy + wh / 2 + 40
    c.save()
    camera(c, cx, cy, z)
    yard(c)
    window(c, t, "worried" if t < 1.5 else "open", face=1)
    SNOW.draw(c, t)
    c.restore()
    if t > 1.5:
        ex, ey = scr(wx + ww - 30, wy + 30, cx, cy, z)
        put(c, EXCL, ex, ey, 0.6 + 0.4 * back_out((t - 1.5) / 0.3), min(1, (t - 1.5) / 0.15))
    hx_, hy_ = scr(wx + ww / 2, wy + 60, cx, cy, z)
    label_at(c, t, LAB[1], 760, 420, hx_ + 50, hy_ - 10, t0=0.6)
    overlay(c, t, CAP[1], cap_y=CAPY)


def w3(c, t):
    z = lerp(1.2, 1.28, ease(t / 4.5))
    cx, cy = 560, 1150
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(SC.ROOM, 0, 0)
    c.paint()
    hg = adult(c, 330, 1560, t, GRANDPA, face=1, mood="laugh")
    ho = kid(c, 720, 1400, t, OWEN, pose="carry", face=-1, mood="laugh" if t > 2 else "happy")
    table(c)
    seed_bowl(c, 540, 1270, 0.9)
    for k, (px, rot) in enumerate(((230, -0.3), (320, 0.4), (870, 0.2))):
        pinecone(c, px, 1262, 0.55, seeds=k == 2, rot=rot + math.pi / 2)
    # Owen rolls a pinecone in the seeds
    roll = math.sin(t * 5) * 14
    pinecone(c, (ho[0][0] + ho[1][0]) / 2 + roll, (ho[0][1] + ho[1][1]) / 2 - 4, 0.7, seeds=t > 1.2,
             rot=math.sin(t * 5) * 0.3)
    for p in ho:
        circ(c, p[0] + roll, p[1], 14, OWEN["skin"])
    # string spool on table near grandpa
    src(c, "#E63946")
    rr(c, 400, 1236, 50, 44, 8)
    c.fill()
    c.restore()
    gx, gy = scr(330, 1560 - 500, cx, cy, z)
    label_at(c, t, LAB[2], 250, 470, gx, gy - 10, t0=0.7)
    overlay(c, t, CAP[2], cap_y=CAPY)


def w4(c, t):
    z = lerp(1.35, 1.45, ease(t / 4.5))
    cx, cy = 760, 1080
    c.save()
    camera(c, cx, cy, z)
    yard(c)
    hung1 = t > 2.0
    hung2 = t > 2.8
    if hung1:
        feeder(c, F1, 0, t)
    if hung2:
        feeder(c, F2, 1, t)
    # grandpa holds feeder 2 up
    hg = adult(c, 960, FEET, t, GRANDPA_COAT, face=-1, mood="happy", pose="cup" if not hung2 else "stand")
    beanie(c, 960, FEET, 1.0, "#2A9D8F", lift=145)
    if not hung2:
        pinecone(c, hg[1][0], hg[1][1] - 20, 0.9)
        circ(c, hg[1][0], hg[1][1] + 14, 15, GRANDPA["skin"])
    tip = abs(math.sin(t * 4)) * 14 if not hung1 else 0
    ho = kid(c, 540, FEET - tip, t, OWEN_COAT, pose="cheer", face=1, mood="laugh" if hung1 else "happy")
    beanie(c, 540, FEET - tip, 1.0, OWEN_HAT)
    if not hung1:
        pinecone(c, ho[1][0], ho[1][1] - 30, 0.9)
    SNOW.draw(c, t)
    c.restore()
    overlay(c, t, CAP[3], cap_y=CAPY)


def w5(c, t):
    z = lerp(1.2, 1.26, ease(t / 4.5))
    cx, cy = 640, 1000
    c.save()
    camera(c, cx, cy, z)
    yard(c)
    feeder(c, F1, 0, t)
    feeder(c, F2, 1, t)
    # arrivals: (t0, start, perch branch, u, colour)
    arr = [(0.3, (1200, 500), 1, 0.52, 0), (1.1, (1250, 650), 0, 0.55, 1), (1.8, (1200, 420), 1, 0.78, 2),
           (2.5, (1250, 560), 0, 0.82, 3), (3.1, (1200, 380), 3, 0.6, 4)]
    first = None
    for k, (t0, p0, bi, u, col) in enumerate(arr):
        tgt = branch_pt(bi, u)
        tgt = (tgt[0], tgt[1] - 44 * 0.55 - 8)
        (x, y), landed = fly_path(t, t0, t0 + 1.0, p0, tgt)
        if t <= t0:
            continue
        if landed:
            perched(c, bi, u, t, col=col, face=-1, peck=True)
        else:
            flyer(c, x, y, t, col, face=-1)
        if k == 0:
            first = (x, y)
    # a couple of the shivering birds from before hop across too
    hk = adult(c, 280, FEET, t, GRANDPA_COAT, face=1, mood="open")
    beanie(c, 280, FEET, 1.0, "#2A9D8F", lift=145)
    kid(c, 450, FEET, t, OWEN_COAT, face=1, mood="open" if t < 2.0 else "laugh", pose="stand")
    beanie(c, 450, FEET, 1.0, OWEN_HAT)
    SNOW.draw(c, t)
    c.restore()
    if first and t > 1.4:
        fx, fy = scr(first[0], first[1], cx, cy, z)
        label_at(c, t, LAB[3], 720, 380, fx + 10, fy - 40, t0=1.4)
    overlay(c, t, CAP[4], cap_y=CAPY)


def tree_full(c, t, sing=True):
    spots = [(0, 0.35), (0, 0.5), (0, 0.66), (0, 0.9), (1, 0.35), (1, 0.52), (1, 0.7), (1, 0.92),
             (2, 0.4), (2, 0.62), (2, 0.85), (3, 0.38), (3, 0.6), (3, 0.82), (4, 0.6), (5, 0.62)]
    for k, (bi, u) in enumerate(spots):
        perched(c, bi, u, t, col=k, face=1 if k % 3 else -1, hop=10 if sing else 0)


def w6(c, t):
    z = lerp(1.0, 1.06, ease(t / 4.5))
    cx, cy = 540, 960
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(MORNING, 0, 0)
    c.paint()
    tree(c)
    feeder(c, F1, 0, t)
    feeder(c, F2, 1, t)
    window(c, t, "laugh" if t > 1.0 else "open", pose="cheer" if t > 1.0 else "stand", face=1)
    tree_full(c, t)
    c.restore()
    notes_up(c, t, 740, 560, n=7, seed=4)
    notes_up(c, t - 0.6, 900, 700, n=5, seed=9)
    overlay(c, t, CAP[5], cap_y=CAPY)


def w7(c, t):
    z = lerp(1.45, 1.35, ease(t / 5.0))
    cx, cy = 640, 1060
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(MORNING, 0, 0)
    c.paint()
    tree(c)
    feeder(c, F1, 0, t)
    feeder(c, F2, 1, t)
    for k, (bi, u) in enumerate(((1, 0.5), (1, 0.75), (2, 0.55), (3, 0.6), (3, 0.82), (0, 0.9))):
        perched(c, bi, u, t, col=k + 1, face=-1, hop=8)
    ho = kid(c, 520, FEET, t, OWEN_COAT, pose="reach", face=1, mood="laugh")
    beanie(c, 520, FEET, 1.0, OWEN_HAT)
    hx_, hy_ = ho[0]
    # seeds in mitten + robin landing on it
    for k in range(6):
        circ(c, hx_ - 10 + k * 5, hy_ - 12, 4, ["#E9C46A", "#3B2A20"][k % 2])
    p, landed = fly_path(t, 0.3, 1.6, (1150, 600), (hx_ + 6, hy_ - 44 * 0.6 - 10))
    if landed:
        bob = abs(math.sin(t * 7)) * 8
        bird(c, p[0], p[1] + bob, 0.6, face=-1, body=BIRDS[0][0], belly=BIRDS[0][1])
    else:
        flyer(c, p[0], p[1], t, 0, s=0.6, face=-1)
    SNOW_L.draw(c, t)
    c.restore()
    if t > 1.6:
        hearts_up(c, t - 1.6, 1250, 6, 10, 150, 950)
        rx, ry = scr(hx_, hy_ - 60, cx, cy, z)
        label_at(c, t, LAB[4], 300, 520, rx - 10, ry - 20, t0=2.0)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    cap([("THE SNOW HID ALL", WHT), ("THE BIRDS' FOOD*", YEL)]),
    cap([("OWEN, 7, SAW THEM", WHT), ("FROM HIS WINDOW*", YEL)]),
    cap([("SO HE AND GRANDPA", WHT), ("MADE BIRD FEEDERS*", YEL)]),
    cap([("THEY HUNG THEM IN", WHT), ("THE OLD TREE*", YEL)]),
    cap([("ONE BY ONE", WHT), ("THE BIRDS CAME*", YEL)]),
    cap([("NEXT MORNING THE", WHT), ("TREE WAS FULL*", YEL)]),
    cap([("NOW ROBIN EATS", WHT), ("FROM HIS HAND*", YEL)]),
]
LAB = [label_img("*so hungry*"), label_img("*owen, 7*"), label_img("*grandpa*"), label_img("*first guest*"),
       label_img("*robin*")]

SCENES = [("w1", 4.5, w1), ("w2", 4.0, w2), ("w3", 4.5, w3), ("w4", 4.5, w4), ("w5", 4.5, w5),
          ("w6", 4.5, w6), ("w7", 5.0, w7)]

MUSIC = dict(bpm=80, dur=32.0,
             prog=[[65, 69, 72, 77], [62, 65, 69, 74], [58, 62, 65, 70], [60, 64, 67, 72]],
             mel=[81, 79, 77, 79, 81, 84, 81, 79, 77, 74, 77, 79, 81, 79, 77, 74,
                  74, 77, 79, 82, 81, 79, 77, 79, 76, 77, 79, 81, 79, 76, 72, 77])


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


def morning_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    c.set_source_surface(SC.BG, 0, 0)
    c.paint()
    g = cairo.LinearGradient(0, 0, 0, 1100)
    g.add_color_stop_rgba(0, *hx("#FFD6A5", 0.55))
    g.add_color_stop_rgba(1, *hx("#FFF1D6", 0.0))
    c.set_source(g)
    c.rectangle(0, 0, W, 1100)
    c.fill()
    circ(c, 960, 260, 110, "#FFE8A3", 0.5)
    circ(c, 960, 260, 70, "#FFF4C2")
    return s


MORNING = morning_bg()
SNOW = SW.Snow(60, 23)
SNOW_L = SW.Snow(25, 31)
EXCL = text_surface("!", 120, "#FFE135", stroke=10)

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
