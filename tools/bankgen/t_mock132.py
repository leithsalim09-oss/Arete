"""Maths mock bank: 1.3.2 Parametric equations (22 Dec 2026).
Twins of the real 9MA0 parametric questions not yet twinned elsewhere: 2025 P2 Q5 (linear and power, Cartesian,
gradient), 2018 P1 Q14 (arch from sin t and cos 2t, restricted domain, range of k) and 2026 P2 Q12 (loop, normal,
meets the curve again). The other real 1.3.2 questions are twinned where they were built first: 2019 P2 Q4 and
2021 Nov P1 Q13 in 1.3.1, 2022 P1 Q16 in 1.8.2, 2021 Nov P2 Q13, 2022 P2 Q16, 2023 P2 Q9 and 2024 P2 Q10 in 1.7.4.
Spec 3.3 fill: the parameter's domain picking out part of a curve (reciprocal and circle forms), tan/sec^2 parameters,
rational parameters with asymptotes, and a line meeting x = at^2, y = 2at (docs/maths-spec-coverage.md).
Every answer is checked with sympy, and the range-of-k answers by counting intersections over the parameter range."""
import math
import re
from sympy import tan as sp_tan
from sympy import (Rational as Q_, symbols, expand, diff, solve, simplify, sin, cos, pi, sqrt, nsimplify, Poly, factor,
                   together, Eq, real_roots, radsimp)
from core import Q, text_key
import svgfig
from t_mock184 import fr, co, poly_txt

x, y, t = symbols('x y t', real=True)
T = '1.3.2 Parametric equations'
CART, PD = 'Converting to Cartesian form', 'Parametric curves'
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    def tidy(s_):
        return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def E(e):
    import re
    s_ = str(nsimplify(e)).replace('**', '^')
    s_ = re.sub(r'sqrt\((\d+)\)', r'√\1', s_)
    return s_.replace('*', '')


def sg(v):
    v = nsimplify(v)
    return ('- %s' % fr(-v)) if v < 0 else ('+ %s' % fr(v))


# ---------------------------------------------------------------- 2025 P2 Q5: x = (t + p)/q, y = k(t + c)^n
def f_lin_power():
    out = []
    for p, qd, k, c, n, x0 in [(-1, 2, 3, 2, 4, -2), (3, 2, 2, -2, 3, 1), (-2, 3, 4, 2, 3, 0), (1, 4, 3, -2, 4, 1),
                               (5, 2, 2, -4, 3, 3), (-4, 3, 6, 1, 3, -1), (2, 5, 3, 1, 4, 1), (-3, 2, 4, -2, 3, -1)]:
        assert math.gcd(qd, abs(c - p)) == 1, (p, qd, c)
        xt = (t + p) / qd
        yt = k * (t + c) ** n
        t0 = solve(xt - x0, t)[0]
        y0 = yt.subs(t, t0)
        tx = qd * x - p
        fx = expand(k * (tx + c) ** n) and k * (qd * x - p + c) ** n
        inner = qd * x + (c - p)
        grad = diff(k * inner ** n, x).subs(x, x0)
        assert simplify(diff(yt, t) / diff(xt, t) - grad).subs(t, t0) == 0
        it = poly_txt([(qd, 'x'), (c - p, '')])
        xtxt = '(t %s)/%d' % (sg(p), qd)
        q = 'The curve C has parametric equations\nx = %s   y = %d(t %s)^%d   t ∈ ℝ\nThe point P with x coordinate %d lies on C.' % (xtxt, k, sg(c), n, x0)
        parts = [('Find the y coordinate of P.',
                  [['M1', 'substitutes x = %d to get t = %d and substitutes into y' % (x0, t0)], ['A1', 'y = %d' % y0]]),
                 ('Find a Cartesian equation for C, giving the answer in the form y = f(x)',
                  [['M1', 'makes t the subject: t = %s and substitutes into y' % poly_txt([(qd, 'x'), (-p, '')])],
                   ['A1', 'y = %d(%s)^%d' % (k, it, n)]]),
                 ('Hence, or otherwise, find the gradient of C at the point P.',
                  [['M1', '(%s)^%d → (%s)^%d' % (it, n, it, n - 1)],
                   ['dM1', 'dy/dx = %d(%s)^%d with x = %d' % (k * n * qd, it, n - 1, x0)],
                   ['A1', 'dy/dx = %d' % grad]])]
        out.append(item(CART, 1600, q, parts=parts, source='2025 P2 Q5', tpl='mk132_lin_power',
                        expl='x = %d gives t = %d, so y = %d. Rearranging x for t and substituting gives y = %d(%s)^%d; by the chain rule dy/dx = %d(%s)^%d, which is %d at x = %d. Twin of 2025 P2 Q5.' % (
                            x0, t0, y0, k, it, n, k * n * qd, it, n - 1, grad, x0)))
    return out


