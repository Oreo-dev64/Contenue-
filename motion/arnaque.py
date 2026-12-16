"""Video 61 (~14.5 s, music only): '« TON FOURNI, C'EST UNE ARNAQUE ? »' A glitching red ARNAQUE ? stamp, then the
answer on the beat: six real customer snaps stack up one per two beats, each stamped REÇU, the supplier's
warehouse footage, ARNAQUE ? struck out -> AUTHENTIQUE, Discord en bio."""
import os, math
from PIL import Image, ImageDraw, ImageFilter
from dark import stage2, glow_num, pointer, headline, stamp, RED, WHITE
from division import INK, eo, eio, eback, k, paste, pill, rounded
from b3common import SRC, Clip, grade, phone_card, mixer, whoosh, impact, pop, tick, finish
from b3common import run
from beat import music, riser, seq, beat_punch, zoom, flash, strike, run_music, BEAT, SCR

GREEN = (90, 255, 150)
DUR = 12.8
VO = os.path.join(SCR, 'dl_vo19', 'arnaque.mp3')
CLIP = Clip('v4.mp4')
CW = 700


def snap(n, crop=1920):
    return Image.open(os.path.join(SRC, n + '.jpg')).convert('RGB').crop((0, 0, 1080, crop))


ORDER = ['r8389', 'r8391', 'r8392', 'r8394', 'r8395', 'r8393']
CARDS = {n: phone_card(snap(n, 1640 if n == 'r8393' else 1920), CW, glow_col=GREEN, glow=0.3) for n in ORDER}
T_SNAP = 2.0
ST_ARN = stamp('ARNAQUE ?', 112, RED)
ST_RECU = stamp('REÇU ✓', 90, GREEN)
ST_AUTH = stamp('AUTHENTIQUE', 100, GREEN)
P_BIO = pill('DISCORD EN BIO', 62, GREEN, INK)
P_DIV = pill('3X MOINS CHER QUE VINTED', 54, GREEN, INK)
P_DEST = pill('DIRECT DU DÉSTOCKAGE', 50, WHITE, INK, check=True)

WORDS = [(0.137, '« TON'), (0.24, 'FOURNI,'), (0.8, "C'EST"), (1.0, 'UNE'), (1.12, 'ARNAQUE'), (1.6, '?! »'),
         (2.16, 'REGARDE'), (2.48, 'CE'), (2.6, 'QUE'), (2.72, 'REÇOIVENT'), (3.04, 'MES'), (3.28, 'CLIENTS.'),
         (3.76, 'DES'), (3.92, 'ARRIVAGES'), (4.56, 'ENTIERS...'), (5.4, 'DIRECT'), (5.68, 'DU'), (5.84, 'DÉSTOCKAGE.'),
         (6.8, 'ARNAQUE'), (7.3, '?'), (7.52, 'NON.'), (8.12, 'AUTHENTIQUE.'), (8.96, 'ET'), (9.12, 'TROIS'),
         (9.36, 'FOIS'), (9.52, 'MOINS'), (9.76, 'CHER'), (9.92, 'QUE'), (10.04, 'SUR'), (10.16, 'VINTED.'),
         (10.84, 'LE'), (11.0, 'DISCORD'), (11.28, 'EST'), (11.4, 'EN'), (11.56, 'BIO.')]
