"""Grade fill 9 (27 Dec 2026): new kinds at grade B for the 20 Pure topics that could not fill three 40 mark B papers in a row once papers
stopped going above the grade being worked towards. Each uses one signposted method (docs/mock-bank/b-twins.md) and is a kind the topic did not
have at B. Answers are found with sympy or by scanning for roots. See docs/mock-bank/grade-fill.md."""
import math
from sympy import Rational as R_, S, symbols, sqrt, binomial, diff, integrate, expand, log, exp, solve, sin, cos, tan, pi, simplify, gcd, factor
from fillkit import Fill, NC, quad, near, dp, sf, wk, fr, pfr, degs, roots_of, same, sd, P, poly_tight

F = Fill(); RATE = F.RATE; register = F.register
x, t = symbols('x t', real=True)
PR, IQ, PF, CI, SC, ID, EQ, TC, EX = '1.1.0 Methods of proof', '1.2.4 Inequalities', '1.2.9 Partial fractions', '1.3.1 Circles', '1.5.0 Sine and cosine rules, radians', '1.5.4 Identities', '1.5.6 Solving trig equations', '1.5.8 Trig in context', '1.6.4 Exponential equations'
FP, CP, IM, DE, FT, PI_, DS, LR, IT, TR, NC_ = '1.7.0 First principles, second derivative', '1.7.3 Chain, product, quotient', '1.7.4 Implicit and parametric', '1.7.5 Constructing differential equations', '1.8.0 Fundamental theorem', '1.8.5 Partial fractions in integration', '1.8.6 Differential equations', '1.9.0 Locating roots', '1.9.1 Iteration', '1.9.3 Trapezium rule', '1.9.4 Numerical methods in context'

def py(*co, v='x'):
    """a polynomial from its coefficients, highest power first"""
    n = len(co) - 1
    return poly_tight([(c, '' if n - i == 0 else v if n - i == 1 else '%s^%d' % (v, n - i)) for i, c in enumerate(co) if c != 0])
def sg(c, body=''):
    """' + 3x' or ' - x'"""
    a = abs(S(c)); return ' %s %s%s' % ('-' if c < 0 else '+', '' if a == 1 and body else pfr(a) if body and a.q > 1 else fr(a), body)
def wt(v, n=4):
    """a working value to n significant figures, with no zeros left at the end"""
    w = wk(v, n); return w.rstrip('0').rstrip('.') if '.' in w else w
def ln_(k, a):
    """k ln a with no 1 in front"""
    return ('' if k == 1 else '-' if k == -1 else pfr(k) if S(k).q > 1 and k > 0 else fr(k) + ' ') + 'ln ' + str(a) if S(k).q == 1 else '%s ln %s' % (pfr(k), a)

