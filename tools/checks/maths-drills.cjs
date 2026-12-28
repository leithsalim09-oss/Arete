// Works out every Pure drill again from its printed words alone, by numbers and graphs, and compares that with its mark scheme.
// Nothing here is shared with tools/bankgen, which makes them. node tools/checks/maths-drills.cjs
const assert = require('node:assert/strict'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '../..'), window = { A: {} };
new Function('window', fs.readFileSync(path.join(root, 'packs-maths-drills.js'), 'utf8'))(window);
const pack = window.A.SEEDS.packs['maths-drills'];

/* ---------- reading the words ---------- */
const FR = '-?\\d+(?:\\.\\d+)?(?:/\\d+)?', num = (s) => { const m = String(s).replace(/£/g, '').match(new RegExp(FR)); assert.ok(m, 'no number in ' + s); const [a, b] = m[0].split('/'); return +a / (b ? +b : 1); };
const nums = (s) => (s.match(new RegExp(FR, 'g')) || []).map(num);
// plain maths to a function of the one letter in it: 2(x - 3)^2 + 5, 60t - 5t^2, x^2 + 128/x, k is allowed as a second letter
const js = (s) => s.replace(/−/g, '-').replace(/√\((\w)\)/g, 'sqrt($1)').replace(/√(\d+)/g, 'sqrt($1)').replace(/(?<=[\d)]) x (?=[\d(-])/g, ' * ').replace(/\^/g, '**').replace(/(\d)(?=[a-z(])/g, '$1*').replace(/\)(?=[a-z(])/g, ')*').replace(/\bk(?=[a-z]|\()/g, 'k*').replace(/\b([a-z])(?=\()(?<!t)/g, '$1*').replace(/(^|[=(+] ?)-(\(?[a-z(])/g, '$1-1*$2').replace(/sqr\*?t\*?\(/g, 'Math.sqrt(');
const fn = (s, v = 'x') => { const f = new Function(v, 'k', 'return ' + js(s)); assert.ok(Number.isFinite(f(1.37, 1)), s + ' -> ' + js(s)); return f; };
const near = (a, b, tol = 1e-6) => assert.ok(Math.abs(a - b) <= tol * Math.max(1, Math.abs(b)), a + ' is not ' + b);
const same = (a, b, tol = 1e-6) => { a = [...a].sort((x, y) => x - y); b = [...b].sort((x, y) => x - y); assert.equal(a.length, b.length, a + ' / ' + b); a.forEach((x, i) => near(x, b[i], tol)); };
const points = (s) => [...s.matchAll(new RegExp('\\((' + FR + '), (' + FR + ')\\)', 'g'))].map((m) => [num(m[1]), num(m[2])]);

/* ---------- working things out ---------- */
const d = (f, x, h = 1e-4) => (f(x + h) - f(x - h)) / (2 * h), dd = (f, x, h = 1e-3) => (f(x + h) - 2 * f(x) + f(x - h)) / (h * h);
const roots = (f, a = -60, b = 60, n = 48000) => { const out = [], h = (b - a) / n, at = (i) => a + (i + 0.371) * h; for (let i = 1; i < n; i++) { let l = at(i - 1), r = at(i); if (f(l) * f(r) < 0) { for (let k = 0; k < 70; k++) { const m = (l + r) / 2; if (f(l) * f(m) <= 0) r = m; else l = m; } out.push((l + r) / 2); } } return out; };
const best = (f, a, b) => { for (let k = 0; k < 200; k++) { const u = a + (b - a) / 3, v = b - (b - a) / 3; if (f(u) > f(v)) b = v; else a = u; } return (a + b) / 2; };
// a line "ax + by + c = 0" as its y at any x
const line = (s) => { const [l] = s.split(' = 0'), g = new Function('x', 'y', 'return ' + js(l)), at = (x) => { const c = g(x, 0), m = g(x, 1) - c; return -c / m; }; return at; };
const turn = (m) => Math.tan(Math.atan(m) + Math.PI / 2); // a gradient after a quarter turn

const eqn = (q, y = 'y') => q.match(new RegExp('\\b' + y + ' = ([^\\n]+?)(?:   |\\n|$)'))[1];
const last = (it) => it.scheme[it.scheme.length - 1][1], row = (it, i) => it.scheme[i][1];
const after = (s, w) => num(s.split(w)[1]);
// "is modelled by V = 180 - 15t": the letter it depends on, and the formula
const model = (q) => { const m = q.match(/(?:modelled|given) by\s+([A-Z]|[a-z])%? = ([^\n]+?)(?:   x > 0|, where[^\n]*)?(?:\n|$)/); assert.ok(m, q); const v = m[2].replace(/√/g, '').match(/[a-jl-z]/)[0]; return { y: m[1], v, s: m[2], f: fn(m[2], v) }; };

const twoPoints = (q) => { const [a, b] = points(q); return [a, b]; };
const isLine = (s, m, p) => { const f = fn(s.split('y = ').pop()); near(f(1) - f(0), m); near(f(p[0]), p[1]); };
// words, not a sum: it has to be about the situation, and "negative when t > 8" has to be true
const limitation = (q, it) => {
  const said = last(it).split('for example: ')[1], m = said.match(/^([A-Za-z]) is negative when (\w) > ([\d.]+)/); assert.ok(said.length > 30 && !/accurate|human error/.test(said)); assert.match(q, /State one limitation/);
  const [, y, v, s] = q.match(/modelled by\n(\w) = (.*?([a-zA-Z]).*)\n/) ? [0, q.match(/modelled by\n(\w)/)[1], q.match(/modelled by\n\w = .*?([a-zA-Z])/)[1], q.match(/modelled by\n\w = (.+)\n/)[1]] : assert.fail(q), f = fn(s, v);
  assert.ok(new RegExp(', (£?)' + y + '[ ,%]').test(q) && new RegExp('\\b' + v + '\\b|£' + v).test(q.split(' is modelled')[0]), 'letters not explained');
  if (m) { assert.deepEqual([m[1], m[2]], [y, v]); near(f(+m[3]), 0); assert.ok(f(+m[3] + 0.01) < 0 && f(+m[3] + 50) < 0 && f(+m[3] - 0.01) > 0); }
};
const DRILLS = {
  dr_line_gradient: (q, it) => { const [a, b] = twoPoints(q), m = num(last(it)); near(a[1] + m * (b[0] - a[0]), b[1]); },
  dr_line_axes: (q, it) => { const f = line(q.match(/equation ([^\n]+)/)[1]); near(points(row(it, 1))[0][1], f(0)); near(points(row(it, 0))[0][0], roots(f)[0]); },
  dr_line_triangle: (q, it) => { const f = fn(eqn(q)), x = roots(f)[0]; let s = 0; for (let i = 0; i < 1000; i++) s += Math.abs(f(x * (i + 0.5) / 1000)) * Math.abs(x) / 1000; near(num(last(it)), s); }, // the area under the line
  dr_line_midpoint: (q, it) => { const [a, b] = twoPoints(q), m = points(last(it))[0]; near(Math.hypot(a[0] - m[0], a[1] - m[1]), Math.hypot(b[0] - m[0], b[1] - m[1])); near(m[0] - a[0], b[0] - m[0]); near(m[1] - a[1], b[1] - m[1]); },
  dr_line_end: (q, it) => { const [a, m] = twoPoints(q), b = points(last(it))[0]; near(m[0] - a[0], b[0] - m[0]); near(m[1] - a[1], b[1] - m[1]); },
  dr_line_length: (q, it) => { const [a, b] = twoPoints(q); near(new Function('return ' + js(last(it)))(), Math.hypot(a[0] - b[0], a[1] - b[1])); const r = (last(it).match(/√(\d+)/) || [0, 1])[1]; for (let k = 2; k * k <= r; k++) assert.ok(r % (k * k), 'not simplest: ' + last(it)); },
  dr_line_perp_gradient: (q, it) => { const f = line(q.match(/equation ([^\n]+)/)[1]); near(num(last(it)), turn(f(1) - f(0))); },
  dr_line_equation: (q, it) => isLine(last(it), num(q.match(/gradient (\S+)/)[1]), points(q)[0]),
  dr_line_parallel: (q, it) => { const f = line(q.match(/equation ([^\n]+)/)[1]); isLine(last(it), f(1) - f(0), points(q)[0]); },
  dr_line_perp: (q, it) => { const f = fn(eqn(q)); isLine(last(it), turn(f(1) - f(0)), points(q)[0]); },
  dr_line_bis_start: (q, it) => { const [a, b] = twoPoints(q), m = points(row(it, 0))[0], g = num(last(it)), on = [m[0] + 1, m[1] + g]; [m, on].forEach((p) => near(Math.hypot(p[0] - a[0], p[1] - a[1]), Math.hypot(p[0] - b[0], p[1] - b[1]))); near((m[0] - a[0]) * (b[1] - a[1]), (m[1] - a[1]) * (b[0] - a[0])); near(num(row(it, 1)), (b[1] - a[1]) / (b[0] - a[0])); },
  dr_line_bisector: (q, it) => { const [a, b] = twoPoints(q), s = last(it).split(',')[0], f = line(s); [-4, 0, 7].forEach((x) => near(Math.hypot(x - a[0], f(x) - a[1]), Math.hypot(x - b[0], f(x) - b[1]))); assert.match(s, /^\d*x [+-] \d*y( [+-] \d+)? = 0$/); const m = points(row(it, 0))[0]; near(f(m[0]), m[1]); near(num(row(it, 1)) * num(row(it, 1).split('bisector is ')[1]), -1); }, // every point on it is as far from A as from B
  dr_line_meet: (q, it) => { const [f, g] = [...q.matchAll(/has equation ([^\n]+)/g)].map((m) => line(m[1])), p = points(last(it))[0]; near(f(p[0]), p[1]); near(g(p[0]), p[1]); near(num(row(it, 1)), p[0]); const [k, n] = row(it, 0).split(': ')[1].split('x = '); near(num(n) / (k ? +k : 1), p[0]); assert.ok(Math.abs(f(1) - f(0) - g(1) + g(0)) > 1e-9); },
  dr_model_limit: (q, it) => limitation(q, it), dr_model_limit_quad: (q, it) => limitation(q, it),
  dr_line_model: (q, it) => { const m = model(q), step = m.f(1) - m.f(0), [a, b] = nums(q.match(/values (.+) in this/)[1].replace(' and ', ' ; ')); near(Math.abs(step), a); near(m.f(0), b); assert.ok(nums(row(it, 0)).some((x) => x === a) && nums(row(it, 1)).some((x) => x === b)); assert.equal(/falls/.test(row(it, 0)), step < 0); },
  dr_quad_factor: (q, it) => same(last(it).split(' or ').map((s) => num(s.split('= ')[1])), roots(fn(q.match(/\n(.+) = 0/)[1]))),
  dr_quad_formula: (q, it) => { const [a, b] = last(it).slice(4).split(' ± '), s = new Function('return ' + js(b))(); same([+a + s, +a - s], roots(fn(q.match(/\n(.+) = 0/)[1]))); },
  dr_quad_square: (q, it) => { const f = fn(q.match(/Write (.+) in the form/)[1]), g = fn(last(it)); [-3, 0, 1.7, 6].forEach((x) => near(f(x), g(x))); assert.match(last(it), /^\(x [+-] [\d/]+\)\^2( [+-] [\d/]+)?$/); },
  dr_quad_square_a: (q, it) => { const f = fn(q.match(/Write (.+) in the form/)[1]), g = fn(last(it)); [-3, 0, 1.7, 6].forEach((x) => near(f(x), g(x))); near(num(row(it, 0)), dd(f, 0) / 2, 1e-4); assert.match(last(it), /^-?\d*\(x [+-] \d+\)\^2 [+-] \d+$/); },
  dr_quad_turning: (q, it) => { const f = fn(eqn(q)), up = /minimum/.test(q), x = best((z) => (up ? -f(z) : f(z)), -40, 40), p = points(last(it))[0]; near(p[0], x, 1e-4); near(p[1], f(x)); },
  dr_quad_disc: (q, it) => { const f = fn(q.match(/equation (.+) = 0/)[1]), c = f(0), a = (f(1) + f(-1)) / 2 - c, b = (f(1) - f(-1)) / 2, D = num(row(it, 1)), x = -b / (2 * a); near(D, -4 * a * f(x)); const n = roots(f).length || (Math.abs(f(x)) < 1e-9 ? 1 : 0); assert.ok(last(it).startsWith(n === 0 ? 'no real' : n + ' ')); },
  dr_quad_equal: (q, it) => { const s = q.match(/equation (.+) = 0/)[1], F = new Function('x', 'k', 'return ' + js(s)), a = last(it), n = num(a.replace('±', '')), ks = a.includes('±') ? [n, -n] : [n], low = (k) => { const A = (F(1, k) + F(-1, k)) / 2 - F(0, k), B = (F(1, k) - F(-1, k)) / 2; return A ? F(-B / (2 * A), k) * Math.sign(A) : NaN; }; ks.forEach((k) => near(low(k), 0)); same(ks, roots(low, -200, 200).filter((k) => Math.abs(low(k)) < 1e-6)); assert.equal(/possible values/.test(q), ks.length === 2); },
  dr_quad_hidden: (q, it) => same(nums(last(it).replace(/±/g, '')).flatMap((n) => [n, -n]), roots(fn(q.match(/\n(.+) = 0/)[1]))),
  dr_quad_time: (q, it) => { const f = fn(q.match(/h = (.+)\n/)[1], 't'), H = num(q.match(/ball is (\S+) metres/)[1]); same(nums(last(it)), roots((t) => f(t) - H)); },
  dr_model_zero: (q, it) => { const m = model(q); near(num(last(it)), roots(m.f)[0]); },
  dr_model_two_points: (q, it) => { const [y1, v1, y2, v2] = nums(q.split('Given that')[1]), a = num(row(it, 1)), b = num(row(it, 2)); near(a * v1 + b, y1); near(a * v2 + b, y2); },
  dr_model_inverse: (q, it) => { const [v, y] = nums(q.split('When')[1]), n = last(it), f = (z) => num(n.split('= ')[1].split('/')[0]) / z; near(f(v), y); near(f(3 * v), y / 3); assert.equal(n.split(' = ')[0], q.match(/equation linking (\S+) and/)[1]); assert.equal(n.split('/').pop(), q.match(/and (\S+)\.$/)[1]); },
  dr_model_start: (q, it) => near(num(last(it)), Math.abs(model(q).f(0))),
  dr_model_max: (q, it) => { const m = model(q), t = best(m.f, -50, 50); near(num(row(it, 0)), m.f(t)); near(num(row(it, 1)), t, 1e-4); assert.ok(row(it, 1).startsWith(m.v + ' =')); if (/kicked|lit|arch|race/.test(q)) near(m.f(0), 0); },
  dr_model_constant: (q, it) => { const s = q.match(/modelled by ([^,]+), where/)[1], v = s.match(/= k√?\(?([a-z])/i)[1], g = new Function(v, 'k', 'return ' + js(s.split('= ')[1].replace('k√(' + v + ')', 'k*√(' + v + ')').replace('k' + v, 'k*' + v))), [a, y] = nums(q.split('When')[1].split('\n')[0]), b = num(q.split(' when ')[1].split('= ')[1]), k = num(row(it, 1)); near(g(a, k), y); near(num(last(it).split('= ').pop()), g(b, k)); },
  dr_model_arch: (q, it) => { const L = num(q.match(/kx\((\d+) - x/)[1]), H = num(q.split('- x)')[1]), k = num(last(it)), f = (x) => k * x * (L - x); near(f(best(f, 0, L)), H); if (last(it).includes(' or ')) near(num(last(it).split(' or ')[1]), k); },
  dr_model_error: (q, it) => { const m = model(q), [t, real] = nums(q.split('When')[1]); near(num(last(it)), 100 * Math.abs(m.f(t) - real) / real, 0.0501); assert.match(last(it), /^\d+\.\d%$/); },
  dr_model_area: (q, it) => { const P = num(q.match(/(\d+) (?:cm|metres)/)[1]), wall = /three sides/.test(q), [f, g] = last(it).slice(4).split(' or ').map((s) => fn(s.replace(/^x\(/, '1x*('))); [1, 4, 6.5].forEach((x) => { const A = x * (wall ? P - 2 * x : (P - 2 * x) / 2); near(f(x), A); near(g(x), A); }); },
  dr_diff_gradient: (q, it) => near(num(last(it).split('= ').pop()), d(fn(eqn(q)), num(q.split('where x = ')[1])), 1e-5),
  dr_diff_tangent: (q, it) => { const f = fn(eqn(q)), p = points(q.replace('P(', '('))[0]; near(f(p[0]), p[1]); isLine(last(it), Math.round(d(f, p[0]) * 1e4) / 1e4, p); },
  dr_diff_normal: (q, it) => { const g = d(fn(eqn(q)), num(q.split('where x = ')[1])); near(num(last(it)), turn(g), 1e-5); near(num(row(it, 1)), g, 1e-5); },
  dr_diff_turning: (q, it) => { const f = fn(eqn(q)), s = dd(f, 0) > 0 ? -1 : 1, x = best((z) => s * f(z), -40, 40), p = points(last(it))[0]; near(p[0], x, 1e-4); near(p[1], f(x)); },
  dr_diff_cubic: (q, it) => { const f = fn(eqn(q)); same(nums(last(it)), roots((x) => d(f, x)), 1e-5); },
  dr_diff_nature: (q, it) => { const f = fn(eqn(q)), a = num(q.split('where x = ')[1]), low = f(a + 0.01) > f(a) && f(a - 0.01) > f(a), high = f(a + 0.01) < f(a) && f(a - 0.01) < f(a); assert.ok(low !== high); assert.ok(last(it).endsWith(low ? 'minimum' : 'maximum')); near(num(last(it).split('dx^2 = ')[1]), dd(f, a), 1e-4); },
  dr_diff_at_point: (q, it) => { const f = fn(q.match(/f\(x\) = ([^\n]+)/)[1]), a = num(q.split('at x = ')[1]); assert.ok(last(it).endsWith(f(a + 1e-3) > f(a) ? 'increasing' : 'decreasing')); near(num(last(it).split(') = ')[1]), d(f, a), 1e-5); },
  dr_diff_range: (q, it) => { const f = fn(q.match(/f\(x\) = ([^\n]+)/)[1]), up = /increasing/.test(q), s = last(it).split(' (allow')[0], said = up ? new Function('x', 'return ' + s.replace(' or ', ' || ')) : new Function('x', 'return ' + s.replace(/^(\S+) < x < (\S+)$/, '$1 < x && x < $2')); for (let x = -9.95; x < 10; x += 0.1) assert.equal(said(x), up ? d(f, x) > 0 : d(f, x) < 0, 'x = ' + x); },
  dr_diff_best: (q, it) => near(num(last(it).split('x = ').pop()), best(model(q).f, 0, 1000), 1e-4),
  dr_diff_least: (q, it) => { const f = model(q).f; near(num(last(it)), best((x) => -f(x), 0.01, 1000), 1e-4); }
};
// the other Pure topics, in three files that share a proper reader of printed maths (maths-drills/read.cjs)
['algebra', 'trig', 'calculus'].forEach((f) => Object.assign(DRILLS, require('./maths-drills/' + f + '.cjs')));

// the app keeps one copy of a question, so a drill already in another Maths pack would vanish
const others = new Set();
fs.readdirSync(root).filter((f) => /^packs-maths-.*\.js$/.test(f) && f !== 'packs-maths-drills.js').forEach((f) => { const w = { A: {} }; new Function('window', fs.readFileSync(path.join(root, f), 'utf8'))(w); Object.values((w.A.SEEDS || {}).packs || {}).forEach((l) => l.forEach((q) => others.add(q.q))); });

const seen = {}, bad = [], text = new Set();
pack.forEach((it) => {
  const n = it.scheme.length; seen[it.topic] = seen[it.topic] || {}; seen[it.topic][it.tpl] = (seen[it.topic][it.tpl] || 0) + 1;
  try {
    assert.equal(it.style, 'skill'); assert.equal(it.type, 'exam'); assert.ok(!it.parts && n >= 1 && n <= 3, 'marks'); assert.ok(it.difficulty >= 1100 && it.difficulty < 1500, 'rated ' + it.difficulty);
    assert.ok(!text.has(it.q) && !others.has(it.q), 'asked twice'); text.add(it.q); assert.ok(DRILLS[it.tpl], 'no check for ' + it.tpl); DRILLS[it.tpl](it.q, it);
  } catch (e) { bad.push(it.tpl + ': ' + it.q.replace(/\n/g, ' / ') + '\n   ' + it.scheme.map((r) => r[1]).join(' ; ') + '\n   ' + e.message.split('\n')[0]); }
});
Object.entries(seen).forEach(([t, k]) => { if (Object.keys(k).length < 4) bad.push(t + ' has only ' + Object.keys(k).length + ' kinds'); });
if (bad.length) { console.error(bad.slice(0, +process.env.MAX || 40).join('\n')); console.error(bad.length + ' of ' + pack.length + ' failed'); process.exit(1); }
console.log('All good: ' + pack.length + ' drills worked out again. ' + Object.entries(seen).map(([t, k]) => t + ' ' + Object.keys(k).length + ' kinds').join(', '));
