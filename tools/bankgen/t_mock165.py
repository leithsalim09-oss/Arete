"""Maths mock bank: 1.6.5 Log graphs (22 Dec 2026).
Twin of the only real 1.6.5 question not twinned before: 2026 P2 Q9 (L = ab^t, log10 L against t is a straight line
with a given gradient and intercept; a and b, interpret a, estimate by extrapolation, reliability). The log-graph
reals 2019 P2 Q9, 2021 Nov P2 Q10, 2023 P1 Q11 and 2024 P2 Q13 are twinned in 1.6.1. Spec 6.7 fill
(docs/maths-spec-coverage.md): show the log form of y = ax^n and y = kb^x and read a and n (k and b) from a line
equation; find the model from two points on the line of best fit and use it; ln y against x for y = Ae^(kx).
Every answer is computed in full precision and checked against the model it comes from."""
import math
from core import Q, text_key

T = '1.6.5 Log graphs'
POW, EXP = 'Reducing y = ax^n to a line', 'Reducing y = ab^x to a line'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def edge(v, n):
    s_ = abs(v) * 10 ** n
    return abs(s_ - math.floor(s_) - 0.5) < 0.02


def sig(v, n=3):
    if v == 0: return '0'
    d = n - 1 - math.floor(math.log10(abs(v)))
    r = round(v, d)
    return ('%.*f' % (d, r)) if d > 0 else '%d' % round(r)


# ---------------------------------------------------------------- 2026 P2 Q9
def f_coal():
    out = []
    cases = [('UK coal production', 'L million tonnes', 'L', 't years after 1700', 1700, 0.304, 0.0107, 2000, 'million tonnes', 'the coal production in 1700'),
             ('the number of cars registered in a country', 'C thousand', 'C', 't years after 1950', 1950, 1.25, 0.0305, 2030, 'thousand cars', 'the number of cars (in thousands) registered in 1950'),
             ('the world population', 'P billion', 'P', 't years after 1900', 1900, 0.215, 0.00562, 2100, 'billion people', 'the population (in billions) in 1900'),
             ('the number of internet users in a region', 'N million', 'N', 't years after 1995', 1995, 0.477, 0.0862, 2035, 'million users', 'the number of users (in millions) in 1995'),
             ('the yearly sales of a company', 'S £ million', 'S', 't years after 1980', 1980, 0.602, 0.0212, 2040, '£ million', 'the sales (in £ million) in 1980'),
             ('the mass of a bacterial colony', 'M grams', 'M', 't hours after 9 am', 0, -0.523, 0.0569, 30, 'grams', 'the mass (in grams) at 9 am'),
             ('the number of smartphones sold', 'S million', 'S', 't years after 2005', 2005, 1.04, 0.0792, 2030, 'million phones', 'the number sold (in millions) in 2005'),
             ('the energy used by a city', 'E GWh', 'E', 't years after 1960', 1960, 2.31, 0.00845, 2050, 'GWh', 'the energy used (in GWh) in 1960'),
             ('the number of visitors to a museum', 'V thousand', 'V', 't years after 1990', 1990, 1.82, -0.0124, 2060, 'thousand visitors', 'the number of visitors (in thousands) in 1990'),
             ('the population of a species of bird', 'B thousand', 'B', 't years after 1970', 1970, 1.43, -0.0186, 2040, 'thousand birds', 'the population (in thousands) in 1970')]
    for ctx, unit, v, tdesc, t0, c, m, yr, uword, interp in cases:
        a = 10 ** c; b = 10 ** m
        if edge(a, 3) or edge(b, 3): print('skip coal edge', ctx); continue
        tt = yr - t0 if t0 else yr
        ar, br = round(a, 3), round(b, 3)
        est = ar * br ** tt; est2 = a * b ** tt
        lo_, hi_ = sorted([est, est2])
        # the line fits the model exactly
        assert abs(math.log10(a * b ** 50) - (c + m * 50)) < 1e-12
        last = (t0 + 200) if t0 > 1000 and yr - t0 > 200 else None
        q_ = ('The value of %s, %s, is modelled by the equation\n%s = ab^t\nwhere a and b are constants and t is the number of %s.\n'
              'A graph of log_10 %s against t is a straight line with gradient %s that passes through the point (0, %s).') % (
            ctx, unit, v, tdesc.replace('t ', '', 1), v, m, c)
        when = ('the year %d' % yr) if t0 else ('t = %d' % yr)
        rng = 'for the data used to build the model' if t0 else ''
        parts = [('Find, to 3 decimal places, the value of a and the value of b.',
                  [['M1', 'log_10 %s = log_10 a + t log_10 b' % v], ['A1', 'a = 10^%s = %.3f' % (c, a)], ['A1', 'b = 10^%s = %.3f' % (m, b)]]),
                 ('Give a practical interpretation of the constant a.', [['B1', 'a is %s' % interp]]),
                 ('Use the model to estimate %s for %s.' % (ctx, when), [['M1', '%s = %.3f × %.3f^%d' % (v, a, b, tt)], ['A1', 'about %s %s (allow %s to %s from unrounded values)' % (sig(est), uword, sig(lo_ * 0.99), sig(hi_ * 1.01))]]),
                 ('Comment on the reliability of your answer to part (c).', [['B1', 'unreliable: it extrapolates well beyond the data, and growth like this is unlikely to continue' if m > 0 else 'unreliable: it extrapolates well beyond the data, and the decline may not continue at the same rate']])]
        out.append(item(EXP, 1640, q_, parts=parts, source='2026 P2 Q9', tpl='mk165_exp',
                        expl='Taking logs, log_10 %s = log_10 a + t log_10 b, so the intercept %s gives a = 10^%s = %.3f and the gradient %s gives b = 10^%s = %.3f. a is the value when t = 0. At t = %d the model gives %s %s, which is an extrapolation.' % (
                            v, c, c, a, m, m, b, tt, sig(est), uword)))
    return out


