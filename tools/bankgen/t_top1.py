"""Top grade fill 1 (27 Dec 2026): more A* kinds for the Pure topics that had only three or four, so that a second and a third S paper
on one topic bring new types of question and not the same types with new numbers. 1.1.0, 1.2.6, 1.3.1, 1.4.4, 1.5.7, 1.7.0, 1.9.1,
1.10.4. See docs/mock-bank/grade-fill.md."""
import math
from math import sin, cos, tan, log, exp, atan, acos, asin, pi as PI, sqrt as rt
import sympy as sp
from sympy import Rational as R_, S, sqrt
from fillkit import Fill, NC, quad, near, dp, sf, fr, pfr, sd, roots_of, wk

F = Fill(); RATE = F.RATE; register = F.register
PF, GR, CI, GS, TP, DD, IT, VE = '1.1.0 Methods of proof', '1.2.6 Graphs of functions', '1.3.1 Circles', '1.4.4 Geometric series', '1.5.7 Trig proofs', '1.7.0 First principles, second derivative', '1.9.1 Iteration', '1.10.4 Vector problem solving'


DR = 'In this question you must show detailed reasoning.'


def co(v, s):
    """coefficient and letter: 1, x -> x; -1, x -> -x; 3, x -> 3x"""
    return s if v == 1 else '-' + s if v == -1 else fr(S(v)) + s


def pm(v, s=''):
    """a signed later term: ' + 3x', ' - x', or nothing for 0"""
    v = S(v)
    return '' if v == 0 else (' + ' if v > 0 else ' - ') + (co(abs(v), s) if s else fr(abs(v)))


def vec(v):
    out = ''
    for c, l in zip(v, 'ijk'):
        c = S(c)
        if c == 0: continue
        t = l if abs(c) == 1 else (fr(abs(c)) if c.q == 1 else '(%s)' % fr(abs(c))) + l
        out += ('-' if c < 0 else '') + t if not out else (' - ' if c < 0 else ' + ') + t
    return out


# ================================================================ 1.1.0
p1 = F.kind(PF, 'Proof by contradiction', 'tp_proof_ineq_chain', 1910, 'Spec 1.1 (an inequality proved by contradiction, then used)')
@F.fam
def f_p1():
    out = []
    for k in (1, 2, 3, 4, 5):
        K = k * k; t = lambda a, b: a / b + K * b / a
        assert min(t(a / 7, 1) for a in range(1, 400)) >= 2 * k - 1e-9; ky = '%sy' % ('' if K == 1 else K)
        q = 'x and y are positive real numbers.'
        parts = [('Prove by contradiction that\nx/y + (%s)/x ≥ %d' % (ky, 2 * k), [['B1', 'assumes that there are positive x and y with x/y + (%s)/x < %d' % (ky, 2 * k)], ['M1', 'multiplies by xy, which is positive: x^2 + %s < %sxy' % ('y^2' if K == 1 else '%dy^2' % K, 2 * k)],
                                                                                     ['A1', '(x - %sy)^2 < 0' % ('' if k == 1 else k)], ['A1', 'a square cannot be negative, which is a contradiction, so the result is true']]),
                 ('Hence show that\n(x + %s)(1/x + 1/y) ≥ %d' % (ky, (1 + k) ** 2), [['M1', 'expands to %d + x/y + (%s)/x' % (1 + K, ky)], ['A1*', 'uses part (a): the expression is at least %d + %d = %d' % (1 + K, 2 * k, (1 + k) ** 2)]]),
                 ('Show, by a counter example, that the result in part (a) is not true for all non-zero real numbers x and y.', [['B1', 'for example, x = 1 and y = -1 gives %d, which is less than %d' % (-1 - K, 2 * k)]])]
        out.append(p1(q, parts, 'Multiplying by xy keeps the inequality the same way round only because x and y are both positive. That is also the step that fails in the last part.'))
    return out

p2 = F.kind(PF, 'Proof by exhaustion', 'tp_proof_divisible', 1905, 'Spec 1.1 (deduction and exhaustion for divisibility)')
@F.fam
def f_p2():
    assert all((3 * n ** 3 + 6 * n) % 9 == 0 and (n - 1) ** 3 + n ** 3 + (n + 1) ** 3 == 3 * n ** 3 + 6 * n and (n ** 3 + 5 * n) % 6 == 0 for n in range(-50, 50)); assert all((n ** 4 - 1) % 16 == 0 for n in range(1, 99, 2)); assert all(((6 * k + s) ** 2 - 1) % 24 == 0 for k in range(1, 60) for s in (1, -1)); assert all((n ** 5 - n) % 5 == 0 for n in range(60))
    D = [('Prove that the sum of the cubes of any three consecutive integers is divisible by 9', [['M1', 'writes the integers as n - 1, n and n + 1 and expands (n - 1)^3 + n^3 + (n + 1)^3'], ['A1', '3n^3 + 6n = 3n(n^2 + 2)'], ['M1', 'considers n = 3k and n = 3k ± 1'], ['A1', 'n = 3k: n is a multiple of 3.  n = 3k ± 1: n^2 + 2 = 9k^2 ± 6k + 3 = 3(3k^2 ± 2k + 1)'], ['A1', 'n(n^2 + 2) is a multiple of 3 in every case, so the sum is a multiple of 9']], 'Choosing n as the middle integer makes the odd powers cancel. Every integer is a multiple of 3 or one away from a multiple of 3, so these cases cover everything.'),
         ('Prove that, for every odd integer n, n^4 - 1 is divisible by 16', [['M1', 'factorises: (n - 1)(n + 1)(n^2 + 1)'], ['M1', 'uses n = 2k + 1'], ['A1', '2k(2k + 2)(4k^2 + 4k + 2) = 8k(k + 1)(2k^2 + 2k + 1)'], ['M1', 'k and k + 1 are consecutive integers, so one of them is even'], ['A1', 'k(k + 1) is a multiple of 2, so n^4 - 1 is a multiple of 16']], 'The algebra gives a factor of 8. The last factor of 2 comes from an idea and not from algebra: one of two consecutive integers is always even.'),
         ('Prove that, for every positive integer n, n^3 + 5n is divisible by 6', [['M1', 'writes n^3 + 5n = n(n^2 + 5) and considers whether n is odd or even'], ['A1', 'if n is even, n is a multiple of 2, and if n is odd, n^2 + 5 is even, so the product is always even'], ['M1', 'considers n = 3k and n = 3k ± 1'], ['A1', 'n = 3k: n is a multiple of 3.  n = 3k ± 1: n^2 + 5 = 9k^2 ± 6k + 6 = 3(3k^2 ± 2k + 2)'], ['A1', 'it is divisible by both 2 and 3, so it is divisible by 6']], 'A number is divisible by 6 when it is divisible by 2 and by 3. Prove these one at a time.'),
         ('p is a prime number greater than 3\n(a) Explain why p can be written as 6k + 1 or 6k - 1, where k is a positive integer.\n(b) Hence prove that p^2 - 1 is divisible by 24', [['B1', 'the other forms, 6k, 6k ± 2 and 6k + 3, are multiples of 2 or 3, so are not prime when they are greater than 3'], ['M1', 'expands (6k ± 1)^2 - 1'], ['A1', '36k^2 ± 12k = 12k(3k ± 1)'], ['M1', 'if k is even, k is a multiple of 2, and if k is odd, 3k ± 1 is even'], ['A1', 'k(3k ± 1) is a multiple of 2, so p^2 - 1 is a multiple of 24']], 'After taking out 12, only one more factor of 2 is needed. Look at the cases k even and k odd.')]
    return [p2(q, sch, ex) for q, sch, ex in D]

