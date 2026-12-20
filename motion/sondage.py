"""Video 88 (~10.2 s): 'TON PANTALON RUNNING, TU LE PAYES COMBIEN ?' A two-option poll card under the Aeroswift
pants: VINTED 70 € (red) vs MON FOURNISSEUR −30 € (green). 'Le même, authentique' pill, then on 'le choix est vite
fait' a finger taps the green option (check, the other greys out and is struck). No percentages. CTA."""
from kit24 import *

NAME = 'sondage'
DUR = 10.2
WS = words(NAME)
T_POLL = at(WS, 'SUR')
T_70 = at(WS, '70')
T_B = at(WS, 'CHEZ')
T_30 = at(WS, '30 €')
T_SAME = at(WS, 'LE', 6.0)
T_AUTH = at(WS, 'AUTHENTIQUE.')
T_CHOIX = at(WS, 'LE', 7.5)
T_TAP = at(WS, 'CHOIX') + 0.35
T_CTA = at(WS, 'DISCORD') - 0.1
HL = [(a, w) for a, w in WS if a < T_POLL or a >= T_SAME]
BREAKS = [0.0, T_POLL, T_SAME, T_CHOIX, T_CTA]
ACC = {'COMBIEN ?': GOLD, 'AUTHENTIQUE.': GREEN, 'MÊME,': GREEN, 'VITE': GREEN, 'FAIT.': GREEN,
       'DISCORD': GREEN, 'BIO.': GREEN}

CARD_Y = 1250
OPT_W, OPT_H = 880, 150
OPT_Y = [CARD_Y - 10, CARD_Y + 180]
PROD_Y = 800


@functools.lru_cache(None)
def pants(green):
    return flat('aero', 540, GREEN if green else (200, 200, 215), 0.45 if green else 0.25)


@functools.lru_cache(None)
def option(i, state):
    """state: 0 idle, 1 chosen, 2 rejected."""
    label = ['VINTED', 'MON FOURNISSEUR'][i]
    price = ['70 €', '−30 €'][i]
    pcol = [RED, GREEN][i]
    im = Image.new('RGBA', (OPT_W, OPT_H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fill = {0: (30, 30, 38, 245), 1: (20, 60, 36, 250), 2: (26, 26, 30, 200)}[state]
    out = {0: (255, 255, 255, 50), 1: GREEN + (255,), 2: (255, 255, 255, 25)}[state]
    d.rounded_rectangle([0, 0, OPT_W - 1, OPT_H - 1], 40, fill=fill, outline=out, width=5 if state == 1 else 3)
    # radio dot
    cx, cy = 80, OPT_H / 2
    d.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], outline=(GREEN if state == 1 else (140, 140, 150)) + (255,), width=6)
    if state == 1:
        d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=GREEN + (255,))
    tc = (110, 110, 118) if state == 2 else WHITE
    d.text((140, cy), label, font=font(46, 'InterDisplay-Black'), fill=tc, anchor='lm')
    tag = pill(price, 52, (70, 70, 78) if state == 2 else pcol, WHITE if i == 0 or state == 2 else INK)
    im.alpha_composite(tag, (OPT_W - tag.width - 22, int((OPT_H - tag.height) / 2)))
    return im


@functools.lru_cache(None)
def label_only(i):
    """Option before its price is said (price pill hidden)."""
    im = Image.new('RGBA', (OPT_W, OPT_H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, OPT_W - 1, OPT_H - 1], 40, fill=(30, 30, 38, 245), outline=(255, 255, 255, 50), width=3)
    cx, cy = 80, OPT_H / 2
    d.ellipse([cx - 28, cy - 28, cx + 28, cy + 28], outline=(140, 140, 150, 255), width=6)
    d.text((140, cy), ['VINTED', 'MON FOURNISSEUR'][i], font=font(50, 'InterDisplay-Black'), fill=WHITE, anchor='lm')
    d.text((OPT_W - 40, cy), '?', font=font(60, 'InterDisplay-Black'), fill=(120, 120, 130), anchor='rm')
    return im


P_Q = pill('TU PAYES COMBIEN ?', 44, WHITE, INK)
P_AUTH = pill('LE MÊME · AUTHENTIQUE', 50, GREEN, INK, check=True)


def finger(img, t):
    """Touch indicator travelling to option B, then tapping with a ripple."""
    if t < T_TAP - 0.55: return
    p = eio(k(t, T_TAP - 0.55, 0.5))
    x0, y0 = 900, 1800
    x1, y1 = 620, OPT_Y[1]
    x, y = x0 + (x1 - x0) * p, y0 + (y1 - y0) * p
    press = 1 - 0.25 * math.sin(math.pi * k(t, T_TAP - 0.05, 0.2))
    a = 1 - eio(k(t, T_TAP + 0.6, 0.3))
    if a <= 0: return
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    r = 46 * press
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(200 * a)), outline=(255, 255, 255, int(255 * a)), width=4)
    if t >= T_TAP:
        q = k(t, T_TAP, 0.5)
        rr = 50 + 140 * eo(q)
        d.ellipse([x - rr, y - rr, x + rr, y + rr], outline=GREEN + (int(255 * (1 - q) * a),), width=8)
    glow_layer(img, lay, 10)


def render(t):
    chosen = t >= T_TAP
    img = stage2(t, GREEN if chosen else ((90, 30, 34) if t >= T_70 and t < T_B else (60, 60, 72)), 0.6)
    # product
    q = eo(k(t, 0.05, 0.4))
    paste(img, pants(t >= T_AUTH), 540, PROD_Y + 20 * math.sin(t * 1.6) + 80 * (1 - q), 0.94 + 0.06 * q, q)
    pop_in(img, P_AUTH, t, T_AUTH - 0.05, 540, CARD_Y - 140, rot=-2, s=1.8, t_out=T_CTA - 0.2)
    # poll card
    if t >= T_POLL - 0.1:
        pop_in(img, P_Q, t, T_POLL - 0.1, 540, CARD_Y - 140, s=1.6, t_out=T_AUTH - 0.25)
        for i, (t_in, t_price) in enumerate(((T_POLL, T_70), (T_B, T_30))):
            if t < t_in: continue
            pq = eo(k(t, t_in, 0.35))
            if t < t_price:
                im = label_only(i)
            else:
                st = 0 if not chosen else (1 if i == 1 else 2)
                im = option(i, st)
            sc = 1.0
            if t_price <= t < t_price + 0.3: sc += 0.05 * math.sin(math.pi * k(t, t_price, 0.3))
            if i == 1 and chosen: sc += 0.06 * math.sin(math.pi * k(t, T_TAP, 0.3))
            out = eio(k(t, T_CTA - 0.2, 0.3))
            paste(img, im, 540 + 300 * (1 - pq) * (1 if i else -1), OPT_Y[i] + 160 * out, sc, pq * (1 - out))
            if i == 0 and chosen and out < 1:
                strike(img, 540, OPT_Y[0], 820, k(t, T_TAP + 0.1, 0.25), RED, 9)
    finger(img, t)
    if chosen: flash(img, 0.25 * (1 - k(t, T_TAP, 0.18)), GREEN)
    headline(img, t, HL, BREAKS, ACC, y_top=300)
    cta(img, t, T_CTA, GREEN, y=1640)
    cues = [T_70, T_30, T_AUTH, T_TAP, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.025)), t)


def sfx():
    return light_sfx(DUR, impacts=[T_TAP], whooshes=[T_POLL, T_B, T_CTA], ticks=[T_70, T_30], pops=[T_AUTH])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)
