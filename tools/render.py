import cairocffi as cairo, numpy as np, subprocess, math, os, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
G = 1270  # ground line
OUT = os.environ.get("OUT", "/home/claude/short/out")
os.makedirs(OUT, exist_ok=True)

MONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
HAND = "/usr/share/fonts/truetype/google-fonts/ofl/comicrelief/ComicRelief-Bold.ttf"


def hx(c, a=1.0):
    c = c.lstrip("#")
    return (int(c[0:2], 16) / 255, int(c[2:4], 16) / 255, int(c[4:6], 16) / 255, a)


def src(ctx, c, a=1.0):
    ctx.set_source_rgba(*hx(c, a))


def lerp(a, b, t):
    return a + (b - a) * t


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def back_out(t):
    t = max(0.0, min(1.0, t))
    s = 1.9
    t -= 1
    return t * t * ((s + 1) * t + s) + 1


def rr(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    ctx.close_path()


def circ(ctx, x, y, r, c, a=1.0):
    ctx.arc(x, y, r, 0, 2 * math.pi)
    src(ctx, c, a)
    ctx.fill()


def heart(ctx, x, y, s, c, a=1.0):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.move_to(0, 0.35)
    ctx.curve_to(-1.0, -0.35, -0.45, -1.05, 0, -0.45)
    ctx.curve_to(0.45, -1.05, 1.0, -0.35, 0, 0.35)
    ctx.close_path()
    ctx.restore()
    src(ctx, c, a)
    ctx.fill()


# ---------------------------------------------------------------- backgrounds
def tree(ctx, x, base, h, cols, rnd):
    src(ctx, "#6B4226")
    rr(ctx, x - 22, base - h, 44, h, 10)
    ctx.fill()
    for i in range(14):
        ang = rnd.uniform(0, 2 * math.pi)
        d = rnd.uniform(0, 95)
        r = rnd.uniform(60, 105)
        circ(ctx, x + math.cos(ang) * d * 1.2, base - h - 40 + math.sin(ang) * d * 0.8, r,
             cols[i % len(cols)])


def make_bg(kind):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(s)
    rnd = random.Random(7)
    if kind == "eve":
        sky = [(0, "#F7B267"), (0.45, "#F4845F"), (1, "#F79D84")]
        hills = ["#C9805E", "#A86A52"]
        grass = ("#8DBF5A", "#6FA544")
        leaves = ["#E76F51", "#F4A261", "#E9C46A", "#D1603D"]
        sun = (820, 520, "#FFE8A3")
    else:
        sky = [(0, "#5BC0EB"), (0.6, "#9BE0F5"), (1, "#D8F3FF")]
        hills = ["#86C46B", "#6DB05A"]
        grass = ("#7CCB5B", "#5DB443")
        leaves = ["#F4A261", "#E9C46A", "#E76F51", "#F7C873"]
        sun = (860, 330, "#FFF4B0")
    g = cairo.LinearGradient(0, 0, 0, G)
    for o, c in sky:
        g.add_color_stop_rgba(o, *hx(c))
    ctx.set_source(g)
    ctx.paint()
    # sun glow
    rg = cairo.RadialGradient(sun[0], sun[1], 40, sun[0], sun[1], 420)
    rg.add_color_stop_rgba(0, *hx(sun[2], 0.9))
    rg.add_color_stop_rgba(1, *hx(sun[2], 0))
    ctx.set_source(rg)
    ctx.paint()
    circ(ctx, sun[0], sun[1], 95, sun[2])
    # hills
    for i, c in enumerate(hills):
        y0 = 1000 + i * 90
        ctx.move_to(0, G)
        ctx.line_to(0, y0)
        ctx.curve_to(300, y0 - 140 + i * 40, 650, y0 + 80, W, y0 - 90)
        ctx.line_to(W, G)
        ctx.close_path()
        src(ctx, c)
        ctx.fill()
    # trees
    tree(ctx, 120, G - 20, 330, leaves, rnd)
    tree(ctx, 980, G - 40, 280, leaves[::-1], rnd)
    # grass
    g = cairo.LinearGradient(0, G - 60, 0, H)
    g.add_color_stop_rgba(0, *hx(grass[0]))
    g.add_color_stop_rgba(1, *hx(grass[1]))
    ctx.rectangle(0, G - 60, W, H)
    ctx.set_source(g)
    ctx.fill()
    # path
    ctx.move_to(-50, G + 30)
    ctx.curve_to(400, G - 10, 700, G - 10, W + 50, G + 30)
    ctx.line_to(W + 50, G + 160)
    ctx.curve_to(700, G + 120, 400, G + 120, -50, G + 160)
    ctx.close_path()
    src(ctx, "#E8D3A9")
    ctx.fill()
    # grass tufts
    for i in range(70):
        x = rnd.uniform(0, W)
        y = rnd.uniform(G + 170, H)
        src(ctx, grass[1], 0.8)
        ctx.set_line_width(5)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for dx in (-10, 0, 10):
            ctx.move_to(x, y)
            ctx.line_to(x + dx * 1.5, y - 24)
        ctx.stroke()
    # lamp post
    src(ctx, "#2F3E46")
    ctx.rectangle(895, 860, 16, G - 860)
    ctx.fill()
    rr(ctx, 872, 820, 62, 60, 12)
    ctx.fill()
    circ(ctx, 903, 850, 20, "#FFE8A3" if kind == "eve" else "#DDE7EA")
    # bench
    wood, dark = "#A0522D", "#6E3A1F"
    src(ctx, dark)
    for x in (360, 720):
        ctx.rectangle(x, 1110, 20, G - 1100)
    ctx.fill()
    for y in (960, 1010):
        src(ctx, wood)
        rr(ctx, 320, y, 440, 36, 8)
        ctx.fill()
    src(ctx, dark)
    ctx.rectangle(355, 960, 16, 160)
    ctx.rectangle(710, 960, 16, 160)
    ctx.fill()
    src(ctx, wood)
    rr(ctx, 305, 1090, 470, 34, 8)
    ctx.fill()
    src(ctx, dark, 0.5)
    ctx.rectangle(305, 1118, 470, 8)
    ctx.fill()
    return s


# ---------------------------------------------------------------- characters
SKIN_M, SKIN_G = "#F1C27D", "#E3A872"


def draw_man(ctx, x, hip, t, mood="sad", kites=False):
    bob = math.sin(t * 2.2) * 3
    sad = mood == "sad"
    hy = hip + bob
    # legs (front-facing, sitting on bench edge)
    for dx in (-38, 38):
        src(ctx, "#4A4E69")
        rr(ctx, x + dx - 28, hip - 10, 56, G - hip - 5, 20)
        ctx.fill()
        src(ctx, "#3B2A20")
        rr(ctx, x + dx - 36, G - 28, 72, 34, 14)
        ctx.fill()
    # torso
    src(ctx, "#8B5A3C")
    rr(ctx, x - 82, hy - 200, 164, 215, 46)
    ctx.fill()
    # shirt V
    ctx.move_to(x - 30, hy - 196)
    ctx.line_to(x + 30, hy - 196)
    ctx.line_to(x, hy - 120)
    ctx.close_path()
    src(ctx, "#F2E8CF")
    ctx.fill()
    for by in (-100, -60, -20):
        circ(ctx, x, hy + by, 6, "#5C3A24")
    # arms
    for side in (-1, 1):
        src(ctx, "#7A4E33")
        rr(ctx, x + side * 80 - 24, hy - 185, 48, 165, 24)
        ctx.fill()
        circ(ctx, x + side * 70, hy - 18, 24, SKIN_M)
    # head
    hcy = hy - 262 + (8 if sad else 0)
    circ(ctx, x - 62, hcy + 5, 16, SKIN_M)
    circ(ctx, x + 62, hcy + 5, 16, SKIN_M)
    circ(ctx, x, hcy, 66, SKIN_M)
    # grey hair sides
    for side in (-1, 1):
        circ(ctx, x + side * 58, hcy - 18, 20, "#D9D9D9")
    # flat cap
    src(ctx, "#6C757D")
    ctx.move_to(x - 72, hcy - 22)
    ctx.curve_to(x - 70, hcy - 95, x + 70, hcy - 95, x + 72, hcy - 22)
    ctx.close_path()
    ctx.fill()
    src(ctx, "#495057")
    rr(ctx, x - 80, hcy - 32, 160, 20, 10)
    ctx.fill()
    # brows
    src(ctx, "#E9ECEF")
    ctx.set_line_width(9)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1, 1):
        if sad:
            ctx.move_to(x + side * 14, hcy - 2)
            ctx.line_to(x + side * 44, hcy + 6)
        else:
            ctx.move_to(x + side * 14, hcy - 6)
            ctx.line_to(x + side * 44, hcy - 10)
        ctx.stroke()
    # glasses + eyes
    for side in (-1, 1):
        ex = x + side * 27
        if sad:
            circ(ctx, ex, hcy + 22, 6, "#2B2D42")
        else:
            src(ctx, "#2B2D42")
            ctx.set_line_width(6)
            ctx.arc(ex, hcy + 26, 9, math.pi * 1.1, math.pi * 1.9)
            ctx.stroke()
        src(ctx, "#2B2D42")
        ctx.set_line_width(5)
        ctx.arc(ex, hcy + 22, 20, 0, 2 * math.pi)
        ctx.stroke()
    ctx.move_to(x - 7, hcy + 20)
    ctx.line_to(x + 7, hcy + 20)
    ctx.stroke()
    # nose
    circ(ctx, x, hcy + 40, 9, "#E0A96D")
    # moustache
    src(ctx, "#E9ECEF")
    ctx.save()
    ctx.translate(x, hcy + 53)
    ctx.scale(1, 0.45)
    ctx.arc(-14, 0, 17, 0, 2 * math.pi)
    ctx.arc(14, 0, 17, 0, 2 * math.pi)
    ctx.restore()
    ctx.fill()
    # mouth
    src(ctx, "#7A3E2B")
    ctx.set_line_width(6)
    if sad:
        ctx.arc(x, hcy + 82, 14, math.pi * 1.15, math.pi * 1.85)
    else:
        ctx.arc(x, hcy + 60, 20, math.pi * 0.15, math.pi * 0.85)
    ctx.stroke()
    if not sad:
        circ(ctx, x - 44, hcy + 48, 13, "#F28482", 0.55)
        circ(ctx, x + 44, hcy + 48, 13, "#F28482", 0.55)
    if kites:
        kite(ctx, x + 150, hip - 140, 1.0, "#E63946", "#FFD166", -0.15, t)
        kite(ctx, x + 215, hip - 100, 0.8, "#4361EE", "#4CC9F0", 0.2, t + 1)


