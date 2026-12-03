"""Video 2: 'Ce jogging va te faire peur' - glow motion-design style, synced to ElevenLabs VO word timings.
1080x1920, 30 fps. Audio = voice-over + bip + light SFX (no music)."""
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageEnhance

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'pixel'))
import sfx

W, H, FPS = 1080, 1920, 30
SCR = os.environ.get('SCRATCH', '/tmp/claude-0/s/855199242303/scratchpad')
FONT = os.path.join(SCR, 'fonts', 'Anton.ttf')
HERO = os.path.join(SCR, 'prod', 'hero.png')
CLIP = os.path.join(SCR, 'frames', 'A')
VO = os.environ.get('VO', os.path.join(SCR, 'vo2.mp3'))
OUT = os.environ.get('OUT', os.path.join(SCR, 'squelette.mp4'))
DUR = 23.4

WHT = (255, 255, 255); RED = (255, 40, 70); YEL = (255, 205, 40); BLU = (60, 140, 255); GRN = (40, 200, 110)

THEMES = {  # bg center, bg edge, ray colour, glow colour
    'blue': ((22, 40, 120), (4, 8, 30), (40, 80, 190), BLU),
    'red': ((110, 14, 34), (24, 2, 8), (150, 30, 50), RED),
    'black': ((22, 22, 28), (0, 0, 0), (30, 30, 40), RED),
    'gold': ((120, 84, 10), (20, 12, 2), (200, 150, 30), YEL),
}

# ------------------------------------------------------------ timeline (seconds, from VO word timings)
SCENES = [  # (start, theme)
    (0.0, 'blue'), (7.84, 'red'), (13.2, 'black'), (14.48, 'blue'), (18.52, 'gold'), (20.2, 'blue')]

events = []


def ev(t, name, **kw):
    events.append((t, name, kw))


def theme_at(t):
    th = SCENES[0][1]
    for st, name in SCENES:
        if t >= st: th = name
    return th


# ------------------------------------------------------------ assets
_fonts = {}


def font(sz):
    if sz not in _fonts: _fonts[sz] = ImageFont.truetype(FONT, sz)
    return _fonts[sz]


_glow = {}


def glow_text(text, sz, col=WHT, glow=BLU, stroke=0):
    k = (text, sz, col, glow, stroke)
    if k in _glow: return _glow[k]
    f = font(sz)
    l, t_, r, b = f.getbbox(text, stroke_width=stroke)
    pad = 60
    w, h = r - l + pad * 2, b - t_ + pad * 2
    base = Image.new('L', (w, h), 0)
    ImageDraw.Draw(base).text((pad - l, pad - t_), text, font=f, fill=255, stroke_width=stroke, stroke_fill=255)
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    if glow:
        for rad, a in ((26, 0.9), (10, 1.0)):
            g = base.filter(ImageFilter.GaussianBlur(rad)).point(lambda v: min(255, int(v * a * 1.6)))
            img.alpha_composite(Image.merge('RGBA', (*[Image.new('L', (w, h), c) for c in glow], g)))
    img.alpha_composite(Image.merge('RGBA', (*[Image.new('L', (w, h), c) for c in col], base)))
    _glow[k] = img
    return img


def pill(text, sz, bg, fg=(15, 15, 20), pad=(28, 12), radius=None):
    f = font(sz)
    l, t_, r, b = f.getbbox(text)
    w, h = r - l + pad[0] * 2, b - t_ + pad[1] * 2
    img = Image.new('RGBA', (w + 8, h + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rad = radius if radius is not None else h // 2
    d.rounded_rectangle([6, 8, w + 6, h + 7], rad, fill=(0, 0, 0, 120))
    d.rounded_rectangle([0, 0, w, h], rad, fill=bg)
    d.text((pad[0] - l, pad[1] - t_), text, font=f, fill=fg)
    return img


def paste(img, im, cx, cy, scale=1.0, angle=0.0, alpha=1.0):
    if scale <= 0.01 or alpha <= 0: return
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if angle:
        im = im.rotate(angle, resample=Image.BICUBIC, expand=True)
    if alpha < 1:
        im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * alpha)))
    img.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


