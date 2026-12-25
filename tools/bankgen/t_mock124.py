"""Maths mock bank: 1.2.4 Inequalities (22 Dec 2026).
All nine real 1.2.4 questions are twinned in other topics (2020 Nov P1 Q7 in 1.2.2; 2021 Nov P2 Q11, 2022 P1 Q6,
2023 P2 Q12, 2024 P1 Q6, 2025 P1 Q7 and 2025 P2 Q12 in 1.2.6/1.2.7/1.2.8/1.2.10; 2023 P1 Q10 in 1.3.1; 2024 P1 Q5 in
1.7.2/1.7.3), so this topic is spec 2.5 fill (docs/maths-spec-coverage.md) in the layout of those real parts:
- a linear and a quadratic inequality, then the values satisfying both, in set notation (the spec's ax + b > cx + d,
  px^2 + qx + r ≥ 0);
- where a curve lies below (or above) a line: px^2 + qx + r < ax + b, with exact surd critical values;
- inequalities with brackets and fractions reduced to quadratics;
- rational inequalities, the spec's a/x < b becoming ax < bx^2 (multiply by the square), and (x + p)/(x + q) > r.
Every answer set is checked by testing the original inequality on a fine grid of x values (and at the critical
values), so open or closed ends and excluded points are always right."""
import math
from fractions import Fraction as Fr
from core import Q, text_key

T = '1.2.4 Inequalities'
QI, COMB, RAT = 'Quadratic inequalities', 'Combined inequalities', 'Rational inequalities'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def poly(cs, v='x'):
    """[(coef, power)] -> 'ax^2 + bx + c'"""
    out = []
    for c, p in cs:
        if c == 0: continue
        body = '' if p == 0 else (v if p == 1 else '%s^%d' % (v, p))
        a = abs(c)
        t = (F_(a) if (a != 1 or p == 0) else '') + body
        if not out: out.append(('-' if c < 0 else '') + t)
        else: out.append(('- ' if c < 0 else '+ ') + t)
    return ' '.join(out) if out else '0'


def sqfree(n):
    k = 1
    for f in range(2, int(math.isqrt(n)) + 1):
        while n % (f * f) == 0:
            n //= f * f
            k *= f
    return k, n


def qroots(a, b, c):
    """real roots of ax^2 + bx + c (integers), as sorted [(float, text)]"""
    D = b * b - 4 * a * c
    if D < 0: return []
    r = math.isqrt(D)
    if r * r == D:
        vals = sorted({Fr(-b - r, 2 * a), Fr(-b + r, 2 * a)})
        return [(float(v), F_(v), v) for v in vals]
    k, m = sqfree(D)
    # (-b ± k√m)/(2a), reduce common factor
    g = math.gcd(math.gcd(abs(b), k), abs(2 * a))
    B, K, A2 = -b // g, k // g, 2 * a // g
    if A2 < 0: B, K, A2 = -B, K, -A2
    out = []
    for s in (-1, 1):
        val = (B + s * K * math.sqrt(m)) / A2
        surd = ('√%d' % m) if K == 1 else '%d√%d' % (K, m)
        if B == 0:
            txt = ('-' if s < 0 else '') + (surd if A2 == 1 else '(%s)/%d' % (surd, A2))
        else:
            num = '%d %s %s' % (B, '-' if s < 0 else '+', surd)
            txt = num if A2 == 1 else '(%s)/%d' % (num, A2)
        out.append((val, txt, None))
    return sorted(out)


def solve_set(pred, crit, lo=-60, hi=60, defined=lambda x: True, nonstrict=False):
    """the solution set as a list of (lo, hi, lo_closed, hi_closed) pieces between sorted critical points"""
    pts = sorted(crit, key=lambda c: c[0])

    def closed(pt):
        if not defined(pt[0]): return False
        if len(pt) > 2 and pt[2] is not None: return bool(pred(pt[2]))
        return nonstrict
    xs = [-math.inf] + [p[0] for p in pts] + [math.inf]
    pieces = []
    for i in range(len(xs) - 1):
        a, b = xs[i], xs[i + 1]
        m = (a + b) / 2 if (math.isfinite(a) and math.isfinite(b)) else (b - 5 if math.isfinite(b) else (a + 5 if math.isfinite(a) else 0.0))
        if pred(m): pieces.append([i, i + 1])
    # closed ends
    res = []
    for i, j in pieces:
        a = pts[i - 1] if i >= 1 else None
        b = pts[j - 1] if j - 1 < len(pts) else None
        res.append([a, b, a is not None and closed(a), b is not None and closed(b)])
    # merge pieces touching at a closed point
    merged = []
    for r in res:
        if merged and merged[-1][1] is not None and r[0] is not None and merged[-1][1][0] == r[0][0] and merged[-1][3]:
            merged[-1][1], merged[-1][3] = r[1], r[3]
        else:
            merged.append(r)
    # isolated closed points (e.g. ≤ 0 at a double root) not adjacent to a piece
    for p in pts:
        if closed(p) and not any((r[0] and r[0][0] == p[0]) or (r[1] and r[1][0] == p[0]) or ((r[0] is None or r[0][0] < p[0]) and (r[1] is None or p[0] < r[1][0])) for r in merged):
            merged.append([p, p, True, True])
    return merged


