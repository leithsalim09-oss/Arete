"""Maths mock bank: 1.3.0 Straight lines, eight more exam-style kinds (28 Dec 2026, docs/mock-bank/1.3.0.md).
No real 9MA0 question sits mainly on straight lines, so each kind is spec 3.1 asked the way 9MA0 asks things: 6 to 8 marks,
two or three parts, every part using the one before. All stay at B, the top grade of this topic (docs/topic-grades.md).
- parallel, perpendicular or neither, with full reasons;
- a point on a line at a given distance from another point, so two answers from a quadratic;
- the shortest distance from a point to a line, through the foot of the perpendicular;
- an unknown constant from a perpendicular condition, then the line and an area;
- an unknown constant from the area of the triangle with the axes;
- a quadrilateral shown to be a trapezium, then its area;
- two linear models compared: when they agree, and which to choose;
- a linear model from two readings, tested against a third.
Every answer is exact (Fractions) and found a second way before the question is kept."""
import math
from fractions import Fraction as Fr
from core import half_up, text_key
from t_mock130 import F_, IA, LM, PB, PP, abc_txt, item as _item, line_abc, meet, on, pt, tri_area
from t_drill1 import point_line, surd, y_line

FAMILIES, TPL_RATE = [], {'sl2_decide': 1590, 'sl2_distance': 1670, 'sl2_shortest': 1650, 'sl2_perp_k': 1640, 'sl2_area_k': 1620, 'sl2_trapezium': 1660, 'sl2_compare': 1610, 'sl2_third': 1630}
RATE = {k + ':exam': v for k, v in TPL_RATE.items()}


def fam(f): FAMILIES.append(f); return f
def item(tpl, sub, q, parts, expl, src): return _item(sub, TPL_RATE[tpl], q, parts=parts, expl=expl, source='Spec 3.1 (%s)' % src, tpl=tpl)
def grad(A, B): return Fr(B[1] - A[1], B[0] - A[0])
def d2(A, B): return (Fr(A[0]) - B[0]) ** 2 + (Fr(A[1]) - B[1]) ** 2
def root(v):
    """the exact square root of a fraction, as text"""
    v = Fr(v); n, d = v.numerator * v.denominator, v.denominator
    s = surd(n)
    if d == 1: return s
    k = int(s.split('√')[0] or 1) if '√' in s else int(s); g = math.gcd(k, d); k, d2_ = k // g, d // g
    r = '√' + s.split('√')[1] if '√' in s else ''
    top = (str(k) if k != 1 or not r else '') + r
    assert abs(k * math.sqrt(int(r[1:]) if r else 1) / d2_ - math.sqrt(v)) < 1e-9
    return top if d2_ == 1 else '(%s)/%d' % (top, d2_) if r else '%s/%d' % (top, d2_)


