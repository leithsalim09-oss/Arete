"""Maths mock bank, topic 1.7.4 Implicit and parametric (Dec 2026 rebuild, docs/pure-guide.md v2).
Every question is a twin of a named real Edexcel 9MA0 question (in "source"): same parts, marks, wording and kind of
answer, with different numbers. Every answer is computed and checked here with sympy before it is written. Figures
only where the real question has one. Scheme codes are the real ones where the scheme is held (2018 P1, 2019 P1,
2019 P2, Nov 2021 P2, 2023 P2, 2024 P2); Nov 2020 P1 and 2022 P2 are modelled and say so."""
import math
from sympy import (Rational as Q_, sqrt, symbols, solve, diff, expand, simplify, sin, cos, tan, sec, csc, cot, pi, log, E,
                   Poly, div, nsimplify, gcd, factor, cancel, Integer, atan)
from core import Q, text_key
import svgfig
from t_mock184 import fr, co, poly_txt

T = '1.7.4 Implicit and parametric'
IMP, PAR = 'Implicit differentiation', 'Parametric differentiation'
x, y, t, th = symbols('x y t theta', real=True)
RATE = {}


def item(sub, rate, q, parts=None, expl='', source='', diagram=None, tpl=''):
    def tidy(s_):
        import re
        s_ = s_.replace('**', '^').replace('*', ' ')
        return re.sub(r'(\d) (y|p|q|t)\b', r'\1\2', s_)
    parts = [(tidy(a), [[s_[0], tidy(s_[1])] for s_ in b]) for a, b in parts]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def rnd(v, d):
    v = float(v); f = abs(v) * 10 ** d
    assert abs(f - math.floor(f) - 0.5) > 0.02, ('boundary', v, d)
    return '%.*f' % (d, v)


def lt(*terms):
    """linear/poly terms [(coef, body)] -> text"""
    return poly_txt(list(terms)) or '0'


def ex(v):
    """exact value as text"""
    return str(nsimplify(v)).replace('**', '^').replace('*', ' ')


def int_line(m, x0, y0):
    """line through (x0, y0) with gradient m as ax + by + c = 0, integers, a > 0 (or b > 0 if a = 0)"""
    m = nsimplify(m)
    a, b = m.p, -m.q  # m.p x - m.q y + c = 0
    c = -(a * x0 + b * y0)
    g = math.gcd(math.gcd(abs(a), abs(b)), abs(int(c)))
    a, b, c = a // g, b // g, int(c) // g
    if a < 0 or (a == 0 and b < 0): a, b, c = -a, -b, -c
    return a, b, c, (lt((a, 'x'), (b, 'y'), (c, '')) + ' = 0')


# ---------------------------------------------------------------- 2018 P1 Q9: closed curve, dy/dx, furthest west/east point, explain north
def ellipse_svg(a, b, c, N, px, py, qx, qy):
    pts = []
    for i in range(361):
        ph = math.radians(i)
        d = a * math.cos(ph) ** 2 + b * math.cos(ph) * math.sin(ph) + c * math.sin(ph) ** 2
        rho = math.sqrt(N / d); pts.append((rho * math.cos(ph), rho * math.sin(ph)))
    X = max(abs(p[0]) for p in pts) * 1.25; Y = max(abs(p[1]) for p in pts) * 1.3
    F = svgfig.Frame(-X, X, -Y, Y, W=340, H=260)
    F.axes(xlab='x (East)', ylab='y (North)')
    F.out.append('<path d="M%s Z" fill="none" stroke="#000" stroke-width="1.6"/>' % ' L'.join('%.1f,%.1f' % (F.sx(u), F.sy(v)) for u, v in pts))
    F.dot(px, py); F.dot(qx, qy)
    F.label(px, py, 'P', dx=-12, dy=4); F.label(qx, qy, 'Q', dx=12, dy=4)
    return F.svg()


