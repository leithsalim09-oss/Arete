"""Easy Pure drills for steps Leith missed on 28 Dec 2026: the perpendicular bisector, where two lines meet, total area when nobody says
where the curve crosses, and naming a limitation (docs/mock-bank/drills.md, drillkit.py)."""
from math import gcd
from drillkit import Drills, Fr, fs, poly, P
D = Drills(); RATE, register, K, T = D.RATE, D.register, D.add, D.topic
def at(c, x): return sum(Fr(a) * Fr(x) ** (len(c) - 1 - i) for i, a in enumerate(c))
def area(c, a, b): n = len(c); F = [Fr(v) / (n - i) for i, v in enumerate(c)] + [0]; return at(F, b) - at(F, a)
def abc(a, b, c):
    """abc(3, -2, -19) -> '3x - 2y - 19 = 0', whole numbers with nothing left to cancel"""
    k = 1
    for v in (a, b, c): k = k * Fr(v).denominator // gcd(k, Fr(v).denominator)
    a, b, c = (int(Fr(v) * k) for v in (a, b, c)); g = gcd(gcd(a, b), c) * (-1 if a < 0 else 1); a, b, c = a // g, b // g, c // g
    t = lambda n, v: '' if n == 0 else (' + ' if n > 0 else ' - ') + ('' if abs(n) == 1 and v else str(abs(n))) + v
    return ('' if a == 1 else str(a)) + 'x' + t(b, 'y') + t(c, '') + ' = 0'

T('1.3.0 Straight lines')
TWO = 'The point A has coordinates {0} and the point B has coordinates {1}.\n'
def bis(pairs):
    out = []
    for (a, b), (c, d) in pairs:
        M = (Fr(a + c, 2), Fr(b + d, 2)); m = Fr(d - b, c - a); n = -1 / m
        out.append((P(a, b), P(c, d), P(*M), fs(m), fs(n), abc(n, -1, M[1] - n * M[0])))
    return out
K('Perpendicular bisectors', 'line_bis_start', 1370, TWO + 'The line l is the perpendicular bisector of AB.\nFind the coordinates of the point where l crosses AB, and find the gradient of l.',
  ['B1 l crosses AB at its midpoint, {2}', 'M1 the gradient of AB is {3}', 'A1 the gradient of l is {4}'], 'Bisector means it cuts AB in half, so it goes through the midpoint. Perpendicular means you turn the gradient upside down and change its sign.',
  bis([((1, 2), (5, 4)), ((0, 7), (6, 3)), ((-3, 1), (1, 9)), ((2, -4), (8, 0)), ((4, 5), (6, -1)), ((-2, -3), (4, 6)), ((3, 8), (11, 2)), ((-5, 0), (3, 4)), ((1, -6), (4, 3)), ((-1, 5), (9, -3))]))
K('Perpendicular bisectors', 'line_bisector', 1450, TWO + 'Find an equation of the perpendicular bisector of AB, giving your answer in the form ax + by + c = 0, where a, b and c are integers.',
  ['B1 the midpoint of AB is {2}', 'M1 the gradient of AB is {3}, so the gradient of the bisector is {4}', 'A1 {5}, or any whole number multiple of it'], 'Use the midpoint, not A or B, then turn the gradient upside down and change its sign.',
  bis([((2, 5), (8, 1)), ((1, 3), (5, 11)), ((-4, 2), (2, 6)), ((0, 5), (4, -3)), ((3, -2), (9, 8)), ((-6, 1), (2, 5)), ((5, 7), (7, 1)), ((-1, -5), (7, 1)), ((2, 9), (12, 5)), ((-3, 4), (3, -8)), ((1, 0), (7, 9)), ((-2, 6), (4, 2))]))
