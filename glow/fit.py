"""Video 22: 'Note ce fit de 1 a 10' - glow style + real stills."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gengine import *

NAME = 'fit'
DUR = 20.4
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['blue', 'purple', 'green', 'gold', 'red'])
HL = {'FIT': YEL, 'DIX.': YEL, 'AUTHENTIQUE,': GRN, 'MAGASINS.': GRN, 'ZÉRO...': RED, 'FLOCO': RED,
      'JALOUX,': RED, 'FILS': YEL}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
FITS = [(2.0, '1', 'v8_27.jpg', 'v8_20.jpg', 'purple', 3.12, 4.4),
        (5.68, '2', 'v6_4.jpg', 'v8_9.jpg', 'blue', 6.72, 7.89),
        (9.2, '3', 'v8_25.5.jpg', 'v8_17.jpg', 'green', 10.21, 11.28)]
FLOCO = PX.char_img('floco', 'idle', 22)


def meter(img, d, t, val, y=1720, col=YEL):
    x0, x1 = 120, 960
    d.rounded_rectangle([x0, y - 30, x1, y + 30], 30, fill=(0, 0, 0, 150), outline=WHT, width=4)
    w = (x1 - x0 - 16) * max(0.0, min(1.0, val / 10))
    if w > 10:
        d.rounded_rectangle([x0 + 8, y - 22, x0 + 8 + w, y + 22], 22, fill=col)
    for i in range(11):
        x = x0 + (x1 - x0) * i / 10
        d.line([(x, y + 40), (x, y + 56)], fill=WHT, width=4)


def render(t):
    sh = (0, 0)
    if t < 2.0:
        img, d = G.frame('gold', t)
        big(img, 'NOTE CE FIT', 540, 1000, 170, WHT, YEL, scale=pop(t, 0.16, 0.25, 0.3))
        meter(img, d, t, (math.sin(t * 5) * 0.5 + 0.5) * 10)
        glowc = YEL
    elif t < 12.37:
        f = [x for x in FITS if t >= x[0]][-1]
        st, n, top, bot, th, t1, t2 = f
        img, d = G.frame(th, t)
        glowc = THEMES[th][3]
        tag(img, 'FIT ' + n, 540, 620, 70, YEL, BLK, scale=pop(t, st, 0.2, 0.4), angle=-4)
        if t >= t1 - 0.2:
            paste(img, card_c(top, 440), 290, 1150, scale=pop(t, t1 - 0.2, 0.25), angle=-3)
        if t >= t2 - 0.2:
            paste(img, card_c(bot, 440), 790, 1150, scale=pop(t, t2 - 0.2, 0.25), angle=3)
        meter(img, d, t, (math.sin(t * 3 + int(n)) * 0.5 + 0.5) * 10, col=glowc)
    elif t < 16.44:
        img, d = G.frame('gold', t)
        glowc = GRN
        names = ['v8_27.jpg', 'v6_4.jpg', 'v8_25.5.jpg']
        for i, nm in enumerate(names):
            paste(img, card_c(nm, 290), 200 + i * 340, 1050, scale=pop(t, 12.37 + i * 0.1, 0.2), angle=[-4, 2, 5][i])
            tag(img, 'FIT ' + str(i + 1), 200 + i * 340, 760, 44, WHT, BLK, scale=pop(t, 12.45 + i * 0.1))
        tag(img, 'SORTI DES MAGASINS', 540, 1400, 60, GRN, BLK, scale=pop(t, 13.4), angle=-2)
        if t >= 14.45:
            meter(img, d, t, (t - 14.45) * 6 % 10.5, col=YEL)
            tag(img, 'TA NOTE EN COMMENTAIRE', 540, 1580, 56, YEL, BLK, scale=pop(t, 14.45), angle=2)
    else:
        img, d = G.frame('red', t)
        glowc = RED
        big(img, '0 / 10 ?', 540, 640, 160, WHT, RED, scale=pop(t, 16.44, 0.2, 0.4))
        if t >= 17.88:
            paste(img, FLOCO, 540, 1180, scale=pop(t, 17.88, 0.2))
            tag(img, 'FLOCO JALOUX', 540, 1580, 66, RED, WHT, scale=pop(t, 18.4), angle=-3)
        meter(img, d, t, 0)
        if t >= 19.66: sh = bip(img, t, 19.66)

    captions(img, t, PH, 300, 92, glowc, HL)
    for st, *_ in FITS: flash(img, t, st)
    flash(img, t, 16.44, (255, 40, 70))
    return finish(img, sh)


def plan():
    ev(0.16, 'slam')
    for st, n, top, bot, th, t1, t2 in FITS:
        ev(st - 0.1, 'whoosh'); ev(st, 'menu'); ev(t1 - 0.2, 'pop'); ev(t2 - 0.2, 'pop')
    for i in range(3): ev(12.37 + i * 0.1, 'pop')
    ev(13.4, 'sparkle'); ev(14.45, 'menu')
    for i in range(6): ev(14.6 + i * 0.25, 'tick')
    ev(16.44, 'ko'); ev(17.88, 'pop'); ev(18.4, 'slam')
    ev(19.66, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
