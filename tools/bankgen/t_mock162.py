"""Maths mock bank: 1.6.2 Logarithms (22 Dec 2026).
No real 9MA0 question is tagged 1.6.2 on its own: logarithms appear inside the exponential, laws-of-logs and
log-graph questions twinned in 1.6.0, 1.6.3, 1.6.4 and 1.6.5. So this topic is spec 6.3 fill
(docs/maths-spec-coverage.md): "know and use the definition of log_a x as the inverse of a^x, where a is positive and
x > 0; know and use the function ln x and its graph; know and use ln x as the inverse function of e^x". Layouts follow
the short log parts of the real papers (2022 P2 Q2, 2019 P2 Q9):
- exact values of logs without a calculator (log_a of powers, roots and reciprocals);
- log_a(px + q) = n and log_x N = r solved by writing them in index form;
- y = ln(ax + b) + c: asymptote, exact intercepts, and the point where the gradient is a given value;
- f(x) = e^(ax) + b and g(x) = ln(ax + b): the inverse function, its domain and range.
Every answer is checked exactly (Fractions) or by substitution."""
import math
from fractions import Fraction as Fr
from core import Q, text_key

T = '1.6.2 Logarithms'
EV, NL, SL = 'Evaluating logs', 'Natural logarithms', 'Solving with logs'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def lin(a, b, v='x'):
    t = ('' if a == 1 else ('-' if a == -1 else str(a))) + v
    return t if b == 0 else '%s %s %d' % (t, '+' if b > 0 else '-', abs(b))


# ---------------------------------------------------------------- exact values
def f_eval():
    out = []
    # (base, argument text, exact value)
    bank = [(2, '32', Fr(5)), (3, '1/9', Fr(-2)), (5, '√5', Fr(1, 2)), (4, '8', Fr(3, 2)), (9, '27', Fr(3, 2)), (2, '1/√2', Fr(-1, 2)),
            (8, '2', Fr(1, 3)), (27, '1/3', Fr(-1, 3)), (16, '64', Fr(3, 2)), (10, '0.001', Fr(-3)), (5, '125√5', Fr(7, 2)), (3, '∛9', Fr(2, 3)),
            (25, '1/125', Fr(-3, 2)), (4, '1/32', Fr(-5, 2)), (7, '1', Fr(0)), (6, '√6', Fr(1, 2)), (2, '∜8', Fr(3, 4)), (81, '3', Fr(1, 4))]
    def num(t):
        t = t.replace('∛', 'cbrt').replace('∜', 'qrt')
        if t.startswith('cbrt'): return float(t[4:]) ** (1 / 3)
        if t.startswith('qrt'): return float(t[3:]) ** 0.25
        if t == '1/√2': return 2 ** -0.5
        if t.startswith('√'): return math.sqrt(float(t[1:]))
        if '√' in t:
            a, b = t.split('√'); return float(a) * math.sqrt(float(b))
        if '/' in t:
            a, b = t.split('/'); return float(a) / float(b)
        return float(t)
    for b, t, v in bank:
        assert abs(math.log(num(t), b) - float(v)) < 1e-9, (b, t)
    groups = [bank[i:i + 3] for i in range(0, len(bank), 3)] + [[bank[i], bank[(i + 7) % 18], bank[(i + 13) % 18]] for i in range(0, 18, 3)]
    for trio in groups:
        q_ = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
        parts = [('Find the exact value of log_%d(%s)' % (b, t), [['M1', 'writes %s as a power of %d' % (t, b)], ['A1', F_(v)]]) for b, t, v in trio]
        out.append(item(EV, 1600, q_, parts=parts, source='Spec 6.3 (log_a x as the inverse of a^x; layout of 2022 P2 Q2)', tpl='mks_lg_eval',
                        expl='; '.join('%s = %d^(%s), so log_%d(%s) = %s' % (t, b, F_(v), b, t, F_(v)) for b, t, v in trio) + '.'))
    # combined expression
    for (b1, t1, v1), (b2, t2, v2), k in [(bank[0], bank[1], 2), (bank[3], bank[4], 3), (bank[6], bank[9], 1), (bank[12], bank[15], 4), (bank[2], bank[13], 2), (bank[10], bank[17], 3)]:
        tot = v1 * k - v2
        q_ = 'Without using a calculator, find the exact value of\n%dlog_%d(%s) - log_%d(%s)\nShow each step of your working.' % (k, b1, t1, b2, t2)
        q_ = q_.replace('\n1log', '\nlog')
        scheme = [['M1', 'evaluates one log exactly'], ['M1', 'evaluates the other log exactly'], ['A1', F_(tot)]]
        out.append(item(EV, 1600, q_, scheme=scheme, source='Spec 6.3 (log_a x as the inverse of a^x; layout of 2022 P2 Q2)', tpl='mks_lg_combo',
                        expl='log_%d(%s) = %s and log_%d(%s) = %s, so the value is %d × %s - (%s) = %s.' % (b1, t1, F_(v1), b2, t2, F_(v2), k, F_(v1), F_(v2), F_(tot))))
    return out


