"""Pure skill drills, first four topics (28 Dec 2026, docs/mock-bank/drills.md).
1.3.0 Straight lines, 1.2.2 Quadratics, 1.2.10 Functions in modelling, 1.7.2 Applications.
A drill is one method and nothing else: 1 to 3 marks, no parts, style "skill", rated 1100 to 1499, so always under B.
They are for easier rounds and the Drills button. Papers, claim laps and the grade bars only take exam style.
Every answer is worked out here, then again a second way before the question is kept (the asserts).
tools/checks/maths-drills.cjs does it a third time from the printed words alone."""
import hashlib
import math
from fractions import Fraction as Fr
from sympy import Poly, Rational, diff, discriminant, lambdify, nsimplify, real_roots, solve, symbols, sqrt
from core import Q, half_up, text_key
from t_mock130 import F_, abc_txt, line_abc, meet, on, pt, tri_area
from fillkit import poly_tight as poly_txt
from t_mock184 import fr, pfr

x = symbols('x', real=True)
SL, QU, MO, AP = '1.3.0 Straight lines', '1.2.2 Quadratics', '1.2.10 Functions in modelling', '1.7.2 Applications'
RATE, KINDS = {}, []


def kind(topic, sub, tpl, rate):
    """one kind of drill. The function under it yields (question, scheme rows, one line of working)"""
    assert 1100 <= rate <= 1459, tpl  # the nudge in ratings.py is up to 40 either way
    RATE[tpl + ':easy'] = rate

    def wrap(f):
        def make():
            out = []
            for q, scheme, expl in f():
                assert 1 <= len(scheme) <= 3, (tpl, q)
                it = Q(topic, sub, 'easy', q, scheme=[list(r) for r in scheme], expl=expl, style='skill')
                it['tpl'] = tpl
                out.append(it)
            assert len(out) >= 8, (tpl, len(out))
            return out
        KINDS.append(make)
        return f
    return wrap


def quad(a, b, c, v='x'): return poly_txt([(a, v + '^2'), (b, v), (c, '')])
def ends(vals): return ' or '.join('x = ' + fr(v) for v in vals)
def surd(n):
    """√n in its simplest form, as text"""
    k = max(d for d in range(1, math.isqrt(n) + 1) if n % (d * d) == 0); r = n // (k * k)
    assert abs(k * math.sqrt(r) - math.sqrt(n)) < 1e-9
    return str(k) if r == 1 else ('' if k == 1 else str(k)) + '√%d' % r
def lin(m, c, v='x'): return poly_txt([(m, v), (c, '')])
def plus(v): return '- %s' % F_(-v) if v < 0 else '+ %s' % F_(v)
def less(v): return '+ %s' % F_(-v) if v < 0 else '- %s' % F_(v)
def bracket(v): return 'x' if v == 0 else '(x %s)' % plus(v)
def money(v): return '£%s' % (int(v) if v == int(v) else half_up(v, 2))


# ================================================================ 1.3.0 Straight lines
PAIRS = [((1, 5), (4, -1)), ((-2, 3), (6, 7)), ((3, 8), (-1, -4)), ((-4, -1), (2, 3)), ((2, 9), (5, 3)), ((-3, 6), (3, 2)), ((0, -5), (4, 7)), ((1, 7), (7, -2)), ((-6, 1), (4, 6))]


@kind(SL, 'Parallel and perpendicular lines', 'dr_line_gradient', 1150)
def _():
    for A, B in PAIRS:
        m = Fr(B[1] - A[1], B[0] - A[0])
        assert A[1] + m * (B[0] - A[0]) == B[1]  # walking along at this gradient from A gets to B
        yield ('The point A has coordinates %s and the point B has coordinates %s.\nFind the gradient of the line through A and B.' % (pt(A), pt(B)),
               [('M1', '(%d - %s)/(%d - %s)' % (B[1], pfr(A[1]), B[0], pfr(A[0]))), ('A1', F_(m))],
               'Change in y over change in x: %d over %d.' % (B[1] - A[1], B[0] - A[0]))


LINES = [(3, 4, -24), (2, -5, -20), (5, 2, -30), (3, -2, 18), (4, 3, 24), (1, -4, 12), (7, 2, -28), (5, -3, -45), (2, 3, -9)]


@kind(SL, 'Intersections and areas', 'dr_line_axes', 1200)
def _():
    for a, b, c in LINES:
        X, Y = Fr(-c, a), Fr(-c, b)
        assert on((a, b, c), (X, 0)) and on((a, b, c), (0, Y))
        yield ('The line l has equation %s\nFind the coordinates of the points where l crosses the coordinate axes.' % abc_txt(a, b, c),
               [('B1', 'y = 0 gives (%s, 0)' % F_(X)), ('B1', 'x = 0 gives (0, %s)' % F_(Y))],
               'On the x-axis y = 0, so %dx = %d. On the y-axis x = 0, so %sy = %d.' % (a, -c, '' if b == 1 else '-' if b == -1 else b, -c))


@kind(SL, 'Intersections and areas', 'dr_line_triangle', 1360)
def _():
    for m, c in [(-2, 8), (3, 12), (Fr(-1, 2), 5), (Fr(3, 4), 6), (-4, 10), (Fr(2, 3), -8), (5, -15), (Fr(-3, 2), 9)]:
        X = -Fr(c) / m
        ar = tri_area((0, 0), (X, 0), (0, c))
        assert ar == abs(Fr(c) ** 2 / (2 * m))  # the area is c^2 / 2m for any line y = mx + c
        yield ('The line l has equation y = %s\nThe line l meets the x-axis at A and the y-axis at B.\nFind the area of triangle OAB, where O is the origin.' % lin(Rational(Fr(m).numerator, Fr(m).denominator), c),
               [('B1', 'A(%s, 0) and B(0, %s)' % (F_(X), F_(c))), ('M1', '(1/2) x %s x %s' % (F_(abs(X)), F_(abs(Fr(c))))), ('A1', F_(ar))],
               'The axes meet at a right angle, so OA and OB are the base and the height.')


@kind(SL, 'Perpendicular bisectors', 'dr_line_midpoint', 1120)
def _():
    for A, B in [((2, 1), (8, 5)), ((-3, 4), (5, 0)), ((1, -2), (7, 6)), ((-4, -3), (2, 5)), ((0, 7), (6, 2)), ((-2, 7), (5, 1)), ((3, -1), (9, 4)), ((-5, 2), (1, -6))]:
        M = (Fr(A[0] + B[0], 2), Fr(A[1] + B[1], 2))
        assert all(M[i] - A[i] == B[i] - M[i] for i in (0, 1))  # as far from A as from B, each way
        yield ('The point A has coordinates %s and the point B has coordinates %s.\nWrite down the coordinates of the midpoint of AB.' % (pt(A), pt(B)),
               [('B1', pt(M))], 'Halfway between the x coordinates, and halfway between the y coordinates.')


