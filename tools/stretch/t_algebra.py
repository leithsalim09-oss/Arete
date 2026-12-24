"""Stretch set: Algebra and functions (1.2.0 to 1.2.10)."""
from lib import *

T = Topic('algebra', 'Algebra and functions')
S = T.S
pi, sqrt, ln, e, m = mp.pi, mp.sqrt, mp.log, mp.e, mp.mpf


def c():
    f = lambda x: abs(x - 1) + abs(x - 4)
    def n(k):
        s = set()
        for A, B, lo, hi in ((-2, 5, -10 ** 9, 1), (0, 3, 1, 4), (2, -5, 4, 10 ** 9)):
            if A != k:
                x = m(B) / (k - A)
                if lo <= x <= hi: s.add(mp.nstr(x, 12))
        return len(s)
    for k, w in ((-5, 1), (-2, 0), (-1, 0), (.5, 0), (.75, 1), (.8, 2), (1.5, 2), (1.99, 2), (2, 1), (2.5, 1), (3, 1), (7, 1)): assert n(m(k)) == w, (k, n(m(k)))
    lo = [x / 1000 for x in range(-20000, 20000) if f(m(x) / 1000) < m(x) / 1000 + 1]; eq(lo[0], 2.001, 1e-3); eq(lo[-1], 5.999, 1e-3)
S(['1.2.6', '1.2.4', '1.2.3'], 'Two moduli and a turning line', '''f(x) = |x - 1| + |x - 4|, x in R''', [
 ('Sketch the graph of y = f(x), showing the coordinates of the points where the gradient changes.', '''
M1 f(x) = 5 - 2x for x < 1, 3 for 1 <= x <= 4, and 2x - 5 for x > 4
A1 a flat-bottomed V shape through (0, 5), with a horizontal section
A1 corners at (1, 3) and (4, 3)'''),
 ('Solve the inequality f(x) < x + 1', '''
M1 3 = x + 1 gives x = 2 on the flat section, and 2x - 5 = x + 1 gives x = 6 on the right-hand branch
A1 5 - 2x = x + 1 gives x = 4/3, which is not less than 1, so there is no solution on the left-hand branch
A1 2 < x < 6'''),
 ('The line with equation y = kx, where k is a constant, meets the graph of y = f(x) at exactly one point. Find all the possible values of k.', '''
M1 the line passes through O, and passes through the corner (4, 3) when k = 3/4
A1 k = 3/4 is a value: the line meets the graph only at that corner
M1 compares k with the branch gradients 2 and -2: when 3/4 < k < 2 the line also meets the right-hand branch, giving two points
A1 when k >= 2 it no longer meets the right-hand branch, leaving one point
A1 when k < -2 it meets only the left-hand branch, at x = 5/(k + 2)
A1 k = 3/4, k >= 2 or k < -2''')],
 'Three separate reasons give the answer, and the parallel cases k = 2 and k = -2 behave differently.', c)


def c():
    g = lambda x: (x * x + 3) / (x - 1)
    v = [g(m(i) / 1000 + m('.0003')) for i in range(-20000, 20000)]
    assert not [y for y in v if -2 < y < 6]
    w = [g(mp.sin(2 * pi * (i + m('.37')) / 5000)) for i in range(5000)]; assert max(w) <= -2; eq(max(w), -2, 1e-5)
    def n(k): return len([x for x in ((k + s * sqrt(k * k - 4 * (3 + k))) / 2 for s in (1, -1)) if x > 0]) if k * k - 4 * (3 + k) > 0 else 0
    for k, a in ((-10, 1), (-3.01, 1), (-3, 0), (-2.5, 0), (0, 0), (6.01, 2), (50, 2)): assert n(m(k)) == a, k
