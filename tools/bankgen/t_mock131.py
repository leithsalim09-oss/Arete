"""Maths mock bank: 1.3.1 Circles (17 Dec 2026). Twins of the real 9MA0 questions on this topic
(docs/pure-guide-evidence.md + 2026 P2 Q15). Same part structure, marks and wording as the real question; scheme codes
from the real schemes where held. Every answer is checked with sympy."""
import math
from sympy import Rational as Q_, sqrt, symbols, solve, expand, simplify, Poly, nsimplify, cos, sin, acos, gcd_list
from core import Q, text_key
import svgfig
from t_mock184 import fr, co, poly_txt

T = '1.3.1 Circles'
EQN, TAN, MEET = 'Equation of a circle', 'Tangents and chords', 'Circles meeting lines and curves'
NC_D = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
x, y, t, k = symbols('x y t k', real=True)
RATE = {}


def item(sub, rate, q, parts=None, expl='', source='', diagram=None, tpl=''):
    def tidy(s_):
        import re
        s_ = s_.replace('**', '^').replace('*', ' ').replace('  ', ' ')
        return re.sub(r'(?<![\^\d])(\d+) ([xykt])(?![a-z])', r'\1\2', s_)
    parts = [(tidy(a), [[c[0], tidy(c[1])] for c in b]) for a, b in parts]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def rt(n):
    """√n simplified as text"""
    n = int(n)
    for f_ in range(int(math.isqrt(n)), 0, -1):
        if n % (f_ * f_) == 0:
            m = n // (f_ * f_)
            if m == 1: return str(f_)
            return ('√%d' % m) if f_ == 1 else '%d√%d' % (f_, m)


def pm(a, b, n):
    """a ± b√n text"""
    s_ = rt(b * b * n)
    return ('%s ± %s' % (fr(a), s_)) if a != 0 else '±' + s_


def circ_exp(a, b, F):
    """x^2 + y^2 - 2ax - 2by + F = 0 text for centre (a, b)"""
    return poly_txt([(1, 'x^2'), (1, 'y^2'), (-2 * a, 'x'), (-2 * b, 'y'), (F, '')]) + ' = 0'


def sq(v, var):
    v = int(v)
    if v == 0: return var + '^2'
    return '(%s %s %d)^2' % (var, '-' if v > 0 else '+', abs(v))


def path(F, pts):
    F.out.append('<path d="M%s" fill="none" stroke="#000" stroke-width="1.6"/>' % ' L'.join('%.1f,%.1f' % (F.sx(a), F.sy(b)) for a, b in pts))


def ring(cx, cy, r, n=180):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)]


def bad(v, d):
    f = abs(float(v)) * 10 ** d
    return abs(f - math.floor(f) - 0.5) < 0.02


# ---------------------------------------------------------------- 2018 P1 Q6: tangent at P, line PA, circle, the parallel tangent
def eqframe(xmin, xmax, ymin, ymax, size=320, pad=28):
    """Frame with equal x and y scale, so circles look like circles."""
    sc = (size - 2 * pad) / max(xmax - xmin, ymax - ymin)
    return svgfig.Frame(xmin, xmax, ymin, ymax, W=int((xmax - xmin) * sc + 2 * pad), H=int((ymax - ymin) * sc + 2 * pad), pad=pad)


def fig_tangent(a, b, m, P, r):
    lo, hi = a - r * 1.7, a + r * 1.7
    ylo, yhi = b - r * 1.6, b + r * 1.6
    F = eqframe(min(lo, -1), max(hi, 1), min(ylo, -1), max(yhi, 1), size=330)
    F.axes()
    path(F, ring(a, b, r))
    c0 = P[1] - m * P[0]
    # clip the tangent to the frame
    x0 = max(F.xmin, (F.ymin - c0) / m if m > 0 else (F.ymax - c0) / m)
    x1 = min(F.xmax, (F.ymax - c0) / m if m > 0 else (F.ymin - c0) / m)
    F.line(x0, m * x0 + c0, x1, m * x1 + c0)
    F.dot(a, b); F.dot(*P)
    F.label(a + 0.08 * r, b - 0.18 * r, 'A', anchor='start')
    ux, uy = (P[0] - a) / r, (P[1] - b) / r
    F.label(P[0], P[1], 'P', dx=16 * ux - 4, dy=-16 * uy + 4)
    F.label(x1, m * x1 + c0, 'l', dx=-10, dy=14)
    return F.svg()


