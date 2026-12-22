"""Maths mock bank: 1.6.4 Exponential equations (22 Dec 2026).
Twins of the four real 1.6.4 questions not twinned elsewhere: 2020 Nov P1 Q2 (take logs of a^(mp + c) = b^N with N
large, p to 1 dp), 2022 P2 Q2 (sketch y = a^x, then solve a^x = k), 2025 P2 Q3 (a^x = b^y: the exact value of x/y) and
2025 P2 Q9 (N = A - Ae^(-kt) sales model: a value, a time, a rate, a refinement). 2018 P1 Q12, 2021 Nov P1 Q5/Q8,
2022 P1 Q10 and 2025 P1 Q9 are twinned in 1.6.1, 1.4.4, 1.6.6 and 1.7.3.
Spec 6.5 fill (docs/maths-spec-coverage.md): a^(px + q) = b^(rx + s) solved exactly with logs (the spec's 2^(3x - 1) = 3
form) and products such as a^x × b^(x + 1) = c. Every answer is computed in full precision; rounding edges dropped."""
import math
import re
from sympy import symbols, log, exp, solve, Rational as Q_, nsimplify, simplify, S, diff
from core import Q, text_key
from t_mock184 import fr, poly_txt

x, t = symbols('x t')
T = '1.6.4 Exponential equations'
LOGS, EQE = 'Using logs to solve', 'Equations with e'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    fx = lambda s_: re.sub(r'(?<![_\d.^])(\d+) ([xyp])\b', r'\1\2', s_)
    q = fx(q); expl = fx(expl)
    parts = [(fx(a), [[c, fx(d)] for c, d in b]) for a, b in parts] if parts else parts
    if scheme: scheme = [[c, fx(d)] for c, d in scheme]
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def edge(v, dp, tol=0.02):
    w = abs(v) * 10 ** dp
    return abs(w - math.floor(w) - 0.5) < tol


def sf(v, n=3):
    d = n - 1 - int(math.floor(math.log10(abs(v))))
    return ('%.*f' % (d, round(v, d))) if d > 0 else str(int(round(v, d)))


def sf_edge(v, n=3):
    d = n - 1 - int(math.floor(math.log10(abs(v))))
    return edge(v, d)


# ---------------------------------------------------------------- 2020 Nov P1 Q2
def f_biglog():
    out = []
    for a, m, c, b, N in [(3, 2, 1, 7, 150), (5, 4, -3, 2, 250), (2, 3, 2, 9, 120), (6, 5, -1, 4, 300), (7, 2, -5, 3, 200), (4, 3, 4, 11, 100), (9, 2, 1, 5, 180), (8, 5, -2, 3, 240),
                          (3, 4, -1, 10, 160), (5, 3, 2, 6, 220)]:
        if (a, m, c, b, N) == (4, 3, -1, 5, 210): continue
        p = (N * math.log(b) / math.log(a) - c) / m
        if edge(p, 1): print('skip big', a, b); continue
        lhs = '%d^(%s)' % (a, poly_txt([(m, 'p'), (c, '')]))
        q_ = 'By taking logarithms of both sides, solve the equation\n%s = %d^%d\ngiving the value of p to one decimal place.' % (lhs, b, N)
        sch = [['M1', '(%s) log %d = %d log %d' % (poly_txt([(m, 'p'), (c, '')]), a, N, b)], ['dM1', 'rearranges: p = (%d log %d/log %d %s %d)/%d' % (N, b, a, '-' if c > 0 else '+', abs(c), m)], ['A1', 'p = %.1f' % p]]
        out.append(item(LOGS, 1600, q_, scheme=sch, source='2020 Nov P1 Q2', tpl='mk164_biglog',
                        expl='Taking logs: (%s) ln %d = %d ln %d, so %sp = %d ln %d/ln %d %s %d and p = %.1f. The power %d is too big for a calculator to evaluate directly, which is why logs are needed.' % (
                            poly_txt([(m, 'p'), (c, '')]), a, N, b, m, N, b, a, '-' if c > 0 else '+', abs(c), p, N)))
    return out


