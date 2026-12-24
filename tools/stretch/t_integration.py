"""Stretch set: Integration (1.8.1 to 1.8.5 and 1.8.7)."""
from lib import *

T = Topic('integration', 'Integration')
S = T.S
pi, sqrt, ln, e, m = mp.pi, mp.sqrt, mp.log, mp.e, mp.mpf


def c():
    eq(quad(lambda x: sqrt(x / (1 - x)), .25, .75), pi / 6)
    eq(quad(lambda y: y * y / (1 + y * y), 1 / sqrt(3), sqrt(3)), 2 * sqrt(3) / 3 - pi / 6)
    eq(quad(lambda y: 1 / (1 + y * y), 1 / sqrt(3), sqrt(3)), pi / 6)
S(['1.8.4', '1.8.2', '1.2.7'], 'An area from the inverse function', SHOW + '''f(x) = sqrt(x/(1 - x)), 0 <= x < 1''', [
 ('Use the substitution x = sin^2 theta to show that int_(1/4)^(3/4) f(x) dx = pi/6', '''
B1 dx/dtheta = 2 sin theta cos theta
M1 sqrt(sin^2 theta/cos^2 theta) x 2 sin theta cos theta = 2 sin^2 theta
B1 x = 1/4 gives theta = pi/6 and x = 3/4 gives theta = pi/3
dM1 int 2 sin^2 theta dtheta = int (1 - cos 2theta) dtheta = theta - (1/2) sin 2theta (needs the M1 for the substitution)
A1* (pi/3 - (1/2) sin(2pi/3)) - (pi/6 - (1/2) sin(pi/3)) = pi/6, since the two sine terms are both sqrt(3)/4, cso'''),
 ('Find f^-1(x), stating its domain.', '''
M1 y^2 (1 - x) = x, so x(1 + y^2) = y^2
A1 f^-1(x) = x^2/(1 + x^2)
B1 domain x >= 0'''),
 ('Hence, without any further integration, find the exact value of int_(1/sqrt(3))^(sqrt(3)) x^2/(1 + x^2) dx', '''
M1 f(1/4) = 1/sqrt(3) and f(3/4) = sqrt(3), so the integral is the area between y = f(x) and the y-axis from y = 1/sqrt(3) to y = sqrt(3)
M1 (3/4) x sqrt(3) - (1/4) x (1/sqrt(3)) - pi/6, the large rectangle less the small rectangle less the area in (a)
A1 2sqrt(3)/3 - pi/6 oe'''),
 ('Deduce the exact value of int_(1/sqrt(3))^(sqrt(3)) 1/(1 + x^2) dx', '''
M1 1/(1 + x^2) = 1 - x^2/(1 + x^2), so the integral is (sqrt(3) - 1/sqrt(3)) - (2sqrt(3)/3 - pi/6)
A1 pi/6 cao''')],
 'The inverse function has to be read as an area against the y-axis, with no hint that this is the way in.', c)


def c():
    f = lambda x: mp.exp(-x) * mp.sin(2 * x)
    A = [abs(quad(f, n * pi / 2, (n + 1) * pi / 2)) for n in range(40)]
    eq(A[0], mp.mpf(2) / 5 * (1 + mp.exp(-pi / 2)))
    eq(A[5] / A[4], mp.exp(-pi / 2))
    tot = sum(A); eq(tot, mp.mpf(2) / 5 * (mp.exp(pi / 2) + 1) / (mp.exp(pi / 2) - 1))
    assert sum(A[:4]) < .999 * tot < sum(A[:5])