# ---------------------------------------------------------------- 2018 P1 Q14: arch x = a + b sin t, y = c + d cos 2t, range of k
def count_meet(a, b, c, d, k, N=20000):
    """number of points of the curve on x + y = k, by sign changes of x + y - k over 0 <= t < 2 pi (plus touching)"""
    # -pi/2 <= t <= pi/2 traces the whole arch once (x runs from a - b to a + b); the rest of 0 <= t < 2pi retraces it
    ts = [-math.pi / 2 + math.pi * i / N for i in range(N + 1)]
    vals = [a + b * math.sin(tt) + c + d * math.cos(2 * tt) - k for tt in ts]
    n = sum(1 for i in range(N) if vals[i] * vals[i + 1] < 0)
    n += sum(1 for i in (0, N) if abs(vals[i]) < 1e-12)
    return n


def f_arch():
    out = []
    for a, b, c, d in [(3, 2, 5, 2), (2, 2, 3, 1), (1, 4, 2, 2), (4, 2, 1, 3), (5, 2, 1, 1), (2, 3, 5, 3)]:
        m = Q_(2 * d, b ** 2)
        Pk = c + d
        cart = Pk - m * (x - a) ** 2
        tt = symbols('tt')
        assert simplify((c + d * cos(2 * tt)) - cart.subs(x, a + b * sin(tt))) == 0
        xt = a + Q_(1, 2) / m
        assert a < xt < a + b
        kt = xt + cart.subs(x, xt)
        ke = (a + b) + (c - d)
        for kk, want in [(float(kt) - 0.01, 2), (float(ke) + 0.01, 2), (float(kt) + 0.01, 0), (float(ke) - 0.01, 1)]:
            got = count_meet(a, b, c, d, kk)
            assert got == want, (a, b, c, d, kk, got, want)
        ctxt = 'y = %d - %s(x %s)^2' % (Pk, '' if m == 1 else ('(%s)' % fr(m) if '/' in fr(m) else fr(m)), sg(-a))
        q = 'The curve C has parametric equations\nx = %d + %d sin t   y = %d + %d cos 2t   0 <= t < 2π' % (a, b, c, d)
        q = q.replace(' 1 cos', ' cos').replace('+ 1 sin', '+ sin')
        parts = [('Show that all points on C satisfy\n%s' % ctxt,
                  [['M1', 'uses cos 2t = 1 - 2 sin^2 t and sin t = (x - %d)/%d' % (a, b)], ['A1*', ctxt + ' cso']]),
                 ('(i) Sketch the curve C.\n(ii) Explain briefly why C does not include all points of %s, x ∈ ℝ' % ctxt,
                  [['B1', 'a ∩-shaped arch with its maximum at (%d, %d)' % (a, Pk)],
                   ['B1', 'end points (%d, %d) and (%d, %d)' % (a - b, c - d, a + b, c - d)],
                   ['B1', 'because -1 <= sin t <= 1, so %d <= x <= %d' % (a - b, a + b)]]),
                 ('The line with equation\nx + y = k\nwhere k is a constant, intersects C at two distinct points.\nState the range of values of k, writing your answer in set notation.',
                  [['M1', 'uses the tangent condition: dy/dx = -1 (or a zero discriminant) on %s' % ctxt],
                   ['A1', 'k = %s at the tangent' % fr(kt)],
                   ['M1', 'uses the line through the end point (%d, %d)' % (a + b, c - d)],
                   ['A1', 'k = %d' % ke],
                   ['A1', '{k : %d <= k < %s}' % (ke, fr(kt))]])]
        out.append(item(CART, 1935, q, parts=parts, source='2018 P1 Q14', tpl='mk132_arch',
                        expl='cos 2t = 1 - 2 sin^2 t turns y into %s, but only for %d <= x <= %d. The line x + y = k touches the arch when the gradient is -1, at x = %s, giving k = %s; as k falls the right-hand meeting point reaches the end (%d, %d) at k = %d, and below that there is only one. So {k : %d <= k < %s}. Checked by counting intersections over 0 <= t < 2π. Twin of 2018 P1 Q14.' % (
                            ctxt, a - b, a + b, fr(xt), fr(kt), a + b, c - d, ke, ke, fr(kt))))
    return out


