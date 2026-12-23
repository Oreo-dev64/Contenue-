"""Video 73 (~12.2 s, 8-bit pixel art): 'GAME OVER !' - the hero lies K.O. under a red GAME OVER; replay: he paid
the Berlin 250 € on Vinted and his € counter drains to zero. CONTINUE ? -> OUI: a side-scrolling level on the
'FOURNISSEUR' path, he jumps into three ? blocks (AUTHENTIQUE, DÉSTOCKAGE, ÷3), NIVEAU TERMINÉ !, Discord en bio."""
import math, os
import numpy as np
from PIL import Image, ImageDraw
from pixel import *
from b3common import run, mixer, SCR

DUR = 12.2
VO = os.path.join(SCR, 'dl_vo21', 'gameover.mp3')
from vo21 import GAMEOVER as WORDS

RED = (255, 64, 72); GOLD = (255, 214, 72); GREEN = (90, 240, 130); WHITE = (255, 255, 255); SKY = (10, 8, 30)
# ------------------------------------------------------------------ hero sprite (original design, 10x16)
PAL = {'K': (12, 10, 20), 'S': (240, 190, 150), 'H': (255, 120, 40), 'h': (200, 80, 20), 'P': (40, 44, 70),
       'W': (245, 245, 245), 'E': (20, 20, 20), 'X': (255, 60, 60)}
STAND = ['...KKKK...', '..KSSSSK..', '..KSESESK.', '..KSSSSK..', '...KKKK...', '..KHHHHK..', '.KHHhHHHK.',
         '.KHHhHHHK.', '.KSHhHHSK.', '..KHHHHK..', '..KPPPPK..', '..KPKKPK..', '..KPK.KPK.', '..KPK.KPK.',
         '.KWWK.KWWK', '.KKKK.KKKK']
RUN1 = STAND[:11] + ['..KPPKPK..', '.KPK..KPK.', 'KPK....KPK', 'KWWK..KWWK', 'KKKK..KKKK']
RUN2 = STAND[:11] + ['...KPPK...', '...KPPK...', '...KPK....', '..KWWK....', '..KKKK....']
JUMP = STAND[:5] + ['.KKHHHHKK.', 'KSHHhHHHSK', '.KHHhHHHK.', '.KHHhHHHK.', '..KHHHHK..', '..KPPPPK..',
                    '.KPK..KPK.', 'KWWK..KWWK', 'KKKK..KKKK', '..........', '..........']
DEAD = [r.replace('E', 'X') for r in STAND]


def spr(rows):
    im = Image.new('RGBA', (len(rows[0]), len(rows)), (0, 0, 0, 0))
    px = im.load()
    for y, r in enumerate(rows):
        for x, c in enumerate(r):
            if c in PAL: px[x, y] = PAL[c] + (255,)
    return im


HERO = {k: spr(v).resize((20, 32), Image.NEAREST) for k, v in dict(stand=STAND, run1=RUN1, run2=RUN2, jump=JUMP, dead=DEAD).items()}
HERO['dead'] = HERO['dead'].rotate(90, expand=True)
BER = sprite('BERLIN', 62)
HEART = text_img('♥', RED, 1)
HEART0 = text_img('♥', (70, 60, 80), 1)

# ------------------------------------------------------------------ backgrounds
rng = np.random.default_rng(7)
CITY = Image.new('RGBA', (LW * 3, LH), (0, 0, 0, 0))
_d = ImageDraw.Draw(CITY)
x = 0
while x < CITY.width:
    w = int(rng.integers(14, 30)); h = int(rng.integers(40, 120))
    _d.rectangle([x, 250 - h, x + w, 250], fill=(26, 22, 58, 255))
    for wy in range(250 - h + 4, 246, 6):
        for wx in range(x + 3, x + w - 3, 5):
            if rng.random() < 0.35: _d.rectangle([wx, wy, wx + 1, wy + 1], fill=(255, 210, 110, 255))
    x += w + int(rng.integers(1, 5))
CITY2 = Image.new('RGBA', (LW * 3, LH), (0, 0, 0, 0))
_d = ImageDraw.Draw(CITY2)
x = 0
while x < CITY2.width:
    w = int(rng.integers(20, 44)); h = int(rng.integers(20, 70))
    _d.rectangle([x, 250 - h, x + w, 250], fill=(16, 14, 38, 255))
    x += w + int(rng.integers(0, 3))
GROUND_Y = 250