def outlined(im, width=10, col=WHT):
    a = im.getchannel('A')
    big = a.filter(ImageFilter.MaxFilter(width * 2 + 1))
    out = Image.new('RGBA', im.size, col + (0,)); out.putalpha(big)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(big.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v // 2))
    res = Image.new('RGBA', (im.width + 40, im.height + 40), (0, 0, 0, 0))
    res.alpha_composite(sh, (30, 34)); res.alpha_composite(out, (20, 20)); res.alpha_composite(im, (20, 20))
    return res


def polaroid(im, w, border=18):
    r = w / im.width
    im = im.convert('RGBA').resize((w, int(im.height * r)), Image.BILINEAR)
    card = Image.new('RGBA', (w + border * 2 + 16, im.height + border * 2 + 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([10, 14, w + border * 2 + 10, im.height + border * 2 + 14], 16, fill=(0, 0, 0, 110))
    d.rounded_rectangle([0, 0, w + border * 2, im.height + border * 2], 16, fill=WHT)
    card.alpha_composite(im, (border, border))
    return card


def ease_out(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def pop(t, t0, dur=0.25, over=0.25):
    """scale: 0 -> 1+over -> 1"""
    x = (t - t0) / dur
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return ease_out(x) * (1 + over * math.sin(x * math.pi))


# ------------------------------------------------------------ backgrounds
def make_bg(theme):
    c0, c1, ray, _ = THEMES[theme]
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt((xx - W / 2) ** 2 + ((yy - H * 0.45) * 0.8) ** 2) / (H * 0.62)
    r = np.clip(r, 0, 1)[..., None]
    a = np.array(c0) * (1 - r) + np.array(c1) * r
    return Image.fromarray(a.astype(np.uint8)).convert('RGBA')


def make_rays(theme, n=22):
    _, _, ray, _ = THEMES[theme]
    S = 2400
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i in range(n):
        a0 = i * 2 * math.pi / n; a1 = a0 + math.pi / n
        d.polygon([(S / 2, S / 2), (S / 2 + S * math.cos(a0), S / 2 + S * math.sin(a0)),
                   (S / 2 + S * math.cos(a1), S / 2 + S * math.sin(a1))], fill=ray + (70,))
    m = Image.new('L', (S, S), 0)
    ImageDraw.Draw(m).ellipse([S / 2 - 1100, S / 2 - 1100, S / 2 + 1100, S / 2 + 1100], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(260))
    im.putalpha(ImageChops.multiply(im.getchannel('A'), m))
    return im


def watermark(text):
    f = font(150)
    im = Image.new('RGBA', (W + 600, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for row in range(8):
        y = 120 + row * 240
        x = -300 + (row % 2) * 220
        d.text((x, y), (text + '  ·  ') * 4, font=f, fill=(255, 255, 255, 14))
    return im


random.seed(3)
PARTS = [(random.random() * W, random.random() * H, random.random() * 2 + 0.5, random.random() * 6.28) for _ in range(70)]


def particles(d, t, col):
    for x, y, s, ph in PARTS:
        yy = (y - t * 40 * s) % H
        a = int(120 + 120 * math.sin(t * 2 + ph))
        r = 2 + s
        d.ellipse([x - r, yy - r, x + r, yy + r], fill=col + (max(0, a),))


# ------------------------------------------------------------ content
def fake_version(hero):
    f = hero.copy()
    rgb = f.convert('RGB')
    rgb = ImageEnhance.Color(rgb).enhance(0.2)
    rgb = Image.blend(rgb, Image.new('RGB', rgb.size, (120, 100, 70)), 0.35)
    rgb = rgb.filter(ImageFilter.GaussianBlur(2.2))
    out = rgb.convert('RGBA'); out.putalpha(f.getchannel('A'))
    out = out.resize((int(out.width * 0.86), out.height))  # wrong cut
    bg = Image.new('RGBA', (out.width + 80, out.height + 60), (190, 180, 165, 255))
    bg.alpha_composite(out, (40, 30))
    return bg


def cross(img, cx, cy, size, prog, col=RED, w=26):
    d = ImageDraw.Draw(img)
    p = ease_out(prog)
    if p <= 0: return
    s = size / 2
    d.line([(cx - s, cy - s), (cx - s + 2 * s * min(1, p * 2), cy - s + 2 * s * min(1, p * 2))], fill=col, width=w)
    if p > 0.5:
        q = (p - 0.5) * 2
        d.line([(cx + s, cy - s), (cx + s - 2 * s * q, cy - s + 2 * s * q)], fill=col, width=w)


def annotation(img, d, text, px, py, lx, ly, prog):
    if prog <= 0: return
    p = ease_out(prog)
    ex, ey = px + (lx - px) * p, py + (ly - py) * p
    d.line([(px, py), (ex, ey)], fill=WHT, width=5)
    d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=(255, 90, 130), outline=WHT, width=4)
    if p > 0.6:
        paste(img, pill(text, 50, (15, 15, 22), WHT, pad=(18, 8), radius=8), lx + (90 if lx > px else -90), ly,
              scale=min(1, (p - 0.6) / 0.4 * 1.15))


def word_caption(img, words, t, y, sz, glowc, maxw=960, hl=None):
    """words: list of (start_time, word). Shows words whose time has come, wrapped, centred."""
    shown = [(ts, w) for ts, w in words if t >= ts]
    if not shown: return
    lines, cur = [], []
    for ts, w in shown:
        trial = ' '.join(x for _, x in cur + [(ts, w)])
        if font(sz).getlength(trial) > maxw and cur:
            lines.append(cur); cur = [(ts, w)]
        else:
            cur.append((ts, w))
    lines.append(cur)
    for i, line in enumerate(lines):
        text = ' '.join(w for _, w in line)
        last_ts = line[-1][0]
        sc = 1 + 0.18 * max(0, 1 - (t - last_ts) / 0.12)
        col = WHT
        if hl and any(w in hl for _, w in line): col = hl[[w for _, w in line if w in hl][0]]
        paste(img, glow_text(text, sz, col, glowc), W / 2, y + i * (sz * 1.08), scale=sc)


HERO_IM = None
FAKE_IM = None
CLIP_FILES = None


def render(t, bgs, rays, wm):
    global HERO_IM, FAKE_IM, CLIP_FILES
    th = theme_at(t)
    img = bgs[th].copy()
    ang = (t * 8) % 360
    paste(img, rays[th], W / 2, H * 0.45, angle=ang)
    img.alpha_composite(wm, (int(-300 + (t * 30) % 220), 0))
    d = ImageDraw.Draw(img, 'RGBA')
    particles(d, t, (255, 255, 255))
    glowc = THEMES[th][3]
    shake = (0, 0)

    # --- A: hook
    if t < 1.92:
        s = pop(t, 0.0, 0.3, 0.2)
        paste(img, HERO_OUT, W / 2, 1150, scale=1.15 * s, angle=-4 + 4 * ease_out(t / 0.6))
        word_caption(img, [(0.0, 'CE'), (0.0, 'JOGGING')], t, 250, 150, BLU)
        word_caption(img, [(0.8, 'VA'), (0.92, 'TE'), (1.0, 'FAIRE'), (1.28, 'PEUR')], t, 430, 150, RED,
                     hl={'PEUR': (255, 220, 220)})
        if t < 0.25: shake = (random.randint(-10, 10), random.randint(-10, 10))

    # --- B: product details
    elif t < 7.84:
        lt = t - 1.92
        sc = 1.25 + 0.04 * math.sin(lt * 1.5)
        hx, hy = W / 2, 1100
        paste(img, HERO_OUT, hx, hy, scale=sc)
        word_caption(img, [(2.08, 'NIKE'), (2.52, 'RUNNING')], t, 230, 140, BLU)
        if t >= 2.96:
            paste(img, pill('IMPRIMÉ SQUELETTE', 54, YEL), W / 2, 420, scale=pop(t, 2.96))
        # hero local coords -> screen (hero outlined image has +20 offset)
        def P(x, y):
            return hx + (x + 20 - HERO_OUT.width / 2) * sc, hy + (y + 20 - HERO_OUT.height / 2) * sc
        bx, by = P(95, 230); annotation(img, d, 'IMPRIMÉ OS', bx, by, bx - 10, by - 150, (t - 4.08) / 0.35)
        sx, sy = P(372, 285); annotation(img, d, 'SWOOSH', sx, sy, sx + 60, sy + 170, (t - 5.44) / 0.35)
        cx_, cy_ = P(238, 150); annotation(img, d, 'CORDON', cx_, cy_, cx_ + 170, cy_ - 140, (t - 5.92) / 0.35)
        if t >= 7.16:
            paste(img, pill('UNE DINGUERIE', 76, RED, WHT, radius=10), W / 2, 1720, scale=pop(t, 7.16, 0.2, 0.35), angle=-5)
            if t < 7.3: shake = (random.randint(-8, 8), random.randint(-8, 8))

    # --- C: le gros floco 1:1
    elif t < 13.2:
        word_caption(img, [(7.97, 'LE'), (8.04, 'GROS'), (8.32, 'FLOCO')], t, 230, 150, RED,
                     hl={'FLOCO': (255, 230, 120)})
        if t >= 8.3:
            card = FAKE_CARD
            paste(img, card, W / 2, 980, scale=0.95 * pop(t, 8.3, 0.3), angle=5)
        if t >= 9.76:
            paste(img, pill('1:1', 120, RED, WHT, pad=(30, 6), radius=8), 820, 1420, scale=pop(t, 9.76, 0.2, 0.4), angle=-10)
            if t < 9.9: shake = (random.randint(-12, 12), random.randint(-12, 12))
        if t >= 10.29:
            cross(img, W / 2, 980, 520, (t - 10.29) / 0.35)
            paste(img, pill('ÇA SE VOIT À 10 M', 60, WHT, (20, 20, 20), radius=10), 360, 1560, scale=pop(t, 10.29), angle=3)
        if t >= 11.44:
            # overlay darken + insult
            word_caption(img, [(11.44, 'ESPÈCE'), (11.84, 'DE'), (12.0, 'GROS'), (12.24, 'FILS'), (12.48, 'DE')],
                         t, 1690, 96, RED)
        if t >= 12.55:
            paste(img, pill('BIP', 150, (10, 10, 10), WHT, pad=(50, 6), radius=6), W / 2, 560, scale=pop(t, 12.55, 0.15, 0.3), angle=-4)

    # --- D: sauf que moi
    elif t < 14.48:
        lt = t - 13.2
        word_caption(img, [(13.28, 'SAUF'), (13.52, 'QUE'), (13.68, 'MOI...')], t, 860, 170, RED)

    # --- E: real footage from the carton
    elif t < 18.52:
        lt = t - 14.48
        files = CLIP_FILES
        fr = Image.open(os.path.join(CLIP, files[min(len(files) - 1, int(lt * 24))]))
        card = polaroid(fr, 640)
        paste(img, card, W / 2, 1050, scale=pop(t, 14.48, 0.3, 0.15), angle=-3)
        word_caption(img, [(14.84, 'SORTI'), (15.32, 'DIRECT'), (15.57, "D'UN"), (15.76, 'CARTON')], t, 200, 100, BLU)
        if t >= 16.04:
            paste(img, pill('DE DÉSTOCKAGE', 60, YEL), W / 2, 420, scale=pop(t, 16.04))
        if t >= 16.96:
            paste(img, pill('100% VRAI', 58, GRN, WHT), 300, 1610, scale=pop(t, 16.96), angle=-4)
        if t >= 17.56:
            paste(img, pill('SORTI DES MAGASINS', 52, GRN, WHT), 700, 1720, scale=pop(t, 17.56), angle=3)

    # --- F: price
    elif t < 20.2:
        word_caption(img, [(18.62, 'LE'), (18.72, 'PRIX'), (19.12, '?')], t, 420, 140, YEL)
        if t >= 19.2:
            s = pop(t, 19.2, 0.25, 0.4)
            paste(img, glow_text('5€', 520, WHT, YEL), W / 2, 980, scale=s)
            if t < 19.4: shake = (random.randint(-16, 16), random.randint(-16, 16))
        if t >= 19.64:
            paste(img, pill('LE KILO', 80, YEL, (20, 20, 20)), W / 2, 1380, scale=pop(t, 19.64, 0.2, 0.3))

    # --- G: CTA
    else:
        paste(img, HERO_OUT, W / 2, 820, scale=0.95 * pop(t, 20.2, 0.3, 0.1))
        if t >= 20.24:
            paste(img, pill('COMMENTE', 58, YEL), W / 2, 1290, scale=pop(t, 20.24))
        if t >= 20.72:
            b = Image.new('RGBA', (520, 130), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
            bd.rounded_rectangle([0, 0, 510, 110], 24, fill=WHT)
            bd.polygon([(70, 105), (110, 105), (60, 128)], fill=WHT)
            bd.ellipse([24, 28, 80, 84], fill=RED)
            bd.text((100, 18), 'squelette', font=font(66), fill=(20, 20, 20))
            paste(img, b, W / 2, 1430, scale=pop(t, 20.72, 0.25, 0.25))
        if t >= 21.5:
            paste(img, pill('+ ABONNE-TOI', 56, RED, WHT, radius=12), W / 2, 1600, scale=pop(t, 21.5))
            word_caption(img, [(21.7, 'PROCHAINES'), (21.7, 'PÉPITES')], t, 1700, 76, RED, hl={})

    out = img.convert('RGB')
    if shake != (0, 0):
        o2 = Image.new('RGB', (W, H)); o2.paste(out, shake); out = o2
    return out


def plan_sfx():
    for tt in (0.0, 7.84, 13.2, 14.48, 18.52, 20.2):
        ev(max(0, tt - 0.12), 'whoosh')
    for tt in (2.96, 4.3, 5.66, 6.14, 9.76, 10.29, 16.04, 16.96, 17.56, 19.64, 20.24, 20.72, 21.5):
        ev(tt, 'pop')
    for tt in (7.16, 9.76, 19.2):
        ev(tt, 'slam')
    ev(12.55, 'bip', dur=0.62)


if __name__ == '__main__':
    hero = Image.open(HERO).convert('RGBA')
    HERO_OUT = outlined(hero, 10)
    FAKE_CARD = polaroid(fake_version(hero), 520)
    CLIP_FILES = sorted(os.listdir(CLIP))
    bgs = {k: make_bg(k) for k in THEMES}
    rays = {k: make_rays(k) for k in THEMES}
    wm = watermark('NIKE RUNNING')
    plan_sfx()
    prev = os.environ.get('PREVIEW')
    if prev:
        ts = [float(x) for x in prev.split(',')]
        th = [render(x, bgs, rays, wm).resize((270, 480)) for x in ts]
        sh = Image.new('RGB', (270 * min(8, len(th)), 480 * math.ceil(len(th) / 8)))
        for i, im in enumerate(th): sh.paste(im, ((i % 8) * 270, (i // 8) * 480))
        sh.save(os.path.join(SCR, 'preview2.jpg')); sys.exit()
    wav = os.path.join(SCR, 'squelette_sfx.wav')
    sfx.render(events, DUR, wav)
    inputs = ['-i', wav]
    have_vo = os.path.exists(VO)
    if have_vo: inputs += ['-i', VO]
    af = ('[1:a]volume=0.45[s];[2:a]adelay=0|0,apad[v];[v][s]amix=inputs=2:duration=first:normalize=0,'
          'loudnorm=I=-14:TP=-1.5:LRA=11[a]') if have_vo else '[1:a]loudnorm=I=-16:TP=-2[a]'
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-'] + inputs + ['-filter_complex', af, '-map', '0:v', '-map', '[a]', '-t', str(DUR),
                                  '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p',
                                  '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        p.stdin.write(render(i / FPS, bgs, rays, wm).tobytes())
    p.stdin.close(); p.wait()
    print('done', OUT, 'vo' if have_vo else 'NO VO')
