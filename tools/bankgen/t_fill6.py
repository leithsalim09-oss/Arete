"""Grade fill 6 (26 Dec 2026): the topics after the February mock, and the last thin A* topics.
Pure topics 1.1.0, 1.8.6, 1.10.3, 1.10.4, 1.9.0, 1.9.1, 1.9.2, 1.9.4, 1.8.0, 1.7.5, 1.3.2, 1.5.5, 1.5.7, 1.6.6 and 1.7.0. See t_fill1.py."""
import math
from math import sin, cos, tan, atan, log, exp, pi as PI, sqrt as rt
from sympy import Rational as R_, sqrt, nsimplify, S
from fillkit import Fill, NC, NG, quad, near, dp, sf, wk, br, sd, P, degs, rads, roots_of, same, fr, pfr, poly_tight as poly_txt, sgnum

F = Fill(); RATE = F.RATE; register = F.register


def co1(v, s):
    return s if v == 1 else '-' + s if v == -1 else fr(v) + s


def pm(v, s=''):
    a = abs(v); return (' - ' if v < 0 else ' + ') + (s if a == 1 and s else fr(a) + s)


def it(g, x0, n):
    xs = [x0]
    for _ in range(n): xs.append(g(xs[-1]))
    return xs


def lim(g, x0): return it(g, x0, 4000)[-1]


def check_dp(f, a, d):
    """the interval that proves a root to d decimal places"""
    r = float(dp(a, d)); h = .5 * 10 ** -d; lo, hi = r - h, r + h; assert f(lo) * f(hi) < 0; t = '%%.%df' % (d + 1)
    return t % lo, t % hi, f(lo), f(hi)

# ================================================================ 1.9.0 Locating roots
r1 = F.kind('1.9.0 Locating roots', 'Change of sign', 'fg_root_exactly_one', 1760, 'Spec 9.1 with 7.3 (a sign change and an increasing function; layout of 2024 P1 Q3)')
@F.fam
def f_r1():
    out = []
    for a, b, c in [(2, -5, 1), (1, -7, 2), (4, -9, 1), (3, -20, 3), (5, -12, 2)]:
        f = lambda v: v ** 3 + a * v + b - c * exp(-v); lo = next(i for i in range(6) if f(i) < 0 < f(i + 1)); r = roots_of(f, -3, 6); assert len(r) == 1
        l, h, fl, fh = check_dp(f, r[0], 1); ft = 'x^3%s%s - %se^(-x)' % (pm(a, 'x'), pm(b), '' if c == 1 else c)
        parts = [('Show that the equation f(x) = 0 has a root, α, in the interval [%d, %d]' % (lo, lo + 1), [['M1', 'f(%d) = %s and f(%d) = %s' % (lo, wk(f(lo), 3), lo + 1, wk(f(lo + 1), 3))], ['A1', 'there is a change of sign and f is continuous on the interval, so there is a root in it']]),
                 ('Show that α is the only real root of the equation f(x) = 0', [['M1', "f'(x) = 3x^2 + %d + %se^(-x)" % (a, '' if c == 1 else c)], ['A1', "3x^2 ≥ 0 and e^(-x) > 0, so f'(x) > 0 for all x"], ['A1', 'f is an increasing function, so its graph crosses the x-axis only once and α is the only real root']]),
                 ('Show that α = %s to one decimal place.' % dp(r[0], 1), [['M1', 'f(%s) = %s and f(%s) = %s' % (l, wk(fl, 2), h, wk(fh, 2))], ['A1', 'change of sign in a continuous function, so %s < α < %s and α = %s to one decimal place' % (l, h, dp(r[0], 1))]])]
        out.append(r1('f(x) = %s   x ∈ ℝ' % ft, parts, 'A sign change shows that there is at least one root. To show there is only one you need something else, and here it is that the function never stops increasing.'))
    return out

r2 = F.kind('1.9.0 Locating roots', 'When change of sign fails', 'fg_root_asymptote', 1750, 'Spec 9.1 with 2.3 (a sign change at an asymptote; layout of 2021 Nov P1 Q4(c))')
@F.fam
def f_r2():
    out = []
    for a, c in [(R_(3, 2), 1), (R_(5, 2), 2), (R_(7, 2), 4), (R_(1, 2), 1), (R_(9, 2), 6)]:
        lo = math.floor(a); f = lambda v: v + 2 * c / (2 * v - 2 * a); D = a * a - 4 * c; assert D < 0; m = int(2 * a)
        k = a / 2
        # f(x) = x + 2c/(2x - m) ; f = 0 -> 2x^2 - m x + 2c = 0
        q = 'f(x) = x + %d/(2x - %d)   x ≠ %s' % (2 * c, m, fr(a)); disc = m * m - 16 * c; assert disc < 0
        parts = [('Show that f(%d) and f(%d) have opposite signs.' % (lo, lo + 1), [['M1', 'substitutes both values'], ['A1', 'f(%d) = %s and f(%d) = %s' % (lo, fr(nsimplify(f(lo))), lo + 1, fr(nsimplify(f(lo + 1))))]]),
                 ('A student says that this proves the equation f(x) = 0 has a root between %d and %d\nExplain why the student is wrong.' % (lo, lo + 1), [['B1', 'f is not continuous between %d and %d, because there is a vertical asymptote at x = %s' % (lo, lo + 1, fr(a))]]),
                 ('Prove that the equation f(x) = 0 has no real roots.', [['M1', 'multiplies by 2x - %d to get %s = 0' % (m, poly_txt([(2, 'x^2'), (-m, 'x'), (2 * c, '')]))], ['M1', 'b^2 - 4ac = %d - %d = %d' % (m * m, 16 * c, disc)], ['A1', 'the discriminant is negative, so there are no real roots']]),
                 ('Find the exact set of values of x for which f is an increasing function.', [['M1', "f'(x) = 1 - %d/((2x - %d)^2) > 0" % (4 * c, m)], ['A1', 'x < %s or x > %s' % (sd(a - sqrt(c)), sd(a + sqrt(c)))]])]
        g = lambda v: 1 - 4 * c / (2 * v - m) ** 2; near(g(float(a) + rt(c)), 0)
        out.append(r2(q, parts, 'The sign-change test only works when the graph has no break. Look for a value that makes a denominator zero inside the interval before you trust it.'))
    return out

# ================================================================ 1.9.1 Iteration
i1 = F.kind('1.9.1 Iteration', 'Fixed-point iteration', 'fg_iter_speed', 1790, '2022 P1 Q8')
@F.fam
def f_i1():
    out = []
    for a, b, t1, what in [(12, .5, 8, 'cyclist'), (9, .25, 12, 'train'), (15, .6, 8, 'car'), (8, .4, 6, 'runner'), (20, .5, 12, 'motorbike')]:
        s = nsimplify(a + b); K = nsimplify((a + b) / b); g = lambda t: float(K) / (1 + log(t + 1)) - 1; xs = it(g, t1, 2); L = lim(g, t1); v = lambda t: (a - b * t) * log(t + 1); near((v(L + 1e-5) - v(L - 1e-5)) / 2e-5, 0, 1e-5) if False else None
        assert abs((v(L + 1e-4) - v(L - 1e-4)) / 2e-4) < 1e-5
        q = 'The speed, v m s^(-1), of a %s t seconds after it starts to move is modelled by the equation\nv = (%d - %gt) ln(t + 1)   0 ≤ t ≤ T\nwhere T is a constant.\nThe %s is at rest when t = 0 and when t = T.' % (what, a, b, what)
        parts = [('Find the value of T.', [['B1', 'T = %d' % round(a / b)]]),
                 ('Show that the greatest speed occurs when\nt = %s/(1 + ln(t + 1)) - 1' % fr(K), [['M1', 'uses the product rule'], ['A1', 'dv/dt = (%d - %gt)/(t + 1) - %g ln(t + 1)' % (a, b, b)], ['M1', 'sets dv/dt = 0 and writes %d - %gt = %g - %g(t + 1)' % (a, b, a + b, b)], ['A1*', '%g/(t + 1) = %g(1 + ln(t + 1)), rearranged with no errors seen' % (a + b, b)]]),
                 ('Using the iteration formula\nt_(n + 1) = %s/(1 + ln(t_n + 1)) - 1\nwith t_1 = %d\n(i) find the value of t_3 to 3 decimal places,\n(ii) find, by repeated iteration, the time taken for the %s to reach its greatest speed, giving your answer to 3 decimal places.' % (fr(K), t1, what), [['M1', '(i) t_2 = %s' % wk(xs[1], 5)], ['A1', 't_3 = %s' % dp(xs[2], 3)], ['A1', '(ii) %s seconds' % dp(L, 3)]])]
        out.append(i1(q, parts, 'The 1 in t + 1 makes the rearranging awkward, so write the bracket in terms of t + 1 first. For (ii) keep pressing equals until the third decimal place stops changing.'))
    return out

i2 = F.kind('1.9.1 Iteration', 'Convergence and diagrams', 'fg_iter_two_forms', 1800, 'Spec 9.2 (two iteration formulas for one root; layout of 2021 Nov P1 Q4)')
@F.fam
def f_i2():
    out = []
    for a, x1 in [(3, 1), (5, 1), (8, 1.5), (10, 1.5), (12, 1.5)]:
        # y = e^x + a/x min : x^2 e^x = a ; g1 = sqrt(a) e^{-x/2} ; g2 = ln(a/x^2)
        g = lambda v: rt(a) * exp(-v / 2); L = lim(g, x1); xs = it(g, x1, 3); near(L * L * exp(L), a); h = lambda v: v * v * exp(v) - a; l, u, fl, fu = check_dp(h, L, 3); assert L < 2
        q = NC + 'The curve C has equation\ny = e^x + %d/x   x > 0\nC has one stationary point, where x = α.' % a
        parts = [('Show that α is a root of the equation\nx^2 e^x = %d' % a, [['M1', 'dy/dx = e^x - %d/(x^2)' % a], ['A1*', 'dy/dx = 0 gives e^x = %d/(x^2), so x^2 e^x = %d' % (a, a)]]),
                 ('Using the iteration formula\nx_(n + 1) = √%d e^(-0.5x_n)\nwith x_1 = %g, find the value of x_2 and the value of x_4, giving your answers to 4 decimal places.' % (a, x1), [['M1', 'substitutes x_1 = %g' % x1], ['A1', 'x_2 = %s' % dp(xs[1], 4)], ['A1', 'x_4 = %s' % dp(xs[3], 4)]]),
                 ('Using a suitable interval and a suitable function that should be stated, show that α = %s to 3 decimal places.' % dp(L, 3), [['M1', 'f(x) = x^2 e^x - %d, with f(%s) = %s and f(%s) = %s' % (a, l, wk(fl, 2), u, wk(fu, 2))], ['A1', 'change of sign and f is continuous, so α = %s to 3 decimal places' % dp(L, 3)]]),
                 ('Another student uses the formula x_(n + 1) = ln(%d/(x_n^2)).\nBy finding the gradient of y = ln(%d/(x^2)) at x = α, explain why this formula does not converge to α.' % (a, a), [['M1', 'y = ln %d - 2 ln x, so dy/dx = -2/x' % a], ['A1', 'at x = α the gradient is about %s, whose size is greater than 1, so the values move away from α' % wk(-2 / L, 3)]])]
        out.append(i2(q, parts, 'Going round the iteration again does not prove accuracy. You need a sign change over an interval of width 0.001 with your answer in the middle.'))
    return out

