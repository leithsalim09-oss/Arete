"""Grade fill 3 (26 Dec 2026): A questions on February mock topics that had none.
Pure topics 1.4.2, 1.4.3, 1.6.4 and 1.6.5. See t_fill1.py and docs/mock-bank/grade-fill.md."""
import math
from math import sin, cos, log, exp, log10, pi as PI
from sympy import Rational as R_, sqrt, nsimplify, S
from fillkit import Fill, NC, NG, quad, near, dp, sf, wk, br, sd, roots_of, same, fr, pfr, poly_tight as poly_txt, sgnum

F = Fill(); RATE = F.RATE; register = F.register


def co1(v, s):
    return s if v == 1 else '-' + s if v == -1 else fr(v) + s


# ================================================================ 1.4.2 Sigma notation
tele = F.kind('1.4.2 Sigma notation', 'Evaluating sums', 'fc_sig_telescope', 1790, '2019 P2 Q8')
@F.fam
def f_tele():
    out = []
    for b, c, k, A, r, s in [(3, 1, 3, 24, R_(1, 2), 3), (2, 2, 4, 54, R_(1, 3), 2), (5, 3, 2, 32, R_(1, 4), 2), (10, 1, 2, 25, R_(2, 5), 2), (3, 4, 2, 16, R_(3, 4), 3)]:
        N = (1 + c) * b ** k - c - 1; near(sum(log((n + c + 1) / (n + c), b) for n in range(1, N + 1)), k)
        T = A * r ** s / (1 - r)
        parts = [('Find the value of\nΣ_(r = %d)^(∞) %d × (%s)^r' % (s, A, fr(r)), [['M1', 'geometric series with first term %d × (%s)^%d = %s and common ratio %s' % (A, fr(r), s, fr(A * r ** s), fr(r))], ['M1', 'uses a/(1 - r) = %s ÷ %s' % (fr(A * r ** s), fr(1 - r))], ['A1', fr(T)]]),
                 ('Show that\nΣ_(n = 1)^(%d) log_%d((n + %d)/(n + %d)) = %d' % (N, b, c + 1, c, k),
                  [['M1', 'writes out terms: log_%d(%d/%d) + log_%d(%d/%d) + ... + log_%d(%d/%d)' % (b, c + 2, c + 1, b, c + 3, c + 2, b, N + c + 1, N + c)], ['M1', 'uses the addition law, so everything cancels except log_%d(%d/%d)' % (b, N + c + 1, c + 1)], ['A1*', 'log_%d %d = %d' % (b, b ** k, k)]])]
        out.append(tele('In this question you must show all stages of your working.', parts, 'In part (a) the first term is the one with r = %d, not r = 1. In part (b) the top of each fraction is the bottom of the next one, so only the first bottom and the last top survive.' % s))
    return out

alt = F.kind('1.4.2 Sigma notation', 'Evaluating sums', 'fc_sig_alternating', 1760, '2021 Nov P2 Q9')
@F.fam
def f_alt():
    out = []
    for p, q_, N, fn in [(2, 5, 40, 'cos rπ'), (3, 4, 30, 'cos (180r)°'), (4, 7, 24, 'cos rπ'), (6, -5, 50, 'cos (180r)°'), (5, 8, 20, 'cos rπ')]:
        S1 = p * N * (N + 1) // 2; near(sum(p * r + q_ * cos(PI * r) for r in range(1, N + 1)), S1); S2 = S1 + p * (N + 1) - q_
        near(sum(p * r + q_ * cos(PI * r) for r in range(1, N + 2)), S2)
        u = '%dr %s %s' % (p, '+' if q_ > 0 else '-', '%d %s' % (abs(q_), fn))
        parts = [('Find the values of u_1, u_2, u_3 and u_4', [['M1', 'uses %s = -1 when r is odd and 1 when r is even' % fn], ['A1', '%d, %d, %d, %d' % tuple(p * r + q_ * (-1) ** r for r in range(1, 5))]]),
                 ('Show that\nΣ_(r = 1)^(%d) u_r = %d' % (N, S1), [['M1', 'splits the sum and uses the arithmetic series formula: %d × (%d/2)(1 + %d)' % (p, N, N)], ['M1', 'the %s terms cancel in pairs, because %d is even' % (fn, N)], ['A1*', str(S1)]]),
                 ('Hence find the value of\nΣ_(r = 1)^(%d) u_r' % (N + 1), [['M1', 'adds u_%d = %d × %d %s' % (N + 1, p, N + 1, sgnum(-q_))], ['A1', str(S2)]])]
        out.append(alt('A sequence is defined by\nu_r = %s   r ∈ ℕ' % u, parts, 'Write out a few terms and the pattern shows itself: the trig part is only a switch between -1 and 1. An even number of terms makes it cancel completely, and one more term does not.'))
    return out

