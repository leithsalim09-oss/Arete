"""Maths mock bank: 1.9.4 Numerical methods in context (22 Dec 2026).
No real 9MA0 question is tagged 1.9.4 on its own: the location-of-roots, iteration and Newton-Raphson reals are
twinned in 1.9.0 to 1.9.3. So this topic is spec 9.4 / 9.5 fill (docs/maths-spec-coverage.md): "use numerical methods
to solve problems in context" and the trapezium rule as an estimate of a quantity in context. Layouts follow the
modelling reals (2022 P1 Q8 iteration, 2023 P1 Q5 trapezium) with a context stem:
- drug model x = Ate^(-kt): maximum, sign change for when it stops working, one Newton-Raphson step;
- two populations N = a - be^(-kt) and M = c + dt: show T = g(T), iterate, then a sign-change check to 2 dp;
- velocity table: complete it, trapezium estimate of distance, over or under from concavity, improvement;
- profit P = axe^(-kx) - bx: show the maximum satisfies x = g(x), iterate, then the maximum profit (A).
Every number is computed in floating point and checked with a root finder."""
import math
from core import Q, text_key

T = '1.9.4 Numerical methods in context'
SUB = 'Numerical methods in context'
RATE = {}


def item(rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_): return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, SUB, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def d(x, n): return ('%.' + str(n) + 'f') % x


def g_(x):
    s = ('%.3f' % x).rstrip('0').rstrip('.')
    return s


def bisect(f, lo, hi):
    flo = f(lo)
    for _ in range(200):
        m = (lo + hi) / 2
        if (f(m) > 0) == (flo > 0): lo, flo = m, f(m)
        else: hi = m
    return (lo + hi) / 2


# ---------------------------------------------------------------- drug model, Newton-Raphson
def f_drug():
    out = []
    for A, k, c in [(20, 0.25, 6), (30, 0.5, 8), (15, 0.2, 4), (24, 0.25, 5), (40, 0.5, 6), (18, 0.2, 3), (12, 0.25, 2), (36, 0.5, 10),
                    (25, 0.2, 5), (16, 0.25, 4), (50, 0.5, 12), (22, 0.2, 6)]:
        f = lambda t: A * t * math.exp(-k * t) - c
        fd = lambda t: A * math.exp(-k * t) * (1 - k * t)
        tm = 1 / k; xm = A / (k * math.e)
        if xm <= c: continue
        T_ = bisect(f, tm, 200)
        n = math.floor(T_)
        if f(n) <= 0 or f(n + 1) >= 0: continue
        t1 = n - f(n) / fd(n)
        if abs(t1 - T_) > 0.6: continue
        ks = g_(k)
        q_ = ('The amount of a drug in a patient\'s bloodstream, x mg, t hours after the drug is taken, is modelled by the equation\n'
              'x = %dte^(-%st), t ≥ 0' % (A, ks))
        parts = [('Find the exact time at which the amount of the drug is greatest, and the greatest amount to 3 significant figures.',
                  [['M1', 'dx/dt = %de^(-%st) - %ste^(-%st)' % (A, ks, g_(A * k), ks)], ['A1', 't = %s hours' % g_(tm)], ['A1', 'x = %s mg' % ('%.3g' % xm)]]),
                 ('The drug is effective while x > %d. Show that the drug stops being effective between %d and %d hours after it is taken.' % (c, n, n + 1),
                  [['M1', 'evaluates x - %d at t = %d and t = %d: %s and %s' % (c, n, n + 1, d(f(n), 3), d(f(n + 1), 3))], ['A1', 'change of sign (and continuity), so the drug stops being effective in [%d, %d]' % (n, n + 1)]]),
                 ('Taking t_0 = %d as a first approximation, apply the Newton-Raphson method once to f(t) = %dte^(-%st) - %d to find a second approximation, t_1, giving your answer to 3 decimal places.' % (n, A, ks, c),
                  [['M1', "f'(t) = %de^(-%st)(1 - %st)" % (A, ks, ks)], ['M1', "t_1 = %d - f(%d)/f'(%d) = %d - (%s)/(%s)" % (n, n, n, n, d(f(n), 4), d(fd(n), 4))], ['A1', 't_1 = %s' % d(t1, 3)]])]
        out.append(item(1720, q_, parts=parts, source='Spec 9.5 (numerical methods in context; layout of 2019 P2 Q? / 2022 P1 Q8)', tpl='mks_n4_drug',
                        expl='dx/dt = %de^(-%st)(1 - %st) = 0 at t = %s, where x = %s mg. f(%d) = %s > 0 and f(%d) = %s < 0, so the root is in [%d, %d]. Newton-Raphson: t_1 = %s (the root is %s).' % (
                            A, ks, ks, g_(tm), '%.3g' % xm, n, d(f(n), 3), n + 1, d(f(n + 1), 3), n, n + 1, d(t1, 3), d(T_, 3))))
    return out


