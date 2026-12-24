"""Stretch set: Trigonometry (1.5.0 to 1.5.8)."""
from lib import *

T = Topic('trigonometry', 'Trigonometry')
S = T.S
pi, sqrt, ln, e, m = mp.pi, mp.sqrt, mp.log, mp.e, mp.mpf
sin, cos, tan = mp.sin, mp.cos, mp.tan


def c():
    def ang(a, b, cc): return mp.acos(((a + b) ** 2 + (a + cc) ** 2 - (b + cc) ** 2) / (2 * (a + b) * (a + cc)))
    A, B, C = ang(m(1), 2, 3), ang(m(2), 1, 3), ang(m(3), 1, 2)
    eq(A, pi / 2); eq(6 - (A + 4 * B + 9 * C) / 2, 6 - 5 * pi / 2 + m(5) / 2 * mp.atan(m(4) / 3))
    eq(ang(m(2), 3, 10), pi / 2)
    eq(ang(2 / sqrt(3) - 1, 1, 1), 2 * pi / 3)
S(['1.5.0', '1.2.5', '1.2.1'], 'Three touching circles', SHOW + '''Three circles with centres A, B and C have radii a, b and c. Each circle touches the other two externally, so that AB = a + b, BC = b + c and CA = c + a.''', [
 ('Show that cos A = 1 - (2bc)/((a + b)(a + c))', '''
M1 cos A = ((a + b)^2 + (a + c)^2 - (b + c)^2)/(2(a + b)(a + c))
A1 the top is 2a^2 + 2ab + 2ac - 2bc = 2(a + b)(a + c) - 4bc
A1* cos A = 1 - (2bc)/((a + b)(a + c)), cso'''),
 ('Hence show that angle A is a right angle if and only if a(a + b + c) = bc', '''
M1 cos A = 0 exactly when (a + b)(a + c) = 2bc
A1* a^2 + ab + ac + bc = 2bc, so a(a + b + c) = bc, and each step can be reversed, cso'''),
 ('Given that a = 1, b = 2 and c = 3, find the exact area of the region enclosed between the three circles. Give your answer in the form p + q pi + r arctan(4/3), where p, q and r are rational.', '''
B1 1 x 6 = 2 x 3, so angle A = pi/2 and the triangle has sides 3, 4, 5 and area 6
B1 angle B = arctan(4/3) and angle C = pi/2 - arctan(4/3)
M1 area = 6 - (1/2)(1^2)(pi/2) - (1/2)(2^2) arctan(4/3) - (1/2)(3^2)(pi/2 - arctan(4/3))
A1 6 - (5/2) pi + (5/2) arctan(4/3)'''),
 ('''In a different arrangement, b = c = 1 and angle A = 2pi/3
Find the exact value of a.''', '''
M1 -1/2 = 1 - 2/(a + 1)^2
A1 (a + 1)^2 = 4/3, so a = 2/sqrt(3) - 1 oe''')],
 'The cosine rule is done entirely in letters, and the region is a triangle with three different sectors removed.', c)


def c():
    f = lambda t: 1 + 2 * t * sin(2 * t) - cos(4 * t); t = m('1e-6')
    eq(f(t) / (t * tan(t)), 12, 1e-9); eq(sin(2 * t) / tan(4 * t), .5, 1e-9)
    eq((sqrt(4 + f(t)) - 2) / t ** 2, 3, 1e-9)
    a = sqrt(f(m('.1'))); err = (2 * sqrt(3) * m('.1') - a) / a * 100; assert mp.nstr(err, 2) == '0.56', err
