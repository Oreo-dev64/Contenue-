"""Video 10: 'Quiz : t'es un floco ?' - pixel, synced to ElevenLabs VO."""
import math, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 26.0
VO = os.path.join(SCR, 'dl_vo4', 'quiz.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'quiz.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))

CW = 380
LEFT = polaroid(fake_photo(mirror=True), CW)
RIGHT = polaroid(load_photo('hero'), CW)
FAKE = polaroid(fake_photo(), 420)
REAL = polaroid(load_photo('hero'), 360)
SW = (-119 * CW / 420, -65 * CW / 420)
LP, RP = (285, 900), (795, 900)


def hud(img, d, t, q):
    d.rectangle([190, 450, 890, 530], fill=BLK)
    d.rectangle([198, 458, 882, 522], fill=(40, 48, 80))
    draw_text_c(d, 540, 470, 'QUESTION %d/3' % q, 6, YEL)


def button(img, txt, cx, cy, col, on, t):
    sc = 1.0 + (0.08 * math.sin(t * 14) if on else 0)
    sticker(img, txt, cx, cy, 9, col if on else (70, 70, 90), BLK if on else WHT, scale=sc)


def check(d, cx, cy, col=GRN, s=10):
    pts = [(0, 3), (1, 4), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1), (7, 0)]
    for x, y in pts:
        d.rectangle([cx + (x - 4) * s, cy + (y - 3) * s, cx + (x - 3) * s - 1, cy + (y - 2) * s - 1], fill=col)
        d.rectangle([cx + (x - 4) * s, cy + (y - 2) * s, cx + (x - 3) * s - 1, cy + (y - 1) * s - 1], fill=col)


