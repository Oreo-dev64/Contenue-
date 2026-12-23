"""Small software 3D engine for pseudo-3D promo scenes (Pillow + numpy).
Perspective camera with keyframes, flat-shaded polygons, perspective-textured quads (cut-out products,
pixel characters), floor grid, dresser with hangers, cardboard box with flaps, particles, bloom and glitch.
Painter's algorithm: every drawable carries its camera depth and is drawn back to front."""
import math, os, sys, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'pixel'))
import engine as PX  # pixel font, stickers, characters, render_video, SFX

W, H = 1080, 1920
SCR = PX.SCR
ITEMS = os.path.join(SCR, 'items')


# ---------------------------------------------------------------- math
def smooth(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(len(a)))


class Camera:
    def __init__(self, pos, target, fov=52.0):
        self.set(pos, target, fov)

    def set(self, pos, target, fov=52.0):
        self.pos = np.array(pos, float)
        f = np.array(target, float) - self.pos
        f /= np.linalg.norm(f)
        r = np.cross(f, [0, 1, 0]); r /= np.linalg.norm(r)
        u = np.cross(r, f)
        self.R = np.stack([r, u, -f])
        self.f = (H / 2) / math.tan(math.radians(fov) / 2)

    def to_cam(self, p):
        return self.R @ (np.asarray(p, float) - self.pos)

    def proj(self, p):
        c = self.to_cam(p)
        z = -c[2]
        if z < 0.05: z = 0.05
        return (W / 2 + c[0] * self.f / z, H / 2 - c[1] * self.f / z), z


def cam_at(keys, t):
    """keys: [(t, pos, target, fov)], smoothstep between consecutive keys."""
    if t <= keys[0][0]: k0 = k1 = keys[0]; a = 0
    elif t >= keys[-1][0]: k0 = k1 = keys[-1]; a = 0
    else:
        for i in range(len(keys) - 1):
            if keys[i][0] <= t < keys[i + 1][0]:
                k0, k1 = keys[i], keys[i + 1]
                a = smooth((t - k0[0]) / (k1[0] - k0[0]))
                break
    return Camera(lerp(k0[1], k1[1], a), lerp(k0[2], k1[2], a), k0[3] + (k1[3] - k0[3]) * a)


def find_coeffs(dst, src):
    """Coefficients for Image.transform(PERSPECTIVE) mapping dst (screen) quad to src (texture) quad."""
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    try:
        return np.linalg.solve(np.array(A, float), np.array(B, float)).tolist()
    except np.linalg.LinAlgError:
        return None