@fam
def decide():
    out = []
    for l1, A, B in [((3, -4, 10), (5, -1), (-1, 7)), ((2, -3, 3), (-3, 1), (6, 7)), ((5, 2, -8), (1, 3), (6, 6)), ((4, 5, -20), (2, 6), (7, 2)),
                     ((1, -3, 12), (4, 2), (2, 8)), ((2, 5, 15), (-4, 3), (1, 5)), ((6, -4, 7), (-2, -5), (4, 4)), ((3, 7, -21), (1, -2), (4, 5))]:
        m1, m2 = Fr(-l1[0], l1[1]), grad(A, B); w = 'parallel' if m1 == m2 else 'perpendicular' if m1 * m2 == -1 else 'neither'
        u, v = (l1[1], -l1[0]), (B[0] - A[0], B[1] - A[1])  # directions: cross product 0 or dot product 0
        assert w == ('parallel' if u[0] * v[1] == u[1] * v[0] else 'perpendicular' if u[0] * v[0] + u[1] * v[1] == 0 else 'neither')
        why = {'parallel': 'the gradients are equal, so l1 and l2 are parallel', 'perpendicular': '%s x %s = -1, so l1 and l2 are perpendicular' % (br(m1), br(m2)),
               'neither': 'the gradients are not equal and %s x %s = %s, not -1, so l1 and l2 are neither parallel nor perpendicular' % (br(m1), br(m2), F_(m1 * m2))}[w]
        if w == 'parallel': assert not on(l1, A)
        P = (Fr(-l1[2], l1[0]), 0); l3 = line_abc(P, m=m2)
        parts = [('Determine, giving full reasons for your answer, whether l1 and l2 are parallel, perpendicular or neither.',
                  [['B1', 'the gradient of l1 is %s' % F_(m1)], ['M1', 'the gradient of l2 is (%d - %s)/(%s - %s)' % (B[1], br(A[1]), F_(B[0]), br(A[0]))], ['A1', 'the gradient of l2 is %s' % F_(m2)], ['A1ft', why]]),
                 ('Find an equation for l2, giving your answer in the form ax + by + c = 0, where a, b and c are integers.', [['M1', point_line(m2, A)], ['A1', abc_txt(*line_abc(A, Q2=B))]])]
        out.append(item('sl2_decide', PP, 'The line l1 has equation %s\nThe line l2 passes through the points %s and %s.' % (abc_txt(*l1), pt(A), pt(B)), parts,
                        'l1 has gradient %s and l2 has gradient %s: %s.' % (F_(m1), F_(m2), w), 'parallel, perpendicular, neither'))
    return out


def br(v): s = F_(v); return '(%s)' % s if s[0] == '-' or '/' in s else s


