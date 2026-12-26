"""Grade fill 1 (26 Dec 2026): A* and A questions on February mock topics that had none, or one kind only.
Pure topics 1.7.2, 1.5.5, 1.5.7, 1.5.8 and 1.3.1. `source` names the real question whose shape is followed, or the spec
points when no real question has that exact shape. Every answer is computed and checked a second way."""
import math
from math import sin, cos, tan, pi as PI, radians, degrees
from sympy import Rational as R_, sqrt, symbols, expand, simplify, Poly, nsimplify, factor, S, solve
from fillkit import Fill, NC, NG, quad, near, dp, sf, wk, br, sd, P, degs, rads, roots_of, same, fr, pfr, poly_txt, E, pline, sgnum
import svgfig

F = Fill(); RATE = F.RATE; register = F.register
x, k = symbols('x k', real=True)

# ================================================================ 1.7.2 Applications
cyl = F.kind('1.7.2 Applications', 'Optimisation', 'fa_cyl_sphere', 1860, '2019 P2 Q13')
@F.fam
def f_cyl():
    out = []
    for R, thing in [(6, 'A solid wooden cylinder'), (3, 'A solid metal cylinder'), (9, 'A solid glass cylinder'), (12, 'A solid plastic cylinder'), (15, 'A solid stone cylinder')]:
        V = lambda h: PI * (R * R * h - h ** 3 / 4)
        h = 2 * R / sqrt(3); Vm = 4 * R ** 3 / (3 * sqrt(3))
        near(V(float(h)), PI * float(Vm)); assert V(float(h)) > max(V(float(h) * .99), V(float(h) * 1.01))
        q = '%s is cut from a sphere of radius %d cm.\nThe cylinder has height h cm and base radius r cm.\nThe circular edges of both ends of the cylinder lie on the surface of the sphere.' % (thing, R)
        parts = [('Show that the volume, V cm^3, of the cylinder is given by\nV = π(%dh - (1/4)h^3)' % (R * R),
                  [['M1', 'uses Pythagoras with the centre of the sphere half way up the cylinder: r^2 + (h/2)^2 = %d' % (R * R)], ['M1', 'substitutes r^2 = %d - h^2/4 into V = πr^2h' % (R * R)], ['A1*', 'V = π(%dh - (1/4)h^3) with no errors seen' % (R * R)]]),
                 ('Given that h can vary, use calculus to find the exact maximum value of V.\nYou must justify that the value is a maximum.',
                  [['M1', 'dV/dh = π(%d - (3/4)h^2)' % (R * R)], ['dM1', 'sets dV/dh = 0: h^2 = %d' % (R_(4 * R * R, 3))], ['A1', 'h = %s (h > 0)' % sd(h)],
                   ['B1', 'd^2V/dh^2 = -(3/2)πh, which is negative when h = %s, so V is a maximum' % sd(h)],
                   ['ddM1', 'substitutes h = %s into V: π(%d × %s - (1/4) × %s)' % (sd(h), R * R, sd(h), sd(h ** 3))], ['A1', 'V = %sπ' % sd(Vm)]]),
                 ('Hence show that at least 42% of the sphere is always wasted when a cylinder is cut from it in this way.',
                  [['M1', 'compares with the volume of the sphere: %sπ ÷ ((4/3)π × %d^3) = 1/√3' % (sd(Vm), R)], ['A1', '1/√3 = 0.577..., so the cylinder is never more than 57.8% of the sphere, and at least 42.2% is wasted, which is at least 42%']])]
        out.append(cyl(q, parts, 'Draw the cross-section through the centre: a rectangle h by 2r with diagonal 2 × %d. That one right-angled triangle gives r^2 in terms of h, and V then has a single variable. In part (c) the π and the %d cancel, so the answer is the same for every sphere.' % (R, R)))
    return out

cone = F.kind('1.7.2 Applications', 'Optimisation', 'fa_cone_sphere', 1945, '2022 P1 Q15')
@F.fam
def f_cone():
    out = []
    for R in (3, 6, 9, 12, 15):
        V = lambda h: PI / 3 * (2 * R * h * h - h ** 3)
        h = R_(4 * R, 3); Vm = R_(32 * R ** 3, 81); near(V(float(h)), PI * float(Vm)); assert V(float(h)) > V(float(h) + .01)
        q = 'A right circular cone fits exactly inside a hollow sphere of radius %d cm.\nThe vertex of the cone and every point on the circumference of its base touch the sphere.\nThe cone has height h cm, where h > %d, and base radius r cm.\n[The volume V of a cone with base radius r and height h is given by V = (1/3)πr^2h]' % (R, R)
        parts = [('Given that h can vary, use algebraic differentiation to find the exact maximum volume of the cone.\nYou should prove that your value is a maximum.',
                  [['M1', 'the centre of the sphere is h - %d above the base, so r^2 + (h - %d)^2 = %d' % (R, R, R * R)], ['A1', 'r^2 = %dh - h^2' % (2 * R)], ['M1', 'V = (1/3)π(%dh^2 - h^3)' % (2 * R)], ['M1', 'dV/dh = (1/3)π(%dh - 3h^2)' % (4 * R)], ['A1', 'dV/dh = 0 gives h(%d - 3h) = 0, so h = %s (h = 0 is rejected as h > %d)' % (4 * R, fr(h), R)],
                   ['B1', 'd^2V/dh^2 = (1/3)π(%d - 6h) = %sπ < 0 when h = %s, so a maximum' % (4 * R, br(R_(4 * R) / 3 - 2 * h), fr(h))], ['dM1', 'substitutes h = %s: (1/3)π × %s × %s' % (fr(h), pfr(2 * R * h - h * h), pfr(h))], ['A1', 'V = %sπ cm^3' % br(Vm)]]),
                 ('Find the fraction of the space inside the sphere that is filled by the largest cone.', [['M1', '%sπ ÷ ((4/3)π × %d^3)' % (br(Vm), R)], ['A1', '8/27']])]
        out.append(cone(q, parts, 'The base sits below the centre of the sphere, so the triangle to use has sides r and h - %d with hypotenuse %d. Use r^2 directly in V: there is no need to find r.' % (R, R)))
    return out

def _nev():
    # (a, b, p, m): y = x^3 + ax^2 + bx + c with gradient m at x = p and a normal that never meets it again
    out, seen = [], set()
    for p in (1, 2, -1, 3, -2):
        for a in range(-8, 6):
            for b in range(-9, 25):
                m = 3 * p * p + 2 * a * p + b
                if m not in (1, 2, 3, 4) or a == 0 or b == 0 or (p, m) in seen: continue
                # quotient: x^2 + (a + p)x + (b + 1/m + p(a + p))
                if a + p != 0 and (a + p) ** 2 - 4 * (b + 1 / m + p * (a + p)) < 0: seen.add((p, m)); out.append((a, b, p, m))
    return [out[i] for i in (0, 3, 5, 6, 9, 12)]


