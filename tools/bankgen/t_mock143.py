"""Maths mock bank: 1.4.3 Arithmetic series (22 Dec 2026).
Twins of the four real 1.4.3 questions not twinned elsewhere: 2021 Nov P2 Q1 (first term and a later term: d, then a
long sum), 2022 P1 Q13 (prove the sum formula, then a savings context leading to a quadratic in n with a root rejected),
2024 P2 Q2 (a loan repaid in decreasing amounts: the 12th payment, the quadratic in N, choose N) and 2025 P1 Q3 (first
three terms in k). 2020 Nov P1 Q5 is twinned in 1.4.4 and 2023 P2 Q8 in 1.5.5.
Spec 4.4 fill (docs/maths-spec-coverage.md): the least n for a sum to pass a value, the first negative term, and sums
of multiples between two bounds. Every value is exact (Fractions) and checked by adding the terms one by one."""
import math
import re
from fractions import Fraction as Fr
from sympy import symbols, solve, Rational as Q_, expand, Poly, S
from core import Q, text_key
from t_mock184 import fr, poly_txt

n, k = symbols('n k')
T = '1.4.3 Arithmetic series'
NTH, SUM, CTX = 'nth term', 'Sum of terms', 'Problems in context'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    fx = lambda t: re.sub(r'(?<![_\d.^])(\d+) ([nkN])\b', r'\1\2', t)
    q = fx(q); expl = fx(expl)
    parts = [(fx(a), [[c, fx(d)] for c, d in b]) for a, b in parts] if parts else parts
    if scheme: scheme = [[c, fx(d)] for c, d in scheme]
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)


def D(v):
    """decimal text for money and decimals"""
    v = Fr(v)
    if v.denominator == 1: return str(v.numerator)
    f = float(v)
    s = ('%.2f' % f).rstrip('0').rstrip('.')
    assert Fr(s) == v, v
    return s


def M(v):
    """money: whole pounds or 2 dp"""
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else '%.2f' % float(v)


def S_(a, d, m):
    return Fr(m, 2) * (2 * Fr(a) + (m - 1) * Fr(d))


def brute(a, d, m):
    return sum(Fr(a) + i * Fr(d) for i in range(m))


# ---------------------------------------------------------------- 2021 Nov P2 Q1
def f_basic():
    out = []
    for a, m, Tm, N in [(12, 31, 18, 400), (20, 41, 30, 300), (5, 16, 11, 200), (30, 26, 20, 250), (8, 51, 23, 600), (40, 11, 36, 150), (3, 21, 13, 120), (25, 61, 40, 360),
                        (-6, 13, 0, 100), (50, 17, 42, 80)]:
        if (a, m, Tm) == (16, 21, 24): continue
        d = Fr(Tm - a, m - 1)
        tot = S_(a, d, N)
        assert tot == brute(a, d, N)
        q_ = 'An arithmetic sequence has first term %d and %s term %d.' % (a, ordinal(m), Tm)
        parts = [('Find the common difference of the sequence.', [['M1', '%d + %dd = %d' % (a, m - 1, Tm)], ['A1', 'd = %s' % D(d)]]),
                 ('Find the sum of the first %d terms of the sequence.' % N, [['M1', 'S_%d = (%d/2)(2 × %d + %d × %s)' % (N, N, a, N - 1, D(d))], ['A1', '%s' % D(tot)]])]
        out.append(item(SUM, 1600, q_, parts=parts, source='2021 Nov P2 Q1', tpl='mk143_basic',
                        expl='The %s term is a + %dd, so %dd = %d and d = %s. S_n = (n/2)(2a + (n - 1)d) gives S_%d = %s.' % (ordinal(m), m - 1, m - 1, Tm - a, D(d), N, D(tot))))
    return out


def ordinal(m):
    return '%d%s' % (m, 'th' if 10 <= m % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(m % 10, 'th'))


