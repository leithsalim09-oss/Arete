// Works out every answer on the February mock's Maths cards again, by numerical integration, gradients and counting roots,
// without using the answers or the working on the cards. node tools/checks/maths-questions.cjs
const assert = require('node:assert/strict'), fs = require('fs'), path = require('path'), vm = require('vm');
const box = vm.createContext({ CARDS: [], TABLES: {} }), dir = path.join(__dirname, '../../play'); box.window = box;
fs.readdirSync(dir).filter((f) => /^cards-(maths|first)/.test(f)).forEach((f) => vm.runInContext(fs.readFileSync(path.join(dir, f), 'utf8'), box));
const { sin, cos, exp, sqrt, abs, PI, log, E, cbrt } = Math;
const int = (f, a, b, n = 20000) => { const h = (b - a) / n; let s = f(a) + f(b); for (let i = 1; i < n; i++) s += f(a + i * h) * (i % 2 ? 4 : 2); return (s * h) / 3; };
const d = (f, x, h = 1e-5) => (f(x + h) - f(x - h)) / (2 * h);
// every root between a and b, touching ones too
const roots = (f, a = -60, b = 60, n = 120000) => {
  const h = (b - a) / n, at = (i) => a + (i + 0.37) * h, out = [], add = (x) => { if (abs(f(x)) < 1e-6 && !out.some((r) => abs(r - x) < 1e-3)) out.push(+x.toFixed(9)); };
  for (let i = 1; i < n; i++) {
    let l = at(i - 1), r = at(i); const p = f(l), q = f(r);
    if (p * q < 0) { for (let k = 0; k < 60; k++) { const m = (l + r) / 2; if (f(l) * f(m) <= 0) r = m; else l = m; } add((l + r) / 2); }
    else if (i > 1 && abs(p) <= abs(q) && abs(p) <= abs(f(at(i - 2)))) { l = at(i - 2); for (let k = 0; k < 100; k++) { const u = l + (r - l) / 3, v = r - (r - l) / 3; if (abs(f(u)) < abs(f(v))) r = v; else l = u; } add((l + r) / 2); }
  }
  return out.sort((x, y) => x - y);
};
const best = (f, a, b, s = 1) => { for (let k = 0; k < 200; k++) { const u = a + (b - a) / 3, v = b - (b - a) / 3; if (s * f(u) > s * f(v)) b = v; else a = u; } return (a + b) / 2; };
const least = (f, a, b) => best(f, a, b, -1);
// a and b in a·p + b·q = v for the simplest fractions: the form has one answer, so the check is that the card's pair gives v
const form = (v, g) => ({ v, g });
const area = (f, a, b) => int((x) => abs(f(x)), a, b, 60000);
const between = (c, l) => { const r = roots((x) => c(x) - l(x)); return [r[0], r[1], abs(int((x) => c(x) - l(x), r[0], r[1]))]; };
const normal = (f, x) => { const m = -1 / d(f, x); return [m, f(x) - m * x]; };
const stat = (f, a, b) => { const r = roots((x) => d(f, x), a, b, 12000), top = r.find((x) => d((z) => d(f, z, 1e-4), x, 1e-3) < 0); return [...r, f(top)]; };
// the line y = kx + c meets f twice just inside the range and not just outside it
const twice = (f, c, want) => { const n = (k) => roots((x) => f(x) - k * x - c, -4000, 4000, 400000).length; assert.deepEqual([n(want[0] - 0.02), n(want[0] + 0.02), n(want[1] - 0.02), n(want[1] + 0.02)].map((x) => x === 2), [false, true, true, false]); return want; };
const quad = (f) => ({ fx: (x) => abs(f(x)), fa: (x) => f(abs(x)) });

