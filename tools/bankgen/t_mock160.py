"""Maths mock bank: 1.6.0 Exponential functions (22 Dec 2026).
The one real 1.6.0 question (2022 P2 Q2, an exponential sketch and equation) is twinned in 1.6.4, so this topic is
spec 6.1 / 6.2 / 6.3 fill (docs/maths-spec-coverage.md): "know and use the function a^x and its graph", "know and use
the function e^x and its graph" (to include y = e^(ax + b) + c), "know that the gradient of e^(kx) is k e^(kx) and hence
understand why the exponential model is suitable", and "solution of equations of the form e^(ax + b) = p and
ln(ax + b) = q". Layouts follow 2022 P2 Q2 and the short exponential parts of the real papers:
- f(x) = A e^(kx + b) + c: y-intercept, asymptote, exact x-intercept, range;
- y = p q^x through two points: p and q, then a value;
- the gradient of A e^(kx): the point with a given gradient, exactly, and the tangent there;
- N = N0 e^(kt): the rate of change is proportional to N, and when the rate reaches a value;
- e^(ax + b) = p and ln(ax + b) = q, exactly; a quadratic in e^x.
Every exact answer is substituted back numerically."""
import math
from fractions import Fraction as Fr
from core import Q, text_key

T = '1.6.0 Exponential functions'
GR, GK, EQ = 'Graphs of exponentials', 'Gradient of e^(kx)', 'Exponential equations with e'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def lnv(p):
    """ln of a positive Fraction as text"""
    p = Fr(p)
    if p.denominator == 1: return 'ln %d' % p.numerator
    if p.numerator == 1: return '-ln %d' % p.denominator
    return 'ln(%s)' % F_(p)


def lin_ln(c0, c1, p, d):
    """(c0 + c1 ln p)/d as text, value check returned too"""
    c0, c1, d = Fr(c0), Fr(c1), Fr(d)
    val = (float(c0) + float(c1) * math.log(float(p))) / float(d)
    # normalise sign of d; a fractional divisor becomes a coefficient
    if d < 0: c0, c1, d = -c0, -c1, -d
    if d.denominator != 1: c0, c1, d = c0 / d, c1 / d, Fr(1)
    L = lnv(p)
    neg_ln = L.startswith('-')
    if neg_ln: L, c1 = L[1:], -c1
    c1t = ('' if abs(c1) == 1 else ('(%s)' % F_(abs(c1)) if Fr(c1).denominator != 1 else F_(abs(c1))) + ' ') + L if c1 != 0 else ''
    if c0 == 0:
        num = ('-' if c1 < 0 else '') + c1t
    elif c1 == 0:
        num = F_(c0)
    elif c1 > 0:
        num = '%s + %s' % (F_(c0), c1t) if c0 > 0 else '%s - %s' % (c1t, F_(-c0))
    else:
        num = '%s - %s' % (F_(c0), c1t)
    if d == 1: return num, val
    if c0 != 0 and c1 != 0: return '(%s)/%s' % (num, F_(d)), val
    if num.startswith('-'): return '-(%s)/%s' % (num[1:], F_(d)) if ' ' in num[1:] else '-%s/%s' % (num[1:], F_(d)), val
    return ('(%s)/%s' % (num, F_(d)) if ' ' in num else '%s/%s' % (num, F_(d))), val


def karg(k, v='x'):
    k = Fr(k)
    if k == 1: return v
    if k == -1: return '-' + v
    if k.denominator == 1: return '%d%s' % (k, v)
    if k.numerator == 1: return '%s/%d' % (v, k.denominator)
    return '%d%s/%d' % (k.numerator, v, k.denominator)


def arg_(k, b):
    return karg(k) + ('' if b == 0 else (' + %d' % b if b > 0 else ' - %d' % -b))


def expo(A, k, b):
    """A e^(kx + b) text"""
    At = '' if A == 1 else ('-' if A == -1 else F_(A))
    return '%se^(%s)' % (At, arg_(k, b)) if (b != 0 or k != 1) else '%se^x' % At


