// Pure drills on algebra, functions and coordinate geometry (tools/bankgen/t_drill2.py), worked out from the printed words
const { assert, val, fn, at, gap, eq1, holds, vec, pts, near, same, alike, d, roots, best, eqn, row, last, rhs } = require('./read.cjs');
const prime = (n) => { if (n < 2 || n % 1) return false; for (let k = 2; k * k <= n; k++) if (n % k === 0) return false; return true; };
const line = (q, i = 1) => q.split('\n')[i];
const integers = (s) => (s.match(/-?\d+/g) || []).map(Number);
const surd = (s) => { const m = s.match(/√(\d+)/); if (m) for (let k = 2; k * k <= +m[1]; k++) assert.ok(+m[1] % (k * k), 'not simplest: ' + s); return val(s); };
const G = Array.from({ length: 801 }, (_, i) => -40.05 + i * 0.1013);
const inequality = (conds, said) => G.forEach((x) => { const w = conds.map((c) => holds(c)(x)); if (w.every((v) => typeof v === 'boolean')) assert.equal(holds(said)(x), w.every(Boolean), 'x = ' + x); });
/** centre and radius of any circle equation, from where it is least */
const circle = (s) => { const g = gap(s).f, f = (x, y) => g({ x, y }), a = (f(1, 0) - f(-1, 0)) / 4, b = (f(0, 1) - f(0, -1)) / 4; near(f(1, 0) + f(-1, 0) - 2 * f(0, 0), 2); near(f(0, 1) + f(0, -1) - 2 * f(0, 0), 2); return { c: [-a, -b], r: Math.sqrt(-f(-a, -b)) }; };
const para = (q) => ['x', 'y'].map((v) => fn(eqn(q, v)));
const named = (q, f) => fn(q.match(new RegExp('(?:^|\\s)' + f + '\\(x\\) = ([^\\n]+?)(?:   |, where|\\n|$)'))[1]);
const INSIDE = /f\(((?:[^()]|\([^()]*\))+)\)/; // f((1/2)x + 1) -> (1/2)x + 1
const moved = (q) => { const p = pts(q)[0], s = eqn(q.split('on the curve with equation ').pop()), m = s.match(INSIDE); return { p, s, x: roots((z) => fn(m[1])(z) - p[0])[0], y: fn(s.replace(m[0], 'u'))(p[1]) }; };

