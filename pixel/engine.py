"""Shared pixel-art engine for the TikTok videos (1080x1920, 30 fps).
Look: night-blue sky with stars, light beams, perspective grid floor, 8-bit characters,
typed captions, polaroid product cards, sunburst, stamps. Audio = ElevenLabs VO + 8-bit SFX (no music)."""
import math, os, random, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

from font import draw_text, draw_text_c, text_width, norm, G
from sprites import character, box, PALETTES, HERO
import sfx

W, H, FPS = 1080, 1920, 30
SCR = os.environ.get('SCRATCH', '/tmp/claude-0/s/855199242303/scratchpad')

YEL = (255, 214, 64); RED = (240, 56, 86); GRN = (64, 220, 110); WHT = (250, 250, 255)
BLK = (12, 10, 24); PINK = (255, 110, 180); CYAN = (90, 220, 255); GREY = (150, 156, 170)

HORIZON = 1300


# ------------------------------------------------------------------ backgrounds
THEMES = {
    'blue': ((26, 42, 120), (6, 10, 40), (60, 110, 255)),
    'red': ((120, 20, 50), (30, 4, 16), (255, 70, 110)),
    'purple': ((80, 30, 120), (18, 6, 40), (200, 90, 255)),
    'gold': ((120, 90, 20), (30, 20, 6), (255, 200, 60)),
}


def make_bg(theme):
    c0, c1, line = THEMES[theme]
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.clip(np.sqrt((xx - W / 2) ** 2 + ((yy - 900) * 0.7) ** 2) / 1100, 0, 1)[..., None]
    a = np.array(c0) * (1 - r) + np.array(c1) * r
    a[HORIZON:] = a[HORIZON:] * 0.55
    bg = Image.fromarray(a.astype(np.uint8)).convert('RGBA')
    d = ImageDraw.Draw(bg, 'RGBA')
    # perspective grid
    for i in range(-16, 17):
        d.line([(540 + i * 40, HORIZON), (540 + i * 300, H)], fill=line + (90,), width=3)
    y, step = HORIZON, 12
    while y < H:
        d.line([(0, y), (W, y)], fill=line + (90,), width=3)
        step *= 1.3; y += int(step)
    d.rectangle([0, HORIZON - 3, W, HORIZON + 3], fill=line + (230,))
    glow = Image.new('RGBA', (W, 200), (0, 0, 0, 0))
    ImageDraw.Draw(glow).rectangle([0, 90, W, 110], fill=line + (160,))
    bg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(30)), (0, HORIZON - 100))
    # light beams
    beams = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(beams)
    for x0, x1, x2 in ((180, 60, 520), (900, 560, 1040), (540, 360, 720)):
        bd.polygon([(x0 - 30, 0), (x0 + 30, 0), (x2, HORIZON), (x1, HORIZON)], fill=(255, 255, 255, 26))
    bg.alpha_composite(beams.filter(ImageFilter.GaussianBlur(40)))
    return bg


