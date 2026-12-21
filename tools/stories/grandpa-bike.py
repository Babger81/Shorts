"""Story: she taught grandpa to ride a bike.
Grandpa Joe, 74, never learned to ride a bike and watches kids ride past his park bench. His
granddaughter Ellie, 8, promises to teach him. She holds his seat every day; he wobbles, falls on the
grass and keeps trying. On day 7 she lets go and he rides all by himself. Now they ride every Sunday.
Usage: python3 grandpa-bike.py stills | render [scene..] | mux | at <scene> <t>
"""
import sys, os, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_bike")
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

SLUG = "she-taught-grandpa-to-ride-a-bike"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr, confetti = LS.kid, LS.adult, LS.hearts_up, LS.label_at, LS.scr, LS.confetti

CAPY = 1680
G = R.G
PATH = G + 110      # riding line on the park path
MAN_X, HIP = 600, 1100

ELLIE = dict(skin="#F6C89F", hair="#E0A040", shirt="#FF6B8B", stripe="#FFFFFF", pants="#4D96FF",
             bow="#FFD166")
JOE = dict(skin=R.SKIN_M, hair="#D9D9D9", shirt="#8B5A3C", pants="#4A4E69", cap="#6C757D")
KID_A = dict(skin="#C68C53", hair="#2B1B17", shirt="#2EC4B6", pants="#3D405B", helmet="#FFB703")
KID_B = dict(skin="#F1C27D", hair="#6B4226", shirt="#9B5DE5", pants="#264653", helmet="#00BBF9")


# ------------------------------------------------------------------ bike + rider
def bike(c, t, col, spin=1.0, s=1.0):
    """Side-view bike in local coords (origin = ground under bottom bracket, +x forward)."""
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for wx in (-110, 110):
        src(c, "#2B2D42")
        c.set_line_width(14)
        c.arc(wx, -70, 64, 0, 2 * math.pi)
        c.stroke()
        src(c, "#ADB5BD")
        c.set_line_width(3)
        for k in range(6):
            a = t * spin * 6 + k * math.pi / 3
            c.move_to(wx, -70)
            c.line_to(wx + math.cos(a) * 58, -70 + math.sin(a) * 58)
        c.stroke()
        circ(c, wx, -70, 9, "#6C757D")
    src(c, col)
    c.set_line_width(14)
    c.move_to(-110, -70); c.line_to(0, -62); c.line_to(-40, -190); c.close_path()
    c.move_to(-40, -190); c.line_to(80, -200); c.line_to(0, -62)
    c.move_to(80, -200); c.line_to(110, -70)
    c.stroke()
    # handlebar + seat
    src(c, "#2B2D42")
    c.set_line_width(10)
    c.move_to(80, -200); c.line_to(72, -245); c.line_to(48, -250)
    c.stroke()
    rr(c, -72, -210, 64, 18, 9)
    c.fill()
    # chain ring
    circ(c, 0, -62, 16, "#6C757D")