def kite(ctx, x, y, s, c1, c2, rot, t, tail=True):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    ctx.scale(s, s)
    pts = [(0, -110), (75, -10), (0, 120), (-75, -10)]
    for i, c in enumerate((c1, c2, c1, c2)):
        ctx.move_to(0, -10)
        ctx.line_to(*pts[i])
        ctx.line_to(*pts[(i + 1) % 4])
        ctx.close_path()
        src(ctx, c)
        ctx.fill()
    src(ctx, "#1D1D1D", 0.6)
    ctx.set_line_width(4)
    ctx.move_to(0, -110)
    ctx.line_to(0, 120)
    ctx.move_to(-75, -10)
    ctx.line_to(75, -10)
    ctx.stroke()
    if tail:
        ctx.move_to(0, 120)
        for i in range(1, 7):
            ctx.line_to(math.sin(t * 4 + i) * 22, 120 + i * 32)
        ctx.stroke()
        for i in range(1, 6):
            bx, by = math.sin(t * 4 + i) * 22, 120 + i * 32
            ctx.save()
            ctx.translate(bx, by)
            ctx.rotate(0.6)
            src(ctx, c1 if i % 2 else c2)
            ctx.rectangle(-10, -5, 20, 10)
            ctx.fill()
            ctx.restore()
    ctx.restore()