NEV = _nev()
nev = F.kind('1.7.2 Applications', 'Tangents and normals', 'fa_normal_never', 1945, '2024 P2 Q15')
@F.fam
def f_nev():
    out = []
    for a, b, p, m in NEV:
        for c in (2, 3, 1, 5, 4, 6):
            f = x ** 3 + a * x ** 2 + b * x + c; yp = f.subs(x, p)
            assert f.diff(x).subs(x, p) == m, (a, b, p, f.diff(x).subs(x, p))
            nl = yp - R_(1, m) * (x - p)
            g = Poly(expand((f - nl) * m), x); qd, r = Poly.div(g, Poly(x - p, x)); assert r.as_expr() == 0
            A_, B_, C_ = qd.all_coeffs(); D = B_ * B_ - 4 * A_ * C_
            if D < 0 and yp > 0: break
        else: raise AssertionError((a, b, p, m))
        eq = poly_txt([(1, 'x^3'), (a, 'x^2'), (b, 'x'), (c, '')])
        k0 = yp * m + p
        nt = poly_txt([(1, 'x'), (m, 'y'), (-k0, '')]) + ' = 0' if m != 1 else 'y = ' + poly_txt([(-1, 'x'), (k0, '')])
        gt = poly_txt([(t_, v) for t_, v in zip(g.all_coeffs(), ['x^3', 'x^2', 'x', ''])]); qt = poly_txt(list(zip([A_, B_, C_], ['x^2', 'x', ''])))
        q = NC + 'The curve C has equation\ny = %s\nThe point P with x coordinate %d lies on C.' % (eq, p)
        parts = [('Show that an equation of the normal to C at P is\n%s' % nt, [['M1', 'dy/dx = %s' % poly_txt([(3, 'x^2'), (2 * a, 'x'), (b, '')])], ['A1', 'gradient of C at P is %d and P is (%d, %d)' % (m, p, yp)], ['dM1', 'uses gradient -1/%d: y - %d = %s(x %s)' % (m, yp, '-' if m == 1 else '-(1/%d)' % m, sgnum(-p)) if m > 1 else 'uses gradient -1: y - %d = -(x %s)' % (yp, sgnum(-p))], ['A1*', '%s with no errors seen' % nt]]),
                 ('Prove that the normal to C at P does not meet C again.\nYou should use algebra for your proof and make your reasoning clear.',
                  [['M1', 'substitutes the line into the equation of C to get a cubic in x'], ['A1', '%s = 0' % gt], ['M1', 'uses that x = %d is a root: (x %s)(%s) = 0' % (p, sgnum(-p), qt)],
                   ['A1', 'b^2 - 4ac = %s - 4 × %s × %s = %d' % ('%d' % B_ ** 2 if B_ >= 0 else '(%d)^2' % B_, fr(A_), pfr(C_), D)], ['A1', '%d < 0, so the quadratic has no real roots, the only real solution is x = %d, which is P, and the normal does not meet C again' % (D, p)]])]
        out.append(nev(q, parts, 'You already know one root, because the normal passes through P. Divide it out and show the quadratic left has a negative discriminant. The last mark is for the sentence that says what that means.'))
    return out

three = F.kind('1.7.2 Applications', 'Stationary points', 'fa_three_roots', 1940, '2025 P2 Q8')
@F.fam
def f_three():
    out = []
    for m, w in [(2, 3), (3, 3), (1, 3), (4, 3), (5, 3)]:
        c = 2 * m ** 3
        f = lambda v, kk: v ** 3 - 3 * kk * kk * v + c
        assert len(roots_of(lambda v: f(v, m * 1.05), -40, 40)) == 3 and len(roots_of(lambda v: f(v, m * 0.95), -40, 40)) == 1
        near(f(m, m), 0); near(f(-2 * m, m), 0)
        q = NC + 'f(x) = x^3 - 3k^2x + %d   x ∈ ℝ\nwhere k is a positive constant.' % c
        parts = [('Find, in terms of k, the coordinates of the stationary points of the curve with equation y = f(x).',
                  [['M1', "f'(x) = 3x^2 - 3k^2"], ['A1', "f'(x) = 0 gives x = k and x = -k"], ['A1', '(k, %d - 2k^3) and (-k, %d + 2k^3)' % (c, c)]]),
                 ('Given that the equation f(x) = 0 has 3 distinct real roots, find the range of possible values of k.',
                  [['M1', 'the turning points must be on opposite sides of the x-axis'], ['B1', '%d + 2k^3 > 0 for all k > 0, so the maximum is always above the axis' % c], ['M1', 'needs the minimum below the axis: %d - 2k^3 < 0' % c], ['A1', 'k > %d' % m]]),
                 ('Given instead that the equation f(x) = 0 has exactly 2 distinct real roots, find these roots.',
                  [['M1', 'the minimum is on the x-axis, so k = %d and x = %d is a repeated root' % (m, m)], ['M1', 'x^3 - %dx + %d = (x - %d)^2 (x + %d)' % (3 * m * m, c, m, 2 * m)], ['A1', 'x = %d and x = %d' % (m, -2 * m)]])]
        out.append(three(q, parts, 'A cubic crosses the x-axis three times when its maximum is above the axis and its minimum is below it. Two distinct roots means the curve touches the axis at a turning point, so that root is repeated.'))
    return out

# ================================================================ 1.5.5 Addition, double angle, harmonic form
rsq = F.kind('1.5.5 Addition, double angle, harmonic form', 'Harmonic form', 'fa_rsq', 1940, 'Spec 5.6 (double angles and R cos(θ - α); layout of 2023 P2 Q8)')
@F.fam
def f_rsq():
    out = []
    for a, b, c in [(9, 8, 3), (7, 8, 1), (13, 24, 3), (17, 16, 5), (10, 6, 2), (12, 10, -12)]:
        pp, qq, rr = R_(a + c, 2), R_(a - c, 2), R_(b, 2); Rr = sqrt(qq ** 2 + rr ** 2); assert Rr.is_integer, (a, b, c)
        al = degrees(math.atan2(rr, qq))
        f = lambda d: a * cos(radians(d)) ** 2 + b * sin(radians(d)) * cos(radians(d)) + c * sin(radians(d)) ** 2
        near(f(al / 2), pp + Rr)
        kv = pp + Rr / 2 if (pp + Rr / 2).is_integer else pp
        rat = R_(kv - pp, Rr); base = degrees(math.acos(rat))
        sols = [s for s in sorted({((sg * base + al + 360 * n) / 2) for sg in (1, -1) for n in range(-2, 4)}) if 0 < s < 180]
        same(sols, roots_of(lambda d: f(d) - float(kv), 0, 180), 1e-3)
        fx = '%s cos^2 x + %s sin x cos x %s' % (a, b, '+ %s sin^2 x' % c if c > 0 else '- %s sin^2 x' % -c)
        q = NC + 'f(x) = %s   0 < x < 180°' % fx
        pt = '' if pp == 0 else fr(pp) + ' + '
        parts = [('Show that f(x) can be written in the form\nf(x) = %s%s cos 2x + %s sin 2x' % (pt, fr(qq), fr(rr)),
                  [['M1', 'uses cos^2 x = (1/2)(1 + cos 2x) and sin^2 x = (1/2)(1 - cos 2x), or sin x cos x = (1/2) sin 2x'], ['A1', '%s(1 + cos 2x) + %s sin 2x %s' % (pfr(R_(a, 2)), fr(rr), ('+ ' if c > 0 else '- ') + pfr(R_(abs(c), 2)) + '(1 - cos 2x)')], ['A1*', 'collects to %s%s cos 2x + %s sin 2x' % (pt, fr(qq), fr(rr))]]),
                 ('Hence find the set of values of the constant k for which the equation f(x) = k has at least one solution.',
                  [['M1', '%s cos 2x + %s sin 2x = R cos(2x - α) with R = √(%s^2 + %s^2) = %s' % (fr(qq), fr(rr), fr(qq), fr(rr), Rr)], ['A1', 'f(x) = %s%s cos(2x - %s°)' % (pt, Rr, dp(al, 2))], ['A1', '%s ≤ k ≤ %s' % (fr(pp - Rr), fr(pp + Rr))]]),
                 ('Solve the equation f(x) = %s, giving your answers to one decimal place.' % fr(kv),
                  [['M1', 'cos(2x - %s°) = %s' % (dp(al, 2), fr(rat))], ['dM1', '2x - %s° = %s, so x = (%s + %s)/2 or another correct route' % (dp(al, 2), '±%s° (or ±%s° + 360°)' % (fr(nsimplify(round(base))), fr(nsimplify(round(base)))), fr(nsimplify(round(base))), dp(al, 2))], ['A1', 'one of x = %s' % degs(sols).replace(', ', ' or ')], ['A1', 'x = %s and no others in the range' % degs(sols).replace(', ', ' and ')]])]
        out.append(rsq(q, parts, 'Nothing tells you to use R cos(2x - α) in part (b), but a range of values of cos and sin added together always needs it. The %s in front moves the middle of the wave, so the range is centred on %s.' % (fr(pp), fr(pp)) if pp else 'Nothing tells you to use R cos(2x - α) in part (b), but a range of values of cos and sin added together always needs it.'))
    return out