sun = F.kind('1.4.2 Sigma notation', 'Evaluating sums', 'fc_sig_sn_to_un', 1770, 'Spec 4.3 (sigma notation and the sum to n terms; layout of 2022 P1 Q13)')
@F.fam
def f_sun():
    out = []
    for p, q_, m, N in [(3, 5, 20, 12), (2, 7, 15, 20), (4, -1, 10, 9), (5, 2, 25, 8), (1, 6, 30, 24)]:
        Sn = lambda n: p * n * n + q_ * n
        d, e_ = 2 * p, q_ - p; assert all(Sn(n) - Sn(n - 1) == d * n + e_ for n in range(1, 30)); V = Sn(2 * N) - Sn(N); assert V == 3 * p * N * N + q_ * N
        st = poly_txt([(p, 'n^2'), (q_, 'n')]); un = poly_txt([(d, 'n'), (e_, '')]); other = R_(-V, 3 * p * N)
        parts = [('Show that u_n = %s' % un, [['M1', 'u_n is the sum of n terms minus the sum of n - 1 terms: %s - [%s(n - 1)^2 %s(n - 1)]' % (st, '' if p == 1 else p, '+ %d' % q_ if q_ > 1 else '- ' if q_ == -1 else sgnum(q_))], ['A1*', 'expands and simplifies to %s with no errors seen' % un]]),
                 ('Find the value of\nΣ_(r = %d)^(%d) u_r' % (m + 1, 2 * m), [['M1', 'sum to %d minus sum to %d: %d - %d' % (2 * m, m, Sn(2 * m), Sn(m))], ['A1', str(Sn(2 * m) - Sn(m))]]),
                 ('Given that\nΣ_(r = k + 1)^(2k) u_r = %d\nfind the value of k.' % V, [['M1', '%s(2k)^2 %s(2k) - (%s) = %d' % ('' if p == 1 else p, '+ %d' % q_ if q_ > 0 else '-' if q_ == -1 else '- %d' % -q_, poly_txt([(p, 'k^2'), (q_, 'k')]), V)], ['A1', '%s = 0' % poly_txt([(3 * p, 'k^2'), (q_, 'k'), (-V, '')])], ['A1', 'k = %d only, as k = %s is not a positive integer' % (N, fr(other))]])]
        out.append(sun('A sequence u_1, u_2, u_3, ... is such that\nΣ_(r = 1)^(n) u_r = %s\nfor all positive integers n.' % st, parts, 'A sum that does not start at 1 is a difference of two sums that do. Take away the sum up to the term just before the start.'))
    return out

sgp = F.kind('1.4.2 Sigma notation', 'Sigma with AP and GP', 'fc_sig_blocks', 1800, 'Spec 4.3 (sigma notation for a geometric series; layout of 2019 P2 Q8(a))')
@F.fam
def f_sgp():
    out = []
    for a, r, m in [(64, R_(1, 2), 5), (81, R_(1, 3), 3), (125, R_(2, 5), 2), (256, R_(1, 4), 3), (243, R_(2, 3), 4)]:
        B1 = a * (1 - r ** m) / (1 - r); B2 = B1 * r ** m; Si = a / (1 - r); assert sum(a * r ** (i - 1) for i in range(m + 1, 2 * m + 1)) == B2
        parts = [('Show that the common ratio of the series is %s' % fr(r), [['M1', 'the second sum is r^%d times the first, because each of its terms is r^%d times the term %d places earlier' % (m, m, m)], ['A1', 'r^%d = %s ÷ %s = %s' % (m, fr(B2), fr(B1), fr(r ** m))], ['A1*', 'r = %s%s' % (fr(r), ', as r > 0' if m % 2 == 0 else '')]]),
                 ('Find the value of u_1', [['M1', '(u_1(1 - (%s)^%d))/(1 - %s) = %s' % (fr(r), m, fr(r), fr(B1))], ['A1', 'u_1 = %d' % a]]),
                 ('Hence find the exact value of\nΣ_(n = %d)^(∞) u_n' % (2 * m + 1), [['M1', 'sum to infinity minus the two sums given: %s - %s - %s' % (fr(Si), fr(B1), fr(B2))], ['A1', fr(Si - B1 - B2)]])]
        out.append(sgp('The terms u_1, u_2, u_3, ... form a geometric sequence with a positive common ratio.\nGiven that\nΣ_(n = 1)^(%d) u_n = %s   and   Σ_(n = %d)^(%d) u_n = %s' % (m, fr(B1), m + 1, 2 * m, fr(B2)), parts, 'Compare the two blocks term by term before writing any formulas. Moving on %d places multiplies by r^%d every time, so dividing the sums leaves only r^%d.' % (m, m, m)))
    return out