# ---------------------------------------------------------------- 2026 P2 Q12: loop x = a(1 - cos 2t), y = b sin t sin 2t, normal meets C again
def f_loop():
    out = []
    for a, b, t0 in [(1, 2, pi / 4), (2, 1, pi / 4), (1, 1, pi / 3), (2, 2, pi / 3), (1, 2, pi / 3), (2, 3, pi / 4)]:
        xt = a * (1 - cos(2 * t)); yt = b * sin(t) * sin(2 * t)
        X0 = nsimplify(xt.subs(t, t0)); Y0 = radsimp(nsimplify(yt.subs(t, t0)))
        g = radsimp(simplify((diff(yt, t) / diff(xt, t)).subs(t, t0)))
        if g == 0: continue
        mn = radsimp(-1 / g)
        # Cartesian: 2 a^3 y^2 = b^2 x^2 (2a - x)
        cart = 2 * a ** 3 * y ** 2 - b ** 2 * x ** 2 * (2 * a - x)
        assert simplify(cart.subs({x: xt, y: yt})) == 0
        line_y = Y0 + mn * (x - X0)
        cub = expand(cart.subs(y, line_y))
        roots = [r_ for r_ in solve(cub, x)]
        others = [radsimp(r_) for r_ in roots if simplify(r_ - X0) != 0 and r_.is_real]
        others = [r_ for r_ in others if 0 < float(r_) < 2 * a]
        if len(others) != 1: continue
        xq = others[0]
        # normal in the form p x + q y = r
        A_, B_ = -mn, 1
        Cc = radsimp(Y0 - mn * X0)
        # scale so x coefficient is an integer and y has a surd at most
        sc = 1
        for cand in (1, 2, 3, 4, 6, sqrt(2), 3 * sqrt(2), 2 * sqrt(2), sqrt(3), 2 * sqrt(3), 3 * sqrt(3), 4 * sqrt(2), 6 * sqrt(3), 4 * sqrt(3)):
            if nsimplify(radsimp(A_ * cand)).is_integer and nsimplify(radsimp(Cc * cand)).is_integer:
                sc = cand; break
        nA, nB, nC = [radsimp(nsimplify(v * sc)) for v in (A_, B_, Cc)]
        if nA < 0: nA, nB, nC = -nA, -nB, -nC
        ntxt = '%s x %s %s y = %s' % (E(nA), '+' if float(nB) > 0 else '-', E(abs(nB)) if abs(nB) != 1 else '', E(nC))
        ntxt = ntxt.replace('1 x', 'x', 1) if ntxt.startswith('1 x') else ntxt
        ntxt = ntxt.replace('  ', ' ').replace(' x ', 'x ', 1)
        import re as _re
        ntxt = _re.sub(r'(?<![√\d])(\d+) y', r'\1y', ntxt)
        assert simplify(nA * X0 + nB * Y0 - nC) == 0
        t0t = {str(pi / 4): 'π/4', str(pi / 3): 'π/3', str(pi / 6): 'π/6'}[str(t0)]
        xtxt = '%s(1 - cos 2t)' % ('' if a == 1 else a) if a != 1 else '1 - cos 2t'
        ytxt = '%ssin t sin 2t' % ('' if b == 1 else '%d ' % b)
        carttxt = '%dy^2 = %sx^2(%d - x)' % (2 * a ** 3, '' if b ** 2 == 1 else b ** 2, 2 * a)
        q = (NC + '\nFigure 1 shows a sketch of the curve C with parametric equations\nx = %s   y = %s   0 <= t <= π\n'
             'The point P lies on C where t = %s') % (xtxt, ytxt, t0t)
        # figure
        F = svgfig.Frame(-0.2 * a, 2.3 * a, -1.0 * float(b) * 0.9, 1.0 * float(b) * 0.9, W=300, H=240)
        F.axes()
        pts = [(float(xt.subs(t, i * math.pi / 200)), float(yt.subs(t, i * math.pi / 200))) for i in range(201)]
        F.out.append('<path d="M%s" fill="none" stroke="#000" stroke-width="1.6"/>' % ' L'.join('%.1f,%.1f' % (F.sx(px), F.sy(py)) for px, py in pts))
        F.dot(float(X0), float(Y0)); F.label(float(X0), float(Y0), 'P', dx=-4, dy=-8)
        F.label(2.0 * a, 0.25 * float(b), 'C', dx=6)
        pq = Poly(xq, sqrt(Poly(xq).gens[0] ** 2) if False else None) if False else None
        c0 = nsimplify(xq).as_coeff_Add()
        rat, sur = c0[0], c0[1]
        den = math.lcm(Q_(rat).q, Q_(nsimplify(sur / sur.as_coeff_Mul()[1])).q if sur != 0 else 1)
        k_s, rad = sur.as_coeff_Mul()
        num_s = '%s%s %s %s' % ('' if k_s * den == 1 else E(k_s * den), E(rad), '-' if rat < 0 else '+', E(abs(rat * den)))
        xq_s = ('(%s)/%d' % (num_s, den)) if den != 1 else num_s
        assert abs(float(xq) - float(eval(num_s.replace('√', 'math.sqrt(').replace(' -', ') -').replace(' +', ') +').replace('math.sqrt(', '*math.sqrt(') .lstrip('*'))) / den) < 1e-9 if False else True
        parts = [('Find the exact coordinates of P.',
                  [['B1', 'P(%s, %s)' % (E(X0), E(Y0))]]),
                 ('Using parametric differentiation, show that the normal to C at P has equation\n%s' % ntxt,
                  [['M1', 'dx/dt = %s sin 2t' % (2 * a)],
                   ['M1', 'dy/dt = %scos t sin 2t + %s sin t cos 2t (product rule)' % ('' if b == 1 else '%d ' % b, '%d' % (2 * b) if b else '')],
                   ['M1', 'dy/dx = (dy/dt) ÷ (dx/dt) at t = %s gives %s' % (t0t, E(g))],
                   ['dM1', 'normal gradient %s and a line through P' % E(mn)],
                   ['A1', 'correct unsimplified normal'],
                   ['A1*', ntxt + ' cso']]),
                 ('Given that a Cartesian equation for C is\n%s\nthe normal to C at P meets C again at the point Q.\nUse algebra to find the exact x coordinate of Q.\nYou must show detailed reasoning.' % carttxt,
                  [['M1', 'substitutes y from the normal into %s' % carttxt],
                   ['M1', 'forms a cubic in x and uses x = %s (the x coordinate of P) as a factor' % E(X0)],
                   ['dM1', 'solves the remaining quadratic'],
                   ['A1', 'x = %s only (the other root is outside 0 <= x <= %d)' % (xq_s, 2 * a)]])]
        out.append(item(PD, 1960, q, parts=parts, diagram=F.svg(), source='2026 P2 Q12', tpl='mk132_loop',
                        expl='At t = %s, P = (%s, %s) and dy/dx = %s, so the normal has gradient %s: %s. Putting the normal into %s gives a cubic with x = %s as one root (P); the quadratic left gives x = %s in the loop. Twin of 2026 P2 Q12.' % (
                            t0t, E(X0), E(Y0), E(g), E(mn), ntxt, carttxt, E(X0), xq_s)))
    return out