i3 = F.kind('1.9.1 Iteration', 'Convergence and diagrams', 'fg_iter_converge_proof', 1940, 'Spec 9.2 with 7.4 (why an iteration converges; layout of 2023 P1 Q15)')
@F.fam
def f_i3():
    out = []
    for m, k, x1 in [(2, 1, 1), (3, 1, 1), (1, 2, .5), (2, 3, .5), (3, 2, .5)]:
        g = lambda v: atan(m / (k * v)) / k; L = lim(g, x1); xs = it(g, x1, 3); f1 = lambda v: m * cos(k * v) - k * v * sin(k * v); l, u, fl, fu = check_dp(f1, L, 3); near(tan(k * L), m / (k * L))
        kx = 'x' if k == 1 else '%dx' % k; xm = 'x' if m == 1 else 'x^%d' % m; ar = '%s arctan(%d/%s)' % ('' if k == 1 else '(1/%d)' % k, m, 'x' if k == 1 else '(%s)' % kx); arn = ar.replace('/x)', '/(x_n))').replace('x)', 'x_n)'); K2 = '%sx^2 + %d' % ('' if k == 1 else k * k, m * m)
        gd = lambda v: -m / (k * k * v * v + m * m); near((g(.8 + 1e-5) - g(.8 - 1e-5)) / 2e-5, gd(.8), 1e-5)
        pw = {1: '', 2: 'x', 3: 'x^2'}[m]
        q = NC + 'The curve C has equation y = %s cos %s, where x is measured in radians and 0 < x < π/%d\nC has a maximum point where x = α.' % (xm, kx, 2 * k)
        parts = [('Show that α is a root of the equation\nx = %s' % ar.strip(), [['M1', 'uses the product rule'], ['A1', 'dy/dx = %s cos %s - %s%s sin %s' % ({1: '', 2: '2x', 3: '3x^2'}[m], kx, '' if k == 1 else k, xm, kx)], ['M1', 'sets dy/dx = 0, divides by %scos %s, which are not zero, and uses tan %s = (sin %s)/(cos %s)' % ((pw + ' and by ') if pw else '', kx, kx, kx, kx) if pw else 'sets dy/dx = 0, divides by cos %s, which is not zero, and uses tan %s = (sin %s)/(cos %s)' % (kx, kx, kx, kx)], ['A1*', 'tan %s = %d/%s, so x = %s' % (kx, m, 'x' if k == 1 else '(%s)' % kx, ar.strip())]]),
                 ('Using the iteration formula\nx_(n + 1) = %s\nwith x_1 = %g, find the value of x_2 and the value of x_4, giving your answers to 4 decimal places.' % (arn.strip(), x1), [['M1', 'substitutes x_1 = %g, in radians' % x1], ['A1', 'x_2 = %s' % dp(xs[1], 4)], ['A1', 'x_4 = %s' % dp(xs[3], 4)]]),
                 ('Given that\nd/dx (%s) = -%d/(%s)\nprove that the iteration formula converges to α and state, with a reason, whether a diagram of the iteration would be a staircase or a cobweb.' % (ar.strip(), m, K2), [['M1', 'the size of the gradient is %d/(%s), and compares it with 1' % (m, K2)], ['A1', '%s > %d for x > 0, so the size of the gradient is less than 1 and the iteration converges' % (K2, m * m) if m > 1 else '%s > 1 for x > 0, so the size of the gradient is less than 1 and the iteration converges' % K2], ['A1', 'the gradient is negative, so the values are alternately above and below α and the diagram is a cobweb']]),
                 ('Show that α = %s to 3 decimal places.' % dp(L, 3), [['M1', 'f(x) = %d cos %s - %s sin %s, with f(%s) = %s and f(%s) = %s' % (m, kx, kx, kx, l, wk(fl, 2), u, wk(fu, 2))], ['A1', 'change of sign and f is continuous, so α = %s to 3 decimal places' % dp(L, 3)]])]
        out.append(i3(q, parts, 'Two facts about the gradient at the root settle everything: its size decides whether the iteration converges, and its sign decides between a staircase (positive) and a cobweb (negative).'))
    return out

i4 = F.kind('1.9.1 Iteration', 'Fixed-point iteration', 'fg_iter_segment', 1935, 'Spec 9.2 with 5.1 (a segment of a circle leading to an iteration; layout of 2022 P1 Q8)')
@F.fam
def f_i4():
    out = []
    for n, r, x1 in [(3, 6, 2.5), (4, 10, 2.5), (5, 8, 2), (6, 12, 2), (8, 5, 2)]:
        g = lambda t: sin(t) + 2 * PI / n; L = lim(g, x1); near((L - sin(L)) / 2, PI / n); xs = it(g, x1, 3); per = r * L + 2 * r * sin(L / 2); c = P(R_(2, n)); fnm = {3: 'one third', 4: 'one quarter', 5: 'one fifth', 6: 'one sixth', 8: 'one eighth'}[n]
        f = lambda t: t - sin(t) - 2 * PI / n; assert f(2) * f(3) < 0 or n in (6, 8); lo = next(v for v in (1, 1.5, 2, 2.5) if f(v) < 0 < f(v + .5))
        q = 'A circle has centre O and radius r cm. The points A and B lie on the circle and angle AOB = θ radians, where 0 < θ < π\nThe chord AB divides the circle into two regions. The area of the smaller region is %s of the area of the circle.' % fnm
        parts = [('Show that\nθ = sin θ + %s' % c, [['M1', 'area of segment = (1/2)r^2 θ - (1/2)r^2 sin θ'], ['M1', 'sets this equal to (1/%d)πr^2' % n], ['A1*', 'cancels r^2 and rearranges with no errors seen']]),
                 ('Show that θ lies between %g and %g' % (lo, lo + .5), [['M1', 'f(θ) = θ - sin θ - %s, with f(%g) = %s and f(%g) = %s' % (c, lo, wk(f(lo), 2), lo + .5, wk(f(lo + .5), 2))], ['A1', 'change of sign and f is continuous, so there is a root between %g and %g' % (lo, lo + .5)]]),
                 ('Using the iteration formula\nθ_(n + 1) = sin θ_n + %s\nwith θ_1 = %g\n(i) find the value of θ_3 to 4 decimal places,\n(ii) find, by repeated iteration, the value of θ to 4 decimal places.' % (c, x1), [['M1', '(i) θ_2 = %s' % wk(xs[1], 5)], ['A1', 'θ_3 = %s' % dp(xs[2], 4)], ['A1', '(ii) θ = %s' % dp(L, 4)]]),
                 ('Given that r = %d, find the perimeter of the smaller region, giving your answer to 3 significant figures.' % r, [['M1', 'arc length %d × %s, plus chord 2 × %d × sin(%s/2)' % (r, dp(L, 4), r, dp(L, 4))], ['A1', '%s cm' % sf(per)]])]
        out.append(i4(q, parts, 'The radius cancels, so the angle is the same for every circle. Keep the calculator in radians for the whole question.'))
    return out

# ================================================================ 1.9.2 Newton-Raphson
n1 = F.kind('1.9.2 Newton-Raphson', 'Newton-Raphson', 'fg_nr_sqrt_proof', 1800, 'Spec 9.2 (Newton-Raphson for a square root; layout of 2018 P2 Q5)')
@F.fam
def f_n1():
    out = []
    for N, x0 in [(7, 3), (11, 3), (20, 4), (30, 5), (45, 7)]:
        g = lambda v: (v * v + N) / (2 * v); xs = it(g, x0, 3); x1 = R_(x0 * x0 + N, 2 * x0); x2 = (x1 * x1 + N) / (2 * x1)
        q = 'The Newton-Raphson method is used to find an approximation to √%d, using the function f(x) = x^2 - %d' % (N, N)
        parts = [('Show that the Newton-Raphson formula can be written as\nx_(n + 1) = (x_n^2 + %d)/(2x_n)' % N, [['B1', "f'(x) = 2x"], ['M1', 'x_(n + 1) = x_n - (x_n^2 - %d)/(2x_n)' % N], ['A1*', 'writes as one fraction with no errors seen']]),
                 ('Using x_0 = %d, find x_1 and x_2 as exact fractions.' % x0, [['M1', 'x_1 = (%d + %d)/%d' % (x0 * x0, N, 2 * x0)], ['A1', 'x_1 = %s' % fr(x1)], ['A1', 'x_2 = %s' % fr(x2)]]),
                 ('Show that\nx_(n + 1) - √%d = ((x_n - √%d)^2)/(2x_n)' % (N, N), [['M1', '(x_n^2 + %d - 2√%d x_n)/(2x_n)' % (N, N)], ['A1*', 'recognises the numerator as (x_n - √%d)^2, because (√%d)^2 = %d' % (N, N, N)]]),
                 ('Hence explain why, for any positive starting value other than √%d, every approximation after the first one is greater than √%d' % (N, N), [['B1', 'the right-hand side is a square divided by a positive number, so it is positive and x_(n + 1) > √%d' % N]])]
        near(xs[1] - rt(N), (x0 - rt(N)) ** 2 / (2 * x0))
        out.append(n1(q, parts, 'Part (c) shows why Newton-Raphson is so quick: the new error is about the square of the old one. It also shows the sign of the error, which is all part (d) needs.'))
    return out

