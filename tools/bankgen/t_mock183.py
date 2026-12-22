"""Maths mock bank: 1.8.3 Limit of a sum (22 Dec 2026).
Twins of the two real 1.8.3 questions not twinned elsewhere: 2019 P2 Q5 (a curve y = k√x with a thin rectangle of height
y and width δx: calculate the limit of the sum between two square numbers, 3 marks) and 2025 P1 Q5 (the sum of
(k/√x) δx between two squares of one-decimal numbers: express as an integral, then show it equals an integer, no
calculator). 2022 P1 Q4 (k/x δx = ln K) is twinned in 1.6.3.
Spec 8.4 fill (docs/maths-spec-coverage.md): "recognise ∫ f(x) dx as the limit of Σ f(x) δx" with other functions
(polynomials, e^(kx), trig, 1/(px + q)), a sum whose value does not depend on a parameter, and finding an unknown limit
from the value of the sum. Every value is checked by numerical integration and by a fine Riemann sum."""
import math
from fractions import Fraction as Fr
from core import Q, text_key
import svgfig

T = '1.8.3 Limit of a sum'
SL = 'Limit of a sum'
RATE = {}
NC = 'Solutions relying on calculator technology are not acceptable.'


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    fx = lambda t: t.replace(' 1x]', ' x]')
    expl = fx(expl)
    if parts: parts = [(a, [[c, fx(d)] for c, d in b]) for a, b in parts]
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def riemann(f, a, b, n=20000):
    h = (b - a) / n
    return sum(f(a + (i + 0.5) * h) for i in range(n)) * h


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)


def g(v):
    return '%g' % v


def lim(lo, hi, body):
    return 'lim_(δx → 0) Σ_(x = %s)^(%s) %s δx' % (lo, hi, body)


# ---------------------------------------------------------------- 2019 P2 Q5: k√x between two squares, with a figure
def f_root():
    out = []
    for c, a, b in [(1, 1, 4), (2, 4, 9), (1, 9, 16), (3, 1, 9), (1, 1, 9), (2, 1, 16), (4, 4, 16), (1, 16, 25), (3, 4, 25), (2, 9, 25), (5, 1, 4), (1, 4, 16)]:
        if (c, a, b) == (1, 4, 9): continue
        ra, rb = int(math.isqrt(a)), int(math.isqrt(b))
        val = Fr(2 * c, 3) * (rb ** 3 - ra ** 3)
        assert abs(riemann(lambda x: c * math.sqrt(x), a, b) - float(val)) < 1e-6
        f = lambda x, c=c: c * math.sqrt(x)
        X1 = b * 1.15
        F = svgfig.Frame(-0.08 * X1, X1, -0.12 * f(X1), f(X1) * 1.15, W=320, H=220)
        xm = a + 0.55 * (b - a)
        w = (b - a) * 0.07
        F.shade([(xm, 0), (xm, f(xm)), (xm + w, f(xm)), (xm + w, 0)])
        F.axes(); F.curve(f, 0, X1)
        F.vline(a, 0, f(a), dashed=True); F.vline(b, 0, f(b), dashed=True)
        F.tick(a, str(a)); F.tick(b, str(b))
        F.label(xm, f(xm) * 0.45, 'y', dx=-9)
        F.label(xm + w / 2, -0.1 * f(X1) - 2, 'δx', dy=-2) if False else None
        F.label(X1 * 0.93, f(X1 * 0.93) * 1.06, 'C', dy=-4)
        body = '√x' if c == 1 else '%d√x' % c
        cf = Fr(2 * c, 3)
        cft = ('%d' % cf) if cf.denominator == 1 else '(%s)' % F_(cf)
        q_ = ('Figure 1 shows a sketch of part of the curve C with equation y = %s, x ≥ 0\n'
              'The rectangle shown in Figure 1 has height y and width δx, and lies between the lines x = %d and x = %d.\n'
              'Calculate\n%s' % (body, a, b, lim(a, b, body)))
        scheme = [['B1', 'recognises the limit as ∫_(%d)^(%d) %s dx' % (a, b, body)],
                  ['M1', 'integrates: %sx^(3/2)' % cft],
                  ['A1', '%s' % F_(val)]]
        out.append(item(SL, 1600, q_, scheme=scheme, diagram=F.svg(), source='2019 P2 Q5', tpl='mk183_root',
                        expl='As δx → 0 the rectangles fill the region, so the limit is ∫ %s dx from %d to %d = [%sx^(3/2)] = %s(%d - %d) = %s.' % (
                            body, a, b, cft, cft, rb ** 3, ra ** 3, F_(val))))
    return out


