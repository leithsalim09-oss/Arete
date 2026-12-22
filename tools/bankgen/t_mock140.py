"""Maths mock bank: 1.4.0 Binomial expansion (22 Dec 2026).
No real 9MA0 question is tagged 1.4.0 on its own in the papers held (the positive-integer binomial is a Year 1 topic
that the A level papers reach through rational n, twinned in 1.4.6). So this topic is spec 4.1 fill
(docs/maths-spec-coverage.md): "understand and use the binomial expansion of (a + bx)^n for positive integer n; the
notations n! and nCr", Pascal's triangle and the relation between binomial coefficients. Layouts follow the short
binomial parts of the real papers (2018 P1 Q11, 2019 P1 Q2):
- the first four terms of (a + bx)^n in ascending powers, then an estimate with a suitable value of x;
- a coefficient given, an unknown constant found;
- the coefficient of x^k in (p + qx)(a + bx)^n;
- the term independent of x in (ax^m + b/x^k)^n;
- two coefficients given, n and the constant found together.
Every expansion and coefficient is checked with sympy (expand, coeff)."""
import math
from fractions import Fraction as Fr
from sympy import symbols, expand, Rational as R_, binomial, Poly, solve, Integer
from core import Q, text_key

T = '1.4.0 Binomial expansion'
EC, FU, AP = 'Expansions and coefficients', 'Finding unknowns', 'Approximations'
RATE = {}
x = symbols('x')


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def ptxt(cs):
    """[(coef, power)] ascending -> text"""
    out = ''
    for c, k in cs:
        c = Fr(c)
        if c == 0: continue
        a = abs(c)
        body = '' if k == 0 else ('x' if k == 1 else 'x^%d' % k)
        ct = (F_(a) if a.denominator == 1 else '(%s)' % F_(a)) if (a != 1 or not body) else ''
        t = ct + body
        out += (('-' if c < 0 else '') + t) if not out else (' - ' if c < 0 else ' + ') + t
    return out


def lin(a, b):
    a, b = Fr(a), Fr(b)
    bt = ('' if abs(b) == 1 else (F_(abs(b)) if abs(b).denominator == 1 else '(%s)' % F_(abs(b)))) + 'x'
    return '%s %s %s' % (F_(a), '+' if b > 0 else '-', bt)


# ---------------------------------------------------------------- four terms then estimate
def f_terms():
    out = []
    for a, b, n, xv in [(2, -3, 6, Fr(1, 100)), (1, 4, 7, Fr(1, 100)), (3, 2, 5, Fr(1, 20)), (2, 5, 8, Fr(1, 100)), (1, -2, 9, Fr(1, 100)), (3, -1, 6, Fr(1, 10)),
                        (2, 1, 10, Fr(1, 100)), (1, 3, 8, Fr(1, 100)), (4, -1, 5, Fr(1, 10)), (2, -5, 7, Fr(1, 100)), (1, 5, 6, Fr(1, 100)), (3, 4, 5, Fr(1, 100))]:
        e = expand((a + b * x) ** n)
        cs = [(Fr(int(e.coeff(x, k))), k) for k in range(4)]
        for k in range(4):
            assert cs[k][0] == math.comb(n, k) * a ** (n - k) * b ** k
        base = a + b * xv
        est = sum(c * xv ** k for c, k in cs)
        true = Fr(base) ** n
        # 3 s.f. / exact decimal
        if abs((float(est) * 100) % 1 - 0.5) < 0.02: continue
        estd = '%.2f' % float(est)
        q_ = 'Find the first 4 terms, in ascending powers of x, of the binomial expansion of\n(%s)^%d\ngiving each term in its simplest form.' % (lin(a, b), n)
        parts = [(q_, [['M1', 'the correct structure for one term, e.g. %dC2 × %d^%d × (%sx)^2' % (n, a, n - 2, b)], ['B1', '%s' % ptxt(cs[:1])], ['A1', 'two of the x, x^2, x^3 terms correct'],
                       ['A1', ptxt(cs)]]),
                 ('Use your expansion, with a suitable value of x, to find an estimate for %s^%d, giving your answer to 2 decimal places.' % (('%.6f' % float(base)).rstrip('0').rstrip('.'), n),
                  [['M1', 'x = %s' % ('%.6f' % float(xv)).rstrip('0').rstrip('.')], ['A1', estd]])]
        out.append(item(AP, 1600, 'In this question you must show all stages of your working.', parts=parts, source='Spec 4.1 ((a + bx)^n for positive integer n; layout of 2018 P1 Q11)', tpl='mks_b0_terms',
                        expl='Using nCr a^(n - r) (bx)^r: %s + .... With x = %s, %s + %s x = %s, so the estimate is %s (the true value is %.6g).' % (
                            ptxt(cs), F_(xv), a, b, ('%.6f' % float(base)).rstrip('0').rstrip('.'), estd, float(true))))
    return out


