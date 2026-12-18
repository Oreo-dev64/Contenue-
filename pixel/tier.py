"""Video 6: 'Tier list des flocos' - pixel, synced to ElevenLabs VO."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 26.2
VO = os.path.join(SCR, 'dl_vo4', 'tier.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'tier.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

ROWS = [('S', (255, 127, 127)), ('A', (255, 191, 127)), ('B', (255, 223, 127)),
        ('C', (255, 255, 127)), ('D', (191, 255, 127)), ('F', (127, 191, 255))]
BX0, BY0, BX1, RH = 70, 430, 1010, 130
FAKE = polaroid(fake_photo(), 300)
REAL = polaroid(load_photo('hero'), 300)
FEET = 1780

# (time it lands, row index, kind)
MINIS = [(8.3, 5, 'floco'), (11.9, 4, 'floco'), (16.0, 3, 'floco'), (20.5, 0, 'moi')]


def row_y(i):
    return BY0 + i * RH


def board(img, d, t):
    d.rectangle([BX0 - 10, BY0 - 10, BX1 + 10, BY0 + RH * 6 + 4], fill=BLK)
    for i, (lab, col) in enumerate(ROWS):
        y = row_y(i)
        d.rectangle([BX0, y, BX0 + 130, y + RH - 6], fill=col)
        draw_text_c(d, BX0 + 65, y + RH // 2 - 31, lab, 9, BLK)
        d.rectangle([BX0 + 136, y, BX1, y + RH - 6], fill=(34, 34, 44))
    for t0, r, kind in MINIS:
        if t >= t0:
            k = ease_out((t - t0) / 0.25)
            x = BX0 + 210 + 0 * r
            y = row_y(r) + RH - 12
            # fly from the big character position into the slot
            sx, sy = (300, FEET) if kind == 'floco' else (300, FEET)
            cx = sx + (x - sx) * k; cy = sy + (y - sy) * k
            place(img, mini(kind, 5), cx, cy)
            if t < t0 + 0.3:
                sunburst(img, t, x, y - 50, 0.25 * (1 - (t - t0) / 0.3))


def big_char(img, t, kind, t0, t1, pose='idle'):
    if t0 <= t < t1:
        k = ease_out((t - t0) / 0.35)
        x = -200 + 500 * k
        place(img, char_img(kind, pose, 14), x, FEET, dy=bounce(t, 2.6, 8))
        name_tag(img, 'TOI' if kind == 'moi' and False else ('MOI' if kind == 'moi' else 'FLOCO'), x, FEET - 380,
                 (60, 180, 90) if kind == 'moi' else RED)


def render(t):
    theme = 'gold' if 16.24 <= t < 20.84 else ('red' if 2.0 <= t < 2.6 else 'blue')
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if theme == 'gold':
        sunburst(img, t, 540, 1500, 0.5, tint=(255, 220, 120))
    board(img, d, t)

    # ---- hook
    if t < 3.12:
        big3d(img, 'TIER LIST', 540, 1370, 13, YEL, scale=pop(t, 0.0, 0.18, 0.4))
        draw_text_c(d, 540, 1500, 'DES FLOCOS', 10, WHT, shadow=BLK) if t >= 0.6 else None
    if 2.0 <= t < 3.12:
        sh = shake_amt(t, 2.0, 0.3, 18)
        sticker(img, 'TOI', 640, row_y(5) + RH // 2 - 4, 9, RED, WHT, angle=-6, scale=pop(t, 2.0, 0.15, 0.5))
        arrow(d, 540, 1600, 540, 1840, RED, 22)

    # ---- tier F
    big_char(img, t, 'floco', 3.12, 8.3)
    if 5.04 <= t < 8.3:
        bubble(img, 'PERSONNE VERRA LA DIFFERENCE', 700, 1320, 7, 14, tail=(-1, 1), scale=pop(t, 5.04))
    if 6.72 <= t < 8.3:
        stamp(img, 'SPOILER', 720, 1640, 9, RED, angle=-10, scale=pop(t, 6.72, 0.15, 0.5))
    if 7.72 <= t < 8.3:
        sticker(img, 'TOUT LE MONDE LA VOIT', 640, 1790, 5, YEL, BLK, angle=3, scale=pop(t, 7.72))

    # ---- tier D
    big_char(img, t, 'floco', 8.72, 11.9)
    if 9.92 <= t < 11.9:
        paste(img, FAKE, 760, 1440, scale=pop(t, 9.92, 0.25), angle=5)
    if 11.24 <= t < 11.9:
        stamp(img, 'GRIS', 760, 1500, 12, (200, 200, 210), angle=-12, scale=pop(t, 11.24, 0.15, 0.5))
        sh = shake_amt(t, 11.24, 0.2, 10)

    # ---- tier C
    big_char(img, t, 'floco', 12.2, 16.0, 'point')
    if 13.0 <= t < 16.0:
        bubble(img, "C'EST LA MEME USINE QUE NIKE", 720, 1320, 7, 14, tail=(-1, 1), scale=pop(t, 13.0))
    if 15.52 <= t < 16.0:
        sticker(img, 'MDR', 820, 1620, 12, PINK, WHT, angle=8 + 4 * math.sin(t * 30), scale=pop(t, 15.52))

    # ---- tier S
    if 16.24 <= t < 20.84:
        big_char(img, t, 'moi', 16.24, 20.5, 'arms_up' if t >= 17.44 else 'idle')
        if t >= 18.4:
            paste(img, REAL, 770, 1470, scale=pop(t, 18.4, 0.25), angle=-4)
        if t >= 18.96:
            sticker(img, 'DU VRAI', 770, 1240, 9, GRN, BLK, angle=-6, scale=pop(t, 18.96))
        if t >= 19.72:
            sticker(img, 'SORTI DES MAGASINS', 640, 1790, 6, WHT, BLK, angle=3, scale=pop(t, 19.72))

    # ---- toi ?
    if t >= 20.84:
        slot = 1 if int((t - 20.84) * 3) % 2 == 0 else 2
        if t >= 23.4: slot = 1 + int(t * 8) % 4
        sticker(img, 'TOI ?', 640, row_y(slot) + RH // 2 - 4, 8, RED, WHT, angle=-5, scale=pop(t, 20.84, 0.2))
        if t >= 22.27:
            sticker(img, 'COMMENTE TON TIER', 540, 1420, 8, YEL, BLK, scale=pop(t, 22.27, 0.2, 0.4))
        if t >= 25.38:
            sticker(img, 'BIP', 540, 1720, 16, BLK, WHT, angle=-4, scale=pop(t, 25.38, 0.12, 0.4))
            sh = shake_amt(t, 25.38, 0.25, 10)

    # ---- captions
    caption(img, d, t, 0.0, "J'AI CLASSE TOUS LES FLOCOS DE FRANCE", 8, 196, {'FLOCOS': YEL}, cps=70, end=2.0)
    caption(img, d, t, 2.0, "ET T'ES DEDANS.", 10, 196, {'DEDANS.': RED}, cps=60, end=3.1)
    caption(img, d, t, 3.12, 'TIER F : LE MEC QUI DIT...', 8, 196, {'F': (127, 191, 255)}, end=6.72)
    caption(img, d, t, 6.72, 'SPOILER : TOUT LE MONDE LA VOIT', 8, 196, {'VOIT.': RED, 'VOIT': RED}, end=8.72)
    caption(img, d, t, 8.72, 'TIER D : IL LAVE... IL RESSORT GRIS', 8, 196, {'D': (191, 255, 127), 'GRIS.': GREY, 'GRIS': GREY}, end=12.2)
    caption(img, d, t, 12.2, 'TIER C : « LA MEME USINE »', 9, 196, {'C': (255, 255, 127)}, end=16.24)
    caption(img, d, t, 16.24, 'TOUT EN HAUT... TIER S', 9, 196, {'S': (255, 127, 127)}, end=18.0)
    caption(img, d, t, 18.0, 'LE MEC QUI PORTE DU VRAI', 9, 196, {'VRAI': GRN}, end=20.84)
    caption(img, d, t, 20.84, "TOI, T'ES DANS QUEL TIER ?", 9, 196, {'TIER': YEL}, end=24.05)
    caption(img, d, t, 24.08, 'SOIS HONNETE, GROS FILS DE', 8, 196, {'FILS': YEL}, cps=50)

    if 2.0 <= t < 2.15:
        overlay(img, (255, 0, 40), 170 * (1 - (t - 2.0) / 0.15))
    if 16.24 <= t < 16.38:
        overlay(img, WHT, 160 * (1 - (t - 16.24) / 0.14))
    return finish(img, sh)


def plan():
    ev(0.0, 'slam'); ev(0.6, 'pop'); ev(2.0, 'alarm'); ev(2.05, 'hit')
    ev(3.12, 'whoosh'); ev(5.04, 'pop'); ev(6.72, 'slam'); ev(7.72, 'pop'); ev(8.3, 'thud')
    ev(8.72, 'whoosh'); ev(9.92, 'pop'); ev(11.24, 'hit'); ev(11.9, 'thud')
    ev(12.2, 'whoosh'); ev(13.0, 'pop'); ev(15.52, 'blip'); ev(15.7, 'blip', pitch=1.3); ev(16.0, 'thud')
    ev(16.24, 'sparkle'); ev(18.4, 'pop'); ev(18.96, 'pop'); ev(19.72, 'pop'); ev(20.5, 'crit')
    ev(20.84, 'menu'); ev(22.27, 'pop')
    ev(25.38, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
