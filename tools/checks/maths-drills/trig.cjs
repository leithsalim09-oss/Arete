// Pure drills on sequences, trigonometry, exponentials and logs (tools/bankgen/t_drill3.py), worked out from the printed words
const { assert, val, fn, at, eq1, near, same, rounds, sig3, alike, d, roots, best, row, last, rhs, DEG } = require('./read.cjs');
const line = (q, i = 1) => q.split('\n')[i];
const taylor = (f, n) => { const h = 1e-3, y = (k) => f(k * h); return n === 0 ? f(0) : n === 1 ? d(f, 0, h) : (-y(2) + 16 * y(1) - 30 * y(0) + 16 * y(-1) - y(-2)) / (24 * h * h); }; // the x^n coefficient, for n up to 2
const coefs = (f, n) => { const pick = Array.from({ length: n + 1 }, (_, i) => Math.cos(Math.PI * (i + 0.5) / (n + 1))), A = pick.map((x) => [...Array.from({ length: n + 1 }, (_, k) => x ** k), f(x)]); for (let i = 0; i <= n; i++) { let p = i; for (let r = i; r <= n; r++) if (Math.abs(A[r][i]) > Math.abs(A[p][i])) p = r; [A[i], A[p]] = [A[p], A[i]]; for (let r = 0; r <= n; r++) if (r !== i) { const m = A[r][i] / A[i][i]; A[r] = A[r].map((v, c) => v - m * A[i][c]); } } return A.map((r, i) => r[n + 1] / r[i]); };
const upTo2 = (it, i, f) => { const g = fn(row(it, i)); [0, 1, 2].forEach((n) => near(taylor(g, n), taylor(f, n), 1e-5)); }; // same start to both expansions
const sums = (s) => { const m = s.match(/Σ_\(r = (-?\d+)\)\^\((\d+)\) (.+)/), f = fn(m[3]); let t = 0; for (let r = +m[1]; r <= +m[2]; r++) t += f(r); return { t, n: +m[2] - m[1] + 1, f }; };
/** the terms of u_(n + 1) = ... */
const terms = (q, n) => { const s = q.match(/[uP]_\(n \+ 1\) = (.+?)   [uP]_1 = (\S+)/), f = fn(s[1]), out = [val(s[2])]; while (out.length < n) out.push(f(out[out.length - 1])); return out; };
const nthOf = (s) => ({ first: 1, second: 2, third: 3, fourth: 4, fifth: 5, sixth: 6 })[s] || parseInt(s, 10);
const count = (a, step, n) => { let s = 0, u = a; for (let i = 0; i < n; i++) { s += u; u = step(u); } return { s, u }; };
/** solve "lhs = rhs" for an angle: every answer in the range the question gives, in degrees */
const solve = (q, s) => { const [, lo, , hi] = q.match(/for (\d+) (≤|<) x < (\d+)/), g = eq1(s), f = (x) => { const y = g(x * DEG); return Math.abs(y) > 1e4 ? NaN : y; }; return roots(f, +lo, +hi, 7200).filter((x) => x < +hi - 1e-6 && (q.includes(lo + ' ≤') || x > 1e-6)); };
const angles = (s) => [...s.matchAll(/(-?\d+(?:\.\d+)?)°/g)].map((m) => m[1]);
const saysAngles = (texts, truth) => { const a = [...new Set(texts.flatMap(angles))].sort((x, y) => x - y); assert.equal(a.length, truth.length, a + ' / ' + truth); a.forEach((x, i) => { const n = rounds(x, truth[i]); if (Math.abs(+x - truth[i]) > 1e-6) assert.ok(n >= 1, 'not to 1 d.p.'); }); };
const T2 = [0.23, 0.5, 0.94, 1.2, 2.2, 3.7, 5.1];
const small = (s) => fn(s)(1e-3); // an angle close to 0
const model = (q) => { const m = q.match(/modelled by\s+(\S+) = ([^\n]+?)(?:   |, where|\n|$)/); return { y: m[1], s: m[2], f: fn(m[2]) }; };
const third = (q) => q.split('\n').filter((l) => / ≡ /.test(l))[0];
const proved = (q, it) => { const [l, r] = third(q).split(' ≡ '); alike(fn(l), fn(r), 1e-6, T2); row(it, 0).split(' = ').forEach((p) => alike(fn(l), fn(p), 1e-6, T2)); assert.ok(last(it).startsWith(r)); };
const E3 = [{ x: 3, y: 5, a: 2 }, { x: 7, y: 2, a: 3 }, { x: 1.3, y: 11, a: 10 }];
const side = (q, n) => +q.match(new RegExp('\\b' + n + ' = ([\\d.]+) cm'))[1];
const angle = (q, n) => +q.match(new RegExp('angle ' + n + ' = ([\\d.]+)°'))[1];
const tri = (q) => { const b = side(q, 'AB'), c = side(q, 'AC'), A = angle(q, 'BAC') * DEG; return { B: [b, 0], C: [c * Math.cos(A), c * Math.sin(A)] }; }; // drawn with A at the origin
const sector = (q) => q.match(/radius (\S+) cm and angle (\S+) radians/).slice(1).map(Number);
const ap = (q) => [+q.match(/first term (-?\d+)/)[1], +q.match(/common difference (-?\d+)/)[1]];
const gp = (q) => [val(q.match(/first term (\S+)/)[1]), val((q.match(/common ratio (-?\d\S*)/) || [0, '0'])[1])];
const money = (s) => s.replace(/£/g, '');

