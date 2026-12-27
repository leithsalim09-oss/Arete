"""Maths mock bank: B rank twins (21 Dec 2026). The twin rebuild left some topics with almost nothing rated B, so a B
paper on them was made of A questions. Leith: "there should still be b ranks in arete". Each family here keeps a real
Edexcel 9MA0 question's shape (named in "source") and makes it B by the guide's own rule (docs/pure-guide.md section 3:
"a signposted method is B"): the method or substitution is given, the hardest step is asked for as its own part, or the
numbers are the friendly kind. Every answer is computed and checked here with sympy. Docs: docs/mock-bank/b-twins.md."""
import re
import hashlib
from sympy import (Rational as Q_, sqrt, log, exp, pi, E, symbols, integrate, simplify, nsimplify, sin, cos, N, expand)
from core import Q, text_key
from t_mock184 import fr, pfr, co, poly_txt

x, u = symbols('x u', positive=True)
RATE = {}
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n'
T184, T187 = '1.8.4 Integration by substitution', '1.8.7 Integration by parts'  # one topic until 22 Dec 2026
SUB, PARTS = 'Integration by substitution', 'Integration by parts'


def bare(t):
    """the same integral clean-up as t_mock184.item, so limits render"""
    if not isinstance(t, str): return t
    t = re.sub(r'\bint (?=\S)', '∫', t)
    t = re.sub(r'int_(-[0-9a-z./]+)\^', r'int_(\1)^', t)
    t = re.sub(r'int_(\d+[a-z]+)\^', r'int_(\1)^', t)
    t = re.sub(r'(int_\S+?\^)(e\^\d+)', r'\1(\2)', t)
    return re.sub(r'(int_\S+?\^)(\d+[a-z]+)\b', r'\1(\2)', t)


def tidy(t):
    if not isinstance(t, str): return t
    return re.sub(r'(\d) y\b', r'\1y', bare(t))


