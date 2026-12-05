"""Video 17: 'L'horoscope des flocos' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 17.9
VO = os.path.join(SCR, 'dl_vo5', 'horoscope.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'horoscope.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

ST = os.path.join(SCR, 'stills')
FAKE = polaroid(fake_photo(), 300)
REAL = polaroid(Image.open(os.path.join(ST, 'v8_27.jpg')).convert('RGBA'), 300)
REAL2 = polaroid(load_photo('hero'), 240)


def swoosh(px=7, mirror=True):
    m = Image.new('RGBA', (30, 14), (0, 0, 0, 0)); dd = ImageDraw.Draw(m)
    dd.polygon([(1, 6), (4, 12), (10, 12), (29, 2), (9, 9), (5, 8)], fill=(255, 255, 255))
    if mirror: m = m.transpose(Image.FLIP_LEFT_RIGHT)
    return m.resize((30 * px, 14 * px), Image.NEAREST)


SW = swoosh()
SIGNS = ['BELIER', 'TAUREAU', 'GEMEAUX', 'CANCER', 'LION', 'VIERGE', 'BALANCE', 'SCORPION', 'SAGITTAIRE',
         'CAPRICORNE', 'VERSEAU', 'POISSONS']


def wheel(img, d, t, cx, cy, r, hi=None):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(190, 150, 255), width=8)
    d.ellipse([cx - r + 70, cy - r + 70, cx + r - 70, cy + r - 70], outline=(120, 90, 200), width=4)
    rot = t * 0.25
    for i in range(12):
        a = rot + i * math.pi / 6
        x = cx + math.cos(a) * (r - 35); y = cy + math.sin(a) * (r - 35)
        col = YEL if hi == i else (200, 180, 255)
        s = 14 if hi == i else 8
        d.rectangle([x - s, y - s, x + s, y + s], fill=col)
        a2 = a + math.pi / 12
        d.line([(cx + math.cos(a2) * (r - 70), cy + math.sin(a2) * (r - 70)),
                (cx + math.cos(a2) * r, cy + math.sin(a2) * r)], fill=(120, 90, 200), width=3)


def ball(img, d, t, cx, cy, glow):
    for k in range(5, 0, -1):
        rr = 150 + k * 18
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=glow + (int(18 + 4 * math.sin(t * 5)),))
    d.ellipse([cx - 150, cy - 150, cx + 150, cy + 150], fill=(70, 50, 140))
    d.ellipse([cx - 120, cy - 130, cx - 40, cy - 70], fill=(150, 130, 230))
    d.polygon([(cx - 130, cy + 190), (cx + 130, cy + 190), (cx + 100, cy + 130), (cx - 100, cy + 130)], fill=(120, 70, 40))


def sign_card(img, d, t, t0, name, sub):
    sticker(img, name, 540, 520, 11, YEL, BLK, angle=-3, scale=pop(t, t0, 0.2, 0.4))
    if sub: sticker(img, sub, 540, 1420, 6, WHT, BLK, angle=2, scale=pop(t, t0 + 0.4))


def render(t):
    theme = 'gold' if 10.96 <= t < 15.72 else 'purple'
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if theme == 'gold':
        sunburst(img, t, 540, 960, 0.5, tint=(255, 220, 120))
    hi = 0 if 2.16 <= t < 5.12 else 4 if 5.12 <= t < 7.6 else 7 if 7.6 <= t < 10.96 else None
    wheel(img, d, t, 540, 960, 400, hi)

    if t < 2.16:
        ball(img, d, t, 540, 960, (190, 120, 255))
        big3d(img, 'HOROSCOPE', 540, 520, 13, (210, 170, 255), shade=(70, 30, 120), scale=pop(t, 0.0, 0.18, 0.4))
        sticker(img, 'DES FLOCOS', 540, 1420, 9, RED, WHT, angle=-4, scale=pop(t, 0.88))
    elif t < 5.12:
        sign_card(img, d, t, 2.16, 'BELIER', 'ASCENDANT 1:1')
        paste(img, SW, 540, 960, scale=pop(t, 3.2, 0.2), angle=180 * min(1, (t - 3.2) / 0.6) if t >= 3.2 else 0)
        if t >= 3.76:
            sticker(img, "A L'ENVERS", 540, 1140, 7, RED, WHT, angle=-5, scale=pop(t, 3.76))
    elif t < 7.6:
        sign_card(img, d, t, 5.12, 'LION', 'ASCENDANT LESSIVE')
        paste(img, FAKE, 540, 960, scale=pop(t, 5.4, 0.2), angle=4)
        if t >= 6.64:
            stamp(img, 'DETEINT', 540, 960, 10, (190, 170, 130), angle=-12, scale=pop(t, 6.64, 0.15, 0.5))
    elif t < 10.96:
        sign_card(img, d, t, 7.6, 'SCORPION', '')
        place(img, char_img('floco', 'idle', 11), 540, 1240, dy=bounce(t, 3, 4))
        name_tag(img, 'FLOCO', 540, 1240 - 300)
        if t >= 8.8:
            bubble(img, 'PERSONNE VERRA LA DIFFERENCE', 540, 1420, 6, 16, tail=(0, -1), scale=pop(t, 8.8))
        if t >= 10.08:
            sticker(img, 'SPOILER : SI', 820, 760, 7, RED, WHT, angle=8, scale=pop(t, 10.3))
    elif t < 15.72:
        sticker(img, 'LES AUTRES SIGNES', 540, 520, 8, YEL, BLK, angle=-3, scale=pop(t, 10.96, 0.2, 0.4))
        if t >= 12.4:
            paste(img, REAL, 400, 960, scale=pop(t, 13.49, 0.2), angle=-5) if t >= 13.49 else None
            paste(img, REAL2, 720, 990, scale=pop(t, 14.0, 0.2), angle=5) if t >= 14.0 else None
            sticker(img, 'GRANDE NOUVELLE', 540, 680, 7, GRN, BLK, angle=3, scale=pop(t, 12.4))
        if t >= 14.48:
            sticker(img, 'DU VRAI, SORTI DES MAGASINS', 540, 1420, 6, WHT, BLK, angle=2, scale=pop(t, 14.48))
    else:
        ball(img, d, t, 540, 960, (255, 120, 120))
        sticker(img, 'COMMENTE TON SIGNE', 540, 520, 8, YEL, BLK, angle=-3, scale=pop(t, 15.72, 0.2, 0.4))
        if t >= 17.12:
            sticker(img, 'BIP', 540, 1420, 16, BLK, WHT, angle=-4, scale=pop(t, 17.12, 0.12, 0.4))
            sh = shake_amt(t, 17.12, 0.25, 10)

    caption(img, d, t, 0.0, "L'HOROSCOPE DES FLOCOS", 9, 196, {'FLOCOS': RED}, cps=50, end=2.14)
    caption(img, d, t, 2.16, "BELIER : TON SWOOSH EST A L'ENVERS AUJOURD'HUI", 8, 196, {'BELIER': YEL}, end=5.1)
    caption(img, d, t, 5.12, 'LION : TON JOGGING VA DETEINDRE', 8, 196, {'LION': YEL}, end=7.58)
    caption(img, d, t, 7.6, 'SCORPION : « PERSONNE VERRA LA DIFFERENCE »', 8, 196, {'SCORPION': YEL}, end=10.94)
    caption(img, d, t, 10.96, 'LES AUTRES : ARRIVAGE DE VRAI', 8, 196, {'VRAI,': GRN, 'VRAI': GRN}, end=15.7)
    caption(img, d, t, 15.72, 'COMMENTE TON SIGNE, FILS DE', 8, 196, {'FILS': YEL})

    if 10.96 <= t < 11.08: overlay(img, WHT, 160)
    return finish(img, sh)


def plan():
    ev(0.0, 'sparkle'); ev(0.88, 'pop')
    for s_ in (2.16, 5.12, 7.6): ev(s_, 'menu'); ev(s_ + 0.02, 'sparkle')
    ev(3.2, 'whoosh'); ev(3.76, 'pop'); ev(5.4, 'pop'); ev(6.64, 'slam'); ev(8.8, 'pop'); ev(10.3, 'blip', pitch=0.6)
    ev(10.96, 'crit'); ev(12.4, 'pop'); ev(13.49, 'pop'); ev(14.0, 'pop'); ev(14.48, 'pop'); ev(15.72, 'menu')
    ev(17.12, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
