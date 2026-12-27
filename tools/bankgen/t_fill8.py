"""Grade fill 8 (27 Dec 2026): more B kinds for the Pure topics that ran out first when the paper picker was asked for several
40 mark papers in a row: 1.2.2, 1.4.4, 1.4.6, 1.5.7, 1.8.7. See t_fill1.py."""
import math
from math import sin, cos, tan, log, exp, pi as PI, sqrt as rt
from sympy import Rational as R_, S, sqrt, symbols, series, binomial
from fillkit import Fill, NC, quad, near, dp, sf, fr, pfr, sd, poly_tight as poly_txt

F = Fill(); RATE = F.RATE; register = F.register
QU, GS, BI, PR, IP = '1.2.2 Quadratics', '1.4.4 Geometric series', '1.4.6 Binomial expansion, rational n', '1.5.7 Trig proofs', '1.8.7 Integration by parts'


def one(v, s=''):
    return s if v == 1 and s else '-' + s if v == -1 and s else fr(S(v)) + s


# ================================================================ 1.2.2
a1 = F.kind(QU, 'Completing the square', 'fi_quad_height_model', 1620, 'Spec 2.3 (a maximum from completing the square, in context)')
@F.fam
def f_a1():
    out = []
    for th, h0, a, c, ask in [('A ball is thrown from the top of a wall.\nThe height, H metres, of the ball above the ground, t seconds after it is thrown, is', 3, 5, 2, 'ball'), ('A stone is thrown from a bridge.\nThe height, H metres, of the stone above the river, t seconds after it is thrown, is', 15, 5, 1, 'stone'),
                             ('A firework is launched from a platform.\nThe height, H metres, of the firework above the ground, t seconds after it is launched, is', 2, 5, 4, 'firework'), ('An arrow is fired from a tower.\nThe height, H metres, of the arrow above the ground, t seconds after it is fired, is', 25, 5, 3, 'arrow'),
                             ('A toy rocket is launched from a roof.\nThe height, H metres, of the rocket above the ground, t seconds after it is launched, is', 10, 5, 5, 'rocket')]:
        b = 2 * a * c; top = h0 + a * c * c; land = c + rt(top / a); near(h0 + b * land - a * land ** 2, 0)
        q = th + ' modelled by the equation\nH = %d + %dt - %dt^2,   t ≥ 0' % (h0, b, a)
        parts = [('Write down the height from which the %s starts.' % ask, [['B1', '%d m' % h0]]),
                 ('Write %d + %dt - %dt^2 in the form A - B(t - C)^2, where A, B and C are constants.' % (h0, b, a), [['M1', '-%d(t^2 - %s) + %d' % (a, one(2 * c, 't'), h0)], ['M1', '-%d[(t - %d)^2 - %d] + %d' % (a, c, c * c, h0)], ['A1', '%d - %d(t - %d)^2' % (top, a, c)]]),
                 ('Hence find the greatest height of the %s, and the time at which it reaches this height.' % ask, [['B1ft', '%d m' % top], ['B1ft', '%d second%s' % (c, '' if c == 1 else 's')]]),
                 ('Find the time at which H = 0, giving your answer to 3 significant figures.', [['M1', '(t - %d)^2 = %s' % (c, fr(R_(top, a)))], ['A1', 't = %s, as t ≥ 0' % sf(land)]])]
        out.append(a1(q, parts, 'Completing the square gives the greatest height and its time without any calculus. The bracket is never negative, so H is largest when the bracket is 0.'))
    return out

