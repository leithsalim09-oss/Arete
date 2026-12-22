"""Maths mock bank: 1.6.3 Laws of logs (22 Dec 2026).
Twins of the real 9MA0 log-law questions not twinned before: 2019 P1 Q9 (log equation in a and b to a formula, then
the restriction), 2021 Nov P2 Q3 (log_b(py + q) - log_b(r - sy) = n), 2022 P1 Q4 (limit of a sum of k/x δx = ln K),
2022 P2 Q5 (trapezium table for log_b(cx), then reuse it with the power and product laws), 2023 P1 Q6 (log_2 x = a,
log_2(x + k) = b, express in terms of a and b) and 2023 P2 Q3 (logs to a quadratic, reject the root that is not a
solution). 2018 P1 Q7 is twinned in 1.8.2 and 2019 P2 Q8 in 1.4.4. Spec 6.3 fill (docs/maths-spec-coverage.md):
change of base, log_a x + log_(a^2) x = n. Every answer is checked with sympy (substituted back, domain checked)."""
import math
from sympy import Rational as Q_, symbols, log, solve, simplify, nsimplify, Eq, expand, Poly, integrate, sqrt, factor
from core import Q, text_key
from t_mock184 import fr, co, poly_txt

x, y, a, b = symbols('x y a b', positive=True)
T = '1.6.3 Laws of logs'
CB, CL, SL = 'Change of base', 'Combining logs', 'Solving with laws of logs'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    import re
    fx_ = lambda t: re.sub(r'(?<![_\d])(\d+) ([xy])\b', r'\1\2', t)
    q, expl = fx_(q), fx_(expl)
    if parts: parts = [(fx_(a_), [[c[0], fx_(c[1])] for c in b_]) for a_, b_ in parts]
    if scheme: scheme = [[c[0], fx_(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def lin(p, q, v='x'):
    return poly_txt([(p, v), (q, '')])


# ---------------------------------------------------------------- 2019 P1 Q9
def f_formula():
    out = []
    A, B = symbols('a b', real=True)
    cases = [
        ('log a + log b = log(a + b)', A * B - (A + B), 'a = b/(b - 1)', B / (B - 1), 'b > 1', 'a > 0 needs b - 1 > 0', 'a > 0, b > 0'),
        ('log a + log b = log(a + 2b)', A * B - (A + 2 * B), 'a = 2b/(b - 1)', 2 * B / (B - 1), 'b > 1', 'a > 0 needs b - 1 > 0', 'a > 0, b > 0'),
        ('log a - log b = log(a + b)', A - B * (A + B), 'a = b^2/(1 - b)', B ** 2 / (1 - B), '0 < b < 1', 'a > 0 needs 1 - b > 0, and b > 0', 'a > 0, b > 0'),
        ('2 log a - log b = log(a - b)', A ** 2 - B * (A - B), 'b = a^2/(a + 1)... ', None, None, None, None),
        ('log a + 2 log b = log(a + b)', A * B ** 2 - (A + B), 'a = b/(b^2 - 1)', B / (B ** 2 - 1), 'b > 1', 'a > 0 needs b^2 - 1 > 0, and b > 0', 'a > 0, b > 0'),
        ('log a + log b = log(3a + b)', A * B - (3 * A + B), 'a = b/(b - 3)', B / (B - 3), 'b > 3', 'a > 0 needs b - 3 > 0', 'a > 0, b > 0'),
        ('log a - log b = log(a - 2b)', A - B * (A - 2 * B), 'a = 2b^2/(b - 1)', 2 * B ** 2 / (B - 1), 'b > 1', 'a > 0 needs b - 1 > 0 (then a - 2b = 2b/(b - 1) > 0 too)', 'a > 2b > 0'),
        ('log a + log b = log(a + b + 1)', A * B - (A + B + 1), 'a = (b + 1)/(b - 1)', (B + 1) / (B - 1), 'b > 1', 'a > 0 needs b - 1 > 0', 'a > 0, b > 0'),
        ('log a - log b = log(a - 3b)', A - B * (A - 3 * B), 'a = 3b^2/(b - 1)', 3 * B ** 2 / (B - 1), 'b > 1', 'a > 0 needs b - 1 > 0 (then a - 3b = 3b/(b - 1) > 0 too)', 'a > 3b > 0'),
    ]
    for eqt, rel, form, sol, restr, why, given in cases:
        if sol is None: continue
        assert simplify(rel.subs(A, sol)) == 0
        # the restriction: check a > 0 (and argument > 0) at sample points inside and outside
        import sympy
        lo, hi = {'b > 1': (1, 50), '0 < b < 1': (0, 1), 'b > 3': (3, 50)}[restr]
        from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application
        argexpr = parse_expr(eqt.split('log(')[-1].rstrip(')').replace('a', '(AA)').replace('b', 'B'), local_dict={'B': B, 'AA': sol},
                             transformations=standard_transformations + (implicit_multiplication_application,))
        for bv in [lo + (hi - lo) * f_ for f_ in (0.1, 0.5, 0.9)]:
            av = float(sol.subs(B, bv))
            assert av > 0 and float(argexpr.subs(B, bv)) > 0
        outside = [lo - 0.5] if lo > 0 else []
        if restr == '0 < b < 1': outside = [1.5]
        for bv in outside:
            if bv > 0: assert float(sol.subs(B, bv)) <= 0 or float(argexpr.subs(B, bv)) <= 0
        q_ = 'Given that %s and that a and b satisfy the equation\n%s' % (given, eqt)
        parts = [('show that\n%s' % form, [['M1', 'uses a correct law of logs to combine terms'], ['M1', 'removes the logs to get an equation in a and b'],
                                           ['A1*', 'rearranges to %s cso' % form]]),
                 ('Write down the full restriction on the value of b, explaining the reason for this restriction.',
                  [['B1', restr], ['B1', why]])]
        out.append(item(SL, 1680, q_, parts=parts, source='2019 P1 Q9', tpl='mk163_formula',
                        expl='Combining the logs and removing them gives an equation with no logs; making a the subject gives %s. Logs are only defined for positive arguments, so %s, giving %s.' % (form, why, restr)))
    return out


# ---------------------------------------------------------------- 2021 Nov P2 Q3
def f_solve():
    out = []
    Y = symbols('y', real=True)
    for base, p, q, r, s, n in [(2, 6, 1, 1, 2, 3), (3, 4, 7, 2, 3, 2), (5, 10, 3, 1, 4, 1), (2, 5, 3, 3, 1, 2), (3, 9, 2, 1, 1, 2),
                                (4, 3, 5, 2, 1, 1), (2, 7, 4, 2, 5, 3), (3, 2, 1, 1, 6, 2), (10, 15, 2, 1, 2, 1), (5, 8, 1, 2, 3, 1)]:
        sol = solve(Eq(p * Y + q, base ** n * (r - s * Y)), Y)
        yv = sol[0]
        assert p * yv + q > 0 and r - s * yv > 0
        assert simplify(log(p * yv + q, base) - log(r - s * yv, base) - n) == 0
        q_ = 'Solve\nlog_%d(%s) - log_%d(%s) = %d' % (base, lin(p, q, 'y'), base, poly_txt([(r, ''), (-s, 'y')]), n)
        sch = [['B1', 'uses the subtraction law: log_%d((%s)/(%s)) = %d' % (base, lin(p, q, 'y'), poly_txt([(r, ''), (-s, 'y')]), n)],
               ['M1', 'removes logs: %s = %d(%s) and solves' % (lin(p, q, 'y'), base ** n, poly_txt([(r, ''), (-s, 'y')]))], ['A1', 'y = %s' % fr(yv)]]
        out.append(item(SL, 1620, q_ + '\nWrite your answer as a simplified fraction.' if nsimplify(yv).q != 1 else q_, scheme=sch, source='2021 Nov P2 Q3', tpl='mk163_solve',
                        expl='log_%d of the quotient is %d, so the quotient is %d^%d = %d: %s = %d(%s), giving y = %s (both brackets are then positive).' % (
                            base, n, base, n, base ** n, lin(p, q, 'y'), base ** n, poly_txt([(r, ''), (-s, 'y')]), fr(yv))))
    return out


# ---------------------------------------------------------------- 2022 P1 Q4
def f_limit():
    out = []
    for k, lo, ratio in [(2, Q_(21, 10), 3), (3, Q_(15, 10), 2), (2, Q_(12, 10), 5), (4, Q_(25, 10), 2), (3, Q_(13, 10), 3), (2, Q_(32, 10), 4),
                         (5, Q_(14, 10), 2), (2, Q_(17, 10), 3)]:
        hi = lo * ratio
        I = integrate(k / x, (x, lo, hi))
        K = ratio ** k
        assert simplify(I - log(K)) == 0
        L_, H_ = '%.1f' % float(lo), '%.1f' % float(hi)
        q_ = 'S = lim_(δx → 0) Σ_(x = %s)^(%s) (%d/x) δx' % (L_, H_, k)
        parts = [('Express S as an integral.', [['B1', '∫_(%s)^(%s) %d/x dx' % (L_, H_, k)]]),
                 ('Hence show that S = ln K, where K is a constant to be found.',
                  [['M1', '%d ln x with the limits: %d ln %s - %d ln %s' % (k, k, H_, k, L_)], ['A1', 'K = %d' % K]])]
        out.append(item(SL, 1620, q_, parts=parts, source='2022 P1 Q4', tpl='mk163_limit',
                        expl='The limit of the sum is ∫ %d/x dx from %.1f to %.1f = %d ln(%.1f/%.1f) = %d ln %d = ln %d, so K = %d.' % (
                            k, float(lo), float(hi), k, float(hi), float(lo), k, ratio, K, K)))
    return out


# ---------------------------------------------------------------- 2022 P2 Q5
def f_trap():
    out = []
    for base, c, x0, h, n_, d in [(3, 2, 3, Q_(3, 2), 4, 9), (2, 3, 2, 1, 4, 4), (5, 2, 5, 2, 4, 25), (2, 5, 1, Q_(1, 2), 4, 8),
                                  (3, 4, 2, 1, 4, 3), (10, 2, 5, Q_(5, 2), 4, 100), (2, 1, 4, 1, 4, 16), (3, 5, 1, 1, 4, 27)]:
        xs = [x0 + i * h for i in range(n_ + 1)]
        ys = [round(math.log(c * float(v), base), 2) for v in xs]
        if any(abs((math.log(c * float(v), base) * 100) % 1 - 0.5) < 0.001 for v in xs): print('skip edge trap', base, c); continue
        if (base, c, x0) == (3, 2, 3): continue  # the real question
        est = float(h) / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1]))
        width = float(xs[-1] - xs[0])
        m = 10 if base != 10 else 5
        e1 = m * est
        ld = round(math.log(d, base))
        assert base ** ld == d
        e2 = est + ld * width
        ex = float(integrate(log(c * x, base), (x, xs[0], xs[-1])))
        assert abs(ex - est) < 0.05 * abs(ex)
        tbl = 'x | ' + ' | '.join(('%g' % float(v)) for v in xs) + '\ny | ' + ' | '.join('%.2f' % v for v in ys)
        q_ = 'The table below shows corresponding values of x and y for y = log_%d(%dx), with the values of y given to 2 decimal places as appropriate.\n%s' % (base, c, tbl)
        q_ = q_.replace('(1x)', '(x)')
        a1 = '%g' % xs[0]; b1 = '%g' % float(xs[-1])
        parts = [('Using the trapezium rule with all the values of y in the table, find an estimate for\n∫_(%s)^(%s) log_%d(%dx) dx\ngiving your answer to 3 significant figures.' % (a1, b1, base, c),
                  [['B1', 'h = %g' % float(h)], ['M1', 'correct trapezium structure'], ['A1', '%s' % ('%#.3g' % est)]]),
                 ('Using your answer to part (a) and making your method clear, estimate\n(i) ∫_(%s)^(%s) log_%d((%dx)^%d) dx\n(ii) ∫_(%s)^(%s) log_%d(%dx) dx' % (
                     a1, b1, base, c, m, a1, b1, base, c * d),
                  [['M1', 'power law: %d × their (a)' % m], ['A1ft', '(i) %s' % ('%#.4g' % e1)], ['M1', 'product law: log_%d %d = %d over a width of %g'% (base, d, ld, width)], ['A1ft', '(ii) %s' % ('%#.3g' % e2)]])]
        parts = [(p_.replace('(1x)', '(x)'), s_) for p_, s_ in parts]
        out.append(item(SL, 1720, q_, parts=parts, source='2022 P2 Q5', tpl='mk163_trap',
                        expl='Trapezium rule: (%g/2)(first + last + 2 × middle) = %.4f. log_%d((%dx)^%d) = %d log_%d(%dx), so (i) is %d × %.4f = %.4f. log_%d(%dx) = log_%d %d + log_%d(%dx) = %d + log_%d(%dx), and adding %d over a width of %g adds %g: (ii) ≈ %.4f.' % (
                            float(h), est, base, c, m, m, base, c, m, est, e1, base, c * d, base, d, base, c, ld, base, c, ld, width, ld * width, e2)))
    return out