trip = F.kind('1.5.5 Addition, double angle, harmonic form', 'Double angle formulae', 'fa_triple_cubic', 1945, 'Spec 5.6 with 5.7 (double angle formulae, a cubic solved by a substitution; layout of 2018 P2 Q6)')
@F.fam
def f_trip():
    out = []
    # 8x^3 - 6x = 2c with x = cos t, cos 3t = c ; or 6x - 8x^3 = 2s with x = sin t, sin 3t = s
    for fn, val, vt, rhs in [('cos', R_(1, 2), '1/2', '1'), ('cos', sqrt(3) / 2, '√3/2', '√3'), ('sin', R_(1, 2), '1/2', '1'), ('cos', sqrt(2) / 2, '√2/2', '√2'), ('sin', sqrt(3) / 2, '√3/2', '√3'), ('cos', -R_(1, 2), '-1/2', '-1')]:
        v = float(val)
        if fn == 'cos':
            b = round(degrees(math.acos(v))); ths = [R_(b, 3), R_(360 - b, 3), R_(360 + b, 3)]; xs = [cos(radians(float(t_))) for t_ in ths]
            for w in xs: near(8 * w ** 3 - 6 * w, 2 * v)
            idt, cub = 'cos 3θ ≡ 4 cos^3 θ - 3 cos θ', '8x^3 - 6x = %s' % rhs
            pr = [['M1', 'cos 3θ = cos 2θ cos θ - sin 2θ sin θ'], ['dM1', 'uses cos 2θ = 2 cos^2 θ - 1 and sin 2θ = 2 sin θ cos θ: (2 cos^2 θ - 1) cos θ - 2 sin^2 θ cos θ'], ['A1*', 'uses sin^2 θ = 1 - cos^2 θ to reach 4 cos^3 θ - 3 cos θ']]
            rg = '0 ≤ θ ≤ 180°'
        else:
            b = round(degrees(math.asin(v))); ths = [R_(b, 3), R_(180 - b, 3), R_(-180 - b, 3)]; xs = [sin(radians(float(t_))) for t_ in ths]
            for w in xs: near(6 * w - 8 * w ** 3, 2 * v)
            idt, cub = 'sin 3θ ≡ 3 sin θ - 4 sin^3 θ', '6x - 8x^3 = %s' % rhs
            pr = [['M1', 'sin 3θ = sin 2θ cos θ + cos 2θ sin θ'], ['dM1', 'uses sin 2θ = 2 sin θ cos θ and cos 2θ = 1 - 2 sin^2 θ: 2 sin θ cos^2 θ + (1 - 2 sin^2 θ) sin θ'], ['A1*', 'uses cos^2 θ = 1 - sin^2 θ to reach 3 sin θ - 4 sin^3 θ']]
            rg = '-90° ≤ θ ≤ 90°'
        assert len({round(w, 6) for w in xs}) == 3
        q = NC + 'It is given that x = %s θ, where %s' % (fn, rg)
        parts = [('Prove that\n%s' % idt, pr),
                 ('Show that, when x = %s θ, the equation\n%s\ncan be written as %s 3θ = %s' % (fn, cub, fn, vt), [['B1*', 'divides by 2 and uses part (a): %s = %s 3θ = %s' % ('4 cos^3 θ - 3 cos θ' if fn == 'cos' else '3 sin θ - 4 sin^3 θ', fn, vt)]]),
                 ('Hence find all the roots of the equation %s, giving your answers to 3 decimal places.' % cub,
                  [['M1', '3θ = %d° and at least one more correct value' % (b)], ['A1', '3θ = %s' % ', '.join('%d°' % (3 * t_) for t_ in sorted(ths))], ['dM1', 'θ = %s, then finds x = %s θ' % (', '.join('%s°' % (fr(t_) if t_.q == 1 else dp(t_, 2)) for t_ in sorted(ths)), fn)],
                   ['A1', 'x = %s and no others (a cubic has at most 3 roots)' % ', '.join(dp(w, 3) for w in sorted(xs))]])]
        out.append(trip(q, parts, 'Three different values of θ in the range give three different values of x, and a cubic cannot have more than three roots, so you have them all. Stopping at the first value of 3θ is the usual way to lose marks.'))
    return out

quart = F.kind('1.5.5 Addition, double angle, harmonic form', 'Double angle formulae', 'fa_quartic_id', 1860, '2018 P2 Q12')
@F.fam
def f_quart():
    out = []
    A_ = ('sin^4 θ + cos^4 θ ≡ (1/4)(3 + cos 4θ)', lambda r: sin(r) ** 4 + cos(r) ** 4, 'sin^4 %s + cos^4 %s',
          [['M1', '(sin^2 θ + cos^2 θ)^2 = 1, so sin^4 θ + cos^4 θ = 1 - 2 sin^2 θ cos^2 θ'], ['M1', 'uses sin 2θ = 2 sin θ cos θ: 1 - (1/2) sin^2 2θ'], ['dM1', 'uses cos 4θ = 1 - 2 sin^2 2θ: 1 - (1/4)(1 - cos 4θ)'], ['A1*', '(1/4)(3 + cos 4θ) with no errors seen']], lambda c: 4 * c - 3)
    B_ = ('8 sin^2 θ cos^2 θ ≡ 1 - cos 4θ', lambda r: 8 * sin(r) ** 2 * cos(r) ** 2, '8 sin^2 %s cos^2 %s',
          [['M1', 'uses sin 2θ = 2 sin θ cos θ: 8 sin^2 θ cos^2 θ = 2(2 sin θ cos θ)^2'], ['A1', '2 sin^2 2θ'], ['dM1', 'uses cos 4θ = 1 - 2 sin^2 2θ'], ['A1*', '1 - cos 4θ with no errors seen']], lambda c: 1 - c)
    C_ = ('cos^4 θ - sin^4 θ + 2 sin^2 θ cos^2 θ ≡ cos 2θ + (1/2) sin^2 2θ', None, None, None, None)
    for (idt, f, tx, pr, g), c, arg, mul, hi in [(A_, R_(5, 8), 'x', 1, 180), (B_, R_(1, 2), 'x', 1, 180), (A_, R_(7, 8), '(x/2)', R_(1, 2), 360), (B_, R_(3, 2), '(x/2)', R_(1, 2), 360), (A_, R_(3, 5), 'x', 1, 180), (B_, R_(7, 4), 'x', 1, 180)]:
        cv = g(c); base = degrees(math.acos(cv)); m4 = 4 * mul
        sols = sorted({(sg * base + 360 * n) / float(m4) for sg in (1, -1) for n in range(-1, 6)}); sols = [s for s in sols if 0 < s < hi]
        same(sols, roots_of(lambda d: f(radians(d * float(mul))) - float(c), 0, hi), 1e-3)
        a4 = '%sx' % ('' if m4 == 1 else m4)
        eqn = tx % (arg, arg) if arg == 'x' else tx % ('(x/2)', '(x/2)')
        parts = [('Prove that\n%s' % idt, pr),
                 ('Hence solve, for 0 < x < %d°, the equation\n%s = %s\ngiving your answers to one decimal place where appropriate.' % (hi, eqn, fr(c)),
                  [['M1', 'uses part (a) with θ = %s: %s' % ('x' if arg == 'x' else 'x/2', ('(1/4)(3 + cos %s) = %s' if tx is A_[2] else '1 - cos %s = %s') % (a4, fr(c)))], ['A1', 'cos %s = %s' % (a4, fr(cv))], ['dM1', '%s = %s' % (a4, degs([s * float(m4) for s in sols]))], ['A1', 'at least two of the answers'], ['A1', 'x = %s and no others' % degs(sols)]])]
        out.append(quart(NC.rstrip('\n'), parts, 'Powers of 4 come down in two steps: square sin^2 θ + cos^2 θ = 1, or spot a double angle, and then use cos 4θ = 1 - 2 sin^2 2θ, which is the ordinary double angle formula with 2θ in place of θ. In part (b) change the range to match %s.' % a4))
    return out

