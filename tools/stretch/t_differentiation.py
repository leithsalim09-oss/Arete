"""Stretch set: Differentiation (1.7.0 to 1.7.4). Forming differential equations (1.7.5) is off the February mock and sits with 1.8.6."""
from lib import *

T = Topic('differentiation', 'Differentiation')
S = T.S
pi, sqrt, ln, e, m = mp.pi, mp.sqrt, mp.log, mp.e, mp.mpf


def c():
    f = lambda x: mp.tan(x) ** 2 - 4 * mp.tan(x)
    x = m('.7'); eq(mp.diff(mp.tan, x), mp.sec(x) ** 2)
    eq(mp.diff(f, x, 2), 2 * mp.sec(x) ** 2 * (3 * mp.tan(x) - 1) * (mp.tan(x) - 1), 1e-8)
    r = roots(lambda x: mp.diff(f, x, 2), -1.5, 1.5, 400); assert len(r) == 2
    eq(r[0], mp.atan(m(1) / 3), 1e-7); eq(r[1], pi / 4, 1e-7)
    eq(-quad(f, 0, mp.atan(4)), 2 * ln(17) + mp.atan(4) - 4)
S(['1.7.0', '1.5.5', '1.7.3', '1.8.2', '1.8.1'], 'First principles for tan x', SHOW + '''In this question x is measured in radians and -pi/2 < x < pi/2''', [
 ('Given that (tan h)/h -> 1 as h -> 0, use differentiation from first principles to show that the derivative of tan x is sec^2 x', '''
M1 (tan(x + h) - tan x)/h
M1 tan(x + h) = (tan x + tan h)/(1 - tan x tan h)
A1 the top becomes tan h + tan^2 x tan h, so the gradient of the chord is ((tan h)/h) x (1 + tan^2 x)/(1 - tan x tan h)
M1 as h -> 0, (tan h)/h -> 1 and tan h -> 0, so 1 - tan x tan h -> 1
A1* dy/dx = 1 + tan^2 x = sec^2 x, cso'''),
 ('''The curve C has equation y = tan^2 x - 4 tan x
Show that d^2y/dx^2 = 2(3 tan x - 1)(tan x - 1) sec^2 x''', '''
M1 dy/dx = 2 tan x sec^2 x - 4 sec^2 x
A1 = 2(tan x - 2)(1 + tan^2 x) = 2 tan^3 x - 4 tan^2 x + 2 tan x - 4
M1 d^2y/dx^2 = (6 tan^2 x - 8 tan x + 2) sec^2 x
A1* = 2(3 tan x - 1)(tan x - 1) sec^2 x, cso'''),
 ('Find the exact range of values of x for which C is concave.', '''
M1 sec^2 x > 0, so d^2y/dx^2 < 0 when 1/3 < tan x < 1
A1 arctan(1/3) < x < pi/4'''),
 ('The finite region R is bounded by C and the x-axis. Find the exact area of R.', '''
B1 C meets the x-axis where tan x = 0 and tan x = 4, so at x = 0 and x = arctan 4
M1 tan^2 x = sec^2 x - 1, so ∫ (tan^2 x - 4 tan x) dx = tan x - x - 4 ln(sec x)
M1 with tan x = 4, sec^2 x = 17, so ln(sec x) = (1/2) ln 17
A1 the integral is 4 - arctan 4 - 2 ln 17, which is negative as C is below the axis, so the area is 2 ln 17 + arctan 4 - 4''')],
 'First principles is asked for a function whose limit is not a standard one, and everything after it stays in terms of tan x.', c)


def c():
    pts = []
    for i in range(20000):
        th = 2 * pi * i / 20000; r2 = 12 / (1 + mp.cos(th) * mp.sin(th)); pts.append((r2, sqrt(r2) * mp.sin(th)))
    eq(min(p[0] for p in pts), 8, 1e-6); eq(max(p[0] for p in pts), 24, 1e-6); eq(max(p[1] for p in pts), 4, 1e-6)
    eq(2 * sqrt(8) * 2 * sqrt(24), 32 * sqrt(3))