# ---------------------------------------------------------------- two populations, iteration
def f_pop():
    out = []
    for a, b, k, c, dd in [(12, 8, 0.3, 2, 0.9), (20, 15, 0.2, 3, 1.5), (15, 10, 0.4, 1, 1.2), (30, 22, 0.1, 5, 2), (18, 12, 0.25, 2, 1.4), (25, 18, 0.15, 4, 1.8),
                           (16, 11, 0.35, 3, 0.7), (22, 16, 0.2, 1, 1.6), (14, 9, 0.5, 2, 1.1), (28, 20, 0.12, 6, 1.7), (10, 7, 0.3, 1, 0.8), (24, 15, 0.25, 4, 1.3)]:
        N = lambda t: a - b * math.exp(-k * t); M = lambda t: c + dd * t
        g = lambda t: (a - c - b * math.exp(-k * t)) / dd
        hh = lambda t: N(t) - M(t)
        grid = [i / 10 for i in range(0, 601)]
        cross = [t for t, u in zip(grid, grid[1:]) if hh(t) * hh(u) < 0]
        if len(cross) != 1: continue
        T_ = bisect(hh, cross[0], cross[0] + 0.1)
        # want first crossing where N overtakes M? N(0) < M(0) means N - M < 0 at 0, N grows faster at first.
        if abs(b * k / dd * math.exp(-k * T_)) >= 0.8: continue
        x0 = round(T_)
        xs = [x0]
        for _ in range(3): xs.append(g(xs[-1]))
        lo, hi = round(T_ - 0.005, 3), round(T_ + 0.005, 3)
        Tr = round(T_, 2)
        lo, hi = Tr - 0.005, Tr + 0.005
        h = lambda t: N(t) - M(t)
        if h(lo) * h(hi) >= 0: continue
        ks, ds = g_(k), g_(dd)
        q_ = ('Two populations of fish are introduced into a lake at the same time. The population of the first, N thousand, and of the second, M thousand, t years after they are introduced are modelled by\n'
              'N = %d - %de^(-%st)\nM = %d + %st' % (a, b, ks, c, ds))
        parts = [('Show that the two populations are equal when t = T, where T satisfies\nT = (%d - %de^(-%sT))/%s' % (a - c, b, ks, ds),
                  [['M1', 'sets %d - %de^(-%sT) = %d + %sT' % (a, b, ks, c, ds)], ['A1*', 'rearranges to T = (%d - %de^(-%sT))/%s' % (a - c, b, ks, ds)]]),
                 ('Using the iteration formula T_(n+1) = (%d - %de^(-%sT_n))/%s with T_0 = %d, find the values of T_1, T_2 and T_3, giving your answers to 3 decimal places.' % (a - c, b, ks, ds, x0),
                  [['M1', 'attempts the iteration'], ['A1', 'T_1 = %s' % d(xs[1], 3)], ['A1', 'T_2 = %s, T_3 = %s' % (d(xs[2], 3), d(xs[3], 3))]]),
                 ('By choosing a suitable interval, show that T = %s to 2 decimal places.' % d(Tr, 2),
                  [['M1', 'evaluates N - M at %s and %s: %s and %s' % (d(lo, 3), d(hi, 3), '%.4f' % h(lo), '%.4f' % h(hi))], ['A1', 'change of sign, so T = %s to 2 d.p.' % d(Tr, 2)]])]
        out.append(item(1650, q_, parts=parts, source='Spec 9.5 (iteration in context; layout of 2022 P1 Q8)', tpl='mks_n4_pop',
                        expl='Setting N = M and making T the subject gives the formula. Iterating from %d: %s, %s, %s. N - M changes sign between %s and %s, so T = %s.' % (
                            x0, d(xs[1], 3), d(xs[2], 3), d(xs[3], 3), d(lo, 3), d(hi, 3), d(Tr, 2))))
    return out