a2 = F.kind(QU, 'The discriminant', 'fi_quad_no_real_roots', 1640, 'Spec 2.3 with 2.5 (a quadratic inequality in k from the discriminant)')
@F.fam
def f_a2():
    out = []
    for m, n, kind in [(1, 3, 'no'), (2, 5, 'two'), (1, 8, 'no'), (3, 7, 'two'), (2, 12, 'no')]:
        # x^2 + k x + (m k + n) : k^2 - 4 m k - 4 n ; choose (m, n) with m^2 + n square
        D = 16 * m * m + 16 * n; r = sqrt(D); assert r.is_rational, (m, n); lo, hi = (4 * m - r) / 2, (4 * m + r) / 2
        con = 'k^2 - %dk - %d' % (4 * m, 4 * n); q = NC + 'The equation\nx^2 + kx + %sk + %d = 0\nwhere k is a constant, has %s real roots.' % ('' if m == 1 else m, n, 'no' if kind == 'no' else 'two distinct')
        s = '<' if kind == 'no' else '>'
        ans = '%s < k < %s' % (fr(lo), fr(hi)) if kind == 'no' else 'k < %s or k > %s' % (fr(lo), fr(hi))
        for k in (float(lo) - 1, float(lo + hi) / 2, float(hi) + 1): assert (k * k - 4 * (m * k + n) < 0) == (float(lo) < k < float(hi))
        parts = [('Show that %s %s 0' % (con, s), [['M1', 'uses b^2 - 4ac with a = 1, b = k and c = %sk + %d' % ('' if m == 1 else m, n)], ['A1*', 'b^2 - 4ac %s 0 gives the result with no errors seen' % s]]),
                 ('Hence find the set of possible values of k.', [['M1', '(k - %s)(k + %s) = 0' % (fr(hi), fr(-lo))], ['A1', 'critical values k = %s and k = %s' % (fr(lo), fr(hi))], ['M1', 'chooses the %s region' % ('inside' if kind == 'no' else 'outside')], ['A1', ans]])]
        out.append(a2(q, parts, 'Sketch the quadratic in k. It is below the axis between the critical values and above the axis outside them, which tells you which region to choose.'))
    return out

a3 = F.kind(QU, 'Hidden quadratics', 'fi_quad_hidden_power', 1610, 'Spec 2.1 with 2.3 (a quadratic in a power of x)')
@F.fam
def f_a3():
    out = []
    for f, sub, uu, rts, sol, eq, ch in [('√x', 'u = √x', 'u^2 - 7u + 12 = 0', (3, 4), 'x = 9 or x = 16', 'x - 7√x + 12 = 0', lambda x: x - 7 * rt(x) + 12), ('√x', 'u = √x', '2u^2 - 11u + 5 = 0', (R_(1, 2), 5), 'x = 1/4 or x = 25', '2x + 5 = 11√x', lambda x: 2 * x + 5 - 11 * rt(x)),
                                        ('x^(1/3)', 'u = x^(1/3)', 'u^2 - 5u + 6 = 0', (2, 3), 'x = 8 or x = 27', 'x^(2/3) - 5x^(1/3) + 6 = 0', lambda x: x ** (2 / 3) - 5 * x ** (1 / 3) + 6), ('x^2', 'u = x^2', 'u^2 - 13u + 36 = 0', (4, 9), 'x = ±2 or x = ±3', 'x^4 + 36 = 13x^2', lambda x: x ** 4 + 36 - 13 * x * x),
                                        ('x^3', 'u = x^3', 'u^2 - 26u - 27 = 0', (-1, 27), 'x = -1 or x = 3', 'x^6 - 26x^3 = 27', lambda x: x ** 6 - 26 * x ** 3 - 27)]:
        xs = {'√x': [float(r) ** 2 for r in rts], 'x^(1/3)': [8, 27], 'x^2': [-2, 2, -3, 3], 'x^3': [-1, 3]}[f]
        for x in xs: near(ch(x), 0, 1e-9)
        a = 2 if uu.startswith('2') else 1
        fac = '(2u - 1)(u - 5) = 0' if a == 2 else '(u %s %s)(u - %s) = 0' % ('+' if rts[0] < 0 else '-', fr(abs(rts[0])), rts[1])
        q = NC.rstrip('\n')
        parts = [('Use the substitution %s to write the equation\n%s\nas a quadratic equation in u.' % (sub, eq), [['B1', uu]]),
                 ('Hence solve %s' % eq, [['M1', fac], ['A1', 'u = %s or u = %s' % (fr(rts[0]), rts[1])], ['M1', 'uses %s = u for at least one value of u' % f], ['A1', sol]])]
        out.append(a3(q, parts, 'Solving for u is only half of the job. Undo the substitution at the end, because the question asks for x.'))
    return out