S(['1.7.4', '1.3.0', '1.3.1'], 'A tilted oval between two circles', SHOW + '''The curve C has equation x^2 + xy + y^2 = 12''', [
 ('Show that dy/dx = -(2x + y)/(x + 2y)', '''
M1 2x + (y + x dy/dx) + 2y dy/dx = 0
A1* (x + 2y) dy/dx = -(2x + y), so dy/dx = -(2x + y)/(x + 2y), cso'''),
 ('Find the greatest value of y on C.', '''
M1 dy/dx = 0 gives y = -2x
dM1 x^2 - 2x^2 + 4x^2 = 12, so x^2 = 4 (needs the M1 for y = -2x)
A1 y = 4, at (-2, 4)'''),
 ('The normal to C at the point P passes through the origin O. Find the coordinates of all the possible positions of P.', '''
M1 the normal at (x, y) has gradient y/x, so dy/dx = -x/y
A1 y(2x + y) = x(x + 2y), so y^2 = x^2
M1 y = x gives 3x^2 = 12, and y = -x gives x^2 = 12
A1 (2, 2) and (-2, -2)
A1 (2sqrt(3), -2sqrt(3)) and (-2sqrt(3), 2sqrt(3))'''),
 ('The tangents to C at these points form a rectangle. Find its exact area.', '''
M1 OP is perpendicular to each tangent, so the sides are twice the distances OP: 2 x 2sqrt(2) and 2 x 2sqrt(6)
A1 4sqrt(2) x 4sqrt(6) = 32sqrt(3)'''),
 ('Deduce the greatest possible value and the least possible value of x^2 + y^2 for points on C.', '''
M1 where OP is greatest or least, a circle with centre O touches C, so the normal to C passes through O
A1 greatest 24, least 8''')],
 'The condition "normal passes through O" has to be turned into algebra, then used again to bound a second expression.', c)


def c():
    X = lambda t: mp.exp(t) * mp.cos(t); Y = lambda t: mp.exp(t) * mp.sin(t)
    for t in (m('.2'), m(-1), m(2)): eq(mp.diff(Y, t) / mp.diff(X, t), mp.tan(t + pi / 4))
    ts = roots(lambda t: mp.sin(t) + mp.cos(t), -60, 0)
    eq(sum(mp.exp(t) for t in ts), mp.exp(3 * pi / 4) / (mp.exp(pi) - 1), 1e-9)
S(['1.7.4', '1.5.5', '1.4.4', '1.3.2'], 'A spiral with a constant angle', SHOW + '''The curve C has parametric equations
x = e^t cos t, y = e^t sin t, t in R
The point P on C has parameter t, and O is the origin.''', [
 ('Show that dy/dx = tan(t + pi/4)', '''
M1 dx/dt = e^t cos t - e^t sin t and dy/dt = e^t sin t + e^t cos t
A1 dy/dx = (sin t + cos t)/(cos t - sin t)
M1 divides top and bottom by cos t: (tan t + 1)/(1 - tan t)
A1* = (tan t + tan(pi/4))/(1 - tan t tan(pi/4)) = tan(t + pi/4), cso'''),
 ('Hence show that the acute angle between OP and the tangent to C at P is the same for every point P on C, and state this angle.', '''
M1 the gradient of OP is e^t sin t/(e^t cos t) = tan t, so OP is at angle t to the x-axis
A1 the tangent is at angle t + pi/4 to the x-axis, so the angle between them is always pi/4'''),
 ('''The points on C with t < 0 at which the tangent is parallel to the x-axis are, in order of decreasing t, P_1, P_2, P_3, ...
Find the exact value of OP_1 + OP_2 + OP_3 + ...''', '''
M1 tan(t + pi/4) = 0 with t < 0 gives t = -pi/4, -5pi/4, -9pi/4, ...
B1 OP = sqrt(e^(2t) cos^2 t + e^(2t) sin^2 t) = e^t
A1 the distances are e^(-pi/4), e^(-5pi/4), ..., a geometric series with first term e^(-pi/4) and common ratio e^(-pi)
A1 sum to infinity = e^(-pi/4)/(1 - e^(-pi)) oe''')],
 'An angle property proved from a derivative, then a geometric series made of distances along the spiral.', c)