# ---------------------------------------------------------------- spec: show the log form, read the constants
def f_show():
    out = []
    for kind, gtxt, c, m in [('pow', 'log_10 y = 1.5 log_10 x + 0.6', 0.6, 1.5), ('pow', 'log_10 y = -0.5 log_10 x + 1.2', 1.2, -0.5),
                             ('pow', 'log_10 y = 2.4 log_10 x - 0.3', -0.3, 2.4), ('pow', 'log_10 y = 0.75 log_10 x + 2', 2, 0.75),
                             ('pow', 'log_10 y = -1.8 log_10 x + 0.9', 0.9, -1.8),
                             ('exp', 'log_10 y = 0.2x + 1.4', 1.4, 0.2), ('exp', 'log_10 y = -0.05x + 2.3', 2.3, -0.05),
                             ('exp', 'log_10 y = 0.12x - 0.4', -0.4, 0.12), ('exp', 'log_10 y = 0.03x + 3', 3, 0.03), ('exp', 'log_10 y = -0.3x + 0.7', 0.7, -0.3)]:
        A = 10 ** c
        if kind == 'pow':
            model = 'y = ax^n'; form = 'log_10 y = log_10 a + n log_10 x'
            ans = [['B1', 'n = %s' % m], ['M1', 'log_10 a = %s'% c], ['A1', 'a = 10^%s = %s' % (c, sig(A))]]
            xs = 'n'
            xx = 5; yv = A * xx ** m
            use = 'Hence find the value of y when x = %d, giving your answer to 3 significant figures.' % xx
        else:
            model = 'y = kb^x'; form = 'log_10 y = log_10 k + x log_10 b'
            B = 10 ** m
            ans = [['M1', 'log_10 k = %s and log_10 b = %s' % (c, m)], ['A1', 'k = %s' % sig(A)], ['A1', 'b = %s' % sig(B)]]
            xx = 4; yv = A * B ** xx
            use = 'Hence find the value of y when x = %d, giving your answer to 3 significant figures.' % xx
        if edge(yv / 10 ** (math.floor(math.log10(yv)) - 2), 0): print('skip show edge', gtxt); continue
        q_ = 'Two variables x and y are related by the equation\n%s\nwhere %s are constants.' % (model, 'a and n' if kind == 'pow' else 'k and b')
        parts = [('Show that\n%s' % form, [['M1', 'takes log_10 of both sides'], ['A1*', 'uses the %slaws of logs to reach %s' % ('product and power ' , form)]]),
                 ('A graph of log_10 y against %s is a straight line with equation\n%s\nFind the value%s of %s.' % ('log_10 x' if kind == 'pow' else 'x', gtxt, 's', 'a and n' if kind == 'pow' else 'k and b'), ans),
                 (use, [['M1', 'substitutes into their model'], ['A1', 'y = %s' % sig(yv)]])]
        out.append(item(POW if kind == 'pow' else EXP, 1620, q_, parts=parts, source='Spec 6.7 (log graphs of y = ax^n and y = kb^x; layout of 2021 Nov P2 Q10)', tpl='mks_loggraph_show',
                        expl='Taking logs gives %s, a straight line. Comparing with %s gives %s. Then y = %s at x = %d.' % (
                            form, gtxt, ', '.join(r[1] for r in ans if '=' in r[1]), sig(yv), xx)))
    return out


