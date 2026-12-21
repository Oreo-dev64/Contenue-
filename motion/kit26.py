"""Engine for videos 100-109: conversion-first TikTok promos.
Text hook on frame 0, giant product, real Vinted prices as red stamps, word-by-word captions, hard cuts with a
zoom punch on every scene change. A video is a list of scenes: (start_time, kind, args)."""
from kit24 import *

SET_PATH = os.path.join(SCR, 'div', 'set.png')
if not os.path.exists(SET_PATH):
    _t = Image.open(CUTS['rd_top']).convert('RGBA'); _t = _t.crop(_t.getchannel('A').getbbox())
    _p = Image.open(CUTS['rd_pants']).convert('RGBA'); _p = _p.crop(_p.getchannel('A').getbbox())
    _t = _t.resize((round(_t.width * 0.62 * _p.height / _t.height), round(0.62 * _p.height)), Image.LANCZOS)
    _o = Image.new('RGBA', (_t.width + _p.width - 60, _p.height), (0, 0, 0, 0))
    _o.alpha_composite(_p, (_t.width - 60, 0)); _o.alpha_composite(_t, (0, 40))
    _o.save(SET_PATH)
CUTS['rd'] = SET_PATH
NAMES['rd'] = 'RUNNING DIVISION'
LABEL = {'aero': 'NIKE AEROSWIFT', 'tokyo': 'NIKE TOKYO', 'berlin': 'NIKE BERLIN', 'rd': 'RUNNING DIVISION',
         'zab': 'ENSEMBLE ZABUZA', 'rd_pants': 'RUNNING DIVISION'}
YEL = (255, 214, 0)


@functools.lru_cache(None)
def big(key, h, col):
    return prod(key, h, col)


def hero(img, key, t, t0, col=WHITE, h=1000, foot=1330, cx=540, sc=1.0, a=1.0):
    """Giant rim-lit product with a slow push-in from the scene start."""
    im, pad, hh = big(key, h, col)
    w = im.width - 2 * pad
    if w > 1000:  # wide sets: shrink to fit the width
        sc *= 1000 / w
    s = sc * (1.0 + 0.05 * k(t, t0, 3.0)) * (1.06 - 0.06 * eo(k(t, t0, 0.25)))
    place_product(img, (im, pad, hh), cx, foot + 12 * math.sin(t * 1.6), s, a)


@functools.lru_cache(None)
def stroke_word(w, sz, col):
    """Word with a black stroke; fixed ascender baseline so words of a line align."""
    f = font(sz, 'InterDisplay-Black')
    asc, desc = f.getmetrics()
    l, _, r, _ = f.getbbox(w, stroke_width=10, anchor='la')
    im = Image.new('RGBA', (r - l + 20, asc + desc + 30), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10 - l, 15), w, font=f, fill=col, stroke_width=10, stroke_fill=(0, 0, 0), anchor='la')
    return im


def chunks(ws, maxw=3):
    """Group words into caption chunks (break after punctuation or every maxw words)."""
    out, cur = [], []
    for i, (a, w) in enumerate(ws):
        cur.append((a, w))
        nxt = ws[i + 1][1] if i + 1 < len(ws) else ''
        n = sum(len(x) + 1 for _, x in cur)
        if len(cur) >= maxw or w[-1] in '.,?!:' or n + len(nxt) > 17:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


def captions(img, t, ws, y=1490, sz=96, accent=GREEN, skip=()):
    for lo, hi in skip:
        if lo <= t < hi: return
    ch = chunks(ws)
    cur = None
    for i, c in enumerate(ch):
        end = ch[i + 1][0][0] if i + 1 < len(ch) else 99
        if c[0][0] - 0.03 <= t < end: cur = c
    if not cur: return
    for lo, hi in skip:
        if lo <= cur[0][0] < hi: return
    ims = []
    for j, (a, w) in enumerate(cur):
        nxt = cur[j + 1][0] if j + 1 < len(cur) else 99
        active = a - 0.03 <= t < nxt
        ims.append((a, stroke_word(w, sz, accent if active else WHITE), active))
    gap = 20
    tw = sum(im.width for _, im, _ in ims) + gap * (len(ims) - 1)
    sc = min(1.0, 1000 / tw)
    x = 540 - tw * sc / 2
    for a, im, active in ims:
        p = eo(k(t, a - 0.03, 0.12))
        if p > 0:
            s = sc * (1.0 + (0.1 if active else 0) + 0.25 * (1 - p))
            paste(img, im, x + im.width * sc / 2, y, s, min(1, p * 2))
        x += (im.width + gap) * sc