def c():
    x = lambda th: sqrt(89 - 80 * mp.cos(th)); r = lambda th: mp.diff(x, th) / 10
    th = mp.acos(m(5) / 8); eq(r(th), .5, 1e-9)
    assert all(r(pi * i / 500) <= m('.5') + 1e-12 for i in range(1, 500))
    eq(x(th) ** 2 + 25, 64); eq(x(pi / 3), 7); eq(r(pi / 3), 2 * sqrt(3) / 7)
S(['1.7.3', '1.7.2', '1.5.0', '1.5.4'], 'The fastest moment of an opening angle', SHOW + '''In triangle ABC, AB = 5 cm and AC = 8 cm.
Angle BAC is theta radians, 0 < theta < pi, and theta increases at a constant rate of 0.1 radians per second.
The length of BC is x cm.''', [
 ('Find the exact rate at which x is increasing at the instant when theta = pi/3', '''
M1 x^2 = 89 - 80 cos theta, so 2x dx/dtheta = 80 sin theta
A1 x = 7 when theta = pi/3
M1 dx/dt = (40 sin theta/x) x 0.1
A1 (2sqrt(3))/7 cm per second oe'''),
 ('Show that dx/dtheta is greatest when 40 cos^2 theta - 89 cos theta + 40 = 0', '''
M1 (dx/dtheta)^2 = 1600 sin^2 theta/(89 - 80 cos theta), which is greatest when dx/dtheta is greatest since dx/dtheta > 0
M1 quotient rule, top equal to zero: 2 sin theta cos theta (89 - 80 cos theta) - 80 sin^3 theta = 0
A1 sin theta is not 0, so 178 cos theta - 160 cos^2 theta = 80(1 - cos^2 theta)
A1* 80 cos^2 theta - 178 cos theta + 80 = 0, so 40 cos^2 theta - 89 cos theta + 40 = 0, cso'''),
 ('Hence find the greatest rate at which x increases, and show that triangle ABC is right-angled at that instant.', '''
M1 (8 cos theta - 5)(5 cos theta - 8) = 0
A1 cos theta = 5/8, rejecting 8/5 as it is more than 1
M1 x^2 = 89 - 50 = 39 and sin theta = sqrt(39)/8, so dx/dt = 0.1 x 40 x (sqrt(39)/8)/sqrt(39)
A1 0.5 cm per second
A1 AB^2 + BC^2 = 25 + 39 = 64 = AC^2, so angle ABC is a right angle''')],
 'The rate itself has to be maximised, so a connected-rates answer becomes the thing you differentiate.', c)


def c():
    L = lambda t: 8 / mp.sin(t) + 1 / mp.cos(t)
    eq(L(mp.atan(2)), 5 * sqrt(5)); assert all(L(pi / 2 * i / 900) >= 5 * sqrt(5) for i in range(1, 900))
    a, b = m(3), m(2); G = lambda t: a ** 3 / mp.sin(t) + b ** 3 / mp.cos(t)
    eq(min(G(pi / 2 * i / 9000) for i in range(1, 9000)), (a * a + b * b) ** m(1.5), 1e-6)
S(['1.7.2', '1.7.3', '1.5.3', '1.2.10'], 'Round the corner', '''Two corridors meet at a right angle. One corridor is 8 m wide and the other is 1 m wide.
A thin straight pole is held horizontally. It touches the inside corner, and its ends touch the outer walls of the two corridors.
The pole makes an angle theta with the walls of the 1 m corridor, 0 < theta < pi/2''', [
 ('Given that the length of the pole in this position is L m, show that L = 1/sin theta + 8/cos theta', '''
M1 the part of the pole in the 1 m corridor spans its full width, so its length is 1/sin theta
A1* the part in the 8 m corridor spans its full width, so its length is 8/cos theta, and L = 1/sin theta + 8/cos theta, cso'''),
 ('Find, in the form a sqrt(b), the least value of L as theta varies. Justify that it is a minimum.', '''
M1 dL/dtheta = -cosec theta cot theta + 8 sec theta tan theta
A1 = -cos theta/sin^2 theta + 8 sin theta/cos^2 theta
M1 8 sin^3 theta = cos^3 theta, so tan theta = 1/2
M1 sin theta = 1/sqrt(5) and cos theta = 2/sqrt(5), so L = sqrt(5) + 4sqrt(5)
A1 5 sqrt(5)
B1 dL/dtheta < 0 when tan theta < 1/2 and dL/dtheta > 0 when tan theta > 1/2, so it is a minimum'''),
 ('A pole of length 11 m is carried horizontally along one corridor. Determine whether it can be taken round the corner into the other corridor.', '''
M1 to get round, there must be room for the pole at every angle theta, so its length must be no more than the least value of L
A1 5 sqrt(5) = 11.18... > 11, so it can'''),
 ('Suppose instead that the corridors are a^3 metres wide and b^3 metres wide, where a and b are positive constants. Show that the longest pole that can be carried round the corner has length (a^2 + b^2)^(3/2) metres.', '''
M1 L = a^3/sin theta + b^3/cos theta has its minimum where b^3 sin^3 theta = a^3 cos^3 theta, so tan theta = a/b
A1 sin theta = a/sqrt(a^2 + b^2) and cos theta = b/sqrt(a^2 + b^2)
A1* L = (a^2 + b^2) sqrt(a^2 + b^2) = (a^2 + b^2)^(3/2), cso''')],
 'A minimum answers a question about a maximum, and then the whole thing is repeated with letters.', c)


