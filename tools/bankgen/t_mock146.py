"""Maths mock bank: 1.4.6 Binomial expansion, rational n (18 Dec 2026). Twins of the 7 real 9MA0 questions on this
topic (docs/pure-guide-evidence.md). Same part structure, marks and wording as the real question; scheme codes from
the real schemes where held (2018 P1, 2019 P1, 2021 Nov P1, 2023 P2). Every expansion is checked against a sympy
series, every validity range and every exact value with sympy.
Topic cap is A (grades.js), so the 2023 P2 Q13 twins are rated at the top of A."""
import math
import re
from fractions import Fraction as Fr
from sympy import Rational as R_, symbols, series, sqrt, nsimplify, integrate, log, simplify, Integer
from core import Q, text_key
from t_mock184 import fr, poly_txt

T = '1.4.6 Binomial expansion, rational n'
EXP, APX, VAL, PFR = 'Expanding with rational n', 'Approximations', 'Validity', 'With partial fractions'
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
x = symbols('x')
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_):
        s_ = s_.replace('**', '^').replace('*', ' ').replace('  ', ' ')
        return re.sub(r'(?<![\^\d])(\d+) ([xykt])(?![a-z])', r'\1\2', s_)
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def bco(n, k):
    """generalised binomial coefficient n(n-1)...(n-k+1)/k!"""
    c = Fr(1)
    for i in range(k):
        c = c * (n - i) / (i + 1)
    return c


def bin_terms(n, c, m):
    """coefficients of (1 + c x)^n up to x^(m-1)"""
    return [bco(n, k) * c ** k for k in range(m)]


def ser(expr, m):
    """sympy check: coefficients of expr up to x^(m-1)"""
    s_ = series(expr, x, 0, m).removeO()
    return [Fr(int(nsimplify(s_.coeff(x, k)).p), int(nsimplify(s_.coeff(x, k)).q)) for k in range(m)]


def ptxt(cs):
    """[c0, c1, c2, ...] -> '1 + 4x - 8x^2 + 32x^3'"""
    bodies = ['', 'x', 'x^2', 'x^3', 'x^4']
    return poly_txt([(R_(c.numerator, c.denominator), bodies[k]) for k, c in enumerate(cs)])


def F(v):
    return fr(R_(v.numerator, v.denominator))


def pF(v):
    s_ = F(v)
    return s_ if ('/' not in s_ and not s_.startswith('-')) else '(' + s_ + ')'


def lin1(c):
    """1 + cx as text"""
    return ptxt([Fr(1), Fr(c)])


def at(cs, xv):
    return sum(c * xv ** k for k, c in enumerate(cs))


def sq(fr_):
    """exact square root of a square rational, else None"""
    n, d = fr_.numerator, fr_.denominator
    if n < 0: return None
    rn, rd = math.isqrt(n), math.isqrt(d)
    return Fr(rn, rd) if rn * rn == n and rd * rd == d else None


# ---------------------------------------------------------------- 2020 Nov P1 Q1: sqrt(1 + kx), four terms; explain using x0 for sqrt N
def f_sqrt_four():
    out = []
    for k, x0, N in [(12, Fr(1, 108), 10), (-4, Fr(1, 18), 7), (6, Fr(1, 27), 11), (-12, Fr(1, 48), 3), (2, Fr(1, 32), 17)]:
        cs = bin_terms(Fr(1, 2), Fr(k), 4)
        assert cs == ser(sqrt(1 + k * x), 4)
        inside = 1 + k * x0
        m = sq(Fr(N) / inside)          # sqrt(N) = m * sqrt(inside)
        assert m is not None and m.denominator == 1 and abs(k * x0) < 1
        m = int(m)
        lim = Fr(1, abs(k))
        stem = 'f(x) = √(%s)' % lin1(k)
        q = 'Find the first four terms, in ascending powers of x, of the binomial expansion of f(x), giving each term in simplest form.'
        parts = [(q, [['M1', 'attempts the binomial expansion with n = 1/2: 1 + (1/2)(%s) + ((1/2)(-1/2)/2!)(%s)^2 + ...' % (co_x(k), co_x(k), )],
                      ['B1', ptxt(cs[:2])], ['A1', ptxt(cs)]]),
                 ('Explain how you could use x = %s in the expansion to find an approximation for √%d\nThere is no need to carry out the calculation.' % (F(x0), N),
                  [['B1', 'x = %s is valid since |x| < %s' % (F(x0), F(lim))],
                   ['B1', '√(%s) = √(%s) = √%d/%d, so substitute x = %s into the expansion and multiply the answer by %d' % (
                       lin1(k).replace('x', '(%s)' % F(x0)) if False else '1 %s %s' % ('+' if k > 0 else '-', F(abs(k * x0))), F(inside), N, m, F(x0), m)]])]
        out.append(item(APX, 1610, stem, parts=parts, source='2020 Nov P1 Q1', tpl='mk146_sqrt_four',
                        expl='(1 + kx)^(1/2) = 1 + (1/2)kx - (1/8)k²x² + (1/16)k³x³ with k = %d gives %s. With x = %s, 1 + kx = %s, so √(%s) = √%d/%d and √%d is %d times the value of the series. The value x = %s is allowed because |x| < %s. Twin of 2020 Nov P1 Q1.' % (
                            k, ptxt(cs), F(x0), F(inside), F(inside), N, m, N, m, F(x0), F(lim))))
    return out


