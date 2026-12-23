"""Video 74 (~14.3 s, 8-bit RPG): 'BIENVENUE DANS LA BOUTIQUE DES GROS FLOCOS !' - a pixel shop with a neon sign, a
merchant and an RPG buy menu (Zabuza 180 pièces d'or, Division 160). The lights dim, the wall cracks and a secret
passage opens on the green-lit room of 'mon fournisseur': same stuff, authentique, ÷3. Discord en bio."""
import math, os
import numpy as np
from PIL import Image, ImageDraw
from pixel import *
from b3common import run, mixer, SCR
from vo21 import SHOP as WORDS

DUR = 14.3
VO = os.path.join(SCR, 'dl_vo21', 'shop.mp3')
RED = (255, 64, 72); GOLD = (255, 214, 72); GREEN = (90, 240, 130); WHITE = (255, 255, 255); PINK = (255, 80, 190)
FLOOR_Y = 228

PAL = {'K': (12, 10, 20), 'S': (240, 190, 150), 'H': (255, 120, 40), 'h': (200, 80, 20), 'P': (40, 44, 70),
       'W': (245, 245, 245), 'E': (20, 20, 20), 'R': (120, 50, 170), 'r': (80, 30, 120), 'G': (255, 214, 72),
       'V': (40, 160, 90), 'v': (20, 100, 60), 'B': (130, 90, 60)}
HERO_R = ['...KKKK...', '..KSSSSK..', '..KSESESK.', '..KSSSSK..', '...KKKK...', '..KHHHHK..', '.KHHhHHHK.',
          '.KHHhHHHK.', '.KSHhHHSK.', '..KHHHHK..', '..KPPPPK..', '..KPKKPK..', '..KPK.KPK.', '..KPK.KPK.',
          '.KWWK.KWWK', '.KKKK.KKKK']
HERO_W = HERO_R[:11] + ['..KPPKPK..', '.KPK..KPK.', 'KPK....KPK', 'KWWK..KWWK', 'KKKK..KKKK']
MERCH = ['....KKKK....', '...KRRRRK...', '..KRRRRRRK..', '..KRKKKKRK..', '..KRKSESKK..', '..KRKSSSKRK.',
         '.KRRRKKKRRK.', '.KRRGRRRRRK.', 'KRRRGRRRRRRK', 'KRrRRRRRRrRK', 'KRrRRRRRRrRK', '.KRRRRRRRRK.',
         '.KRRRRRRRRK.', '..KKKKKKKK..']
MERCH2 = [r.replace('R', 'V').replace('r', 'v') for r in MERCH]


def spr(rows, sc=2):
    im = Image.new('RGBA', (len(rows[0]), len(rows)), (0, 0, 0, 0))
    px = im.load()
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c in PAL: px[x, y] = PAL[c] + (255,)
    return im.resize((im.width * sc, im.height * sc), Image.NEAREST)


HERO = spr(HERO_R); HEROW = spr(HERO_W)
M1 = spr(MERCH); M2 = spr(MERCH2)
ZAB = sprite('ZABUZA', 32); DIV = sprite('DIVISION', 28)
SHELF = [sprite('BERLIN', 26), sprite('POUMON', 22), sprite('AEROSWIFT', 26), sprite('UA', 24)]
COIN = Image.new('RGBA', (7, 7), (0, 0, 0, 0))
ImageDraw.Draw(COIN).ellipse([0, 0, 6, 6], fill=GOLD + (255,), outline=(150, 100, 0, 255))


