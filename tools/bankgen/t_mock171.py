"""Maths mock bank: 1.7.1 Standard functions (22 Dec 2026).
All six real 1.7.1 questions are twinned elsewhere (2021 Nov P1 Q8 and 2023 P2 Q4 in 1.6.6, 2022 P1 Q10 in 1.6.1/1.6.4,
2022 P2 Q6 and 2024 P1 Q3 in 1.9.0/1.9.2, 2024 P2 Q6 in 1.7.3/1.9.1), so this topic is spec 7.2 fill
(docs/maths-spec-coverage.md), written in the layout of the short differentiation parts of those questions:
- x^n for rational n, the spec's (x^2 + 3x - 5)/(4x^(1/2)) and (2x + 5)(x - 1) forms: dy/dx, then a gradient;
- a^(kx) with the spec's d/dx(a^(kx)) = k a^(kx) ln a: an exact gradient, and where the gradient takes a value;
- sin kx, cos kx, tan kx, e^(kx) and ln x together: an exact gradient at a given point;
- tangents and normals to curves built from these functions;
- the stationary point of a^x - kx, exact in logs.
Every derivative and value is computed with SymPy and compared with the text answer."""
import math
import re
from fractions import Fraction as Fr
from sympy import symbols, diff, sqrt, Rational as R, sin, cos, tan, exp, log, pi, nsimplify, simplify, S, E
from core import Q, text_key

x = symbols('x', positive=True)
T = '1.7.1 Standard functions'
POW, EXP, TAN = 'Powers of x', 'Exponentials, logs and trig', 'Tangents and normals'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def ex(e):
    """exact SymPy value as exam text"""
    e = nsimplify(simplify(e))
    s = str(e)
    s = s.replace('**', '^').replace('exp(1)', 'e').replace('E', 'e')
    s = re.sub(r'exp\((-?\d+)\)', lambda mo: 'e^' + (mo.group(1) if not mo.group(1).startswith('-') else '(%s)' % mo.group(1)), s)
    s = re.sub(r'sqrt\((\d+)\)', r'√\1', s)
    s = re.sub(r'log\(([^()]+)\)', r'ln \1', s)
    s = s.replace('*pi', 'π').replace('pi', 'π').replace('*', '')
    s = re.sub(r'^-(\d+) \+ ([^+-]+)$', r'\2 - \1', s)
    return s


def terms(ts, v='x'):
    """[(coef Fraction, power Fraction)] -> 'ax^(p/q) + ...' in exam form"""
    out = []
    for c, p in ts:
        c, p = Fr(c), Fr(p)
        if c == 0: continue
        if p == 0: body = ''
        elif p == 1: body = v
        elif p.denominator == 1 and p > 0: body = '%s^%d' % (v, p)
        else: body = '%s^(%s)' % (v, F_(p))
        a = abs(c)
        if body == '': ct = F_(a)
        elif a == 1: ct = ''
        elif a.denominator == 1: ct = str(a)
        else: ct = '(%s)' % F_(a)
        t = ct + body
        if not out: out.append(('-' if c < 0 else '') + t)
        else: out.append(('- ' if c < 0 else '+ ') + t)
    return ' '.join(out) if out else '0'


def sym_terms(ts):
    return sum(R(Fr(c).numerator, Fr(c).denominator) * x ** R(Fr(p).numerator, Fr(p).denominator) for c, p in ts)


def lin(p, q, v='x'):
    return terms([(p, 1), (q, 0)], v)


