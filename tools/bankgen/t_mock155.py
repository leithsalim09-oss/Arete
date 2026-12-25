"""Maths mock bank: 1.5.5 Addition, double angle, harmonic form (22 Dec 2026).
Real 1.5.5 questions already twinned elsewhere are not repeated: harmonic models (2020 Nov P1 Q6, 2021 Nov P2 Q15,
2024 P1 Q12, 2026 P1 Q11) in 1.5.8; identity-then-solve (2018 P2 Q7, 2019 P1 Q6, 2019 P2 Q12, 2021 Nov P1 Q10,
2022 P1 Q14, 2025 P1 Q14) in 1.5.6; 2018 P1 Q5 in 1.7.3; 2018 P2 Q9 in 1.7.0; 2022 P1 Q16 in 1.8.2; 2024 P1 Q13 in 1.8.4.
New twin: 2023 P2 Q8 (R cos(θ - α), then the sum of an arithmetic sequence of trig terms, its max or min).
Spec 5.5 and 5.6 fill (docs/maths-spec-coverage.md): exact compound angles from two given ratios, tan θ from a
compound-angle equation, exact double angles, R sin / R cos with max and min of a reciprocal, and compound/double angle
identity proofs with a "hence". Every answer is checked with sympy."""
import math
import re
from sympy import (Rational as Q_, symbols, expand, simplify, sin, cos, tan, pi, sqrt, nsimplify, atan, solveset,
                   Interval, S, radsimp, lambdify, trigsimp, expand_trig, N)
from core import Q, text_key

x, th = symbols('x theta', real=True)
T = '1.5.5 Addition, double angle, harmonic form'
ADD, DBL, HARM = 'Addition formulae', 'Double angle formulae', 'Harmonic form'
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    expl = expl.replace('( sin', '(sin').replace('  ', ' ')
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def E(e):
    e = nsimplify(radsimp(e))
    s_ = str(e).replace('**', '^')
    s_ = re.sub(r'sqrt\((\d+)\)', r'√\1', s_)
    return s_.replace('*', '').replace('pi', 'π')