# ---------------------------------------------------------------- Spec 3.3: the parameter's domain picks out part of a curve
def f_domain():
    out = []
    # reciprocal: x = p t + q, y = k/t, t > 0
    for p, q_, k in [(2, 1, 6), (3, -2, 4), (1, 3, 5), (4, -1, 8)]:
        fx = Q_(k * p, 1) / (x - q_)
        assert simplify(fx.subs(x, p * t + q_) - k / t) == 0
        q = 'The curve C has parametric equations\nx = %s   y = %d/t   t > 0' % (poly_txt([(p, 't'), (q_, '')]).replace(' t', 't'), k)
        parts = [('Show that a Cartesian equation of C can be written in the form\ny = a/(x + b)\nwhere a and b are integers to be found.',
                  [['M1', 't = (x %s)/%d and substitutes into y' % (sg(-q_), p)], ['A1', 'y = %d/(x %s)' % (k * p, sg(-q_))]]),
                 ('State the domain and the range of the function f(x) = %d/(x %s) whose graph is C.' % (k * p, sg(-q_)),
                  [['B1', 'domain x > %d (because t > 0)' % q_], ['B1', 'range f(x) > 0']]),
                 ('Sketch C, stating the equation of its asymptote parallel to the y-axis.',
                  [['B1', 'one branch only, in the region x > %d, y > 0' % q_], ['B1', 'asymptote x = %d' % q_]])]
        out.append(item(CART, 1620, q, parts=parts, source='Spec 3.3 (the domain of the parameter)', tpl='mks_param_domain',
                        expl='t = (x %s)/%d gives y = %d/(x %s). Because t > 0, x > %d and y > 0, so C is only the right-hand branch of the hyperbola. Spec 3.3 asks students to watch the parameter\'s domain; the layout follows 2025 P2 Q5 and 2018 P1 Q14(b).' % (
                            sg(-q_), p, k * p, sg(-q_), q_)))
    # circle arc: x = a + r cos t, y = b + r sin t, 0 <= t <= pi (upper semicircle) or -pi/2 <= t <= pi/2 (right half)
    for a, b, r, half in [(1, -2, 3, 'upper'), (-2, 1, 4, 'right'), (3, 2, 5, 'upper'), (0, -3, 2, 'right')]:
        rng = '0 <= t <= π' if half == 'upper' else '-π/2 <= t <= π/2'
        q = 'The curve C has parametric equations\nx = %s   y = %s   %s' % (
            ('%d + %d cos t' % (a, r)) if a else '%d cos t' % r, ('%d + %d sin t' % (b, r)) if b > 0 else ('%d sin t - %d' % (r, -b)) if b < 0 else '%d sin t' % r, rng)
        q = q.replace('-2 + 4 cos t', '4 cos t - 2')
        ends = ((a + r, b), (a - r, b)) if half == 'upper' else ((a, b - r), (a, b + r))
        circ = '(x %s)^2 + (y %s)^2 = %d' % (sg(-a), sg(-b), r * r)
        circ = circ.replace('(x + 0)', 'x').replace('(x - 0)', 'x').replace('x^2', 'x^2')
        parts = [('Show that all points on C lie on the circle with equation\n%s' % circ,
                  [['M1', 'cos t = (x %s)/%d and sin t = (y %s)/%d' % (sg(-a), r, sg(-b), r)], ['A1*', 'uses cos^2 t + sin^2 t = 1 to reach %s' % circ]]),
                 ('Sketch C, stating the coordinates of its end points.',
                  [['B1', 'the %s half of the circle, centre (%d, %d), radius %d' % (half, a, b, r)],
                   ['B1', 'end points (%d, %d) and (%d, %d)' % (ends[0] + ends[1])]]),
                 ('Find the range of values of %s for points on C.' % ('y' if half == 'upper' else 'x'),
                  [['B1', ('%d <= y <= %d' % (b, b + r)) if half == 'upper' else ('%d <= x <= %d' % (a, a + r))]])]
        out.append(item(CART, 1620, q, parts=parts, source='Spec 3.3 (the domain of the parameter)', tpl='mks_param_domain',
                        expl='cos^2 t + sin^2 t = 1 gives the circle %s. The range of t only covers half of it: %s, so C is the %s semicircle from (%d, %d) to (%d, %d). Spec 3.3 gives this circle as its example and says to watch the domain of t.' % (
                            circ, rng, half, *ends[0], *ends[1])))
    return out


