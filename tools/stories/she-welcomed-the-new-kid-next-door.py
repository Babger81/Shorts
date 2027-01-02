"""Story: she made a welcome sign for the lonely new kid.
A moving truck brings a new family to the snowy street. Their son Kai, 6, sits alone on a moving box on
his new porch: he doesn't know a single kid here. Lily, 8, sees him from her window and gets an idea.
She paints a giant "WELCOME KAI!" banner, brings two friends from the street and knocks on his door:
"Welcome! Wanna play?" His whole face lights up, and now they build snowmen together every day.
Usage: python3 she-welcomed-the-new-kid-next-door.py stills | render [scene..] | music | mux | at <scene> <t>
"""
import sys, os, re, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_welcome")
os.environ["OUT"] = OUTDIR
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

R.OUT = OUTDIR
SLUG = "she-welcomed-the-new-kid-next-door"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")               # kid(), adult(), hearts_up(), label_at(), scr(), text_surface()
SC = _load("scarf-for-the-mailman")        # snowy street BG with window, window_view(), room_bg()
SL = _load("he-shared-his-sled")           # PORCH, door_panel(), sit_kid(), winter_kid(), bubble(), pop()
SH = _load("he-shoveled-the-whole-street") # ROW_BG (row of houses), mound()
SW = SC.SW
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, text_surface, confetti = (LS.kid, LS.adult, LS.hearts_up, LS.label_at,
                                                                LS.scr, LS.text_surface, LS.confetti)
bubble, pop, beanie, winter_kid, sit_kid = SL.bubble, SL.pop, SL.beanie, SL.winter_kid, SL.sit_kid

CAPY = 1690
PF = 1232            # porch floor feet line
PATH_F = 1560        # feet line on the path in front of the porch
LILY = dict(skin="#F1C27D", hair="#C8553D", shirt="#FF6B8B", stripe="#FFFFFF", pants="#5E60CE", bow="#FFE135")
LILY_COAT = dict(LILY, shirt="#F28482", stripe="#FFFFFF")
LILY_HAT = "#FFD166"
KAI = dict(skin="#C68C53", hair="#1B1212", shirt="#2EC4B6", stripe="#CBF3F0", pants="#264653", boy=True)
KAI_HAT = "#4D96FF"
NK1 = dict(skin="#F6D3B3", hair="#E0A040", shirt="#90BE6D", stripe="#FFFFFF", pants="#3D405B", boy=True)
NK2 = dict(skin="#8D5524", hair="#1B1212", shirt="#B388EB", stripe="#EBDDFF", pants="#3D405B", bow="#FF6B8B")
KDAD = dict(skin="#C68C53", hair="#1B1212", shirt="#E76F51", pants="#3D405B", moustache=True)
KMOM = dict(skin="#C68C53", hair="#1B1212", shirt="#457B9D", pants="#2B3A55", style="long")


def cap(lines, size=84):
    while True:
        im = caption_img(lines, size=size)
        if im.get_width() <= 1010 or size <= 50:
            return im
        size -= 2


# ------------------------------------------------------------------ props
def box(c, x, y, w=120, h=100, col="#D4A373", tape=True):
    """moving box; (x, y) = bottom centre"""
    src(c, col)
    rr(c, x - w / 2, y - h, w, h, 6)
    c.fill()
    src(c, "#000000", 0.12)
    c.rectangle(x - w / 2, y - h, w, h * 0.18)
    c.fill()
    if tape:
        src(c, "#F1E3C8")
        c.rectangle(x - 9, y - h, 18, h * 0.55)
        c.fill()
    src(c, "#8B5E34", 0.7)
    c.set_line_width(3)
    c.move_to(x - w * 0.35, y - h * 0.4)
    c.line_to(x - w * 0.1, y - h * 0.4)
    c.stroke()


def truck(c, x, y, s=1.0, door=0.0):
    """moving truck facing right; (x, y) = bottom of the back wheel line, left edge of the box"""
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    # cargo box
    src(c, "#F4F1DE")
    rr(c, 0, -300, 320, 250, 14)
    c.fill()
    src(c, "#E07A5F")
    c.rectangle(0, -120, 320, 22)
    c.fill()
    heart(c, 160, -205, 46, "#E07A5F")
    # open back door
    if door > 0:
        src(c, "#5C4B3A")
        c.rectangle(0, -290, 18, 230)
        c.fill()
    # cab
    src(c, "#4D96FF")
    c.move_to(320, -200)
    c.line_to(410, -200)
    c.curve_to(440, -200, 460, -150, 460, -110)
    c.line_to(460, -50)
    c.line_to(320, -50)
    c.close_path()
    c.fill()
    src(c, "#CFE8FF")
    c.move_to(345, -185); c.line_to(405, -185); c.curve_to(425, -185, 440, -150, 440, -130)
    c.line_to(345, -130); c.close_path(); c.fill()
    src(c, "#2F3E46")
    c.rectangle(-6, -60, 472, 18)
    c.fill()
    for wx in (80, 380):
        circ(c, wx, -40, 42, "#2B2D42")
        circ(c, wx, -40, 18, "#ADB5BD")
    circ(c, 452, -90, 10, "#FFE135")
    c.restore()


