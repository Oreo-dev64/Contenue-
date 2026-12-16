"""Video 61 (~14.5 s, music only): '« TON FOURNI, C'EST UNE ARNAQUE ? »' A glitching red ARNAQUE ? stamp, then the
answer on the beat: six real customer snaps stack up one per two beats, each stamped REÇU, the supplier's
warehouse footage, ARNAQUE ? struck out -> AUTHENTIQUE, Discord en bio."""
import os, math
from PIL import Image, ImageDraw, ImageFilter
from dark import stage2, glow_num, pointer, headline, stamp, RED, WHITE
from division import INK, eo, eio, eback, k, paste, pill, rounded
from b3common import SRC, Clip, grade, phone_card, mixer, whoosh, impact, pop, tick, finish
from beat import music, riser, seq, beat_punch, zoom, flash, strike, run_music, BEAT

GREEN = (90, 255, 150)
DUR = 14.5
CLIP = Clip('v4.mp4')
CW = 700


def snap(n, crop=1920):
    return Image.open(os.path.join(SRC, n + '.jpg')).convert('RGB').crop((0, 0, 1080, crop))


ORDER = ['r8389', 'r8391', 'r8392', 'r8394', 'r8395', 'r8393']
CARDS = {n: phone_card(snap(n, 1640 if n == 'r8393' else 1920), CW, glow_col=GREEN, glow=0.3) for n in ORDER}
T_SNAP = 2.5
ST_ARN = stamp('ARNAQUE ?', 112, RED)
ST_RECU = stamp('REÇU ✓', 90, GREEN)
ST_AUTH = stamp('AUTHENTIQUE', 100, GREEN)
P_BIO = pill('DISCORD EN BIO', 62, GREEN, INK)
P_DIV = pill('3X MOINS CHER QUE VINTED', 50, WHITE, INK)

WORDS, BREAKS = seq([(-0.2, "« TON FOURNI, C'EST UNE ARNAQUE ? »"), (2.5, 'REGARDE CE QUE REÇOIVENT MES CLIENTS.'),
                     (5.5, 'DES ARRIVAGES ENTIERS.'), (8.5, 'DIRECT DU DÉSTOCKAGE.'),
                     (10.5, 'ARNAQUE ? NON.'), (12.5, 'LE DISCORD EST EN BIO.')], gap=0.09)
AC = {'ARNAQUE': RED, '?': RED, 'CLIENTS.': GREEN, 'ARRIVAGES': GREEN, 'ENTIERS.': GREEN, 'DÉSTOCKAGE.': GREEN,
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
    img = stage2(t, RED if t < 2.5 else GREEN, 0.75)
    # hook: blurred stack behind, glitching ARNAQUE ?
    if t < 2.6:
        out = eio(k(t, 2.35, 0.2))
        for i, n in enumerate(ORDER[:3]):
            paste(img, CARDS[n], 540 + (i - 1) * 150, 1180, 0.62, 0.35 * (1 - out), rot=(i - 1) * 8)
        p = eback(k(t, 0.0, 0.3), 2.0)
        glitch(img, t, ST_ARN, 540 + 8 * math.sin(t * 50) * (t < 0.6), 1150, 1.15 - 0.15 * min(1, p), min(1, p) * (1 - out), -8)
    # snaps, one per 2 beats, stacking
    if T_SNAP <= t < 8.6:
        out = eio(k(t, 8.4, 0.2))
        i_cur = min(5, int((t - T_SNAP) // (2 * BEAT)))
        for i in range(i_cur + 1):
            t0 = T_SNAP + i * 2 * BEAT
            p = eo(k(t, t0, 0.22))
            age = i_cur - i
            rot = (-5 if i % 2 else 5) * (1 - 0.3 * age)
            sc = (1.0 - 0.12 * p) * (1 - 0.06 * age)
            a = min(1, p * 1.5) * (1 - out) * (1 if age == 0 else max(0.0, 0.55 - 0.15 * age))
            dx = (i % 3 - 1) * 40 * age
            paste(img, CARDS[ORDER[i]], 540 + dx, 1170 - age * 20, sc, a, rot=rot)
        t0 = T_SNAP + i_cur * 2 * BEAT
        if t >= t0 + BEAT:
            q = eback(k(t, t0 + BEAT, 0.25), 2.2)
            paste(img, ST_RECU, 790, 1540, 1.4 - 0.4 * min(1, q), min(1, q) * (1 - out), rot=-10)
        flash(img, 0.3 * (1 - k(t, t0, 0.12)))
    # warehouse
    if 8.5 <= t < 10.6:
        p = eback(k(t, 8.5, 0.4), 1.0); out = eio(k(t, 10.4, 0.2))
        window(img, 0.2 + (t - 8.5), min(1, p * 1.5) * (1 - out), 0.85 + 0.15 * p)
        q = eback(k(t, 9.2, 0.3), 1.5)
        paste(img, P_DIV, 540, 1780, q, min(1, q) * (1 - out))
    # ARNAQUE ? -> struck -> AUTHENTIQUE
    if 10.5 <= t < 12.6:
        out = eio(k(t, 12.4, 0.2))
        p = eback(k(t, 10.5, 0.25), 2.0)
        paste(img, ST_ARN, 540, 950, p, min(1, p) * (1 - out) * (1 - 0.5 * k(t, 11.3, 0.2)), rot=-8)
        if t >= 11.0:
            strike(img, 540, 950, ST_ARN.width * 0.95 * (1 - out), eo(k(t, 11.0, 0.15)) * (1 - out), WHITE, 18)
        q = eback(k(t, 11.3, 0.3), 2.0)
        paste(img, ST_AUTH, 540, 1250, 1.5 - 0.5 * min(1, q), min(1, q) * (1 - out), rot=-4)
    # CTA
    if t >= 12.5:
        for i, n in enumerate(['r8392', 'r8396' if False else 'r8395', 'r8389']):
            q = eback(k(t, 12.5 + i * 0.08, 0.35), 1.4)
            paste(img, CARDS[n], 470 + (i - 1) * 210, 1200, 0.42 * q, min(1, q), rot=(i - 1) * 7)
        pointer(img, t, 12.8, GREEN)
        pb = eback(k(t, 12.9, 0.35), 1.5)
        paste(img, P_BIO, 540, 1640, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, AC)
    for c in (2.5, 8.5, 10.5, 12.5):
        if t >= c: flash(img, 0.45 * (1 - k(t, c, 0.14)))
    z = beat_punch(t, 0.0, 0.02) + 0.06 * (1 - eo(k(t, 0, 0.5)))
    return finish(zoom(img, z), t)


def sfx():
    out, add = mixer(DUR)
    out += music(DUR, breaks=[(0.0, 2.5)], end=14.0)
    add(0.0, impact(), 0.9); add(0.0, whoosh(0.4, 3), 0.3)
    for i in range(6): add(0.1 + i * 0.07, tick(900 + 300 * i), 0.08)
    add(1.5, riser(1.0), 0.3)
    add(2.5, impact(), 0.8)
    for i in range(6):
        t0 = T_SNAP + i * 2 * BEAT
        add(t0, whoosh(0.25, 20 + i), 0.22); add(t0 + BEAT, pop(), 0.3)
    add(8.5, whoosh(0.4, 50), 0.3); add(10.5, impact(), 0.6); add(11.0, whoosh(0.2, 51), 0.3); add(11.3, impact(), 0.5)
    add(12.5, whoosh(0.4, 52), 0.3)
    return out


if __name__ == '__main__':
    run_music('arnaque', render, sfx, DUR)