S(['1.2.2', '1.2.7', '1.2.4', '1.6.0'], 'The gap in a range', SHOW + '''f(x) = (x^2 + 3)/(x - 1), x in R, x != 1''', [
 ('By treating f(x) = k as a quadratic equation in x, find the range of f.', '''
M1 x^2 - kx + (k + 3) = 0
M1 real roots need k^2 - 4(k + 3) >= 0
A1 (k - 6)(k + 2) >= 0
A1 f(x) <= -2 or f(x) >= 6'''),
 ('Find the range of the function g(theta) = (sin^2 theta + 3)/(sin theta - 1), where sin theta != 1', '''
M1 g(theta) = f(s) with s = sin theta and -1 <= s < 1, so s - 1 < 0 and g(theta) < 0
A1 from (a), g(theta) <= -2, with equality when s = -1, which sin theta can be
A1 g(theta) <= -2, as g(theta) takes every value below -2 when s -> 1'''),
 ('Find the set of values of k for which the equation e^(2t) + 3 = k(e^t - 1) has exactly one real root t.', '''
M1 x = e^t > 0, so exactly one positive root of x^2 - kx + (k + 3) = 0 is needed (x = 1 is never a root, as 1 + 3 != 0)
M1 the graph of y = x^2 - kx + (k + 3) crosses the positive x-axis exactly once if it is below the axis at x = 0: k + 3 < 0
A1 k < -3
M1 equal positive roots need k = 6 or k = -2 from (a): k = 6 gives x = 3, but k = -2 gives x = -1
A1 at k = -3 the roots are 0 and -3, neither positive, so k = -3 is not included
A1 k < -3 or k = 6''')],
 'The same quadratic is read three ways. Swapping x for sin theta or e^t changes which roots are allowed.', c)


def c():
    import numpy as np
    def n(k, sq=False):
        p = [1, k - 2, 9 - 2 * k, -18]
        if sq: p = [1, 0, k - 2, 0, 9 - 2 * k, 0, -18]
        r = [z.real for z in np.roots(p) if abs(z.imag) < 1e-6]
        return len({round(float(v), 3) for v in r})
    for k in (-9, -6.6, -6.4, -6.1, 6.1, 9): assert n(k) == 3, k
    for k in (-6.5, -5, 0, 5.5): assert n(k) < 3, k
    for k in (-9, -6.6, -6.4, -6.1): assert n(k, True) == 6, k
    for k in (-6.5, -5, 0, 7, 20): assert n(k, True) < 6, k
    def low(k):
        r = [z.real for z in np.roots([1, k - 2, 9 - 2 * k, -18]) if abs(z.imag) < 1e-6]
        return n(k) == 3 and min(r) > 0 and min(math.log(v, 3) for v in r) > -1
    for k, a in ((-28, 0), (-27.4, 0), (-27.3, 1), (-10, 1), (-6.6, 1), (-6.5, 0), (-6.1, 1), (-5.9, 0), (6.1, 0), (30, 0)): assert low(k) == bool(a), k
S(['1.2.5', '1.2.2', '1.2.4', '1.6.4'], 'A factor for every k', SHOW + '''f(x) = x^3 + (k - 2)x^2 + (9 - 2k)x - 18, where k is a constant''', [
 ('Show that (x - 2) is a factor of f(x) for every value of k.', '''
M1 f(2) = 8 + 4(k - 2) + 2(9 - 2k) - 18
A1* = 8 + 4k - 8 + 18 - 4k - 18 = 0 for every value of k, so (x - 2) is a factor, cso'''),
 ('Find the set of values of k for which the equation f(x) = 0 has three distinct real roots.', '''
M1 f(x) = (x - 2)(x^2 + kx + 9)
M1 k^2 - 36 > 0
A1 k < -6 or k > 6
M1 x = 2 must not be a root of the quadratic: 4 + 2k + 9 = 0 gives k = -13/2
A1 k < -6 with k != -13/2, or k > 6'''),
 ('Hence find the set of values of k for which the equation f(x^2) = 0 has exactly 6 distinct real roots.', '''
M1 every root of f(x) = 0 must be positive, as each positive root gives two values of x and a negative root gives none
M1 the graph of y = x^2 + kx + 9 crosses the y-axis at 9 and has its line of symmetry at x = -k/2, so both of its roots are positive when k < 0 and both are negative when k > 0
A1 k < -6 with k != -13/2'''),
 ('Find the set of values of k for which the equation f(3^t) = 0 has three distinct real roots, all of which are greater than -1', '''
M1 t > -1 means 3^t > 1/3, so f(x) = 0 needs three distinct roots that are all greater than 1/3. The root x = 2 is one of them
M1 x^2 + kx + 9 must have two roots greater than 1/3, so it is positive when x = 1/3: 1/9 + k/3 + 9 > 0
A1 k > -82/3 (the line of symmetry x = -k/2 is to the right of x = 3 when k < -6, so this is enough)
A1 -82/3 < k < -6 with k != -13/2''')],
 'The discriminant is not enough: one value of k has to be removed because two of the roots become the same, and the last two parts depend on where the roots are.', c)