def draw_paper_small(ctx, x, y, rot):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(rot)
    src(ctx, "#FFFFFF")
    rr(ctx, -55, -42, 110, 84, 4)
    ctx.fill()
    heart(ctx, 0, 8, 26, "#E63946")
    circ(ctx, 34, -24, 9, "#FFB703")
    ctx.restore()


def draw_girl(ctx, x, feet, t, walking=False, hold=None, excited=False, face=1):
    ph = t * 9
    lift = abs(math.sin(ph)) * 14 if walking else 0
    if excited:
        lift = abs(math.sin(t * 7)) * 30
    y = feet - lift
    # legs
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, side in enumerate((-1, 1)):
        sw = math.sin(ph + i * math.pi) * 22 if walking else 0
        src(ctx, SKIN_G)
        ctx.set_line_width(20)
        ctx.move_to(x + side * 20, y - 95)
        ctx.line_to(x + side * 20 + sw, y - 14)
        ctx.stroke()
        src(ctx, "#D62828")
        rr(ctx, x + side * 20 + sw - 22, y - 22, 44, 24, 11)
        ctx.fill()
    # dress
    src(ctx, "#FFC300")
    ctx.move_to(x - 42, y - 215)
    ctx.line_to(x + 42, y - 215)
    ctx.line_to(x + 82, y - 88)
    ctx.curve_to(x + 30, y - 74, x - 30, y - 74, x - 82, y - 88)
    ctx.close_path()
    ctx.fill()
    src(ctx, "#FFFFFF")
    ctx.move_to(x - 30, y - 215)
    ctx.line_to(x + 30, y - 215)
    ctx.line_to(x, y - 190)
    ctx.close_path()
    ctx.fill()
    # arms
    src(ctx, SKIN_G)
    ctx.set_line_width(18)
    if hold == "paper":
        for side in (-1, 1):
            ctx.move_to(x + side * 38, y - 200)
            ctx.line_to(x + side * 30 + face * 40, y - 150)
            ctx.stroke()
        draw_paper_small(ctx, x + face * 55, y - 160, 0.08 * face)
    elif excited:
        for side in (-1, 1):
            ctx.move_to(x + side * 38, y - 200)
            ctx.line_to(x + side * 75, y - 280 + math.sin(t * 7) * 10)
            ctx.stroke()
    else:
        for i, side in enumerate((-1, 1)):
            sw = math.sin(ph + i * math.pi + math.pi) * 14 if walking else 0
            ctx.move_to(x + side * 38, y - 200)
            ctx.line_to(x + side * 55 + sw, y - 120)
            ctx.stroke()
    # head
    hy = y - 282
    # pigtails
    for side in (-1, 1):
        circ(ctx, x + side * 68, hy - 4 + math.sin(t * 6 + side) * 3, 30, "#4A2C2A")
        circ(ctx, x + side * 50, hy - 14, 11, "#E63946")
    circ(ctx, x, hy, 60, SKIN_G)
    src(ctx, "#4A2C2A")
    ctx.arc(x, hy - 5, 62, math.pi, 2 * math.pi)
    ctx.close_path()
    ctx.fill()
    # bangs scallops
    for bx in (-36, -12, 12, 36):
        circ(ctx, x + bx, hy - 12, 17, "#4A2C2A")
    # eyes
    for side in (-1, 1):
        ex = x + side * 22 + face * 6
        circ(ctx, ex, hy + 16, 10, "#2B2D42")
        circ(ctx, ex + 3, hy + 12, 3.5, "#FFFFFF")
    circ(ctx, x - 36 + face * 6, hy + 36, 11, "#F28482", 0.6)
    circ(ctx, x + 36 + face * 6, hy + 36, 11, "#F28482", 0.6)
    src(ctx, "#7A3E2B")
    ctx.set_line_width(5)
    if excited:
        ctx.arc(x + face * 6, hy + 34, 14, 0, math.pi)
        ctx.close_path()
        ctx.fill()
    else:
        ctx.arc(x + face * 6, hy + 30, 13, math.pi * 0.15, math.pi * 0.85)
        ctx.stroke()


