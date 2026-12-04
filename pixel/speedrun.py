"""Video 7: 'Speedrun : sortir en Nike sans se faire griller' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 23.7
VO = os.path.join(SCR, 'dl_vo4', 'speedrun.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'speedrun.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

FAKE = polaroid(fake_photo(), 300)
REAL = polaroid(load_photo('hero'), 330)
FEET = 1640


def make_swoosh(px=6):
    m = Image.new('RGBA', (30, 14), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    d.polygon([(1, 6), (4, 12), (10, 12), (29, 2), (9, 9), (5, 8)], fill=(255, 255, 255))
    return m.resize((30 * px, 14 * px), Image.NEAREST)


SWOOSH = make_swoosh()


def door(img, d, label):
    d.rectangle([60, 1250, 290, FEET], fill=(60, 40, 30))
    d.rectangle([80, 1270, 270, FEET], fill=(140, 90, 50))
    d.rectangle([90, 1290, 260, 1450], fill=(120, 75, 40))
    d.rectangle([240, 1460, 256, 1476], fill=YEL)
    sticker(img, label, 175, 1215, 4, WHT, BLK)


def timer(img, d, t, val, col=WHT, label='ANY%'):
    x0, y0, x1, y1 = 230, 460, 850, 630
    d.rectangle([x0 - 8, y0 - 8, x1 + 8, y1 + 8], fill=BLK)
    d.rectangle([x0, y0, x1, y1], fill=(20, 24, 40))
    d.rectangle([x0, y0, x1, y0 + 44], fill=(40, 48, 80))
    draw_text(d, x0 + 16, y0 + 8, 'SPEEDRUN', 4, YEL)
    draw_text(d, x1 - text_width(label, 4) - 16, y0 + 8, label, 4, CYAN)
    if isinstance(val, str):
        s = val
    else:
        s = '%02d:%02d.%02d' % (int(val) // 60, int(val) % 60, int(val * 100) % 100)
    draw_text_c(d, 540, y0 + 66, s, 12, col, shadow=BLK)


def walker(img, t, kind, x0, x1, t0, t1, px=14, flip=False):
    k = max(0.0, min(1.0, (t - t0) / (t1 - t0)))
    x = x0 + (x1 - x0) * k
    moving = t0 <= t < t1
    dy = -int(abs(math.sin(t * 12)) * 14) if moving else bounce(t, 2.4, 6)
    place(img, char_img(kind, 'idle', px, flip), x, FEET, dy=dy)
    return x


def passers(img, d, t, alert=False, quiet=False):
    place(img, char_img('girl', 'point' if alert else 'idle', 12, flip=True), 860, FEET, dy=bounce(t, 2.1, 4))
    if alert and int(t * 6) % 2 == 0:
        draw_text_c(d, 860, FEET - 360, '!', 14, RED, shadow=BLK)
    if quiet:
        bubble(img, '...', 860, FEET - 380, 7, tail=(0, 1))


def render(t):
    if 8.0 <= t < 11.24:
        theme = 'red'
    elif 18.72 <= t < 20.05:
        theme = 'gold'
    else:
        theme = 'blue'
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if theme == 'gold':
        sunburst(img, t, 540, 900, 0.55, tint=(255, 220, 120))

    # ---------- run 1: floco
    if t < 11.24:
        door(img, d, 'CHEZ LUI')
        if t < 2.88:
            big3d(img, 'SPEEDRUN', 540, 900, 14, YEL, scale=pop(t, 0.0, 0.18, 0.4))
            if t >= 1.0:
                sticker(img, 'ANY% - SANS SE FAIRE GRILLER', 540, 1080, 5, RED, WHT, angle=-3, scale=pop(t, 1.0))
            timer(img, d, t, 0.0)
        else:
            run = 0.0 if t < 4.88 else min(t - 4.88, 8.0 - 4.88)
            timer(img, d, t, run, RED if t >= 8.0 else WHT)
            fx = walker(img, t, 'floco', 175, 560, 5.87, 7.6)
            name_tag(img, 'JOUEUR 1 : FLOCO', max(fx, 240), FEET - 380)
            passers(img, d, t, alert=t >= 8.0)
            if 4.88 <= t < 5.9:
                big3d(img, 'GO !', 540, 900, 18, GRN, shade=(10, 90, 40), scale=pop(t, 4.88, 0.18, 0.4))
            if 8.6 <= t < 10.28:
                paste(img, FAKE, 560, 1110, scale=pop(t, 8.6, 0.2), angle=4)
                k = max(0.0, t - 8.9)
                paste(img, SWOOSH, 600 + k * 120, 1060 + k * k * 900, scale=0.7, angle=-20 - k * 200)
                sticker(img, 'LE LOGO SE DECOLLE', 560, 1300, 6, WHT, BLK, angle=3, scale=pop(t, 8.9))
            if 8.0 <= t < 10.28:
                stamp(img, 'GRILLE', 540, 790, 14, RED, angle=-10, scale=pop(t, 8.0, 0.15, 0.5))
                sh = shake_amt(t, 8.0, 0.3, 18)
            if 10.28 <= t < 11.24:
                big3d(img, 'GAME OVER', 540, 860, 15, RED, shade=(90, 0, 30), scale=pop(t, 10.28, 0.2, 0.3))
                sticker(img, 'TEMPS : 3 SECONDES', 540, 1060, 6, WHT, BLK, scale=pop(t, 10.5))

    # ---------- run 2: moi
    elif t < 20.05:
        door(img, d, 'CHEZ MOI')
        run = 0.0 if t < 15.36 else min(t - 15.36, 18.72 - 15.36)
        timer(img, d, t, run, GRN if t >= 18.72 else WHT, 'WR ?' if t < 18.72 else 'WR !')
        mx = walker(img, t, 'moi', 175, 560, 15.36, 17.6)
        name_tag(img, 'JOUEUR 2 : MOI', max(mx, 220), FEET - 380, (60, 180, 90))
        passers(img, d, t, quiet=17.76 <= t < 18.72)
        if 12.76 <= t < 15.36:
            paste(img, REAL, 640, 1000, scale=pop(t, 12.76, 0.25), angle=-4)
            if t >= 13.64:
                sticker(img, 'DU VRAI', 420, 790, 9, GRN, BLK, angle=-8, scale=pop(t, 13.64))
            if t >= 14.36:
                sticker(img, 'SORTI DES MAGASINS', 640, 1250, 6, WHT, BLK, angle=3, scale=pop(t, 14.36))
        if 15.36 <= t < 16.2:
            big3d(img, 'GO !', 540, 900, 18, GRN, shade=(10, 90, 40), scale=pop(t, 15.36, 0.18, 0.4))
        if 17.76 <= t < 18.72:
            sticker(img, 'PERSONNE DIT RIEN', 540, 900, 7, WHT, BLK, scale=pop(t, 17.76))
        if 18.72 <= t:
            big3d(img, 'NOUVEAU', 540, 800, 12, YEL, scale=pop(t, 18.72, 0.2, 0.4))
            big3d(img, 'RECORD', 540, 940, 14, YEL, scale=pop(t, 18.9, 0.2, 0.4))
            sticker(img, 'DU MONDE', 540, 1100, 9, RED, WHT, angle=-4, scale=pop(t, 19.36))
            sh = shake_amt(t, 18.72, 0.25, 12)

    # ---------- floco retries forever
    else:
        door(img, d, 'CHEZ LUI')
        timer(img, d, t, 'DNF', RED, 'ESSAI 847')
        fx = walker(img, t, 'floco', 175, 400, 20.9, 22.0)
        name_tag(img, 'FLOCO', fx, FEET - 380)
        passers(img, d, t, alert=t >= 21.6)
        sticker(img, 'ESSAI N 847', 540, 820, 9, YEL, BLK, angle=-5, scale=pop(t, 20.05, 0.2, 0.4))
        if t >= 20.9:
            sticker(img, 'PARTAGE A TON POTE FLOCO', 540, 1000, 6, WHT, BLK, angle=3, scale=pop(t, 20.9))
        if t >= 22.98:
            sticker(img, 'BIP', 540, 1180, 16, BLK, WHT, angle=-4, scale=pop(t, 22.98, 0.12, 0.4))
            sh = shake_amt(t, 22.98, 0.25, 10)

    # ---------- captions
    caption(img, d, t, 0.0, 'SPEEDRUN : SORTIR EN NIKE SANS SE FAIRE GRILLER', 8, 196, {'SPEEDRUN': YEL, 'GRILLER.': RED, 'GRILLER': RED}, cps=60, end=2.86)
    caption(img, d, t, 2.88, 'JOUEUR 1 : LE GROS FLOCO', 9, 196, {'FLOCO.': YEL, 'FLOCO': YEL}, end=4.86)
    caption(img, d, t, 4.88, 'TOP DEPART !', 10, 196, end=5.86)
    caption(img, d, t, 5.87, 'IL SORT DE CHEZ LUI... 3 SECONDES', 8, 196, end=8.0)
    caption(img, d, t, 8.0, 'GRILLE. LE LOGO SE DECOLLE', 9, 196, {'GRILLE.': RED}, end=10.28)
    caption(img, d, t, 10.28, 'GAME OVER.', 10, 196, {'OVER.': RED}, end=11.22)
    caption(img, d, t, 11.24, 'JOUEUR 2 : MOI', 10, 196, {'MOI.': GRN, 'MOI': GRN}, end=12.74)
    caption(img, d, t, 12.76, 'JOGGING NIKE, DU VRAI', 9, 196, {'VRAI': GRN}, end=15.34)
    caption(img, d, t, 15.36, 'JE PASSE DEVANT TOUT LE MONDE...', 8, 196, end=17.74)
    caption(img, d, t, 17.76, 'PERSONNE DIT RIEN.', 9, 196, end=18.7)
    caption(img, d, t, 18.72, 'NOUVEAU RECORD DU MONDE !', 9, 196, {'RECORD': YEL}, end=20.03)
    caption(img, d, t, 20.05, 'ET LE FLOCO ? IL RECOMMENCE, CE FILS DE', 8, 196, {'FLOCO': YEL, 'FILS': YEL})

    if 8.0 <= t < 8.15:
        overlay(img, (255, 0, 40), 170 * (1 - (t - 8.0) / 0.15))
    if 11.24 <= t < 11.36 or 18.72 <= t < 18.84:
        overlay(img, WHT, 150)
    return finish(img, sh)


def plan():
    ev(0.0, 'slam'); ev(1.0, 'pop'); ev(2.88, 'menu')
    for i, tt in enumerate((4.88,)): ev(tt, 'crit')
    for i in range(10): ev(5.9 + i * 0.17, 'tick')
    ev(8.0, 'alarm'); ev(8.05, 'hit'); ev(8.6, 'pop'); ev(8.9, 'fall'); ev(10.28, 'ko')
    ev(11.24, 'whoosh'); ev(12.76, 'pop'); ev(13.64, 'pop'); ev(14.36, 'pop'); ev(15.36, 'crit')
    for i in range(13): ev(15.45 + i * 0.17, 'tick')
    ev(17.76, 'blip', pitch=0.6); ev(18.72, 'sparkle'); ev(18.9, 'slam'); ev(19.36, 'pop')
    ev(20.05, 'menu'); ev(20.9, 'pop'); ev(21.6, 'alarm')
    ev(22.98, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