# ================================================================ 1.4.4
b1 = F.kind(GS, 'Problems in context', 'fi_gp_bounce', 1650, 'Spec 4.5 with 4.6 (terms and a sum to infinity in context)')
@F.fam
def f_b1():
    out = []
    for h, r, n in [(2, R_(3, 4), 4), (5, R_(3, 5), 3), (3, R_(2, 3), 5), (10, R_(1, 2), 4), (4, R_(7, 10), 4)]:
        hn = h * r ** n; tot = h + 2 * h * r / (1 - r); chk = h + 2 * sum(float(h * r ** k) for k in range(1, 400)); near(chk, float(tot), 1e-9)
        lim = next(k for k in range(1, 60) if float(h * r ** k) < .1)
        q = 'A ball is dropped from a height of %d metres onto a horizontal floor.\nAfter each bounce, the ball rises to %s of the height from which it last fell.' % (h, fr(r))
        parts = [('Find the height to which the ball rises after bounce number %d.\nGive your answer to 3 significant figures.' % n, [['M1', '%d × (%s)^%d' % (h, fr(r), n)], ['A1', '%s m' % sf(hn)]]),
                 ('Find the number of the first bounce after which the ball rises to less than 10 cm.', [['M1', '%d × (%s)^n < 0.1, and takes logs or tries values of n' % (h, fr(r))], ['A1', 'bounce number %d' % lim]]),
                 ('Find the total distance that the ball travels before it stops, according to this model.', [['M1', 'the distances up form a geometric series with first term %s and common ratio %s, so the sum to infinity is %s' % (fr(h * r), fr(r), fr(h * r / (1 - r)))], ['M1', '%d + 2 × %s' % (h, fr(h * r / (1 - r)))], ['A1', '%s m' % fr(tot)]])]
        out.append(b1(q, parts, 'After the first drop, the ball goes up and then down by the same distance each time. That is why the sum is doubled, but the first height is counted only once.'))
    return out

b2 = F.kind(GS, 'nth term', 'fi_gp_two_terms', 1600, 'Spec 4.5 (the first term and the ratio from two terms)')
@F.fam
def f_b2():
    out = []
    for a, r, i, j, n in [(48, R_(1, 2), 2, 5, 8), (54, R_(1, 3), 2, 5, 6), (3, S(2), 3, 6, 10), (250, R_(2, 5), 2, 5, 6), (81, R_(2, 3), 2, 5, 7)]:
        ti, tj = a * r ** (i - 1), a * r ** (j - 1); sn = a * (1 - r ** n) / (1 - r); near(sum(float(a * r ** k) for k in range(n)), float(sn), 1e-9); nm = {2: 'second', 3: 'third', 5: 'fifth', 6: 'sixth'}
        q = 'The %s term of a geometric series is %s and the %s term is %s\nThe common ratio of the series is a real number.' % (nm[i], fr(ti), nm[j], fr(tj))
        parts = [('Show that the common ratio of the series is %s' % fr(r), [['M1', 'r^%d = %s ÷ %s' % (j - i, fr(tj), fr(ti))], ['A1*', 'r^%d = %s, so r = %s' % (j - i, fr(r ** (j - i)), fr(r))]]),
                 ('Find the first term of the series.', [['B1', '%d' % a]]),
                 ('Find the sum of the first %d terms of the series, giving your answer to the nearest whole number.' % n, [['M1', '(%d(1 - (%s)^%d))/(1 - %s)' % (a, fr(r), n, fr(r)) if r < 1 else '(%d(2^%d - 1))/(2 - 1)' % (a, n)], ['A1', dp(sn, 0)]])]
        out.append(b2(q, parts, 'Dividing one term by the other removes the first term and leaves a power of r. The power is the difference between the positions of the two terms.'))
    return out

# ================================================================ 1.4.6
x = symbols('x')
def coeffs(c, d, n, k=4): return [S(c) ** (n - i) * S(d) ** i * binomial(n, i) for i in range(k)]
def ptx(co): return poly_txt([(v, '' if i == 0 else 'x' if i == 1 else 'x^%d' % i) for i, v in enumerate(co) if v != 0])

