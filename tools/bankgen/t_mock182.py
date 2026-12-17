"""Maths mock bank, topic 1.8.2 Definite integrals and areas (Dec 2026 rebuild, docs/pure-guide.md v2).
Every question is a twin of a named real Edexcel 9MA0 question (in "source"): same parts, marks, wording and kind of
answer, with different numbers. Every answer is computed and checked here with sympy before it is written. Figures
only where the real question has one. Scheme rows follow the real Pearson scheme where it is held (2018 P1, 2019 P1,
Nov 2021 P2); the rest are modelled on them and say so in the explanation.
2018 P2 Q13, 2024 P2 Q11, 2025 P1 Q16 and 2025 P2 Q15 are built with 1.8.4, so they are not repeated here."""
import math
import re
from sympy import (Rational as Q_, sqrt, log, sin, cos, pi, symbols, integrate, diff, simplify, expand, factor, solve,
                   nsimplify, apart, Poly, N, Integer, factorint, expand_log, nroots)
from core import Q, text_key
import svgfig
from t_mock184 import fr, pfr, co, poly_txt, signed, surd_split

T = '1.8.2 Definite integrals and areas'
DEF, AREA, BETWEEN = 'Definite integrals', 'Area under a curve', 'Area between a curve and a line'
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n'
NC2 = 'In this question you must show all stages of your working.\nSolutions relying on calculator technology are not acceptable.\n'
x, t = symbols('x t', real=True)
kp = symbols('k', positive=True)
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    def tidy(t_):
        if not isinstance(t_, str): return t_
        t_ = re.sub(r'(\d)\*sqrt', r'\1 sqrt', t_)
        t_ = re.sub(r'(\d) (b\^|b\b|k\b)', r'\1\2', t_)  # 3 b^2 -> 3b^2
        t_ = re.sub(r'int_\(k\)', 'int_k', t_)
        return t_.replace('**', '^')
    if parts: parts = [(tidy(a), [[r[0], tidy(r[1])] for r in b]) for a, b in parts]
    if scheme: scheme = [[r[0], tidy(r[1])] for r in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def eval_txt(cpi, rest):
    return cpi * pi + rest


def lin(a, b, var='x'):
    return poly_txt([(a, var), (b, '')]) or '0'


def kmul(v):
    """v k as a limit: 1 -> 'k', 3 -> '3k'"""
    return 'k' if v == 1 else '%dk' % v


def logs_text(v):
    """an exact sum of logs as 'a ln 2 + b ln 3' (with its coefficients); returns (text, {prime: coef})"""
    v = expand(expand_log(v, force=True))
    coefs = {}
    for term in v.as_ordered_terms():
        c_, rest = term.as_coeff_Mul()
        if rest.func == log:
            arg = rest.args[0]
            for pr, e in factorint(arg).items(): coefs[pr] = coefs.get(pr, 0) + c_ * e
        else:
            raise ValueError('non-log term %s' % term)
    coefs = {p_: nsimplify(c) for p_, c in coefs.items() if c != 0}
    assert abs(float(sum(c * log(p_) for p_, c in coefs.items())) - float(v)) < 1e-12
    return poly_txt([(coefs[p_], 'ln %d' % p_) for p_ in sorted(coefs)]), coefs


# ---------------------------------------------------------------- 2018 P1 Q7: definite integrals with a parameter k
def f_2018p1q7():
    out = []
    #  (a) int_(al k)^(be k) c/(p x - q k) dx   (b) int_(ga k)^(de k) c2/(p2 x - q2 k)^2 dx
    for (c_, p_, q_, al, be), (c2, p2, q2, ga, de) in [((3, 2, 1, 1, 4), (6, 3, 1, 1, 3)), ((5, 4, 3, 1, 3), (3, 2, 1, 2, 5)),
                                                      ((4, 3, 2, 2, 6), (8, 4, 3, 1, 2)), ((6, 5, 4, 1, 4), (5, 3, 2, 1, 4)),
                                                      ((2, 2, 1, 2, 5), (9, 2, 1, 1, 2))]:
        I1 = simplify(integrate(c_ / (p_ * x - q_ * kp), (x, al * kp, be * kp)))
        assert not I1.has(kp)
        val1 = Q_(c_, p_) * log(Q_(p_ * be - q_, p_ * al - q_))
        assert abs(float(I1 - val1)) < 1e-12
        I2 = simplify(integrate(c2 / (p2 * x - q2 * kp) ** 2, (x, ga * kp, de * kp)))
        C2 = simplify(I2 * kp); assert C2.is_Rational and C2 > 0
        ratio = Q_(p_ * be - q_, p_ * al - q_)
        lnt = 'ln %s' % fr(ratio) if ratio.q == 1 else 'ln(%s)' % fr(ratio)
        q = 'Given that k is a positive constant,'
        parts = [('show that\nint_(%s)^(%s) %d/(%s) dx\nis independent of k,' % (kmul(al), kmul(be), c_, lin(p_, -q_).replace('x - %d' % q_, 'x - %s' % kmul(q_)).replace('x + %d' % -q_, 'x + %s' % kmul(-q_))),
                  [['M1', 'integrates to λ ln(%s)' % lin(p_, -q_).replace(' - %d' % q_, ' - %s' % kmul(q_))],
                   ['A1', '%s ln(%s)' % (('(%s)' % fr(Q_(c_, p_))) if Q_(c_, p_).q != 1 else (fr(Q_(c_, p_)) if c_ != p_ else ''), lin(p_, -q_).replace(' - %d' % q_, ' - %s' % kmul(q_)))],
                   ['dM1', 'applies the limits %s and %s and uses a log law: %s ln(%s/%s)' % (kmul(be), kmul(al), pfr(Q_(c_, p_)), kmul(p_ * be - q_), kmul(p_ * al - q_))],
                   ['A1', '= %s %s, which does not depend on k, so the integral is independent of k cso' % (pfr(Q_(c_, p_)) if Q_(c_, p_) != 1 else '', lnt)]]),
                 ('show that\nint_(%s)^(%s) %d/(%s)^2 dx\nis inversely proportional to k.' % (kmul(ga), kmul(de), c2, lin(p2, -q2).replace(' - %d' % q2, ' - %s' % kmul(q2))),
                  [['M1', 'integrates to λ(%s)^-1' % lin(p2, -q2).replace(' - %d' % q2, ' - %s' % kmul(q2))],
                   ['A1', '-%s(%s)^-1' % (pfr(Q_(c2, p2)) if Q_(c2, p2) != 1 else '', lin(p2, -q2).replace(' - %d' % q2, ' - %s' % kmul(q2)))],
                   ['A1', '= %s, a constant over k, so it is inversely proportional to k cso' % ('%d/k' % C2 if C2.q == 1 else '%d/(%dk)' % (C2.p, C2.q))]])]
        out.append(item(DEF, 1800, q, parts=parts, source='2018 P1 Q7', tpl='mk182_param_k',
                        expl='Both answers need the conclusion in words: "independent of k" and "inversely proportional to k". Codes follow the real 2018 P1 scheme. Also uses 1.8.1 and 1.6.3.'))
    return out


# ---------------------------------------------------------------- 2019 P1 Q8: cubic, R1 = R2, the other root
def f_2019p1q8():
    out = []
    bb = symbols('b', real=True)
    for p_, q_ in [(1, 3), (3, 4), (2, 5), (1, 4), (3, 6)]:
        y = x * (x + p_) * (x - q_)
        R1 = integrate(y, (x, -p_, 0)); assert R1 > 0
        G = expand(integrate(y, (x, -p_, bb)))  # zero when net area from -p to b is 0
        G12 = expand(12 * G)
        quo, rem = (Poly(G12, bb)).div(Poly((bb + p_) ** 2, bb))
        assert rem.is_zero
        qd = Poly(quo.as_expr(), bb); cs = qd.all_coeffs()
        g = math.gcd(*[int(c) for c in cs]); cs = [int(c) // g for c in cs]
        if cs[0] < 0: cs = [-c for c in cs]
        r1, r2 = sorted(float(r) for r in nroots(cs[0] * bb ** 2 + cs[1] * bb + cs[2]))
        assert 0 < r1 < q_ < r2
        quad = poly_txt([(cs[0], 'b^2'), (cs[1], 'b'), (cs[2], '')])
        F = svgfig.Frame(-p_ - 0.8, r2 * 1.04, float(min(y.subs(x, v) for v in [Q_(i, 10) * q_ for i in range(11)])) * 1.3, float(max(y.subs(x, -Q_(i, 10) * p_) for i in range(11))) * 2.2 + 1)
        f_ = lambda xv: xv * (xv + p_) * (xv - q_)
        F.shade_under(f_, -p_, 0); F.shade_under(f_, 0, r1)
        F.axes(); F.curve(f_, -p_ - 0.5, q_ + 0.45 * (r2 - q_) if r2 - q_ < 3 else q_ + 1.2)
        F.vline(r1, 0, f_(r1)); F.tick(r1 + 0.15, 'b')
        F.label(-p_ / 2, f_(-p_ / 2) * 0.4, 'R', dy=0); F.label(-p_ / 2, f_(-p_ / 2) * 0.4, '1', it=False, dx=7, dy=4)
        F.label(r1 * 0.55, f_(r1 * 0.55) * 0.45, 'R'); F.label(r1 * 0.55, f_(r1 * 0.55) * 0.45, '2', it=False, dx=7, dy=4)
        q = ('Figure 1 shows a sketch of part of the curve with equation y = x(x + %d)(x - %d).\n'
             'The region R_1 shown shaded in Figure 1 is bounded by the curve and the negative x-axis.') % (p_, q_)
        parts = [('Show that the exact area of R_1 is %s' % fr(R1),
                  [['M1', 'expands: y = %s' % poly_txt([(1, 'x^3'), (p_ - q_, 'x^2'), (-p_ * q_, 'x')])],
                   ['M1', 'integrates: %s' % poly_txt([(Q_(1, 4), 'x^4'), (Q_(p_ - q_, 3), 'x^3'), (Q_(-p_ * q_, 2), 'x^2')])],
                   ['dM1', 'applies the limits 0 and -%d' % p_],
                   ['A1*', 'area = %s *' % fr(R1)]]),
                 ('The region R_2 also shown shaded in Figure 1 is bounded by the curve, the positive x-axis and the line with equation x = b, where b is a positive constant and 0 < b < %d\n'
                  'Given that the area of R_1 is equal to the area of R_2\nverify that b satisfies the equation\n(b + %d)^2(%s) = 0' % (q_, p_, quad),
                  [['M1', 'sets int_0^b y dx = -%s' % fr(R1)],
                   ['M1', '%s = -%s' % (poly_txt([(Q_(1, 4), 'b^4'), (Q_(p_ - q_, 3), 'b^3'), (Q_(-p_ * q_, 2), 'b^2')]), fr(R1))],
                   ['dM1', 'multiplies out (b + %d)^2(%s) to compare' % (p_, quad)],
                   ['A1*', 'both sides give %s = 0, so b satisfies the equation *' % poly_txt(list(zip([v * cs[0] // abs(cs[0]) for v in Poly(expand((bb + p_) ** 2 * (cs[0] * bb ** 2 + cs[1] * bb + cs[2])), bb).all_coeffs()], ['b^4', 'b^3', 'b^2', 'b', ''])))]]),
                 ('The roots of the equation %s = 0 are %.3f and %.3f to 3 decimal places.\nThe value of b is therefore %.3f to 3 decimal places.\nExplain, with the aid of a diagram, the significance of the root %.3f' % (quad, r1, r2, r1, r2),
                  [['B1', 'a diagram with the curve continued to x = %.3f, the region above the axis beyond x = %d marked' % (r2, q_)],
                   ['B1', 'int_(-%d)^%.3f y dx = 0: the area above the x-axis (R_1 and the part beyond x = %d) equals the area below it, between 0 and %d' % (p_, r2, q_, q_)]])]
        out.append(item(AREA, 1850, q, parts=parts, source='2019 P1 Q8', diagram=F.svg(), tpl='mk182_cubic_equal',
                        expl='R_1 = R_2 means the integral from -%d to b is zero, so (b + %d)^2 is a factor. Codes follow the real 2019 P1 scheme.' % (p_, p_)))
    return out


# ---------------------------------------------------------------- Nov 2021 P2 Q7: tangent to a cubic meeting it again on the y-axis, area between
def f_2021p2q7():
    out = []
    for p_, m_, c_ in [(4, 3, -10), (6, -4, 5), (3, 1, -7), (4, -2, 9), (6, 2, -30)]:
        y = expand(x * (x - p_) ** 2 + m_ * x + c_)
        Py = y.subs(x, p_)
        grad = diff(y, x).subs(x, p_); assert grad == m_
        tl = m_ * x + c_
        assert expand(y - tl) == expand(x * (x - p_) ** 2)
        area = integrate(y - tl, (x, 0, p_)); assert area == Q_(p_ ** 4, 12)
        ytxt = poly_txt([(1, 'x^3'), (-2 * p_, 'x^2'), (p_ * p_ + m_, 'x'), (c_, '')])
        ltxt = 'y = %s' % lin(m_, c_)
        f_ = lambda xv: xv * (xv - p_) ** 2 + m_ * xv + c_
        lo_ = min(f_(v * p_ / 40) for v in range(-4, 50)); hi_ = max(f_(v * p_ / 40) for v in range(-4, 50))
        F = svgfig.Frame(-0.25 * p_, 1.3 * p_, min(lo_, m_ * 1.25 * p_ + c_, 0) * 1.15 - 1, max(hi_, m_ * 1.25 * p_ + c_, 0) * 1.2 + 1)
        F.shade([(v * p_ / 60, f_(v * p_ / 60)) for v in range(61)] + [(v * p_ / 60, m_ * v * p_ / 60 + c_) for v in range(60, -1, -1)])
        F.axes(); F.curve(f_, -0.1 * p_, 1.22 * p_); F.line(-0.15 * p_, m_ * -0.15 * p_ + c_, 1.25 * p_, m_ * 1.25 * p_ + c_, width=1.2)
        F.dot(p_, float(Py)); F.label(p_, float(Py), 'P', dx=8, dy=16); F.label(1.22 * p_, f_(1.22 * p_), 'C', dx=8, dy=4)
        F.label(1.25 * p_, m_ * 1.25 * p_ + c_, 'l', dx=-6, dy=-6, anchor='end'); F.label(p_ * 0.5, (f_(p_ * 0.5) + m_ * p_ * 0.5 + c_) / 2, 'R')
        q = ('Figure 1 shows a sketch of part of the curve C with equation\ny = %s\n'
             'The point P(%d, %d) lies on C.\nThe line l is the tangent to C at P.') % (ytxt, p_, Py)
        parts = [('Use calculus to show that l has equation\n%s' % ltxt,
                  [['B1', 'dy/dx = %s' % poly_txt([(3, 'x^2'), (-4 * p_, 'x'), (p_ * p_ + m_, '')])],
                   ['M1', 'substitutes x = %d: gradient = %d' % (p_, m_)],
                   ['M1', 'y - %s = %d(x - %d)' % (pfr(Py), m_, p_)],
                   ['A1*', '%s *' % ltxt]]),
                 ('Hence verify that l meets C again on the y-axis.',
                  [['B1', 'both C and l pass through (0, %d), so l meets C again on the y-axis' % c_]]),
                 ('The finite region R, shown shaded in Figure 1, is bounded by C and l.\nUse algebraic integration to find the exact area of R.',
                  [['M1', '±int (%s - (%s)) dx' % (ytxt, lin(m_, c_))],
                   ['A1ft', '%s' % poly_txt([(Q_(1, 4), 'x^4'), (Q_(-2 * p_, 3), 'x^3'), (Q_(p_ * p_, 2), 'x^2')])],
                   ['dM1', 'applies the limits %d and 0' % p_],
                   ['A1', '%s' % fr(area)]])]
        out.append(item(BETWEEN, 1800, q, parts=parts, source='2021 Nov P2 Q7', diagram=F.svg(), tpl='mk182_cubic_tangent',
                        expl='Curve minus line is x(x - %d)^2, so the area is int_0^%d x(x - %d)^2 dx. Codes follow the real Nov 2021 P2 scheme (the question paper is not held, so the stem is rebuilt from the scheme). Also uses 1.7.2.' % (p_, p_, p_)))
    return out


# ---------------------------------------------------------------- 2022 P1 Q16: parametric area with a double angle identity
def f_2022p1q16():
    out = []
    for a_, b_, c_, t0 in [(4, 3, 2, pi / 4), (6, 2, 1, pi / 4), (8, 1, 3, pi / 3), (12, 1, 2, pi / 6), (4, 5, 3, pi / 6)]:
        X = a_ * sin(t0) ** 2
        xt = a_ * sin(t) ** 2; yt = b_ * sin(2 * t) + c_ * sin(t)
        integrand = expand(yt * diff(xt, t))
        P_ = Q_(a_ * b_, 2); Q2 = 2 * a_ * c_
        target = P_ - P_ * cos(4 * t) + Q2 * sin(t) ** 2 * cos(t)
        for tv in [0.2, 0.7, 1.1]: assert abs(float((integrand - target).subs(t, tv))) < 1e-12
        area = simplify(integrate(target, (t, 0, t0)))
        assert abs(float(area) - float(integrate(integrand, (t, 0, t0)))) < 1e-9
        tvals = [math.pi / 2 * i / 200 for i in range(201)]
        pts = [(a_ * math.sin(v) ** 2, b_ * math.sin(2 * v) + c_ * math.sin(v)) for v in tvals]
        Xf = float(X); Ymax = max(p[1] for p in pts)
        F = svgfig.Frame(-0.06 * a_, a_ * 1.15, -0.12 * Ymax, Ymax * 1.25)
        F.shade([(0, 0)] + [p for p, v in zip(pts, tvals) if v <= float(t0) + 1e-9] + [(Xf, 0)])
        F.axes()
        F.out.append('<path d="M%s" fill="none" stroke="#000" stroke-width="1.6"/>' % ' L'.join('%.1f,%.1f' % (F.sx(px), F.sy(py)) for px, py in pts))
        F.vline(Xf, 0, Ymax * 1.15); F.tick(Xf, fr(nsimplify(X))); F.label(Xf * 0.55, Ymax * 0.3, 'R')
        F.label(pts[-1][0], pts[-1][1], 'C', dx=10, dy=-2, anchor='start')
        it_ = '(%s - %s cos 4t + %s sin^2 t cos t)' % (fr(P_), fr(P_), fr(Q2))
        area = expand(area); cpi = area.coeff(pi); rest = expand(area - cpi * pi)
        sr = [v for v in (2, 3) if rest.has(sqrt(v))]
        Bs = simplify(rest.coeff(sqrt(sr[0]))) if sr else 0
        As_ = simplify(rest - Bs * sqrt(sr[0])) if sr else rest
        assert nsimplify(As_).is_Rational and nsimplify(Bs).is_Rational
        area_txt = co(cpi, 'pi') + signed(As_)
        if Bs != 0:
            bt = co(abs(Bs), 'sqrt(%d)' % sr[0])
            area_txt += (' - ' if Bs < 0 else ' + ') + bt
        assert abs(float(area) - float(eval_txt(cpi, rest))) < 1e-12
        q = ('Figure 1 shows a sketch of the curve C with parametric equations\nx = %d sin^2 t   y = %s   0 <= t <= pi/2\n'
             'The region R, shown shaded in Figure 1, is bounded by C, the x-axis and the line with equation x = %s') % (a_, poly_txt([(b_, 'sin 2t'), (c_, 'sin t')]), fr(nsimplify(X)))
        t0t = {pi / 4: 'pi/4', pi / 3: 'pi/3', pi / 6: 'pi/6'}[t0]
        parts = [('Show that the area of R is given by\nint_0^a %s dt\nwhere a is a constant to be found.' % it_,
                  [['M1', 'dx/dt = %d sin t cos t' % (2 * a_)],
                   ['M1', 'area = int y (dx/dt) dt = int (%s)(%d sin t cos t) dt' % (poly_txt([(b_, 'sin 2t'), (c_, 'sin t')]), 2 * a_)],
                   ['dM1', 'uses sin 2t = 2 sin t cos t and sin^2 2t = (1 - cos 4t)/2'],
                   ['A1*', '%s cso' % it_],
                   ['B1', 'x = %s gives sin^2 t = %s, so a = %s' % (fr(nsimplify(X)), fr(nsimplify(sin(t0) ** 2)), t0t)]]),
                 ('Hence, using algebraic integration, find the exact area of R.',
                  [['M1', 'integrates each term: %st - %s sin 4t + %s sin^3 t' % (fr(P_), pfr(P_ / 4), pfr(Q2 / 3))],
                   ['A1', 'correct integration'],
                   ['dM1', 'applies the limits %s and 0' % t0t],
                   ['A1', '%s cao' % area_txt]])]
        out.append(item(AREA, 2000, q, parts=parts, source='2022 P1 Q16', diagram=F.svg(), tpl='mk182_param_area',
                        expl='y dx/dt needs sin 2t = 2 sin t cos t twice and sin^2 2t = (1 - cos 4t)/2; the last term is a reverse chain rule, sin^2 t cos t -> sin^3 t/3. Scheme modelled on the real pattern (no official 2022 P1 scheme held). Also uses 1.3.2 and 1.5.5.'))
    return out


# ---------------------------------------------------------------- 2022 P2 Q8: quadratic over k sqrt(x), exact area a sqrt(r) + b
def f_2022p2q8():
    out = []
    for r_, s_, k_ in [(3, 4, 2), (2, 9, 3), (5, 9, 2), (3, 1, 4), (2, 1, 2)]:
        lo, hi = min(r_, s_), max(r_, s_)
        y = (x - r_) * (x - s_) / (k_ * sqrt(x))
        xp = symbols('xp', positive=True)
        I = simplify(integrate(y.subs(x, xp), (xp, lo, hi)))
        assert float(I) < 0
        area = simplify(-I)
        surd = r_ if int(math.isqrt(r_)) ** 2 != r_ else s_
        A, B = surd_split(area, surd)
        assert A.is_Rational and B.is_Rational and abs(float(A + B * sqrt(surd)) - float(area)) < 1e-12
        f_ = lambda xv: (xv - r_) * (xv - s_) / (k_ * math.sqrt(xv)) if xv > 0 else float('nan')
        mn = min(f_(lo + (hi - lo) * i / 50) for i in range(51))
        F = svgfig.Frame(-0.1 * hi, hi * 1.45, mn * 1.6, -mn * 2.2)
        F.shade([(lo, 0)] + [(lo + (hi - lo) * i / 80, f_(lo + (hi - lo) * i / 80)) for i in range(81)] + [(hi, 0)])
        F.axes(); F.curve(f_, 0.02 * hi, hi * 1.4); F.label((lo + hi) / 2, mn * 0.45, 'R')
        numt = '(x - %d)(x - %d)' % (lo, hi)
        q = NC2 + 'Figure 1 shows a sketch of part of a curve with equation\ny = %s/(%d sqrt(x))   x > 0\nThe region R, shown shaded in Figure 1, is bounded by the curve and the x-axis.\nFind the exact area of R, writing your answer in the form a sqrt(%d) + b, where a and b are constants to be found.' % (numt, k_, surd)
        bA = '%s sqrt(%d)' % (fr(B), surd)
        sch = [['B1', 'the curve meets the x-axis at x = %d and x = %d' % (lo, hi)],
               ['M1', 'writes y as powers of x: %s' % poly_txt([(Q_(1, k_), 'x^(3/2)'), (Q_(-(r_ + s_), k_), 'x^(1/2)'), (Q_(r_ * s_, k_), 'x^(-1/2)')])],
               ['M1', 'integrates: %s' % poly_txt([(Q_(2, 5 * k_), 'x^(5/2)'), (Q_(-2 * (r_ + s_), 3 * k_), 'x^(3/2)'), (Q_(2 * r_ * s_, k_), 'x^(1/2)')])],
               ['A1', 'correct integration'],
               ['dM1', 'applies the limits %d and %d' % (hi, lo)],
               ['A1', 'area = %s %s %s (the integral is negative, as R is below the x-axis)' % (co(B, 'sqrt(%d)' % surd), '+' if A >= 0 else '-', fr(abs(A)))]]
        out.append(item(AREA, 1800, q, scheme=sch, source='2022 P2 Q8', diagram=F.svg(), tpl='mk182_root_area',
                        expl='Divide each term by sqrt(x) first, then integrate powers; R is below the axis, so the area is minus the integral. Scheme modelled on the real pattern (no official 2022 P2 scheme held). Also uses 1.2.0.'))
    return out


# ---------------------------------------------------------------- 2024 P1 Q10: tangents at O and at A, area between the lines and the curve
def f_2024p1q10():
    out = []
    xp = symbols('xp', positive=True)
    for a_, c_, n_ in [(6, 2, 3), (3, 1, 3), (4, 1, 3), (16, 2, 5), (5, 1, 3)]:
        y = a_ * xp - c_ * xp ** Q_(n_, 2)
        A_ = [r for r in solve(y, xp) if r > 0]; assert len(A_) == 1 and A_[0].is_integer
        Ax = A_[0]
        g = diff(y, xp).subs(xp, Ax); assert g.is_Rational
        # l1: y = g(x - Ax) written as P x + Q y = R with integers
        num = Q_(g); P, Qy, Rr = -num.p, num.q, -num.p * Ax
        assert P > 0
        l1 = '%dx + %sy = %d' % (P, '' if Qy == 1 else str(Qy), Rr)
        X = Q_(-g * Ax, a_ - g); Y = a_ * X
        tri = Q_(1, 2) * Ax * Y
        I = integrate(y, (xp, 0, Ax)); area = simplify(tri - I)
        assert area.is_Rational and area > 0
        f_ = lambda xv: a_ * xv - c_ * xv ** (n_ / 2)
        F = svgfig.Frame(-0.08 * float(Ax), float(Ax) * 1.25, -0.12 * float(Y), float(Y) * 1.2)
        F.shade([(0, 0), (float(X), float(Y)), (float(Ax), 0)] + [(float(Ax) * (1 - i / 80), f_(float(Ax) * (1 - i / 80))) for i in range(81)])
        F.axes(); F.curve(f_, 0, float(Ax) * 1.08); F.line(0, 0, float(X) * 1.12, float(Y) * 1.12, 1.2); F.line(float(X) * 0.9, float(g) * (float(X) * 0.9 - float(Ax)), float(Ax) * 1.06, float(g) * (float(Ax) * 0.06), 1.2)
        F.tick(float(Ax), 'A'); F.label(float(X) * 1.12, float(Y) * 1.12, 'l', dx=-8, dy=0, anchor='end'); F.label(float(X) * 1.12, float(Y) * 1.12, '2', it=False, dx=-3, dy=4, anchor='start')
        F.label(float(X) * 0.9, float(g) * (float(X) * 0.9 - float(Ax)), 'l', dx=6, dy=-4, anchor='start'); F.label(float(X) * 0.9, float(g) * (float(X) * 0.9 - float(Ax)), '1', it=False, dx=11, dy=0, anchor='start')
        F.label(float(X) * 0.75, float(Y) * 0.55, 'R')
        pw = 'x^(%d/2)' % n_
        ytxt = 'y = %dx - %s' % (a_, co(c_, pw))
        q = NC + 'Figure 1 shows a sketch of part of the curve with equation\n%s   x >= 0\nThe curve crosses the x-axis at the point A.' % ytxt
        parts = [('Verify that the x coordinate of A is %d' % Ax, [['B1', 'y = %d(%d) - %s = 0' % (a_, Ax, co(c_, '(%d)^(%d/2)' % (Ax, n_)))]]),
                 ('The line l_1 is the tangent to the curve at A.\nUse calculus to show that an equation of line l_1 is\n%s' % l1,
                  [['M1', 'dy/dx = %d - %s' % (a_, co(Q_(c_ * n_, 2), 'x^(%d/2)' % (n_ - 2)).replace('x^(1/2)', 'x^(1/2)'))],
                   ['A1', 'gradient at A = %s' % fr(g)],
                   ['A1*', 'y = %s, so %s *' % (co(g, '(x - %d)' % Ax), l1)]]),
                 ('The line l_2 has equation y = %dx\nThe region R, shown shaded in Figure 1, is bounded by the curve, the line l_1 and the line l_2\nUse algebraic integration to find the exact area of R.' % a_,
                  [['M1', 'l_1 and l_2 meet where %dx = %s: (%s, %s)' % (a_, lin(g, -g * Ax), fr(X), fr(Y))],
                   ['A1', 'the triangle under the two lines has area (1/2)(%d)(%s) = %s' % (Ax, fr(Y), fr(tri))],
                   ['M1', 'int_0^%d (%dx - %s) dx = [%s - %s]' % (Ax, a_, co(c_, pw), co(Q_(a_, 2), 'x^2'), co(Q_(2 * c_, n_ + 2), 'x^(%d/2)' % (n_ + 2)))],
                   ['dM1', 'applies the limits: %s, and subtracts from the triangle' % fr(I)],
                   ['A1', 'area of R = %s' % fr(area)]])]
        out.append(item(BETWEEN, 1850, q, parts=parts, source='2024 P1 Q10', diagram=F.svg(), tpl='mk182_tangents_area',
                        expl='R is the triangle under l_1 and l_2 minus the area under the curve from 0 to %d (y = %dx is the tangent at O). Scheme modelled on the real pattern (no official 2024 P1 scheme held). Also uses 1.7.2.' % (Ax, a_)))
    return out


# ---------------------------------------------------------------- 2019 P1 Q13: asymptotes give the constants, area in two logs
def f_2019p1q13():
    out = []
    for m_, q_, h_, n_, x0, R_ in [(1, 1, 2, 2, 1, 2), (1, 6, 2, 1, 5, 7), (1, 3, 1, 2, 6, 7), (1, 4, 2, 1, 3, 7), (3, 2, 2, 2, 3, 7)]:
        # y = (p - m x)/((h x - q)(x + n)), root x = R so p = m R; asymptotes x = q/h and x = -n
        p_ = m_ * R_
        y = (p_ - m_ * x) / ((h_ * x - q_) * (x + n_))
        assert Q_(q_, h_) < x0 < R_
        pt = y.subs(x, x0)
        for xv in [x0 + (R_ - x0) * Q_(i, 10) for i in range(1, 10)]: assert y.subs(x, xv) > 0
        area = simplify(integrate(apart(y, x), (x, x0, R_)))
        txt, cf = logs_text(area)
        assert len(cf) == 2, (m_, q_, cf)
        pf = apart(y, x)
        pfts = pf.as_ordered_terms()
        F = svgfig.Frame(-1.2 * n_ - 1, R_ * 1.25, -float(pt) * 2.5, float(pt) * 4.5)
        f_ = lambda xv: (p_ - m_ * xv) / ((h_ * xv - q_) * (xv + n_))
        F.shade([(x0, 0)] + [(x0 + (R_ - x0) * i / 80, f_(x0 + (R_ - x0) * i / 80)) for i in range(81)] + [(R_, 0)])
        F.axes(); F.curve(f_, q_ / h_ + 0.02, R_ * 1.22); F.curve(f_, -n_ + 0.03, q_ / h_ - 0.03)
        F.vline(x0, 0, f_(x0)); F.tick(x0, str(x0)); F.label((x0 + R_) / 2, f_((x0 + R_) / 2) * 0.35, 'R')
        F.vline(q_ / h_, -float(pt) * 2.4, float(pt) * 4.4, dashed=True); F.vline(-n_, -float(pt) * 2.4, float(pt) * 4.4, dashed=True)
        F.label(R_ * 1.2, f_(R_ * 1.2), 'C', dy=16)
        hx = '%dx - q' % h_ if h_ != 1 else 'x - q'
        q = ('The curve C with equation\ny = (p - %s)/((%s)(x + %d))   x != %s, x != -%d\nwhere p and q are constants, passes through the point (%d, %s) and has two vertical asymptotes with equations x = %s and x = -%d') % (
            co(m_, 'x'), hx, n_, fr(Q_(q_, h_)), n_, x0, fr(pt), fr(Q_(q_, h_)), n_)
        parts = [('(i) Explain why you can deduce that q = %d\n(ii) Show that p = %d' % (q_, p_),
                  [['B1', '(i) the asymptote x = %s is where %s = 0, so q = %d' % (fr(Q_(q_, h_)), hx, q_)],
                   ['M1', '(ii) substitutes (%d, %s): (p - %d)/((%d)(%d)) = %s' % (x0, fr(pt), m_ * x0, h_ * x0 - q_, x0 + n_, fr(pt))],
                   ['A1*', 'p = %d *' % p_]]),
                 ('Figure 1 shows a sketch of part of the curve C. The region R, shown shaded in Figure 1, is bounded by the curve C, the x-axis and the line with equation x = %d\nShow that the exact value of the area of R is %s, where %s are rational constants to be found.' % (
                     x0, ' + '.join('%s ln %d' % (ch, p0) for ch, p0 in zip('ab', sorted(cf))), 'a and b'),
                  [['M1', 'partial fractions: (%d - %s)/((%s)(x + %d)) = A/(%s) + B/(x + %d)' % (p_, co(m_, 'x'), lin(h_, -q_), n_, lin(h_, -q_), n_)],
                   ['A1', '%s' % str(pf).replace('*', '')],
                   ['M1', 'integrates to ln terms, with the 1/%d from %s' % (h_, lin(h_, -q_)) if h_ != 1 else 'integrates to ln terms'],
                   ['A1', 'correct integration'],
                   ['M1', 'uses the limits %d and %d (C meets the x-axis at x = %d)' % (x0, R_, R_)],
                   ['dM1', 'uses log laws to combine'],
                   ['A1', 'one of a or b correct'],
                   ['A1', '%s' % ', '.join('%s = %s' % (ch, fr(cf[p0])) for ch, p0 in zip('ab', sorted(cf)))]])]
        out.append(item(AREA, 2000, q, parts=parts, source='2019 P1 Q13', diagram=F.svg(), tpl='mk182_pf_area',
                        expl='The other boundary of R is where C meets the x-axis, x = %d, which you must find. Codes follow the real 2019 P1 scheme. Also uses 1.2.6, 1.2.9 and 1.8.5.' % R_))
    return out


FAMILIES = [f_2018p1q7, f_2019p1q8, f_2021p2q7, f_2022p1q16, f_2022p2q8, f_2024p1q10, f_2019p1q13]
TPL_RATE = {'mk182_param_k': 1800, 'mk182_cubic_equal': 1850, 'mk182_cubic_tangent': 1800, 'mk182_param_area': 2000,
            'mk182_root_area': 1800, 'mk182_tangents_area': 1850, 'mk182_pf_area': 2000}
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