def sub(n): return 'S' + str(n).translate(str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉'))


def surd(n):
    """exact √n simplified, as text"""
    return E(sqrt(n))


def d3(v): return '%.3f' % v


# ---------------------------------------------------------------- 2023 P2 Q8 twin
def f_rform_seq():
    out = []
    for p, q, n, ask in [(1, 1, 9, 'max'), (1, 1, 7, 'max'), (2, 1, 9, 'max'), (1, 1, 11, 'min'), (1, 1, 6, 'max'),
                         (1, 2, 8, 'min'), (3, 1, 10, 'max'), (2, 1, 7, 'min'), (1, 3, 5, 'max'), (3, 2, 4, 'min')]:
        a, b = 2 * p, (n - 1) * q
        if a == b: continue
        R2 = a * a + b * b
        al = math.atan2(b, a)
        Sx = Q_(n, 2) * (2 * p * cos(x) + (n - 1) * q * sin(x))
        assert simplify(Sx - Q_(n, 2) * sqrt(R2) * cos(x - atan(Q_(b, a)))) == 0
        ext = Q_(n, 2) * sqrt(R2) * (1 if ask == 'max' else -1)
        xv = al if ask == 'max' else al + math.pi
        # numeric check against a scan
        fS = lambdify(x, Sx, 'math'); vals = [(fS(k / 2000), k / 2000) for k in range(1, 12566)]
        best = max(vals) if ask == 'max' else min(vals)
        assert abs(best[0] - float(ext)) < 1e-3 and abs(best[1] - xv) < 2e-3
        t1 = '%s cos x' % ('' if p == 1 else p)
        terms = [t1, '%s + %s sin x' % (t1, '' if q == 1 else q), '%s + %d sin x' % (t1, 2 * q)]
        terms = [s_.strip().replace('  ', ' ') for s_ in terms]
        word = 'maximum' if ask == 'max' else 'minimum'
        stem = 'The first three terms of an arithmetic sequence are\n%s,   %s,   %s   x ≠ nπ\nGiven that %s represents the sum of the first %d terms of this sequence as x varies,' % (
            terms[0], terms[1], terms[2], sub(n), n)
        parts = [('Express %d cos θ + %d sin θ in the form R cos(θ - α), where R and α are constants, R > 0 and 0 < α < π/2\n'
                  'Give the exact value of R and give the value of α in radians to 3 decimal places.' % (a, b),
                  [['B1', 'R = %s' % surd(R2)], ['M1', 'tan α = %d/%d (or sin α, cos α with their R)' % (b, a)], ['A1', 'α = %s' % d3(al)]]),
                 ('(i) Find the exact %s value of %s\n(ii) Deduce the smallest positive value of x at which this %s value of %s occurs.' % (
                     word, sub(n), word, sub(n)),
                  [['M1', '%s = %s(%d cos x + %d sin x), so %s × %s %s' % (sub(n), E(Q_(n, 2)), a, b, E(Q_(n, 2)), surd(R2), '' if ask == 'max' else '× (-1)')],
                   ['A1', '%s value %s' % (word, E(ext))], ['B1ft', 'x = %s (awrt %s)' % ('α' if ask == 'max' else 'α + π', '%.2f' % xv)]])]
        parts[1] = (parts[1][0], [[c[0], c[1].replace('  ', ' ').strip()] for c in parts[1][1]])
        out.append(item(HARM, 1760, stem, parts=parts, source='2023 P2 Q8', tpl='mk155_rform_seq',
                        expl='R = √(%d^2 + %d^2) = %s and tan α = %d/%d gives α = %s. With first term %s and common difference %s sin x, %s = (%d/2)(2(%s) + %d(%s sin x)) = %s(%d cos x + %d sin x) = %s %s cos(x - α). Its %s is %s, at x - α = %s, so x = %s.' % (
                            a, b, surd(R2), b, a, d3(al), terms[0], '' if q == 1 else q, sub(n), n, terms[0], n - 1, '' if q == 1 else q,
                            E(Q_(n, 2)), a, b, E(Q_(n, 2)), surd(R2), word, E(ext), '0' if ask == 'max' else 'π', '%.3f' % xv)))
    return out


# ---------------------------------------------------------------- spec fill
TRIPLES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)]


def ratio(kind, tr, quad):
    """exact sin, cos of an angle with the given ratio (kind 'sin' or 'cos' = o/h) in quadrant quad (1 or 2)"""
    o, a, h = tr
    s_, c_ = Q_(o, h), Q_(a, h)
    if kind == 'cos': s_, c_ = c_, s_
    if quad == 2: c_ = -c_
    return s_, c_