c1 = F.kind(BI, 'Expanding with rational n', 'fi_bin_negative_power', 1610, 'Spec 4.1 (a factor taken out, a negative power and its range)')
@F.fam
def f_c1():
    out = []
    for c, d, n in [(2, 3, -2), (3, -1, -2), (2, -1, -3), (5, 2, -1), (4, -3, -1)]:
        co = coeffs(c, d, n); ser = series((c + d * x) ** n, x, 0, 4).removeO(); assert all(ser.coeff(x, i) == co[i] for i in range(4)); lim = R_(c, abs(d)); br = '%d %s %sx' % (c, '+' if d > 0 else '-', '' if abs(d) == 1 else abs(d))
        q = 'f(x) = (%s)^(%d)     |x| < k' % (br, n); u = R_(d, c); X = (1 if u > 0 else -1) * R_(1, 10); val = float(c + d * X) ** n; ap = sum(float(co[i] * X ** i) for i in range(4))
        parts = [('Find the first four terms, in ascending powers of x, of the binomial expansion of f(x), giving each coefficient in its simplest form.', [['B1', 'takes out %s, leaving (1 %s %sx)^(%d)' % (fr(S(c) ** n), '+' if u > 0 else '-', pfr(abs(u)), n)], ['M1', 'uses the binomial expansion with n = %d and (%sx)' % (n, pfr(u))], ['A1', 'at least two terms after the first are correct'], ['A1', ptx(co)]]),
                 ('State the greatest possible value of k.', [['B1', 'k = %s' % fr(lim)]])]
        out.append(c1(q, parts, 'The formula needs the bracket to start with 1. Take the number out first, with its power, and remember that it multiplies every term at the end.'))
    return out

c2 = F.kind(BI, 'Finding unknowns', 'fi_bin_unknown_a', 1660, 'Spec 4.1 (a constant from one coefficient)')
@F.fam
def f_c2():
    out = []
    for n, a in [(R_(1, 2), 4), (-2, 3), (R_(1, 3), 6), (-1, 5), (R_(-1, 2), 2)]:
        co = [S(a) ** i * binomial(S(n), i) for i in range(4)]; ntx = '(%s)' % fr(S(n)) if S(n).q != 1 or n < 0 else fr(S(n)); b2_ = binomial(S(n), 2)
        q = 'The binomial expansion, in ascending powers of x, of (1 + ax)^%s, where a is a positive constant, is\n1 + bx + %s + cx^3 + ...\nwhere b and c are constants.' % (ntx, one(co[2], 'x^2') if S(co[2]).q == 1 else pfr(co[2]) + 'x^2')
        parts = [('Find the value of a.', [['M1', '(%s × %s)/2 × a^2 = %s' % (('(%s)' % fr(S(n)) if n < 0 else fr(S(n))), '(%s)' % fr(S(n) - 1), fr(co[2]))], ['M1', 'a^2 = %d' % (a * a)], ['A1', 'a = %d, as a > 0' % a]]),
                 ('Find the value of b and the value of c.', [['B1ft', 'b = %s' % fr(co[1])], ['B1', 'c = %s' % fr(co[3])]]),
                 ('State the range of values of x for which the expansion is valid.', [['B1ft', '|x| < %s' % fr(R_(1, a))]])]
        assert b2_ * a * a == co[2]
        out.append(c2(q, parts, 'Compare the x^2 terms first, because they contain only one unknown. Keep a in brackets when you square it, so that the number is squared as well.'))
    return out

