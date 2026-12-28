"""Layouts from real Pure questions that no exam question in the bank had (28 Dec 2026). They come from the 2019 to 2023 papers, Edexcel's two
specimen papers for 9MA0 (Specimen P1 and P2, first held on that date) and one line of the specification (9.4, rectangles). The contexts
and numbers are new. Every answer is worked out or checked with sympy or by scanning for roots. See docs/mock-bank/real-layouts.md."""
import math
from sympy import Rational as R_, S, symbols, sqrt, integrate, expand, factor, log, exp, sin, cos, tan, pi, simplify, solve, diff, series, trigsimp, expand_trig
from fillkit import Fill, NC, quad, near, dp, sf, wk, fr, pfr, roots_of, same, sd, P
from t_fill9 import py, sg

F = Fill(); RATE = F.RATE; register = F.register
SEED_AT = 78  # keeps its numbers: t_sl2 took this place in the pack when both were added
x, t = symbols('x t', real=True)


def vec(c, neat=True):
    """[1, -4, 0] -> 'i - 4j'"""
    out = ''
    for v, u in zip(c, 'ijk'):
        if v == 0: continue
        a = '' if abs(v) == 1 else fr(abs(S(v)))
        out += (('-' if v < 0 else '') if not out else ' - ' if v < 0 else ' + ') + a + u
    return out
def dot(a, b): return sum(S(p) * q for p, q in zip(a, b))
def plus(a, b): return [p + q for p, q in zip(a, b)]
def minus(a, b): return [p - q for p, q in zip(a, b)]
def sq(c): return ' + '.join('(%s)^2' % fr(S(v)) if v < 0 else '%s^2' % fr(S(v)) for v in c if v != 0)
def lin(m, c):
    """m x + c with rational m and c, as '-(1/2)x - 3/4'"""
    m, c = S(m), S(c); a = abs(m)
    head = ('-' if m < 0 else '') + ('' if a == 1 else fr(a) if a.q == 1 else '(%s)' % fr(a)) + 'x'
    return head + ('' if c == 0 else (' - ' if c < 0 else ' + ') + fr(abs(c)))

# ================================================================ 1.2.0  2019 P2 Q1
ix = F.kind('1.2.0 Indices', 'Index equations', 'rl_index_function', 1580, '2019 P2 Q1')
@F.fam
def f_ix():
    out = []
    # base, (first power, letter power), right-hand side as text and as a power of the base
    D = [(3, 'x', '9^y', 2, 1, '1/(3√3)', R_(-3, 2)), (2, 'x', '8^y', 3, 1, '1/(4√2)', R_(-5, 2)), (3, 'x', '27^y', 3, 1, '√3/9', R_(-3, 2)),
         (5, 'x', '25^y', 2, 1, '1/(25√5)', R_(-5, 2)), (2, '3x', '4^y', 2, 3, '√2/8', R_(-5, 2)), (3, '2x', '27^y', 3, 2, '9√3', R_(5, 2)), (2, '5x', '16^y', 4, 5, '4√2', R_(5, 2))]
    val = {'1/(3√3)': 1 / (3 * sqrt(3)), '1/(4√2)': 1 / (4 * sqrt(2)), '√3/9': sqrt(3) / 9, '1/(25√5)': 1 / (25 * sqrt(5)), '√2/8': sqrt(2) / 8, '9√3': 9 * sqrt(3), '4√2': 4 * sqrt(2)}
    for b, px, second, m, k, rhs, p in D:
        assert simplify(val[rhs] - S(b) ** p) == 0
        g, c = R_(-k, m), p / m
        near(b ** (k * .7) * (b ** m) ** float(g * R_(7, 10) + c), float(val[rhs]))
        out.append(ix('Given that\n%d^(%s) × %s = %s\nexpress y as a function of x.' % (b, px, second, rhs) if len(px) > 1 else 'Given that\n%d^x × %s = %s\nexpress y as a function of x.' % (b, second, rhs),
                      [['M1', 'writes every term as a power of %d: %d^(%s) × %d^(%dy) = %d^(%s)' % (b, b, px, b, m, b, fr(p))],
                       ['M1', 'adds the powers and equates them: %s + %dy = %s' % (px, m, fr(p))],
                       ['A1', 'y = ' + lin(g, c)]],
                      'Turn both powers and the surd into powers of %d. The surd gives a half in the index. Once the bases match, the powers must be equal.' % b))
    return out

# ================================================================ 1.10.1  2023 P1 Q3
sm = F.kind('1.10.1 Magnitude and direction', 'Magnitude and unit vectors', 'rl_smallest_integer', 1600, '2023 P1 Q3')
@F.fam
def f_sm():
    out = []
    for A, B in [((4, -3, 1), (3, 2)), ((2, 6, -4), (5, 1)), ((3, 5, 4), (-1, 4)), ((-6, 2, 1), (2, 5)), ((7, -1, 2), (4, 3)), ((1, 8, 3), (6, 2)), ((5, 4, -4), (1, -6))]:
        n, m = sum(v * v for v in A), sum(v * v for v in B); gap = n - m
        a = next(i for i in range(1, 99) if i * i > gap); assert gap > 3 and (a - 1) ** 2 <= gap < a * a and not math.isqrt(n) ** 2 == n
        out.append(sm('Relative to a fixed origin O,\n• the point A has position vector %s\n• the point B has position vector %s + ak\nwhere a is a positive integer.' % (vec(A), vec(B)),
                      [('Show that |OA| = √%d' % n, [['B1*', '|OA| = √(%s) = √%d' % (sq(A), n)]]),
                       ('Find the smallest value of a for which |OB| > |OA|', [['M1', '%s + a^2 > %d, so a^2 > %d' % (sq(B), n, gap)], ['A1', 'a is a positive integer with %d^2 = %d and %d^2 = %d, so a = %d' % (a - 1, (a - 1) ** 2, a, a * a, a)]])],
                      'Compare the squares of the two lengths, so no roots are needed. Then check the whole numbers on each side of the boundary.'))
    return out

# ================================================================ 1.10.2  2021 Nov P1 Q6
tr = F.kind('1.10.2 Vector operations', 'Vector geometry', 'rl_vector_triangle_cos', 1640, '2021 Nov P1 Q6')
@F.fam
def f_tr():
    out = []
    # AB and BC chosen so that both lengths multiply to a whole number and cos ABC is a neat fraction
    for ab, bc in [((1, 2, 2), (2, -2, 1)), ((2, 3, 6), (-2, 1, -2)), ((4, -1, 8), (-1, 2, -2)), ((1, -2, 2), (-3, 2, 6)), ((-2, 1, 2), (4, 4, -7)), ((3, 1, -2), (-1, -2, 3)), ((2, -1, 1), (-1, 1, -2)), ((1, 4, -1), (1, -1, 4))]:
        ac = plus(ab, bc); la, lb, lc = dot(ab, ab), dot(bc, bc), dot(ac, ac)
        c = (la + lb - lc) / (2 * sqrt(la * lb))
        if not c.is_rational or c == 0: continue
        near(c, -dot(ab, bc) / sqrt(la * lb))
        root = lambda v: sd(sqrt(v))
        out.append(tr('In triangle ABC\n• vec(AB) = %s\n• vec(BC) = %s' % (vec(ab), vec(bc)),
                      [('Find vec(AC)', [['M1', 'vec(AC) = vec(AB) + vec(BC) = (%s) + (%s)' % (vec(ab), vec(bc))], ['A1', 'vec(AC) = %s' % vec(ac)]]),
                       ('Show that cos ABC = %s' % fr(c), [['M1', 'finds the lengths of all three sides: |AB| = %s, |BC| = %s, |AC| = %s' % (root(la), root(lb), root(lc))],
                                                          ['M1', 'uses the cosine rule: %d = %d + %d - 2 × %s × %s × cos ABC' % (lc, la, lb, root(la), root(lb))],
                                                          ['A1*', 'cos ABC = (%d + %d - %d)/%d = %s' % (la, lb, lc, 2 * sqrt(la * lb), fr(c))]])],
                      'Go from A to C by way of B. For the angle, find the three lengths first and put them in the cosine rule with AC opposite the angle at B.'))
    assert len(out) >= 6, len(out)
    return out