# ================================================================ 1.4.3 Arithmetic series
apgp = F.kind('1.4.3 Arithmetic series', 'Sum of terms', 'fc_ap_gp_terms', 1780, 'Spec 4.4 with 4.5 (terms shared by an arithmetic and a geometric sequence; layout of 2023 P1 Q9)')
@F.fam
def f_apgp():
    out = []; o = {3: '3rd', 4: '4th', 5: '5th', 13: '13th', 11: '11th', 7: '7th', 10: '10th', 2: '2nd', 14: '14th', 6: '6th', 21: '21st'}
    for i, j, d, n in [(4, 13, 4, 20), (3, 11, 6, 15), (5, 14, 5, 12), (2, 7, 8, 16), (6, 21, 2, 30)]:
        m, k = i - 1, j - 1; a = R_(m * m * d, k - 2 * m); r = (a + m * d) / a; g = math.gcd(m * m, k - 2 * m); u, v = (k - 2 * m) // g, m * m // g
        assert (a + m * d) ** 2 == a * (a + k * d); Sn = R_(n, 2) * (2 * a + (n - 1) * d)
        nroot = -(2 * a - d) / d - n
        q = 'An arithmetic series has first term a and common difference d, where d ≠ 0\nThe 1st, %s and %s terms of the arithmetic series are the first three terms of a geometric series.' % (o[i], o[j])
        parts = [('Show that %s = %s' % (co1(u, 'a'), co1(v, 'd')), [['M1', 'uses a, a + %dd and a + %dd with a common ratio: (a + %dd)^2 = a(a + %dd)' % (m, k, m, k)], ['A1', '%dad + %dd^2 = %dad' % (2 * m, m * m, k) if m > 1 else '2ad + d^2 = %dad' % k], ['A1*', 'divides by d, which is allowed because d ≠ 0, to reach %s = %s' % (co1(u, 'a'), co1(v, 'd'))]]),
                 ('Find the common ratio of the geometric series.', [['M1', '(a + %dd)/a with a = %sd' % (m, '' if a == d else pfr(R_(a, d)))], ['A1', fr(r)]]),
                 ('Given also that d = %d and that the sum of the first n terms of the arithmetic series is %s, find the value of n.' % (d, fr(Sn)), [['M1', '(n/2)[%s + %d(n - 1)] = %s' % (fr(2 * a), d, fr(Sn))], ['dM1', 'forms and solves a quadratic in n'], ['A1', 'n = %d only, as n must be a positive integer' % n]])]
        assert not (nroot.is_integer and nroot > 0)
        out.append(apgp(q, parts, 'Three terms are in geometric sequence when the middle one squared equals the product of the other two. That gets rid of the common ratio straight away.'))
    return out

aplog = F.kind('1.4.3 Arithmetic series', 'Sum of an arithmetic series', 'fc_ap_logs', 1790, 'Spec 4.4 with 6.4 (arithmetic series of logarithms; layout of 2019 P2 Q8(b))')
@F.fam
def f_aplog():
    out = []
    for p, q_, n in [(3, 2, 10), (5, 3, 12), (2, 5, 8), (7, 2, 15), (4, 3, 9)]:
        near(sum(log(p * q_ ** i) for i in range(n)), n * log(p) + n * (n - 1) / 2 * log(q_)); half = n * (n - 1) // 2
        # greatest number of terms with sum < 200
        M = 200; k = 1
        while (k + 1) * log(p) + (k + 1) * k / 2 * log(q_) < M: k += 1
        rt = [((-(2 * log(p) - log(q_))) + math.sqrt((2 * log(p) - log(q_)) ** 2 + 8 * M * log(q_))) / (2 * log(q_))]; assert int(rt[0]) == k
        q = NC + 'The first three terms of a series are\nln %d + ln %d + ln %d + ...\nEach number after the first is %d times the one before it.' % (p, p * q_, p * q_ * q_, q_)
        parts = [('Show that the series is arithmetic and state its common difference.', [['M1', 'uses ln a - ln b = ln(a/b) on consecutive terms: ln %d - ln %d = ln %d and ln %d - ln %d = ln %d' % (p * q_, p, q_, p * q_ * q_, p * q_, q_)], ['A1', 'the difference is always ln %d, so the series is arithmetic with common difference ln %d' % (q_, q_)]]),
                 ('Show that the sum of the first %d terms is ln(%d^a × %d^b), where a and b are integers to be found.' % (n, p, q_), [['M1', '(%d/2)[2 ln %d + %d ln %d]' % (n, p, n - 1, q_)], ['A1', '%d ln %d + %d ln %d = ln(%d^%d × %d^%d)' % (n, p, half, q_, p, n, q_, half)]]),
                 ('Find the greatest number of terms for which the sum of the series is less than %d' % M, [['M1', '(n/2)[2 ln %d + (n - 1) ln %d] < %d' % (p, q_, M)], ['dM1', 'solves the quadratic in n: n < %s' % wk(rt[0], 4)], ['A1', str(k)]])]
        out.append(aplog(q, parts, 'Multiplying inside a logarithm is adding outside it, so a geometric list of numbers turns into an arithmetic list of logs.'))
    return out

