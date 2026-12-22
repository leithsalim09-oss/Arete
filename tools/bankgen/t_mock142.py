"""Maths mock bank: 1.4.2 Sigma notation (22 Dec 2026).
All six real 1.4.2 questions (2018 P2 Q4, 2019 P2 Q8, 2020 Nov P1 Q13, 2022 P2 Q3, 2023 P2 Q2, 2024 P2 Q4) are twinned
in 1.4.1, 1.4.4, 1.6.3 or the spec-fill pack, so this topic is spec 4.3 fill (docs/maths-spec-coverage.md):
"understand and use sigma notation for sums of series", including Σ 1 = n. Layout follows the real sigma parts
(short, 2 to 4 marks, often "(a) ... (b) hence"):
- an arithmetic sum in sigma form, from r = 1 or from a later r;
- a geometric sum in sigma form, from r = 1 or from a later r, to a given accuracy or exactly;
- a mixed sum Σ (pr + q + c·k^r), split using Σ 1 = n;
- writing a listed series in sigma notation, then evaluating it;
- an unknown upper limit n from the value of an arithmetic sum (quadratic);
- an infinite geometric sum in sigma form with an unknown ratio.
Every sum is checked by adding the terms one by one with exact Fractions."""
from fractions import Fraction as Fr
from core import Q, text_key

T = '1.4.2 Sigma notation'
EV, APGP, WR = 'Evaluating sums', 'Sigma with AP and GP', 'Writing in sigma notation'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)


def lin(p, q, v='r'):
    """p r + q as text"""
    a = ('' if p == 1 else '-' if p == -1 else str(p)) + v
    if q == 0: return a
    return '%s %s %d' % (a, '+' if q > 0 else '-', abs(q))


def SIG(lo, hi, body):
    return 'Σ_(r = %s)^(%s) %s' % (lo, hi, body)


def brute(f, lo, hi):
    return sum(Fr(f(r)) for r in range(lo, hi + 1))


# ---------------------------------------------------------------- arithmetic sums
def f_ap():
    out = []
    for p, q, lo, hi in [(3, 2, 1, 40), (5, -1, 1, 30), (4, 7, 1, 25), (2, -9, 1, 50), (7, 3, 1, 20), (6, -4, 1, 36),
                         (3, 5, 11, 40), (4, -3, 21, 60), (5, 2, 10, 35), (2, 11, 16, 45), (8, -5, 6, 25), (9, 1, 13, 30)]:
        f = lambda r, p=p, q=q: p * r + q
        S = brute(f, lo, hi)
        n = hi - lo + 1
        a, l = f(lo), f(hi)
        assert S == Fr(n, 2) * (a + l)
        body = '(%s)' % lin(p, q)
        if lo == 1:
            q_ = 'Find the value of\n%s' % SIG(1, hi, body)
            scheme = [['M1', 'recognises an arithmetic series with a = %d and d = %d (or uses Σ r = n(n + 1)/2 and Σ 1 = n)' % (a, p)],
                      ['M1', 'uses (n/2)(2a + (n - 1)d) or (n/2)(a + l) with n = %d' % n], ['A1', '%s' % F_(S)]]
            out.append(item(APGP, 1600, q_, scheme=scheme, source='Spec 4.3 (sigma notation for an arithmetic sum; layout of 2018 P2 Q4(a))', tpl='mks_sig_ap',
                            expl='The terms are %d, %d, %d, ..., %d: arithmetic with d = %d and %d terms. Sum = (%d/2)(%d + %d) = %s.' % (a, f(lo + 1), f(lo + 2), l, p, n, n, a, l, F_(S))))
        else:
            q_ = 'Find the value of\n%s' % SIG(lo, hi, body)
            scheme = [['B1', 'first term %d (r = %d), last term %d, number of terms %d' % (a, lo, l, n)],
                      ['M1', 'uses (n/2)(a + l), or Σ_(r = 1)^(%d) - Σ_(r = 1)^(%d)' % (hi, lo - 1)], ['A1', '%s' % F_(S)]]
            out.append(item(APGP, 1620, q_, scheme=scheme, source='Spec 4.3 (sigma notation not starting at r = 1; layout of 2018 P2 Q4(a))', tpl='mks_sig_ap_lo',
                            expl='From r = %d to r = %d there are %d terms (not %d). First term %d, last term %d, so the sum is (%d/2)(%d + %d) = %s.' % (lo, hi, n, hi, a, l, n, a, l, F_(S))))
    return out


