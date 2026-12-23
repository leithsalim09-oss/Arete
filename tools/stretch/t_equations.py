"""Stretch set: Differential equations (1.7.5, 1.8.0 and 1.8.6). Not on the February mock, but they are in the real exam."""
from lib import *

T = Topic('equations', 'Differential equations', on_mock=False)
S = T.S
pi, sqrt, ln, e, m = mp.pi, mp.sqrt, mp.log, mp.e, mp.mpf


def rk(f, y, t0, t1, n=200):
    """Runge-Kutta: solves dy/dt = f(t, y) numerically, as the second solve."""
    h = m(t1 - t0) / n; t = m(t0); y = m(y)
    for _ in range(n):
        a = f(t, y); b = f(t + h / 2, y + h * a / 2); c = f(t + h / 2, y + h * b / 2); d = f(t + h, y + h * c)
        y += h * (a + 2 * b + 2 * c + d) / 6; t += h
    return y


def c():
    # dh/dt = -c h^(-3/2) with H = 1, T = 1, so c = 2/5
    f = lambda t, h: -m(2) / 5 * h ** m(-1.5)
    eq(rk(f, 1, 0, m(1) / 2), m(.5) ** m(.4), 1e-8)
    t = 1 - m(2) ** (-m(5) / 6); eq(rk(f, 1, 0, t) ** 3, m(1) / 2, 1e-8); assert mp.nstr(t * 100, 3) == '43.9'
S(['1.8.6', '1.7.5', '1.7.3', '1.2.10'], 'Emptying a cone', '''A container is a hollow cone with its vertex at the bottom. Water runs out through a small hole at the vertex.
At time t seconds the depth of the water is h cm, and the surface of the water is a circle whose radius is proportional to h.
The volume of water decreases at a rate that is proportional to sqrt(h).
Initially the container is full, with h = H, and it is empty when t = T.''', [
 ('Show that h^(3/2) dh/dt = -c, where c is a positive constant.', '''
M1 V = ah^3 for some constant a > 0, so dV/dt = 3ah^2 dh/dt
M1 dV/dt = -b sqrt(h), where b > 0 is constant
A1* 3ah^2 dh/dt = -bh^(1/2), so h^(3/2) dh/dt = -b/(3a) = -c, cso'''),
 ('Hence show that h = H(1 - t/T)^(2/5)', '''
M1 separates and integrates: (2/5)h^(5/2) = -ct + k
A1 k = (2/5)H^(5/2), using h = H at t = 0
M1 h = 0 at t = T gives cT = (2/5)H^(5/2)
A1* h^(5/2) = H^(5/2) (1 - t/T), so h = H(1 - t/T)^(2/5), cso'''),
 ('Find the percentage of the time T that has passed when half the water has run out.', '''
M1 the volume is proportional to h^3, so (h/H)^3 = 1/2
M1 (1 - t/T)^(6/5) = 1/2, so t/T = 1 - 2^(-5/6)
A1 awrt 43.9%'''),
 ('''A different container is to be used as a clock. The surface of the water is a circle of radius r cm when the depth is h cm, and water runs out through a hole at the bottom at a rate that is proportional to sqrt(h), as before.
Find how r must depend on h if the depth is to decrease at a constant rate.''', '''
M1 dV/dh = pi r^2, so pi r^2 dh/dt = -b sqrt(h)
M1 dh/dt is constant, so r^2 is proportional to h^(1/2)
A1 r is proportional to h^(1/4)''')],
 'No numbers are given for the cone, and the last part runs the differential equation backwards to design a shape.', c)


def c():
    for C in (m(1), m(-2)):
        y = lambda x: abs(C) ** m('.5') * x ** m(1.5)
        x = m('1.7'); eq(x - y(x) / mp.diff(y, x), x / 3)
    eq(rk(lambda x, y: -2 * x / (3 * y), 1, 1, m(1.4)), sqrt((5 - 2 * m(1.4) ** 2) / 3), 1e-8)
    r = [x for x in roots(lambda x: 2 * x * x + 3 * x ** 3 - 5, 0, 3, 300)]; assert len(r) == 1; eq(r[0], 1)