S(['1.8.7', '1.4.4', '1.6.4'], 'Infinitely many regions', SHOW + '''The curve C has equation
y = e^(-x) sin 2x, x >= 0
C meets the x-axis at the origin and at x = pi/2, pi, 3pi/2, ...
The finite regions between C and the x-axis, taken in order from the origin, have areas A_1, A_2, A_3, ...''', [
 ('Show that int e^(-x) sin 2x dx = -(1/5) e^(-x) (sin 2x + 2 cos 2x) + c', '''
M1 by parts: I = -e^(-x) sin 2x + int 2e^(-x) cos 2x dx
dM1 by parts again: int 2e^(-x) cos 2x dx = -2e^(-x) cos 2x - int 4e^(-x) sin 2x dx (needs the first M1)
A1 I = -e^(-x) sin 2x - 2e^(-x) cos 2x - 4I
A1* 5I = -e^(-x) (sin 2x + 2 cos 2x), so I = -(1/5) e^(-x) (sin 2x + 2 cos 2x) + c, cso'''),
 ('Show that A_1, A_2, A_3, ... is a geometric sequence and state its common ratio.', '''
M1 limits (n - 1)pi/2 and n pi/2, where sin 2x = 0 and cos 2x = (-1)^(n-1) and (-1)^n
M1 A_n = (2/5)(e^{-(n-1)pi/2} + e^{-n pi/2}), taking the size of the integral since the regions alternate above and below the axis
A1 A_n = (2/5)(1 + e^(-pi/2)) e^{-(n-1)pi/2}
A1 A_(n+1)/A_n = e^(-pi/2), which does not depend on n, so geometric with common ratio e^(-pi/2)'''),
 ('Find, in its simplest form, the exact total area of all the regions.', '''
M1 S_inf = (2/5)(1 + e^(-pi/2))/(1 - e^(-pi/2))
A1 2(e^(pi/2) + 1)/(5(e^(pi/2) - 1)) oe'''),
 ('Find the smallest number of regions, starting from the first, whose total area is more than 99.9% of the total area.', '''
M1 1 - e^(-N pi/2) > 0.999, so e^(-N pi/2) < 0.001
A1 N > 2 ln(1000)/pi = 4.397..., so 5 regions''')],
 'Parts twice that comes back to itself, areas that change sign, then a geometric series built from the integral.', c)


def c():
    X = lambda t: 3 - t * t; Y = lambda t: 3 * t - t ** 3
    eq(X(sqrt(3)), 0); eq(Y(-sqrt(3)), 0)
    eq(mp.diff(Y, sqrt(3)) / mp.diff(X, sqrt(3)), sqrt(3))
    up = lambda x: x * sqrt(3 - x)
    eq(2 * quad(up, 0, 3), 24 * sqrt(3) / 5, 1e-8)
    eq(quad(lambda x: up(x) - x, 0, 2), mp.mpf(6) / 5 * (2 * sqrt(3) - 3))
S(['1.8.2', '1.7.4', '1.3.2'], 'A loop cut by a line', SHOW + '''The curve C has parametric equations
x = 3 - t^2, y = 3t - t^3, t in R
C crosses itself once, at the origin, and so encloses a finite region R.''', [
 ('Find the two values of t at the origin, and show that the tangents to C at the origin cross at an angle of pi/3', '''
B1 3 - t^2 = 0 and t(3 - t^2) = 0 together give t = sqrt(3) and t = -sqrt(3)
M1 dy/dx = (3 - 3t^2)/(-2t)
A1 gradients sqrt(3) and -sqrt(3)
A1* the tangents make angles pi/3 and 2pi/3 with the positive x-axis, so they cross at pi/3, cso'''),
 ('Show that a Cartesian equation of C is y^2 = x^2 (3 - x)', '''
M1 y = t(3 - t^2) = tx, so y^2 = t^2 x^2
A1* t^2 = 3 - x, so y^2 = x^2 (3 - x), cso'''),
 ('Find the exact area of R.', '''
M1 area = 2 int y (dx/dt) dt over the upper half, with dx/dt = -2t
A1 2 int_0^(sqrt(3)) (6t^2 - 2t^4) dt
dM1 2 [2t^3 - 2t^5/5] from 0 to sqrt(3) = 2(6sqrt(3) - 18sqrt(3)/5) (needs the M1 for the area)
A1 24sqrt(3)/5 cao'''),
 ('The line y = x cuts R into two pieces. Find the exact area of the smaller piece.', '''
M1 y = tx, so the line meets C again where t = 1, at (2, 2)
M1 area under C from x = 0 to x = 2 is int_1^(sqrt(3)) (6t^2 - 2t^4) dt, less the triangle of area (1/2) x 2 x 2
A1 (12sqrt(3)/5 - 8/5) - 2
A1 (6/5)(2sqrt(3) - 3) oe, which is less than half of 24sqrt(3)/5 so it is the smaller piece''')],
 'A self-crossing curve, the shortcut y = tx, and limits in t that run backwards.', c)