# ---------------------------------------------------------------- 2022 P2 Q2
def f_sketch():
    out = []
    for a, k_ in [(3, 20), (5, 40), (2, 15), (6, 100), (7, 30), (1.5, 8), (4, 50), (2.5, 12)]:
        if (a, k_) == (4, 10): continue
        xv = math.log(k_) / math.log(a)
        if edge(xv, 2): print('skip sketch', a, k_); continue
        at = ('%g' % a)
        q_ = '(a) Sketch the curve with equation\ny = %s^x\nOn your sketch show the coordinates of the point of intersection of the curve with the y-axis, and state the equation of the asymptote.' % at
        q_ = 'Here is a question about the curve y = %s^x' % at
        parts = [('Sketch the curve with equation y = %s^x, stating the coordinates of the point where the curve crosses the y-axis and the equation of the asymptote.' % at,
                  [['B1', 'increasing exponential shape, above the x-axis'], ['B1', 'crosses the y-axis at (0, 1); asymptote y = 0']]),
                 ('Solve the equation\n%s^x = %d\ngiving your answer to 2 decimal places.' % (at, k_), [['M1', 'x = log_%s %d or x = ln %d/ln %s' % (at, k_, k_, at)], ['A1', 'x = %.2f' % xv]])]
        out.append(item(LOGS, 1600, 'The curve C has equation y = %s^x' % at, parts=parts, source='2022 P2 Q2', tpl='mk164_sketch',
                        expl='Any y = a^x with a > 1 rises from the asymptote y = 0 on the left and passes through (0, 1). Taking logs, x = ln %d/ln %s = %.2f.' % (k_, at, xv)))
    return out


# ---------------------------------------------------------------- 2025 P2 Q3
def f_ratio():
    out = []
    for a, b, form in [(2, 5, 'plain'), (3, 11, 'plain'), (5, 2, 'plain'), (4, 9, 'plain'), (6, 13, 'plain'), (2, 3, 'sq'), (5, 7, 'sq'), (10, 3, 'plain'), (7, 2, 'half'), (9, 4, 'plain')]:
        if (a, b) == (3, 7): continue
        if form == 'plain':
            eq = '%d^x = %d^y' % (a, b); ans = 'log %d/log %d' % (b, a); val = math.log(b) / math.log(a)
            work = 'x log %d = y log %d' % (a, b)
        elif form == 'sq':
            eq = '%d^x = %d^(2y)' % (a, b); ans = '2 log %d/log %d' % (b, a); val = 2 * math.log(b) / math.log(a)
            work = 'x log %d = 2y log %d' % (a, b)
        else:
            eq = '%d^(2x) = %d^y' % (a, b); ans = 'log %d/(2 log %d)' % (b, a); val = math.log(b) / (2 * math.log(a))
            work = '2x log %d = y log %d' % (a, b)
        q_ = 'Given that\n%s\nwhere x ≠ 0 and y ≠ 0, find the exact value of x/y' % eq
        sch = [['M1', 'takes logs of both sides: %s' % work], ['A1', 'x/y = %s (or log_%d %d%s)' % (ans, a, b, ' × 2' if form == 'sq' else ' ÷ 2' if form == 'half' else '')]]
        out.append(item(LOGS, 1620, q_, scheme=sch, source='2025 P2 Q3', tpl='mk164_ratio',
                        expl='Take logs (any base) of both sides: %s, so x/y = %s ≈ %.4f. Exact means leave it as logs.' % (work, ans, val)))
    return out


