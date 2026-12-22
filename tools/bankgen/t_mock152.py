"""Maths mock bank: 1.5.2 Trig graphs and exact values (22 Dec 2026).
The two real 1.5.2 questions (2021 Nov P2 Q9, 2025 P2 Q13) are twinned in 1.4.4 and 1.5.6, so this topic is spec 5.3
fill (docs/maths-spec-coverage.md): "understand and use the sine, cosine and tangent functions; their graphs,
symmetries and periodicity", graphs such as y = sin x, y = cos(x + 30°), y = tan 2x, and exact values of sin and cos
for 0, π/6, π/4, π/3, π/2, π and multiples thereof (tan for 0, π/6, π/4, π/3, π). Layouts follow the short graph
and exact-value parts of the real papers (2025 P2 Q13, 2019 P1 Q6):
- y = a sin(x + b°) or a cos(x - b°): turning points, the y-intercept as an exact value, the number of solutions;
- y = tan(nx + c°): period, asymptotes and x-intercepts in a range;
- the exact value of an expression in special angles (radians and degrees), without a calculator;
- symmetries: sin(180° - x), cos(360° - x), tan(180° + x)... in terms of p;
- the constants a, b, c in y = a cos(bx) + c or a sin(bx) + c from turning points;
- the single transformation from y = sin x or cos x, and the equation after a transformation.
Every answer is checked exactly with sympy or numerically on a fine grid."""
import math
import re
from fractions import Fraction as Fr
from sympy import sin, cos, tan, pi, sqrt, nsimplify, radsimp, simplify, Rational as R_, symbols, expand
from core import Q, text_key

T = '1.5.2 Trig graphs and exact values'
TG, EV = 'Trig graphs', 'Exact values'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def E(e):
    e = nsimplify(radsimp(simplify(e)))
    s_ = str(e).replace('**', '^')
    s_ = re.sub(r'sqrt\((\d+)\)', r'√\1', s_)
    s_ = s_.replace('*', '')
    # -√3/2 style; bracket surd numerators over a constant
    m = re.fullmatch(r'(-?)(\d*√\d+)/(\d+)', s_)
    if m and not m.group(2).startswith('√'): s_ = '%s(%s)/%s' % m.groups()
    return s_


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def deg(x):
    x = Fr(x)
    return (str(x.numerator) if x.denominator == 1 else '%.1f' % float(x)) + '°'


def sols_deg(fn, k, lo, hi):
    """solutions of fn(x) = k on [lo, hi] (degrees), numerically with a fine scan + bisection, merged"""
    f = lambda x: fn(math.radians(x)) - k
    out = []
    N = 36000
    xs = [lo + (hi - lo) * i / N for i in range(N + 1)]
    for i in range(N):
        a, b = xs[i], xs[i + 1]
        fa, fb = f(a), f(b)
        if abs(fa) < 1e-12: out.append(a)
        elif fa * fb < 0:
            for _ in range(60):
                m = (a + b) / 2
                if f(a) * f(m) <= 0: b = m
                else: a = m
            out.append((a + b) / 2)
    if abs(f(hi)) < 1e-12: out.append(hi)
    merged = []
    for x in sorted(out):
        if not merged or x - merged[-1] > 1e-6: merged.append(x)
    return merged


