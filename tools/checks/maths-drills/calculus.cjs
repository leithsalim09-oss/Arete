// Pure drills on calculus, numerical methods and vectors (tools/bankgen/t_drill4.py), worked out from the printed words
const { assert, read, val, fn, at, gap, eq1, vec, pts, near, same, vnear, rounds, sig3, alike, E2, d, dd, area, roots, best, dot, size, plus, integral, eqn, row, last, rhs, DEG } = require('./read.cjs');
const line = (q, i = 1) => q.split('\n')[i];
const P = [0.31, 0.62, 0.97, 1.27, 1.83, 2.41, 3.7, 5.3]; // where most functions have a value
const low = (f) => (x) => { const y = f(x); return Math.abs(y) > 2000 ? NaN : y; }; // too close to an asymptote for small steps
const noC = (s) => { assert.ok(s.endsWith(' + c'), 'no + c'); return s.slice(0, -4); };
const whole = (s) => s.match(/∫ (.+) d[a-z]$/)[1];
/** the answer goes back to the question when it is differentiated */
const undo = (q, it, s = q.split('\n').filter((l) => l.startsWith('∫ '))[0]) => alike(low((x) => d(fn(noC(last(it))), x)), low(fn(whole(s))), 1e-6, P);
/** two functions that differ only by a constant */
const shifted = (f, g, xs = P) => { const k = f(xs[2]) - g(xs[2]); alike(f, (x) => g(x) + k, 1e-6, xs); };
const derive = (q, it) => alike((x) => d(fn(eqn(q)), x), fn(rhs(last(it))), 1e-6, P);
const F = (q) => fn(q.match(/f\(x\) = ([^\n]+)/)[1]);
const lineOK = (s, m, p) => { const g = gap(s.replace(/\(\((-?\d+\/\d+)\)\)/, '($1)')).f, y = (x) => { const c = g({ x, y: 0 }); return -c / (g({ x, y: 1 }) - c); }; near(y(p[0]), p[1]); near(y(p[0] + 1) - y(p[0]), m); };
/** dy/dx on the curve gap(x, y) = 0, by nudging x and y */
const slope = (g, e) => { const h = 1e-5, p = (v) => (g({ ...e, [v]: e[v] + h }) - g({ ...e, [v]: e[v] - h })) / (2 * h); return -p('x') / p('y'); };
const para = (q) => ['x', 'y'].map((v) => fn(eqn(q, v)));
/** what a derivative works out as when y follows the chain of small steps of Runge and Kutta: used to solve dy/dx = f(x, y) */
const follow = (f, x, y, X, n = 2000) => { const h = (X - x) / n; for (let i = 0; i < n; i++) { const a = f(x, y), b = f(x + h / 2, y + h * a / 2), c = f(x + h / 2, y + h * b / 2), e = f(x + h, y + h * c); y += h * (a + 2 * b + 2 * c + e) / 6; x += h; } return y; };
const table = (q) => q.split('\n').filter((l) => /^\w \| /.test(l)).map((l) => l.split(' | ').slice(1).map(Number));
const strips = (xs, ys) => xs.slice(1).reduce((s, x, i) => s + (x - xs[i]) * (ys[i] + ys[i + 1]) / 2, 0);
const sumLimit = (q) => { const m = q.match(/lim_\(δx → 0\) Σ_\(x = (\S+)\)\^\((\S+)\) (.+) δx/); return { a: m[1], b: m[2], s: m[3], v: area(fn(m[3]), val(m[1]), val(m[2])) }; };
const iterate = (q) => { const m = q.match(/([a-zθ])_\(n \+ 1\) = ([^\n]+)/), f = fn(m[2]), x = +(q.match(new RegExp(m[1] + '_1 = (-?[\\d.]+)')) || [])[1]; return { f, x }; };
const posn = (q, n) => { const m = q.match(new RegExp('the point ' + n + ' has position vector (.+?)(?: and the point|\\n|$)')); return vec(m[1]); };
const three = (q) => q.match(/position vectors (.+?), (.+?) and (.+?) respectively/).slice(1).map(vec);
const AB = (q, n) => vec(q.match(new RegExp('vec\\(' + n + '\\) = (.+?)(?: and vec|,| and|\\n|$)'))[1]);
const newtons = (f, x) => x - f(x) / d(f, x);
const change = (it, f, a, b) => { const m = row(it, /uses/.test(row(it, 0)) ? 1 : 0), v = [...m.matchAll(/ = (-?\d[\d.]*)(?= |$|,)/g)].map((z) => z[1]); return { v, y: [f(a), f(b)] }; };
const flips = (f, a, b) => assert.ok(f(a) * f(b) < 0, 'no change of sign');
const near2 = (s, t) => { const n = s.replace(/^-?0*\.?0*/, '').replace('.', '').length; assert.ok(Math.abs(+s - t) <= Math.abs(t) * 0.6 * 10 ** (1 - n) + 1e-12, s + ' is not ' + t); };

