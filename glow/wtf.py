"""Video 45 (~22 s): 'What the fuck ?! Y'a vraiment des gros fils de [BIP] qui achetent ca 149 € ?!' - glow style,
Vinted screenshot (seller photos blurred, no username) as the hook, cut-out of the Under Armour hybrid jogger,
'3x moins cher' (no supplier price)."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *
from blinde2 import rim, vinted_card, VIN, PRICE, CUTRAW, FLOCO, FLOCO_UP, UA_W, UA_G, UA_R

gengine.VO_DIR = os.path.join(SCR, 'dl_vo12')
NAME = 'wtf'
DUR = 21.9
OUT = os.environ.get('OUT', os.path.join(SCR, 'wtf.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['purple', 'red', 'green', 'gold'])
HL = {'FUCK': RED, 'BIP': RED, '149': RED, 'HYBRIDE': YEL, 'ÉNORMES': RED, 'FLOCOS': RED, 'FOURNISSEUR': GRN,
      'MÊME': GRN, 'AUTHENTIQUE': GRN, 'DÉSTOCKAGE': GRN, 'TROIS': GRN, 'CHER': GRN, 'FOIS': GRN, 'FLOCO': RED}
events = []
ev = lambda t, n, **k: events.append((t, n, k))

BIP_T = 4.72
P149 = 5.84
UA_T = 7.28
FLO = 9.76
SUP = 12.06
CUT = 16.24
CTA = 18.53


def hook_card(img, t):
    """Vinted card: slams in, then zooms onto the price."""
    k = ease_out(min(1, max(0, (t - 2.9) / 0.9)))
    z = (1.0 + 0.03 * t) * (1 - k) + 1.75 * k
    cx = 540 + (360 * z - 360) * k
    cy = 1080 * (1 - k) + (1150 - 580 * z) * k
    paste(img, vinted_card(t, w=1000, hl=(t - P149) / 0.25 if t >= P149 else 0), int(cx), int(cy),
          scale=pop(t, 0.05, 0.22, 0.25) * z, angle=-2 * (1 - k))


def slices(img, t):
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


def comment_box(img, t, t0, txt):
    if t < t0: return
    c = Image.new('RGBA', (960, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 959, 149], 75, fill=(255, 255, 255, 240))
    n = int(max(0, t - t0 - 0.2) * 14)
    d.text((60, 36), txt[:n] + ('|' if int(t * 3) % 2 == 0 else ''), font=font(62), fill=(20, 20, 25))
    d.ellipse([820, 25, 920, 125], fill=(255, 40, 90))
    d.polygon([(855, 50), (855, 100), (895, 75)], fill=WHT)
    paste(img, c, 540, 1700, scale=pop(t, t0, 0.25, 0.15))


def render(t):
    sh = (0, 0)
    glowc = YEL
    if t < UA_T:
        img, d = G.frame('red', t)
        hook_card(img, t)
        if t < 2.16:
            big(img, 'WTF ?!', 540, 1640, 230, WHT, RED, scale=pop(t, 0.88, 0.15, 0.6), angle=-6) if t >= 0.88 else None
            if t < 0.35: sh = PX.shake_amt(t, 0.0, 0.35, 22)
            if 0.88 <= t < 1.2: sh = PX.shake_amt(t, 0.88, 0.3, 26)
        if BIP_T <= t < P149:
            PX.sticker(img, 'BIP', 540, 1600, 16, RED, WHT, angle=-4, scale=PX.pop(t, BIP_T, 0.12, 0.4))
            if t < BIP_T + 0.3: sh = PX.shake_amt(t, BIP_T, 0.3, 14)
        if t >= P149:
            big(img, '149 € ?!', 540, 1600, 190, WHT, RED, scale=pop(t, P149, 0.15, 0.6), angle=-5)
            tag(img, 'ILS PAIENT ÇA', 540, 1800, 70, RED, WHT, scale=pop(t, 6.3), angle=3) if t >= 6.3 else None
            if t < P149 + 0.3: sh = PX.shake_amt(t, P149, 0.3, 20)
        glowc = RED
    elif t < FLO:
        img, d = G.frame('purple', t)
        paste(img, UA_W, 540, 1150, scale=pop(t, UA_T, 0.25, 0.3) * 0.95, angle=4 * math.sin(t * 2.4))
        tag(img, 'UNDER ARMOUR', 540, 620, 76, WHT, BLK, scale=pop(t, 7.44), angle=-3)
        if t >= 8.16:
            tag(img, 'HYBRIDE', 540, 740, 76, YEL, BLK, scale=pop(t, 8.16), angle=3)
        glowc = YEL
    elif t < SUP:
        img, d = G.frame('red', t)
        k = ease_out(min(1, (t - FLO) / 0.5))
        fx = int(1250 - 950 * k)
        up = t > 10.72
        jump = int(abs(math.sin(t * 8)) * 30) if up else 0
        paste(img, FLOCO_UP if up else FLOCO, fx, 1420 - jump)
        if t >= 10.72:
            paste(img, FLOCO_UP, 1080 - fx + 60, 1460 - int(abs(math.sin(t * 8 + 1)) * 30), scale=0.85)
        paste(img, UA_R, 690, 1150, scale=0.7, angle=-8 + 4 * math.sin(t * 5))
        if t >= 10.72:
            big(img, 'ÉNORMES FLOCOS', 540, 1760, 110, WHT, RED, scale=pop(t, 10.72, 0.2, 0.4), angle=-4)
            if t < 11.0: sh = PX.shake_amt(t, 10.72, 0.25, 12)
        glowc = RED
    elif t < CUT:
        img, d = G.frame('green', t)
        bx = PX.box(22)
        shk = int(math.sin(t * 50) * 10) if t < 13.307 else 0
        paste(img, bx, 540 + shk, 1560, scale=pop(t, SUP + 0.1, 0.2))
        if t < 13.307:
            tag(img, 'MON FOURNISSEUR', 540, 900, 76, GRN, BLK, scale=pop(t, 12.32), angle=-3)
        else:
            k = ease_out(min(1, (t - 13.307) / 0.6))
            paste(img, UA_G, 540, int(1500 - 470 * k), scale=0.3 + 0.62 * k, angle=3 * math.sin(t * 2))
            tag(img, 'LE MÊME', 540, 640, 76, GRN, BLK, scale=pop(t, 13.307), angle=-3)
        if t >= 14.16:
            big(img, 'AUTHENTIQUE', 540, 1720, 120, WHT, GRN, scale=pop(t, 14.16, 0.2, 0.4), angle=-4)
        if t >= 15.24:
            tag(img, "SORTI D'UN DESTOCKAGE", 540, 1860, 54, WHT, BLK, scale=pop(t, 15.24), angle=2)
        glowc = GRN
    elif t < CTA:
        img, d = G.frame('green', t)
        slices(img, t)
        big(img, '3X', 540, 1250, 300, WHT, GRN, scale=pop(t, CUT, 0.15, 0.6), angle=-4)
        big(img, 'MOINS CHER', 540, 1500, 140, YEL, GRN, scale=pop(t, 16.68, 0.2, 0.4), angle=-4) if t >= 16.68 else None
        if t >= 17.52:
            img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, int(120 * math.sin(min(1, (t - 17.52) / 1.0) * math.pi)))))
            tag(img, 'TROIS FOIS.', 540, 1750, 70, WHT, BLK, scale=pop(t, 17.52), angle=3)
        if CUT <= t < CUT + 0.4: sh = PX.shake_amt(t, CUT, 0.3, 16)
        glowc = GRN
    else:
        img, d = G.frame('gold', t)
        paste(img, UA_W, 540, 1080, scale=0.8, angle=3 * math.sin(t * 2))
        tag(img, "T'ES UN FLOCO OU PAS ?", 540, 620, 64, YEL, BLK, scale=pop(t, 19.0), angle=-3) if t >= 19.0 else None
        comment_box(img, t, 20.27, 'pas moi mdr')
        glowc = YEL

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (UA_T, SUP, CTA):
        flash(img, t, s_, dur=0.1)
    flash(img, t, FLO, (255, 40, 70))
    flash(img, t, CUT, (255, 255, 255), dur=0.14, a=220)
    return finish(img, sh)


def plan():
    ev(0.02, 'slam'); ev(0.05, 'hit'); ev(0.88, 'crit'); ev(0.9, 'slam'); ev(2.9, 'whoosh')
    ev(BIP_T - 0.02, 'bip', dur=0.45)
    ev(P149, 'alarm'); ev(P149 + 0.02, 'slam'); ev(6.3, 'pop')
    ev(UA_T, 'whoosh'); ev(7.44, 'pop'); ev(8.16, 'pop')
    ev(FLO, 'drain'); ev(10.72, 'slam'); ev(10.75, 'blip', pitch=0.6)
    ev(SUP, 'whoosh'); ev(SUP + 0.1, 'pop'); ev(12.32, 'pop'); ev(13.307, 'sparkle'); ev(14.16, 'crit'); ev(15.24, 'pop')
    ev(CUT, 'cut'); ev(CUT + 0.02, 'slam'); ev(CUT + 0.12, 'fall'); ev(CUT + 0.24, 'fall'); ev(16.68, 'pop')
    ev(17.52, 'drain'); ev(CTA, 'whoosh'); ev(19.0, 'pop')
    for i in range(10): ev(20.5 + i * 0.07, 'tick')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
