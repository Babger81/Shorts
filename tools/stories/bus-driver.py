import sys, os
sys.argv = [sys.argv[0]] + sys.argv[1:]
os.environ["OUT"] = "/home/claude/short/out2"
os.makedirs("/home/claude/short/out2", exist_ok=True)
sys.path.insert(0, "/home/claude/short")
import render as R
from render import *  # helpers
R.OUT = "/home/claude/short/out2"

GY = 1300  # street ground


def street_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, GY)
    for o, col in ((0, "#7FD1F5"), (0.7, "#C4EEFF"), (1, "#FFF1D6")):
        g.add_color_stop_rgba(o, *hx(col))
    c.set_source(g)
    c.paint()
    circ(c, 180, 330, 80, "#FFF4B0")
    rnd = random.Random(4)
    # houses
    cols = ["#F4A261", "#E76F51", "#8ECAE6", "#B5838D", "#90BE6D"]
    x = -40
    while x < W:
        w = rnd.randint(190, 260)
        h = rnd.randint(260, 360)
        col = cols[rnd.randrange(len(cols))]
        src(c, col)
        c.rectangle(x, GY - 140 - h, w, h)
        c.fill()
        src(c, "#6D4C41")
        c.move_to(x - 15, GY - 140 - h)
        c.line_to(x + w / 2, GY - 140 - h - 110)
        c.line_to(x + w + 15, GY - 140 - h)
        c.close_path()
        c.fill()
        for wx in (x + 35, x + w - 85):
            src(c, "#FFF8E1")
            c.rectangle(wx, GY - 140 - h + 60, 50, 60)
            c.fill()
        x += w + 30
    # trees between
    for tx in (260, 760):
        circ(c, tx, GY - 330, 85, "#6AB04C")
        circ(c, tx - 50, GY - 280, 65, "#78C255")
        circ(c, tx + 55, GY - 285, 65, "#5FA243")
    # sidewalk + road
    src(c, "#D9D4CC")
    c.rectangle(0, GY - 150, W, 150)
    c.fill()
    src(c, "#BEB7AD")
    c.rectangle(0, GY - 150, W, 12)
    c.fill()
    src(c, "#5A5A66")
    c.rectangle(0, GY, W, 260)
    c.fill()
    src(c, "#F6E05E")
    for dx in range(0, W, 160):
        rr(c, dx + 20, GY + 120, 90, 16, 8)
        c.fill()
    src(c, "#D9D4CC")
    c.rectangle(0, GY + 260, W, H)
    c.fill()
    src(c, "#BEB7AD")
    c.rectangle(0, GY + 260, W, 12)
    c.fill()
    # grass strip bottom
    src(c, "#7CCB5B")
    c.rectangle(0, GY + 470, W, H)
    c.fill()
    # bus stop sign
    src(c, "#555555")
    c.rectangle(60, GY - 470, 12, 340)
    c.fill()
    circ(c, 66, GY - 480, 42, "#E63946")
    return s