def welcome_banner(c, x0, y0, x1, y1, reveal=1.0):
    """banner held between two hands"""
    mx = (x0 + x1) / 2
    src(c, "#FFFFFF")
    c.move_to(x0, y0 - 70)
    c.curve_to(mx, y0 - 50, mx, y1 - 50, x1, y1 - 70)
    c.line_to(x1, y1 + 60)
    c.curve_to(mx, y1 + 80, mx, y0 + 80, x0, y0 + 60)
    c.close_path()
    c.fill_preserve()
    src(c, "#4D96FF")
    c.set_line_width(6)
    c.stroke()
    sc = min(1.0, (x1 - x0 - 40) / WELCOME.get_width())
    put(c, WELCOME, mx, (y0 + y1) / 2 + 6, sc)
    for sd in (-1, 1):
        heart(c, mx + sd * (x1 - x0) * 0.44, (y0 + y1) / 2 - 40, 18, "#FF6B8B")


def marker(c, x, y, col="#4D96FF"):
    c.save()
    c.translate(x, y)
    c.rotate(0.6)
    src(c, col)
    rr(c, -10, -70, 20, 60, 6)
    c.fill()
    src(c, "#2B2D42")
    c.move_to(-10, -10); c.line_to(10, -10); c.line_to(0, 8); c.close_path(); c.fill()
    c.restore()


def sign_sheet(c, reveal, x0=140, x1=940, y0=1400, y1=1580):
    src(c, "#000000", 0.12)
    rr(c, x0 + 10, y0 + 14, x1 - x0, y1 - y0, 10)
    c.fill()
    src(c, "#FFFFFF")
    rr(c, x0, y0, x1 - x0, y1 - y0, 10)
    c.fill()
    sc = (x1 - x0 - 80) / WELCOME.get_width()
    tw = WELCOME.get_width() * sc
    tx0 = (x0 + x1) / 2 - tw / 2
    edge = tx0 + tw * reveal
    c.save()
    c.rectangle(x0, y0, edge - x0, y1 - y0)
    c.clip()
    put(c, WELCOME, (x0 + x1) / 2, (y0 + y1) / 2 + 4, sc)
    c.restore()
    for k, (hxx, hyy) in enumerate(((x0 + 40, y0 + 36), (x1 - 40, y1 - 36))):
        if reveal > 0.3 + k * 0.6:
            heart(c, hxx, hyy, 22, "#FF6B8B")
    # crayons / markers lying around
    for k, (mx_, col) in enumerate(((200, "#E63946"), (260, "#FFB703"), (860, "#2EC4B6"))):
        c.save()
        c.translate(mx_, y1 + 50)
        c.rotate(0.3 * (k - 1))
        src(c, col)
        rr(c, -40, -9, 80, 18, 8)
        c.fill()
        c.restore()
    return edge, (y0 + y1) / 2


def porch(c, t, open_k=0.0):
    c.set_source_surface(SL.PORCH, 0, 0)
    c.paint()
    SL.door_panel(c, open_k, t)


def porch_boxes(c):
    box(c, 230, PF, 150, 120, "#D4A373")
    box(c, 220, PF - 120, 120, 96, "#C99A6B")
    box(c, 330, PF, 90, 80, "#DDB892")


def kai_on_box(c, t, mood="sad", face=-1, pose="stand"):
    box(c, 820, PF, 170, 120, "#D4A373")
    sway = math.sin(t * 1.6) * 3
    return sit_kid(c, 830 + sway, PF - 120, t, KAI, KAI_HAT, face=face, mood=mood, pose=pose)


def sigh(c, x, y, t):
    for k in range(3):
        u = (t * 0.7 + k / 3) % 1
        circ(c, x - 20 - u * 60, y - u * 50, 8 + u * 14, "#FFFFFF", 0.7 * (1 - u))