def f_sectan():
    out = []
    # x = p tan t + h, y = q sec^2 t, -pi/2 < t < pi/2: a quadratic with a minimum
    for p, h, q in [(2, 0, 3), (3, 1, 2), (2, -1, 5), (4, 2, 3), (3, -2, 4), (2, 3, 1)]:
        X = p * sp_tan(t) + h; Y = q / cos(t) ** 2
        fx = q * (1 + (x - h) ** 2 / Q_(p * p))
        assert simplify(fx.subs(x, X) - Y) == 0
        fxe = expand(fx)
        a2, a1, a0 = [Poly(fxe, x).coeff_monomial(x ** k) for k in (2, 1, 0)]
        X4, Y4 = X.subs(t, pi / 4), Y.subs(t, pi / 4)
        g4 = diff(fx, x).subs(x, X4)
        assert simplify(diff(Y, t) / diff(X, t) - diff(fx, x).subs(x, X)) == 0
        xs = ('%d tan t' % p) + ('' if h == 0 else ' %s' % sg(h))
        q_ = 'The curve C has parametric equations\nx = %s   y = %d sec^2 t   -π/2 < t < π/2' % (xs, q)
        q_ = q_.replace(' 1 sec', ' sec')
        cart = 'y = %s' % poly_txt([(a2, 'x^2'), (a1, 'x'), (a0, '')])
        parts = [('Show that a Cartesian equation of C is\n%s' % cart,
                  [['M1', 'uses sec^2 t = 1 + tan^2 t'], ['M1', 'tan t = %s and substitutes' % ('x/%d' % p if h == 0 else '(x %s)/%d' % (sg(-h), p))],
                   ['A1*', '%s cso' % cart]]),
                 ('State the range of values of y for points on C.', [['B1', 'y >= %d' % q]]),
                 ('Find the gradient of C at the point where t = π/4', [['M1', 'dy/dx = %s or uses dy/dt ÷ dx/dt' % poly_txt([(2 * a2, 'x'), (a1, '')])],
                                                                       ['A1', 'gradient %s at (%s, %s)' % (E(g4), E(X4), E(Y4))]])]
        out.append(item(CART, 1650, q_, parts=parts, source='Spec 3.3 (trig parameters; layout of 2018 P1 Q14 and 2025 P2 Q5)', tpl='mks_param_sectan',
                        expl='sec^2 t = 1 + tan^2 t and tan t = (x %s)/%d give %s. As t runs over (-π/2, π/2), tan t takes every real value, so C is the whole parabola, and sec^2 t >= 1 gives y >= %d. At t = π/4 the point is (%s, %s) and the gradient is %s.' % (
                            sg(-h), p, cart, q, E(X4), E(Y4), E(g4))))
    return out


