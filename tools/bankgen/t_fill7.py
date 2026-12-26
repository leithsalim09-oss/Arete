"""Grade fill 7 (26 Dec 2026): a fourth A* kind where a February topic had three, and a third B kind where a topic had two.
A*: 1.3.1, 1.3.2, 1.5.5 to 1.5.8, 1.6.6, 1.7.0, 1.7.2, 1.8.2, 1.8.5, 1.8.7, 1.10.4. B: 1.5.7, 1.7.4, 1.7.5, 1.8.5, 1.8.7, 1.9.4.
See t_fill1.py."""
import math
from math import sin, cos, tan, log, exp, pi as PI, sqrt as rt
from sympy import Rational as R_, S, sqrt
from fillkit import Fill, NC, quad, near, dp, sf, wk, sd, P, roots_of, fr, pfr, poly_tight as poly_txt, sgnum

F = Fill(); RATE = F.RATE; register = F.register


def one(v, s=''):
    return s if v == 1 and s else '-' + s if v == -1 and s else fr(S(v)) + s

# ================================================================ A*
a1 = F.kind('1.3.1 Circles', 'Circles with an unknown constant', 'fh_circle_axes_line', 1930, 'Spec 3.2 with 2.3 (a circle touching both axes and a line; layout of 2024 P2 Q14)')
@F.fam
def f_a1():
    out = []
    for p, q_, h, c in [(4, 3, 5, 24), (3, 4, 5, 36), (5, 12, 13, 60), (15, 8, 17, 120), (12, 5, 13, 120)]:
        k1, k2 = R_(c, p + q_ + h), R_(c, p + q_ - h); X, Y = R_(c, p), R_(c, q_); assert k1.q == k2.q == X.q == Y.q == 1
        # substitute y = (c - px)/q into (x-k)^2 + (y-k)^2 = k^2
        A, B, C = h * h, lambda k: 2 * (-q_ ** 2 * k - p * c + p * q_ * k), lambda k: q_ ** 2 * k * k + c * c - 2 * c * q_ * k + 0 * k
        for k in (k1, k2): near(float(B(k) ** 2 - 4 * A * (q_ ** 2 * k * k + (c - q_ * k) ** 2 - q_ ** 2 * k * k)), 0)
        g = math.gcd(math.gcd((p + q_) ** 2 - h * h, 2 * (p + q_) * c), c * c); co = [((p + q_) ** 2 - h * h) // g, 2 * (p + q_) * c // g, c * c // g]; assert co[0] * k1 ** 2 - co[1] * k1 + co[2] == 0 == co[0] * k2 ** 2 - co[1] * k2 + co[2]
        area = X * Y / 2
        q = NC + 'The circle C has centre (k, k), where k is a positive constant.\nThe x-axis and the y-axis are both tangents to C.'
        parts = [('Show that an equation for C is\nx^2 + y^2 - 2kx - 2ky + k^2 = 0', [['M1', 'the radius is k, because the axes are tangents, so (x - k)^2 + (y - k)^2 = k^2'], ['A1*', 'expands and simplifies with no errors seen']]),
                 ('Given that the line with equation %dx + %dy = %d is also a tangent to C, show that\n%s = 0' % (p, q_, c, poly_txt([(co[0], 'k^2'), (-co[1], 'k'), (co[2], '')])), [['M1', 'substitutes y = (%d - %dx)/%d into the equation of C' % (c, p, q_)], ['A1', '%dx^2 - (%dk + %d)x + %d - %dk + %dk^2 = 0' % (A, 2 * q_ ** 2 - 2 * p * q_, 2 * p * c, c * c, 2 * c * q_, q_ ** 2) if q_ > p else '%dx^2 + (%dk - %d)x + %d - %dk + %dk^2 = 0' % (A, 2 * p * q_ - 2 * q_ ** 2, 2 * p * c, c * c, 2 * c * q_, q_ ** 2)], ['M1', 'uses b^2 - 4ac = 0'], ['A1*', 'simplifies with no errors seen']]),
                 ('The circle C lies inside the triangle formed by the line and the coordinate axes.\nFind the exact area of the part of the triangle that is outside C.', [['M1', 'k = %d or k = %d' % (k1, k2)], ['A1', 'k = %d, as the larger circle is on the other side of the line' % k1], ['A1', '%d - %sπ' % (area, fr(k1 ** 2) if k1 != 1 else '')]])]
        # full check of the quadratic in x at a random k
        k, x = 1.7, .9; y = (c - p * x) / q_; near(q_ ** 2 * (x * x + y * y - 2 * k * x - 2 * k * y + k * k), h * h * x * x + (2 * p * q_ - 2 * q_ ** 2) * k * x - 2 * p * c * x + c * c - 2 * c * q_ * k + q_ ** 2 * k * k, 1e-6)
        out.append(a1(q, parts, 'Two different circles touch all three lines, which is why you get a quadratic in k. A rough sketch shows which one is inside the triangle.'))
    return out

a2 = F.kind('1.3.2 Parametric equations', 'Lines and parametric curves', 'fh_param_sec_tan', 1925, 'Spec 3.3 with 2.3 (sec and tan parameters, a line and a range of k; layout of 2018 P1 Q14)')
@F.fam
def f_a2():
    out = []
    for a, b, k in [(5, 3, 4), (5, 4, 3), (13, 5, 12), (13, 12, 5), (10, 6, 8)]:
        assert a * a - b * b == k * k; x, y = R_(-a * a, k), R_(-a * a, k) + k; assert x ** 2 / a ** 2 - y ** 2 / S(b) ** 2 == 1; ct = R_(-k, a); st = y / b * ct; near(float(st ** 2 + ct ** 2), 1); d = a * a - b * b
        q = NC + 'The curve C has parametric equations\nx = %d sec t,   y = %d tan t   0 ≤ t < 2π\nwhere t ≠ π/2 and t ≠ (3π)/2' % (a, b)
        parts = [('Find a Cartesian equation for C.', [['M1', 'uses sec^2 t = 1 + tan^2 t'], ['A1', '(x^2)/%d - (y^2)/%d = 1' % (a * a, b * b)]]),
                 ('The line l has equation y = x + k, where k is a constant.\nShow that l meets C only if k^2 ≥ %d' % d, [['M1', '%dx^2 - %d(x + k)^2 = %d' % (b * b, a * a, a * a * b * b)], ['A1', '%dx^2 + %dkx + %dk^2 + %d = 0' % (d, 2 * a * a, a * a, a * a * b * b)], ['M1', 'uses b^2 - 4ac ≥ 0: (%dk)^2 - 4 × %d(%dk^2 + %d) ≥ 0' % (2 * a * a, d, a * a, a * a * b * b)], ['A1*', 'simplifies to k^2 ≥ %d with no errors seen' % d]]),
                 ('Given that k = %d, l meets C at exactly one point, P.\nFind the coordinates of P and the exact value of sin t at P.' % k, [['M1', 'x = -%dk/%d with k = %d' % (a * a, d, k)], ['A1', 'P is (%s, %s)' % (fr(x), fr(y))], ['M1', 'cos t = %d ÷ x = %s and tan t = y ÷ %d = %s' % (a, fr(ct), b, fr(y / b))], ['A1', 'sin t = %s' % fr(st)]])]
        out.append(a2(q, parts, 'Work with the Cartesian equation for the line, because a line and a quadratic curve always lead to a discriminant. Go back to the parameter only for the last part.'))
    return out

a3 = F.kind('1.5.5 Addition, double angle, harmonic form', 'Double angle formulae', 'fh_sum_of_cubes', 1935, 'Spec 5.6 with 5.7 (sin and cos through one variable, a cubic; layout of 2018 P2 Q6)')
@F.fam
def f_a3():
    out = []
    for sg, rhs, ans in [(1, 1, '0, π/2 and 2π'), (1, -1, 'π and (3π)/2'), (-1, 1, 'π/2 and π'), (-1, -1, '0, (3π)/2 and 2π')]:
        f = lambda t: sin(t) ** 3 + sg * cos(t) ** 3; sols = [t for t in (0, PI / 2, PI, 3 * PI / 2, 2 * PI) if abs(f(t) - rhs) < 1e-9]; assert len(sols) == ans.count(',') + 2; n = 20000; assert max(rhs * f(2 * PI * i / n) for i in range(n)) < 1 + 1e-9
        op = '+' if sg == 1 else '-'; cub = 's^3 - 3s %s 2 = 0' % ('+' if rhs == 1 else '-'); fac = '(s - 1)^2(s + 2) = 0' if rhs == 1 else '(s + 1)^2(s - 2) = 0'
        q = NC + 's = sin θ %s cos θ' % op
        parts = [('Show that\nsin 2θ = %s' % ('s^2 - 1' if sg == 1 else '1 - s^2'), [['M1', 's^2 = sin^2 θ %s 2 sin θ cos θ + cos^2 θ' % op], ['A1*', 'uses sin^2 θ + cos^2 θ = 1 and sin 2θ = 2 sin θ cos θ']]),
                 ('Hence show that\nsin^3 θ %s cos^3 θ = (1/2)s(3 - s^2)' % op, [['M1', 'factorises: sin^3 θ %s cos^3 θ = (sin θ %s cos θ)(sin^2 θ %s sin θ cos θ + cos^2 θ)' % (op, op, '-' if sg == 1 else '+')], ['M1', 's(1 %s (1/2) sin 2θ)' % ('-' if sg == 1 else '+')], ['A1*', 'substitutes from part (a) and simplifies with no errors seen']]),
                 ('Hence solve, for 0 ≤ θ ≤ 2π, the equation\nsin^3 θ %s cos^3 θ = %d' % (op, rhs), [['M1', cub], ['A1', fac], ['M1', 'rejects s = %d, as the size of s cannot be more than √2, and solves sin θ %s cos θ = %d' % (-2 * rhs, op, rhs)], ['A1', 'θ = %s' % ans]])]
        out.append(a3(q, parts, 'The letter s turns a trig equation into a cubic. Before you go back to θ, check which values s can take: R cos form shows that it stays between -√2 and √2.'))
    return out

a4 = F.kind('1.5.6 Solving trig equations', 'Quadratics in a trig function', 'fh_trig_count_k', 1925, 'Spec 5.7 with 5.6 (number of solutions as a constant changes; layout of 2022 P2 Q15)')
@F.fam
def f_a4():
    out = []
    for fn, e, K, v in [('sin', 1, R_(1, 3), (30, 150)), ('cos', 1, R_(-1, 4), (60, 300)), ('sin', -1, R_(2, 5), (210, 330)), ('cos', -1, R_(3, 4), (120, 240))]:
        g = math.sin if fn == 'sin' else math.cos; h = R_(e, 2)
        # (2g - e)(g - k) = 2g^2 - (2k + e) g + e k ; e = +-1
        lin = '(2k %s 1)' % ('+' if e == 1 else '-'); con = 'k' if e == 1 else '- k'
        if fn == 'sin': eq = 'cos 2x + %s sin x = %s' % (lin, 'k + 1' if e == 1 else '1 - k'); chk = lambda x, k: cos(2 * x) + (2 * k + e) * sin(x) - (1 + e * k); idn = 'cos 2x = 1 - 2 sin^2 x'
        else: eq = 'cos 2x - %s cos x + %s = 0' % (lin, 'k + 1' if e == 1 else '1 - k'); chk = lambda x, k: cos(2 * x) - (2 * k + e) * cos(x) + 1 + e * k; idn = 'cos 2x = 2 cos^2 x - 1'
        for x in (.3, 2.2): near(abs(chk(x, .37)), abs((2 * g(x) - e) * (g(x) - .37)))
        a = math.degrees(math.asin(float(K)) if fn == 'sin' else math.acos(float(K))) ; s2 = sorted([a % 360, (180 - a) % 360 if fn == 'sin' else 360 - a]); allx = sorted(list(v) + s2)
        for x in allx: near(chk(math.radians(x), float(K)), 0)
        q = NC + 'The equation\n%s\nwhere k is a constant, is to be solved for 0 ≤ x < 360°' % eq
        parts = [('Show that the equation can be written as\n(2 %s x %s 1)(%s x - k) = 0' % (fn, '-' if e == 1 else '+', fn), [['M1', 'uses %s' % idn], ['A1', '2 %s^2 x - %s %s x %s = 0' % (fn, lin, fn, '+ k' if e == 1 else '- k')], ['A1*', 'factorises with no errors seen']]),
                 ('Solve the equation when k = %s, giving your answers to one decimal place where appropriate.' % fr(K), [['B1', 'x = %d°, %d°' % v], ['M1', '%s x = %s' % (fn, fr(K))], ['A1', 'x = %s°, %s°' % tuple(dp(t, 1) for t in s2)]]),
                 ('Find the set of values of k for which the equation has exactly 4 solutions.', [['M1', '%s x = k has 2 solutions when -1 < k < 1' % fn], ['A1', '-1 < k < 1 with k ≠ %s, since k = %s gives the same solutions as the other bracket' % (fr(h), fr(h))]]),
                 ('State the two values of k for which the equation has exactly 3 solutions.', [['B1', 'k = 1 and k = -1']])]
        out.append(a4(q, parts, 'One bracket always gives two solutions, whatever k is. So the count depends on how many times the line y = k meets the graph of %s x, and on whether those solutions are new ones.' % fn))
    return out

a5 = F.kind('1.5.7 Trig proofs', 'Proving identities', 'fh_telescoping_trig', 1950, 'Spec 5.8 with 5.6 (an identity used again and again; layout of 2018 P2 Q12)')
@F.fam
def f_a5():
    cs = lambda t: 1 / sin(t); ct = lambda t: 1 / tan(t); t = .13
    near(cs(2 * t) + cs(4 * t) + cs(8 * t), ct(t) - ct(8 * t)); near(tan(t) + 2 * tan(2 * t) + 4 * tan(4 * t), ct(t) - 8 * ct(8 * t)); near(cos(t) * cos(2 * t) * cos(4 * t), sin(8 * t) / 8 / sin(t)); near((1 - tan(t) ** 2) * (1 - tan(2 * t) ** 2) * (1 - tan(4 * t) ** 2), 8 * tan(t) / tan(8 * t))
    for n in (1, 2, 3): u = n * PI / 7; near(cs(2 * u) + cs(4 * u) + cs(8 * u), 0)
    u = PI / 16; near(tan(u) + 2 * tan(2 * u) + 4, ct(u)); near(cos(PI / 9) * cos(2 * PI / 9) * cos(4 * PI / 9), 1 / 8); u = PI / 7; near((1 - tan(u) ** 2) * (1 - tan(2 * u) ** 2) * (1 - tan(4 * u) ** 2), 8)
    D = [([('Prove that\ncot θ - cot 2θ ≡ cosec 2θ', [['M1', '(cos θ)/(sin θ) - (cos 2θ)/(sin 2θ) written over the common denominator sin 2θ'], ['M1', '(2 cos^2 θ - cos 2θ)/(sin 2θ), using sin 2θ = 2 sin θ cos θ'], ['A1*', '2 cos^2 θ - cos 2θ = 1, which gives the result']]), ('Hence show that\ncosec 2θ + cosec 4θ + cosec 8θ ≡ cot θ - cot 8θ', [['M1', 'replaces θ by 2θ and by 4θ in part (a)'], ['A1*', 'adds the three results, so that cot 2θ and cot 4θ cancel']]), ('Hence solve, for 0 < θ < π/2, the equation\ncosec 2θ + cosec 4θ + cosec 8θ = 0', [['M1', 'cot 8θ = cot θ, so 8θ = θ + nπ'], ['A1', 'one correct solution, for example θ = π/7'], ['A1', 'θ = π/7, (2π)/7 and (3π)/7 only']])], 'The same identity works for any angle, so use it with 2θ and 4θ as well. Written underneath each other, the middle terms cancel in pairs.'),
         ([('Prove that\ncot θ - 2 cot 2θ ≡ tan θ', [['M1', 'uses cot 2θ = (1 - tan^2 θ)/(2 tan θ)'], ['M1', '1/(tan θ) - (1 - tan^2 θ)/(tan θ)'], ['A1*', '(tan^2 θ)/(tan θ) = tan θ']]), ('Hence show that\ntan θ + 2 tan 2θ + 4 tan 4θ ≡ cot θ - 8 cot 8θ', [['M1', 'uses part (a) with 2θ and with 4θ: 2 tan 2θ = 2 cot 2θ - 4 cot 4θ and 4 tan 4θ = 4 cot 4θ - 8 cot 8θ'], ['A1*', 'adds the three results, so that the middle terms cancel']]), ('Hence show that\ncot(π/16) - tan(π/16) - 2 tan(π/8) = 4', [['M1', 'uses θ = π/16 in part (b)'], ['M1', 'cot 8θ = cot(π/2) = 0 and tan 4θ = tan(π/4) = 1'], ['A1*', 'rearranges to the result with no errors seen']])], 'Multiply the second identity by 2 and the third by 4 before you add. That is what makes the terms cancel.'),
         ([('Show that\ncos θ ≡ (sin 2θ)/(2 sin θ)', [['B1', 'uses sin 2θ = 2 sin θ cos θ and divides by 2 sin θ']]), ('Hence prove that\ncos θ cos 2θ cos 4θ ≡ (sin 8θ)/(8 sin θ)', [['M1', 'uses part (a) with 2θ and with 4θ'], ['A1', '(sin 2θ)/(2 sin θ) × (sin 4θ)/(2 sin 2θ) × (sin 8θ)/(2 sin 4θ)'], ['A1*', 'cancels sin 2θ and sin 4θ to give the result']]), ('Hence find the exact value of\ncos(π/9) cos((2π)/9) cos((4π)/9)', [['M1', 'θ = π/9: (sin((8π)/9))/(8 sin(π/9))'], ['M1', 'sin((8π)/9) = sin(π - (8π)/9) = sin(π/9)'], ['A1', '1/8']]), ('Find the smallest positive value of θ for which cos θ cos 2θ cos 4θ = 0, and state how it follows from part (b).', [['M1', 'sin 8θ = 0 with sin θ ≠ 0, so 8θ = π'], ['A1', 'θ = π/8']])], 'Each cosine becomes a ratio of two sines, and nearly everything cancels. The angles in part (c) are picked so that the last two sines are equal.'),
         ([('Show that\n1 - tan^2 θ ≡ (2 tan θ)/(tan 2θ)', [['M1', 'uses tan 2θ = (2 tan θ)/(1 - tan^2 θ)'], ['A1*', 'rearranges with no errors seen']]), ('Hence prove that\n(1 - tan^2 θ)(1 - tan^2 2θ)(1 - tan^2 4θ) ≡ (8 tan θ)/(tan 8θ)', [['M1', 'uses part (a) with 2θ and with 4θ'], ['A1', '(2 tan θ)/(tan 2θ) × (2 tan 2θ)/(tan 4θ) × (2 tan 4θ)/(tan 8θ)'], ['A1*', 'cancels tan 2θ and tan 4θ to give the result']]), ('Hence find the exact value of\n(1 - tan^2 (π/7))(1 - tan^2 ((2π)/7))(1 - tan^2 ((4π)/7))', [['M1', 'θ = π/7: (8 tan(π/7))/(tan((8π)/7))'], ['M1', 'tan((8π)/7) = tan(π + π/7) = tan(π/7)'], ['A1', '8']])], 'Tan repeats every π, and that is the fact that finishes part (c). Look for a multiple of the angle that comes back to where it started.')]
    return [a5(NC.rstrip('\n'), p, e) for p, e in D]

a6 = F.kind('1.5.8 Trig in context', 'Harmonic form in context', 'fh_rect_in_sector', 1945, 'Spec 5.9 with 5.6 (a rectangle inside a sector, greatest area; layout of 2023 P2 Q8)')
@F.fam
def f_a6():
    out = []
    T = {3: ('1/√3', 1 / rt(3), '(2/√3)'), 4: ('1', 1, '√2 '), 6: ('√3', rt(3), '2')}
    for n, r, ans in [(3, 6, '6√3'), (4, 10, '50√2 - 50'), (3, 12, '24√3'), (6, 8, '64 - 32√3'), (4, 4, '8√2 - 8')]:
        al = PI / n; cot, cv, R = T[n]; A = lambda t: r * sin(t) * (r * cos(t) - r * sin(t) * cv); H = R_(r * r, 2); near(A(.2), r * r / 2 * (sin(.4) + cv * cos(.4) - cv)); near(sin(.4) + cv * cos(.4), cos(.4 - al) / sin(al)); mx = r * r / 2 * (1 / sin(al) - cv); near(A(al / 2), mx); near(float(S(ans.replace('√3', '*sqrt(3)').replace('√2', '*sqrt(2)'))), mx)
        ph = {3: ('√3', 'π/6'), 4: ('1', 'π/4'), 6: ('1/√3', 'π/3')}[n]; near(eval(ph[0].replace('√3', 'rt(3)')), 1 / cv); beta = PI / 2 - al
        cc = '' if n == 4 else cot if n == 6 else '(1/√3)'
        q = 'A sector OAB of a circle has centre O, radius %d cm and angle AOB = π/%d radians.\nA rectangle PQRS is drawn inside the sector, with P on the arc AB, Q and R on the line OA, and S on the line OB. The side PQ is perpendicular to OA.\nAngle AOP = θ radians, where 0 < θ < π/%d' % (r, n, n)
        parts = [('Show that the area, T cm^2, of the rectangle is given by\nT = %d(sin 2θ + %s cos 2θ - %s)' % (H, cc, cot) if cc else 'Show that the area, T cm^2, of the rectangle is given by\nT = %d(sin 2θ + cos 2θ - 1)' % H, [['B1', 'PQ = %d sin θ and OQ = %d cos θ' % (r, r)], ['M1', 'OR = %d sin θ ÷ tan(π/%d), so T = %d sin θ(%d cos θ - OR)' % (r, n, r, r)], ['M1', 'uses sin 2θ = 2 sin θ cos θ and 2 sin^2 θ = 1 - cos 2θ'], ['A1*', 'simplifies with no errors seen']]),
                 ('Express sin 2θ + %s cos 2θ in the form R sin(2θ + α), where R > 0 and 0 < α < π/2\nGive the exact values of R and α.' % cc if cc else 'Express sin 2θ + cos 2θ in the form R sin(2θ + α), where R > 0 and 0 < α < π/2\nGive the exact values of R and α.', [['B1', 'R = %s' % {3: '2/√3', 4: '√2', 6: '2'}[n]], ['M1', 'tan α = %s' % cot], ['A1', 'α = %s' % {3: 'π/6', 4: 'π/4', 6: 'π/3'}[n]]]),
                 ('Hence find the greatest possible area of the rectangle and the value of θ for which it occurs.', [['M1', 'uses the greatest value of sin(2θ + α), which is 1'], ['A1', 'greatest area %s cm^2' % ans], ['A1', '2θ + α = π/2, so θ = π/%d' % (2 * n)]])]
        out.append(a6(q, parts, 'Every length in the diagram starts from OP, which is a radius. After the double angle formulae the area is a single harmonic form, so no differentiation is needed.'))
    return out

a7 = F.kind('1.6.6 Growth and decay', 'Comparing models', 'fh_decay_dating', 1925, 'Spec 6.7 with 6.4 (dating a rock with two half-lives; layout of 2021 Nov P1 Q8)')
@F.fam
def f_a7():
    out = []
    for a, b, R in [(12, 4, 5), (30, 12, 7), (9, 5, 4), (20, 8, 10), (15, 6, 6)]:
        t = a * b / (a - b) * log(R) / log(2); near(2 ** (-t / a) / 2 ** (-t / b), R); m = 100 * 2 ** (-t / a); K = R_(a * b, a - b)
        q = 'A rock contains two radioactive substances, X and Y.\nThe mass of X, t million years after the rock is formed, is modelled by the equation m = Ae^(-pt)\nThe mass of Y, t million years after the rock is formed, is modelled by the equation m = Be^(-qt)\nwhere A, B, p and q are positive constants.\nThe mass of X halves every %d million years and the mass of Y halves every %d million years.' % (a, b)
        parts = [('Show that p = (ln 2)/%d' % a, [['M1', '(1/2)A = Ae^(-%dp)' % a], ['A1*', '-%dp = ln(1/2) = -ln 2, which gives the result' % a]]),
                 ('When the rock was formed it contained equal masses of X and Y.\nThe mass of X in the rock is now %d times the mass of Y.\nShow that the age of the rock, in millions of years, is\n%s × (ln %d)/(ln 2)' % (R, fr(K) if K.q == 1 else pfr(K), R), [['B1', 'q = (ln 2)/%d and A = B' % b], ['M1', 'e^(-pt) = %de^(-qt), so e^(qt - pt) = %d' % (R, R)], ['M1', 'takes logs: t = (ln %d)/(q - p), with q - p = %s ln 2' % (R, pfr(1 / K))], ['A1*', 'reaches the result with no errors seen']]),
                 ('Find the percentage of the original mass of X that is still in the rock, giving your answer to 2 significant figures.', [['M1', 't = %s and 100e^(-pt)' % wk(t, 4)], ['A1', '%s%%' % sf(m, 2)]]),
                 ('State one assumption that you have made about the rock in part (b).', [['B1', 'no X or Y has entered or left the rock since it was formed, other than by decay']])]
        out.append(a7(q, parts, 'You are not told the starting mass, and you do not need it, because it cancels when you divide one model by the other. That is how real rocks are dated.'))
    return out

a8 = F.kind('1.7.0 First principles, second derivative', 'First principles', 'fh_fp_harder', 1930, 'Spec 7.1 (first principles where the numerator needs work; layout of 2023 P1 Q12)')
@F.fam
def f_a8():
    D = [('√x', 'x > 0', '1/(2√x)', lambda v: rt(v), lambda v: .5 / rt(v), '(√(x + h) - √x)/h', 'multiplies top and bottom by √(x + h) + √x', '(x + h - x)/(h(√(x + h) + √x)) = 1/(√(x + h) + √x)', 'as h → 0, √(x + h) → √x'),
         ('√(2x + 1)', 'x > 0', '1/√(2x + 1)', lambda v: rt(2 * v + 1), lambda v: 1 / rt(2 * v + 1), '(√(2x + 2h + 1) - √(2x + 1))/h', 'multiplies top and bottom by √(2x + 2h + 1) + √(2x + 1)', '(2h)/(h(√(2x + 2h + 1) + √(2x + 1))) = 2/(√(2x + 2h + 1) + √(2x + 1))', 'as h → 0, √(2x + 2h + 1) → √(2x + 1)'),
         ('1/(x^2)', 'x > 0', '-2/(x^3)', lambda v: v ** -2, lambda v: -2 * v ** -3, '(1/((x + h)^2) - 1/(x^2))/h', 'writes the numerator as (x^2 - (x + h)^2)/(x^2(x + h)^2)', '(-2xh - h^2)/(hx^2(x + h)^2) = (-2x - h)/(x^2(x + h)^2)', 'as h → 0, the expression → (-2x)/(x^4)'),
         ('1/√x', 'x > 0', '-1/(2x√x)', lambda v: v ** -.5, lambda v: -.5 * v ** -1.5, '(1/√(x + h) - 1/√x)/h', 'writes the numerator as (√x - √(x + h))/(√x√(x + h)) and multiplies top and bottom by √x + √(x + h)', '(-h)/(h√x√(x + h)(√x + √(x + h))) = (-1)/(√x√(x + h)(√x + √(x + h)))', 'as h → 0, the expression → (-1)/(√x × √x × 2√x)'),
         ('√(x^2 + 1)', 'x ∈ ℝ', 'x/√(x^2 + 1)', lambda v: rt(v * v + 1), lambda v: v / rt(v * v + 1), '(√((x + h)^2 + 1) - √(x^2 + 1))/h', 'multiplies top and bottom by √((x + h)^2 + 1) + √(x^2 + 1)', '(2xh + h^2)/(h(√((x + h)^2 + 1) + √(x^2 + 1))) = (2x + h)/(√((x + h)^2 + 1) + √(x^2 + 1))', 'as h → 0, the expression → (2x)/(2√(x^2 + 1))')]
    out = []
    for f, dom, d, F_, G, st, m, a, li in D:
        near((F_(1.3 + 1e-5) - F_(1.3 - 1e-5)) / 2e-5, G(1.3), 1e-6)
        q = "f(x) = %s   %s\nProve, from first principles, that\nf'(x) = %s" % (f, dom, d)
        out.append(a8(q, [['B1', st], ['M1', m], ['A1', a], ['M1', li], ['A1*', "f'(x) = %s, with correct limit notation and no errors seen" % d]], 'You cannot put h = 0 until the h in the denominator has cancelled. With roots, multiplying by the sum of the two roots removes them from the top.'))
    return out

a9 = F.kind('1.7.2 Applications', 'Optimisation', 'fh_tangent_triangle', 1935, 'Spec 7.3 with 7.5 (the triangle made by a tangent and the axes; layout of 2022 P1 Q15)')
@F.fam
def f_a9():
    out = []
    for k in (1, 2, 3):
        ex = 'e^(-%sx)' % ('' if k == 1 else k); ep = 'e^(-%sp)' % ('' if k == 1 else k); kp = 'p' if k == 1 else '%dp' % k; A = lambda p: (1 + k * p) ** 2 * exp(-k * p) / (2 * k); near((A(1 / k + 1e-4) - A(1 / k - 1e-4)) / 2e-4, 0, 1e-6)
        kk = '' if k == 1 else k; f = '(1/%d)(1 + %s)^2 %s' % (2 * k, kp, ep)
        q = NC + 'The curve C has equation y = %s\nThe point P on C has x coordinate p, where p > 0\nThe tangent to C at P meets the x-axis at A and the y-axis at B.' % ex
        parts = [('Show that the area of triangle OAB, where O is the origin, is\n%s' % f, [['M1', 'gradient at P is -%s%s, so the tangent is y - %s = -%s%s(x - p)' % (kk, ep, ep, kk, ep)], ['A1', 'at B, y = (1 + %s)%s' % (kp, ep)], ['A1', 'at A, x = p + 1' if k == 1 else 'at A, x = p + 1/%d' % k], ['A1*', '(1/2) × OA × OB, simplified with no errors seen']]),
                 ('Hence, using calculus, find the greatest possible area of the triangle, giving your answer in its simplest exact form.', [['M1', 'uses the product rule on the area'], ['A1', 'derivative = %s(1 + %s)(1 - %s)%s' % ('(1/2)', kp, kp, ep)], ['M1', 'sets this equal to 0, so p = %s, as p > 0' % fr(R_(1, k))], ['A1', '2/e' if k == 1 else '2/(%de)' % k if k != 2 else '1/e']]),
                 ('Justify that this value is a maximum.', [['B1', 'the derivative is positive for p < %s and negative for p > %s, so the area is greatest there' % (fr(R_(1, k)), fr(R_(1, k)))]])]
        g = lambda p: .5 * (1 + k * p) * (1 - k * p) * exp(-k * p); near((A(.3 + 1e-5) - A(.3 - 1e-5)) / 2e-5, g(.3), 1e-6)
        out.append(a9(q, parts, 'Keep p as a letter all the way through. The factor (1 + %s) comes out of the derivative, so do not expand the square.' % kp))
    for c, p0 in [(12, 2), (27, 3)]:
        A = lambda p: (p * p + c) ** 2 / (4 * p); near((A(p0 + 1e-4) - A(p0 - 1e-4)) / 2e-4, 0, 1e-5); mn = R_((p0 * p0 + c) ** 2, 4 * p0)
        q = NC + 'The curve C has equation y = %d - x^2\nThe point P on C has x coordinate p, where 0 < p < √%d\nThe tangent to C at P meets the x-axis at A and the y-axis at B.' % (c, c)
        parts = [('Show that the area of triangle OAB, where O is the origin, is\n((p^2 + %d)^2)/(4p)' % c, [['M1', 'gradient at P is -2p, so the tangent is y - (%d - p^2) = -2p(x - p)' % c], ['A1', 'at B, y = p^2 + %d' % c], ['A1', 'at A, x = (p^2 + %d)/(2p)' % c], ['A1*', '(1/2) × OA × OB, simplified with no errors seen']]),
                 ('Hence, using calculus, find the least possible area of the triangle.', [['M1', 'expands to (1/4)(p^3 + %dp + %dp^(-1)) and differentiates' % (2 * c, c * c)], ['A1', '(1/4)(3p^2 + %d - %dp^(-2))' % (2 * c, c * c)], ['M1', 'sets equal to 0: 3p^4 + %dp^2 - %d = 0, so p^2 = %d' % (2 * c, c * c, p0 * p0)], ['A1', 'least area %s' % fr(mn)]]),
                 ('Justify that this value is a minimum.', [['B1', 'the second derivative is (1/4)(6p + %dp^(-3)), which is positive when p = %d' % (2 * c * c, p0)]])]
        assert 3 * p0 ** 4 + 2 * c * p0 ** 2 - c * c == 0
        out.append(a9(q, parts, 'The equation for p is a quadratic in p^2, and only the positive value of p^2 is possible.'))
    return out

b1 = F.kind('1.8.2 Definite integrals and areas', 'Area between a line and a curve', 'fh_line_splits_area', 1935, 'Spec 8.3 (a line that divides a region in a given ratio; layout of 2019 P1 Q13)')
@F.fam
def f_b1():
    out = []
    for a, n, wd in [(4, 2, 'two regions of equal area'), (6, 3, None), (3, 4, None), (5, 5, None), (8, 10, None)]:
        # curve y = ax - x^2, line y = mx, area between them = (a-m)^3/6 = (1/n) * a^3/6
        m = a * (1 - n ** (-1 / 3)); near(quad(lambda x: a * x - x * x - m * x, 0, a - m, 2000), a ** 3 / 6 / n, 1e-6); T = R_(a ** 3, 6)
        tx = 'The line l divides R into two regions of equal area.' if wd else 'The area of the region between C and l is %s of the area of R.' % {3: 'one third', 4: 'one quarter', 5: 'one fifth', 10: 'one tenth'}[n]
        q = NC + 'The curve C has equation y = %dx - x^2\nThe region R is bounded by C and the x-axis.\nThe line l has equation y = mx, where m is a constant and 0 < m < %d' % (a, a)
        parts = [('Find the area of R.', [['M1', '∫_(0)^(%d) (%dx - x^2) dx' % (a, a)], ['A1', fr(T)]]),
                 ('Show that the area of the region between C and l is\n(1/6)(%d - m)^3' % a, [['B1', 'l meets C where x = 0 and x = %d - m' % a], ['M1', '∫_(0)^(%d - m) ((%d - m)x - x^2) dx' % (a, a)], ['A1', '(1/2)(%d - m)(%d - m)^2 - (1/3)(%d - m)^3' % (a, a, a)], ['A1*', 'simplifies with no errors seen']]),
                 (tx + '\nFind the exact value of m.', [['M1', '(1/6)(%d - m)^3 = %s × %s' % (a, pfr(R_(1, n)), pfr(T) if T.q != 1 else fr(T))], ['A1', '(%d - m)^3 = %s' % (a, fr(R_(a ** 3, n)))], ['A1', 'm = %d - %d/(%d^(1/3)), or equivalent' % (a, a, n)]])]
        out.append(b1(q, parts, 'Treat (%d - m) as a single number and the integral is no harder than the one in part (a). Expanding the bracket is what makes this question long.' % a))
    return out

b2 = F.kind('1.8.5 Partial fractions in integration', 'Definite integrals and exact answers', 'fh_pf_upper_limit', 1930, 'Spec 8.6 with 6.4 (an unknown upper limit and a bound; layout of 2018 P1 Q7)')
@F.fam
def f_b2():
    out = []
    for a, p, T, k in [(1, 2, R_(2), 5), (2, 3, R_(3), 8), (1, 3, R_(3, 2), 7), (3, 4, R_(4), 11), (2, 4, R_(2), 10)]:
        C = R_(p + a, p - a); assert C * R_(k - a, k + a) == T; near(quad(lambda x: 2 * a / (x * x - a * a), p, k, 2000), log(T), 1e-6)
        Cn = '' if C == 1 else fr(C)
        q = NC + 'f(x) = %d/(x^2 - %d)   x > %d' % (2 * a, a * a, a)
        parts = [('Express f(x) in partial fractions.', [['M1', '%d = A(x + %d) + B(x - %d)' % (2 * a, a, a)], ['A1', '1/(x - %d) - 1/(x + %d)' % (a, a)]]),
                 ('Hence show that, for k > %d,\n∫_(%d)^(k) f(x) dx = ln((%s(k - %d))/(k + %d))' % (p, p, Cn, a, a), [['M1', '[ln(x - %d) - ln(x + %d)]' % (a, a)], ['M1', 'uses the limits k and %d and the laws of logs' % p], ['A1*', 'ln((k - %d)/(k + %d)) - ln(%s), combined with no errors seen' % (a, a, fr(1 / C))]]),
                 ('Find the value of k for which this integral is equal to ln %s' % (fr(T) if T.q == 1 else '(%s)' % fr(T)), [['M1', '%s(k - %d) = %s(k + %d)' % (Cn, a, pfr(T) if T.q != 1 else fr(T), a)], ['A1', 'k = %d' % k]]),
                 ('Prove that, however large k is, the integral is less than ln %s' % Cn, [['M1', '(k - %d)/(k + %d) = 1 - %d/(k + %d)' % (a, a, 2 * a, a)], ['A1', 'this is less than 1 for all k > %d and ln is an increasing function, so the integral is less than ln %s' % (p, Cn)]])]
        out.append(b2(q, parts, 'The region goes on for ever but its area does not. Write the fraction as 1 minus something positive to prove that it never reaches the bound.'))
    return out

b3 = F.kind('1.8.7 Integration by parts', 'Integration by parts', 'fh_parts_loop', 1940, 'Spec 8.5 (parts twice, back to the first integral; layout of 2018 P2 Q13)')
@F.fam
def f_b3():
    out = []
    for a, b, fn in [(1, 1, 'sin'), (1, 1, 'cos'), (2, 1, 'sin'), (1, 2, 'cos'), (3, 1, 'cos')]:
        g = sin if fn == 'sin' else cos; D = a * a + b * b; ex = 'e^x' if a == 1 else 'e^(%dx)' % a; bx = 'x' if b == 1 else '%dx' % b; sn, cn = 'sin ' + bx, 'cos ' + bx
        G = (lambda x: exp(a * x) * (a * sin(b * x) - b * cos(b * x)) / D) if fn == 'sin' else (lambda x: exp(a * x) * (a * cos(b * x) + b * sin(b * x)) / D)
        br = '%s - %s' % (one(a, ' ' + sn if a != 1 else sn), one(b, ' ' + cn if b != 1 else cn)) if fn == 'sin' else '%s + %s' % (one(a, ' ' + cn if a != 1 else cn), one(b, ' ' + sn if b != 1 else sn))
        U = PI / b if fn == 'sin' else PI / (2 * b); up = 'π' if fn == 'sin' else 'π/%d' % (2 * b); v = G(U) - G(0); near(quad(lambda x: exp(a * x) * g(b * x), 0, U, 4000), v, 1e-6)
        k = R_(a, b if fn == 'sin' else 2 * b); ep = 'e^π' if k == 1 else 'e^(%s)' % P(k)
        if fn == 'sin': ans = '(1/%d)(%s + 1)' % (D, ep)
        else: ans = '(1/%d)(%s%s - %d)' % (D, '' if b == 1 else b, ep, a)
        ia = '' if a == 1 else '(1/%d)' % a; ba = '' if a == b else pfr(R_(b, a)) if R_(b, a).q != 1 else str(b // a); r1 = '%s%s %s %s∫ %s %s dx' % (ia, ex, sn if fn == 'sin' else cn, '- ' + ba if fn == 'sin' else '+ ' + ba, ex, cn if fn == 'sin' else sn)
        q = NC.rstrip('\n')
        parts = [('Use integration by parts twice to show that\n∫ %s %s dx = (1/%d)%s(%s) + c' % (ex, g.__name__ + ' ' + bx, D, ex, br), [['M1', 'integrates by parts once'], ['A1', r1], ['M1', 'integrates by parts again, in the same direction'], ['M1', '%sI = (1/%d)%s(%s), where I is the original integral' % (pfr(R_(D, a * a)), a * a, ex, br) if a != 1 else '%dI = %s(%s), where I is the original integral' % (D, ex, br)], ['A1*', 'divides and adds + c, with no errors seen']]),
                 ('The region R is bounded by the curve with equation y = %s %s, 0 ≤ x ≤ %s, %s\nFind the exact area of R.' % (ex, g.__name__ + ' ' + bx, up, 'and the x-axis' if fn == 'sin' else 'the x-axis and the y-axis'), [['M1', 'uses the limits 0 and %s' % up], ['A1', ans]])]
        out.append(b3(q, parts, 'Choose the trig function to differentiate both times, or the exponential both times. If you swap over, the second step undoes the first.'))
    return out

b4 = F.kind('1.10.4 Vector problem solving', 'Collinearity', 'fh_vec_area_fraction', 1945, 'Spec 10.5 (lines crossing in a parallelogram, then areas; layout of 2025 P2 Q14)')
@F.fam
def f_b4():
    out = []
    for m, n in [(1, 1), (1, 2), (2, 1), (1, 3), (3, 1)]:
        s = R_(m, m + n); l = 1 / (1 + s); quadf = (1 + s - s * s) / (2 * (1 + s))
        # shoelace check with a = (1,0), c = (0,1): X=(l, s l), M=(1,s), B=(1,1), C=(0,1)
        pts = [(l, s * l), (1, s), (1, 1), (0, 1)]; ar = abs(sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1] for i in range(4))) / 2; assert ar == quadf
        x = s * l; r = x / (1 - x); w = 'M is the midpoint of AB.' if m == n else 'The point M lies on AB with AM : MB = %d : %d' % (m, n); tri = l / 2; tam = s / 2 - s * l / 2
        q = 'OABC is a parallelogram with vec(OA) = a and vec(OC) = c\n%s\nThe lines OM and AC meet at the point X.' % w
        parts = [('Show that vec(OX) = λa + %sλc, where λ is a scalar constant.' % pfr(s), [['M1', 'vec(OM) = vec(OA) + vec(AM) = a + %sc' % pfr(s)], ['A1*', 'X is on OM, so vec(OX) = λ vec(OM), which gives the result']]),
                 ('Hence find the ratio AX : XC', [['M1', 'X is on AC, so vec(OX) = a + μ(c - a)'], ['M1', 'compares coefficients: λ = 1 - μ and %sλ = μ' % pfr(s)], ['A1', 'λ = %s and μ = %s, so AX : XC = %d : %d' % (fr(l), fr(x), r.p, r.q)]]),
                 ('Find the area of the quadrilateral XMBC as a fraction of the area of the parallelogram OABC.', [['M1', 'triangle ABC is 1/2 of the parallelogram, and XMBC is triangle ABC with triangle AMX removed'], ['M1', 'AM = %s AB and AX = %s AC, so triangle AMX is %s × %s of triangle ABC' % (pfr(s), pfr(x), pfr(s), pfr(x))], ['A1', '%s' % fr(quadf)]])]
        assert R_(1, 2) * (1 - s * x) == quadf
        out.append(b4(q, parts, 'Triangles AMX and ABC share the angle at A, so the ratio of their areas is the product of the ratios of the sides along AB and AC.'))
    return out

