"""Maths mock bank, topic 1.7.3 Chain, product and quotient (Dec 2026 rebuild, docs/pure-guide.md v2).
Every question is a twin of a named real Edexcel 9MA0 question (in "source"): same parts, marks, wording and kind of
answer, with different numbers. Every answer is computed and checked here with sympy (iterations and roots with
floats, asserted to converge) before it is written. Figures only where the real question has one. Scheme rows follow
the real Pearson scheme where it is held (2018 P1, 2018 P2, 2019 P1, Nov 2021 P1, 2023 P1, 2024 P2); the rest are
modelled on them and say so in the explanation.
2019 P1 Q12 is built with 1.2.6 and 2025 P2 Q15 with 1.8.4, so they are not repeated here."""
import math
import re
from sympy import (Rational as Q_, sqrt, exp, log, sin, cos, pi, symbols, diff, simplify, expand, factor, solve,
                   nsimplify, real_roots, Poly, N, Integer)
from core import Q, text_key
import svgfig
from t_mock184 import fr, pfr, co, poly_txt, signed

T = '1.7.3 Chain, product, quotient'
CHAIN, PRODUCT, QUOT, MIXED = 'Chain rule', 'Product rule', 'Quotient rule', 'Mixed and proving'
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n'
x, t, th = symbols('x t theta', real=True)
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    def tidy(t_):
        if not isinstance(t_, str): return t_
        t_ = re.sub(r'(\d)\*sqrt', r'\1 sqrt', t_)
        return t_.replace('**', '^')
    if parts: parts = [(tidy(a), [[r[0], tidy(r[1])] for r in b]) for a, b in parts]
    if scheme: scheme = [[r[0], tidy(r[1])] for r in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def lin(a, b, var='x'):
    return poly_txt([(a, var), (b, '')]) or '0'


def iterate(g, x1, n):
    out = [x1]
    for _ in range(n): out.append(g(out[-1]))
    return out


def fixed(g, x1, tol=1e-12, n=500):
    xs = x1
    for _ in range(n):
        nx = g(xs)
        if abs(nx - xs) < tol: return nx
        xs = nx
    raise AssertionError('iteration does not converge')


def d(v, k): return ('%.' + str(k) + 'f') % v


def dec(v):
    """a decimal coefficient as text: 0.25 -> '0.25', 0.5 -> '0.5'"""
    return ('%.4f' % v).rstrip('0').rstrip('.')


# ---------------------------------------------------------------- 2018 P1 Q5: trig quotient to A/(1 ± sin 2theta)
def f_2018p1q5():
    out = []
    for a_, b_, kind in [(5, 2, 's+'), (4, 3, 'c+'), (7, 2, 's-'), (3, 4, 'c-'), (9, 4, 's+')]:
        s_, c_ = sin(th), cos(th)
        num = s_ if kind[0] == 's' else c_
        den = b_ * s_ + b_ * c_ if kind[1] == '+' else b_ * c_ - b_ * s_
        y = a_ * num / den
        dy = simplify(diff(y, th))
        sg = '+' if kind[1] == '+' else '-'
        A_ = simplify(dy * (1 + (1 if sg == '+' else -1) * sin(2 * th)))
        assert A_.is_Rational, (kind, A_)
        dom = '-pi/4 < theta < 3pi/4' if sg == '+' else '-3pi/4 < theta < pi/4'
        numt = '%d %s theta' % (a_, 'sin' if kind[0] == 's' else 'cos')
        dent = ('%d sin theta + %d cos theta' % (b_, b_)) if sg == '+' else ('%d cos theta - %d sin theta' % (b_, b_))
        q = 'Given that\ny = %s/(%s)   %s\nshow that\ndy/dtheta = A/(1 %s sin 2theta)   %s\nwhere A is a rational constant to be found.' % (numt, dent, dom, sg, dom)
        sch = [['M1', 'applies the quotient rule (or the product rule) to %s/(%s)' % (numt, dent)],
               ['A1', 'a correct unsimplified derivative'],
               ['M1', 'expands (%s)^2 using sin^2 theta + cos^2 theta = 1 and 2 sin theta cos theta = sin 2theta: %d(1 %s sin 2theta)' % (dent, b_ * b_, sg)],
               ['dM1', 'the numerator simplifies to a constant, %s' % fr(A_ * b_ * b_)],
               ['A1', 'A = %s cso' % fr(A_)]]
        out.append(item(QUOT, 1800, q, scheme=sch, source='2018 P1 Q5', tpl='mk173_trig_quot',
                        expl='Two identities hide in the denominator: (sin theta %s cos theta)^2 = 1 %s sin 2theta. Codes follow the real 2018 P1 scheme. Also uses 1.5.5.' % (sg, sg)))
    return out


# ---------------------------------------------------------------- 2018 P2 Q14: logistic population
def f_2018p2q14():
    out = []
    for (a_, b_, c_, k_), what in zip([(1300, 4, 9, Q_(1, 5)), (800, 2, 6, Q_(1, 2)), (1200, 5, 7, Q_(1, 4)), (1100, 2, 9, Q_(2, 5)), (750, 3, 12, Q_(1, 5))],
                                      [('rabbits', 'in a nature reserve', 'months', 'in the reserve'), ('deer', 'on an island', 'years', 'on the island'), ('fish', 'in a lake', 'months', 'in the lake'),
                                       ('foxes', 'in a forest', 'years', 'in the forest'), ('beetles', 'on a farm', 'weeks', 'on the farm')]):
        N_ = a_ / (b_ + c_ * exp(-k_ * t))
        N0 = N_.subs(t, 0); L = Q_(a_, b_); M = Q_(a_) / (k_ * b_)
        assert N0.is_integer and simplify(diff(N_, t) - N_ * (L - N_) / M) == 0
        Tm = float(math.log(c_ / b_) / k_)
        # the rate of growth is greatest where d2N/dt2 = 0, at N = L/2
        r_ = diff(N_, t)
        assert abs(float(diff(r_, t).subs(t, Tm))) < 1e-9 and abs(float(N_.subs(t, Tm)) - float(L) / 2) < 1e-9
        animal, place, unit, there = what
        q = ('A scientist is studying a population of %s %s.\nThe number of %s, N, in the population, t %s after the start of the study, is modelled by the equation\n'
             'N = %d/(%d + %de^(-%st)),   t ∈ ℝ, t >= 0') % (animal, place, animal, unit, a_, b_, c_, dec(float(k_)))
        parts = [('Find the number of %s in the population at the start of the study.' % animal, [['B1', '%d' % N0]]),
                 ('Show that the rate of growth is given by dN/dt = N(%s - N)/%s' % (fr(L), fr(M)),
                  [['M1', 'differentiates: dN/dt = %d(%s)(%d)e^(-%st)/(%d + %de^(-%st))^2' % (a_, dec(float(k_)), c_, dec(float(k_)), b_, c_, dec(float(k_)))],
                   ['A1', 'a correct derivative'],
                   ['dM1', 'uses %de^(-%st) = %d/N - %d (or N = ...) to write dN/dt in terms of N only' % (c_, dec(float(k_)), a_, b_)],
                   ['A1*', 'dN/dt = N(%s - N)/%s *' % (fr(L), fr(M))]]),
                 ('The rate of growth is a maximum after T %s.\nFind, according to the model, the value of T.' % unit,
                  [['B1', 'the maximum of N(%s - N) is at N = %s' % (fr(L), fr(L / 2))],
                   ['M1', 'substitutes N = %s into the model: %s = %d/(%d + %de^(-%sT))' % (fr(L / 2), fr(L / 2), a_, b_, c_, dec(float(k_)))],
                   ['dM1', 'solves for T using logs: e^(-%sT) = %s' % (dec(float(k_)), fr(Q_(b_, c_)))],
                   ['A1', 'T = %s ln(%s) = awrt %s' % (fr(1 / k_), fr(Q_(c_, b_)), d(Tm, 2))]]),
                 ('According to the model, the maximum number of %s %s is P.\nState the value of P.' % (animal, there), [['B1', 'P = %s' % fr(L)]])]
        out.append(item(MIXED, 1900, q, parts=parts, source='2018 P2 Q14', tpl='mk173_logistic',
                        expl='The growth rate N(%s - N)/%s is a quadratic in N, greatest at half the limit. Codes follow the real 2018 P2 scheme. Also uses 1.6.6.' % (fr(L), fr(M))))
    return out


# ---------------------------------------------------------------- 2019 P1 Q3: quotient to A/(x + a)^n, then an inequality
def f_2019p1q3():
    out = []
    for k_, a_ in [(3, 1), (2, 2), (4, 1), (-3, 2), (1, 3)]:
        y = (k_ * x ** 2 + 2 * k_ * a_ * x) / (x + a_) ** 2
        dy = simplify(diff(y, x))
        A_ = 2 * k_ * a_ ** 2
        assert simplify(dy - A_ / (x + a_) ** 3) == 0
        numt = poly_txt([(k_, 'x^2'), (2 * k_ * a_, 'x')])
        ans = 'x < -%d' % a_ if A_ > 0 else 'x > -%d' % a_
        q = 'y = (%s)/(x + %d)^2   x != -%d' % (numt, a_, a_)
        parts = [('Show that dy/dx = A/(x + %d)^n where A and n are constants to be found.' % a_,
                  [['M1', 'quotient rule: ((x + %d)^2(%s) - (%s)(2(x + %d)))/(x + %d)^4' % (a_, lin(2 * k_, 2 * k_ * a_), numt, a_, a_)],
                   ['A1', 'a correct unsimplified derivative'],
                   ['dM1', 'cancels a factor of (x + %d)' % a_],
                   ['A1', 'A = %d, n = 3' % A_]]),
                 ('Hence deduce the range of values for x for which dy/dx < 0', [['B1', ans]])]
        out.append(item(QUOT, 1600, q, parts=parts, source='2019 P1 Q3', tpl='mk173_quot_power',
                        expl='Cancel (x + %d) or the power comes out as 4. The sign of dy/dx is the sign of %d(x + %d)^3. Codes follow the real 2019 P1 scheme.' % (a_, A_, a_)))
    return out


# ---------------------------------------------------------------- Nov 2020 P1 Q9: polynomial times e^(-mx), stationary points, ranges
def f_2020p1q9():
    out = []
    for c_, d_, m_, lam, mu in [(3, 6, 2, 2, 5), (2, 3, 1, 3, 1), (5, 8, 1, 2, 4), (1, 12, 2, 4, 2), (6, 2, 2, 3, 7)]:
        f = c_ * (x ** 2 - d_) * exp(-m_ * x)
        fd = simplify(diff(f, x))
        inner = -m_ * x ** 2 + 2 * x + m_ * d_
        assert simplify(fd - c_ * inner * exp(-m_ * x)) == 0
        rts = sorted(solve(inner, x)); assert all(r.is_integer for r in rts) and rts[0] < 0 < rts[1]
        lo, hi = rts
        fl, fh, f0 = simplify(f.subs(x, lo)), simplify(f.subs(x, hi)), f.subs(x, 0)
        assert N(fl) < 0 < N(fh) and f0 < 0
        g_min = simplify(lam * fl)
        h_lo, h_hi = lam * f0 - mu, simplify(lam * fh - mu)
        # inner = -m(x - lo)(x - hi); write the given form with a positive constant in front when m = 2
        if m_ == 2:
            form = '%d(%d + x - x^2)e^(-2x)' % (2 * c_, d_)
        else:
            form = '%s(%d + 2x - x^2)e^(-x)' % ('' if c_ == 1 else str(c_), d_)
        ex = 'e^(-2x)' if m_ == 2 else 'e^(-x)'
        def et(v):  # exact value k e^p as text
            v = simplify(v); co_, ep = v.as_coeff_Mul()
            p_ = simplify(log(ep)) if ep != 1 else 0
            return fr(co_) + ('' if ep == 1 else 'e^%s' % (('(%s)' % fr(p_)) if p_ < 0 or Q_(p_).q != 1 else fr(p_)))
        F = svgfig.Frame(lo - 1.2, hi + 2.5, float(fl) * 1.3, max(float(fh) * 6, -float(fl) * 0.5))
        F.axes(); F.curve(lambda xv: c_ * (xv * xv - d_) * math.exp(-m_ * xv), lo - 1.0, hi + 2.4); F.label(hi + 2.0, c_ * ((hi + 2) ** 2 - d_) * math.exp(-m_ * (hi + 2)), 'C', dy=-10)
        q = 'Figure 1 shows a sketch of the curve C with equation y = f(x) where\nf(x) = %d(x^2 - %d)%s   x ∈ ℝ' % (c_, d_, ex)
        q = q.replace('= 1(x^2', '= (x^2')
        parts = [("Show that f'(x) = %s" % form,
                  [['M1', 'product rule: %s ± %s' % (co(2 * c_, 'x ' + ex), co(c_ * m_, '(x^2 - %d)%s' % (d_, ex)))],
                   ['A1', "f'(x) = %s - %s" % (co(2 * c_, 'x ' + ex), co(c_ * m_, '(x^2 - %d)%s' % (d_, ex)))],
                   ['A1*', "factorises to f'(x) = %s *" % form]]),
                 ('Hence find, in simplest form, the exact coordinates of the stationary points of C.',
                  [['M1', "solves f'(x) = 0: x = %d and x = %d" % (lo, hi)],
                   ['A1', '(%d, %s)' % (lo, et(fl))],
                   ['A1', '(%d, %s)' % (hi, et(fh))]]),
                 ('The function g and the function h are defined by\ng(x) = %df(x)   x ∈ ℝ\nh(x) = %df(x) - %d   x >= 0\nFind (i) the range of g\n(ii) the range of h' % (lam, lam, mu),
                  [['B1ft', '(i) g(x) >= %s' % et(g_min)],
                   ['M1', '(ii) on x >= 0 the least value is at x = 0, h(0) = %d, and the greatest at x = %d' % (h_lo, hi)],
                   ['A1', '%d <= h(x) <= %s - %d' % (h_lo, et(lam * fh), mu)]])]
        out.append(item(PRODUCT, 1850, q, parts=parts, source='2020 Nov P1 Q9', diagram=F.svg(), tpl='mk173_prod_exp',
                        expl='The restricted domain moves the least value of h from the turning point to the end point x = 0. Scheme modelled on the real pattern (no official Nov 2020 P1 scheme held). Also uses 1.2.7.'))
    return out


# ---------------------------------------------------------------- Nov 2021 P1 Q4: turning point of x^2 + ln(quadratic), iteration, root check
def f_2021p1q4():
    out = []
    for p_, q_, r_, x1 in [(1, 2, 3, Q_(3, 10)), (3, 6, 4, Q_(1, 2)), (1, 4, 5, Q_(2, 5)), (2, 3, 4, Q_(3, 10)), (1, 3, 4, Q_(3, 10))]:
        assert q_ * q_ < 4 * p_ * r_
        f = x ** 2 + log(p_ * x ** 2 - q_ * x + r_)
        from sympy import cancel
        cub = Poly(cancel(diff(f, x) * (p_ * x ** 2 - q_ * x + r_)), x)
        g_ = math.gcd(*[int(c) for c in cub.all_coeffs()])
        cub = Poly(cub.as_expr() / g_, x)
        rr = real_roots(cub)
        assert len(rr) == 1
        al = float(rr[0]); assert 0 < al < 1
        cs = [int(v) for v in cub.all_coeffs()]  # a3 x^3 + a2 x^2 + a1 x + a0 with a1 > 0
        a3, a2, a1, a0 = cs
        assert a1 > 0 and a0 < 0
        gfun = lambda xv: (-a0 - a2 * xv * xv - a3 * xv ** 3) / a1
        xs = iterate(gfun, float(x1), 3)
        lim = fixed(gfun, float(x1))
        assert abs(lim - al) < 1e-9
        a3d = round(al, 3)
        lo_, hi_ = a3d - 0.0005, a3d + 0.0005
        F = lambda xv: a3 * xv ** 3 + a2 * xv ** 2 + a1 * xv + a0
        assert F(lo_) * F(hi_) < 0 and abs(al - a3d) < 0.0004
        cubt = poly_txt([(a3, 'x^3'), (a2, 'x^2'), (a1, 'x'), (a0, '')])
        itt = 'x_(n+1) = (%s)/%d' % (poly_txt([(-a0, ''), (-a2, 'x_n^2'), (-a3, 'x_n^3')]), a1)
        quad = poly_txt([(p_, 'x^2'), (-q_, 'x'), (r_, '')])
        q = 'The curve with equation y = f(x) where\nf(x) = x^2 + ln(%s)\nhas a single turning point at x = alpha' % quad
        parts = [('Show that alpha is a solution of the equation\n%s = 0' % cubt,
                  [['M1', 'chain rule on the log: d/dx ln(%s) = (%s)/(%s)' % (quad, lin(2 * p_, -q_), quad)],
                   ["A1", "f'(x) = 2x + (%s)/(%s)" % (lin(2 * p_, -q_), quad)],
                   ['dM1', "sets f'(x) = 0 and multiplies by %s" % ('(' + quad + ')')],
                   ['A1*', '%s = 0 *' % cubt]]),
                 ('The iterative formula\n%s\nis used to find an approximate value for alpha.\nStarting with x_1 = %s\ncalculate, giving each answer to 4 decimal places,\n(i) the value of x_2\n(ii) the value of x_4' % (itt, dec(float(x1))),
                  [['M1', 'uses the formula once: x_2 = (%s)/%d' % (poly_txt([(-a0, ''), (-a2, '(%s)^2' % dec(float(x1))), (-a3, '(%s)^3' % dec(float(x1)))]).replace('(1)', '1'), a1)],
                   ['A1', 'x_2 = %s' % d(xs[1], 4)],
                   ['A1', 'x_4 = %s' % d(xs[3], 4)]]),
                 ('Using a suitable interval and a suitable function that should be stated,\nshow that alpha is %s to 3 decimal places.' % d(a3d, 3),
                  [['M1', 'chooses [%s, %s] and evaluates g(x) = %s at both ends: g(%s) = %.4g, g(%s) = %.4g' % (d(lo_, 4), d(hi_, 4), cubt, d(lo_, 4), F(lo_), d(hi_, 4), F(hi_))],
                   ['A1', 'a change of sign and g is continuous, so alpha = %s to 3 decimal places' % d(a3d, 3)]])]
        out.append(item(CHAIN, 1800, q, parts=parts, source='2021 Nov P1 Q4', tpl='mk173_ln_iter',
                        expl='The chain rule on ln(...) is the first mark; the last mark needs a sign change AND the word continuous. Codes follow the real Nov 2021 P1 scheme. Also uses 1.9.0 and 1.9.1.'))
    return out


# ---------------------------------------------------------------- Nov 2021 P1 Q14: a surd quotient with a hidden difference of two squares
def f_2021p1q14():
    out = []
    # y = (m^2 x - a^2)/(s(a + m sqrt(x))) = (m sqrt(x) - a)/s
    for m_, a_, s_ in [(1, 4, 3), (1, 5, 2), (2, 3, 1), (1, 3, 2), (3, 1, 2)]:
        y = (m_ ** 2 * x - a_ ** 2) / (s_ * (a_ + m_ * sqrt(x)))
        dy = simplify(diff(y, x))
        A_ = Q_(2 * s_, m_)
        xp = symbols('xp', positive=True)
        assert simplify(dy.subs(x, xp) - 1 / (A_ * sqrt(xp))) == 0
        numt = lin(m_ * m_, -a_ * a_)
        dent = poly_txt([(s_ * a_, ''), (s_ * m_, 'sqrt(x)')])
        q = 'Given that\ny = (%s)/(%s)   x > 0\nshow that\ndy/dx = 1/(A sqrt(x))   x > 0\nwhere A is a constant to be found.' % (numt, dent)
        sch = [['M1', 'quotient rule (or product rule) with d/dx(%s) = %s' % (dent, co(Q_(s_ * m_, 2), 'x^(-1/2)'))],
               ['A1', 'a correct unsimplified derivative'],
               ['M1', 'combines into a single fraction and simplifies'],
               ['A1', 'A = %s' % fr(A_)],
               ['', 'Alternative: %s = (%s)(%s), so y = (%s)/%d, then M1 A1 M1 A1 in the same way' % (numt, lin(m_, -a_).replace('x', ' sqrt(x)').strip(), lin(m_, a_).replace('x', ' sqrt(x)').strip(), lin(m_, -a_).replace('x', ' sqrt(x)').strip(), s_) if s_ != 1 else
                'Alternative: %s = (%s)(%s), so y = %s, then M1 A1 M1 A1 in the same way' % (numt, lin(m_, -a_).replace('x', ' sqrt(x)').strip(), lin(m_, a_).replace('x', ' sqrt(x)').strip(), lin(m_, -a_).replace('x', ' sqrt(x)').strip())]]
        out.append(item(QUOT, 1850, q, scheme=sch, source='2021 Nov P1 Q14', tpl='mk173_surd_quot',
                        expl='The numerator is a difference of two squares, so y simplifies before you differentiate. Codes follow the real Nov 2021 P1 scheme. Also uses 1.2.1.'))
    return out


# ---------------------------------------------------------------- 2022 P1 Q8 and 2025 P1 Q9: speed models, maximum, iteration
def speed_fig(vf, Tv):
    F = svgfig.Frame(-0.06 * Tv, Tv * 1.15, -0.12 * max(vf(Tv * i / 200) for i in range(201)), 1.25 * max(vf(Tv * i / 200) for i in range(201)))
    F.axes('t', 'v'); F.curve(vf, 0, Tv); F.tick(Tv, 'T')
    return F.svg()


def f_2022p1q8():
    out = []
    for a_, b_, t1 in [(14, Q_(1, 2), 8), (9, Q_(3, 10), 8), (8, Q_(2, 5), 6), (15, Q_(1, 2), 8), (6, Q_(1, 5), 8)]:
        Tv = a_ / b_; assert Tv.is_integer
        K = Q_(a_ + b_, b_)
        v = (a_ - b_ * t) * log(t + 1)
        gfun = lambda tv: float(K) / (1 + math.log(tv + 1)) - 1
        ts = iterate(gfun, t1, 2); tm = fixed(gfun, t1)
        assert abs(float(diff(v, t).subs(t, tm))) < 1e-9 and 0 < tm < Tv
        vf = lambda tv: (a_ - float(b_) * tv) * math.log(tv + 1)
        q = ('A car stops at two sets of traffic lights.\nFigure 1 shows a graph of the speed of the car, v m s^-1, as it travels between the two sets of traffic lights.\n'
             'The car takes T seconds to travel between the two sets of traffic lights.\nThe speed of the car is modelled by the equation\n'
             'v = (%d - %st) ln(t + 1)   0 <= t <= T\nwhere t seconds is the time after the car leaves the first set of traffic lights.\nAccording to the model,') % (a_, dec(float(b_)))
        parts = [('find the value of T', [['B1', 'T = %d' % Tv]]),
                 ('show that the maximum speed of the car occurs when\nt = %s/(1 + ln(t + 1)) - 1' % fr(K),
                  [['M1', 'product rule: dv/dt = -%s ln(t + 1) + (%d - %st)/(t + 1)' % (dec(float(b_)), a_, dec(float(b_)))],
                   ['A1', 'a correct dv/dt'],
                   ['dM1', 'sets dv/dt = 0, multiplies by (t + 1) and writes %d - %st as %s - %s(t + 1)' % (a_, dec(float(b_)), dec(float(a_ + b_)), dec(float(b_)))],
                   ['A1*', 't + 1 = %s/(1 + ln(t + 1)), so t = %s/(1 + ln(t + 1)) - 1 * cso' % (fr(K), fr(K))]]),
                 ('Using the iteration formula\nt_(n+1) = %s/(1 + ln(t_n + 1)) - 1\nwith t_1 = %d\n(i) find the value of t_3 to 3 decimal places,\n(ii) find, by repeated iteration, the time taken for the car to reach maximum speed.' % (fr(K), t1),
                  [['M1', 'iterates once: t_2 = %s/(1 + ln %d) - 1 = %s' % (fr(K), t1 + 1, d(ts[1], 3))],
                   ['A1', 't_3 = awrt %s' % d(ts[2], 3)],
                   ['A1', 'awrt %s seconds' % d(tm, 3)]])]
        out.append(item(PRODUCT, 1800, q, parts=parts, source='2022 P1 Q8', diagram=speed_fig(vf, float(Tv)), tpl='mk173_speed_ln',
                        expl='Product rule, then the trick: %d - %st = %s - %s(t + 1) gives the given form. Scheme modelled on the real pattern (no official 2022 P1 scheme held). Also uses 1.9.1.' % (a_, dec(float(b_)), dec(float(a_ + b_)), dec(float(b_)))))
    return out


def f_2025p1q9():
    out = []
    for A_, k_, t1 in [(12, Q_(1, 4), 6), (20, Q_(1, 5), 10), (10, Q_(1, 2), 3), (18, Q_(1, 4), 7), (25, Q_(1, 5), 10)]:
        m_ = 1 / k_  # t = m ln(A m/(t + m))
        Tv = float(m_) * math.log(A_)
        v = A_ * t - t * exp(k_ * t)
        gfun = lambda tv: float(m_) * math.log(A_ * float(m_) / (tv + float(m_)))
        ts = iterate(gfun, t1, 2); tm = fixed(gfun, t1)
        assert abs(float(diff(v, t).subs(t, tm))) < 1e-8 and 0 < tm < Tv
        vf = lambda tv: A_ * tv - tv * math.exp(float(k_) * tv)
        kt_ = dec(float(k_))
        q = ('A racing car is driven along a straight road.\nFigure 1 shows a graph of the speed of the car as it travels along the road.\n'
             'The car starts from rest and is driven for T seconds before stopping.\nThe speed of the car is modelled by the equation\n'
             'v = %dt - te^(%st)   0 <= t <= T\nwhere t seconds is the time after the car starts to move.\nAccording to the model,') % (A_, kt_)
        parts = [('find the value of T, giving your answer to one decimal place,',
                  [['M1', 'v = 0 with t ≠ 0 gives e^(%sT) = %d' % (kt_, A_)], ['A1', 'T = %s ln %d = awrt %s' % (fr(m_), A_, d(Tv, 1))]]),
                 ('show that the maximum speed of the car occurs when\nt = %s ln(%s/(t + %s))' % (fr(m_), fr(A_ * m_), fr(m_)),
                  [['M1', 'product rule on te^(%st)' % kt_],
                   ['A1', 'dv/dt = %d - e^(%st) - %ste^(%st)' % (A_, kt_, kt_, kt_)],
                   ['dM1', 'sets dv/dt = 0, writes e^(%st)(1 + %st) = %d and takes logs' % (kt_, kt_, A_)],
                   ['A1*', 't = %s ln(%s/(t + %s)) * cso' % (fr(m_), fr(A_ * m_), fr(m_))]]),
                 ('Using the iteration formula\nt_(n+1) = %s ln(%s/(t_n + %s))   with t_1 = %d\n(i) find the value of t_3 to 3 decimal places,\n(ii) find, by repeated iteration, the time taken for the car to reach maximum speed.' % (fr(m_), fr(A_ * m_), fr(m_), t1),
                  [['M1', 'iterates once: t_2 = %s' % d(ts[1], 3)],
                   ['A1', 't_3 = awrt %s' % d(ts[2], 3)],
                   ['A1', 'awrt %s seconds' % d(tm, 3)]])]
        out.append(item(PRODUCT, 1800, q, parts=parts, source='2025 P1 Q9', diagram=speed_fig(vf, Tv), tpl='mk173_speed_exp',
                        expl='Product rule on te^(%st), then e^(%st)(1 + %st) = %d and logs give the iteration. Scheme modelled on the real pattern (no official 2025 P1 scheme held). Also uses 1.6.4 and 1.9.1.' % (kt_, kt_, kt_, A_)))
    return out


# ---------------------------------------------------------------- 2022 P2 Q12: e^(mx)/(px^2 + k), range of k for a stationary point
def f_2022p2q12():
    out = []
    for m_, p_ in [(2, 3), (4, 2), (3, 5), (5, 2), (2, 7)]:
        kk = symbols('k', positive=True)
        f = exp(m_ * x) / (p_ * x ** 2 + kk)
        quad = m_ * p_ * x ** 2 - 2 * p_ * x + m_ * kk
        gx = exp(m_ * x) / (p_ * x ** 2 + kk) ** 2
        assert simplify(diff(f, x) - quad * gx) == 0
        kmax = Q_(p_, m_ ** 2)
        # at least one stationary point <=> discriminant >= 0
        assert simplify((2 * p_) ** 2 - 4 * m_ * p_ * m_ * kmax) == 0
        quadt = '%dx^2 - %dx + %dk' % (m_ * p_, 2 * p_, m_)
        q = 'The function f is defined by\nf(x) = e^(%dx)/(%dx^2 + k)\nwhere k is a positive constant.' % (m_, p_)
        parts = [("Show that\nf'(x) = (%s)g(x)\nwhere g(x) is a function to be found." % quadt,
                  [['M1', 'quotient rule: (%de^(%dx)(%dx^2 + k) - %dx e^(%dx))/(%dx^2 + k)^2' % (m_, m_, p_, 2 * p_, m_, p_)],
                   ['A1', 'a correct derivative'],
                   ['A1', 'g(x) = e^(%dx)/(%dx^2 + k)^2' % (m_, p_)]]),
                 ('Given that the curve with equation y = f(x) has at least one stationary point,\nfind the range of possible values of k.',
                  [['M1', "f'(x) = 0 needs %s = 0, as g(x) > 0" % quadt],
                   ['dM1', 'discriminant >= 0: %d - %dk >= 0' % ((2 * p_) ** 2, 4 * m_ * p_ * m_)],
                   ['A1', '0 < k <= %s' % fr(kmax)]])]
        out.append(item(QUOT, 1800, q, parts=parts, source='2022 P2 Q12', tpl='mk173_quot_k',
                        expl='"At least one" stationary point means the discriminant is >= 0, and k > 0 is the other end. Scheme modelled on the real pattern (no official 2022 P2 scheme held). Also uses 1.2.2.'))
    return out


# ---------------------------------------------------------------- 2023 P1 Q15: quotient and chain, iteration with a staircase, root check
def f_2023p1q15():
    out = []
    for c_, d_, x1 in [(5, 3, 1), (3, 4, 1), (4, 6, Q_(3, 2)), (9, 5, Q_(3, 2))]:
        E = exp(3 * x)
        f = c_ * x * exp(x) / sqrt(E - d_)
        target = c_ * exp(x) * (E * (2 - x) - 2 * d_ * x - 2 * d_) / (2 * (E - d_) ** Q_(3, 2))
        for xv in [0.9, 1.3, 2.0]:
            assert abs(float(diff(f, x).subs(x, xv)) - float(target.subs(x, xv))) < 1e-9
        g = lambda xv: (2 * math.exp(3 * xv) - 2 * d_) / (math.exp(3 * xv) + 2 * d_)
        lo = math.log(d_) / 3
        grid = [lo + 0.0005 * (i + 1) for i in range(8000)]
        roots = [(a + b) / 2 for a, b in zip(grid, grid[1:]) if (g(a) - a) * (g(b) - b) < 0]
        assert len(roots) == 2
        al = roots[0]
        from scipy.optimize import brentq
        al = brentq(lambda xv: g(xv) - xv, al - 0.001, al + 0.001); be = brentq(lambda xv: g(xv) - xv, roots[1] - 0.001, roots[1] + 0.001)
        xs = iterate(g, float(x1), 1); lim = fixed(g, float(x1))
        assert abs(lim - be) < 1e-9 and al < float(x1) < be
        a3 = round(al, 3); assert abs(al - a3) < 0.0004
        h = lambda xv: xv - g(xv)
        assert h(a3 - 0.0005) * h(a3 + 0.0005) < 0
        F = svgfig.Frame(-0.15, be * 1.25, -0.25, be * 1.2)
        F.axes(); F.curve(g, lo + 0.01, be * 1.2); F.line(0, 0, be * 1.18, be * 1.18, width=1.1)
        for v, s_ in [(al, 'α'), (1 if x1 == 1 else float(x1), '1' if x1 == 1 else dec(float(x1))), (be, 'β')]:
            F.vline(v, 0, v, dashed=True); F.tick(v, s_)
        F.label(be * 1.18, be * 1.18, 'y = x', it=False, dx=-4, dy=-8, anchor='end')
        gt = '(2e^(3x) - %d)/(e^(3x) + %d)' % (2 * d_, 2 * d_)
        q = 'A curve has equation y = f(x), where\nf(x) = (%dxe^x)/sqrt(e^(3x) - %d)   x > (1/3)ln %d' % (c_, d_, d_)
        parts = [("Show that\nf'(x) = %de^x(e^(3x)(2 - x) + Ax + B)/(2(e^(3x) - %d)^(3/2))\nwhere A and B are constants to be found." % (c_, d_),
                  [['M1', 'quotient rule (or product rule with (e^(3x) - %d)^(-1/2))' % d_],
                   ['B1', 'chain rule: d/dx (e^(3x) - %d)^(1/2) = (3/2)e^(3x)(e^(3x) - %d)^(-1/2)' % (d_, d_)],
                   ['A1', 'a correct unsimplified derivative'],
                   ['dM1', 'takes out the common factor %de^x(e^(3x) - %d)^(-3/2)' % (c_, d_)],
                   ['A1', 'A = %d, B = %d' % (-2 * d_, -2 * d_)]]),
                 ('Hence show that the x coordinates of the turning points of the curve are solutions of the equation\nx = %s' % gt,
                  [['M1', "sets the bracket = 0: e^(3x)(2 - x) - %dx - %d = 0" % (2 * d_, 2 * d_)],
                   ['A1*', 'x(e^(3x) + %d) = 2e^(3x) - %d, so x = %s *' % (2 * d_, 2 * d_, gt)]]),
                 ('The equation x = %s has two positive roots alpha and beta where beta > alpha.\nA student uses the iteration formula\nx_(n+1) = %s\nin an attempt to find approximations for alpha and beta.\nFigure 1 shows a plot of part of the curve with equation y = %s and part of the line with equation y = x.\nUsing Figure 1, draw a staircase diagram to show that the iteration formula starting with x_1 = %s can be used to find an approximation for beta.' % (gt, gt.replace('x)', 'x_n)'), gt, dec(float(x1))),
                  [['B1', 'a staircase from x_1 = %s moving towards beta' % dec(float(x1))]]),
                 ('Use the iteration formula with x_1 = %s, to find, to 3 decimal places,\n(i) the value of x_2\n(ii) the value of beta' % dec(float(x1)),
                  [['M1', 'substitutes x_1 = %s into the formula' % dec(float(x1))],
                   ['A1', 'x_2 = %s' % d(xs[1], 3)],
                   ['A1', 'beta = %s' % d(be, 3)]]),
                 ('Using a suitable interval and a suitable function that should be stated\nshow that alpha = %s to 3 decimal places.' % d(a3, 3),
                  [['M1', 'h(x) = x - %s with h(%s) = %.3g and h(%s) = %.3g' % (gt, d(a3 - 0.0005, 4), h(a3 - 0.0005), d(a3 + 0.0005, 4), h(a3 + 0.0005))],
                   ['A1', 'a change of sign and h is continuous, so alpha = %s to 3 decimal places' % d(a3, 3)]])]
        out.append(item(MIXED, 2000, q, parts=parts, source='2023 P1 Q15', diagram=F.svg(), tpl='mk173_quot_iter',
                        expl='A quotient with a chain rule inside, then iteration: alpha repels (gradient of the curve > 1 there), beta attracts. Codes follow the real 2023 P1 scheme. Also uses 1.9.0 and 1.9.1.'))
    return out


# ---------------------------------------------------------------- 2024 P1 Q5: linear over (x^2 + c), decreasing interval
def f_2024p1q5():
    out = []
    for p_, q_, c_ in [(1, 1, 8), (2, 1, 2), (3, 3, 3), (1, 2, 5), (1, 3, 7)]:
        f = (p_ * x - q_) / (x ** 2 + c_)
        num = expand(simplify(diff(f, x) * (x ** 2 + c_) ** 2))
        rts = sorted(solve(num, x)); assert len(rts) == 2 and all(r.is_integer for r in rts)
        a_, b_, cc = [Poly(num, x).coeff_monomial(x ** i) for i in (2, 1, 0)]
        assert a_ < 0
        q = 'The function f is defined by\nf(x) = (%s)/(x^2 + %d)   x ∈ ℝ' % (lin(p_, -q_), c_)
        parts = [("Show that\nf'(x) = (ax^2 + bx + c)/(x^2 + %d)^2\nwhere a, b and c are constants to be found." % c_,
                  [['M1', 'quotient rule: (%s(x^2 + %d) - 2x(%s))/(x^2 + %d)^2' % (p_ if p_ != 1 else '', c_, lin(p_, -q_), c_)],
                   ['A1', 'a correct unsimplified derivative'],
                   ['A1', 'a = %d, b = %d, c = %d' % (a_, b_, cc)]]),
                 ('Hence, using algebra, find the values of x for which f is decreasing.\nYou must show each step in your working.',
                  [['M1', "f'(x) < 0: %s < 0 (the denominator is positive)" % poly_txt([(a_, 'x^2'), (b_, 'x'), (cc, '')])],
                   ['M1', 'critical values x = %d and x = %d' % tuple(rts)],
                   ['A1', 'x < %d or x > %d' % tuple(rts)]])]
        out.append(item(QUOT, 1600, q, parts=parts, source='2024 P1 Q5', tpl='mk173_quot_decr',
                        expl='The sign of f\'(x) is the sign of the numerator; a negative x^2 coefficient means the outside region. Scheme modelled on the real pattern (no official 2024 P1 scheme held). Also uses 1.2.4 and 1.7.2.'))
    return out


# ---------------------------------------------------------------- 2024 P2 Q6: equal derivatives, iteration
def f_2024p2q6():
    out = []
    for p_, q_, x1 in [(2, 1, Q_(7, 10)), (3, 1, Q_(6, 10)), (5, 2, Q_(6, 10)), (6, 1, Q_(5, 10)), (2, 3, Q_(1))]:
        r_ = 2 * p_
        fx = exp(p_ * x ** 2 - q_); gx = r_ * log(x)
        G = lambda xv: math.sqrt((q_ - 2 * math.log(xv)) / p_)
        xs = iterate(G, float(x1), 1); al = fixed(G, float(x1))
        assert abs(float(diff(fx, x).subs(x, al) - diff(gx, x).subs(x, al))) < 1e-7
        assert abs(p_ * al * al + 2 * math.log(al) - q_) < 1e-9
        F = svgfig.Frame(-0.1, 1.9 * al + 0.4, -2.5, 6)
        F.axes(); F.curve(lambda xv: math.exp(p_ * xv * xv - q_), 0.0, 1.9 * al + 0.3); F.curve(lambda xv: r_ * math.log(xv), 0.05, 1.9 * al + 0.3)
        xe = math.sqrt((math.log(5.5) + q_) / p_)
        F.label(xe, 5.5, 'y = f(x)', it=False, dx=-6, anchor='end'); F.label(1.9 * al + 0.3, r_ * math.log(1.9 * al + 0.3), 'y = g(x)', it=False, dx=-2, dy=30, anchor='end')
        q = 'Figure 1 shows a sketch of the curves with equations y = f(x) and y = g(x) where\nf(x) = e^(%dx^2 - %d)   x > 0\ng(x) = %d ln x   x > 0' % (p_, q_, r_)
        parts = [("Find\n(i) f'(x)\n(ii) g'(x)", [['B1', "f'(x) = %dxe^(%dx^2 - %d)" % (2 * p_, p_, q_)], ['B1', "g'(x) = %d/x" % r_]]),
                 ("Given that f'(x) = g'(x) at x = alpha\nshow that alpha satisfies the equation\n%dx^2 + 2 ln x - %d = 0" % (p_, q_),
                  [['M1', 'x^2 e^(%dx^2 - %d) = 1 and takes logs' % (p_, q_)],
                   ['A1*', '%dx^2 - %d + 2 ln x = 0 *' % (p_, q_)]]),
                 ('The iterative formula\nx_(n+1) = sqrt((%d - 2 ln x_n)/%d)\nis used with x_1 = %s to find an approximate value for alpha.\nCalculate, giving each answer to 4 decimal places,\n(i) the value of x_2\n(ii) the value of alpha' % (q_, p_, dec(float(x1))),
                  [['M1', 'substitutes x_1 = %s into the formula' % dec(float(x1))],
                   ['A1', 'x_2 = %s' % d(xs[1], 4)],
                   ['A1', 'alpha = %s' % d(al, 4)]])]
        out.append(item(CHAIN, 1650, q, parts=parts, source='2024 P2 Q6', diagram=F.svg(), tpl='mk173_equal_grad',
                        expl='The chain rule on e^(%dx^2 - %d), then cancel and take logs. Codes follow the real 2024 P2 scheme. Also uses 1.9.1.' % (p_, q_)))
    return out


FAMILIES = [f_2018p1q5, f_2018p2q14, f_2019p1q3, f_2020p1q9, f_2021p1q4, f_2021p1q14, f_2022p1q8, f_2022p2q12, f_2023p1q15,
            f_2024p1q5, f_2024p2q6, f_2025p1q9]
TPL_RATE = {'mk173_trig_quot': 1800, 'mk173_logistic': 1900, 'mk173_quot_power': 1600, 'mk173_prod_exp': 1850, 'mk173_ln_iter': 1800,
            'mk173_surd_quot': 1850, 'mk173_speed_ln': 1800, 'mk173_quot_k': 1800, 'mk173_quot_iter': 2000, 'mk173_quot_decr': 1600,
            'mk173_equal_grad': 1650, 'mk173_speed_exp': 1800}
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