def co_x(c):
    """'4x', '-4x', 'x' as a bracket body"""
    return ptxt([Fr(0), Fr(c)]).strip()


# ---------------------------------------------------------------- 2019 P1 Q4: 1/sqrt(c -+ x), three terms; which x not to use, which is most accurate
def f_choose_x():
    out = []
    # (c, sign of x inside, target N, [(x, value of 1/sqrt(c + s x) as a multiple of sqrt N)], order)
    rows = [(9, -1, 2, [Fr(-23), Fr(7), Fr(1)]), (16, -1, 3, [Fr(13), Fr(-32), Fr(4)]), (4, 1, 5, [Fr(16), Fr(1), Fr(-11, 4)]),
            (9, 1, 7, [Fr(-29, 4), Fr(19), Fr(-2)]), (36, -1, 2, [Fr(28), Fr(-14), Fr(-62)])]
    for c, s, N, xs in rows:
        r = math.isqrt(c); assert r * r == c
        cs = [Fr(1, r) * t for t in bin_terms(Fr(-1, 2), Fr(s, c), 3)]
        assert cs == ser(1 / sqrt(c + s * x), 3)
        inside = lin_c(c, s)
        bullets = []
        bad = [v for v in xs if abs(v) >= c]; good = [v for v in xs if abs(v) < c]
        assert len(bad) == 1 and len(good) == 2
        best = min(good, key=abs)
        for v in xs:
            ins = c + s * v
            assert ins > 0
            m = sq(Fr(1) / (ins * N))       # 1/sqrt(ins) = m sqrt(N)
            assert m is not None
            bullets.append('• x = %s because 1/√(%s) = 1/√%s = %s' % (F(v), inside, pF(ins) if ins.denominator != 1 else F(ins),
                                                                    ('√%d/%d' % (N, 1 / m) if (1 / m).denominator == 1 else '%s√%d/%d' % (F(m.numerator), N, m.denominator)) if m.numerator == 1 else '%d√%d/%d' % (m.numerator, N, m.denominator)))
        stem = 'f(x) = 1/√(%s)' % inside
        q = 'Find the first three terms, in ascending powers of x, of the binomial expansion of f(x), giving each coefficient in its simplest form.'
        mid = ('The expansion can be used to find an approximation to √%d\nPossible values of x that could be substituted into this expansion are:\n%s\n'
               'Without evaluating your expansion,' % (N, '\n'.join(bullets)))
        parts = [(q, [['M1', 'takes out a factor of %d^(-1/2): (%s)^(-1/2) = (1/%d)(1 %s x/%d)^(-1/2)' % (c, inside, r, '+' if s > 0 else '-', c)],
                      ['M1', 'uses a correct binomial expansion: 1 + (-1/2)(%s) + ((-1/2)(-3/2)/2!)(%s)^2' % (co_x(Fr(s, c)), co_x(Fr(s, c)))],
                      ['A1', 'two correct terms of %s' % ptxt(cs)], ['A1', ptxt(cs)]]),
                 (mid + '\n(i) state, giving a reason, which of the three values of x should not be used\n(ii) state, giving a reason, which of the three values of x would lead to the most accurate approximation to √%d' % N,
                  [['B1', '(i) x = %s, because the expansion is only valid for |x| < %d' % (F(bad[0]), c)],
                   ['B1', '(ii) x = %s, because it is the value closest to zero, so the later terms are smallest' % F(best)]])]
        out.append(item(VAL, 1640, stem, parts=parts, source='2019 P1 Q4', tpl='mk146_choose_x',
                        expl='(%s)^(-1/2) = (1/%d)(1 %s x/%d)^(-1/2) = %s. The expansion is valid for |x| < %d, so x = %s cannot be used. Of the valid values, x = %s is closest to 0, so it gives the most accurate approximation. Twin of 2019 P1 Q4.' % (
                            inside, r, '+' if s > 0 else '-', c, ptxt(cs), c, F(bad[0]), F(best))))
    return out


