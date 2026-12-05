"""Video 13: 'Le GPS anti-floco' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 17.7
VO = os.path.join(SCR, 'dl_vo5', 'gps.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'gps.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

REAL = polaroid(load_photo('hero'), 300)


def road(d, t, speed=1.0):
    d.polygon([(470, HORIZON), (610, HORIZON), (1060, H), (20, H)], fill=(60, 62, 74))
    d.polygon([(470, HORIZON), (490, HORIZON), (90, H), (20, H)], fill=WHT)
    d.polygon([(590, HORIZON), (610, HORIZON), (1060, H), (990, H)], fill=WHT)
    off = (t * 3 * speed) % 1
    for i in range(8):
        k0 = ((i + off) / 8) ** 2; k1 = ((i + off + 0.45) / 8) ** 2
        y0 = HORIZON + (H - HORIZON) * k0; y1 = HORIZON + (H - HORIZON) * k1
        w0 = 4 + 18 * k0; w1 = 4 + 18 * k1
        d.polygon([(540 - w0, y0), (540 + w0, y0), (540 + w1, y1), (540 - w1, y1)], fill=YEL)


def arrow_icon(d, cx, cy, kind, col=WHT, s=1.0):
    if kind == 'up':
        d.polygon([(cx, cy - 50 * s), (cx + 40 * s, cy), (cx + 16 * s, cy), (cx + 16 * s, cy + 50 * s),
                   (cx - 16 * s, cy + 50 * s), (cx - 16 * s, cy), (cx - 40 * s, cy)], fill=col)
    elif kind == 'uturn':
        d.rectangle([cx + 10 * s, cy - 30 * s, cx + 34 * s, cy + 50 * s], fill=col)
        d.rectangle([cx - 34 * s, cy - 30 * s, cx + 34 * s, cy - 6 * s], fill=col)
        d.rectangle([cx - 34 * s, cy - 30 * s, cx - 10 * s, cy + 20 * s], fill=col)
        d.polygon([(cx - 56 * s, cy + 14 * s), (cx + 12 * s, cy + 14 * s), (cx - 22 * s, cy + 56 * s)], fill=col)
    elif kind == 'warn':
        d.polygon([(cx, cy - 50 * s), (cx + 56 * s, cy + 46 * s), (cx - 56 * s, cy + 46 * s)], fill=YEL)
        d.rectangle([cx - 6 * s, cy - 20 * s, cx + 6 * s, cy + 18 * s], fill=BLK)
        d.rectangle([cx - 6 * s, cy + 26 * s, cx + 6 * s, cy + 38 * s], fill=BLK)
    elif kind == 'flag':
        d.rectangle([cx - 40 * s, cy - 50 * s, cx - 30 * s, cy + 50 * s], fill=col)
        for r in range(3):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([cx - 30 * s + c * 18 * s, cy - 50 * s + r * 18 * s,
                                 cx - 12 * s + c * 18 * s, cy - 32 * s + r * 18 * s], fill=col)
    elif kind == 'spin':
        for i in range(8):
            a = i * math.pi / 4 + t_glob * 6
            x = cx + math.cos(a) * 36 * s; y = cy + math.sin(a) * 36 * s
            c = int(80 + 175 * (i / 7))
            d.rectangle([x - 8 * s, y - 8 * s, x + 8 * s, y + 8 * s], fill=(c, c, c))


t_glob = 0.0


def banner(img, d, kind, line1, line2='', col=(30, 150, 80)):
    d.rectangle([40, 400, 1040, 620], fill=BLK)
    d.rectangle([48, 408, 1032, 612], fill=col)
    d.rectangle([48, 408, 248, 612], fill=tuple(max(0, c - 40) for c in col))
    arrow_icon(d, 148, 510, kind)
    draw_text(d, 280, 440, line1, 7, WHT)
    if line2: draw_text(d, 280, 530, line2, 7, YEL)


def sign(d, cx, cy, text, col=RED, k=1.0):
    if k <= 0: return
    r = int(90 * k)
    d.rectangle([cx - 6, cy, cx + 6, cy + 260 * k], fill=GREY)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHT)
    d.ellipse([cx - r + 14, cy - r + 14, cx + r - 14, cy + r - 14], outline=col, width=max(1, int(18 * k)))
    if k > 0.8:
        draw_text_c(d, cx, cy - 22, text, 6, BLK)
        d.line([(cx - r + 30, cy + r - 30), (cx + r - 30, cy - r + 30)], fill=col, width=14)


def render(t):
    global t_glob
    t_glob = t
    theme = 'red' if 4.32 <= t < 9.45 else ('gold' if 12.4 <= t < 14.04 else 'blue')
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if theme == 'gold':
        sunburst(img, t, 540, 1000, 0.5, tint=(255, 220, 120))
    road(d, t, 0 if t < 1.84 or t >= 12.4 else 1)

    # characters
    if t < 14.04:
        place(img, char_img('moi', 'arms_up' if t >= 12.4 else 'idle', 13), 540, 1840,
              dy=-int(abs(math.sin(t * 9)) * 12) if 1.84 <= t < 12.4 else bounce(t, 3, 12))
        name_tag(img, 'MOI', 540, 1840 - 350, (60, 180, 90))
    if 1.84 <= t < 4.32:
        sign(d, 820, 1120, '1:1', RED, ease_out((t - 2.8) / 0.3))
    if 4.32 <= t < 9.45:
        place(img, char_img('floco', 'idle', 9, flip=True), 900, 1460, dy=bounce(t, 3, 4))
        name_tag(img, 'FLOCO', 900, 1460 - 250)
        if t >= 6.68:
            for i in range(3):
                r = ((t - 6.68) * 260 + i * 90) % 270
                d.ellipse([900 - r, 1350 - r, 900 + r, 1350 + r], outline=RED, width=6)
            if t < 8.19: sticker(img, "SWOOSH A L'ENVERS", 760, 1010, 6, RED, WHT, angle=-4, scale=pop(t, 6.68))
    if 8.19 <= t < 9.45:
        arrow_icon(d, 540, 900, 'uturn', RED, 3.2)
        sh = shake_amt(t, 8.19, 0.25, 12)
    if 9.45 <= t < 12.4:
        arrow_icon(d, 540, 820, 'up', GRN, 2.2 + 0.2 * math.sin(t * 8))
        if t >= 10.4:
            paste(img, REAL, 540, 1040, scale=pop(t, 10.4, 0.25) * 0.8, angle=-3)
            sticker(img, 'DU VRAI', 300, 860, 9, GRN, BLK, angle=-8, scale=pop(t, 10.6))
        if t >= 11.32:
            sticker(img, 'SORTI DES MAGASINS', 640, 1280, 6, WHT, BLK, angle=3, scale=pop(t, 11.32))
    if 12.4 <= t < 14.04:
        big3d(img, 'ARRIVE !', 540, 860, 18, YEL, scale=pop(t, 12.76, 0.2, 0.4))
        arrow_icon(d, 540, 1080, 'flag', WHT, 2.2)
    if t >= 14.04:
        place(img, char_img('floco', 'idle', 13), 540, 1840, dy=bounce(t, 3, 4))
        name_tag(img, 'FLOCO', 540, 1840 - 350)
        arrow_icon(d, 540, 960, 'spin', WHT, 3.0)
        sticker(img, 'RECALCUL...', 540, 1180, 9, WHT, BLK, scale=pop(t, 14.2))
        if t >= 17.06:
            sticker(img, 'BIP', 540, 760, 16, BLK, WHT, angle=-4, scale=pop(t, 17.06, 0.12, 0.4))
            sh = shake_amt(t, 17.06, 0.25, 10)

    # GPS banner
    if t < 1.84:
        banner(img, d, 'spin', "RECALCUL DE", "L'ITINERAIRE...", (60, 70, 100))
        big3d(img, 'GPS ANTI-FLOCO', 540, 860, 10, YEL, scale=pop(t, 0.0, 0.18, 0.4))
    elif t < 4.32:
        banner(img, d, 'up', 'DANS 100 M', 'EVITEZ LE 1:1')
    elif t < 8.19:
        banner(img, d, 'warn', 'FLOCO SIGNALE', 'SUR VOTRE DROITE', (190, 60, 50))
    elif t < 9.45:
        banner(img, d, 'uturn', 'FAITES', 'DEMI-TOUR', (190, 60, 50))
    elif t < 12.4:
        banner(img, d, 'up', 'TOUT DROIT', 'VERS DU VRAI')
    elif t < 14.04:
        banner(img, d, 'flag', 'VOUS ETES', 'ARRIVE', (200, 150, 30))
    else:
        banner(img, d, 'spin', 'LE FLOCO', 'RECALCULE...', (60, 70, 100))

    caption(img, d, t, 0.0, "RECALCUL DE L'ITINERAIRE...", 8, 196, cps=60, end=1.82)
    caption(img, d, t, 1.84, 'DANS 100 METRES, EVITEZ LE 1:1', 8, 196, {'1:1.': RED, '1:1': RED}, end=4.3)
    caption(img, d, t, 4.32, 'ATTENTION : FLOCO SIGNALE', 8, 196, {'FLOCO': YEL}, end=6.66)
    caption(img, d, t, 6.68, "SWOOSH A L'ENVERS DETECTE", 8, 196, {'SWOOSH': RED}, end=8.17)
    caption(img, d, t, 8.19, 'FAITES DEMI-TOUR', 10, 196, end=9.43)
    caption(img, d, t, 9.45, 'TOUT DROIT... VERS DU VRAI', 9, 196, {'VRAI,': GRN, 'VRAI': GRN}, end=12.38)
    caption(img, d, t, 12.4, 'VOUS ETES ARRIVE.', 10, 196, end=14.02)
    caption(img, d, t, 14.04, 'LE FLOCO RECALCULE ENCORE, CE FILS DE', 8, 196, {'FLOCO': YEL, 'FILS': YEL})

    if 12.4 <= t < 12.52: overlay(img, WHT, 160)
    if 4.32 <= t < 9.45 and int(t * 4) % 2 == 0: overlay(img, (255, 0, 40), 25)
    return finish(img, sh)


def plan():
    ev(0.0, 'menu')
    for i in range(6): ev(0.1 + i * 0.28, 'tick')
    ev(1.84, 'blip', pitch=1.3); ev(2.8, 'pop'); ev(4.32, 'alarm'); ev(4.8, 'alarm'); ev(6.68, 'sparkle')
    ev(8.19, 'slam'); ev(9.45, 'blip', pitch=1.5); ev(10.4, 'pop'); ev(11.32, 'pop')
    ev(12.4, 'crit'); ev(12.76, 'slam')
    for i in range(8): ev(14.1 + i * 0.3, 'tick')
    ev(17.06, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