# ================================================================ 1.10.3  Specimen P1 Q4
pg = F.kind('1.10.3 Position vectors', 'Position vectors and distances', 'rl_parallelogram_extend', 1640, 'Specimen P1 Q4')
@F.fam
def f_pg():
    out = []
    for A, d, C, k in [((2, 3, -1), (2, -1, 3), (7, 5, 4), 3), ((1, -2, 4), (3, 1, -2), (2, 6, 5), 4), ((-3, 4, 2), (1, 5, 2), (4, 1, 7), 2), ((5, 1, -3), (-2, 3, 1), (4, 8, 2), 3), ((-1, 6, 3), (4, -3, 5), (6, 2, 1), 3), ((3, -5, 1), (-1, 2, 4), (6, 1, 3), 5)]:
        B = plus(A, d); D = minus(plus(A, C), B); X = [p + k * q for p, q in zip(A, d)]; n = dot(d, d); assert sqrt(n).is_rational is not True and 0 not in B
        L = sd(k * sqrt(n))
        out.append(pg('Relative to a fixed origin O,\n• the point A has position vector %s\n• the point B has position vector %s\n• the point C has position vector %s\nGiven that ABCD is a parallelogram,' % (vec(A), vec(B), vec(C)),
                      [('find the position vector of point D.', [['M1', 'vec(OD) = vec(OA) + vec(BC) = (%s) + (%s)' % (vec(A), vec(minus(C, B)))], ['A1', 'vec(OD) = %s' % vec(D)]]),
                       ('The vector vec(AX) has the same direction as vec(AB).\nGiven that |AX| = %s, find the position vector of X.' % L,
                        [['M1', 'vec(AB) = %s, so |AB| = √(%s) = %s' % (vec(d), sq(d), sd(sqrt(n)))],
                         ['M1', '%s ÷ %s = %d, so vec(OX) = vec(OA) + %d vec(AB) = (%s) + %d(%s)' % (L, sd(sqrt(n)), k, k, vec(A), k, vec(d))],
                         ['A1', 'vec(OX) = %s' % vec(X)]])],
                      'In the parallelogram ABCD, going from A to D is the same step as going from B to C. For X, find how many lots of AB make the length AX.'))
    return out

# ================================================================ 1.9.3  specification 9.4 and Specimen P1 Q1
rb = F.kind('1.9.3 Trapezium rule', 'Over and underestimates', 'rl_rectangle_bounds', 1660, 'Spec 9.4 (limits that an area must lie between)')
@F.fam
def f_rb():
    out = []
    # name, function, limits, strips, increasing, table decimals, a reason the function rises or falls
    D = [('√(x^2 + 3)', lambda v: math.sqrt(v * v + 3), 1, 3, 4, True), ('ln(x + 2)', lambda v: math.log(v + 2), 0, 4, 4, True), ('6/(1 + x^2)', lambda v: 6 / (1 + v * v), 0, 2, 4, False),
         ('e^(-x^2)', lambda v: math.exp(-v * v), 0, 1, 5, False), ('2^x', lambda v: 2 ** v, 0, 2, 4, True), ('√(9 - x^2)', lambda v: math.sqrt(9 - v * v), 0, 2, 4, False), ('√(5 - x)', lambda v: math.sqrt(5 - v), 0, 3, 6, False)]
    for name, f, a, b, n, up in D:
        h = R_(b - a, n); xs = [a + i * h for i in range(n + 1)]; ys = [float(dp(f(float(v)), 3)) for v in xs]
        L, U = sum(ys[:-1]) * float(h), sum(ys[1:]) * float(h)
        if not up: L, U = U, L
        I = quad(f, float(a), float(b)); assert L < I < U
        lo, hi = (ys[:-1], ys[1:]) if up else (ys[1:], ys[:-1])
        num = lambda v: '%.3f' % v
        mid = (L + U) / 2; H = dp(float(h), 2).rstrip('0').rstrip('.')
        out.append(rb('The curve C has equation y = %s\nThe finite region R is bounded by C, the x-axis, the %sline with equation x = %d\nThe table shows some corresponding values of x and y, with the values of y given to 3 decimal places.\nx | %s\ny | %s'
                      % (name, 'y-axis and the ' if a == 0 else 'line with equation x = %d and the ' % a, b, ' | '.join(dp(float(v), 2).rstrip('0').rstrip('.') for v in xs), ' | '.join(num(v) for v in ys)),
                      [('By using rectangles of width %s and all the values in the table, find two numbers that the area of R must lie between. Give each number to 2 decimal places.' % H,
                        [['M1', 'finds the total area of one set of rectangles, below or above the curve: for example %s × (%s)' % (H, ' + '.join(num(v) for v in lo))],
                         ['A1', 'rectangles below the curve give %s and rectangles above it give %s' % (wk(L, 4), wk(U, 4))],
                         ['A1', '%s < area of R < %s, with the lower number rounded down and the upper number rounded up' % ('%.2f' % (math.floor(L * 100) / 100), '%.2f' % (math.ceil(U * 100) / 100))]]),
                       ('Explain why one of your numbers in part (a) must be less than the area of R.',
                        [['B1', 'y is %s for %d ≤ x ≤ %d, so a rectangle whose height is the value of y at the %s of its strip lies completely below the curve' % ('increasing' if up else 'decreasing', a, b, 'left-hand end' if up else 'right-hand end')]]),
                       ('State how rectangles could be used to find two numbers that are closer together.', [['B1', 'use more rectangles, each with a smaller width']])],
                      'Each strip has a short rectangle that stays under the curve and a tall one that goes over it. Adding all the short ones and all the tall ones traps the area between two numbers.'))
    return out