def k1(v):
    return '' if v == 1 else str(v)


def lin_c(c, s):
    return '%d %s x' % (c, '+' if s > 0 else '-')


# ---------------------------------------------------------------- 2022 P2 Q7: sqrt(a^2 - bx), four terms; over or underestimate
def f_over_under():
    out = []
    # (a^2, b, x0, N, how): how 'mul' -> sqrt(N) = value / d ; 'div' -> sqrt(N) = d / value
    for A2, b, x0, N in [(9, 8, Fr(1, 8), 2), (4, 5, Fr(2, 5), 2), (9, 2, Fr(3, 2), 6), (16, 9, Fr(1), 7), (16, 5, Fr(1), 11)]:
        a = math.isqrt(A2); assert a * a == A2
        cs = [a * t for t in bin_terms(Fr(1, 2), Fr(-b, A2), 4)]
        assert cs == ser(sqrt(A2 - b * x), 4)
        assert abs(b * x0) < A2 and x0 > 0
        ins = A2 - b * x0
        val = at(cs, x0)
        exact = math.sqrt(ins)
        assert val > exact      # all terms after the first are negative: the series overestimates sqrt(ins)
        m = sq(ins / N)         # sqrt(ins) = m sqrt(N), m a whole number
        assert m is not None and m.denominator == 1
        m = int(m)
        verdict = 'overestimate'
        assert val / m > math.sqrt(N)
        reason = ('x = %s is positive, so every term after the first is negative and the series is greater than √%s, %s' % (
            F(x0), F(ins), 'so the approximation to √%d is an overestimate' % N if m == 1 else 'and dividing by %d keeps it an overestimate of √%d' % (m, N)))
        stem = 'f(x) = √(%d - %dx)' % (A2, b)
        q = 'Find the first four terms, in ascending powers of x, of the binomial expansion of f(x), writing each term in simplest form.'
        parts = [(q, [['B1', 'takes out a factor of %d: √(%d - %dx) = %d(1 - %s)^(1/2)' % (a, A2, b, a, co_x(Fr(b, A2)))],
                      ['M1', 'correct binomial structure: 1 + (1/2)(%s) + ((1/2)(-1/2)/2!)(%s)^2 + ((1/2)(-1/2)(-3/2)/3!)(%s)^3' % ((co_x(Fr(-b, A2)),) * 3)],
                      ['A1', 'two correct simplified terms of %s' % ptxt(cs)], ['A1', ptxt(cs)]]),
                 ('A student uses this expansion with x = %s to find an approximation for √%d\nUsing the answer to part (a) and without doing any calculations,\n'
                  'state whether this approximation will be an overestimate or an underestimate of √%d giving a brief reason for your answer.' % (F(x0), N, N),
                  [['B1', '%s, because %s' % (verdict.capitalize(), reason)]])]
        out.append(item(APX, 1660, stem, parts=parts, source='2022 P2 Q7', tpl='mk146_over_under',
                        expl='√(%d - %dx) = %d(1 - %s)^(1/2) = %s. With x = %s every term after the first is negative, so the series is bigger than √%s. The approximation to √%d is an %s. Twin of 2022 P2 Q7.' % (
                            A2, b, a, co_x(Fr(b, A2)), ptxt(cs), F(x0), F(ins), N, verdict)))
    return out


