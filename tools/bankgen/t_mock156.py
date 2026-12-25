"""Maths mock bank: 1.5.6 Solving trig equations (17 Dec 2026). Twins of the 14 real 9MA0 questions on this topic
(docs/pure-guide-evidence.md + 2026 P1 Q9). Each family follows the real part structure, marks and wording; scheme
codes follow the real Pearson schemes where held. Every solution set is checked numerically: all roots of the equation
in the interval are found on a fine grid and must match the stated answers exactly (no lost or extra roots)."""
import math
import numpy as np
from sympy import Rational as Q_, sqrt, symbols, nsimplify, simplify, sin, cos, tan, pi, expand, factor, Poly, atan, acos, asin
from core import Q, text_key
from t_mock184 import fr, co, poly_txt

T = '1.5.6 Solving trig equations'
HENCE, QUAD, RFORM, COUNT = 'Identities then hence', 'Quadratics in a trig function', 'Harmonic form and compound angles', 'Counting solutions'
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n'
NC_D = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
RATE = {}
D = math.pi / 180
s_ = symbols('s')
np.seterr(all='ignore')


def item(sub, rate, q, parts=None, expl='', source='', tpl=''):
    def tidy(t):
        import re
        t = t.replace('**', '^').replace('*', ' ').replace('  ', ' ')
        return re.sub(r'(?<![\^\d])(\d) ([xθ])\b', r'\1\2', t)
    parts = [(tidy(a), [[c[0], tidy(c[1])] for c in b]) for a, b in parts]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def roots(g, lo, hi, lo_open=False, hi_open=False, n=400001):
    """all roots of g on the interval (numpy g), poles skipped. Returns sorted floats."""
    xs = np.linspace(lo, hi, n)
    with np.errstate(all='ignore'):
        ys = g(xs)
    out = []
    fin = np.isfinite(ys)
    idx = np.where(fin[:-1] & fin[1:] & (ys[:-1] * ys[1:] < 0))[0]
    for i in idx:
        a, b, ya = xs[i], xs[i + 1], ys[i]
        for _ in range(60):
            m = (a + b) / 2; ym = g(np.array([m]))[0]
            if ya * ym <= 0: b = m
            else: a, ya = m, ym
        r = (a + b) / 2
        if abs(g(np.array([r]))[0]) < 1e-6: out.append(r)
    out += list(xs[np.where(fin & (ys == 0))[0]])
    for e in (0, n - 1):
        if fin[e] and abs(ys[e]) < 1e-9: out.append(xs[e])
    ay = np.where(fin, np.abs(ys), np.inf)
    loc = np.where((ay[1:-1] < 1e-7) & (ay[1:-1] <= ay[:-2]) & (ay[1:-1] <= ay[2:]))[0] + 1
    out += list(xs[loc])
    out = sorted(out)
    ded = []
    for r in out:
        if not ded or abs(r - ded[-1]) > 1e-6 * max(1, abs(hi - lo)): ded.append(r)
    ded = [r for r in ded if not (lo_open and abs(r - lo) < 1e-7) and not (hi_open and abs(r - hi) < 1e-7)]
    return ded


def check(g, lo, hi, ans, lo_open=False, hi_open=False, excl=()):
    rs = [r for r in roots(g, lo, hi, lo_open, hi_open) if all(abs(r - e) > 1e-6 for e in excl)]
    assert len(rs) == len(ans), ('count', rs, ans)
    for r, a in zip(rs, sorted(ans)):
        assert abs(r - a) < 1e-5, ('value', rs, ans)


def dp(v, d=1):
    f = abs(v) * 10 ** d
    assert abs(f - math.floor(f) - 0.5) > 0.02, ('boundary', v, d)
    return '%.*f' % (d, v)


def deg_list(vals, d=1):
    """degrees: exact integers stay exact, others to d dp"""
    out = []
    for v in sorted(vals):
        out.append(('%d' % round(v)) if abs(v - round(v)) < 1e-9 else dp(v, d))
    return ', '.join(o + '°' for o in out)


# ---------------------------------------------------------------- 2018 P2 Q6: cubic, then in y^2, then in tan
def f_cubic_tan():
    out = []
    # f(x) = (x - r)(p x^2 + q x + s): leading coefficient negative like the real one
    for r, (p, q, s), (m1, m2) in [(3, (-2, 1, -4), (5, 9)), (2, (-1, 2, -6), (4, 7)), (4, (-2, -1, -3), (3, 5)), (3, (-1, -1, -5), (6, 10)), (5, (-3, 2, -1), (2, 6))]:
        x = symbols('x')
        f = expand((x - r) * (p * x ** 2 + q * x + s)); assert q * q - 4 * p * s < 0
        c = Poly(f, x).all_coeffs()
        ft = poly_txt([(c[0], 'x^3'), (c[1], 'x^2'), (c[2], 'x'), (c[3], '')])
        fy = poly_txt([(c[0], 'y^6'), (c[1], 'y^4'), (c[2], 'y^2'), (c[3], '')])
        ftan = poly_txt([(-c[0], 'tan^3 θ'), (-c[1], 'tan^2 θ'), (-c[2], 'tan θ'), (-c[3], '')])
        quad = poly_txt([(p, 'x^2'), (q, 'x'), (s, '')])
        # numeric check of (c): tan θ = r only
        g = lambda t: np.polyval([-float(v) for v in c], np.tan(t))
        ans = [math.atan(r) + k * math.pi for k in range(m1, m2)]
        check(g, m1 * math.pi, m2 * math.pi, ans, hi_open=True)
        q_ = 'f(x) = %s' % ft; rt = {4: '2'}.get(r, '√%d' % r)
        parts = [('(i) Calculate f(%d)\n(ii) Write f(x) as a product of two algebraic factors.\nUsing the answer to part (a)(ii),' % r,
                  [['B1', 'f(%d) = 0' % r],
                   ['M1', 'attempts the quadratic factor by division or comparing coefficients'],
                   ['A1', 'f(x) = (x - %d)(%s)' % (r, quad)]]),
                 ('prove that there are exactly two real solutions to the equation\n%s = 0' % fy,
                  [['M1', 'y^2 = %d from the linear factor, and attempts b^2 - 4ac for the quadratic factor' % r],
                   ['A1', 'b^2 - 4ac = %d < 0 so no real roots from it; y = ±%s are the only two real solutions' % (q * q - 4 * p * s, rt)]]),
                 ('deduce the number of real solutions, for %dπ ≤ θ < %dπ, to the equation\n%s = 0' % (m1, m2, ftan),
                  [['B1', '%d (tan θ = %d once in each interval of length π)' % (m2 - m1, r)]])]
        out.append(item(QUAD, 1760, q_, parts=parts, source='2018 P2 Q6', tpl='mk156_cubic_tan',
                        expl='f(%d) = 0 so (x - %d) is a factor and f(x) = (x - %d)(%s). The quadratic has discriminant %d < 0. In y, y^2 = %d gives exactly y = ±%s. In tan θ the equation is -f(tan θ) = 0, so tan θ = %d only, which has one solution in each interval of length π: %d solutions. Twin of 2018 P2 Q6.' % (
                            r, r, r, quad, q * q - 4 * p * s, r, rt, r, m2 - m1)))
    return out


