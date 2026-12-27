"""Grade fill 2 (26 Dec 2026): A* questions on February mock topics that had none or one kind.
Pure topics 1.6.6, 1.7.0, 1.8.5, 1.4.4, 1.7.3, 1.1.0 and 1.2.6. See t_fill1.py and docs/mock-bank/grade-fill.md."""
import math
from math import sin, cos, tan, log, exp, pi as PI
from sympy import Rational as R_, sqrt, symbols, expand, simplify, nsimplify, S, integrate, diff, together, factor
import sympy as sp
from fillkit import Fill, NC, NG, quad, near, dp, sf, wk, br, sd, P, degs, rads, roots_of, same, fr, pfr, poly_tight as poly_txt, E, pline, sgnum
import svgfig

F = Fill(); RATE = F.RATE; register = F.register
x = symbols('x', real=True)


def co1(v, s):
    """1 -> 's', 3 -> '3s'"""
    return s if v == 1 else fr(v) + s


# ================================================================ 1.6.6 Growth and decay
logi = F.kind('1.6.6 Growth and decay', 'Rates of change', 'fb_logistic_fit', 1940, '2018 P2 Q14')
@F.fam
def f_logi():
    out = []
    for L, N0, N1, T, thing, unit in [(1200, 200, 400, 3, 'fish in a lake', 'years'), (900, 100, 300, 4, 'rabbits on an island', 'months'), (2400, 400, 800, 5, 'seals in a colony', 'years'), (600, 60, 200, 2, 'birds in a nature reserve', 'years'), (3000, 500, 1000, 6, 'bees in a hive', 'weeks')]:
        A_ = R_(L, N0) - 1; B_ = R_(L, N1) - 1; q_ = A_ / B_; k = log(q_) / T; assert A_.q == 1
        N = lambda t: L / (1 + A_ * exp(-k * t)); near(N(T), N1)
        tm = log(A_) / k; near(N(tm), L / 2); near((N(1.001) - N(.999)) / .002, k / L * N(1) * (L - N(1)), 1e-4)
        kt = '(1/%d) ln %s' % (T, fr(q_)) if q_.q == 1 else '(1/%d) ln(%s)' % (T, fr(q_))
        q = 'The number of %s, N, at time t %s after a study began is modelled by the equation\nN = (%d)/(1 + Ae^(-kt))   t ≥ 0\nwhere A and k are positive constants.\nGiven that\n• there were %d at the start of the study\n• there were %d after exactly %d %s' % (thing, unit, L, N0, N1, T, unit)
        parts = [('find the value of A and the exact value of k.', [['M1', 't = 0 and N = %d: %d = (%d)/(1 + A)' % (N0, N0, L)], ['A1', 'A = %s' % fr(A_)], ['M1', 't = %d and N = %d: 1 + %se^(-%dk) = %s' % (T, N1, fr(A_), T, fr(R_(L, N1)))], ['A1', 'e^(-%dk) = %s, so k = %s' % (T, fr(1 / q_), kt)]]),
                 ('Show that\ndN/dt = (k/%d)N(%d - N)' % (L, L), [['M1', 'chain rule: dN/dt = -%d(1 + Ae^(-kt))^(-2) × (-Ake^(-kt))' % L], ['A1', 'dN/dt = (%dAke^(-kt))/((1 + Ae^(-kt))^2)' % L], ['dM1', 'uses 1 + Ae^(-kt) = (%d)/N and Ae^(-kt) = (%d - N)/N' % (L, L)], ['A1*', 'dN/dt = %dk × ((%d - N)/N) × (N^2)/(%d^2) = (k/%d)N(%d - N)' % (L, L, L, L, L)]]),
                 ('Hence find, to 3 significant figures, the time at which N is increasing most quickly.', [['B1', 'N(%d - N) is greatest when N = %d' % (L, L // 2)], ['M1', 'puts N = %d in the model: %se^(-kt) = 1' % (L // 2, fr(A_))], ['A1', 't = (ln %s)/k = %s %s' % (fr(A_), sf(tm), unit)]]),
                 ('State, with a reason, the greatest number the population can approach according to the model.', [['B1', '%d, because e^(-kt) → 0 as t → ∞' % L]])]
        out.append(logi(q, parts, 'The rate is written in terms of N, so do not differentiate again for part (c). N(%d - N) is a quadratic in N with roots 0 and %d, and it is greatest half way between them.' % (L, L)))
    return out

dose = F.kind('1.6.6 Growth and decay', 'Comparing models', 'fb_repeat_dose', 1945, 'Spec 6.7 with 4.5 (exponential decay with a geometric series; layout of 2019 P1 Q11)')
@F.fam
def f_dose():
    out = []
    for D, half, T, lim, m, per in [(200, 6, 6, 390, 360, 'patient'), (120, 4, 8, 158, 155, 'patient'), (80, 5, 5, 160, 150, 'horse'), (150, 3, 6, 200, 195, 'patient'), (60, 8, 8, 120, 115, 'dog')]:
        r = R_(1, 2) ** R_(T, half); Sinf = D / (1 - r); n = 1
        while D * (1 - r ** n) / (1 - r) <= m: n += 1
        kx = '(ln 2)/%d' % half
        q = 'A %s is given a dose of %d mg of a drug.\nThe amount of the drug left in the body t hours later, A milligrams, is modelled by the equation\nA = %de^(-kt)\nwhere k is a constant.\nGiven that half of the dose is left after %d hours' % (per, D, D, half)
        lead = 'A further dose of %d mg is given every %d hours.\n' % (D, T)
        parts = [('show that k = %s' % kx, [['M1', '%d = %de^(-%dk)' % (D // 2, D, half)], ['A1*', 'e^(%dk) = 2, so k = %s' % (half, kx)]]),
                 (lead + 'Show that the total amount of the drug in the body immediately after the nth dose is\n%s(1 - (%s)^n)\nmilligrams.' % (fr(Sinf), fr(r)),
                  [['M1', 'the fraction left after %d hours is e^(-%dk) = %s' % (T, T, fr(r))], ['M1', 'total = %d + %d × %s + %d × (%s)^2 + ..., a geometric series with n terms' % (D, D, pfr(r), D, fr(r))], ['A1*', '(%d(1 - (%s)^n))/(1 - %s) = %s(1 - (%s)^n)' % (D, fr(r), fr(r), fr(Sinf), fr(r))]]),
                 ('Find the least number of doses after which there is more than %d mg of the drug in the body.' % m, [['M1', '%s(1 - (%s)^n) > %d, so (%s)^n < %s' % (fr(Sinf), fr(r), m, fr(r), fr(1 - R_(m) / Sinf))], ['dM1', 'takes logs and reverses the inequality because ln(%s) < 0: n > %s' % (fr(r), wk(log(1 - R_(m) / Sinf) / log(r), 4))], ['A1', '%d doses' % n]]),
                 ('It is dangerous to have more than %d mg of the drug in the body.\nDetermine whether this treatment can safely be continued for a long time, giving a reason.' % lim,
                  [['M1', 'considers the sum to infinity %s' % fr(Sinf)], ['A1', ('%s > %d, so the amount will go above the safe level and the treatment is not safe' if Sinf > lim else '%s is not more than %d and the amount never quite reaches it, so the treatment is safe') % (fr(Sinf), lim)]])]
        out.append(dose(q, parts, 'Each dose fades by the same fraction between doses, so just after the nth dose you are adding a geometric series whose newest term is the full dose. A question about the long term is the sum to infinity.'))
    return out

meet2 = F.kind('1.6.6 Growth and decay', 'Comparing models', 'fb_two_cooling', 1850, '2021 Nov P1 Q8')
@F.fam
def f_meet2():
    out = []
    for room, a0, a1, T, b0, nm in [(20, 90, 55, 10, 70, 'soup'), (18, 98, 58, 8, 68, 'tea'), (22, 82, 42, 12, 52, 'coffee'), (15, 95, 45, 20, 65, 'milk'), (21, 93, 57, 5, 66, 'water')]:
        A_, B_ = a0 - room, b0 - room; rr = R_(a1 - room, A_); k = -log(rr) / T
        # second cools with half the k: A e^{-kt} = B e^{-kt/2}
        t = 2 * log(R_(A_, B_)) / k; near(room + A_ * exp(-k * t), room + B_ * exp(-k * t / 2)); rate = -k * A_ * exp(-k * T)
        temp = room + A_ * exp(-k * t)
        kt = '(1/%d) ln(%s)' % (T, fr(1 / rr)) if (1 / rr).q != 1 else '(1/%d) ln %s' % (T, fr(1 / rr))
        q = 'Two bowls of %s are cooling in a room where the temperature is always %d °C.\nThe temperature, θ °C, of the first bowl t minutes after it is put in the room is modelled by the equation\nθ = %d + Ae^(-kt)\nwhere A and k are constants.\nGiven that the temperature of the first bowl was %d °C at the start and %d °C after %d minutes' % (nm, room, room, a0, a1, T)
        parts = [('find the value of A and the exact value of k.', [['B1', 'A = %d' % A_], ['M1', '%d = %d + %de^(-%dk)' % (a1, room, A_, T)], ['A1', 'k = %s' % kt]]),
                 ('Find the rate at which the first bowl is cooling after %d minutes, giving your answer to 3 significant figures.' % T, [['M1', 'dθ/dt = -%dke^(-kt)' % A_], ['A1', '%s °C per minute' % sf(-rate)]]),
                 ('The second bowl is put in the room at the same time as the first. It is in a better container, and its temperature is modelled by the equation\nθ = %d + %de^(-0.5kt)\nwhere k has the value found in part (a).\nFind the time at which the two bowls have the same temperature, giving your answer in minutes to one decimal place.' % (room, B_),
                  [['M1', '%de^(-kt) = %de^(-0.5kt)' % (A_, B_)], ['dM1', 'divides by e^(-kt): e^(0.5kt) = %s' % fr(R_(A_, B_))], ['ddM1', 't = (2 ln(%s))/k' % fr(R_(A_, B_))], ['A1', '%s minutes' % dp(t, 1)]])]
        out.append(meet2(q, parts, 'In part (c) the room temperature cancels. Divide by the smaller power rather than taking logs of both sides too early, and only one exponential is left.'))
    return out

# ================================================================ 1.7.0 First principles, second derivative
infl = F.kind('1.7.0 First principles, second derivative', 'Second derivative', 'fb_inflection_proof', 1940, '2020 Nov P1 Q15')
@F.fam
def f_infl():
    out = []
    D = [('ln(x^2 + 4)', sp.log(x ** 2 + 4), '(2x)/(x^2 + 4)', '(8 - 2x^2)/((x^2 + 4)^2)', [-2, 2], ['x = -2', 'x = 2'], 'chain rule', '-2 < x < 2', '8 - 2x^2'),
         ('1/(x^2 + 3)', 1 / (x ** 2 + 3), '(-2x)/((x^2 + 3)^2)', '(6x^2 - 6)/((x^2 + 3)^3)', [-1, 1], ['x = -1', 'x = 1'], 'chain rule', 'x < -1 or x > 1', '6x^2 - 6'),
         ('e^(-2x^2)', sp.exp(-2 * x ** 2), '-4xe^(-2x^2)', '(16x^2 - 4)e^(-2x^2)', [-.5, .5], ['x = -1/2', 'x = 1/2'], 'chain rule', 'x < -1/2 or x > 1/2', '16x^2 - 4'),
         ('x/(x^2 + 1)', x / (x ** 2 + 1), '(1 - x^2)/((x^2 + 1)^2)', '(2x(x^2 - 3))/((x^2 + 1)^3)', [-math.sqrt(3), 0, math.sqrt(3)], ['x = -√3', 'x = 0', 'x = √3'], 'quotient rule', '-√3 < x < 0 or x > √3', '2x(x^2 - 3)'),
         ('(x^2 - 2x)e^x', (x ** 2 - 2 * x) * sp.exp(x), '(x^2 - 2)e^x', '(x^2 + 2x - 2)e^x', [-1 - math.sqrt(3), -1 + math.sqrt(3)], ['x = -1 - √3', 'x = -1 + √3'], 'product rule', 'x < -1 - √3 or x > -1 + √3', 'x^2 + 2x - 2'),
         ('x^2 e^(-x)', x ** 2 * sp.exp(-x), '(2x - x^2)e^(-x)', '(x^2 - 4x + 2)e^(-x)', [2 - math.sqrt(2), 2 + math.sqrt(2)], ['x = 2 - √2', 'x = 2 + √2'], 'product rule', 'x < 2 - √2 or x > 2 + √2', 'x^2 - 4x + 2')]
    for ytx, y, d1, d2, rt, rtx, rule, conv, num in D:
        from sympy import lambdify
        g = lambdify(x, diff(y, x, 2), 'math'); g1 = lambdify(x, diff(y, x), 'math')
        same(roots_of(g, -6, 7), rt, 1e-6)
        ev = lambda tx, v: eval(__import__('re').sub(r'(?<=[\dx)])(?=[x(e])', '*', tx.replace('^', '**')), {'e': math.e, 'x': v})
        for v in (.3, 1.7, -2.4): near(ev(d1, v), g1(v)); near(ev(d2, v), g(v))
        nm = {2: 'two', 3: 'three'}[len(rt)]
        ypos = 'e^(-2x^2) > 0' if 'e^(-2' in d2 else 'e^x > 0' if d2.endswith('e^x') else 'e^(-x) > 0' if d2.endswith('e^(-x)') else 'the denominator is always positive'
        q = NC + 'The curve C has equation\ny = %s   x ∈ ℝ' % ytx
        parts = [('Show that\nd^2y/dx^2 = %s' % d2, [['M1', 'uses the %s to find dy/dx' % rule], ['A1', 'dy/dx = %s' % d1], ['M1', 'uses the %s to differentiate again' % ('product rule' if d2.endswith((')e^x', 'e^(-x)', 'e^(-2x^2)')) else 'quotient rule')], ['A1*', '%s with no errors seen' % d2]]),
                 ('Prove that C has exactly %s points of inflection, and find their exact x coordinates.' % nm, [['M1', 'd^2y/dx^2 = 0 gives %s = 0, as %s' % (num, ypos)], ['A1', ' and '.join(rtx) if len(rtx) == 2 else '%s, %s and %s' % tuple(rtx)], ['A1', 'd^2y/dx^2 changes sign at each of these values, with values or a reason given, and is zero nowhere else, so there are exactly %s points of inflection' % nm]]),
                 ('State the set of values of x for which C is convex.', [['B1', '%s (where d^2y/dx^2 > 0)' % conv]])]
        for v in [-5, 6] + [(a + b) / 2 for a, b in zip(rt, rt[1:])]:
            assert (g(v) > 0) == eval(conv.replace('^', '**').replace('√3', '3**.5').replace('√2', '2**.5').replace('x', '(%s)' % v) if ' or ' not in conv else ' or '.join('(%s)' % c for c in conv.replace('√3', '3**.5').replace('√2', '2**.5').replace('x', '(%s)' % v).split(' or '))), (ytx, v)
        out.append(infl(q, parts, 'd^2y/dx^2 = 0 is not enough on its own. A point of inflection needs the second derivative to change sign, so test a value on each side or explain it from the graph of the quadratic on top.'))
    return out

fps = F.kind('1.7.0 First principles, second derivative', 'First principles', 'fb_fp_multiple', 1930, '2023 P1 Q12')
@F.fam
def f_fps():
    out = []
    for fn, k in [('sin', '2'), ('cos', '3'), ('sin', '4'), ('cos', '2')]:
        n = int(k); kx = '%sx' % k; kh = '%sh' % k
        near((getattr(math, fn)(n * 0.7 + n * 1e-6) - getattr(math, fn)(n * 0.7 - n * 1e-6)) / 2e-6, n * cos(n * .7) if fn == 'sin' else -n * sin(n * .7), 1e-6)
        ans = '%s cos %s' % (k, kx) if fn == 'sin' else '-%s sin %s' % (k, kx)
        idt = 'sin(A + B) ≡ sin A cos B + cos A sin B' if fn == 'sin' else 'cos(A + B) ≡ cos A cos B - sin A sin B'
        ex = 'sin %s cos %s + cos %s sin %s' % (kx, kh, kx, kh) if fn == 'sin' else 'cos %s cos %s - sin %s sin %s' % (kx, kh, kx, kh)
        a, b, sg = ('sin ' + kx, 'cos ' + kx, '+') if fn == 'sin' else ('cos ' + kx, 'sin ' + kx, '-')
        q = 'f(x) = %s %s\nwhere x is measured in radians.\nUse differentiation from first principles to show that\nf\'(x) = %s\nYou may use without proof the formula\n%s\nand that, as θ → 0\n(sin θ)/θ → 1  and  (cos θ - 1)/θ → 0' % (fn, kx, ans, idt)
        sch = [['B1', "f'(x) is the limit as h → 0 of (%s(%s(x + h)) - %s %s)/h" % (fn, k, fn, kx)], ['M1', 'expands: (%s - %s)/h' % (ex, a)], ['A1', 'groups as %s × ((cos %s - 1)/h) %s %s × ((sin %s)/h)' % (a, kh, sg, b, kh)],
               ['dM1', 'uses θ = %s, so (sin %s)/h = %s × (sin %s)/(%s) and (cos %s - 1)/h = %s × (cos %s - 1)/(%s)' % (kh, kh, k, kh, kh, kh, k, kh, kh)], ['A1*', 'as h → 0, %s → 0, so these tend to %s and 0, giving f\'(x) = %s with limit notation used correctly' % (kh, k, ans)]]
        out.append(fps(q, sch, 'The limits you are given have the same letter on top and underneath. Here the top has %s and the bottom has h, so multiply top and bottom by %s to match them. That is where the %s in the answer comes from.' % (kh, k, k)))
    return out

unk = F.kind('1.7.0 First principles, second derivative', 'Second derivative', 'fb_inflection_consts', 1790, '2021 Nov P2 Q5')
@F.fam
def f_unk():
    out = []
    for a, p, s, c in [(1, 2, 5, 3), (2, 1, 3, -4), (1, -1, 2, 6), (-1, 1, 4, 2), (2, -1, 1, 5)]:
        # f' = 3a(x - s)(x - (2p - s)) : inflection at p, stationary at s
        s2 = 2 * p - s; f1 = expand(3 * a * (x - s) * (x - s2)); f = expand(integrate(f1, x) + c); yp = f.subs(x, p); ys, ys2 = f.subs(x, s), f.subs(x, s2)
        b_, d_ = f.coeff(x, 2), f.coeff(x, 1); nat = 'minimum' if 6 * a * (s2 - p) > 0 else 'maximum'
        q = 'The curve C has equation\ny = %s + bx^2 + dx %s\nwhere b and d are constants.\nGiven that C has\n• a point of inflection where x = %d\n• a stationary point where x = %d' % (poly_txt([(a, 'x^3')]), sgnum(c), p, s)
        parts = [('find the value of b and the value of d.', [['M1', 'd^2y/dx^2 = %dx + 2b' % (6 * a)], ['A1', 'x = %d gives b = %s' % (p, fr(b_))], ['M1', 'dy/dx = %s + 2bx + d and uses dy/dx = 0 at x = %d' % (poly_txt([(3 * a, 'x^2')]), s)], ['A1', 'd = %s' % fr(d_)]]),
                 ('Find the coordinates of the other stationary point of C and determine its nature, giving a reason.', [['M1', 'solves %s = 0' % poly_txt([(3 * a, 'x^2'), (2 * b_, 'x'), (d_, '')])], ['A1', '(%s, %s)' % (fr(s2), fr(ys2))], ['A1', 'd^2y/dx^2 = %s when x = %s, which is %s 0, so it is a %s' % (fr(6 * a * s2 + 2 * b_), fr(s2), '>' if nat == 'minimum' else '<', nat)]]),
                 ('State the set of values of x for which C is concave.', [['B1ft', 'x %s %d' % ('<' if a > 0 else '>', p)]])]
        out.append(unk(q, parts, 'Each bullet gives one equation: the inflection uses the second derivative and the stationary point uses the first. For a cubic the two turning points are the same distance either side of the point of inflection, which is a quick check on part (b).'))
    return out

conv = F.kind('1.7.0 First principles, second derivative', 'Second derivative', 'fb_convex_ln', 1760, '2023 P2 Q1')
@F.fam
def f_conv():
    out = []
    for a, b in [(2, 16), (1, 18), (3, 24), (1, 8), (4, 32)]:
        X = sqrt(R_(b, 2 * a)); Xt = sd(X)
        # y = a x^2 + b ln x : y'' = 2a - b/x^2
        assert simplify(diff(a * x ** 2 + b * sp.log(x), x, 2).subs(x, X)) == 0
        q = 'The curve C has equation\ny = %s + %d ln x   x > 0' % (co1(a, 'x^2'), b)
        parts = [('Prove that C has no stationary points.', [['M1', 'dy/dx = %dx + %d/x' % (2 * a, b)], ['A1', 'as x > 0, both terms are positive, so dy/dx > 0 for all x and there are no stationary points']]),
                 ('Find the exact range of values of x for which C is concave.', [['M1', 'd^2y/dx^2 = %d - %d/x^2' % (2 * a, b)], ['dM1', 'd^2y/dx^2 < 0 gives x^2 < %s' % fr(R_(b, 2 * a))], ['A1', '0 < x < %s' % Xt]]),
                 ('Hence write down the exact coordinates of the point of inflection of C.', [['B1', 'x = %s' % Xt], ['B1ft', 'y = %s + %d ln %s, or equivalent' % (fr(a * X ** 2), b, Xt if '√' in Xt else Xt)]])]
        out.append(conv(q, parts, 'Remember x > 0 from the logarithm. It proves part (a) in one line, and it cuts the answer to part (b) down to 0 < x < %s.' % Xt))
    return out

# ================================================================ 1.8.5 Partial fractions in integration
pex = F.kind('1.8.5 Partial fractions in integration', 'Definite integrals and exact answers', 'fb_pf_exp', 1945, '2020 Nov P1 Q10')
@F.fam
def f_pex():
    out = []
    for c, a, top in [(2, 4, 6), (1, 3, 1), (3, 6, 3), (4, 4, 4), (2, 6, 4)]:
        # int_0^{ln a} top/(e^x + c) dx = int_1^a top/(u(u+c)) du = (top/c) ln( a(1+c)/(a+c) )
        cf = R_(top, c); arg = R_(a * (1 + c), a + c); near(quad(lambda v: top / (exp(v) + c), 0, log(a)), float(cf) * log(arg))
        lna = ('' if cf == 1 else fr(cf) + ' ') + ('ln(%s)' % fr(arg) if arg.q != 1 else 'ln %s' % fr(arg))
        q = NC + 'I = ∫_(0)^(ln %d) %d/(e^x + %d) dx' % (a, top, c)
        parts = [('Use the substitution u = e^x to show that\nI = ∫_(1)^(%d) %d/(u(u + %d)) du' % (a, top, c), [['B1', 'du/dx = e^x, so dx = du/u'], ['M1', 'replaces every x, including dx: %d/(u + %d) × 1/u' % (top, c)], ['A1*', 'limits x = 0 gives u = 1 and x = ln %d gives u = %d' % (a, a)]]),
                 ('Hence show that I = p ln q, where p is an integer and q is a rational number to be found.' if cf.q == 1 else 'Hence find the exact value of I, giving your answer in the form p ln q, where p and q are rational numbers.',
                  [['M1', '%d/(u(u + %d)) ≡ A/u + B/(u + %d)' % (top, c, c)], ['A1', 'A = %s and B = %s' % (fr(cf), fr(-cf))], ['M1', '%s ln u - %s ln(u + %d)' % (fr(cf), fr(cf), c)], ['dM1', 'uses the limits 1 and %d and the laws of logs' % a], ['A1', lna]])]
        out.append(pex(q, parts, 'dx is the easy thing to lose. It becomes du/u, and that extra u underneath is what makes partial fractions possible.'))
    return out

ptr = F.kind('1.8.5 Partial fractions in integration', 'Definite integrals and exact answers', 'fb_pf_trig', 1945, '2021 Nov P2 Q12')
@F.fam
def f_ptr():
    out = []
    for fn, lo, hi, lt, ht, a, c, k in [('sin', PI / 6, PI / 2, 'π/6', 'π/2', 1, 1, 1), ('cos', 0, PI / 3, '0', 'π/3', 1, 1, 1), ('sin', PI / 6, PI / 2, 'π/6', 'π/2', 1, 2, 6), ('cos', 0, PI / 3, '0', 'π/3', 1, 3, 3), ('sin', 0, PI / 2, '0', 'π/2', 2, 1, 1)]:
        # k*(d of fn)/( fn (fn + c) ) when a = 1 ; a = 2: 1/((sin + 1)(sin + 2))
        g = getattr(math, fn); h = cos if fn == 'sin' else sin; ot = 'cos x' if fn == 'sin' else 'sin x'; f_ = fn + ' x'
        u1, u2 = nsimplify(round(g(lo), 9)), nsimplify(round(g(hi), 9)); L_, U_ = min(u1, u2), max(u1, u2)
        if a == 1:
            val = R_(k, c); arg = (U_ / (U_ + c)) / (L_ / (L_ + c)); num = lambda v: k * h(v) / (g(v) * (g(v) + c)); den = '%s(%s + %d)' % (f_, f_, c); du = 'u(u + %d)' % c
            pf = '%s/u - %s/(u + %d)' % (fr(val), fr(val), c); Iu = '%sln u - %sln(u + %d)' % (('' if val == 1 else fr(val) + ' '), ('' if val == 1 else fr(val) + ' '), c)
        else:
            val = S(1); arg = ((U_ + 1) / (U_ + 2)) / ((L_ + 1) / (L_ + 2)); num = lambda v: h(v) / ((g(v) + 1) * (g(v) + 2)); den = '(%s + 1)(%s + 2)' % (f_, f_); du = '(u + 1)(u + 2)'; pf = '1/(u + 1) - 1/(u + 2)'; Iu = 'ln(u + 1) - ln(u + 2)'
        near(quad(num, lo, hi), float(val) * log(arg))
        top = ('' if k == 1 else '%d ' % k) + ot
        q = NC + 'Use the substitution u = %s to show that\n∫_(%s)^(%s) (%s)/(%s) dx = %sln k\nwhere k is a rational number to be found.' % (f_, lt, ht, top, den, '' if val == 1 else fr(val) + ' ')
        sch = [['B1', 'du/dx = %s' % ('cos x' if fn == 'sin' else '-sin x')], ['M1', 'writes the integral in terms of u only: %s∫ %d/(%s) du' % ('' if fn == 'sin' else '-', k, du)], ['B1', 'new limits u = %s and u = %s' % (fr(u1), fr(u2))], ['M1', 'splits into partial fractions'], ['A1', pf], ['dM1', 'integrates to %s and uses the u limits' % Iu], ['A1', '%s%s, so k = %s' % ('' if val == 1 else fr(val) + ' ', 'ln(%s)' % fr(arg) if arg.q != 1 else 'ln %s' % fr(arg), fr(arg))]]
        out.append(ptr(q, sch, 'The substitution removes the trig completely, because %s dx becomes %sdu. What is left is an ordinary partial fractions integral. %s' % (ot, '' if fn == 'sin' else '-', 'The minus sign from du swaps the limits round.' if fn == 'cos' else 'Change the limits at the same time.')))
    return out

pin = F.kind('1.8.5 Partial fractions in integration', 'Definite integrals and exact answers', 'fb_pf_indep', 1935, '2018 P1 Q7')
@F.fam
def f_pin():
    out = []
    for p, q_, m in [(5, 2, 3), (4, 3, 2), (7, 1, 3), (1, 4, 2), (5, 3, 5)]:
        # f = (p x + q k)/(x (x + k)) = q/x + (p - q)/(x + k); int_k^{mk} = q ln m + (p - q) ln((m+1)/2)
        for kk in (1.3, 4.0): near(quad(lambda v: (p * v + q_ * kk) / (v * (v + kk)), kk, m * kk), q_ * log(m) + (p - q_) * log((m + 1) / 2))
        arg = R_(m) ** q_ * R_(m + 1, 2) ** (p - q_); r = R_(m + 1, 2)
        q = NC + 'f(x) = (%s + %sk)/(x(x + k))   x > 0\nwhere k is a positive constant.' % (co1(p, 'x'), '' if q_ == 1 else q_)
        B_ = p - q_; bs = ('+ %s' if B_ > 0 else '- %s') % ('' if abs(B_) == 1 else '%d ' % abs(B_))
        lnt = '%sln %d %sln%s' % ('' if q_ == 1 else '%d ' % q_, m, bs, ' %s' % fr(r) if r.q == 1 else '(%s)' % fr(r))
        parts = [('Express f(x) in partial fractions.', [['M1', 'f(x) ≡ A/x + B/(x + k), so %s + %sk ≡ A(x + k) + Bx' % (co1(p, 'x'), '' if q_ == 1 else q_)], ['A1', 'A = %d or B = %d' % (q_, B_)], ['A1', '%d/x %s %d/(x + k)' % (q_, '+' if B_ > 0 else '-', abs(B_))]]),
                 ('Show that\n∫_(k)^(%dk) f(x) dx\nis independent of k, giving its value in the form ln c, where c is a rational number.' % m,
                  [['M1', 'integrates to %sln x %sln(x + k)' % ('' if q_ == 1 else '%d ' % q_, bs)], ['A1ft', 'uses the limits: (%sln %dk %sln %dk) - (%sln k %sln 2k)' % ('' if q_ == 1 else '%d ' % q_, m, bs, m + 1, '' if q_ == 1 else '%d ' % q_, bs)], ['dM1', 'combines with the laws of logs so that every k cancels: %s' % lnt], ['A1', 'ln%s, which does not contain k, so the integral is independent of k' % (' %s' % fr(arg) if arg.q == 1 else '(%s)' % fr(arg))]])]
        out.append(pin(q, parts, 'Treat k as a number in the partial fractions. After the limits go in, each logarithm is of a multiple of k, and subtracting logs divides one multiple by the other, so k has to cancel.'))
    return out

# ================================================================ 1.4.4 Geometric series
gt = F.kind('1.4.4 Geometric series', 'Sum to infinity', 'fb_gp_trig', 1940, '2022 P2 Q15')
@F.fam
def f_gt():
    out = []
    # series 1 + r + r^2 ..., r = cos 2θ: S = (1/2)cosec^2 θ ; r = -cos 2θ: (1/2) sec^2 θ ; r = sin^2 θ: sec^2 θ ; r = cos^2 θ : cosec^2 θ; r = -tan^2 θ (|tan|<1): cos^2 θ
    D = [('cos 2θ', '0 < θ < π/2', '(1/2) cosec^2 θ', lambda t: cos(2 * t), lambda t: .5 / sin(t) ** 2, 2, [PI / 6], ['π/6'], [['M1', 'S = 1/(1 - cos 2θ)'], ['M1', 'uses cos 2θ = 1 - 2 sin^2 θ, so S = 1/(2 sin^2 θ)'], ['A1*', '(1/2) cosec^2 θ']], 'sin^2 θ = 1/4', '-1 < cos 2θ < 1 for 0 < θ < π/2'),
         ('-cos 2θ', '0 < θ < π/2', '(1/2) sec^2 θ', lambda t: -cos(2 * t), lambda t: .5 / cos(t) ** 2, R_(2, 3), [PI / 6], ['π/6'], [['M1', 'S = 1/(1 + cos 2θ)'], ['M1', 'uses cos 2θ = 2 cos^2 θ - 1, so S = 1/(2 cos^2 θ)'], ['A1*', '(1/2) sec^2 θ']], 'cos^2 θ = 3/4', '-1 < -cos 2θ < 1 for 0 < θ < π/2'),
         ('sin^2 θ', '0 < θ < π/2', 'sec^2 θ', lambda t: sin(t) ** 2, lambda t: 1 / cos(t) ** 2, 4, [PI / 3], ['π/3'], [['M1', 'S = 1/(1 - sin^2 θ)'], ['M1', 'uses 1 - sin^2 θ = cos^2 θ'], ['A1*', 'sec^2 θ']], 'cos^2 θ = 1/4', '0 < sin^2 θ < 1 for 0 < θ < π/2'),
         ('-tan^2 θ', '0 < θ < π/4', 'cos^2 θ', lambda t: -tan(t) ** 2, lambda t: cos(t) ** 2, R_(3, 4), [PI / 6], ['π/6'], [['M1', 'S = 1/(1 + tan^2 θ)'], ['M1', 'uses 1 + tan^2 θ = sec^2 θ'], ['A1*', 'cos^2 θ']], 'cos^2 θ = 3/4', '0 < tan^2 θ < 1 for 0 < θ < π/4'),
         ('sin 2θ', '0 < θ < π/4', '1/((cos θ - sin θ)^2)', lambda t: sin(2 * t), lambda t: 1 / (cos(t) - sin(t)) ** 2, 2, [PI / 12], ['π/12'], [['M1', 'S = 1/(1 - sin 2θ)'], ['M1', 'uses 1 = sin^2 θ + cos^2 θ and sin 2θ = 2 sin θ cos θ'], ['A1*', '1/((cos θ - sin θ)^2)']], 'sin 2θ = 1/2', '0 < sin 2θ < 1 for 0 < θ < π/4')]
    for r, rg, st, rf, sf_, v, sol, stx, pr, ln, why in D:
        hi = PI / 2 if '/2' in rg else PI / 4
        same(roots_of(lambda t: 1 / (1 - rf(t)) - float(v), 0, hi), sol, 1e-6); near(1 / (1 - rf(.4)), sf_(.4))
        rv = nsimplify(round(rf(sol[0]), 9)); tail = rv ** 3 / (1 - rv)
        q = 'A geometric series has first term 1 and common ratio %s, where %s' % (r, rg)
        parts = [('Explain why the series is convergent.', [['B1', '%s, so |r| < 1' % why]]),
                 ('Show that the sum to infinity of the series is\n%s' % st, pr),
                 ('Given that the sum to infinity of the series is %s, find the exact value of θ.' % fr(v), [['M1', 'sets %s = %s to reach %s' % (st if '1/((' not in st else '1/(1 - sin 2θ)', fr(v), ln)], ['A1', 'θ = %s, the only value in the range' % stx[0]]]),
                 ('For this value of θ, find the exact difference between the sum to infinity and the sum of the first 3 terms.', [['M1', 'the difference is the sum to infinity from the 4th term: r^3/(1 - r) with r = %s' % fr(rv)], ['A1', fr(tail)]])]
        out.append(gt(q, parts, 'The common ratio is a trig expression but the formula does not change. Put it in 1/(1 - r) and use an identity to simplify. The last part is quickest as a new series that starts at the 4th term.'))
    return out

gs = F.kind('1.4.4 Geometric series', 'Sum to infinity', 'fb_gp_squares', 1935, 'Spec 4.5 (sum to infinity, two linked series; layout of 2023 P1 Q9)')
@F.fam
def f_gs():
    out = []
    for S_, r in [(12, R_(1, 2)), (20, R_(1, 4)), (8, R_(-1, 2)), (10, R_(3, 5)), (15, R_(2, 3)), (9, R_(1, 3))]:
        a = S_ * (1 - r); Q = a * a / (1 - r * r); near(sum(float(a * r ** i) ** 2 for i in range(200)), Q)
        rat = Q / S_ ** 2; s5 = a * (1 - r ** 4) / (1 - r)
        q = 'The terms of a convergent geometric series are\na + ar + ar^2 + ar^3 + ...\nThe sum to infinity of the series is %d\nA second series is made by squaring each term of the first series.\nThe sum to infinity of the second series is %s' % (S_, fr(Q))
        parts = [('Show that\n(1 - r)/(1 + r) = %s' % fr(rat), [['B1', 'a/(1 - r) = %d' % S_], ['M1', 'the second series is geometric with first term a^2 and common ratio r^2: a^2/(1 - r^2) = %s' % fr(Q)], ['dM1', 'substitutes a = %d(1 - r) and uses 1 - r^2 = (1 - r)(1 + r)' % S_], ['A1*', '(%d(1 - r))/(1 + r) = %s, which gives the result' % (S_ * S_, fr(Q))]]),
                 ('Find the value of r and the value of a.', [['M1', 'solves the linear equation from part (a)'], ['A1', 'r = %s' % fr(r)], ['A1', 'a = %s' % fr(a)]]),
                 ('Find the sum of the first 4 terms of the first series, giving your answer as an exact fraction or integer.', [['M1', '%s(1 - (%s)^4)/(1 - %s)' % (pfr(a), fr(r), pfr(r))], ['A1', fr(s5)]])]
        out.append(gs(q, parts, 'Squaring every term squares the first term and the common ratio, so the second series is geometric too. The difference of two squares then lets a factor of (1 - r) cancel.'))
    return out

# ================================================================ 1.7.3 Chain, product, quotient
ded = F.kind('1.7.3 Chain, product, quotient', 'Mixed and proving', 'fb_deduce_ineq', 1945, '2021 Nov P1 Q14')
@F.fam
def f_ded():
    out = []
    D = [('(ln x)/x', lambda v: log(v) / v, 'x > 0', '(1 - ln x)/(x^2)', 'x = e', math.e, '1/e', 'e^x ≥ x^e', 'for all x > 0', [['M1', 'the maximum gives (ln x)/x ≤ 1/e, so e ln x ≤ x (x > 0)'], ['A1', 'ln(x^e) ≤ x, so x^e ≤ e^x']], 'quotient rule', lambda v: exp(v) >= v ** math.e - 1e-9),
         ('(ln x)/(x^2)', lambda v: log(v) / v ** 2, 'x > 0', '(1 - 2 ln x)/(x^3)', 'x = √e', math.sqrt(math.e), '1/(2e)', 'e^(x^2) ≥ x^(2e)', 'for all x > 0', [['M1', 'the maximum gives (ln x)/(x^2) ≤ 1/(2e), so 2e ln x ≤ x^2'], ['A1', 'ln(x^(2e)) ≤ x^2, so x^(2e) ≤ e^(x^2)']], 'quotient rule', lambda v: exp(v * v) >= v ** (2 * math.e) - 1e-9),
         ('xe^(-x)', lambda v: v * exp(-v), 'x ∈ ℝ', '(1 - x)e^(-x)', 'x = 1', 1, '1/e', 'e^x ≥ ex', 'for all x ∈ ℝ', [['M1', 'the maximum gives xe^(-x) ≤ e^(-1)'], ['A1', 'multiplies by e × e^x, which is positive: ex ≤ e^x']], 'product rule', lambda v: exp(v) >= math.e * v - 1e-9),
         ('x^2e^(-x)', lambda v: v * v * exp(-v), 'x > 0', '(2x - x^2)e^(-x)', 'x = 2', 2, '4/(e^2)', '4e^x ≥ e^2x^2', 'for all x > 0', [['M1', 'the maximum gives x^2e^(-x) ≤ 4e^(-2)'], ['A1', 'multiplies by e^2 × e^x, which is positive: e^2x^2 ≤ 4e^x']], 'product rule', lambda v: 4 * exp(v) >= math.e ** 2 * v * v - 1e-9),
         ('x - ln x', lambda v: -(v - log(v)), 'x > 0', '1 - 1/x', 'x = 1', 1, '1', 'e^(x - 1) ≥ x', 'for all x > 0', [['M1', 'the minimum gives x - ln x ≥ 1, so ln x ≤ x - 1'], ['A1', 'x ≤ e^(x - 1), because e^x is an increasing function']], 'derivative of ln x', lambda v: exp(v - 1) >= v - 1e-9)]
    for tx, f, dom, d, xs, xv, m, inq, qual, pr, rule, chk in D:
        for i in range(1, 400): assert f(i / 40) <= f(xv) + 1e-12 and chk(i / 40)
        mn = tx == 'x - ln x'
        q = NC + 'f(x) = %s   %s' % (tx, dom)
        parts = [("Show that f'(x) = %s" % d, [['M1', 'uses the %s' % rule], ['A1*', '%s with no errors seen' % d]]),
                 ('Hence find the exact coordinates of the stationary point of the curve with equation y = f(x) and prove that it is a %s.' % ('minimum' if mn else 'maximum') if tx != 'x^2e^(-x)' else 'Hence find the exact coordinates of the stationary point of the curve with equation y = f(x), for x > 0, and prove that it is a maximum.',
                  [['M1', "f'(x) = 0 gives %s" % xs], ['A1', '(%s, %s)' % (xs[4:], m)], ['B1', "f'(x) is %s for x just less than %s and %s for x just greater, so it is a %s (or uses f''(x))" % (('negative', xs[4:], 'positive', 'minimum') if mn else ('positive', xs[4:], 'negative', 'maximum'))]]),
                 ('Hence prove that\n%s   %s' % (inq, qual), pr)]
        out.append(ded(q, parts, 'Part (c) is not a new question. The %s value from part (b) is an inequality that is true for every x in the domain, so write it down and rearrange it, taking care that anything you multiply by is positive.' % ('least' if mn else 'greatest')))
    return out

rng = F.kind('1.7.3 Chain, product, quotient', 'Quotient rule', 'fb_quot_range', 1930, '2020 Nov P1 Q9')
@F.fam
def f_rng():
    out = []
    for a, b in [(4, 3), (12, 5), (8, 6), (24, 7), (8, 15), (12, -5)]:
        h = math.isqrt(a * a + b * b); hi, lo = R_(b + h, 2), R_(b - h, 2)
        # stationary x: a x^2 + 2b x - a = 0
        rt = sorted([R_(-b + h, a), R_(-b - h, a)]); f = lambda v: (a * v + b) / (v * v + 1)
        same([f(float(r)) for r in rt], [hi, lo]); g = sp.gcd(sp.gcd(a, 2 * b), a)
        qd = poly_txt([(a / g, 'x^2'), (2 * b / g, 'x'), (-a / g, '')])
        ft = '(%dx %s)/(x^2 + 1)' % (a, sgnum(b)); dt = '(%s)/((x^2 + 1)^2)' % poly_txt([(-a, 'x^2'), (-2 * b, 'x'), (a, '')])
        q = NC + 'f(x) = %s   x ∈ ℝ' % ft
        parts = [("Show that f'(x) = %s" % dt, [['M1', 'quotient rule: (%d(x^2 + 1) - 2x(%dx %s))/((x^2 + 1)^2)' % (a, a, sgnum(b))], ['A1*', 'expands and collects to %s with no errors seen' % dt]]),
                 ('Hence find the range of f.', [['M1', "f'(x) = 0 gives %s = 0" % qd], ['A1', 'x = %s and x = %s' % (fr(rt[0]), fr(rt[1]))], ['M1', 'finds f at both values: %s and %s' % (fr(nsimplify(f(rt[0]))), fr(nsimplify(f(rt[1]))))], ['A1', '%s ≤ f(x) ≤ %s, since f(x) → 0 as x → ±∞ so these are the least and greatest values' % (fr(lo), fr(hi))]]),
                 ('State the values of the constant k for which the equation f(x) = k has exactly one real root.', [['B1ft', 'k = %s or k = %s' % (fr(lo), fr(hi))], ['B1', 'k = 0']])]
        # exactly one root: at the two turning values and k = 0
        for kv, n in [(float(hi) - .01, 2), (.3 * float(hi), 2), (.3 * float(lo), 2)]: assert len(roots_of(lambda v: kv * v * v - a * v + kv - b, -900, 900, 90000)) == n, (a, b, kv)
        out.append(rng(q, parts, 'The two turning points give the greatest and least values only because the curve goes back towards 0 on both sides, so say that. For part (c), sketch it: a horizontal line touches the curve at the top and the bottom, and y = 0 crosses it once.'))
    return out

# ================================================================ 1.1.0 Methods of proof
prf = F.kind('1.1.0 Methods of proof', 'Proof by contradiction', 'fb_proof_hard', 1940, '2024 P1 Q15')
@F.fam
def f_prf():
    assert all((a * a - b * b) % 4 != 2 for a in range(60) for b in range(60)); assert all(a * a % 3 != 2 for a in range(99)); assert all((p * p - 1) % 24 == 0 for p in sp.primerange(5, 500))
    for a in range(1, 20, 2):
        for b in range(1, 20, 2):
            for c in range(1, 20, 2): d = b * b - 4 * a * c; assert d < 0 or math.isqrt(d) ** 2 != d
    D = [('Prove by contradiction that no integer of the form 4k + 2, where k is an integer, can be written as the difference of two square numbers.',
          [['B1', 'assumes there are integers a and b with a^2 - b^2 = 4k + 2'], ['M1', 'writes (a - b)(a + b) = 4k + 2 = 2(2k + 1), which is even but not a multiple of 4'], ['M1', 'considers a - b and a + b: they differ by 2b, so they are both odd or both even'], ['A1', 'both odd gives an odd product, and both even gives a product that is a multiple of 4'], ['A1', 'neither is possible, which is a contradiction, so no integer of the form 4k + 2 is the difference of two squares']],
          'Factorise the difference of two squares first. The useful fact is that a - b and a + b are always both odd or both even.', None),
         ('Prove by contradiction that, if a, b and c are all odd integers, the equation\nax^2 + bx + c = 0\nhas no rational roots.',
          [['B1', 'assumes there is a rational root x = p/q, where p and q are integers with no common factor'], ['M1', 'substitutes and multiplies by q^2: ap^2 + bpq + cq^2 = 0'], ['M1', 'considers whether p and q are odd or even, using that they cannot both be even'], ['A1', 'both odd gives odd + odd + odd = odd, and one odd and one even gives exactly one odd term, so the sum is odd'], ['A1', '0 is even, so this is a contradiction and the equation has no rational roots']],
          'Clear the fractions, then count odd terms. In each case the left-hand side is odd and cannot equal 0. The case where both are even is ruled out by choosing p/q in its lowest terms.', None),
         ('(a) Prove that, for all integers n, n^2 is either a multiple of 3 or 1 more than a multiple of 3.\n(b) Hence prove by contradiction that there are no integers m and n for which\nm^2 = 3n + 2', None, 'Every integer is 3k, 3k + 1 or 3k + 2, so there are only three cases to square. Part (b) is then two lines, as long as you use the word "Assume" and name the contradiction.',
          [('Prove that, for all integers n, n^2 is either a multiple of 3 or 1 more than a multiple of 3.', [['M1', 'uses the cases n = 3k, n = 3k + 1 and n = 3k + 2 (or 3k ± 1)'], ['A1', '(3k)^2 = 3(3k^2) and (3k + 1)^2 = 3(3k^2 + 2k) + 1'], ['A1', '(3k + 2)^2 = 3(3k^2 + 4k + 1) + 1, and concludes for all integers n']]), ('Hence prove by contradiction that there are no integers m and n for which\nm^2 = 3n + 2', [['M1', 'assumes such integers exist, so m^2 is 2 more than a multiple of 3'], ['A1', 'part (a) says a square is never 2 more than a multiple of 3, which is a contradiction, so there are no such integers']])]),
         ('It is given that p is a prime number and p > 3', None, 'In part (b) you need both facts at once: one of three consecutive integers is a multiple of 3, and it cannot be p. The two even numbers either side of p give 2 × 4.',
          [('Explain why p can be written in the form 6k + 1 or 6k - 1, where k is a positive integer.', [['M1', 'considers the remainders when p is divided by 6'], ['A1', '6k, 6k + 2 and 6k + 4 are even and 6k + 3 is a multiple of 3, so none of these is a prime greater than 3, leaving 6k + 1 and 6k + 5, which has the form 6k - 1']]), ('Hence prove that p^2 - 1 is always a multiple of 24.', [['M1', 'p^2 - 1 = (6k ± 1)^2 - 1 = 36k^2 ± 12k'], ['A1', '12k(3k ± 1)'], ['A1', 'k and 3k ± 1 cannot both be odd, so k(3k ± 1) is even and p^2 - 1 is a multiple of 24']])]),
         ('A student is asked to prove that there are no positive integers a and b such that\na^2 - b^2 = 1', None, 'Two positive integers with a product of 1 must both be 1. In part (b) list the factor pairs of the number and use the same argument on each one.',
          [('Use proof by contradiction to complete the proof.', [['B1', 'assumes there are positive integers a and b with a^2 - b^2 = 1'], ['M1', '(a - b)(a + b) = 1, and both factors are integers, so a - b = 1 and a + b = 1 (a + b is positive)'], ['A1', 'this gives b = 0, which is not positive, so this is a contradiction and there are no such integers']]), ('Find all the positive integers a and b such that\na^2 - b^2 = 15', [['M1', 'uses the factor pairs 1 × 15 and 3 × 5 for a - b and a + b'], ['A1', 'a = 8 and b = 7'], ['A1', 'a = 4 and b = 1, and no others']])])]
    return [prf(q if pp is None or not q.startswith('(a)') else 'In this question you should make your reasoning clear.', pp or sc, ex) for q, sc, ex, pp in D]

# ================================================================ 1.2.6 Graphs of functions
mq = F.kind('1.2.6 Graphs of functions', 'Modulus graphs', 'fb_mod_quadratic', 1935, '2026 P1 Q12')
@F.fam
def f_mq():
    out = []
    for a, k in [(3, 14), (2, 12), (4, 23), (5, 34), (3, 21)]:
        s2 = k - 2 * a + 1; s = math.isqrt(s2); assert s * s == s2 and k > a * a
        r2 = -1 + sqrt(1 + 2 * a + k); same(roots_of(lambda v: abs(2 * v - 2 * a) - (k - v * v), -20, 20), [1 - s, r2])
        q = NC + 'The curve C has equation y = k - x^2, where k is a constant.\nThe graph G has equation y = |2x - %d|' % (2 * a)
        parts = [('Sketch G, stating the coordinates of the points where G meets the coordinate axes.', [['B1', 'V shape with its vertex on the positive x-axis'], ['B1', '(%d, 0) and (0, %d)' % (a, 2 * a)]]),
                 ('Given that C and G have no points in common, find the range of possible values of k.', [['M1', 'C is below G and would touch the left-hand branch first: %d - 2x = k - x^2' % (2 * a)], ['A1', 'x^2 - 2x + %d - k = 0' % (2 * a)], ['M1', 'uses b^2 - 4ac < 0: 4 - 4(%d - k) < 0' % (2 * a)], ['A1', 'k < %d' % (2 * a - 1)]]),
                 ('Given instead that k = %d, find the exact x coordinates of the points where C and G meet.' % k, [['M1', 'left-hand branch: x^2 - 2x - %d = 0, so x = %d or x = %d' % (k - 2 * a, 1 - s, 1 + s)], ['A1', 'x = %d only, as x = %d is %s the vertex at x = %d' % (1 - s, 1 + s, 'not to the left of', a)], ['M1', 'right-hand branch: 2x - %d = %d - x^2, so x^2 + 2x - %d = 0' % (2 * a, k, k + 2 * a)], ['A1', 'x = %s only, as the other root is negative' % sd(r2)]])]
        assert 1 + s >= a
        out.append(mq(q, parts, 'Each branch of the V has its own equation and its own range of x. Solve both quadratics, then throw away any root that is on the wrong side of x = %d.' % a))
    return out