@kind(SL, 'Perpendicular bisectors', 'dr_line_end', 1270)
def _():
    for A, M in [((2, -1), (5, 3)), ((-3, 4), (1, 1)), ((6, 2), (2, 5)), ((-1, -4), (3, -1)), ((0, 7), (-2, 3)), ((4, -3), (1, 0)), ((-5, 1), (-1, 4)), ((3, 8), (Fr(5, 2), 5))]:
        B = tuple(2 * M[i] - A[i] for i in (0, 1))
        assert all(Fr(A[i] + B[i]) / 2 == M[i] for i in (0, 1))
        yield ('The point A has coordinates %s.\nThe midpoint of AB is M%s.\nFind the coordinates of B.' % (pt(A), pt(M)),
               [('M1', '(%s + x)/2 = %s and (%s + y)/2 = %s' % (F_(A[0]), F_(M[0]), F_(A[1]), F_(M[1]))), ('A1', pt(B))],
               'The step from A to M is repeated to get from M to B.')


@kind(SL, 'Intersections and areas', 'dr_line_length', 1210)
def _():
    for A, B in [((1, 2), (5, 10)), ((-2, 1), (4, 4)), ((3, -1), (7, 3)), ((0, 5), (6, 3)), ((-1, -2), (5, 6)), ((2, 7), (-4, 1)), ((-3, 0), (2, 5)), ((4, 1), (-3, 2)), ((-5, 4), (1, -8))]:
        dx, dy = B[0] - A[0], B[1] - A[1]; n = dx * dx + dy * dy
        assert abs(math.dist(A, B) ** 2 - n) < 1e-9
        s = surd(n)
        yield ('The point A has coordinates %s and the point B has coordinates %s.\nFind the length of AB, giving your answer in simplest form.' % (pt(A), pt(B)),
               [('M1', 'AB^2 = %s^2 + %s^2' % (pfr(dx), pfr(dy))), ('A1', s)],
               'Pythagoras: √%d%s.' % (n, '' if s == '√%d' % n else ' = ' + s))


@kind(SL, 'Parallel and perpendicular lines', 'dr_line_perp_gradient', 1260)
def _():
    for a, b, c in [(3, 4, -12), (2, -5, 10), (4, -1, 7), (1, 3, -6), (5, 2, 9), (3, -2, 1), (6, 3, -8), (2, 7, 14)]:
        m = Fr(-a, b); p = -1 / m
        assert b * 1 + -a * p == 0  # the directions (b, -a) and (1, p) are at right angles
        yield ('The line l1 has equation %s\nThe line l2 is perpendicular to l1\nFind the gradient of l2' % abc_txt(a, b, c),
               [('M1', 'the gradient of l1 is %s' % F_(m)), ('A1', F_(p))],
               'Make y the subject to read off %s, then turn it upside down and change the sign.' % F_(m))


def slope(m):
    m = Fr(m); s = F_(m)
    return '' if m == 1 else '-' if m == -1 else s if m.denominator == 1 else ('-(%s)' % s[1:] if m < 0 else '(%s)' % s)


def point_line(m, P):
    y_ = 'y' if P[1] == 0 else 'y %s' % less(P[1])
    b = 'x' if P[0] == 0 else 'x %s' % less(P[0])
    return '%s = %s' % (y_, b if m == 1 else slope(m) + ('x' if P[0] == 0 else '(%s)' % b))


def y_line(m, c): return 'y = ' + lin(Rational(Fr(m).numerator, Fr(m).denominator), Rational(Fr(c).numerator, Fr(c).denominator))


@kind(SL, 'Parallel and perpendicular lines', 'dr_line_equation', 1290)
def _():
    for m, P in [(-2, (3, 1)), (4, (-1, 2)), (Fr(1, 2), (6, -1)), (-3, (-2, 5)), (Fr(-2, 3), (3, 4)), (5, (2, -3)), (Fr(3, 4), (-4, 2)), (-1, (5, -2))]:
        c = P[1] - m * P[0]
        assert m * P[0] + c == P[1] and m * (P[0] + 1) + c == P[1] + m
        yield ('The line l has gradient %s and passes through the point %s.\nFind an equation for l, giving your answer in the form y = mx + c' % (F_(m), pt(P)),
               [('M1', point_line(m, P)), ('A1', y_line(m, c))], 'Put the point and the gradient into y - y1 = m(x - x1), then multiply out.')


@kind(SL, 'Parallel and perpendicular lines', 'dr_line_parallel', 1330)
def _():
    for a, b, c, P in [(2, -1, 5, (3, 1)), (3, 1, -4, (1, -2)), (1, 2, -6, (4, 3)), (4, -2, 1, (-1, 5)), (3, 4, -8, (4, -1)), (5, 1, 2, (-2, 3)), (1, -3, 6, (6, 1)), (6, 2, -7, (2, 0))]:
        m = Fr(-a, b); k = P[1] - m * P[0]; n = a * P[0] + b * P[1]
        assert Fr(n, b) == k  # the same line as ax + by = n
        yield ('The line l1 has equation %s\nThe line l2 is parallel to l1 and passes through the point %s.\nFind an equation for l2, giving your answer in the form y = mx + c' % (abc_txt(a, b, c), pt(P)),
               [('B1', 'the gradient of l2 is %s' % F_(m)), ('M1', point_line(m, P)), ('A1', y_line(m, k))], 'Parallel lines have the same gradient, so only the constant changes.')


@kind(SL, 'Parallel and perpendicular lines', 'dr_line_perp', 1430)
def _():
    for m, c, P in [(2, 3, (4, 1)), (-3, 5, (6, 2)), (Fr(1, 2), -1, (1, 4)), (Fr(-2, 3), 4, (2, 5)), (4, -7, (8, -3)), (Fr(3, 2), 2, (-3, 1)), (-1, 6, (2, 7)), (Fr(-1, 4), 3, (-1, -2))]:
        p = -1 / Fr(m); k = P[1] - p * P[0]
        a, b, _c = line_abc(P, m=p)
        assert on((a, b, _c), P) and Fr(-a, b) * m == -1 and Fr(-_c, b) == k
        yield ('The line l1 has equation %s\nThe line l2 is perpendicular to l1 and passes through the point %s.\nFind an equation for l2, giving your answer in the form y = mx + c' % (y_line(m, c), pt(P)),
               [('B1', 'the gradient of l2 is %s' % F_(p)), ('M1', point_line(p, P)), ('A1', y_line(p, k))], 'The two gradients multiply to -1.')


