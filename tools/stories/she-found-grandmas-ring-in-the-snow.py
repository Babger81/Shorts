"""Story: she found grandma's ring in the snow.
Grandma Ida, 79, shovels her path and then notices her ring is gone - she had worn it for 50 years.
Granddaughter Nell, 8, has an idea: she grabs a kitchen sieve, "I'll find it, Grandma!", and sifts the
whole snow pile for hours until something sparkles. Grandma cries happy tears, and now she calls Nell
her little treasure.
Usage: python3 she-found-grandmas-ring-in-the-snow.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_ring")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-found-grandmas-ring-in-the-snow"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


SL = _load("he-shared-his-sled")  # winter_kid(), beanie(), bubble(), pop()
LS, SW = SL.LS, SL.SW
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr = LS.kid, LS.adult, LS.hearts_up, LS.label_at, LS.scr
winter_kid, bubble, pop = SL.winter_kid, SL.bubble, SL.pop

CAPY = 1700
FEET = 1490
GRAN = dict(skin="#F1C27D", hair="#E8E8E8", shirt="#7B2CBF", pants="#4A4E69", style="bun", glasses=True)
NELL = dict(skin="#E0AC69", hair="#3B2A20", shirt="#FF6B8B", stripe="#FFFFFF", pants="#3D405B", bow="#FFE135")
NELL_HAT = "#2EC4B6"
PILE_X = 600


# ------------------------------------------------------------------ props
def scarf(c, x, y, w, col, t, side=1):
    """y = neck line"""
    src(c, col)
    rr(c, x - w / 2, y - 14, w, 30, 14)
    c.fill()
    sw = math.sin(t * 3) * 4
    rr(c, x + side * w * 0.22 - 14 + sw, y, 28, 80, 12)
    c.fill()
    src(c, "#FFFFFF", 0.6)
    c.rectangle(x + side * w * 0.22 - 14 + sw, y + 56, 28, 8)
    c.fill()


def gran(c, x, t, face=0, mood="happy", pose="stand", sad=False):
    h = adult(c, x, FEET, t, GRAN, face=face, mood=mood, pose=pose)
    scarf(c, x, FEET - 362, 120, "#FFB703", t, side=-1 if face >= 0 else 1)
    if sad:
        ex, hy = x + face * 8, FEET - 430
        src(c, "#BDBDBD")
        c.set_line_width(6)
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        for sd in (-1, 1):
            c.move_to(ex + sd * 12, hy - 12)
            c.line_to(ex + sd * 32, hy - 4)
            c.stroke()
        tear(c, ex + 24, hy + 30, (t * 0.8) % 1.0)
    return h


def nell(c, x, t, face=0, **kw):
    h = winter_kid(c, x, kw.pop("feet", FEET), t, NELL, NELL_HAT, face=face, **kw)
    return h


def tear(c, x, y, u):
    src(c, "#7CC4EE", 1 - u * 0.6)
    yy = y + u * 30
    c.move_to(x, yy - 12)
    c.curve_to(x - 10, yy + 6, x + 10, yy + 6, x, yy - 12)
    c.fill()


def shovel(c, x0, y0, x1, y1):
    """handle from hand (x0,y0) to blade at (x1,y1)"""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, "#8B5A2B")
    c.set_line_width(12)
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    src(c, "#E63946")
    c.save(); c.translate(x1, y1); c.rotate(math.atan2(y1 - y0, x1 - x0) - math.pi / 2)
    rr(c, -44, -6, 88, 70, 10); c.fill()
    src(c, "#FFFFFF"); rr(c, -40, 44, 80, 20, 8); c.fill()
    c.restore()


def pile(c, x, base, k):
    """shoveled snow pile, k = 0..1 size"""
    if k <= 0.02:
        return
    for dx, dy, r, col in ((-90, -10, 80, "#E1ECF5"), (70, -6, 90, "#E9F1F8"), (0, -50, 110, "#F7FBFE"),
                           (-30, -110, 60, "#FFFFFF")):
        c.save()
        c.translate(x + dx * k, base + dy * k)
        c.scale(1, 0.7)
        circ(c, 0, 0, r * k, col)
        c.restore()


def star4(c, x, y, r, a=1.0, col="#FFFFFF"):
    src(c, col, a)
    c.move_to(x, y - r)
    c.curve_to(x + r * 0.12, y - r * 0.12, x + r * 0.12, y - r * 0.12, x + r, y)
    c.curve_to(x + r * 0.12, y + r * 0.12, x + r * 0.12, y + r * 0.12, x, y + r)
    c.curve_to(x - r * 0.12, y + r * 0.12, x - r * 0.12, y + r * 0.12, x - r, y)
    c.curve_to(x - r * 0.12, y - r * 0.12, x - r * 0.12, y - r * 0.12, x, y - r)
    c.fill()


def ring(c, x, y, s, t, glow=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    if glow > 0:
        rg = cairo.RadialGradient(0, -20, 4, 0, -20, 110)
        rg.add_color_stop_rgba(0, *hx("#FFF4B0", 0.8 * glow))
        rg.add_color_stop_rgba(1, *hx("#FFF4B0", 0))
        c.set_source(rg)
        c.arc(0, -20, 110, 0, 2 * math.pi)
        c.fill()
    c.save(); c.scale(1, 0.55)
    c.set_line_width(14)
    src(c, "#E0A800"); c.arc(0, 0, 40, 0, 2 * math.pi); c.stroke()
    c.set_line_width(6)
    src(c, "#FFE58A"); c.arc(0, -3, 40, math.pi * 1.1, math.pi * 1.6); c.stroke()
    c.restore()
    # gem
    src(c, "#8EDCF5")
    c.move_to(0, -26); c.line_to(18, -40); c.line_to(10, -56); c.line_to(-10, -56); c.line_to(-18, -40)
    c.close_path(); c.fill()
    src(c, "#FFFFFF", 0.8)
    c.move_to(-6, -52); c.line_to(4, -52); c.line_to(-2, -40); c.close_path(); c.fill()
    c.restore()
    if glow > 0:
        for k, (dx, dy, r) in enumerate(((-44, -50, 22), (40, -64, 16), (52, -10, 12))):
            pulse = 0.5 + 0.5 * math.sin(t * 6 + k * 2)
            star4(c, x + dx * s, y + dy * s, r * s * (0.6 + 0.6 * pulse), glow)


def sieve(c, x, y, s, t, snow=0.6, ring_k=0.0, handle=1):
    """y = center of the sieve bowl seen from a 3/4 view"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    # handle
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, "#5C6770")
    c.set_line_width(14)
    c.move_to(handle * 80, 0); c.line_to(handle * 150, 18); c.stroke()
    # bowl
    c.save(); c.scale(1, 0.5)
    c.arc(0, 0, 84, 0, 2 * math.pi)
    c.restore()
    src(c, "#C9D3DB"); c.fill()
    c.save(); c.scale(1, 0.5); c.arc(0, 0, 80, 0, 2 * math.pi); c.restore()
    c.clip()
    src(c, "#8A98A6", 0.7)
    c.set_line_width(2.5)
    for k in range(-80, 81, 12):
        c.move_to(k, -50); c.line_to(k, 50)
        c.move_to(-90, k * 0.5); c.line_to(90, k * 0.5)
    c.stroke()
    if snow > 0:
        for dx, dy, r in ((-30, 4, 34), (20, 8, 40), (0, -6, 30), (40, -4, 26)):
            circ(c, dx * snow, dy, r * snow, "#FFFFFF")
    c.reset_clip()
    src(c, "#7D8A96")
    c.set_line_width(7)
    c.save(); c.scale(1, 0.5); c.arc(0, 0, 84, 0, 2 * math.pi); c.restore()
    c.stroke()
    c.restore()
    if ring_k > 0:
        ring(c, x + 6 * s, y + 6 * s, 0.6 * s * ring_k, t, glow=ring_k)