# ---------------------------------------------------------------- y = a sin(x + b) / a cos(x - b)
def f_shift():
    out = []
    for idx, (a, fn, b) in enumerate([(2, 'sin', 30), (3, 'cos', 60), (4, 'sin', 45), (5, 'cos', 30), (2, 'sin', 60), (6, 'cos', 45),
                     (3, 'sin', 120), (4, 'cos', 150), (2, 'sin', 150), (5, 'cos', 120), (6, 'sin', 135), (3, 'cos', 135)]):
        if fn == 'sin':
            eq = 'y = %s sin(x + %d°)' % ('' if a == 1 else a, b)
            xmax, xmin = (90 - b) % 360, (270 - b) % 360
            yint = a * sin(pi * b / 180)
            pyf = lambda x, a=a, b=b: a * math.sin(x + math.radians(b))
        else:
            eq = 'y = %s cos(x - %d°)' % ('' if a == 1 else a, b)
            xmax, xmin = b % 360, (b + 180) % 360
            yint = a * cos(pi * b / 180)
            pyf = lambda x, a=a, b=b: a * math.cos(x - math.radians(b))
        # check turning points numerically
        assert abs(pyf(math.radians(xmax)) - a) < 1e-9 and abs(pyf(math.radians(xmin)) + a) < 1e-9
        assert abs(float(yint) - pyf(0)) < 1e-9
        kk = yint if idx % 2 == 0 else -yint
        k = float(kk)
        n = len(sols_deg(pyf, k, 0, 360))
        if idx % 2: assert n == 2
        q_ = 'The curve C has equation %s, 0 ≤ x ≤ 360°' % eq.replace('y = ', 'y = ').replace('  ', ' ')
        parts = [('Write down the coordinates of the maximum point and the minimum point of C.', [['B1', '(%d°, %d)' % (xmax, a)], ['B1', '(%d°, %d)' % (xmin, -a)]]),
                 ('Find the exact y-coordinate of the point where C meets the y-axis.', [['M1', 'substitutes x = 0'], ['A1', E(yint)]]),
                 ('Hence state the number of solutions of the equation %s = %s in the interval 0 ≤ x ≤ 360°' % (eq[4:], E(kk)),
                  [['B1', '%d' % n]])]
        out.append(item(TG, 1610 if n == 2 else 1700, q_, parts=parts, source='Spec 5.3 (graphs such as y = cos(x + 30°); layout of 2025 P2 Q13)',
                        tpl='mks_tg_shift' if n == 2 else 'mks_tg_shift3',
                        expl='The maximum %d is where the bracket is %s, x = %d°; the minimum -%d at x = %d°. At x = 0, y = %s. The line y = %s meets the curve %d times on 0 ≤ x ≤ 360°%s.' % (
                            a, '90°' if fn == 'sin' else '0°', xmax, a, xmin, E(yint), E(kk), n, ', including both ends x = 0 and x = 360°' if n == 3 else '')))
    return out


# ---------------------------------------------------------------- tan graphs
def f_tan():
    out = []
    for n, c, hi in [(2, 0, 180), (1, 60, 360), (3, 0, 180), (1, -45, 360), (2, 30, 180), (1, 30, 360), (3, 45, 180), (2, -60, 360),
                     (4, 0, 180), (1, -30, 360), (2, 90, 180), (3, -30, 180)]:
        # asymptotes: n x + c = 90 + 180 m ; zeros: n x + c = 180 m
        asym = [Fr(90 + 180 * m - c, n) for m in range(-3, 10) if 0 <= Fr(90 + 180 * m - c, n) <= hi]
        zeros = [Fr(180 * m - c, n) for m in range(-3, 10) if 0 <= Fr(180 * m - c, n) <= hi]
        # numeric check
        for z in zeros: assert abs(math.tan(math.radians(n * float(z) + c))) < 1e-9
        for z in asym: assert abs(math.cos(math.radians(n * float(z) + c))) < 1e-9
        arg = ('%dx' % n if n > 1 else 'x') + ('' if c == 0 else (' + %d°' % c if c > 0 else ' - %d°' % -c))
        eq = 'y = tan(%s)' % arg if c != 0 or n > 1 else 'y = tan x'
        period = Fr(180, n)
        q_ = 'The curve C has equation %s, 0 ≤ x ≤ %d°' % (eq, hi)
        parts = [('State the period of %s' % eq[4:], [['B1', '%s' % deg(period)]]),
                 ('Write down the equations of the asymptotes of C.', [['B1', 'one correct asymptote'], ['B1', ', '.join('x = %s' % deg(a) for a in asym)]]),
                 ('Find the coordinates of the points where C meets the x-axis.', [['M1', '%s = 0, 180°, ...' % arg], ['A1', ', '.join('(%s, 0)' % deg(z) for z in zeros)]])]
        out.append(item(TG, 1600, q_, parts=parts, source='Spec 5.3 (graphs such as y = tan 2x, periodicity; layout of 2025 P2 Q13)', tpl='mks_tg_tan',
                        expl='tan has period 180°, so tan(%s) has period %s. Asymptotes where %s = 90° + 180°n: %s. Zeros where %s = 180°n: %s.' % (
                            arg, deg(period), arg, ', '.join(deg(a) for a in asym), arg, ', '.join(deg(z) for z in zeros))))
    return out