# ------------------------------------------------------------------ scenes
def n1(c, t):
    z = lerp(1.08, 1.16, ease(t / 4.5))
    cx, cy = 620, 1240
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(SH.ROW_BG, 0, 0)
    c.paint()
    truck(c, 560, 1600, 0.95, door=1.0)
    for bx_, by_, w, h in ((470, 1610, 110, 90), (400, 1610, 90, 80), (450, 1520, 80, 70)):
        box(c, bx_, by_, w, h)
    # dad carries a box to the house
    dx = lerp(300, 560, (t / 4.5))
    hd = adult(c, dx, 1480, t, KDAD, walk=True, face=1, mood="busy", s=0.62)
    box(c, (hd[0][0] + hd[1][0]) / 2, hd[0][1] + 20, 100, 80)
    adult(c, 120, 1500, t, KMOM, face=1, mood="happy", s=0.62)
    kid(c, 230, 1520, t, KAI, face=1, mood="worried", s=0.5)
    beanie(c, 230, 1520, 0.5, KAI_HAT)
    SNOW.draw(c, t)
    c.restore()
    hx_, hy_ = scr(900, 1000, cx, cy, z)
    label_at(c, t, LAB[0], 800, 420, hx_, hy_ - 20, t0=0.8)
    overlay(c, t, CAP[0], cap_y=CAPY)


def n2(c, t):
    z = lerp(1.5, 1.6, ease(t / 4.5))
    cx, cy = 720, 1000
    c.save()
    camera(c, cx, cy, z)
    porch(c, t)
    porch_boxes(c)
    kai_on_box(c, t, mood="sad")
    SNOW.draw(c, t + 3)
    c.restore()
    sigh(c, *scr(760, PF - 400, cx, cy, z), t)
    kx, ky = scr(830, PF - 120 - 340, cx, cy, z)
    label_at(c, t, LAB[1], 400, 420, kx - 30, ky - 10, t0=0.7)
    overlay(c, t, CAP[1], cap_y=CAPY)


def window(c, t, mood, pose="stand", face=1):
    SC.AVA = LILY
    SC.window_view(c, t, mood, ava_pose=pose, face=face)


def n3(c, t):
    wx, wy, ww, wh = SC.WIN
    z = lerp(1.9, 2.05, ease(t / 4.0))
    cx, cy = wx + ww / 2 + 60, wy + wh / 2 + 40
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(SC.BG, 0, 0)
    c.paint()
    window(c, t, "worried" if t < 1.8 else "laugh", face=1)
    SNOW.draw(c, t)
    c.restore()
    if t > 1.8:
        ex, ey = scr(wx + ww - 30, wy + 30, cx, cy, z)
        put(c, BULB, ex, ey, 0.6 + 0.4 * back_out((t - 1.8) / 0.3), min(1, (t - 1.8) / 0.15))
    hx_, hy_ = scr(wx + ww / 2, wy + 60, cx, cy, z)
    label_at(c, t, LAB[2], 760, 420, hx_ + 50, hy_ - 10, t0=0.6)
    overlay(c, t, CAP[2], cap_y=CAPY)


def n4(c, t):
    z = lerp(1.15, 1.22, ease(t / 4.5))
    cx, cy = 540, 1300
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(SC.ROOM, 0, 0)
    c.paint()
    reveal = min(1.0, max(0.0, (t - 0.3) / 3.4))
    # compute where the pen is, draw Lily behind the sheet
    sc = (940 - 140 - 80) / WELCOME.get_width()
    tw = WELCOME.get_width() * sc
    edge = 540 - tw / 2 + tw * reveal
    lx = min(max(edge - 110, 220), 800)
    fl = 1480
    kid(c, lx, fl, t, LILY, pose="stand", face=1, mood="laugh" if reveal >= 1 else "happy")
    sign_sheet(c, reveal)
    wig = math.sin(t * 18) * 6 if reveal < 1 else 0
    px, py = (edge + 6, 1490 + wig) if reveal < 1 else (lx + 110, 1470)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    src(c, LILY["shirt"])
    c.set_line_width(24)
    c.move_to(lx + 40, fl - 200)
    c.line_to(px - 8, py - 30)
    c.stroke()
    marker(c, px, py)
    circ(c, px - 8, py - 30, 14, LILY["skin"])
    c.restore()
    if reveal >= 1:
        hearts_up(c, t - 3.7, 1250, 8, 6, 250, 850)
    overlay(c, t, CAP[3], cap_y=CAPY)


def crew(c, t, x, feet, walk=False, cheer=False, mood="happy"):
    """a friend and Lily carrying the banner, another friend behind"""
    h1 = winter_kid(c, x, feet, t, NK1, "#E63946", face=1, walk=walk, pose="cheer", mood=mood, ph0=0.7)
    h2 = winter_kid(c, x + 480, feet, t, LILY_COAT, LILY_HAT, face=1, walk=walk, pose="cheer", mood=mood,
                    ph0=0.0)
    welcome_banner(c, h1[1][0] - 10, h1[1][1] + 10, h2[0][0] + 10, h2[0][1] + 10)
    for p, L in ((h1[1], NK1), (h2[0], LILY_COAT)):
        circ(c, p[0], p[1] + 10, 14, L["skin"])
    winter_kid(c, x + 640, feet + 70, t, NK2, "#2EC4B6", face=1, walk=walk,
               pose="cheer" if cheer else "stand", mood=mood, ph0=1.3)