c3 = F.kind(BI, 'Expanding with rational n', 'fi_bin_times_linear', 1670, 'Spec 4.1 (an expansion multiplied by a linear bracket)')
@F.fam
def f_c3():
    out = []
    for a, n, p, r in [(2, R_(1, 2), 3, 1), (-4, R_(1, 2), 1, 2), (3, R_(-1, 1), 2, -1), (-2, R_(-1, 2), 4, 1), (3, R_(1, 3), 1, -2)]:
        co = [S(a) ** i * binomial(n, i) for i in range(3)]; pr = [p * co[0], p * co[1] + r * co[0], p * co[2] + r * co[1]]; ser = series((p + r * x) * (1 + a * x) ** n, x, 0, 3).removeO().expand(); assert all(ser.coeff(x, i) == pr[i] for i in range(3))
        br = '(1 %s %dx)^(%s)' % ('+' if a > 0 else '-', abs(a), fr(n)); lin = '%d %s %sx' % (p, '+' if r > 0 else '-', '' if abs(r) == 1 else abs(r))
        parts = [('Find the first three terms, in ascending powers of x, of the binomial expansion of\n%s\ngiving each term in simplest form.' % br, [['M1', 'uses the binomial expansion with n = %s and (%dx)' % (fr(n), a)], ['A1', '%s' % ptx(co[:2])], ['A1', ptx(co)]]),
                 ('Hence find the first three terms, in ascending powers of x, of the expansion of\n(%s)%s' % (lin, br), [['M1', '(%s)(%s), keeping every term up to x^2' % (lin, ptx(co))], ['A1', ptx(pr)]]),
                 ('State the range of values of x for which these expansions are valid.', [['B1', '|x| < %s' % fr(R_(1, abs(a)))]])]
        out.append(c3('In this question you should show all stages of your working.', parts, 'Two products make the x^2 term: the number times x^2, and the x term times the x term. Missing the second one is the usual slip.'))
    return out

# ================================================================ 1.5.7
d1 = F.kind(PR, 'Proving identities', 'fi_id_addition_solve', 1640, 'Spec 5.6 with 5.7 and 5.8 (addition formulae, then an equation)')
@F.fam
def f_d1():
    out = []
    for lhs, rhs, r1, eq, st, sols, L, Rr in [
            ('cos (x - 60°) + cos (x + 60°)', 'cos x', 'cos x cos 60° + sin x sin 60° + cos x cos 60° - sin x sin 60°', '= √3 sin x', 'tan x = 1/√3', (30, 210), lambda t: cos(t - PI / 3) + cos(t + PI / 3), cos),
            ('sin (x + 60°) - sin (x - 60°)', '√3 cos x', 'sin x cos 60° + cos x sin 60° - sin x cos 60° + cos x sin 60°', '= sin x', 'tan x = √3', (60, 240), lambda t: sin(t + PI / 3) - sin(t - PI / 3), lambda t: rt(3) * cos(t)),
            ('sin (x + 45°) + sin (x - 45°)', '√2 sin x', 'sin x cos 45° + cos x sin 45° + sin x cos 45° - cos x sin 45°', '= √2 cos x', 'tan x = 1', (45, 225), lambda t: sin(t + PI / 4) + sin(t - PI / 4), lambda t: rt(2) * sin(t)),
            ('cos (x - 30°) - cos (x + 30°)', 'sin x', 'cos x cos 30° + sin x sin 30° - cos x cos 30° + sin x sin 30°', '= -cos x', 'tan x = -1', (135, 315), lambda t: cos(t - PI / 6) - cos(t + PI / 6), sin),
            ('sin (x + 30°) + sin (x - 30°)', '√3 sin x', 'sin x cos 30° + cos x sin 30° + sin x cos 30° - cos x sin 30°', '= 3 cos x', 'tan x = √3', (60, 240), lambda t: sin(t + PI / 6) + sin(t - PI / 6), lambda t: rt(3) * sin(t))]:
        for t in (.4, 1.9, 4.4): near(L(t), Rr(t))
        RHS = {'= √3 sin x': lambda t: rt(3) * sin(t), '= sin x': sin, '= √2 cos x': lambda t: rt(2) * cos(t), '= -cos x': lambda t: -cos(t), '= 3 cos x': lambda t: 3 * cos(t)}[eq]
        for a in sols: near(L(math.radians(a)), RHS(math.radians(a)))
        parts = [('Show that\n%s ≡ %s' % (lhs, rhs), [['M1', 'uses an addition formula for at least one term'], ['A1', r1], ['A1*', 'uses the exact values and simplifies with no errors seen']]),
                 ('Hence solve, for 0 ≤ x < 360°, the equation\n%s %s' % (lhs, eq), [['M1', st], ['A1', 'x = %d°' % sols[0]], ['A1', 'x = %d°, and no others' % sols[1]]])]
        out.append(d1(NC.rstrip('\n'), parts, 'Expand both brackets and one pair of terms cancels. The word "hence" means that you put the short form into the equation, which then becomes a value for tan x.'))
    return out

