"""Video 25: 'Interrogatoire du gros floco' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 16.1
VO = os.path.join(SCR, 'dl_vo6', 'interro.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'interro.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

ST = os.path.join(SCR, 'stills')
REAL = polaroid(Image.open(os.path.join(ST, 'v8_20.jpg')).convert('RGBA'), 300)
REAL2 = polaroid(Image.open(os.path.join(ST, 'v6_4.jpg')).convert('RGBA'), 260)
FAKE = polaroid(fake_photo(mirror=True), 200)


def room(img, d, t):
    img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, 150)))
    # hanging lamp + light cone
    d.line([(540, 0), (540, 430)], fill=GREY, width=6)
    d.polygon([(470, 430), (610, 430), (580, 380), (500, 380)], fill=(60, 64, 70))
    fl = 70 if int(t * 13) % 17 else 30
    d.polygon([(480, 440), (600, 440), (980, 1700), (100, 1700)], fill=(255, 240, 170, fl))
    # table
    d.rectangle([140, 1420, 940, 1470], fill=(90, 60, 40))
    d.rectangle([180, 1470, 220, 1720], fill=(60, 40, 30)); d.rectangle([860, 1470, 900, 1720], fill=(60, 40, 30))


def dossier(img, d, t):
    x0, y0, x1, y1 = 600, 560, 1020, 1080
    d.rectangle([x0, y0, x1, y1], fill=(236, 214, 160))
    d.rectangle([x0, y0, x1, y0 + 60], fill=(200, 170, 110))
    draw_text(d, x0 + 20, y0 + 14, 'DOSSIER', 6, BLK)
    rows = [(1.44, 'NOM :'), (2.16, 'GROS FLOCO'), (3.12, 'METIER :'), (4.08, 'VENDEUR 1:1'),
            (5.48, 'SAMEDI :'), (6.83, 'MARCHE')]
    for i, (s_, txt) in enumerate(rows):
        if t >= s_:
            draw_text(d, x0 + 24, y0 + 90 + i * 64, txt, 5, RED if i % 2 else BLK)
    if t >= 2.16:
        paste(img, FAKE, x0 + 300, y0 + 640, scale=pop(t, 2.16, 0.2) * 0.8, angle=6)


def render(t):
    gold = 9.03 <= t < 13.6
    theme = 'gold' if gold else ('red' if t >= 13.6 else 'blue')
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if not gold:
        room(img, d, t)
        fx = 330 if t < 14.08 else 330 - (t - 14.08) * 500
        place(img, char_img('floco', 'idle', 13), fx, 1440, dy=int(math.sin(t * 30) * 3) if t < 9 else 0)
        name_tag(img, 'SUSPECT', max(140, fx), 1440 - 350)
        if t < 9.03:
            place(img, char_img('douane', 'point' if int(t * 1.2) % 2 else 'idle', 13, flip=True), 820, 1840)
            name_tag(img, 'INSPECTEUR', 820, 1840 - 350, (40, 62, 140))
            if t >= 1.3: dossier(img, d, t)
        if t < 1.44:
            big3d(img, 'INTERROGATOIRE', 540, 820, 9, WHT, shade=(90, 0, 30), scale=pop(t, 0.08, 0.18, 0.4))
        if 8.05 <= t < 9.03:
            sticker(img, "SWOOSH A L'ENVERS", 330, 980, 6, RED, WHT, angle=-5, scale=pop(t, 8.05))
        if t >= 13.6:
            # handcuffs + guilty stamp
            if fx > 0:
                d.ellipse([fx + 40, 1260, fx + 100, 1320], outline=GREY, width=10)
                d.ellipse([fx + 90, 1260, fx + 150, 1320], outline=GREY, width=10)
            stamp(img, 'COUPABLE', 600, 760, 13, RED, angle=-8, scale=pop(t, 14.08, 0.15, 0.5))
            if t >= 15.44:
                sticker(img, 'BIP', 600, 1000, 16, BLK, WHT, angle=-4, scale=pop(t, 15.44, 0.12, 0.4))
                sh = shake_amt(t, 15.44, 0.25, 10)
    else:
        sunburst(img, t, 540, 1000, 0.5, tint=(255, 220, 120))
        sticker(img, 'PENDANT CE TEMPS...', 540, 520, 7, YEL, BLK, angle=-3, scale=pop(t, 9.03, 0.2, 0.4))
        place(img, char_img('moi', 'arms_up', 13), 270, 1800, dy=bounce(t, 3, 12))
        name_tag(img, 'MOI', 270, 1800 - 350, (60, 180, 90))
        paste(img, REAL, 680, 980, scale=pop(t, 10.52, 0.25), angle=-4)
        if t >= 10.88:
            paste(img, REAL2, 820, 1350, scale=pop(t, 10.88, 0.25), angle=5)
        if t >= 11.84:
            sticker(img, 'DU VRAI', 380, 860, 10, GRN, BLK, angle=-8, scale=pop(t, 11.84))
        if t >= 12.52:
            sticker(img, 'SORTI DES MAGASINS', 540, 1650, 6, WHT, BLK, angle=2, scale=pop(t, 12.52))

    caption(img, d, t, 0.0, 'INTERROGATOIRE.', 10, 196, {'INTERROGATOIRE.': RED}, cps=40, end=1.42)
    caption(img, d, t, 1.44, 'NOM ? GROS FLOCO.', 9, 196, {'FLOCO.': YEL}, end=3.1)
    caption(img, d, t, 3.12, 'PROFESSION ? VENDEUR DE 1:1', 8, 196, {'1:1': RED}, end=5.46)
    caption(img, d, t, 5.48, "SAMEDI ? AU MARCHE, A VENDRE DES SWOOSH A L'ENVERS", 8, 196, {'SWOOSH': RED}, end=9.01)
    caption(img, d, t, 9.03, 'NOUS : UN LOT NIKE RUNNING. DU VRAI.', 8, 196, {'VRAI.': GRN}, end=13.58)
    caption(img, d, t, 13.6, 'EMMENEZ-LE, CE FILS DE', 9, 196, {'FILS': YEL})

    if 9.03 <= t < 9.15: overlay(img, WHT, 170)
    if 13.6 <= t < 13.74: overlay(img, (255, 0, 40), 150)
    return finish(img, sh)


def plan():
    ev(0.08, 'slam'); ev(0.4, 'alarm')
    for s_ in (1.44, 2.16, 3.12, 4.08, 5.48, 6.83): ev(s_, 'tick'); ev(s_ + 0.06, 'tick')
    ev(2.16, 'pop'); ev(8.05, 'pop'); ev(9.03, 'sparkle'); ev(10.52, 'pop'); ev(10.88, 'pop'); ev(11.84, 'crit')
    ev(12.52, 'pop'); ev(13.6, 'ko'); ev(14.08, 'slam')
    for i in range(4): ev(14.2 + i * 0.25, 'tick')
    ev(15.44, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