# ---------------------------------------------------------------- exact values
RAD = {1: 'π/6', 2: 'π/3', 3: 'π/2', 4: '2π/3', 5: '5π/6', 6: 'π', 7: '7π/6', 8: '4π/3', 9: '3π/2', 10: '5π/3', 11: '11π/6'}
Q4 = {1: 'π/4', 3: '3π/4', 5: '5π/4', 7: '7π/4'}


def f_exact():
    out = []
    combos = [
        ('2 sin(%s) cos(%s)' % (RAD[4], RAD[7]), 2 * sin(4 * pi / 6) * cos(7 * pi / 6)),
        ('sin(%s) + cos(%s)' % (Q4[3], Q4[5]), sin(3 * pi / 4) + cos(5 * pi / 4)),
        ('tan(%s) - 2 cos(%s)' % (RAD[8], RAD[5]), tan(8 * pi / 6) - 2 * cos(5 * pi / 6)),
        ('4 sin(%s) cos(%s)' % (RAD[10], RAD[1]), 4 * sin(10 * pi / 6) * cos(pi / 6)),
        ('(cos(%s))^2 + sin(%s)' % (RAD[5], RAD[11]), cos(5 * pi / 6) ** 2 + sin(11 * pi / 6)),
        ('tan(%s) + tan(%s)' % (Q4[3], RAD[2]), tan(3 * pi / 4) + tan(pi / 3)),
        ('6 cos(%s) - 2 sin(%s)' % (RAD[4], Q4[7]), 6 * cos(4 * pi / 6) - 2 * sin(7 * pi / 4)),
        ('(sin(%s))/(cos(%s))' % (RAD[2], Q4[3]), sin(pi / 3) / cos(3 * pi / 4)),
        ('3 tan(%s) sin(%s)' % (RAD[7], RAD[8]), 3 * tan(7 * pi / 6) * sin(8 * pi / 6)),
        ('2 sin(%s) - cos(%s)' % (RAD[9], RAD[6]), 2 * sin(9 * pi / 6) - cos(pi)),
        ('sin 240° cos 315°', sin(240 * pi / 180) * cos(315 * pi / 180)),
        ('cos 150° + sin 300°', cos(150 * pi / 180) + sin(300 * pi / 180)),
        ('tan 225° - 2 sin 210°', tan(225 * pi / 180) - 2 * sin(210 * pi / 180)),
        ('4 cos 330° tan 120°', 4 * cos(330 * pi / 180) * tan(120 * pi / 180)),
        ('(sin 135°)^2 + cos 240°', sin(135 * pi / 180) ** 2 + cos(240 * pi / 180)),
        ('8 sin 120° cos 225°', 8 * sin(120 * pi / 180) * cos(225 * pi / 180)),
        ('(tan 300°)/(cos 210°)', tan(300 * pi / 180) / cos(210 * pi / 180)),
        ('2 cos 135° - √2 sin 315°', 2 * cos(135 * pi / 180) - sqrt(2) * sin(315 * pi / 180)),
    ]
    for txt, val in combos:
        v = simplify(val)
        # numeric re-check from the printed text
        expr = txt.replace('π', 'pi').replace('^', '**').replace('√2', 'sqrt(2)')
        expr = re.sub(r'(\d)pi', r'\1*pi', expr)
        expr = re.sub(r'(sin|cos|tan) (\d+)°', r'\1(\2*pi/180)', expr)
        expr = re.sub(r'(\d) (sin|cos|tan|sqrt)', r'\1*\2', expr)
        expr = re.sub(r'\) (sin|cos|tan)', r')*\1', expr)
        num = eval(expr, {'sin': math.sin, 'cos': math.cos, 'tan': math.tan, 'pi': math.pi, 'sqrt': math.sqrt})
        assert abs(num - float(v)) < 1e-9, (txt, num, float(v))
        q_ = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\nFind the exact value of %s' % txt
        scheme = [['M1', 'at least two correct exact values'], ['M1', 'combines their exact values correctly'], ['A1', E(v)]]
        out.append(item(EV, 1600, q_, scheme=scheme, source='Spec 5.3 (exact values of sin, cos and tan for multiples of π/6 and π/4; layout of 2019 P1 Q6)', tpl='mks_ev_exact',
                        expl='Use the related acute angle and the sign from the quadrant for each term, then combine: %s = %s.' % (txt, E(v))))
    return out