def verify(pred, pieces, defined=lambda x: True, lo=-40, hi=40, n=8000):
    def inside(x):
        for a, b, ca, cb in pieces:
            if (a is None or x > a[0] or (ca and x == a[0])) and (b is None or x < b[0] or (cb and x == b[0])):
                return True
        return False
    for i in range(n + 1):
        x = lo + (hi - lo) * i / n + 1e-7
        if not defined(x): continue
        assert pred(x) == inside(x), (x, pred(x), inside(x))


def ineq_text(pieces, v='x'):
    """'x < a or x > b' and '{x : x < a} ∪ {x : x > b}'"""
    words, sets = [], []
    for a, b, ca, cb in pieces:
        if a is not None and b is not None and a[0] == b[0]:
            t = '%s = %s' % (v, a[1])
        elif a is None and b is None:
            t = '%s ∈ ℝ' % v
        elif a is None:
            t = '%s %s %s' % (v, '≤' if cb else '<', b[1])
        elif b is None:
            t = '%s %s %s' % (v, '≥' if ca else '>', a[1])
        else:
            t = '%s %s %s %s %s' % (a[1], '≤' if ca else '<', v, '≤' if cb else '<', b[1])
        words.append(t)
        sets.append('{%s : %s}' % (v, t))
    return ' or '.join(words), ' ∪ '.join(sets)


# ---------------------------------------------------------------- linear, quadratic, both (set notation)
def f_both():
    out = []
    for (p, q, r, s), (a, b, c), sign in [((3, -5, 1, 7), (2, -7, -15), '≤'), ((5, 2, 2, 17), (1, -2, -8), '>'), ((4, 3, 1, -9), (1, 1, -12), '<'),
                                          ((2, -1, -1, 11), (3, -10, -8), '≤'), ((6, -7, 2, 9), (1, -9, 18), '≥'), ((7, 1, 3, 13), (2, -3, -9), '<'),
                                          ((3, 4, 1, -2), (1, 3, -10), '≤'), ((5, -3, 1, 9), (2, -11, 12), '>'), ((5, 0, 2, 9), (1, 0, -16), '<'), ((8, -5, 3, 15), (4, -4, -3), '≤')]:
        # (i) px + q > rx + s   (ii) ax^2 + bx + c sign 0
        lin_ok = lambda x: p * x + q > r * x + s
        xl = Fr(s - q, p - r)
        assert p > r
        cmp = {'<': lambda v: v < 0, '≤': lambda v: v <= 0, '>': lambda v: v > 0, '≥': lambda v: v >= 0}[sign]
        f = lambda x: a * x * x + b * x + c
        qpred = lambda x: cmp(f(x))
        rts = qroots(a, b, c)
        if len(rts) != 2: continue
        P1 = solve_set(lin_ok, [(float(xl), F_(xl), xl)]); verify(lin_ok, P1)
        P2 = solve_set(qpred, rts, nonstrict=sign in '≤≥'); verify(qpred, P2)
        both = lambda x: lin_ok(x) and qpred(x)
        crit = sorted({(float(xl), F_(xl), xl)} | set(rts))
        P3 = solve_set(both, crit, nonstrict=sign in '≤≥'); verify(both, P3)
        w1, _ = ineq_text(P1); w2, s2 = ineq_text(P2); w3, s3 = ineq_text(P3)
        if not P3: continue
        q_ = 'Find the set of values of x for which'
        L = '%s > %s' % (poly([(p, 1), (q, 0)]), poly([(r, 1), (s, 0)]))
        Qd = '%s %s 0' % (poly([(a, 2), (b, 1), (c, 0)]), sign)
        parts = [(L, [['M1', 'collects x terms: %dx > %d' % (p - r, s - q)], ['A1', w1]]),
                 (Qd, [['M1', 'finds the critical values x = %s and x = %s' % (rts[0][1], rts[1][1])], ['M1', 'chooses the %s region' % ('inside' if sign in '<≤' else 'outside')], ['A1', '%s (or %s)' % (w2, s2)]]),
                 ('both %s and %s\nGive your answer in set notation.' % (L, Qd), [['B1ft', s3]])]
        out.append(item(COMB, 1600, q_, parts=parts, source='Spec 2.5 (linear and quadratic inequalities, set notation; layout of 2022 P1 Q6(c))', tpl='mks_ineq_both',
                        expl='(a) %s. (b) Critical values %s and %s; the quadratic is %s 0 %s them, so %s. (c) Overlap the two on a number line: %s.' % (
                            w1, rts[0][1], rts[1][1], sign, 'between' if sign in '<≤' else 'outside', w2, s3)))
    return out


