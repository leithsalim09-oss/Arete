"""Stretch set: Coordinate geometry (1.3.0 to 1.3.3)."""
from lib import *

T = Topic('coordinate', 'Coordinate geometry')
S = T.S
pi, sqrt, ln, e, m = mp.pi, mp.sqrt, mp.log, mp.e, mp.mpf


def c():
    g, k = m(5) / 12, m(13) / 4
    eq(abs(k) / sqrt(1 + g * g), 3); eq(abs(13 * g + k) / sqrt(1 + g * g), 8)
    f = mp.asin(m(5) / 13); eq(sqrt(m(13) ** 2 - 25), 12)
    # belt length by walking round the support function of the two discs
    per = quad(lambda t: max(3, 13 * mp.cos(t) + 8), 0, pi / 2 + f, pi) * 2
    eq(per, 24 + 11 * pi + 10 * f, 1e-8)
S(['1.3.1', '1.3.0', '1.5.0'], 'A belt round two wheels', SHOW + '''The circle C_1 has centre O and radius 3
The circle C_2 has centre (13, 0) and radius 8
The line l has positive gradient, touches both circles, and has both circles on the same side of it.''', [
 ('Show that the distance between the two points at which l touches the circles is 12', '''
M1 the radii to the points of contact are both perpendicular to l, so they are parallel. Drawing a line through O parallel to l makes a right-angled triangle with hypotenuse 13 and one side 8 - 3 = 5
A1* sqrt(13^2 - 5^2) = 12'''),
 ('Find an equation for l, giving your answer in the form ay = bx + c, where a, b and c are integers.', '''
M1 the angle between l and the x-axis has tangent 5/12, so y = (5/12)x + k
M1 the distance from O to l is 3: the perpendicular from O has equation y = -(12/5)x and meets l where x = -(60/169)k, y = (144/169)k
A1 this distance is (12/13)k = 3, so k = 13/4
A1 12y = 5x + 39'''),
 ('Find the coordinates of the point where l meets the other line that touches both circles in the same way.', '''
M1 by symmetry in the x-axis the two lines meet on the x-axis, so y = 0
A1 (-39/5, 0)'''),
 ('A belt passes tightly round the outside of both circles. Show that its length is 24 + 11pi + 10 arcsin(5/13)', '''
B1 the two straight pieces have total length 24
M1 the belt touches C_2 over an angle pi + 2phi and C_1 over an angle pi - 2phi, where sin phi = 5/13
M1 arcs 8(pi + 2phi) + 3(pi - 2phi)
A1* = 11pi + 10phi, so the length is 24 + 11pi + 10 arcsin(5/13), cso''')],
 'No points of contact are given, and the two arcs are different fractions of a circle.', c)


def c():
    for k in (m(2), m(3), m('1.5')):
        X = 3 * (k * k + 1) / (k * k - 1); R = 6 * k / (k * k - 1)
        for t in (m('.3'), m(2), m(4)):
            x, y = X + R * mp.cos(t), R * mp.sin(t); eq(mp.hypot(x + 3, y), k * mp.hypot(x - 3, y))
        eq(X * X, R * R + 9)