# ---------------------------------------------------------------- f(x) = A e^(kx + b) + c
def f_graph():
    out = []
    for A, k, b, c in [(3, 2, -1, -6), (2, -1, 0, -8), (5, 3, 0, -10), (4, -2, 1, -12), (-2, 1, 0, 6), (-3, 2, 0, 9),
                       (6, 1, -2, -3), (2, 4, 0, -14), (-4, -1, 0, 10), (8, -3, 0, -2), (3, 1, 2, -12), (-5, 2, -1, 20)]:
        y0 = A * math.exp(b) + c
        y0t = ('%d' % (A + c)) if b == 0 else '%s%s %s %d' % ('' if A == 1 else ('-' if A == -1 else A), 'e' if b == 1 else 'e^(%d)' % b, '+' if c > 0 else '-', abs(c))
        # x-intercept: e^(kx + b) = -c/A
        r = Fr(-c, A)
        assert r > 0
        xt, xv = lin_ln(-b, 1, r, k)
        assert abs(A * math.exp(k * xv + b) + c) < 1e-9
        rng = 'f(x) > %d' % c if A > 0 else 'f(x) < %d' % c
        f = expo(A, k, b) + (' + %d' % c if c > 0 else ' - %d' % -c)
        q_ = 'The function f is defined by\nf(x) = %s, x ∈ ℝ' % f
        parts = [('Find the coordinates of the point where the curve y = f(x) crosses the y-axis.', [['B1', '(0, %s)' % y0t]]),
                 ('Write down the equation of the asymptote to the curve y = f(x).', [['B1', 'y = %d' % c]]),
                 ('Find the exact x-coordinate of the point where the curve y = f(x) crosses the x-axis.', [['M1', 'e^(%s) = %s' % (arg_(k, b), F_(r))], ['M1', 'takes ln of both sides'], ['A1', 'x = %s' % xt]]),
                 ('State the range of f.', [['B1', rng]])]
        parts = [(t_, [[c_, d_.replace('e^(x)', 'e^x')] for c_, d_ in sc_]) for t_, sc_ in parts]
        out.append(item(GR, 1600, q_, parts=parts, source='Spec 6.1 (the graph of y = e^(ax + b) + c; layout of 2022 P2 Q2)', tpl='mks_e_graph',
                        expl='At x = 0, y = %s. As e^(...) → 0 the curve approaches y = %d. f(x) = 0 gives e^(%s) = %s, so x = %s ≈ %.3f. The exponential term is always %s, so %s.' % (
                            y0t, c, arg_(k, b), F_(r), xt, xv, 'positive' if A > 0 else 'negative', rng)))
    return out


# ---------------------------------------------------------------- y = p q^x through two points
def f_aq():
    out = []
    for p, q, x1, x2, Y in [(3, 2, 1, 4, 1000), (5, 3, 2, 3, 5000), (Fr(1, 2), 4, 1, 2, 500), (12, Fr(1, 2), 1, 3, Fr(1, 10)), (2, 5, 1, 3, 10000),
                            (40, Fr(3, 4), 1, 2, 5), (7, 2, 2, 5, 3000), (100, Fr(1, 5), 1, 2, Fr(1, 2)), (4, 3, 1, 3, 2000), (9, Fr(2, 3), 1, 3, 1)]:
        y1, y2 = p * Fr(q) ** x1, p * Fr(q) ** x2
        qq = (y2 / y1)
        # q = (y2/y1)^(1/(x2-x1))
        from sympy import Rational, root, nsimplify
        qv = nsimplify(Rational(qq.numerator, qq.denominator) ** Rational(1, x2 - x1))
        assert qv == Rational(Fr(q).numerator, Fr(q).denominator)
        xY = math.log(float(Fr(Y) / p)) / math.log(float(q))
        if abs((xY * 100) % 1 - 0.5) < 0.02: continue
        q_ = 'The curve with equation y = ab^x, where a and b are positive constants, passes through the points (%d, %s) and (%d, %s).' % (x1, F_(y1), x2, F_(y2))
        parts = [('Find the value of a and the value of b.', [['M1', 'divides: b%s = %s' % ('^%d' % (x2 - x1) if x2 - x1 > 1 else '', F_(qq))], ['A1', 'b = %s' % F_(q)], ['A1', 'a = %s' % F_(p)]]),
                 ('Find, to 3 significant figures, the value of x for which y = %s' % F_(Y), [['M1', '%s(%s)^x = %s and takes logs' % (F_(p), F_(q), F_(Y))], ['A1', 'x = %.3g' % xY]])]
        out.append(item(GR, 1610, q_, parts=parts, source='Spec 6.1 (the function a^x and its graph; layout of 2022 P2 Q2)', tpl='mks_e_aq',
                        expl='Dividing the two equations: %sb = %s and a = %s. Then (%s)^x = %s, x = ln(%s)/ln(%s) = %.3g.' % (
                            'b^%d = %s, so ' % (x2 - x1, F_(qq)) if x2 - x1 > 1 else '', F_(q), F_(p), F_(q), F_(Fr(Y) / p), F_(Fr(Y) / p), F_(q), xY)))
    return out