def f_tangent():
    out = []
    for (a, b), m, s_ in [((5, 4), 3, -1), ((6, 2), 2, 1), ((4, 7), -2, 2), ((3, -2), 4, -1), ((-2, 5), 3, 1)]:
        P = (a + m * s_, b - s_)
        c0 = P[1] - m * P[0]
        r2 = (P[0] - a) ** 2 + (P[1] - b) ** 2
        P2 = (2 * a - P[0], 2 * b - P[1])
        kk = P2[1] - m * P2[0]
        # checks: tangent touches once, other tangent value
        for cc in (c0, kk):
            disc = Poly(expand((x - a) ** 2 + (m * x + cc - b) ** 2 - r2), x).discriminant()
            assert disc == 0
        rhs = m * b + a
        pa = '%sy + x = %d' % ('' if m == 1 else m, rhs) if m > 0 else '%dy - x = %d' % (-m, -rhs)
        lt = poly_txt([(m, 'x'), (c0, '')])
        q_ = ('Figure 1 shows a circle C with centre A(%d, %d). The line l with equation\ny = %s\nis the tangent to C at the point P.' % (a, b, lt))
        parts = [('Show that an equation of the line PA is %s' % pa,
                  [['M1', 'uses the perpendicular gradient %s' % fr(Q_(-1, m))],
                   ['dM1', 'forms the line through A(%d, %d)' % (a, b)],
                   ['A1*', '%s, cso' % pa]]),
                 ('Find an equation for C.',
                  [['M1', 'solves %s with y = %s to find P' % (pa, lt)],
                   ['A1', 'P = (%d, %d)' % P],
                   ['dM1', 'r^2 = (%d - %d)^2 + (%d - %d)^2' % (a, P[0], b, P[1])],
                   ['A1', '%s + %s = %d' % (sq(a, 'x'), sq(b, 'y'), r2)]]),
                 ('The line with equation y = %s, k ≠ %d is also a tangent to C. Find the value of the constant k.' % (co(m, 'x') + ' + k', c0),
                  [['M1', 'finds the other end of the diameter through P, (%d, %d), or uses b^2 - 4ac = 0' % P2],
                   ['M1', 'substitutes into y = %s + k' % co(m, 'x')],
                   ['A1', 'k = %d' % kk]])]
        out.append(item(TAN, 1680, q_, parts=parts, source='2018 P1 Q6', diagram=fig_tangent(a, b, m, P, math.sqrt(r2)), tpl='mk131_tangent',
                        expl='The radius AP is perpendicular to the tangent, so it has gradient %s: %s. Meeting l gives P(%d, %d) and r^2 = %d. The parallel tangent touches at the opposite end of the diameter, (%d, %d), so k = %d (k = %d is l itself). Twin of 2018 P1 Q6.' % (
                            fr(Q_(-1, m)), pa, P[0], P[1], r2, P2[0], P2[1], kk, c0)))
    return out


# ---------------------------------------------------------------- 2019 P2 Q4: parametric ellipse meets a circle
def fig_ellipse(A, B2, R2, X, Y, lab):
    B = math.sqrt(B2); R = math.sqrt(R2)
    M = max(A, R) * 1.25
    F = svgfig.Frame(-M, M, -M * 0.8, M * 0.8, W=340, H=280)
    F.axes()
    path(F, [(A * math.cos(2 * math.pi * i / 200), B * math.sin(2 * math.pi * i / 200)) for i in range(201)])
    path(F, ring(0, 0, R))
    F.dot(X, Y)
    F.label(X, Y, lab, dx=12 if X > 0 else -12, dy=16 if Y < 0 else -6)
    return F.svg()


