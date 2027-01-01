"""Story: she read to the shy shelter puppy.
Bean, a 1-year-old shelter puppy, is too scared to come out and hides in the back corner of her kennel,
shivering whenever anyone walks by. Ava, 8, sits down on the floor in front of her kennel with a book and
reads to her - every single day. On day 5 Bean finally walks up to the bars and wags her tail. Then Mom
says the best words: "Let's take her home!" Now Ava reads to Bean every night.
Usage: python3 she-read-to-the-shy-shelter-puppy.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_read")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-read-to-the-shy-shelter-puppy"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


OD = _load("oldest-shelter-dog")   # shelter BG, ROOM, kennel_front(), dog_lie(), dog_stand(), dog_bed()
SL = _load("he-shared-his-sled")   # bubble(), pop()
LS, LP = OD.LS, OD.LP
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, text_surface = (LS.kid, LS.adult, LS.hearts_up, LS.label_at,
                                                       LS.scr, LS.text_surface)
bubble, pop = SL.bubble, SL.pop
K1, K2, KTOP, KF, FEET = OD.K1, OD.K2, OD.KTOP, OD.KF, OD.FEET

CAPY = 1700
AVA = dict(skin="#F6C89F", hair="#2B1B17", shirt="#4CC9F0", stripe="#FFFFFF", pants="#7B2CBF", bow="#FF6B8B")
MOM = dict(skin="#F6C89F", hair="#2B1B17", shirt="#F28482", pants="#3D405B", style="long")
BEAN = ("#F2E2C4", "#6B4F3A", "#FFFFFF")
CORNER_X = 905
SIT_X, SIT_F = 640, 1500


def cap(lines, size=84):
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


# ------------------------------------------------------------------ props / characters
def book(c, x, y, s=1.0, t=0.0, closed=False):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if closed:
        src(c, "#E63946")
        rr(c, -46, -60, 92, 120, 8); c.fill()
        src(c, "#FFD166")
        heart(c, 0, -4, 22, "#FFD166")
        c.restore()
        return
    src(c, "#E63946")
    rr(c, -92, -60, 184, 110, 10); c.fill()
    flip = math.sin(t * 1.3) * 3
    for sd in (-1, 1):
        src(c, "#FFFDF4")
        c.move_to(0, -48 + flip * 0)
        c.curve_to(sd * 30, -58, sd * 60, -58, sd * 84, -50)
        c.line_to(sd * 84, 40)
        c.curve_to(sd * 60, 32, sd * 30, 32, 0, 42)
        c.close_path()
        c.fill()
        src(c, "#B8B8C8")
        c.set_line_width(3)
        for i in range(4):
            yy = -30 + i * 16
            c.move_to(sd * 14, yy); c.line_to(sd * 70, yy - 4)
        c.stroke()
    src(c, "#C9C2B0")
    c.set_line_width(2)
    c.move_to(0, -48); c.line_to(0, 42); c.stroke()
    c.restore()


def reader(c, x, floor, t, L, face=1, mood="happy", pose="carry", with_book=True):
    """kid sitting criss-cross on the floor; floor = y of the seat"""
    feet = floor + 70
    c.save()
    c.rectangle(x - 300, floor - 800, 600, 800 - 14)
    c.clip()
    hands = kid(c, x, feet, t, L, pose=pose, face=face, mood=mood)
    c.restore()
    # folded legs in front
    src(c, L["pants"])
    rr(c, x - 100, floor - 58, 200, 56, 28)
    c.fill()
    src(c, "#000000", 0.08)
    c.set_line_width(4)
    c.move_to(x - 10, floor - 50); c.line_to(x + 10, floor - 8); c.stroke()
    for sd in (-1, 1):
        src(c, "#FFFFFF")
        rr(c, x + sd * 96 - 26, floor - 38, 52, 34, 14); c.fill()
        src(c, "#7B2CBF")
        c.rectangle(x + sd * 96 - 26, floor - 12, 52, 7); c.fill()
    if with_book and pose == "carry":
        bx = (hands[0][0] + hands[1][0]) / 2
        by = (hands[0][1] + hands[1][1]) / 2 - 10
        book(c, bx + face * 6, by, 0.82, t)
        for p in hands:
            circ(c, p[0], p[1], 14, L["skin"])
    return hands


def bean_curl(c, x, t, face=1, lift=0.0, shiver=True, wag=False, s=0.74):
    jx = math.sin(t * 45) * 3 if shiver else 0
    OD.dog_lie(c, x + jx, KF - 10, t, s=s, face=face, cols=BEAN, lift=lift, wag=wag, sleepy=False)


def shiver_marks(c, x, y, t, s=1.0):
    src(c, "#5C6B73", 0.8)
    c.set_line_width(5 * s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        for i in range(2):
            ox = x + sd * (70 + i * 18) * s
            c.move_to(ox, y - 20 * s + math.sin(t * 30 + i) * 3)
            c.line_to(ox + sd * 8 * s, y + 20 * s + math.sin(t * 30 + i) * 3)
    c.stroke()


def bean_stand(c, x, t, face=-1, mood="happy", hop=0.0, s=0.7, walk=False, y=None):
    OD.set_dog(BEAN)
    return LP.dog(c, x, KF - 6 if y is None else y, t, s=s, face=face, mood=mood, hop=hop, walk=walk)


def shelter(c):
    c.set_source_surface(OD.BG, 0, 0)
    c.paint()


def day_tiles(c, t, y=330, t0=0.5, step=0.55):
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
        src(c, "#F28482")
        rr(c, -84, -70, 168, 40, 20); c.fill()
        c.rectangle(-84, -50, 168, 20); c.fill()
        c.set_source_surface(surf, -surf.get_width() / 2, 12 - surf.get_height() / 2)
        c.paint()
        heart(c, 52, -50, 12, "#FFFFFF")
        c.restore()


def letters(c, x, y, t, tx, ty):
    """little story letters floating from the book towards the kennel"""
    for i, surf in enumerate(LETTERS):
        u = (t * 0.45 + i / len(LETTERS)) % 1.0
        px = lerp(x, tx, u)
        py = lerp(y, ty, u) - math.sin(u * math.pi) * 90
        a = min(1, u * 5) * (1 - u)
        put(c, surf, px, py, 0.7 + 0.3 * u, a)


# ------------------------------------------------------------------ scenes
def b1(c, t):
    z = lerp(1.55, 1.75, ease(t / 4.5))
    cx, cy = 820, 1060
    c.save()
    camera(c, cx, cy, z)
    shelter(c)
    OD.puppy_bounce(c, t)
    bean_curl(c, CORNER_X, t, face=1)
    OD.kennel_front(c, K1, OD.CARD_PUP)
    OD.kennel_front(c, K2, CARD_BEAN)
    c.restore()
    bx, by = scr(CORNER_X, KF - 90, cx, cy, z)
    shiver_marks(c, bx, by, t, 1.4)
    label_at(c, t, LAB[0], 560, 1400, bx - 40, by + 40, t0=0.8)
    overlay(c, t, CAP[0], cap_y=CAPY)


def b2(c, t):
    z = 1.15
    cx, cy = 640, 1000
    c.save()
    camera(c, cx, cy, z)
    shelter(c)
    OD.puppy_bounce(c, t)
    bean_curl(c, CORNER_X, t, face=1)
    OD.kennel_front(c, K1, OD.CARD_PUP)
    OD.kennel_front(c, K2, CARD_BEAN)
    fx = lerp(1250, -300, t / 4.5)
    adult(c, fx, FEET, t, OD.FAM2, walk=True, face=-1, mood="happy")
    adult(c, fx + 200, FEET, t, OD.FAM1, walk=True, face=-1, mood="laugh", ph0=0.6)
    kid(c, fx + 380, FEET, t, LS.ROSIE, walk=True, face=-1, mood="laugh", ph0=1.2)
    c.restore()
    shiver_marks(c, CORNER_X, KF - 60, t, 1.0)
    overlay(c, t, CAP[1], cap_y=CAPY)


def b3(c, t):
    z = lerp(1.25, 1.35, ease(t / 4.5))
    cx, cy = 660, 1180
    c.save()
    camera(c, cx, cy, z)
    shelter(c)
    OD.puppy_bounce(c, t)
    bean_curl(c, CORNER_X, t, face=1 if t < 3.0 else -1, shiver=t < 3.0)
    OD.kennel_front(c, K1, OD.CARD_PUP)
    OD.kennel_front(c, K2, CARD_BEAN)
    mx = lerp(-200, 330, ease(min(1, t / 2.0)))
    adult(c, mx, FEET + 60, t, MOM, walk=t < 2.0, face=1, mood="happy")
    if t < 2.0:
        ax = lerp(-40, SIT_X, ease(t / 2.0))
        hh = kid(c, ax, FEET + 30, t, AVA, walk=True, face=1, mood="happy", ph0=0.4)
        book(c, hh[1][0] + 4, hh[1][1] + 10, 0.6, t, closed=True)
    else:
        reader(c, SIT_X, SIT_F, t, AVA, face=1, mood="happy")
    c.restore()
    ax_s, ay_s = scr(SIT_X if t >= 2.0 else lerp(-40, SIT_X, ease(t / 2.0)), FEET - 330, cx, cy, z)
    label_at(c, t, LAB[1], 330, 760, ax_s - 30, ay_s - 40, t0=2.1)
    overlay(c, t, CAP[2], cap_y=CAPY)


def b4(c, t):
    z = lerp(1.3, 1.4, ease(t / 4.5))
    cx, cy = 720, 1170
    c.save()
    camera(c, cx, cy, z)
    shelter(c)
    k = ease(t / 4.5)
    bean_curl(c, lerp(CORNER_X, 790, k), t, face=-1, lift=lerp(0.0, 0.9, k), shiver=k < 0.35)
    OD.kennel_front(c, K2, CARD_BEAN)
    hh = reader(c, SIT_X, SIT_F, t, AVA, face=1, mood="laugh" if int(t * 1.2) % 2 else "happy")
    c.restore()
    bx, by = scr((hh[0][0] + hh[1][0]) / 2, hh[0][1] - 40, cx, cy, z)
    tx, ty = scr(lerp(CORNER_X, 790, k), KF - 150, cx, cy, z)
    letters(c, bx, by, t, tx, ty)
    day_tiles(c, t, y=190)
    overlay(c, t, CAP[3], cap_y=CAPY)


def b5(c, t):
    z = lerp(1.55, 1.65, ease(t / 4.5))
    cx, cy = 700, 1200
    c.save()
    camera(c, cx, cy, z)
    shelter(c)
    walk_k = ease(min(1, t / 1.4))
    bx = lerp(900, 735, walk_k)
    bean_stand(c, bx, t, face=-1, mood="happy", walk=walk_k < 1, s=0.7)
    OD.kennel_front(c, K2, CARD_BEAN)
    book(c, SIT_X - 170, SIT_F - 14, 0.6, t, closed=True)
    reader(c, SIT_X - 20, SIT_F, t, AVA, face=1, mood="open" if t < 1.6 else "laugh", pose="reach",
           with_book=False)
    c.restore()
    if t > 1.6:
        hearts_up(c, t - 1.6, 1150, 4, 6, 560, 900)
    tx, ty = scr(bx + 60, KF - 110, cx, cy, z)
    label_at(c, t, LAB[2], 900, 640, tx + 10, ty - 20, t0=1.5)
    overlay(c, t, CAP[4], cap_y=CAPY)


def b6(c, t):
    z = lerp(1.2, 1.3, ease(t / 4.5))
    cx, cy = 560, 1170
    c.save()
    camera(c, cx, cy, z)
    shelter(c)
    OD.puppy_bounce(c, t)
    OD.kennel_front(c, K1, OD.CARD_PUP)
    OD.kennel_front(c, K2, CARD_ADOPT if t > 1.6 else CARD_BEAN, open_=1.0)
    adult(c, 240, FEET + 40, t, MOM, face=1, mood="laugh")
    kid(c, 480, FEET + 40, t, AVA, pose="cheer" if t > 1.6 else "reach", face=1, mood="laugh")
    bean_stand(c, 700, t, face=-1, mood="happy", hop=abs(math.sin(t * 6)) * 30, s=0.85, y=FEET + 40)
    c.restore()
    pop(c, SAY, 430, 700, t, 0.5)
    if t > 1.6:
        hearts_up(c, t - 1.6, 1300, 9, 10, 250, 900)
    overlay(c, t, CAP[5], cap_y=CAPY)


def b7(c, t):
    z = lerp(1.25, 1.15, ease(t / 5.0))
    cx, cy = 560, 1280
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(OD.ROOM, 0, 0)
    c.paint()
    bx, by = 740, 1520
    OD.dog_bed(c, bx, by)
    OD.dog_lie(c, bx - 10, by - 40, t, s=0.85, face=-1, cols=BEAN, lift=0.55, wag=True, sleepy=False,
               collar="#E63946")
    OD.dog_bed(c, bx, by, front=True)
    hh = reader(c, 420, 1560, t, AVA_PJ, face=1, mood="happy")
    c.restore()
    hearts_up(c, t, 1300, 8, 14, 200, 950)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    cap([("THIS PUPPY WAS TOO", WHT), ("SCARED TO COME OUT*", YEL)]),
    cap([("SHE HID FROM", WHT), ("EVERYONE*", YEL)]),
    cap([("THEN AVA, 8, SAT", WHT), ("DOWN WITH A BOOK*", YEL)]),
    cap([("SHE READ TO HER", WHT), ("EVERY SINGLE DAY*", YEL)]),
    cap([("ON DAY 5, BEAN", WHT), ("CAME TO SAY HI*", YEL)]),
    cap([("THEN MOM SAID", WHT), ("THE BEST WORDS*", YEL)]),
    cap([("NOW SHE READS TO", WHT), ("BEAN EVERY NIGHT*", YEL)]),
]
LAB = [label_img("*bean, 1*"), label_img("*ava, 8*"), label_img("*first wag*")]

SCENES = [("b1", 4.5, b1), ("b2", 4.0, b2), ("b3", 4.5, b3), ("b4", 4.5, b4), ("b5", 4.5, b5),
          ("b6", 4.5, b6), ("b7", 5.0, b7)]

MUSIC = dict(bpm=76, dur=32.0,
             prog=[[64, 67, 71, 76], [60, 64, 67, 72], [62, 66, 69, 74], [59, 62, 66, 71]],
             mel=[79, 78, 76, 74, 76, 78, 79, 81, 79, 76, 74, 72, 71, 72, 74, 76,
                  74, 76, 78, 81, 78, 76, 74, 78, 76, 74, 71, 74, 76, 74, 71, 69])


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


AVA_PJ = dict(AVA, shirt="#FFC8DD", stripe="#FFFFFF", pants="#A2D2FF")
CARD_BEAN = text_surface("BEAN, 1", 40, "#3D405B", path=HAND)
CARD_ADOPT = OD.CARD_ADOPT
DAY_TXT = [text_surface(d, 44, "#2B2D42") for d in ["MON", "TUE", "WED", "THU", "FRI"]]
LETTERS = [text_surface(ch, 46, col, path=HAND) for ch, col in
           (("a", "#E63946"), ("b", "#4D96FF"), ("c", "#2EC4B6"), ("\u2665", "#FF6B8B"), ("d", "#FFB703"))]
SAY = bubble("Let's take her home!", size=52)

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