# ---------------------------------------------------------------- gradient of A e^(kx)
def f_grad():
    out = []
    for A, k, G in [(4, 3, 24), (2, 5, 30), (6, 2, 36), (3, 4, 60), (5, 2, 30), (8, Fr(1, 2), 12), (2, 3, 18), (10, Fr(1, 5), 6),
                    (3, 2, 30), (4, 5, 100), (6, 3, 54), (5, 4, 60)]:
        # dy/dx = A k e^(kx) = G -> e^(kx) = G/(A k)
        r = Fr(G) / (A * k)
        assert r > 0 and r != 1
        xt, xv = lin_ln(0, 1, r, k)
        y = A * r
        assert abs(A * k * math.exp(float(k) * xv) - G) < 1e-9 and abs(A * math.exp(float(k) * xv) - float(y)) < 1e-9
        # tangent at x = 0: y = A k x + A
        q_ = 'The curve C has equation y = %s' % expo(A, k, 0)
        parts = [('Find the equation of the tangent to C at the point where x = 0', [['M1', 'dy/dx = %s' % expo(A * k, k, 0)],
                                                                                    ['A1', 'y = %sx + %d' % (F_(A * k) if A * k != 1 else '', A)]]),
                 ('The point P on C has gradient %d. Find the exact coordinates of P.' % G, [['M1', '%s = %d' % (expo(A * k, k, 0), G)], ['M1', 'uses ln'], ['A1', 'x = %s' % xt], ['A1', 'y = %s' % F_(y)]])]
        out.append(item(GK, 1610, q_, parts=parts, source='Spec 6.2 (the gradient of e^(kx) is k e^(kx); layout of 2022 P2 Q2)', tpl='mks_e_grad',
                        expl='dy/dx = %s. At x = 0 the gradient is %s and y = %d. Setting the gradient to %d gives e^(%s) = %s, so x = %s and y = %d × %s = %s.' % (
                            expo(A * k, k, 0), F_(A * k), A, G, karg(k), F_(r), xt, A, F_(r), F_(y))))
    return out


# ---------------------------------------------------------------- N = N0 e^(kt): rate proportional to N
def f_rate():
    out = []
    for N0, k, R, ctx in [(500, Fr(1, 5), 300, ('bacteria in a culture', 'hours', 'bacteria per hour')), (200, Fr(1, 10), 60, ('fish in a lake', 'years', 'fish per year')),
                          (1200, Fr(1, 4), 900, ('followers of an account', 'weeks', 'followers per week')), (80, Fr(1, 2), 200, ('cells in a sample', 'days', 'cells per day')),
                          (3000, Fr(1, 20), 450, ('people in a town', 'years', 'people per year')), (50, Fr(3, 10), 75, ('rabbits on an island', 'months', 'rabbits per month')),
                          (400, Fr(1, 8), 150, ('trees in a forest', 'years', 'trees per year')), (2500, Fr(1, 25), 300, ('users of an app', 'days', 'users per day'))]:
        # dN/dt = k N0 e^(kt) = R -> e^(kt) = R/(k N0)
        r = Fr(R) / (k * N0)
        if r <= 1: continue
        tt, tv = lin_ln(0, 1, r, k)
        assert abs(float(k) * N0 * math.exp(float(k) * tv) - R) < 1e-9
        N_at = N0 * r
        kd = ('%.3f' % float(k)).rstrip('0')
        q_ = 'The number, N, of %s is modelled by the equation\nN = %de^(%st)\nwhere t is the time in %s after the start of the study.' % (ctx[0], N0, kd, ctx[1])
        parts = [('Show that dN/dt is proportional to N, stating the constant of proportionality.', [['M1', 'dN/dt = %se^(%st)' % (F_(k * N0), kd)], ['A1', 'dN/dt = %sN, constant %s' % (kd, kd)]]),
                 ('Find, according to the model, the exact time at which the rate of increase is %d %s.' % (R, ctx[2]), [['M1', '%se^(%st) = %d' % (F_(k * N0), kd, R)], ['M1', 'uses ln'], ['A1', 't = %s' % tt]]),
                 ('Find the value of N at this time.', [['B1', 'N = %s' % F_(N_at)]])]
        out.append(item(GK, 1620, q_, parts=parts, source='Spec 6.2 (the gradient of e^(kx) and why the exponential model is suitable; layout of 2022 P2 Q2)', tpl='mks_e_rate',
                        expl='dN/dt = %s × %de^(%st) = %sN, so the rate is proportional to N. %se^(%st) = %d gives e^(%st) = %s, t = %s ≈ %.2f. Then N = dN/dt ÷ %s = %s.' % (
                            kd, N0, kd, kd, F_(k * N0), kd, R, kd, F_(r), tt, tv, kd, F_(N_at))))
    return out


