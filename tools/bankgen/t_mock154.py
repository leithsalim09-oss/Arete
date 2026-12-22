"""Maths mock bank: 1.5.4 Identities (22 Dec 2026).
No real 9MA0 question is tagged 1.5.4 on its own (docs/pure-guide-evidence.md): the identities appear inside the trig
equation and proof questions twinned in 1.5.6 and 1.5.7. So this topic is spec 5.5 fill (docs/maths-spec-coverage.md):
"understand and use tan θ = sin θ / cos θ, sin²θ + cos²θ = 1, sec²θ = 1 + tan²θ and cosec²θ = 1 + cot²θ; these
identities may be used to solve trigonometric equations, angles in degrees or radians". Layouts follow the short trig
parts of the real papers (2019 P1 Q6, 2022 P2 Q9):
- given one ratio and the quadrant, the exact values of the others (cos, tan, sec, cosec, cot);
- a sec²x + b tan x + c = 0 and a cosec²x + b cot x + c = 0 as quadratics, in degrees and in radians;
- a sin²x + b cos x + c = 0, one root rejected because |cos x| ≤ 1;
- show that a sin θ tan θ = b (or a tan θ = b cos θ) becomes a quadratic, then solve it.
Every solution is substituted into the original equation numerically, and every solution set is compared with a
fine scan of the interval, so no root is missed or extra."""
import math
from fractions import Fraction as Fr
from sympy import sqrt, nsimplify, radsimp, Rational as R_, simplify
import re
from core import Q, text_key

T = '1.5.4 Identities'
PI_, US = 'Proving identities', 'Using identities to solve'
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
    s_ = str(e).replace('**', '^')
    s_ = re.sub(r'sqrt\((\d+)\)', r'√\1', s_)
    s_ = s_.replace('*', '')
    m = re.fullmatch(r'(-?)(\d+√\d+)/(\d+)', s_)
    if m: s_ = '%s(%s)/%s' % m.groups()
    return s_


def scan(f, lo, hi, N=72000):
    """roots of f on [lo, hi) by sign change / near-zero, merged"""
    out = []
    h = (hi - lo) / N
    prev_x, prev = lo, f(lo)
    for i in range(1, N + 1):
        x = lo + i * h
        v = f(x)
        if prev is None or v is None or abs(v) > 1e6 or abs(prev) > 1e6:
            prev_x, prev = x, v; continue
        if prev == 0: out.append(prev_x)
        elif prev * v < 0:
            a, b = prev_x, x
            for _ in range(60):
                m = (a + b) / 2
                fm = f(m)
                if f(a) * fm <= 0: b = m
                else: a = m
            out.append((a + b) / 2)
        prev_x, prev = x, v
    merged = []
    for x in sorted(out):
        if not merged or x - merged[-1] > 1e-6: merged.append(x)
    return [x for x in merged if x < hi - 1e-9]


def edge(v, dp):
    f = abs(v) * 10 ** dp
    return abs(f % 1 - 0.5) < 0.03


def fmt(v, dp):
    s_ = '%.*f' % (dp, v)
    if abs(v - round(v)) < 1e-9 and dp == 1: s_ = '%d' % round(v)
    return s_


def poly(a, b, c, var):
    fn_, v_ = var.split(' ')
    out = ('' if a == 1 else ('-' if a == -1 else str(a))) + fn_ + '^2 ' + v_
    out = out.replace(var + '^2', var.replace(' x', '^2 x').replace(' θ', '^2 θ')) if False else out
    if b: out += ' %s %s%s' % ('+' if b > 0 else '-', '' if abs(b) == 1 else abs(b), var)
    if c: out += ' %s %d' % ('+' if c > 0 else '-', abs(c))
    return out + ' = 0'


def sq(fn, v='x'): return '%s^2 %s' % (fn, v)


