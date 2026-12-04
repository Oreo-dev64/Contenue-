"""Video 1: 'COMBAT' - pixel RPG battle, Moi vs le gros floco. 1080x1920, 30 fps, SFX only (no music)."""
import math, os, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
from font import draw_text, draw_text_c, text_width, norm
from sprites import character, box
import sfx

W, H, FPS = 1080, 1920, 30
DUR = 26.5
SCRATCH = os.environ.get('SCRATCH', '/tmp/claude-0/s/855199242303/scratchpad')
FR = os.path.join(SCRATCH, 'frames')
OUT = os.environ.get('OUT', os.path.join(SCRATCH, 'combat.mp4'))

YEL = (255, 214, 64); RED = (240, 56, 86); GRN = (64, 220, 110); WHT = (250, 250, 255)
BLK = (12, 10, 24); PINK = (255, 90, 170); CYAN = (90, 220, 255)

events = []  # (time, sfx_name, kwargs)


def ev(t, name, **kw):
    events.append((t, name, kw))


# ---------------------------------------------------------------- background
def make_bg():
    bg = Image.new('RGB', (W, H))
    a = np.zeros((H, W, 3), np.float32)
    top = np.array([8, 10, 38]); mid = np.array([30, 22, 84]); hor = np.array([96, 30, 110])
    hy = 1180
    for y in range(H):
        if y < hy:
            f = y / hy
            c = top * (1 - f) ** 1.4 + mid * (1 - (1 - f) ** 1.4) if f < 0.75 else mid + (hor - mid) * ((f - 0.75) / 0.25)
        else:
            c = np.array([14, 8, 34])
        a[y, :] = c
    bg = Image.fromarray(a.astype(np.uint8))
    d = ImageDraw.Draw(bg, 'RGBA')
    # pixel sun with bands
    cx, cy, r = 540, 1120, 230
    for y in range(cy - r, hy, 6):
        dy = cy - y
        if abs(dy) > r: continue
        half = int(math.sqrt(r * r - dy * dy))
        band = ((y - (cy - r)) // 6) % 6
        if y > cy - 60 and band in (0, 1) and (y // 6) % 3 == 0:
            continue
        f = (y - (cy - r)) / r
        col = (255, int(200 - 120 * f), int(90 + 60 * f), 170)
        d.rectangle([cx - half, y, cx + half, y + 5], fill=col)
    # floor grid
    for i in range(-14, 15):
        x0 = 540 + i * 34; x1 = 540 + i * 260
        d.line([(x0, hy), (x1, H)], fill=(255, 70, 200, 120), width=3)
    y = hy; step = 10
    while y < H:
        d.line([(0, y), (W, y)], fill=(255, 70, 200, 120), width=3)
        step *= 1.32; y += int(step)
    d.rectangle([0, hy - 2, W, hy + 2], fill=(255, 140, 230, 255))
    return bg


random.seed(4)
STARS = [(random.randrange(0, W // 6) * 6, random.randrange(0, 1050 // 6) * 6, random.random() * 6.28,
          random.choice([6, 6, 12])) for _ in range(90)]


def draw_stars(d, t):
    for x, y, ph, s in STARS:
        v = 0.5 + 0.5 * math.sin(t * 3 + ph)
        if v < 0.25: continue
        c = int(140 + 115 * v)
        if s == 12:
            d.rectangle([x + 3, y, x + 8, y + 11], fill=(c, c, 255))
            d.rectangle([x, y + 3, x + 11, y + 8], fill=(c, c, 255))
        else:
            d.rectangle([x, y, x + 5, y + 5], fill=(c, c, 255))


# ---------------------------------------------------------------- helpers
def overlay(img, col, a):
    if a <= 0: return
    img.alpha_composite(Image.new('RGBA', img.size, tuple(col) + (int(min(255, a)),)))


def ease_out(x):
    x = max(0, min(1, x)); return 1 - (1 - x) ** 3


def ease_back(x):
    x = max(0, min(1, x)); c = 1.9
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2


def wrap(s, maxc):
    words = s.split(' '); lines = []; cur = ''
    for w_ in words:
        if len(norm(cur + ' ' + w_)) > maxc and cur:
            lines.append(cur); cur = w_
        else:
            cur = (cur + ' ' + w_).strip()
    if cur: lines.append(cur)
    return lines


def typed(s, t0, t, cps=32):
    n = int(max(0, t - t0) * cps)
    return s[:n], n < len(s)


def type_sfx(t0, s, cps=32):
    for i in range(0, len(s), 2):
        if s[i] != ' ':
            ev(t0 + i / cps, 'blip', pitch=1.0 + 0.08 * (i % 5))


def pixel_panel(d, x0, y0, x1, y1, fill=BLK, border=WHT, b=6):
    d.rectangle([x0, y0, x1, y1], fill=border)
    d.rectangle([x0 + b, y0 + b, x1 - b, y1 - b], fill=fill)
    d.rectangle([x0 + 2 * b, y0 + 2 * b, x1 - 2 * b, y1 - 2 * b], outline=(70, 70, 110), width=3)
    for cx, cy in ((x0, y0), (x1 - b + 1, y0), (x0, y1 - b + 1), (x1 - b + 1, y1 - b + 1)):
        d.rectangle([cx, cy, cx + b - 1, cy + b - 1], fill=(0, 0, 0, 0) if fill is None else BLK)


def sticker(img, text, cx, cy, px, bg, fg=BLK, angle=0, scale=1.0):
    tw = text_width(text, px); pad = px * 3
    s = Image.new('RGBA', (tw + pad * 2 + px * 2, 7 * px + pad * 2 + px * 2), (0, 0, 0, 0))
    sd = ImageDraw.Draw(s)
    sd.rectangle([px * 2, px * 2, s.width - 1, s.height - 1], fill=(0, 0, 0, 160))
    sd.rectangle([0, 0, s.width - px * 2 - 1, s.height - px * 2 - 1], fill=bg)
    draw_text(sd, pad - px // 2, pad - px // 2, text, px, fg)
    if scale != 1.0:
        s = s.resize((max(1, int(s.width * scale)), max(1, int(s.height * scale))), Image.NEAREST)
    if angle:
        s = s.rotate(angle, resample=Image.NEAREST, expand=True)
    img.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))


def hp_box(d, x0, y0, name, hp, maxhp, col_name):
    pixel_panel(d, x0, y0, x0 + 430, y0 + 120)
    draw_text(d, x0 + 30, y0 + 26, name, 6, col_name)
    lv = 'NIV.99' if name == 'MOI' else 'NIV.1'
    draw_text(d, x0 + 400 - text_width(lv, 5), y0 + 28, lv, 5, (180, 180, 220))
    draw_text(d, x0 + 30, y0 + 74, 'PV', 5, YEL)
    bx0, bx1 = x0 + 90, x0 + 400
    d.rectangle([bx0, y0 + 72, bx1, y0 + 98], fill=(40, 40, 60))
    f = max(0, hp / maxhp)
    col = GRN if f > 0.5 else (YEL if f > 0.2 else RED)
    seg = 10; n = int((bx1 - bx0 - 8) / seg)
    for i in range(int(n * f)):
        d.rectangle([bx0 + 4 + i * seg, y0 + 76, bx0 + 4 + i * seg + seg - 3, y0 + 94], fill=col)


CHAR_CACHE = {}


def char_img(kind, pose, px, flip=False):
    k = (kind, pose, px, flip)
    if k not in CHAR_CACHE:
        im = character(kind, px, pose)
        if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        CHAR_CACHE[k] = im
    return CHAR_CACHE[k]


def place(img, im, cx, feet_y, angle=0):
    if angle:
        im = im.rotate(angle, resample=Image.NEAREST, expand=True)
    img.alpha_composite(im, (int(cx - im.width / 2), int(feet_y - im.height)))


def platform(d, cx, y, rw):
    for i, (dx, col) in enumerate([(0, (70, 40, 120)), (12, (120, 70, 170))]):
        d.ellipse([cx - rw + dx, y - 26 + i * 4, cx + rw - dx, y + 26 - i * 6], fill=col)


FOOT = {}


def footage(name, idx):
    folder = os.path.join(FR, name)
    files = FOOT.setdefault(name, sorted(os.listdir(folder)))
    f = files[min(idx, len(files) - 1)]
    return Image.open(os.path.join(folder, f)).convert('RGBA')


def footage_window(img, d, fimg, cx, cy, scale=1.0, label=None):
    fw, fh = int(800 * scale), int(840 * scale)
    if fw < 20: return
    if scale != 1.0:
        fimg = fimg.resize((fw, fh), Image.BILINEAR)
    x0, y0 = int(cx - fw / 2), int(cy - fh / 2)
    b = max(4, int(14 * scale))
    d.rectangle([x0 - b * 2, y0 - b * 2, x0 + fw + b * 2 - 1, y0 + fh + b * 2 - 1], fill=WHT)
    d.rectangle([x0 - b, y0 - b, x0 + fw + b - 1, y0 + fh + b - 1], fill=BLK)
    img.alpha_composite(fimg, (x0, y0))
    # scanlines for pixel/CRT feel
    ov = Image.new('RGBA', (fw, fh), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for yy in range(0, fh, 6):
        od.rectangle([0, yy, fw, yy + 1], fill=(0, 0, 0, 40))
    img.alpha_composite(ov, (x0, y0))
    if label and scale > 0.9:
        sticker(img, label, x0 + 150, y0 - 4, 5, WHT, BLK, angle=0)


# ---------------------------------------------------------------- timeline
T = dict(s1=0.0, s2=2.4, s3=5.2, s4=6.8, s5=10.4, s6=14.0, s7=16.4, s8=18.4, s9=21.6, s10=23.2)

DIALOG = [  # (start, end, text, cps)
    (T['s2'] + 0.1, T['s3'], "LE FLOCO UTILISE : « TON FOURNISSEUR C'EST UNE ARNAQUE »", 34),
    (T['s3'] + 0.1, T['s4'], "...CA M'A CHATOUILLE.", 24),
    (T['s4'] + 0.1, T['s5'], "MOI UTILISE : CARTON DE DESTOCKAGE !", 34),
    (T['s5'] + 0.1, T['s6'], "DU NIKE. DU RUNNING. DU NEUF. DIRECT DES MAGASINS EN DESTOCKAGE.", 40),
    (T['s6'] + 0.1, T['s7'], "LE TOUT A 5 EUROS LE KILO.", 30),
    (T['s7'] + 0.1, T['s8'], "C'EST SUPER EFFICACE !!", 34),
    (T['s8'] + 0.1, T['s9'], "ET LUI IL PAIE ENCORE SON JOGGING PLEIN POT...", 34),
]

TITLES = [  # (start, end, [(text, color)...] per line)
    (T['s1'], T['s2'], [[("UN GROS ", WHT), ("FLOCO", YEL)], [("VEUT TE DEFIER", WHT)]]),
    (T['s2'], T['s3'], [[("ATTAQUE DU ", WHT), ("FLOCO", YEL)]]),
    (T['s3'], T['s4'], [[("DEGATS : ", WHT), ("-1 PV", RED)]]),
    (T['s4'], T['s5'], [[("A MON ", WHT), ("TOUR", YEL)]]),
    (T['s5'], T['s6'], [[("NIKE", YEL), (". RUNNING. ", WHT), ("NEUF", GRN)]]),
    (T['s6'], T['s7'], [[("PRIX ", WHT), ("FOURNISSEUR", YEL)]]),
    (T['s7'], T['s8'], [[("COUP CRITIQUE !", RED)]]),
    (T['s10'], DUR, [[("ET ", WHT), ("TOI", YEL), (" ?", WHT)]]),
]


def plan_sfx():
    for st, en, txt, cps in DIALOG:
        type_sfx(st, txt, cps)
    for st, en, lines in TITLES:
        s = ''.join(t for line in lines for t, _ in line)
        if st != T['s1']: type_sfx(st, s, 40)
    ev(0.0, 'alarm')
    ev(0.15, 'whoosh')
    ev(0.9, 'slam')
    ev(1.25, 'pop'); ev(1.35, 'pop')
    ev(4.15, 'whoosh'); ev(4.6, 'hit'); ev(4.75, 'tick')
    ev(7.0, 'fall'); ev(7.35, 'thud'); ev(7.8, 'sparkle')
    ev(9.0, 'pop')
    for i in range(8):
        ev(T['s5'] + i * 0.45, 'whoosh' if i % 2 else 'cut')
    ev(T['s6'] + 0.25, 'slam'); ev(T['s6'] + 0.7, 'pop')
    ev(T['s7'], 'crit'); ev(T['s7'] + 0.35, 'hit'); ev(T['s7'] + 0.6, 'drain')
    ev(20.45, 'bip', dur=0.75)
    ev(21.0, 'fall')
    ev(T['s9'], 'ko')
    for i in range(6):
        ev(T['s10'] + 0.9 + i * 0.4, 'menu')


def render(t):
    img = BG.copy().convert('RGBA')
    d = ImageDraw.Draw(img, 'RGBA')
    draw_stars(d, t)
    shake = (0, 0)

    in_footage = T['s4'] + 1.0 <= t < T['s6'] + 0.25

    # ---- character states
    floco_hp = 100.0
    if t >= T['s7'] + 0.6: floco_hp = max(0, 100 - (t - T['s7'] - 0.6) / 0.8 * 100)
    moi_hp = 100.0 if t < 4.6 else 99.0

    floco_x = 770 + (1 - ease_out(t / 0.25)) * 160
    floco_feet = 900
    moi_x, moi_feet = 290, 1250

    floco_pose = 'point' if T['s2'] + 0.5 <= t < T['s3'] else 'idle'
    moi_pose = 'point' if T['s4'] <= t < T['s4'] + 1.0 else ('arms_up' if t >= T['s10'] else 'idle')
    floco_angle = 0
    if t >= 21.0:
        floco_angle = -90 * ease_out((t - 21.0) / 0.3)
    fdx = 0; mdx = 0; fdy = 0; mdy = 0
    if 4.6 <= t < 5.0: mdx = int(math.sin(t * 90) * 14)
    if T['s7'] + 0.3 <= t < T['s7'] + 1.4: fdx = int(math.sin(t * 80) * 22)
    if T['s8'] <= t < 21.0: fdx = int(math.sin(t * 40) * 4)  # trembling
    mdy = -int(abs(math.sin(t * 2.2)) * 8) if t < T['s10'] else -int(abs(math.sin(t * 7)) * 30)
    if T['s3'] <= t < T['s3'] + 0.5: mdy = -int(math.sin((t - T['s3']) / 0.5 * math.pi) * 40)

    if not in_footage:
        platform(d, floco_x, floco_feet, 220)
        platform(d, moi_x, moi_feet, 270)
        fi = char_img('floco', floco_pose, 11, flip=True)
        place(img, fi, floco_x + fdx, floco_feet + fdy - (0 if floco_angle == 0 else -10), floco_angle)
        mi = char_img('moi', moi_pose, 14)
        place(img, mi, moi_x + mdx + (30 if moi_pose == 'point' else 0), moi_feet + mdy)
        # "!" over moi at start
        if 0.1 <= t < 1.2 and int(t * 8) % 2 == 0:
            draw_text_c(d, moi_x, moi_feet - 420, '!', 14, YEL, shadow=BLK)
        # sweat drops on floco when trembling
        if T['s8'] <= t < 21.0:
            for k_ in range(2):
                yy = int(((t * 2 + k_ * 0.5) % 1) * 60)
                d.rectangle([floco_x + 60 + k_ * 20, floco_feet - 230 + yy, floco_x + 69 + k_ * 20, floco_feet - 215 + yy], fill=CYAN)

        # HP boxes
        if t >= 1.2:
            k = ease_back((t - 1.2) / 0.3)
            hp_box(d, int(60 - (1 - k) * 600), 520, 'FLOCO', floco_hp, 100, YEL)
            hp_box(d, int(520 + (1 - k) * 600), 1000, 'MOI', moi_hp, 100, GRN)

        # VS slam during hook
        if 0.9 <= t < T['s2']:
            k = (t - 0.9)
            sc = 1 + max(0, 0.6 - k * 4)
            sticker(img, 'VS', 540, 760, 16, RED, WHT, angle=-8, scale=sc)

    # ---- projectile (S2)
    if 4.15 <= t < 4.6:
        k = (t - 4.15) / 0.45
        x = floco_x - 60 + (moi_x + 60 - floco_x + 60) * k
        y = floco_feet - 160 + (moi_feet - 200 - floco_feet + 160) * k - math.sin(k * math.pi) * 120
        sticker(img, "ARNAQUE", x, y, 6, WHT, BLK, angle=int(k * 360) % 360 // 15 * 15)
    if 4.6 <= t < 5.6:
        k = (t - 4.6)
        draw_text_c(d, moi_x + 120, int(moi_feet - 320 - k * 80), '-1', 10, RED, shadow=BLK)

    # ---- box drop (S4)
    if T['s4'] + 0.2 <= t < T['s4'] + 1.0:
        k = ease_out((t - T['s4'] - 0.2) / 0.35)
        by = -200 + (760 + 200) * k
        bi = box(14)
        sq = 1.0
        if t > T['s4'] + 0.55: sq = 1 + 0.15 * math.sin((t - T['s4'] - 0.55) * 40) * math.exp(-(t - T['s4'] - 0.55) * 8)
        place(img, bi, 520, by * 0.9 + bi.height / 2)

    # ---- footage
    if in_footage:
        cy = 820
        if t < T['s5']:
            k = ease_back((t - T['s4'] - 1.0) / 0.3)
            idx = int((t - T['s4'] - 1.0) * FPS)
            footage_window(img, d, footage('A', idx), 540, cy, scale=max(0.02, k), label='ARRIVAGE')
            if t >= 9.0:
                sticker(img, 'SORTI DES MAGASINS', 540, 1180, 6, YEL, BLK, angle=-4,
                        scale=1 + max(0, 0.5 - (t - 9.0) * 4))
        else:
            loc = t - T['s5']
            i = min(7, int(loc / 0.45))
            idx = int((loc - i * 0.45) * FPS)
            k = 1.0
            if t >= T['s6']:
                k = max(0.02, 1 - (t - T['s6']) / 0.25)
            labels = ['NIKE', 'RUNNING', 'UNDER ARMOUR', 'NEUF', 'NIKE', 'VESTES', 'JOGGINGS', 'EN GROS']
            footage_window(img, d, footage('B%d' % (i + 1), idx), 540 + (i % 2) * 8 - 4, cy, scale=k)
            if k > 0.9:
                tag = labels[i]
                sticker(img, tag, 540 + (180 if i % 2 else -180), 1190, 7, [YEL, GRN, PINK, CYAN][i % 4], BLK,
                        angle=(6 if i % 2 else -6), scale=1 + max(0, 0.4 - (loc - i * 0.45) * 5))

    # ---- 5 euros le kilo (S6)
    if T['s6'] + 0.25 <= t < T['s7']:
        k = t - T['s6'] - 0.25
        sc = 1 + max(0, 0.8 - k * 6)
        sticker(img, '5 € / KG', 540, 760, 15, GRN, BLK, angle=-6, scale=sc)
        if k < 0.2: shake = (random.randint(-16, 16), random.randint(-16, 16))

    # ---- crit (S7)
    if T['s7'] + 0.35 <= t < T['s7'] + 1.6:
        k = t - T['s7'] - 0.35
        draw_text_c(d, floco_x, int(floco_feet - 330 - k * 90), '-9999', 12, YEL, shadow=BLK)
    if T['s7'] + 0.3 <= t < T['s7'] + 0.6:
        shake = (random.randint(-20, 20), random.randint(-20, 20))

    # ---- CE GROS FILS DE [BIP] (S8)
    if 20.0 <= t < T['s9']:
        s, _ = typed("CE GROS FILS DE", 20.0, t, 34)
        draw_text_c(d, 540, 210, s, 10, WHT, shadow=BLK)
        if t >= 20.45:
            sticker(img, 'BIP', 540, 400, 13, BLK, WHT, angle=-3,
                    scale=1 + max(0, 0.6 - (t - 20.45) * 5))

    # ---- K.O. (S9)
    if T['s9'] <= t < T['s10']:
        k = t - T['s9']
        sc = 1 + max(0, 1.5 - k * 8)
        ko = Image.new('RGBA', (text_width('K.O.', 40) + 40, 7 * 40 + 40), (0, 0, 0, 0))
        kd = ImageDraw.Draw(ko)
        draw_text(kd, 20, 20, 'K.O.', 40, RED, shadow=(80, 0, 20))
        ko = ko.resize((int(ko.width * sc), int(ko.height * sc)), Image.NEAREST)
        img.alpha_composite(ko, (540 - ko.width // 2, 330 - ko.height // 2))
        if k < 0.25: shake = (random.randint(-24, 24), random.randint(-24, 24))
        overlay(img, (200, 0, 40), 90 * max(0, 1 - k))

    # ---- titles
    for st, en, lines in TITLES:
        if st <= t < en:
            total = sum(len(norm(tx)) for line in lines for tx, _ in line)
            n = int((t - st) * 40) if st != T['s1'] else 999
            y = 200
            for line in lines:
                full = ''.join(tx for tx, _ in line)
                px = 9
                while text_width(full, px) > 940: px -= 1
                x = 540 - text_width(full, px) // 2
                for tx, col in line:
                    show = tx[:max(0, n)]
                    n -= len(tx)
                    if st == T['s7'] and int(t * 10) % 2: col = YEL
                    x2 = draw_text(d, x + 4, y + 4, show, px, BLK) if show else x
                    draw_text(d, x, y, show, px, col)
                    x += text_width(tx, px) + px
                y += 7 * px + 24
            if n < 0 and int(t * 6) % 2 == 0:  # typing cursor
                pass

    # ---- dialog box
    for st, en, txt, cps in DIALOG:
        if st - 0.1 <= t < en:
            pixel_panel(d, 50, 1290, 950, 1500)
            s, typing = typed(txt, st, t, cps)
            lines = wrap(s, 22)
            full_lines = wrap(txt, 22)
            # use full-text wrap so words don't jump lines while typing
            out = []; rem = len(s)
            for fl in full_lines:
                out.append(fl[:max(0, rem)]); rem -= len(fl) + 1
            for i, ln in enumerate(out[:3]):
                draw_text(d, 90, 1335 + i * 52, ln, 6, WHT)
            if not typing and int(t * 3) % 2 == 0:
                d.polygon([(890, 1455), (920, 1455), (905, 1472)], fill=YEL)

    # ---- final menu
    if t >= T['s10']:
        pixel_panel(d, 50, 1290, 950, 1560)
        s, _ = typed("T'ES LEQUEL DES DEUX ?", T['s10'] + 0.1, t, 34)
        draw_text(d, 90, 1335, s, 6, WHT)
        if t >= T['s10'] + 0.8:
            sel = int((t - T['s10'] - 0.9) / 0.4) % 2 if t >= T['s10'] + 0.9 else 0
            if t >= T['s10'] + 0.9 + 6 * 0.4: sel = 1
            draw_text(d, 150, 1410, 'LE GROS FLOCO', 7, YEL if sel == 0 else (170, 170, 200))
            draw_text(d, 150, 1480, 'MOI', 7, YEL if sel == 1 else (170, 170, 200))
            draw_text(d, 100, 1410 + sel * 70, '>', 7, YEL)

    # ---- flashes
    if t < 0.3:
        shake = (random.randint(-12, 12), random.randint(-12, 12))
    if t < 0.15:
        overlay(img, (255, 30, 60), 120 * (1 - t / 0.15))
    for ft, col in ((4.6, (255, 255, 255)), (T['s4'] + 1.0, (255, 255, 255)), (T['s7'] + 0.3, (255, 255, 255))):
        if ft <= t < ft + 0.12:
            overlay(img, col, 200 * (1 - (t - ft) / 0.12))

    out = img.convert('RGB')
    if shake != (0, 0):
        sh = Image.new('RGB', (W, H), BLK); sh.paste(out, shake); out = sh
    return out


if __name__ == '__main__':
    BG = make_bg()
    plan_sfx()
    only = os.environ.get('PREVIEW')
    if only:
        ts = [float(x) for x in only.split(',')]
        thumbs = [render(x).resize((270, 480), Image.NEAREST) for x in ts]
        sheet = Image.new('RGB', (270 * min(8, len(thumbs)), 480 * math.ceil(len(thumbs) / 8)))
        for i, th in enumerate(thumbs):
            sheet.paste(th, ((i % 8) * 270, (i // 8) * 480))
        sheet.save(os.path.join(SCRATCH, 'preview.jpg'))
        sys.exit()
    wav = os.path.join(SCRATCH, 'combat_sfx.wav')
    sfx.render(events, DUR, wav)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-i', wav, '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                          '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT],
                         stdin=subprocess.PIPE)
    n = int(DUR * FPS)
    for i in range(n):
        p.stdin.write(render(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    print('done', OUT)
