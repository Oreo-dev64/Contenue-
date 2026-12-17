"""Video 63 (~12.5 s): 'T'AS PAYÉ TA DIVISION 160 BALLES ?!' - the Division top with its Vinted tag, then a glowing
calculator slides up: 1-6-0 ÷ 3 = and the display answers '3X MOINS CHER' (never a number). Authentique /
déstockage pills, Discord en bio."""
from kit20 import *
from vo20 import CALC as WORDS

DUR = 12.5
COL = CYAN
DIV = product('DIVISION', 720, RED)
TAG = pill('160 € SUR VINTED', 62, RED, WHITE)
BREAKS = [0.069, 2.8, 4.08, 7.12, 9.44, 11.24]
AC = {'DIVISION': RED, '160': RED, 'BALLES ?!': RED, 'CALCULETTE.': COL, 'TROIS.': COL, 'FOURNISSEUR,': COL,
      'TROIS': COL, 'FOIS': COL, 'MOINS': COL, 'CHER.': COL, 'AUTHENTIQUE,': COL, 'DÉSTOCKAGE.': COL,
      'DISCORD': COL, 'BIO.': COL}
P_AUTH = pill('AUTHENTIQUE', 52, COL, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 52, WHITE, INK, check=True)

KEYS = ['7', '8', '9', '÷', '4', '5', '6', '×', '1', '2', '3', '-', '0', '.', '=', '+']
PRESS = [(4.08, '1', '1'), (4.35, '6', '16'), (4.62, '0', '160'), (5.52, '÷', '160 ÷'), (6.24, '3', '160 ÷ 3'),
         (7.12, '=', None)]
CW, CH = 700, 980


def calc_img(t):
    im = card(CW, CH, fill=(14, 16, 20), outline=COL, oa=140, r=56, glow_col=COL, glow=0.35)
    d = ImageDraw.Draw(im); o = 70
    # display
    d.rounded_rectangle([o + 40, o + 40, o + CW - 40, o + 270], 30, fill=(6, 10, 12, 255), outline=COL + (90,), width=3)
    shown, pressed = '', None
    for tp, key, disp in PRESS:
        if t >= tp:
            shown = disp if disp else shown
            if t < tp + 0.18: pressed = key
    if t >= 7.12:
        p = eo(k(t, 7.12, 0.3))
        f = font(70)
        col = tuple(int(c * p + 255 * (1 - p)) for c in COL)
        d.text((o + CW / 2, o + 155), '3X MOINS CHER', font=f, fill=col + (255,), anchor='mm')
        d.text((o + CW - 70, o + 80), '160 ÷ 3 =', font=font(34), fill=(150, 160, 170, 255), anchor='rm')
    else:
        f = font(110)
        d.text((o + CW - 70, o + 160), shown or '0', font=f, fill=(235, 250, 255, 255), anchor='rm')
    # keys
    kw, kh, g = 135, 135, 26
    x0 = o + (CW - 4 * kw - 3 * g) / 2; y0 = o + 330
    for i, key in enumerate(KEYS):
        cx = x0 + (i % 4) * (kw + g); cy = y0 + (i // 4) * (kh + g)
        on = key == pressed
        op = key in '÷×-+='
        fill = COL if on else ((34, 52, 60) if op else (30, 32, 38))
        sh = 6 if on else 0
        d.rounded_rectangle([cx, cy + sh, cx + kw, cy + kh + sh], 34, fill=fill + (255,))
        d.text((cx + kw / 2, cy + kh / 2 + sh + 3), key, font=font(64), fill=(INK if on else (COL if op else WHITE)) + (255,), anchor='mm')
    if t >= 7.12 and t < 7.5:
        g2 = im.filter(ImageFilter.GaussianBlur(20)); im = Image.alpha_composite(g2, im)
    return im


def render(t):
    img = stage2(t, RED if t < 2.8 else COL, 0.7)
    # hook: Division hero + tag
    if t < 3.2:
        p = eback(k(t, 0, 0.4), 1.2); out = eio(k(t, 2.8, 0.35))
        place_product(img, DIV, 540, 1520 + 500 * out, 0.85 + 0.15 * p, min(1, p) * (1 - out))
        q = pop_in(img, TAG, t, 1.2, 540, 1640 + 500 * out)
    # calculator
    if t >= 2.8:
        p = eo(k(t, 2.8, 0.5)); out = eio(k(t, 11.0, 0.4))
        sc = 0.98 - 0.08 * eio(k(t, 9.3, 0.4)) - 0.2 * out
        cy = 1230 + 900 * (1 - p) - 120 * eio(k(t, 9.3, 0.4)) - 250 * out
        paste(img, calc_img(t), 540, cy, sc, 1 - 0.75 * out)
    if 9.44 <= t < 11.4:
        pop_in(img, P_AUTH, t, 9.44, 540, 1700, t_out=11.1)
        pop_in(img, P_DEST, t, 10.3, 540, 1820, t_out=11.1)
    cta(img, t, 11.24, COL, extra=(P_AUTH,))
    headline(img, t, WORDS, BREAKS, AC)
    cues = [0.0, 1.2, 4.08, 5.52, 6.24, 7.12, 11.24]
    flashes(img, t, [7.12], COL, 0.4)
    return finish(zoom(img, punch(t, cues, 0.03) + 0.05 * (1 - eo(k(t, 0, 0.5)))), t)


def sfx():
    return light_sfx(DUR, impacts=[0.0, 7.12], whooshes=[2.8, 11.24],
                     ticks=[tp for tp, _, _ in PRESS[:-1]], pops=[1.2, 9.44, 10.3])


if __name__ == '__main__':
    run('calc', render, sfx, vo('calc'), DUR)