td = F.kind('1.9.3 Trapezium rule', 'Over and underestimates', 'rl_trapezium_reuse', 1620, 'Specimen P1 Q1')
@F.fam
def f_td():
    out = []
    D = [('x^2/(1 + √x)', lambda v: v * v / (1 + math.sqrt(v)), 1, 3, 4, 3, 4), ('√x/(1 + x)', lambda v: math.sqrt(v) / (1 + v), 1, 2, 4, 6, 3), ('ln(1 + x^2)', lambda v: math.log(1 + v * v), 0, 2, 4, 4, 5),
         ('3/(2 + e^x)', lambda v: 3 / (2 + math.exp(v)), 0, 1, 4, 10, 2), ('√(1 + sin x)', lambda v: math.sqrt(1 + math.sin(v)), 0, 3, 6, 2, 7), ('x e^(-x)', lambda v: v * math.exp(-v), 1, 4, 6, 8, 3)]
    for name, f, a, b, n, k, c in D:
        h = R_(b - a, n); xs = [float(a + i * h) for i in range(n + 1)]; ys = [float(dp(f(v), 4)) for v in xs]
        T = float(h) / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1])); T3 = dp(T, 3); H = dp(float(h), 2).rstrip('0').rstrip('.')
        num = lambda v: ('%.4f' % v)
        up = lambda s: '∫_%d^%d %s dx' % (a, b, s)
        one = '%d%s' % (k, name) if name[0] in 'xl√' and '/' not in name else {'x^2/(1 + √x)': '%dx^2/(1 + √x)' % k, '√x/(1 + x)': '%d√x/(1 + x)' % k, '3/(2 + e^x)': '%d/(2 + e^x)' % (3 * k)}[name]
        kT, cT = dp(k * float(T3), 3), dp(c * (b - a) + float(T3), 3)
        out.append(td('The finite region R is bounded by the curve with equation y = %s, the x-axis, the line with equation x = %d and the line with equation x = %d\nThe table shows corresponding values of x and y for y = %s\nx | %s\ny | %s'
                      % (name, a, b, name, ' | '.join(dp(v, 2).rstrip('0').rstrip('.') if v % 1 else str(int(v)) for v in xs), ' | '.join(num(v) for v in ys)),
                      [('Use the trapezium rule, with all the values of y in the table, to find an estimate for the area of R, giving your answer to 3 decimal places.',
                        [['B1', 'strip width h = %s' % H], ['M1', '(%s/2) × [%s + %s + 2(%s)]' % (H, num(ys[0]), num(ys[-1]), ' + '.join(num(v) for v in ys[1:-1]))], ['A1', T3]]),
                       ('Explain how the trapezium rule can be used to give a better approximation for the area of R.', [['B1', 'use more strips (a smaller width for each trapezium)']]),
                       ('Giving your answer to 3 decimal places in each case, use your answer to part (a) to deduce an estimate for\n(i) %s\n(ii) %s' % (up('(' + one + ')'), up('(%d + %s)' % (c, name))),
                        [['B1ft', '(i) %d × %s = %s' % (k, T3, kT)], ['B1ft', '(ii) %d × %d + %s = %s' % (c, b - a, T3, cT)]])],
                      'The last part needs no new trapeziums. A number multiplying the function multiplies the area, and a number added to it adds a rectangle of that height across the whole interval.'))
    return out

# ================================================================ 1.5.1  Specimen P2 Q2
sa = F.kind('1.5.1 Small-angle approximations', 'Small-angle approximations', 'rl_small_angle_degrees', 1610, 'Specimen P2 Q2')
@F.fam
def f_sa():
    out = []
    D = [('Priya', 2, 3, 2, 4), ('Callum', 5, 2, 1, 6), ('Ewa', 1, 6, 2, 5), ('Marcus', 3, 2, 4, 4), ('Yasmin', 4, 6, 1, 3), ('Owen', 7, 4, 3, 5)]
    for who, p, q, r, d in D:       # p + q cos θ + r cos^2 θ
        c0, c2 = p + q + r, R_(q, 2) + r; ex = '%d + %d cos θ + %s cos^2 θ' % (p, q, '' if r == 1 else r); ex = ex.replace('  ', ' ')
        ap = '%d - %sθ^2' % (c0, '' if c2 == 1 else fr(c2) if c2.q == 1 else '(%s)' % fr(c2)); th = math.radians(d)
        tv, av, wrong = p + q * math.cos(th) + r * math.cos(th) ** 2, c0 - float(c2) * th * th, c0 - c2 * d * d
        nd = 3 if dp(tv, 3) == dp(av, 3) else 2; assert dp(tv, nd) == dp(av, nd), (who, tv, av)
        rr = '' if r == 1 else str(r)
        out.append(sa('%s is testing an approximation.' % who,
                      [('Given that θ is small, use the small angle approximation for cos θ to show that\n%s ≈ %s' % (ex, ap),
                        [['M1', 'replaces cos θ by 1 - θ^2/2 in one term: %d + %d(1 - θ^2/2) + %s(1 - θ^2/2)^2' % (p, q, rr)],
                         ['M1', 'expands and collects: %d + %d - %sθ^2 + %s(1 - θ^2 + θ^4/4)' % (p, q, '' if q == 2 else fr(R_(q, 2)) if q % 2 == 0 else '(%s)' % fr(R_(q, 2)), rr)],
                         ['A1*', 'ignores the term in θ^4, because θ is small, and reaches %s' % ap]]),
                       ('%s uses θ = %d° to test the approximation in part (a).\nThe working is shown here.\nUsing my calculator, %s = %s, to %d decimal places.\nUsing the approximation, %s\nTherefore the approximation is not true for θ = %d°\n(i) Identify the mistake made in the working.\n(ii) Show that %s can be used to give a good approximation for an angle of size %d°'
                        % (who, d, ex.replace('θ', '(%d°)' % d), dp(tv, nd), nd, '%s = %s' % (ap.replace('θ', '(%d)' % d), fr(wrong)), d, ap, d),
                        [['B1', '(i) the angle must be in radians, but %s used θ = %d, which is in degrees' % (who, d)], ['B1', '(ii) θ = %dπ/180, and %s = %s, which agrees with the calculator to %d decimal places' % (d, ap.replace('θ', '(%dπ/180)' % d), dp(av, nd), nd)]])],
                      'Small angle approximations only work in radians. Change the degrees to radians first, and the two answers agree.'))
    return out

# ================================================================ 1.7.0  Specimen P1 Q9
fp = F.kind('1.7.0 First principles, second derivative', 'First principles', 'rl_first_principles_point', 1650, 'Specimen P1 Q9')
@F.fam
def f_fp():
    out = []
    for a, b, c, X in [(1, 2, -4, 2), (3, 0, -7, 1), (2, 1, 0, -1), (1, -5, 3, 3), (4, 0, 9, -1), (2, -3, 1, 2)]:      # a x^3 + b x + c at x = X
        f = lambda v: a * v ** 3 + b * v + c
        eq = py(a, 0, b, c); g = 3 * a * X * X + b
        h = symbols('h'); ch = expand((f(X + h) - f(X)) / h); co = [ch.coeff(h, i) for i in range(3)]; assert co[0] == g
        cube = expand((X + h) ** 3); cc = [cube.coeff(h, i) for i in range(4)]
        row = lambda cs: fr(cs[0]) + ''.join(sg(v, u) for v, u in zip(cs[1:], ['h', 'h^2', 'h^3']) if v != 0)
        Xh = '(%d + h)' % X
        out.append(fp('The curve C has equation\ny = %s\nThe curve C passes through the point P(%d, %d).\nUse differentiation from first principles to find the value of the gradient of the tangent to C at P.' % (eq, X, f(X)),
                      [['B1', 'takes a point Q on C with x coordinate %d + h, so y = %s%s^3%s%s' % (X, '' if a == 1 else a, Xh, sg(b, Xh) if b else '', sg(c) if c else '')],
                       ['M1', 'writes the gradient of the chord PQ as (%s%s^3%s%s%s)/h' % ('' if a == 1 else a, Xh, sg(b, Xh) if b else '', sg(c) if c else '', sg(-f(X)))],
                       ['B1', '%s^3 = %s' % (Xh, row(cc))],
                       ['A1', 'gradient of PQ = %s' % row(co)],
                       ['A1', 'as h → 0 the gradient of PQ tends to %d, so the gradient of the tangent to C at P is %d' % (g, g)]],
                      'Take a second point very close to P, find the gradient of the chord, divide every term by h, and only then let h tend to 0. The full limiting sentence is needed for the last mark.'))
    return out