def bus(c, x, t, door_open=False, balloons=False):
    """x = left edge; bus spans 900 px, front at right."""
    y0, y1 = GY - 420, GY + 20
    if balloons:
        for i, (bx, col) in enumerate(((x + 150, "#E63946"), (x + 240, "#4361EE"), (x + 330, "#FFB703"))):
            by = y0 - 230 + math.sin(t * 2 + i) * 12
            src(c, "#444444", 0.7)
            c.set_line_width(3)
            c.move_to(bx, by + 60)
            c.curve_to(bx + 10, by + 140, bx - 10, y0 - 40, bx + 5, y0)
            c.stroke()
            c.save()
            c.translate(bx, by)
            c.scale(1, 1.2)
            circ(c, 0, 0, 52, col)
            circ(c, -16, -18, 12, "#FFFFFF", 0.5)
            c.restore()
    src(c, "#E0A800")
    rr(c, x + 8, y0 + 14, 900, y1 - y0, 40)
    c.fill()
    src(c, "#FFC300")
    rr(c, x, y0, 900, y1 - y0, 40)
    c.fill()
    # hood
    src(c, "#FFC300")
    rr(c, x + 820, y0 + 170, 160, y1 - y0 - 170, 30)
    c.fill()
    src(c, "#2B2D42")
    c.rectangle(x, y0 + 250, 980, 14)
    c.rectangle(x, y0 + 300, 980, 8)
    c.fill()
    # windows
    for i in range(5):
        src(c, "#BDE0FE")
        rr(c, x + 40 + i * 140, y0 + 50, 110, 140, 14)
        c.fill()
        src(c, "#FFFFFF", 0.45)
        c.move_to(x + 55 + i * 140, y0 + 175)
        c.line_to(x + 100 + i * 140, y0 + 65)
        c.line_to(x + 120 + i * 140, y0 + 65)
        c.line_to(x + 75 + i * 140, y0 + 175)
        c.fill()
    # driver window + door
    src(c, "#BDE0FE")
    rr(c, x + 760, y0 + 50, 130, 150, 16)
    c.fill()
    src(c, "#9AA5B1" if not door_open else "#2B2D42")
    rr(c, x + 720 - (0 if not door_open else 0), y0 + 220, 90, y1 - y0 - 260, 10)
    c.fill()
    if not door_open:
        src(c, "#BDE0FE")
        rr(c, x + 730, y0 + 235, 70, 120, 8)
        c.fill()
    # lights
    circ(c, x + 965, y0 + 330, 18, "#FFF3B0")
    circ(c, x + 20, y0 + 330, 16, "#E63946")
    # text band
    f = R.font(46, 900)
    # wheels
    for wx in (x + 180, x + 760):
        circ(c, wx, y1, 72, "#222222")
        circ(c, wx, y1, 34, "#9AA5B1")
        c.save()
        c.translate(wx, y1)
        c.rotate(t * 3)
        src(c, "#666666")
        c.rectangle(-4, -30, 8, 60)
        c.fill()
        c.restore()


BUS_LABEL = None


def bus_driver(c, bx, t, mood, **kw):
    bus(c, bx, t, **kw)
    c.save()
    rr(c, bx + 760, GY - 370, 130, 150, 16)
    c.clip()
    driver(c, bx + 825, GY - 270, t, mood, 0.8)
    src(c, "#FFFFFF", 0.18)
    c.paint()
    c.restore()


def driver(c, x, y, t, mood="happy", sc=1.0):
    """bust, head center at x,y"""
    c.save()
    c.translate(x, y)
    c.scale(sc, sc)
    sad = mood == "sad"
    src(c, "#1D3557")
    rr(c, -70, 70, 140, 120, 40)
    c.fill()
    src(c, "#F1FAEE")
    c.move_to(-20, 70)
    c.line_to(20, 70)
    c.line_to(0, 110)
    c.close_path()
    c.fill()
    circ(c, -60, 8, 14, "#C68B59")
    circ(c, 60, 8, 14, "#C68B59")
    circ(c, 0, 0, 62, "#C68B59")
    # cap
    src(c, "#1D3557")
    c.move_to(-66, -18)
    c.curve_to(-62, -88, 62, -88, 66, -18)
    c.close_path()
    c.fill()
    rr(c, -10, -30, 110, 18, 9)
    c.fill()
    circ(c, 0, -50, 12, "#FFC300")
    # beard (short, dark)
    src(c, "#3D2B1F")
    c.arc(0, 18, 58, 0.05 * math.pi, 0.95 * math.pi)
    c.close_path()
    c.fill()
    circ(c, 0, 20, 40, "#C68B59")
    # eyes
    for sx in (-1, 1):
        if sad:
            circ(c, sx * 24, 0, 7, "#2B2D42")
        else:
            src(c, "#2B2D42")
            c.set_line_width(6)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.arc(sx * 24, 4, 10, math.pi * 1.1, math.pi * 1.9)
            c.stroke()
        src(c, "#3D2B1F")
        c.set_line_width(7)
        c.move_to(sx * 12, -18 + (4 if sad else 0))
        c.line_to(sx * 36, -14 - (0 if sad else 6))
        c.stroke()
    circ(c, 0, 20, 8, "#A86F45")
    src(c, "#7A3E2B")
    c.set_line_width(6)
    if sad:
        c.arc(0, 56, 14, math.pi * 1.2, math.pi * 1.8)
        c.stroke()
    else:
        c.arc(0, 32, 20, 0.1 * math.pi, 0.9 * math.pi)
        c.close_path()
        src(c, "#FFFFFF")
        c.fill()
        if mood == "cry":
            for sx in (-1, 1):
                c.save()
                c.translate(sx * 40, 22 + (t * 40) % 30)
                c.scale(0.7, 1)
                circ(c, 0, 0, 8, "#8ECAE6")
                c.restore()
        circ(c, -42, 26, 11, "#F28482", 0.5)
        circ(c, 42, 26, 11, "#F28482", 0.5)
    c.restore()


