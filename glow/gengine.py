"""Shared glow-style engine (BOY look): radial gradient bg, rotating rays (pre-rotated cache), particles,
glowing Anton captions word by word, pills, annotations, real footage (full screen or cards).
Videos 18-24 use it. Audio = ElevenLabs VO + light SFX, no music."""
import math, os, re, sys
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'pixel'))
import squelette as SQ
from squelette import (font, glow_text, pill, outlined, ease_out, pop, make_bg, make_rays, watermark, particles,
                       fake_version, cross, annotation, W, H, FPS, SCR, WHT, RED, YEL, BLU, GRN)
import engine as PX

SQ.THEMES['purple'] = ((70, 24, 120), (12, 4, 26), (130, 60, 200), (190, 110, 255))
SQ.THEMES['green'] = ((12, 90, 50), (2, 18, 10), (30, 160, 90), GRN)
THEMES = SQ.THEMES
BLK = (12, 12, 18)
PINK = (255, 90, 160)

CLIPS = os.path.join(SCR, 'clips2')
STILLS = os.path.join(SCR, 'stills')
VO_DIR = os.path.join(SCR, 'dl_vo5')
ROT_STEPS = 16


def paste(img, im, cx, cy, scale=1.0, angle=0.0, alpha=1.0):
    SQ.paste(img, im, cx, cy, scale, angle, alpha)


class Glow:
    def __init__(self, themes=None, wm='DESTOCKAGE'):
        themes = themes or list(THEMES)
        self.bgs = {k: make_bg(k) for k in themes}
        self.rays = {}
        n = 22
        for k in themes:
            big = make_rays(k, n)
            frames = []
            for i in range(ROT_STEPS):
                a = i * (360 / n * 2) / ROT_STEPS
                r = big.rotate(a, resample=Image.BILINEAR)
                frames.append(r.crop((1200 - W // 2, int(1200 - H * 0.45), 1200 + W // 2, int(1200 + H * 0.55))))
            self.rays[k] = frames
        self.wm = watermark(wm)

    def frame(self, theme, t, rays=True, wm=True):
        img = self.bgs[theme].copy()
        if rays:
            img.alpha_composite(self.rays[theme][int(t * 7) % ROT_STEPS])
        if wm:
            x = -int((t * 30) % 300)
            img.alpha_composite(self.wm.crop((-x, 0, -x + W, H)))
        d = ImageDraw.Draw(img, 'RGBA')
        particles(d, t, THEMES[theme][3])
        return img, d


# ------------------------------------------------------------ media
_cache = {}


def still(name):
    k = ('s', name)
    if k not in _cache:
        _cache[k] = Image.open(os.path.join(STILLS, name)).convert('RGBA')
    return _cache[k]


def clip(name, t, t0=0.0, start=0, speed=1.0):
    files = _cache.get(('c', name))
    if files is None:
        files = sorted(os.listdir(os.path.join(CLIPS, name))); _cache[('c', name)] = files
    i = int(start + max(0.0, t - t0) * FPS * speed)
    i = min(len(files) - 1, i)
    return Image.open(os.path.join(CLIPS, name, files[i])).convert('RGBA')


def nframes(name):
    return len(os.listdir(os.path.join(CLIPS, name)))


def fullscreen(img, im, zoom=1.0, dim=0.0, grade=None):
    """Cover-crop footage to 1080x1920 with an optional slow zoom and darkening."""
    s = max(W / im.width, H / im.height) * zoom
    fr = im.resize((int(im.width * s), int(im.height * s)), Image.BILINEAR)
    x0 = (fr.width - W) // 2; y0 = (fr.height - H) // 2
    fr = fr.crop((x0, y0, x0 + W, y0 + H))
    if grade:
        fr = ImageEnhance.Color(fr.convert('RGB')).enhance(grade).convert('RGBA')
    img.alpha_composite(fr)
    if dim > 0:
        img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(255 * dim))))


_grad = {}


def shade_top_bottom(img, top=620, bottom=520, a=200):
    k = (top, bottom, a)
    if k not in _grad:
        g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        for y in range(top):
            d.line([(0, y), (W, y)], fill=(0, 0, 0, int(a * (1 - y / top) ** 1.4)))
        for y in range(bottom):
            d.line([(0, H - 1 - y), (W, H - 1 - y)], fill=(0, 0, 0, int(a * (1 - y / bottom) ** 1.4)))
        _grad[k] = g
    img.alpha_composite(_grad[k])


