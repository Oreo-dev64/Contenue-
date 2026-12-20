"""Shared bits for videos 85-90 (Drive products, short Hugo VO, no music, light SFX)."""
import functools
import json
from kit22 import *
from PIL import ImageChops

VO24 = os.path.join(SCR, 'dl_vo24')
VO25 = os.path.join(SCR, 'dl_vo25')


def _vodir(name):
    return VO25 if os.path.exists(os.path.join(VO25, name + '.json')) else VO24

CUTS = {
    'aero': os.path.join(SCR, 'aero', 'cut.png'),
    'tokyo': os.path.join(SCR, 'tokyo', 'pant_cut.png'),
    'berlin': os.path.join(SCR, 'berlin', 'cut.png'),
    'rd_pants': os.path.join(SCR, 'div', 'pants.png'),
    'rd_top': os.path.join(SCR, 'div', 'top.png'),
    'zab': os.path.join(SCR, 'zab', 'cut.png'),
}
NAMES = {'aero': 'AEROSWIFT', 'tokyo': 'TOKYO', 'berlin': 'BERLIN', 'rd_pants': 'RUNNING DIVISION',
         'rd_top': 'RUNNING DIVISION', 'zab': 'ENSEMBLE ZABUZA'}


def words(name):
    return [(a, w) for a, w in json.load(open(os.path.join(_vodir(name), name + '.json')))]


def vo24(name):
    return os.path.join(_vodir(name), name + '.mp3')


def at(ws, word, after=0.0):
    for a, w in ws:
        if w == word and a >= after - 1e-6: return a
    raise KeyError(word)


@functools.lru_cache(None)
def cut(name):
    im = Image.open(CUTS[name]).convert('RGBA')
    return im.crop(im.getchannel('A').getbbox())


@functools.lru_cache(None)
def prod(name, h, col=(255, 255, 255)):
    """rimlit product, returns (img, pad, h)."""
    return rimlit(cut(name), h, col)


@functools.lru_cache(None)
def flat(name, h, col=None, glow=0.5):
    """Product scaled to height h with a soft halo, no reflection; centred paste."""
    im = cut(name)
    im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS)
    pad = 70
    out = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    if col:
        m = Image.new('L', out.size, 0); m.paste(im.getchannel('A'), (pad, pad))
        g = Image.new('RGBA', out.size, col + (255,))
        g.putalpha(m.filter(ImageFilter.GaussianBlur(36)).point(lambda v: int(v * glow)))
        out.alpha_composite(g)
    out.alpha_composite(im, (pad, pad))
    return out


def dark_bg(t):
    """Near-black stage with slow dust, no light beams."""
    img = Image.new('RGBA', (W, H), (8, 8, 11, 255))
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(60):
        x = (i * 0.6180339 % 1) * W + math.sin(t * 0.5 + i) * 18
        y = ((i * 0.7548776 % 1) * H - t * (14 + (i % 5) * 6)) % H
        r = 1 + (i % 3)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, 40 + (i % 4) * 20))
    img.alpha_composite(lay)
    return img


def glow_layer(img, lay, blur=14, n=1):
    g = lay.filter(ImageFilter.GaussianBlur(blur))
    for _ in range(n): img.alpha_composite(g)
    img.alpha_composite(lay)


def caps(ws, t0, t1):
    return [(a, w) for a, w in ws if t0 - 1e-6 <= a < t1]