n2 = F.kind('1.9.2 Newton-Raphson', 'When Newton-Raphson fails', 'fg_nr_start_range', 1810, 'Spec 9.2 (starting values for which Newton-Raphson fails; layout of 2018 P2 Q5)')
@F.fam
def f_n2():
    out = []
    for c, x0 in [(2, 6), (3, 15), (1, 2), (R_(3, 2), 4), (R_(1, 2), 1)]:
        C = float(c); g = lambda v: v * (1 + C - log(v)); xs = it(g, x0, 2); lim_ = 'e^%s' % (fr(1 + c) if (1 + c).q == 1 else '(%s)' % fr(1 + c)) if hasattr(1 + c, 'q') else 'e^%d' % (1 + c); ec = 'e^%s' % c if getattr(c, 'q', 1) == 1 else 'e^(%s)' % fr(c); ec = 'e' if c == 1 else ec
        c_ = fr(S(c)); xb = float(exp(1 + C)); near(g(xb), 0, 1e-9)
        q = 'f(x) = ln x - %s   x > 0\nThe equation f(x) = 0 has exactly one root, α.' % c_
        parts = [('Write down the exact value of α.', [['B1', 'α = %s' % ec]]),
                 ('Show that applying the Newton-Raphson method once to f(x) with starting value x_0 gives\nx_1 = x_0(%s - ln x_0)' % fr(S(1 + c)), [['M1', "f'(x) = 1/x, so x_1 = x_0 - (ln x_0 - %s)/(1/x_0)" % c_], ['A1*', 'x_1 = x_0 - x_0 ln x_0 + %sx_0, factorised with no errors seen' % ('' if c == 1 else pfr(S(c)))]]),
                 ('Taking x_0 = %d, find the value of x_2, giving your answer to 4 significant figures.' % x0, [['M1', 'x_1 = %s' % wk(xs[1], 5)], ['A1', 'x_2 = %s' % sf(xs[2], 4)]]),
                 ('Find the exact set of starting values x_0 for which the method cannot be continued after x_1, giving a reason.', [['M1', 'ln x is only defined for x > 0, so the method stops if x_1 ≤ 0'], ['M1', '%s - ln x_0 ≤ 0, as x_0 > 0' % fr(S(1 + c))], ['A1', 'x_0 ≥ %s' % lim_]])]
        out.append(n2(q, parts, 'Newton-Raphson follows the tangent down to the x-axis. When you start too far to the right on y = ln x - %s, the tangent is so flat that it meets the axis at a negative value.' % c_))
    return out

n3 = F.kind('1.9.2 Newton-Raphson', 'Newton-Raphson', 'fg_nr_area', 1770, 'Spec 9.2 with 8.3 (an area leading to an equation; layout of 2022 P2 Q6)')
@F.fam
def f_n3():
    out = []
    for k, A, x0 in [(3, 7, 2), (2, 5, 2), (4, 12, 3), (5, 6, 1), (6, 8, 1)]:
        f = lambda v: v * v + k * sin(v) - A; d = lambda v: 2 * v + k * cos(v); r = [t for t in roots_of(f, 0, 5)]; assert len(r) == 1, r; xs = it(lambda v: v - f(v) / d(v), x0, 1); lo = math.floor(r[0]); assert min(2 * i / 100 + k * cos(i / 100) for i in range(int(r[0] * 100))) > -9
        ok = all(2 * i / 100 + k * cos(i / 100) > 0 for i in range(int(r[0] * 100) + 1))
        if not ok: continue
        q = 'The region R is bounded by the curve with equation y = 2x + %d cos x, the x-axis, the y-axis and the line with equation x = a, where a > 0 and x is measured in radians.\nThe curve is above the x-axis for 0 ≤ x ≤ a.\nGiven that the area of R is %d' % (k, A)
        parts = [('show that a^2 + %d sin a - %d = 0' % (k, A), [['M1', '∫_(0)^(a) (2x + %d cos x) dx' % k], ['A1', '[x^2 + %d sin x]' % k], ['A1*', 'uses the limits 0 and a, sets equal to %d and rearranges' % A]]),
                 ('Show that a lies between %d and %d' % (lo, lo + 1), [['M1', 'f(%d) = %s and f(%d) = %s, where f(a) = a^2 + %d sin a - %d' % (lo, wk(f(lo), 3), lo + 1, wk(f(lo + 1), 3), k, A)], ['A1', 'change of sign and f is continuous, so there is a root between %d and %d' % (lo, lo + 1)]]),
                 ('Taking %d as a first approximation to a, apply the Newton-Raphson method once to find a second approximation, giving your answer to 3 decimal places.' % x0, [['B1', "f'(a) = 2a + %d cos a" % k], ['M1', '%d - (%s)/(%s)' % (x0, wk(f(x0), 4), wk(d(x0), 4))], ['A1', dp(xs[1], 3)]])]
        out.append(n3(q, parts, 'The equation cannot be solved exactly, which is why a numerical method is used. When you differentiate for Newton-Raphson you get the curve back, because the area function is its integral.'))
    return out

# ================================================================ 1.9.4 Numerical methods in context
c1 = F.kind('1.9.4 Numerical methods in context', 'Numerical methods in context', 'fg_num_savings', 1780, 'Spec 9.5 with 6.7 (two models meeting, solved numerically; layout of 2025 P1 Q9)')
@F.fam
def f_c1():
    out = []
    for A, p, B, m, x0, a, b in [(200, .06, 260, 8, 9, 'an oak tree', 'a pine tree'), (50, .1, 80, 5, 10, 'a bamboo plant', 'a vine'), (120, .05, 150, 7, 10, 'a palm tree', 'a cactus'), (300, .04, 360, 14, 14, 'a fir tree', 'an elm tree'), (80, .08, 100, 9, 9, 'a holly bush', 'a laurel bush')]:
        f = lambda t: A * exp(p * t) - B - m * t; r = [t for t in roots_of(f, .01, 60)]; assert len(r) == 1; d = lambda t: A * p * exp(p * t) - m; x1 = x0 - f(x0) / d(x0); lo = math.floor(r[0]); g = lambda t: log((B + m * t) / A) / p; L = lim(g, x0); near(L, r[0], 1e-6); xs = it(g, x0, 2)
        q = 'The height, H cm, of %s t years after it is planted is modelled by the equation\nH = %de^(%gt)\nThe height of %s planted at the same time is modelled by the equation\nH = %d + %dt' % (a, A, p, b, B, m)
        parts = [('Show that the two plants have the same height when\nt = %s ln((%d + %dt)/%d)' % (fr(nsimplify(1 / p)) if nsimplify(1 / p).q == 1 else pfr(nsimplify(1 / p)), B, m, A), [['M1', '%de^(%gt) = %d + %dt' % (A, p, B, m)], ['A1*', '%gt = ln((%d + %dt)/%d), rearranged with no errors seen' % (p, B, m, A)]]),
                 ('Show that this happens between %d and %d years after planting.' % (lo, lo + 1), [['M1', 'finds the difference in heights at t = %d and t = %d: %s and %s' % (lo, lo + 1, wk(f(lo), 2), wk(f(lo + 1), 2))], ['A1', 'change of sign and the difference is continuous, so the heights are equal at some time between %d and %d years' % (lo, lo + 1)]]),
                 ('Use the iteration formula based on part (a), with t_1 = %d, to find\n(i) the value of t_3 to 3 decimal places,\n(ii) the time at which the heights are equal, to the nearest month.' % x0, [['M1', '(i) t_2 = %s' % wk(xs[1], 5)], ['A1', 't_3 = %s' % dp(xs[2], 3)], ['A1', '(ii) t = %s, which is %d years and %d months' % ((wk(L, 4),) + divmod(round(L * 12), 12))]]),
                 ('Give a reason why the model for %s may not be suitable for large values of t.' % a, [['B1', 'it predicts that the height increases without limit, and faster and faster, which is not realistic']])]
        out.append(c1(q, parts, 'Convert the decimal part of a year to months by multiplying by 12. Writing 0.5 of a year as 5 months is a common slip.'))
    return out

# ================================================================ 1.8.0 Fundamental theorem
u1 = F.kind('1.8.0 Fundamental theorem', 'Exact definite integrals', 'fg_ftc_hence', 1780, 'Spec 8.1 with 7.4 (differentiate, hence integrate)')
@F.fam
def f_u1():
    out = []
    D = [('x√(2x + 1)', '(3x + 1)/√(2x + 1)', '(3x + 1)/√(2x + 1)', lambda v: (3 * v + 1) / rt(2 * v + 1), lambda v: v * rt(2 * v + 1), '0', '4', 0, 4, '12', 12, 'product rule and the chain rule', '√(2x + 1) + x/√(2x + 1)', '[x√(2x + 1)]'),
         ('x tan x + ln(cos x)', 'x sec^2 x', 'x sec^2 x', lambda v: v / cos(v) ** 2, lambda v: v * tan(v) + log(cos(v)), '0', 'π/4', 0, PI / 4, 'π/4 - (1/2) ln 2', PI / 4 - .5 * log(2), 'product rule and the chain rule', 'tan x + x sec^2 x - (sin x)/(cos x)', '[x tan x + ln(cos x)]'),
         ('ln(sec x + tan x)', 'sec x', 'sec x', lambda v: 1 / cos(v), lambda v: log(1 / cos(v) + tan(v)), '0', 'π/3', 0, PI / 3, 'ln(2 + √3)', log(2 + rt(3)), 'chain rule', '(sec x tan x + sec^2 x)/(sec x + tan x)', '[ln(sec x + tan x)]'),
         ('x^2(2 ln x - 1)', '4x ln x', 'x ln x', lambda v: v * log(v), lambda v: v * v * (2 * log(v) - 1) / 4, '1', 'e', 1, math.e, '(e^2 + 1)/4', (math.e ** 2 + 1) / 4, 'product rule', '2x(2 ln x - 1) + x^2 × 2/x', '(1/4)[x^2(2 ln x - 1)]'),
         ('(x^2 - 2x + 2)e^x', 'x^2 e^x', 'x^2 e^x', lambda v: v * v * exp(v), lambda v: (v * v - 2 * v + 2) * exp(v), '0', '1', 0, 1, 'e - 2', math.e - 2, 'product rule', '(2x - 2)e^x + (x^2 - 2x + 2)e^x', '[(x^2 - 2x + 2)e^x]')]
    for y, dy, it_, f, G, lo, hi, a, b, ans, v, rule, step, I in D:
        near(quad(f, a, b, 400), v, 1e-6); near(G(b) - G(a), v)
        q = NC + 'y = %s' % y
        parts = [('Show that\ndy/dx = %s' % dy, [['M1', 'uses the %s' % rule], ['A1', step], ['A1*', 'simplifies to %s with no errors seen' % dy]]),
                 ('Hence find the exact value of\n∫_(%s)^(%s) %s dx' % (lo, hi, it_), [['M1', 'uses integration as the reverse of differentiation: %s' % I], ['dM1', 'substitutes the limits %s and %s and subtracts' % (lo, hi)], ['A1', ans]])]
        out.append(u1(q, parts, 'Part (a) has already done the integration for you. "Hence" means use it backwards, adjusting for any number in front.'))
    return out