# ================================================================ 1.5.7 Trig proofs
lost = F.kind('1.5.7 Trig proofs', 'Proving identities', 'fa_lost_root', 1940, '2021 Nov P1 Q10')
@F.fam
def f_lost():
    out = []
    I2 = ('(sin θ + sin 2θ)/(1 + cos θ + cos 2θ) ≡ tan θ', 't', lambda r: (sin(r) + sin(2 * r)) / (1 + cos(r) + cos(2 * r)),
          [['M1', 'uses sin 2θ = 2 sin θ cos θ and cos 2θ = 2 cos^2 θ - 1'], ['A1', '(sin θ + 2 sin θ cos θ)/(cos θ + 2 cos^2 θ)'], ['dM1', 'factorises top and bottom: (sin θ(1 + 2 cos θ))/(cos θ(1 + 2 cos θ))'], ['A1*', 'cancels to (sin θ)/(cos θ) = tan θ']], '(sin 2x + sin 4x)/(1 + cos 2x + cos 4x)')
    I7 = ('(sin 2θ)/(1 + cos 2θ) ≡ tan θ', 't', lambda r: sin(2 * r) / (1 + cos(2 * r)),
          [['M1', 'uses sin 2θ = 2 sin θ cos θ'], ['M1', 'uses cos 2θ = 2 cos^2 θ - 1, so 1 + cos 2θ = 2 cos^2 θ'], ['A1*', '(2 sin θ cos θ)/(2 cos^2 θ) = tan θ']], '(sin 4x)/(1 + cos 4x)')
    I11 = ('(1 + cos θ + cos 2θ)/(sin θ + sin 2θ) ≡ cot θ', 'c', lambda r: (1 + cos(r) + cos(2 * r)) / (sin(r) + sin(2 * r)),
           [['M1', 'uses sin 2θ = 2 sin θ cos θ and cos 2θ = 2 cos^2 θ - 1'], ['A1', '(cos θ + 2 cos^2 θ)/(sin θ + 2 sin θ cos θ)'], ['dM1', 'factorises top and bottom: (cos θ(1 + 2 cos θ))/(sin θ(1 + 2 cos θ))'], ['A1*', 'cancels to (cos θ)/(sin θ) = cot θ']], '(1 + cos 2x + cos 4x)/(sin 2x + sin 4x)')
    for (idt, ty, f, pr, eq), c in [(I2, 5), (I7, 3), (I11, 4), (I2, 4), (I7, 6), (I11, 3)]:
        g = sin if ty == 't' else cos
        rhs = '%d %s 2x' % (c, 'sin' if ty == 't' else 'cos')
        if ty == 't':
            b = degrees(math.acos(1 / c)); sols = [b / 2, 90, 180 - b / 2]; lostv = '90°'
        else:
            b = degrees(math.asin(1 / c)); sols = [b / 2, 90 - b / 2, 45, 135]; lostv = '45° and 135°'
        for s_ in sols: near(f(radians(2 * s_)), c * g(radians(2 * s_)), 1e-6) if abs(g(radians(2 * s_))) > 1e-9 else None
        rr = roots_of(lambda d: f(radians(2 * d)) - c * g(radians(2 * d)), 0, 180); same(rr, sols, 1e-3)
        t1 = 'tan 2x = %d sin 2x' % c if ty == 't' else 'cot 2x = %d cos 2x' % c
        fac = ('sin 2x', 'cos 2x = 1/%d' % c) if ty == 't' else ('cos 2x', 'sin 2x = 1/%d' % c)
        parts = [('Prove that\n%s' % idt, pr),
                 ('Hence solve, for 0 < x < 180°, the equation\n%s = %s\ngiving your answers to one decimal place where appropriate.' % (eq, rhs),
                  [['M1', 'uses part (a) with θ = 2x: %s' % t1], ['A1', '%s = 0 or %s' % fac], ['dM1', 'finds a value of x from %s' % fac[1]], ['A1', 'x = %s' % degs([s_ for s_ in sols if abs(s_ / 45 - round(s_ / 45)) > 1e-6]).replace(', ', ' and ')], ['B1', 'x = %s from %s = 0, and no other solutions' % (lostv, fac[0])]])]
        out.append(lost(NC + '(You may assume that all the denominators are not equal to 0.)', parts, 'Do not divide both sides by %s. Bring everything to one side and factorise, because %s = 0 gives %s as well. Dividing it away is the most common way to lose a mark here.' % (fac[0], fac[0], lostv)))
    return out

prodh = F.kind('1.5.7 Trig proofs', 'Proving identities', 'fa_prod_hence', 1945, '2018 P2 Q12')
@F.fam
def f_prodh():
    out = []
    for r1, r2 in [(4, -1), (3, -1), (2, -1), (5, -1), (6, -1)]:
        qv, pv = r1 + r2, 1 - r1 * r2     # cot^2 - q cot + (1 - p) = 0
        f = lambda v: (1 / sin(v) ** 2 - pv) * (1 + cos(2 * v)) - qv * (cos(v) / sin(v)) ** 2 * sin(2 * v)
        sols = [math.atan2(1, r1), PI / 2, 3 * PI / 4]
        assert r2 == -1
        for s_ in sols: assert abs(f(s_)) < 1e-9
        assert len(roots_of(lambda v: (1 / tan(v)) ** 2 - qv / tan(v) + 1 - pv, 0.01, PI - 0.01)) == 2
        parts = [('Prove that\n1 + cos 2θ ≡ cot θ sin 2θ   θ ≠ nπ, n ∈ ℤ', [['M1', 'uses sin 2θ = 2 sin θ cos θ and cot θ = (cos θ)/(sin θ) on the right-hand side'], ['A1', '2 cos^2 θ'], ['A1*', 'uses cos 2θ = 2 cos^2 θ - 1 to reach 1 + cos 2θ']]),
                 ('Hence solve, for 0 < x < π, the equation\n(cosec^2 x - %d)(1 + cos 2x) = %s cot^2 x sin 2x\ngiving any non-exact answers to 3 decimal places where appropriate.' % (pv, '' if qv == 1 else qv),
                  [['M1', 'replaces 1 + cos 2x by cot x sin 2x and collects: cot x sin 2x (cosec^2 x - %d - %s cot x) = 0' % (pv, '' if qv == 1 else qv)], ['B1', 'cot x sin 2x = 0 gives x = π/2'], ['M1', 'uses cosec^2 x = 1 + cot^2 x: cot^2 x - %s cot x - %d = 0' % ('' if qv == 1 else qv, pv - 1)], ['A1', '(cot x - %d)(cot x + 1) = 0, so cot x = %d or cot x = -1' % (r1, r1)], ['A1', 'x = 3π/4'], ['A1', 'x = %s, and no other solutions' % dp(sols[0], 3)]])]
        out.append(prodh(NC.rstrip('\n'), parts, 'The identity turns the bracket 1 + cos 2x into cot x sin 2x, which is then a common factor on both sides. Factorise, do not cancel: cot x sin 2x = 2 cos^2 x, and that is 0 at x = π/2.'))
    return out

