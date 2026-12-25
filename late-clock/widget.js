// A pen-drawn dial whose hours have fallen down. All lettering is single strokes, so each picture stays a handful of Paths.
const FULL = { maxWidth: "infinity", maxHeight: "infinity" };
const GROUND = { light: "#FAF8F3", dark: "#0A1C5C" }, INK = { light: "#0A35B8", dark: "#F6F2E8" };
// Pen strokes in a box 100 high: points of a smooth curve, "!" is a sharp corner, ";" lifts the pen.
const DIGITS = {
  0: "30,0 0,8 0,104 54,104 56,-4 28,0", 1: "8,0 22,100", 2: "5,30 8,-4 60,-8 56,42 6,98! 66,86",
  3: "8,10 50,-14 60,40 22,46! 72,46 64,112 2,98", 4: "28,0 8,60! 62,54;50,14 47,100", 5: "56,2 14,5! 10,44! 64,30 64,112 4,98",
  6: "42,0 4,40 -2,106 56,110 58,50 20,48 9,76", 7: "4,8 54,2! 26,100", 8: "50,16 30,-12 0,6 8,36 54,60 58,104 2,106 6,62 46,40 50,16", 9: "54,22 36,-12 0,4 6,48 42,46 54,16! 42,100",
};
const LETTERS = { // [strokes, advance]
  W: ["0,8 14,98! 32,38! 46,98! 68,2", 74], h: ["8,0 4,100! 12,46 38,42 34,100", 46], o: ["24,52 0,54 0,106 36,106 38,50 20,52", 46],
  c: ["32,58 8,40 -6,106 22,108 38,90", 42], a: ["32,60 4,32 -4,136 32,56! 32,96 44,98", 47], r: ["4,50 6,100! 10,50 34,50", 36],
  e: ["4,80 40,74 14,38 -8,116 38,96", 43], s: ["32,56 6,42 2,72 36,80 28,110 0,98", 44], I: ["7,2 4,100", 15], "'": ["5,0 1,18", 14],
  m: ["4,52 3,100! 20,20 25,100! 42,20 48,100", 58], l: ["2,84 40,0 6,-20 2,110 26,96", 31],
  d: ["32,60 4,32 -4,136 34,56;42,0 34,96", 49], y: ["4,52 2,104 30,104 36,54! 32,152 2,152 8,118 46,92", 47], t: ["15,18 8,108 30,98;0,50 30,46", 34], " ": ["", 26],
};
// The pen: puts one glyph at x, y (points), `em` high, turned by `deg` around its middle.
const pen = (d, glyph, x, y, em, deg, W, H) => {
  const k = em / 100, c = Math.cos(deg * Math.PI / 180), s = Math.sin(deg * Math.PI / 180), r = v => Math.round(v * 500) / 500;
  const at = ([a, b]) => { const u = (a - 30) * k, v = (b - 50) * k; return [r((x + 30 * k + u * c - v * s) / W), r((y + 50 * k + u * s + v * c) / H)]; };
  for (const stroke of glyph.split(";").filter(Boolean)) {
    const p = stroke.split(" ").map(q => ({ sharp: q.endsWith("!"), v: q.replace("!", "").split(",").map(Number) }));
    d.push(["M", ...at(p[0].v)]);
    for (let i = 1; i < p.length; i++) {
      if (i === p.length - 1 || p[i].sharp) { d.push(["L", ...at(p[i].v)]); continue; }
      const n = p[i + 1], end = i + 1 === p.length - 1 || n.sharp;
      d.push(["Q", ...at(p[i].v), ...at(end ? n.v : [(p[i].v[0] + n.v[0]) / 2, (p[i].v[1] + n.v[1]) / 2])]);
      if (end) i++;
    }
  }
};
const HEAP = [[1, 0, .05, -24], [8, .1, 1, 12], [10, .22, .1, 14], [5, .37, .95, -10], [12, .5, .12, -12], [7, .68, 1, 16], [9, .79, 0, 12], [3, .97, .8, -10]];
const PLAN = { // crown: x y w. time: middle x, y, em. up: digits still in place. heap: x y w h em. say: x y em
  small: { crown: [62, 20, 38], time: [81, 57, 36], em: 19, up: [[11, 26, 26, -8], [2, 118, 24, 12]], heap: [21, 107, 112, 20, 15] },
  medium: { crown: [62, 20, 38], time: [81, 57, 36], em: 19, up: [[11, 26, 26, -8], [2, 118, 24, 12]], heap: [21, 107, 112, 20, 15], say: [180, 36, 22.5] },
  large: { crown: [141, 58, 60], time: [171, 115, 52], em: 34, up: [[11, 74, 40, -8], [2, 161, 14, 10], [3, 240, 52, 8], [6, 24, 104, 4], [4, 296, 106, -4]], heap: [28, 278, 272, 34, 26], say: [64, 184, 35] },
  extraLarge: { crown: [131, 84, 80], time: [171, 174, 62], em: 46, up: [[11, 58, 58, -8], [2, 157, 24, 10], [3, 250, 62, 8], [6, 22, 118, 4], [4, 290, 120, -4]], heap: [30, 418, 262, 68, 43], say: [46, 282, 41] },
  extraWide: { crown: [149, 96, 88], time: [193, 204, 74], em: 54, up: [[11, 66, 64, -8], [2, 178, 26, 10], [3, 284, 68, 8], [6, 26, 136, 4], [4, 328, 140, -4]], heap: [412, 226, 270, 60, 42], say: [412, 62, 48] },
};
const clockOf = ctx => { const p = {}; for (const { type, value } of new Intl.DateTimeFormat("en-US", { timeZone: ctx.timeZone, hour: "numeric", minute: "numeric", hourCycle: "h23" }).formatToParts(new Date(ctx.now))) p[type] = +value; return p; };