def ground(img, off, col=(70, 40, 110), col2=(44, 24, 72)):
    d = ImageDraw.Draw(img)
    d.rectangle([0, GROUND_Y, LW, LH], fill=col2 + (255,))
    for gx in range(-8, LW + 8, 8):
        x = gx - int(off) % 8
        d.rectangle([x, GROUND_Y, x + 7, GROUND_Y + 7], fill=col + (255,))
        d.rectangle([x, GROUND_Y, x + 7, GROUND_Y], fill=(150, 110, 200, 255))
        d.point((x + 7, GROUND_Y + 7), fill=col2 + (255,))
        x2 = gx - int(off * 1.0 + 4) % 8
        d.rectangle([x2, GROUND_Y + 12, x2 + 3, GROUND_Y + 13], fill=col + (255,))


def scene_bg(t, off=0.0, tint=None):
    img = Image.new('RGBA', (LW, LH), SKY + (255,))
    # sky gradient bands
    d = ImageDraw.Draw(img)
    for i, c in enumerate([(14, 10, 40), (20, 14, 52), (28, 18, 66), (40, 22, 80)]):
        d.rectangle([0, 120 + i * 30, LW, 250], fill=c + (255,))
    stars(img, t, 50, 3, 2)
    d.ellipse([130, 30, 150, 50], fill=(255, 240, 200, 255)); d.ellipse([136, 28, 156, 48], fill=SKY + (255,))
    img.alpha_composite(CITY2, (-int(off * 0.3) % LW - LW, 0))
    img.alpha_composite(CITY, (-int(off * 0.6) % LW - LW, 0))
    ground(img, off)
    if tint:
        img.alpha_composite(Image.new('RGBA', img.size, tint))
    return img


def hud(img, t, money, hearts, inv=()):
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, LW, 15], fill=(0, 0, 0, 200))
    ptext(img, '€', 8, 8, GOLD, 1)
    col = RED if money == 0 and int(t * 4) % 2 else WHITE
    ptext(img, f'{money:03d}', 16, 8, col, 1, anchor='l')
    for i in range(3):
        img.alpha_composite(HEART if i < hearts else HEART0, (LW - 44 + i * 13, 3))
    for i, it in enumerate(inv):
        ptext(img, it, 70 + i * 26, 8, GREEN, 1)


def hook(t):
    img = scene_bg(t, 0)
    rect(img, 0, 0, LW, LH, (60, 0, 10, 110))
    blit(img, HERO['dead'], 90, GROUND_Y - 10)
    hud(img, t, 0, 0)
    for i, (w, t0, y) in enumerate((('GAME', 0.12, 80), ('OVER', 0.6, 142))):
        if t < t0: continue
        p = kk(t, t0, 0.35)
        yy = -40 + (y + 40) * ease(p) + (math.sin(p * math.pi) * -6 if p < 1 else 0)
        ptext(img, w, 90, yy, RED, 5, shadow=(60, 0, 0))
    if t > 1.1 and int(t * 6) % 2:
        ptext(img, 'INSERT COIN', 90, 200, WHITE, 1)
    return img


def replay(t):
    t0 = 1.6
    off = min(1, kk(t, t0, 1.6)) * 60
    img = scene_bg(t, off)
    # stall with the Berlin on Vinted
    sx = 140 - off * 0.0
    d = ImageDraw.Draw(img)
    d.rectangle([sx - 30, GROUND_Y - 70, sx + 30, GROUND_Y], fill=(40, 30, 60, 255))
    d.rectangle([sx - 34, GROUND_Y - 84, sx + 34, GROUND_Y - 70], fill=RED + (255,))
    ptext(img, 'VINTED', sx, GROUND_Y - 77, WHITE, 1, shadow=(90, 0, 0))
    d.rectangle([sx - 28, GROUND_Y - 68, sx + 28, GROUND_Y - 2], fill=(220, 220, 230, 255))
    blit(img, BER, sx, GROUND_Y - 34)
    # price tag
    tg = text_img('250 €', WHITE, 1)
    d.rectangle([sx - 18, GROUND_Y - 100, sx + 18, GROUND_Y - 88], fill=RED + (255,))
    img.alpha_composite(tg, (int(sx - tg.width / 2), GROUND_Y - 99))
    # hero walks to the stall
    hx = 20 + 70 * ease(kk(t, t0, 1.6))
    fr = 'run1' if (t < t0 + 1.6 and int(t * 8) % 2) else ('run2' if t < t0 + 1.6 else 'stand')
    blit(img, HERO[fr], hx, GROUND_Y - 16)
    # coins drain at 'balles'
    money = 250
    if t >= 3.36:
        p = kk(t, 3.36, 0.8); money = int(round(250 * (1 - p)))
        for i in range(6):
            q = ((t - 3.36) * 2.4 + i / 6) % 1
            if t < 4.3:
                cx = hx + (sx - hx) * q; cy = GROUND_Y - 24 - math.sin(q * math.pi) * 30
                d.rectangle([cx, cy, cx + 2, cy + 2], fill=GOLD + (255,))
    hud(img, t, money, 3 if t < 3.8 else 0)
    if int(t * 3) % 2:
        rect(img, 8, 23, 12, 27, RED); ptext(img, 'REPLAY', 16, 26, RED, 1, anchor='l')
    dialog(img, t, WORDS, 1.65, 4.45, accent={'250': RED, 'BALLES': RED, 'VINTED.': RED, 'BERLIN': GOLD})
    return img


