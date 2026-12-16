"""Video 62 (~15.6 s): Nike Tokyo set - 'Vinted autopsy'. The camera dives into a real Vinted listing (250 € for
the Tokyo set) on the shout 'QUEL GENRE DE GROS FILS DE [BIP] ACHÈTE ÇA ?!', the price is ringed, then the jacket
and the pants step out of the listing as rim-lit cutouts, the 250 € tag is sliced in three (authentique /
déstockage / ÷3), GROS FLOCO is stamped on the listing, Discord en bio."""
import math, os
import numpy as np
from PIL import Image, ImageDraw
from dark import stage2, rimlit, glow_num, pointer, headline, stamp, place_product, RED, WHITE
from division import W, H, INK, eo, eio, eback, k, paste, pill, draw_ring_box
from b3common import phone_card, mixer, whoosh, impact, pop, tick, bleep, finish, run, SCR

GREEN = (90, 255, 150)
DUR = 15.6
VO = os.path.join(SCR, 'dl_vo19', 'tokyo.mp3')
D = os.path.join(SCR, 'tokyo2')

CROP = (25, 530, 1145, 2300)
CW = 860
S0 = CW / (CROP[2] - CROP[0])
VIN = phone_card(Image.open(os.path.join(D, 'vinted.png')).convert('RGB').crop(CROP), CW, glow_col=RED, glow=0.45)
PADC = 90
PRICE = (350, 1405)              # price block centre, crop coords
RING = (40, 1330, 660, 1490)

VESTE = rimlit(Image.open(os.path.join(D, 'veste_cut.png')).convert('RGBA'), 620, RED)
PANT = rimlit(Image.open(os.path.join(D, 'pant_cut.png')).convert('RGBA'), 700, RED)
VESTE_G = rimlit(Image.open(os.path.join(D, 'veste_cut.png')).convert('RGBA'), 430, GREEN)
PANT_G = rimlit(Image.open(os.path.join(D, 'pant_cut.png')).convert('RGBA'), 480, GREEN)

TAG = pill('250 € SUR VINTED', 70, RED, WHITE)
P_VESTE = pill('LA VESTE', 46, WHITE, INK)
P_BAS = pill('LE BAS', 46, WHITE, INK)
P_AUTH = pill('AUTHENTIQUE', 52, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 52, WHITE, INK, check=True)
P_BIO = pill('DISCORD EN BIO', 62, GREEN, INK)
DIV3 = glow_num('÷3', 300, GREEN)
N250 = glow_num('250 €', 230, RED)
ST_FLOCO = stamp('GROS FLOCO', 110, RED)
_g = np.clip((640 - np.arange(H)) / 220, 0, 1)[:, None] * np.ones((1, W))
TOPFADE = Image.fromarray(np.dstack([np.full((H, W, 3), 4, np.uint8), (_g * 238).astype(np.uint8)]), 'RGBA')

WORDS = [(0.08, 'QUEL'), (0.32, 'GENRE'), (0.6, 'DE'), (0.72, 'GROS'), (0.96, 'FILS'), (1.2, 'DE'), (1.62, '#BIP'),
         (2.126, 'ACHÈTE'), (2.32, 'ÇA ?!'),
         (3.264, '250'), (3.6, 'BALLES'), (4.16, "L'ENSEMBLE"), (4.64, 'NIKE'), (4.96, 'TOKYO'), (5.28, 'SUR'),
         (5.44, 'VINTED.'), (6.16, 'LA'), (6.32, 'VESTE...'), (7.12, 'LE'), (7.28, 'BAS...'),
         (8.08, 'CHEZ'), (8.24, 'MON'), (8.36, 'FOURNISSEUR :'), (9.28, 'AUTHENTIQUE,'), (9.96, 'EN'),
         (10.08, 'DÉSTOCKAGE,'), (10.96, 'TROIS'), (11.2, 'FOIS'), (11.36, 'MOINS'), (11.64, 'CHER.'),
         (12.2, 'ARRÊTE'), (12.453, "D'ÊTRE"), (12.64, 'UN'), (12.773, 'GROS'), (12.96, 'FLOCO.'),
         (13.64, 'LE'), (13.76, 'DISCORD'), (14.12, 'EST'), (14.24, 'EN'), (14.4, 'BIO.')]
