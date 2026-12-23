"""Video 96 (~9.0 s): 'OUVRE LE COFFRE.' A round vault door: the wheel spins, the door swings open and the lit
inside shows the authentic pieces as they are named (Aeroswift, Tokyo, Berlin). 'Que du Nike authentique': the
vault glows green, pills; 'la clé, c'est le Discord en bio': a key pops, then the CTA."""
from kit24 import *

NAME = 'coffre'
DUR = 9.0
WS = words(NAME)
T_SPIN = 0.15
T_OPEN = at(WS, 'DEDANS :') - 0.15
T_ITEMS = [at(WS, 'AEROSWIFT,'), at(WS, 'TOKYO,'), at(WS, 'BERLIN.')]
T_GREEN = at(WS, 'QUE')
T_AUTH = at(WS, 'AUTHENTIQUE,')
T_DEST = at(WS, 'DÉSTOCKAGE.')
T_KEY = at(WS, 'CLÉ,')
T_CTA = at(WS, 'LE', 7.0) - 0.05
BREAKS = [0.0, T_OPEN + 0.1, T_ITEMS[0], T_GREEN, at(WS, 'ET'), T_CTA - 0.05]
ACC = {'COFFRE.': GOLD, 'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE.': GREEN, 'NIKE': GREEN, 'CLÉ,': GOLD,
       'DISCORD': GREEN, 'BIO.': GREEN, 'AEROSWIFT,': GREEN, 'TOKYO,': GREEN, 'BERLIN.': GREEN}
HL = WS
CX, CY, R = 540, 1030, 440
KEYS = ['aero', 'tokyo', 'berlin']
XS = [CX - 225, CX, CX + 225]
TX = [CX - 310, CX, CX + 310]


@functools.lru_cache(None)
def door():
    s = 2 * R + 40
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = s / 2
    d.ellipse([c - R, c - R, c + R, c + R], fill=(78, 80, 88, 255), outline=(140, 142, 150, 255), width=10)
    d.ellipse([c - R + 50, c - R + 50, c + R - 50, c + R - 50], fill=(62, 64, 72, 255), outline=(40, 40, 46, 255), width=6)
    for i in range(16):
        a = i * math.pi / 8
        bx, by = c + (R - 25) * math.cos(a), c + (R - 25) * math.sin(a)
        d.ellipse([bx - 10, by - 10, bx + 10, by + 10], fill=(160, 162, 170, 255))
    # brushed sheen
    g = Image.new('L', (s, s), 0); gd = ImageDraw.Draw(g)
    gd.ellipse([c - R, c - R * 1.6, c + R * 0.4, c + R * 0.2], fill=40)
    sheen = Image.new('RGBA', (s, s), (255, 255, 255, 255)); sheen.putalpha(ImageChops.multiply(
        g.filter(ImageFilter.GaussianBlur(60)), im.getchannel('A')))
    im.alpha_composite(sheen)
    return im


def wheel(rot):
    s = 420
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = s / 2
    for i in range(3):
        a = rot + i * math.pi / 3
        dx, dy = 170 * math.cos(a), 170 * math.sin(a)
        d.line([(c - dx, c - dy), (c + dx, c + dy)], fill=(196, 198, 206, 255), width=22)
        for sgn in (1, -1):
            d.ellipse([c + sgn * dx - 20, c + sgn * dy - 20, c + sgn * dx + 20, c + sgn * dy + 20], fill=(220, 222, 230, 255))
    d.ellipse([c - 62, c - 62, c + 62, c + 62], fill=(150, 152, 160, 255), outline=(220, 222, 230, 255), width=8)
    return im


def wheel_rot(t):
    return 4 * math.pi * eio(k(t, T_SPIN, T_OPEN - T_SPIN))


@functools.lru_cache(None)
def inside(green):
    s = 2 * R
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s - 1, s - 1], fill=(14, 26, 18, 255) if green else (26, 22, 16, 255))
    col = GREEN if green else (255, 214, 140)
    g = Image.new('L', (s, s), 0)
    ImageDraw.Draw(g).ellipse([s * 0.15, -s * 0.2, s * 0.85, s * 0.6], fill=120)
    lg = Image.new('RGBA', (s, s), col + (255,))
    lg.putalpha(ImageChops.multiply(g.filter(ImageFilter.GaussianBlur(80)), im.getchannel('A')))
    im.alpha_composite(lg)
    d = ImageDraw.Draw(im)
    d.rectangle([40, s * 0.8, s - 40, s * 0.8 + 14], fill=(90, 84, 76, 255) if not green else (40, 90, 60, 255))
    m = Image.new('L', (s, s), 0); ImageDraw.Draw(m).ellipse([0, 0, s - 1, s - 1], fill=255)
    im.putalpha(ImageChops.multiply(im.getchannel('A'), m))
    return im