@functools.lru_cache(None)
def hook_lines(lines, accents, sz, first=1.0):
    """Big hook text block: list of lines, words in accents get YEL; first line can be scaled up."""
    rows = []
    for i, line in enumerate(lines):
        z = int(sz * (first if i == 0 else 1))
        ws = [stroke_word(w, z, YEL if w in accents else WHITE) for w in line.split()]
        rows.append(ws)
    gap = sz * 0.1
    lh = sz * 1.12
    width = max(sum(i.width for i in r) + gap * (len(r) - 1) for r in rows)
    out = Image.new('RGBA', (int(width) + 20, int(lh * (len(rows) + first - 1)) + 40), (0, 0, 0, 0))
    y = 0
    for i, r in enumerate(rows):
        x = (out.width - (sum(i.width for i in r) + gap * (len(r) - 1))) / 2
        for im in r:
            out.alpha_composite(im, (int(x), int(y))); x += im.width + gap
        y += lh * (first if i == 0 else 1)
    if out.width > 1020:
        f = 1020 / out.width
        out = out.resize((1020, int(out.height * f)), Image.LANCZOS)
    return out


@functools.lru_cache(None)
def price_stamp(txt, col, sz=150, sub=None):
    f = font(sz, 'InterDisplay-Black')
    tw = f.getlength(txt)
    w, h = int(tw + sz * 0.8), int(sz * 1.35)
    sh = int(sz * 0.5) if sub else 0
    im = Image.new('RGBA', (w + 60, h + sh + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if sub:
        d.text((30 + w / 2, 30 + sh / 2), sub, font=font(int(sz * 0.32), 'InterDisplay-Black'), fill=WHITE, anchor='mm')
    d.rounded_rectangle([30, 30 + sh, 30 + w, 30 + sh + h], int(sz * 0.3), fill=col + (255,))
    d.text((30 + w / 2, 30 + sh + h / 2 + 4), txt, font=f, fill=WHITE if col != GREEN else INK, anchor='mm')
    g = im.filter(ImageFilter.GaussianBlur(18))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.alpha_composite(g); out.alpha_composite(im)
    return out


def slam(img, im, t, t0, cx, cy, rot=-6, s0=2.2):
    """Stamp slam: big -> 1 with overshoot (fits within 1020 px)."""
    if t < t0: return 0
    p = k(t, t0, 0.18)
    sc = s0 - (s0 - 1) * eo(p)
    if p >= 1: sc = 1 + 0.04 * math.sin(math.pi * k(t, t0 + 0.18, 0.15))
    sc *= min(1.0, 1020 / im.width)
    paste(img, im, cx, cy, sc, min(1, p * 3), rot)
    return p


@functools.lru_cache(None)
def name_tag(key):
    return pill(LABEL.get(key, NAMES.get(key, key)), 54, WHITE, INK)


P_AUTH = pill('AUTHENTIQUE', 72, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 72, WHITE, INK, check=True)
P_NO11 = pill('PAS DE 1:1', 64, RED, WHITE)


@functools.lru_cache(None)
def big_text(txt, sz, col):
    return stroke_word(txt, sz, col)


@functools.lru_cache(None)
def pill_cached(txt):
    return pill(txt, 66, GREEN, INK)


@functools.lru_cache(None)
def meme(name, h):
    """Cut-out photo sticker (white outline) from SCR/singe/<name>_sticker.png, scaled to height h."""
    im = Image.open(os.path.join(SCR, 'singe', name + '_sticker.png')).convert('RGBA')
    return im.resize((round(im.width * h / im.height), h), Image.LANCZOS)


class Promo:
    """scenes: list of (t0, kind, dict). kinds: hook, hero, price, minus, rank, grid, slam, auth, cta."""

    def __init__(self, name, dur, scenes, hook_skip=None, singe=False):
        self.name, self.dur, self.ws = name, dur, words(name)
        self.singe = None
        if singe:
            import singe as _sg
            self.singe = (_sg, _sg.vo_env(vo24(name)))
        self.scenes = sorted(scenes, key=lambda s: s[0])
        self.t_cta = [s[0] for s in self.scenes if s[1] == 'cta'][0]
        self.skip = [(s[0], self.end(i)) for i, s in enumerate(self.scenes) if s[1] in ('hook', 'slam')]

    def end(self, i):
        return self.scenes[i + 1][0] if i + 1 < len(self.scenes) else self.dur + 1

    def scene(self, t):
        cur = 0
        for i, s in enumerate(self.scenes):
            if t >= s[0]: cur = i
        return cur

    def render(self, t):
        i = self.scene(t)
        t0, kind, a = self.scenes[i]
        col = a.get('col', {'price': RED, 'rank': RED, 'auth': GREEN, 'cta': GREEN, 'minus': GREEN}.get(kind, (80, 80, 96)))
        img = stage2(t, col, 0.7)
        getattr(self, 'k_' + kind)(img, t, t0, a)
        if a.get('meme'):
            mx, my = a.get('mpos', (790, 1180))
            pop_in(img, meme(a['meme'], a.get('mh', 520)), t, t0 + 0.12, mx, my, rot=a.get('mrot', 8), s=1.8)
        captions(img, t, self.ws, y=1440 if self.singe else 1490, skip=self.skip)
        if self.singe:
            sg, env = self.singe
            pose = 'shaka' if kind == 'cta' else a.get('pose', sg.POSES[i % len(sg.POSES)])
            sg.corner(img, t, env, pose)
        if t0 <= t < t0 + 0.07 and i > 0: flash(img, 0.35, WHITE)
        z = 1.0 + 0.07 * (1 - eo(k(t, t0, 0.22))) if i > 0 else 1.0
        return finish(zoom(img, z), t)

    # -- scene kinds
    def k_hook(self, img, t, t0, a):
        if a.get('key'):
            hero(img, a['key'], t, t0, a.get('pcol', WHITE), h=a.get('h', 860), foot=1560)
        im = hook_lines(tuple(a['lines']), tuple(a.get('acc', ())), a.get('sz', 140), a.get('first', 1.0))
        dy = -8 * math.sin(math.pi * k(t, 0, 0.25))
        paste(img, im, 540, 230 + im.height / 2 + dy, 1, 1)

    def k_hero(self, img, t, t0, a):
        hero(img, a['key'], t, t0, a.get('pcol', WHITE), h=a.get('h', 1050))
        if a.get('tag', True):
            pop_in(img, name_tag(a['key']), t, t0 + 0.05, 540, 300, s=1.8)

    def k_price(self, img, t, t0, a):
        hero(img, a['key'], t, t0, RED, h=1000)
        pop_in(img, name_tag(a['key']), t, t0, 540, 290, s=1.8)
        slam(img, price_stamp(a['price'], RED, 150, a.get('sub', 'SUR VINTED')), t, a.get('ts', t0 + 0.1), 540, 1110, -7)

    def k_minus(self, img, t, t0, a):
        hero(img, a['key'], t, t0, GREEN, h=1000)
        st = price_stamp(a['old'], RED, 120, 'SUR VINTED')
        paste(img, st, 300, 520, 0.8, 1, 6)
        strike(img, 300, 560, 330, k(t, t0 + 0.05, 0.2), WHITE, 14)
        slam(img, price_stamp(a['new'], GREEN, 170, a.get('sub', 'CHEZ MOI')), t, a.get('ts', t0 + 0.25), 600, 1080, -5)

    def k_rank(self, img, t, t0, a):
        hero(img, a['key'], t, t0, RED, h=980, cx=600)
        slam(img, big_text(a['n'], 260, YEL), t, t0, 210, 470, -8, 1.8)
        pop_in(img, name_tag(a['key']), t, t0 + 0.05, 600, 300, s=1.8)
        if a.get('price'):
            slam(img, price_stamp(a['price'], RED, 120, 'SUR VINTED'), t, a.get('ts', t0 + 0.35), 600, 1140, 6)

    def k_grid(self, img, t, t0, a):
        keys = a['keys']
        pos = [(290, 640), (790, 640), (290, 1130), (790, 1130)] if len(keys) == 4 else \
              [(290, 640), (790, 640), (540, 1130)]
        for j, key in enumerate(keys):
            tj = a.get('times', [t0 + 0.08 * j] * len(keys))[j]
            if t < tj: continue
            p = eback(k(t, tj, 0.3), 1.5)
            im = flat(key, 470, GREEN if a.get('green') else None, 0.4)
            x, y = pos[j]
            paste(img, im, x, y + 60 * (1 - min(1, p)), 0.6 + 0.4 * min(1, p), min(1, p * 2))

    def k_slam(self, img, t, t0, a):
        if a.get('key'):
            im = flat(a['key'], 1100, None)
            dk = Image.eval(im.convert('RGB'), lambda v: int(v * 0.3)); dk.putalpha(im.getchannel('A'))
            paste(img, dk, 540, 980, 1 + 0.04 * k(t, t0, 2), 0.9)
        lines = a['lines']
        for j, (txt, sz, col) in enumerate(lines):
            tj = t0 + a.get('stagger', 0.0) * j
            if t < tj: continue
            slam(img, big_text(txt, sz, col), t, tj, 540, a.get('y', 820) + j * sz * 1.1, a.get('rot', -3), 1.8)
        if a.get('stamp'):
            txt, col, sz, sub, sy = a['stamp']
            slam(img, price_stamp(txt, col, sz, sub), t, a.get('ts', t0 + 0.3), 540, sy, -6)
        if a.get('xmark') and t >= t0 + 0.25:
            xmark(img, 540, a.get('y', 820) - 330, 150, k(t, t0 + 0.15, 0.25), RED, 36)

    def k_auth(self, img, t, t0, a):
        hero(img, a['key'], t, t0, GREEN, h=a.get('h', 980), foot=1250)
        pop_in(img, P_AUTH, t, a.get('t_auth', t0 + 0.05), 540, 300, rot=-3, s=1.8)
        if a.get('t_dest'):
            pop_in(img, P_DEST, t, a['t_dest'], 540, 420, rot=2, s=1.8)

    def k_cta(self, img, t, t0, a):
        keys = a.get('keys', ['aero', 'tokyo', 'berlin'])
        n = len(keys)
        for j, key in enumerate(keys):
            p = eback(k(t, t0 + 0.06 * j, 0.3), 1.4)
            x = 540 + (j - (n - 1) / 2) * (900 / max(1, n - 1) if n > 1 else 0) * 0.72
            im = flat(key, 560 if n > 1 else 900, GREEN, 0.45)
            paste(img, im, x, 820 + 40 * (1 - min(1, p)), (0.95 if n > 1 else 1) * min(1.05, p), min(1, p * 2),
                  (j - (n - 1) / 2) * 5)
        txt = a.get('txt', 'DISCORD EN BIO')
        slam(img, big_text(txt, 120, GREEN), t, t0 + 0.1, 540, 300, -3, 1.6)
        if txt == 'DISCORD EN BIO':
            cta(img, t, t0 + 0.2, GREEN, y=1250)
        else:
            pointer(img, t, t0 + 0.2, GREEN)
            pop_in(img, pill_cached(txt), t, t0 + 0.28, 540, 1250, s=1.5)

    def sfx(self):
        cuts = [s[0] for s in self.scenes[1:]]
        stamps = [s[2].get('ts', s[0] + 0.1) for s in self.scenes if s[1] in ('price', 'rank', 'minus', 'slam')]
        stamps += [s[0] for s in self.scenes if s[1] == 'rank']
        return light_sfx(self.dur, impacts=stamps, whooshes=cuts, pops=[self.t_cta + 0.1])

    def run(self):
        run(self.name, self.render, self.sfx, vo24(self.name), self.dur)