def c():
    f = lambda x: (x - 3) / (x + 1)
    for x in (m(5), m('.3'), m(-7)): eq(f(f(x)), (x + 3) / (1 - x)); eq(f(f(f(x))), x)
    x = m(5)
    for _ in range(2027): x = f(x)
    eq(x, -2)
    r = sorted(roots(lambda x: x + f(x) + f(f(x)), -9, 9)); assert len(r) == 3; eq(r[0], -3); eq(r[2], 3); assert abs(r[1]) < 1e-9
S(['1.2.7', '1.4.1', '1.2.5'], 'A function with period three', SHOW + '''f(x) = (x - 3)/(x + 1), x in R, x != 1, x != -1''', [
 ('Show that ff(x) = (x + 3)/(1 - x)', '''
M1 ff(x) = ((x - 3)/(x + 1) - 3)/((x - 3)/(x + 1) + 1) = (x - 3 - 3(x + 1))/(x - 3 + (x + 1))
A1* (-2x - 6)/(2x - 2) = (x + 3)/(1 - x), cso'''),
 ('Show that fff(x) = x, and hence write down f^-1(x).', '''
M1 fff(x) = f((x + 3)/(1 - x)) = (x + 3 - 3(1 - x))/(x + 3 + (1 - x))
A1 = 4x/4 = x
B1 f^-1(x) = ff(x) = (x + 3)/(1 - x)'''),
 ('A sequence is defined by u_1 = 5 and u_(n+1) = f(u_n). Find the value of u_2028', '''
M1 the sequence has order 3 and 2028 = 3 x 676, so u_2028 = u_3 = ff(5)
A1 8/(-4) = -2'''),
 ('Solve the equation x + f(x) + ff(x) = 0, and show that f maps the set of solutions onto itself.', '''
M1 x(x + 1)(x - 1) + (x - 3)(x - 1) - (x + 3)(x + 1) = 0
A1 x^3 - 9x = 0
A1 x = 0, x = 3 or x = -3
A1 f(0) = -3, f(-3) = 3 and f(3) = 0, so f maps {−3, 0, 3} onto itself'''),
 ('Prove that the graph of y = f(x) does not meet the line y = x', '''
M1 (x - 3)/(x + 1) = x gives x^2 + 3 = 0
A1 x^2 + 3 >= 3 > 0 for all real x, so there are no real roots and the graph never meets the line''')],
 'The inverse comes free from the cycle, and the cycle has to be used on a term number in the thousands.', c)


def c():
    sols = [(x, y) for x in range(-40, 41) for y in range(-40, 41) if x + y + x * y == 11 and x * x * y + x * y * y == 30]
    assert sorted(sols) == [(1, 5), (2, 3), (3, 2), (5, 1)]
    best = min((x + (11 - x) / (1 + x)) for x in (m(i) / 1000 for i in range(1, 11000))); eq(best, 4 * sqrt(3) - 2, 1e-6)
    pm = max(x * (11 - x) / (1 + x) for x in (m(i) / 1000 for i in range(1, 11000))); eq(pm, 13 - 4 * sqrt(3), 1e-6)
    for a, b in ((1, 1), (ln(3) / ln(2), ln(2) / ln(3)), (0, ln(5) / ln(3)), (ln(5) / ln(2), 0)):
        P, Q = m(2) ** a, m(3) ** b; eq(P + Q + P * Q, 11); eq(P * P * Q + P * Q * Q, 30)
