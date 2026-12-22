"""Maths mock bank: 1.5.3 Reciprocal and inverse trig (22 Dec 2026).
No real 9MA0 question is tagged 1.5.3 on its own: sec, cosec, cot and arcsin, arccos, arctan appear inside the
identity, equation and proof questions twinned in 1.5.4 to 1.5.7. So this topic is spec 5.4 fill
(docs/maths-spec-coverage.md): "understand and use the definitions of secant, cosecant and cotangent and of arcsin,
arccos and arctan; their relationships to sine, cosine and tangent; understanding of their graphs; their ranges and
domains", angles in degrees and radians. Layouts follow the short trig parts of the real papers (2019 P1 Q6):
- exact values of sec, cosec, cot at special angles, and of arcsin, arccos, arctan;
- equations sec(ax + b) = k, cosec = k, cot = k solved in an interval;
- y = a sec x + b and y = a cosec x + b: asymptotes, turning points, range, a line meeting the curve;
- arcsin, arccos and arctan: domains and ranges, an equation such as arccos(2x - 1) = π/3, and
  tan(arcsin x) or cos(arctan x) in terms of x;
- θ = arctan(p/q): exact sec θ, sin 2θ and cos 2θ.
Every answer is checked numerically (scan of the interval for equations)."""
import math
import re
from fractions import Fraction as Fr
from sympy import sin, cos, tan, pi, sqrt, nsimplify, radsimp, simplify, Rational as R_, asin, acos, atan
from core import Q, text_key

T = '1.5.3 Reciprocal and inverse trig'
RF, IF, RI = 'Reciprocal functions', 'Inverse functions', 'Reciprocal identities'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def E(e):
    e = nsimplify(radsimp(simplify(e)))
    s_ = str(e).replace('**', '^').replace('pi', 'π')
    s_ = re.sub(r'sqrt\((\d+)\)', r'√\1', s_)
    s_ = s_.replace('*', '')
    m = re.fullmatch(r'(-?)(\d+√\d+)/(\d+)', s_)
    if m: s_ = '%s(%s)/%s' % m.groups()
    m = re.fullmatch(r'(-?)(\d+)π/(\d+)', s_)
    if m: s_ = '%s%sπ/%s' % m.groups()
    return s_


def scan(f, lo, hi, N=72000):
    out = []
    h = (hi - lo) / N
    px, pv = lo, f(lo)
    for i in range(1, N + 1):
        x = lo + i * h
        v = f(x)
        if pv is not None and v is not None and abs(v) < 1e6 and abs(pv) < 1e6:
            if pv == 0: out.append(px)
            elif pv * v < 0:
                a, b = px, x
                for _ in range(60):
                    m = (a + b) / 2
                    if f(a) * f(m) <= 0: b = m
                    else: a = m
                out.append((a + b) / 2)
        px, pv = x, v
    merged = []
    for x in sorted(out):
        if not merged or x - merged[-1] > 1e-6: merged.append(x)
    return [x for x in merged if x < hi - 1e-9]


def edge(v, dp):
    f = abs(v) * 10 ** dp
    return abs(f % 1 - 0.5) < 0.03


def fmt(v, dp):
    if abs(v - round(v)) < 1e-9 and dp == 1: return '%d' % round(v)
    return '%.*f' % (dp, v)