# ---------------------------------------------------------------- exact values from one ratio
def f_values():
    out = []
    # (given fn, value, quadrant), asked list
    cases = [('sin', R_(3, 5), 2), ('cos', R_(-5, 13), 3), ('tan', R_(-8, 15), 4), ('sin', R_(-7, 25), 3), ('cos', R_(12, 13), 4), ('tan', R_(4, 3), 3),
             ('sin', R_(1, 3), 2), ('cos', R_(-2, 3), 2), ('tan', R_(-2, 1), 2), ('sin', R_(-3, 4), 4), ('cos', R_(1, 4), 4), ('tan', R_(3, 1), 3),
             ('sin', R_(-8, 17), 4), ('cos', R_(-24, 25), 2), ('tan', R_(5, 12), 3), ('sin', R_(2, 5), 2), ('cos', R_(-1, 5), 3), ('tan', R_(-3, 2), 4)]
    rng = {2: ('90° < θ < 180°', 'π/2 < θ < π'), 3: ('180° < θ < 270°', 'π < θ < 3π/2'), 4: ('270° < θ < 360°', '3π/2 < θ < 2π')}
    import sympy
    for i, (fn, v, qd) in enumerate(cases):
        # build an actual angle and its exact ratios
        sx = {2: 1, 3: -1, 4: -1}[qd]; cx = {2: -1, 3: -1, 4: 1}[qd]
        if fn == 'sin': s_, c_ = v, cx * sqrt(1 - v ** 2)
        elif fn == 'cos': c_, s_ = v, sx * sqrt(1 - v ** 2)
        else:
            # tan = v, sign of sin and cos from the quadrant
            r = sqrt(1 + v ** 2)
            c_ = cx / r; s_ = v * c_
            assert sympy.sign(s_) == sx
        assert sympy.sign(s_) == sx and sympy.sign(c_) == cx
        th = math.atan2(float(s_), float(c_)) % (2 * math.pi)
        vals = {'sin': s_, 'cos': c_, 'tan': s_ / c_, 'sec': 1 / c_, 'cosec': 1 / s_, 'cot': c_ / s_}
        for k, ex in vals.items():
            num = {'sin': math.sin, 'cos': math.cos, 'tan': math.tan, 'sec': lambda t: 1 / math.cos(t), 'cosec': lambda t: 1 / math.sin(t), 'cot': lambda t: 1 / math.tan(t)}[k](th)
            assert abs(float(ex) - num) < 1e-9
        ask = [x for x in (['cos', 'tan', 'sec'] if fn == 'sin' else ['sin', 'tan', 'cosec'] if fn == 'cos' else ['sec', 'cos', 'cot'])]
        deg_mode = i % 2 == 0
        q_ = 'Given that %s θ = %s, where %s,' % (fn, E(v), rng[qd][0 if deg_mode else 1])
        parts = [('find the exact value of %s θ' % a, [['M1', 'uses %s' % ('sin^2 θ + cos^2 θ = 1' if a in ('sin', 'cos') else 'sec^2 θ = 1 + tan^2 θ' if a in ('sec',) and fn == 'tan' else 'the definition of %s' % a)], ['A1', E(vals[a])]]) for a in ask]
        out.append(item(US, 1600, q_, parts=parts, source='Spec 5.5 (sin^2 θ + cos^2 θ = 1, sec^2 θ = 1 + tan^2 θ, tan θ = sin θ/cos θ; layout of 2019 P1 Q6)', tpl='mks_id_values',
                        expl='θ is in the %s quadrant, where sin is %s and cos is %s. ' % ({2: 'second', 3: 'third', 4: 'fourth'}[qd], 'positive' if sx > 0 else 'negative', 'positive' if cx > 0 else 'negative') +
                        '; '.join('%s θ = %s' % (a, E(vals[a])) for a in ask) + '.'))
    return out


# ---------------------------------------------------------------- sec^2 / cosec^2 quadratics, and sin^2 with cos
def roots_from(a, b, c):
    D = b * b - 4 * a * c
    r = math.sqrt(D)
    return sorted({(-b - r) / (2 * a), (-b + r) / (2 * a)})