S(['1.2.3', '1.2.2', '1.6.4', '1.2.0'], 'Sum and product', SHOW + '''The real numbers x and y satisfy the simultaneous equations
x + y + xy = 11
x^2 y + xy^2 = 30''', [
 ('By writing s = x + y and p = xy, find all the pairs (x, y).', '''
M1 s + p = 11 and sp = 30
A1 s = 5, p = 6 or s = 6, p = 5
M1 y = 5 - x gives x(5 - x) = 6, so x^2 - 5x + 6 = 0, and y = 6 - x gives x^2 - 6x + 5 = 0
A1 (2, 3), (3, 2), (1, 5) and (5, 1)'''),
 ('Hence solve the simultaneous equations\n2^a + 3^b + 2^a 3^b = 11\n4^a 3^b + 2^a 9^b = 30\ngiving any answers that are not integers as exact logarithms.', '''
M1 with x = 2^a and y = 3^b these are the equations in (a)
A1 (x, y) = (2, 3) gives a = 1, b = 1
A1 (3, 2) gives a = log_2 3, b = log_3 2
A1 (1, 5) gives a = 0, b = log_3 5, and (5, 1) gives a = log_2 5, b = 0'''),
 ('Suppose instead only that x and y are positive real numbers with x + y + xy = 11. Find the exact least possible value of x + y and the exact greatest possible value of xy.', '''
M1 y = s - x and xy = 11 - s give x^2 - sx + (11 - s) = 0, which has a real root x, so s^2 - 4(11 - s) >= 0
A1 s^2 + 4s - 44 >= 0
dM1 (s + 2)^2 >= 48 and s > 0, so s >= 4sqrt(3) - 2 (needs the M1 for the discriminant)
A1 least value of x + y is 4sqrt(3) - 2, when x = y
A1 xy = 11 - s, so its greatest value is 13 - 4sqrt(3)''')],
 'A quadratic is built whose roots are the unknowns, then its discriminant gives an exact bound.', c)


def c():
    f = lambda x: x ** 3 - 3 * x
    for x in (m('.7'), m(-3)): eq(2 * f(x - 2) + 5, 2 * x ** 3 - 12 * x ** 2 + 18 * x + 1); eq(f(x + 2) - 1, x ** 3 + 6 * x * x + 9 * x + 1)
    g = lambda k: len(roots(lambda x: 2 * x ** 3 - 12 * x ** 2 + 18 * x + 1 - k, -5, 9))
    assert [g(m(k)) for k in (.9, 1.1, 8.9, 9.1)] == [1, 3, 3, 1]
    r = sorted(roots(lambda x: x ** 3 + 6 * x * x + 9 * x + 1, -8, 5)); w = sorted(2 * mp.cos(a * pi / 9) - 2 for a in (1, 5, 7))
    for a, b in zip(r, w): eq(a, b)
S(['1.2.8', '1.2.6', '1.5.5', '1.5.6'], 'Every cubic is a moved cubic', SHOW + '''f(x) = x^3 - 3x, x in R''', [
 ('Show that 2x^3 - 12x^2 + 18x + 1 can be written as a f(x + b) + c, where a, b and c are integers to be found.', '''
B1 a = 2, from the x^3 terms
M1 x^2 terms: 6b = -12, so b = -2
A1 2f(x - 2) = 2(x^3 - 6x^2 + 12x - 8) - 6(x - 2) = 2x^3 - 12x^2 + 18x - 4
A1 c = 5, so it is 2f(x - 2) + 5'''),
 ('Hence describe a sequence of transformations that maps the graph of y = f(x) onto the graph of y = 2x^3 - 12x^2 + 18x + 1, and find the set of values of k for which 2x^3 - 12x^2 + 18x + 1 = k has three distinct real roots.', '''
B1 translation by 2 units in the positive x direction
B1 stretch parallel to the y-axis, scale factor 2, then translation by 5 units in the positive y direction, in that order
M1 f has turning points at (-1, 2) and (1, -2), which move to y = 2(2) + 5 and y = 2(-2) + 5
A1 1 < k < 9'''),
 ('Show that f(2 cos theta) = 2 cos 3theta', '''
M1 8 cos^3 theta - 6 cos theta = 2(4 cos^3 theta - 3 cos theta)
A1* cos 3theta = cos 2theta cos theta - sin 2theta sin theta = 4 cos^3 theta - 3 cos theta, so f(2 cos theta) = 2 cos 3theta, cso'''),
 ('Hence find, in exact form, the three real roots of x^3 + 6x^2 + 9x + 1 = 0', '''
M1 x^3 + 6x^2 + 9x + 1 = f(x + 2) - 1, so f(x + 2) = 1
M1 x + 2 = 2 cos theta gives cos 3theta = 1/2
A1 3theta = pi/3, 5pi/3, 7pi/3 for 0 <= theta <= pi
A1 x = 2 cos(pi/9) - 2, x = 2 cos(5pi/9) - 2 and x = 2 cos(7pi/9) - 2''')],
 'A cubic with no rational roots is solved exactly by moving it onto a triple-angle formula.', c)


