"""Grade fill 5 (26 Dec 2026): more A kinds on February mock topics with only one or two.
Pure topics 1.3.3, 1.5.1 to 1.5.4, 1.7.1, 1.8.1 and 1.10.1 to 1.10.3. See t_fill1.py and docs/mock-bank/grade-fill.md."""
import math
from math import sin, cos, tan, log, exp, pi as PI, sqrt as rt
from sympy import Rational as R_, sqrt, symbols, expand, nsimplify, S
from fillkit import Fill, NC, NG, quad, near, dp, sf, wk, br, sd, P, degs, rads, roots_of, same, fr, pfr, poly_tight as poly_txt, sgnum

F = Fill(); RATE = F.RATE; register = F.register
x = symbols('x', real=True)


def co1(v, s):
    return s if v == 1 else '-' + s if v == -1 else fr(v) + s


def pm(v, s=''):
    a = abs(v); return (' - ' if v < 0 else ' + ') + (s if a == 1 and s else fr(a) + s)


def vec(*c):
    """components to 3i - j + 2k"""
    out = ''
    for v, u in zip(c, 'ijk'):
        if v == 0: continue
        w = u if abs(v) == 1 else pfr(abs(v)) + u; out += (('-' if v < 0 else '') + w) if not out else ((' - ' if v < 0 else ' + ') + w)
    return out or '0'


# ================================================================ 1.3.3 Parametric modelling
pw = F.kind('1.3.3 Parametric modelling', 'Projectile paths', 'fe_par_clear_wall', 1760, '2024 P2 Q10')
@F.fam
def f_pw():
    out = []
    for u, v, h0, X, H, what, wall in [(12, 14, 1, 18, 9, 'ball', 'fence'), (15, 10, 2, 21, 5, 'stone', 'wall'), (10, 15, R_(3, 2), 20, 10, 'ball', 'hedge'), (20, 12, 1, 30, 9, 'golf ball', 'tree'), (8, 16, 2, 20, 11, 'ball', 'gate')]:
        # x = ut, y = h0 + vt - 5t^2 ; y = h0 + (v/u)x - (5/u^2)x^2
        a, b = R_(v, u), R_(5, u * u); Y = h0 + a * X - b * X * X; assert abs(Y - H) > R_(1, 5); T = (v + rt(v * v + 20 * float(h0))) / 10; assert X < u * T
        top = h0 + R_(v * v, 20)
        q = 'The path of a %s is modelled by the parametric equations\nx = %dt,   y = %s + %dt - 5t^2\nwhere x metres is the horizontal distance and y metres is the vertical height of the %s above horizontal ground, t seconds after it is thrown.' % (what, u, fr(S(h0)), v, what)
        parts = [('Show that the path of the %s has equation\ny = %s + %sx - %sx^2' % (what, fr(S(h0)), pfr(a) if a != 1 else '', pfr(b)), [['M1', 't = x/%d substituted into y' % u], ['A1*', 'y = %s + %d(x/%d) - 5(x/%d)^2, simplified with no errors seen' % (fr(S(h0)), v, u, u)]]),
                 ('Find, according to the model, the greatest height of the %s above the ground.' % what, [['M1', 'dy/dt = %d - 10t = 0, or completes the square' % v], ['A1', '%g m' % float(top)]]),
                 ('A vertical %s of height %d m stands on the ground %d m horizontally from the point where the %s is thrown. The path of the %s is at right angles to the %s.\nDetermine whether, according to the model, the %s passes over the %s.' % (wall, H, X, what, what, wall, what, wall), [['M1', 'y at x = %d' % X], ['A1', 'y = %s' % wk(float(Y), 3)], ['A1ft', '%s %s %d, so the %s %s' % (wk(float(Y), 3), '>' if Y > H else '<', H, what, 'passes over the %s' % wall if Y > H else 'does not pass over the %s' % wall)]]),
                 ('Give one limitation of the model.', [['B1', 'for example, it ignores air resistance, or it treats the %s as a particle with no size' % what]])]
        out.append(pw(q, parts, 'Use the Cartesian equation for the %s, because you know its distance and not the time. Then compare two heights and finish with a sentence that answers the question.' % wall))
    return out

ps = F.kind('1.3.3 Parametric modelling', 'Straight-line motion', 'fe_par_two_ships', 1790, 'Spec 3.4 (parametric equations in modelling, two moving points; layout of 2024 P2 Q10)')
@F.fam
def f_ps():
    out = []
    # A = (a1 + p1 t, a2 + p2 t), B similarly ; relative d + w t
    for A, vA, B, vB, w in [((0, 2), (3, 1), (10, 10), (-1, -1), 'ships'), ((1, 0), (2, 3), (9, 6), (0, 1), 'boats'), ((-4, 5), (4, -1), (6, -3), (-1, 4), 'drones'), ((0, 0), (5, 2), (12, 10), (1, -2), 'ships'), ((3, 1), (1, 4), (11, 3), (-3, 2), 'aircraft')]:
        d = (B[0] - A[0], B[1] - A[1]); w_ = (vB[0] - vA[0], vB[1] - vA[1]); a = w_[0] ** 2 + w_[1] ** 2; b = 2 * (d[0] * w_[0] + d[1] * w_[1]); c = d[0] ** 2 + d[1] ** 2
        t0 = R_(-b, 2 * a); m = c - R_(b * b, 4 * a); assert t0 > 0 and m > 0; assert min(a * (i / 1000) ** 2 + b * i / 1000 + c for i in range(20000)) >= float(m) - 1e-9
        ln = lambda p, v: '%s' % (poly_txt([(p, '')]) if v == 0 else (fr(S(p)) + pm(v, 't') if p else co1(v, 't')))
        one = {'ships': 'ship', 'boats': 'boat', 'drones': 'drone', 'aircraft': 'aircraft'}[w]
        q = 'The positions of two %s, A and B, t hours after noon are modelled by the parametric equations\nA:   x = %s,   y = %s\nB:   x = %s,   y = %s\nwhere x and y are measured in kilometres and t ≥ 0' % (w, ln(A[0], vA[0]), ln(A[1], vA[1]), ln(B[0], vB[0]), ln(B[1], vB[1]))
        parts = [('Find a Cartesian equation for the path of A.', [['M1', 'eliminates t'], ['A1', 'y - %s = %s(x - %s), or equivalent' % (br(S(A[1])) if A[1] < 0 else A[1], pfr(R_(vA[1], vA[0])), br(S(A[0])) if A[0] < 0 else A[0])]]),
                 ('Show that the distance, D km, between the two %s satisfies\nD^2 = %s' % (w, poly_txt([(a, 't^2'), (b, 't'), (c, '')])), [['M1', 'differences in position: %s and %s' % (ln(d[0], w_[0]), ln(d[1], w_[1]))], ['A1*', 'squares, adds and simplifies with no errors seen']]),
                 ('Find the least distance between the two %s, giving your answer as an exact value, and the value of t when it occurs.' % w, [['M1', 'completes the square or differentiates D^2'], ['A1', 't = %s' % fr(t0)], ['A1', 'D = %s km' % sd(sqrt(m))]])]
        out.append(ps(q, parts, 'The two paths crossing does not mean that the %s meet, because they may be there at different times. Work with the distance at the same t. D is least when D^2 is least, so there is no need to deal with a square root.' % w))
    return out