# ---------------------------------------------------------------- index form
def f_index():
    out = []
    for (b, a, c, n), (N, r) in [((3, 2, -1, 4), (64, Fr(3, 2))), ((2, 3, 1, 5), (125, 3)), ((5, 1, 4, 2), (81, Fr(4, 3))), ((2, 5, -2, 3), (32, Fr(5, 2))),
                                 ((4, 2, 1, Fr(3, 2)), (27, Fr(3, 2))), ((10, 4, 0, 2), (16, Fr(4, 3))), ((3, 1, -5, 3), (8, Fr(3, 4))), ((7, 3, 1, 2), (9, Fr(2, 3))),
                                 ((2, 1, 3, -1), (100, 2)), ((9, 2, 5, Fr(3, 2)), (4, Fr(2, 3)))]:
        rhs = Fr(b) ** int(n) if Fr(n).denominator == 1 else Fr(round(b ** float(n)))
        assert abs(float(rhs) - b ** float(n)) < 1e-9
        x1 = (rhs - c) / a
        assert abs(math.log(a * float(x1) + c, b) - float(n)) < 1e-9
        # log_x N = r -> x = N^(1/r)
        x2 = round(N ** (1 / float(r)))
        assert abs(x2 ** float(r) - N) < 1e-9
        q_ = 'Solve, giving each answer as an exact value,'
        parts = [('log_%d(%s) = %s' % (b, lin(a, c), F_(n)), [['M1', '%s = %d^(%s)' % (lin(a, c), b, F_(n)) if Fr(n).denominator != 1 or n < 0 else '%s = %d^%s' % (lin(a, c), b, F_(n))], ['A1', 'x = %s' % F_(x1)]]),
                 ('log_x(%d) = %s' % (N, F_(r)), [['M1', 'x^(%s) = %d' % (F_(r), N)], ['M1', 'x = %d^(%s)' % (N, F_(1 / Fr(r)))], ['A1', 'x = %d' % x2]])]
        out.append(item(SL, 1610, q_, parts=parts, source='Spec 6.3 (log_a x as the inverse of a^x; layout of 2022 P2 Q2)', tpl='mks_lg_index',
                        expl='(a) %s = %d^(%s) = %s, so x = %s. (b) x^(%s) = %d, so x = %d^(%s) = %d.' % (lin(a, c), b, F_(n), F_(rhs), F_(x1), F_(r), N, N, F_(1 / Fr(r)), x2)))
    return out


