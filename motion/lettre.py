"""Video 77 (~13.2 s): full-screen kinetic typography - 'À TOUS LES GROS FLOCOS QUI ACHÈTENT SUR VINTED !'
Giant words slam, slide and count up block by block (250 rolls up, ÷3, AUTHENTIQUE, DÉSTOCKAGE over the warehouse
footage), each block blown past the camera into the next, ending on 'ARRÊTEZ D'ÊTRE DES GROS FILS DE [BIP]' with a
glitch bleep, then Discord en bio."""
import functools
from kit20 import *

DUR = 13.2
VO = os.path.join(SCR, 'dl_vo21', 'lettre.mp3')
CLIP = Clip('v4.mp4')
BER = product('BERLIN', 900, RED)
BIP_T, BIP_D = 10.95, 0.62

# blocks: (t_start, t_end, bg colour, [(t_in, text, size, colour, style)])
BLOCKS = [
    (0.0, 1.2, RED, [(0.08, 'À TOUS', 200, WHITE, 'slam'), (0.44, 'LES GROS', 190, WHITE, 'left'),
                     (0.8, 'FLOCOS', 280, RED, 'slam')]),
    (1.2, 2.8, RED, [(1.2, 'QUI', 150, WHITE, 'right'), (1.28, 'ACHÈTENT', 190, WHITE, 'left'),
                     (1.6, 'SUR', 150, WHITE, 'right'), (1.76, 'VINTED !', 230, RED, 'slam')]),
    (2.8, 4.32, RED, [(2.8, 'VOUS PAYEZ', 160, WHITE, 'left'), (3.32, '#COUNT', 420, RED, 'slam'),
                      (4.08, 'BALLES', 190, WHITE, 'right')]),
    (4.32, 6.8, GREEN, [(4.32, 'UN TRUC', 150, WHITE, 'left'), (4.64, 'QUI COÛTE', 150, WHITE, 'right'),
                        (5.04, '÷3', 460, GREEN, 'slam'), (5.68, 'CHEZ MON', 130, WHITE, 'left'),
                        (5.973, 'FOURNISSEUR', 150, GREEN, 'right')]),
    (6.8, 7.76, GREEN, [(6.8, 'AUTHEN-', 240, GREEN, 'slam'), (6.95, 'TIQUE.', 240, GREEN, 'slam')]),
    (7.76, 8.85, WHITE, [(7.76, 'DÉSTO-', 250, WHITE, 'slam'), (7.9, 'CKAGE.', 250, WHITE, 'slam')]),
    (8.85, 12.0, RED, [(8.853, 'ALORS', 150, WHITE, 'left'), (9.12, 'ARRÊTEZ', 210, WHITE, 'slam'),
                       (9.64, "D'ÊTRE DES", 150, WHITE, 'right'), (10.04, 'GROS FILS', 200, WHITE, 'left'),
                       (10.56, 'DE', 150, WHITE, 'right'), (BIP_T, '#BIP', 300, RED, 'slam')]),
]


@functools.lru_cache(None)
def word(txt, sz, col):
    f = font(sz)
    while f.getlength(txt) > 980 and sz > 40:
        sz -= 6; f = font(sz)
    l, tp, r, b = f.getbbox(txt)
    pad = 50
    im = Image.new('RGBA', (r - l + 2 * pad, b - tp + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - l, pad - tp), txt, font=f, fill=col + (255,))
    g = im.filter(ImageFilter.GaussianBlur(20))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.alpha_composite(g); out.alpha_composite(im)
    return out