contra = F.kind('1.5.7 Trig proofs', 'Proving identities', 'fa_trig_contra', 1830, '2023 P2 Q15')
@F.fam
def f_contra():
    D = [('sin x + cos x > 1', '0 < x < π/2', 'sin x + cos x ≤ 1', [['M1', 'squares, which is allowed as both sides are positive: sin^2 x + 2 sin x cos x + cos^2 x ≤ 1'], ['dM1', 'uses sin^2 x + cos^2 x = 1: 2 sin x cos x ≤ 0']], 'for 0 < x < π/2 both sin x > 0 and cos x > 0, so 2 sin x cos x > 0', lambda v: sin(v) + cos(v) > 1, (0, PI / 2)),
         ('tan x + cot x ≥ 2', '0 < x < π/2', 'tan x + cot x < 2', [['M1', 'writes in sin x and cos x and multiplies by sin x cos x > 0: sin^2 x + cos^2 x < 2 sin x cos x'], ['dM1', 'collects: (sin x - cos x)^2 < 0']], 'a square cannot be negative', lambda v: tan(v) + 1 / tan(v) >= 2 - 1e-12, (0, PI / 2)),
         ('sin x - cos x > 1', 'π/2 < x < π', 'sin x - cos x ≤ 1', [['M1', 'sin x > 0 and -cos x > 0, so both sides are positive and can be squared: sin^2 x - 2 sin x cos x + cos^2 x ≤ 1'], ['dM1', 'uses sin^2 x + cos^2 x = 1: 2 sin x cos x ≥ 0']], 'for an obtuse angle sin x > 0 and cos x < 0, so 2 sin x cos x < 0', lambda v: sin(v) - cos(v) > 1, (PI / 2, PI)),
         ('sec^2 x + cosec^2 x ≥ 4', '0 < x < π/2', 'sec^2 x + cosec^2 x < 4', [['M1', 'adds the fractions: (sin^2 x + cos^2 x)/(sin^2 x cos^2 x) < 4, so 1 < 4 sin^2 x cos^2 x'], ['dM1', 'uses sin 2x = 2 sin x cos x: sin^2 2x > 1']], 'sin 2x is never more than 1, so sin^2 2x ≤ 1', lambda v: 1 / cos(v) ** 2 + 1 / sin(v) ** 2 >= 4 - 1e-9, (0, PI / 2)),
         ('sec x + tan x > 1', '0 < x < π/2', 'sec x + tan x ≤ 1', [['M1', 'multiplies by cos x > 0: 1 + sin x ≤ cos x'], ['dM1', 'as sin x > 0, this gives cos x > 1']], 'cos x is never more than 1', lambda v: 1 / cos(v) + tan(v) > 1, (0, PI / 2)),
         ('sin x + √3 cos x ≤ 2', 'x ∈ ℝ', 'there is a value of x for which sin x + √3 cos x > 2', [['M1', 'writes the left-hand side as a single sine: 2 sin(x + π/3) > 2'], ['dM1', 'divides by 2: sin(x + π/3) > 1']], 'sine is never more than 1', lambda v: sin(v) + math.sqrt(3) * cos(v) <= 2 + 1e-9, (-7, 7))]
    out = []
    for st, dom, neg, mid, why, chk, (a, b) in D:
        if dom is None: continue
        assert all(chk(a + (b - a) * (i + .5) / 500) for i in range(500))
        q = 'Prove by contradiction that\n%s   %s' % (st, dom if dom != 'x ∈ ℝ' else 'for all x ∈ ℝ')
        sch = [['B1', 'assumes the opposite: %s' % (neg if dom == 'x ∈ ℝ' else 'there is a value of x in the range with ' + neg)]] + mid + [['A1', 'but %s, which is a contradiction, so the assumption is false and %s' % (why, st)]]
        out.append(contra(q, sch, 'Start by writing the exact opposite, with the inequality turned round and the equals sign swapped over. Say why each step is allowed (squaring and multiplying need positive quantities), and finish with the sentence that names the contradiction.'))
    return out

sect = F.kind('1.5.7 Trig proofs', 'Proving identities', 'fa_sectan2', 1815, '2020 Nov P1 Q12')
@F.fam
def f_sect():
    out = []
    for kv in [R_(1, 2), R_(3), R_(1, 4), R_(2), R_(1, 5)]:
        tv = (kv - 1) / (kv + 1); b = math.atan(tv); sols = [s for s in (b, b + PI, b + 2 * PI) if 0 <= s < 2 * PI]
        for s_ in sols: near(1 / cos(2 * s_) + tan(2 * s_), kv)
        parts = [('Prove that\nsec 2θ + tan 2θ ≡ (cos θ + sin θ)/(cos θ - sin θ)   θ ≠ (2n + 1)π/4, n ∈ ℤ',
                  [['M1', 'writes as one fraction: (1 + sin 2θ)/(cos 2θ)'], ['M1', 'uses 1 = sin^2 θ + cos^2 θ, sin 2θ = 2 sin θ cos θ and cos 2θ = cos^2 θ - sin^2 θ'], ['A1', '((cos θ + sin θ)^2)/((cos θ + sin θ)(cos θ - sin θ))'], ['A1*', 'cancels the common factor to reach the right-hand side']]),
                 ('Hence solve, for 0 ≤ θ < 2π, the equation\nsec 2θ + tan 2θ = %s\ngiving your answers to 2 decimal places.' % fr(kv),
                  [['M1', '(cos θ + sin θ)/(cos θ - sin θ) = %s, so cos θ + sin θ = %s(cos θ - sin θ)' % (fr(kv), br(kv))], ['dM1', 'divides by cos θ and makes tan θ the subject'], ['A1', 'tan θ = %s' % fr(tv)], ['A1', 'θ = %s' % rads(sols, 2).replace(', ', ' and ')]])]
        out.append(sect(NC.rstrip('\n'), parts, 'The step to remember is writing 1 as sin^2 θ + cos^2 θ, which makes the top a perfect square. In part (b) dividing by cos θ leaves only tan θ. Radians, and two answers because tan repeats every π.'))
    return out

nosol = F.kind('1.5.7 Trig proofs', 'Proving identities', 'fa_no_solutions', 1780, 'Spec 5.8 with 5.4 (trig proof, reciprocal functions; layout of 2019 P2 Q12)')
@F.fam
def f_nosol():
    out = []
    A_ = ('tan θ + cot θ ≡ 2 cosec 2θ   θ ≠ nπ/2, n ∈ ℤ', 'tan %s + cot %s', lambda r: tan(r) + 1 / tan(r), [['M1', '(sin θ)/(cos θ) + (cos θ)/(sin θ) = (sin^2 θ + cos^2 θ)/(sin θ cos θ)'], ['dM1', 'uses sin 2θ = 2 sin θ cos θ: 1/((1/2) sin 2θ)'], ['A1*', '2/(sin 2θ) = 2 cosec 2θ']], 'sin')
    B_ = ('(cos θ)/(1 - sin θ) + (1 - sin θ)/(cos θ) ≡ 2 sec θ   θ ≠ (2n + 1)π/2, n ∈ ℤ', '(cos %s)/(1 - sin %s) + (1 - sin %s)/(cos %s)', lambda r: cos(r) / (1 - sin(r)) + (1 - sin(r)) / cos(r), [['M1', 'one fraction: (cos^2 θ + (1 - sin θ)^2)/(cos θ(1 - sin θ))'], ['dM1', 'expands and uses sin^2 θ + cos^2 θ = 1: (2 - 2 sin θ)/(cos θ(1 - sin θ))'], ['A1*', '2/(cos θ) = 2 sec θ']], 'cos')
    for (idt, tx, f, pr, g), c, bad in [(A_, 5, 1), (B_, 3, R_(3, 2)), (A_, 8, R_(1, 2)), (B_, 7, -1), (A_, 3, R_(-3, 2)), (B_, -5, 1)]:
        n = tx.count('%s'); th = 'θ'
        if g == 'sin':
            b = degrees(math.asin(2 / c)); s2 = [b, 180 - b, 360 + b, 540 - b]; sols = [v / 2 for v in s2 if v < 360]; ln, su, hi = 'sin 2x = 2/%d' % c, [v for v in s2 if v < 360], 180
            step = '2x = %s' % degs(su); eqx = tx % (('x',) * n)
        else:
            b = degrees(math.acos(2 / c)); sols = [b / 2, 180 - b / 2]; ln, su, hi = 'cos 2x = %s' % fr(R_(2, c)), [b, 360 - b], 180
            step = '2x = %s' % degs(su); eqx = tx % (('2x',) * n)
        fx = (lambda d: f(radians(d))) if g == 'sin' else (lambda d: f(radians(2 * d)))
        same(sols, roots_of(lambda d: fx(d) - c, 0, hi), 1e-3)
        assert abs(2 / float(bad)) > 1
        parts = [('Prove that\n%s' % idt, pr),
                 ('Hence solve, for 0 < x < 180°, the equation\n%s = %d\ngiving your answers to one decimal place.' % (eqx, c), [['M1', 'uses part (a): %s = %d, so %s' % ('2 cosec 2x' if g == 'sin' else '2 sec 2x', c, ln)], ['dM1', step], ['A1', 'x = %s' % degs(sols).replace(', ', ' and ')]]),
                 ('Explain why the equation\n%s = %s\nhas no real solutions.' % (tx % (('θ',) * n), fr(bad)), [['M1', 'it would need %s = %s' % ('sin 2θ' if g == 'sin' else 'cos θ', fr(2 / R_(bad)))], ['A1', 'which is not between -1 and 1, so there are no real solutions']])]
        out.append(nosol(NC.rstrip('\n'), parts, 'Once the left-hand side is a single cosec or sec, turn it over to get sin or cos. That is also how to answer part (c): a value outside -1 to 1 is impossible.'))
    return out