# ================================================================ 1.4.1  Specimen P1 Q3
pr = F.kind('1.4.1 Sequences', 'Increasing, decreasing and periodic', 'rl_periodic_two_sums', 1680, 'Specimen P1 Q3')
@F.fam
def f_pr():
    out = []
    # a_(n+1) = (p a + q)/(r a + s), first term, number of terms
    D = [((1, -7, 1, -2), 4, 100), ((2, -7, 1, -1), 3, 81), ((0, 6, -1, 0), 2, 75), ((1, -3, 1, -2), 5, 62), ((0, -4, 1, -2), 4, 100), ((3, -7, 1, -2), 4, 50), ((0, -9, 1, -3), 6, 80), ((1, 5, 1, -1), 2, 61)]
    for (p, q, r, s), a1, N in D:
        T = [S(a1)]
        while len(T) < 13:
            d = r * T[-1] + s
            if d == 0: break
            T.append((p * T[-1] + q) / d)
        if len(T) < 13: continue
        k = next((i for i in range(1, 7) if T[i] == T[0]), None)
        if k is None or k == 1: continue
        S1 = sum(T[i % k] for i in range(N)); S0 = S1 - T[(N - 1) % k]
        top = poly1(p, q); bot = poly1(r, s); full, rest = divmod(N, k); cyc = sum(T[:k])
        fx = '(%s)/(%s)' % (top, bot) if p else '%s/(%s)' % (q, bot) if s else '%s/%s' % (fr(R_(q, r)), 'a_n')
        w = '%d × (%s)' % (full, ' + '.join(fr(v) if v >= 0 else '(%s)' % fr(v) for v in T[:k])) + ''.join(' + ' + (fr(T[i]) if T[i] >= 0 else '(%s)' % fr(T[i])) for i in range(rest))
        out.append(pr('A sequence of numbers a_1, a_2, a_3, ... is defined by\na_1 = %d\na_(n + 1) = %s,   n ∈ ℕ' % (a1, fx),
                      [('Find Σ_(r = 1)^(%d) a_r' % N, [['M1', 'uses the rule to find a_2 = %s' % ', '.join(('a_%d = ' % (i + 1) if i > 1 else '') + fr(T[i]) for i in range(1, k + 1))],
                                                     ['M1', 'the sequence repeats every %d terms, so the sum is %s' % (k, w)], ['A1', fr(S1)]]),
                       ('Hence find Σ_(r = 1)^(%d) a_r + Σ_(r = 1)^(%d) a_r' % (N, N - 1), [['B1ft', 'the second sum is the first one without a_%d = %s, so the total is 2 × %s - %s = %s' % (N, fr(T[(N - 1) % k]), fr(S1) if S1 >= 0 else '(%s)' % fr(S1), fr(T[(N - 1) % k]) if T[(N - 1) % k] >= 0 else '(%s)' % fr(T[(N - 1) % k]), fr(S1 + S0))]])],
                      'Work out terms until the first one comes back. Then count whole cycles and add what is left over. The two sums differ by only one term.'))
    assert len(out) >= 5, len(out)
    return out
def poly1(m, c):
    """'2a_n - 7'"""
    if m == 0: return str(c)
    return ('' if m == 1 else '-' if m == -1 else str(m)) + 'a_n' + ('' if c == 0 else ' %s %d' % ('-' if c < 0 else '+', abs(c)))

# ================================================================ 1.6.4  Specimen P1 Q5
lc = F.kind('1.6.4 Exponential equations', 'Using logs to solve', 'rl_log_no_roots', 1760, 'Specimen P1 Q5')
@F.fam
def f_lc():
    out = []
    # base b, 2 log(x + p) + log x - log(x - q) = n  ->  x(x + p)^2 = N(x - q), cubic with one negative root
    for b, p, q, n in [(2, 1, 9, 3), (2, 3, 7, 2), (3, 2, 5, 2), (2, 1, 5, 2), (3, 1, 4, 2), (2, 4, 6, 4), (3, 3, 8, 2), (2, 3, 5, 3), (2, 2, 3, 4), (3, 2, 7, 2), (2, 2, 5, 3), (2, 4, 9, 4), (2, 1, 2, 4), (3, 1, 6, 2), (2, 1, 7, 2)] + [(b, p, q, n) for b in (2, 3, 5) for p in range(1, 7) for q in range(2, 13) for n in (1, 2, 3)]:
        N = b ** n; cu = expand(x * (x + p) ** 2 - N * (x - q)); co = [cu.coeff(x, i) for i in (3, 2, 1, 0)]
        rt = [v for v in range(-14, 0) if cu.subs(x, v) == 0]
        if len(rt) != 1 or co[2] == 0: continue
        m = -rt[0]; B2 = co[1] - m; C2 = co[3] // m; dis = B2 * B2 - 4 * C2
        if dis >= 0 or B2 == 0 or (p, q, n) == (2, 6, 3) or any(o[0] == (b, p, q, n) for o in out): continue
        # show the coefficient of x^2 and x share a letter in the real one; here one coefficient is the unknown
        out.append(((b, p, q, n), N, co, m, B2, C2, dis))
        if len(out) == 6: break
    qs = []
    for (b, p, q, n), N, co, m, B2, C2, dis in out:
        eq = '2 log_%d (x + %d) + log_%d (x) - log_%d (x - %d) = %d' % (b, p, b, b, q, n)
        qs.append(lc('f(x) = x^3 + %dx^2 + ax + %d, where a is a constant\nGiven that f(-%d) = 0' % (co[1], co[3], m),
                     [('(i) show that a = %d\n(ii) express f(x) as a product of two algebraic factors.' % co[2],
                       [['M1', '(-%d)^3 + %d(-%d)^2 + a(-%d) + %d = 0' % (m, co[1], m, m, co[3])], ['A1*', '%d - %da = 0, so a = %d' % (-m ** 3 + co[1] * m * m + co[3], m, co[2])],
                        ['M1', '(x + %d) is a factor, so divides or compares coefficients to find a quadratic factor' % m], ['A1', 'f(x) = (x + %d)(%s)' % (m, py(1, B2, C2))]]),
                      ('Given that %s, show that %s = 0' % (eq, py(*co)),
                       [['M1', 'uses a power law: 2 log_%d (x + %d) = log_%d ((x + %d)^2)' % (b, p, b, p)], ['M1', 'combines the logs: log_%d (x(x + %d)^2/(x - %d)) = %d' % (b, p, q, n)],
                        ['B1', 'removes the log: x(x + %d)^2/(x - %d) = %d^%d = %d' % (p, q, b, n, N)], ['A1*', 'x(%s) = %dx - %d, so %s = 0' % (py(1, 2 * p, p * p), N, N * q, py(*co))]]),
                      ('Hence explain why\n%s\nhas no real roots.' % eq,
                       [['B1', 'gives one reason: x = -%d is not allowed, because log_%d (x) is only defined for x > 0, OR %s = 0 has discriminant %d - %d = %d < 0, so it has no real roots' % (m, b, py(1, B2, C2), B2 * B2, 4 * C2, dis)],
                        ['B1', 'gives both reasons, so no real value of x satisfies the equation']])],
                     'Solving the cubic gives only one real root, and it is negative. A log needs a positive number, so that root has to be thrown away.'))
    assert len(qs) >= 5, len(qs)
    return qs