# ---------------------------------------------------------------- coefficient given, unknown
def f_unknown():
    out = []
    for n, k, r, sgn in [(8, 2, Fr(3, 2), 1), (6, 3, 2, 1), (7, 2, 3, -1), (9, 3, Fr(1, 3), 1), (5, 2, 4, 1), (10, 2, Fr(1, 2), 1), (6, 2, 5, -1), (8, 3, Fr(1, 2), 1),
                         (7, 3, 2, -1), (12, 2, Fr(1, 3), 1)]:
        kk = sgn * Fr(r)
        C = math.comb(n, k) * kk ** k
        e = expand((1 + R_(kk.numerator, kk.denominator) * x) ** n)
        assert Fr(int(e.coeff(x, k).p), int(e.coeff(x, k).q)) == C
        cond = 'k > 0' if sgn > 0 else 'k < 0'
        if k % 2 == 1: cond = ''
        q_ = 'In the binomial expansion of (1 + kx)^%d, where k is a non-zero constant%s, the coefficient of x^%d is %s.' % (n, ' and %s' % cond if cond else '', k, F_(C))
        nxt = math.comb(n, k + 1) * kk ** (k + 1)
        parts = [('Find the value of k.', [['M1', '%dC%d k^%d = %s' % (n, k, k, F_(C))], ['A1', 'k^%d = %s' % (k, F_(kk ** k))], ['A1', 'k = %s' % F_(kk)]]),
                 ('Find the coefficient of x^%d in the expansion.' % (k + 1), [['M1', '%dC%d k^%d' % (n, k + 1, k + 1)], ['A1', F_(nxt)]])]
        out.append(item(FU, 1620, q_, parts=parts, source='Spec 4.1 (nCr and binomial coefficients; layout of 2019 P1 Q2)', tpl='mks_b0_unknown',
                        expl='%dC%d = %d, so %d k^%d = %s, k^%d = %s and k = %s%s. The next coefficient is %dC%d k^%d = %s.' % (
                            n, k, math.comb(n, k), math.comb(n, k), k, F_(C), k, F_(kk ** k), F_(kk), ' (using %s)' % cond if cond else '', n, k + 1, k + 1, F_(nxt))))
    return out


# ---------------------------------------------------------------- product
def f_product():
    out = []
    for (p, q), (a, b, n), k in [((1, 2), (3, -1, 5), 2), ((2, -1), (1, 3, 6), 2), ((3, 1), (2, -1, 5), 3), ((1, -4), (1, 2, 7), 2), ((5, 2), (1, -1, 8), 2),
                                 ((1, 3), (2, 1, 6), 3), ((4, -3), (1, 2, 5), 2), ((2, 5), (3, -2, 4), 2), ((1, -1), (2, 3, 6), 3), ((3, 2), (1, -3, 5), 2)]:
        e = expand((p + q * x) * (a + b * x) ** n)
        c = int(e.coeff(x, k))
        c1 = math.comb(n, k) * a ** (n - k) * b ** k; c0 = math.comb(n, k - 1) * a ** (n - k + 1) * b ** (k - 1)
        assert c == p * c1 + q * c0
        q_ = 'Find the coefficient of x^%d in the expansion of\n(%s)(%s)^%d' % (k, lin(p, q), lin(a, b), n)
        scheme = [['M1', 'finds the x^%d and x^%d terms of (%s)^%d' % (k - 1, k, lin(a, b), n)], ['A1', '%s and %s' % (ptxt([(c0, k - 1)]), ptxt([(c1, k)]))],
                  ['M1', '%d × %d + %d × %d' % (p, c1, q, c0)], ['A1', str(c)]]
        out.append(item(EC, 1620, q_, scheme=scheme, source='Spec 4.1 ((a + bx)^n, binomial coefficients; layout of 2019 P1 Q2)', tpl='mks_b0_product',
                        expl='Only two products give x^%d: %d × (%s) and %sx × (%s). Their sum is %d.' % (k, p, ptxt([(c1, k)]), q, ptxt([(c0, k - 1)]), c)))
    return out