trid = F.kind('1.5.7 Trig proofs', 'Proving identities', 'fa_triple_ratio', 1830, '2019 P2 Q12')
@F.fam
def f_trid():
    out = []
    for c, ty in [(3, 'n'), (1, 's'), (-1, 'n'), (2, 's'), (R_(5, 2), 'n')]:
        f = lambda r: sin(3 * r) / sin(r) + cos(3 * r) / cos(r)
        if ty == 'n':
            b = degrees(math.acos(R_(c) / 4)); sols = [b / 2, 180 - b / 2]; rhs = fr(R_(c)); g = lambda d: float(c)
            st = [['A1', 'cos 2x = %s' % fr(R_(c) / 4)], ['dM1', '2x = %s' % degs([b, 360 - b])]]
        else:
            # 4(1 - 2s^2) = c' sin x + 1 style: 4 cos 2x = c1 sin x + c0 with a factorising quadratic
            c1, c0, rt = {1: (4, 0, (R_(1, 2), S(-1))), 2: (2, 1, (R_(1, 2), R_(-3, 4)))}[c]
            for w in rt: assert 8 * w * w + c1 * w + c0 - 4 == 0
            rhs = '%d sin x%s' % (c1, ' + %d' % c0 if c0 else ''); g = lambda d: c1 * sin(radians(d)) + c0
            sols = [30, 150]
            st = [['M1', 'uses cos 2x = 1 - 2 sin^2 x: 8 sin^2 x + %d sin x - %d = 0' % (c1, 4 - c0)], ['A1', 'sin x = 1/2 (sin x = %s is rejected as sin x > 0 for 0 < x < 180°)' % fr(rt[1])]]
        same(sols, roots_of(lambda d: f(radians(d)) - g(d), 0, 180), 1e-3)
        parts = [('Prove that\n(sin 3θ)/(sin θ) + (cos 3θ)/(cos θ) ≡ 4 cos 2θ   θ ≠ nπ/2, n ∈ ℤ',
                  [['M1', 'one fraction: (sin 3θ cos θ + cos 3θ sin θ)/(sin θ cos θ)'], ['A1', 'the top is sin(3θ + θ) = sin 4θ'], ['dM1', 'uses sin 4θ = 2 sin 2θ cos 2θ and sin θ cos θ = (1/2) sin 2θ'], ['A1*', '4 cos 2θ']]),
                 ('Hence solve, for 0 < x < 180°, x ≠ 90°, the equation\n(sin 3x)/(sin x) + (cos 3x)/(cos x) = %s\ngiving your answers to one decimal place where appropriate.' % rhs, [['M1', '4 cos 2x = %s' % rhs]] + st + [['A1', 'x = %s' % degs(sols).replace(', ', ' and ')]])]
        out.append(trid(NC.rstrip('\n'), parts, 'There is no need to expand sin 3θ or cos 3θ. Over a common denominator the top is the addition formula backwards, sin(3θ + θ), and sin 4θ is a double angle.'))
    return out

# ================================================================ 1.5.8 Trig in context
tides = F.kind('1.5.8 Trig in context', 'Harmonic form in context', 'fa_two_tides', 1945, '2024 P1 Q12')
@F.fam
def f_tides():
    out = []
    for A0, a, B0, b, nm in [(6, 1.5, 5.5, 2, ('Ashby', 'Barrow')), (7, 3, 5, 4, ('Seaton', 'Marsh Point')), (5, 0.8, 4.5, 1.5, ('Calder', 'Dunmore')), (8, 2.4, 6, 3.2, ('Easthaven', 'Fairport')), (9, 4, 7, 3, ('Garston', 'Hale Bay'))]:
        Rr = math.hypot(a, b); al = degrees(math.atan2(b, a)); d0 = A0 - B0
        near(Rr * 10, round(Rr * 10))
        D = lambda t: d0 + a * cos(radians(30 * t)) - b * sin(radians(30 * t))
        # D = d0 + R cos(30t + al); greatest |difference|: max D at 30t = 360 - al; equal when cos = -d0/R
        tm = (360 - al) / 30
        near(D(tm), d0 + Rr)
        e = degrees(math.acos(-d0 / Rr)); t1, t2 = (e - al) / 30, (360 - e - al) / 30; assert 0 < t1 < t2 < 12; near(D(t1), 0, 1e-6); near(D(t2), 0, 1e-6)
        s = lambda v: ('%g' % v)
        hh = lambda v: '%d hours %d minutes' % divmod(round(v * 60), 60)
        clock = lambda v: '%02d:%02d' % divmod(round(v * 60), 60)
        gap = (t2 - t1); assert abs((gap * 60) % 1 - .5) > .03 and abs((tm * 60) % 1 - .5) > .03
        q = 'The depth of water at two harbours, %s and %s, is measured on the same day.\nThe depth of water, D_1 metres, at %s is modelled by the equation\nD_1 = %s + %s cos(30t)°\nThe depth of water, D_2 metres, at %s is modelled by the equation\nD_2 = %s + %s sin(30t)°\nwhere t is the number of hours after midnight and 0 ≤ t < 12' % (nm[0], nm[1], nm[0], s(A0), s(a), nm[1], s(B0), s(b))
        parts = [('Find the greatest amount by which the depth of water at %s is more than the depth of water at %s, and find, to the nearest minute, the time after midnight at which this happens.' % nm,
                  [['M1', 'forms the difference D_1 - D_2 = %s%s cos(30t)° - %s sin(30t)°' % (s(d0) + ' + ', s(a), s(b))], ['M1', 'writes %s cos(30t)° - %s sin(30t)° as R cos(30t + α)° with R = √(%s^2 + %s^2) = %s' % (s(a), s(b), s(a), s(b), s(round(Rr, 6)))], ['A1', 'D_1 - D_2 = %s + %s cos(30t + %s)°' % (s(d0), s(round(Rr, 6)), dp(al, 2))],
                   ['A1', 'greatest amount %s metres' % s(round(d0 + Rr, 6))], ['M1', '30t + %s = 360' % dp(al, 2)], ['A1', 't = %s, so %s' % (sf(tm, 4), clock(tm))]]),
                 ('Find, according to the models, the length of time between midnight and midday for which the water is deeper at %s than at %s.\nGive your answer in hours and minutes, to the nearest minute.' % (nm[1], nm[0]),
                  [['M1', 'needs D_1 - D_2 < 0: cos(30t + %s)° < %s' % (dp(al, 2), fr(nsimplify(-d0 / Rr, rational=True).limit_denominator(1000)))], ['dM1', '30t + %s = %s and %s' % (dp(al, 2), dp(e, 1), dp(360 - e, 1))], ['A1', 't = %s and t = %s' % (sf(t1, 4), sf(t2, 4))], ['A1', hh(gap)]])]
        out.append(tides(q, parts, 'Work with the difference of the two depths, not with each harbour. Nothing in the question mentions R cos(θ + α), but the maximum of a cos and a sin together needs it. In part (b) the minimum of the difference is in the middle of the time you want.'))
    return out