# ---------------------------------------------------------------- 2018 P2 Q7: k sin x = sec x, then a sin - b cos = c
def f_two_eqs():
    out = []
    for (ktxt, kind, sval, exact), (a, b, c) in [(('2√2 sin x = sec x', 'sin', 1 / math.sqrt(2), ['π/8', '3π/8']), (3, 3, 2)),
                                                 (('4 sin x = √3 sec x', 'sin', math.sqrt(3) / 2, ['π/6', 'π/3']), (4, 3, 1)),
                                                 (('4 cos x = cosec x', 'cos', 0.5, ['π/12', '5π/12']), (12, 5, 7)),
                                                 (('2√2 cos x = cosec x', 'cos', 1 / math.sqrt(2), ['π/8', '3π/8']), (2, 5, 4)),
                                                 (('4√3 sin x = 3 sec x', 'sin', math.sqrt(3) / 2, ['π/6', 'π/3']), (6, 6, 5))]:
        lhs = {'2√2 sin x = sec x': lambda t: 2 * math.sqrt(2) * np.sin(t) - 1 / np.cos(t), '4 sin x = √3 sec x': lambda t: 4 * np.sin(t) - math.sqrt(3) / np.cos(t),
               '4 cos x = cosec x': lambda t: 4 * np.cos(t) - 1 / np.sin(t), '2√2 cos x = cosec x': lambda t: 2 * math.sqrt(2) * np.cos(t) - 1 / np.sin(t),
               '4√3 sin x = 3 sec x': lambda t: 4 * math.sqrt(3) * np.sin(t) - 3 / np.cos(t)}[ktxt]
        ev = {'π/8': math.pi / 8, '3π/8': 3 * math.pi / 8, 'π/6': math.pi / 6, 'π/3': math.pi / 3, 'π/12': math.pi / 12, '5π/12': 5 * math.pi / 12}
        check(lhs, 0, math.pi / 2, [ev[e] for e in exact], lo_open=False, hi_open=True)
        R = math.hypot(a, b); al = math.degrees(math.atan2(b, a))
        g = lambda t: a * np.sin(t * D) - b * np.cos(t * D) - c
        th1 = al + math.degrees(math.asin(c / R)); th2 = al + 180 - math.degrees(math.asin(c / R))
        ans = sorted(v % 360 for v in (th1, th2))
        check(g, 0, 360, ans, hi_open=True)
        Rt = ('%d' % round(R)) if abs(R - round(R)) < 1e-9 else ('√%d' % (a * a + b * b))
        if abs(R - round(R)) > 1e-9 and a == b: Rt = '%d√2' % a
        q_ = NC_D
        parts = [('Solve, for 0 ≤ x < π/2, the equation\n%s\ngiving your answers in terms of π.' % ktxt,
                  [['M1', 'multiplies through to get sin x cos x on one side'],
                   ['M1', 'uses sin 2x = 2 sin x cos x: sin 2x = %s' % {math.sqrt(3) / 2: '√3/2', 1 / math.sqrt(2): '1/√2', 0.5: '1/2'}[sval]],
                   ['A1', 'one correct value'],
                   ['A1', 'x = %s and %s only' % tuple(exact)]]),
                 ('Solve, for 0 ≤ θ < 360°, the equation\n%d sin θ - %d cos θ = %d\ngiving your answers to one decimal place.' % (a, b, c),
                  [['M1', 'writes in the form R sin(θ - α) with R = %s' % Rt],
                   ['A1', 'tan α = %s, α = %s°' % (fr(Q_(b, a)), dp(al))],
                   ['M1', 'sin(θ - %s°) = %d/%s and solves' % (dp(al), c, Rt)],
                   ['A1', 'one correct value'],
                   ['A1', '%s only' % deg_list(ans)]])]
        out.append(item(RFORM, 1700, q_, parts=parts, source='2018 P2 Q7', tpl='mk156_two_eqs',
                        expl='(a) Multiply out: sin x cos x is a constant, so sin 2x = constant, with 2x in [0, π). (b) %d sin θ - %d cos θ = %s sin(θ - %s°), so sin(θ - %s°) = %d/%s: θ = %s. Twin of 2018 P2 Q7.' % (
                            a, b, Rt, dp(al), dp(al), c, Rt, deg_list(ans))))
    return out


# ---------------------------------------------------------------- 2018 P2 Q12: prove a double angle identity, hence a product equation
def f_identity_product():
    out = []
    for kind, (r1, r2) in [('tan', (3, -1)), ('tan', (5, -2)), ('tan', (6, -1)), ('cot', (3, -2)), ('cot', (2, -1))]:
        qq, pp = r1 + r2, 1 - r1 * r2
        if kind == 'tan':
            ident = '1 - cos 2θ ≡ tan θ sin 2θ,   θ ≠ (2n + 1)π/2, n ∈ ℤ'
            eq = '(sec^2 x - %d)(1 - cos 2x) = %s tan^2 x sin 2x' % (pp, '' if qq == 1 else qq)
            lo, hi = -math.pi / 2, math.pi / 2
            g = lambda t: (1 / np.cos(t) ** 2 - pp) * (1 - np.cos(2 * t)) - qq * np.tan(t) ** 2 * np.sin(2 * t)
            vals = [0.0] + [math.atan(r1), math.atan(r2)]
            rng = '-π/2 < x < π/2'
            zero = 'x = 0 (from tan x sin 2x = 0)'
            quad = poly_txt([(1, 'tan^2 x'), (-qq, 'tan x'), (1 - pp, '')]) + ' = 0'
            fn = 'tan'
        else:
            ident = '1 + cos 2θ ≡ cot θ sin 2θ,   θ ≠ nπ, n ∈ ℤ'
            eq = '(cosec^2 x - %d)(1 + cos 2x) = %s cot^2 x sin 2x' % (pp, '' if qq == 1 else qq)
            lo, hi = 0, math.pi
            g = lambda t: (1 / np.sin(t) ** 2 - pp) * (1 + np.cos(2 * t)) - qq / np.tan(t) ** 2 * np.sin(2 * t)
            vals = [math.pi / 2] + [(math.atan(1 / r1)) % math.pi, (math.atan(1 / r2)) % math.pi]
            rng = '0 < x < π'
            zero = 'x = π/2 (from cot x sin 2x = 0)'
            quad = poly_txt([(1, 'cot^2 x'), (-qq, 'cot x'), (1 - pp, '')]) + ' = 0'
            fn = 'cot'
        eq = eq.replace('=  ', '= ')
        check(g, lo, hi, vals, lo_open=True, hi_open=True)
        def rad(v):
            for num, den, t in [(1, 4, 'π/4'), (-1, 4, '-π/4'), (3, 4, '3π/4'), (1, 2, 'π/2'), (0, 1, '0')]:
                if abs(v - num * math.pi / den) < 1e-9: return t
            return dp(v, 3)
        ans = ', '.join(rad(v) for v in sorted(vals))
        q_ = NC_D
        parts = [('Prove that\n%s' % ident,
                  [['M1', 'uses cos 2θ = %s' % ('1 - 2 sin^2 θ' if kind == 'tan' else '2 cos^2 θ - 1')],
                   ['M1', 'writes %s θ sin 2θ as %s' % (fn, '(sin θ/cos θ)(2 sin θ cos θ)' if kind == 'tan' else '(cos θ/sin θ)(2 sin θ cos θ)')],
                   ['A1*', 'cso, both sides equal %s' % ('2 sin^2 θ' if kind == 'tan' else '2 cos^2 θ')]]),
                 ('Hence solve, for %s, the equation\n%s\ngiving any non-exact answers to 3 decimal places where appropriate.' % (rng, eq),
                  [['M1', 'uses part (a) to replace %s and collects: %s x sin 2x (...) = 0' % ('1 - cos 2x' if kind == 'tan' else '1 + cos 2x', fn)],
                   ['B1', zero],
                   ['M1', 'uses %s' % ('sec^2 x = 1 + tan^2 x' if kind == 'tan' else 'cosec^2 x = 1 + cot^2 x')],
                   ['A1', quad],
                   ['dM1', 'solves the 3TQ and finds x in range'],
                   ['A1', 'x = %s only' % ans]])]
        out.append(item(HENCE, 1880, q_, parts=parts, source='2018 P2 Q12', tpl='mk156_identity_product',
                        expl='Replace the bracket using (a), so both sides share %s x sin 2x. Do not divide by it: it gives %s. The rest becomes %s, so %s x = %d or %d. All solutions: %s. Twin of 2018 P2 Q12.' % (
                            fn, zero, quad, fn, r1, r2, ans)))
    return out