# ================================================================ B
c1 = F.kind('1.5.7 Trig proofs', 'Proving identities', 'fh_identity_exact', 1640, 'Spec 5.8 with 5.6 (a short identity, then an exact value; layout of 2021 Nov P1 Q10)')
@F.fam
def f_c1():
    near(tan(PI / 12), 2 - rt(3)); near(tan(PI / 8), rt(2) - 1); near(1 / tan(PI / 12), 2 + rt(3)); near(1 / tan(PI / 8), rt(2) + 1); near(tan(5 * PI / 12), 2 + rt(3))
    D = [('(1 - cos 2θ)/(sin 2θ) ≡ tan θ', [['M1', 'uses cos 2θ = 1 - 2 sin^2 θ and sin 2θ = 2 sin θ cos θ'], ['A1', '(2 sin^2 θ)/(2 sin θ cos θ)'], ['A1*', 'cancels to (sin θ)/(cos θ) = tan θ']], 'tan 15°', 'θ = 15°: (1 - cos 30°)/(sin 30°) = (1 - √3/2)/(1/2)', '2 - √3'),
         ('(sin 2θ)/(1 + cos 2θ) ≡ tan θ', [['M1', 'uses cos 2θ = 2 cos^2 θ - 1 and sin 2θ = 2 sin θ cos θ'], ['A1', '(2 sin θ cos θ)/(2 cos^2 θ)'], ['A1*', 'cancels to (sin θ)/(cos θ) = tan θ']], 'tan 22.5°', 'θ = 22.5°: (sin 45°)/(1 + cos 45°) = 1/(√2 + 1)', '√2 - 1'),
         ('(1 + cos 2θ)/(sin 2θ) ≡ cot θ', [['M1', 'uses cos 2θ = 2 cos^2 θ - 1 and sin 2θ = 2 sin θ cos θ'], ['A1', '(2 cos^2 θ)/(2 sin θ cos θ)'], ['A1*', 'cancels to (cos θ)/(sin θ) = cot θ']], 'cot 15°', 'θ = 15°: (1 + cos 30°)/(sin 30°) = (1 + √3/2)/(1/2)', '2 + √3'),
         ('cosec 2θ + cot 2θ ≡ cot θ', [['M1', '(1 + cos 2θ)/(sin 2θ)'], ['A1', '(2 cos^2 θ)/(2 sin θ cos θ)'], ['A1*', 'cancels to (cos θ)/(sin θ) = cot θ']], 'cot 22.5°', 'θ = 22.5°: cosec 45° + cot 45°', '√2 + 1'),
         ('cosec 2θ - cot 2θ ≡ tan θ', [['M1', '(1 - cos 2θ)/(sin 2θ)'], ['A1', '(2 sin^2 θ)/(2 sin θ cos θ)'], ['A1*', 'cancels to (sin θ)/(cos θ) = tan θ']], 'tan 75°', 'θ = 75°: cosec 150° - cot 150° = 2 + √3', '2 + √3')]
    return [c1(NC.rstrip('\n'), [('Prove that\n%s' % i, s), ('Hence find the exact value of %s, giving your answer in its simplest form.' % w, [['M1', m], ['A1', a]])], 'Pick the version of cos 2θ that makes the 1 disappear. Then the "hence" is one substitution, using an angle whose double you know.') for i, s, w, m, a in D]