# ---------------------------------------------------------------- 2025 P2 Q9
def f_sales():
    out = []
    names = [('cars sold by a new dealership', 'cars', 'months'), ('copies of a new game sold', 'copies', 'weeks'), ('people who have downloaded an app', 'downloads', 'days'),
             ('tickets sold for a festival', 'tickets', 'days'), ('subscribers to a streaming service', 'subscribers', 'weeks'), ('phones sold by a new shop', 'phones', 'months'),
             ('members who have joined a gym', 'members', 'weeks'), ('bikes hired from a new scheme', 'hires', 'days')]
    for i, (A, kk, t1, Nv, t2, A2) in enumerate([(4000, 0.08, 4, 2500, 5, 5000), (6000, 0.05, 6, 4000, 3, 8000), (3000, 0.12, 2, 2000, 4, 3500), (8000, 0.06, 5, 6000, 2, 10000),
                                                  (2000, 0.1, 3, 1500, 6, 2600), (5000, 0.07, 4, 3500, 5, 6000), (2500, 0.15, 2, 2000, 3, 3000), (7000, 0.04, 8, 4000, 10, 9000)]):
        what, unit, tu = names[i]
        n1 = A - A * math.exp(-kk * t1)
        T_ = -math.log(1 - Nv / A) / kk
        r2 = A * kk * math.exp(-kk * t2)
        if edge(n1, 0) or edge(T_, 2) or sf_edge(r2): print('skip sales', A); continue
        q_ = ('The number of %s, N, t %s after it opened is modelled by the equation\nN = %d - %de^(-%gt)\nUse the equation of the model to answer parts (a), (b), (c) and (d).') % (what, tu, A, A, kk)
        parts = [('Find the number of %s in the first %d %s.' % (unit, t1, tu), [['M1', 'substitutes t = %d' % t1], ['A1', '%d' % round(n1)]]),
                 ('Find the value of t when N = %d, giving your answer to 2 decimal places.' % Nv, [['M1', 'e^(-%gt) = %s' % (kk, fr(nsimplify(1 - Q_(Nv, A))))], ['dM1', 'takes ln correctly'], ['A1', 't = %.2f' % T_]]),
                 ('Find the rate of increase of N when t = %d, giving your answer to 3 significant figures.' % t2, [['M1', 'dN/dt = %ge^(-%gt)' % (A * kk, kk)], ['A1', '%s %s per %s' % (sf(r2), unit, tu[:-1])]]),
                 ('After a campaign the long-term number is expected to be %d.\nSuggest one refinement to the model.' % A2, [['B1', 'replace %d by %d: N = %d - %de^(-%gt)' % (A, A2, A2, A2, kk)]])]
        out.append(item(EQE, 1640, q_, parts=parts, source='2025 P2 Q9', tpl='mk164_sales',
                        expl='(a) t = %d gives N = %d. (b) %d = %d - %de^(-%gt) gives e^(-%gt) = %s, so t = %.2f. (c) dN/dt = %ge^(-%gt) = %s. (d) The %d is the long-term limit, so replace it with %d.' % (
                            t1, round(n1), Nv, A, A, kk, kk, fr(nsimplify(1 - Q_(Nv, A))), T_, A * kk, kk, sf(r2), A, A2)))
    return out


# ---------------------------------------------------------------- spec 6.5: a^(px + q) = b^(rx + s), products
def _lnterm(coeffs, base):
    """(px + q) ln a written the exam way: drop 1s and brackets round single terms."""
    nz = [(c, v) for c, v in coeffs if c]
    if len(nz) == 1:
        c, v = nz[0]
        if v == 'x':
            return '%sx ln %d' % ('' if c == 1 else ('-' if c == -1 else str(c)), base)
        return '%sln %d' % ('' if c == 1 else ('-' if c == -1 else str(c)), base)
    return '(%s) ln %d' % (poly_txt(coeffs), base)


def _exact(num, den):
    """num/den as lists of (coef, 'ln k'); flip signs so the top starts positive."""
    num = [(c, t) for c, t in num if c]
    den = [(c, t) for c, t in den if c]
    if num[0][0] < 0 and sum(1 for c, _ in num if c < 0) >= sum(1 for c, _ in num if c > 0):
        num = [(-c, t) for c, t in num]
        den = [(-c, t) for c, t in den]
    if den[0][0] < 0 and len(den) > 1 and den[1][0] > 0:
        den = [den[1], den[0]]
    if num[0][0] < 0 and len(num) > 1 and num[1][0] > 0:
        num = [num[1], num[0]] + num[2:]
    n = poly_txt(num)
    d = poly_txt(den)
    if len(den) == 1:
        return '(%s)/(%s)' % (n, d)
    return '(%s)/(%s)' % (n, d)


