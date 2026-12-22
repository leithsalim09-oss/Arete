"""Maths mock bank: 1.3.0 Straight lines (22 Dec 2026).
The six real 1.3.0 questions (2018 P1 Q6, 2020 Nov P1 Q7, 2021 Nov P2 Q8, 2023 P1 Q4, 2023 P2 Q7, 2025 P2 Q11) are
twinned in 1.3.1, 1.2.2, 1.7.4, 1.5.1 and 1.2.10, so this topic is spec 3.1 fill (docs/maths-spec-coverage.md):
"understand and use the equation of a straight line, including the forms y - y1 = m(x - x1) and ax + by + c = 0;
gradient conditions for two straight lines to be parallel or perpendicular; be able to use straight line models in a
variety of contexts" (the line through two points, the line parallel or perpendicular to a given line through a given
point, Celsius to Fahrenheit, distance against time). Layouts follow the line parts of 2018 P1 Q6 and 2025 P2 Q11:
- the line through A and B in the form ax + by + c = 0, the perpendicular through a point, a triangle with the axes;
- the perpendicular bisector of AB, where it meets an axis, and an area;
- two lines meeting at P, with the x-axis: the area of the triangle;
- a right angle shown by gradients, then the fourth vertex of a rectangle and its area;
- a straight line model from two data points: the equation, the meaning of the gradient, a prediction, a limitation.
Every answer is exact (Fractions) and checked by substitution."""
import math
from fractions import Fraction as Fr
from core import Q, text_key

T = '1.3.0 Straight lines'
IA, LM, PP, PB = 'Intersections and areas', 'Linear models', 'Parallel and perpendicular lines', 'Perpendicular bisectors'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def pt(p): return '(%s, %s)' % (F_(p[0]), F_(p[1]))


def line_abc(P, m=None, Q2=None):
    """integer a, b, c with ax + by + c = 0, a > 0 (or b > 0 if vertical-free), through P with gradient m (or through Q2)"""
    if Q2 is not None:
        a, b = Fr(Q2[1] - P[1]), Fr(P[0] - Q2[0])
    else:
        a, b = Fr(m), Fr(-1)
    c = -(a * P[0] + b * P[1])
    L = math.lcm(a.denominator, b.denominator, c.denominator)
    a, b, c = int(a * L), int(b * L), int(c * L)
    g = math.gcd(math.gcd(a, b), c) or 1
    a, b, c = a // g, b // g, c // g
    if a < 0 or (a == 0 and b < 0): a, b, c = -a, -b, -c
    return a, b, c


def abc_txt(a, b, c):
    out = ''
    for co, v in ((a, 'x'), (b, 'y')):
        if co == 0: continue
        t = ('' if abs(co) == 1 else str(abs(co))) + v
        out += (('-' if co < 0 else '') + t) if not out else (' - ' if co < 0 else ' + ') + t
    if c: out += (' - ' if c < 0 else ' + ') + str(abs(c))
    return out + ' = 0'


def on(abc, P): return abc[0] * P[0] + abc[1] * P[1] + abc[2] == 0


def meet(l1, l2):
    a1, b1, c1 = l1; a2, b2, c2 = l2
    d = a1 * b2 - a2 * b1
    return (Fr(b1 * c2 - b2 * c1, d), Fr(a2 * c1 - a1 * c2, d))


def tri_area(A, B, C):
    return abs(Fr(A[0] * (B[1] - C[1]) + B[0] * (C[1] - A[1]) + C[0] * (A[1] - B[1]), 2))


def dec(v):
    v = Fr(v)
    if v.denominator == 1: return str(v.numerator)
    d = v.denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    if d == 1: return ('%.6f' % float(v)).rstrip('0').rstrip('.')
    return '%.3g' % float(v)


def mtxt(m):
    return F_(m)