def c():
    def cnt(a, b): return len(roots(lambda t: 2 * t ** 3 + (1 - 2 * b) * t - a, -20, 20))
    for a, b in ((1, 3), (4, 3), (4, 4), (-2, 2), (-2, 3), (10, 5), (10, 8)):
        want = 3 if 27 * a * a < 2 * (2 * b - 1) ** 3 else 1
        assert cnt(m(a), m(b)) == want, (a, b)
    for t in (2, -1): eq(2 * t ** 3 - 6 * t, 4)
S(['1.7.2', '1.2.5', '1.2.6', '1.2.4'], 'How many normals?', SHOW + '''The curve C has equation y = x^2
The normal to C at the point (t, t^2) passes through the point A(a, b).''', [
 ('Show that 2t^3 + (1 - 2b)t - a = 0', '''
M1 the gradient of the normal is -1/(2t), so b - t^2 = -(a - t)/(2t)
A1* 2bt - 2t^3 = -a + t, so 2t^3 + (1 - 2b)t - a = 0, which also holds for the normal x = 0 at t = 0, cso'''),
 ('Given that A is the point (4, 7/2), find the coordinates of every point on C whose normal passes through A.', '''
M1 2t^3 - 6t - 4 = 0, so t^3 - 3t - 2 = 0
M1 t = 2 is a root: (t - 2)(t^2 + 2t + 1) = 0
A1 (2, 4) and (-1, 1) only, since t = -1 is a repeated root'''),
 ('Prove that exactly three normals to C pass through A(a, b) if and only if b > 1/2 and 27a^2 < 2(2b - 1)^3', '''
M1 let g(t) = 2t^3 + (1 - 2b)t - a, so g'(t) = 6t^2 - (2b - 1)
A1 if b <= 1/2 then g'(t) >= 0, so g is increasing and has only one root
A1 if b > 1/2, g has turning points at t = s and t = -s, where s^2 = (2b - 1)/6
M1 g(s) = 2s^3 - 6s^3 - a = -4s^3 - a, and g(-s) = 4s^3 - a
M1 there are three distinct roots exactly when the turning points are on opposite sides of the t-axis: -4s^3 < a < 4s^3, so a^2 < 16s^6
A1* 16s^6 = 16(2b - 1)^3/216 = 2(2b - 1)^3/27, so 27a^2 < 2(2b - 1)^3, cso''')],
 'Counting normals becomes counting the roots of a cubic with two letters in it.', c)


def c():
    f = lambda x: ln(x) / x
    eq(mp.findroot(lambda x: mp.diff(f, x), 2.5), e, 1e-9); eq(f(e), 1 / e)
    r = mp.findroot(lambda x: mp.diff(f, x, 2), 4.4); eq(r, mp.exp(1.5), 1e-7); eq(f(r), 1.5 * mp.exp(-1.5), 1e-7)
    n = lambda k: len(roots(lambda x: ln(x) - k * x, .01, 400, 9000))
    assert [n(m('.1')), n(m('.36')), n(m('.38')), n(m('-.5'))] == [2, 2, 0, 1]
    eq(quad(f, e, mp.exp(2), mp.exp(3)) / quad(f, 1, e), 8)
