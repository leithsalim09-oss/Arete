"""Maths mock bank: 1.1.0 Methods of proof (23 Dec 2026).
Real questions twinned here (docs/pure-guide-evidence.md, docs/papers/): 2019 P1 Q10, 2020 Nov P1 Q16, 2021 Nov P1 Q15,
2022 P1 Q7, 2022 P2 Q11, 2023 P1 Q14, 2023 P2 Q15, 2025 P1 Q8 and 2026 P1 Q15. The other real 1.1.0 shapes already live
elsewhere: 2018 P2 Q3 (1.2.6), 2022 P1 Q13 (1.4.3), 2024 P1 Q15 (1.2.2), 2024 P2 Q15 (1.7.4), 2025 P1 Q4 (1.2.5).
Spec 1.1 fill: disproof by counter example and proof by deduction, in the 2018 P2 Q3 / 2023 P1 Q14 layouts, plus the
spec's own contradiction examples (irrationality of a root, infinitely many primes, irrational logs) as "a student's
start" questions in the 2026 P1 Q15 layout.
Every algebraic line in a scheme is expanded with SymPy and every claim (parity, divisibility, counter examples, factor
pairs, inequality ranges) is checked by brute force over a range of integers or a fine grid of reals."""
import math
import itertools
from sympy import symbols, expand, Rational, isprime, sqrt, simplify, Poly, sstr, nsimplify
from core import Q, text_key

T = '1.1.0 Methods of proof'
DED, EXH, CON, CEX = 'Proof by deduction', 'Proof by exhaustion', 'Proof by contradiction', 'Disproof by counter example'
RATE = {}
k, n, m, p, q = symbols('k n m p q', integer=True)


def item(sub, rate, q_, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_): return s_.replace('  ', ' ')
    if parts: parts = [(tidy(a), [[c[0], tidy(c[1])] for c in b]) for a, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q_), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def P(e, v=None):
    """polynomial -> exam text, highest power first: 4k^2 + 4k + 3"""
    e = expand(e)
    syms = sorted(e.free_symbols, key=str)
    if not syms: return str(e)
    v = v or syms[0]
    terms = Poly(e, *syms).terms()
    out = []
    for mon, c in terms:
        body = ''.join(('%s' % s_) + ('^%d' % d_ if d_ > 1 else '') for s_, d_ in zip(syms, mon) if d_)
        c = int(c) if Rational(c).q == 1 else c
        a = abs(c)
        txt = (str(a) if (a != 1 or not body) else '') + body
        out.append(('- ' if c < 0 else '+ ') + txt)
    s_ = ' '.join(out)
    return s_[2:] if s_.startswith('+ ') else '-' + s_[2:]


def form(e, mod, var):
    """e = mod(...) + r with the remainder written as the question wants: 2(2k^2 + 2k) + 1"""
    e = expand(e)
    c0 = e.subs(var, 0)
    r = int(c0) % mod
    rest = expand((e - r) / mod)
    assert all(Rational(c).q == 1 for c in Poly(rest, var).coeffs()), (e, mod)
    return '%d(%s)%s' % (mod, P(rest), (' + %d' % r) if r else ''), r


# ---------------------------------------------------------------- 2023 P1 Q14 / 2022 P2 Q11: odd, even or a multiple of 3 for all n, by cases
def f_cases():
    out = []
    jobs = []
    for a in (1, 3, 5):
        jobs.append(('(n + %d)^3 - n^3' % a, (n + a) ** 3 - n ** 3, 'odd', '2023 P1 Q14'))
    for a in (2, 4):
        jobs.append(('(n + %d)^3 - n^3' % a, (n + a) ** 3 - n ** 3, 'even', '2023 P1 Q14'))
    for c in (5, 3, 7, 1, 9):
        jobs.append(('n(n^2 + %d)' % c, n * (n ** 2 + c), 'even', '2022 P2 Q11'))
    for c in (3, 1, 5):
        jobs.append(('n^2 + %dn + %d' % (c, c), n ** 2 + c * n + c, 'odd', '2022 P2 Q11'))
    for c in (2, 5, 8):
        jobs.append(('n^3 + %dn' % c, n ** 3 + c * n, '3', '2023 P1 Q14'))
    jobs.append(('n^3 - n + 3', n ** 3 - n + 3, '3', '2023 P1 Q14'))
    jobs.append(('2n^3 + n', 2 * n ** 3 + n, '3', '2023 P1 Q14'))
    for txt, e, what, src in jobs:
        mod = 3 if what == '3' else 2
        want = {'odd': 1, 'even': 0, '3': 0}[what]
        assert all(int(e.subs(n, v)) % mod == want for v in range(1, 200)), txt
        if mod == 2:
            cases = [('n = 2k', 2 * k), ('n = 2k + 1', 2 * k + 1)]
        else:
            cases = [('n = 3k', 3 * k), ('n = 3k + 1', 3 * k + 1), ('n = 3k + 2', 3 * k + 2)]
        rows, ex = [], []
        for lab, sub in cases:
            f_, r = form(e.subs(n, sub), mod, k)
            assert r == want
            rows.append((lab, P(e.subs(n, sub)), f_))
        word = {'odd': 'odd', 'even': 'even', '3': 'a multiple of 3'}[what]
        q_ = 'Prove, using algebra, that\n%s\nis %s for all n ∈ ℕ' % (txt, word)
        sch = [['M1', 'considers %s: %s = %s' % (rows[0][0], rows[0][1], rows[0][2])], ['A1', 'which is %s' % word],
               ['dM1', 'considers %s' % ' and '.join('%s: %s = %s' % (a, b, c) for a, b, c in rows[1:])],
               ['A1*', 'every n is covered by these cases, so %s is %s for all n ∈ ℕ' % (txt, word)]]
        rate = 1660 if mod == 3 else 1620
        out.append(item(EXH, rate, q_, scheme=sch, source=src, tpl='mk110_cases3' if mod == 3 else 'mk110_cases',
                        expl='Split into cases. %s. Each case is %s, and every natural number falls into one of the cases, so the result holds for all n.' % (
                            '; '.join('%s gives %s' % (a, c) for a, b, c in rows), word)))
    return out