def c():
    for n in (3, 10, 501):
        up = sum(mp.mpf(1) / (n + r) for r in range(n)); lo = sum(mp.mpf(1) / (n + r) for r in range(1, n + 1))
        assert lo < ln(2) < up; eq(up - lo, mp.mpf(1) / (2 * n))
    eq(quad(ln, 1, 2), 2 * ln(2) - 1)
    n = 10 ** 7; eq(mp.exp((mp.loggamma(2 * n + 1) - mp.loggamma(n + 1)) / n - ln(n)), 4 / e, 1e-6)
S(['1.8.3', '1.8.7', '1.4.2', '1.6.3'], 'Rectangles, ln 2 and a product', SHOW + '''The area under the curve y = 1/x between x = 1 and x = 2 is split into n strips, each of width 1/n, where n is a positive integer.''', [
 ('By considering rectangles that lie below the curve and rectangles that lie above it, show that\nsum_(r=1)^n 1/(n + r) < ln 2 < sum_(r=0)^(n-1) 1/(n + r)', '''
M1 the edges of the strips are x = 1 + r/n, where y = 1/(1 + r/n) = n/(n + r)
A1 a rectangle on the strip has area (1/n) x n/(n + r) = 1/(n + r)
M1 y = 1/x is decreasing, so the right-hand edge gives a rectangle below the curve (r = 1 to n) and the left-hand edge gives one above it (r = 0 to n - 1)
A1* the area under the curve is [ln x] from 1 to 2 = ln 2, which lies between the two sums, cso'''),
 ('Find the smallest value of n for which these two sums differ by less than 0.001', '''
M1 all the terms cancel except the first and the last: 1/n - 1/(2n)
A1 1/(2n) < 0.001, so n > 500 and the smallest value is n = 501'''),
 ('Show that the limit, as n -> infinity, of sum_(r=1)^n (1/n) ln(1 + r/n) is ln 4 - 1', '''
M1 with x = 1 + r/n and strips of width 1/n, the limit is int_1^2 ln x dx
dM1 by parts: [x ln x - x] from 1 to 2 (needs the M1 for the integral)
A1* (2 ln 2 - 2) - (0 - 1) = 2 ln 2 - 1 = ln 4 - 1, cso'''),
 ('P_n = (1 + 1/n)(1 + 2/n)(1 + 3/n)...(1 + n/n)\nDeduce the exact limit of (P_n)^(1/n) as n -> infinity.', '''
M1 ln((P_n)^(1/n)) = (1/n)(ln(1 + 1/n) + ln(1 + 2/n) + ... + ln(1 + n/n)), which is the sum in part (c)
A1 the limit is e^(ln 4 - 1) = 4/e cao''')],
 'The limit of a sum has to be built rather than recognised, and the last part hides the same sum inside a product.', c)


def c():
    for n in (1, 3, 5):
        for a in (2, 7): eq(quad(lambda x: 1 / (x * (x ** n + 1)), 1, a), ln(2 * mp.mpf(a) ** n / (a ** n + 1)) / n)
    eq(quad(lambda x: 1 / (x * (x ** 4 + 1)), 1, 2), ln(mp.mpf(32) / 17) / 4)
    eq(quad(lambda x: 1 / (x * (x ** 3 + 1)), 1, 2, 10, 100, 10000), ln(2) / 3, 1e-8)
    eq(quad(lambda x: 1 / (x ** 4 + x), 2, 3), ln(mp.mpf(243) / 224) / 3)