damp = F.kind('1.5.8 Trig in context', 'Periodic models', 'fa_damped_swing', 1940, '2019 P1 Q12')
@F.fam
def f_damp():
    out = []
    for A0, kd, w, lim, thing in [(20, .1, 2, 8, 'A weight on a spring'), (15, .2, 3, 3, 'A toy on a spring'), (30, .05, 1, 10, 'A pendulum'), (14, .3, 2, 1, 'A metal bar'), (24, .2, 1, 2, 'A buoy')]:
        ka = R_(str(kd)); T = w / ka; near(T, w / kd)
        t1 = math.atan(float(T)) / w; step = PI / w
        f = lambda t: A0 * math.exp(-kd * t) * sin(w * t)
        for t_ in (t1, t1 + step): near((f(t_ + 1e-6) - f(t_ - 1e-6)) / 2e-6 + 1, 1, 1e-5)
        d2 = abs(f(t1 + step)); n = 0
        while abs(f(t1 + n * step)) >= lim: n += 1
        tn = t1 + n * step; ks = '%g' % kd; wt = 't' if w == 1 else '%dt' % w
        kt = lambda c: 't' if c == 1 else '%gt' % c
        q = '%s is pulled from its rest position and moves from side to side.\nIts displacement, d cm, from the rest position, t seconds after it starts to move, is modelled by the equation\nd = %de^(-%st) sin %s   t ≥ 0\nwhere the angle is measured in radians.' % (thing, A0, ks, wt)
        parts = [('Show that the values of t at which the displacement is stationary satisfy the equation\ntan %s = %s' % (wt, fr(T)),
                  [['M1', 'product rule: %de^(-%st) × (%scos %s) + sin %s × (-%g e^(-%st))' % (A0, ks, '' if w == 1 else '%d ' % w, wt, wt, A0 * kd, ks)], ['A1', 'dd/dt = %de^(-%st)(%scos %s - %s sin %s)' % (A0, ks, '' if w == 1 else '%d ' % w, wt, ks, wt)], ['dM1', 'sets dd/dt = 0 with e^(-%st) ≠ 0' % ks], ['A1*', 'tan %s = %s ÷ %s = %s' % (wt, w, ks, fr(T))]]),
                 ('Hence find the greatest distance from the rest position on the other side, giving your answer to 3 significant figures.',
                  [['M1', 'uses the second stationary value, %s = π + arctan %s' % (wt, fr(T))], ['A1', 't = %s' % wk(t1 + step, 4)], ['A1', '%s cm (the model gives d = -%s)' % (sf(d2), sf(d2))]]),
                 ('Show that, according to the model, each greatest distance from the rest position is the same multiple of the one before, and state this multiple to 3 significant figures.',
                  [['M1', 'the stationary values of t are %s apart, and |sin %s| is the same at each one' % (P(R_(1, w)), wt)], ['A1', 'multiple e^(-%s × %s) = %s' % (ks, P(R_(1, w)), sf(math.exp(-kd * step)))]]),
                 ('Find the number of times the distance from the rest position reaches a greatest value of at least %d cm.' % lim,
                  [['M1', 'greatest distances %s' % ', '.join(wk(abs(f(t1 + i * step))) for i in range(max(0, n - 2), n + 1)) if n > 2 else 'finds the greatest distances in turn: %s' % ', '.join(wk(abs(f(t1 + i * step))) for i in range(n + 1))], ['A1', '%d' % n]])]
        assert n >= 2 and abs(abs(f(tn)) - lim) > .01 and abs(abs(f(tn - step)) - lim) > .01
        out.append(damp(q, parts, 'arctan gives the first stationary point only. The others are π/%d apart, so the next one is on the other side. Because the sine has the same size each time, only the exponential changes, and the greatest distances form a geometric sequence.' % w if w > 1 else 'arctan gives the first stationary point only. The others are π apart, so the next one is on the other side. Because the sine has the same size each time, only the exponential changes, and the greatest distances form a geometric sequence.'))
    return out

wheel = F.kind('1.5.8 Trig in context', 'Periodic models', 'fa_wheel_rate', 1810, '2022 P2 Q9')
@F.fam
def f_wheel():
    out = []
    for c, a, T, h, nm in [(35, 32, 12, 51, 'Ferris wheel'), (62, 60, 30, 92, 'observation wheel'), (22, 20, 8, 36, 'Ferris wheel'), (48, 45, 20, 60, 'big wheel'), (27, 25, 10, 47, 'fairground wheel')]:
        w = R_(2, T)  # H = c - a cos(w pi t)
        wt = '((%sπt)/%d)' % ('' if w.p == 1 else w.p, w.q)
        H = lambda t: c - a * cos(float(w) * PI * t)
        t1 = math.acos((c - h) / a) / (float(w) * PI); dur = T - 2 * t1; near(H(t1), h)
        rate = a * float(w) * PI; tr = R_(T, 4)
        q = 'The height, H metres, of a passenger above the ground on a %s is modelled by the equation\nH = %d - %d cos%s   t ≥ 0\nwhere t is the time in minutes after the passenger gets on, and the angle is measured in radians.' % (nm, c, a, wt)
        parts = [('Find the length of time during the first turn of the wheel for which the passenger is more than %d metres above the ground.\nGive your answer to the nearest second.\n%s' % (h, NG),
                  [['M1', '%d - %d cos%s = %d' % (c, a, wt, h)], ['A1', 'cos%s = %s' % (wt, fr(R_(c - h, a)))], ['dM1', 't = %s and, by symmetry, t = %d - %s = %s' % (sf(t1), T, sf(t1), sf(T - t1))], ['A1', '%s minutes = %d minutes %d seconds' % ((sf(dur),) + divmod(round(dur * 60), 60))]]),
                 ('Use calculus to find the greatest rate at which the passenger is rising, in metres per minute, and the height of the passenger at this moment.\nGive the rate to 3 significant figures.',
                  [['M1', 'dH/dt = %d × (%s) sin%s' % (a, P(w), wt)], ['A1', 'greatest when sin%s = 1, so %s metres per minute' % (wt, sf(rate))], ['M1', '%s = π/2, so cos%s = 0' % (wt[1:-1], wt)], ['A1', 'height %d metres' % c]]),
                 ('The wheel is slowed down so that one complete turn takes twice as long.\nWrite down an equation for the new model.', [['B1', 'H = %d - %d cos((%s)/%d)' % ((c, a, 'πt' if (w / 2).p == 1 else '%dπt' % (w / 2).p, (w / 2).q))]])]
        out.append(wheel(q, parts, 'The passenger is above %d metres between two times that are the same distance from the start and the end of the turn. For the fastest rise, dH/dt is itself a sine wave, so its greatest value is just the number in front, and no second derivative is needed.' % h))
    return out