def f_2018p1q9():
    out = []
    V = [(1, -2, 2, 40, 'east'), (1, 2, 3, 72, 'west'), (3, -2, 1, 36, 'west'), (1, -4, 6, 45, 'east'), (2, -4, 3, 24, 'west')]
    for a, b, c, N, side in V:
        curve = a * x ** 2 + b * x * y + c * y ** 2 - N
        yp = symbols('yp')
        sol = solve(diff(curve.subs(y, y), x) + diff(curve, y) * yp, yp)[0]
        num, den = -(2 * a * x + b * y), (b * x + 2 * c * y)
        g = gcd(Poly(num, x, y).content(), Poly(den, x, y).content())
        num, den = expand(num / g), expand(den / g)
        if Poly(den, y).coeff_monomial(y) < 0: num, den = -num, -den
        assert simplify(sol - num / den) == 0
        ntxt = lt((Poly(num, x, y).coeff_monomial(y), 'y'), (Poly(num, x, y).coeff_monomial(x), 'x'))
        dtxt = lt((Poly(den, x, y).coeff_monomial(y), 'y'), (Poly(den, x, y).coeff_monomial(x), 'x'))
        # vertical tangents: den = 0
        sols = solve([den, curve], [x, y], dict=True)
        sols = sorted(sols, key=lambda s_: float(s_[x]))
        W_, E_ = sols[0], sols[-1]
        tgt = E_ if side == 'east' else W_
        pname = 'Q' if side == 'east' else 'P'
        xr = solve(den, x)[0]
        y2 = solve(curve.subs(x, xr), y)
        # north: numerator = 0
        nsols = sorted(solve([num, curve], [x, y], dict=True), key=lambda s_: float(s_[y]))
        assert len(nsols) == 2
        q = 'Figure 1 shows a sketch of the curve with equation\n%s = %d' % (lt((a, 'x^2'), (b, 'xy'), (c, 'y^2')), N)
        parts = [('Show that\ndy/dx = (%s)/(%s)' % (ntxt, dtxt),
                  [['M1', 'differentiates implicitly with either %s correct or the product %s correct' % (co(2 * c, 'y dy/dx'), lt((b, 'x dy/dx'), (b, 'y')))],
                   ['A1', '%s = 0' % lt((2 * a, 'x'), (b, 'x dy/dx'), (b, 'y'), (2 * c, 'y dy/dx'))],
                   ['M1', 'collects the dy/dx terms and factorises'],
                   ['A1*', 'dy/dx = (%s)/(%s) cso' % (ntxt, dtxt)]]),
                 ('The curve is used to model the shape of a cycle track, with distances in km, where x is the distance east of O and y is the distance north of O.\n'
                  'Points P and Q represent the points that are furthest west and furthest east of the origin O, as shown in Figure 1.\nUsing part (a),\nfind the exact coordinates of the point %s.' % pname,
                  [['M1', 'furthest %s means dx/dy = 0, so %s = 0' % (side, dtxt)],
                   ['dM1', 'substitutes x = %s into the curve' % ex(xr)],
                   ['A1', 'y^2 = %s' % ex(y2[-1] ** 2)],
                   ['ddM1', 'chooses the %s point (x %s 0)' % (side, '>' if side == 'east' else '<')],
                   ['A1', '%s(%s, %s)' % (pname, ex(tgt[x]), ex(tgt[y]))]]),
                 ('Explain briefly how to find the coordinates of the point that is furthest north of the origin O.\n(You do not need to carry out this calculation).',
                  [['B1', 'solve %s = 0 (dy/dx = 0) simultaneously with the curve and take the point with the positive y coordinate' % ntxt]])]
        out.append(item(IMP, 1870, q, parts=parts, source='2018 P1 Q9', diagram=ellipse_svg(a, b, c, N, float(W_[x]), float(W_[y]), float(E_[x]), float(E_[y])), tpl='mk174_track',
                        expl='Furthest east or west is where the tangent is vertical: the denominator of dy/dx is zero. Substituting x = %s gives y^2 = %s; the %s point has x %s 0. Codes follow the real 2018 P1 scheme (M1 2.1, A1, M1 2.1, A1*; M1, dM1, A1, ddM1, A1; B1 3.1a).' % (
                            ex(xr), ex(y2[-1] ** 2), side, '>' if side == 'east' else '<')))
    return out


# ---------------------------------------------------------------- 2019 P1 Q14: x = k sin(my), small angles, dy/dx = 1/(a sqrt(b - x^2))
def f_2019p1q14():
    out = []
    for k, m in [(3, 2), (5, 2), (2, 3), (4, 3), (6, 2)]:
        xy = k * sin(m * y)
        d0 = 1 / diff(xy, y).subs(y, 0)
        dydx = 1 / diff(xy, y)
        target = 1 / (m * sqrt(k ** 2 - x ** 2))
        for yv in [0.1, -0.2, 0.3]:
            xv = float(xy.subs(y, yv)); assert abs(float(dydx.subs(y, yv)) - float(target.subs(x, xv))) < 1e-12
        lim = 'pi/%d' % (2 * m)
        q = ('The curve C, in the standard Cartesian plane, is defined by the equation\nx = %d sin %dy   -%s < y < %s\nThe curve C passes through the origin O') % (k, m, lim, lim)
        parts = [('Find the value of dy/dx at the origin.',
                  [['M1', 'dx/dy = %d cos %dy and inverts it' % (k * m, m)],
                   ['A1', 'dy/dx = %s at O' % fr(d0)]]),
                 ('(i) Use the small angle approximation for sin %dy to find an equation linking x and y for points close to the origin.\n(ii) Explain the relationship between the answers to (a) and (b)(i).' % m,
                  [['B1', '(i) sin %dy ≈ %dy so x = %dy' % (m, m, k * m)],
                   ['B1', '(ii) y = %s is the tangent to C at O, so its gradient is the answer to (a)' % (co(d0, 'x'))]]),
                 ('Show that, for all points (x, y) lying on C,\ndy/dx = 1/(a sqrt(b - x^2))\nwhere a and b are constants to be found.',
                  [['M1', 'dx/dy = %d cos %dy and uses cos^2 %dy = 1 - sin^2 %dy' % (k * m, m, m, m)],
                   ['A1', 'cos %dy = sqrt(1 - x^2/%d), positive because -%s < y < %s' % (m, k * k, lim, lim)],
                   ['A1', 'dy/dx = 1/(%d sqrt(%d - x^2)), a = %d, b = %d' % (m, k * k, m, k * k)]])]
        out.append(item(IMP, 1780, q, parts=parts, source='2019 P1 Q14', tpl='mk174_x_of_y',
                        expl='x is a function of y, so find dx/dy and invert. cos %dy is positive on the domain, so take the positive root: %d cos %dy = sqrt(%d - x^2) times %d. Codes follow the real 2019 P1 scheme (M1, A1; B1, B1 2.4; M1 2.1, A1, A1). Also uses 1.5.1.' % (
                            m, k, m, k * k, m)))
    return out