# ---------------------------------------------------------------- velocity table, trapezium rule
def f_trap():
    out = []
    for A, k, h, n in [(10, 0.2, 1, 6), (12, 0.25, 0.5, 6), (8, 0.1, 2, 5), (15, 0.3, 0.5, 6), (6, 0.15, 1, 5), (20, 0.4, 0.5, 5),
                       (9, 0.2, 1, 5), (14, 0.25, 1, 6), (5, 0.1, 2, 6), (18, 0.3, 0.5, 5), (11, 0.15, 1, 6), (16, 0.2, 1, 5)]:
        v = lambda t: A * math.sqrt(t) * math.exp(-k * t)
        ts = [round(i * h, 2) for i in range(n + 1)]
        ys = [round(v(t), 3) for t in ts]
        est = h / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1]))
        # concavity on the interval: v'' < 0 throughout (from t = h onward the curve is concave if the max region...) check numerically
        vpp = lambda t: (v(t + 1e-4) - 2 * v(t) + v(t - 1e-4)) / 1e-8
        conc = all(vpp(t) < 0 for t in [ts[0] + 1e-3 + i * (ts[-1] - 1e-3) / 200 for i in range(201)])
        if not conc: continue
        hide = [2, n - 1]
        row_t = ' | '.join(g_(t) for t in ts)
        row_v = ' | '.join('   ' if i in hide else d(y, 3) for i, y in enumerate(ys))
        ks = g_(k)
        q_ = ('A cyclist starts from rest. Her speed, v m s^-1, t seconds after she starts is modelled by\n'
              'v = %d√t e^(-%st), 0 ≤ t ≤ %s\n'
              'The table shows some values of v, given to 3 decimal places.\n'
              't | %s\nv | %s' % (A, ks, g_(ts[-1]), row_t, row_v))
        parts = [('Complete the table, giving the values of v to 3 decimal places.', [['B1', 'v = %s at t = %s' % (d(ys[hide[0]], 3), g_(ts[hide[0]]))], ['B1', 'v = %s at t = %s' % (d(ys[hide[1]], 3), g_(ts[hide[1]]))]]),
                 ('Use the trapezium rule, with all the values of v in the completed table, to estimate the distance travelled by the cyclist in the first %s seconds, giving your answer to 2 decimal places.' % g_(ts[-1]),
                  [['B1', 'h = %s' % g_(h)], ['M1', '(%s/2) × {%s + %s + 2(%s)}' % (g_(h), d(ys[0], 3), d(ys[-1], 3), ' + '.join(d(y, 3) for y in ys[1:-1]))], ['A1', '%s m' % d(est, 2)]]),
                 ('Given that the graph of v against t is concave for 0 < t ≤ %s, state, with a reason, whether your estimate is an overestimate or an underestimate of the distance.' % g_(ts[-1]),
                  [['B1', 'underestimate, because the trapezia lie below a concave curve']]),
                 ('State one way in which the estimate could be made more accurate.', [['B1', 'use more strips (a smaller value of h)']])]
        out.append(item(1600, q_, parts=parts, source='Spec 9.4 (trapezium rule in context; layout of 2023 P1 Q5)', tpl='mks_n4_trap',
                        expl='Distance is the area under the v-t graph. With h = %s the trapezium rule gives %s m. The chords of a concave curve lie below it, so this is an underestimate; more strips improve it.' % (g_(h), d(est, 2))))
    return out


