"""Video 52 (~18 s): customer reviews - dark 'review deck' concept. The real customer snaps fan out like a deck
with 5 gold stars on the shout 'ILS ONT TOUS DIT LA MÊME CHOSE !', three quotes are pulled out one by one with the
snap caption circled, '150 € sur Vinted' for the gros flocos vs a pile of arrivals, authentique / déstockage / ÷3,
an empty card 'ton avis ici', Discord en bio."""
import math, os
from PIL import Image, ImageDraw, ImageFilter
from dark import stage2, glow_num, pointer, headline, RED, WHITE, PILL_DEST
from division import W, H, INK, clamp, eo, eio, eback, k, paste, draw_ring_box, pill, font
from b3common import SRC, phone_card, stars, mixer, whoosh, impact, pop, tick, finish, run, SCR

GOLD = (255, 200, 70)
DUR = 18.3
VO = os.path.join(SCR, 'dl_vo17', 'avis.mp3')
CW = 720


def snap(name, crop_bottom=1920):
    im = Image.open(os.path.join(SRC, name)).convert('RGB')
    return im.crop((0, 0, 1080, crop_bottom))


RAW = {n: snap(n) for n in ['r8389.jpg', 'r8391.jpg', 'r8392.jpg', 'r8394.jpg', 'r8395.jpg', 'r8396.jpg']}
RAW['r8393.jpg'] = snap('r8393.jpg', 1640)  # crop out the sock at the bottom
CARD = {n: phone_card(im, CW, glow_col=GOLD, glow=0.35) for n, im in RAW.items()}
PAD = 90
DECK = ['r8396.jpg', 'r8392.jpg', 'r8389.jpg', 'r8395.jpg', 'r8394.jpg', 'r8391.jpg', 'r8393.jpg']
QUOTES = [(2.30, 'r8392.jpg', (1000, 1090)), (3.80, 'r8396.jpg', (1275, 1370)), (4.65, 'r8395.jpg', (1185, 1280))]
PILE = ['r8394.jpg', 'r8391.jpg', 'r8393.jpg', 'r8389.jpg']
PILL_AUTH = pill('AUTHENTIQUE', 42, GOLD, INK, check=True)
PILL_BIO = pill('DISCORD EN BIO', 54, GOLD, INK)
PILL_VIN = pill('SUR VINTED', 44, RED, WHITE)

WORDS = [(0.08, 'ILS'), (0.36, 'ONT'), (0.52, 'TOUS'), (0.8, 'DIT'), (0.92, 'LA'), (1.04, 'MÊME'), (1.28, 'CHOSE !'),
         (2.302, '« QUE'), (2.4, 'DU'), (2.56, 'CARRÉ,'), (2.88, 'LE'), (3.04, 'FOURNI. »'),
         (3.88, '« FULL'), (4.04, 'AUTH. »'), (4.747, '« RUNNING'), (4.88, 'CARRÉ. »'),
         (6.373, 'PENDANT'), (6.6, 'QUE'), (6.68, 'LES'), (6.8, 'GROS'), (7.0, 'FLOCOS'), (7.413, 'PAIENT'),
         (7.56, '150'), (8.08, 'BALLES'), (8.32, 'SUR'), (8.44, 'VINTED...'),
         (9.24, 'EUX,'), (9.68, 'ILS'), (9.84, 'REÇOIVENT'), (10.16, 'DES'), (10.36, 'CARTONS'), (10.84, 'ENTIERS.'),
         (11.6, 'AUTHENTIQUE.'), (12.4, 'EN'), (12.52, 'DÉSTOCKAGE.'), (13.36, 'TROIS'), (13.6, 'FOIS'), (13.76, 'MOINS'),
         (14.04, 'CHER.'), (14.62, 'LE'), (14.72, 'PROCHAIN'), (15.12, 'AVIS...'), (15.733, "C'EST"), (15.88, 'LE'),
         (15.96, 'TIEN.'), (16.627, 'LE'), (16.72, 'DISCORD'), (17.08, 'EST'), (17.2, 'EN'), (17.36, 'BIO.')]