const q1 = quad((x) => x * x - 6 * x + 5), q2 = quad((x) => x * x - 2 * x - 8), q3 = quad((x) => x * x - 4 * x - 5);
const cyl = (r) => 2 * PI * r * r + 2 * PI * r * (250 / (r * r)), open = (x) => x * x + 4 * x * (32000 / (x * x)), pen = (x) => x * (80 - 2 * x);
const V = (r) => (4 / 3) * PI * r ** 3, S = (r) => 4 * PI * r * r, cone = (h) => (PI * h ** 3) / 12;
const WANT = {
  'ma-absf': [[roots((x) => q1.fx(x) - 4).length, roots((x) => q1.fa(x) - 6).length], [roots((x) => q2.fx(x) - 5).length, roots((x) => q2.fa(x) + 8).length], (w) => { assert.equal(roots((x) => q3.fx(x) - w[0]).length, 3); return [w[0], q3.fa(least(q3.fa, 0, 10))]; }],
  'ma-asym': [[3, 4 / (1e9 - 3) + 2, roots((x) => 4 + 2 * (x - 3))[0]], [2, (6e9 + 5) / (2e9 - 4), roots((x) => 6 * x + 5)[0]], [-4, 5 - 10 / 1e9, roots((x) => 5 * (x + 4) - 10)[0]]],
  'ma-modcount': [((f) => [f(least(f, -9, 9)), ...roots((x) => f(x) - 2)])((x) => abs(3 * x - 6) - 4), ((f) => [f(best(f, -9, 9)), ...roots((x) => f(x) - 4)])((x) => 10 - 2 * abs(x - 3)), ((f) => [f(least(f, -9, 9)), ...roots((x) => f(x) - 20)])((x) => 3 * abs(2 * x + 1) + 5)],
  'ma-modmax': [((f) => { const x = best(f, -9, 9); return [x, f(x), f(0)]; })((x) => 12 - abs(2 * x - 5)), ((f) => { const x = least(f, -9, 9); return [x, f(x), roots(f)[1]]; })((x) => 2 * abs(x + 3) - 8), ((f) => { const x = best(f, -9, 9); return [x, f(x), f(0)]; })((x) => 9 - 3 * abs(x - 2))],
  'ma-modulus': [roots((x) => abs(2 * x - 3) - 5 * x + 10), roots((x) => 30 - 6 * x - 5 * abs(x - 2) - 4), roots((x) => abs(x - 4) - 2 * x - 1)],
  'ma-onebranch': [(w) => twice((x) => abs(2 * x - 6), 0, w), (w) => twice((x) => abs(x - 4) + 3, 0, w), (w) => twice((x) => 2 * abs(x - 3) + 1, 4, w)],
  'ma-big-modulus': [((f) => [f(least(f, -9, 9)), ...roots((x) => f(x) - x - 4)])((x) => 2 * abs(x - 3) + 1), ((f) => [f(best(f, -9, 9)), ...roots((x) => f(x) - x + 2)])((x) => 4 - abs(3 * x - 6)), ((f) => [f(least(f, -9, 9)), ...roots((x) => f(x) - 2 * x - 9)])((x) => 3 * abs(x - 2) + 4)],
  'ma-limitation': [((f) => [f(best(f, 0, 60)), roots(f)[1]])((x) => 1.5 + x - 0.02 * x * x), [20000 - 7500, roots((t) => 16000 - 2500 * t)[0]], ((f) => [roots(f)[1] - roots(f)[0], f(2)])((x) => 4.8 - 0.3 * x * x)],
  'ma-flipdx': [[1 / d((y) => 2 * y * y + 5 * y - 3, 1)], [1 / d((y) => (2 * y - 1) ** 3, 2)], [1 / d((y) => y * exp(2 * y), 1)]],
  // rates: grow the shape for a moment and measure it
  'ma-rates': [[d((t) => (4 + 0.2 * t) ** 3, 0)], [d((t) => sqrt((PI * 9 + 12 * t) / PI), 0)], [d((t) => cbrt((V(5) + 50 * t) / (4 / 3 * PI)), 0)]],
  'ma-big-rates': [((r) => [d(r, 0), d((t) => S(r(t)), 0)])((t) => cbrt((V(5) + 20 * t) / (4 / 3 * PI))), [cone(4), d((t) => cbrt((cone(4) + 6 * t) * 12 / PI), 0)], ((x) => [d(x, 0), d((t) => 6 * x(t) ** 2, 0)])((t) => cbrt(125 + 6 * t))],
  'ma-increasing': [roots((x) => d((z) => z ** 3 - 6 * z * z - 15 * z + 4, x), -20, 20), roots((x) => d((z) => 2 * z ** 3 - 3 * z * z - 36 * z + 1, x), -20, 20), roots((x) => d((z) => 5 + 12 * z - z ** 3, x), -20, 20)],
  'ma-normal': [normal((x) => 2 * x * x - 6 * x + 1, 3), normal((x) => 8 * sqrt(x) - x, 4), normal((x) => 12 / x, 2)],
  'ma-big-stationary': [stat((x) => x * x * exp(-2 * x), -3, 3), stat((x) => (x * x - 3) * exp(x), -5, 3), stat((x) => x ** 3 - 3 * x * x - 9 * x + 11, -5, 6)],
  'ma-big-optimise': [((r) => [r, cyl(r)])(least(cyl, 1, 30)), ((x) => [x, open(x)])(least(open, 1, 300)), ((x) => [x, pen(x)])(best(pen, 0, 40))],
  'ma-below': [[area((x) => x * x - 4 * x, 0, 6)], [area((x) => x * (x - 2) * (x - 4), 0, 4)], [area((x) => 3 * x * x - 12, 0, 3)]],
  'ma-big-area': [between((x) => x * x - 2 * x - 3, (x) => x + 1), between((x) => 6 * x - x * x, (x) => 2 * x), between((x) => x * x - 4 * x + 5, (x) => x + 1)],
  'ma-fof': [[int((x) => x / (x * x + 1), 0, 2) / log(5)], [int((x) => 6 * x / (2 * x * x + 1), 0, 1) / log(3)], [int((x) => cos(x) / (1 + 2 * sin(x)), 0, PI / 2) / log(3)]],
  'ma-revchain': [[int((x) => x * (x * x + 1) ** 3, 0, 1)], [int((x) => cos(x) * sin(x) ** 3, 0, PI / 2)], [int((x) => x / sqrt(x * x + 9), 0, 4)]],
  'ma-substitution': [[int((x) => x / sqrt(2 * x + 1), 0, 4)], [int((x) => x * sqrt(x - 1), 2, 5)], [int((x) => x * sqrt(1 + x), 0, 3)]],
  'ma-subback': [form(int((x) => 1 / (1 + sqrt(x)), 1, 4), (a, b) => a - 2 * log(b)), form(int((x) => 1 / (x + sqrt(x)), 4, 25), (a, b) => a * log(b)), form(int((x) => x / (x + 1), 0, 3), (a, b) => a - log(b))],
  'ma-big-substitution': [form(int((x) => sqrt(4 - x * x), 0, 1), (a, b) => a * PI + b * sqrt(3)), form(int((x) => x * x / sqrt(9 - x * x), 0, 1.5), (a, b) => a * PI + b * sqrt(3)), form(int((x) => sqrt(16 - x * x), 0, 2), (a, b) => a * PI + b * sqrt(3))],
  'ma-lnparts': [form(int(log, 1, 2), (a, b) => a * log(2) + b), form(int(log, 1, 3), (a, b) => a * log(3) + b), form(int((x) => x ** 3 * log(x), 1, 2), (a, b) => a * log(2) + b)],
  'ma-whichu': [form(int((x) => x * exp(2 * x), 0, 1), (a, b) => a * E * E + b), form(int((x) => x * x * exp(x), 0, 1), (a, b) => a * E + b), form(int((x) => x * x * sin(x), 0, PI), (a, b) => a * PI * PI + b)],
  'ma-big-parts': [form(int((x) => x * x * log(x), 1, E), (a, b) => (a * E ** 3 + b) / 9), form(int((x) => x * cos(2 * x), 0, PI / 4), (a, b) => PI / a + b), form(int((x) => x * exp(-x), 0, 2), (a, b) => a + b * exp(-2))]
};
// ---------- the rest of the February mock ----------
const D = PI / 180, Sin = (x) => sin(x * D), Cos = (x) => cos(x * D), Tan = (x) => Math.tan(x * D), tan = Math.tan;
const ends = (l) => [l[0], l[l.length - 1]], one = (f, a, b) => { const r = roots(f, a, b); assert.equal(r.length, 1, 'one root, got ' + r); return r[0]; };
// solutions in degrees, 0 ≤ x < to, ends included at 0
const turns = (f, to = 360, from = 0) => { const r = roots(f, from - 0.05, to + 0.05, 200000).filter((x) => x > from - 1e-6 && x < to - 1e-6); return r.map((x) => +x.toFixed(6)); };
const slope = (F, x, y) => -d((u) => F(u, y), x) / d((v) => F(x, v), y), across = (m, x, y) => y + x / m; // where the normal meets the y-axis
const par = (x, y, t) => d(y, t) / d(x, t), under = (x, y, a, b) => int((t) => y(t) * d(x, t), a, b, 4000);
const trap = (f, a, b, n) => { let s = 0; for (let i = 0; i < n; i++) s += (f(a + (i * (b - a)) / n) + f(a + ((i + 1) * (b - a)) / n)) / 2; return (s * (b - a)) / n; };
const range = (f, a, b) => { let l = Infinity, h = -Infinity; for (let i = 0; i <= 200000; i++) { const v = f(a + ((b - a) * i) / 200000); l = Math.min(l, v); h = Math.max(h, v); } return [l, h]; };
const curve = (f) => { const c = f(0); return [(f(1) - f(-1)) / 2, c]; }; // b and c of x² + bx + c
const sum = (u, a, b) => { let s = 0; for (let n = a; n <= b; n++) s += u(n); return s; }, first = (ok, n = 1) => { while (!ok(n)) n++; return n; };
const coef = (f, k) => { const h = 0.01, F = (z) => f(z); return k === 0 ? F(0) : k === 1 ? (8 * (F(h) - F(-h)) - (F(2 * h) - F(-2 * h))) / (12 * h) : (16 * (F(h) + F(-h)) - (F(2 * h) + F(-2 * h)) - 30 * F(0)) / (24 * h * h); };
const all = (...t) => (w) => { t.forEach((f) => assert.ok(f(...w), 'does not fit: ' + w + ' ' + f)); return w; }; // the answers are put back into the question
const same = (f, g) => [0.13, 0.7, 1.9, 2.6, 4.1].every((x) => abs(f(x) - g(x)) < 1e-6);
const edge = (f, a, b) => { const l = (x) => Number.isFinite(f(x)); let p = a, q = b; assert.notEqual(l(p), l(q)); for (let k = 0; k < 80; k++) { const m = (p + q) / 2; if (l(m) === l(p)) p = m; else q = m; } return (p + q) / 2; };
const seg = (r, t) => [int((x) => 2 * sqrt(r * r - x * x), r * cos(t / 2), r - 1e-13, 200000), r * t + Math.hypot(r * cos(t) - r, r * sin(t))];
const hyp = Math.hypot, F1 = (x) => (3 * x + 2) / (x - 1), F2 = (x) => (4 * x - 1) / (x - 2), F3 = (x) => (2 * x + 5) / (x + 1);
const fn = (f, y, a, x0) => [f(1e9), one((x) => f(x) - y, a, 60), f(f(x0))];
const it = (g, x, n) => { const o = []; for (let i = 0; i < n; i++) o.push((x = g(x))); return o; }, r2 = (x) => Math.round(x * 100) / 100, r3 = (x) => Math.round(x * 1000) / 1000;
const inv = (f, y, a = -60, b = 60) => one((x) => f(x) - y, a, b), tri = (A, a, b) => { const h = b * Sin(A); return a >= b ? 1 : a > h ? 2 : a === h ? 1 : 0; };
const minmax = (f, s) => { const r = range(f, 0, 2 * PI); return [s > 0 ? r[1] : r[0]]; };
Object.assign(WANT, {
  'ma-fracpower': [all((a, b) => [2, 3, 5].every((x) => abs(3 * x ** a - 2 * x ** b - (3 * x - 2) / sqrt(x)) < 1e-9)), all((a, b, c) => [2, 3, 5].every((x) => abs(x ** a + 2 * x ** b + x ** c - (x + 1) ** 2 / x ** 3) < 1e-9)), all((a, b) => abs(3 ** a - 9 * sqrt(3)) < 1e-9 && abs(3 ** b - 1 / (3 * sqrt(3))) < 1e-9)],
  'ma-disc': [roots((k) => k * k - 36), [one((k) => 16 - 4 * k, -50, 50), 0], roots((k) => (k - 1) ** 2 - 16)],
  'ma-inout': [roots((x) => x * x - 3 * x - 10), roots((x) => 2 * x * x + 5 * x - 12), roots((x) => x * x - 5 * x)],
  'ma-factorhalf': [[inv((k) => 2 / 8 + 1 / 4 + k / 2 + 6, 0)], [inv((k) => 24 / 27 + 4 / 9 + (2 * k) / 3 - 4, 0)], [inv((k) => 4 * -3.375 + k * 2.25 + 13.5 - 9, 0)]],
  'ma-pfform': [all((a, b) => same((x) => a / (x + 1) + b / (x - 2), (x) => (5 * x - 1) / (x + 1) / (x - 2))), all((a, b, c) => same((x) => a / (x + 1) + b / (x - 2) + c / (x - 2) ** 2, (x) => (3 * x * x - 3 * x + 3) / (x + 1) / (x - 2) ** 2)), all((a, b) => same((x) => a / (2 * x - 1) + b / (x + 3), (x) => (8 * x + 3) / (2 * x - 1) / (x + 3)))],
  'ma-inverse': [((f) => [inv(f, 11, 3), range(f, 3, 50)[0]])((x) => (x - 3) ** 2 + 2), ((f) => [inv(f, 7, 1), range(f, 1, 50)[0]])((x) => sqrt(x - 1) + 4), ((f) => [inv(f, 4, -1), range(f, -1, 50)[0]])((x) => (x + 1) ** 2 - 5)],
  'ma-rangedom': [range((x) => x * x - 4 * x, 0, 5), range((x) => (x - 4) ** 2 + 5, 1, 6), range((x) => 7 + 2 * x - x * x, 0, 4)],
  'ma-square': [roots((x) => sqrt(x + 6) - x, -5.99, 40), roots((x) => sqrt(5 - x) - x - 1, -40, 4.99), roots((x) => sqrt(2 * x + 3) + x, -1.499, 40)],
  'ma-big-functions': [fn(F1, 8, 1.01, 2), fn(F2, 11, 2.01, 3), fn(F3, 5, -0.99, 0)],
  'ma-shiftin': [curve((x) => ((u) => u * u - 4 * u + 7)(x - 3) - 2), curve((x) => ((u) => u * u - 2 * u)(x + 1) + 4), curve((x) => ((u) => u * u + 6 * u + 1)(x - 2))],
  'ma-big-circle': [[one((y) => 25 + y * y - 50 + 4 * y + 13, 0, 20) + 2, range((t) => hyp(5 + 4 * cos(t), -2 + 4 * sin(t)), 0, 2 * PI)[1]], roots((k) => abs(2 * 3 - 1 + k) / sqrt(5) - sqrt(20)), [hyp(3, 4), -3 / 4]],
  'ma-big-circles': [[hyp(12, 5) - sqrt(20 + 1 + 4), hyp(12, 5) + sqrt(25)], [8, sqrt((16 - 4) ** 2 + (8 - 3) ** 2 - 25)], [hyp(6, 8) / 2, 0.5 * 6 * sqrt(36 + 64 - 36)]],
  'ma-paramarea': [[under((t) => t * t + 1, (t) => 3 * t, 0, 2)], [int((x) => ((x - 1) / 2) ** 2, 1, 7)], [int((x) => 1 / cbrt(x), 1, 8)]],
  'ma-big-parametric': [[par((t) => t ** 3, (t) => 6 - 2 * t, 1), under((t) => t ** 3, (t) => 6 - 2 * t, 0, 3)], [par((t) => t * t + 2, (t) => 1 / t, 2), int((x) => 1 / sqrt(x - 2), 3, 11)], [par((t) => t * t, (t) => 4 * t - t * t, 1), int((x) => 4 * sqrt(x) - x, 0, 16, 2000000)]],
  'ma-binapprox': [[one((x) => 4 + x - 4.2, -3, 3), sqrt(4.2)], [one((x) => 1 - 2 * x - 0.96, -3, 3), sqrt(0.96)], [one((x) => 8 + 3 * x - 8.6, -3, 3), cbrt(8.6)]],
  'ma-big-binomial': [((f) => [coef(f, 1), coef(f, 2), -edge(f, -3, 0)])((x) => sqrt(4 + 3 * x)), ((f) => [coef(f, 1), coef(f, 2), -edge(f, -3, 0)])((x) => sqrt(1 + 4 * x)), ((f) => [coef(f, 1), coef(f, 2), 2])((x) => 1 / (2 + x) ** 2)],
  'ma-snun': [((S) => [S(10) - S(9), S(3) - 2 * S(2) + S(1)])((n) => n * n + 3 * n), ((S) => [S(10) - S(9), S(3) - 2 * S(2) + S(1)])((n) => 2 * n * n - n), ((S) => [S(10) - S(9), S(3) - 2 * S(2) + S(1)])((n) => 40 * n - n * n)],
  'ma-big-series': [((u) => { const n = first((k) => sum(u, 1, k) >= 6900); assert.equal(sum(u, 1, n), 6900); return [n, u(n)]; })((n) => 600 - 20 * (n - 1)), all((a, k) => a + 3 * k === 14 && sum((n) => a + (n - 1) * k, 1, 10) === 185), ((u) => { const n = first((k) => sum(u, 1, k) >= 1350); assert.equal(sum(u, 1, n), 1350); return [n, u(n)]; })((n) => 20 + 5 * (n - 1))],
  'ma-suminf': [[-0.5, 0.5, sum((n) => 5 * 0.5 ** n, 0, 200)], [...roots((x) => abs(x - 3) - 1), sum((n) => 6 * 0.25 ** n, 0, 200)], [...roots((x) => abs((1 - x) / 2) - 1), sum((n) => 9 * 0.5 ** n, 0, 200)]],
  'ma-big-geometric': [[sum((n) => 200 * 0.9 ** n, 0, 2000), first((n) => sum((i) => 200 * 0.9 ** i, 0, n - 1) > 1900)], ((k) => [k, sum((n) => (k + 10) * (k / (k + 10)) ** n, 0, 400)])(one((k) => k * k - (k + 10) * (2 * k - 21), 0.1, 60)), all((r, a) => abs(a * r - 12) < 1e-9 && abs(sum((n) => a * r ** n, 0, 400) - 48) < 1e-9)],
  'ma-segment': [seg(6, 1.2), seg(10, 0.8), seg(5, 2)],
  'ma-exact': [[sin((5 * PI) / 6), cos((2 * PI) / 3), tan((3 * PI) / 4)], [Sin(60) ** 2 + Cos(60), 2 * Sin(45) * Cos(45), Tan(30) ** 2], [cos((5 * PI) / 3), sin((7 * PI) / 6), tan((5 * PI) / 4)]],
  'ma-arcdomain': [((f) => [edge(f, -9, 0), edge(f, 0, 9)])((x) => Math.asin(2 * x)), ((f) => [edge(f, -9, 3), edge(f, 3, 9)])((x) => Math.acos(x - 3)), ((f) => [edge(f, -9, 0), edge(f, 0, 9)])((x) => Math.asin((x + 1) / 3))],
  'ma-doublespot': [((A) => [sin(2 * A), cos(2 * A)])(Math.asin(3 / 5)), ((A) => [sin(2 * A), cos(2 * A)])(Math.acos(5 / 13)), ((A) => [sin(2 * A), cos(2 * A)])(PI - Math.asin(1 / 3))],
  'ma-angledouble': [all((a, b, k) => same((x) => a + b * cos(k * x), (x) => 6 * cos(3 * x) ** 2)), all((a, b, k) => same((x) => a + b * cos(k * x), (x) => 4 * sin(5 * x) ** 2)), all((a, b, k) => same((x) => a + b * cos(k * x), (x) => 10 * sin(x / 2) ** 2))],
  'ma-tanalpha': [((f) => { const x = best(f, 0, 90); return [f(x), 90 - x]; })((x) => 3 * Sin(x) + 4 * Cos(x)), ((f) => { const x = best(f, 0, 90); return [f(x), x]; })((x) => 3 * Sin(x) + 4 * Cos(x)), ((f) => { const x = best(f, -90, 0); return [f(x), -x]; })((x) => 2 * Cos(x) - 5 * Sin(x))],
  'ma-big-harmonic': [((f) => { const t = best(f, 6, 12); return [f(t) - 20, f(t), t]; })((t) => 20 + 5 * Cos(30 * t) - 12 * Sin(30 * t)), ((f) => { const x = best(f, 0, 90); return [f(x), 90 - x, range((u) => 34 / (20 + f(u)), 0, 360)[1]]; })((x) => 8 * Sin(x) + 15 * Cos(x)), ((f) => { const t = best(f, 0, 6); return [f(t) - 12, f(t), t]; })((t) => 12 + 3 * Sin(15 * t) + 4 * Cos(15 * t))],
  'ma-divide': [((r) => [r.length, r[r.length - 1]])(turns((x) => 2 * Sin(x) * Cos(x) - Sin(x))), ((r) => [r.length, r[r.length - 1]])(turns((x) => Sin(x) * Cos(x) - Cos(x))), ((r) => [r.length, r[r.length - 1]])(turns((x) => 3 * Sin(x) ** 2 - Sin(x)))],
  'ma-negcalc': [turns((x) => Sin(x) + 0.342), turns((x) => (abs(Cos(x)) < 1e-3 ? 9 : Tan(x) + 2)), turns((x) => Sin(2 * x + 30) + 0.342, 180)],
  'ma-big-trig': [turns((x) => 3 * Cos(2 * x) + 7 * Sin(x)), turns((x) => Cos(2 * x) - 5 * Cos(x) - 2), ends(turns((x) => Sin(2 * x) - Cos(x), 179.9, 0.1))],
  'ma-lngraph': [((f) => [edge(f, -9, 9), inv(f, 0, 2.51, 9)])((x) => log(2 * x - 5)), ((f) => [edge(f, -9, 9), inv(f, 0, -3.99, 9)])((x) => log(x + 4)), ((f) => [edge(f, -9, 9), inv(f, 0, -9, 5.99)])((x) => log(6 - x))],
  'ma-logspot': [roots((x) => (2 * log(x) - log(4)) / log(3) - 2, 0.01, 60), roots((x) => log(x) + log(3) - log(x + 8), 0.01, 60), roots((x) => Math.log2(x + 6) - Math.log2(x) - 2, 0.01, 60)],
  'ma-logreject': [roots((x) => Math.log10(x) + Math.log10(x - 3) - 1, 3.01, 60), roots((x) => 2 * log(x) - log(x + 6), 0.01, 60), roots((x) => Math.log2(x + 1) + Math.log2(x - 1) - 3, 1.01, 60)],
  'ma-hidden': [roots((x) => exp(2 * x) - 5 * exp(x) + 6, -9, 4), roots((x) => 2 ** (2 * x + 1) - 9 * 2 ** x + 4, -9, 5), roots((x) => exp(x) + 12 * exp(-x) - 7, -4, 4)],
  'ma-big-logs': [roots((x) => (log(x - 1) + log(x + 5)) / log(3) - 3, 1.01, 60), roots((x) => 3 ** (2 * x + 1) - 10 * 3 ** x + 3, -5, 4), roots((x) => 5 ** x - 2 ** (x + 3), -3, 6)],
  'ma-fullmodel': [[one((k) => 250 * exp(10 * k) - 500, -1, 1), 1000], [one((b) => 20000 * b * b - 14450, 0.1, 2), 20000 * 0.85 ** 5], ((k) => [k, 80 * exp(12 * k)])(one((k) => 80 * exp(5 * k) - 60, -1, 1))],
  'ma-big-model': [((k) => [k, -d((t) => 14000 * exp(-k * t) + 1500, 2)])(one((k) => 14000 * exp(-2 * k) + 1500 - 9000, 0, 5)), [5 + 2, one((t) => 5 + 2 * exp(0.1 * t) - 11 * exp(0.05 * t), 0, 60)], ((k) => [k, -d((t) => 20 + 60 * exp(-k * t), 10)])(one((k) => 20 + 60 * exp(-10 * k) - 50, 0, 2))],
  'ma-big-loggraph': [[10 ** 3.2, 10 ** 0.05], [10 ** 0.6, (3.6 - 0.6) / 2], [10 ** 2.5, 10 ** -0.02]],
  'ma-convex': [roots((x) => (((f) => f(x + 0.01) + f(x - 0.01) - 2 * f(x))((z) => z ** 3 - 6 * z * z + 5)) * 1e4, -9, 9).map((x) => +x.toFixed(3)), roots((x) => (((f) => f(x + 1e-3) + f(x - 1e-3) - 2 * f(x))((z) => z ** 4 - 6 * z * z)) * 1e6, -9, 9).map((x) => +x.toFixed(3)), ((f) => { const x = +one((u) => (f(u + 0.01) + f(u - 0.01) - 2 * f(u)) * 1e4, -9, 9).toFixed(3); return [x, f(x)]; })((z) => 6 * z * z - z ** 3)],
  'ma-dcos': [[d((x) => 3 * cos(2 * x), PI / 4)], [d((x) => 4 * sin(x / 2), (2 * PI) / 3)], [d((x) => 5 * x + 6 * cos(x / 3), PI / 2)]],
  'ma-dyn': [[slope((x, y) => y * y + 3 * y - 5 * x + 1, 1, 1)], [slope((x, y) => x * x + y ** 3 - 12, 2, 2)], [slope((x, y) => exp(2 * y) - x * x + 3, 2, 0)]],
  'ma-dxy': [[slope((x, y) => x * x + 3 * x * y, 1, 2)], [slope((x, y) => x * y * y, 3, 2)], [slope((x, y) => x * x * y + y, 2, 2)]],
  'ma-rhszero': [[slope((x, y) => x * x + 2 * y * y, 4, 1)], [slope((x, y) => y ** 3 + 3 * x * y, 1, 2)], [one((x) => slope((u, v) => u * u + 4 * v * v, x, sqrt((20 - x * x) / 4)) + 0.25, 0.1, 4.4)]],
  'ma-big-implicit': [((m) => [m, across(m, 1, 2)])(slope((x, y) => x * x + x * y + y * y, 1, 2)), ((m) => [m, across(m, 2, -1)])(slope((x, y) => x * x - 2 * x * y + 4 * y * y, 2, -1)), ((m) => [m, across(m, 2, 4)])(slope((x, y) => x ** 3 + y ** 3 - 9 * x * y, 2, 4))],
  'ma-intln': [[int((x) => 1 / (2 * x + 1), 0, 4) / log(3)], [int((x) => 6 / (3 * x - 2), 1, 2) / log(2)], [int((x) => 5 / (4 * x), 1, 5) / log(5)]],
  'ma-rewrite': [[int((x) => sin(x) ** 2, 0, PI / 2) / PI], form(int((x) => tan(x) ** 2, 0, PI / 4), (a, b) => a + b * PI), [int((x) => sin(2 * x) * cos(2 * x), 0, PI / 4)]],
  'ma-big-fractions': [((f) => (w) => { assert.ok(same((x) => w[0] / (1 - x) + w[1] / (1 + 2 * x), f)); return [w[0], w[1], int(f, 0, 0.5), coef(f, 2)]; })((x) => (7 + 2 * x) / (1 - x) / (1 + 2 * x)), ((f) => (w) => { assert.ok(same((x) => w[0] / (1 + x) + w[1] / (1 + 2 * x), f)); return [w[0], w[1], int(f, 0, 1), coef(f, 2)]; })((x) => (4 + 5 * x) / (1 + x) / (1 + 2 * x)), ((f) => (w) => { assert.ok(same((x) => w[0] / (1 - x) + w[1] / (3 + x), f)); return [w[0], w[1], int(f, 0, 0.5), coef(f, 2)]; })((x) => 4 / (1 - x) / (3 + x))],
  'ma-lastline': [[9 - 20], [64 - 64], [range((x) => x * x + 6 * x + 11, -9, 9)[0]]],
  'ma-signfail': [[1 / (4 - 5), one((x) => 2 * x - 5, 0, 9)], [(6 - 1) * (3 - 2), roots((x) => (2 * x - 1) * (x - 2), 0, 3).length], [one((x) => cos(x), 1.5, 1.6), roots(tan, 1.5, 1.57).length + roots(tan, 1.572, 1.6).length]],
  'ma-root': [((f) => [f(2), f(3)])((x) => x ** 3 - 3 * x - 5), ((f) => [f(2), f(3)])((x) => x ** 3 + 2 * x - 20), ((f) => [f(0), f(1)])((x) => x - cos(x))],
  'ma-bounds': [all((a, b) => ((x) => r3(x) === 2.279 && a < x && x < b && abs(b - a - 0.001) < 1e-9 && abs((a + b) / 2 - 2.279) < 1e-9)(one((x) => x ** 3 - 3 * x - 5, 0, 5))), all((a, b) => ((x) => r2(x) === 1.32 && a < x && x < b && abs((a + b) / 2 - 1.32) < 1e-9 && abs(b - a - 0.01) < 1e-9)(one((x) => x ** 3 - x - 1, 0, 5))), all((a, b) => ((x) => r3(x) === 0.739 && a < x && x < b && abs((a + b) / 2 - 0.739) < 1e-9 && abs(b - a - 0.001) < 1e-9)(one((x) => x - cos(x), 0, 5)))],
  'ma-web': [it((x) => sqrt(2 * x + 3), 1, 2), it((x) => 1 + 2 / x, 1, 2), it((x) => (x ** 3 + 1) / 4, 0.5, 2)],
  'ma-big-numerical': [[it((x) => cbrt(3 * x + 5), 2, 1)[0], r2(one((x) => x ** 3 - 3 * x - 5, 0, 5))], [it((x) => sqrt(4 + 1 / x), 2, 1)[0], r2(one((x) => x ** 3 - 4 * x - 1, 1, 5))], [it((x) => sqrt(10 - 2 * x), 2, 1)[0], r2(one((x) => x * x + 2 * x - 10, 0, 5))]],
  'ma-trapezium': [[2 / 4, trap((x) => sqrt(1 + x * x), 0, 2, 4)], [3 / 6, trap((x) => 2 ** x, 0, 3, 6)], [2 / 4, trap((x) => 10 / (x + 1), 1, 3, 4)]],
  'ma-big-trapezium': [((T) => [T(0, 1), T(3, 1), T(0, 2)])((a, b) => trap((x) => a + b * sqrt(1 + x ** 3), 0, 2, 4)), ((T) => [T(0, 1), T(0, 8), T(-1, 1)])((a, b) => trap((x) => a + b * 2 ** x, 0, 2, 4)), ((f) => [trap(f, 0, 1, 4), trap((x) => 5 + f(x), 0, 1, 4), trap(f, -1, 1, 8)])((x) => exp(x * x))],
  'ma-unit': [all((a, b) => abs(hyp(a, b) - 15) < 1e-9 && a / 3 === b / 4 && a > 0), all((a, b) => abs(hyp(a, b) - 26) < 1e-9 && a / -5 === b / 12 && b > 0), all((a, b, c) => abs(hyp(a, b, c) - 12) < 1e-9 && a / 2 === -b && c === a && a > 0)],
  'ma-parallel': [all((p) => 2 * -9 === p * 6), all((p) => 4 * 5 === p * -2 && -6 * -2 === 4 * 3), all((p) => (p + 1) * 3 === 12)],
  'ma-big-vectors': [[1 + 5 - 4, 2 + 3 - 0, -1 + 2 - 3], all((x, y, z) => abs(2 * hyp(x - 2, y + 1, z - 4) - hyp(x - 8, y - 2, z - 1)) < 1e-9 && abs(hyp(x - 2, y + 1, z - 4) + hyp(x - 8, y - 2, z - 1) - hyp(6, 3, 3)) < 1e-9), [3 + 7, 1 + 5, 5 - 1]],
  // ---------- the cards that were already questions ----------
  'ma-greatest': [minmax((x) => 20 / (7 - 3 * sin(x)), 1), minmax((x) => 18 / (4 + 2 * cos(x)), -1), minmax((x) => (5 * sin(x) - 2) ** 2, 1), minmax((x) => (3 * cos(x) + 1) ** 2, -1)],
  'ma-cos2a': [[cos(2 * Math.acos(3 / 5))], [cos(2 * Math.asin(1 / 4))], [cos(2 * Math.asin(4 / 5))]],
  'ma-second': [turns((x) => Sin(x) + 0.6), turns((x) => (abs(Cos(x)) < 1e-3 ? 9 : Tan(x) + 2)), turns((x) => Sin(x) + 0.25)],
  'ma-range': [[turns((x) => Sin(2 * x) - 0.4).length], [turns((x) => Cos(3 * x) - 0.7).length], [turns((x) => Sin(2 * x) - 1.5 * Cos(2 * x)).length], [turns((x) => Sin(x) ** 2 - 0.25).length]],
  'ma-flip': [[first((n) => 0.9 ** n < 0.2)], [first((n) => 0.85 ** n < 0.1)], [first((n) => 200 * 0.7 ** n < 5)], [first((n) => 1 - 0.6 ** n > 0.99)]],
  'ma-invpoint': [[inv((x) => x ** 3 + x, 10)], [inv((x) => 2 * x ** 3 + 5, -11)], roots((x) => sqrt(x + 6) - x, -5.99, 60), roots((x) => (x > 0 ? x * x - 12 - x : 1), 0.01, 60)],
  'ma-oneone': [[least((x) => x * x - 6 * x, -20, 20)], [least((x) => x * x + 5 * x, -20, 20)], [least((x) => (x + 2) ** 2 + 1, -20, 20)]],
  'ma-scalein': [[one((x) => 2 * x + 4 - 6), 4], [one((x) => x - 1 - 6), 2 * 4], [one((x) => 3 * x - 6), 5 - 4]],
  'ma-circle': [all((a, b, r) => [0, 1, 2, 3].every((t) => abs(((x, y) => x * x + y * y - 6 * x + 8 * y)(a + r * cos(t), b + r * sin(t))) < 1e-9)), all((a, b, r) => [0, 1, 2, 3].every((t) => abs(((x, y) => x * x + y * y + 10 * x - 4 * y + 13)(a + r * cos(t), b + r * sin(t))) < 1e-9)), all((a, b, r) => [0, 1, 2, 3].every((t) => abs(((x, y) => x * x + y * y - 14 * y + 24)(a + r * cos(t), b + r * sin(t))) < 1e-9))],
  'ma-semicircle': [[sqrt(hyp(6, 8) ** 2 - 36)], [hyp(8, 6) / 2], [(5 * sqrt(169 - 25)) / 2]],
  'ma-chord': [[2 * sqrt(169 - 25)], [sqrt(100 - 64)], [hyp(4, 3)], [2 * 4 - 1]],
  'ma-tangentrad': [[sqrt(169 - 25)], [sqrt(100 - 36)], [50 / hyp(3, 4)]],
  'ma-furthest': [[range((t) => hyp(3 + 2 * cos(t), 4 + 2 * sin(t)), 0, 2 * PI)[1]], [2 + 13 + 3], [12 - 4 - 5]],
  'ma-binfactor': [[1 / 25], [16 ** 0.75], [6 / sqrt(9)]],
  'ma-binvalid': [[Math.min(1 / 2, 1)], [Math.min(1 / 4, 1)], [Math.min(2, 3)]],
  'ma-ratioeq': [all((x) => x * 9 === 36), all((x) => x * x === 36 && x > 0), all((x) => 20 * x === 100)],
  'ma-roundup': [[first((n) => 20 * 1.5 ** (n - 1) > 1000)], [first((n) => 30000 * 1.04 ** (n - 1) > 40000)], [2020 + Math.floor(one((t) => 500 * 1.1 ** t - 1000, 0, 30))]],
  'ma-dax': [[d((x) => 2 ** x, 3)], [d((x) => 10 ** x, 0)], [d((x) => 3 * 0.5 ** x, 1)]],
  'ma-vertical': [roots((t) => d((z) => z * z - 4 * z, t), -9, 9), roots((t) => d((z) => z * z - 6 * z, t), -9, 9), roots((t) => d((z) => z - 4 * sqrt(z), t), 0.1, 30)],
  'ma-intsin': [[int((x) => sin(2 * x), 0, PI / 4)], [int((x) => sin(x / 2), 0, PI)], [int((x) => sin(3 * x), 0, PI / 6)]],
  'ma-intangle': [all((k) => abs(int((x) => (1 - cos(4 * x)) / 2, 0, 1) - (0.5 - k * sin(4))) < 1e-7), all((k) => abs(int((x) => 3 * (1 + cos(2 * x)), 0, 1) - (3 + k * sin(2))) < 1e-7), all((k) => abs(int((x) => 2 * (1 + cos(10 * x)), 0, 1) - (2 + k * sin(10))) < 1e-7)],
  'ma-intexp': [[int((x) => exp(-x), 0, log(2))], [int((x) => exp(2 * x), 0, log(3))], [int((x) => exp(-x / 2), 0, log(4))]],
  'ma-intlnminus': [[int((x) => 1 / (5 - 2 * x), 0, 2) / log(5)], [int((x) => 6 / (4 - 3 * x), 0, 1) / log(4)], [int((x) => 3 / (3 - x), 1, 2) / log(2)]],
  'ma-limitsum': [[int((x) => 3 * x * x, 0, 2)], [int((x) => 1 / sqrt(x), 1, 4)], [int((x) => 4 * x, 1, 3)]],
  'ma-obtuse': [[tri(30, 6, 10)], [tri(30, 12, 10)], [tri(30, 4, 10)]],
  'ma-period': [[best((t) => 5 + 3 * sin((PI * t) / 6), 0, 6)], [best((t) => 12 - 10 * cos((PI * t) / 15), 0, 30)], [(2 * PI) / 12.5]],
  'ma-nosol': [[turns((x) => (Sin(x) - 2) * (2 * Sin(x) - 1)).length], [turns((x) => (Sin(x) - 4 * Cos(x)) * (Sin(x) + Cos(x))).length], [turns((x) => (3 * Cos(x) - 1) * (Cos(x) + 1)).length]],
  'ma-pyth2': [[tan(Math.acos(1 / 3)) ** 2], [1 / sin(Math.atan(1 / 2)) ** 2], [1 / cos(Math.atan(1 / 2)) ** 2]],
  'ma-sincos': [minmax((x) => sin(x) * cos(x), 1), minmax((x) => 6 * sin(x) * cos(x), 1), [sin(2 * Math.asin(3 / 5))]],
  'ma-power': [all((p, q) => same((x) => p + q * cos(2 * x), (x) => 3 + 4 * sin(x) ** 2)), all((p, q) => same((x) => p + q * cos(2 * x), (x) => 6 * cos(x) ** 2 - 1)), all((p, q) => same((x) => p + q * cos(2 * x), (x) => 5 * sin(x) ** 2 + cos(x) ** 2))],
  'ma-rform': [((f) => { const x = best(f, 0, 90); return [f(x), 90 - x]; })((x) => sqrt(3) * Sin(x) + Cos(x)), ((f) => { const x = best(f, -90, 0); return [f(x), -x]; })((x) => Cos(x) - sqrt(3) * Sin(x)), ((f) => { const x = best(f, 0, 90); return [f(x), x]; })((x) => 7 * Cos(x) + 24 * Sin(x))],
  'ma-rwhere': [[best((x) => 17 * Cos(x + 28.1), 200, 360)], [best((x) => 20 / (9 + 4 * Cos(x - 40)), 100, 340)], [best((x) => 6 - 2 * Sin(x + 30), 100, 360)]],
  'ma-radmode': [[one((x) => cos(2 * x) - 0.3, 0, PI / 2)], [one((x) => sin(x) - 3 * cos(x), 0, PI / 2)], [one((x) => sin(x) - 0.6, PI / 2, PI)]],
  'ma-expgraph': [all((a, b) => a + b * exp(-50) - 6 < 1e-9 && a + b === 2), all((a, b) => a === -3 && a + b === 4), all((a, b) => a === 10 && a + b === 25)],
  'ma-expneg': [[roots((x) => (exp(x) - 2) * (exp(x) + 5), -9, 9).length], [roots((x) => (exp(x) - 1) * (exp(x) - 4), -9, 9).length], [roots((x) => 3 * exp(x) + 1, -9, 9).length], [roots((x) => exp(2 * x) - 9, -9, 9).length]],
  'ma-logaxes': [((f) => [f(1) - f(0), f(0)])((X) => Math.log10(5 * (10 ** X) ** 3)), ((f) => [f(1) - f(0), f(0)])((x) => Math.log10(20 * 10 ** (0.4 * x))), ((f) => [f(1) - f(0), f(0)])((X) => Math.log10(100 * (10 ** X) ** -2))],
  'ma-logread': [((f) => [f(0), f(1) / f(0)])((t) => 10 ** (3 - 0.021 * t)), ((f) => [f(0), f(1) / f(0)])((t) => 10 ** (2 + 0.3 * t)), ((f) => [f(1), Math.log10(f(10) / f(1))])((x) => 10 ** (1 + 2.4 * Math.log10(x)))],
  'ma-propmodel': [[d((t) => 200 * exp(0.03 * t), one((t) => 200 * exp(0.03 * t) - 500, 0, 60))], [d((t) => 80 * exp(0.5 * t), one((t) => 80 * exp(0.5 * t) - 240, 0, 9))], [d((t) => 60 * exp(-0.2 * t), one((t) => 60 * exp(-0.2 * t) - 10, 0, 30))]],
  'ma-longrun': [[(800 * exp(60)) / (5 + 4 * exp(60))], [(600 * exp(60)) / (2 + exp(60))], [(30 * 1e9 + 10) / (2 * 1e9 + 5)]],
  'ma-ratesign': [all((k) => abs(d((t) => 20 + 75 * exp(-k * t), 0) + 7.5) < 1e-6), all((k) => abs(d((t) => 200 * exp(-k * t), 0) + 8) < 1e-6), all((k) => abs(d((t) => 15 + 60 * exp(-k * t), 0) + 3) < 1e-6)],
  'ma-nrfail': [roots((x) => d((z) => z * z - 6 * z + 4, x), -9, 9), roots((x) => d((z) => log(z) - z / 4 + 1, x), 0.1, 30), roots((x) => d((z) => z * exp(-z) - 0.2, x), -3, 5)],
  'ma-trapbracket': [[6.5 + 3 * 2], [5 * 3 - 4.9], [2 * 2.7]],
  'ma-collinear': [all((k) => (k - 2) * 2 === 3 * 6), all((k) => (k - 1) * 2 === -4 * 5), all((k) => k - 0 === 3 * 3 && -1 - 2 === -1 * 3)],
  'ma-ab': [[1 + 7 - 5, 2 + 8 - 3], [2 - 3, 4 + 7], [2 + 1 - 4, 1 - 5 + 6]],
  'ma-ratio': [all((x, y) => abs(3 * hyp(x - 1, y - 4) - 2 * hyp(x - 11, y + 1)) < 1e-9 && abs(hyp(x - 1, y - 4) + hyp(x - 11, y + 1) - hyp(10, 5)) < 1e-9), all((x, y) => abs(hyp(x - 5, y - 3) - 2 * hyp(3, 2)) < 1e-9 && abs(hyp(x - 2, y - 1) - 3 * hyp(3, 2)) < 1e-9), all((x, y) => abs(hyp(x, y - 6) - 3 * hyp(x - 8, y - 2)) < 1e-9 && abs(hyp(x, y - 6) + hyp(x - 8, y - 2) - hyp(8, 4)) < 1e-9)],
  'ma-pfdivide': [((x) => [(6 * x * x + 1) / (2 * x - 1) / (x + 3)])(1e7), ((x) => [(4 * x * x - x) / (x - 1) / (x + 5)])(1e7), ((x) => [(12 * x * x + 5) / (3 * x + 1) / (2 * x - 1)])(1e7)],
  'ma-paramdomain': [range((t) => t * t - 4 * t, 0, 5), range((t) => 2 + 3 * sin(t), 0, PI), range((t) => 4 * sin(t) ** 2, 0, 2 * PI)],
  'ma-periodic': [[it((u) => 1 - 1 / u, 2, 19)[18]], [sum((n) => cos(n * PI), 1, 25)], [[5, ...it((u) => 8 - u, 5, 30)].reduce((a, b) => a + b)]],
  'ma-terms': [[sum(() => 6, 4, 15)], [100 + sum(() => 3, 1, 20)], [100 - 18]],
  'ma-sec': [[one((x) => 1 / Cos(x) - 2, 1, 89)], [1 / Sin(30)], [1 / 4], [sin(Math.acos(3 / 5))]],
  'ma-arcrange': [[Math.asin(Sin(150)) / D], [Math.acos(Cos(200)) / D], [Math.atan(Tan(120)) / D]]
});
const turnAt = (f) => { const x = best(f, -20, 20); return [f(x), x]; };
WANT['ma-vertex'] = [turnAt((x) => 12 / ((x - 1) ** 2 + 4)), turnAt((x) => 20 / (x * x + 6 * x + 14)), turnAt((x) => 30 / (2 * (x + 4) ** 2 + 5))];
const flips = (f) => { let n = 0; for (let i = -9000; i < 9000; i++) if (f((i + 0.5) / 1000) * f((i + 1.5) / 1000) < 0) n++; return [n]; };
WANT['ma-inflect'] = [flips((x) => (x - 1) ** 2 * (x - 3)), flips((x) => x * (x + 2) * (x - 5)), flips((x) => 12 * x * x), flips((x) => x * x * (x - 5))];
const where = (ok) => { const r = []; for (let i = -2000; i < 2000; i++) if (ok((i + 0.5) / 100) !== ok((i + 1.5) / 100)) r.push((i + 1) / 100); return r; };
WANT['ma-set'] = [where((x) => 3 * x - 7 > 2 && x * x - 9 * x + 14 <= 0), where((x) => 10 - 2 * x >= 0 && x * x - x - 12 > 0).slice(0, 2), where((x) => x * x < 16 && 2 * x + 3 > 1)];