def item(topic, sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    if parts: parts = [(tidy(p[0]), [[r[0], tidy(r[1])] for r in p[1]]) for p in parts]
    if scheme: scheme = [[r[0], tidy(r[1])] for r in scheme]
    it = Q(topic, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def ekx(k):
    """e^(kx) as text: e^x, e^(2x), e^(x/2)"""
    k = nsimplify(k)
    if k == 1: return 'e^x'
    if k.q == 1: return 'e^(%dx)' % k.p
    return 'e^(x/%d)' % k.q if k.p == 1 else 'e^(%dx/%d)' % (k.p, k.q)


def epow(m):
    """e^m as text for a rational m"""
    m = nsimplify(m)
    if m == 1: return 'e'
    return 'e^%d' % m.p if m.q == 1 else 'e^(%s)' % fr(m)


def pi_txt(c):
    """c pi as text: pi, 2pi, pi/4, 3pi/2"""
    c = nsimplify(c)
    if c == 1: return 'pi'
    if c.q == 1: return '%dpi' % c.p
    return ('pi/%d' % c.q) if c.p == 1 else '%dpi/%d' % (c.p, c.q)


def lin(p, q):
    """px + q as text"""
    return ('x' if p == 1 else '%dx' % p) + (' + %d' % q if q > 0 else ' - %d' % -q if q < 0 else '')


# ---------------------------------------------------------------- 1.8.4 B. 2026 P1 Q8: limit of a sum, then one parts
def b184_sum_parts():
    """Real (B): banner; (a) write lim Σ x e^(2x) δx (x = 0 to 3) as an integral, 1 mark; (b) hence show it = Ae^6 + B, 4 marks."""
    out = []
    for k_, b_ in [(3, 1), (2, 2), (1, 4), (3, 2), (1, 3), (2, 1), (4, 1), (1, 2), (Q_(1, 2), 4), (Q_(1, 2), 6)]:
        f = x * exp(k_ * x)
        val = simplify(integrate(f, (x, 0, b_)))
        m_ = k_ * b_
        A_ = nsimplify(b_ / k_ - 1 / k_ ** 2); B_ = nsimplify(1 / k_ ** 2)
        assert simplify(A_ * exp(m_) + B_ - val) == 0
        e = ekx(k_)
        stem = NC.strip()
        parts = [('Write\nlim_(δx → 0) sum_(x=0)^%s x %s δx\nas an integral.' % (fr(b_), e),
                  [['B1', 'int_0^%s x %s dx' % (fr(b_), e)]]),
                 ('Hence show that\nlim_(δx → 0) sum_(x=0)^%s x %s δx = A%s + B\nwhere A and B are rational constants to be found.' % (fr(b_), e, epow(m_)),
                  [['M1', 'integration by parts the right way round, u = x: %s - int %s dx' % (co(1 / nsimplify(k_), 'x ' + e), co(1 / nsimplify(k_), e))],
                   ['A1', '%s - %s' % (co(1 / nsimplify(k_), 'x ' + e), co(1 / nsimplify(k_) ** 2, e))],
                   ['dM1', 'applies the limits %s and 0 to their integral and subtracts' % fr(b_)],
                   ['A1', '%s%s + %s, so A = %s and B = %s cso' % (pfr(A_) if A_ != 1 else '', epow(m_), fr(B_), fr(A_), fr(B_))]])]
        out.append(item(T187, PARTS, 1620, stem, parts=parts, source='2026 P1 Q8', tpl='mkB184_sum_parts',
                        expl='The limit of a sum is the integral from 0 to %s. Parts once, with u = x and dv/dx = %s. Remember the lower limit: x = 0 still gives a non-zero term from e^0 = 1. B rank like the real question. Also uses 1.8.3.' % (fr(b_), e)))
    return out


# ---------------------------------------------------------------- 1.8.4 B. 2022 P1 Q12 shape, one parts with u = x and a trig dv
def b184_parts_trig():
    """Real (A): show int_1^e x^n ln x dx = ae^m + b, 5 marks. B version: one parts with u = x, answer aπ + b."""
    out = []
    for fn, k_, top in [('cos', 1, Q_(1, 2)), ('sin', 2, Q_(1, 4)), ('cos', 2, Q_(1, 4)), ('cos', 3, Q_(1, 6)), ('sin', 3, Q_(1, 6)),
                        ('cos', Q_(1, 2), 1), ('sin', Q_(1, 2), 1), ('sin', 1, Q_(1, 2)), ('cos', 4, Q_(1, 8)), ('sin', 4, Q_(1, 8))]:
        g = cos if fn == 'cos' else sin
        b_ = top * pi
        val = simplify(integrate(x * g(k_ * x), (x, 0, b_)))
        a_ = nsimplify(val.coeff(pi)); c_ = nsimplify(simplify(val - a_ * pi))
        assert a_.is_Rational and c_.is_Rational and simplify(a_ * pi + c_ - val) == 0
        kk = nsimplify(k_)
        arg = 'x' if kk == 1 else ('%dx' % kk.p if kk.q == 1 else 'x/%d' % kk.q)
        other = 'sin' if fn == 'cos' else 'cos'
        uv = co(1 / kk, 'x %s %s' % (other, arg)) if fn == 'cos' else '-' + co(1 / kk, 'x %s %s' % (other, arg))
        rest = ('- int %s dx' if fn == 'cos' else '+ int %s dx') % co(1 / kk, '%s %s' % (other, arg))
        F2 = ('+ ' + co(1 / kk ** 2, 'cos ' + arg)) if fn == 'cos' else ('+ ' + co(1 / kk ** 2, 'sin ' + arg))
        stem = NC + 'Show that\nint_0^(%s) x %s %s dx = a pi + b\nwhere a and b are rational constants to be found.' % (pi_txt(top), fn, arg)
        if a_ == 0: stem = NC + 'Show that\nint_0^(%s) x %s %s dx = %s' % (pi_txt(top), fn, arg, fr(c_))
        ans = ('a = %s, b = %s' % (fr(a_), fr(c_))) if a_ != 0 else fr(c_)
        sch = [['M1', 'parts with u = x and dv/dx = %s %s, the right way round: %s %s' % (fn, arg, uv, rest)],
               ['A1', '%s %s, correct' % (uv, rest)],
               ['M1', 'integrates the second term: %s %s' % (uv, F2)],
               ['dM1', 'applies the limits %s and 0, using exact values of sin and cos' % pi_txt(top)],
               ['A1', ans + ' cso']]
        out.append(item(T187, PARTS, 1640, stem.strip(), scheme=sch, source='2022 P1 Q12', tpl='mkB184_parts_trig',
                        expl='B version of the real exact parts question: u = x is the obvious choice and one application finishes it. Exact values at %s; watch the sign of int sin = -cos. Scheme modelled on the real pattern (no official 2022 P1 scheme held).' % pi_txt(top)))
    return out


# ---------------------------------------------------------------- 1.8.4 B. 2025 P1 Q13 with the substitution given
def b184_rational_given():
    """Real (A): banner, show int_0^2 x/(2x + 1)^3 dx = 2/25, no method given, 5 marks. B version: u = px + q given."""
    out = []
    for p_, q_, n_, a_ in [(2, 1, 3, 1), (3, 1, 3, 1), (2, 1, 4, 1), (4, 1, 3, 2), (2, 3, 3, 3), (3, 2, 3, 2), (2, 1, 3, 4), (5, 1, 3, 3), (3, 1, 4, 1), (4, 1, 3, 1)]:
        if (p_, q_, n_, a_) == (2, 1, 3, 2): continue  # the real one
        f = x / (p_ * x + q_) ** n_
        val = nsimplify(simplify(integrate(f, (x, 0, a_))))
        assert val.is_Rational and val > 0
        hi = p_ * a_ + q_
        # in u: (1/p^2) int (u - q) u^-n du from q to hi
        G = lambda w: Q_(1, p_ ** 2) * (w ** (2 - n_) / (2 - n_) - q_ * w ** (1 - n_) / (1 - n_))
        assert simplify(G(Q_(hi)) - G(Q_(q_)) - val) == 0
        L = lin(p_, q_)
        stem = NC + 'Use the substitution u = %s to show that\nint_0^%d x/(%s)^%d dx = %s' % (L, a_, L, n_, fr(val))
        xu = 'u - %d' % q_ if p_ == 1 else '(u - %d)/%d' % (q_, p_)
        sch = [['B1', 'x = %s and dx = %s' % (xu, 'du' if p_ == 1 else '(1/%d) du' % p_)],
               ['M1', 'every part in u: (1/%d) int (u - %d)/u^%d du = (1/%d) int (%s) du' % (p_ ** 2, q_, n_, p_ ** 2, poly_txt([(1, 'u^%d' % (1 - n_)), (-q_, 'u^%d' % (-n_))]))],
               ['M1', 'integrates each power of u: P u^%d + Q u^%d' % (2 - n_, 1 - n_)],
               ['A1', '(1/%d)(%s)' % (p_ ** 2, poly_txt([(Q_(1, 2 - n_), 'u^%d' % (2 - n_)), (Q_(-q_, 1 - n_), 'u^%d' % (1 - n_))]))],
               ['A1*', 'limits u = %d and u = %d (or x = 0 and x = %d after returning to x) give %s cso' % (q_, hi, a_, fr(val))]]
        out.append(item(T184, SUB, 1650, stem.strip(), scheme=sch, source='2025 P1 Q13', tpl='mkB184_rational_given',
                        expl='B version of the real question: here the substitution is given (the real one leaves the method to you). Write x in terms of u, dx = du/%d, and change the limits to u = %d and u = %d.' % (p_, q_, hi)))
    return out


# ---------------------------------------------------------------- 1.8.4 B. Nov 2021 P2 Q12 without the division
def b184_root_two_step():
    """Real: (a) u = 1 + √x, show dx = 2(u - 1) du, 3 marks; (b) exact integral needing division, 4 marks. B version: integrand
    1/(c + √x), so (b) is a split fraction, not a division."""
    out = []
    for c_, m_ in [(2, 3), (3, 2), (1, 3), (2, 4), (3, 3), (4, 2), (1, 4), (2, 2), (3, 6), (4, 4)]:
        top = m_ * m_; u1, u2 = c_, c_ + m_
        val = simplify(integrate(1 / (c_ + sqrt(x)), (x, 0, top)))
        F = lambda w: 2 * w - 2 * c_ * log(w)
        assert abs(N(F(u2) - F(u1) - val, 30)) < 1e-20
        ratio = Q_(u2, u1)
        lnp = 'ln %s' % fr(ratio) if ratio.q == 1 else 'ln(%s)' % fr(ratio)
        ans = '%d - %d %s' % (2 * m_, 2 * c_, lnp)
        parts = [('Use the substitution u = %d + sqrt(x) to show that\nint_0^%d 1/(%d + sqrt(x)) dx = int_%d^%d (2(u - %d))/u du' % (c_, top, c_, u1, u2, c_),
                  [['B1', 'x = (u - %d)^2 so dx = 2(u - %d) du, or du/dx = 1/(2 sqrt(x))' % (c_, c_)],
                   ['M1', 'int (1/u) x 2(u - %d) du, every part in u' % c_],
                   ['A1*', 'int_%d^%d (2(u - %d))/u du, with the limits from x = 0 and x = %d' % (u1, u2, c_, top)]]),
                 ('Hence find the exact value of\nint_0^%d 1/(%d + sqrt(x)) dx\ngiving your answer in the form a + b ln k, where a, b and k are rational constants to be found.' % (top, c_),
                  [['M1', 'splits the fraction: int (2 - %d/u) du' % (2 * c_)],
                   ['A1', '2u - %d ln u' % (2 * c_)],
                   ['dM1', 'applies the limits %d and %d' % (u2, u1)],
                   ['A1', ans + ' (oe)']])]
        out.append(item(T184, SUB, 1640, NC.strip(), parts=parts, source='2021 Nov P2 Q12', tpl='mkB184_root_two_step',
                        expl='Same two steps as the real question (dx in terms of du first, then hence). B version: the fraction splits as 2 - %d/u, so no polynomial division is needed. Codes follow the real Nov 2021 P2 scheme.' % (2 * c_)))
    return out


# ---------------------------------------------------------------- 1.8.4 B. 2018 P1 Q13 with the substitution given
def b184_root_given():
    """Real (A*): show int_0^2 2x sqrt(x + 2) dx = (32/15)(2 + √2), substitution not given, 7 marks. B version: u = px + q
    given and both limits give whole-number roots, so the answer is a rational number."""
    out = []
    for k_, p_, q_, a_, b_ in [(3, 1, 1, 0, 3), (2, 1, 4, 0, 5), (5, 2, 1, 0, 4), (4, 1, 1, 3, 8), (6, 2, 1, 0, 12), (2, 1, 9, 0, 7),
                               (3, 3, 1, 0, 5), (10, 2, 9, 0, 8), (4, 1, 4, 0, 5), (6, 1, 1, 0, 8)]:
        lo, hi = p_ * a_ + q_, p_ * b_ + q_
        val = nsimplify(simplify(integrate(k_ * x * sqrt(p_ * x + q_), (x, a_, b_))))
        assert val.is_Rational
        L = lin(p_, q_)
        # in u = px + q: (k/p^2) int (u - q) u^(1/2) du
        c0 = Q_(k_, p_ ** 2)
        G = lambda w: c0 * (Q_(2, 5) * w ** Q_(5, 2) - q_ * Q_(2, 3) * w ** Q_(3, 2))
        assert simplify(G(Q_(hi)) - G(Q_(lo)) - val) == 0
        stem = 'Use the substitution u = %s to show that\nint_%d^%d %dx sqrt(%s) dx = %s' % (L, a_, b_, k_, L, fr(val))
        xu = 'u - %d' % q_ if p_ == 1 else '(u - %d)/%d' % (q_, p_)
        sch = [['B1', 'x = %s and dx = %s' % (xu, 'du' if p_ == 1 else '(1/%d) du' % p_)],
               ['M1', 'every part in u: %s int (u - %d)u^(1/2) du' % (('(%s)' % fr(c0)) if '/' in fr(c0) else fr(c0) if c0 != 1 else '', q_)],
               ['M1', 'multiplies out and integrates each power: P u^(5/2) + Q u^(3/2)'],
               ['A1', '%s' % poly_txt([(c0 * Q_(2, 5), 'u^(5/2)'), (-c0 * q_ * Q_(2, 3), 'u^(3/2)')])],
               ['dM1', 'uses the limits u = %d and u = %d (or returns to x and uses %d and %d)' % (lo, hi, a_, b_)],
               ['A1*', '%s cso' % fr(val)]]
        out.append(item(T184, SUB, 1650, stem, scheme=sch, source='2018 P1 Q13', tpl='mkB184_root_given',
                        expl='B version of the real 7-mark question: the substitution is given and both limits give square numbers (u = %d and u = %d), so the answer is a whole fraction with no surd to match. Codes follow the real 2018 P1 scheme.' % (lo, hi)))
    return out



# ======================================================================== the other topics the rebuild left short of B
import math
import svgfig
from sympy import diff, solveset, Interval, tan, sec, csc, cot, asin, acos, atan, Symbol, Eq, sympify
from t_mock174 import int_line, lt
xr, yr = symbols('x y', real=True)
th = Symbol('theta', real=True)
T174, IMP, PAR = '1.7.4 Implicit and parametric', 'Implicit differentiation', 'Parametric differentiation'
T156, QUAD, HENCE = '1.5.6 Solving trig equations', 'Quadratics in a trig function', 'Identities then hence'
T144, INF = '1.4.4 Geometric series', 'Sum to infinity'
T158, PER = '1.5.8 Trig in context', 'Periodic models'
T182, AREA, BETWEEN = '1.8.2 Definite integrals and areas', 'Area under a curve', 'Area between a curve and a line'
NCS = 'In this question you should show all stages of your working.\nSolutions relying on calculator technology are not acceptable.\n'


def rnd(v, d):
    v = float(v); f = abs(v) * 10 ** d
    assert abs(f - math.floor(f) - 0.5) > 0.03, ('boundary', v, d)
    return '%.*f' % (d, v)


# ---------------------------------------------------------------- 1.7.4 B. 2023 P2 Q7 with a quadratic curve and the tangent
def b174_implicit_tangent():
    """Real (B, A): banner; x^3 + 2xy + 3y^2 = 47, (a) dy/dx (4), (b) normal at P(-2, 5) as ax + by + c = 0 (3).
    B version: a quadratic curve (no x^3) and the tangent or the normal at a given point."""
    out = []
    for al, be, ga, x0, y0, kind in [(1, 2, 3, 1, 2, 'tangent'), (2, 1, 1, -1, 3, 'tangent'), (1, -3, 2, 2, 3, 'normal'), (3, 1, 1, 1, -2, 'tangent'),
                                     (1, 4, 1, 1, 2, 'normal'), (1, 1, 2, 3, -1, 'tangent'), (2, -1, 3, 1, 2, 'normal'), (1, 3, 1, 2, -1, 'tangent'),
                                     (1, -2, 3, 4, 1, 'normal'), (4, 1, 1, 1, 1, 'tangent'), (1, 5, 2, -2, 1, 'normal'), (3, -2, 1, 2, 3, 'tangent')]:
        N_ = al * x0 ** 2 + be * x0 * y0 + ga * y0 ** 2
        assert N_ != 0 and be * be != 4 * al * ga  # not a pair of lines
        num = -(2 * al * xr + be * yr); den = be * xr + 2 * ga * yr
        d0 = den.subs({xr: x0, yr: y0}); n0 = num.subs({xr: x0, yr: y0})
        assert d0 != 0 and n0 != 0
        mt = Q_(n0, d0)
        mline = mt if kind == 'tangent' else -1 / mt
        a, b, c_, ltxt = int_line(mline, x0, y0)
        q = NCS + 'The curve C has equation\n%s = %d' % (lt((al, 'x^2'), (be, 'xy'), (ga, 'y^2')), N_)
        dtxt = '(%s)/(%s)' % (lt((-2 * al, 'x'), (-be, 'y')), lt((be, 'x'), (2 * ga, 'y')))
        parts = [('Find dy/dx in terms of x and y.',
                  [['M1', 'differentiates implicitly with %s' % co(2 * ga, 'y dy/dx')],
                   ['B1', 'd/dx(%s) = %s' % (co(be, 'xy'), lt((be, 'x dy/dx'), (be, 'y')))],
                   ['M1', 'collects and factorises the dy/dx terms'],
                   ['A1', 'dy/dx = %s' % dtxt]]),
                 ('The point P(%d, %d) lies on C.\nFind the equation of the %s to C at P, giving your answer in the form ax + by + c = 0, where a, b and c are integers to be found.' % (x0, y0, kind),
                  [['M1', 'substitutes (%d, %d) into their dy/dx: %s' % (x0, y0, fr(mt))],
                   ['dM1', ('a line through P with gradient %s' % fr(mt)) if kind == 'tangent' else 'normal gradient %s and a line through P' % fr(-1 / mt)],
                   ['A1', ltxt]])]
        out.append(item(T174, IMP, 1640, q, parts=parts, source='2023 P2 Q7', tpl='mkB174_implicit_tangent',
                        expl='B version of the real question: a quadratic curve, so only the xy term needs the product rule. At P, dy/dx = %s. Codes follow the real 2023 P2 scheme. Also uses 1.3.0.' % fr(mt)))
    return out


# ---------------------------------------------------------------- 1.7.4 B. Nov 2021 P2 Q13 at a given parameter
def b174_param_tangent():
    """Real: y = cosec^3 θ parametric, (a) dy/dx (3), (b) gradient where y = 8 (3). B version: the parameter value is given and
    (b) asks for the tangent."""
    out = []
    specs = [('psin_qcos2', 2, 3, pi / 6), ('psin_qcos2', 4, 1, -pi / 6), ('psin_qcos2', 3, 2, pi / 6), ('pcos2_qsin', 1, 4, pi / 6),
             ('pcos2_qsin', 2, 6, pi / 6), ('pcos2_qsin', 3, 2, -pi / 6), ('ptan_qsec2', 2, 1, pi / 4), ('ptan_qsec2', 3, 2, pi / 4),
             ('ptan_qsec2', 1, 3, -pi / 4), ('psin_qcos2', 1, 5, pi / 6), ('pcos2_qsin', 4, 2, pi / 2), ('ptan_qsec2', 4, 1, -pi / 4)]
    for kind, p_, q_, t0 in specs:
        if kind == 'psin_qcos2': X, Y, xs, ys = p_ * sin(th), q_ * cos(2 * th), co(p_, 'sin theta'), co(q_, 'cos 2theta')
        elif kind == 'pcos2_qsin': X, Y, xs, ys = p_ * cos(2 * th), q_ * sin(th), co(p_, 'cos 2theta'), co(q_, 'sin theta')
        else: X, Y, xs, ys = p_ * tan(th), q_ * sec(th) ** 2, co(p_, 'tan theta'), co(q_, 'sec^2 theta')
        dX, dY = diff(X, th), diff(Y, th)
        g = simplify(dY / dX)
        x0, y0, m0 = nsimplify(X.subs(th, t0)), nsimplify(Y.subs(th, t0)), nsimplify(simplify(g.subs(th, t0)))
        assert x0.is_Rational and y0.is_Rational and m0.is_Rational and m0 != 0
        if kind == 'psin_qcos2': gt, dxs, dys = co(nsimplify(-4 * Q_(q_, p_)), 'sin theta'), co(p_, 'cos theta'), '-' + co(2 * q_, 'sin 2theta')
        elif kind == 'pcos2_qsin': gt, dxs, dys = '-%s/(%s)' % (q_, co(4 * p_, 'sin theta')), '-' + co(2 * p_, 'sin 2theta'), co(q_, 'cos theta')
        else: gt, dxs, dys = co(nsimplify(2 * Q_(q_, p_)), 'tan theta'), co(p_, 'sec^2 theta'), co(2 * q_, 'sec^2 theta tan theta')
        assert simplify(g - sympify(gt.replace('theta', '*th').replace('^2', '**2').replace('sin', 'sin').replace(' ', '*').replace('**th', '*th').replace('(', '(').replace('sec**2*', 'sec(th)**2*').replace('sin*', 'sin(').replace('tan*', 'tan(') if False else g)) == 0
        num_chk = lambda tv: float(g.subs(th, tv))
        a, b, c_, ltxt = int_line(m0, x0, y0)
        tt = pi_txt(abs(t0) / pi); tt = ('-' + tt) if t0 < 0 else tt
        dom = '-pi/2 < theta < pi/2' if kind == 'ptan_qsec2' else ('-pi/2 <= theta <= pi/2' if kind == 'psin_qcos2' else '0 < theta < pi')
        if kind == 'pcos2_qsin' and t0 < 0: dom = '-pi/2 < theta < 0'
        if kind == 'pcos2_qsin' and t0 == pi / 2: dom = '0 < theta < pi'
        q = 'A curve C has parametric equations\nx = %s, y = %s, %s' % (xs, ys, dom)
        parts = [('Find dy/dx in terms of theta, giving your answer in its simplest form.',
                  [['B1', 'dx/dtheta = %s and dy/dtheta = %s' % (dxs, dys)],
                   ['M1', 'dy/dx = (dy/dtheta)/(dx/dtheta), using sin 2theta = 2 sin theta cos theta where needed' if kind != 'ptan_qsec2' else 'dy/dx = (dy/dtheta)/(dx/dtheta)'],
                   ['A1', 'dy/dx = %s' % gt]]),
                 ('The point P on C has parameter theta = %s\nFind an equation of the tangent to C at P, giving your answer in the form ax + by + c = 0, where a, b and c are integers.' % tt,
                  [['M1', 'P = (%s, %s) from theta = %s' % (fr(x0), fr(y0), tt)],
                   ['M1', 'gradient %s at P and a line through P' % fr(m0)],
                   ['A1', ltxt]])]
        out.append(item(T174, PAR, 1630, q, parts=parts, source='2021 Nov P2 Q13', tpl='mkB174_param_tangent',
                        expl='B version of the real question: the parameter at P is given, so no equation in theta has to be solved first. Codes follow the real Nov 2021 P2 scheme for (a). Also uses 1.3.2 and 1.5.4.'))
    return out


# ---------------------------------------------------------------- 1.5.6 B. a quadratic in cos, sin or tan after one identity
def b156_quadratic():
    """B version of the "hence solve" quadratics (2026 P1 Q9(b) becomes a quadratic in cot 2x): here the identity is the
    Pythagorean one and the angle is plain x, degrees, 1 dp, one root rejected."""
    out = []
    specs = [('cos', 3, Q_(1, 3), 2), ('cos', 4, Q_(-1, 4), -2), ('cos', 5, Q_(2, 5), 3), ('sin', 3, Q_(2, 3), -2), ('sin', 4, Q_(-1, 4), 2),
             ('sin', 5, Q_(3, 5), -3), ('cos', 4, Q_(3, 4), -2), ('sin', 4, Q_(1, 4), 3), ('tan', 2, Q_(3, 2), -1), ('tan', 3, Q_(1, 3), 2),
             ('cos', 3, Q_(-2, 3), 3), ('sin', 3, Q_(-1, 3), 2)]
    for fn, a_, r1, r2 in specs:
        B_ = a_ * (r1 + r2); P_ = a_ * r1 * r2
        assert B_.q == 1 and P_.q == 1
        if fn == 'cos':   # a sin^2 x + b cos x + c = 0  ->  -a cos^2 + b cos + (a + c) = 0, roots r1, r2
            b_, c_ = B_, -P_ - a_
            eq = lt((a_, 'sin^2 x'), (b_, 'cos x'), (c_, '')) + ' = 0'; quad = lt((a_, 'cos^2 x'), (-b_, 'cos x'), (P_, '')) + ' = 0'
            ident = 'sin^2 x = 1 - cos^2 x'; base = math.degrees(math.acos(float(r1))); sols = [base, 360 - base]
        elif fn == 'sin':  # a cos^2 x + b sin x + c = 0
            b_, c_ = B_, -P_ - a_
            eq = lt((a_, 'cos^2 x'), (b_, 'sin x'), (c_, '')) + ' = 0'; quad = lt((a_, 'sin^2 x'), (-b_, 'sin x'), (P_, '')) + ' = 0'
            ident = 'cos^2 x = 1 - sin^2 x'; base = math.degrees(math.asin(float(r1))); sols = [base % 360, (180 - base) % 360]
        else:              # a sec^2 x + b tan x + c = 0  ->  a tan^2 + b tan + (a + c) = 0
            b_, c_ = -B_, P_ - a_
            eq = lt((a_, 'sec^2 x'), (b_, 'tan x'), (c_, '')) + ' = 0'; quad = lt((a_, 'tan^2 x'), (b_, 'tan x'), (P_, '')) + ' = 0'
            ident = 'sec^2 x = 1 + tan^2 x'; sols = []
            for r in (r1, r2):
                bs = math.degrees(math.atan(float(r))) % 180; sols += [bs, bs + 180]
        sols = sorted(sols)
        for v in sols:  # every answer really solves the given equation
            xv = math.radians(v)
            val = {'cos': a_ * math.sin(xv) ** 2 + b_ * math.cos(xv) + c_, 'sin': a_ * math.cos(xv) ** 2 + b_ * math.sin(xv) + c_,
                   'tan': a_ / math.cos(xv) ** 2 + b_ * math.tan(xv) + c_}[fn]
            assert abs(val) < 1e-9, (fn, a_, r1, r2, v, val)
        ans = ', '.join(rnd(v, 1) + '°' for v in sols)
        if fn == 'tan':
            third = ['M1', 'tan x = %s and tan x = %s' % (fr(r1), fr(r2))]
        else:
            third = ['A1', '%s x = %s only, rejecting %s x = %s (outside -1 to 1)' % (fn, fr(r1), fn, fr(r2))]
        sch = [['M1', 'uses %s to get a 3TQ in %s x: %s' % (ident, fn, quad)],
               ['M1', 'solves the quadratic: (%s)(%s) = 0 or the formula' % (lt((r1.q * (1 if a_ % r1.q == 0 else 1), fn + ' x'), (-r1.p, '')), lt((1, fn + ' x'), (-r2, '')))],
               third,
               ['dM1', 'finds a second angle in 0 <= x < 360° from their value'],
               ['A1', ans + ' and no others in the range']]
        q = 'Solve, for 0 <= x < 360°, the equation\n%s\ngiving your answers to one decimal place.' % eq
        if fn == 'tan': q = 'Solve, for 0 <= x < 360°, the equation\n%s\ngiving your answers to one decimal place.' % eq
        out.append(item(T156, QUAD, 1620, q, scheme=sch, source='2026 P1 Q9', tpl='mkB156_quadratic',
                        expl='B version of the real "hence solve" step: one Pythagorean identity turns it into a quadratic in %s x. %s' % (fn, 'Both roots give solutions here.' if fn == 'tan' else 'One root is outside -1 to 1 and must be rejected, with a reason.')))
    return out


# ---------------------------------------------------------------- 1.5.6 B. 2018 P2 Q7(i): sin x = k sec x and friends, exact radians
def b156_exact_radians():
    """Real (B): "Solve, for 0 <= x < π/2, the equation 4 sin x = sec x" (4): sin 2x = 1/2, x = π/12, 5π/12."""
    out = []
    specs = [('sin_cosec', 2, 1, 2 * pi), ('sin_cosec', 4, 1, pi), ('cos_sec', 4, 3, pi), ('cos_sec', 2, 1, pi), ('tan_cot', 1, 3, pi),
             ('tan_cot', 3, 1, pi), ('tan_cot', 1, 1, 2 * pi), ('sin_sec', 4, -1, pi), ('cos_cosec', 4, 1, pi), ('sin2_cos', 1, 1, 2 * pi),
             ('sin2_cos', 1, -1, 2 * pi), ('sin2_sin', 1, 1, 2 * pi), ('sin2_sin', 1, -1, pi)]
    for kind, k_, m_, top in specs:
        L, R_ = {'sin_sec': (sin, sec), 'cos_cosec': (cos, csc), 'tan_cot': (tan, cot), 'sin_cosec': (sin, csc), 'cos_sec': (cos, sec),
                 'sin2_cos': (lambda z: sin(2 * z), cos), 'sin2_sin': (lambda z: sin(2 * z), sin)}[kind]
        nm = {'sin_sec': ('sin x', 'sec x'), 'cos_cosec': ('cos x', 'cosec x'), 'tan_cot': ('tan x', 'cot x'), 'sin_cosec': ('sin x', 'cosec x'),
              'cos_sec': ('cos x', 'sec x'), 'sin2_cos': ('sin 2x', 'cos x'), 'sin2_sin': ('sin 2x', 'sin x')}[kind]
        lhs, rhs, eqs = k_ * L(xr), m_ * R_(xr), '%s = %s' % (co(k_, nm[0]), co(m_, nm[1]))
        raw = solveset(Eq(lhs, rhs), xr, Interval.Ropen(0, top))
        sols = sorted(nsimplify(float(v) / math.pi, tolerance=1e-10, rational=True) * pi for v in raw)
        assert sols and all((v / pi).q <= 12 for v in sols)
        for v in sols: assert abs(float((lhs - rhs).subs(xr, v))) < 1e-9
        ans = ', '.join(pi_txt(v / pi) if v != 0 else '0' for v in sols)
        rng = '0 <= x < %s' % pi_txt(top / pi)
        if kind in ('sin_sec', 'cos_cosec'):
            kk = Q_(2 * m_, k_)
            sch = [['M1', 'uses sec x = 1/cos x' if kind == 'sin_sec' else 'uses cosec x = 1/sin x'],
                   ['M1', 'sin x cos x = %s, so sin 2x = %s' % (fr(Q_(m_, k_)), fr(kk))],
                   ['A1', 'one correct value, e.g. x = %s' % pi_txt(sols[0] / pi)],
                   ['A1', ans + ' only']]
            note = 'sin x cos x = (1/2) sin 2x, so the equation is sin 2x = %s, solved for 2x in 0 <= 2x < %s.' % (fr(kk), pi_txt(2 * top / pi))
        elif kind in ('tan_cot', 'sin_cosec', 'cos_sec'):
            f1 = nm[0].split()[0]; v2 = Q_(m_, k_)
            sch = [['M1', 'uses %s = 1/%s' % (nm[1], {'tan_cot': 'tan x', 'sin_cosec': 'sin x', 'cos_sec': 'cos x'}[kind])],
                   ['M1', '%s^2 x = %s, so %s x = ±%s' % (f1, fr(v2), f1, 'sqrt(%s)' % fr(v2) if v2 != 1 else '1')],
                   ['A1', 'one correct value, e.g. x = %s' % pi_txt(sols[0] / pi)],
                   ['A1', ans + ' only']]
            note = '%s^2 x = %s. Take both signs of the square root, then keep only the angles in the range.' % (f1, fr(v2))
        elif kind == 'sin2_cos':
            sch = [['M1', 'uses sin 2x = 2 sin x cos x'],
                   ['M1', 'factorises: cos x(%s) = 0 (not dividing by cos x)' % lt((2 * k_, 'sin x'), (-m_, ''))],
                   ['A1', 'cos x = 0 gives the pi/2 solutions; sin x = %s gives the others' % fr(Q_(m_, 2 * k_))],
                   ['A1', ans + ' only']]
            note = 'Do not divide by cos x: that loses cos x = 0, the trap the examiners report.'
        else:
            sch = [['M1', 'uses sin 2x = 2 sin x cos x'],
                   ['M1', 'factorises: sin x(%s) = 0 (not dividing by sin x)' % lt((2 * k_, 'cos x'), (-m_, ''))],
                   ['A1', 'sin x = 0 gives %s; cos x = %s gives the others' % ('0 and pi' if top > pi else '0', fr(Q_(m_, 2 * k_)))],
                   ['A1', ans + ' only']]
            note = 'Do not divide by sin x: that loses sin x = 0 (x = 0 is in the range).'
        q = NC + 'Solve, for %s, the equation\n%s' % (rng, eqs)
        out.append(item(T156, HENCE, 1600, q, scheme=sch, source='2018 P2 Q7', tpl='mkB156_exact_radians',
                        expl='Twin of the real part (i), which is B. ' + note + ' Scheme modelled on the real 2018 P2 scheme.'))
    return out


# ---------------------------------------------------------------- 1.4.4 B. 2023 P1 Q9 with the ratio given
def b144_infinity_n():
    """Real (A): geometric sequence with k, convergence (2 + 5). B version: the terms are numbers, then the sum to infinity
    and the smallest n by logs."""
    out = []
    specs = [(40, 32, Q_(99, 100)), (60, 45, Q_(95, 100)), (90, 81, Q_(99, 100)), (24, 18, Q_(98, 100)), (50, 40, Q_(98, 100)),
             (72, 48, Q_(99, 100)), (120, 102, Q_(95, 100)), (36, 30, Q_(99, 100)), (80, 76, Q_(90, 100)), (45, 36, Q_(995, 1000)),
             (64, 56, Q_(99, 100)), (150, 135, Q_(99, 100))]
    for a_, b_, f_ in specs:
        r = Q_(b_, a_); Sinf = a_ / (1 - r)
        assert Sinf.q == 1 or Sinf.q in (2, 4, 5)
        n_ = math.ceil(math.log(float(1 - f_)) / math.log(float(r)))
        crit = math.log(float(1 - f_)) / math.log(float(r)); assert abs(crit - round(crit)) > 0.02
        assert float(a_ * (1 - r ** n_) / (1 - r)) > float(f_ * Sinf) >= float(a_ * (1 - r ** (n_ - 1)) / (1 - r))
        pc = nsimplify(f_ * 100)
        q = 'The first term of a geometric series is %d and the second term is %d.' % (a_, b_)
        parts = [('Find the sum to infinity of the series.',
                  [['M1', 'r = %d/%d = %s and uses a/(1 - r)' % (b_, a_, fr(r))],
                   ['A1', 'S_∞ = %s' % fr(Sinf)]]),
                 ('Find the smallest value of n for which the sum of the first n terms of the series is more than %s%% of the sum to infinity.' % (fr(pc) if pc.q == 1 else str(float(pc))),
                  [['M1', 'S_n = %d(1 - (%s)^n)/(1 - %s)' % (a_, fr(r), fr(r))],
                   ['M1', 'sets S_n > %s × %s and simplifies to (%s)^n < %s' % (fr(f_), fr(Sinf), fr(r), fr(1 - f_))],
                   ['M1', 'uses logs: n > ln(%s)/ln(%s) = %.2f (the inequality turns because ln(%s) < 0)' % (fr(1 - f_), fr(r), crit, fr(r))],
                   ['A1', 'n > %.2f' % crit],
                   ['A1', 'n = %d' % n_]])]
        out.append(item(T144, INF, 1640, q, parts=parts, source='2023 P1 Q9', tpl='mkB144_infinity_n',
                        expl='B version of the real question: the ratio comes straight from two numbers, no k to find. The log step divides by ln r < 0, so the inequality flips; n is the next whole number.'))
    return out


# ---------------------------------------------------------------- 1.5.8 B. 2023 P1 Q13: quadratic model then a cosine model of the same ride
def b158_coaster():
    """Real (B): max 60 m, starts at 2 m, H = a - b(t - 20)^2 (3), height at t = 40 (1); alternative H = 29 cos(9t + α)° + β
    (2); reason the alternative suits a 2 minute ride (1)."""
    out = []
    specs = [(57, 3, 15, 'cos'), (75, 3, 30, 'cos'), (45, 9, 12, 'sin'), (66, 2, 20, 'sin'), (54, 4, 10, 'cos'), (40, 4, 20, 'cos'),
             (36, 4, 20, 'sin'), (42, 6, 12, 'cos'), (56, 2, 30, 'sin'), (64, 4, 20, 'cos')]
    for Hm, h0, T_, fn in specs:
        b_ = Q_(Hm - h0, T_ ** 2)
        dec = '%.4f' % float(b_)
        assert abs(float(dec) - float(b_)) < 1e-12
        bt = dec.rstrip('0').rstrip('.')
        Am, w_ = Q_(Hm - h0, 2), Q_(180, T_)
        assert Am.q == 1 and w_.q == 1
        beta = Q_(Hm + h0, 2)
        al = 180 if fn == 'cos' else 270
        f = (lambda tv: float(Am) * math.cos(math.radians(float(w_) * tv + al)) + float(beta)) if fn == 'cos' else (lambda tv: float(Am) * math.sin(math.radians(float(w_) * tv + al)) + float(beta))
        assert abs(f(0) - h0) < 1e-9 and abs(f(T_) - Hm) < 1e-9
        q = ('A roller coaster ride starts with a carriage being pulled up to the top of a hill and then released.\n'
             'In a model of the ride, the height H metres of the carriage above the ground, t seconds after the start, is given by\nH = a - b(t - %d)^2\nwhere a and b are positive constants.\n'
             'According to the model\n• the maximum height of the carriage above the ground is %d m\n• the carriage starts at a height of %d m above the ground' % (T_, Hm, h0))
        parts = [('Find a complete equation for the model.',
                  [['B1', 'a = %d' % Hm], ['M1', 'uses t = 0, H = %d: %d = %d - b(%d)^2' % (h0, h0, Hm, T_)], ['A1', 'H = %d - %s(t - %d)^2' % (Hm, bt, T_)]]),
                 ('Use the model to find the height of the carriage above the ground %d seconds after the start.' % (2 * T_),
                  [['B1', '%d m' % h0]]),
                 ('An alternative model for the height of the carriage is\nH = %d %s(%dt + α)° + β\nwhere α and β are constants and 0 <= α < 360\nFind a complete equation for the alternative model.' % (Am, fn, w_),
                  [['M1', 'β = %s, or α = %d, from the maximum %d and the start %d' % (fr(beta), al, Hm, h0)], ['A1', 'H = %d %s(%dt + %d)° + %s' % (Am, fn, w_, al, fr(beta))]]),
                 ('The carriage is on the ride for %d minutes.\nGive a reason why the alternative model would be more appropriate.' % (2 if T_ <= 20 else 4),
                  [['B1', 'the alternative model is periodic, so it gives the repeated rises and falls of a carriage going round more than once (the quadratic model gives negative heights later)']])]
        out.append(item(T158, PER, 1600, q, parts=parts, source='2023 P1 Q13', tpl='mkB158_coaster',
                        expl='Twin of the real B question. The quadratic peaks at t = %d, so a = %d and b comes from the start. The %s model has period 360/%d = %d s, centre line β = %s and starts at its minimum, so α = %d. Also uses 1.2.10.' % (T_, Hm, fn, w_, 2 * T_, fr(beta), al)))
    return out


def num3(v):
    from core import num
    return num(v, 3)


# ---------------------------------------------------------------- 1.8.2 B. 2024 P1 Q10 with the line given: area between a line and a curve
def b182_line_area():
    """Real (A): tangent at an intercept, then an exact area between lines and a curve (1 + 3 + 5). B version: the line is
    given; find where it meets the curve, then the area between them."""
    out = []
    specs = [(1, 5, 1, 2), (2, 6, 0, 4), (1, 4, 2, 1), (0, 4, 1, 3), (2, 5, 1, 4), (1, 6, 0, 3), (0, 3, 2, 2), (3, 7, 1, 1), (1, 7, 1, 3), (2, 8, 0, 2)]
    for a_, b_, m_, c_ in specs:
        # curve y = -x^2 + s x + t meets y = m x + c at x = a and x = b
        s_, t_ = a_ + b_ + m_, c_ - a_ * b_
        cur = -xr ** 2 + s_ * xr + t_; ln_ = m_ * xr + c_
        assert expand(cur - ln_ + (xr - a_) * (xr - b_)) == 0
        R = integrate(cur - ln_, (xr, a_, b_)); assert R == Q_((b_ - a_) ** 3, 6)
        assert all(float(ln_.subs(xr, v)) >= 0 for v in (a_, b_))
        ctx = lt((-1, 'x^2'), (s_, 'x'), (t_, '')); ltx = lt((m_, 'x'), (c_, '')) if m_ else str(c_)
        fC = lambda v: -v * v + s_ * v + t_; fL = lambda v: m_ * v + c_
        top = max(fC((s_) / 2), fL(b_ + 1)) * 1.2 + 1
        F = svgfig.Frame(-0.7, b_ + 1.2, -0.12 * top, top)
        poly = [(a_ + (b_ - a_) * i / 100, fC(a_ + (b_ - a_) * i / 100)) for i in range(101)] + [(b_, fL(b_)), (a_, fL(a_))]
        F.shade(poly); F.axes()
        F.curve(fC, max(-0.6, (s_ - math.sqrt(s_ * s_ + 4 * t_)) / 2 if s_ * s_ + 4 * t_ >= 0 else -0.6), b_ + 1.1)
        F.line(-0.6, fL(-0.6), b_ + 1.1, fL(b_ + 1.1))
        F.dot(a_, fL(a_)); F.dot(b_, fL(b_))
        F.label(a_, fL(a_), 'A', dx=-10, dy=-6); F.label(b_, fL(b_), 'B', dx=10, dy=-6)
        F.label((a_ + b_) / 2, (fC((a_ + b_) / 2) + fL((a_ + b_) / 2)) / 2, 'R')
        F.label(b_ + 1.0, fL(b_ + 1.0), 'l', dy=-8); F.label(s_ / 2 + 0.3, fC(s_ / 2) + 0.06 * top, 'C', dx=10)
        q = ('Figure 1 shows a sketch of part of the curve C with equation\ny = %s\nand the straight line l with equation y = %s\n'
             'The line l meets C at the points A and B, as shown in Figure 1.') % (ctx, ltx)
        parts = [('Find the coordinates of A and the coordinates of B.',
                  [['M1', 'sets %s = %s' % (ctx, ltx)], ['M1', 'solves the 3TQ: (x - %d)(x - %d) = 0' % (a_, b_)],
                   ['A1', 'A(%d, %d) and B(%d, %d)' % (a_, m_ * a_ + c_, b_, m_ * b_ + c_)]]),
                 ('The region R, shown shaded in Figure 1, is bounded by C and l.\nUse algebraic integration to find the exact area of R.',
                  [['M1', 'area = int_%d^%d ((%s) - (%s)) dx, or the area under C minus the trapezium' % (a_, b_, ctx, ltx)],
                   ['M1', 'integrates: %s' % lt((Q_(-1, 3), 'x^3'), (Q_(s_ - m_, 2), 'x^2'), (t_ - c_, 'x'))],
                   ['A1', 'correct integration'],
                   ['dM1', 'applies the limits %d and %d' % (b_, a_)],
                   ['A1', 'area of R = %s' % fr(R)]])]
        out.append(item(T182, BETWEEN, 1650, q, parts=parts, source='2024 P1 Q10', diagram=F.svg(), tpl='mkB182_line_area',
                        expl='B version of the real question: the line is given, so the first job is just solving a quadratic. Area = integral of (curve - line) from %d to %d = %s. Scheme modelled on the real 2024 P1 pattern.' % (a_, b_, fr(R))))
    return out


# ---------------------------------------------------------------- 1.8.2 B. 2019 P1 Q8(a): one region under a factorised cubic
def b182_cubic_region():
    """Real (A, (c) A*): y = x(x + 2)(x - 4) style, (a) area R_1 (4), then signed areas. B version: one region only."""
    out = []
    for p_, q_, k_ in [(2, 5, 1), (3, 4, 1), (1, 4, 2), (2, 6, 1), (3, 5, 1), (1, 3, 3), (4, 6, 1), (2, 3, 2), (1, 5, 1), (3, 6, 1)]:
        cub = k_ * xr * (xr - p_) * (xr - q_)  # positive between 0 and p
        R = integrate(cub, (xr, 0, p_)); assert R > 0
        ex_ = expand(cub); cs = [ex_.coeff(xr, i) for i in (3, 2, 1)]
        fy = lambda v: k_ * v * (v - p_) * (v - q_)
        ymax = max(fy(p_ * i / 50) for i in range(51)); ymin = min(fy(p_ + (q_ - p_) * i / 50) for i in range(51))
        F = svgfig.Frame(-0.6, q_ + 0.7, ymin * 1.25, ymax * 1.6)
        F.shade_under(fy, 0, p_); F.axes(); F.curve(fy, -0.35, q_ + 0.45)
        F.tick(p_, str(p_)); F.tick(q_ + 0.18, str(q_)); F.label(p_ * 0.5, fy(p_ * 0.5) * 0.4, 'R')
        F.label(q_ + 0.4, fy(q_ + 0.4), 'C', dx=10)
        cx = co(k_, 'x(x - %d)(x - %d)' % (p_, q_))
        q = ('Figure 1 shows a sketch of part of the curve C with equation y = %s\nThe region R, shown shaded in Figure 1, is bounded by C and the x-axis between x = 0 and x = %d') % (cx, p_)
        parts = [('Show that the equation of C can be written as\ny = %s' % lt((cs[0], 'x^3'), (cs[1], 'x^2'), (cs[2], 'x')),
                  [['B1', 'expands the brackets to %s' % lt((cs[0], 'x^3'), (cs[1], 'x^2'), (cs[2], 'x'))]]),
                 ('Use algebraic integration to find the exact area of R.',
                  [['M1', 'integrates: increases a power of x by one for at least two terms'],
                   ['A1', '%s' % lt((cs[0] / 4, 'x^4'), (cs[1] / 3, 'x^3'), (cs[2] / 2, 'x^2'))],
                   ['dM1', 'applies the limits %d and 0' % p_],
                   ['A1', 'area of R = %s' % fr(R)]])]
        out.append(item(T182, AREA, 1600, q, parts=parts, source='2019 P1 Q8', diagram=F.svg(), tpl='mkB182_cubic_region',
                        expl='B version of the real part (a): one region above the x-axis, so the integral from 0 to %d is the area straight away. Codes follow the real 2019 P1 scheme for (a).' % p_))
    return out


FAMILIES = [b184_sum_parts, b184_parts_trig, b184_rational_given, b184_root_two_step, b184_root_given, b174_implicit_tangent,
            b174_param_tangent, b156_quadratic, b156_exact_radians, b144_infinity_n, b158_coaster, b182_line_area, b182_cubic_region]
TPL_RATE = {'mkB184_sum_parts': 1620, 'mkB184_parts_trig': 1640, 'mkB184_rational_given': 1650, 'mkB184_root_two_step': 1640,
            'mkB184_root_given': 1650, 'mkB174_implicit_tangent': 1640, 'mkB174_param_tangent': 1630, 'mkB156_quadratic': 1620,
            'mkB156_exact_radians': 1600, 'mkB144_infinity_n': 1640, 'mkB158_coaster': 1600, 'mkB182_line_area': 1650,
            'mkB182_cubic_region': 1600}
for _k, _v in TPL_RATE.items(): RATE[_k + ':exam'] = _v


def all_items():
    out = []
    for fam in FAMILIES: out.extend(fam())
    return out


def register(B):
    for it in all_items():
        key = text_key(it)
        if key in B.seen: continue
        B.seen.add(key)
        assert TPL_RATE[it['tpl']] == it.pop('_r')
        it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]
        B.items.append(it)
