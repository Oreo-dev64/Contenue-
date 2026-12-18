"""Video 4: 'La météo du floco' - pixel, synced to ElevenLabs VO."""
import math, os, random, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 26.5
VO = os.path.join(SCR, 'dl_vo3', 'meteo.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'meteo.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

FR_PTS = [(0.42, 0.0), (0.62, 0.08), (0.88, 0.2), (0.84, 0.45), (0.95, 0.62), (0.82, 0.95), (0.58, 0.88),
          (0.32, 1.0), (0.2, 0.78), (0.25, 0.55), (0.05, 0.38), (0.0, 0.3), (0.22, 0.26), (0.3, 0.12)]


def make_map():
    lw, lh, px = 120, 112, 5
    m = Image.new('RGBA', (lw, lh), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    pts = [(10 + x * 100, 6 + y * 100) for x, y in FR_PTS]
    d.polygon(pts, fill=(70, 170, 90), outline=(20, 60, 30))
    d.line(pts + [pts[0]], fill=(230, 255, 230), width=1)
    return m.resize((lw * px, lh * px), Image.NEAREST)


def make_cloud(px=8, dark=False):
    m = Image.new('RGBA', (40, 20), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    c = (110, 116, 140) if dark else (235, 240, 255)
    for x, y, r in ((10, 12, 7), (19, 9, 9), (29, 12, 7)):
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    d.rectangle([5, 12, 35, 18], fill=c)
    return m.resize((40 * px, 20 * px), Image.NEAREST)


def make_sun(px=8):
    m = Image.new('RGBA', (40, 40), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    d.ellipse([10, 10, 30, 30], fill=(255, 214, 64))
    for a in range(0, 360, 45):
        x = 20 + math.cos(math.radians(a)) * 16; y = 20 + math.sin(math.radians(a)) * 16
        d.rectangle([x - 2, y - 2, x + 1, y + 1], fill=(255, 170, 40))
    return m.resize((40 * px, 40 * px), Image.NEAREST)


MAP = make_map()
CLOUD = make_cloud(); DCLOUD = make_cloud(dark=True); SUN = make_sun()
FAKE = polaroid(fake_photo(), 420)
REALS = [polaroid(load_photo('B3'), 520), polaroid(load_photo('hero'), 420), polaroid(load_photo('B2'), 520)]
random.seed(5)
DROPS = [(random.random(), random.random(), random.random()) for _ in range(26)]

BOARD = (110, 470, 970, 1180)


def board(img, d):
    x0, y0, x1, y1 = BOARD
    d.rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], fill=WHT)
    d.rectangle([x0, y0, x1, y1], fill=(30, 90, 170))
    for yy in range(y0, y1, 24):
        d.line([(x0, yy), (x1, yy)], fill=(40, 105, 190), width=2)
    img.alpha_composite(MAP, ((x0 + x1) // 2 - MAP.width // 2, y0 + 70))
    sticker(img, 'METEO DU FLOCO', (x0 + x1) // 2, y0 - 6, 5, YEL, BLK)


def rain(img, d, t, x0, x1, y0, y1, tags=True):
    for i, (rx, ry, rs) in enumerate(DROPS):
        x = x0 + rx * (x1 - x0)
        y = y0 + ((ry + t * (0.6 + rs * 0.5)) % 1) * (y1 - y0)
        if tags and i % 3 == 0:
            sticker(img, '1:1', x, y, 3, RED, WHT)
        else:
            d.rectangle([x, y, x + 6, y + 22], fill=(120, 190, 255))


def render(t):
    theme = 'red' if 9.79 <= t < 11.75 else ('gold' if 13.79 <= t < 19.5 else 'blue')
    img, d = S.frame(theme, t)
    sh = (0, 0)

    show_board = t < 6.24 or 9.79 <= t < 13.79
    if show_board:
        board(img, d)
        mx0, my0 = BOARD[0] + 90, BOARD[1] + 60
        if 2.87 <= t < 13.0:
            k = 1 - ease_out((t - 12.48) / 0.6) if t > 12.48 else 1
            for i, (cx, cy) in enumerate(((330, 630), (620, 690), (450, 850), (700, 930))):
                st = 3.6 + i * 0.25
                if t >= st:
                    off = (1 - k) * (900 if i % 2 else -900)
                    paste(img, DCLOUD, cx + off + math.sin(t * 2 + i) * 10, cy, scale=pop(t, st) * 0.8)
            if 4.56 <= t and k > 0.5:
                rain(img, d, t, 220, 860, 670, 1160)
        if 12.48 <= t < 13.79:
            k = ease_out((t - 12.48) / 0.8)
            sunburst(img, t, 540, 830, 0.4 * k, tint=(255, 220, 120))
            paste(img, SUN, 540, 1070 - 280 * k, scale=0.8 + 0.2 * k)
        if 9.79 <= t < 11.75:
            if int(t * 6) % 2 == 0:
                d.rectangle([0, 1200, W, 1290], fill=RED)
                draw_text_c(d, 540, 1222, 'ALERTE ROUGE', 8, WHT)
            stamp(img, 'ALERTE ROUGE', 540, 770, 12, RED, angle=-10, scale=pop(t, 9.79, 0.18, 0.5))
            sh = shake_amt(t, 9.8, 0.3, 16)
            if t >= 10.45:
                sticker(img, 'CA SE VOIT A 10 M', 540, 1030, 7, WHT, BLK, angle=4, scale=pop(t, 10.45))

    # flocos under the rain with discoloured Nike
    if 6.24 <= t < 9.79:
        paste(img, DCLOUD, 740, 560, scale=0.7)
        rain(img, d, t, 600, 880, 640, 1500, tags=False)
        place(img, char_img('floco', 'idle', 14, flip=True), 760, 1640, dy=bounce(t, 4, 4))
        name_tag(img, 'FLOCO', 760, 1640 - 380)
        if t >= 7.44:
            paste(img, FAKE, 330, 880, scale=pop(t, 7.44, 0.25), angle=5)
        if t >= 8.04:
            sticker(img, 'DETEINT', 330, 1180, 8, (170, 140, 100), WHT, angle=-6, scale=pop(t, 8.04))
        if t >= 8.93:
            sticker(img, 'AU 1ER LAVAGE', 330, 1290, 6, WHT, BLK, angle=4, scale=pop(t, 8.93))

    # chez moi grand soleil
    if 13.79 <= t < 19.5:
        sunburst(img, t, 540, 900, 0.6, tint=(255, 220, 120))
        paste(img, SUN, 860, 470, scale=0.55 + 0.03 * math.sin(t * 4))
        i = 0 if t < 15.9 else (1 if t < 17.4 else 2)
        st = (13.92, 15.9, 17.4)[i]
        paste(img, REALS[i], 540, 900, scale=pop(t, st, 0.25, 0.2), angle=(-4, 3, -3)[i])
        tags = [(15.56, 'NIKE', YEL, 250, 560), (16.0, 'RUNNING', CYAN, 820, 640), (16.72, 'NEUF', GRN, 250, 1150),
                (17.48, 'SORTI DES MAGASINS', WHT, 690, 1250), (18.72, 'DESTOCKAGE', PINK, 700, 1360)]
        for s_, txt, col, x, y in tags:
            if t >= s_:
                sticker(img, txt, x, y, 6 if len(txt) > 10 else 7, col, BLK, angle=(-6 if x < 540 else 6), scale=pop(t, s_))

    # presenter (moi)
    if not (6.24 <= t < 9.79):
        pose = 'point' if t < 13.79 else ('arms_up' if t < 19.5 or t >= 24.48 else 'idle')
        mx = 200 if (t < 19.5 or t >= 23.2) else 260
        if 19.5 <= t < 23.2: mx = 260
        place(img, char_img('moi', pose, 14), mx + (40 if pose == 'point' else 0), 1640, dy=bounce(t, 2.4, 8))
        name_tag(img, 'MOI', mx, 1640 - 380, (60, 180, 90))

    # le gros floco toujours sous la pluie
    if 19.5 <= t < 23.2:
        paste(img, DCLOUD, 800, 900, scale=0.75)
        rain(img, d, t, 660, 940, 980, 1600, tags=False)
        place(img, char_img('floco', 'idle', 14, flip=True), 800, 1640, dy=bounce(t, 5, 3))
        name_tag(img, 'FLOCO', 800, 1640 - 380)
        if t >= 22.6:
            sticker(img, 'BIP', 540, 520, 16, BLK, WHT, angle=-4, scale=pop(t, 22.6, 0.12, 0.4))

    # end card
    if t >= 23.26:
        big3d(img, 'DEMAIN', 540, 700, 22, YEL, scale=pop(t, 23.84, 0.25, 0.3))
        if t >= 24.48:
            sticker(img, '+ ABONNE-TOI', 540, 1000, 10, RED, WHT, scale=pop(t, 24.48, 0.2, 0.4))

    # captions
    caption(img, d, t, 0.08, 'BONJOUR A TOUS !', 9, 200, end=1.0)
    caption(img, d, t, 1.0, "C'EST L'HEURE DE LA METEO DU FLOCO", 8, 200, {'METEO': YEL, 'FLOCO': YEL}, end=2.87)
    caption(img, d, t, 2.87, "AUJOURD'HUI : AVERSES DE 1:1 SUR TOUTE LA FRANCE", 8, 200, {'1:1': RED}, end=6.24)
    caption(img, d, t, 6.24, 'LES FLOCOS SORTENT AVEC DES NIKE QUI DETEIGNENT', 8, 200, {'FLOCOS': YEL}, end=9.79)
    caption(img, d, t, 9.79, 'ALERTE ROUGE !', 10, 200, {'ROUGE': RED}, end=11.75)
    caption(img, d, t, 11.75, "MAIS ATTENTION... ECLAIRCIE A L'HORIZON", 8, 200, {'ECLAIRCIE': YEL}, end=13.79)
    caption(img, d, t, 13.79, 'CHEZ MOI : GRAND SOLEIL', 9, 200, {'SOLEIL': YEL}, end=19.5)
    caption(img, d, t, 19.52, 'ET LE GROS FLOCO ? TOUJOURS LA PLUIE, CE FILS DE', 8, 200, {'FLOCO': YEL, 'PLUIE,': CYAN}, end=23.2)
    caption(img, d, t, 23.26, 'PROCHAIN BULLETIN...', 9, 200)

    if 12.48 <= t < 12.62:
        overlay(img, WHT, 150 * (1 - (t - 12.48) / 0.14))
    if 9.79 <= t < 11.75 and int(t * 6) % 2 == 0:
        overlay(img, (255, 0, 40), 35)
    return finish(img, sh)


def plan():
    ev(0.0, 'sparkle'); ev(1.6, 'pop')
    for i in range(4): ev(3.6 + i * 0.25, 'pop')
    ev(4.56, 'whoosh'); ev(6.24, 'whoosh'); ev(7.44, 'pop'); ev(8.04, 'pop'); ev(8.93, 'pop')
    for i in range(5): ev(9.79 + i * 0.38, 'alarm')
    ev(10.45, 'pop'); ev(12.48, 'sparkle'); ev(13.79, 'crit')
    for tt in (15.56, 15.9, 16.0, 16.72, 17.4, 17.48, 18.72): ev(tt, 'pop')
    ev(19.5, 'fall'); ev(22.6, 'bip', dur=0.52)
    ev(23.84, 'slam'); ev(24.48, 'menu')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