def meet(rows):
    out = []
    for x, y, (a, b), (p, q) in rows:
        x, y = Fr(x), Fr(y); c, r = -(a * x + b * y), -(p * x + q * y); assert c.denominator == r.denominator == 1
        l = abs(b * q) // gcd(b, q); u, v = l // abs(b), l // abs(q); s = -1 if b * q > 0 else 1
        k, n = u * a + s * v * p, -(u * c + s * v * r)
        if k < 0: k, n = -k, -n
        how = ('add' if s > 0 else 'subtract') + ' the two equations' if u == v == 1 else 'multiply so that the y terms match, then %s' % ('add' if s > 0 else 'subtract')
        out.append((abc(a, b, c), abc(p, q, r), how, '%sx = %s' % ('' if k == 1 else k, fs(n)), fs(x), P(x, y)))
    return out
K('Intersections and areas', 'line_meet', 1330, 'The line l1 has equation {0}\nThe line l2 has equation {1}\nThe lines l1 and l2 intersect at the point P.\nFind the coordinates of P.',
  ['M1 {2}: {3}', 'A1 x = {4}', 'A1 P is {5}'], 'P is on both lines, so solve them as simultaneous equations. Get rid of one letter first: setting one line equal to the other leaves both letters in.',
  meet([(3, 4, (2, -3), (4, 3)), (5, 1, (1, 2), (3, -2)), (-2, 3, (3, 1), (5, -1)), (4, -1, (1, 4), (3, 4)), (6, 2, (2, 5), (1, -5)), (1, 7, (4, 1), (1, 1)), (2, Fr(5, 2), (3, 2), (5, -2)), (-3, -2, (2, 3), (1, -1)), (5, Fr(4, 3), (2, -3), (1, 3)), (7, 3, (1, -2), (3, 4)), (-1, 5, (5, 2), (3, 1)), (Fr(1, 2), 6, (4, 1), (2, 3))]))

T('1.8.2 Definite integrals and areas')
def cross(rows):
    out = []
    for c, rs, a, b in rows:
        assert all(at(c, r) == 0 for r in rs); inside = [r for r in rs if a < r < b]
        out.append((poly(*c), a, b, ' and '.join('x = ' + fs(r) for r in rs), 'only x = %s is between %s and %s' % (fs(inside[0]), a, b) if inside else 'none of them is between %s and %s, so one integral is enough' % (a, b)))
    return out
K('Area under a curve', 'def_cross', 1190, 'The curve C has equation y = {0}\nThe area between C and the x-axis from x = {1} to x = {2} is needed.\nFind the x-coordinates of all the points where C crosses the x-axis, and state which of them, if any, is between {1} and {2}',
  ['B1 y = 0 gives {3}', 'B1 {4}'], 'Do this before you integrate any area. If a crossing point is between the limits, split the area there.',
  cross([((1, -4, 0), (0, 4), 1, 6), ((1, 0, -9), (-3, 3), 0, 5), ((3, 0, -12), (-2, 2), 1, 4), ((1, -7, 10), (2, 5), 0, 3), ((1, -7, 0), (0, 7), 1, 5), ((1, 0, -25), (-5, 5), 2, 6), ((2, -6, 0), (0, 3), 2, 5), ((1, -5, 4), (1, 4), 5, 7), ((-1, 6, 0), (0, 6), 3, 8), ((1, 1, -6), (-3, 2), 0, 4), ((4, 0, -4), (-1, 1), 2, 3), ((-1, 0, 16), (-4, 4), 1, 6)]))
def total(rows):
    out = []
    for c, a, r, b in rows:
        I, J = area(c, a, r), area(c, r, b); assert at(c, r) == 0 and I * J < 0, c
        out.append((poly(*c), a, b, r, fs(I), fs(J), fs(abs(I) + abs(J))))
    return out