def f_two():
    out = []
    for kind, a, p, q, b, r, s in [('two', 2, 3, -1, 3, 0, 1), ('two', 5, 1, 2, 3, 2, -1), ('two', 3, 2, 1, 7, 1, 0), ('two', 4, 1, -2, 5, 1, 1), ('two', 6, 2, -3, 2, 1, 4),
                                   ('prod', 3, 1, 0, 2, 1, 1), ('prod', 5, 1, 1, 4, 1, 0), ('prod', 2, 2, 0, 7, 1, -1), ('two', 7, 1, 3, 2, 3, 0), ('prod', 6, 1, -1, 3, 1, 2)]:
        if kind == 'two':
            lhs = '%d^(%s)' % (a, poly_txt([(p, 'x'), (q, '')]))
            rhs = ('%d' % (b ** s) if r == 0 else '%d^(%s)' % (b, poly_txt([(r, 'x'), (s, '')])))
            xv = (s * math.log(b) - q * math.log(a)) / (p * math.log(a) - r * math.log(b))
            exact = _exact([(s, 'ln %d' % b), (-q, 'ln %d' % a)], [(p, 'ln %d' % a), (-r, 'ln %d' % b)])
            eq = '%s = %s' % (lhs, rhs)
            work = '%s = %s' % (_lnterm([(p, 'x'), (q, '')], a), _lnterm([(r, 'x'), (s, '')], b))
        else:
            c_ = 10 if (a, b) != (5, 4) else 30
            lhs = '%s × %s' % ('%d^x' % a if (p, q) == (1, 0) else '%d^(%s)' % (a, poly_txt([(p, 'x'), (q, '')])), '%d^(%s)' % (b, poly_txt([(1, 'x'), (s, '')])) if s else '%d^x' % b)
            eq = '%s = %d' % (lhs, c_)
            xv = (math.log(c_) - q * math.log(a) - s * math.log(b)) / (p * math.log(a) + math.log(b))
            exact = _exact([(1, 'ln %d' % c_), (-q, 'ln %d' % a), (-s, 'ln %d' % b)], [(p, 'ln %d' % a), (1, 'ln %d' % b)])
            work = '%s + %s = ln %d' % (_lnterm([(p, 'x'), (q, '')], a), _lnterm([(1, 'x'), (s, '')], b), c_)
        eq = eq.replace('^(x)', '^x')
        if edge(xv, 3): print('skip two', a, b); continue
        # check exact text numerically
        ev = exact.replace('ln ', 'math.log(').replace('^', '**')
        ev = re.sub(r'math\.log\((\d+)', r'math.log(\1)', ev)
        ev = re.sub(r'(\d) ?(math)', r'\1*\2', ev)
        assert abs(eval(ev) - xv) < 1e-9, (exact, xv)
        parts = [('Find the exact solution of the equation, giving x in terms of natural logarithms.', [['M1', 'takes ln of both sides: %s' % work], ['dM1', 'collects the x terms and factorises'], ['A1', 'x = %s' % exact]]),
                 ('Find the solution to 3 decimal places.', [['B1', 'x = %.3f' % xv]])]
        out.append(item(LOGS, 1640, 'The equation\n%s\nhas one real solution.' % eq, parts=parts, source='Spec 6.5 (a^x = b with linear powers, the spec\'s 2^(3x - 1) = 3 form; layout of 2020 Nov P1 Q2)', tpl='mks_exp_two',
                        expl='Take ln of both sides: %s. Gather the x terms on one side and factorise to get x = %s ≈ %.3f.' % (work, exact, xv)))
    return out


FAMILIES = [f_biglog, f_sketch, f_ratio, f_sales, f_two]
TPL_RATE = {'mk164_biglog': 1600, 'mk164_sketch': 1600, 'mk164_ratio': 1620, 'mk164_sales': 1640, 'mks_exp_two': 1640}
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