def f_ellipse_circle():
    out = []
    for A, Bt, B2, c2, quad, lab in [(8, '2√3', 12, Q_(1, 4), 4, 'S'), (12, '4', 16, Q_(3, 4), 2, 'S'), (6, '3√2', 18, Q_(1, 2), 3, 'S'),
                                    (10, '2√6', 24, Q_(1, 4), 1, 'S'), (6, '2√2', 8, Q_(1, 2), 4, 'S')]:
        R2 = A * A * c2 + B2 * (1 - c2); assert R2.is_integer
        cs, sn = sqrt(c2), sqrt(1 - c2)
        sx = 1 if quad in (1, 4) else -1; sy = 1 if quad in (1, 2) else -1
        X = sx * A * cs; Y = sy * sqrt(B2) * sn
        Xs, Ys = [str(nsimplify(v)).replace('sqrt(', '√').replace(')', '').replace('*', '') for v in (X, Y)]
        assert simplify(X ** 2 + Y ** 2 - R2) == 0
        cnt = solve(A ** 2 * cos(t) ** 2 + B2 * sin(t) ** 2 - R2, t)
        qn = {1: '1st', 2: '2nd', 3: '3rd', 4: '4th'}[quad]
        q_ = ('Figure 1 shows a sketch of the curve with parametric equations\nx = %d cos t   y = %s sin t   0 ≤ t < 2π\nand the circle with equation x^2 + y^2 = %d.\n'
              'The curve and the circle meet at four points. The point S is the point of intersection in the %s quadrant.') % (A, Bt, R2, qn)
        parts = [('Find the Cartesian coordinates of S.',
                  [['M1', 'substitutes: %d cos^2 t + %d sin^2 t = %d' % (A * A, B2, R2)],
                   ['dM1', 'uses sin^2 t + cos^2 t = 1 to get an equation in one trig function'],
                   ['A1', 'cos^2 t = %s' % fr(c2)],
                   ['M1', 'chooses the signs for the %s quadrant' % qn],
                   ['A1', 'x = %s' % Xs],
                   ['A1', 'y = %s' % Ys]])]
        out.append(item(MEET, 1800, q_, parts=parts, source='2019 P2 Q4', diagram=fig_ellipse(A, B2, int(R2), float(X), float(Y), lab), tpl='mk131_ellipse_circle',
                        expl='Substitute the parametric equations into the circle: %d cos^2 t + %d(1 - cos^2 t) = %d, so cos^2 t = %s. In the %s quadrant x is %s and y is %s: S = (%s, %s). Twin of 2019 P2 Q4.' % (
                            A * A, B2, R2, fr(c2), qn, 'positive' if sx > 0 else 'negative', 'positive' if sy > 0 else 'negative', Xs, Ys)))
    return out


# ---------------------------------------------------------------- 2020 Nov P1 Q11: two circles, the angle AOB and the lens perimeter
def fig_lens(r1, d, R2, xi):
    R = math.sqrt(R2); yi = math.sqrt(r1 * r1 - xi * xi)
    F = eqframe(-r1 * 1.2, d + R * 1.2, -max(r1, R) * 1.15, max(r1, R) * 1.15, size=380)
    a1 = math.atan2(yi, xi); a2 = math.atan2(yi, xi - d)
    lens = [(r1 * math.cos(-a1 + 2 * a1 * i / 60), r1 * math.sin(-a1 + 2 * a1 * i / 60)) for i in range(61)]
    lens += [(d + R * math.cos(a2 + (2 * math.pi - 2 * a2) * i / 60), R * math.sin(a2 + (2 * math.pi - 2 * a2) * i / 60)) for i in range(61)]
    F.shade(lens)
    F.axes()
    path(F, ring(0, 0, r1)); path(F, ring(d, 0, R))
    F.label(xi, yi, 'A', dx=2, dy=-12, anchor='middle'); F.label(xi, -yi, 'B', dx=2, dy=20, anchor='middle')
    F.label(-r1 * 0.7, r1 * 0.85, 'C1'); F.label(d + R * 0.8, R * 0.95, 'C2')
    return F.svg()


