"""Story: she held his hands until he could skate.
At the frozen pond everyone glides around except Sam, 7, who clings to the wooden rail. He tries and falls
again and again while the others zoom past. Lily, 9, skates over: "hold my hands!" She skates backwards
and pulls him along all afternoon, then gently lets go... and Sam is skating all by himself. Now they skate
together every weekend.
Usage: python3 she-taught-him-to-skate.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_skate")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-taught-him-to-skate"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


SL = _load("he-shared-his-sled")  # winter_kid(), sit_kid(), bubble(), pop()
LS, SW = SL.LS, SL.SW
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, hearts_up, label_at, scr, confetti = LS.kid, LS.hearts_up, LS.label_at, LS.scr, LS.confetti
winter_kid, sit_kid, bubble, pop = SL.winter_kid, SL.sit_kid, SL.bubble, SL.pop

CAPY = 1700
FEET = 1470
GY = 1150
SAM = dict(skin="#C68642", hair="#1B1212", shirt="#4D96FF", stripe="#FFFFFF", pants="#3D405B", boy=True)
LILY = dict(skin="#F6C89F", hair="#C8553D", shirt="#9B5DE5", stripe="#FFD6FF", pants="#2B2D42", bow="#FFE135")
SAM_HAT, LILY_HAT = "#FFB703", "#FF6B8B"
CROWD = [(SL.OTHERS[0], "#E63946"), (SL.OTHERS[1], "#2EC4B6"), (SL.OTHERS[2], "#FFE135")]


# ------------------------------------------------------------------ background
def pond_bg(kind="day"):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    if kind == "eve":
        sky = [(0, "#F28F79"), (0.55, "#F7B58B"), (1, "#FCE1C2")]
        sun = (300, 900, "#FFE0A3")
    else:
        sky = [(0, "#8EC5EA"), (0.6, "#CDE7F7"), (1, "#EEF7FD")]
        sun = (840, 330, "#FFF6C8")
    g = cairo.LinearGradient(0, 0, 0, GY)
    for o, col in sky:
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    rg = cairo.RadialGradient(sun[0], sun[1], 30, sun[0], sun[1], 400)
    rg.add_color_stop_rgba(0, *hx(sun[2], 0.9))
    rg.add_color_stop_rgba(1, *hx(sun[2], 0))
    c.set_source(rg)
    c.paint()
    circ(c, sun[0], sun[1], 80, sun[2])
    for i, col in enumerate(("#DCE8F3", "#EAF2F9")):
        y0 = 930 + i * 80
        c.move_to(0, GY); c.line_to(0, y0)
        c.curve_to(320, y0 - 110 + i * 30, 680, y0 + 50, W, y0 - 80)
        c.line_to(W, GY); c.close_path()
        src(c, col); c.fill()
    for x, h in ((70, 360), (170, 280), (900, 340), (1010, 400), (620, 230)):
        SW.pine(c, x, GY + 10, h)
    # snow field
    src(c, "#F5F9FD")
    c.rectangle(0, GY, W, H - GY)
    c.fill()
    # ice
    cx, cy, rx, ry = 540, 1440, 820, 330
    c.save(); c.translate(cx, cy); c.scale(1, ry / rx); c.arc(0, 0, rx + 26, 0, 2 * math.pi); c.restore()
    src(c, "#D6E6F2"); c.fill()
    c.save(); c.translate(cx, cy); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 2 * math.pi); c.restore()
    g = cairo.LinearGradient(0, cy - ry, 0, cy + ry)
    ice = ("#A9D8F0", "#CBEAF8") if kind == "day" else ("#E9B9B5", "#F6D7C8")
    g.add_color_stop_rgba(0, *hx(ice[0]))
    g.add_color_stop_rgba(1, *hx(ice[1]))
    c.set_source(g)
    c.fill()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, "#FFFFFF", 0.55)
    for x0, y0, l in ((180, 1240, 160), (640, 1270, 220), (380, 1600, 180), (820, 1560, 140), (90, 1450, 90)):
        c.set_line_width(8)
        c.move_to(x0, y0); c.line_to(x0 + l, y0 - l * 0.18); c.stroke()
        c.set_line_width(4)
        c.move_to(x0 + 20, y0 + 18); c.line_to(x0 + l * 0.6, y0 + 18 - l * 0.11); c.stroke()
    # skate marks
    src(c, "#FFFFFF", 0.35)
    c.set_line_width(3)
    for k in range(4):
        c.save(); c.translate(cx, cy + 10); c.scale(1, 0.33)
        c.arc(0, 0, 360 + k * 70, math.pi * (1.1 + k * 0.1), math.pi * (1.6 + k * 0.1))
        c.restore(); c.stroke()
    return s


def rail(c, x0, x1, feet):
    """little wooden rail at the pond edge; top rail at feet-200"""
    src(c, "#7A4E33")
    for x in range(int(x0), int(x1) + 1, 110):
        rr(c, x - 12, feet - 250, 24, 260, 8); c.fill()
    src(c, "#A0693F")
    rr(c, x0 - 30, feet - 214, x1 - x0 + 60, 30, 12); c.fill()
    rr(c, x0 - 30, feet - 120, x1 - x0 + 60, 26, 12); c.fill()
    src(c, "#FFFFFF")
    rr(c, x0 - 34, feet - 226, x1 - x0 + 68, 16, 8); c.fill()


def blades(c, x, feet, s=1.0, face=1, spread=20):
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        bx = x + sd * spread * s
        src(c, "#9AA5B1")
        c.set_line_width(5 * s)
        c.move_to(bx - 14 * s, feet); c.line_to(bx - 14 * s, feet + 12 * s)
        c.move_to(bx + 14 * s, feet); c.line_to(bx + 14 * s, feet + 12 * s)
        c.stroke()
        src(c, "#DDE3E8")
        c.set_line_width(7 * s)
        c.move_to(bx - 34 * s, feet + 14 * s); c.line_to(bx + 28 * s, feet + 14 * s)
        c.curve_to(bx + 38 * s, feet + 14 * s, bx + 40 * s, feet + 4 * s, bx + 36 * s, feet)
        c.stroke()


def skater(c, x, feet, t, L, hat, face=1, lean=0.0, s=1.0, **kw):
    c.save()
    c.translate(x, feet)
    c.rotate(lean)
    c.translate(-x, -feet)
    h = winter_kid(c, x, feet, t, L, hat, s=s, face=face, **kw)
    blades(c, x, feet, s, face)
    c.restore()
    return h


def crowd(c, t, n=3, speed=1.0, cheer=False):
    for i in range(n):
        L, hat = CROWD[i]
        f = FEET - 150 - i * 40
        if cheer:
            x = 250 + i * 300
            skater(c, x, f, t, L, hat, face=0, s=0.72, pose="cheer", mood="laugh", ph0=i)
        else:
            x = (120 + i * 380 + t * 260 * speed) % (W + 300) - 150
            skater(c, x, f, t, L, hat, face=1, s=0.72, lean=0.12, mood="laugh")


def bump_stars(c, x, y, t):
    for k in range(3):
        ang = t * 3 + k * 2.1
        sx, sy = x + math.cos(ang) * 70, y + math.sin(ang) * 22
        src(c, "#FFE135")
        c.save(); c.translate(sx, sy); c.rotate(ang)
        c.move_to(0, -16)
        for j in range(1, 10):
            r = 16 if j % 2 == 0 else 7
            a = j * math.pi / 5
            c.line_to(math.sin(a) * r, -math.cos(a) * r)
        c.close_path(); c.fill()
        c.restore()


def speed_lines(c, x, y, t, a=1.0):
    src(c, "#FFFFFF", 0.8 * a)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_width(7)
    for k in range(3):
        l = 70 + 30 * math.sin(t * 9 + k)
        c.move_to(x - 40, y - 60 - k * 50); c.line_to(x - 40 - l, y - 60 - k * 50); c.stroke()


def world(c, bg=None):
    c.set_source_surface(bg or BG, 0, 0)
    c.paint()


SNOW = SW.Snow(30, 6)


# ------------------------------------------------------------------ scenes
def k1(c, t):
    z = lerp(1.1, 1.25, ease(t / 4.5))
    cx, cy = 480, 1260
    c.save()
    camera(c, cx, cy, z)
    world(c)
    crowd(c, t)
    rail(c, 40, 260, FEET)
    skater(c, 360, FEET, t, SAM, SAM_HAT, face=-1, lean=math.sin(t * 5) * 0.05, pose="reach", mood="worried")
    c.restore()
    SNOW.draw(c, t)
    sx, sy = scr(360, FEET - 380, cx, cy, z)
    label_at(c, t, LAB[0], 640, 520, sx + 40, sy - 20)
    overlay(c, t, CAP[0], cap_y=CAPY)


def k2(c, t):
    z = 1.3
    cx, cy = 520, 1260
    c.save()
    camera(c, cx, cy, z)
    world(c)
    crowd(c, t + 3, speed=1.5)
    rail(c, 40, 260, FEET)
    fall = 1.5
    if t < fall:
        x = lerp(360, 470, ease(t / fall))
        skater(c, x, FEET, t, SAM, SAM_HAT, face=1, lean=math.sin(t * 11) * 0.22, pose="cheer", mood="worried")
    else:
        sit_kid(c, 470, FEET + 4, t, SAM, SAM_HAT, face=1, mood="sad")
        blades(c, 470 + 104, FEET - 4, 0.8, 1, spread=6)
        bump_stars(c, 470, FEET - 380, t)
    c.restore()
    SNOW.draw(c, t + 4)
    if t >= fall:
        sx, sy = scr(470 + 100, FEET - 30, cx, cy, z)
        put(c, BUMP, sx + 150, sy - 120, 0.6 + 0.4 * back_out((t - fall) / 0.25), min(1, (t - fall) / 0.1))
    overlay(c, t, CAP[1], cap_y=CAPY)


def k3(c, t):
    z = 1.3
    cx, cy = 560, 1260
    c.save()
    camera(c, cx, cy, z)
    world(c)
    crowd(c, t + 6)
    rail(c, 40, 260, FEET)
    sit_kid(c, 430, FEET + 4, t, SAM, SAM_HAT, face=1, mood="sad" if t < 2.2 else "open")
    blades(c, 430 + 104, FEET - 4, 0.8, 1, spread=6)
    k = ease(t / 1.5)
    lx = lerp(1150, 760, k)
    skater(c, lx, FEET, t, LILY, LILY_HAT, face=-1, lean=-0.12 * (1 - k), pose="reach" if t > 1.5 else "stand",
           mood="happy")
    c.restore()
    if t < 1.5:
        sx, sy = scr(lx + 60, FEET, cx, cy, z)
        speed_lines(c, sx + 140, sy, t, 1 - k)
    SNOW.draw(c, t + 8)
    pop(c, SAY, 640, 560, t, 1.7)
    lsx, lsy = scr(lx, FEET - 380, cx, cy, z)
    label_at(c, t, LAB[2], 880, 760, lsx + 40, lsy - 10, t0=1.0)
    overlay(c, t, CAP[2], cap_y=CAPY)


def pair(c, t, x, gap=200, sam_mood="open", lily_mood="laugh", wob=0.06):
    skater(c, x + gap, FEET, t, LILY, LILY_HAT, face=-1, pose="reach", mood=lily_mood, lean=0.05)
    skater(c, x, FEET, t, SAM, SAM_HAT, face=1, pose="reach", mood=sam_mood, lean=math.sin(t * 6) * wob)


def k4(c, t):
    x = lerp(160, 560, ease(t / 4.5))
    z = 1.35
    cx, cy = x + 100, 1260
    c.save()
    camera(c, cx, cy, z)
    world(c)
    crowd(c, t + 9, speed=0.6)
    pair(c, t, x, sam_mood="open" if t < 2 else "happy")
    c.restore()
    SNOW.draw(c, t + 12)
    overlay(c, t, CAP[3], cap_y=CAPY)


def k5(c, t):
    let = 1.4
    z = 1.3
    cx, cy = 560, 1260
    c.save()
    camera(c, cx, cy, z)
    world(c)
    crowd(c, t + 13, speed=0.6)
    sx = lerp(300, 620, ease(t / 4.0))
    if t < let:
        pair(c, t, sx, sam_mood="happy")
    else:
        u = ease((t - let) / 1.2)
        lx = sx + 200 + lerp(0, 70, u)
        skater(c, lx, FEET - 110 * u, t, LILY, LILY_HAT, face=-1, s=1 - 0.08 * u, pose="poster", mood="happy")
        skater(c, sx, FEET, t, SAM, SAM_HAT, face=1, pose="reach", mood="worried" if t < 2.6 else "open",
               lean=math.sin(t * 7) * 0.08)
    c.restore()
    SNOW.draw(c, t + 16)
    overlay(c, t, CAP[4], cap_y=CAPY)


def k6(c, t):
    z = lerp(1.3, 1.2, ease(t / 4.5))
    cx, cy = 540, 1260
    c.save()
    camera(c, cx, cy, z)
    world(c)
    crowd(c, t, cheer=True)
    skater(c, 190, FEET - 40, t, LILY, LILY_HAT, face=1, pose="cheer", mood="laugh")
    x = lerp(320, 860, ease(t / 4.5))
    skater(c, x, FEET + 20, t, SAM, SAM_HAT, face=1, pose="cheer", mood="laugh", lean=0.1)
    c.restore()
    sx_, sy_ = scr(x, FEET + 20, cx, cy, z)
    speed_lines(c, sx_ - 40, sy_ - 40, t)
    confetti(c, t, seed=7)
    overlay(c, t, CAP[5], cap_y=CAPY)


def k7(c, t):
    z = lerp(1.45, 1.2, ease(t / 5.5))
    x = lerp(330, 470, ease(t / 5.5))
    cx, cy = 540, 1250
    c.save()
    camera(c, cx, cy, z)
    world(c, BG_E)
    skater(c, x, FEET, t, SAM, SAM_HAT, face=1, mood="laugh", lean=0.08)
    skater(c, x + 120, FEET, t, LILY, LILY_HAT, face=1, mood="laugh", lean=0.08)
    c.restore()
    hearts_up(c, t, y0=1200, n=10, seed=11)
    SNOW.draw(c, t + 20)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("EVERYONE COULD", WHT), ("SKATE EXCEPT", WHT), ("LITTLE SAM*", YEL)]),
    caption_img([("HE FELL AGAIN", WHT), ("AND AGAIN*", YEL)]),
    caption_img([("THEN LILY", WHT), ("SKATED OVER*", YEL)]),
    caption_img([("SHE HELD HIS HANDS", WHT), ("ALL AFTERNOON*", YEL)], size=80),
    caption_img([("THEN SHE", WHT), ("LET GO...*", YEL)]),
    caption_img([("HE WAS SKATING", WHT), ("ALL BY HIMSELF*", YEL)]),
    caption_img([("NOW THEY SKATE", WHT), ("EVERY WEEKEND*", YEL)]),
]
LAB = [label_img("*sam, 7*"), None, label_img("*lily, 9*"), None, None, None, None]

SCENES = [("k1", 4.5, k1), ("k2", 4.0, k2), ("k3", 4.0, k3), ("k4", 4.5, k4), ("k5", 4.0, k5),
          ("k6", 4.5, k6), ("k7", 5.5, k7)]

MUSIC = dict(bpm=92, dur=31.5,
             prog=[[50, 54, 57, 62], [55, 59, 62, 67], [47, 50, 54, 59], [57, 61, 64, 69]],
             mel=[74, 76, 78, 81, 78, 76, 74, 73, 71, 74, 79, 78, 76, 74, 76, 78,
                  78, 76, 74, 76, 78, 81, 83, 81, 81, 78, 76, 74, 73, 74, 76, 74])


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


BG = pond_bg("day")
BG_E = pond_bg("eve")
SAY = bubble("Hold my hands!", size=56, tail="right")
BUMP = label_img("*bump!*", 56)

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