# ================================================================ 1.7.5 Constructing differential equations
d1 = F.kind('1.7.5 Constructing differential equations', 'Connected rates in differential equations', 'fg_de_cone_leak', 1940, 'Spec 7.6 with 8.8 (a leaking cone; layout of 2020 Nov P1 Q14)')
@F.fam
def f_d1():
    out = []
    for H, h1, T1, ratio in [(16, 9, 10, 2), (9, 4, 8, 3), (25, 16, 20, 5), (25, 9, 20, 4), (16, 4, 16, 3)]:
        a, b = int(rt(H)) ** 5, int(rt(h1)) ** 5; T = R_(T1 * a, a - b); c = (a - b) / T1   # h^{5/2} = a - c t
        q = 'A tank is in the shape of a hollow cone with its vertex at the bottom and its axis vertical.\nWhen the depth of water in the tank is h cm, the radius of the surface of the water is h/%d cm.\nWater leaks out of a small hole at the vertex.\nThe volume of water in the tank decreases at a rate that is proportional to the square root of the depth.\nThe volume of a cone of radius r and height h is (1/3)πr^2h' % ratio
        parts = [('Show that, t minutes after the leak starts,\ndh/dt = -k/(h^(3/2))\nwhere k is a positive constant.', [['B1', 'V = (1/3)π(h/%d)^2 h = (πh^3)/%d' % (ratio, 3 * ratio ** 2)], ['M1', 'dV/dh = (πh^2)/%d and dV/dt = -c√h, where c is a positive constant' % ratio ** 2], ['M1', 'dh/dt = dV/dt ÷ dV/dh = -c√h × %d/(πh^2)' % ratio ** 2], ['A1*', 'k = (%dc)/π, giving dh/dt = -k/(h^(3/2))' % ratio ** 2]]),
                 ('Given that the depth is %d cm when the leak starts and %d cm after %d minutes, solve the differential equation to show that\nh^(5/2) = %d - %gt' % (H, h1, T1, a, c), [['M1', 'separates the variables: ∫ h^(3/2) dh = ∫ -k dt'], ['A1', '(2/5)h^(5/2) = -kt + A'], ['M1', 'uses t = 0, h = %d and t = %d, h = %d, with %d^(5/2) = %d and %d^(5/2) = %d' % (H, T1, h1, H, a, h1, b)], ['A1*', 'h^(5/2) = %d - %gt with no errors seen' % (a, c)]]),
                 ('Find the time taken for the tank to empty, giving your answer in minutes to 3 significant figures.', [['M1', 'h = 0: t = %d ÷ %g' % (a, c)], ['A1', '%s minutes' % sf(T)]])]
        # numeric check of the ODE
        hh = lambda t: (a - float(c) * t) ** .4; e = 1e-4; near((hh(2 + e) - hh(2 - e)) / (2 * e), -float(c) * .4 / hh(2) ** 1.5, 1e-6)
        out.append(d1(q, parts, 'The rate you are told is for the volume but the equation is for the depth, so link them with dV/dh. All the constants, including π, can be collected into k at the end.'))
    return out

# ================================================================ 1.3.2 Parametric equations
p1 = F.kind('1.3.2 Parametric equations', 'Parametric curves', 'fg_par_rectangle', 1780, 'Spec 3.3 with 5.6 (a rectangle inside a parametric curve)')
@F.fam
def f_p1():
    out = []
    for a, b, A in [(5, 3, 15), (4, 1, 4), (6, 5, 30), (3, 2, 6), (7, 4, 28)]:
        M = 2 * a * b; assert abs(A / M - .5) < 1e-9
        q = NC + 'The curve C has parametric equations\nx = %d cos t,   y = %ssin t   0 ≤ t < 2π\nThe point P lies on C and has parameter t, where 0 < t < π/2\nA rectangle has one corner at P, all four corners on C and its sides parallel to the coordinate axes.' % (a, '' if b == 1 else '%d ' % b)
        parts = [('Find a Cartesian equation for C.', [['M1', 'uses sin^2 t + cos^2 t = 1'], ['A1', '(x^2)/%d + %s = 1' % (a * a, 'y^2' if b == 1 else '(y^2)/%d' % (b * b))]]),
                 ('Show that the area of the rectangle is %d sin 2t' % M, [['M1', 'the sides are 2x and 2y, so the area is %d cos t × %d sin t' % (2 * a, 2 * b)], ['A1*', '%d sin t cos t = %d sin 2t, using sin 2t = 2 sin t cos t' % (4 * a * b, M)]]),
                 ('Find the greatest possible area of the rectangle and the exact coordinates of P when it occurs.', [['B1', 'greatest area %d, when sin 2t = 1' % M], ['M1', '2t = π/2, so t = π/4'], ['A1', '((%d√2)/2, %s)' % (a, '(√2)/2' if b == 1 else '(%d√2)/2' % b if b != 2 else '√2')]]),
                 ('Find the exact values of t for which the area of the rectangle is %d' % A, [['M1', 'sin 2t = 1/2'], ['A1', 't = π/12 and t = (5π)/12']])]
        out.append(p1(q, parts, 'C is symmetrical in both axes, so the rectangle is centred at O and its sides are twice the coordinates of P. One parameter then describes the whole rectangle.'))
    return out

p2 = F.kind('1.3.2 Parametric equations', 'Lines and parametric curves', 'fg_par_normal_again', 1810, 'Spec 3.3 with 7.5 (a normal meeting a parametric curve again; layout of 2018 P1 Q14)')
@F.fam
def f_p2():
    out = []
    for a, p in [(1, 1), (1, 2), (2, 1), (3, -1), (2, -2)]:
        # x = a t^2, y = 2 a t ; normal at p: y + p x = 2ap + a p^3 ; again q = -p - 2/p
        q_ = -S(p) - R_(2, p); X, Y = a * q_ ** 2, 2 * a * q_; c = 2 * a * p + a * p ** 3; assert Y + p * X == c; x0, y0 = a * p * p, 2 * a * p; L = sqrt((X - x0) ** 2 + (Y - y0) ** 2)
        q = NC + 'The curve C has parametric equations\nx = %st^2,   y = %dt   t ∈ ℝ\nThe point P on C has parameter t = %d' % ('' if a == 1 else a, 2 * a, p)
        parts = [('Show that the normal to C at P has equation\ny %s = %d' % (('+ ' if p > 0 else '- ') + co1(abs(p), 'x'), c), [['M1', 'dy/dx = %d ÷ %dt = 1/t' % (2 * a, 2 * a)], ['M1', 'gradient of the normal at P is %d, and P is (%d, %d)' % (-p, x0, y0)], ['A1*', 'y %s = %d(x - %d), rearranged with no errors seen' % (sgnum(-y0), -p, x0)]]),
                 ('The normal meets C again at the point Q.\nFind the coordinates of Q.', [['M1', 'substitutes the parametric equations: %dt %s = %d' % (2 * a, ('+ ' if p > 0 else '- ') + co1(abs(p) * a, 't^2'), c)], ['dM1', 'factorises using the known root t = %d, so the other root is t = %s' % (p, fr(q_))], ['A1', '(%s, %s)' % (fr(X), fr(Y))]]),
                 ('Find the exact length of PQ.', [['M1', 'uses the distance formula with P and Q'], ['A1', sd(L)]])]
        out.append(p2(q, parts, 'Put the parametric equations into the normal and you get a quadratic in t. One root must be the t value of P, because P is on both, so the other factor comes straight out.'))
    return out