def par(v):
    return fr(v) if Q_(v).q == 1 else '(%s)' % fr(v)


def f_lens():
    out = []
    for r1, d, R2 in [(8, 12, 52), (6, 9, 27), (5, 6, 19), (9, 14, 53), (8, 10, 74)]:
        xi = Q_(r1 * r1 - R2 + d * d, 2 * d); assert 0 < xi < r1 and xi < d
        th = 2 * math.acos(float(xi) / r1)
        ph = 2 * math.acos(float(d - xi) / math.sqrt(R2))
        per = r1 * th + math.sqrt(R2) * ph
        e_ = 2 - int(math.floor(math.log10(th))); assert not bad(th, e_)
        th3 = '%.3g' % th
        assert not bad(per, 1)
        q_ = ('Figure 1 shows the circles C1 and C2. C1 has centre O and radius %d. C2 has equation\n(x - %d)^2 + y^2 = %d\nThe circles meet at the points A and B. The region R, shown shaded, is bounded by both circles.' % (r1, d, R2))
        parts = [('Show that angle AOB = %s radians to 3 significant figures.' % th3,
                  [['M1', 'solves x^2 + y^2 = %d and (x - %d)^2 + y^2 = %d simultaneously' % (r1 * r1, d, R2)],
                   ['A1', 'x = %s' % fr(xi)],
                   ['M1', 'uses trigonometry in triangle OAX: cos(AOX) = %s' % fr(Q_(xi, r1))],
                   ['A1*', 'angle AOB = 2 arccos(%s) = %s, cso' % (fr(Q_(xi, r1)), th3)]]),
                 ('Find the perimeter of the shaded region, giving your answer to one decimal place.',
                  [['M1', 'arc of C1: %d × %s' % (r1, th3)],
                   ['M1', 'finds the angle at the centre of C2: 2 arccos(%s/√%d) = %.3f' % (par(d - xi), R2, ph)],
                   ['M1', 'arc of C2: √%d × %.3f' % (R2, ph)],
                   ['A1', '%.1f' % per]])]
        out.append(item(MEET, 1800, q_, parts=parts, source='2020 Nov P1 Q11', diagram=fig_lens(r1, d, R2, float(xi)), tpl='mk131_lens',
                        expl='Subtracting the equations gives x = %s at A and B. Then cos(AOX) = %s/%d so angle AOB = %s. At the centre of C2, the angle is 2 arccos(%s/√%d) = %.3f. Perimeter = %d(%s) + √%d(%.3f) = %.1f. Use the minor angle at each centre. Twin of 2020 Nov P1 Q11.' % (
                            fr(xi), par(xi), r1, th3, par(d - xi), R2, ph, r1, th3, R2, ph, per)))
    return out


