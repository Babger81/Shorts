"""Story: he gave his balloon to the crying girl.
Leo, 7, is so proud of his red balloon at the park. Then little Nia, 4, lets go of hers and it floats
away - she can't stop crying. Leo looks at his own balloon... walks over and says "you can have mine!"
Her whole face lights up. The balloon man saw it all and gives Leo the biggest bunch he has.
Kindness always floats back.
Usage: python3 he-gave-her-his-balloon.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_balloon")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "he-gave-her-his-balloon"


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

CAPY = 1680
FEET = 1380

LEO = dict(skin="#F1C27D", hair="#6B4226", shirt="#4D96FF", stripe="#BDE0FE", pants="#3D405B", boy=True)
NIA = dict(skin="#8D5524", hair="#1B1212", shirt="#FF8FA3", stripe="#FFFFFF", pants="#7B6CD9", bow="#FFE135")
BOB = dict(skin="#E0AC69", hair="#4A2C2A", shirt="#E76F51", pants="#2F3E46", moustache=True, style="short")
BCOLS = ["#E63946", "#FFD166", "#4D96FF", "#2EC4B6", "#B388EB", "#FF8FA3", "#90BE6D"]


# ------------------------------------------------------------------ balloons
def balloon(c, hx_, hy_, bx, by, col, s=1.0, t=0.0, slack=1.0):
    """string from hand (hx_, hy_) to the knot under a balloon centred at (bx, by)."""
    ky = by + 74 * s
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, "#4A4E69", 0.85)
    c.set_line_width(3)
    mx, my = (hx_ + bx) / 2, (hy_ + ky) / 2
    c.move_to(bx, ky)
    c.curve_to(mx + math.sin(t * 3) * 18 * slack, my - 20, mx - math.sin(t * 3) * 14 * slack, my + 20, hx_, hy_)
    c.stroke()
    c.save()
    c.translate(bx, by)
    c.scale(58 * s, 72 * s)
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()
    src(c, col)
    c.fill()
    c.save()
    c.translate(bx - 20 * s, by - 26 * s)
    c.rotate(-0.5)
    c.scale(11 * s, 22 * s)
    c.arc(0, 0, 1, 0, 2 * math.pi)
    c.restore()
    src(c, "#FFFFFF", 0.55)
    c.fill()
    src(c, col)
    c.move_to(bx, ky - 6 * s)
    c.line_to(bx - 9 * s, ky + 8 * s)
    c.line_to(bx + 9 * s, ky + 8 * s)
    c.close_path()
    c.fill()


def balloon_float(c, x, y, col, s, t):
    """free balloon with dangling string"""
    ky = y + 74 * s
    src(c, "#4A4E69", 0.85)
    c.set_line_width(3)
    c.move_to(x, ky)
    for i in range(1, 9):
        c.line_to(x + math.sin(t * 5 + i * 0.8) * 10 * s, ky + i * 22 * s)
    c.stroke()
    balloon(c, x, ky, x, y, col, s, t, 0)


def bunch(c, hx_, hy_, t, s=1.0, cols=BCOLS, n=7, seed=3, top=-470):
    r = random.Random(seed)
    pts = []
    for i in range(n):
        ang = -math.pi / 2 + (i - (n - 1) / 2) * 0.32
        d = r.uniform(0.85, 1.05) * -top * s
        pts.append((hx_ + math.cos(ang) * d * 0.75 + math.sin(t * 1.6 + i) * 6 * s,
                    hy_ + math.sin(ang) * d + math.cos(t * 1.3 + i) * 5 * s, cols[i % len(cols)]))
    pts.sort(key=lambda p: -p[1])  # lower ones last -> drawn in front
    for bx, by, col in pts[::-1]:
        balloon(c, hx_, hy_, bx, by, col, s * 0.9, t, 0.4)


def world(c):
    c.set_source_surface(R.BG_D, 0, 0)
    c.paint()


# ------------------------------------------------------------------ scenes
LEO_X, NIA_X = 330, 760


def b1(c, t):
    z = lerp(1.15, 1.3, ease(t / 4.5))
    cx, cy = 430, 1030
    c.save()
    camera(c, cx, cy, z)
    world(c)
    h = kid(c, LEO_X, FEET, t, LEO, face=1, mood="laugh" if (t % 2) < 1 else "happy")
    hx_, hy_ = h[1]
    balloon(c, hx_, hy_, hx_ + 30 + math.sin(t * 1.5) * 12, FEET - 520 + math.sin(t * 2) * 8, "#E63946", 1.15, t)
    c.restore()
    lx, ly = scr(LEO_X - 40, FEET - 360, cx, cy, z)
    label_at(c, t, LAB[0], 260, 560, lx, ly - 10)
    overlay(c, t, CAP[0], cap_y=CAPY)


def b2(c, t):
    z = 1.2
    cx, cy = 700, 980
    c.save()
    camera(c, cx, cy, z)
    world(c)
    slip = 1.2
    up = t > slip
    h = kid(c, NIA_X, FEET, t, NIA, s=0.78, face=-1, pose="cheer" if up else "stand",
            mood="open" if up else "happy")
    hx_, hy_ = h[1] if not up else h[1]
    if not up:
        balloon(c, hx_, hy_, hx_ + 20 + math.sin(t * 1.7) * 10, FEET - 430, "#FFD166", 1.0, t)
    c.restore()
    if up:
        u = t - slip
        bx0, by0 = scr(h[1][0] + 20, FEET - 430, cx, cy, z)
        by = by0 - u * u * 70 - u * 160
        bx = bx0 + math.sin(u * 2) * 60 + u * 30
        balloon_float(c, bx, by, "#FFD166", 1.2 * max(0.45, 1 - u * 0.15), t)
    lx, ly = scr(NIA_X - 20, FEET - 250, cx, cy, z)
    label_at(c, t, LAB[1], 330, 860, lx - 70, ly - 70, t0=0.5)
    overlay(c, t, CAP[1], cap_y=CAPY)


def b3(c, t):
    z = lerp(1.45, 1.6, ease(t / 4))
    cx, cy = 560, 1040
    c.save()
    camera(c, cx, cy, z)
    world(c)
    look = t > 1.4
    h = kid(c, 430, FEET, t, LEO, face=1 if not look else 0, mood="worried")
    hx_, hy_ = h[1]
    balloon(c, hx_, hy_, hx_ + 26 + math.sin(t * 1.5) * 10, FEET - 520, "#E63946", 1.15, t)
    kid(c, 720, FEET, t, NIA, s=0.78, face=-1, mood="sad")
    c.restore()
    if look:  # little "..." thought
        a = min(1, (t - 1.4) / 0.3)
        px, py = scr(430, FEET - 430, cx, cy, z)
        for i in range(3):
            circ(c, px - 40 + i * 40, py - 40 - i * 18, 12 + i * 3, "#FFFFFF", a * (0.6 + 0.4 * ((t * 3 - i) % 3 < 2)))
    nx, ny = scr(720, FEET - 300, cx, cy, z)
    label_at(c, t, LAB[2], 830, 700, nx + 30, ny - 40, t0=0.6)
    overlay(c, t, CAP[2], cap_y=CAPY)


def b4(c, t):
    z = 1.35
    cx, cy = 560, 1040
    c.save()
    camera(c, cx, cy, z)
    world(c)
    k = ease(t / 2.0)
    lx = lerp(330, 560, k)
    walking = t < 2.0
    give = t > 2.0
    hand = t > 3.0
    hn = kid(c, 760, FEET, t, NIA, s=0.78, face=-1, mood="sad" if not hand else "open",
             pose="reach" if give else "stand")
    hl = kid(c, lx, FEET, t, LEO, face=1, walk=walking, pose="reach" if give and not hand else "stand",
             mood="happy")
    if not hand:
        hx_, hy_ = hl[0] if give else hl[1]
        balloon(c, hx_, hy_, hx_ + 40 + math.sin(t * 1.5) * 10, FEET - 540, "#E63946", 1.15, t)
    else:
        hx_, hy_ = hn[0]
        balloon(c, hx_, hy_, hx_ - 10 + math.sin(t * 1.5) * 10, FEET - 520, "#E63946", 1.15, t)
    c.restore()
    if t > 1.8:
        bx, by = scr(lx, FEET - 470, cx, cy, z)
        pop(c, SAY, 330, 790, t, 1.8)
    overlay(c, t, CAP[3], cap_y=CAPY)


def b5(c, t):
    z = lerp(1.9, 2.1, ease(t / 4.5))
    cx, cy = 700, 1150
    c.save()
    camera(c, cx, cy, z)
    world(c)
    hn = kid(c, 720, FEET, t, NIA, s=0.78, face=-1, pose="jump", mood="laugh")
    hx_, hy_ = hn[0]
    balloon(c, hx_, hy_, hx_ - 30 + math.sin(t * 2) * 14, hy_ - 230, "#E63946", 1.0, t)
    kid(c, 500, FEET, t, LEO, face=1, mood="happy")
    c.restore()
    hearts_up(c, t, y0=1350, n=9)
    overlay(c, t, CAP[4], cap_y=CAPY)


def b6(c, t):
    z = 1.15
    cx, cy = 600, 1000
    c.save()
    camera(c, cx, cy, z)
    world(c)
    kid(c, 330, FEET, t, LEO, face=1, mood="happy" if t < 3 else "open")
    hn = kid(c, 470, FEET, t, NIA, s=0.78, face=1, mood="happy")
    hx_, hy_ = hn[1]
    balloon(c, hx_, hy_, hx_ + 10 + math.sin(t * 1.5) * 10, FEET - 440, "#E63946", 1.0, t)
    bx = lerp(1150, 720, ease(t / 2.4))
    hb = adult(c, bx, FEET + 10, t, BOB, walk=t < 2.4, face=-1, pose="cup", mood="happy")
    hx2, hy2 = hb[1]
    bunch(c, hx2, hy2, t, s=1.0, n=7, top=-560)
    c.restore()
    px, py = scr(bx + 50, FEET - 440, cx, cy, z)
    label_at(c, t, LAB[5], 930, 1240, px + 20, py + 10, t0=1.0)
    overlay(c, t, CAP[5], cap_y=CAPY)


def b7(c, t):
    z = lerp(1.25, 1.12, ease(t / 5))
    cx, cy = 560, 980
    c.save()
    camera(c, cx, cy, z)
    world(c)
    hl = kid(c, 420, FEET, t, LEO, face=1, pose="jump", mood="laugh")
    bunch(c, hl[1][0], hl[1][1], t, s=1.0, n=6, seed=5, cols=["#E63946", "#FFD166", "#4D96FF", "#2EC4B6",
                                                           "#B388EB", "#90BE6D"])
    hn = kid(c, 680, FEET, t, NIA, s=0.78, face=-1, pose="jump", mood="laugh", ph0=1.3)
    balloon(c, hn[0][0], hn[0][1], hn[0][0] + 10 + math.sin(t * 2) * 12, hn[0][1] - 240, "#E63946", 1.0, t)
    adult(c, 900, FEET + 10, t, BOB, face=-1, mood="laugh")
    c.restore()
    hearts_up(c, t, y0=1250, n=8, seed=8)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("LEO WAS SO PROUD", WHT), ("OF HIS RED BALLOON*", YEL)], size=78),
    caption_img([("THEN A LITTLE GIRL'S", WHT), ("BALLOON FLEW AWAY*", YEL)], size=76),
    caption_img([("LEO LOOKED AT", WHT), ("HIS OWN BALLOON*", YEL)]),
    caption_img([("SO HE WALKED OVER", WHT), ("AND GAVE IT TO HER*", YEL)], size=76),
    caption_img([("HER WHOLE FACE", WHT), ("LIT UP*", YEL)]),
    caption_img([("BUT THE BALLOON MAN", WHT), ("SAW IT ALL*", YEL)], size=78),
    caption_img([("KINDNESS ALWAYS", WHT), ("FLOATS BACK*", YEL)], size=86),
]
LAB = [label_img("*leo, 7*"), label_img("*nia, 4*"), label_img("*heartbroken*"), None, None,
       label_img("*mr. bo*"), None]

SCENES = [("b1", 4.5, b1), ("b2", 4.5, b2), ("b3", 4.0, b3), ("b4", 4.5, b4), ("b5", 4.5, b5),
          ("b6", 4.5, b6), ("b7", 5.0, b7)]

MUSIC = dict(bpm=92, dur=31.5,
             prog=[[48, 52, 55, 60], [57, 60, 64, 69], [53, 57, 60, 65], [55, 59, 62, 67]],
             mel=[79, 76, 77, 79, 81, 79, 76, 74, 76, 72, 74, 76, 77, 76, 72, 69,
                  72, 74, 76, 77, 76, 74, 72, 74, 74, 76, 77, 79, 77, 74, 72, 71])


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


SAY = bubble("You can have mine!", size=54)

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