# ---------------------------------------------------------------- symmetries in terms of p
def f_sym():
    out = []
    x = 0.0
    sets = [
        ('sin x° = p', 'sin', [('sin(180° - x°)', 'p', lambda t: math.sin(math.pi - t)), ('sin(360° - x°)', '-p', lambda t: math.sin(2 * math.pi - t)),
                               ('cos(90° - x°)', 'p', lambda t: math.cos(math.pi / 2 - t)), ('cos x°', '√(1 - p^2)', lambda t: math.cos(t))]),
        ('cos x° = p', 'cos', [('cos(180° - x°)', '-p', lambda t: math.cos(math.pi - t)), ('cos(360° - x°)', 'p', lambda t: math.cos(2 * math.pi - t)),
                               ('sin(90° + x°)', 'p', lambda t: math.sin(math.pi / 2 + t)), ('sin x°', '√(1 - p^2)', lambda t: math.sin(t))]),
        ('tan x° = p', 'tan', [('tan(180° + x°)', 'p', lambda t: math.tan(math.pi + t)), ('tan(180° - x°)', '-p', lambda t: math.tan(math.pi - t)),
                               ('tan(360° - x°)', '-p', lambda t: math.tan(2 * math.pi - t)), ('tan(90° - x°)', '1/p', lambda t: math.tan(math.pi / 2 - t))]),
        ('sin x° = p', 'sin', [('sin(180° + x°)', '-p', lambda t: math.sin(math.pi + t)), ('cos(90° + x°)', '-p', lambda t: math.cos(math.pi / 2 + t)),
                               ('sin(x° - 360°)', 'p', lambda t: math.sin(t - 2 * math.pi)), ('tan x°', 'p/√(1 - p^2)', lambda t: math.tan(t))]),
        ('cos x° = p', 'cos', [('cos(180° + x°)', '-p', lambda t: math.cos(math.pi + t)), ('cos(-x°)', 'p', lambda t: math.cos(-t)),
                               ('sin(90° - x°)', 'p', lambda t: math.sin(math.pi / 2 - t)), ('tan x°', '√(1 - p^2)/p', lambda t: math.tan(t))]),
        ('sin θ = p', 'sin', [('sin(π - θ)', 'p', lambda t: math.sin(math.pi - t)), ('sin(θ + 2π)', 'p', lambda t: math.sin(t + 2 * math.pi)),
                              ('sin(-θ)', '-p', lambda t: math.sin(-t)), ('cos(π/2 - θ)', 'p', lambda t: math.cos(math.pi / 2 - t))]),
        ('cos θ = p', 'cos', [('cos(π + θ)', '-p', lambda t: math.cos(math.pi + t)), ('cos(2π - θ)', 'p', lambda t: math.cos(2 * math.pi - t)),
                              ('sin(θ - π/2)', '-p', lambda t: math.sin(t - math.pi / 2)), ('sin θ', '√(1 - p^2)', lambda t: math.sin(t))]),
        ('tan θ = p', 'tan', [('tan(π + θ)', 'p', lambda t: math.tan(math.pi + t)), ('tan(-θ)', '-p', lambda t: math.tan(-t)),
                              ('tan(π - θ)', '-p', lambda t: math.tan(math.pi - t)), ('tan(π/2 - θ)', '1/p', lambda t: math.tan(math.pi / 2 - t))]),
    ]
    import itertools
    for given, fn, items in sets:
        for t in (0.3, 0.7, 1.2):
            p = {'sin': math.sin, 'cos': math.cos, 'tan': math.tan}[fn](t)
            for txt, ans, f in items:
                val = eval(ans.replace('√', 'math.sqrt').replace('^', '**'), {'p': p, 'math': math})
                assert abs(f(t) - val) < 1e-9, (given, txt)
        rng = '0 < x < 90' if 'x' in given else '0 < θ < π/2'
        for pick in [(0, 1, 2), (1, 2, 3)]:
            its = [items[i] for i in pick]
            q_ = 'Given that %s, where %s' % (given, rng)
            parts = [('Find, in terms of p, the value of %s' % txt_, [['B1', ans_]]) for txt_, ans_, _ in its]
            out.append(item(EV, 1610, q_, parts=parts, source='Spec 5.3 (symmetries and periodicity of sin, cos and tan; layout of 2019 P1 Q6)', tpl='mks_ev_sym',
                            expl='Use the graph symmetries (or the CAST diagram): ' + '; '.join('%s = %s' % (txt_, ans_) for txt_, ans_, _ in its) + '.'))
    return out


