"""Maths mock bank: 1.2.5 Polynomials (17 Dec 2026). Twins of the real 9MA0 questions on this topic
(docs/pure-guide-evidence.md). 2018 P2 Q6 is already twinned in 1.5.6 (t_mock156.f_cubic_tan), so it is not repeated.
Same part structure, marks and wording as the real question; scheme codes from the real schemes where held.
Every answer is checked with sympy."""
import math
from sympy import Rational as Q_, sqrt, symbols, solve, expand, factor, Poly, quo, rem, discriminant, nsimplify, simplify, sqrt as S_
from core import Q, text_key
import svgfig
from t_mock184 import fr, co, poly_txt

T = '1.2.5 Polynomials'
FT, CUB, MEET = 'Factor theorem', 'Factorising and solving cubics', 'Intersections leading to a cubic'
NC_D = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
x, a_ = symbols('x a')
RATE = {}


def item(sub, rate, q, parts=None, expl='', source='', diagram=None, tpl=''):
    def tidy(t):
        import re
        t = t.replace('**', '^').replace('*', ' ').replace('  ', ' ')
        return re.sub(r'(?<![\^\d])(\d) ([xa])\b', r'\1\2', t)
    parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def cub(cs, v='x'):
    return poly_txt([(cs[0], v + '^3'), (cs[1], v + '^2'), (cs[2], v), (cs[3], '')])


def lin(r):
    """factor (x - r) as text"""
    r = nsimplify(r)
    if r.q == 1: return '(x %s %d)' % ('-' if r > 0 else '+', abs(r))
    return '(%dx %s %d)' % (r.q, '-' if r > 0 else '+', abs(r.p))


def qsurd(A, B, C):
    """roots of Ax^2 + Bx + C as simplified text (-B ± s√n)/(2A): returns {+1: text, -1: text}"""
    d = B * B - 4 * A * C
    s_, n = 1, d
    for f_ in range(int(math.isqrt(d)), 1, -1):
        if d % (f_ * f_) == 0:
            s_, n = f_, d // (f_ * f_); break
    g = math.gcd(math.gcd(abs(B), s_), 2 * A)
    b_, s2, den = -B // g, s_ // g, 2 * A // g
    rt = ('√%d' % n) if s2 == 1 else ('%d√%d' % (s2, n))
    out = {}
    for sg in (1, -1):
        num = ('%s %s %s' % (b_, '+' if sg > 0 else '-', rt)) if b_ != 0 else (('' if sg > 0 else '-') + rt)
        out[sg] = num if den == 1 else '(%s)/%d' % (num, den)
    return out


# ---------------------------------------------------------------- 2019 P1 Q1: unknown in the x^2 coefficient and the constant
def f_ft_two_a():
    out = []
    for c3, m, c1, k, r in [(4, 5, -7, -2, -2), (2, 1, 8, 3, -2), (1, -2, -15, -2, -1), (3, 5, 8, -2, -1), (3, -2, -11, 2, -4)]:
        f = c3 * x ** 3 + (a_ + m) * x ** 2 + c1 * x + k * a_
        sol = solve(f.subs(x, r), a_); assert len(sol) == 1
        av = sol[0]; assert av.is_integer and av != 0, (c3, m, c1, k, r, av)
        fv = expand(f.subs(a_, av)); assert fv.subs(x, r) == 0
        x2 = '(a %s %d)x^2' % ('+' if m > 0 else '-', abs(m)) if m else 'ax^2'
        ft = '%s + %s %s %s' % (co(c3, 'x^3'), x2, '+' if c1 > 0 else '-', co(abs(c1), 'x')) + ' ' + ('+ ' + co(k, 'a') if k > 0 else '- ' + co(-k, 'a'))
        q_ = 'f(x) = %s\nwhere a is a constant.\nGiven that %s is a factor of f(x), find the value of a.' % (ft, lin(r))
        parts = [('Find the value of a.',
                  [['M1', 'sets f(%d) = 0' % r],
                   ['dM1', 'solves the linear equation in a'],
                   ['A1', 'a = %d' % av]])]
        out.append(item(FT, 1600, q_, parts=parts, source='2019 P1 Q1', tpl='mk125_ft_two_a',
                        expl='By the factor theorem f(%d) = 0. Substituting x = %d gives a linear equation in a, so a = %d. Twin of 2019 P1 Q1.' % (r, r, av)))
    return out


