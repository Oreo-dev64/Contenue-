"""Video 58 (~18 s): giveaway - dark 'tickets d'or' concept. Five golden 'ACCÈS FOURNISSEUR' tickets burst out of
a light flare on the shout 'JE FAIS GAGNER MON FOURNISSEUR À 5 D'ENTRE VOUS !', one ticket opens onto the supplier's
warehouse footage (authentique / déstockage / ÷3), the 4 rules tick one by one (abonne-toi, like, commente, favori),
five winner slots + a DM bubble, an anti-scam card ('je demande jamais d'argent'), 'bonne chance les gros flocos'."""
import math, os
from PIL import Image, ImageDraw, ImageFilter
from dark import stage2, glow_num, pointer, headline, RED, WHITE, PILL_DEST
from division import W, H, INK, clamp, eo, eio, eback, k, paste, pill, font, rounded
from b3common import Clip, grade, mixer, whoosh, impact, tick, pop, finish, run, SCR, tt
import numpy as np

GOLD = (255, 200, 70)
DUR = 18.3
VO = os.path.join(SCR, 'dl_vo18', 'concours.mp3')
CLIP = Clip('v4.mp4')


# ---------- ticket
def make_ticket(n):
    w, h = 560, 280
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    g = np.zeros((h, w, 4), np.uint8)
    x = np.linspace(0, 1, w)[None, :]; y = np.linspace(0, 1, h)[:, None]
    shine = 0.75 + 0.25 * np.sin((x * 3 + y * 1.5) * math.pi)
    g[..., 0] = (255 * shine).clip(0, 255)
    g[..., 1] = (196 * shine).clip(0, 255)
    g[..., 2] = (70 * shine).clip(0, 255)
    g[..., 3] = 255
    body = Image.fromarray(g, 'RGBA')
    m = Image.new('L', (w, h), 0); d = ImageDraw.Draw(m)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=255)
    for cy in (h / 2,):
        d.ellipse([-28, cy - 28, 28, cy + 28], fill=0); d.ellipse([w - 28, cy - 28, w + 28, cy + 28], fill=0)
    body.putalpha(m)
    d = ImageDraw.Draw(body)
    d.rounded_rectangle([18, 18, w - 19, h - 19], 18, outline=(120, 80, 10, 255), width=4)
    for yy in range(36, h - 30, 22):
        d.line([(w - 150, yy), (w - 150, yy + 10)], fill=(120, 80, 10, 255), width=4)
    d.text((44, 52), "TICKET D'OR", font=font(34, 'InterDisplay-Bold'), fill=(90, 55, 0, 255))
    d.text((44, 100), 'ACCÈS', font=font(64), fill=INK)
    d.text((44, 166), 'FOURNISSEUR', font=font(56), fill=INK)
    d.text((w - 75, h / 2), f'{n}/5', font=font(48), fill=INK, anchor='mm')
    pad = 60
    out = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    mm = Image.new('L', out.size, 0); mm.paste(m, (pad, pad))
    glow = Image.new('RGBA', out.size, GOLD + (255,)); glow.putalpha(mm.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.7)))
    out.alpha_composite(glow); out.alpha_composite(body, (pad, pad))
    return out


TICKETS = [make_ticket(i + 1) for i in range(5)]


def rays(img, t, cx, cy, a, col=GOLD):
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    rot = t * 0.4
    for i in range(14):
        a0 = rot + i * 2 * math.pi / 14
        p1 = (cx + 1400 * math.cos(a0 - 0.07), cy + 1400 * math.sin(a0 - 0.07))
        p2 = (cx + 1400 * math.cos(a0 + 0.07), cy + 1400 * math.sin(a0 + 0.07))
        d.polygon([(cx, cy), p1, p2], fill=col + (int(60 * a),))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(24)))
    flare = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(flare)
    d.ellipse([cx - 160, cy - 160, cx + 160, cy + 160], fill=(255, 240, 200, int(200 * a)))
    img.alpha_composite(flare.filter(ImageFilter.GaussianBlur(70)))


def fan(img, t, open_, a, cy=1180, sc=0.95):
    for i, tk in enumerate(TICKETS):
        j = i - 2
        rot = -j * 12 * open_
        x = 540 + j * 95 * open_
        y = cy + abs(j) * 34 * open_ - (1 - open_) * 0
        paste(img, tk, x, y, sc, a, rot=rot)