S(['1.3.1', '1.2.2', '1.1.0'], 'A constant ratio of distances', SHOW + '''A is the point (-3, 0) and B is the point (3, 0).
The point P(x, y) moves so that PA = k PB, where k is a constant and k > 1''', [
 ('Given that k = 2, show that P moves on a circle, and find its centre and radius.', '''
M1 (x + 3)^2 + y^2 = 4((x - 3)^2 + y^2)
A1 3x^2 - 30x + 3y^2 + 27 = 0, so x^2 - 10x + y^2 + 9 = 0
A1 (x - 5)^2 + y^2 = 16: centre (5, 0), radius 4'''),
 ('Show that, for any k > 1, P moves on a circle with centre (3(k^2 + 1)/(k^2 - 1), 0) and radius 6k/(k^2 - 1)', '''
M1 (k^2 - 1)x^2 - 6(k^2 + 1)x + (k^2 - 1)y^2 + 9(k^2 - 1) = 0
A1 x^2 - 6((k^2 + 1)/(k^2 - 1))x + y^2 + 9 = 0
M1 completes the square: radius^2 = 9(k^2 + 1)^2/((k^2 - 1)^2) - 9
A1* 9((k^2 + 1)^2 - (k^2 - 1)^2)/((k^2 - 1)^2) = 36k^2/((k^2 - 1)^2), so the radius is 6k/(k^2 - 1), cso'''),
 ('''D is the circle with diameter AB. The circle in part (b) meets D at the point Q.
Prove that, for every value of k, the tangents to the two circles at Q are perpendicular.''', '''
M1 D has centre O and radius 3. If the other circle has centre M and radius r, then OM^2 = 9(k^2 + 1)^2/((k^2 - 1)^2)
A1 from part (b), OM^2 = r^2 + 9 = MQ^2 + OQ^2
M1 by the converse of Pythagoras, angle OQM is a right angle
A1 each tangent at Q is perpendicular to the radius there, and the radii OQ and MQ are perpendicular, so the tangents are perpendicular''')],
 'A locus done with a letter, then a proof that never needs the coordinates of Q.', c)


def c():
    d = lambda a, b: mp.hypot(a[0] - b[0], a[1] - b[1]); A, B = (1, 5), (7, 3)
    eq(min(d(A, (m(i) / 1000, 0)) + d((m(i) / 1000, 0), B) for i in range(0, 8000)), 10, 1e-7)
    best = min((d(A, (0, m(i) / 40)) + d((0, m(i) / 40), (m(j) / 40, 0)) + d((m(j) / 40, 0), B), i / 40, j / 40) for i in range(120, 200, 2) for j in range(120, 200, 2))
    eq(best[0], 8 * sqrt(2)); assert best[1:] == (4, 4)
S(['1.3.0', '1.7.2', '1.2.10'], 'Two cushions', SHOW + '''A snooker table has two of its edges along the positive x-axis and the positive y-axis. The units are feet.
A small ball at A(1, 5) is to be hit so that it ends at B(7, 3).
Whenever the ball meets an edge, it leaves at the same angle to the edge as it arrived.''', [
 ('The ball travels from A to a point P on the x-axis and then to B. Find the coordinates of P and the total distance travelled.', '''
M1 reflects B in the x-axis to B'(7, -3). Equal angles at the edge mean that A, P and B' lie on a straight line
M1 AB' has gradient -8/6, so y - 5 = -(4/3)(x - 1)
A1 y = 0 gives P(19/4, 0)
A1 distance AB' = sqrt(6^2 + 8^2) = 10 feet'''),
 ('Show that, of all the paths from A to B that travel by way of a point on the x-axis, the path in part (a) is the shortest.', '''
M1 for any point X on the x-axis, XB = XB', so AX + XB = AX + XB'
A1 this is at least the straight line distance AB' = 10, with equality only when X is on AB', that is when X is P'''),
 ('The ball is hit from A so that it meets the y-axis at Q, then the x-axis at R, and then travels to B. Find the coordinates of Q and R, and the exact total distance travelled.', '''
M1 reflects A in the y-axis to A'(-1, 5) and B in the x-axis to B'(7, -3), so A', Q, R and B' lie on a straight line
A1 gradient -1: y = 4 - x
A1 Q(0, 4) and R(4, 0)
A1 distance A'B' = sqrt(8^2 + 8^2) = 8 sqrt(2) feet'''),
 ('Give one reason why a real ball may not follow this model.', '''
B1 a valid reason, for example the ball is not a point so its centre never reaches the edge, or spin and friction change the angle at which it leaves''')],
 'Straight-line geometry only, but nothing works until both ends of the path have been reflected.', c)


