"""Pixel-art monkey mascot (drawn from scratch, no photo pixels) for the "singe" promo videos.
avatar(pose, mouth, blink) -> RGBA sprite. Poses: 'shaka' (earbuds + shaka), 'cap' (beanie + shades),
'selfie' (phone), 'rock' (rock hand), 'suit' (suit + tie). Default outfit: black running set, green zip."""
import functools
from PIL import Image, ImageDraw, ImageFilter

G = 48          # grid size
UP = 10         # upscale factor -> 480 px sprite

FUR_D = (86, 60, 38)
FUR = (132, 94, 60)
FUR_L = (168, 126, 84)
SKIN = (226, 176, 156)
SKIN_D = (196, 140, 122)
SKIN_L = (238, 196, 178)
EYE = (28, 20, 18)
BLK = (22, 22, 26)
BLK_L = (48, 48, 56)
GRN = (46, 230, 120)
WHT = (240, 240, 240)
GREY = (150, 150, 158)
GREY_D = (110, 110, 118)


def _e(d, box, col):
    d.ellipse(box, fill=col)


def _r(d, box, col):
    d.rectangle(box, fill=col)


def _hand(d, x, y, kind):
    """Hand with the palm's top-left at (x, y). kind: shaka / rock / fist."""
    _r(d, (x, y, x + 6, y + 5), FUR)
    _r(d, (x + 1, y + 1, x + 5, y + 4), SKIN_D)
    if kind == 'shaka':
        _r(d, (x - 1, y - 5, x + 1, y + 1), FUR); _r(d, (x, y - 4, x, y), SKIN_D)        # thumb up
        _r(d, (x + 6, y + 3, x + 10, y + 5), FUR); _r(d, (x + 7, y + 4, x + 9, y + 4), SKIN_D)  # pinky out
    elif kind == 'rock':
        _r(d, (x, y - 6, x + 1, y), FUR)                # index up
        _r(d, (x + 5, y - 6, x + 6, y), FUR)            # pinky up
        _r(d, (x - 2, y + 2, x - 1, y + 4), FUR)        # thumb


