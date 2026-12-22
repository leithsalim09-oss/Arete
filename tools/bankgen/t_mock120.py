"""Maths mock bank: 1.2.0 Indices (22 Dec 2026).
No real 9MA0 question is tagged 1.2.0 on its own: index laws appear inside differentiation, integration and
exponential questions. So this topic is spec 2.1 fill (docs/maths-spec-coverage.md): "understand and use the laws of
indices for all rational exponents", a^m × a^n = a^(m+n), a^m ÷ a^n = a^(m-n), (a^m)^n = a^(mn), and the equivalence
of a^(m/n) and the n-th root of a^m. Layouts follow the short opening parts of the real papers (2023 P1 Q1,
2025 P2 Q2, "write in the form ax^p + bx^q, hence ..."):
- f(x) written in the form ax^p + bx^q (+ c), then dy/dx at a point;
- given y = a^x, expressions in terms of y, then an equation that becomes a quadratic in y;
- an index equation solved by writing both sides as powers of one prime;
- two index equations in a and b solved simultaneously;
- an expression shown to equal 2^(px + q) (or 3^...), then an equation solved.
Every answer is substituted back numerically or checked exactly with Fractions."""
import math
from fractions import Fraction as Fr
from core import Q, text_key

T = '1.2.0 Indices'
LI, FN, IE = 'Laws of indices', 'Fractional and negative indices', 'Index equations'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def pw(e):
    """x^e text"""
    e = Fr(e)
    if e == 1: return 'x'
    if e == 0: return ''
    return 'x^%s' % (F_(e) if e.denominator == 1 and e > 0 else '(%s)' % F_(e))


def term(c, e, first):
    c = Fr(c)
    if c == 0: return ''
    a = abs(c)
    body = pw(e)
    ct = ('' if (a == 1 and body) else (F_(a) if (a.denominator == 1 or not body) else '(%s)' % F_(a)))
    t = ct + body
    if first: return ('-' if c < 0 else '') + t
    return (' - ' if c < 0 else ' + ') + t


def poly(terms):
    out = ''
    for c, e in terms:
        out += term(c, e, not out)
    return out or '0'


