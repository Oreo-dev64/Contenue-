"""Video 98 (~10.6 s): 'TA LISTE DE NOËL RUNNING ?' A Christmas wish list on a paper card under falling snow: each
line (Aeroswift, Tokyo, Berlin, Authentique & déstockage) writes in and gets ticked on 'coché'. Discord CTA."""
from kit24 import *

NAME = 'liste'
DUR = 10.6
WS = words(NAME)
T_ROW = [at(WS, 'AEROSWIFT.'), at(WS, 'TOKYO.'), at(WS, 'BERLIN.'), at(WS, 'AUTHENTIQUE,')]
T_CHK = [at(WS, 'COCHÉ.'), at(WS, 'COCHÉ.', 3.5), at(WS, 'COCHÉ.', 5.0), at(WS, 'COCHÉ.', 8.0)]
T_CTA = at(WS, 'LE', 8.5) - 0.05
BREAKS = [0.0, T_ROW[0], T_ROW[1], T_ROW[2], T_ROW[3], T_CTA - 0.05]
ACC = {'NOËL': RED, 'RUNNING ?': WHITE, 'COCHÉ.': GREEN, 'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE.': GREEN,
       'DISCORD': GREEN, 'BIO.': GREEN}
HL = WS
CX, CY = 540, 1060
PW, PH = 840, 1000
ROWS = [('aero', 'Aeroswift'), ('tokyo', 'Tokyo'), ('berlin', 'Berlin'), (None, 'Authentique · déstockage')]
ROW_Y0, ROW_H = 190, 195
PAPER = (244, 240, 230)


@functools.lru_cache(None)
def paper():
    im = Image.new('RGBA', (PW, PH), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, PW - 1, PH - 1], 26, fill=PAPER + (255,))
    for j in range(4):
        y = ROW_Y0 + (j + 1) * ROW_H - 12
        d.line([(50, y), (PW - 50, y)], fill=(210, 200, 185, 255), width=3)
    d.line([(150, 170), (150, PH - 40)], fill=(225, 120, 120, 255), width=3)
    d.text((PW / 2, 100), 'MA LISTE DE NOËL', font=font(66, 'InterDisplay-Black'), fill=(190, 30, 40), anchor='mm')
    # ribbon + bow
    d.rectangle([PW / 2 - 24, -10, PW / 2 + 24, 30], fill=(200, 30, 40, 255))
    return im


@functools.lru_cache(None)
def row_img(i):
    key, label = ROWS[i]
    im = Image.new('RGBA', (PW - 80, ROW_H - 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x = 120
    if key:
        th = cut(key); sc = 160 / th.height
        th = th.resize((round(th.width * sc), 160), Image.LANCZOS)
        im.alpha_composite(th, (x + (120 - th.width) // 2, 8)); x += 150
    d.text((x, (ROW_H - 20) / 2), label, font=font(56 if key else 50, 'InterDisplay-Black'), fill=(28, 28, 32), anchor='lm')
    return im


def checkbox(lay, x, y, p):
    d = ImageDraw.Draw(lay)
    s = 34
    d.rounded_rectangle([x - s, y - s, x + s, y + s], 10, outline=(60, 60, 66, 255), width=5,
                        fill=GREEN + (255,) if p > 0 else None)
    if p > 0:
        a = (x - 18, y); b = (x - 5, y + 15); c = (x + 22, y - 18)
        p1 = min(1, p * 2); p2 = max(0, p * 2 - 1)
        d.line([a, (a[0] + (b[0] - a[0]) * p1, a[1] + (b[1] - a[1]) * p1)], fill=INK + (255,), width=9)
        if p2: d.line([b, (b[0] + (c[0] - b[0]) * p2, b[1] + (c[1] - b[1]) * p2)], fill=INK + (255,), width=9)


@functools.lru_cache(None)
def flake(r):
    s = int(r * 4)
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = s / 2
    for j in range(3):
        a = j * math.pi / 3
        d.line([(c - r * math.cos(a), c - r * math.sin(a)), (c + r * math.cos(a), c + r * math.sin(a))],
               fill=(255, 255, 255, 200), width=max(2, int(r / 5)))
    return im


def snow(img, t):
    for i in range(26):
        r = 8 + (i % 4) * 4
        x = (i * 0.618 % 1) * W + 30 * math.sin(t * 0.8 + i)
        y = ((i * 0.377 % 1) * (H + 200) + t * (60 + (i % 5) * 18)) % (H + 200) - 100
        paste(img, flake(r), x, y, 1, 0.5 + 0.1 * (i % 4), t * 30 + i * 20)


def render(t):
    img = stage2(t, GREEN if t >= T_CHK[3] else (120, 40, 44), 0.5)
    snow(img, t)
    lay = paper().copy()
    for i in range(4):
        if t >= T_ROW[i] - 0.1:
            p = k(t, T_ROW[i] - 0.1, 0.35)
            r = row_img(i)
            w = int(r.width * eo(p))  # writes in left to right
            if w > 0:
                lay.alpha_composite(r.crop((0, 0, w, r.height)), (40, ROW_Y0 + i * ROW_H))
        cy = ROW_Y0 + i * ROW_H + (ROW_H - 20) / 2
        if t >= T_ROW[i] - 0.1:
            checkbox(lay, 100, cy, k(t, T_CHK[i] - 0.05, 0.25) if t >= T_CHK[i] - 0.05 else 0)
    q = eo(k(t, 0.0, 0.45))
    out = eio(k(t, T_CTA - 0.1, 0.4))
    paste(img, lay, CX, CY + 80 * (1 - q) - 120 * out, (0.94 + 0.06 * q) * (1 - 0.18 * out), q, -2 + 1.5 * out)
    for c in T_CHK:
        if c <= t < c + 0.15: flash(img, 0.15 * (1 - (t - c) / 0.15), GREEN)
    headline(img, t, HL, BREAKS, ACC, y_top=290)
    cta(img, t, T_CTA, GREEN, y=1720)
    cues = T_CHK + [T_CTA]
    return finish(zoom(img, punch(t, cues, 0.025)), t)


def sfx():
    return light_sfx(DUR, impacts=[T_CHK[3]], whooshes=[r - 0.1 for r in T_ROW] + [T_CTA], pops=T_CHK[:3])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)