BREAKS = [0.08, 3.264, 6.16, 8.08, 10.96, 12.2, 13.64]
AC = {'GROS': RED, 'ÇA ?!': RED, '250': RED, 'BALLES': RED, 'TOKYO': RED, 'VINTED.': RED, 'FOURNISSEUR :': GREEN,
      'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE,': GREEN, 'TROIS': GREEN, 'FOIS': GREEN, 'MOINS': GREEN, 'CHER.': GREEN,
      'FLOCO.': RED, 'DISCORD': GREEN, 'BIO.': GREEN}


def vinted(img, t, z, focus, cy=1150, a=1.0, rot=0):
    """Paste the listing at zoom z, sliding the price block towards (540, cy) as focus goes 0 -> 1."""
    sc = z
    w, h = VIN.size
    # price point offset from the card centre, in card pixels
    px = PADC + PRICE[0] * S0 - w / 2
    py = PADC + PRICE[1] * S0 - h / 2
    cx = 540 - px * sc * focus
    cyy = cy - py * sc * focus
    paste(img, VIN, cx, cyy, sc, a, rot=rot)
    return cx, cyy, sc


def ring_price(img, t, t0, cx, cy, sc):
    w, h = VIN.size
    ox = cx - w * sc / 2 + PADC * sc; oy = cy - h * sc / 2 + PADC * sc
    s = S0 * sc
    draw_ring_box(img, t, ox + RING[0] * s, oy + RING[1] * s, ox + RING[2] * s, oy + RING[3] * s, t0=t0, col=RED)