S(['1.8.5', '1.8.4', '1.2.9', '1.6.3'], 'Partial fractions with an unknown power', SHOW + '''I_n(a) = int_1^a 1/(x(x^n + 1)) dx, where n is a positive integer and a > 1''', [
 ('Use the substitution u = x^n to show that\nI_n(a) = (1/n) ln(2a^n/(a^n + 1))', '''
M1 du/dx = nx^(n-1), so dx/x = du/(nu)
A1 (1/n) int_1^(a^n) 1/(u(u + 1)) du
M1 1/(u(u + 1)) = 1/u - 1/(u + 1)
dM1 (1/n) [ln u - ln(u + 1)] from u = 1 to u = a^n (needs the M1 for partial fractions)
A1* (1/n)(ln(a^n/(a^n + 1)) - ln(1/2)) = (1/n) ln(2a^n/(a^n + 1)), cso'''),
 ('Given that I_n(2) = (1/n) ln(32/17), find the value of n.', '''
M1 2 x 2^n/(2^n + 1) = 32/17, so 34 x 2^n = 32 x 2^n + 32
A1 2^n = 16, so n = 4'''),
 ('Show that, however large a is, I_3(a) < (1/3) ln 2', '''
M1 2a^3/(a^3 + 1) = 2 - 2/(a^3 + 1)
A1* this is less than 2 for every a > 1 and ln is an increasing function, so I_3(a) < (1/3) ln 2, cso'''),
 ('Hence find the exact value of int_2^3 1/(x^4 + x) dx, writing your answer as a single logarithm.', '''
M1 x^4 + x = x(x^3 + 1), so the integral is I_3(3) - I_3(2)
M1 (1/3)(ln(54/28) - ln(16/9))
A1 (1/3) ln(243/224) oe''')],
 'The power is a letter throughout, so the substitution, the partial fractions and the logs all have to be done in general.', c)


def c():
    for k in (mp.mpf('.3'), mp.mpf(2) / 3, 1, mp.mpf('1.7')):
        a = mp.asin(mp.mpf(k) / 2); f = lambda x: k * mp.cos(x) - mp.sin(2 * x)
        eq(quad(f, 0, a), mp.mpf(k) ** 2 / 4); eq(-quad(f, a, pi / 2), (1 - mp.mpf(k) / 2) ** 2)
    k = mp.mpf(2) / 3; eq((1 - k / 2) ** 2, 4 * k * k / 4)
    eq(quad(lambda x: min(mp.sin(2 * x), mp.cos(x)), 0, pi / 6, pi / 2), .75); eq(min(k * k / 4 + (1 - k / 2) ** 2 for k in (m / 500 for m in range(1, 1000))), .5)
S(['1.8.2', '1.8.1', '1.5.6', '1.5.5'], 'Two regions with a moving boundary', SHOW + '''The curves with equations
y = sin 2x and y = k cos x, 0 <= x <= pi/2
where k is a constant and 0 < k < 2, meet at the point where x = alpha and at the point where x = pi/2
The region R_1 is bounded by the two curves and the y-axis.
The region R_2 is the finite region enclosed by the two curves between x = alpha and x = pi/2''', [
 ('Show that sin alpha = k/2', '''
M1 2 sin x cos x = k cos x, so cos x (2 sin x - k) = 0
A1* cos x = 0 gives x = pi/2, so at the other point sin alpha = k/2, cso'''),
 ('Show that the area of R_1 is k^2/4', '''
M1 int_0^alpha (k cos x - sin 2x) dx = [k sin x + (1/2) cos 2x] from 0 to alpha
M1 k sin alpha + (1/2) cos 2alpha - 1/2 = k sin alpha - sin^2 alpha
A1* k(k/2) - k^2/4 = k^2/4, cso'''),
 ('Given that the area of R_2 is 4 times the area of R_1, find the exact value of k.', '''
M1 int_alpha^(pi/2) (sin 2x - k cos x) dx = [-(1/2) cos 2x - k sin x] from alpha to pi/2
A1 (1/2 - k) - (-(1/2)(1 - k^2/2) - k^2/2) = 1 - k + k^2/4
M1 1 - k + k^2/4 = k^2, so 3k^2 + 4k - 4 = 0
dM1 (3k - 2)(k + 2) = 0 (needs the M1 for the equation in k)
A1 k = 2/3 only, since 0 < k < 2'''),
 ('''As k varies, the total area of R_1 and R_2 changes. Find the least possible value of this total area.
Show also that, for the value of k that gives this least total, the region that lies above the x-axis and below both curves has area 3/4''', '''
M1 k^2/4 + 1 - k + k^2/4 = (1/2)(k - 1)^2 + 1/2
A1 least total area 1/2, when k = 1
M1 the area under y = sin 2x is int_0^(pi/2) sin 2x dx = 1, and the region below both curves is what is left when R_2 is removed
A1* 1 - (1 - 1/2)^2 = 3/4, cso''')],
 'The limit alpha is never found as an angle: everything has to be carried through sin alpha = k/2. The last region is never integrated directly.', c)