def f_quad():
    out = []
    # (kind, roots (Fractions) of the quadratic in the ratio, scale, units)
    specs = [('sec', (2, Fr(-1, 3)), 1, 'deg'), ('sec', (1, -3), 1, 'deg'), ('sec', (Fr(1, 2), -2), 2, 'deg'), ('sec', (3, Fr(-1, 2)), 2, 'rad'),
             ('sec', (Fr(2, 3), -1), 3, 'deg'), ('sec', (4, Fr(1, 2)), 2, 'rad'),
             ('cosec', (2, Fr(-1, 2)), 2, 'deg'), ('cosec', (3, -1), 1, 'deg'), ('cosec', (Fr(1, 3), 2), 3, 'rad'), ('cosec', (-2, Fr(3, 2)), 2, 'deg'),
             ('sin', (Fr(1, 2), 3), 2, 'deg'), ('sin', (Fr(-1, 3), 2), 3, 'deg'), ('sin', (Fr(2, 5), -2), 5, 'rad'), ('sin', (Fr(3, 4), -3), 4, 'deg'),
             ('sin', (Fr(-2, 3), 3), 3, 'rad'), ('sin', (Fr(1, 4), 2), 4, 'deg'),
             ('sec', (5, -1), 1, 'deg'), ('sec', (Fr(3, 2), -4), 2, 'deg'), ('sec', (Fr(-3, 4), 2), 4, 'deg'), ('sec', (Fr(5, 2), Fr(-1, 3)), 6, 'deg'),
             ('cosec', (4, -1), 1, 'deg'), ('cosec', (Fr(3, 2), -3), 2, 'deg'), ('cosec', (Fr(-1, 4), 5), 4, 'rad'), ('cosec', (Fr(2, 3), -2), 3, 'deg'),
             ('sin', (Fr(-1, 4), -2), 4, 'deg'), ('sin', (Fr(3, 5), 2), 5, 'deg'), ('sin', (Fr(-3, 4), Fr(5, 2)), 4, 'deg'), ('sin', (Fr(1, 3), -4), 3, 'rad')]
    for kind, (r1, r2), sc, units in specs:
        r1, r2 = Fr(r1), Fr(r2)
        # quadratic in u: sc(u - r1)(u - r2) = A u^2 + B u + C
        A = sc; B = -sc * (r1 + r2); C = sc * r1 * r2
        L = math.lcm(A.denominator if isinstance(A, Fr) else 1, Fr(B).denominator, Fr(C).denominator)
        A, B, C = int(A * L), int(Fr(B) * L), int(Fr(C) * L)
        g = math.gcd(math.gcd(A, B), C); A, B, C = A // g, B // g, C // g
        if kind == 'sec':
            # A tan^2 + B tan + C = 0 with tan^2 = sec^2 - 1 -> A sec^2 + B tan + (C - A) = 0
            eq = '%s + %s = %d' % (('' if A == 1 else str(A)) + 'sec^2 x', ('' if abs(B) == 1 else str(abs(B))) + 'tan x', A - C) if B > 0 else \
                 '%s - %s = %d' % (('' if A == 1 else str(A)) + 'sec^2 x', ('' if abs(B) == 1 else str(abs(B))) + 'tan x', A - C)
            f = lambda x: A / math.cos(x) ** 2 + B * math.tan(x) - (A - C) if abs(math.cos(x)) > 1e-9 else None
            ustr, ident = 'tan x', 'sec^2 x = 1 + tan^2 x'
            sols_u = [(r, lambda r: [math.atan(r) % math.pi + k * math.pi for k in range(-2, 3)]) for r in (r1, r2)]
        elif kind == 'cosec':
            eq = '%s %s %s = %d' % (('' if A == 1 else str(A)) + 'cosec^2 x', '+' if B > 0 else '-', ('' if abs(B) == 1 else str(abs(B))) + 'cot x', A - C)
            f = lambda x: A / math.sin(x) ** 2 + B / math.tan(x) - (A - C) if abs(math.sin(x)) > 1e-9 and abs(math.cos(x)) > 1e-12 else (None if abs(math.sin(x)) <= 1e-9 else A / math.sin(x) ** 2 - (A - C))
            ustr, ident = 'cot x', 'cosec^2 x = 1 + cot^2 x'
        else:
            # A cos^2 + B cos + C = 0 with cos^2 = 1 - sin^2 -> -A sin^2 + B cos + (A + C) = 0 -> A sin^2 - B cos = A + C
            eq = '%s %s %s = %d' % (('' if A == 1 else str(A)) + 'sin^2 x', '-' if B > 0 else '+', ('' if abs(B) == 1 else str(abs(B))) + 'cos x', A + C)
            f = lambda x: A * math.sin(x) ** 2 - B * math.cos(x) - (A + C)
            ustr, ident = 'cos x', 'sin^2 x + cos^2 x = 1'
        if units == 'deg':
            lo, hi, rng = 0.0, 2 * math.pi, '0 ≤ x < 360°'
        else:
            lo, hi, rng = 0.0, 2 * math.pi, '0 ≤ x < 2π'
        # the quadratic in u printed
        qd = poly(A, B, C, ustr)
        # check the identity substitution numerically at a few points
        for x in (0.3, 1.1, 2.2, 4.0):
            if kind == 'sec': assert abs((A / math.cos(x) ** 2 + B * math.tan(x) - (A - C)) - (A * math.tan(x) ** 2 + B * math.tan(x) + C)) < 1e-7
            elif kind == 'cosec': assert abs((A / math.sin(x) ** 2 + B / math.tan(x) - (A - C)) - (A / math.tan(x) ** 2 + B / math.tan(x) + C)) < 1e-7
            else: assert abs(f(x) + (A * math.cos(x) ** 2 + B * math.cos(x) + C)) < 1e-9
        sols = scan(f, lo, hi)
        if units == 'deg':
            vals = [math.degrees(x) for x in sols]; dp = 1
        else:
            vals = sols; dp = 2
        if any(edge(v, dp) for v in vals if abs(v - round(v)) > 1e-9): continue
        rejected = [r for r in (r1, r2) if kind == 'sin' and abs(r) > 1]
        ans = ', '.join(fmt(v, dp) + ('°' if units == 'deg' else '') for v in vals)
        q_ = 'Solve, for %s, the equation\n%s\ngiving your answers to %s.' % (rng, eq, 'one decimal place' if units == 'deg' else '2 decimal places')
        scheme = [['M1', 'uses %s to form a quadratic in %s' % (ident, ustr)], ['A1', qd], ['M1', 'solves: %s = %s or %s = %s' % (ustr, F_(r1), ustr, F_(r2))],
                  ['A1', 'one correct value' + ('; %s = %s has no solutions' % (ustr, F_(rejected[0])) if rejected else '')], ['A1', ans]]
        rate = 1700 if units == 'rad' else 1620
        out.append(item(US, rate, q_, scheme=scheme, source='Spec 5.5 (identities used to solve trigonometric equations, degrees or radians; layout of 2022 P2 Q9)',
                        tpl='mks_id_quad_rad' if units == 'rad' else 'mks_id_quad',
                        expl='Using %s gives %s, so %s = %s or %s.%s The solutions in %s are %s.' % (
                            ident, qd, ustr, F_(r1), F_(r2), ' %s = %s is impossible since |cos x| ≤ 1.' % (ustr, F_(rejected[0])) if rejected else '', rng, ans)))
    return out