def room(t, green=False, dim=0.0):
    wall = (28, 20, 44) if not green else (12, 34, 26)
    wall2 = (36, 26, 56) if not green else (16, 44, 34)
    img = Image.new('RGBA', (LW, LH), wall + (255,))
    d = ImageDraw.Draw(img)
    for y in range(0, FLOOR_Y, 10):          # bricks
        off = 0 if (y // 10) % 2 else 8
        for x in range(-16, LW, 16):
            d.rectangle([x + off, y, x + off + 14, y + 8], fill=wall2 + (255,))
    # floor planks
    d.rectangle([0, FLOOR_Y, LW, LH], fill=(70, 44, 30, 255) if not green else (30, 60, 40, 255))
    for y in range(FLOOR_Y, LH, 6):
        d.line([(0, y), (LW, y)], fill=(50, 30, 20, 255) if not green else (20, 44, 30, 255))
    # shelves with items
    for sy in (120, 160):
        d.rectangle([10, sy, 74, sy + 3], fill=(110, 70, 40, 255))
    if not green:
        for i, it in enumerate(SHELF):
            blit(img, it, 22 + (i % 2) * 34, (120 if i < 2 else 160) - it.height / 2)
    # counter
    d.rectangle([92, FLOOR_Y - 40, 174, FLOOR_Y], fill=(110, 70, 40, 255) if not green else (40, 110, 70, 255))
    d.rectangle([92, FLOOR_Y - 42, 174, FLOOR_Y - 38], fill=(160, 110, 60, 255) if not green else (80, 170, 110, 255))
    if dim > 0: rect(img, 0, 0, LW, LH, (0, 0, 0, int(200 * dim)))
    return img


def neon_sign(img, t, lines, col, y=34, on=True):
    flick = on and not (int(t * 13) % 11 == 0)
    box(img, 8, y - 16, LW - 9, y + 34, fill=(14, 8, 22), border=col if flick else (80, 60, 90), border2=(40, 20, 50))
    for i, l in enumerate(lines):
        ptext(img, l, 90, y - 2 + i * 22, col if flick else (90, 70, 100), 2 if len(l) <= 13 else 1)


def menu(img, t, rows, sel, col_price, y0=76, title='ACHETER'):
    box(img, 20, y0, LW - 21, y0 + 26 + 44 * len(rows), fill=(12, 12, 34))
    ptext(img, title, 90, y0 + 10, GOLD, 1)
    for i, (spr_, name, price, tr) in enumerate(rows):
        if t < tr: continue
        y = y0 + 24 + i * 44
        if i == sel and int(t * 6) % 2 == 0:
            ptext(img, '▶', 30, y + 20, WHITE, 1)
        rect(img, 36, y + 2, 70, y + 38, (200, 200, 210))
        blit(img, spr_, 53, y + 20)
        ptext(img, name, 74, y + 12, WHITE, 1, anchor='l')
        pc = col_price
        if price.startswith('÷'):
            ptext(img, price, 74, y + 28, GREEN, 2, anchor='l')
        else:
            img.alpha_composite(COIN, (74, y + 24))
            ptext(img, price + " PO", 84, y + 28, pc, 1, anchor='l')


def render(t):
    green = t >= 8.75
    sh = (0, 0); fl = None
    if not green:
        dim = ease(kk(t, 7.2, 0.4)) * 0.75
        img = room(t, False, dim)
        neon_sign(img, t, ['BOUTIQUE DES', 'GROS FLOCOS'], PINK, on=dim < 0.5)
        blit(img, M1, 134, FLOOR_Y - 40 - M1.height / 2 + 4)
        # hero walks in
        hx = -10 + 60 * ease(kk(t, 0.0, 1.6))
        if t >= 7.3: hx += 80 * ease(kk(t, 7.6, 1.1))
        walking = (t < 1.6) or (7.6 <= t < 8.7)
        blit(img, HEROW if walking and int(t * 8) % 2 else HERO, hx, FLOOR_Y - 16)
        # buy menu
        if 2.5 <= t < 7.2:
            sel = 0 if t < 5.4 else 1
            rows = [(ZAB, 'ZABUZA', '180', 3.24), (DIV, 'DIVISION', '160', 5.52)]
            menu(img, t, rows, sel, RED)
            if t >= 4.08 and t < 5.4:
                ptext(img, 'TROP CHER !', 90, 186, RED, 2) if int(t * 5) % 2 else None
        # secret crack in the wall
        if t >= 7.3:
            d = ImageDraw.Draw(img)
            p = kk(t, 7.3, 1.3)
            cx = 168
            pts = [(cx, 150), (cx - 4, 162), (cx + 2, 172), (cx - 5, 186), (cx + 1, 198), (cx - 3, FLOOR_Y)]
            n = int(1 + p * (len(pts) - 1))
            d.line(pts[:n + 1], fill=GREEN + (255,), width=1)
            if t >= 8.12:
                q = kk(t, 8.12, 0.6)
                d.rectangle([cx - 14 * q, 150, cx + 10, FLOOR_Y], fill=(90, 240, 130, int(220 * q)))
                particles(img, t, 8.12, cx, 170, 26, (120, 100, 90), seed=5, life=0.7, spread=40, grav=80)
        ptext(img, 'CHUT...', 90, 186, GREEN, 2) if 7.3 <= t < 8.7 and int(t * 3) % 2 else None
        if t >= 8.6: fl = (GREEN, 0.8 * kk(t, 8.6, 0.15))
    else:
        img = room(t, True)
        stars(img, t, 26, 9, 0, GREEN)
        neon_sign(img, t, ['MON', 'FOURNISSEUR'], GREEN)
        blit(img, M2, 134, FLOOR_Y - 40 - M2.height / 2 + 4)
        blit(img, HERO, 16, FLOOR_Y - 16)
        if t < 13.0:
            rows = [(ZAB, 'ZABUZA', '÷3', 10.35), (DIV, 'DIVISION', '÷3', 10.5)]
            menu(img, t, rows, -1, GREEN, title='MÊME STUFF')
            if t >= 11.12:
                ptext(img, '✓ AUTHENTIQUE', 96, 202, GREEN, 2)
            if t >= 11.92:
                p = ease(kk(t, 11.92, 0.25))
                ptext(img, '3X MOINS CHER', 96, 222, GOLD, 1 if p < 0.5 else 2)
            particles(img, t, 11.12, 90, 186, 24, GREEN, seed=8, life=0.8, spread=50, grav=10)
        else:
            rect(img, 0, 60, LW, 222, (0, 0, 0, 120))
            box(img, 16, 96, 160, 140, fill=(10, 40, 20), border=GREEN, border2=(20, 90, 40))
            ptext(img, 'DISCORD', 88, 109, WHITE, 2)
            ptext(img, 'EN BIO', 88, 128, GREEN, 2)
            ax = 150 + math.sin(t * 8) * 3
            for i in range(3): ptext(img, '▶', ax - 14 + i * 6, 172, GREEN, 2)
            particles(img, t, 13.1, 88, 118, 30, GREEN, seed=21, life=1.0, spread=60, grav=20)
        if t < 8.9: fl = (GREEN, 0.8 * (1 - kk(t, 8.75, 0.15)))
    dialog(img, t, WORDS, 0.0, 13.0, accent={'GROS': PINK, 'FLOCOS !': PINK, 'ZABUZA': GOLD, '180': RED,
                                              "D'OR.": GOLD, 'DIVISION ?': GOLD, '160.': RED, 'SECRET...': GREEN,
                                              'PASSAGE': GREEN, 'FOURNISSEUR :': GREEN, 'AUTHENTIQUE,': GREEN,
                                              'TROIS': GOLD, 'FOIS': GOLD, 'MOINS': GOLD, 'CHER.': GOLD})
    if t >= 13.0:
        dialog(img, t, [(13.08, 'LE'), (13.2, 'DISCORD'), (13.6, 'EST'), (13.72, 'EN'), (13.88, 'BIO.')], 13.0, 99,
               accent={'DISCORD': GREEN, 'BIO.': GREEN})
    return upscale(img, t, sh, fl)


def sfx():
    out, add = mixer(DUR)
    add(0.0, arp([523, 659, 784, 1047], 0.07, 0.25, 0.25), 0.12)
    for tt in (3.24, 5.52): add(tt, blip(990), 0.14)
    for tt in (4.08, 6.24): add(tt, square(140, 0.18, 0.5, 8), 0.12)
    add(7.3, sweep(400, 120, 1.0, 0.5, 1.5), 0.05)
    add(8.12, noise_hit(0.5, 4), 0.3)
    add(8.75, arp([392, 523, 659, 784, 1047], 0.06, 0.4, 0.25), 0.12)
    add(11.12, coin(), 0.12); add(11.92, coin(), 0.12)
    add(13.1, arp([784, 1047], 0.06, 0.2, 0.25), 0.1)
    return out * 0.5


if __name__ == '__main__':
    run('shop', render, sfx, VO, DUR)