pc = F.kind('1.3.3 Parametric modelling', 'Paths and tracks', 'fe_par_big_wheel', 1770, 'Spec 3.4 (circular motion modelled by parametric equations; layout of 2024 P2 Q10)')
@F.fam
def f_pc():
    out = []
    for r, c, T, H, w in [(20, 22, 10, 32, 'big wheel'), (30, 33, 12, 48, 'big wheel'), (12, 14, 6, 20, 'fairground wheel'), (50, 55, 20, 80, 'observation wheel'), (8, 9, 4, 13, 'water wheel')]:
        # x = r sin(2πt/T), y = c - r cos(2πt/T); above H : cos < -(H-c)/r = -1/2
        k = (H - c) / r; assert abs(k - .5) < 1e-9; t1 = R_(T, 3); wt = P(R_(2, T)) + 't' if R_(2, T).p != 1 or True else ''
        wt = {10: '(πt)/5', 12: '(πt)/6', 6: '(πt)/3', 20: '(πt)/10', 4: '(πt)/2'}[T]; near(c - r * cos(2 * PI * float(t1) / T), H)
        q = 'A point P on the rim of a %s is modelled by the parametric equations\nx = %d sin(%s),   y = %d - %d cos(%s)\nwhere x metres is the horizontal distance of P from the vertical line through the centre, y metres is the height of P above the ground and t minutes is the time after the wheel starts to turn.' % (w, r, wt, c, r, wt)
        parts = [('Show that P moves on a circle and state its radius and the height of its centre above the ground.', [['M1', 'uses sin^2 θ + cos^2 θ = 1 with sin θ = x/%d and cos θ = (%d - y)/%d' % (r, c, r)], ['A1', 'x^2 + (y - %d)^2 = %d' % (c, r * r)], ['A1', 'radius %d m, centre %d m above the ground' % (r, c)]]),
                 ('Find the time taken for one complete turn.', [['B1', '%s = 2π, so %d minutes' % (wt, T)]]),
                 ('Find the length of time in each turn for which P is more than %d m above the ground.' % H, [['M1', '%d - %d cos(%s) = %d, so cos(%s) = -1/2' % (c, r, wt, H, wt)], ['A1', 't = %s and t = %s' % (fr(t1), fr(T - t1))], ['A1', '%s minutes' % fr(T - 2 * t1)]])]
        out.append(pc(q, parts, 'Get sin and cos on their own, square them and add. For part (c) find both times in one turn when the height is exactly %d m, then subtract.' % H))
    return out

# ================================================================ 1.5.1 Small-angle approximations
sl = F.kind('1.5.1 Small-angle approximations', 'Small-angle approximations', 'fe_small_limit_consts', 1780, '2025 P2 Q6')
@F.fam
def f_sl():
    out = []
    # (1 - cos(aθ)) / (θ tan(bθ)) -> a^2/(2b) ; with + ; find positive constant a so the limit is L
    for b, a, e_ in [(2, 6, 3), (3, 6, 1), (1, 4, 5), (4, 8, 2), (5, 10, 3)]:
        L = R_(a * a, 2 * b); f = lambda t: (1 - cos(a * t)) / (t * tan(b * t)); near(f(1e-3), L, 1e-3)
        # part b: sin e θ + ... : value of (cos aθ - 1 + eθ... )
        g = lambda t: (1 - cos(a * t) + sin(e_ * t) ** 2) / (t * tan(b * t)); L2 = (R_(a * a, 2) + e_ ** 2) / b; near(g(1e-3), L2, 1e-3)
        bt = 'θ' if b == 1 else '%dθ' % b; et = 'θ' if e_ == 1 else '%dθ' % e_
        q = 'Given that θ is small and measured in radians,'
        parts = [('show that, for a positive constant k,\n(1 - cos kθ)/(θ tan %s) ≈ (k^2)/%d' % (bt, 2 * b), [['M1', 'uses cos kθ ≈ 1 - (k^2 θ^2)/2 and tan %s ≈ %s' % (bt, bt)], ['A1', '((k^2 θ^2)/2)/(θ × %s)' % bt], ['A1*', 'cancels θ^2 to reach (k^2)/%d' % (2 * b)]]),
                 ('Given that the approximate value in part (a) is %s, find the value of k.' % fr(L), [['B1', 'k = %d, as k is positive' % a]]),
                 ('For this value of k, find the approximate value of\n(1 - cos kθ + sin^2 %s)/(θ tan %s)' % (et, bt), [['M1', 'uses sin %s ≈ %s, so sin^2 %s ≈ %sθ^2' % (et, et, et, '' if e_ == 1 else e_ ** 2)], ['A1', '%s + %s = %s' % (fr(L), fr(R_(e_ ** 2, b)), fr(L2))]])]
        out.append(sl(q, parts, 'The coefficient of θ is squared along with θ in the cosine approximation. Every term should end up with θ^2, which cancels.'))
    return out

sg = F.kind('1.5.1 Small-angle approximations', 'Small-angle approximations', 'fe_small_solve', 1760, '2023 P1 Q4')
@F.fam
def f_sg():
    out = []
    # a cos(kθ) + b sin θ = c, small root
    for a, k, b, c in [(1, 3, 2, 1.1), (2, 2, 5, 2.3), (4, 1, 3, 4.2), (3, 2, 4, 3.3), (5, 2, 6, 5.4)]:
        # a(1 - k²θ²/2) + bθ = c -> (a k²/2) θ² - bθ + (c - a) = 0
        A = R_(a * k * k, 2); B = b; C = nsimplify(round(c - a, 6)); D = B * B - 4 * float(A) * float(C); assert D > 0; t = (B - rt(D)) / (2 * float(A)); t2 = (B + rt(D)) / (2 * float(A))
        true = min((r for r in roots_of(lambda v: a * cos(k * v) + b * sin(v) - c, 0, .5)), key=lambda r: abs(r - t)); pe = abs(t - true) / true * 100
        t4 = float('%.4g' % t); assert pe > .005
        m = 1
        while any((v * m) != int(v * m) for v in (A, C)): m += 1
        qd = poly_txt([(A * m, 'θ^2'), (-B * m, 'θ'), (C * m, '')]); kt = 'θ' if k == 1 else '%dθ' % k
        q = 'It is given that θ is small, is measured in radians and satisfies the equation\n%scos %s + %d sin θ = %g' % ('' if a == 1 else '%d ' % a, kt, b, c)
        parts = [('Use small angle approximations to show that\n%s ≈ 0' % qd, [['M1', 'uses cos %s ≈ 1 - (%s)^2/2 and sin θ ≈ θ' % (kt, kt)], ['A1*', '%s(1 - %sθ^2) + %dθ ≈ %g, rearranged with no errors seen' % ('' if a == 1 else a, '' if k * k == 2 else pfr(R_(k * k, 2)), b, c)]]),
                 ('Hence find an approximate value for θ, giving your answer to 3 significant figures and a reason for your choice.', [['M1', 'solves the quadratic: θ = %s and θ = %s' % (wk(t, 3), wk(t2, 3))], ['A1', 'θ = %s, because θ is small' % sf(t)]]),
                 ('Without solving the original equation, explain how you could check that your answer to part (b) is close to a solution.', [['B1', 'substitute it into %scos %s + %d sin θ, in radians, and see that the result is close to %g' % ('' if a == 1 else '%d ' % a, kt, b, c)]])]
        near(a * cos(k * t) + b * sin(t), c, 2e-2)
        out.append(sg(q, parts, 'The trig equation turns into a quadratic. It gives two values, but the approximations only hold for small angles, so the larger one is not reliable.'))
    return out