c2 = F.kind('1.7.4 Implicit and parametric', 'Parametric differentiation', 'fh_param_gradient_point', 1630, 'Spec 7.5 (the point on a parametric curve with a given gradient; layout of 2021 Nov P2 Q13)')
@F.fam
def f_c2():
    out = []
    for (a, b), (c, d), g in [((1, 3), (2, 6), R_(15, 2)), ((2, -1), (1, -3), R_(9, 8)), ((1, -4), (4, -9), 6), ((3, 2), (2, -6), 0), ((1, 5), (1, -12), R_(9, 2))]:
        # x = a t^2 + b, y = c t^3 + d t ; dy/dx = (3c t^2 + d)/(2a t) ; solve for t>0
        A, B, C = S(3 * c), -2 * a * S(g), S(d); D = B * B - 4 * A * C; assert D >= 0 and sqrt(D).is_rational; r = sorted({(-B - sqrt(D)) / (2 * A), (-B + sqrt(D)) / (2 * A)}); pos = [t for t in r if t > 0]
        if len(pos) == 2: ts = pos; dom = 't > 0'
        else: ts = pos; dom = 't > 0'
        xy = lambda t: '(%s, %s)' % (fr(a * t * t + b), fr(c * t ** 3 + d * t)); y = poly_txt([(c, 't^3'), (d, 't')])
        q = NC + 'The curve C has parametric equations\nx = %s,   y = %s   %s' % (poly_txt([(a, 't^2'), (b, '')]), y, dom)
        parts = [('Find dy/dx in terms of t.', [['M1', 'dy/dx = dy/dt ÷ dx/dt'], ['A1', '(%s)/(%dt)' % (poly_txt([(3 * c, 't^2'), (d, '')]), 2 * a)]]),
                 ('Find the coordinates of %s on C where the gradient is %s' % ('each point' if len(ts) == 2 else 'the point', fr(S(g))), [['M1', '%s = %s' % (poly_txt([(3 * c, 't^2'), (d, '')]), (pfr(2 * a * S(g)) + 't' if S(2 * a * S(g)).q != 1 else one(2 * a * S(g), 't')) if g else '0')], ['A1', ' and '.join('t = %s' % fr(t) for t in ts) + ('' if len(ts) == len(r) else ', as t > 0')], ['A1', ' and '.join(xy(t) for t in ts)]])]
        for t in ts: near(float((3 * c * t * t + d) / (2 * a * t)), float(g))
        out.append(c2(q, parts, 'Divide dy/dt by dx/dt, not the other way up. The question asks for coordinates, so put your value of t back into both equations.'))
    return out