# ---------------------------------------------------------------- 2022 P1 Q13
def quad_for(a, d, total):
    """n/2(2a + (n - 1)d) = total -> integer quadratic in n; returns (coeffs, roots)"""
    e = expand(n * (2 * Q_(a) + (n - 1) * Q_(d)) - 2 * Q_(total))
    P = Poly(e, n)
    cf = P.all_coeffs()
    lcm = 1
    for c in cf: lcm = lcm * S(c).q // math.gcd(lcm, S(c).q)
    cf = [c * lcm for c in cf]
    g = math.gcd(*[int(abs(c)) for c in cf if c != 0]); cf = [c / g for c in cf]
    if cf[0] < 0: cf = [-c for c in cf]
    rts = sorted([r for r in solve(P.as_expr(), n) if r.is_real], key=float)
    return cf, rts


def f_proof():
    out = []
    names = ['Amira', 'Ben', 'Chloe', 'Dev', 'Ella', 'Finn', 'Grace', 'Hari', 'Isla', 'Jonah']
    for i, (a, d, n1) in enumerate([(Fr(12), Fr(-4, 5), 10), (Fr(15), Fr(-1), 9), (Fr(9), Fr(-3, 5), 11), (Fr(20), Fr(-3, 2), 8), (Fr(8), Fr(-1, 2), 12),
                                    (Fr(14), Fr(-6, 5), 10), (Fr(18), Fr(-2), 7), (Fr(11), Fr(-1, 2), 12), (Fr(25), Fr(-5, 2), 8), (Fr(6), Fr(-2, 5), 10)]):
        total = S_(a, d, n1)
        if total.denominator != 1: print('skip proof frac', a, d); continue
        total = int(total)
        cf, rts = quad_for(a, d, total)
        if len(rts) != 2 or not all(r.is_integer and r > 0 for r in rts): print('skip proof', a, d, total); continue
        n1, n2 = int(rts[0]), int(rts[1])
        assert S_(a, d, n1) == total == S_(a, d, n2) == brute(a, d, n1)
        last_ok = a + (n1 - 1) * d
        neg = a + (n2 - 1) * d
        if not (last_ok > 0 and neg < 0): print('skip proof sign', a, d); continue
        qt = poly_txt([(cf[0], 'n^2'), (cf[1], 'n'), (cf[2], '')]) + ' = 0'
        nm = names[i]
        q_ = 'In this question you must show all stages of your working.'
        parts = [('Prove that the sum of the first n terms of an arithmetic series is given by the formula\nS_n = (n/2)[2a + (n - 1)d]\nwhere a is the first term of the series and d is the common difference.',
                  [['M1', 'writes S_n = a + (a + d) + ... + (a + (n - 1)d) forwards and backwards'], ['dM1', 'adds to get 2S_n = n[2a + (n - 1)d]'], ['A1*', 'divides by 2, with a conclusion']]),
                 (('%s is saving money to buy a gift costing £%d.\n%s saves £%s in week 1, £%s in week 2, £%s in week 3, and so on, so that the amounts saved each week form an arithmetic sequence.\n'
                   'Given that %s takes n weeks to save exactly £%d, show that\n%s') % (nm, total, nm, M(a), M(a + d), M(a + 2 * d), nm, total, qt),
                  [['M1', 'S_n with a = %s and d = %s set equal to %d' % (D(a), D(d), total)], ['A1*', qt]]),
                 ('Solve the equation in part (b).', [['B1', 'n = %d or n = %d' % (n1, n2)]]),
                 ('Hence state the number of weeks %s takes to save £%d, giving a brief reason for your answer.' % (nm, total),
                  [['B1', '%d weeks: n = %d would need negative weekly amounts (week %d would be -£%s)' % (n1, n2, n2, M(-neg))]])]
        out.append(item('Proving the sum formula', 1660, q_, parts=parts, source='2022 P1 Q13', tpl='mk143_proof',
                        expl='Write the series forwards and backwards and add: each pair sums to 2a + (n - 1)d. For the savings, (n/2)(2 × %s + (n - 1)(%s)) = %d rearranges to %s, so n = %d or %d. At n = %d the weekly amount would be £%s, which is impossible, so it takes %d weeks.' % (
                            D(a), D(d), total, qt, n1, n2, n2, D(neg), n1)))
    return out