# ---------------------------------------------------------------- 2019 P2 Q11: (kx)^x turning point by logs, interval, iteration, behaviour
def f_2019p2q11():
    out = []
    V = [(2, 6, 1.5), (1, 3, 1.8), (3, 10, 1.5), (2, 3, 1.2), (1, 5, 2.1)]
    for k, c, lo in V:
        f = lambda v: (k * v) ** v
        tp = 1 / (k * E)
        a_, b_ = lo, round(lo + 0.1, 1)
        fa, fb = f(a_), f(b_)
        assert fa < c < fb and a_ > float(tp)
        alpha = a_
        for _ in range(200):
            alpha = alpha - (f(alpha) - c) / (f(alpha) * (math.log(k * alpha) + 1))
        assert a_ < alpha < b_
        g = lambda v: (c / k) * (k * v) ** (1 - v)
        assert abs(g(alpha) - alpha) < 1e-9
        xs = [a_]
        for _ in range(3): xs.append(g(xs[-1]))
        txt = [rnd(v, 3) for v in xs[1:]]
        gd = (g(alpha + 1e-6) - g(alpha - 1e-6)) / 2e-6
        if abs(gd) > 1:
            beh = 'the values oscillate either side of alpha (alternately above and below it) and move further away, so the sequence diverges and does not converge to alpha'
        else:
            beh = 'the values oscillate either side of alpha and converge to alpha' if gd < 0 else 'the values increase or decrease steadily and converge to alpha'
        ytxt = 'x^x' if k == 1 else '(%dx)^x' % k
        it_txt = ('%dx_n^(1 - x_n)' % c) if k == 1 else '%s(%dx_n)^(1 - x_n)' % (fr(Q_(c, k)) if Q_(c, k).q == 1 else '(%s)' % fr(Q_(c, k)), k)
        q = 'A curve C has equation\ny = %s,   x > 0' % ytxt
        parts = [('Find, by firstly taking logarithms, the x coordinate of the turning point of C.\n(Solutions based entirely on graphical or numerical methods are not acceptable.)',
                  [['M1', 'ln y = x ln %s' % ('x' if k == 1 else '%dx' % k)],
                   ['M1', 'differentiates implicitly: (1/y) dy/dx = ln %s + 1' % ('x' if k == 1 else '%dx' % k)],
                   ['M1', 'sets dy/dx = 0'],
                   ['A1', 'ln %s = -1' % ('x' if k == 1 else '%dx' % k)],
                   ['A1', 'x = %s' % ('1/e' if k == 1 else '1/(%de)' % k)]]),
                 ('The point P(alpha, %d) lies on C.\nShow that %s < alpha < %s' % (c, a_, b_),
                  [['M1', 'evaluates %s at %s and %s (or %s - %d): %s and %s' % (ytxt, a_, b_, ytxt, c, rnd(fa, 3), rnd(fb, 3))],
                   ['A1', 'one value below %d and one above, and C is continuous, so %s < alpha < %s' % (c, a_, b_)]]),
                 ('A possible iteration formula that could be used in an attempt to find alpha is\nx_(n+1) = %s\nUsing this formula with x_1 = %s\nfind x_4 to 3 decimal places,' % (it_txt, a_),
                  [['M1', 'attempts the iteration, x_2 = %s' % txt[0]],
                   ['A1', 'x_4 = %s' % txt[2]]]),
                 ('describe the long-term behaviour of x_n',
                  [['B1', 'the values oscillate (alternate above and below alpha)' if gd < 0 else 'the values move steadily'],
                   ['B1', 'and %s' % ('diverge, so the formula does not find alpha' if abs(gd) > 1 else 'converge to alpha')]])]
        out.append(item(IMP, 1850, q, parts=parts, source='2019 P2 Q11', tpl='mk174_x_to_x',
                        expl='Take logs first: ln y = x ln %s, then differentiate implicitly. The turning point is where ln %s = -1. Iterates: %s. Long term: %s. Codes follow the real 2019 P2 scheme. Also uses 1.9.0 and 1.9.1.' % (
                            'x' if k == 1 else '%dx' % k, 'x' if k == 1 else '%dx' % k, ', '.join(txt), beh)))
    return out