# ================================================================ 1.5.2 Trig graphs and exact values
tk = F.kind('1.5.2 Trig graphs and exact values', 'Trig graphs', 'fe_trig_symmetry_sum', 1760, 'Spec 5.3 (symmetry and periodicity of the graphs, without solving; layout of 2025 P2 Q13)')
@F.fam
def f_tk():
    out = []
    for fn, n, m, lab in [('sin', 1, 0.4, 'α'), ('cos', 1, 0.7, 'α'), ('sin', 2, 0.6, 'α'), ('cos', 2, 0.3, 'α'), ('sin', 3, 0.8, 'α')]:
        # f(nx)=m on 0..360 ; α smallest
        al = (math.degrees(math.asin(m)) if fn == 'sin' else math.degrees(math.acos(m))) / n; per = 360 // n
        rts = sorted([al + per * i for i in range(n)] + [((180 / n - al) if fn == 'sin' else (per - al)) + per * i for i in range(n)]); same(roots_of(lambda v: (sin if fn == 'sin' else cos)(math.radians(n * v)) - m, 0, 360, 9000), rts, 1e-4)
        tot = round(sum(rts)); near(sum(rts), tot, 1e-6); nx = 'x' if n == 1 else '%dx' % n
        ex = {('sin', 1): '180° - α', ('cos', 1): '360° - α', ('sin', 2): '90° - α, 180° + α and 270° - α', ('cos', 2): '180° - α, 180° + α and 360° - α', ('sin', 3): '60° - α, 120° + α, 180° - α, 240° + α and 300° - α'}[(fn, n)]
        near(sum(rts), tot); neg = {('sin', 1): '180° + α and 360° - α', ('cos', 1): '180° - α and 180° + α', ('sin', 2): '90° + α, 180° - α, 270° + α and 360° - α', ('cos', 2): '90° - α, 90° + α, 270° - α and 270° + α', ('sin', 3): '60° + α, 120° - α, 180° + α, 240° - α, 300° + α and 360° - α'}[(fn, n)]
        val = lambda s: [eval(p.replace('°', '').replace('α', str(al))) for p in s.replace(' and ', ', ').split(', ')]
        same(sorted(val(ex) + [al]), rts, 1e-6); same(roots_of(lambda v: (sin if fn == 'sin' else cos)(math.radians(n * v)) + m, 0, 360, 9000), sorted(val(neg)), 1e-4)
        q = 'The smallest positive solution, in degrees, of the equation\n%s %s = %g\nis x = α' % (fn, nx, m)
        parts = [('Sketch the graph of y = %s %s for 0 ≤ x ≤ 360°, stating the coordinates of the points where it meets the x-axis.' % (fn, nx), [['B1', 'correct shape with %d complete cycle%s between -1 and 1' % (n, '' if n == 1 else 's')], ['B1', 'x-axis at ' + ', '.join('(%g°, 0)' % ((180 * i / n) if fn == 'sin' else (90 + 180 * i) / n) for i in range((2 * n + 1) if fn == 'sin' else 2 * n))]]),
                 ('Find, in terms of α, all the other solutions of the equation in the interval 0 ≤ x ≤ 360°', [['M1', 'uses a line of symmetry of the graph%s' % ('' if n == 1 else ' and its period of %d°' % per)], ['A1', ex]]),
                 ('Hence state the sum of all the solutions in this interval.', [['B1', '%d°' % tot]]),
                 ('Find, in terms of α, the solutions of the equation\n%s %s = -%g\nin the interval 0 ≤ x ≤ 360°' % (fn, nx, m), [['M1', 'uses the symmetry between the parts of the graph above and below the x-axis'], ['A1', neg]])]
        out.append(tk(q, parts, 'You never need the size of α. Draw the horizontal line on the sketch and measure from the nearest maximum, minimum or zero. The α terms cancel in the total.'))
    return out

ek = F.kind('1.5.2 Trig graphs and exact values', 'Exact values', 'fe_exact_quadrant', 1740, 'Spec 5.3 with 5.5 (exact values in a given quadrant, no calculator; layout of 2019 P1 Q6)')
@F.fam
def f_ek():
    out = []
    for g, num, den, rg, qd, s_, c_ in [('sin', 2, 3, 'π/2 < θ < π', 2, 1, -1), ('cos', -1, 4, 'π < θ < 3π/2', 3, -1, -1), ('sin', -3, 5, '3π/2 < θ < 2π', 4, -1, 1), ('cos', 5, 7, '3π/2 < θ < 2π', 4, -1, 1), ('sin', 1, 5, 'π/2 < θ < π', 2, 1, -1)]:
        v = R_(num, den); o = sqrt(1 - v * v); si, ci = (v, c_ * o) if g == 'sin' else (s_ * o, v); th = math.atan2(float(si), float(ci)) % (2 * PI); near(sin(th), si); lo, hi = {2: (PI / 2, PI), 3: (PI, 1.5 * PI), 4: (1.5 * PI, 2 * PI)}[qd]; assert lo < th < hi
        ta = nsimplify(si / ci).simplify() if hasattr(nsimplify(si / ci), 'simplify') else si / ci
        ta = (si * ci / ci ** 2).nsimplify() if False else __import__('sympy').radsimp(si / ci); other = 'cos' if g == 'sin' else 'sin'; ov = ci if g == 'sin' else si
        # sin(π - θ), cos(θ + π), tan(2π - θ)
        q = NC + 'Given that %s θ = %s and that %s,' % (g, fr(v), rg.replace('3π/2', '(3π)/2'))
        parts = [('find the exact value of %s θ' % other, [['M1', '%s^2 θ = 1 - (%s)^2 = %s' % (other, fr(v), fr(1 - v * v))], ['A1', '%s, which is %s because θ is in quadrant %d' % (sd(ov), 'negative' if ov < 0 else 'positive', qd)]]),
                 ('Find the exact value of tan θ, giving your answer in simplest form.', [['M1', 'tan θ = (sin θ)/(cos θ)'], ['A1', sd(ta)]]),
                 ('Hence write down the exact value of\n(i) sin(π - θ)\n(ii) cos(π + θ)\n(iii) tan(2π - θ)', [['B1ft', '(i) %s' % sd(si)], ['B1ft', '(ii) %s' % sd(-ci)], ['B1ft', '(iii) %s' % sd(-ta)]])]
        near(tan(th), ta); near(tan(2 * PI - th), -ta); near(cos(PI + th), -ci); near(sin(PI - th), si)
        out.append(ek(q, parts, 'The identity gives the size and the quadrant gives the sign. For part (c) think about the graphs: sin is symmetrical about π/2, cos changes sign after a shift of π, and tan(2π - θ) is the same as tan(-θ).'))
    return out

# ================================================================ 1.5.3 Reciprocal and inverse trig
st = F.kind('1.5.3 Reciprocal and inverse trig', 'Reciprocal identities', 'fe_sec_plus_tan', 1780, 'Spec 5.4 with 5.5 (difference of two squares with sec and tan; layout of 2024 P2 Q8)')
@F.fam
def f_st():
    out = []
    for a, b, p in [('sec', 'tan', S(3)), ('cosec', 'cot', S(2)), ('sec', 'tan', R_(1, 2)), ('cosec', 'cot', S(5)), ('sec', 'tan', S(4))]:
        A = (p + 1 / p) / 2; B = (p - 1 / p) / 2; main = 1 / A; oth = B / A
        # sec: cos = 1/A, sin = B/A ; cosec: sin = 1/A, cos = B/A
        idt = 'sec^2 θ ≡ 1 + tan^2 θ' if a == 'sec' else 'cosec^2 θ ≡ 1 + cot^2 θ'; m, o = ('cos', 'sin') if a == 'sec' else ('sin', 'cos')
        near(float(main) ** 2 + float(oth) ** 2, 1); near((1 + float(oth)) / float(main), p)
        q = NC + 'Given that\n%s θ + %s θ = %s' % (a, b, fr(p))
        parts = [('use the identity %s to show that\n%s θ - %s θ = %s' % (idt, a, b, fr(1 / p)), [['M1', '%s^2 θ - %s^2 θ = 1, so (%s θ - %s θ)(%s θ + %s θ) = 1' % (a, b, a, b, a, b)], ['A1*', '%s θ - %s θ = 1 ÷ %s = %s' % (a, b, fr(p), fr(1 / p))]]),
                 ('Hence find the exact value of %s θ and the exact value of %s θ.' % (m, o), [['M1', 'adds the two equations: 2 %s θ = %s' % (a, fr(p + 1 / p))], ['A1', '%s θ = %s' % (m, fr(main))], ['M1', 'subtracts to get %s θ = %s and uses %s θ = %s θ × %s θ' % (b, fr(B), o, b, m)], ['A1', '%s θ = %s' % (o, fr(oth))]]),
                 ('State, with a reason, which quadrant θ is in, where 0 < θ < 2π.', [['B1ft', 'quadrant %d, because sin θ is positive and cos θ is %s' % ((1, 'positive') if oth > 0 else (4, 'positive')) if a == 'cosec' or oth > 0 else 'quadrant 4, because sin θ is negative and cos θ is positive']])]
        out.append(st(q, parts, 'Write the identity as a difference of two squares equal to 1. Then you know the sum and the difference, which is a pair of simultaneous equations.'))
    return out