S(['1.5.1', '1.4.6', '1.2.2'], 'Two constants from two approximations', SHOW + '''a and b are positive constants.
When theta is small and measured in radians, and theta != 0,
(1 + a theta sin 2theta - cos b theta)/(theta tan theta) is approximately 12
(sin a theta)/(tan b theta) is approximately 1/2''', [
 ('Find the value of a and the value of b.', '''
M1 sin 2theta is about 2theta, tan theta is about theta and cos b theta is about 1 - (1/2)b^2 theta^2
A1 2a + (1/2)b^2 = 12
B1 a/b = 1/2, so b = 2a
M1 2a + 2a^2 = 12, so (a + 3)(a - 2) = 0
A1 a = 2 and b = 4, rejecting a = -3'''),
 ('''f(theta) = sqrt(1 + 2theta sin 2theta - cos 4theta), theta > 0
Show that f(theta) is approximately 2sqrt(3) theta when theta is small, and find, to 2 significant figures, the percentage error in using this approximation when theta = 0.1''', '''
M1 1 + 4theta^2 - (1 - 8theta^2) = 12theta^2
A1 f(theta) is about sqrt(12theta^2) = 2sqrt(3) theta, since theta > 0
M1 (0.34641 - 0.34449)/0.34449 x 100, with the calculator in radians
A1 0.56%'''),
 ('Find the limit, as theta -> 0, of (sqrt(4 + (f(theta))^2) - 2)/theta^2', '''
M1 sqrt(4 + 12theta^2) = 2(1 + 3theta^2)^(1/2), which is 2(1 + (3/2)theta^2 + ...)
A1 (2 + 3theta^2 - 2)/theta^2 -> 3''')],
 'The small-angle results give simultaneous equations, and the last part needs a binomial expansion on top.', c)


def c():
    f = lambda x: sin(x) + sin(2 * x) + sin(3 * x)
    r = roots(f, -.1, 2 * pi - .1, 3000); assert len(r) == 6; eq(sum(r), 5 * pi, 1e-9)
    eq(sum(sum(r) + 6 * 2 * pi * j for j in range(20)), 2380 * pi, 1e-9)
    g = lambda x: f(x) - 1 - cos(x) - cos(2 * x)
    w = [pi / 6, pi / 2, 2 * pi / 3, 5 * pi / 6, 4 * pi / 3, 3 * pi / 2]; s = roots(g, 0, 2 * pi, 3000); assert len(s) == 6
    for a, b in zip(s, w): eq(a, b)
S(['1.5.6', '1.5.5', '1.4.3'], 'Add up every solution', SHOW + 'f(x) = sin x + sin 2x + sin 3x', [
 ('By writing sin x as sin(2x - x) and sin 3x as sin(2x + x), show that f(x) = sin 2x (1 + 2 cos x)', '''
M1 sin(2x - x) + sin(2x + x) = 2 sin 2x cos x
A1* f(x) = 2 sin 2x cos x + sin 2x = sin 2x (1 + 2 cos x), cso'''),
 ('Find the sum of all the solutions of f(x) = 0 in the interval 0 <= x < 40pi', '''
M1 sin 2x = 0 or cos x = -1/2
A1 for 0 <= x < 2pi: x = 0, pi/2, pi, 3pi/2 and x = 2pi/3, 4pi/3
M1 these solutions have sum 5pi. In each later interval of length 2pi every solution is 2pi larger, so the sum is 12pi larger
M1 there are 20 such intervals: an arithmetic series with first term 5pi and common difference 12pi, (20/2)(10pi + 19 x 12pi)
A1 2380pi'''),
 ('Solve, for 0 <= x < 2pi, the equation sin x + sin 2x + sin 3x = 1 + cos x + cos 2x', '''
M1 1 + cos 2x + cos x = 2 cos^2 x + cos x = cos x (1 + 2 cos x)
A1 (1 + 2 cos x)(2 sin x cos x - cos x) = 0
M1 cos x (1 + 2 cos x)(2 sin x - 1) = 0
A1 two of the three pairs: x = pi/2, 3pi/2; x = 2pi/3, 4pi/3; x = pi/6, 5pi/6
A1 all of these solutions and no others''')],
 'The factor 1 + 2 cos x has to be found on both sides, and must not be divided out.', c)


