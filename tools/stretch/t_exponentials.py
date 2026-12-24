"""Stretch set: Exponentials and logarithms (1.6.0 to 1.6.6)."""
from lib import *

T = Topic('exponentials', 'Exponentials and logarithms')
S = T.S
pi, sqrt, ln, e, m = mp.pi, mp.sqrt, mp.log, mp.e, mp.mpf


def c():
    lg = lambda b, x: ln(x) / ln(b)
    eq(lg(4, 64) + lg(64, 4), m(10) / 3); assert 4 * 64 == 256
    eq(m(7) ** lg(3, 5), m(5) ** lg(3, 7)); eq(3 ** lg(2, m(8)) + m(8) ** lg(2, 3), 54)
    r = roots(lambda x: 3 ** lg(2, x) + x ** lg(2, 3) - 54, .1, 50, 600); assert len(r) == 1; eq(r[0], 8)
    assert lg(2, 3) > 1.5 > lg(3, 5)
S(['1.6.3', '1.6.4', '1.6.2', '1.1.0'], 'Logs with every base', SHOW, [
 ('''Solve the simultaneous equations
log_x y + log_y x = 10/3
xy = 256
where x > 0, y > 0, x != 1 and y != 1''', '''
M1 with u = log_x y, log_y x = 1/u, so u + 1/u = 10/3
A1 3u^2 - 10u + 3 = 0, so u = 3 or u = 1/3
M1 y = x^3 gives x^4 = 256
A1 x = 4, y = 64
A1 or, from u = 1/3, x = 64, y = 4'''),
 ('Prove that, for positive numbers a, b and c with b != 1, a^(log_b c) = c^(log_b a)', '''
M1 takes logs to base b of each side: (log_b c)(log_b a) and (log_b a)(log_b c)
A1 these are equal, and equal logs mean equal numbers, so the result is true'''),
 ('Hence solve the equation 3^(log_2 x) + x^(log_2 3) = 54', '''
M1 x^(log_2 3) = 3^(log_2 x), so 2 x 3^(log_2 x) = 54
A1 log_2 x = 3, so x = 8'''),
 ('Without using a calculator, determine which of log_2 3 and log_3 5 is greater.', '''
M1 compares each with 3/2: 3^2 = 9 > 8 = 2^3, so log_2 3 > 3/2
A1 5^2 = 25 < 27 = 3^3, so log_3 5 < 3/2
A1 log_2 3 is greater''')],
 'The unknown is the base as well as the number, and the comparison needs a value to compare both logs with.', c)


def c():
    f = lambda x: mp.exp(x) + 4 * mp.exp(-x); cc = m(20) / 3
    r = roots(lambda x: f(x) - cc, -5, 5, 900); eq(r[1] - r[0], ln(9)); eq(r[0] + r[1], ln(4))
    eq(quad(lambda x: cc - f(x), r[0], r[1]), (40 * ln(3) - 32) / 3)
    eq(min(f(m(i) / 5000) for i in range(-9000, 9000)), 4, 1e-6)
S(['1.6.0', '1.6.1', '1.6.4', '1.8.2', '1.2.2'], 'A curve with a hidden line of symmetry', SHOW + '''The curve C has equation y = e^x + k e^(-x), where k is a positive constant.
The line with equation y = c, where c > 2sqrt(k), meets C at the points A and B.''', [
 ('Show that the least value of y on C is 2sqrt(k)', '''
M1 dy/dx = e^x - k e^(-x) = 0, so e^(2x) = k
A1 e^x = sqrt(k), and d^2y/dx^2 = e^x + k e^(-x) > 0, so this is a minimum
A1* y = sqrt(k) + k/sqrt(k) = 2sqrt(k), cso'''),
 ('Show that the x-coordinate of the midpoint of AB does not depend on c.', '''
M1 with u = e^x, u^2 - cu + k = (u - u_1)(u - u_2), so u_1 u_2 = k
A1 x_1 + x_2 = ln u_1 + ln u_2 = ln k, so the midpoint has x-coordinate (1/2) ln k, whatever the value of c'''),
 ('Given that k = 4 and that AB has length ln 9, find the value of c.', '''
M1 ln u_1 - ln u_2 = ln 9, so u_1 = 9u_2
M1 9(u_2)^2 = 4, so u_2 = 2/3 and u_1 = 6
A1 c = u_1 + u_2 = 20/3'''),
 ('For these values of k and c, find the exact area of the finite region enclosed by C and the line, giving your answer in the form p ln 3 + q.', '''
M1 int (20/3 - e^x - 4e^(-x)) dx = 20x/3 - e^x + 4e^(-x), with limits ln(2/3) and ln 6
M1 (20/3) ln 9 - (6 - 2/3) + (4/6 - 6)
A1 (40/3) ln 3 - 32/3''')],
 'The roots are never found from the quadratic formula. Their sum and product are read through logs instead.', c)