apcap = F.kind('1.4.3 Arithmetic series', 'Problems in context', 'fc_ap_capped', 1750, '2024 P2 Q2')
@F.fam
def f_apcap():
    out = []
    for a, d, cap, N, T, who, what, unit in [(150, 20, 410, 36, 15000, 'Ruby', 'saves', '£'), (200, 25, 600, 40, 25000, 'Omar', 'saves', '£'), (120, 15, 345, 30, 12500, 'Freya', 'saves', '£'), (80, 12, 260, 48, 9000, 'Leo', 'saves', '£'), (250, 30, 700, 24, 20000, 'Zara', 'saves', '£')]:
        m = (cap - a) // d + 1; assert (cap - a) % d == 0; S0 = R_(m, 2) * (a + cap); tot = S0 + (N - m) * cap; need = R_(T - S0, cap); mt = m + math.ceil(need); assert need.q != 1
        q = '%s %s £%d in month 1, £%d in month 2, £%d in month 3, and so on, so that the amounts saved each month form an arithmetic sequence.\nThe amount saved each month increases in this way until it is £%d.\nAfter that, %s saves £%d every month.' % (who, what, a, a + d, a + 2 * d, cap, who, cap)
        parts = [('Show that %s first saves £%d in month %d.' % (who, cap, m), [['M1', '%d + (n - 1) × %d = %d' % (a, d, cap)], ['A1*', 'n - 1 = %d, so n = %d' % (m - 1, m)]]),
                 ('Find the total amount %s saves in the first %d months.' % (who, N), [['M1', 'the first %d months: (%d/2)(%d + %d) = %s' % (m, m, a, cap, fr(S0))], ['M1', 'adds %d months at £%d each' % (N - m, cap)], ['A1', '£%s' % fr(tot)]]),
                 ('Find the number of months %s takes to save at least £%d in total.' % (who, T), [['M1', '%s + %dk ≥ %d, where k is the number of months after month %d' % (fr(S0), cap, T, m)], ['A1', 'k ≥ %s, so %d months are needed in total' % (wk(float(need), 4), mt)]])]
        out.append(apcap(q, parts, 'Split the time in two: an arithmetic series up to month %d, then equal amounts. Do not count month %d twice.' % (m, m)))
    return out

apk = F.kind('1.4.3 Arithmetic series', 'Proving the sum formula', 'fc_ap_s2n', 1810, 'Spec 4.4 (proof with the sum formula; layout of 2022 P1 Q13)')
@F.fam
def f_apk():
    out = []
    for k, a, n in [(2, 3, 20), (3, 5, 12), (4, 2, 15), (5, 7, 10)]:
        S_ = lambda n: R_(n, 2) * (2 * a + (n - 1) * 2 * a); assert S_(k * n) == k * k * S_(n) == k * k * a * n * n
        w = {2: 'twice', 3: '3 times', 4: '4 times', 5: '5 times'}[k]; kn = '%dn' % k
        q = 'An arithmetic series has first term a and common difference d, where a and d are positive.\nThe sum of the first n terms of the series is S_n\nGiven that, for a particular integer n with n > 1,\nS_(%s) = %d × S_n' % (kn, k * k)
        parts = [('prove that d = 2a', [['M1', '(%s/2)[2a + (%s - 1)d] = %d × (n/2)[2a + (n - 1)d]' % (kn, kn, k * k)], ['A1', 'cancels to get 2a + (%s - 1)d = %d[2a + (n - 1)d]' % (kn, k)], ['A1*', 'collects terms with no errors seen: d = 2a'] if k == 2 else ['A1*', '%dd = %da, so d = 2a' % (k - 1, 2 * (k - 1))]]),
                 ('Hence show that S_n = an^2', [['M1', 'substitutes d = 2a: (n/2)[2a + 2a(n - 1)]'], ['A1*', '(n/2) × 2a × n = an^2']]),
                 ('Given also that a = %d and S_n = %d, find the %sth term of the series.' % (a, a * n * n, n), [['M1', '%dn^2 = %d gives n = %d' % (a, a * n * n, n)], ['A1', '%d + %d × %d = %d' % (a, n - 1, 2 * a, a + (n - 1) * 2 * a)]])]
        parts[2] = ('Given also that a = %d and S_n = %d, find the nth term of the series.' % (a, a * n * n), parts[2][1])
        out.append(apk(q, parts, 'Write the sum formula with %s in place of every n, including the one inside the bracket. The terms in nd cancel, which is why the answer does not depend on n.' % kn))
    return out

# ================================================================ 1.6.4 Exponential equations
hid = F.kind('1.6.4 Exponential equations', 'Equations with e', 'fc_exp_two_pops', 1800, '2022 P1 Q10')
@F.fam
def f_hid():
    out = []
    for A, B, C, D, k, one, two, wh in [(30, 150, 12, 700, .04, 'red squirrels', 'grey squirrels', 'in a forest'), (50, 200, 20, 900, .05, 'frogs', 'newts', 'in a pond'), (15, 60, 40, 480, .08, 'ladybirds', 'greenfly', 'on a plant'), (80, 120, 35, 650, .03, 'ducks', 'geese', 'on a lake'), (25, 90, 60, 840, .06, 'hares', 'foxes', 'on a moor')]:
        # A + B e^{kt} = C + D e^{-kt}  -> B y^2 + (A - C) y - D = 0
        b = A - C; di = b * b + 4 * B * D; y = (-b + math.sqrt(di)) / (2 * B); T = log(y) / k; near(A + B * exp(k * T), C + D * exp(-k * T)); y2 = (-b - math.sqrt(di)) / (2 * B)
        q = 'The number of %s %s, N_1, is modelled by the equation\nN_1 = %d + %de^(%gt)\nThe number of %s %s, N_2, is modelled by the equation\nN_2 = %d + %de^(-%gt)\nwhere t is the number of weeks after a study began.' % (one, wh, A, B, k, two, wh, C, D, k)
        parts = [('Find, according to the model, the total number of %s and %s at the start of the study.' % (one, two), [['B1', '%d + %d = %d' % (A + B, C + D, A + B + C + D)]]),
                 ('Show that the number of %s is always decreasing.' % two, [['M1', 'dN_2/dt = -%ge^(-%gt)' % (D * k, k)], ['A1', 'e^(-%gt) > 0 for all t, so dN_2/dt < 0 and the number is always decreasing' % k]]),
                 ('When t = T, the number of %s is equal to the number of %s.\nFind the value of T, giving your answer to one decimal place.' % (one, two), [['M1', '%d + %de^(%gT) = %d + %de^(-%gT)' % (A, B, k, C, D, k)], ['A1', 'multiplies by e^(%gT): %de^(%gT) %s %de^(%gT) - %d = 0' % (k, B, 2 * k, '+' if b > 0 else '-', abs(b), k, D)], ['M1', 'solves the quadratic in e^(%gT): e^(%gT) = %s, rejecting the negative root' % (k, k, wk(y, 4))], ['A1', 'T = (ln %s)/%g = %s' % (wk(y, 4), k, dp(T, 1))]])]
        out.append(hid(q, parts, 'e^(kt) and e^(-kt) in the same equation is a hidden quadratic. Multiply every term by e^(kt), including the constants, and the powers become 2kt, kt and 0.'))
    return out