def head(c, hx_, hy_, L, face=1, mood="happy", grandpa=False, r=58):
    ex = face * 12
    circ(c, hx_ - 52 * face * 0.2 - 50, hy_ + 10, 13, L["skin"])
    circ(c, hx_ + 50, hy_ + 10, 13, L["skin"])
    circ(c, hx_, hy_, r, L["skin"])
    if grandpa:
        for sd in (-1, 1):
            circ(c, hx_ + sd * 52, hy_ - 12, 18, L["hair"])
        src(c, L["cap"])
        c.move_to(hx_ - 62, hy_ - 22)
        c.curve_to(hx_ - 60, hy_ - 92, hx_ + 60, hy_ - 92, hx_ + 62, hy_ - 22)
        c.close_path()
        c.fill()
        src(c, "#495057")
        rr(c, hx_ - 66 + face * 12, hy_ - 32, 132, 18, 9)
        c.fill()
    elif L.get("helmet"):
        src(c, L["helmet"])
        c.arc(hx_, hy_ - 4, r + 6, math.pi, 2 * math.pi)
        c.close_path()
        c.fill()
    else:
        src(c, L["hair"])
        c.arc(hx_, hy_ - 6, r + 2, math.pi, 2 * math.pi)
        c.close_path()
        c.fill()
        for bx in (-36, -12, 12, 36):
            circ(c, hx_ + bx, hy_ - 14, 16, L["hair"])
        if L.get("bow"):
            for sd in (-1, 1):
                circ(c, hx_ + sd * 62, hy_ + 6, 25, L["hair"])
                circ(c, hx_ + sd * 46, hy_ - 10, 10, L["bow"])
    # eyes
    if mood == "laugh":
        src(c, "#2B2D42")
        c.set_line_width(6)
        for sd in (-1, 1):
            c.arc(hx_ + ex + sd * 22, hy_ + 16, 9, math.pi * 1.1, math.pi * 1.9)
            c.stroke()
    else:
        for sd in (-1, 1):
            circ(c, hx_ + ex + sd * 22, hy_ + 12, 8.5, "#2B2D42")
            circ(c, hx_ + ex + sd * 22 + 3, hy_ + 9, 2.8, "#FFFFFF")
    if grandpa:
        src(c, "#2B2D42")
        c.set_line_width(4)
        for sd in (-1, 1):
            c.arc(hx_ + ex + sd * 22, hy_ + 12, 17, 0, 2 * math.pi)
            c.stroke()
        src(c, "#E9ECEF")
        c.save(); c.translate(hx_ + ex, hy_ + 38); c.scale(1, 0.45)
        c.arc(-12, 0, 15, 0, 2 * math.pi); c.arc(12, 0, 15, 0, 2 * math.pi)
        c.restore(); c.fill()
    if mood == "worried":
        src(c, "#2B2D42" if not grandpa else "#ADB5BD")
        c.set_line_width(5)
        for sd in (-1, 1):
            c.move_to(hx_ + ex + sd * 12, hy_ - 10)
            c.line_to(hx_ + ex + sd * 32, hy_ - 2)
            c.stroke()
    circ(c, hx_ + ex - 36, hy_ + 32, 11, "#F28482", 0.6)
    circ(c, hx_ + ex + 36, hy_ + 32, 11, "#F28482", 0.6)
    src(c, "#7A3E2B")
    c.set_line_width(5)
    my = hy_ + (48 if grandpa else 30)
    if mood in ("laugh", "open"):
        c.arc(hx_ + ex, my, 13, 0, math.pi)
        c.close_path()
        c.fill()
    elif mood == "worried":
        c.move_to(hx_ + ex - 12, my + 6)
        c.curve_to(hx_ + ex - 4, my, hx_ + ex + 4, my + 10, hx_ + ex + 12, my + 4)
        c.stroke()
    else:
        c.arc(hx_ + ex, my - 2, 12, 0.15 * math.pi, 0.85 * math.pi)
        c.stroke()


