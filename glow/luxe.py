"""Video 21: 'Tout le monde croit qu'on fait que du Nike. Erreur.' - luxe arrival, glow style + real photos."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gengine import *

NAME = 'luxe'
DUR = 17.6
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['blue', 'red', 'gold'])
HL = {'ERREUR.': RED, 'LOUIS': WHT, 'VUITTON.': WHT, 'LUXE,': YEL, 'MONTRES.': YEL, 'AUTHENTIQUE.': GRN,
      'MARCHÉ,': RED, 'FILS': YEL}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
FLOCO = PX.char_img('floco', 'idle', 22)


def market_bag(img, cx, cy, s=1.0):
    b = Image.new('RGBA', (300, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(b)
    d.arc([90, 0, 210, 120], 180, 360, fill=(40, 40, 60), width=14)
    d.rectangle([20, 60, 280, 330], fill=WHT)
    for i in range(0, 260, 52):
        for j in range(0, 270, 54):
            if (i // 52 + j // 54) % 2 == 0:
                d.rectangle([20 + i, 60 + j, 20 + i + 52, 60 + j + 54], fill=(40, 90, 200))
    d.rectangle([20, 60, 280, 330], outline=(20, 20, 30), width=6)
    paste(img, b, cx, cy, scale=s, angle=-8)


def render(t):
    sh = (0, 0)
    if t < 3.04:
        img, d = G.frame('blue' if t < 2.24 else 'red', t)
        paste(img, card_c('v8_20.jpg', 380), 540, 1150, scale=pop(t, 0.1, 0.25), angle=-3)
        tag(img, 'QUE DU NIKE ?', 540, 680, 66, WHT, BLK, scale=pop(t, 0.6), angle=-3)
        if t >= 2.24:
            cross(img, 540, 1150, 520, (t - 2.24) / 0.3)
            big(img, 'ERREUR', 540, 1620, 170, WHT, RED, scale=pop(t, 2.24, 0.15, 0.5), angle=-4)
            sh = PX.shake_amt(t, 2.24, 0.3, 16)
        glowc = BLU if t < 2.24 else RED
    elif t < 7.52:
        img, d = G.frame('gold', t)
        glowc = YEL
        tag(img, 'NOUVEL ARRIVAGE', 540, 640, 64, YEL, BLK, scale=pop(t, 3.04, 0.2, 0.4), angle=-3)
        if t < 5.76:
            paste(img, card(still('lv_bag.jpg'), 640), 540, 1180, scale=pop(t, 4.08, 0.25), angle=-2)
            if t >= 5.04:
                annotation(img, d, 'BOÎTE', 330, 1050, 230, 1650, (t - 5.04) / 0.4)
        else:
            paste(img, card(still('lv_dust.jpg'), 640), 540, 1180, scale=pop(t, 5.76, 0.25), angle=2)
            tag(img, 'DUST BAG', 300, 1620, 56, WHT, BLK, scale=pop(t, 5.9), angle=-4)
            if t >= 6.64:
                tag(img, 'BANDOULIÈRE', 760, 1700, 56, WHT, BLK, scale=pop(t, 6.64), angle=3)
    elif t < 11.32:
        img, d = G.frame('gold', t)
        glowc = YEL
        tag(img, "ET C'EST PAS TOUT", 540, 640, 60, WHT, BLK, scale=pop(t, 7.52, 0.2, 0.4), angle=-3)
        if t < 8.53:
            big(img, '+', 540, 1150, 300, WHT, YEL, scale=1 + 0.1 * math.sin(t * 12))
        if t >= 8.53:
            paste(img, card(still('sneakers.jpg'), 820), 540, 1100, scale=pop(t, 8.53, 0.25), angle=-2)
            tag(img, 'SNEAKERS DE LUXE', 380, 1450, 58, YEL, BLK, scale=pop(t, 8.7), angle=2)
        if t >= 9.68:
            tag(img, 'MAROQUINERIE', 330, 1600, 52, WHT, BLK, scale=pop(t, 9.68), angle=-3)
        if t >= 10.64:
            paste(img, card(still('watch.jpg'), 420), 800, 1690, scale=pop(t, 10.64, 0.25), angle=6)
    elif t < 13.96:
        img, d = G.frame('gold', t)
        glowc = GRN
        for i, (nm, x, y, w, a) in enumerate((('lv_bag.jpg', 300, 900, 420, -6), ('sneakers.jpg', 780, 880, 460, 5),
                                              ('lv_dust.jpg', 330, 1330, 380, 4), ('watch.jpg', 770, 1320, 400, -4))):
            paste(img, card(still(nm), w), x, y, scale=pop(t, 11.32 + i * 0.1, 0.2) * 0.95, angle=a)
        tag(img, 'DESTOCKAGE', 540, 1640, 70, YEL, BLK, scale=pop(t, 11.44), angle=-3)
        if t >= 12.4:
            tag(img, 'AUTHENTIQUE', 540, 1770, 66, GRN, BLK, scale=pop(t, 12.4), angle=2)
    else:
        img, d = G.frame('red', t)
        glowc = RED
        paste(img, FLOCO, 380, 1200, dy=0) if False else paste(img, FLOCO, 380, 1200, scale=pop(t, 13.96, 0.2))
        tag(img, 'FLOCO', 380, 820, 56, RED, WHT, scale=pop(t, 14.08))
        if t >= 15.68:
            market_bag(img, 760, 1280, pop(t, 15.68, 0.2, 0.4))
            tag(img, 'SAC DU MARCHÉ', 760, 1540, 56, WHT, BLK, scale=pop(t, 15.9), angle=4)
        sh = bip(img, t, 17.0) if t >= 17.0 else sh

    captions(img, t, PH, 300, 92, glowc, HL)
    flash(img, t, 3.04); flash(img, t, 13.96, (255, 40, 70))
    return finish(img, sh)


def plan():
    ev(0.1, 'pop'); ev(0.6, 'pop'); ev(2.24, 'ko'); ev(3.04, 'sparkle'); ev(4.08, 'crit'); ev(5.04, 'tick')
    ev(5.76, 'pop'); ev(6.64, 'pop'); ev(7.52, 'whoosh'); ev(8.53, 'pop'); ev(9.68, 'pop'); ev(10.64, 'pop')
    for i in range(4): ev(11.32 + i * 0.1, 'pop')
    ev(12.4, 'sparkle'); ev(13.96, 'slam'); ev(15.68, 'fall')
    ev(17.0, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