# ---------------------------------------------------------------- 2021 Nov P1 Q1: unknown in the x^3 and x terms
def f_ft_cubic_x():
    out = []
    for b, cx, d, e, r in [(6, 1, 7, -9, -1), (2, 1, -3, 8, 2), (-7, 2, 2, 8, 1), (9, 2, -1, 5, -1), (2, -4, 7, -12, 1)]:
        f = a_ * x ** 3 + b * x ** 2 + (cx * a_ + d) * x + e
        sol = solve(f.subs(x, r), a_); assert len(sol) == 1
        av = sol[0]; assert av.is_integer and av != 0, (b, cx, d, e, r, av)
        inner = ('%s %s %d' % (co(cx, 'a'), '+' if d > 0 else '-', abs(d))) if cx > 0 else ('%d - %s' % (d, co(-cx, 'a')))
        ft = 'ax^3 %s %s + (%s)x %s %d' % ('+' if b > 0 else '-', co(abs(b), 'x^2'), inner, '+' if e > 0 else '-', abs(e))
        q_ = 'f(x) = %s\nwhere a is a constant.\nGiven that %s is a factor of f(x), find the value of a.\nYou must make your method clear.' % (ft, lin(r))
        parts = [('Find the value of a.',
                  [['M1', 'attempts f(%d) = 0' % r],
                   ['M1', 'solves the resulting linear equation in a'],
                   ['A1', 'a = %d' % av]])]
        out.append(item(FT, 1600, q_, parts=parts, source='2021 Nov P1 Q1', tpl='mk125_ft_cubic_x',
                        expl='Set f(%d) = 0 (factor theorem). Watch the powers: a(%d)^3 is %d a, not a^3. Collect the a terms: a = %d. Twin of 2021 Nov P1 Q1.' % (r, r, r ** 3, av)))
    return out


# ---------------------------------------------------------------- 2022 P1 Q2: (x - p)(x^2 + qx + k) - c, factor gives k
def f_ft_product():
    out = []
    for p, q, c, r in [(1, 4, 20, -3), (2, 2, 40, -3), (3, -3, 20, -2), (1, 4, 60, -4), (3, 2, 42, -4)]:
        k = symbols('k')
        f = (x - p) * (x ** 2 + q * x + k) - c
        sol = solve(f.subs(x, r), k); kv = sol[0]
        assert kv.is_integer, (p, q, c, r, kv)
        q_ = 'f(x) = (x - %d)(%s + k) - %d\nwhere k is a constant.\nGiven that %s is a factor of f(x), find the value of k.' % (p, poly_txt([(1, 'x^2'), (q, 'x')]), c, lin(r))
        parts = [('Find the value of k.',
                  [['M1', 'attempts f(%d) = 0' % r],
                   ['M1', 'solves the linear equation in k'],
                   ['A1', 'k = %d' % kv]])]
        out.append(item(FT, 1620, q_, parts=parts, source='2022 P1 Q2', tpl='mk125_ft_product',
                        expl='f(%d) = (%d)(%d + k) - %d = 0, which is linear in k: k = %d. No need to expand the product first. Twin of 2022 P1 Q2.' % (
                            r, r - p, r * r + q * r, c, kv)))
    return out