random.seed(11)
STARS = [(random.randrange(0, W // 6) * 6, random.randrange(0, (HORIZON - 60) // 6) * 6, random.random() * 6.3,
          random.choice([6, 6, 6, 12])) for _ in range(80)]


def stars(d, t):
    for x, y, ph, s in STARS:
        v = 0.5 + 0.5 * math.sin(t * 2.5 + ph)
        if v < 0.2: continue
        c = int(150 + 105 * v)
        if s == 12:
            d.rectangle([x + 4, y, x + 7, y + 11], fill=(c, c, 255))
            d.rectangle([x, y + 4, x + 11, y + 7], fill=(c, c, 255))
        else:
            d.rectangle([x, y, x + 5, y + 5], fill=(c, c, 255))


class BlendDraw:
    """ImageDraw proxy: shapes with a translucent fill are alpha-blended instead of overwriting pixels."""
    def __init__(self, img):
        self.img = img
        self.d = ImageDraw.Draw(img)

    def _go(self, name, args, kw):
        fill = kw.get('fill'); outline = kw.get('outline')
        col = fill if fill is not None else outline
        if col is not None and len(col) == 4 and col[3] < 255:
            layer = Image.new('RGBA', self.img.size, (0, 0, 0, 0))
            getattr(ImageDraw.Draw(layer), name)(*args, **kw)
            self.img.alpha_composite(layer)
        else:
            getattr(self.d, name)(*args, **kw)

    def rectangle(self, *a, **k): self._go('rectangle', a, k)
    def ellipse(self, *a, **k): self._go('ellipse', a, k)
    def line(self, *a, **k): self._go('line', a, k)
    def polygon(self, *a, **k): self._go('polygon', a, k)


class Scene:
    def __init__(self):
        self.bgs = {k: make_bg(k) for k in THEMES}
        self.burst = make_burst()

    def frame(self, theme, t):
        img = self.bgs[theme].copy()
        d = BlendDraw(img)
        stars(d, t)
        return img, d


def make_burst(n=20):
    S = 2600
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(n):
        a0 = i * 2 * math.pi / n; a1 = a0 + math.pi / n
        d.polygon([(S / 2, S / 2), (S / 2 + S * math.cos(a0), S / 2 + S * math.sin(a0)),
                   (S / 2 + S * math.cos(a1), S / 2 + S * math.sin(a1))], fill=(255, 255, 255, 60))
    return im


def sunburst(img, t, cx, cy, alpha=1.0, tint=None):
    b = img_rot(make_burst_cached(), (t * 12) % 360)
    if tint:
        b = Image.merge('RGBA', (*[Image.new('L', b.size, c) for c in tint], b.getchannel('A')))
    if alpha < 1:
        b.putalpha(b.getchannel('A').point(lambda v: int(v * alpha)))
    img.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2)))


_BURST = None


def make_burst_cached():
    global _BURST
    if _BURST is None:
        _BURST = make_burst().resize((1800, 1800))
    return _BURST


def img_rot(im, ang):
    return im.rotate(ang, resample=Image.BILINEAR)


def overlay(img, col, a):
    if a > 0:
        img.alpha_composite(Image.new('RGBA', img.size, tuple(col) + (int(min(255, a)),)))