def falling_snow(c, x, y, t, s=1.0, seed=3):
    r = random.Random(seed)
    for i in range(16):
        st = r.uniform(0, 1)
        u = (t * 1.6 + st) % 1.0
        xx = x + r.uniform(-60, 60) * s + math.sin(t * 4 + i) * 6
        yy = y + u * 150 * s
        circ(c, xx, yy, r.uniform(4, 8) * s, "#FFFFFF", 1 - u)


def bulb(c, x, y, k):
    if k <= 0:
        return
    c.save()
    c.translate(x, y)
    c.scale(k, k)
    rg = cairo.RadialGradient(0, 0, 10, 0, 0, 110)
    rg.add_color_stop_rgba(0, *hx("#FFF4B0", 0.9))
    rg.add_color_stop_rgba(1, *hx("#FFF4B0", 0))
    c.set_source(rg)
    c.arc(0, 0, 110, 0, 2 * math.pi)
    c.fill()
    circ(c, 0, 0, 44, "#FFE135")
    src(c, "#9AA5B1")
    rr(c, -20, 34, 40, 30, 6)
    c.fill()
    src(c, "#000000", 0.6)
    c.set_line_width(5)
    c.arc(0, 0, 44, -math.pi * 1.25, math.pi * 0.25)
    c.stroke()
    src(c, "#FFFFFF", 0.8)
    c.arc(-14, -12, 14, math.pi, 1.5 * math.pi)
    c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, "#FFB703")
    c.set_line_width(7)
    for ang in (-2.6, -2.0, -1.57, -1.1, -0.5):
        c.move_to(math.cos(ang) * 64, math.sin(ang) * 64)
        c.line_to(math.cos(ang) * 88, math.sin(ang) * 88)
    c.stroke()
    c.restore()


