"""Video 59 (~14.5 s, music only): '3 RAISONS DE PRENDRE MON FOURNISSEUR.' A giant glowing 3 punches in, then
each reason opens with its number slamming on the beat: 1 authentique (real customer snap, caption ringed),
2 déstockage (supplier warehouse footage, slow push), 3 trois fois moins cher (Division top, Vinted tag struck, ÷3).
Checklist recap + Discord en bio."""
import os
from PIL import Image, ImageDraw, ImageFilter
from dark import stage2, glow_num, pointer, headline, place_product, RED, WHITE
from division import INK, eo, eio, eback, k, paste, pill, rounded, draw_ring_box
from b3common import SRC, Clip, grade, phone_card, mixer, whoosh, impact, pop, tick, finish
from beat import music, riser, seq, beat_punch, zoom, flash, strike, product, run_music

GOLD = (255, 200, 70)
DUR = 14.5
CLIP = Clip('v4.mp4')
CW = 760
SNAP = phone_card(Image.open(os.path.join(SRC, 'r8396.jpg')).convert('RGB'), CW, glow_col=GOLD, glow=0.4)
NUM = {n: glow_num(n, 520, GOLD) for n in '123'}
DIV = product('DIVISION', 760, RED)
TAG = pill('160 € SUR VINTED', 60, RED, WHITE)
DIV3 = glow_num('÷3', 230, GOLD)
P_AV = pill('AVIS CLIENT RÉEL', 46, WHITE, INK)
P_BIO = pill('DISCORD EN BIO', 62, GOLD, INK)
CHECKS = [pill(s, 58, GOLD, INK, check=True) for s in ('AUTHENTIQUE', 'DÉSTOCKAGE', '3X MOINS CHER')]
SEC = [2.0, 5.0, 8.0]

WORDS, BREAKS = seq([(-0.2, '3 RAISONS DE PRENDRE MON FOURNISSEUR.'), (2.25, '1. AUTHENTIQUE.'),
                     (3.5, 'LES CLIENTS LE DISENT EUX-MÊMES.'), (5.25, '2. EN DÉSTOCKAGE.'),
                     (6.5, 'DES CARTONS ENTIERS.'), (8.25, '3. TROIS FOIS MOINS CHER.'), (9.5, 'QUE SUR VINTED.'),
                     (11.0, 'LE DISCORD EST EN BIO.')], gap=0.09)
AC = {'3': GOLD, 'RAISONS': GOLD, 'FOURNISSEUR.': GOLD, '1.': GOLD, '2.': GOLD, '3.': GOLD, 'AUTHENTIQUE.': GOLD,
      'EUX-MÊMES.': GOLD, 'DÉSTOCKAGE.': GOLD, 'ENTIERS.': GOLD, 'TROIS': GOLD, 'FOIS': GOLD, 'MOINS': GOLD, 'CHER.': GOLD,
      'VINTED.': RED, 'DISCORD': GOLD, 'BIO.': GOLD}


def big_number(img, t, t0, n):
    if not (t0 <= t < t0 + 0.6): return
    p = eo(k(t, t0, 0.18)); out = eio(k(t, t0 + 0.35, 0.25))
    paste(img, NUM[n], 540, 1100, (1.8 - 0.8 * p) * (1 + 0.4 * out), p * (1 - out))


def window(img, t, s, a, sc):
    w, h = 940, 1120
    fr = grade(CLIP.at(s), 0.92, 1.08)
    z = 1.0 + 0.05 * s
    cw, ch = 720 / z, 720 * h / w / z
    fr = fr.crop((360 - cw / 2, 640 - ch / 2, 360 + cw / 2, 640 + ch / 2)).resize((w, h), Image.BICUBIC)
    win = rounded(fr.convert('RGBA'), 44)
    pad = 60
    out = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    d.rounded_rectangle([pad - 5, pad - 5, pad + w + 5, pad + h + 5], 48, outline=GOLD + (255,), width=6)
    out = Image.alpha_composite(out.filter(ImageFilter.GaussianBlur(22)), out)
    out.alpha_composite(win, (pad, pad))
    paste(img, out, 540, 1150, sc, a)