# ---------------------------------------------------------------- Nov 2020 P1 Q15: x^2 tan y = c, dy/dx, point of inflection
def f_2020p1q15():
    out = []
    for c in [3, 6, 12, 15, 18]:
        yx = atan(c / x ** 2)
        d1 = simplify(diff(yx, x))
        assert simplify(d1 + 2 * c * x / (x ** 4 + c ** 2)) == 0
        d2 = simplify(diff(d1, x))
        x4 = Q_(c * c, 3)
        xi = x4 ** Q_(1, 4)
        assert abs(float(d2.subs(x, xi))) < 1e-12
        l, r = float(d2.subs(x, float(xi) - 0.1)), float(d2.subs(x, float(xi) + 0.1))
        assert l * r < 0
        q = 'A curve C has equation\nx^2 tan y = %d   x > 0   0 < y < pi/2' % c
        parts = [('Show that\ndy/dx = -%dx/(x^4 + %d)' % (2 * c, c * c),
                  [['M1', 'differentiates implicitly: 2x tan y + x^2 sec^2 y dy/dx = 0 (or y = arctan(%d/x^2))' % c],
                   ['M1', 'uses sec^2 y = 1 + tan^2 y'],
                   ['M1', 'uses tan y = %d/x^2 to write dy/dx in terms of x' % c],
                   ['A1*', 'dy/dx = -%dx/(x^4 + %d) cso' % (2 * c, c * c)]]),
                 ('Prove that C has a point of inflection at x = %s^(1/4)' % fr(x4),
                  [['M1', 'quotient rule: d^2y/dx^2 = -%d(x^4 + %d - 4x^4)/(x^4 + %d)^2' % (2 * c, c * c, c * c)],
                   ['A1', 'd^2y/dx^2 = 0 when x^4 = %s' % fr(x4)],
                   ['A1', 'd^2y/dx^2 changes sign either side (e.g. %s and %s), so a point of inflection' % (('negative' if l < 0 else 'positive'), ('negative' if r < 0 else 'positive'))]])]
        out.append(item(IMP, 1950, q, parts=parts, source='2020 Nov P1 Q15', tpl='mk174_tan_inflection',
                        expl='sec^2 y = 1 + tan^2 y = 1 + %d/x^4, then multiply through by x^4. d^2y/dx^2 = 0 is not enough: show the sign changes. Scheme modelled on the real pattern (no official Nov 2020 P1 scheme held).' % (c * c)))
    return out


# ---------------------------------------------------------------- Nov 2021 P2 Q8: px^3 + qxy + 3y^2 = N, normal given, find p and q
def f_2021p2q8():
    out = []
    p, q = symbols('p q')
    V = [(3, -4, 1, 2), (1, 4, -2, -1), (2, 3, 1, -3), (-1, 2, 2, 3), (4, -3, -1, 2)]
    for p_, q_, x0, y0 in V:
        N = p_ * x0 ** 3 + q_ * x0 * y0 + 3 * y0 ** 2
        den = q_ * x0 + 6 * y0; assert den != 0
        mt = Q_(-(3 * p_ * x0 ** 2 + q_ * y0), den); assert mt != 0
        mn = -1 / mt
        a, b, c_, ltxt = int_line(mn, x0, y0)
        sol = solve([p * x0 ** 3 + q * x0 * y0 + 3 * y0 ** 2 - N, -(3 * p * x0 ** 2 + q * y0) - mt * (q * x0 + 6 * y0)], [p, q], dict=True)
        assert len(sol) == 1 and sol[0][p] == p_ and sol[0][q] == q_
        qt = 'A curve C has equation\npx^3 + qxy + 3y^2 = %d\nwhere p and q are constants.' % N
        parts = [('Show that\ndy/dx = (-3px^2 - qy)/(qx + 6y)',
                  [['M1', 'differentiates implicitly with d/dx(qxy) = qx dy/dx + qy'],
                   ['A1', '3px^2 + qx dy/dx + qy + 6y dy/dx = 0'],
                   ['dM1', 'collects dy/dx terms and factorises'],
                   ['A1', 'dy/dx = (-3px^2 - qy)/(qx + 6y)']]),
                 ('The point P(%d, %d) lies on C.\nThe normal to C at P has equation\n%s\nFind the value of p and the value of q.' % (x0, y0, ltxt),
                  [['M1', 'substitutes (%d, %d) into C: %s = %d' % (x0, y0, lt((x0 ** 3, 'p'), (x0 * y0, 'q')), N - 3 * y0 ** 2)],
                   ['B1', 'normal gradient %s, so tangent gradient %s' % (fr(mn), fr(mt))],
                   ['M1', 'sets their dy/dx at P equal to %s: (%s)/(%s) = %s' % (fr(mt), lt((-3 * x0 ** 2, 'p'), (-y0, 'q')), lt((x0, 'q'), (6 * y0, '')), fr(mt))],
                   ['dM1', 'solves the two equations simultaneously'],
                   ['A1', 'p = %d, q = %d' % (p_, q_)]])]
        out.append(item(IMP, 1780, qt, parts=parts, source='2021 Nov P2 Q8', tpl='mk174_find_pq',
                        expl='Two facts give two linear equations in p and q: P is on C, and the tangent gradient at P is -1 over the normal gradient. Codes follow the real Nov 2021 P2 scheme (M1 2.1, A1, dM1 2.1, A1; M1, B1 2.2a, M1 3.1a, dM1, A1). Also uses 1.3.0.'))
    return out