# ---------------------------------------------------------------- geometric sums
def f_gp():
    out = []
    for c, k, lo, hi in [(3, 2, 1, 10), (5, 3, 1, 8), (2, 2, 4, 15), (4, 3, 2, 9), (7, 2, 0, 11), (6, Fr(1, 2), 1, 10),
                         (81, Fr(2, 3), 1, 8), (10, Fr(4, 5), 1, 12), (2, 5, 3, 7), (100, Fr(9, 10), 1, 20), (3, 4, 2, 8), (48, Fr(1, 2), 3, 12)]:
        k = Fr(k)
        f = lambda r, c=c, k=k: c * k ** r
        S = brute(f, lo, hi)
        n = hi - lo + 1
        a = f(lo)
        assert S == a * (1 - k ** n) / (1 - k)
        ks = F_(k) if k.denominator == 1 else '(%s)' % F_(k)
        body = ('%d^r' % k if c == 1 else '%d(%d^r)' % (c, k)) if k.denominator == 1 else '%s%s^r' % (c, ks)
        exact = S.denominator == 1 or S.denominator < 10 ** 4
        ask = 'giving your answer as an exact fraction' if S.denominator != 1 else ''
        if S.denominator != 1 and S.denominator > 10 ** 5:
            ask = 'giving your answer to 3 significant figures'
            ans = '%.3g' % float(S)
            if 'e' in ans: continue
        else:
            ans = F_(S)
        q_ = 'Find the value of\n%s%s' % (SIG(lo, hi, body), ('\n' + ask) if ask else '')
        scheme = [['B1', 'geometric: first term %s (r = %d), common ratio %s, %d terms' % (F_(a), lo, F_(k), n)],
                  ['M1', 'uses a(1 - k^n)/(1 - k) with their a, k and n = %d' % n], ['A1', '%s' % ans]]
        rate = 1620 if lo == 1 else 1640
        out.append(item(APGP, rate, q_, scheme=scheme, source='Spec 4.3 (sigma notation for a geometric sum; layout of 2019 P2 Q8(a))', tpl='mks_sig_gp' if lo == 1 else 'mks_sig_gp_lo',
                        expl='Write out the first terms: %s, %s, %s, ... This is geometric with ratio %s and %d terms (r = %d to %d), so the sum is %s(1 - %s^%d)/(1 - %s) = %s.' % (
                            F_(f(lo)), F_(f(lo + 1)), F_(f(lo + 2)), F_(k), n, lo, hi, F_(a), F_(k), n, F_(k), ans)))
    return out


