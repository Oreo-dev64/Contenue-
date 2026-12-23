"""Video 23: 'Tu sais ou finissent les invendus des magasins ?' - pedagogic, glow style + real footage."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gengine import *

NAME = 'invendus'
DUR = 16.8
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME, {'UN UN': '1:1'}))
G = Glow(['blue', 'gold', 'red'])
HL = {'INVENDUS': YEL, 'TROP.': RED, 'ENTIERS,': YEL, 'EUROPE.': YEL, 'DESTOCKAGE.': YEL, 'VRAI': GRN,
      'NIKE,': GRN, 'ÉTIQUETTES.': GRN, 'FLOCO': RED, '1:1.': RED, 'ABONNE-TOI,': YEL}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
FLOCO = PX.char_img('floco', 'idle', 18)


def bars(img, d, t):
    base = 1600
    for i, (lab, val, col, t0) in enumerate((('PRODUIT', 1.0, YEL, 3.28), ('VENDU', 0.62, GRN, 3.64))):
        x = 330 + i * 420
        k = ease_out((t - t0) / 0.5) if t >= t0 else 0
        h = 760 * val * k
        d.rounded_rectangle([x - 110, base - h, x + 110, base], 18, fill=col)
        tag(img, lab, x, base + 70, 50, WHT, BLK)
    if t >= 4.0:
        k = ease_out((t - 4.0) / 0.3)
        y0 = base - 760; y1 = base - 760 * 0.62
        d.rectangle([640, y0, 860, y1], outline=RED, width=8)
        tag(img, 'SURPLUS', 750, (y0 + y1) / 2, 50, RED, WHT, scale=k, angle=-4)


def render(t):
    sh = (0, 0)
    if t < 2.4:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v8a', t, 0, start=0), zoom=1.05, dim=0.35)
        shade_top_bottom(img)
        big(img, '?', 540, 1150, 420, WHT, BLU, scale=pop(t, 0.6, 0.25, 0.4))
        glowc = BLU
    elif t < 4.56:
        img, d = G.frame('blue', t)
        tag(img, 'CHAQUE SAISON', 540, 620, 60, YEL, BLK, scale=pop(t, 2.4), angle=-3)
        bars(img, d, t)
        glowc = BLU
    elif t < 7.68:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v2lot', t, 4.56, start=40), zoom=1.04 + 0.02 * (t - 4.56))
        shade_top_bottom(img)
        tag(img, 'LOTS ENTIERS', 540, 640, 70, YEL, BLK, scale=pop(t, 5.96), angle=-3) if t >= 5.96 else None
        if t >= 6.72:
            tag(img, 'PARTOUT EN EUROPE', 540, 1560, 62, WHT, BLK, scale=pop(t, 6.72), angle=2)
        glowc = YEL
    elif t < 9.23:
        img, d = G.frame('gold', t)
        big(img, 'DESTOCKAGE', 540, 1050, 160, WHT, YEL, scale=pop(t, 8.36, 0.2, 0.4))
        if t >= 8.36: sh = PX.shake_amt(t, 8.36, 0.25, 12)
        glowc = YEL
    elif t < 11.92:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v6vest', t, 9.23, start=150), zoom=1.06)
        shade_top_bottom(img)
        tag(img, 'DU VRAI NIKE', 540, 640, 70, GRN, BLK, scale=pop(t, 9.32), angle=-3)
        if t >= 10.2:
            tag(img, 'VRAIES ÉTIQUETTES', 540, 1560, 62, WHT, BLK, scale=pop(t, 10.2), angle=2)
        glowc = GRN
    elif t < 14.43:
        img, d = G.frame('red', t)
        paste(img, FLOCO, 300, 1180, scale=pop(t, 12.67, 0.2))
        tag(img, 'FLOCO', 300, 830, 54, RED, WHT, scale=pop(t, 12.8))
        if t >= 13.12:
            paste(img, fake_card(380), 760, 1150, scale=pop(t, 13.12, 0.25), angle=5)
        if t >= 13.68:
            tag(img, '1:1', 760, 1520, 90, RED, WHT, scale=pop(t, 13.68, 0.15, 0.5), angle=-6)
        glowc = RED
    else:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v8b', t, 14.43, start=30), zoom=1.04, dim=0.2)
        shade_top_bottom(img)
        tag(img, 'ABONNE-TOI', 540, 1200, 90, RED, WHT, scale=pop(t, 14.43, 0.2, 0.4), angle=-3)
        if t >= 15.6:
            tag(img, 'PROCHAINS LOTS', 540, 1400, 60, WHT, BLK, scale=pop(t, 15.6), angle=2)
        glowc = YEL

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (2.4, 4.56, 7.68, 9.23, 14.43): flash(img, t, s_)
    flash(img, t, 11.92, (255, 40, 70))
    return finish(img, sh)


def plan():
    ev(0.6, 'blip', pitch=0.8); ev(2.4, 'whoosh'); ev(3.28, 'drain'); ev(3.64, 'drain'); ev(4.0, 'alarm')
    ev(4.56, 'whoosh'); ev(5.96, 'pop'); ev(6.72, 'pop'); ev(7.68, 'sparkle'); ev(8.36, 'slam')
    ev(9.23, 'whoosh'); ev(9.32, 'pop'); ev(10.2, 'pop'); ev(11.92, 'ko'); ev(12.67, 'pop'); ev(13.12, 'pop')
    ev(13.68, 'slam'); ev(14.43, 'menu'); ev(15.6, 'pop')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
