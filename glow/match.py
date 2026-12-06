"""Video 36 (premium, ~34 s): '1:1 contre destockage, 4 rounds' - glow + pixel + real footage, boxing scoreboard."""
import math, os, sys
from PIL import ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gengine
from gengine import *

gengine.VO_DIR = os.path.join(SCR, 'dl_vo7')
NAME = 'match'
DUR = 34.0
OUT = os.environ.get('OUT', os.path.join(SCR, NAME + '.mp4'))
PH = phrases(load_words(NAME))
G = Glow(['purple', 'red', 'blue', 'gold', 'green'])
HL = {'1:1': RED, 'DESTOCKAGE.': GRN, 'DESTOCKAGE': GRN, 'GAGNANT.': YEL, 'LOGO.': YEL, 'DÉCOLLE.': RED,
      'PROPRE,': GRN, 'LAVER.': YEL, 'DÉLAVÉ.': RED, 'PAREIL.': GRN, 'ÉTIQUETTES.': YEL, 'AUCUNE.': RED,
      'ATTACHÉES.': GRN, 'POTES': YEL, 'K.O.': RED, 'QUI ?': YEL, 'FILS': YEL}
events = []
ev = lambda t, n, **k: events.append((t, n, k))

ROUNDS = [(3.52, '1', 'LE LOGO', 5.3), (11.04, '2', 'LA MACHINE À LAVER', 12.96),
          (18.24, '3', 'LES ÉTIQUETTES', 20.1), (25.04, '4', 'LA TÊTE DE TES POTES', 27.0)]
SCORES = [9.68, 16.84, 23.68, 28.52]
KO = 29.72
CTA = 30.56
BIPT = 33.3
FC = fake_card(440)


def faded(c, k):
    rgb = ImageEnhance.Color(c.convert('RGB')).enhance(1 - 0.9 * k)
    rgb = Image.blend(rgb, Image.new('RGB', c.size, (210, 200, 180)), 0.5 * k)
    out = rgb.convert('RGBA'); out.putalpha(c.getchannel('A'))
    return out


PX.PALETTES['pote'] = {'k': (20, 18, 30), 'H': (30, 30, 40), 's': (170, 120, 90), 'e': (20, 18, 30),
                       'm': (150, 70, 60), 'W': (60, 120, 200), 'n': (255, 214, 64)}
POTES = [PX.char_img('pote', 'arms_up', 11), PX.char_img('girl', 'arms_up', 11), PX.char_img('moi', 'arms_up', 11)]


def scoreboard(img, t):
    s = sum(1 for x in SCORES if t >= x)
    last = max([x for x in SCORES if t >= x], default=-9)
    c = Image.new('RGBA', (940, 140), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 939, 139], 30, fill=(15, 15, 22, 235), outline=(255, 255, 255, 90), width=4)
    d.rounded_rectangle([12, 12, 300, 127], 22, fill=(200, 30, 60))
    d.rounded_rectangle([639, 12, 927, 127], 22, fill=(20, 150, 70))
    f = font(70)
    for txt, cx in (('1:1', 156), ('DESTOCK', 783)):
        w = d.textlength(txt, font=f); d.text((cx - w / 2, 28), txt, font=f, fill=WHT)
    f2 = font(96)
    txt = '0 - %d' % s
    w = d.textlength(txt, font=f2); d.text((470 - w / 2, 10), txt, font=f2, fill=YEL)
    k = pop(t, last, 0.2, 0.5) if t - last < 0.5 else 1.0
    paste(img, c, 540, 610, scale=k)


def round_title(img, t, rs, n, sub):
    big(img, 'ROUND ' + n, 540, 1050, 210, WHT, YEL, scale=pop(t, rs, 0.2, 0.4), angle=-3)
    tag(img, sub, 540, 1330, 66, YEL, BLK, scale=pop(t, rs + 0.5), angle=3)


def side_bg(d, hl=None):
    d.rectangle([0, 720, 540, 1900], fill=(180, 20, 50, 150 if hl == 'l' else 70))
    d.rectangle([540, 720, W, 1900], fill=(20, 140, 70, 150 if hl == 'r' else 70))


def comment_box(img, t, t0):
    if t < t0: return
    c = Image.new('RGBA', (960, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 0, 959, 149], 75, fill=(255, 255, 255, 240))
    txt = 'destockage evidemment'
    n = int(max(0, t - t0 - 0.2) * 16)
    d.text((60, 36), txt[:n] + ('|' if int(t * 3) % 2 == 0 else ''), font=font(62), fill=(20, 20, 25))
    d.ellipse([820, 25, 920, 125], fill=(255, 40, 90))
    d.polygon([(855, 50), (855, 100), (895, 75)], fill=WHT)
    paste(img, c, 540, 1640, scale=pop(t, t0, 0.25, 0.15))