p3 = F.kind(PF, 'Proof by contradiction', 'tp_proof_no_integers', 1925, 'Spec 1.1 (exhaustion, then contradiction)')
@F.fam
def f_p3():
    out = []
    for m, forms, r, cases in [(5, (0, 1, 4), 3, [('5k', '25k^2 = 5(5k^2)'), ('5k ± 1', '25k^2 ± 10k + 1 = 5(5k^2 ± 2k) + 1'), ('5k ± 2', '25k^2 ± 20k + 4 = 5(5k^2 ± 4k) + 4')]), (3, (0, 1), 2, [('3k', '9k^2 = 3(3k^2)'), ('3k + 1 or 3k + 2', '3(3k^2 + 2k) + 1 or 3(3k^2 + 4k + 1) + 1')]),
                               (4, (0, 1), 3, [('2k', '4k^2 = 4(k^2)'), ('2k + 1', '4k^2 + 4k + 1 = 4(k^2 + k) + 1')]), (7, (0, 1, 2, 4), 5, [('7k or 7k ± 1', '7(7k^2) or 7(7k^2 ± 2k) + 1'), ('7k ± 2', '7(7k^2 ± 4k) + 4'), ('7k ± 3', '49k^2 ± 42k + 9 = 7(7k^2 ± 6k + 1) + 2')])]:
        assert {n * n % m for n in range(200)} == set(forms) and r not in forms
        ft = ['%dn%s' % (m, '' if f == 0 else ' + %d' % f) for f in forms]; ft = ' or '.join([', '.join(ft[:-1]), ft[-1]])
        A = [['M1', 'considers every case: the integer is %s' % (', '.join(c[0] for c in cases[:-1]) + ' or ' + cases[-1][0])]] + [['A1', 'squares: ' + '; '.join(c[1] for c in (cases if len(cases) == 2 else cases[:2]))]] + ([['A1', cases[2][1] + ', so every square has one of the forms']] if len(cases) == 3 else [['A1', 'these are all of the integers, so every square has one of the forms']])
        parts = [('Prove, by exhaustion, that the square of any integer can be written in the form %s, where n is an integer.' % ft, A),
                 ('Hence prove by contradiction that there are no integers x and y for which\nx^2 - %dy^2 = %d' % (m, r), [['B1', 'assumes that there are integers x and y with x^2 - %dy^2 = %d' % (m, r)], ['M1', 'x^2 = %dy^2 + %d, which has the form %dn + %d' % (m, r, m, r)], ['A1', 'by part (a) no square has this form, which is a contradiction, so there are no such integers']])]
        out.append(p3(DR, parts, 'The cases must cover every integer. The second part is short because the first part has done the work: look at the remainder when x^2 is divided by %d.' % m))
    return out

p4 = F.kind(PF, 'Proof by contradiction', 'tp_proof_factor_root', 1915, 'Spec 1.1 (contradiction used to justify a method)')
@F.fam
def f_p4():
    out = []
    for N in (97, 127, 149, 199, 233):
        assert sp.isprime(N); r = math.isqrt(N); ps = list(sp.primerange(2, r + 1))
        parts = [('Prove by contradiction that, if a, b and n are positive real numbers with ab = n, then at least one of a and b is less than or equal to √n', [['B1', 'assumes that a > √n and b > √n'], ['M1', 'ab > √n × √n'], ['A1', 'ab > n, which contradicts ab = n, so at least one of them is less than or equal to √n']]),
                 ('Hence explain why, if an integer n greater than 1 is not prime, it has a prime factor that is less than or equal to √n', [['M1', 'n = ab where a and b are integers greater than 1, and one of them is at most √n by part (a)'], ['A1', 'any prime factor of this number is also a factor of n and is at most √n']]),
                 ('Use the result in part (b) to prove that %d is a prime number.' % N, [['M1', '√%d < %d, so only the primes %s need to be tested' % (N, r + 1, ', '.join(map(str, ps)))], ['A1', 'the remainders are %s, so none of them is a factor and %d is prime' % (', '.join(str(N % p) for p in ps), N)]])]
        out.append(p4(DR, parts, 'The opposite of "at least one is small" is "both are large". The result explains why nobody has to test factors beyond the square root.'))
    return out