def rider(c, x, ground, t, L, s=1.0, col="#E63946", grandpa=False, mood="happy", wobble=0.0,
          pedal=1.0, arms_up=False, ph=0.0):
    """Bike + rider, facing right. wobble = lean angle (radians)."""
    c.save()
    c.translate(x, ground)
    c.scale(s, s)
    c.rotate(wobble)
    sc = 1.0 if grandpa else 0.78    # rider body size relative to bike
    hip = (-40, -212)
    ang = t * 7 * pedal + ph
    # far leg
    def leg(a, colr):
        px, py = math.cos(a) * 30, -62 + math.sin(a) * 30
        mx, my = (hip[0] + px) / 2 + 34, (hip[1] + py) / 2 - 8
        src(c, colr)
        c.set_line_width(28 * sc)
        c.move_to(*hip); c.line_to(mx, my); c.line_to(px, py)
        c.stroke()
        src(c, "#3B2A20")
        rr(c, px - 18, py - 10, 42, 22, 10)
        c.fill()
    leg(ang + math.pi, L["pants"])
    bike(c, t, col, spin=pedal)
    leg(ang, L["pants"])
    # torso
    sh = (hip[0] + 30, hip[1] - 150 * sc)
    src(c, L["shirt"])
    c.set_line_width(84 * sc)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(hip[0], hip[1] - 20); c.line_to(*sh)
    c.stroke()
    if L.get("stripe"):
        src(c, L["stripe"])
        c.set_line_width(14 * sc)
        c.move_to(sh[0] - 34 * sc, sh[1] + 50); c.line_to(sh[0] + 38 * sc, sh[1] + 50)
        c.stroke()
    # arm
    src(c, L["shirt"])
    c.set_line_width(24 * sc)
    if arms_up:
        for dx in (-20, 20):
            c.move_to(*sh); c.line_to(sh[0] + dx, sh[1] - 110 + math.sin(t * 7 + dx) * 8)
        c.stroke()
        for dx in (-20, 20):
            circ(c, sh[0] + dx, sh[1] - 110 + math.sin(t * 7 + dx) * 8, 15, L["skin"])
    else:
        c.move_to(*sh); c.line_to(62, -246)
        c.stroke()
        circ(c, 62, -246, 15, L["skin"])
    head(c, sh[0] + 6, sh[1] - 70 * sc - (14 if grandpa else 0), L, face=1, mood=mood,
         grandpa=grandpa, r=58 if grandpa else 54)
    c.restore()
    # world position of the seat back (for helpers holding it)
    ca, sa = math.cos(wobble), math.sin(wobble)
    return x + (-72 * ca + 200 * sa) * s, ground + (-72 * sa - 200 * ca) * s


def grandpa_sit(c, x, hip, t, mood="happy"):
    R.draw_man(c, x, hip, t, mood)


def bubble(txt, size=60, col="#E63946"):
    ts = LS.text_surface(txt, size, col, path=HAND)
    w, h = ts.get_width() + 70, ts.get_height() + 50
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h + 40)
    c = cairo.Context(s)
    src(c, "#FFFFFF")
    rr(c, 4, 4, w - 8, h - 8, 34)
    c.fill()
    c.move_to(w / 2 - 50, h - 10); c.line_to(w / 2 - 70, h + 36); c.line_to(w / 2 - 10, h - 10)
    c.close_path(); c.fill()
    src(c, "#2B2D42")
    c.set_line_width(5)
    rr(c, 4, 4, w - 8, h - 8, 34)
    c.stroke()
    c.set_source_surface(ts, 35, 25)
    c.paint()
    return s


def day_badge(txt):
    ts = LS.text_surface(txt, 58, "#FFFFFF", stroke=8)
    return ts


# ------------------------------------------------------------------ scenes
def g1(c, t):
    c.save()
    z = lerp(1.1, 1.22, ease(t / 4.5))
    cx, cy = 560, 1080
    camera(c, cx, cy, z)
    c.set_source_surface(R.BG_D, 0, 0)
    c.paint()
    grandpa_sit(c, MAN_X, HIP, t, "sad")
    rider(c, lerp(-250, 1350, t / 4.5), PATH + 20, t, KID_A, s=0.8, col="#06D6A0", mood="laugh")
    rider(c, lerp(-700, 1000, t / 4.5), PATH + 20, t, KID_B, s=0.75, col="#FFB703", mood="laugh",
          ph=1.3)
    c.restore()
    hx_, hy_ = scr(MAN_X, HIP - 330, cx, cy, z)
    label_at(c, t, LAB[0], 300, 480, hx_ - 50, hy_ - 10)
    overlay(c, t, CAP[0], cap_y=CAPY)