edisc = F.kind('1.6.4 Exponential equations', 'Using logs to solve', 'fc_exp_discriminant', 1820, 'Spec 6.5 with 2.3 (number of solutions of a hidden quadratic; layout of 2020 Nov P1 Q7)')
@F.fam
def f_edisc():
    out = []
    # base b: A b^{2x} - k b^x + C = 0 ; critical k = 2 sqrt(AC)
    for bs, A, C, y1 in [('e', 1, 9, 2), ('2', 2, 8, 3), ('3', 1, 25, 2), ('e', 4, 9, 1), ('5', 3, 12, 6)]:
        kc = 2 * math.isqrt(A * C); y2 = R_(C, A * y1); kv = A * (y1 + y2); assert kv > kc
        bx = '%s^x' % bs; b2 = '%s^(2x)' % bs; lg = lambda v: 'ln %s' % fr(v) if v.q == 1 else 'ln(%s)' % fr(v)
        sol = lambda v: ('0' if v == 1 else lg(v) if bs == 'e' else '1' if v == int(bs) else '(%s)/(ln %s)' % (lg(v), bs))
        ks = fr(kv) if kv.q == 1 else '(%s)' % fr(kv)
        eq = lambda K: '%s%s - %s%s + %d = 0' % ('' if A == 1 else '%d%s' % (A, '' if bs == 'e' else ' × '), b2, K, (bx if bs == 'e' else ' × ' + bx) if K != 'k' else (bx if bs == 'e' else '(' + bx + ')'), C)
        q = NC + 'The equation\n%s\nwhere k is a constant, has two distinct real solutions.' % eq('k')
        parts = [('Find the range of possible values of k, making your reasoning clear.', [['M1', 'lets y = %s and uses b^2 - 4ac > 0 on %sy^2 - ky + %d = 0: k^2 - %d > 0' % (bx, '' if A == 1 else A, C, 4 * A * C)], ['A1', 'k < -%d or k > %d' % (kc, kc)], ['M1', '%s > 0, so both roots of the quadratic in y must be positive, and their sum %s must be positive' % (bx, 'k' if A == 1 else 'k/%d' % A)], ['A1', 'k > %d only' % kc]]),
                 ('Given that k = %s, find the exact solutions of the equation.' % fr(kv), [['M1', 'solves %s = 0' % poly_txt([(A * kv.q, 'y^2'), (-kv.p, 'y'), (C * kv.q, '')])], ['A1', 'y = %s and y = %s' % (fr(S(y1)), fr(y2))], ['A1', 'x = %s and x = %s' % (sol(S(y1)), sol(y2))]])]
        out.append(edisc(q, parts, 'The discriminant only counts values of y. Each y has to be positive to give a value of x, and that is what rules out the negative values of k.'))
    return out

ebase = F.kind('1.6.4 Exponential equations', 'Using logs to solve', 'fc_exp_collect', 1740, 'Spec 6.5 (equations in two bases; layout of 2020 Nov P1 Q2)')
@F.fam
def f_ebase():
    out = []
    # p^{x+m} - c p^x = q^{x+n} ± d q^x -> K p^x = L q^x
    for p, m, c, q_, n, d in [(3, 2, 4, 2, 3, 9), (5, 1, 2, 2, 4, 5), (7, 1, 3, 3, 2, 6), (4, 2, 7, 3, 3, 2), (6, 1, -5, 5, 1, 8)]:
        K, L = p ** m - c, q_ ** n + d; f = R_(L, K); X = log(float(f)) / log(p / q_); near(p ** (X + m) - c * p ** X, q_ ** (X + n) + d * q_ ** X)
        c_s = '- %d' % c if c > 0 else '+ %d' % -c
        q = NC + 'Solve the equation\n%d^(x + %d) %s(%d^x) = %d^(x + %d) + %d(%d^x)\ngiving your answer in the form x = (ln a)/(ln b), where a and b are rational numbers.' % (p, m, c_s, p, q_, n, d, q_)
        sch = [['M1', 'uses an index law: %d^(x + %d) = %d(%d^x) or %d^(x + %d) = %d(%d^x)' % (p, m, p ** m, p, q_, n, q_ ** n, q_)], ['A1', '%d(%d^x) = %d(%d^x)' % (K, p, L, q_)], ['M1', '(%s)^x = %s' % (fr(R_(p, q_)), fr(f))], ['A1', 'x = (ln%s)/(ln(%s))' % (' %d' % f if f.q == 1 else '(%s)' % fr(f), fr(R_(p, q_)))]]
        out.append(ebase(q, sch, 'Taking logs of a sum does not work, so collect first. Once each side is a single number times a power, divide to get one power of a fraction.'))
    return out