def thought(c, x, y, t, k):
    """thought cloud with the ring, tail toward bottom-left (to grandma's head)"""
    if k <= 0:
        return
    a = min(1, k)
    sc = 0.7 + 0.3 * back_out(k)
    c.save()
    c.translate(x, y)
    c.scale(sc, sc)
    for dx, dy, r in ((-150, 150, 16), (-120, 110, 24)):
        circ(c, dx, dy, r + 4, "#2B2D42", a)
        circ(c, dx, dy, r, "#FFFFFF", a)
    for pass_ in (0, 1):
        for dx, dy, r in ((-70, 0, 70), (0, -40, 85), (75, 0, 70), (0, 40, 70), (-40, 30, 60), (40, 30, 60)):
            circ(c, dx, dy, r + (5 if pass_ == 0 else 0), "#2B2D42" if pass_ == 0 else "#FFFFFF", a)
    c.restore()
    ring(c, x, y + 30 * sc, 1.25 * sc, t, glow=0.6 * a)
    heart(c, x + 70 * sc, y - 60 * sc, 30 * sc, "#E63946", a)


SNOW = SW.Snow(50, 4)
SNOW_EVE = SW.Snow(70, 8)


def world(c, t, eve=0.0):
    c.set_source_surface(BG, 0, 0)
    c.paint()
    if eve > 0:
        c.set_source_surface(BG_E, 0, 0)
        c.paint_with_alpha(eve)


# ------------------------------------------------------------------ scenes
def g1(c, t):
    z = lerp(1.12, 1.28, ease(t / 4.5))
    cx, cy = 520, 1150
    c.save()
    camera(c, cx, cy, z)
    world(c, t)
    pile(c, PILE_X + 220, FEET - 40, 1.0)
    look = t > 1.6
    h = gran(c, 420, t, face=1, mood="open" if look else "busy", pose="cup" if look else "stand", sad=look)
    if look:
        circ(c, h[1][0], h[1][1], 15, GRAN["skin"])
        shovel(c, 300, FEET - 20, 250, FEET - 10)
    else:
        bx, by = h[1]
        shovel(c, bx, by, bx + 70, FEET - 30)
    c.restore()
    SNOW.draw(c, t)
    lx, ly = scr(420, FEET - 520, cx, cy, z)
    label_at(c, t, LAB[0], 300, 400, lx - 20, ly - 10)
    overlay(c, t, CAP[0], cap_y=CAPY)


