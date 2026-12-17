"""Video 68 (~13.6 s): 'TROIS ERREURS DE GROS FLOCO !' - red alert: three error cards slam in one after the other,
each crossed by a big red X (1 prix Vinted, 2 sans aucune preuve, 3 tu connais pas mon fournisseur), then the
screen flips green over the supplier's warehouse footage with the three fixes ticked. Discord en bio."""
from kit20 import *
from vo20 import ERREURS as _W
WORDS = [(t, 'TROIS ' if t < 0.1 else w) for t, w in _W]

DUR = 13.56
COL = RED
CLIP = Clip('v4.mp4')
BREAKS = [0.08, 2.32, 4.48, 7.04, 9.48, 11.2, 12.36]
AC = {'TROIS ': RED, 'ERREURS': RED, 'GROS': RED, 'FLOCO !': RED, 'UN :': RED, 'DEUX :': RED, 'TROIS :': RED,
      'VINTED.': RED, 'PREUVE.': RED, 'FOURNISSEUR.': RED, 'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE,': GREEN,
      'TROIS': GREEN, 'FOIS': GREEN, 'MOINS': GREEN, 'CHER.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}
WARN = glow_num('!', 420, RED)
ST3 = stamp('3 ERREURS', 120, RED)
ERR = [  # t0, title, x-time
    (2.32, 'ERREUR 1', 'PRIX VINTED', 4.0),
    (4.48, 'ERREUR 2', 'SANS PREUVE', 6.32),
    (7.04, 'ERREUR 3', 'PAS DE FOURNISSEUR', 8.4),
]
YS = [820, 1180, 1540]
FIX = [pill(s, 60, GREEN, INK, check=True) for s in ('AUTHENTIQUE', 'DÉSTOCKAGE', '3X MOINS CHER')]


def err_card(i, title, sub):
    im = card(900, 280, fill=(26, 8, 10), outline=RED, oa=200, r=36, glow_col=RED, glow=0.35)
    d = ImageDraw.Draw(im); o = 70
    d.text((o + 40, o + 40), title, font=font(40), fill=(255, 120, 120, 255))
    d.text((o + 40, o + 110), sub, font=font(64 if len(sub) < 14 else 52), fill=(255, 255, 255, 255))
    # icon box on the right
    bx = o + 900 - 210
    d.rounded_rectangle([bx, o + 35, bx + 170, o + 245], 26, fill=(50, 14, 18, 255))
    if i == 0:
        d.text((bx + 85, o + 140), '250 €', font=font(46), fill=RED + (255,), anchor='mm')
    elif i == 1:
        d.text((bx + 85, o + 140), '?', font=font(130), fill=(255, 255, 255, 200), anchor='mm')
    else:
        d.ellipse([bx + 50, o + 60, bx + 120, o + 130], fill=(255, 255, 255, 160))
        d.rounded_rectangle([bx + 30, o + 140, bx + 140, o + 225], 40, fill=(255, 255, 255, 160))
        d.text((bx + 85, o + 95), '?', font=font(50), fill=INK + (255,), anchor='mm')
    return im


CARDS = [err_card(i, a, b) for i, (_, a, b, _) in enumerate(ERR)]


def render(t):
    green = t >= 9.48
    img = stage2(t, GREEN if green else RED, 0.9 if not green else 0.7)
    # red alarm pulse
    if not green:
        a = 0.08 + 0.08 * math.sin(t * 9)
        flash(img, a * (1 - k(t, 9.2, 0.3)), RED)
    # hook: ! + 3 ERREURS stamp
    if t < 2.5:
        pop_in(img, WARN, t, 0.0, 540, 1000, t_out=2.2, s=2.0)
        q = eback(k(t, 0.4, 0.3), 2.4)
        if t >= 0.4: paste(img, ST3, 540, 1450, 1.6 - 0.6 * min(1, q), min(1, q * 2) * (1 - eio(k(t, 2.2, 0.2))), rot=-6)
    # error cards
    if 2.3 <= t < 9.7:
        out = eio(k(t, 9.3, 0.3))
        for i, (t0, _, _, tx) in enumerate(ERR):
            if t < t0: continue
            sh = math.sin(t * 70) * 8 * (1 - k(t, tx, 0.25)) if t >= tx else 0
            slide_in(img, CARDS[i], t, t0, 540 + sh, YS[i] + 40 * out, frm=(1100 if i % 2 else -1100, 0), sc=1 - 0.1 * out)
            if t >= tx: xmark(img, 540 + 350, YS[i], 70, eo(k(t, tx, 0.25)) * (1 - out), RED, 22)
    # fix: warehouse + ticks
    if green:
        out = eio(k(t, 12.2, 0.3))
        p = eo(k(t, 9.48, 0.4))
        win = window(CLIP, 0.5 + (t - 9.48), 860, 640, GREEN)
        paste(img, win, 540, 980 - 100 * out, (0.9 + 0.1 * p) * (1 - 0.2 * out), p * (1 - out))
        for i, (tt0, im) in enumerate(zip((9.48, 10.32, 11.2), FIX)):
            pop_in(img, im, t, tt0, 540, 1430 + i * 140, t_out=12.2)
    cta(img, t, 12.36, GREEN, extra=(FIX[2],))
    headline(img, t, WORDS, BREAKS, AC)
    flashes(img, t, [9.48], GREEN, 0.45)
    cues = [0.0, 0.4, 2.32, 4.0, 4.48, 6.32, 7.04, 8.4, 9.48]
    return finish(zoom(img, punch(t, cues, 0.035) + 0.06 * (1 - eo(k(t, 0, 0.5)))), t)


def sfx():
    return light_sfx(DUR, impacts=[0.4, 9.48], whooshes=[2.32, 4.48, 7.04],
                     ticks=[4.0, 6.32, 8.4], pops=[10.32, 11.2, 12.4])


if __name__ == '__main__':
    run('erreurs', render, sfx, vo('erreurs'), DUR)
