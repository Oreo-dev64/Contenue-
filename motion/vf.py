"""Engine for the 'VRAI vs FAUX' legit-check videos 82-84 (one product each).

Layout, different from video 81:
- hook: one card with a comparison slider; a glowing divider sweeps between the authentic photo (left, green)
  and the 1:1 (right, red) while the headline asks 'c'est peut-être un faux ?';
- three points: number + title, two framed zoom crops side by side (VRAI / FAUX), verdict pills, and a
  3-slot 'DIFFÉRENCES' counter at the bottom that fills red at each fake, so the viewer waits for 3/3;
- ending: '3/3' stamp, then the authentic card with AUTHENTIQUE / DÉSTOCKAGE pills and the Discord CTA.

Each video gives a Cfg: VO (sped up by SP), word timings of the raw take, the two photos, the hook crops and
the three points. Times come from the word timings ('Un'/'Deux'/'Trois', then the next 'vrai,' and 'faux,')."""
import functools
import json
from kit22 import *

VO23 = os.path.join(SCR, 'dl_vo23')
FF = os.path.join(SCR, 'ff')
PW, PH = 470, 760
LX, RX, PY = 285, 795, 1000
HW, HH = 820, 1060  # hook / ending card


def fit(im, w, h):
    r = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * r + 1), int(im.height * r + 1)), Image.LANCZOS)
    x0, y0 = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x0, y0, x0 + w, y0 + h))


def framed(im, col, glow=0.55, r=34):
    c = rounded(im.convert('RGBA'), r)
    pad = 70
    out = Image.new('RGBA', (c.width + 2 * pad, c.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new('L', out.size, 0); m.paste(c.getchannel('A'), (pad, pad))
    g = Image.new('RGBA', out.size, col + (255,))
    g.putalpha(m.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * glow)))
    out.alpha_composite(g); out.alpha_composite(c, (pad, pad))
    ImageDraw.Draw(out).rounded_rectangle([pad, pad, pad + c.width - 1, pad + c.height - 1], r,
                                          outline=col + (255,), width=7)
    return out


class Cfg:
    pass


