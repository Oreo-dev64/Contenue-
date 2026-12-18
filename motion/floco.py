"""Video 71 (~13.2 s): 'FLOCO OU MALIN ?' - swipe cards: the Berlin at 250 € on Vinted gets swiped left (FLOCO),
the Zabuza at 180 € too, then the same thing from the supplier (3x moins cher) gets swiped right (MALIN).
'Sois pas un gros floco.' Discord en bio."""
from kit20 import *
from vo20 import FLOCO as _W

WORDS = [(t, 'FLOCO ' if t < 0.1 else w) for t, w in _W]
DUR = 13.17
BREAKS = [0.08, 1.68, 4.08, 4.88, 6.48, 7.307, 8.8, 9.92, 10.667, 12.08]
AC = {'FLOCO ': RED, 'MALIN ?': GREEN, 'BERLIN': GOLD, '250': RED, 'VINTED ?': RED, 'FLOCO.': RED, 'ZABUZA': GOLD,
      '180 ?': RED, 'TROIS': GREEN, 'FOIS': GREEN, 'MOINS': GREEN, 'CHER': GREEN, 'FOURNISSEUR ?': GREEN,
      'MALIN.': GREEN, 'GROS': RED, 'DISCORD': GREEN, 'BIO.': GREEN}
L_F = glow_text('FLOCO', 70, RED)
L_M = glow_text('MALIN', 70, GREEN)
ST_F = stamp('FLOCO', 130, RED)
ST_M = stamp('MALIN', 130, GREEN)
CW, CH = 760, 1000
BER = product('BERLIN', 620, WHITE)
ZAB = product('ZABUZA', 560, WHITE)
DUO = [product('BERLIN', 420, GREEN), product('ZABUZA', 380, GREEN)]
P_AUTH = pill('AUTHENTIQUE', 52, GREEN, INK, check=True)


def make_card(kind):
    col = GREEN if kind == 2 else (255, 255, 255)
    im = card(CW, CH, fill=(20, 20, 24), outline=col, oa=120, r=50, glow_col=GREEN if kind == 2 else None, glow=0.4)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
    o = 70
    if kind == 0:
        place_product(lay, BER, o + CW / 2, o + 760, 1.0)
        tag, src = pill('250 €', 70, RED, WHITE), pill('VINTED', 40, (50, 50, 56), WHITE)
    elif kind == 1:
        place_product(lay, ZAB, o + CW / 2, o + 740, 1.0)
        tag, src = pill('180 €', 70, RED, WHITE), pill('VINTED', 40, (50, 50, 56), WHITE)
    else:
        place_product(lay, DUO[0], o + CW / 2 - 170, o + 700, 1.0)
        place_product(lay, DUO[1], o + CW / 2 + 180, o + 700, 1.0)
        tag, src = pill('3X MOINS CHER', 60, GREEN, INK), pill('MON FOURNISSEUR', 40, GREEN, INK)
    # crop the reflections inside the card
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([o, o, o + CW, o + CH], 50, fill=255)
    from PIL import ImageChops
    lay.putalpha(ImageChops.multiply(lay.getchannel('A'), m))
    im.alpha_composite(lay)
    im.alpha_composite(src, (int(o + 40), int(o + 40)))
    im.alpha_composite(tag, (int(o + CW / 2 - tag.width / 2), int(o + CH - tag.height - 50)))
    return im


CARDS = [make_card(i) for i in range(3)]
SEQ = [  # card, t_in, t_stamp, dir
    (0, 1.68, 4.08, -1),
    (1, 4.88, 6.48, -1),
    (2, 7.307, 9.92, 1),
]


def render(t):
    img = stage2(t, GREEN if 7.3 <= t < 10.67 else (RED if 4.08 <= t < 7.3 else (60, 60, 70)), 0.6)
    # side labels
    if t >= 0.08:
        pop_in(img, L_F, t, 0.08, 150, 1150, rot=90, t_out=10.5)
        pop_in(img, L_M, t, 0.88, 930, 1150, rot=-90, t_out=10.5)
    if t < 1.9:
        # hook: blank card wiggling between the two labels
        p = eback(k(t, 0.1, 0.4), 1.3); out = eio(k(t, 1.6, 0.25))
        x = 540 + math.sin(t * 7) * 60
        paste(img, CARDS[0], x, 1150, (0.85 + 0.1 * p) * (1 - 0.2 * out), min(1, p) * (1 - out) * 0.35, rot=math.sin(t * 7) * -6)
    for c, t_in, t_st, dr in SEQ:
        t_go = t_st + 0.55
        if t < t_in or t >= t_go + 0.5: continue
        p = eback(k(t, t_in, 0.4), 1.3)
        g = eio(k(t, t_go, 0.45))
        tilt = dr * 8 * eo(k(t, t_st - 0.3, 0.3))
        x = 540 + dr * (60 * eo(k(t, t_st - 0.3, 0.3)) + 1100 * g)
        y = 1150 + 300 * (1 - min(1, p)) + 100 * g
        lay = CARDS[c].copy()
        if t >= t_st:
            q = eback(k(t, t_st, 0.25), 2.4)
            st = ST_M if dr > 0 else ST_F
            st = st.resize((int(st.width * (1.5 - 0.5 * min(1, q))), int(st.height * (1.5 - 0.5 * min(1, q)))))
            lay.alpha_composite(st.rotate(-dr * 14, expand=True) if True else st,
                                (int(lay.width / 2 - st.width / 2 - dr * 40), 200))
        paste(img, lay, x, y, 0.95, min(1, p * 1.5) * (1 - g), rot=-tilt + dr * -20 * g)
    # sois pas un gros floco -> malin stamp stays + CTA
    if 10.667 <= t:
        pop_in(img, P_AUTH, t, 10.7, 540, 1000, t_out=12.0)
        pop_in(img, ST_M, t, 10.9, 540, 1200, t_out=12.0, rot=-8, s=2.2)
    cta(img, t, 12.08, GREEN, extra=(P_AUTH,))
    headline(img, t, WORDS, BREAKS, AC, y_top=300)
    flashes(img, t, [4.08, 6.48], RED, 0.3)
    flashes(img, t, [9.92], GREEN, 0.35)
    cues = [0.08, 0.88, 4.08, 6.48, 9.92]
    return finish(zoom(img, punch(t, cues, 0.035) + 0.05 * (1 - eo(k(t, 0, 0.5)))), t)


def sfx():
    return light_sfx(DUR, impacts=[4.08, 6.48, 9.92], whooshes=[1.68, 4.63, 4.88, 7.03, 7.307, 10.47],
                     pops=[0.08, 0.88, 10.9, 12.1])


if __name__ == '__main__':
    run('floco', render, sfx, vo('floco'), DUR)
