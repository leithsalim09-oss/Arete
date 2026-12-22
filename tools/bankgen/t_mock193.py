"""Maths mock bank: 1.9.3 Trapezium rule (22 Dec 2026).
Twins of the two real trapezium questions not twinned elsewhere: 2019 P2 Q2 (a speed or rate table in context: estimate
the total, then over or underestimate from "smoothly" and the shape of the curve) and 2023 P1 Q5 (the rule backwards:
a table with two unknowns and a given estimate, then the sum of the y values). 2021 Nov P1 Q11 is twinned in 1.8.4/1.8.7
and 2022 P2 Q5 in 1.6.3.
Spec 9.4 fill (docs/maths-spec-coverage.md): complete a table, estimate, and decide over or underestimate from a sketch
(the spec's √(2x + 1) example), and compare the estimate with the exact integral (percentage error, more strips).
Every value is computed in full precision; table values near a rounding edge are dropped.
Note: 1.9.3 is in gen.py MOCK_TOPICS (old generated templates replaced) but NOT in store.js MOCK_RETIRED, so the 168
trapezium connector questions Leith asked for on 16 Dec stay in the bank."""
import math
import re
from fractions import Fraction as Fr
from sympy import symbols, integrate, sqrt, exp, log, Rational as Q_, S, lambdify, nsimplify
from core import Q, text_key
from t_mock184 import fr, poly_txt
import svgfig

x = symbols('x', positive=True)
T = '1.9.3 Trapezium rule'
CTXS, BACK, OVER, EXACT = 'In context', 'Working backwards', 'Over and underestimates', 'Exact value and error'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def edge(v, dp, tol=0.02):
    w = abs(v) * 10 ** dp
    return abs(w - math.floor(w) - 0.5) < tol


def sf(v, n=3):
    d = n - 1 - int(math.floor(math.log10(abs(v))))
    return ('%.*f' % (d, round(v, d))) if d > 0 else str(int(round(v, d)))


def sf_edge(v, n=3):
    d = n - 1 - int(math.floor(math.log10(abs(v))))
    return edge(v, d)


def g(v):
    return ('%g' % v) if isinstance(v, float) else str(v)


def trap(h, ys):
    return h / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1]))


# ---------------------------------------------------------------- 2019 P2 Q2
CTX = [('A car', 'speed', 'v m s^(-1)', 'the car', 'distance travelled by the car', 'm', 's', 't seconds'),
       ('A train', 'speed', 'v m s^(-1)', 'the train', 'distance travelled by the train', 'm', 's', 't seconds'),
       ('A cyclist', 'speed', 'v m s^(-1)', 'the cyclist', 'distance travelled by the cyclist', 'm', 's', 't seconds'),
       ('A tank is being filled with water', 'rate of flow', 'r litres per minute', 'the water', 'volume of water that flows into the tank', 'litres', 'min', 't minutes'),
       ('A runner', 'speed', 'v m s^(-1)', 'the runner', 'distance travelled by the runner', 'm', 's', 't seconds')]