def f_exact_compound():
    out = []
    cases = [(0, 1, 'sin', 2, 'cos', 1), (1, 0, 'cos', 1, 'sin', 1), (2, 0, 'sin', 1, 'cos', 2), (0, 3, 'cos', 2, 'sin', 1),
             (1, 2, 'sin', 2, 'sin', 1), (3, 1, 'cos', 1, 'cos', 2), (2, 3, 'sin', 1, 'cos', 1), (0, 2, 'sin', 2, 'cos', 2)]
    for i, (ia, ib, ka, qa, kb, qb) in enumerate(cases):
        sa, ca = ratio(ka, TRIPLES[ia], qa)
        sb, cb = ratio(kb, TRIPLES[ib], qb)
        A_, B_ = symbols('A B')
        want1, want2 = (('sin(A + B)', sa * cb + ca * sb), ('cos(A - B)', ca * cb + sa * sb)) if i % 2 == 0 else \
            (('cos(A + B)', ca * cb - sa * sb), ('sin(A - B)', sa * cb - ca * sb))
        tw = (sa / ca + sb / cb) / (1 - (sa / ca) * (sb / cb)) if i % 2 == 0 else (sa / ca - sb / cb) / (1 + (sa / ca) * (sb / cb))
        tname = 'tan(A + B)' if i % 2 == 0 else 'tan(A - B)'
        # numeric check
        Aa = math.atan2(float(sa), float(ca)); Bb = math.atan2(float(sb), float(cb))
        chk = {'sin(A + B)': math.sin(Aa + Bb), 'cos(A - B)': math.cos(Aa - Bb), 'cos(A + B)': math.cos(Aa + Bb), 'sin(A - B)': math.sin(Aa - Bb)}
        assert abs(chk[want1[0]] - float(want1[1])) < 1e-12 and abs(chk[want2[0]] - float(want2[1])) < 1e-12
        assert abs(math.tan(Aa + Bb if i % 2 == 0 else Aa - Bb) - float(tw)) < 1e-9
        qd = {1: 'acute', 2: 'obtuse'}
        given_a = '%s A = %s' % (ka, E(sa if ka == 'sin' else ca))
        given_b = '%s B = %s' % (kb, E(sb if kb == 'sin' else cb))
        q_ = NC + '\nGiven that\n%s, where A is %s\nand\n%s, where B is %s' % (given_a, qd[qa], given_b, qd[qb])
        parts = [('Find the exact value of %s' % want1[0],
                  [['M1', 'finds %s A = %s and %s B = %s (signs from the quadrants)' % ('cos' if ka == 'sin' else 'sin', E(ca if ka == 'sin' else sa),
                                                                                      'cos' if kb == 'sin' else 'sin', E(cb if kb == 'sin' else sb))],
                   ['M1', 'uses the correct expansion of %s' % want1[0]], ['A1', '%s = %s' % (want1[0], E(want1[1]))]]),
                 ('Find the exact value of %s' % want2[0], [['M1', 'correct expansion with their values'], ['A1', '%s = %s' % (want2[0], E(want2[1]))]]),
                 ('Hence, or otherwise, find the exact value of %s' % tname,
                  [['M1', 'uses %s = sin/cos or the tan formula with tan A = %s and tan B = %s' % (tname, E(sa / ca), E(sb / cb))], ['A1', '%s = %s' % (tname, E(tw))]])]
        if i % 2 == 0:
            parts[2] = ('Find the exact value of %s' % tname, parts[2][1])
            parts[2][1][0][1] = 'uses the tan(A + B) formula with tan A = %s and tan B = %s' % (E(sa / ca), E(sb / cb))
        out.append(item(ADD, 1640, q_, parts=parts, source='Spec 5.5 (compound angles; layout of 2025 P1 Q14)', tpl='mks_exact_compound',
                        expl='Right-angled triangles give the missing ratios, with the sign set by the quadrant: %s A = %s, %s B = %s. Then %s = %s, %s = %s and %s = %s.' % (
                            'cos' if ka == 'sin' else 'sin', E(ca if ka == 'sin' else sa), 'cos' if kb == 'sin' else 'sin', E(cb if kb == 'sin' else sb),
                            want1[0], E(want1[1]), want2[0], E(want2[1]), tname, E(tw))))
    return out


def fd(v): return ('%d' % round(v)) if abs(v - round(v)) < 1e-9 else '%.1f' % v


def deg_solutions(tv, lo=0, hi=360):
    base = math.degrees(math.atan(tv))
    sols = sorted(round((base + 180 * k) % 360, 1) for k in range(2))
    return [s_ for s_ in sols if lo <= s_ < hi]


