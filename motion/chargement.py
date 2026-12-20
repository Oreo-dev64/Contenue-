"""Video 87 (~9.6 s): 'CHARGEMENT DE TON FIT RUNNING.' A loading screen: two skeleton placeholders shimmer, then
the Running Division top (LE HAUT) and pants (LE BAS) load in with a scanline, the reflective details sparkle,
a % counter and progress bar fill to 100 % on 'cent pour cent authentique', turn green, 'ton fit est prêt', CTA."""
from kit24 import *

NAME = 'chargement'
DUR = 9.6
WS0 = words(NAME)
T_HAUT = at(WS0, 'HAUT.')
T_BAS = at(WS0, 'BAS.')
T_DET = at(WS0, 'DÉTAILS')
T_100 = at(WS0, 'CENT')
T_PRET = at(WS0, 'TON', 6.0)
T_CTA = at(WS0, 'DISCORD') - 0.1
# 'CENT POUR CENT' shown as '100 %'
WS = [(a, w) for a, w in WS0 if not (T_100 <= a < T_100 + 0.6)] + [(T_100, '100 %')]
WS.sort()
BREAKS = [0.0, at(WS, 'LE'), at(WS, 'LE', 2.5), at(WS, 'LES'), T_100, T_PRET, T_CTA - 0.06]
ACC = {'RUNNING.': GREEN, 'HAUT.': GREEN, 'BAS.': GREEN, 'RÉFLÉCHISSANTS.': GREEN, '100 %': GREEN,
       'AUTHENTIQUE.': GREEN, 'PRÊT.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}

# slots: (key, cx, cy, box w, box h, product height)
SLOTS = [('rd_top', 300, 930, 440, 620, 500), ('rd_pants', 780, 930, 440, 820, 760)]
T_LOAD = [T_HAUT - 0.1, T_BAS - 0.1]
BAR_Y, BAR_W, BAR_H = 1520, 820, 34
KEYS = [(0.25, 0), (T_HAUT, 22), (T_BAS + 0.3, 58), (T_DET + 0.6, 81), (T_100 - 0.1, 93), (T_100 + 0.55, 100)]


def pct(t):
    if t <= KEYS[0][0]: return 0.0
    for (a, va), (b, vb) in zip(KEYS, KEYS[1:]):
        if t < b: return va + (vb - va) * eio((t - a) / (b - a))
    return 100.0


@functools.lru_cache(None)
def item(i, green):
    key, _, _, _, _, h = SLOTS[i]
    return flat(key, h, GREEN if green else (200, 200, 210), 0.5 if green else 0.25)


@functools.lru_cache(None)
def sparkle_pts(i):
    im = item(i, False)
    a = np.array(im.getchannel('A'))
    ys, xs = np.nonzero(a > 200)
    rng = np.random.default_rng(7 + i)
    idx = rng.choice(len(xs), 6, replace=False)
    return [(xs[j] - im.width / 2, ys[j] - im.height / 2) for j in idx]


def reveal(im, p):
    """Top-down reveal with a bright scanline at the edge."""
    if p >= 1: return im, None
    out = im.copy()
    y = int(im.height * p)
    a = np.array(out.getchannel('A')); a[y:] = 0
    out.putalpha(Image.fromarray(a))
    return out, y


def skeleton(img, t, i, a):
    _, cx, cy, w, h, _ = SLOTS[i]
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 36, fill=(30, 30, 38, 255), outline=(255, 255, 255, 30), width=3)
    # shimmer band
    band = Image.new('L', (w, h), 0); bd = ImageDraw.Draw(band)
    x = ((t * 0.9 + i * 0.35) % 1.4 - 0.2) * w * 1.6 - 0.3 * w
    for j in range(40):
        bd.line([(x + j * 4 - h * 0.4, h), (x + j * 4 + h * 0.4, 0)], fill=int(45 * math.sin(j / 40 * math.pi)), width=5)
    m = lay.getchannel('A')
    wh = Image.new('RGBA', (w, h), (255, 255, 255, 255)); wh.putalpha(ImageChops.multiply(band, m))
    lay.alpha_composite(wh)
    paste(img, lay, cx, cy, 1, a)