# ================================================================ 1.2.6
g1 = F.kind(GR, 'Modulus graphs', 'tp_mod_quad_line', 1965, 'Spec 2.7 with 2.3 (a line that meets a modulus graph three times)')
@F.fam
def f_g1():
    out = []
    for a, m in [(3, 2), (2, 2), (3, 4), (4, 2), (5, 4)]:
        c1, c2 = a * m, a * a + R_(m * m, 4); x = sp.symbols('x', real=True)
        for c in (c1, c2):
            rs = {r for s in (1, -1) for r in sp.solve(s * (x * x - a * a) - m * x - c, x) if s * (r * r - a * a) >= 0}
            assert len(rs) == 3, rs
        r1 = sp.solve(x * x - a * a - m * x - c2, x); rr = sqrt(sp.nsimplify(m * m + 4 * (a * a + c2))) / 2
        assert set(r1) == {sp.nsimplify(R_(m, 2) + rr), sp.nsimplify(R_(m, 2) - rr)}
        q = 'The graph G has equation y = |x^2 - %d|\nThe line l has equation y = %dx + c, where c is a constant.' % (a * a, m)
        parts = [('Sketch G, stating the coordinates of the points where G meets the coordinate axes.', [['B1', 'correct W shape: a parabola with its middle section reflected in the x-axis'], ['B1', 'sharp points on the x-axis at (-%d, 0) and (%d, 0)' % (a, a)], ['B1', 'maximum point at (0, %d) on the y-axis' % (a * a)]]),
                 ('Given that l meets G at exactly 3 points, find the two possible values of c.', [['M1', 'l passes through (-%d, 0): 0 = -%d + c' % (a, a * m)], ['A1', 'c = %d' % c1], ['M1', 'l is a tangent to the middle section: %d - x^2 = %dx + c' % (a * a, m)], ['M1', 'x^2 + %dx + c - %d = 0 has equal roots, so %d - 4(c - %d) = 0' % (m, a * a, m * m, a * a)], ['A1', 'c = %s' % fr(c2)]]),
                 ('For the larger value of c, find the exact x coordinates of the other two points where l meets G.', [['M1', 'x^2 - %d = %dx + %s' % (a * a, m, fr(c2))], ['A1', 'x = %s' % ('%d ± %s' % (m // 2, sd(rr)))]])]
        out.append(g1(q, parts, 'Draw the line on your sketch and slide it up. It meets the graph three times when it goes through a corner, and again when it just touches the curved top.'))
    return out

g2 = F.kind(GR, 'Reciprocal graphs', 'tp_recip_line_range', 1930, 'Spec 2.7 with 2.3 (asymptotes, then a line that misses a curve)')
@F.fam
def f_g2():
    out = []
    for a, d, c, m in [(2, 3, 1, 3), (1, 4, 2, 1), (3, 2, 1, 2), (4, 8, 3, 2), (5, 1, 2, 4)]:
        s = math.isqrt(m * d); assert s * s == m * d; lo, hi = a + m * c - 2 * s, a + m * c + 2 * s; b = d - a * c
        x = sp.symbols('x')
        for k in (lo, hi): assert sp.discriminant(sp.expand((k - m * x - a) * (x - c) - d), x) == 0
        assert sp.discriminant(sp.expand((a + m * c - m * x - a) * (x - c) - d), x) < 0
        B, C = -(a + m * c), None
        f = '(%s%s)/(x - %d)' % (co(a, 'x'), pm(b), c)
        q = 'The curve C has equation\ny = %s   x ≠ %d' % (f, c)
        parts = [('Show that the equation of C can be written in the form y = A + B/(x - %d), where A and B are constants to be found.' % c, [['M1', '%s%s = %s(x - %d) + %d' % (co(a, 'x'), pm(b), '' if a == 1 else a, c, d)], ['A1', 'y = %d + %d/(x - %d)' % (a, d, c)]]),
                 ('State the equations of the asymptotes of C, and describe a sequence of transformations that maps the curve with equation y = 1/x onto C.', [['B1', 'x = %d and y = %d' % (c, a)], ['B1', ('a stretch with scale factor %d parallel to the y-axis' % d if d > 1 else 'a translation')], ['B1', ('then a translation' if d > 1 else 'with') + ' by the vector with components %d and %d' % (c, a)]]),
                 ('The line with equation y = k - %s, where k is a constant, does not meet C. Find the set of possible values of k.' % co(m, 'x'), [['M1', '%d + %d/(x - %d) = k - %s' % (a, d, c, co(m, 'x'))], ['A1', '%s - (k + %d)x + %sk %s = 0' % (co(m, 'x^2'), m * c - a, '' if c == 1 else c, ('+ %d' % b) if b >= 0 else '- %d' % -b)], ['M1', '(k + %d)^2 - %d(%sk %s) < 0' % (m * c - a, 4 * m, '' if c == 1 else c, ('+ %d' % b) if b >= 0 else '- %d' % -b)], ['A1', '%d < k < %d' % (lo, hi)]])]
        parts[2][1][1][1] = parts[2][1][1][1].replace('k + 0)', 'k)').replace('+ 0 =', '=').replace('(k + -', '(k - '); parts[2][1][2][1] = parts[2][1][2][1].replace('(k + 0)', 'k').replace('k + 0)', 'k)').replace('(k + -', '(k - ')
        # the quadratic: m x^2 - (k + mc - a) x + ck + d - ac = 0
        k0 = lo + 1; assert sp.expand((k0 - m * x - a) * (x - c) - d + (m * x * x - (k0 + m * c - a) * x + c * k0 + b)) == 0
        out.append(g2(q, parts, 'Writing the fraction as a whole number and a remainder shows both asymptotes at once. The line slopes down, so for a band of values of k it passes between the two branches.'))
    return out

g3 = F.kind(GR, 'Curve sketching', 'tp_hidden_square_roots', 1955, 'Spec 2.7 with 2.3 (number of roots from a sketch, then exact roots)')
@F.fam
def f_g3():
    out = []
    for a, s in [(4, 3), (6, 5), (6, 8), (8, 7), (8, 12)]:
        k = s * s; K = (a * a // 4) ** 2; D1, D2 = a * a // 4 - s, a * a // 4 + s; assert D1 > 0 and math.isqrt(D1) ** 2 == D1
        r = [a // 2 - math.isqrt(D1), a // 2 + math.isqrt(D1)]; e = sqrt(D2); es = sd(e)
        for v in [*r, float(a / 2 + rt(D2)), float(a / 2 - rt(D2))]: near(v * v * (v - a) ** 2, k)
        q = NC + 'The curve C has equation y = x(x - %d)^2 and the curve H has equation y = k/x, where k is a positive constant.' % a
        parts = [('Sketch C and H on the same axes, showing the coordinates of the points where C meets the coordinate axes.', [['B1', 'cubic with a positive x^3 term, through the origin'], ['B1', 'touching the x-axis at (%d, 0)' % a], ['B1', 'H in the first and third quadrants, with the axes as asymptotes']]),
                 ('Show that the x coordinates of the points where C and H meet satisfy\nx(x - %d) = ±√k' % a, [['M1', 'x(x - %d)^2 = k/x, so x^2(x - %d)^2 = k' % (a, a)], ['A1*', 'takes the square root of both sides, including both signs']]),
                 ('Given that k = %d, find the exact x coordinates of all the points where C and H meet.' % k, [['M1', 'x^2 - %dx + %d = 0 and x^2 - %dx - %d = 0' % (a, s, a, s)], ['A1', 'x = %d and x = %d' % tuple(r)], ['A1', 'x = %d ± %s' % (a // 2, es)]]),
                 ('Find the value of k for which C and H meet at exactly 3 points.', [['M1', 'x^2 - %dx + √k = 0 has equal roots, so %d - 4√k = 0' % (a, a * a)], ['A1', 'k = %d' % K]])]
        out.append(g3(q, parts, 'Multiplying by x gives a quartic that is a perfect square. Taking the square root turns it into two quadratics, and the one with the minus sign always has two roots.'))
    return out

# ================================================================ 1.3.1
c1 = F.kind(CI, 'Circles with an unknown constant', 'tp_circle_touch_axis', 1940, 'Spec 3.2 with 5.1 (two circles from three conditions, and the area they share)')
@F.fam
def f_c1():
    out = []
    for p, q_ in [(8, 18), (1, 9), (5, 20), (6, 24), (4, 9)]:
        h = R_(p + q_, 2); k = math.isqrt(p * q_); w = R_(q_ - p, 2); assert h * h == k * k + w * w
        th = 2 * asin(float(w / h)); ar = 2 * .5 * float(h) ** 2 * (th - sin(th)); H = float(h); near(ar, 4 * quad(lambda x: max(0, -k + rt(max(0, H * H - (x - H) ** 2))), H, q_, 40000), 2e-4)
        q = 'Two circles, C_1 and C_2, each pass through the points A(%d, 0) and B(%d, 0). The y-axis is a tangent to both circles.' % (p, q_)
        hs = fr(h)
        parts = [('Explain why the x coordinate of the centre of each circle is %s, and state the radius of each circle.' % hs, [['B1', 'the centre lies on the perpendicular bisector of AB, x = (%d + %d)/2' % (p, q_)], ['B1', 'the radius is %s, the distance from the centre to the y-axis' % hs]]),
                 ('Find an equation for each circle.', [['M1', '(%d - %s)^2 + (0 - k)^2 = (%s)^2, where k is the y coordinate of the centre' % (p, hs, hs) if h.q > 1 else '(%d - %s)^2 + (0 - k)^2 = %s^2, where k is the y coordinate of the centre' % (p, hs, hs)], ['A1', 'k = ±%d' % k], ['A1', '(x - %s)^2 + (y - %d)^2 = %s and (x - %s)^2 + (y + %d)^2 = %s' % (hs, k, fr(h * h), hs, k, fr(h * h))]]),
                 ('Find the area of the region that is inside both circles, giving your answer to 3 significant figures.', [['M1', 'sin(θ/2) = %s/%s, where θ is the angle that AB subtends at a centre' % (fr(w), hs) if h.q == 1 and w.q == 1 else 'sin(θ/2) = %s, where θ is the angle that AB subtends at a centre' % fr(w / h)], ['A1', 'θ = %s radians' % wk(th, 4)], ['M1', 'area of one segment = (1/2) × %s × (θ - sin θ)' % fr(h * h)], ['M1', 'doubles the area of the segment'], ['A1', '%s square units' % sf(ar)]])]
        out.append(c1(q, parts, 'A tangent to the circle is perpendicular to the radius, so the distance from the centre to the y-axis is the radius. The shared region is made of two equal segments, one from each circle.'))
    return out

c2 = F.kind(CI, 'Circles meeting lines and curves', 'tp_circle_y_over_x', 1950, 'Spec 3.2 with 2.3 (greatest gradient from the origin to a circle)')
@F.fam
def f_c2():
    out = []
    m = sp.symbols('m')
    for a, b, r2 in [(5, 5, 5), (5, 5, 10), (10, 5, 45), (6, 2, 8), (10, 10, 20)]:
        e = sp.Poly(sp.expand((b - a * m) ** 2 - r2 * (1 + m * m)), m); g = sp.gcd_list(e.all_coeffs()); A, B, C = [int(v / g) for v in e.all_coeffs()]; ms = sorted(sp.solve(e.as_expr(), m)); assert all(v.is_rational for v in ms) and a * a + b * b > r2
        vals = [(b + rt(r2) * sin(t / 1e4 * 2 * PI)) / (a + rt(r2) * cos(t / 1e4 * 2 * PI)) for t in range(10000)]; near(max(vals), float(ms[1]), 1e-5); near(min(vals) + 1, float(ms[0]) + 1, 1e-5)
        con = a * a + b * b - r2; far = sqrt(a * a + b * b) + sqrt(r2)
        q = 'The circle C has equation\nx^2 + y^2 - %dx - %dy + %d = 0' % (2 * a, 2 * b, con)
        parts = [('Find the coordinates of the centre of C and the exact radius of C.', [['B1', '(%d, %d)' % (a, b)], ['B1', sd(sqrt(r2))]]),
                 ('The line with equation y = mx, where m is a constant, is a tangent to C. Show that\n%s = 0' % (co(A, 'm^2') + pm(B, 'm') + pm(C)), [['M1', 'substitutes: (1 + m^2)x^2 - (%d + %dm)x + %d = 0' % (2 * a, 2 * b, con)], ['M1', '(%d + %dm)^2 - %d(1 + m^2) = 0' % (2 * a, 2 * b, 4 * con)], ['A1*', 'expands and divides by a constant, with no errors seen']]),
                 ('Hence find the greatest and the least possible values of y/x for a point (x, y) on C. Explain your reasoning.', [['M1', 'y/x is the gradient of the line from the origin to the point, so it is greatest and least when this line is a tangent'], ['A1', 'greatest value %s' % fr(ms[1])], ['A1', 'least value %s' % fr(ms[0])]]),
                 ('Find the greatest distance from the origin to a point on C.', [['B1', '%s, the distance from the origin to the centre added to the radius' % (sd(sqrt(a * a + b * b)) + ' + ' + sd(sqrt(r2)) if sp.simplify(far).is_Add else sd(far))]])]
        e2 = sp.expand((2 * a + 2 * b * m) ** 2 - 4 * con * (1 + m * m)); assert sp.simplify(e2 / e.as_expr()).is_number
        out.append(c2(q, parts, 'The fraction y/x looks like algebra but it is a gradient. Picture a line through the origin turning until it only just touches the circle.'))
    return out

c3 = F.kind(CI, 'Tangents and chords', 'tp_circle_chord_length', 1920, 'Spec 3.2 (a chord of a given length)')
@F.fam
def f_c3():
    out = []
    x = sp.symbols('x', real=True)
    for a, b, r2, n in [(3, 1, 25, 6), (2, 5, 25, 4), (4, -3, 100, 10), (1, 4, 20, 2), (-2, 3, 13, 4)]:
        d2 = R_(n * n, 2); L = 2 * sqrt(r2 - d2); ks = sorted([b - a + n, b - a - n]); k = max(ks, key=abs) if abs(ks[0]) != abs(ks[1]) else ks[1]; area = sp.nsimplify(sqrt(d2) * L / 2)
        for v in ks:
            s = sp.solve((x - a) ** 2 + (x + v - b) ** 2 - r2, x); assert sp.simplify(2 * (s[0] - s[1]) ** 2 - L * L) == 0
        q = 'The circle C has equation\n(x%s)^2 + (y%s)^2 = %d\nThe line l has equation y = x + k, where k is a constant. The line l meets C at the points P and Q.\nGiven that the length of PQ is %s' % (pm(-a), pm(-b), r2, sd(L))
        # foot of the perpendicular from (a, b): x = (a + b - k)/2
        parts = [('show that the perpendicular distance from the centre of C to l is %s' % sd(sqrt(d2)), [['M1', 'the perpendicular from the centre bisects PQ, so d^2 = %d - (%s)^2' % (r2, sd(L / 2))], ['A1*', 'd^2 = %s, so d = %s, with no errors seen' % (fr(d2), sd(sqrt(d2)))]]),
                 ('find the two possible values of k', [['M1', 'the perpendicular through the centre has equation y%s = -(x%s)' % (pm(-b), pm(-a))], ['A1', 'it meets l where x = (%s - k)/2' % fr(a + b)], ['M1', 'the distance from the centre to this point: 2 × ((%s - k)/2)^2 = %s' % (fr(b - a), fr(d2))], ['A1', 'k = %d and k = %d' % tuple(ks)]]),
                 ('find the exact area of the triangle formed by P, Q and the centre of C.', [['M1', '(1/2) × %s × %s' % (sd(L), sd(sqrt(d2)))], ['A1', '%s square units' % sd(area)]])]
        out.append(c3(q, parts, 'A chord question is a right-angled triangle question. The radius is the hypotenuse, and the other two sides are half of the chord and the distance from the centre.'))
    return out

# ================================================================ 1.4.4
s1 = F.kind(GS, 'Sum to infinity', 'tp_gp_odd_terms', 1925, 'Spec 4.4 with 6.3 (a series made from every other term)')
@F.fam
def f_s1():
    out = []
    for r, S_ in [(R_(1, 2), 24), (R_(2, 3), 45), (R_(1, 4), 40), (R_(1, 5), 30), (R_(3, 4), 28)]:
        a = S_ * (1 - r); T = S_ / (1 + r); assert T.q == 1; near(sum(float(a) * float(r) ** (2 * i) for i in range(400)), float(T))
        lim = R_(1, 100); n = next(i for i in range(1, 200) if S_ * r ** i < lim); v = log(float(lim) / S_) / log(float(r))
        q = 'A convergent geometric series has first term a and common ratio r.\nThe sum to infinity of the series is %d\nThe sum to infinity of the 1st, 3rd, 5th, 7th, ... terms of the series is %s' % (S_, fr(T))
        parts = [('Show that r = %s' % fr(r), [['B1', 'a/(1 - r) = %d' % S_], ['M1', 'the odd-numbered terms have common ratio r^2, so a/(1 - r^2) = %s' % fr(T)], ['M1', 'divides, using 1 - r^2 = (1 - r)(1 + r): 1 + r = %d/%s' % (S_, fr(T))], ['A1*', 'r = %s, with no errors seen' % fr(r)]]),
                 ('Find the value of a.', [['B1', 'a = %s' % fr(a)]]),
                 ('Find the least number of terms of the series for which the sum is within 0.01 of the sum to infinity.', [['M1', 'the difference between the sum to infinity and the sum of n terms is %d × (%s)^n' % (S_, fr(r))], ['M1', '%d × (%s)^n < 0.01, so n > ln(0.01/%d)/ln(%s)' % (S_, fr(r), S_, fr(r))], ['A1', 'n > %s' % wk(v, 4)], ['A1', '%d terms' % n]])]
        out.append(s1(q, parts, 'Every other term of a geometric series is another geometric series, with common ratio r^2. Remember that ln r is negative here, so dividing by it turns the inequality round.'))
    return out

s2 = F.kind(GS, 'Problems in context', 'tp_gp_zigzag', 1945, 'Spec 4.4 with 5.1 (a geometric series in a diagram, in exact form)')
@F.fam
def f_s2():
    out = []
    for th, si, c, a in [('π/3', sqrt(3) / 2, R_(1, 2), 8), ('π/6', R_(1, 2), sqrt(3) / 2, 10), ('π/4', sqrt(2) / 2, sqrt(2) / 2, 6), ('π/3', sqrt(3) / 2, R_(1, 2), 12), ('π/6', R_(1, 2), sqrt(3) / 2, 4)]:
        tot = sp.radsimp(sp.simplify(a * si / (1 - c))); fc = float(c); n = next(i for i in range(1, 300) if fc ** i < .01); near(sum(a * float(si) * fc ** i for i in range(3000)), float(tot)); v = log(.01) / log(fc)
        q = 'Two straight lines, l_1 and l_2, meet at the point O at an angle of %s\nThe point A_1 is on l_1, with OA_1 = %d cm. The point A_2 is the foot of the perpendicular from A_1 to l_2. The point A_3 is the foot of the perpendicular from A_2 to l_1. The point A_4 is the foot of the perpendicular from A_3 to l_2, and so on without end, making a zigzag path A_1A_2A_3A_4...' % (th, a)
        parts = [('Show that A_1A_2 = %s cm and find the exact length of A_2A_3' % sd(a * si), [['B1*', 'A_1A_2 = %d sin(%s) = %s' % (a, th, sd(a * si))], ['M1', 'OA_2 = %d cos(%s), and A_2A_3 = OA_2 sin(%s)' % (a, th, th)], ['A1', 'A_2A_3 = %s cm' % sd(a * si * c)]]),
                 ('Explain why the lengths of the parts of the path form a convergent geometric series.', [['B1', 'each triangle is similar to the one before, so each length is cos(%s) = %s times the one before, and this is between -1 and 1' % (th, sd(c))]]),
                 ('Find the exact total length of the path, giving your answer in its simplest form.', [['M1', '%s/(1 - %s)' % ('(%s)' % sd(a * si) if 'π/3' not in th or '/' in sd(a * si) else sd(a * si), sd(c))], ['M1', 'simplifies' + (' and rationalises the denominator' if th != 'π/3' else '')], ['A1', '%s cm' % sd(tot)]]),
                 ('Find the least number of parts of the path, starting from A_1, that have a total length of more than 99%% of this.'.replace('%%', '%'), [['M1', '(%s)^n < 0.01' % sd(c)], ['A1', 'n > %s, so %d parts' % (wk(v, 3), n)]])]
        out.append(s2(q, parts, 'Draw the first three triangles. Each one is the triangle before it made smaller by the same scale factor, which is the common ratio.'))
    return out

s3 = F.kind(GS, 'Sum to infinity', 'tp_gp_exponential_ratio', 1935, 'Spec 4.4 with 6.4 (a common ratio that depends on x)')
@F.fam
def f_s3():
    out = []
    for p, q_ in [(R_(1, 3), R_(2, 3)), (R_(2, 5), R_(3, 5)), (R_(1, 4), R_(3, 4)), (R_(1, 6), R_(5, 6)), (R_(1, 5), R_(4, 5))]:
        k = 1 / (p * q_); near(1 / (1 - float(p)), float(k * p)); near(1 / (1 - float(q_)), float(k * q_)); ks = fr(k); kk = '%s' % ks if k.q == 1 else '(%s)' % ks
        A, B = k.p, k.q
        q = NC + 'An infinite geometric series is\n1 + e^(-x) + e^(-2x) + e^(-3x) + ...\nwhere x is a constant.'
        parts = [('Find the set of values of x for which the series is convergent.', [['M1', 'the common ratio is e^(-x), so e^(-x) < 1'], ['A1', 'x > 0']]),
                 ('Show that, for these values of x, the sum to infinity is (e^x)/(e^x - 1)', [['M1', '1/(1 - e^(-x))'], ['A1*', 'multiplies top and bottom by e^x, with no errors seen']]),
                 ('Given that the sum to infinity is %s times the second term of the series, find the possible values of x, giving your answers in exact form.' % ks, [['M1', '(e^x)/(e^x - 1) = %se^(-x)' % kk], ['A1', '%se^(2x) - %de^x + %d = 0' % ('' if B == 1 else B, A, A)], ['M1', 'solves the quadratic in e^x: e^x = %s or e^x = %s' % (fr(1 / q_), fr(1 / p))], ['A1', 'x = ln(%s) or x = ln %s' % (fr(1 / q_), fr(1 / p)) if (1 / p).q == 1 else 'x = ln(%s) or x = ln(%s)' % (fr(1 / q_), fr(1 / p))]])]
        for u in (1 / float(p), 1 / float(q_)): near(B * u * u - A * u + A + 1, 1)
        out.append(s3(q, parts, 'Treat e^(-x) as the common ratio r and use the usual formula. The equation is a quadratic in e^x once the negative power has been cleared.'))
    return out

# ================================================================ 1.5.7
t1 = F.kind(TP, 'Proving identities', 'tp_half_angle_tan', 1945, 'Spec 5.6 with 5.5 (a half angle identity, an exact value and a lost root)')
@F.fam
def f_t1():
    out = []
    for k, ang, ex, full in [(3, 'π/8', '√2 - 1', 'π/4'), (4, 'π/12', '2 - √3', 'π/6'), (5, 'π/8', '√2 - 1', 'π/4'), (R_(5, 2), 'π/12', '2 - √3', 'π/6'), (R_(4, 3), 'π/8', '√2 - 1', 'π/4')]:
        f = {'π/4': PI / 4, 'π/6': PI / 6}[full]; near(1 / sin(f) - cos(f) / sin(f), tan(f / 2)); near(tan(f / 2), rt(2) - 1 if full == 'π/4' else 2 - rt(3))
        a = 2 * acos(float(1 / S(k))); near((1 - cos(a)) / sin(a), float(k) * sin(a / 2)); b = 4 * PI - a; near((1 - cos(b)) / sin(b), float(k) * sin(b / 2)); ks = fr(S(k)); ks = ks if '/' not in ks else '(%s)' % ks
        rs = roots_of(lambda v: (1 - cos(v)) / sin(v) - float(k) * sin(v / 2), 0.01, 4 * PI - .01); rs = [r for r in rs if abs(sin(r)) > 1e-3]; assert len(rs) == 2 and abs(rs[0] - a) < 1e-6 and abs(rs[1] - b) < 1e-6, rs
        q = NC
        parts = [('Prove that\ncosec x - cot x ≡ tan(x/2)   x ≠ nπ, n ∈ ℤ', [['M1', '(1 - cos x)/(sin x)'], ['M1', 'uses cos x = 1 - 2 sin^2(x/2) and sin x = 2 sin(x/2) cos(x/2)'], ['A1*', '(2 sin^2(x/2))/(2 sin(x/2) cos(x/2)) = tan(x/2), with no errors seen']]),
                 ('Hence find the exact value of tan(%s), giving your answer in its simplest form.' % ang, [['M1', 'cosec(%s) - cot(%s)' % (full, full)], ['A1', ex]]),
                 ('Hence solve, for 0 < x < 4π, x ≠ π, 2π, 3π, the equation\ncosec x - cot x = %s sin(x/2)\ngiving your answers to 3 significant figures.' % ks, [['M1', 'tan(x/2) = %s sin(x/2), so sin(x/2)(1 - %s cos(x/2)) = 0' % (ks, ks)], ['A1', 'cos(x/2) = %s, and explains that sin(x/2) = 0 only at x = 2π, which is not allowed' % fr(1 / S(k))], ['M1', 'x/2 = %s or x/2 = 2π - %s' % (wk(a / 2, 4), wk(a / 2, 4))], ['A1', 'x = %s and x = %s' % (sf(a), sf(b))]])]
        out.append(t1(q, parts, 'Half angle results are double angle formulae read backwards. When you divide by sin(x/2), show that you have thought about sin(x/2) = 0 and why it gives nothing here.'))
    return out

t2 = F.kind(TP, 'Proving identities', 'tp_triple_mixed', 1935, 'Spec 5.6 with 5.7 (a triple angle identity, then a general use)')
@F.fam
def f_t2():
    out = []
    for k, m in [(1, 1), (3, 2), (4, 1), (5, 2), (R_(1, 2), 1)]:
        f = lambda v: cos(3 * v) / sin(v) + sin(3 * v) / cos(v)
        for v in (.3, .7, 1.2): near(f(v), 2 * cos(2 * v) / sin(2 * v))
        # equation in mθ: 2 cot(2 m θ) = 2k -> tan(2 m θ) = 1/k, 0 < θ < 90 (degrees)
        rhs = 2 * S(k); al = math.degrees(atan(float(1 / S(k)))); sol = [(al + 180 * i) / (2 * m) for i in range(8)]; sol = [v for v in sol if v < 180]; assert len(sol) == 2 * m
        for v in sol: near(f(math.radians(m * v)), float(rhs))
        A = lambda n: '%sθ' % ('' if n == 1 else n)
        parts = [('Prove that\n(cos 3θ)/(sin θ) + (sin 3θ)/(cos θ) ≡ 2 cot 2θ   θ ≠ (nπ)/2, n ∈ ℤ', [['M1', '(cos 3θ cos θ + sin 3θ sin θ)/(sin θ cos θ)'], ['M1', 'uses cos(A - B) on the numerator: cos 2θ'], ['M1', 'uses sin θ cos θ = (1/2) sin 2θ'], ['A1*', '(2 cos 2θ)/(sin 2θ) = 2 cot 2θ, with no errors seen']]),
                 ('Hence solve, for 0 < θ < 180°, θ not a multiple of %d°, the equation\n(cos %s)/(sin %s) + (sin %s)/(cos %s) = %s\ngiving your answers to one decimal place where appropriate.' % (90 // m, A(3 * m), A(m), A(3 * m), A(m), fr(rhs)), [['M1', '2 cot %s = %s, so tan %s = %s' % (A(2 * m), fr(rhs), A(2 * m), fr(1 / S(k)))], ['A1', '%s = %s° (or one other correct value)' % (A(2 * m), wk(al, 3))], ['M1', 'adds multiples of 180° before dividing by %d' % (2 * m)], ['A1', 'θ = ' + ', '.join('%s°' % (('%g' % round(v, 1)) if abs(v - round(v, 1)) < 1e-7 else dp(v, 1)) for v in sol)]])]
        out.append(t2(NC, parts, 'The common denominator gives an addition formula in the numerator, with angles 3θ and θ. Look for that before you expand cos 3θ, which is a much longer route.'))
    return out

# ================================================================ 1.7.0
d1 = F.kind(DD, 'Second derivative', 'tp_inflection_tangent', 1935, 'Spec 7.1 with 7.4 (the tangent at a point of inflection)')
@F.fam
def f_d1():
    out = []
    for n in (1, 2, 3, 4, 5):
        # y = x e^(-x/n)
        f = lambda v: v * exp(-v / n); f1 = lambda v: (1 - v / n) * exp(-v / n); near(f1(2 * n), -exp(-2)); near(f(2 * n), 2 * n * exp(-2)); near(4 * n * exp(-2) - 4 * n * exp(-2) + 1, 1)
        h = 1e-4; near((f(2 * n + h) - 2 * f(2 * n) + f(2 * n - h)) / h / h + 1, 1, 1e-5)
        p = 'e^(-x)' if n == 1 else 'e^(-x/%d)' % n; y1 = '(1 - x)%s' % p if n == 1 else '(1 - x/%d)%s' % (n, p); y2 = '(x - 2)%s' % p if n == 1 else '((x - %d)/%d)%s' % (2 * n, n * n, p)
        q = 'The curve C has equation\ny = x%s   x ∈ ℝ' % p
        parts = [('Show that\nd^2y/dx^2 = %s' % y2, [['M1', 'uses the product rule'], ['A1', 'dy/dx = %s' % y1], ['A1*', 'uses the product rule again and collects terms, with no errors seen']]),
                 ('Prove that C has exactly one point of inflection, P, and find its exact coordinates.', [['M1', 'd^2y/dx^2 = 0 only when x = %d, as %s is never 0' % (2 * n, p)], ['A1', 'd^2y/dx^2 is negative for x < %d and positive for x > %d, so it changes sign and P is a point of inflection' % (2 * n, 2 * n)], ['A1', 'P is (%d, %de^(-2))' % (2 * n, 2 * n)]]),
                 ('The tangent to C at P meets the x-axis at A and the y-axis at B. Find the exact area of triangle OAB, where O is the origin.', [['M1', 'gradient at P = -e^(-2), so y - %de^(-2) = -e^(-2)(x - %d)' % (2 * n, 2 * n)], ['A1', 'A is (%d, 0) and B is (0, %de^(-2))' % (4 * n, 4 * n)], ['A1', 'area = %de^(-2)' % (8 * n * n)]])]
        out.append(d1(q, parts, 'A second derivative of 0 is not enough for a point of inflection. You must also show that it changes sign. The factor e to a power is never 0 and never negative, so the bracket decides everything.'))
    return out

d2 = F.kind(DD, 'Second derivative', 'tp_convex_trig_k', 1920, 'Spec 7.1 with 5.5 (convex for every x, then points of inflection)')
@F.fam
def f_d2():
    out = []
    for a, k, cv, al in [(1, 4, '1/2', PI / 3), (2, 8, '1/2', PI / 3), (3, 12, '1/2', PI / 3), (1, 5, '2/5', acos(.4)), (2, 6, '2/3', acos(2 / 3))]:
        near(k * cos(al), 2 * a); ex = abs(al - PI / 3) < 1e-9
        q = 'The curve C has equation\ny = %s + k cos x   0 ≤ x ≤ 2π\nwhere x is measured in radians and k is a positive constant.' % co(a, 'x^2')
        s = 'x = π/3 and x = (5π)/3' if ex else 'x = %s and x = %s' % (sf(al), sf(2 * PI - al))
        parts = [('Find d^2y/dx^2 in terms of k and x.', [['M1', 'dy/dx = %dx - k sin x' % (2 * a)], ['A1', 'd^2y/dx^2 = %d - k cos x' % (2 * a)]]),
                 ('Given that C is convex for all of these values of x, find the greatest possible value of k. Justify your answer.', [['M1', 'needs %d - k cos x ≥ 0 for all x, and the greatest value of cos x is 1' % (2 * a)], ['A1', '%d - k ≥ 0, so the greatest value of k is %d' % (2 * a, 2 * a)]]),
                 ('Given instead that k = %d, find the x coordinates of the points of inflection of C%s and state the set of values of x for which C is concave.' % (k, ', giving exact values,' if ex else ', giving your answers to 3 significant figures,'), [['M1', 'cos x = %s' % cv], ['A1', s], ['A1', 'shows that d^2y/dx^2 changes sign at each of these values'], ['A1', 'concave for 0 ≤ x < %s and %s < x ≤ 2π' % (('π/3', '(5π)/3') if ex else (sf(al), sf(2 * PI - al)))]])]
        out.append(d2(q, parts, 'Convex means that the second derivative is never negative. The worst case is where k cos x is greatest, so that is the only value you need to test.'))
    return out

d3 = F.kind(DD, 'Second derivative', 'tp_inflection_xn_ln', 1930, 'Spec 7.1 with 7.4 (exact inflection of a power times a logarithm)')
@F.fam
def f_d3():
    out = []
    for n in (2, 3, 4, 5):
        s = R_(-1, n); i = R_(-(2 * n - 1), n * (n - 1)); f = lambda v: v ** n * log(v); near(f(exp(float(s))), -math.exp(-1) / n)
        h = 1e-4; v = exp(float(i)); near((f(v + h) - 2 * f(v) + f(v - h)) / h / h + 1, 1, 1e-4); g = lambda v: v ** (n - 2) * (n * (n - 1) * log(v) + 2 * n - 1); near((f(1.7 + h) - 2 * f(1.7) + f(1.7 - h)) / h / h, g(1.7), 1e-4)
        xp = lambda m: '' if m == 0 else 'x' if m == 1 else 'x^%d' % m
        e = lambda r: 'e^(%s)' % fr(r)
        q = 'The curve C has equation\ny = x^%d ln x   x > 0' % n
        parts = [('Find the exact coordinates of the stationary point of C.', [['M1', 'uses the product rule'], ['A1', 'dy/dx = %s(%d ln x + 1)' % (xp(n - 1), n)], ['M1', 'ln x = %s, as x > 0' % fr(s)], ['A1', '(%s, -1/(%de))' % (e(s), n)]]),
                 ('Show that\nd^2y/dx^2 = %s' % ('%d ln x + %d' % (n * (n - 1), 2 * n - 1) if n == 2 else '%s(%d ln x + %d)' % (xp(n - 2), n * (n - 1), 2 * n - 1)), [['A1*', 'uses the product rule on dy/dx and collects terms, with no errors seen']]),
                 ('Hence show that the stationary point is a minimum, and find the exact set of values of x for which C is convex.', [['B1', 'at the stationary point the bracket is %d > 0, so d^2y/dx^2 > 0 and it is a minimum' % n if n > 2 else 'at the stationary point d^2y/dx^2 = 2 > 0, so it is a minimum'], ['M1', '%d ln x + %d ≥ 0' % (n * (n - 1), 2 * n - 1)], ['A1', 'x ≥ %s' % e(i)]])]
        near(n * (n - 1) * float(s) + 2 * n - 1, n)
        out.append(d3(q, parts, 'Take out the power of x each time. It is positive for x > 0, so only the bracket with the logarithm can be zero or change sign.'))
    return out

# ================================================================ 1.9.1
def itr(g, x, n):
    xs = [x]
    for _ in range(n): xs.append(g(xs[-1]))
    return xs

n1 = F.kind(IT, 'Convergence and diagrams', 'tp_iter_limit_cubic', 1915, 'Spec 9.2 (the equation behind an iteration, and a start that fails)')
@F.fam
def f_n1():
    out = []
    for a, b, x1, bad in [(10, 3, 2, .2), (7, 2, 3, .25), (12, 5, 4, .4), (15, 4, 3, .25), (8, 3, 2, .3)]:
        g = lambda v: rt(a - b / v); xs = itr(g, x1, 80); L = xs[-1]; near(L ** 3 - a * L + b + 1, 1); assert a - b / bad < 0
        lo = b / a
        q = 'A sequence is defined by\nx_(n + 1) = √(%d - %d/(x_n))   x_1 = %d' % (a, b, x1)
        parts = [('Find the value of x_2 and the value of x_3, giving your answers to 4 decimal places.', [['M1', 'substitutes x_1 = %d' % x1], ['A1', 'x_2 = %s and x_3 = %s' % (dp(xs[1], 4), dp(xs[2], 4))]]),
                 ('The sequence converges to α. Show that α is a root of the equation\nx^3 - %dx + %d = 0\nand find α to 3 decimal places.' % (a, b), [['M1', 'α = √(%d - %d/α), so α^2 = %d - %d/α' % (a, b, a, b)], ['A1*', 'multiplies by α and rearranges, with no errors seen'], ['B1', 'α = %s' % dp(L, 3)]]),
                 ('Explain what happens when the same formula is used with x_1 = %g' % bad, [['B1', '%d - %d/%g = %g, which is negative and has no real square root, so x_2 does not exist' % (a, b, bad, round(a - b / bad, 4))]])]
        out.append(n1(q, parts, 'At the limit, x_n and x_(n + 1) are the same number. Replace both by α to find the equation that the iteration solves.'))
    return out

n2 = F.kind(IT, 'Fixed-point iteration', 'tp_iter_from_area', 1925, 'Spec 9.2 with 8.3 (an unknown limit found by iteration)')
@F.fam
def f_n2():
    out = []
    for k, x1 in [(10, 2), (6, 1.5), (20, 2.5), (15, 2), (12, 2)]:
        g = lambda v: log(k + 1 - v * v); xs = itr(g, x1, 200); al = xs[-1]; near(exp(al) + al * al, k + 1); near(quad(lambda v: exp(v) + 2 * v, 0, al), k); lo = math.floor(al * 10) / 10; h = lambda v: exp(v) + v * v - k - 1; assert h(lo) < 0 < h(lo + .1)
        q = 'The curve C has equation y = e^x + 2x\nThe region R is bounded by C, the coordinate axes and the line with equation x = α, where α > 0\nGiven that the area of R is %d' % k
        parts = [('show that α is a root of the equation x = ln(%d - x^2)' % (k + 1), [['M1', 'integrates: [e^x + x^2] with limits 0 and α'], ['A1', 'e^α + α^2 - 1 = %d' % k], ['A1*', 'e^α = %d - α^2, so α = ln(%d - α^2), with no errors seen' % (k + 1, k + 1)]]),
                 ('Show that α lies between %.1f and %.1f' % (lo, lo + .1), [['M1', 'h(x) = e^x + x^2 - %d, with h(%.1f) = %s and h(%.1f) = %s' % (k + 1, lo, wk(h(lo), 2), lo + .1, wk(h(lo + .1), 2))], ['A1', 'change of sign and h is continuous, so there is a root in this interval']]),
                 ('Use the iteration formula\nx_(n + 1) = ln(%d - x_n^2)\nwith x_1 = %g to find the value of x_2 to 4 decimal places and the value of α to 3 decimal places.' % (k + 1, x1), [['M1', 'substitutes x_1 = %g' % x1], ['A1', 'x_2 = %s' % dp(xs[1], 4)], ['A1', 'α = %s' % dp(al, 3)]])]
        out.append(n2(q, parts, 'The unknown is the top limit of the integral. Integrate first, substitute the limits, and only then rearrange. Do not forget that e^0 is 1.'))
    return out

# ================================================================ 1.10.4
LETT = ('a', 'b')
v1 = F.kind(VE, 'Triangles and angles', 'tp_vec_triangle_area', 1915, 'Spec 10.5 with 5.1 (an exact area in three dimensions)')
@F.fam
def f_v1():
    out = []
    for A, u, w in [((1, 2, -1), (2, 1, 2), (4, 0, 3)), ((2, -1, 3), (1, 2, 2), (2, 3, 6)), ((0, 1, 4), (2, -2, 1), (3, 0, 4)), ((3, 1, 0), (1, 2, -2), (4, 4, 2)), ((-1, 0, 2), (3, 4, 0), (2, 1, 2))]:
        A, u, w = map(sp.Matrix, (A, u, w)); Bp, C = A + u, A + w; ab, ac, bc = [sp.sqrt(v.dot(v)) for v in (u, w, w - u)]; cs = (ab ** 2 + ac ** 2 - bc ** 2) / (2 * ab * ac); near(float(cs), float(u.dot(w) / ab / ac)); ar = sp.simplify(ab * ac * sqrt(1 - cs ** 2) / 2); cr = u.cross(w); near(float(ar), rt(float(cr.dot(cr))) / 2); assert ab.is_integer and ac.is_integer
        D = A + w - u; ht = sp.radsimp(2 * ar / ac)
        q = NC + 'Relative to a fixed origin O, the points A, B and C have position vectors\n%s,   %s   and   %s\nrespectively.' % (vec(A), vec(Bp), vec(C))
        parts = [('Show that cos BAC = %s' % fr(cs), [['M1', 'finds vec(AB) = %s and vec(AC) = %s' % (vec(u), vec(w))], ['A1', '|vec(AB)| = %s, |vec(AC)| = %s and |vec(BC)| = %s' % (ab, ac, sd(bc))], ['A1*', 'uses the cosine rule: (%s + %s - %s)/(2 × %s × %s) = %s' % (ab ** 2, ac ** 2, bc ** 2, ab, ac, fr(cs))]]),
                 ('Hence find the exact area of triangle ABC.', [['M1', 'sin BAC = √(1 - (%s)^2)' % fr(cs)], ['A1', 'area = (1/2) × %s × %s × sin BAC = %s' % (ab, ac, sd(ar))]]),
                 ('Find the exact shortest distance from B to the line AC.', [['M1', '(1/2) × %s × h = %s' % (ac, sd(ar))], ['A1', 'h = %s' % sd(ht)]]),
                 ('The point D is such that ABCD is a parallelogram. Find the position vector of D.', [['M1', 'vec(OD) = vec(OA) + vec(BC)'], ['A1', vec(D)]])]
        out.append(v1(q, parts, 'There is no need for anything beyond lengths and the cosine rule. The shortest distance is a height of the triangle, so the area gives it. Check the order of the letters before you find D.'))
    return out

v2 = F.kind(VE, 'Triangles and angles', 'tp_vec_bisector', 1950, 'Spec 10.5 with 10.2 (the bisector of an angle, by a rhombus)')
@F.fam
def f_v2():
    out = []
    for a, b in [((1, 2, 2), (2, 3, 6)), ((2, 1, -2), (4, 4, 7)), ((2, 2, 1), (1, 4, 8)), ((1, -2, 2), (6, 2, 3)), ((3, 0, 4), (2, 1, 2))]:
        a, b = sp.Matrix(a), sp.Matrix(b); la, lb = int(sqrt(a.dot(a))), int(sqrt(b.dot(b))); c = lb * a + la * b; P = c / (la + lb)
        near(float(c.dot(a) / la), float(c.dot(b) / lb)); assert (P - a) * lb == (b - P) * la * 1 or sp.simplify((P - a) * lb - (b - P) * la) == sp.zeros(3, 1)
        g = math.gcd(la, lb); r = (la // g, lb // g)
        q = 'Relative to a fixed origin O, the point A has position vector a = %s and the point B has position vector b = %s' % (vec(a), vec(b))
        parts = [('Find |a| and |b|', [['B1', '|a| = %d and |b| = %d' % (la, lb)]]),
                 ('The point C is such that vec(OC) = %da + %db\nBy considering the lengths of %da and %db, prove that OC bisects angle AOB.' % (lb, la, lb, la), [['M1', '|%da| = %d and |%db| = %d' % (lb, la * lb, la, la * lb)], ['M1', 'these are the sides of a parallelogram with diagonal OC, and they are equal in length, so it is a rhombus'], ['A1', 'the diagonal of a rhombus bisects its angle, and %da and %db have the directions of OA and OB' % (lb, la)]]),
                 ('The line OC meets the line AB at the point P. Find the position vector of P, and the ratio AP : PB', [['M1', 'vec(OP) = μ(%da + %db), and the coefficients of a and b add up to 1 as P is on AB' % (lb, la)], ['A1', 'μ = 1/%d' % (la + lb)], ['A1', 'vec(OP) = %s' % ('(1/%d)(%s)' % (la + lb, vec(c)) if any((S(x) / (la + lb)).q > 1 for x in c) else vec(P))], ['A1', 'AP : PB = %d : %d' % r]])]
        out.append(v2(q, parts, 'Adding two vectors of the same length always gives the bisector, because they make a rhombus. The ratio AP : PB is the same as the ratio OA : OB, which is true for the bisector in any triangle.'))
    return out

v3 = F.kind(VE, 'Collinearity', 'tp_vec_midpoints_rhombus', 1935, 'Spec 10.5 (a general proof, then a condition on a constant)')
@F.fam
def f_v3():
    out = []; k = sp.symbols('k')
    for A, B, C, D in [((1, 0, 2), (0, 3, 1), (5, 4, 4), (4, 1, k)), ((2, 1, 0), (1, 1, 3), (4, 7, 3), (7, 4, k)), ((0, 0, 1), (2, 0, 1), (6, 2, 4), (4, 6, k)), ((1, 1, 1), (3, 0, 2), (3, 7, 4), (0, 2, k)), ((0, 2, -1), (1, 0, 2), (4, 8, 1), (3, 6, k))]:
        A, B, C, D = map(sp.Matrix, (A, B, C, D)); ac, bd = C - A, D - B; L = ac.dot(ac); e = sp.expand(bd.dot(bd) - L); ks = sorted(sp.solve(e, k))
        if not all(v.is_integer for v in ks) or len(ks) != 2: raise AssertionError((L, e, ks))
        M = [(A + B) / 2, (B + C) / 2, (C + D) / 2, (D + A) / 2]; assert sp.simplify(M[1] - M[0] - (M[2] - M[3])) == sp.zeros(3, 1)
        dt = vec(D.subs(k, 0)) + ' + kk'; bt = vec(bd.subs(k, 0)[:2] + [0]) + ' + (k - %d)k' % B[2]
        q = 'ABCD is a quadrilateral. Relative to a fixed origin O, the points A, B, C and D have position vectors a, b, c and d respectively. The points P, Q, R and S are the midpoints of AB, BC, CD and DA respectively.'
        parts = [('Prove that PQRS is a parallelogram.', [['M1', 'vec(PQ) = (1/2)(b + c) - (1/2)(a + b)'], ['A1', 'vec(PQ) = (1/2)(c - a) and vec(SR) = (1/2)(c - a)'], ['A1', 'PQ and SR are equal in length and parallel, so PQRS is a parallelogram']]),
                 ('In a particular case, the coordinates of the points are A(%s), B(%s), C(%s) and D(%s), where λ is a constant.\nGiven that PQRS is a rhombus, find the possible values of λ.' % tuple(', '.join('λ' if x == k else str(x) for x in p) for p in (A, B, C, D)), [['M1', 'adjacent sides are (1/2)vec(AC) and (1/2)vec(BD), so |vec(AC)| = |vec(BD)|'], ['A1', '|vec(AC)|^2 = %s' % L], ['M1', '%s + %s + (λ - %s)^2 = %s' % (bd[0] ** 2, bd[1] ** 2, B[2], L)], ['A1', 'λ = %s or λ = %s' % tuple(ks)]]),
                 ('State the condition on AC and BD for PQRS to be a rectangle.', [['B1', 'AC is perpendicular to BD']])]
        out.append(v3(q, parts, 'Each side of PQRS is half of a diagonal of ABCD, whatever the shape of ABCD. That one fact answers every part.'))
    return out
