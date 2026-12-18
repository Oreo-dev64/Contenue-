"""Video 79 (~15.4 s): 'ARRIVAGE !' - siren hook over a strobe of the parcel photos, then a camera scans one
delivery piece by piece (Tech Fleece, Running Division, pantalons running + bandes réfléchissantes, veste
coupe-vent) with focus brackets and labels, pulls back to a 2x2 wall of the photos with the AUTHENTIQUE /
DÉSTOCKAGE / 3X MOINS CHER pills, a whispered red 'sur Vinted, plein pot', Discord en bio."""
from kit22 import *
from vo22 import ARRIVAGE as WORDS

DUR = 15.4
VO = os.path.join(VO22, 'arrivage.mp3')
BLUE = (60, 120, 255)

# camera keys (t, photo, cx, cy, crop width) and the focus box + label for each
KEYS = [(2.92, '8394', 320, 1170, 640), (3.84, '8394', 700, 330, 660), (4.827, '8392', 560, 1400, 1000),
        (5.84, '8392', 400, 1560, 600), (6.92, '8396', 600, 600, 1000)]
FOCUS = [(2.92, (90, 720, 560, 1620), 'TECH FLEECE'), (3.84, (470, 40, 1010, 430), 'RUNNING DIVISION'),
         (4.827, (70, 880, 1060, 1880), 'PANTALONS RUNNING'), (5.84, (150, 1290, 640, 1810), 'BANDES RÉFLÉCHISSANTES'),
         (6.92, (160, 90, 1060, 1090), 'VESTES COUPE-VENT')]
LABELS = {lab: pill(lab, 58, WHITE, INK) for _, _, lab in FOCUS}
NUMS = {lab: text(f'0{i + 1}', 64, GREEN) for i, (_, _, lab) in enumerate(FOCUS)}
ARR = glow_text('ARRIVAGE', 190, WHITE)
ARR_R = glow_text('ARRIVAGE', 190, RED)
P_AUTH = pill('AUTHENTIQUE', 60, GREEN, INK, check=True)
P_DEST = pill('DÉSTOCKAGE', 60, WHITE, INK, check=True)
P_3X = pill('3X MOINS CHER', 70, GREEN, INK)
T_NIKE = glow_text('100% NIKE', 92, WHITE)
T_SUR = glow_text('SUR VINTED...', 84, (255, 150, 150))
T_PLEIN = glow_text('PLEIN POT.', 170, RED)
T_COLIS = glow_text('REGARDE CE COLIS', 86, WHITE)
GRID = ['8394', '8392', '8396', '8389']
GPOS = [(325, 510), (755, 510), (325, 1120), (755, 1120)]


def beacon(img, t, cx, cy, col, ph):
    """Rotating siren light: a glowing dome and a sweeping beam."""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ang = (t * 540 + ph) % 360
    d.pieslice([cx - 900, cy - 900, cx + 900, cy + 900], ang - 14, ang + 14, fill=col + (70,))
    on = 0.6 + 0.4 * math.sin(t * 30 + ph)
    d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], fill=col + (int(255 * on),))
    d.rectangle([cx - 62, cy + 40, cx + 62, cy + 62], fill=(40, 40, 44, 255))
    g = lay.filter(ImageFilter.GaussianBlur(24)); img.alpha_composite(g); img.alpha_composite(lay)


def hook(img, t):
    n = GRID[int(t / 0.15) % 4]
    bg, _ = cam(n, 540, 960, 1080 * (1.08 - 0.05 * (t % 0.15) / 0.15))
    img.alpha_composite(bg.filter(ImageFilter.GaussianBlur(6)))
    darken(img, 0.62)
    beacon(img, t, 170, 300, RED, 0); beacon(img, t, 910, 300, BLUE, 180)
    col_red = int(t * 8) % 2 == 0
    flash(img, 0.12, RED if col_red else BLUE)
    p = eback(k(t, 0.08, 0.3), 2.0)
    paste(img, ARR_R if col_red else ARR, 540, 960, (1.8 - 0.8 * min(1, p)) * (1 + 0.02 * math.sin(t * 40)), min(1, p * 2))


def regarde(img, t):
    p = eo(k(t, 1.2, 0.4))
    c = pcard('8394', 700, GREEN, 0.5)
    paste(img, c, 540, 1100 + 300 * (1 - p), 0.9 + 0.1 * p, min(1, p * 2))
    pop_in(img, T_COLIS, t, 1.28, 540, 250, s=1.4)
    # the card grows into the full-bleed camera at 2.92
    q = eio(k(t, 2.6, 0.32))
    if q > 0: flash(img, q * 0.3, WHITE)


