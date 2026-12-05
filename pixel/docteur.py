"""Video 14: 'Docteur, j'ai un probleme' - floquite aigue, pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 18.2
VO = os.path.join(SCR, 'dl_vo5', 'docteur.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'docteur.mp4'))

PALETTES['doc'] = {'k': (20, 18, 30), 'H': (150, 150, 160), 's': (226, 178, 136), 'e': (20, 18, 30),
                   'm': (170, 80, 70), 'W': (236, 244, 250), 'n': (60, 170, 220)}

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

FAKE = polaroid(fake_photo(), 320)
REAL = polaroid(load_photo('hero'), 200)
FEET = 1720


def ecg(d, t, flat=False):
    x0, y0, x1, y1 = 60, 400, 1020, 580
    d.rectangle([x0 - 8, y0 - 8, x1 + 8, y1 + 8], fill=GREY)
    d.rectangle([x0, y0, x1, y1], fill=(6, 20, 12))
    for x in range(x0, x1, 40):
        d.line([(x, y0), (x, y1)], fill=(14, 50, 30), width=2)
    pts = []
    for i in range(0, x1 - x0, 6):
        ph = (i / 320 - t * 1.4) % 1
        y = 0
        if not flat:
            if 0.40 < ph < 0.44: y = -60
            elif 0.44 < ph < 0.48: y = 50
            elif 0.48 < ph < 0.5: y = -20
        pts.append((x0 + i, (y0 + y1) / 2 + y))
    d.line(pts, fill=(80, 255, 120) if not flat else RED, width=5)


def ordonnance(img, d, t):
    x0, y0, x1, y1 = 470, 640, 1030, 1330
    k = ease_out((t - 9.6) / 0.3)
    yo = (1 - k) * 900
    d.rectangle([x0, y0 + yo, x1, y1 + yo], fill=(250, 250, 240))
    d.rectangle([x0, y0 + yo, x1, y0 + 80 + yo], fill=(60, 170, 220))
    draw_text_c(d, (x0 + x1) // 2, y0 + 20 + yo, 'ORDONNANCE', 7, WHT)
    if t >= 10.27:
        draw_text(d, x0 + 30, y0 + 120 + yo, '1. STOP AU 1:1', 6, RED)
        d.line([(x0 + 30, y0 + 140 + yo), (x0 + 520, y0 + 140 + yo)], fill=RED, width=6) if t >= 10.9 else None
    if t >= 11.2:
        draw_text(d, x0 + 30, y0 + 200 + yo, '2. DU VRAI', 6, (20, 120, 60))
        paste(img, REAL, x0 + 140, y0 + 420 + yo, scale=pop(t, 11.2, 0.2) * 0.9, angle=-4)
    if t >= 11.92:
        draw_text(d, x0 + 290, y0 + 280 + yo, 'SORTI', 5, BLK)
        draw_text(d, x0 + 290, y0 + 330 + yo, 'DES', 5, BLK)
        draw_text(d, x0 + 290, y0 + 380 + yo, 'MAGASINS', 5, BLK)
    for i, (s_, lab) in enumerate(((13.12, 'MATIN'), (13.52, 'MIDI'), (14.0, 'SOIR'))):
        if t >= s_:
            x = x0 + 300 + 0
            y = y0 + 470 + i * 80 + yo
            d.rectangle([x, y, x + 30, y + 30], fill=GRN)
            d.line([(x + 6, y + 16), (x + 12, y + 24), (x + 26, y + 6)], fill=WHT, width=5)
            draw_text(d, x + 44, y + 4, lab, 5, BLK)


def render(t):
    theme = 'red' if (7.12 <= t < 9.6 or t >= 14.75) else 'blue'
    img, d = S.frame(theme, t)
    sh = (0, 0)
    ecg(d, t, flat=t >= 14.75)

    # characters
    place(img, char_img('floco', 'idle', 13), 250, FEET, dy=bounce(t, 3, 4))
    name_tag(img, 'PATIENT : FLOCO', 250, FEET - 350)
    place(img, char_img('doc', 'point' if 9.6 <= t < 14.75 else 'idle', 13, flip=True), 820, FEET, dy=bounce(t, 2, 5))
    name_tag(img, 'DOCTEUR', 820, FEET - 350, (60, 170, 220))

    if t < 2.04:
        d.rectangle([420, 700, 660, 760], fill=RED); d.rectangle([510, 610, 570, 850], fill=RED)
        big3d(img, 'URGENCES', 540, 1000, 13, WHT, shade=(120, 10, 30), scale=pop(t, 0.0, 0.18, 0.4))
        bubble(img, "DOCTEUR, J'AI UN PROBLEME", 380, 1220, 6, 14, tail=(-1, 1), scale=pop(t, 0.24))
    if 2.32 <= t < 5.52:
        paste(img, FAKE, 540, 940, scale=pop(t, 2.32, 0.25), angle=4)
        if t >= 3.12:
            stamp(img, 'DETEINT', 540, 900, 10, (190, 170, 130), angle=-12, scale=pop(t, 3.12, 0.15, 0.5))
        if t >= 3.84:
            sticker(img, 'LE LOGO SE DECOLLE', 540, 1260, 6, WHT, BLK, angle=3, scale=pop(t, 3.84))
    if 5.52 <= t < 7.12:
        bubble(img, 'HMM... JE VOIS.', 760, 1220, 7, tail=(1, 1), scale=pop(t, 5.52))
        r = 90
        cx = 540 + math.sin(t * 3) * 120
        d.ellipse([cx - r, 900 - r, cx + r, 900 + r], outline=GREY, width=16)
        d.line([(cx + 64, 964), (cx + 160, 1060)], fill=(120, 80, 40), width=26)
    if 7.12 <= t < 9.6:
        stamp(img, 'FLOQUITE AIGUE', 540, 860, 9, RED, angle=-8, scale=pop(t, 7.44, 0.15, 0.5))
        if t >= 8.48:
            big3d(img, 'TRES GRAVE', 540, 1100, 11, WHT, shade=(120, 10, 30), scale=pop(t, 8.48, 0.15, 0.5))
            sh = shake_amt(t, 9.04, 0.25, 14)
    if 9.6 <= t < 14.75:
        ordonnance(img, d, t)
    if t >= 14.75:
        sticker(img, 'SI CA PASSE PAS...', 540, 820, 8, WHT, BLK, scale=pop(t, 14.75))
        if t >= 15.92:
            stamp(img, 'GROS FLOCO', 540, 1040, 11, RED, angle=-8, scale=pop(t, 16.6, 0.15, 0.5))
        if t >= 17.52:
            sticker(img, 'BIP', 540, 1250, 16, BLK, WHT, angle=-4, scale=pop(t, 17.52, 0.12, 0.4))
            sh = shake_amt(t, 17.52, 0.25, 10)

    caption(img, d, t, 0.0, "DOCTEUR, J'AI UN PROBLEME", 8, 196, cps=60, end=2.3)
    caption(img, d, t, 2.32, 'MON JOGGING NIKE DETEINT...', 8, 196, {'DETEINT...': GREY}, end=5.5)
    caption(img, d, t, 5.52, 'HMM. JE VOIS.', 10, 196, end=7.1)
    caption(img, d, t, 7.12, "C'EST UNE FLOQUITE AIGUE", 8, 196, {'FLOQUITE': RED}, end=9.58)
    caption(img, d, t, 9.6, 'TRAITEMENT : ARRETE LE 1:1', 8, 196, {'1:1.': RED, '1:1': RED}, end=11.18)
    caption(img, d, t, 11.2, 'PRENDS DU VRAI, SORTI DES MAGASINS', 8, 196, {'VRAI,': GRN}, end=13.1)
    caption(img, d, t, 13.12, 'MATIN, MIDI ET SOIR.', 9, 196, end=14.73)
    caption(img, d, t, 14.75, "SINON T'ES JUSTE UN GROS FILS DE", 8, 196, {'FILS': YEL})

    if 7.12 <= t < 7.26: overlay(img, (255, 0, 40), 160)
    return finish(img, sh)


def plan():
    for i in range(int(DUR * 1.4)):
        tt = i / 1.4 + 0.3
        if tt < 14.75: ev(tt, 'blip', pitch=1.6)
    ev(0.0, 'alarm'); ev(0.24, 'pop'); ev(2.32, 'pop'); ev(3.12, 'slam'); ev(3.84, 'fall')
    ev(5.52, 'blip', pitch=0.7); ev(7.44, 'slam'); ev(8.48, 'alarm'); ev(9.04, 'hit')
    ev(9.6, 'whoosh'); ev(10.27, 'tick'); ev(10.9, 'cut'); ev(11.2, 'pop'); ev(11.92, 'tick')
    for s_ in (13.12, 13.52, 14.0): ev(s_, 'pop')
    ev(14.75, 'drain'); ev(16.6, 'slam')
    ev(17.52, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