# ---------------------------------------------------------------- ax^p + bx^q, then dy/dx
def f_form():
    out = []
    # numerator terms (coef, power with √x = 1/2), denominator k x^m
    cases = [([(3, 2), (-4, Fr(1, 2))], 2, 1, 4), ([(1, 3), (6, Fr(1, 2))], 3, 2, 9), ([(5, 1), (-2, Fr(3, 2))], 1, Fr(1, 2), 4), ([(2, 4), (-8, 0)], 4, 2, 2),
             ([(9, Fr(1, 2)), (1, 2)], 3, 1, 4), ([(4, 3), (-3, Fr(1, 2))], 2, Fr(3, 2), 1), ([(1, 2), (12, 0)], 2, Fr(3, 2), 4), ([(6, 2), (5, Fr(1, 2))], 3, 1, 9),
             ([(2, Fr(5, 2)), (-6, 1)], 2, Fr(1, 2), 4), ([(10, 2), (-1, Fr(-1, 2))], 5, 1, 1), ([(3, 3), (-12, Fr(3, 2))], 6, 2, 4), ([(8, 1), (3, Fr(1, 3))], 4, 1, 8)]
    for num, k, m, x0 in cases:
        res = [(Fr(c, k), Fr(e) - Fr(m)) for c, e in num]
        # numeric checks of the rewrite and of dy/dx at x0
        for xv in (0.7, 2.3):
            lhs = sum(c * xv ** float(e) for c, e in num) / (k * xv ** float(m))
            rhs = sum(float(c) * xv ** float(e) for c, e in res)
            assert abs(lhs - rhs) < 1e-9
        d = [(c * e, e - 1) for c, e in res if e != 0]
        dv = sum(Fr(c) * Fr(x0) ** e if (Fr(x0) ** e).denominator else 0 for c, e in d) if all(Fr(e).denominator == 1 for _, e in d) else None
        val = sum(float(c) * x0 ** float(e) for c, e in d)
        # exact value at x0 when x0 is a perfect power for the denominators
        exact = None
        try:
            tot = Fr(0)
            for c, e in d:
                e = Fr(e)
                root = round(x0 ** (1 / e.denominator))
                if root ** e.denominator != x0: raise ValueError
                tot += Fr(c) * Fr(root) ** e.numerator
            exact = tot
        except ValueError:
            pass
        if exact is None: continue
        assert abs(float(exact) - val) < 1e-9
        def ntxt(t):
            out = ''
            for c, e in t:
                body = '√x' if e == Fr(1, 2) else ('x√x' if e == Fr(3, 2) else ('x^2√x' if e == Fr(5, 2) else ('1/√x' if e == Fr(-1, 2) else ('∛x' if e == Fr(1, 3) else pw(e)))))
                if body.startswith('1/'):
                    t_ = ('%s/√x' % abs(c))
                else:
                    t_ = ('' if (abs(c) == 1 and body) else str(abs(c))) + body
                out += (('-' if c < 0 else '') + t_) if not out else (' - ' if c < 0 else ' + ') + t_
            return out
        den = ('' if k == 1 else str(k)) + ('x' if m == 1 else ('√x' if m == Fr(1, 2) else ('x√x' if m == Fr(3, 2) else pw(m))))
        frac = '(%s)/(%s)' % (ntxt(num), den)
        q_ = 'The curve C has equation\ny = %s, x > 0' % frac
        parts = [('Write %s in the form ax^p + bx^q, where a, b, p and q are constants.' % frac.replace('(', '', 0), [['M1', 'divides each term by %s' % den], ['A1', 'one term correct'], ['A1', poly(res)]]),
                 ('Hence find the gradient of C at the point where x = %d' % x0, [['M1', 'differentiates: x^n → nx^(n - 1)'], ['A1', 'dy/dx = %s' % poly(d)], ['A1', F_(exact)]])]
        out.append(item(FN, 1610, q_, parts=parts, source='Spec 2.1 (laws of indices for rational exponents; layout of 2023 P1 Q1)', tpl='mks_ix_form',
                        expl='Dividing each term by %s gives y = %s. Then dy/dx = %s, which is %s at x = %d.' % (den, poly(res), poly(d), F_(exact), x0)))
    return out


