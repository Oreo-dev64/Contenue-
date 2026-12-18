"""Video 28: 'La course : floco vs moi' - pixel, synced to ElevenLabs VO."""
import math, os, sys
from PIL import Image, ImageDraw, ImageEnhance
sys.path.insert(0, os.path.dirname(__file__))
from engine import *

DUR = 15.8
VO = os.path.join(SCR, 'dl_vo6', 'course.mp3')
OUT = os.environ.get('OUT', os.path.join(SCR, 'course.mp4'))

S = Scene()
events = []
ev = lambda t, n, **k: events.append((t, n, k))
LF, LM = 1330, 1760  # lane feet


def faded(k):
    im = char_img('floco', 'idle', 11, flip=True)
    if k <= 0: return im
    rgb = ImageEnhance.Color(im.convert('RGB')).enhance(1 - k)
    rgb = Image.blend(rgb, Image.new('RGB', im.size, (200, 190, 170)), 0.5 * k)
    out = rgb.convert('RGBA'); out.putalpha(im.getchannel('A'))
    return out


def track(d, t, speed):
    d.rectangle([0, 1150, W, 1800], fill=(170, 70, 50))
    for y in (1150, 1370, 1800):
        d.rectangle([0, y - 6, W, y + 6], fill=WHT)
    off = (t * 900 * speed) % 240
    for i in range(-1, 6):
        x = W - (i * 240 + off)
        d.rectangle([x, 1580, x + 120, 1592], fill=(240, 220, 200))
        d.rectangle([x, 1260, x + 120, 1270], fill=(240, 220, 200))


def xpos(t, who):
    if t < 1.52: return 160
    if who == 'f':
        if t < 6.72: return 160 + ease_out((t - 1.52) / 1.5) * 560
        return 720 - (t - 6.72) / 3.5 * 520 if t < 10.8 else 200
    if t < 7.65: return 160 + ease_out((t - 1.52) / 3) * 280
    return 440 + ease_out((t - 7.65) / 2.5) * 420


def render(t):
    theme = 'gold' if 10.8 <= t < 12.08 else ('red' if t >= 12.08 else 'blue')
    img, d = S.frame(theme, t)
    sh = (0, 0)
    if theme == 'gold':
        sunburst(img, t, 540, 800, 0.5, tint=(255, 220, 120))
    if t < 12.08:
        run = 1.52 <= t < 10.8
        track(d, t, 1 if run else 0)
        if t >= 9.6:  # finish line
            x = W - (t - 9.6) * 500 + 200
            for r in range(16):
                for c in range(2):
                    d.rectangle([x + c * 40, 1150 + r * 40, x + c * 40 + 40, 1190 + r * 40],
                                fill=WHT if (r + c) % 2 else BLK)
        fk = min(1, max(0, (t - 6.72) / 0.8))
        fx = xpos(t, 'f'); mx = xpos(t, 'm')
        jump = (lambda: -int(abs(math.sin(t * 14)) * 22)) if run else (lambda: 0)
        place(img, faded(fk), fx, LF, dy=jump())
        name_tag(img, 'FLOCO', fx, LF - 300)
        place(img, char_img('moi', 'arms_up' if t >= 10.8 else 'idle', 11, flip=True), mx, LM, dy=jump())
        name_tag(img, 'MOI', mx, LM - 300, (60, 180, 90))
        if t >= 4.08 and t < 6.72:
            sticker(img, '1:1', fx + 90, LF - 380, 8, RED, WHT, angle=6, scale=pop(t, 4.48))
        if 6.72 <= t < 9.0:
            sticker(img, 'IL DETEINT !', fx, LF - 400, 7, GREY, BLK, angle=-5, scale=pop(t, 6.72))
            for i in range(6):
                y = LF - 120 + ((t * 300 + i * 40) % 160)
                d.rectangle([fx - 70 + i * 26, y, fx - 60 + i * 26, y + 16], fill=(120, 110, 90))
        if 7.65 <= t < 10.8:
            sticker(img, 'NIKE RUNNING', mx, LM - 400, 6, GRN, BLK, angle=4, scale=pop(t, 8.28))
        if t < 1.52:
            for s_, n in ((0.14, '3'), (0.6, '2'), (1.12, '1')):
                if s_ <= t < s_ + 0.46:
                    big3d(img, n, 540, 760, 26, YEL, scale=pop(t, s_, 0.15, 0.5))
        elif t < 2.4:
            big3d(img, 'PARTEZ !', 540, 760, 16, GRN, shade=(10, 90, 40), scale=pop(t, 1.52, 0.15, 0.5))
        if t >= 10.8:
            big3d(img, 'VICTOIRE !', 540, 760, 14, YEL, scale=pop(t, 10.8, 0.15, 0.5))
            sh = shake_amt(t, 10.8, 0.3, 14)
    else:
        place(img, faded(1), 540, 1700, dy=0)
        name_tag(img, 'FLOCO', 540, 1700 - 300)
        r = 80; cx = 540 + math.sin(t * 4) * 260; cy = 1150
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GREY, width=14)
        d.line([(cx + 56, cy + 56), (cx + 140, cy + 140)], fill=(120, 80, 40), width=24)
        bubble(img, 'IL EST OU MON SWOOSH ?', 540, 760, 7, 14, tail=(0, 1), scale=pop(t, 12.9))
        if t >= 15.2:
            sticker(img, 'BIP', 540, 1420, 16, BLK, WHT, angle=-4, scale=pop(t, 15.2, 0.12, 0.4))
            sh = shake_amt(t, 15.2, 0.25, 10)

    caption(img, d, t, 0.0, '3, 2, 1... PARTEZ !', 10, 196, cps=14, end=2.48)
    caption(img, d, t, 2.5, 'LE FLOCO DEMARRE FORT AVEC SON 1:1', 8, 196, {'1:1.': RED, '1:1': RED}, end=5.18)
    caption(img, d, t, 5.2, 'PREMIER VIRAGE... IL DETEINT !', 8, 196, {'DETEINT': GREY}, end=7.63)
    caption(img, d, t, 7.65, 'MOI, EN NIKE RUNNING, JE PASSE DEVANT', 8, 196, {'NIKE': GRN}, end=10.78)
    caption(img, d, t, 10.8, 'VICTOIRE !', 11, 196, end=12.06)
    caption(img, d, t, 12.08, 'LE FLOCO CHERCHE SON SWOOSH, CE FILS DE', 8, 196, {'SWOOSH,': RED, 'FILS': YEL})

    if 10.8 <= t < 10.92: overlay(img, WHT, 170)
    return finish(img, sh)


def plan():
    for s_ in (0.14, 0.6, 1.12): ev(s_, 'blip', pitch=0.8)
    ev(1.52, 'blip', pitch=1.6); ev(1.55, 'whoosh')
    for i in range(30): ev(1.6 + i * 0.3, 'tick')
    ev(4.48, 'pop'); ev(6.72, 'drain'); ev(8.28, 'pop'); ev(9.8, 'whoosh'); ev(10.8, 'crit'); ev(10.85, 'sparkle')
    ev(12.08, 'fall'); ev(12.9, 'pop')
    ev(15.2, 'bip', dur=0.6)


if __name__ == '__main__':
    plan()
    render_video(render, DUR, VO, events, OUT, os.environ.get('PREVIEW'))