# ---------------------------------------------------------------- 2024 P1 Q2: (1 + kx)^(1/2), four terms; why x0 should not be used
def f_invalid_x():
    out = []
    for k, x0, N in [(-6, Fr(-1, 3), 3), (4, Fr(1), 5), (-8, Fr(-1, 4), 3), (3, Fr(2), 7), (-5, Fr(-1), 6)]:
        cs = bin_terms(Fr(1, 2), Fr(k), 4)
        assert cs == ser(sqrt(1 + k * x), 4)
        assert 1 + k * x0 == N and abs(k * x0) > 1
        stem = 'f(x) = (%s)^(1/2)' % lin1(k)
        q = 'Find, in ascending powers of x, the first four terms of the binomial expansion of f(x), giving each term in simplest form.'
        parts = [(q, [['M1', 'correct binomial structure: 1 + (1/2)(%s) + ((1/2)(-1/2)/2!)(%s)^2 + ((1/2)(-1/2)(-3/2)/3!)(%s)^3' % ((co_x(k),) * 3)],
                      ['A1', 'two correct simplified terms of %s' % ptxt(cs)], ['A1', ptxt(cs)]]),
                 ('Give a reason why x = %s should not be used in the expansion to find an approximation to √%d' % (F(x0), N),
                  [['B1', 'the expansion is only valid for |x| < %s, and |%s| > %s' % (F(Fr(1, abs(k))), F(x0), F(Fr(1, abs(k))))]])]
        out.append(item(VAL, 1600, stem, parts=parts, source='2024 P1 Q2', tpl='mk146_invalid_x',
                        expl='(%s)^(1/2) = %s. The expansion is valid only for |%s| < 1, that is |x| < %s. x = %s gives √%d but lies outside this range. Twin of 2024 P1 Q2.' % (
                            lin1(k), ptxt(cs), co_x(k), F(Fr(1, abs(k))), F(x0), N)))
    return out