# ---------------------------------------------------------------- scene drawables
class Frame:
    def __init__(self, cam):
        self.cam = cam
        self.items = []  # (depth, kind, payload)

    def poly(self, pts, fill, outline=None, width=0, bias=0.0):
        sp, zs = zip(*[self.cam.proj(p) for p in pts])
        cz = [-self.cam.to_cam(p)[2] for p in pts]
        if max(cz) < 0.1: return
        self.items.append((sum(zs) / len(zs) + bias, 'poly', (sp, fill, outline, width)))

    def line(self, a, b, fill, width=4, bias=0.0):
        (pa, za), (pb, zb) = self.cam.proj(a), self.cam.proj(b)
        if -self.cam.to_cam(a)[2] < 0.1 or -self.cam.to_cam(b)[2] < 0.1: return
        self.items.append(((za + zb) / 2 + bias, 'line', (pa, pb, fill, max(1, int(width * 3 / ((za + zb) / 2))))))

    def quad(self, img, corners, bias=0.0, alpha=1.0, tint=None):
        """corners: 3D tl, tr, br, bl."""
        sp, zs = zip(*[self.cam.proj(p) for p in corners])
        if min(-self.cam.to_cam(p)[2] for p in corners) < 0.1: return
        self.items.append((sum(zs) / 4 + bias, 'quad', (img, sp, alpha, tint)))

    def sprite(self, img, center, height, yaw=0.0, roll=0.0, bias=0.0, alpha=1.0, tint=None, anchor='center'):
        """Vertical billboard in world space, rotated by yaw (around Y) and roll (in its plane)."""
        h = height; w = height * img.width / img.height
        cx, cy, cz = center
        if anchor == 'top': cy -= h / 2
        if anchor == 'bottom': cy += h / 2
        cs, sn = math.cos(yaw), math.sin(yaw)
        cr, sr = math.cos(roll), math.sin(roll)
        pts = []
        for (dx, dy) in ((-w / 2, h / 2), (w / 2, h / 2), (w / 2, -h / 2), (-w / 2, -h / 2)):
            rx, ry = dx * cr - dy * sr, dx * sr + dy * cr
            pts.append((cx + rx * cs, cy + ry, cz - rx * sn))
        self.quad(img, pts, bias, alpha, tint)

    def custom(self, depth, fn):
        self.items.append((depth, 'fn', fn))

    def draw(self, img):
        d = ImageDraw.Draw(img)
        for depth, kind, p in sorted(self.items, key=lambda x: -x[0]):
            if kind == 'poly':
                sp, fill, outline, width = p
                d.polygon(sp, fill=fill, outline=outline, width=width)
            elif kind == 'line':
                pa, pb, fill, width = p
                d.line([pa, pb], fill=fill, width=width)
            elif kind == 'quad':
                tex, sp, alpha, tint = p
                xs = [q[0] for q in sp]; ys = [q[1] for q in sp]
                x0, y0 = int(max(-50, min(xs))), int(max(-50, min(ys)))
                x1, y1 = int(min(W + 50, max(xs))) + 1, int(min(H + 50, max(ys))) + 1
                if x1 - x0 < 2 or y1 - y0 < 2: continue
                loc = [(q[0] - x0, q[1] - y0) for q in sp]
                c = find_coeffs(loc, [(0, 0), (tex.width, 0), (tex.width, tex.height), (0, tex.height)])
                if c is None: continue
                out = tex.transform((x1 - x0, y1 - y0), Image.PERSPECTIVE, c, Image.BICUBIC)
                if tint is not None:
                    out = Image.composite(Image.new('RGBA', out.size, tint[:3] + (255,)), out,
                                          Image.new('L', out.size, int(tint[3]))) if False else _tint(out, tint)
                if alpha < 1:
                    a = out.getchannel('A').point(lambda v: int(v * alpha)); out.putalpha(a)
                img.alpha_composite(out, (x0, y0)) if x0 >= 0 and y0 >= 0 else _paste_clip(img, out, x0, y0)
            else:
                p(img, self.cam)


def _tint(im, tint):
    col, k = tint[:3], tint[3] / 255
    rgb = Image.blend(im.convert('RGB'), Image.new('RGB', im.size, col), k)
    out = rgb.convert('RGBA'); out.putalpha(im.getchannel('A'))
    return out


def _paste_clip(img, im, x, y):
    cx0, cy0 = max(0, -x), max(0, -y)
    if cx0 >= im.width or cy0 >= im.height: return
    im = im.crop((cx0, cy0, im.width, im.height))
    img.alpha_composite(im, (x + cx0, y + cy0))


# ---------------------------------------------------------------- environment
def background(top=(10, 18, 48), bottom=(2, 4, 14)):
    g = np.linspace(0, 1, H)[:, None]
    arr = (np.array(top)[None, None, :] * (1 - g[..., None]) + np.array(bottom)[None, None, :] * g[..., None])
    arr = np.repeat(arr, W, axis=1).astype(np.uint8)
    return Image.fromarray(arr, 'RGB').convert('RGBA')


BG = None


def floor_grid(fr, col=(40, 90, 200), x0=-7, x1=7, z0=-6, z1=5, step=0.5):
    for i in np.arange(x0, x1 + 0.01, step):
        fr.line((i, 0, z0), (i, 0, z1), col + (255,), 5, bias=50)
    for j in np.arange(z0, z1 + 0.01, step):
        fr.line((x0, 0, j), (x1, 0, j), col + (255,), 5, bias=50)


def draw_floor_grid(img, cam, t, col=(40, 100, 230)):
    """Grid drawn directly (always behind everything), clipped to the camera."""
    d = ImageDraw.Draw(img, 'RGBA')
    for axis in (0, 1):
        for v in np.arange(-7, 7.01, 0.5):
            a = (v, 0, -6) if axis == 0 else (-7, 0, v - 1)
            b = (v, 0, 5) if axis == 0 else (7, 0, v - 1)
            pa, pb = _clip_seg(cam, a, b)
            if pa is None: continue
            za = (-cam.to_cam(pa)[2] + -cam.to_cam(pb)[2]) / 2
            fade = max(0, min(1, 1.6 - za / 6))
            d.line([cam.proj(pa)[0], cam.proj(pb)[0]], fill=col + (int(170 * fade),), width=3)