module.exports = {
  dr_proof_prime: (q, it) => { const f = fn(q.match(/“(.+?) is a prime/)[1]), n = integers(row(it, 0))[0], [v, a, b] = integers(row(it, 1)); assert.ok(n > 0); near(f(n), v); near(a * b, v); assert.ok(a > 1 && b > 1 && !prime(v)); near(val(rhs(row(it, 0))), v); },
  dr_proof_real: (q, it) => { const s = q.match(/“(.+?) for all/)[1], x = val(row(it, 0).match(/when x = (\S+),/)[1]), [l, , r] = s.split(/ (>|<|≥|≤|=) /), m = row(it, 0).match(/left side is (\S+) and the right side is (\S+)/); near(fn(l)(x), val(m[1])); near(fn(r)(x), val(m[2])); assert.ok(s.includes(' = ') ? Math.abs(fn(l)(x) - fn(r)(x)) > 1e-9 : !holds(s)(x)); assert.ok(last(it).includes(m[1]) && last(it).includes(m[2])); },
  // words, not numbers: the scheme has to say the opposite of the statement
  dr_proof_assume: (q, it) => { const s = line(q).replace(/\.$/, ''), a = last(it).replace(/^assume that /, ''); assert.notEqual(a, s); assert.ok(a.length > 12); const neg = /\b(no|not|infinitely|irrational)\b/; assert.ok(neg.test(s) || neg.test(a) || /finite|largest|smallest|greatest|even|odd|rational|≤|<|0/.test(a), a); },
  dr_proof_multiple: (q, it) => { const f = fn(q.match(/prove that\n(.+)\n/)[1]), k = +q.match(/multiple of (\d+)/)[1], [a, b] = last(it).split(', which')[0].split(' = '); [-4, 0, 1, 3, 10].forEach((n) => { near(f(n), fn(a)(n)); near(f(n), fn(b)(n)); near(f(n) / k % 1, 0); }); assert.ok(b.startsWith(k + '(') || k === 1); },
  dr_proof_cases: (q, it) => { const f = fn(q.match(/that\n(.+)\n/)[1]), ns = integers(q.split('for n = ')[1]), said = integers(last(it).split(' values ')[1]).slice(0, ns.length); ns.forEach((n, i) => { near(f(n), said[i]); if (/prime/.test(q)) assert.ok(prime(said[i])); else { const k = q.match(/multiple of (\d+)|divisible by (\d+)/); if (k) assert.equal(said[i] % +(k[1] || k[2]), 0); else if (/odd/.test(q)) assert.equal(Math.abs(said[i] % 2), 1); else if (/even/.test(q)) assert.equal(said[i] % 2, 0); else assert.fail('no rule in ' + q); } }); },

  dr_index_value: (q, it) => { near(val(line(q)), val(last(it))); near(val(row(it, 0)), val(last(it))); },
  dr_index_simplify: (q, it) => alike(fn(line(q)), fn(last(it)), 1e-6, [0.4, 0.9, 1.7, 2.3, 5]),
  dr_index_form: (q, it) => { alike(fn(line(q)), fn(last(it))); assert.match(last(it), /^\(?-?[\d/]*\)?x(\^(\d|\([-\d/]+\)))?$/); },
  dr_index_solve: (q, it) => near(eq1(line(q))(val(rhs(last(it)))), 0),

  dr_surd_add: (q, it) => near(val(line(q)), surd(last(it))),
  dr_surd_expand: (q, it) => { near(val(line(q)), surd(last(it))); near(val(row(it, 0)), val(last(it))); },
  dr_surd_rational: (q, it) => { near(val(line(q)), surd(last(it))); assert.ok(!/\/.*√/.test(last(it)), 'root still underneath'); },
  dr_surd_solve: (q, it) => { near(eq1(line(q))(val(rhs(last(it)))), 0); surd(rhs(last(it))); near(val(rhs(row(it, 0))), val(rhs(last(it)))); },

  dr_sim_linear: (q, it) => { const e = { x: val(rhs(row(it, 1))), y: val(rhs(row(it, 2))) }; near(gap(line(q)).f(e), 0); near(gap(line(q, 2)).f(e), 0); },
  dr_sim_quad: (q, it) => { const [a, b] = [1, 2].map((i) => gap(line(q, i)).f), [xs, ys] = [1, 2].map((i) => row(it, i).split(' and ').map((s) => val(rhs(s)))); assert.equal(xs.length, 2); assert.ok(xs[0] !== xs[1]); xs.forEach((x, i) => { near(a({ x, y: ys[i] }), 0); near(b({ x, y: ys[i] }), 0); }); same(xs, roots(eq1(row(it, 0)))); },
  dr_sim_circle: (q, it) => { const l = fn(q.match(/line with equation y = (.+?) meets/)[1]), c = gap(q.match(/circle with equation (.+?) at/)[1]).f; same(last(it).split(' and ').map((s) => val(rhs(s))), roots((x) => c({ x, y: l(x) }))); same(roots(eq1(row(it, 1))), roots((x) => c({ x, y: l(x) }))); },
  dr_sim_tangent: (q, it) => { const c = fn(eqn(q.split('curve with equation ')[1])), l = at(q.match(/line with equation y = (.+?), where/)[1]), k = val(rhs(last(it))), g = (x) => c(x) - l({ x, k }), up = g(50) > 0 ? -1 : 1, x = best((z) => up * g(z), -50, 50); near(g(x), 0, 1e-5); },

  dr_ineq_linear: (q, it) => inequality([line(q)], last(it)), dr_ineq_quad: (q, it) => inequality([line(q)], last(it)),
  dr_ineq_both: (q, it) => inequality([line(q), line(q, 2)], last(it)), dr_ineq_rational: (q, it) => inequality([line(q).split('   ')[0]], last(it)),

  dr_poly_show: (q, it) => { const f = named(q, 'f'), a = roots(fn(q.match(/show that (\(.+?\)) is/)[1]))[0]; near(f(a), 0); assert.ok(last(it).startsWith('f(' + (Math.round(a * 2) / 2 % 1 ? '' : Math.round(a)))); near(val(row(it, 0).split(' = ')[1]), 0); },
  dr_poly_k: (q, it) => { const f = at(q.match(/f\(x\) = (.+?), where/)[1]), x = roots(fn(q.match(/that (\(.+?\)) is/)[1]))[0], k = val(rhs(last(it))); near(f({ x, k }), 0); near(eq1(row(it, 1))(k), 0); },
  dr_poly_divide: (q, it) => { const s = last(it).split(' = ')[1]; alike(named(q, 'f'), fn(s)); assert.ok(s.startsWith(q.match(/that (\(.+?\)) is/)[1])); },
  dr_poly_factorise: (q, it) => { const f = fn(line(q)), s = last(it); alike(f, fn(s)); alike(f, fn(row(it, 0))); (s.match(/\([^)]*x\^2[^)]*\)/g) || []).forEach((b) => assert.equal(roots(fn(b)).length, 0, 'not finished: ' + b)); },
  dr_poly_rational: (q, it) => { alike(fn(line(q)), fn(last(it))); alike(fn(line(q)), fn(row(it, 0))); assert.ok(last(it).length < line(q).length); },

  dr_graph_mod_solve: (q, it) => same([1, 2].map((i) => val(rhs(row(it, i)))), roots(eq1(line(q)))),
  dr_graph_asymptote: (q, it) => { const f = fn(eqn(q)), [a, b] = [0, 1].map((i) => val(rhs(row(it, i)))); assert.ok(Math.abs(f(a + 1e-9)) > 1e6); near(f(1e9), b); near(f(-1e9), b); },
  dr_graph_vertex: (q, it) => { const f = fn(eqn(q)), p = pts(last(it))[0], up = f(100) > f(p[0]) ? -1 : 1; near(best((x) => up * f(x), -60, 60), p[0]); near(f(p[0]), p[1]); },
  dr_graph_axes: (q, it) => { const f = fn(eqn(q)), ps = pts(row(it, 0)); same(ps.map((p) => p[0]), roots(f)); ps.forEach((p) => near(p[1], 0)); const [c] = pts(row(it, 1)); near(c[0], 0); near(c[1], f(0)); },
  dr_graph_mod_ineq: (q, it) => inequality([line(q)], last(it)),

  dr_fn_value: (q, it) => { const [, a, b, x] = q.match(/Find ([fg])([fg])\((-?\d+)\)/); near(named(q, a)(named(q, b)(+x)), val(rhs(last(it)))); near(named(q, b)(+x), val(rhs(row(it, 0)))); },
  dr_fn_composite: (q, it) => { const [, a, b] = q.match(/Find ([fg])([fg])\(x\)/), f = named(q, a), g = named(q, b); [0, 1].forEach((i) => alike((x) => f(g(x)), fn(rhs(row(it, i))))); },
  dr_fn_inverse: (q, it) => { const f = named(q, 'f'), g = fn(rhs(last(it))); alike((x) => g(f(x)), (x) => x); },
  dr_fn_range: (q, it) => { const s = q.match(/f\(x\) = (.+?)   (.*)/), f = fn(s[1]), dom = s[2].replace(/x ∈ ℝ,? ?/, ''), ok = dom ? holds(dom) : () => true, h = holds(last(it).replace(/f\(x\)/g, 'x').replace(/ or f/, ' or f')); let lo = Infinity, hi = -Infinity; for (let i = -60000; i <= 60000; i++) { const x = i % 2 ? i / 2000 : Math.abs(i) / 50; if (!ok(x)) continue; const y = f(x); if (Number.isFinite(y)) { assert.ok(h(y), 'gives ' + y); lo = Math.min(lo, y); hi = Math.max(hi, y); } } for (let y = -20.013; y < 20; y += 0.11) if (h(y)) assert.ok(y > lo - 0.01 && y < hi + 0.01, y + ' is never reached'); },

  dr_trans_point: (q, it) => { const m = moved(q), [p] = pts(last(it)); near(p[0], m.x); near(p[1], m.y); },
  dr_trans_two: (q, it) => { const m = moved(q), [p] = pts(last(it)); near(p[0], m.x); near(p[1], m.y); near(val(row(it, 0).split(' is ')[1] || rhs(row(it, 0))), row(it, 0).includes('y coord') ? m.y : m.x); },
  // the words are turned back into a map and tried on a test curve
  dr_trans_describe: (q, it) => { const s = eqn(q.split('onto the curve with equation ')[1]), F = (z) => Math.exp(z / 3) + z, m = s.match(INSIDE), g = (x) => fn(s.replace(m[0], 'u'))(F(fn(m[1])(x))), w = it.scheme.map((r) => r[1]).join(' '); let to; if (/translation/.test(w)) { const v = vec(w.match(/\(-?[\d/]+, -?[\d/]+\)/)[0]); to = (x, y) => [x + v[0], y + v[1]]; } else if (/reflection/.test(w)) to = /x-axis/.test(w) ? (x, y) => [x, -y] : (x, y) => [-x, y]; else { const k = val(w.match(/scale factor (\S+)/)[1]); to = /parallel to the x-axis/.test(w) ? (x, y) => [k * x, y] : (x, y) => [x, k * y]; } [-1.2, 0.4, 2.1].forEach((x) => { const p = to(x, F(x)); near(g(p[0]), p[1]); }); },
  dr_trans_equation: (q, it) => { const f = fn(eqn(q)), v = vec(q.match(/vector (\(.+?\)) */)[1]); [0, 1].forEach((i) => alike((x) => f(x - v[0]) + v[1], fn(rhs(row(it, i))))); },

  dr_pf_constants: (q, it) => { const [l, r] = line(q).split(' ≡ '), A = val(rhs(row(it, 1))), B = val(rhs(row(it, 2))); alike(fn(l), (x) => at(r)({ x, A, B })); },
  dr_pf_repeated: (q, it) => { const [l, r] = line(q).split(' ≡ '), A = val(rhs(row(it, 1))), B = val(rhs(row(it, 2))); alike(fn(l), (x) => at(r)({ x, A, B })); },
  dr_pf_factorise: (q, it) => { alike(fn(line(q)), fn(last(it))); assert.match(last(it), /^-?\d+\/\(x( [+-] \d+)?\) [+-] \d+\/\(x( [+-] \d+)?\)$|^-?\d+\/\(?x\)? [+-] \d+\/\(.+\)$/); },
  dr_pf_improper: (q, it) => alike(fn(line(q)), fn(last(it))),

  dr_circle_read: (q, it) => { const c = circle(line(q)); vecs(pts(row(it, 0))[0], c.c); near(val(row(it, 1).replace('radius ', '')), c.r); },
  dr_circle_complete: (q, it) => { const c = circle(line(q)), m = circle(row(it, 0)); vecs(pts(row(it, 1))[0], c.c); near(val(last(it).replace('radius ', '')), c.r); near(m.r, c.r); vecs(m.c, c.c); },
  dr_circle_write: (q, it) => { const c = circle(last(it)); vecs(c.c, pts(q)[0]); near(c.r, val(q.match(/radius (\S+)/)[1])); },
  dr_circle_diameter: (q, it) => { const c = circle(last(it)), [a, b] = pts(q), g = gap(last(it)).f; [a, b].forEach(([x, y]) => near(g({ x, y }), 0)); near(2 * c.r, Math.hypot(a[0] - b[0], a[1] - b[1])); vecs(pts(row(it, 0))[0], c.c); },
  dr_circle_tangent: (q, it) => { const [c, p] = pts(q), m = val(last(it).split(' is ')[1]), r = Math.hypot(p[0] - c[0], p[1] - c[1]); [-3, 2].forEach((u) => assert.ok(Math.hypot(p[0] + u - c[0], p[1] + m * u - c[1]) > r)); near((p[0] - c[0]) + m * (p[1] - c[1]), 0); }, // nowhere else on the tangent is as close to the centre

  dr_para_point: (q, it) => { const [x, y] = para(q), t = val(q.match(/where t = (\S+)$/)[1]), [p] = pts(last(it)); near(x(t), p[0]); near(y(t), p[1]); near(val(rhs(row(it, 0))), row(it, 0)[0] === 'x' ? p[0] : p[1]); },
  dr_para_axis: (q, it) => { const [x, y] = para(q), onY = /crosses the y-axis/.test(q), ts = roots(onY ? x : y).filter((t) => !/t > 0|t ≥ 0/.test(q) || t > 0), ps = pts(last(it)); assert.equal(ps.length, ts.length); ts.forEach((t) => assert.ok(ps.some((p) => Math.hypot(p[0] - x(t), p[1] - y(t)) < 1e-6), t)); },
  dr_para_cartesian: (q, it) => { const [x, y] = para(q), f = fn(rhs(last(it))); alike((t) => f(x(t)), y); },
  dr_para_circle: (q, it) => { const [x, y] = para(q), g = gap(last(it)).f; [0.2, 1.1, 2.9, 4.4, 6].forEach((t) => near(g({ x: x(t), y: y(t) }), 0)); },

  dr_pm_position: (q, it) => { const [x, y] = para(q), t = val(q.match(/when t = (\S+)$/)[1]), [p] = pts(last(it)); near(x(t), p[0]); near(y(t), p[1]); },
  dr_pm_speed: (q, it) => { const [x, y] = para(q); near(val(last(it).match(/^[^ ]+/)[0]), Math.hypot(x(3) - x(2), y(3) - y(2))); },
  dr_pm_land: (q, it) => { const [x, y] = para(q), t = roots(y).filter((z) => z > 1e-6); assert.equal(t.length, 1); near(val(rhs(row(it, 1))), t[0]); near(val(last(it).split(' ')[0]), x(t[0])); },
  dr_pm_highest: (q, it) => { const [, y] = para(q), t = best(y, 0, 60); near(val(rhs(row(it, 1))), t, 1e-5); near(val(last(it).split(' ')[0]), y(t)); near(d(y, val(rhs(row(it, 1)))), 0, 1e-5); },
  dr_pm_path: (q, it) => { const [x, y] = para(q), f = fn(rhs(last(it))); alike((t) => f(x(t)), y); }
};
function vecs(a, b) { near(a[0], b[0]); near(a[1], b[1]); }