def c():
    f = lambda x: (sin(x) + 2) / (cos(x) + 3)
    v = [f(2 * pi * i / 4000) for i in range(4000)]
    eq(max(v), (3 + sqrt(3)) / 4, 1e-6); eq(min(v), (3 - sqrt(3)) / 4, 1e-6)
    eq(mp.atan((3 + sqrt(3)) / 4) - mp.atan((3 - sqrt(3)) / 4), 2 * mp.asin(1 / sqrt(13)))
    k = (3 + sqrt(3)) / 4; x = pi - mp.atan(1 / k); eq(f(x), k)
S(['1.5.5', '1.3.1', '1.2.4', '1.2.2'], 'The range of a quotient', SHOW + '''f(x) = (sin x + 2)/(cos x + 3), x in R''', [
 ('Given that f(x) = k, show that sin x - k cos x = 3k - 2', '''
B1 sin x + 2 = k cos x + 3k, so sin x - k cos x = 3k - 2'''),
 ('By writing sin x - k cos x in the form R sin(x - alpha), find the exact range of f.', '''
M1 R = sqrt(1 + k^2)
M1 a value of x exists exactly when -R <= 3k - 2 <= R, so (3k - 2)^2 <= 1 + k^2
A1 8k^2 - 12k + 3 <= 0
A1 (3 - sqrt(3))/4 <= f(x) <= (3 + sqrt(3))/4'''),
 ('The point P(cos x, sin x) moves round the circle with equation X^2 + Y^2 = 1, and A is the point (-3, -2). Explain what f(x) represents, and hence find the exact acute angle between the two tangents from A to the circle, in the form 2 arcsin(p).', '''
B1 f(x) is the gradient of the line AP
M1 the distance from A to the centre is sqrt(13), and the radius to a point of contact is perpendicular to the tangent
A1 half the angle has sine 1/sqrt(13), so the angle is 2 arcsin(1/sqrt(13))'''),
 ('Use your answers to deduce the exact value of tan(2 arcsin(1/sqrt(13))) in two different ways.', '''
M1 the greatest and least gradients g_1 and g_2 are those of the tangents, so tan of the angle between them is (g_1 - g_2)/(1 + g_1 g_2)
A1 (sqrt(3)/2)/(1 + 6/16) = (4sqrt(3))/11
M1 if sin beta = 1/sqrt(13) then tan beta = 1/sqrt(12), and tan 2beta = (2/sqrt(12))/(1 - 1/12)
A1 (12/11)(1/sqrt(3)) = (4sqrt(3))/11, the same value''')],
 'A range is found from the condition for a trig equation to have a solution, then read as a tangent problem.', c)


def c():
    cs, ct = mp.csc, mp.cot
    x = m('.37'); eq(cs(2 * x) + ct(2 * x), ct(x))
    r = roots(lambda x: (cs(4 * x) + ct(4 * x) - mp.tan(x)) * mp.sin(4 * x) * mp.cos(x), .001, pi - m('.001'))
    r = [v for v in r if abs(mp.sin(4 * v)) > 1e-6 and abs(mp.cos(v)) > 1e-6]
    assert len(r) == 2; eq(r[0], pi / 6); eq(r[1], 5 * pi / 6)
    for n in (1, 3, 6): eq(sum(cs(2 ** k * x) for k in range(1, n + 1)), ct(x) - ct(2 ** n * x), 1e-9)
    assert abs(sum(cs(2 ** k * pi / 15) for k in range(1, 5))) < 1e-20