# ---------------------------------------------------------------- 2019 P1 Q6: a sin 2θ = b tan θ, then a shifted version
def f_sin2_tan():
    out = []
    for a, b, sh, sgn in [(3, 4, 50, -1), (5, 6, 45, -1), (4, 5, 20, 1), (7, 8, 55, -1), (2, 3, 10, 1)]:
        assert b < 2 * a
        c0 = math.degrees(math.acos(math.sqrt(b / (2 * a))))
        A_ = sorted([0, 180, -180, c0, -c0, 180 - c0, c0 - 180])
        g = lambda t: a * np.sin(2 * t * D) - b * np.tan(t * D)
        check(g, -180, 180, A_)
        # (b): a sin(2x ∓ 2sh) = b tan(x ∓ sh): x = θ ± sh
        xs_all = sorted(set([round(t - sgn * sh + 360 * k, 9) for t in A_ for k in range(-2, 3)]))
        best = min(v for v in xs_all if v > 1e-9)
        eqb = '%d sin(2x %s %d°) = %d tan(x %s %d°)' % (a, '-' if sgn < 0 else '+', 2 * sh, b, '-' if sgn < 0 else '+', sh)
        q_ = '(Solutions based entirely on graphical or numerical methods are not acceptable.)'
        parts = [('Solve, for -180° ≤ θ ≤ 180°, the equation\n%d sin 2θ = %d tan θ\ngiving your answers, where necessary, to one decimal place.' % (a, b),
                  [['M1', 'uses sin 2θ = 2 sin θ cos θ and tan θ = sin θ/cos θ to form an equation in one function'],
                   ['A1', 'correct simplified equation, e.g. %d cos^2 θ = %d' % (2 * a, b)],
                   ['dM1', 'correct order of operations: cos θ = ±√(%s), then arccos' % fr(Q_(b, 2 * a))],
                   ['A1', 'any one of ±%s°, ±%s°' % (dp(c0), dp(180 - c0))],
                   ['A1', 'all four of ±%s°, ±%s° and no others apart from 0, ±180' % (dp(c0), dp(180 - c0))],
                   ['B1', '0°, ±180°']]),
                 ('Deduce the smallest positive solution to the equation\n%s' % eqb,
                  [['M1', 'attempts to solve x %s %d° = θ for a θ from part (a)' % ('-' if sgn < 0 else '+', sh)],
                   ['A1ft', 'x = %s°' % (('%d' % round(best)) if abs(best - round(best)) < 1e-9 else dp(best))]])]
        gb = lambda t: a * np.sin((2 * t + sgn * 2 * sh) * D) - b * np.tan((t + sgn * sh) * D)
        rb = roots(gb, 1e-6, 400)
        assert abs(rb[0] - best) < 1e-5, (rb[:3], best)
        out.append(item(QUAD, 1760, q_, parts=parts, source='2019 P1 Q6', tpl='mk156_sin2_tan',
                        expl='%d(2 sin θ cos θ) = %d sin θ/cos θ gives sin θ(%d cos^2 θ - %d) = 0. Do not divide by sin θ: it gives 0°, ±180°. Then cos θ = ±√(%s) gives ±%s° and ±%s°. In (b), x %s %d° plays the part of θ, so the smallest positive x is %s°. Twin of 2019 P1 Q6.' % (
                            a, b, 2 * a, b, fr(Q_(b, 2 * a)), dp(c0), dp(180 - c0), '-' if sgn < 0 else '+', sh, dp(best) if abs(best - round(best)) > 1e-9 else '%d' % round(best))))
    return out


def degs(vals):
    return deg_list(vals)


# ---------------------------------------------------------------- 2019 P2 Q12: two fractions to a double angle, hence solve
def f_frac_double():
    out = []
    for kind, c, lo, hi in [('cot', -2, 0, 90), ('cot', 1, 0, 180), ('cot', 3, 90, 180), ('cos', 3, 0, 180), ('cos', -2, 0, 180)]:
        if kind == 'cot':
            lhs_t = 'cos 3θ/sin θ + sin 3θ/cos θ'; rhs_t = '2 cot 2θ'
            g = lambda t: np.cos(3 * t * D) / np.sin(t * D) + np.sin(3 * t * D) / np.cos(t * D) - c
            base = [(math.degrees(math.atan2(2, c)) + 180 * k) / 2 for k in range(-2, 4)]
            m1 = ['M1', 'combines over the common denominator sin θ cos θ']
            m2 = ['M1', 'uses cos 3θ cos θ + sin 3θ sin θ = cos(3θ - θ) = cos 2θ']
            m3 = ['M1', 'uses sin θ cos θ = (1/2) sin 2θ']
            hb = 'cot 2θ = %s, so tan 2θ = %s' % (fr(Q_(c, 2)), fr(Q_(2, c)))
        else:
            lhs_t = 'sin 3θ/sin θ + cos 3θ/cos θ'; rhs_t = '4 cos 2θ'
            g = lambda t: np.sin(3 * t * D) / np.sin(t * D) + np.cos(3 * t * D) / np.cos(t * D) - c
            a0 = math.degrees(math.acos(c / 4))
            base = [(s * a0 + 360 * k) / 2 for k in range(-2, 4) for s in (1, -1)]
            m1 = ['M1', 'combines over the common denominator sin θ cos θ']
            m2 = ['M1', 'uses sin 3θ cos θ + cos 3θ sin θ = sin(3θ + θ) = sin 4θ']
            m3 = ['M1', 'uses sin 4θ = 2 sin 2θ cos 2θ and sin θ cos θ = (1/2) sin 2θ']
            hb = 'cos 2θ = %s' % fr(Q_(c, 4))
        ans = sorted(set(round(v, 9) for v in base if lo < v < hi and abs(v % 90) > 1e-9))
        check(g, lo, hi, ans, lo_open=True, hi_open=True, excl=[v for v in range(-360, 361, 90)])
        q_ = ''
        parts = [('Prove that\n%s ≡ %s,   θ ≠ (90n)°, n ∈ ℤ' % (lhs_t, rhs_t), [m1, m2, m3, ['A1*', 'cso']]),
                 ('Hence solve, for %d° < θ < %d°, the equation\n%s = %d\ngiving any non-exact answer to one decimal place.' % (lo, hi, lhs_t, c),
                  [['M1', hb],
                   ['M1', 'solves for 2θ in (%d°, %d°) before halving' % (2 * lo, 2 * hi)],
                   ['A1', 'θ = %s only' % degs(ans)]])]
        out.append(item(HENCE, 1780, q_ or NC_D, parts=parts, source='2019 P2 Q12', tpl='mk156_frac_double',
                        expl='Combine the fractions: the numerator is a compound-angle expansion and the denominator is (1/2) sin 2θ, giving %s. Then %s with 2θ in (%d°, %d°), so θ = %s. Twin of 2019 P2 Q12.' % (rhs_t, hb, 2 * lo, 2 * hi, degs(ans))))
    return out