# ================================================================ 1.5.5 Addition, double angle, harmonic form
q1 = F.kind('1.5.5 Addition, double angle, harmonic form', 'Double angle formulae', 'fg_exact_from_cubic', 1945, 'Spec 5.6 (multiple angle formula, then a cubic with exact trig roots)')
@F.fam
def f_q1():
    near(tan(PI / 12), 2 - rt(3)); near(tan(7 * PI / 12), -2 - rt(3)); near(sin(PI / 10), (rt(5) - 1) / 4); near(cos(PI / 5), (rt(5) + 1) / 4); near(cos(2 * PI / 5), (rt(5) - 1) / 4)
    t3 = [['M1', 'tan 3θ = tan(2θ + θ) = (tan 2θ + tan θ)/(1 - tan 2θ tan θ)'], ['M1', 'uses tan 2θ = (2 tan θ)/(1 - tan^2 θ) and multiplies top and bottom by 1 - tan^2 θ'], ['A1*', '(2 tan θ + tan θ - tan^3 θ)/(1 - tan^2 θ - 2 tan^2 θ), simplified with no errors seen']]
    t3q = 'Use the addition formula for tan to show that\ntan 3θ ≡ (3 tan θ - tan^3 θ)/(1 - 3 tan^2 θ)'
    c3 = [['M1', 'cos 3θ = cos 2θ cos θ - sin 2θ sin θ'], ['M1', 'uses cos 2θ = 2 cos^2 θ - 1 and sin 2θ sin θ = 2 sin^2 θ cos θ'], ['A1*', '2 cos^3 θ - cos θ - 2(1 - cos^2 θ) cos θ = 4 cos^3 θ - 3 cos θ']]
    s3 = [['M1', 'sin 3θ = sin 2θ cos θ + cos 2θ sin θ'], ['M1', 'uses sin 2θ = 2 sin θ cos θ and cos 2θ = 1 - 2 sin^2 θ'], ['A1*', '2 sin θ(1 - sin^2 θ) + sin θ - 2 sin^3 θ = 3 sin θ - 4 sin^3 θ']]
    D = [([(t3q, t3), ('Hence show that t = tan(π/12) is a root of the equation\nt^3 - 3t^2 - 3t + 1 = 0', [['M1', 'θ = π/12 gives tan 3θ = 1'], ['A1*', '3t - t^3 = 1 - 3t^2, rearranged with no errors seen']]), ('Hence find the exact value of tan(π/12), giving a reason for your choice of root.', [['M1', 't = -1 is a root, so (t + 1)(t^2 - 4t + 1) = 0'], ['A1', 't = 2 ± √3'], ['A1', 'tan(π/12) = 2 - √3, because 0 < tan(π/12) < 1']])], 'All three roots of the cubic are tangents of angles with tan 3θ = 1. Decide which one you want by its size.'),
         ([(t3q, t3), ('Hence show that t = tan(7π/12) is a root of the equation\nt^3 + 3t^2 - 3t - 1 = 0', [['M1', 'θ = (7π)/12 gives tan 3θ = tan((7π)/4) = -1'], ['A1*', '3t - t^3 = -1 + 3t^2, rearranged with no errors seen']]), ('Hence find the exact value of tan(7π/12), giving a reason for your choice of root.', [['M1', 't = 1 is a root, so (t - 1)(t^2 + 4t + 1) = 0'], ['A1', 't = -2 ± √3'], ['A1', 'tan((7π)/12) = -2 - √3, because the angle is just past π/2, so its tangent is less than -1']])], 'Two of the roots are negative, so the sign alone is not enough. Think about the graph of tan just after its asymptote.'),
         ([('Show that\nsin 3θ ≡ 3 sin θ - 4 sin^3 θ', s3), ('Given that θ = π/10, explain why sin 3θ = cos 2θ', [['B1', '3θ + 2θ = 5θ = π/2, and sin A = cos(π/2 - A)']]), ('Hence find the exact value of sin(π/10)', [['M1', 's = sin(π/10): 3s - 4s^3 = 1 - 2s^2, so 4s^3 - 2s^2 - 3s + 1 = 0'], ['M1', '(s - 1)(4s^2 + 2s - 1) = 0'], ['A1', 's = (-1 ± √5)/4 or s = 1'], ['A1', 'sin(π/10) = (√5 - 1)/4, because 0 < sin(π/10) < 1']])], 'π/10 is chosen because 2θ and 3θ add up to a right angle. That link gives an equation in a single trig function.'),
         ([('Show that\ncos 3θ ≡ 4 cos^3 θ - 3 cos θ', c3), ('Given that θ = π/5, explain why cos 3θ = -cos 2θ', [['B1', '3θ + 2θ = 5θ = π, and cos A = -cos(π - A)']]), ('Hence find the exact value of cos(π/5)', [['M1', 'c = cos(π/5): 4c^3 - 3c = 1 - 2c^2, so 4c^3 + 2c^2 - 3c - 1 = 0'], ['M1', '(c + 1)(4c^2 - 2c - 1) = 0'], ['A1', 'c = (1 ± √5)/4 or c = -1'], ['A1', 'cos(π/5) = (1 + √5)/4, because cos(π/5) > 0']])], 'Look for a simple root of the cubic first, such as 1 or -1. Dividing by that factor leaves a quadratic with √5 in its roots.'),
         ([('Show that\ncos 3θ ≡ 4 cos^3 θ - 3 cos θ', c3), ('Show that θ = 2π/5 satisfies the equation cos 3θ = cos 2θ', [['B1', '3θ + 2θ = 5θ = 2π, and cos A = cos(2π - A)']]), ('Hence find the exact value of cos(2π/5)', [['M1', 'c = cos((2π)/5): 4c^3 - 3c = 2c^2 - 1, so 4c^3 - 2c^2 - 3c + 1 = 0'], ['M1', '(c - 1)(4c^2 + 2c - 1) = 0'], ['A1', 'c = (-1 ± √5)/4 or c = 1'], ['A1', 'cos((2π)/5) = (√5 - 1)/4, because (2π)/5 is acute, so its cosine is positive and less than 1']])], 'Each of the values 1 and (-1 ± √5)/4 is the cosine of some angle that satisfies the same equation. The size of the angle picks the right one.')]
    fx = lambda p: [(a.replace('tan(7π/12)', 'tan((7π)/12)').replace('θ = 2π/5', 'θ = (2π)/5').replace('cos(2π/5)', 'cos((2π)/5)'), b) for a, b in p]
    return [q1(NC.rstrip('\n'), fx(p), e) for p, e in D]

# ================================================================ 1.5.7 Trig proofs
v1 = F.kind('1.5.7 Trig proofs', 'Proving identities', 'fg_triangle_identity', 1940, 'Spec 5.8 with 5.6 (proof using the angles of a triangle)')
@F.fam
def f_v1():
    A, B = .7, 1.1; C = PI - A - B; near(tan(A) + tan(B) + tan(C), tan(A) * tan(B) * tan(C)); near(1 / tan(A) / tan(B) + 1 / tan(B) / tan(C) + 1 / tan(C) / tan(A), 1); near(cos(A) ** 2 + cos(B) ** 2 + cos(C) ** 2 + 2 * cos(A) * cos(B) * cos(C), 1); near(sin(2 * A) + sin(2 * B) + sin(2 * C), 4 * sin(A) * sin(B) * sin(C))
    st = 'A, B and C are the angles of a triangle, measured in radians.'
    r = [x_ for x_ in (1, 2, 3)]; near(math.degrees(math.atan(1) + math.atan(2) + math.atan(3)), 180)
    D = [(st + '\nNone of the angles is a right angle.', [('Explain why tan C = -tan(A + B)', [['B1', 'A + B + C = π, so C = π - (A + B), and tan(π - θ) = -tan θ']]), ('Hence prove that\ntan A + tan B + tan C = tan A tan B tan C', [['M1', 'tan C = -(tan A + tan B)/(1 - tan A tan B)'], ['M1', 'multiplies up: tan C - tan A tan B tan C = -tan A - tan B'], ['A1*', 'rearranges to the result with no errors seen']]), ('Given that tan A = 1 and tan B = 2, find the value of tan C and hence show that C is the largest angle.', [['M1', '3 + tan C = 2 tan C'], ['A1', 'tan C = 3'], ['A1', 'all three tangents are positive, so the angles are acute, and tan is increasing for acute angles, so C is the largest']])], 'The angle sum of a triangle gets rid of C, and the addition formula does the rest.'),
         (st + '\nNone of the angles is a right angle.', [('Show that\ncot(A + B) ≡ (cot A cot B - 1)/(cot A + cot B)', [['M1', 'cot(A + B) = (1 - tan A tan B)/(tan A + tan B)'], ['A1*', 'divides top and bottom by tan A tan B']]), ('Hence prove that\ncot A cot B + cot B cot C + cot C cot A = 1', [['M1', 'C = π - (A + B), so cot C = -cot(A + B)'], ['M1', 'cot C(cot A + cot B) = 1 - cot A cot B'], ['A1*', 'expands and rearranges to the result']]), ('Use part (b) to find the exact value of cot A when the triangle is equilateral.', [['M1', '3 cot^2 A = 1'], ['A1', 'cot A = 1/√3, or equivalent, positive because A is acute']])], 'Cot changes sign when an angle is taken away from π, exactly as tan does.'),
         (st, [('Show that cos C = sin A sin B - cos A cos B', [['M1', 'cos C = cos(π - (A + B)) = -cos(A + B)'], ['A1*', '-(cos A cos B - sin A sin B), which gives the result']]), ('Hence prove that\ncos^2 A + cos^2 B + cos^2 C + 2 cos A cos B cos C = 1', [['M1', '(cos C + cos A cos B)^2 = sin^2 A sin^2 B'], ['M1', 'uses sin^2 A sin^2 B = (1 - cos^2 A)(1 - cos^2 B)'], ['M1', 'expands both sides, so cos^2 A cos^2 B cancels'], ['A1*', 'rearranges to the result with no errors seen']]), ('Given that A = B and that C = π/2, use part (b) to find the exact value of cos A.', [['M1', '2 cos^2 A = 1'], ['A1', 'cos A = 1/√2, or equivalent, positive because A is acute']])], 'Get the product of sines on its own before you square. Squaring then lets you swap every sine for a cosine.'),
         (st, [('Show that\nsin 2A + sin 2B ≡ 2 sin(A + B) cos(A - B)', [['M1', 'writes 2A = (A + B) + (A - B) and 2B = (A + B) - (A - B)'], ['M1', 'uses the addition formulae for sin on both terms'], ['A1*', 'the cos(A + B) sin(A - B) terms cancel to give the result']]), ('Hence prove that\nsin 2A + sin 2B + sin 2C = 4 sin A sin B sin C', [['M1', 'sin(A + B) = sin C, and sin 2C = 2 sin C cos C = -2 sin C cos(A + B)'], ['M1', 'takes out the factor 2 sin C: 2 sin C(cos(A - B) - cos(A + B))'], ['A1*', 'cos(A - B) - cos(A + B) = 2 sin A sin B, which gives the result']])], 'Write each double angle as a sum and a difference. After that sin C is a common factor, and the bracket is a difference of two addition formulae.')]
    return [v1(q, p, e) for q, p, e in D]

# ================================================================ 1.6.6 Growth and decay
w1 = F.kind('1.6.6 Growth and decay', 'Comparing models', 'fg_cool_unknown_room', 1945, 'Spec 6.7 with 4.5 (cooling with an unknown room temperature; layout of 2021 Nov P1 Q8)')
@F.fam
def f_w1():
    out = []
    for R, D, r, T, th in [(18, 72, R_(2, 3), 10, 30), (20, 64, R_(3, 4), 5, 35), (18, 50, R_(4, 5), 8, 30), (17, 81, R_(2, 3), 6, 24), (22, 54, R_(1, 3), 15, 24)]:
        a, b, c = R + D, R + D * r, R + D * r * r; assert all(S(v).q == 1 for v in (a, b, c)); k = -log(r) / T; t = -log((th - R) / D) / k; near(R + D * exp(-k * t), th); ri = 1 / r
        kt = '(1/%d) ln %s' % (T, fr(ri)) if ri.q == 1 else '(1/%d) ln(%s)' % (T, fr(ri))
        q = 'A cup of tea is left to cool in a room that is at a constant temperature.\nThe temperature of the tea, θ °C, t minutes after it is made is modelled by the equation\nθ = R + Ae^(-kt)\nwhere R, A and k are positive constants.\nThe temperature of the tea is %d °C when it is made, %d °C after %d minutes and %d °C after %d minutes.' % (a, b, T, c, 2 * T)
        parts = [('Show that\n(%d - R)^2 = (%d - R)(%d - R)' % (b, a, c), [['M1', '%d - R = A, %d - R = Ae^(-%dk) and %d - R = Ae^(-%dk)' % (a, b, T, c, 2 * T)], ['A1*', 'e^(-%dk) = (e^(-%dk))^2, so both sides equal A^2 e^(-%dk)' % (2 * T, T, 2 * T)]]),
                 ('Hence find the value of R and interpret it in the context of the model.', [['M1', '%d - %dR = %d - %dR, as the R^2 terms cancel' % (b * b, 2 * b, a * c, a + c)], ['A1', 'R = %d' % R], ['B1', 'the temperature of the room is %d °C' % R]]),
                 ('Find the exact value of k.', [['M1', 'e^(-%dk) = %d/%d' % (T, b - R, a - R)], ['A1', 'k = %s' % kt]]),
                 ('Find the time at which the temperature of the tea is %d °C, giving your answer to the nearest minute.' % th, [['M1', '%d = %d + %de^(-kt)' % (th, R, D)], ['A1', '%s minutes' % dp(t, 0)]])]
        out.append(w1(q, parts, 'The readings are equally spaced in time, so their differences from the room temperature form a geometric sequence. That gives an equation with R as the only unknown.'))
    return out