# ---------------------------------------------------------------- AB, perpendicular through a point, triangle with axes
def f_twopt():
    out = []
    for A, B in [((1, 5), (4, -1)), ((-2, 3), (6, 7)), ((3, 8), (-1, -4)), ((-4, -1), (2, 2)), ((2, 9), (5, 3)), ((-3, 6), (3, 2)),
                 ((0, -5), (4, 3)), ((1, 7), (7, -2)), ((-6, 2), (4, 7)), ((5, 1), (-3, 5)), ((2, -3), (6, 9)), ((-1, 4), (5, 0))]:
        l = line_abc(A, Q2=B)
        assert on(l, A) and on(l, B)
        m = Fr(B[1] - A[1], B[0] - A[0])
        # perpendicular through B
        mp = -1 / m
        lp = line_abc(B, m=mp)
        assert on(lp, B) and lp[0] * l[0] + lp[1] * l[1] == 0
        # lp meets x-axis at C (y = 0) and y-axis at D
        if lp[0] == 0 or lp[1] == 0: continue
        C = (Fr(-lp[2], lp[0]), Fr(0)); D = (Fr(0), Fr(-lp[2], lp[1]))
        if C[0] == 0: continue
        ar = tri_area((0, 0), C, D)
        q_ = 'The point A has coordinates %s and the point B has coordinates %s.\nThe line l1 passes through A and B.' % (pt(A), pt(B))
        parts = [('Find an equation for l1, giving your answer in the form ax + by + c = 0, where a, b and c are integers.',
                  [['M1', 'gradient = (%d - %d)/(%d - %d) = %s' % (B[1], A[1], B[0], A[0], mtxt(m))], ['M1', 'y - %d = %s(x - %d) or equivalent' % (A[1], mtxt(m), A[0])], ['A1', abc_txt(*l)]]),
                 ('The line l2 is perpendicular to l1 and passes through B.\nFind an equation for l2', [['M1', 'gradient %s' % mtxt(mp)], ['A1', abc_txt(*lp) + ' or equivalent']]),
                 ('The line l2 meets the x-axis at C and the y-axis at D.\nFind the area of triangle OCD, where O is the origin.', [['M1', 'C = %s and D = %s' % (pt(C), pt(D))], ['A1', F_(ar)]])]
        out.append(item(PP, 1600, q_, parts=parts, source='Spec 3.1 (the line through two points, a perpendicular line through a point; layout of 2018 P1 Q6)', tpl='mks_sl_twopt',
                        expl='Gradient of l1 is %s, so l1: %s. l2 has gradient %s through B: %s. It meets the axes at %s and %s, so the area is ½ × %s × %s = %s.' % (
                            mtxt(m), abc_txt(*l), mtxt(mp), abc_txt(*lp), pt(C), pt(D), F_(abs(C[0])), F_(abs(D[1])), F_(ar))))
    return out


# ---------------------------------------------------------------- perpendicular bisector
def f_bisect():
    out = []
    for A, B in [((2, 1), (8, 5)), ((-3, 4), (5, 0)), ((1, -2), (7, 6)), ((-4, -3), (2, 5)), ((0, 6), (6, 2)), ((-2, 7), (4, 1)),
                 ((3, -1), (9, 3)), ((-5, 2), (1, -6)), ((-1, 8), (5, 4)), ((4, 3), (10, -1))]:
        M = (Fr(A[0] + B[0], 2), Fr(A[1] + B[1], 2))
        m = Fr(B[1] - A[1], B[0] - A[0])
        lp = line_abc(M, m=-1 / m)
        assert on(lp, M)
        # equidistant check
        if lp[0] == 0: continue
        C = (Fr(-lp[2], lp[0]), Fr(0))
        d2 = lambda P, Q_: (P[0] - Q_[0]) ** 2 + (P[1] - Q_[1]) ** 2
        assert d2(C, A) == d2(C, B)
        ar = tri_area(A, B, C)
        if ar == 0: continue
        q_ = 'The points A and B have coordinates %s and %s respectively.' % (pt(A), pt(B))
        parts = [('Find an equation of the perpendicular bisector of AB, giving your answer in the form ax + by + c = 0, where a, b and c are integers.',
                  [['B1', 'midpoint %s' % pt(M)], ['M1', 'perpendicular gradient %s' % mtxt(-1 / m)], ['A1', abc_txt(*lp)]]),
                 ('The perpendicular bisector of AB meets the x-axis at the point C.\nFind the area of triangle ABC.', [['B1', 'C = %s' % pt(C)], ['M1', 'a correct method for the area, e.g. ½ × AB × CM'], ['A1', F_(ar)]])]
        out.append(item(PB, 1620, q_, parts=parts, source='Spec 3.1 (a perpendicular line through a given point; layout of 2018 P1 Q6)', tpl='mks_sl_bisect',
                        expl='The midpoint of AB is %s and AB has gradient %s, so the bisector has gradient %s: %s. It meets y = 0 at C%s. Area ABC = %s (C is equidistant from A and B, so CM is the height).' % (
                            pt(M), mtxt(m), mtxt(-1 / m), abc_txt(*lp), pt(C), F_(ar))))
    return out