# ================================================================ 1.8.0  Specimen P1 Q11
ci = F.kind('1.8.0 Fundamental theorem', 'Integration as reverse differentiation', 'rl_curve_from_gradient', 1840, 'Specimen P1 Q11')
@F.fam
def f_ci():
    out = []
    # f'(x) = k + 2p x - 3x^2 -> f = kx + p x^2 - x^3; roots of x^2 - p x - k = 0; AB = sqrt(p^2 + 4k) = m sqrt(n)
    for p, k, D in [(2, 4, 20), (4, 3, 28), (-6, 9, 72), (2, 11, 48), (-4, 5, 36 + 0), (6, 4, 52), (-2, 6, 28), (4, 8, 48)]:
        if p * p + 4 * k != D: continue
        r = sqrt(D)
        if r.is_rational: continue
        fpx = 'k %s %dx - 3x^2' % ('+' if p > 0 else '-', abs(2 * p)); xi = R_(p, 3)
        half = R_(p, 2); disc = half * half
        rt = '%s ± √(k%s)' % (fr(half), ' + %s' % fr(disc)) if half != 0 else '±√k'
        neat = '√(%s)' % ('4k + %d' % (p * p))
        out.append(ci('The curve C has equation y = f(x).\nThe curve C crosses the x-axis at the origin, O, and at the points A and B.\nGiven that\nf\'(x) = %s\nwhere k is a constant,' % fpx,
                      [('show that C has a point of inflection at x = %s' % fr(xi),
                        [['M1', 'f\'\'(x) = %d - 6x, and sets this equal to 0' % (2 * p)], ['B1', 'x = %d/6 = %s' % (2 * p, fr(xi))],
                         ['A1*', 'f\'\'(x) changes sign there: it is positive for x < %s and negative for x > %s, so C has a point of inflection at x = %s' % (fr(xi), fr(xi), fr(xi))]]),
                       ('Given also that the distance AB = %s, find, showing your working, the integer value of k.' % sd(r),
                        [['M1', 'integrates: f(x) = kx %s %sx^2 - x^3 + c' % ('+' if p > 0 else '-', '' if abs(p) == 1 else abs(p))], ['A1', 'f(x) = kx %s %sx^2 - x^3 + c, with every term correct' % ('+' if p > 0 else '-', '' if abs(p) == 1 else abs(p))],
                         ['A1', 'C passes through O, so c = 0, and the other two crossings satisfy x^2 %s %sx - k = 0' % ('-' if p > 0 else '+', '' if abs(p) == 1 else abs(p))],
                         ['M1', 'solves this quadratic for x in terms of k'], ['A1', 'x = ' + rt],
                         ['M1', 'the difference of the roots is AB, so 2√(k + %s) = %s' % (fr(disc), sd(r))], ['A1', 'k + %s = %s, so k = %d' % (fr(disc), fr(R_(D, 4)), k)]])],
                      'Integrate the gradient function and use the origin to find the constant. One factor of x is the crossing at O, and the distance between the other two roots gives k.'))
    assert len(out) >= 5, len(out)
    return out

# ================================================================ 1.4.5  Specimen P1 Q8
gp = F.kind('1.4.5 Sequences in modelling', 'Geometric models', 'rl_gp_two_rates', 1650, 'Specimen P1 Q8')
@F.fam
def f_gp():
    out = []
    # thing, unit, start, % rise, first year, last year, threshold, cost below, cost above, money rounding
    D = [('kg of honey were collected from the hives on an estate', 'mass of honey collected', 'kg', 640, 2.5, 2019, 2030, 600, '1.35', '1.95', 100, 'collect', 'honey'),
         ('tonnes of apples were picked at an orchard', 'mass of apples picked', 'tonnes', 1250, 1.6, 2018, 2032, 1200, '42.50', '55.00', 1000, 'pick', 'apples'),
         ('cubic metres of timber were cut in a forest', 'volume of timber cut', 'cubic metres', 3400, 1.5, 2020, 2031, 3000, '12.40', '15.75', 1000, 'cut', 'timber'),
         ('tonnes of glass were recycled by a council', 'mass of glass recycled', 'tonnes', 860, 3, 2016, 2029, 800, '21.50', '27.25', 1000, 'recycle', 'glass'),
         ('tonnes of potatoes were grown on a farm', 'mass of potatoes grown', 'tonnes', 2750, 0.8, 2021, 2035, 2500, '8.20', '10.60', 1000, 'grow', 'potatoes'),
         ('tonnes of salt were spread on the roads of a county', 'mass of salt spread', 'tonnes', 5200, 2.2, 2015, 2026, 5000, '36.00', '44.50', 10000, 'spread', 'salt')]
    for first, what, unit, a, r, y0, y1, th, c1, c2, rd, verb, stuff in D:
        n = y1 - y0 + 1; q = 1 + r / 100; tot = a * (q ** n - 1) / (q - 1); near(tot, sum(a * q ** i for i in range(n)))
        base = th * n; cost = base * float(c1) + (tot - base) * float(c2); v = cost / rd; assert abs(v - math.floor(v) - .5) > .03, (what, v)
        T3 = round(tot, 3 - len(str(int(tot))))
        out.append(gp('In %d, %d %s.\nThe %s in each year after that is expected to increase by %s%% per year.' % (y0, a, first, what, ('%g' % r)),
                      [('Find the total %s that is expected from %d to %d inclusive, giving your answer to 3 significant figures.' % (what, y0, y1),
                        [['M1', '%d terms, so the total is %d(%s^%d - 1)/(%s - 1)' % (n, a, '%g' % q, n, '%g' % q)], ['A1', '%s, which is %d %s to 3 significant figures' % (('%.1f' % tot), int(T3), unit)]]),
                       ('Each year it costs\n• £%s per %s to %s the first %d %s of %s\n• £%s per %s to %s any %s in excess of %d %s\nUse this information to find the expected total cost from %d to %d inclusive. Give your answer to the nearest £%d'
                        % (c1, {'tonnes': 'tonne', 'cubic metres': 'cubic metre'}.get(unit, unit), verb, th, unit, stuff, c2, {'tonnes': 'tonne', 'cubic metres': 'cubic metre'}.get(unit, unit), verb, stuff, th, unit, y0, y1, rd),
                        [['M1', 'splits every year at %d, so %d × %d = %d %s are charged at £%s and the other %.1f at £%s' % (th, n, th, base, unit, c1, tot - base, c2)],
                         ['M1', 'total cost = %d × %s + %.1f × %s' % (base, c1, tot - base, c2)], ['A1', '£%.0f, which is £%d to the nearest £%d' % (cost, round(v) * rd, rd)]])],
                      'Count the years carefully: both end years are included. Every year passes the lower amount, so the cheap rate applies to the same amount each year and the dear rate applies to everything left.'))
    return out

# ================================================================ 1.3.2  Specimen P1 Q14
pc = F.kind('1.3.2 Parametric equations', 'Converting to Cartesian form', 'rl_param_compound', 1830, 'Specimen P1 Q14')
@F.fam
def f_pc():
    out = []
    # x = A cos(t + s) with y = B sin t. A sin(angle) = c B so that x + c y = A cos(angle) cos t
    for A, an, B, tr_, sgn in [(6, 6, 3, 'cos', 1), (4, 3, 2, 'cos', 1), (2, 4, 1, 'cos', 1), (8, 6, 2, 'cos', 1), (6, 6, 3, 'cos', -1), (4, 6, 2, 'sin', 1), (10, 6, 5, 'sin', -1)]:
        ang = pi / an; op = '+' if sgn > 0 else '-'
        if tr_ == 'cos':        # x = A cos(t ± a) = A cos a cos t ∓ A sin a sin t, y = B sin t
            m = sgn * A * sin(ang) / B; K = A * cos(ang); X, Y = A * cos(t + sgn * ang), B * sin(t); xt = 'cos'; yt = 'sin'
        else:                   # x = A sin(t ± a) = A cos a sin t ± A sin a cos t, y = B cos t
            m = -sgn * A * sin(ang) / B; K = A * cos(ang); X, Y = A * sin(t + sgn * ang), B * cos(t); xt = 'sin'; yt = 'cos'
        m = simplify(m)
        K2 = simplify(K ** 2); aa = K2 / B ** 2
        if not (m.is_integer and K2.is_integer and aa.is_integer): continue
        for v in (.3, 1.7, 4.4): near(((X + m * Y) ** 2 + aa * Y ** 2).subs(t, v), K2)
        lhs = 'x %s %sy' % ('+' if m > 0 else '-', '' if abs(m) == 1 else abs(m)); tt = 't ' + op + ' π/%d' % an
        c_, s_ = sd(A * cos(ang)), sd(abs(A * sin(ang)))
        exp_ = '%s cos t %s %s sin t' % (c_, '-' if sgn > 0 else '+', s_) if tr_ == 'cos' else '%s sin t %s %s cos t' % (c_, '+' if sgn > 0 else '-', s_)
        other = 'cos t' if tr_ == 'cos' else 'sin t'
        out.append(pc('The curve C has parametric equations\nx = %d %s(%s), y = %s %s t, 0 ≤ t < 2π\nShow that a Cartesian equation of C can be written in the form\n(%s)^2 + ay^2 = b\nwhere a and b are integers to be found.' % (A, xt, tt, '' if B == 1 else B, yt, lhs),
                      [['M1', 'uses the compound angle formula for %s(%s)' % (xt, tt)], ['M1', 'x = ' + exp_],
                       ['A1', '%s = %s %s' % (lhs, c_, other)],
                       ['M1', 'uses sin^2 t + cos^2 t = 1 with %s = (%s)/(%s) and %s t = %s: (%s)^2/%s + y^2/%d = 1' % (other, lhs, c_, yt, 'y/%d' % B if B > 1 else 'y', lhs, K2, B * B)] if B > 1 else ['M1', 'uses sin^2 t + cos^2 t = 1 with %s = (%s)/(%s) and %s t = y: (%s)^2/%s + y^2 = 1' % (other, lhs, c_, yt, lhs, K2)],
                       ['A1', '(%s)^2 %s= %s, so a = %s and b = %s' % (lhs, '+ %sy^2 ' % ('' if aa == 1 else aa), K2, aa, K2)]],
                      'The bracket in the answer tells you what to add. Expand the compound angle, and the y part cancels one term, leaving a single trig function to go with y.'))
    assert len(out) >= 4, len(out)
    return out