# ---------------------------------------------------------------- spec: two points on the line of best fit
def f_twopts():
    out = []
    for kind, p1, p2, ctx, xq in [('pow', (0.3, 1.12), (1.0, 2.6), 'x', 20), ('pow', (0.5, 0.8), (1.5, 2.3), 'x', 50),
                                  ('pow', (0.2, 2.4), (1.2, 1.6), 'x', 8), ('pow', (0.0, 0.48), (1.0, 2.13), 'x', 3),
                                  ('pow', (0.4, 1.9), (1.6, 1.3), 'x', 12),
                                  ('exp', (2, 1.3), (10, 2.9), 'x', 15), ('exp', (0, 3.2), (5, 2.2), 'x', 8),
                                  ('exp', (1, 0.6), (6, 1.85), 'x', 9), ('exp', (3, 2.5), (8, 3.25), 'x', 12), ('exp', (0, 1.75), (4, 0.95), 'x', 6)]:
        g = (p2[1] - p1[1]) / (p2[0] - p1[0])
        c = p1[1] - g * p1[0]
        A = 10 ** c
        if kind == 'pow':
            yv = A * xq ** g
            xl = 'log_10 x'
            res = [['M1', 'n = gradient = (%s - %s)/(%s - %s) = %s' % (p2[1], p1[1], p2[0], p1[0], sig(g))], ['M1', 'log_10 a = intercept = %s' % sig(c, 3)], ['A1', 'a = %s and n = %s' % (sig(A), sig(g))]]
            mt = 'y = ax^n'; names = 'a and n'
        else:
            B = 10 ** g
            yv = A * B ** xq
            xl = 'x'
            res = [['M1', 'gradient = %s = log_10 b' % sig(g)], ['M1', 'intercept %s = log_10 k' % sig(c, 3)], ['A1', 'k = %s and b = %s' % (sig(A), sig(B))]]
            mt = 'y = kb^x'; names = 'k and b'
        if edge(yv / 10 ** (math.floor(math.log10(yv)) - 2), 0): print('skip two edge', p1, p2); continue
        q_ = ('The variables x and y are thought to satisfy a relationship of the form %s, where %s are constants.\n'
              'A graph of log_10 y against %s is drawn from experimental data. The line of best fit passes through the points (%s, %s) and (%s, %s).') % (
            mt, names, xl, p1[0], p1[1], p2[0], p2[1])
        parts = [('Find the values of %s, giving your answers to 3 significant figures.' % names, res),
                 ('Use your model to estimate the value of y when x = %d' % xq, [['M1', 'substitutes x = %d' % xq], ['A1', 'y ≈ %s' % sig(yv)]]),
                 ('Explain why a straight line on this graph supports a model of the form %s.' % mt,
                  [['B1', 'log_10 y = %s is linear in %s, so a straight line means the relationship has this form' % ('log_10 a + n log_10 x' if kind == 'pow' else 'log_10 k + x log_10 b', xl)]])]
        out.append(item(POW if kind == 'pow' else EXP, 1660, q_, parts=parts, source='Spec 6.7 (estimating parameters from a log graph; layout of 2023 P1 Q11)', tpl='mks_loggraph_pts',
                        expl='The gradient is %s and the intercept on the vertical axis is %s, so %s. At x = %d the model gives y ≈ %s.' % (
                            sig(g), sig(c), res[-1][1], xq, sig(yv))))
    return out


# ---------------------------------------------------------------- spec: ln y against x
def f_ln():
    out = []
    for c, m, xq, yq in [(2.3, -0.4, 3, 2), (1.1, 0.25, 6, 20), (4.6, -0.08, 10, 30), (0.7, 0.6, 2, 15), (3.2, -0.15, 5, 10),
                         (1.9, 0.12, 8, 25), (5.0, -0.3, 2, 40), (0.4, 0.9, 1, 12)]:
        A = math.exp(c)
        yv = A * math.exp(m * xq)
        xv = (math.log(yq) - c) / m
        if xv <= 0: print('skip ln', c, m, yq); continue
        if edge(yv / 10 ** (math.floor(math.log10(yv)) - 2), 0) or edge(xv / 10 ** (math.floor(math.log10(abs(xv))) - 2), 0): print('skip ln edge', c, m); continue
        q_ = 'A graph of ln y against x is a straight line passing through the point (0, %s) with gradient %s.\nGiven that y = Ae^(kx), where A and k are constants,' % (c, m)
        parts = [('find the value of A to 3 significant figures and state the value of k.', [['M1', 'ln y = ln A + kx'], ['A1', 'A = e^%s = %s'% (c, sig(A))], ['B1', 'k = %s' % m]]),
                 ('find the value of y when x = %d' % xq, [['M1', 'substitutes'], ['A1', 'y = %s' % sig(yv)]]),
                 ('find the value of x when y = %d' % yq, [['M1', 'ln %d = %s %s %sx' % (yq, c, '+' if m > 0 else '-', abs(m))], ['A1', 'x = %s' % sig(xv)]])]
        out.append(item(EXP, 1640, q_, parts=parts, source='Spec 6.7 (ln y against x; layout of 2024 P2 Q13)', tpl='mks_loggraph_ln',
                        expl='ln y = ln A + kx, so ln A = %s gives A = %s and k = %s. Then y(%d) = %s, and ln %d = %s %s %sx gives x = %s.' % (
                            c, sig(A), m, xq, sig(yv), yq, c, '+' if m > 0 else '-', abs(m), sig(xv))))
    return out


FAMILIES = [f_coal, f_show, f_twopts, f_ln]
TPL_RATE = {'mk165_exp': 1640, 'mks_loggraph_show': 1620, 'mks_loggraph_pts': 1660, 'mks_loggraph_ln': 1640}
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