def render(t):
    if 5.73 <= t < 8.72 or 13.52 <= t < 15.28 or 20.28 <= t < 21.0:
        theme = 'gold' if 20.28 <= t < 21.0 else 'blue'
    else:
        theme = 'blue'
    if 23.0 <= t: theme = 'red'
    if 20.99 <= t < 23.0: theme = 'gold'
    img, d = S.frame(theme, t)
    sh = (0, 0)

    # ---- Q1: lequel est le vrai
    if t < 8.72:
        hud(img, d, t, 1)
        paste(img, LEFT, *LP, scale=pop(t, 0.0, 0.18, 0.3), angle=-3)
        paste(img, RIGHT, *RP, scale=pop(t, 0.12, 0.18, 0.3), angle=3)
        sticker(img, 'GAUCHE', LP[0], 1210, 7, WHT, BLK, scale=pop(t, 2.19))
        sticker(img, 'DROITE', RP[0], 1210, 7, WHT, BLK, scale=pop(t, 2.72))
        # 3 second bar
        if t < 5.73:
            k = max(0.0, min(1.0, (t - 0.0) / 5.6))
            d.rectangle([140, 1320, 940, 1360], fill=BLK)
            d.rectangle([148, 1328, 148 + int(784 * (1 - k)), 1352], fill=RED if k > 0.6 else YEL)
        for s_, n in ((3.44, '3'), (4.32, '2'), (5.16, '1')):
            if s_ <= t < s_ + 0.86 and t < 5.73:
                big3d(img, n, 540, 1530, 26, YEL, scale=pop(t, s_, 0.15, 0.5))
        if t >= 5.73:
            r = 250
            d.rectangle([RP[0] - 215, RP[1] - 290, RP[0] + 215, RP[1] + 290], outline=GRN, width=12)
            stamp(img, 'VRAI', RP[0], 1450, 10, GRN, angle=-8, scale=pop(t, 5.73, 0.15, 0.5))
            stamp(img, 'FLOCO', LP[0], 1450, 10, RED, angle=8, scale=pop(t, 6.0, 0.15, 0.5))
        if t >= 6.72:
            ox, oy = LP[0] + SW[0], LP[1] + SW[1]
            rr = 64 + 8 * math.sin(t * 10)
            d.ellipse([ox - rr, oy - rr, ox + rr, oy + rr], outline=RED, width=9)
            sticker(img, "A L'ENVERS", LP[0], 620, 6, RED, WHT, angle=-5, scale=pop(t, 7.0))

    # ---- Q2: vrai ou floco
    elif t < 15.28:
        hud(img, d, t, 2)
        paste(img, FAKE, 540, 900, scale=pop(t, 8.72, 0.2, 0.3), angle=-2)
        if t >= 10.6:
            sticker(img, 'DETEINT AU 1ER LAVAGE', 540, 1240, 6, WHT, BLK, angle=3, scale=pop(t, 10.6))
        if t >= 12.12:
            win = t >= 13.52
            button(img, 'VRAI', 310, 1440, GRN, (not win) and int(t * 4) % 2 == 0, t)
            button(img, 'FLOCO', 770, 1440, RED, win or int(t * 4) % 2 == 1, t)
            if win:
                check(d, 770, 1580, GRN, 12)
                sticker(img, 'EVIDEMMENT', 540, 1700, 7, YEL, BLK, angle=-4, scale=pop(t, 14.24))

    # ---- Q3: du destockage
    elif t < 20.99:
        hud(img, d, t, 3)
        place(img, char_img('moi', 'arms_up' if t >= 20.28 else 'idle', 14), 300, 1640, dy=bounce(t, 2.4, 8))
        paste(img, REAL, 720, 960, scale=pop(t, 16.19, 0.25), angle=4)
        if t >= 17.0:
            sticker(img, 'DESTOCKAGE', 720, 640, 8, PINK, WHT, angle=-6, scale=pop(t, 17.0))
        if 17.76 <= t < 20.28:
            sticker(img, 'SORTI DES MAGASINS', 640, 1270, 6, WHT, BLK, angle=3, scale=pop(t, 17.76))
        if 18.84 <= t < 20.28:
            n = int((t - 18.84) / 0.3) % 3 + 1
            draw_text_c(d, 540, 1420, '?' * n, 14, YEL, shadow=BLK)
        if t >= 20.28:
            sunburst(img, t, 540, 1000, 0.5, tint=(120, 255, 160))
            big3d(img, 'VRAI !', 540, 1220, 18, GRN, shade=(10, 90, 40), scale=pop(t, 20.28, 0.15, 0.5))
            sh = shake_amt(t, 20.28, 0.25, 12)

    # ---- score
    else:
        if t < 23.0:
            sunburst(img, t, 540, 900, 0.5, tint=(255, 220, 120))
            big3d(img, '3 SUR 3', 540, 760, 14, GRN, shade=(10, 90, 40), scale=pop(t, 20.99, 0.2, 0.4))
            if t >= 21.88:
                sticker(img, "T'ES PAS UN FLOCO", 540, 1000, 8, WHT, BLK, angle=-3, scale=pop(t, 21.88))
            place(img, char_img('moi', 'arms_up', 14), 540, 1640, dy=bounce(t, 3, 12))
        else:
            big3d(img, '0 SUR 3', 540, 760, 14, RED, shade=(90, 0, 30), scale=pop(t, 23.0, 0.2, 0.4))
            place(img, char_img('floco', 'idle', 14), 540, 1640, dy=bounce(t, 4, 4))
            name_tag(img, 'FLOCO', 540, 1640 - 380)
            if t >= 23.63:
                sticker(img, 'MDR', 820, 1200, 12, PINK, WHT, angle=8 + 4 * math.sin(t * 30), scale=pop(t, 23.63))
            if t >= 25.28:
                sticker(img, 'BIP', 540, 1000, 16, BLK, WHT, angle=-4, scale=pop(t, 25.28, 0.12, 0.4))
                sh = shake_amt(t, 25.28, 0.25, 10)
        sticker(img, 'COMMENTE TON SCORE', 540, 1780, 7, YEL, BLK, scale=pop(t, 21.2, 0.2, 0.4))

    # captions
    caption(img, d, t, 0.0, "T'AS 3 SECONDES. LEQUEL EST LE VRAI ?", 8, 196, {'3': YEL, 'VRAI': GRN}, cps=70, end=3.42)
    caption(img, d, t, 3.44, '3... 2... 1...', 10, 196, cps=6, end=5.71)
    caption(img, d, t, 5.73, "DROITE ! LE SWOOSH DE GAUCHE EST A L'ENVERS", 8, 196, {'DROITE': GRN, 'SWOOSH': RED}, end=8.7)
    caption(img, d, t, 8.72, 'CE JOGGING A DETEINT AU 1ER LAVAGE', 8, 196, {'DETEINT': GREY}, end=12.1)
    caption(img, d, t, 12.12, 'VRAI OU FLOCO ?', 10, 196, {'FLOCO': RED}, end=13.5)
    caption(img, d, t, 13.52, 'FLOCO, EVIDEMMENT.', 10, 196, {'FLOCO,': RED}, end=15.26)
    caption(img, d, t, 15.28, 'LE MEC QUI PREND DU DESTOCKAGE, IL PORTE DU...', 8, 196, {'DESTOCKAGE,': PINK}, end=20.26)
    caption(img, d, t, 20.28, 'DU VRAI !', 11, 196, {'VRAI': GRN}, cps=60, end=20.97)
    caption(img, d, t, 20.99, "3 SUR 3 ? T'ES PAS UN FLOCO", 8, 196, {'3': GRN}, end=22.98)
    caption(img, d, t, 23.0, 'ZERO ? GROS FILS DE', 9, 196, {'ZERO': RED, 'FILS': YEL})

    if 5.73 <= t < 5.86 or 20.28 <= t < 20.4:
        overlay(img, WHT, 150)
    if 23.0 <= t < 23.14:
        overlay(img, (255, 0, 40), 170 * (1 - (t - 23.0) / 0.14))
    return finish(img, sh)


def plan():
    ev(0.0, 'pop'); ev(0.12, 'pop'); ev(2.19, 'blip'); ev(2.72, 'blip', pitch=1.2)
    for s_ in (3.44, 4.32, 5.16): ev(s_, 'tick'); ev(s_ + 0.02, 'blip', pitch=0.8)
    ev(5.73, 'crit'); ev(6.0, 'slam'); ev(6.72, 'alarm')
    ev(8.72, 'whoosh'); ev(10.6, 'pop'); ev(12.12, 'menu'); ev(13.52, 'crit'); ev(14.24, 'pop')
    ev(15.28, 'whoosh'); ev(16.19, 'pop'); ev(17.0, 'pop'); ev(17.76, 'pop')
    for i in range(5): ev(18.9 + i * 0.28, 'tick')
    ev(20.28, 'sparkle'); ev(20.3, 'slam'); ev(20.99, 'crit'); ev(21.2, 'menu'); ev(21.88, 'pop')
    ev(23.0, 'ko'); ev(23.63, 'blip', pitch=1.4)
    ev(25.28, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