module.exports = {
  dr_bin_first: (q, it) => { const f = fn(line(q)); upTo2(it, 2, f); near(taylor(fn(row(it, 1)), 1), taylor(f, 1), 1e-5); },
  dr_bin_coefficient: (q, it) => { const s = q.split('\n')[1], n = +s.match(/\^(\d+)$/)[1], k = +q.match(/of x\^(\d+)/)[1]; near(val(last(it)), coefs(fn(s), n)[k], 1e-6); },
  dr_bin_unknown: (q, it) => { const m = q.match(/of (\(1 \+ kx\)\^\d+), where/)[1], k = val(rhs(last(it))); assert.ok(k > 0); near(taylor((x) => at(m)({ x, k }), 2), val(q.match(/x\^2 is (\S+)/)[1]), 1e-4); near(val(rhs(row(it, 1))), k * k); },
  dr_bin_estimate: (q, it) => { const [, p, s] = q.match(/of (\(1 \+ x\)\^\S+) are (.+)/), x = val(rhs(row(it, 0))), want = val(q.match(/estimate for (\S+)$/)[1]); near(fn(p)(x), want); near(+last(it), fn(s)(x), 1e-12); near(+last(it), want, 0.004); [0, 1, 2].forEach((n) => near(taylor(fn(s), n), taylor(fn(p), n), 1e-5)); },

  dr_seq_terms: (q, it) => { const u = terms(q, 3); near(val(rhs(row(it, 0))), u[1]); near(val(rhs(row(it, 1))), u[2]); },
  dr_seq_sum: (q, it) => { const u = terms(q, 4); near(val(last(it)), u.reduce((a, b) => a + b)); near(val(rhs(row(it, 1))), u[3]); },
  dr_seq_unknown: (q, it) => { const [, s, a] = q.match(/= (.+?)   u_1 = (\S+)/), b = val(q.match(/u_2 = (\S+),/)[1]); near(at(s)({ k: val(rhs(last(it))), u_n: val(a) }), b); },
  dr_seq_order: (q, it) => { const u = terms(q, 13), k = +last(it).split(' ')[1]; for (let i = 0; i + k < 13; i++) near(u[i + k], u[i]); for (let j = 1; j < k; j++) assert.ok(Math.abs(u[j] - u[0]) > 1e-9); [...row(it, 0).matchAll(/u_(\d) = ([^,]+)/g)].forEach((m) => near(val(m[2]), u[m[1] - 1])); },
  dr_seq_increasing: (q, it) => { const f = fn(line(q).split(' = ')[1]), g = fn(rhs(row(it, 0))); for (let n = 1; n < 40; n++) { near(g(n), f(n + 1) - f(n)); assert.equal(f(n + 1) > f(n), /is increasing/.test(last(it))); assert.equal(g(n) > 0, / > 0/.test(last(it))); } },

  dr_sigma_small: (q, it) => { near(val(last(it)), sums(q).t); near(val(row(it, 0)), sums(q).t); },
  dr_sigma_ap: (q, it) => { near(val(last(it)), sums(q).t); near(val(row(it, 0).split(': ')[1]), sums(q).t); },
  dr_sigma_gp: (q, it) => { const s = sums(q); near(val(last(it)), s.t); near(val(row(it, 1)), s.t); near(+row(it, 0).match(/term (\S+)/)[1], s.f(1)); near(+row(it, 0).match(/ratio (\S+)/)[1], s.f(2) / s.f(1)); },
  dr_sigma_write: (q, it) => { const [a, b, c, z] = line(q).split(' + ').filter((t) => t !== '...').map(Number), n = +q.match(/has (\d+) terms/)[1], s = sums(last(it)); assert.equal(s.n, n);[a, b, c].forEach((v, i) => near(s.f(i + 1), v)); near(s.f(n), z); },

  dr_ap_term: (q, it) => { const [a, k] = ap(q), n = +q.match(/the (\d+)th term/)[1]; near(val(last(it)), count(a, (u) => u + k, n - 1).u); },
  dr_ap_sum: (q, it) => { const [a, k] = ap(q), n = +q.match(/first (\d+) terms/)[1]; [0, 1].forEach((i) => near(val(row(it, i)), count(a, (u) => u + k, n).s)); },
  dr_ap_find: (q, it) => { const [, m, x, n, y] = q.match(/The (\d+)th .+? is (\S+) and the (\d+)th term is (\S+)/), k = val(rhs(row(it, 1))), a = val(rhs(last(it))); near(count(a, (u) => u + k, m - 1).u, +x); near(count(a, (u) => u + k, n - 1).u, +y); },
  dr_ap_count: (q, it) => { const [a, b, , z] = line(q).split(' + ').filter((t) => t !== '...').map(Number); let n = 1, u = a; while (u < z) { u += b - a; n++; } assert.equal(u, z); assert.equal(+rhs(last(it)), n); },
  dr_ap_context: (q, it) => { const [a, k, n] = money(q).match(/\d+/g).map(Number); near(+money(last(it)).match(/\d+/)[0], count(a, (u) => u + k, n).s); },

  dr_gp_term: (q, it) => { const [a, r] = gp(q), n = +q.match(/the (\d+)th term/)[1]; near(val(last(it)), count(a, (u) => u * r, n - 1).u); },
  dr_gp_sum: (q, it) => { const [a, r] = gp(q), n = +q.match(/first (\d+) terms/)[1]; [0, 1].forEach((i) => near(val(row(it, i)), count(a, (u) => u * r, n).s)); },
  dr_gp_infinity: (q, it) => { const [a, r] = gp(q); near(val(last(it)), count(a, (u) => u * r, 4000).s); },
  dr_gp_ratio_infinity: (q, it) => { const [a] = gp(q), r = val(rhs(last(it))); assert.ok(Math.abs(r) < 1); near(count(a, (u) => u * r, 4000).s, val(q.match(/infinity (\S+)/)[1])); },
  dr_gp_find: (q, it) => { const [, m, x, n, y] = q.match(/The (\w+) term .+? is (\S+) and the (\w+) term is (\S+)/), r = val(rhs(row(it, 1))), a = val(rhs(last(it))); near(count(a, (u) => u * r, nthOf(m) - 1).u, val(x)); near(count(a, (u) => u * r, nthOf(n) - 1).u, val(y)); },

  dr_smod_arith: (q, it) => { const [a, , k, t] = money(q).match(/\d+/g).map(Number); let n = 1, u = a; while (u <= t) { u += k; n++; } assert.equal(+last(it).split(' ')[1], n); },
  dr_smod_geo: (q, it) => { const m = money(q), a = +m.match(/is (\d+) in/)[1], p = +m.match(/([\d.]+)%/)[1], n = +m.match(/in year (\d+),/)[1]; rounds(money(last(it)), count(a, (u) => u * (1 + p / 100), n - 1).u); },
  dr_smod_total: (q, it) => { const m = money(q), a = +m.match(/gives (\d+) to/)[1], p = +m.match(/([\d.]+)%/)[1], n = +m.match(/first (\d+) years/)[1]; rounds(money(last(it)), count(a, (u) => u * (1 + p / 100), n).s); },
  dr_smod_recurrence: (q, it) => { const [, s, a] = q.match(/= (.+?)   P_1 = (\d+)/), f = (P_n) => at(s)({ P_n }); rounds(last(it), f(f(+a))); near(val(rhs(row(it, 0))), f(+a)); },

  dr_bnr_three: (q, it) => { const f = fn(line(q)); upTo2(it, 2, f); upTo2(it, 0, f); near(taylor(fn(row(it, 1)), 1), taylor(f, 1), 1e-5); },
  dr_bnr_valid: (q, it) => { const k = d(fn(line(q).replace(/\^\(.*$/, '')), 0), r = val(last(it).split(' < ')[1]); near(Math.abs(k * r), 1); assert.match(last(it), /^\|x\| < /); },
  dr_bnr_factor: (q, it) => { alike(fn(line(q)), fn(last(it)), 1e-6, [0.1, 0.3, 0.6, -0.2]); assert.match(last(it), /\(1 [+-] /); },
  dr_bnr_unknown: (q, it) => { const m = q.match(/of (\(1 \+ kx\)\^\(.+?\)), where/)[1], k = val(rhs(last(it))); near(taylor((x) => at(m)({ x, k }), 1), val(q.match(/of x is (\S+)/)[1]), 1e-5); },
  dr_bnr_estimate: (q, it) => module.exports.dr_bin_estimate(q, it),

  dr_rad_convert: (q, it) => { near(val(last(it)), +q.match(/(\d+)°/)[1] * DEG); assert.ok(last(it).includes('π')); },
  dr_rad_arc: (q, it) => { const [r, t] = sector(q); let s = 2 * r; for (let i = 0; i < 20000; i++) { const u = t * i / 20000, v = t * (i + 1) / 20000; s += r * Math.hypot(Math.cos(v) - Math.cos(u), Math.sin(v) - Math.sin(u)); } near(parseFloat(last(it)), s); },
  dr_rad_area: (q, it) => { const [r, t] = sector(q); let s = 0; for (let i = 0; i < 20000; i++) s += r * r * Math.sin(t / 20000) / 2; near(parseFloat(last(it)), s); assert.ok(last(it).endsWith('cm^2')); },
  dr_tri_area: (q, it) => { const { B, C } = tri(q); sig3(last(it), Math.abs(B[0] * C[1] - B[1] * C[0]) / 2); assert.ok(last(it).endsWith('cm^2')); },
  dr_tri_side: (q, it) => { const { B, C } = tri(q); sig3(last(it), Math.hypot(B[0] - C[0], B[1] - C[1])); },
  dr_tri_angle: (q, it) => { const [b, c, a] = ['AB', 'AC', 'BC'].map((n) => side(q, n)); let lo = 0, hi = Math.PI; for (let i = 0; i < 80; i++) { const m = (lo + hi) / 2; if (Math.hypot(b - c * Math.cos(m), c * Math.sin(m)) < a) lo = m; else hi = m; } assert.equal(rounds(last(it), lo / DEG), 1); },
  dr_tri_sine: (q, it) => { const A = angle(q, 'BAC') * DEG, C = angle(q, 'ACB') * DEG, a = side(q, 'BC'), c = parseFloat(last(it)), len = (c0) => { const b = c0 * Math.cos(A) + a * Math.cos(C); return Math.hypot(b - a * Math.cos(C), a * Math.sin(C)); }; let lo = 0, hi = 1000; const h = a * Math.sin(C); for (let i = 0; i < 90; i++) { const m = (lo + hi) / 2; if (m * Math.sin(A) < h) lo = m; else hi = m; } near(len(lo), lo); sig3(last(it), lo); assert.ok(c > 0); },

  dr_small_ratio: (q, it) => { near(val(last(it)), small(q.split('\n')[1]), 1e-4); near(small(row(it, 0)), val(last(it))); },
  dr_small_cos: (q, it) => { near(val(last(it)), fn(q.split('\n')[1])(1e-2), 1e-3); const [l, r] = row(it, 0).split(' ≈ '); near(small(l), small(r), 1e-9); },
  dr_small_poly: (q, it) => { const f = fn(q.split('\n')[1]); [0, 1].forEach((i) => upTo2(it, i, f)); },
  dr_small_estimate: (q, it) => { near(val(last(it)), val(q.match(/estimate for (.+?), where/)[1]), 1e-3); near(val(row(it, 0)), val(last(it)), 1e-12); },

  dr_exact_value: (q, it) => { const v = val(q.match(/value of (.+)$/)[1]); near(val(last(it)), v); near(val(row(it, 0)), v); assert.ok(!/sin|cos|tan/.test(last(it))); },
  dr_graph_period: (q, it) => { const f = fn(line(q).split(' = ')[1]), p = parseFloat(last(it)); [3.1, 11.7, 25.3, 40.9].forEach((x) => { near(f(x), f(x + p), 1e-6); }); [2, 3, 5].forEach((k) => assert.ok([3.1, 11.7, 25.3].some((x) => Math.abs(f(x) - f(x + p / k)) > 1e-3))); },
  dr_graph_extremes: (q, it) => { const f = fn(line(q).split(' = ')[1]); let lo = Infinity, hi = -lo; for (let i = 0; i <= 7200; i++) { const y = f(i * Math.PI / 3600); lo = Math.min(lo, y); hi = Math.max(hi, y); } near(+row(it, 0).split(' ').pop(), hi, 1e-5); near(+row(it, 1).split(' ').pop(), lo, 1e-5); },
  dr_graph_solve: (q, it) => saysAngles([row(it, 0), last(it)], solve(q, line(q))),

  dr_recip_value: (q, it) => { const v = val(q.match(/value of (.+)$/)[1]); near(val(last(it)), v); near(val(row(it, 0)), v); },
  dr_recip_solve: (q, it) => { saysAngles([row(it, 1), row(it, 2)], solve(q, line(q))); same(solve(q, row(it, 0)), solve(q, line(q))); },
  dr_arc_value: (q, it) => near(val(last(it)), val(q.match(/value of (.+?), giving/)[1])),
  dr_recip_given: (q, it) => { const [, s, v, w] = q.match(/that (.+?) = (\S+) and .+ value of (.+)$/), t = roots((x) => fn(s)(x) - val(v), 1e-4, Math.PI / 2 - 1e-4)[0]; near(fn(w)(t), val(last(it))); near(eq1(row(it, 0))(t), 0); },

  dr_ident_simplify: (q, it) => [0, 1].forEach((i) => alike(fn(line(q)), fn(row(it, i)), 1e-6, T2)),
  dr_ident_quadratic: (q, it) => { const f = eq1(line(q)), g = eq1(line(q, 3)); same(roots(f, 0, 6.28), roots(g, 0, 6.28), 1e-5); const k = f(0.7) / g(0.7); alike(f, (x) => k * g(x)); alike(eq1(row(it, 0)), f); assert.ok(last(it).startsWith(line(q, 3))); },
  dr_ident_tan: (q, it) => { saysAngles([row(it, 1), row(it, 2)], solve(q, line(q))); same(solve(q, row(it, 0)), solve(q, line(q))); },
  dr_ident_other: (q, it) => { const [, s, v, k, w] = q.match(/that (.+?) = (\S+) and that θ is (\w+), find the exact value of (.+)$/), [lo, hi] = k === 'acute' ? [0, 90] : [90, 180], t = roots((x) => fn(s)(x) - val(v), lo * DEG + 1e-4, hi * DEG - 1e-4)[0]; near(fn(w)(t), val(last(it))); const p = row(it, 0).split(' = ').map((z) => fn(z)(t)); p.forEach((z) => near(z, p[0])); },

  dr_add_expand: (q, it) => { [0, 1].forEach((i) => alike(fn(line(q)), fn(row(it, i)), 1e-6, T2)); assert.match(last(it), /sin x .*cos x$/); },
  dr_double_write: (q, it) => { alike(fn(line(q)), fn(last(it)), 1e-6, T2); assert.equal((last(it).match(/sin|cos/g) || []).length, 1); assert.ok(!last(it).includes('^')); },
  dr_double_given: (q, it) => { const [, s, v, w] = q.match(/that (.+?) = (\S+) and .+ value of (.+)$/), t = roots((x) => fn(s)(x) - val(v), 1e-4, Math.PI / 2 - 1e-4)[0]; near(fn(w)(t), val(last(it))); near(val(row(it, 0)), val(last(it))); },
  dr_harmonic: (q, it) => { const [, s, f] = q.match(/Write (.+?) in the form (.+?), where/), R = val(rhs(row(it, 0))), a = Math.atan(val(rhs(row(it, 1)))); alike(fn(s), (x) => at(f)({ x, R, α: a }), 1e-6, T2); assert.equal(rounds(rhs(last(it)), a / DEG), 1); assert.ok(a > 0 && a < Math.PI / 2); },
  dr_add_exact: (q, it) => { const v = val(q.match(/value of (.+)$/)[1]); [0, 1].forEach((i) => near(val(row(it, i)), v)); },

  dr_tsolve_basic: (q, it) => { saysAngles([row(it, 1), row(it, 2)], solve(q, line(q))); same(solve(q, row(it, 0)), solve(q, line(q))); },
  dr_tsolve_multiple: (q, it) => { saysAngles([row(it, 1), row(it, 2)], solve(q, line(q))); saysAngles([row(it, 0)], solve(q, line(q)).map((x) => 2 * x)); },
  dr_tsolve_shift: (q, it) => saysAngles([row(it, 1), row(it, 2)], solve(q, line(q))),
  dr_tsolve_factor: (q, it) => { saysAngles([last(it)], solve(q, line(q))); alike(eq1(line(q)), eq1(row(it, 0)), 1e-6, T2); near(eq1(row(it, 1).split(',')[0])(solve(q, line(q))[0] * DEG), 0); },
  dr_tsolve_count: (q, it) => { const g = eq1(line(q)), hi = +q.match(/< (\d+)°/)[1]; let n = 0, p = g(1e-7); for (let i = 1; i <= hi * 20; i++) { const y = g(i / 20 * DEG - 1e-7); if (p * y < 0 && Math.abs(p) < 1 && Math.abs(y) < 1) n++; p = y; } assert.equal(+last(it), n); },

  dr_tproof_basic: proved, dr_tproof_reciprocal: proved, dr_tproof_double: proved,
  dr_tproof_counter: (q, it) => { const t = +q.match(/θ = (\d+)°/)[1] * DEG, [l, r] = line(q).split(' = ').map((s) => fn(s)(t)), m = row(it, 0).match(/left side is (.+?) and the right side is (.+)$/); near(val(m[1]), l); near(val(m[2]), r); assert.ok(Math.abs(l - r) > 1e-3); assert.ok(last(it).startsWith(m[1] + ' ≠ ' + m[2])); },

  dr_tctx_value: (q, it) => near(parseFloat(last(it)), model(q).f(+q.match(/when t = (\S+)$/)[1])),
  dr_tctx_max: (q, it) => { const { f } = model(q), t = +rhs(last(it)), top = parseFloat(row(it, 0)); near(f(t), top); for (let i = 0; i < 2000; i++) { assert.ok(f(i * t / 20) <= top + 1e-9); if (i < 19) assert.ok(f(i * t / 20) < top - 1e-6, 'gets there sooner'); } },
  dr_tctx_period: (q, it) => { const { f } = model(q), p = parseFloat(last(it)), t = best(f, 0, p / 2); near(f(t + p), f(t)); for (let i = 1; i < 40; i++) assert.ok(f(t + p * i / 40) < f(t) - 1e-6); },
  dr_tctx_when: (q, it) => { const m = model(q), y = +q.match(new RegExp('at which ' + m.y + ' = (\\S+)$'))[1]; near(val(rhs(last(it))), roots((t) => m.f(t) - y, 0, 200, 40000)[0]); },
  dr_tctx_harmonic: (q, it) => module.exports.dr_tctx_max(q, it),

  dr_exp_diff: (q, it) => alike((x) => d(fn(line(q).split(' = ')[1]), x), fn(rhs(last(it))), 1e-5, [0.2, 0.7, 1.1, -0.5]),
  dr_exp_gradient: (q, it) => { const [, s, x] = q.match(/y = (.+?)\n.+where x = (.+)$/); near(d(fn(s), val(x)), val(last(it)), 1e-6); },
  dr_exp_graph: (q, it) => { const f = fn(q.match(/y = (.+)\n/)[1]), a = val(rhs(row(it, 1))); near(f(0), val(row(it, 0).slice(4, -1))); assert.ok(Math.min(Math.abs(f(40) - a), Math.abs(f(-40) - a)) < 1e-6); },
  dr_exp_solve: (q, it) => { near(eq1(line(q))(val(rhs(last(it)))), 0); near(eq1(row(it, 0))(val(rhs(last(it)))), 0); },

  dr_emod_start: (q, it) => near(val(last(it)), model(q).f(0)),
  dr_emod_value: (q, it) => sig3(last(it), model(q).f(+q.match(/when t = (\S+?),/)[1])),
  dr_emod_find: (q, it) => { const [, s] = q.match(/modelled by\n\S+ = (.+?), where/), [, t, y] = q.match(/When t = (\S+), \S+ = (\S+)\n/), k = roots((z) => at(s)({ k: z, t: +t }) - y, -2, 2)[0]; sig3(rhs(last(it)), k); },
  dr_emod_limit: (q, it) => { const { f } = model(q); near(parseFloat(row(it, 0)), f(0)); near(+row(it, 1).split(' ').pop(), f(5000)); },

  dr_log_value: (q, it) => near(val(last(it)), val(line(q))),
  dr_log_solve: (q, it) => [0, 1].forEach((i) => near(eq1(line(q))(i ? val(rhs(last(it))) : roots(eq1(row(it, 0)), -300, 300)[0]), 0)),
  dr_ln_solve: (q, it) => { const x = val(rhs(last(it))); near(eq1(line(q))(x), 0); near(eq1(row(it, 0))(x), 0); },
  dr_ln_simplify: (q, it) => near(val(last(it)), val(line(q))),

  dr_logs_combine: (q, it) => { near(at(line(q))({ a: 3 }), at(last(it))({ a: 3 })); assert.equal(last(it).match(/log/g).length, 1); },
  dr_logs_split: (q, it) => E3.forEach((e) => { const g = { ...e, p: Math.log(e.x) / Math.log(e.a), q: Math.log(e.y) / Math.log(e.a) }; near(at(line(q))(g), at(last(it))(g)); near(at(line(q))(g), at(row(it, 0))(g)); }),
  dr_logs_solve: (q, it) => { const x = val(rhs(last(it))); [line(q), row(it, 0), row(it, 1)].forEach((s) => near(eq1(s)(x), 0)); },
  dr_logs_base: (q, it) => { near(val(last(it)), val(line(q))); near(val(row(it, 0)), val(line(q))); },

  dr_logs_power: (q, it) => sig3(rhs(last(it)), roots(eq1(line(q)), -20, 20)[0]),
  dr_logs_shift: (q, it) => sig3(rhs(last(it)), roots(eq1(line(q)), -20, 20)[0]),
  dr_logs_e: (q, it) => { const x = val(rhs(last(it))); near(eq1(line(q))(x), 0); near(eq1(row(it, 0))(x), 0); },
  dr_logs_hidden: (q, it) => { same(last(it).replace(' only', '').split(' or ').map((s) => val(rhs(s))), roots(eq1(line(q)), -5, 5)); alike(eq1(line(q)), eq1(row(it, 0)), 1e-6, [0.1, 0.8, 1.4, -1]); },

  dr_loggraph_ab: (q, it) => { const g = fn(line(q).split(' = ')[1]), y = (x) => 10 ** g(x), a = y(0), b = y(1) / y(0); near(y(3.3), a * b ** 3.3); sig3(rhs(row(it, 1)), a); sig3(rhs(last(it)), b); },
  dr_loggraph_an: (q, it) => { const g = fn(line(q).split(' = ')[1]), y = (x) => 10 ** g(x), n = +rhs(row(it, 0)), a = y(1); [2, 5.5].forEach((x) => near(y(x), a * x ** n)); sig3(rhs(last(it)), a); },
  dr_loggraph_line: (q, it) => { const f = fn(q.match(/that y = (.+?), the/)[1]), L = (x) => Math.log10(f(x)); sig3(row(it, 1), L(5) - L(4)); sig3(row(it, 2), L(0)); near(L(2) - L(1), L(9) - L(8)); },
  dr_loggraph_points: (q, it) => { const n = val(rhs(row(it, 1))), a = val(rhs(last(it))), [[x0, y0], [x1, y1]] = [...q.matchAll(/\((\d+), (\d+)\)/g)].map((m) => [+m[1], +m[2]]); near(a * (10 ** x0) ** n, 10 ** y0); near(a * (10 ** x1) ** n, 10 ** y1); },

  dr_decay_rate: (q, it) => sig3(last(it), d(model(q).f, +q.match(/when t = (\S+?),/)[1])),
  dr_decay_half: (q, it) => { const { f } = model(q); sig3(rhs(last(it)), roots((t) => f(t) - f(0) / 2, 0, 2000)[0]); assert.ok(last(it).endsWith(q.match(/after t (\w+)/)[1])); },
  dr_decay_when: (q, it) => { const m = model(q), y = +q.match(new RegExp('when ' + m.y + ' = (\\S+?),'))[1]; sig3(rhs(last(it)), roots((t) => m.f(t) - y, 0, 400)[0]); },
  dr_decay_equal: (q, it) => { const [P, Q] = [line(q), line(q, 2)].map((s) => fn(s.split(' = ')[1])); sig3(rhs(last(it)), roots((t) => P(t) - Q(t), 0, 400)[0]); }
};
