// Reads printed exam maths ("(1/2)x^2 ln x - √3 cos 2x") and gives back its value, plus the number work the drill checks share.
// Nothing here is shared with tools/bankgen, which makes the drills.
const assert = require('node:assert/strict');

/* ---------- reading ---------- */
const TOKEN = /^(\d+(?:\.\d+)?|dy\/dx|arcsin|arccos|arctan|cosec|sin|cos|tan|sec|cot|ln|log_\d+|log_a|log|[A-Za-zθαπ](?:_n)?|[-+×÷/^()|√°])/;
const FUN = { sin: Math.sin, cos: Math.cos, tan: Math.tan, sec: (x) => 1 / Math.cos(x), cosec: (x) => 1 / Math.sin(x), cot: (x) => 1 / Math.tan(x), arcsin: Math.asin, arccos: Math.acos, arctan: Math.atan, ln: Math.log, log: Math.log10 };
const DEG = Math.PI / 180;
function tokens(s) {
  const out = []; let gap = false;
  while (s) {
    if (/^\s/.test(s)) { gap = true; s = s.slice(1); continue; }
    const m = s.match(TOKEN); assert.ok(m, 'can\'t read "' + s + '"');
    out.push({ t: m[0], gap }); gap = false; s = s.slice(m[0].length);
  }
  return out;
}
/** text -> { f(env), vars }: env gives each letter a number */
function read(text) {
  const T = tokens(text.replace(/−/g, '-').trim()), vars = new Set(); let i = 0, bars = 0;
  const is = (t) => T[i] && T[i].t === t, take = (t) => { assert.ok(is(t), 'wanted ' + t + ' in ' + text); i++; };
  const word = (t) => /^[A-Za-zθαπ]/.test(t);
  const starts = () => T[i] && (/^\d/.test(T[i].t) || word(T[i].t) || T[i].t === '(' || T[i].t === '√' || (T[i].t === '|' && !bars));
  const degrees = (f) => { if (!is('°')) return f; i++; return (e) => f(e) * DEG; };
  function sum() { let f = product(); while (is('+') || is('-')) { const s = T[i++].t === '+' ? 1 : -1, a = f, b = product(); f = (e) => a(e) + s * b(e); } return f; }
  function product() {
    let f = signed();
    for (;;) {
      if (is('×')) { i++; const a = f, b = signed(); f = (e) => a(e) * b(e); }
      else if (is('/') || is('÷')) { i++; const a = f, b = signed(); f = (e) => a(e) / b(e); }
      else if (starts()) { const a = f, b = power(); f = (e) => a(e) * b(e); }
      else return f;
    }
  }
  function signed() { if (is('-')) { i++; const f = signed(); return (e) => -f(e); } return power(); }
  function power() {
    let f = atom();
    if (is('^')) { i++; const neg = is('-'); if (neg) i++; const a = f, b = atom(); f = (e) => { const n = (neg ? -1 : 1) * b(e), x = a(e); return x < 0 && Math.abs(1 / n - Math.round(1 / n)) < 1e-9 && Math.round(1 / n) % 2 ? -((-x) ** n) : x ** n; }; }
    return degrees(f);
  }
  function atom() {
    assert.ok(T[i], 'stops early: ' + text); const { t } = T[i++];
    if (/^\d/.test(t)) return () => +t;
    if (t === '(') { const b = bars; bars = 0; const f = sum(); bars = b; take(')'); return f; }
    if (t === '|') { bars++; const f = sum(); bars--; take('|'); return (e) => Math.abs(f(e)); }
    if (t === '√') { const f = atom(); return (e) => Math.sqrt(f(e)); }
    if (t === 'e') return () => Math.E;
    if (t === 'π') return () => Math.PI;
    if (FUN[t] || /^log/.test(t)) return call(t);
    assert.ok(word(t), 'unexpected ' + t + ' in ' + text);
    const v = t === 'dy/dx' ? 'D' : t; vars.add(v); return (e) => { assert.ok(v in e, 'no value for ' + v + ' in ' + text); return e[v]; };
  }
  function call(name) {
    let k = null; if (is('^')) { i++; k = atom(); }
    const b = name.slice(4), g = FUN[name] || (b === 'a' ? (vars.add('a'), (x, e) => Math.log(x) / Math.log(e.a)) : (x) => Math.log(x) / Math.log(+b));
    let arg;
    if (is('(') || is('|')) arg = degrees(atom());
    else { arg = is('-') ? signed() : power(); while (T[i] && !T[i].gap && starts()) { const a = arg, c = power(); arg = (e) => a(e) * c(e); } }
    return (e) => { const y = g(arg(e), e); return k ? y ** k(e) : y; };
  }
  const f = sum(); assert.equal(i, T.length, 'left over in ' + text); return { f, vars: [...vars] };
}
/** a number with no letters in it */
const val = (s) => { const r = read(s); assert.deepEqual(r.vars, [], 'letters in ' + s); return r.f({}); };
/** a function of its only letter */
const fn = (s) => { const r = read(s); assert.ok(r.vars.length < 2, 'two letters in ' + s); return (x) => r.f({ [r.vars[0]]: x }); };
/** a function of all its letters */
const at = (s) => read(s).f;
/** 'lhs = rhs' -> lhs - rhs as a function of its letters */
const gap = (s) => { const [l, r, ...no] = s.split(' = '); assert.ok(r && !no.length, 'not one equation: ' + s); const a = read(l), b = read(r); return { f: (e) => a.f(e) - b.f(e), vars: [...new Set([...a.vars, ...b.vars])] }; };
const eq1 = (s) => { const g = gap(s); assert.equal(g.vars.length, 1, s); return (x) => g.f({ [g.vars[0]]: x }); };
/** 'x < 2 or x > 3', '2 ≤ x ≤ 5', '|2x - 5| > 1' as a yes or no at x */
const holds = (s) => { const alts = s.split(' or ').map((a) => a.split(/ ([<>≤≥]) /)); return (x) => alts.some((p) => { for (let i = 0; i + 2 < p.length; i += 2) { const l = fn(p[i])(x), r = fn(p[i + 2])(x), o = p[i + 1]; if (!(o === '<' ? l < r : o === '>' ? l > r : o === '≤' ? l <= r : l >= r)) return false; } return true; }); };
/** '3i - j + 2k' -> [3, -1, 2], '(3, -1)' -> [3, -1] */
const vec = (s) => { s = s.trim(); if (/^\([^ijk]*,/.test(s)) return s.replace(/^\(|\)$/g, '').split(', ').map(val); const { f } = read(s.replace(/[ijk]/g, (c) => ({ i: 'X', j: 'Y', k: 'Z' })[c])), z = { X: 0, Y: 0, Z: 0 }; assert.ok(Math.abs(f(z)) < 1e-12, s); return ['X', 'Y', 'Z'].map((c) => f({ ...z, [c]: 1 })); };
const pts = (s) => [...s.matchAll(/\((-?[\d./]+), (-?[\d./]+)\)/g)].map((m) => [val(m[1]), val(m[2])]);

/* ---------- comparing ---------- */
const near = (a, b, tol = 1e-6) => assert.ok(Math.abs(a - b) <= tol * Math.max(1, Math.abs(b)), a + ' is not ' + b);
const same = (a, b, tol = 1e-6) => { a = [...a].sort((x, y) => x - y); b = [...b].sort((x, y) => x - y); assert.equal(a.length, b.length, a + ' / ' + b); a.forEach((x, i) => near(x, b[i], tol)); };
const vnear = (a, b) => { const n = Math.max(a.length, b.length); for (let i = 0; i < n; i++) near(a[i] || 0, b[i] || 0); };
/** a printed decimal is the right rounding of the true value */
const rounds = (s, truth) => { const m = String(s).match(/-?\d+(?:\.(\d+))?/); assert.ok(m, 'no number in ' + s); const d = (m[1] || '').length; assert.ok(Math.abs(+m[0] - truth) <= 0.5 * 10 ** -d + 1e-9, m[0] + ' is not ' + truth + ' rounded'); return d; };
/** ... and to 3 significant figures, unless it is exact */
const sig3 = (s, truth) => { const d = rounds(s, truth); const n = String(s).match(/-?\d+(?:\.\d+)?/)[0]; if (Math.abs(+n - truth) > 1e-9) assert.ok(n.replace(/[-.]/g, '').replace(/^0+/, '').length >= 3, 'fewer than 3 figures: ' + n); return d; };
const X = [0.31, 0.62, 0.97, 1.27, 1.83, 2.41, -0.44, -1.13, 3.7, 5.3, 8.9];
/** two functions agree wherever both have a value */
const alike = (f, g, tol = 1e-6, xs = X) => { let n = 0; xs.forEach((x) => { const a = f(x), b = g(x); if (Number.isFinite(a) && Number.isFinite(b)) { near(a, b, tol); n++; } }); assert.ok(n >= 3, 'only compared at ' + n + ' points'); };
const E2 = [{ x: 1.3, y: 0.7 }, { x: 0.45, y: 1.9 }, { x: 2.2, y: 1.7 }, { x: 3.1, y: 2.6 }];

/* ---------- working out ---------- */
const d = (f, x, h = 1e-4) => (8 * (f(x + h) - f(x - h)) - f(x + 2 * h) + f(x - 2 * h)) / (12 * h);
const dd = (f, x, h = 1e-3) => (-f(x + 2 * h) + 16 * f(x + h) - 30 * f(x) + 16 * f(x - h) - f(x - 2 * h)) / (12 * h * h);
const area = (f, a, b, n = 4000) => { const h = (b - a) / n; let s = 0; const g = [-Math.sqrt(0.6), 0, Math.sqrt(0.6)], w = [5, 8, 5]; for (let i = 0; i < n; i++) g.forEach((u, j) => { s += w[j] * f(a + h * (i + 0.5 + u / 2)); }); return s * h / 18; };
/** every root from a to b, both where the sign changes and where it only touches */
const roots = (f, a = -60, b = 60, n = 24000) => {
  const out = [], h = (b - a) / n, t = (i) => a + (i + 0.371) * h, y = []; for (let i = -1; i <= n; i++) y.push(f(t(i)));
  for (let i = 1; i < y.length; i++) if (y[i - 1] * y[i] < 0) { let l = t(i - 2), r = t(i - 1); for (let k = 0; k < 80; k++) { const m = (l + r) / 2; if (f(l) * f(m) <= 0) r = m; else l = m; } if (Math.abs(f((l + r) / 2)) < 1e-6) out.push((l + r) / 2); }
  for (let i = 1; i < y.length - 1; i++) { const p = Math.abs(y[i]); if (p < Math.abs(y[i - 1]) && p < Math.abs(y[i + 1]) && y[i - 1] * y[i] > 0 && y[i] * y[i + 1] > 0) { const x = best((z) => -Math.abs(f(z)), t(i - 2), t(i)); if (Math.abs(f(x)) < 1e-9) out.push(x); } }
  return out.filter((x) => x > a - 1e-9 && x < b + 1e-9).sort((x, z) => x - z);
};
const best = (f, a, b) => { for (let k = 0; k < 200; k++) { const u = a + (b - a) / 3, v = b - (b - a) / 3; if (f(u) > f(v)) b = v; else a = u; } return (a + b) / 2; };
const dot = (a, b) => a.reduce((s, x, i) => s + x * (b[i] || 0), 0), size = (a) => Math.sqrt(dot(a, a)), plus = (a, b, m = 1, n = 1) => a.map((x, i) => m * x + n * (b[i] || 0));
/** the whole of an integral sign and what it holds: '∫_(1)^(4) √x dx' -> { a, b, f } */
const integral = (s) => { const m = s.match(/∫_\(([^)]+)\)\^\(([^)]+)\) (.+?) d([a-z])/); assert.ok(m, s); return { a: m[1], b: m[2], s: m[3], f: fn(m[3]) }; };

/* ---------- the shape of a question ---------- */
const eqn = (q, y = 'y') => q.match(new RegExp('(?:^|[\\s])' + y.replace(/[()]/g, '\\$&') + ' = ([^\\n]+?)(?:   |\\n| and has| passes| is translated|$)'))[1];
const row = (it, i) => it.scheme[i][1], last = (it) => row(it, it.scheme.length - 1);
const rhs = (s) => s.split(' = ').pop();
module.exports = { assert, read, val, fn, at, gap, eq1, holds, vec, pts, near, same, vnear, rounds, sig3, alike, X, E2, d, dd, area, roots, best, dot, size, plus, integral, eqn, row, last, rhs, DEG };