# ---------------------------------------------------------------- curve below / above a line
def f_below():
    out = []
    for a, b, c, m, k, which in [(1, -3, 2, 2, -1, 'below'), (2, 1, -3, 1, 2, 'below'), (1, 2, -1, -1, 4, 'above'), (1, -6, 10, 1, -2, 'below'),
                                 (3, -2, -1, 2, 1, 'below'), (1, 4, 1, 2, 4, 'above'), (2, -5, 1, -1, 3, 'below'), (1, 0, -7, 3, -1, 'above'),
                                 (2, 3, -4, 1, 1, 'below'), (1, -1, -5, -2, 3, 'above')]:
        # curve y = ax^2 + bx + c, line y = mx + k
        A_, B_, C_ = a, b - m, c - k
        rts = qroots(A_, B_, C_)
        if len(rts) != 2: continue
        pred = (lambda x: a * x * x + b * x + c < m * x + k) if which == 'below' else (lambda x: a * x * x + b * x + c > m * x + k)
        P = solve_set(pred, rts, nonstrict=False); verify(pred, P)
        w, st = ineq_text(P)
        curve, line = poly([(a, 2), (b, 1), (c, 0)]), poly([(m, 1), (k, 0)])
        q_ = 'The curve C has equation y = %s\nThe line l has equation y = %s' % (curve, line)
        parts = [('Find the exact set of values of x for which C lies %s l.' % which,
                  [['M1', 'sets %s %s %s and collects: %s %s 0' % (curve, '<' if which == 'below' else '>', line, poly([(A_, 2), (B_, 1), (C_, 0)]), '<' if which == 'below' else '>')],
                   ['M1', 'solves for the critical values: x = %s' % ' and x = '.join(r_[1] for r_ in rts)],
                   ['A1', 'critical values exact'], ['A1', '%s (or %s)' % (w, st)]])]
        out.append(item(QI, 1640, q_, parts=parts, source='Spec 2.5 (px^2 + qx + r < ax + b as the curve below the line; layout of 2020 Nov P1 Q7)', tpl='mks_ineq_below',
                        expl='Where the curve is %s the line, %s %s 0. The critical values are %s; a positive x^2 term means the quadratic is negative between them, so %s.' % (
                            which, poly([(A_, 2), (B_, 1), (C_, 0)]), '<' if which == 'below' else '>', ' and '.join(r_[1] for r_ in rts), w)))
    return out


