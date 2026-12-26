"""Grade fill 4 (26 Dec 2026): more A kinds on February mock topics with only one or two.
Pure topics 1.2.2, 1.2.3, 1.2.4, 1.2.8, 1.2.9, 1.4.0, 1.4.1, 1.6.3, 1.9.3. See t_fill1.py and docs/mock-bank/grade-fill.md."""
import math
from math import comb, log, exp, log2, sqrt as rt
from sympy import Rational as R_, sqrt, symbols, expand, nsimplify, S, factor, Poly, solveset, diff
from fillkit import Fill, NC, NG, quad, near, dp, sf, wk, br, sd, roots_of, same, fr, pfr, poly_tight as poly_txt, sgnum

F = Fill(); RATE = F.RATE; register = F.register
x = symbols('x', real=True)


def co1(v, s):
    return s if v == 1 else '-' + s if v == -1 else fr(v) + s


def pm(v, s=''):
    """' + 3x' or ' - 3x'"""
    a = abs(v); return (' - ' if v < 0 else ' + ') + (s if a == 1 and s else fr(a) + s)


# ================================================================ 1.2.2 Quadratics
qk = F.kind('1.2.2 Quadratics', 'The discriminant', 'fd_disc_all_k', 1770, 'Spec 2.3 (the discriminant and completing the square in a proof; layout of 2024 P1 Q15)')
@F.fam
def f_qk():
    out = []
    for p, q_, r, s in [(1, 3, 1, 1), (2, 1, 1, -3), (1, -4, 1, -7), (1, 5, 2, 3), (3, 1, 1, -2)]:
        # x^2 + (p k + q)x + (r k + s) = 0 ; disc = p^2k^2 + (2pq - 4r)k + q^2 - 4s
        a, b, c = p * p, 2 * p * q_ - 4 * r, q_ * q_ - 4 * s; h = R_(b, 2 * a); m = c - R_(b * b, 4 * a); assert m > 0, (p, q_, r, s, m)
        dt = poly_txt([(a, 'k^2'), (b, 'k'), (c, '')]); sq = '%s(k%s)^2%s' % ('' if a == 1 else a, pm(h) if h else '', pm(m))
        # k giving the smallest difference between the roots: difference = sqrt(disc)
        q = 'The equation\nx^2 + (%s%s)x + (%s%s) = 0\nwhere k is a real constant, has roots α and β.' % (co1(p, 'k'), pm(q_), co1(r, 'k'), pm(s))
        parts = [('Show that the discriminant of the equation is %s' % dt, [['M1', '(%s%s)^2 - 4(%s%s)' % (co1(p, 'k'), pm(q_), co1(r, 'k'), pm(s))], ['A1*', 'expands and simplifies to %s' % dt]]),
                 ('Hence prove that the equation has two distinct real roots for all values of k.', [['M1', 'completes the square: %s' % sq], ['A1', 'a square is never negative, so the discriminant is at least %s, which is greater than 0, so there are two distinct real roots for all k' % fr(m)]]),
                 ('Find the least possible difference between α and β, giving your answer as an exact value, and state the value of k for which it occurs.', [['M1', 'the roots are (-b ± √(discriminant))/2, so their difference is √(discriminant)'], ['A1', 'least difference %s' % sd(sqrt(m))], ['B1', 'k = %s' % fr(-h)]])]
        out.append(qk(q, parts, 'You are not solving for x at any point. The discriminant is itself a quadratic in k, and completing the square on it shows its least value.'))
    return out

qr = F.kind('1.2.2 Quadratics', 'Completing the square', 'fd_recip_max', 1730, 'Spec 2.3 (greatest value from a completed square; layout of 2024 P1 Q15)')
@F.fam
def f_qr():
    out = []
    for a, p, q_, N in [(2, 3, 5, 30), (3, 1, 4, 24), (2, -4, 3, 21), (1, 5, 6, 48), (4, 2, 7, 35)]:
        b, c = -2 * a * p, a * p * p + q_; t = poly_txt([(a, 'x^2'), (b, 'x'), (c, '')]); g = R_(N, q_); k = R_(N, q_ + 4 * a)
        q = NC + 'f(x) = %s   x ∈ ℝ' % t; sq = '%s(x%s)^2 + %d' % ('' if a == 1 else a, pm(-p), q_)
        parts = [('Write f(x) in the form a(x + b)^2 + c, where a, b and c are integers.', [['M1', '%s(x%s)^2 + ...' % ('' if a == 1 else a, pm(-p))], ['A1', sq]]),
                 ('The function g is defined by\ng(x) = %d/(f(x))   x ∈ ℝ\nFind the range of g.' % N, [['M1', 'g(x) is greatest when f(x) is least: %d/%d' % (N, q_)], ['A1', 'greatest value %s' % fr(g)], ['A1', '0 < g(x) ≤ %s, since f(x) is positive and can be as large as you like' % fr(g)]]),
                 ('Solve the equation g(x) = %s' % fr(k), [['M1', 'f(x) = %d, so %s(x%s)^2 = %d' % (q_ + 4 * a, '' if a == 1 else a, pm(-p), 4 * a)], ['A1', 'x = %d and x = %d' % (p - 2, p + 2)]])]
        near(N / float((a * x ** 2 + b * x + c).subs(x, p + 2)), k)
        out.append(qr(q, parts, 'A fraction with a positive top is biggest when the bottom is smallest. It gets as close to 0 as you like but never reaches it, so one end of the range is a strict inequality.'))
    return out