# ---------------------------------------------------------------- exact values
def f_exact():
    out = []
    recip = [('sec(π/3)', 1 / cos(pi / 3)), ('cosec(5π/6)', 1 / sin(5 * pi / 6)), ('cot(3π/4)', cos(3 * pi / 4) / sin(3 * pi / 4)), ('sec(5π/4)', 1 / cos(5 * pi / 4)),
             ('cosec(4π/3)', 1 / sin(4 * pi / 3)), ('cot(π/6)', cos(pi / 6) / sin(pi / 6)), ('sec(7π/6)', 1 / cos(7 * pi / 6)), ('cosec(7π/4)', 1 / sin(7 * pi / 4)),
             ('cot(5π/3)', cos(5 * pi / 3) / sin(5 * pi / 3)), ('sec 300°', 1 / cos(5 * pi / 3)), ('cosec 210°', 1 / sin(7 * pi / 6)), ('cot 120°', cos(2 * pi / 3) / sin(2 * pi / 3))]
    arcs = [('arcsin(-1/2)', asin(R_(-1, 2))), ('arccos(-√3/2)', acos(-sqrt(3) / 2)), ('arctan(√3)', atan(sqrt(3))), ('arccos(1/√2)', acos(1 / sqrt(2))),
            ('arcsin(√3/2)', asin(sqrt(3) / 2)), ('arctan(-1)', atan(-1)), ('arccos(-1/2)', acos(R_(-1, 2))), ('arcsin(-1/√2)', asin(-1 / sqrt(2))),
            ('arctan(-1/√3)', atan(-1 / sqrt(3))), ('arccos(0)', acos(0)), ('arcsin(1)', asin(1)), ('arctan(1/√3)', atan(1 / sqrt(3)))]
    # numeric checks
    for t, v in recip:
        tt = t.replace('π', '*math.pi').replace('(', '(').replace('°', '*math.pi/180')
        tt = re.sub(r'(sec|cosec|cot) (\d+)', r'\1(\2', tt)
        if '°' in t: tt = tt + ')'
        fn = {'sec': lambda x: 1 / math.cos(x), 'cosec': lambda x: 1 / math.sin(x), 'cot': lambda x: 1 / math.tan(x)}
        name = t.split('(')[0].split(' ')[0]
        arg = t[len(name):].strip().strip('()').replace('°', '')
        av = eval(arg.replace('π', '*math.pi').replace('(*', '(').lstrip('*'), {'math': math}) if 'π' in arg else math.radians(float(arg))
        if arg.startswith('π'): av = eval(('1' + arg).replace('π', '*math.pi'), {'math': math})
        assert abs(fn[name](av) - float(v)) < 1e-9, t
    for t, v in arcs:
        name = t.split('(')[0]
        arg = t[len(name) + 1:-1].replace('√', 'math.sqrt(').replace('/math', '/math')
        arg = re.sub(r'math\.sqrt\((\d)', r'math.sqrt(\1)', arg)
        av = eval(arg, {'math': math})
        assert abs({'arcsin': math.asin, 'arccos': math.acos, 'arctan': math.atan}[name](av) - float(v)) < 1e-9, t
    for i in range(6):
        r1, r2 = recip[2 * i], recip[2 * i + 1]
        a1 = arcs[2 * i]
        q_ = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
        parts = [('Find the exact value of %s' % r1[0], [['M1', 'uses the reciprocal definition'], ['A1', E(r1[1])]]),
                 ('Find the exact value of %s' % r2[0], [['M1', 'uses the reciprocal definition'], ['A1', E(r2[1])]]),
                 ('Find the exact value of %s, giving your answer in radians.' % a1[0], [['B1', E(a1[1])]])]
        out.append(item(RF, 1600, q_, parts=parts, source='Spec 5.4 (definitions of sec, cosec, cot and arcsin, arccos, arctan; layout of 2019 P1 Q6)', tpl='mks_rt_exact',
                        expl='%s = %s; %s = %s; %s = %s (in the principal range).' % (r1[0], E(r1[1]), r2[0], E(r2[1]), a1[0], E(a1[1]))))
    # arcs with ranges
    for i in range(6):
        a1, a2 = arcs[2 * i + 1], arcs[(2 * i + 4) % 12]
        if a1 == a2: continue
        q_ = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
        rng = {'arcsin': '-π/2 ≤ arcsin x ≤ π/2', 'arccos': '0 ≤ arccos x ≤ π', 'arctan': '-π/2 < arctan x < π/2'}
        parts = [('Find the exact value of %s + %s' % (a1[0], a2[0]), [['B1', '%s = %s' % (a1[0], E(a1[1]))], ['B1', '%s = %s' % (a2[0], E(a2[1]))], ['A1', E(a1[1] + a2[1])]]),
                 ('State the range of the function %s x.' % a1[0].split('(')[0], [['B1', rng[a1[0].split('(')[0]]]])]
        out.append(item(IF, 1610, q_, parts=parts, source='Spec 5.4 (arcsin, arccos, arctan: ranges and domains; layout of 2019 P1 Q6)', tpl='mks_rt_arcs',
                        expl='%s = %s and %s = %s, giving %s. The principal range is %s.' % (a1[0], E(a1[1]), a2[0], E(a2[1]), E(a1[1] + a2[1]), rng[a1[0].split('(')[0]])))
    return out