class VF:
    def __init__(self, c):
        self.c = c
        self.SP = c.SP
        raw = json.load(open(c.WORDS))
        self.raw = [(a / c.SP, w) for a, w in raw]
        T = self.T = lambda x: x / c.SP

        def at(word, after=0.0):
            for a, w in self.raw:
                if w == word and a >= after - 1e-6: return a
            raise KeyError(word)
        self.at = at
        self.t_look = at('Regarde')
        starts = [at('Un'), at('Deux'), at('Trois')]
        self.points = []
        for i, (title, bv, bf, lv, lf) in enumerate(c.POINTS):
            t0 = starts[i]
            tv = at('vrai,', t0); tf = at('faux,', tv)
            self.points.append((title, t0, tv, tf, bv, bf, lv, lf))
        self.t_end = at('Tu', self.points[-1][3])
        self.t_chez = at('Chez'); self.t_auth = at("l'authentique,"); self.t_dest = at('déstockage.')
        self.t_cta = at('Discord') - 0.12
        self.DUR = c.DUR
        # headline words: hook + ending only
        hook = [(a, w.upper()) for a, w in self.raw if a < starts[0] - 0.05 and w != '!']
        end = [(a, w.upper()) for a, w in self.raw if a >= self.t_end - 0.01 and w not in ('?',)]
        if hook and hook[-1][1] in ('BIEN.',):
            pass
        self.words = hook + end
        self.breaks = sorted([0.0, at(c.HOOK_SPLIT), self.t_look, starts[0], self.t_end, self.t_chez, self.t_cta])
        self.acc = {'FAUX': RED, 'FAUX,': RED, 'AVOIR': RED, 'FOURNISSEUR,': GREEN, "L'AUTHENTIQUE,": GREEN,
                    'DÉSTOCKAGE.': GREEN, 'DISCORD': GREEN, 'BIO.': GREEN, 'VRAI': GREEN, 'POT': RED}
        self.acc.update(getattr(c, 'ACC', {}))
        v = Image.open(c.VRAI)
        if v.mode == 'RGBA':
            bg = Image.new('RGBA', v.size, (24, 24, 28, 255)); bg.alpha_composite(v); v = bg
        self.V = v.convert('RGB')
        self.F = Image.open(c.FAUX).convert('RGB')
        self.hv = fit(self.V.crop(c.HOOK_V), HW, HH)
        self.hf = fit(self.F.crop(c.HOOK_F), HW, HH)
        self.TAG_V = pill('VRAI', 64, GREEN, INK, check=True)
        self.TAG_F = pill('FAUX', 64, RED, WHITE)
        self.TAG_VG = pill('VRAI', 64, GREY, INK)
        self.TAG_FG = pill('FAUX', 64, GREY, INK)
        self.NUM = [glow_text(f'0{i + 1}', 120, WHITE) for i in range(3)]
        self.TITLE = [glow_text(p[0], 96 if len(p[0]) <= 12 else 80, WHITE) for p in self.points]
        def cap(im, w=490):
            return im if im.width <= w else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        self.LAB = [(cap(pill(p[6], 46, GREEN, INK, check=True)), cap(pill(p[7], 46, RED, WHITE))) for p in self.points]
        self.P_AUTH = pill('AUTHENTIQUE', 66, GREEN, INK, check=True)
        self.P_DEST = pill('DÉSTOCKAGE', 66, WHITE, INK, check=True)
        self.SCORE = text('DIFFÉRENCES', 40, GREY)
        self.STAMP = stamp('3/3 FAUX', 150, RED)
        self.Q = glow_num('?', 240, RED)
        self.FLOCO = stamp('GROS FLOCO', 130, RED) if getattr(c, 'FLOCO', None) else None
        self.card_end = framed(self.hv, GREEN, 0.6)
        self._panel = functools.lru_cache(None)(self._panel_raw)

    # ------------------------------------------------------------ pieces
    def _panel_raw(self, src, box, col):
        im = (self.V if src == 'v' else self.F).crop(box)
        return framed(fit(im, PW, PH), col)

    def slider(self, img, t, a, cy, x):
        """Comparison card: VRAI left of x, FAUX right of x."""
        lay = Image.new('RGBA', (HW, HH), (0, 0, 0, 255))
        lay.paste(self.hf, (0, 0))
        xi = int(max(0, min(HW, x)))
        if xi > 0: lay.paste(self.hv.crop((0, 0, xi, HH)), (0, 0))
        col = GREEN if x > HW / 2 else RED
        card = framed(lay, col, 0.5)
        d = ImageDraw.Draw(card)
        pad = 70
        gx = pad + xi
        d.rectangle([gx - 5, pad, gx + 5, pad + HH], fill=WHITE + (255,))
        d.ellipse([gx - 34, pad + HH / 2 - 34, gx + 34, pad + HH / 2 + 34], fill=WHITE + (255,))
        d.polygon([(gx - 22, pad + HH / 2), (gx - 8, pad + HH / 2 - 14), (gx - 8, pad + HH / 2 + 14)], fill=INK + (255,))
        d.polygon([(gx + 22, pad + HH / 2), (gx + 8, pad + HH / 2 - 14), (gx + 8, pad + HH / 2 + 14)], fill=INK + (255,))
        paste(img, card, 540, cy, 1, a)
        x0 = 540 - HW / 2
        paste(img, self.TAG_V, x0 + 130, cy - HH / 2 + 60, 0.75, a * min(1, xi / 200))
        paste(img, self.TAG_F, x0 + HW - 130, cy - HH / 2 + 60, 0.75, a * min(1, (HW - xi) / 200))

    def hook(self, img, t):
        t1 = self.points[0][1]
        p = eo(k(t, 0.0, 0.45))
        out = eio(k(t, t1 - 0.25, 0.25))
        # divider: starts full FAUX, sweeps to full VRAI, then oscillates around the middle
        if t < self.t_look:
            x = HW * (0.5 + 0.42 * math.sin(t * 2.6 - 1.2))
        else:
            x = HW * (0.5 + 0.18 * math.sin((t - self.t_look) * 9))
        self.slider(img, t, p * (1 - out), 1130 + 140 * (1 - p), x)
        pop_in(img, self.Q, t, self.at('faux') - 0.05, 540, 1130, s=2.2, t_out=self.t_look)

    def counter(self, img, t, a):
        if a <= 0: return
        n = sum(1 for P in self.points if t >= P[3] + 0.25)
        paste(img, self.SCORE, 540, 1585, 1, a)
        d = ImageDraw.Draw(img)
        for j in range(3):
            cx = 540 + (j - 1) * 110; cy = 1665
            on = j < n
            q = k(t, self.points[j][3] + 0.25, 0.25) if on else 0
            r = 34 + 10 * (1 - eo(q)) * (q > 0)
            fill = RED + (int(255 * a),) if on else (40, 40, 48, int(255 * a))
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=(255, 255, 255, int(90 * a)), width=3)
            if on: xmark(img, cx, cy, 14, q, WHITE, 7)

    def point(self, img, t, i):
        title, t0, tv, tf, bv, bf, lv, lf = self.points[i]
        t1 = self.points[i + 1][1] if i + 1 < 3 else self.t_end
        if not (t0 - 0.05 <= t < t1 + 0.05): return
        out = eio(k(t, t1 - 0.22, 0.22))
        pop_in(img, self.NUM[i], t, t0, 540, 200, s=1.8)
        slide_in(img, self.TITLE[i], t, t0 + 0.1, 540, 330, frm=(0, 40), d=0.3)
        pl = eo(k(t, t0 + 0.12, 0.4)); pr = eo(k(t, t0 + 0.22, 0.4))
        z = 1.0 + 0.05 * k(t, t0, t1 - t0)
        vc = GREEN if t >= tv else GREY
        fc = RED if t >= tf else GREY
        # vrai dims while the fake is being shown, and the other way round
        av = 1.0 if t < tf else 0.75
        paste(img, self._panel('v', bv, vc), LX - 520 * (1 - pl), PY, z if t < tf else 1.0, pl * (1 - out) * av)
        paste(img, self._panel('f', bf, fc), RX + 520 * (1 - pr), PY, z if t >= tf else 1.0, pr * (1 - out))
        if out < 0.9:
            pop_in(img, self.TAG_V if t >= tv else self.TAG_VG, t, t0 + 0.3, LX, PY - PH / 2 - 8, sc=0.7, s=1.5)
            pop_in(img, self.TAG_F if t >= tf else self.TAG_FG, t, t0 + 0.4, RX, PY - PH / 2 - 8, sc=0.7, s=1.5)
            pop_in(img, self.LAB[i][0], t, tv + 0.15, LX, PY + PH / 2 + 70, s=1.8)
            pop_in(img, self.LAB[i][1], t, tf + 0.15, RX, PY + PH / 2 + 70, s=1.8)
            if t >= tv + 0.3: check(img, LX + PW / 2 - 50, PY - PH / 2 + 70, 30, k(t, tv + 0.3, 0.3), GREEN, 14)
            if t >= tf + 0.3: xmark(img, RX + PW / 2 - 50, PY - PH / 2 + 70, 30, k(t, tf + 0.3, 0.3), RED, 14)

    def ending(self, img, t):
        if t >= self.t_chez:
            p = eback(k(t, self.t_chez, 0.45), 1.4)
            q = min(1, p)
            paste(img, self.card_end, 540, 1060 + 200 * (1 - q), 0.62 + 0.02 * q, min(1, p * 2))
            pop_in(img, self.P_AUTH, t, self.t_auth, 540, 1470, s=1.8, t_out=self.t_cta)
            pop_in(img, self.P_DEST, t, self.t_dest, 540, 1610, s=1.8, t_out=self.t_cta)
        else:
            # verdict: the slider frozen on the fake + 3/3 stamp
            self.slider(img, t, eo(k(t, self.t_end, 0.3)), 1130, HW * 0.08)
            pop_in(img, self.STAMP, t, self.t_end + 0.1, 540, 1130, sc=1.1, rot=-8, s=2.4)

    def render(self, t):
        c = self.c
        if t < self.points[0][1]:
            col = RED
        elif t >= self.t_chez:
            col = GREEN
        elif t >= self.t_end:
            col = RED
        else:
            col = (60, 60, 70)
        img = stage2(t, col, 0.7)
        if t < self.points[0][1]:
            self.hook(img, t)
        elif t < self.t_end:
            for i in range(3): self.point(img, t, i)
            a = eo(k(t, self.points[0][1] + 0.3, 0.3)) * (1 - eio(k(t, self.t_end - 0.2, 0.2)))
            self.counter(img, t, a)
            if self.FLOCO and t >= self.at('GROS'):
                pop_in(img, self.FLOCO, t, self.at('GROS'), 540, 1000, sc=0.95, rot=-6, s=2.6)
        else:
            self.ending(img, t)
        headline(img, t, self.words, self.breaks, self.acc, y_top=330 if t < self.points[0][1] else 380)
        cta(img, t, self.t_cta, GREEN)
        cues = [self.at('faux'), self.t_look] + [P[1] for P in self.points] + [self.t_end, self.t_chez]
        flashes(img, t, cues, WHITE, 0.16)
        punch_cues = cues + [P[3] for P in self.points] + [self.t_cta]
        return finish(zoom(img, punch(t, punch_cues, 0.03)), t)

    def sfx(self):
        P = self.points
        imp = [self.at('faux'), self.t_end + 0.1] + ([self.at('GROS')] if self.FLOCO else [])
        return light_sfx(self.DUR, impacts=imp, whooshes=[self.t_look] + [p[1] for p in P] + [self.t_chez, self.t_cta],
                         ticks=[p[2] + 0.3 for p in P] + [p[3] + 0.3 for p in P],
                         pops=[self.t_auth, self.t_dest])

    def run(self):
        run(self.c.NAME, self.render, self.sfx, self.c.VO, self.DUR)