# ---------------------------------------------------------------- brackets and fractions
def f_brackets():
    out = []
    # (x + p)(qx + r) sign s x(x + t) + u  ->  quadratic
    cands = [((2, 2, -3), (1, 4), '<'), ((1, 2, 5), (3, -2), '≥'), ((-3, 2, 4), (-2, 6), '>'), ((4, 2, -1), (2, 1), '≤'),
             ((-1, 3, 2), (1, -3), '<'), ((5, 2, -2), (-1, 7), '≥'), ((3, 2, 1), (4, 9), '<'), ((-2, 3, 5), (0, -4), '>'),
             ((1, 3, -4), (2, 0), '≤'), ((6, 2, -5), (5, -1), '>')]
    for (p, q, r), (t, u), sign in cands:
        # lhs - rhs where rhs = x^2 + t x + u
        a = q - 1; b = q * p + r - t; c = p * r - u
        if a == 0: continue
        rts = qroots(a, b, c)
        if len(rts) != 2: continue
        cmp = {'<': lambda v: v < 0, '≤': lambda v: v <= 0, '>': lambda v: v > 0, '≥': lambda v: v >= 0}[sign]
        pred = lambda x: cmp((x + p) * (q * x + r) - (x * x + t * x + u))
        P = solve_set(pred, rts, nonstrict=sign in '≤≥'); verify(pred, P)
        w, st = ineq_text(P)
        lhs = '(%s)(%s)' % (poly([(1, 1), (p, 0)]), poly([(q, 1), (r, 0)]))
        rhs = poly([(1, 2), (t, 1), (u, 0)])
        q_ = 'Find the set of values of x for which\n%s %s %s\ngiving your answer in set notation.' % (lhs, sign, rhs)
        scheme = [['M1', 'expands and collects on one side: %s %s 0' % (poly([(a, 2), (b, 1), (c, 0)]), sign)],
                  ['M1', 'critical values x = %s' % ' and x = '.join(r_[1] for r_ in rts)], ['A1', 'both critical values correct'], ['A1', st]]
        out.append(item(QI, 1620, q_, scheme=scheme, source='Spec 2.5 (inequalities with brackets; layout of 2022 P1 Q6(c))', tpl='mks_ineq_brackets',
                        expl='Expanding gives %s %s 0. Its roots are %s, so %s.' % (poly([(a, 2), (b, 1), (c, 0)]), sign, ' and '.join(r_[1] for r_ in rts), w)))
    # fractions: (x - p)/m - (x + q)/n ... make a quadratic: x^2/m - (x + q)/n sign k
    for m, n, qq, k, sign in [(2, 3, 1, 1, '<'), (3, 4, 2, 2, '>'), (4, 2, -3, 3, '≤'), (2, 5, 4, 1, '≥'), (3, 2, -1, 2, '<'), (6, 3, 2, 1, '≥')]:
        # x^2/m - (x + qq)/n sign k  ->  n x^2 - m x - m qq - m n k sign 0
        a, b, c = n, -m, -m * qq - m * n * k
        rts = qroots(a, b, c)
        if len(rts) != 2: continue
        cmp = {'<': lambda v: v < 0, '≤': lambda v: v <= 0, '>': lambda v: v > 0, '≥': lambda v: v >= 0}[sign]
        pred = lambda x: cmp(x * x / m - (x + qq) / n - k)
        P = solve_set(pred, rts, nonstrict=sign in '≤≥'); verify(pred, P)
        w, st = ineq_text(P)
        q_ = 'Find the set of values of x for which\nx^2/%d - (%s)/%d %s %d\ngiving your answer in set notation.' % (m, poly([(1, 1), (qq, 0)]), n, sign, k)
        scheme = [['M1', 'multiplies by %d (positive, so the sign stays): %s %s 0' % (m * n, poly([(a, 2), (b, 1), (c, 0)]), sign)],
                  ['M1', 'critical values x = %s' % ' and x = '.join(r_[1] for r_ in rts)], ['A1', 'both critical values correct'], ['A1', st]]
        out.append(item(QI, 1640, q_, scheme=scheme, source='Spec 2.5 (inequalities with fractions; layout of 2022 P1 Q6(c))', tpl='mks_ineq_fractions',
                        expl='Multiply through by %d to clear the fractions: %s %s 0. Roots %s, so %s.' % (m * n, poly([(a, 2), (b, 1), (c, 0)]), sign, ' and '.join(r_[1] for r_ in rts), w)))
    return out