# ================================================================ 1.5.0  Specimen P2 Q1
ar = F.kind('1.5.0 Sine and cosine rules, radians', 'Arcs and sectors', 'rl_reflex_sector', 1580, 'Specimen P2 Q1')
@F.fam
def f_ar():
    out = []
    for r, th in [(5, '4.4'), (R_(5, 2), '4'), (10, '3.7'), (R_(15, 2), '3.2'), (4, '5'), (R_(9, 2), '4'), (15, '4.2'), (6, '3.5')]:
        r = S(r); w = R_(th); A = r * r * w / 2; arc = r * w
        if arc.q != 1 or (2 * r).q != 1 or not (3.15 < float(w) < 6.2): continue
        At = fr(A) if A.q == 1 else dp(float(A), 2).rstrip('0'); rt = fr(r) if r.q == 1 else dp(float(r), 1)
        out.append(ar('A circle has centre O. The points A and B lie on the circumference of the circle.\nThe area of the major sector AOB is %s cm^2\nThe reflex angle AOB is %s radians.\nFind the exact length, in cm, of the minor arc AB, giving your answer in the form aπ + b, where a and b are integers to be found.' % (At, th),
                      [['M1', 'uses the area of a sector: (1/2)r^2 × %s = %s' % (th, At)], ['A1', 'r^2 = %s, so r = %s' % (dp(float(r * r), 2).rstrip('0').rstrip('.'), rt)],
                       ['M1', 'the minor arc is %s(2π - %s)' % (rt, th)], ['A1', '%s - %s, so a = %s and b = -%s' % (fr(2 * r) + 'π', fr(arc), fr(2 * r), fr(arc))]],
                      'Find the radius from the area you are given. The two angles at O add up to 2π, which gives the angle for the smaller arc.'))
    assert len(out) >= 5, len(out)
    return out

# ================================================================ 1.4.3  Specimen P2 Q11
sn = F.kind('1.4.3 Arithmetic series', 'Sum of an arithmetic series', 'rl_ap_square_sum', 1780, 'Specimen P2 Q11')
@F.fam
def f_sn():
    out = []
    # terms T2, T3, T4 (or T3, T4, T5) are linear in k; S_n = (m n)^2, so a = m^2 and d = 2 m^2
    names = {2: ('second, third and fourth', 2), 3: ('third, fourth and fifth', 3), 1: ('first, second and third', 1)}
    for m, st, k, c in [(3, 2, 5, (4, 11, 13)), (1, 2, 4, (1, 3, 4)), (2, 3, 7, (3, 5, 6)), (1, 3, 6, (2, 3, 1)), (3, 1, 4, (3, 8, 12)), (2, 1, 3, (2, 5, 9)), (5, 2, 10, (9, 14, 20))]:
        a, d = m * m, 2 * m * m; T = [a + (st - 1 + i) * d for i in range(3)]
        L = [(ci_, T[i] - ci_ * k) for i, ci_ in enumerate(c)]
        kk = symbols('k'); E3 = [ci_ * kk + co for ci_, co in L]; e = expand(E3[1] - E3[0] - E3[2] + E3[1]); assert e.coeff(kk, 1) != 0 and solve(e, kk) == [k]
        tx = [('%s' % ('k' if ci_ == 1 else '%dk' % ci_)) + ('' if co == 0 else ' %s %d' % ('+' if co > 0 else '-', abs(co))) for ci_, co in L]
        assert all(sum(a + i * d for i in range(n)) == (m * n) ** 2 for n in range(1, 30))
        nm = names[st][0]
        out.append(sn('The %s terms of an arithmetic sequence are %s, %s and %s respectively, where k is a constant.\nShow that the sum of the first n terms of the sequence is a square number.' % (nm, *tx),
                      [['M1', 'uses equal differences: (%s) - (%s) = (%s) - (%s)' % (tx[1], tx[0], tx[2], tx[1])], ['A1', 'k = %d' % k],
                       ['M1', 'the terms are %d, %d and %d, so the common difference is %d and the first term is %d' % (*T, d, a)],
                       ['M1', 'S_n = (n/2)[2 × %d + (n - 1) × %d]' % (a, d)], ['A1', 'S_n = n^2, which is a square number' if m == 1 else 'S_n = %dn^2 = (%dn)^2, which is a square number' % (m * m, m)]],
                      'Equal differences give k, and k gives every term. Watch which term you are given first, because the formula needs the first term of the sequence. End by writing the sum as one thing squared.'))
    return out

# ================================================================ 1.7.4  Specimen P2 Q12
im = F.kind('1.7.4 Implicit and parametric', 'Implicit differentiation', 'rl_implicit_trig_points', 1840, 'Specimen P2 Q12')
@F.fam
def f_im():
    out = []
    ang = {R_(1, 2): R_(1, 3), R_(-1, 2): R_(2, 3), R_(0): R_(1, 2)}
    # sin x + b cos y = c on -pi/2 <= x < 3pi/2;  cos x + b cos y = c on -pi/2 < x < 3pi/2, with -pi < y < pi
    D = [('sin', 2, S(2)), ('cos', 2, S(2)), ('sin', 1, R_(-1, 2)), ('cos', 1, R_(1, 2)), ('sin', 3, R_(5, 2)), ('cos', 3, R_(-5, 2)), ('sin', 2, S(-2))]
    num = lambda v: fr(v) if v.q == 1 else dp(float(v), 1)
    for fn, b, c in D:
        X = [R_(-1, 2), R_(1, 2)] if fn == 'sin' else [S(0), S(1)]; V = [-1, 1] if fn == 'sin' else [1, -1]
        good, bad = [], []
        for u, v in zip(X, V):
            w = (c - v) / b
            (good if w in ang else bad).append((u, v, w))
        if len(good) != 1 or not abs(bad[0][2]) > 1: continue
        (u, v, w), (u2, v2, w2) = good[0], bad[0]; yv = ang[w]
        dx = 'cos x' if fn == 'sin' else '-sin x'; zero = 'cos x' if fn == 'sin' else 'sin x'
        B_ = '' if b == 1 else b
        near(v + b * math.cos(math.pi * float(yv)), c)
        out.append(im('The curve C is given by the equation\n%s x + %s cos y = %s, -π/2 %s x < 3π/2, -π < y < π\nA point P lies on C.\nThe tangent to C at the point P is parallel to the x-axis.\nFind the exact coordinates of all possible points P, justifying your answer.\n(Solutions based entirely on graphical or numerical methods are not acceptable.)' % (fn, B_, num(c), '≤' if fn == 'sin' else '<'),
                      [['M1', 'a full plan: differentiates the equation, puts dy/dx = 0 to find x, then uses the equation of C to find y'],
                       ['B1', '%s - %s sin y dy/dx = 0' % (dx, B_)], ['M1', 'puts dy/dx = 0, so %s = 0' % zero],
                       ['A1', 'x = %s or x = %s' % (P(X[0]), P(X[1]))],
                       ['M1', 'when x = %s, %s + %s cos y = %s, so cos y = %s' % (P(u), v, B_, num(c), fr(w))],
                       ['A1', 'y = %s or y = -%s, so P is (%s, %s) or (%s, -%s)' % (P(yv), P(yv), P(u), P(yv), P(u), P(yv))],
                       ['B1', 'when x = %s, cos y = %s, which has no solutions, so there are exactly 2 possible points P' % (P(u2), fr(w2))]],
                      'A tangent parallel to the x-axis has gradient 0. Each x value goes back into the equation of the curve. One of them needs a cosine outside -1 to 1, and saying so earns the last mark.'))
    assert len(out) >= 4, len(out)
    return out