# ---------------------------------------------------------------- e^(ax + b) = p, ln(ax + b) = q; quadratic in e^x
def f_eq():
    out = []
    for (a1, b1, p), (a2, b2, qv) in [((2, 1, 7), (3, -1, 2)), ((3, -2, 5), (2, 5, 1)), ((1, 4, 10), (4, 1, 3)), ((5, 0, 9), (1, 3, 2)),
                                      ((2, -3, 4), (5, -2, 1)), ((4, 1, 3), (2, 1, 4)), ((3, 0, 11), (3, 2, 2)), ((2, 5, 6), (6, -1, 3))]:
        x1t, x1v = lin_ln(-b1, 1, p, a1)
        assert abs(math.exp(a1 * x1v + b1) - p) < 1e-9
        # ln(a2 x + b2) = q -> x = (e^q - b2)/a2
        x2v = (math.exp(qv) - b2) / a2
        assert abs(math.log(a2 * x2v + b2) - qv) < 1e-9
        eq_ = 'e^%d' % qv if qv != 1 else 'e'
        x2t = ('(%s %s %d)/%d' % (eq_, '-' if b2 > 0 else '+', abs(b2), a2) if b2 != 0 else '%s/%d' % (eq_, a2)) if a2 != 1 else ('%s %s %d' % (eq_, '-' if b2 > 0 else '+', abs(b2)))
        arg1 = '%sx%s' % ('' if a1 == 1 else a1, '' if b1 == 0 else (' + %d' % b1 if b1 > 0 else ' - %d' % -b1))
        arg2 = '%sx%s' % ('' if a2 == 1 else a2, '' if b2 == 0 else (' + %d' % b2 if b2 > 0 else ' - %d' % -b2))
        q_ = 'Find the exact solutions of the equations'
        parts = [('e^(%s) = %d' % (arg1, p), [['M1', '%s = ln %d' % (arg1, p)], ['A1', 'x = %s' % x1t]]),
                 ('ln(%s) = %d' % (arg2, qv), [['M1', '%s = %s' % (arg2, eq_)], ['A1', 'x = %s' % x2t]])]
        out.append(item(EQ, 1600, q_, parts=parts, source='Spec 6.3 (equations e^(ax + b) = p and ln(ax + b) = q; layout of 2022 P2 Q2)', tpl='mks_e_eq',
                        expl='(a) Take ln: %s = ln %d, x = %s ≈ %.4f. (b) Take e: %s = %s, x = %s ≈ %.4f.' % (arg1, p, x1t, x1v, arg2, eq_, x2t, x2v)))
    # quadratic in e^x
    for r1, r2, m in [(2, 5, 1), (3, 4, 1), (3, 6, 1), (Fr(1, 2), 3, 2), (2, 7, 1), (Fr(1, 3), 4, 3), (3, 5, 1), (Fr(3, 2), 2, 2)]:
        # m(e^x - r1)(e^x - r2) = 0 -> m e^(2x) - m(r1 + r2) e^x + m r1 r2
        Bc = -m * (r1 + r2); Cc = m * r1 * r2
        assert Bc.denominator == 1 if isinstance(Bc, Fr) else True
        Bc, Cc = int(Bc), int(Cc)
        sols = []
        for r in (r1, r2):
            t_, v_ = lin_ln(0, 1, r, 1)
            assert abs(m * math.exp(2 * v_) + Bc * math.exp(v_) + Cc) < 1e-9
            sols.append(t_)
        mt = '' if m == 1 else str(m)
        eqt = '%se^(2x) - %de^x + %d = 0' % (mt, -Bc, Cc)
        q_ = 'Solve the equation\n%s\ngiving your answers in the form ln k, where k is a rational constant.' % eqt
        q_ = q_.replace('in the form ln k, where k is a rational constant.', 'as exact values.') if all(Fr(r).denominator == 1 for r in (r1, r2)) else q_
        scheme = [['M1', 'treats it as a quadratic in e^x'], ['A1', 'e^x = %s, e^x = %s' % (F_(r1), F_(r2))], ['M1', 'takes ln of a positive root'], ['A1', 'x = %s, x = %s' % tuple(sols)]]
        out.append(item(EQ, 1640, q_, scheme=scheme, source='Spec 6.3 (e^x as the inverse of ln x; a quadratic in e^x; layout of 2022 P2 Q2)', tpl='mks_e_quad',
                        expl='Let u = e^x: %su^2 - %du + %d = 0 gives u = %s or %s, both positive, so x = %s or %s.' % (mt, -Bc, Cc, F_(r1), F_(r2), sols[0], sols[1])))
    return out


FAMILIES = [f_graph, f_aq, f_grad, f_rate, f_eq]
TPL_RATE = {'mks_e_graph': 1600, 'mks_e_aq': 1610, 'mks_e_grad': 1610, 'mks_e_rate': 1620, 'mks_e_eq': 1600, 'mks_e_quad': 1640}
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