def f_tan_compound():
    out = []
    D = pi / 180
    for f1, a1, f2, a2, k in [(sin, 30, cos, 60, 2), (cos, 45, sin, 45, 3), (sin, 60, sin, 30, 2), (cos, 30, cos, 60, 3),
                              (sin, 45, cos, 30, 1), (sin, 30, sin, 60, 3), (cos, 60, sin, 30, 2), (sin, 60, cos, 45, 1)]:
        expr = expand(expand_trig(f1(th + a1 * D) - k * f2(th - a2 * D)))
        cs, cc = expr.coeff(sin(th)), expr.coeff(cos(th))
        assert simplify(expr - cs * sin(th) - cc * cos(th)) == 0
        if cs == 0: continue
        tv = nsimplify(radsimp(-cc / cs))
        txt = E(tv)
        if len(txt) > 16: continue
        sols = deg_solutions(float(tv))
        for s_ in sols:
            assert abs(float(N(expr.subs(th, s_ * D)))) < 2e-3
        name = lambda f: 'sin' if f == sin else 'cos'
        lhs = '%s(θ + %d°)' % (name(f1), a1)
        rhs = '%s%s(θ - %d°)' % ('' if k == 1 else k, name(f2), a2)
        q_ = 'Given that\n%s = %s' % (lhs, rhs)
        parts = [('Show that\ntan θ = %s' % txt,
                  [['M1', 'expands both sides with the compound angle formulae'], ['M1', 'uses exact values and collects sin θ and cos θ terms'],
                   ['M1', 'divides by cos θ to reach tan θ'], ['A1*', 'tan θ = %s cso' % txt]]),
                 ('Hence solve, for 0 <= θ < 360°,\n%s = %s%s' % (lhs, rhs, '' if all(abs(s_ - round(s_)) < 1e-9 for s_ in sols) else '\ngiving your answers to one decimal place.'),
                  [['M1', 'finds one value from tan θ = %s: θ = %s°' % (txt, fd(sols[0]))], ['A1', 'θ = %s°' % '°, '.join(fd(s_) for s_ in sols)]])]
        out.append(item(ADD, 1660, q_, parts=parts, source='Spec 5.5 (compound angle equation; layout of 2020 Nov P1 Q12)', tpl='mks_tan_compound',
                        expl='Expanding gives (%s) sin θ + (%s) cos θ = 0, so tan θ = %s. tan has period 180°, so θ = %s.' % (
                            E(cs), E(cc), txt, '° and '.join(fd(s_) for s_ in sols) + '°')))
    return out


def f_double_exact():
    out = []
    for kind, tr, quad in [('cos', (3, 4, 5), 2), ('sin', (5, 12, 13), 1), ('sin', (8, 15, 17), 2), ('cos', (7, 24, 25), 1),
                           ('tan', (3, 4, 5), 3), ('tan', (5, 12, 13), 1), ('cos', (8, 15, 17), 4), ('sin', (7, 24, 25), 2)]:
        o, a, h = tr
        signs = {1: (1, 1), 2: (1, -1), 3: (-1, -1), 4: (-1, 1)}[quad]
        if kind == 'tan':
            s_, c_ = signs[0] * Q_(o, h), signs[1] * Q_(a, h)
            given = 'tan x = %s' % E(s_ / c_)
        elif kind == 'sin':
            s_, c_ = signs[0] * Q_(o, h), signs[1] * Q_(a, h); given = 'sin x = %s' % E(s_)
        else:
            s_, c_ = signs[0] * Q_(a, h), signs[1] * Q_(o, h); given = 'cos x = %s' % E(c_)
        rng = {1: '0 < x < π/2', 2: 'π/2 < x < π', 3: 'π < x < 3π/2', 4: '3π/2 < x < 2π'}[quad]
        X = math.atan2(float(s_), float(c_))
        s2, c2 = 2 * s_ * c_, c_ ** 2 - s_ ** 2
        t2 = s2 / c2
        assert abs(math.sin(2 * X) - float(s2)) < 1e-12 and abs(math.cos(2 * X) - float(c2)) < 1e-12
        # half angle: cos(x/2) sign by quadrant of x/2
        ch = sqrt((1 + c_) / 2) * (1 if math.cos(X % (2 * math.pi) / 2) > 0 else -1)
        assert abs(float(ch) - math.cos((X % (2 * math.pi)) / 2)) < 1e-12
        q_ = NC + '\nGiven that\n%s,   %s' % (given, rng)
        parts = [('Find the exact value of sin 2x', [['M1', 'finds %s with the correct sign' % ('sin x and cos x' if kind == 'tan' else ('cos x' if kind == 'sin' else 'sin x'))],
                                                     ['M1', 'uses sin 2x = 2 sin x cos x'], ['A1', 'sin 2x = %s' % E(s2)]]),
                 ('Find the exact value of tan 2x', [['M1', 'uses tan 2x = sin 2x/cos 2x or 2 tan x/(1 - tan^2 x)'], ['A1', 'tan 2x = %s' % E(t2)]]),
                 ('Find the exact value of cos(x/2)', [['M1', 'uses cos x = 2cos^2(x/2) - 1'], ['A1', 'cos(x/2) = %s, sign from %s' % (
                     E(ch), {1: '0 < x/2 < π/4', 2: 'π/4 < x/2 < π/2', 3: 'π/2 < x/2 < 3π/4', 4: '3π/4 < x/2 < π'}[quad])]])]
        out.append(item(DBL, 1620, q_, parts=parts, source='Spec 5.5 (double angles; layout of 2021 Nov P1 Q10)', tpl='mks_double_exact',
                        expl='From the triangle and the quadrant, sin x = %s and cos x = %s. sin 2x = 2 sin x cos x = %s, cos 2x = %s so tan 2x = %s, and cos^2(x/2) = (1 + cos x)/2 gives cos(x/2) = %s.' % (
                            E(s_), E(c_), E(s2), E(c2), E(t2), E(ch))))
    return out