eprf = F.kind('1.6.4 Exponential equations', 'Using logs to solve', 'fc_exp_equal_powers', 1830, '2025 P2 Q3')
@F.fam
def f_eprf():
    out = []
    # a^x = b^y = c^z, c = a^i b^j -> 1/z = i/x + j/y  (ln c / K)
    for a, b, c, i, j, tgt, last in [(3, 5, 15, 1, 1, 'z = (xy)/(x + y)', '1/z = 1/x + 1/y'), (2, 7, 28, 2, 1, 'z = (xy)/(x + 2y)', '1/z = 2/x + 1/y'), (3, 2, 24, 1, 3, 'z = (xy)/(3x + y)', '1/z = 1/x + 3/y'), (5, 2, 50, 2, 1, 'z = (xy)/(x + 2y)', '1/z = 2/x + 1/y')]:
        K = 2.3; X, Y, Z = K / log(a), K / log(b), K / log(c); near(1 / Z, i / X + j / Y); near(Z, eval({(1, 1): 'X*Y/(X+Y)', (2, 1): 'X*Y/(X+2*Y)', (1, 3): 'X*Y/(3*X+Y)'}[(i, j)]))
        fac = {(1, 1): '%d × %d' % (a, b), (2, 1): '%d^2 × %d' % (a, b), (1, 3): '%d × %d^3' % (a, b)}[(i, j)]
        lc = ' + '.join(('' if n == 1 else '%d ' % n) + 'ln %d' % v for n, v in ((i, a), (j, b)))
        q = 'Given that\n%d^x = %d^y = %d^z\nwhere x, y and z are non-zero,' % (a, b, c)
        parts = [('find the exact value of x/y', [['M1', 'takes logs: x ln %d = y ln %d' % (a, b)], ['A1', '(ln %d)/(ln %d)' % (b, a)]]),
                 ('Prove that %s' % tgt, [['M1', 'lets each expression equal k, so ln %d = (ln k)/x, ln %d = (ln k)/y and ln %d = (ln k)/z' % (a, b, c)], ['M1', 'uses %d = %s, so ln %d = %s' % (c, fac, c, lc)], ['A1', last + ' (k ≠ 1 because x ≠ 0)'], ['A1*', 'takes the reciprocal over a common denominator: %s' % tgt]])]
        out.append(eprf(q, parts, 'Give the common value a name. Then each logarithm is ln k divided by a letter, and the fact that %d = %s links the three of them.' % (c, fac)))
    return out

# ================================================================ 1.6.5 Log graphs
brake = F.kind('1.6.5 Log graphs', 'Reducing y = ax^n to a line', 'fc_lg_decide', 1790, '2019 P2 Q9')
@F.fam
def f_brake():
    out = []
    for c0, x1, y1, V, react, gap, who, veh, sg in [(-1.72, 1.5, 1.23, 60, 0.7, 80, 'Priya', 'car', 'a fallen tree'), (-1.9, 1.4, 1.06, 80, 0.8, 125, 'Tom', 'van', 'a stationary lorry'), (-1.8, 1.6, 1.4, 70, 0.6, 85, 'Aisha', 'car', 'a flooded road'), (-1.65, 1.3, 1.04, 50, 0.9, 72, 'Ben', 'motorbike', 'a closed gate'), (-1.85, 1.5, 1.24, 90, 0.75, 130, 'Mia', 'coach', 'a queue of traffic')]:
        n = round((y1 - c0) / x1, 6); k = 10 ** c0; assert abs(n * 100 - round(n * 100)) < .5; n2 = round(n, 2); d = k * V ** n; think = V * react / 3.6; tot = d + think
        assert abs(tot - gap) > 4; k3 = float('%.3g' % k); assert (k3 * V ** n2 + think > gap) == (tot > gap)
        q = 'A research engineer is testing the brakes of a %s in different conditions.\nWhen the brakes are applied at a speed of v kmh^(-1), the %s travels a further d metres before it stops. The engineer models this distance by the equation\nd = kv^n\nwhere k and n are constants.\nWhen log_10 d is plotted against log_10 v, the data lie close to a straight line. The line passes through the points (0, %g) and (%g, %g).' % (veh, veh, c0, x1, y1)
        parts = [('Explain why the equation d = kv^n leads to a straight line on this graph.', [['M1', 'takes logs: log_10 d = log_10 k + log_10 v^n'], ['A1', 'log_10 d = n log_10 v + log_10 k, which has the form y = mx + c with gradient n']]),
                 ('Find a complete equation for the model, giving the values of k and n to 3 significant figures.', [['B1', 'k = 10^(%g) = %s' % (c0, wk(k, 3))], ['M1', 'n = (%g - (%g))/%g' % (y1, c0, x1)], ['A1', 'd = %sv^(%.2f)' % (wk(k, 3), n2)]]),
                 ('%s is driving this %s at %d kmh^(-1) when they see %s %d metres ahead.\nIt takes %s %g seconds to react before the brakes are applied.\nUse your model to determine whether the %s stops in time, giving a reason.' % (who, veh, V, sg, gap, who, react, veh),
                  [['M1', 'braking distance %s × %d^(%.2f) ≈ %.0f m' % (wk(k, 3), V, n2, k3 * V ** n2)], ['M1', 'reaction distance (%d × 1000)/3600 × %g ≈ %.0f m' % (V, react, think)], ['A1ft', 'total ≈ %.0f m, which is %s than %d m, so the %s %s in time' % (k3 * V ** n2 + think, 'more' if tot > gap else 'less', gap, veh, 'does not stop' if tot > gap else 'stops')]])]
        out.append(brake(q, parts, 'The %s keeps moving at full speed while the driver reacts, so there are two distances to add. Change the speed to metres per second for the first one, because the reaction time is in seconds.' % veh))
    return out