def c():
    C = lambda t: 80 * (mp.exp(-t / 5) - mp.exp(-2 * t / 5))
    eq(C(5 * ln(2)), 20); r = roots(lambda t: C(t) - 15, 0, 30, 900); eq(r[1] - r[0], 5 * ln(3))
    T0 = 10 * ln(2); L = lambda t: sum(C(t + j * T0) for j in range(60))
    v = [L(T0 * i / 400) for i in range(401)]; eq(min(v), m(64) / 3, 1e-9); eq(max(v), m(100) / 3, 1e-4)
    eq(L(m(2)), 80 * (m(4) / 3 * mp.exp(m(-.4)) - m(16) / 15 * mp.exp(m(-.8))))
S(['1.6.6', '1.6.4', '1.4.4', '1.7.2'], 'Dose after dose', '''A patient swallows a tablet. The concentration of the drug in the blood, C milligrams per litre, t hours later is modelled by
C = 80(e^(-0.2t) - e^(-0.4t)), t >= 0''', [
 ('Find the exact time at which the concentration is greatest, and the greatest concentration.', '''
M1 dC/dt = 80(-0.2e^(-0.2t) + 0.4e^(-0.4t)) = 0
A1 e^(-0.2t) = 1/2, so t = 5 ln 2
A1 C = 80(1/2 - 1/4) = 20'''),
 ('The drug works while the concentration is at least 15 milligrams per litre. Find the exact length of time for which one tablet works, in the form a ln b.', '''
M1 with u = e^(-0.2t), 80(u - u^2) = 15, so 16u^2 - 16u + 3 = 0
A1 u = 3/4 or u = 1/4
A1 t = 5 ln(4/3) and t = 5 ln 4, a time of 5 ln 3 hours'''),
 ('''The patient then takes one tablet every 10 ln 2 hours for a long time. The concentrations from all the tablets are added together.
Show that, t hours after the most recent tablet, the total concentration is approximately
80((4/3)e^(-0.2t) - (16/15)e^(-0.4t)), 0 <= t < 10 ln 2''', '''
M1 the earlier tablets were taken t + 10 ln 2, t + 20 ln 2, ... hours ago, and e^(-0.2 x 10 ln 2) = 1/4
M1 80(e^(-0.2t) (1 + 1/4 + 1/16 + ...) - e^(-0.4t) (1 + 1/16 + 1/256 + ...))
A1* sums to infinity 1/(1 - 1/4) = 4/3 and 1/(1 - 1/16) = 16/15, giving the result, cso'''),
 ('Hence show that, after a long time, the drug is always working.', '''
M1 with u = e^(-0.2t), 1/4 < u <= 1 and the total is 80((4/3)u - (16/15)u^2)
A1 this is a quadratic with a maximum, so on the interval it is least at an end
A1* u = 1 and u = 1/4 both give 64/3 = 21.3..., which is more than 15, so the drug is always working, cso''')],
 'A geometric series of whole functions, then a least value that is at the ends and not at a turning point.', c)


