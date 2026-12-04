"""Video 3: 'Contrôle de douane' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from engine import *
from sprites import box

DUR = 23.0
VO = os.path.join(SCR, 'dl_vo3', 'douane.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'douane.mp4'))

S = Scene()
FAKE = fake_photo()
BOX = box(12)
events = []
ev = lambda t, n, **k: events.append((t, n, k))

SCAN_X, SCAN_Y = 540, 1140      # scanner tunnel centre
MON = (140, 400, 940, 880)     # monitor rectangle


def scanner(img, d, t, alarm=False, ok=False):
    # conveyor
    d.rectangle([40, SCAN_Y + 70, 1040, SCAN_Y + 110], fill=(50, 52, 70))
    for i in range(0, 1000, 40):
        x = 40 + (i + int(t * 160)) % 1000
        d.rectangle([x, SCAN_Y + 80, x + 16, SCAN_Y + 100], fill=(80, 84, 110))
    # tunnel
    d.rectangle([SCAN_X - 190, SCAN_Y - 150, SCAN_X + 190, SCAN_Y + 75], fill=(170, 176, 196))
    d.rectangle([SCAN_X - 150, SCAN_Y - 110, SCAN_X + 150, SCAN_Y + 75], fill=(20, 22, 36))
    for i in range(0, 300, 30):  # rubber curtain
        d.rectangle([SCAN_X - 150 + i, SCAN_Y - 110, SCAN_X - 150 + i + 20, SCAN_Y + 40], fill=(40, 44, 64))
    d.rectangle([SCAN_X - 190, SCAN_Y - 150, SCAN_X + 190, SCAN_Y - 130], fill=(120, 126, 150))
    draw_text_c(d, SCAN_X, SCAN_Y - 145, 'X-RAY', 2, BLK)
    # alarm light
    on = alarm and int(t * 8) % 2 == 0
    col = RED if on else ((60, 220, 120) if ok else (90, 40, 50))
    d.rectangle([SCAN_X - 30, SCAN_Y - 200, SCAN_X + 30, SCAN_Y - 150], fill=col)
    if on:
        d.ellipse([SCAN_X - 120, SCAN_Y - 260, SCAN_X + 120, SCAN_Y - 90], fill=(255, 40, 70, 60))


def monitor(img, d, content=None, border=(170, 176, 196)):
    x0, y0, x1, y1 = MON
    d.rectangle([x0 - 22, y0 - 22, x1 + 22, y1 + 22], fill=border)
    d.rectangle([x0 - 8, y0 - 8, x1 + 8, y1 + 8], fill=BLK)
    d.rectangle([x0, y0, x1, y1], fill=(8, 20, 40))
    if content is not None:
        c = content.resize((x1 - x0, y1 - y0))
        img.alpha_composite(c, (x0, y0))
    for yy in range(y0, y1, 6):
        d.line([(x0, yy), (x1, yy)], fill=(0, 0, 0, 50))
    d.rectangle([SCAN_X - 12, y1 + 22, SCAN_X + 12, max(y1 + 22, SCAN_Y - 200)], fill=(120, 126, 150))


def fit_cover(im, w, h):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1))
    x = (im.width - w) // 2; y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


FAKE_X = fit_cover(xray(FAKE), 800, 480)
MW, MH = MON[2] - MON[0], MON[3] - MON[1]


def render(t):
    theme = 'red' if 8.1 <= t < 10.4 else 'blue'
    img, d = S.frame(theme, t)
    sh = (0, 0)
    alarm = 8.1 <= t < 10.4
    ok = t >= 18.7

    # ---------- monitor content
    content = None
    if 5.5 <= t < 12.2:
        content = FAKE_X.resize((MW, MH))
    elif 15.0 <= t < 20.4:
        fr = fit_cover(clip_frame('A', int((t - 15.0) * 18)), MW, MH)
        content = fr
    show_monitor = 3.2 <= t < 20.4
    if show_monitor:
        monitor(img, d, content, border=(255, 70, 100) if alarm and int(t * 8) % 2 == 0 else (170, 176, 196))
        if t < 5.5 or 12.2 <= t < 15.0:
            draw_text_c(d, 540, 680, 'ANALYSE...' if int(t * 3) % 2 == 0 else 'ANALYSE', 6, (90, 220, 255))
        # scan line
        if content is not None and t < 20.4:
            yy = MON[1] + int(((t * 0.8) % 1) * MH)
            d.rectangle([MON[0], yy, MON[2], yy + 6], fill=(90, 255, 200, 160))
    if 15.0 <= t < 18.7:
        sunburst(img, t, 540, 710, 0.35)
        monitor(img, d, content)

    scanner(img, d, t, alarm, ok)

    # ---------- characters
    dou_x = 150
    place(img, char_img('douane', 'point' if 3.2 <= t < 8.0 or 12.2 <= t < 12.8 else
                         ('arms_up' if 19.4 <= t < 20.3 else 'idle'), 14), dou_x + (40 if 3.2 <= t < 8 else 0),
          1640, dy=bounce(t, 1.6, 6))
    name_tag(img, 'DOUANE', dou_x, 1640 - 390, (40, 62, 140))

    # floco with his parcel
    if t < 12.4:
        fx = 880 if t > 1.2 else 1250 - 370 * ease_out(t / 1.2)
        place(img, char_img('floco', 'idle', 14, flip=True), fx, 1640, dy=bounce(t, 3, 6))
        name_tag(img, 'FLOCO', fx, 1640 - 380)
        # parcel travels into the tunnel
        bx = 760 if t < 3.2 else (760 - 220 * ease_out((t - 3.2) / 1.5))
        if t < 8.1:
            place(img, BOX, bx, SCAN_Y + 70)
        if 8.1 <= t < 10.4 and int(t * 6) % 2 == 0:
            draw_text_c(d, fx, 1640 - 480, '!!', 12, YEL, shadow=BLK)
        if t >= 10.6:  # jail bars
            k = ease_out((t - 10.6) / 0.25)
            top = 1640 - 400 - int((1 - k) * 600)
            for i in range(6):
                x = fx - 120 + i * 48
                d.rectangle([x, top, x + 14, 1650], fill=(70, 74, 90))
            d.rectangle([fx - 135, top, fx + 135, top + 18], fill=(70, 74, 90))
    # moi with his carton
    if t >= 12.2:
        mx = 880 if t > 12.9 else 1250 - 370 * ease_out((t - 12.2) / 0.7)
        pose = 'arms_up' if t >= 18.7 else 'idle'
        place(img, char_img('moi', pose, 14, flip=True), mx, 1640, dy=bounce(t, 3, 8))
        name_tag(img, 'MOI', mx, 1640 - 380, (60, 180, 90))
        if t < 15.0:
            bx = 760 if t < 13.7 else 760 - 220 * ease_out((t - 13.7) / 1.2)
            place(img, BOX, bx, SCAN_Y + 70)

    # ---------- stamps & stickers
    if 7.28 <= t < 12.2:
        sticker(img, '1:1', 790, 520, 14, RED, WHT, angle=-8, scale=pop(t, 7.28))
        sh = shake_amt(t, 7.28, 0.2, 10)
    if 8.1 <= t < 10.4:
        s = 1 if int(t * 5) % 2 == 0 else 0.0
        big3d(img, 'CONTREFACON', 540, 1480, 10, RED, shade=(90, 0, 20), scale=pop(t, 8.2) if t < 8.6 else 1)
        sh = shake_amt(t, 8.2, 0.3, 18)
    if 9.63 <= t < 12.2:
        stamp(img, 'SAISI', 540, 720, 16, RED, angle=-14, scale=pop(t, 9.63, 0.18, 0.5))
    if 18.77 <= t < 20.4:
        stamp(img, 'AUTHENTIQUE', 540, 720, 10, GRN, angle=-10, scale=pop(t, 18.77, 0.18, 0.5))
        sh = shake_amt(t, 18.77, 0.2, 12)
    tags = [(15.12, 'NIKE', YEL, 260, 560), (15.68, 'RUNNING', CYAN, 800, 640), (16.64, 'NEUF', GRN, 300, 900),
            (17.16, 'SORTI DES MAGASINS', WHT, 560, 1010)]
    for st, txt, col, x, y in tags:
        if st <= t < 18.77:
            sticker(img, txt, x, y, 7, col, BLK, angle=(-6 if x < 540 else 6), scale=pop(t, st))

    # ---------- captions
    caption(img, d, t, 0.0, 'CONTROLE DE DOUANE', 9, 200, {'DOUANE': YEL}, cps=60, end=1.28)
    caption(img, d, t, 1.28, 'LE GROS FLOCO RAMENE SON COLIS', 8, 200, {'FLOCO': YEL}, end=3.2)
    caption(img, d, t, 3.28, "QU'EST-CE QU'ON A LA ?", 8, 200, end=5.5)
    caption(img, d, t, 5.57, 'UN JOGGING NIKE... EN 1:1', 8, 200, {'1:1': RED}, end=8.1)
    caption(img, d, t, 8.21, 'CONTREFACON DETECTEE !', 9, 200, {'CONTREFACON': RED, 'DETECTEE': RED}, end=10.4)
    if 10.6 <= t < 12.2:
        caption(img, d, t, 10.6, 'ESPECE DE GROS FILS DE', 8, 200, {'FILS': YEL}, end=12.2)
        if t >= 11.7:
            sticker(img, 'BIP', 540, 380, 16, BLK, WHT, angle=-4, scale=pop(t, 11.7, 0.12, 0.4))
    caption(img, d, t, 12.23, 'AU SUIVANT.', 9, 200, end=13.1)
    caption(img, d, t, 13.12, 'MOI. MON CARTON DE DESTOCKAGE', 8, 200, {'MOI.': GRN, 'DESTOCKAGE': YEL}, end=15.0)
    caption(img, d, t, 15.12, 'QUE DU NEUF, SORTI DES MAGASINS', 8, 200, {'NEUF,': GRN, 'MAGASINS': YEL}, end=18.7)
    caption(img, d, t, 18.77, 'AUTHENTIQUE. PASSEZ, MONSIEUR.', 8, 200, {'AUTHENTIQUE.': GRN}, end=20.32)
    if t >= 20.32:
        caption(img, d, t, 20.45, "ET TOI, T'AURAIS PASSE LA DOUANE?", 9, 300, {'TOI,': YEL, 'DOUANE': YEL})
        sticker(img, 'OUI', 360, 760, 14, GRN, BLK, angle=-6, scale=pop(t, 21.0))
        sticker(img, 'NON', 720, 760, 14, RED, WHT, angle=6, scale=pop(t, 21.3))
        sticker(img, 'REPONDS EN COMMENTAIRE', 540, 960, 6, WHT, BLK, scale=pop(t, 21.7))

    # flashes
    if 8.1 <= t < 10.4 and int(t * 8) % 2 == 0:
        overlay(img, (255, 0, 40), 40)
    if 18.77 <= t < 18.9:
        overlay(img, WHT, 160 * (1 - (t - 18.77) / 0.13))
    return finish(img, sh)


def plan():
    ev(0.0, 'alarm')
    ev(1.25, 'whoosh'); ev(3.2, 'tick'); ev(3.6, 'fall')
    for i in range(6): ev(3.6 + i * 0.25, 'blip', pitch=0.6)
    ev(5.55, 'sparkle'); ev(7.28, 'slam')
    for i in range(6): ev(8.1 + i * 0.36, 'alarm')
    ev(9.63, 'slam'); ev(10.6, 'thud')
    ev(11.7, 'bip', dur=0.52)
    ev(12.2, 'whoosh'); ev(13.7, 'fall')
    for tt in (15.12, 15.68, 16.64, 17.16): ev(tt, 'pop')
    ev(18.77, 'crit'); ev(19.44, 'sparkle'); ev(20.45, 'menu'); ev(21.0, 'pop'); ev(21.3, 'pop'); ev(21.7, 'pop')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
