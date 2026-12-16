"""Video 60 (~14.5 s, music only): 'ARRÊTE DE PAYER TES NIKE PLEIN POT.' The Berlin jacket hangs under a shaking
'250 € SUR VINTED' tag, PLEIN POT stamp, then a beat-locked rapid fire: six pieces drop in with their Vinted
price, each gets struck through and slammed with ÷3 on the next beat. Authentique / déstockage, Discord en bio."""
import math, os
from PIL import Image
from dark import stage2, glow_num, pointer, headline, stamp, place_product, RED, WHITE
from division import INK, eo, eback, k, paste, pill
from b3common import mixer, whoosh, impact, pop, tick, finish
from b3common import run, SCR
from beat import (music, riser, seq, beat_punch, zoom, flash, strike, product, PRODS, run_music, BEAT)

GREEN = (90, 255, 150)
DUR = 13.6
VO = os.path.join(SCR, 'dl_vo19', 'pleinpot.mp3')
HERO = product('BERLIN', 820, RED)
FIRE = ['POUMON', 'TOKYO', 'AEROSWIFT', 'UA', 'DIVISION']
PRICE = {n: p for n, p, _ in PRODS}
FIRE_IMG = {n: product(n, 720, RED) for n in FIRE}
ROW = {n: product(n, 300, GREEN) for n, _, _ in PRODS}
T_FIRE = 4.5
TAGS = {n: pill(f'{PRICE[n]} € SUR VINTED', 58, RED, WHITE) for n in FIRE + ['BERLIN']}
DIV3 = glow_num('÷3', 230, GREEN)
P_AUTH = pill('AUTHENTIQUE', 50, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 50, WHITE, INK, check=True)
P_BIO = pill('DISCORD EN BIO', 62, GREEN, INK)
ST_PP = stamp('PLEIN POT', 110, RED)

WORDS = [(0.08, 'ARRÊTE'), (0.48, 'DE'), (0.6, 'PAYER'), (0.88, 'TES'), (1.04, 'NIKE'), (1.28, 'PLEIN'), (1.52, 'POT !'),
         (2.48, 'MÊME'), (2.72, 'PIÈCE...'), (3.36, 'TROIS'), (3.52, 'FOIS'), (3.72, 'MOINS'), (4.0, 'CHER.'),
         (4.56, 'LES'), (4.68, 'GROS'), (4.88, 'FLOCOS,'), (5.4, 'EUX,'), (5.8, 'PAIENT'), (6.0, 'CES'), (6.16, 'PRIX-LÀ'),
         (6.48, 'SUR'), (6.613, 'VINTED.'), (7.32, 'CHEZ'), (7.44, 'MON'), (7.6, 'FOURNISSEUR :'), (8.48, 'DIVISÉ'),
         (8.88, 'PAR'), (9.04, 'TROIS.'), (9.64, 'AUTHENTIQUE,'), (10.36, 'EN'), (10.48, 'DÉSTOCKAGE.'),
         (11.4, 'LE'), (11.52, 'DISCORD'), (11.92, 'EST'), (12.04, 'EN'), (12.16, 'BIO.')]
