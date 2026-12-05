"""Video 19: 'POV : t'ouvres le carton' - glow style + real unboxing footage."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gengine import *

NAME = 'carton'
DUR = 17.6
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['blue', 'purple', 'gold'])
HL = {'POV': YEL, 'CARTON,': YEL, 'NIKE': YEL, 'RUNNING.': YEL, 'NIKE.': YEL, 'SQUELETTE.': GRN,
      'AUTHENTIQUE,': GRN, 'LOTERIE...': PINK, 'CHAQUE': GRN, 'FOIS.': GRN}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
MAXF = 205  # stop before the phone appears at the end of the clip


def box_footage(t, t0, start, zoom0=1.0):
    img = Image.new('RGBA', (W, H))
    i = min(MAXF, start + int((t - t0) * FPS))
    fullscreen(img, clip('v1box', 0, 0, start=i), zoom=zoom0 + 0.02 * (t - t0))
    shade_top_bottom(img)
    return img


def render(t):
    sh = (0, 0)
    if t < 4.0:
        img = box_footage(t, 0, 0)
        tag(img, 'POV', 540, 640, 80, YEL, BLK, scale=pop(t, 0.12, 0.2, 0.4), angle=-4)
        if t >= 2.32:
            big(img, '???', 540, 1560, 170, WHT, BLU, scale=pop(t, 2.32, 0.2, 0.4))
        glowc = BLU
    elif t < 8.12:
        img, d = G.frame('blue', t)
        first = t < 6.28
        n, t0, nm, lab = ('1', 4.0, 'v8_20.jpg', 'NIKE RUNNING') if first else ('2', 6.28, 'v6_9.jpg', 'ENCORE NIKE')
        tag(img, 'ARTICLE ' + n, 540, 620, 64, WHT, BLK, scale=pop(t, t0, 0.2, 0.4), angle=-3)
        tr = 5.28 if first else 7.24
        if t >= tr:
            paste(img, card_c(nm, 470), 540, 1150, scale=pop(t, tr, 0.25), angle=(-3 if first else 3))
            tag(img, lab, 540, 1640, 66, YEL, BLK, scale=pop(t, tr + 0.1), angle=2)
        else:
            # closed card spinning
            k = (t - t0) * 6
            w = abs(math.cos(k))
            paste(img, card(Image.new('RGBA', (300, 500), (40, 50, 90, 255)), 300).resize(
                (max(2, int(336 * w)), 540)), 540, 1150)
            big(img, '?', 540, 1150, 150, WHT, BLU)
        glowc = BLU
    elif t < 11.41:
        img, d = G.frame('gold', t)
        if t < 9.32:
            k = (t - 8.12) / 1.2
            big(img, 'ET LÀ...', 540, 1100, 170, WHT, YEL, scale=1 + 0.15 * k)
            sh = (int(math.sin(t * 70) * 6 * k), 0)
        else:
            paste(img, hero_cut(), 540, 1150, scale=pop(t, 9.32, 0.3) * 0.95, angle=-2)
            tag(img, 'IMPRIMÉ SQUELETTE', 540, 1720, 66, GRN, BLK, scale=pop(t, 10.56), angle=-3)
            sh = PX.shake_amt(t, 9.32, 0.3, 14)
        glowc = YEL
    elif t < 13.52:
        img = box_footage(t, 11.41, 120, 1.08)
        tag(img, 'AUTHENTIQUE', 540, 640, 70, GRN, BLK, scale=pop(t, 11.76), angle=-3)
        if t >= 12.52:
            tag(img, 'SORTI DES MAGASINS', 540, 1560, 62, WHT, BLK, scale=pop(t, 12.52), angle=2)
        glowc = GRN
    else:
        img, d = G.frame('purple', t)
        # slot machine: 3 reels that land on the 3 pieces
        names = ['v8_20.jpg', 'v6_9.jpg', 'v8_27.jpg']
        for i, nm in enumerate(names):
            x = 220 + i * 320
            stop = 14.6 + i * 0.4
            if t < stop:
                j = int(t * 14 + i * 3) % 3
                paste(img, card_c(names[j], 240), x, 1100 + int((t * 2000) % 160) - 80)
            else:
                paste(img, card_c(nm, 240), x, 1100, scale=pop(t, stop, 0.2, 0.2))
        d.rectangle([40, 860, 1040, 870], fill=YEL); d.rectangle([40, 1340, 1040, 1350], fill=YEL)
        if t >= 15.89:
            tag(img, 'GAGNÉ À CHAQUE FOIS', 540, 1560, 68, GRN, BLK, scale=pop(t, 15.89, 0.2, 0.4), angle=-3)
        big(img, 'LOTERIE', 540, 680, 150, WHT, (190, 110, 255), scale=pop(t, 14.48, 0.2, 0.3))
        glowc = (190, 110, 255)

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (4.0, 9.32, 13.52):
        flash(img, t, s_)
    return finish(img, sh)


def plan():
    ev(0.0, 'whoosh'); ev(0.12, 'pop'); ev(2.32, 'blip', pitch=0.8)
    ev(4.0, 'whoosh'); ev(5.28, 'crit'); ev(6.28, 'whoosh'); ev(7.24, 'crit')
    for i in range(8): ev(8.2 + i * 0.14, 'tick')
    ev(9.32, 'slam'); ev(9.35, 'sparkle'); ev(10.56, 'pop'); ev(11.41, 'whoosh'); ev(11.76, 'pop'); ev(12.52, 'pop')
    ev(13.52, 'menu')
    for i in range(10): ev(13.6 + i * 0.12, 'tick')
    for i in range(3): ev(14.6 + i * 0.4, 'pop')
    ev(15.89, 'sparkle')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