def f_context():
    out = []
    for i, (a0, b1, c2, h, conv) in enumerate([(4, 1.2, 0.08, 5, True), (10, 0.8, 0.05, 10, True), (2, 0.9, 0.1, 4, True), (30, -0.5, 0.04, 2, True), (6, 1.5, -0.03, 3, False),
                                               (5, 2.0, 0.12, 5, True), (12, 2.0, -0.03, 5, False), (8, 0.5, 0.15, 2, True), (20, 3.0, -0.06, 4, False), (3, 1.1, 0.07, 6, True)]):
        name, qty, var, who, what, unit, tu, tdesc = CTX[i % 5]
        ts = [h * j for j in range(6)]
        vs = [round(a0 + b1 * t + c2 * t * t, 1) for t in ts]
        if any(v <= 0 for v in vs): print('skip ctx', i); continue
        est = trap(h, vs)
        sym = var.split()[0]
        shape = 'increases smoothly at an increasing rate' if conv else 'increases smoothly at a decreasing rate'
        if c2 < 0 and b1 + 2 * c2 * ts[-1] <= 0: print('skip ctx dec', i); continue
        tbl = 't (%s) | %s\n%s | %s' % (tu, ' | '.join(str(t) for t in ts), sym, ' | '.join(g(v) for v in vs))
        q_ = ('%s %s. The %s of %s, %s, is recorded every %d %s for %d %s, starting at t = 0, where t is the time in %s.\nThe table shows the results.\n%s' % (
            name, ('moves along a straight horizontal %s' % ('track' if 'train' in name else 'road')) if qty == 'speed' else 'from a pipe', qty, who, var, h, 'seconds' if tu == 's' else 'minutes', 5 * h, 'seconds' if tu == 's' else 'minutes', 'seconds' if tu == 's' else 'minutes', tbl))
        parts = [('Using the trapezium rule with all the values of %s in the table, estimate the %s in the %d %s.' % (sym, what, 5 * h, 'seconds' if tu == 's' else 'minutes'),
                  [['B1', 'h = %d' % h], ['M1', 'correct trapezium structure: (%d/2)(%s + %s + 2(%s))' % (h, g(vs[0]), g(vs[-1]), ' + '.join(g(v) for v in vs[1:-1]))], ['A1', '%s %s' % (g(round(est, 2)), unit)]]),
                 ('Given that the %s of %s %s during this time, explain whether your answer to part (a) is an underestimate or an overestimate.' % (qty, who, shape),
                  [['B1', '%s: the graph of %s against t is %s, so the trapezium tops lie %s the curve' % ('overestimate' if conv else 'underestimate', sym, 'convex (curving upwards)' if conv else 'concave (curving downwards)', 'above' if conv else 'below')]])]
        out.append(item(CTXS, 1620, q_, parts=parts, source='2019 P2 Q2', tpl='mk193_context',
                        expl='The %s is the area under the %s-time graph, so use the trapezium rule with h = %d: %s %s. %s, so the straight tops of the trapezia are %s the curve and the answer is an %s.' % (
                            what, qty, h, g(round(est, 2)), unit, 'The rate increases more and more steeply' if conv else 'The rate increases less and less steeply', 'above' if conv else 'below', 'overestimate' if conv else 'underestimate')))
    return out


# ---------------------------------------------------------------- 2023 P1 Q5
def f_back():
    out = []
    for n_i, (x0, h, full) in enumerate([(2, Fr(1, 5), [4, 7, 9, 12, 20, 30]), (1, Fr(1, 4), [1, 3, 5, 9, 11, 14]), (0, Fr(1, 2), [2, 5, 9, 13, 18, 25]),
                                           (3, Fr(1, 5), [5, 6, 9, 11, 16, 20]), (2, Fr(1, 2), [5, 7, 8, 12, 15, 21]), (1, Fr(1, 5), [3, 4, 6, 8, 11, 15]),
                                           (0, Fr(1, 4), [1, 2, 4, 7, 9, 12]), (4, Fr(1, 5), [10, 13, 15, 18, 23, 27]), (2, Fr(1, 4), [6, 8, 11, 14, 17, 21]), (1, Fr(1, 2), [2, 4, 7, 9, 12, 16])]):
        ia = 0 if n_i % 2 == 0 else 5
        ib = [2, 3, 1, 4, 3, 2, 4, 1, 3, 2][n_i]
        if (x0, full[0]) == (3, 5) and False: continue
        wa = 1 if ia in (0, 5) else 2; wb = 1 if ib in (0, 5) else 2
        if wa == wb: print('skip back weights', x0); continue
        # name the end one a, the interior one b (as in the real question)
        if wa == 2: ia, ib = ib, ia; wa, wb = wb, wa
        A, B = full[ia], full[ib]
        est = h / 2 * (full[0] + full[-1] + 2 * sum(full[1:-1]))
        K = (est * 2 / h) - sum((1 if j in (0, 5) else 2) * full[j] for j in range(6) if j not in (ia, ib))
        assert K == A + 2 * B
        S_ = sum(full)
        xs = [Fr(x0) + j * h for j in range(6)]
        cells = []
        for j in range(6):
            cells.append('a' if j == ia else 'b' if j == ib else str(full[j]))
        tbl = 'x | %s\ny | %s' % (' | '.join(g(float(v)) for v in xs), ' | '.join(cells))
        q_ = ('The table below shows corresponding values of x and y for y = f(x), where a and b are constants.\n%s\n'
              'Using the trapezium rule with all the values of y in the table, an estimate for\n∫_%s^%s f(x) dx\nis %s') % (tbl, g(float(xs[0])), g(float(xs[-1])), g(float(est)))
        parts = [('Show that\na + 2b = %d' % K, [['M1', 'h = %s used in the trapezium rule' % g(float(h))], ['M1', '(%s/2)(%s) = %s' % (g(float(h)), 'first + last + 2(middle)', g(float(est)))], ['A1*', 'a + 2b = %d cso' % K]]),
                 ('Given that the sum of all the values of y in the table is %d, find the value of a and the value of b.' % S_,
                  [['M1', 'a + b = %d' % (S_ - sum(full[j] for j in range(6) if j not in (ia, ib)))], ['M1', 'solves the two equations'], ['A1', 'a = %d, b = %d' % (A, B)]])]
        out.append(item(BACK, 1760, q_, parts=parts, source='2023 P1 Q5', tpl='mk193_back',
                        expl='The rule with h = %s gives (%s/2)(ends + 2 × middle) = %s; a is an end value and b a middle one, which leaves a + 2b = %d. The sum of the y values gives a + b = %d, so b = %d and a = %d.' % (
                            g(float(h)), g(float(h)), g(float(est)), K, A + B, B, A)))
    return out