def g2(c, t):
    z = lerp(1.75, 1.85, ease(t / 4.0))
    cx, cy = 460, 1020
    c.save()
    camera(c, cx, cy, z)
    world(c, t)
    gran(c, 400, t, face=0, mood="busy", sad=True)
    c.restore()
    SNOW.draw(c, t + 4)
    hx_, hy_ = scr(400, FEET - 430, cx, cy, z)
    thought(c, hx_ + 290, hy_ - 330, t, (t - 0.5) / 0.4)
    overlay(c, t, CAP[1], cap_y=CAPY)


def g3(c, t):
    z = 1.3
    cx, cy = 560, 1150
    c.save()
    camera(c, cx, cy, z)
    world(c, t)
    pile(c, PILE_X + 260, FEET - 40, 1.0)
    gran(c, 330, t, face=1, mood="busy", sad=t < 2.2)
    k = ease(t / 1.4)
    nx = lerp(900, 600, k)
    h = nell(c, nx, t, face=-1, walk=t < 1.4, pose="carry" if t >= 1.4 else "stand", ph0=0.5)
    if t >= 1.4:
        cxn = (h[0][0] + h[1][0]) / 2
        sieve(c, cxn - 10, h[0][1] + 4, 0.75, t, snow=0, handle=-1)
    c.restore()
    SNOW.draw(c, t + 8)
    bx, by = scr(600, FEET - 420, cx, cy, z)
    bulb(c, bx + 60, by - 150, back_out((t - 0.9) / 0.4) if t > 0.9 else 0)
    pop(c, SAY, 600, 520, t, 1.7)
    nx_s, ny_s = scr(nx, FEET - 300, cx, cy, z)
    label_at(c, t, LAB[2], 880, 720, nx_s + 50, ny_s - 60, t0=0.7)
    overlay(c, t, CAP[2], cap_y=CAPY)


def g4(c, t):
    z = lerp(1.25, 1.35, ease(t / 4.5))
    cx, cy = 560, 1160
    eve = ease((t - 0.5) / 3.8) * 0.85
    c.save()
    camera(c, cx, cy, z)
    world(c, t, eve)
    pile(c, PILE_X + 140, FEET - 30, lerp(1.0, 0.45, ease(t / 4.5)))
    # sifted snow spreads out behind her
    for k in range(5):
        c.save(); c.translate(300 + k * 30, FEET + 10); c.scale(1, 0.3)
        circ(c, 0, 0, 40 + 30 * ease(t / 4.5), "#FFFFFF", 0.8); c.restore()
    shake = math.sin(t * 16) * 14
    h = nell(c, 470, t, face=1, pose="carry", mood="happy")
    cxn = (h[0][0] + h[1][0]) / 2
    sieve(c, cxn + 30 + shake, h[0][1] + 6, 0.8, t, snow=0.7)
    falling_snow(c, cxn + 30 + shake, h[0][1] + 30, t, 0.8)
    gran(c, 800, t, face=-1, mood="happy", pose="cup")
    c.restore()
    SNOW.draw(c, t + 12)
    overlay(c, t, CAP[3], cap_y=CAPY)


def g5(c, t):
    z = lerp(2.4, 2.75, ease(t / 4.0))
    hx0, hy0 = 470 + 62 + 30, FEET - 150 + 6
    cx, cy = hx0, hy0 - 40
    c.save()
    camera(c, cx, cy, z)
    world(c, t, 0.85)
    pile(c, PILE_X + 140, FEET - 30, 0.45)
    h = nell(c, 470, t, face=1, pose="carry", mood="open" if t > 1.2 else "happy")
    cxn = (h[0][0] + h[1][0]) / 2
    shake = math.sin(t * 16) * 10 * (1 - ease(t / 1.0))
    sieve(c, cxn + 30 + shake, h[0][1] + 6, 0.8, t, snow=lerp(0.6, 0.15, ease(t / 1.2)),
          ring_k=ease((t - 0.8) / 0.6))
    c.restore()
    SNOW_EVE.draw(c, t)
    rx, ry = scr(cxn + 34, h[0][1] - 20, cx, cy, z)
    label_at(c, t, LAB[4], 760, 520, rx + 40, ry - 90, t0=1.5)
    overlay(c, t, CAP[4], cap_y=CAPY)


