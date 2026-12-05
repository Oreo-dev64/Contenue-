"""Video 29: 'Ma mere quand elle voit encore un carton arriver' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 14.0
VO = os.path.join(SCR, 'dl_vo6', 'maman.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'maman.mp4'))

PALETTES['mere'] = {'k': (20, 18, 30), 'H': (70, 40, 30), 's': (232, 184, 146), 'e': (20, 18, 30),
                    'm': (200, 60, 90), 'W': (120, 60, 140), 'n': (255, 214, 64)}
S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))
ST = os.path.join(SCR, 'stills')
REAL = polaroid(Image.open(os.path.join(ST, 'v6_4.jpg')).convert('RGBA'), 280)
REAL2 = polaroid(Image.open(os.path.join(ST, 'v8_20.jpg')).convert('RGBA'), 240)
BOX = box(12)
FEET = 1780


def mere(pose='idle'):
    im = char_img('girl', pose, 13).copy()
    # recolour girl into mum: purple top, curlers
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            p = px[x, y]
            if p[3] and p[:3] == (255, 120, 180): px[x, y] = (120, 60, 140, 255)
    d = ImageDraw.Draw(im)
    for cx in (4, 8, 12):
        d.rectangle([cx * 13, 0, cx * 13 + 26, 26], fill=(255, 140, 190))
    return im


def render(t):
    theme = 'gold' if 4.72 <= t < 8.54 else ('red' if t >= 10.18 else 'purple')
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if theme == 'gold':
        sunburst(img, t, 540, 960, 0.45, tint=(255, 220, 120))
    # carton slides in
    if t < 4.72:
        k = ease_out((t - 0.6) / 0.5) if t >= 0.6 else 0
        paste(img, BOX, 540 + (1 - k) * 700, 1640, scale=1.0)
        if t >= 1.72:
            sticker(img, 'ENCORE UN', 760, 1300, 6, WHT, BLK, angle=5, scale=pop(t, 1.72))
    # mum
    shake = int(math.sin(t * 40) * 6) if 2.9 <= t < 4.6 else 0
    place(img, mere('point' if 2.9 <= t < 4.7 else 'idle'), 230 + shake, FEET, dy=bounce(t, 2.6, 4))
    name_tag(img, 'MAMAN', 230, FEET - 360, (120, 60, 140))
    # me
    place(img, char_img('moi', 'arms_up' if 4.72 <= t < 8.54 else 'idle', 13, flip=True), 850, FEET,
          dy=bounce(t, 2.4, 8))
    name_tag(img, 'MOI', 850, FEET - 360, (60, 180, 90))

    if t < 2.9:
        big3d(img, 'POV', 540, 560, 16, YEL, scale=pop(t, 0.08, 0.18, 0.4))
    if 2.9 <= t < 4.72:
        bubble(img, "ENCORE ?! T'AS PAS ASSEZ DE JOGGINGS ?", 330, 820, 6, 14, tail=(-1, 1), scale=pop(t, 2.9))
        sh = shake_amt(t, 2.9, 0.25, 10)
    if 4.72 <= t < 8.54:
        bubble(img, "MAMAN, C'EST DU DESTOCKAGE", 760, 640, 6, 14, tail=(1, 1), scale=pop(t, 4.72))
        if t >= 6.6:
            paste(img, REAL, 400, 1080, scale=pop(t, 6.6, 0.25), angle=-5)
            paste(img, REAL2, 700, 1120, scale=pop(t, 6.9, 0.25), angle=5)
            sticker(img, 'DU VRAI', 540, 1310, 9, GRN, BLK, angle=-4, scale=pop(t, 7.36))
    if 8.54 <= t < 10.18:
        bubble(img, 'ET TON COUSIN, IL EN VEUT ?', 330, 820, 6, 14, tail=(-1, 1), scale=pop(t, 8.54))
    if t >= 8.77:
        # cousin photo frame
        k = pop(t, 8.77, 0.25)
        fr = Image.new('RGBA', (300, 360), (230, 200, 150, 255))
        dd = ImageDraw.Draw(fr); dd.rectangle([20, 20, 280, 340], fill=(60, 70, 100))
        fl = char_img('floco', 'idle', 8)
        fr.alpha_composite(fl, (150 - fl.width // 2, 340 - fl.height))
        paste(img, fr, 760 if t < 10.18 else 540, 1080 if t < 10.18 else 1000, scale=k * (1 if t < 10.18 else 1.3), angle=4)
        sticker(img, 'COUSIN', 760 if t < 10.18 else 540, 860 if t < 10.18 else 720, 6, RED, WHT, scale=k)
    if t >= 10.18:
        bubble(img, 'NON MAMAN...', 760, 520, 6, 14, tail=(1, 1), scale=pop(t, 10.18))
        if t >= 11.84:
            sticker(img, 'IL PORTE DU 1:1', 540, 1300, 8, RED, WHT, angle=-4, scale=pop(t, 11.84))
        if t >= 13.36:
            sticker(img, 'BIP', 540, 1000, 16, BLK, WHT, angle=-4, scale=pop(t, 13.36, 0.12, 0.4))
            sh = shake_amt(t, 13.36, 0.25, 10)

    caption(img, d, t, 0.0, 'MA MERE QUAND ELLE VOIT ENCORE UN CARTON ARRIVER', 8, 196, {'CARTON': YEL}, cps=50, end=2.88)
    caption(img, d, t, 2.9, "« ENCORE ? T'AS PAS ASSEZ DE JOGGINGS ? »", 8, 196, end=4.7)
    caption(img, d, t, 4.72, "MAMAN, C'EST DU DESTOCKAGE. DU NIKE, DU VRAI.", 8, 196, {'VRAI.': GRN}, end=8.52)
    caption(img, d, t, 8.54, '« ET TON COUSIN, IL EN VEUT ? »', 8, 196, {'COUSIN,': YEL}, end=10.16)
    caption(img, d, t, 10.18, 'NON MAMAN, LUI IL PORTE DU 1:1, CE FILS DE', 8, 196, {'1:1,': RED, 'FILS': YEL})

    if 4.72 <= t < 4.84: overlay(img, WHT, 160)
    return finish(img, sh)


def plan():
    ev(0.08, 'pop'); ev(0.6, 'whoosh'); ev(1.1, 'thud'); ev(1.72, 'pop'); ev(2.9, 'alarm')
    ev(4.72, 'sparkle'); ev(6.6, 'pop'); ev(6.9, 'pop'); ev(7.36, 'crit'); ev(8.54, 'blip', pitch=1.3)
    ev(8.77, 'pop'); ev(10.18, 'drain'); ev(11.84, 'slam')
    ev(13.36, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