d2 = F.kind(PR, 'Proving identities', 'fi_id_double_solve', 1660, 'Spec 5.6 with 5.7 and 5.8 (a sum of ratios as one double angle, then solved)')
@F.fam
def f_d2():
    out = []
    for lhs, rhs, r1, r2, v, eqn, sols, L, Rr in [
            ('tan θ + cot θ', '2 cosec 2θ', '(sin θ)/(cos θ) + (cos θ)/(sin θ) = (sin^2 θ + cos^2 θ)/(sin θ cos θ)', '1/((1/2) sin 2θ)', 4, 'sin 2θ = 1/2', (15, 75), lambda t: tan(t) + 1 / tan(t), lambda t: 2 / sin(2 * t)),
            ('cot θ - tan θ', '2 cot 2θ', '(cos θ)/(sin θ) - (sin θ)/(cos θ) = (cos^2 θ - sin^2 θ)/(sin θ cos θ)', '(cos 2θ)/((1/2) sin 2θ)', 2, 'tan 2θ = 1', (22.5, 112.5), lambda t: 1 / tan(t) - tan(t), lambda t: 2 / tan(2 * t)),
            ('(cos θ)/(1 - sin θ) + (1 - sin θ)/(cos θ)', '2 sec θ', '(cos^2 θ + (1 - sin θ)^2)/((1 - sin θ) cos θ)', '(2 - 2 sin θ)/((1 - sin θ) cos θ)', 4, 'cos θ = 1/2', (60,), lambda t: cos(t) / (1 - sin(t)) + (1 - sin(t)) / cos(t), lambda t: 2 / cos(t)),
            ('(sin θ)/(1 + cos θ) + (1 + cos θ)/(sin θ)', '2 cosec θ', '(sin^2 θ + (1 + cos θ)^2)/((1 + cos θ) sin θ)', '(2 + 2 cos θ)/((1 + cos θ) sin θ)', 4, 'sin θ = 1/2', (30, 150), lambda t: sin(t) / (1 + cos(t)) + (1 + cos(t)) / sin(t), lambda t: 2 / sin(t))]:
        for t in (.31, .83, 2.2): near(L(t), Rr(t))
        for a in sols: near(L(math.radians(a)), v)
        found = sum(1 for i in range(1, 1800) if i != 900 and abs(L(math.radians(i / 10 + 1e-7)) - v) < 1e-4); assert found == len(sols), (lhs, found)
        parts = [('Prove that\n%s ≡ %s' % (lhs, rhs), [['M1', 'writes as one fraction with a common denominator'], ['A1', r1], ['A1*', '= %s, which gives the result' % r2]]),
                 ('Hence solve, for 0 < θ < 180°, the equation\n%s = %d' % (lhs, v), [['M1', eqn], ['A1', 'θ = %s°' % sols[0]], ['A1', ('θ = %s°, and no others' % sols[1]) if len(sols) > 1 else 'states no other solutions in the range']])]
        out.append(d2(NC.rstrip('\n'), parts, 'One common denominator brings out sin^2 θ + cos^2 θ, or a double angle. In part (b) the short side of the identity leaves a single trig function to solve.'))
    return out