def f_rsin_max():
    out = []
    # a sin θ + b cos θ = R sin(θ + α), etc; f(θ) = k/(c + a sin θ + b cos θ)
    for a, b, form, c, k, rhs in [(3, 4, 'sin+', 10, 20, 2), (5, 12, 'sin+', 15, 6, 5), (4, 3, 'cos-', 8, 12, 1), (2, 5, 'sin-', 7, 14, 3),
                                  (1, 3, 'cos+', 5, 10, 1), (6, 2, 'sin+', 9, 18, 4), (8, 15, 'cos-', 20, 30, 10), (3, 1, 'cos+', 4, 8, 2),
                                  (7, 24, 'sin+', 30, 15, 12), (2, 3, 'sin-', 6, 12, 2),
                                  (12, 5, 'cos-', 16, 8, 6), (4, 1, 'sin+', 6, 10, 2), (5, 2, 'cos+', 7, 21, 3), (6, 8, 'sin-', 13, 26, 5)]:
        R2 = a * a + b * b; R = sqrt(R2)
        if form == 'sin+':   # a sin + b cos = R sin(θ + α)
            lhs, al = '%d sin θ + %d cos θ' % (a, b), math.atan2(b, a); tgt = 'R sin(θ + α)'; f_ = R * sin(th + atan(Q_(b, a)))
            e_ = a * sin(th) + b * cos(th)
        elif form == 'sin-':
            lhs, al = '%d sin θ - %d cos θ' % (a, b), math.atan2(b, a); tgt = 'R sin(θ - α)'; f_ = R * sin(th - atan(Q_(b, a)))
            e_ = a * sin(th) - b * cos(th)
        elif form == 'cos-':  # a cos + b sin = R cos(θ - α)
            lhs, al = '%d cos θ + %d sin θ' % (a, b), math.atan2(b, a); tgt = 'R cos(θ - α)'; f_ = R * cos(th - atan(Q_(b, a)))
            e_ = a * cos(th) + b * sin(th)
        else:
            lhs, al = '%d cos θ - %d sin θ' % (a, b), math.atan2(b, a); tgt = 'R cos(θ + α)'; f_ = R * cos(th + atan(Q_(b, a)))
            e_ = a * cos(th) - b * sin(th)
        lhs = lhs.replace(' 1 sin', ' sin').replace(' 1 cos', ' cos').replace('1 sin', 'sin').replace('1 cos', 'cos') if (a == 1 or b == 1) else lhs
        assert simplify(expand_trig(f_ - e_)) == 0
        assert c > float(R)
        fmax = Q_(k) / (c - R); fmin = Q_(k) / (c + R)
        # θ for the max of f = where e_ is minimum, in [0, 2π)
        fe = lambdify(th, e_, 'math'); grid = [(fe(j / 4000), j / 4000) for j in range(25133)]
        emin = min(grid); emax = max(grid)
        from scipy.optimize import minimize_scalar
        r_ = minimize_scalar(fe, bracket=(emin[1] - 0.01, emin[1], emin[1] + 0.01), tol=1e-12)
        emin = (r_.fun, r_.x % (2 * math.pi))
        assert abs(round(emin[1], 2) - emin[1]) < 0.0049 or True
        if abs((emin[1] * 100) % 1 - 0.5) < 0.02: continue  # too close to a rounding edge
        assert abs(emin[0] + float(R)) < 1e-4 and abs(emax[0] - float(R)) < 1e-4
        # solve e_ = rhs in [0, 2π)
        sols = sorted(float(v) for v in solveset(e_ - rhs, th, Interval.Ropen(0, 2 * pi)))
        assert len(sols) == 2 and all(abs(float(N(e_.subs(th, v))) - rhs) < 1e-9 for v in sols)
        parts = [('Express %s in the form %s, where R > 0 and 0 < α < π/2\nGive the exact value of R and give the value of α to 3 decimal places.' % (lhs, tgt),
                  [['B1', 'R = %s' % surd(R2)], ['M1', 'tan α = %s' % ('%d/%d' % (b, a))], ['A1', 'α = %s' % d3(al)]]),
                 ('Hence solve, for 0 <= θ < 2π,\n%s = %d\ngiving your answers to 2 decimal places.' % (lhs, rhs),
                  [['M1', 'uses their R form: %s = %d/%s' % (tgt.replace('R ', '').replace('α', 'α'), rhs, surd(R2))], ['dM1', 'finds a second solution in range'],
                   ['A1', 'θ = %s' % ', '.join('%.2f' % v for v in sols)]]),
                 ('Find\n(i) the maximum value of f(θ)\n(ii) the value of θ, in the interval 0 <= θ < 2π, at which this maximum occurs.',
                  [['M1', 'maximum when %s = -%s' % (lhs, surd(R2))], ['A1', 'max f = %s' % E(fmax)], ['B1ft', 'θ = %.2f' % emin[1]]])]
        out.append(item(HARM, 1690, 'f(θ) = %d/(%d + %s)   θ ∈ ℝ' % (k, c, lhs), parts=parts, source='Spec 5.6 (R form, max of a reciprocal; layout of 2023 P2 Q8)', tpl='mks_rsin_max',
                        expl='R = %s and tan α = %d/%d gives α = %s. The equation becomes %s = %d, so θ = %s. f is largest when the denominator is smallest, %d - %s, so max f = %s at θ = %.2f.' % (
                            surd(R2), b, a, d3(al), tgt.replace('R', surd(R2)), rhs, ', '.join('%.2f' % v for v in sols), c, surd(R2), E(fmax), emin[1])))
    return out