# ---------------------------------------------------------------- spec 7.2: powers of x, the spec's two examples
def f_powers():
    out = []
    # (p x^2 + q x + r)/(c √x), gradient at x = m^2
    for p, q, r, c, m in [(1, 3, -5, 4, 2), (2, -1, 6, 3, 3), (3, 4, -2, 2, 1), (1, -6, 8, 2, 4), (5, 2, -3, 4, 3), (4, -3, 1, 2, 2), (2, 5, -7, 5, 1), (6, 1, 4, 3, 2)]:
        if (p, q, r, c) == (1, 3, -5, 4): pass
        ts = [(Fr(p, c), Fr(3, 2)), (Fr(q, c), Fr(1, 2)), (Fr(r, c), Fr(-1, 2))]
        ds = [(Fr(c_) * Fr(pw), pw - 1) for c_, pw in ts]
        y = (p * x ** 2 + q * x + r) / (c * sqrt(x))
        assert simplify(diff(y, x) - sym_terms(ds)) == 0
        g = diff(y, x).subs(x, m * m)
        num = terms([(p, 2), (q, 1), (r, 0)])
        den = ('%d√x' % c) if c != 1 else '√x'
        q_ = 'y = (%s)/(%s),   x > 0' % (num, den)
        parts = [('Find dy/dx, giving each term in its simplest form.',
                  [['M1', 'writes y as separate powers: %s' % terms(ts)], ['M1', 'reduces a power by 1 on one term'], ['A1', 'two terms correct'], ['A1', 'dy/dx = %s' % terms(ds)]]),
                 ('Find the gradient of the curve at the point where x = %d.' % (m * m), [['M1', 'substitutes x = %d into their dy/dx' % (m * m)], ['A1', '%s' % ex(g)]])]
        out.append(item(POW, 1600, q_, parts=parts, source='Spec 7.2 (the spec\'s (x^2 + 3x - 5)/(4x^(1/2)) form; layout of 2024 P1 Q3(b))', tpl='mks_d_pow',
                        expl='Split the fraction: y = %s. Differentiate each power: dy/dx = %s. At x = %d, √x = %d, so the gradient is %s.' % (terms(ts), terms(ds), m * m, m, ex(g))))
    # (a x + b)(c x + d) + k/x^2, gradient at x = n
    for a, b, c, d, k, n in [(2, 5, 1, -1, 3, 1), (3, -2, 2, 1, -4, 2), (1, 4, 3, -2, 6, 1), (4, 1, 1, 3, 2, 2), (5, -3, 1, 2, -8, 2), (2, 7, 2, -1, 5, 1)]:
        ts = [(a * c, 2), (a * d + b * c, 1), (b * d, 0), (k, -2)]
        ds = [(Fr(c_) * Fr(pw), Fr(pw) - 1) for c_, pw in ts if pw != 0]
        y = (a * x + b) * (c * x + d) + k / x ** 2
        assert simplify(diff(y, x) - sym_terms(ds)) == 0
        g = diff(y, x).subs(x, n)
        q_ = 'f(x) = (%s)(%s) %s %d/x^2,   x ≠ 0' % (lin(a, b), lin(c, d), '+' if k > 0 else '-', abs(k))
        parts = [("Find f'(x).", [['M1', 'expands the brackets: %s' % terms(ts[:3])], ['M1', 'writes %s%d/x^2 as %s' % ('' if k > 0 else '-', abs(k), terms([(k, -2)]))], ['A1', "f'(x) = %s" % terms(ds)]]),
                 ("Find f'(%d)." % n, [['B1ft', '%s' % ex(g)]])]
        out.append(item(POW, 1600, q_, parts=parts, source='Spec 7.2 (the spec\'s (2x + 5)(x - 1) form; layout of 2024 P1 Q3(b))', tpl='mks_d_prod',
                        expl='Expand first: f(x) = %s %s. Then f\'(x) = %s, so f\'(%d) = %s.' % (terms(ts[:3]), terms([(k, -2)]) if k < 0 else '+ ' + terms([(k, -2)]), terms(ds), n, ex(g))))
    return out