def kid(c, x, feet, t, look, pose="stand", walk=False):
    """look: dict(skin, hair, top, bottom, boy, ties)"""
    ph = t * 9
    lift = 0
    if pose == "jump":
        lift = abs(math.sin(t * 6 + look.get("ph", 0))) * 38
    elif walk:
        lift = abs(math.sin(ph)) * 12
    y = feet - lift
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, sd in enumerate((-1, 1)):
        sw = math.sin(ph + i * math.pi) * 20 if walk else 0
        src(c, look["skin"])
        c.set_line_width(20)
        c.move_to(x + sd * 20, y - 95)
        c.line_to(x + sd * 20 + sw, y - 14)
        c.stroke()
        src(c, "#2B2D42")
        rr(c, x + sd * 20 + sw - 22, y - 22, 44, 24, 11)
        c.fill()
    if look.get("boy"):
        src(c, look["bottom"])
        rr(c, x - 48, y - 125, 96, 60, 14)
        c.fill()
        src(c, look["top"])
        rr(c, x - 50, y - 215, 100, 100, 26)
        c.fill()
    else:
        src(c, look["top"])
        c.move_to(x - 42, y - 215)
        c.line_to(x + 42, y - 215)
        c.line_to(x + 80, y - 88)
        c.curve_to(x + 30, y - 76, x - 30, y - 76, x - 80, y - 88)
        c.close_path()
        c.fill()
    src(c, look["skin"])
    c.set_line_width(18)
    if pose in ("cheer", "jump"):
        for sd in (-1, 1):
            c.move_to(x + sd * 40, y - 200)
            c.line_to(x + sd * 78, y - 285 + math.sin(t * 7 + sd) * 10)
            c.stroke()
    elif pose == "hold":
        for sd in (-1, 1):
            c.move_to(x + sd * 40, y - 200)
            c.line_to(x + sd * 30, y - 150)
            c.stroke()
    else:
        for sd in (-1, 1):
            c.move_to(x + sd * 40, y - 200)
            c.line_to(x + sd * 56, y - 120)
            c.stroke()
    hy = y - 282
    if not look.get("boy"):
        for sd in (-1, 1):
            circ(c, x + sd * 66, hy + 10, 28, look["hair"])
    circ(c, x, hy, 58, look["skin"])
    src(c, look["hair"])
    c.arc(x, hy - 6, 60, math.pi, 2 * math.pi)
    c.close_path()
    c.fill()
    for bx in (-34, -11, 11, 34):
        circ(c, x + bx, hy - 14, 16, look["hair"])
    if look.get("ties"):
        for sd in (-1, 1):
            circ(c, x + sd * 52, hy - 10, 10, look["ties"])
    for sd in (-1, 1):
        circ(c, x + sd * 22, hy + 14, 9, "#2B2D42")
        circ(c, x + sd * 22 + 3, hy + 10, 3, "#FFFFFF")
    circ(c, x - 36, hy + 34, 10, "#F28482", 0.55)
    circ(c, x + 36, hy + 34, 10, "#F28482", 0.55)
    src(c, "#7A3E2B")
    if pose in ("cheer", "jump"):
        c.arc(x, hy + 30, 14, 0, math.pi)
        c.close_path()
        c.fill()
    elif pose == "shh":
        circ(c, x, hy + 36, 6, "#7A3E2B")
    else:
        c.set_line_width(5)
        c.arc(x, hy + 28, 12, 0.15 * math.pi, 0.85 * math.pi)
        c.stroke()
    return y