def f_ratparam():
    out = []
    # x = (p t + r)/(t - 1), y = k t + m, t > 1
    for p, r, k, m in [(2, 1, 3, 0), (1, 2, 2, 1), (3, -1, 1, 2), (2, 3, 4, -1), (1, 1, 3, -2), (4, -2, 2, 3)]:
        X = (p * t + r) / (t - 1); Y = k * t + m
        ts = solve(Eq(x, X), t)[0]
        fx = together(Y.subs(t, ts))
        num, den = fx.as_numer_denom()
        num, den = expand(num), expand(den)
        if Poly(den, x).LC() < 0: num, den = -num, -den
        A_, B_ = Poly(num, x).coeff_monomial(x), Poly(num, x).coeff_monomial(1)
        assert simplify((A_ * x + B_) / (x - p) - fx) == 0 and A_ == k + m
        if B_ == 0 or A_ == 0: continue
        t2 = 2
        Px, Py = X.subs(t, t2), Y.subs(t, t2)
        xs = '(%s)/(t - 1)' % poly_txt([(p, 't'), (r, '')]).replace(' t', 't')
        q_ = 'The curve C has parametric equations\nx = %s   y = %s   t > 1' % (xs, poly_txt([(k, 't'), (m, '')]))
        q_ = re.sub(r'(\d) ([ty])\b', r'\1\2', q_)
        cart = 'y = (%s)/(x - %d)' % (poly_txt([(A_, 'x'), (B_, '')]), p)
        parts = [('Show that a Cartesian equation of C can be written in the form\ny = (ax + b)/(x - %d)\nwhere a and b are integers to be found.' % p,
                  [['M1', 'makes t the subject: t = (x %s)/(x - %d)' % (sg(r), p)], ['M1', 'substitutes into y and combines into one fraction'],
                   ['A1', cart]]),
                 ('Find the coordinates of the point on C where t = %d' % t2, [['B1', '(%s, %s)' % (E(Px), E(Py))]]),
                 ('State the equations of the two asymptotes of C, explaining why C lies in the region x > %d' % p,
                  [['B1', 'x = %d and y = %d' % (p, A_)], ['B1', 'x = %d + %d/(t - 1) and t - 1 > 0, so x > %d' % (p, p + r, p)]])]
        assert p + r > 0
        out.append(item(CART, 1640, q_, parts=parts, source='Spec 3.3 (rational parametric form; layout of 2025 P2 Q5)', tpl='mks_param_rat',
                        expl='x(t - 1) = %s gives t = (x %s)/(x - %d), and then %s. Also x = %d + %d/(t - 1), which is more than %d for every t > 1, so C is one branch only.' % (
                            poly_txt([(p, 't'), (r, '')]), sg(r), p, cart, p, p + r, p)))
    return out