# ---------------------------------------------------------------- 2020 Nov P1 Q12: identity, hence with a shifted angle
def f_shifted_hence():
    out = []
    for kind, k, al, lo, hi, lo_open in [('cosec', 3, 40, 0, 180, True), ('cosec', 4, 30, 0, 180, True), ('cosec', 3, 70, 0, 180, True),
                                          ('sec', 3, 20, 0, 180, False), ('sec', 4, 30, 0, 180, False)]:
        if kind == 'cosec':
            ident = 'cosec θ - sin θ ≡ cos θ cot θ,   θ ≠ (180n)°, n ∈ ℤ'
            eq = 'cosec x - sin x = cos x cot(%dx - %d°)' % (k, al)
            g = lambda t: 1 / np.sin(t * D) - np.sin(t * D) - np.cos(t * D) / np.tan((k * t - al) * D)
            base = [90] + [(al + 180 * n) / (k - 1) for n in range(-3, 6)]
            zero, fac = 'cos x = 0 gives x = 90°', 'cot x = cot(%dx - %d°)' % (k, al)
            gen = '%dx - %d° = x + 180n°' % (k, al)
            pa = [['M1', 'writes cosec θ - sin θ as (1 - sin^2 θ)/sin θ'], ['M1', 'uses 1 - sin^2 θ = cos^2 θ'], ['A1*', 'cos θ (cos θ/sin θ) = cos θ cot θ, cso']]
        else:
            ident = 'sec θ - cos θ ≡ sin θ tan θ,   θ ≠ (180n + 90)°, n ∈ ℤ'
            eq = 'sec x - cos x = sin x tan(%dx + %d°)' % (k, al)
            g = lambda t: 1 / np.cos(t * D) - np.cos(t * D) - np.sin(t * D) * np.tan((k * t + al) * D)
            base = [0, 180] + [(180 * n - al) / (k - 1) for n in range(-3, 6)]
            zero, fac = 'sin x = 0 gives x = 0', 'tan x = tan(%dx + %d°)' % (k, al)
            gen = '%dx + %d° = x + 180n°' % (k, al)
            pa = [['M1', 'writes sec θ - cos θ as (1 - cos^2 θ)/cos θ'], ['M1', 'uses 1 - cos^2 θ = sin^2 θ'], ['A1*', 'sin θ (sin θ/cos θ) = sin θ tan θ, cso']]
        hi_open = True
        cand = sorted(set(round(v, 9) for v in base if (lo < v if lo_open else lo <= v) and v < hi))
        ok = []
        for v in cand:
            val = g(np.array([float(v)]))[0]
            if np.isfinite(val) and abs(val) < 1e-7: ok.append(v)
        check(g, lo, hi, ok, lo_open=lo_open, hi_open=hi_open)
        rng = '%s%d° %s x < %d°' % ('', lo, '<' if lo_open else '≤', hi)
        parts = [('Show that\n%s' % ident, pa),
                 ('Hence, or otherwise, solve, for %s, the equation\n%s' % (rng, eq),
                  [['M1', 'uses part (a) to write the left side as %s' % ('cos x cot x' if kind == 'cosec' else 'sin x tan x')],
                   ['B1', zero],
                   ['M1', fac + ', so ' + gen],
                   ['A1', 'one further correct value'],
                   ['A1', 'x = %s only' % degs(ok)]])]
        out.append(item(HENCE, 1800, NC_D, parts=parts, source='2020 Nov P1 Q12', tpl='mk156_shifted_hence',
                        expl='After (a) both sides share a factor: %s. Do not divide by it: %s. Otherwise %s, and since the period is 180°, %s. Checking the range gives x = %s. Twin of 2020 Nov P1 Q12.' % (
                            'cos x' if kind == 'cosec' else 'sin x', zero, fac, gen, degs(ok))))
    return out


# ---------------------------------------------------------------- 2021 Nov P1 Q10: (1 - cos 2θ + sin 2θ)/(1 + cos 2θ + sin 2θ) ≡ tan θ, hence
def f_tan_fraction():
    out = []
    for m, k, lo, hi in [(4, 4, 0, 180), (4, -2, 0, 180), (6, 2, 0, 90), (2, 3, 0, 360), (4, 2, 0, 90)]:
        h = m // 2   # tan(hx) = k sin(hx)
        F = lambda t: (1 - np.cos(m * t * D) + np.sin(m * t * D)) / (1 + np.cos(m * t * D) + np.sin(m * t * D)) - k * np.sin(h * t * D)
        c0 = 1 / k
        a0 = math.degrees(math.acos(c0))
        cand = [180 * n / h for n in range(-2, 12)] + [(s * a0 + 360 * n) / h for n in range(-2, 8) for s in (1, -1)]
        cand = sorted(set(round(v, 9) for v in cand if lo < v < hi))
        ok = []
        for v in cand:
            val = F(np.array([float(v)]))[0]
            if np.isfinite(val) and abs(val) < 1e-7: ok.append(v)
        check(F, lo, hi, ok, lo_open=True, hi_open=True)
        arg = '%dx' % m if m != 1 else 'x'
        harg = '%dx' % h if h != 1 else 'x'
        expr = '(1 - cos %s + sin %s)/(1 + cos %s + sin %s)' % (arg, arg, arg, arg)
        parts = [('Prove that\n(1 - cos 2θ + sin 2θ)/(1 + cos 2θ + sin 2θ) ≡ tan θ',
                  [['M1', 'uses cos 2θ = 1 - 2 sin^2 θ in the numerator and cos 2θ = 2 cos^2 θ - 1 in the denominator, with sin 2θ = 2 sin θ cos θ'],
                   ['A1', '(2 sin^2 θ + 2 sin θ cos θ)/(2 cos^2 θ + 2 sin θ cos θ)'],
                   ['dM1', 'factorises 2 sin θ(sin θ + cos θ) and 2 cos θ(cos θ + sin θ)'],
                   ['A1*', 'cancels to tan θ, cso']]),
                 ('Hence solve, for %d° < x < %d°,\n%s = %s\ngiving your answers to one decimal place where appropriate.' % (lo, hi, expr, co(k, 'sin %s' % harg)),
                  [['M1', 'uses part (a): tan %s = %s' % (harg, co(k, 'sin %s' % harg))],
                   ['A1', 'one correct value'],
                   ['A1', 'a second correct value'],
                   ['A1', 'x = %s only (sin %s = 0 must not be lost)' % (degs(ok), harg)]])]
        out.append(item(HENCE, 1850, NC_D, parts=parts, source='2021 Nov P1 Q10', tpl='mk156_tan_fraction',
                        expl='By (a), the left side is tan %s. So sin %s(1/cos %s - %s) = 0: sin %s = 0, or cos %s = %s. Dividing by sin %s loses roots. Answers: %s. Twin of 2021 Nov P1 Q10.' % (
                            harg, harg, harg, fr(k), harg, harg, fr(Q_(1, k)), harg, degs(ok))))
    return out