@functools.lru_cache(None)
def item(i, green):
    return flat(KEYS[i], 440, GREEN if green else (255, 214, 140), 0.4)


def rim(img, green):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.ellipse([CX - R - 26, CY - R - 26, CX + R + 26, CY + R + 26], outline=(GREEN if green else GOLD) + (255,), width=16)
    glow_layer(img, lay, 14)


@functools.lru_cache(None)
def key_icon():
    im = Image.new('RGBA', (360, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([10, 20, 130, 140], outline=GOLD + (255,), width=26)
    d.rectangle([120, 66, 340, 94], fill=GOLD + (255,))
    d.rectangle([270, 94, 296, 136], fill=GOLD + (255,)); d.rectangle([314, 94, 340, 124], fill=GOLD + (255,))
    g = im.filter(ImageFilter.GaussianBlur(10)); out = Image.new('RGBA', im.size); out.alpha_composite(g); out.alpha_composite(im)
    return out


P_AUTH = pill('AUTHENTIQUE', 68, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 68, WHITE, INK, check=True)
TAGS = [pill(NAMES[k_], 36, GREEN, INK, check=True) for k_ in KEYS]


def render(t):
    green = t >= T_GREEN
    img = stage2(t, GREEN if green else (100, 84, 50), 0.55)
    # interior (visible once the door starts to open)
    if t >= T_OPEN:
        paste(img, inside(green), CX, CY, 1, 1)
        for i in range(3):
            if t >= T_ITEMS[i] - 0.1:
                p = eback(k(t, T_ITEMS[i] - 0.1, 0.4), 1.4)
                paste(img, item(i, green), XS[i], CY - 10 + 120 * (1 - min(1, p)), 0.85 + 0.15 * min(1, p), min(1, p * 2))
                pop_in(img, TAGS[i], t, T_ITEMS[i] + 0.1, TX[i], CY + R + 75, s=1.8)
    rim(img, green)
    # door
    p = eio(k(t, T_OPEN, 0.6))
    if p < 1:
        dimg = door().copy()
        wh = wheel(wheel_rot(t))
        dimg.alpha_composite(wh, ((dimg.width - wh.width) // 2, (dimg.height - wh.height) // 2))
        sx = max(0.02, math.cos(p * math.pi * 0.48))
        w2 = max(2, int(dimg.width * sx))
        dimg = dimg.resize((w2, dimg.height), Image.BILINEAR)
        hinge = CX - R - 20
        x = hinge + w2 / 2 - 260 * p
        paste(img, dimg, x, CY, 1, 1 - 0.7 * p)
    if T_OPEN + 0.2 <= t < T_OPEN + 0.4: flash(img, 0.25 * (1 - k(t, T_OPEN + 0.2, 0.2)), (255, 220, 150))
    if green and t < T_GREEN + 0.2: flash(img, 0.25 * (1 - k(t, T_GREEN, 0.2)), GREEN)
    pop_in(img, P_AUTH, t, T_AUTH - 0.05, 540, 1665, rot=-3, s=1.8, t_out=T_KEY - 0.15)
    pop_in(img, P_DEST, t, T_DEST - 0.05, 540, 1790, rot=2, s=1.8, t_out=T_KEY - 0.15)
    pop_in(img, key_icon(), t, T_KEY - 0.05, 540, 1700, rot=-8, s=2.0, t_out=T_CTA - 0.05)
    headline(img, t, HL, BREAKS, ACC, y_top=300)
    cta(img, t, T_CTA, GREEN, y=1720)
    cues = [T_OPEN + 0.2] + T_ITEMS + [T_GREEN, T_DEST, T_KEY, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.025)), t)


def sfx():
    ticks = [T_SPIN + j * 0.08 for j in range(int((T_OPEN - T_SPIN) / 0.08))]
    return light_sfx(DUR, impacts=[T_OPEN + 0.2, T_GREEN], whooshes=[T_CTA], ticks=ticks,
                     pops=[x + 0.1 for x in T_ITEMS] + [T_DEST, T_KEY])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)