# ---------------------------------------------------------------- 2023 P1 Q6
def f_ab():
    out = []
    for base, k, pw, c in [(2, 8, 'sqrt', 8), (3, 9, 'cube', 9), (2, 4, 'sqrt', 4), (5, 5, 'sqrt', 25), (2, 16, 'cube', 16), (3, 3, 'sqrt', 27),
                           (2, 2, 'cube', 32), (5, 25, 'sqrt', 5)]:
        ld = round(math.log(c, base)); assert base ** ld == c
        p1 = ('log_%d √x' % base, 'a/2') if pw == 'sqrt' else ('log_%d x^3' % base, '3a')
        e2 = 'log_%d(x^2 + %dx)' % (base, k)
        e3 = 'log_%d(%d + %d/x)' % (base, c, c * k)
        X = symbols('X', positive=True)
        A_ = log(X, base); B_ = log(X + k, base)
        assert simplify(log(X ** 2 + k * X, base) - (A_ + B_)) == 0
        assert simplify(log(c + c * k / X, base) - (ld + B_ - A_)) == 0
        q_ = 'Given that\na = log_%d x   and   b = log_%d(x + %d)\nexpress in terms of a and/or b' % (base, base, k)
        parts = [(p1[0], [['B1', p1[1]]]),
                 (e2, [['M1', 'factorises x^2 + %dx = x(x + %d) and uses the addition law' % (k, k)], ['A1', 'a + b']]),
                 ('%s\nGive your answer in simplest form.' % e3, [['M1', 'writes %d + %d/x = %d(x + %d)/x' % (c, c * k, c, k)], ['M1', 'uses the addition and subtraction laws'],
                                                               ['A1', '%d + b - a' % ld]])]
        out.append(item(CL, 1650, q_, parts=parts, source='2023 P1 Q6', tpl='mk163_ab',
                        expl='%s = %s. x^2 + %dx = x(x + %d), so its log is a + b. %d + %d/x = %d(x + %d)/x, so its log is log_%d %d + b - a = %d + b - a.' % (
                            p1[0], p1[1], k, k, c, c * k, c, k, base, c, ld)))
    return out