# ---------------------------------------------------------------- equations in sec, cosec, cot
def f_eq():
    out = []
    rows = [('sec', 1, 0, 3, 'deg'), ('cosec', 2, 0, -4, 'deg'), ('cot', 1, -30, 2, 'deg'), ('sec', 2, 0, -Fr(5, 2), 'deg'), ('cosec', 1, 40, 3, 'deg'),
            ('cot', 2, 0, -Fr(1, 2), 'deg'), ('sec', 1, 0, Fr(5, 2), 'rad'), ('cosec', 1, 0, -Fr(7, 3), 'rad'), ('cot', 1, 0, 3, 'rad'), ('sec', 3, 0, 2, 'deg'),
            ('cosec', 1, -20, 5, 'deg'), ('cot', 1, 50, -4, 'deg')]
    for fn, a, b, k, units in rows:
        f0 = {'sec': lambda x: 1 / math.cos(x), 'cosec': lambda x: 1 / math.sin(x), 'cot': lambda x: math.cos(x) / math.sin(x)}[fn]
        base = {'sec': 'cos', 'cosec': 'sin', 'cot': 'tan'}[fn]
        kk = float(k)
        def g(x, a=a, b=b):
            ang = a * x + (math.radians(b) if units == 'deg' else b)
            s_, c_ = math.sin(ang), math.cos(ang)
            if fn == 'sec': return c_ - 1 / kk
            if fn == 'cosec': return s_ - 1 / kk
            return s_ - c_ / kk if abs(c_) > 1e-12 or True else None
        # solve via base: cos(ang) = 1/k ; sin(ang) = 1/k ; tan(ang) = 1/k (cot)
        lo, hi = 0.0, 2 * math.pi
        sols = scan(g, lo, hi)
        # double-check each with the original reciprocal function
        for x in sols:
            ang = a * x + (math.radians(b) if units == 'deg' else b)
            assert abs(f0(ang) - kk) < 1e-6
        vals = [math.degrees(x) for x in sols] if units == 'deg' else sols
        dp = 1 if units == 'deg' else 2
        if any(edge(v, dp) for v in vals): continue
        arg = ('%dx' % a if a != 1 else 'x') + ('' if b == 0 else (' + %d°' % b if b > 0 else ' - %d°' % -b))
        lhs = '%s %s' % (fn, arg) if (a == 1 and b == 0) or (b == 0 and a != 1) else '%s(%s)' % (fn, arg)
        if b == 0 and a != 1: lhs = '%s %s' % (fn, arg)
        rng = '0 ≤ x < 360°' if units == 'deg' else '0 ≤ x < 2π'
        ans = ', '.join(fmt(v, dp) + ('°' if units == 'deg' else '') for v in vals)
        q_ = 'Solve, for %s,\n%s = %s\ngiving your answers to %s.' % (rng, lhs, F_(k), 'one decimal place' if units == 'deg' else '2 decimal places')
        scheme = [['M1', '%s(%s) = %s' % (base, arg, F_(1 / Fr(k)))], ['A1', 'one correct value'], ['M1', 'a correct method for a second value in range'], ['A1', ans]]
        out.append(item(RF, 1610 if units == 'deg' else 1640, q_, scheme=scheme, source='Spec 5.4 (sec, cosec and cot and their relationships to cos, sin and tan; layout of 2019 P1 Q6)',
                        tpl='mks_rt_eq' if units == 'deg' else 'mks_rt_eq_rad',
                        expl='%s = %s means %s(%s) = %s. Find the principal value and use the symmetry of %s, then list every solution in %s: %s.' % (
                            lhs, F_(k), base, arg, F_(1 / Fr(k)), base, rng, ans)))
    return out