BREAKS = [0.08, 2.48, 4.56, 7.32, 9.64, 11.4]
AC = {'PLEIN': RED, 'POT !': RED, 'TROIS': GREEN, 'FOIS': GREEN, 'TROIS.': GREEN, 'DIVISÉ': GREEN, 'PAR': GREEN, 'FLOCOS,': RED, 'VINTED.': RED, 'MOINS': GREEN, 'CHER.': GREEN, 'FLOCOS': RED, 'ÇA...': RED,
      '÷3': GREEN, 'AUTHENTIQUE.': GREEN, 'DÉSTOCKAGE.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}


def tag_block(img, t, t0, name, y=1560, strike_at=None):
    p = eback(k(t, t0, 0.3), 1.6)
    if p <= 0: return
    tg = TAGS[name]
    shake = 0
    if strike_at is None or t < strike_at:
        shake = 6 * math.sin(t * 60) * max(0, 1 - (t - t0) * 2)
    paste(img, tg, 540 + shake, y, p, min(1, p))
    if strike_at is not None and t >= strike_at:
        strike(img, 540, y, tg.width * 1.05, eo(k(t, strike_at, 0.15)), WHITE, 14)
        q = eback(k(t, strike_at + 0.05, 0.3), 2.2)
        paste(img, DIV3, 860, y - 190, q, min(1, q * 2), rot=-10)


def render(t):
    greenish = 2.48 <= t < 4.5 or t >= 7.32
    img = stage2(t, GREEN if greenish else RED, 0.75)
    # hook: Berlin hero + shaking Vinted tag + PLEIN POT stamp, then ÷3
    if t < 4.5:
        e = eback(k(t, 0.0, 0.35), 1.3)
        place_product(img, HERO, 540, 1430, 0.9 + 0.1 * e, min(1, 0.4 + e))
        tag_block(img, t, 0.1, 'BERLIN', strike_at=2.5)
        if 1.28 <= t < 2.5:
            q = eback(k(t, 1.28, 0.25), 2.4)
            paste(img, ST_PP, 540, 1000, 1.6 - 0.6 * q, min(1, q * 2), rot=-12)
    # rapid fire: one piece per 2 beats
    if T_FIRE <= t < T_FIRE + 5 * 2 * BEAT:
        i = int((t - T_FIRE) // (2 * BEAT)); t0 = T_FIRE + i * 2 * BEAT; n = FIRE[i]
        p = eo(k(t, t0, 0.22))
        place_product(img, FIRE_IMG[n], 540, 1400, 1.25 - 0.25 * p, min(1, p * 1.5))
        tag_block(img, t, t0 + 0.05, n, strike_at=t0 + BEAT)
        flash(img, 0.35 * (1 - k(t, t0, 0.12)))
    # proof row
    if 9.55 <= t < 11.4:
        for j, (n, _, _) in enumerate(PRODS):
            q = eback(k(t, 9.6 + j * 0.06, 0.35), 1.5)
            if q <= 0: continue
            x = 130 + j * 137; y = 1250 + (j % 2) * 60
            place_product(img, ROW[n], x, y, 0.78 * q, min(1, q))
        for t0, pl, y in ((9.64, P_AUTH, 1500), (10.48, P_DEST, 1610)):
            q = eback(k(t, t0, 0.3), 1.5)
            paste(img, pl, 540, y, q, min(1, q))
    # CTA
    if t >= 11.4:
        q = eback(k(t, 11.4, 0.4), 1.2)
        for j, n in enumerate(['POUMON', 'BERLIN', 'DIVISION']):
            place_product(img, ROW[n], 250 + j * 230, 1440, 1.05 * q, min(1, q))
        pointer(img, t, 11.52, GREEN)
        pb = eback(k(t, 11.52, 0.35), 1.5)
        paste(img, P_BIO, 540, 1640, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, AC)
    for c in (2.5, 7.32, 9.55, 11.4): flash(img, 0.5 * (1 - k(t, c, 0.15)) if t >= c else 0)
    z = beat_punch(t, 0.0, 0.02) + 0.06 * (1 - eo(k(t, 0, 0.5)))
    return finish(zoom(img, z), t)


def sfx():
    out, add = mixer(DUR)
    out += 0.55 * music(DUR, breaks=[(2.0, 2.5)], end=13.0)
    add(0.0, impact(), 0.8); add(0.0, whoosh(0.4, 1), 0.3)
    add(1.28, impact(), 0.5)
    add(1.5, riser(1.0), 0.2)
    add(2.5, impact(), 0.7)
    for i in range(5):
        t0 = T_FIRE + i * 2 * BEAT
        add(t0, whoosh(0.25, 10 + i), 0.2); add(t0 + BEAT, pop(), 0.25)
    add(9.55, whoosh(0.4, 30), 0.25); add(11.4, impact(), 0.45)
    for t0 in (9.64, 10.48): add(t0, tick(2400), 0.2)
    return out


if __name__ == '__main__':
    run('pleinpot', render, sfx, VO, DUR)