# ---------------------------------------------------------------- two lines with the x-axis
def f_two_lines():
    out = []
    for l1, l2 in [((2, -1, 4), (1, 1, -10)), ((1, -2, 6), (3, 1, -24)), ((3, -1, 3), (1, 2, -20)), ((1, -1, 2), (2, 3, -24)),
                   ((4, -1, 8), (1, 1, -13)), ((1, -3, 3), (2, 1, -22)), ((2, -3, 6), (4, 3, -48)), ((3, -2, 6), (1, 1, -18)),
                   ((1, -1, 5), (3, 2, -30)), ((5, -2, 10), (1, 2, -26))]:
        P = meet(l1, l2)
        A = (Fr(-l1[2], l1[0]), Fr(0)); B = (Fr(-l2[2], l2[0]), Fr(0))
        assert on(l1, P) and on(l2, P) and on(l1, A) and on(l2, B)
        ar = tri_area(A, B, P)
        if P[1] <= 0: continue
        def ytxt(l):
            # y = mx + c form
            m = Fr(-l[0], l[1]); c = Fr(-l[2], l[1])
            ms = ('' if m == 1 else ('-' if m == -1 else ('(%s)' % F_(m) if m.denominator != 1 else F_(m)))) + 'x'
            return 'y = %s%s' % (ms, '' if c == 0 else (' + %s' % F_(c) if c > 0 else ' - %s' % F_(-c)))
        q_ = 'The line l1 has equation %s\nThe line l2 has equation %s\nThe lines l1 and l2 intersect at the point P.' % (abc_txt(*l1), abc_txt(*l2))
        parts = [('Use algebra to find the coordinates of P.', [['M1', 'eliminates one variable'], ['A1', 'one correct coordinate'], ['A1', pt(P)]]),
                 ('The line l1 meets the x-axis at A and the line l2 meets the x-axis at B.\nFind the area of triangle APB.', [['B1', 'A = %s and B = %s' % (pt(A), pt(B))], ['M1', '½ × %s × %s' % (F_(abs(B[0] - A[0])), F_(P[1]))], ['A1', F_(ar)]])]
        out.append(item(IA, 1610, q_, parts=parts, source='Spec 3.1 (the equation ax + by + c = 0, intersections; layout of 2018 P1 Q6)', tpl='mks_sl_twolines',
                        expl='Solving simultaneously gives P%s. A%s and B%s are on the x-axis, so the base is %s and the height is %s: area %s.' % (
                            pt(P), pt(A), pt(B), F_(abs(B[0] - A[0])), F_(P[1]), F_(ar))))
    return out