# ---------------------------------------------------------------- Nov 2021 P2 Q13: x = k sin 2theta or cos 2theta, y = cosec^n theta
def f_2021p2q13():
    out = []
    V = [('sin', 1, 2, 4, pi / 6), ('cos', 1, 3, 8, pi / 6), ('cos', 2, 2, Q_(4, 3), pi / 3), ('cos', 1, 4, 4, pi / 4), ('sin', 4, 3, 8, pi / 6)]
    for fn, k, n, yv, t0 in V:
        xt = k * (sin(2 * th) if fn == 'sin' else cos(2 * th)); yt = csc(th) ** n
        assert simplify(yt.subs(th, t0) - yv) == 0
        g = simplify(diff(yt, th) / diff(xt, th))
        gv = nsimplify(simplify(g.subs(th, t0)))
        xtxt = '%s%s 2theta' % ('' if k == 1 else '%d ' % k, fn)
        dxt = co(2 * k if fn == 'sin' else -2 * k, '%s 2theta' % ('cos' if fn == 'sin' else 'sin'))
        dyt = '-%dcosec^%d theta cot theta' % (n, n)
        q = 'A curve C has parametric equations\nx = %s   y = cosec^%d theta   0 < theta < pi/2' % (xtxt, n)
        parts = [('Find an expression for dy/dx in terms of theta.',
                  [['B1', 'dy/dtheta = %s' % dyt],
                   ['M1', 'dy/dx = (dy/dtheta) ÷ (dx/dtheta) with dx/dtheta = %s' % dxt],
                   ['A1', 'dy/dx = (%s)/(%s)' % (dyt, dxt)]]),
                 ('Hence find the exact value of the gradient of C at the point where y = %s' % fr(yv),
                  [['M1', 'cosec^%d theta = %s so sin theta = %s, theta = %s' % (n, fr(yv), ex(sin(t0)), ex(t0).replace(' ', ''))],
                   ['M1', 'substitutes theta = %s into their dy/dx' % ex(t0).replace(' ', '')],
                   ['A1', 'gradient = %s' % ex(gv)]])]
        out.append(item(PAR, 1760, q, parts=parts, source='2021 Nov P2 Q13', tpl='mk174_cosec_param',
                        expl='d/dtheta(cosec theta) = -cosec theta cot theta, so the chain rule gives %s. y = %s gives sin theta = %s on 0 < theta < pi/2. Codes follow the real Nov 2021 P2 scheme (B1 M1 A1; M1 3.1a, M1 2.1, A1 2.2a). Also uses 1.5.3.' % (
                            dyt, fr(yv), ex(sin(t0)))))
    return out


# ---------------------------------------------------------------- 2022 P2 Q16: tan/sec^2 parametric, normal, Cartesian parabola, range of k
def f_2022p2q16():
    out = []
    for a, b, c, d in [(4, 1, 3, 2), (2, -1, 3, 1), (3, 2, 2, 5), (4, 2, 4, 1), (6, 1, 4, 2)]:
        assert a * a < 4 * c * c
        xt = a * tan(t) + b; yt = c * sec(t) ** 2 + d
        g = simplify(diff(yt, t) / diff(xt, t))
        gq = g.subs(t, pi / 4); assert gq == Q_(2 * c, a)
        X0, Y0 = a + b, 2 * c + d
        mn = Q_(-a, 2 * c); cn = Y0 - mn * X0
        Yc = c + c * (x - b) ** 2 / a ** 2 + d
        for tv in [-0.5, 0.3, 0.9]: assert abs(float(Yc.subs(x, xt.subs(t, tv)) - yt.subs(t, tv))) < 1e-9
        xl, xr = b - a, b + a * math.sqrt(3)
        xtan = solve(diff(Yc, x) - mn, x)[0]
        assert xl < xtan < xr
        ktan = Yc.subs(x, xtan) - mn * xtan
        kend = Yc.subs(x, xl) - mn * xl
        assert ktan < kend
        # check two intersections in the domain only for ktan < k <= kend
        k_ = symbols('k')
        for kv, want in [(ktan + (kend - ktan) / 2, 2), (kend, 2), (kend + Q_(1, 10), 1), (ktan - Q_(1, 10), 0)]:
            rts = [r_ for r_ in solve(Yc - (mn * x + kv), x) if r_.is_real and xl - 1e-12 <= float(r_) <= xr + 1e-12]
            assert len(rts) == want, (kv, rts)
        Ytxt = '%s(x %s %d)^2 + %s' % ('' if Q_(c, a * a) == 1 else '(%s)' % fr(Q_(c, a * a)) if Q_(c, a * a).q != 1 else fr(Q_(c, a * a)), '-' if b > 0 else '+', abs(b), fr(c + d))
        F = svgfig.Frame(xl - 0.3 * a, xr + 0.3 * a, -0.15 * float(Yc.subs(x, xr)), float(Yc.subs(x, xr)) * 1.15)
        F.axes()
        F.curve(lambda v: float(Yc.subs(x, v)), xl, xr)
        F.label(xr, float(Yc.subs(x, xr)), 'C', dx=10, dy=4)
        ntxt = 'y = %s + %s' % (co(mn, 'x'), fr(cn)) if cn > 0 else 'y = %s - %s' % (co(mn, 'x'), fr(-cn))
        q = ('Figure 1 shows a sketch of the curve C with parametric equations\nx = %d tan t %s %d   y = %d sec^2 t + %d   -pi/4 <= t <= pi/3') % (a, '+' if b > 0 else '-', abs(b), c, d)
        parts = [('Show that an equation of the normal to C at the point where t = pi/4 is\n%s' % ntxt,
                  [['M1', 'dx/dt = %d sec^2 t and dy/dt = %d sec^2 t tan t' % (a, 2 * c)],
                   ['A1', 'dy/dx = %s' % co(Q_(2 * c, a), 'tan t')],
                   ['B1', 'at t = pi/4 the point is (%d, %d)' % (X0, Y0)],
                   ['M1', 'normal gradient = %s and uses y - %d = %s(x - %d)' % (fr(mn), Y0, fr(mn), X0)],
                   ['A1*', '%s cso' % ntxt]]),
                 ('Show that all points on C satisfy the equation\ny = %s' % Ytxt,
                  [['M1', 'uses sec^2 t = 1 + tan^2 t with tan t = (x %s %d)/%d' % ('-' if b > 0 else '+', abs(b), a)],
                   ['A1*', 'y = %s' % Ytxt]]),
                 ('The straight line with equation\ny = %s + k\nwhere k is a constant, intersects C at two distinct points.\nFind the range of possible values for k.' % co(mn, 'x'),
                  [['M1', 'sets %s = %s + k and uses the discriminant, or the gradient %s, to find the tangent case' % (Ytxt, co(mn, 'x'), fr(mn))],
                   ['A1', 'tangent when k = %s' % fr(ktan)],
                   ['M1', 'uses the end of C where t = -pi/4, (%d, %s)' % (xl, fr(Yc.subs(x, xl)))],
                   ['A1', 'k = %s there' % fr(kend)],
                   ['A1', '%s < k <= %s' % (fr(ktan), fr(kend))]])]
        out.append(item(PAR, 1950, q, parts=parts, source='2022 P2 Q16', diagram=F.svg(), tpl='mk174_tan_sec_k',
                        expl='The line is parallel to the normal. It touches C when k = %s; it must still meet C twice inside the domain, and the end t = -pi/4 at (%d, %s) gives k = %s, included. Scheme modelled on the real pattern (no official 2022 P2 scheme held). Also uses 1.3.2 and 1.2.2.' % (
                            fr(ktan), xl, fr(Yc.subs(x, xl)), fr(kend))))
    return out