def c():
    b = mp.exp(pi)
    I = quad(lambda x: mp.sin(ln(x)), 1, 2, 5, 10, b); eq(I, (b + 1) / 2)
    J = quad(lambda x: mp.cos(ln(x)), 1, 2, 5, 10, b); eq(J, -(b + 1) / 2)
    q = mp.exp(pi / 4); eq(quad(lambda x: mp.cos(ln(x)) - mp.sin(ln(x)), 1, q), sqrt(2) / 2 * q - 1)
S(['1.8.7', '1.8.4', '1.7.3'], 'A sine of a logarithm', SHOW + '''The curve C has equation
y = sin(ln x), 1 <= x <= e^pi''', [
 ('Find the exact coordinates of the maximum point of C.', '''
M1 dy/dx = (1/x) cos(ln x) = 0, so ln x = pi/2
A1 (e^(pi/2), 1)'''),
 ('Use the substitution x = e^u, followed by integration by parts, to show that\nint_1^(e^pi) sin(ln x) dx = (e^pi + 1)/2', '''
M1 dx = e^u du, giving int_0^pi e^u sin u du
M1 by parts: [e^u sin u] - int e^u cos u du
dM1 by parts again: I = [e^u sin u - e^u cos u] from 0 to pi - I (needs the M1 for parts)
A1 2I = [e^u (sin u - cos u)] from 0 to pi
A1* 2I = e^pi - (-1), so I = (e^pi + 1)/2, cso'''),
 ('By differentiating x sin(ln x), find the exact value of int_1^(e^pi) cos(ln x) dx', '''
M1 d/dx (x sin(ln x)) = sin(ln x) + cos(ln x)
M1 int (sin(ln x) + cos(ln x)) dx = [x sin(ln x)] from 1 to e^pi = 0
A1 -(e^pi + 1)/2'''),
 ('The curve with equation y = cos(ln x) meets C once, at the point where x = q. Find the exact area of the region bounded by the two curves and the line x = 1', '''
B1 tan(ln x) = 1, so q = e^(pi/4)
M1 int (cos(ln x) - sin(ln x)) dx = x cos(ln x), since d/dx (x cos(ln x)) = cos(ln x) - sin(ln x)
dM1 [x cos(ln x)] from 1 to e^(pi/4) (needs the M1 for the integral)
A1 (1/sqrt(2)) e^(pi/4) - 1 oe''')],
 'Part (d) only opens up if you spot the partner of the derivative used in (c).', c)


def c():
    I = quad(lambda x: mp.cos(x) / (mp.cos(x) + mp.sin(x)), 0, pi / 4); eq(I, pi / 8 + ln(2) / 4)
    eq(quad(lambda u: 1 / ((1 + u) * (1 + u * u)), 0, 1), I)
    p, q = 2, 1
    eq(quad(lambda x: (7 * mp.cos(x) + mp.sin(x)) / (mp.cos(x) + mp.sin(x)), 0, pi / 4), pi + 3 * ln(2) / 2)
S(['1.8.4', '1.5.4', '1.5.7'], 'A pair of integrals', SHOW + '''I = int_0^(pi/4) cos x/(cos x + sin x) dx and J = int_0^(pi/4) sin x/(cos x + sin x) dx''', [
 ('By finding the values of I + J and I - J, show that I = pi/8 + (1/4) ln 2', '''
B1 I + J = int_0^(pi/4) 1 dx = pi/4
M1 I - J = int (cos x - sin x)/(cos x + sin x) dx, where the top is the derivative of the bottom
A1 [ln(cos x + sin x)] from 0 to pi/4 = ln(sqrt(2)) = (1/2) ln 2
A1* 2I = pi/4 + (1/2) ln 2, so I = pi/8 + (1/4) ln 2, cso'''),
 ('Hence find the exact value of int_0^(pi/4) (7 cos x + sin x)/(cos x + sin x) dx', '''
M1 7I + J, with J = pi/8 - (1/4) ln 2
A1 pi + (3/2) ln 2'''),
 ('Use the substitution u = tan x to find the exact value of int_0^1 1/((1 + u)(1 + u^2)) du', '''
B1 du/dx = sec^2 x and 1 + u^2 = sec^2 x, so du/(1 + u^2) = dx
M1 limits 0 and pi/4: int_0^(pi/4) 1/(1 + tan x) dx
dM1 multiplies top and bottom by cos x: int_0^(pi/4) cos x/(cos x + sin x) dx = I (needs the M1 for changing the variable)
A1 pi/8 + (1/4) ln 2''')],
 'Neither integral can be done alone. The last part looks like partial fractions but that route is not on the specification.', c)