BREAKS = [0.137, 2.16, 3.76, 5.4, 6.8, 8.96, 10.84]
AC = {'ARNAQUE': RED, '?': RED, '?! »': RED, 'ENTIERS...': GREEN, 'AUTHENTIQUE.': GREEN, 'TROIS': GREEN, 'FOIS': GREEN, 'MOINS': GREEN, 'CHER': GREEN, 'VINTED.': RED, 'CLIENTS.': GREEN, 'ARRIVAGES': GREEN, 'ENTIERS.': GREEN, 'DÉSTOCKAGE.': GREEN,
      'NON.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}


def glitch(img, t, im, cx, cy, sc, a, rot):
    j = int(t * 30)
    dx = (math.sin(j * 12.9898) * 43758.5) % 1
    off = 14 * (dx - 0.5) if j % 3 else 26 * (dx - 0.5)
    for ox, ch in ((off, (255, 0, 60)), (-off, (0, 220, 255))):
        tint = Image.new('RGBA', im.size, ch + (0,)); tint.putalpha(im.getchannel('A').point(lambda v: v // 2))
        paste(img, tint, cx + ox, cy, sc, a * 0.8, rot=rot)
    paste(img, im, cx, cy, sc, a, rot=rot)


def window(img, s, a, sc):
    w, h = 940, 1080
    fr = grade(CLIP.at(s), 0.92, 1.08)
    z = 1.05 + 0.05 * s
    cw, ch = 720 / z, 720 * h / w / z
    fr = fr.crop((360 - cw / 2, 640 - ch / 2, 360 + cw / 2, 640 + ch / 2)).resize((w, h), Image.BICUBIC)
    win = rounded(fr.convert('RGBA'), 44)
    pad = 60
    out = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    d.rounded_rectangle([pad - 5, pad - 5, pad + w + 5, pad + h + 5], 48, outline=GREEN + (255,), width=6)
    out = Image.alpha_composite(out.filter(ImageFilter.GaussianBlur(22)), out)
    out.alpha_composite(win, (pad, pad))
    paste(img, out, 540, 1150, sc, a)


def render(t):
    img = stage2(t, RED if t < 2.0 else GREEN, 0.75)
    # hook: blurred stack behind, glitching ARNAQUE ?
    if t < 2.1:
        out = eio(k(t, 1.9, 0.2))
        for i, n in enumerate(ORDER[:3]):
            paste(img, CARDS[n], 540 + (i - 1) * 150, 1180, 0.62, 0.35 * (1 - out), rot=(i - 1) * 8)
        p = eback(k(t, 0.0, 0.3), 2.0)
        glitch(img, t, ST_ARN, 540 + 8 * math.sin(t * 50) * (t < 0.6), 1150, 1.15 - 0.15 * min(1, p), min(1, p) * (1 - out), -8)
    # snaps, one per 2 beats, stacking
    if T_SNAP <= t < 5.5:
        out = eio(k(t, 5.3, 0.2))
        i_cur = min(5, int((t - T_SNAP) // (BEAT * 1.15)))
        for i in range(i_cur + 1):
            t0 = T_SNAP + i * BEAT * 1.15
            p = eo(k(t, t0, 0.15))
            age = i_cur - i
            rot = (-5 if i % 2 else 5) * (1 - 0.3 * age)
            sc = (1.0 - 0.12 * p) * (1 - 0.06 * age)
            a = min(1, p * 1.5) * (1 - out) * (1 if age == 0 else max(0.0, 0.55 - 0.15 * age))
            dx = (i % 3 - 1) * 40 * age
            paste(img, CARDS[ORDER[i]], 540 + dx, 1170 - age * 20, sc, a, rot=rot)
        t0 = T_SNAP + i_cur * BEAT * 1.15
        if t >= t0 + 0.25:
            q = eback(k(t, t0 + 0.25, 0.15), 2.2)
            paste(img, ST_RECU, 790, 1540, 1.4 - 0.4 * min(1, q), min(1, q) * (1 - out), rot=-10)
        flash(img, 0.3 * (1 - k(t, t0, 0.12)))
    # warehouse
    if 5.4 <= t < 6.9:
        p = eback(k(t, 5.4, 0.4), 1.0); out = eio(k(t, 6.7, 0.2))
        window(img, 0.2 + (t - 5.4), min(1, p * 1.5) * (1 - out), 0.85 + 0.15 * p)
        q = eback(k(t, 5.84, 0.3), 1.5)
        paste(img, P_DEST, 540, 1780, q, min(1, q) * (1 - out))
    # ARNAQUE ? -> struck -> AUTHENTIQUE
    if 6.8 <= t < 11.0:
        out = eio(k(t, 10.8, 0.2))
        p = eback(k(t, 6.8, 0.25), 2.0)
        paste(img, ST_ARN, 540, 950, p, min(1, p) * (1 - out) * (1 - 0.5 * k(t, 8.12, 0.2)), rot=-8)
        if t >= 7.52:
            strike(img, 540, 950, ST_ARN.width * 0.95 * (1 - out), eo(k(t, 7.52, 0.15)) * (1 - out), WHITE, 18)
        q = eback(k(t, 8.12, 0.3), 2.0)
        paste(img, ST_AUTH, 540, 1250, 1.5 - 0.5 * min(1, q), min(1, q) * (1 - out), rot=-4)
        r = eback(k(t, 8.96, 0.3), 1.6)
        paste(img, P_DIV, 540, 1520, r, min(1, r) * (1 - out))
    # CTA
    if t >= 10.84:
        for i, n in enumerate(['r8392', 'r8396' if False else 'r8395', 'r8389']):
            q = eback(k(t, 10.84 + i * 0.08, 0.35), 1.4)
            paste(img, CARDS[n], 470 + (i - 1) * 210, 1200, 0.42 * q, min(1, q), rot=(i - 1) * 7)
        pointer(img, t, 11.0, GREEN)
        pb = eback(k(t, 11.0, 0.35), 1.5)
        paste(img, P_BIO, 540, 1640, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, AC)
    for c in (2.0, 5.4, 6.8, 10.84):
        if t >= c: flash(img, 0.45 * (1 - k(t, c, 0.14)))
    z = beat_punch(t, 0.0, 0.02) + 0.06 * (1 - eo(k(t, 0, 0.5)))
    return finish(zoom(img, z), t)


def sfx():
    out, add = mixer(DUR)
    out += 0.55 * music(DUR, breaks=[(0.0, 2.0)], end=12.5)
    add(0.0, impact(), 0.9); add(0.0, whoosh(0.4, 3), 0.3)
    for i in range(6): add(0.1 + i * 0.07, tick(900 + 300 * i), 0.06)
    add(1.0, riser(1.0), 0.25)
    add(2.0, impact(), 0.7)
    for i in range(6):
        add(T_SNAP + i * BEAT * 1.15, whoosh(0.2, 20 + i), 0.15)
    add(5.4, whoosh(0.4, 50), 0.25); add(6.8, impact(), 0.5); add(7.52, whoosh(0.2, 51), 0.25); add(8.12, impact(), 0.45)
    add(8.96, pop(), 0.25); add(10.84, whoosh(0.4, 52), 0.25)
    return out


if __name__ == '__main__':
    run('arnaque', render, sfx, VO, DUR)
