"""Video 5: 'POV : t'as un date' - pixel, synced to ElevenLabs VO."""
import math, os, random, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 23.6
VO = os.path.join(SCR, 'dl_vo3', 'date.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'date.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

FAKE = polaroid(fake_photo(mirror=True), 420)
REAL = polaroid(load_photo('hero'), 420)
SWOOSH_OFF = (-119, -65)   # mirrored swoosh position relative to FAKE card centre
FEET = 1640
random.seed(9)
FLOAT = [(random.random(), random.random()) for _ in range(10)]


def hearts_meter(d, t, n_full, y=380, broken=False):
    for i in range(3):
        col = (255, 60, 110) if i < n_full else (60, 50, 90)
        heart(d, 380 + i * 160, y, 14, col)


def render(t):
    theme = 'red' if 9.59 <= t < 12.2 else ('purple' if t < 9.59 or t >= 18.7 else 'blue')
    img, d = S.frame(theme, t)
    sh = (0, 0)

    # ---------- first date: toi (floco) + elle
    if t < 12.2:
        fx = 330
        place(img, char_img('floco', 'idle', 14), fx, FEET, dy=bounce(t, 2, 5))
        name_tag(img, 'TOI', fx, FEET - 380)
        if t >= 2.2:
            gx = 760 if t > 2.9 else 1250 - 490 * ease_out((t - 2.2) / 0.7)
            if t >= 9.92: gx = 760 + 700 * ease_out((t - 9.92) / 0.6)
            place(img, char_img('girl', 'idle', 14, flip=True), gx, FEET, dy=bounce(t, 2.6, 5))
            if t < 9.92: name_tag(img, 'ELLE', gx, FEET - 380, PINK)
        # scan from head to toe
        if 3.36 <= t < 4.9:
            k = (t - 3.36) / 1.4
            yy = FEET - 340 + int(k * 340)
            d.rectangle([fx - 140, yy, fx + 140, yy + 8], fill=(255, 60, 90, 220))
            d.rectangle([fx - 140, FEET - 340, fx + 140, yy], fill=(255, 60, 90, 40))
        if 4.9 <= t < 9.59 and int(t * 5) % 2 == 0:
            draw_text_c(d, 760, FEET - 460, '!', 14, YEL, shadow=BLK)
        # the 1:1 jogging card
        if 5.44 <= t < 9.59:
            sc = pop(t, 5.44, 0.25)
            z = 1.0 + (0.2 * ease_out((t - 7.2) / 0.4) if t >= 7.2 else 0)
            cx, cy = 540, 900
            paste(img, FAKE, cx, cy, scale=sc * z, angle=3)
            if t >= 6.24:
                sticker(img, '1:1', 820, 620, 14, RED, WHT, angle=-10, scale=pop(t, 6.24))
            if t >= 7.2:
                ox, oy = cx + SWOOSH_OFF[0] * z, cy + SWOOSH_OFF[1] * z
                r = 70 + 10 * math.sin(t * 10)
                d.ellipse([ox - r, oy - r, ox + r, oy + r], outline=RED, width=10)
                sticker(img, "SWOOSH A L'ENVERS", 540, 1270, 7, RED, WHT, angle=-4, scale=pop(t, 7.2))
        # hearts meter
        if 0.5 <= t < 9.59:
            n = 3 if t < 8.44 else 0
            hearts_meter(d, t, n, 420)
        if 8.44 <= t < 9.59:
            big3d(img, '-100', 540, 900, 18, RED, shade=(90, 0, 30), scale=pop(t, 8.44, 0.2, 0.4))
            sh = shake_amt(t, 8.44, 0.3, 14)
        if 9.59 <= t < 12.2:
            big3d(img, 'GAME OVER', 540, 760, 16, RED, shade=(90, 0, 30), scale=pop(t, 9.62, 0.2, 0.3))
            heart(d, 900, 1200, 12, (255, 60, 110))
            d.rectangle([895, 1150, 905, 1240], fill=BLK)  # broken heart crack
            if t >= 11.55:
                sticker(img, 'BIP', 540, 520, 16, BLK, WHT, angle=-4, scale=pop(t, 11.55, 0.12, 0.4))

    # ---------- second date: moi + elle
    else:
        mx = 330
        place(img, char_img('moi', 'arms_up' if t >= 16.39 else 'idle', 14), mx, FEET, dy=bounce(t, 2.4, 8))
        name_tag(img, 'MOI', mx, FEET - 380, (60, 180, 90))
        gx = 760 if t > 12.8 else 1250 - 490 * ease_out((t - 12.2) / 0.6)
        place(img, char_img('girl', 'arms_up' if 16.39 <= t < 18.7 else 'idle', 14, flip=True), gx, FEET,
              dy=bounce(t, 3.2 if t >= 16.39 else 2.4, 12 if t >= 16.39 else 5))
        name_tag(img, 'ELLE', gx, FEET - 380, PINK)
        if 13.96 <= t < 18.7:
            if t >= 16.39: sunburst(img, t, 540, 860, 0.45, tint=(255, 140, 200))
            paste(img, REAL, 540, 860, scale=pop(t, 13.96, 0.25), angle=-3)
            if t >= 14.92:
                sticker(img, 'DU VRAI', 280, 620, 9, GRN, BLK, angle=-8, scale=pop(t, 14.92))
            if t >= 15.4:
                sticker(img, 'SORTI DES MAGASINS', 600, 1260, 6, WHT, BLK, angle=4, scale=pop(t, 15.4))
        if 16.39 <= t < 18.7:
            for i, (rx, ph) in enumerate(FLOAT):
                yy = FEET - 300 - ((t - 16.39) * 260 + ph * 300) % 700
                heart(d, int(gx - 160 + rx * 320), int(yy), 7, (255, 80, 140))
        if 17.76 <= t < 18.7:
            big3d(img, '+1000', 540, 860, 16, GRN, shade=(10, 90, 40), scale=pop(t, 17.76, 0.2, 0.4))
            sh = shake_amt(t, 17.76, 0.25, 12)
        if t >= 18.7:
            big3d(img, 'FLOCO', 540, 780, 26, YEL, scale=pop(t, 20.16, 0.2, 0.3) if t >= 20.16 else 0)
            if t >= 20.3:
                k = ease_out((t - 20.3) / 0.25)
                d.line([(250, 680), (250 + 580 * k, 680 + 200 * k)], fill=RED, width=22)
            if t >= 20.72:
                sticker(img, 'COMMENTE «DATE»', 540, 1080, 9, WHT, BLK, scale=pop(t, 20.72, 0.2, 0.3))
                heart(d, 540, 1220, 10, (255, 60, 110))

    # ---------- captions
    caption(img, d, t, 0.08, "POV : T'AS UN DATE", 10, 200, {'DATE.': PINK, 'DATE': PINK}, cps=60, end=2.16)
    caption(img, d, t, 2.2, 'ELLE TE REGARDE DE HAUT EN BAS...', 8, 200, end=4.84)
    caption(img, d, t, 4.84, 'ET ELLE VOIT TON JOGGING NIKE EN 1:1', 8, 200, {'1:1': RED}, end=6.88)
    caption(img, d, t, 6.9, "LE SWOOSH A L'ENVERS", 9, 200, {'SWOOSH': RED}, end=8.44)
    caption(img, d, t, 8.44, 'MOINS 100 POINTS.', 9, 200, {'100': RED}, end=9.59)
    caption(img, d, t, 9.59, 'ELLE PART.', 10, 200, end=10.5)
    caption(img, d, t, 10.5, 'ESPECE DE GROS FILS DE', 8, 200, {'FILS': YEL}, end=12.2)
    caption(img, d, t, 12.22, 'MAINTENANT, MOI. MEME DATE.', 8, 200, {'MOI.': GRN}, end=13.96)
    caption(img, d, t, 13.96, 'JOGGING NIKE, DU VRAI, SORTI DES MAGASINS', 8, 200, {'VRAI,': GRN}, end=16.39)
    caption(img, d, t, 16.39, 'ELLE REMARQUE DIRECT. PLUS 1000 POINTS', 8, 200, {'1000': GRN}, end=18.7)
    caption(img, d, t, 18.7, "MORALITE : ARRETE D'ETRE UN FLOCO", 8, 200, {'FLOCO': YEL}, end=20.7)
    if t >= 20.7:
        caption(img, d, t, 20.72, 'SI T\'AS DEJA VECU CA', 9, 200)

    if 9.59 <= t < 9.75:
        overlay(img, (255, 0, 40), 160 * (1 - (t - 9.59) / 0.16))
    if 17.76 <= t < 17.9:
        overlay(img, WHT, 150 * (1 - (t - 17.76) / 0.14))
    return finish(img, sh)


def plan():
    ev(0.0, 'sparkle'); ev(2.2, 'whoosh')
    for i in range(7): ev(3.36 + i * 0.2, 'blip', pitch=0.7 + i * 0.1)
    ev(5.44, 'pop'); ev(6.24, 'slam'); ev(7.2, 'whoosh'); ev(7.3, 'tick')
    ev(8.44, 'drain'); ev(9.59, 'ko'); ev(9.92, 'whoosh')
    ev(11.55, 'bip', dur=0.53)
    ev(12.2, 'whoosh'); ev(13.96, 'pop'); ev(14.92, 'pop'); ev(15.4, 'pop')
    ev(16.39, 'sparkle'); ev(17.76, 'crit')
    ev(20.16, 'slam'); ev(20.3, 'hit'); ev(20.72, 'menu')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