# ================================================================ 1.7.5  Specimen P2 Q8
bw = F.kind('1.7.5 Constructing differential equations', 'Connected rates in differential equations', 'rl_bowl_two_flows', 1680, 'Specimen P2 Q8')
@F.fam
def f_bw():
    out = []
    # V = (1/3) π h^2 (3R - h), dV/dh = π h (2R - h)
    for thing, R, top, f1, mid, h1, f2, h2 in [('bowl', 20, 20, 96, 10, 8, 175, 15), ('pond', 40, 30, 300, 15, 10, 630, 20), ('fountain', 30, 24, 216, 12, 6, 400, 20), ('mixing bowl', 15, 12, 100, 6, 5, 216, 10 - 1), ('sink', 18, 16, 128, 8, 4, 315, 15), ('basin', 50, 40, 450, 20, 10, 800, 32)]:
        g = lambda h: h * (2 * R - h); a, b = R_(f1, g(h1)), R_(f2, g(h2)); u = 'cm'
        dec = lambda q: fr(q) if q.q in (1, 2, 3, 4, 5) else fr(q)
        out.append(bw('A %s is modelled as part of a hemispherical shell.\nInitially it is empty and water begins to flow into it.\nWhen the depth of the water is h cm, the volume of water, V cm^3, according to the model is given by\nV = (1/3)πh^2(%d - h),  0 ≤ h ≤ %d\nThe flow of water is at a constant rate of %dπ cm^3 s^(-1) for 0 ≤ h ≤ %d' % (thing, 3 * R, top, f1, mid),
                      [('Find the rate of change of the depth of the water, in cm s^(-1), when h = %d' % h1,
                        [['M1', 'expands, V = %dπh^2 - (1/3)πh^3, and differentiates with respect to h' % R], ['A1', 'dV/dh = %dπh - πh^2' % (2 * R)],
                         ['M1', 'uses the chain rule: dh/dt = dV/dt ÷ dV/dh = %dπ/(%dπh - πh^2)' % (f1, 2 * R)], ['M1', 'puts h = %d: dh/dt = %dπ/(%dπ)' % (h1, f1, g(h1))], ['A1', 'dh/dt = %s cm s^(-1)' % dec(a)]]),
                       ('Given that the flow of water is increased to a constant rate of %dπ cm^3 s^(-1) for %d < h ≤ %d, find the rate of change of the depth of the water, in cm s^(-1), when h = %d' % (f2, mid, top, h2),
                        [['M1', 'uses the new rate with h = %d: dh/dt = %dπ/(%dπ)' % (h2, f2, g(h2))], ['A1', 'dh/dt = %s cm s^(-1)' % dec(b)]])],
                      'You are given the rate for the volume and want the rate for the depth, so link them with dV/dh. The second part uses the same dV/dh with the new flow.'))
    return out

# ================================================================ 1.1.0  Specimen P2 Q14(i)
cl = F.kind('1.1.0 Methods of proof', 'Disproof by counter example', 'rl_claim_always_sometimes', 1600, 'Specimen P2 Q14')
@F.fam
def f_cl():
    out = []
    D = [('Amelia', '5^x ≥ 3^x', 'x', lambda v: 5.0 ** v >= 3.0 ** v, 'when x = -1, 1/5 is less than 1/3, so the claim is false', 'when x = 2, 25 ≥ 9, so the claim is true', 'sometimes true'),
         ('Tariq', 'x^2 ≥ x', 'x', lambda v: v * v >= v, 'when x = 1/2, x^2 = 1/4 is less than 1/2, so the claim is false', 'when x = 3, 9 ≥ 3, so the claim is true', 'sometimes true'),
         ('Niamh', '|x + 3| = |x| + 3', 'x', lambda v: abs(abs(v + 3) - abs(v) - 3) < 1e-9, 'when x = -1, |x + 3| = 2 but |x| + 3 = 4, so the claim is false', 'when x = 1, both sides are 4, so the claim is true', 'sometimes true'),
         ('Rohan', 'x^2 + 10 > 6x', 'x', lambda v: v * v + 10 > 6 * v, 'x^2 - 6x + 10 = (x - 3)^2 + 1', '(x - 3)^2 ≥ 0 for every real x, so x^2 - 6x + 10 ≥ 1 > 0', 'always true'),
         ('Freya', '4x - 9 > x^2', 'x', lambda v: 4 * v - 9 > v * v, 'x^2 - 4x + 9 = (x - 2)^2 + 5', '(x - 2)^2 + 5 ≥ 5 > 0 for every real x, so x^2 is always greater than 4x - 9', 'never true'),
         ('Hassan', '2^(-x) < 2^x', 'x', lambda v: 2.0 ** -v < 2.0 ** v, 'when x = -1, 2^(-x) = 2 is not less than 2^x = 1/2, so the claim is false', 'when x = 1, 1/2 < 2, so the claim is true', 'sometimes true')]
    for who, c, v, f, r1, r2, ans in D:
        vals = {bool(f(i / 7 + .001)) for i in range(-60, 60)}; assert ans == {(True, False): 'sometimes true', (True,): 'always true', (False,): 'never true'}[tuple(sorted(vals, reverse=True))], who
        out.append(cl('%s claims that, for real values of x,\n%s\nDetermine whether this claim is always true, sometimes true or never true, justifying your answer.' % (who, c),
                      [['M1', r1], ['A1', '%s. The claim is %s' % (r2, ans)]],
                      'Try a negative number, a number between 0 and 1 and a larger positive number first. One value that works and one that fails is a full answer for "sometimes". "Always" and "never" need a proof.'))
    return out

