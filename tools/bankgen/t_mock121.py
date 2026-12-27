"""Maths mock bank: 1.2.1 Surds (22 Dec 2026).
No real 9MA0 question is tagged 1.2.1 on its own: surds appear inside answers to calculus, trig and coordinate
questions. So this topic is spec 2.2 fill (docs/maths-spec-coverage.md): "use and manipulate surds, including
rationalising the denominator", simplifying algebraic surds with (√x)^2 = x, √(xy) = √x √y and
(√x + √y)(√x - √y) = x - y. Layouts follow the short "show that ... in the form a + b√c" parts of the real papers:
- (a + b√c)/(d + e√c) written in the form p + q√c by rationalising;
- a linear equation with surd coefficients, answer in the form a + b√c;
- a rectangle or right-angled triangle with surd sides: a missing side, an area or a perimeter, exactly;
- (a + b√c)^2 = given, find the integers a and b; and expressions in x = p + √q.
Every answer is checked exactly with sympy (radsimp / expand)."""
import re
from fractions import Fraction as Fr
from sympy import sqrt, Rational as R_, radsimp, expand, simplify, nsimplify, symbols, solve, Integer
from core import Q, text_key

T = '1.2.1 Surds'
RD, SS, SE, SC = 'Rationalising the denominator', 'Simplifying surds', 'Surd equations', 'Surds in context'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def st(a, b, c):
    """a + b√c text with Fractions; c squarefree"""
    a, b = Fr(a), Fr(b)
    rt = '√%d' % c
    def coef(v):
        v = abs(v)
        if v == 1: return ''
        return F_(v) if v.denominator == 1 else '(%s)' % F_(v)
    if b == 0: return F_(a)
    bt = coef(b) + rt
    if a == 0: return ('-' if b < 0 else '') + bt
    return '%s %s %s' % (F_(a), '+' if b > 0 else '-', bt)


def ab_of(e, c):
    """split a sympy expression into a + b√c (rationals)"""
    e = expand(radsimp(e))
    b = e.coeff(sqrt(c))
    a = simplify(e - b * sqrt(c))
    assert a.is_rational and b.is_rational, (e, c)
    return Fr(int(a.p), int(a.q)), Fr(int(b.p), int(b.q))


def sx(a, b, c): return R_(Fr(a).numerator, Fr(a).denominator) + R_(Fr(b).numerator, Fr(b).denominator) * sqrt(c)


# ---------------------------------------------------------------- rationalise
def f_rat():
    out = []
    for (a, b), (d, e), c in [((5, 3), (2, 1), 3), ((7, -2), (3, -1), 5), ((1, 4), (1, 1), 2), ((11, 5), (4, 1), 7), ((3, 2), (2, -1), 2), ((9, -4), (5, 2), 3),
                              ((2, 7), (3, 1), 5), ((8, 1), (1, -1), 6), ((4, 3), (3, -2), 2), ((10, -1), (2, 1), 3), ((6, 5), (4, 3), 2), ((13, 2), (3, 1), 7)]:
        val = sx(a, b, c) / sx(d, e, c)
        p, q = ab_of(val, c)
        assert simplify(sx(p, q, c) * sx(d, e, c) - sx(a, b, c)) == 0
        den = d * d - e * e * c
        if abs(den) == 1 and False: continue
        integers = p.denominator == 1 and q.denominator == 1
        frm = 'p + q√%d, where p and q are %s' % (c, 'integers' if integers else 'rational numbers')
        q_ = 'Show that\n(%s)/(%s)\ncan be written in the form %s to be found.' % (st(a, b, c), st(d, e, c), frm)
        scheme = [['M1', 'multiplies numerator and denominator by %s' % st(d, -e, c)], ['A1', 'denominator %d' % den], ['M1', 'expands the numerator'],
                  ['A1', st(p, q, c)]]
        out.append(item(RD, 1600, q_, scheme=scheme, source='Spec 2.2 (rationalising the denominator; layout of the "show that ... in the form" parts)', tpl='mks_sd_rat',
                        expl='Multiply top and bottom by the conjugate %s. The denominator is %d^2 - %d^2 × %d = %d and the result is %s.' % (st(d, -e, c), d, e, c, den, st(p, q, c))))
    return out