def g2(c, t):
    c.save()
    z = lerp(1.3, 1.38, ease(t / 4.5))
    cx, cy = 520, 1050
    camera(c, cx, cy, z)
    c.set_source_surface(R.BG_D, 0, 0)
    c.paint()
    grandpa_sit(c, MAN_X, HIP, t, "sad" if t < 2.0 else "happy")
    ex = lerp(-150, 300, ease(t / 1.8))
    rider(c, ex, PATH + 20, t, ELLIE, s=0.8, col="#FF6B8B", mood="laugh" if t > 2 else "happy",
          pedal=1.0 if t < 1.8 else 0.0)
    c.restore()
    if t > 1.9:
        k = back_out((t - 1.9) / 0.4)
        put(c, TEACH, 330, 560, k, min(1, (t - 1.9) / 0.15))
    ax, ay = scr(ex + 10, PATH + 20 - 330, cx, cy, z)
    label_at(c, t, LAB[1], 230, 790, ax - 10, ay - 10, t0=0.9)
    overlay(c, t, CAP[1], cap_y=CAPY)


def g3(c, t):
    c.save()
    z = 1.25
    gx = lerp(250, 640, t / 4.5)
    cx, cy = gx + 60, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(R.BG_D, 0, 0)
    c.paint()
    wob = math.sin(t * 3.1) * 0.08 + math.sin(t * 7.3) * 0.03
    seat = rider(c, gx, PATH, t, JOE, s=0.95, col="#4361EE", grandpa=True, mood="worried",
                 wobble=wob, pedal=0.5)
    # Ellie runs behind holding the seat
    kx = seat[0] - 120
    LS.kid(c, kx, PATH + 30, t, ELLIE, pose="reach", walk=True, face=1, mood="laugh", s=0.95)
    src(c, ELLIE["shirt"])
    c.set_line_width(20)
    c.move_to(kx + 30, PATH + 30 - 200 * 0.95); c.line_to(seat[0] + 10, seat[1] + 14); c.stroke()
    circ(c, seat[0] + 10, seat[1] + 14, 14, ELLIE["skin"])
    c.restore()
    sx, sy = scr(seat[0] + 10, seat[1] + 14, cx, cy, z)
    label_at(c, t, LAB[2], 300, 600, sx - 10, sy - 20, t0=1.0)
    put(c, DAY1, 880, 330, 1.0, min(1, t / 0.3))
    overlay(c, t, CAP[2], cap_y=CAPY)


def g4(c, t):
    c.save()
    z = lerp(1.35, 1.45, ease(t / 4.5))
    cx, cy = 560, 1080
    camera(c, cx, cy, z)
    c.set_source_surface(R.BG_D, 0, 0)
    c.paint()
    # bike tipped on the grass behind him
    c.save()
    c.translate(760, PATH - 20)
    c.rotate(0.3)
    c.scale(0.9, 0.9)
    bike(c, 0, "#4361EE", spin=0)
    c.restore()
    # grandpa sitting on the grass, laughing
    grandpa_sit(c, 520, PATH - 40, t, "happy")
    LS.kid(c, 250, PATH + 40, t, ELLIE, pose="jump" if t > 1.0 else "stand", face=1, mood="laugh",
           s=0.95)
    c.restore()
    # little stars from the tumble
    for i in range(5):
        a = t * 2 + i * 1.256
        sx, sy = scr(520 + math.cos(a) * 110, PATH - 400 + math.sin(a) * 30, cx, cy, z)
        heart(c, sx, sy, 26, "#FFD166", max(0, 1 - t / 3.5))
    if t > 1.4:
        hearts_up(c, t - 1.4, 1250, 11, 6, 300, 850)
    put(c, DAY3, 880, 330, 1.0, min(1, t / 0.3))
    overlay(c, t, CAP[3], cap_y=CAPY)