# ================================================================ 1.4.6  Specimen P1 Q2
bn = F.kind('1.4.6 Binomial expansion, rational n', 'Approximations', 'rl_binomial_root_fraction', 1740, 'Specimen P1 Q2')
@F.fam
def f_bn():
    out = []
    # (A + Bx)^(1/2) with x = 1/D giving (p/q) sqrt(m); the estimate is a fraction
    for A, B, D, m in [(9, 4, 4, 10), (25, 4, 2, 3), (9, 6, 4, 42), (4, 7, 7, 5), (16, 3, 3, 17), (9, 8, 4, 11), (36, 9, 5, 105), (4, 6, 9, 42), (25, 6, 2, 7), (49, 5, 5, 2)]:
        r = math.isqrt(A); v = A + R_(B, D); q = sqrt(v / m)
        if not q.is_rational: continue
        c1 = R_(B, 2 * r); c2 = -R_(B * B, 8 * r ** 3); X = R_(1, D); app = r + c1 * X + c2 * X * X; est = app / q; lim = R_(A, B); assert X < lim
        out_ok = abs(float(est) - math.sqrt(m)) < .004; assert out_ok, (A, B, D, float(est))
        near(series(sqrt(A + B * x), x, 0, 3).removeO().subs(x, X), app)
        c1t = fr(c1) if c1.q == 1 else '(%s)' % fr(c1); u = 'x' if c1 == 1 else c1t + 'x'
        out.append(bn('The binomial expansion of (%d + %sx)^(1/2) is used to estimate a square root.' % (A, '' if B == 1 else B),
                      [('Show that the binomial expansion of (%d + %sx)^(1/2) in ascending powers of x, up to and including the term in x^2, is\n%d + %s + kx^2\ngiving the value of the constant k as a simplified fraction.' % (A, '' if B == 1 else B, r, u),
                        [['B1', '(%d + %sx)^(1/2) = %d(1 + %sx)^(1/2)' % (A, '' if B == 1 else B, r, pfr(R_(B, A)) if R_(B, A).q > 1 else fr(R_(B, A)))],
                         ['M1', 'expands with n = 1/2: 1 + (1/2)(%sx) + ((1/2)(-1/2)/2)(%sx)^2' % (pfr(R_(B, A)), pfr(R_(B, A)))], ['A1ft', 'a correct expansion of their bracket, before multiplying by %d' % r],
                         ['A1', '%d + %s - %sx^2, so k = %s' % (r, u, pfr(-c2), fr(c2))]]),
                       ('(i) Use the expansion from part (a), with x = %s, to find an approximate value for √%d. Give your answer in the form p/q where p and q are integers.\n(ii) Explain why substituting x = %s into this binomial expansion leads to a valid approximation.' % (fr(X), m, fr(X)),
                        [['M1', '(i) substitutes x = %s: (%d + %s)^(1/2) = %s%s' % (fr(X), A, fr(R_(B, D)), '' if q == 1 else '√(%s) = ' % fr(v), ('%d√%d' % (q, m) if q.q == 1 and q != 1 else '√%d' % m if q == 1 else '%s√%d' % (pfr(q), m)))],
                         ['M1', '%s ≈ %d + %s - %s = %s' % (('√%d' % m if q == 1 else '%s√%d' % (pfr(q) if q.q > 1 else fr(q), m)), r, fr(c1 * X), fr(-c2 * X * X), fr(app))], ['A1', '√%d ≈ %s' % (m, fr(est))],
                         ['B1', '(ii) the expansion is valid for |x| < %s, and %s is less than %s' % (fr(lim), fr(X), fr(lim))]])],
                      'Take the %d outside the bracket as its square root first. For the estimate, put x into the bracket as well as into the expansion, so you can see how the square root you want appears.' % A))
    assert len(out) >= 5, len(out)
    return out

# ================================================================ 1.5.8  Specimen P1 Q13
hm = F.kind('1.5.8 Trig in context', 'Harmonic form in context', 'rl_harmonic_next_day', 1860, 'Specimen P1 Q13')
@F.fam
def f_hm():
    out = []
    # depth D = m + a sin(wt) - b cos(wt), w = 4π/25 or similar, model for one day, then a second one that starts at 0 the next day
    for who1, who2, place, day, nxt, m, a, b, num, den in [('Aisha', 'Ben', 'Portwen harbour', '3rd May', '4th May', 5, 2.1, 0.72, 4, 25), ('Dylan', 'Grace', 'Saltmouth quay', '11th August', '12th August', 8, 2.4, 0.7, 4, 25), ('Leila', 'Tom', 'Wrenport marina', '20th March', '21st March', 7, 1.6, 1.2, 8, 49), ('Kofi', 'Ruth', 'Greyhaven dock', '9th July', '10th July', 9, 3, 1.25, 8, 49), ('Mina', 'Jack', 'Ellerby pier', '27th June', '28th June', 6, 1.5, 0.8, 4, 25)]:
        R = math.hypot(a, b); assert abs(R * 100 - round(R * 100)) < 1e-9; al = math.atan2(b, a); w = num * math.pi / den
        Rt, A4 = '%g' % round(R, 2), dp(al, 4); g = lambda v: '%g' % v
        T1 = (math.pi / 2 + al) / w; T2 = T1 + 2 * math.pi / w; assert T1 < 12 < T2 < 24
        T2r = (5 * math.pi / 2 + float(A4)) / w; mins = round(T2r * 60); assert abs(T2r * 60 - mins) < .45 and round(T2 * 60) == mins
        f = lambda v: m + a * math.sin(w * v) - b * math.cos(w * v); near(f(T2), m + R)
        W = lambda v: '(%dπ%s/%d)' % (num, v, den); end = f(24); start = m - b
        out.append(hm('This question is about models for the depth of water at a harbour.',
                      [('Express %s sin θ - %s cos θ in the form R sin(θ - α), where R > 0 and 0 < α < π/2\nState the value of R and give the value of α to 4 decimal places.' % (g(a), g(b)),
                        [['B1', 'R = √(%s^2 + %s^2) = %s' % (g(a), g(b), Rt)], ['M1', 'tan α = %s/%s' % (g(b), g(a))], ['A1', 'α = %s' % A4]]),
                       ('%s models the depth of water, D metres, at %s on %s by the formula\nD = %d + %s sin%s - %s cos%s,  0 ≤ t ≤ 24\nwhere t is the time, in hours, after 00:00 hours on %s.\nUse this model to\n(i) find the depth of water at 00:00 hours on %s\n(ii) find the maximum depth of water.' % (who1, place, day, m, g(a), W('t'), g(b), W('t'), day, day),
                        [['B1', '(i) %d - %s = %s m' % (m, g(b), g(start))], ['B1ft', '(ii) %d + %s = %s m' % (m, Rt, g(round(m + R, 2)))]]),
                       ('Find the time, in the afternoon, when the maximum depth of water occurs. Give your answer to the nearest minute.',
                        [['M1', 'the maximum is when sin(%dπt/%d - %s) = 1' % (num, den, A4)], ['M1', 'the afternoon solution is %dπt/%d - %s = 5π/2, so t = %s' % (num, den, A4, wk(T2r, 5))], ['A1', '%02d:%02d' % divmod(mins, 60)]]),
                       ('%s models the depth of water, H metres, at %s on %s by the formula\nH = %d + %s sin%s - %s cos%s,  0 ≤ x ≤ 24\nwhere x is the time, in hours, after 00:00 hours on %s.\nBy considering the depth of water at 00:00 hours on %s for both models,\n(i) explain why the second model is not correct\n(ii) hence find a suitable model for H in terms of x.' % (who2, place, nxt, m, g(a), W('x'), g(b), W('x'), nxt, nxt),
                        [['M1', '(i) finds the depth at 00:00 on %s from at least one of the models' % nxt], ['A1', 'the first model gives D = %s m when t = 24, but the second gives H = %s m when x = 0. The depth cannot jump, so the second model is not correct' % (sf(end, 3), g(start))],
                         ['B1', '(ii) puts t = x + 24: H = %d + %s sin(%dπ(x + 24)/%d) - %s cos(%dπ(x + 24)/%d)' % (m, g(a), num, den, g(b), num, den)]])],
                      'The maximum comes when the sine is 1. The first time is in the morning, so add one full period to reach the afternoon. At midnight the two models must give the same depth, which means the clock has to carry on from 24.'))
    return out