# ---------------------------------------------------------------- 2018 P1 Q11: sqrt((1 + ax)/(1 - bx)) ~ 1 + px + qx^2; invalid x; substitute to approximate sqrt N
def f_two_brackets():
    out = []
    # (sign, a, b, N, invalid x, valid x)
    for sg, a, b, N, x1, x2 in [(1, 6, 1, 5, Fr(4, 11), Fr(1, 29)), (1, 5, 1, 7, Fr(1, 2), Fr(1, 22)), (-1, 4, 1, 6, Fr(-1, 2), Fr(1, 14)),
                                (1, 2, 1, 10, Fr(3, 4), Fr(1, 28)), (1, 4, 2, 5, Fr(2, 7), Fr(1, 26))]:
        A, B = sg * a, -sg * b          # (1 + A x)/(1 + B x)
        top = bin_terms(Fr(1, 2), Fr(A), 3); bot = bin_terms(Fr(-1, 2), Fr(B), 3)
        cs = [top[0] * bot[0], top[0] * bot[1] + top[1] * bot[0], top[0] * bot[2] + top[1] * bot[1] + top[2] * bot[0]]
        assert cs == ser(sqrt((1 + A * x) / (1 + B * x)), 3) and cs[1] != 0 and cs[2] != 0
        lim = min(Fr(1, a), Fr(1, b)); tight = lin1(A) if Fr(1, a) < Fr(1, b) else lin1(B)
        assert (1 + A * x1) / (1 + B * x1) == N and abs(x1) >= lim and abs(x2) < lim
        ratio = (1 + A * x2) / (1 + B * x2)
        rhs = at(cs, x2)
        m = sq(Fr(N) / ratio)
        if m is not None:       # sqrt(ratio) = sqrt(N)/m
            ans = rhs * m; r_ = Fr(1) / m; lhs = ('' if r_.numerator == 1 else str(r_.numerator)) + '√%d' % N + ('' if r_.denominator == 1 else '/%d' % r_.denominator)
            fin = 'so √%d ≈ %s × %s = %s' % (N, F(m), F(rhs), F(ans))
        else:
            m = sq(ratio * N)   # sqrt(ratio) = m/sqrt(N)
            assert m is not None
            ans = m / rhs; lhs = '%s/√%d' % (F(m), N)
            fin = 'so √%d ≈ %s ÷ %s = %s' % (N, F(m), F(rhs), F(ans))
        assert abs(float(ans) - math.sqrt(N)) < 0.012, (N, float(ans))
        expr = '√((%s)/(%s))' % (lin1(A), lin1(B))
        stem = 'f(x) = %s' % expr
        q = 'Use binomial expansions to show that\nf(x) ≈ %s' % ptxt(cs)
        mid = 'A student substitutes x = %s into both sides of the approximation shown in part (a) in an attempt to find an approximation to √%d\n' % (F(x1), N)
        parts = [(q, [['M1', 'writes as (%s)^(1/2)(%s)^(-1/2)' % (lin1(A), lin1(B))],
                      ['M1', 'attempts both binomial expansions, each with a correct structure'],
                      ['A1', '(%s)^(1/2) = %s' % (lin1(A), ptxt(top))], ['A1', '(%s)^(-1/2) = %s' % (lin1(B), ptxt(bot))],
                      ['dM1', 'multiplies out and collects terms up to x^2'], ['A1*', '%s ≈ %s cso' % (expr, ptxt(cs))]]),
                 (mid + 'Give a reason why the student should not use x = %s' % F(x1),
                  [['B1', 'the expansion of (%s)^(%s) is only valid for |x| < %s, and x = %s is outside this' % (tight, '1/2' if tight == lin1(A) else '-1/2', F(lim), F(x1))]]),
                 ('Substitute x = %s into\n%s = %s\nto obtain an approximation to √%d. Give your answer as a fraction in its simplest form.' % (F(x2), expr, ptxt(cs), N),
                  [['M1', 'left-hand side: √(%s) = %s' % (F(ratio), lhs)], ['M1', 'right-hand side: %s' % F(rhs)], ['A1', '√%d ≈ %s cao' % (N, F(ans))]])]
        out.append(item(APX, 1760, stem, parts=parts, source='2018 P1 Q11', tpl='mk146_two_brackets',
                        expl='(%s)^(1/2) = %s and (%s)^(-1/2) = %s; multiplying gives %s. The expansion is valid for |x| < %s, so x = %s cannot be used. With x = %s the left side is √(%s) = %s and the right side is %s, %s. Twin of 2018 P1 Q11.' % (
                            lin1(A), ptxt(top), lin1(B), ptxt(bot), ptxt(cs), F(lim), F(x1), F(x2), F(ratio), lhs, F(rhs), fin)))
    return out


