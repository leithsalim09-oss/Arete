// Works out every answer in play/cards-maths-questions.js again, by numerical integration, gradients and counting roots,
// without using the answers or the working on the cards. node tools/checks/maths-questions.cjs
const assert = require('node:assert/strict'), fs = require('fs'), path = require('path'), vm = require('vm');
const box = vm.createContext({ CARDS: [] }); vm.runInContext(fs.readFileSync(path.join(__dirname, '../../play/cards-maths-questions.js'), 'utf8'), box);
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
let n = 0;
box.CARDS.forEach((c) => {
  const w = WANT[c.id]; assert.ok(w, 'no check for ' + c.id); assert.equal(c.K.cases.length, w.length, c.id);
  c.K.cases.forEach((k, i) => {
    const on = [...k.p].filter((p) => p.kind === 'num'), got = on.map((p) => p.answer), x = typeof w[i] === 'function' ? w[i](got) : w[i], say = `${c.id} question ${i + 1}: card ${got}, worked out ${JSON.stringify(x.g ? x.v : x)}`;
    if (x.g) assert.ok(abs(x.g(...got) - x.v) < 1e-6, say);
    else { assert.equal(got.length, x.length, say); got.forEach((g, j) => assert.ok(abs(g - x[j]) <= Math.max(on[j].tol, 2e-4), say)); }
    n += got.length;
  });
});
console.log(`${box.CARDS.length} cards, ${n} answers worked out again. All agree`);