# ---------------------------------------------------------------- 2023 P2 Q3
def f_quad():
    out = []
    X = symbols('X', real=True)
    found = 0
    for n in (1, 2, 3):
        for p in range(1, 13):
            for q in range(p + 1, 16):
                if found >= 8: break
                A2 = 2 ** n - 1
                quad = A2 * X ** 2 - (p + q) * X - p * q
                rts = solve(quad, X)
                if not all(r_.is_rational for r_ in rts): continue
                pos = [r_ for r_ in rts if r_ > 0]; neg = [r_ for r_ in rts if r_ < 0]
                if len(pos) != 1 or len(neg) != 1: continue
                if (n, p, q) in [(2, 3, 10)]: continue  # the real question
                if found and (p + q) % 3 == 0 and n == 2 and found % 2: continue
                xv = pos[0]
                assert simplify(log(xv + p, 2) + log(xv + q, 2) - n - 2 * log(xv, 2)) == 0
                rhs = ('%d + 2 log_2 x' % n) if n else '2 log_2 x'
                q_ = 'In this question you should show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\nGiven that\nlog_2(x + %d) + log_2(x + %d) = %s' % (p, q, rhs)
                qt = poly_txt([(A2, 'x^2'), (-(p + q), 'x'), (-p * q, '')]) + ' = 0'
                parts = [('show that\n%s' % qt, [['M1', 'uses the addition law and %d = log_2 %d' % (n, 2 ** n)], ['dM1', 'uses the power law and removes logs: (x + %d)(x + %d) = %dx^2' % (p, q, 2 ** n)],
                                                ['A1*', '%s cso' % qt]]),
                         ('(i) Write down the roots of the equation\n%s\n(ii) Hence state which of the roots in part (b)(i) is not a solution of\nlog_2(x + %d) + log_2(x + %d) = %s\ngiving a brief reason for your answer.' % (qt, p, q, rhs),
                          [['B1', 'x = %s and x = %s' % (fr(pos[0]), fr(neg[0]))], ['B1', 'x = %s is not a solution because log_2 x is not defined for x < 0' % fr(neg[0])]])]
                out.append(item(SL, 1660, q_, parts=parts, source='2023 P2 Q3', tpl='mk163_quad',
                                expl='log_2((x + %d)(x + %d)) = log_2(%dx^2), so (x + %d)(x + %d) = %dx^2, which gives %s. Its roots are %s and %s; x = %s makes log_2 x undefined, so only x = %s solves the log equation.' % (
                                    p, q, 2 ** n, p, q, 2 ** n, qt, fr(pos[0]), fr(neg[0]), fr(neg[0]), fr(pos[0]))))
                found += 1
    return out


