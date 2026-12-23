"""Video 35 (premium, ~31 s): 'Escape game : sors de la boutique du gros floco' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw, ImageEnhance
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 31.6
VO = os.path.join(SCR, 'dl_vo7', 'escape.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'escape.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))
ST = os.path.join(SCR, 'stills')
FAKEM = polaroid(fake_photo(mirror=True), 420)
SHINY = polaroid(fake_photo(), 420)
REALS = [polaroid(Image.open(os.path.join(ST, n)).convert('RGBA'), 300) for n in ('v8_20.jpg', 'v6_4.jpg', 'v8_27.jpg')]
BOX = box(16)
DX = (190, 540, 890)
DY0, DY1 = 820, 1330
OPEN = (5.16, 11.68, 19.04)
PANIC = 17.52
OUTT = 25.52
BIPT = 30.88


def faded(p, k):
    rgb = ImageEnhance.Color(p.convert('RGB')).enhance(1 - 0.9 * k)
    rgb = Image.blend(rgb, Image.new('RGB', p.size, (215, 205, 185)), 0.5 * k)
    out = rgb.convert('RGBA'); out.putalpha(p.getchannel('A'))
    return out


def timer(t):
    if t < PANIC: return 60 - (t / PANIC) * 50
    return max(3.0, 10 - (min(t, OUTT) - PANIC) * 0.9)


def door(img, d, i, k, dead=False, win=False):
    cx = DX[i]
    x0, x1 = cx - 140, cx + 140
    d.rectangle([x0 - 16, DY0 - 16, x1 + 16, DY1], fill=BLK)
    inner = [(70, 20, 30), (60, 60, 70), (255, 230, 150)][i]
    d.rectangle([x0, DY0, x1, DY1], fill=inner)
    if k < 1:
        w = int(280 * (1 - k))
        col = [(150, 80, 40), (120, 70, 40), (110, 60, 30)][i]
        d.rectangle([x0, DY0, x0 + w, DY1], fill=col)
        if w > 60:
            d.rectangle([x0 + 20, DY0 + 30, x0 + w - 20, DY0 + 220], outline=tuple(c - 30 for c in col), width=8)
            d.rectangle([x0 + 20, DY0 + 260, x0 + w - 20, DY1 - 30], outline=tuple(c - 30 for c in col), width=8)
            d.ellipse([x0 + w - 50, DY0 + 240, x0 + w - 26, DY0 + 264], fill=YEL)
    sticker(img, str(i + 1), cx, DY0 - 70, 10, YEL, BLK)
    if dead:
        d.line([(x0 + 10, DY0 + 30), (x1 - 10, DY1 - 30)], fill=RED, width=22)
        d.line([(x1 - 10, DY0 + 30), (x0 + 10, DY1 - 30)], fill=RED, width=22)
    if win:
        d.rectangle([x0 - 26, DY0 - 26, x1 + 26, DY1 + 6], outline=GRN, width=12)


def machine(img, d, cx, cy, t):
    d.rectangle([cx - 190, cy - 230, cx + 190, cy + 230], fill=(235, 235, 245), outline=BLK, width=10)
    d.rectangle([cx - 190, cy - 230, cx + 190, cy - 150], fill=(200, 200, 215), outline=BLK, width=10)
    d.ellipse([cx + 110, cy - 205, cx + 150, cy - 170], fill=RED)
    d.ellipse([cx - 140, cy - 110, cx + 140, cy + 170], fill=BLK)
    d.ellipse([cx - 115, cy - 85, cx + 115, cy + 145], fill=(90, 170, 230))
    for j in range(5):
        a = t * 9 + j * 1.256
        x, y = cx + math.cos(a) * 70, cy + 30 + math.sin(a) * 70
        d.rectangle([x - 18, y - 18, x + 18, y + 18], fill=[RED, YEL, PINK, CYAN, GRN][j])


def hud(img, d, t):
    n = int(timer(t))
    panic = PANIC <= t < OUTT
    blink = panic and int(t * 6) % 2 == 0
    sticker(img, '00:%02d' % n, 860, 600, 9, RED if blink else BLK, WHT, angle=0,
            scale=1.15 if blink else 1.0)
    sticker(img, 'ESCAPE', 200, 600, 6, YEL, BLK, angle=-4)


def render(t):
    if t < OPEN[0]: theme = 'purple'
    elif t < PANIC: theme = 'red' if (10.8 <= t < 11.68 or 16.44 <= t < PANIC) else 'blue'
    elif t < OPEN[2]: theme = 'red'
    elif t < OUTT: theme = 'gold'
    elif t < 26.4: theme = 'gold'
    else: theme = 'red'
    img, d = S.frame(theme, t)
    sh = (0, 0)

    if t < 3.24:
        # intro: locked in the floco shop
        d.rectangle([90, 700, 990, 820], fill=(120, 20, 40), outline=BLK, width=10)
        draw_text_c(d, 540, 728, 'BOUTIQUE DU GROS FLOCO', 6, YEL, shadow=BLK)
        big3d(img, 'ESCAPE', 540, 960, 17, YEL, scale=pop(t, 0.06, 0.18, 0.4), angle=-4)
        big3d(img, 'GAME', 540, 1140, 17, WHT, scale=pop(t, 0.3, 0.18, 0.4), angle=3)
        place(img, char_img('moi', 'idle', 11), 540, 1820, dy=bounce(t, 3, 6))
        sticker(img, '60 SECONDES', 540, 1340, 8, RED, WHT, angle=-3, scale=pop(t, 0.9))
        if t >= 1.84:
            stamp(img, 'ENFERME', 540, 1500, 8, RED, angle=-10, scale=pop(t, 1.84, 0.15, 0.5))
    elif t < 25.52:
        for i in range(3):
            k = ease_out((t - OPEN[i]) / 0.35) if t >= OPEN[i] else 0
            door(img, d, i, k, dead=(i == 0 and t >= 10.8) or (i == 1 and t >= 16.44), win=(i == 2 and t >= 23.12))
        if t < OPEN[0]:
            sticker(img, '3 PORTES', 540, 1460, 10, YEL, BLK, angle=-3, scale=pop(t, 3.24))
            if t >= 4.04:
                sticker(img, '1 SEULE SORTIE', 540, 1620, 8, GRN, BLK, angle=3, scale=pop(t, 4.04))
            place(img, char_img('moi', 'point', 10), 540, 1880, dy=bounce(t, 2.4, 6))
        elif t < 11.68:
            # door 1: too good to be true -> mirrored swoosh
            overlay(img, BLK, 120)
            paste(img, FAKEM, 540, 1150, scale=pop(t, 6.08, 0.25), angle=-3) if t >= 6.08 else None
            if 6.6 <= t < 9.04:
                sticker(img, 'TROP BEAU ?', 540, 1500, 9, YEL, BLK, angle=4, scale=pop(t, 6.6))
                for j in range(6):
                    a = t * 3 + j
                    x, y = 540 + math.cos(a) * 280, 1150 + math.sin(a * 1.3) * 300
                    d.rectangle([x - 10, y - 10, x + 10, y + 10], fill=YEL)
            if t >= 9.04:
                sticker(img, "SWOOSH A L'ENVERS", 540, 1500, 7, RED, WHT, angle=-4, scale=pop(t, 9.04))
                arrow(d, 860, 1300, 680, 1180, RED)
            if t >= 10.8:
                stamp(img, 'PIEGE', 540, 1150, 16, RED, angle=-12, scale=pop(t, 10.8, 0.15, 0.5))
                sh = shake_amt(t, 10.8, 0.3, 18)
        elif t < PANIC:
            overlay(img, BLK, 120)
            if t < 14.48:
                paste(img, SHINY, 540, 1150, scale=pop(t, 12.64, 0.25), angle=3) if t >= 12.64 else None
                if t >= 12.64:
                    for j in range(10):
                        ph = (t * 4 + j * 0.37) % 1
                        x = 300 + (j * 97) % 480; y = 900 + (j * 173) % 520
                        s = int(22 * math.sin(ph * math.pi))
                        d.polygon([(x, y - s), (x + s // 3, y), (x, y + s), (x - s // 3, y)], fill=WHT)
                        d.polygon([(x - s, y), (x, y - s // 3), (x + s, y), (x, y + s // 3)], fill=WHT)
                    sticker(img, 'BRILLE DE PARTOUT', 540, 1500, 7, YEL, BLK, angle=-3, scale=pop(t, 13.4))
            else:
                k = max(0.0, min(1.0, (t - 15.6) / 0.7))
                if t < 15.6:
                    machine(img, d, 540, 1150, t)
                    sticker(img, '1ER LAVAGE', 540, 1500, 8, CYAN, BLK, angle=3, scale=pop(t, 14.48))
                else:
                    paste(img, faded(SHINY, k), 540, 1150, angle=3)
                    sticker(img, 'IL DETEINT', 540, 1500, 9, GREY, BLK, angle=-4, scale=pop(t, 15.6))
                if t >= 16.44:
                    stamp(img, 'PIEGE', 540, 1150, 16, RED, angle=10, scale=pop(t, 16.44, 0.15, 0.5))
                    sh = shake_amt(t, 16.44, 0.3, 18)
        elif t < OPEN[2]:
            # panic
            if int(t * 6) % 2 == 0: overlay(img, (255, 0, 40), 90)
            overlay(img, BLK, 110)
            big3d(img, '10', 540, 1120, 30, RED, shade=(90, 0, 20), scale=pop(t, PANIC, 0.15, 0.5))
            sticker(img, 'SECONDES', 540, 1400, 9, WHT, BLK, angle=-3, scale=pop(t, 17.9))
            place(img, char_img('moi', 'arms_up', 10), 540 + int(math.sin(t * 40) * 10), 1880)
            sh = shake_amt(t, PANIC, 0.4, 14)
        else:
            sunburst(img, t, 540, 1150, 0.7, tint=(255, 220, 120))
            overlay(img, BLK, 60)
            paste(img, BOX, 540, 1240, scale=pop(t, 19.3, 0.25))
            sticker(img, 'DESTOCKAGE', 540, 1460, 9, YEL, BLK, angle=-3, scale=pop(t, 20.0))
            for j, (s0, x, a) in enumerate(((20.5, 270, -6), (20.75, 540, 3), (21.0, 810, 7))):
                if t >= s0:
                    yy = 960 - int(ease_out((t - s0) / 0.4) * 40)
                    paste(img, REALS[j], x, yy, scale=pop(t, s0, 0.25) * 0.85, angle=a)
            if t >= 21.52:
                sticker(img, 'ETIQUETTES', 270, 1640, 6, GRN, BLK, angle=-5, scale=pop(t, 21.52))
            if t >= 22.32:
                sticker(img, 'FINITIONS', 810, 1640, 6, GRN, BLK, angle=5, scale=pop(t, 22.32))
            if t >= 23.12:
                stamp(img, 'TOUT EST VRAI', 540, 1780, 9, GRN, angle=-6, scale=pop(t, 23.12, 0.15, 0.5))
            if t >= 23.84:
                sticker(img, 'SORTI DES MAGASINS', 540, 700, 6, WHT, BLK, angle=2, scale=pop(t, 23.84))
    elif t < 26.4:
        sunburst(img, t, 540, 1100, 0.9, tint=(120, 255, 160))
        d.rectangle([300, 720, 780, 840], fill=GRN, outline=BLK, width=10)
        draw_text_c(d, 540, 750, 'SORTIE', 10, WHT, shadow=BLK)
        big3d(img, 'TU SORS', 540, 1000, 18, GRN, shade=(10, 90, 40), scale=pop(t, OUTT, 0.18, 0.5), angle=-4)
        place(img, char_img('moi', 'arms_up', 12), 540, 1820, dy=bounce(t, 4, 18))
    else:
        # floco stuck inside
        place(img, char_img('floco', 'idle', 17), 540, 1800, dy=bounce(t, 3, 4))
        for x in range(250, 850, 80):
            d.rectangle([x, 1180, x + 24, 1830], fill=(60, 60, 70), outline=BLK, width=4)
        d.rectangle([230, 1160, 850, 1200], fill=(60, 60, 70), outline=BLK, width=4)
        sticker(img, 'GROS FLOCO', 540, 1090, 7, RED, WHT)
        stamp(img, 'COINCE', 540, 860, 14, RED, angle=-8, scale=pop(t, 27.6, 0.15, 0.5))
        if t >= 29.36:
            sticker(img, '1:1', 840, 1420, 9, RED, WHT, angle=10, scale=pop(t, 29.36))
        if t >= BIPT:
            sticker(img, 'BIP', 540, 1080, 16, BLK, WHT, angle=-4, scale=pop(t, BIPT, 0.12, 0.4))
            sh = shake_amt(t, BIPT, 0.25, 10)

    if t < OUTT:
        hud(img, d, t)
    elif t < 26.4:
        sticker(img, 'ECHAPPE EN 00:03', 540, 600, 7, GRN, BLK)

    caption(img, d, t, 0.0, "T'AS 60 SECONDES POUR SORTIR DE LA BOUTIQUE DU GROS FLOCO", 8, 196,
            {'60': RED, 'FLOCO': RED}, cps=40, end=3.22)
    caption(img, d, t, 3.24, 'TROIS PORTES. UNE SEULE SORTIE.', 8, 196, {'SORTIE.': GRN}, end=5.14)
    caption(img, d, t, 5.16, 'PORTE 1 : UN JOGGING TROP BEAU POUR ETRE VRAI.', 8, 196, {'VRAI.': YEL}, end=7.98)
    caption(img, d, t, 8.0, "TU L'OUVRES... LE SWOOSH EST A L'ENVERS.", 8, 196, {'SWOOSH': RED}, end=10.78)
    caption(img, d, t, 10.8, 'PIEGE !', 12, 196, {'PIEGE': RED}, end=11.66)
    caption(img, d, t, 11.68, 'PORTE 2 : UN T SHIRT QUI BRILLE DE PARTOUT.', 8, 196, {'BRILLE': YEL}, end=14.46)
    caption(img, d, t, 14.48, 'PREMIER LAVAGE... IL DETEINT.', 8, 196, {'DETEINT.': GREY}, end=16.42)
    caption(img, d, t, 16.44, 'ENCORE UN PIEGE !', 9, 196, {'PIEGE': RED}, end=17.5)
    caption(img, d, t, 17.52, 'IL TE RESTE DIX SECONDES.', 9, 196, {'DIX': RED}, end=19.02)
    caption(img, d, t, 19.04, 'PORTE 3 : UN CARTON DE DESTOCKAGE.', 8, 196, {'DESTOCKAGE.': YEL}, end=21.5)
    caption(img, d, t, 21.52, 'LES ETIQUETTES, LES FINITIONS, TOUT EST VRAI, SORTI DES MAGASINS.', 8, 196,
            {'VRAI,': GRN}, cps=45, end=25.5)
    caption(img, d, t, 25.52, 'TU SORS !', 12, 196, {'SORS': GRN}, end=26.46)
    caption(img, d, t, 26.48, "LE GROS FLOCO, LUI, IL EST ENCORE COINCE A L'INTERIEUR AVEC SON 1:1, CE FILS DE", 8, 196,
            {'FLOCO,': RED, '1:1,': RED, 'FILS': YEL}, cps=36)

    for s_ in (OPEN[0], OPEN[1], OPEN[2], OUTT):
        if s_ <= t < s_ + 0.12: overlay(img, WHT, 170)
    for s_ in (10.8, 16.44, 26.4):
        if s_ <= t < s_ + 0.14: overlay(img, (255, 0, 40), 150)
    return finish(img, sh)


def plan():
    ev(0.06, 'slam'); ev(0.3, 'slam'); ev(0.9, 'pop'); ev(1.84, 'thud')
    for i in range(int(PANIC / 0.6)): ev(2.4 + i * 0.6, 'tick')
    ev(3.24, 'menu'); ev(4.04, 'pop')
    for s_ in OPEN: ev(s_, 'whoosh')
    ev(6.08, 'pop'); ev(6.6, 'sparkle'); ev(9.04, 'blip', pitch=0.6); ev(10.8, 'alarm'); ev(10.82, 'hit')
    ev(12.64, 'sparkle'); ev(13.4, 'pop'); ev(14.48, 'drain'); ev(15.6, 'blip', pitch=0.5); ev(16.44, 'alarm')
    ev(16.46, 'hit')
    ev(PANIC, 'alarm'); ev(PANIC + 0.6, 'alarm')
    for i in range(10): ev(PANIC + i * 0.35, 'tick')
    ev(19.3, 'pop'); ev(19.32, 'sparkle'); ev(20.0, 'pop')
    for s_ in (20.5, 20.75, 21.0): ev(s_, 'pop')
    ev(21.52, 'pop'); ev(22.32, 'pop'); ev(23.12, 'crit'); ev(23.84, 'pop')
    ev(OUTT, 'sparkle'); ev(OUTT + 0.02, 'crit'); ev(26.4, 'thud'); ev(27.6, 'slam'); ev(29.36, 'pop')
    ev(BIPT, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