@kind(SL, 'Linear models', 'dr_line_model', 1230)
def _():
    for q, a, b in [
        ('The cost, £C, of hiring a van for a day and driving it d miles is modelled by\nC = 0.3d + 45', 'the cost in £ for each mile driven is 0.3 (30p a mile)', 'the cost in £ of hiring the van before any miles are driven is 45'),
        ('The volume of water, V litres, in a tank t minutes after a tap is opened is modelled by\nV = 600 - 15t', 'the volume falls by 15 litres each minute', 'there are 600 litres in the tank when the tap is opened'),
        ('The length, L cm, of a spring holding a mass of m kg is modelled by\nL = 4m + 18', 'the spring gets 4 cm longer for each extra kg', 'the spring is 18 cm long with no mass on it'),
        ('The height, h cm, of a candle t hours after it is lit is modelled by\nh = 24 - 1.5t', 'the height falls by 1.5 cm each hour', 'the candle is 24 cm tall when it is lit'),
        ('The value, £V, of a car n years after it was bought is modelled by\nV = 18000 - 1600n', 'the value falls by £1600 each year', 'the car was worth £18000 when it was bought'),
        ('The number of members, N, of a gym t months after it opens is modelled by\nN = 25t + 140', 'the gym gains 25 members each month', 'the gym had 140 members when it opened'),
        ('The temperature, T °C, of an oven t minutes after it is switched on is modelled by\nT = 12t + 20', 'the temperature rises by 12 °C each minute', 'the oven was at 20 °C when it was switched on'),
        ('The charge, £P, for an electrician who works for h hours is modelled by\nP = 38h + 55', 'each hour of work costs £38', 'there is a fixed charge of £55 before any work is done')]:
        rhs = q.rsplit('= ', 1)[1].split(' '); v = next(ch for ch in q.rsplit('= ', 1)[1] if ch.isalpha())
        g, k = (rhs[0], rhs[2]) if v in rhs[0] else (rhs[2], rhs[0]); g = g.replace(v, '')
        assert g in a and k in b, (g, k, a, b)
        yield (q + '\nInterpret, in context, the values %s and %s in this model.' % (g, k), [('B1', a), ('B1', b)],
               'The number multiplying the letter is the change for each one more of it. The other number is the value at 0.')


# ================================================================ 1.2.2 Quadratics
@kind(QU, 'Solving quadratics', 'dr_quad_factor', 1200)
def _():
    for p, q_, r, s in [(2, -1, 1, -3), (3, 1, 1, -2), (2, 3, 1, 4), (5, -2, 1, 1), (2, -5, 1, 2), (3, -2, 2, 1), (4, 1, 1, -3), (3, 4, 1, -5), (2, 1, 2, -7)]:
        a, b, c = p * r, p * s + q_ * r, q_ * s
        R = sorted([Rational(-q_, p), Rational(-s, r)])
        assert R == sorted(solve(a * x ** 2 + b * x + c, x))
        yield ('Solve\n%s = 0' % quad(a, b, c), [('M1', '(%s)(%s) = 0' % (lin(p, q_), lin(r, s))), ('A1', ends(R))], 'Factorise, then each bracket can be 0.')


@kind(QU, 'Solving quadratics', 'dr_quad_formula', 1350)
def _():
    for h, n in [(3, 7), (-2, 3), (1, 5), (-4, 11), (5, 2), (-1, 12), (2, 18), (-3, 20), (4, 13)]:
        b, c = -2 * h, h * h - n; s = surd(n)
        f = lambda v: v * v + b * v + c
        assert abs(f(h + math.sqrt(n))) < 1e-9 and abs(f(h - math.sqrt(n))) < 1e-9
        yield ('Solve\n%s = 0\ngiving your answers as simplified surds.' % quad(1, b, c), [('M1', 'x = (%d ± √(%s - 4 x 1 x %s))/2' % (-b, '%d^2' % b if b > 0 else b * b, pfr(c))), ('A1', 'x = %d ± %s' % (h, s))],
               'The quadratic formula, or completing the square: (x %s)^2 = %d.' % (less(h), n))


@kind(QU, 'Completing the square', 'dr_quad_square', 1250)
def _():
    for b, c in [(6, 2), (-4, 9), (10, 30), (-8, 5), (2, -7), (-12, 40), (3, 1), (-5, 8), (14, 45)]:
        h = Fr(b, 2); k = c - h * h
        assert all((v + h) ** 2 + k == v * v + b * v + c for v in (0, 1, 7))
        yield ('Write %s in the form (x + a)^2 + b, where a and b are constants.' % quad(1, b, c), [('M1', '(x %s)^2 ...' % plus(h)), ('A1', '(x %s)^2 %s' % (plus(h), plus(k)))],
               'Half of %d is %s. Squaring that bracket adds %s, so take it off again.' % (b, F_(h), F_(h * h)))


@kind(QU, 'Completing the square', 'dr_quad_square_a', 1430)
def _():
    for a, h, k in [(2, -3, 5), (3, 2, -7), (2, 1, 9), (4, -1, 3), (5, 2, -11), (3, -4, 2), (2, 5, -20), (-1, 3, 10), (-2, -2, 15)]:
        b, c = 2 * a * h, a * h * h + k
        assert all(a * (v + h) ** 2 + k == a * v * v + b * v + c for v in (0, 2, -5))
        yield ('Write %s in the form a(x + b)^2 + c, where a, b and c are integers.' % quad(a, b, c),
               [('B1', 'a = %d' % a), ('M1', '%s(x %s)^2 ...' % (slope(a), plus(h))), ('A1', '%s(x %s)^2 %s' % (slope(a), plus(h), plus(k)))],
               'Take %d out of the first two terms: %s(%s), then complete the square inside.' % (a, slope(a), quad(1, 2 * h, 0)))


@kind(QU, 'Completing the square', 'dr_quad_turning', 1190)
def _():
    for a, h, k in [(1, -3, 5), (1, 4, -2), (2, -1, 7), (-1, -2, 9), (3, 5, 1), (-2, 3, 4), (1, -6, -8), (-1, 1, 12)]:
        f = lambda v: a * (v + h) ** 2 + k
        assert (f(-h + 1) - f(-h)) * a > 0 and f(-h + 1) == f(-h - 1) and f(-h) == k
        body = '%s(x %s)^2' % ('' if a == 1 else abs(a) if abs(a) != 1 else '', plus(h))
        eq = body + ' ' + plus(k) if a > 0 else '%d - %s' % (k, body)
        yield ('The curve C has equation y = %s\nWrite down the coordinates of the %s point on C.' % (eq, 'minimum' if a > 0 else 'maximum'), [('B1', '(%d, %d)' % (-h, k))],
               'The squared bracket is never negative, and it is 0 when x = %d.' % -h)


@kind(QU, 'The discriminant', 'dr_quad_disc', 1270)
def _():
    for a, b, c in [(2, -5, 1), (1, 4, 7), (4, -12, 9), (3, 2, -4), (2, 3, 5), (1, -10, 25), (5, -1, -2), (3, -4, 2), (9, 6, 1)]:
        d = b * b - 4 * a * c; n = len(real_roots(Poly(a * x ** 2 + b * x + c, x), multiple=False))
        assert d == discriminant(a * x ** 2 + b * x + c, x) and n == (2 if d > 0 else 1 if d == 0 else 0)
        yield ('Find the value of the discriminant of %s and state the number of distinct real roots of the equation %s = 0' % (quad(a, b, c), quad(a, b, c)),
               [('M1', '%s^2 - 4 x %d x %s' % (pfr(b), a, pfr(c))), ('A1', str(d)), ('B1ft', {2: '2 distinct real roots', 1: '1 real root (repeated)', 0: 'no real roots'}[n])],
               'b^2 - 4ac is %s.' % ('positive' if d > 0 else 'zero' if d == 0 else 'negative'))