c3 = F.kind('1.7.5 Constructing differential equations', 'Connected rates in differential equations', 'fh_rate_simple', 1625, 'Spec 7.6 with 7.4 (one connected rate of change; layout of 2020 Nov P1 Q14(a))')
@F.fam
def f_c3():
    out = []
    D = [('A circular patch of oil on water has radius r metres and area A m^2, t seconds after a leak starts.', 'The area increases at a constant rate of 12 m^2 per second.', 'A = πr^2', 'dA/dr = 2πr', 'dr/dt = 6/(πr)', 'the radius', '4 m', 6 / (PI * 4), 'm s^(-1)', '12/(2πr)', 'r = 4'),
         ('A spherical balloon has radius r cm and volume V cm^3, t seconds after it starts to be blown up.\nThe volume of a sphere of radius r is (4/3)πr^3', 'The volume increases at a constant rate of 80 cm^3 per second.', 'V = (4/3)πr^3', 'dV/dr = 4πr^2', 'dr/dt = 20/(πr^2)', 'the radius', '5 cm', 20 / (PI * 25), 'cm s^(-1)', '80/(4πr^2)', 'r = 5'),
         ('A cube of ice has sides of length x cm and volume V cm^3, t minutes after it is taken out of a freezer.', 'The volume decreases at a constant rate of 6 cm^3 per minute.', 'V = x^3', 'dV/dx = 3x^2', 'dx/dt = -2/(x^2)', 'the length of a side', '4 cm', -2 / 16, 'cm per minute', '-6/(3x^2)', 'x = 4'),
         ('A cube is heated so that it expands. It has sides of length x cm and surface area S cm^2, t seconds after heating starts.', 'The surface area increases at a constant rate of 3 cm^2 per second.', 'S = 6x^2', 'dS/dx = 12x', 'dx/dt = 1/(4x)', 'the length of a side', '5 cm', 1 / 20, 'cm s^(-1)', '3/(12x)', 'x = 5'),
         ('A square metal plate has sides of length x cm and area A cm^2, t seconds after it starts to cool.', 'The area decreases at a constant rate of 0.4 cm^2 per second.', 'A = x^2', 'dA/dx = 2x', 'dx/dt = -1/(5x)', 'the length of a side', '8 cm', -1 / 40, 'cm s^(-1)', '-0.4/(2x)', 'x = 8')]
    for s, rate, f, df, ans, w, at, v, u, m, sub in D:
        L = 'r' if 'dr/dt' in ans else 'x'
        parts = [('Show that\n%s' % ans, [['B1', '%s, so %s' % (f, df)], ['M1', 'uses the chain rule: d%s/dt = %s' % (L, m)], ['A1*', 'simplifies with no errors seen']]),
                 ('Find the rate of change of %s when %s is %s, giving your answer to 3 significant figures.' % (w, 'it', at), [['M1', 'substitutes %s' % sub], ['A1', '%s %s' % (sf(v), u)]])]
        out.append(c3('%s\n%s' % (s, rate), parts, 'Two rates and one formula: differentiate the formula, then use the chain rule to join the rates. A length that gets smaller has a negative rate.'))
    return out