# ---------------------------------------------------------------- spec 9.4: complete table, estimate, over/under from a sketch
def f_sketch():
    out = []
    for kind, a, b, x0, h, n_ in [('sqrt', 2, 1, 0, 0.25, 4), ('sqrt', 3, 1, 0, 0.5, 4), ('exp', 1, 2, 0, 0.5, 4), ('ln', 1, 1, 0, 0.5, 4), ('sqrt', 4, 1, 1, 0.5, 4),
                                  ('exp', 2, 1, 0, 0.25, 4), ('inv', 1, 2, 0, 0.5, 4), ('ln', 2, 1, 1, 0.5, 4), ('inv', 2, 1, 1, 0.5, 4), ('exp', -1, 3, 0, 0.5, 4)]:
        if kind == 'sqrt': fe = sqrt(a * x + b); ft = '√(%s)' % poly_txt([(a, 'x'), (b, '')]); conv = False
        elif kind == 'exp': fe = b * exp(a * x / 2) if a > 0 else b * exp(-x / 2); ft = ('%se^(%s)' % ('' if b == 1 else b, ('x/2' if a == 1 else 'x' if a == 2 else '-x/2'))).replace('e^(x)', 'e^x'); conv = True
        elif kind == 'ln': fe = log(a * x + b); ft = 'ln(%s)' % poly_txt([(a, 'x'), (b, '')]); conv = False
        else: fe = Q_(1) / (a * x + b) * 2; ft = '2/(%s)' % poly_txt([(a, 'x'), (b, '')]); conv = True
        fl = lambdify(x, fe)
        xs = [x0 + h * j for j in range(n_ + 1)]
        ys = [fl(v) for v in xs]
        if any(edge(v, 4, 0.005) for v in ys): print('skip sketch edge', kind, a, b); continue
        y4 = [round(v, 4) for v in ys]
        est = trap(h, y4)
        if sf_edge(est, 3): print('skip sketch est', kind, a, b); continue
        miss = [1, 3]
        tbl = 'x | %s\ny | %s' % (' | '.join(g(v) for v in xs), ' | '.join(('%.4f' % v) if j not in miss else '' for j, v in enumerate(y4)))
        tbl = tbl.replace(' |  |', ' | ... |').replace(' | \n', ' | ... \n')
        tbl = re.sub(r'\| $', '| ...', tbl)
        X1 = xs[-1] + h * 0.6
        ymax = max(fl(xs[0]), fl(X1))
        F = svgfig.Frame(-0.3 * (X1 - min(0, x0)) / 3, X1, 0 - 0.1 * ymax, ymax * 1.2, W=320, H=220)
        F.shade_under(fl, xs[0], xs[-1]); F.axes(); F.curve(fl, max(x0 - 0.2, -b / a + 0.01 if kind in ('sqrt', 'ln', 'inv') and a > 0 else x0 - 0.2) if False else x0, X1)
        if x0: F.vline(x0, 0, fl(x0)); F.tick(x0, g(x0))
        F.vline(xs[-1], 0, fl(xs[-1])); F.tick(xs[-1], g(xs[-1]))
        F.label((xs[0] + xs[-1]) / 2, fl((xs[0] + xs[-1]) / 2) * 0.4, 'R')
        q_ = ('Figure 1 shows a sketch of part of the curve with equation y = %s, x >= %s\nThe region R, shown shaded in Figure 1, is bounded by the curve, the x-axis%s and the line with equation x = %s.\n'
              'The table below shows corresponding values of x and y for y = %s\n%s') % (ft, g(x0), ', the y-axis' if x0 == 0 else ' and the line with equation x = %s' % g(x0), g(xs[-1]), ft, tbl)
        q_ = q_.replace(' and the line with equation x = %s and the line' % g(x0), ', the line with equation x = %s and the line' % g(x0))
        parts = [('Complete the table above, giving the values of y to 4 decimal places.', [['B1', 'y = %.4f at x = %s and y = %.4f at x = %s' % (y4[1], g(xs[1]), y4[3], g(xs[3]))]]),
                 ('Use the trapezium rule, with all the values of y in the completed table, to find an estimate for the area of R, giving your answer to 3 significant figures.',
                  [['B1', 'h = %s' % g(h)], ['M1', 'correct trapezium structure'], ['A1', sf(est)]]),
                 ('Using Figure 1, state, with a reason, whether your answer to part (b) is an overestimate or an underestimate of the area of R.',
                  [['B1', '%s: the curve is %s, so the trapezia lie %s the curve' % ('overestimate' if conv else 'underestimate', 'convex' if conv else 'concave', 'above' if conv else 'below')]])]
        out.append(item(OVER, 1640, q_, parts=parts, diagram=F.svg(), source='Spec 9.4 (the spec\'s √(2x + 1) table and sketch; layout of 2019 P2 Q2)', tpl='mks_trap_sketch',
                        expl='The missing values are %.4f and %.4f. With h = %s the rule gives %s. The curve bends %s, so the straight tops sit %s it: an %s.' % (
                            y4[1], y4[3], g(h), sf(est), 'upwards' if conv else 'downwards', 'above' if conv else 'below', 'overestimate' if conv else 'underestimate')))
    return out