def c():
    f = lambda x: (3 * x + 2) / (x * (x + 1) * (x + 2))
    s = m(0)
    for n in range(1, 301):
        s += f(m(n)); eq(s, 2 - m(1) / (n + 1) - m(2) / (n + 2))
        if n == 298: assert s <= 1.99
        if n == 299: assert s > 1.99
    eq(quad(f, 1, 2), ln(m(27) / 16))
S(['1.2.9', '1.4.2', '1.2.4', '1.8.5'], 'Terms that cancel in threes', SHOW + '''f(x) = (3x + 2)/(x(x + 1)(x + 2)), x > 0''', [
 ('Express f(x) in partial fractions.', '''
M1 3x + 2 = A(x + 1)(x + 2) + Bx(x + 2) + Cx(x + 1)
A1 two of A = 1, B = 1, C = -2
A1 f(x) = 1/x + 1/(x + 1) - 2/(x + 2)'''),
 ('By writing out the first few terms and the last few terms, show that\nsum_(r=1)^n f(r) = 2 - 1/(n + 1) - 2/(n + 2)', '''
M1 r = 1: 1 + 1/2 - 2/3; r = 2: 1/2 + 1/3 - 2/4; r = 3: 1/3 + 1/4 - 2/5; and so on to r = n: 1/n + 1/(n + 1) - 2/(n + 2)
A1 each of 1/3, 1/4, ..., 1/n appears with total coefficient 1 + 1 - 2 = 0
A1 what is left is 1 + 1/2 + 1/2 from the start and 1/(n + 1) - 2/(n + 1) - 2/(n + 2) from the end
A1* 2 - 1/(n + 1) - 2/(n + 2), cso'''),
 ('Find the least value of n for which this sum is greater than 1.99', '''
M1 1/(n + 1) + 2/(n + 2) < 0.01, so 100(3n + 4) < (n + 1)(n + 2)
A1 n^2 - 297n - 398 > 0
A1 n > 298.3..., so n = 299'''),
 ('Find the exact value of int_1^2 f(x) dx, giving your answer as a single logarithm.', '''
M1 [ln x + ln(x + 1) - 2 ln(x + 2)] from 1 to 2 = (ln 2 + ln 3 - 2 ln 4) - (ln 2 - 2 ln 3)
A1 ln(27/16)''')],
 'Three fractions overlap at once, so the leftovers at each end have to be tracked carefully.', c)


def c():
    s = sqrt(2); eq((3 - 2 * s) ** 2, 17 - 12 * s)
    r = roots(lambda x: x * x - 3 * x + 3 * s - 2, 0, 3); eq(r[0], s); eq(r[1], 3 - s)
    r = roots(lambda t: mp.power(4, t) + 3 * s - 3 * mp.power(2, t) - 2, -5, 5); eq(r[0], .5); eq(r[1], ln(3 - s) / ln(2))
    eq(quad(lambda x: 3 * x - x * x - 3 * s + 2, s, 3 - s), (99 - 70 * s) / 6)