# ---------------------------------------------------------------- rational inequalities
def f_rational():
    out = []
    # a/x < b x + c  (the spec's a/x < b idea): multiply by x^2: a x < b x^3 + c x^2 -> x(b x^2 + c x - a) > 0
    for a, b, c, sign in [(6, 1, -1, '<'), (12, 1, 1, '<'), (8, 1, 2, '>'), (10, 1, -3, '>'), (15, 2, 1, '<'), (4, 1, 3, '<'), (3, 1, -2, '>'), (20, 1, 1, '>')]:
        rts = qroots(b, c, -a)
        if len(rts) != 2: continue
        crit = sorted(rts + [(0.0, '0', Fr(0))])
        pred = (lambda x: x != 0 and a / x < b * x + c) if sign == '<' else (lambda x: x != 0 and a / x > b * x + c)
        P = solve_set(pred, crit, defined=lambda x: x != 0, nonstrict=False)
        verify(pred, P, defined=lambda x: x != 0)
        w, st = ineq_text(P)
        rhs = poly([(b, 1), (c, 0)])
        q_ = 'Find the set of values of x for which\n%d/x %s %s,   x ≠ 0' % (a, sign, rhs)
        scheme = [['M1', 'multiplies both sides by x^2 (not x, whose sign is unknown): %dx %s %s' % (a, sign, poly([(b, 3), (c, 2)]))],
                  ['M1', 'factorises: x(%s) %s 0' % (poly([(b, 2), (c, 1), (-a, 0)]), '>' if sign == '<' else '<')],
                  ['A1', 'critical values 0, %s' % ', '.join(r_[1] for r_ in rts)], ['M1', 'chooses the correct regions (sketch of the cubic)'], ['A1', '%s (or %s)' % (w, st)]]
        out.append(item(RAT, 1740, q_, scheme=scheme, source='Spec 2.5 (the spec\'s a/x < b becomes ax < bx^2; layout of 2024 P1 Q5(b))', tpl='mks_ineq_recip',
                        expl='Multiplying by x could flip the sign when x < 0, so multiply by x^2 > 0 instead. The cubic x(%s) has roots 0, %s, giving %s.' % (
                            poly([(b, 2), (c, 1), (-a, 0)]), ', '.join(r_[1] for r_ in rts), w)))
    # (x + p)/(x + q) > r : multiply by (x + q)^2
    for p, q, r, sign in [(3, -2, 2, '>'), (1, 4, 3, '<'), (-5, 1, 2, '≤'), (2, -3, -1, '>'), (7, 2, 4, '<'), (-1, -4, 3, '≥')]:
        pred_raw = (lambda x: (x + p) / (x + q))
        cmp = {'<': lambda v: v < r, '≤': lambda v: v <= r, '>': lambda v: v > r, '≥': lambda v: v >= r}[sign]
        pred = lambda x: x != -q and cmp(pred_raw(x))
        # (x + p)(x + q) - r (x + q)^2 sign 0 -> (x + q)((x + p) - r(x + q))
        xr = Fr(r * q - p, 1 - r) if r != 1 else None
        if xr is None or xr == -q: continue
        crit = sorted([(float(-q), F_(-q), Fr(-q)), (float(xr), F_(xr), xr)])
        P = solve_set(pred, crit, defined=lambda x: x != -q)
        verify(pred, P, defined=lambda x: x != -q)
        w, st = ineq_text(P)
        q_ = 'Find the set of values of x for which\n(%s)/(%s) %s %d,   x ≠ %d' % (poly([(1, 1), (p, 0)]), poly([(1, 1), (q, 0)]), sign, r, -q)
        scheme = [['M1', 'multiplies by (%s)^2: (%s)(%s) %s %d(%s)^2' % (poly([(1, 1), (q, 0)]), poly([(1, 1), (p, 0)]), poly([(1, 1), (q, 0)]), sign, r, poly([(1, 1), (q, 0)]))],
                  ['M1', 'collects and factorises: (%s)(%s) %s 0' % (poly([(1, 1), (q, 0)]), poly([(1 - r, 1), (p - r * q, 0)]) if 1 - r > 0 else poly([(p - r * q, 0), (1 - r, 1)]), sign)],
                  ['A1', 'critical values x = %d and x = %s' % (-q, F_(xr))], ['A1', '%s (or %s); x = %d excluded' % (w, st, -q)]]
        out.append(item(RAT, 1720, q_, scheme=scheme, source='Spec 2.5 (inequalities with fractions; layout of 2024 P1 Q5(b))', tpl='mks_ineq_frac2',
                        expl='Multiply by the square of the denominator so the sign cannot flip. The critical values are %d (where the fraction is undefined, never included) and %s, giving %s.' % (-q, F_(xr), w)))
    return out


FAMILIES = [f_both, f_below, f_brackets, f_rational]
TPL_RATE = {'mks_ineq_both': 1600, 'mks_ineq_below': 1640, 'mks_ineq_brackets': 1620, 'mks_ineq_fractions': 1640, 'mks_ineq_recip': 1740, 'mks_ineq_frac2': 1720}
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
