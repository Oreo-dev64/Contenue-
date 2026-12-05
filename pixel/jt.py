"""Video 15: 'Flash info : un gros floco repere a Chatelet' - JT parody, pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 16.6
VO = os.path.join(SCR, 'dl_vo5', 'jt.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'jt.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

ST = os.path.join(SCR, 'stills')
FAKE = polaroid(fake_photo(), 300)
REAL = polaroid(Image.open(os.path.join(ST, 'v8_20.jpg')).convert('RGBA'), 330)
REAL2 = polaroid(Image.open(os.path.join(ST, 'v6_9.jpg')).convert('RGBA'), 260)
TICK = "  FLOCO EN FUITE   ***   SWOOSH A L'ENVERS SIGNALE   ***   ARRIVAGE NIKE RUNNING   ***   DU VRAI, SORTI DES MAGASINS   ***"
TV = (100, 470, 980, 1080)


def tv(img, d, t, theme_col):
    x0, y0, x1, y1 = TV
    d.rectangle([x0 - 12, y0 - 12, x1 + 12, y1 + 12], fill=BLK)
    d.rectangle([x0, y0, x1, y1], fill=theme_col)
    for y in range(y0, y1, 8):
        d.line([(x0, y), (x1, y)], fill=(0, 0, 0, 40), width=2)


def live(d, t, label='EN DIRECT'):
    x0, y0 = TV[0] + 20, TV[1] + 20
    w = text_width(label, 5) + 70
    d.rectangle([x0, y0, x0 + w, y0 + 56], fill=RED)
    if int(t * 2) % 2 == 0:
        d.ellipse([x0 + 14, y0 + 16, x0 + 38, y0 + 40], fill=WHT)
    draw_text(d, x0 + 52, y0 + 12, label, 5, WHT)


def desk(img, d, t):
    place(img, char_img('girl', 'point' if 9.04 <= t < 13.4 else 'idle', 11), 300, 1470, dy=bounce(t, 2, 3))
    d.rectangle([60, 1440, 1020, 1620], fill=(30, 40, 90))
    d.rectangle([60, 1440, 1020, 1460], fill=CYAN)
    draw_text_c(d, 700, 1500, 'JT DES FLOCOS', 7, WHT)


def lower_third(img, d, t, title):
    d.rectangle([0, 1640, W, 1760], fill=RED)
    d.rectangle([0, 1640, 260, 1760], fill=WHT)
    draw_text_c(d, 130, 1676, 'FLASH', 7, RED)
    draw_text(d, 290, 1680, title, 5, WHT)
    d.rectangle([0, 1760, W, 1840], fill=BLK)
    w = text_width(TICK, 5)
    x = -((t * 260) % w)
    draw_text(d, int(x), 1782, TICK, 5, YEL)
    draw_text(d, int(x + w), 1782, TICK, 5, YEL)


def tape(d, y, t, ang=0.0):
    pts = []
    for i in range(0, W + 120, 120):
        c = YEL if (i // 120 + int(t * 4)) % 2 == 0 else BLK
        d.polygon([(i - 120, y + ang * i), (i, y + ang * i), (i - 40, y + 70 + ang * i), (i - 160, y + 70 + ang * i)], fill=c)


def render(t):
    theme = 'gold' if 9.04 <= t < 13.4 else ('red' if 7.0 <= t < 9.04 else 'blue')
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if theme == 'gold':
        sunburst(img, t, 540, 780, 0.45, tint=(255, 220, 120))

    tv(img, d, t, (20, 26, 50) if theme != 'gold' else (60, 46, 20))
    cx, cy = 540, 780
    if t < 1.04:
        big3d(img, 'FLASH INFO', cx, cy, 14, YEL, shade=(150, 20, 40), scale=pop(t, 0.0, 0.18, 0.4))
        sh = shake_amt(t, 0.0, 0.25, 12)
    elif t < 3.76:
        live(d, t)
        place(img, char_img('floco', 'idle', 8), cx - 60, 1040, dy=bounce(t, 3, 4))
        name_tag(img, 'GROS FLOCO', cx - 60, 1040 - 230)
        sticker(img, 'CHATELET', cx + 240, 620, 7, BLK, WHT, angle=6, scale=pop(t, 3.0))
        # suspect frame
        k = int(t * 3) % 2
        d.rectangle([cx - 230, 700, cx + 110, 1060], outline=RED if k else WHT, width=6)
    elif t < 7.0:
        live(d, t, 'TEMOINS')
        paste(img, FAKE, cx - 160, 790, scale=pop(t, 3.76, 0.2), angle=-4)
        if t >= 5.09:
            sticker(img, "SWOOSH A L'ENVERS", cx + 200, 640, 6, RED, WHT, angle=5, scale=pop(t, 5.09))
        if t >= 6.08:
            sticker(img, 'COULEURS DELAVEES', cx + 190, 920, 6, GREY, BLK, angle=-4, scale=pop(t, 6.08))
    elif t < 9.04:
        live(d, t, 'ALERTE')
        tape(d, 560, t, 0.06); tape(d, 900, t, -0.05)
        stamp(img, 'NE PAS APPROCHER', cx, 780, 8, RED, angle=-6, scale=pop(t, 7.64, 0.15, 0.5))
        if 7.64 <= t < 7.9: sh = shake_amt(t, 7.64, 0.25, 12)
    elif t < 13.4:
        live(d, t, 'CHEZ NOUS')
        paste(img, REAL, cx - 170, 790, scale=pop(t, 10.4, 0.2), angle=-4)
        if t >= 10.88:
            paste(img, REAL2, cx + 230, 820, scale=pop(t, 10.88, 0.2), angle=5)
        if t >= 11.72:
            sticker(img, 'DU VRAI', cx + 220, 590, 9, GRN, BLK, angle=-6, scale=pop(t, 11.72))
        if t >= 12.44:
            sticker(img, 'SORTI DES MAGASINS', cx, 1010, 6, WHT, BLK, angle=2, scale=pop(t, 12.44))
    else:
        live(d, t, 'EN FUITE')
        x = cx + 500 - ((t - 13.4) * 520) % 1200
        place(img, char_img('floco', 'idle', 8, flip=True), x, 1040, dy=-int(abs(math.sin(t * 12)) * 16))
        stamp(img, 'EN FUITE', cx, 700, 12, RED, angle=-8, scale=pop(t, 14.24, 0.15, 0.5))
        if t >= 15.88:
            sticker(img, 'BIP', cx, 900, 16, BLK, WHT, angle=-4, scale=pop(t, 15.88, 0.12, 0.4))
            sh = shake_amt(t, 15.88, 0.25, 10)

    desk(img, d, t)
    titles = [(0, 'UN GROS FLOCO REPERE'), (3.76, 'LES TEMOINS SONT FORMELS'), (7.0, 'RESTEZ A DISTANCE'),
              (9.04, 'ARRIVAGE NIKE RUNNING'), (13.4, 'LE FLOCO TOUJOURS EN FUITE')]
    title = [s for s0, s in titles if t >= s0][-1]
    lower_third(img, d, t, title)

    caption(img, d, t, 0.0, 'FLASH INFO.', 11, 196, {'INFO.': RED}, cps=60, end=1.02)
    caption(img, d, t, 1.04, 'UN GROS FLOCO REPERE A CHATELET', 8, 196, {'FLOCO': YEL}, end=3.74)
    caption(img, d, t, 3.76, "SWOOSH A L'ENVERS, COULEURS DELAVEES", 8, 196, {'SWOOSH': RED}, end=6.98)
    caption(img, d, t, 7.0, "NE PAS S'APPROCHER.", 9, 196, end=9.02)
    caption(img, d, t, 9.04, 'CHEZ NOUS : NIKE RUNNING, DU VRAI', 8, 196, {'VRAI': GRN, 'VRAI,': GRN}, end=13.38)
    caption(img, d, t, 13.4, 'LE FLOCO ? EN FUITE, CE FILS DE', 8, 196, {'FILS': YEL})

    if t < 0.12 or 9.04 <= t < 9.16: overlay(img, WHT, 160)
    return finish(img, sh)


def plan():
    ev(0.0, 'alarm'); ev(0.08, 'slam'); ev(1.04, 'whoosh'); ev(3.0, 'pop')
    ev(3.76, 'whoosh'); ev(3.8, 'pop'); ev(5.09, 'pop'); ev(6.08, 'pop')
    ev(7.0, 'alarm'); ev(7.64, 'slam')
    ev(9.04, 'sparkle'); ev(10.4, 'pop'); ev(10.88, 'pop'); ev(11.72, 'crit'); ev(12.44, 'pop')
    ev(13.4, 'whoosh'); ev(14.24, 'slam')
    for i in range(5): ev(13.5 + i * 0.4, 'tick')
    ev(15.88, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