S(['1.2.1', '1.2.2', '1.6.4', '1.8.2'], 'A quadratic with a surd in it', SHOW, [
 ('Find the two pairs of integers p and q such that (p + q sqrt(2))^2 = 17 - 12 sqrt(2)', '''
M1 p^2 + 2q^2 = 17 and 2pq = -12
A1 p = 3, q = -2
A1 p = -3, q = 2'''),
 ('Hence find the exact roots of the equation x^2 - 3x + 3 sqrt(2) - 2 = 0, giving each in its simplest form.', '''
M1 the discriminant is 9 - 4(3 sqrt(2) - 2) = 17 - 12 sqrt(2)
M1 x = (3 +/- (3 - 2 sqrt(2)))/2, using part (a)
A1 x = 3 - sqrt(2) and x = sqrt(2)'''),
 ('Solve the equation 4^t + 3 sqrt(2) = 3(2^t) + 2, giving your answers in exact form.', '''
M1 (2^t)^2 - 3(2^t) + 3 sqrt(2) - 2 = 0, so 2^t = sqrt(2) or 2^t = 3 - sqrt(2)
A1 t = 1/2 and t = log_2 (3 - sqrt(2)) oe, both possible as 3 - sqrt(2) > 0'''),
 ('Show that the area of the finite region bounded by the curve with equation y = 3x - x^2 and the line with equation y = 3 sqrt(2) - 2 is (99 - 70 sqrt(2))/6', '''
M1 ∫ (3x - x^2 - 3 sqrt(2) + 2) dx with limits sqrt(2) and 3 - sqrt(2), from part (b)
A1 (3/2)x^2 - (1/3)x^3 - (3 sqrt(2) - 2)x
dM1 uses both limits, with (3 - sqrt(2))^2 = 11 - 6 sqrt(2) and (3 - sqrt(2))^3 = 45 - 29 sqrt(2) (needs the M1 for the integral)
A1 27/2 - (31/3) sqrt(2) at the upper limit and -3 + (4/3) sqrt(2) at the lower limit
A1* 33/2 - (35/3) sqrt(2) = (99 - 70 sqrt(2))/6, cso''')],
 'The square root of a surd is needed inside the quadratic formula, and the exact roots then have to be carried through an integral.', c)


def c():
    k, D, cc = m(2), m(10), m(4)
    C = lambda v: k * v ** 3 * D / (v - cc)
    v = min((cc + m(i) / 1000 for i in range(1, 20000)), key=C); eq(v, 1.5 * cc, 1e-6); eq(C(v), 27 * k * cc ** 2 * D / 4, 1e-6)
    R = lambda v: k * v ** 3 * D / (v + cc); assert all(R(6 + m(i + 1) / 10) > R(6 + m(i) / 10) for i in range(200))
    eq(C(m(6)) / R(m(6)), 5)
    eq(min((cc + m(i) / 1000 for i in range(1, 9000)), key=lambda v: v ** 5 / (v - cc)), 1.25 * cc)