S(['1.7.3', '1.7.2', '1.7.0', '1.6.3', '1.8.2'], 'A logarithm over x', SHOW + '''The curve C has equation y = (ln x)/x, x > 0''', [
 ('Find dy/dx, and hence show that (ln x)/x <= 1/e for all x > 0', '''
M1 dy/dx = (x(1/x) - ln x)/x^2
A1 dy/dx = (1 - ln x)/x^2
A1* dy/dx > 0 for 0 < x < e and dy/dx < 0 for x > e, so the greatest value of y is (ln e)/e = 1/e, cso'''),
 ('Find the exact coordinates of the point of inflection of C, justifying that it is a point of inflection.', '''
M1 d^2y/dx^2 = (x^2 (-1/x) - 2x(1 - ln x))/x^4
A1 d^2y/dx^2 = (2 ln x - 3)/x^3
A1 (e^(3/2), (3/2)e^(-3/2))
B1 2 ln x - 3 is negative just before x = e^(3/2) and positive just after, so d^2y/dx^2 changes sign'''),
 ('''The equation x = e^(kx), where k is a constant, is to be solved for real values of x.
Find the set of values of k for which the equation has exactly two real roots, and the set of values of k for which it has no real roots.''', '''
M1 e^(kx) > 0, so x > 0 and taking logs gives ln x = kx, that is (ln x)/x = k
M1 compares the line y = k with C: y -> 0 from above as x -> infinity, and y decreases without limit as x -> 0
A1 exactly two real roots when 0 < k < 1/e
A1 no real roots when k > 1/e'''),
 ('The region bounded by C, the x-axis and the line x = a, where a > e, is divided into two parts by the vertical line through the maximum point of C. The area of the right-hand part is 8 times the area of the left-hand part. Find the exact value of a.', '''
M1 int (ln x)/x dx = (1/2)(ln x)^2, by reversing the chain rule or with u = ln x
M1 the two areas are 1/2 and (1/2)(ln a)^2 - 1/2, so (ln a)^2 - 1 = 8
A1 ln a = 3 as a > e, so a = e^3''')],
 'The equation in part (c) does not look like the curve until logs are taken, and it is then solved without finding a single root.', c)


def c():
    f = lambda x: mp.asin(2 * x * sqrt(1 - x * x))
    for x in (m('.2'), m('.6')): eq(mp.diff(f, x), 2 / sqrt(1 - x * x), 1e-9)
    for x in (m('.75'), m('.95')): eq(mp.diff(f, x), -2 / sqrt(1 - x * x), 1e-9)
    assert max(f(m(i) / 1000) for i in range(1, 1000)) <= pi / 2 + m('1e-20'); eq(f(1 / sqrt(2)), pi / 2)
    a = m('.5'); eq(a - f(a) / mp.diff(f, a), m(1) / 2 - sqrt(3) * pi / 12, 1e-9)
