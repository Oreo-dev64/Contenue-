"""Video 20: 'Les 5 pieces que tout le monde me demande' - countdown, glow style + real stills."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gengine import *

NAME = 'top5'
DUR = 19.8
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['blue', 'purple', 'green', 'red', 'gold'])
HL = {'CINQ': YEL, 'QUATRE': YEL, 'TROIS': YEL, 'DEUX': YEL, 'UN...': YEL, 'AUTHENTIQUE,': GRN, 'MAGASINS.': GRN}
events = []
ev = lambda t, n, **k: events.append((t, n, k))

RANKS = [  # start, rank, still, label, theme, reveal time
    (2.4, '5', 'v8_20.jpg', 'JOGGING NIKE RUNNING', 'blue', 3.52),
    (5.2, '4', 'v8_27.jpg', 'VESTE TRAIL', 'purple', 6.4),
    (7.68, '3', 'v8_25.5.jpg', 'T-SHIRT TOKYO', 'green', 8.72),
    (10.16, '2', 'v8_13.jpg', 'JOGGING IMPRIMÉ', 'red', 11.2),
    (12.36, '1', 'v6_4.jpg', 'DOUDOUNE SANS MANCHES', 'gold', 13.68),
]


def render(t):
    sh = (0, 0)
    if t < 2.4:
        img, d = G.frame('blue', t)
        big(img, 'TOP 5', 540, 1000, 300, WHT, BLU, scale=pop(t, 0.08, 0.25, 0.3))
        tag(img, 'LES PLUS DEMANDÉES', 540, 1300, 60, YEL, BLK, scale=pop(t, 1.0), angle=-3)
        glowc = BLU
    elif t < 15.01:
        r = [x for x in RANKS if t >= x[0]][-1]
        st, n, nm, lab, th, rv = r
        img, d = G.frame(th, t)
        glowc = THEMES[th][3]
        big(img, 'N°' + n, 540, 580, 170, WHT, glowc, scale=pop(t, st, 0.2, 0.4), angle=-6)
        if t >= rv - 0.15:
            paste(img, card_c(nm, 470), 540, 1200, scale=pop(t, rv - 0.15, 0.25), angle=3 if int(n) % 2 else -3)
            tag(img, lab, 540, 1700, 62, YEL if n != '1' else WHT, BLK, scale=pop(t, rv + 0.1), angle=-2)
        if n == '1' and t >= 13.68:
            sh = PX.shake_amt(t, 13.68, 0.3, 14)
        # progress dots
        for i in range(5):
            on = 5 - i <= 5 - int(n) + 1
            x = 340 + i * 100
            d.ellipse([x - 16, 1830 - 16, x + 16, 1830 + 16], fill=(YEL if on else (255, 255, 255, 70)))
    else:
        img, d = G.frame('gold', t)
        glowc = YEL
        for i, (st, n, nm, lab, th, rv) in enumerate(RANKS):
            x = [200, 540, 880, 370, 710][i]
            y = [860, 860, 860, 1380, 1380][i]
            s0 = 15.01 + i * 0.12
            paste(img, card_c(nm, 250), x, y, scale=pop(t, s0, 0.2), angle=[-4, 2, 5, -2, 3][i])
            tag(img, n, x - 100, y - 200, 56, YEL, BLK, scale=pop(t, s0 + 0.05))
        if t >= 17.52:
            tag(img, 'COMMENTE SON NUMÉRO', 540, 1760, 62, WHT, BLK, scale=pop(t, 17.52, 0.2, 0.4), angle=-3)

    captions(img, t, PH, 300, 92, glowc, HL)
    for st, *_ in RANKS:
        flash(img, t, st)
    flash(img, t, 15.01)
    return finish(img, sh)


def plan():
    ev(0.0, 'slam'); ev(1.0, 'pop')
    for st, n, nm, lab, th, rv in RANKS:
        ev(st - 0.1, 'whoosh'); ev(st, 'tick'); ev(rv - 0.15, 'pop' if n != '1' else 'crit')
    ev(13.7, 'sparkle')
    for i in range(5): ev(15.01 + i * 0.12, 'pop')
    ev(17.52, 'menu')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