def sliced_tag(img, t, t0, y):
    """250 € tag cut in three; two thirds fall away."""
    tw, th = TAG.size
    for i in range(3):
        sl = TAG.crop((i * tw // 3, 0, (i + 1) * tw // 3, th))
        x = 540 - tw / 2 + (i + 0.5) * tw / 3
        if i == 0:
            m = eo(k(t, t0 + 0.35, 0.35))
            paste(img, sl, x + (540 - x) * m, y, 1.0 + 0.3 * m, 1.0)
            continue
        p = max(0.0, t - t0)
        dx = (i - 0.5) * 120 * p; dy = 900 * p * p; rot = (i * 2 - 3) * 80 * p
        paste(img, sl, x + dx, y + dy, 1.0, max(0.0, 1 - p * 1.2), rot=rot)
    if t >= t0:
        fa = int(255 * (1 - k(t, t0 + 0.3, 0.2)))
        if fa > 0:
            lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            for i in (1, 2):
                q = eo(k(t, t0 - 0.12 + i * 0.05, 0.1))
                x = 540 - tw / 2 + i * tw / 3
                d.line([(x - 18, y - th * 0.8 * q), (x + 18, y + th * 0.8 * q)], fill=WHITE + (fa,), width=8)
            img.alpha_composite(lay)


def render(t):
    green = 8.08 <= t < 12.2 or t >= 13.64
    img = stage2(t, GREEN if green else RED, 0.75)
    # S1 hook: dive into the listing towards its price
    if t < 6.2:
        z = 0.95 + 0.55 * eio(k(t, 0.0, 3.0))
        focus = eio(k(t, 0.0, 3.0))
        shake = 0
        if 1.62 <= t < 2.1: shake = 14 * math.sin(t * 90)
        out = eio(k(t, 5.9, 0.3))
        cx, cy, sc = vinted(img, t, z * (1 - 0.3 * out), focus, cy=1150 + shake, a=1 - out)
        if t >= 3.264 and out < 1:
            ring_price(img, t, 3.264, cx, cy, sc)
        if 3.264 <= t:
            p = eback(k(t, 3.264, 0.35), 1.8)
            paste(img, N250, 540, 1720, p, min(1, p) * (1 - out), rot=-6)
        img.alpha_composite(TOPFADE)
    # S2 jacket + pants step out
    if 6.0 <= t < 8.3:
        out = eio(k(t, 8.05, 0.25))
        p = eback(k(t, 6.16, 0.45), 1.2)
        place_product(img, VESTE, 360 - (1 - p) * 500, 1330, 0.95, min(1, p) * (1 - out))
        paste(img, P_VESTE, 360, 1420, min(1, p), min(1, p) * (1 - out))
        q = eback(k(t, 7.12, 0.45), 1.2)
        if q > 0:
            place_product(img, PANT, 740 + (1 - q) * 500, 1400, 0.9, min(1, q) * (1 - out))
            paste(img, P_BAS, 740, 1480, min(1, q), min(1, q) * (1 - out))
        r = eback(k(t, 7.5, 0.3), 1.6)
        paste(img, TAG, 540, 1640, r, min(1, r) * (1 - out))
    # S3 supplier: set in green, tag sliced, pills, ÷3
    if 8.0 <= t < 12.3:
        out = eio(k(t, 12.05, 0.25))
        p = eback(k(t, 8.08, 0.4), 1.2)
        place_product(img, VESTE_G, 380, 1180, 0.95 * min(1, p), min(1, p) * (1 - out))
        place_product(img, PANT_G, 720, 1230, 0.95 * min(1, p), min(1, p) * (1 - out))
        if out < 1:
            sliced_tag(img, t, 8.5, 1420)
        for t0, pl, y in ((9.28, P_AUTH, 1560), (10.08, P_DEST, 1670)):
            q = eback(k(t, t0, 0.3), 1.5)
            paste(img, pl, 540, y, q, min(1, q) * (1 - out))
        if t >= 10.96:
            q = eback(k(t, 10.96, 0.35), 2.0)
            paste(img, DIV3, 860, 860, q, min(1, q * 2) * (1 - out), rot=-10)
    # S4 gros floco stamp on the listing
    if 12.1 <= t < 13.8:
        out = eio(k(t, 13.55, 0.25))
        p = eback(k(t, 12.2, 0.35), 1.0)
        vinted(img, t, 0.62 * (0.9 + 0.1 * p), 0, cy=1150, a=min(1, p) * (1 - out), rot=3)
        q = eback(k(t, 12.773, 0.25), 2.4)
        paste(img, ST_FLOCO, 540, 1150, 1.6 - 0.6 * min(1, q), min(1, q) * (1 - out), rot=-12)
    # S5 CTA
    if t >= 13.64:
        p = eback(k(t, 13.64, 0.4), 1.2)
        place_product(img, VESTE_G, 330, 1360, 0.9 * min(1, p), min(1, p))
        place_product(img, PANT_G, 640, 1400, 0.9 * min(1, p), min(1, p))
        pointer(img, t, 13.76, GREEN)
        pb = eback(k(t, 13.76, 0.35), 1.5)
        paste(img, P_BIO, 540, 1650, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, AC)
    return finish(img, t)


def sfx():
    out, add = mixer(DUR)
    add(0.0, impact(), 0.8); add(0.0, whoosh(0.6, 1), 0.3)
    add(1.62, bleep(0.45, 1000), 1.1)
    add(3.264, impact(), 0.5)
    add(6.1, whoosh(0.4, 4), 0.25); add(7.05, whoosh(0.4, 5), 0.25)
    add(8.08, impact(), 0.45); add(8.5, whoosh(0.25, 6), 0.3)
    for t0 in (9.28, 10.08): add(t0, tick(2400), 0.2)
    add(10.96, impact(), 0.45)
    add(12.773, impact(), 0.5)
    add(13.64, whoosh(0.4, 7), 0.25)
    return out * 0.5


if __name__ == '__main__':
    run('tokyo3', render, sfx, VO, DUR)