# ---------------------------------------------------------------- graphs of a sec x + b, a cosec x + b
def f_graph():
    out = []
    for fn, a, b, L in [('sec', 2, 1, 4), ('cosec', 3, -1, 5), ('sec', 1, 3, 5), ('cosec', 2, 2, 0), ('sec', 4, -2, 0), ('cosec', 1, 4, 6),
                        ('sec', 3, 1, -1), ('cosec', 2, -3, 1), ('sec', 2, -1, 0), ('cosec', 4, 1, 6)]:
        # y = a fn x + b on 0 ≤ x ≤ 360, x not at asymptotes
        asy = ['90°', '270°'] if fn == 'sec' else ['0°', '180°', '360°']
        tp = [(0, a + b), (180, -a + b), (360, a + b)] if fn == 'sec' else [(90, a + b), (270, -a + b)]
        # range of y: y ≤ b - a or y ≥ b + a
        rng = 'y ≤ %d or y ≥ %d' % (b - a, b + a)
        # does y = L meet the curve? yes iff L ≤ b - a or L ≥ b + a; count in 0 ≤ x ≤ 360
        f = lambda x: a / (math.cos(x) if fn == 'sec' else math.sin(x)) + b - L
        def g(x):
            d = math.cos(x) if fn == 'sec' else math.sin(x)
            return a + (b - L) * d
        sols = [s_ for s_ in scan(g, 0, 2 * math.pi + 1e-7) if abs(math.cos(s_) if fn == 'sec' else math.sin(s_)) > 1e-9]
        n = len(sols)
        if abs(L - (b + a)) < 1e-12 or abs(L - (b - a)) < 1e-12: continue
        for (xd, yv) in tp:
            x = math.radians(xd)
            d = math.cos(x) if fn == 'sec' else math.sin(x)
            assert abs(a / d + b - yv) < 1e-9
        eq = 'y = %s%s x %s %d' % ('' if a == 1 else a, fn, '+' if b > 0 else '-', abs(b))
        q_ = 'The curve C has equation %s, 0 ≤ x ≤ 360°, x ≠ %s' % (eq, ', '.join(asy))
        parts = [('Write down the equations of the asymptotes of C.', [['B1', ', '.join('x = %s' % s_ for s_ in asy)]]),
                 ('Find the coordinates of the turning points of C.', [['M1', 'uses the turning points of %s' % ('cos x' if fn == 'sec' else 'sin x')], ['A1', ', '.join('(%d°, %d)' % t for t in tp if 0 < t[0] < 360 or fn == 'sec')]]),
                 ('State the range of values of y on C.', [['B1', rng]]),
                 ('State the number of solutions of %s = %d in the interval 0 ≤ x ≤ 360°' % (eq[4:], L), [['B1', str(n)]])]
        out.append(item(RF, 1620, q_, parts=parts, source='Spec 5.4 (graphs of sec and cosec, ranges and domains; layout of 2019 P1 Q6)', tpl='mks_rt_graph',
                        expl='%s x is undefined where %s x = 0: %s. Its turning points are where %s x = ±1, so y = %d or %d there. The curve takes the values %s, so y = %d meets it %d times.' % (
                            fn, 'cos' if fn == 'sec' else 'sin', ', '.join(asy), 'cos' if fn == 'sec' else 'sin', a + b, -a + b, rng, L, n)))
    return out


# ---------------------------------------------------------------- arcs: equations and compositions
def f_arc():
    out = []
    for fn, a, b, rhs, rhsv in [('arccos', 2, -1, 'π/3', math.pi / 3), ('arcsin', 3, 1, 'π/6', math.pi / 6), ('arctan', 1, 2, 'π/4', math.pi / 4), ('arccos', 4, 1, '2π/3', 2 * math.pi / 3),
                                ('arcsin', 2, -3, '-π/6', -math.pi / 6), ('arctan', 3, -1, '-π/4', -math.pi / 4), ('arccos', 1, -2, 'π/2', math.pi / 2), ('arcsin', 5, 2, 'π/2', math.pi / 2)]:
        base = {'arccos': math.cos, 'arcsin': math.sin, 'arctan': math.tan}[fn]
        vx = (base(rhsv) - b) / a
        x = Fr(vx).limit_denominator(100)
        assert abs(float(x) - vx) < 1e-9
        assert abs({'arccos': math.acos, 'arcsin': math.asin, 'arctan': math.atan}[fn](a * float(x) + b) - rhsv) < 1e-9
        lin = ('%dx' % a if a != 1 else 'x') + (' + %d' % b if b > 0 else ' - %d' % -b)
        bn = fn[3:]
        q_ = 'Solve the equation\n%s(%s) = %s' % (fn, lin, rhs)
        scheme = [['M1', '%s = %s(%s)' % (lin, bn, rhs)], ['A1', 'x = %s' % F_(x)]]
        out.append(item(IF, 1600, q_, scheme=scheme, source='Spec 5.4 (arcsin, arccos, arctan as inverses of sin, cos, tan; layout of 2019 P1 Q6)', tpl='mks_rt_arceq',
                        expl='Take %s of both sides: %s = %s(%s) = %s, so x = %s.' % (bn, lin, bn, rhs, E(nsimplify(base(rhsv))) if abs(base(rhsv) - round(base(rhsv))) < 1e-12 else F_(Fr(base(rhsv)).limit_denominator(100)), F_(x))))
    # compositions in terms of x
    comps = [('tan(arcsin x)', 'x/√(1 - x^2)', lambda x: math.tan(math.asin(x)), lambda x: x / math.sqrt(1 - x * x), '-1 < x < 1'),
             ('cos(arctan x)', '1/√(1 + x^2)', lambda x: math.cos(math.atan(x)), lambda x: 1 / math.sqrt(1 + x * x), 'x ∈ ℝ'),
             ('sin(arccos x)', '√(1 - x^2)', lambda x: math.sin(math.acos(x)), lambda x: math.sqrt(1 - x * x), '-1 ≤ x ≤ 1'),
             ('sec(arctan x)', '√(1 + x^2)', lambda x: 1 / math.cos(math.atan(x)), lambda x: math.sqrt(1 + x * x), 'x ∈ ℝ'),
             ('tan(arccos x)', '√(1 - x^2)/x', lambda x: math.tan(math.acos(x)), lambda x: math.sqrt(1 - x * x) / x, '0 < x ≤ 1'),
             ('cosec(arctan x)', '√(1 + x^2)/x', lambda x: 1 / math.sin(math.atan(x)), lambda x: math.sqrt(1 + x * x) / x, 'x > 0')]
    for t, ans, f, g, dom in comps:
        for xv in (0.2, 0.55, 0.9):
            assert abs(f(xv) - g(xv)) < 1e-9
        q_ = 'Given that y = %s, %s,' % (t.split('(')[1].rstrip(')').replace('x', 'x'), dom) if False else 'In this question x is a constant with %s.' % dom
        parts = [('Show that %s = %s' % (t, ans), [['M1', 'lets θ = %s, so %s θ = x' % (t.split('(')[1].rstrip(')'), t.split('(')[1][3:6])], ['M1', 'uses a right-angled triangle or a Pythagorean identity'], ['A1', '%s = %s*' % (t, ans)]]),
                 ('Hence find the exact value of %s' % t.replace(' x', '(1/2)' if '1 - x' in ans else '(3/4)').replace('x)', '(1/2))' if '1 - x' in ans else '(3/4))').replace('((', '('), [['B1', E(nsimplify(f(0.5 if '1 - x' in ans else 0.75)))]])]
        vt = 0.5 if '1 - x' in ans else 0.75
        exact = {'tan(arcsin x)': 1 / sqrt(3), 'cos(arctan x)': R_(4, 5), 'sin(arccos x)': sqrt(3) / 2, 'sec(arctan x)': R_(5, 4), 'tan(arccos x)': sqrt(3), 'cosec(arctan x)': R_(5, 3)}[t]
        assert abs(float(exact) - f(vt)) < 1e-9
        parts[1][1][0][1] = E(exact)
        out.append(item(RI, 1700, q_, parts=parts, source='Spec 5.4 (relationships of arcsin, arccos, arctan to sin, cos, tan; layout of 2019 P1 Q6)', tpl='mks_rt_comp',
                        expl='Let θ = %s. Draw a right-angled triangle with the known ratio equal to x; the third side follows from Pythagoras, giving %s = %s. At x = %s this is %s.' % (
                            t.split('(')[1].rstrip(')'), t, ans, '1/2' if vt == 0.5 else '3/4', E(exact))))
    return out