# ---------------------------------------------------------------- profit maximum, iteration (A)
def f_profit():
    out = []
    for a, b, k in [(20, 2, 0.1), (30, 3, 0.05), (40, 5, 0.1), (25, 2, 0.08), (50, 4, 0.05), (36, 3, 0.1), (24, 3, 0.125), (45, 4, 0.08),
                    (60, 5, 0.04), (28, 2, 0.1), (32, 4, 0.0625), (48, 6, 0.1), (20, 4, 0.1), (40, 4, 0.05), (16, 2, 0.125), (30, 6, 0.1), (50, 5, 0.04), (36, 6, 0.0625)]:
        P = lambda x: a * x * math.exp(-k * x) - b * x
        Pd = lambda x: a * math.exp(-k * x) * (1 - k * x) - b
        g = lambda x: (1 - (b / a) * math.exp(k * x)) / k
        X = bisect(Pd, 0, 1 / k)
        if abs((b / a) * math.exp(k * X)) >= 0.8: continue
        x0 = round(X)
        xs = [x0]
        for _ in range(3): xs.append(g(xs[-1]))
        Pm = P(X)
        ks = g_(k)
        from fractions import Fraction
        kf = Fraction(ks); c1 = 1 / kf; c2 = Fraction(b, a) / kf
        if any((v * 1000).denominator != 1 for v in (c1, c2)): continue
        c1s, c2s = g_(float(c1)), g_(float(c2))
        form = '%s - %se^(%sx)' % (c1s, '' if c2 == 1 else c2s, ks)
        q_ = ('A company sells x thousand units of a product each month. The monthly profit, £P thousand, is modelled by\n'
              'P = %dxe^(-%sx) - %dx, x > 0' % (a, ks, b))
        parts = [('Show that, when P is a maximum, x satisfies\nx = ' + form,
                  [['M1', 'dP/dx = %de^(-%sx) - %sxe^(-%sx) - %d' % (a, ks, g_(a * k), ks, b)], ['M1', 'sets dP/dx = 0 and rearranges'], ['A1*', 'x = ' + form]]),
                 ('Using the iteration formula x_(n+1) = %s with x_0 = %d, find x_1, x_2 and x_3, giving your answers to 3 decimal places.' % (form.replace('x)', 'x_n)'), x0),
                  [['M1', 'attempts the iteration'], ['A1', 'x_1 = %s' % d(xs[1], 3)], ['A1', 'x_2 = %s, x_3 = %s' % (d(xs[2], 3), d(xs[3], 3))]]),
                 ('Hence find, according to the model, the maximum monthly profit, giving your answer to the nearest £100.',
                  [['M1', 'substitutes x ≈ %s into P' % d(X, 3)], ['A1', '£%s' % format(int(round(Pm * 1000, -2)), ',')]])]
        out.append(item(1740, q_, parts=parts, source='Spec 9.5 (iteration in context, optimisation; layout of 2022 P1 Q8)', tpl='mks_n4_profit',
                        expl='dP/dx = %de^(-%sx)(1 - %sx) - %d = 0 rearranges to the formula. Iterating from %d gives %s, %s, %s; the root is %s, where P = %s thousand, about £%s.' % (
                            a, ks, ks, b, x0, d(xs[1], 3), d(xs[2], 3), d(xs[3], 3), d(X, 3), d(Pm, 3), format(int(round(Pm * 1000, -2)), ','))))
    return out


FAMILIES = [f_drug, f_pop, f_trap, f_profit]
TPL_RATE = {'mks_n4_drug': 1720, 'mks_n4_pop': 1650, 'mks_n4_trap': 1600, 'mks_n4_profit': 1740}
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