# ================================================================ 1.2.3 Simultaneous equations
sk = F.kind('1.2.3 Simultaneous equations', 'Tangency', 'fd_sim_range_k', 1760, 'Spec 2.4 with 2.3 (a line through a fixed point meeting a curve; layout of 2023 P1 Q10)')
@F.fam
def f_sk():
    out = []
    for b, c, d in [(3, 10, 1), (-2, 7, 3), (5, 12, 3), (1, 13, 4), (-4, 11, 2)]:
        # y = x^2 + b x + c, line y = kx + d, c - d = n^2 -> x^2 + (b-k)x + n^2 ; tangent k = b ± 2n
        n = math.isqrt(c - d); assert n * n == c - d; k1, k2 = b - 2 * n, b + 2 * n
        q = 'The curve C has equation y = %s\nThe line l has equation y = kx %s, where k is a constant.' % (poly_txt([(1, 'x^2'), (b, 'x'), (c, '')]), sgnum(d))
        parts = [('Show that the x coordinates of any points where l meets C satisfy the equation\nx^2 + (%d - k)x + %d = 0' % (b, n * n), [['B1*', 'kx %s = %s, rearranged with no errors seen' % (sgnum(d), poly_txt([(1, 'x^2'), (b, 'x'), (c, '')]))]]),
                 ('Given that l does not meet C, find the range of possible values of k.', [['M1', 'uses b^2 - 4ac < 0: (%d - k)^2 - %d < 0' % (b, 4 * n * n)], ['A1', 'critical values k = %d and k = %d' % (k1, k2)], ['A1', '%d < k < %d' % (k1, k2)]]),
                 ('Given instead that l is a tangent to C and that k > 0, find the coordinates of the point where l touches C.', [['M1', 'k = %d gives x^2 - %dx + %d = 0' % (k2, 2 * n, n * n)], ['A1', 'x = %d' % n], ['A1', '(%d, %d)' % (n, k2 * n + d)]])]
        assert k1 < 0 or k1 <= 0
        near(n * n + b * n + c, k2 * n + d)
        out.append(sk(q, parts, 'All the lines y = kx %s go through (0, %d), and k turns the line round that point. Between the two tangents it misses the curve.' % (sgnum(d), d)))
    return out