def g6(c, t):
    z = lerp(1.45, 1.55, ease(t / 4.5))
    cx, cy = 560, 1130
    c.save()
    camera(c, cx, cy, z)
    world(c, t, 0.85)
    give = t < 1.4
    if give:
        h = nell(c, 640, t, face=-1, pose="reach", mood="happy")
        ring(c, h[0][0] - 10, h[0][1] + 6, 0.35, t, glow=0.8)
        gran(c, 400, t, face=1, mood="open", sad=False)
    else:
        nell(c, 680, t, face=-1, pose="jump", mood="laugh")
        h = gran(c, 400, t, face=1, mood="laugh", pose="cup")
        ring(c, h[1][0], h[1][1] - 14, 0.32, t, glow=1.0)
        ex, hy = 400 + 8, FEET - 430
        tear(c, ex - 34, hy + 22, (t * 0.9) % 1.0)
        tear(c, ex + 34, hy + 22, (t * 0.9 + 0.5) % 1.0)
    c.restore()
    if not give:
        hearts_up(c, t - 1.4, y0=1250, n=9, seed=3)
    SNOW_EVE.draw(c, t + 3)
    overlay(c, t, CAP[5], cap_y=CAPY)


def g7(c, t):
    z = lerp(1.4, 1.15, ease(t / 5.5))
    cx, cy = 540, 1140
    c.save()
    camera(c, cx, cy, z)
    world(c, t, 1.0)
    pile(c, 860, FEET - 30, 0.4)
    h = gran(c, 460, t, face=1, mood="laugh", pose="cup")
    ring(c, h[1][0], h[1][1] - 14, 0.3, t, glow=0.7)
    nell(c, 650, t, face=-1, mood="laugh", pose="cheer")
    c.restore()
    SNOW_EVE.draw(c, t + 7)
    hearts_up(c, t, y0=1250, n=10, seed=9)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("GRANDMA LOST", WHT), ("HER RING IN", WHT), ("THE SNOW*", YEL)]),
    caption_img([("SHE HAD WORN IT", WHT), ("FOR 50 YEARS*", YEL)]),
    caption_img([("BUT NELL HAD", WHT), ("AN IDEA*", YEL)]),
    caption_img([("SHE SIFTED THE SNOW", WHT), ("FOR HOURS*", YEL)], size=80),
    caption_img([("THEN SOMETHING", WHT), ("SPARKLED*", YEL)]),
    caption_img([("GRANDMA CRIED", WHT), ("HAPPY TEARS*", YEL)]),
    caption_img([("NOW SHE CALLS NELL", WHT), ("HER LITTLE TREASURE*", YEL)], size=76),
]
LAB = [label_img("*grandma ida, 79*"), None, label_img("*nell, 8*"), None, label_img("*the ring!*"), None, None]

SCENES = [("g1", 4.5, g1), ("g2", 4.0, g2), ("g3", 4.5, g3), ("g4", 4.5, g4), ("g5", 4.0, g5),
          ("g6", 4.5, g6), ("g7", 5.5, g7)]

MUSIC = dict(bpm=72, dur=32.0,
             prog=[[57, 60, 64, 69], [53, 57, 60, 65], [48, 52, 55, 60], [55, 59, 62, 67]],
             mel=[76, 72, 74, 76, 79, 76, 74, 72, 72, 69, 72, 74, 77, 76, 74, 72,
                  72, 74, 76, 79, 81, 79, 76, 74, 74, 72, 71, 72, 74, 71, 67, 69])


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


BG = SW.winter_bg("day")
BG_E = SW.winter_bg("eve")
SAY = bubble("I'll find it, Grandma!", size=52)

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
