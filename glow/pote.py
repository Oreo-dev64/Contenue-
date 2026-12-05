"""Video 33: 'Ton pote : le destockage c'est que des vieux trucs' - glow style + real footage."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *

gengine.VO_DIR = os.path.join(SCR, 'dl_vo6')
NAME = 'pote'
DUR = 13.0
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['red', 'gold', 'blue'])
HL = {'DESTOCKAGE,': YEL, 'VIEUX': RED, 'TRUCS.': RED, 'NIKE': YEL, 'RUNNING.': YEL, 'TRAIL.': YEL,
      'DOUDOUNE.': YEL, 'ÉTIQUETÉ.': GRN, 'M': YEL}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
PX.PALETTES['pote'] = {'k': (20, 18, 30), 'H': (30, 30, 40), 's': (170, 120, 90), 'e': (20, 18, 30),
                       'm': (150, 70, 60), 'W': (60, 120, 200), 'n': (255, 214, 64)}
POTE = PX.char_img('pote', 'idle', 20)
POTE2 = PX.char_img('pote', 'point', 20)
ITEMS = [(4.72, 'v8_20.jpg', 'NIKE RUNNING'), (5.64, 'v8_27.jpg', 'VESTE TRAIL'), (6.6, 'v6_4.jpg', 'DOUDOUNE')]


def render(t):
    sh = (0, 0)
    if t < 3.18:
        img, d = G.frame('red', t)
        glowc = RED
        paste(img, POTE, 540, 1250, scale=pop(t, 0.08, 0.2))
        tag(img, 'TON POTE', 540, 860, 60, WHT, BLK, scale=pop(t, 0.2))
        if t >= 1.04:
            tag(img, '« QUE DES VIEUX TRUCS »', 540, 1640, 60, RED, WHT, scale=pop(t, 1.04), angle=-3)
    elif t < 4.72:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v1box', t, 3.18, start=40), zoom=1.05)
        shade_top_bottom(img)
        glowc = BLU
        tag(img, "J'OUVRE LE CARTON", 540, 1560, 64, YEL, BLK, scale=pop(t, 3.6), angle=-3)
    elif t < 8.21:
        img, d = G.frame('gold', t)
        glowc = YEL
        cur = [x for x in ITEMS if t >= x[0]]
        for i, (s_, nm, lab) in enumerate(cur):
            last = i == len(cur) - 1
            if last:
                paste(img, card_c(nm, 480), 540, 1130, scale=pop(t, s_, 0.2), angle=[-3, 3, -2][i])
                tag(img, lab, 540, 1650, 66, YEL, BLK, scale=pop(t, s_ + 0.1), angle=2)
        if t >= 7.52:
            tag(img, 'TOUT ÉTIQUETÉ', 540, 640, 70, GRN, BLK, scale=pop(t, 7.52, 0.2, 0.4), angle=-4)
    elif t < 10.62:
        img, d = G.frame('blue', t)
        glowc = BLU
        paste(img, POTE, 540, 1250)
        tag(img, '2 MINUTES APRÈS', 540, 860, 60, WHT, BLK, scale=pop(t, 9.48, 0.2, 0.4), angle=-3)
        for i in range(3):
            y = 1080 + ((t * 300 + i * 60) % 180)
            d.ellipse([700 + i * 20, y, 724 + i * 20, y + 34], fill=(120, 200, 255))
    else:
        img, d = G.frame('gold', t)
        glowc = YEL
        paste(img, POTE2, 300, 1350, scale=1.0)
        big(img, "T'EN AS EN M ?", 600, 980, 140, WHT, YEL, scale=pop(t, 11.41, 0.2, 0.4), angle=-4)
        paste(img, card_c('v6_4.jpg', 300), 800, 1450, scale=pop(t, 10.8, 0.2), angle=6)

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (3.18, 4.72, 8.21, 10.62): flash(img, t, s_)
    return finish(img, sh)


def plan():
    ev(0.08, 'pop'); ev(1.04, 'blip', pitch=0.7); ev(3.18, 'whoosh'); ev(3.6, 'pop')
    for s_, nm, lab in ITEMS: ev(s_, 'pop')
    ev(7.52, 'sparkle'); ev(8.21, 'whoosh'); ev(9.48, 'tick'); ev(10.62, 'crit'); ev(11.41, 'slam')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