ar = F.kind('1.5.3 Reciprocal and inverse trig', 'Inverse functions', 'fe_arc_equation', 1770, 'Spec 5.4 (arcsin and arccos as inverse functions, with their ranges; layout of 2019 P1 Q6)')
@F.fam
def f_ar():
    out = []
    # arccos x = k arcsin(x) type: use arccos x = π/2 - arcsin x -> (k+1) arcsin x = π/2 + ...
    for k, c, ans, at in [(2, None, R_(1, 2), 'π/6'), (1, None, sqrt(2) / 2, 'π/4'), (R_(1, 2), None, sqrt(3) / 2, 'π/3'), (5, None, None, 'π/12')]:
        if ans is None: ans = (sqrt(6) - sqrt(2)) / 4
        X = float(ans); near(math.acos(X), float(k) * math.asin(X)); ks = '' if k == 1 else '%s ' % (pfr(k))
        at2 = {2: 'sin(π/6) = 1/2', 1: 'sin(π/4) = (√2)/2', R_(1, 2): 'sin(π/3) = (√3)/2', 5: 'sin(π/12) = sin(π/3 - π/4) = (√6 - √2)/4'}[k]; axt = at2.split(' = ')[-1]
        q = NC + 'y = arcsin x   |x| ≤ 1'
        parts = [('State the range of y.', [['B1', '-π/2 ≤ y ≤ π/2']]),
                 ('Prove that\narccos x = π/2 - y', [['M1', 'x = sin y = cos(π/2 - y)'], ['A1', '-π/2 ≤ y ≤ π/2 gives 0 ≤ π/2 - y ≤ π, which is the range of arccos'], ['A1*', 'so arccos x = π/2 - y']]),
                 ('Hence solve the equation\narccos x = %sarcsin x\ngiving your answer as an exact value.' % ks, [['M1', 'π/2 - y = %sy, so y = %s' % (ks.strip(), at)], ['A1', 'x = %s' % at2]])]
        out.append(ar(q, parts, 'Call one of the inverse functions y, so that both sides are ordinary angles. The range matters in the proof: without it, cos(π/2 - y) = x would not be enough to say which angle arccos x is.'))
    return out

# ================================================================ 1.5.4 Identities
ia = F.kind('1.5.4 Identities', 'Proving identities', 'fe_id_two_fractions', 1770, 'Spec 5.5 (prove, then hence solve; layout of 2022 P2 Q9)')
@F.fam
def f_ia():
    out = []
    D = [('(cos θ)/(1 + sin θ) + (1 + sin θ)/(cos θ)', '2 sec θ', lambda t: cos(t) / (1 + sin(t)) + (1 + sin(t)) / cos(t), lambda t: 2 / cos(t), [['M1', 'common denominator: (cos^2 θ + (1 + sin θ)^2)/(cos θ(1 + sin θ))'], ['M1', 'uses sin^2 θ + cos^2 θ = 1 to get (2 + 2 sin θ)/(cos θ(1 + sin θ))'], ['A1*', 'cancels 1 + sin θ to reach 2/(cos θ) = 2 sec θ']], lambda s: s, '2 sec 2x = 5', lambda v: 2 / cos(2 * v) - 5, 'cos 2x = 2/5', 'x'),
         ('1/(1 - sin θ) + 1/(1 + sin θ)', '2 sec^2 θ', lambda t: 1 / (1 - sin(t)) + 1 / (1 + sin(t)), lambda t: 2 / cos(t) ** 2, [['M1', 'common denominator: ((1 + sin θ) + (1 - sin θ))/((1 - sin θ)(1 + sin θ))'], ['M1', '= 2/(1 - sin^2 θ) and uses 1 - sin^2 θ = cos^2 θ'], ['A1*', '2/(cos^2 θ) = 2 sec^2 θ']], None, '2 sec^2 2x = 6', lambda v: 2 / cos(2 * v) ** 2 - 6, 'cos 2x = ±1/√3', 'x'),
         ('(sin θ)/(1 - cos θ) - (1 - cos θ)/(sin θ)', '2 cot θ', lambda t: sin(t) / (1 - cos(t)) - (1 - cos(t)) / sin(t), lambda t: 2 / tan(t), [['M1', 'common denominator: (sin^2 θ - (1 - cos θ)^2)/(sin θ(1 - cos θ))'], ['M1', 'uses sin^2 θ = 1 - cos^2 θ to get (2 cos θ - 2 cos^2 θ)/(sin θ(1 - cos θ))'], ['A1*', 'cancels 1 - cos θ to reach (2 cos θ)/(sin θ) = 2 cot θ']], None, '2 cot 2x = 3', lambda v: 2 / tan(2 * v) - 3, 'tan 2x = 2/3', 'x'),
         ('1/(cosec θ - 1) + 1/(cosec θ + 1)', '2 tan θ sec θ', lambda t: 1 / (1 / sin(t) - 1) + 1 / (1 / sin(t) + 1), lambda t: 2 * tan(t) / cos(t), [['M1', 'common denominator: (2 cosec θ)/(cosec^2 θ - 1)'], ['M1', 'uses cosec^2 θ - 1 = cot^2 θ'], ['A1*', '(2 cosec θ)/(cot^2 θ) = (2 sin θ)/(cos^2 θ) = 2 tan θ sec θ']], None, '2 tan 2x sec 2x = 3', lambda v: 2 * tan(2 * v) / cos(2 * v) - 3, '3 sin^2 2x + 2 sin 2x - 3 = 0', 'x')]
    for L, Rt, f, g, pr, _, eqR, h, red, v in D:
        for t in (.3, .8, 1.2): near(f(t), g(t))
        gaps = lambda r: abs(h(r)) < 1e-3
        rs = [math.degrees(r) for r in roots_of(lambda u: h(u), .0007, PI - .0007, 20011) if abs(h(r)) < 1e-3]; assert len(rs) in (2, 4), rs
        L2 = L.replace('θ', '2x'); c = eqR.split(' = ')[1]
        q = NC; parts = [('Prove that\n%s ≡ %s' % (L, Rt), pr),
                 ('Hence solve, for 0 < x < 180°, the equation\n%s = %s\ngiving your answers to one decimal place.' % (L2, c), [['M1', 'uses part (a) with θ = 2x: %s' % eqR], ['A1', red], ['M1', 'finds one value of 2x and halves it: x = %s°' % dp(rs[0], 1)], ['A1', 'x = ' + ', '.join('%s°' % dp(r, 1) for r in rs[:-1]) + ' and %s°' % dp(rs[-1], 1)]])]
        out.append(ia(q.rstrip('\n'), parts, 'Start from the more complicated side and make one fraction. In part (b) the angle is 2x, so look for values of 2x between 0 and 360° before you halve.'))
    return out