@functools.lru_cache(None)
def bip_pill(sz):
    f = font(int(sz * 0.7))
    w = int(f.getlength('BIP') + sz * 0.9); h = int(sz * 1.1)
    im = Image.new('RGBA', (w + 80, h + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 40, 40 + w, 40 + h], h // 2, fill=RED + (255,))
    d.text((40 + w / 2, 40 + h / 2 + 4), 'BIP', font=f, fill=(255, 255, 255, 255), anchor='mm')
    g = im.filter(ImageFilter.GaussianBlur(24))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.alpha_composite(g); out.alpha_composite(g); out.alpha_composite(im)
    return out


def item_img(t, txt, sz, col):
    if txt == '#COUNT':
        v = int(round(250 * eo(k(t, 3.32, 0.7))))
        return word(f'{v} €', sz, col)
    if txt == '#BIP':
        return bip_pill(sz)
    return word(txt, sz, col)


def draw_block(img, t, b):
    t0, t1, col, items = b
    vis = [(ti, txt, sz, c, st) for ti, txt, sz, c, st in items if t >= ti - 0.02]
    if not vis: return
    ims = [(ti, item_img(t, txt, sz, c), st, txt) for ti, txt, sz, c, st in vis]
    total = sum(im.height - 70 for _, im, _, _ in ims)
    y = 1010 - total / 2
    out = eio(k(t, t1 - 0.14, 0.14)) if t1 < 99 else 0
    for ti, im, st, txt in ims:
        h = im.height - 70
        cy = y + h / 2
        p = k(t, ti, 0.22)
        x, sc, a, rot = 540, 1.0, 1.0, 0
        if st == 'slam':
            q = eback(p, 2.2); sc = 1.9 - 0.9 * min(1, q) if p < 1 else 1.0; a = min(1, p * 3)
        elif st == 'left':
            x = 540 - 1100 * (1 - eo(p)); a = min(1, p * 2)
        elif st == 'right':
            x = 540 + 1100 * (1 - eo(p)); a = min(1, p * 2)
        if txt == '#BIP' and t >= BIP_T:
            x += math.sin(t * 70) * 16; rot = math.sin(t * 50) * 4
        sc *= 1 + 0.8 * out
        paste(img, im, x, cy + (cy - 960) * 0.6 * out, sc, a * (1 - out), rot)
        y += h


def render(t):
    cur = [b for b in BLOCKS if b[0] <= t < b[1]]
    col = cur[0][2] if cur else GREEN
    img = stage2(t, col, 0.55)
    # backdrops
    if 2.8 <= t < 4.32:
        place_product(img, BER, 540, 1820, 1.0, 0.22 * eo(k(t, 2.8, 0.3)) * (1 - k(t, 4.2, 0.12)))
    if 7.76 <= t < 8.85:
        win = window(CLIP, 1.2 + (t - 7.76), 1000, 1700, WHITE)
        paste(img, win, 540, 960, 1.02, 0.3 * eo(k(t, 7.76, 0.2)) * (1 - k(t, 8.72, 0.12)))
    for b in cur:
        draw_block(img, t, b)
    if BIP_T <= t < BIP_T + BIP_D:
        rng = np.random.default_rng(int(t * 40))
        arr = np.array(img)
        for _ in range(6):
            y = int(rng.integers(0, H - 60)); h = int(rng.integers(10, 60)); s = int(rng.integers(-80, 80))
            arr[y:y + h] = np.roll(arr[y:y + h], s, axis=1)
        img = Image.fromarray(arr)
        flash(img, 0.18, RED)
    if t >= 11.6:
        p = eo(k(t, 11.6, 0.3))
        if t < 12.0: paste(img, bip_pill(300), 540, 1010, 1 + 0.6 * p, 1 - p)
        w1 = word('DISCORD', 230, GREEN); w2 = word('EN BIO', 200, WHITE)
        q = eback(k(t, 12.0, 0.3), 2.0)
        if t >= 12.0:
            paste(img, w1, 540, 600, 1.6 - 0.6 * min(1, q), min(1, q * 2))
            pop_in(img, w2, t, 12.7, 540, 800, s=2.0)
        cta(img, t, 12.1, GREEN, y=1560)
    flashes(img, t, [0.8, 1.76, 3.32, 5.04, 6.8, 7.76, BIP_T], WHITE, 0.22)
    cues = [0.08, 0.8, 1.76, 3.32, 5.04, 6.8, 7.76, 9.12, BIP_T, 12.0]
    return finish(zoom(img, punch(t, cues, 0.04)), t)


def sfx():
    return light_sfx(DUR, impacts=[0.08, 0.8, 3.32, 5.04, 6.8, 7.76, 12.0],
                     whooshes=[1.2, 2.8, 4.32, 8.85], ticks=[3.4 + 0.07 * i for i in range(9)],
                     bleeps=[(BIP_T, BIP_D)])


if __name__ == '__main__':
    run('lettre', render, sfx, VO, DUR)