# ---------- icons for the rules
def icon(kind, col, s=110):
    im = Image.new('RGBA', (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = col + (255,); wdt = 9
    if kind == 'follow':
        d.ellipse([s * .28, s * .1, s * .62, s * .44], outline=c, width=wdt)
        d.arc([s * .1, s * .5, s * .8, s * 1.15], 180, 360, fill=c, width=wdt)
        d.line([(s * .78, s * .3), (s * .78, s * .62)], fill=c, width=wdt); d.line([(s * .62, s * .46), (s * .94, s * .46)], fill=c, width=wdt)
    elif kind == 'like':
        r = s * .22
        d.ellipse([s * .1, s * .18, s * .1 + 2 * r, s * .18 + 2 * r], fill=c)
        d.ellipse([s * .9 - 2 * r, s * .18, s * .9, s * .18 + 2 * r], fill=c)
        d.polygon([(s * .12, s * .46), (s * .88, s * .46), (s * .5, s * .88)], fill=c)
    elif kind == 'comment':
        d.rounded_rectangle([s * .1, s * .14, s * .9, s * .7], 22, outline=c, width=wdt)
        d.polygon([(s * .28, s * .68), (s * .5, s * .68), (s * .26, s * .9)], fill=c)
        for x in (.32, .5, .68): d.ellipse([s * x - 7, s * .42 - 7, s * x + 7, s * .42 + 7], fill=c)
    elif kind == 'fav':
        d.polygon([(s * .22, s * .08), (s * .78, s * .08), (s * .78, s * .92), (s * .5, s * .7), (s * .22, s * .92)], outline=c, width=wdt)
        d.line([(s * .22, s * .08), (s * .78, s * .08)], fill=c, width=wdt)
    return im


RULES = [('follow', 'ABONNE-TOI', 8.667), ('like', 'LIKE', 9.36), ('comment', 'COMMENTE', 9.92), ('fav', 'METS EN FAVORI', 10.72)]
ICONS = {kd: icon(kd, GOLD) for kd, _, _ in RULES}


def rules(img, t, a):
    for i, (kd, txt, t0) in enumerate(RULES):
        if t < t0 - 0.1: continue
        p = eback(k(t, t0 - 0.1, 0.35), 1.5)
        y = 760 + i * 230
        x0 = 140 + (1 - p) * -200
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        al = int(255 * a * min(1, p))
        d.rounded_rectangle([x0 - 50, y - 95, x0 + 850, y + 95], 40, fill=(14, 13, 10, int(220 * a * min(1, p))),
                            outline=GOLD + (int(al * 0.5),), width=3)
        img.alpha_composite(lay)
        paste(img, ICONS[kd], x0 + 60, y, 1.0, a * min(1, p))
        d = ImageDraw.Draw(img)
        d.text((x0 + 160, y), txt, font=font(76), fill=WHITE + (al,), anchor='lm')
        q = eback(k(t, t0 + 0.2, 0.3), 2.0)
        if q > 0:
            ck = Image.new('RGBA', (120, 120), (0, 0, 0, 0)); cd = ImageDraw.Draw(ck)
            cd.ellipse([4, 4, 116, 116], fill=GOLD + (255,))
            cd.line([(34, 62), (54, 82), (88, 40)], fill=INK, width=12, joint='curve')
            paste(img, ck, x0 + 760, y, q * 0.9, a * min(1, q))


def winners(img, t, t0, a):
    for i in range(5):
        p = eback(k(t, t0 + i * 0.09, 0.35), 1.8)
        if p <= 0: continue
        cx = 140 + i * 200; cy = 1080
        lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        al = int(255 * a * min(1, p))
        d.ellipse([cx - 80, cy - 80, cx + 80, cy + 80], fill=(24, 22, 16, al), outline=GOLD + (al,), width=6)
        d.ellipse([cx - 28, cy - 50, cx + 28, cy + 6], fill=(90, 85, 70, al))
        d.pieslice([cx - 55, cy + 10, cx + 55, cy + 110], 180, 360, fill=(90, 85, 70, al))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10))); img.alpha_composite(lay)
        ImageDraw.Draw(img).text((cx, cy + 120), f'#{i + 1}', font=font(44), fill=GOLD + (al,), anchor='mm')