def _clip_seg(cam, a, b, near=0.2):
    a, b = np.array(a, float), np.array(b, float)
    za, zb = -cam.to_cam(a)[2], -cam.to_cam(b)[2]
    if za < near and zb < near: return None, None
    if za < near: a = a + (b - a) * (near - za) / (zb - za)
    if zb < near: b = b + (a - b) * (near - zb) / (za - zb)
    return a, b


def shade(col, k):
    return tuple(max(0, min(255, int(c * k))) for c in col[:3]) + ((col[3],) if len(col) > 3 else (255,))


def cuboid(fr, x0, y0, z0, x1, y1, z1, col, bias=0.0, outline=None, skip=()):
    """Axis aligned box; faces flat-shaded."""
    faces = {
        'front': ([(x0, y1, z1), (x1, y1, z1), (x1, y0, z1), (x0, y0, z1)], 1.0),
        'back': ([(x1, y1, z0), (x0, y1, z0), (x0, y0, z0), (x1, y0, z0)], 0.55),
        'left': ([(x0, y1, z0), (x0, y1, z1), (x0, y0, z1), (x0, y0, z0)], 0.7),
        'right': ([(x1, y1, z1), (x1, y1, z0), (x1, y0, z0), (x1, y0, z1)], 0.7),
        'top': ([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], 1.15),
        'bottom': ([(x0, y0, z1), (x1, y0, z1), (x1, y0, z0), (x0, y0, z0)], 0.4),
    }
    cp = fr.cam.pos
    vis = {'front': cp[2] > z1, 'back': cp[2] < z0, 'left': cp[0] < x0, 'right': cp[0] > x1,
           'top': cp[1] > y1, 'bottom': cp[1] < y0}
    for k, (pts, s) in faces.items():
        if vis[k] and k not in skip:
            fr.poly(pts, shade(col, s), outline, 2 if outline else 0, bias)


# ---------------------------------------------------------------- dresser
DRESSER = dict(x0=-1.35, x1=1.35, z0=-2.3, z1=-1.55, y_open0=1.35, y1=3.25)
HANG_X = [-0.84, -0.28, 0.28, 0.84]
RAIL_Y = 2.95
RAIL_Z = -1.95