@functools.lru_cache(None)
def avatar(pose='shaka', mouth=0, blink=False):
    im = Image.new('RGBA', (G, G), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # body: running set (or suit)
    _e(d, (7, 33, 41, 60), BLK)
    _r(d, (7, 44, 41, 48), BLK)
    _e(d, (10, 34, 38, 42), BLK_L)
    if pose == 'suit':
        d.polygon([(19, 33), (29, 33), (24, 44)], fill=WHT)
        _r(d, (23, 35, 24, 44), BLK)
        d.polygon([(22, 34), (26, 34), (24, 36)], fill=BLK)
    else:
        _r(d, (20, 31, 28, 35), BLK_L)                 # high collar
        _r(d, (24, 32, 24, 47), GRN)                   # green zip
        _r(d, (11, 40, 12, 41), GRN); _r(d, (36, 40, 37, 41), GRN)  # reflective dots
    # neck
    _r(d, (20, 28, 28, 32), FUR_D)
    # ears
    _e(d, (5, 14, 13, 23), FUR); _e(d, (7, 16, 11, 21), SKIN_D)
    _e(d, (35, 14, 43, 23), FUR); _e(d, (37, 16, 41, 21), SKIN_D)
    # head fur
    _e(d, (9, 3, 39, 31), FUR)
    _e(d, (13, 3, 35, 13), FUR_L)
    # face
    _e(d, (13, 9, 35, 30), SKIN)
    _e(d, (14, 10, 34, 17), SKIN_L)                    # brow area
    _r(d, (15, 13, 33, 13), SKIN_D)                    # brow ridge
    # eyes: half-closed, unimpressed
    for ex in (16, 27):
        _e(d, (ex, 14, ex + 5, 18), EYE)
        _r(d, (ex, 13, ex + 5, 15 if not blink else 18), SKIN_D)
        _r(d, (ex + 1, 16, ex + 1, 16), (90, 70, 60)) if not blink else None
    # muzzle
    _e(d, (17, 19, 31, 30), SKIN_L)
    _r(d, (22, 21, 22, 22), FUR_D); _r(d, (25, 21, 25, 22), FUR_D)   # nostrils
    if mouth == 0:
        _r(d, (20, 26, 28, 26), SKIN_D)
        _e(d, (20, 26, 28, 29), SKIN_D)                # pout
        _r(d, (21, 27, 27, 27), SKIN)
    else:
        _e(d, (21, 25, 27, 29 + (mouth > 1)), (90, 30, 34))
        _r(d, (22, 25, 26, 25), WHT)
    # accessories
    if pose in ('cap',):
        _e(d, (10, 0, 38, 16), GREY)
        _r(d, (10, 9, 38, 12), GREY_D)                 # cuff
        _r(d, (14, 13, 33, 17), BLK)                   # shades
        _r(d, (23, 13, 24, 14), BLK)
        _r(d, (16, 14, 18, 14), (90, 90, 110)); _r(d, (27, 14, 29, 14), (90, 90, 110))
    if pose in ('shaka', 'selfie'):
        _r(d, (11, 20, 13, 22), WHT); _r(d, (35, 20, 37, 22), WHT)   # earbuds
        d.line([(12, 23), (16, 31), (22, 38)], fill=WHT)
        d.line([(36, 23), (32, 31), (25, 38)], fill=WHT)
    # hands / props
    if pose == 'shaka':
        _r(d, (33, 34, 39, 42), BLK)                   # sleeve
        _hand(d, 34, 29, 'shaka')
    elif pose == 'rock':
        _r(d, (6, 34, 12, 42), BLK)
        _hand(d, 5, 28, 'rock')
    elif pose == 'selfie':
        _r(d, (35, 36, 41, 44), BLK)
        _r(d, (38, 18, 45, 32), (10, 10, 12))          # phone
        _r(d, (39, 19, 40, 20), GREY_D)                # camera
        _hand(d, 37, 30, 'fist')
    big = im.resize((G * UP, G * UP), Image.NEAREST)
    # dark pixel outline
    a = big.getchannel('A').filter(ImageFilter.MaxFilter(UP + 1 if UP % 2 == 0 else UP))
    out = Image.new('RGBA', big.size, (8, 8, 10, 0)); out.putalpha(a)
    out.alpha_composite(big)
    return out


@functools.lru_cache(None)
def badge(pose='shaka', mouth=0, blink=False, size=300, ring=GRN):
    """Avatar in a round dark badge with a coloured ring (for the corner of a video)."""
    s = size
    out = Image.new('RGBA', (s + 40, s + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    glow = Image.new('RGBA', out.size, (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse([14, 14, s + 26, s + 26], fill=ring + (150,))
    out.alpha_composite(glow.filter(ImageFilter.GaussianBlur(12)))
    d.ellipse([20, 20, s + 20, s + 20], fill=(20, 22, 28, 255), outline=ring + (255,), width=10)
    av = avatar(pose, mouth, blink).resize((int(s * 0.98), int(s * 0.98)), Image.NEAREST)
    m = Image.new('L', out.size, 0); ImageDraw.Draw(m).ellipse([30, 30, s + 10, s + 10], fill=255)
    lay = Image.new('RGBA', out.size, (0, 0, 0, 0))
    lay.alpha_composite(av, (20 + (s - av.width) // 2, 20 + s - av.height + int(s * 0.04)))
    lay.putalpha(Image.composite(lay.getchannel('A'), Image.new('L', out.size, 0), m))
    out.alpha_composite(lay)
    ImageDraw.Draw(out).ellipse([20, 20, s + 20, s + 20], outline=ring + (255,), width=10)
    return out


if __name__ == '__main__':
    import sys
    p = sys.argv[1]
    poses = ['shaka', 'cap', 'selfie', 'rock', 'suit']
    sheet = Image.new('RGBA', (480 * 5, 480 * 2), (16, 16, 20, 255))
    for i, ps in enumerate(poses):
        sheet.alpha_composite(avatar(ps), (480 * i, 0))
        sheet.alpha_composite(avatar(ps, 2), (480 * i, 480))
    sheet.convert('RGB').save(p)


def vo_env(path, fps=30):
    """Per-frame loudness (0..1) of the voice track, for lip flaps."""
    import subprocess
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 's16le', '-ac', '1', '-ar', '24000', '-'],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = 24000 // fps
    e = np.array([np.sqrt(np.mean(a[i:i + n] ** 2)) for i in range(0, len(a) - n, n)])
    return e / max(1e-6, np.percentile(e, 95))


POSES = ['shaka', 'cap', 'selfie', 'rock', 'suit']


def corner(img, t, env, pose, cx=250, cy=1690, size=400, fps=30):
    """Talking monkey badge in the bottom-left corner."""
    import math
    i = int(t * fps)
    v = env[i] if 0 <= i < len(env) else 0
    mouth = 2 if v > 0.55 else (1 if v > 0.22 else 0)
    blink = (t % 3.1) < 0.09
    b = badge(pose, mouth, blink, size)
    bob = -6 * v + 3 * math.sin(t * 2.2)
    img.alpha_composite(b, (int(cx - b.width / 2), int(cy - b.height / 2 + bob)))
