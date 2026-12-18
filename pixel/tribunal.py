"""Video 8: 'Le tribunal des flocos' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 22.0
VO = os.path.join(SCR, 'dl_vo4', 'tribunal.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'tribunal.mp4'))

PALETTES['juge'] = {'k': (20, 18, 30), 'H': (238, 238, 238), 's': (230, 184, 140), 'e': (20, 18, 30),
                    'm': (170, 80, 70), 'W': (34, 30, 44), 'n': (250, 250, 255)}

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

W1 = 360
FAKE_M = polaroid(fake_photo(mirror=True), W1)
FAKE = polaroid(fake_photo(), W1)
SW_OFF = (-119 * W1 / 420, -65 * W1 / 420)
FEET = 1720
CARD = (720, 1180)
SLAMS = (0.0, 14.32, 16.8)


def judge(img, d, t):
    im = char_img('juge', 'idle', 13).copy()
    jd = ImageDraw.Draw(im); px = 13
    for r in range(3, 12):  # wig curls
        for c in (1, 14):
            jd.rectangle([c * px, r * px, (c + 1) * px - 1, (r + 1) * px - 1], fill=(238, 238, 238))
    place(img, im, 540, 900, dy=bounce(t, 1.5, 3))
    # bench
    d.rectangle([180, 840, 900, 1000], fill=(70, 40, 22))
    d.rectangle([200, 860, 880, 980], fill=(120, 72, 38))
    d.rectangle([440, 880, 640, 960], fill=YEL)
    draw_text_c(d, 540, 900, 'JUGE', 6, BLK)
    # gavel
    ang = 0
    for s in SLAMS:
        if s <= t < s + 0.35:
            ang = 1 - (t - s) / 0.35
    gx, gy = 780, 820
    a = math.radians(-60 + 60 * (1 - ang) if ang else 0)
    a = math.radians(-50 * ang)
    hx, hy = gx + math.cos(a) * 110, gy + math.sin(a) * 110
    d.line([(gx, gy), (hx, hy)], fill=(90, 50, 20), width=14)
    d.polygon([(hx - 30 * math.sin(a) - 20 * math.cos(a), hy + 30 * math.cos(a) - 20 * math.sin(a)),
               (hx + 30 * math.sin(a) - 20 * math.cos(a), hy - 30 * math.cos(a) - 20 * math.sin(a)),
               (hx + 30 * math.sin(a) + 20 * math.cos(a), hy - 30 * math.cos(a) + 20 * math.sin(a)),
               (hx - 30 * math.sin(a) + 20 * math.cos(a), hy + 30 * math.cos(a) + 20 * math.sin(a))],
              fill=(150, 90, 40))


def dock(img, d, t, stand):
    fx = 270
    dy = 0 if stand else 70
    if 0.88 <= t < 1.2: dy = int(70 * (1 - ease_out((t - 0.88) / 0.3)))
    place(img, char_img('floco', 'idle', 14), fx, FEET, dy=dy + bounce(t, 3, 4))
    d.rectangle([60, 1600, 480, FEET + 20], fill=(70, 40, 22))
    d.rectangle([76, 1616, 464, FEET + 4], fill=(120, 72, 38))
    sticker(img, 'ACCUSE', fx, 1670, 6, RED, WHT)
    return fx


def render(t):
    theme = 'red' if (14.32 <= t < 15.1 or 16.8 <= t < 19.0) else 'purple'
    img, d = S.frame(theme, t)
    sh = (0, 0)
    for s in SLAMS:
        a = shake_amt(t, s + 0.12, 0.3, 18)
        if a != (0, 0): sh = a

    judge(img, d, t)
    fx = dock(img, d, t, t >= 0.88)

    # hook
    if t < 1.76:
        sticker(img, 'TRIBUNAL DES FLOCOS', 540, 470, 8, YEL, BLK, angle=-3, scale=pop(t, 0.12, 0.2, 0.4))
    if 1.76 <= t < 4.0:
        sticker(img, "CHEF D'ACCUSATION :", 540, 1150, 6, WHT, BLK, angle=-2, scale=pop(t, 1.76))
        if t >= 2.92:
            big3d(img, 'GROS FLOCO', 540, 1290, 12, YEL, scale=pop(t, 2.92, 0.2, 0.4))

    # evidence
    if 4.0 <= t < 11.28:
        n = 1 if t < 8.28 else 2
        sticker(img, 'PIECE N %d' % n, CARD[0], 1440, 7, YEL, BLK, angle=4, scale=pop(t, 4.0 if n == 1 else 8.28))
        card = FAKE_M if n == 1 else FAKE
        st = 5.28 if n == 1 else 8.4
        if t >= st:
            paste(img, card, CARD[0], CARD[1], scale=pop(t, st, 0.25), angle=0)
        if n == 1 and t >= 7.04:
            ox, oy = CARD[0] + SW_OFF[0], CARD[1] + SW_OFF[1]
            r = 66 + 8 * math.sin(t * 10)
            d.ellipse([ox - r, oy - r, ox + r, oy + r], outline=RED, width=9)
            sticker(img, "SWOOSH A L'ENVERS", CARD[0] - 60, 960, 6, RED, WHT, angle=-4, scale=pop(t, 7.04))
        if n == 2 and t >= 9.76:
            stamp(img, 'DETEINT', CARD[0], CARD[1], 10, (190, 170, 130), angle=-12, scale=pop(t, 9.76, 0.15, 0.5))

    # defence
    if 11.28 <= t < 14.32:
        bubble(img, 'VOTRE DEFENSE ?', 540, 470, 7, tail=(0, 1), scale=pop(t, 11.28))
        if t >= 12.24:
            bubble(img, "C'EST DU 1:1 PREMIUM, VOTRE HONNEUR", 640, 1180, 7, 14, tail=(-1, 1), scale=pop(t, 12.24))
    if 14.32 <= t < 15.17:
        big3d(img, 'SILENCE !', 540, 1200, 15, RED, shade=(90, 0, 30), scale=pop(t, 14.32, 0.15, 0.5))

    # verdict
    if 15.17 <= t < 16.8:
        n = int((t - 15.17) / 0.4) % 3 + 1
        draw_text_c(d, 540, 1200, '.' * n, 16, WHT, shadow=BLK)
    if t >= 16.8:
        stamp(img, 'COUPABLE', 540, 1180, 15, RED, angle=-10, scale=pop(t, 16.8, 0.15, 0.6))
        k = ease_out((t - 17.0) / 0.3)
        for i in range(6):
            x = 80 + i * 76
            d.rectangle([x, 1260 - 400 * (1 - k), x + 18, FEET + 20], fill=(150, 156, 170))
        d.rectangle([60, 1260 - 400 * (1 - k), 480, 1280 - 400 * (1 - k)], fill=(150, 156, 170))
    if t >= 17.76:
        sticker(img, 'FLOCO A PERPETUITE', 540, 1390, 6, YEL, BLK, angle=3, scale=pop(t, 17.76))
    if t >= 19.0:
        sticker(img, 'COUPABLE OU PAS ?', 540, 470, 8, WHT, BLK, angle=-3, scale=pop(t, 19.0))
        sticker(img, 'COMMENTE', 760, 1560, 7, GRN, BLK, angle=5, scale=pop(t, 19.3))
    if t >= 20.38:
        sticker(img, 'BIP', 540, 1000, 16, BLK, WHT, angle=-4, scale=pop(t, 20.38, 0.12, 0.4))
        a = shake_amt(t, 20.38, 0.25, 10)
        if a != (0, 0): sh = a

    # captions
    caption(img, d, t, 0.0, 'ACCUSE, LEVEZ-VOUS.', 10, 196, {'ACCUSE,': RED}, cps=60, end=1.74)
    caption(img, d, t, 1.76, "VOUS ETES ACCUSE D'ETRE UN GROS FLOCO", 8, 196, {'FLOCO.': YEL, 'FLOCO': YEL}, end=3.98)
    caption(img, d, t, 4.0, "PIECE N 1 : SWOOSH A L'ENVERS", 8, 196, {'SWOOSH': RED}, end=8.26)
    caption(img, d, t, 8.28, 'PIECE N 2 : DETEINT AU 1ER LAVAGE', 8, 196, {'DETEINT': RED}, end=11.26)
    caption(img, d, t, 11.28, 'VOTRE DEFENSE ?', 10, 196, end=14.3)
    caption(img, d, t, 14.32, 'SILENCE !', 10, 196, {'SILENCE': RED}, cps=60, end=15.15)
    caption(img, d, t, 15.17, 'LE TRIBUNAL VOUS DECLARE...', 8, 196, end=16.78)
    caption(img, d, t, 16.8, 'COUPABLE !', 11, 196, {'COUPABLE': RED}, cps=60, end=17.74)
    caption(img, d, t, 17.76, 'FLOCO A PERPETUITE, ESPECE DE FILS DE', 8, 196, {'FILS': YEL})

    for s in (14.32, 16.8):
        if s <= t < s + 0.14:
            overlay(img, (255, 0, 40), 170 * (1 - (t - s) / 0.14))
    return finish(img, sh)


def plan():
    for s in SLAMS: ev(s + 0.12, 'slam'); ev(s + 0.14, 'thud')
    ev(0.88, 'whoosh'); ev(1.76, 'pop'); ev(2.92, 'hit')
    ev(4.0, 'menu'); ev(5.28, 'pop'); ev(7.04, 'alarm'); ev(8.28, 'menu'); ev(8.4, 'pop'); ev(9.76, 'slam')
    ev(11.28, 'blip'); ev(12.24, 'blip', pitch=1.4)
    for i in range(8): ev(15.2 + i * 0.2, 'tick')
    ev(16.8, 'ko'); ev(17.0, 'fall'); ev(17.76, 'pop'); ev(19.0, 'menu'); ev(19.3, 'pop')
    ev(20.38, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