# ---------------------------------------------------------------- 2025 P1 Q5: (k/√x) δx between squares of 1 dp numbers
def f_recip_root():
    out = []
    for k, p, q in [(3, 1.1, 1.6), (2, 1.3, 1.8), (4, 1.5, 2.0), (5, 1.2, 1.4), (3, 1.4, 1.9), (6, 1.1, 1.6), (2, 1.6, 2.1), (4, 1.3, 1.7),
                    (5, 1.6, 2.0), (3, 2.1, 2.6), (2, 1.9, 2.4), (6, 1.4, 1.9)]:
        if (k, p, q) == (2, 1.2, 1.7): continue
        P2, Q2 = Fr(str(p)) ** 2, Fr(str(q)) ** 2
        val = 2 * k * (Fr(str(q)) - Fr(str(p)))
        if val.denominator != 1: continue
        assert abs(riemann(lambda x: k / math.sqrt(x), float(P2), float(Q2)) - float(val)) < 1e-6
        L_, H_ = '%.2f' % float(P2), '%.2f' % float(Q2)
        body = '(%d/√x)' % k
        q_ = 'Given that\nS = %s' % lim(L_, H_, body)
        parts = [('Express S as an integral.', [['B1', '∫_(%s)^(%s) %dx^(-1/2) dx' % (L_, H_, k)]]),
                 ('Hence show that S = n, where n is an integer to be found.\n' + NC,
                  [['M1', 'integrates to %d√x and substitutes the limits: %d(%s - %s)' % (2 * k, 2 * k, g(q), g(p))], ['A1', 'n = %d cso' % val]])]
        out.append(item(SL, 1600, q_, parts=parts, source='2025 P1 Q5', tpl='mk183_recip',
                        expl='%s = %s² and %s = %s², so the square roots are exact: %d√x from %s to %s gives %d × %s = %d.' % (
                            H_, g(q), L_, g(p), 2 * k, L_, H_, 2 * k, g(round(q - p, 4)), val)))
    return out


# ---------------------------------------------------------------- spec 8.4: other functions, exact answers
# (sum body, lo text, hi text, lo, hi, f, integral text, exact answer text, exact value)
OTHER = [
    ('(3x^2 - 2x)', '1', '3', 1, 3, lambda x: 3 * x * x - 2 * x, 'x^3 - x^2', '18', 18),
    ('(4x^3 + 1)', '0', '2', 0, 2, lambda x: 4 * x ** 3 + 1, 'x^4 + x', '18', 18),
    ('(6x^2 + 4x - 1)', '-1', '2', -1, 2, lambda x: 6 * x * x + 4 * x - 1, '2x^3 + 2x^2 - x', '21', 21),
    ('(x^2 - 4)', '2', '5', 2, 5, lambda x: x * x - 4, 'x^3/3 - 4x', '27', 27),
    ('e^(2x)', '0', 'ln 3', 0, math.log(3), lambda x: math.exp(2 * x), 'e^(2x)/2', '4', 4),
    ('e^(x/2)', '0', 'ln 9', 0, math.log(9), lambda x: math.exp(x / 2), '2e^(x/2)', '4', 4),
    ('3e^(-x)', '0', 'ln 4', 0, math.log(4), lambda x: 3 * math.exp(-x), '-3e^(-x)', '9/4', 2.25),
    ('cos x', '0', 'π/6', 0, math.pi / 6, math.cos, 'sin x', '1/2', 0.5),
    ('sin 2x', '0', 'π/4', 0, math.pi / 4, lambda x: math.sin(2 * x), '-(1/2)cos 2x', '1/2', 0.5),
    ('sec^2 x', '0', 'π/3', 0, math.pi / 3, lambda x: 1 / math.cos(x) ** 2, 'tan x', '√3', math.sqrt(3)),
    ('4 cos 2x', 'π/12', 'π/4', math.pi / 12, math.pi / 4, lambda x: 4 * math.cos(2 * x), '2 sin 2x', '1', 1),
    ('(2/(2x + 1))', '1', '4', 1, 4, lambda x: 2 / (2 * x + 1), 'ln(2x + 1)', 'ln 3', math.log(3)),
    ('(6/(3x - 1))', '1', '3', 1, 3, lambda x: 6 / (3 * x - 1), '2 ln(3x - 1)', '4 ln 2', 4 * math.log(2)),
    ('(x + 1/x)', '1', 'e', 1, math.e, lambda x: x + 1 / x, 'x^2/2 + ln x', '(e^2 + 1)/2', (math.e ** 2 + 1) / 2),
    ('(1/x^2)', '2', '6', 2, 6, lambda x: 1 / x ** 2, '-1/x', '1/3', 1 / 3),
    ('x^(3/2)', '1', '4', 1, 4, lambda x: x ** 1.5, '(2/5)x^(5/2)', '62/5', 12.4),
]