@kind(QU, 'The discriminant', 'dr_quad_equal', 1420)
def _():
    k = symbols('k', real=True)
    for a, b, c, txt in [(1, k, 9, 'x^2 + kx + 9'), (4, k, 25, '4x^2 + kx + 25'), (1, 6, k, 'x^2 + 6x + k'), (k, -8, 2, 'kx^2 - 8x + 2'), (2, k, 8, '2x^2 + kx + 8'), (3, 12, k, '3x^2 + 12x + k'), (k, 10, 5, 'kx^2 + 10x + 5'), (9, k, 1, '9x^2 + kx + 1')]:
        R = sorted(solve(b ** 2 - 4 * a * c, k)); two = len(R) == 2
        for r in R: assert len(real_roots(Poly((a * x ** 2 + b * x + c).subs(k, r), x), multiple=False)) == 1
        sq = 'k^2' if b == k else '%s^2' % pfr(b)
        yield ('The equation %s = 0, where k is a constant%s, has equal roots.\nFind the %s of k.' % (txt, ' and k ≠ 0' if a == k else '', 'possible values' if two else 'value'),
               [('M1', '%s - 4 x %s x %s = 0' % (sq, a, c)), ('A1', 'k = ±%s' % R[1] if two else 'k = %s' % fr(R[0]))], 'Equal roots means b^2 - 4ac = 0.')


@kind(QU, 'Hidden quadratics', 'dr_quad_hidden', 1450)
def _():
    for p, q_ in [(4, 9), (1, 16), (4, 25), (1, 9), (9, 16), (4, 1), (25, 36), (16, 4)]:
        p, q_ = sorted((p, q_)); f = x ** 4 - (p + q_) * x ** 2 + p * q_; R = sorted(solve(f, x)); r, s = int(math.isqrt(p)), int(math.isqrt(q_))
        assert R == sorted([-r, r, -s, s])
        yield ('Solve\n%s = 0' % poly_txt([(1, 'x^4'), (-(p + q_), 'x^2'), (p * q_, '')]), [('M1', '(x^2 - %d)(x^2 - %d) = 0' % (p, q_)), ('A1', 'x^2 = %d or x^2 = %d' % (p, q_)), ('A1', 'x = ±%d or x = ±%d' % (r, s))],
               'It is a quadratic in x^2. Each value of x^2 gives two values of x.')


@kind(QU, 'Modelling with quadratics', 'dr_quad_time', 1340)
def _():
    for u, H in [(20, 15), (25, 20), (30, 40), (35, 50), (15, 10), (40, 60), (25, 30), (45, 70), (30, 25)]:
        R = sorted(solve(5 * x ** 2 - u * x + H, x)); assert all(r.is_integer for r in R) and all(u * r - 5 * r * r == H for r in R)
        yield ('The height, h metres, of a ball t seconds after it is hit from the ground is modelled by h = %dt - 5t^2\nFind the times at which the ball is %d metres above the ground.' % (u, H),
               [('M1', '5t^2 - %dt + %d = 0' % (u, H)), ('A1', 't = %d and t = %d' % tuple(R))], 'Divide by 5 and factorise. The ball passes that height going up and coming down.')


# ================================================================ 1.2.10 Functions in modelling
@kind(MO, 'Linear models', 'dr_model_zero', 1160)
def _():
    for q, c, m, v, want, u in [
        ('The volume of water, V litres, in a bath t minutes after the plug is pulled out is modelled by V = %d - %dt', 180, 15, 't', 'the time taken for the bath to empty', 'minutes'),
        ('The height, h cm, of a candle t hours after it is lit is modelled by h = %d - %dt', 21, 3, 't', 'the time taken for the candle to burn out', 'hours'),
        ('The charge, P%%, of a laptop t hours after it is unplugged is modelled by P = %d - %dt', 96, 12, 't', 'the time taken for the laptop to run out of charge', 'hours'),
        ('The amount of fuel, F litres, left in a car after it has been driven n laps is modelled by F = %d - %dn', 54, 4, 'n', 'the number of laps at which the fuel runs out', 'laps'),
        ('The debt, £D, left on a loan after n monthly payments is modelled by D = %d - %dn', 2400, 150, 'n', 'the number of payments needed to clear the loan', 'payments'),
        ('The mass, M grams, of a block of ice t minutes after it is taken out of a freezer is modelled by M = %d - %dt', 350, 14, 't', 'the time taken for the ice to melt completely', 'minutes'),
        ('The depth, d metres, of a pond t weeks after a drought begins is modelled by d = %s - %st', '1.8', '0.12', 't', 'the time taken for the pond to dry up', 'weeks'),
        ('The number of tickets, N, left t minutes after a sale opens is modelled by N = %d - %dt', 900, 36, 't', 'the time taken for the tickets to sell out', 'minutes')]:
        T = Fr(str(c)) / Fr(str(m)); assert Fr(str(c)) - Fr(str(m)) * T == 0
        a = half_up(T, 1) if T.denominator == 2 else str(T); assert Fr(a) == T
        yield (q % (c, m) + '\nFind, according to the model, %s.' % want, [('M1', '%s - %s%s = 0' % (c, m, v)), ('A1', '%s %s' % (a, u))], 'It has run out when the model gives 0.')


@kind(MO, 'Linear models', 'dr_model_two_points', 1350)
def _():
    for q, v, y, a, b, n1, n2 in [
        ('The cost, £C, of printing n posters is modelled by C = an + b, where a and b are constants.', 'n', 'C', 4, 25, 5, 20),
        ('The cost, £C, of a taxi journey of n miles is modelled by C = an + b, where a and b are constants.', 'n', 'C', 2, 3, 4, 11),
        ('The number of bacteria, N thousand, in a dish after t hours is modelled by N = at + b, where a and b are constants.', 't', 'N', 6, 14, 3, 8),
        ('The length, L cm, of a spring holding a mass of m kg is modelled by L = am + b, where a and b are constants.', 'm', 'L', 5, 12, 2, 6),
        ('The temperature, T °C, of a room t minutes after a heater is switched on is modelled by T = at + b, where a and b are constants.', 't', 'T', Fr(1, 2), 13, 4, 14),
        ('The volume, V litres, of oil in a tank t minutes after a valve is opened is modelled by V = at + b, where a and b are constants.', 't', 'V', -8, 200, 5, 15),
        ('The height, h cm, of a plant t weeks after it is planted is modelled by h = at + b, where a and b are constants.', 't', 'h', 3, 7, 2, 9),
        ('The value, £V, of a phone t months after it is bought is modelled by V = at + b, where a and b are constants.', 't', 'V', -18, 640, 5, 20)]:
        y1, y2 = a * n1 + b, a * n2 + b
        A, B = symbols('A B'); s = solve([A * n1 + B - Rational(Fr(y1).numerator, Fr(y1).denominator), A * n2 + B - Rational(Fr(y2).numerator, Fr(y2).denominator)], [A, B])
        assert Fr(str(s[A])) == a and Fr(str(s[B])) == b
        yield (q + '\nGiven that %s = %s when %s = %d and %s = %s when %s = %d, find the value of a and the value of b.' % (y, y1, v, n1, y, y2, v, n2),
               [('M1', '%s = %da + b and %s = %da + b' % (y1, n1, y2, n2)), ('A1', 'a = %s' % F_(a)), ('A1', 'b = %d' % b)], 'Take one equation from the other to lose b: %s = %da.' % (y2 - y1, n2 - n1))


