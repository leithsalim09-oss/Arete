"""Stretch set: Numerical methods (1.9.0 to 1.9.4)."""
from lib import *

T = Topic('numerical', 'Numerical methods')
S = T.S
pi, sqrt, ln, e, m = mp.pi, mp.sqrt, mp.log, mp.e, mp.mpf


def c():
    x = m(1)
    for n in range(1, 16):
        assert abs(3 - x) <= 2 / m(5) ** (n - 1); x2 = sqrt(6 + x); eq(3 - x2, (3 - x) / (3 + x2)); x = x2
    assert [n for n in range(1, 30) if 2 / m(5) ** (n - 1) < m('1e-8')][0] == 13
    y = m('3.01')
    for _ in range(6): assert abs(y * y - 9) > 5 * abs(y - 3); y = y * y - 6
S(['1.9.1', '1.4.1', '1.6.4', '1.2.1'], 'How fast does it converge?', SHOW + '''A sequence is defined by x_(n+1) = sqrt(6 + x_n), x_1 = 1''', [
 ('Find the exact limit of the sequence, given that it converges.', '''
M1 L = sqrt(6 + L), so L^2 - L - 6 = 0
A1 L = 3, rejecting -2 as every term is positive'''),
 ('Show that 3 - x_(n+1) = (3 - x_n)/(3 + sqrt(6 + x_n))', '''
M1 multiplies top and bottom of 3 - sqrt(6 + x_n) by 3 + sqrt(6 + x_n)
A1* (9 - (6 + x_n))/(3 + sqrt(6 + x_n)) = (3 - x_n)/(3 + sqrt(6 + x_n)), cso'''),
 ('Hence prove that every term of the sequence is less than 3, and that each term is less than one fifth as far from 3 as the term before it.', '''
M1 if x_n < 3 then the right-hand side in part (b) is positive, so x_(n+1) < 3
A1 x_1 = 1 < 3, so x_2 < 3, so x_3 < 3, and so on for every term
A1 every term is at least 1, so 3 + sqrt(6 + x_n) >= 3 + sqrt(7) > 5, and 3 - x_(n+1) < (1/5)(3 - x_n)'''),
 ('Find a value of n for which you can be certain that x_n is within 10^(-8) of 3', '''
M1 3 - x_n <= 2 x (1/5)^(n-1)
A1 5^(n-1) > 2 x 10^8, so n - 1 > 11.87...
A1 n = 13 (or any larger value)'''),
 ('A student uses the iteration x_(n+1) = (x_n)^2 - 6 instead, starting with a value close to 3 but not equal to 3. Show algebraically why this will not settle down to 3', '''
M1 x_(n+1) - 3 = (x_n)^2 - 9 = (x_n - 3)(x_n + 3)
A1 when x_n is close to 3, x_n + 3 is close to 6, so the distance from 3 becomes about 6 times larger at each step''')],
 'The usual question asks for a few terms. This one proves how quickly they close in.', c)


def c():
    x = m(2); a = sqrt(3); v1 = (2 - a) / (2 + a); eq(v1, (2 - a) ** 2); mp.mp.dps = 60
    x = m(2); a = sqrt(3); v1 = (2 - a) / (2 + a); err = []
    for n in range(1, 8): eq((x - a) / (x + a), v1 ** (2 ** (n - 1)), 1e-40 if n < 5 else 1e-12); err.append(x - a); x = (x + 3 / x) / 2
    k = [i + 1 for i, d in enumerate(err) if d < m(10) ** -20][0]; mp.mp.dps = 30; assert k == 6, k
S(['1.9.2', '1.4.1', '1.2.1', '1.6.4'], 'Newton-Raphson and square roots', SHOW + '''The Newton-Raphson method is applied to f(x) = x^2 - 3 with first approximation x_1 = 2''', [
 ('Show that x_(n+1) = (1/2)(x_n + 3/(x_n)), and find x_3 as an exact fraction.', '''
M1 x_(n+1) = x_n - ((x_n)^2 - 3)/(2x_n)
A1* = (1/2)(x_n + 3/(x_n)), cso
B1 x_2 = 7/4 and x_3 = 97/56'''),
 ('''v_n = (x_n - sqrt(3))/(x_n + sqrt(3))
Show that v_(n+1) = (v_n)^2''', '''
M1 x_(n+1) - sqrt(3) = ((x_n)^2 - 2sqrt(3) x_n + 3)/(2x_n) = ((x_n - sqrt(3))^2)/(2x_n)
A1 x_(n+1) + sqrt(3) = ((x_n + sqrt(3))^2)/(2x_n)
A1* dividing, v_(n+1) = (v_n)^2, cso'''),
 ('Show that v_1 = (2 - sqrt(3))^2, and hence write down an expression for v_n.', '''
M1 multiplies top and bottom of (2 - sqrt(3))/(2 + sqrt(3)) by 2 - sqrt(3)
A1 the bottom is 4 - 3 = 1, so v_1 = (2 - sqrt(3))^2
A1 v_n = (2 - sqrt(3))^(2^n)'''),
 ('Given that x_n - sqrt(3) = (2sqrt(3) v_n)/(1 - v_n), find the least value of n for which x_n is within 10^(-20) of sqrt(3)', '''
M1 v_n is very small, so 2sqrt(3) v_n < 10^(-20) is needed (dividing by 1 - v_n makes no difference to the result)
M1 2^n > ln(2sqrt(3) x 10^20)/(-ln(2 - sqrt(3))) = 35.9...
A1 2^5 = 32 is too small and 2^6 = 64 is large enough, so n = 6'''),
 ('State, with a reason, what would happen if the first approximation were x_1 = 0', '''
B1 f'(0) = 0, so the tangent is parallel to the x-axis and never meets it (the formula divides by zero), so the method fails''')],
 'It proves why Newton-Raphson roughly doubles the number of correct figures at each step.', c)