widget = {
  layout: 2,
  initialState: {},
  refreshMinutes: 15,
  timeline(ctx) { const next = Math.floor(ctx.now / 60000) * 60000; return Array.from({ length: 60 }, (_, i) => ({ at: next + (i + 1) * 60000, state: {} })); },
  extraWide: ctx => widget.render(ctx),
  render(ctx) {
    const f = ctx.family, p = PLAN[f], W = ctx.width, H = ctx.height, { hour, minute } = clockOf(ctx), all = { width: W, height: H };
    const line = lineWidth => ({ stroke: "accent", lineWidth, lineCap: "round", ...all });
    const num = (d, n, x, y, em, deg) => [...String(n)].forEach((c, i) => pen(d, DIGITS[c], x + i * em * .45, y, em, deg, W, H));
    const digits = [], heap = [], say = [], time = [], [hx, hy, hw, hh, he] = p.heap;
    p.up.forEach(([n, x, y, deg]) => num(digits, n, x, y, p.em, deg));
    (p.up.length > 2 ? HEAP.filter(h => h[0] !== 3) : HEAP).forEach(([n, x, y, deg]) => num(heap, n, hx + x * hw, hy + y * hh, he, deg));
    if (p.say) ["Who cares", "I'm already late"].forEach((words, row) => { let x = p.say[0]; for (const c of words) { pen(say, LETTERS[c][0], x, p.say[1] + row * p.say[2] * 1.2, p.say[2], 0, W, H); x += (LETTERS[c][1] + 3) * p.say[2] / 100; } });
    // The time, in the same pen: a "1" is narrow, so each sign brings its own advance.
    const shown = (ctx.units?.hours === 12 ? hour % 12 || 12 : hour) + ":" + String(minute).padStart(2, "0"), [tx, ty, te] = p.time;
    const advance = c => (c === ":" ? 30 : c === "1" ? 44 : 80) * te / 100;
    let x = tx - ([...shown].reduce((sum, c) => sum + advance(c), 0) - te * .2) / 2;
    for (const c of shown) { pen(time, c === ":" ? "6,30 6,31;4,76 4,77" : DIGITS[c], x, ty, te, 0, W, H); x += advance(c); }
    // An own crown: 3 broad points with round tips over a loose band.
    const [cx, cy, cw] = p.crown, at = (a, b) => [(cx + a * cw) / W, (cy + b * cw) / H].map(v => Math.round(v * 1000) / 1000), tip = (a, b) => { const r = .075 * cw / Math.min(W, H), [u, v] = at(a, b); return [["M", u + r * Math.min(W, H) / W, v], ["A", u, v, r, 0, 360], ["Z"]]; };
    const crown = [["M", ...at(.04, .16)], ["Q", ...at(.2, .36), ...at(.3, .36)], ["L", ...at(.5, .08)], ["L", ...at(.7, .36)], ["Q", ...at(.8, .36), ...at(.96, .16)], ["L", ...at(.84, .6)], ["Q", ...at(.5, .66), ...at(.16, .6)], ["Z"],
      ["M", ...at(.17, .67)], ["Q", ...at(.5, .73), ...at(.83, .67)], ["L", ...at(.81, .77)], ["Q", ...at(.5, .83), ...at(.19, .77)], ["Z"], ...tip(.04, .1), ...tip(.5, .02), ...tip(.96, .1)];
    const wide = f === "medium" || f === "extraWide";
    const dated = options => new Intl.DateTimeFormat(ctx.locale, { timeZone: ctx.timeZone, ...options }).format(new Date(ctx.now));
    const word = (s, frameAlign, weight = "bold") => Text(s, { font: 17, weight, lineLimit: 1, ...FULL, frameAlign, padding: { top: 20, bottom: 20, trailing: 20, leading: wide ? p.say[0] : 20 } });
    const date = f === "small" ? null : f === "medium" ? word(dated({ weekday: "short", day: "numeric" }), "bottomLeading") : [word(dated({ weekday: "short" }), "topLeading", "regular"), word(dated({ day: "numeric", month: "short" }), "topTrailing")];
    return ZStack({ fullBleed: true, padding: 0, containerBackground: { linear: [GROUND, GROUND] }, tint: INK, color: INK, design: "rounded", ...FULL },
      Path({ d: digits, ...line(p.em * .1) }),
      Path({ d: heap, ...line(he * .1) }),
      p.say ? Path({ d: say, label: "Who cares, I'm already late", ...line(p.say[2] * .075) }) : null,
      Path({ d: crown, fill: "accent", ...all }),
      Path({ d: time, label: shown, accentable: true, ...line(te * .115) }),
      date);
  },
};