def card(im, w, border=16, col=WHT, radius=22):
    r = w / im.width
    im = im.convert('RGBA').resize((w, int(im.height * r)), Image.BILINEAR)
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius, fill=255)
    im.putalpha(m)
    c = Image.new('RGBA', (w + border * 2 + 20, im.height + border * 2 + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(c)
    d.rounded_rectangle([12, 18, w + border * 2 + 12, im.height + border * 2 + 18], radius + border, fill=(0, 0, 0, 120))
    d.rounded_rectangle([0, 0, w + border * 2, im.height + border * 2], radius + border, fill=col)
    c.alpha_composite(im, (border, border))
    return c


def card_c(name, w, **kw):
    k = ('card', name, w, tuple(sorted(kw.items())))
    if k not in _cache:
        _cache[k] = card(still(name), w, **kw)
    return _cache[k]


def fake_card(w=520):
    k = ('fake', w)
    if k not in _cache:
        _cache[k] = card(fake_version(Image.open(os.path.join(SCR, 'prod', 'hero.png')).convert('RGBA')), w)
    return _cache[k]


def hero_cut():
    k = ('hero',)
    if k not in _cache:
        _cache[k] = outlined(Image.open(os.path.join(SCR, 'prod', 'hero.png')).convert('RGBA'), 10)
    return _cache[k]


# ------------------------------------------------------------ captions
def load_words(name, subs=None):
    """Word list [(t, WORD)] from words.txt (ElevenLabs timings), tags removed, upper case."""
    for line in open(os.path.join(VO_DIR, 'words.txt'), encoding='utf-8'):
        n, rest = line.split(' (', 1)
        if n != name: continue
        body = rest.split('): ', 1)[1]
        out = []
        for tok in body.split():
            w, ts = tok.rsplit('@', 1)
            if w.startswith('[') or w[0] in '«»' or w in (':', '?'):
                if w in (':', '?') and out: out[-1] = (out[-1][0], out[-1][1] + ' ?' if w == '?' else out[-1][1] + ' :')
                continue
            out.append((float(ts), w.upper()))
        if subs:
            res = []
            i = 0
            while i < len(out):
                hit = False
                for seq, rep in subs.items():
                    parts = seq.split(' ')
                    if [w.strip('.,…') for _, w in out[i:i + len(parts)]] == parts:
                        tail = out[i + len(parts) - 1][1]
                        punct = tail[len(tail.rstrip('.,…?! ')):]
                        res.append((out[i][0], rep + punct)); i += len(parts); hit = True; break
                if not hit:
                    res.append(out[i]); i += 1
            out = res
        return out
    raise KeyError(name)


def phrases(words, maxw=5):
    ph, cur = [], []
    for tw in words:
        cur.append(tw)
        w = tw[1]
        end = w.endswith(('.', '?', '!', ':', '…', ','))
        if end or len(cur) >= maxw:
            i = words.index(tw)
            nxt = words[i + 1:i + 3]
            soon = any(x[1].endswith(('.', '?', '!', '…')) for x in nxt)
            if end or not soon or len(cur) >= maxw + 2:
                ph.append(cur); cur = []
    if cur: ph.append(cur)
    return ph


def strip_norm(w):
    return re.sub(r'[^A-Z0-9:ÀÂÄÇÉÈÊËÎÏÔÖÙÛÜ\'-]', '', w)


def captions(img, t, ph, y=330, sz=96, glowc=BLU, hl=None, until=None):
    """Show the phrase being spoken, word by word, with the key words coloured."""
    if until is not None and t >= until: return
    cur = None
    for p in ph:
        if t >= p[0][0] - 0.02: cur = p
    if cur is None: return
    shown = [(ts, w) for ts, w in cur if t >= ts - 0.02]
    lines, line = [], []
    for ts, w in shown:
        trial = ' '.join(x for _, x in line + [(ts, w)])
        if font(sz).getlength(trial) > 960 and line:
            lines.append(line); line = [(ts, w)]
        else:
            line.append((ts, w))
    lines.append(line)
    hl = hl or {}
    yy = y
    for line in lines:
        # build line image word by word so key words get their colour
        parts = []
        for ts, w in line:
            c = hl.get(strip_norm(w), WHT)
            gi = glow_text(w, sz, c, glowc if c == WHT else (25, 20, 30))
            sc = 1 + 0.22 * max(0, 1 - (t - ts) / 0.12)
            parts.append((gi, sc))
        sp = int(sz * 0.26) - 120
        total = sum(int(g.width * s) for g, s in parts) + sp * (len(parts) - 1)
        x = W / 2 - total / 2
        for g, s in parts:
            gw = int(g.width * s)
            paste(img, g, x + gw / 2, yy, scale=s)
            x += gw + sp
        yy += int(sz * 1.12)


def big(img, text, cx, cy, sz, col=WHT, glowc=RED, scale=1.0, angle=0):
    paste(img, glow_text(text, sz, col, glowc), cx, cy, scale=scale, angle=angle)


def tag(img, text, cx, cy, sz=56, bg=YEL, fg=BLK, scale=1.0, angle=0, radius=None):
    paste(img, pill(text, int(sz * 1.25), bg, fg, radius=radius), cx, cy, scale=scale, angle=angle)


def bip(img, t, t0):
    if t < t0: return (0, 0)
    tag(img, 'BIP', W / 2, 1180, 150, RED, WHT, scale=pop(t, t0, 0.14, 0.4), angle=-4, radius=26)
    return PX.shake_amt(t, t0, 0.25, 12)


def flash(img, t, t0, col=(255, 255, 255), dur=0.12, a=170):
    if t0 <= t < t0 + dur:
        img.alpha_composite(Image.new('RGBA', (W, H), col + (int(a * (1 - (t - t0) / dur)),)))


def counter(img, t, t0, n, cx, cy, sz=110, col=YEL, glowc=YEL):
    if t < t0: return
    paste(img, glow_text(n, sz, col, glowc), cx, cy, scale=pop(t, t0, 0.2, 0.4))


def finish(img, sh=(0, 0)):
    out = img.convert('RGB')
    if sh != (0, 0):
        o = Image.new('RGB', (W, H), (0, 0, 0)); o.paste(out, sh); out = o
    return out


def last_word_end(name):
    ws = load_words(name)
    return ws[-1][0]


render_video = PX.render_video