S(['1.5.3', '1.5.7', '1.5.6', '1.5.5', '1.4.2'], 'A chain of cosecants', SHOW, [
 ('Prove that cosec 2x + cot 2x = cot x, where x is not a multiple of pi/2', '''
M1 cosec 2x + cot 2x = (1 + cos 2x)/sin 2x
M1 = (2 cos^2 x)/(2 sin x cos x)
A1* = cos x/sin x = cot x, cso'''),
 ('Hence solve, for 0 < x < pi, the equation cosec 4x + cot 4x = tan x', '''
M1 part (a) with 2x in place of x gives cot 2x = tan x
M1 (1 - tan^2 x)/(2 tan x) = tan x
A1 tan^2 x = 1/3
A1 x = pi/6 and x = 5pi/6'''),
 ('Show that sum_(r=1)^n cosec(2^r x) = cot x - cot(2^n x), where x is such that every term is defined.', '''
M1 part (a) gives cosec 2x = cot x - cot 2x, and in the same way cosec(2^r x) = cot(2^(r-1) x) - cot(2^r x)
M1 writes out the sum: (cot x - cot 2x) + (cot 2x - cot 4x) + ... + (cot(2^(n-1) x) - cot(2^n x))
A1* every term cancels except the first and the last, leaving cot x - cot(2^n x), cso'''),
 ('Hence show that cosec(2pi/15) + cosec(4pi/15) + cosec(8pi/15) + cosec(16pi/15) = 0', '''
M1 x = pi/15 and n = 4 give cot(pi/15) - cot(16pi/15)
A1* cot has period pi, so cot(16pi/15) = cot(pi/15) and the sum is 0, cso''')],
 'The identity is used three times with a different angle each time, the last time as a difference that makes a series collapse.', c)


def c():
    for A in (m('.3'), pi / 4, m('.9')):
        a = m(4); b = a * mp.sin(2 * A) / mp.sin(A); d = a * mp.sin(3 * A) / mp.sin(A)
        eq(b, 2 * a * mp.cos(A)); eq(b * b, a * (a + d)); assert 1 < b / a < 2
    A = mp.acos(m(36 + 25 - 16) / 60); B = mp.acos(m(16 + 25 - 36) / 40); eq(B, 2 * A)
    s = m(15) / 2; eq(sqrt(s * (s - 4) * (s - 5) * (s - 6)), 15 * sqrt(7) / 4); eq(mp.sin(3 * A), 5 * sqrt(7) / 16)
S(['1.5.0', '1.5.5', '1.5.7', '1.2.4'], 'One angle twice another', SHOW + '''In triangle ABC, BC = a, CA = b and AB = c. Angle B is twice the size of angle A.''', [
 ('Show that b = 2a cos A', '''
M1 sine rule: b/sin 2A = a/sin A
A1* b = (a x 2 sin A cos A)/sin A = 2a cos A, cso'''),
 ('Hence show that b^2 = a(a + c)', '''
M1 cosine rule: a^2 = b^2 + c^2 - 2bc cos A, with cos A = b/(2a)
A1 a^3 = ab^2 + ac^2 - b^2 c, so b^2 (a - c) = a(a^2 - c^2)
M1 b^2 (a - c) = a(a - c)(a + c), so when a != c, dividing by a - c gives b^2 = a(a + c)
B1 when a = c, angle C = angle A, so the angles are pi/4, pi/2 and pi/4
A1* then b^2 = a^2 + c^2 = a^2 + ac by Pythagoras, so b^2 = a(a + c) in every case, cso'''),
 ('Given that a = 4 and c = 5, find the exact area of the triangle and the exact value of sin 3A', '''
B1 b^2 = 4 x 9, so b = 6
M1 cos A = b/(2a) = 3/4, so sin A = sqrt(7)/4
A1 area = (1/2) x 6 x 5 x sqrt(7)/4 = (15 sqrt(7))/4
M1 angle C = pi - 3A, so sin 3A = sin C = (c sin A)/a
A1 (5 sqrt(7))/16'''),
 ('Find the set of possible values of b/a', '''
M1 A + 2A < pi, so 0 < A < pi/3 and b/a = 2 cos A
A1 1 < b/a < 2''')],
 'Dividing by a - c loses a case that has to be proved separately, and 3A has to be seen as part of the angle sum.', c)


def c():
    d = lambda t: 3 * sin(pi * t / 6) - 4 * cos(pi * t / 6); L = lambda t: sqrt(144 + d(t) ** 2)
    N = 12000; v = [L(m(12) * i / N) for i in range(N)]; eq(max(v), 13, 1e-6); eq(min(v), 12, 1e-6)
    eq(m(sum(x > m('12.5') for x in v)) / N, 1 - 2 / pi * mp.asin(m('.7')), 1e-3)
    al = mp.atan(m(4) / 3); eq(6 / pi * al, 1.771, 1e-3); r = roots(lambda t: L(t) - 12.99999, 0, 12, 2000); eq(r[0], 6 / pi * (al + pi / 2), .01)