def n5(c, t):
    z = lerp(1.08, 1.14, ease(t / 4.5))
    cx, cy = 560, 1120
    c.save()
    camera(c, cx, cy, z)
    porch(c, t)
    porch_boxes(c)
    looked = t > 2.2
    kai_on_box(c, t, mood="open" if looked else "sad", face=-1)
    k = ease(min(1, t / 1.8))
    x = lerp(-700, 120, k)
    crew(c, t, x, PATH_F, walk=k < 1, mood="laugh")
    SNOW_L.draw(c, t)
    c.restore()
    pop(c, SAY, 420, 960, t, 1.9)
    overlay(c, t, CAP[4], cap_y=CAPY)


def n6(c, t):
    z = lerp(1.32, 1.42, ease(t / 4.0))
    cx, cy = 740, 1020
    c.save()
    camera(c, cx, cy, z)
    porch(c, t)
    porch_boxes(c)
    box(c, 820, PF, 170, 120, "#D4A373")
    up = t > 0.6
    if up:
        winter_kid(c, 820, PF - 120, t, KAI, KAI_HAT, face=-1, mood="laugh", pose="jump")
    else:
        kai_on_box(c, t, mood="open", face=-1)
    c.restore()
    if up:
        confetti(c, t - 0.6, seed=8)
        hearts_up(c, t - 0.6, 1200, 11, 9, 450, 1000)
    kx, ky = scr(820, PF - 470, cx, cy, z)
    label_at(c, t, LAB[3], 330, 420, kx - 40, ky, t0=1.2)
    overlay(c, t, CAP[5], cap_y=CAPY)


def n7(c, t):
    z = lerp(1.22, 1.12, ease(t / 5.0))
    cx, cy = 540, 1180
    F = SW.FEET
    c.save()
    camera(c, cx, cy, z)
    c.set_source_surface(SW.BG, 0, 0)
    c.paint()
    SW.snowman(c, 560, F - 40, t, stage=4, wave=True, s=0.95)
    winter_kid(c, 300, F, t, KAI, KAI_HAT, face=1, mood="laugh", pose="jump")
    winter_kid(c, 820, F, t, LILY_COAT, LILY_HAT, face=-1, mood="laugh", pose="jump", ph0=1.1)
    winter_kid(c, 140, F + 60, t, NK1, "#E63946", face=1, mood="laugh", pose="cheer", s=0.9, ph0=0.5)
    winter_kid(c, 970, F + 60, t, NK2, "#2EC4B6", face=-1, mood="laugh", pose="cheer", s=0.9, ph0=1.7)
    SNOW_L.draw(c, t + 4)
    c.restore()
    hearts_up(c, t, 1250, 14, 10, 150, 950)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    cap([("A NEW FAMILY MOVED", WHT), ("IN NEXT DOOR*", YEL)]),
    cap([("KAI DIDN'T KNOW", WHT), ("A SINGLE KID HERE*", YEL)]),
    cap([("LILY SAW HIM AND", WHT), ("HAD AN IDEA*", YEL)]),
    cap([("SHE MADE HIM A", WHT), ("GIANT WELCOME SIGN*", YEL)]),
    cap([("THEN SHE BROUGHT", WHT), ("HER FRIENDS OVER*", YEL)]),
    cap([("HIS WHOLE FACE", WHT), ("LIT UP*", YEL)]),
    cap([("NOW THEY'RE BEST", WHT), ("FRIENDS*", YEL)]),
]
LAB = [label_img("*new house*"), label_img("*kai, 6*"), label_img("*lily, 8*"), label_img("*so happy*")]

SCENES = [("n1", 4.5, n1), ("n2", 4.5, n2), ("n3", 4.0, n3), ("n4", 4.5, n4), ("n5", 4.5, n5),
          ("n6", 4.0, n6), ("n7", 5.0, n7)]

MUSIC = dict(bpm=96, dur=32.0,
             prog=[[62, 66, 69, 74], [59, 62, 66, 71], [55, 59, 62, 67], [57, 61, 64, 69]],
             mel=[78, 76, 74, 76, 78, 81, 78, 76, 74, 76, 78, 79, 78, 74, 71, 74,
                  74, 71, 74, 76, 79, 78, 76, 74, 73, 74, 76, 78, 76, 73, 69, 73])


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


WELCOME = text_surface("WELCOME KAI!", 96, "#4D96FF", path=HAND)
BULB = text_surface("!", 120, "#FFE135", stroke=10)
SAY = bubble("Welcome! Wanna play?", size=52, tail="right")
SNOW = SW.Snow(50, 41)
SNOW_L = SW.Snow(25, 43)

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