# ---------------------------------------------------------------- independent of x
def f_indep():
    out = []
    for a, m, b, kx, n in [(2, 1, 3, 1, 6), (1, 2, -1, 1, 9), (3, 1, -2, 2, 6), (1, 2, 2, 1, 6), (2, 1, -1, 2, 9), (1, 1, 4, 1, 8), (1, 3, 2, 1, 8), (3, 1, 1, 1, 4),
                       (2, 2, -1, 1, 6), (1, 1, -3, 2, 6)]:
        # term r: nCr (a x^m)^(n - r) (b x^-kx)^r, power m(n - r) - kx r = 0
        r = Fr(m * n, m + kx)
        if r.denominator != 1: continue
        r = int(r)
        val = math.comb(n, r) * a ** (n - r) * b ** r
        e = expand((a * x ** m + b / x ** kx) ** n)
        assert int(e.coeff(x, 0)) == val
        first = ('' if a == 1 else str(a)) + ('x' if m == 1 else 'x^%d' % m)
        second = '%d/%s' % (abs(b), 'x' if kx == 1 else 'x^%d' % kx)
        expr = '(%s %s %s)^%d' % (first, '+' if b > 0 else '-', second, n)
        q_ = 'Find the term independent of x in the binomial expansion of\n%s' % expr
        scheme = [['M1', 'general term %dCr (%s)^(%d - r) (%s%s)^r' % (n, first, n, '-' if b < 0 else '', second)], ['M1', 'sets the power of x to 0: %d(%d - r) - %dr = 0' % (m, n, kx)],
                  ['A1', 'r = %d'], ['A1', str(val)]]
        scheme[2][1] = 'r = %d' % r
        out.append(item(EC, 1660, q_, scheme=scheme, source='Spec 4.1 (nCr and the binomial expansion; layout of 2019 P1 Q2)', tpl='mks_b0_indep',
                        expl='The power of x in the general term is %d(%d - r) - %dr, which is 0 when r = %d. The term is %dC%d × %d^%d × (%d)^%d = %d.' % (
                            m, n, kx, r, n, r, a, n - r, b, r, val)))
    return out


# ---------------------------------------------------------------- two coefficients give n and p
def f_np():
    out = []
    for n, p in [(8, 3), (6, 4), (10, 2), (7, 5), (9, 2), (5, 6), (12, Fr(1, 2)), (8, Fr(3, 2))]:
        c1 = n * Fr(p); c2 = Fr(n * (n - 1), 2) * Fr(p) ** 2
        # solve: n p = c1, n(n-1)/2 p^2 = c2 -> (n - 1)/(2n) c1^2 = c2 -> n = c1^2/(c1^2 - 2 c2)
        nn = c1 ** 2 / (c1 ** 2 - 2 * c2)
        assert nn == n and c1 / nn == p
        e = expand((1 + R_(Fr(p).numerator, Fr(p).denominator) * x) ** n)
        assert Fr(int(e.coeff(x, 1).p), int(e.coeff(x, 1).q)) == c1
        q_ = 'In the binomial expansion of (1 + px)^n, where n is a positive integer and p is a constant, the coefficient of x is %s and the coefficient of x^2 is %s.' % (F_(c1), F_(c2))
        c3 = math.comb(n, 3) * Fr(p) ** 3
        parts = [('Find the value of n and the value of p.', [['B1', 'np = %s' % F_(c1)], ['B1', 'n(n - 1)/2 × p^2 = %s' % F_(c2)], ['M1', 'eliminates p'], ['A1', 'n = %d'], ['A1', 'p = %s' % F_(p)]]),
                 ('Find the coefficient of x^3.', [['M1', '%dC3 p^3' % n], ['A1', F_(c3)]])]
        parts[0][1][3][1] = 'n = %d' % n
        out.append(item(FU, 1720, q_, parts=parts, source='Spec 4.1 (nCr and binomial coefficients; layout of 2019 P1 Q2)', tpl='mks_b0_np',
                        expl='np = %s and n(n - 1)/2 × p^2 = %s. Substituting p = %s/n gives (n - 1)/(2n) × %s = %s, so n = %d and p = %s. Then the x^3 coefficient is %dC3 p^3 = %s.' % (
                            F_(c1), F_(c2), F_(c1), F_(c1 ** 2), F_(c2), n, F_(p), n, F_(c3))))
    return out


FAMILIES = [f_terms, f_unknown, f_product, f_indep, f_np]
TPL_RATE = {'mks_b0_terms': 1600, 'mks_b0_unknown': 1620, 'mks_b0_product': 1620, 'mks_b0_indep': 1660, 'mks_b0_np': 1720}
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