c4 = F.kind('1.8.5 Partial fractions in integration', 'Definite integrals and exact answers', 'fh_improper_linear', 1625, 'Spec 8.6 with 2.6 (divide first, then integrate; layout of 2025 P2 Q2)')
@F.fam
def f_c4():
    out = []
    for a, c, k, lo, hi in [(2, 3, 1, 0, 4), (3, -4, 2, 0, 6), (4, 5, -1, 2, 7), (6, -2, 3, 1, 5), (5, 6, -2, 3, 8)]:
        n0 = a * k + c; r = R_(hi + k, lo + k); near(quad(lambda x: (a * x + n0) / (x + k), lo, hi, 2000), a * (hi - lo) + c * log(r), 1e-6); kt = sgnum(k); m, b = (c, r)
        q = NC + 'f(x) = (%s)/(x %s)   x > %d' % (poly_txt([(a, 'x'), (n0, '')]), kt, -k)
        parts = [('Show that f(x) = A + B/(x %s), where A and B are integers to be found.' % kt, [['M1', 'divides, or compares coefficients in %s = A(x %s) + B' % (poly_txt([(a, 'x'), (n0, '')]), kt)], ['A1', 'A = %d and B = %d' % (a, c)]]),
                 ('Hence find the exact value of\n∫_(%d)^(%d) f(x) dx\ngiving your answer in the form p + q ln r, where p, q and r are integers.' % (lo, hi), [['M1', '%dx %s ln(x %s)' % (a, sgnum(c), kt)], ['dM1', 'uses the limits %d and %d and subtracts, with a law of logs' % (lo, hi)], ['A1', '%d %s ln %s' % (a * (hi - lo), sgnum(c), fr(r))]])]
        assert r.q == 1
        out.append(c4(q, parts, 'When the top is as big as the bottom, divide first. You cannot split a fraction like this into partial fractions until you have taken out the whole number.'))
    return out

