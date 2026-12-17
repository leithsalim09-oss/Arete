"""Maths mock bank: 1.4.4 Geometric series (17 Dec 2026). Twins of the real 9MA0 questions on this topic
(docs/pure-guide-evidence.md + 2026 P1 Q13; 2022 P2 Q15 is already twinned in t_mock156.f_geo_trig). Same part
structure, marks and wording as the real question; scheme codes from the real schemes where held. Every answer is
checked with sympy."""
import math
import re
from sympy import Rational as Q_, sqrt, symbols, solve, expand, simplify, nsimplify, cos, sin, tan, cot, pi, Poly, factor_list, radsimp, together
from core import Q, text_key
from t_mock184 import fr, co, poly_txt

T = '1.4.4 Geometric series'
NTH, SUM, INF, CTX = 'nth term', 'Sum of terms', 'Sum to infinity', 'Problems in context'
NC_D = 'In this question you should show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
k, th = symbols('k theta', real=True)
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_):
        s_ = s_.replace('**', '^').replace('*', ' ').replace('  ', ' ')
        return re.sub(r'(?<![\^\d])(\d+) ([xykt])(?![a-z])', r'\1\2', s_)
    if parts: parts = [(tidy(a), [[c[0], tidy(c[1])] for c in b]) for a, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def bad(v, d):
    f = abs(float(v)) * 10 ** d
    return abs(f - math.floor(f) - 0.5) < 0.02


def mins_secs(m):
    """minutes (float) -> 'M minutes S seconds', refusing a value near a rounding boundary"""
    s_ = m * 60
    assert abs(s_ - math.floor(s_) - 0.5) > 0.05
    s_ = int(round(s_))
    return '%d minutes %d seconds' % (s_ // 60, s_ % 60)


def pf(v):
    """fraction in brackets when it is not an integer"""
    v = Q_(v)
    return fr(v) if v.q == 1 else '(%s)' % fr(v)


def dec(R):
    return ('%.4f' % float(R)).rstrip('0')


def surd_sum(e):
    """a + b√c over one denominator, e.g. (6 + 7√3)/8"""
    from sympy import ilcm, Add
    e = radsimp(e)
    terms = Add.make_args(e)
    D = 1
    for t_ in terms: D = ilcm(D, Q_(t_.as_coeff_Mul()[0]).q)
    if D == 1: return sx(e)
    nums = [sx(t_ * D) for t_ in sorted(terms, key=lambda t_: 0 if t_.is_Rational else 1)]
    return '(%s)/%d' % (' + '.join(nums).replace('+ -', '- '), D)


def money(v):
    return '£{:,}'.format(int(v)).replace(',', ' ')


def sx(e):
    """sympy surd expression -> text"""
    from sympy import sympify
    e = nsimplify(radsimp(sympify(e)))
    s_ = str(e).replace('sqrt(', '√(').replace('*', '')
    s_ = re.sub(r'√\((\d+)\)', r'√\1', s_)
    return s_


# ---------------------------------------------------------------- 2019 P1 Q11: steady phase, then a geometric slow-down
def f_race():
    out = []
    # (who, unit, total units, steady units, minutes per unit, % slower, context noun)
    for who, unit, N, n0, p, g in [('A cyclist is riding a 30 kilometre time trial.', 'kilometre', 30, 5, 2, 4),
                                   ('A swimmer is swimming a 40 length race.', 'length', 40, 8, 1, 4),
                                   ('A competitor is running a 25 kilometre race.', 'kilometre', 25, 6, 5, 3),
                                   ('A rower is rowing a 12 kilometre course.', 'kilometre', 12, 3, 4, 6),
                                   ('A walker is completing a 20 mile charity walk.', 'mile', 20, 5, 15, 2)]:
        R = 1 + Q_(g, 100)
        a_ = p * n0 + p * R + p * R ** 2
        tot = p * n0 + p * R * (R ** (N - n0) - 1) / (R - 1)
        a_s, tot_s = mins_secs(float(a_)), mins_secs(float(tot))
        n2 = n0 + 2
        pl = unit + 's'
        q_ = ('%s\nThe competitor completes each of the first %d %s at a steady pace of %d minute%s per %s.\n'
              'After the first %d %s, the competitor begins to slow down.\n'
              'In order to estimate the finishing time, the time that the competitor will take to complete each subsequent %s is modelled to be %d%% greater than the time taken to complete the previous %s.\nUsing the model,'
              % (who, n0, pl, p, '' if p == 1 else 's', unit, n0, pl, unit, g, unit))
        Rd = dec(R); pR = dec(p * R)
        parts = [('show that the time to complete the first %d %s is estimated to be %s,' % (n2, pl, a_s),
                  [['M1', '%d × %d + %d × %s + %d × %s^2' % (n0, p, p, dec(R), p, dec(R))],
                   ['A1*', '%s minutes = %s' % (round(float(a_), 3), a_s)]]),
                 ('show that the estimated time, in minutes, to complete the rth %s, for %d ≤ r ≤ %d, is\n%d × %s^(r - %d)' % (unit, n0 + 1, N, p, Rd, n0),
                  [['B1', 'a geometric sequence with first term %d × %s at r = %d and common ratio %s, so the rth term is %d × %s^(r - %d)' % (p, Rd, n0 + 1, Rd, p, Rd, n0)]]),
                 ('estimate the total time, in minutes and seconds, that the competitor will take to complete the race.',
                  [['M1', 'a full strategy: %d minutes for the steady part plus the sum of a geometric series' % (p * n0)],
                   ['M1', 'S_%d = %s(%s^%d - 1)/(%s - 1)' % (N - n0, pR, Rd, N - n0, Rd)],
                   ['A1', '%d + %s = %s minutes' % (p * n0, round(float(tot - p * n0), 2), round(float(tot), 2))],
                   ['A1', '%s' % tot_s]])]
        out.append(item(CTX, 1760, q_, parts=parts, source='2019 P1 Q11', tpl='mk144_race',
                        expl='The first %d %s take %d minutes. From %s %d onwards the times form a geometric sequence with a = %s and r = %s, and there are %d of them. Total = %d + %s(%s^%d - 1)/(%s - 1) = %s minutes, which is %s. The common slip is starting the series at the first %s or using %d terms. Twin of 2019 P1 Q11.' % (
                            n0, pl, p * n0, unit, n0 + 1, pR, Rd, N - n0, p * n0, pR, Rd, N - n0, Rd, round(float(tot), 3), tot_s, unit, N)))
    return out


# ---------------------------------------------------------------- 2019 P2 Q8: sum from an unusual index, telescoping log sum
def f_sigma_log():
    out = []
    # (A, ratio, start) for (i); (base, c, N) for (ii): sum_(n=1)^N log_b((n + c + 1)/(n + c))
    for (A_, r_, m_), (b_, c_, N_) in [((24, Q_(1, 3), 2), (3, 2, 24)), ((40, Q_(1, 2), 3), (2, 3, 28)), ((27, Q_(2, 3), 3), (4, 1, 30)),
                                       ((54, Q_(1, 3), 2), (3, 0, 80)), ((80, Q_(1, 4), 2), (6, 4, 175))]:
        first = A_ * r_ ** m_
        S = first / (1 - r_)
        n = symbols('n', integer=True, positive=True)
        val = (math.log(N_ + c_ + 1) - math.log(c_ + 1)) / math.log(b_)
        K = int(round(val)); assert abs(val - K) < 1e-12 and (N_ + c_ + 1) == (c_ + 1) * b_ ** K
        rt_ = '(%s)^r' % fr(r_)
        arg = '(n + %d)/(n + %d)' % (c_ + 1, c_) if c_ else '(n + 1)/n'
        q_ = ''
        parts = [('Find the value of\nsum_(r=%d)^∞ %d × %s' % (m_, A_, rt_),
                  [['M1', 'identifies the first term %d × %s^%d = %s' % (A_, '(%s)' % fr(r_), m_, fr(first))],
                   ['M1', 'uses S∞ = a/(1 - r) with r = %s' % fr(r_)],
                   ['A1', fr(S)]]),
                 ('Show that\nsum_(n=1)^%d log_%d(%s) = %d' % (N_, b_, arg, K),
                  [['M1', 'writes each term as log_%d(n + %d) - log_%d(n + %d), or combines into one log of a product' % (b_, c_ + 1, b_, c_) if c_ else 'writes each term as log_%d(n + 1) - log_%d n, or combines into one log of a product' % (b_, b_)],
                   ['M1', 'shows the cancelling: the sum is log_%d %d - log_%d %d' % (b_, N_ + c_ + 1, b_, c_ + 1) if c_ else 'shows the cancelling: the sum is log_%d %d' % (b_, N_ + 1)],
                   ['A1*', 'log_%d %d = %d, cso' % (b_, (N_ + c_ + 1) // (c_ + 1), K)]])]
        out.append(item(INF, 1780, 'Answer both parts of this question.', parts=parts, source='2019 P2 Q8', tpl='mk144_sigma_log',
                        expl='(a) The series starts at r = %d, so the first term is %d × %s^%d = %s, and S∞ = %s/(1 - %s) = %s. (b) Each term is a difference of two logs, so the sum telescopes to log_%d(%d/%d) = log_%d %d = %d. Twin of 2019 P2 Q8.' % (
                            m_, A_, '(%s)' % fr(r_), m_, fr(first), pf(first), fr(r_), fr(S), b_, N_ + c_ + 1, c_ + 1, b_, (N_ + c_ + 1) // (c_ + 1), K)))
    return out


# ---------------------------------------------------------------- 2020 Nov P1 Q5: arithmetic, then geometric, model of the same data
def f_gears():
    out = []
    # (intro, noun, quantity text, units, n terms, first, last, AP term asked, GP term asked)
    for intro, noun, what, u, n_, a_, l_, ka, kg in [
            ('A bicycle has eight gears.', 'gear', 'The fastest comfortable speed of the bicycle', 'km h^-1', 8, 12, 47, 4, 6),
            ('A set of drill bits has seven bits, numbered 1 to 7 in order of size.', 'bit', 'The diameter of', 'mm', 7, 3, 15, 3, 5),
            ('A xylophone has ten bars, numbered 1 to 10 from the longest.', 'bar', 'The length of', 'cm', 10, 40, 16, 6, 3),
            ('A car has five forward gears.', 'gear', 'The fastest speed of the car', 'km h^-1', 5, 32, 140, 2, 4),
            ('A ladder has nine rungs, numbered 1 to 9 from the bottom.', 'rung', 'The width of', 'cm', 9, 60, 35, 4, 6)]:
        d = Q_(l_ - a_, n_ - 1); ap = a_ + (ka - 1) * d
        r_ = (Q_(l_, a_)) ** Q_(1, n_ - 1); gp = float(a_ * r_ ** (kg - 1))
        assert not bad(gp, 1) and not bad(float(ap), 1)
        ords = {1: '1st', 2: '2nd', 3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th', 8: '8th', 9: '9th', 10: '10th'}
        if noun == 'gear':
            b1 = '%s\n%s\n● in 1st gear is %d %s\n● in %s gear is %d %s' % (intro, what, a_, u, ords[n_], l_, u)
            s1 = 'the fastest speed of the car in successive gears' if 'car' in what else 'the fastest comfortable speed in successive gears'
            sp = 'fastest speed' if 'car' in what else 'fastest comfortable speed'
            asks = ('find the %s in %s gear.' % (sp, ords[ka]), 'find the %s in %s gear.' % (sp, ords[kg]))
        else:
            b1 = '%s\n%s\n● %s 1 is %d %s\n● %s %d is %d %s' % (intro, what + ' ' + noun, noun, a_, u, noun, n_, l_, u)
            s1 = 'the %s of successive %ss' % ('diameter' if noun == 'bit' else 'length' if noun == 'bar' else 'width', noun)
            asks = ('find the %s of %s %d.' % (s1.split()[1], noun, ka), 'find the %s of %s %d.' % (s1.split()[1], noun, kg))
        b1 = b1.replace('The diameter of bit\n', 'The diameter of the bits\n').replace('The length of bar\n', 'The length of the bars\n').replace('The width of rung\n', 'The width of the rungs\n')
        q_ = b1
        parts = [('Given that %s is modelled by an arithmetic sequence,\n%s' % (s1, asks[0]),
                  [['M1', 'uses %d + %dd = %d' % (a_, n_ - 1, l_)],
                   ['M1', 'uses %d + %dd with their d = %s' % (a_, ka - 1, fr(d))],
                   ['A1', '%s %s' % (round(float(ap), 1) if d.q != 1 else int(ap), u)]]),
                 ('Given that %s is modelled by a geometric sequence,\n%s' % (s1, asks[1]),
                  [['M1', 'uses %dr^%d = %d' % (a_, n_ - 1, l_)],
                   ['M1', 'uses %dr^%d with their r = %.4f' % (a_, kg - 1, float(r_))],
                   ['A1', '%.1f %s' % (gp, u)]])]
        out.append(item(NTH, 1640, q_, parts=parts, source='2020 Nov P1 Q5', tpl='mk144_gears',
                        expl='Arithmetic: %d + %dd = %d gives d = %s, so term %d is %d + %d(%s) = %s %s. Geometric: %dr^%d = %d gives r = (%d/%d)^(1/%d) = %.4f, so term %d is %d × %.4f^%d = %.1f %s. Twin of 2020 Nov P1 Q5.' % (
                            a_, n_ - 1, l_, fr(d), ka, a_, ka - 1, fr(d), round(float(ap), 1) if d.q != 1 else int(ap), u, a_, n_ - 1, l_, l_, a_, n_ - 1, float(r_), kg, a_, float(r_), kg - 1, gp, u)))
    return out


# ---------------------------------------------------------------- 2021 Nov P1 Q5: geometric profit model
def f_profit():
    out = []
    for what, P, g, T_, N_ in [('a profit of £15 000 in its first year of trading, Year 1', 15000, 6, 40000, 25),
                               ('a profit of £25 000 in its first year of trading, Year 1', 25000, 4, 50000, 15),
                               ('a profit of £40 000 in its first year of trading, Year 1', 40000, 5, 100000, 20),
                               ('a profit of £12 000 in its first year of trading, Year 1', 12000, 10, 60000, 12),
                               ('a profit of £30 000 in its first year of trading, Year 1', 30000, 3, 45000, 25)]:
        R = 1 + Q_(g, 100)
        y3 = P * R ** 2; assert y3.q == 1
        nn = 1 + math.log(T_ / P) / math.log(float(R))
        yr = math.ceil(nn); assert yr - nn > 0.08 and nn - math.floor(nn) > 0.08
        S = float(P * (R ** N_ - 1) / (R - 1))
        f = S / 1000; assert abs(f - math.floor(f) - 0.5) > 0.03
        S_r = int(round(S / 1000)) * 1000
        q_ = NC_D + '\nA company made %s\nA model for future trading predicts that the yearly profit will increase by %d%% each year, so that the yearly profits will form a geometric sequence.\nAccording to the model,' % (what, g)
        parts = [('show that the profit for Year 3 will be %s' % money(y3),
                  [['B1*', '%s × %s^2 = %s' % (money(P), dec(R), money(y3))]]),
                 ('find the first year when the yearly profit will exceed %s' % money(T_),
                  [['M1', 'sets up %d × %s^(n - 1) > %d (or =)' % (P, dec(R), T_)],
                   ['M1', 'uses logs correctly: n - 1 > log(%s)/log %s' % (fr(Q_(T_, P)), dec(R))],
                   ['A1', 'n = %.2f..., so Year %d' % (nn, yr)]]),
                 ('find the total profit for the first %d years of trading, giving your answer to the nearest £1000' % N_,
                  [['M1', 'uses S_n = %d(%s^%d - 1)/(%s - 1)' % (P, dec(R), N_, dec(R))],
                   ['A1', money(S_r)]])]
        out.append(item(CTX, 1660, q_, parts=parts, source='2021 Nov P1 Q5', tpl='mk144_profit',
                        expl='The nth year profit is %d × %s^(n - 1). Solving %d × %s^(n - 1) = %d with logs gives n = %.2f, so the first whole year is Year %d (not %.1f and not Year %d). The total for %d years is %d(%s^%d - 1)/(%s - 1) = %.0f, which is %s to the nearest £1000. Twin of 2021 Nov P1 Q5.' % (
                            P, dec(R), P, dec(R), T_, nn, yr, nn, yr - 1, N_, P, dec(R), N_, dec(R), S, money(S_r))))
    return out


# ---------------------------------------------------------------- 2021 Nov P2 Q9: sum to infinity with cos(180n°)
def f_cos_sum():
    out = []
    for r_, m_ in [(Q_(2, 3), 2), (Q_(1, 2), 3), (Q_(3, 5), 2), (Q_(4, 5), 3), (Q_(2, 5), 1)]:
        S = (-r_) ** m_ / (1 + r_)
        num = sum(float((-r_) ** n) for n in range(m_, 400))
        assert abs(num - float(S)) < 1e-12
        q_ = 'Show that\nsum_(n=%d)^∞ (%s)^n cos(180n°) = %s' % (m_, fr(r_), fr(S))
        out.append(item(INF, 1900, q_, scheme=[['B1', 'recognises cos(180n°) = (-1)^n, so the terms alternate in sign'],
                                               ['M1', 'identifies a geometric series with first term %s and common ratio -%s, and uses S∞ = a/(1 - r)' % (fr((-r_) ** m_), fr(r_))],
                                               ['A1*', '%s/(1 + %s) = %s, cso' % (pf((-r_) ** m_), fr(r_), fr(S))]],
                        source='2021 Nov P2 Q9', tpl='mk144_cos_sum',
                        expl='cos(180n°) is 1 for even n and -1 for odd n, so the sum is a geometric series with ratio -%s. The first term (n = %d) is %s. S∞ = %s/(1 - (-%s)) = %s. Twin of 2021 Nov P2 Q9.' % (
                            fr(r_), m_, fr((-r_) ** m_), pf((-r_) ** m_), fr(r_), fr(S))))
    return out


# ---------------------------------------------------------------- 2023 P1 Q9: three terms linear in k, converging root
def lin(a, b):
    return poly_txt([(a, 'k'), (b, '')]) if a > 0 else ('%d - %s' % (b, co(-a, 'k')) if b else co(a, 'k'))


def f_k_linear():
    out = []
    for (a1, b1), (a2, b2), (a3, b3) in SEARCHED_K:
        u1, u2, u3 = a1 * k + b1, a2 * k + b2, a3 * k + b3
        eq = expand(u2 ** 2 - u1 * u3)
        p_ = Poly(eq, k); c = p_.all_coeffs()
        g_ = math.gcd(*[int(v) for v in c]); c = [int(v) // g_ for v in c]
        if c[0] < 0: c = [-v for v in c]
        roots = solve(eq, k)
        good = [rv for rv in roots if abs(u2.subs(k, rv) / u1.subs(k, rv)) < 1]
        badr = [rv for rv in roots if rv not in good]
        assert len(good) == 1 and len(badr) == 1
        kv = good[0]; rr = u2.subs(k, kv) / u1.subs(k, kv); rb = u2.subs(k, badr[0]) / u1.subs(k, badr[0])
        a_ = u1.subs(k, kv); S = a_ / (1 - rr)
        quad = poly_txt([(c[0], 'k^2'), (c[1], 'k'), (c[2], '')]) + ' = 0'
        q_ = 'The first three terms of a geometric sequence are\n%s,   %s,   %s\nwhere k is a constant.' % (lin(a1, b1), lin(a2, b2), lin(a3, b3))
        parts = [('Show that k satisfies the equation\n%s' % quad,
                  [['M1', '(%s)^2 = (%s)(%s), or equates the ratios' % (lin(a2, b2), lin(a1, b1), lin(a3, b3))],
                   ['A1*', '%s, cso' % quad]]),
                 ('Given that the sequence converges,\n(i) find the value of k, giving a reason for your answer,\n(ii) find the value of S∞',
                  [['M1', 'solves the quadratic: k = %s or k = %s, and finds the common ratio for at least one value' % (fr(roots[0]), fr(roots[1]))],
                   ['A1', 'k = %s because r = %s, so |r| < 1 (k = %s gives r = %s, so that sequence diverges)' % (fr(kv), fr(rr), fr(badr[0]), fr(rb))],
                   ['B1', 'first term %s' % fr(a_)],
                   ['M1', 'S∞ = %s/(1 - (%s))' % (fr(a_), fr(rr))],
                   ['A1', 'S∞ = %s' % fr(S)]])]
        out.append(item(INF, 1800, q_, parts=parts, source='2023 P1 Q9', tpl='mk144_k_linear',
                        expl='For a geometric sequence, (second term)^2 = (first term)(third term), which gives %s. Its roots are k = %s and k = %s. Only k = %s gives |r| < 1 (r = %s), so the sequence converges for that value. Then a = %s and S∞ = %s. Twin of 2023 P1 Q9.' % (
                            quad, fr(roots[0]), fr(roots[1]), fr(kv), fr(rr), fr(a_), fr(S))))
    return out


SEARCHED_K = [((3, 12), (-3, 18), (1, 14)), ((3, 5), (2, 6), (1, 9)), ((3, -4), (-2, 0), (1, 6)), ((2, 6), (-3, 7), (3, -1)), ((2, 0), (-1, -3), (2, 16))]


# ---------------------------------------------------------------- 2024 P1 Q9: terms are powers with exponents linear in k
def f_indices():
    out = []
    # base b, terms b^(e1), (b^2)^(e2) or (b^3)^(e2), b^(e3) with e = (coef k, const)
    for b_, pw, e1, e2, e3 in SEARCHED_I:
        E1 = e1[0] * k + e1[1]; E2 = pw * (e2[0] * k + e2[1]); E3 = e3[0] * k + e3[1]
        kv = solve(2 * E2 - E1 - E3, k)[0]
        t1, t2, t3 = [Q_(b_) ** v.subs(k, kv) for v in (E1, E2, E3)]
        rr = t2 / t1; assert 0 < rr < 1 and t3 / t2 == rr
        S = t1 / (1 - rr)
        B2 = b_ ** pw
        q_ = 'The first 3 terms of a geometric sequence are\n%d^(%s),   %d^(%s),   %d^(%s)\nwhere k is a constant.' % (b_, lin(*e1), B2, lin(*e2), b_, lin(*e3))
        parts = [('Using algebra and making your reasoning clear, prove that k = %s' % fr(kv),
                  [['M1', 'uses a correct property, e.g. %d^(%s)/%d^(%s) = %d^(%s)/%d^(%s), or (second term)^2 = (first term)(third term)' % (B2, lin(*e2), b_, lin(*e1), b_, lin(*e3), B2, lin(*e2))],
                   ['M1', 'writes every term as a power of %d and equates the indices: %s' % (b_, str(expand(2 * E2)).replace('*', '') + ' = ' + str(expand(E1 + E3)).replace('*', ''))],
                   ['A1*', 'k = %s, cso' % fr(kv)]]),
                 ('Hence find the sum to infinity of the geometric sequence.',
                  [['M1', 'finds the first term and the common ratio: %s and %s' % (fr(t1), fr(rr))],
                   ['M1', 'uses S∞ = a/(1 - r)'],
                   ['A1', fr(S)]])]
        out.append(item(INF, 1780, q_, parts=parts, source='2024 P1 Q9', tpl='mk144_indices',
                        expl='Write every term as a power of %d: the middle term is %d^(%s). Equal ratios means the middle index is the mean of the other two, so k = %s. Then the terms are %s, %s, %s with r = %s, and S∞ = %s/(1 - %s) = %s. Twin of 2024 P1 Q9.' % (
                            b_, b_, str(expand(E2)).replace('*', ''), fr(kv), fr(t1), fr(t2), fr(t3), fr(rr), fr(t1), fr(rr), fr(S))))
    return out


SEARCHED_I = [(5, 2, (4, -7), (-2, 6), (2, -4)), (2, 3, (3, -1), (-2, 4), (3, -5)), (3, 2, (3, -1), (-3, 6), (3, -5)),
              (2, 2, (4, -1), (-1, 3), (2, -2)), (2, 4, (2, 1), (2, -4), (2, -3))]


# ---------------------------------------------------------------- 2026 P1 Q13: trig terms of a geometric sequence
def f_trig_gp():
    out = []
    F = {'sin': sin, 'cos': cos, 'tan': tan, 'cot': cot}
    ords = {2: '2nd', 3: '3rd', 4: '4th', 5: '5th', 6: '6th'}
    for (f1, p2, f2, p3, f3), pos in [(('sin', 2, 'cos', 2, 'cot'), 3), (('cos', sqrt(2), 'sin', 1, 'tan'), 3), (('sin', sqrt(2), 'cos', sqrt(2), 'cot'), 2),
                                      (('tan', 2, 'sin', 2, 'cos'), 2), (('tan', sqrt(2), 'sin', 1, 'cos'), 3)]:
        u = [F[f1](th), p2 * F[f2](th), p3 * F[f3](th)]
        sols = [s_ for s_ in solve(simplify(u[1] ** 2 - u[0] * u[2]), th) if 0 < s_ < pi / 2]
        assert len(sols) == 1
        tv = sols[0]
        uv = [nsimplify(simplify(v.subs(th, tv))) for v in u]
        rr = radsimp(simplify(uv[1] / uv[0])); assert simplify(uv[2] / uv[1] - rr) == 0
        first = radsimp(uv[0] / rr ** (pos - 1))
        terms = [radsimp(first * rr ** i) for i in range(3)]
        S3 = radsimp(simplify(sum(terms)))
        S3t = surd_sum(S3)
        def lbl(p, f):
            return ('%s %s θ' % (sx(p), f)) if p != 1 else '%s θ' % f
        q_ = 'The %s, %s and %s terms of a geometric sequence are\n%s,   %s,   %s\nrespectively, where 0 < θ < π/2' % (ords[pos], ords[pos + 1], ords[pos + 2], lbl(1, f1), lbl(p2, f2), lbl(p3, f3))
        parts = [('Find the exact value of the common ratio of the sequence.',
                  [['M1', 'uses (%s)^2 = (%s)(%s), or equates the two ratios' % (lbl(p2, f2), lbl(1, f1), lbl(p3, f3))],
                   ['M1', 'writes %s θ in terms of sin θ and cos θ and solves for one trig function' % ('cot' if 'cot' in (f1, f3) else 'tan' if 'tan' in (f1, f3) else f3)],
                   ['A1', 'θ = %s' % str(tv).replace('pi', 'π').replace('*', '')],
                   ['A1', 'r = %s' % sx(rr)]]),
                 ('Hence find the exact sum of the first 3 terms of the sequence, giving your answer in simplest form.',
                  [['M1', 'finds the first term: %s ÷ %s = %s' % (sx(uv[0]), sx(rr) if pos == 2 else '(%s)^%d' % (sx(rr), pos - 1), sx(first)) if pos > 1 else 'the first term is %s' % sx(first)],
                   ['M1', 'adds the first three terms: %s + %s + %s' % tuple(sx(v) for v in terms)],
                   ['A1', S3t]])]
        out.append(item(NTH, 1900, q_, parts=parts, source='2026 P1 Q13', tpl='mk144_trig_gp',
                        expl='Consecutive terms satisfy (middle)^2 = (first)(third). Writing %s in terms of sin and cos and dividing by a non-zero factor gives θ = %s, so the terms are %s, %s, %s and r = %s. The first term of the sequence is %s, so the sum of the first 3 terms is %s. Twin of 2026 P1 Q13.' % (
                            'cot θ' if 'cot' in (f1, f3) else 'tan θ', str(tv).replace('pi', 'π').replace('*', ''), sx(uv[0]), sx(uv[1]), sx(uv[2]), sx(rr), sx(first), S3t)))
    return out


FAMILIES = [f_race, f_sigma_log, f_gears, f_profit, f_cos_sum, f_k_linear, f_indices, f_trig_gp]
TPL_RATE = {'mk144_race': 1760, 'mk144_sigma_log': 1780, 'mk144_gears': 1640, 'mk144_profit': 1660, 'mk144_cos_sum': 1900,
            'mk144_k_linear': 1800, 'mk144_indices': 1780, 'mk144_trig_gp': 1900}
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
