"""Video 42 (~19.6 s): '3 silhouettes, 3 pieces Nike : devine avant que ca s'affiche' - software-3D showroom,
spotlights, silhouettes that spin to reveal the real cut-out product, score CTA, discreet profile pointer."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine3d import *

DUR = 19.6
VO = os.path.join(SCR, 'dl_vo10', 'silhouettes.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'silhouettes.mp4'))
events = []
ev = lambda t, n, **k: events.append((t, n, k))

RX = [-0.85, 0.0, 0.85]
RY, RZ = 2.6, -1.0
# name, height, focus start, reveal time, label, tag (time, text)
S = [('veste_trail', 1.05, 3.92, 5.01, 'VESTE TRAIL', (6.32, 'AVEC CAPUCHE')),
     ('jog_gris', 1.45, 7.25, 8.13, 'JOGGING GRIS', (9.28, 'BANDES REFLECHISSANTES')),
     ('jog_quadrille', 1.4, 10.67, 12.76, 'JOGGING QUADRILLE', (13.72, 'MOTIF QUADRILLE'))]
SPIN = 0.45
BOXP = (-2.0, -0.2)
MOI = PX.char_img('moi', 'idle', 12)
MOI_UP = PX.char_img('moi', 'arms_up', 12)


def orbit(t, r=5.8, y=1.9, a0=-0.3, speed=0.05):
    a = a0 + t * speed
    return ((math.sin(a) * r, y, RZ + math.cos(a) * r), (0, 1.55, RZ), 52)


def close(i):
    return ((RX[i] * 0.8, 1.95, RZ + 2.35), (RX[i], 1.85, RZ), 48)


KEYS = [(0.0,) + orbit(0), (3.6,) + orbit(3.6)]
for i, (nm, h, f0, rv, lab, tg) in enumerate(S):
    KEYS.append((f0 + 0.6,) + close(i))
    end = S[i + 1][2] if i < 2 else 14.6
    KEYS.append((end,) + close(i))
KEYS += [(15.4,) + orbit(15.4, r=5.8), (16.6,) + orbit(16.6, r=5.8),
         (17.6, (-1.0, 1.75, 2.9), (BOXP[0] + 0.2, 0.75, BOXP[1]), 50), (DUR, (-1.1, 1.7, 2.7), (BOXP[0] + 0.2, 0.75, BOXP[1]), 50)]


def rack(fr):
    col = (170, 180, 210, 255)
    for x in (-1.45, 1.45):
        fr.line((x, 0, RZ), (x, RY + 0.05, RZ), col, 14, bias=0.4)
        fr.line((x - 0.3, 0.02, RZ), (x + 0.3, 0.02, RZ), col, 14, bias=0.4)
    fr.line((-1.45, RY, RZ), (1.45, RY, RZ), col, 14, bias=0.4)


def cones(img, cam, t):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i, x in enumerate(RX):
        nm, h, f0, rv, lab, tg = S[i]
        on = t >= rv
        top = cam.proj((x, 4.2, RZ))[0]
        l = cam.proj((x - 0.7, 0.0, RZ + 0.2))[0]
        r = cam.proj((x + 0.7, 0.0, RZ + 0.2))[0]
        a = 70 if on else (40 if f0 <= t < rv else 25)
        col = (255, 230, 150, a) if on else (80, 150, 255, a)
        d.polygon([top, l, r], fill=col)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(18)))
    for i, x in enumerate(RX):
        on = t >= S[i][3]
        spotlight(img, cam, x, 0.01, RZ + 0.15, col=(255, 220, 140) if on else (60, 130, 255), r=0.75, a=150)


def pointer(img, t, t0, col=(255, 214, 64)):
    if t < t0: return
    d = ImageDraw.Draw(img, 'RGBA')
    k = PX.pop(t, t0, 0.25, 0.4)
    cx, cy = 995, 1035
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for j in range(3):
        ph = ((t - t0) * 1.4 + j / 3) % 1
        r = int((70 + ph * 90) * k)
        dl.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col + (int(255 * (1 - ph)),), width=10)
    r = int(70 * k)
    dl.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col + (255,), width=12)
    bx = int(820 + math.sin((t - t0) * 9) * 22)
    dl.polygon([(bx, cy), (bx - 90, cy - 60), (bx - 90, cy - 24), (bx - 230, cy - 24), (bx - 230, cy + 24),
                (bx - 90, cy + 24), (bx - 90, cy + 60)], fill=col + (255,), outline=(12, 10, 24, 255))
    img.alpha_composite(lay)


def render(t):
    cam = cam_at(KEYS, t)
    img = background((8, 14, 40), (2, 3, 12))
    draw_floor_grid(img, cam, t, col=(50, 90, 210))
    cones(img, cam, t)
    shadow(img, cam, BOXP[0], BOXP[1], 0.5, 0.5, 150)
    fr = Frame(cam)
    rack(fr)
    for i, x in enumerate(RX):
        hanger(fr, x, y=RY, z=RZ, bias=0.3)
        nm, h, f0, rv, lab, tg = S[i]
        # spin reveal: yaw 0 -> pi, texture swaps at half-turn
        if t < rv: k = 0
        else: k = min(1.0, (t - rv) / SPIN)
        yaw = math.pi * smooth(k) * 2
        tex = silhouette(nm) if k < 0.5 else item(nm)
        sway = 0.03 * math.sin(t * 1.7 + i)
        bounce = 0.08 * math.sin(k * math.pi)
        fr.sprite(tex, (x, RY - 0.17 - h / 2 + bounce, RZ + 0.03), h, yaw=yaw, roll=sway, bias=0.0)
    box(fr, BOXP[0], BOXP[1], flap=0.0 if t < 16.63 else smooth((t - 16.9) / 0.6) * 0.6)
    pose = MOI_UP if 14.6 <= t < 16.6 else MOI
    fr.sprite(pose, (1.95, abs(math.sin(t * 7)) * 0.08 if 14.6 <= t < 16.6 else 0, RZ + 0.6), 0.95, anchor='bottom')
    fr.draw(img)
    dust(img, cam, t, col=(170, 210, 255))
    img = bloom(img, 0.5)
    vignette(img)
    hud(img, cam, t)
    if t >= 16.9:
        (qx, qy), qz = cam.proj((BOXP[0], 1.25 + 0.06 * math.sin(t * 4), BOXP[1]))
        PX.big3d(img, '?', qx, qy, 18, (255, 214, 64), scale=PX.pop(t, 16.9, 0.2, 0.5))
    pointer(img, t, 17.89)
    g = 0
    for i in range(3):
        rv = S[i][3]
        if rv + SPIN * 0.4 <= t < rv + SPIN * 0.4 + 0.18: g = 0.8
    for s_ in (14.6,):
        if s_ <= t < s_ + 0.2: g = 1 - (t - s_) / 0.2
    img = glitch(img, g)
    for i in range(3):
        rv = S[i][3] + SPIN * 0.5
        if rv <= t < rv + 0.12:
            img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(170 * (1 - (t - rv) / 0.12)))))
    return finish(img)


def countdown(img, t, f0, rv):
    """3-2-1 ring between focus and reveal."""
    if not (f0 + 0.2 <= t < rv): return
    k = (t - f0 - 0.2) / (rv - f0 - 0.2)
    n = 3 - int(k * 3)
    d = ImageDraw.Draw(img, 'RGBA')
    cx, cy, r = 540, 1560, 95
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(10, 16, 40, 230), outline=(60, 140, 255, 255), width=8)
    d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * (1 - k), fill=(255, 214, 64, 255), width=14)
    PX.draw_text_c(d, cx, cy - 32, str(max(1, n)), 9, (255, 255, 255))


def hud(img, cam, t):
    if t < 3.92:
        glow_text(img, '3 SILHOUETTES', 540, 190, 11)
        glow_text(img, '3 PIECES NIKE', 540, 300, 11, glowc=(255, 160, 40))
        if t >= 2.48:
            tag_box(img, "DEVINE AVANT QUE CA S'AFFICHE", 540, 460, 5, scale=PX.pop(t, 2.48))
        return
    if t < 14.6:
        i = max(j for j in range(3) if t >= S[j][2])
        nm, h, f0, rv, lab, tg = S[i]
        counter(img, i + 1 if t >= rv else i, 3, 540, 300)
        if t < rv:
            glow_text(img, '???', 540, 180, 11, glowc=(255, 60, 90))
            countdown(img, t, f0, rv)
        else:
            glow_text(img, lab, 540, 180, 10, glowc=(255, 180, 60))
            if t >= tg[0]:
                tag_box(img, tg[1], 540, 1560, 6, scale=PX.pop(t, tg[0]))
        return
    if t < 16.63:
        glow_text(img, "T'EN AS EU", 540, 190, 11)
        glow_text(img, 'COMBIEN ?', 540, 300, 11, glowc=(255, 160, 40))
        if t >= 15.57:
            for j, s_ in enumerate(('0', '1', '2', '3')):
                PX.sticker(img, s_ + '/3', 210 + j * 220, 1560, 7, (255, 214, 64) if j == 3 else (20, 30, 70),
                           (12, 10, 24) if j == 3 else (255, 255, 255), scale=PX.pop(t, 15.57 + j * 0.08))
            tag_box(img, 'ECRIS TON SCORE', 540, 1700, 6, scale=PX.pop(t, 15.57))
        return
    glow_text(img, 'ET LE RESTE', 540, 190, 11)
    glow_text(img, 'DU CARTON ?', 540, 300, 11, glowc=(255, 160, 40))
    if t >= 17.89:
        tag_box(img, 'TU SAIS OU', 470, 1200, 7, bg=(255, 214, 64), fg=(12, 10, 24), scale=PX.pop(t, 17.95))


def plan():
    ev(0.08, 'menu'); ev(1.28, 'pop'); ev(2.48, 'tick')
    for i, (nm, h, f0, rv, lab, tg) in enumerate(S):
        ev(f0, 'whoosh')
        n = 3
        for j in range(n): ev(f0 + 0.2 + j * (rv - f0 - 0.2) / n, 'tick')
        ev(rv, 'whoosh'); ev(rv + SPIN * 0.5, 'crit'); ev(rv + SPIN * 0.52, 'sparkle'); ev(tg[0], 'pop')
    ev(14.6, 'cut'); ev(14.62, 'whoosh')
    for j in range(4): ev(15.57 + j * 0.08, 'blip', pitch=0.8 + j * 0.2)
    ev(16.63, 'drain'); ev(16.9, 'thud'); ev(17.89, 'sparkle'); ev(17.92, 'menu')
    for j in range(2): ev(18.3 + j * 0.6, 'blip', pitch=1.2)


if __name__ == '__main__':
    plan()
    PX.render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
