"""Maths mock bank: 1.4.1 Sequences (22 Dec 2026).
Twins of every real 9MA0 sequence question: 2018 P2 Q4 (sigma of constant + linear + geometric; a reciprocal period-2
sequence), 2020 Nov P1 Q13 (rational recurrence with k, periodic of order 3, sum with leftover terms), 2021 Nov P1 Q3
(recurrence with k, a given linear combination of terms, integer root), 2022 P2 Q3 (a_(n+1) = s - a_n, periodic,
sum of an odd number of terms), 2023 P2 Q2 (u_(n+1) = u_n + p cos(nπ/2) - q(-1)^n, order 4) and 2024 P2 Q4
(u_(n+1) = ku_n - c, u_3 given, quadratic in k). Spec 4.4 fill (docs/maths-spec-coverage.md): increasing and
decreasing sequences from u_n, with the limit. Every term and sum is computed exactly (fractions, sympy)."""
import math
import re
from fractions import Fraction as Fr
from sympy import Rational as Q_, symbols, solve, simplify, expand, Poly, nsimplify, cos, pi, together, factor, numer, denom, limit, oo
from core import Q, text_key
from t_mock184 import fr, co, poly_txt

k, n = symbols('k n')
T = '1.4.1 Sequences'
INC, REC, NTH = 'Increasing, decreasing and periodic', 'Recurrence relations', 'nth term'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    fx = lambda t: re.sub(r'(?<![_\d.])(\d+) ([kn])\b', r'\1\2', t)
    q = fx(q); expl = fx(expl)
    parts = [(fx(a), [[c, fx(d)] for c, d in b]) for a, b in parts] if parts else parts
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)


def run(f, u1, m):
    us = [u1]
    for i in range(1, m): us.append(f(us[-1], i))
    return us