# ---------------------------------------------------------------- spec 6.3: change of base
def f_base():
    out = []
    for bse, m, n_ in [(3, 2, 6), (2, 2, 6), (5, 2, 3), (2, 3, 8), (3, 3, 4), (4, 2, 3), (2, 2, 9), (7, 2, 3)]:
        # log_b x + log_(b^m) x = n_  ->  (1 + 1/m) log_b x = n_
        L = Q_(n_ * m, m + 1)
        if L.q != 1: print('skip base', bse, m, n_); continue
        xv = bse ** int(L)
        X = symbols('X', positive=True)
        assert simplify(log(xv, bse) + log(xv, bse ** m) - n_) == 0
        q_ = 'Given that x > 0'
        parts = [('Show that log_%d x = (1/%d) log_%d x' % (bse ** m, m, bse) if m != 1 else '', [['M1', 'change of base: log_%d x = log_%d x / log_%d %d'% (bse ** m, bse, bse, bse ** m)], ['A1*', 'log_%d %d = %d, so log_%d x = (1/%d)log_%d x' % (bse, bse ** m, m, bse ** m, m, bse)]]),
                 ('Hence solve the equation\nlog_%d x + log_%d x = %d' % (bse, bse ** m, n_), [['M1', '(1 + 1/%d) log_%d x = %d, so log_%d x = %d' % (m, bse, n_, bse, int(L))], ['A1', 'x = %d' % xv]])]
        out.append(item(CB, 1610, q_, parts=parts, source='Spec 6.3 (change of base; layout of 2021 Nov P2 Q3)', tpl='mks_log_base',
                        expl='log_%d x = log_%d x / log_%d %d = (1/%d)log_%d x. So (%s)log_%d x = %d, log_%d x = %d and x = %d^%d = %d.' % (
                            bse ** m, bse, bse, bse ** m, m, bse, fr(1 + Q_(1, m)), bse, n_, bse, int(L), bse, int(L), xv)))
    return out


FAMILIES = [f_formula, f_solve, f_limit, f_trap, f_ab, f_quad, f_base]
TPL_RATE = {'mk163_formula': 1680, 'mk163_solve': 1620, 'mk163_limit': 1620, 'mk163_trap': 1720, 'mk163_ab': 1650, 'mk163_quad': 1660, 'mks_log_base': 1610}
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