BREAKS = [0.08, 2.302, 3.88, 4.747, 6.373, 7.413, 9.24, 11.6, 12.4, 13.36, 14.62, 15.733, 16.627]
ACC = {'CHOSE !': GOLD, 'CARRÉ,': GOLD, 'FOURNI. »': GOLD, 'AUTH. »': GOLD, 'CARRÉ. »': GOLD, 'FLOCOS': RED,
       '150': RED, 'BALLES': RED, 'VINTED...': RED, 'CARTONS': GOLD, 'ENTIERS.': GOLD, 'AUTHENTIQUE.': GOLD,
       'DÉSTOCKAGE.': GOLD, 'CHER.': GOLD, 'TIEN.': GOLD, 'DISCORD': GOLD, 'BIO.': GOLD}


def card_ring(img, t, t0, name, cx, cy, sc, ys):
    """Gold stroke drawn around the snap's own caption bar."""
    s = CW / 1080 * sc
    ox = cx - CARD[name].width * sc / 2 + PAD * sc
    oy = cy - CARD[name].height * sc / 2 + PAD * sc
    draw_ring_box(img, t, ox + 30 * s, oy + ys[0] * s, ox + 1050 * s, oy + ys[1] * s, t0=t0, col=GOLD)


def deck(img, t, open_, a=1.0, cy=1180):
    n = len(DECK)
    for i, name in enumerate(DECK):
        j = i - (n - 1) / 2
        rot = -j * 9 * open_
        x = 540 + j * 135 * open_
        y = cy + abs(j) * 40 * open_
        paste(img, CARD[name], x, y, 0.62, a, rot=rot)


def empty_card(img, t, t0, cy=1150):
    p = eback(k(t, t0, 0.5), 1.2)
    w, h = int(CW * 0.8), int(CW * 0.8 * 16 / 9)
    lay = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([20, 20, 20 + w, 20 + h], 44, fill=(14, 14, 16, 230))
    # dashed outline
    per = 2 * (w + h); seg = 28
    for s0 in range(0, int(per), seg * 2):
        pts = []
        for s in (s0, min(per, s0 + seg)):
            if s < w: pts.append((20 + s, 20))
            elif s < w + h: pts.append((20 + w, 20 + s - w))
            elif s < 2 * w + h: pts.append((20 + w - (s - w - h), 20 + h))
            else: pts.append((20, 20 + h - (s - 2 * w - h)))
        d.line(pts, fill=GOLD + (220,), width=5)
    f = font(64)
    d.text((20 + w / 2, 20 + h * 0.42), 'TON AVIS', font=f, fill=WHITE + (255,), anchor='mm')
    d.text((20 + w / 2, 20 + h * 0.42 + 80), 'ICI', font=f, fill=GOLD + (255,), anchor='mm')
    if int(t * 2.4) % 2 == 0:
        d.rectangle([20 + w / 2 + 70, 20 + h * 0.42 + 50, 20 + w / 2 + 78, 20 + h * 0.42 + 110], fill=GOLD + (255,))
    paste(img, lay, 540, cy, 0.9 + 0.1 * p, min(1, p * 1.5))
    stars(img, t, 15.96, 540, cy + h * 0.25, 30, GOLD)