def cake(c, x, y, t, s=1.0):
    c.save()
    c.translate(x, y)
    c.scale(s, s)
    src(c, "#FFFFFF")
    rr(c, -90, -10, 180, 20, 10)
    c.fill()
    src(c, "#F7A1C4")
    rr(c, -75, -80, 150, 75, 14)
    c.fill()
    src(c, "#FFF0F6")
    rr(c, -75, -86, 150, 22, 11)
    c.fill()
    for dx in (-45, 0, 45):
        circ(c, dx, -64, 8, "#E63946")
    for i, dx in enumerate((-40, 0, 40)):
        src(c, ["#4361EE", "#FFB703", "#2A9D8F"][i])
        c.rectangle(dx - 5, -130, 10, 44)
        c.fill()
        fl = 1 + math.sin(t * 20 + i) * 0.15
        c.save()
        c.translate(dx, -142)
        c.scale(1, 1.5 * fl)
        circ(c, 0, 0, 9, "#FFB703")
        circ(c, 0, 2, 5, "#FFF3B0")
        c.restore()
    c.restore()


def banner(c, x0, y0, x1, y1, t):
    sag = 40 + math.sin(t * 3) * 6
    c.move_to(x0, y0)
    c.curve_to(x0 + 60, y0 + sag, x1 - 60, y1 + sag, x1, y1)
    c.line_to(x1, y1 + 90)
    c.curve_to(x1 - 60, y1 + 90 + sag, x0 + 60, y0 + 90 + sag, x0, y0 + 90)
    c.close_path()
    src(c, "#FFFFFF")
    c.fill_preserve()
    src(c, "#E63946")
    c.set_line_width(6)
    c.stroke()


BANNER_TXT = None


class Confetti:
    def __init__(self, n, seed):
        r = random.Random(seed)
        cols = ["#E63946", "#FFB703", "#4361EE", "#2A9D8F", "#F72585", "#FFFFFF"]
        self.p = [(r.uniform(0, W), r.uniform(-900, 0), r.uniform(220, 420), r.uniform(0, 6), r.choice(cols))
                  for _ in range(n)]

    def draw(self, c, t):
        for x, y, v, ph, col in self.p:
            yy = y + v * t
            if yy > H + 20:
                continue
            c.save()
            c.translate(x + math.sin(t * 3 + ph) * 30, yy)
            c.rotate(t * 4 + ph)
            src(c, col)
            c.rectangle(-9, -5, 18, 10)
            c.fill()
            c.restore()


SB = street_bg()
CONF = Confetti(110, 9)
KIDS = [
    dict(skin="#E0AC69", hair="#4A2C2A", top="#FF6B8B", ties="#FFD166", ph=0),
    dict(skin="#8D5524", hair="#1B1B1B", top="#2A9D8F", bottom="#264653", boy=True, ph=1.3),
    dict(skin="#F1C27D", hair="#D4A017", top="#9B5DE5", ties="#00BBF9", ph=2.1),
]
BUS_X = 40


def s1(c, t):
    c.save()
    camera(c, 540, 960, 1.0)
    c.set_source_surface(SB, 0, 0)
    c.paint()
    bx = lerp(700, BUS_X, ease(t / 2.2))
    bus_driver(c, bx, t if t < 2.2 else 2.2, "happy")
    c.restore()
    overlay(c, t, CAP[0], LAB[0], (760, 690), (790, 750, 860, 915), cap_y=1560)


