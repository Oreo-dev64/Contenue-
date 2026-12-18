"""Video 81 (~28.4 s): legit check 'VRAI OU FAUX' Nike Running Division pants. Hook: both pants under a scanner
line, 'TON RUNNING DIVISION, C'EST PEUT-ÊTRE UN FAUX !'. Then VRAI (green) vs FAUX (red) side by side, and four
points, each as two zoomed crops of the user's photos with a numbered title and verdict labels: 01 le haut (plus
clair / tout noir), 02 le swoosh (argenté réfléchissant / blanc épais), 03 les motifs (argentés / blanc flashy),
04 le cordon (pend droit / nœud brillant). Ending: 'tu veux pas te faire avoir ?', authentique, en déstockage,
Discord en bio. VO sped up 1.2x, all times below are on the sped-up track."""
import functools
from kit22 import *

DUR = 28.4
VO = os.path.join(VO22, 'legit.mp3')
RD = os.path.join(SCR, 'rd')
SP = 1.2


def T(x): return x / SP  # raw ElevenLabs timestamp -> sped-up track


WORDS = [(T(a), w) for a, w in [
    (0.137, 'TON'), (0.24, 'RUNNING'), (0.56, 'DIVISION,'), (1.2, "C'EST"), (1.44, 'PEUT-ÊTRE'), (1.84, 'UN'),
    (2.0, 'FAUX !'), (2.8, 'REGARDE'), (3.16, 'BIEN.'), (28.6, 'TU'), (28.72, 'VEUX'), (28.84, 'PAS'), (28.92, 'TE'),
    (29.0, 'FAIRE'), (29.16, 'AVOIR ?'), (29.813, 'CHEZ'), (29.96, 'MON'), (30.08, 'FOURNISSEUR,'), (30.88, 'QUE'),
    (31.0, 'DE'), (31.067, "L'AUTHENTIQUE,"), (31.8, 'EN'), (31.92, 'DÉSTOCKAGE.'), (32.76, 'LE'),
    (32.92, 'DISCORD'), (33.28, 'EST'), (33.4, 'EN'), (33.52, 'BIO.')]]
BREAKS = [T(0.137), T(2.8), T(3.68), T(28.6), T(29.813), T(32.76)]
AC = {'FAUX !': RED, 'DIVISION,': WHITE, 'AVOIR ?': RED, 'FOURNISSEUR,': GREEN, "L'AUTHENTIQUE,": GREEN,
      'DÉSTOCKAGE.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN}

VRAI = Image.open(os.path.join(RD, 'vrai.jpg')).convert('RGB')
FAUX = Image.open(os.path.join(RD, 'faux.webp')).convert('RGB')

# (title, start, t_vrai, t_faux, vrai crop, faux crop, vrai label, faux label)
POINTS = [('LE HAUT', T(6.64), T(8.0), T(10.32), (250, 120, 790, 940), (260, 40, 760, 860), 'PLUS CLAIR', 'TOUT NOIR'),
          ('LE SWOOSH', T(12.12), T(13.76), T(16.32), (690, 290, 980, 730), (690, 300, 930, 700), 'ARGENTÉ', 'BLANC ÉPAIS'),
          ('LES MOTIFS', T(18.56), T(20.48), T(22.32), (110, 660, 510, 1270), (230, 700, 560, 1250), 'ARGENTÉS', 'BLANC FLASHY'),
          ('LE CORDON', T(23.88), T(25.52), T(26.88), (420, 150, 670, 570), (480, 40, 730, 460), 'PEND DROIT', 'NŒUD BRILLANT')]
END_POINTS = T(28.6)
PW, PH = 470, 780
LX, RX, PY = 285, 795, 1040


@functools.lru_cache(None)
def panel(src, box, col, zoom_key=0):
    im = (VRAI if src == 'v' else FAUX).crop(box)
    im = ImageOps_fit(im, PW, PH)
    return im


def ImageOps_fit(im, w, h):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + 1), int(im.height * r + 1)), Image.LANCZOS)
    x0, y0 = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x0, y0, x0 + w, y0 + h))