# ---------------------------------------------------------------- y = a^x
def f_sub():
    out = []
    for a, (r1, r2), sc in [(3, (1, 9), 1), (2, (4, 8), 1), (2, (Fr(1, 2), 16), 2), (5, (1, 25), 1), (3, (Fr(1, 3), 27), 3), (2, (2, 32), 1),
                            (4, (Fr(1, 4), 16), 4), (3, (3, 81), 1), (2, (Fr(1, 4), 2), 4), (7, (1, 49), 1)]:
        r1, r2 = Fr(r1), Fr(r2)
        # sc(y - r1)(y - r2) with y = a^x; written as A a^(2x) + B a^x + C = 0; display a^(2x) as (a^2)^x and a^(x + 1) forms
        A = sc; B = -sc * (r1 + r2); C = sc * r1 * r2
        assert B.denominator == 1 and C.denominator == 1
        B, C = int(B), int(C)
        # write B a^x as (B/a) a^(x + 1) when divisible
        if B % a == 0 and abs(B // a) > 1:
            mid = '%s %s(%d^(x + 1))' % ('+' if B > 0 else '-', abs(B // a), a)
            midd = '%d^(x + 1) = %dy' % (a, a)
        else:
            mid = '%s %s(%d^x)' % ('+' if B > 0 else '-', abs(B), a)
            midd = '%d^x = y' % a
        sq_ = a * a
        eq = '%s%d^x %s %s %d = 0' % ('' if A == 1 else '%d(' % A, sq_, ')' if A != 1 else '', mid, abs(C)) if C > 0 else ''
        eq = ('%s(%d^x) %s + %d = 0' % (A, sq_, mid, C)) if A != 1 else ('%d^x %s + %d = 0' % (sq_, mid, C))
        sols = []
        for r in (r1, r2):
            # a^x = r exactly
            x = Fr(round(math.log(float(r), a)))
            assert Fr(a) ** x == r if x >= 0 else Fr(1, a ** int(-x)) == r
            sols.append(x)
        for x in sols:
            v = A * float(sq_) ** float(x) + B * float(a) ** float(x) + C
            assert abs(v) < 1e-9
        q_ = 'Given that y = %d^x,' % a
        parts = [('express %d^x in terms of y.' % sq_, [['B1', '%d^x = (%d^x)^2 = y^2' % (sq_, a)]]),
                 ('express %d^(x + 1) in terms of y.' % a, [['B1', '%d^(x + 1) = %dy' % (a, a)]]),
                 ('Hence solve the equation\n%s' % eq, [['M1', 'forms %s = 0' % poly([(A, 2), (B, 1), (C, 0)]).replace('x', 'y')], ['M1', 'solves the quadratic in y'],
                                                         ['A1', 'y = %s, y = %s' % (F_(r1), F_(r2))], ['A1', 'x = %s, x = %s' % (F_(sols[0]), F_(sols[1]))]])]
        out.append(item(IE, 1620, q_, parts=parts, source='Spec 2.1 (laws of indices: (a^m)^n = a^(mn), a^m × a^n = a^(m + n); layout of 2025 P2 Q2)', tpl='mks_ix_sub',
                        expl='%d^x = y^2 and %d^(x + 1) = %dy, so the equation is %s = 0, giving y = %s or %s and x = %s or %s.' % (
                            sq_, a, a, poly([(A, 2), (B, 1), (C, 0)]).replace('x', 'y'), F_(r1), F_(r2), F_(sols[0]), F_(sols[1]))))
    return out


# ---------------------------------------------------------------- same base
PR = {2: [2, 4, 8, 16, 32], 3: [3, 9, 27, 81], 5: [5, 25, 125]}


def lin(a, b):
    """ax + b text"""
    t = ('' if a == 1 else ('-' if a == -1 else str(a))) + 'x'
    return t if b == 0 else '%s %s %d' % (t, '+' if b > 0 else '-', abs(b))


def f_base():
    out = []
    for p, (b1, a1, c1), (b2, a2, c2), (b3, a3, c3) in [
            (2, (4, 2, 1), (8, 1, -1), (2, 1, 0)), (3, (9, 1, 2), (27, 1, -2), (3, 2, 1)), (2, (16, 1, 0), (8, 1, 3), (4, 1, 1)), (5, (25, 1, 1), (125, 1, -1), (5, 1, 0)),
            (2, (32, 1, 0), (4, 2, 3), (2, 3, 0)), (3, (81, 1, -1), (9, 1, 2), (27, 1, 0)), (2, (8, 2, 1), (16, 1, 2), (2, 1, 3)), (3, (27, 1, 1), (9, 2, -1), (3, 1, 2)),
            (2, (4, 3, -1), (32, 1, 1), (8, 1, 0)), (5, (125, 1, 0), (25, 2, 1), (5, 1, 2)),
            (2, (8, 1, 2), (4, 1, -1), (2, 2, 0)), (3, (9, 2, 0), (27, 1, 1), (3, 1, -1)), (2, (16, 1, -1), (32, 1, 0), (4, 1, 2)), (3, (27, 2, -1), (81, 1, 0), (9, 1, 3)),
            (2, (32, 1, 1), (8, 2, 0), (4, 1, -2)), (5, (25, 1, 2), (125, 1, 0), (5, 2, -1))]:
        # (b1^(a1 x + c1)) × b3^(a3 x + c3) = b2^(a2 x + c2)
        e = lambda b: PR[p].index(b) + 1
        # exponent equation: e1(a1 x + c1) + e3(a3 x + c3) = e2(a2 x + c2)
        A = e(b1) * a1 + e(b3) * a3 - e(b2) * a2
        Bc = e(b2) * c2 - e(b1) * c1 - e(b3) * c3
        if A == 0: continue
        x = Fr(Bc, A)
        lhs = float(b1) ** (a1 * float(x) + c1) * float(b3) ** (a3 * float(x) + c3); rhs = float(b2) ** (a2 * float(x) + c2)
        assert abs(math.log(lhs) - math.log(rhs)) < 1e-9
        def P(b, a, c): return '%d^(%s)' % (b, lin(a, c)) if not (a == 1 and c == 0) else '%d^x' % b
        eq = '%s × %s = %s' % (P(b1, a1, c1), P(b3, a3, c3), P(b2, a2, c2))
        q_ = 'Solve the equation\n%s\nShow each step of your working.' % eq
        scheme = [['M1', 'writes every term as a power of %d' % p], ['M1', 'adds indices on the left and equates the indices: %s = %s' % (
            lin(e(b1) * a1 + e(b3) * a3, e(b1) * c1 + e(b3) * c3), lin(e(b2) * a2, e(b2) * c2))], ['A1', 'x = %s' % F_(x)]]
        out.append(item(IE, 1600, q_, scheme=scheme, source='Spec 2.1 (laws of indices; layout of 2025 P2 Q2)', tpl='mks_ix_base',
                        expl='As powers of %d: %d^(%s) = %d^(%s), so %s = %s and x = %s.' % (
                            p, p, lin(e(b1) * a1 + e(b3) * a3, e(b1) * c1 + e(b3) * c3), p, lin(e(b2) * a2, e(b2) * c2),
                            lin(e(b1) * a1 + e(b3) * a3, e(b1) * c1 + e(b3) * c3), lin(e(b2) * a2, e(b2) * c2), F_(x))))
    return out


# ---------------------------------------------------------------- simultaneous index equations
def f_simul():
    out = []
    for (p1, b1, r1), (p2, b2, r2), (a, b) in [((2, 4, 32), (3, 9, Fr(1, 27)), None), ((2, 8, 128), (5, 25, 5), None), ((3, 27, 81), (2, 4, Fr(1, 8)), None),
                                               ((2, 4, 64), (3, 27, 9), None), ((5, 25, 625), (2, 8, Fr(1, 4)), None), ((3, 9, 243), (2, 16, Fr(1, 2)), None),
                                               ((2, 16, 256), (3, 9, Fr(1, 81)), None), ((5, 125, 25), (3, 9, 27), None)] if False else []:
        pass
    # explicit: p^a × q^b = R1 with q a power of p, and s^a ÷ t^b = R2 with t a power of s
    rows = [(2, 4, 3, 9, 1, 2), (2, 8, 5, 25, 4, -1), (3, 9, 2, 4, 3, 1), (2, 4, 3, 27, -1, 2), (5, 25, 2, 8, 2, -1), (3, 27, 2, 4, 2, 1),
            (2, 16, 3, 9, 5, -1), (3, 9, 5, 125, -2, 3), (2, 8, 3, 9, 3, -2), (5, 25, 3, 27, 1, 1), (2, 4, 2, 8, 4, 1), (3, 9, 2, 16, 2, 1),
            (2, 8, 3, 9, 2, -1), (2, 4, 5, 25, 3, -1), (3, 27, 2, 8, -1, 1), (2, 16, 3, 27, 2, -1), (2, 32, 3, 9, -3, 1), (3, 9, 2, 4, 4, -1)]
    for p, q, s, t, A, Bv in rows:
        eq_ = int(round(math.log(q, p))); et = int(round(math.log(t, s)))
        R1 = Fr(p) ** (A + eq_ * Bv); R2 = Fr(s) ** (A - et * Bv)
        if max(R1.numerator, R1.denominator, R2.numerator, R2.denominator) > 729: continue
        assert abs(p ** A * q ** Bv - float(R1)) < 1e-9 and abs(s ** A / t ** Bv - float(R2)) < 1e-9
        q_ = 'The constants a and b satisfy the simultaneous equations\n%d^a × %d^b = %s\n%d^a ÷ %d^b = %s' % (p, q, F_(R1), s, t, F_(R2))
        scheme = [['M1', 'writes both sides of one equation as powers of the same base'], ['A1', 'a + %db = %d' % (eq_, A + eq_ * Bv)], ['A1', 'a - %db = %d' % (et, A - et * Bv)],
                  ['M1', 'solves the linear simultaneous equations'], ['A1', 'a = %d, b = %d' % (A, Bv)]]
        out.append(item(LI, 1620, q_, scheme=scheme, source='Spec 2.1 (laws of indices; layout of 2025 P2 Q2)', tpl='mks_ix_simul',
                        expl='%d^a × %d^(%db) = %d^(%d) gives a + %db = %d; %d^a ÷ %d^(%db) = %d^(%d) gives a - %db = %d. Solving: a = %d, b = %d.' % (
                            p, p, eq_, p, A + eq_ * Bv, eq_, A + eq_ * Bv, s, s, et, s, A - et * Bv, et, A - et * Bv, A, Bv)))
    return out


# ---------------------------------------------------------------- show 2^(px + q), then solve
def f_show():
    out = []
    for p, (n1, a1, c1), (n2, a2, c2), (d, ad, cd), target in [
            (2, (8, 1, 0), (2, 1, 3), (4, 2, 0), Fr(1, 16)), (3, (9, 1, 1), (27, 1, 0), (3, 1, 0), 81), (2, (4, 1, 1), (8, 1, -1), (16, 1, 0), 2),
            (5, (25, 1, 0), (5, 1, 2), (125, 1, 0), Fr(1, 5)), (2, (16, 1, 0), (2, 2, 1), (8, 1, 1), 64), (3, (27, 1, -1), (3, 1, 0), (9, 1, 0), 9),
            (2, (32, 1, 0), (4, 1, -2), (8, 2, 0), Fr(1, 8)), (3, (81, 1, 0), (9, 1, 1), (27, 2, 0), 3),
            (2, (8, 2, 0), (4, 1, 1), (16, 1, 0), 32), (3, (9, 2, 0), (3, 1, -1), (27, 1, 0), Fr(1, 9)), (2, (16, 1, 1), (2, 1, 0), (8, 1, 0), 4),
            (5, (125, 1, 0), (25, 1, -1), (5, 3, 0), 25), (2, (4, 2, 1), (8, 1, 0), (32, 1, 0), Fr(1, 2)), (3, (27, 1, 0), (9, 1, -1), (81, 1, 0), Fr(1, 27))]:
        e = lambda b: int(round(math.log(b, p)))
        P_ = e(n1) * a1 + e(n2) * a2 - e(d) * ad
        Q_ = e(n1) * c1 + e(n2) * c2 - e(d) * cd
        if P_ == 0: continue
        # p^(P x + Q) = target
        et = Fr(round(math.log(float(target), p)))
        assert Fr(p) ** int(et) == Fr(target) if et >= 0 else Fr(1, p ** int(-et)) == Fr(target)
        x = (et - Q_) / P_
        for xv in (0.4, 1.7):
            lhs = n1 ** (a1 * xv + c1) * n2 ** (a2 * xv + c2) / d ** (ad * xv + cd)
            assert abs(math.log(lhs, p) - (P_ * xv + Q_)) < 1e-9
        def P(b, a, c): return '%d^(%s)' % (b, lin(a, c)) if not (a == 1 and c == 0) else '%d^x' % b
        expr = '(%s × %s)/%s' % (P(n1, a1, c1), P(n2, a2, c2), P(d, ad, cd))
        form = lin(P_, Q_)
        q_ = 'Show that\n%s\ncan be written in the form %d^(px + q), where p and q are integers to be found.' % (expr, p)
        q_ = 'In this question you must show all stages of your working.'
        parts = [('Show that\n%s\ncan be written in the form %d^(px + q), where p and q are integers to be found.' % (expr, p), [['M1', 'writes each term as a power of %d' % p], ['M1', 'adds and subtracts indices correctly'], ['A1', '%d^(%s)' % (p, form)]]),
                 ('Hence solve the equation\n%s = %s' % (expr, F_(target)), [['M1', '%s = %s' % (form, F_(et))], ['A1', 'x = %s' % F_(x)]])]
        out.append(item(LI, 1610, q_, parts=parts, source='Spec 2.1 (laws of indices for rational exponents; layout of 2025 P2 Q2)', tpl='mks_ix_show',
                        expl='As powers of %d the expression is %d^(%s). %s = %d^(%s), so %s = %s and x = %s.' % (p, p, form, F_(target), p, F_(et), form, F_(et), F_(x))))
    return out


FAMILIES = [f_form, f_sub, f_base, f_simul, f_show]
TPL_RATE = {'mks_ix_form': 1610, 'mks_ix_sub': 1620, 'mks_ix_base': 1600, 'mks_ix_simul': 1620, 'mks_ix_show': 1610}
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