# ---------------------------------------------------------------- 2022 P1 Q14: p sin(x - α) = cos(x - β) gives tan x = surd, hence shifted
def f_compound_tan():
    out = []
    S = {30: (Q_(1, 2), sqrt(3) / 2), 45: (sqrt(2) / 2, sqrt(2) / 2), 60: (sqrt(3) / 2, Q_(1, 2))}   # (sin, cos)
    for p, al, be, mul, top in [(6, 60, 30, 2, 180), (4, 60, 30, 3, 120), (3, 60, 30, 3, 120), (5, 30, 60, 2, 180), (5, 60, 30, 2, 90)]:
        sa, ca = S[al]; sb, cb = S[be]
        Tv = simplify((cb + p * sa) / (p * ca - sb)); Tv = nsimplify(Tv)
        Tt = str(Tv).replace('sqrt(3)', '√3').replace('*', '')
        gam = al - be
        g = lambda t: p * np.sin(mul * t * D) - np.cos((mul * t + gam) * D)
        a0 = math.degrees(math.atan(float(Tv)))
        cand = [(a0 + 180 * n - al) / mul for n in range(-3, 8)]
        ans = sorted(set(round(v, 9) for v in cand if 0 <= v < top))
        check(g, 0, top, ans, hi_open=True)
        gt = ('cos(%sθ %s %d°)' % (mul, '+' if gam > 0 else '-', abs(gam)))
        q_ = NC_D
        parts = [('Given that\n%d sin(x - %d°) = cos(x - %d°)\nshow that\ntan x = %s' % (p, al, be, Tt),
                  [['M1', 'expands both sides with the addition formulae'],
                   ['A1', 'uses exact values of sin and cos of %d° and %d°' % (al, be)],
                   ['dM1', 'collects terms in sin x and cos x and divides by cos x'],
                   ['A1*', 'tan x = %s, cso' % Tt]]),
                 ('Hence or otherwise solve, for 0 ≤ θ < %d°,\n%d sin %dθ = %s\ngiving your answers to one decimal place.' % (top, p, mul, gt),
                  [['M1', 'spots x = %dθ + %d° so that tan(%dθ + %d°) = %s' % (mul, al, mul, al, Tt)],
                   ['A1', 'one correct value'],
                   ['dM1', 'solves for %dθ + %d° in the correct range' % (mul, al)],
                   ['A1', 'θ = %s only' % degs(ans)]])]
        out.append(item(RFORM, 1820, q_, parts=parts, source='2022 P1 Q14', tpl='mk156_compound_tan',
                        expl='Expand: %d(sin x cos %d° - cos x sin %d°) = cos x cos %d° + sin x sin %d°, so tan x = %s. In (b), put x = %dθ + %d°: then x - %d° = %dθ and x - %d° = %dθ %s %d°. So tan(%dθ + %d°) = %s, giving θ = %s. Twin of 2022 P1 Q14.' % (
                            p, al, al, be, be, Tt, mul, al, al, mul, be, mul, '+' if gam > 0 else '-', abs(gam), mul, al, Tt, degs(ans))))
    return out