def c():
    for p in (1, 2, mp.mpf('.7')):
        f = lambda x: x ** 3 - 5 * x + 2; m = 3 * p * p - 5; g = lambda x: m * (x - p) + f(p)
        eq(f(-2 * p), g(-2 * p)); eq(quad(lambda x: f(x) - g(x), -2 * p, p), mp.mpf(27) / 4 * p ** 4)
    A = [mp.mpf(27) / 4 * mp.mpf((-2) ** k) ** 4 for k in range(12)]
    assert sum(A[:7]) < 10 ** 9 < sum(A[:8])
S(['1.8.2', '1.7.2', '1.2.5', '1.4.4'], 'Tangent after tangent', SHOW + '''The curve C has equation y = x^3 - 5x + 2
The tangent to C at the point P_1, where x = p and p > 0, meets C again at the point P_2''', [
 ('Show that the x-coordinate of P_2 is -2p', '''
M1 dy/dx = 3p^2 - 5, so the tangent is y = (3p^2 - 5)(x - p) + p^3 - 5p + 2 = (3p^2 - 5)x - 2p^3 + 2
A1 meets C where x^3 - 3p^2 x + 2p^3 = 0
dM1 (x - p) is a repeated factor: (x - p)^2 (x + 2p) = 0 (needs the M1 for the tangent)
A1* x = p is P_1, so P_2 has x = -2p, cso'''),
 ('Show that the area of the finite region bounded by C and the tangent at P_1 is (27/4)p^4', '''
M1 int_(-2p)^p (x^3 - 3p^2 x + 2p^3) dx, C being above the tangent as (x - p)^2 (x + 2p) >= 0 here
A1 [x^4/4 - 3p^2 x^2/2 + 2p^3 x] from -2p to p
dM1 (p^4/4 - 3p^4/2 + 2p^4) - (4p^4 - 6p^4 - 4p^4) = 3p^4/4 + 6p^4 (needs the M1 for the integral)
A1* (27/4)p^4, cso'''),
 ('The tangent to C at P_2 meets C again at P_3, the tangent at P_3 meets C again at P_4, and so on. The region bounded by C and the tangent at P_n has area A_n\nGiven that p = 1, find the smallest value of N for which A_1 + A_2 + ... + A_N > 10^9', '''
M1 P_n has x = (-2)^(n-1) p, so p is replaced by -2p each time and each area is (-2)^4 = 16 times the one before
A1 A_1 + ... + A_N = (27/4)(16^N - 1)/15
M1 16^N > 1 + 10^9 x 60/27, so N > ln(2.22 x 10^9)/ln 16 = 7.76...
A1 N = 8''')],
 'All in terms of p, a repeated factor to spot, and a geometric series that comes from the geometry.', c)


def c():
    f = lambda x: sqrt(4 - x * x) - sqrt(3) / x
    r = roots(f, .5, 1.99); eq(r[0], 1); eq(r[1], sqrt(3))
    eq(quad(f, 1, sqrt(3)), pi / 3 - sqrt(3) / 2 * ln(3))
    ks = []
    for i in range(1, 400):
        x = 1 + (sqrt(3) - 1) * i / 400; ks += [x + sqrt(3) / x, x + sqrt(4 - x * x)]
    eq(min(ks), 2 * mp.mpf(3) ** .25, 1e-5); eq(max(ks), 2 * sqrt(2), 1e-5)