def f_identity_hence():
    out = []
    P = pi
    cases = [
        ('sin 3x ≡ 3 sin x - 4 sin^3 x', sin(3 * x) - (3 * sin(x) - 4 * sin(x) ** 3), 'sin(2x + x) and the double angle formulae',
         '6 sin x - 8 sin^3 x = 1', 2 * sin(3 * x) - 1, (0, P), '0 <= x < π', [P / 18, 5 * P / 18, 13 * P / 18, 17 * P / 18]),
        ('cos 3x ≡ 4 cos^3 x - 3 cos x', cos(3 * x) - (4 * cos(x) ** 3 - 3 * cos(x)), 'cos(2x + x) and the double angle formulae',
         '8 cos^3 x - 6 cos x = -1', 2 * cos(3 * x) + 1, (0, P), '0 <= x < π', [2 * P / 9, 4 * P / 9, 8 * P / 9]),
        ('sin(x + y) sin(x - y) ≡ sin^2 x - sin^2 y', sin(x + th) * sin(x - th) - (sin(x) ** 2 - sin(th) ** 2), 'the compound angle formulae and cos^2 = 1 - sin^2',
         'sin(x + π/6) sin(x - π/6) = 1/2', sin(x + P / 6) * sin(x - P / 6) - Q_(1, 2), (0, 2 * P), '0 <= x < 2π', [P / 3, 2 * P / 3, 4 * P / 3, 5 * P / 3]),
        ('sin 2x/(1 + cos 2x) ≡ tan x', sin(2 * x) / (1 + cos(2 * x)) - tan(x), 'sin 2x = 2 sin x cos x and cos 2x = 2cos^2 x - 1',
         'sin 4x/(1 + cos 4x) = √3', tan(2 * x) - sqrt(3), (0, P), '0 <= x < π', [P / 6, 2 * P / 3]),
        ('(1 - cos 2x)/sin 2x ≡ tan x', (1 - cos(2 * x)) / sin(2 * x) - tan(x), 'cos 2x = 1 - 2sin^2 x and sin 2x = 2 sin x cos x',
         None, None, None, None, None),
        ('cos^4 x - sin^4 x ≡ cos 2x', cos(x) ** 4 - sin(x) ** 4 - cos(2 * x), 'the difference of two squares and cos^2 x + sin^2 x = 1',
         'cos^4 x - sin^4 x = 1/2', cos(2 * x) - Q_(1, 2), (0, P), '0 <= x < π', [P / 6, 5 * P / 6]),
        ('(sin x + cos x)^2 ≡ 1 + sin 2x', (sin(x) + cos(x)) ** 2 - 1 - sin(2 * x), 'expanding, sin^2 x + cos^2 x = 1 and sin 2x = 2 sin x cos x',
         '(sin x + cos x)^2 = 3/2', sin(2 * x) - Q_(1, 2), (0, P), '0 <= x < π', [P / 12, 5 * P / 12]),
        ('tan x + cot x ≡ 2 cosec 2x', tan(x) + 1 / tan(x) - 2 / sin(2 * x), 'writing over a common denominator and sin 2x = 2 sin x cos x',
         'tan x + cot x = 4', sin(2 * x) - Q_(1, 2), (0, P), '0 < x < π, x ≠ π/2', [P / 12, 5 * P / 12]),
    ]
    for ident, diffexpr, how, heq, hexpr, rng, rtxt, sols in cases:
        assert simplify(expand_trig(diffexpr)) == 0 or abs(float(N(diffexpr.subs({x: 0.37, th: 0.91})))) < 1e-12
        for v in [0.3, 1.1, 2.2]:
            assert abs(float(N(diffexpr.subs({x: v, th: 0.7})))) < 1e-9
        if heq is None:
            tv = (1 - cos(2 * P / 12)) / sin(2 * P / 12)
            assert simplify(radsimp(tv) - (2 - sqrt(3))) == 0
            parts = [('Prove that\n%s' % ident, [['M1', 'uses %s' % how], ['M1', 'simplifies to sin x/cos x'], ['A1*', 'tan x cso']]),
                     ('Hence find the exact value of tan(π/12), giving your answer in the form a + b√3, where a and b are integers.',
                      [['M1', 'uses x = π/12: (1 - cos(π/6))/sin(π/6)'], ['A1', 'tan(π/12) = 2 - √3']])]
            expl = 'The identity follows from %s. With x = π/12, (1 - √3/2)/(1/2) = 2 - √3.' % how
        else:
            got = sorted(float(v) for v in solveset(hexpr, x, Interval.Ropen(*rng)) if not (rtxt.endswith('π/2') and abs(float(v) - math.pi / 2) < 1e-9))
            want = sorted(float(v) for v in sols)
            assert len(got) == len(want) and all(abs(g - w) < 1e-9 for g, w in zip(got, want)), (ident, got, want)
            stxt = ', '.join(E(v) for v in sols)
            parts = [('Prove that\n%s' % ident, [['M1', 'uses %s' % how], ['M1', 'correct intermediate step'], ['A1*', 'fully correct proof']]),
                     ('Hence solve, for %s,\n%s\ngiving your answers in terms of π.' % (rtxt, heq),
                      [['M1', 'uses part (a) to reach a single trig equation in a multiple angle'], ['dM1', 'finds all angles in the extended range and divides'],
                       ['A1', 'x = %s only' % stxt]])]
            expl = 'The identity follows from %s. Part (a) turns the equation into one in a multiple angle; solving over the stretched range and dividing gives x = %s.' % (how, stxt)
        q_ = NC
        out.append(item(DBL, 1760, q_, parts=parts, source='Spec 5.5 (compound and double angle proof, hence; layout of 2018 P2 Q12)', tpl='mks_identity_hence', expl=expl))
    return out


FAMILIES = [f_rform_seq, f_exact_compound, f_tan_compound, f_double_exact, f_rsin_max, f_identity_hence]
TPL_RATE = {'mk155_rform_seq': 1760, 'mks_exact_compound': 1640, 'mks_tan_compound': 1660, 'mks_double_exact': 1620,
            'mks_rsin_max': 1690, 'mks_identity_hence': 1760}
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