S(['1.2.10', '1.7.2', '1.7.3'], 'Against the current', '''A boat travels a fixed distance D km up a river, directly against a current of constant speed c km per hour.
The boat has speed v km per hour relative to the water, where v > c.
A model assumes that the boat uses fuel at a rate of kv^3 litres per hour, where k is a positive constant.''', [
 ('Show that, according to the model, the fuel used on the journey is F = (kDv^3)/(v - c) litres.', '''
M1 speed over the ground is v - c, so the time taken is D/(v - c) hours
A1* F = kv^3 x D/(v - c) = (kDv^3)/(v - c)'''),
 ('Show that F is least when v is 50% greater than the speed of the current, and find the least value of F in terms of k, D and c.', '''
M1 dF/dv = (kD(3v^2 (v - c) - v^3))/((v - c)^2)
A1 = kDv^2 (2v - 3c)/(v - c)^2
A1 dF/dv = 0 when v = 3c/2, with dF/dv < 0 for c < v < 3c/2 and dF/dv > 0 for v > 3c/2, so F is least there
M1 ((27/8)kDc^3)/(c/2)
A1 (27/4)kDc^2'''),
 ('The boat returns the same distance with the current behind it. For safety it must have v >= 3c/2 on this journey as well. Show that the least fuel it can use on the return journey is exactly one fifth of the least fuel for the outward journey.', '''
M1 here F = (kDv^3)/(v + c), with dF/dv = kDv^2 (2v + 3c)/(v + c)^2
A1 this is positive for all v > 0, so F is least at the smallest allowed speed, v = 3c/2
A1* ((27/8)kDc^3)/(5c/2) = (27/20)kDc^2, which is one fifth of (27/4)kDc^2'''),
 ('Give one reason why the model may not be suitable when v is only slightly greater than c.', '''
B1 it predicts fuel use growing without limit as v -> c, because the journey time becomes infinite. A real boat could not run for that long, and the current is not exactly constant'''),
 ('''In a refined model the boat uses fuel at a rate of kv^n litres per hour, where n is a constant and n > 1
Find, in terms of n and c, the value of v for which the fuel used against the current is least. Given that this speed is only 25% greater than the speed of the current, find the value of n.''', '''
M1 dF/dv = (kD(nv^(n-1) (v - c) - v^n))/((v - c)^2) = 0, so n(v - c) = v
A1 v = nc/(n - 1), and dF/dv changes from negative to positive there
A1 n/(n - 1) = 5/4, so n = 5''')],
 'There are almost no numbers, the return journey has no turning point, and at the end even the power is a letter.', c)


def c():
    k = m(2)
    for cc in (m(3), m('3.5')):
        n = len(roots(lambda x: k - x * x * (cc - x), .001, 20)); assert n == (2 if 4 * cc ** 3 > 27 * k else 0), (cc, n)
    cc = (27 * k / 4) ** (m(1) / 3)
    for x, y in ((2 * cc / 3, cc / 3), (-cc / 3, 4 * cc / 3)): eq(k / x ** 2, y); eq(cc - x, y)
    p = m('1.3'); g = -2 * k / p ** 3; A = p - (k / p ** 2) / g; B = k / p ** 2 - g * p; eq(A, 3 * p / 2); eq(B, 3 * k / p ** 2); eq(A * B / 2, 9 * k / (4 * p))
S(['1.2.6', '1.7.2', '1.2.4', '1.2.5'], 'A line and an inverse square', SHOW + '''The curve C has equation y = k/x^2, x != 0, where k is a positive constant.
The line l has equation y = c - x, where c is a positive constant.''', [
 ('Show that l meets C at exactly one point with x < 0', '''
M1 the x-coordinates satisfy x^2 (c - x) = k. Let h(x) = cx^2 - x^3
A1 for x < 0, h'(x) = 2cx - 3x^2 < 0, so h is decreasing, falling from very large values to 0 at x = 0
A1 so h(x) takes the positive value k exactly once for x < 0'''),
 ('Find, in terms of k, the set of values of c for which l meets C at three distinct points.', '''
M1 for x > 0, h'(x) = x(2c - 3x) = 0 at x = 2c/3
A1 the greatest value of h for x > 0 is 4c^3/27
M1 two more points are needed, so 4c^3/27 > k
A1 c > (27k/4)^(1/3) oe'''),
 ('Given that l is a tangent to C, find, in terms of c only, the coordinates of the point where l touches C and of the point where l meets C again.', '''
B1 it touches at (2c/3, c/3)
M1 x^3 - cx^2 + k = (x - 2c/3)^2 (x - r), and comparing the x^2 terms gives -c = -4c/3 - r, so r = -c/3
A1 (-c/3, 4c/3)'''),
 ('The tangent to C at the point P, where x = p and p > 0, meets the x-axis at A and the y-axis at B. Show that P divides AB in the same ratio for every value of p, and state the ratio AP : PB.', '''
M1 y - k/p^2 = -(2k/p^3)(x - p)
A1 A is (3p/2, 0) and B is (0, 3k/p^2)
A1 the x-coordinates 3p/2, p, 0 are in steps of p/2 and p, so AP : PB = 1 : 2 whatever the value of p''')],
 'Two letters throughout, and the number of intersections has to be argued from a graph you invent yourself.', c)