# ---------------------------------------------------------------- mixed sum: (pr + q) + c k^r, using Σ 1 = n
def f_mixed():
    out = []
    for p, q, c, k, n in [(2, 1, 3, 2, 10), (4, -3, 1, 3, 8), (6, 0, 5, 2, 12), (1, 5, 2, 3, 7), (3, -2, 4, 2, 9), (8, 1, 1, 5, 6),
                          (5, 4, 3, 2, 11), (2, -7, 2, 3, 10)]:
        f = lambda r: p * r + q + c * k ** r
        S = brute(f, 1, n)
        SA = brute(lambda r: p * r + q, 1, n)
        SG = brute(lambda r: c * k ** r, 1, n)
        assert S == SA + SG
        gpart = ('%d^r' % k) if c == 1 else '%d(%d^r)' % (c, k)
        body = '(%s + %s)' % (lin(p, q), gpart)
        q_ = 'Show that\n%s = %s' % (SIG(1, n, body), F_(S))
        scheme = [['M1', 'splits into %s and %s' % (SIG(1, n, '(%s)' % lin(p, q)), SIG(1, n, gpart))],
                  ['M1', 'arithmetic part: %s%s = %s' % ('%d × %d(%d)/2' % (p, n, n + 1) if p != 1 else '%d(%d)/2' % (n, n + 1), (' %s %d × %d (Σ 1 = n)' % ('+' if q > 0 else '-', abs(q), n)) if q else '', F_(SA))],
                  ['M1', 'geometric part: %d(%d^%d - 1)/(%d - 1) = %s' % (c * k, k, n, k, F_(SG))],
                  ['A1*', '%s + %s = %s cso' % (F_(SA), F_(SG), F_(S))]]
        out.append(item(EV, 1660, q_, scheme=scheme, source='Spec 4.3 (sigma of a mixed series, Σ 1 = n; layout of 2018 P2 Q4(a))', tpl='mks_sig_mixed',
                        expl='Sum each piece separately. Σ (%s) from 1 to %d = %s (the constant %d adds %d times, since Σ 1 = n). Σ %s = %s. Total %s.' % (
                            lin(p, q), n, F_(SA), q, n, gpart, F_(SG), F_(S))))
    return out


# ---------------------------------------------------------------- write a listed series in sigma notation, then evaluate
def f_write():
    out = []
    for kind, a, d, N in [('ap', 5, 3, 34), ('ap', 7, 4, 25), ('ap', 2, 5, 40), ('ap', 100, -3, 30), ('ap', 11, 6, 20), ('ap', 4, 7, 28),
                          ('gp', 3, 2, 9), ('gp', 5, 3, 7), ('gp', 2, 4, 6), ('gp', 1, 3, 10), ('gp', 6, 2, 11), ('gp', 4, 5, 6)]:
        if kind == 'ap':
            terms = [a + i * d for i in range(N)]
            p, q = d, a - d
            body = '(%s)' % lin(p, q)
            S = Fr(N, 2) * (terms[0] + terms[-1])
            rate, tpl = 1600, 'mks_sig_write_ap'
            hint = 'arithmetic: d = %d, so the rth term is %s' % (d, lin(p, q))
        else:
            terms = [a * d ** i for i in range(N)]
            body = ('%d^(r - 1)' % d) if a == 1 else '%d × %d^(r - 1)' % (a, d)
            S = Fr(a * (d ** N - 1), d - 1)
            rate, tpl = 1620, 'mks_sig_write_gp'
            hint = 'geometric: ratio %d, so the rth term is %s' % (d, body)
        assert sum(terms) == S
        lst = '%d + %d + %d + ... + %d' % (terms[0], terms[1], terms[2], terms[-1])
        q_ = 'The series\n%s\nhas %d terms.' % (lst, N)
        parts = [('Write the series using sigma notation.', [['M1', hint], ['A1', SIG(1, N, body)]]),
                 ('Find the sum of the series.', [['M1', 'uses the %s sum formula with n = %d' % ('arithmetic' if kind == 'ap' else 'geometric', N)], ['A1', '%s' % F_(S)]])]
        out.append(item(WR, rate, q_, parts=parts, source='Spec 4.3 (write a series in sigma notation; layout of 2019 P2 Q8)', tpl=tpl,
                        expl='The terms are %s; checking the last term: r = %d gives %d. So the series is %s, which sums to %s.' % (hint, N, terms[-1], SIG(1, N, body), F_(S))))
    return out


