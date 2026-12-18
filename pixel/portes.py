"""Video 16: '3 portes, une seule te sauve' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 17.6
VO = os.path.join(SCR, 'dl_vo5', 'portes.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'portes.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

ST = os.path.join(SCR, 'stills')
FAKE = polaroid(fake_photo(mirror=True), 230)
FAKE2 = polaroid(fake_photo(), 230)
REAL = polaroid(load_photo('hero'), 230)
DX = (190, 540, 890)
DY0, DY1 = 760, 1330
OPEN = (2.32, 4.32, 6.88)


def door(img, d, i, t, k):
    cx = DX[i]
    x0, x1 = cx - 150, cx + 150
    d.rectangle([x0 - 16, DY0 - 16, x1 + 16, DY1], fill=BLK)
    inner = [(70, 20, 30), (60, 60, 70), (255, 230, 150)][i]
    d.rectangle([x0, DY0, x1, DY1], fill=inner)
    # door leaf swings (shrinks to the left)
    if k < 1:
        w = int(300 * (1 - k))
        col = [(150, 80, 40), (120, 70, 40), (110, 60, 30)][i]
        d.rectangle([x0, DY0, x0 + w, DY1], fill=col)
        if w > 60:
            d.rectangle([x0 + 20, DY0 + 30, x0 + w - 20, DY0 + 250], outline=tuple(c - 30 for c in col), width=8)
            d.rectangle([x0 + 20, DY0 + 290, x0 + w - 20, DY1 - 30], outline=tuple(c - 30 for c in col), width=8)
            d.ellipse([x0 + w - 50, DY0 + 270, x0 + w - 26, DY0 + 294], fill=YEL)
    sticker(img, str(i + 1), cx, DY0 - 70, 10, YEL, BLK)


def render(t):
    theme = 'gold' if 6.88 <= t < 10.32 else ('red' if t >= 12.11 else 'purple')
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if theme == 'gold':
        sunburst(img, t, DX[2], 1000, 0.55, tint=(255, 220, 120))
    for i in range(3):
        k = ease_out((t - OPEN[i]) / 0.35) if t >= OPEN[i] else 0
        door(img, d, i, t, k)
        if k > 0.5:
            cy = 1040
            if i == 0:
                paste(img, FAKE, DX[0], cy, scale=pop(t, OPEN[0] + 0.15, 0.2), angle=-4)
                if t >= 3.28: sticker(img, '1:1', DX[0], 1260, 8, RED, WHT, angle=-8, scale=pop(t, 3.28))
            elif i == 1:
                paste(img, FAKE2, DX[1], cy, scale=pop(t, OPEN[1] + 0.15, 0.2), angle=3)
                if t >= 6.08: sticker(img, 'DETEINT', DX[1], 1260, 6, GREY, BLK, angle=6, scale=pop(t, 6.08))
            else:
                paste(img, REAL, DX[2], cy, scale=pop(t, OPEN[2] + 0.15, 0.2), angle=-3)
                if t >= 8.84: sticker(img, 'DU VRAI', DX[2], 1260, 7, GRN, BLK, angle=-6, scale=pop(t, 8.84))
    # verdict marks
    if t >= 12.11:
        for i in (0, 1):
            d.line([(DX[i] - 130, DY0 + 40), (DX[i] + 130, DY1 - 40)], fill=RED, width=22)
            d.line([(DX[i] + 130, DY0 + 40), (DX[i] - 130, DY1 - 40)], fill=RED, width=22)
        d.rectangle([DX[2] - 166, DY0 - 16, DX[2] + 166, DY1], outline=GRN, width=12)

    # host
    if t < 12.11:
        place(img, char_img('moi', 'point' if 2.32 <= t < 10.32 else 'idle', 11), 540, 1800, dy=bounce(t, 2.4, 6))
    else:
        place(img, char_img('floco', 'idle', 11), 540, 1800, dy=bounce(t, 3, 4))
        name_tag(img, 'FLOCO', 540, 1800 - 300)

    if t < 2.32:
        big3d(img, '3 PORTES', 540, 560, 16, YEL, scale=pop(t, 0.0, 0.18, 0.4))
        if t >= 1.04:
            sticker(img, 'UNE SEULE TE SAUVE', 540, 1460, 7, WHT, BLK, angle=-3, scale=pop(t, 1.04))
    if 10.32 <= t < 12.11:
        n = int((t - 10.32) * 5) % 3
        d.polygon([(DX[n] - 30, 1400), (DX[n] + 30, 1400), (DX[n], 1450)], fill=YEL)
        sticker(img, 'LAQUELLE ?', 540, 1500, 9, YEL, BLK, angle=-3, scale=pop(t, 10.32))
    if 12.11 <= t < 14.88:
        stamp(img, 'GROS FLOCO', 540, 560, 9, RED, angle=-8, scale=pop(t, 14.24, 0.15, 0.5)) if t >= 14.24 else None
        sticker(img, '1 OU 2 ?', 540, 1410, 9, RED, WHT, angle=4, scale=pop(t, 12.4))
    if t >= 14.88:
        stamp(img, 'GROS FLOCO', 540, 560, 9, RED, angle=-8)
        sticker(img, 'ECRIS TON NUMERO', 540, 1410, 7, YEL, BLK, angle=-3, scale=pop(t, 14.88))
        if t >= 16.86:
            sticker(img, 'BIP', 540, 1000, 16, BLK, WHT, angle=-4, scale=pop(t, 16.86, 0.12, 0.4))
            sh = shake_amt(t, 16.86, 0.25, 10)

    caption(img, d, t, 0.0, 'TROIS PORTES. UNE SEULE TE SAUVE.', 8, 196, {'SAUVE.': GRN}, cps=60, end=2.3)
    caption(img, d, t, 2.32, 'PORTE 1 : DU 1:1', 9, 196, {'1:1': RED, '1:1.': RED}, end=4.3)
    caption(img, d, t, 4.32, 'PORTE 2 : UNE CONTREFACON QUI DETEINT', 8, 196, {'DETEINT': GREY}, end=6.86)
    caption(img, d, t, 6.88, 'PORTE 3 : DESTOCKAGE, DU VRAI, SORTI DES MAGASINS', 8, 196, {'VRAI,': GRN}, end=10.3)
    caption(img, d, t, 10.32, "T'AS CHOISI LAQUELLE ?", 9, 196, end=12.09)
    caption(img, d, t, 12.11, "1 OU 2 ? T'ES UN GROS FLOCO.", 8, 196, {'FLOCO.': RED}, end=14.86)
    caption(img, d, t, 14.88, 'ECRIS TON NUMERO EN COMMENTAIRE, FILS DE', 8, 196, {'FILS': YEL})

    if 6.88 <= t < 7.0: overlay(img, WHT, 170)
    if 12.11 <= t < 12.25: overlay(img, (255, 0, 40), 150)
    return finish(img, sh)


def plan():
    ev(0.0, 'slam'); ev(1.04, 'pop')
    for s_ in OPEN: ev(s_, 'whoosh'); ev(s_ + 0.15, 'pop')
    ev(3.28, 'blip', pitch=0.6); ev(6.08, 'blip', pitch=0.6); ev(7.0, 'sparkle'); ev(8.84, 'crit')
    ev(10.32, 'menu')
    for i in range(7): ev(10.4 + i * 0.2, 'tick')
    ev(12.11, 'ko'); ev(12.4, 'pop'); ev(14.24, 'slam'); ev(14.88, 'menu')
    ev(16.86, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