# ---------------------------------------------------------------- 2024 P1 Q1: k in the x term and the constant
def f_ft_k_two():
    out = []
    for c3, c2, m, r in [(2, -3, 17, 1), (4, -11, 13, 1), (5, -9, 13, 2), (3, -13, 20, 5), (3, -5, 20, 3)]:
        k = symbols('k')
        g = c3 * x ** 3 + c2 * x ** 2 + (k + m) * x + k
        kv = solve(g.subs(x, r), k)[0]; assert kv.is_integer, (c3, c2, m, r, kv)
        gt = '%s %s %s + (k %s %d)x + k' % (co(c3, 'x^3'), '+' if c2 > 0 else '-', co(abs(c2), 'x^2'), '+' if m > 0 else '-', abs(m))
        q_ = 'g(x) = %s\nwhere k is a constant.\nGiven that (x - %d) is a factor of g(x), find the value of k.' % (gt, r)
        parts = [('Find the value of k.',
                  [['M1', 'attempts g(%d) = 0' % r],
                   ['dM1', 'collects the k terms and solves: %dk = %d' % (r + 1, kv * (r + 1))],
                   ['A1', 'k = %d' % kv]])]
        out.append(item(FT, 1600, q_, parts=parts, source='2024 P1 Q1', tpl='mk125_ft_k_two',
                        expl='g(%d) = 0. The k terms give %dk + k = %dk, so k = %d. Twin of 2024 P1 Q1.' % (r, r, r + 1, kv)))
    return out


# ---------------------------------------------------------------- 2025 P2 Q1: factorise completely with a common factor
def f_factorise():
    out = []
    for k, p, q in [(3, 2, 5), (4, 4, -3), (5, -2, -6), (2, 3, 12), (6, 1, -7)]:
        f = expand(k * x * (x - p) * (x - q))
        cs = Poly(f, x).all_coeffs()
        ans = '%dx(x %s %d)(x %s %d)' % (k, '-' if p > 0 else '+', abs(p), '-' if q > 0 else '+', abs(q))
        q_ = 'Factorise completely %s\n(Solutions relying on calculator technology are not acceptable.)' % poly_txt([(cs[0], 'x^3'), (cs[1], 'x^2'), (cs[2], 'x')])
        parts = [('Factorise completely.',
                  [['B1', 'takes out the common factor %dx' % k],
                   ['M1', 'attempts to factorise the quadratic %s' % poly_txt([(1, 'x^2'), (-(p + q), 'x'), (p * q, '')])],
                   ['A1', ans]])]
        out.append(item(CUB, 1600, q_, parts=parts, source='2025 P2 Q1', tpl='mk125_factorise',
                        expl='Take out %dx first, then factorise the quadratic: %s. "Completely" means all three factors. Twin of 2025 P2 Q1.' % (k, ans)))
    return out


# ---------------------------------------------------------------- 2025 P1 Q4: (x + a)Q(x), then prove only one real root
def f_one_root():
    out = []
    for r, (A, B, C) in [(-3, (2, -3, 5)), (-2, (3, -2, 4)), (-5, (1, -4, 7)), (-1, (4, 1, 3)), (-4, (3, -5, 6))]:
        assert B * B - 4 * A * C < 0
        f = expand((x - r) * (A * x ** 2 + B * x + C)); cs = Poly(f, x).all_coeffs()
        Qt = poly_txt([(A, 'x^2'), (B, 'x'), (C, '')])
        q_ = '• f(x) = %s\n• f(%d) = 0' % (cub(cs), r)
        parts = [('Write f(x) in the form (x + a)Q(x), where a is a constant and Q(x) is a quadratic expression.',
                  [['M1', 'divides by (x %s %d) or compares coefficients' % ('+' if r < 0 else '-', abs(r))],
                   ['A1', 'two terms of Q(x) correct'],
                   ['A1', 'f(x) = (x %s %d)(%s)' % ('+' if r < 0 else '-', abs(r), Qt)]]),
                 ('Hence prove that %d is the only real root of the equation f(x) = 0\n(Solutions relying on calculator technology are not acceptable.)' % r,
                  [['M1', 'attempts b^2 - 4ac for Q(x)'],
                   ['A1', 'b^2 - 4ac = %d < 0, so Q(x) = 0 has no real roots and %d is the only real root' % (B * B - 4 * A * C, r)]])]
        out.append(item(CUB, 1620, q_, parts=parts, source='2025 P1 Q4', tpl='mk125_one_root',
                        expl='f(%d) = 0 so (x %s %d) is a factor; dividing gives Q(x) = %s. Its discriminant is %d < 0, so the only real root is x = %d. A proof needs the conclusion written out. Twin of 2025 P1 Q4.' % (
                            r, '+' if r < 0 else '-', abs(r), Qt, B * B - 4 * A * C, r)))
    return out