def s2(c, t):
    c.set_source_surface(SB_BLUR, 0, 0)
    c.paint()
    src(c, "#000000", 0.3)
    c.paint()
    c.save()
    c.translate(W / 2, 860)
    c.rotate(0.03)
    s = lerp(0.95, 1.05, ease(t / 4))
    c.scale(s, s)
    src(c, "#000000", 0.25)
    rr(c, -300 + 14, -340 + 18, 600, 680, 30)
    c.fill()
    src(c, "#FFFFFF")
    rr(c, -300, -340, 600, 680, 30)
    c.fill()
    src(c, "#E63946")
    rr(c, -300, -340, 600, 170, 30)
    c.fill()
    c.rectangle(-300, -200, 600, 30)
    c.fill()
    for rx in (-180, 180):
        circ(c, rx, -340, 22, "#555555")
    c.set_source_surface(CAL_TXT, -CAL_TXT.get_width() / 2, -330)
    c.paint()
    k = back_out((t - 0.8) / 0.5)
    if t > 0.8:
        cake(c, 0, 300, t, 1.0 * k)
    c.restore()
    overlay(c, t, CAP[1], cap_y=1560)


def s3(c, t):
    c.save()
    camera(c, BUS_X + 825, GY - 250, lerp(2.6, 2.8, ease(t / 4)))
    c.set_source_surface(SB, 0, 0)
    c.paint()
    bus_driver(c, BUS_X, 0, "sad")
    c.restore()
    overlay(c, t, CAP[2], cap_y=1520)


def bush(c, x, y, s):
    for dx, dy, r in ((-120, 0, 90), (-40, -50, 100), (60, -30, 100), (140, 10, 85), (0, 20, 100)):
        circ(c, x + dx * s, y + dy * s, r * s, "#4F9D3A")
    for dx, dy, r in ((-90, -30, 40), (30, -70, 45), (120, -20, 35)):
        circ(c, x + dx * s, y + dy * s, r * s, "#66B84D")


def s4(c, t):
    c.save()
    camera(c, 470, 1060, lerp(1.3, 1.4, ease(t / 4.5)))
    c.set_source_surface(SB, 0, 0)
    c.paint()
    for i, (kx, pose) in enumerate(((260, "shh"), (450, "hold"), (640, "stand"))):
        peek = 40 + math.sin(t * 2 + i) * 15
        fy = kid(c, kx, GY - 10 - peek, t, KIDS[i], pose)
    bush(c, 450, GY - 60, 1.55)
    c.restore()
    overlay(c, t, CAP[3], LAB[3], (470, 520), (470, 580, 450, 760), cap_y=1560)


def s5(c, t):
    c.save()
    camera(c, 540, 960, 1.0)
    c.set_source_surface(SB, 0, 0)
    c.paint()
    bus_driver(c, BUS_X, 0, "happy", door_open=True)
    ys = []
    for i, kx in enumerate((230, 450, 670)):
        ys.append(kid(c, kx, GY + 200, t, KIDS[i], "jump" if i != 1 else "hold"))
    cake(c, 450, ys[1] - 105, t, 0.7)
    banner(c, 130, 900, 790, 900, t)
    c.set_source_surface(BANNER_TXT, 460 - BANNER_TXT.get_width() / 2, 958)
    c.paint()
    src(c, "#555555")
    c.set_line_width(4)
    c.restore()
    CONF.draw(c, t)
    overlay(c, t, CAP[4], cap_y=1650)


def s6(c, t):
    c.save()
    camera(c, BUS_X + 825, GY - 250, lerp(2.6, 2.9, ease(t / 4.5)))
    c.set_source_surface(SB, 0, 0)
    c.paint()
    bus_driver(c, BUS_X, 0, "cry", door_open=True)
    c.restore()
    r = random.Random(5)
    for i in range(9):
        st = r.uniform(0, 2.5)
        x0 = r.uniform(140, 940)
        if t > st:
            u = t - st
            y = 1300 - u * 260
            heart(c, x0 + math.sin(u * 3 + i) * 30, y, r.uniform(40, 70),
                  r.choice(["#E63946", "#FF6B8B", "#FF8FA3"]), max(0, min(1, 1 - u / 4)))
    overlay(c, t, CAP[5], LAB[5], (W / 2 - 220, 280), (W / 2 - 170, 340, W / 2 - 90, 520), cap_y=1560)


