"""Video 11: 'Un gros floco sauvage apparait' - RPG battle, pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 17.5
VO = os.path.join(SCR, 'dl_vo5', 'sauvage.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'sauvage.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

REAL = polaroid(load_photo('hero'), 260)
EN = (770, 780)    # enemy feet
PL = (300, 1400)   # player feet


def swoosh(px=5, mirror=True):
    m = Image.new('RGBA', (30, 14), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    d.polygon([(1, 6), (4, 12), (10, 12), (29, 2), (9, 9), (5, 8)], fill=(255, 255, 255))
    if mirror: m = m.transpose(Image.FLIP_LEFT_RIGHT)
    return m.resize((30 * px, 14 * px), Image.NEAREST)


SW = swoosh()


def platform(d, cx, cy, w):
    d.ellipse([cx - w, cy - 34, cx + w, cy + 34], fill=(40, 120, 70))
    d.ellipse([cx - w + 16, cy - 26, cx + w - 16, cy + 22], fill=(70, 170, 100))


def hpbox(img, d, x0, y0, name, hp, lvl):
    d.rectangle([x0 - 6, y0 - 6, x0 + 486, y0 + 126], fill=BLK)
    d.rectangle([x0, y0, x0 + 480, y0 + 120], fill=(248, 244, 224))
    draw_text(d, x0 + 20, y0 + 18, name, 5, BLK)
    draw_text(d, x0 + 470 - text_width(lvl, 5), y0 + 18, lvl, 5, BLK)
    draw_text(d, x0 + 20, y0 + 74, 'PV', 5, (220, 150, 40))
    d.rectangle([x0 + 90, y0 + 72, x0 + 460, y0 + 104], fill=BLK)
    w = int(362 * max(0, hp))
    col = GRN if hp > 0.5 else (YEL if hp > 0.2 else RED)
    if w > 0: d.rectangle([x0 + 94, y0 + 76, x0 + 94 + w, y0 + 100], fill=col)


def textbox(img, d, t, start, text, end=None, cps=40):
    if t < start or (end is not None and t >= end): return
    d.rectangle([40, 1520, 1040, 1830], fill=BLK)
    d.rectangle([52, 1532, 1028, 1818], fill=WHT)
    d.rectangle([64, 1544, 1016, 1806], outline=(70, 110, 200), width=6)
    n = int((t - start) * cps)
    lines = wrap(text, 20)
    y = 1580
    for l in lines:
        draw_text(d, 100, y, l[:max(0, n)], 7, BLK)
        n -= len(l) + 1; y += 76
    if n > 0 and int(t * 3) % 2 == 0:
        d.polygon([(960, 1760), (990, 1760), (975, 1782)], fill=RED)


def hp_at(t, keys):
    v = keys[0][1]
    for i in range(len(keys) - 1):
        (t0, v0), (t1, v1) = keys[i], keys[i + 1]
        if t >= t1: v = v1
        elif t >= t0: v = v0 + (v1 - v0) * (t - t0) / (t1 - t0); break
    return v


def render(t):
    theme = 'gold' if 10.16 <= t < 13.28 else ('red' if 2.1 <= t < 4.3 else 'blue')
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if theme == 'gold':
        sunburst(img, t, EN[0], EN[1] - 140, 0.5, tint=(255, 220, 120))

    platform(d, EN[0], EN[1], 230)
    platform(d, PL[0], PL[1], 260)

    # enemy
    ex = EN[0] + (1 - ease_out(t / 0.6)) * 700
    ko = ease_out((t - 11.6) / 0.5) if t >= 11.6 else 0
    if ko < 1:
        im = char_img('floco', 'idle', 12, flip=True)
        if ko > 0:
            im = im.rotate(-90 * ko, resample=Image.NEAREST, expand=True)
        hit = 7.84 <= t < 10.3 and int(t * 12) % 2 == 0 and t >= 9.6
        if not hit:
            place(img, im, ex, EN[1] + ko * 60, dy=bounce(t, 2.6, 4) if ko == 0 else 0)
    # player
    px_ = PL[0] - (1 - ease_out(t / 0.6)) * 700
    place(img, char_img('moi', 'arms_up' if t >= 10.16 else ('point' if 7.2 <= t < 10.16 else 'idle'), 16), px_, PL[1],
          dy=bounce(t, 2.4, 6) if not (5.76 <= t < 6.32) else bounce(t, 14, 16))

    hpbox(img, d, 60, 420, 'GROS FLOCO', hp_at(t, [(0, 1), (10.3, 1), (11.3, 0)]), 'N1')
    hpbox(img, d, 540, 1170, 'MOI', hp_at(t, [(0, 1), (3.9, 1), (4.3, 0.97)]), 'N99')

    # enemy attack: mirrored swoosh flies to the player
    if 3.01 <= t < 3.9:
        k = (t - 3.01) / 0.89
        x = EN[0] - 100 + (PL[0] + 80 - (EN[0] - 100)) * k
        y = EN[1] - 160 + (PL[1] - 220 - (EN[1] - 160)) * k - math.sin(k * math.pi) * 160
        paste(img, SW, x, y, scale=1.5, angle=k * 360)
    if 3.9 <= t < 4.3:
        sticker(img, "SWOOSH A L'ENVERS", 540, 1080, 6, RED, WHT, angle=-4, scale=pop(t, 3.9))
    if 4.32 <= t < 6.3:
        sticker(img, '-3', PL[0] + 140, PL[1] - 420, 9, WHT, BLK, scale=pop(t, 4.32))

    # menu
    if 6.36 <= t < 8.29:
        d.rectangle([470, 1100, 1040, 1500], fill=BLK)
        d.rectangle([480, 1110, 1030, 1490], fill=WHT)
        opts = [('1:1', GREY), ('CONTREFACON', GREY), ('DU VRAI', BLK), ('FUIR', GREY)]
        for i, (o, c) in enumerate(opts):
            draw_text(d, 560, 1150 + i * 84, o, 6, c)
        sel = 2 if t >= 7.0 else int(t * 5) % 4
        d.polygon([(510, 1154 + sel * 84), (510, 1190 + sel * 84), (534, 1172 + sel * 84)], fill=RED)
    # player attack: real card flies to the floco
    if 8.29 <= t < 10.3:
        k = ease_out((t - 8.29) / 0.7)
        x = PL[0] + 120 + (EN[0] - PL[0] - 120) * k
        y = PL[1] - 300 + (EN[1] - 200 - PL[1] + 300) * k
        paste(img, REAL, x, y, scale=0.6 + 0.4 * k, angle=(1 - k) * 30)
        if t >= 8.96:
            sticker(img, 'SORTI DES MAGASINS', 540, 1080, 6, GRN, BLK, angle=-3, scale=pop(t, 8.96))
    if 10.16 <= t < 11.6:
        big3d(img, 'SUPER EFFICACE !', 540, 300, 9, YEL, scale=pop(t, 10.16, 0.15, 0.5))
        sh = shake_amt(t, 10.16, 0.35, 18)
    if t >= 11.6:
        big3d(img, 'K.O.', EN[0] - 60, 600, 24, RED, shade=(90, 0, 30), scale=pop(t, 12.56, 0.15, 0.5))
        if 12.56 <= t < 12.9: sh = shake_amt(t, 12.56, 0.3, 18)
    if t >= 16.8:
        sticker(img, 'BIP', 540, 640, 16, BLK, WHT, angle=-4, scale=pop(t, 16.8, 0.12, 0.4))
        sh = shake_amt(t, 16.8, 0.25, 10)

    if t < 2.1:
        big3d(img, 'FLOCO SAUVAGE !', 540, 250, 9, YEL, scale=pop(t, 0.45, 0.2, 0.4))
    # text box (acts as caption)
    textbox(img, d, t, 0.08, 'UN GROS FLOCO SAUVAGE APPARAIT !', 2.1, cps=45)
    textbox(img, d, t, 2.1, "GROS FLOCO UTILISE : SWOOSH A L'ENVERS !", 4.32)
    textbox(img, d, t, 4.32, "CE N'EST PAS TRES EFFICACE...", 6.36)
    textbox(img, d, t, 6.36, 'A TON TOUR. QUE FAIS-TU ?', 7.2)
    textbox(img, d, t, 7.2, 'MOI UTILISE : DU VRAI !', 10.16)
    textbox(img, d, t, 10.16, "C'EST SUPER EFFICACE !", 11.57)
    textbox(img, d, t, 11.57, 'LE GROS FLOCO EST K.O. !', 13.28)
    textbox(img, d, t, 13.28, "COMMENTE « K.O. » SI T'AS DEJA BATTU UN FLOCO", 15.84)
    textbox(img, d, t, 15.84, 'CE FILS DE', cps=20)
    # hook stripes transition
    if t < 0.45:
        k = t / 0.45
        for i in range(12):
            y = i * 160
            w = int(W * (1 - k))
            if i % 2: d.rectangle([W - w, y, W, y + 160], fill=BLK)
            else: d.rectangle([0, y, w, y + 160], fill=BLK)
    if 10.16 <= t < 10.3:
        overlay(img, WHT, 180)
    return finish(img, sh)


def plan():
    ev(0.0, 'whoosh'); ev(0.3, 'alarm'); ev(0.9, 'menu')
    ev(3.01, 'whoosh'); ev(3.9, 'thud'); ev(4.32, 'blip', pitch=0.6)
    ev(6.36, 'menu')
    for i in range(4): ev(6.4 + i * 0.2, 'tick')
    ev(7.0, 'blip', pitch=1.4); ev(8.29, 'whoosh'); ev(8.96, 'pop'); ev(9.6, 'hit')
    ev(10.16, 'crit'); ev(10.3, 'drain'); ev(11.6, 'fall'); ev(12.56, 'ko'); ev(13.28, 'menu')
    ev(16.8, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