def c():
    p = lambda x: 2 * x ** 2; q = lambda x: 2 * m(2) ** x
    eq(p(m(2)), q(m(2))); eq(p(m(4)), q(m(4)))
    r = roots(lambda x: ln(p(x)) - ln(q(x)), .1, 60, 2000); assert len(r) == 2
    k = max((m(i) / 2000 for i in range(4000, 8000)), key=lambda x: p(x) / q(x)); eq(k, 2 / ln(2), 1e-3);
    P_, Q_, B_ = m('1.5'), m(6), m('1.7'); n_ = (Q_ - P_) * ln(B_) / ln(Q_ / P_); g = lambda x: x ** n_ / B_ ** x; eq(g(P_), g(Q_)); eq(max((m(i) / 2000 for i in range(3000, 12000)), key=g), (Q_ - P_) / ln(Q_ / P_), 1e-3)
    eq(p(2 / ln(2)) / q(2 / ln(2)), 4 / (e * ln(2)) ** 2)
S(['1.6.5', '1.6.3', '1.7.2', '1.2.10'], 'Two models through the same points', SHOW + '''A scientist measures a quantity y for two values of x and finds that y = 8 when x = 2 and y = 32 when x = 4
She considers two models:
Model P: y = ax^n
Model Q: y = kb^x''', [
 ('For each model, state what should be plotted to give a straight line, and find the values of the constants.', '''
B1 Model P: log y against log x. Model Q: log y against x
M1 divides the two values: 4 = 2^n for Model P, or 4 = b^2 with b > 0 for Model Q
A1 n = 2 and a = 2
A1 b = 2 and k = 2'''),
 ('Show that, for x > 0, the two models give the same value of y only when x = 2 and x = 4', '''
M1 2x^2 = 2 x 2^x gives 2 ln x - x ln 2 = 0. Let g(x) = 2 ln x - x ln 2
A1 g'(x) = 2/x - ln 2, which is positive for x < 2/(ln 2) and negative for x > 2/(ln 2)
A1* so g increases and then decreases and has at most two roots. x = 2 and x = 4 are both roots, so the models agree only there, cso'''),
 ('Find the value of x, between 2 and 4, at which the ratio of the value of y given by Model P to the value given by Model Q is greatest, and show that this greatest ratio is 4/((e ln 2)^2)', '''
M1 the ratio is x^2/2^x, whose log is g(x), so it is greatest at x = 2/(ln 2) (= 2.885...)
M1 2^x = e^(x ln 2), which is e^2 when x = 2/(ln 2)
A1* (4/((ln 2)^2))/e^2 = 4/((e ln 2)^2), cso'''),
 ('''In general, suppose that the curves y = ax^n and y = kb^x, where a, n and k are positive and b > 1, meet at the points where x = p and x = q, with 0 < p < q
Show that the ratio of ax^n to kb^x is greatest when x = (q - p)/(ln q - ln p)''', '''
M1 the log of the ratio is ln a + n ln x - ln k - x ln b, with derivative n/x - ln b
A1 this is positive and then negative, so the ratio is greatest at x = n/(ln b)
M1 the ratio is 1 at p and at q, so n ln p - p ln b = n ln q - q ln b
A1* n(ln q - ln p) = (q - p) ln b, so n/(ln b) = (q - p)/(ln q - ln p), cso''')],
 'Fitting the constants is routine. Proving that there is no third crossing point, and then finding the greatest ratio for any two curves of these kinds, is not.', c)


def c():
    def n(k): return len({x for x in (k + sqrt(k * k - k - 6), k - sqrt(k * k - k - 6)) if x > 0}) if k * k - k - 6 >= 0 else 0
    for k, w in ((-9, 1), (-6, 0), (-4, 0), (0, 0), (2.9, 0), (3, 1), (3.1, 2), (20, 2)): assert n(m(k)) == w, k
    k = (2 + 2 * sqrt(19)) / 3; d = sqrt(k * k - k - 6); eq((k + d) / (k - d), 3)
    for k in (m(3.01), m(9)): assert ln(k + 6) / ln(3) > 2