# ------------------------------------------------------------------ easing
def ease_out(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def pop(t, t0, dur=0.22, over=0.3):
    x = (t - t0) / dur
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return ease_out(x) * (1 + over * math.sin(x * math.pi))


def shake_amt(t, t0, dur=0.25, amp=16):
    if t0 <= t < t0 + dur:
        k = 1 - (t - t0) / dur
        return (int(random.uniform(-amp, amp) * k), int(random.uniform(-amp, amp) * k))
    return (0, 0)


# ------------------------------------------------------------------ text
def caption(img, d, t, start, text, px=8, y=210, hl=None, cps=32, end=None):
    """Typed caption with block cursor; hl = {word: colour}."""
    if t < start or (end is not None and t >= end): return
    n = int((t - start) * cps)
    words = text.split(' ')
    lines, cur = [], ''
    maxc = int(960 / (6 * px))
    for w_ in words:
        if len(norm((cur + ' ' + w_).strip())) > maxc and cur:
            lines.append(cur); cur = w_
        else:
            cur = (cur + ' ' + w_).strip()
    lines.append(cur)
    typing = n < len(text)
    yy = y
    for li, line in enumerate(lines):
        show = line[:max(0, n)]
        n -= len(line) + 1
        x = 540 - text_width(line, px) // 2
        cx = x
        for wi, w_ in enumerate(show.split(' ')):
            key = norm(w_).strip(' .,!?:')
            col = WHT
            if hl:
                for k_, c_ in hl.items():
                    if norm(k_) == key: col = c_
            draw_text(d, cx + px, yy + px, w_, px, BLK)
            cx = draw_text(d, cx, yy, w_, px, col)
            cx += 6 * px
        if typing and 0 <= n + len(line) + 1 <= len(line) + 1 and int(t * 6) % 2 == 0:
            d.rectangle([cx - 6 * px + px, yy, cx - 6 * px + 6 * px, yy + 7 * px - 1], fill=WHT)
        yy += 7 * px + 22
        if n < 0: break


def sticker(img, text, cx, cy, px, bg, fg=BLK, angle=0, scale=1.0):
    if scale <= 0.01: return
    tw = text_width(text, px); pad = px * 3
    s = Image.new('RGBA', (tw + pad * 2 + px * 2, 7 * px + pad * 2 + px * 2), (0, 0, 0, 0))
    sd = ImageDraw.Draw(s)
    sd.rectangle([px * 2, px * 2, s.width - 1, s.height - 1], fill=(0, 0, 0, 150))
    sd.rectangle([0, 0, s.width - px * 2 - 1, s.height - px * 2 - 1], fill=bg)
    draw_text(sd, pad - px // 2, pad - px // 2, text, px, fg)
    if scale != 1.0:
        s = s.resize((max(1, int(s.width * scale)), max(1, int(s.height * scale))), Image.NEAREST)
    if angle:
        s = s.rotate(angle, resample=Image.NEAREST, expand=True)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def big3d(img, text, cx, cy, px, col, depth=4, shade=(120, 70, 10), angle=0, scale=1.0):
    if scale <= 0.01: return
    tw = text_width(text, px)
    s = Image.new('RGBA', (tw + px * (depth + 2), 7 * px + px * (depth + 2)), (0, 0, 0, 0))
    sd = ImageDraw.Draw(s)
    for k in range(depth, 0, -1):
        draw_text(sd, px + k * px // 2, px + k * px // 2, text, px, shade)
    draw_text(sd, px, px, text, px, col)
    if scale != 1.0:
        s = s.resize((int(s.width * scale), int(s.height * scale)), Image.NEAREST)
    if angle: s = s.rotate(angle, resample=Image.NEAREST, expand=True)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def stamp(img, text, cx, cy, px, col, angle=-12, scale=1.0):
    """Rubber stamp: coloured outline box + text."""
    if scale <= 0.01: return
    tw = text_width(text, px); pad = px * 3
    s = Image.new('RGBA', (tw + pad * 2, 7 * px + pad * 2), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
    b = px
    sd.rectangle([0, 0, s.width - 1, s.height - 1], outline=col + (255,), width=b)
    sd.rectangle([b * 2, b * 2, s.width - 1 - b * 2, s.height - 1 - b * 2], outline=col + (255,), width=max(2, b // 2))
    draw_text(sd, pad, pad, text, px, col)
    s = s.resize((int(s.width * scale), int(s.height * scale)), Image.NEAREST)
    s = s.rotate(angle, resample=Image.NEAREST, expand=True)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


# ------------------------------------------------------------------ characters
EXTRA_PAL = {
    'douane': {'k': (20, 18, 30), 'H': (60, 40, 30), 's': (232, 180, 136), 'e': (20, 18, 30),
               'm': (170, 80, 70), 'W': (40, 62, 140), 'n': (255, 214, 64)},
    'girl': {'k': (20, 18, 30), 'H': (120, 62, 30), 's': (240, 196, 160), 'e': (20, 18, 30),
             'm': (220, 70, 110), 'W': (255, 120, 180), 'n': (255, 255, 255)},
}
for k_, v_ in EXTRA_PAL.items():
    PALETTES[k_] = v_

_CH = {}


def char_img(kind, pose='idle', px=12, flip=False):
    key = (kind, pose, px, flip)
    if key in _CH: return _CH[key]
    im = character(kind, px, pose)
    d = ImageDraw.Draw(im)
    P = PALETTES[kind]
    if kind == 'girl':  # long hair down the sides
        for r in range(3, 12):
            for c in (1, 2, 13, 14):
                if r > 9 and c in (2, 13): continue
                d.rectangle([c * px, r * px, (c + 1) * px - 1, (r + 1) * px - 1], fill=P['H'])
        for c in (1, 14):
            d.rectangle([c * px - (px if c == 1 else 0), 3 * px, c * px + (0 if c == 1 else px) - 1, 12 * px - 1],
                        fill=P['k'])
    if kind == 'douane':  # cap with visor and badge
        cap = (30, 40, 90)
        d.rectangle([3 * px, 0, 13 * px - 1, 3 * px - 1], fill=cap)
        d.rectangle([2 * px, 3 * px, 14 * px - 1, 4 * px - 1], fill=(15, 15, 30))
        d.rectangle([7 * px, 1 * px, 9 * px - 1, 2 * px - 1], fill=YEL)
        d.rectangle([3 * px, 11 * px, 5 * px - 1, 13 * px - 1], fill=YEL)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    _CH[key] = im
    return im


def place(img, im, cx, feet, angle=0, dy=0):
    if angle: im = im.rotate(angle, resample=Image.NEAREST, expand=True)
    img.alpha_composite(im, (int(cx - im.width / 2), int(feet - im.height + dy)))


def shadow(d, cx, feet, w=110):
    d.ellipse([cx - w, feet - 12, cx + w, feet + 14], fill=(0, 0, 0, 90))


def name_tag(img, text, cx, y, col=RED):
    sticker(img, text, cx, y, 4, col, WHT)


def bounce(t, speed=2.4, amp=10):
    return -int(abs(math.sin(t * speed)) * amp)


HEART = ["0110110", "1111111", "1111111", "0111110", "0011100", "0001000"]


def heart(d, cx, cy, px, col):
    for r, row in enumerate(HEART):
        for c, b in enumerate(row):
            if b == '1':
                x = cx + (c - 3.5) * px; y = cy + (r - 3) * px
                d.rectangle([x, y, x + px - 1, y + px - 1], fill=col)


# ------------------------------------------------------------------ cards / photos
def polaroid(photo, w, border=16, label=None):
    r = w / photo.width
    ph = photo.convert('RGBA').resize((w, int(photo.height * r)), Image.BILINEAR)
    c = Image.new('RGBA', (w + border * 2 + 14, ph.height + border * 2 + 14), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rectangle([12, 12, w + border * 2 + 12, ph.height + border * 2 + 12], fill=(0, 0, 0, 120))
    d.rectangle([0, 0, w + border * 2, ph.height + border * 2], fill=WHT)
    c.alpha_composite(ph, (border, border))
    if label:
        sticker(c, label, c.width // 2, 14, 4, WHT, BLK)
    return c


def paste(img, im, cx, cy, scale=1.0, angle=0.0):
    if scale <= 0.01: return
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if angle: im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def load_photo(name):
    p = {
        'hero': os.path.join(SCR, 'prod', 'hero.png'),
    }.get(name)
    if p:
        im = Image.open(p).convert('RGBA')
        bg = Image.new('RGBA', (im.width + 80, im.height + 60), (226, 222, 214, 255))
        bg.alpha_composite(im, (40, 30))
        return bg
    folder = os.path.join(SCR, 'frames', name)
    return Image.open(os.path.join(folder, sorted(os.listdir(folder))[6])).convert('RGBA')


def clip_frame(name, idx):
    folder = os.path.join(SCR, 'frames', name)
    files = sorted(os.listdir(folder))
    return Image.open(os.path.join(folder, files[min(idx, len(files) - 1)])).convert('RGBA')


def fake_photo(mirror=False):
    hero = Image.open(os.path.join(SCR, 'prod', 'hero.png')).convert('RGBA')
    if mirror: hero = hero.transpose(Image.FLIP_LEFT_RIGHT)
    rgb = ImageEnhance.Color(hero.convert('RGB')).enhance(0.15)
    rgb = Image.blend(rgb, Image.new('RGB', rgb.size, (130, 105, 70)), 0.35).filter(ImageFilter.GaussianBlur(2))
    f = rgb.convert('RGBA'); f.putalpha(hero.getchannel('A'))
    f = f.resize((int(f.width * 0.86), f.height))
    bg = Image.new('RGBA', (f.width + 80, f.height + 60), (190, 180, 165, 255))
    bg.alpha_composite(f, (40, 30))
    return bg


def xray(photo):
    g = photo.convert('L')
    g = Image.eval(g, lambda v: 255 - v)
    return Image.merge('RGBA', (g.point(lambda v: v // 3), g.point(lambda v: int(v * 0.8)), g,
                                Image.new('L', g.size, 255)))


# ------------------------------------------------------------------ render & mux
def render_video(render, dur, vo_path, events, out, preview=None):
    if preview:
        ts = [float(x) for x in preview.split(',')]
        th = [render(x).resize((270, 480)) for x in ts]
        sh = Image.new('RGB', (270 * min(8, len(th)), 480 * math.ceil(len(th) / 8)))
        for i, im in enumerate(th): sh.paste(im, ((i % 8) * 270, (i // 8) * 480))
        p = os.path.join(SCR, 'preview_' + os.path.basename(out).replace('.mp4', '.jpg'))
        sh.save(p); print('preview', p); return
    wav = out.replace('.mp4', '_sfx.wav')
    sfx.render(events, dur, wav)
    af = ('[1:a]volume=0.4[s];[2:a]apad[v];[v][s]amix=inputs=2:duration=first:normalize=0,'
          'loudnorm=I=-14:TP=-1.5:LRA=11[a]')
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-', '-i', wav, '-i', vo_path, '-filter_complex', af, '-map', '0:v', '-map', '[a]', '-t', str(dur),
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
           '-movflags', '+faststart', out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)):
        p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    print('done', out)


def finish(img, shake=(0, 0)):
    out = img.convert('RGB')
    if shake != (0, 0):
        o = Image.new('RGB', (W, H), BLK); o.paste(out, shake); out = o
    return out


# ------------------------------------------------------------------ extra props (videos 6-10)
def wrap(text, maxc):
    lines, cur = [], ''
    for w_ in text.split(' '):
        if len(norm((cur + ' ' + w_).strip())) > maxc and cur:
            lines.append(cur); cur = w_
        else:
            cur = (cur + ' ' + w_).strip()
    lines.append(cur)
    return lines


def bubble(img, text, cx, cy, px=6, maxc=16, tail=(0, 1), scale=1.0, bg=WHT, fg=BLK):
    """Pixel speech bubble centred on (cx, cy). tail=(dx, dy): dy=1 pointer below, dy=-1 above; dx shifts it."""
    if scale <= 0.01: return
    lines = wrap(text, maxc)
    tw = max(text_width(l, px) for l in lines)
    lh = 10 * px
    pad = px * 3
    bw, bh = tw + pad * 2, lh * len(lines) - 3 * px + pad * 2
    T = px * 6
    s = Image.new('RGBA', (bw + 2 * px, bh + 2 * T), (0, 0, 0, 0))
    sd = ImageDraw.Draw(s)
    ox, oy = px, T
    bx = ox + bw // 2 + tail[0] * bw // 4
    if tail[1] >= 0:
        y0, tip = oy + bh - px, oy + bh + T - px
    else:
        y0, tip = oy + px, oy - T + px
    tipx = bx + tail[0] * T
    sd.polygon([(bx - T, y0), (bx + T // 2, y0), (tipx, tip)], fill=BLK)
    sd.rectangle([ox - px, oy - px, ox + bw + px - 1, oy + bh + px - 1], fill=BLK)
    sd.rectangle([ox, oy, ox + bw - 1, oy + bh - 1], fill=bg)
    sh = px if tail[1] >= 0 else -px
    sd.polygon([(bx - T + px * 2, y0 - sh), (bx + T // 2 - px * 2, y0 - sh), (tipx, tip - sh * 3)], fill=bg)
    for i, l in enumerate(lines):
        draw_text(sd, ox + bw // 2 - text_width(l, px) // 2, oy + pad + i * lh, l, px, fg)
    if scale != 1.0:
        s = s.resize((max(1, int(s.width * scale)), max(1, int(s.height * scale))), Image.NEAREST)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def arrow(d, x0, y0, x1, y1, col=RED, w=14):
    d.line([(x0, y0), (x1, y1)], fill=col, width=w)
    a = math.atan2(y1 - y0, x1 - x0); L = w * 3
    d.polygon([(x1 + math.cos(a) * L * 0.6, y1 + math.sin(a) * L * 0.6),
               (x1 + math.cos(a + 2.4) * L, y1 + math.sin(a + 2.4) * L),
               (x1 + math.cos(a - 2.4) * L, y1 + math.sin(a - 2.4) * L)], fill=col)


def mini(kind, px=6, pose='idle', flip=False):
    return char_img(kind, pose, px, flip)


def ctext(d, cx, y, text, px, col, maxc=None, lh=None):
    """Centred multi-line pixel text with drop shadow."""
    maxc = maxc or int(960 / (6 * px))
    lh = lh or 7 * px + px * 3
    for i, l in enumerate(wrap(text, maxc)):
        draw_text_c(d, cx, y + i * lh, l, px, col, shadow=BLK)