# ---------------------------------------------------------------- constants from turning points
def f_consts():
    out = []
    # y = a cos(bx) + c (degrees): max (0, M), next min (m, N)
    for M, N, m in [(7, -1, 60), (5, 1, 90), (10, 2, 45), (4, -6, 30), (9, 3, 120), (3, -5, 36), (8, -2, 20), (6, 0, 72)]:
        a, c, b = Fr(M - N, 2), Fr(M + N, 2), Fr(180, m)
        # first x > 0 with y = c: bx = 90
        x1 = Fr(90, 1) / b
        f = lambda x: float(a) * math.cos(math.radians(float(b) * x)) + float(c)
        assert abs(f(0) - M) < 1e-9 and abs(f(m) - N) < 1e-9 and abs(f(float(x1)) - float(c)) < 1e-9
        q_ = 'The curve C has equation y = a cos(bx) + c, where a, b and c are positive constants and x is measured in degrees.\nThe curve C has a maximum point at (0, %d) and the next turning point for x > 0 is a minimum point at (%d, %d).' % (M, m, N)
        parts = [('Find the values of a, b and c.', [['M1', 'a = (%d - %d)/2 or c = (%d + %d)/2' % (M, N, M, N)], ['A1', 'a = %s, c = %s' % (F_(a), F_(c))], ['M1', 'half period %d°, so b × %d = 180'], ['A1', 'b = %s' % F_(b)]]),
                 ('Find the smallest positive value of x for which y = %s' % F_(c), [['M1', 'cos(bx) = 0, bx = 90°'], ['A1', 'x = %s' % F_(x1)]])]
        parts[0][1][2][1] = 'half period %d°, so %d b = 180' % (m, m)
        out.append(item(TG, 1650, q_, parts=parts, source='Spec 5.3 (periodicity and transformations of cos; layout of 2025 P2 Q13)', tpl='mks_tg_consts',
                        expl='a is half the drop from max to min: (%d - (%d))/2 = %s; c is the midline (%d + (%d))/2 = %s. Max to next min is half a period, so the period is %d° and b = 360/%d = %s. y = c where bx = 90°, x = %s.' % (
                            M, N, F_(a), M, N, F_(c), 2 * m, 2 * m, F_(b), F_(x1))))
    return out