def dresser(fr, t, door_open=1.0, glow=1.0):
    D = DRESSER
    body = (20, 30, 62)
    x0, x1, z0, z1, yo, y1 = D['x0'], D['x1'], D['z0'], D['z1'], D['y_open0'], D['y1']
    # inner back panel with slats
    fr.poly([(x0, y1, z0), (x1, y1, z0), (x1, yo, z0), (x0, yo, z0)], (14, 22, 50), bias=3)
    for i in range(18):
        x = x0 + (x1 - x0) * (i + 0.5) / 18
        fr.line((x, y1 - 0.05, z0 + 0.01), (x, yo + 0.05, z0 + 0.01), (24, 36, 74, 255), 6, bias=2.9)
    # inner sides / top / shelf
    fr.poly([(x0, y1, z0), (x0, y1, z1), (x0, yo, z1), (x0, yo, z0)], (24, 36, 76), bias=2.5)
    fr.poly([(x1, y1, z1), (x1, y1, z0), (x1, yo, z0), (x1, yo, z1)], (24, 36, 76), bias=2.5)
    fr.poly([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], (10, 16, 36), bias=2.5)
    fr.poly([(x0, yo, z1), (x1, yo, z1), (x1, yo, z0), (x0, yo, z0)], (30, 46, 92), bias=2.4)
    # lower block with drawers
    cuboid(fr, x0, 0, z0, x1, yo, z1, body, bias=0.5)
    for j in range(2):
        ya, yb = 0.12 + j * 0.62, 0.64 + j * 0.62
        fr.poly([(x0 + 0.08, yb, z1 + 0.01), (x1 - 0.08, yb, z1 + 0.01), (x1 - 0.08, ya, z1 + 0.01),
                 (x0 + 0.08, ya, z1 + 0.01)], (28, 42, 86), outline=(12, 18, 40), width=3, bias=0.3)
        for k in range(10):
            x = x0 + 0.12 + (x1 - x0 - 0.24) * k / 9
            fr.line((x, yb - 0.04, z1 + 0.012), (x, ya + 0.04, z1 + 0.012), (20, 32, 66, 255), 5, bias=0.29)
        fr.poly([(-0.18, (ya + yb) / 2 + 0.03, z1 + 0.03), (0.18, (ya + yb) / 2 + 0.03, z1 + 0.03),
                 (0.18, (ya + yb) / 2 - 0.03, z1 + 0.03), (-0.18, (ya + yb) / 2 - 0.03, z1 + 0.03)],
                (190, 130, 90), bias=0.2)
    # frame top + posts
    cuboid(fr, x0 - 0.06, y1, z0, x1 + 0.06, y1 + 0.14, z1 + 0.04, (26, 38, 80), bias=0.4)
    cuboid(fr, x0 - 0.06, yo, z1 - 0.04, x0 + 0.04, y1, z1 + 0.04, (30, 44, 90), bias=0.35)
    cuboid(fr, x1 - 0.04, yo, z1 - 0.04, x1 + 0.06, y1, z1 + 0.04, (30, 44, 90), bias=0.35)
    # doors (hinged on outer edges)
    for side in (-1, 1):
        hx = x0 - 0.06 if side < 0 else x1 + 0.06
        wdt = (x1 - x0) / 2
        a = math.radians(100) * door_open
        ex = hx - side * wdt * math.cos(a)
        ez = z1 + 0.04 + wdt * math.sin(a)
        col = (22, 34, 72) if door_open > 0.05 else (26, 40, 84)
        fr.poly([(hx, y1, z1 + 0.04), (ex, y1, ez), (ex, yo, ez), (hx, yo, z1 + 0.04)], col,
                outline=(40, 60, 120), width=3, bias=-0.2 if door_open > 0.5 else 0.1)
    # rail
    fr.line((x0 + 0.05, RAIL_Y, RAIL_Z), (x1 - 0.05, RAIL_Y, RAIL_Z), (150, 160, 190, 255), 14, bias=1.0)


def hanger(fr, x, col=(210, 215, 230, 255), y=RAIL_Y, z=RAIL_Z, bias=0.6):
    w, h = 0.26, 0.16
    fr.line((x, y, z), (x, y - 0.06, z), col, 7, bias)
    fr.line((x, y - 0.06, z), (x - w, y - 0.06 - h, z + 0.01), col, 7, bias)
    fr.line((x, y - 0.06, z), (x + w, y - 0.06 - h, z + 0.01), col, 7, bias)
    fr.line((x - w, y - 0.06 - h, z + 0.01), (x + w, y - 0.06 - h, z + 0.01), col, 7, bias)


# ---------------------------------------------------------------- cardboard box
CARD = (196, 140, 86)