# ================================================================ 1.1.0
a1 = F.kind(PR, 'Proof by contradiction', 'fj_contra_integers', 1620, 'Spec 1.1 (contradiction with a common factor)')
@F.fam
def f_a1():
    out = []
    for a, b, c in [(15, 10, 1), (12, 18, 4), (21, 14, 3), (8, 20, 6), (9, 24, 5), (25, 35, 12)]:
        g = math.gcd(a, b); assert c % g
        out.append(a1('Prove by contradiction that there are no integers p and q such that\n%dp + %dq = %d' % (a, b, c),
                      [['B1', 'assumes that there are integers p and q such that %dp + %dq = %d' % (a, b, c)], ['M1', 'divides by %d, giving %dp + %dq = %s' % (g, a // g, b // g, fr(R_(c, g)))],
                       ['A1', 'the left-hand side is an integer but the right-hand side is not. This is a contradiction, so there are no such integers p and q']],
                      'Start by assuming the opposite of what you want to prove. Then look for a common factor of the two coefficients, because it makes one side a whole number and the other side a fraction.'))
    return out

a2 = F.kind(PR, 'Proof by contradiction', 'fj_contra_parity', 1660, 'Spec 1.1 (contradiction with odd and even numbers)')
@F.fam
def f_a2():
    out = []
    D = [('n^2 is even', 'n is even', 'odd', 'n = 2k + 1', 'n^2 = 4k^2 + 4k + 1 = 2(2k^2 + 2k) + 1', 'n^2 is odd', lambda n: n * n % 2 == 0, lambda n: n % 2 == 0),
         ('n^2 is odd', 'n is odd', 'even', 'n = 2k', 'n^2 = 4k^2 = 2(2k^2)', 'n^2 is even', lambda n: n * n % 2 == 1, lambda n: n % 2 == 1),
         ('5n + 2 is odd', 'n is odd', 'even', 'n = 2k', '5n + 2 = 10k + 2 = 2(5k + 1)', '5n + 2 is even', lambda n: (5 * n + 2) % 2 == 1, lambda n: n % 2 == 1),
         ('3n + 7 is even', 'n is odd', 'even', 'n = 2k', '3n + 7 = 6k + 7 = 2(3k + 3) + 1', '3n + 7 is odd', lambda n: (3 * n + 7) % 2 == 0, lambda n: n % 2 == 1),
         ('n^3 is even', 'n is even', 'odd', 'n = 2k + 1', 'n^3 = 8k^3 + 12k^2 + 6k + 1 = 2(4k^3 + 6k^2 + 3k) + 1', 'n^3 is odd', lambda n: n ** 3 % 2 == 0, lambda n: n % 2 == 0),
         ('n^2 + 4n is odd', 'n is odd', 'even', 'n = 2k', 'n^2 + 4n = 4k^2 + 8k = 2(2k^2 + 4k)', 'n^2 + 4n is even', lambda n: (n * n + 4 * n) % 2 == 1, lambda n: n % 2 == 1)]
    for giv, want, opp, sub, work, con, f, g in D:
        assert all(g(n) for n in range(1, 60) if f(n))
        out.append(a2('Given that n is a positive integer, prove by contradiction that if %s then %s.' % (giv, want),
                      [['B1', 'assumes that %s and that n is %s' % (giv, opp)], ['M1', 'writes %s for an integer k and substitutes' % sub], ['A1', work], ['A1', 'so %s, which contradicts the statement that %s. Therefore %s' % (con, giv, want)]],
                      'The assumption keeps the first statement and reverses the second one. Write the odd or even number with k, and show that the first statement becomes false.'))
    return out

a3 = F.kind(PR, 'Proof by deduction', 'fj_deduce_positive', 1600, 'Spec 1.1 with 2.3 (completing the square in a proof)')
@F.fam
def f_a3():
    out = []
    for p, q, nm in [(3, 11, 'Amir'), (4, 21, 'Beth'), (5, 28, 'Carl'), (2, 9, 'Dina'), (6, 41, 'Eli'), (1, 8, 'Fay')]:
        m = q - p * p; assert m > 0
        out.append(a3('%s is asked to prove that %s is positive for all real values of x.\n%s substitutes x = 1, x = 2 and x = 3 and gets a positive answer each time.' % (nm, py(1, -2 * p, q), nm),
                      [('Explain why this is not a proof.', [['B1', 'only three values of x have been tested, and the statement is about all real values of x']]),
                       ('Write %s in the form (x + a)^2 + b, where a and b are constants.' % py(1, -2 * p, q), [['M1', '(x - %d)^2 + ...' % p], ['A1', '(x - %d)^2 + %d' % (p, m)]]),
                       ('Hence prove the statement.', [['M1', '(x - %d)^2 ≥ 0 for all real x' % p], ['A1', 'so %s ≥ %d > 0 for all real x' % (py(1, -2 * p, q), m)]])],
                      'Checking a few values never proves a statement about all numbers. A square cannot be negative, so completing the square gives a proof for every x at once.'))
    return out

# ================================================================ 1.2.4
b1 = F.kind(IQ, 'Quadratic inequalities', 'fj_ineq_discriminant', 1650, 'Spec 2.5 with 2.3 (a discriminant that leads to an inequality in k)')
@F.fam
def f_b1():
    out = []; k = symbols('k')
    for a, c, two in [(1, 4, 1), (1, 9, 0), (2, 8, 1), (3, 12, 0), (4, 9, 1), (1, 25, 0)]:
        r = 2 * sqrt(a * c); assert r.is_integer
        q = 'The equation\n%s + kx + %d = 0\nwhere k is a constant, has %s.' % (py(a, 0, 0), c, 'two distinct real roots' if two else 'no real roots')
        rel = '>' if two else '<'
        out.append(b1(q, [('Show that k^2 - %d %s 0' % (4 * a * c, rel), [['M1', 'uses b^2 - 4ac with a = %d, b = k and c = %d' % (a, c)], ['A1*', 'k^2 - 4 × %d × %d %s 0, so k^2 - %d %s 0' % (a, c, rel, 4 * a * c, rel)]]),
                          ('Hence find the set of possible values of k.', [['M1', 'finds the critical values k = ±%d' % r], ['A1', 'k < -%d or k > %d' % (r, r) if two else '-%d < k < %d' % (r, r)]])],
                      'Two distinct real roots need a positive discriminant, and no real roots need a negative one. The answer is outside the critical values for "greater than" and between them for "less than".'))
    return out

b2 = F.kind(IQ, 'Combined inequalities', 'fj_ineq_region', 1640, 'Spec 2.5 (a region defined with inequalities)')
@F.fam
def f_b2():
    out = []
    for p, q, m in [(-1, 3, 1), (-2, 2, 1), (1, 4, 2), (-3, 1, -1), (0, 5, 2), (-1, 4, -1)]:
        # curve y = x^2 + bx + c, line y = mx + d, meeting at x = p and x = q
        d = {(-1, 3): 4, (-2, 2): 5, (1, 4): 1, (-3, 1): 6, (0, 5): 3, (-1, 4): 7}[p, q]; b = m - p - q; c = d + p * q
        assert expand((x - p) * (x - q) - (x ** 2 + b * x + c - m * x - d)) == 0
        cu, li = py(1, b, c), py(m, d)
        out.append(b2('The curve C has equation y = %s\nThe line l has equation y = %s' % (cu, li),
                      [('Use algebra to find the coordinates of the points where C and l meet.', [['M1', '%s = %s, so %s = 0' % (cu, li, py(1, -p - q, p * q))], ['A1', 'x = %d and x = %d' % (p, q)], ['A1', '(%d, %d) and (%d, %d)' % (p, m * p + d, q, m * q + d)]]),
                       ('The finite region R is bounded by C and l.\nUse inequalities to define R, including its boundary.', [['M1', 'one of y ≥ %s or y ≤ %s' % (cu, li)], ['A1', 'y ≥ %s and y ≤ %s' % (cu, li)]])],
                      'The curve is U shaped, so the closed region is above the curve and below the line. Use ≥ and ≤ because the boundary is included.'))
    return out

b3 = F.kind(IQ, 'Rational inequalities', 'fj_ineq_reciprocal', 1680, 'Spec 2.5 (a fraction with x in the denominator)')
@F.fam
def f_b3():
    out = []
    for a, p, c in [(6, 2, 3), (12, 1, 4), (10, 3, 2), (8, 5, 4), (15, 4, 5), (9, 1, 3)]:
        r = p + R_(a, c); assert r.is_integer
        assert all((R_(a) / (R_(v, 10) - p) > c) == (p < R_(v, 10) < r) for v in range(-100, 150) if R_(v, 10) != p)
        out.append(b3('Consider the inequality\n%d/(x - %d) > %d     x ≠ %d' % (a, p, c, p),
                      [('Explain why it is wrong to multiply both sides by (x - %d) and to keep the sign > for all values of x.' % p, [['B1', 'x - %d is negative when x < %d, and the sign must be reversed when multiplying by a negative number' % (p, p)]]),
                       ('By multiplying both sides by (x - %d)^2, find the set of values of x that satisfy the inequality.' % p, [['M1', '%d(x - %d) > %d(x - %d)^2' % (a, p, c, p)], ['M1', 'takes out the factor (x - %d), or expands and solves a quadratic' % p], ['A1', 'critical values x = %d and x = %d' % (p, r)], ['A1', '%d < x < %d' % (p, r)]])],
                      'A square is never negative, so multiplying by (x - %d)^2 keeps the direction of the inequality. Then solve it as a quadratic inequality.' % p))
    return out

# ================================================================ 1.2.9
c1 = F.kind(PF, 'Improper fractions', 'fj_pf_improper', 1640, 'Spec 2.10 with 2.6 (a constant and two partial fractions)')
@F.fam
def f_c1():
    out = []
    for A, B, C, p, q in [(2, 3, -1, -1, 2), (1, 4, 2, 1, -3), (3, -2, 5, 2, -2), (2, 5, 1, -4, 1), (4, 1, -3, 3, -1), (1, -3, 6, -2, 5)]:
        num = expand(A * (x - p) * (x - q) + B * (x - q) + C * (x - p)); n = [num.coeff(x, i) for i in (2, 1, 0)]
        fp, fq = '(%s)' % py(1, -p), '(%s)' % py(1, -q)
        out.append(c1('f(x) = (%s)/(%s%s)\nGiven that\nf(x) = A + B/%s + C/%s\nwhere A, B and C are constants,' % (py(*n), fp, fq, fp, fq),
                      [('state the value of A', [['B1', 'A = %d' % A]]), ('find the value of B and the value of C.', [['M1', '%s = A%s%s + B%s + C%s' % (py(*n), fp, fq, fq, fp)], ['M1', 'substitutes x = %d or x = %d, or compares coefficients' % (p, q)], ['A1', 'B = %d' % B], ['A1', 'C = %d' % C]])],
                      'The top and the bottom have the same degree, so there is a constant as well as the two fractions. The constant is the ratio of the x^2 coefficients.'))
    return out

c2 = F.kind(PF, 'Linear factors', 'fj_pf_gradient', 1660, 'Spec 2.10 with 7.4 (partial fractions, then a derivative)')
@F.fam
def f_c2():
    out = []
    for A, a, B, b, x0 in [(3, 1, 2, 2, 0), (4, 2, -1, 1, 0), (2, 1, 5, 5, 0), (6, 2, 1, -1, 2), (5, -2, 2, 1, 3), (4, 4, 3, -1, 2)]:
        f = A / (x + a) + B / (x + b); n = expand(A * (x + b) + B * (x + a)); g = diff(f, x).subs(x, x0); u, v = '(%s)' % py(1, a), '(%s)' % py(1, b)
        d = lambda K, w: '%s%d/%s^2' % ('-' if K > 0 else '+ ', abs(K), w)
        second = ' - %d/%s^2' % (B, v) if B > 0 else ' + %d/%s^2' % (-B, v)
        out.append(c2('f(x) = (%s)/(%s%s)' % (py(n.coeff(x, 1), n.coeff(x, 0)), u, v),
                      [('Express f(x) in partial fractions.', [['M1', '%s = P%s + Q%s and substitutes a value of x' % (py(n.coeff(x, 1), n.coeff(x, 0)), v, u)], ['A1', 'one of the constants %d or %d' % (A, B)], ['A1', '%d/%s %s %d/%s' % (A, u, '-' if B < 0 else '+', abs(B), v)]]),
                       ('Hence find the value of f\'(%d).' % x0, [['M1', 'writes each fraction as a power of -1 and differentiates'], ['A1', '-%d/%s^2%s' % (A, u, second)], ['A1', "f'(%d) = %s" % (x0, fr(g))]])],
                      'Two simple fractions are much easier to differentiate than the quotient. The derivative of 1/(x + a) is -1/(x + a)^2.'))
    return out

c3 = F.kind(PF, 'Repeated factors', 'fj_pf_x_squared', 1670, 'Spec 2.10 (x as the repeated factor)')
@F.fam
def f_c3():
    out = []
    for A, B, C, a, b in [(2, 3, 1, 1, 1), (-1, 4, 5, 1, 2), (3, -2, 1, 1, -1), (1, 5, -4, 2, 1), (-2, 1, 6, 2, -1), (4, -3, 2, 1, 3)]:
        L = a * x + b; n = expand(A * x * L + B * L + C * x ** 2); w = '(%s)' % py(a, b); co = [n.coeff(x, i) for i in (2, 1, 0)]
        out.append(c3('Given that\n(%s)/(x^2%s) = A/x + B/x^2 + C/%s\nwhere A, B and C are constants, find the values of A, B and C.' % (py(*co), w, w),
                      [['M1', '%s = Ax%s + B%s + Cx^2' % (py(*co), w, w)], ['A1', 'x = 0 gives B = %d' % B], ['M1', 'substitutes x = %s, or compares coefficients' % fr(R_(-b, a))], ['A1', 'A = %d and C = %d' % (A, C)]],
                      'The factor x is repeated, so both A/x and B/x^2 are needed. Using x = 0 gives B at once.'))
    return out

# ================================================================ 1.3.1
d1 = F.kind(CI, 'Equation of a circle', 'fj_circ_diameter', 1610, 'Spec 3.2 (the ends of a diameter and the angle in a semicircle)')
@F.fam
def f_d1():
    out = []
    for (cx, cy), (u, v), (m, n) in [((1, 2), (3, 4), (4, -3)), ((3, -1), (6, 8), (8, 6)), ((-2, 5), (5, 12), (12, -5)), ((4, 1), (1, 7), (7, 1)), ((0, -3), (2, 9), (9, 2)), ((-1, -4), (4, 7), (7, -4))]:
        r2 = u * u + v * v; assert r2 == m * m + n * n; A, B, C_ = (cx - u, cy - v), (cx + u, cy + v), (cx + m, cy + n)
        assert (A[0] - C_[0]) * (B[0] - C_[0]) + (A[1] - C_[1]) * (B[1] - C_[1]) == 0
        eq = '(%s)^2 + (%s)^2 = %d' % (py(1, -cx), py(1, -cy, v='y'), r2); eq = eq.replace('(x)^2', 'x^2')
        out.append(d1('The points A(%d, %d) and B(%d, %d) are the ends of a diameter of the circle C.' % (A + B),
                      [('Find the coordinates of the centre of C.', [['B1', '(%d, %d)' % (cx, cy)]]),
                       ('Find an equation for C.', [['M1', 'radius^2 = %d^2 + %d^2 = %d' % (u, v, r2)], ['A1', eq]]),
                       ('Show that the point D(%d, %d) lies on C.' % C_, [['B1', 'substitutes to get (%d)^2 + (%d)^2 = %d' % (m, n, r2)]]),
                       ('State the size of angle ADB, giving a reason.', [['B1', '90°, because the angle in a semicircle is a right angle']])],
                      'The centre is the midpoint of a diameter. The radius is the distance from the centre to one end, not the whole length AB.'))
    return out

d2 = F.kind(CI, 'Circles meeting lines and curves', 'fj_circ_chord', 1660, 'Spec 3.2 with 2.4 (where a line crosses a circle, and the length of the chord)')
@F.fam
def f_d2():
    out = []
    for a, b, p, q, m in [(1, 2, 1, 5, 1), (3, 0, 0, 2, 2), (-1, 1, -4, 2, 1), (2, -1, 0, 6, -1), (0, 4, -1, 3, 3), (5, 2, 2, 4, -2)]:
        # points on the line y = mx + c with x = p and x = q, at the same distance from (a, b)
        mx = R_(p + q, 2); c = b - m * mx + (a - mx) / S(m); 
        y1, y2 = m * p + c, m * q + c; r2 = (p - a) ** 2 + (y1 - b) ** 2; assert r2 == (q - a) ** 2 + (y2 - b) ** 2
        if S(c).q > 1: continue
        L2 = (q - p) ** 2 + (y2 - y1) ** 2; eq = ('(%s)^2 + (%s)^2 = %d' % (py(1, -a), py(1, -b, v='y'), r2)).replace('(x)^2', 'x^2').replace('(y)^2', 'y^2')
        k = 1 + m * m
        out.append(d2('A circle has equation %s\nThe line with equation y = %s cuts the circle at the points P and Q.' % (eq, py(m, c)),
                      [('Use algebra to find the coordinates of P and Q.', [['M1', 'substitutes y = %s into the equation of the circle' % py(m, c)], ['A1', '%s = 0' % py(k, -k * (p + q), k * p * q) + (', or %s = 0' % py(1, -p - q, p * q) if k > 1 else '')], ['M1', 'solves to get x = %d and x = %d' % (p, q)], ['A1', '(%d, %d) and (%d, %d)' % (p, y1, q, y2)]]),
                       ('Find the exact length of PQ.', [['M1', '√((%d)^2 + (%d)^2)' % (q - p, y2 - y1)], ['A1', sd(sqrt(L2))]])],
                      'Replace y in the circle with the expression from the line, so that only x is left. Each x value then goes back into the line, not the circle.'))
    assert len(out) >= 5, len(out); return out

# ================================================================ 1.5.0
rad = math.radians
e1 = F.kind(SC, 'Sine and cosine rules', 'fj_sine_two_angles', 1650, 'Spec 5.1 (the two angles given by the sine rule)')
@F.fam
def f_e1():
    out = []
    for AB, AC, B in [(9, 7, 42), (12, 8, 33), (10, 6, 31), (15, 11, 40), (8, 5, 34), (14, 9, 37)]:
        s = AB * math.sin(rad(B)) / AC; assert s < 1; C1 = math.degrees(math.asin(s)); C2 = 180 - C1; assert C2 + B < 180; A1_, A2_ = 180 - B - C1, 180 - B - C2; bc = AC * math.sin(rad(A2_)) / math.sin(rad(B))
        near(AB * AB, AC * AC + bc * bc - 2 * AC * bc * math.cos(rad(C2)))
        out.append(e1('In triangle ABC, AB = %d cm, AC = %d cm and angle ABC = %d°' % (AB, AC, B),
                      [('Find the two possible values of angle ACB, giving your answers to one decimal place.', [['M1', '(sin C)/%d = (sin %d°)/%d' % (AB, B, AC)], ['A1', dp(C1, 1) + '°'], ['A1ft', dp(C2, 1) + '°']]),
                       ('Given that angle ACB is obtuse, find the length of BC, giving your answer to 3 significant figures.', [['M1', 'angle BAC = 180° - %d° - %s° = %s°, and then BC/(sin A) = %d/(sin %d°)' % (B, dp(C2, 1), dp(A2_, 1), AC, B)], ['A1', sf(bc) + ' cm']])],
                      'The calculator gives only the acute angle. The other possible angle is 180° minus this, because both have the same sine.'))
    return out

e2 = F.kind(SC, 'Sine and cosine rules', 'fj_cosine_area', 1600, 'Spec 5.1 (an angle from three sides, then an area)')
@F.fam
def f_e2():
    out = []
    for a, b, c, pl in [(7, 8, 11, 'garden'), (9, 5, 12, 'field'), (6, 10, 13, 'flower bed'), (8, 11, 9, 'car park'), (14, 9, 10, 'lawn'), (12, 7, 15, 'playground')]:
        cs = R_(a * a + b * b - c * c, 2 * a * b); th = math.acos(cs); ar = .5 * a * b * math.sin(th); s = (a + b + c) / 2; near(ar, math.sqrt(s * (s - a) * (s - b) * (s - c)))
        out.append(e2('A %s is in the shape of a triangle PQR, where PQ = %d m, QR = %d m and PR = %d m.' % (pl, a, b, c),
                      [('Show that cos PQR = %s' % fr(cs), [['M1', '(%d^2 + %d^2 - %d^2)/(2 × %d × %d)' % (a, b, c, a, b)], ['A1*', '%d/%d = %s' % (a * a + b * b - c * c, 2 * a * b, fr(cs))]]),
                       ('Hence find the area of the %s, giving your answer to 3 significant figures.' % pl, [['M1', 'angle PQR = %s°, or sin PQR = %s' % (wk(math.degrees(th), 4), wk(math.sin(th), 4))], ['M1', '1/2 × %d × %d × sin PQR' % (a, b)], ['A1', sf(ar) + ' m^2']])],
                      'The angle at Q is opposite the side PR, so PR is the side that is subtracted in the cosine rule. The area then uses the two sides that meet at Q.'))
    return out

e3 = F.kind(SC, 'Sectors with other shapes', 'fj_segment', 1660, 'Spec 5.1 (the area and the perimeter of a segment)')
@F.fam
def f_e3():
    out = []
    for r, th in [(6, 1.2), (8, .9), (5, 1.4), (10, .7), (12, 1.1), (9, 1.3)]:
        ar = .5 * r * r * (th - math.sin(th)); ch = 2 * r * math.sin(th / 2); pe = r * th + ch
        out.append(e3('The points A and B lie on a circle with centre O and radius %d cm. Angle AOB = %s radians.\nThe chord AB divides the circle into two segments.' % (r, th),
                      [('Find the area of the smaller segment, giving your answer to 3 significant figures.', [['M1', 'sector: 1/2 × %d^2 × %s = %s' % (r, th, wt(.5 * r * r * th, 4))], ['M1', 'subtracts the triangle: 1/2 × %d^2 × sin %s = %s' % (r, th, wt(.5 * r * r * math.sin(th), 4))], ['A1', sf(ar) + ' cm^2']]),
                       ('Find the perimeter of the smaller segment, giving your answer to 3 significant figures.', [['B1', 'arc AB = %s cm' % wt(r * th, 4)], ['M1', 'chord AB = 2 × %d × sin %s, or uses the cosine rule' % (r, wt(th / 2, 3))], ['A1', sf(pe) + ' cm']])],
                      'A segment is a sector with the triangle taken away. Its edge is made from the arc and the chord, not the two radii. Keep the calculator in radians.'))
    return out

# ================================================================ 1.5.4
IDS = [('(1 - cos^2 θ)/(sin θ cos θ) = tan θ', [['M1', 'replaces 1 - cos^2 θ with sin^2 θ'], ['M1', 'cancels sin θ to get (sin θ)/(cos θ)'], ['A1*', '= tan θ, with no errors seen']], lambda a: ((1 - math.cos(a) ** 2) / math.sin(a) / math.cos(a), math.tan(a))),
       ('sec θ - cos θ = sin θ tan θ', [['M1', '1/(cos θ) - cos θ = (1 - cos^2 θ)/(cos θ)'], ['M1', 'replaces 1 - cos^2 θ with sin^2 θ'], ['A1*', 'sin θ × (sin θ)/(cos θ) = sin θ tan θ, with no errors seen']], lambda a: (1 / math.cos(a) - math.cos(a), math.sin(a) * math.tan(a))),
       ('tan θ + cot θ = sec θ cosec θ', [['M1', '(sin θ)/(cos θ) + (cos θ)/(sin θ)'], ['M1', '(sin^2 θ + cos^2 θ)/(sin θ cos θ) = 1/(sin θ cos θ)'], ['A1*', '= sec θ cosec θ, with no errors seen']], lambda a: (math.tan(a) + 1 / math.tan(a), 1 / math.sin(a) / math.cos(a))),
       ('(1 + tan^2 θ)cos^2 θ = 1', [['M1', 'replaces 1 + tan^2 θ with sec^2 θ'], ['M1', 'writes sec^2 θ as 1/(cos^2 θ)'], ['A1*', '= 1, with no errors seen']], lambda a: ((1 + math.tan(a) ** 2) * math.cos(a) ** 2, 1)),
       ('(sec θ - 1)(sec θ + 1) = tan^2 θ', [['M1', 'expands to get sec^2 θ - 1'], ['M1', 'uses 1 + tan^2 θ = sec^2 θ'], ['A1*', '= tan^2 θ, with no errors seen']], lambda a: (1 / math.cos(a) ** 2 - 1, math.tan(a) ** 2)),
       ('cosec θ - sin θ = cos θ cot θ', [['M1', '1/(sin θ) - sin θ = (1 - sin^2 θ)/(sin θ)'], ['M1', 'replaces 1 - sin^2 θ with cos^2 θ'], ['A1*', 'cos θ × (cos θ)/(sin θ) = cos θ cot θ, with no errors seen']], lambda a: (1 / math.sin(a) - math.sin(a), math.cos(a) / math.tan(a))),
       ('cos^4 θ - sin^4 θ = 2cos^2 θ - 1', [['M1', '(cos^2 θ - sin^2 θ)(cos^2 θ + sin^2 θ)'], ['M1', 'uses sin^2 θ + cos^2 θ = 1 and replaces sin^2 θ with 1 - cos^2 θ'], ['A1*', '= 2cos^2 θ - 1, with no errors seen']], lambda a: (math.cos(a) ** 4 - math.sin(a) ** 4, 2 * math.cos(a) ** 2 - 1)),
       ('(cos^2 θ)/(1 - sin θ) = 1 + sin θ', [['M1', 'replaces cos^2 θ with 1 - sin^2 θ'], ['M1', 'factorises to (1 - sin θ)(1 + sin θ) and cancels'], ['A1*', '= 1 + sin θ, with no errors seen']], lambda a: (math.cos(a) ** 2 / (1 - math.sin(a)), 1 + math.sin(a)))]
g1 = F.kind(ID, 'Proving identities', 'fj_id_prove_two', 1640, 'Spec 5.5 (two short proofs, each with one standard identity)')
@F.fam
def f_g1():
    out = []
    for _, _, f in IDS:
        for a in (.4, 1.1, 2.3): near(*f(a))
    for i, j in [(0, 4), (1, 7), (2, 3), (5, 6), (7, 2), (4, 1)]:
        out.append(g1('Prove each of the following identities, for all values of θ for which both sides are defined.', [(IDS[i][0], IDS[i][1]), (IDS[j][0], IDS[j][1])],
                      'Start from one side only and work towards the other. Change sec, cosec, cot and tan into sin and cos if no identity can be seen.'))
    return out

g2 = F.kind(ID, 'Using identities to solve', 'fj_id_sum_product', 1670, 'Spec 5.5 (the square of sin θ + cos θ)')
@F.fam
def f_g2():
    out = []
    for a, b, c in [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29), (12, 35, 37)]:
        s = R_(a + b, c); p = R_(a * b, c * c); d2_ = 1 - 2 * p; near(float(d2_), ((b - a) / c) ** 2)
        out.append(g2('The angle θ is acute.',
                      [('Show that (sin θ + cos θ)^2 = 1 + 2 sin θ cos θ', [['B1*', 'expands to sin^2 θ + 2 sin θ cos θ + cos^2 θ and uses sin^2 θ + cos^2 θ = 1']]),
                       ('Given that sin θ + cos θ = %s, find the exact value of sin θ cos θ' % fr(s), [['M1', '%s = 1 + 2 sin θ cos θ' % fr(s * s)], ['A1', fr(p)]]),
                       ('Given also that sin θ < cos θ, find the exact value of cos θ - sin θ', [['M1', '(cos θ - sin θ)^2 = 1 - 2 sin θ cos θ = %s' % fr(d2_)], ['A1', '%s, as cos θ > sin θ' % fr(R_(b - a, c))]])],
                      'Squaring the sum turns it into something that uses sin^2 θ + cos^2 θ = 1. The same step works for the difference, with a minus sign.'))
    return out

# ================================================================ 1.5.6
h1 = F.kind(EQ, 'Double angle equations', 'fj_trig_double_cancel', 1660, 'Spec 5.6 with 5.7 (a double angle, and a solution lost by dividing)')
@F.fam
def f_h1():
    out = []
    for k, l, nm in [(3, 2, 'sin'), (2, 1, 'cos'), (5, 4, 'sin'), (4, 1, 'cos'), (3, 5, 'cos'), (4, 3, 'sin')]:
        # k sin 2x = l sin x -> cos x = l/2k ; k sin 2x = l cos x -> sin x = l/2k
        v = R_(l, 2 * k); f = lambda d: k * math.sin(2 * rad(d)) - l * (math.sin(rad(d)) if nm == 'sin' else math.cos(rad(d)))
        z = math.degrees(math.acos(v) if nm == 'sin' else math.asin(v)); extra = [0, 180] if nm == 'sin' else [90, 270]; main = [z, 360 - z] if nm == 'sin' else [z, 180 - z]
        for d in extra + main: near(f(d) + 1, 1, 1e-9)
        assert len(roots_of(f, -.05, 359.95)) == 4; ot = 'cos' if nm == 'sin' else 'sin'; L_ = '' if l == 1 else str(l)
        out.append(h1('A student solves the equation %d sin 2x = %s%s x for 0 ≤ x < 360°\nThe first two lines of the working are\nLine 1: %d sin x cos x = %s%s x\nLine 2: %d %s x = %d' % (k, L_ + (' ' if L_ else ''), nm, 2 * k, L_ + (' ' if L_ else ''), nm, 2 * k, ot, l),
                      [('Explain the mistake that has been made in line 2.', [['B1', 'the student has divided by %s x, which can be 0, so some solutions are lost' % nm]]),
                       ('Solve the equation for 0 ≤ x < 360°, giving your answers to one decimal place where appropriate.', [['M1', '%s x(%d %s x - %d) = 0' % (nm, 2 * k, ot, l)], ['A1', '%s x = 0 gives x = %d° and %d°' % (nm, *extra)], ['M1', '%s x = %s' % (ot, fr(v))], ['A1', 'x = %s' % degs(main)]])],
                      'Never divide by something that can be zero. Take everything to one side and factorise, so that both factors give solutions.'))
    return out

h2 = F.kind(EQ, 'Counting solutions', 'fj_trig_shifted', 1620, 'Spec 5.7 (a multiple of x and a shift inside the bracket)')
@F.fam
def f_h2():
    out = []
    for fn, k, sh, a, b, hi in [('sin', 2, -30, 4, 3, 180), ('cos', 2, 40, 5, 2, 180), ('tan', 2, -20, 1, 3, 180), ('sin', 3, 15, 5, 4, 120), ('cos', 3, -45, 3, 1, 120), ('tan', 3, 10, 2, 5, 120)]:
        tr = {'sin': math.sin, 'cos': math.cos, 'tan': math.tan}[fn]; inv = {'sin': math.asin, 'cos': math.acos, 'tan': math.atan}[fn]; al = math.degrees(inv(b / a))
        base = {'sin': [al, 180 - al], 'cos': [al, -al], 'tan': [al, al + 180]}[fn]
        lo_, hi_ = sh, k * hi + sh; ins = sorted({round(v + 360 * n, 9) for v in base for n in range(-2, 4) if lo_ <= v + 360 * n < hi_}); xs = [(v - sh) / k for v in ins]
        g = lambda d: a * tr(rad(k * d + sh)) - b
        for d in xs: near(g(d) + 1, 1, 1e-6)
        if fn != 'tan': same(sorted(roots_of(g, -1e-6, hi - 1e-6)), xs, 1e-3)
        arg = '%dx %s %d°' % (k, '-' if sh < 0 else '+', abs(sh)); A = '' if a == 1 else '%d ' % a
        out.append(h2('Solve, for 0 ≤ x < %d°, the equation\n%s%s(%s) = %d\ngiving your answers to one decimal place.' % (hi, A, fn, arg, b),
                      [['M1', '%s(%s) = %s, so one value of %s is %s°' % (fn, arg, fr(R_(b, a)), arg, dp(al, 1))], ['M1', 'uses the range %d° ≤ %s < %d° to find a second value' % (lo_, arg, hi_)], ['A1', '%s = %s' % (arg, degs(ins))], ['A1', 'x = %s' % degs(xs)]],
                      'Change the range as well as the equation, so that you know how many angles to list. Undo the shift and the multiple only at the very end.'))
    return out

h3 = F.kind(EQ, 'Harmonic form and compound angles', 'fj_trig_r_form', 1680, 'Spec 5.6 with 5.7 (the R form, then hence solve)')
@F.fam
def f_h3():
    out = []
    for a, b, c in [(3, 4, 2), (5, 12, 6), (8, 6, 5), (12, 5, 4), (15, 8, 10), (7, 24, 15)]:
        R = int(math.hypot(a, b)); al = math.degrees(math.atan2(b, a)); w = math.degrees(math.acos(c / R)); xs = sorted([(al + w) % 360, (al - w) % 360]); g = lambda d: a * math.cos(rad(d)) + b * math.sin(rad(d)) - c
        same(sorted(roots_of(g, 0, 360)), xs, 1e-3)
        out.append(h3('f(x) = %d cos x + %d sin x' % (a, b),
                      [('Express f(x) in the form R cos(x - α), where R > 0 and 0 < α < 90°. Give the value of α to 2 decimal places.', [['B1', 'R = %d' % R], ['M1', 'tan α = %s' % fr(R_(b, a))], ['A1', 'α = %s°' % dp(al, 2)]]),
                       ('Hence solve, for 0 ≤ x < 360°, the equation f(x) = %d, giving your answers to one decimal place.' % c, [['M1', 'cos(x - %s°) = %s' % (dp(al, 2), fr(R_(c, R)))], ['A1', 'one correct answer'], ['A1', 'x = %s' % degs(xs)]])],
                      'The R form changes two trig functions into one, so the equation has only one place where x appears. Remember the negative angle from the inverse cosine.'))
    return out

# ================================================================ 1.5.8
i1 = F.kind(TC, 'Periodic models', 'fj_ctx_daylight', 1650, 'Spec 5.9 (a yearly model, read and then solved)')
@F.fam
def f_i1():
    out = []
    for town, m, a, w, lim in [('Leeds', 12, 5, 1, 15), ('Truro', 12, 4, 1, 14), ('Oslo', 12, 6, 1, 16), ('Inverness', 12, 5.5, 1, 9), ('Paris', 12, 3.5, 1, 10), ('Bergen', 12, 6.5, 1, 8)]:
        g = lambda d: m + a * math.sin(rad(d)) - lim; rs = sorted(roots_of(g, 0, 360)); assert len(rs) == 2; up = lim > m; days = rs[1] - rs[0]; s = (lim - m) / a
        n = 60; hv = m + a * math.sin(rad(n))
        out.append(i1('The number of hours of daylight, H, in %s is modelled by the equation\nH = %d + %s sin(t)°     0 ≤ t ≤ 360\nwhere t is the number of days after 21 March.' % (town, m, a),
                      [('Find the greatest number of hours of daylight given by the model, and the value of t when it happens.', [['B1', '%s hours' % (('%.1f' % (m + a)).replace('.0', ''))], ['B1', 't = 90']]),
                       ('Use the model to find the number of hours of daylight when t = %d. Give your answer to one decimal place.' % n, [['B1', '%s hours' % dp(hv, 1)]]),
                       ('Find the values of t for which there are exactly %d hours of daylight. Give your answers to the nearest whole number.' % lim, [['M1', 'sin(t)° = %s' % fr(R_(str(lim - m)) / R_(str(a)))], ['A1', 't = %s' % dp(rs[0], 0)], ['A1', 't = %s' % dp(rs[1], 0)]])],
                      'The greatest value of a sine is 1, so it adds the whole of %s. Two different days have the same amount of daylight, so look for two angles.' % a))
    return out

i2 = F.kind(TC, 'Harmonic form in context', 'fj_ctx_r_form', 1690, 'Spec 5.6 with 5.9 (the R form used for a greatest value and its time)')
@F.fam
def f_i2():
    out = []
    for m, a, b, w, st in [(15, 3, 4, 15, 'The temperature, θ °C, in a greenhouse, t hours after 8 am, is modelled by the equation\nθ = '), (20, 5, 12, 30, 'The height, θ metres, of a carriage on a ride, t minutes after it starts, is modelled by the equation\nθ = '), (40, 8, 6, 15, 'The number of cars, θ, in a small car park, t hours after 6 am, is modelled by the equation\nθ = '),
                           (9, 4, 3, 30, 'The depth, θ metres, of water at a pier, t hours after midnight, is modelled by the equation\nθ = '), (30, 12, 5, 20, 'The speed, θ km per hour, of the wind on a mountain, t hours after noon, is modelled by the equation\nθ = '), (60, 15, 8, 10, 'The sound level, θ decibels, in a factory, t minutes after 9 am, is modelled by the equation\nθ = ')]:
        R = int(math.hypot(a, b)); al = math.degrees(math.atan2(b, a)); T = (90 - al) / w; f = lambda u: m + a * math.sin(rad(w * u)) + b * math.cos(rad(w * u)); near(f(T), m + R); assert all(f(T) >= f(u / 50) for u in range(0, 1200)); sub = 't minutes' if 't minutes' in st else 't hours'
        out.append(i2(st + '%d + %d sin(%dt)° + %d cos(%dt)°' % (m, a, w, b, w),
                      [('Express %d sin(%dt)° + %d cos(%dt)° in the form R sin(%dt + α)°, where R > 0 and 0 < α < 90. Give the value of α to 2 decimal places.' % (a, w, b, w, w), [['B1', 'R = %d' % R], ['M1', 'tan α° = %s' % fr(R_(b, a))], ['A1', 'α = %s' % dp(al, 2)]]),
                       ('State the greatest value of θ given by the model.', [['B1ft', '%d + %d = %d' % (m, R, m + R)]]),
                       ('Find the first value of t for which θ takes this greatest value. Give your answer to 2 decimal places.', [['M1', '%dt + %s = 90' % (w, dp(al, 2))], ['A1', 't = %s' % dp(T, 2)]])],
                      'The greatest value of R sin(...) is R, and it happens when the bracket is 90°. The number in front of the model is added on afterwards.'))
    return out

# ================================================================ 1.6.4
j1 = F.kind(EX, 'Equations with e', 'fj_exp_quadratic', 1640, 'Spec 6.4 with 2.3 (a quadratic in e^x)')
@F.fam
def f_j1():
    out = []
    for p, q in [(2, 3), (3, 4), (2, 7), (5, -2), (6, -1), (3, 5)]:
        co = (1, -p - q, p * q); eq = 'e^(2x)' + sg(co[1], 'e^x') + sg(co[2])
        for v in (p, q):
            if v > 0: near(math.exp(2 * math.log(v)) + co[1] * v + co[2] + 1, 1)
        last = ['A1', 'x = ln %d and x = ln %d' % (p, q)] if q > 0 else ['A1', 'x = ln %d only' % p]
        parts = [('Using the substitution u = e^x, show that the equation can be written as %s = 0' % py(*co, v='u'), [['B1*', 'uses e^(2x) = (e^x)^2 = u^2']]), ('Hence find the exact solution%s of the equation.' % ('s' if q > 0 else ''), [['M1', '%s = 0' % ('(u - %d)(%s)' % (p, py(1, -q, v='u')))], ['A1', 'e^x = %d or e^x = %d' % (p, q)], last])]
        if q < 0: parts.append(('Explain why the equation has only one solution.', [['B1', 'e^x is always positive, so e^x = %d is not possible' % q]]))
        else: parts.append(('Write the sum of the two solutions as a single logarithm.', [['B1', 'ln %d + ln %d = ln %d' % (p, q, p * q)]]))
        out.append(j1('Consider the equation\n%s = 0' % eq, parts, 'The power 2x is the square of e^x, which gives an ordinary quadratic. Solve it, reject any value of e^x that is not positive, and only then take logarithms.'))
    return out

j2 = F.kind(EX, 'Equations with e', 'fj_exp_curves_meet', 1650, 'Spec 6.4 (where two exponential curves cross)')
@F.fam
def f_j2():
    out = []
    for a, m, b, n, in [(2, 1, 16, -2), (3, 2, 24, -1), (1, 3, 25, 1), (5, 1, 10, -1), (4, 1, 36, -1), (2, 4, 18, 2)]:
        d = m - n; r = b // a; X = math.log(r) / d; near(a * math.exp(m * X), b * math.exp(n * X)); yv = a * R_(1) * S(r) ** R_(m, d)
        pw = lambda c: 'e^x' if c == 1 else 'e^(%sx)' % ('-' if c == -1 else c); ex = simplify(S(r) ** R_(1, d))
        xt = 'ln %s' % ex if ex.is_integer else '1/%d ln %d' % (d, r); near(float(yv), a * math.exp(m * X)); yt = sd(yv) if simplify(yv).is_rational or d == 2 else '%d × %d^(%s)' % (a, r, fr(R_(m, d)))
        out.append(j2('The curve C_1 has equation y = %s%s\nThe curve C_2 has equation y = %s%s\nThe curves meet at the point P.' % ('' if a == 1 else a, pw(m), b, pw(n)),
                      [('Show that, at P, %s = %d' % ('e^(%dx)' % d, r), [['M1', '%s%s = %d%s' % ('' if a == 1 else a, pw(m), b, pw(n))], ['A1*', 'divides by %s%s to get e^(%dx) = %d' % ('' if a == 1 else '%d and by ' % a, pw(n), d, r)]]),
                       ('Hence find the exact coordinates of P.', [['M1', '%dx = ln %d' % (d, r)], ['A1', 'x = %s' % xt], ['A1', 'y = %s' % yt]])],
                      'Bring the two exponentials together before taking logarithms. Dividing powers of e subtracts the indices.'))
    return out

# ================================================================ 1.7.0
k1 = F.kind(FP, 'First principles', 'fj_fp_two_terms', 1650, 'Spec 7.1 (first principles with two terms, then a gradient)')
@F.fam
def f_k1():
    out = []
    for a, b, x0 in [(3, -5, 2), (2, 7, -1), (4, -3, 1), (1, 6, -4), (5, -2, 3), (-2, 9, 2)]:
        f = py(a, b, 0); g = py(2 * a, b)
        out.append(k1('The curve C has equation y = %s' % f,
                      [('Use differentiation from first principles to show that dy/dx = %s' % g, [['M1', '(%s(x + h)^2%s(x + h) - (%s))/h' % (py(a) if a != 1 else '', sg(b, ''), f)], ['M1', 'expands and simplifies the numerator to %s' % poly_tight([(2 * a, 'xh'), (a, 'h^2'), (b, 'h')])], ['A1', '%s' % poly_tight([(2 * a, 'x'), (a, 'h'), (b, '')])], ['A1*', 'as h → 0 the gradient tends to %s, so dy/dx = %s' % (g, g)]]),
                       ('Hence find the gradient of C at the point where x = %d' % x0, [['B1', str(2 * a * x0 + b)]])],
                      'Every term without h must cancel, or something has gone wrong in the expansion. Divide by h first, and only then let h tend to 0.'))
    return out

k2 = F.kind(FP, 'Second derivative', 'fj_second_inflection', 1640, 'Spec 7.1 (the second derivative, a point of inflection and where a curve is concave)')
@F.fam
def f_k2():
    out = []
    for a, b, c, d in [(1, -6, 5, 2), (1, 3, -4, 1), (2, -12, 7, 0), (1, -9, 20, -3), (-1, 6, 1, 4), (2, 6, -3, 5)]:
        f = a * x ** 3 + b * x ** 2 + c * x + d; X = R_(-b, 3 * a); Y = f.subs(x, X); assert X.is_integer; d2_ = diff(f, x, 2); assert d2_.subs(x, X) == 0
        out.append(k2('The curve C has equation y = %s' % py(a, b, c, d),
                      [('Find d^2y/dx^2', [['M1', 'dy/dx = %s' % py(3 * a, 2 * b, c)], ['A1', 'd^2y/dx^2 = %s' % py(6 * a, 2 * b)]]),
                       ('Find the coordinates of the point of inflection of C.', [['M1', '%s = 0' % py(6 * a, 2 * b)], ['A1', '(%s, %s)' % (fr(X), fr(Y))]]),
                       ('State the range of values of x for which C is concave.', [['B1ft', 'x %s %s, where d^2y/dx^2 < 0' % ('<' if a > 0 else '>', fr(X))]])],
                      'The second derivative is zero at a point of inflection, and it changes sign there. A curve is concave where the second derivative is negative.'))
    return out

# ================================================================ 1.7.3
l1 = F.kind(CP, 'Product rule', 'fj_prod_exp', 1660, 'Spec 7.4 with 7.3 (the product rule and the stationary points)')
@F.fam
def f_l1():
    out = []
    for a, b, k in [(2, -1, 2), (1, -2, 1), (1, 3, 1), (1, -4, 2), (3, 2, 1), (1, 5, -1)]:
        f = (a * x + b) * exp(k * x); X = R_(-b, a) - R_(1, k); fx = simplify(diff(f, x) / exp(k * x)); assert simplify(fx - (k * a * x + k * b + a)) == 0 and fx.subs(x, X) == 0
        e = 'e^x' if k == 1 else 'e^(%sx)' % ('-' if k == -1 else k); co = a * X + b; pw = S(k * X); et = '' if pw == 0 else 'e' if pw == 1 else 'e^%s' % fr(pw) if pw.q == 1 and pw > 0 else 'e^(%s)' % fr(pw)
        cv = S(co); yt = ('-' if cv == -1 else '' if cv == 1 else fr(cv) if cv.q == 1 else ('-' if cv < 0 else '') + pfr(abs(cv))) + et if et else fr(cv); near(float(f.subs(x, X)), float(cv) * math.exp(float(pw)))
        d2_ = float(diff(f, x, 2).subs(x, X)); assert abs(d2_) > 1e-6
        out.append(l1('The curve C has equation y = (%s)%s' % (py(a, b), e),
                      [('Show that dy/dx = %s%s' % ('(%s)' % py(k * a, k * b + a) if k * b + a else py(k * a, 0), e), [['M1', 'uses the product rule: %s%s%s(%s)%s' % ('' if a == 1 else a, e, ' + ' if k > 0 else ' - ', py(a, b), e) if abs(k) == 1 else 'uses the product rule: %s%s + %d(%s)%s' % ('' if a == 1 else a, e, k, py(a, b), e)], ['A1', 'both terms are correct'], ['A1*', 'takes out the factor %s, with no errors seen' % e]]),
                       ('Hence find the exact coordinates of the stationary point of C.', [['M1', '%s = 0, as %s cannot be 0' % (py(k * a, k * b + a), e)], ['A1', 'x = %s' % fr(X)], ['A1', 'y = %s' % yt]])],
                      'Differentiate the exponential with its power kept, and then take it out as a factor. An exponential is never zero, so only the bracket can be.'))
    return out

l2 = F.kind(CP, 'Chain rule', 'fj_chain_tangent', 1610, 'Spec 7.4 with 7.3 (the chain rule, then a tangent)')
@F.fam
def f_l2():
    out = []
    for a, b, n, x0 in [(4, 1, R_(1, 2), 2), (2, -3, 4, 1), (3, 1, R_(1, 2), 5), (5, -4, 3, 1), (2, 1, -1, 1), (2, 5, R_(1, 2), 2)]:
        f = (a * x + b) ** n; y0 = f.subs(x, x0); m = diff(f, x).subs(x, x0); c = y0 - m * x0; L_ = py(a, b)
        ft = '√(%s)' % L_ if n == R_(1, 2) else '1/(%s)' % L_ if n == -1 else '(%s)^%d' % (L_, n)
        dt = '%s/√(%s)' % (fr(R_(a, 2)), L_) if n == R_(1, 2) and a % 2 == 0 else '%d/(2√(%s))' % (a, L_) if n == R_(1, 2) else '-%d/(%s)^2' % (a, L_) if n == -1 else '%d(%s)^%d' % (n * a, L_, n - 1)
        q_ = m.q * c.q // math.gcd(m.q, c.q); A, B, C_ = -m * q_, S(q_), -c * q_
        if A < 0: A, B, C_ = -A, -B, -C_
        eqn = poly_tight([(A, 'x'), (B, 'y')] + ([(C_, '')] if C_ else [])) + ' = 0'
        out.append(l2('The curve C has equation y = %s\nThe point P on C has x coordinate %d' % (ft, x0),
                      [('Find dy/dx', [['M1', 'uses the chain rule: a multiple of (%s)^%s' % (L_, ('(%s)' % fr(n - 1)) if n != 4 and n != 3 else str(n - 1))], ['A1', dt]]),
                       ('Find an equation of the tangent to C at P, giving your answer in the form ax + by + c = 0, where a, b and c are integers.', [['B1', 'y = %s at P' % fr(y0)], ['M1', 'gradient %s, and y - %s = %s(x - %d)' % (fr(m), fr(y0), '(%s)' % fr(m), x0)], ['A1', eqn]])],
                      'Differentiate the outside power and then multiply by the derivative of the bracket. The tangent needs a point and a gradient, so find the y coordinate too.'))
    return out

# ================================================================ 1.7.4
m1 = F.kind(IM, 'Parametric differentiation', 'fj_param_tangent_poly', 1620, 'Spec 7.5 (a tangent from algebraic parametric equations)')
@F.fam
def f_m1():
    out = []
    for X, Y, t0 in [((1, 0, 1), (1, 0, -2, 0), 2), ((1, 0, -3), (1, 0, 2, 0), 1), ((2, 0, 0), (1, 0, -4, 0), 2), ((1, 2, 0), (1, 0, 0, -1), 1), ((1, 0, 2), (2, 0, -3, 1), -1), ((3, 0, -1), (1, 0, 6, 0), 1)]:
        fx, fy = sum(c * t ** (2 - i) for i, c in enumerate(X)), sum(c * t ** (3 - i) for i, c in enumerate(Y)); dx, dy = expand(diff(fx, t)), expand(diff(fy, t)); m = R_(dy.subs(t, t0), dx.subs(t, t0)); x0, y0 = fx.subs(t, t0), fy.subs(t, t0); c = y0 - m * x0
        cf = lambda e, n: [e.coeff(t, i) for i in range(n, -1, -1)]; mt = '' if m == 1 else '-' if m == -1 else '%s' % (fr(m) if m.q == 1 else pfr(m))
        out.append(m1('The curve C has parametric equations\nx = %s     y = %s' % (py(*X, v='t'), py(*Y, v='t')),
                      [('Find dy/dx in terms of t.', [['M1', '(dy/dt)/(dx/dt) with dy/dt = %s and dx/dt = %s' % (py(*cf(dy, 2), v='t'), py(*cf(dx, 1), v='t'))], ['A1', '(%s)/(%s)' % (py(*cf(dy, 2), v='t'), py(*cf(dx, 1), v='t'))]]),
                       ('Find an equation of the tangent to C at the point where t = %d. Give your answer in the form y = mx + c.' % t0, [['B1', 'the point is (%s, %s)' % (fr(x0), fr(y0))], ['M1', 'gradient %s, used with the point' % fr(m)], ['A1', 'y = %sx%s' % (mt, sg(c) if c else '')]])],
                      'Divide dy/dt by dx/dt, not the other way round. Put t into x and y to get the point, and into dy/dx to get the gradient.'))
    return out

m2 = F.kind(IM, 'Implicit differentiation', 'fj_implicit_normal', 1650, 'Spec 7.5 (a gradient at a point and the normal)')
@F.fam
def f_m2():
    out = []; X, Y = symbols('X Y')
    for a, b, c, p, q in [(1, 1, 1, 1, 2), (2, 1, -1, 1, 3), (1, 2, 3, 2, 1), (3, 1, 2, 1, 1), (1, 1, -4, 3, 1), (2, 3, 1, 1, -2)]:
        # ax^3 + by^2 + cx = k
        e = a * X ** 3 + b * Y ** 2 + c * X; k = e.subs({X: p, Y: q}); m = R_(-diff(e, X).subs({X: p, Y: q}), diff(e, Y).subs({X: p, Y: q}))
        if m == 0: continue
        n = -1 / m; cc = q - n * p; q_ = n.q * cc.q // math.gcd(n.q, cc.q); A, B, C_ = -n * q_, S(q_), -cc * q_
        if A < 0: A, B, C_ = -A, -B, -C_
        assert A * p + B * q + C_ == 0
        out.append(m2('The curve C has equation %s = %d' % (poly_tight([(a, 'x^3'), (b, 'y^2'), (c, 'x')]), k),
                      [('Verify that the point P(%d, %d) lies on C.' % (p, q), [['B1', 'substitutes to get %d%s%s = %d' % (a * p ** 3, sg(b * q * q), sg(c * p), k)]]),
                       ('Find the value of dy/dx at P.', [['M1', 'differentiates y^2 to get 2y dy/dx'], ['A1', '%s%s = 0' % (poly_tight([(3 * a, 'x^2'), (2 * b, 'y')]) + ' dy/dx', sg(c))], ['A1', fr(m)]]),
                       ('Find an equation of the normal to C at P. Give your answer in the form ax + by + c = 0, where a, b and c are integers.', [['M1', 'uses the gradient %s' % fr(n)], ['A1', poly_tight([(A, 'x'), (B, 'y')] + ([(C_, '')] if C_ else [])) + ' = 0']])],
                      'Each y term gives an extra dy/dx. Put the numbers in as soon as you have differentiated, because you only need the gradient at P.'))
    assert len(out) == 6, len(out); return out

# ================================================================ 1.7.5
n1 = F.kind(DE, 'Connected rates in differential equations', 'fj_rate_cube', 1640, 'Spec 7.6 with 7.4 (two connected rates for a cube)')
@F.fam
def f_n1():
    out = []
    for r, L_, w in [(24, 4, 'A block of ice'), (60, 5, 'A crystal'), (54, 3, 'A metal block'), (96, 8, 'A block of salt'), (150, 5, 'A foam block'), (45, 6, 'A block of wax')]:
        v = R_(r, 3 * L_ * L_); s = 12 * L_ * v
        out.append(n1('%s is in the shape of a cube. It is growing, and it stays in the shape of a cube.\nAfter t seconds each edge has length x cm. The volume, V cm^3, increases at a constant rate of %d cm^3 per second.' % (w, r),
                      [('Show that dx/dt = %d/x^2' % (r // 3), [['B1', 'V = x^3, so dV/dx = 3x^2'], ['A1*', 'dx/dt = (dV/dt) ÷ (dV/dx) = %d/(3x^2) = %d/x^2' % (r, r // 3)]]),
                       ('Find the rate at which the total surface area is increasing when x = %d' % L_, [['B1', 'S = 6x^2, so dS/dx = 12x'], ['M1', 'dS/dt = 12x × %d/x^2 = %d/x' % (r // 3, 4 * r)], ['A1', '%s cm^2 per second' % fr(s)]])],
                      'Write each quantity in terms of x and differentiate it. The chain rule then joins the rates, and the units show which rate is which.'))
        near(float(s), 4 * r / L_)
    return out

n2 = F.kind(DE, 'Modelling with differential equations', 'fj_de_tank_form', 1650, 'Spec 7.6 (a rate in minus a rate out)')
@F.fam
def f_n2():
    out = []
    for inn, a, b, V0 in [(30, 1, 5, 100), (12, 1, 10, 50), (50, 1, 4, 80), (18, 1, 20, 200), (40, 1, 8, 160), (25, 1, 3, 30)]:
        lim = inn * b; r0 = inn - R_(V0, b)
        out.append(n2('Water is pumped into a tank at a constant rate of %d litres per minute. Water also leaks out of the tank.\nAfter t minutes there are V litres of water in the tank, and the rate at which water leaks out is %s litres per minute.' % (inn, 'V/%d' % b),
                      [('Show that %d dV/dt = %d - V' % (b, lim), [['M1', 'dV/dt = rate in - rate out = %d - V/%d' % (inn, b)], ['A1*', 'multiplies by %d to get %d dV/dt = %d - V' % (b, b, lim)]]),
                       ('At time t = 0 the tank holds %d litres. Find the rate at which the volume is increasing at this time.' % V0, [['M1', 'substitutes V = %d' % V0], ['A1', '%s litres per minute' % fr(r0)]]),
                       ('Find the volume of water at which the amount in the tank would stop changing.', [['B1', '%d litres' % lim]])],
                      'The rate of change of the volume is what comes in minus what goes out. The volume stops changing when these two rates are equal.'))
        assert r0 > 0
    return out

# ================================================================ 1.8.0
o1 = F.kind(FT, 'Integration as reverse differentiation', 'fj_int_find_curve', 1600, 'Spec 8.1 (a curve from its gradient and one point)')
@F.fam
def f_o1():
    out = []
    for (a, b, c), (p, q) in [((6, -4, 3), (2, 5)), ((3, 8, -1), (1, 6)), ((9, -2, 5), (-1, 0)), ((12, 6, -7), (1, 2)), ((-3, 10, 2), (3, 20)), ((6, 2, -9), (-2, 7))]:
        f = R_(a, 3) * x ** 3 + R_(b, 2) * x ** 2 + c * x; k = q - f.subs(x, p); y0 = k; m = 3 * a * 0
        g = a * x ** 2 + b * x + c; assert expand(diff(f, x) - g) == 0; T = f + k; X2 = p + 1
        out.append(o1('A curve C has gradient given by dy/dx = %s\nThe point P(%d, %d) lies on C.' % (py(a, b, c), p, q),
                      [('Find an equation for C, giving your answer in the form y = f(x).', [['M1', 'raises the power of one term by 1'], ['A1', 'y = %s + k' % py(R_(a, 3), R_(b, 2), c, 0)], ['M1', 'substitutes x = %d and y = %d to find k' % (p, q)], ['A1', 'y = %s' % py(R_(a, 3), R_(b, 2), c, k)]]),
                       ('Find the y coordinate of the point on C with x coordinate %d' % X2, [['B1ft', fr(T.subs(x, X2))]])],
                      'Integrating always gives a constant. The point on the curve is there so that you can find it.'))
    return out

o2 = F.kind(FT, 'Exact definite integrals', 'fj_ftc_product', 1670, 'Spec 8.1 with 7.4 (a product differentiated, then used backwards)')
@F.fam
def f_o2():
    out = []
    # d/dx(x e^kx - e^kx / k) = kx e^kx
    for k, a, b in [(1, 0, 1), (2, 0, 1), (1, 1, 2), (3, 0, 1), (4, 0, 1), (2, 1, 2)]:
        f = (k * x - 1) * exp(k * x); g = k * k * x * exp(k * x); assert simplify(diff(f, x) - g) == 0; I = R_(1, k * k) * (f.subs(x, b) - f.subs(x, a)); near(float(I), quad(lambda u: u * math.exp(k * u), a, b))
        e = 'e^x' if k == 1 else 'e^(%dx)' % k; kk = '' if k == 1 else str(k * k); et = lambda n: '1' if n == 0 else 'e' if n == 1 else 'e^%d' % n
        def term(z):
            c = k * z - 1; return (c, k * z)
        (c2_, p2), (c1_, p1) = term(b), term(a); parts_ = []
        for c, p in ((c2_, p2), (-c1_, p1)):
            if c: parts_.append((c, p))
        s = poly_tight([(c, '' if p == 0 else et(p)) for c, p in parts_]); ans = s if k == 1 else '(%s)/%d' % (s, k * k)
        L_ = '(%sx - 1)%s' % ('' if k == 1 else k, e)
        out.append(o2('f(x) = %s' % L_, [("Show that f'(x) = %sx%s" % (kk, e), [['M1', 'uses the product rule: %s + %s' % (e if k == 1 else '%d%s' % (k, e), L_ if k == 1 else '%d%s' % (k, L_))], ['A1*', 'simplifies, with no errors seen']]),
                       ('Hence find the exact value of\n∫_(%d)^(%d) x%s dx' % (a, b, e), [['M1', 'uses %s, with the limits %d and %d' % (L_ if k == 1 else '1/%d × %s' % (k * k, L_), b, a)], ['M1', 'substitutes both limits and subtracts'], ['A1', ans]])],
                      'Integration undoes differentiation, so the first part gives the integral. Divide by the extra number if there is one.'))
    return out

# ================================================================ 1.8.5
p1 = F.kind(PI_, 'Indefinite integrals', 'fj_pf_indefinite', 1660, 'Spec 8.6 with 2.10 (partial fractions with 2x or 3x, then an integral)')
@F.fam
def f_p1():
    out = []
    for A, a, b, B, c in [(4, 2, 1, 3, -1), (2, 2, -1, 5, 2), (6, 3, 1, -1, 2), (3, 3, -2, 4, 1), (1, 2, 3, 2, -2), (5, 2, 1, -2, 4)]:
        n = expand(A * (x + c) + B * (a * x + b)); u, v = '(%s)' % py(a, b), '(%s)' % py(1, c); f = A / (a * x + b) + B / (x + c); near(float(f.subs(x, 7)), float((n / ((a * x + b) * (x + c))).subs(x, 7))); K = R_(A, a)
        w = '%s ln|%s|%s ln|%s|' % ('' if K == 1 else pfr(K) if K.q > 1 else fr(K), py(a, b), (' + ' if B > 0 else ' - ') + ('' if abs(B) == 1 else str(abs(B))), py(1, c)); w = w.strip().replace('  ', ' ')
        near(float(f.subs(x, 7)), (float(K) * math.log(abs(a * 7.0001 + b)) + B * math.log(abs(7.0001 + c)) - float(K) * math.log(abs(a * 6.9999 + b)) - B * math.log(abs(6.9999 + c))) / .0002, 1e-5)
        out.append(p1('f(x) = (%s)/(%s%s)' % (py(n.coeff(x, 1), n.coeff(x, 0)), u, v),
                      [('Express f(x) in partial fractions.', [['M1', '%s = P%s + Q%s' % (py(n.coeff(x, 1), n.coeff(x, 0)), v, u)], ['A1', 'one of the constants %d or %d' % (A, B)], ['A1', '%d/%s %s %d/%s' % (A, u, '-' if B < 0 else '+', abs(B), v)]]),
                       ('Hence find ∫ f(x) dx', [['M1', 'at least one term of the form k ln|%s| or k ln|%s|' % (py(a, b), py(1, c))], ['A1ft', 'the term in ln|%s| is correct' % py(a, b)], ['A1', w + ' + c']])],
                      'Each fraction integrates to a logarithm. Divide by the number in front of x inside the bracket.'))
    return out

# ================================================================ 1.8.6
q1 = F.kind(DS, 'Separating variables', 'fj_de_trig', 1660, 'Spec 8.8 (variables separated, with y squared and a trig function)')
@F.fam
def f_q1():
    out = []
    # dy/dx = k y^2 cos x, y = y0 at x = 0: -1/y = k sin x - 1/y0
    for k, y0, fn in [(1, R_(1, 2), 'cos'), (1, R_(1, 3), 'cos'), (2, R_(1, 5), 'cos'), (3, R_(1, 4), 'cos'), (1, R_(1, 4), 'sec^2'), (2, R_(1, 6), 'sec^2')]:
        c = 1 / y0; tn = 'sin x' if fn == 'cos' else 'tan x'; G = sin(x) if fn == 'cos' else tan(x); Y = 1 / (c - k * G); D = cos(x) if fn == 'cos' else 1 / cos(x) ** 2
        near(float(diff(Y, x).subs(x, .3)), float((k * Y ** 2 * D).subs(x, .3))); ks = '' if k == 1 else '%d' % k; ks_ = ks + ' ' if ks else ''
        fnx = '%s x' % fn; Yv = Y.subs(x, pi / 6 if fn == 'cos' else pi / 4); 
        out.append(q1('A curve satisfies the differential equation\ndy/dx = %sy^2 %s\nand y = %s when x = 0' % (ks, fnx, fr(y0)),
                      [('Solve the differential equation, giving your answer in the form y = f(x).', [['M1', 'separates the variables: ∫ 1/y^2 dy = ∫ %s%s dx' % (ks_, fnx)], ['A1', '-1/y = %s%s + c' % (ks_, tn)], ['M1', 'uses y = %s when x = 0 to get c = -%d' % (fr(y0), c)], ['A1', 'y = 1/(%d - %s%s)' % (c, ks_, tn)]]),
                       ('Find the value of y when x = %s' % ('π/6' if fn == 'cos' else 'π/4'), [['B1ft', fr(Yv)]])],
                      'Put every y on one side and every x on the other before you integrate. Find the constant straight away, and only then rearrange for y.'))
    return out

q2 = F.kind(DS, 'Modelling with differential equations', 'fj_de_growth', 1670, 'Spec 8.8 with 6.7 (exponential growth from a differential equation)')
@F.fam
def f_q2():
    out = []
    for what, u, N0, N1, t1, T in [('fish in a lake', 'months', 200, 300, 4, 10), ('members of a club', 'weeks', 50, 80, 5, 12), ('bacteria in a dish', 'hours', 400, 1000, 3, 5), ('rabbits on an island', 'months', 60, 90, 6, 15), ('visits to a website in a day', 'weeks', 500, 750, 2, 6), ('trees with a disease', 'years', 24, 60, 4, 7)]:
        k = math.log(N1 / N0) / t1; v = N0 * math.exp(k * T); r = R_(N1, N0)
        out.append(q2('The number, P, of %s is increasing. In a model, the rate of increase of P is proportional to P, so that\ndP/dt = kP\nwhere t is the time in %s and k is a positive constant.\nInitially P = %d' % (what, u, N0),
                      [('Solve the differential equation to show that P = %de^(kt)' % N0, [['M1', 'separates the variables: ∫ 1/P dP = ∫ k dt'], ['A1', 'ln P = kt + c'], ['A1*', 'c = ln %d, so P = %de^(kt), with no errors seen' % (N0, N0)]]),
                       ('Given that P = %d when t = %d, find the value of k to 3 significant figures.' % (N1, t1), [['M1', 'e^(%dk) = %s, so %dk = ln%s' % (t1, fr(r), t1, '(%s)' % fr(r) if r.q > 1 else ' ' + fr(r))], ['A1', 'k = %s' % sf(k)]]),
                       ('Use the model to find the value of P when t = %d. Give your answer to 2 significant figures.' % T, [['B1ft', '%d' % float(sf2(v))]])],
                      'Separating the variables gives a logarithm, and undoing it gives the exponential. Use the first value to find the constant and the second one to find k.'))
    return out
def sf2(v):
    m = 10 ** (math.floor(math.log10(v)) - 1); f = v / m; assert abs(f - math.floor(f) - .5) > .03, v; return round(f) * m

# ================================================================ 1.9.0
r1 = F.kind(LR, 'Change of sign', 'fj_root_stationary', 1660, 'Spec 9.1 with 7.3 (a sign change of the derivative)')
@F.fam
def f_r1():
    out = []
    D = [('x^2 + 6/x - 3 ln x', 'x > 0', '2x - 6/x^2 - 3/x', lambda v: 2 * v - 6 / v ** 2 - 3 / v, 1.7, 1.8, lambda v: v * v + 6 / v - 3 * math.log(v)), ('e^x - 4x^2', 'x > 1', 'e^x - 8x', lambda v: math.exp(v) - 8 * v, 3.2, 3.3, lambda v: math.exp(v) - 4 * v * v), ('x^3 + 5 cos x', 'x > 0', '3x^2 - 5 sin x', lambda v: 3 * v * v - 5 * math.sin(v), 1.2, 1.3, lambda v: v ** 3 + 5 * math.cos(v)),
         ('12 ln x - x^2 - x', 'x > 0', '12/x - 2x - 1', lambda v: 12 / v - 2 * v - 1, 2.2, 2.3, lambda v: 12 * math.log(v) - v * v - v), ('e^(-x) + x^2', 'x ∈ ℝ', '-e^(-x) + 2x', lambda v: -math.exp(-v) + 2 * v, .3, .4, lambda v: math.exp(-v) + v * v), ('x^2 - 8√x + e^(-x)', 'x > 0', '2x - 4/√x - e^(-x)', lambda v: 2 * v - 4 / math.sqrt(v) - math.exp(-v), 1.6, 1.7, lambda v: v * v - 8 * math.sqrt(v) + math.exp(-v))]
    for f, dom, df, g, a, b, ff in D:
        for v in (a, b): near((ff(v + 1e-5) - ff(v - 1e-5)) / 2e-5 + 10, g(v) + 10, 1e-5)
        assert g(a) * g(b) < 0; mx = g(a) > 0
        out.append(r1('The curve C has equation\ny = %s     %s\nC has a stationary point P with x coordinate α.' % (f, dom),
                      [('Find dy/dx', [['M1', 'differentiates at least two terms correctly'], ['A1', df]]),
                       ('Show that %g < α < %g' % (a, b), [['M1', 'dy/dx = %s when x = %g and dy/dx = %s when x = %g' % (wk(g(a), 2), a, wk(g(b), 2), b)], ['A1', 'there is a change of sign and dy/dx is continuous, so α lies between %g and %g' % (a, b)]]),
                       ('State, with a reason, whether P is a maximum or a minimum point.', [['B1', 'a %s point, because the gradient changes from %s' % (('maximum', 'positive to negative') if mx else ('minimum', 'negative to positive'))]])],
                      'A stationary point is a root of dy/dx = 0, so look for the change of sign in the derivative and not in y. Use radians.'))
    return out

r2 = F.kind(LR, 'Change of sign', 'fj_root_sketch_count', 1630, 'Spec 9.1 with 2.7 (two graphs that show the number of roots)')
@F.fam
def f_r2():
    out = []
    D = [('ln x', '5 - x', lambda v: math.log(v) - 5 + v, 3, 4, 'x > 0', 'ln x is increasing and passes through (1, 0)', '5 - x is a line with a negative gradient'), ('e^x', '6 - x', lambda v: math.exp(v) - 6 + v, 1, 2, '', 'e^x is increasing and passes through (0, 1)', '6 - x is a line with a negative gradient'), ('e^(-x)', '2x', lambda v: math.exp(-v) - 2 * v, 0, 1, '', 'e^(-x) is decreasing and passes through (0, 1)', '2x is a line through the origin with a positive gradient'),
         ('√x', '8 - 2x', lambda v: math.sqrt(v) - 8 + 2 * v, 3, 4, 'x ≥ 0', '√x is increasing and starts at (0, 0)', '8 - 2x is a line with a negative gradient'), ('x^3', '7 - 2x', lambda v: v ** 3 - 7 + 2 * v, 1, 2, '', 'x^3 is increasing and passes through the origin', '7 - 2x is a line with a negative gradient'), ('4/x', 'x^2 + 1', lambda v: 4 / v - v * v - 1, 1, 2, 'x > 0', '4/x is decreasing, with the axes as asymptotes', 'x^2 + 1 is increasing from (0, 1)')]
    for f, g, h, a, b, dom, s1, s2 in D:
        lo = 1e-3 if dom else -20; assert len(roots_of(h, lo, 20)) == 1 and h(a) * h(b) < 0
        out.append(r2('The equation %s = %s%s has a root α.' % (f, g, ', where %s,' % dom if dom else ''),
                      [('On the same axes, sketch the graphs of y = %s and y = %s%s' % (f, g, ' for %s' % dom if dom else ''), [['B1', s1], ['B1', s2]]),
                       ('Use your sketch to explain why the equation has exactly one root.', [['B1', 'the graphs meet at exactly one point']]),
                       ('Show that %d < α < %d' % (a, b), [['M1', 'f(x) = %s - (%s): f(%d) = %s and f(%d) = %s' % (f, g, a, wk(h(a), 2), b, wk(h(b), 2))], ['A1', 'there is a change of sign and f is continuous on this interval, so α lies between %d and %d' % (a, b)]])],
                      'The roots of an equation are where the graphs of its two sides meet. To test the interval, take everything to one side first.'))
    return out

# ================================================================ 1.9.1
s1 = F.kind(IT, 'Convergence and diagrams', 'fj_iter_which', 1660, 'Spec 9.2 (one equation, two iteration formulas, only one of which works)')
@F.fam
def f_s1():
    out = []; cb = lambda v: math.copysign(abs(v) ** (1 / 3), v)
    D = [('x^3 - 4x - 5 = 0', '∛(4x_n + 5)', lambda v: cb(4 * v + 5), '((x_n)^3 - 5)/4', lambda v: (v ** 3 - 5) / 4, 2.5, lambda v: v ** 3 - 4 * v - 5), ('x^3 - 2x - 9 = 0', '∛(2x_n + 9)', lambda v: cb(2 * v + 9), '((x_n)^3 - 9)/2', lambda v: (v ** 3 - 9) / 2, 2.6, lambda v: v ** 3 - 2 * v - 9), ('x^2 - 5x + 1 = 0', '√(5x_n - 1)', lambda v: math.sqrt(5 * v - 1), '((x_n)^2 + 1)/5', lambda v: (v * v + 1) / 5, 5, lambda v: v * v - 5 * v + 1),
         ('x^3 - 6x - 2 = 0', '∛(6x_n + 2)', lambda v: cb(6 * v + 2), '((x_n)^3 - 2)/6', lambda v: (v ** 3 - 2) / 6, 2.8, lambda v: v ** 3 - 6 * v - 2), ('x^3 - x - 12 = 0', '∛(x_n + 12)', lambda v: cb(v + 12), '(x_n)^3 - 12', lambda v: v ** 3 - 12, 2.6, lambda v: v ** 3 - v - 12), ('x^2 - 3x - 8 = 0', '√(3x_n + 8)', lambda v: math.sqrt(3 * v + 8), '((x_n)^2 - 8)/3', lambda v: (v * v - 8) / 3, 5, lambda v: v * v - 3 * v - 8)]
    for eq, ga, A, gb, B, x1, h in D:
        a, b = [x1], [x1]
        for _ in range(2): a.append(A(a[-1])); b.append(B(b[-1]))
        L_ = x1
        for _ in range(200): L_ = A(L_)
        assert abs(h(L_)) < 1e-9 and abs(b[2] - L_) > abs(b[1] - L_) > abs(b[0] - L_) and abs(a[2] - L_) < abs(a[1] - L_) < abs(a[0] - L_), eq
        out.append(s1('The equation %s has a root α near x = %g\nTwo iteration formulas are suggested for finding α.\nFormula 1: x_(n + 1) = %s\nFormula 2: x_(n + 1) = %s' % (eq, x1, ga, gb),
                      [('Show that formula 1 can be obtained from the equation.', [['B1*', 'rearranges %s and takes the %s root of both sides' % (eq, 'cube' if '^3' in eq else 'square')]]),
                       ('Using x_1 = %g, find x_2 and x_3 for each formula. Give your answers to 3 decimal places.' % x1, [['M1', 'substitutes x_1 = %g into one of the formulas' % x1], ['A1', 'formula 1: x_2 = %s and x_3 = %s' % (dp(a[1], 3), dp(a[2], 3))], ['A1', 'formula 2: x_2 = %s and x_3 = %s' % (dp(b[1], 3), dp(b[2], 3))]]),
                       ('State which formula should be used to find α, giving a reason.', [['B1', 'formula 1, because its values get closer together (they converge), but the values from formula 2 move away from the root']]),
                       ('Use this formula to find α correct to 2 decimal places.', [['B1', 'α = %s' % dp(L_, 2)]])],
                      'Two rearrangements of one equation can behave very differently. Work out a few terms and see whether they settle down.'))
    return out

# ================================================================ 1.9.3
u1 = F.kind(TR, 'Working backwards', 'fj_trap_deduce', 1640, 'Spec 9.3 with 8.2 (the rule, then a related integral without using it again)')
@F.fam
def f_u1():
    out = []
    D = [('√(x^3 + 1)', lambda v: math.sqrt(v ** 3 + 1), 0, 2, 4, 3, 2), ('ln(x + 2)', lambda v: math.log(v + 2), 0, 4, 4, 5, 1), ('2^(-x)', lambda v: 2 ** -v, 0, 2, 4, 4, 3), ('1/(1 + x^2)', lambda v: 1 / (1 + v * v), 0, 2, 4, 6, 1), ('√(5 + x^2)', lambda v: math.sqrt(5 + v * v), 2, 6, 4, 2, 5), ('e^(-x^2)', lambda v: math.exp(-v * v), 0, 1, 4, 5, 2)]
    for tx, f, a, b, n, k, c in D:
        h = (b - a) / n; xs = [a + i * h for i in range(n + 1)]; ys = [float(dp(f(v), 3)) for v in xs]; T = h / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1])); T2 = float(dp(T, 2)); i = 2
        row = ' | '.join(['y'] + ['' if j == i else '%.3f' % y for j, y in enumerate(ys)]); hx = '%g' % h
        out.append(u1('The table shows some values of x and y for y = %s, with the values of y given to 3 decimal places.\nx | %s\n%s' % (tx, ' | '.join('%g' % v for v in xs), row.replace('|  |', '| ? |')),
                      [('Find the missing value of y, giving your answer to 3 decimal places.', [['B1', '%.3f' % ys[i]]]),
                       ('Use the trapezium rule, with all of the values of y, to find an approximate value for\n∫_(%d)^(%d) %s dx\ngiving your answer to 2 decimal places.' % (a, b, tx), [['B1', 'h = %s' % hx], ['M1', '%s/2 × [%.3f + %.3f + 2(%s)]' % (hx, ys[0], ys[-1], ' + '.join('%.3f' % y for y in ys[1:-1]))], ['A1', '%.2f' % T2]]),
                       ('Hence find an approximate value for\n∫_(%d)^(%d) (%s + %d) dx' % (a, b, '%d/(1 + x^2)' % k if tx[0] == '1' else '%d%s%s' % (k, ' × ' if tx[0] == '2' else ' ' if tx[0] == 'l' else '', tx), c), [['M1', '%d × %.2f + %d × (%d - %d)' % (k, T2, c, b, a)], ['A1ft', '%.2f' % (k * T2 + c * (b - a))]])],
                      'A number that multiplies the function also multiplies the area. A number that is added gives a rectangle, so multiply it by the width of the interval.'))
        near(T, quad(f, a, b), .03)
    return out

# ================================================================ 1.9.4
v1 = F.kind(NC_, 'Numerical methods in context', 'fj_ctx_newton', 1680, 'Spec 9.4 with 9.2 (one step of Newton-Raphson in a model)')
@F.fam
def f_v1():
    out = []
    D = [('A ball is thrown in a game. Its height, h metres, t seconds after it is thrown is modelled by the equation\nh = 2 + 8t - 5t^2 + 0.5 sin t', 'The ball hits the ground when t = T.', 'h', lambda v: 2 + 8 * v - 5 * v * v + .5 * math.sin(v), '8 - 10t + 0.5 cos t', lambda v: 8 - 10 * v + .5 * math.cos(v), 1.8, 1.9, 1.8, 'the time at which the ball hits the ground', 'seconds'),
         ('The profit, P thousand pounds, of a new company t years after it opens is modelled by the equation\nP = 4 ln(t + 1) + t - 6', 'The profit is zero when t = T.', 'P', lambda v: 4 * math.log(v + 1) + v - 6, '4/(t + 1) + 1', lambda v: 4 / (v + 1) + 1, 1.8, 1.9, 1.8, 'the time at which the profit is zero', 'years'),
         ('The temperature, C °C, of a freezer t hours after it is switched on is modelled by the equation\nC = 25e^(-0.5t) - 3t - 2', 'The temperature is 0 °C when t = T.', 'C', lambda v: 25 * math.exp(-.5 * v) - 3 * v - 2, '-12.5e^(-0.5t) - 3', lambda v: -12.5 * math.exp(-.5 * v) - 3, 2.0, 2.4, 2.0, 'the time at which the temperature is 0 °C', 'hours'),
         ('The height, H metres, of a kite above a tree t seconds after it is let go is modelled by the equation\nH = t^3 - 6t^2 + 7t + 5', 'The kite is first level with the top of the tree when t = T.', 'H', lambda v: v ** 3 - 6 * v * v + 7 * v + 5, '3t^2 - 12t + 7', lambda v: 3 * v * v - 12 * v + 7, 2.6, 2.7, 2.7, 'the time at which the kite is first level with the top of the tree', 'seconds'),
         ('The charge, Q units, on a part of a circuit t seconds after a switch is closed is modelled by the equation\nQ = 6 cos t - t + 1', 'The charge is first zero when t = T.', 'Q', lambda v: 6 * math.cos(v) - v + 1, '-6 sin t - 1', lambda v: -6 * math.sin(v) - 1, 1.4, 1.5, 1.5, 'the time at which the charge is first zero', 'seconds'),
         ('The depth, D metres, of water in a tank t hours after a tap is opened is modelled by the equation\nD = 5 - t - 0.2t^2 + 0.3e^(-t)', 'The tank is empty when t = T.', 'D', lambda v: 5 - v - .2 * v * v + .3 * math.exp(-v), '-1 - 0.4t - 0.3e^(-t)', lambda v: -1 - .4 * v - .3 * math.exp(-v), 3.0, 3.2, 3.0, 'the time at which the tank is empty', 'hours')]
    for st, ev, L_, f, dt, g, a, b, x0, mean, u in D:
        near((f(x0 + 1e-5) - f(x0 - 1e-5)) / 2e-5, g(x0), 1e-5); assert f(a) * f(b) < 0; x1 = x0 - f(x0) / g(x0); rt = roots_of(f, 0, b)[0]; near(x1, rt, .01); assert abs(x1 - rt) < .02
        rad_ = ' (radians)' if 'sin' in st or 'cos' in st else ''
        out.append(v1('%s\n%s' % (st, ev), [('Show that %g < T < %g' % (a, b), [['M1', '%s = %s when t = %g and %s = %s when t = %g%s' % (L_, wk(f(a), 2), a, L_, wk(f(b), 2), b, rad_)], ['A1', 'there is a change of sign and the function is continuous, so T lies between %g and %g' % (a, b)]]),
                       ('Find d%s/dt' % L_, [['B1', dt]]),
                       ('Starting with t = %g, use the Newton-Raphson method once to find a second approximation to T. Give your answer to 3 significant figures.' % x0, [['M1', '%g - (%s)/(%s)' % (x0, wk(f(x0), 4), wk(g(x0), 4))], ['A1', sf(x1)]]),
                       ('State what your answer represents in this model.', [['B1', 'an estimate of %s, in %s' % (mean, u)]])],
                      'Newton-Raphson needs the function and its derivative at the same value of t. Keep the calculator in radians, and subtract the fraction.'))
    return out