# ---------------------------------------------------------------- 2024 P2 Q2
def f_loan():
    out = []
    names = ['Kai', 'Lena', 'Maya', 'Noah', 'Olu', 'Priya', 'Quinn', 'Rosa', 'Sami', 'Tara']
    for i, (a, d, n1, m) in enumerate([(300, -10, 20, 10), (280, -8, 25, 15), (500, -20, 15, 12), (250, -10, 16, 9), (400, -16, 18, 8), (200, -10, 12, 6), (600, -25, 16, 11),
                                       (150, -5, 20, 14), (450, -15, 21, 10), (330, -12, 18, 7)]):
        L = int(S_(a, d, n1))
        cf, rts = quad_for(a, d, L)
        if len(rts) != 2 or not all(r.is_integer and r > 0 for r in rts): print('skip loan', L, a, d); continue
        n1, n2 = int(rts[0]), int(rts[1])
        if a + (n2 - 1) * d >= 0 or a + (n1 - 1) * d <= 0: print('skip loan sign', L); continue
        assert brute(a, d, n1) == L
        qt = poly_txt([(cf[0], 'N^2'), (cf[1], 'N'), (cf[2], '')]) + ' = 0'
        Tm = a + (m - 1) * d
        nm = names[i]
        q_ = ('%s takes out an interest-free loan of £%d.\n%s repays the loan by making monthly payments of £%d in month 1, £%d in month 2, £%d in month 3, and so on, so that the amounts repaid each month form an arithmetic sequence.') % (
            nm, L, nm, a, a + d, a + 2 * d)
        parts = [('Show that %s repays £%d in month %d.' % (nm, Tm, m), [['B1*', '%d + %d × (%d) = %d' % (a, m - 1, d, Tm)]]),
                 ('Given that %s repays the loan exactly after N months, show that\n%s' % (nm, qt), [['M1', '(N/2)(2 × %d + (N - 1)(%d)) = %d' % (a, d, L)], ['A1*', qt]]),
                 ('Hence find the value of N.', [['M1', 'solves: N = %d or N = %d' % (n1, n2)], ['A1', 'N = %d, as N = %d would need negative payments' % (n1, n2)]])]
        out.append(item(CTX, 1640, q_, parts=parts, source='2024 P2 Q2', tpl='mk143_loan',
                        expl='Month %d: %d + %d(%d) = %d. The total repaid after N months is (N/2)(%d + (N - 1)(%d)) = %d, which gives %s. The roots are %d and %d; by month %d the payment would be £%d, so N = %d.' % (
                            m, a, m - 1, d, Tm, 2 * a, d, L, qt, n1, n2, n2, a + (n2 - 1) * d, n1)))
    return out


# ---------------------------------------------------------------- 2025 P1 Q3
def f_k():
    out = []
    for (p1, q1), mid, (p3, q3), N in [((4, 0), 12, (2, 0), 40), ((5, 0), 8, (3, 0), 30), ((2, 1), 11, (1, 4), 60), ((3, 0), 15, (5, 0), 25), ((7, 0), 18, (1, 0), 45),
                                         ((2, 3), 13, (4, -1), 50), ((6, 0), 4, (2, 0), 35), ((3, 2), 20, (1, 8), 40), ((5, 0), 21, (9, 0), 20), ((1, 5), 9, (3, -1), 55), ((3, 1), 16, (1, 3), 45), ((8, 0), 30, (2, 0), 25), ((2, -1), 7, (4, 1), 30), ((5, 0), 12, (1, 0), 60)]:
        if len(out) >= 10: break
        if ((p1, q1), mid, (p3, q3)) == ((6, 0), 10, (2, 0)): continue
        kv = solve((mid - (p1 * k + q1)) - ((p3 * k + q3) - mid), k)
        if len(kv) != 1: continue
        kv = kv[0]
        a = p1 * kv + q1; d = mid - a
        assert p3 * kv + q3 - mid == d
        if d == 0 or not kv.is_integer: continue
        tot = S_(Fr(str(a)), Fr(str(d)), N)
        t1 = poly_txt([(p1, 'k'), (q1, '')]); t3 = poly_txt([(p3, 'k'), (q3, '')])
        q_ = 'The first three terms of an arithmetic sequence are\n%s,   %d,   %s\nwhere k is a constant.' % (t1, mid, t3)
        parts = [('Find the value of k.', [['M1', '%d - (%s) = (%s) - %d' % (mid, t1, t3, mid)], ['A1', 'k = %s' % fr(kv)]]),
                 ('Hence find the value of the sum of the first %d terms of this sequence.' % N, [['M1', 'a = %s and d = %s' % (fr(a), fr(d))], ['dM1', 'S_%d = (%d/2)(2a + %dd)' % (N, N, N - 1)], ['A1', F(tot)]])]
        out.append(item(SUM, 1620, q_, parts=parts, source='2025 P1 Q3', tpl='mk143_k',
                        expl='Equal differences: %d - (%s) = (%s) - %d gives k = %s. Then a = %s, d = %s and S_%d = (%d/2)(2(%s) + %d(%s)) = %s.' % (
                            mid, t1, t3, mid, fr(kv), fr(a), fr(d), N, N, fr(a), N - 1, fr(d), F(tot))))
    return out