def f_other():
    out = []
    for body, lo_t, hi_t, lo, hi, f, Ft, ans, val in OTHER:
        assert abs(riemann(f, lo, hi) - val) < 1e-6, body
        q_ = 'Given that\nS = %s' % lim(lo_t, hi_t, body)
        b2 = body
        parts = [('Express S as an integral.', [['B1', '∫_(%s)^(%s) %s dx' % (lo_t, hi_t, b2)]]),
                 ('Hence find the exact value of S.\n' + NC,
                  [['M1', 'integrates: [%s]' % Ft], ['dM1', 'substitutes the limits %s and %s and subtracts' % (hi_t, lo_t)], ['A1', 'S = %s' % ans]])]
        out.append(item(SL, 1620, q_, parts=parts, source='Spec 8.4 (integration as the limit of a sum; layout of 2025 P1 Q5)', tpl='mks_lim_other',
                        expl='The limit of Σ f(x) δx as δx → 0 is ∫ f(x) dx between the same limits: [%s] from %s to %s = %s.' % (Ft, lo_t, hi_t, ans)))
    return out


# ---------------------------------------------------------------- spec 8.4: unknown limit from the value of the sum
def f_unknown():
    out = []
    # Σ_(x=1)^(a) (p x^2 + c) δx = V, a integer > 1
    for p, c, a in [(3, 2, 3), (3, 5, 2), (6, 1, 3), (3, -1, 4), (9, 2, 2), (6, 4, 2), (3, 7, 3), (12, -3, 2)]:
        V = Fr(p, 3) * (a ** 3 - 1) + c * (a - 1)
        assert abs(riemann(lambda x: p * x * x + c, 1, a) - float(V)) < 1e-6
        # real roots of p/3 t^3 + c t - (p/3 + c + V) = 0: only t = a with t > 1
        roots = [t / 100 for t in range(101, 2000) if abs(Fr(p, 3) * Fr(t, 100) ** 3 + c * Fr(t, 100) - (Fr(p, 3) + c + V)) < Fr(1, 10 ** 9)]
        assert roots == [a], roots
        sc = ('+ %d' % c) if c > 0 else ('- %d' % -c)
        body = '(%dx^2 %s)' % (p, sc)
        q_ = 'Given that\n%s = %s\nwhere a is a constant and a > 1' % (lim(1, 'a', body), F_(V))
        k3 = Fr(p, 3)
        cub = ('%sa^3 %sa' % ('' if k3 == 1 else F_(k3), sc)).replace(' 1a', ' a')
        parts = [('Show that %s = %s' % (cub, F_(V + k3 + c)),
                  [['B1', 'writes the limit as ∫_(1)^(a) (%dx^2 %s) dx' % (p, sc)], ['M1', 'integrates: [%sx^3 %sx]' % ('' if k3 == 1 else F_(k3), sc)],
                   ['A1*', 'substitutes a and 1 to reach the given equation']]),
                 ('Hence find the value of a.', [['M1', 'solves the cubic (trial, or the factor theorem)'], ['A1', 'a = %d' % a]])]
        out.append(item(SL, 1660, q_, parts=parts, source='Spec 8.4 (limit of a sum with an unknown limit; layout of 2025 P1 Q5)', tpl='mks_lim_unknown',
                        expl='The limit is ∫ from 1 to a. Setting [%sx^3 %sx] from 1 to a equal to %s gives a cubic with a = %d as its only root above 1.' % ('' if k3 == 1 else F_(k3), sc, F_(V), a)))
    # Σ_(x=a)^(ka) (m/x) δx does not depend on a
    for m, k in [(2, 3), (3, 2), (4, 3), (2, 5), (5, 2), (3, 4), (6, 2), (2, 7)]:
        val = math.log(k ** m)
        assert abs(riemann(lambda x: m / x, 1.3, 1.3 * k) - val) < 1e-6
        q_ = 'Given that a is a positive constant, show that\n%s\nis independent of a, and find its exact value in the form ln N, where N is an integer.' % lim('a', '%da' % k, '(%d/x)' % m)
        scheme = [['B1', 'writes the limit as ∫_(a)^(%da) %d/x dx' % (k, m)], ['M1', '%d ln x with the limits: %d ln %da - %d ln a' % (m, m, k, m)],
                  ['M1', 'uses a log law: %d ln(%da/a) = %d ln %d, which has no a' % (m, k, m, k)], ['A1', 'ln %d' % k ** m]]
        out.append(item(SL, 1640, q_, scheme=scheme, source='Spec 8.4 (limit of a sum, independent of a parameter; layout of 2022 P1 Q4)', tpl='mks_lim_indep',
                        expl='∫ %d/x dx from a to %da = %d ln(%da/a) = %d ln %d = ln %d: the a cancels inside the log.' % (m, k, m, k, m, k, k ** m)))
    return out


FAMILIES = [f_root, f_recip_root, f_other, f_unknown]
TPL_RATE = {'mk183_root': 1600, 'mk183_recip': 1600, 'mks_lim_other': 1620, 'mks_lim_unknown': 1660, 'mks_lim_indep': 1640}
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