# ---------------------------------------------------------------- 2021 Nov P1 Q7: expanded circle, surd radius, tangent y = mx + k
def f_tangent_k():
    out = []
    for (a, b), r2, m in [((-4, 3), 18, 2), ((2, -5), 12, 1), ((1, 4), 20, 3), ((-3, -1), 27, 2), ((4, -3), 45, 1)]:
        F = a * a + b * b - r2
        kv = solve(expand((x - a) ** 2 + (m * x + k - b) ** 2 - r2).as_poly(x).discriminant(), k)
        c0 = b - m * a
        mult = rt(r2 * (m * m + 1))
        assert all(simplify((v - c0) ** 2 - r2 * (m * m + 1)) == 0 for v in kv) and len(kv) == 2
        kt = '%d ± %s' % (c0, mult)
        q_ = 'The circle C has equation\n%s' % circ_exp(a, b, F)
        parts = [('Find (i) the coordinates of the centre of C, (ii) the exact radius of C, giving your answer as a simplified surd.',
                  [['M1', 'attempts to complete the square in x and y'], ['A1', 'centre (%d, %d)' % (a, b)],
                   ['M1', 'r^2 = %d + %d - (%d)' % (a * a, b * b, F)], ['A1', 'r = %s' % rt(r2)]]),
                 ('The line with equation y = %s + k, where k is a constant, is a tangent to C. Find the possible values of k, giving your answers as simplified surds.' % co(m, 'x'),
                  [['M1', 'substitutes y = %s + k into the equation of C' % co(m, 'x')],
                   ['A1', 'a correct 3TQ in x with k in the coefficients'],
                   ['M1', 'uses b^2 - 4ac = 0'],
                   ['M1', 'solves the quadratic in k'],
                   ['A1', 'k = %s' % kt]])]
        out.append(item(TAN, 1720, q_, parts=parts, source='2021 Nov P1 Q7', tpl='mk131_tangent_k',
                        expl='Completing the square gives %s + %s = %d: centre (%d, %d), r = %s. A tangent meets C once, so the discriminant of the quadratic in x is 0. (Or the distance from the centre to the line equals r.) This gives k = %s. Twin of 2021 Nov P1 Q7.' % (
                            sq(a, 'x'), sq(b, 'y'), r2, a, b, rt(r2), kt)))
    return out


# ---------------------------------------------------------------- 2021 Nov P1 Q13: rational parametric curve lies on a circle
def f_param_circle():
    out = []
    for c, R in [(2, 3), (4, 1), (1, 2), (5, 3), (-2, 4)]:
        p, q, r = c - R, c + R, 2 * R
        X = (p * t ** 2 + q) / (t ** 2 + 1); Y = r * t / (t ** 2 + 1)
        assert simplify((X - c) ** 2 + Y ** 2 - R * R) == 0
        num = ('%d - %s' % (q, co(-p, 't^2'))) if p < 0 else (poly_txt([(p, 't^2'), (q, '')]) if p != 0 else str(q))
        q_ = 'The curve C has parametric equations\nx = (%s)/(t^2 + 1)   y = %dt/(t^2 + 1)   t ∈ ℝ' % (num, r)
        parts = [('Show that all points on C satisfy\n%s + y^2 = %d' % (sq(c, 'x'), R * R),
                  [['M1', 'a full strategy: substitutes into the left side, or eliminates t (e.g. t^2 = (%s)/(%s))' % (poly_txt([(q, ''), (-1, 'x')]), poly_txt([(1, 'x'), (-p, '')]))],
                   ['dM1', 'combines the fractions over (t^2 + 1)^2 and expands'],
                   ['A1*', 'numerator %s(t^2 + 1)^2, so the left side is %d, cso' % ('' if R == 1 else R * R, R * R)]])]
        out.append(item(MEET, 1920, q_, parts=parts, source='2021 Nov P1 Q13', tpl='mk131_param_circle',
                        expl='x - %d = (%s)/(t^2 + 1). Squaring and adding y^2 gives a numerator of %d(t^4 + 2t^2 + 1) = %d(t^2 + 1)^2 over (t^2 + 1)^2, so the sum is %d. Twin of 2021 Nov P1 Q13.' % (
                            c, poly_txt([(p - c, 't^2'), (q - c, '')]), R * R, R * R, R * R)))
    return out