# ---------------------------------------------------------------- transformations
def f_transform():
    out = []
    cases = [
        ('sin x', 'sin(x - 40°)', 'a translation by the vector (40, 0)', lambda x: math.sin(x - math.radians(40)), lambda x: math.sin(x), ('tr', 40)),
        ('cos x', 'cos(x + 25°)', 'a translation by the vector (-25, 0)', lambda x: math.cos(x + math.radians(25)), lambda x: math.cos(x), ('tr', -25)),
        ('sin x', 'sin 3x', 'a stretch parallel to the x-axis, scale factor 1/3', lambda x: math.sin(3 * x), lambda x: math.sin(x), ('sx', 3)),
        ('cos x', 'cos(x/2)', 'a stretch parallel to the x-axis, scale factor 2', lambda x: math.cos(x / 2), lambda x: math.cos(x), ('sx', 0.5)),
        ('sin x', '4 sin x', 'a stretch parallel to the y-axis, scale factor 4', lambda x: 4 * math.sin(x), lambda x: math.sin(x), ('sy', 4)),
        ('cos x', 'cos x + 3', 'a translation by the vector (0, 3)', lambda x: math.cos(x) + 3, lambda x: math.cos(x), ('ty', 3)),
        ('sin x', '-sin x', 'a reflection in the x-axis', lambda x: -math.sin(x), lambda x: math.sin(x), ('rx', 0)),
        ('cos x', 'cos 4x', 'a stretch parallel to the x-axis, scale factor 1/4', lambda x: math.cos(4 * x), lambda x: math.cos(x), ('sx', 4)),
        ('tan x', 'tan(x + 60°)', 'a translation by the vector (-60, 0)', lambda x: math.tan(x + math.radians(60)), lambda x: math.tan(x), ('tr', -60)),
        ('sin x', 'sin x - 2', 'a translation by the vector (0, -2)', lambda x: math.sin(x) - 2, lambda x: math.sin(x), ('ty', -2)),
    ]
    follow = [('cos x', 'sin(x + 90°)'), ('sin x', 'cos(x - 90°)'), ('-sin x', 'sin(x + 180°)'), ('-cos x', 'cos(x - 180°)'), ('sin x', 'sin(x - 360°)')]
    for i, (base, new, desc, g, f, (kind, k)) in enumerate(cases):
        # check: g is f transformed
        for x in (0.2, 0.9, 1.4):
            if kind == 'tr': assert abs(g(x) - f(x - math.radians(k))) < 1e-9
            elif kind == 'sx': assert abs(g(x) - f(k * x)) < 1e-9
            elif kind == 'sy': assert abs(g(x) - k * f(x)) < 1e-9
            elif kind == 'ty': assert abs(g(x) - (f(x) + k)) < 1e-9
            elif kind == 'rx': assert abs(g(x) + f(x)) < 1e-9
        fb, fn_ = follow[i % len(follow)]
        fx = {'cos x': math.cos, 'sin x': math.sin, '-sin x': lambda x: -math.sin(x), '-cos x': lambda x: -math.cos(x)}[fb]
        gx = {'sin(x + 90°)': lambda x: math.sin(x + math.pi / 2), 'cos(x - 90°)': lambda x: math.cos(x - math.pi / 2), 'sin(x + 180°)': lambda x: math.sin(x + math.pi),
              'cos(x - 180°)': lambda x: math.cos(x - math.pi), 'sin(x - 360°)': lambda x: math.sin(x - 2 * math.pi)}[fn_]
        for x in (0.2, 0.9, 1.4, 2.5): assert abs(fx(x) - gx(x)) < 1e-9
        q_ = 'In this question x is measured in degrees.'
        parts = [('Describe fully the single transformation that maps the graph of y = %s onto the graph of y = %s' % (base, new), [['B1', desc.split(',')[0].split(' by')[0]], ['B1', desc]]),
                 ('Show that the graph of y = %s is the same as the graph of y = %s' % (fn_, fb), [['M1', 'uses a translation of the graph or a symmetry of %s' % fn_.split('(')[0]], ['A1', 'y = %s = %s' % (fn_, fb)]])]
        out.append(item(TG, 1600, q_, parts=parts, source='Spec 5.3 (graphs, symmetries and periodicity; layout of 2025 P2 Q13)', tpl='mks_tg_transform',
                        expl='y = %s is %s of y = %s. Shifting %s by the angle in the bracket lands its graph on y = %s.' % (new, desc, base, fn_.split('(')[0], fb)))
    return out


FAMILIES = [f_shift, f_tan, f_exact, f_sym, f_consts, f_transform]
TPL_RATE = {'mks_tg_shift': 1610, 'mks_tg_shift3': 1700, 'mks_tg_tan': 1600, 'mks_ev_exact': 1600, 'mks_ev_sym': 1610, 'mks_tg_consts': 1650, 'mks_tg_transform': 1600}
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
