"""Video 26: 'Controle surprise' - classroom, pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 17.9
VO = os.path.join(SCR, 'dl_vo6', 'prof.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'prof.mp4'))

PALETTES['prof'] = {'k': (20, 18, 30), 'H': (120, 120, 130), 's': (230, 184, 140), 'e': (20, 18, 30),
                    'm': (170, 80, 70), 'W': (120, 70, 50), 'n': (240, 220, 180)}
S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))
CHALK = (236, 240, 228)


def board(img, d, t):
    d.rectangle([40, 440, 1040, 1060], fill=(120, 80, 40))
    d.rectangle([60, 460, 1020, 1040], fill=(30, 80, 56))
    for i in range(6):
        d.line([(80 + i * 160, 480), (180 + i * 150, 1020)], fill=(36, 88, 62), width=3)
    d.rectangle([60, 1040, 1020, 1060], fill=(150, 110, 70))


def chalk(d, t, s_, x, y, txt, px=6, col=CHALK):
    if t < s_: return
    n = int((t - s_) * 30)
    draw_text(d, x, y, txt[:n], px, col)


def desks(img, d, t, floco_k=0):
    for (x, y, kind, tagtxt) in ((230, 1600, 'girl', ''), (540, 1600, 'moi', ''), (850, 1830, 'floco', 'AU FOND')):
        place(img, char_img(kind, 'arms_up' if kind == 'moi' and 6.6 <= t < 7.7 else 'idle', 9), x, y,
              dy=bounce(t, 2 + x / 400, 4))
        d.rectangle([x - 110, y - 90, x + 110, y - 60], fill=(150, 100, 60))
        if tagtxt and t >= 13.76:
            name_tag(img, tagtxt, x, y - 280)


def render(t):
    theme = 'red' if t >= 13.76 else 'blue'
    img, d = S.frame(theme, t)
    sh = (0, 0)
    board(img, d, t)
    if t < 7.88:
        chalk(d, t, 1.28, 100, 500, 'QUESTION 1', 7, YEL)
        chalk(d, t, 2.32, 100, 600, "C'EST QUOI LE", 6)
        chalk(d, t, 2.7, 100, 670, 'DESTOCKAGE ?', 6)
        chalk(d, t, 4.0, 100, 780, 'LES INVENDUS DES', 6, GRN)
        chalk(d, t, 4.6, 100, 850, 'MAGASINS, EN LOTS', 6, GRN)
        if t >= 6.6:
            d.line([(760, 900), (800, 950), (900, 820)], fill=GRN, width=14)
            sticker(img, 'BONNE REPONSE', 540, 1150, 7, GRN, BLK, angle=-3, scale=pop(t, 6.6))
    elif t < 13.76:
        chalk(d, t, 7.88, 100, 500, 'QUESTION 2', 7, YEL)
        chalk(d, t, 8.72, 100, 600, 'JOGGING QUI DETEINT', 6)
        chalk(d, t, 9.4, 100, 670, 'AU 1ER LAVAGE ?', 6)
        if t >= 11.25:
            chalk(d, t, 11.25, 100, 780, '= UN FLOCO', 7, RED)
        if t >= 12.29:
            stamp(img, '20 SUR 20', 760, 940, 9, RED, angle=-10, scale=pop(t, 12.29, 0.15, 0.5))
    else:
        chalk(d, t, 13.76, 100, 520, 'ET TOI AU FOND...', 6)
        if t >= 15.04:
            sticker(img, '1:1', 850, 1380, 9, RED, WHT, angle=8, scale=pop(t, 15.04))
        if t >= 16.0:
            stamp(img, '0 SUR 20', 540, 800, 12, RED, angle=-8, scale=pop(t, 16.0, 0.15, 0.5))
        if t >= 17.28:
            sticker(img, 'BIP', 540, 1130, 16, BLK, WHT, angle=-4, scale=pop(t, 17.28, 0.12, 0.4))
            sh = shake_amt(t, 17.28, 0.25, 10)
    if t < 1.28:
        big3d(img, 'CONTROLE SURPRISE', 540, 760, 8, YEL, scale=pop(t, 0.08, 0.18, 0.4))
    desks(img, d, t)
    # teacher
    place(img, char_img('prof', 'point' if 1.28 <= t < 13.76 else 'idle', 10, flip=True), 960, 1300 if False else 1330,
          dy=bounce(t, 2, 4))

    caption(img, d, t, 0.0, 'CONTROLE SURPRISE.', 9, 196, {'SURPRISE.': YEL}, cps=50, end=1.26)
    caption(img, d, t, 1.28, "Q1 : C'EST QUOI LE DESTOCKAGE ?", 8, 196, {'DESTOCKAGE': YEL}, end=3.98)
    caption(img, d, t, 4.0, 'LES INVENDUS DES MAGASINS, EN LOTS. BONNE REPONSE.', 8, 196, {'INVENDUS': GRN}, end=7.86)
    caption(img, d, t, 7.88, 'Q2 : UN JOGGING QUI DETEINT ?', 8, 196, {'DETEINT': GREY}, end=11.23)
    caption(img, d, t, 11.25, 'UN FLOCO. 20 SUR 20.', 9, 196, {'FLOCO.': RED}, end=13.74)
    caption(img, d, t, 13.76, 'ET TOI AU FOND, AVEC TON 1:1... ZERO, FILS DE', 8, 196, {'1:1...': RED, 'FILS': YEL})

    if 13.76 <= t < 13.9: overlay(img, (255, 0, 40), 140)
    return finish(img, sh)


def plan():
    ev(0.08, 'alarm'); ev(0.3, 'slam')
    for s_ in (1.28, 2.32, 4.0, 7.88, 8.72, 11.25, 13.76):
        for i in range(5): ev(s_ + i * 0.1, 'tick')
    ev(6.6, 'crit'); ev(12.29, 'slam'); ev(15.04, 'pop'); ev(16.0, 'ko')
    ev(17.28, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