c5 = F.kind('1.8.7 Integration by parts', 'Integration by parts', 'fh_parts_xn_ln', 1645, 'Spec 8.5 (parts with ln x and limits; layout of 2018 P2 Q13)')
@F.fam
def f_c5():
    out = []
    for n, hi, ans, v in [(1, 'e', '(1/4)(e^2 + 1)', (math.e ** 2 + 1) / 4), (2, 'e', '(1/9)(2e^3 + 1)', (2 * math.e ** 3 + 1) / 9), (3, 'e', '(1/16)(3e^4 + 1)', (3 * math.e ** 4 + 1) / 16), (1, '2', '2 ln 2 - 3/4', 2 * log(2) - .75), (2, '3', '9 ln 3 - 26/9', 9 * log(3) - 26 / 9)]:
        h = math.e if hi == 'e' else float(hi); near(quad(lambda x: x ** n * log(x), 1, h, 2000), v, 1e-6); xs = 'x' if n == 1 else 'x^%d' % n; m = n + 1
        q = NC + 'The region R is bounded by the curve with equation y = %s ln x, the x-axis and the line with equation x = %s' % (xs, hi)
        out.append(c5(q + '\nUse integration by parts to find the exact area of R.', [['B1', 'the curve meets the x-axis at x = 1, so the limits are 1 and %s' % hi], ['M1', 'integrates by parts with ln x differentiated: (x^%d)/%d ln x - ∫ (x^%d)/%d dx' % (m, m, n, m) if n > 1 else 'integrates by parts with ln x differentiated: (x^2)/2 ln x - ∫ x/2 dx'], ['A1', '(x^%d)/%d ln x - (x^%d)/%d' % (m, m, m, m * m)], ['dM1', 'substitutes both limits and subtracts'], ['A1', ans]], 'Differentiate the ln x and integrate the power, because that gets rid of the log. The lower limit is not given, so find where the curve crosses the axis.'))
    return out