def dm_bubble(img, t, t0, a):
    p = eback(k(t, t0, 0.4), 1.4)
    if p <= 0: return
    w, h = 820, 200
    im = Image.new('RGBA', (w + 60, h + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 30, 30 + w, 30 + h], 50, fill=(30, 30, 36, 245))
    d.ellipse([60, 70, 180, 190], fill=GOLD + (255,))
    d.text((120, 130), 'DM', font=font(44), fill=INK, anchor='mm')
    d.text((210, 92), 'Nouveau message', font=font(34, 'InterDisplay-SemiBold'), fill=(170, 170, 180, 255))
    d.text((210, 150), "Bravo, t'as gagné !", font=font(58), fill=WHITE, anchor='lm')
    paste(img, im, 540, 1420 + (1 - p) * 200, 1.0, a * min(1, p))


def warning(img, t, t0, a):
    p = eback(k(t, t0, 0.45), 1.2)
    if p <= 0: return
    w, h = 900, 640
    im = Image.new('RGBA', (w + 80, h + 80), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([40, 40, 40 + w, 40 + h], 50, fill=(18, 10, 10, 240), outline=RED + (255,), width=5)
    # shield
    cx, cy = 40 + w / 2, 200
    d.polygon([(cx - 80, cy - 90), (cx + 80, cy - 90), (cx + 80, cy + 10), (cx, cy + 100), (cx - 80, cy + 10)], fill=RED + (255,))
    d.text((cx, cy - 5), '!', font=font(130), fill=WHITE, anchor='mm')
    d.text((cx, 380), 'FAUX COMPTES', font=font(72), fill=RED, anchor='mm')
    d.text((cx, 470), 'Je ne demande', font=font(56, 'InterDisplay-Bold'), fill=WHITE, anchor='mm')
    d.text((cx, 540), "JAMAIS d'argent.", font=font(64), fill=WHITE, anchor='mm')
    g = im.filter(ImageFilter.GaussianBlur(20))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.alpha_composite(g); out.alpha_composite(im)
    paste(img, out, 540, 1180, 0.9 + 0.1 * p, a * min(1, p))


def footage_window(img, t, s, a, sc=1.0):
    w, h = 900, 760
    fr = grade(CLIP.at(s), 0.9, 1.06)
    ch = 720 * h / w
    fr = fr.crop((0, int((1280 - ch) / 2), 720, int((1280 + ch) / 2))).resize((w, h), Image.BICUBIC)
    win = rounded(fr.convert('RGBA'), 40)
    pad = 60
    out = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(out)
    d.rounded_rectangle([pad - 5, pad - 5, pad + w + 5, pad + h + 5], 44, outline=GOLD + (255,), width=6)
    out = Image.alpha_composite(out.filter(ImageFilter.GaussianBlur(20)), out)
    out.alpha_composite(win, (pad, pad))
    paste(img, out, 540, 1050, sc, a)


PILL_NIKE = pill('NIKE RUNNING', 44, WHITE, INK)
PILL_AUTH = pill('AUTHENTIQUE', 44, GOLD, INK, check=True)
PILL_DEST2 = pill('DÉSTOCKAGE', 44, WHITE, INK, check=True)
PILL_BIO = pill('ABONNE-TOI', 58, GOLD, INK)

WORDS = [(0.16, 'JE'), (0.32, 'FAIS'), (0.48, 'GAGNER'), (0.8, 'MON'), (0.92, 'FOURNISSEUR'), (1.76, 'À'),
         (1.813, '5'), (2.04, "D'ENTRE"), (2.4, 'VOUS !'), (3.2, 'LE'), (3.36, 'FOURNISSEUR'), (3.84, 'NIKE'),
         (4.28, 'RUNNING :'), (4.88, 'AUTHENTIQUE,'), (5.56, 'EN'), (5.68, 'DÉSTOCKAGE,'), (6.52, 'TROIS'),
         (6.72, 'FOIS'), (6.92, 'MOINS'), (7.2, 'CHER.'), (7.64, 'POUR'), (7.76, 'PARTICIPER :'),
         (11.413, '5'), (11.6, 'GAGNANTS.'), (12.12, 'JE'), (12.24, 'VOUS'), (12.44, 'CONTACTE'), (12.68, 'EN'),
         (12.76, 'DM.'), (13.42, 'ET'), (13.48, 'FAIS'), (13.64, 'GAFFE'), (13.88, 'AUX'), (13.96, 'FAUX'),
         (14.16, 'COMPTES'), (16.56, 'BONNE'), (16.76, 'CHANCE,'), (17.013, 'LES'), (17.12, 'GROS'), (17.24, 'FLOCOS.')]
BREAKS = [0.16, 3.2, 4.88, 6.52, 7.64, 8.6, 11.413, 12.12, 13.42, 16.56]
AC = {'GAGNER': GOLD, '5': GOLD, 'VOUS !': GOLD, 'NIKE': GOLD, 'RUNNING :': GOLD, 'AUTHENTIQUE,': GOLD,
      'DÉSTOCKAGE,': GOLD, 'CHER.': GOLD, 'PARTICIPER :': GOLD, 'GAGNANTS.': GOLD, 'DM.': GOLD, 'FAUX': RED,
      'COMPTES': RED, 'CHANCE,': GOLD, 'FLOCOS.': GOLD}


def render(t):
    warn = 13.35 <= t < 16.5
    img = stage2(t, RED if warn else GOLD, 0.6)
    # S1 hook: flare + five tickets burst open (visible from frame 0)
    if t < 3.4:
        out = eio(k(t, 3.15, 0.25))
        rays(img, t, 540, 1180, (0.6 + 0.4 * math.sin(math.pi * k(t, 1.8, 0.5))) * (1 - out))
        op = 0.25 + 0.75 * eback(k(t, 0.0, 0.7), 1.3)
        fan(img, t, op, 1 - out)
        if t >= 1.813:
            p = eback(k(t, 1.813, 0.3), 2.2)
            paste(img, glow_num('×5', 220, GOLD), 540, 1640, p, min(1, p * 2) * (1 - out))
    # S2 supplier footage (3.2 - 7.6)
    if 3.15 <= t < 7.8:
        e = eback(k(t, 3.2, 0.5), 1.0)
        out = eio(k(t, 7.55, 0.25))
        footage_window(img, t, 0.3 + (t - 3.2), min(1, e * 1.5) * (1 - out), (0.85 + 0.15 * e) * (1 - 0.2 * out))
        for t0, pl, y in ((3.84, PILL_NIKE, 1540), (4.88, PILL_AUTH, 1640), (5.68, PILL_DEST2, 1740)):
            if t >= t0:
                p = eback(k(t, t0, 0.35), 1.5)
                paste(img, pl, 540, y, p, min(1, p) * (1 - out))
        if t >= 6.52:
            p = eback(k(t, 6.52, 0.4), 1.8)
            paste(img, glow_num('÷3', 220, GOLD), 880, 760, p, min(1, p * 2) * (1 - out), rot=-8)
    # S3 rules (7.64 - 11.4)
    if 7.6 <= t < 11.6:
        out = eio(k(t, 11.35, 0.25))
        rules(img, t, 1 - out)
    # S4 winners + DM (11.4 - 13.35)
    if 11.35 <= t < 13.5:
        out = eio(k(t, 13.3, 0.2))
        winners(img, t, 11.413, 1 - out)
        dm_bubble(img, t, 12.44, 1 - out)
    # S5 anti-scam (13.35 - 16.5)
    if 13.35 <= t < 16.7:
        out = eio(k(t, 16.45, 0.25))
        warning(img, t, 13.42, 1 - out)
    # S6 good luck + CTA
    if t >= 16.45:
        e = eback(k(t, 16.5, 0.5), 1.0)
        rays(img, t, 540, 1300, 0.7 * min(1, e))
        fan(img, t, min(1, e), min(1, e * 1.4), cy=1300, sc=0.85)
        pointer(img, t, 16.6, GOLD)
        pb = eback(k(t, 16.9, 0.4), 1.4)
        paste(img, PILL_BIO, 540, 1720, pb, min(1, pb))
    headline(img, t, WORDS, BREAKS, AC)
    return finish(img, t)


def sfx():
    out, add = mixer(DUR)
    x = tt(1.2); shimmer = sum(np.sin(2 * np.pi * f * x) for f in (1320, 1760, 2640)) * np.exp(-x * 3) / 3
    add(0.0, whoosh(0.6, 2), 0.25); add(0.1, impact(), 0.5); add(0.2, shimmer, 0.12)
    add(1.813, impact(), 0.35)
    add(3.15, whoosh(0.45, 3), 0.2)
    for t0 in (3.84, 4.88, 5.68): add(t0, pop(), 0.15)
    add(6.52, impact(), 0.25)
    for _, _, t0 in RULES: add(t0 + 0.2, tick(2400), 0.18)
    for i in range(5): add(11.413 + i * 0.09, pop(), 0.12)
    add(12.44, tick(1800), 0.2); add(12.52, tick(2400), 0.2)
    add(13.42, impact(), 0.25)
    add(16.5, whoosh(0.5, 5), 0.2); add(16.6, shimmer, 0.12)
    return out


if __name__ == '__main__':
    run('concours', render, sfx, VO, DUR)