def render(t):
    red = 6.3 <= t < 9.3
    img = stage2(t, RED if red else GOLD, 0.75)
    # S1 hook: deck fans open (visible from frame 0)
    if t < 2.4:
        op = 0.35 + 0.65 * eback(k(t, 0.0, 0.7), 1.2)
        out = eio(k(t, 2.15, 0.2))
        deck(img, t, op * (1 - out * 0.5), 1 - out)
        stars(img, t, 1.0, 540, 1740, 40, GOLD)
    # S2 quotes
    for qi, (t0, name, ys) in enumerate(QUOTES):
        t1 = QUOTES[qi + 1][0] if qi + 1 < len(QUOTES) else 6.1
        if t0 - 0.05 <= t < t1 + 0.25:
            e = eo(k(t, t0, 0.4))
            out = eio(k(t, t1 - 0.05, 0.3))
            x = 540 + (1 - e) * 700 - out * 760
            rot = (1 - e) * -12 + out * 10
            sc = 1.0 - out * 0.2
            paste(img, CARD[name], x, 1200, sc, 1 - out * 0.8, rot=rot)
            if e > 0.98 and out < 0.01:
                card_ring(img, t, t0 + 0.25, name, x, 1200, sc, ys)
    # S3 Vinted 150 € for the gros flocos
    if 6.2 <= t < 9.6:
        e = eback(k(t, 6.37, 0.4), 1.6)
        out = eio(k(t, 9.24, 0.3))
        a = 1 - out
        paste(img, PILL_VIN, 540, 900, e, min(1, e) * a)
        if t >= 7.5:
            p = eback(k(t, 7.56, 0.35), 2.0)
            sh = math.sin(t * 60) * 8 * (1 - k(t, 7.6, 0.6))
            paste(img, glow_num('150 €', 260, RED), 540 + sh - out * 600, 1180, p * (1 - out * 0.3), min(1, p * 2) * a)
        if t >= 8.44:
            p = eo(k(t, 8.44, 0.25))
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            d.line([(260, 1230), (260 + 560 * p, 1120)], fill=WHITE + (int(255 * a),), width=16)
            img.alpha_composite(lay)
    # S4 pile of arrivals (9.24 - 14.5)
    if 9.2 <= t < 14.7:
        out = eio(k(t, 14.45, 0.25))
        dim = 1 - 0.5 * eo(k(t, 13.3, 0.3))
        for i, name in enumerate(PILE):
            t0 = 9.3 + i * 0.4
            if t < t0: continue
            p = eback(k(t, t0, 0.45), 1.3)
            rot = [-8, 6, -3, 4][i]
            x = 540 + [-130, 120, -60, 80][i]
            y = 1220 + [0, -30, 40, -10][i] + (1 - p) * 900
            paste(img, CARD[name], x, y, 0.74, min(1, p * 2) * (1 - out) * dim, rot=rot)
        y = 1720
        if t >= 11.6:
            pa = eback(k(t, 11.6, 0.4), 1.4)
            tw = PILL_AUTH.width + PILL_DEST.width + 24
            xa = 540 if t < 12.52 else 540 + (-tw / 2 + PILL_AUTH.width / 2) * eo(k(t, 12.52, 0.3))
            paste(img, PILL_AUTH, xa, y, pa, min(1, pa) * (1 - out))
            if t >= 12.52:
                pd = eback(k(t, 12.52, 0.4), 1.4)
                paste(img, PILL_DEST, 540 + tw / 2 - PILL_DEST.width / 2, y, pd, min(1, pd) * (1 - out))
        if t >= 13.36:
            p = eback(k(t, 13.36, 0.4), 1.8)
            paste(img, glow_num('÷3', 320, GOLD), 540, 1160, p, min(1, p * 2) * (1 - out))
    # S5 empty card (14.6 - 16.6)
    if 14.55 <= t < 16.75:
        out = eio(k(t, 16.55, 0.2))
        if out < 1:
            tmp = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            empty_card(tmp, t, 14.62)
            if out > 0:
                tmp.putalpha(tmp.getchannel('A').point(lambda v: int(v * (1 - out))))
            img.alpha_composite(tmp)
    # S6 CTA
    if t >= 16.6:
        e = eback(k(t, 16.65, 0.5), 1.0)
        deck(img, t, 0.8 * e, min(1, e * 1.4), cy=1300)
        pointer(img, t, 16.72, GOLD)
        pb = eback(k(t, 17.0, 0.4), 1.4)
        paste(img, PILL_BIO, 540, 1760, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, ACC)
    return finish(img, t)


def sfx():
    out, add = mixer(DUR)
    add(0.05, impact(), 0.5); add(0.05, whoosh(0.6, 2), 0.25)
    for i in range(5): add(1.0 + i * 0.07, tick(2600 + i * 200), 0.12)
    for t0, _, _ in QUOTES: add(t0 - 0.05, whoosh(0.35, 3), 0.18)
    add(7.5, impact(), 0.35)
    for i in range(4): add(9.3 + i * 0.4, pop(), 0.18)
    add(13.36, impact(), 0.3)
    for i in range(5): add(15.96 + i * 0.07, tick(2600 + i * 200), 0.1)
    add(16.6, whoosh(0.45, 4), 0.2)
    return out


if __name__ == '__main__':
    run('avis', render, sfx, VO, DUR)
