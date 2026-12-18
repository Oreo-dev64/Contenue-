"""Video 78 (~16.8 s): 'REGARDE CE QU'ON M'ENVOIE APRÈS LA LIVRAISON !' - the delivery photos fly in and land in a
messy pile; each quote ('Que du carré', 'Running carré, merci', 'Plav full authentique', 'Que du carré, le fourni')
lifts its photo to the front with the caption ringed in green and the quote set big above it. Then the photos
scroll as a two-row marquee under AUTHENTIQUE / DÉSTOCKAGE / 3X MOINS CHER, an empty 'TON AVIS ICI' card for
'le prochain avis, c'est le tien', Discord en bio."""
import random
from kit22 import *
from vo22 import AVIS

DUR = 16.8
VO = os.path.join(VO22, 'avis.mp3')
QUOTE_T = (2.4, 8.7)
WORDS = [(ts, w) for ts, w in AVIS if not (QUOTE_T[0] <= ts < QUOTE_T[1] or 10.6 <= ts < 14.0)]
BREAKS = [0.16, 2.4, 8.72, 10.6, 14.04, 15.56]
AC = {'LIVRAISON !': GREEN, "M'ENVOIE": GREEN, 'MÊME': GREEN, 'FOURNISSEUR,': GREEN, 'PROCHAIN': GREEN,
      'AVIS,': GREEN, 'TIEN.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}

QUOTES = [(2.462, '8391', ['« QUE DU', 'CARRÉ. »'], (0, 360, 1080, 590)),
          (3.52, '8395', ['« RUNNING CARRÉ,', 'MERCI. »'], (0, 1065, 1080, 1285)),
          (5.093, '8396', ['« PLAV FULL', 'AUTHENTIQUE. »'], (0, 1280, 1080, 1545)),
          (6.853, '8392', ['« QUE DU CARRÉ,', 'LE FOURNI. »'], (0, 1000, 1080, 1265))]
QIMG = {q[1]: [glow_text(l, 96, GREEN if j == len(q[2]) - 1 else WHITE) for j, l in enumerate(q[2])] for q in QUOTES}
HERO_W, HERO = 620, (540, 1150)

rnd = random.Random(7)
PILE = []  # (photo, x, y, rot, t_in, from_dx, from_dy)
for i, n in enumerate(PHOTOS):
    ang = rnd.uniform(0, 2 * math.pi)
    PILE.append((n, 540 + rnd.uniform(-170, 170), 1180 + rnd.uniform(-120, 120), rnd.uniform(-14, 14),
                 0.25 + 0.2 * i, math.cos(ang) * 1400, math.sin(ang) * 1600))
P_AUTH = pill('AUTHENTIQUE', 74, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 74, WHITE, INK, check=True)
P_3X = pill('3X MOINS CHER', 84, GREEN, INK)
T_VIN = glow_text('QUE SUR VINTED', 62, WHITE)


def card_pt(cx, cy, w, sc, x, y):
    s = w / 1080 * sc
    return cx + (x - 540) * s, cy + (y - 960) * s


def pile(img, t, dim):
    active = [q[1] for q in QUOTES if t >= q[0] - 0.05]
    for n, x, y, rot, t0, dx, dy in PILE:
        if n in active: continue
        p = eo(k(t, t0, 0.45))
        if p <= 0: continue
        paste(img, pcard(n, 520), x + dx * (1 - p), y + dy * (1 - p), 1.0, min(1, p * 2) * dim, rot + 40 * (1 - p))


def quotes(img, t):
    for i, (t0, n, lines, box) in enumerate(QUOTES):
        t1 = QUOTES[i + 1][0] if i + 1 < len(QUOTES) else 8.72
        if not (t0 - 0.05 <= t < t1 + 0.4): continue
        src = [pp for pp in PILE if pp[0] == n][0]
        p = eo(k(t, t0, 0.38))
        out = eio(k(t, t1, 0.4))
        cx = lerp(src[1], HERO[0], p) + (-900 if i % 2 == 0 else 900) * out
        cy = lerp(src[2], HERO[1], p) + 200 * out
        rot = src[3] * (1 - p) + (-12 if i % 2 == 0 else 12) * out
        sc = lerp(520 / HERO_W, 1.0, p)
        paste(img, pcard(n, HERO_W, GREEN, 0.5), cx, cy, sc, 1 - out, rot)
        if out < 0.05 and p > 0.6:
            x0, y0 = card_pt(cx, cy, HERO_W, sc, box[0], box[1]); x1, y1 = card_pt(cx, cy, HERO_W, sc, box[2], box[3])
            q = k(t, t0 + 0.3, 0.35)
            if q > 0:
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
                d.rounded_rectangle([x0 - 10, y0 - 8, x0 - 10 + (x1 - x0 + 20) * eo(q), y1 + 8], 18,
                                    outline=GREEN + (255,), width=8)
                g = lay.filter(ImageFilter.GaussianBlur(12)); img.alpha_composite(g); img.alpha_composite(g)
                img.alpha_composite(lay)
        for j, im in enumerate(QIMG[n]):
            qa = eback(k(t, t0 + 0.1 * j, 0.3), 1.8)
            if qa <= 0: continue
            paste(img, im, 540, 230 + j * 118, 1.25 - 0.25 * min(1, qa), min(1, qa * 2) * (1 - eio(k(t, t1 - 0.12, 0.12))))


def marquee(img, t):
    p = eo(k(t, 8.72, 0.45)) * (1 - eio(k(t, 13.95, 0.3)))
    if p <= 0: return
    dimk = eo(k(t, 10.6, 0.4))
    for row, (y, sp, off) in enumerate(((800, -170, 0), (1370, 170, 160))):
        for i in range(8):
            n = PHOTOS[(i + row * 3) % len(PHOTOS)]
            x = ((i * 330 + off + (t - 8.72) * sp) % (8 * 330)) - 330
            paste(img, pcard(n, 300), x, y + 300 * (1 - p) * (1 if row else -1), 1.0, p * (1 - 0.6 * dimk))
    for t0, im, y in ((10.72, P_AUTH, 900), (11.52, P_DEST, 1070), (12.32, P_3X, 1260)):
        pop_in(img, im, t, t0, 540, y, s=2.0, t_out=13.95)
    pop_in(img, T_VIN, t, 13.36, 540, 1400, s=1.6, t_out=13.95)


def placeholder(img, t):
    if t < 14.04: return
    p = eback(k(t, 14.04, 0.4), 1.5)
    mv = eio(k(t, 15.5, 0.4))
    w, h = 520, 924
    im = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i in range(0, 2 * (w + h), 44):  # dashed outline
        for a, b in ((i, i + 24),):
            def pt(s):
                if s < w: return (20 + s, 20)
                s -= w
                if s < h: return (20 + w, 20 + s)
                s -= h
                if s < w: return (20 + w - s, 20 + h)
                return (20, 20 + h - (s - w))
            d.line([pt(a), pt(min(b, 2 * (w + h) - 1))], fill=GREEN + (230,), width=7)
    f = font(66)
    d.text((20 + w / 2, 20 + h / 2 - 40), 'TON AVIS', font=f, fill=WHITE, anchor='mm')
    d.text((20 + w / 2, 20 + h / 2 + 40), 'ICI', font=f, fill=GREEN, anchor='mm')
    if int(t * 2.5) % 2 == 0:
        d.rectangle([20 + w / 2 + 70, 20 + h / 2 + 12, 20 + w / 2 + 80, 20 + h / 2 + 70], fill=GREEN + (255,))
    g = im.filter(ImageFilter.GaussianBlur(14)); out = Image.new('RGBA', im.size, (0, 0, 0, 0))
    out.alpha_composite(g); out.alpha_composite(im)
    paste(img, out, lerp(540, 470, mv), lerp(1130, 980, mv), min(1, p) * lerp(1.0, 0.72, mv), min(1, p * 2))


def render(t):
    img = stage2(t, GREEN, 0.7)
    if t < 8.9:
        pile(img, t, 0.5 if t >= 2.4 else 1.0)
        quotes(img, t)
    marquee(img, t)
    placeholder(img, t)
    headline(img, t, WORDS, BREAKS, AC, y_top=250)
    cta(img, t, 15.56, GREEN)
    flashes(img, t, [2.462, 3.52, 5.093, 6.853, 10.72, 12.32], WHITE, 0.16)
    cues = [0.16, 1.36, 2.462, 3.52, 5.093, 6.853, 8.72, 10.72, 11.52, 12.32, 14.04, 15.56]
    return finish(zoom(img, punch(t, cues, 0.03)), t)


def sfx():
    return light_sfx(DUR, impacts=[1.36, 12.32], whooshes=[0.25 + 0.2 * i for i in range(7)] + [2.462, 3.52, 5.093, 6.853, 8.72, 14.04],
                     pops=[10.72, 11.52, 15.64], ticks=[2.8, 3.86, 5.43, 7.19])


if __name__ == '__main__':
    run('avis_livraison', render, sfx, VO, DUR)