def cont(t):
    img = Image.new('RGBA', (LW, LH), (4, 4, 10, 255))
    stars(img, t, 30, 5, 1)
    ptext(img, 'CONTINUE ?', 90, 100, WHITE, 3)
    n = 9 - int((t - 4.48) * 6)
    ptext(img, str(max(1, n)), 90, 150, GOLD, 5)
    sel = t >= 5.1
    blink = int(t * 8) % 2 or sel
    ptext(img, ('▶ ' if blink else '  ') + 'OUI', 60, 210, GREEN if sel else WHITE, 2, anchor='m')
    ptext(img, 'NON', 125, 210, (120, 120, 140), 2)
    return img


BLOCKS = [(6.64, 'AUTHENTIQUE', GREEN, '✓'), (7.36, 'DÉSTOCKAGE', WHITE, '█'), (8.24, '÷3', GOLD, '÷3')]


def level(t):
    t0 = 5.2
    off = (t - t0) * 55
    img = scene_bg(t, off)
    d = ImageDraw.Draw(img)
    # signpost
    spx = 40 - off
    if spx > -40:
        d.rectangle([spx - 1, GROUND_Y - 30, spx + 1, GROUND_Y], fill=(120, 80, 40, 255))
        d.rectangle([spx - 30, GROUND_Y - 44, spx + 34, GROUND_Y - 30], fill=GREEN + (255,))
        ptext(img, 'FOURNISSEUR', spx + 2, GROUND_Y - 37, (10, 40, 20), 1, shadow=None)
    hx = 70
    inv = []
    jump = 0.0
    for i, (tb, label, col, icon) in enumerate(BLOCKS):
        bx = hx + (tb - t) * 55     # block arrives above the hero at tb
        by = GROUND_Y - 74
        hit = t >= tb
        if -10 < bx < LW + 10:
            bump = -3 * math.sin(math.pi * kk(t, tb, 0.15)) if hit else 0
            d.rectangle([bx - 7, by - 7 + bump, bx + 7, by + 7 + bump], fill=(140, 90, 30, 255) if hit else GOLD + (255,))
            d.rectangle([bx - 7, by - 7 + bump, bx + 7, by - 7 + bump], fill=(255, 240, 160, 255) if not hit else (170, 120, 60, 255))
            if not hit: ptext(img, '?', bx + 1, by + bump, (120, 60, 0), 1, shadow=None)
        # jump arc around tb
        jp = (t - (tb - 0.35)) / 0.7
        if 0 <= jp <= 1: jump = max(jump, math.sin(jp * math.pi) * 1.0)
        if hit:
            inv.append(icon)
            p = kk(t, tb, 0.6)
            if p < 1:
                yy = by - 14 - 26 * ease(p)
                ptext(img, label, 90, yy, col, 2)
                particles(img, t, tb, bx, by - 8, 14, col, seed=i, life=0.6, spread=30, grav=40)
    hy = GROUND_Y - 16 - jump * 34
    fr = 'jump' if jump > 0.05 else ('run1' if int(t * 10) % 2 else 'run2')
    blit(img, HERO[fr], hx, hy)
    hud(img, t, 250, 3, inv)
    dialog(img, t, WORDS, 5.2, 9.4, accent={'FOURNISSEUR :': GREEN, 'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE,': GREEN,
                                            'TROIS': GOLD, 'FOIS': GOLD, 'MOINS': GOLD, 'CHER.': GOLD})
    return img