@kind(MO, 'Inverse proportion models', 'dr_model_inverse', 1260)
def _():
    for a, b, q, y, v, v1, y1 in [
        ('time', 'speed', 'The time, T hours, taken for a journey is inversely proportional to the average speed, v km per hour.', 'T', 'v', 60, 4),
        ('', '', 'The pressure, P kPa, of a gas is inversely proportional to its volume, V cm^3.', 'P', 'V', 40, 150),
        ('', '', 'The number of days, D, needed to paint a ship is inversely proportional to the number of painters, n.', 'D', 'n', 8, 15),
        ('', '', 'The current, I amps, in a circuit is inversely proportional to the resistance, R ohms.', 'I', 'R', 12, 3),
        ('', '', 'The frequency, f hertz, of a string is inversely proportional to its length, x cm.', 'f', 'x', 50, 420),
        ('', '', 'The width, w metres, of a plot of land is inversely proportional to its length, x metres.', 'w', 'x', 25, 18),
        ('', '', 'The demand, Q thousand, for a product is inversely proportional to its price, £p.', 'Q', 'p', 5, 32),
        ('', '', 'The intensity, I units, of a sound is inversely proportional to the distance, d metres, from the speaker.', 'I', 'd', 4, 70)]:
        k = v1 * y1; assert Fr(k, v1) == y1 and Fr(k, 2 * v1) == Fr(y1, 2)
        yield (q + '\nWhen %s = %d, %s = %d\nFind an equation linking %s and %s.' % (v, v1, y, y1, y, v), [('M1', '%s = k/%s with k = %d x %d' % (y, v, v1, y1)), ('A1', '%s = %d/%s' % (y, k, v))],
               'Inversely proportional means the two multiply to the same number every time, here %d.' % k)


@kind(MO, 'Modelling with quadratics', 'dr_model_start', 1120)
def _():
    for q, c in [
        ('The height, H metres, of a stone above the sea t seconds after it is thrown from a cliff is modelled by H = 45 + 12t - 5t^2\nWrite down the height of the cliff above the sea.', '45 metres'),
        ('The height, h metres, of a basketball above the ground t seconds after it leaves a player\'s hand is modelled by h = 2.1 + 9t - 4.9t^2\nWrite down the height at which the ball leaves the player\'s hand.', '2.1 metres'),
        ('The height, H metres, of a diver above the water t seconds after leaving a board is modelled by H = 10 + 3t - 5t^2\nWrite down the height of the board above the water.', '10 metres'),
        ('The daily profit, £P, of a cafe that sells n cakes is modelled by P = 8n - 0.02n^2 - 140\nWrite down the amount of money the cafe loses on a day when it sells no cakes.', '£140'),
        ('The population, N, of birds on an island t years after a survey is modelled by N = 320 + 16t - t^2\nWrite down the number of birds at the time of the survey.', '320'),
        ('The height, h metres, of a rocket above the ground t seconds after it is launched from a platform is modelled by h = 1.5 + 28t - 5t^2\nWrite down the height of the platform above the ground.', '1.5 metres'),
        ('The depth, D metres, of water in a harbour t hours after midnight is modelled by D = 7 + 2.4t - 0.2t^2\nWrite down the depth of the water at midnight.', '7 metres'),
        ('The temperature, T °C, inside a greenhouse t hours after 6 am is modelled by T = 11 + 4.5t - 0.3t^2\nWrite down the temperature at 6 am.', '11 °C')]:
        rhs = q.split('\n')[0].split('= ')[1]; v = 'n' if 'n^2' in rhs else 't'
        val = eval(rhs.replace('^', '**').replace(v + '**2', '*0').replace(v, '*0').replace('- *0', '- 0'))
        assert abs(abs(val) - float(c.replace('£', '').split(' ')[0])) < 1e-9, (rhs, val, c)
        yield (q, [('B1', c)], 'Put %s = 0. Only the constant is left.' % v)


@kind(MO, 'Modelling with quadratics', 'dr_model_max', 1240)
def _():
    for q, y, v, K, a, h, u, w in [
        ('The height, H metres, of a drone t minutes after it takes off is modelled by H = %s', 'greatest height', 't', 50, 2, 5, 'metres', 'minutes'),
        ('The height, h metres, of a ball t seconds after it is kicked is modelled by h = %s', 'greatest height', 't', 20, 5, 2, 'metres', 'seconds'),
        ('The profit, £P thousand, a company makes when it spends £x thousand on adverts is modelled by P = %s', 'greatest profit', 'x', 75, 3, 4, 'thousand pounds', 'thousand pounds'),
        ('The temperature, T °C, in a city t hours after midday is modelled by T = %s', 'greatest temperature', 't', 26, Fr(1, 2), 3, '°C', 'hours'),
        ('The number of people, N, in a shop t hours after it opens is modelled by N = %s', 'greatest number of people', 't', 240, 4, 7, 'people', 'hours'),
        ('The height, H metres, of an arch at a horizontal distance x metres from one end is modelled by H = %s', 'greatest height', 'x', 18, Fr(1, 2), 6, 'metres', 'metres'),
        ('The speed, v metres per second, of a runner t seconds after a race starts is modelled by v = %s', 'greatest speed', 't', 9, Fr(1, 4), 6, 'metres per second', 'seconds'),
        ('The height, H metres, of a firework t seconds after it is lit is modelled by H = %s', 'greatest height', 't', 80, 5, 4, 'metres', 'seconds')]:
        f = lambda z: K - a * (z - h) ** 2
        assert f(h) == K and f(h - 1) < K and f(h + 1) < K
        A = '' if a == 1 else str(float(a)) if Fr(a).denominator > 1 else str(a)
        yield (q % ('%d - %s(%s - %d)^2' % (K, A, v, h)) + '\nWrite down, according to the model, the %s and the value of %s when it happens.' % (y, v), [('B1', '£%d thousand' % K if u == 'thousand pounds' else '%d%s' % (K, '' if u == 'people' else ' ' + u)), ('B1', '%s = %d' % (v, h))],
               'Something squared is taken off %d, so the most it can be is %d, when the bracket is 0.' % (K, K))


@kind(MO, 'Finding model parameters', 'dr_model_constant', 1300)
def _():
    for q, y, v, p, k, a, b in [
        ('The distance, d metres, a car needs to stop from a speed of v miles per hour is modelled by d = kv^2, where k is a constant.', 'd', 'v', 2, Fr(1, 50), 30, 50),
        ('The mass, M grams, of a metal sphere of radius r cm is modelled by M = kr^3, where k is a constant.', 'M', 'r', 3, 35, 2, 3),
        ('The distance, s metres, a stone falls in t seconds is modelled by s = kt^2, where k is a constant.', 's', 't', 2, 5, 3, 4),
        ('The power, P kilowatts, of a wind turbine in a wind of v metres per second is modelled by P = kv^3, where k is a constant.', 'P', 'v', 3, Fr(1, 4), 4, 10),
        ('The time, T seconds, of one swing of a pendulum of length L metres is modelled by T = k√(L), where k is a constant.', 'T', 'L', Fr(1, 2), 2, 4, 9),
        ('The cost, £C, of a circular rug of radius r metres is modelled by C = kr^2, where k is a constant.', 'C', 'r', 2, 45, 2, 3),
        ('The energy, E joules, stored in a spring stretched by x cm is modelled by E = kx^2, where k is a constant.', 'E', 'x', 2, Fr(3, 10), 10, 20),
        ('The speed, v metres per second, of water from a tap at a depth of h metres is modelled by v = k√(h), where k is a constant.', 'v', 'h', Fr(1, 2), Fr(9, 2), 4, 16)]:
        g = lambda z: math.isqrt(z) if p == Fr(1, 2) else z ** p
        y1, y2 = k * g(a), k * g(b); assert Fr(y1) / g(a) == k and Fr(y2) / y1 == Fr(g(b), g(a)) and Fr(y1).denominator == 1 and Fr(y2).denominator == 1
        ks = str(k) if Fr(k).denominator == 1 else ('%g' % float(k))
        w = lambda z: '√%d' % z if p == Fr(1, 2) else '%d^%s' % (z, p)
        yield (q + '\nWhen %s = %d, %s = %s\nFind the value of k and the value of %s when %s = %d' % (v, a, y, y1, y, v, b), [('M1', '%s = k x %s' % (y1, w(a))), ('A1', 'k = %s' % ks), ('A1', '%s = %s x %s = %s' % (y, ks, w(b), y2))],
               'Use the pair of values you are given to find k first.')