S(['1.8.4', '1.8.2', '1.3.1', '1.2.2'], 'Between a circle and a reciprocal curve', SHOW + '''The circle C_1 has equation x^2 + y^2 = 4
The curve C_2 has equation y = sqrt(3)/x, x > 0
The finite region R is enclosed by C_1 and C_2''', [
 ('Find the exact coordinates of the two points where C_1 and C_2 meet.', '''
M1 x^2 + 3/x^2 = 4, so x^4 - 4x^2 + 3 = 0
A1 x^2 = 1 or x^2 = 3
A1 (1, sqrt(3)) and (sqrt(3), 1)'''),
 ('Using a suitable trigonometric substitution, find the exact area of R.', '''
M1 area = int_1^(sqrt(3)) (sqrt(4 - x^2) - sqrt(3)/x) dx, with x = 2 sin theta and dx = 2 cos theta dtheta
A1 int 4 cos^2 theta dtheta with limits pi/6 and pi/3
dM1 int (2 + 2 cos 2theta) dtheta = 2theta + sin 2theta (needs the M1 for the substitution)
A1 (2pi/3 + sqrt(3)/2) - (pi/3 + sqrt(3)/2) = pi/3
B1 int_1^(sqrt(3)) sqrt(3)/x dx = sqrt(3) ln(sqrt(3)) = (sqrt(3)/2) ln 3
A1 pi/3 - (sqrt(3)/2) ln 3 cao'''),
 ('The line with equation x + y = k, where k is a constant, passes through the inside of R. Find the exact range of possible values of k.', '''
M1 the line touches C_2 when x^2 - kx + sqrt(3) = 0 has equal roots: k^2 = 4sqrt(3)
A1 k = 2 x 3^(1/4), touching where x = 3^(1/4) = 1.316..., which is between 1 and sqrt(3), so on the edge of R
M1 the line touches C_1 when its distance from O is 2: k/sqrt(2) = 2, at (sqrt(2), sqrt(2)), which is also on the edge of R
A1 2 x 3^(1/4) < k < 2sqrt(2)''')],
 'No substitution is given and nothing says the two curves meet twice. The last part needs the picture: a different curve sets each end of the range.', c)


def c():
    g = lambda x: (mp.sin(2 * x) * mp.cos(2 * x)) ** 2
    x = m('.31'); eq(g(x), (1 - mp.cos(8 * x)) / 8)
    f = lambda x: 2 * x - mp.sin(8 * x) / 4 + 1; eq(mp.diff(f, x), 16 * g(x), 1e-9); eq(f(pi / 8), pi / 4 + 1)
    eq(quad(lambda x: mp.sin(2 * x) ** 2 * mp.cos(2 * x) ** 3, 0, pi / 4), m(1) / 15)
    eq(quad(lambda x: g(x) * (1 + mp.cos(2 * x)) ** 2, 0, pi / 4), 3 * pi / 64 + m(2) / 15)
S(['1.8.4', '1.5.5', '1.8.1', '1.8.0'], 'Even powers and odd powers', SHOW, [
 ('Show that sin^2 2x cos^2 2x = (1/8)(1 - cos 8x)', '''
M1 sin 2x cos 2x = (1/2) sin 4x, so the left-hand side is (1/4) sin^2 4x
M1 sin^2 4x = (1/2)(1 - cos 8x)
A1* (1/8)(1 - cos 8x), cso'''),
 ('''The curve y = f(x) passes through the point (pi/8, pi/4 + 1), and f'(x) = 16 sin^2 2x cos^2 2x
Find f(x).''', '''
M1 f'(x) = 2 - 2 cos 8x
A1 f(x) = 2x - (1/4) sin 8x + c
A1 pi/4 + 1 = pi/4 - 0 + c, so f(x) = 2x - (1/4) sin 8x + 1'''),
 ('Using a suitable substitution, find the exact value of int_0^(pi/4) sin^2 2x cos^3 2x dx', '''
M1 u = sin 2x, du/dx = 2 cos 2x, so cos 2x dx = (1/2) du
M1 cos^2 2x = 1 - u^2, giving (1/2) ∫ u^2 (1 - u^2) du
A1 limits u = 0 and u = 1: (1/2) [u^3/3 - u^5/5] from 0 to 1
A1 1/15'''),
 ('Hence find the exact value of int_0^(pi/4) sin^2 2x cos^2 2x (1 + cos 2x)^2 dx', '''
M1 expands (1 + cos 2x)^2 to give sin^2 2x cos^2 2x + 2 sin^2 2x cos^3 2x + sin^2 2x cos^4 2x
A1 the first two integrals are (1/8)(pi/4) = pi/32 and 2 x 1/15 = 2/15
M1 for the third, cos^2 2x = (1/2)(1 + cos 4x), giving half of the first integral plus (1/8) ∫ sin^2 4x cos 4x dx
A1 [(1/96) sin^3 4x] from 0 to pi/4 = 0, so the third integral is pi/64
A1 (3pi)/64 + 2/15''')],
 'Even powers need a double angle and odd powers need a substitution, and the last part mixes both without saying which is which.', c)


