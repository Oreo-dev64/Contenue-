"""Shared bits for videos 63-72 (Hugo voice-over, no music, light SFX)."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from dark import stage2, rimlit, glow_num, pointer, headline, stamp, place_product, RED, WHITE
from division import W, H, INK, font, eo, eio, eback, k, paste, pill, rounded, draw_ring_box
from b3common import SRC, Clip, grade, phone_card, mixer, whoosh, impact, pop, tick, bleep, finish, run, SCR
from beat import zoom, flash, strike, product

GREEN = (90, 255, 150)
GOLD = (255, 200, 70)
CYAN = (80, 220, 255)
PURPLE = (170, 120, 255)
ORANGE = (255, 130, 40)
ICE = (120, 200, 255)
TEAL = (20, 190, 180)
GREY = (120, 120, 128)
VO_DIR = os.path.join(SCR, 'dl_vo20')
TOKYO = os.path.join(SCR, 'tokyo2')


def vo(name):
    return os.path.join(VO_DIR, name + '.mp3')


def pop_in(img, im, t, t0, cx, cy, sc=1.0, t_out=None, rot=0.0, s=1.6, d=0.35, dy=0):
    """Back-eased scale-in at t0, optional fade/scale-out at t_out."""
    if t < t0 or (t_out is not None and t >= t_out + 0.2): return 0
    p = eback(k(t, t0, d), s)
    out = eio(k(t, t_out, 0.2)) if t_out is not None else 0
    paste(img, im, cx, cy + dy * (1 - min(1, p)), sc * p * (1 - 0.3 * out), min(1, p * 1.5) * (1 - out), rot)
    return p


def slide_in(img, im, t, t0, cx, cy, frm=(0, 300), sc=1.0, t_out=None, d=0.4, to=None):
    if t < t0 or (t_out is not None and t >= t_out + 0.25): return
    p = eo(k(t, t0, d))
    x = cx + frm[0] * (1 - p); y = cy + frm[1] * (1 - p)
    a = min(1, p * 2)
    if t_out is not None and t >= t_out:
        q = eio(k(t, t_out, 0.25)); to = to or (-frm[0], -frm[1])
        x += to[0] * q; y += to[1] * q; a *= 1 - q
    paste(img, im, x, y, sc, a)


def punch(t, cues, amt=0.035, d=0.35):
    """Camera zoom kick that decays after each cue."""
    z = 1.0
    for c in cues:
        if c <= t < c + d: z += amt * (1 - (t - c) / d) ** 2
    return z


def flashes(img, t, cues, col, a=0.35):
    for c in cues:
        if c <= t < c + 0.14: flash(img, a * (1 - (t - c) / 0.14), col)


P_BIO = {}


def cta(img, t, t0, col, y=1560, extra=()):
    """Discord en bio pill + pointer to the avatar; optional small pills above it."""
    if t < t0: return
    key = col
    if key not in P_BIO: P_BIO[key] = pill('DISCORD EN BIO', 66, col, INK)
    pointer(img, t, t0, col)
    pop_in(img, P_BIO[key], t, t0 + 0.08, 540, y, s=1.5)
    for i, im in enumerate(extra):
        pop_in(img, im, t, t0 + 0.2 + 0.12 * i, 540, y - 190 - i * 140, s=1.5)


def xmark(img, cx, cy, r, p, col=RED, width=26):
    """Two strokes drawn one after the other (p 0..1)."""
    if p <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    p1 = min(1, p * 2); p2 = max(0, p * 2 - 1)
    d.line([(cx - r, cy - r), (cx - r + 2 * r * p1, cy - r + 2 * r * p1)], fill=col + (255,), width=width)
    if p2 > 0: d.line([(cx + r, cy - r), (cx + r - 2 * r * p2, cy - r + 2 * r * p2)], fill=col + (255,), width=width)
    g = lay.filter(ImageFilter.GaussianBlur(10)); img.alpha_composite(g); img.alpha_composite(lay)


def check(img, cx, cy, r, p, col=GREEN, width=26):
    if p <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a = (cx - r, cy); b = (cx - r * 0.3, cy + r * 0.7); c = (cx + r, cy - r * 0.8)
    p1 = min(1, p * 2); p2 = max(0, p * 2 - 1)
    d.line([a, (a[0] + (b[0] - a[0]) * p1, a[1] + (b[1] - a[1]) * p1)], fill=col + (255,), width=width)
    if p2 > 0: d.line([b, (b[0] + (c[0] - b[0]) * p2, b[1] + (c[1] - b[1]) * p2)], fill=col + (255,), width=width)
    g = lay.filter(ImageFilter.GaussianBlur(10)); img.alpha_composite(g); img.alpha_composite(lay)


def card(w, h, fill=(18, 18, 22), outline=(255, 255, 255), oa=60, r=40, glow_col=None, glow=0.5):
    pad = 70
    out = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    if glow_col:
        g = Image.new('RGBA', out.size, (0, 0, 0, 0))
        ImageDraw.Draw(g).rounded_rectangle([pad, pad, pad + w, pad + h], r, fill=glow_col + (int(255 * glow),))
        out.alpha_composite(g.filter(ImageFilter.GaussianBlur(36)))
    d = ImageDraw.Draw(out)
    d.rounded_rectangle([pad, pad, pad + w, pad + h], r, fill=fill + (245,), outline=outline + (oa,), width=4)
    return out


def text(txt, sz, col=WHITE, w='InterDisplay-Black'):
    f = font(sz, w)
    l, tp, r, b = f.getbbox(txt)
    im = Image.new('RGBA', (r - l + 10, b - tp + 10), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((5 - l, 5 - tp), txt, font=f, fill=col)
    return im


def glow_text(txt, sz, col):
    im = text(txt, sz, col)
    pad = 30
    out = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); out.paste(im, (pad, pad))
    g = out.filter(ImageFilter.GaussianBlur(16))
    res = Image.new('RGBA', out.size, (0, 0, 0, 0)); res.alpha_composite(g); res.alpha_composite(out)
    return res


def window(clip, s, w, h, col, z0=1.0):
    """Framed, glowing window onto a clip frame (for the supplier warehouse footage)."""
    fr = grade(clip.at(s), 0.92, 1.08)
    z = z0 + 0.04 * s
    cw, ch = 720 / z, 720 * h / w / z
    fr = fr.crop((360 - cw / 2, 640 - ch / 2, 360 + cw / 2, 640 + ch / 2)).resize((w, h), Image.BICUBIC)
    win = rounded(fr.convert('RGBA'), 40)
    pad = 60
    out = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    d.rounded_rectangle([pad - 5, pad - 5, pad + w + 5, pad + h + 5], 44, outline=col + (255,), width=6)
    out = Image.alpha_composite(out.filter(ImageFilter.GaussianBlur(20)), out)
    out.alpha_composite(win, (pad, pad))
    return out


def light_sfx(dur, impacts=(), whooshes=(), ticks=(), pops=(), bleeps=()):
    out, add = mixer(dur)
    for t in impacts: add(t, impact(), 0.55)
    for i, t in enumerate(whooshes): add(max(0, t - 0.15), whoosh(0.3, 7 + i), 0.18)
    for t in ticks: add(t, tick(2300), 0.16)
    for t in pops: add(t, pop(), 0.25)
    for t, d in bleeps: add(t, bleep(d), 1.1)
    return out * 0.5
