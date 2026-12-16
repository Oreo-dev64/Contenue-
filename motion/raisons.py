"""Video 59 (~14.5 s, music only): '3 RAISONS DE PRENDRE MON FOURNISSEUR.' A giant glowing 3 punches in, then
each reason opens with its number slamming on the beat: 1 authentique (real customer snap, caption ringed),
2 déstockage (supplier warehouse footage, slow push), 3 trois fois moins cher (Division top, Vinted tag struck, ÷3).
Checklist recap + Discord en bio."""
import os
from PIL import Image, ImageDraw, ImageFilter
from dark import stage2, glow_num, pointer, headline, place_product, RED, WHITE
from division import INK, eo, eio, eback, k, paste, pill, rounded, draw_ring_box
from b3common import SRC, Clip, grade, phone_card, mixer, whoosh, impact, pop, tick, finish
from b3common import run, SCR
from beat import music, riser, seq, beat_punch, zoom, flash, strike, product, run_music

GOLD = (255, 200, 70)
DUR = 13.6
VO = os.path.join(SCR, 'dl_vo19', 'raisons.mp3')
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
SEC = [2.64, 5.72, 8.88]

WORDS = [(0.08, 'TROIS'), (0.32, 'RAISONS'), (0.72, 'DE'), (0.88, 'PRENDRE'), (1.2, 'MON'), (1.4, 'FOURNISSEUR !'),
         (2.64, '1.'), (3.28, 'AUTHENTIQUE.'), (4.08, 'LES'), (4.32, 'CLIENTS'), (4.52, 'LE'), (4.64, 'DISENT'),
         (4.907, 'EUX-MÊMES.'), (5.72, '2.'), (6.347, 'EN'), (6.44, 'DÉSTOCKAGE...'), (7.36, 'DES'), (7.6, 'CARTONS'),
         (8.08, 'ENTIERS.'), (8.88, '3.'), (9.547, 'TROIS'), (9.76, 'FOIS'), (9.92, 'MOINS'), (10.16, 'CHER'),
         (10.32, 'QUE'), (10.48, 'SUR'), (10.6, 'VINTED.'), (11.4, 'LE'), (11.52, 'DISCORD'), (12.0, 'EST'),
         (12.12, 'EN'), (12.28, 'BIO.')]
BREAKS = [0.08, 2.64, 4.08, 5.72, 7.36, 8.88, 11.4]
AC = {'TROIS': GOLD, 'RAISONS': GOLD, 'FOURNISSEUR !': GOLD, 'DÉSTOCKAGE...': GOLD, 'CHER': GOLD, '1.': GOLD, '2.': GOLD, '3.': GOLD, 'AUTHENTIQUE.': GOLD,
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
    if t < 2.64:
        p = eback(k(t, 0.0, 0.4), 1.2); out = eio(k(t, 2.4, 0.25))
        paste(img, NUM['3'], 540, 1100, (1.25 - 0.25 * p) * (1 + 0.6 * out), min(1, 0.5 + p) * (1 - out))
    # 1. authentique
    big_number(img, t, SEC[0], '1')
    if SEC[0] + 0.35 <= t < SEC[1]:
        p = eback(k(t, SEC[0] + 0.35, 0.4), 1.2); out = eio(k(t, SEC[1] - 0.2, 0.2))
        sc = (0.72 + 0.04 * (t - SEC[0])) * (0.85 + 0.15 * p)
        cy = 1170
        paste(img, SNAP, 540, cy, sc, min(1, p) * (1 - out))
        if t >= 4.08 and out == 0:
            s = CW / 1080 * sc
            ox = 540 - SNAP.width * sc / 2 + 90 * sc; oy = cy - SNAP.height * sc / 2 + 90 * sc
            draw_ring_box(img, t, ox + 60 * s, oy + 1180 * s, ox + 1020 * s, oy + 1380 * s, t0=4.08, col=GOLD)
        q = eback(k(t, 3.3, 0.3), 1.5)
        paste(img, P_AV, 540, 1790, q, min(1, q) * (1 - out))
    # 2. destockage
    big_number(img, t, SEC[1], '2')
    if SEC[1] + 0.35 <= t < SEC[2]:
        p = eback(k(t, SEC[1] + 0.35, 0.4), 1.0); out = eio(k(t, SEC[2] - 0.2, 0.2))
        window(img, t, 0.2 + (t - SEC[1]), min(1, p * 1.5) * (1 - out), (0.85 + 0.15 * p))
    # 3. ÷3
    big_number(img, t, SEC[2], '3')
    if SEC[2] + 0.35 <= t < 11.4:
        p = eback(k(t, SEC[2] + 0.35, 0.4), 1.2); out = eio(k(t, 11.2, 0.2))
        place_product(img, DIV, 540, 1440, (0.9 + 0.1 * p) * (1 - 0.1 * out), min(1, p) * (1 - out))
        if t >= 9.3 and out < 1:
            q = eback(k(t, 9.3, 0.3), 1.6)
            paste(img, TAG, 540, 1600, q, min(1, q) * (1 - out))
            if t >= 9.95:
                strike(img, 540, 1600, TAG.width * 1.05, eo(k(t, 9.95, 0.15)), WHITE, 14)
                r = eback(k(t, 10.0, 0.3), 2.2)
                paste(img, DIV3, 850, 1400, r, min(1, r * 2) * (1 - out), rot=-10)
    # recap + CTA
    if t >= 11.4:
        for i, c in enumerate(CHECKS):
            q = eback(k(t, 11.45 + i * 0.25, 0.35), 1.6)
            paste(img, c, 470, 900 + i * 170, q, min(1, q))
        pointer(img, t, 11.52, GOLD)
        pb = eback(k(t, 11.6, 0.35), 1.5)
        paste(img, P_BIO, 540, 1560, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, AC)
    for c in SEC + [11.4]:
        if t >= c: flash(img, 0.45 * (1 - k(t, c, 0.14)), GOLD)
    z = beat_punch(t, 0.0, 0.02) + 0.06 * (1 - eo(k(t, 0, 0.5)))
    return finish(zoom(img, z), t)


def sfx():
    out, add = mixer(DUR)
    out += 0.55 * music(DUR, breaks=[(2.0, 2.5)], end=13.0)
    add(0.0, impact(), 0.8); add(0.0, whoosh(0.4, 2), 0.3)
    add(1.5, riser(1.0), 0.2)
    for c in SEC: add(c, impact(), 0.6); add(c - 0.2, whoosh(0.3, int(c * 10)), 0.2)
    add(4.08, tick(2000), 0.18); add(9.95, pop(), 0.3)
    for i in range(3): add(11.45 + i * 0.25, tick(2400), 0.2)
    add(11.4, whoosh(0.4, 40), 0.25)
    return out


if __name__ == '__main__':
    run('raisons', render, sfx, VO, DUR)