# ---------------------------------------------------------------- 2022 P1 Q3: centre and radius, furthest or nearest point from O
def f_far_point():
    out = []
    for (a, b), r, far in [((4, -7), 9, True), ((-6, 5), 10, True), ((3, 8), 11, False), ((-2, -9), 12, True), ((7, -4), 4, False)]:
        oc2 = a * a + b * b; assert math.isqrt(oc2) ** 2 != oc2
        F = r * r - oc2
        inside = oc2 < r * r
        eq = poly_txt([(1, 'x^2'), (1, 'y^2'), (-2 * a, 'x'), (-2 * b, 'y')]) + ' = %d' % F if F >= 0 else poly_txt([(1, 'x^2'), (1, 'y^2'), (-2 * a, 'x'), (-2 * b, 'y'), (-F, '')]) + ' = 0'
        if far: ans = '√%d + %d' % (oc2, r)
        else: ans = ('%d - √%d' % (r, oc2)) if inside else ('√%d - %d' % (oc2, r))
        word = 'furthest away from' if far else 'nearest to'
        q_ = 'A circle has equation\n%s' % eq
        parts = [('Find (i) the coordinates of the centre of the circle, (ii) the radius of the circle.',
                  [['M1', 'completes the square or uses (-g, -f)'], ['A1', 'centre (%d, %d)' % (a, b)], ['A1', 'radius %d' % r]]),
                 ('Given that P is the point on the circle that is %s the origin O, find the exact length OP.' % word,
                  [['M1', 'finds OC = √%d and %s the radius' % (oc2, 'adds' if far else 'combines it with')],
                   ['A1', 'OP = %s' % ans]])]
        out.append(item(EQN, 1600, q_, parts=parts, source='2022 P1 Q3', tpl='mk131_far_point',
                        expl='Completing the square: centre (%d, %d), radius %d. P lies on the line through O and the centre, so OP = OC %s r: OC = √%d, OP = %s. The origin is %s the circle. Twin of 2022 P1 Q3.' % (
                            a, b, r, '+' if far else ('and r combined'), oc2, ans, 'inside' if inside else 'outside')))
    return out


# ---------------------------------------------------------------- 2023 P1 Q10: circle with k in the centre, a line meets it twice
def f_circle_k_line():
    out = []
    for al, be, F, m, c in [(-3, 2, 3, -1, -2), (1, -2, 9, -1, -1), (1, 2, 5, 1, 1), (-3, -2, 11, 2, 1), (2, 1, 7, 3, 3)]:
        yv = m * x + c
        E = expand(x ** 2 + yv ** 2 + 2 * al * k * x - 2 * be * k * yv + F)
        A, B, C = Poly(E, x).all_coeffs()
        D = expand(B ** 2 - 4 * A * C)
        a2, b2, c2 = Poly(D, k).all_coeffs(); g = gcd_list([a2, b2, c2])
        a2, b2, c2 = a2 / g, b2 / g, c2 / g; assert a2 == 1 and b2 % 2 == 0
        h = -b2 / 2; n = h * h - c2
        crit = pm(h, 1, n)
        lo_t, hi_t = ('%s - %s' % (fr(h), rt(n))) if h != 0 else '-' + rt(n), ('%s + %s' % (fr(h), rt(n))) if h != 0 else rt(n)
        circ = poly_txt([(1, 'x^2'), (1, 'y^2'), (2 * al, 'kx'), (-2 * be, 'ky'), (F, '')]) + ' = 0'
        quadx = poly_txt([(A, 'x^2')]) + ' + (' + str(expand(B)).replace('*', '') + ')x + (' + str(expand(C)).replace('*', '') + ') = 0'
        kq = poly_txt([(1, 'k^2'), (b2, 'k'), (c2, '')]) + ' > 0'
        q_ = 'A circle C has equation\n%s\nwhere k is a constant.' % circ
        parts = [('Find in terms of k, (i) the coordinates of the centre of C, (ii) the radius of C.',
                  [['B1', 'centre (%s, %s)' % (co(-al, 'k'), co(be, 'k'))], ['M1', 'r^2 = %s'.replace('%s', poly_txt([(al * al + be * be, 'k^2'), (-F, '')]))], ['A1ft', 'r = √(%s)' % poly_txt([(al * al + be * be, 'k^2'), (-F, '')])]]),
                 ('The line with equation y = %s intersects C at 2 distinct points. Find the range of possible values of k.' % poly_txt([(m, 'x'), (c, '')]),
                  [['M1', 'substitutes y = %s into the equation of C' % poly_txt([(m, 'x'), (c, '')])],
                   ['A1', quadx.replace('+ (-', '- (').replace('(- ', '(-')],
                   ['dM1', 'uses b^2 - 4ac > 0'],
                   ['A1', kq],
                   ['ddM1', 'finds the critical values k = %s' % crit],
                   ['A1', 'k < %s or k > %s' % (lo_t, hi_t)]])]
        # check: radius real on the whole range
        lo, hi = float(h - math.sqrt(n)), float(h + math.sqrt(n)); rk = math.sqrt(F / (al * al + be * be))
        assert lo < -rk and hi > rk
        out.append(item(MEET, 1935, q_, parts=parts, source='2023 P1 Q10', tpl='mk131_circle_k_line',
                        expl='Completing the square gives centre (%s, %s) and r^2 = %s. Substituting the line gives a quadratic in x; two distinct points means b^2 - 4ac > 0, which simplifies to %s. The critical values are %s, so k < %s or k > %s. Twin of 2023 P1 Q10.' % (
                            co(-al, 'k'), co(be, 'k'), poly_txt([(al * al + be * be, 'k^2'), (-F, '')]), kq, crit, lo_t, hi_t)))
    return out