# ---------------------------------------------------------------- 2019 P1 Q10: proof by cases (not divisible), then always / sometimes / never with a modulus
def mod_pairs():
    got = []
    for a, b, c in itertools.product([2, 3, 4, 5], range(8, 60), range(2, 30)):
        if b % a == 0: continue
        if Rational(b, a) <= c: continue
        lo, hi = Rational(b + c, a + 1), Rational(b - c, a - 1)
        if not lo < hi: continue
        if (hi - lo) > 1: continue
        if lo.q not in (1, 2, 4, 5) or hi.q not in (1, 2, 4, 5): continue
        got.append((a, b, c, lo, hi))
    return got


def fr(v):
    v = Rational(v)
    return str(v.p) if v.q == 1 else '%s' % (float(v) if v.q in (2, 4, 5, 8) else '%d/%d' % (v.p, v.q))


def f_div_mod():
    out = []
    divs = [(4, 2), (4, 6), (4, 5), (4, 1), (4, 10), (3, 1), (3, 4), (3, 7), (4, 13), (3, 10)]
    mp = mod_pairs()
    pick = [mp[i] for i in range(0, len(mp), max(1, len(mp) // 10))][:10]
    for (dv, c), (a, b, cc, lo, hi) in zip(divs, pick):
        e = n ** 2 + c
        assert all(int(e.subs(n, v)) % dv != 0 for v in range(1, 400))
        if dv == 4:
            cases = [('n = 2k', 2 * k), ('n = 2k + 1', 2 * k + 1)]
        else:
            cases = [('n = 3k', 3 * k), ('n = 3k + 1', 3 * k + 1), ('n = 3k + 2', 3 * k + 2)]
        rows = []
        for lab, sub in cases:
            f_, r = form(e.subs(n, sub), dv, k)
            assert r != 0
            rows.append('%s: n^2 + %d = %s' % (lab, c, f_))
        # statement |ax - b| >= x - cc : false exactly on (lo, hi)
        fx = lambda xv: abs(a * xv - b) >= xv - cc
        grid = [i / 400 for i in range(-4000, 40000)]
        bad = [xv for xv in grid if not fx(xv)]
        assert bad and abs(min(bad) - float(lo)) < 0.01 and abs(max(bad) - float(hi)) < 0.01
        mid = (lo + hi) / 2
        q_ = 'In this question you must show all stages of your working.'
        parts = [('Prove that for all n ∈ ℕ, n^2 + %d is not divisible by %d' % (c, dv),
                  [['M1', 'considers %s' % ' and '.join(l for l, _ in cases)], ['A1', rows[0]], ['A1', '; '.join(rows[1:])],
                   ['A1', 'none of these is a multiple of %d, and the cases cover every n, so n^2 + %d is not divisible by %d for all n ∈ ℕ' % (dv, c, dv)]]),
                 ('"Given x ∈ ℝ, the value of |%dx - %d| is greater than or equal to the value of (x - %d)"\nState, giving a reason, if the above statement is always true, sometimes true or never true.' % (a, b, cc),
                  [['M1', 'tries a value where it fails, e.g. x = %s: |%dx - %d| = %s < %s = x - %d' % (fr(mid), a, b, fr(abs(a * mid - b)), fr(mid - cc), cc)],
                   ['A1', 'sometimes true: it is true for x = 0 (%d ≥ %d) but false for %s < x < %s' % (b, -cc, fr(lo), fr(hi))]])]
        out.append(item(EXH, 1720, q_, parts=parts, source='2019 P1 Q10', tpl='mk110_divmod',
                        expl='(i) Every n is 2k or 2k + 1 (or 3k, 3k + 1, 3k + 2): %s. None leaves remainder 0. (ii) The V of y = |%dx - %d| has its vertex at x = %s, where the line y = x - %d is above it; the line is above the V for %s < x < %s, so the statement is sometimes true.' % (
                            '; '.join(rows), a, b, fr(Rational(b, a)), cc, fr(lo), fr(hi))))
    return out


# ---------------------------------------------------------------- 2020 Nov P1 Q16: no positive integers with a^2p^2 - q^2 = N
def f_dsq():
    out = []
    for a, N in [(2, 25), (2, 9), (2, 49), (3, 16), (2, 121), (3, 4), (3, 49), (4, 9), (5, 9), (3, 25), (4, 25), (5, 4)]:
        sols = [(pp, qq) for pp in range(1, N + 2) for qq in range(1, a * pp + 1) if a * a * pp * pp - qq * qq == N]
        if sols: continue
        pairs = [(d, N // d) for d in range(1, int(math.isqrt(N)) + 1) if N % d == 0]
        rows = []
        for d, e in pairs:
            ap, qq = Rational(d + e, 2), Rational(e - d, 2)
            rows.append((d, e, ap / a, qq))
        assert all(not (r[2].q == 1 and r[3].q == 1 and r[3] > 0) for r in rows)
        lhs = '%dp^2 - q^2' % (a * a)
        fac = '(%dp - q)(%dp + q)' % (a, a)
        def why(r):
            d, e, pv, qv = r
            if qv == 0: return '%dp - q = %d, %dp + q = %d gives q = 0, not positive' % (a, d, a, e)
            return '%dp - q = %d, %dp + q = %d gives p = %s, not an integer' % (a, d, a, e, fr(pv) if pv.q != 1 else str(pv))
        q_ = 'Prove by contradiction that there are no positive integers p and q such that\n%s = %d' % (lhs, N)
        sch = [['M1', 'assumes there exist positive integers p and q with %s = %d' % (lhs, N)],
               ['M1', '%s = %d, so %dp - q and %dp + q are a factor pair of %d: %s' % (fac, N, a, a, N, ', '.join('%d and %d' % (d, e) for d, e, _, _ in rows))],
               ['A1', '; '.join(why(r) for r in rows)],
               ['A1', 'every case gives a contradiction, so there are no positive integers p and q with %s = %d' % (lhs, N)]]
        out.append(item(CON, 1760, q_, scheme=sch, source='2020 Nov P1 Q16', tpl='mk110_dsq',
                        expl='Factorise as a difference of two squares: %s = %d. With p, q positive, %dp + q > %dp - q > 0, so the factors are %s. %s. Each contradicts the assumption.' % (
                            fac, N, a, a, ' or '.join('%d × %d' % (d, e) for d, e, _, _ in rows), '; '.join(why(r) for r in rows))))
    return out


# ---------------------------------------------------------------- 2021 Nov P1 Q15: exhaustion for n ≤ K, then contradiction with parity
def f_exh_parity():
    out = []
    ineqs = []
    for A_, B_, pw in itertools.product([1, 2, 3], [2, 3, 4], [2, 3]):
        f = lambda v: (v + A_) ** pw; g = lambda v: B_ ** v
        K = 0
        while K < 12 and f(K + 1) > g(K + 1): K += 1
        if 3 <= K <= 6 and f(K + 1) < g(K + 1): ineqs.append((A_, B_, pw, K))
    pars = [('m^3 + 5', m ** 3 + 5, 'odd', 'even'), ('m^2 + 3', m ** 2 + 3, 'odd', 'even'), ('m^3 - 7', m ** 3 - 7, 'even', 'odd'),
            ('3m^2 + 4', 3 * m ** 2 + 4, 'odd', 'odd'), ('m^3 + 2m + 1', m ** 3 + 2 * m + 1, 'odd', 'even'), ('m^2 + 4m - 3', m ** 2 + 4 * m - 3, 'even', 'odd'),
            ('5m^3 + 2', 5 * m ** 3 + 2, 'odd', 'odd'), ('m^3 + 9', m ** 3 + 9, 'even', 'odd')]
    for (A_, B_, pw, K), (txt, e, given, concl) in zip(ineqs[:8], pars):
        g_ok = 1 if given == 'odd' else 0
        assert all((int(e.subs(m, v)) % 2 == g_ok) == ((v % 2 == 1) == (concl == 'odd')) for v in range(-50, 50))
        vals = ['n = %d: %d > %d' % (v, (v + A_) ** pw, B_ ** v) for v in range(1, K + 1)]
        lhs = '(n + %d)^%d' % (A_, pw)
        opp = 'even' if concl == 'odd' else 'odd'
        sub = 2 * p if opp == 'even' else 2 * p + 1
        ee = expand(e.subs(m, sub))
        f_, r = form(ee, 2, p)
        assert r == (1 - g_ok)
        parts = [('Use proof by exhaustion to show that for n ∈ ℕ, n ≤ %d\n%s > %d^n' % (K, lhs, B_),
                  [['M1', 'tries all of n = 1 to %d: %s' % (K, '; '.join(vals))], ['A1', 'all %d cases are correct and a conclusion is given: %s > %d^n for every n ∈ ℕ with n ≤ %d' % (K, lhs, B_, K)]]),
                 ('Given that %s is %s, use proof by contradiction to show, using algebra, that m is %s.' % (txt, given, concl),
                  [['M1', 'Let m be %s (the assumption is the negation of the conclusion)' % opp], ['M1', 'm = %s, so %s = %s' % (P(sub), txt, P(ee))],
                   ['A1', '%s = %s, which is %s' % (P(ee), f_, 'odd' if r else 'even')],
                   ['A1', 'this contradicts %s being %s, so m is %s' % (txt, given, concl)]])]
        q_ = 'In this question you must show all stages of your working.'
        out.append(item(CON, 1720, q_, parts=parts, source='2021 Nov P1 Q15', tpl='mk110_exhpar',
                        expl='(i) Check every case n = 1 to %d and say so: %s. (ii) Assume the opposite, that m is %s: m = %s gives %s = %s, which is %s, a contradiction. Do not assume "%s is %s": that negates the wrong statement.' % (
                            K, '; '.join(vals), opp, P(sub), txt, f_, 'odd' if r else 'even', txt, 'even' if given == 'odd' else 'odd')))
    return out


# ---------------------------------------------------------------- 2022 P1 Q7: contradiction with parity, then an inequality divided by a negative
def f_contra_ineq():
    out = []
    contras = [
        ('p and q are integers such that pq is even.\nUse algebra to prove by contradiction that at least one of p or q is even.',
         'assumes p and q are both odd: p = 2a + 1 and q = 2b + 1', '(2a + 1)(2b + 1) = 4ab + 2a + 2b + 1 = 2(2ab + a + b) + 1', 'which is odd, contradicting pq even, so at least one of p or q is even'),
        ('n is an integer such that n^2 is even.\nUse algebra to prove by contradiction that n is even.',
         'assumes n is odd: n = 2a + 1', 'n^2 = 4a^2 + 4a + 1 = 2(2a^2 + 2a) + 1', 'which is odd, contradicting n^2 even, so n is even'),
        ('n is an integer such that n^3 is odd.\nUse algebra to prove by contradiction that n is odd.',
         'assumes n is even: n = 2a', 'n^3 = 8a^3 = 2(4a^3)', 'which is even, contradicting n^3 odd, so n is odd'),
        ('p and q are integers such that p + q is odd.\nUse algebra to prove by contradiction that p and q are not both odd.',
         'assumes p and q are both odd: p = 2a + 1 and q = 2b + 1', 'p + q = 2a + 2b + 2 = 2(a + b + 1)', 'which is even, contradicting p + q odd, so p and q are not both odd'),
        ('p and q are integers such that p^2 + q^2 is odd.\nUse algebra to prove by contradiction that p and q are not both even.',
         'assumes p and q are both even: p = 2a and q = 2b', 'p^2 + q^2 = 4a^2 + 4b^2 = 2(2a^2 + 2b^2)', 'which is even, contradicting p^2 + q^2 odd, so p and q are not both even'),
        ('n is an integer such that 3n + 5 is even.\nUse algebra to prove by contradiction that n is odd.',
         'assumes n is even: n = 2a', '3n + 5 = 6a + 5 = 2(3a + 2) + 1', 'which is odd, contradicting 3n + 5 even, so n is odd'),
    ]
    a_, b_ = symbols('a b', integer=True)
    assert expand((2 * a_ + 1) * (2 * b_ + 1) - (2 * (2 * a_ * b_ + a_ + b_) + 1)) == 0
    assert expand((2 * a_ + 1) ** 2 - (2 * (2 * a_ ** 2 + 2 * a_) + 1)) == 0
    assert expand(3 * 2 * a_ + 5 - (2 * (3 * a_ + 2) + 1)) == 0
    ineqs = []
    for A_ in (9, 5, 7, 13, 11, 17):
        c = (A_ - 1) // 2
        ineqs.append(('(x + y)^2 < %dx^2 + y^2' % A_, '2xy < %dx^2' % (A_ - 1), 'y > %dx' % c, '2x', lambda X, Y, A_=A_: (X + Y) ** 2 < A_ * X * X + Y * Y, lambda X, Y, c=c: Y > c * X))
        ineqs.append(('(x - y)^2 < %dx^2 + y^2' % A_, '-2xy < %dx^2' % (A_ - 1), 'y < -%dx' % c, '-2x', lambda X, Y, A_=A_: (X - Y) ** 2 < A_ * X * X + Y * Y, lambda X, Y, c=c: Y < -c * X))
    for i, (stem, s1, s2, s3) in enumerate(contras):
        for j in (i % len(ineqs), (i + 5) % len(ineqs)):
            ie, step, res, div, h, cl = ineqs[j]
            for X in range(-30, 0):
                for Y in range(-120, 121):
                    if h(X, Y): assert cl(X, Y)
            parts = [(stem, [['M1', s1], ['dM1', s2], ['A1*', s3]]),
                     ('x and y are integers such that\n• x < 0\n• %s\nShow that %s' % (ie, res),
                      [['M1', 'expands and simplifies to %s' % step], ['A1*', 'divides by %s, which is %s, so the inequality %s: %s' % (div, 'negative' if div == '2x' else 'positive', 'reverses' if div == '2x' else 'keeps its direction', res)]])]
            out.append(item(CON, 1700, 'In this question you must show all stages of your working.', parts=parts, source='2022 P1 Q7', tpl='mk110_conineq',
                            expl='(i) Assume the opposite and write the numbers in the form 2a or 2a + 1: %s, a contradiction. (ii) Expanding gives %s. x < 0, so dividing by %s %s the inequality and %s.' % (
                                s2, step, div, 'reverses' if div == '2x' else 'does not reverse', res)))
    return out


# ---------------------------------------------------------------- 2026 P1 Q15: a student's start of a contradiction proof, completed with algebra
def f_student():
    out = []
    jobs = []
    for a_, b_, c_ in [('a', 'b', 'c'), ('x', 'y', 'z'), ('p', 'q', 'r')]:
        jobs.append((1920, 'Pythagoras', a_, b_, c_))
    for pr in (2, 3, 5, 7):
        jobs.append((1800, 'root', pr, None, None))
    for b1, b2 in [(2, 3), (2, 5), (3, 2), (2, 7), (5, 2), (4, 3)]:
        jobs.append((1800, 'log', b1, b2, None))
    jobs.append((1820, 'primes', None, None, None))
    jobs.append((1800, 'evenrt', 2, None, None))
    for rate, kind, A_, B_, C_ in jobs:
        if kind == 'Pythagoras':
            a_, b_, c_ = A_, B_, C_
            mm, nn = ('m', 'n') if a_ != 'p' else ('s', 't')
            q_ = ('A student is attempting to prove by contradiction that, in any solution of\n%s^2 + %s^2 = %s^2\nwhere %s, %s and %s are natural numbers with %s ≠ %s, %s and %s cannot both be odd.\n'
                  'The student starts the proof as follows:\nAssume that %s and %s are both odd, so %s = 2%s + 1 and %s = 2%s + 1, where %s and %s are integers.\n'
                  'Use detailed algebraic reasoning to complete the proof.\n(You may assume that if k^2 is even then k is even.)') % (a_, b_, c_, a_, b_, c_, a_, b_, a_, b_, a_, b_, a_, mm, b_, nn, mm, nn)
            M_, N_ = symbols(mm + ' ' + nn, integer=True)
            ssum = expand((2 * M_ + 1) ** 2 + (2 * N_ + 1) ** 2)
            inner = expand((ssum - 2) / 4)
            sch = [['M1', '%s^2 + %s^2 = (2%s + 1)^2 + (2%s + 1)^2 = %s' % (a_, b_, mm, nn, P(ssum))],
                   ['A1', '= 4(%s) + 2, so %s^2 is even and so %s is even: %s = 2j' % (P(inner), c_, c_, c_)],
                   ['M1', '%s^2 = 4j^2, so 4j^2 = 4(%s) + 2, giving 2j^2 = 2(%s) + 1' % (c_, P(inner), P(inner))],
                   ['A1*', 'the left side is even and the right side is odd, a contradiction, so %s and %s cannot both be odd' % (a_, b_)]]
            ex = 'Squaring gives %s^2 = 4(%s) + 2. That is even, so %s is even, %s = 2j, and %s^2 = 4j^2 is a multiple of 4. But 4(...) + 2 leaves remainder 2 on division by 4: even = odd after halving, a contradiction.' % (c_, P(inner), c_, c_, c_)
            src = '2026 P1 Q15'
        elif kind == 'root':
            pr = A_
            q_ = ('A student is attempting to prove by contradiction that √%d is irrational.\nThe student starts the proof as follows:\n'
                  'Assume that √%d is rational, so √%d = a/b where a and b are integers with b ≠ 0 and a/b in its lowest terms (a and b have no common factor other than 1).\nThen a^2 = %db^2\n'
                  'Complete the proof.\n(You may assume that if k^2 is a multiple of %d then k is a multiple of %d.)') % (pr, pr, pr, pr, pr, pr)
            sch = [['M1', 'a^2 = %db^2 is a multiple of %d, so a is a multiple of %d: a = %dc' % (pr, pr, pr, pr)],
                   ['A1', '%dc^2 = %db^2, so b^2 = %dc^2' % (pr * pr, pr, pr)],
                   ['M1', 'so b^2 is a multiple of %d and b is a multiple of %d' % (pr, pr)],
                   ['A1*', 'a and b have a common factor %d, contradicting a/b in its lowest terms, so √%d is irrational' % (pr, pr)]]
            ex = 'a^2 = %db^2 makes a a multiple of %d. Writing a = %dc gives b^2 = %dc^2, so b is a multiple of %d too, which contradicts the fraction being in its lowest terms.' % (pr, pr, pr, pr, pr)
            src = 'Spec 1.1 (irrationality of a root; layout of 2026 P1 Q15)'
        elif kind == 'log':
            b1, b2 = A_, B_
            assert math.gcd(b1, b2) == 1
            q_ = ('A student is attempting to prove by contradiction that log_%d %d is irrational.\nThe student starts the proof as follows:\n'
                  'Assume that log_%d %d is rational, so log_%d %d = p/q where p and q are positive integers.\nThen %d^(p/q) = %d\n'
                  'Complete the proof.') % (b1, b2, b1, b2, b1, b2, b1, b2)
            par = lambda b: 'even' if b % 2 == 0 else 'odd'
            if par(b1) != par(b2):
                last = '%d^p is %s and %d^q is %s, so they cannot be equal' % (b1, par(b1), b2, par(b2))
            else:
                last = '%d^p is a power of %d and %d^q is a power of %d; as %d and %d have no common prime factor, they cannot be equal for positive p, q' % (b1, b1, b2, b2, b1, b2)
            sch = [['M1', 'raises both sides to the power q: %d^p = %d^q' % (b1, b2)],
                   ['A1', 'p and q are positive integers, so both sides are integers greater than 1'],
                   ['M1', last],
                   ['A1*', 'this is a contradiction, so log_%d %d is irrational' % (b1, b2)]]
            ex = 'Raising to the power q gives %d^p = %d^q. %s, which contradicts the assumption.' % (b1, b2, last[0].upper() + last[1:])
            src = 'Spec 1.1 (proof by contradiction; layout of 2026 P1 Q15)'
        elif kind == 'primes':
            q_ = ('A student is attempting to prove by contradiction that there are infinitely many prime numbers.\nThe student starts the proof as follows:\n'
                  'Assume that there are only finitely many prime numbers, p_1, p_2, p_3, ..., p_n\nLet N = p_1 × p_2 × p_3 × ... × p_n + 1\n'
                  'Complete the proof.')
            sch = [['M1', 'N is greater than every p_i, so N is not on the list and is not prime'],
                   ['A1', 'so N has a prime factor, which must be one of p_1, ..., p_n'],
                   ['M1', 'but N divided by any p_i leaves remainder 1, so no p_i is a factor of N'],
                   ['A1*', 'contradiction, so there are infinitely many prime numbers']]
            ex = 'N is bigger than every prime on the list, so it is not prime and must have a prime factor from the list. But dividing N by any p_i leaves remainder 1. So the list cannot hold every prime.'
            src = 'Spec 1.1 (infinitely many primes; layout of 2026 P1 Q15)'
        else:
            q_ = ('A student is attempting to prove by contradiction that there are no integers a and b such that\na^2 - 4b = 2\nThe student starts the proof as follows:\n'
                  'Assume that there are integers a and b such that a^2 - 4b = 2\nThen a^2 = 4b + 2 = 2(2b + 1), so a^2 is even.\n'
                  'Complete the proof.\n(You may assume that if k^2 is even then k is even.)')
            sch = [['M1', 'a^2 is even, so a is even: a = 2c'], ['A1', '4c^2 - 4b = 2'], ['M1', 'divides by 2: 2c^2 - 2b = 1, so 2(c^2 - b) = 1'],
                   ['A1*', 'the left side is even and 1 is odd, a contradiction, so there are no integers a and b with a^2 - 4b = 2']]
            assert not any(aa * aa - 4 * bb == 2 for aa in range(-60, 61) for bb in range(-1000, 1000))
            ex = 'a is even, so a = 2c and 4c^2 - 4b = 2. Halving gives 2(c^2 - b) = 1: even = odd.'
            src = 'Spec 1.1 (proof by contradiction; layout of 2026 P1 Q15)'
        out.append(item(CON, rate, q_, scheme=sch, source=src, tpl={1920: 'mk110_stud_pyth', 1800: 'mk110_stud', 1820: 'mk110_stud_pr'}[rate], expl=ex))
    # Pythagoras check by brute force
    for a_ in range(1, 80, 2):
        for b_ in range(1, 80, 2):
            c2 = a_ * a_ + b_ * b_
            assert math.isqrt(c2) ** 2 != c2
    return out


# ---------------------------------------------------------------- 2023 P2 Q15: a student's start of a contradiction proof with trig
def f_trig():
    out = []
    jobs = [
        # statement, assumption, squared step, conclusion of squaring, why false, numeric check (f, lo, hi in degrees)
        ('sin x - cos x ≥ 1', 90, 180, 'sin x - cos x < 1', 'sin x > 0 and cos x < 0, so sin x - cos x > 0 and both sides of the inequality are positive', '(sin x - cos x)^2 < 1, so sin^2 x - 2 sin x cos x + cos^2 x < 1', '1 - sin 2x < 1, so sin 2x > 0',
         '180° < 2x < 360°, so sin 2x < 0', lambda r: math.sin(r) - math.cos(r) - 1, 'sqr'),
        ('sin x + cos x ≥ 1', 0, 90, 'sin x + cos x < 1', 'sin x ≥ 0 and cos x ≥ 0, so sin x + cos x ≥ 0 and both sides of the inequality are non-negative', '(sin x + cos x)^2 < 1, so sin^2 x + 2 sin x cos x + cos^2 x < 1', '1 + sin 2x < 1, so sin 2x < 0',
         '0° ≤ 2x ≤ 180°, so sin 2x ≥ 0', lambda r: math.sin(r) + math.cos(r) - 1, 'sqr'),
        ('cos x - sin x ≥ 1', 270, 360, 'cos x - sin x < 1', 'cos x ≥ 0 and sin x ≤ 0, so cos x - sin x ≥ 0 and both sides of the inequality are non-negative', '(cos x - sin x)^2 < 1, so cos^2 x - 2 sin x cos x + sin^2 x < 1', '1 - sin 2x < 1, so sin 2x > 0',
         '540° ≤ 2x ≤ 720°, so sin 2x ≤ 0', lambda r: math.cos(r) - math.sin(r) - 1, 'sqr'),
        ('tan x + cot x ≥ 2', 0, 90, 'tan x + cot x < 2', 'tan x > 0, so multiplying by tan x keeps the inequality', 'tan^2 x + 1 < 2 tan x', 'tan^2 x - 2 tan x + 1 < 0, so (tan x - 1)^2 < 0',
         '(tan x - 1)^2 ≥ 0, as a square cannot be negative', lambda r: math.tan(r) + 1 / math.tan(r) - 2, 'open'),
        ('sin x + cosec x ≥ 2', 0, 180, 'sin x + cosec x < 2', 'sin x > 0, so multiplying by sin x keeps the inequality', 'sin^2 x + 1 < 2 sin x', 'sin^2 x - 2 sin x + 1 < 0, so (sin x - 1)^2 < 0',
         '(sin x - 1)^2 ≥ 0, as a square cannot be negative', lambda r: math.sin(r) + 1 / math.sin(r) - 2, 'open'),
        ('cos x + sec x ≤ -2', 90, 180, 'cos x + sec x > -2', 'cos x < 0, so multiplying by cos x reverses the inequality', 'cos^2 x + 1 < -2 cos x', 'cos^2 x + 2 cos x + 1 < 0, so (cos x + 1)^2 < 0',
         '(cos x + 1)^2 ≥ 0, as a square cannot be negative', lambda r: -2 - (math.cos(r) + 1 / math.cos(r)), 'open'),
        ('cos x + sec x ≥ 2', 0, 90, 'cos x + sec x < 2', 'cos x > 0, so multiplying by cos x keeps the inequality', 'cos^2 x + 1 < 2 cos x', 'cos^2 x - 2 cos x + 1 < 0, so (cos x - 1)^2 < 0',
         '(cos x - 1)^2 ≥ 0, as a square cannot be negative', lambda r: math.cos(r) + 1 / math.cos(r) - 2, 'half'),
    ]
    for stmt, lo, hi, assume, sign, sq, red, why, f, ends in jobs:
        for rad in (False, True):
            for i in range(1, 2000):
                dgr = lo + (hi - lo) * i / 2000
                assert f(math.radians(dgr)) >= -1e-9, stmt
            def rng(a, b):
                if not rad:
                    return '%d° %s x %s %d°' % (a, '<' if ends in ('open', 'sqr', 'half') and a in (0, 90, 270) and ends != 'sqr' or (ends == 'sqr' and a == 90) or ends == 'open' else '≤', '<' if ends in ('open',) or (ends == 'sqr' and b == 180) or ends == 'half' else '≤', b)
                tx = {0: '0', 90: 'π/2', 180: 'π', 270: '3π/2', 360: '2π'}
                return '%s %s x %s %s' % (tx[a], '<' if ends == 'open' or (ends == 'sqr' and a == 90) or ends == 'half' and a == 0 else '≤', '<' if ends == 'open' or (ends == 'sqr' and b == 180) or ends == 'half' else '≤', tx[b])
            R = rng(lo, hi)
            w = why
            if rad:
                w = w.replace('180° < 2x < 360°', 'π < 2x < 2π').replace('0° ≤ 2x ≤ 180°', '0 ≤ 2x ≤ π').replace('540° ≤ 2x ≤ 720°', '3π ≤ 2x ≤ 4π')
            if ends == 'half' and not rad: R = '0° < x < 90°'
            if ends == 'half' and rad: R = '0 < x < π/2'
            if ends == 'sqr' and lo == 0: R = ('0° ≤ x ≤ 90°' if not rad else '0 ≤ x ≤ π/2')
            if ends == 'sqr' and lo == 270: R = ('270° ≤ x ≤ 360°' if not rad else '3π/2 ≤ x ≤ 2π')
            if ends == 'sqr' and lo == 90: R = ('90° < x < 180°' if not rad else 'π/2 < x < π')
            q_ = ('A student is attempting to prove by contradiction that\n%s\nfor %s\nThe student starts the proof as follows:\nAssume that there is a value of x, with %s, such that %s\n'
                  'Complete the proof.') % (stmt, R, R, assume)
            sch = [['M1', '%s, then %s' % (sign, sq)], ['A1', red], ['A1*', 'but for %s, %s, which is a contradiction, so %s for %s' % (R, w, stmt, R)]]
            out.append(item(CON, 1760, q_, scheme=sch, source='2023 P2 Q15', tpl='mk110_trig',
                            expl='%s. %s, which gives %s. But %s, so the assumption is false.' % (sign[0].upper() + sign[1:], sq, red, w)))
    return out


# ---------------------------------------------------------------- 2025 P1 Q8: a student's proof by exhaustion with an error
def f_exh_error():
    out = []
    jobs = [(5, 2, '5n or 5n ± 1', {0: '5n', 1: '5n + 1', 4: '5n + 1', 2: '5n - 1', 3: '5n - 1'}, 3),
            (3, 2, '3n or 3n + 1', {0: '3n', 1: '3n + 1', 2: '3n + 1'}, 2),
            (9, 3, '9n or 9n ± 1', None, 2),
            (8, 2, '8n, 8n + 1 or 8n + 4', None, 2),
            (7, 2, '7n, 7n + 1, 7n + 2 or 7n - 3', None, 4),
            (6, 2, '6n, 6n + 1, 6n + 3 or 6n - 2', None, 3)]
    for mod, pw, forms, _, shown in jobs:
        base = 3 if mod == 9 else (4 if mod == 8 else mod)
        cases = list(range(base))
        rows = []
        for r in cases:
            e = expand((base * k + r) ** pw)
            val = r ** pw % mod
            # choose remainder representation used by the forms text
            reps = {}
            for tok in forms.replace(' or ', ', ').split(', '):
                tok = tok.strip()
                if '±' in tok:
                    c = int(tok.split('±')[1]); reps[c % mod] = '+%d' % c; reps[(-c) % mod] = '-%d' % c
                elif '+' in tok: c = int(tok.split('+')[1]); reps[c % mod] = '+%d' % c
                elif '-' in tok: c = int(tok.split('-')[1]); reps[(-c) % mod] = '-%d' % c
                else: reps[0] = '+0'
            assert val in reps, (mod, r)
            off = int(reps[val])
            inner = expand((e - off) / mod)
            assert all(Rational(c).q == 1 for c in Poly(inner, k).coeffs())
            ftxt = '%d(%s)%s' % (mod, P(inner), '' if off == 0 else (' + %d' % off if off > 0 else ' - %d' % -off))
            rows.append((r, P(e), ftxt, '%dn%s' % (mod, '' if off == 0 else (' + %d' % off if off > 0 else ' - %d' % -off))))
        for v in range(-200, 200):
            assert (v ** pw) % mod in reps
        # error in the last shown case: a wrong middle coefficient
        er = shown - 1
        rr = rows[er]
        e = expand((base * k + rr[0]) ** pw)
        c1 = Poly(e, k).coeff_monomial(k ** (pw - 1))
        bad = expand(e - c1 * k ** (pw - 1) + (c1 // 2) * k ** (pw - 1))
        word = 'square' if pw == 2 else 'cube'
        lines = []
        for i in range(shown):
            r, ex, ft, _ = rows[i]
            mtxt = '%dk' % base + (' + %d' % r if r else '')
            if i == er:
                lines.append('m = %s: m^%d = %s' % (mtxt, pw, P(bad)))
            else:
                lines.append('m = %s: m^%d = %s = %s' % (mtxt, pw, ex, ft))
        rest = rows[shown:]
        q_ = ('A student was asked to prove that the %s of any integer can be expressed in the form %s where n ∈ ℤ\nThe student\'s proof started as follows:\n%s'
              % (word, forms, '\n'.join(lines)))
        mtxt_er = '%dk + %d' % (base, rr[0])
        parts = [('Identify and correct an algebraic error in the proof above.',
                  [['B1', 'the expansion of (%s)^%d is wrong: it should be %s = %s' % (mtxt_er, pw, rr[1], rr[2])]]),
                 ('Show the calculations and statements that are required to complete the proof.',
                  [['M1', ' and '.join('m = %dk + %d: m^%d = %s = %s' % (base, r, pw, ex, ft) for r, ex, ft, _ in rest[:1])]]
                  + ([['M1', '; '.join('m = %dk + %d: m^%d = %s = %s' % (base, r, pw, ex, ft) for r, ex, ft, _ in rest[1:])]] if len(rest) > 1 else [])
                  + [['A1', 'all cases correct, each in one of the forms %s' % forms],
                   ['A1', 'conclusion: every integer is one of %s, so the %s of any integer is of the form %s' % (', '.join(('%dk + %d' % (base, r)) if r else '%dk' % base for r in cases), word, forms)]])]
        out.append(item(EXH, 1760, q_, parts=parts, source='2025 P1 Q8', tpl='mk110_exherr',
                        expl='The error: (%s)^%d = %s, not %s. Every integer is %s; %s. The conclusion must name every case.' % (
                            mtxt_er, pw, rr[1], P(bad), ', '.join(('%dk + %d' % (base, r)) if r else '%dk' % base for r in cases), '; '.join('%dk + %d gives %s' % (base, r, ft) for r, ex, ft, _ in rest))))
    return out


def sub_n(txt, v):
    import re
    return re.sub(r'(\d)n', lambda mm: mm.group(1) + '(%d)' % v, txt).replace('n', str(v))


# ---------------------------------------------------------------- spec 1.1: disproof by counter example (2018 P2 Q3(a) layout)
def f_counter():
    out = []
    def first_bad(f, start=1):
        v = start
        while isprime(f(v)): v += 1
        return v
    polys = [('n^2 + n + 41', lambda v: v * v + v + 41), ('n^2 - n + 11', lambda v: v * v - v + 11), ('n^2 + n + 17', lambda v: v * v + v + 17),
             ('2n^2 + 11', lambda v: 2 * v * v + 11), ('3^n + 2', lambda v: 3 ** v + 2), ('n^2 + 3n + 7', lambda v: v * v + 3 * v + 7),
             ('2^n + 3', lambda v: 2 ** v + 3), ('6n + 5', lambda v: 6 * v + 5), ('n^2 - n + 17', lambda v: v * v - v + 17), ('2n^2 + 29', lambda v: 2 * v * v + 29)]
    others = [('"For all real numbers x, x^2 > x"', 'x = 1/2: (1/2)^2 = 1/4, which is less than 1/2', 'x = 1/2 (any 0 ≤ x ≤ 1)', lambda: (0.5 ** 2 > 0.5) is False),
              ('"If a > b then a^2 > b^2"', 'a = 1, b = -3: a > b but a^2 = 1 < 9 = b^2', 'a = 1, b = -3 (any pair with |b| ≥ |a|)', lambda: (1 > -3) and not (1 > 9)),
              ('"The sum of two irrational numbers is always irrational"', '√2 and -√2 are irrational but √2 + (-√2) = 0, which is rational', '√2 + (-√2) = 0 (or 2 - √3 and √3)', lambda: True),
              ('"For all real numbers x, |x + 3| ≥ |x|"', 'x = -2: |x + 3| = 1 and |x| = 2, and 1 < 2', 'x = -2 (any x < -3/2)', lambda: abs(-2 + 3) < abs(-2)),
              ('"If n is a natural number then 2^n > n^2"', 'n = 3: 2^3 = 8 and 3^2 = 9, and 8 < 9', 'n = 3 (or n = 2, 4 give equality, n = 3 fails)', lambda: 2 ** 3 < 9),
              ('"For all positive real numbers x, ln x < x - 2"', 'x = 1: ln 1 = 0 but 1 - 2 = -1, and 0 > -1', 'x = 1', lambda: math.log(1) > -1),
              ('"For all real values of θ, sin 2θ = 2 sin θ"', 'θ = 90°: sin 180° = 0 but 2 sin 90° = 2', 'θ = 90° (any θ with sin θ ≠ 0 and cos θ ≠ 1)', lambda: abs(math.sin(math.pi)) < 1e-9),
              ('"For all real values of x and y, √(x^2 + y^2) = x + y"', 'x = 3, y = 4: √25 = 5 but x + y = 7', 'x = 3, y = 4', lambda: math.sqrt(25) != 7)]
    for o in others: assert o[3]()
    for i, (txt, f) in enumerate(polys):
        v = first_bad(f)
        val = f(v)
        fac = min(d for d in range(2, val + 1) if val % d == 0)
        o = others[i % len(others)]
        parts = [('Use a counter example to show that the statement\n"%s is prime for all n ∈ ℕ"\nis false.' % txt,
                  [['M1', 'chooses n = %d and evaluates: %s = %d' % (v, sub_n(txt, v), val)], ['A1', '%d = %d × %d is not prime, so the statement is false' % (val, fac, val // fac)]]),
                 ('Use a counter example to show that the statement\n%s\nis false.' % o[0],
                  [['M1', 'a counter example: %s' % o[2]], ['A1', '%s, so the statement is not true' % o[1]]])]
        out.append(item(CEX, 1600, 'In this question you must show all stages of your working.', parts=parts, source='Spec 1.1 (disproof by counter example; layout of 2018 P2 Q3(a))', tpl='mk110_counter',
                        expl='One case that fails is enough. (a) n = %d gives %d = %d × %d. (b) %s.' % (v, val, fac, val // fac, o[1])))
    return out


# ---------------------------------------------------------------- spec 1.1: proof by deduction (2023 P1 Q14 layout)
def f_deduce():
    out = []
    a_, b_ = symbols('a b', integer=True)
    jobs = [
        ('the difference between the squares of any two consecutive odd numbers is a multiple of 8', '(2n + 3)^2 - (2n + 1)^2', (2 * n + 3) ** 2 - (2 * n + 1) ** 2, 8, 'consecutive odd numbers 2n + 1 and 2n + 3'),
        ('the sum of the squares of any two consecutive integers is odd', 'n^2 + (n + 1)^2', n ** 2 + (n + 1) ** 2, 2, 'consecutive integers n and n + 1'),
        ('the product of two consecutive even numbers, plus 1, is a perfect square', '2n(2n + 2) + 1', 2 * n * (2 * n + 2) + 1, 'sq', 'consecutive even numbers 2n and 2n + 2'),
        ('the sum of any three consecutive integers is a multiple of 3', '(n - 1) + n + (n + 1)', (n - 1) + n + (n + 1), 3, 'consecutive integers n - 1, n and n + 1'),
        ('the difference between the squares of any two consecutive integers is odd', '(n + 1)^2 - n^2', (n + 1) ** 2 - n ** 2, 2, 'consecutive integers n and n + 1'),
        ('the product of any two odd numbers is odd', '(2a + 1)(2b + 1)', (2 * a_ + 1) * (2 * b_ + 1), 2, 'odd numbers 2a + 1 and 2b + 1'),
        ('the sum of the squares of any three consecutive integers is one less than a multiple of 3', '(n - 1)^2 + n^2 + (n + 1)^2', (n - 1) ** 2 + n ** 2 + (n + 1) ** 2, 3, 'consecutive integers n - 1, n and n + 1'),
        ('the product of four consecutive integers, plus 1, is a perfect square', 'n(n + 1)(n + 2)(n + 3) + 1', n * (n + 1) * (n + 2) * (n + 3) + 1, 'sq', 'consecutive integers n, n + 1, n + 2 and n + 3'),
        ('the sum of any two consecutive odd numbers is a multiple of 4', '(2n + 1) + (2n + 3)', (2 * n + 1) + (2 * n + 3), 4, 'consecutive odd numbers 2n + 1 and 2n + 3'),
        ('the sum of any four consecutive integers is never a multiple of 4', 'n + (n + 1) + (n + 2) + (n + 3)', 4 * n + 6, 4, 'consecutive integers n, n + 1, n + 2 and n + 3'),
    ]
    for stmt, setup, e, mod, let in jobs:
        ee = expand(e)
        if mod == 'sq':
            from sympy import factor
            fac = factor(ee)
            assert fac.is_Pow and fac.exp == 2
            base = expand(fac.base)
            assert expand(base ** 2 - ee) == 0
            tail = '= (%s)^2, a perfect square' % P(base)
            res = P(ee)
            last = '(%s)^2' % P(base)
        else:
            vars_ = sorted(ee.free_symbols, key=str)
            if len(vars_) == 1:
                f_, r = form(ee, mod, vars_[0])
            else:
                c0 = int(ee.subs({v: 0 for v in vars_})) % mod
                rest = expand((ee - c0) / mod)
                f_, r = '%d(%s)%s' % (mod, P(rest), ' + %d' % c0 if c0 else ''), c0
            if 'one less' in stmt:
                inner = expand((ee + 1) / 3); f_ = '3(%s) - 1' % P(inner); r = -1
            tail = '= %s' % f_
            res = P(ee); last = f_
        for v in range(-30, 31):
            val = int(ee.subs({s_: v for s_ in ee.free_symbols}))
            if mod == 'sq': assert math.isqrt(val) ** 2 == val
            elif 'never' in stmt: assert val % 4 != 0
            elif 'one less' in stmt: assert (val + 1) % 3 == 0
            elif stmt.endswith('odd'): assert val % 2 == 1
            else: assert val % mod == 0
        q_ = 'Prove, using algebra, that %s.' % stmt
        sch = [['M1', 'lets the numbers be the %s and forms %s' % (let, setup)], ['A1', '%s = %s' % (setup, res)],
               ['M1', '%s %s' % (res, tail)], ['A1*', 'a full conclusion: %s' % stmt]]
        out.append(item(DED, 1610, q_, scheme=sch, source='Spec 1.1 (proof by deduction; layout of 2023 P1 Q14)', tpl='mk110_deduce',
                        expl='Write the numbers in algebra (%s), simplify %s to %s, and show it has the form %s.' % (let, setup, res, last)))
    return out


FAMILIES = [f_cases, f_div_mod, f_dsq, f_exh_parity, f_contra_ineq, f_student, f_trig, f_exh_error, f_counter, f_deduce]
TPL_RATE = {'mk110_cases': 1620, 'mk110_cases3': 1660, 'mk110_divmod': 1720, 'mk110_dsq': 1760, 'mk110_exhpar': 1720, 'mk110_conineq': 1700,
            'mk110_stud_pyth': 1920, 'mk110_stud': 1800, 'mk110_stud_pr': 1820, 'mk110_trig': 1760, 'mk110_exherr': 1760, 'mk110_counter': 1600, 'mk110_deduce': 1610}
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