# ---------------------------------------------------------------- 2021 Nov P1 Q9: repeated-factor partial fractions with A = 0, then binomial
def f_pf_binomial():
    out = []
    # f(x) = A/(px + q) + B/(px + q)^2 + C/(r + s x), A = 0
    for p, q_, r, s, B, C in [(3, 2, 1, -4, 2, 1), (2, 3, 1, -1, 3, 2), (1, 4, 1, -3, 8, 1), (4, 3, 1, 2, 3, 2), (5, 3, 2, -1, 3, 4)]:
        num = [B * r + C * q_ * q_, B * s + 2 * C * p * q_, C * p * p]          # constant, x, x^2
        num = num[::-1]                                                        # x^2, x, constant
        fx = (num[0] * x ** 2 + num[1] * x + num[2]) / ((p * x + q_) ** 2 * (r + s * x))
        # check the partial fractions
        assert simplify(fx - (B / (p * x + q_) ** 2 + C / (r + s * x))) == 0
        t1 = [Fr(B, q_ * q_) * t for t in bin_terms(Fr(-2), Fr(p, q_), 3)]
        t2 = [Fr(C, r) * t for t in bin_terms(Fr(-1), Fr(s, r), 3)]
        cs = [t1[k] + t2[k] for k in range(3)]
        assert cs == ser(fx, 3)
        lim = min(Fr(q_, p), Fr(r, abs(s)))
        numtxt = poly_txt([(num[0], 'x^2'), (num[1], 'x'), (num[2], '')])
        den = '(%dx + %d)^2(%s)' % (p, q_, poly_txt([(r, ''), (s, 'x')])) if p != 1 else '(x + %d)^2(%s)' % (q_, poly_txt([(r, ''), (s, 'x')]))
        den = den.replace('1x', 'x') if p == 1 else den
        pq = ('%dx + %d' % (p, q_)) if p != 1 else 'x + %d' % q_
        rs = poly_txt([(r, ''), (s, 'x')])
        ex1, ex2 = F(Fr(-q_, p)), F(Fr(-r, s))
        q = ('f(x) = (%s)/(%s)    x ≠ %s, x ≠ %s\nGiven that f(x) can be expressed in the form\nA/(%s) + B/(%s)^2 + C/(%s)\nwhere A, B and C are constants'
             % (numtxt, den, ex1, ex2, pq, pq, rs))
        parts = [('(i) find the value of B and the value of C\n(ii) show that A = 0',
                  [['M1', 'writes %s ≡ A(%s)(%s) + B(%s) + C(%s)^2 and substitutes x = %s or x = %s' % (numtxt, pq, rs, rs, pq, ex1, ex2)],
                   ['A1', 'B = %d and C = %d' % (B, C)], ['M1', 'compares coefficients of x^2 or the constant terms, or substitutes another value of x'],
                   ['A1*', 'A = 0 from correct work']]),
                 ('(i) Use binomial expansions to show that, in ascending powers of x\nf(x) = p + qx + rx^2 + …\nwhere p, q and r are simplified fractions to be found.\n(ii) Find the range of values of x for which this expansion is valid.',
                  [['M1', 'attempts the binomial expansions of (%s)^(-2) and (%s)^(-1)' % (pq, rs)],
                   ['M1', 'takes out %d^(-2): (%s)^(-2) = (1/%d)(1 + %s)^(-2)' % (q_, pq, q_ * q_, co_x(Fr(p, q_)))] if q_ != 1 else ['M1', 'correct structure for (1 + %s)^(-2)' % co_x(p)],
                   ['A1', 'one correct expansion: %s(%s)^(-2) = %s or %s(%s)^(-1) = %s' % (k1(B), pq, ptxt(t1), k1(C), rs, ptxt(t2))],
                   ['M1', 'adds their two expansions'], ['dM1', 'collects terms in x and x^2'],
                   ['A1', 'p = %s, q = %s, r = %s' % (F(cs[0]), F(cs[1]), F(cs[2]))],
                   ['B1', '|x| < %s' % F(lim)]])]
        out.append(item(PFR, 1800, q, parts=parts, source='2021 Nov P1 Q9', tpl='mk146_pf_binomial',
                        expl='%s ≡ A(%s)(%s) + B(%s) + C(%s)^2. x = %s gives B = %d, x = %s gives C = %d, and the x^2 terms give A = 0. Then %s(%s)^(-2) = %s and %s(%s)^(-1) = %s, so f(x) = %s. Valid for |x| < %s (the tighter of %s and %s). Twin of 2021 Nov P1 Q9.' % (
                            numtxt, pq, rs, rs, pq, ex1, B, ex2, C, k1(B), pq, ptxt(t1), k1(C), rs, ptxt(t2), ptxt(cs), F(lim), F(Fr(q_, p)), F(Fr(r, abs(s))))))
    return out