lgyr = F.kind('1.6.5 Log graphs', 'Reducing y = ab^x to a line', 'fc_lg_growth', 1760, 'Spec 6.6 with 6.7 (y = kb^x from a log graph, then a prediction; layout of 2021 Nov P2 Q10)')
@F.fam
def f_lgyr():
    out = []
    for c0, t1, y1, tgt, yr, thing, sym, unit in [(1.28, 10, 1.68, 55, 2010, 'electric cars registered in a town', 'N', ''), (2.1, 8, 2.58, 700, 2012, 'visitors a day to a website', 'N', ''), (0.9, 12, 1.62, 50, 2008, 'wind turbines in a region', 'N', ''), (1.5, 5, 1.85, 200, 2015, 'members of a club', 'N', ''), (2.4, 20, 3.2, 800, 2000, 'trees planted a year in a county', 'N', '')]:
        m = round((y1 - c0) / t1, 6); a, b = 10 ** c0, 10 ** m; T = (log10(tgt) - c0) / m; Y = yr + math.floor(T) + 1; pc = (b - 1) * 100
        a3, b4 = float('%.3g' % a), float('%.4g' % b); assert math.floor(log(tgt / a3) / log(float('%.3g' % b))) == math.floor(T), (tgt, T)
        q = 'The number of %s, P, is modelled by the equation\nP = ab^t\nwhere a and b are constants and t is the number of years after 1st January %d.\nThe graph of log_10 P against t is a straight line that passes through the points (0, %g) and (%d, %g).' % (thing, yr, c0, t1, y1)
        parts = [('Find the value of a and the value of b, each to 3 significant figures.', [['M1', 'log_10 P = log_10 a + t log_10 b, so log_10 a = %g' % c0], ['A1', 'a = %s' % sf(a)], ['M1', 'log_10 b = (%g - %g)/%d = %g' % (y1, c0, t1, m)], ['A1', 'b = %s' % sf(b)]]),
                 ('With reference to the model, interpret\n(i) the value of the constant a\n(ii) the value of the constant b', [['B1ft', '(i) there were about %s on 1st January %d' % (wk(a, 3), yr)], ['B1ft', '(ii) the number increases by about %s%% each year' % wk(pc, 2)]]),
                 ('Find, according to the model, the year in which P first exceeds %d' % tgt, [['M1', 'log_10 %d = %g + %gt' % (tgt, c0, m)], ['A1', 't = %s, so P first exceeds %d during %d' % (wk(T, 3), tgt, Y - 1)]])]
        out.append(lgyr(q, parts, 'Read the values from the line, not from the curve: the intercept is log a and the gradient is log b. b is a multiplier, so take away 1 to get the yearly percentage increase.'))
    return out