ig = F.kind('1.5.4 Identities', 'Using identities to solve', 'fe_id_disguised', 1790, 'Spec 5.5 (sec, cosec and cot identities giving a quadratic; layout of 2022 P2 Q9)')
@F.fam
def f_ig():
    out = []
    # a cosec^2 t + b cot t = c with t = x - 20 etc ; quadratic (cot - r1)(cot - r2)
    for fn, sq, a, r1, r2, sh in [('cot', 'cosec', 1, 2, -1, 20), ('tan', 'sec', 1, 3, -2, 10), ('cot', 'cosec', 2, R_(1, 2), -3, 30), ('tan', 'sec', 3, R_(1, 3), 2, -25), ('cot', 'cosec', 1, 4, 1, 15)]:
        # a X^2 - a(r1+r2) X + a r1 r2 = 0 -> a sq^2 = a(r1+r2) X - a r1 r2 + a
        B, C = a * (r1 + r2), a - a * r1 * r2; at = 'x %s %d°' % ('-' if sh > 0 else '+', abs(sh)); X = (lambda d: 1 / tan(d)) if fn == 'cot' else tan
        sols = []
        for r in (r1, r2):
            base = math.degrees(math.atan2(1, float(r)) if fn == 'cot' else math.atan(float(r))) + sh
            sols += [s for s in (base + 180 * i for i in range(-3, 4)) if 0 < s < 360]
        sols.sort(); assert len(sols) == 4
        for s in sols: near(a / ((sin if fn == 'cot' else cos)(math.radians(s - sh)) ** 2), float(B) * X(math.radians(s - sh)) + float(C), 1e-6)
        rhs = poly_txt([(B, 'X'), (C, '')]).replace('X', ' %s(%s)' % (fn, at)).strip(); qd = poly_txt([(a, 'T^2'), (-B, 'T'), (a * r1 * r2, '')])
        q = NC + 'Solve, for 0 < x < 360°, the equation\n%s%s^2 (%s) = %s\ngiving your answers to one decimal place.' % ('' if a == 1 else '%d ' % a, sq, at, rhs)
        sch = [['M1', 'uses %s^2 θ = 1 + %s^2 θ with θ = %s' % (sq, fn, at)], ['A1', '%s = 0, where T = %s(%s)' % (qd, fn, at)], ['M1', 'solves the quadratic: %s(%s) = %s or %s' % (fn, at, fr(S(r1)), fr(S(r2)))], ['M1', 'finds one value of %s and %s %d°' % (at, 'adds' if sh > 0 else 'subtracts', abs(sh))], ['A1', 'any two of the four values below'], ['A1', 'x = ' + ', '.join('%s°' % dp(s, 1) for s in sols[:3]) + ' and %s°' % dp(sols[3], 1)]]
        out.append(ig(q, sch, 'Treat %s as one angle until the very end. There are two values of %s, and each gives two angles in a full turn, so expect four answers.' % (at, fn)))
    return out

# ================================================================ 1.7.1 Standard functions
to = F.kind('1.7.1 Standard functions', 'Tangents and normals', 'fe_tangent_through_point', 1780, 'Spec 7.2 with 7.3 (tangent from the origin; layout of 2020 Nov P1 Q12)')
@F.fam
def f_to():
    out = []
    D = [('ln x', 'x > 0', lambda v: log(v), 'ln p', '1/p', 'ln p = 1', math.e, 'p = e', '1/e', 'y = x/e', '1/x', '0 < k < 1/e', 'two'),
         ('e^(2x)', 'x ∈ ℝ', lambda v: exp(2 * v), 'e^(2p)', '2e^(2p)', 'e^(2p) = 2pe^(2p), and e^(2p) ≠ 0', .5, 'p = 1/2', '2e', 'y = 2ex', '2e^(2x)', 'k > 2e', 'two'),
         ('3^x', 'x ∈ ℝ', lambda v: 3 ** v, '3^p', '3^p ln 3', '3^p = p(3^p) ln 3, and 3^p ≠ 0', 1 / log(3), 'p = 1/(ln 3)', 'e ln 3', 'y = (e ln 3)x', '3^x ln 3', 'k > e ln 3', 'two'),
         ('x^2 + 9', 'x ∈ ℝ', lambda v: v * v + 9, 'p^2 + 9', '2p', 'p^2 + 9 = 2p^2', 3, 'p = 3, as p > 0', '6', 'y = 6x', '2x', 'k > 6 or k < -6', 'two'),
         ('ln 5x', 'x > 0', lambda v: log(5 * v), 'ln 5p', '1/p', 'ln 5p = 1', math.e / 5, 'p = e/5', '5/e', 'y = (5x)/e', '1/x', '0 < k < 5/e', 'two')]
    for fx, dom, f, fp, gp, eq, pv, ps_, m, tl, d, kr, _ in D:
        mv = (f(pv + 1e-6) - f(pv - 1e-6)) / 2e-6; near(f(pv), mv * pv, 1e-6); near(mv, eval(m.replace('e ln 3', 'e*log(3)').replace('2e', '2*e').replace('^', '**'), {'e': math.e, 'log': log}), 1e-6)
        k_in = mv * (.8 if 'k <' in kr and '0 <' in kr else 1.2); assert len(roots_of(lambda v: f(v) - k_in * v, 1e-6 if '>' in dom else -6, 60 if 'ln' in fx else 9, 60000)) == 2
        q = NC + 'The curve C has equation\ny = %s   %s\nThe point P on C has x coordinate p, where p > 0\nThe tangent to C at P passes through the origin.' % (fx, dom)
        parts = [('Find an equation for the tangent to C at P, in terms of p.', [['M1', 'dy/dx = %s' % d], ['A1', 'y - %s = %s(x - p)' % (('(%s)' % fp if '+' in fp else fp), ('(%s)' % gp if '/' in gp or ' ' in gp else gp))]]),
                 ('Hence find the exact value of p and show that the tangent has equation %s' % tl, [['M1', 'uses x = 0 and y = 0: %s' % eq], ['A1', ps_], ['A1*', 'gradient %s, so %s' % (m, tl)]]),
                 ('Deduce the set of values of the constant k for which the equation\n%s = kx\nhas two distinct real roots.' % fx, [['M1', 'compares the line y = kx with the tangent from part (b)'], ['A1', kr]])]
        out.append(to(q, parts, 'You do not know the point yet, so give it a letter and write the tangent in terms of it. Part (c) is about turning the line y = kx round the origin until it just touches the curve.'))
    return out

ta = F.kind('1.7.1 Standard functions', 'Exponentials, logs and trig', 'fe_diff_param_curve', 1750, 'Spec 7.2 (derivatives of e^(kx), ln x and trig functions; layout of 2024 P2 Q6)')
@F.fam
def f_ta():
    out = []
    # y = a x + b ln x + c/x ; stationary at x = p, q -> a x^2 + b x - c = 0
    for a, r1, r2, X in [(2, 1, 3, 2), (1, 2, 5, 4), (3, 1, 4, 2), (4, R_(1, 2), 3, 1), (1, 3, 8, 6)]:
        b = -a * (r1 + r2); c = -a * r1 * r2  # a - |b|/x + ... : a x^2 + b x - c =0 -> c = -a r1 r2
        cc = -c  # y = a x + b ln x - cc/x
        d = lambda v: a + float(b) / v + float(cc) / v ** 2; near(d(float(r1)), 0); near(d(float(r2)), 0); d2 = lambda v: -float(b) / v ** 2 - 2 * float(cc) / v ** 3; assert d2(float(r1)) < 0 < d2(float(r2))
        xi = R_(2 * cc, -b); near(d2(float(xi)), 0)
        q = NC + 'The curve C has equation\ny = %s + a ln x + b/x   x > 0\nwhere a and b are constants.\nC has stationary points where x = %s and where x = %s' % (co1(a, 'x'), fr(S(r1)), fr(S(r2)))
        parts = [('Find the value of a and the value of b.', [['M1', 'dy/dx = %d + a/x - b/(x^2)' % a], ['M1', 'sets dy/dx = 0 and multiplies by x^2: %s + ax - b = 0, with roots %s and %s' % (co1(a, 'x^2'), fr(S(r1)), fr(S(r2)))], ['A1', 'a = %s' % fr(b)], ['A1', 'b = %s' % fr(-cc)]]),
                 ('Determine the nature of each stationary point, giving reasons.', [['M1', 'd^2y/dx^2 = %s/(x^2) - %s/(x^3)' % (fr(-b), fr(2 * cc))], ['A1', 'negative at x = %s, so a maximum' % fr(S(r1))], ['A1', 'positive at x = %s, so a minimum' % fr(S(r2))]]),
                 ('Find the exact x coordinate of the point of inflection of C.', [['B1ft', 'x = %s' % fr(xi)]])]
        near(d(1.7), a + float(b) / 1.7 - float(-cc) / 1.7 ** 2)
        out.append(ta(q, parts, 'Two stationary points give two equations in a and b, or you can match dy/dx = 0 to a quadratic with those two roots. Be careful with b/x: it differentiates to -b/(x^2).'))
    return out