# ---------------------------------------------------------------- linear equations with surd coefficients
def f_lin():
    out = []
    x = symbols('x')
    rows = [('√3 x + 6 = √12 x', sqrt(3) * x + 6 - sqrt(12) * x, 3), ('√50 x - √8 x = 12', sqrt(50) * x - sqrt(8) * x - 12, 2),
            ('(2 - √3)x = 4 + √3', (2 - sqrt(3)) * x - 4 - sqrt(3), 3), ('(3 + √5)x = 2 - √5', (3 + sqrt(5)) * x - 2 + sqrt(5), 5),
            ('x√2 + 5 = x√8 - 3', x * sqrt(2) + 5 - x * sqrt(8) + 3, 2), ('√27 x - 9 = √3 x', sqrt(27) * x - 9 - sqrt(3) * x, 3),
            ('(1 + √2)x = 3 + 2√2', (1 + sqrt(2)) * x - 3 - 2 * sqrt(2), 2), ('(4 - √7)x = 3', (4 - sqrt(7)) * x - 3, 7),
            ('√5 x + 10 = √45 x', sqrt(5) * x + 10 - sqrt(45) * x, 5), ('(√6 + 2)x = √6 + 4', (sqrt(6) + 2) * x - sqrt(6) - 4, 6),
            ('3x - √2 x = 7', 3 * x - sqrt(2) * x - 7, 2), ('(5 + 2√3)x = 13', (5 + 2 * sqrt(3)) * x - 13, 3)]
    for txt, ex, c in rows:
        sol = solve(ex, x)
        assert len(sol) == 1
        p, q = ab_of(sol[0], c)
        assert simplify(ex.subs(x, sx(p, q, c))) == 0
        form = 'a + b√%d, where a and b are %s' % (c, 'integers' if p.denominator == 1 and q.denominator == 1 else 'rational numbers')
        if p == 0: form = 'k√%d, where k is %s' % (c, 'an integer' if q.denominator == 1 else 'a rational number')
        q_ = 'Solve the equation\n%s\ngiving your answer in the form %s.' % (txt, form)
        scheme = [['M1', 'collects the x terms and factorises (simplifying any surds)'], ['M1', 'divides and rationalises the denominator'], ['A1', 'x = %s' % st(p, q, c)]]
        out.append(item(SE, 1600, q_, scheme=scheme, source='Spec 2.2 (manipulating surds, rationalising; layout of the "in the form a + b√c" parts)', tpl='mks_sd_lin',
                        expl='Collect the x terms, divide by the surd coefficient and rationalise: x = %s.' % st(p, q, c)))
    return out


# ---------------------------------------------------------------- context
def f_ctx():
    out = []
    # rectangle area and width given, find length; then perimeter
    rows = []
    for (w1, w2), (l1, l2), c in [((2, 1), (4, 1), 3), ((3, 1), (5, 2), 5), ((1, 1), (6, 1), 2), ((3, 1), (7, 2), 2), ((2, 1), (5, 3), 5), ((1, 1), (8, 3), 3),
                                  ((4, 1), (6, 1), 7), ((3, 2), (9, 1), 2), ((2, 1), (3, 4), 7), ((5, 1), (8, 3), 3)]:
        Ar = expand(sx(w1, w2, c) * sx(l1, l2, c))
        A1, A2 = ab_of(Ar, c)
        rows.append(((A1, A2), (w1, w2), c))
    for (A1, A2), (w1, w2), c in rows:
        L = sx(A1, A2, c) / sx(w1, w2, c)
        p, q = ab_of(L, c)
        if p <= 0 or q < 0 or p.denominator != 1 or q.denominator != 1: continue
        per = 2 * (sx(p, q, c) + sx(w1, w2, c))
        P1, P2 = ab_of(per, c)
        q_ = 'A rectangle has area (%s) cm^2 and width (%s) cm.' % (st(A1, A2, c), st(w1, w2, c))
        parts = [('Find the length of the rectangle, giving your answer in the form (a + b√%d) cm, where a and b are integers.' % c,
                  [['M1', 'length = (%s)/(%s)' % (st(A1, A2, c), st(w1, w2, c))], ['M1', 'rationalises'], ['A1', '(%s) cm' % st(p, q, c)]]),
                 ('Find the exact perimeter of the rectangle.', [['B1', '(%s) cm' % st(P1, P2, c)]])]
        out.append(item(SC, 1610, q_, parts=parts, source='Spec 2.2 (surds in a geometric context; layout of the "in the form a + b√c" parts)', tpl='mks_sd_rect',
                        expl='Length = area ÷ width = (%s)/(%s) = %s after rationalising. Perimeter = 2(length + width) = %s.' % (st(A1, A2, c), st(w1, w2, c), st(p, q, c), st(P1, P2, c))))
    # right-angled triangle: legs (a + √c) and (a - √c), hypotenuse; area
    for a, c in [(3, 2), (4, 3), (5, 2), (2, 3), (3, 5), (4, 7), (5, 6), (6, 5)]:
        l1, l2 = sx(a, 1, c), sx(a, -1, c)
        h2 = expand(l1 ** 2 + l2 ** 2)
        area = expand(l1 * l2 / 2)
        assert h2.is_integer and area.is_rational
        h2 = int(h2)
        hyp = nsimplify(sqrt(h2))
        ht = str(hyp).replace('sqrt(', '√').replace(')', '').replace('*', '')
        q_ = 'A right-angled triangle has shorter sides of length (%s) cm and (%s) cm.' % (st(a, 1, c), st(a, -1, c))
        parts = [('Find the exact area of the triangle.', [['M1', '½(%s)(%s)' % (st(a, 1, c), st(a, -1, c))], ['A1', '%s cm^2' % F_(Fr(int(area.p), int(area.q)))]]),
                 ('Find the length of the hypotenuse, giving your answer as a simplified surd.', [['M1', 'squares and adds: (%s)^2 + (%s)^2 = %d' % (st(a, 1, c), st(a, -1, c), h2)], ['A1', '%s cm' % ht]])]
        out.append(item(SC, 1600, q_, parts=parts, source='Spec 2.2 ((√x + √y)(√x - √y) = x - y; layout of the "in the form a + b√c" parts)', tpl='mks_sd_tri',
                        expl='Area = ½(%d^2 - %d) = %s. The cross terms cancel when the squares are added: %d, so the hypotenuse is %s.' % (a, c, F_(Fr(int(area.p), int(area.q))), h2, ht)))
    return out