module.exports = {
  dr_def_cross: (q, it) => { const f = fn(eqn(q)), [a, b] = q.match(/from x = (\S+) to x = (\S+) is/).slice(1).map(Number), rs = roots(f), said = row(it, 0).match(/-?[\d/]+(?=$| and)/g).map(val), inside = rs.filter((r) => r > a && r < b); same(said, rs); assert.ok(inside.length < 2); if (inside.length) near(val(last(it).match(/x = (\S+) is/)[1]), inside[0]); else assert.match(last(it), /^none/); },
  dr_def_total: (q, it) => { const f = fn(q.match(/equation y = (.+?), the x-axis/)[1]), [a, b] = q.match(/lines x = (\S+) and x = (\S+)$/).slice(1).map(Number), r = val(row(it, 0).split('x = ')[1]), [I, J] = row(it, 1).split(' are ')[1].split(' and ').map(val); same(roots(f).filter((x) => x > a && x < b), [r]); near(area(f, a, r), I, 1e-5); near(area(f, r, b), J, 1e-5); near(val(last(it)), Math.abs(I) + Math.abs(J)); },
  dr_fp_gradient: (q, it) => { const f = fn(q.match(/equation y = (.+?) and has/)[1]), x = val(q.match(/x-coordinate (\S+)\n/)[1]), g = (h) => (f(x + h) - f(x)) / h; [0, 1].forEach((i) => alike(g, fn(row(it, i)), 1e-6, [0.1, 0.5, 1, -2])); near(val(last(it).split(' is ')[1]), d(f, x)); },
  dr_fp_prove: (q, it) => { const f = fn(rhs(line(q))), D = fn(rhs(line(q, 3))); alike((x) => d(f, x), D); [[0.7, 0.2], [2, -0.5], [-1, 1.3]].forEach(([x, h]) => [row(it, 0).replace('the gradient is ', ''), row(it, 1)].forEach((s) => near(at(s)({ x, h }), (f(x + h) - f(x)) / h))); assert.ok(last(it).endsWith(line(q, 3)) && last(it).includes('h → 0')); },
  dr_second_find: (q, it) => { alike((x) => dd(fn(eqn(q)), x), fn(rhs(last(it))), 1e-5, P); alike((x) => d(fn(eqn(q)), x), fn(rhs(row(it, 0))), 1e-6, P); },
  dr_second_nature: (q, it) => { const f = fn(eqn(q)), x = val(q.match(/where x = (\S+)\n/)[1]), low = f(x + 0.01) > f(x) && f(x - 0.01) > f(x); assert.ok(low || (f(x + 0.01) < f(x) && f(x - 0.01) < f(x))); assert.ok(last(it).endsWith(low ? '> 0, so it is a minimum' : '< 0, so it is a maximum')); near(val(last(it).match(/dx\^2 = (\S+)/)[1]), dd(f, x), 1e-5); },
  dr_second_concave: (q, it) => { const f = fn(eqn(q)), convex = /C is convex/.test(q), [, o, k] = last(it).match(/^x (<|>) (\S+)$/); for (let x = -9.95; x < 10; x += 0.1) assert.equal(o === '>' ? x > val(k) : x < val(k), convex === (f(x + 0.01) + f(x - 0.01) > 2 * f(x)), 'x = ' + x); },

  dr_diff_powers: derive, dr_diff_standard: derive, dr_chain: derive, dr_product: derive, dr_quotient: (q, it) => { derive(q, it); alike((x) => d(fn(eqn(q)), x), fn(row(it, 0)), 1e-6, P); },
  dr_grad_point: (q, it) => { const x = val(q.match(/where x = (\S+)$/)[1]); near(d(fn(eqn(q)), x), val(last(it))); near(fn(rhs(row(it, 0)))(x), val(last(it))); },
  dr_grad_tangent: (q, it) => { const f = fn(eqn(q)), [p] = pts(q); near(f(p[0]), p[1]); lineOK(last(it), d(f, p[0]), p); },
  dr_grad_normal: (q, it) => { const f = fn(eqn(q)), [p] = pts(q), m = d(f, p[0]); near(f(p[0]), p[1]); lineOK(last(it), Math.tan(Math.atan(m) + Math.PI / 2), p); near(val(row(it, 0).split(' is ')[1]), m); },
  dr_rates: (q, it) => { const k = +q.match(/rate of ([\d.]+)/)[1], x0 = +q.match(/when [a-z] = ([\d.]+)/)[1], big = { circle: (r) => Math.PI * r * r, cube: (x) => x ** 3, sphere: (r) => 4 / 3 * Math.PI * r ** 3, square: (x) => x * x }[q.match(/circle|cube|sphere|square/)[0]]; sig3(last(it), d((t) => big(x0 + k * t), 0)); assert.ok(last(it).endsWith(/volume/.test(q) ? 'cm^3 s^(-1)' : 'cm^2 s^(-1)')); near(val(rhs(row(it, 1))), d((t) => big(x0 + k * t), 0), 1e-6); },
  dr_stationary_ln: (q, it) => { const f = fn(eqn(q)); same([val(rhs(last(it)))], roots((x) => d(f, x, 1e-4), 0.05, 30, 3000)); alike((x) => d(f, x), fn(rhs(row(it, 0))), 1e-6, P); },

  dr_param_diff: (q, it) => { const [x, y] = para(q), t = [0.31, 0.62, 0.97, 1.27, 2.2]; alike((z) => d(y, z) / d(x, z), fn(rhs(last(it))), 1e-6, t); const [a, b] = row(it, 0).split(' and ').map((s) => fn(rhs(s))); alike((z) => d(x, z), a, 1e-6, t); alike((z) => d(y, z), b, 1e-6, t); },
  dr_param_gradient: (q, it) => { const [x, y] = para(q), t = val(q.match(/where t = (\S+)$/)[1]); near(val(last(it)), d(y, t) / d(x, t)); near(fn(rhs(row(it, 0)))(t), val(last(it))); },
  dr_implicit_find: (q, it) => { const g = gap(line(q)).f; E2.forEach((e) => { const D = slope(g, e); near(at(rhs(last(it)))({ ...e }), D, 1e-5); near(gap(row(it, 0)).f({ ...e, D }), 0, 1e-5); }); },
  dr_implicit_product: (q, it) => { const g = gap(line(q)).f, [, s, w] = row(it, 0).match(/derivative of (.+?) is (.+)$/), u = at(s), h = 1e-5; E2.forEach((e) => { const D = slope(g, e); near(at(rhs(last(it)))({ ...e }), D, 1e-5); near(gap(row(it, 1)).f({ ...e, D }), 0, 1e-4); near(at(w)({ ...e, D }), (u({ x: e.x + h, y: e.y + D * h }) - u({ x: e.x - h, y: e.y - D * h })) / (2 * h), 1e-5); }); },

  // words into symbols: the sign and the power have to match the sentence
  dr_de_form: (q, it) => { const m = last(it).match(/^d(\w)\/dt = (.+)$/), v = m[1], f = (y) => at(m[2])({ k: 1, [v]: y }), s = line(q); assert.ok(line(q, 0).includes(' ' + v + ' ')); const what = [[/square root of the/, (y) => Math.sqrt(y)], [/inversely proportional to the square/, (y) => 1 / y ** 2], [/inversely proportional/, (y) => 1 / y], [/square of the/, (y) => y * y], [/difference between the temperature and 20/, (y) => y - 20], [/have not heard/, (y) => 900 - y], [/proportional to the/, (y) => y]].find((w) => w[0].test(s))[1]; const sign = /decrease/.test(s) ? -1 : 1; [30, 64, 121].forEach((y) => near(f(y), sign * what(y))); },
  dr_de_constant: (q, it) => { const [, v, s] = q.match(/d(\w)\/dt = (.+)/), [, x, w, r] = q.match(/When \w = (\S+), \w is (\w+) at a rate of (\S+) per/); near(at(s)({ k: val(rhs(last(it))), [v]: +x }), (w === 'decreasing' ? -1 : 1) * val(r)); },
  dr_de_verify: (q, it) => { const f = fn(q.match(/that y = (.+?) satisfies/)[1]), g = gap(line(q)).f; P.slice(0, 5).forEach((x) => { const D = d(f, x); near(fn(rhs(row(it, 0)))(x), D); near(g({ x, y: f(x), D }), 0, 1e-5); }); last(it).replace(', as required', '').split(' = ').forEach((s, i, a) => P.forEach((x) => { const v = (z) => at(z)({ x, y: f(x), D: d(f, x) }); near(v(s), v(a[0]), 1e-6); })); },
  dr_de_connect: (q, it) => { const w = q.match(/V = (.+?) cm\^3/), b = q.match(/base of area (\d+) cm/), V = w ? fn(w[1]) : (h) => +b[1] * h, r = +q.match(/rate of (\S+) cm/)[1] * (/decreasing/.test(q) ? -1 : 1); [1.5, 4, 9].forEach((h) => { near(at(rhs(last(it)))({ h }), r / d(V, h)); near(at(rhs(row(it, 1)))({ h }), r / d(V, h)); }); },

  dr_ftc_curve: (q, it) => { const g = fn(q.match(/dy\/dx = (.+?) and/)[1]), [p] = pts(q), f = fn(rhs(last(it))); near(f(p[0]), p[1]); alike((x) => d(f, x), g); },
  dr_ftc_reverse: (q, it) => { const [, s, w] = q.match(/Differentiate (.+?) with respect to x\.\nHence find ∫ (.+) dx$/); alike((x) => d(fn(s), x), fn(row(it, 0)), 1e-6, P.slice(0, 5)); alike((x) => d(fn(noC(last(it))), x), fn(w), 1e-6, P.slice(0, 5)); },
  dr_ftc_limit: (q, it) => { const [, a, s, t] = q.match(/∫_\((\S+)\)\^\(k\) (.+?) dx = (\S+)\n/), k = val(rhs(last(it))); assert.ok(k > +a); near(area(fn(s), +a, k), val(t)); near(eq1(row(it, 0))(k), 0); },
  dr_ftc_f: (q, it) => { const [, s, a, y, b] = q.match(/f'\(x\) = (.+?) and f\((\S+)\) = (\S+), find the value of f\((\S+)\)/); near(val(last(it)), +y + area(fn(s), +a, +b)); near(val(rhs(row(it, 0))), area(fn(s), +a, +b)); },

  dr_int_powers: undo, dr_int_standard: undo, dr_int_bracket: undo,
  dr_int_trig: (q, it) => { undo(q, it); const p = row(it, 0).split(' = ').map(fn); alike(p[0], p[1], 1e-6, P); },

  dr_def_value: (q, it) => { const m = integral(q); near(val(last(it)), area(m.f, val(m.a), val(m.b))); near(val(row(it, 1)), val(last(it))); alike((x) => d(fn(row(it, 0)), x), m.f); },
  dr_def_area: (q, it) => { const f = fn(eqn(q)), r = roots(f); same([...row(it, 0).matchAll(/x = (\S+)/g)].map((m) => val(m[1])), r); near(val(last(it)), Math.abs(area(f, r[0], r[1]))); alike((x) => d(fn(row(it, 1).split(' between')[0]), x), f); },
  dr_def_line: (q, it) => { const [, c, l] = q.match(/equation y = (.+?) and the line with equation y = (.+?) meet/), f = (x) => fn(l)(x) - fn(c)(x), r = roots(f); same([...q.matchAll(/x = (\S+)/g)].map((m) => val(m[1])), r); near(val(last(it)), area((x) => Math.abs(f(x)), r[0], r[1])); const s = Math.sign(f((r[0] + r[1]) / 2)); alike(integral(row(it, 0)).f, (x) => s * f(x)); },
  dr_def_property: (q, it) => { const m = q.match(/∫_\((\S+)\)\^\((\S+)\) f\(x\) dx = (\S+),/), [a, b, v] = m.slice(1).map(val), s = line(q).match(/ \((.+)\) dx/)[1].replace('f(x)', 'u'); near(val(last(it)), area((x) => at(s)({ u: v / (b - a) + (x - (a + b) / 2) }), a, b)); }, // tried on a straight line with the right area
  dr_def_below: (q, it) => { const [, s, a, b, m] = q.match(/equation y = (.+?), the x-axis and the lines x = (\S+) and x = (\S+)\n.+at x = (\S+) only/), f = fn(s); same(roots(f, +a - 1e-3, +b + 1e-3).filter((x) => x > +a - 1e-6), [+m]); near(val(last(it)), area((x) => Math.abs(f(x)), +a, +m) + area((x) => Math.abs(f(x)), +m, +b)); near(val(rhs(row(it, 0))), area(f, +a, +m)); near(val(rhs(row(it, 1))), area(f, +m, +b)); },

  dr_lim_write: (q, it) => { const s = sumLimit(q), m = integral(last(it)); assert.deepEqual([m.a, m.b, m.s], [s.a, s.b, s.s]); },
  dr_lim_value: (q, it) => { const s = sumLimit(q); near(val(last(it)), s.v, 1e-5); alike((x) => d(fn(row(it, 1)), x), fn(s.s), 1e-6, P); },
  dr_lim_exact: (q, it) => { const s = sumLimit(q); near(val(last(it)), s.v, 1e-5); alike((x) => d(fn(row(it, 1)), x), fn(s.s), 1e-6, P); },
  dr_lim_strip: (q, it) => { const [, s, a, b] = q.match(/equation y = (.+?), the x-axis and the lines x = (\S+) and x = (\S+)\n/); near(val(last(it)), area(fn(s), +a, +b)); },

  // a substitution is right when putting u back gives the old integral
  dr_subst_dx: (q, it) => { const [, u, s] = q.match(/substitution u = (.+?) is used to find ∫ (.+) dx\n/), U = fn(u), g = fn(whole(last(it))); alike((x) => g(U(x)) * d(U, x), fn(s), 1e-6, P); alike((x) => d(U, x), fn(rhs(row(it, 0))), 1e-6, P); },
  dr_subst_find: subst, dr_subst_trig: subst, dr_subst_exp: subst,
  dr_subst_limits: (q, it) => { const U = fn(q.match(/substitution u = (.+?) is used/)[1]), m = integral(q), [a, b] = last(it).split('limits are ')[1].split(' and ').map(val); near(U(val(m.a)), a); near(U(val(m.b)), b); },

  dr_pfint_given: (q, it) => { const [l, r] = line(q).split(' ≡ '); alike(fn(l), fn(r)); alike((x) => d(fn(noC(last(it))), x), fn(l), 1e-6, P); },
  dr_pfint_find: (q, it) => { undo(q, it); alike(fn(row(it, 0)), fn(whole(line(q)))); },
  dr_pfint_definite: (q, it) => { const [l, r] = line(q).split(' ≡ '), m = integral(q.split('\n')[2]); alike(fn(l), fn(r)); near(val(last(it)), area(m.f, val(m.a), val(m.b)), 1e-6); near(val(row(it, 1)), val(last(it))); },
  dr_pfint_log: (q, it) => { const m = integral(q); near(val(last(it)), area(m.f, val(m.a), val(m.b)), 1e-6); near(val(row(it, 1)), val(last(it))); },

  dr_sep_separate: (q, it) => { const f = at(rhs(line(q))), [a, b] = last(it).split(' = ').map((s) => s.match(/^∫ (.+) d[xy]$/)[1]).map(read); assert.ok(a.vars.every((v) => v === 'y') && b.vars.every((v) => v === 'x')); [[1.3, 2.7], [2.2, 3.1], [0.4, 5]].forEach(([x, y]) => near(b.f({ x }) / a.f({ y }), f({ x, y }))); },
  dr_sep_general: (q, it) => { const f = at(rhs(line(q).split('   ')[0])), g = (x, y) => at(last(it).replace(/ \+ c$/, '').split(' = ')[0])({ y }) - at(last(it).replace(/ \+ c$/, '').split(' = ')[1])({ x }); assert.ok(last(it).endsWith(' + c')); const y = follow((x, z) => f({ x, y: z }), 0.2, 1.1, 0.4); near(g(0.2, 1.1), g(0.4, y), 1e-6); },
  dr_sep_constant: (q, it) => { const [, y, x] = q.match(/that y = (\S+) when x = (\S+),/); near(gap(line(q)).f({ x: val(x), y: val(y), c: val(rhs(last(it))) }), 0); },
  dr_sep_growth: (q, it) => { const [, v, k] = q.match(/d(\w)\/dt = (-?[\d.]+)/), a = +q.match(new RegExp(v + ' = (\\d+) when t = 0'))[1], f = fn(rhs(last(it))); near(f(0), a); [1, 6].forEach((t) => near(f(t), follow((_, y) => +k * y, 0, a, t), 1e-6)); assert.ok(last(it).startsWith(v + ' = ')); },

  dr_parts_find: parts, dr_parts_ln: parts,
  dr_parts_definite: (q, it) => { const m = integral(q); near(val(last(it)), area(m.f, val(m.a), val(m.b)), 1e-6); alike((x) => d(fn(row(it, 0)), x), m.f, 1e-6, P); },
  dr_parts_choose: (q, it) => { const s = whole(line(q)), [u, du] = row(it, 0).split(' and ').map(rhs).map(fn), v = fn(rhs(row(it, 1))); alike((x) => d(u, x), du, 1e-6, P); alike((x) => u(x) * d(v, x), fn(s), 1e-6, P); assert.equal(/ln/.test(s), /ln/.test(row(it, 0))); },

  dr_root_show: (q, it) => { const f = F(q), [a, b] = q.match(/between (\S+) and (\S+)$/).slice(1).map(Number); flips(f, a, b); const v = change(it, f, a, b); sig3(v.v[0], v.y[0]); sig3(v.v[1], v.y[1]); assert.match(last(it), /change of sign and f is continuous/); if (/sin|cos/.test(q)) assert.match(q, /radians/); },
  dr_root_accuracy: (q, it) => { const f = F(q), r = q.match(/α = (\S+) to (\d) decimal/), [a, b] = row(it, 0).match(/uses (\S+) and (\S+)/).slice(1).map(Number), h = 0.5 * 10 ** -r[2]; near(b - a, 2 * h); near((a + b) / 2, +r[1]); assert.equal(r[1].split('.')[1].length, +r[2]); flips(f, a, b); const v = change(it, f, a, b); near2(v.v[0], v.y[0]); near2(v.v[1], v.y[1]); },
  dr_root_fail: (q, it) => { const f = F(q), [a, b] = q.match(/between x = (\S+) and x = (\S+)$/).slice(1).map(Number), k = val(last(it).split('x = ')[1]); flips(f, a, b); assert.ok(a < k && k < b); assert.ok(f(k - 1e-9) * f(k + 1e-9) < 0 && Math.abs(f(k + 1e-9)) > 1e6); assert.equal(roots(f, a, b).length, 0); },
  dr_root_missed: (q, it) => { const f = F(q), [a, b] = q.match(/between x = (\S+) and x = (\S+)\n/).slice(1).map(Number), m = +q.match(/finding f\((\S+)\)/)[1]; assert.ok(f(a) > 0 && f(b) > 0 && f(m) < 0 && a < m && m < b); near(val(rhs(row(it, 0))), f(m)); },

  dr_iter_run: (q, it) => { const { f, x } = iterate(q); [0, 1].forEach((i) => assert.equal(rounds(rhs(row(it, i)), i ? f(f(x)) : f(x)), 4)); },
  dr_iter_rearrange: (q, it) => { const f = eq1(line(q)), g = eq1(line(q, 3)), r = roots(f, 0.05, 30); assert.ok(r.length); r.forEach((x) => near(g(x), 0, 1e-5)); r.forEach((x) => near(eq1(row(it, 0))(x), 0, 1e-5)); assert.ok(last(it).startsWith(line(q, 3))); },
  dr_iter_root: (q, it) => { const { f, x } = iterate(q); let z = x; for (let i = 0; i < 500; i++) z = f(z); assert.equal(rounds(last(it), z), +q.match(/to (\d) decimal/)[1]); near(f(z), z); },
  dr_iter_equation: (q, it) => { const { f } = iterate(q), g = eq1(line(q, 3)), r = roots((x) => f(x) - x, 0.05, 30); assert.ok(r.length); r.forEach((x) => near(g(x), 0, 1e-5)); row(it, 0).split(', so ').forEach((s) => r.forEach((x) => near(eq1(s)(x), 0, 1e-5))); assert.ok(last(it).startsWith(line(q, 3))); },
  dr_iter_diagram: (q, it) => { const g = +q.match(/y = g\(x\) is (\S+)\n/)[1], x = [1e-3]; for (let i = 0; i < 40; i++) x.push(g * x[i]); assert.equal(/^it converges/.test(row(it, 0)), Math.abs(x[40]) < Math.abs(x[0])); assert.equal(/staircase/.test(row(it, 1)), x[1] * x[0] > 0); assert.equal(/is between/.test(row(it, 0)), Math.abs(g) < 1); }, // swaps side of the root each time: a cobweb

  dr_nr_once: (q, it) => { const f = F(q), x = +q.match(/Taking (\S+) as/)[1]; assert.equal(rounds(last(it), newtons(f, x)), 3); alike((z) => d(f, z), fn(rhs(row(it, 0))), 1e-6, P); },
  dr_nr_formula: (q, it) => { const f = F(q), g = fn(rhs(q)); alike((x) => newtons(f, x), g, 1e-6, P); alike((z) => d(f, z), fn(rhs(row(it, 0))), 1e-6, P); assert.ok(/x_n/.test(rhs(q)) && !/x(?!_)/.test(rhs(q))); },
  dr_nr_fail: (q, it) => { const f = F(q), x = +q.match(/x_1 = (\S+)$/)[1]; near(d(f, x), 0); alike((z) => d(f, z), fn(row(it, 0).match(/f'\(x\) = (.+?), so/)[1])); assert.ok(Math.abs(f(x)) > 1e-9, 'already a root'); },
  dr_nr_twice: (q, it) => { const f = F(q), x = +q.match(/x_1 = (\S+) as/)[1], a = newtons(f, x); assert.equal(rounds(rhs(row(it, 1)), a), 4); assert.equal(rounds(rhs(last(it)), newtons(f, a)), 4); alike((z) => d(f, z), fn(rhs(row(it, 0))), 1e-6, P); },

  dr_trap_table: (q, it) => { const [x, y] = table(q), t = strips(x, y); assert.equal(x.length, y.length); near(val(q.match(/x = (\S+) and x = /)[1]), x[0]); near(val(q.match(/ and x = ([\d.]+),/)[1]), x[x.length - 1]); sig3(last(it), t); near(val(row(it, 1)), t); },
  dr_trap_function: (q, it) => { const m = integral(q), n = +q.match(/with (\d+) strips/)[1], [a, b] = [val(m.a), val(m.b)], x = Array.from({ length: n + 1 }, (_, i) => a + (b - a) * i / n); sig3(last(it), strips(x, x.map(m.f))); row(it, 1).split(' are ')[1].split(', ').forEach((s, i) => near(+s, m.f(x[i]), 6e-5)); },
  dr_trap_over: (q, it) => { const [, s, a, b] = q.match(/y = (.+?) between x = (\S+) and x = (\S+)\n/), f = fn(s), [l, r] = [val(a), val(b)], x = [0, 1, 2, 3, 4].map((i) => l + (r - l) * i / 4), over = strips(x, x.map(f)) > area(f, l, r); assert.equal(/^an overestimate/.test(last(it)), over); assert.equal(/convex/.test(last(it)), over); assert.equal(/above the curve/.test(last(it)), over); },
  dr_trap_error: (q, it) => { const [, e, x] = q.match(/gives (\S+) as .+ is (\S+)\n/), t = 100 * Math.abs(+e - val(x)) / val(x); assert.equal(rounds(last(it), t), 2); near(val(row(it, 0)), t); },
  dr_trap_related: (q, it) => { const [, v, a, b] = q.match(/gives (\S+) as an estimate for ∫_\((\S+)\)\^\((\S+)\)/), s = q.split('\n')[2].match(/ \((.+)\) dx/)[1].replace('f(x)', 'u'), y = +v / (b - a); near(val(last(it)), strips([+a, (+a + +b) / 2, +b], [y - 1, y, y + 1].map((u) => at(s)({ u })))); },

  dr_numctx_distance: (q, it) => { const [t, v] = table(q); near(parseFloat(last(it)), strips(t, v)); near(val(row(it, 0)), strips(t, v)); },
  dr_numctx_sign: (q, it) => { const f = fn(rhs(line(q))), [a, b] = q.match(/between t = (\S+) and t = (\S+)$/).slice(1).map(Number); flips(f, a, b); const v = [...row(it, 0).matchAll(/, \w = (-?[\d.]+)/g)].map((m) => m[1]); sig3(v[0], f(a)); sig3(v[1], f(b)); },
  dr_numctx_iterate: (q, it) => { const { f, x } = iterate(q); [0, 1].forEach((i) => assert.equal(rounds(rhs(row(it, i)), i ? f(f(x)) : f(x)), 3)); },
  dr_numctx_newton: (q, it) => { const f = fn(rhs(line(q))), t = +q.match(/Using t = (\S+) as/)[1]; sig3(rhs(last(it)), newtons(f, t)); alike((x) => d(f, x), fn(rhs(row(it, 0))), 1e-6, P); assert.ok(Math.abs(f(+rhs(last(it)))) < Math.abs(f(t)), 'not closer'); },

  dr_vecs_combine: (q, it) => { const [, a, b, s] = q.match(/a = (.+?) and b = (.+?), find (.+)$/), A = vec(a), B = vec(b), n = Math.max(A.length, B.length); vnear(vec(last(it)), Array.from({ length: n }, (_, i) => at(s)({ a: A[i], b: B[i] }))); vnear(vec(row(it, 0)), vec(last(it))); },
  dr_vecs_between: (q, it) => { const [a, b] = q.match(/\([^)]*,[^)]*\)/g).map(vec); vnear(plus(a, vec(last(it))), b); },
  dr_vecs_parallel: (q, it) => { const [, a, b] = q.match(/vectors (.+?) and (.+?) are parallel/), p = rhs(last(it)), A = vec(a), B = vec(b.replace('p', '(' + p + ')')); near(Math.abs(dot(A, B)), size(A) * size(B)); assert.equal(dot(A, B) > 0, val(row(it, 0).match(/is (\S+) times/)[1]) > 0); },
  dr_vecs_condition: (q, it) => { const [, a, b] = q.match(/a = (.+?) and b = (.+)\n/), k = val(rhs(last(it))), r = plus(vec(a), vec(b), 1, k), i = q.endsWith('i') ? 1 : 0; near(r[i], 0); assert.ok(Math.abs(r[1 - i]) > 1e-9, 'zero vector'); vnear(vec(row(it, 0).split(' = ')[1].replace(/([+-]) (\d*)k/g, (_, s, m) => s + ' ' + (m || 1) + ' × (' + k + ')')), r); },

  dr_vecs_size: (q, it) => near(val(last(it)), size(vec(q.match(/vector (.+)$/)[1]))),
  dr_vecs_unit: (q, it) => { const v = vec(q.match(/direction of (.+)$/)[1]), u = vec(last(it)); near(size(u), 1); near(dot(u, v), size(v)); },
  dr_vecs_angle: (q, it) => { const [x, y] = vec(q.match(/vector (.+?) and the/)[1]); assert.equal(rounds(last(it), Math.acos(x / Math.hypot(x, y)) / DEG), 1); },
  dr_vecs_scale: (q, it) => { const [, n, s] = q.match(/magnitude (\S+) in the direction of (.+)$/), v = vec(s), u = vec(last(it)); near(size(u), +n); near(dot(u, v), size(v) * n); },
  dr_vecs_unknown: (q, it) => { const [, s, m] = q.match(/vector (.+?) has magnitude (\S+) and/), p = rhs(last(it)); assert.ok(+p > 0); near(size(vec(s.replace('p', p))), val(m)); },

  // the letters a and b are given real vectors, and the triangle is drawn
  dr_geom_midpoint: (q, it) => { const O = [0, 0], A = [3, 1], B = [-1, 4], pt = { O, A, B }, [, m1, m2] = q.match(/midpoint of (\w)(\w)/); pt.M = plus(pt[m1], pt[m2], 0.5, 0.5); const [, s, e] = q.match(/Find vec\((\w)(\w)\)/); [0, 1].forEach((i) => vnear([0, 1].map((j) => at(row(it, i))({ a: A[j], b: B[j] })), plus(pt[e], pt[s], 1, -1))); },
  dr_geom_ratio: (q, it) => { const e = [{ a: 3, b: -1 }, { a: 1, b: 4 }], [, a, b, m, n] = q.match(/vec\(OA\) = (.+?) and vec\(OB\) = (.+?)\n.+AP : PB = (\d+) : (\d+)/), A = e.map(at(a)), B = e.map(at(b)), p = e.map(at(last(it))); vnear(plus(p, A, n, -n), plus(B, p, m, -m)); vnear(e.map(at(row(it, 1))), p); assert.ok(m * n > 0); },
  dr_geom_parallelogram: (q, it) => { const A = AB(q, 'OA'), C = AB(q, 'OC'), O = A.map(() => 0), pt = { O, A, C, B: plus(A, C) }, [, s, e] = q.match(/Find vec\((\w)(\w)\)/); vnear(vec(last(it)), plus(pt[e], pt[s], 1, -1)); },
  dr_geom_solve: (q, it) => { const [, a, b, c] = q.match(/p\((.+?)\) \+ q\((.+?)\) = (.+)\n/).map((s, i) => (i ? vec(s) : s)), [p, k] = [1, 2].map((i) => val(rhs(row(it, i)))); vnear(plus(a, b, p, k), c); row(it, 0).split(' and ').forEach((s) => near(gap(s).f({ p, q: k }), 0)); },

  dr_pos_distance: (q, it) => { near(val(last(it)), size(plus(posn(q, 'B'), posn(q, 'A'), 1, -1))); near(val(row(it, 1)), val(last(it))); },
  dr_pos_midpoint: (q, it) => { const m = vec(last(it)), [a, b] = ['A', 'B'].map((n) => posn(q, n)); vnear(plus(m, a, 1, -1), plus(b, m, 1, -1)); vnear(vec(row(it, 0)), m); },
  dr_pos_end: (q, it) => vnear(plus(vec(last(it)), posn(q, 'A'), 1, -1), AB(q, 'AB')),
  dr_pos_parallelogram: (q, it) => { const [a, b, c] = three(q), D = vec(last(it)); vnear(plus(a, c), plus(b, D)); }, // the diagonals share a midpoint
  dr_pos_ratio: (q, it) => { const [a, b] = ['A', 'B'].map((n) => posn(q, n)), k = +q.match(/AP = (\d+)PB/)[1], p = vec(last(it)), u = plus(p, a, 1, -1), w = plus(b, p, 1, -1); near(size(u), k * size(w)); near(size(u) + size(w), size(plus(b, a, 1, -1))); },

  dr_line_collinear: (q, it) => { const [a, b, c] = three(q), [ab, bc, ac] = [[a, b], [b, c], [a, c]].map(([s, e]) => plus(e, s, 1, -1)); near(size(ab) + size(bc), size(ac)); const [m, n] = row(it, 0).split(' and vec').map((s) => vec(s.split(' = ')[1])); vnear(m, ab); vnear(n, bc); vnear(ab.map((x) => x * +last(it).match(/= (\d+)vec/)[1]), bc); },
  dr_tri3_angle: (q, it) => { const u = AB(q, 'AB'), v = AB(q, 'AC'); assert.equal(rounds(last(it), Math.acos(dot(u, v) / size(u) / size(v)) / DEG), 1); near(Math.acos(val(rhs(row(it, 1)))), Math.acos(dot(u, v) / size(u) / size(v))); },
  dr_tri3_type: (q, it) => { const u = AB(q, 'AB'), v = AB(q, 'AC'), w = plus(v, u, 1, -1), s = [u, v, w].map((x) => dot(x, x)).sort((a, b) => a - b); assert.deepEqual(row(it, 0).match(/= \d+/g).map((z) => +z.slice(2)), [u, v, w].map((x) => dot(x, x))); if (/right-angled/.test(q)) { near(s[0] + s[1], s[2]); near(val(last(it).split(' = ')[0]), s[2]); near(val(last(it).split(' = ')[1].split(',')[0]), s[2]); } else { near(dot(u, u), dot(v, v)); assert.ok(last(it).startsWith('AB = AC')); } },
  dr_mech_resultant: (q, it) => { const [a, b] = [...q.matchAll(/F_\d = \((.+?)\) N/g)].map((m) => vec(m[1])); sig3(last(it), size(plus(a, b))); vnear(vec(row(it, 0).split(' is ')[1]), plus(a, b)); },
  dr_mech_newton: (q, it) => { const F2 = vec(q.match(/force of \((.+?)\) N/)[1]), m = +q.match(/mass (\S+) kg/)[1], a = vec(row(it, 1).match(/\((.+)\) m s/)[1]); vnear(a.map((x) => x * m), F2); sig3(last(it), size(F2) / m); },
  dr_mech_position: (q, it) => { const v = vec(q.match(/velocity \((.+?)\) m/)[1]), r = vec(q.match(/vector is \((.+?)\) m/)[1]), t = +q.match(/when t = (\d+) seconds/)[1]; let p = r; for (let i = 0; i < t; i++) p = plus(p, v); vnear(vec(last(it).match(/\((.+)\) m/)[1]), p); },
  dr_mech_shortest: (q, it) => { const f = fn(q.match(/d\^2 = (.+)/)[1]), t = best((z) => -f(z), 0, 50); near(val(rhs(row(it, 1))), t, 1e-5); near(val(last(it).replace(/ m$/, '')), Math.sqrt(f(t))); alike(f, fn(row(it, 0))); }
};
function subst(q, it) { const U = fn(q.match(/substitution u = (.+?) to find/)[1]), s = whole(line(q)), g = fn(whole(row(it, 0))), xs = P.slice(0, 5); alike((x) => g(U(x)) * d(U, x), fn(s), 1e-6, xs); alike((x) => d(fn(noC(last(it))), x), fn(s), 1e-6, xs); shifted((x) => fn(row(it, 1))(U(x)), fn(noC(last(it))), xs); }
function parts(q, it) { undo(q, it); const m = row(it, 0).match(/^(.+) ([+-]) ∫ (.+) dx$/), uv = fn(m[1]), w = fn(m[3]); alike((x) => d(uv, x) + (m[2] === '+' ? 1 : -1) * w(x), fn(whole(line(q))), 1e-6, P); }