# ---------------------------------------------------------------- right angle and rectangle
def f_rect():
    out = []
    for A, B, C in [((1, 2), (4, 8), (10, 5)), ((-2, 1), (1, 5), (5, 2)), ((0, 3), (2, 7), (6, 5)), ((-3, -2), (1, 0), (-1, 4)), ((2, -1), (5, 3), (1, 6)),
                    ((-1, 5), (3, 7), (5, 3)), ((4, 1), (6, 5), (2, 7)), ((-4, 2), (-1, 6), (3, 3)), ((1, -3), (3, 1), (-1, 3)), ((0, 0), (3, 6), (7, 4))]:
        m1 = Fr(B[1] - A[1], B[0] - A[0]); m2 = Fr(C[1] - B[1], C[0] - B[0])
        assert m1 * m2 == -1
        D = (A[0] + C[0] - B[0], A[1] + C[1] - B[1])
        ab = (A[0] - B[0]) ** 2 + (A[1] - B[1]) ** 2; bc = (C[0] - B[0]) ** 2 + (C[1] - B[1]) ** 2
        area = math.isqrt(ab * bc)
        assert area * area == ab * bc
        q_ = 'The points A, B and C have coordinates %s, %s and %s respectively.' % (pt(A), pt(B), pt(C))
        parts = [('Show that angle ABC = 90°', [['M1', 'gradients of AB and BC: %s and %s' % (mtxt(m1), mtxt(m2))], ['A1', 'product = -1, so AB is perpendicular to BC*']]),
                 ('The point D is such that ABCD is a rectangle.\nFind the coordinates of D.', [['M1', 'uses vec(BA) = vec(CD) or the midpoints of the diagonals'], ['A1', pt(D)]]),
                 ('Find the area of the rectangle ABCD.', [['M1', 'AB = √%d and BC = √%d' % (ab, bc)], ['A1', str(area)]])]
        out.append(item(PP, 1610, q_, parts=parts, source='Spec 3.1 (gradient conditions for perpendicular lines; layout of 2018 P1 Q6)', tpl='mks_sl_rect',
                        expl='m(AB) = %s and m(BC) = %s; their product is -1, so the angle is 90°. D = A + C - B = %s. Area = √%d × √%d = %d.' % (
                            mtxt(m1), mtxt(m2), pt(D), ab, bc, area)))
    return out