S(['1.8.6', '1.7.5', '1.7.4', '1.3.0'], 'Two families of curves', SHOW + '''A curve lies in the region x > 0, y > 0. The tangent to the curve at the point P(x, y) meets the x-axis at the point T, and O is the origin.''', [
 ('Show that T has x-coordinate x - y/(dy/dx)', '''
M1 the gradient of the tangent is y/(x - x_T), and it equals dy/dx
A1* x - x_T = y/(dy/dx), so x_T = x - y/(dy/dx)'''),
 ('Given that OT is always one third of the x-coordinate of P, show that y^2 = Cx^3, where C is a positive constant.', '''
M1 x - y/(dy/dx) = x/3, so dy/dx = (3y)/(2x)
M1 separates: int (1/y) dy = int 3/(2x) dx
A1 ln y = (3/2) ln x + k
A1* 2 ln y = 3 ln x + 2k, so y^2 = e^(2k) x^3 = Cx^3, cso'''),
 ('A second family of curves is such that, wherever a curve from the second family meets a curve from the first family, the two curves cross at right angles. Find an equation for the second family of curves.', '''
M1 the gradients multiply to give -1, so dy/dx = -(2x)/(3y)
M1 int 3y dy = int (-2x) dx
A1 (3/2)y^2 = -x^2 + k, so 2x^2 + 3y^2 = A, where A is a positive constant'''),
 ('Find the equation of the curve from each family that passes through (1, 1), and show that these two curves do not meet again for x > 0, y > 0', '''
B1 y^2 = x^3 and 2x^2 + 3y^2 = 5
M1 2x^2 + 3x^3 = 5, so (x - 1)(3x^2 + 5x + 5) = 0
A1 3x^2 + 5x + 5 has discriminant 25 - 60 < 0, so x = 1 is the only solution and the curves meet only at (1, 1)''')],
 'The differential equation comes from a geometric property, and the second one from the first.', c)


def c():
    f = lambda t, P: (P * (10 - P) - 16) / 10
    s = lambda t: (8 * mp.exp(m(3) * t / 5) + 4) / (mp.exp(m(3) * t / 5) + 2)
    for t in (m(1), m(4)): eq(rk(f, 4, 0, t), s(t), 1e-8)
    T0 = m(5) / 3 * ln(m(7) / 4); assert abs(rk(f, 1, 0, T0)) < 1e-8; assert mp.nstr(T0, 3) == '0.933'
    for H, p0 in ((26, 9), (30, 6), (60, 12)): assert rk(lambda t, P: (P * (10 - P) - H) / 10, p0, 0, m(10 * p0) / (H - 25) * m('.2'), 400) < p0 - m('.2') * p0 + 1e-9
S(['1.8.6', '1.2.9', '1.2.2', '1.2.10'], 'Fishing a lake', SHOW + '''The number of fish in a lake, P thousand, t years after fishing begins is modelled by
dP/dt = (1/10)(P(10 - P) - H)
where the constant H measures how heavily the lake is fished.''', [
 ('Given that H = 16, show that dP/dt = (1/10)(P - 2)(8 - P), and find the values of P for which the number of fish would stay constant.', '''
M1 10P - P^2 - 16 = -(P^2 - 10P + 16)
A1* = -(P - 2)(P - 8) = (P - 2)(8 - P), which gives the result
B1 P = 2 and P = 8'''),
 ('Given that H = 16 and that P = 4 when t = 0, show that P = (8e^(0.6t) + 4)/(e^(0.6t) + 2)', '''
B1 1/((P - 2)(8 - P)) = (1/6)(1/(P - 2) + 1/(8 - P))
M1 (1/6)(ln(P - 2) - ln(8 - P)) = t/10 + k, where t = 0 and P = 4 give k = (1/6) ln(1/2)
M1 (P - 2)/(8 - P) = (1/2)e^(0.6t)
A1* 2P - 4 = 8e^(0.6t) - Pe^(0.6t), so P = (8e^(0.6t) + 4)/(e^(0.6t) + 2), cso'''),
 ('Given instead that H = 16 and that P = 1 when t = 0, find how long it takes for the lake to have no fish left, giving your answer to the nearest month.', '''
M1 P < 2, so the integral uses ln(2 - P): (2 - P)/(8 - P) = (1/7)e^(0.6t)
M1 P = 0 gives e^(0.6t) = 7/4
A1 t = (5/3) ln(7/4) = 0.933 years, so 11 months'''),
 ('''Find the greatest value of H for which a constant number of fish is possible.
Prove that, if H is greater than this and there are P_0 thousand fish at the start, there will be no fish left after at most (10P_0)/(H - 25) years.''', '''
M1 dP/dt = (1/10)(25 - H - (P - 5)^2)
A1 this can be zero only if H <= 25, so the greatest value is H = 25
M1 if H > 25 then, since (P - 5)^2 >= 0, dP/dt <= -(H - 25)/10 for every P
A1 so after t years P is at most P_0 - (H - 25)t/10, which reaches 0 when t = (10P_0)/(H - 25), so there are no fish left by then''')],
 'The same equation gives survival or extinction depending on the start, and the modulus in the logs changes with it. The last part bounds the time without solving the equation.', c)