# ================================================================ 1.3.1 Circles
kite = F.kind('1.3.1 Circles', 'Tangents and chords', 'fa_tangent_kite', 1860, '2020 Nov P1 Q11')
@F.fam
def f_kite():
    out = []
    for a, b, r in [(6, 8, 5), (12, 5, 5), (9, -12, 9), (-8, 6, 6), (8, -15, 8), (-5, 5, 4)]:
        d2 = a * a + b * b; L = math.sqrt(d2 - r * r); th = math.acos(r / math.sqrt(d2)); ar = r * L - r * r * th
        eq = 'x^2 + y^2 %s %s %s = 0' % (sgnum(-2 * a) + 'x', sgnum(-2 * b) + 'y', sgnum(d2 - r * r))
        Ls = sd(sqrt(d2 - r * r)); ds = sd(sqrt(d2))
        q = 'The circle C has equation\n%s' % eq
        parts = [('Find\n(i) the coordinates of the centre of C,\n(ii) the radius of C.', [['M1', '(x %s)^2 + (y %s)^2 = ...' % (sgnum(-a), sgnum(-b))], ['A1', 'centre (%d, %d)' % (a, b)], ['A1', 'radius %d' % r]]),
                 ('The tangents from the origin O to C touch C at the points A and B.\nFind the area of the region bounded by OA, OB and the shorter arc AB, giving your answer to 3 significant figures.',
                  [['M1', 'distance from O to the centre M is √(%d^2 + %d^2) = %s' % (abs(a), abs(b), ds)], ['M1', 'uses the right angle between tangent and radius: OA^2 = %d - %d' % (d2, r * r)], ['A1', 'OA = %s, so the kite OAMB has area %d × %s = %s' % (Ls, r, Ls, sf(r * L, 4))],
                   ['M1', 'angle AMB = 2 arccos(%d/%s) = %s radians' % (r, ds, sf(2 * th))], ['dM1', 'kite - sector = %s - (1/2) × %d^2 × %s' % (sf(r * L, 4), r, sf(2 * th))], ['A1', sf(ar)]])]
        out.append(kite(q, parts, 'Draw OA, OB and the two radii. The tangents meet the radii at right angles, so the shape is a kite made of two right-angled triangles. The region is the kite with a sector of the circle taken away, and the angle of the sector is at the centre, in radians.'))
    return out

twok = F.kind('1.3.1 Circles', 'Circles with an unknown constant', 'fa_two_circles_k', 1940, '2024 P2 Q14')
@F.fam
def f_twok():
    out = []
    for a, b, r1, r2, c in [(3, 5, 4, 3, 3), (-2, 4, 5, 2, 6), (4, 1, 5, 3, 0), (1, -2, 6, 2, -4), (5, -3, 3, 7, -6)]:
        # C1 centre (a, b) radius r1 ; C2 centre (k, c) radius r2
        h = b - c; hi = (r1 + r2) ** 2 - h * h; lo = (r1 - r2) ** 2 - h * h
        assert hi > 0
        eq = 'x^2 + y^2 %s %s %s = 0' % (sgnum(-2 * a) + 'x', sgnum(-2 * b) + 'y', sgnum(a * a + b * b - r1 * r1)) if a * a + b * b != r1 * r1 else 'x^2 + y^2 %s %s = 0' % (sgnum(-2 * a) + 'x', sgnum(-2 * b) + 'y')
        c2 = '(x - k)^2 + %s = %d' % ('y^2' if c == 0 else '(y %s)^2' % sgnum(-c), r2 * r2)
        H, Lw = sd(sqrt(hi)), (sd(sqrt(lo)) if lo > 0 else None)
        meet = lambda kk: abs(r1 - r2) < math.hypot(kk - a, h) < r1 + r2
        e = 1e-3
        assert meet(a + math.sqrt(hi) - e) and not meet(a + math.sqrt(hi) + e)
        if lo > 0: assert meet(a + math.sqrt(lo) + e) and not meet(a + math.sqrt(lo) - e)
        else: assert lo < 0 and meet(a)
        ans = ('{k : %d - %s < k < %d + %s}' % (a, H, a, H)) if lo < 0 else '{k : %d - %s < k < %d - %s} ∪ {k : %d + %s < k < %d + %s}' % (a, H, a, Lw, a, Lw, a, H)
        q = 'The circle C_1 has equation\n%s' % eq
        sch = [['B1', 'centre of C_2 is (k, %d) and its radius is %d' % (c, r2)], ['M1', 'distance between centres squared: (k %s)^2 + %d' % (sgnum(-a), h * h)], ['M1', 'two points of intersection when %d - %d < distance < %d + %d' % (max(r1, r2), min(r1, r2), r1, r2)],
               ['A1', '%s(k %s)^2 < %d' % ('%d < ' % lo if lo > 0 else '', sgnum(-a), hi) + ('' if lo > 0 else ', and the other condition always holds because (k %s)^2 + %d > %d' % (sgnum(-a), h * h, (r1 - r2) ** 2))],
               ['dM1', 'square roots, taking both signs: k = %d ± %s%s' % (a, H, ' and k = %d ± %s' % (a, Lw) if lo > 0 else '')], ['A1', ans]]
        parts = [('Find\n(i) the coordinates of the centre of C_1\n(ii) the exact radius of C_1', [['M1', '(x %s)^2 + (y %s)^2 = %d' % (sgnum(-a), sgnum(-b), r1 * r1)], ['A1', 'centre (%d, %d)' % (a, b)], ['A1', 'radius %d' % r1]]),
                 ('The circle C_2 has equation\n%s\nwhere k is a constant.\nGiven that C_1 and C_2 intersect at 2 distinct points, find the range of values of k, writing your answer in set notation.' % c2, sch)]
        out.append(twok(q, parts, 'Two circles cross twice when the distance between their centres is less than the sum of the radii and more than their difference. Most people remember only the first condition. ' + ('Here the second one takes out a gap in the middle, so the answer has two separate parts.' if lo > 0 else 'Here the second one is always true, but you still have to check it.')))
    return out

apol = F.kind('1.3.1 Circles', 'Equation of a circle', 'fa_locus_circle', 1800, 'Spec 3.2 with 10.4 (equation of a circle from a condition on distances)')
@F.fam
def f_apol():
    out = []
    for A_, B_, m in [((-3, 0), (3, 0), 2), ((0, 2), (6, 2), 2), ((1, -4), (1, 4), 3), ((-2, 1), (7, 1), 2), ((0, 0), (8, 0), 3)]:
        a, b = A_; c, d = B_; n = m * m
        # (x-a)^2+(y-b)^2 = n((x-c)^2+(y-d)^2)
        cx, cy = R_(n * c - a, n - 1), R_(n * d - b, n - 1); r2 = cx ** 2 + cy ** 2 - R_(n * (c * c + d * d) - a * a - b * b, n - 1)
        r = sqrt(r2); p = (cx + r, cy); near(math.dist((float(p[0]), float(p[1])), A_), m * math.dist((float(p[0]), float(p[1])), B_)); assert r.is_rational
        coo = lambda u, v: '(%s, %s)' % (fr(u), fr(v))
        OM = sqrt(cx ** 2 + cy ** 2)
        word = {2: 'twice', 3: 'three times'}[m]
        q = 'The points A and B have coordinates (%d, %d) and (%d, %d).\nThe point P(x, y) moves so that its distance from A is always %s its distance from B.' % (a, b, c, d, word)
        pw = lambda v, s_: s_ + '^2' if v == 0 else '(%s %s)^2' % (s_, sgnum(-v))
        parts = [('Show that P moves on a circle, and find the coordinates of its centre and its radius.', [['M1', '%s + %s = %d(%s + %s)' % (pw(a, 'x'), pw(b, 'y'), n, pw(c, 'x'), pw(d, 'y'))], ['A1', 'expands and collects to x^2 + y^2%s%s%s = 0' % tuple('' if v == 0 else ' ' + (sgnum(v) if '/' not in fr(v) else ('- ' if v < 0 else '+ ') + '(%s)' % fr(abs(v))) + s_ for v, s_ in ((-2 * cx, 'x'), (-2 * cy, 'y'), (cx ** 2 + cy ** 2 - r2, '')))], ['dM1', 'completes the square: %s + %s = %s' % (pw(cx, 'x'), pw(cy, 'y'), fr(r2))], ['A1', 'this is the equation of a circle with centre %s' % coo(cx, cy)], ['A1', 'and radius %s' % fr(r)]]),
                 ('Find the greatest possible area of triangle APB as P moves.', [['M1', 'AB has length %d, so the area is greatest when P is as far as possible from the line AB, which passes through the centre' % math.dist(A_, B_)], ['A1', '(1/2) × %d × %s = %s' % (math.dist(A_, B_), pfr(r), fr(R_(int(math.dist(A_, B_))) * r / 2))]])]
        out.append(apol(q, parts, 'Square the distances straight away: %s the distance means %d times the distance squared. Forgetting to square the %d is the usual slip. For part (b), the centre lies on the line AB, so the furthest P can get from that line is one radius.' % (word, n, m)))
    return out