# ---------------------------------------------------------------- θ = arctan(p/q)
def f_theta():
    out = []
    for p, q_n in [(3, 4), (5, 12), (8, 15), (7, 24), (1, 2), (2, 3), (4, 3), (12, 5)]:
        th = atan(R_(p, q_n))
        sec_, s2, c2, cot_ = 1 / cos(th), sin(2 * th), cos(2 * th), 1 / tan(th)
        tv = math.atan(p / q_n)
        for e, v in ((sec_, 1 / math.cos(tv)), (s2, math.sin(2 * tv)), (c2, math.cos(2 * tv))):
            assert abs(float(e) - v) < 1e-9
        q_ = 'Given that θ = arctan(%d/%d),' % (p, q_n)
        parts = [('find the exact value of sec θ', [['M1', 'sec^2 θ = 1 + tan^2 θ or a right-angled triangle'], ['A1', E(sec_)]]),
                 ('find the exact value of sin 2θ', [['M1', 'sin 2θ = 2 sin θ cos θ'], ['A1', E(s2)]]),
                 ('find the exact value of cos 2θ', [['M1', 'cos 2θ = 1 - 2 sin^2 θ or cos^2 θ - sin^2 θ'], ['A1', E(c2)]])]
        out.append(item(RI, 1620, q_, parts=parts, source='Spec 5.4 (arctan and the reciprocal functions; layout of 2019 P1 Q6)', tpl='mks_rt_theta',
                        expl='tan θ = %d/%d with θ acute: hypotenuse %s, so sec θ = %s, sin 2θ = %s and cos 2θ = %s.' % (
                            p, q_n, E(sqrt(p * p + q_n * q_n)), E(sec_), E(s2), E(c2))))
    return out


FAMILIES = [f_exact, f_eq, f_graph, f_arc, f_theta]
TPL_RATE = {'mks_rt_exact': 1600, 'mks_rt_arcs': 1610, 'mks_rt_eq': 1610, 'mks_rt_eq_rad': 1640, 'mks_rt_graph': 1620, 'mks_rt_arceq': 1600,
            'mks_rt_comp': 1700, 'mks_rt_theta': 1620}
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