# ---------------------------------------------------------------- linear models
def f_model():
    out = []
    data = [
        ('A thermometer is marked in degrees Celsius, C, and degrees Fahrenheit, F. Water freezes at 0 °C, which is 32 °F, and boils at 100 °C, which is 212 °F.', 'C', 'F', (0, 32), (100, 212), 37, 'body temperature', 'F when C = 37', '°F', 'a 1 °C rise is a 9/5 °F rise'),
        ('A taxi company charges a fixed amount plus a fixed rate for each mile. A journey of 4 miles costs £9.60 and a journey of 10 miles costs £18.', 'd', 'C', (4, Fr(48, 5)), (10, 18), 25, 'a 25 mile journey', 'C when d = 25', '£', 'each extra mile costs £1.40'),
        ('A spring hangs vertically. With a mass of 200 g attached its length is 23 cm, and with a mass of 500 g attached its length is 32 cm.', 'm', 'L', (200, 23), (500, 32), 0, 'no mass', 'L when m = 0', 'cm', 'each extra gram stretches the spring by 0.03 cm'),
        ('A phone battery is at 92% charge at 08:00 and at 64% charge at 12:00. The charge, B %, is modelled as a linear function of t, the number of hours after 08:00.', 't', 'B', (0, 92), (4, 64), 0, '', 't when B = 0', 'hours', 'the charge falls by 7% each hour'),
        ('A car travels at a constant speed along a motorway. At 13:00 it is 45 km from a service station, and at 13:30 it is 105 km from the service station. Its distance, s km, is modelled as a linear function of t, the time in hours after 13:00.', 't', 's', (0, 45), (Fr(1, 2), 105), 2, 'at 15:00', 's when t = 2', 'km', 'the speed is 120 km per hour'),
        ('A printing company charges a set-up fee plus a fixed cost per leaflet. 300 leaflets cost £51 and 800 leaflets cost £96.', 'n', 'C', (300, 51), (800, 96), 2000, '2000 leaflets', 'C when n = 2000', '£', 'each extra leaflet costs £0.09'),
        ('The height of a candle, h cm, is modelled as a linear function of the time, t hours, after it is lit. After 2 hours the height is 21 cm and after 5 hours the height is 12 cm.', 't', 'h', (2, 21), (5, 12), 0, '', 't when h = 0', 'hours', 'the candle burns down 3 cm each hour'),
        ('The value of a machine, £V, is modelled as a linear function of its age, t years. When it is 2 years old it is worth £8400 and when it is 6 years old it is worth £5200.', 't', 'V', (2, 8400), (6, 5200), 0, 'when new', 'V when t = 0', '£', 'the machine loses £800 of value each year'),
    ]
    for stem, xv, yv, P1, P2, X, ctxt, ask, unit, gmean in data:
        m = Fr(P2[1] - P1[1]) / Fr(P2[0] - P1[0])
        c = Fr(P1[1]) - m * P1[0]
        assert m * P2[0] + c == P2[1]
        eq = '%s = %s%s%s' % (yv, ('%s' % F_(m) if m.denominator == 1 else ('%.2f' % float(m)).rstrip('0').rstrip('.') if (m * 100).denominator == 1 else F_(m)) if m not in (1, -1) else ('' if m == 1 else '-'), xv,
                              '' if c == 0 else (' + %s' % (F_(c) if c.denominator == 1 else ('%.2f' % float(c)).rstrip('0')) if c > 0 else ' - %s' % F_(-c)))
        if ask.startswith('t when'):
            target = Fr(0)
            ans = (target - c) / m
            ans_t = '%s = %s' % (xv, dec(ans))
            assert m * ans + c == target
            pred = 'Use the model to find the value of %s at which %s = 0' % (xv, yv)
            lim = 'the %s will not fall at a constant rate all the way to 0 (or the model cannot be used beyond this value)' % ('charge' if yv == 'B' else 'height')
        else:
            ans = m * X + c
            ans_t = '%s = %s' % (yv, dec(ans))
            pred = 'Use the model to find the value of %s' % ask.replace(' when ', ' when ')
            lim = {'F': 'the model is exact for all temperatures, as the conversion is linear', 'C': 'prices may change, or long journeys may be priced differently',
                   'L': 'the spring may not stretch linearly for large masses (it could pass its elastic limit)', 's': 'the car will not travel at a constant speed for a long time',
                   'V': 'the value cannot fall below zero, so the model fails for large t'}.get(yv, 'the model may not hold outside the range of the data')
        if yv == 'C' and xv == 'n': lim = 'large orders may get a discount, so the model may not hold far beyond 800 leaflets'
        q_ = stem
        parts = [('Find an equation linking %s and %s.' % (yv, xv), [['M1', 'gradient (%s - %s)/(%s - %s)' % (F_(P2[1]), F_(P1[1]), F_(P2[0]), F_(P1[0]))], ['A1', eq]]),
                 ('Interpret the gradient of your equation in the context of the question.', [['B1', gmean]]),
                 (pred + '.', [['M1', 'substitutes into their equation'], ['A1', ans_t]]),
                 ('Give one limitation of the model.', [['B1', lim]])]
        if yv == 'F':
            parts[3] = ('Find the temperature at which the reading in °C is the same number as the reading in °F.', [['M1', 'sets F = C in their equation'], ['A1', '-40']])
            assert m * -40 + c == -40
        out.append(item(LM, 1600, q_, parts=parts, source='Spec 3.1 (straight line models, e.g. Celsius to Fahrenheit, distance against time; layout of 2025 P2 Q11)', tpl='mks_sl_model',
                        expl='The gradient is %s, so %s. %s.' % (F_(m), eq, ans_t)))
    return out


FAMILIES = [f_twopt, f_bisect, f_two_lines, f_rect, f_model]
TPL_RATE = {'mks_sl_twopt': 1600, 'mks_sl_bisect': 1620, 'mks_sl_twolines': 1610, 'mks_sl_rect': 1610, 'mks_sl_model': 1600}
for _k, _v in TPL_RATE.items(): RATE[_k + ':exam'] = _v


def all_items():
    out = []
    for fam in FAMILIES:
        out.extend(fam())
    return out


def register(B):
    import hashlib
    for it in all_items():
        key = text_key(it)
        if key in B.seen: continue
        B.seen.add(key)
        assert TPL_RATE[it['tpl']] == it.pop('_r')
        it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]
        B.items.append(it)