# ---------------------------------------------------------------- 2023 P2 Q7: cubic implicit curve, normal at P with integer coefficients
def f_2023p2q7():
    out = []
    for al, be, ga, x0, y0 in [(1, 3, 2, -1, 3), (2, 1, 3, 1, -2), (1, -4, 2, 3, 2), (1, 5, 1, -2, 4), (3, 2, 1, -1, 4)]:
        N = al * x0 ** 3 + be * x0 * y0 + ga * y0 ** 2
        num = -(3 * al * x ** 2 + be * y); den = be * x + 2 * ga * y
        mt = Q_(num.subs({x: x0, y: y0}), den.subs({x: x0, y: y0}))
        assert den.subs({x: x0, y: y0}) != 0 and mt != 0
        a, b, c_, ltxt = int_line(-1 / mt, x0, y0)
        q = 'In this question you should show all stages of your working.\nSolutions relying on calculator technology are not acceptable.\nThe curve C has equation\n%s = %d' % (
            lt((al, 'x^3'), (be, 'xy'), (ga, 'y^2')), N)
        dtxt = '(%s)/(%s)' % (lt((-3 * al, 'x^2'), (-be, 'y')), lt((be, 'x'), (2 * ga, 'y')))
        parts = [('Find dy/dx in terms of x and y.',
                  [['M1', 'differentiates implicitly with %s' % co(2 * ga, 'y dy/dx')],
                   ['B1', 'd/dx(%s) = %s' % (co(be, 'xy'), lt((be, 'x dy/dx'), (be, 'y')))],
                   ['M1', 'collects and factorises the dy/dx terms'],
                   ['A1', 'dy/dx = %s' % dtxt]]),
                 ('The point P(%d, %d) lies on C.\nFind the equation of the normal to C at P, giving your answer in the form ax + by + c = 0, where a, b and c are integers to be found.' % (x0, y0),
                  [['M1', 'substitutes (%d, %d) into their dy/dx: %s' % (x0, y0, fr(mt))],
                   ['dM1', 'normal gradient %s and a line through P' % fr(-1 / mt)],
                   ['A1', ltxt]])]
        out.append(item(IMP, 1700, q, parts=parts, source='2023 P2 Q7', tpl='mk174_normal_int',
                        expl='Product rule on %s. At P, dy/dx = %s, so the normal gradient is %s. Codes follow the real 2023 P2 scheme (M1 1.1b, B1 1.1b, M1 2.1, A1 1.1b; M1 1.1b, dM1 1.1b, A1 2.2a). Also uses 1.3.0.' % (
                            co(be, 'xy'), fr(mt), fr(-1 / mt))))
    return out


