"""Video 43 (~21 s): 'Y'a vraiment des gens qui paient une blinde pour ca ?' - software-3D pedestal, hologram of the
Under Armour hybrid jogger (shape only), price tag cut in 3 ('3 fois moins cher'), comment CTA. No exact price shown."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine3d import *

DUR = 20.9
VO = os.path.join(SCR, 'dl_vo11', 'blinde.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'blinde.mp4'))
events = []
ev = lambda t, n, **k: events.append((t, n, k))

SUP = 10.14      # 'alors que mon fournisseur'
CUT = 14.08      # 'trois fois moins cher'
CTA = 16.61
HOLO = 'ua_holo'
HOLO_G = 'ua_holo_green'
FLOCO = PX.char_img('floco', 'idle', 12)
FLOCO_UP = PX.char_img('floco', 'arms_up', 12)
BOXP = (0.0, 0.0)


def tag_tex():
    w, h = 420, 230
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(70, 0), (w - 1, 0), (w - 1, h - 1), (70, h - 1), (0, h // 2)], fill=(250, 245, 235, 255),
              outline=(40, 40, 50, 255))
    d.ellipse([34, h // 2 - 16, 66, h // 2 + 16], fill=(20, 20, 30, 255))
    PX.draw_text_c(d, 245, 40, 'PRIX REVENTE', 4, (120, 120, 130))
    PX.draw_text_c(d, 245, 95, '€€€€€', 11, (230, 40, 70))
    return im


TAG = tag_tex()
SLICES = [TAG.crop((i * TAG.width // 3, 0, (i + 1) * TAG.width // 3, TAG.height)) for i in range(3)]


def orbit(t, r=3.4, y=1.55, a0=0.0, speed=0.18, ty=1.05):
    a = a0 + t * speed
    return ((math.sin(a) * r, y, math.cos(a) * r), (0, ty, 0), 50)


KEYS = [(0.0, (0.0, 2.6, 7.5), (0, 1.1, 0), 50), (0.7,) + orbit(0.7), (3.3,) + orbit(3.3),
        (5.4, (1.3, 1.5, 3.5), (0.3, 1.15, 0), 50), (7.6, (1.5, 1.5, 3.4), (0.3, 1.15, 0), 50),
        (8.1, (-0.6, 1.3, 3.4), (0.4, 0.8, 0), 50), (10.0, (-0.8, 1.3, 3.3), (0.4, 0.8, 0), 50),
        (10.6,) + orbit(10.6, r=3.2, a0=-2.3), (13.9,) + orbit(13.9, r=3.2, a0=-2.3),
        (14.4, (0.9, 1.4, 3.3), (0.35, 1.1, 0), 50), (16.4, (1.0, 1.4, 3.2), (0.35, 1.1, 0), 50),
        (17.2,) + orbit(17.2, r=3.6, a0=-3.4), (DUR,) + orbit(DUR, r=3.6, a0=-3.4)]


def pedestal(fr, r=0.62, h=0.42, col=(30, 44, 90)):
    n = 20
    top = [(r * math.cos(2 * math.pi * k / n), h, r * math.sin(2 * math.pi * k / n)) for k in range(n)]
    bot = [(x, 0, z) for x, _, z in top]
    cp = fr.cam.pos
    for k in range(n):
        a, b = top[k], top[(k + 1) % n]
        mx, mz = (a[0] + b[0]) / 2, (a[2] + b[2]) / 2
        if mx * (cp[0] - mx) + mz * (cp[2] - mz) <= 0: continue
        light = 0.65 + 0.35 * max(0, (mx * 0.6 + mz * 0.8) / r)
        fr.poly([a, b, bot[(k + 1) % n], bot[k]], shade(col, light), bias=0.6)
    fr.poly(top, shade(col, 1.35), outline=(90, 180, 255), width=4, bias=0.55)


def holo_y(t):
    """Hologram rises from the box in the supplier scene."""
    if t < SUP: return 0.42
    k = smooth((t - 11.28) / 0.7)
    return -0.05 * (1 - k) + 0.52 * k if t >= 11.28 else -5


def render(t):
    cam = cam_at(KEYS, t)
    sup = t >= SUP
    img = background((8, 26, 22) if sup else (10, 14, 44), (2, 6, 8) if sup else (2, 3, 14))
    draw_floor_grid(img, cam, t, col=(40, 200, 120) if sup else (50, 100, 230))
    spotlight(img, cam, 0, 0.01, 0, col=(60, 255, 150) if sup else (60, 140, 255), r=1.1, a=150)
    fr = Frame(cam)
    if not sup:
        pedestal(fr)
    else:
        flap = smooth((t - SUP - 0.3) / 0.6)
        box(fr, BOXP[0], BOXP[1], s=0.9, h=0.5, flap=flap)
    # hologram
    hy = holo_y(t)
    if hy > -1:
        spin = 0.55 * math.sin(t * 1.3)
        nm = HOLO_G if t >= 12.04 else HOLO
        flick = 0.85 + 0.15 * math.sin(t * 37) if not sup else 1.0
        fr.sprite(item(nm), (0, hy + 0.85 + 0.03 * math.sin(t * 2), 0), 1.7, yaw=spin, bias=-0.1, alpha=flick)
    # price tag (swinging on a string next to the hologram)
    if 5.44 <= t < CTA:
        sw = math.sin(t * 2.6) * 0.18
        k = PX.pop(t, 5.44, 0.3, 0.3)
        tx, ty, tz = 0.62, 1.35, 0.15
        fr.line((tx - 0.3, ty + 0.55, tz), (tx - 0.32, ty + 0.06, tz), (230, 230, 240, 255), 5, bias=-0.2)
        if t < CUT:
            fr.sprite(TAG, (tx, ty - 0.08, tz), 0.42 * k, roll=sw, bias=-0.25)
        else:
            for i, sl in enumerate(SLICES):
                cx = tx - 0.24 + i * 0.24
                if i == 0:
                    fr.sprite(sl, (cx, ty - 0.08, tz), 0.42, roll=sw * 0.5, bias=-0.25)
                else:
                    dt = t - CUT - 0.1 * i
                    if dt < 0: dy = 0; rr = 0
                    else: dy = -4.5 * dt * dt; rr = dt * (2.5 + i)
                    fr.sprite(sl, (cx + max(0, dt) * 0.4 * i, ty - 0.08 + dy, tz + max(0, dt) * 0.3), 0.42,
                              roll=rr, bias=-0.25)
    # floco buying blindly
    if 7.64 <= t < SUP:
        k = smooth((t - 7.64) / 0.6)
        fx = 2.2 - 1.2 * k
        jump = abs(math.sin(t * 8)) * 0.1 if t > 8.32 else 0
        fr.sprite(FLOCO_UP if t > 8.32 else FLOCO, (fx, jump, 0.55), 0.9, anchor='bottom', bias=-0.3)
    if t >= CTA:
        fr.sprite(FLOCO, (1.25, 0, 0.4), 0.85, anchor='bottom', bias=-0.3)
    fr.draw(img)
    rings(img, cam, t, sup)
    dust(img, cam, t, col=(140, 255, 190) if sup else (150, 200, 255))
    img = bloom(img, 0.55)
    vignette(img)
    hud(img, cam, t)
    g = 0
    if t < 0.3: g = 1 - t / 0.3
    for s_ in (SUP, CTA):
        if s_ <= t < s_ + 0.25: g = 1 - (t - s_) / 0.25
    if 15.44 <= t < 15.6: g = 0.5
    img = glitch(img, g)
    if CUT <= t < CUT + 0.12:
        img.alpha_composite(Image.new('RGBA', (W, H), (255, 255, 255, int(180 * (1 - (t - CUT) / 0.12)))))
    if 15.44 <= t < 16.5:
        img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(110 * math.sin((t - 15.44) / 1.06 * math.pi)))))
    return finish(img)


def rings(img, cam, t, sup):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    col = (80, 255, 150) if sup else (80, 170, 255)
    for j in range(3):
        ph = (t * 0.5 + j / 3) % 1
        y = 0.45 + ph * 2.0
        r = 0.55 - ph * 0.12
        pts = [cam.proj((r * math.cos(a), y, r * math.sin(a)))[0] for a in np.linspace(0, 2 * math.pi, 40)]
        d.line(pts + [pts[0]], fill=col + (int(200 * (1 - ph)),), width=4)
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(1.5)))


def stamp(img, text, cx, cy, px, col, t, t0, angle=-8):
    PX.stamp(img, text, cx, cy, px, col, angle=angle, scale=PX.pop(t, t0, 0.15, 0.5))


def hud(img, cam, t):
    W2 = 540
    if t < 3.96:
        glow_text(img, 'ATTENDS...', W2, 180, 13, glowc=(255, 60, 90))
        if t >= 0.84:
            glow_text(img, 'ILS PAIENT UNE', W2, 330, 9)
            glow_text(img, 'BLINDE POUR CA ?', W2, 420, 9, col=(255, 214, 64), glowc=(255, 150, 40))
        return
    if t < 7.64:
        if t >= 3.96:
            glow_text(img, 'UNDER ARMOUR', W2, 180, 11)
            glow_text(img, 'HYBRIDE', W2, 290, 11, glowc=(255, 150, 40))
        if t >= 5.44:
            tag_box(img, 'EN REVENTE', W2, 430, 6, bg=(230, 40, 70), scale=PX.pop(t, 5.44))
        if t >= 6.64:
            tag_box(img, 'PRIX DE MALADE', W2, 1600, 8, bg=(230, 40, 70), scale=PX.pop(t, 6.64))
        return
    if t < SUP:
        glow_text(img, 'ET DES GROS FLOCOS', W2, 180, 8, glowc=(255, 60, 90))
        glow_text(img, "L'ACHETENT", W2, 270, 9, glowc=(255, 60, 90))
        if t >= 9.2:
            stamp(img, 'SANS REFLECHIR', W2, 1600, 10, (240, 56, 86), t, 9.2)
        return
    if t < CUT:
        glow_text(img, 'ALORS QUE', W2, 180, 10, glowc=(60, 220, 120))
        glow_text(img, 'MON FOURNISSEUR ?', W2, 290, 9, glowc=(60, 220, 120))
        if t >= 11.28:
            tag_box(img, 'LE MEME', W2, 430, 7, bg=(30, 170, 80), scale=PX.pop(t, 11.28))
        if t >= 12.04:
            stamp(img, 'AUTHENTIQUE', W2, 1580, 12, (64, 220, 110), t, 12.04, angle=-6)
        if t >= 13.32:
            tag_box(img, 'SORTI D UN DESTOCKAGE', W2, 1760, 7, bg=(30, 170, 80), scale=PX.pop(t, 13.32))
        return
    if t < CTA:
        PX.big3d(img, '3X', W2, 330, 26, (90, 240, 130), shade=(10, 90, 40), scale=PX.pop(t, CUT, 0.15, 0.6))
        glow_text(img, 'MOINS CHER', W2, 520, 11, col=(90, 240, 130), glowc=(40, 200, 90))
        if t >= 15.44:
            glow_text(img, 'TROIS FOIS.', W2, 1600, 9, glowc=(40, 200, 90))
        return
    glow_text(img, 'ET TOI', W2, 180, 11)
    glow_text(img, "TU L'AURAIS PAYE", W2, 290, 9)
    glow_text(img, 'COMBIEN ?', W2, 380, 11, col=(255, 214, 64), glowc=(255, 150, 40))
    comment(img, t, 18.13)
    if t >= 19.2:
        stamp(img, 'FAIS PAS LE FLOCO', W2, 1440, 10, (240, 56, 86), t, 19.2)


def comment(img, t, t0):
    if t < t0: return
    c = Image.new('RGBA', (960, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 959, 149], 75, fill=(255, 255, 255, 240))
    n = int(max(0, t - t0 - 0.2) * 10)
    txt = 'JAMAIS AUTANT MDR'[:n] + ('_' if int(t * 3) % 2 == 0 else '')
    PX.draw_text(d, 60, 50, txt, 7, (20, 20, 25))
    d.ellipse([820, 25, 920, 125], fill=(255, 40, 90))
    d.polygon([(855, 50), (855, 100), (895, 75)], fill=(255, 255, 255))
    k = PX.pop(t, t0, 0.25, 0.2)
    if k > 0:
        c = c.resize((max(1, int(960 * k)), max(1, int(150 * k))))
        img.alpha_composite(c, (540 - c.width // 2, 1650 - c.height // 2))


def plan():
    ev(0.02, 'slam'); ev(0.05, 'hit'); ev(0.84, 'pop'); ev(3.3, 'whoosh'); ev(3.96, 'menu')
    ev(5.44, 'pop'); ev(6.64, 'alarm'); ev(7.64, 'whoosh'); ev(8.32, 'blip', pitch=0.6); ev(9.2, 'slam')
    ev(SUP, 'cut'); ev(SUP + 0.05, 'whoosh'); ev(SUP + 0.3, 'pop'); ev(11.28, 'sparkle'); ev(12.04, 'crit')
    ev(13.32, 'pop'); ev(CUT, 'cut'); ev(CUT + 0.02, 'slam'); ev(CUT + 0.15, 'fall'); ev(CUT + 0.3, 'fall')
    ev(15.44, 'drain'); ev(CTA, 'whoosh'); ev(CTA + 0.05, 'menu')
    for i in range(10): ev(18.35 + i * 0.1, 'tick')
    ev(19.2, 'slam')


if __name__ == '__main__':
    plan()
    PX.render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