def c():
    X = lambda t: t - mp.sin(t); Y = lambda t: 1 - mp.cos(t)
    for t in (m('.7'), m(2), m(5)):
        g = mp.diff(Y, t) / mp.diff(X, t); eq(g, mp.cot(t / 2)); eq(Y(t) + g * (t - X(t)), 2)
    eq(quad(lambda t: Y(t) ** 2, 0, 2 * pi), 3 * pi)
    eq(quad(lambda t: (Y(t) - 1.5) * Y(t), 2 * pi / 3, 4 * pi / 3), 3 * sqrt(3) / 4)
S(['1.3.2', '1.7.4', '1.8.2', '1.5.5'], 'The path of a point on a wheel', SHOW + '''The curve C has parametric equations
x = theta - sin theta, y = 1 - cos theta, 0 <= theta <= 2pi
C is the path of a point P on the edge of a wheel of radius 1 that rolls along the x-axis. When P has parameter theta, the centre of the wheel is at (theta, 1).''', [
 ('Show that dy/dx = cot(theta/2)', '''
M1 dy/dx = sin theta/(1 - cos theta)
M1 = (2 sin(theta/2) cos(theta/2))/(2 sin^2 (theta/2))
A1* = cot(theta/2), cso'''),
 ('Prove that the tangent to C at P always passes through the highest point of the wheel.', '''
B1 the highest point is H(theta, 2)
M1 the gradient of PH is (2 - (1 - cos theta))/(theta - (theta - sin theta)) = (1 + cos theta)/sin theta
A1 = (2 cos^2 (theta/2))/(2 sin(theta/2) cos(theta/2)) = cot(theta/2), the gradient of the tangent at P, so the tangent passes through H'''),
 ('Show that the area between C and the x-axis is exactly three times the area of the wheel.', '''
M1 int y (dx/dtheta) dtheta = int_0^(2pi) (1 - cos theta)^2 dtheta
M1 = int_0^(2pi) (3/2 - 2 cos theta + (1/2) cos 2theta) dtheta
A1 [3theta/2 - 2 sin theta + (1/4) sin 2theta] from 0 to 2pi = 3pi, which is 3 x pi(1^2)'''),
 ('Find the exact area of the finite region enclosed by C and the line y = 3/2', '''
M1 1 - cos theta = 3/2 gives theta = 2pi/3 and theta = 4pi/3
M1 int (y - 3/2)(dx/dtheta) dtheta = int (-1/2 - cos theta)(1 - cos theta) dtheta
A1 = int (cos^2 theta - (1/2) cos theta - 1/2) dtheta = (1/4) sin 2theta - (1/2) sin theta
A1 from 2pi/3 to 4pi/3: 3sqrt(3)/8 - (-3sqrt(3)/8) = 3sqrt(3)/4''')],
 'A geometric fact about the wheel is proved from the gradient, then an area is cut off by a line that is not an axis.', c)


def c():
    X = lambda t: (1 - t * t) / (1 + t * t); Y = lambda t: 2 * t / (1 + t * t)
    for t in (m(1) / 2, m(1) / 3): eq(X(t) + Y(t), m(7) / 5)
    r = roots(lambda q: 8 * mp.cos(q) + mp.sin(q) - 4, -pi, pi, 1000); eq(r[0], 2 * mp.atan(-.5)); eq(r[1], 2 * mp.atan(m(2) / 3)); assert len(r) == 2
    r = roots(lambda q: 2 * mp.sin(q) - mp.cos(q) - 1, 0, 2 * pi, 1000); assert len(r) == 2; eq(r[0], 2 * mp.atan(.5)); eq(r[1], pi)