lgcmp = F.kind('1.6.5 Log graphs', 'Reducing y = ax^n to a line', 'fc_lg_two_models', 1810, 'Spec 6.6 (choosing between y = ax^n and y = kb^x; layout of 2023 P1 Q11)')
@F.fam
def f_lgcmp():
    out = []
    for xs, a, par, kind, what in [((2, 5, 10), 3, 1.6, 'pow', 'the mass, y grams, of a crystal x days after it starts to grow'), ((1, 4, 9), 5, 1.3, 'exp', 'the area, y cm^2, of a mould x days after it is first seen'), ((2, 6, 15), 4, 1.4, 'pow', 'the cost, y pounds, of a sheet of glass with side x cm'), ((2, 5, 9), 8, 1.25, 'exp', 'the number of thousands of downloads, y, of a song x days after its release'), ((3, 8, 20), 2, 1.5, 'pow', 'the time, y seconds, taken by a program to sort x thousand numbers')]:
        f = (lambda v: a * v ** par) if kind == 'pow' else (lambda v: a * par ** v); Y = [round(f(v), 1) for v in xs]
        g = lambda X: ((log10(Y[1]) - log10(Y[0])) / (X[1] - X[0]), (log10(Y[2]) - log10(Y[1])) / (X[2] - X[1]))
        gp = g([log10(v) for v in xs]); ge = g(xs); win = gp if kind == 'pow' else ge; lose = ge if kind == 'pow' else gp
        assert abs(win[0] / win[1] - 1) < .012 and abs(lose[0] / lose[1] - 1) > .2, (gp, ge)
        w = 'P' if kind == 'pow' else 'Q'
        fin = [['M1', 'gradient n ≈ %s%s' % (wk(gp[0], 3), ' and uses one of the points to find a')], ['A1', 'y ≈ %gx^(%g), allowing small differences from rounding' % (a, par)]] if kind == 'pow' else [['M1', 'gradient log_10 b ≈ %s and uses one of the points to find k' % wk(ge[0], 3)], ['A1', 'y ≈ %g × %g^x, allowing small differences from rounding' % (a, par)]]
        q = 'A student records %s.\nThe table shows the results.\nx | %d | %d | %d\ny | %.1f | %.1f | %.1f\nThe student thinks that the data fit one of these two models\nmodel P: y = ax^n\nmodel Q: y = kb^x\nwhere a, n, k and b are constants.' % ((what,) + xs + tuple(Y))
        parts = [('State what should be plotted for each model so that the graph is a straight line.', [['B1', 'model P: log y against log x'], ['B1', 'model Q: log y against x']]),
                 ('Use the data to determine which model is more suitable, showing your calculations.', [['M1', 'finds the two gradients for model P: %s and %s' % (wk(gp[0], 3), wk(gp[1], 3))], ['M1', 'finds the two gradients for model Q: %s and %s' % (wk(ge[0], 3), wk(ge[1], 3))], ['A1', 'the gradients for model %s are almost equal, so its points lie on a line and model %s is more suitable' % (w, w)]]),
                 ('Hence find a complete equation for the more suitable model, giving the constants to 2 significant figures.' if par in (1.6, 1.3, 1.4, 1.5) else 'Hence find a complete equation for the more suitable model, giving the constants to 3 significant figures.', fin)]
        out.append(lgcmp(q, parts, 'Three points are on a straight line when the gradient between the first two equals the gradient between the last two. Work both gradients out for each graph and the right model picks itself.'))
    return out

lgrate = F.kind('1.6.5 Log graphs', 'Reducing y = ab^x to a line', 'fc_lg_rate', 1780, 'Spec 6.6 with 7.2 (a log graph, then a rate of change; layout of 2023 P1 Q11)')
@F.fam
def f_lgrate():
    out = []
    for c0, t1, y1, tq, th, what, u in [(4.2, 10, 3.4, 5, 'value', 'the value, £V thousand, of a machine t years after it was bought', 'thousand pounds per year'), (5.1, 6, 3.6, 4, 'amount', 'the amount, V mg, of a chemical left t hours after a reaction starts', 'mg per hour'), (3.8, 20, 2.8, 12, 'depth', 'the depth, V cm, of water in a leaking tank t minutes after the leak starts', 'cm per minute'), (4.6, 8, 2.2, 3, 'activity', 'the activity, V units, of a sample t days after it is made', 'units per day')]:
        m = round((y1 - c0) / t1, 6); A = exp(c0); r = m * A * exp(m * tq)
        A3 = float('%.3g' % A)
        # time when V = half ... rate equals -lim
        lim = round(-m * A / 3, 1); T = log(lim / (-m * A)) / m; near(m * A * exp(m * T), -lim)
        q = 'A scientist models %s.\nThe graph of ln V against t is a straight line that passes through the points (0, %g) and (%d, %g).' % (what, c0, t1, y1)
        parts = [('Show that V = Ae^(%gt), where A is a constant to be found to 3 significant figures.' % m, [['M1', 'gradient (%g - %g)/%d = %g, so ln V = %g %st' % (y1, c0, t1, m, c0, '- %g' % -m)], ['M1', 'V = e^(%g %st) = e^(%g) × e^(%gt)' % (c0, '- %g' % -m, c0, m)], ['A1*', 'A = %s' % sf(A)]]),
                 ('Find the rate at which V is changing when t = %d, giving your answer to 3 significant figures and stating the units.' % tq, [['M1', 'dV/dt = %g × Ae^(%gt)' % (m, m)], ['A1', '%s %s' % (sf(r), u)]]),
                 ('Find the value of t when V is decreasing at a rate of %g %s, giving your answer to 2 significant figures.' % (lim, u), [['M1', '%g × %se^(%gt) = -%g' % (m, wk(A, 3), m, lim)], ['A1', 't = %s' % sf(T, 2)]])]
        out.append(lgrate(q, parts, 'The straight line gives ln V, so put the whole right-hand side in the power of e. "Decreasing at a rate of" means dV/dt is negative.'))
    return out