def render(t):
    sh = (0, 0)
    glowc = YEL
    if t < ROUNDS[0][0]:
        img, d = G.frame('purple', t)
        paste(img, FC, 280, 1150, scale=pop(t, 0.14, 0.25) * 0.8, angle=-6)
        paste(img, card_c('v6_4.jpg', 440), 800, 1150, scale=pop(t, 0.72, 0.25) * 0.8, angle=6)
        tag(img, '1:1', 280, 1480, 70, RED, WHT, scale=pop(t, 0.2))
        tag(img, 'DESTOCKAGE', 800, 1480, 60, GRN, BLK, scale=pop(t, 0.8))
        big(img, 'VS', 540, 1150, 200, YEL, RED, scale=pop(t, 0.4, 0.2, 0.5) * (1 + 0.06 * math.sin(t * 12)))
        if t >= 1.6:
            tag(img, '4 ROUNDS', 540, 780, 70, WHT, BLK, scale=pop(t, 1.6), angle=-3)
        if t >= 2.4:
            tag(img, '1 SEUL GAGNANT', 540, 1720, 66, YEL, BLK, scale=pop(t, 2.4), angle=2)
        sh = PX.shake_amt(t, 0.4, 0.25, 12)
        glowc = YEL
    elif t < KO:
        r = [x for x in ROUNDS if t >= x[0]][-1]
        rs, n, sub, cs = r
        theme = ['red', 'blue', 'gold', 'purple'][int(n) - 1]
        img, d = G.frame(theme, t)
        if t < cs:
            round_title(img, t, rs, n, sub)
            glowc = YEL
        elif n == '1':
            hl = 'l' if t < 7.28 else 'r'
            side_bg(d, hl)
            paste(img, FC, 270, 1180, scale=pop(t, 5.36, 0.2) * 0.8, angle=-4)
            if t >= 6.56:
                for i in range(4):
                    x = 200 + i * 40; y = 1100 + int(((t - 6.56) * 260 + i * 50) % 380)
                    d.rectangle([x, y, x + 28, y + 28], fill=(235, 235, 235))
                tag(img, 'SE DÉCOLLE', 270, 1560, 50, RED, WHT, scale=pop(t, 6.56), angle=-3)
            if t >= 7.48:
                paste(img, card_c('v8_20.jpg', 440), 810, 1180, scale=pop(t, 7.48, 0.2) * 0.8, angle=4)
            if t >= 8.37:
                tag(img, 'PROPRE', 810, 1560, 56, GRN, BLK, scale=pop(t, 8.37), angle=3)
            if t >= 9.68:
                cross(img, 270, 1180, 330, (t - 9.68) / 0.3)
            glowc = RED if hl == 'l' else GRN
        elif n == '2':
            hl = 'l' if t < 15.0 else 'r'
            side_bg(d, hl)
            k = max(0.0, min(1.0, (t - 13.6) / 0.8))
            paste(img, faded(FC, k), 270, 1180, scale=pop(t, 13.04, 0.2) * 0.8, angle=-4)
            # spinning bubbles = machine
            for j in range(8):
                a = t * 6 + j * 0.785
                x, y = 270 + math.cos(a) * 200, 1180 + math.sin(a) * 260
                d.ellipse([x - 16, y - 16, x + 16, y + 16], outline=(170, 220, 255), width=5)
            if t >= 14.28:
                tag(img, 'DÉLAVÉ', 270, 1560, 56, (180, 180, 180), BLK, scale=pop(t, 14.28), angle=-3)
            if t >= 15.12:
                paste(img, card_c('v8_27.jpg', 440), 810, 1180, scale=pop(t, 15.12, 0.2) * 0.8, angle=4)
            if t >= 16.2:
                tag(img, 'PAREIL', 810, 1560, 56, GRN, BLK, scale=pop(t, 16.2), angle=3)
            if t >= 16.84:
                cross(img, 270, 1180, 330, (t - 16.84) / 0.3)
            glowc = RED if hl == 'l' else GRN
        elif n == '3':
            hl = 'l' if t < 21.68 else 'r'
            side_bg(d, hl)
            paste(img, FC, 270, 1180, scale=pop(t, 20.12, 0.2) * 0.8, angle=-4)
            if t >= 20.93:
                tag(img, 'AUCUNE', 270, 1560, 56, RED, WHT, scale=pop(t, 20.93), angle=-3)
                big(img, '?', 270, 1180, 200, YEL, RED, scale=pop(t, 20.93, 0.2, 0.5))
            if t >= 21.76:
                fr = clip('v6vest', t, 21.76, start=20)
                c = card(fr, 440)
                paste(img, c, 810, 1180, scale=pop(t, 21.76, 0.2) * 0.8, angle=4)
            if t >= 23.04:
                tag(img, 'ENCORE ATTACHÉES', 810, 1560, 44, GRN, BLK, scale=pop(t, 23.04), angle=3)
            if t >= 23.68:
                cross(img, 270, 1180, 330, (t - 23.68) / 0.3)
            glowc = RED if hl == 'l' else GRN
        else:
            img = Image.new('RGBA', (W, H))
            fullscreen(img, clip('v8c', t, 27.0, start=20), zoom=1.05 + 0.03 * (t - 27.0))
            shade_top_bottom(img)
            d = ImageDraw.Draw(img, 'RGBA')
            for i, (pim, x) in enumerate(zip(POTES, (210, 540, 870))):
                jump = int(abs(math.sin(t * 7 + i)) * 50) if t >= 27.68 else 0
                paste(img, pim, x, 1680 - jump, scale=pop(t, 27.0 + i * 0.12, 0.2))
            if t >= 27.2:
                tag(img, 'LA TÊTE DE TES POTES', 540, 1340, 56, YEL, BLK, scale=pop(t, 27.2), angle=-3)
            if t >= 27.68:
                big(img, 'WOW', 540, 1180, 150, WHT, YEL, scale=pop(t, 27.68, 0.2, 0.5), angle=4)
            glowc = YEL
        if t >= ROUNDS[0][3]:
            scoreboard(img, t)
        for s_ in SCORES:
            if s_ <= t < s_ + 0.6:
                sh = PX.shake_amt(t, s_, 0.25, 12)
    elif t < CTA:
        img, d = G.frame('red', t)
        paste(img, FC, 540 - int((t - KO) * 300), 1300 + int((t - KO) ** 2 * 900), scale=0.7, angle=(t - KO) * 120)
        big(img, 'K.O.', 540, 1000, 300, WHT, RED, scale=pop(t, KO, 0.15, 0.6), angle=-6)
        tag(img, '0 - 4', 540, 720, 90, YEL, BLK, scale=pop(t, KO + 0.1))
        sh = PX.shake_amt(t, KO, 0.4, 22)
        glowc = RED
    else:
        img, d = G.frame('green', t)
        paste(img, card_c('v6_4.jpg', 380), 540, 1080, scale=pop(t, CTA, 0.2), angle=-3)
        tag(img, 'VAINQUEUR', 540, 760, 76, YEL, BLK, scale=pop(t, CTA + 0.1, 0.2, 0.4), angle=-4)
        tag(img, 'DESTOCKAGE', 540, 1420, 62, GRN, BLK, scale=pop(t, CTA + 0.3), angle=3)
        comment_box(img, t, 31.2)
        glowc = GRN
        if t >= BIPT: sh = bip(img, t, BIPT)

    captions(img, t, PH, 300, 92, glowc, HL)
    for rs, *_ in ROUNDS: flash(img, t, rs)
    for s_ in SCORES: flash(img, t, s_, (255, 230, 120), dur=0.1)
    flash(img, t, KO, (255, 40, 70)); flash(img, t, CTA)
    return finish(img, sh)


