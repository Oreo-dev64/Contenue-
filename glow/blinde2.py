"""Video 43 v2 (~21 s): 'Y'a vraiment des gens qui paient une blinde pour ca ?' - glow style, Vinted screenshot
(seller photos blurred, no username) as the hook, cut-out of the Under Armour hybrid jogger, '3x moins cher'."""
import math, os, sys
from PIL import ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *

gengine.VO_DIR = os.path.join(SCR, 'dl_vo11')
NAME = 'blinde'
DUR = 20.9
OUT = os.environ.get('OUT', os.path.join(SCR, 'blinde2.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['purple', 'red', 'green', 'gold'])
HL = {'BLINDE': YEL, 'ÇA ?': RED, 'HYBRIDE.': YEL, 'REVENTE,': RED, 'MALADE...': RED, 'FLOCOS': RED,
      'RÉFLÉCHIR.': RED, 'FOURNISSEUR ?': GRN, 'MÊME.': GRN, 'AUTHENTIQUE.': GRN, 'DESTOCKAGE.': GRN,
      'TROIS': GRN, 'CHER.': GRN, 'FOIS.': GRN, 'COMBIEN ?': YEL, 'FLOCO.': RED}
events = []
ev = lambda t, n, **k: events.append((t, n, k))
UA_DIR = os.path.join(SCR, 'ua')

VIN = Image.open(os.path.join(UA_DIR, 'vinted_clean.jpg')).convert('RGBA')
PRICE = VIN.crop((30, 1180, 1140, 1530))       # title + price block
CUTRAW = Image.open(os.path.join(UA_DIR, 'ua_cut.png')).convert('RGBA')
FLOCO = PX.char_img('floco', 'idle', 16)
FLOCO_UP = PX.char_img('floco', 'arms_up', 16)
SUP, CUT, CTA = 10.14, 14.08, 16.61


def rim(im, col=(255, 255, 255), r=14, a=200, bright=1.35):
    """Cut-out with a soft coloured rim light so the black jogger pops on dark backgrounds."""
    rgb = ImageEnhance.Brightness(im.convert('RGB')).enhance(bright)
    body = rgb.convert('RGBA'); body.putalpha(im.getchannel('A'))
    pad = r * 3
    out = Image.new('RGBA', (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new('L', out.size, 0); m.paste(im.getchannel('A'), (pad, pad))
    glow = Image.new('RGBA', out.size, col + (255,)); glow.putalpha(m.filter(ImageFilter.GaussianBlur(r)).point(lambda v: min(255, v * a // 120)))
    out.alpha_composite(glow); out.alpha_composite(body, (pad, pad))
    return out


UA_W = rim(CUTRAW.resize((CUTRAW.width * 2, CUTRAW.height * 2), Image.LANCZOS))
UA_G = rim(CUTRAW.resize((CUTRAW.width * 2, CUTRAW.height * 2), Image.LANCZOS), col=(80, 255, 140))
UA_R = rim(CUTRAW.resize((CUTRAW.width * 2, CUTRAW.height * 2), Image.LANCZOS), col=(255, 60, 90))


def vinted_card(t, w=900, hl=0.0):
    c = card(VIN, w, border=0, radius=30)
    if hl > 0:
        d = ImageDraw.Draw(c)
        s = w / VIN.width
        x0, y0, x1, y1 = 60 * s, 1375 * s, 680 * s, 1515 * s
        d.rounded_rectangle([x0, y0, x1, y1], 18, outline=(240, 30, 60), width=int(10 * min(1, hl)))
    return c


def slices(img, t):
    """Price block cut in 3, two pieces fall."""
    pc = card(PRICE, 1000, border=0, radius=24)
    n = 3
    for i in range(n):
        sl = pc.crop((i * pc.width // n, 0, (i + 1) * pc.width // n, pc.height))
        x = 540 - pc.width // 2 + i * pc.width // n + sl.width // 2
        y = 820
        if i > 0 and t >= CUT + 0.12 * i:
            dt = t - CUT - 0.12 * i
            y += int(2200 * dt * dt); x += int(150 * dt * i)
            paste(img, sl, x, y, angle=dt * 80 * (1 if i == 1 else -1))
        else:
            paste(img, sl, x, y)
    d = ImageDraw.Draw(img)
    if t >= CUT:
        k = min(1, (t - CUT) / 0.15)
        x0 = 540 - pc.width // 2 + pc.width // 3
        d.line([(x0, 820 - 200), (x0 + int(12 * k), 820 + 200)], fill=WHT, width=8)


def render(t):
    sh = (0, 0)
    glowc = YEL
    if t < 3.96:
        img, d = G.frame('red', t)
        k = ease_out(min(1, max(0, (t - 1.5) / 0.6)))
        z = (1.0 + 0.04 * t) * (1 - k) + 1.75 * k
        cx = 540 + (360 * z - 360) * k
        cy = 1060 * (1 - k) + (1150 - 580 * z) * k
        paste(img, vinted_card(t, w=1000, hl=(t - 2.0) / 0.3 if t >= 2.0 else 0), int(cx), int(cy),
              scale=pop(t, 0.05, 0.22, 0.25) * z, angle=-2 * (1 - k))
        if t >= 1.96:
            tag(img, 'ILS PAIENT ÇA ?!', 540, 1560, 90, RED, WHT, scale=pop(t, 1.96, 0.2, 0.4), angle=-3)
            sh = PX.shake_amt(t, 1.96, 0.25, 12)
        if t < 0.3: sh = PX.shake_amt(t, 0.0, 0.3, 20)
        glowc = RED
    elif t < 5.44:
        img, d = G.frame('purple', t)
        paste(img, UA_W, 540, 1150, scale=pop(t, 3.96, 0.25, 0.3) * 0.95, angle=4 * math.sin(t * 2.4))
        tag(img, 'UNDER ARMOUR', 540, 620, 76, WHT, BLK, scale=pop(t, 4.16), angle=-3)
        if t >= 4.8:
            tag(img, 'HYBRIDE', 540, 740, 76, YEL, BLK, scale=pop(t, 4.8), angle=3)
        glowc = YEL
    elif t < 7.64:
        img, d = G.frame('red', t)
        z = 1.0 + 0.05 * (t - 5.44)
        paste(img, card(PRICE, 980, border=0, radius=26), 540, 1050, scale=pop(t, 5.44, 0.2, 0.3) * z, angle=-2)
        tag(img, 'EN REVENTE', 540, 760, 76, RED, WHT, scale=pop(t, 5.6), angle=-3)
        if t >= 6.64:
            big(img, 'PRIX DE MALADE', 540, 1420, 110, WHT, RED, scale=pop(t, 6.64, 0.2, 0.4), angle=-4)
            sh = PX.shake_amt(t, 6.64, 0.25, 12)
        glowc = RED
    elif t < SUP:
        img, d = G.frame('red', t)
        k = ease_out(min(1, (t - 7.64) / 0.5))
        fx = int(1250 - 950 * k)
        jump = int(abs(math.sin(t * 8)) * 30) if t > 8.32 else 0
        paste(img, FLOCO_UP if t > 8.32 else FLOCO, fx, 1420 - jump)
        paste(img, UA_R, 720, 1180, scale=0.7, angle=-8 + 4 * math.sin(t * 5))
        tag(img, 'GROS FLOCO', fx, 960, 60, RED, WHT, scale=pop(t, 8.04))
        if t >= 9.2:
            big(img, 'SANS RÉFLÉCHIR', 540, 1750, 110, WHT, RED, scale=pop(t, 9.2, 0.2, 0.4), angle=-4)
            sh = PX.shake_amt(t, 9.2, 0.25, 12)
        glowc = RED
    elif t < CUT:
        img, d = G.frame('green', t)
        bx = PX.box(22)
        shk = int(math.sin(t * 50) * 10) if t < 11.28 else 0
        paste(img, bx, 540 + shk, 1560, scale=pop(t, SUP + 0.1, 0.2))
        if t < 11.28:
            tag(img, 'MON FOURNISSEUR', 540, 900, 76, GRN, BLK, scale=pop(t, 10.4), angle=-3)
        if t >= 11.28:
            k = ease_out(min(1, (t - 11.28) / 0.6))
            paste(img, UA_G, 540, int(1500 - 470 * k), scale=0.3 + 0.62 * k, angle=3 * math.sin(t * 2))
            paste(img, bx, 540, 1560) if k < 0.5 else None
            tag(img, 'LE MÊME MODÈLE', 540, 640, 70, GRN, BLK, scale=pop(t, 11.28), angle=-3)
        if t >= 12.04:
            big(img, 'AUTHENTIQUE', 540, 1720, 120, WHT, GRN, scale=pop(t, 12.04, 0.2, 0.4), angle=-4)
        if t >= 13.32:
            tag(img, "SORTI D'UN DESTOCKAGE", 540, 1860, 54, WHT, BLK, scale=pop(t, 13.32), angle=2)
        glowc = GRN
    elif t < CTA:
        img, d = G.frame('green', t)
        slices(img, t)
        big(img, '3X', 540, 1250, 300, WHT, GRN, scale=pop(t, CUT, 0.15, 0.6), angle=-4)
        big(img, 'MOINS CHER', 540, 1500, 140, YEL, GRN, scale=pop(t, CUT + 0.15, 0.2, 0.4), angle=-4)
        if t >= 15.44:
            overlay_dark = Image.new('RGBA', (W, H), (0, 0, 0, int(120 * math.sin(min(1, (t - 15.44) / 1.1) * math.pi))))
            img.alpha_composite(overlay_dark)
            tag(img, 'TROIS FOIS.', 540, 1750, 70, WHT, BLK, scale=pop(t, 15.44), angle=3)
        if CUT <= t < CUT + 0.5: sh = PX.shake_amt(t, CUT, 0.3, 16)
        glowc = GRN
    else:
        img, d = G.frame('gold', t)
        paste(img, UA_W, 540, 1080, scale=0.8, angle=3 * math.sin(t * 2))
        tag(img, "T'AURAIS PAYÉ COMBIEN ?", 540, 620, 64, YEL, BLK, scale=pop(t, 16.72), angle=-3)
        comment_box(img, t, 18.13)
        if t >= 19.2:
            tag(img, 'FAIS PAS LE FLOCO', 540, 1480, 70, RED, WHT, scale=pop(t, 19.2, 0.15, 0.5), angle=-6)
            sh = PX.shake_amt(t, 19.2, 0.2, 10)
        glowc = YEL

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (3.96, 5.44, SUP, CTA):
        flash(img, t, s_, dur=0.1)
    flash(img, t, 7.64, (255, 40, 70))
    flash(img, t, CUT, (255, 255, 255), dur=0.14, a=220)
    return finish(img, sh)


def comment_box(img, t, t0):
    if t < t0: return
    c = Image.new('RGBA', (960, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 959, 149], 75, fill=(255, 255, 255, 240))
    txt = 'jamais autant mdr'
    n = int(max(0, t - t0 - 0.2) * 14)
    d.text((60, 36), txt[:n] + ('|' if int(t * 3) % 2 == 0 else ''), font=font(62), fill=(20, 20, 25))
    d.ellipse([820, 25, 920, 125], fill=(255, 40, 90))
    d.polygon([(855, 50), (855, 100), (895, 75)], fill=WHT)
    paste(img, c, 540, 1700, scale=pop(t, t0, 0.25, 0.15))


def plan():
    ev(0.02, 'slam'); ev(0.05, 'hit'); ev(1.96, 'alarm'); ev(2.0, 'slam'); ev(3.96, 'whoosh'); ev(4.16, 'pop')
    ev(4.8, 'pop'); ev(5.44, 'whoosh'); ev(5.6, 'pop'); ev(6.64, 'slam'); ev(7.64, 'drain'); ev(8.04, 'pop')
    ev(8.32, 'blip', pitch=0.6); ev(9.2, 'slam'); ev(SUP, 'whoosh'); ev(SUP + 0.1, 'pop'); ev(11.28, 'sparkle')
    ev(12.04, 'crit'); ev(13.32, 'pop'); ev(CUT, 'cut'); ev(CUT + 0.02, 'slam'); ev(CUT + 0.12, 'fall')
    ev(CUT + 0.24, 'fall'); ev(15.44, 'drain'); ev(CTA, 'whoosh'); ev(16.72, 'pop')
    for i in range(12): ev(18.35 + i * 0.07, 'tick')
    ev(19.2, 'slam')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