# ================================================================ 1.7.0 Second derivative
x1_ = F.kind('1.7.0 First principles, second derivative', 'Second derivative', 'fg_convex_all_k', 1935, 'Spec 7.1 with 2.3 (convex for all x, using a discriminant; layout of 2020 Nov P1 Q15)')
@F.fam
def f_x1():
    out = []
    for c, K, k in [(6, 4, 5), (24, 8, 10), (R_(3, 2), 2, R_(5, 2)), (54, 12, 15), (R_(27, 2), 6, R_(15, 2))]:
        # y = x^4 + k x^3 + c x^2 ; y'' = 12x^2 + 6k x + 2c ; 36k^2 - 96c <= 0 -> k^2 <= 8c/3
        assert R_(8, 3) * c == K * K; D = 36 * k * k - 96 * c; s = sqrt(D); assert s.is_rational; r = sorted([(-6 * k - s) / 24, (-6 * k + s) / 24]); x0 = -R_(K, 4); assert 12 * x0 ** 2 + 6 * K * x0 + 2 * c == 0
        q = 'The curve C has equation\ny = x^4 + kx^3 + %sx^2   x ∈ ℝ\nwhere k is a constant.' % pfr(S(c))
        parts = [('Given that C is convex for all values of x, show that k^2 ≤ %d' % (K * K), [['M1', 'd^2y/dx^2 = 12x^2 + 6kx + %s' % fr(S(2 * c))], ['M1', 'needs this to be never negative, so uses b^2 - 4ac ≤ 0: 36k^2 - %s ≤ 0' % fr(S(96 * c))], ['A1*', 'k^2 ≤ %d with no errors seen' % (K * K)]]),
                 ('Given instead that k = %s, find the exact x coordinates of the points of inflection of C.' % fr(S(k)), [['M1', 'solves 12x^2 + %sx + %s = 0' % (pfr(S(6 * k)), fr(S(2 * c)))], ['A1', 'x = %s and x = %s' % (fr(r[0]), fr(r[1]))]]),
                 ('When k = %d, there is one value of x for which d^2y/dx^2 = 0\nFind this value of x and explain why C does not have a point of inflection there.' % K, [['M1', 'd^2y/dx^2 = 12(x + %s)^2' % fr(-x0)], ['A1', 'x = %s' % fr(x0)], ['A1', 'the square is positive on both sides of this value, so d^2y/dx^2 does not change sign and there is no point of inflection']])]
        out.append(x1_(q, parts, 'Convex for all x means that the second derivative is never negative. It is a quadratic, so that is a question about its discriminant. In the last part it touches zero without changing sign.'))
    return out


# ================================================================ 1.9.1 Iteration, twins of the two A* questions
i5 = F.kind('1.9.1 Iteration', 'Convergence and diagrams', 'fg_iter_quotient_chain', 1945, '2023 P1 Q15')
@F.fam
def f_i5():
    out = []
    for k, q, r in [(5, 3, 3), (4, 3, 5), (9, 3, 2.5), (6, 4, 2), (3, 4, 1.5)]:
        E = lambda v: exp(q * v); f = lambda v: k * v * exp(v) / rt(E(v) - r); m = q - 2; lo = log(r) / q
        h = lambda v: 2 * (E(v) - r) - v * (m * E(v) + 2 * r); g = lambda v: 2 * (E(v) - r) / (m * E(v) + 2 * r); rs = roots_of(h, lo + 1e-6, 5); assert len(rs) == 2 and rs[0] > 0, rs
        al, be = rs; x1 = 1 if q == 3 else .8; assert al < x1 < be; xs = it(g, x1, 1); near(lim(g, x1), be, 1e-9); l, u, fl, fu = check_dp(h, al, 3); R = '%g' % r; ex = 'e^(%dx)' % q; mt = '%sx' % ('' if m == 1 else m); r2 = '%g' % (2 * r)
        fp = lambda v: k * exp(v) * (E(v) * (2 - m * v) - 2 * r * v - 2 * r) / (2 * (E(v) - r) ** 1.5); near((f(lo + 1 + 1e-5) - f(lo + 1 - 1e-5)) / 2e-5, fp(lo + 1), 1e-4)
        ft = '(%dxe^x)/√(%s - %s)' % (k, ex, R)
        qn = NC + 'The curve C has equation y = f(x), where\nf(x) = %s   x > (1/%d) ln %s' % (ft, q, R)
        parts = [("Show that\nf'(x) = (%de^x(%s(2 - %s) + Ax + B))/(2(%s - %s)^(3/2))\nwhere A and B are constants to be found." % (k, ex, mt, ex, R),
                  [['M1', 'uses the quotient rule, or the product rule with (%s - %s)^(-1/2)' % (ex, R)], ['M1', 'uses the chain rule: d/dx (%s - %s)^(1/2) = %s%s(%s - %s)^(-1/2)' % (ex, R, '(3/2)' if q == 3 else '2', ex, ex, R)],
                   ['A1', "f'(x) = ((%d + %dx)e^x(%s - %s)^(1/2) - %sxe^x %s(%s - %s)^(-1/2))/(%s - %s)" % (k, k, ex, R, pfr(R_(k * q, 2)), ex, ex, R, ex, R)], ['M1', 'multiplies top and bottom by 2(%s - %s)^(1/2) and takes out the factor %de^x' % (ex, R, k)], ['A1', 'A = -%s and B = -%s' % (r2, r2)]]),
                 ('Hence show that the x coordinates of the turning points of C are the solutions of the equation\nx = (2%s - %s)/(%s%s + %s)' % (ex, r2, '' if m == 1 else m, ex, r2), [['M1', '%s(2 - %s) - %sx - %s = 0, as %de^x is not zero' % (ex, mt, r2, r2, k)], ['A1*', 'collects the terms in x and divides, with no errors seen']]),
                 ('The equation in part (b) has two positive solutions α and β, where α < β\nUsing the iteration formula\nx_(n + 1) = (2e^(%dx_n) - %s)/(%se^(%dx_n) + %s)\nwith x_1 = %g, find\n(i) the value of x_2 to 3 decimal places,\n(ii) the value of β to 3 decimal places.' % (q, r2, '' if m == 1 else m, q, r2, x1), [['M1', '(i) substitutes x_1 = %g' % x1], ['A1', 'x_2 = %s' % dp(xs[1], 3)], ['A1', '(ii) β = %s' % dp(be, 3)]]),
                 ('Using a suitable interval and a suitable function that should be stated, show that α = %s to 3 decimal places.' % dp(al, 3), [['M1', 'h(x) = 2%s - %s - x(%s%s + %s), with h(%s) = %s and h(%s) = %s' % (ex, r2, '' if m == 1 else m, ex, r2, l, wk(fl, 2), u, wk(fu, 2))], ['A1', 'change of sign and h is continuous, so α = %s to 3 decimal places' % dp(al, 3)]])]
        out.append(i5(qn, parts, 'Clear the negative power by multiplying top and bottom by the root, then look for the common factor. The iteration runs away from α, which is why α is checked with a sign change instead.'))
    return out

i6 = F.kind('1.9.1 Iteration', 'Convergence and diagrams', 'fg_iter_no_limit', 1930, '2019 P2 Q11')
@F.fam
def f_i6():
    out = []
    for a, B, x1 in [(1, 3, 1.8), (1, 2.5, 1.7), (2, 3, 1.2), (3, 4, 1.1), (2, 4, 1.4)]:
        f = lambda v: (a * v) ** v - B; al = [t for t in roots_of(f, 1 / a + .01, 4)][0]; g = lambda v: B / a * (a * v) ** (1 - v); near(g(al), al); assert abs(1 - al - log(B)) > 1.05
        lo = math.floor(al * 10) / 10; xs = it(g, x1, 40); assert max(abs(v - al) for v in xs[-3:]) > .1; s1 = [v > al for v in xs[:8]]; assert all(s1[i] != s1[i + 1] for i in range(7))
        b = 'x' if a == 1 else '(%dx)' % a; ln_ = 'ln x' if a == 1 else 'ln(%dx)' % a; bn = 'x_n' if a == 1 else '(%dx_n)' % a; c = fr(nsimplify(B) / a); c = c if '/' not in c else '%g' % (B / a) if len('%g' % (B / a)) < 5 else pfr(nsimplify(B) / a)
        q = 'The curve C has equation y = %s^x, where x > 0' % b
        parts = [('Find, by firstly taking logarithms, the exact x coordinate of the turning point of C.\nSolutions based entirely on graphical or numerical methods are not acceptable.', [['M1', 'ln y = x %s' % ln_], ['M1', 'differentiates implicitly, with the product rule on the right'], ['A1', '(1/y) dy/dx = %s + 1' % ln_], ['M1', 'dy/dx = 0 gives %s = -1' % ln_], ['A1', 'x = 1/e' if a == 1 else 'x = 1/(%de)' % a]]),
                 ('The point P(α, %g) lies on C, where α > 1/e\nShow that %.1f < α < %.1f' % (B, lo, lo + .1), [['M1', 'y = %s at x = %.1f and y = %s at x = %.1f' % (wk(f(lo) + B, 3), lo, wk(f(lo + .1) + B, 3), lo + .1)], ['A1', 'y is continuous and %g is between these values, so %.1f < α < %.1f' % (B, lo, lo + .1)]]),
                 ('A student uses the iteration formula\nx_(n + 1) = %s%s^(1 - x_n)\nwith x_1 = %g to try to find α.\nFind the value of x_4, giving your answer to 3 decimal places.' % (c, bn, x1), [['M1', 'x_2 = %s and x_3 = %s' % (wk(xs[1], 4), wk(xs[2], 4))], ['A1', 'x_4 = %s' % dp(xs[3], 3)]]),
                 ('Describe the long-term behaviour of x_n', [['B1', 'the values are alternately above and below α'], ['B1', 'they do not get closer to α, so the iteration does not converge']])]
        out.append(i6(q, parts, 'The power rule and the rule for a^x both fail when x is in the base and in the power, so take logs first. Keep pressing equals to see what an iteration really does before you describe it.'))
    return out