# ---------------------------------------------------------------- y = ln(ax + b) + c
def f_lngraph():
    out = []
    for a, b, c, g in [(2, 1, 3, 1), (1, 4, -2, Fr(1, 2)), (3, -6, 1, 1), (1, -2, 2, Fr(1, 3)), (2, 4, -1, Fr(1, 2)), (4, 1, 0, 2),
                       (1, 3, -1, Fr(1, 4)), (2, -1, 4, 2), (3, 2, -2, 1), (1, 5, 1, Fr(1, 2))]:
        asym = Fr(-b, a)
        # x-intercept: ln(ax + b) = -c -> x = (e^(-c) - b)/a
        xi = (math.exp(-c) - b) / a
        assert abs(math.log(a * xi + b) + c) < 1e-12
        ec = ('e^(%d)' % (-c) if c > 0 else 'e^%d' % (-c)) if c not in (0, -1) else ('1' if c == 0 else 'e')
        xit = ('(%s %s %d)/%d' % (ec, '-' if b > 0 else '+', abs(b), a) if a != 1 else '%s %s %d' % (ec, '-' if b > 0 else '+', abs(b))) if b != 0 else ('%s/%d' % (ec, a) if a != 1 else ec)
        if c == 0: xit = F_(Fr(1 - b, a))
        # y-intercept exists if b > 0
        yi = ('ln %d' % b if b != 1 else '0') + ('' if c == 0 else (' + %d' % c if c > 0 else ' - %d' % -c)) if b > 0 else None
        if b == 1: yi = str(c)
        # gradient a/(ax + b) = g -> x = (a/g - b)/a
        xg = (Fr(a) / g - b) / a
        if a * xg + b <= 0: continue
        yg_arg = a * xg + b
        assert abs(a / (a * float(xg) + b) - float(g)) < 1e-12
        ygt = ('ln %s' % F_(yg_arg) if yg_arg != 1 else '0') + ('' if c == 0 else (' + %d' % c if c > 0 else ' - %d' % -c))
        if yg_arg == 1: ygt = str(c)
        if yg_arg.denominator != 1: ygt = ygt.replace('ln %s' % F_(yg_arg), 'ln(%s)' % F_(yg_arg))
        eq = 'y = ln(%s)%s' % (lin(a, b), '' if c == 0 else (' + %d' % c if c > 0 else ' - %d' % -c))
        q_ = 'The curve C has equation %s, x > %s' % (eq, F_(asym))
        parts = [('Write down the equation of the asymptote to C.', [['B1', 'x = %s' % F_(asym)]]),
                 ('Find the exact x-coordinate of the point where C crosses the x-axis.', [['M1', 'ln(%s) = %d, so %s = %s' % (lin(a, b), -c, lin(a, b), ec)], ['A1', 'x = %s' % xit]]),
                 ('Find the exact coordinates of the point on C where the gradient is %s' % F_(g), [['M1', 'dy/dx = %d/(%s)' % (a, lin(a, b))], ['M1', 'sets equal to %s and solves' % F_(g)], ['A1', '(%s, %s)' % (F_(xg), ygt)]])]
        if yi is not None:
            parts.insert(1, ('Find the exact y-coordinate of the point where C crosses the y-axis.', [['B1', yi]]))
        out.append(item(NL, 1620, q_, parts=parts, source='Spec 6.3 (the function ln x and its graph; layout of 2022 P2 Q2)', tpl='mks_lg_graph',
                        expl='ln is defined only for %s > 0, so the asymptote is x = %s. y = 0 gives %s = %s, x = %s ≈ %.4f. dy/dx = %d/(%s) = %s at x = %s, where y = %s.' % (
                            lin(a, b), F_(asym), lin(a, b), ec, xit, xi, a, lin(a, b), F_(g), F_(xg), ygt)))
    return out


