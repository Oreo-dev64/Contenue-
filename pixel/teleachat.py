"""Video 27: 'Teleachat : vous en avez marre des flocos ?' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw, ImageEnhance
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 13.6
VO = os.path.join(SCR, 'dl_vo6', 'teleachat.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'teleachat.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))
ST = os.path.join(SCR, 'stills')
FAKE = polaroid(fake_photo(), 300)
FAKEM = polaroid(fake_photo(mirror=True), 300)
REAL = polaroid(Image.open(os.path.join(ST, 'v8_20.jpg')).convert('RGBA'), 330)
REAL2 = polaroid(Image.open(os.path.join(ST, 'v8_27.jpg')).convert('RGBA'), 260)


def bw(img):
    g = ImageEnhance.Color(img.convert('RGB')).enhance(0.0).convert('RGBA')
    img.paste(g)


def render(t):
    before = t < 4.77
    theme = 'gold' if 4.77 <= t < 9.92 else ('red' if t >= 9.92 else 'blue')
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if before:
        place(img, char_img('floco', 'idle', 13), 540, 1840, dy=int(math.sin(t * 3) * 4))
        name_tag(img, 'TOI AVANT', 540, 1840 - 350)
        if t < 2.19:
            paste(img, FAKE, 540, 900, scale=pop(t, 0.3, 0.2), angle=-4)
            sticker(img, 'LOGO DECOLLE', 540, 1240, 7, GREY, BLK, angle=4, scale=pop(t, 1.48))
        elif t < 3.55:
            paste(img, FAKE, 540, 900, angle=3)
            sticker(img, 'DETEINT', 540, 1240, 9, GREY, BLK, angle=-4, scale=pop(t, 2.8))
        else:
            paste(img, FAKEM, 540, 900, angle=-3)
            sticker(img, "SWOOSH A L'ENVERS", 540, 1240, 6, RED, WHT, angle=4, scale=pop(t, 3.64))
        d.line([(300, 640), (780, 1160)], fill=RED, width=18) if t >= 1.84 else None
        bw(img)
        draw_text_c(d, 540, 470, 'AVANT', 9, WHT, shadow=BLK)
    elif t < 9.92:
        sunburst(img, t, 540, 960, 0.6, tint=(255, 220, 120))
        big3d(img, 'NOUVEAU !', 540, 520, 13, YEL, scale=pop(t, 4.77, 0.18, 0.4), angle=-4)
        if t >= 5.56:
            sticker(img, 'DESTOCKAGE', 540, 680, 8, PINK, WHT, angle=3, scale=pop(t, 5.56))
        if t >= 6.43:
            paste(img, REAL, 400, 1060, scale=pop(t, 6.43, 0.25), angle=-4)
            paste(img, REAL2, 790, 1120, scale=pop(t, 6.7, 0.25), angle=5)
        if t >= 7.32:
            sticker(img, 'SORTI DES MAGASINS', 540, 1460, 6, WHT, BLK, angle=-2, scale=pop(t, 7.32))
        if t >= 8.24:
            stamp(img, 'ENCORE ETIQUETE', 540, 1600, 7, GRN, angle=-6, scale=pop(t, 8.56, 0.15, 0.5))
        place(img, char_img('moi', 'arms_up', 10), 160, 1880, dy=bounce(t, 3, 10))
    else:
        place(img, char_img('floco', 'idle', 13), 300, 1700, dy=bounce(t, 3, 4))
        name_tag(img, 'FLOCO', 300, 1700 - 350)
        # door + loading bar stuck at 99
        d.rectangle([640, 900, 960, 1700], fill=(110, 70, 40)); d.ellipse([900, 1280, 930, 1310], fill=YEL)
        sticker(img, 'COLIS EN ATTENTE', 540, 560, 7, WHT, BLK, scale=pop(t, 10.08))
        k = max(0.0, min(0.99, (t - 10.08) / 1.2))
        d.rectangle([140, 680, 940, 740], fill=BLK)
        d.rectangle([148, 688, 148 + int(784 * k), 732], fill=YEL)
        draw_text_c(d, 540, 760, '%d' % int(k * 100) + ' POUR CENT', 5, WHT)
        if t >= 12.96:
            sticker(img, 'BIP', 540, 1080, 16, BLK, WHT, angle=-4, scale=pop(t, 12.96, 0.12, 0.4))
            sh = shake_amt(t, 12.96, 0.25, 10)

    caption(img, d, t, 0.0, 'MARRE DES LOGOS QUI SE DECOLLENT ?', 8, 196, cps=60, end=2.17)
    caption(img, d, t, 2.19, 'DES COULEURS QUI DETEIGNENT ?', 8, 196, {'DETEIGNENT': GREY}, end=3.53)
    caption(img, d, t, 3.55, "DES SWOOSH A L'ENVERS ?", 9, 196, {'SWOOSH': RED}, end=4.75)
    caption(img, d, t, 4.77, 'DECOUVREZ LE DESTOCKAGE !', 9, 196, {'DESTOCKAGE': YEL}, end=6.41)
    caption(img, d, t, 6.43, 'DU VRAI NIKE, ENCORE ETIQUETE.', 8, 196, {'VRAI': GRN}, end=9.9)
    caption(img, d, t, 9.92, 'LE FLOCO ATTEND ENCORE SON COLIS, CE FILS DE', 8, 196, {'FLOCO': YEL, 'FILS': YEL})

    if 4.77 <= t < 4.9: overlay(img, WHT, 190)
    return finish(img, sh)


def plan():
    ev(0.3, 'blip', pitch=0.7); ev(1.48, 'pop'); ev(1.84, 'cut'); ev(2.8, 'slam'); ev(3.64, 'pop')
    ev(4.77, 'sparkle'); ev(4.8, 'crit'); ev(5.56, 'pop'); ev(6.43, 'pop'); ev(6.7, 'pop'); ev(7.32, 'pop')
    ev(8.56, 'slam'); ev(9.92, 'drain'); ev(10.08, 'menu')
    for i in range(6): ev(10.2 + i * 0.2, 'tick')
    ev(12.96, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