def scan(img, t):
    n, cx, cy, cw, whip = camera_path(t, KEYS)
    bg, m = cam(n, cx, cy, cw)
    if whip > 0: bg = bg.filter(ImageFilter.GaussianBlur(int(22 * whip)))
    img.alpha_composite(bg)
    darken(img, 0.12)
    cur = [f for f in FOCUS if t >= f[0]][-1]
    t0, (x0, y0, x1, y1), lab = cur
    sx0, sy0 = m(x0, y0); sx1, sy1 = m(x1, y1)
    sx0, sy0, sx1, sy1 = max(30, sx0), max(140, sy0), min(W - 30, sx1), min(H - 330, sy1)
    if sx1 - sx0 < 120 or sy1 - sy0 < 120: sx0, sy0, sx1, sy1 = 60, 200, W - 60, H - 400
    p = k(t, t0 + 0.12, 0.35)
    spot(img, sx0, sy0, sx1, sy1, 0.55 * eo(p))
    brackets(img, sx0, sy0, sx1, sy1, p, GREEN)
    ly = min(H - 250, sy1 + 90)
    slide_in(img, LABELS[lab], t, t0 + 0.15, 540, ly, frm=(0, 80), d=0.3)
    pop_in(img, NUMS[lab], t, t0 + 0.1, sx0 + 60, max(110, sy0 - 50), s=1.6)
    # little counter top right
    i = FOCUS.index(cur) + 1
    paste(img, text(f'{i}/5', 54, WHITE), 960, 90, 1, 0.8)


def wall(img, t):
    p_all = eo(k(t, 8.0, 0.45))
    vin = eo(k(t, 11.9, 0.5))
    for i, (n, (x, y)) in enumerate(zip(GRID, GPOS)):
        q = eback(k(t, 8.0 + 0.08 * i, 0.4), 1.4)
        c = pcard(n, 360, GREEN if vin < 0.5 else RED, 0.45)
        paste(img, c, x, y + 160 * (1 - min(1, q)), 0.9 * min(1, q) + 0.1, min(1, q * 2) * (1 - 0.65 * vin),
              (-3 if i % 2 else 3) * (1 - min(1, q)))
    if t < 11.85:
        pop_in(img, T_NIKE, t, 8.64, 540, 140, s=1.5, t_out=11.6)
        for t0, im, y in ((9.0, P_AUTH, 1530), (9.84, P_DEST, 1660), (10.64, P_3X, 1800)):
            pop_in(img, im, t, t0, 540, y, s=1.8, t_out=11.6)
    if 11.9 <= t < 14.16:
        darken(img, 0.45 * vin)
        flash(img, 0.12 * vin, RED)
        slide_in(img, T_SUR, t, 12.0, 540, 820, frm=(0, 40), d=0.5, t_out=13.95)
        a = eo(k(t, 13.36, 0.3))
        if a > 0: paste(img, T_PLEIN, 540 + math.sin(t * 60) * 4 * a, 1000, 1.25 - 0.25 * a, a * (1 - k(t, 13.95, 0.2)))


def render(t):
    img = stage2(t, GREEN if t < 11.9 else RED, 0.7)
    if t < 1.2:
        hook(img, t)
    elif t < 2.92:
        regarde(img, t)
    elif t < 8.0:
        scan(img, t)
    else:
        wall(img, t)
    if t >= 14.16:
        cta(img, t, 14.16, GREEN, extra=(P_3X,))
    flashes(img, t, [2.92, 4.827, 6.92, 8.0], WHITE, 0.18)
    cues = [0.08, 2.92, 3.84, 4.827, 5.84, 6.92, 8.0, 9.0, 9.84, 10.64, 13.36, 14.16]
    return finish(zoom(img, punch(t, cues, 0.03)), t)


def sfx():
    return light_sfx(DUR, impacts=[0.08, 8.0, 10.64, 13.36], whooshes=[1.2, 2.92, 3.84, 4.827, 5.84, 6.92, 11.9, 14.16],
                     ticks=[2.95, 3.87, 4.86, 5.87, 6.95], pops=[9.0, 9.84, 14.24])


if __name__ == '__main__':
    run('arrivage', render, sfx, VO, DUR)