# ---------------------------------------------------------------- inverses of e^(ax) + b and ln(ax + b)
def f_inverse():
    out = []
    for a, b in [(2, 3), (1, -4), (3, 1), (Fr(1, 2), 5), (4, -2), (1, 6), (2, -1), (3, 7)]:
        at = '%s' % ('' if a == 1 else (F_(a) if Fr(a).denominator == 1 else '(1/2)'))
        f = 'e^(%sx) %s %d' % ('' if a == 1 else ('x/2' if a == Fr(1, 2) else str(a)), '+' if b > 0 else '-', abs(b))
        f = f.replace('e^(x/2x)', 'e^(x/2)').replace('e^(x)', 'e^x')
        inv = ('(1/%d)ln(x %s %d)' % (a, '-' if b > 0 else '+', abs(b))) if a not in (1, Fr(1, 2)) else ('ln(x %s %d)' % ('-' if b > 0 else '+', abs(b)) if a == 1 else '2ln(x %s %d)' % ('-' if b > 0 else '+', abs(b)))
        for xv in (b + 0.5, b + 3.0):
            y = math.log(xv - b) / float(a)
            assert abs(math.exp(float(a) * y) + b - xv) < 1e-9
        q_ = 'The function f is defined by\nf(x) = %s, x ∈ ℝ' % f
        parts = [('State the range of f.', [['B1', 'f(x) > %d' % b]]),
                 ('Find f^(-1)(x), stating its domain.', [['M1', 'y = %s, makes x the subject using ln' % f], ['A1', 'f^(-1)(x) = %s' % inv], ['B1', 'x > %d' % b]]),
                 ('Solve f(x) = %d, giving your answer as an exact value.' % (b + 4), [['M1', 'x = f^(-1)(%d)' % (b + 4)], ['A1', 'x = %s' % inv.replace('ln(x %s %d)' % ('-' if b > 0 else '+', abs(b)), 'ln 4')]])]
        assert abs(math.exp(float(a) * (math.log(4) / float(a))) + b - (b + 4)) < 1e-9
        out.append(item(NL, 1620, q_, parts=parts, source='Spec 6.3 (ln x as the inverse function of e^x; layout of 2022 P2 Q2)', tpl='mks_lg_inverse',
                        expl='e^(...) > 0, so f(x) > %d. Swapping: x - %d = e^(%sy) gives f^(-1)(x) = %s for x > %d. f(x) = %d means e^(...) = 4.' % (b, b, at, inv, b, b + 4)))
    for a, b in [(2, 1), (1, 3), (3, -2), (4, 5), (1, -1), (2, 7)]:
        g = 'ln(%s)' % lin(a, b)
        inv = '(e^x %s %d)/%d' % ('-' if b > 0 else '+', abs(b), a) if a != 1 else 'e^x %s %d' % ('-' if b > 0 else '+', abs(b))
        for xv in (0.3, 1.7):
            assert abs(math.log(a * ((math.exp(xv) - b) / a) + b) - xv) < 1e-9
        q_ = 'The function g is defined by\ng(x) = %s, x > %s' % (g, F_(Fr(-b, a)))
        parts = [('Find g^(-1)(x).', [['M1', 'e^y = %s' % lin(a, b)], ['A1', 'g^(-1)(x) = %s' % inv]]),
                 ('State the domain and range of g^(-1).', [['B1', 'domain x ∈ ℝ'], ['B1', 'range g^(-1)(x) > %s' % F_(Fr(-b, a))]])]
        out.append(item(NL, 1620, q_, parts=parts, source='Spec 6.3 (ln x as the inverse function of e^x; layout of 2022 P2 Q2)', tpl='mks_lg_inverse',
                        expl='y = %s gives e^y = %s, so g^(-1)(x) = %s. The domain of g^(-1) is the range of g (all reals) and its range is the domain of g: g^(-1)(x) > %s.' % (
                            g, lin(a, b), inv, F_(Fr(-b, a)))))
    return out


FAMILIES = [f_eval, f_index, f_lngraph, f_inverse]
TPL_RATE = {'mks_lg_eval': 1600, 'mks_lg_combo': 1600, 'mks_lg_index': 1610, 'mks_lg_graph': 1620, 'mks_lg_inverse': 1620}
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