def card_tex(w=256, h=256, seed=0):
    rnd = random.Random(seed)
    im = Image.new('RGBA', (w, h), CARD + (255,)); d = ImageDraw.Draw(im)
    for i in range(0, h, 6):
        c = shade(CARD, 0.93 + 0.08 * rnd.random())
        d.line([(0, i), (w, i)], fill=c, width=3)
    d.rectangle([0, h // 2 - 18, w, h // 2 + 18], fill=shade(CARD, 0.8))  # tape
    d.rectangle([0, 0, w - 1, h - 1], outline=shade(CARD, 0.6), width=4)
    return im


TEX = {k: card_tex(seed=i) for i, k in enumerate(['front', 'side', 'back'])}


def box(fr, cx, cz, s=0.75, h=0.62, flap=1.0, lid_col=None, shake=0.0, yaw=0.0):
    """Open cardboard box; flap 0 = closed, 1 = wide open."""
    x0, x1, z0, z1 = cx - s / 2, cx + s / 2, cz - s / 2, cz + s / 2
    dx = shake
    x0 += dx; x1 += dx
    # inside (dark)
    fr.poly([(x0, 0.02, z0), (x1, 0.02, z0), (x1, 0.02, z1), (x0, 0.02, z1)], (70, 45, 25), bias=0.2)
    fr.quad(TEX['back'], [(x1, h, z0), (x0, h, z0), (x0, 0, z0), (x1, 0, z0)], bias=0.15)
    fr.poly([(x0, h, z0), (x0, h, z1), (x0, 0, z1), (x0, 0, z0)], shade(CARD, 0.72), bias=0.05)
    fr.poly([(x1, h, z1), (x1, h, z0), (x1, 0, z0), (x1, 0, z1)], shade(CARD, 0.72), bias=0.05)
    fr.quad(TEX['front'], [(x0, h, z1), (x1, h, z1), (x1, 0, z1), (x0, 0, z1)], bias=-0.15)
    # flaps
    a = math.radians(-8 + 128 * flap)
    fl = s * 0.5
    for edge in ('front', 'back', 'left', 'right'):
        if edge == 'front':
            p0, p1 = (x0, h, z1), (x1, h, z1)
            o = (0, fl * math.sin(a), fl * math.cos(a) if flap > 0 else 0)
            o = (0, fl * math.sin(a), fl * math.cos(a))
            pts = [p0, p1, (p1[0], h + o[1], z1 - fl * math.cos(math.pi - a) * -1 if False else z1 + fl * math.cos(a) * -1 + 0),
                   (p0[0], h + o[1], z1 + fl * math.cos(a) * -1)]
            pts = [p0, p1, (x1, h + fl * math.sin(a), z1 - fl * math.cos(a)), (x0, h + fl * math.sin(a), z1 - fl * math.cos(a))]
            pts = [p0, p1, (x1, h + fl * math.sin(a), z1 + fl * -math.cos(a)), (x0, h + fl * math.sin(a), z1 + fl * -math.cos(a))]
            bias = -0.25
        elif edge == 'back':
            pts = [(x1, h, z0), (x0, h, z0), (x0, h + fl * math.sin(a), z0 + fl * math.cos(a)),
                   (x1, h + fl * math.sin(a), z0 + fl * math.cos(a))]
            bias = 0.3
        elif edge == 'left':
            pts = [(x0, h, z0), (x0, h, z1), (x0 + fl * math.cos(a), h + fl * math.sin(a), z1),
                   (x0 + fl * math.cos(a), h + fl * math.sin(a), z0)]
            bias = 0.0
        else:
            pts = [(x1, h, z1), (x1, h, z0), (x1 - fl * math.cos(a), h + fl * math.sin(a), z0),
                   (x1 - fl * math.cos(a), h + fl * math.sin(a), z1)]
            bias = 0.0
        # front flap opens outwards towards the camera: mirror
        if edge == 'front':
            pts = [(x0, h, z1), (x1, h, z1), (x1, h + fl * math.sin(a), z1 - fl * math.cos(a)),
                   (x0, h + fl * math.sin(a), z1 - fl * math.cos(a))]
        fr.poly(pts, shade(CARD, 0.95 if edge in ('left', 'right') else 0.85), outline=shade(CARD, 0.6), width=2,
                bias=bias)


def shadow(img, cam, cx, cz, rx, rz, a=120):
    pts = [cam.proj((cx + rx * math.cos(k), 0.005, cz + rz * math.sin(k)))[0] for k in np.linspace(0, 2 * math.pi, 24)]
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).polygon(pts, fill=(0, 0, 0, a))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))


# ---------------------------------------------------------------- items & particles
_ITEM = {}


def item(name, maxh=900):
    if name not in _ITEM:
        im = Image.open(os.path.join(ITEMS, name + '.png')).convert('RGBA')
        if im.height > maxh:
            im = im.resize((int(im.width * maxh / im.height), maxh), Image.LANCZOS)
        _ITEM[name] = im
    return _ITEM[name]


_SIL = {}


def silhouette(name, col=(8, 12, 30), rim=(80, 160, 255)):
    if name not in _SIL:
        im = item(name)
        a = im.getchannel('A')
        s = Image.new('RGBA', im.size, col + (255,)); s.putalpha(a)
        edge = a.filter(ImageFilter.MaxFilter(9))
        r = Image.new('RGBA', im.size, rim + (255,)); r.putalpha(ImageChops.subtract(edge, a))
        out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.alpha_composite(s); out.alpha_composite(r)
        _SIL[name] = out
    return _SIL[name]