# ---------------------------------------------------------------- 2023 P1 Q2: (x - a) a factor with a also in the constant, then f(x) = Ka
def f_root_coeff():
    out = []
    for c3, c2, c1, K in [(2, -3, -4, 4), (3, -4, -6, 6), (5, -3, -5, 5), (4, -2, -4, 4), (6, 5, -12, 6)]:
        f = c3 * x ** 3 + c2 * x ** 2 + c1 * x + K * a_
        eq = expand(f.subs(x, a_))
        quad = expand(eq / a_)
        rts = [v for v in solve(quad, a_) if v > 0]; assert len(rts) == 1
        av = rts[0]; tgt = K * av; assert tgt.is_integer
        A, B, C = c3, c2, c1
        d = B * B - 4 * A * C; assert d > 0 and not S_(d).is_rational
        qs = qsurd(A, B, C); st = '%s and %s' % (qs[1], qs[-1])
        ft = '%s %s' % (poly_txt([(c3, 'x^3'), (c2, 'x^2'), (c1, 'x')]), ('+ %sa' % (K if K != 1 else '')))
        q_ = NC_D + '\nf(x) = %s   x ∈ ℝ\nwhere a is a positive constant.\nGiven (x - a) is a factor of f(x),' % ft
        qd = poly_txt([(c3, 'a^2'), (c2, 'a'), (c1 + K, '')])
        parts = [('show that\na(%s) = 0' % qd,
                  [['M1', 'sets f(a) = 0'],
                   ['A1*', '%s = 0 factorised as a(%s) = 0, cso' % (poly_txt([(c3, 'a^3'), (c2, 'a^2'), (c1 + K, 'a')]), qd)]]),
                 ('Hence\n(i) find the value of a\n(ii) use algebra to find the exact solutions of the equation\nf(x) = %d' % tgt,
                  [['B1', 'a = %s (a is positive)' % fr(av)],
                   ['M1', 'f(x) = %d gives %s = 0 (the constant cancels)' % (tgt, poly_txt([(c3, 'x^3'), (c2, 'x^2'), (c1, 'x')]))],
                   ['B1', 'x = 0'],
                   ['A1', 'x = %s' % st]])]
        out.append(item(CUB, 1700, q_, parts=parts, source='2023 P1 Q2', tpl='mk125_root_coeff',
                        expl='f(a) = 0 gives a(%s) = 0, and the positive root is a = %s. Then %da = %d, so f(x) = %d removes the constant: x(%s) = 0. Do not miss x = 0. The quadratic formula gives x = %s. Twin of 2023 P1 Q2.' % (
                            qd, fr(av), K, tgt, tgt, poly_txt([(c3, 'x^2'), (c2, 'x'), (c1, '')]), st)))
    return out


# ---------------------------------------------------------------- 2022 P1 Q11: two curves meet at a rational x, the other meeting point exactly
def fig_two(p, q, r, s, t, x0, xp):
    f1 = lambda v: p * v ** 3 + q
    f2 = lambda v: r * v - s * v * v - t
    X1 = max(float(xp), float(x0)) * 1.45
    ys = [f1(X1 * i / 50) for i in range(51)] + [f2(X1 * i / 50) for i in range(51)]
    top = max(f2(r / (2 * s)), f1(float(xp)), q) * 1.25
    F = svgfig.Frame(-0.12 * X1, X1, -0.25 * top, top, W=340, H=260)
    F.axes()
    F.curve(f1, 0.0001, X1 * 0.97); F.curve(f2, 0.0001, X1 * 0.97)
    xe1 = (((top * 0.97) - q) / p) ** (1 / 3)
    F.label(min(xe1, X1 * 0.93), min(f1(min(xe1, X1 * 0.93)), top * 0.95), 'C1', dx=-14, dy=4)
    xl = X1 * 0.9
    F.label(xl, max(f2(xl), -0.2 * top), 'C2', dx=4, dy=-8, anchor='start')
    return F.svg()