def win(t):
    img = scene_bg(t, (9.4 - 5.2) * 55)
    d = ImageDraw.Draw(img)
    # flag
    fx = 140
    d.rectangle([fx, GROUND_Y - 90, fx + 1, GROUND_Y], fill=(220, 220, 220, 255))
    fy = GROUND_Y - 88 + min(1, kk(t, 9.44, 0.5)) * 0
    d.polygon([(fx + 2, fy), (fx + 22, fy + 6), (fx + 2, fy + 12)], fill=GREEN + (255,))
    jp = (t - 9.44) % 0.6 / 0.6
    blit(img, HERO['jump' if jp < 0.5 else 'stand'], 90, GROUND_Y - 16 - math.sin(jp * math.pi) * 14)
    for i in range(5):
        tt = 9.5 + i * 0.25
        particles(img, t, tt, 30 + i * 30, 70 + (i % 2) * 20, 24, (GOLD, GREEN, RED, WHITE, GOLD)[i], seed=10 + i, life=0.9, spread=45, grav=20)
    if t >= 9.44:
        p = ease(kk(t, 9.44, 0.3))
        ptext(img, 'NIVEAU', 90, 70 * p + 10 * (1 - p), GOLD, 4, shadow=(90, 50, 0))
        ptext(img, 'TERMINÉ !', 90, 104 * p, GOLD, 3, shadow=(90, 50, 0))
    for i, (lab, col) in enumerate((('✓ AUTHENTIQUE', GREEN), ('✓ DÉSTOCKAGE', WHITE), ('✓ 3X MOINS CHER', GOLD))):
        if t >= 9.9 + i * 0.18:
            ptext(img, lab, 90, 150 + i * 14, col, 1)
    hud(img, t, 250, 3, ['✓', '█', '÷3'])
    return img


def cta(t):
    img = win(t) if t < 10.88 else scene_bg(t, (9.4 - 5.2) * 55)
    if t >= 10.88:
        rect(img, 0, 0, LW, LH, (0, 0, 0, 120))
        jp = (t * 1.6) % 1
        blit(img, HERO['jump' if jp < 0.5 else 'stand'], 60, GROUND_Y - 16 - math.sin(jp * math.pi) * 10)
        particles(img, t, 10.9, 88, 100, 30, GREEN, seed=33, life=1.0, spread=60, grav=30)
        p = ease(kk(t, 10.88, 0.3))
        box(img, 16, 80, 160, 124, fill=(10, 40, 20), border=GREEN, border2=(20, 90, 40))
        ptext(img, 'DISCORD', 88, 93, WHITE, 2)
        ptext(img, 'EN BIO', 88, 112, GREEN, 2)
        ptext(img, 'AUTHENTIQUE - 3X MOINS CHER', 90, 138, GOLD, 1)
        if int(t * 4) % 2:
            ptext(img, 'PRESS START', 90, 154, WHITE, 1)
        # arrow to the avatar (995,1035 at full res)
        ax = 150 + math.sin(t * 8) * 3
        for i in range(3):
            ptext(img, '▶', ax - 14 + i * 6, 172, GREEN, 2)
    return img


def render(t):
    if t < 1.6: img = hook(t); sh = (int(math.sin(t * 60) * 2), 0) if (0.12 < t < 0.4 or 0.6 < t < 0.9) else (0, 0)
    elif t < 4.48: img = replay(t); sh = (0, 0)
    elif t < 5.2: img = cont(t); sh = (0, 0)
    elif t < 9.44: img = level(t); sh = (0, 0)
    else: img = cta(t); sh = (0, 0)
    fl = None
    for c, col in ((0.12, RED), (0.6, RED), (5.12, WHITE), (9.44, GOLD)):
        if c <= t < c + 0.12: fl = (col, 0.5 * (1 - (t - c) / 0.12))
    return upscale(img, t, sh, fl)


def sfx():
    out, add = mixer(DUR)
    add(0.12, noise_hit(0.3, 1), 0.35); add(0.6, noise_hit(0.3, 2), 0.35)
    add(0.75, GAMEOVER_JINGLE(), 0.12)
    for i in range(8): add(3.36 + i * 0.1, coin(), 0.05)
    for i in range(4): add(4.48 + i * 0.17, blip(660), 0.12)
    add(5.12, arp([660, 880, 1320], 0.05, 0.15), 0.12)
    for tb, *_ in BLOCKS:
        add(tb - 0.35, sweep(300, 700, 0.18, 0.5, 6), 0.07)
        add(tb, coin(), 0.12)
    add(9.44, LEVEL_JINGLE(), 0.12)
    add(10.9, arp([784, 1047], 0.06, 0.2, 0.25), 0.1)
    return out * 0.5


if __name__ == '__main__':
    run('gameover', render, sfx, VO, DUR)
