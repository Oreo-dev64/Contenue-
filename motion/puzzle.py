"""Video 95 (~9.5 s): 'IL TE MANQUE UNE PIÈCE ?' The Running Division set is cut into a 3x3 puzzle scattered in the
dark with one empty glowing slot; the rows snap into place on 'le haut', 'le bas', 'les détails', and on 'voilà' the
last piece drops in: the set lights up green, AUTHENTIQUE / DÉSTOCKAGE pills, Discord CTA."""
from kit24 import *

NAME = 'puzzle'
DUR = 9.5
WS = words(NAME)
T_ROWS = [at(WS, 'HAUT.'), at(WS, 'BAS.'), at(WS, 'DÉTAILS.')]
ROW_OF = [0, 2, 1]
T_LAST = at(WS, 'VOILÀ,')
T_AUTH = at(WS, 'AUTHENTIQUE,')
T_DEST = at(WS, 'DÉSTOCKAGE.')
T_CTA = at(WS, 'DISCORD') - 0.12
BREAKS = [0.0, at(WS, 'LE'), at(WS, 'LE', 2.0), at(WS, 'ET'), T_LAST, at(WS, 'NIKE'), T_CTA - 0.05]
ACC = {'PIÈCE ?': GOLD, 'HAUT.': GREEN, 'BAS.': GREEN, 'DÉTAILS.': GREEN, 'COMPLET :': GREEN,
       'AUTHENTIQUE,': GREEN, 'DÉSTOCKAGE.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}
HL = WS
CX, CY = 540, 1020
MISSING = (1, 1)


@functools.lru_cache(None)
def whole(lit):
    top = flat('rd_top', 560, GREEN if lit else None, 0.5)
    pants = flat('rd_pants', 860, GREEN if lit else None, 0.5)
    out = Image.new('RGBA', (top.width + pants.width - 170, pants.height), (0, 0, 0, 0))
    out.alpha_composite(top, (0, 120))
    out.alpha_composite(pants, (top.width - 170, 0))
    bb = out.getchannel('A').getbbox()
    out = out.crop((bb[0] - 20, bb[1] - 20, bb[2] + 20, bb[3] + 20))
    return out


def board_bg():
    """Tile backing so empty-garment tiles still read as pieces."""
    im = whole(False)
    bg = Image.new('RGBA', im.size, (30, 30, 36, 255))
    bg.alpha_composite(im)
    return bg


BOARD = board_bg()
BW, BH = BOARD.size
TW, TH = BW / 3, BH / 3


@functools.lru_cache(None)
def tile(r, c):
    x0, y0 = int(c * TW), int(r * TH)
    im = BOARD.crop((x0, y0, int((c + 1) * TW), int((r + 1) * TH)))
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([3, 3, im.width - 4, im.height - 4], 14, fill=255)
    im.putalpha(m)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([3, 3, im.width - 4, im.height - 4], 14, outline=(255, 255, 255, 70), width=3)
    return im


def home(r, c):
    return CX - BW / 2 + (c + 0.5) * TW, CY - BH / 2 + (r + 0.5) * TH


SPOTS = [(190, 620, -18), (890, 600, 14), (150, 1060, 22), (930, 1040, -12), (210, 1500, 10), (870, 1520, -24),
         (540, 1680, 8), (560, 560, -9)]
SCAT = {}
for n, rc in enumerate([(r, c) for r in range(3) for c in range(3) if (r, c) != MISSING]):
    SCAT[rc] = SPOTS[n]


def slot(img, t):
    x, y = home(*MISSING)
    a = 0.55 + 0.45 * math.sin(t * 6)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle([x - TW / 2 + 6, y - TH / 2 + 6, x + TW / 2 - 6, y + TH / 2 - 6], 16,
                        outline=GOLD + (int(255 * a),), width=6)
    d.text((x, y), '?', font=font(130, 'InterDisplay-Black'), fill=GOLD + (int(255 * a),), anchor='mm')
    glow_layer(img, lay, 12)


P_AUTH = pill('AUTHENTIQUE', 68, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 68, WHITE, INK, check=True)


def render(t):
    done = t >= T_LAST + 0.35
    img = stage2(t, GREEN if done else (90, 78, 40), 0.55)
    if not done:
        for r in range(3):
            for c in range(3):
                if (r, c) == MISSING: continue
                j = ROW_OF.index(r)
                t0 = T_ROWS[j] - 0.15 + 0.07 * c
                p = eback(k(t, t0, 0.45), 1.2)
                sx, sy, sr = SCAT[(r, c)]
                sx += 30 * math.sin(t * 1.3 + r + c); sy += 25 * math.cos(t * 1.1 + c)
                hx, hy = home(r, c)
                x, y = sx + (hx - sx) * p, sy + (hy - sy) * p
                sc = 0.8 + 0.2 * min(1, p)
                a = 0.8 + 0.2 * min(1, p)
                paste(img, tile(r, c), x, y, sc, a, sr * (1 - min(1, p)))
        if t < T_LAST + 0.1: slot(img, t)
        # the last piece drops in from below
        if t >= T_LAST - 0.35:
            p = eback(k(t, T_LAST - 0.35, 0.45), 1.4)
            hx, hy = home(*MISSING)
            paste(img, tile(*MISSING), hx, hy + 900 * (1 - min(1, p)), 1.0 + 0.1 * (1 - min(1, p)), 1,
                  25 * (1 - min(1, p)))
    else:
        q = eo(k(t, T_LAST + 0.35, 0.3))
        paste(img, BOARD, CX, CY, 1, 1 - q)
        paste(img, whole(True), CX, CY, 1 + 0.02 * q, q)
        flash(img, 0.3 * (1 - k(t, T_LAST + 0.35, 0.2)), GREEN)
    pop_in(img, P_AUTH, t, T_AUTH - 0.05, 540, 1600, rot=-3, s=1.8, t_out=T_CTA - 0.15)
    pop_in(img, P_DEST, t, T_DEST - 0.05, 540, 1730, rot=2, s=1.8, t_out=T_CTA - 0.15)
    headline(img, t, HL, BREAKS, ACC, y_top=300)
    cta(img, t, T_CTA, GREEN, y=1680)
    cues = T_ROWS + [T_LAST + 0.1, T_AUTH, T_DEST, T_CTA]
    return finish(zoom(img, punch(t, cues, 0.025)), t)


def sfx():
    snaps = [T_ROWS[j] - 0.15 + 0.07 * c + 0.3 for j in range(3) for c in range(3)]
    return light_sfx(DUR, impacts=[T_LAST + 0.1], whooshes=[T_LAST - 0.35, T_CTA], ticks=snaps,
                     pops=[T_AUTH, T_DEST])


if __name__ == '__main__':
    run(NAME, render, sfx, vo24(NAME), DUR)