S(['1.6.4', '1.6.0', '1.2.2', '1.2.4', '1.6.3'], 'Real roots of an exponential equation', SHOW + '''The equation 9^x - 2k(3^x) + k + 6 = 0, where k is a constant, is to be solved for real values of x.''', [
 ('Find the set of values of k for which the equation has two distinct real roots.', '''
M1 with u = 3^x, u^2 - 2ku + k + 6 = 0 must have two distinct positive roots
M1 4k^2 - 4(k + 6) > 0, so (k - 3)(k + 2) > 0
M1 both positive: the smaller root k - sqrt(k^2 - k - 6) must be more than 0, so k > 0 and k + 6 > 0
A1 k > 3'''),
 ('Find the set of values of k for which the equation has exactly one real root.', '''
M1 exactly one positive root u: u^2 - 2ku + k + 6 is negative at u = 0, so k + 6 < 0
A1 k < -6, or equal positive roots: k = 3 (k = -2 gives u = -2, which is rejected)
A1 k = -6 gives u = 0 or u = -12, so no real root x: the answer is k < -6 or k = 3'''),
 ('Given that the two real roots differ by 1, find the exact value of k.', '''
M1 one value of u is 3 times the other: comparing (u - r)(u - 3r) with the quadratic gives 4r = 2k and 3r^2 = k + 6
A1 3k^2 - 4k - 24 = 0
A1 k = (2 + 2 sqrt(19))/3, rejecting the negative value as k > 3'''),
 ('Prove that when there are two distinct real roots, their sum is greater than 2', '''
M1 (u - u_1)(u - u_2) = u^2 - 2ku + k + 6 gives 3^(x_1) x 3^(x_2) = k + 6, so x_1 + x_2 = log_3 (k + 6)
A1 k > 3, so x_1 + x_2 > log_3 9 = 2''')],
 'Roots in u and roots in x behave differently, and a boundary value has to be thrown out in each of the first two parts.', c)


def c():
    d = min(mp.hypot(x - y, mp.exp(x) - ln(y)) for x in (m(i) / 50 for i in range(-50, 50)) for y in (m(j) / 50 for j in range(10, 120))); eq(d, sqrt(2), 1e-9)
    # area by strips in x: top is e^x to x=1 then the line, bottom is the line to x=1 then ln x
    A = quad(lambda x: mp.exp(x) - (1 - x), 0, 1) + quad(lambda x: e + 1 - x - ln(x), 1, e); eq(A, e * e / 2 + e - 3)
S(['1.6.2', '1.6.0', '1.2.7', '1.8.7', '1.3.0'], 'Between a curve and its inverse', SHOW, [
 ('By considering the minimum value of e^x - x - 1, prove that e^x >= x + 1 for all real x.', '''
M1 the derivative e^x - 1 is negative for x < 0 and positive for x > 0
A1 so the least value is e^0 - 0 - 1 = 0, and e^x - x - 1 >= 0 for all x'''),
 ('Deduce that ln x <= x - 1 for all x > 0', '''
M1 replaces x by ln x: e^(ln x) >= ln x + 1
A1 x >= ln x + 1, so ln x <= x - 1'''),
 ('P is a point on the curve y = e^x and Q is a point on the curve y = ln x. Find the least possible distance PQ, justifying your answer.', '''
M1 P is on or above the line y = x + 1 and Q is on or below the line y = x - 1
A1 these parallel lines are sqrt(2) apart, so PQ >= sqrt(2)
A1 P(0, 1) and Q(1, 0) give PQ = sqrt(2), so the least distance is sqrt(2)'''),
 ('The finite region R is bounded by the curves y = e^x and y = ln x and the lines x + y = 1 and x + y = e + 1. Find the exact area of R.', '''
M1 the corners are (0, 1), (1, e), (e, 1) and (1, 0), and R is symmetrical about y = x
M1 splits R at x = 1: int_0^1 (e^x - (1 - x)) dx + int_1^e (e + 1 - x - ln x) dx
A1 the first integral is e - 1 - 1/2 = e - 3/2
M1 the second is (e + 1)(e - 1) - (e^2 - 1)/2 - [x ln x - x] from 1 to e = (e^2 - 1)/2 - 1
A1 (1/2)e^2 + e - 3''')],
 'The shortest distance is found with two inequalities and no calculus on the distance at all.', c)