@kind(MO, 'Quadratic models', 'dr_model_arch', 1380)
def _():
    for q, L, H, y in [
        ('A bridge has an arch that starts at ground level and is 20 metres wide.\nThe height of the arch, H metres, at a distance x metres from one end is modelled by H = kx(20 - x), where k is a constant.\nThe greatest height of the arch is 5 metres.', 20, 5, 'H'),
        ('A ball is kicked from the ground and lands 40 metres away.\nIts height, H metres, when it has travelled x metres horizontally is modelled by H = kx(40 - x), where k is a constant.\nThe greatest height of the ball is 10 metres.', 40, 10, 'H'),
        ('A tunnel is 12 metres wide.\nIts height, h metres, at a distance x metres from one side is modelled by h = kx(12 - x), where k is a constant.\nThe tunnel is 9 metres high at its highest point.', 12, 9, 'h'),
        ('A jet of water leaves the ground and lands 8 metres away.\nIts height, h metres, at a horizontal distance x metres from where it starts is modelled by h = kx(8 - x), where k is a constant.\nThe greatest height of the jet is 4 metres.', 8, 4, 'h'),
        ('A dolphin leaves the water and goes back in 6 metres further on.\nIts height, h metres, above the water at a horizontal distance x metres from where it left is modelled by h = kx(6 - x), where k is a constant.\nThe greatest height it reaches is 3 metres.', 6, 3, 'h'),
        ('A golf ball is hit from level ground and lands 100 metres away.\nIts height, H metres, when it has travelled x metres horizontally is modelled by H = kx(100 - x), where k is a constant.\nThe greatest height of the ball is 25 metres.', 100, 25, 'H'),
        ('A curved roof is 16 metres wide.\nIts height, y metres, above the top of the walls at a distance x metres from one wall is modelled by y = kx(16 - x), where k is a constant.\nThe highest point of the roof is 4 metres above the top of the walls.', 16, 4, 'y'),
        ('A skateboard ramp is 10 metres long.\nIts height, h metres, at a distance x metres from the start is modelled by h = kx(10 - x), where k is a constant.\nThe greatest height of the ramp is 2 metres.', 10, 2, 'h')]:
        assert 'kx(%d - x)' % L in q and '%d metres' % H in q
        m = L // 2; k = Fr(H, m * (L - m)); assert max(k * z * (L - z) for z in range(L + 1)) == H
        ks = '%g' % float(k) if float('%g' % float(k)) == float(k) and len('%g' % float(k)) < 7 else F_(k)
        yield (q + '\nFind the value of k.', [('M1', 'the greatest value is at x = %d, so %d = k x %d x %d' % (m, H, m, L - m)), ('A1', 'k = %s' % F_(k) + (' or %s' % ks if ks != F_(k) and Fr(ks) == k else ''))],
               'The curve is symmetrical, so its highest point is halfway between x = 0 and x = %d.' % L)


@kind(MO, 'Comparing models', 'dr_model_error', 1310)
def _():
    for q, y, v, m, c, t, real in [
        ('The number of members, N, of a club t months after it opens is modelled by N = %s', 'N', 't', 15, 120, 6, 225),
        ('The height, h cm, of a plant t weeks after it is planted is modelled by h = %s', 'h', 't', 4, 6, 9, 48),
        ('The population, P thousand, of a town t years after 2015 is modelled by P = %s', 'P', 't', 2, 63, 8, 85),
        ('The cost, £C, of running a stall for t hours is modelled by C = %s', 'C', 't', 12, 34, 5, 100),
        ('The temperature, T °C, of an engine t minutes after it starts is modelled by T = %s', 'T', 't', 7, 18, 6, 66),
        ('The mass, M kg, of a calf t weeks after it is born is modelled by M = %s', 'M', 't', 5, 38, 10, 95),
        ('The number of visitors, N, to a website t days after it goes live is modelled by N = %s', 'N', 't', 85, 210, 12, 1250),
        ('The volume, V litres, of water in a tank t minutes after a tap is opened is modelled by V = %s', 'V', 't', 9, 25, 15, 172)]:
        w = m * t + c; e = Fr(100 * (real - w), real); s = half_up(e, 1)
        assert abs(e * 10 % 1 - Fr(1, 2)) > Fr(1, 50) and abs((1 - w / real) * 100 - float(s)) <= 0.05 and w < real
        yield (q % lin(m, c, v) + '\nWhen %s = %d, the actual value of %s is %d\nFind the percentage error in the value given by the model, giving your answer to one decimal place.' % (v, t, y, real),
               [('M1', 'the model gives %d, so (%d - %d)/%d x 100' % (w, real, w, real)), ('A1', s + '%')], 'The error is %d. Divide by the actual value, not the model\'s.' % (real - w))