def g5(c, t):
    c.save()
    z = 1.15
    gx = lerp(330, 820, ease(t / 4.5))
    cx, cy = 560, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(R.BG_D, 0, 0)
    c.paint()
    let_go = t > 1.0
    wob = math.sin(t * 3) * 0.02
    seat = rider(c, gx, PATH, t, JOE, s=0.95, col="#4361EE", grandpa=True,
                 mood="open" if let_go else "worried", wobble=wob, pedal=1.0)
    kx = lerp(seat[0] - 120, 260, ease((t - 1.0) / 1.0)) if let_go else seat[0] - 120
    LS.kid(c, kx, PATH + 30, t, ELLIE, pose="cheer" if let_go else "reach", walk=not let_go,
           face=1, mood="open" if let_go else "laugh", s=0.95)
    if not let_go:
        src(c, ELLIE["shirt"])
        c.set_line_width(20)
        c.move_to(kx + 30, PATH + 30 - 200 * 0.95); c.line_to(seat[0] + 10, seat[1] + 14); c.stroke()
        circ(c, seat[0] + 10, seat[1] + 14, 14, ELLIE["skin"])
    c.restore()
    if let_go:
        gx_s, gy_s = scr(gx + 40, PATH - 520, cx, cy, z)
        label_at(c, t, LAB[4], 760, 420, gx_s, gy_s, t0=1.6)
    put(c, DAY7, 220, 330, 1.0, min(1, t / 0.3))
    overlay(c, t, CAP[4], cap_y=CAPY)


def g6(c, t):
    c.save()
    z = lerp(1.5, 1.6, ease(t / 4.5))
    gx = lerp(380, 640, t / 4.5)
    cx, cy = gx + 20, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(R.BG_D, 0, 0)
    c.paint()
    rider(c, gx, PATH, t, JOE, s=0.95, col="#4361EE", grandpa=True, mood="laugh", pedal=1.2,
          arms_up=(t % 1.6) > 0.8 and t > 1.0)
    c.restore()
    confetti(c, t, 9)
    hearts_up(c, t, 1300, 12, 8, 200, 900)
    overlay(c, t, CAP[5], cap_y=CAPY)


def g7(c, t):
    c.save()
    z = lerp(1.15, 1.2, ease(t / 5))
    cx, cy = 560, 1060
    camera(c, cx, cy, z)
    c.set_source_surface(R.BG_E, 0, 0)
    c.paint()
    x = lerp(150, 520, t / 5)
    rider(c, x + 260, PATH - 10, t, ELLIE, s=0.78, col="#FF6B8B", mood="laugh", ph=1.0)
    rider(c, x, PATH + 20, t, JOE, s=0.95, col="#4361EE", grandpa=True, mood="laugh")
    c.restore()
    R.leaves.draw(c, t)
    if t > 1.5:
        hearts_up(c, t - 1.5, 1200, 4, 7, 200, 900)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("GRANDPA JOE NEVER", WHT), ("LEARNED TO RIDE", WHT), ("A BIKE*", YEL)], size=80),
    caption_img([("SO ELLIE, 8,", WHT), ("MADE HIM A PROMISE*", YEL)]),
    caption_img([("SHE HELD HIS SEAT", WHT), ("EVERY SINGLE DAY*", YEL)]),
    caption_img([("HE WOBBLED. HE FELL.", WHT), ("HE KEPT TRYING*", YEL)], size=78),
    caption_img([("ON DAY 7", WHT), ("SHE LET GO*", YEL)]),
    caption_img([("AND GRANDPA RODE", WHT), ("ALL BY HIMSELF!*", YEL)]),
    caption_img([("NOW THEY RIDE", WHT), ("TOGETHER EVERY", WHT), ("SUNDAY*", YEL)]),
]
LAB = [label_img("*joe, 74*"), label_img("*ellie, 8*"), label_img("*holding on*"), None,
       label_img("*all by himself*"), None, None]

SCENES = [("g1", 4.5, g1), ("g2", 4.5, g2), ("g3", 4.5, g3), ("g4", 4.5, g4), ("g5", 4.5, g5),
          ("g6", 4.0, g6), ("g7", 5.0, g7)]


def mux():
    lst = f"{OUTDIR}/list.txt"
    with open(lst, "w") as f:
        for name, _, _ in SCENES:
            f.write(f"file '{OUTDIR}/{name}.mp4'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", f"{OUTDIR}/music.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", f"{OUTDIR}/{SLUG}.mp4"], check=True)
    print("muxed", f"{OUTDIR}/{SLUG}.mp4")


TEACH = bubble("I'LL TEACH YOU!")
DAY1 = day_badge("DAY 1")
DAY3 = day_badge("DAY 3")
DAY7 = day_badge("DAY 7")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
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
