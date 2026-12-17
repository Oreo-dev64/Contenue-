"""Video 72 (~14.9 s): 'REGARDE CE PANIER VINTED DE GROS FLOCO !' - a shopping-cart screen fills up line by line
(Poumon 120, Division 160, Berlin 250), the total rolls up to 530 € and flashes red. Then the same cart flips to the
supplier: green, the total is struck and replaced by ÷3 / 3X MOINS CHER. Discord en bio."""
from kit20 import *
from vo20 import PANIER as WORDS

DUR = 14.9
BREAKS = [0.16, 2.96, 4.6, 6.52, 8.52, 10.28, 12.347, 13.56]
AC = {'PANIER': ORANGE, 'VINTED': RED, 'GROS': RED, 'FLOCO !': RED, 'POUMON :': ORANGE, 'DIVISION :': ORANGE,
      'BERLIN :': ORANGE, '120.': RED, '160.': RED, '250.': RED, 'TOTAL :': WHITE, '530': RED, 'BALLES.': RED,
      'FOURNISSEUR,': GREEN, 'MÊME': GREEN, 'PANIER :': GREEN, 'TROIS': GREEN, 'FOIS': GREEN, 'MOINS': GREEN,
      'CHER.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}
ITEMS = [('POUMON', 'Nike Poumon', 120, 3.12), ('DIVISION', 'Nike Division', 160, 4.72), ('BERLIN', 'Nike Berlin', 250, 6.64)]
THUMB = {}
for n, *_ in ITEMS:
    im = Image.open(os.path.join(SCR, dict((a, c) for a, _, c in __import__('beat').PRODS)[n])).convert('RGBA')
    im.thumbnail((150, 150)); bg = Image.new('RGBA', (170, 170), (236, 236, 238, 255))
    bg.alpha_composite(im, ((170 - im.width) // 2, (170 - im.height) // 2)); THUMB[n] = rounded(bg, 24)
PW, PH = 860, 1180
DIV3 = glow_num('÷3', 260, GREEN)
P_3X = pill('3X MOINS CHER', 64, GREEN, INK)
P_AUTH = pill('AUTHENTIQUE', 52, GREEN, INK, check=True)
CART_T0 = 10.28


def panel(t):
    green = eo(k(t, CART_T0, 0.35))
    col = tuple(int(ORANGE[i] * (1 - green) + GREEN[i] * green) for i in range(3))
    im = card(PW, PH, fill=(18, 18, 22), outline=col, oa=170, r=50, glow_col=col, glow=0.3)
    d = ImageDraw.Draw(im); o = 70
    title = 'MON PANIER' if t < CART_T0 + 0.2 else 'PANIER FOURNISSEUR'
    d.text((o + 50, o + 60), title, font=font(54), fill=(255, 255, 255, 255))
    # cart icon
    cx, cy = o + PW - 100, o + 86
    d.line([(cx - 40, cy - 30), (cx - 26, cy - 30), (cx - 14, cy + 16), (cx + 34, cy + 16), (cx + 42, cy - 14), (cx - 20, cy - 14)],
           fill=col + (255,), width=8, joint='curve')
    d.ellipse([cx - 14, cy + 24, cx + 2, cy + 40], fill=col + (255,)); d.ellipse([cx + 20, cy + 24, cx + 36, cy + 40], fill=col + (255,))
    n = sum(1 for i in range(3) if t >= 0.5 + 0.2 * i)
    if n:
        d.ellipse([cx + 22, cy - 56, cx + 62, cy - 16], fill=RED + (255,))
        d.text((cx + 42, cy - 35), str(n), font=font(28), fill=(255, 255, 255, 255), anchor='mm')
    d.line([(o + 40, o + 170), (o + PW - 40, o + 170)], fill=(255, 255, 255, 40), width=3)
    for i, (key, name, price, t0) in enumerate(ITEMS):
        ta = 0.5 + 0.2 * i
        if t < ta: continue
        p = eo(k(t, ta, 0.35))
        y = o + 210 + i * 220 + int(40 * (1 - p))
        hl = (t0 <= t < t0 + 1.4) and t < CART_T0
        row = Image.new('RGBA', (PW - 80, 190), (0, 0, 0, 0)); rd = ImageDraw.Draw(row)
        rd.rounded_rectangle([0, 0, row.width - 1, 189], 28, fill=(30, 30, 36, 255),
                             outline=(ORANGE + (255,)) if hl else None, width=6)
        row.alpha_composite(THUMB[key], (10, 10))
        rd.text((210, 60), name, font=font(46), fill=(255, 255, 255, 255), anchor='lm')
        rd.text((210, 120), 'Taille M · Vinted' if t < CART_T0 else 'Taille M · Fournisseur', font=font(30, 'InterDisplay-Bold'),
                fill=(160, 160, 170, 255), anchor='lm')
        if t < CART_T0:
            sz = 56 + int(14 * (1 - k(t, t0, 0.3))) if t >= t0 else 56
            rd.text((row.width - 30, 95), f'{price} €' if t >= t0 else '··· €', font=font(sz),
                    fill=(RED if t >= t0 else (110, 110, 118)) + (255,), anchor='rm')
        else:
            rd.text((row.width - 30, 95), '÷3', font=font(64), fill=GREEN + (255,), anchor='rm')
        row.putalpha(row.getchannel('A').point(lambda v: int(v * p)))
        im.alpha_composite(row, (o + 40, y))
    # total line
    if t >= 8.52:
        y = o + PH - 200
        d.line([(o + 40, y), (o + PW - 40, y)], fill=(255, 255, 255, 40), width=3)
        d.text((o + 50, y + 90), 'TOTAL', font=font(60), fill=(255, 255, 255, 255), anchor='lm')
        v = int(round(530 * eo(k(t, 8.6, 0.6))))
        tc = RED if t < CART_T0 else (120, 120, 128)
        tx = f'{v} €'
        d.text((o + PW - 50, y + 90), tx, font=font(84), fill=tc + (255,), anchor='rm')
        if t >= CART_T0 + 0.3:
            w = font(84).getlength(tx); p = eo(k(t, CART_T0 + 0.3, 0.2))
            x1 = o + PW - 50; x0 = x1 - w
            d.line([(x0 - 10, y + 100), (x0 - 10 + (w + 20) * p, y + 80)], fill=(255, 255, 255, 255), width=12)
    return im


def render(t):
    img = stage2(t, GREEN if t >= CART_T0 else (RED if 9.0 <= t < CART_T0 else ORANGE), 0.7)
    out = eio(k(t, 13.4, 0.35))
    if t < 13.8:
        p = eback(k(t, 0.0, 0.5), 1.2)
        flip = math.sin(math.pi * k(t, CART_T0 - 0.15, 0.3))  # quick squash on the flip
        pn = panel(t)
        if flip > 0.01: pn = pn.resize((max(2, int(pn.width * (1 - 0.9 * flip))), pn.height))
        sh = math.sin(t * 60) * 10 if 9.12 <= t < 9.5 else 0
        paste(img, pn, 540 + sh, 1210 + 500 * (1 - min(1, p)) - 300 * out, (0.92 + 0.08 * min(1, p)) * (1 - 0.3 * out), min(1, p * 2) * (1 - out))
    if CART_T0 <= t < 13.8:
        pop_in(img, DIV3, t, 12.347, 500, 1660, 0.5, t_out=13.4, rot=-10, s=2.2)
    if 9.12 <= t < 9.26: flash(img, 0.35, RED)
    cta(img, t, 13.56, GREEN, extra=(P_3X, P_AUTH))
    headline(img, t, WORDS, BREAKS, AC, y_top=300)
    flashes(img, t, [CART_T0], GREEN, 0.4)
    cues = [0.16, 3.12, 4.72, 6.64, 9.12, CART_T0, 12.347]
    return finish(zoom(img, punch(t, cues, 0.03) + 0.05 * (1 - eo(k(t, 0, 0.5)))), t)


def sfx():
    out = light_sfx(DUR, impacts=[9.12, 12.347], whooshes=[0.16, CART_T0], pops=[3.12, 4.72, 6.64, 13.6])
    from b3common import mixer as _m
    o2, add = _m(DUR)
    for i in range(10): add(8.6 + i * 0.06, tick(2600 + i * 60), 0.12)
    return out + o2 * 0.5


if __name__ == '__main__':
    run('panier', render, sfx, vo('panier'), DUR)