S(['1.5.8', '1.5.5', '1.5.6', '1.2.10'], 'A rope between two floats', '''Two floats A and B move only vertically, on lines that are 12 m apart. A straight elastic rope joins them.
At time t seconds the heights of A and B above the mean water level, in metres, are modelled by
h_A = 3 sin((pi t)/6) and h_B = 4 cos((pi t)/6), t >= 0''', [
 ('Show that the length of the rope, L metres, is given by L^2 = 144 + 25 sin^2 ((pi t)/6 - alpha), where alpha is an acute angle to be found in radians to 3 decimal places.', '''
M1 L^2 = 12^2 + (h_A - h_B)^2
M1 3 sin((pi t)/6) - 4 cos((pi t)/6) = R sin((pi t)/6 - alpha) with R = 5 and tan alpha = 4/3
A1 alpha = 0.927
A1 L^2 = 144 + 25 sin^2 ((pi t)/6 - 0.927)'''),
 ('Find the greatest length of the rope and the first time at which it occurs.', '''
B1 L = sqrt(144 + 25) = 13
M1 sin((pi t)/6 - alpha) = 1 or -1, so (pi t)/6 = alpha - pi/2 + n pi, and the first positive value has n = 1
A1 (pi t)/6 = 0.927 + pi/2 gives t = 4.77 seconds'''),
 ('The rope makes a creaking sound whenever it is longer than 12.5 m. Find the percentage of the time for which it creaks.', '''
M1 25 sin^2 ((pi t)/6 - alpha) > 12.5^2 - 144 = 12.25, so |sin((pi t)/6 - alpha)| > 0.7
A1 arcsin 0.7 = 0.7754
M1 in each half turn, pi, the sine is too small for an angle of 2 x 0.7754: the fraction is 1 - 2(0.7754)/pi
A1 awrt 50.6%'''),
 ('State one assumption that has been made about the floats in this model.', '''
B1 a valid assumption, for example the floats are treated as particles so the rope joins two points, or the floats never drift sideways''')],
 'The harmonic form sits inside a square inside a square root, so both signs of the sine matter.', c)


def c():
    def sols(a): return [x for x in roots(lambda x: cos(2 * x) + a * sin(x) - 3 * a + 17, -.05, 2 * pi - .05, 1500)]
    for a, n in ((3.9, 0), (4.5, 2), (5, 2), (6, 2), (7.5, 2), (8.1, 0)): assert len(sols(m(a))) == n, (a, len(sols(m(a))))
    eq(sum(sols(m(5))), 3 * pi)
    for a in (6 - sqrt(2), 6 + (sqrt(6) + sqrt(2)) / 2): s = sols(a); assert len(s) == 2; eq(s[1] / s[0], m(7) / 5)
    # no other value of a gives this ratio
    rt = lambda a: (lambda s: s[1] / s[0] - 1.4)(sorted(sols(a))); assert sum(rt(m(p)) * rt(m(q)) < 0 for p, q in ((4.02, 5), (5, 5.7), (6.02, 7), (7, 7.98))) == 2; eq(sum(sols(m(7))), pi)