# ---------------------------------------------------------------- 2024 P2 Q14: two circles intersecting, range of the radius k
def f_two_circles():
    out = []
    for (a, b), r, (p, q) in [((2, -5), 4, (-5, -9)), ((-4, 1), 3, (3, 7)), ((5, 2), 6, (-3, -2)), ((-1, -3), 5, (6, 4)), ((3, 6), 2, (-4, 1))]:
        d2 = (a - p) ** 2 + (b - q) ** 2; assert math.isqrt(d2) ** 2 != d2
        assert math.sqrt(d2) > r
        F = a * a + b * b - r * r
        lo, hi = '%s - %d' % (rt(d2), r), '%s + %d' % (rt(d2), r)
        q_ = 'The circle C1 has equation\n%s' % circ_exp(a, b, F)
        parts = [('Find (i) the coordinates of the centre of C1, (ii) the radius of C1.',
                  [['B1', 'centre (%d, %d)' % (a, b)], ['M1', 'r^2 = %d + %d - (%d)' % (a * a, b * b, F)], ['A1', 'radius %d' % r]]),
                 ('A different circle C2\n• has centre with coordinates (%d, %d)\n• has radius k, where k is a constant\nGiven that C1 and C2 intersect at 2 distinct points, find the range of values of k, writing your answer in set notation.' % (p, q),
                  [['M1', 'finds the distance between the centres: √((%d)^2 + (%d)^2)' % (a - p, b - q)],
                   ['A1ft', '%s' % rt(d2)],
                   ['dM1', 'uses distance - %d < k < distance + %d' % (r, r)],
                   ['A1', 'critical values %s and %s' % (lo, hi)],
                   ['A1', '{k : %s < k < %s}' % (lo, hi)]])]
        out.append(item(MEET, 1780, q_, parts=parts, source='2024 P2 Q14', tpl='mk131_two_circles',
                        expl='C1 has centre (%d, %d) and radius %d. The centres are %s apart. Two circles meet at two points when the difference of the radii is less than the distance and the sum is more: |k - %d| < %s < k + %d, so %s < k < %s. The set notation is its own mark. Twin of 2024 P2 Q14.' % (
                            a, b, r, rt(d2), r, rt(d2), r, lo, hi)))
    return out