# ================================================================ 1.9.4 Numerical methods in context
c2 = F.kind('1.9.4 Numerical methods in context', 'Numerical methods in context', 'fg_num_firework', 1770, 'Spec 9.5 (Newton-Raphson in context; layout of 2025 P1 Q9)')
@F.fam
def f_c2():
    out = []
    for A, T, x0, what in [(6, 2, 5, 'a toy rocket'), (12, 3, 7, 'a firework'), (20, 4, 10, 'a model glider'), (30, 5, 13, 'a drone'), (42, 6, 16, 'a kite')]:
        f = lambda t: A * log(t + 1) - t * t / 2; d = lambda t: A / (t + 1) - t; near(d(T), 0); r = [v for v in roots_of(f, .5, 40)]; assert len(r) == 1; L = math.floor(r[0]); x1 = x0 - f(x0) / d(x0)
        q = 'The height, H metres, of %s above the ground t seconds after it is launched is modelled by the equation\nH = %d ln(t + 1) - (1/2)t^2   t ≥ 0' % (what, A)
        parts = [('Find the greatest height that the model predicts, giving your answer to 3 significant figures.', [['M1', 'dH/dt = %d/(t + 1) - t' % A], ['M1', 'dH/dt = 0 gives t^2 + t - %d = 0' % A], ['A1', 't = %d, rejecting t = %d as t ≥ 0' % (T, -T - 1)], ['A1', 'H = %d ln %d - %s = %s metres' % (A, T + 1, fr(R_(T * T, 2)), sf(f(T)))]]),
                 ('Show that the model predicts that it returns to the ground between %d and %d seconds after launch.' % (L, L + 1), [['M1', 'at t = %d, H = %s and at t = %d, H = %s' % (L, wk(f(L), 3), L + 1, wk(f(L + 1), 3))], ['A1', 'change of sign and H is continuous, so H = 0 at a time between %d and %d seconds' % (L, L + 1)]]),
                 ('Taking %d as a first approximation to this time, apply the Newton-Raphson method once to find a second approximation, giving your answer to 2 decimal places.' % x0, [['M1', '%d - (%s)/(%s)' % (x0, wk(f(x0), 4), wk(d(x0), 4))], ['A1', '%s seconds' % dp(x1, 2)]]),
                 ('Explain why t = %d could not be used as the first approximation.' % T, [['B1', 'dH/dt = 0 at t = %d, so the method would need division by zero, as the tangent is horizontal and never meets the t-axis' % T]])]
        out.append(c2(q, parts, 'Newton-Raphson needs the gradient, and you found that in part (a). At the greatest height the gradient is zero, so that is the one place you must not start.'))
    return out