def f_curves_cubic():
    out = []
    for p, s, r, x0, q, t in [(2, 13, 31, Q_(1, 2), 5, 7), (4, 15, 36, Q_(1, 4), 3, 5), (2, 5, 33, Q_(1, 2), 9, 6), (3, 7, 45, Q_(2, 3), 12, 14), (4, 10, 42, Q_(3, 2), 20, 7)]:
        D = expand(p * x ** 3 + s * x ** 2 - r * x + q + t)
        assert D.subs(x, x0) == 0
        lf = x0.q * x - x0.p
        Qd = quo(D, lf, x); assert rem(D, lf, x) == 0
        A, B, C = Poly(Qd, x).all_coeffs()
        qs = qsurd(int(A), int(B), int(C))
        xs = sorted([float(v) for v in solve(Qd, x)]); assert xs[0] < 0 < xs[1]
        xp = xs[1]
        y0 = p * x0 ** 3 + q; assert y0 == r * x0 - s * x0 ** 2 - t
        q_ = ('Figure 4 shows a sketch of part of the curve C1 with equation\ny = %s   x > 0\nand part of the curve C2 with equation\ny = %s   x > 0' % (
            poly_txt([(p, 'x^3'), (q, '')]), poly_txt([(r, 'x'), (-s, 'x^2'), (-t, '')])))
        parts = [('Verify that the curves intersect at x = %s' % fr(x0),
                  [['M1', 'substitutes x = %s into both equations' % fr(x0)],
                   ['A1', 'both give y = %s, so the curves intersect there' % fr(y0)]]),
                 ('The curves intersect again at the point P. Using algebra and showing all stages of working, find the exact x coordinate of P.',
                  [['M1', 'sets the equations equal and forms the cubic %s = 0' % cub(Poly(D, x).all_coeffs())],
                   ['dM1', 'divides by %s (or by (x - %s))' % (lin(x0), fr(x0))],
                   ['A1', 'quadratic factor %s' % poly_txt([(A, 'x^2'), (B, 'x'), (C, '')])],
                   ['M1', 'solves the quadratic by formula or completing the square'],
                   ['A1', 'x = %s only (the other root is negative and x > 0)' % qs[1]]])]
        out.append(item(MEET, 1760, q_, parts=parts, source='2022 P1 Q11', diagram=fig_two(p, q, r, s, t, x0, xp), tpl='mk125_curves_cubic',
                        expl='Equating gives %s = 0. Since x = %s is a root, %s is a factor; the other factor is %s. Its roots are %s and %s; P has x > 0, so x = %s. Twin of 2022 P1 Q11.' % (
                            cub(Poly(D, x).all_coeffs()), fr(x0), lin(x0), poly_txt([(A, 'x^2'), (B, 'x'), (C, '')]), qs[1], qs[-1], qs[1])))
    return out


# ---------------------------------------------------------------- 2025 P1 Q12: rational curve and a line, verify, show the cubic, exact x of Q
def fig_rat(k, a, b, c, m, d, x1, xq):
    f = lambda v: k * v / ((a * v + b) * (v - c))
    g = lambda v: m * v - d
    lo, hi = min(xq * 1.6, -b / a - 2.5), x1 * 1.25
    ylo, yhi = min(g(lo), g(xq) * 1.4, -14), max(g(hi), 12)
    F = svgfig.Frame(lo, hi, ylo, yhi, W=340, H=280)
    F.axes()
    eps = 0.001 * (hi - lo)
    for A_, B_ in [(lo, -b / a - eps), (-b / a + eps, c - eps), (c + eps, hi * 0.98)]:
        F.curve(f, A_, B_)
    F.line(lo + 0.3, g(lo + 0.3), hi * 0.97, g(hi * 0.97))
    F.label(xq, g(xq), 'Q', dx=-12, dy=-6)
    F.label(hi * 0.95, g(hi * 0.95), 'l', dx=8, dy=4, anchor='start')
    F.label(c + 0.6 * (hi - c) * 0.5, f(c + 0.6 * (hi - c) * 0.5), 'C', dx=8, anchor='start')
    return F.svg()