def render(t):
    img = stage2(t, GOLD, 0.7)
    # hook: giant 3
    if t < 2.0:
        p = eback(k(t, 0.0, 0.4), 1.2); out = eio(k(t, 1.75, 0.25))
        paste(img, NUM['3'], 540, 1100, (1.25 - 0.25 * p) * (1 + 0.6 * out), min(1, 0.5 + p) * (1 - out))
    # 1. authentique
    big_number(img, t, SEC[0], '1')
    if SEC[0] + 0.35 <= t < 5.0:
        p = eback(k(t, SEC[0] + 0.35, 0.4), 1.2); out = eio(k(t, 4.8, 0.2))
        sc = (0.72 + 0.04 * (t - SEC[0])) * (0.85 + 0.15 * p)
        cy = 1170
        paste(img, SNAP, 540, cy, sc, min(1, p) * (1 - out))
        if t >= 3.2 and out == 0:
            s = CW / 1080 * sc
            ox = 540 - SNAP.width * sc / 2 + 90 * sc; oy = cy - SNAP.height * sc / 2 + 90 * sc
            draw_ring_box(img, t, ox + 60 * s, oy + 1180 * s, ox + 1020 * s, oy + 1380 * s, t0=3.2, col=GOLD)
        q = eback(k(t, 2.6, 0.3), 1.5)
        paste(img, P_AV, 540, 1790, q, min(1, q) * (1 - out))
    # 2. destockage
    big_number(img, t, SEC[1], '2')
    if SEC[1] + 0.35 <= t < 8.0:
        p = eback(k(t, SEC[1] + 0.35, 0.4), 1.0); out = eio(k(t, 7.8, 0.2))
        window(img, t, 0.2 + (t - SEC[1]), min(1, p * 1.5) * (1 - out), (0.85 + 0.15 * p))
    # 3. ÷3
    big_number(img, t, SEC[2], '3')
    if SEC[2] + 0.35 <= t < 11.0:
        p = eback(k(t, SEC[2] + 0.35, 0.4), 1.2); out = eio(k(t, 10.8, 0.2))
        place_product(img, DIV, 540, 1440, (0.9 + 0.1 * p) * (1 - 0.1 * out), min(1, p) * (1 - out))
        if t >= 8.7 and out < 1:
            q = eback(k(t, 8.7, 0.3), 1.6)
            paste(img, TAG, 540, 1600, q, min(1, q) * (1 - out))
            if t >= 9.5:
                strike(img, 540, 1600, TAG.width * 1.05, eo(k(t, 9.5, 0.15)), WHITE, 14)
                r = eback(k(t, 9.55, 0.3), 2.2)
                paste(img, DIV3, 850, 1400, r, min(1, r * 2) * (1 - out), rot=-10)
    # recap + CTA
    if t >= 11.0:
        for i, c in enumerate(CHECKS):
            q = eback(k(t, 11.05 + i * 0.25, 0.35), 1.6)
            paste(img, c, 470, 900 + i * 170, q, min(1, q))
        pointer(img, t, 12.0, GOLD)
        pb = eback(k(t, 12.2, 0.35), 1.5)
        paste(img, P_BIO, 540, 1560, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, AC)
    for c in SEC + [11.0]:
        if t >= c: flash(img, 0.45 * (1 - k(t, c, 0.14)), GOLD)
    z = beat_punch(t, 0.0, 0.02) + 0.06 * (1 - eo(k(t, 0, 0.5)))
    return finish(zoom(img, z), t)


def sfx():
    out, add = mixer(DUR)
    out += music(DUR, breaks=[(1.5, 2.0)], end=14.0)
    add(0.0, impact(), 0.8); add(0.0, whoosh(0.4, 2), 0.3)
    add(1.0, riser(1.0), 0.25)
    for c in SEC: add(c, impact(), 0.7); add(c - 0.2, whoosh(0.3, int(c * 10)), 0.25)
    add(3.2, tick(2000), 0.2); add(9.5, pop(), 0.35)
    for i in range(3): add(11.05 + i * 0.25, tick(2400), 0.25)
    add(11.0, whoosh(0.4, 40), 0.3)
    return out


if __name__ == '__main__':
    run_music('raisons', render, sfx, DUR)
