"""Story: she walked her old neighbor's dog every day.
Rufus waits by the window all day with his leash, because his owner Mr. Ned, 80, hurt his knee and
can't walk him anymore. Ivy, 9, from next door knocks on his door: "can I walk Rufus?". Rufus is so
happy he can't sit still. She walks him every day after school, and now Rufus waits at the door at
3 o'clock sharp. When Mr. Ned's knee heals, all three of them walk together.
Usage: python3 she-walked-her-old-neighbors-dog.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_rufus")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-walked-her-old-neighbors-dog"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")      # kid(), adult(), hearts_up(), label_at(), scr(), text_surface(), confetti()
LP = _load("lost-puppy-home")     # dog(), street_bg(), porch_bg()
SL = _load("he-shared-his-sled")  # bubble(), pop()
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, confetti, text_surface = (LS.kid, LS.adult, LS.hearts_up, LS.label_at,
                                                                LS.scr, LS.confetti, LS.text_surface)
bubble, pop = SL.bubble, SL.pop

CAPY = 1700
PORCH = LP.PORCH      # 1340 porch feet line
SG = LP.SG            # 1300 sidewalk line
RUFUS = ("#9C6644", "#6B4226", "#F6E3C8")   # brown dog with cream muzzle/paws
NED = dict(skin="#F1C27D", hair="#E6E6E6", shirt="#6D8B74", pants="#5C4B51", style="bald",
           glasses=True, moustache=True)
IVY = dict(skin="#C68642", hair="#2B1B17", shirt="#FF8FA3", stripe="#FFFFFF", pants="#3D5A80", bow="#FFD166")


def cap(lines, size=84):
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


# ------------------------------------------------------------------ helpers
def rufus(c, x, y, t, s=1.0, face=1, mood="happy", hop=0.0, walk=False, leash_in_mouth=False, ph=0.0):
    LP.DOG, LP.DOG_D, LP.DOG_L = RUFUS
    tag = LP.dog(c, x, y, t, s=s, face=face, mood=mood, hop=hop, walk=walk, ph=ph)
    if leash_in_mouth:
        hdy = -128 + (10 if mood == "sad" else 0)
        mx, my = x + 106 * s * face, y - hop + (hdy + 30) * s
        src(c, "#E63946")
        c.set_line_width(9 * s)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        sw = math.sin(t * 3) * 6 * s
        c.move_to(mx - 14 * s * face, my)
        c.curve_to(mx + 10 * s * face, my + 70 * s, mx - 30 * s * face + sw, my + 120 * s,
                   mx + 6 * s * face + sw, my + 150 * s)
        c.stroke()
        # handle loop
        c.arc(mx + 6 * s * face + sw, my + 170 * s, 20 * s, 0, 2 * math.pi)
        c.stroke()
        src(c, "#E63946")
        rr(c, mx - 20 * s, my - 6 * s, 40 * s, 12 * s, 6 * s)
        c.fill()
    return tag


def sad_brows(c, x, feet, s=1.0, face=0):
    hy = feet - 430 * s
    ex = x + face * 8 * s
    src(c, "#BDBDBD")
    c.set_line_width(6 * s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        c.move_to(ex + sd * 10 * s, hy - 14 * s)
        c.line_to(ex + sd * 34 * s, hy - 6 * s)
    c.stroke()


def ned(c, x, feet, t, mood="happy", face=1, s=1.0, bandage=True, cane=True, walk=False, sad=False):
    if cane:  # cane on the front side, drawn behind body
        hx_, hy_ = x + face * 70 * s, feet - 200 * s
        src(c, "#7A4E33")
        c.set_line_width(12 * s)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(hx_, hy_ - 10 * s)
        c.line_to(hx_ + face * 16 * s, feet)
        c.stroke()
        c.arc(hx_ - face * 14 * s, hy_ - 10 * s, 14 * s, math.pi, 2 * math.pi)
        c.stroke()
    hands = adult(c, x, feet, t, NED, walk=walk, face=face, mood=mood, s=s)
    if bandage:
        src(c, "#FFFFFF")
        rr(c, x + 24 * s - 21 * s, feet - 104 * s, 42 * s, 30 * s, 8 * s)
        c.fill()
        src(c, "#D9D9D9")
        c.set_line_width(3 * s)
        c.move_to(x + 4 * s, feet - 90 * s)
        c.line_to(x + 44 * s, feet - 90 * s)
        c.stroke()
    if sad:
        sad_brows(c, x, feet, s, face)
    return hands


def backpack(c, x, feet, s=1.0, face=1, col="#4D96FF"):
    bx = x - face * 66 * s
    src(c, col)
    rr(c, bx - 30 * s, feet - 236 * s, 60 * s, 120 * s, 18 * s)
    c.fill()
    src(c, "#FFFFFF", 0.5)
    rr(c, bx - 20 * s, feet - 170 * s, 40 * s, 30 * s, 8 * s)
    c.fill()


def ivy(c, x, feet, t, pose="stand", walk=False, face=1, mood="happy", s=1.0, bag=True, ph0=0.0):
    if bag:
        lift = abs(math.sin(t * 9 + ph0)) * 12 if walk else 0
        backpack(c, x, feet - lift * s, s, face if face else 1)
    return kid(c, x, feet, t, IVY, pose=pose, walk=walk, face=face, mood=mood, s=s, ph0=ph0)


def leash_line(c, x0, y0, x1, y1):
    src(c, "#E63946")
    c.set_line_width(7)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x0, y0)
    c.curve_to(x0 + (x1 - x0) * 0.3, max(y0, y1) + 50, x0 + (x1 - x0) * 0.7, max(y0, y1) + 40, x1, y1)
    c.stroke()


def clock(c, x, y, r, t, hour=3):
    circ(c, x, y, r + 10, "#7A4E33")
    circ(c, x, y, r, "#FFFFFF")
    src(c, "#2B2D42")
    for i in range(12):
        a = i * math.pi / 6
        circ(c, x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, 4, "#2B2D42")
    c.set_line_width(8)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    ha = -math.pi / 2 + hour * math.pi / 6
    c.move_to(x, y); c.line_to(x + math.cos(ha) * r * 0.5, y + math.sin(ha) * r * 0.5); c.stroke()
    c.set_line_width(5)
    ma = -math.pi / 2 + (t * 0.15)
    c.move_to(x, y); c.line_to(x + math.cos(ma) * r * 0.75, y + math.sin(ma) * r * 0.75); c.stroke()
    circ(c, x, y, 7, "#E63946")


def window_glass(c):
    """re-draw porch window glass (inside) so Rufus can be drawn between glass and frame"""
    src(c, "#F3E2C3")
    rr(c, 106, 576, 268, 298, 8)
    c.fill()
    # curtain hint inside
    src(c, "#FFB4A2")
    c.move_to(106, 576); c.line_to(160, 576); c.curve_to(130, 700, 150, 800, 106, 874); c.close_path(); c.fill()
    c.move_to(374, 576); c.line_to(320, 576); c.curve_to(350, 700, 330, 800, 374, 874); c.close_path(); c.fill()


def window_frame(c):
    src(c, "#DFF4FF", 0.25)
    rr(c, 106, 576, 268, 298, 8)
    c.fill()
    src(c, "#FFFFFF")
    c.rectangle(232, 576, 14, 298)
    c.rectangle(106, 718, 268, 14)
    c.fill()
    # sill + flower box over the bottom
    src(c, "#A0522D")
    rr(c, 80, 890, 320, 50, 10)
    c.fill()
    for i, fx in enumerate(range(110, 390, 45)):
        circ(c, fx, 880, 22, ["#FF6B8B", "#FFB703", "#B388EB"][i % 3])
        circ(c, fx, 880, 8, "#FFF1C1")


def day_tiles(c, t, n_days, y=300, t0=0.6, step=0.5):
    days = ["MON", "TUE", "WED", "THU", "FRI"]
    for i, d in enumerate(days[:n_days]):
        tt = t - t0 - i * step
        if tt <= 0:
            continue
        x = 540 + (i - (n_days - 1) / 2) * 190
        k = back_out(min(1, tt / 0.3))
        c.save()
        c.translate(x, y)
        c.scale(0.5 + 0.5 * k, 0.5 + 0.5 * k)
        src(c, "#000000", 0.25)
        rr(c, -78, -62, 166, 136, 22); c.fill()
        src(c, "#FFFFFF")
        rr(c, -84, -70, 168, 136, 22); c.fill()
        src(c, "#E63946")
        rr(c, -84, -70, 168, 40, 20); c.fill()
        c.rectangle(-84, -50, 168, 20); c.fill()
        c.set_source_surface(DAY_TXT[i], -DAY_TXT[i].get_width() / 2, -6 - DAY_TXT[i].get_height() / 2 + 18)
        c.paint()
        # paw print stamp
        circ(c, 52, -48, 0, "#000000")
        c.restore()
        paw(c, x + 50, y - 50, 0.8)


def paw(c, x, y, s=1.0, col="#FFFFFF"):
    circ(c, x, y + 8 * s, 13 * s, col)
    for dx, dy in ((-14, -8), (-5, -16), (6, -16), (15, -8)):
        circ(c, x + dx * s, y + dy * s, 5.5 * s, col)


# ------------------------------------------------------------------ scenes
def world(c, bg):
    c.set_source_surface(bg, 0, 0)
    c.paint()


def d1(c, t):
    z = lerp(1.25, 1.55, ease(t / 4.5))
    cx, cy = 300, 820
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_PORCH)
    window_glass(c)
    c.save()
    rr(c, 106, 576, 268, 298, 8)
    c.clip()
    rufus(c, 212, 944, t, s=1.2, face=1, mood="sad", leash_in_mouth=True)
    c.restore()
    window_frame(c)
    c.restore()
    sx, sy = scr(212 + 70 * 1.2, 944 - 150 * 1.2, cx, cy, z)
    label_at(c, t, LAB[0], 760, 520, sx + 20, sy - 30)
    overlay(c, t, CAP[0], cap_y=CAPY)


def d2(c, t):
    z = lerp(1.15, 1.25, ease(t / 4.5))
    cx, cy = 600, 1050
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_PORCH)
    ned(c, 730, PORCH + 40, t, mood="happy", face=-1, sad=True)
    rufus(c, 380, PORCH + 60, t, s=0.95, face=1, mood="sad", leash_in_mouth=True)
    c.restore()
    sx, sy = scr(730, PORCH + 40 - 500, cx, cy, z)
    label_at(c, t, LAB[1], 760, 430, sx, sy - 20)
    kx, ky = scr(754, PORCH - 50, cx, cy, z)
    label_at(c, t, LAB[2], 330, 1420, kx - 30, ky, t0=1.8)
    overlay(c, t, CAP[1], cap_y=CAPY)


def d3(c, t):
    z = 1.2
    cx, cy = 560, 1050
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_PORCH)
    ned(c, 760, PORCH + 40, t, mood="open" if t > 2.2 else "happy", face=-1, sad=t < 2.2)
    rufus(c, 560, PORCH + 70, t, s=0.85, face=-1, mood="sad" if t < 2.2 else "happy", leash_in_mouth=True)
    k = ease(min(1, t / 1.3))
    x = lerp(-80, 280, k)
    if t < 1.3:
        ivy(c, x, PORCH + 70, t, walk=True, face=1)
    else:
        ivy(c, x, PORCH + 70, t, pose="reach", face=1, mood="open")
    c.restore()
    pop(c, ASK, 330, 640, t, 1.4)
    sx, sy = scr(280, PORCH + 70 - 360, cx, cy, z)
    label_at(c, t, LAB[3], 170, 760, sx - 10, sy - 10, t0=0.9)
    overlay(c, t, CAP[2], cap_y=CAPY)


def d4(c, t):
    z = lerp(1.25, 1.35, ease(t / 4.0))
    cx, cy = 560, 1080
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_PORCH)
    ned(c, 790, PORCH + 40, t, mood="laugh", face=-1)
    ivy(c, 300, PORCH + 70, t, pose="cheer", face=1, mood="laugh")
    hop = abs(math.sin(t * 7)) * 90
    face = 1 if int(t * 2.2) % 2 == 0 else -1
    rufus(c, 540, PORCH + 70, t, s=0.9, face=face, mood="happy", hop=hop)
    c.restore()
    hearts_up(c, t, y0=1100, n=8, seed=3, x0=320, x1=820)
    overlay(c, t, CAP[3], cap_y=CAPY)


def d5(c, t):
    z = 1.15
    cx, cy = 540, 1120
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_STREET)
    k = t / 4.5
    x = lerp(160, 560, k)
    hands = ivy(c, x, SG + 30, t, pose="leash", walk=True, face=1, mood="laugh")
    tag = rufus(c, x + 250, SG + 40, t, s=0.8, face=1, mood="happy", walk=True)
    leash_line(c, hands[1][0], hands[1][1], tag[0], tag[1])
    c.restore()
    day_tiles(c, t, 5, y=420)
    overlay(c, t, CAP[4], cap_y=CAPY)


def d6(c, t):
    z = lerp(1.2, 1.3, ease(t / 4.5))
    cx, cy = 640, 1050
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_PORCH)
    clock(c, 480, 520, 70, t)
    rufus(c, 700, PORCH + 70, t, s=0.95, face=-1, mood="happy", leash_in_mouth=True,
          hop=abs(math.sin(t * 6)) * 20 if t > 2.4 else 0)
    if t > 2.0:
        k = ease(min(1, (t - 2.0) / 1.2))
        ivy(c, lerp(-100, 330, k), PORCH + 70, t, walk=k < 1, pose="cheer" if k >= 1 else "stand",
            face=1, mood="laugh")
    c.restore()
    sx, sy = scr(480, 520, cx, cy, z)
    label_at(c, t, LAB[4], 860, 360, sx + 90, sy - 20, t0=0.8)
    overlay(c, t, CAP[5], cap_y=CAPY)


def d7(c, t):
    z = lerp(1.15, 1.05, ease(t / 5.0))
    cx, cy = 540, 1120
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_STREET)
    x = lerp(240, 420, t / 5.0)
    ned(c, x, SG + 30, t, mood="laugh", face=1, bandage=False, cane=False, walk=True, s=0.95)
    hands = ivy(c, x + 200, SG + 40, t, pose="leash", walk=True, face=1, mood="laugh", bag=False)
    tag = rufus(c, x + 430, SG + 50, t, s=0.8, face=1, mood="happy", walk=True)
    leash_line(c, hands[1][0], hands[1][1], tag[0], tag[1])
    c.restore()
    hearts_up(c, t, y0=1000, n=10, seed=11)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    cap([("RUFUS WAITED BY THE", WHT), ("WINDOW ALL DAY*", YEL)]),
    cap([("MR. NED HURT HIS KNEE", WHT), ("AND COULDN'T WALK HIM*", YEL)], 80),
    cap([("THEN IVY FROM NEXT", WHT), ("DOOR KNOCKED*", YEL)]),
    cap([("RUFUS COULDN'T", WHT), ("SIT STILL*", YEL)]),
    cap([("SHE WALKED HIM EVERY", WHT), ("DAY AFTER SCHOOL*", YEL)]),
    cap([("NOW RUFUS WAITS AT THE", WHT), ("DOOR AT 3 O'CLOCK*", YEL)], 80),
    cap([("WHEN HIS KNEE HEALED,", WHT), ("THEY ALL WALKED TOGETHER*", YEL)], 80),
]
LAB = [label_img("*rufus*"), label_img("*mr. ned, 80*"), label_img("*sore knee*"), label_img("*ivy, 9*"),
       label_img("*3 o'clock*")]

SCENES = [("d1", 4.5, d1), ("d2", 4.5, d2), ("d3", 4.5, d3), ("d4", 4.0, d4), ("d5", 4.5, d5),
          ("d6", 4.5, d6), ("d7", 5.0, d7)]

MUSIC = dict(bpm=80, dur=31.5,
             prog=[[53, 57, 60, 65], [60, 64, 67, 72], [62, 65, 69, 74], [58, 62, 65, 70]],
             mel=[72, 74, 77, 76, 74, 72, 69, 72, 76, 74, 72, 76, 79, 77, 76, 72,
                  74, 77, 81, 79, 77, 74, 72, 74, 70, 72, 74, 77, 76, 74, 72, 69])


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


ASK = bubble("Can I walk Rufus?", size=56, tail="left")
DAY_TXT = [text_surface(d, 44, "#2B2D42") for d in ["MON", "TUE", "WED", "THU", "FRI"]]
BG_PORCH = LP.porch_bg()
BG_STREET = LP.street_bg()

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