S(['1.3.2', '1.3.1', '1.5.5', '1.5.6', '1.1.0'], 'A circle with one point missing', SHOW + '''The curve C has parametric equations
x = (1 - t^2)/(1 + t^2), y = 2t/(1 + t^2), t in R''', [
 ('Show that every point of C lies on the circle x^2 + y^2 = 1, and find the coordinates of the one point of the circle that is not on C.', '''
M1 ((1 - t^2)^2 + 4t^2)/((1 + t^2)^2) = ((1 + t^2)^2)/((1 + t^2)^2) = 1
M1 x = -1 would need 1 - t^2 = -1 - t^2, which is impossible
A1 (-1, 0)'''),
 ('Find the coordinates of the points where C meets the line x + y = 7/5', '''
M1 5(1 - t^2 + 2t) = 7(1 + t^2), so 6t^2 - 5t + 1 = 0
A1 t = 1/2 or t = 1/3
A1 (3/5, 4/5) and (4/5, 3/5)'''),
 ('Deduce that there are infinitely many points on the circle x^2 + y^2 = 1 for which both coordinates are rational.', '''
M1 if t is rational then 1 - t^2, 2t and 1 + t^2 are rational and 1 + t^2 != 0, so x and y are rational
A1 different values of t give different points, as t = y/(1 + x), and there are infinitely many rational values of t'''),
 ('''The substitution t = tan(theta/2) gives cos theta = (1 - t^2)/(1 + t^2) and sin theta = 2t/(1 + t^2)
A student uses it to solve 2 sin theta - cos theta = 1 for 0 <= theta < 2pi, and finds only one solution.
Find the student's solution to 3 significant figures, and explain why there is another, stating its value.''', '''
M1 4t - (1 - t^2) = 1 + t^2, so t = 1/2
A1 theta = 2 arctan(1/2) = 0.927
B1 the substitution never gives the point (-1, 0), as tan(theta/2) is not defined at theta = pi
B1 theta = pi does satisfy the equation, 2(0) - (-1) = 1, so it is the other solution''')],
 'The missing point in part (a) is exactly the solution that goes missing in part (d).', c)


def c():
    A = lambda t: (1 + 6 * t, 2 + 8 * t); B = lambda t: (31 - 4 * t, 13 * t - 3)
    d = lambda t: mp.hypot(A(t)[0] - B(t)[0], A(t)[1] - B(t)[1])
    t = min((m(i) / 1000 for i in range(6000)), key=d); eq(t, 2.6, 1e-9); eq(d(t), 4 * sqrt(5))
    for T in (m(0), m('.4'), m(10) / 11, m('1.7')):
        g = lambda t: mp.hypot(A(t)[0] - B(t - T)[0], A(t)[1] - B(t - T)[1])
        lo = min((T + m(i) / 2000 for i in range(12000)), key=g); assert lo > T; eq(g(lo), 4 * sqrt(5) * abs(1 - m(11) * T / 10), 1e-3) if T != m(10) / 11 else eq(g(m(37) / 11), 0)
    p, q = A(m(37) / 11), B(m(27) / 11); eq(p[0], q[0]); eq(p[1], q[1])
