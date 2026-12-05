"""Video 32: 'Je trie un lot avec toi' - glow style + real footage and stills."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *

gengine.VO_DIR = os.path.join(SCR, 'dl_vo6')
NAME = 'tri'
DUR = 15.3
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['blue', 'red', 'gold'])
HL = {'NIKE': YEL, 'RUNNING.': YEL, 'TRAIL.': YEL, 'MANCHES.': YEL, 'FLOCOS': RED, 'VIDE.': RED, 'ZÉRO.': RED,
      'VRAI,': GRN, 'MAGASINS.': GRN}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
PILES = [(1.68, '1', ['v8_39.jpg', 'v8_9.jpg', 'v8_20.jpg'], 'JOGGINGS', 2.6),
         (4.08, '2', ['v8_32.jpg', 'v8_22.5.jpg', 'v8_27.jpg'], 'VESTES TRAIL', 5.08),
         (6.13, '3', ['v6_11.jpg', 'v6_6.jpg', 'v6_4.jpg'], 'DOUDOUNES', 7.04)]
X = [200, 540, 880]


def pile(img, t, i, scale=1.0):
    st, n, names, lab, ta = PILES[i]
    for j, nm in enumerate(names):
        s0 = ta + j * 0.18
        if t >= s0:
            paste(img, card_c(nm, 270), X[i] + (j - 1) * 14, 1100 - j * 26, scale=pop(t, s0, 0.2) * scale,
                  angle=[-6, 4, -2][j])
    tag(img, n, X[i], 760, 60, YEL, BLK, scale=pop(t, st) * scale)
    if t >= ta:
        tag(img, lab, X[i], 1390, 40, WHT, BLK, scale=pop(t, ta + 0.2) * scale)


def render(t):
    sh = (0, 0)
    if t < 1.68:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v8a', t, 0, start=0), zoom=1.02 + 0.02 * t)
        shade_top_bottom(img)
        tag(img, 'TRI DU LOT', 540, 1500, 80, YEL, BLK, scale=pop(t, 0.1, 0.2, 0.4), angle=-3)
        glowc = YEL
    elif t < 8.28:
        img, d = G.frame('blue', t)
        glowc = BLU
        for i in range(3):
            if t >= PILES[i][0]: pile(img, t, i)
    elif t < 10.92:
        img, d = G.frame('red', t)
        glowc = RED
        for i in range(3): pile(img, t, i, 0.75)
        d.rounded_rectangle([290, 1450, 790, 1800], 30, outline=RED, width=10)
        tag(img, 'PILE FLOCOS', 540, 1450, 52, RED, WHT, scale=pop(t, 8.48))
        if t >= 9.52:
            big(img, 'VIDE', 540, 1620, 140, WHT, RED, scale=pop(t, 9.52, 0.2, 0.4), angle=-5)
            sh = PX.shake_amt(t, 9.52, 0.25, 10)
        if t >= 10.2:
            big(img, '0', 860, 1620, 160, YEL, YEL, scale=pop(t, 10.2, 0.2, 0.4))
    elif t < 13.36:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v8c', t, 10.92, start=30), zoom=1.04)
        shade_top_bottom(img)
        glowc = GRN
        tag(img, 'QUE DU VRAI', 540, 640, 76, GRN, BLK, scale=pop(t, 11.04, 0.2, 0.4), angle=-3)
        if t >= 11.72:
            tag(img, 'SORTI DES MAGASINS', 540, 1560, 60, WHT, BLK, scale=pop(t, 11.72), angle=2)
    else:
        img, d = G.frame('gold', t)
        glowc = YEL
        for i in range(3): pile(img, t, i)
        n = int((t - 13.36) * 6) % 3
        d.polygon([(X[n] - 40, 1480), (X[n] + 40, 1480), (X[n], 1540)], fill=YEL)
        tag(img, 'QUELLE PILE ?', 540, 1680, 80, YEL, BLK, scale=pop(t, 13.36, 0.2, 0.4), angle=-3)

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (1.68, 10.92, 13.36): flash(img, t, s_)
    flash(img, t, 8.28, (255, 40, 70))
    return finish(img, sh)


def plan():
    ev(0.1, 'pop')
    for st, n, names, lab, ta in PILES:
        ev(st, 'menu')
        for j in range(3): ev(ta + j * 0.18, 'pop')
    ev(8.28, 'alarm'); ev(8.48, 'pop'); ev(9.52, 'ko'); ev(10.2, 'slam'); ev(10.92, 'sparkle'); ev(11.72, 'pop')
    ev(13.36, 'menu')
    for i in range(6): ev(13.4 + i * 0.17, 'tick')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