// straight lines: areas by adding strips, bisectors by equal distances, the nearest point by searching along the line
const strip = (f, a, b) => abs(int(f, Math.min(a, b), Math.max(a, b), 200)), zero = (f) => -f(0) / (f(1) - f(0));
const onAxes = (f) => [zero(f), f(0), strip(f, 0, zero(f))];
const through = (p, q) => all((m, c) => abs(m * p[0] + c - p[1]) < 1e-9 && abs(m * q[0] + c - q[1]) < 1e-9);
// (1, slope) of each line at right angles, by Pythagoras on the triangle they make
const square = (f, p) => all((m, c) => abs(hyp(1, f(1) - f(0)) ** 2 + hyp(1, m) ** 2 - (f(1) - f(0) - m) ** 2) < 1e-9 && abs(m * p[0] + c - p[1]) < 1e-9);
const halfway = (a, b) => all((m, c) => [-7, 0, 4].every((x) => abs(hyp(x - a[0], m * x + c - a[1]) - hyp(x - b[0], m * x + c - b[1])) < 1e-9));
const nearest = (f, p, how) => { const x = least((z) => (z - p[0]) ** 2 + (f(z) - p[1]) ** 2, -50, 50), r = hyp(x - p[0], f(x) - p[1]); return [x, f(x), how(r)]; };
const cross = (f, g) => zero((x) => f(x) - g(x));
const onX = (f, g) => { const x = cross(f, g); return [x, f(x), abs(strip(f, x, zero(f)) - (zero(f) - x) * (zero(g) - x) / abs((zero(f) - x) * (zero(g) - x)) * strip(g, x, zero(g)))]; };
const onY = (f, g) => { const x = cross(f, g); return [x, f(x), strip((z) => f(z) - g(z), 0, x)]; };
WANT['ma-line-axes'] = [onAxes((x) => (12 - 2 * x) / 3), onAxes((x) => (3 * x - 24) / 4), onAxes((x) => (-20 - 5 * x) / 2)];
WANT['ma-line-two'] = [through([2, 7], [6, -1]), through([-3, 1], [5, 5]), through([-2, 5], [4, -4])];
WANT['ma-line-perp'] = [square((x) => (8 - 3 * x) / 4, [3, 5]), square((x) => 2 * x - 5, [4, 1]), square((x) => (5 * x + 6) / 2, [5, -1])];
WANT['ma-line-bisector'] = [halfway([1, 2], [7, 6]), halfway([-3, 5], [5, 1]), halfway([-2, -1], [4, -3])];
WANT['ma-line-distance'] = [[hyp(6, 4) / sqrt(13)], [one((p) => hyp(4, p - 2) - 5, 0, 50)], [one((k) => hyp(k - 3, 5) - sqrt(41), -50, 0)]];
WANT['ma-line-nearest'] = [nearest((x) => 2 * x + 1, [6, 3], (r) => r * r), nearest((x) => 10 - 3 * x, [7, 9], (r) => r * r), nearest((x) => (25 - 3 * x) / 4, [6, 8], (r) => r)];
WANT['ma-line-meet'] = [onX((x) => (13 - 2 * x) / 3, (x) => 3 * x - 3), onY((x) => (3 * x - 4) / 2, (x) => (20 - x) / 4), onX((x) => (12 - x) / 2, (x) => 2 * x - 4)];
const reads = (p, q, last) => all((a, b, x) => abs(a * p[0] + b - p[1]) < 1e-9 && abs(a * q[0] + b - q[1]) < 1e-9 && abs(last((t) => a * t + b, x)) < 1e-9);
WANT['ma-line-model'] = [reads([3, 14], [6, 23], (f, x) => f(10) - x), reads([4, 170], [13, 125], (f, x) => f(x)), reads([20, 62], [50, 98], (f, x) => f(x) - 110)];