# ---------------------------------------------------------------- 2018 P2 Q4
def f_mixed():
    out = []
    for a, b, c, N, p, q2, M in [(2, 3, 2, 12, 3, 4, 60), (4, 2, 3, 10, 2, 5, 80), (5, 4, 2, 14, 4, 7, 50), (1, 6, 3, 8, 5, 3, 90),
                                  (3, 7, 2, 15, 3, 8, 70), (6, 1, 3, 9, 7, 2, 40), (2, 5, 2, 18, 5, 6, 100), (4, 3, 3, 11, 3, 10, 120)]:
        S = sum(a + b * r + c ** r for r in range(1, N + 1))
        part = (a * N, b * N * (N + 1) // 2, (c ** (N + 1) - c) // (c - 1))
        assert sum(part) == S
        u1 = Fr(p, q2)
        us = run(lambda u, i: 1 / u, u1, M)
        tot = sum(us)
        assert tot == Fr(M, 2) * (u1 + 1 / u1)
        q_ = ''
        parts = [('Show that\nΣ_(r = 1)^(%d) (%d + %dr + %d^r) = %d' % (N, a, b, c, S),
                  [['M1', 'splits into three sums'], ['B1', 'Σ %d = %d' % (a, part[0])], ['B1', 'Σ %dr = %d' % (b, part[1])], ['A1*', 'Σ %d^r = %d and total %d' % (c, part[2], S)]]),
                 ('A sequence u_1, u_2, u_3, ... is defined by\nu_(n + 1) = 1/u_n,   u_1 = %s\nFind the exact value of\nΣ_(r = 1)^(%d) u_r' % (F(u1), M),
                  [['M1', 'sees the terms alternate: %s, %s, %s, ...' % (F(u1), F(1 / u1), F(u1))], ['M1', '%d × (%s + %s)' % (M // 2, F(u1), F(1 / u1))], ['A1', F(tot)]])]
        out.append(item(REC, 1640, 'In this question you must show all stages of your working.', parts=parts, source='2018 P2 Q4', tpl='mk141_mixed',
                        expl='Split the sum: %d × %d = %d, %d × %d(%d)/2 = %d and the geometric part %d(%d^%d - 1)/(%d - 1) = %d, total %d. The second sequence goes %s, %s, %s, ..., so %d terms make %d pairs: %d × %s = %s.' % (
                            a, N, part[0], b, N, N + 1, part[1], c, c, N, c, part[2], S, F(u1), F(1 / u1), F(u1), M, M // 2, M // 2, F(u1 + 1 / u1), F(tot))))
    return out


# ---------------------------------------------------------------- 2020 Nov P1 Q13
def f_order3():
    out = []
    for c, d, N in [(3, 6, 50), (6, 3, 100), (4, 2, 61), (2, 4, 70), (6, 6, 41), (8, 4, 89), (3, 3, 65), (5, 5, 52), (4, 4, 83), (6, 2, 35)]:
        a2 = k * (d + c) / d
        a3 = k * (a2 + c) / a2
        a4 = k * (a3 + c) / a3
        P = Poly(numer(together(a4 - d)), k)
        ks = [r_ for r_ in solve(P.as_expr(), k) if r_ != 0]
        bad = Q_(d * d, d + c)
        good = [r_ for r_ in ks if r_ != bad]
        assert bad in ks and len(good) == 1 and good[0].is_rational
        kv = good[0]
        qp = Poly(expand((k - bad) * (k - kv) * bad.q), k)
        cf = qp.all_coeffs()
        qt = poly_txt([(cf[0], 'k^2'), (cf[1], 'k'), (cf[2], '')]) + ' = 0'
        assert simplify(P.as_expr() / qp.as_expr()).is_polynomial(k)
        seq = [Q_(d)]
        for _ in range(5): seq.append(kv * (seq[-1] + c) / seq[-1])
        assert seq[3] == seq[0] and seq[1] != seq[0] and seq[2] != seq[0]
        tot = (N // 3) * sum(seq[:3]) + sum(seq[:N % 3])
        a2t = fr(Q_(d + c, d)) + 'k' if Q_(d + c, d) != 1 else 'k'
        q_ = 'A sequence a_1, a_2, a_3, ... is defined by\na_1 = %d\na_(n + 1) = k(a_n + %d)/a_n,   n ∈ ℕ\nwhere k is a constant.\nGiven that the sequence is a periodic sequence of order 3,' % (d, c)
        parts = [('show that\n%s' % qt, [['M1', 'a_2 = %s and a_3 in terms of k' % a2t], ['M1', 'sets a_4 = %d and clears the fractions' % d], ['A1*', '%s cso' % qt]]),
                 ('explain why k ≠ %s' % fr(bad), [['B1', 'k = %s gives a_2 = %d = a_1, a constant sequence (order 1, not 3)' % (fr(bad), d)]]),
                 ('find the value of\nΣ_(r = 1)^(%d) a_r' % N, [['M1', 'k = %s and the terms %s, %s, %s repeat' % (fr(kv), fr(seq[0]), fr(seq[1]), fr(seq[2]))],
                                                            ['dM1', '%d × (%s) + %s' % (N // 3, fr(sum(seq[:3])), ' + '.join('a_%d' % (i + 1) for i in range(N % 3)))], ['A1', fr(tot)]])]
        out.append(item(INC, 1760, q_, parts=parts, source='2020 Nov P1 Q13', tpl='mk141_order3',
                        expl='a_2 = %s and a_3 = k(a_2 + %d)/a_2. Setting a_4 = %d and clearing fractions leaves %s, with roots %s and %s. k = %s makes every term %d (order 1), so k = %s and the terms cycle %s, %s, %s. %d = 3 × %d + %d, so the sum is %d × %s + %s = %s.' % (
                            a2t, c, d, qt, fr(bad), fr(kv), fr(bad), d, fr(kv), fr(seq[0]), fr(seq[1]), fr(seq[2]), N, N // 3, N % 3, N // 3, fr(sum(seq[:3])), fr(sum(seq[:N % 3])), fr(tot))))
    return out


# ---------------------------------------------------------------- 2021 Nov P1 Q3
def f_quadk():
    out = []
    found = 0
    for c in (12, 18, 20, 24, 30, 36):
        for d in (1, 2, 3, 4, 6):
            for w in ((1, 2, 1), (2, 1, 1), (1, 1, 2), (1, 3, 1)):
                if found >= 10: break
                if c % d: continue
                u1 = Q_(d)
                u2 = k - Q_(c, d)
                u3 = k - c / u2
                expr = together(w[0] * u1 + w[1] * u2 + w[2] * u3)
                P = Poly(numer(expr), k)
                if P.degree() != 2: continue
                rts = solve(P.as_expr(), k)
                ints = [r_ for r_ in rts if r_.is_integer]
                others = [r_ for r_ in rts if r_.is_rational and not r_.is_integer]
                if len(ints) != 1 or len(others) != 1: continue
                kv = ints[0]
                if kv - Q_(c, d) == 0: continue
                u3v = u3.subs(k, kv)
                if (c, d, w) == (24, 2, (1, 2, 1)): continue  # the real question
                cf = P.all_coeffs()
                g = math.gcd(*[int(abs(x_)) for x_ in cf if x_ != 0])
                cf = [x_ / g for x_ in cf]
                if cf[0] < 0: cf = [-x_ for x_ in cf]
                qt = poly_txt([(cf[0], 'k^2'), (cf[1], 'k'), (cf[2], '')]) + ' = 0'
                comb = ' + '.join(('%su_%d' % ('' if wi == 1 else wi, i + 1)) for i, wi in enumerate(w))
                q_ = 'A sequence of terms u_1, u_2, u_3, ... is defined by\nu_1 = %d\nu_(n + 1) = k - %d/u_n\nwhere k is an integer.\nGiven that\n%s = 0' % (d, c, comb)
                parts = [('show that\n%s' % qt, [['M1', 'u_2 = %s and u_3 = k - %d/(%s)' % (poly_txt([(1, 'k'), (-Q_(c, d), '')]), c, poly_txt([(1, 'k'), (-Q_(c, d), '')]))],
                                                ['dM1', 'substitutes into %s = 0 and clears the fraction' % comb], ['A1*', qt]]),
                         ('Find the value of k, giving a reason for your answer.', [['M1', 'solves: k = %s or k = %s' % (fr(ints[0]), fr(others[0]))], ['A1', 'k = %s because k is an integer' % fr(kv)]]),
                         ('Find the value of u_3', [['B1', 'u_3 = %s' % fr(u3v)]])]
                out.append(item(REC, 1660, q_, parts=parts, source='2021 Nov P1 Q3', tpl='mk141_quadk',
                                expl='u_2 = k - %s and u_3 = k - %d/(k - %s). Substituting and multiplying by (k - %s) gives %s, with roots %s and %s; k is an integer so k = %s, and then u_3 = %s.' % (
                                    fr(Q_(c, d)), c, fr(Q_(c, d)), fr(Q_(c, d)), qt, fr(ints[0]), fr(others[0]), fr(kv), fr(u3v))))
                found += 1
    return out


# ---------------------------------------------------------------- 2022 P2 Q3
def f_period2():
    out = []
    for a1, s, N in [(4, 10, 75), (2, 9, 51), (7, 12, 99), (5, 6, 45), (-3, 4, 61), (11, 15, 83), (6, 1, 37), (3, 13, 101), (9, 5, 67), (-2, 8, 55)]:
        us = run(lambda u, i: s - u, a1, N)
        tot = sum(us)
        assert tot == (N // 2) * s + a1
        q_ = 'A sequence a_1, a_2, a_3, ... is defined by\na_1 = %d\na_(n + 1) = %d - a_n,   n ∈ ℕ' % (a1, s) if s != 1 else 'A sequence a_1, a_2, a_3, ... is defined by\na_1 = %d\na_(n + 1) = 1 - a_n,   n ∈ ℕ' % a1
        parts = [('(i) Show that this sequence is periodic.\n(ii) State the order of this sequence.', [['B1', 'a_2 = %d, a_3 = %d = a_1, so it repeats' % (us[1], us[2])], ['B1', 'order 2']]),
                 ('Find\nΣ_(n = 1)^(%d) a_n' % N, [['M1', '%d pairs of (%d + %d) plus a_1' % (N // 2, us[0], us[1])], ['A1', '%d' % tot]])]
        out.append(item(INC, 1600, q_, parts=parts, source='2022 P2 Q3', tpl='mk141_period2',
                        expl='The terms go %d, %d, %d, ..., so the sequence is periodic with order 2. Each pair sums to %d; %d terms are %d pairs plus one more %d: %d.' % (
                            us[0], us[1], us[2], s, N, N // 2, a1, tot)))
    return out


# ---------------------------------------------------------------- 2023 P2 Q2
def f_trig():
    out = []
    for p, q, u1, N in [(5, 3, 20, 25), (4, 2, 15, 30), (6, 4, 28, 27), (3, 5, 40, 22), (8, 3, 12, 33), (2, 6, 30, 26), (7, 2, 18, 41), (9, 4, 50, 23)]:
        cs = [0, -1, 0, 1]  # cos(nπ/2) for n = 1, 2, 3, 4
        f = lambda u, i: u + p * cs[(i - 1) % 4] - q * (-1) ** i
        us = run(f, u1, N + 4)
        assert us[4] == us[0] and all(us[i + 4] == us[i] for i in range(N))
        assert all(abs(float(cos(i * pi / 2)) - cs[(i - 1) % 4]) < 1e-12 for i in range(1, 9))
        tot = sum(us[:N])
        q_ = 'A sequence of terms u_1, u_2, u_3, ... is defined by\nu_1 = %d\nu_(n + 1) = u_n + %d cos(nπ/2) + %d(-1)^(n + 1)' % (u1, p, q)
        # -q(-1)^n written as +q(-1)^(n+1)
        parts = [('(i) Show that u_2 = %d\n(ii) Find the value of u_3 and the value of u_4' % us[1], [['B1*', 'u_2 = %d + %d cos(π/2) + %d = %d' % (u1, p, q, us[1])], ['M1', 'attempts u_3 and u_4'], ['A1', 'u_3 = %d and u_4 = %d' % (us[2], us[3])]]),
                 ('Given that the sequence is periodic with order 4,\n(i) write down the value of u_5\n(ii) find the value of\nΣ_(r = 1)^(%d) u_r' % N,
                  [['B1', 'u_5 = %d' % us[4]], ['M1', '%d × (%d + %d + %d + %d) + %s' % (N // 4, us[0], us[1], us[2], us[3], ' + '.join('u_%d' % (i + 1) for i in range(N % 4)) or '0')], ['A1', '%d' % tot]])]
        out.append(item(INC, 1660, q_, parts=parts, source='2023 P2 Q2', tpl='mk141_trig',
                        expl='cos(nπ/2) runs 0, -1, 0, 1 and (-1)^(n + 1) runs 1, -1, 1, -1, so the terms are %d, %d, %d, %d, then %d again. %d = 4 × %d + %d, so the sum is %d × %d + %d = %d.' % (
                            us[0], us[1], us[2], us[3], us[4], N, N // 4, N % 4, N // 4, sum(us[:4]), sum(us[:N % 4]), tot)))
    return out


# ---------------------------------------------------------------- 2024 P2 Q4
def f_lin():
    out = []
    found = 0
    for c in (2, 3, 4, 5, 6, 7):
        for u1 in (2, 3, 4, 5, 6, 8):
            for u3 in (-1, -2, 1, 2, 3, -3, 4):
                if found >= 10: break
                rts = solve(k * (k * u1 - c) - c - u3, k)
                pos = [r_ for r_ in rts if r_.is_rational and r_ > 0]
                neg = [r_ for r_ in rts if r_.is_rational and r_ < 0]
                if len(pos) != 1 or len(neg) != 1: continue
                if (c, u1, u3) == (5, 6, -1): continue  # the real question
                kv = pos[0]
                us = [Q_(u1)]
                for _ in range(2): us.append(kv * us[-1] - c)
                assert us[2] == u3
                P = Poly(expand(k * (k * u1 - c) - c - u3), k)
                cf = P.all_coeffs()
                g = math.gcd(*[int(abs(x_)) for x_ in cf if x_ != 0]); cf = [x_ / g for x_ in cf]
                qt = poly_txt([(cf[0], 'k^2'), (cf[1], 'k'), (cf[2], '')]) + ' = 0'
                tot = sum(us)
                q_ = 'A sequence u_1, u_2, u_3, ... is defined by\nu_(n + 1) = ku_n - %d\nu_1 = %d\nwhere k is a positive constant.\nGiven that u_3 = %d' % (c, u1, u3)
                parts = [('show that\n%s' % qt, [['M1', 'u_2 = %dk - %d and u_3 = k(%dk - %d) - %d' % (u1, c, u1, c, c)], ['A1*', qt]]),
                         ('Hence\n(i) find the value of k\n(ii) find the value of\nΣ_(r = 1)^(3) u_r', [['M1', 'solves the quadratic'], ['A1', 'k = %s (k > 0, so reject %s)' % (fr(kv), fr(neg[0]))], ['A1', '%s' % fr(tot)]])]
                out.append(item(REC, 1640, q_, parts=parts, source='2024 P2 Q4', tpl='mk141_lin',
                                expl='u_2 = %dk - %d, u_3 = k(%dk - %d) - %d = %d gives %s, so k = %s or %s; k is positive so k = %s. Then u_2 = %s and the sum is %s + %s + %d = %s.' % (
                                    u1, c, u1, c, c, u3, qt, fr(kv), fr(neg[0]), fr(kv), fr(us[1]), fr(us[0]), fr(us[1]), u3, fr(tot))))
                found += 1
    return out


# ---------------------------------------------------------------- spec 4.4: increasing / decreasing
def f_inc():
    out = []
    for a, b, c, d in [(3, 1, 1, 2), (2, 5, 1, 1), (5, -1, 2, 1), (4, 3, 1, 3), (1, 4, 2, 1), (6, 1, 3, 2), (2, -1, 1, 4), (7, 2, 2, 3)]:
        u = (a * n + b) / (c * n + d)
        diff_ = together(u.subs(n, n + 1) - u)
        num_ = simplify(numer(diff_))
        assert num_.is_number
        inc = num_ > 0
        L = Q_(a, c)
        assert limit(u, n, oo) == L
        terms = [u.subs(n, i) for i in (1, 2, 3)]
        ut = '(%s)/(%s)' % (poly_txt([(a, 'n'), (b, '')]), poly_txt([(c, 'n'), (d, '')]))
        q_ = 'A sequence is defined by\nu_n = %s,   n >= 1' % ut
        parts = [('Find the first three terms of the sequence.', [['B1', '%s, %s, %s' % tuple(fr(t_) for t_ in terms)]]),
                 ('Show that u_(n + 1) - u_n = %s/((%s)(%s))' % (fr(num_), poly_txt([(c, 'n'), (c + d, '')]), poly_txt([(c, 'n'), (d, '')])),
                  [['M1', 'writes u_(n + 1) = (%s)/(%s) and subtracts over a common denominator' % (poly_txt([(a, 'n'), (a + b, '')]), poly_txt([(c, 'n'), (c + d, '')]))],
                   ['A1*', 'numerator simplifies to %s' % fr(num_)]]),
                 ('Hence state, with a reason, whether the sequence is increasing or decreasing, and state the limit of u_n as n → ∞',
                  [['B1', '%s, because u_(n + 1) - u_n %s 0 for all n >= 1' % ('increasing' if inc else 'decreasing', '>' if inc else '<')], ['B1', 'u_n → %s' % fr(L)]])]
        out.append(item(INC, 1620, q_, parts=parts, source='Spec 4.4 (increasing and decreasing sequences; layout of 2022 P2 Q3)', tpl='mks_seq_inc',
                        expl='The difference of consecutive terms has numerator %s and a positive denominator, so the sequence is %s. Dividing top and bottom by n shows u_n → %s.' % (
                            fr(num_), 'increasing' if inc else 'decreasing', fr(L))))
    return out


FAMILIES = [f_mixed, f_order3, f_quadk, f_period2, f_trig, f_lin, f_inc]
TPL_RATE = {'mk141_mixed': 1640, 'mk141_order3': 1760, 'mk141_quadk': 1660, 'mk141_period2': 1600, 'mk141_trig': 1660, 'mk141_lin': 1640, 'mks_seq_inc': 1620}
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