def framed(im, col, glow=0.55):
    """Rounded crop with a coloured rim and halo."""
    c = rounded(im.convert('RGBA'), 34)
    pad = 70
    out = Image.new('RGBA', (c.width + 2 * pad, c.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new('L', out.size, 0); m.paste(c.getchannel('A'), (pad, pad))
    g = Image.new('RGBA', out.size, col + (255,)); g.putalpha(m.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * glow)))
    out.alpha_composite(g); out.alpha_composite(c, (pad, pad))
    ImageDraw.Draw(out).rounded_rectangle([pad, pad, pad + c.width - 1, pad + c.height - 1], 34, outline=col + (255,), width=7)
    return out


@functools.lru_cache(None)
def framed_panel(src, box, col):
    return framed(panel(src, box, col), col)


@functools.lru_cache(None)
def full_card(src, w, col):
    im = VRAI if src == 'v' else FAUX
    h = int(w * 1.33)
    return framed(ImageOps_fit(im, w, h), col, 0.5)


TAG_V = pill('VRAI', 64, GREEN, INK, check=True)
TAG_F = pill('FAUX', 64, RED, WHITE)
NUM = {i: glow_text(f'0{i + 1}', 120, WHITE) for i in range(4)}
TITLE = {p[0]: glow_text(p[0], 104, WHITE) for p in POINTS}
LAB = {}
for p in POINTS:
    LAB[p[6]] = pill(p[6], 48, GREEN, INK, check=True)
    LAB[p[7]] = pill(p[7], 48, RED, WHITE)
P_AUTH = pill('AUTHENTIQUE', 66, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 66, WHITE, INK, check=True)
Q = glow_num('?', 260, RED)


def xbadge(img, cx, cy, p):
    xmark(img, cx, cy, 34, p, RED, 16)


def hook(img, t):
    # two full cards, crossing scanner line, red glitch on the fake
    p = eo(k(t, 0.05, 0.4))
    a = min(1, p * 2) * (1 - eio(k(t, T(2.8) - 0.15, 0.25)))
    paste(img, full_card('v', 440, GREY), 300, 1150 + 120 * (1 - p), 1, a, -4)
    fc = full_card('f', 440, RED)
    gx = (math.sin(t * 47) * 10) if int(t * 6) % 3 == 0 else 0
    paste(img, fc, 780 + gx, 1150 + 120 * (1 - p), 1, a, 4)
    sy = 700 + ((t * 700) % 900)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rectangle([40, sy, W - 40, sy + 6], fill=RED + (int(220 * a),))
    g = lay.filter(ImageFilter.GaussianBlur(14)); img.alpha_composite(g); img.alpha_composite(lay)
    pop_in(img, Q, t, T(2.0), 540, 1150, s=2.2, t_out=T(2.8) - 0.2)


def versus(img, t):
    t0, t1 = T(2.8), T(6.64)
    p = eo(k(t, t0, 0.4)); out = eio(k(t, t1 - 0.2, 0.25))
    paste(img, full_card('v', 440, GREEN if t >= T(3.68) else GREY), 285 - 400 * (1 - p), 1080, 1, p * (1 - out))
    paste(img, full_card('f', 440, RED if t >= T(5.08) else GREY), 795 + 400 * (1 - p), 1080, 1, p * (1 - out))
    if t < t1 - 0.05:
        pop_in(img, TAG_V, t, T(3.68), 285, 1530, s=1.8)
        pop_in(img, TAG_F, t, T(5.08), 795, 1530, s=1.8)
        d = ImageDraw.Draw(img)
        pop_in(img, glow_text('VS', 110, WHITE), t, T(4.9), 540, 1080, s=2.0)