c3 = F.kind('1.9.4 Numerical methods in context', 'Numerical methods in context', 'fg_num_tin', 1800, 'Spec 9.5 with 7.3 (a tin with a fixed surface area; layout of 2022 P1 Q8)')
@F.fam
def f_c3():
    out = []
    for V, Sf, x1 in [(330, 300, 5), (400, 330, 5), (500, 400, 6), (250, 240, 5), (800, 520, 7)]:
        f = lambda r: PI * r ** 3 - Sf / 2 * r + V; rs = roots_of(f, .5, 12); assert len(rs) == 2; al, be = rs; g = lambda r: rt((Sf * r - 2 * V) / (2 * PI * r)); xs = it(g, x1, 2); near(lim(g, x1), be, 1e-9); a0 = math.floor(al); hh = V / (PI * be * be)
        q = 'A closed cylindrical tin has radius r cm and height h cm.\nThe volume of the tin is %d cm^3 and its total surface area is %d cm^2' % (V, Sf)
        parts = [('Show that\nπr^3 - %dr + %d = 0' % (Sf // 2, V), [['B1', 'πr^2h = %d and 2πr^2 + 2πrh = %d' % (V, Sf)], ['M1', '2πr^2 + %d/r = %d' % (2 * V, Sf)], ['A1*', 'multiplies by r, divides by 2 and rearranges with no errors seen']]),
                 ('Show that this equation has a root between %d and %d' % (a0, a0 + 1), [['M1', 'f(%d) = %s and f(%d) = %s' % (a0, wk(f(a0), 3), a0 + 1, wk(f(a0 + 1), 3))], ['A1', 'change of sign and f is continuous, so there is a root between %d and %d' % (a0, a0 + 1)]]),
                 ('The equation has one other positive root, β.\nUse the iteration formula\nr_(n + 1) = √(%d/π - %d/(πr_n))\nwith r_1 = %d to find\n(i) the value of r_3 to 3 decimal places,\n(ii) the value of β to 3 decimal places.' % (Sf // 2, V, x1), [['M1', '(i) r_2 = %s' % wk(xs[1], 5)], ['A1', 'r_3 = %s' % dp(xs[2], 3)], ['A1', '(ii) β = %s' % dp(be, 3)]]),
                 ('Hence find the height of the tin when r = β, giving your answer to 3 significant figures.', [['M1', 'h = %d/(π × %s^2)' % (V, dp(be, 3))], ['A1', '%s cm' % sf(hh)]])]
        out.append(c3(q, parts, 'Two different tins fit the facts, a tall thin one and a short wide one, which is why the cubic has two positive roots. Use the volume to get h, because it is the shorter formula.'))
    return out

# ================================================================ 1.10.3 Position vectors
g1 = F.kind('1.10.3 Position vectors', 'Position vectors and distances', 'fg_pos_locus', 1800, 'Spec 10.4 with 3.2 (distances between position vectors leading to a circle)')
@F.fam
def f_g1():
    out = []
    for (a, b), (c, d), n in [((1, 2), (7, 5), 2), ((-3, 4), (3, 1), 2), ((2, -1), (10, 3), 3), ((0, 5), (6, -1), 2), ((-4, -2), (4, 6), 3)]:
        N = n * n; cx, cy = R_(N * c - a, N - 1), R_(N * d - b, N - 1); r = sqrt(R_(N, (N - 1) ** 2) * ((a - c) ** 2 + (b - d) ** 2)); t = lambda p, q_: '%si %sj' % (co1(p, '') if p not in (1, -1) else ('' if p == 1 else '-'), ('+ ' if q_ > 0 else '- ') + ('' if abs(q_) == 1 else str(abs(q_))))
        A = '5j' if (a, b) == (0, 5) else t(a, b); B = t(c, d); sq = lambda v, z: v + '^2' if z == 0 else '(%s %s)^2' % (v, sgnum(-z)); wd = {2: 'twice', 3: 'three times'}[n]
        far = sqrt(cx ** 2 + cy ** 2) + r
        q = NC + 'The points A and B have position vectors %s and %s respectively.\nThe point P has position vector xi + yj\nThe distance AP is %s the distance BP.' % (A, B, wd)
        parts = [('Show that P lies on a circle, and find the coordinates of the centre and the exact radius of this circle.', [['M1', '%s + %s = %d(%s + %s)' % (sq('x', a), sq('y', b), N, sq('x', c), sq('y', d))], ['M1', 'expands, collects terms and divides by %d: %s = 0' % (N - 1, poly_txt([(1, 'x^2'), (1, 'y^2'), (-2 * cx, 'x'), (-2 * cy, 'y'), (cx ** 2 + cy ** 2 - r ** 2, '')]))], ['M1', 'completes the square: %s + %s = %s' % (sq('x', cx) if cx.q == 1 else '(x %s)^2' % (('- ' if cx > 0 else '+ ') + fr(abs(cx))), sq('y', cy) if cy.q == 1 else '(y %s)^2' % (('- ' if cy > 0 else '+ ') + fr(abs(cy))), fr(r ** 2))], ['A1', 'this is a circle with centre (%s, %s)' % (fr(cx), fr(cy))], ['A1', 'radius %s' % sd(r)]]),
                 ('Hence find the greatest possible value of |OP|, where O is the origin, giving your answer to 3 significant figures.', [['M1', 'adds the radius to the distance from O to the centre'], ['A1', sf(far)]])]
        for th in (0.3, 2.0): X, Y = float(cx) + float(r) * cos(th), float(cy) + float(r) * sin(th); near(math.hypot(X - a, Y - b), n * math.hypot(X - c, Y - d))
        out.append(g1(q, parts, 'Square the distances before you do anything else, and remember to square the multiplier too. The point of the circle furthest from O is on the line through O and the centre.'))
    return out

g2 = F.kind('1.10.3 Position vectors', 'Position vectors and distances', 'fg_pos_equidistant', 1770, 'Spec 10.4 (an unknown point in three dimensions, equal distances, then an area)')
@F.fam
def f_g2():
    out = []
    v3 = lambda v: ''.join(('' if i == 0 else ' ') + (('- ' if i else '-') if x < 0 else ('+ ' if i else '')) + ('' if abs(x) == 1 else str(abs(x))) + 'ijk'[i] for i, x in enumerate(v) if x)
    for A, B in [((1, 2, 3), (3, -4, 5)), ((2, 1, -1), (4, 3, 3)), ((5, 1, 2), (-1, 3, 6)), ((3, -2, 1), (1, 6, 5)), ((4, 2, -3), (-2, 5, 1))]:
        z = R_(sum(v * v for v in B) - sum(v * v for v in A), 2 * (B[2] - A[2])); C = (0, 0, z); d2 = A[0] ** 2 + A[1] ** 2 + (z - A[2]) ** 2; assert d2 == B[0] ** 2 + B[1] ** 2 + (z - B[2]) ** 2
        ab2 = sum((p - q_) ** 2 for p, q_ in zip(A, B)); M = [R_(p + q_, 2) for p, q_ in zip(A, B)]; h2 = M[0] ** 2 + M[1] ** 2 + (z - M[2]) ** 2; ar = sqrt(ab2 * h2) / 2; assert h2 == d2 - R_(ab2, 4)
        kt = lambda c: '(λ %s)^2' % sgnum(-c)
        q = NC + 'The points A and B have position vectors %s and %s respectively.\nThe point C has position vector λk, where λ is a constant.\nGiven that AC = BC,' % (v3(A), v3(B))
        parts = [('find the value of λ', [['M1', '%d + %d + %s = %d + %d + %s' % (A[0] ** 2, A[1] ** 2, kt(A[2]), B[0] ** 2, B[1] ** 2, kt(B[2]))], ['M1', 'expands, so that λ^2 cancels'], ['A1', 'λ = %s' % fr(z)]]),
                 ('Find the exact length of AB.', [['M1', 'AB = √(%d + %d + %d)' % tuple((q_ - p) ** 2 for p, q_ in zip(A, B))], ['A1', sd(sqrt(ab2))]]),
                 ('Find the area of triangle ABC, giving your answer to 3 significant figures.', [['M1', 'the midpoint M of AB has position vector with components %s, and CM is perpendicular to AB as the triangle is isosceles' % (', '.join(fr(m) for m in M[:2]) + ' and ' + fr(M[2]))], ['M1', 'CM = √%s' % (fr(h2) if h2.q == 1 else '(%s)' % fr(h2))], ['A1', 'area = (1/2) × AB × CM = %s' % sf(ar)]])]
        out.append(g2(q, parts, 'A point with only a k component is on the z-axis. Once the triangle is isosceles, the line from C to the midpoint of AB is its height, which saves you finding an angle.'))
    return out

# ================================================================ 1.10.4 Geometric proof
j1 = F.kind('1.10.4 Vector problem solving', 'Collinearity', 'fg_vec_three_lines', 1940, 'Spec 10.5 (three lines through one point; layout of 2019 P2 Q10)')
@F.fam
def f_j1():
    out = []
    for (m, m1), (n, n1) in [((1, 1), (2, 1)), ((2, 1), (3, 1)), ((1, 2), (1, 1)), ((3, 1), (3, 2)), ((3, 2), (1, 1))]:
        p, q_ = R_(m, m + m1), R_(n, n + n1); lam = (1 - p) / (1 - p * q_); mu = (1 - q_) / (1 - p * q_); u, v = 1 - lam, lam * q_; assert u == mu * p and v == 1 - mu; x = v / (u + v); r = x / (1 - x)
        q = 'In triangle OAB, vec(OA) = a and vec(OB) = b\nThe point P lies on OA with OP : PA = %d : %d and the point Q lies on OB with OQ : QB = %d : %d\nThe lines AQ and BP meet at the point R.' % (m, m1, n, n1)
        parts = [('Show that vec(OR) = (1 - λ)a + %sλb, where λ is a scalar constant.' % pfr(q_), [['M1', 'vec(AQ) = %sb - a' % pfr(q_)], ['A1*', 'R is on AQ, so vec(OR) = a + λ(%sb - a), which gives the result' % pfr(q_)]]),
                 ('By writing vec(OR) in a second way, find vec(OR) in terms of a and b', [['M1', 'R is on BP, so vec(OR) = b + μ(%sa - b)' % pfr(p)], ['M1', 'compares coefficients: 1 - λ = %sμ and %sλ = 1 - μ' % (pfr(p), pfr(q_))], ['A1', 'λ = %s and μ = %s' % (fr(lam), fr(mu))], ['A1', 'vec(OR) = %sa + %sb' % (pfr(u), pfr(v))]]),
                 ('The line OR extended meets AB at the point S.\nFind the ratio AS : SB, giving your answer in its simplest form.', [['M1', 'vec(OS) = m(%sa + %sb), and S is on AB, so the coefficients sum to 1' % (pfr(u), pfr(v))], ['A1', 'm = %s, so vec(OS) = %sa + %sb' % (fr(1 / (u + v)), pfr(1 - x), pfr(x))], ['A1', 'AS : SB = %d : %d' % (r.p, r.q)]])]
        out.append(j1(q, parts, 'R is on two lines, so it has two descriptions, and a and b are not parallel, so the coefficients must match. A point on AB always has coefficients of a and b that add up to 1.'))
    return out

# ================================================================ 1.1.0 Proof
k1 = F.kind('1.1.0 Methods of proof', 'Proof by contradiction', 'fg_proof_cubic_root', 1945, 'Spec 1.1 (a cubic with no rational roots; layout of 2024 P1 Q15)')
@F.fam
def f_k1():
    out = []
    for e, a2, a1, b, y in [('x^3 + x + 1', 0, 1, 1, 0), ('x^3 - 5x + 3', 0, -5, 3, 0), ('x^3 + x^2 + 1', 1, 0, 1, 0), ('x^3 - 3x^2 + 5', -3, 0, 5, 0)]:
        pq = 'p^3 %s' % ((('+ ' if a2 > 0 else '- ') + ('' if abs(a2) == 1 else str(abs(a2))) + 'p^2q') if a2 else (('+ ' if a1 > 0 else '- ') + ('' if abs(a1) == 1 else str(abs(a1))) + 'pq^2')) + ' + %sq^3 = 0' % ('' if b == 1 else b)
        for P_ in (0, 1):
            for Q_ in (0, 1):
                if P_ or Q_: assert (P_ ** 3 + a2 * P_ * P_ * Q_ + a1 * P_ * Q_ * Q_ + b * Q_ ** 3) % 2 == 1
        q = 'Prove by contradiction that the equation\n%s = 0\nhas no rational roots.' % e
        sch = [['B1', 'assumes that there is a rational root x = p/q, where p and q are integers with no common factor'], ['M1', 'substitutes and multiplies by q^3 to get %s' % pq], ['M1', 'p and q both odd: the left-hand side is the sum of three odd numbers, so it is odd'], ['A1', 'p even, q odd, and p odd, q even: in each case two terms are even and one is odd, so the left-hand side is odd'], ['A1', '0 is even and p and q cannot both be even, so this is a contradiction and there are no rational roots']]
        out.append(k1(q, sch, 'Clear the fractions first, then think only about odd and even. There are three cases to check, because no common factor rules out both being even.'))
    return out

k2 = F.kind('1.1.0 Methods of proof', 'Proof by contradiction', 'fg_proof_surd_sum', 1935, 'Spec 1.1 (a sum of two surds is irrational; layout of 2026 P1 Q15)')
@F.fam
def f_k2():
    out = []
    for a, b in [(2, 3), (2, 5), (3, 5), (5, 7), (3, 7)]:
        q = 'You may assume that √%d is irrational.' % (a * b)
        parts = [('Prove by contradiction that √%d + √%d is irrational.' % (a, b), [['B1', 'assumes that √%d + √%d is rational, so it equals p/q, where p and q are integers and q is not zero' % (a, b)], ['M1', 'squares both sides: %d + 2√%d = (p^2)/(q^2)' % (a + b, a * b)], ['A1', '√%d = (p^2 - %dq^2)/(2q^2)' % (a * b, a + b)], ['A1', 'the right-hand side is a fraction of integers, so √%d would be rational, which is a contradiction, so √%d + √%d is irrational' % (a * b, a, b)]]),
                 ('Hence prove that √%d - √%d is also irrational.' % (b, a), [['M1', '(√%d - √%d)(√%d + √%d) = %d' % (b, a, b, a, b - a)], ['A1', 'if √%d - √%d were rational, then √%d + √%d = %d/(√%d - √%d) would be rational too, which contradicts part (a)' % (b, a, a, b, b - a, b, a)]])]
        out.append(k2(q, parts, 'Squaring turns two surds into one, and the one left over is the surd you were told about. Part (b) says "hence", so link the two numbers through the difference of two squares.'))
    return out

k3 = F.kind('1.1.0 Methods of proof', 'Proof by contradiction', 'fg_proof_log_irrational', 1810, 'Spec 1.1 with 6.3 (an irrational logarithm; layout of 2020 Nov P1 Q16)')
@F.fam
def f_k3():
    out = []
    for a, b, why in [(2, 3, 'the left-hand side is even and the right-hand side is odd'), (3, 10, 'the left-hand side is odd and the right-hand side is even'), (2, 7, 'the left-hand side is even and the right-hand side is odd'), (5, 6, 'the left-hand side is odd and the right-hand side is even'), (4, 9, 'the left-hand side is even and the right-hand side is odd')]:
        q = 'Prove by contradiction that log_%d (%d) is irrational.' % (a, b)
        sch = [['B1', 'assumes that log_%d (%d) = p/q, where p and q are integers' % (a, b)], ['B1', 'p and q can be taken as positive, because log_%d (%d) > 0' % (a, b)], ['M1', '%d^(p/q) = %d, so %d^p = %d^q' % (a, b, a, b)], ['A1', 'for positive integers p and q, %s' % why], ['A1', 'this is a contradiction, so log_%d (%d) is irrational' % (a, b)]]
        out.append(k3(q, sch, 'Change the log into a power and raise both sides to q so that everything is a whole number. You need p and q to be positive, because a power of zero would make both sides 1.'))
    return out

# ================================================================ 1.8.6 Differential equations
l1 = F.kind('1.8.6 Differential equations', 'Modelling with differential equations', 'fg_de_reaction', 1940, 'Spec 8.8 with 2.10 (a chemical reaction, partial fractions; layout of 2024 P2 Q12)')
@F.fam
def f_l1():
    out = []
    for a, b, T, x1 in [(6, 3, 5, 2), (4, 2, 10, 1), (10, 5, 4, 3), (9, 3, 6, 1), (8, 2, 3, 1)]:
        rr = R_(b * (a - x1), a * (b - x1)); d = a - b; K = log(rr) / (d * T); X = lambda t: a * b * (exp(d * K * t) - 1) / (a * exp(d * K * t) - b); near(X(T), x1); e = 1e-5; near((X(2 + e) - X(2 - e)) / (2 * e), K * (a - X(2)) * (b - X(2)), 1e-6)
        g = math.gcd(a, b); a_, b_ = a // g, b // g; assert b_ == 1
        q = 'In a chemical reaction, the mass, x grams, of a substance t minutes after the reaction starts is modelled by the differential equation\ndx/dt = k(%d - x)(%d - x)   0 ≤ x < %d\nwhere k is a positive constant.\nWhen the reaction starts, x = 0' % (a, b, b)
        parts = [('Express 1/((%d - x)(%d - x)) in partial fractions.' % (a, b), [['M1', '1 = A(%d - x) + B(%d - x)' % (b, a)], ['A1', '1/(%d(%d - x)) - 1/(%d(%d - x))' % (d, b, d, a)]]),
                 ('Solve the differential equation to show that\n(%d - x)/(%d(%d - x)) = e^(%dkt)' % (a, a_, b, d), [['M1', 'separates the variables and integrates: (1/%d)(-ln(%d - x) + ln(%d - x)) = kt + c' % (d, b, a)], ['A1', 'ln((%d - x)/(%d - x)) = %dkt + d, where d = %dc' % (a, b, d, d)], ['M1', 'x = 0 when t = 0: d = ln %d' % a_], ['A1*', 'combines the logs and takes exponentials with no errors seen']]),
                 ('Given that x = %d when t = %d, find the value of k to 3 significant figures.' % (x1, T), [['M1', 'e^(%dk) = %s' % (d * T, fr(rr))], ['A1', 'k = %s' % sf(K)]]),
                 ('State what happens to x as t becomes large, giving a reason.', [['B1', 'x approaches %d, because e^(%dkt) increases without limit, so %d - x must approach 0' % (b, d, b)]])]
        out.append(l1(q, parts, 'Watch the signs when you integrate, because each x has a minus in front of it. The limit comes from the bracket that has to shrink to zero.'))
    return out