def f_rational_line():
    out = []
    for k, a, b, c, m, d, x1 in [(10, 2, 3, 5, 2, 8, 6), (17, 3, 2, 4, 3, 10, 5), (21, 1, 1, 3, 3, 12, 6), (7, 3, 2, 2, 1, 3, 4), (28, 3, 5, 4, 2, 3, 5)]:
        P_ = expand((m * x - d) * (a * x + b) * (x - c) - k * x)
        cs = Poly(P_, x).all_coeffs(); g = math.gcd(*[int(v) for v in cs])
        cs = [int(v) // g for v in cs]
        Pn = sum(cv * x ** (3 - i) for i, cv in enumerate(cs))
        assert Pn.subs(x, x1) == 0
        Qd = quo(Pn, x - x1, x); A, B, C = [int(v) for v in Poly(Qd, x).all_coeffs()]
        qs = qsurd(A, B, C)
        rts = sorted(float(v) for v in solve(Qd, x)); assert rts[0] < 0 < rts[1]
        xq = rts[0]
        yv = m * x1 - d; assert k * x1 / ((a * x1 + b) * (x1 - c)) == yv
        den = '(%s)(x - %d)' % (poly_txt([(a, 'x'), (b, '')]), c)
        q_ = 'Figure 3 shows a sketch of the curve C with equation\ny = %sx/(%s)   x ≠ %s   x ≠ %d\nand the straight line l with equation\ny = %s' % (
            k, den, fr(Q_(-b, a)), c, poly_txt([(m, 'x'), (-d, '')]))
        parts = [('Verify that C and l intersect where x = %d' % x1,
                  [['M1', 'substitutes x = %d into both equations' % x1],
                   ['A1', 'both give y = %d, so they intersect there' % yv]]),
                 ('The curve and line also intersect at the point Q shown in Figure 3. Show that the x coordinate of Q is a solution of\n%s = 0' % cub(cs),
                  [['M1', 'sets %sx/(%s) = %s and multiplies by the denominator' % (k, den, poly_txt([(m, 'x'), (-d, '')]))],
                   ['A1*', 'expands and collects to %s = 0, cso' % cub(cs)]]),
                 ('Using algebra and showing all stages of working, find the exact x coordinate of Q.',
                  [['M1', 'divides the cubic by (x - %d)' % x1],
                   ['A1', '%s' % poly_txt([(A, 'x^2'), (B, 'x'), (C, '')])],
                   ['dM1', 'solves the quadratic'],
                   ['A1', 'x = %s, chosen from the figure (Q has negative x)' % qs[-1] if A > 0 else 'x = %s' % qs[1]]])]
        out.append(item(MEET, 1800, q_, parts=parts, source='2025 P1 Q12', diagram=fig_rat(k, a, b, c, m, d, x1, xq), tpl='mk125_rational_line',
                        expl='Clearing the fraction gives a cubic with x = %d as a root, so (x - %d) is a factor and the other factor is %s. Its roots are %s and %s. The figure shows Q with x < 0, so x = %s. Twin of 2025 P1 Q12.' % (
                            x1, x1, poly_txt([(A, 'x^2'), (B, 'x'), (C, '')]), qs[1], qs[-1], qs[-1])))
    return out


FAMILIES = [f_ft_two_a, f_ft_cubic_x, f_ft_product, f_ft_k_two, f_factorise, f_one_root, f_root_coeff, f_curves_cubic, f_rational_line]
TPL_RATE = {'mk125_ft_two_a': 1600, 'mk125_ft_cubic_x': 1600, 'mk125_ft_product': 1620, 'mk125_ft_k_two': 1600, 'mk125_factorise': 1600,
            'mk125_one_root': 1620, 'mk125_root_coeff': 1700, 'mk125_curves_cubic': 1760, 'mk125_rational_line': 1800}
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