def eval_ext(kind, a, lo, hi):
    if kind == 'exp':
        k_ = a / 2 if a > 0 else -0.5
        return (math.exp(k_ * hi) - math.exp(k_ * lo)) / k_
    if kind == 'inv':
        return (a if a != 3 else 6) * math.log(hi / lo)
    return a * 2 / 3 * (hi ** 1.5 - lo ** 1.5)


# ---------------------------------------------------------------- spec 9.4: compare with the exact value
def f_exact():
    out = []
    for kind, a, lo, hi, n_ in [('exp', 1, 0, 2, 4), ('inv', 1, 1, 3, 4), ('sqrt', 1, 1, 4, 3), ('exp', 2, 0, 1, 4), ('inv', 2, 1, 2, 4), ('sqrt', 2, 0, 4, 4),
                                ('exp', 3, 0, 1, 4), ('inv', 3, 2, 4, 4), ('sqrt', 3, 1, 3, 4), ('exp', -1, 0, 2, 4)]:
        if kind == 'exp':
            fe = exp(Q_(a, 2) * x) if a > 0 else exp(-x / 2)
            ft = 'e^(%s)' % ({1: 'x/2', 2: 'x', 3: '3x/2', -1: '-x/2'}[a]); ft = ft.replace('e^(x)', 'e^x')
        elif kind == 'inv':
            fe = Q_(a) / x if a != 3 else Q_(6) / x; ft = '%d/x' % (a if a != 3 else 6)
        else:
            fe = sqrt(x) * a; ft = ('%d√x' % a) if a != 1 else '√x'
        fl = lambdify(x, fe)
        h = Fr(hi - lo, n_)
        xs = [lo + float(h) * j for j in range(n_ + 1)]
        ys = [round(fl(v), 4) for v in xs]
        if any(edge(fl(v), 4, 0.005) for v in xs): print('skip exact edge', kind, a); continue
        est = trap(float(h), ys)
        ex = integrate(fe, (x, lo, hi))
        exv = float(ex)
        pe = abs(est - exv) / exv * 100
        if sf_edge(est, 4) or edge(pe, 2): print('skip exact r', kind, a); continue
        if kind == 'exp':
            kk = Q_(a, 2) if a > 0 else Q_(-1, 2)
            kh = kk * hi
            et = 'e' if kh == 1 else ('e^%d' % kh if kh.q == 1 and kh > 0 else 'e^(%s)' % fr(kh))
            c_ = 1 / kk
            if c_ > 0: ext = ('%s - 1' % et) if c_ == 1 else ('%s(%s - 1)' % (fr(c_) if c_.q == 1 else '(%s)' % fr(c_), et))
            else: ext = '%s(1 - %s)' % (fr(-c_), et)
        elif kind == 'inv':
            cc = a if a != 3 else 6
            ext = '%sln %s' % ('' if cc == 1 else '%d ' % cc, fr(Q_(hi, lo)) if Q_(hi, lo).q == 1 else '(%s)' % fr(Q_(hi, lo)))
        else:
            ext = str(nsimplify(ex)).replace('sqrt(', '√(').replace('*', '')
            ext = re.sub(r'√\((\d+)\)', r'√\1', ext)
            m_ = re.match(r'^-(\S+) \+ (.+)$', ext)
            if m_: ext = '%s - %s' % (m_.group(2), m_.group(1))
        assert abs(eval_ext(kind, a, lo, hi) - exv) < 1e-12
        tbl = 'x | %s\ny | %s' % (' | '.join(g(v) for v in xs), ' | '.join('%.4f' % v for v in ys))
        q_ = 'The table below shows corresponding values of x and y for y = %s, with the values of y given to 4 decimal places.\n%s' % (ft, tbl)
        parts = [('Use the trapezium rule, with all the values of y in the table, to find an estimate for\n∫_%s^%s %s dx\ngiving your answer to 4 significant figures.' % (lo, hi, ft),
                  [['B1', 'h = %s' % g(float(h))], ['M1', 'correct trapezium structure'], ['A1', sf(est, 4)]]),
                 ('Using integration, find the exact value of\n∫_%s^%s %s dx' % (lo, hi, ft), [['M1', 'integrates %s correctly' % ft], ['A1', ext]]),
                 ('Calculate the percentage error in the estimate in part (a), giving your answer to 2 decimal places.', [['M1', '|estimate - exact| / exact × 100'], ['A1', '%.2f%%' % pe]]),
                 ('State how the trapezium rule could be used to give a more accurate estimate.', [['B1', 'use more strips (smaller h)']])]
        out.append(item(EXACT, 1660, q_, parts=parts, source='Spec 9.4 (numerical integration compared with the exact value; layout of 2022 P2 Q5)', tpl='mks_trap_exact',
                        expl='The rule with h = %s gives %s. The exact value is %s ≈ %.5f, so the percentage error is %.2f%%. More strips (smaller h) make the trapezia fit the curve more closely.' % (
                            g(float(h)), sf(est, 4), ext, exv, pe)))
    return out


FAMILIES = [f_context, f_back, f_sketch, f_exact]
TPL_RATE = {'mk193_context': 1620, 'mk193_back': 1760, 'mks_trap_sketch': 1640, 'mks_trap_exact': 1660}
for _k, _v in TPL_RATE.items(): RATE[_k + ':exam'] = _v


def all_items():
    out = []
    for fam in FAMILIES:
        out.extend(fam())
    return out


def register(B):
    import hashlib
    for it in all_items():
        key = text_key(it)
        if key in B.seen: continue
        B.seen.add(key)
        assert TPL_RATE[it['tpl']] == it.pop('_r')
        it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]
        B.items.append(it)