s3 = F.kind('1.2.3 Simultaneous equations', 'Linear and quadratic', 'fd_sim_cubes', 1780, 'Spec 2.4 (elimination by substitution where the cubes cancel; layout of 2020 Nov P1 Q7)')
@F.fam
def f_s3():
    out = []
    for d, xx in [(2, 4), (3, 5), (1, 5), (4, 3), (5, 2)]:
        # x - y = d, x^3 - y^3 = V
        y0 = xx - d; V = xx ** 3 - y0 ** 3; other = -y0; assert other ** 3 - (other - d) ** 3 == V
        q0 = poly_txt([(3 * d, 'y^2'), (3 * d * d, 'y'), (d ** 3 - V, '')]); g = math.gcd(math.gcd(3 * d, 3 * d * d), V - d ** 3)
        q1 = poly_txt([(3 * d // g, 'y^2'), (3 * d * d // g, 'y'), ((d ** 3 - V) // g, '')])
        pts = sorted({(xx, y0), (-y0, -xx)}, reverse=True); assert len(pts) == 2
        q = NC + 'The line with equation x - y = %d meets the curve with equation x^3 - y^3 = %d at two points, P and Q.' % (d, V)
        parts = [('Show that the y coordinates of P and Q satisfy the equation\n%s = 0' % q1, [['M1', 'substitutes x = y + %d: (y + %d)^3 - y^3 = %d' % (d, d, V)], ['M1', 'expands (y + %d)^3 = y^3 + %dy^2 + %dy + %d' % (d, 3 * d, 3 * d * d, d ** 3)], ['A1*', 'the y^3 terms cancel to give %s = 0' % (q0 if g == 1 else q0 + ' = 0, so ' + q1)]]),
                 ('Hence find the coordinates of P and Q.', [['M1', 'y = %d or y = %d' % (pts[0][1], pts[1][1])], ['A1', '(%d, %d) and (%d, %d)' % (pts[0] + pts[1])]]),
                 ('Find the exact length of PQ.', [['M1', '√((%d - (%d))^2 + (%d - (%d))^2)' % (pts[0][0], pts[1][0], pts[0][1], pts[1][1])], ['A1', sd(sqrt((pts[0][0] - pts[1][0]) ** 2 + (pts[0][1] - pts[1][1]) ** 2))]])]
        out.append(s3(q, parts, 'It looks like a cubic but the y^3 terms cancel, which leaves a quadratic and only two points.'))
    return out

# ================================================================ 1.2.4 Inequalities
ip = F.kind('1.2.4 Inequalities', 'Quadratic inequalities', 'fd_ineq_positive_all', 1780, 'Spec 2.5 with 2.3 (a quadratic that is always positive; layout of 2024 P1 Q15)')
@F.fam
def f_ip():
    out = []
    # k x^2 + 2m x + (k + c) > 0 for all x : k>0, 4m^2 - 4k(k+c) < 0 -> k^2 + ck - m^2 > 0 factor (k - r)(k + s)
    for r, s, m in [(1, 4, 2), (2, 8, 4), (1, 9, 3), (3, 12, 6), (4, 9, 6)]:
        assert r * s == m * m; c = s - r
        f = lambda k, v: k * v * v + 2 * m * v + k + c
        for k, ok in [(r + .05, 1), (r - .05, 0), (r + 3, 1)]: assert all(f(k, i / 50) > 0 for i in range(-1500, 1500)) == bool(ok)
        eq = 'kx^2 + %dx + (k + %d)' % (2 * m, c)
        q = 'f(x) = %s   x ∈ ℝ\nwhere k is a non-zero constant.\nGiven that f(x) > 0 for all values of x' % eq
        parts = [('explain why k > 0', [['B1', 'if k < 0 the graph is an upside-down parabola, so f(x) is negative for large values of x']]),
                 ('Show that\nk^2 + %dk - %d > 0' % (c, m * m), [['M1', 'the graph never meets the x-axis, so %d^2 - 4k(k + %d) < 0' % (2 * m, c)], ['A1*', 'divides by -4 and reverses the inequality to reach k^2 + %dk - %d > 0' % (c, m * m)]]),
                 ('Hence find the set of possible values of k.', [['M1', '(k - %d)(k + %d) > 0 with critical values %d and -%d' % (r, s, r, s)], ['A1', 'k < -%d or k > %d' % (s, r)], ['A1', 'k > %d only, because k > 0' % r]])]
        out.append(ip(q, parts, 'Two conditions have to hold together: the parabola is the right way up, and it never touches the x-axis. The first one throws away half of the answer to the second.'))
    return out

ic = F.kind('1.2.4 Inequalities', 'Combined inequalities', 'fd_ineq_pen', 1730, 'Spec 2.5 (linear and quadratic inequalities from a context; layout of 2024 P1 Q5(b))')
@F.fam
def f_ic():
    out = []
    for d, P, lo_r, w in [(5, 58, 9, 'garden'), (4, 60, 8, 'car park'), (7, 74, 10, 'playground'), (3, 50, 7, 'stage'), (6, 68, 8, 'field')]:
        # length x + d, width x ; perimeter < P ; area > lo_r(lo_r + d)
        A = lo_r * (lo_r + d); hi = R_(P - 2 * d, 4); assert hi > lo_r
        # with a path 1 m wide all round: outer area < ...
        out.append(ic('A rectangular %s has width x metres.\nThe length of the %s is %d metres more than its width.' % (w, w, d),
            [('Given that the perimeter of the %s is less than %d m, show that x < %s' % (w, P, fr(hi)), [['M1', '2x + 2(x + %d) < %d' % (d, P)], ['A1*', '4x < %d, so x < %s' % (P - 2 * d, fr(hi))]]),
             ('Given also that the area of the %s is greater than %d m^2, find the set of possible values of x.' % (w, A), [['M1', 'x(x + %d) > %d, so x^2 + %dx - %d > 0' % (d, A, d, A)], ['M1', '(x - %d)(x + %d) > 0 and chooses the outside region' % (lo_r, lo_r + d)], ['A1', 'x > %d, as x is a length and cannot be negative' % lo_r], ['A1', '%d < x < %s' % (lo_r, fr(hi))]]),
             ('Hence find the range of possible values of the length of a diagonal of the %s, giving each end to 3 significant figures.' % w, [['M1', '√(x^2 + (x + %d)^2) increases with x, so uses x = %d and x = %s' % (d, lo_r, fr(hi))], ['A1', 'between %s m and %s m' % (sf(rt(lo_r ** 2 + (lo_r + d) ** 2)), sf(rt(float(hi) ** 2 + (float(hi) + d) ** 2)))]])],
            'Set up each condition separately, solve it, then take the overlap. The quadratic also gives negative values of x, which the context rules out.'))
    return out

# ================================================================ 1.2.8 Transformations
te = F.kind('1.2.8 Transformations', 'Transformations of graphs', 'fd_trans_two_ways', 1740, 'Spec 2.8 with 6.3 (a stretch that is also a translation; layout of 2019 P1 Q5(c))')
@F.fam
def f_te():
    out = []
    for f0, f1, ln_s, tr, why1, why2, extra in [
        ('e^x', '5e^x', 'a stretch in the y direction with scale factor 5', 'a translation by ln 5 units in the negative x direction', '5e^x is 5 × e^x', '5e^x = e^(ln 5) × e^x = e^(x + ln 5)', ('e^(x - 2)', 'a stretch in the y direction with scale factor e^(-2)', 'e^(x - 2) = e^(-2) × e^x')),
        ('ln x', 'ln 4x', 'a stretch in the x direction with scale factor 1/4', 'a translation by ln 4 units in the positive y direction', '4x replaces x', 'ln 4x = ln x + ln 4', ('ln x - 2', 'a stretch in the x direction with scale factor e^2', 'ln x - 2 = ln(x/(e^2))')),
        ('2^x', '8(2^x)', 'a stretch in the y direction with scale factor 8', 'a translation by 3 units in the negative x direction', '8(2^x) is 8 × 2^x', '8(2^x) = 2^3 × 2^x = 2^(x + 3)', ('2^(x - 1)', 'a stretch in the y direction with scale factor 1/2', '2^(x - 1) = (1/2)(2^x)')),
        ('x^2', '9x^2', 'a stretch in the y direction with scale factor 9', 'a stretch in the x direction with scale factor 1/3', '9x^2 is 9 × x^2', '9x^2 = (3x)^2', ('x^2/16', 'a stretch in the x direction with scale factor 4', 'x^2/16 = (x/4)^2')),
        ('log_3 (x)', 'log_3 (9x)', 'a stretch in the x direction with scale factor 1/9', 'a translation by 2 units in the positive y direction', '9x replaces x', 'log_3 (9x) = log_3 (x) + log_3 (9) = log_3 (x) + 2', ('log_3 (x) - 1', 'a stretch in the x direction with scale factor 3', 'log_3 (x) - 1 = log_3 (x/3)'))]:
        kind2 = tr.split()[1]
        q = 'The curve C_1 has equation y = %s\nThe curve C_2 has equation y = %s' % (f0, f1); st = 'y direction' if 'y direction' in ln_s else 'x direction'
        parts = [('Describe fully a single stretch in the %s that maps C_1 onto C_2' % st, [['B1', '%s, because %s' % (ln_s, why1)]]),
                 ('Show that C_2 can also be obtained from C_1 by a single %s, and describe this transformation fully.' % ('translation' if kind2 == 'translation' else 'stretch in the x direction'), [['M1', why2], ['A1', tr]]),
                 ('The curve C_3 has equation y = %s\nDescribe fully a single stretch that maps C_1 onto C_3' % extra[0], [['M1', extra[2]], ['A1', extra[1]]])]
        out.append(te(q, parts, 'Rewrite the equation with an index law or a log law before you describe anything. A change outside the function acts on y, and a change next to x acts on x and works the opposite way round.'))
    return out

tr = F.kind('1.2.8 Transformations', 'Combined transformations', 'fd_trans_range_roots', 1770, 'Spec 2.8 with 2.7 (combined transformations, range and number of roots; layout of 2025 P1 Q7)')
@F.fam
def f_tr():
    out = []
    for px, py, as_, a, b, c in [(4, 9, 1, 12, 2, 2), (6, 7, 2, 10, 3, 3), (-3, 8, 0, 5, 1, 3), (10, 6, -2, 4, 2, 5), (8, 5, 1, 20, 4, 2)]:
        # f: single max at (px,py), y -> as_ ; g(x) = a - b f(cx) : min at (px/c, a - b py), asymptote a - b as_
        X = R_(px, c); lo, hi = a - b * py, a - b * as_; fc = 'f(%dx)' % c; g_ = '%d - %s%s' % (a, '' if b == 1 else b, fc)
        # sample: f = as_ + (py - as_)/(1 + (x-px)^2)
        f = lambda v: as_ + (py - as_) / (1 + (v - px) ** 2); g = lambda v: a - b * f(c * v); near(g(float(X)), lo); assert all(lo - 1e-9 <= g(i / 20) < hi for i in range(-999, 999))
        q = 'The curve with equation y = f(x), x ∈ ℝ, has\n• exactly one turning point, a maximum at (%d, %d)\n• one asymptote, with equation y = %d, which it approaches for large positive and large negative values of x\nThe function g is defined by\ng(x) = %s   x ∈ ℝ' % (px, py, as_, g_)
        parts = [('Find the coordinates of the turning point of the curve with equation y = g(x) and state its nature.', [['M1', 'x coordinate %d ÷ %d, or y coordinate %d - %s%d' % (px, c, a, '' if b == 1 else '%d × ' % b, py)], ['A1', '(%s, %d)' % (fr(X), lo)], ['B1', 'a minimum, because the graph has been reflected']]),
                 ('State the range of g.', [['M1', 'the asymptote becomes y = %d - %s%s = %d' % (a, '' if b == 1 else '%d × ' % b, br(as_) if as_ < 0 else as_, hi)], ['A1', '%d ≤ g(x) < %d' % (lo, hi)]]),
                 ('Find the set of values of the constant k for which the equation g(x) = k has two distinct roots.', [['B1ft', '%d < k < %d' % (lo, hi)]])]
        out.append(tr(q, parts, 'Take the point and the asymptote through each step in turn. The %d inside the bracket only changes x, by dividing. The minus sign turns the maximum into a minimum.' % c))
    return out

tf = F.kind('1.2.8 Transformations', 'Combined transformations', 'fd_trans_order', 1720, 'Spec 2.8 (the order of two transformations; layout of 2022 P1 Q1)')
@F.fam
def f_tf():
    out = []
    for b, k, t in [(4, 3, 2), (6, 2, 5), (-2, 4, 3), (8, 5, 1), (-6, 2, -4)]:
        # f = x^2 + b x ; translate up t, then stretch y by k: k f + k t ; other order k f + t
        one = expand(k * (x ** 2 + b * x + t)); two = expand(k * (x ** 2 + b * x) + t); T = lambda e: poly_txt([(e.coeff(x, 2), 'x^2'), (e.coeff(x, 1), 'x'), (e.coeff(x, 0), '')])
        m1 = one.subs(x, R_(-b, 2)); up = '%d units in the %s y direction' % (abs(t), 'positive' if t > 0 else 'negative'); up = up.replace('1 units', '1 unit') if abs(t) == 1 else up
        q = 'The curve C has equation y = %s\nC is translated by %s, and then stretched in the y direction by scale factor %d.\nThe new curve is C_1' % (poly_txt([(1, 'x^2'), (b, 'x')]), up, k)
        parts = [('Find an equation for C_1, giving your answer in the form y = ax^2 + bx + c.', [['M1', 'translation: y = %s, then multiplies the whole of the right-hand side by %d' % (poly_txt([(1, 'x^2'), (b, 'x'), (t, '')]), k)], ['A1', 'y = %s' % T(one)]]),
                 ('The same two transformations are applied to C in the opposite order to give the curve C_2\nDescribe fully the single transformation that maps C_2 onto C_1', [['M1', 'C_2 is y = %s' % T(two)], ['A1', 'a translation by %d units in the %s y direction' % (abs(k * t - t), 'positive' if t > 0 else 'negative')]]),
                 ('Find the coordinates of the turning point of C_1', [['M1', 'the turning point of C is at x = %s, and neither transformation changes x' % fr(R_(-b, 2))], ['A1', '(%s, %s)' % (fr(R_(-b, 2)), fr(m1))]])]
        out.append(tf(q, parts, 'When the translation comes first, the stretch multiplies it too. When the stretch comes first, the translation is added on unchanged. That is the whole difference between the two curves.'))
    return out

# ================================================================ 1.2.9 Partial fractions
pd = F.kind('1.2.9 Partial fractions', 'Linear factors', 'fd_pf_decreasing', 1770, 'Spec 2.10 with 7.3 (partial fractions, then prove a function is decreasing; layout of 2025 P2 Q7)')
@F.fam
def f_pd():
    out = []
    for a, p, b, q_ in [(3, 1, 2, 2), (1, 2, 4, 3), (5, 3, 1, 1), (2, 4, 3, 1), (4, 1, 3, 5)]:
        # f = c + a/(x + p)... improper: 2 + A/(x-p) + B/(x-q) for x > max
        n = 2; num = expand(n * (x - p) * (x - q_) + a * (x - q_) + b * (x - p)); den = expand((x - p) * (x - q_)); M = max(p, q_)
        nt = poly_txt([(num.coeff(x, 2), 'x^2'), (num.coeff(x, 1), 'x'), (num.coeff(x, 0), '')]); f = lambda v: float(num.subs(x, v) / den.subs(x, v))
        lo, hi = sorted([p, q_]); dt = '(x - %d)(x - %d)' % (p, q_); near(f(7.5), n + a / (7.5 - p) + b / (7.5 - q_))
        q = 'f(x) = (%s)/(%s)   x > %d' % (nt, dt, M)
        parts = [('Given that\nf(x) ≡ A + B/(x - %d) + C/(x - %d)\nfind the values of the constants A, B and C.' % (p, q_), [['B1', 'A = %d' % n], ['M1', '%s ≡ A%s + B(x - %d) + C(x - %d) and uses x = %d or x = %d' % (nt, dt, q_, p, p, q_)], ['A1', 'B = %d' % a], ['A1', 'C = %d' % b]]),
                 ('Hence, or otherwise, prove that f is a decreasing function.', [['M1', "f'(x) = -%s(x - %d)^(-2) - %s(x - %d)^(-2)" % ('' if a == 1 else a, p, '' if b == 1 else b, q_)], ['A1', "both squares are positive for x > %d, so f'(x) < 0 for all x in the domain and f is decreasing" % M]]),
                 ('State the range of f.', [['B1', 'f(x) > %d' % n]])]
        out.append(pd(q, parts, 'The top and bottom have the same degree, so there is a constant as well. Differentiating the original fraction is possible but slow. In partial fractions the sign of f\'(x) can be seen straight away.'))
    return out

pi_ = F.kind('1.2.9 Partial fractions', 'Repeated factors', 'fd_pf_repeated_integral', 1790, 'Spec 2.10 with 8.6 (repeated factor, then an exact integral; layout of 2023 P2 Q10)')
@F.fam
def f_pi():
    out = []
    for A, B, C, a, b, hi in [(1, 2, 3, 1, 2, 2), (3, -1, 4, 1, 3, 3), (2, 1, 6, 2, 1, 2), (4, -2, 5, 1, 4, 4), (1, 3, 2, 3, 1, 1)]:
        # A/(x + a) + B/(x + b) + C/(x + b)^2 from 0 to hi
        num = expand(A * (x + b) ** 2 + B * (x + a) * (x + b) + C * (x + a)); T = poly_txt([(num.coeff(x, 2), 'x^2'), (num.coeff(x, 1), 'x'), (num.coeff(x, 0), '')])
        arg = R_(hi + a, a) ** A * R_(hi + b, b) ** B; c0 = C * (R_(1, b) - R_(1, hi + b)); near(quad(lambda v: float(num.subs(x, v)) / ((v + a) * (v + b) ** 2), 0, hi, 200), float(c0) + log(arg), 1e-6)
        ln = 'ln %s' % fr(arg) if arg.q == 1 else 'ln(%s)' % fr(arg)
        sg = lambda c, s: ('+ ' if c > 0 else '- ') + ('' if abs(c) == 1 else '%d ' % abs(c)) + s
        q = NC + 'f(x) = (%s)/((x + %d)(x + %d)^2)   x ≥ 0' % (T, a, b)
        parts = [('Given that\nf(x) ≡ A/(x + %d) + B/(x + %d) + C/((x + %d)^2)\nfind the values of the constants A, B and C.' % (a, b, b), [['M1', '%s ≡ A(x + %d)^2 + B(x + %d)(x + %d) + C(x + %d)' % (T, b, a, b, a)], ['M1', 'uses x = -%d and x = -%d' % (a, b)], ['A1', 'A = %d and C = %d' % (A, C)], ['A1', 'B = %d' % B]]),
                 ('Hence show that\n∫_(0)^(%d) f(x) dx = p + ln q\nwhere p and q are rational numbers to be found.' % hi, [['M1', '%sln(x + %d) %s' % ('' if A == 1 else '%d ' % A, a, sg(B, 'ln(x + %d)' % b))], ['A1', 'integrates the last term to -%d/(x + %d)' % (C, b)], ['dM1', 'uses the limits 0 and %d and the laws of logs' % hi], ['A1', '%s + %s' % (fr(c0), ln)]])]
        out.append(pi_(q, parts, 'Only the first two fractions integrate to logarithms. The squared one is a power, (x + %d)^(-2), and it gives the rational number.' % b))
    return out

# ================================================================ 1.4.0 Binomial expansion
b0 = F.kind('1.4.0 Binomial expansion', 'Finding unknowns', 'fd_bin_missing_term', 1760, 'Spec 4.1 (a product with a binomial expansion; layout of 2019 P1 Q2)')
@F.fam
def f_b0():
    out = []
    for a, k, n in [(2, 1, 8), (3, 2, 7), (1, R_(1, 2), 10), (2, 3, 5), (4, R_(1, 4), 8)]:
        # (a + p x)(1 + kx)^n: coefficient of x^2 zero -> a C2 k^2 + p n k = 0
        c = [comb(n, r) * S(k) ** r for r in range(5)]; p = -a * c[2] / c[1]; c3 = a * c[3] + p * c[2]; kt = co1(S(k), 'x')
        kt = kt if S(k).q == 1 else '(%s)x' % fr(k)
        c1 = a * c[1] + p
        q = 'In the binomial expansion, in ascending powers of x, of\n(%d + px)(1 + %s)^%d\nwhere p is a constant, the coefficient of x^2 is zero.' % (a, kt, n)
        parts = [('Find the first four terms, in ascending powers of x, of the binomial expansion of (1 + %s)^%d, giving each coefficient in its simplest form.' % (kt, n), [['M1', '1 + %d(%s) + (%d × %d)/2 × (%s)^2 + ...' % (n, kt, n, n - 1, kt)], ['A1', '1 + %sx + %sx^2' % (pfr(c[1]) if c[1] != 1 else '', pfr(c[2]))], ['A1', '+ %sx^3' % pfr(c[3])]]),
                 ('Find the value of p.', [['M1', 'coefficient of x^2: %d × %s + p × %s = 0' % (a, fr(c[2]), fr(c[1]))], ['A1', 'p = %s' % fr(p)]]),
                 ('Hence find the coefficient of x^3 in the expansion of (%d + px)(1 + %s)^%d' % (a, kt, n), [['M1', '%d × %s + p × %s' % (a, fr(c[3]), fr(c[2]))], ['A1', fr(c3)]])]
        chk = expand((a + p * x) * (1 + S(k) * x) ** n); assert chk.coeff(x, 2) == 0 and chk.coeff(x, 3) == c3
        out.append(b0(q, parts, 'Two products make each power: the number times the x^2 term, and px times the x term. Write both down before you set the total equal to zero.'))
    return out

b1 = F.kind('1.4.0 Binomial expansion', 'Finding unknowns', 'fd_bin_ratio_terms', 1790, 'Spec 4.1 (nCr in algebra, consecutive coefficients; layout of 2019 P1 Q2)')
@F.fam
def f_b1():
    out = []
    # (1 + kx)^n: coefficient x^3 = m × coefficient x^2 : (n-2)k/3 = m ; and coefficient of x^2 = given
    for n, k, in [(8, 2), (11, 2), (14, R_(1, 2)), (7, 3), (12, R_(1, 5))]:
        c = [comb(n, r) * S(k) ** r for r in range(5)]; m = c[3] / c[2]; assert m == (n - 2) * S(k) / 3
        nk = n * S(k); # given: coefficient of x is nk
        q = 'In the binomial expansion of (1 + kx)^n, where k is a non-zero constant and n is an integer greater than 3,\n• the coefficient of x is %s\n• the coefficient of x^3 is %s times the coefficient of x^2' % (fr(nk), fr(m))
        parts = [('Show that k(n - 2) = %s' % fr(3 * m), [['M1', 'coefficients (n(n - 1))/2 × k^2 and (n(n - 1)(n - 2))/6 × k^3'], ['M1', 'divides one by the other, which is allowed because n(n - 1)k^2 ≠ 0'], ['A1*', '(k(n - 2))/3 = %s, so k(n - 2) = %s' % (fr(m), fr(3 * m))]]),
                 ('Find the value of k and the value of n.', [['M1', 'uses nk = %s to get %s - 2k = %s' % (fr(nk), fr(nk), fr(3 * m))], ['A1', 'k = %s' % fr(S(k))], ['A1', 'n = %d' % n]]),
                 ('Find the coefficient of x^4.', [['M1', '(%d × %d × %d × %d)/24 × (%s)^4' % (n, n - 1, n - 2, n - 3, fr(S(k)))], ['A1', fr(c[4])]])]
        out.append(b1(q, parts, 'Dividing two coefficients that are next to each other cancels nearly everything. Do that before you try to use the other fact.'))
    return out

# ================================================================ 1.4.1 Sequences
si = F.kind('1.4.1 Sequences', 'Increasing, decreasing and periodic', 'fd_seq_prove_increasing', 1750, 'Spec 4.2 (increasing sequences with a proof; layout of 2020 Nov P1 Q13)')
@F.fam
def f_si():
    out = []
    for a, b, c, L in [(3, 1, 2, 2.9), (5, 2, 1, 4.9), (4, 3, 1, 3.99), (2, 5, 4, 1.95), (7, 1, 3, 6.9)]:
        # u_n = (a n + b)/(n + c): u_{n+1}-u_n = (ac - b)/((n+c)(n+c+1))
        D = a * c - b; inc = D > 0; u = lambda n: R_(a * n + b, n + c); assert all((u(n + 1) > u(n)) == inc for n in range(1, 40))
        if not inc: continue
        n0 = 1
        while u(n0) <= nsimplify(L): n0 += 1
        ex = R_(D) / (a - nsimplify(L)) - c
        q = 'A sequence is defined by\nu_n = (%dn + %d)/(n + %d)   n ∈ ℕ' % (a, b, c)
        parts = [('Show that u_n = %d - %d/(n + %d)' % (a, D, c), [['M1', '%dn + %d = %d(n + %d) - %d' % (a, b, a, c, D)], ['A1*', 'divides by n + %d with no errors seen' % c]]),
                 ('Hence prove that the sequence is increasing.', [['M1', 'u_(n + 1) - u_n = %d/(n + %d) - %d/(n + %d)' % (D, c, D, c + 1)], ['A1', '= %d/((n + %d)(n + %d))' % (D, c, c + 1)], ['A1', 'this is positive for all n ∈ ℕ, so u_(n + 1) > u_n and the sequence is increasing']]),
                 ('Find the least value of n for which u_n > %g' % L, [['M1', '%d/(n + %d) < %s, so n + %d > %s' % (D, c, fr(a - nsimplify(L)), c, fr(R_(D) / (a - nsimplify(L))))], ['A1', 'n = %d' % n0]])]
        out.append(si(q, parts, 'A few terms going up is not a proof. Show that the next term minus this term is positive for every n. Once n is only in one place, the subtraction is short.'))
    return out

s2 = F.kind('1.4.1 Sequences', 'Recurrence relations', 'fd_seq_order2', 1770, '2020 Nov P1 Q13')
@F.fam
def f_s2():
    out = []
    for k, u1, N in [(5, 3, 50), (7, 5, 41), (11, 4, 60), (2, 4, 75), (9, 6, 81)]:
        # u_{n+1} = (u_n + k)/(u_n - 1) has order 2
        g = lambda u: (u + k) / (u - 1); a, b = S(u1), R_(u1 + k, u1 - 1); assert g(b) == a and a != b
        tot = (N // 2) * (a + b) + (a if N % 2 else 0)
        q = 'A sequence is defined by\nu_1 = p\nu_(n + 1) = (u_n + %d)/(u_n - 1)   n ∈ ℕ\nwhere p is a constant and no term of the sequence is equal to 1' % k
        fx = 1 + rt(1 + k)
        parts = [('Show that u_3 = p for all possible values of p.', [['M1', 'u_2 = (p + %d)/(p - 1), then u_3 = ((p + %d)/(p - 1) + %d)/((p + %d)/(p - 1) - 1)' % (k, k, k, k)], ['M1', 'multiplies top and bottom by p - 1: (p + %d + %d(p - 1))/(p + %d - (p - 1))' % (k, k, k)], ['A1*', '(%dp)/%d = p' % (k + 1, k + 1)]]),
                 ('Given that p = %d, find the value of\nΣ_(r = 1)^(%d) u_r' % (u1, N), [['M1', 'the sequence has order 2, with terms %d and %s' % (u1, fr(b))], ['M1', '%d × (%d + %s)%s' % (N // 2, u1, fr(b), ' + %d' % u1 if N % 2 else '')], ['A1', fr(tot)]]),
                 ('Find the exact values of p for which every term of the sequence is the same.', [['M1', 'p = (p + %d)/(p - 1), so p^2 - 2p - %d = 0' % (k, k)], ['A1', 'p = 1 ± %s' % sd(sqrt(1 + k))]])]
        out.append(s2(q, parts, 'Showing u_3 = u_1 is enough to prove that the sequence repeats, because each term depends only on the one before it. After that a long sum is only counting pairs.'))
    return out

# ================================================================ 1.6.3 Laws of logs
lc = F.kind('1.6.3 Laws of logs', 'Solving with laws of logs', 'fd_log_in_terms_of_a', 1780, 'Spec 6.4 (laws of logs with an unknown base or constant; layout of 2021 Nov P1 Q3)')
@F.fam
def f_lc():
    out = []
    # 2 log_a x - log_a (x - c) = k-term : x^2 = a^2... use  2 log_2 (x) - log_2(x - k) = 2+...: x^2 = m (x - k) ; discriminant m^2 - 4 m k ; distinct real if k < m/4
    for bs, e_, ks in [(2, 4, 3), (3, 2, 2), (2, 5, 6), (5, 2, 4), (2, 6, 12)]:
        m = bs ** e_; D = m * m - 4 * m * ks; s = math.isqrt(D); assert s * s == D, (m, ks, D); x1, x2 = R_(m - s, 2), R_(m + s, 2); assert x1 > ks
        kc = R_(m, 4)
        q = NC + 'The equation\n2 log_%d (x) - log_%d (x - k) = %d\nwhere k is a positive constant, has two distinct real roots.' % (bs, bs, e_)
        parts = [('Show that x^2 - %dx + %dk = 0' % (m, m), [['M1', 'uses the power law and the subtraction law: log_%d ((x^2)/(x - k)) = %d' % (bs, e_)], ['M1', '(x^2)/(x - k) = %d^%d' % (bs, e_)], ['A1*', 'x^2 = %d(x - k), rearranged with no errors seen' % m]]),
                 ('Find the range of possible values of k.', [['M1', '%d^2 - 4 × %dk > 0' % (m, m)], ['A1', '0 < k < %s' % fr(kc)]]),
                 ('Given that k = %d, solve the equation, showing that both of your values are valid.' % ks, [['M1', 'x^2 - %dx + %d = 0' % (m, m * ks)], ['A1', 'x = %s and x = %s' % (fr(x1), fr(x2))], ['B1', 'both are greater than %d, so x and x - %d are positive and both logs exist' % (ks, ks)]])]
        out.append(lc(q, parts, 'Turn the coefficient 2 into a power first, then combine into one logarithm. At the end check every logarithm in the original equation, not only the first.'))
    return out

lb = F.kind('1.6.3 Laws of logs', 'Change of base', 'fd_log_two_bases', 1760, 'Spec 6.4 (logs to related bases, from the definition; layout of 2023 P1 Q7)')
@F.fam
def f_lb():
    out = []
    # log_b x = p, log_{b^2} : (a) show log_{b^2} x = 1/2 log_b x (b) solve log_b(x + c) = log_{b^2}(d x + e): (x + c)^2 = d x + e
    for b, c, r1, r2, d in [(2, 1, 3, -4, 4), (3, 3, 2, -7, 9), (5, 2, 4, -3, 8), (4, 1, 6, -2, 9), (3, 5, 1, -6, 10)]:
        # want (x + c)^2 - (d x + e) = (x - r1)(x - r2): 2c - d = -(r1 + r2)
        d = 2 * c + r1 + r2; e_ = c * c - r1 * r2; assert d > 0 and r2 + c < 0 and r1 + c > 0; near(log(r1 + c, b), log(d * r1 + e_, b * b))
        dx = poly_txt([(d, 'x'), (e_, '')])
        q = NC
        parts = [('Given that y = log_%d (x), where x > 0, show that log_%d (x) = y/2' % (b, b * b), [['M1', 'x = %d^y = (%d)^(y/2), because %d = %d^2' % (b, b * b, b * b, b)], ['A1*', 'so log_%d (x) = y/2 from the definition of a logarithm' % (b * b)]]),
                 ('Hence solve the equation\nlog_%d (x + %d) = log_%d (%s)' % (b, c, b * b, dx), [['M1', 'log_%d (x + %d) = (1/2) log_%d (%s)' % (b, c, b, dx)], ['M1', '(x + %d)^2 = %s' % (c, dx)], ['A1', 'x^2%s%s = 0, so x = %d or x = %d' % (pm(-(r1 + r2), 'x') if r1 + r2 else '', pm(r1 * r2), r1, r2)], ['A1', 'x = %d only, because x = %d makes x + %d negative' % (r1, r2, c)]])]
        out.append(lb(q.rstrip('\n'), parts, 'Logs to different bases cannot be combined, so part (a) changes the base for you. Squaring can bring in a false root, which is why the check at the end earns a mark.'))
    return out

# ================================================================ 1.9.3 Trapezium rule
tp = F.kind('1.9.3 Trapezium rule', 'Exact value and error', 'fd_trap_formula', 1790, 'Spec 9.3 (the trapezium rule with n strips and a geometric series; layout of 2019 P2 Q2)')
@F.fam
def f_tp():
    out = []
    for b, hi, n in [(2, 4, 8), (3, 2, 4), (2, 3, 6), (4, 2, 4), (5, 2, 8)]:
        h = R_(hi, n); f = lambda v: b ** v; ys = [f(float(h) * i) for i in range(n + 1)]; T = float(h) / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1])); ex = (b ** hi - 1) / log(b); pc = (T - ex) / ex * 100
        T4 = float('%.4g' % T)
        q = 'The region R is bounded by the curve with equation y = %d^x, the x-axis, the y-axis and the line with equation x = %d' % (b, hi)
        parts = [('Use the trapezium rule with %d strips of equal width to find an estimate for the area of R, giving your answer to 4 significant figures.' % n, [['B1', 'strip width h = %s' % fr(h)], ['M1', '(1/2) × %s × [1 + %d + 2(%s + ... + %s)]' % (fr(h), b ** hi, wk(ys[1], 4), wk(ys[-2], 4))], ['A1', sf(T, 4)]]),
                 ('Use integration to find the exact area of R.', [['M1', '∫ %d^x dx = (%d^x)/(ln %d)' % (b, b, b)], ['A1', '%d/(ln %d)' % (b ** hi - 1, b)]]),
                 ('Find the percentage error in the estimate, giving your answer to 2 significant figures.', [['M1', '(%s - %s)/%s × 100' % (wk(T, 4), wk(ex, 5), wk(ex, 5))], ['A1', '%s%%' % sf(pc, 2)]]),
                 ('With reference to the shape of the curve, explain why the estimate is greater than the exact area.', [['B1', 'the curve is convex, so the top of each trapezium lies above the curve']])]
        assert '%.2g' % ((T4 - ex) / ex * 100) == '%.2g' % pc, (b, hi, n, pc)
        out.append(tp(q, parts, 'Percentage error is measured against the exact value. For the last part say "convex" (or that it bends upwards) and say where the chords are. "It is an overestimate" on its own only repeats the question.'))
    return out

td = F.kind('1.9.3 Trapezium rule', 'In context', 'fd_trap_deduce', 1760, '2022 P2 Q5')
@F.fam
def f_td():
    out = []
    for ft, f, a, bb, n, p1, p2 in [('√(1 + x^3)', lambda v: rt(1 + v ** 3), 0, 2, 4, (3, 1), None), ('ln(x + 2)', lambda v: log(v + 2), 1, 5, 4, (5, 2), None), ('e^(√x)', lambda v: exp(rt(v)), 1, 3, 4, (2, 4), None), ('√(9 + x^2)', lambda v: rt(9 + v * v), 0, 6, 4, (4, 1), None), ('ln(1 + x^2)', lambda v: log(1 + v * v), 1, 4, 6, (6, 3), None)]:
        h = (bb - a) / n; xs = [a + h * i for i in range(n + 1)]; ys = [float('%.3f' % f(v)) for v in xs]; T = h / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1])); T3 = float('%.3g' % T)
        m, c = p1; w = bb - a
        # (i) int (m f + c)  (ii) shift : int_{a-1}^{b-1} f(x+1)
        v1 = m * T + c * w; v1r = m * T3 + c * w; assert abs(v1 - v1r) < .06 * m
        sh = ft.replace('x^3', '(x + 1)^3').replace('x^2', '(x + 1)^2') if '^3' in ft or '^2' in ft else ft.replace('x + 2', 'x + 3').replace('√x', '√(x + 1)')
        tb = 'x | ' + ' | '.join('%g' % v for v in xs) + '\ny | ' + ' | '.join('%.3f' % v if abs(v - round(v)) > 1e-9 else '%d' % round(v) for v in ys)
        lim = lambda s_, e_: '∫_(%d)^(%d)' % (s_, e_)
        q = 'The table shows corresponding values of x and y for y = %s, with the values of y given to 3 decimal places where appropriate.\n%s' % (ft, tb)
        parts = [('Use the trapezium rule with all the values of y in the table to find an estimate for\n%s %s dx\ngiving your answer to 3 significant figures.' % (lim(a, bb), ft), [['B1', 'h = %g' % h], ['M1', '(1/2) × %g × [%g + %g + 2(%s)]' % (h, ys[0], ys[-1], ' + '.join('%g' % v for v in ys[1:-1]))], ['A1', sf(T)]]),
                 ('Using your answer to part (a) and making your method clear, estimate\n(i) %s (%s + %d) dx\n(ii) %s %s dx' % (lim(a, bb), '%d%s' % (m, ft) if ft[0] == '√' or ft[0] == 'e' else '%d %s' % (m, ft), c, lim(a - 1, bb - 1), sh), [['M1', '(i) %d × %s + %d × %d' % (m, wk(T, 3), c, w)], ['A1ft', '%s' % wk(v1r, 3)], ['B1ft', '(ii) %s, because the curve and both limits have moved 1 unit to the left, so the area is the same' % wk(T, 3)]])]
        out.append(td(q, parts, 'Do not start the rule again. A number multiplying y multiplies the area, a number added to y adds a rectangle, and a sideways shift of the curve and both limits changes nothing.'))
    return out