def plan():
    ev(0.14, 'pop'); ev(0.4, 'slam'); ev(0.72, 'pop'); ev(1.6, 'menu'); ev(2.4, 'pop')
    for rs, n, sub, cs in ROUNDS:
        ev(rs - 0.08, 'whoosh'); ev(rs, 'crit'); ev(rs + 0.5, 'pop')
    ev(5.36, 'pop'); ev(6.56, 'blip', pitch=0.6); ev(7.48, 'pop'); ev(8.37, 'sparkle')
    ev(13.04, 'pop'); ev(13.6, 'drain'); ev(14.28, 'blip', pitch=0.5); ev(15.12, 'pop'); ev(16.2, 'sparkle')
    ev(20.12, 'pop'); ev(20.93, 'blip', pitch=0.5); ev(21.76, 'pop'); ev(23.04, 'sparkle')
    ev(27.0, 'pop'); ev(27.12, 'pop'); ev(27.24, 'pop'); ev(27.68, 'crit')
    for s_ in SCORES: ev(s_, 'slam'); ev(s_ + 0.02, 'hit')
    for s_ in SCORES[:3]: ev(s_ + 0.15, 'cut')
    ev(KO, 'ko'); ev(KO + 0.05, 'thud'); ev(CTA, 'sparkle'); ev(CTA + 0.1, 'pop')
    for i in range(14): ev(31.3 + i * 0.07, 'tick')
    ev(BIPT, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, os.path.join(gengine.VO_DIR, NAME + '.mp3'), events, OUT, os.environ.get('PREVIEW'))