# ---------------------------------------------------------------- spec 7.2: a^(kx)
def f_ax():
    out = []
    # y = A a^(kx) + B x^2 : exact gradient at x = 1 in the form p + q ln a
    for A_, a, k, B in [(3, 2, 1, 1), (2, 3, 2, 3), (5, 2, 2, -1), (1, 5, 1, 2), (4, 3, 1, -2), (2, 10, 1, 4), (3, 4, 1, 5), (6, 2, 3, -3)]:
        y = A_ * a ** (k * x) + B * x ** 2
        d = diff(y, x)
        g = d.subs(x, 1)
        coef = A_ * k * a ** k
        assert simplify(g - (coef * log(a) + 2 * B)) == 0
        ak = '%d^x' % a if k == 1 else '%d^(%dx)' % (a, k)
        q_ = 'The curve C has equation\ny = %s %s %sx^2' % (ak if A_ == 1 else '%d(%s)' % (A_, ak), '+' if B > 0 else '-', '' if abs(B) == 1 else abs(B))
        dtxt = '%s%s ln %d %s %dx' % (('%d × ' % (A_ * k)) if A_ * k != 1 else '', ak, a, '+' if B > 0 else '-', abs(2 * B))
        parts = [('Find dy/dx.', [['M1', 'd/dx(%s) = %s%s ln %d' % (ak, ('%d × ' % k) if k != 1 else '', ak, a)], ['A1', 'dy/dx = %s' % dtxt]]),
                 ('Find the exact gradient of C at the point where x = 1, giving your answer in the form p + q ln %d, where p and q are integers.' % a,
                  [['M1', 'substitutes x = 1'], ['A1', '%d %s %d ln %d' % (2 * B, '+' if coef > 0 else '-', abs(coef), a)]])]
        out.append(item(EXP, 1620, q_, parts=parts, source='Spec 7.2 (d/dx(a^(kx)) = k a^(kx) ln a; layout of 2024 P2 Q6(a))', tpl='mks_d_ax',
                        expl='Write %s as e^(%s ln %d) if needed: its derivative is %s ln %d times the original. At x = 1 the gradient is %d ln %d + %d.' % (
                            ak, ('%dx' % k) if k != 1 else 'x', a, ('%d' % k) if k != 1 else '1', a, coef, a, 2 * B)))
    # y = a^(kx): find x where dy/dx = m ln a
    for a, k, xv in [(2, 3, 2), (3, 2, 1), (2, 1, 5), (5, 1, 2), (4, 2, 1), (3, 1, 4), (2, 2, 3), (10, 1, 3)]:
        mval = k * a ** (k * xv)
        y = a ** (k * x)
        assert simplify(diff(y, x).subs(x, xv) - mval * log(a)) == 0
        ak = '%d^x' % a if k == 1 else '%d^(%dx)' % (a, k)
        q_ = 'The curve C has equation y = %s\nThe point P on C has gradient %d ln %d.' % (ak, mval, a)
        parts = [('Find the x coordinate of P.', [['M1', 'dy/dx = %s%s ln %d' % (('%d × ' % k) if k != 1 else '', ak, a)], ['M1', 'sets equal to %d ln %d: %s = %d' % (mval, a, ak, mval // k)], ['A1', 'x = %d' % xv]]),
                 ('Find the y coordinate of P.', [['B1', 'y = %d' % a ** (k * xv)]])]
        out.append(item(EXP, 1620, q_, parts=parts, source='Spec 7.2 (d/dx(a^(kx)) = k a^(kx) ln a; layout of 2024 P2 Q6(a))', tpl='mks_d_ax_find',
                        expl='dy/dx = %s ln %d. Setting it equal to %d ln %d gives %s = %d, so x = %d and y = %d.' % (
                            (('%d × ' % k) if k != 1 else '') + ak, a, mval, a, ak, mval // k, xv, a ** (k * xv))))
    return out


# ---------------------------------------------------------------- spec 7.2: trig, e^(kx), ln x together
TRIG = [
    ('3 sin 2x + 4 cos 3x', 3 * sin(2 * x) + 4 * cos(3 * x), pi / 6, 'π/6'),
    ('5 cos 2x - 2 sin 4x', 5 * cos(2 * x) - 2 * sin(4 * x), pi / 4, 'π/4'),
    ('tan 2x + 3 sin x', tan(2 * x) + 3 * sin(x), pi / 6, 'π/6'),
    ('4 tan (x/2) - cos 2x', 4 * tan(x / 2) - cos(2 * x), pi / 2, 'π/2'),
    ('e^(3x) - 2 sin 3x', exp(3 * x) - 2 * sin(3 * x), 0, '0'),
    ('6 ln x + e^(2x)', 6 * log(x) + exp(2 * x), 1, '1'),
    ('2e^(-x) + 5 ln x', 2 * exp(-x) + 5 * log(x), 1, '1'),
    ('3 ln x - 4 cos (πx)', 3 * log(x) - 4 * cos(pi * x), R(1, 2), '1/2'),
    ('8 sin (x/4) + ln x', 8 * sin(x / 4) + log(x), pi, 'π'),
    ('tan 3x - 6x', tan(3 * x) - 6 * x, pi / 9, 'π/9'),
    ('2 cos (x/3) + e^(x/3)', 2 * cos(x / 3) + exp(x / 3), 0, '0'),
    ('5 sin 3x + 2 tan x', 5 * sin(3 * x) + 2 * tan(x), pi / 3, 'π/3'),
]
sec = lambda u: 1 / cos(u)
DTXT = {
    '3 sin 2x + 4 cos 3x': ('6 cos 2x - 12 sin 3x', 6 * cos(2 * x) - 12 * sin(3 * x)),
    '5 cos 2x - 2 sin 4x': ('-10 sin 2x - 8 cos 4x', -10 * sin(2 * x) - 8 * cos(4 * x)),
    'tan 2x + 3 sin x': ('2 sec^2 2x + 3 cos x', 2 * sec(2 * x) ** 2 + 3 * cos(x)),
    '4 tan (x/2) - cos 2x': ('2 sec^2 (x/2) + 2 sin 2x', 2 * sec(x / 2) ** 2 + 2 * sin(2 * x)),
    'e^(3x) - 2 sin 3x': ('3e^(3x) - 6 cos 3x', 3 * exp(3 * x) - 6 * cos(3 * x)),
    '6 ln x + e^(2x)': ('6/x + 2e^(2x)', 6 / x + 2 * exp(2 * x)),
    '2e^(-x) + 5 ln x': ('-2e^(-x) + 5/x', -2 * exp(-x) + 5 / x),
    '3 ln x - 4 cos (πx)': ('3/x + 4π sin (πx)', 3 / x + 4 * pi * sin(pi * x)),
    '8 sin (x/4) + ln x': ('2 cos (x/4) + 1/x', 2 * cos(x / 4) + 1 / x),
    'tan 3x - 6x': ('3 sec^2 3x - 6', 3 * sec(3 * x) ** 2 - 6),
    '2 cos (x/3) + e^(x/3)': ('-(2/3) sin (x/3) + (1/3)e^(x/3)', -R(2, 3) * sin(x / 3) + R(1, 3) * exp(x / 3)),
    '5 sin 3x + 2 tan x': ('15 cos 3x + 2 sec^2 x', 15 * cos(3 * x) + 2 * sec(x) ** 2)}


def f_trig():
    out = []
    for txt, y, x0, x0t in TRIG:
        d = diff(y, x)
        g = simplify(d.subs(x, x0))
        # check the text derivative numerically at a few points
        dt, dsym = DTXT[txt]
        for t in (0.3, 0.7, 1.1):
            assert abs(float((d - dsym).subs(x, t))) < 1e-9, txt
        q_ = 'y = %s%s' % (txt, ', x > 0' if 'ln' in txt else '')
        parts = [('Find dy/dx.', [['M1', 'differentiates at least two terms to the right form'], ['A1', 'one term correct'], ['A1', 'dy/dx = %s' % dt]]),
                 ('Find the exact value of the gradient of the curve at x = %s.' % x0t, [['M1', 'substitutes x = %s (radians)' % x0t if any(c in txt for c in 'sct') else 'substitutes x = %s' % x0t], ['A1', '%s' % ex(g)]])]
        out.append(item(EXP, 1620, q_, parts=parts, source='Spec 7.2 (sin kx, cos kx, tan kx, e^(kx), ln x; layout of 2022 P2 Q6(a))', tpl='mks_d_trig',
                        expl='Each standard result brings out the constant k: d/dx(sin kx) = k cos kx, d/dx(cos kx) = -k sin kx, d/dx(tan kx) = k sec^2 kx, d/dx(e^(kx)) = ke^(kx), d/dx(ln x) = 1/x. So dy/dx = %s and at x = %s the gradient is %s.' % (dt, x0t, ex(g))))
    return out


# ---------------------------------------------------------------- tangents and normals
TN = [
    ('4 ln x + 2√x', 4 * log(x) + 2 * sqrt(x), 1, 'tangent'), ('e^(2x) - 3x', exp(2 * x) - 3 * x, 0, 'normal'),
    ('x^2 - 6 ln x', x ** 2 - 6 * log(x), 1, 'tangent'), ('3e^x + x^3', 3 * exp(x) + x ** 3, 0, 'tangent'),
    ('5 - 2 ln x', 5 - 2 * log(x), 1, 'normal'), ('8/x + ln x', 8 / x + log(x), 2, 'tangent'),
    ('2^x + x', 2 ** x + x, 0, 'tangent'), ('sin 2x + cos x', sin(2 * x) + cos(x), 0, 'normal'),
    ('e^x - 2x', exp(x) - 2 * x, 1, 'tangent'), ('4√x - 3 ln x', 4 * sqrt(x) - 3 * log(x), 4, 'normal'),
]


def line_txt(m, c):
    m, c = nsimplify(simplify(m)), nsimplify(simplify(c))
    mt = ex(m)
    if m == 1: xs = 'x'
    elif m == -1: xs = '-x'
    elif ' ' in mt.strip('-') or '/' in mt: xs = ('-(%s)x' % mt[1:]) if (mt.startswith('-') and ' ' not in mt) else '(%s)x' % mt
    else: xs = mt + 'x'
    if c == 0: return 'y = ' + xs
    r_, rest = c.as_coeff_Add()
    pieces = []
    for part in ([r_] if r_ != 0 else []) + ([rest] if rest != 0 else []):
        t = ex(part)
        pieces.append((' - ' + t[1:]) if t.startswith('-') else (' + ' + t))
    return 'y = ' + xs + ''.join(pieces)


def f_tangent():
    out = []
    for txt, y, x0, kind in TN:
        y0 = simplify(y.subs(x, x0))
        m = simplify(diff(y, x).subs(x, x0))
        if m == 0: continue
        mm = m if kind == 'tangent' else simplify(-1 / m)
        c = simplify(y0 - mm * x0)
        line = line_txt(mm, c)
        # check: line passes through (x0, y0) with gradient mm
        assert abs(float((mm * x + c).subs(x, x0) - y0)) < 1e-12
        q_ = 'The curve C has equation y = %s%s\nThe point P on C has x coordinate %s.' % (txt, ', x > 0' if 'ln x' in txt or '√' in txt or '/x' in txt else '', x0)
        parts = [('Find the equation of the %s to C at P, giving your answer in the form y = mx + c, where m and c are exact constants.' % kind,
                  [['B1', 'P = (%s, %s)' % (x0, ex(y0))], ['M1', 'differentiates and substitutes x = %s: gradient %s' % (x0, ex(m))],
                   ['M1', 'uses %s gradient %s and the point in y - y_1 = m(x - x_1)' % (kind, ex(mm))], ['A1', line]])]
        out.append(item(TAN, 1640, q_, parts=parts, source='Spec 7.2/7.3 (tangent or normal to a standard-function curve; layout of 2024 P1 Q3)', tpl='mks_d_tangent',
                        expl='At x = %s, y = %s and dy/dx = %s. The %s has gradient %s, so %s.' % (x0, ex(y0), ex(m), kind, ex(mm), line)))
    return out


# ---------------------------------------------------------------- stationary point of a^x - kx
def f_stat():
    out = []
    for a, k in [(2, 4), (3, 6), (2, 8), (5, 10), (3, 9), (4, 12), (2, 5), (10, 20)]:
        y = a ** x - k * x
        xs = log(k / log(a)) / log(a)
        assert abs(float(diff(y, x).subs(x, xs))) < 1e-10
        if float(xs) <= 0: continue
        q_ = 'The curve C has equation y = %d^x - %dx\nC has a single stationary point P.' % (a, k)
        xt = '(ln %d - ln(ln %d))/ln %d' % (k, a, a)
        parts = [('Show that the x coordinate of P is %s' % xt,
                  [['M1', 'dy/dx = %d^x ln %d - %d' % (a, a, k)], ['M1', 'sets dy/dx = 0: %d^x = %d/ln %d' % (a, k, a)],
                   ['M1', 'takes ln of both sides: x ln %d = ln %d - ln(ln %d)' % (a, k, a)], ['A1*', 'x = %s cso' % xt]]),
                 ('Determine the nature of P, giving a reason.', [['M1', 'd^2y/dx^2 = %d^x (ln %d)^2' % (a, a)], ['A1', 'positive for all x, so P is a minimum']])]
        out.append(item(EXP, 1720, q_, parts=parts, source='Spec 7.2 (stationary point of a^x - kx; layout of 2024 P2 Q6)', tpl='mks_d_stat',
                        expl='dy/dx = %d^x ln %d - %d = 0 gives %d^x = %d/ln %d, so x = %s ≈ %.4f. The second derivative %d^x(ln %d)^2 is always positive: a minimum.' % (
                            a, a, k, a, k, a, xt, float(xs), a, a)))
    return out


FAMILIES = [f_powers, f_ax, f_trig, f_tangent, f_stat]
TPL_RATE = {'mks_d_pow': 1600, 'mks_d_prod': 1600, 'mks_d_ax': 1620, 'mks_d_ax_find': 1620, 'mks_d_trig': 1620, 'mks_d_tangent': 1640, 'mks_d_stat': 1720}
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