# ================================================================ 1.8.1 Standard integrals
sc = F.kind('1.8.1 Standard integrals', 'Using trig identities', 'fe_int_square_trig', 1760, 'Spec 8.2 (identities before integrating; layout of 2023 P1 Q1)')
@F.fam
def f_sc():
    out = []
    D = [('(sin x + cos x)^2', '1 + sin 2x', lambda v: (sin(v) + cos(v)) ** 2, 'x - (1/2) cos 2x', 'π/4', PI / 4, 'π/4 + 1/2', PI / 4 + .5, 'expands and uses sin^2 x + cos^2 x = 1 and 2 sin x cos x = sin 2x'),
         ('(tan x + 1)^2', 'sec^2 x + 2 tan x', lambda v: (tan(v) + 1) ** 2, 'tan x + 2 ln |sec x|', 'π/4', PI / 4, '1 + ln 2', 1 + log(2), 'expands and uses 1 + tan^2 x = sec^2 x'),
         ('(2 - sin x)^2', '9/2 - 4 sin x - (1/2) cos 2x', lambda v: (2 - sin(v)) ** 2, '(9/2)x + 4 cos x - (1/4) sin 2x', 'π/2', PI / 2, '(9π)/4 - 4', 9 * PI / 4 - 4, 'expands and uses sin^2 x = (1/2)(1 - cos 2x)'),
         ('(1 + 2 cos x)^2', '3 + 4 cos x + 2 cos 2x', lambda v: (1 + 2 * cos(v)) ** 2, '3x + 4 sin x + sin 2x', 'π/3', PI / 3, 'π + (5√3)/2', PI + 2.5 * rt(3), 'expands and uses 4 cos^2 x = 2(1 + cos 2x)'),
         ('(cos x + sec x)^2', '5/2 + (1/2) cos 2x + sec^2 x', lambda v: (cos(v) + 1 / cos(v)) ** 2, '(5/2)x + (1/4) sin 2x + tan x', 'π/4', PI / 4, '(5π)/8 + 5/4', 5 * PI / 8 + 1.25, 'expands to cos^2 x + 2 + sec^2 x and uses cos^2 x = (1/2)(1 + cos 2x)')]
    for a, b, f, I, ht, hi, ans, v, how in D:
        near(quad(f, 0, hi), v)
        q = NC
        parts = [('Show that\n%s ≡ %s' % (a, b), [['M1', how], ['A1*', '%s with no errors seen' % b]]),
                 ('Hence find the exact value of\n∫_(0)^(%s) %s dx' % (ht, a), [['M1', 'integrates at least two terms correctly'], ['A1', I], ['dM1', 'uses the limits 0 and %s in radians' % ht], ['A1', ans]])]
        out.append(sc(q.rstrip('\n'), parts, 'You cannot integrate a squared bracket of trig functions directly. Part (a) turns it into a sum of standard results, and each of those is integrated separately.'))
    return out

fd = F.kind('1.8.1 Standard integrals', 'Exponentials, logs and trig', 'fe_int_twice', 1780, 'Spec 8.2 (integrating twice to find a curve; layout of 2025 P2 Q2)')
@F.fam
def f_fd():
    out = []
    # f'' = a e^{kx} + b sin/cos mx ; f'(0) = c, f(0) = d
    for a, k, b, tr, m, c, d in [(4, 2, 9, 'cos', 3, 5, 3), (9, 3, 4, 'sin', 2, 0, 5), (8, -2, 6, 'cos', 1, 1, 4), (2, -1, 12, 'sin', 2, -5, 1), (16, 4, 5, 'cos', 1, 7, -2)]:
        # f' = a/k e^{kx} + (b/m) sin mx or -(b/m) cos mx + C1
        i1 = R_(a, k); i2 = R_(a, k * k); j1 = R_(b, m); j2 = R_(b, m * m); C1 = c - i1 - (0 if tr == 'cos' else -j1); C2 = d - i2 - (-j2 if tr == 'cos' else 0)
        F_ = lambda v: float(i2) * exp(k * v) + (-float(j2) * cos(m * v) if tr == 'cos' else -float(j2) * sin(m * v)) + float(C1) * v + float(C2)
        h = 1e-4; near((F_(.7 + h) - 2 * F_(.7) + F_(.7 - h)) / h ** 2, a * exp(k * .7) + b * (cos if tr == 'cos' else sin)(m * .7), 1e-4); near(F_(0), d); near((F_(h) - F_(-h)) / (2 * h), c, 1e-5)
        kx = {1: 'x', -1: '-x'}.get(k, '%dx' % k); mx = 'x' if m == 1 else '%dx' % m; ex = 'e^%s' % (kx if kx == 'x' else '(%s)' % kx)
        t1 = '%s%s%s' % (co1(i1, ex), pm(j1, ' sin ' + mx) if tr == 'cos' else pm(-j1, ' cos ' + mx), pm(C1) if C1 else '')
        t2 = '%s%s%s%s' % (co1(i2, ex), pm(-j2, ' cos ' + mx) if tr == 'cos' else pm(-j2, ' sin ' + mx), pm(C1, 'x') if C1 else '', pm(C2) if C2 else '')
        t1, t2 = t1.replace('  ', ' '), t2.replace('  ', ' ')
        q = 'The curve C has equation y = f(x), where\nf\'\'(x) = %s + %d %s %s' % (co1(a, ex), b, tr, mx)
        parts = [("Given that f'(0) = %d, find f'(x)." % c, [['M1', 'integrates at least one term correctly'], ['A1', '%s%s + c' % (co1(i1, ex), pm(j1, ' sin ' + mx).replace('  ', ' ') if tr == 'cos' else pm(-j1, ' cos ' + mx).replace('  ', ' '))], ['M1', "uses f'(0) = %d, with e^0 = 1%s" % (c, '' if tr == 'cos' else ' and cos 0 = 1')], ['A1', "f'(x) = %s" % t1]]),
                 ('Given also that C crosses the y-axis at (0, %d), find f(x).' % d, [['M1', "integrates f'(x), with a new constant"], ['A1ft', 'all terms in x correct'], ['A1', 'f(x) = %s' % t2]])]
        out.append(fd(q, parts, 'There is a constant each time you integrate. Find the first one before you integrate again, because it turns into a term in x.'))
    return out