S(['1.3.3', '1.3.2', '1.2.3', '1.2.4'], 'Paths that cross and ships that do not', '''The positions of two ships are modelled by parametric equations, where the units are km and t hours is the time after noon.
Ship A: x = 1 + 6t, y = 2 + 8t
Ship B: x = 31 - 4t, y = 13t - 3''', [
 ('Show that the paths of the ships cross, but that the ships do not collide.', '''
M1 different times are needed for the paths: 1 + 6t = 31 - 4s and 2 + 8t = 13s - 3
M1 solves 6t + 4s = 30 and 8t - 13s = -5
A1 t = 37/11 and s = 27/11, both positive, so the paths cross
A1 ship A is there 10/11 hours after ship B, so they do not collide'''),
 ('Find the exact least distance between the ships, and the time at which it occurs.', '''
M1 D^2 = (30 - 10t)^2 + (5t - 5)^2 = 125t^2 - 650t + 925
M1 = 125(t - 2.6)^2 + 80
A1 least distance sqrt(80) = 4 sqrt(5) km
A1 at 2.36 pm'''),
 ('''Ship B sets off T hours late instead, where 0 <= T <= 2, but then follows the same path at the same speed. Ship A is not delayed.
Show that the least distance between the ships after ship B sets off is 4 sqrt(5) |1 - (11/10)T| km, and hence find the set of values of T for which the ships come within 2 sqrt(5) km of each other.''', '''
M1 replaces t by t - T for ship B: D^2 = (30 + 4T - 10t)^2 + (5t - 5 - 13T)^2
A1 = 125t^2 - (650 + 210T)t + 185T^2 + 370T + 925
M1 completes the square: 125(t - (65 + 21T)/25)^2 + 185T^2 + 370T + 925 - (1/5)(65 + 21T)^2
A1* what is left is (484/5)T^2 - 176T + 80 = 80(1 - (11/10)T)^2. It is reached at t = (65 + 21T)/25, which is after ship B sets off as t > T for 0 <= T <= 2, cso
M1 |1 - (11/10)T| < 1/2
A1 5/11 < T < 15/11''')],
 'Two parameters are needed where only one letter is given, then the square is completed with a second letter in it and a modulus comes out.', c)


def c():
    for s in (1, -1):
        # y = s(x + 4)
        eq(4 / sqrt(2), sqrt(8)); f = lambda x: (x + 4) ** 2 - 16 * x; eq(f(m(4)), 0); eq(mp.diff(f, 4), 0)
    pts = [(-2, 2), (4, 8), (4, -8), (-2, -2)]; a = sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1] for i in range(4)); assert abs(a) == 120
    # region between the parabola, the two tangents: integrate over y
    eq(2 * quad(lambda y: y * y / 16 - (y - 4), 0, 8), m(64) / 3)
S(['1.3.1', '1.2.2', '1.2.3', '1.8.2'], 'Tangent to a circle and a parabola', SHOW + '''The circle C has equation x^2 + y^2 = 8
The curve P has equation y^2 = 16x
The line l with equation y = mx + c, where m > 0, is a tangent to both C and P.''', [
 ('Show that c = 4/m', '''
M1 (mx + c)^2 = 16x, so m^2 x^2 + (2mc - 16)x + c^2 = 0
M1 equal roots: (2mc - 16)^2 = 4m^2 c^2
A1* -64mc + 256 = 0, so mc = 4 and c = 4/m, cso'''),
 ('Show that c^2 = 8(1 + m^2), and hence find an equation for l.', '''
M1 x^2 + (mx + c)^2 = 8 has equal roots: 4m^2 c^2 = 4(1 + m^2)(c^2 - 8)
A1* m^2 c^2 = c^2 - 8 + m^2 c^2 - 8m^2, so c^2 = 8(1 + m^2), cso
M1 16/m^2 = 8(1 + m^2), so m^4 + m^2 - 2 = 0
A1 (m^2 + 2)(m^2 - 1) = 0, so m = 1 as m > 0
A1 y = x + 4'''),
 ('The other common tangent to C and P is the reflection of l in the x-axis. The four points at which the two lines touch C and P are the vertices of a quadrilateral. Find its area.', '''
M1 l touches C where 2x^2 + 8x + 8 = 0 and touches P where x^2 - 8x + 16 = 0
A1 (-2, 2) and (4, 8), with reflections (-2, -2) and (4, -8)
A1 a trapezium of area (1/2)(4 + 16) x 6 = 60'''),
 ('Find the exact area of the finite region enclosed by P and the two common tangents.', '''
M1 above the x-axis this is the triangle under l from (-4, 0) to (4, 8), less the area under P from x = 0 to x = 4
M1 int_0^4 4x^(1/2) dx = [(8/3)x^(3/2)] from 0 to 4 = 64/3
A1 2(32 - 64/3) = 64/3''')],
 'One line has to satisfy two tangency conditions at once, each of which is a discriminant with two unknowns.', c)
