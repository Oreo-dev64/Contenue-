"""Video 9: 'Les 3 phrases du floco' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 25.9
VO = os.path.join(SCR, 'dl_vo4', 'phrases.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'phrases.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

FAKE = polaroid(fake_photo(), 340)
REAL = polaroid(load_photo('hero'), 360)
FEET = 1700
FX, MX = 290, 800


def factory(img, d, cx, cy, t):
    d.rectangle([cx - 200, cy - 60, cx + 200, cy + 140], fill=(110, 90, 80))
    d.rectangle([cx - 200, cy - 60, cx + 200, cy - 40], fill=(70, 55, 50))
    d.rectangle([cx + 100, cy - 200, cx + 150, cy - 60], fill=(80, 64, 58))
    for i in range(3):
        r = 22 + i * 10; y = cy - 230 - i * 50 - (t * 40) % 50
        d.ellipse([cx + 125 - r + i * 15, y - r, cx + 125 + r + i * 15, y + r], fill=(200, 200, 210, 170))
    d.rectangle([cx - 40, cy + 40, cx + 40, cy + 140], fill=(50, 36, 30))
    sticker(img, 'USINE DU COUSIN', cx, cy - 2, 5, WHT, BLK, angle=-2)


def planet(img, d, cx, cy, t):
    d.ellipse([cx - 170, cy - 170, cx + 170, cy + 170], fill=(40, 110, 220))
    d.ellipse([cx - 90, cy - 120, cx + 20, cy - 10], fill=(70, 180, 90))
    d.ellipse([cx + 20, cy + 10, cx + 130, cy + 110], fill=(70, 180, 90))
    d.ellipse([cx - 130, cy + 40, cx - 50, cy + 120], fill=(70, 180, 90))
    if int(t * 6) % 2 == 0:
        d.rectangle([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED)
    arrow(d, cx + 280, cy - 230, cx + 30, cy - 20, RED, 14)
    sticker(img, 'SON JOGGING', cx + 250, cy - 280, 5, RED, WHT, angle=6)


def render(t):
    if 12.88 <= t < 20.12:
        theme = 'red'
    elif t >= 20.12 and t < 22.56:
        theme = 'gold'
    else:
        theme = 'blue'
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if theme == 'gold':
        sunburst(img, t, 540, 900, 0.55, tint=(255, 220, 120))

    # characters
    if t < 20.12 or t >= 22.56:
        place(img, char_img('floco', 'point' if 4.37 <= t < 16.2 else 'idle', 14), FX, FEET, dy=bounce(t, 2.5, 6))
        name_tag(img, 'TON POTE', FX, FEET - 380)
    if t >= 3.28:
        pose = 'arms_up' if 20.12 <= t < 22.56 else 'idle'
        place(img, char_img('moi', pose, 14, flip=True), MX, FEET, dy=bounce(t, 2.4, 8))
        name_tag(img, 'MOI', MX, FEET - 380, (60, 180, 90))

    # ---- hook
    if t < 3.28:
        if int(t * 5) % 2 == 0:
            d.ellipse([60, 420, 220, 580], fill=(255, 40, 60, 140)); d.ellipse([860, 420, 1020, 580], fill=(255, 40, 60, 140))
        big3d(img, '3 PHRASES', 540, 640, 12, YEL, scale=pop(t, 0.0, 0.18, 0.4))
        sticker(img, 'ALERTE FLOCO', 540, 820, 8, RED, WHT, angle=-4, scale=pop(t, 0.5, 0.2, 0.4))
        if t >= 1.5:
            bubble(img, '? ? ?', 470, 1180, 9, tail=(-1, 1), scale=pop(t, 1.5))
        if t >= 2.05:
            stamp(img, 'FLOCO', FX, 1520, 10, RED, angle=-12, scale=pop(t, 2.44, 0.15, 0.5))

    # ---- #3
    if 3.28 <= t < 8.08:
        big3d(img, '3', 540, 560, 20, YEL, scale=pop(t, 3.28, 0.2, 0.4))
        if 4.37 <= t < 5.96:
            bubble(img, 'PERSONNE VERRA LA DIFFERENCE', 470, 1150, 7, 14, tail=(-1, 1), scale=pop(t, 4.37))
        if t >= 5.96:
            planet(img, d, 420, 960, t)
            sticker(img, "ON LA VOIT DEPUIS L'ESPACE", 600, 1360, 5, WHT, BLK, angle=-3, scale=pop(t, 6.4))

    # ---- #2
    if 8.08 <= t < 12.88:
        big3d(img, '2', 540, 560, 20, YEL, scale=pop(t, 8.08, 0.2, 0.4))
        if t < 11.04 and t >= 9.0:
            bubble(img, "C'EST LA MEME USINE QUE NIKE", 470, 1150, 7, 14, tail=(-1, 1), scale=pop(t, 9.0))
        if 10.56 <= t < 11.04:
            sticker(img, 'MDR', MX, 1180, 12, PINK, WHT, angle=8 + 4 * math.sin(t * 30), scale=pop(t, 10.56))
        if t >= 11.04:
            factory(img, d, 540, 960, t)

    # ---- #1
    if 12.88 <= t < 20.12:
        if t < 15.0:
            big3d(img, '1', 540, 600, 24, RED, shade=(90, 0, 30), scale=pop(t, 13.04, 0.2, 0.5))
            if t >= 13.92:
                sticker(img, 'LA PIRE', 540, 830, 10, WHT, BLK, angle=-5, scale=pop(t, 13.92, 0.2, 0.4))
        if 15.0 <= t < 16.29:
            bubble(img, "C'EST DU 1:1", 470, 1150, 10, tail=(-1, 1), scale=pop(t, 15.0, 0.15, 0.5))
            sh = shake_amt(t, 15.0, 0.25, 14)
        if t >= 16.29:
            paste(img, FAKE, 540, 860, scale=pop(t, 16.29, 0.25), angle=4)
            sticker(img, 'COMME TON EX', 540, 520, 8, PINK, WHT, angle=-4, scale=pop(t, 16.5))
            if t >= 18.13:
                sticker(img, 'CA RESSEMBLE...', 540, 1140, 6, WHT, BLK, angle=3, scale=pop(t, 18.13))
            if t >= 18.92:
                stamp(img, 'PAS LA VRAIE', 540, 860, 9, RED, angle=-12, scale=pop(t, 18.92, 0.15, 0.5))
                heart(d, MX, 1200, 10, (255, 60, 110)); d.rectangle([MX - 5, 1160, MX + 5, 1240], fill=BLK)

    # ---- moi : du vrai
    if 20.12 <= t < 22.56:
        paste(img, REAL, 470, 960, scale=pop(t, 20.12, 0.25, 0.3), angle=-4)
        sticker(img, 'DU VRAI', 300, 640, 10, GRN, BLK, angle=-8, scale=pop(t, 20.8))
        if t >= 21.4:
            sticker(img, 'SORTI DES MAGASINS', 540, 1330, 6, WHT, BLK, angle=3, scale=pop(t, 21.4))

    # ---- outro
    if t >= 22.56:
        big3d(img, 'TAG', 540, 640, 16, YEL, scale=pop(t, 22.56, 0.2, 0.4))
        sticker(img, 'TON POTE QUI DIT CA', 540, 820, 7, WHT, BLK, angle=-3, scale=pop(t, 22.9))
        arrow(d, 540, 900, 540, 1100, RED, 18)
        if t >= 25.1:
            sticker(img, 'BIP', 540, 1180, 16, BLK, WHT, angle=-4, scale=pop(t, 25.1, 0.12, 0.4))
            sh = shake_amt(t, 25.1, 0.25, 10)

    # captions
    caption(img, d, t, 0.0, 'SI TON POTE DIT UNE DE CES 3 PHRASES...', 8, 196, cps=60, end=2.03)
    caption(img, d, t, 2.05, "C'EST UN FLOCO.", 10, 196, {'FLOCO.': RED}, cps=50, end=3.26)
    caption(img, d, t, 3.28, 'NUMERO 3', 10, 196, {'3': YEL}, end=5.94)
    caption(img, d, t, 5.96, "FRERE, ON LA VOIT DEPUIS L'ESPACE", 8, 196, {"L'ESPACE.": CYAN}, end=8.06)
    caption(img, d, t, 8.08, 'NUMERO 2', 10, 196, {'2': YEL}, end=11.02)
    caption(img, d, t, 11.04, "OUAIS, L'USINE DE SON COUSIN", 8, 196, {'COUSIN.': YEL}, end=12.86)
    caption(img, d, t, 12.88, 'ET NUMERO 1, LA PIRE', 9, 196, {'1,': RED}, end=16.27)
    caption(img, d, t, 16.29, "LE 1:1 C'EST COMME TON EX", 9, 196, {'EX': PINK}, end=18.9)
    caption(img, d, t, 18.92, "CA RESSEMBLE, MAIS C'EST PAS LA VRAIE", 8, 196, {'VRAIE.': RED}, end=20.1)
    caption(img, d, t, 20.12, "MOI C'EST DU VRAI", 10, 196, {'VRAI.': GRN, 'VRAI': GRN}, end=22.54)
    caption(img, d, t, 22.56, 'IDENTIFIE TON POTE, CE GROS FILS DE', 8, 196, {'FILS': YEL})

    if 12.88 <= t < 13.02:
        overlay(img, (255, 0, 40), 170 * (1 - (t - 12.88) / 0.14))
    if 20.12 <= t < 20.26:
        overlay(img, WHT, 160 * (1 - (t - 20.12) / 0.14))
    return finish(img, sh)


def plan():
    ev(0.0, 'slam'); ev(0.5, 'alarm'); ev(1.5, 'pop'); ev(2.44, 'hit')
    ev(3.28, 'crit'); ev(4.37, 'blip'); ev(5.96, 'whoosh'); ev(6.4, 'pop')
    ev(8.08, 'crit'); ev(9.0, 'blip'); ev(10.56, 'blip', pitch=1.4); ev(11.04, 'thud')
    ev(12.88, 'alarm'); ev(13.04, 'slam'); ev(13.92, 'pop'); ev(15.0, 'hit'); ev(16.29, 'pop'); ev(16.5, 'pop')
    ev(18.13, 'pop'); ev(18.92, 'slam'); ev(20.12, 'sparkle'); ev(20.8, 'pop'); ev(21.4, 'pop')
    ev(22.56, 'slam'); ev(22.9, 'menu')
    ev(25.1, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