def s7(c, t):
    c.save()
    camera(c, 540, 1060, 1.0)
    c.set_source_surface(SB, 0, 0)
    c.paint()
    bx = lerp(BUS_X, 520, ease((t - 1.0) / 3.5))
    for i, (kx, side) in enumerate(((120, 1), (110, 1), (100, 1))):
        pass
    bus_driver(c, bx, t, "happy", balloons=True)
    for i in range(3):
        circ(c, bx + 100 + i * 140 + 55, GY - 330, 30, KIDS[i]["skin"])
        src(c, KIDS[i]["hair"])
        c.arc(bx + 155 + i * 140, GY - 333, 31, math.pi, 2 * math.pi)
        c.fill()
    c.restore()
    if t > 2.6:
        k = back_out((t - 2.6) / 0.5)
        heart(c, W / 2, 560, 120 * k, "#E63946", 0.95)
    overlay(c, t, CAP[6], cap_y=1640)


def text_surface(txt, size, color, wght=900, stroke=0):
    f = R.font(size, wght)
    b = f.getbbox(txt, stroke_width=stroke)
    img = Image.new("RGBA", (b[2] - b[0] + 20, b[3] - b[1] + 20), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.text((10 - b[0], 10 - b[1]), txt, font=f, fill=color, stroke_width=stroke, stroke_fill="black")
    return pil_to_surface(img)


CAP = [
    caption_img([("HE DRIVES THEM", WHT), ("TO SCHOOL", WHT), ("EVERY MORNING*", YEL)]),
    caption_img([("BUT TODAY WAS", WHT), ("HIS BIRTHDAY*", YEL)]),
    caption_img([("HE THOUGHT", WHT), ("EVERYONE FORGOT*", YEL)]),
    caption_img([("THE KIDS HAD", WHT), ("A SECRET PLAN*", YEL)]),
    caption_img([("SURPRISE!*", YEL)], size=110),
    caption_img([("HE COULDN'T", WHT), ("STOP SMILING*", YEL)]),
    caption_img([("BEST BUS RIDE", WHT), ("EVER*", YEL)]),
]
LAB = [label_img("*mr. joe*"), None, None, label_img("*shhh*"), None, label_img("*his reaction*")]
CAL_TXT = None
SB_BLUR = None

SCENES = [("b1", 4.5, s1), ("b2", 4.0, s2), ("b3", 4.0, s3), ("b4", 4.5, s4), ("b5", 4.5, s5),
          ("b6", 4.5, s6), ("b7", 5.0, s7)]

if __name__ == "__main__":
    # calendar text
    f1 = R.font(64, 900)
    img = Image.new("RGBA", (600, 640), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for txt, y, size, col in (("MARCH", 40, 64, "white"), ("12", 190, 210, "#2B2D42")):
        f = R.font(size, 900)
        b = f.getbbox(txt)
        d.text(((600 - (b[2] - b[0])) / 2 - b[0], y), txt, font=f, fill=col)
    CAL_TXT = pil_to_surface(img)
    BANNER_TXT = text_surface("HAPPY BIRTHDAY MR. JOE!", 40, "#E63946")
    buf = bytes(SB.get_data())
    im = Image.frombuffer("RGBA", (W, H), buf, "raw", "BGRA", 0, 1).convert("RGB")
    im = im.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    SB_BLUR = pil_to_surface(im)
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
    for name, dur, fn in SCENES:
        if mode == "stills":
            R.still(name, dur * 0.8, fn)
        else:
            R.render_scene(name, dur, fn)
            print("done", name, flush=True)