def counter(img, t):
    v = pct(t)
    done = t >= T_100 + 0.55
    col = GREEN if done else WHITE
    a = eo(k(t, 0.15, 0.3)) * (1 - eio(k(t, T_CTA - 0.3, 0.3)))
    if a <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    x0 = 540 - BAR_W / 2
    d.rounded_rectangle([x0, BAR_Y, x0 + BAR_W, BAR_Y + BAR_H], BAR_H / 2, fill=(40, 40, 48, 255))
    fw = max(BAR_H, BAR_W * v / 100)
    d.rounded_rectangle([x0, BAR_Y, x0 + fw, BAR_Y + BAR_H], BAR_H / 2, fill=(GREEN if done or v > 0 else WHITE) + (255,))
    num = f'{int(round(v))} %'
    d.text((x0, BAR_Y - 30), num, font=font(110, 'InterDisplay-Black'), fill=col, anchor='ls')
    lab = 'AUTHENTIQUE ✓' if done else 'CHARGEMENT…'
    d.text((x0 + BAR_W, BAR_Y - 36), lab, font=font(44, 'InterDisplay-Bold'), fill=(GREEN if done else (150, 150, 160)),
           anchor='rs')
    lay.putalpha(lay.getchannel('A').point(lambda q: int(q * a)))
    glow_layer(img, lay, 14)


def sparkle(img, cx, cy, p, r=34):
    if p <= 0 or p >= 1: return
    s = math.sin(p * math.pi)
    lay = Image.new('RGBA', (int(r * 3), int(r * 3)), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    c = lay.width / 2; rr = r * s
    d.polygon([(c, c - rr), (c + rr * 0.18, c - rr * 0.18), (c + rr, c), (c + rr * 0.18, c + rr * 0.18),
               (c, c + rr), (c - rr * 0.18, c + rr * 0.18), (c - rr, c), (c - rr * 0.18, c - rr * 0.18)],
              fill=(255, 255, 255, 255))
    g = lay.filter(ImageFilter.GaussianBlur(6))
    img.alpha_composite(g, (int(cx - c), int(cy - c))); img.alpha_composite(lay, (int(cx - c), int(cy - c)))


def sheen(im, p):
    """Diagonal white band across the garment (alpha-masked)."""
    if p <= 0 or p >= 1: return im
    w, h = im.size
    band = Image.new('L', (w, h), 0); bd = ImageDraw.Draw(band)
    x = -0.4 * w + 1.8 * w * p
    for j in range(30):
        bd.line([(x + j * 5 - h * 0.3, h), (x + j * 5 + h * 0.3, 0)], fill=int(120 * math.sin(j / 30 * math.pi)), width=6)
    wh = Image.new('RGBA', (w, h), (255, 255, 255, 255)); wh.putalpha(ImageChops.multiply(band, im.getchannel('A')))
    out = im.copy(); out.alpha_composite(wh)
    return out


def render(t):
    green = t >= T_100 + 0.55
    img = stage2(t, GREEN if green else (70, 70, 85), 0.7 if green else 0.45)
    for i in range(2):
        key, cx, cy, w, h, ph = SLOTS[i]
        t0 = T_LOAD[i]
        sk_a = eo(k(t, 0.1 + 0.1 * i, 0.3)) * (1 - eio(k(t, t0 + 0.35, 0.3)))
        if sk_a > 0: skeleton(img, t, i, sk_a)
        if t >= t0:
            p = eo(k(t, t0, 0.55))
            im = item(i, green)
            im = sheen(im, k(t, T_DET + 0.1 * i, 0.7))
            im, y = reveal(im, p)
            paste(img, im, cx, cy, 1.0 + 0.04 * (1 - p), 1)
            if y is not None:
                lay = Image.new('RGBA', (w + 60, 14), (0, 0, 0, 0))
                ImageDraw.Draw(lay).rounded_rectangle([0, 3, w + 59, 10], 4, fill=GREEN + (255,))
                yy = cy - im.height / 2 + y
                paste(img, lay.filter(ImageFilter.GaussianBlur(4)), cx, yy, 1, 1)
                paste(img, lay, cx, yy, 1, 1)
            if t >= T_DET:
                for j, (dx, dy) in enumerate(sparkle_pts(i)):
                    sparkle(img, cx + dx, cy + dy, k(t, T_DET + 0.12 * j + 0.2 * i, 0.5))
    if t >= T_100 + 0.55:
        flash(img, 0.3 * (1 - k(t, T_100 + 0.55, 0.2)), GREEN)
    counter(img, t)
    if T_DET - 0.2 <= t < T_100 - 0.05:
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        headline(lay, t, WS, BREAKS, ACC, y_top=300)
        sm = lay.resize((int(W * 0.8), int(H * 0.8)), Image.LANCZOS)
        img.alpha_composite(sm, (int(540 * 0.2), int(300 * 0.2)))
    else:
        headline(img, t, WS, BREAKS, ACC, y_top=300)
    cta(img, t, T_CTA, GREEN, y=1560)
    cues = [T_HAUT, T_BAS, T_DET, T_100 + 0.55, T_PRET, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.025)), t)


def sfx():
    ticks = [0.3 + j * 0.5 for j in range(int((T_100 - 0.3) / 0.5))]
    return light_sfx(DUR, impacts=[T_100 + 0.55], whooshes=[T_HAUT - 0.1, T_BAS - 0.1, T_CTA],
                     ticks=ticks, pops=[T_DET, T_PRET])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)