# ---------------------------------------------------------------- 2023 P2 Q9: x = t^2 + 2pt + q, y = 2m ln(t + p): Cartesian and tangent with ln
def f_2023p2q9():
    out = []
    for p_, q_, m in [(2, -5, 2), (1, -15, 3), (3, -27, 1), (5, -11, 4), (2, -45, 3)]:
        B = p_ ** 2 - q_; s = int(math.isqrt(B)); assert s * s == B
        xt = t ** 2 + 2 * p_ * t + q_; yt = 2 * m * log(t + p_)
        Yc = m * log(x + B)
        for tv in [0.5, 1.5, 3.0]: assert abs(float(Yc.subs(x, xt.subs(t, tv)) - yt.subs(t, tv))) < 1e-9
        t0 = s - p_; assert t0 > -p_ and xt.subs(t, t0) == 0
        grad = Q_(m, B)
        a, b, cc = -m, B, 2 * m * B
        ltxt = '%s = %s ln %d' % (lt((a, 'x'), (b, 'y')), cc, s)
        q = 'A curve C has parametric equations\nx = %s   y = %s   t > -%d' % (lt((1, 't^2'), (2 * p_, 't'), (q_, '')), co(2 * m, 'ln(t + %d)' % p_), p_)
        parts = [('Show that a Cartesian equation of C is\ny = A ln(x + B)   x > -B\nwhere A and B are integers to be found.',
                  [['M1', 'completes the square: x = (t + %d)^2 - %d' % (p_, B)],
                   ['M1', 'y = %s = %s ln (t + %d)^2 and substitutes' % (co(2 * m, 'ln(t + %d)' % p_), fr(m), p_)],
                   ['A1cso', 'y = %s, A = %d, B = %d' % (co(m, 'ln(x + %d)' % B), m, B)]]),
                 ('Find the equation of the tangent to C at the point where C cuts the y-axis.\nGive your answer in the form ax + by = c ln %d, where a, b and c are integers.' % s,
                  [['B1ft', 'C cuts the y-axis at (0, %s)' % co(2 * m, 'ln %d' % s)],
                   ['M1', 'dy/dx = %d/(x + %d)' % (m, B)],
                   ['dM1', 'gradient %s at x = 0 and forms the tangent' % fr(grad)],
                   ['A1', ltxt]])]
        out.append(item(PAR, 1780, q, parts=parts, source='2023 P2 Q9', tpl='mk174_param_ln',
                        expl='x + %d = (t + %d)^2, so %s ln(t + %d) = %d ln(x + %d) using the power law. At x = 0, t = %d and y = %s; gradient %s. Codes follow the real 2023 P2 scheme (M1 1.1b, M1 2.1, A1cso 1.1b; B1ft 2.2a, M1 2.1, dM1 3.1a, A1 2.2a). Also uses 1.3.2 and 1.6.3.' % (
                            B, p_, 2 * m, p_, m, B, t0, co(2 * m, 'ln %d' % s), fr(grad))))
    return out


# ---------------------------------------------------------------- 2024 P2 Q10: x = (t + a)^2, y = b - t^3, tangent at P, slide height
def f_2024p2q10():
    out = []
    for a, b in [(4, 2), (5, 1), (6, 2), (3, 2), (5, 3)]:
        xt = (t + a) ** 2; yt = b - t ** 3
        X0, Y0 = xt.subs(t, -1), yt.subs(t, -1)
        sol = [tv for tv in solve(xt - X0, t) if -2 <= tv <= 1]
        assert sol == [-1]
        g = (diff(yt, t) / diff(xt, t)).subs(t, -1)
        A_, B_, C_, ltxt = int_line(g, X0, Y0)
        ltxt2 = '%s = %d' % (lt((A_, 'x'), (B_, 'y')), -C_)
        top = yt.subs(t, -2)
        tv = [-2 + 3 * i / 100 for i in range(101)]
        X1 = max(float(xt.subs(t, v)) for v in tv); Y1 = max(float(yt.subs(t, v)) for v in tv); Ym = min(float(yt.subs(t, v)) for v in tv)
        F = svgfig.Frame(-0.06 * X1, X1 * 1.15, min(0, Ym) - 0.15 * Y1, Y1 * 1.25)
        F.axes()
        F.out.append('<path d="M%s" fill="none" stroke="#000" stroke-width="1.6"/>' % ' L'.join('%.1f,%.1f' % (F.sx(float(xt.subs(t, v))), F.sy(float(yt.subs(t, v)))) for v in tv))
        F.dot(float(X0), float(Y0)); F.label(float(X0), float(Y0), 'P', dx=8, dy=-8)
        q = 'Figure 1 shows a sketch of the curve C with parametric equations\nx = (t + %d)^2   y = %d - t^3   -2 <= t <= 1\nThe point P(%d, %d) lies on C.' % (a, b, X0, Y0)
        parts = [('Using parametric differentiation, show that the tangent to C at P has equation\n%s' % ltxt2,
                  [['B1', 't = -1 at P'],
                   ['M1', 'dx/dt = 2(t + %d) and dy/dt = -3t^2' % a],
                   ['M1', 'dy/dx = -3t^2/(2(t + %d)) = %s at t = -1' % (a, fr(g))],
                   ['ddM1', 'forms y - %d = %s(x - %d)' % (Y0, fr(g), X0)],
                   ['A1*', '%s cso' % ltxt2]]),
                 ('The curve C is used to model the shape of a water slide.\nGiven that the units are metres and that y is the height of the slide above the level of the water,\nfind, according to the model, the greatest height of the slide above water level.',
                  [['B1', '%d m (at t = -2)' % top]])]
        out.append(item(PAR, 1760, q, parts=parts, source='2024 P2 Q10', diagram=F.svg(), tpl='mk174_slide',
                        expl='x = %d needs (t + %d)^2 = %d with -2 <= t <= 1, so t = -1. y = %d - t^3 decreases as t increases, so the greatest height is at t = -2. Codes follow the real 2024 P2 scheme (B1 2.2a, M1, M1, ddM1 2.1, A1*; B1 3.4). Also uses 1.3.3.' % (
                            X0, a, X0, b)))
    return out