def c():
    def trap(f, a, b, n): h = m(b - a) / n; return h * (f(m(a)) / 2 + f(m(b)) / 2 + sum(f(a + i * h) for i in range(1, n)))
    q = lambda x: x * x
    for n in (1, 4, 9): eq(trap(q, 0, 3, n) - 9, m(27) / (6 * n * n))
    assert trap(q, 0, 3, 212) - 9 > m('1e-4') > trap(q, 0, 3, 213) - 9
    g = lambda x: 5 * x * x - 7 * x + 2; I = quad(g, 1, 4); eq((4 * trap(g, 1, 4, 6) - trap(g, 1, 4, 3)) / 3, I)
    r = lambda x: 1 / x; T1, T2 = trap(r, 1, 2, 1), trap(r, 1, 2, 2); eq(T2, m(17) / 24); s = (4 * T2 - T1) / 3; eq(s, m(25) / 36); assert mp.nstr((s - ln(2)) / ln(2) * 100, 2) == '0.19'
S(['1.9.3', '1.8.2', '1.4.2', '1.2.4'], 'The exact error in the trapezium rule', SHOW + '''T_n is the estimate of int_a^b x^2 dx given by the trapezium rule with n strips of equal width h.''', [
 ('Show that the trapezium on the strip from x = p to x = p + h overestimates the area under y = x^2 by exactly h^3/6, whatever the value of p.', '''
M1 trapezium: (h/2)(p^2 + (p + h)^2) = hp^2 + h^2 p + h^3/2
M1 int_p^(p+h) x^2 dx = (1/3)((p + h)^3 - p^3) = hp^2 + h^2 p + h^3/3
A1* the difference is h^3/2 - h^3/3 = h^3/6, cso'''),
 ('Hence show that the total error in T_n is (b - a)^3/(6n^2)', '''
M1 n strips, each with error h^3/6, where h = (b - a)/n
A1* n x (b - a)^3/(6n^3) = (b - a)^3/(6n^2), cso'''),
 ('Find the least number of strips for which the trapezium rule gives int_0^3 x^2 dx with an error of less than 0.0001', '''
M1 27/(6n^2) < 0.0001, so n^2 > 45000
A1 n = 213'''),
 ('Show that (4T_(2n) - T_n)/3 is exactly equal to int_a^b x^2 dx', '''
M1 T_(2n) = I + E/4, where I is the exact value and E = (b - a)^3/(6n^2) is the error in T_n
A1* (4I + E - (I + E))/3 = I, so the combination is exact, cso'''),
 ('The same combination is used with one strip and two strips to estimate int_1^2 1/x dx. Find the estimate as an exact fraction and its percentage error to 2 significant figures.', '''
M1 T_1 = (1/2)(1 + 1/2) = 3/4 and T_2 = (1/4)(1 + 2(2/3) + 1/2) = 17/24
A1 (4(17/24) - 3/4)/3 = 25/36
A1 the exact value is ln 2, so the error is 0.19%''')],
 'The error is found exactly, not just called an overestimate, and is then used to cancel itself out.', c)


def c():
    g = lambda x: mp.tan(x) - 1 / x
    assert g(m('1.5')) > 0 > g(m('1.6'))
    for n in (1, 2, 10): r = roots(lambda x: x * mp.sin(x) - mp.cos(x), n * pi - m('.5'), n * pi + pi - m('.5'), 300); assert len(r) == 1 and n * pi < r[0] < n * pi + pi / 2; al = r[0]
    ep = (sqrt(100 * pi ** 2 + 4) - 10 * pi) / 2; assert mp.nstr(al, 6) == mp.nstr(10 * pi + ep, 6) == '31.4477', (al, 10 * pi + ep)