S(['1.5.6', '1.5.4', '1.2.2', '1.2.4'], 'When does it have a solution?', SHOW + '''The equation cos 2x + a sin x = 3a - 17, where a is a constant, is to be solved for 0 <= x < 2pi''', [
 ('Show that the equation can be written as (sin x - 3)(2 sin x + 6 - a) = 0', '''
M1 1 - 2 sin^2 x + a sin x = 3a - 17
A1 2 sin^2 x - a sin x + 3a - 18 = 0
A1* (sin x - 3)(2 sin x + 6 - a) = 2 sin^2 x - a sin x + 3a - 18, so the equation takes this form, cso'''),
 ('Find the set of values of a for which the equation has at least one solution, and state the values of a for which it has exactly one.', '''
M1 sin x = 3 is impossible, so sin x = (a - 6)/2 is needed with -1 <= (a - 6)/2 <= 1
A1 4 <= a <= 8
A1 exactly one solution when sin x = 1 or sin x = -1: a = 8 or a = 4'''),
 ('Given that the equation has exactly two solutions and that their sum is 3pi, find the set of possible values of a.', '''
M1 two solutions x_1 and x_2 with sin x > 0 have sum pi, and with sin x < 0 they are pi + beta and 2pi - beta, with sum 3pi
M1 -1 < (a - 6)/2 < 0
A1 4 < a < 6, where a = 6 is left out because its solutions 0 and pi have sum pi'''),
 ('Given instead that the equation has exactly two solutions and that one of them is 7/5 of the other, find the exact values of a.', '''
M1 the solutions are in the ratio 5 : 7 and have sum pi or 3pi
A1 5pi/12 and 7pi/12, or 5pi/4 and 7pi/4 (both pairs are possible, as the second pair lies between pi and 2pi)
A1 sin(5pi/4) = -sqrt(2)/2 gives a = 6 - sqrt(2)
M1 sin(5pi/12) = sin(pi/4 + pi/6) = (sqrt(6) + sqrt(2))/4
A1 a = 6 + (sqrt(6) + sqrt(2))/2''')],
 'The factorisation has a letter in it, and the last two parts work backwards from the solutions to the constant.', c)


def c():
    for x in (m('.4'), m('-.9'), m('1.3')):
        k = 1 / cos(x) + tan(x); eq(1 / cos(x) - tan(x), 1 / k); eq(cos(x), 2 * k / (k * k + 1)); eq(k, tan(x / 2 + pi / 4))
        y = mp.asin((k ** 4 - 1) / (k ** 4 + 1)); eq(sin(y), 2 * sin(x) / (1 + sin(x) ** 2))
    eq(mp.asin(m(4) / 5), .9273, 1e-4)
S(['1.5.4', '1.5.3', '1.5.7', '1.5.6'], 'Sec plus tan', SHOW + '''In this question -pi/2 < x < pi/2 and sec x + tan x = k''', [
 ('Find sec x - tan x in terms of k, and hence show that sin x = (k^2 - 1)/(k^2 + 1)', '''
M1 (sec x + tan x)(sec x - tan x) = sec^2 x - tan^2 x = 1
A1 sec x - tan x = 1/k
M1 2 sec x = k + 1/k and 2 tan x = k - 1/k
A1* sin x = tan x/sec x = (k - 1/k)/(k + 1/k) = (k^2 - 1)/(k^2 + 1), cso'''),
 ('Hence solve sec x + tan x = 3, giving your answer in radians to 3 significant figures.', '''
M1 sin x = 8/10
A1 x = 0.927 only, as x lies between -pi/2 and pi/2'''),
 ('Prove that sec x + tan x = tan(x/2 + pi/4)', '''
M1 the right-hand side is (tan(x/2) + 1)/(1 - tan(x/2)) = (cos(x/2) + sin(x/2))/(cos(x/2) - sin(x/2))
M1 multiplies top and bottom by cos(x/2) + sin(x/2)
A1 the top is 1 + 2 sin(x/2) cos(x/2) = 1 + sin x and the bottom is cos^2 (x/2) - sin^2 (x/2) = cos x
A1* (1 + sin x)/cos x = sec x + tan x, cso'''),
 ('The angle y also lies between -pi/2 and pi/2, and sec y + tan y = k^2\nShow that sin y = (2 sin x)/(1 + sin^2 x)', '''
M1 sin y = (k^4 - 1)/(k^4 + 1), and from part (a) k^2 = (1 + sin x)/(1 - sin x)
A1 sin y = ((1 + sin x)^2 - (1 - sin x)^2)/((1 + sin x)^2 + (1 - sin x)^2)
A1* = (4 sin x)/(2 + 2 sin^2 x) = (2 sin x)/(1 + sin^2 x), cso''')],
 'The result of part (a) has to be reused with k replaced by k^2 and then turned back into x.', c)