c6 = F.kind('1.9.4 Numerical methods in context', 'Numerical methods in context', 'fh_num_target', 1660, 'Spec 9.5 (a model reaching a target, sign change and Newton-Raphson; layout of 2024 P1 Q3)')
@F.fam
def f_c6():
    out = []
    for a, b, c, x0, s, v, u in [(6, 1, 14, 5, 'The depth, H cm, of snow on a road t hours after it starts to snow', 'depth of the snow', 'cm'), (20, 2, 50, 5, 'The number, H thousand, of views of a video t days after it is posted', 'number of views', 'thousand'), (15, 3, 40, 5, 'The mass, H grams, of a crystal t days after it starts to grow', 'mass of the crystal', 'grams'), (8, .5, 18, 6, 'The height, H cm, of a seedling t weeks after it is planted', 'height of the seedling', 'cm'), (30, 4, 80, 6, 'The volume, H litres, of rain in a barrel t hours after a storm starts', 'volume of rain', 'litres')]:
        f = lambda t: a * log(t + 1) + b * t - c; d = lambda t: a / (t + 1) + b; r = roots_of(f, .01, 50)[0]; L = math.floor(r); x1 = x0 - f(x0) / d(x0); bt = 't' if b == 1 else '%gt' % b; x0 = L if x0 not in (L, L + 1) else x0; x1 = x0 - f(x0) / d(x0)
        q = '%s is modelled by the equation\nH = %d ln(t + 1) + %s   t ≥ 0\nThe %s reaches %d %s when t = T.' % (s, a, bt, v, c, u); g = bt.replace('t', 'T')
        parts = [('Show that %d ln(T + 1) + %s - %d = 0 has a root between T = %d and T = %d' % (a, g, c, L, L + 1), [['M1', 'at T = %d the value is %s and at T = %d it is %s' % (L, wk(f(L), 3), L + 1, wk(f(L + 1), 3))], ['A1', 'change of sign and the function is continuous, so there is a root between %d and %d' % (L, L + 1)]]),
                 ('Taking %d as a first approximation to T, apply the Newton-Raphson method once to find a second approximation, giving your answer to 2 decimal places.' % x0, [['B1', 'derivative %d/(T + 1) + %g' % (a, b)], ['M1', '%d - (%s)/(%s)' % (x0, wk(f(x0), 4), wk(d(x0), 4))], ['A1', dp(x1, 2)]])]
        out.append(c6(q, parts, 'Get everything on one side before you look for a change of sign. In the Newton-Raphson step the derivative goes on the bottom.'))
    return out