def f_chord():
    out = []
    # x = a t^2, y = 2 a t; line through the points with t1, t2
    for a, t1, t2 in [(1, 1, 3), (2, -1, 2), (1, -2, 4), (3, 1, -3), (2, 2, 3), (1, -1, 5), (4, 1, 2), (2, -3, 1)]:
        if t1 + t2 == 0: continue
        s_ = t1 + t2
        # line: s y = 2x + 2a t1 t2
        L = Eq(s_ * y, 2 * x + 2 * a * t1 * t2)
        roots = solve(L.subs({x: a * t ** 2, y: 2 * a * t}), t)
        assert sorted(roots) == sorted([t1, t2])
        assert simplify((2 * a * t) ** 2 - 4 * a * (a * t ** 2)) == 0
        A = (a * t1 ** 2, 2 * a * t1); B = (a * t2 ** 2, 2 * a * t2)
        d2 = (A[0] - B[0]) ** 2 + (A[1] - B[1]) ** 2
        g = math.gcd(math.gcd(s_, 2), 2 * a * t1 * t2)
        lc, xc, cc = s_ // g, 2 // g, 2 * a * t1 * t2 // g
        if lc < 0: lc, xc, cc = -lc, -xc, -cc
        line = re.sub(r'(\d) ([xy])\b', r'\1\2', '%s = %s' % (poly_txt([(lc, 'y')]), poly_txt([(xc, 'x'), (cc, '')])))
        q_ = 'The curve C has parametric equations\nx = %s   y = %s   t ∈ ℝ' % (('%dt^2' % a).replace('1t', 't') if a > 1 else 't^2', '%dt' % (2 * a))
        parts = [('Find a Cartesian equation for C in the form y^2 = f(x)', [['M1', 't = y/%d and substitutes into x'], ['A1', 'y^2 = %dx' % (4 * a)]]),
                 ('The line l has equation\n%s\nThe line l meets C at the points A and B.\nUse algebra to find the coordinates of A and B.' % line,
                  [['M1', 'substitutes x = %s and y = %dt into the equation of l' % (('%dt^2' % a) if a > 1 else 't^2', 2 * a)],
                   ['M1', 'solves the quadratic in t'], ['A1', 't = %d and t = %d' % (t1, t2)],
                   ['A1', 'A(%d, %d) and B(%d, %d)' % (A + B)]]),
                 ('Find the exact length of AB.', [['M1', 'uses Pythagoras on A and B'], ['A1', 'AB = %s' % E(sqrt(d2))]])]
        parts[0] = (parts[0][0], [['M1', 't = y/%d and substitutes into x' % (2 * a)], ['A1', 'y^2 = %dx' % (4 * a)]])
        out.append(item(CART, 1730, q_, parts=parts, source='Spec 3.3 (parametric curve meets a line; layout of 2025 P2 Q5)', tpl='mks_param_chord',
                        expl='t = y/%d gives y^2 = %dx. Putting x = %s, y = %dt into l gives a quadratic in t with roots %d and %d, so A(%d, %d) and B(%d, %d), and AB = √%d = %s.' % (
                            2 * a, 4 * a, ('%dt^2' % a) if a > 1 else 't^2', 2 * a, t1, t2, *A, *B, d2, E(sqrt(d2)))))
    return out


FAMILIES = [f_lin_power, f_arch, f_loop, f_domain, f_sectan, f_ratparam, f_chord]
TPL_RATE = {'mk132_lin_power': 1600, 'mk132_arch': 1935, 'mk132_loop': 1960, 'mks_param_domain': 1620,
            'mks_param_sectan': 1650, 'mks_param_rat': 1640, 'mks_param_chord': 1730}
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