# ================================================================ 1.10.1 Magnitude and direction
ml = F.kind('1.10.1 Magnitude and direction', 'Magnitude and unit vectors', 'fe_min_magnitude', 1770, 'Spec 10.2 (least magnitude of a + λb; layout of 2018 P2 Q2)')
@F.fam
def f_ml():
    out = []
    for a, b in [((7, 1), (-1, 2)), ((4, 8), (1, -3)), ((4, 1, 3), (-1, 1, -1)), ((8, 1), (-2, 1)), ((5, -1, 1), (1, -2, -1))]:
        A = sum(v * v for v in b); B = 2 * sum(p * q for p, q in zip(a, b)); C = sum(v * v for v in a); l0 = R_(-B, 2 * A); m = C - R_(B * B, 4 * A); v = [p + l0 * q for p, q in zip(a, b)]; assert sum(p * q for p, q in zip(v, b)) == 0 and m > 0
        mag = sd(sqrt(m)); 
        q = 'The vectors a and b are given by\na = %s\nb = %s\nThe vector r is given by r = a + λb, where λ is a constant.' % (vec(*a), vec(*b))
        parts = [('Show that |r|^2 = %s' % poly_txt([(A, 'λ^2'), (B, 'λ'), (C, '')]), [['M1', 'r has components %s' % ', '.join(fr(S(p)) + pm(t, 'λ') for p, t in zip(a, b))], ['A1*', 'squares, adds and simplifies with no errors seen']]),
                 ('Hence find the least possible magnitude of r, giving your answer as an exact value.', [['M1', 'completes the square or differentiates'], ['A1', 'λ = %s' % fr(l0)], ['A1', '|r| = %s' % mag]]),
                 ('Find a unit vector in the direction of r when |r| has its least value.', [['M1', 'r = %s, divided by %s' % (vec(*[nsimplify(t) for t in v]).replace('/', '/') if all(S(t).q == 1 for t in v) else ' and '.join(fr(t) for t in v), mag)], ['A1', '(%s)/(%s)' % (vec(*v), mag)]])]
        if not all(S(t).q == 1 for t in v): continue
        out.append(ml(q, parts, 'The magnitude has a square root, but it is least when the square of it is least, so work with the quadratic in λ.'))
    return out

md = F.kind('1.10.1 Magnitude and direction', 'Direction', 'fe_direction_unknown', 1750, 'Spec 10.2 (direction and magnitude with an unknown; layout of 2023 P1 Q3)')
@F.fam
def f_md():
    out = []
    # p = (k, k+c), |p| = m ; and p makes angle ; a = (k, 2k + c)
    for c, k, k2 in [(1, 3, None), (7, 5, None), (2, 6, None), (3, 9, None), (4, 12, None)]:
        # |k i + (k + c) j|^2 = M ; roots k and -(k+c)
        M = k * k + (k + c) ** 2; m = sqrt(M); o = -(k + c); th1 = math.degrees(math.atan2(k + c, k)); th2 = math.degrees(math.atan2(o + c, o)) % 360
        ang = (th2 - th1) if th2 - th1 <= 180 else 360 - (th2 - th1)
        q = 'The vector a is given by\na = ci + (c + %d)j\nwhere c is a constant.\nGiven that |a| = %s' % (c, sd(m))
        parts = [('find the two possible values of c.', [['M1', 'c^2 + (c + %d)^2 = %d' % (c, M)], ['A1', 'c^2 + %dc - %d = 0' % (c, k * (k + c))], ['A1', 'c = %d and c = %d' % (k, o)]]),
                 ('For each value of c, find the angle that a makes with the positive x direction, measured anticlockwise, giving your answers to one decimal place.', [['M1', 'c = %d: tan θ = %d/%d with θ in the first quadrant' % (k, k + c, k)], ['A1', '%s°' % dp(th1, 1)], ['A1', 'c = %d: a = %s is in the third quadrant, so %s°' % (o, vec(o, o + c), dp(th2, 1))]]),
                 ('Find the angle between the two possible vectors, giving your answer to one decimal place.', [['M1', '%s° - %s°, taken from 360° if it is more than 180°' % ('%.2f' % th2, '%.2f' % th1)], ['A1', '%s°' % dp(ang, 1)]])]
        out.append(md(q, parts, 'Draw the vector before you give an angle. A calculator gives the same value of inverse tan for opposite quadrants, so the sketch tells you when to add 180°.'))
    return out

# ================================================================ 1.10.2 Vector operations
vp = F.kind('1.10.2 Vector operations', 'Vector geometry', 'fe_vec_collinear_ratio', 1780, '2022 P1 Q9')
@F.fam
def f_vp():
    out = []
    # triangle OAB; M on OA with OM = p a ; N on AB with AN:NB = m:n ; P on OB extended: OP = t b, M, N, P collinear
    for p, m, n in [(R_(1, 2), 1, 3), (R_(1, 3), 1, 4), (R_(2, 3), 1, 5), (R_(1, 2), 2, 5), (R_(3, 4), 1, 6)]:
        s = R_(m, m + n); # N = (1-s)a + s b ; M = p a ; MN = (1-s-p) a + s b ; P = M + λ MN: a: p + λ(1-s-p)=0
        ca = 1 - s - p
        if ca == 0: continue
        lam = -p / ca; t = lam * s
        if not (t < 0): pass
        side = 'O' if t < 0 else 'B'
        ratioOM = '%d : %d' % (p.p, p.q - p.p)
        q = 'In the triangle OAB, vec(OA) = a and vec(OB) = b.\nThe point M lies on OA such that OM : MA = %s\nThe point N lies on AB such that AN : NB = %d : %d\nThe line MN and the line OB, both extended, meet at the point P.' % (ratioOM, m, n)
        f2 = lambda u, v: ('%sa' % ('' if u == 1 else '-' if u == -1 else pfr(u)) if u else '') + ((pm(v, '') if False else (' + ' if v > 0 else ' - ') + ('' if abs(v) == 1 else pfr(abs(v))) + 'b') if v else '')
        parts = [('Show that vec(MN) = %s' % f2(ca, s), [['M1', 'vec(MN) = vec(MA) + vec(AN) = %sa + %s(b - a)' % (pfr(1 - p), pfr(s))], ['A1*', 'collects terms with no errors seen']]),
                 ('Given that vec(OP) = μb, where μ is a constant, find the value of μ.', [['M1', 'vec(MP) = μb - %sa is a multiple of vec(MN)' % pfr(p)], ['M1', 'compares coefficients of a: -%s = %s × λ, so λ = %s' % (fr(p), fr(ca), fr(lam))], ['A1', 'μ = %s × %s = %s' % (br(lam) if lam < 0 else fr(lam), fr(s), fr(t))]]),
                 ('Describe the position of P on the line through O and B.', [['B1ft', 'vec(OP) = %sb, so P is on %s, with OP = %s × OB' % ('(%s)' % fr(t) if t < 0 or t.q != 1 else fr(t), 'BO extended beyond O' if t < 0 else 'OB extended beyond B', fr(abs(t)))]])]
        near(float(p + lam * ca), 0)
        out.append(vp(q, parts, 'P is on two lines, so write its position in two ways. The a parts must match and the b parts must match, which gives two equations for two unknowns.'))
    return out