random.seed(5)
DUST = [(random.uniform(-4, 4), random.uniform(0.2, 4.5), random.uniform(-3, 3), random.uniform(0, 6.28),
         random.uniform(0.6, 1.4)) for _ in range(140)]


def dust(img, cam, t, col=(150, 200, 255)):
    d = ImageDraw.Draw(img, 'RGBA')
    for x, y, z, ph, sp in DUST:
        p = (x + 0.15 * math.sin(t * 0.4 * sp + ph), y + ((t * 0.08 * sp) % 1.0) * 0.6, z)
        c = cam.to_cam(p)
        if -c[2] < 0.3: continue
        (sx, sy), zz = cam.proj(p)
        r = max(1.5, 9 / zz)
        a = int(120 + 120 * (0.5 + 0.5 * math.sin(t * 3 * sp + ph)))
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=col + (min(255, a),))


def spotlight(img, cam, x=0.0, y=3.6, z=-1.9, col=(60, 140, 255), r=1.6, a=110):
    (sx, sy), zz = cam.proj((x, y, z))
    R = r * cam.f / zz
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse([sx - R, sy - R * 0.35, sx + R, sy + R * 0.35], fill=col + (a,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(int(R * 0.35) + 1)))


def bloom(img, k=0.35):
    small = img.convert('RGB').resize((W // 6, H // 6))
    small = small.point(lambda v: max(0, v - 120) * 2)
    glow = small.filter(ImageFilter.GaussianBlur(8)).resize((W, H), Image.BILINEAR)
    out = ImageChops.add(img.convert('RGB'), glow.point(lambda v: int(v * k)))
    return out.convert('RGBA')


def vignette_mask():
    y, x = np.mgrid[0:H, 0:W]
    r = np.sqrt(((x - W / 2) / (W * 0.75)) ** 2 + ((y - H / 2) / (H * 0.7)) ** 2)
    return Image.fromarray((np.clip(r - 0.35, 0, 1) * 330).clip(0, 255).astype(np.uint8), 'L')


VIG = None


def vignette(img):
    global VIG
    if VIG is None: VIG = vignette_mask()
    lay = Image.new('RGBA', (W, H), (0, 0, 8, 255)); lay.putalpha(VIG)
    img.alpha_composite(lay)


def glitch(img, amt):
    """RGB split + slice offsets; amt 0..1."""
    if amt <= 0: return img
    r, g, b, a = img.split()
    o = int(28 * amt)
    r = ImageChops.offset(r, o, 0); b = ImageChops.offset(b, -o, 0)
    out = Image.merge('RGBA', (r, g, b, a))
    rnd = random.Random(int(amt * 1000))
    for _ in range(int(10 * amt)):
        y = rnd.randrange(0, H - 60); h = rnd.randrange(10, 80); dx = rnd.randrange(-80, 80)
        sl = out.crop((0, y, W, y + h))
        out.paste(ImageChops.offset(sl, dx, 0), (0, y))
    return out


# ---------------------------------------------------------------- HUD (pixel font, like the reference)
def glow_text(img, text, cx, y, px, col=(255, 255, 255), glowc=(60, 140, 255), shadow=True):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    PX.draw_text_c(ImageDraw.Draw(lay), cx, y, text, px, glowc)
    g = lay.filter(ImageFilter.GaussianBlur(px * 1.6))
    img.alpha_composite(g); img.alpha_composite(g)
    PX.draw_text_c(ImageDraw.Draw(img), cx, y, text, px, col, shadow=(0, 0, 20) if shadow else None)


def tag_box(img, text, cx, cy, px=5, bg=(40, 110, 255), fg=(255, 255, 255), scale=1.0):
    PX.sticker(img, text, cx, cy, px, bg, fg, angle=0, scale=scale)


def counter(img, n, total, cx, y, col=(255, 255, 255), done=(80, 230, 120)):
    full = n >= total
    PX.sticker(img, '%d SUR %d' % (n, total) if False else '%d/%d' % (n, total), cx, y, 6,
               (20, 30, 60) if not full else (20, 90, 50), done if full else col)
    d = ImageDraw.Draw(img)
    for i in range(total):
        x = cx - (total * 46) // 2 + i * 46
        d.rectangle([x + 6, y + 44, x + 40, y + 54], fill=(done if i < n else (50, 60, 90)))


def finish(img):
    return img.convert('RGB')