d3 = F.kind(PR, 'Proving identities', 'fi_id_find_error', 1630, 'Spec 5.8 with 1.1 (a flawed proof corrected)')
@F.fam
def f_d3():
    out = []
    for idn, l1, l2, l3, bad, why, good, L, Rr in [
            ('(1 - cos 2θ)/(1 + cos 2θ) ≡ tan^2 θ', '(1 - cos 2θ)/(1 + cos 2θ) ≡ (1 - 1 - 2 sin^2 θ)/(1 + 2 cos^2 θ - 1)', '≡ (-2 sin^2 θ)/(2 cos^2 θ)', '≡ -tan^2 θ', 1, 'the bracket was left out: 1 - (1 - 2 sin^2 θ) = 2 sin^2 θ', ['(1 - (1 - 2 sin^2 θ))/(1 + (2 cos^2 θ - 1))', '(2 sin^2 θ)/(2 cos^2 θ) = tan^2 θ'], lambda t: (1 - cos(2 * t)) / (1 + cos(2 * t)), lambda t: tan(t) ** 2),
            ('sec^2 θ + cosec^2 θ ≡ sec^2 θ cosec^2 θ', 'sec^2 θ + cosec^2 θ ≡ 1/(cos^2 θ) + 1/(sin^2 θ)', '≡ 1/(cos^2 θ + sin^2 θ)', '≡ 1', 2, 'fractions cannot be added by adding their denominators', ['(sin^2 θ + cos^2 θ)/(sin^2 θ cos^2 θ)', '1/(sin^2 θ cos^2 θ) = sec^2 θ cosec^2 θ'], lambda t: 1 / cos(t) ** 2 + 1 / sin(t) ** 2, lambda t: 1 / cos(t) ** 2 / sin(t) ** 2),
            ('(sin θ + cos θ)^2 ≡ 1 + sin 2θ', '(sin θ + cos θ)^2 ≡ sin^2 θ + cos^2 θ', '≡ 1', '≡ 1 + sin 2θ, when sin 2θ = 0', 1, 'the middle term 2 sin θ cos θ was left out when the bracket was squared', ['sin^2 θ + 2 sin θ cos θ + cos^2 θ', '1 + 2 sin θ cos θ = 1 + sin 2θ'], lambda t: (sin(t) + cos(t)) ** 2, lambda t: 1 + sin(2 * t)),
            ('(cos 2θ)/(cos θ + sin θ) ≡ cos θ - sin θ', '(cos 2θ)/(cos θ + sin θ) ≡ (cos^2 θ - sin^2 θ)/(cos θ + sin θ)', '≡ (cos^2 θ)/(cos θ) - (sin^2 θ)/(sin θ)', '≡ cos θ - sin θ', 2, 'a fraction cannot be split over two terms in its denominator, although the last line is correct', ['((cos θ - sin θ)(cos θ + sin θ))/(cos θ + sin θ)', 'cancels cos θ + sin θ to give cos θ - sin θ'], lambda t: cos(2 * t) / (cos(t) + sin(t)), lambda t: cos(t) - sin(t)),
            ('(tan^2 θ)/(1 + tan^2 θ) ≡ sin^2 θ', '(tan^2 θ)/(1 + tan^2 θ) ≡ (tan^2 θ)/1 + (tan^2 θ)/(tan^2 θ)', '≡ tan^2 θ + 1', '≡ sec^2 θ', 1, 'a fraction cannot be split over two terms in its denominator', ['(tan^2 θ)/(sec^2 θ)', '(sin^2 θ)/(cos^2 θ) × cos^2 θ = sin^2 θ'], lambda t: tan(t) ** 2 / (1 + tan(t) ** 2), lambda t: sin(t) ** 2)]:
        for t in (.3, 1.1, 2.6): near(L(t), Rr(t))
        q = 'A student was asked to prove that\n%s\nThe student wrote\nLine 1: %s\nLine 2: %s\nLine 3: %s' % (idn, l1, l2, l3)
        parts = [('Identify the line in which the student first makes a mistake, and explain the mistake.', [['B1', 'line %d' % bad], ['B1', why]]),
                 ('Write out a correct proof.', [['M1', good[0]], ['A1*', good[1] + ', with no errors seen']])]
        out.append(d3(q, parts, 'Check each line against the one before it, not against the answer. A wrong step can still lead to the right last line, and it loses the marks.'))
    return out