def point(img, t, i, P):
    title, t0, tv, tf, bv, bf, lv, lf = P
    t1 = POINTS[i + 1][1] if i + 1 < len(POINTS) else END_POINTS
    if not (t0 - 0.05 <= t < t1 + 0.05): return
    out = eio(k(t, t1 - 0.22, 0.22))
    # number + title
    pop_in(img, NUM[i], t, t0, 540, 210, s=1.8)
    slide_in(img, TITLE[title], t, t0 + 0.12, 540, 340, frm=(0, 40), d=0.3)
    # panels: slow push-in via scaling
    pl = eo(k(t, t0 + 0.15, 0.4)); pr = eo(k(t, t0 + 0.25, 0.4))
    zl = 1.0 + 0.04 * k(t, t0, t1 - t0)
    vc = GREEN if t >= tv else GREY
    fc = RED if t >= tf else GREY
    paste(img, framed_panel('v', bv, vc), LX - 500 * (1 - pl), PY, zl, pl * (1 - out))
    paste(img, framed_panel('f', bf, fc), RX + 500 * (1 - pr), PY, zl, pr * (1 - out))
    if out < 0.9:
        pop_in(img, TAG_V if t >= tv else pill('VRAI', 64, GREY, INK), t, t0 + 0.3, LX, PY - PH / 2 - 10, sc=0.7, s=1.5)
        pop_in(img, TAG_F if t >= tf else pill('FAUX', 64, GREY, INK), t, t0 + 0.4, RX, PY - PH / 2 - 10, sc=0.7, s=1.5)
        pop_in(img, LAB[lv], t, tv + 0.2, LX, PY + PH / 2 + 80, s=1.8)
        pop_in(img, LAB[lf], t, tf + 0.2, RX, PY + PH / 2 + 80, s=1.8)
        if t >= tf + 0.3: xbadge(img, RX + PW / 2 - 40, PY - PH / 2 + 60, k(t, tf + 0.3, 0.3))
        if t >= tv + 0.3: check(img, LX + PW / 2 - 50, PY - PH / 2 + 60, 30, k(t, tv + 0.3, 0.3), GREEN, 14)


def ending(img, t):
    t0 = T(28.6)
    p = eback(k(t, T(29.813), 0.45), 1.4)
    if t >= T(29.813):
        paste(img, full_card('v', 560, GREEN), 540, 1060 + 200 * (1 - min(1, p)), min(1, p) * 0.95, min(1, p * 2))
        pop_in(img, P_AUTH, t, T(31.067), 540, 1570, s=1.8, t_out=T(32.76))
        pop_in(img, P_DEST, t, T(31.92), 540, 1710, s=1.8, t_out=T(32.76))
    elif t >= t0:
        # quick recap: 4 struck red points
        for j, P in enumerate(POINTS):
            q = eo(k(t, t0 + 0.12 * j, 0.3))
            y = 820 + j * 150
            paste(img, text(P[0], 70, WHITE), 540, y, 1, q)
            strike(img, 540, y, 520, k(t, t0 + 0.3 + 0.12 * j, 0.25), RED, 12)


def render(t):
    col = RED if t < T(2.8) else (GREEN if t >= T(29.813) else (20, 20, 24))
    img = stage2(t, col if t < T(6.64) or t >= T(28.6) else (60, 60, 70), 0.7)
    if t < T(2.8):
        hook(img, t)
    elif t < T(6.64):
        versus(img, t)
    elif t < END_POINTS:
        for i, P in enumerate(POINTS): point(img, t, i, P)
    else:
        ending(img, t)
    headline(img, t, WORDS, BREAKS, AC, y_top=260)
    cta(img, t, T(32.76), GREEN)
    flashes(img, t, [T(2.0), T(6.64), T(12.12), T(18.56), T(23.88), T(29.813)], WHITE, 0.18)
    cues = [T(0.137), T(2.0), T(3.68), T(5.08)] + [P[1] for P in POINTS] + [P[3] for P in POINTS] + [T(29.813), T(32.76)]
    return finish(zoom(img, punch(t, cues, 0.03)), t)


def sfx():
    pts = [P[1] for P in POINTS]
    return light_sfx(DUR, impacts=[T(2.0), T(29.813)], whooshes=[T(2.8)] + pts + [T(28.6), T(32.76)],
                     ticks=[P[2] + 0.3 for P in POINTS] + [P[3] + 0.3 for P in POINTS],
                     pops=[T(3.68), T(5.08), T(31.067), T(31.92)])


if __name__ == '__main__':
    run('legit', render, sfx, VO, DUR)
