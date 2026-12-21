"""Story: he chose the oldest dog at the shelter.
Old Pepper, 12, lies in his shelter kennel while every family walks past to the puppies. Eli, 8,
stops at his door; Pepper wags his tail for the first time in months. Eli says "he's the one!",
Pepper gets his first cozy bed in years, and now they take slow walks together every day.
Usage: python3 oldest-shelter-dog.py stills | render [scene..] | mux | at <scene> <t>
"""
import sys, os, subprocess, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
OUTDIR = os.environ.get("OUT", "/home/claude/short/out_shelter")
os.makedirs(OUTDIR, exist_ok=True)
sys.path.insert(0, os.path.dirname(HERE))
import render as R
from render import *  # noqa helpers

SLUG = "he-chose-the-oldest-dog-at-the-shelter"


def _load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), os.path.join(HERE, name + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


LS = _load("lemonade-stand")
LP = _load("lost-puppy-home")
DR = _load("duckling-ramp")
os.environ["OUT"] = OUTDIR
R.OUT = OUTDIR
kid, adult, hearts_up, label_at, scr = LS.kid, LS.adult, LS.hearts_up, LS.label_at, LS.scr

CAPY = 1700
KF = 1250        # kennel floor line
FEET = 1520      # corridor feet line
K1, K2 = (50, 520), (560, 1030)   # kennel x ranges
KTOP = 640
PEP_X = 820

ELI = dict(skin="#8D5524", hair="#1B1212", shirt="#FF8C42", stripe="#FFE0C2", pants="#2F4858",
           boy=True)
MOM = dict(skin="#8D5524", hair="#1B1212", shirt="#6A4C93", pants="#2F3E46", style="bun")
FAM1 = dict(skin="#F1C27D", hair="#C8553D", shirt="#2EC4B6", pants="#3D405B", style="long")
FAM2 = dict(skin="#F6D3B3", hair="#6B4226", shirt="#E9C46A", pants="#264653", moustache=True)
PEP = ("#A08C7A", "#6E5D4E", "#EEE8E1")    # old grey-brown dog, grey muzzle
PUP = ("#E9B872", "#B5803F", "#FFF6E5")


# ------------------------------------------------------------------ helpers
def set_dog(cols):
    LP.DOG, LP.DOG_D, LP.DOG_L = cols


def dog_stand(c, x, y, t, cols=PEP, **kw):
    set_dog(cols)
    return LP.dog(c, x, y, t, **kw)


def dog_lie(c, x, y, t, s=1.0, face=1, cols=PEP, lift=0.0, wag=False, sleepy=True, collar=None):
    """Dog lying down, chin on paws. lift 0..1 raises the head."""
    body, dark, light = cols
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    # tail
    c.save()
    c.translate(-92, -34)
    c.rotate(0.35 + (math.sin(t * 16) * 0.45 if wag else math.sin(t * 1.5) * 0.04))
    src(c, body)
    c.set_line_width(15)
    c.move_to(0, 0)
    c.curve_to(-22, 4, -40, 0, -58, -8)
    c.stroke()
    c.restore()
    # back paw
    src(c, dark)
    rr(c, -70, -26, 56, 26, 13)
    c.fill()
    # body (breathing)
    br = 1 + math.sin(t * 2.2) * 0.025
    c.save()
    c.translate(-12, -42)
    c.scale(1.0, 0.5 * br)
    c.arc(0, 0, 86, 0, 2 * math.pi)
    c.restore()
    src(c, body)
    c.fill()
    c.save()
    c.translate(-30, -60)
    c.scale(1.2, 0.7)
    c.arc(0, 0, 20, 0, 2 * math.pi)
    c.restore()
    src(c, dark)
    c.fill()
    # front paws
    for px in (44, 74):
        src(c, light)
        rr(c, px - 4, -22, 62, 22, 11)
        c.fill()
    # head
    hy = lerp(-44, -96, lift)
    hx_ = 70
    if collar:
        src(c, collar)
        c.save()
        c.translate(hx_ - 22, hy + 28)
        c.rotate(-1.1)
        rr(c, -30, -8, 60, 16, 8)
        c.fill()
        c.restore()
        circ(c, hx_ - 12, hy + 46, 9, "#FFC93C")
    circ(c, hx_, hy, 42, body)
    c.save()
    c.translate(hx_ + 34, hy + 14)
    c.scale(1.25, 0.9)
    c.arc(0, 0, 22, 0, 2 * math.pi)
    c.restore()
    src(c, light)
    c.fill()
    circ(c, hx_ + 58, hy + 6, 9, "#3A2618")
    # grey eyebrow tufts (old dog)
    circ(c, hx_ + 18, hy - 22, 9, light)
    # eye
    if sleepy and lift < 0.3:
        src(c, "#2B2D42")
        c.set_line_width(4)
        c.arc(hx_ + 16, hy - 8, 7, 0.1 * math.pi, 0.9 * math.pi)
        c.stroke()
    else:
        circ(c, hx_ + 16, hy - 8, 7.5, "#2B2D42")
        circ(c, hx_ + 18.5, hy - 11, 2.6, "#FFFFFF")
    if lift > 0.5:
        circ(c, hx_ + 24, hy + 10, 7, "#F28482", 0.6)
        src(c, "#3A2618")
        c.set_line_width(3.5)
        c.arc(hx_ + 44, hy + 22, 9, 0.1 * math.pi, 0.9 * math.pi)
        c.stroke()
    # ear
    c.save()
    c.translate(hx_ - 18, hy - 16)
    c.rotate(0.45 - lift * 0.3)
    c.scale(0.6, 1.0)
    c.arc(0, 26, 30, 0, 2 * math.pi)
    c.restore()
    src(c, dark)
    c.fill()
    c.restore()


def puppy_in_arms(c, x, y, t, s=0.55):
    set_dog(PUP)
    LP.dog(c, x, y, t, s=s, face=1, mood="happy", hop=0)


# ------------------------------------------------------------------ backgrounds
def shelter_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#BFE3DA")
    c.paint()
    src(c, "#A7D7CB")
    c.rectangle(0, 0, W, 130)
    c.fill()
    # paw-print wall stencils
    for px, py in ((140, 260), (400, 210), (680, 280), (930, 220)):
        circ(c, px, py + 14, 26, "#9ACFC1")
        for dx, dy in ((-26, -22), (-9, -36), (9, -36), (26, -22)):
            circ(c, px + dx, py + dy, 10, "#9ACFC1")
    # banner sign
    src(c, "#FFFFFF")
    rr(c, 250, 380, 580, 130, 26)
    c.fill()
    src(c, "#E76F51")
    c.set_line_width(8)
    rr(c, 250, 380, 580, 130, 26)
    c.stroke()
    sign = LS.text_surface("ADOPT  LOVE", 66, "#E76F51", path=HAND)
    c.set_source_surface(sign, 540 - sign.get_width() / 2, 445 - sign.get_height() / 2)
    c.paint()
    heart(c, 540, 452, 34, "#E63946")
    # kennels (inside)
    for x0, x1 in (K1, K2):
        src(c, "#E8DCC8")
        c.rectangle(x0, KTOP, x1 - x0, KF - KTOP)
        c.fill()
        src(c, "#D8C8AE")
        c.rectangle(x0, KF - 120, x1 - x0, 120)
        c.fill()
        src(c, "#7D8B92")
        rr(c, x0 - 14, KTOP - 30, x1 - x0 + 28, 34, 10)
        c.fill()
    # water bowls
    for bx in (140, 980):
        src(c, "#4D96FF")
        c.move_to(bx - 40, KF - 30)
        c.line_to(bx + 40, KF - 30)
        c.line_to(bx + 30, KF)
        c.line_to(bx - 30, KF)
        c.close_path()
        c.fill()
    # corridor floor
    src(c, "#E9E3D5")
    c.rectangle(0, KF, W, H - KF)
    c.fill()
    src(c, "#D9D1BF")
    for yy in (KF, KF + 90, KF + 220, KF + 380, KF + 570):
        c.rectangle(0, yy, W, 6)
    c.fill()
    for i in range(-6, 14):
        c.move_to(540 + i * 110 * 0.55, KF)
        c.line_to(540 + i * 110 * 1.9, H)
    c.set_line_width(5)
    c.stroke()
    return s


def kennel_front(c, k, card=None, open_=0.0):
    x0, x1 = k
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    w = (x1 - x0) * (1 - 0.75 * open_)
    src(c, "#5C6B73")
    c.set_line_width(10)
    c.rectangle(x0, KTOP, w, KF - KTOP)
    c.stroke()
    c.set_line_width(7)
    n = 9
    for i in range(1, n):
        xx = x0 + w * i / n
        c.move_to(xx, KTOP)
        c.line_to(xx, KF)
    c.move_to(x0, (KTOP + KF) / 2)
    c.line_to(x0 + w, (KTOP + KF) / 2)
    c.stroke()
    if card:
        cx = x0 + (x1 - x0) / 2 if open_ == 0 else x0 + w / 2
        c.save()
        c.translate(cx, KTOP + 70)
        c.rotate(-0.03)
        src(c, "#FFFDF4")
        rr(c, -135, -50, 270, 100, 10)
        c.fill()
        src(c, "#5C6B73")
        c.set_line_width(4)
        rr(c, -135, -50, 270, 100, 10)
        c.stroke()
        c.set_source_surface(card, -card.get_width() / 2, -card.get_height() / 2)
        c.paint()
        c.restore()


def room_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    src(c, "#F6D7A7")
    c.paint()
    src(c, "#EFC88B")
    for x in range(0, W, 90):
        c.rectangle(x, 0, 40, 1300)
    c.fill()
    # window with evening sky
    g = cairo.LinearGradient(0, 380, 0, 900)
    g.add_color_stop_rgba(0, *hx("#F4845F"))
    g.add_color_stop_rgba(1, *hx("#F7D08A"))
    rr(c, 560, 380, 400, 480, 20)
    c.set_source(g)
    c.fill()
    circ(c, 760, 760, 60, "#FFF1C1")
    src(c, "#FFFFFF")
    c.set_line_width(22)
    rr(c, 560, 380, 400, 480, 20)
    c.stroke()
    c.set_line_width(12)
    c.move_to(760, 380); c.line_to(760, 860)
    c.move_to(560, 620); c.line_to(960, 620)
    c.stroke()
    # frame picture
    src(c, "#8B5E3C")
    rr(c, 130, 470, 260, 200, 12)
    c.fill()
    src(c, "#BDE0FE")
    c.rectangle(152, 492, 216, 156)
    c.fill()
    heart(c, 260, 582, 46, "#E63946")
    # lamp
    src(c, "#6B4226")
    c.rectangle(124, 950, 14, 350)
    c.fill()
    src(c, "#FFD166")
    c.move_to(70, 950); c.line_to(190, 950); c.line_to(160, 850); c.line_to(100, 850)
    c.close_path(); c.fill()
    rg = cairo.RadialGradient(130, 920, 20, 130, 920, 320)
    rg.add_color_stop_rgba(0, *hx("#FFF1C1", 0.55))
    rg.add_color_stop_rgba(1, *hx("#FFF1C1", 0))
    c.set_source(rg)
    c.paint()
    # floor
    src(c, "#B5835A")
    c.rectangle(0, 1300, W, H - 1300)
    c.fill()
    src(c, "#A0714B")
    for yy in range(1300, H, 70):
        c.rectangle(0, yy, W, 5)
    c.fill()
    # rug
    src(c, "#E76F51")
    c.save(); c.translate(560, 1520); c.scale(1, 0.32); c.arc(0, 0, 460, 0, 2 * math.pi); c.restore()
    c.fill()
    src(c, "#F4A261")
    c.save(); c.translate(560, 1520); c.scale(1, 0.32); c.arc(0, 0, 380, 0, 2 * math.pi); c.restore()
    c.fill()
    return s


def dog_bed(c, x, y, front=False):
    if not front:
        src(c, "#457B9D")
        c.save(); c.translate(x, y - 40); c.scale(1, 0.42); c.arc(0, 0, 210, 0, 2 * math.pi); c.restore()
        c.fill()
        src(c, "#A8DADC")
        c.save(); c.translate(x, y - 46); c.scale(1, 0.34); c.arc(0, 0, 165, 0, 2 * math.pi); c.restore()
        c.fill()
    else:
        src(c, "#457B9D")
        c.save(); c.translate(x, y - 18); c.scale(1, 0.24); c.arc(0, 0, 210, 0, math.pi); c.restore()
        c.fill()


def blanket(c, x, y):
    src(c, "#FFB4A2")
    c.move_to(x - 120, y - 60)
    c.curve_to(x - 60, y - 100, x + 10, y - 70, x + 40, y - 90)
    c.line_to(x + 50, y - 10)
    c.curve_to(x, y + 4, x - 80, y - 4, x - 130, y - 14)
    c.close_path()
    c.fill()
    src(c, "#FFFFFF", 0.7)
    for i in range(3):
        circ(c, x - 90 + i * 45, y - 48 + (i % 2) * 8, 7, "#FFFFFF", 0.8)


# ------------------------------------------------------------------ scenes
def pepper_lying(c, t, lift=0.0, wag=False, sleepy=True):
    dog_lie(c, PEP_X, KF - 8, t, s=1.0, face=-1, lift=lift, wag=wag, sleepy=sleepy)


def puppy_bounce(c, t):
    dog_stand(c, 280, KF - 6, t, cols=PUP, s=0.75, face=1, mood="happy",
              hop=abs(math.sin(t * 5)) * 40)


def d1(c, t):
    c.save()
    z = lerp(1.4, 1.55, ease(t / 4.5))
    cx, cy = 780, 1080
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    puppy_bounce(c, t)
    pepper_lying(c, t)
    kennel_front(c, K1, CARD_PUP)
    kennel_front(c, K2, CARD_PEP)
    c.restore()
    px, py = scr(PEP_X + 20, KF - 110, cx, cy, z)
    label_at(c, t, LAB[0], 560, 520, px - 40, py - 10)
    overlay(c, t, CAP[0], cap_y=CAPY)


def d2(c, t):
    c.save()
    z = 1.0
    cx, cy = 540, 960
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    puppy_bounce(c, t)
    pepper_lying(c, t)
    kennel_front(c, K1, CARD_PUP)
    kennel_front(c, K2, CARD_PEP)
    # a happy family walks past, carrying a puppy
    fx = lerp(1250, -260, t / 4.5)
    adult(c, fx + 190, FEET, t, FAM2, walk=True, face=-1, mood="happy")
    kid(c, fx + 360, FEET, t, LS.ROSIE, walk=True, face=-1, mood="laugh", ph0=1.0)
    hands = adult(c, fx, FEET, t, FAM1, walk=False, face=-1, mood="laugh", ph0=0.5)
    puppy_in_arms(c, fx + 20, FEET - 215, t)
    for hxx, hyy in ((fx - 50, FEET - 240), (fx + 46, FEET - 250)):
        circ(c, hxx, hyy, 15, FAM1["skin"])
    c.restore()
    label_at(c, t, LAB[1], 820, 1420, PEP_X + 30, KF - 40, t0=1.2)
    overlay(c, t, CAP[1], cap_y=CAPY)


def d3(c, t):
    c.save()
    z = lerp(1.25, 1.35, ease(t / 4.5))
    cx, cy = 640, 1150
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    puppy_bounce(c, t)
    look = t > 2.6
    pepper_lying(c, t, lift=ease((t - 2.8) / 0.8) * 0.6, sleepy=not look)
    kennel_front(c, K1, CARD_PUP)
    kennel_front(c, K2, CARD_PEP)
    mx = lerp(-200, 260, ease(t / 2.6))
    ex = lerp(-60, 470, ease(t / 2.4))
    adult(c, mx, FEET + 40, t, MOM, walk=t < 2.6, face=1, mood="happy")
    kid(c, ex, FEET + 40, t, ELI, walk=t < 2.4, face=1, mood="open" if look else "happy")
    c.restore()
    kx, ky = scr(ex, FEET + 40 - 360, cx, cy, z)
    label_at(c, t, LAB[2], max(150, kx - 140), ky - 230, kx - 20, ky - 20, t0=2.4)
    overlay(c, t, CAP[2], cap_y=CAPY)


def d4(c, t):
    c.save()
    z = lerp(1.7, 1.85, ease(t / 4.5))
    cx, cy = 720, 1120
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    up = ease((t - 0.4) / 0.8)
    if up < 1:
        pepper_lying(c, t, lift=0.6 + 0.4 * up, wag=True, sleepy=False)
    else:
        dog_stand(c, 720, KF - 6, t, s=1.0, face=-1, mood="happy", hop=abs(math.sin(t * 5)) * 6)
    kennel_front(c, K2, CARD_PEP)
    kid(c, 500, KF + 75, t, ELI, pose="reach", face=1, mood="laugh" if t > 1.6 else "open")
    c.restore()
    if t > 1.4:
        hearts_up(c, t - 1.4, 1200, 3, 5, 520, 880)
    tx, ty = scr(800, KF - 110, cx, cy, z)
    label_at(c, t, LAB[3], 860, 480, tx + 10, ty - 40, t0=1.4)
    overlay(c, t, CAP[3], cap_y=CAPY)


def d5(c, t):
    c.save()
    z = lerp(1.15, 1.25, ease(t / 4.5))
    cx, cy = 560, 1150
    camera(c, cx, cy, z)
    c.set_source_surface(BG, 0, 0)
    c.paint()
    puppy_bounce(c, t)
    kennel_front(c, K1, CARD_PUP)
    kennel_front(c, K2, CARD_ADOPT, open_=1.0)
    adult(c, 230, FEET + 40, t, MOM, face=1, mood="laugh")
    dog_stand(c, 650, FEET + 40, t, s=1.15, face=-1, mood="laugh", hop=abs(math.sin(t * 6)) * 20)
    kid(c, 450, FEET + 40, t, ELI, pose="reach", face=1, mood="laugh")
    c.restore()
    hearts_up(c, t, 1300, 9, 9, 250, 900)
    if t > 0.9:
        k = back_out((t - 0.9) / 0.4)
        put(c, BUBBLE, 560, 860, k, min(1, (t - 0.9) / 0.15))
    overlay(c, t, CAP[4], cap_y=CAPY)


def d6(c, t):
    c.save()
    z = lerp(1.25, 1.35, ease(t / 4.5))
    cx, cy = 560, 1280
    camera(c, cx, cy, z)
    c.set_source_surface(ROOM, 0, 0)
    c.paint()
    bx, by = 620, 1500
    dog_bed(c, bx, by)
    dog_lie(c, bx + 10, by - 40, t, s=0.95, face=1, lift=0.15, wag=True, sleepy=True,
            collar="#E63946")
    blanket(c, bx - 10, by - 20)
    dog_bed(c, bx, by, front=True)
    # Eli kneeling beside, petting
    DR.kid(c, 300, by - 50, t, ELI, face=1, mood="laugh", seated=True)
    src(c, ELI["pants"])
    rr(c, 230, by - 90, 170, 56, 28)
    c.fill()
    for fx_ in (240, 262):
        circ(c, fx_, by - 46, 18, "#FFFFFF")
    pet = math.sin(t * 3) * 14
    src(c, ELI["shirt"])
    c.set_line_width(22)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(340, by - 260)
    c.line_to(520 + pet, by - 150)
    c.stroke()
    circ(c, 520 + pet, by - 150, 15, ELI["skin"])
    c.restore()
    lx, ly = scr(bx + 70, by - 120, cx, cy, z)
    label_at(c, t, LAB[5], 820, 760, lx + 10, ly - 30, t0=1.0)
    hearts_up(c, t, 1250, 2, 5, 500, 900)
    overlay(c, t, CAP[5], cap_y=CAPY)


def d7(c, t):
    c.save()
    z = lerp(1.15, 1.22, ease(t / 5))
    cx, cy = 540, 1050
    camera(c, cx, cy, z)
    c.set_source_surface(R.BG_E, 0, 0)
    c.paint()
    x = lerp(170, 560, t / 5)
    pf = R.G + 70
    hands = kid(c, x, pf, t, ELI, pose="leash", walk=True, face=1, mood="laugh", s=1.0)
    tag = dog_stand(c, x + 230, pf, t * 0.6, s=0.95, face=1, mood="happy", walk=True)
    LP.leash(c, hands[1][0], hands[1][1], tag[0], tag[1])
    c.restore()
    R.leaves.draw(c, t)
    if t > 2.0:
        hearts_up(c, t - 2.0, 1250, 4, 7, 200, 900)
    overlay(c, t, CAP[6], cap_y=CAPY)


CAP = [
    caption_img([("EVERY FAMILY", WHT), ("WALKED RIGHT PAST", WHT), ("OLD PEPPER*", YEL)], size=80),
    caption_img([("THEY ALL WANTED", WHT), ("A PUPPY*", YEL)]),
    caption_img([("THEN ELI, 8,", WHT), ("STOPPED AT", WHT), ("HIS DOOR*", YEL)]),
    caption_img([("PEPPER WAGGED HIS", WHT), ("TAIL FOR THE FIRST", WHT), ("TIME IN MONTHS*", YEL)],
                size=76),
    caption_img([("ELI SAID", WHT), ("\"HE'S THE ONE!\"*", YEL)]),
    caption_img([("HIS FIRST COZY", WHT), ("BED IN YEARS*", YEL)]),
    caption_img([("NOW THEY TAKE", WHT), ("SLOW WALKS", WHT), ("EVERY DAY*", YEL)]),
]
LAB = [label_img("*pepper, 12*"), label_img("*still waiting*"), label_img("*eli, 8*"),
       label_img("*first wag*"), None, label_img("*new collar*"), None]

SCENES = [("d1", 4.5, d1), ("d2", 4.5, d2), ("d3", 4.5, d3), ("d4", 4.5, d4), ("d5", 4.5, d5),
          ("d6", 4.5, d6), ("d7", 5.0, d7)]


def mux():
    lst = f"{OUTDIR}/list.txt"
    with open(lst, "w") as f:
        for name, _, _ in SCENES:
            f.write(f"file '{OUTDIR}/{name}.mp4'\n")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-i", f"{OUTDIR}/music.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-shortest", "-movflags", "+faststart", f"{OUTDIR}/{SLUG}.mp4"], check=True)
    print("muxed", f"{OUTDIR}/{SLUG}.mp4")


def _bubble():
    txt = LS.text_surface("HE'S THE ONE!", 64, "#E63946", path=HAND)
    w, h = txt.get_width() + 70, txt.get_height() + 50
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
    c.set_source_surface(txt, 35, 25)
    c.paint()
    return s


BG = shelter_bg()
ROOM = room_bg()
CARD_PEP = LS.text_surface("PEPPER, 12", 40, "#3D405B", path=HAND)
CARD_PUP = LS.text_surface("NUTMEG, 1", 40, "#3D405B", path=HAND)
CARD_ADOPT = LS.text_surface("ADOPTED!", 46, "#E63946", path=HAND)
BUBBLE = _bubble()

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