K('Area under a curve', 'def_total', 1455, 'Find the exact total area of the finite regions bounded by the curve with equation y = {0}, the x-axis and the lines x = {1} and x = {2}',
  ['B1 the curve crosses the x-axis at x = {3}', 'M1 the integrals from {1} to {3} and from {3} to {2} are {4} and {5}', 'A1 {6}'], 'Find where it crosses the x-axis first and split the area there. A part under the axis gives a negative integral, so add the sizes.',
  total([((1, -4, 0), 1, 4, 6), ((1, 0, -4), 0, 2, 3), ((3, 0, -27), 1, 3, 4), ((1, -6, 0), 3, 6, 9), ((-1, 0, 9), 0, 3, 6), ((2, -4, 0), 1, 2, 4), ((1, -5, 4), 2, 4, 5), ((-3, 12, 0), 2, 4, 5), ((1, 1, -6), 0, 2, 3), ((6, 0, -6), 0, 1, 2)]))

T('1.2.10 Functions in modelling')
LIM = '{0} is modelled by\n{1}\nState one limitation of this model.'
NAME = 'Name something real that the model ignores, in words about this situation. “It might not be accurate” earns nothing.'
K('Linear models', 'model_limit', 1210, LIM, ['B1 one real thing about this situation, for example: {2}'], NAME, [
  ('The cost, £C, of printing n leaflets', 'C = 0.08n + 30', 'the cost for each leaflet may fall for a large order, which the model ignores'),
  ('The height, h cm, of a candle t hours after it is lit', 'h = 24 - 3t', 'h is negative when t > 8, which is impossible, or the candle may not burn at a steady rate'),
  ('The population, P, of a village t years after 2020', 'P = 40t + 1200', 'the population may not grow by the same number every year, as people are born, die and move'),
  ('The charge, B%, left in a phone battery after t hours of use', 'B = 100 - 8t', 'B is negative when t > 12.5, which is impossible, or the charge falls faster when the phone is used more'),
  ('The cost, £C, of a taxi journey of d miles', 'C = 2.4d + 3', 'it ignores the extra cost of waiting in traffic'),
  ('The height, h cm, of a plant t weeks after it is planted', 'h = 1.5t + 10', 'the plant will not keep growing for ever at the same rate'),
  ('The volume, V litres, of water in a leaking tank after t minutes', 'V = 500 - 20t', 'V is negative when t > 25, which is impossible, or the water may leak more slowly as the level falls'),
  ('The value, £V, of a car t years after it is bought', 'V = 15000 - 1500t', 'V is negative when t > 10, which is impossible, or a car loses more of its value in the first years'),
  ('The temperature, T °C, of a cup of tea t minutes after it is made', 'T = 85 - 2t', 'the tea cools more slowly as it gets near room temperature, and it cannot go below it')])
K('Modelling with quadratics', 'model_limit_quad', 1220, LIM, ['B1 one real thing about this situation, for example: {2}'], NAME, [
  ('The height, h metres, of a ball t seconds after it is thrown', 'h = 1.5 + 12t - 5t^2', 'it ignores air resistance, or it ignores the size and spin of the ball'),
  ('The height, H metres, of water at a horizontal distance x metres from a hose', 'H = 1 + 0.8x - 0.2x^2', 'it ignores the wind, which could blow the water off course'),
  ('The height, h metres, of a stone t seconds after it is dropped from a cliff', 'h = 45 - 5t^2', 'h is negative when t > 3, which is impossible, or it ignores air resistance'),
  ('The daily profit, £P, of a cafe that charges £x for a sandwich', 'P = 400x - 50x^2', 'it ignores other things that change profit, such as the weather or the prices at other cafes'),
  ('The height, h metres, of an arrow at a horizontal distance x metres from the archer', 'h = 1.6 + 0.4x - 0.01x^2', 'it ignores the effect of the wind and of air resistance on the arrow'),
  ('The distance, d metres, a car needs to stop from a speed of v miles per hour', 'd = 0.015v^2', 'it ignores the state of the road, such as ice or rain, or how quickly the driver reacts'),
  ('The height, h metres, of a basketball t seconds after it leaves a player', 'h = 2 + 9t - 5t^2', 'it treats the ball as a single point, so its size is ignored, or it ignores air resistance'),
  ('The number of visitors, N, to a park t hours after it opens at 9 am', 'N = 240t - 20t^2', 'N is negative when t > 12, which is impossible, or it ignores the weather')])