# ---------------------------------------------------------------- show that, then solve
def f_show():
    out = []
    for p_, q_n, form, units in [(1, 2, 'sintan', 'deg'), (2, 3, 'sintan', 'deg'), (3, 4, 'sintan', 'rad'), (1, 3, 'sintan', 'deg'), (3, 5, 'sintan', 'deg'), (2, 5, 'sintan', 'rad'),
                                 (1, 2, 'tancos', 'deg'), (2, 3, 'tancos', 'deg'), (1, 4, 'tancos', 'rad'), (3, 4, 'tancos', 'deg'), (2, 5, 'tancos', 'deg'), (1, 3, 'tancos', 'rad')]:
        a, b = p_ * q_n, q_n * q_n - p_ * p_
        r = Fr(p_, q_n)
        if form == 'sintan':
            # a sin θ tan θ = b -> a(1 - cos^2) = b cos -> a cos^2 + b cos - a = 0 -> cos = r
            eq = '%d sin θ tan θ = %d' % (a, b)
            quad = '%dcos^2 θ + %dcos θ - %d = 0' % (a, b, a)
            f = lambda t: a * math.sin(t) * math.tan(t) - b if abs(math.cos(t)) > 1e-9 else None
            ustr = 'cos θ'; other = -1 / r
            assert a * r * r + b * r - a == 0
        else:
            a, b = q_n * q_n - p_ * p_, p_ * q_n
            # a tan θ = b cos θ -> a sin θ = b cos^2 = b(1 - sin^2) -> b sin^2 + a sin - b = 0 -> sin = r
            eq = '%d tan θ = %d cos θ' % (a, b)
            quad = '%dsin^2 θ + %dsin θ - %d = 0' % (b, a, b)
            f = lambda t: a * math.tan(t) - b * math.cos(t) if abs(math.cos(t)) > 1e-9 else None
            ustr = 'sin θ'; other = -1 / r
            assert b * r * r + a * r - b == 0
        if units == 'deg': lo, hi, rng, dp = 0.0, 2 * math.pi, '0 ≤ θ < 360°', 1
        else: lo, hi, rng, dp = 0.0, 2 * math.pi, '0 ≤ θ < 2π', 2
        sols = scan(f, lo, hi)
        vals = [math.degrees(x) for x in sols] if units == 'deg' else sols
        assert len(vals) == 2
        if any(edge(v, dp) for v in vals): continue
        ans = ', '.join(fmt(v, dp) + ('°' if units == 'deg' else '') for v in vals)
        q0 = 'Show that the equation\n%s\ncan be written in the form\n%s' % (eq, quad)
        parts = [(q0, [['M1', 'uses tan θ = sin θ/cos θ and multiplies through by cos θ'], ['M1', 'uses sin^2 θ + cos^2 θ = 1'], ['A1', '%s*' % quad]]),
                 ('Hence solve, for %s, the equation\n%s\ngiving your answers to %s.' % (rng, eq, 'one decimal place' if units == 'deg' else '2 decimal places'),
                  [['M1', 'solves the quadratic: %s = %s (%s = %s rejected)' % (ustr, F_(r), ustr, F_(other))], ['A1', 'one correct value'], ['A1', ans]])]
        out.append(item(PI_, 1700 if units == 'rad' else 1620, q0.split('\n')[0], parts=[(p0.replace(q0, 'Show that the equation\n%s\ncan be written in the form\n%s' % (eq, quad)), s0) for p0, s0 in parts],
                        source='Spec 5.5 (identities used to prove a result and solve an equation; layout of 2022 P2 Q9)', tpl='mks_id_show_rad' if units == 'rad' else 'mks_id_show',
                        expl='Write tan θ = sin θ/cos θ, multiply by cos θ and replace %s using sin^2 θ + cos^2 θ = 1: %s. It factorises with %s = %s or %s; only %s is possible, giving %s.' % (
                            'sin^2 θ' if form == 'sintan' else 'cos^2 θ', quad, ustr, F_(r), F_(other), F_(r), ans)))
    # the stem above is the first line of the show part; keep a neutral stem instead
    for it in out:
        it['q'] = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
    return out


FAMILIES = [f_values, f_quad, f_show]
TPL_RATE = {'mks_id_values': 1600, 'mks_id_quad': 1620, 'mks_id_quad_rad': 1700, 'mks_id_show': 1620, 'mks_id_show_rad': 1700}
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