# ---------------------------------------------------------------- 2024 P2 Q15: (x + y)^3 = ax^2 - by + c, normal at P does not meet C again
def f_2024p2q15():
    out = []
    for (x0, y0), a, b, c in [((1, 0), 2, -1, -1), ((2, -1), 1, -1, -2), ((1, -1), 1, 4, -5), ((2, 0), 4, -4, -8), ((1, 1), 2, -4, 2)]:
        assert (x0 + y0) ** 3 == a * x0 ** 2 - b * y0 + c
        s = x0 + y0
        mt = Q_(2 * a * x0 - 3 * s ** 2, 3 * s ** 2 + b); n = -1 / mt; assert n.q == 1
        cn = y0 - n * x0
        yl = n * x + cn
        Pc = Poly(expand((x + yl) ** 3 - (a * x ** 2 - b * yl + c)), x)
        qq, rr = div(Pc, Poly(x - x0, x)); assert rr.is_zero and qq.eval(x0) != 0
        if Pc.LC() < 0: Pc, qq = -Pc, -qq
        cf = qq.all_coeffs(); disc = cf[1] ** 2 - 4 * cf[0] * cf[2]; assert disc < 0
        rhs = lt((a, 'x^2'), (-b, 'y'), (c, ''))
        ntxt = 'y = %s' % lt((n, 'x'), (cn, ''))
        dtxt = '(%s - 3(x + y)^2)/(3(x + y)^2 %s %d)' % (co(2 * a, 'x'), '+' if b > 0 else '-', abs(b))
        q = 'The curve C has equation\n(x + y)^3 = %s' % rhs
        parts = [('Find an expression for dy/dx in terms of x and y.',
                  [['M1', 'differentiates (x + y)^3 to 3(x + y)^2(1 + dy/dx)'],
                   ['A1', '3(x + y)^2(1 + dy/dx) = %s' % lt((2 * a, 'x'), (-b, 'dy/dx'))],
                   ['A1', 'all terms correct'],
                   ['M1', 'collects and factorises the dy/dx terms'],
                   ['A1', 'dy/dx = %s' % dtxt]]),
                 ('The point P(%d, %d) lies on C.\nShow that the normal to C at P has equation %s' % (x0, y0, ntxt),
                  [['M1', 'gradient at P is %s, so the normal gradient is %s' % (fr(mt), fr(n))],
                   ['A1*', '%s' % ntxt]]),
                 ('Prove that the normal to C at P does not meet C again.\nYou should use algebra for your proof and make your reasoning clear.',
                  [['M1', 'substitutes y = %s into C' % lt((n, 'x'), (cn, ''))],
                   ['A1', '%s = 0' % poly_txt([(v, ('x^%d' % (3 - i)) if i < 2 else ('x' if i == 2 else '')) for i, v in enumerate(Pc.all_coeffs())])],
                   ['dM1', 'divides by (x - %d): (x - %d)(%s) = 0' % (x0, x0, poly_txt([(cf[0], 'x^2'), (cf[1], 'x'), (cf[2], '')]))],
                   ['ddM1', 'considers the discriminant of the quadratic: %d < 0' % disc],
                   ['A1', 'so x = %d is the only real root and the normal meets C only at P' % x0]])]
        out.append(item(IMP, 1950, q, parts=parts, source='2024 P2 Q15', tpl='mk174_normal_once',
                        expl='Chain rule on (x + y)^3 gives 3(x + y)^2(1 + dy/dx). Substituting the normal gives a cubic that must have x = %d as a root (P); the other factor is a quadratic with discriminant %d < 0. Codes follow the real 2024 P2 scheme (M1 3.1a, A1, A1, M1 2.1, A1; M1 2.1, A1*; M1, A1, dM1 2.1, ddM1 2.1, A1 2.4). Also uses 1.1.0 and 1.2.2.' % (x0, disc)))
    return out


FAMILIES = [f_2018p1q9, f_2019p1q14, f_2019p2q11, f_2020p1q15, f_2021p2q8, f_2021p2q13, f_2022p2q16, f_2023p2q7, f_2023p2q9,
            f_2024p2q10, f_2024p2q15]
TPL_RATE = {'mk174_track': 1870, 'mk174_x_of_y': 1780, 'mk174_x_to_x': 1850, 'mk174_tan_inflection': 1950, 'mk174_find_pq': 1780,
            'mk174_cosec_param': 1760, 'mk174_tan_sec_k': 1950, 'mk174_normal_int': 1700, 'mk174_param_ln': 1780,
            'mk174_slide': 1760, 'mk174_normal_once': 1950}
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