S(['1.7.3', '1.5.3', '1.7.2', '1.2.6'], 'A maximum with no zero gradient', SHOW + '''The function f is defined by
f(x) = arcsin(2x sqrt(1 - x^2)), 0 < x < 1''', [
 ('Given that y = arcsin u, show that dy/du = 1/sqrt(1 - u^2) for -1 < u < 1', '''
M1 u = sin y, so du/dy = cos y
A1* cos y = sqrt(1 - sin^2 y), positive since -pi/2 < y < pi/2, so dy/du = 1/sqrt(1 - u^2), cso'''),
 ("Show that, when x is not 1/sqrt(2), f'(x) is either 2/sqrt(1 - x^2) or -2/sqrt(1 - x^2), stating the values of x for which each is true.", '''
M1 with u = 2x sqrt(1 - x^2), du/dx = 2 sqrt(1 - x^2) - 2x^2/sqrt(1 - x^2)
A1 du/dx = 2(1 - 2x^2)/sqrt(1 - x^2)
M1 1 - u^2 = 1 - 4x^2 + 4x^4 = (1 - 2x^2)^2
A1 sqrt(1 - u^2) = |1 - 2x^2|, not simply 1 - 2x^2
A1* f'(x) = 2/sqrt(1 - x^2) for 0 < x < 1/sqrt(2), and f'(x) = -2/sqrt(1 - x^2) for 1/sqrt(2) < x < 1, cso'''),
 ("Hence find the exact coordinates of the maximum point on the curve y = f(x), and explain why this point cannot be found by solving f'(x) = 0", '''
M1 f'(x) > 0 for x < 1/sqrt(2) and f'(x) < 0 for x > 1/sqrt(2), so f changes from increasing to decreasing at x = 1/sqrt(2)
A1 (1/sqrt(2), pi/2)
B1 neither 2/sqrt(1 - x^2) nor -2/sqrt(1 - x^2) is ever zero: the gradient jumps from positive to negative at a corner, where f'(x) is not defined'''),
 ('The tangent to the curve y = f(x) at the point where x = 1/2 crosses the x-axis at the point A. Find the exact x-coordinate of A.', '''
B1 f(1/2) = arcsin(sqrt(3)/2) = pi/3
M1 1/2 < 1/sqrt(2), so the gradient is 2/sqrt(3/4) = 4/sqrt(3), and 0 - pi/3 = (4/sqrt(3))(x - 1/2)
A1 x = 1/2 - (sqrt(3) pi)/12 oe''')],
 'A square root of a square has to be written as a modulus, which leaves a curve with a corner at its highest point.', c)


def c():
    for k in (m(1), m('2.5')):
        f = lambda x: x * x * mp.exp(-k * x)
        r = roots(lambda x: mp.diff(f, x, 2), .01, 8, 400); assert len(r) == 2
        eq(r[0], (2 - sqrt(2)) / k, 1e-7); eq(r[1], (2 + sqrt(2)) / k, 1e-7); eq(f(2 / k), 4 / k ** 2 * mp.exp(-2))
        for s, x in ((-1, r[0]), (1, r[1])): eq(f(x), mp.exp(-2 - s * sqrt(2)) * x * x, 1e-7)
    k = 2 * sqrt(2); eq((2 + sqrt(2)) / k - (2 - sqrt(2)) / k, 1)
S(['1.7.0', '1.7.1', '1.7.2', '1.7.3', '1.2.2'], 'Every curve in the family', SHOW + '''For each positive constant k, the curve C_k has equation
y = x^2 e^(-kx), x > 0''', [
 ('Show that, as k varies, the maximum points of the curves C_k all lie on the curve with equation y = x^2/e^2', '''
M1 dy/dx = 2x e^(-kx) - kx^2 e^(-kx) = x e^(-kx) (2 - kx)
A1 dy/dx changes from positive to negative at x = 2/k, so the maximum point has kx = 2
A1* there y = x^2 e^(-2) = x^2/e^2, whatever the value of k, cso'''),
 ('Show that each curve C_k has exactly two points of inflection, and find, in terms of k, their x-coordinates.', '''
M1 d^2y/dx^2 = e^(-kx) (2 - 2kx) - k e^(-kx) (2x - kx^2)
A1 = e^(-kx) (k^2 x^2 - 4kx + 2)
M1 kx = (4 +/- sqrt(8))/2
A1 x = (2 + sqrt(2))/k and x = (2 - sqrt(2))/k
A1 the quadratic has two distinct positive roots, so d^2y/dx^2 changes sign at each and both are points of inflection'''),
 ('Find the equations of the two curves on which the points of inflection lie as k varies.', '''
M1 replaces kx in e^(-kx) by 2 + sqrt(2) or 2 - sqrt(2)
A1 y = e^{-2-sqrt(2)} x^2 and y = e^{-2+sqrt(2)} x^2'''),
 ('For one value of k, the curve C_k is concave on an interval of length 1 and nowhere else. Find the exact area of the triangle whose vertices are the origin and the feet of the perpendiculars from the maximum point to the axes.', '''
M1 concave between the points of inflection: (2sqrt(2))/k = 1, so k = 2sqrt(2)
A1 the maximum point is (1/sqrt(2), 1/(2e^2))
A1 area = (1/2) x (1/sqrt(2)) x 1/(2e^2) = sqrt(2)/(8e^2) oe''')],
 'The constant is never given. The trick is to eliminate k by treating kx as one number.', c)
