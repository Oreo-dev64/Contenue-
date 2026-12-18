"""Video 37 (~26 s): 'Ce carton, personne etait cense le voir' - hidden-camera REC look + glow + real footage, share CTA."""
import math, os, random, sys
from PIL import ImageEnhance, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *

gengine.VO_DIR = os.path.join(SCR, 'dl_vo8')
NAME = 'carton'
DUR = 26.4
OUT = os.environ.get('OUT', os.path.join(SCR, 'carton2.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['blue', 'gold', 'green', 'red', 'purple'])
HL = {'CARTON...': YEL, 'VOIR.': RED, 'SAISON.': YEL, 'RAYONS.': YEL, 'LOTS.': YEL, 'LOTS...': YEL, 'ICI.': GRN,
      'NIKE,': YEL, 'PLIÉS.': GRN, 'TRAIL,': YEL, 'ACCROCHÉE.': GRN, 'MANCHES,': YEL, 'NEUVES.': GRN,
      'PORTÉ.': GRN, 'COPIÉ.': GRN, 'FLOCO': RED, 'LOGO': RED, 'LAVAGE.': RED, 'ENVOIE-LUI': YEL, 'POTE,': YEL}
events = []
ev = lambda t, n, **k: events.append((t, n, k))

SHELF = ['v8_20.jpg', 'v8_17.jpg', 'v6_6.jpg', 'v8_25.5.jpg', 'v8_9.jpg', 'v6_11.jpg', 'v8_32.jpg', 'v8_22.5.jpg']
GRID = ['v8_20.jpg', 'v8_27.jpg', 'v6_4.jpg', 'v8_13.jpg', 'v8_25.5.jpg', 'v6_6.jpg', 'v8_9.jpg', 'v8_17.jpg', 'v6_11.jpg']
SIZES = ['S', 'M', 'L', 'XL']
COLS = [(220, 40, 60), (40, 110, 220), (40, 170, 90), (240, 200, 40), (160, 160, 170)]
PX.PALETTES['pote'] = {'k': (20, 18, 30), 'H': (30, 30, 40), 's': (170, 120, 90), 'e': (20, 18, 30),
                       'm': (150, 70, 60), 'W': (60, 120, 200), 'n': (255, 214, 64)}
POTE = PX.char_img('pote', 'idle', 16)
FC = fake_card(400)
CUTS = [(10.56, 'v1box', 60, 'REGARDE'), (11.32, 'v8a', 20, 'JOGGINGS NIKE'), (12.96, None, 'v8_27.jpg', 'VESTES TRAIL'),
        (15.0, 'v6vest', 0, 'DOUDOUNES SANS MANCHES')]


def rec(img, t, d=None):
    """Hidden-camera viewfinder: corner brackets, blinking REC, timecode."""
    d = ImageDraw.Draw(img, 'RGBA')
    L, M = 90, 60
    for (x, y, sx, sy) in ((M, 560, 1, 1), (W - M, 560, -1, 1), (M, H - 240, 1, -1), (W - M, H - 240, -1, -1)):
        d.line([(x, y), (x + sx * L, y)], fill=(255, 255, 255, 220), width=8)
        d.line([(x, y), (x, y + sy * L)], fill=(255, 255, 255, 220), width=8)
    if int(t * 2) % 2 == 0:
        d.ellipse([100, 600, 140, 640], fill=(255, 40, 60))
    d.text((158, 592), 'REC', font=font(54), fill=WHT)
    tc = '00:00:%02d' % int(t)
    d.text((W - 330, 592), tc, font=font(54), fill=WHT)


def comment_share(img, t, t0):
    if t < t0: return
    k = pop(t, t0, 0.25, 0.2)
    c = Image.new('RGBA', (900, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 899, 519], 50, fill=(25, 25, 32, 245))
    d.text((60, 40), 'Envoyer a', font=font(60), fill=(200, 200, 210))
    names = ['ton_pote', 'le_floco_du_groupe', 'ton_cousin']
    sel = min(2, int(max(0, t - t0 - 0.5) * 2.5))
    for i, nm in enumerate(names):
        y = 140 + i * 120
        d.ellipse([60, y, 150, y + 90], fill=[(255, 90, 160), (90, 200, 255), (255, 214, 64)][i])
        d.text((180, y + 14), nm, font=font(56), fill=WHT)
        on = i == 1 and t >= t0 + 0.9
        d.rounded_rectangle([660, y + 10, 850, y + 80], 35, fill=(255, 40, 90) if on else (70, 70, 80))
        d.text((690, y + 18), 'ENVOYE' if on else 'ENVOI', font=font(44), fill=WHT)
    paste(img, c, 540, 1460, scale=k)


def render(t):
    sh = (0, 0)
    glowc = YEL
    if t < 2.88:
        img = Image.new('RGBA', (W, H))
        fr = clip('v1box', t, 0, start=0).filter(ImageFilter.GaussianBlur(3))
        fullscreen(img, fr, zoom=1.2 - 0.05 * t, dim=0.5)
        rec(img, t)
        big(img, 'CE CARTON...', 540, 1050, 160, WHT, YEL, scale=pop(t, 0.32, 0.25, 0.3))
        if t >= 1.12:
            tag(img, 'PERSONNE DEVAIT LE VOIR', 540, 1330, 60, RED, WHT, scale=pop(t, 1.12), angle=-4)
        if t >= 2.16: sh = PX.shake_amt(t, 2.16, 0.25, 10)
        glowc = YEL
    elif t < 5.52:
        img, d = G.frame('blue', t)
        # shelf emptying: cards slide off to the left
        for row in range(2):
            y = 1000 + row * 420
            d.rectangle([60, y + 170, 1020, y + 196], fill=(150, 110, 70))
            for i in range(4):
                nm = SHELF[row * 4 + i]
                x0 = 190 + i * 235
                k = max(0.0, (t - (4.56 + (row * 4 + i) * 0.07)) / 0.4)
                x = x0 - ease_out(min(1, k)) * 1300
                if x > -200: paste(img, card_c(nm, 200), x, y + 40, angle=(i - 1.5) * 3)
        big(img, 'FIN DE SAISON', 540, 760, 140, WHT, YEL, scale=pop(t, 3.04, 0.2, 0.4), angle=-3)
        if t >= 4.56:
            tag(img, 'RAYONS VIDÉS', 540, 1860, 60, YEL, BLK, scale=pop(t, 4.56), angle=3)
        glowc = BLU
    elif t < 8.5:
        img, d = G.frame('purple', t)
        pull = max(0.0, min(1.0, (t - 7.52) / 0.6))
        for i, s_ in enumerate(SIZES):
            x0, y0 = 210 + i * 220, 860
            x, y = x0 + (540 - x0) * ease_out(pull), y0 + (1350 - y0) * ease_out(pull)
            if t >= 5.64 + i * 0.12:
                tag(img, s_, x, y, 80, WHT, BLK, scale=pop(t, 5.64 + i * 0.12) * (1 - 0.7 * pull))
        for i, c_ in enumerate(COLS):
            x0, y0 = 180 + i * 180, 1120
            x, y = x0 + (540 - x0) * ease_out(pull), y0 + (1350 - y0) * ease_out(pull)
            if t >= 6.64 + i * 0.08:
                r = int(60 * pop(t, 6.64 + i * 0.08) * (1 - 0.7 * pull))
                d.ellipse([x - r, y - r, x + r, y + r], fill=c_, outline=WHT, width=6)
        if t >= 7.52:
            paste(img, PX.box(14), 540, 1450, scale=pop(t, 7.52, 0.2))
        if t >= 8.2:
            big(img, 'EN LOTS', 540, 1720, 150, WHT, YEL, scale=pop(t, 8.2, 0.2, 0.4), angle=-3)
            sh = PX.shake_amt(t, 8.2, 0.25, 12)
        glowc = YEL
    elif t < 10.56:
        img = Image.new('RGBA', (W, H))
        fullscreen(img, clip('v2lot', t, 8.5, start=60), zoom=1.15 - 0.04 * (t - 8.5))
        shade_top_bottom(img)
        rec(img, t)
        if t >= 10.2:
            big(img, 'ICI', 540, 1150, 260, WHT, GRN, scale=pop(t, 10.2, 0.15, 0.5), angle=-4)
            sh = PX.shake_amt(t, 10.2, 0.25, 14)
        glowc = GRN
    elif t < 16.8:
        img = Image.new('RGBA', (W, H))
        s0, cl, st, lab = [c for c in CUTS if t >= c[0]][-1]
        if cl:
            fullscreen(img, clip(cl, t, s0, start=st), zoom=1.06 + 0.05 * (t - s0))
        else:
            fullscreen(img, still(st), zoom=1.0 + 0.08 * (t - s0))
        d = ImageDraw.Draw(img, 'RGBA')
        shade_top_bottom(img)
        rec(img, t)
        tag(img, lab, 540, 1560, 64, YEL, BLK, scale=pop(t, s0 + 0.05, 0.2, 0.4), angle=-3 if s0 != 12.96 else 3)
        if 12.4 <= t < 12.96:
            tag(img, 'ENCORE PLIÉS', 540, 1150, 70, GRN, BLK, scale=pop(t, 12.4), angle=4)
        if 13.84 <= t < 15.0:
            annotation(img, d, 'ÉTIQUETTE', 520, 1080, 760, 1340, (t - 13.84) / 0.35)
        if t >= 16.16:
            tag(img, 'NEUVES', 540, 1150, 80, GRN, BLK, scale=pop(t, 16.16), angle=-4)
        glowc = YEL
    elif t < 18.76:
        img, d = G.frame('green', t)
        for i, nm in enumerate(GRID):
            r, c = divmod(i, 3)
            paste(img, card_c(nm, 270), 200 + c * 340, 780 + r * 420, scale=pop(t, 16.8 + i * 0.05, 0.18, 0.3),
                  angle=[-4, 3, -2, 5, -3, 2, -5, 4, -1][i])
        if t >= 17.16:
            tag(img, 'RIEN DE PORTÉ', 540, 1080, 90, GRN, BLK, scale=pop(t, 17.16, 0.15, 0.5), angle=-6)
            sh = PX.shake_amt(t, 17.16, 0.2, 10)
        if t >= 18.12:
            tag(img, 'RIEN DE COPIÉ', 540, 1500, 90, WHT, BLK, scale=pop(t, 18.12, 0.15, 0.5), angle=5)
            sh = PX.shake_amt(t, 18.12, 0.2, 10)
        glowc = GRN
    elif t < 23.25:
        img, d = G.frame('red', t)
        x = 120 + min(1.0, (t - 18.76) / 0.8) * 160
        bob = int(abs(math.sin(t * 6)) * 14)
        paste(img, POTE, x, 1400 - bob)
        tag(img, 'TON POTE', x, 980, 52, WHT, BLK, scale=pop(t, 19.36))
        if t >= 20.56:
            paste(img, FC, 760, 1250, scale=pop(t, 20.56, 0.2) * 0.85, angle=5)
            tag(img, 'GROS FLOCO', 760, 920, 56, RED, WHT, scale=pop(t, 20.76), angle=-3)
        if t >= 21.56:
            for i in range(5):
                xx = 700 + i * 30; yy = 1150 + int(((t - 21.56) * 320 + i * 50) % 500)
                d.rectangle([xx, yy, xx + 26, yy + 26], fill=(235, 235, 235))
            tag(img, 'PERD SON LOGO', 760, 1640, 56, RED, WHT, scale=pop(t, 21.56), angle=3)
        if t >= 22.32:
            tag(img, 'AU 1ER LAVAGE', 540, 1800, 52, WHT, BLK, scale=pop(t, 22.32), angle=-2)
        glowc = RED
    else:
        img, d = G.frame('gold', t)
        paste(img, POTE, 540, 1000, scale=0.7)
        big(img, 'ENVOIE-LUI', 540, 620, 150, WHT, YEL, scale=pop(t, 23.68, 0.2, 0.4), angle=-3)
        comment_share(img, t, 24.0)
        glowc = YEL

    captions(img, t, PH, 300, 92, glowc, HL)
    for s_ in (2.88, 5.52, 8.5, 10.56, 11.32, 12.96, 15.0, 16.8, 23.25):
        flash(img, t, s_, dur=0.1)
    flash(img, t, 18.76, (255, 40, 70))
    return finish(img, sh)


def plan():
    ev(0.05, 'drain'); ev(0.32, 'slam'); ev(1.12, 'pop'); ev(2.16, 'hit')
    ev(2.88, 'whoosh'); ev(3.04, 'slam')
    for i in range(8): ev(4.56 + i * 0.07, 'whoosh' if i % 2 == 0 else 'tick')
    ev(4.6, 'pop'); ev(5.52, 'whoosh')
    for i in range(4): ev(5.64 + i * 0.12, 'blip', pitch=0.8 + i * 0.15)
    for i in range(5): ev(6.64 + i * 0.08, 'pop')
    ev(7.52, 'whoosh'); ev(7.6, 'thud'); ev(8.2, 'slam'); ev(8.5, 'whoosh'); ev(10.2, 'slam'); ev(10.22, 'sparkle')
    for s_, *_ in CUTS: ev(s_ - 0.05, 'whoosh'); ev(s_ + 0.05, 'pop')
    ev(12.4, 'tick'); ev(13.84, 'tick'); ev(16.16, 'sparkle')
    for i in range(9): ev(16.8 + i * 0.05, 'pop')
    ev(17.16, 'slam'); ev(18.12, 'slam'); ev(18.76, 'drain'); ev(19.36, 'pop'); ev(20.56, 'pop'); ev(21.56, 'blip', pitch=0.5)
    ev(22.32, 'pop'); ev(23.25, 'whoosh'); ev(23.68, 'slam'); ev(24.0, 'menu'); ev(24.9, 'crit'); ev(24.95, 'sparkle')


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