# ---------------------------------------------------------------- 2023 P2 Q13: (c + x)^(-2), three terms; estimate an integral of kx/(c + x)^2; exact a ln b + c
def f_integrate():
    out = []
    for c, k, lo, hi in [(2, 4, Fr(1, 10), Fr(3, 10)), (4, 8, Fr(1, 5), Fr(1, 2)), (5, 10, Fr(1, 5), Fr(3, 5)), (6, 12, Fr(1, 5), Fr(4, 5)), (8, 8, Fr(1, 2), Fr(1))]:
        cs = [Fr(1, c * c) * t for t in bin_terms(Fr(-2), Fr(1, c), 3)]
        assert cs == ser((c + x) ** -2, 3)
        # integrand k x (c0 + c1 x + c2 x^2) -> integral terms
        ic = [k * cs[j] / (j + 2) for j in range(3)]            # coefficients of x^2, x^3, x^4
        est = sum(ic[j] * (hi ** (j + 2) - lo ** (j + 2)) for j in range(3))
        exact = integrate(k * x / (c + x) ** 2, (x, R_(lo.numerator, lo.denominator), R_(hi.numerator, hi.denominator)))
        bb = (c + hi) / (c + lo)
        cc = k * c * (1 / (c + hi) - 1 / (c + lo))
        form = k * log(R_(bb.numerator, bb.denominator)) + R_(cc.numerator, cc.denominator)
        assert simplify(exact - form) == 0
        e4 = '%.4g' % float(est)
        f = float(est); d = 3 - int(math.floor(math.log10(abs(f))))
        assert abs(abs(f) * 10 ** d - math.floor(abs(f) * 10 ** d) - 0.5) > 0.03, f
        assert abs(float(exact) - f) / abs(float(exact)) < 0.02 and ('%.4g' % float(exact)) != e4
        lims = (F(lo) if lo.denominator == 1 else '%g' % float(lo), '%g' % float(hi))
        dec = lambda v: '%g' % float(v)
        integ = '∫_(%s)^(%s) %dx/(%d + x)^2 dx' % (dec(lo), dec(hi), k, c)
        q = NC
        t3 = ptxt(cs)
        ib = ptxt([Fr(0), Fr(0)] + ic)
        parts = [('Find the first three terms, in ascending powers of x, of the binomial expansion of\n(%d + x)^(-2)\nwriting each term in simplest form.' % c,
                  [['M1', 'takes out a factor of %d^(-2): %d^(-2)(1 + x/%d)^(-2)' % (c, c, c)],
                   ['M1', 'correct method for the x or x^2 term: (-2)(x/%d) or ((-2)(-3)/2!)(x/%d)^2' % (c, c)],
                   ['A1', 'correct unsimplified expansion of (1 + x/%d)^(-2)' % c], ['A1', t3]]),
                 ('Using the answer to part (a) and using algebraic integration, estimate the value of\n%s\ngiving your answer to 4 significant figures.' % integ,
                  [['M1', 'multiplies their expansion by %dx and integrates: ∫(%s) dx' % (k, ptxt([Fr(0)] + [k * t for t in cs]))],
                   ['A1', ib], ['dM1', 'substitutes %s and %s and subtracts' % (dec(hi), dec(lo))], ['A1', 'awrt %s' % e4]]),
                 ('Find, using algebraic integration, the exact value of\n%s\ngiving your answer in the form a ln b + c, where a, b and c are constants to be found.' % integ,
                  [['M1', 'overall method: uses substitution u = %d + x, parts or partial fractions, integrates to a ln term and uses the limits' % c],
                   ['M1', 'reaches the form α ln(%d + x) + β/(%d + x)' % (c, c)],
                   ['A1', '%d ln(%d + x) + %d/(%d + x)' % (k, c, k * c, c)],
                   ['ddM1', 'substitutes %s and %s and subtracts' % (dec(hi), dec(lo))],
                   ['A1', '%d ln(%s) %s %s' % (k, F(bb), '-' if cc < 0 else '+', F(abs(cc)))]])]
        out.append(item(APX, 1840, q, parts=parts, source='2023 P2 Q13', tpl='mk146_integrate',
                        expl='(%d + x)^(-2) = %s. Then %dx times this integrates to %s, and between %s and %s this gives %s (4 s.f.). Exactly, %dx/(%d + x)^2 = %d/(%d + x) - %d/(%d + x)^2, which integrates to %d ln(%d + x) + %d/(%d + x), so the integral is %d ln(%s) %s %s = %.6f. Twin of 2023 P2 Q13.' % (
                            c, t3, k, ib, dec(lo), dec(hi), e4, k, c, k, c, k * c, c, k, c, k * c, c, k, F(bb), '-' if cc < 0 else '+', F(abs(cc)), float(exact))))
    return out


FAMILIES = [f_sqrt_four, f_choose_x, f_over_under, f_invalid_x, f_two_brackets, f_pf_binomial, f_integrate]
TPL_RATE = {'mk146_sqrt_four': 1610, 'mk146_choose_x': 1640, 'mk146_over_under': 1660, 'mk146_invalid_x': 1600,
            'mk146_two_brackets': 1760, 'mk146_pf_binomial': 1800, 'mk146_integrate': 1840}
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