# ---------------------------------------------------------------- (a + b√c)^2 = given; x = p + √q
def f_square():
    out = []
    for a, b, c in [(3, 1, 2), (2, 3, 5), (1, 2, 3), (4, 1, 7), (5, 2, 2), (3, 2, 3), (2, 1, 6), (1, 3, 2), (4, 3, 5), (3, 4, 2)]:
        e = expand(sx(a, b, c) ** 2)
        P, Qv = ab_of(e, c)
        q_ = 'Given that (a + b√%d)^2 = %s, where a and b are positive integers,' % (c, st(P, Qv, c))
        parts = [('find the value of a and the value of b.', [['M1', 'expands: a^2 + %db^2 + 2ab√%d' % (c, c)], ['M1', 'compares: a^2 + %db^2 = %s and ab = %s' % (c, F_(P), F_(Qv / 2))],
                                                               ['A1', 'a = %d, b = %d' % (a, b)]]),
                 ('Hence write down √(%s) in the form p + q√%d' % (st(P, Qv, c), c), [['B1', st(a, b, c)]])]
        assert simplify(sx(a, b, c) ** 2 - sx(P, Qv, c)) == 0
        out.append(item(SS, 1650, q_, parts=parts, source='Spec 2.2 (simplifying algebraic surds, (√x)^2 = x; layout of the "in the form a + b√c" parts)', tpl='mks_sd_square',
                        expl='a^2 + %db^2 = %s and 2ab = %s, so ab = %s; trying factor pairs gives a = %d, b = %d. Hence √(%s) = %s.' % (c, F_(P), F_(Qv), F_(Qv / 2), a, b, st(P, Qv, c), st(a, b, c))))
    # x = p + √q: x^2, x + 1/x etc
    for p, qn in [(2, 3), (3, 2), (1, 2), (3, 5), (4, 3), (2, 5), (5, 6), (1, 3)]:
        X = sx(p, 1, qn)
        x2 = ab_of(X ** 2, qn); inv = ab_of(1 / X, qn); comb = ab_of(X ** 2 - 2 * p * X, qn)
        q_ = 'Given that x = %s,' % st(p, 1, qn)
        parts = [('find x^2 in the form a + b√%d, where a and b are integers.' % qn, [['M1', 'expands (%s)^2' % st(p, 1, qn)], ['A1', st(*x2, qn)]]),
                 ('show that x^2 - %dx is an integer, stating its value.' % (2 * p), [['M1', 'substitutes their x^2 and %dx' % (2 * p)], ['A1', F_(comb[0]) + ' (the surd terms cancel)']]),
                 ('find 1/x in the form c + d√%d, where c and d are rational.' % qn, [['M1', 'rationalises with %s' % st(p, -1, qn)], ['A1', st(*inv, qn)]])]
        assert comb[1] == 0
        out.append(item(SS, 1610, q_, parts=parts, source='Spec 2.2 (manipulating surds, rationalising; layout of the "in the form a + b√c" parts)', tpl='mks_sd_x',
                        expl='x^2 = %s. x^2 - %dx = %s, as the √%d terms cancel. 1/x = (%s)/(%d) = %s.' % (st(*x2, qn), 2 * p, F_(comb[0]), qn, st(p, -1, qn), p * p - qn, st(*inv, qn))))
    return out


FAMILIES = [f_rat, f_lin, f_ctx, f_square]
TPL_RATE = {'mks_sd_rat': 1600, 'mks_sd_lin': 1600, 'mks_sd_rect': 1610, 'mks_sd_tri': 1600, 'mks_sd_square': 1650, 'mks_sd_x': 1610}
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