# ---------------------------------------------------------------- unknown upper limit
def f_upper():
    out = []
    for p, q, n in [(3, 1, 20), (2, 5, 24), (4, -1, 15), (5, 2, 18), (6, -3, 12), (1, 9, 30), (3, 7, 16), (8, -5, 10)]:
        S = brute(lambda r: p * r + q, 1, n)
        # p n(n + 1)/2 + q n = S -> p n^2 + (p + 2q) n - 2S = 0
        A_, B_, C_ = p, p + 2 * q, -2 * S
        disc = B_ * B_ - 4 * A_ * C_
        other = Fr(-B_, A_) - n
        assert A_ * n * n + B_ * n + C_ == 0
        body = '(%s)' % lin(p, q)
        quad = '%sn^2 %s %dn - %s = 0' % ('' if A_ == 1 else A_, '+' if B_ > 0 else '-', abs(B_), F_(-C_))
        quad = quad.replace(' + 1n', ' + n').replace(' - 1n', ' - n')
        q_ = 'Given that\n%s = %s\nwhere n is a positive integer,' % (SIG(1, 'n', body), F_(S))
        parts = [('show that %s' % quad,
                  [['M1', 'uses Σ r = n(n + 1)/2 and Σ 1 = n, or the arithmetic sum formula'], ['M1', 'forms an equation in n and clears fractions'], ['A1*', quad + ' cso']]),
                 ('Hence find the value of n.', [['M1', 'solves the quadratic'], ['A1', 'n = %d (rejecting n = %s)' % (n, F_(other))]])]
        out.append(item(EV, 1660, q_, parts=parts, source='Spec 4.3 (sigma sum with an unknown upper limit; layout of 2024 P2 Q4)', tpl='mks_sig_upper',
                        expl='Σ (%s) from 1 to n = %s + %dn = %s. Setting this equal to %s and doubling gives %s, with roots %d and %s; n must be a positive integer.' % (
                            lin(p, q), ('%dn(n + 1)/2' % p) if p != 1 else 'n(n + 1)/2', q, 'their sum', F_(S), quad, n, F_(other))))
    return out


# ---------------------------------------------------------------- infinite geometric sum with an unknown ratio
def f_inf():
    out = []
    for c, k, lo in [(8, Fr(3, 5), 0), (12, Fr(1, 4), 0), (6, Fr(2, 3), 1), (20, Fr(-1, 4), 0), (9, Fr(1, 3), 1), (15, Fr(-2, 3), 0),
                     (10, Fr(3, 4), 1), (4, Fr(4, 5), 0)]:
        a = c * k ** lo
        Sinf = a / (1 - k)
        body = '%dk^r' % c
        q_ = 'Given that\n%s = %s\nfind the value of the constant k.' % (SIG(lo, '∞', body), F_(Sinf))
        if lo == 0:
            eq = '%d/(1 - k) = %s' % (c, F_(Sinf))
        else:
            eq = '%dk/(1 - k) = %s' % (c, F_(Sinf))
        scheme = [['B1', 'first term %s' % ('%d (r = 0)' % c if lo == 0 else '%dk (r = 1)' % c)], ['M1', 'uses a/(1 - k): %s' % eq],
                  ['A1', 'k = %s (and |k| < 1, so the sum converges)' % F_(k)]]
        out.append(item(APGP, 1640, q_, scheme=scheme, source='Spec 4.3 (sigma notation for a sum to infinity; layout of 2019 P2 Q8(a))', tpl='mks_sig_inf',
                        expl='The sum starts at r = %d, so the first term is %s and the ratio is k. %s gives k = %s, which has |k| < 1 as needed.' % (lo, '%d' % c if lo == 0 else '%dk' % c, eq, F_(k))))
    return out


FAMILIES = [f_ap, f_gp, f_mixed, f_write, f_upper, f_inf]
TPL_RATE = {'mks_sig_ap': 1600, 'mks_sig_ap_lo': 1620, 'mks_sig_gp': 1620, 'mks_sig_gp_lo': 1640, 'mks_sig_mixed': 1660,
            'mks_sig_write_ap': 1600, 'mks_sig_write_gp': 1620, 'mks_sig_upper': 1660, 'mks_sig_inf': 1640}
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