# ---------------------------------------------------------------- 2022 P2 Q15: geometric series with trig terms
def f_geo_trig():
    out = []
    import math as _m
    for a, b, c, d, obt in [(8, 3, 2, 4, True), (16, 5, 6, 8, True), (8, 4, 4, 9, False), (8, 7, -6, 4, True), (8, 7, -2, 9, True)]:
        s = symbols('s')
        A2, B1, C0 = c * c, 2 * b * c - a * d, b * b
        g_ = _m.gcd(_m.gcd(A2, abs(B1)), C0)
        qd = poly_txt([(A2 // g_, 'sin^2 θ'), (B1 // g_, 'sin θ'), (C0 // g_, '')]) + ' = 0'
        rts = sorted(Poly(A2 * s ** 2 + B1 * s + C0, s).all_roots())
        assert Q_(1, 2) in rts
        th = 5 * pi / 6 if obt else pi / 6
        u1, u2, u3 = a * cos(th), b + c * sin(th), d * tan(th)
        assert simplify(u2 ** 2 - u1 * u3) == 0
        r = simplify(u2 / u1); assert abs(float(r)) < 1
        Sinf = nsimplify(simplify(u1 / (1 - r)))
        Sinf = simplify(expand(Sinf)); P_ = Sinf.coeff(sqrt(3)); R_ = simplify(Sinf - P_ * sqrt(3))
        assert R_.is_Rational and P_.is_Rational
        st = (fr(R_) + (' + ' if P_ > 0 else ' - ') + co(abs(P_), '√3')) if R_ != 0 else co(P_, '√3')
        other = [v for v in rts if v != Q_(1, 2)][0]
        cond = 'θ is obtuse' if obt else '0 < θ < π/2'
        q_ = NC_D + '\nThe first three terms of a geometric sequence are\n%s cos θ,   %d %s %s,   %s tan θ\nwhere θ is a constant.' % (a, b, '+' if c > 0 else '-', co(abs(c), 'sin θ'), d)
        parts = [('Show that\n%s' % qd,
                  [['M1', 'uses u2^2 = u1 u3 (or equal ratios)'],
                   ['M1', 'uses tan θ = sin θ/cos θ and cancels cos θ'],
                   ['A1*', 'expands and collects to %s' % qd]]),
                 ('Given that %s, find the exact value of θ, giving your answer in radians.' % cond,
                  [['M1', 'solves the quadratic: sin θ = 1/2 (sin θ = %s is impossible)' % fr(other)],
                   ['A1', 'θ = %s' % ('5π/6' if obt else 'π/6')]]),
                 ('Show that the sum to infinity of the series can be written in the form p + q√3, where p and q are rational numbers to be found.' if R_ != 0 else 'Find the exact value of the sum to infinity of the series.',
                  [['M1', 'finds the three terms: %s, %s, %s' % tuple(str(nsimplify(v)).replace('sqrt(3)', '√3').replace('*', '') for v in (u1, u2, u3))],
                   ['A1', 'r = %s' % str(nsimplify(r)).replace('sqrt(3)', '√3').replace('*', '')],
                   ['M1', 'uses S∞ = a/(1 - r) with |r| < 1'],
                   ['dM1', 'rationalises the denominator'],
                   ['A1', 'S∞ = %s' % st]])]
        out.append(item(QUAD, 1950, q_, parts=parts, source='2022 P2 Q15', tpl='mk156_geo_trig',
                        expl='Geometric means u2^2 = u1 u3: (%d %s %s)^2 = %d cos θ × %d tan θ = %d sin θ, which gives %s. So sin θ = 1/2 (the other root %s is more than 1), θ = %s. Then r = %s and S∞ = %s. Twin of 2022 P2 Q15.' % (
                            b, '+' if c > 0 else '-', co(abs(c), 'sin θ'), a, d, a * d, qd, fr(other), '5π/6' if obt else 'π/6', str(nsimplify(r)).replace('sqrt(3)', '√3').replace('*', ''), st)))
    return out


# ---------------------------------------------------------------- 2023 P2 Q14: show an equation becomes sin 2θ(A cos^2 θ + B cos θ + C) = 0, hence solve
def f_sin2_factor():
    out = []
    for p, q, lo in [(5, 13, 180), (6, 11, 0), (7, 10, -180), (9, 5, 540), (2, 5, 180)]:
        hi = lo + 180
        ex = lo + 90
        A, B, C = -q, p, q - p
        g = lambda t: 2 * np.tan(t * D) * (p * np.cos(t * D) + q * np.sin(t * D) ** 2) - p * np.sin(2 * t * D) * (1 + np.tan(t * D) ** 2)
        cv = Q_(p - q, q)
        a0 = math.degrees(math.acos(float(cv)))
        cand = [180 * n for n in range(-3, 6)] + [s * a0 + 360 * n for n in range(-2, 4) for s in (1, -1)]
        ans = sorted(set(round(v, 9) for v in cand if lo <= v <= hi and abs(v - ex) > 1e-9))
        check(g, lo, hi, ans, excl=[ex])
        Atxt = poly_txt([(A, 'cos^2 θ'), (B, 'cos θ'), (C, '')])
        q_ = NC_D
        parts = [('Show that the equation\n2 tan θ (%d cos θ + %d sin^2 θ) = %d sin 2θ (1 + tan^2 θ)\nmay be written as\nsin 2θ (A cos^2 θ + B cos θ + C) = 0\nwhere A, B and C are constants to be found.' % (p, q, p),
                  [['B1', 'uses 1 + tan^2 θ = sec^2 θ'],
                   ['M1', 'multiplies by cos^2 θ and uses 2 sin θ cos θ = sin 2θ and sin^2 θ = 1 - cos^2 θ'],
                   ['A1', 'sin 2θ (%s) = 0, so A = %d, B = %d, C = %d (or multiples)' % (Atxt, A, B, C)]]),
                 ('Hence, solve for %d° ≤ x ≤ %d°\n2 tan x (%d cos x + %d sin^2 x) = %d sin 2x (1 + tan^2 x)   x ≠ %d°' % (lo, hi, p, q, p, ex),
                  [['B1', 'sin 2x = 0 gives %s (x = %d° is excluded)' % (degs([v for v in ans if abs(v % 180) < 1e-9]), ex)],
                   ['M1', 'solves the quadratic: cos x = 1 or cos x = %s' % fr(cv)],
                   ['dM1', 'finds x in range from cos x = %s' % fr(cv)],
                   ['A1', 'x = %s only' % degs(ans)]])]
        out.append(item(QUAD, 1780, q_, parts=parts, source='2023 P2 Q14', tpl='mk156_sin2_factor',
                        expl='Multiply by cos^2 θ (since 1 + tan^2 θ = sec^2 θ): 2 sin θ cos θ(%d cos θ + %d sin^2 θ) = %d sin 2θ. Factor out sin 2θ and use sin^2 θ = 1 - cos^2 θ: sin 2θ(%s) = 0. The quadratic factorises as -(cos θ - 1)(%d cos θ + %d). In range: %s. Twin of 2023 P2 Q14.' % (
                            p, q, p, Atxt, q, q - p, degs(ans))))
    return out


# ---------------------------------------------------------------- 2024 P2 Q8: reciprocal trig proof then equation
def f_recip_proof():
    out = []
    V = [('1/(cosec θ - 1) + 1/(cosec θ + 1) ≡ 2 tan θ sec θ,   θ ≠ (90n)°, n ∈ ℤ', '1/(cosec 2x - 1) + 1/(cosec 2x + 1) = 3 cot 2x sec 2x', 0, 90,
          lambda t: 1 / (1 / np.sin(2 * t * D) - 1) + 1 / (1 / np.sin(2 * t * D) + 1) - 3 / np.tan(2 * t * D) / np.cos(2 * t * D), 'tan^2 2x = 3/2', ['M1', 'uses cosec^2 θ - 1 = cot^2 θ']),
         ('1/(sec θ - 1) + 1/(sec θ + 1) ≡ 2 cot θ cosec θ,   θ ≠ (90n)°, n ∈ ℤ', '1/(sec 2x - 1) + 1/(sec 2x + 1) = 8 tan 2x cosec 2x', 0, 90,
          lambda t: 1 / (1 / np.cos(2 * t * D) - 1) + 1 / (1 / np.cos(2 * t * D) + 1) - 8 * np.tan(2 * t * D) / np.sin(2 * t * D), 'tan^2 2x = 1/4', ['M1', 'uses sec^2 θ - 1 = tan^2 θ']),
         ('1/(1 - sin θ) + 1/(1 + sin θ) ≡ 2 sec^2 θ,   θ ≠ (180n + 90)°, n ∈ ℤ', '1/(1 - sin x) + 1/(1 + sin x) = 5 tan x + 2', 0, 360,
          lambda t: 1 / (1 - np.sin(t * D)) + 1 / (1 + np.sin(t * D)) - 5 * np.tan(t * D) - 2, 'tan x(2 tan x - 5) = 0', ['M1', 'uses 1 - sin^2 θ = cos^2 θ']),
         ('1/(cosec θ - 1) - 1/(cosec θ + 1) ≡ 2 tan^2 θ,   θ ≠ (90n)°, n ∈ ℤ', '1/(cosec 2x - 1) - 1/(cosec 2x + 1) = 3 sec 2x - 1', 0, 180,
          lambda t: 1 / (1 / np.sin(2 * t * D) - 1) - 1 / (1 / np.sin(2 * t * D) + 1) - 3 / np.cos(2 * t * D) + 1, '2 sec^2 2x - 3 sec 2x - 1 = 0', ['M1', 'uses cosec^2 θ - 1 = cot^2 θ']),
         ('1/(cosec θ - 1) + 1/(cosec θ + 1) ≡ 2 tan θ sec θ,   θ ≠ (90n)°, n ∈ ℤ', '1/(cosec 2x - 1) + 1/(cosec 2x + 1) = 4 sin 2x sec 2x', 0, 180,
          lambda t: 1 / (1 / np.sin(2 * t * D) - 1) + 1 / (1 / np.sin(2 * t * D) + 1) - 4 * np.sin(2 * t * D) / np.cos(2 * t * D), 'cos 2x = 1/2', ['M1', 'uses cosec^2 θ - 1 = cot^2 θ'])]
    for ident, eq, lo, hi, g, key, m2 in V:
        rs = roots(g, lo, hi, True, True)
        # drop points where the identity's domain fails (sin 2x = ±1 or 0 make cosec - 1 = 0 or undefined)
        step = 45 if '2x' in eq else 90
        rs = [r for r in rs if np.isfinite(g(np.array([r]))[0]) and (abs(r / step - round(r / step)) > 1e-7 or 'sin x)' in eq)]
        ans = sorted(round(r, 7) for r in rs)
        assert 1 <= len(ans) <= 4
        parts = [('Prove that\n%s' % ident,
                  [['M1', 'combines the fractions over a common denominator'], m2, ['A1*', 'cso']]),
                 ('Hence solve, for %d° < x < %d°,\n%s\nGive each answer, in degrees, to one decimal place.' % (lo, hi, eq),
                  [['M1', 'uses part (a) on the left side'],
                   ['M1', 'reaches %s' % key],
                   ['A1', 'one correct value'],
                   ['A1', 'x = %s only' % degs(ans)]])]
        out.append(item(HENCE, 1760, NC_D, parts=parts, source='2024 P2 Q8', tpl='mk156_recip_proof',
                        expl='Combine the fractions and use a Pythagorean identity to prove (a). In (b) the left side is the same expression in %s, so the equation becomes %s. Do not divide by a factor that can be zero. Answers: %s. Twin of 2024 P2 Q8.' % (
                            '2x' if '2x' in eq else 'x', key, degs(ans))))
    return out


# ---------------------------------------------------------------- 2025 P1 Q14: show an R-form identity, hence solve with sin 2θ
def f_rform_hence():
    out = []
    V = [('√3 sin(x + 60°) + cos(x + 60°) ≡ 2 cos x', lambda t: math.sqrt(3) * np.sin((t + 60) * D) + np.cos((t + 60) * D), 'cos', 2, 5, 0, 180, '0 ≤ θ < 180°'),
         ('sin(x - 60°) + √3 cos(x - 60°) ≡ 2 sin x', lambda t: np.sin((t - 60) * D) + math.sqrt(3) * np.cos((t - 60) * D), 'sin', 2, 3, 0, 360, '0 ≤ θ < 360°'),
         ('sin(x + 45°) + cos(x + 45°) ≡ √2 cos x', lambda t: np.sin((t + 45) * D) + np.cos((t + 45) * D), 'cos', math.sqrt(2), 2, 0, 180, '0 ≤ θ < 180°'),
         ('√3 sin(x - 30°) + cos(x - 30°) ≡ 2 sin x', lambda t: math.sqrt(3) * np.sin((t - 30) * D) + np.cos((t - 30) * D), 'sin', 2, 4, 0, 180, '0 ≤ θ < 180°'),
         ('cos(x - 60°) - √3 sin(x - 60°) ≡ 2 cos x', lambda t: np.cos((t - 60) * D) - math.sqrt(3) * np.sin((t - 60) * D), 'cos', 2, 3, 0, 360, '0 ≤ θ < 360°')]
    for ident, L, kind, R, k, lo, hi, rng in V:
        g = lambda t: L(t) - k * np.sin(2 * t * D)
        rs = roots(g, lo, hi, False, True)
        ans = sorted(round(r, 7) for r in rs)
        for v in ans:
            if abs(v - round(v)) < 1e-5: pass
        ans = [round(v) if abs(v - round(v)) < 1e-6 else v for v in ans]
        lhs = ident.split(' ≡ ')[0]
        rt = ident.split(' ≡ ')[1]
        if kind == 'cos':
            fac = 'cos θ = 0 or sin θ = %s' % ('1/%d' % k if R == 2 else '√2/4')
        else:
            fac = 'sin θ = 0 or cos θ = %s' % ('1/%d' % k)
        parts = [('Show that\n%s' % ident,
                  [['M1', 'expands both terms with the addition formulae'],
                   ['M1', 'uses exact values and collects terms'],
                   ['A1*', 'cso']]),
                 ('Hence solve, for %s,\n%s = %d sin 2θ\ngiving your answers to one decimal place, where appropriate.' % (rng, lhs.replace('x', 'θ'), k),
                  [['M1', 'uses part (a) and sin 2θ = 2 sin θ cos θ: %s = %d sin θ cos θ' % (rt.replace('x', 'θ'), 2 * k)],
                   ['dM1', 'factorises (does not divide): %s' % fac],
                   ['A1', 'the exact value(s) from the first factor'],
                   ['A1', 'θ = %s only' % degs(ans)]])]
        out.append(item(RFORM, 1720, NC_D, parts=parts, source='2025 P1 Q14', tpl='mk156_rform_hence',
                        expl='Expanding gives %s. Then %s = %d sin θ cos θ. Take everything to one side and factorise: %s. Dividing would lose a root. Answers: %s. Twin of 2025 P1 Q14.' % (
                            rt, rt.replace('x', 'θ'), 2 * k, fac, degs(ans))))
    return out


# ---------------------------------------------------------------- 2025 P2 Q13: sin(nx) = k has m solutions, deduce n, then count for a square
def f_count():
    out = []
    for fn, m, L in [('cos', 8, 3), ('sin', 4, 7), ('cos', 6, 4), ('sin', 10, 2), ('tan', 10, 2)]:
        n = m // 2 if fn != 'tan' else m // 2
        if fn == 'tan':
            per = math.pi / n; cnt = int(round(2 * L * math.pi / per))
            cond = 'k ≠ 0'
        else:
            per = 2 * math.pi / n; cnt = int(round(4 * L * math.pi / per))
            cond = '0 < |k| < 1'
        fnp = {'sin': np.sin, 'cos': np.cos, 'tan': np.tan}[fn]
        for k in (0.3, -0.6):
            assert len(roots(lambda t: fnp(n * t) - k, 0, 2 * math.pi, hi_open=True)) == m
            assert len(roots(lambda t: fnp(n * t) ** 2 - k * k, 0, L * math.pi, hi_open=True)) == cnt, (fn, m, L)
        Lt = '%dπ' % L
        q_ = 'Given that for all values of k, where %s, the equation\n%s(nx) = k   n ∈ ℕ\nhas exactly %d solutions in the interval 0 ≤ x < 2π' % (cond, fn, m)
        parts = [('deduce the value of n', [['B1', 'n = %d' % n]]),
                 ('deduce the number of solutions of the equation\n%s^2(nx) = k^2\nin the interval 0 ≤ x < %s, justifying your answer.' % (fn, Lt),
                  [['B1', 'gives %d' % cnt],
                   ['B1', 'justifies: %s(%dx) = k or %s(%dx) = -k, giving %d solutions in each interval of length %s, and there are %s such intervals in [0, %s)' % (
                       fn, n, fn, n, 4 if fn != 'tan' else 2, '2π/%d' % n if fn != 'tan' else 'π/%d' % n, fr(Q_(L * n, 2)) if fn != 'tan' else str(L * n), Lt)]])]
        out.append(item(COUNT, 1760, q_, parts=parts, source='2025 P2 Q13', tpl='mk156_count',
                        expl='%s(nx) = k has %d solutions in each period of length %s, so %d solutions in [0, 2π) gives n = %d. Squaring gives %s(%dx) = ±k: %d solutions per period, and [0, %s) holds %s periods, so %d solutions. Twin of 2025 P2 Q13.' % (
                            fn, 2 if fn != 'tan' else 1, '2π/n' if fn != 'tan' else 'π/n', m, n, fn, n, 4 if fn != 'tan' else 2, Lt, fr(Q_(L * n, 2)) if fn != 'tan' else str(L * n), cnt)))
    return out


# ---------------------------------------------------------------- 2026 P1 Q9: (cos θ ± sin θ)(cosec θ ∓ sec θ) ≡ k cot 2θ, hence a quadratic in cot 2x
def f_cot_quadratic():
    out = []
    V = [('(cos θ - sin θ)(cosec θ + sec θ)', 'k cot 2θ', 2, lambda t: (np.cos(t) - np.sin(t)) * (1 / np.sin(t) + 1 / np.cos(t)), '3', '2 cosec^2 2x', -90, 90),
         ('(cos θ + sin θ)(cosec θ - sec θ)', 'k cot 2θ', 2, lambda t: (np.cos(t) + np.sin(t)) * (1 / np.sin(t) - 1 / np.cos(t)), '3', '2 cosec^2 2x - 2', 0, 180),
         ('(cos θ + sin θ)(sec θ + cosec θ)', 'a + b cosec 2θ', None, lambda t: (np.cos(t) + np.sin(t)) * (1 / np.cos(t) + 1 / np.sin(t)), '', '5', 0, 180),
         ('(cos θ + sin θ)(cosec θ - sec θ)', 'k cot 2θ', 2, lambda t: (np.cos(t) + np.sin(t)) * (1 / np.sin(t) - 1 / np.cos(t)), '2', '3 tan 2x', 0, 180),
         ('(cos θ - sin θ)(cosec θ + sec θ)', 'k cot 2θ', 2, lambda t: (np.cos(t) - np.sin(t)) * (1 / np.sin(t) + 1 / np.cos(t)), '4', '3 cosec^2 2x - 2', 0, 90)]
    for lhs, form, kk, L, mult, rhs, lo, hi in V:
        rhs_f = {'2 cosec^2 2x': lambda t: 2 / np.sin(2 * t) ** 2, '2 cosec^2 2x - 2': lambda t: 2 / np.sin(2 * t) ** 2 - 2, '5': lambda t: 5 + 0 * t,
                 '3 tan 2x': lambda t: 3 * np.tan(2 * t), '3 cosec^2 2x - 2': lambda t: 3 / np.sin(2 * t) ** 2 - 2}[rhs]
        mv = float(mult) if mult else 1.0
        g = lambda t: mv * L(t * D) - rhs_f(t * D)
        rs = [r for r in roots(g, lo, hi, True, True) if abs(r / 90 - round(r / 90)) > 1e-7 and abs(r / 45 - round(r / 45)) > 1e-7 or (abs(r / 45 - round(r / 45)) < 1e-7 and abs(r / 90 - round(r / 90)) > 1e-7)]
        rs = [r for r in rs if abs(r / 90 - round(r / 90)) > 1e-7]
        ans = [round(r) if abs(r - round(r)) < 1e-6 else r for r in rs]
        assert 1 <= len(ans) <= 4
        eqb = '%s%s = %s' % (('%s' % mult) if mult else '', lhs.replace('θ', 'x'), rhs)
        if form == 'k cot 2θ':
            ia = '%s ≡ k cot 2θ,   θ ≠ (90n)°, n ∈ ℤ\nwhere k is an integer to be found.' % lhs
            a_end = ['A1', 'k = 2']
            key = {'2 cosec^2 2x': 'cot^2 2x - 3 cot 2x + 1 = 0', '2 cosec^2 2x - 2': 'cot 2x(cot 2x - 3) = 0', '3 tan 2x': 'tan^2 2x = 4/3',
                   '3 cosec^2 2x - 2': '3 cot^2 2x - 8 cot 2x + 1 = 0'}[rhs]
        else:
            ia = '%s ≡ a + b cosec 2θ,   θ ≠ (90n)°, n ∈ ℤ\nwhere a and b are integers to be found.' % lhs
            a_end = ['A1', 'a = 2, b = 2']
            key = 'cosec 2x = 3/2, so sin 2x = 2/3'
        parts = [('Show that\n%s' % ia,
                  [['M1', 'expands the brackets using cosec θ = 1/sin θ and sec θ = 1/cos θ'],
                   ['M1', 'combines over sin θ cos θ and uses a double angle formula'], a_end]),
                 ('Hence solve, for %d° < x < %d°, the equation\n%s\nGive each answer, in degrees, to one decimal place.' % (lo, hi, eqb),
                  [['M1', 'uses part (a)%s' % (' and cosec^2 2x = 1 + cot^2 2x' if 'cosec^2' in rhs else '')],
                   ['A1', key],
                   ['dM1', 'solves and finds 2x in (%d°, %d°)' % (2 * lo, 2 * hi)],
                   ['A1', 'one correct value'],
                   ['A1', 'x = %s only' % degs(ans)]])]
        out.append(item(QUAD, 1820, NC_D, parts=parts, source='2026 P1 Q9', tpl='mk156_cot_quadratic',
                        expl='Expanding gives cos θ/sin θ and sin θ/cos θ terms; over sin θ cos θ = (1/2) sin 2θ this is %s. In (b) use (a)%s to reach %s, then solve for 2x in (%d°, %d°) and halve: x = %s. Twin of 2026 P1 Q9.' % (
                            '2 cot 2θ' if form == 'k cot 2θ' else '2 + 2 cosec 2θ', ' and 1 + cot^2 = cosec^2' if 'cosec^2' in rhs else '', key, 2 * lo, 2 * hi, degs(ans))))
    return out


FAMILIES = [f_cubic_tan, f_two_eqs, f_identity_product, f_sin2_tan, f_frac_double, f_shifted_hence, f_tan_fraction, f_compound_tan,
            f_geo_trig, f_sin2_factor, f_recip_proof, f_rform_hence, f_count, f_cot_quadratic]
TPL_RATE = {'mk156_cubic_tan': 1760, 'mk156_two_eqs': 1700, 'mk156_identity_product': 1880, 'mk156_sin2_tan': 1760, 'mk156_frac_double': 1780,
            'mk156_shifted_hence': 1800, 'mk156_tan_fraction': 1850, 'mk156_compound_tan': 1820, 'mk156_geo_trig': 1950, 'mk156_sin2_factor': 1780,
            'mk156_recip_proof': 1760, 'mk156_rform_hence': 1720, 'mk156_count': 1760, 'mk156_cot_quadratic': 1820}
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