# ---------------------------------------------------------------- captions
def font(size, wght=900, path=MONT):
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_axes([wght])
    except Exception:
        pass
    return f


def pil_to_surface(img):
    a = np.array(img.convert("RGBA")).astype(np.uint16)
    al = a[..., 3:4]
    rgb = (a[..., :3] * al // 255).astype(np.uint8)
    bgra = np.dstack([rgb[..., 2], rgb[..., 1], rgb[..., 0], a[..., 3].astype(np.uint8)])
    data = bytearray(bgra.tobytes())
    h, w = bgra.shape[:2]
    s = cairo.ImageSurface.create_for_data(data, cairo.FORMAT_ARGB32, w, h, w * 4)
    s._keep = data
    return s


def caption_img(lines, size=82):
    """lines: list of (text, color)"""
    f = font(size)
    pad = 20
    boxes = [f.getbbox(t, stroke_width=11) for t, _ in lines]
    widths = [b[2] - b[0] for b in boxes]
    lh = size * 1.12
    w = max(widths) + pad * 2
    h = int(lh * len(lines) + pad * 2)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, (t, c) in enumerate(lines):
        x = (w - widths[i]) / 2 - boxes[i][0]
        y = pad + i * lh
        d.text((x, y), t, font=f, fill=c, stroke_width=11, stroke_fill="black")
    return pil_to_surface(img)


def label_img(text, size=50):
    f = font(size, 800)
    b = f.getbbox(text, stroke_width=7)
    img = Image.new("RGBA", (b[2] - b[0] + 30, b[3] - b[1] + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.text((15 - b[0], 15 - b[1]), text, font=f, fill="white", stroke_width=7, stroke_fill="black")
    return pil_to_surface(img)


YEL, WHT = "#FFE135", "#FFFFFF"


def put(ctx, surf, cx, cy, sc=1.0, alpha=1.0):
    w, h = surf.get_width(), surf.get_height()
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(sc, sc)
    ctx.set_source_surface(surf, -w / 2, -h / 2)
    ctx.paint_with_alpha(alpha)
    ctx.restore()


def arrow(ctx, x0, y0, x1, y1, a=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ang = math.atan2(y1 - y0, x1 - x0)
    for lw, c in ((16, "#000000"), (8, "#FFFFFF")):
        src(ctx, c, a)
        ctx.set_line_width(lw)
        ctx.move_to(x0, y0)
        ctx.line_to(x1, y1)
        for d in (2.5, -2.5):
            ctx.move_to(x1, y1)
            ctx.line_to(x1 - 30 * math.cos(ang + d / 6), y1 - 30 * math.sin(ang + d / 6))
        ctx.stroke()


def overlay(ctx, t, cap, lab=None, lab_pos=None, arr=None, cap_y=1500):
    k = back_out((t - 0.15) / 0.3)
    if t > 0.15:
        put(ctx, cap, W / 2, cap_y, 0.6 + 0.4 * k, min(1, (t - 0.15) / 0.12))
    if lab and t > 0.7:
        a = min(1, (t - 0.7) / 0.2)
        put(ctx, lab, lab_pos[0], lab_pos[1], 0.8 + 0.2 * back_out((t - 0.7) / 0.3), a)
        if arr:
            arrow(ctx, *arr, a=a)


# ---------------------------------------------------------------- particles
class Leaves:
    def __init__(self, n, seed, cols):
        r = random.Random(seed)
        self.p = [(r.uniform(0, W), r.uniform(-H, H), r.uniform(60, 130), r.uniform(0, 6),
                   r.choice(cols), r.uniform(14, 24)) for _ in range(n)]

    def draw(self, ctx, t):
        for x, y, v, ph, c, s in self.p:
            yy = (y + v * t) % (H + 200) - 100
            xx = x + math.sin(t * 1.3 + ph) * 40
            ctx.save()
            ctx.translate(xx, yy)
            ctx.rotate(t * 1.5 + ph)
            ctx.scale(1, 0.55)
            circ(ctx, 0, 0, s, c, 0.9)
            ctx.restore()


# ---------------------------------------------------------------- scene engine
def camera(ctx, cx, cy, z):
    cx = min(max(cx, W / (2 * z)), W - W / (2 * z))
    cy = min(max(cy, H / (2 * z)), H - H / (2 * z))
    ctx.translate(W / 2, H / 2)
    ctx.scale(z, z)
    ctx.translate(-cx, -cy)


def render_scene(name, dur, draw):
    n = int(round(dur * FPS))
    tmp = f"{OUT}/{name}.tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset",
                          "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp],
                         stdin=subprocess.PIPE)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    for i in range(n):
        ctx = cairo.Context(surf)
        ctx.set_source_rgb(0, 0, 0)
        ctx.paint()
        draw(ctx, i / FPS)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    if p.wait() == 0:
        os.replace(tmp, f"{OUT}/{name}.mp4")
    else:
        sys.exit("ffmpeg failed " + name)


def still(name, t, draw):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    draw(ctx, t)
    surf.write_to_png(f"{OUT}/still_{name}.png")


# ---------------------------------------------------------------- the story
BG_E = make_bg("eve")
BG_D = make_bg("day")
LEAF_COLS = ["#E76F51", "#F4A261", "#E9C46A", "#D1603D"]
leaves = Leaves(14, 3, LEAF_COLS)
MAN_X, HIP = 600, 1100


def world(ctx, bg, t):
    ctx.set_source_surface(bg, 0, 0)
    ctx.paint()


def s1(ctx, t):
    ctx.save()
    z = lerp(1.0, 1.18, ease(t / 4.5))
    camera(ctx, MAN_X - 20, 1050, z)
    world(ctx, BG_E, t)
    draw_man(ctx, MAN_X, HIP, t, "sad")
    ctx.restore()
    leaves.draw(ctx, t)
    overlay(ctx, t, CAP[0], LAB[0], (W / 2 - 220, 300), (W / 2 - 160, 350, W / 2 - 60, 560))


def s2(ctx, t):
    ctx.save()
    z = lerp(1.35, 1.45, ease(t / 4))
    camera(ctx, lerp(330, 300, ease(t / 4)), 1020, z)
    world(ctx, BG_E, t)
    draw_man(ctx, MAN_X, HIP, t, "sad")
    draw_girl(ctx, 175, G + 50, t, face=1)
    ctx.restore()
    leaves.draw(ctx, t + 4.5)
    overlay(ctx, t, CAP[1], LAB[1], (330, 600), (300, 660, 255, 830))


def s3(ctx, t):
    ctx.save()
    z = lerp(1.15, 1.25, ease(t / 5))
    camera(ctx, 480, 1060, z)
    world(ctx, BG_E, t)
    draw_man(ctx, MAN_X, HIP, t, "sad")
    gx = lerp(-80, 400, ease(t / 3.4))
    walking = t < 3.3
    draw_girl(ctx, gx, G + 55, t, walking=walking, hold="paper", face=1)
    ctx.restore()
    leaves.draw(ctx, t + 8.5)
    overlay(ctx, t, CAP[2])


PAPER = None


def make_paper():
    pw, ph = 760, 980
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, pw, ph)
    c = cairo.Context(s)
    src(c, "#FFFDF7")
    c.paint()
    rnd = random.Random(11)

    def crayon(pts, col, lw=14):
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        for k in range(2):
            src(c, col, 0.75)
            c.set_line_width(lw - k * 4)
            c.move_to(pts[0][0] + rnd.uniform(-3, 3), pts[0][1] + rnd.uniform(-3, 3))
            for x, y in pts[1:]:
                c.line_to(x + rnd.uniform(-3, 3), y + rnd.uniform(-3, 3))
            c.stroke()

    # sun
    circ(c, 640, 120, 60, "#FFB703", 0.85)
    for i in range(10):
        a = i * math.pi / 5
        crayon([(640 + math.cos(a) * 80, 120 + math.sin(a) * 80),
                (640 + math.cos(a) * 115, 120 + math.sin(a) * 115)], "#FB8500", 10)
    # grass
    crayon([(x, 820 + (12 if (x // 40) % 2 else 0)) for x in range(20, 760, 40)], "#2A9D8F", 16)
    # bench
    crayon([(80, 640), (680, 640)], "#8B5A2B", 22)
    crayon([(110, 640), (110, 800)], "#8B5A2B", 16)
    crayon([(650, 640), (650, 800)], "#8B5A2B", 16)
    # grandpa (tall)
    circ(c, 250, 330, 62, "#F4A261", 0.8)
    crayon([(180, 290), (250, 250), (320, 290), (180, 290)], "#555555", 18)  # cap
    crayon([(250, 392), (250, 600)], "#8B5A3C", 20)
    crayon([(250, 600), (200, 800)], "#3D405B", 16)
    crayon([(250, 600), (300, 800)], "#3D405B", 16)
    crayon([(250, 450), (170, 530)], "#8B5A3C", 14)
    crayon([(250, 450), (380, 520)], "#8B5A3C", 14)
    for ex in (228, 272):
        circ(c, ex, 322, 7, "#222222")
    c.set_line_width(7)
    src(c, "#222222")
    c.arc(250, 345, 24, 0.2 * math.pi, 0.8 * math.pi)
    c.stroke()
    # girl (small)
    circ(c, 470, 470, 50, "#E9A06B", 0.8)
    circ(c, 418, 455, 22, "#5C3A21", 0.9)
    circ(c, 522, 455, 22, "#5C3A21", 0.9)
    c.move_to(470, 520)
    c.line_to(420, 680)
    c.line_to(520, 680)
    c.close_path()
    src(c, "#FFC300", 0.85)
    c.fill()
    crayon([(445, 680), (440, 800)], "#E9A06B", 12)
    crayon([(495, 680), (500, 800)], "#E9A06B", 12)
    crayon([(450, 560), (380, 520)], "#E9A06B", 12)
    for ex in (452, 488):
        circ(c, ex, 465, 6, "#222222")
    c.set_line_width(6)
    src(c, "#222222")
    c.arc(470, 485, 18, 0.2 * math.pi, 0.8 * math.pi)
    c.stroke()
    # heart above
    heart(c, 365, 190, 70, "#E63946", 0.9)
    # text
    img = Image.new("RGBA", (pw, 140), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = ImageFont.truetype(HAND, 74)
    txt = "you're not alone :)"
    b = f.getbbox(txt)
    d.text(((pw - (b[2] - b[0])) / 2, 20), txt, font=f, fill="#3A86FF")
    ts = pil_to_surface(img)
    c.set_source_surface(ts, 0, 840)
    c.paint()
    return s


BLUR_E = None


def s4(ctx, t):
    ctx.set_source_surface(BLUR_E, 0, 0)
    ctx.paint()
    src(ctx, "#000000", 0.25)
    ctx.paint()
    ctx.save()
    sc = lerp(0.98, 1.06, ease(t / 4.5))
    ctx.translate(W / 2, 880)
    ctx.rotate(-0.04 + math.sin(t * 1.4) * 0.012)
    ctx.scale(sc, sc)
    src(ctx, "#000000", 0.25)
    rr(ctx, -380 + 14, -490 + 18, 760, 980, 6)
    ctx.fill()
    ctx.set_source_surface(PAPER, -380, -490)
    ctx.paint()
    # small hands holding the sheet
    for hx_ in (-372, 372):
        circ(ctx, hx_, 486, 34, SKIN_G)
    ctx.restore()
    overlay(ctx, t, CAP[3], LAB[3], (W / 2, 250), None, cap_y=1560)


def s5(ctx, t):
    ctx.save()
    z = lerp(2.0, 2.3, ease(t / 4.5))
    camera(ctx, MAN_X - 40, 860, z)
    world(ctx, BG_E, t)
    draw_man(ctx, MAN_X, HIP, t, "happy")
    draw_girl(ctx, 290, G + 55, t, face=1)
    draw_paper_small(ctx, MAN_X - 40, HIP - 40, -0.1)
    ctx.restore()
    # floating hearts
    r = random.Random(5)
    for i in range(9):
        st = r.uniform(0, 2.5)
        x0 = r.uniform(140, 940)
        if t > st:
            u = (t - st)
            y = 1300 - u * 260
            if y > -100:
                heart(ctx, x0 + math.sin(u * 3 + i) * 30, y, r.uniform(40, 70),
                      r.choice(["#E63946", "#FF6B8B", "#FF8FA3"]), max(0, min(1, 1 - u / 4)))
    overlay(ctx, t, CAP[4], LAB[4], (W / 2 - 200, 300), (W / 2 - 150, 360, W / 2 - 90, 560))


def s6(ctx, t):
    ctx.save()
    z = lerp(1.1, 1.2, ease(t / 4.5))
    camera(ctx, 560, 1040, z)
    world(ctx, BG_D, t)
    draw_man(ctx, MAN_X, HIP, t, "happy", kites=True)
    gx = lerp(-80, 330, ease(t / 2.2))
    draw_girl(ctx, gx, G + 55, t, walking=t < 2.2, excited=t >= 2.2, face=1)
    ctx.restore()
    overlay(ctx, t, CAP[5], LAB[5], (870, 560), (870, 620, 820, 790))


SKY = None


def s7(ctx, t):
    ctx.set_source_surface(SKY, 0, -lerp(0, 120, ease(t / 5)))
    ctx.paint()
    # clouds
    for i, (cx, cy, s) in enumerate([(200, 300, 1.0), (800, 700, 0.8), (450, 1100, 1.2), (900, 250, 0.6)]):
        x = (cx + t * (20 + i * 8)) % (W + 300) - 150
        for dx, dy, r in ((0, 0, 60), (55, -20, 70), (115, 5, 55), (55, 25, 55)):
            circ(ctx, x + dx * s, cy + dy * s, r * s, "#FFFFFF", 0.9)
    k1 = (360 + math.sin(t * 1.3) * 40, 520 + math.sin(t * 1.7) * 30)
    k2 = (720 + math.sin(t * 1.1 + 1) * 40, 760 + math.sin(t * 1.5 + 2) * 30)
    src(ctx, "#333333", 0.7)
    ctx.set_line_width(3)
    for (kx, ky), (bx, by) in ((k1, (470, H + 10)), (k2, (610, H + 10))):
        ctx.move_to(kx, ky + 40)
        ctx.curve_to(kx + 20, ky + 600, bx - 40, by - 500, bx, by)
        ctx.stroke()
    kite(ctx, *k1, 1.35, "#E63946", "#FFD166", -0.2 + math.sin(t * 2) * 0.08, t)
    kite(ctx, *k2, 1.1, "#4361EE", "#4CC9F0", 0.25 + math.sin(t * 2 + 1) * 0.08, t + 1)
    # birds
    src(ctx, "#2B2D42", 0.8)
    ctx.set_line_width(5)
    for i in range(3):
        bx = (t * 70 + i * 90) % (W + 200) - 100
        by = 380 + i * 40
        f = math.sin(t * 8 + i) * 10
        ctx.move_to(bx - 22, by - f)
        ctx.curve_to(bx - 10, by - 12, bx - 4, by - 6, bx, by)
        ctx.curve_to(bx + 4, by - 6, bx + 10, by - 12, bx + 22, by - f)
        ctx.stroke()
    if t > 2.6:
        k = back_out((t - 2.6) / 0.5)
        heart(ctx, W / 2, 1180, 120 * k, "#E63946", 0.95)
    overlay(ctx, t, CAP[6], cap_y=1520)


def make_sky():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H + 140)
    c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, H + 140)
    g.add_color_stop_rgba(0, *hx("#3FA7D6"))
    g.add_color_stop_rgba(1, *hx("#BDEBFF"))
    c.set_source(g)
    c.paint()
    rg = cairo.RadialGradient(880, 180, 40, 880, 180, 380)
    rg.add_color_stop_rgba(0, *hx("#FFF4B0", 0.9))
    rg.add_color_stop_rgba(1, *hx("#FFF4B0", 0))
    c.set_source(rg)
    c.paint()
    circ(c, 880, 180, 85, "#FFF4B0")
    return s


CAP = [
    caption_img([("HE SAT ALONE ON", WHT), ("THIS BENCH", WHT), ("EVERY SINGLE DAY*", YEL)]),
    caption_img([("UNTIL ONE LITTLE", WHT), ("GIRL NOTICED HIM*", YEL)]),
    caption_img([("SHE WALKED OVER", WHT), ("WITH A GIFT*", YEL)]),
    caption_img([("SHE DREW THEM", WHT), ("AS BEST FRIENDS*", YEL)]),
    caption_img([("HE HADN'T SMILED", WHT), ("LIKE THIS IN YEARS*", YEL)]),
    caption_img([("THE NEXT DAY HE", WHT), ("BROUGHT A SURPRISE*", YEL)]),
    caption_img([("NOW THEY FLY KITES", WHT), ("EVERY SATURDAY*", YEL)]),
]
LAB = [label_img("*walter, 78*"), label_img("*watching*"), None, label_img("*her drawing*"),
       label_img("*his reaction*"), label_img("*two kites*")]

SCENES = [("s1", 4.5, s1), ("s2", 4.0, s2), ("s3", 5.0, s3), ("s4", 4.5, s4), ("s5", 4.5, s5),
          ("s6", 4.5, s6), ("s7", 5.0, s7)]

if __name__ == "__main__":
    PAPER = make_paper()
    SKY = make_sky()
    buf = bytes(BG_E.get_data())
    im = Image.frombuffer("RGBA", (W, H), buf, "raw", "BGRA", 0, 1).convert("RGB")
    im = im.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
    BLUR_E = pil_to_surface(im)
    mode = sys.argv[1] if len(sys.argv) > 1 else "stills"
    if mode == "stills":
        for name, dur, fn in SCENES:
            still(name, dur * 0.8, fn)
    else:
        for name, dur, fn in SCENES:
            if len(sys.argv) > 2 and name not in sys.argv[2:]:
                continue
            render_scene(name, dur, fn)
            print("done", name, flush=True)