# ================================================================ 1.8.7
e1 = F.kind(IP, 'Integration by parts', 'fi_parts_linear_exp', 1640, 'Spec 8.5 (a linear bracket times an exponential, then a value)')
@F.fam
def f_e1():
    out = []
    for a, b, k, u in [(2, 1, 1, 1), (1, 3, 1, 2), (4, -1, 2, 1), (3, 2, 1, 1), (1, -2, 1, 3)]:
        # int (ax+b) e^{kx} = ((ax+b)/k - a/k^2) e^{kx}
        c0 = R_(b, k) - R_(a, k * k); c1_ = R_(a, k); G = lambda v: (float(c1_) * v + float(c0)) * exp(k * v); near(quad(lambda v: (a * v + b) * exp(k * v), 0, u), G(u) - G(0), 1e-7)
        A = c1_ * u + c0; ex = 'e^x' if k == 1 else 'e^(%dx)' % k; ep = 'e' if k * u == 1 else 'e^%d' % (k * u); lin = poly_txt([(a, 'x'), (b, '')]); G2 = poly_txt([(c1_, 'x'), (c0, '')]); ans = '%s%s%s' % ((one(A, ep) if S(A).q == 1 else pfr(A) + ep), '' if c0 == 0 else ' - ' if c0 > 0 else ' + ', '' if c0 == 0 else fr(abs(c0))) if A else fr(-c0)
        parts = [('Use integration by parts to find\n∫ (%s)%s dx' % (lin, ex), [['M1', 'uses u = %s and dv/dx = %s' % (lin, ex)], ['A1', '%s(%s)%s - ∫ %s%s dx' % ('' if k == 1 else '(1/%d)' % k, lin, ex, fr(c1_) if c1_ != 1 else '', ex)], ['A1', '(%s)%s + c' % (G2, ex)]]),
                 ('Hence find the exact value of\nint_0^%d (%s)%s dx' % (u, lin, ex), [['M1', 'uses the limits %d and 0 in the correct order' % u], ['A1', ans]])]
        out.append(e1(NC.rstrip('\n'), parts, 'Let u be the bracket, because it becomes a number when you differentiate it. At x = 0 the exponential is 1, not 0, so the lower limit still counts.'))
    return out

e2 = F.kind(IP, 'Integration by parts', 'fi_parts_ln_alone', 1660, 'Spec 8.5 (a logarithm integrated as 1 times ln)')
@F.fam
def f_e2():
    out = []
    for m, lo, hi, a1_ in [(1, 1, 4, None), (2, 1, 3, None), (1, 2, 6, None), (3, 1, 2, None), (1, 1, 8, None)]:
        f = lambda v: log(m * v); G = lambda v: v * log(m * v) - v; near(quad(f, lo, hi), G(hi) - G(lo), 1e-8)
        ln = lambda n: '' if n == 1 else 'ln %d' % n; mx = 'x' if m == 1 else '%dx' % m; t1 = '%d ln %d' % (hi, m * hi); t2 = '' if m * lo == 1 else ' - %sln %d' % ('' if lo == 1 else '%d ' % lo, m * lo)
        q = NC.rstrip('\n')
        parts = [('Show that\n∫ ln (%s) dx = x ln (%s) - x + c' % (mx, mx) if m != 1 else 'Show that\n∫ ln x dx = x ln x - x + c', [['M1', 'writes the integral as ∫ 1 × ln (%s) dx and uses parts with u = ln (%s)' % (mx, mx) if m != 1 else 'writes the integral as ∫ 1 × ln x dx and uses parts with u = ln x'], ['A1', 'x ln (%s) - ∫ x × 1/x dx' % mx if m != 1 else 'x ln x - ∫ x × 1/x dx'], ['A1*', 'completes the integration, including + c, with no errors seen']]),
                 ('The region R is bounded by the curve with equation y = ln %s, the x-axis and the lines with equations x = %d and x = %d\nFind the exact area of R.' % (mx if m == 1 else '(%s)' % mx, lo, hi), [['M1', 'uses the limits %d and %d' % (hi, lo)], ['A1', '%s%s - %d' % (t1, t2, hi - lo)]])]
        near(eval('%d*log(%d)' % (hi, m * hi)) - (lo * log(m * lo)) - (hi - lo), quad(f, lo, hi), 1e-8)
        out.append(e2(q, parts, 'You cannot integrate ln directly, but you can differentiate it. Writing 1 × ln x gives you something to integrate, which is the 1.'))
    return out