def c():
    g = lambda x, a=2: sqrt(a * a - x * x) / x ** 2
    eq(quad(g, 1, sqrt(3)), 2 * sqrt(3) / 3 - pi / 6); eq(quad(lambda x: 1 / sqrt(4 - x * x), 1, sqrt(3)), pi / 6)
    for a in (m('.7'), m(5)): eq(quad(lambda x: g(x, a), a / 2, a * sqrt(3) / 2), 2 * sqrt(3) / 3 - pi / 6)
    eq(quad(g, 1, 2), sqrt(3) - pi / 3, 1e-8)
S(['1.8.4', '1.8.7', '1.5.4', '1.8.2'], 'A substitution you have to choose', SHOW + '''The curve C has equation y = (sqrt(4 - x^2))/x^2, 0 < x <= 2''', [
 ('Using a suitable trigonometric substitution, show that int_1^(sqrt(3)) (sqrt(4 - x^2))/x^2 dx = (2 sqrt(3))/3 - pi/6', '''
M1 x = 2 sin theta, dx = 2 cos theta dtheta and sqrt(4 - x^2) = 2 cos theta
A1 ∫ cot^2 theta dtheta
B1 x = 1 gives theta = pi/6 and x = sqrt(3) gives theta = pi/3
dM1 ∫ (cosec^2 theta - 1) dtheta = -cot theta - theta (needs the M1 for the substitution)
A1* (-1/sqrt(3) - pi/3) - (-sqrt(3) - pi/6) = (2 sqrt(3))/3 - pi/6, cso'''),
 ('By applying integration by parts to the integral in part (a), find the exact value of int_1^(sqrt(3)) 1/(sqrt(4 - x^2)) dx', '''
M1 u = sqrt(4 - x^2) and dv/dx = x^(-2), so du/dx = -x/sqrt(4 - x^2) and v = -1/x
A1 [-(sqrt(4 - x^2))/x] - ∫ 1/(sqrt(4 - x^2)) dx
M1 the bracket is -1/sqrt(3) + sqrt(3) = (2 sqrt(3))/3, so (2 sqrt(3))/3 - pi/6 = (2 sqrt(3))/3 - ∫ 1/(sqrt(4 - x^2)) dx
A1 pi/6 cao'''),
 ('''The constant a is positive. Show that the value of
int_(a/2)^(a sqrt(3)/2) (sqrt(a^2 - x^2))/x^2 dx
does not depend on a.''', '''
M1 x = a sin theta, dx = a cos theta dtheta and sqrt(a^2 - x^2) = a cos theta
M1 the integrand becomes (a cos theta x a cos theta)/(a^2 sin^2 theta) = cot^2 theta
A1* the limits are pi/6 and pi/3 for every a, so a has disappeared and the value is always (2 sqrt(3))/3 - pi/6, cso'''),
 ('The finite region R is bounded by C, the x-axis and the line x = 1. Find the exact area of R.', '''
M1 C meets the x-axis at x = 2, where theta = pi/2, so the limits are pi/6 and pi/2
A1 (0 - pi/2) - (-sqrt(3) - pi/6) = sqrt(3) - pi/3''')],
 'The substitution is not given, and the same integral is then used by parts to find a different one.', c)