# ---------------------------------------------------------------- 2025 P1 Q2: completed-square form, surd radius, is O inside?
def f_origin_inside():
    out = []
    for a, b, N in [(2, -5, 20), (-4, 1, 18), (3, 3, 12), (-1, -6, 45), (5, -2, 28)]:
        oc2 = a * a + b * b
        inside = oc2 < N
        q_ = 'The circle C has equation\n%s + %s = %d' % (sq(a, 'x'), sq(b, 'y'), N)
        parts = [('(i) State the coordinates of the centre of C. (ii) Find the radius of C, writing your answer as a fully simplified surd.',
                  [['B1', '(%d, %d)' % (a, b)], ['M1', 'r = √%d' % N], ['A1', '%s' % rt(N)]]),
                 ('Determine, giving a reason, whether or not the origin lies inside the circle C.',
                  [['M1', 'finds the distance from O to the centre, √%d, and compares it with %s (or compares %d with %d)' % (oc2, rt(N), oc2, N)],
                   ['A1', '√%d %s %s so the origin lies %s C' % (oc2, '<' if inside else '>', rt(N), 'inside' if inside else 'outside')]])]
        out.append(item(EQN, 1600, q_, parts=parts, source='2025 P1 Q2', tpl='mk131_origin_inside',
                        expl='Centre (%d, %d), radius √%d = %s. The origin is √%d from the centre, which is %s than the radius, so it lies %s the circle. Twin of 2025 P1 Q2.' % (
                            a, b, N, rt(N), oc2, 'less' if inside else 'more', 'inside' if inside else 'outside')))
    return out


# ---------------------------------------------------------------- 2026 P2 Q15: expanded circle, line y = mx + k meets it twice, set notation
def f_line_range():
    out = []
    for (a, b), r2, m in [((4, 1), 20, 3), ((-2, -3), 12, 2), ((1, 5), 45, 1), ((-5, 2), 8, 3), ((3, -4), 27, 2)]:
        F = a * a + b * b - r2
        E = expand((x - a) ** 2 + (m * x + k - b) ** 2 - r2)
        A, B, C = Poly(E, x).all_coeffs()
        D = expand(B ** 2 - 4 * A * C)
        kv = sorted(solve(D, k), key=float)
        c0 = b - m * a; mult = rt(r2 * (m * m + 1))
        assert simplify(kv[0] - (c0 - sqrt(r2 * (m * m + 1)))) == 0
        lo, hi = '%d - %s' % (c0, mult), '%d + %s' % (c0, mult)
        q_ = NC_D + '\nThe circle C has equation\n%s' % circ_exp(a, b, F)
        parts = [('Find (i) the coordinates of the centre of C, (ii) the exact radius of C.',
                  [['M1', 'completes the square'], ['A1', 'centre (%d, %d)' % (a, b)], ['A1', 'r = %s' % rt(r2)]]),
                 ('The line l has equation y = %s + k, where k is a constant. Find the range of values of k for which C and l intersect at 2 distinct points. Write the answer in set notation.' % co(m, 'x'),
                  [['M1', 'substitutes y = %s + k into C' % co(m, 'x')],
                   ['A1', 'a correct 3TQ in x'],
                   ['M1', 'uses b^2 - 4ac > 0 to get a quadratic inequality in k'],
                   ['A1', 'critical values k = %d ± %s' % (c0, mult)],
                   ['A1', '{k ∈ ℝ : %s < k < %s}' % (lo, hi)]])]
        out.append(item(MEET, 1760, q_, parts=parts, source='2026 P2 Q15', tpl='mk131_line_range',
                        expl='Centre (%d, %d), r = %s. Substituting y = %s + k gives a quadratic in x; 2 distinct points means b^2 - 4ac > 0. The critical values are where the line is a tangent: k = %d ± %s, and the line cuts C between them. Twin of 2026 P2 Q15.' % (
                            a, b, rt(r2), co(m, 'x'), c0, mult)))
    return out


FAMILIES = [f_tangent, f_ellipse_circle, f_lens, f_tangent_k, f_param_circle, f_far_point, f_circle_k_line, f_two_circles, f_origin_inside, f_line_range]
TPL_RATE = {'mk131_tangent': 1680, 'mk131_ellipse_circle': 1800, 'mk131_lens': 1800, 'mk131_tangent_k': 1720, 'mk131_param_circle': 1920,
            'mk131_far_point': 1600, 'mk131_circle_k_line': 1935, 'mk131_two_circles': 1780, 'mk131_origin_inside': 1600, 'mk131_line_range': 1760}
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