S(['1.9.0', '1.5.1', '1.5.6', '1.2.2'], 'A sign change that lies', SHOW + '''f(x) = tan x - 1/x, x > 0''', [
 ('Show that f(1.5) > 0 and f(1.6) < 0. A student says that this proves that f(x) = 0 has a root between 1.5 and 1.6. Explain why the student is wrong.', '''
B1 f(1.5) = 13.4... and f(1.6) = -34.8..., in radians
M1 f is not continuous on the interval: tan x has an asymptote at x = pi/2 = 1.57...
A1 so the sign change is caused by the asymptote. In fact f(x) > 0 from 1.5 up to pi/2 and f(x) < 0 from pi/2 to 1.6, so there is no root'''),
 ('Prove that, for each positive integer n, the equation f(x) = 0 has exactly one root in the interval n pi < x < n pi + pi/2', '''
M1 on this interval f is continuous and f'(x) = sec^2 x + 1/x^2 > 0, so f is increasing and has at most one root
A1 as x -> n pi from above, f(x) -> -1/(n pi) < 0
A1 as x -> n pi + pi/2 from below, f(x) -> infinity, so f changes sign and there is exactly one root'''),
 ('''The root in part (b) is written as n pi + p, where 0 < p < pi/2
Show that tan p = 1/(n pi + p), and explain why p is small when n is large.''', '''
M1 tan(n pi + p) = tan p
A1 tan p = 1/(n pi + p) < 1/(n pi), which tends to 0 as n increases, so p is small'''),
 ('Use a small angle approximation to find an estimate, to 4 decimal places, for the root of tan x = 1/x that lies between 10pi and 10pi + pi/2', '''
M1 tan p is about p, so p(10pi + p) = 1
M1 p^2 + 10pi p - 1 = 0, so p = (-10pi + sqrt(100pi^2 + 4))/2 = 0.03180...
A1 x = 31.4477''')],
 'The sign-change test gives the wrong answer first, then has to be used properly for infinitely many roots.', c)


def c():
    f = lambda q: q - mp.sin(q) - pi / 2; r = roots(f, 1, 3, 300)[0]; assert mp.nstr(r, 4) == '2.31'; assert f(m('2.3095')) < 0 < f(m('2.3105'))
    x = m('2.3'); x2 = pi / 2 + mp.sin(x); x3 = pi / 2 + mp.sin(x2); assert mp.nstr(x2, 5) == '2.3165' and mp.nstr(x3, 5) == '2.3054', (x2, x3)
    h = m('.8') * (1 - mp.cos(r / 2)); assert mp.nstr(h, 3) == '0.477', h
    V = lambda h: 3 * quad(lambda y: 2 * sqrt(m('.64') - (y - m('.8')) ** 2), 0, h); eq(V(h), pi * m('.64') * 3 / 4, 1e-7)
    rate = m('.02') / mp.diff(V, h, h=m('1e-5')); assert mp.nstr(rate * 100, 2) == '0.46', rate
S(['1.9.4', '1.9.1', '1.5.0', '1.7.3'], 'A quarter-full tank', '''A tank is a cylinder of radius 0.8 m and length 3 m, lying on its side with its axis horizontal.
When the oil in the tank has depth h m, with h < 0.8, the surface of the oil makes an angle theta radians at the centre of each circular end.''', [
 ('Show that when the tank is one quarter full, theta - sin theta = pi/2', '''
M1 the end of the oil is a segment of area (1/2)(0.8^2)(theta - sin theta)
A1* this is (1/4) x pi(0.8^2), so theta - sin theta = pi/2, cso'''),
 ('Use the iteration theta_(n+1) = pi/2 + sin theta_n with theta_1 = 2.3 to find theta_2 and theta_3 to 4 decimal places, and state, with a reason, whether a diagram of the iteration would be a staircase or a cobweb.', '''
M1 theta_2 = pi/2 + sin 2.3
A1 2.3165 and 2.3054
B1 cobweb: the terms are above and below the root in turn, since the gradient of pi/2 + sin theta is negative here'''),
 ('Prove that the root is 2.310 to 3 decimal places, and hence find the depth of the oil when the tank is one quarter full.', '''
M1 with f(theta) = theta - sin theta - pi/2, f(2.3095) = -0.0006... and f(2.3105) = 0.0010...
A1 f is continuous and changes sign, so the root lies between 2.3095 and 2.3105 and is 2.310 to 3 decimal places
M1 h = 0.8 - 0.8 cos(theta/2)
A1 0.477 m'''),
 ('Oil is pumped in at a constant rate of 0.02 m^3 per minute. Find the rate at which the depth is increasing at the instant when the tank is one quarter full, in cm per minute to 2 significant figures.', '''
M1 V = 0.96(theta - sin theta), so dV/dtheta = 0.96(1 - cos theta)
A1 dh/dtheta = 0.4 sin(theta/2)
M1 dh/dt = 0.4 sin(theta/2) x 0.02/(0.96(1 - cos theta)) with theta = 2.310
A1 0.004555 m per minute, so 0.46 cm per minute''')],
 'The geometry has to be set up first, and the numerical answer then feeds a connected rate of change.', c)