@fam
def distance():
    out = []
    # P(p, mp + c) is on l with AP^2 = D
    for m, c, A, p in [(2, 1, (3, 2), 2), (1, -3, (2, 4), 6), (-1, 7, (1, 1), 4), (3, -2, (4, 0), 2), (2, -5, (-1, 3), 4), (-2, 6, (5, 1), 2), (1, 4, (3, 2), -1), (3, 1, (2, -3), 0), (-2, 9, (0, -1), 2)]:
        D = d2(A, (p, m * p + c)); a, b, k = 1 + m * m, -2 * A[0] + 2 * m * (c - A[1]), A[0] ** 2 + (c - A[1]) ** 2 - D
        other = Fr(-b, a) - p; assert a * other * other + b * other + k == 0 and other != p
        ps = [(p, m * p + c), (other, m * other + c)]; assert all(d2(A, q) == D for q in ps) and not on(line_abc((0, c), m=m), A)
        g = math.gcd(math.gcd(a, int(b)), int(k)); eq = '%sx^2%s%s = 0' % ('' if a == g else a // g, tm(b // g, 'x'), tm(k // g, ''))
        D = int(D); s = surd(D)
        parts = [('Show that the x coordinate of P satisfies the equation\n%s' % eq,
                  [['M1', 'P is (x, %s), so AP^2 = (x %s)^2 + (%s)^2' % (y_line(m, c)[4:], sg(-A[0]), y_line(m, c - A[1])[4:])] if A[0] else ['M1', 'P is (x, %s), so AP^2 = x^2 + (%s)^2' % (y_line(m, c)[4:], y_line(m, c - A[1])[4:])],
                   ['M1', 'sets AP^2 = %d and multiplies out: %dx^2%s%s = %d' % (D, a, tm(b, 'x'), tm(k + D, ''), D)], ['A1*', '%s, cso' % eq]]),
                 ('Hence find the coordinates of the two possible positions of P.', [['M1', 'solves the quadratic to get x = %s and x = %s' % (F_(p), F_(other))], ['A1', 'one correct point, %s or %s' % (pt(ps[0]), pt(ps[1]))], ['A1', '%s and %s' % (pt(ps[0]), pt(ps[1]))]])]
        out.append(item('sl2_distance', IA, 'The line l has equation %s\nThe point A has coordinates %s.\nThe point P lies on l such that the length of AP is %s' % (y_line(m, c), pt(A), s), parts,
                        'Write P in terms of x only, using the line. Then Pythagoras gives a quadratic, and both roots count.', 'a point on a line'))
    return out


def tm(c, b):
    c = int(c)
    return '' if c == 0 else (' - ' if c < 0 else ' + ') + ('' if abs(c) == 1 and b else str(abs(c))) + b
def sg(v): return '- %s' % F_(-v) if v < 0 else '+ %s' % F_(v)


@fam
def shortest():
    out = []
    for l1, P in [((1, 2, -10), (7, 9)), ((3, -1, 4), (5, -1)), ((2, -1, 3), (6, 5)), ((1, 3, -5), (6, 13)), ((3, 2, -12), (8, 7)), ((1, -2, 6), (5, -2)), ((2, 3, 6), (4, 4)), ((4, 1, -9), (9, 7))]:
        m = Fr(-l1[0], l1[1]); mp = -1 / m; l2 = line_abc(P, m=mp); Qp = meet(l1, l2); n = d2(P, Qp)
        assert on(l1, Qp) and on(l2, Qp) and n == Fr((l1[0] * P[0] + l1[1] * P[1] + l1[2]) ** 2, l1[0] ** 2 + l1[1] ** 2)  # the distance formula, which is not needed for 9MA0
        assert all(q.denominator == 1 for q in Qp)
        parts = [('Find an equation for l2, giving your answer in the form ax + by + c = 0, where a, b and c are integers.', [['B1', 'the gradient of l2 is %s' % F_(mp)], ['M1', point_line(mp, P)], ['A1', abc_txt(*l2)]]),
                 ('The lines l1 and l2 intersect at the point Q.\nFind the coordinates of Q.', [['M1', 'solves %s and %s simultaneously' % (abc_txt(*l1), abc_txt(*l2))], ['A1', pt(Qp)]]),
                 ('Hence find the exact shortest distance from P to l1', [['M1', 'PQ^2 = %s^2 + %s^2' % (br(Qp[0] - P[0]), br(Qp[1] - P[1]))], ['A1', root(n)]])]
        out.append(item('sl2_shortest', PP, 'The line l1 has equation %s\nThe point P has coordinates %s.\nThe line l2 passes through P and is perpendicular to l1' % (abc_txt(*l1), pt(P)), parts,
                        'The shortest way from a point to a line meets it at a right angle, so it is the length PQ.', 'shortest distance to a line'))
    return out


@fam
def perp_k():
    out = []
    # A, B(k, yB), C with AB perpendicular to BC... the angle at A is 90 degrees, C has an unknown y coordinate k
    for A, B, cx in [((1, 2), (5, 4), -1), ((-2, 3), (4, 0), 1), ((3, -1), (6, 5), 7), ((0, 4), (3, -2), 6), ((2, 5), (-2, 3), 4), ((-1, -2), (3, 1), -7), ((4, 1), (8, -5), 10), ((-3, 2), (1, 10), 1)]:
        m = grad(A, B); mp = -1 / m; k = A[1] + mp * (cx - A[0]); assert k.denominator == 1; k = int(k); C = (cx, k)
        assert d2(A, B) + d2(A, C) == d2(B, C); ar = tri_area(A, B, C); assert ar * ar * 4 == d2(A, B) * d2(A, C)
        parts = [('Show that k = %d' % k, [['M1', 'the gradient of AB is (%d - %s)/(%d - %s) = %s' % (B[1], br(A[1]), B[0], br(A[0]), F_(m))], ['M1', '(k %s)/%s = %s' % (sg(-A[1]), br(cx - A[0]), F_(mp))], ['A1*', 'k = %d, cso' % k]]),
                 ('Find an equation for the line through B and C, giving your answer in the form ax + by + c = 0, where a, b and c are integers.' if B[0] != cx else 'Write down an equation for the line through B and C.',
                  [['M1', point_line(grad(B, C), B)], ['A1', abc_txt(*line_abc(B, Q2=C))]] if B[0] != cx else [['B1', 'x = %d' % cx]]),
                 ('Find the area of triangle ABC.', [['M1', '(1/2) x %s x %s' % (root(d2(A, B)), root(d2(A, C)))], ['A1', F_(ar)]])]
        out.append(item('sl2_perp_k', PP, 'The points A, B and C have coordinates %s, %s and (%d, k) respectively, where k is a constant.\nGiven that angle BAC = 90°' % (pt(A), pt(B), cx), parts,
                        'AB and AC are perpendicular, so their gradients multiply to -1. They are also the base and the height.', 'an unknown constant'))
    return out


@fam
def area_k():
    out = []
    for a, b, ar in [(3, 4, 54), (2, 5, 45), (1, 3, 24), (4, 3, 6), (5, 2, 20), (2, 7, 63), (3, 5, 30), (1, 6, 27)]:
        p = math.isqrt(2 * a * b * ar); assert p * p == 2 * a * b * ar and tri_area((0, 0), (Fr(p, a), 0), (0, Fr(p, b))) == ar
        A, B = Fr(p, a), Fr(p, b); perp = line_abc((A, 0), m=Fr(b, a)); assert on(perp, (A, 0)) and perp[0] * a + perp[1] * b == 0
        co = lambda n, v: ('' if n == 1 else str(n)) + v
        parts = [('Find, in terms of p, the coordinates of A and the coordinates of B.', [['B1', 'A(%s, 0)' % ('p' if a == 1 else 'p/%d' % a)], ['B1', 'B(0, %s)' % ('p' if b == 1 else 'p/%d' % b)]]),
                 ('Given that the area of triangle OAB is %d, where O is the origin, find the value of p.' % ar, [['M1', '(1/2) x %s x %s = %d' % ('p' if a == 1 else 'p/%d' % a, 'p/%d' % b, ar)], ['A1', 'p^2 = %d, and p > 0, so p = %d' % (p * p, p)]]),
                 ('Find an equation for the line that passes through A and is perpendicular to l, giving your answer in the form ax + by + c = 0, where a, b and c are integers.',
                  [['M1', 'gradient %s through (%s, 0): %s' % (F_(Fr(b, a)), F_(A), point_line(Fr(b, a), (A, 0)))], ['A1', abc_txt(*perp)]])]
        out.append(item('sl2_area_k', IA, 'The line l has equation %s + %s = p, where p is a positive constant.\nThe line l meets the x-axis at the point A and the y-axis at the point B.' % (co(a, 'x'), co(b, 'y')), parts,
                        'Put y = 0 and then x = 0. The area is p^2/%d.' % (2 * a * b), 'an area with the axes'))
    return out


@fam
def trapezium():
    out = []
    # AB parallel to DC, AD perpendicular to AB
    for A, u, s, t, w in [((1, 1), (2, 1), 3, 2, 2), ((-3, 2), (3, 1), 2, 1, 2), ((0, -2), (1, 2), 3, 1, -2), ((2, 3), (2, -1), 4, 3, 2), ((-4, 0), (3, 2), 2, 1, 1), ((1, -5), (1, 3), 2, 1, -1), ((-2, 6), (4, -1), 2, 1, 1), ((-1, -3), (2, 3), 3, 2, -1)]:
        n = (-u[1] * w, u[0] * w); B = (A[0] + s * u[0], A[1] + s * u[1]); D = (A[0] + n[0], A[1] + n[1]); C = (D[0] + t * u[0], D[1] + t * u[1])
        mAB, mDC, mAD, mBC = grad(A, B), grad(D, C), grad(A, D), (grad(B, C) if B[0] != C[0] else None)
        assert mAB == mDC and mAB * mAD == -1 and mBC != mAD
        ar = tri_area(A, B, C) + tri_area(A, C, D); L = u[0] ** 2 + u[1] ** 2; assert ar == Fr((s + t) * L * abs(w), 2)
        parts = [('Show that AB is parallel to DC.', [['M1', 'the gradient of AB is (%d - %s)/(%d - %s) or the gradient of DC is (%d - %s)/(%d - %s)' % (B[1], br(A[1]), B[0], br(A[0]), C[1], br(D[1]), C[0], br(D[0]))], ['A1*', 'both gradients are %s, so AB is parallel to DC' % F_(mAB)]]),
                 ('Show that angle BAD = 90°', [['B1*', 'the gradient of AD is %s, and %s x %s = -1' % (F_(mAD), br(mAB), br(mAD))]]),
                 ('Hence find the area of the trapezium ABCD.', [['M1', 'two of AB = %s, DC = %s, AD = %s' % (surd(s * s * L), surd(t * t * L), surd(w * w * L))], ['M1', '(1/2)(%s + %s) x %s' % (surd(s * s * L), surd(t * t * L), surd(w * w * L))], ['A1', F_(ar)]])]
        out.append(item('sl2_trapezium', PP, 'The points A, B, C and D have coordinates %s, %s, %s and %s respectively.' % tuple(pt(z) for z in (A, B, C, D)), parts,
                        'AB and DC are the parallel sides, and AD is the height because it meets AB at a right angle.', 'parallel and perpendicular sides'))
    return out


def val(v): v = Fr(v); return str(v.numerator) if v.denominator == 1 else ('%.4f' % float(v)).rstrip('0')
def pounds(v): return '£' + (val(v) if Fr(v).denominator == 1 else half_up(v, 2))
def model(y, m, x, c): m, c = Fr(m), Fr(c); s = '%s%s' % ('' if abs(m) == 1 else val(abs(m)), x); return '%s = %s' % (y, '%s - %s' % (val(c), s) if m < 0 else s + (' + ' + val(c) if c else ''))


@fam
def compare():
    out = []
    M = [  # stem, x letter, unit of x, first model through two points, second model as fixed + rate, the value to choose at
        ('Two companies hire out vans for a day.\nCompany A charges £58 for a journey of 40 miles and £85 for a journey of 100 miles.\nCompany B charges a fixed £22 and then £0.75 for each mile.', 'd', 'miles', (40, 58, 100, 85), (22, Fr(3, 4)), 70, 'The cost, £C, of hiring a van from company A for a journey of d miles is modelled by a linear equation.', 'company', 'the cost of hiring the van', 'min'),
        ('Two printers make booklets.\nPrinter A charges £70 for 50 booklets and £130 for 200 booklets.\nPrinter B charges a fixed £20 and then £0.60 for each booklet.', 'n', 'booklets', (50, 70, 200, 130), (20, Fr(3, 5)), 120, 'The cost, £C, of having n booklets made by printer A is modelled by a linear equation.', 'printer', 'the cost of the booklets', 'min'),
        ('Two electricians charge by the hour.\nElectrician A charges £110 for 2 hours of work and £200 for 5 hours of work.\nElectrician B charges a fixed £20 and then £40 for each hour.', 't', 'hours', (2, 110, 5, 200), (20, 40), 4, 'The amount, £C, that electrician A charges for t hours of work is modelled by a linear equation.', 'electrician', 'the amount charged', 'min'),
        ('Two mobile phone plans charge for data.\nPlan A costs £13 in a month when 4 GB are used and £19 in a month when 10 GB are used.\nPlan B costs a fixed £5 a month and then £1.50 for each GB.', 'x', 'GB', (4, 13, 10, 19), (5, Fr(3, 2)), 6, 'The cost, £C, of plan A in a month when x GB are used is modelled by a linear equation.', 'plan', 'the cost for the month', 'min'),
        ('Two jobs pay a basic amount each week and then an amount for each sale.\nJob A pays £320 in a week with 10 sales and £440 in a week with 30 sales.\nJob B pays a basic £200 and then £9 for each sale.', 'n', 'sales', (10, 320, 30, 440), (200, 9), 25, 'The pay, £C, from job A in a week with n sales is modelled by a linear equation.', 'job', 'the pay for the week', 'max'),
        ('Two gyms charge a joining fee and then an amount each month.\nGym A costs £145 in total for 3 months and £265 in total for 9 months.\nGym B charges a joining fee of £15 and then £30 each month.', 'n', 'months', (3, 145, 9, 265), (15, 30), 6, 'The total cost, £C, of being a member of gym A for n months is modelled by a linear equation.', 'gym', 'the total cost', 'min')]
    for stem, v, unit, (x1, y1, x2, y2), (c2, m2), at, lead, who, what, best in M:
        m1 = Fr(y2 - y1, x2 - x1); c1 = y1 - m1 * x1; assert m1 * x2 + c1 == y2 and m1 != m2
        X = (c1 - c2) / (m2 - m1); assert X > 0 and m1 * X + c1 == m2 * X + c2 and X.denominator == 1
        a, b = m1 * at + c1, m2 * at + c2; assert a != b; pick = 'A' if (a < b) == (best == 'min') else 'B'
        after = pick == ('A' if (m1 < m2) == (best == 'min') else 'B'); assert after == (at > X)  # past the crossing point the gradients decide
        assert '£%d' % y1 in stem and '£%d' % y2 in stem and '%d %s' % (x1, unit) in stem
        parts = [('Find an equation linking C and %s for %s A.' % (v, who), [['M1', 'gradient (%d - %d)/(%d - %d)' % (y2, y1, x2, x1)], ['A1', 'gradient %s' % val(m1)], ['A1', model('C', m1, v, c1)]]),
                 ('Interpret, in context, the gradient of this line.', [['B1', '%s adds %s to %s' % ({'miles': 'each extra mile', 'booklets': 'each extra booklet', 'hours': 'each extra hour', 'GB': 'each extra GB', 'sales': 'each extra sale', 'months': 'each extra month'}[unit], pounds(m1), what)]]),
                 ('Find the value of %s for which the two %s %s the same amount.' % (v, 'companies' if who == 'company' else who + 's', 'pay' if best == 'max' else 'cost' if who in ('plan', 'gym') else 'charge'), [['M1', '%s = %s' % (model('C', m1, v, c1)[4:], model('C', m2, v, c2)[4:])], ['A1', '%s = %d' % (v, X)]]),
                 ('Determine which %s %s for %d %s.' % (who, 'pays more' if best == 'max' else 'is cheaper', at, unit), [['B1ft', '%s %s, because A gives %s and B gives %s' % (who, pick, pounds(a), pounds(b))]])]
        out.append(item('sl2_compare', LM, stem + '\n' + lead, parts, 'The two lines cross at %s = %d. The flatter one is lower after that.' % (v, X), 'two linear models'))
    return out


@fam
def third():
    out = []
    M = [('A water tank is being emptied.\nThe volume of water in the tank, V litres, t minutes after a tap is opened is modelled by a linear equation.', 'V', 't', 'minutes', (5, 410), (20, 260), (35, 108), 'the volume falls by 10 litres each minute', 'the volume in the tank when the tap is opened', 'litres', 'the tank would be empty'),
         ('A tree surgeon records the height of a hedge.\nThe height, h cm, of the hedge t weeks after it was cut is modelled by a linear equation.', 'h', 't', 'weeks', (4, 98), (10, 113), (24, 131), 'the height grows by 2.5 cm each week', 'the height of the hedge just after it was cut', 'cm', None),
         ('A walker climbs a mountain.\nThe air temperature, T °C, at a height of x hundred metres above sea level is modelled by a linear equation.', 'T', 'x', 'hundred metres', (3, 16), (13, 9), (20, 4), 'the temperature falls by 0.7 °C for each 100 metres climbed', 'the temperature at sea level', '°C', None),
         ('A candle burns at a steady rate.\nThe mass of the candle, M grams, t hours after it is lit is modelled by a linear equation.', 'M', 't', 'hours', (2, 174), (7, 134), (15, 71), 'the mass falls by 8 grams each hour', 'the mass of the candle when it is lit', 'grams', 'the candle would be used up'),
         ('An ice rink records how many people buy tickets.\nThe number of tickets sold in a day, N, when the price is £p is modelled by a linear equation.', 'N', 'p', '', (6, 420), (10, 300), (13, 160), 'each extra £1 on the price loses 30 ticket sales', 'the number of tickets sold if entry were free', '', 'no tickets would be sold'),
         ('A plane descends towards an airport.\nThe height of the plane, H metres, t minutes after it starts to descend is modelled by a linear equation.', 'H', 't', 'minutes', (4, 8400), (12, 5200), (20, 1980), 'the height falls by 400 metres each minute', 'the height of the plane when it starts to descend', 'metres', 'the plane would reach the ground'),
         ('A phone battery is charging.\nThe charge, P%, of the battery t minutes after it is plugged in is modelled by a linear equation.', 'P', 't', 'minutes', (10, 32), (30, 60), (55, 81), 'the charge rises by 1.4% each minute', 'the charge when the phone is plugged in', '%', 'full')]
    for stem, y, v, unit, (x1, y1), (x2, y2), (x3, y3), g, k, u, zero in M:
        m = Fr(y2 - y1, x2 - x1); c = y1 - m * x1; w = m * x3 + c; assert m * x2 + c == y2 and val(abs(m)) in g.replace('100 metres', '')
        err = abs(w - y3) / Fr(y3) * 100; good = err < 5; assert err < 3.5 or err > 8  # clearly a good model or clearly not
        un = '' if not u else '%' if u == '%' else ' ' + u
        parts = [('Given that %s = %s when %s = %d, and %s = %s when %s = %d, find an equation linking %s and %s.' % (y, y1, v, x1, y, y2, v, x2, y, v), [['M1', 'gradient (%d - %d)/(%d - %d)' % (y2, y1, x2, x1)], ['A1', 'gradient %s' % val(m)], ['A1', model(y, m, v, c)]]),
                 ('Interpret, in context, the two constants in your equation.', [['B1', g], ['B1', '%s is %s%s' % (k, val(c), un)]]),
                 ('When %s = %d, the actual value of %s is %d\nUse this information to evaluate the model, giving a reason for your answer.' % (v, x3, y, y3), [['M1', 'when %s = %d the model gives %s = %s' % (v, x3, y, val(w))], ['A1ft', '%s is %s %d, so the model is %s' % (val(w), 'close to' if good else 'not close to', y3, 'suitable' if good else 'not suitable at this value')]])]
        if zero:
            T = (100 - c) / m if zero == 'full' else -c / m; r = val(T) if T.denominator in (1, 2, 4, 5) else half_up(T, 1)
            q = 'Find, according to the model, the value of %s at which %s.' % (v, 'the battery is full' if zero == 'full' else zero)
            parts.append((q, [['B1ft', '%s = %s' % (v, r)]])); assert abs(float(m * T + c) - (100 if zero == 'full' else 0)) < 1e-9
        out.append(item('sl2_third', LM, stem, parts, 'Two readings fix the line. The third one tests it: the model is good if the two values are close.', 'evaluating a linear model'))
    return out


def all_items(): return [it for f in FAMILIES for it in f()]


def register(B):
    import hashlib
    for it in all_items():
        key = text_key(it)
        assert key not in B.seen, it['q']
        B.seen.add(key)
        assert TPL_RATE[it['tpl']] == it.pop('_r')
        it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]
        B.items.append(it)