va = F.kind('1.10.2 Vector operations', 'Vector geometry', 'fe_vec_parallelogram_proof', 1760, 'Spec 10.5 (a geometric proof with vectors; layout of 2022 P1 Q9)')
@F.fam
def f_va():
    out = []
    D = [('OABC is a quadrilateral with vec(OA) = 2a, vec(OB) = 2b and vec(OC) = 2c.\nThe points P, Q, R and S are the midpoints of OA, AB, BC and OC respectively.', [('Find vec(PQ) and vec(SR) in terms of a, b and c.', [['M1', 'P has position vector a and Q has position vector a + b'], ['A1', 'vec(PQ) = b'], ['A1', 'R has position vector b + c and S has position vector c, so vec(SR) = b']]), ('Hence prove that PQRS is a parallelogram.', [['M1', 'states that vec(PQ) = vec(SR)'], ['A1', 'PQ and SR are parallel and equal in length, so PQRS is a parallelogram']]), ('Given also that PQRS is a rhombus, show that |b| = |c - a|', [['M1', 'vec(PS) = c - a'], ['A1', 'all the sides of a rhombus are equal, so |vec(PQ)| = |vec(PS)|, which gives |b| = |c - a|']])], 'Use position vectors for all four midpoints first. One pair of opposite sides that are equal as vectors is enough for a parallelogram.'),
         ('OACB is a parallelogram with vec(OA) = a and vec(OB) = b.\nThe point M is the midpoint of AC.\nThe line OM meets AB at the point X.', [('Find vec(OM) in terms of a and b.', [['B1', 'vec(OM) = a + (1/2)b']]), ('Given that vec(OX) = λ vec(OM) and vec(AX) = μ vec(AB), find the value of λ and the value of μ.', [['M1', 'vec(OX) = λa + (λ/2)b and vec(OX) = a + μ(b - a)'], ['M1', 'compares coefficients: λ = 1 - μ and λ/2 = μ'], ['A1', 'λ = 2/3 and μ = 1/3']]), ('Hence find the ratio of the area of triangle OAX to the area of the parallelogram OACB.', [['M1', 'AX is 1/3 of AB, so triangle OAX is 1/3 of triangle OAB'], ['A1', '1 : 6']])], 'a and b are not parallel, so their coefficients can be compared separately. For the areas, the two triangles have the same height from O.'),
         ('In the triangle OAB, vec(OA) = a and vec(OB) = b.\nThe point M is the midpoint of AB and the point N is the midpoint of OA.\nThe point G lies on OM such that OG : GM = 2 : 1', [('Show that vec(OG) = (1/3)(a + b)', [['M1', 'vec(OM) = (1/2)(a + b)'], ['A1*', 'vec(OG) = (2/3) × (1/2)(a + b) = (1/3)(a + b)']]), ('Prove that B, G and N lie on a straight line.', [['M1', 'vec(BG) = (1/3)(a + b) - b = (1/3)(a - 2b)'], ['M1', 'vec(BN) = (1/2)a - b = (1/2)(a - 2b)'], ['A1', 'vec(BG) = (2/3) vec(BN), so they are parallel and share the point B, so B, G and N lie on a straight line']]), ('State the ratio BG : GN', [['B1', '2 : 1']])], 'For three points on a line, show that two of the vectors are multiples of each other and say which point they share. Both statements are needed.'),
         ('OABC is a trapezium with vec(OA) = a, vec(OC) = c and vec(CB) = 3a.\nThe diagonals OB and AC meet at the point X.', [('Find vec(OB) and vec(AC) in terms of a and c.', [['B1', 'vec(OB) = 3a + c'], ['B1', 'vec(AC) = c - a']]), ('Use a vector method to find the ratio OX : XB', [['M1', 'vec(OX) = λ(3a + c) and vec(OX) = a + μ(c - a)'], ['M1', 'compares coefficients: 3λ = 1 - μ and λ = μ'], ['A1', 'λ = 1/4'], ['A1', 'OX : XB = 1 : 3']]), ('Hence state the ratio AX : XC', [['B1ft', 'μ = 1/4, so AX : XC = 1 : 3']])], 'X is on both diagonals, so write vec(OX) once along OB and once by going to A and then along AC.')]
    for l, m in [(2 / 3, 1 / 3)]: near(l, 1 - m); near(l / 2, m)
    near(3 * .25, 1 - .25)
    return [va(q, p, e) for q, p, e in D]

# ================================================================ 1.10.3 Position vectors
vr = F.kind('1.10.3 Position vectors', 'Position vectors and distances', 'fe_pos_shape', 1770, '2023 P2 Q6')
@F.fam
def f_vr():
    out = []
    # A, B, C with AB ⟂ BC ; D so that ABCD rectangle ; centre ; area
    for A, u, v in [((1, 2, -1), (2, 1, 2), (1, 2, -2)), ((3, 0, 4), (2, 2, 1), (2, -1, -2)), ((-1, 5, 2), (1, 4, 0), (4, -1, 3)), ((2, -3, 1), (3, 0, 1), (1, 5, -3)), ((0, 4, -2), (1, 2, 3), (3, 0, -1))]:
        dot = sum(p * q for p, q in zip(u, v)); assert dot == 0, (u, v)
        B = tuple(p + q for p, q in zip(A, u)); C = tuple(p + q for p, q in zip(B, v)); D = tuple(p + q for p, q in zip(A, v)); L = lambda w: sum(t * t for t in w); w = tuple(p + q for p, q in zip(u, v)); assert L(w) == L(u) + L(v)
        area = sqrt(L(u) * L(v)); M = tuple(R_(p + q, 2) for p, q in zip(A, C))
        q = 'Relative to a fixed origin O,\n• the point A has position vector %s\n• the point B has position vector %s\n• the point C has position vector %s' % (vec(*A), vec(*B), vec(*C))
        parts = [('Show that angle ABC is a right angle.', [['M1', 'finds vec(AB) = %s and vec(BC) = %s' % (vec(*u), vec(*v))], ['M1', '|vec(AB)|^2 = %d, |vec(BC)|^2 = %d and |vec(AC)|^2 = %d' % (L(u), L(v), L(w))], ['A1', '%d + %d = %d, so by the converse of Pythagoras\' theorem angle ABC is 90°' % (L(u), L(v), L(w))]]),
                 ('The point D is such that ABCD is a rectangle.\nFind the position vector of D.', [['M1', 'vec(OD) = vec(OA) + vec(BC)'], ['A1', vec(*D)]]),
                 ('Find the exact area of the rectangle.', [['M1', '√%d × √%d' % (L(u), L(v))], ['A1', sd(area)]]),
                 ('The points A, B, C and D all lie on a circle.\nFind the exact area of the circle.', [['M1', 'AC is a diameter, so the radius is (1/2)√%d' % L(w)], ['A1', P(R_(L(w), 4))]])]
        out.append(vr(q, parts, 'Find all three side lengths and test Pythagoras. For D, go round the rectangle in order: from A to D is the same vector as from B to C.'))
    return out

vt = F.kind('1.10.3 Position vectors', 'Position vectors and distances', 'fe_pos_on_line', 1750, '2018 P2 Q2')
@F.fam
def f_vt():
    out = []
    # P on line AB extended with |AP| = k|AB|... find P s.t. OP = given distance: P = A + t u, |P|^2 = M two values
    for A, u, t1 in [((1, -2, 2), (1, 2, 1), 2), ((4, 1, -1), (-1, 1, 2), 3), ((2, 0, 5), (1, 1, -2), 4), ((3, -1, 0), (-2, 1, 1), 2), ((0, 3, 1), (2, -1, 1), 1)]:
        P1 = tuple(p + t1 * q for p, q in zip(A, u)); M = sum(v * v for v in P1); a = sum(v * v for v in u); b = 2 * sum(p * q for p, q in zip(A, u)); c = sum(v * v for v in A) - M; t2 = R_(c, a * t1) if t1 else 0
        assert a * t2 * t2 + b * t2 + c == 0 and t2 != t1; B = tuple(p + q for p, q in zip(A, u)); P2 = tuple(p + t2 * q for p, q in zip(A, u))
        g = 1 if t2.q == 1 else t2.q; qd = poly_txt([(a, 't^2'), (b, 't'), (c, '')])
        q = 'Relative to a fixed origin O, the point A has position vector %s and the point B has position vector %s\nThe point P lies on the straight line through A and B, so that\nvec(AP) = t vec(AB)\nwhere t is a constant.' % (vec(*A), vec(*B))
        parts = [('Find vec(OP) in terms of t.', [['M1', 'vec(AB) = %s' % vec(*u)], ['A1', '(%s)i + (%s)j + (%s)k' % tuple(fr(S(p)) + pm(q_, 't') if p else co1(q_, 't') for p, q_ in zip(A, u))]]),
                 ('Given that the distance OP is %s, show that\n%s = 0' % (sd(sqrt(M)), qd), [['M1', 'squares and adds the components of vec(OP) and sets the total equal to %d' % M], ['A1*', 'collects terms with no errors seen']]),
                 ('Hence find the two possible position vectors of P.', [['M1', 't = %d or t = %s' % (t1, fr(t2))], ['A1', vec(*P1)], ['A1', vec(*[nsimplify(v) for v in P2])]])]
        out.append(vt(q, parts, 'Every point on the line is A plus some multiple of vec(AB), so there is only one unknown. A sphere of fixed distance from O cuts a line twice, which is why two answers make sense.'))
    return out