// a card written as a template: put the case into the parts
const partsOf = (c, k) => (Array.isArray(k.p) ? k.p : c.K.parts.map((p) => (typeof p.answer === 'string' ? { ...p, answer: k[p.answer.slice(1, -1)] } : p)));
let n = 0; const on2 = box.CARDS.filter((c) => c.subj === 'maths' && !(c.tier > 2));
on2.forEach((c) => {
  const w = WANT[c.id]; assert.ok(w, 'no check for ' + c.id); assert.ok(!c.J && !c.Q && c.start === 'K', c.id + ' is not just a question'); assert.equal(c.K.cases.length, w.length, c.id);
  c.K.cases.forEach((k, i) => {
    const on = [...partsOf(c, k)].filter((p) => p.kind === 'num'), got = on.map((p) => p.answer), x = typeof w[i] === 'function' ? w[i](got) : w[i], say = `${c.id} question ${i + 1}: card ${got}, worked out ${JSON.stringify(x.g ? x.v : x)}`;
    if (x.g) assert.ok(abs(x.g(...got) - x.v) < 1e-6, say);
    else { assert.equal(got.length, x.length, say); got.forEach((g, j) => assert.ok(abs(g - x[j]) <= Math.max(on[j].tol, 2e-4), say)); }
    n += got.length;
  });
});
console.log(`${on2.length} cards, ${n} answers worked out again. All agree`);