def c():
    R, k = m(20), ln(2) / 10; cool = lambda T0, t: rk(lambda t, y: -k * (y - R), T0, 0, t)
    first = cool(m('.9') * 90 + m('.1') * 5, 10); after = m('.9') * cool(90, 10) + m('.1') * 5
    eq(first, 50.75, 1e-8); eq(after, 50, 1e-8)
S(['1.8.6', '1.7.5', '1.6.1', '1.1.0'], 'When should the milk go in?', '''A cup of coffee is in a room whose temperature is R °C. The temperature of the coffee, y °C, decreases at a rate that is proportional to the difference between y and R.
Time t is measured in minutes.''', [
 ('Form a differential equation for y, and show that y = R + (A - R)e^(-kt), where A is the temperature of the coffee when t = 0 and k is a positive constant.', '''
B1 dy/dt = -k(y - R), with k > 0
M1 int 1/(y - R) dy = int (-k) dt
A1 ln(y - R) = -kt + c, since y > R
A1* t = 0 and y = A give c = ln(A - R), so y = R + (A - R)e^(-kt), cso'''),
 ('''When milk at M °C is added, the temperature of the mixture is 0.9 x (temperature of the coffee) + 0.1M
Two people each have a cup of coffee at 90 °C in a room at 20 °C, and each has milk at 5 °C. Black coffee would cool from 90 °C to 55 °C in 10 minutes. The value of k is the same with or without milk.
Anna adds milk at once and then waits 10 minutes. Bob waits 10 minutes and then adds milk. Find the final temperature of each drink.''', '''
B1 55 = 20 + 70e^(-10k), so e^(-10k) = 1/2
M1 Anna: the mixture starts at 0.9(90) + 0.1(5) = 81.5, so it finishes at 20 + 61.5(1/2)
A1 50.75 °C
B1 Bob: 0.9(55) + 0.1(5) = 50 °C'''),
 ('Prove that, whatever the starting temperature of the coffee, the value of k and the waiting time, adding the milk at once gives the hotter drink whenever the milk is colder than the room.', '''
M1 with E = e^(-kt), adding milk at once gives R + (0.9A + 0.1M - R)E
M1 adding it afterwards gives 0.9(R + (A - R)E) + 0.1M
A1 the difference is 0.1R - 0.1M - 0.1RE + 0.1ME = 0.1(R - M)(1 - E)
A1 M < R and 0 < E < 1, so this is positive, which proves the result''')],
 'The final proof removes every number, and the algebra has to collapse to a product whose sign is clear.', c)


def c():
    eq(quad(lambda t: 3 * t * t + 4 * t, 1, m('2.3')), m('2.3') ** 3 + 2 * m('2.3') ** 2 - 3)
    f = lambda x: mp.exp(x * x); eq(f(m('.8')), 1 + quad(lambda t: 2 * t * f(t), 0, m('.8')))
    g = lambda x: 5 * x * x; x = m('1.9'); eq(quad(g, 0, x), x * g(x) / 3); eq(g(2), 20)
S(['1.8.0', '1.8.6', '1.2.5', '1.8.2'], 'The unknown function is inside the integral', SHOW, [
 ('''The function f is such that, for all x > 0,
int_a^x f(t) dt = x^3 + 2x^2 - 3
where a is a positive constant. Find f(x) and the value of a.''', '''
M1 differentiates both sides with respect to x, using the fundamental theorem of calculus
A1 f(x) = 3x^2 + 4x
M1 when x = a, the integral is zero: a^3 + 2a^2 - 3 = 0, so (a - 1)(a^2 + 3a + 3) = 0
A1 a = 1 only, since a^2 + 3a + 3 has discriminant 9 - 12 < 0'''),
 ('''The function g is such that g(x) > 0 and, for all x >= 0,
g(x) = 1 + int_0^x 2t g(t) dt
Find g(x).''', '''
M1 differentiates: g'(x) = 2x g(x)
B1 x = 0 gives g(0) = 1
M1 int (1/g) dg = int 2x dx, so ln g = x^2 + c
A1 c = 0, so g(x) = e^(x^2)'''),
 ('''A curve y = h(x), where h(x) > 0 for x > 0, passes through the point (2, 20). For every value of X > 0, the area under the curve between x = 0 and x = X is exactly one third of the area of the rectangle with opposite corners (0, 0) and (X, h(X)).
Find h(x).''', '''
M1 int_0^X h(x) dx = (1/3)X h(X)
M1 differentiates with respect to X, using the product rule: h(X) = (1/3)h(X) + (1/3)X h'(X)
A1 X h'(X) = 2h(X)
M1 separates: ln h = 2 ln X + c, so h = CX^2
A1 20 = 4C, so h(x) = 5x^2''')],
 'Differentiating an integral with respect to its limit is on the specification but is almost never tested directly.', c)