@kind(MO, 'Optimisation in context', 'dr_model_area', 1400)
def _():
    for q, P, sides, d in [
        ('A farmer uses 60 metres of fencing to make three sides of a rectangular pen. The fourth side is a wall.\nThe two sides that touch the wall are each x metres long.\nFind an expression for the area of the pen, A square metres, in terms of x.', 60, 2, 1),
        ('A rectangle has a perimeter of 36 cm and one side of length x cm.\nFind an expression for the area of the rectangle, A square centimetres, in terms of x.', 36, 2, 2),
        ('A gardener uses 28 metres of edging for three sides of a rectangular flower bed. The fourth side is a path.\nThe two sides that touch the path are each x metres long.\nFind an expression for the area of the flower bed, A square metres, in terms of x.', 28, 2, 1),
        ('A photograph frame is made from 100 cm of wood bent into a rectangle. One side has length x cm.\nFind an expression for the area inside the frame, A square centimetres, in terms of x.', 100, 2, 2),
        ('A rope 80 metres long marks three sides of a rectangular swimming area. The fourth side is a beach.\nThe two sides that touch the beach are each x metres long.\nFind an expression for the swimming area, A square metres, in terms of x.', 80, 2, 1),
        ('A rectangle has a perimeter of 54 metres and one side of length x metres.\nFind an expression for the area of the rectangle, A square metres, in terms of x.', 54, 2, 2),
        ('A running track surrounds a rectangular field. The perimeter of the field is 320 metres and one side has length x metres.\nFind an expression for the area of the field, A square metres, in terms of x.', 320, 2, 2),
        ('A fence 45 metres long makes three sides of a rectangular play area. The fourth side is a school building.\nThe two sides that touch the building are each x metres long.\nFind an expression for the play area, A square metres, in terms of x.', 45, 2, 1)]:
        assert ' %d ' % P in q
        other = 'P'
        if d == 1: other, area = '%d - 2x' % P, '%dx - 2x^2' % P; g = lambda z: z * (P - 2 * z)
        else: other, area = '%d - x' % (P // 2), '%dx - x^2' % (P // 2); g = lambda z: z * (P // 2 - z); assert P % 2 == 0
        for z in (1, 5, 7): assert (2 * z + (g(z) / z) * (1 if d == 1 else 2)) == P  # the sides add up to the length given
        yield (q, [('M1', 'the other side is %s' % other), ('A1', 'A = x(%s) or %s' % (other, area))], 'Use the total length to write the other side in terms of x, then multiply.')


# ================================================================ 1.7.2 Applications
def ptxt(cs):
    """coefficients, highest power first"""
    n = len(cs) - 1
    return poly_txt([(c, 'x^%d' % (n - i) if n - i > 1 else 'x' if n - i == 1 else '') for i, c in enumerate(cs)])
def pval(cs, v):
    t = 0
    for c in cs: t = t * v + c
    return t
def pdiff(cs): n = len(cs) - 1; return [c * (n - i) for i, c in enumerate(cs[:-1])]
def steep(cs, v):
    """the gradient found from the curve itself, by a small step either side"""
    h = 1e-5; return (pval(cs, v + h) - pval(cs, v - h)) / (2 * h)
def sub(cs, v):
    """the polynomial with the number put in, as it is written down"""
    n = len(cs) - 1; out = ''
    for i, c in enumerate(cs):
        if c == 0: continue
        p = n - i; b = '' if p == 0 else pfr(v) + ('^%d' % p if p > 1 else '')
        t = b if abs(c) == 1 and p else ('%d x %s' % (abs(c), b) if p else str(abs(c)))
        out += (('-' if c < 0 else '') + t) if not out else (' - ' if c < 0 else ' + ') + t
    return out


@kind(AP, 'Tangents and normals', 'dr_diff_gradient', 1230)
def _():
    for cs, a in [([1, 0, -4, 1], 2), ([2, -5, 3], 3), ([1, -3, 0, 7], -1), ([2, 0, -9, 4], 1), ([-1, 6, 2], 4), ([1, 2, -5, 0], -2), ([3, -7, 1], 2), ([1, 0, 0, -8, 3], 1)]:
        d = pdiff(cs); g = pval(d, a); assert abs(steep(cs, a) - g) < 1e-4
        yield ('The curve C has equation y = %s\nFind the gradient of C at the point where x = %d' % (ptxt(cs), a), [('M1', 'dy/dx = %s' % ptxt(d)), ('A1', '%s = %d' % (sub(d, a), g))], 'Differentiate, then put in the x value.')


@kind(AP, 'Tangents and normals', 'dr_diff_tangent', 1430)
def _():
    for cs, a in [([1, -3, 5], 2), ([1, 0, -2, 1], 1), ([2, 1, -4], 1), ([-1, 5, 3], 3), ([1, -4, 0, 6], 1), ([1, 0, -7, 2], 2), ([3, -8, 2], 1), ([1, 2, 0, -3], -1)]:
        d = pdiff(cs); g, y0 = pval(d, a), pval(cs, a); c = y0 - g * a
        assert abs(steep(cs, a) - g) < 1e-4 and g * a + c == y0
        assert all(abs(pval(cs, a + h) - (g * (a + h) + c)) < 40 * h * h for h in (1e-2, -1e-2, 1e-3))  # the line stays on the curve near the point
        yield ('The curve C has equation y = %s\nThe point P(%d, %d) lies on C.\nFind an equation of the tangent to C at P, giving your answer in the form y = mx + c' % (ptxt(cs), a, y0),
               [('M1', 'dy/dx = %s' % ptxt(d)), ('A1', 'the gradient at P is %d' % g), ('A1', '%s, so %s' % (point_line(g, (a, y0)), y_line(g, c)))], 'The tangent has the gradient of the curve at P and goes through P.')


@kind(AP, 'Tangents and normals', 'dr_diff_normal', 1340)
def _():
    for cs, a in [([1, -3, 5], 4), ([1, 0, -1, 2], 1), ([2, -3, 1], 2), ([1, 0, -8, 0], 2), ([-1, 2, 6], 3), ([1, -2, 0, 1], -1), ([3, -4, 2], 1), ([1, 0, -6, 5], 1)]:
        g = pval(pdiff(cs), a); n = Fr(-1, g); assert abs(steep(cs, a) - g) < 1e-4 and abs(math.atan(g) - math.atan(n)) - math.pi / 2 < 1e-9
        yield ('The curve C has equation y = %s\nFind the gradient of the normal to C at the point where x = %d' % (ptxt(cs), a),
               [('M1', 'dy/dx = %s' % ptxt(pdiff(cs))), ('A1', 'the gradient of the tangent is %d' % g), ('A1ft', 'the gradient of the normal is %s' % F_(n))], 'The normal is perpendicular to the tangent, so their gradients multiply to -1.')


@kind(AP, 'Stationary points', 'dr_diff_turning', 1350)
def _():
    for a, h, k in [(1, 4, -13), (1, -3, 2), (2, 1, 5), (-1, 5, 9), (3, -2, -4), (-2, 3, 11), (1, -6, -20), (4, 1, -7)]:
        cs = [a, -2 * a * h, a * h * h + k]; d = pdiff(cs)
        assert pval(d, h) == 0 and pval(cs, h) == k and pval(cs, h + 1) == pval(cs, h - 1)  # it is on the line of symmetry
        yield ('The curve C has equation y = %s\nUse calculus to find the coordinates of the stationary point of C.' % ptxt(cs), [('M1', '%s = 0' % ptxt(d)), ('A1', 'x = %d' % h), ('A1', '(%d, %d)' % (h, k))], 'The gradient is 0 at a stationary point. Put x back into y, not into dy/dx.')


CUBICS = [(1, 3, 2), (-2, 1, 5), (-1, 3, 4), (2, 4, -7), (-3, 1, 0), (-2, 4, 3), (1, 5, -6), (-4, 2, 1)]


def cubic(p, q_, c):
    """x^3 + ... with turning points at p and q (doubled if that is needed to keep whole numbers)"""
    k = 1 if (p + q_) % 2 == 0 else 2
    return [k, -3 * k * (p + q_) // 2, 3 * k * p * q_, c]


@kind(AP, 'Stationary points', 'dr_diff_cubic', 1440)
def _():
    for p, q_, c in CUBICS:
        cs = cubic(p, q_, c); d = pdiff(cs)
        assert solve(sum(co * x ** (2 - i) for i, co in enumerate(d)), x) == [p, q_] and all(abs(steep(cs, v)) < 1e-4 for v in (p, q_))
        yield ('The curve C has equation y = %s\nFind the x coordinates of the stationary points of C.' % ptxt(cs), [('M1', 'dy/dx = %s' % ptxt(d)), ('M1', '%d%s%s = 0' % (d[0], bracket(-p) if p else 'x', bracket(-q_))), ('A1', 'x = %d and x = %d' % (p, q_))], 'Differentiate, put dy/dx = 0 and factorise.')


@kind(AP, 'Stationary points', 'dr_diff_nature', 1290)
def _():
    for i, (p, q_, c) in enumerate(CUBICS):
        cs = cubic(p, q_, c + 2); a = p if i % 2 else q_; d2 = pdiff(pdiff(cs)); v = pval(d2, a); low = v > 0
        assert v != 0 and (min if low else max)(pval(cs, a + h) for h in (-0.1, 0, 0.1)) == pval(cs, a)
        yield ('The curve C has equation y = %s\nThe point on C where x = %d is a stationary point.\nUse the second derivative to determine whether it is a maximum or a minimum.' % (ptxt(cs), a),
               [('M1', 'd^2y/dx^2 = %s' % ptxt(d2)), ('A1', 'at x = %d, d^2y/dx^2 = %d %s 0, so it is a %s' % (a, v, '>' if low else '<', 'minimum' if low else 'maximum'))], 'Positive means a minimum, negative means a maximum.')


@kind(AP, 'Increasing and decreasing functions', 'dr_diff_at_point', 1250)
def _():
    for cs, a in [([1, -5, 2], 2), ([1, 0, -4, 1], 1), ([-1, 7, 3], 3), ([2, -3, 0, 5], -1), ([1, -6, 0, 1], 3), ([-2, 0, 9, 4], 1), ([1, 1, -8], -2), ([1, -2, -6, 0], 2)]:
        g = pval(pdiff(cs), a); up = g > 0; assert g and (pval(cs, a + 1e-4) > pval(cs, a - 1e-4)) == up
        yield ('f(x) = %s\nDetermine whether f is increasing or decreasing at x = %d, giving a reason for your answer.' % (ptxt(cs), a),
               [('M1', "f'(x) = %s" % ptxt(pdiff(cs))), ('A1', "f'(%d) = %d %s 0, so f is %s" % (a, g, '>' if up else '<', 'increasing' if up else 'decreasing'))], 'The sign of the gradient tells you.')


@kind(AP, 'Increasing and decreasing functions', 'dr_diff_range', 1450)
def _():
    for i, (p, q_, c) in enumerate(CUBICS):
        cs = cubic(p, q_, c + 1); d = pdiff(cs); up = i % 2 == 0; mid = (p + q_) / 2
        assert steep(cs, mid) < 0 < min(steep(cs, p - 1), steep(cs, q_ + 1)) and max(abs(steep(cs, v)) for v in (p, q_)) < 1e-4
        yield ('f(x) = %s\nFind the range of values of x for which f is %s.' % (ptxt(cs), 'increasing' if up else 'decreasing'),
               [('M1', "f'(x) = %s" % ptxt(d)), ('M1', 'the critical values are x = %d and x = %d' % (p, q_)), ('A1', 'x < %d or x > %d (allow ≤ and ≥)' % (p, q_) if up else '%d < x < %d (allow ≤)' % (p, q_))],
               "f is %s where f'(x) is %s, which is %s the roots." % (('increasing', 'positive', 'outside') if up else ('decreasing', 'negative', 'between')))


@kind(AP, 'Optimisation', 'dr_diff_best', 1390)
def _():
    for q, y, a, b in [
        ('The area, A square metres, of a pen with one side of length x metres is given by A = %s', 'A', 60, 2), ('The area, A square centimetres, of a rectangle with one side of length x cm is given by A = %s', 'A', 18, 1),
        ('The daily profit, £P, of a stall that charges £x for a meal is modelled by P = %s', 'P', 96, 4), ('The height, y metres, of a ball at a horizontal distance x metres from where it is thrown is modelled by y = %s', 'y', 6, Fr(1, 5)),
        ('The yield, Y kg, of a field given x kg of fertiliser is modelled by Y = %s', 'Y', 40, Fr(1, 2)), ('The weekly income, £R, of a cinema that charges £x for a ticket is modelled by R = %s', 'R', 420, 21),
        ('The number of fish, N, caught by x boats is modelled by N = %s', 'N', 150, 3), ('The power, P watts, from a panel at a setting of x is modelled by P = %s', 'P', 72, 6)]:
        X = Fr(a) / (2 * b); f = lambda z: a * z - b * z * z; assert X.denominator == 1 and f(X) > max(f(X - 1), f(X + 1)) and f(X - 1) == f(X + 1)
        B = '' if b == 1 else str(b) if Fr(b).denominator == 1 else '%g' % float(b); B2 = str(2 * b) if Fr(2 * b).denominator == 1 else '%g' % float(2 * b)
        yield (q % ('%dx - %sx^2' % (a, B)) + '\nUse calculus to find the value of x for which %s is a maximum.' % y, [('M1', 'd%s/dx = %d - %sx' % (y, a, '' if B2 == '1' else B2)), ('A1', 'd%s/dx = 0 gives x = %d' % (y, X))], 'The greatest value is where the gradient is 0.')


@kind(AP, 'Optimisation', 'dr_diff_least', 1455)
def _():
    for q, y, p, k, X in [
        ('The area of metal, S square centimetres, in an open tin with a square base of side x cm is given by S = %s', 'S', 2, 1, 4), ('The cost, £C, of a journey at a speed of x km per hour is modelled by C = %s', 'C', 1, 2, 40),
        ('The perimeter, P metres, of a rectangular garden with one side of length x metres is given by P = %s', 'P', 1, 2, 9), ('The surface area, S square centimetres, of an open box with a square base of side x cm is given by S = %s', 'S', 2, 1, 10),
        ('The cost, £C hundred, of storing x thousand items is modelled by C = %s', 'C', 1, 3, 5), ('The area of card, A square centimetres, used to make a carton of width x cm is given by A = %s', 'A', 2, 3, 6),
        ('The length of fencing, L metres, around a field with one side of length x metres is given by L = %s', 'L', 1, 4, 12), ('The surface area, S square metres, of a tank with a square base of side x metres is given by S = %s', 'S', 2, 2, 3)]:
        N = k * p * X ** (p + 1); f = lambda z: k * z ** p + N / z; assert f(X) < min(f(X * 1.01), f(X * 0.99)) and abs((f(X + 1e-4) - f(X - 1e-4))) < 1e-6
        K = '' if k == 1 else str(k); head = K + ('x^2' if p == 2 else 'x'); dh = '%dx' % (2 * k) if p == 2 else str(k)
        yield (q % ('%s + %d/x' % (head, N)) + '   x > 0\nUse calculus to find the value of x for which %s is a minimum.' % y, [('M1', 'd%s/dx = %s - %d/x^2' % (y, dh, N)), ('M1', '%s = %d/x^2, so %s = %d' % (dh, N, '%dx^3' % (2 * k) if p == 2 else ('' if k == 1 else str(k)) + 'x^2', N)), ('A1', 'x = %d' % X)], 'Write %d/x as %dx^-1 before you differentiate.' % (N, N))


def all_items():
    return [it for make in KINDS for it in make()]


def register(B):
    for it in all_items():
        key = text_key(it)
        assert key not in B.seen, it['q']
        B.seen.add(key)
        it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]
        B.items.append(it)