# ---------------------------------------------------------------- spec 4.4: least n, first negative term, multiples
def f_least():
    out = []
    for a, d, X in [(5, 3, 1000), (2, 4, 2500), (7, 2, 800), (10, 5, 3000), (3, 6, 1800), (1, 7, 4000), (12, 3, 1500), (4, 9, 5000)]:
        m = 1
        while S_(a, d, m) <= X: m += 1
        assert S_(a, d, m) > X >= S_(a, d, m - 1)
        cf, _ = quad_for(a, d, X)
        ineq = poly_txt([(cf[0], 'n^2'), (cf[1], 'n'), (cf[2], '')]) + ' > 0'
        q_ = 'An arithmetic series has first term %d and common difference %d.' % (a, d)
        parts = [('Show that the sum of the first n terms of the series is greater than %d when\n%s' % (X, ineq), [['M1', '(n/2)(%d + %d(n - 1)) > %d' % (2 * a, d, X)], ['A1*', ineq]]),
                 ('Hence find the least value of n for which the sum of the first n terms is greater than %d.' % X,
                  [['M1', 'solves the quadratic: the positive root is %.2f' % float(max(solve(sum(c * n ** (2 - j) for j, c in enumerate(cf)), n)))], ['A1', 'n = %d' % m]])]
        out.append(item(SUM, 1640, q_, parts=parts, source='Spec 4.4 (sum to n terms with an inequality; layout of 2022 P1 Q13)', tpl='mks_ap_least',
                        expl='(n/2)(2 × %d + (n - 1) × %d) > %d rearranges to %s. The positive root is about %.2f, so the least whole n is %d (check: S_%d = %s, S_%d = %s).' % (
                            a, d, X, ineq, float(max(solve(sum(c * n ** (2 - j) for j, c in enumerate(cf)), n))), m, m - 1, F(S_(a, d, m - 1)), m, F(S_(a, d, m)))))
    return out


def f_multiples():
    out = []
    for m_, lo, hi in [(7, 100, 500), (6, 200, 800), (9, 50, 600), (8, 300, 1000), (11, 100, 1000), (12, 150, 900), (13, 200, 700), (4, 1000, 2000)]:
        first = ((lo // m_) + 1) * m_ if lo % m_ else lo
        last = (hi // m_) * m_
        cnt = (last - first) // m_ + 1
        tot = S_(first, m_, cnt)
        assert tot == sum(v for v in range(lo, hi + 1) if v % m_ == 0)
        q_ = 'Find the sum of all the multiples of %d between %d and %d.' % (m_, lo, hi)
        sch = [['B1', 'first term %d and last term %d' % (first, last)], ['M1', 'number of terms: (%d - %d)/%d + 1 = %d' % (last, first, m_, cnt)], ['M1', 'S = (%d/2)(%d + %d)' % (cnt, first, last)], ['A1', str(tot)]]
        out.append(item(SUM, 1600, q_, scheme=sch, source='Spec 4.4 (arithmetic series from a description; layout of 2021 Nov P2 Q1)', tpl='mks_ap_multiples',
                        expl='The multiples run %d, %d, ..., %d: an arithmetic series with d = %d and %d terms, so the sum is (%d/2)(%d + %d) = %s.' % (first, first + m_, last, m_, cnt, cnt, first, last, tot)))
    return out


FAMILIES = [f_basic, f_proof, f_loan, f_k, f_least, f_multiples]
TPL_RATE = {'mk143_basic': 1600, 'mk143_proof': 1660, 'mk143_loan': 1640, 'mk143_k': 1620, 'mks_ap_least': 1640, 'mks_ap_multiples': 1600}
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
