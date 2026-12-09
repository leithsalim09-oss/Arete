"""More kinds of question for the December 2026 assessment topics: chain, product and quotient rule (1.7.3),
implicit differentiation (1.7.4), binomial expansion (1.4.0, 1.4.6), sequences and series (1.4.1 to 1.4.5)
and integration by substitution (1.8.4). Each template is a different kind of question, rated in RATE
(same scale as ratings.py), so papers at each grade get different questions, not the same ones with new numbers."""
from core import *
import math
R = lambda rng, a, b, ex=(): rng.choice([v for v in range(a, b + 1) if v not in ex])
F = fmt
def sgn(v): return ('+ ' + F(v)) if v >= 0 else ('- ' + F(-v))
def same(a, b, var=x, pts=(0.3, 0.7, 1.3)):
    """numeric check that two expressions agree"""
    for p in pts:
        va, vb = complex(N(a.subs(var, p))), complex(N(b.subs(var, p)))
        if abs(va - vb) > 1e-7 * max(1, abs(va)): return False
    return True
def line(m, X, Y):
    """y = mx + c through (X, Y), as text"""
    return 'y = ' + F(nsimplify(expand(m * (x - X) + Y)))
def abc(m, X, Y):
    """ax + by + c = 0 with integer coefficients through (X, Y) with gradient m"""
    m = nsimplify(m); e = expand((y - Y) * fraction(m)[1] - fraction(m)[0] * (x - X))
    co = [e.coeff(x), e.coeff(y), e.subs({x: 0, y: 0})]
    if co[0] < 0 or (co[0] == 0 and co[1] < 0): e = -e
    return F(e) + ' = 0'

RATE = {}
def rated(r):
    """records the template's rating: rated(1550) above a template whose label is its band"""
    def wrap(f):
        f._r = r; return f
    return wrap

# ---------- 1.7.3 Chain, product, quotient ----------
D3 = '1.7.3 Chain, product, quotient'

@rated(1400)
def chain_tangent(rng):
    a, b = R(rng, 2, 4), R(rng, -5, 5, (0,)); n_ = rng.choice([3, 4, -1, -2]); X = R(rng, -1, 2)
    if a * X + b == 0: return None
    f = (a * x + b) ** n_
    g = diff(f, x).subs(x, X); Y = f.subs(x, X)
    return Q(D3, 'Chain rule', 'standard', 'The curve C has equation y = %s.\nFind an equation of the tangent to C at the point where x = %d, giving your answer in the form y = mx + c.' % (F(f), X),
             scheme=[['M1', 'chain rule: dy/dx = %s' % F(factor(diff(f, x)))], ['A1', 'gradient at x = %d is %s' % (X, F(g))], ['M1', 'y - %s = %s(x - %d)' % (F(Y), F(g), X)], ['A1', line(g, X, Y)]],
             expl='Differentiate with the chain rule, then use y - y1 = m(x - x1).')

@rated(1350)
def chain_root_grad(rng):
    a, b = R(rng, 1, 4), R(rng, 1, 9); X = R(rng, 1, 4)
    v = a * X * X + b
    if not sqrt(v).is_rational: return None
    f = sqrt(a * x ** 2 + b); g = diff(f, x).subs(x, X)
    return Q(D3, 'Chain rule', 'standard', NC + 'Given that y = %s, find the exact value of dy/dx when x = %d.' % (F(f), X),
             scheme=[['M1', 'writes y = (%s)^(1/2) and uses the chain rule' % F(a * x ** 2 + b)], ['A1', 'dy/dx = %s' % F(diff(f, x))], ['A1', F(g)]],
             expl='The derivative of the inside multiplies the derivative of the outside.')

@rated(1650)
def product_stat_exp(rng):
    r1, r2 = sorted(rng.sample(range(-5, 4), 2))
    p_ = -(r1 + r2) - 2; q_ = r1 * r2 - p_
    f = (x ** 2 + p_ * x + q_) * exp(x)
    d = diff(f, x)
    if not same(d, exp(x) * (x - r1) * (x - r2)): return None
    pts = ['(%d, %s)' % (r, F(simplify(f.subs(x, r)))) for r in (r1, r2)]
    nat = ['maximum' if diff(f, x, 2).subs(x, r) < 0 else 'minimum' for r in (r1, r2)]
    return Q(D3, 'Product rule', 'hard', 'The curve C has equation y = (%s)e^x.' % F(x ** 2 + p_ * x + q_), parts=[
        ('Show that dy/dx = (%s)e^x' % F(expand((x - r1) * (x - r2))), [['M1', 'product rule with u = %s, v = e^x: (%s)e^x + (%s)e^x' % (F(x ** 2 + p_ * x + q_), F(2 * x + p_), F(x ** 2 + p_ * x + q_))], ['A1', 'e^x(%s) correct and collected' % F(expand(x ** 2 + p_ * x + q_ + 2 * x + p_))], ['A1', '= (%s)e^x, cso (factorises the quadratic)' % F(expand((x - r1) * (x - r2)))]]),
        ('Find the exact coordinates of the stationary points of C and determine their nature.', [['M1', 'e^x > 0 so %s = 0' % F(expand((x - r1) * (x - r2)))], ['A1', ' and '.join(pts)], ['M1', 'd^2y/dx^2 = (%s)e^x, sign found at x = %d and x = %d (or sign of dy/dx either side)' % (F(expand(simplify(diff(f, x, 2) / exp(x)))), r1, r2)], ['A1', '%s is a %s, %s is a %s' % (pts[0], nat[0], pts[1], nat[1])]])],
        expl='e^x is never zero, so only the quadratic factor can be zero.')

@rated(1550)
def quotient_trig(rng):
    a, b = R(rng, 1, 4), R(rng, 2, 4)
    f = a * sin(x) / (b + cos(x))
    d = a * (b * cos(x) + 1) / (b + cos(x)) ** 2
    if not same(diff(f, x), d): return None
    X = rng.choice([pi / 3, pi / 2, pi / 6, 2 * pi / 3])
    g = nsimplify(radsimp(simplify(d.subs(x, X))))
    if g == 0: return None
    return Q(D3, 'Quotient rule', 'standard', 'f(x) = %s' % F(f), parts=[
        ('Show that f\'(x) = %s(%s)/(%s)^2' % ('' if a == 1 else a, F(b * cos(x) + 1), F(b + cos(x))), [['M1', 'quotient rule: ((%s)(%s) - (%s)(-sin x))/(%s)^2' % (F(b + cos(x)), F(a * cos(x)), F(a * sin(x)), F(b + cos(x)))], ['A1', 'numerator %s' % F(expand(a * cos(x) * (b + cos(x)) + a * sin(x) ** 2))], ['A1', 'uses sin^2 x + cos^2 x = 1: %s(%s), cso' % ('' if a == 1 else a, F(b * cos(x) + 1))]]),
        ('Find the exact value of f\'(%s).' % F(X), [['M1', 'cos(%s) = %s, so f\'(%s) = %s(%s)/(%s)^2' % (F(X), F(cos(X)), F(X), '' if a == 1 else a, F(b * cos(X) + 1), F(b + cos(X)))], ['A1', F(g) + ' oe']])],
        expl='Use sin^2 x + cos^2 x = 1 to tidy the numerator.')

@rated(1500)
def chain_exp_trig(rng):
    a, k = R(rng, 1, 3), R(rng, 1, 3)
    kind = rng.choice(['esin', 'lncos', 'ecos'])
    if kind == 'esin': f = a * exp(sin(k * x)); X = pi / k
    elif kind == 'ecos': f = a * exp(cos(k * x)); X = pi / (2 * k)
    else: f = log(a + cos(k * x)); X = pi / (2 * k)
    g = simplify(diff(f, x).subs(x, X)); Y = simplify(f.subs(x, X))
    inner = {'esin': sin(k * x), 'ecos': cos(k * x), 'lncos': a + cos(k * x)}[kind]
    return Q(D3, 'Chain rule', 'standard', 'The curve C has equation y = %s.\nFind an equation of the tangent to C at the point where x = %s.' % (F(f), F(X)),
             scheme=[['M1', 'chain rule: d/dx(%s) = %s, used as a factor' % (F(inner), F(diff(inner, x)))], ['A1', 'dy/dx = ' + F(diff(f, x))], ['M1', 'gradient %s at the point (%s, %s)' % (F(g), F(X), F(Y))], ['A1', line(g, X, Y)]])

@rated(1700)
def product_normal(rng):
    n_ = R(rng, 1, 3)
    f = x ** n_ * log(x); X = E
    g = simplify(diff(f, x).subs(x, X)); Y = simplify(f.subs(x, X)); m = -1 / g
    mt = {1: '-x/2', 2: '-x/(3e)', 3: '-x/(4e^2)'}[n_]; ct = {1: '3e/2', 2: 'e^2 + 1/3', 3: 'e^3 + 1/(4e)'}[n_]
    assert abs(N(Y - m * X) - N(sympify(ct.replace('e', 'E').replace('^', '**').replace('3E', '3*E').replace('(4E', '(4*E').replace('(3E', '(3*E')))) < 1e-9
    return Q(D3, 'Product rule', 'hard', 'The curve C has equation y = %s, x > 0.\nThe point P on C has x-coordinate e.\nFind an equation of the normal to C at P, giving your answer in the form y = mx + c, where m and c are exact.' % F(f),
             scheme=[['M1', 'product rule: %s ln x + %s(1/x)' % (F(diff(x ** n_, x)), F(x ** n_))], ['A1', 'dy/dx = ' + F(expand(diff(f, x)))], ['B1', 'P = (e, %s)' % F(Y)], ['M1', 'gradient of tangent %s, so normal gradient -1/(%s)' % (F(g), F(g))], ['A1', 'y = %s + %s' % (mt, ct)]],
             expl='ln e = 1, and the normal gradient is -1 over the tangent gradient.')

@rated(1750)
def quotient_decreasing(rng):
    b = R(rng, -3, 3, (0,)); d = R(rng, 1, 4)
    r1, r2 = b - d, b + d; a = -(r1 * r2)  # x^2 - 2bx - a = (x - r1)(x - r2)
    if a + b * b == 0: return None
    f = (x ** 2 + a) / (x - b)
    if not same(diff(f, x), (x - r1) * (x - r2) / (x - b) ** 2, pts=(b + 0.3, b - 1.7, b + 2.9)): return None
    return Q(D3, 'Quotient rule', 'exam', 'f(x) = %s, x != %d' % (F(f), b), parts=[
        ('Show that f\'(x) = (%s)/(%s)^2' % (F(expand((x - r1) * (x - r2))), F(x - b)), [['M1', 'quotient rule: ((%s)(2x) - (%s)(1))/(%s)^2' % (F(x - b), F(x ** 2 + a), F(x - b))], ['A1', '(2x(%s) - (%s))/(%s)^2' % (F(x - b), F(x ** 2 + a), F(x - b))], ['A1', 'numerator %s - (%s) = %s, cso' % (F(expand(2 * x * (x - b))), F(x ** 2 + a), F(expand((x - r1) * (x - r2))))]]),
        ('Find the set of values of x for which f is decreasing.', [['M1', 'f\'(x) < 0: (%s) < 0, with (%s)^2 > 0' % (F(expand((x - r1) * (x - r2))), F(x - b))], ['A1', '%d < x < %d'% (r1, r2)], ['A1', 'excluding x = %d: {x: %d < x < %d} u {x: %d < x < %d}' % (b, r1, b, b, r2)]])],
        expl='The denominator is squared so it never changes the sign, but f is not defined at x = %d.' % b)

@rated(1500)
def chain_param_rate(rng):
    a, b = R(rng, 2, 4), R(rng, 1, 5); n_ = rng.choice([-1, -2, 3]); T_ = R(rng, 1, 3); c = R(rng, 1, 4)
    yx = (a * x - b) ** n_; xt = t ** 2 + c
    X = xt.subs(t, T_)
    if a * X - b == 0: return None
    v = diff(yx, x).subs(x, X) * diff(xt, t).subs(t, T_)
    return Q(D3, 'Chain rule', 'standard', 'y = %s and x = %s.\nFind the exact value of dy/dt when t = %d.' % (F(yx), F(xt), T_),
             scheme=[['M1', 'dy/dt = dy/dx x dx/dt'], ['A1', 'dy/dx = %s, dx/dt = %s' % (F(diff(yx, x)), F(diff(xt, t)))], ['A1', F(v)]])

LNSEC = [(log(sec(x) + tan(x)), sec(x), 'ln(sec x + tan x)', 'sec x'), (log(csc(x) - cot(x)), csc(x), 'ln(cosec x - cot x)', 'cosec x'),
         (log(tan(x / 2)), csc(x), 'ln(tan(x/2))', 'cosec x'), (log(sec(x)), tan(x), 'ln(sec x)', 'tan x'),
         (tan(x) - x, tan(x) ** 2, 'tan x - x', 'tan^2 x'), (sec(x) ** 2, 2 * sec(x) ** 2 * tan(x), 'sec^2 x', '2 sec^2 x tan x')]
PROVE_STEPS = {  # chain rule on the outside, the derivatives inside, then the tidy-up step
    'ln(sec x + tan x)': ('chain rule: (d/dx(sec x + tan x))/(sec x + tan x)', 'd/dx sec x = sec x tan x, d/dx tan x = sec^2 x: (sec x tan x + sec^2 x)/(sec x + tan x)', 'factorises the numerator: sec x(tan x + sec x)/(sec x + tan x)'),
    'ln(cosec x - cot x)': ('chain rule: (d/dx(cosec x - cot x))/(cosec x - cot x)', 'd/dx cosec x = -cosec x cot x, d/dx cot x = -cosec^2 x: (cosec^2 x - cosec x cot x)/(cosec x - cot x)', 'factorises the numerator: cosec x(cosec x - cot x)/(cosec x - cot x)'),
    'ln(tan(x/2))': ('chain rule: (d/dx tan(x/2))/tan(x/2)', 'd/dx tan(x/2) = (1/2) sec^2(x/2): (1/2) sec^2(x/2)/tan(x/2)', '= 1/(2 sin(x/2) cos(x/2)) = 1/sin x, using sin 2A = 2 sin A cos A'),
    'ln(sec x)': ('chain rule: (d/dx sec x)/sec x', 'd/dx sec x = sec x tan x: (sec x tan x)/sec x', 'cancels sec x'),
    'tan x - x': ('differentiates each term: d/dx tan x - d/dx x', 'd/dx tan x = sec^2 x: sec^2 x - 1', 'uses 1 + tan^2 x = sec^2 x'),
    'sec^2 x': ('chain rule on (sec x)^2: 2 sec x x d/dx(sec x)', 'd/dx sec x = sec x tan x: 2 sec x(sec x tan x)', 'collects: 2 sec^2 x tan x'),
}

@rated(1850)
def prove_deriv(rng):
    f, d, ft, dt = rng.choice(LNSEC)
    assert same(diff(f, x), d, pts=(0.4, 0.9, 1.2))
    s1, s2, s3 = PROVE_STEPS[ft]
    return Q(D3, 'Mixed and proving', 'exam', 'Given that 0 < x < pi/2, show that\nd/dx(%s) = %s' % (ft, dt),
             scheme=[['M1', s1], ['M1', s2], ['M1', s3], ['A1', '= %s, cso (no errors seen)' % dt]],
             expl='Differentiate the inside, then look for a common factor or a Pythagorean identity.')

@rated(1850)
def lnx_over_xn(rng):
    n_ = rng.choice([1, 2, 3, Rational(1, 2)])
    f = log(x) / x ** n_
    xs = exp(1 / Rational(n_)); ys = simplify(f.subs(x, xs))  # Rational: 1 / 2 would be the float 0.5
    return Q(D3, 'Quotient rule', 'exam', 'The curve C has equation y = %s, x > 0.' % F(f), parts=[
        ('Find dy/dx, simplifying your answer.', [['M1', 'quotient rule: (%s(1/x) - %sln x)/%s' % (F(x ** n_), '' if diff(x ** n_, x) == 1 else F(diff(x ** n_, x)) + ' ', F(x ** (2 * n_)))], ['A1', 'dy/dx = ' + F(factor(simplify(diff(f, x)))) + ' oe']]),
        ('Find the exact coordinates of the stationary point of C and show that it is a maximum.', [['M1', '1 - %sln x = 0' % ('' if n_ == 1 else F(n_) + ' ')], ['A1', '(%s, %s)' % (F(xs), F(ys))], ['M1', 'd^2y/dx^2 = %s at x = %s (or the sign of dy/dx either side)' % (F(simplify(diff(f, x, 2).subs(x, xs))), F(xs))], ['A1', 'd^2y/dx^2 < 0, so a maximum']])])

@rated(2100)
def e_pi(rng):
    return Q(D3, 'Mixed and proving', 'exam', 'f(x) = (ln x)/x, x > 0', parts=[
        ('Show that f has a single stationary point, at x = e, and that it is a maximum.', [['M1', "f'(x) = (1 - ln x)/x^2"], ['A1', 'zero only at x = e'], ['A1', "f' > 0 for x < e and f' < 0 for x > e, so a maximum"]]),
        ('Hence prove that e^pi > pi^e.', [['M1', 'f(e) > f(pi) since pi > e: 1/e > (ln pi)/pi'], ['M1', 'pi > e ln pi, so pi > ln(pi^e)'], ['A1', 'exponentiates: e^pi > pi^e']])],
        expl='Compare f at e and at pi, then undo the logs.')

# ---------- 1.7.4 Implicit and parametric ----------
D4 = '1.7.4 Implicit and parametric'

@rated(1450)
def imp_basic(rng):
    a, b = R(rng, 1, 4), R(rng, 1, 4); X, Y = R(rng, 1, 3), R(rng, -3, 3, (0,))
    G = a * x ** 3 + b * y ** 2 + x * y
    K = G.subs({x: X, y: Y}); dy = -diff(G, x) / diff(G, y)
    if diff(G, y).subs({x: X, y: Y}) == 0: return None
    return Q(D4, 'Implicit differentiation', 'standard', 'A curve has equation %s = %s.\nFind the gradient of the curve at the point (%d, %d).' % (F(G), F(K), X, Y),
             scheme=[['M1', 'differentiates implicitly: %s + (%s) dy/dx = 0' % (F(diff(G, x)), F(diff(G, y)))], ['A1', 'd/dx(xy) = y + x dy/dx, and every term correct'], ['M1', 'substitutes (%d, %d): %s + (%s) dy/dx = 0' % (X, Y, F(diff(G, x).subs({x: X, y: Y})), F(diff(G, y).subs({x: X, y: Y})))], ['A1', 'dy/dx = ' + F(dy.subs({x: X, y: Y}))]])

@rated(1750)
def imp_exp(rng):
    a = R(rng, 1, 4); b = R(rng, 1, 3); X = R(rng, 1, 4)
    G = x * exp(y) + b * y; K = X
    Y = 0
    dy = -diff(G, x) / diff(G, y); g = dy.subs({x: X, y: Y})
    return Q(D4, 'Implicit differentiation', 'hard', 'The curve C has equation %s = %d.\nThe point P(%d, 0) lies on C.' % (F(G), K, X), parts=[
        ('Find dy/dx in terms of x and y.', [['M1', 'd/dx(x e^y) = e^y + x e^y dy/dx'], ['A1', 'e^y + x e^y dy/dx + %s dy/dx = 0' % ('' if b == 1 else b)], ['A1', 'dy/dx = ' + F(simplify(dy))]]),
        ('Find an equation of the normal to C at P, in the form ax + by + c = 0 where a, b and c are integers.', [['M1', 'gradient of tangent %s, normal %s' % (F(g), F(-1 / g))], ['A1', abc(-1 / g, X, Y)]])])

@rated(1700)
def imp_trig(rng):
    a = R(rng, 1, 3)
    X, Y = rng.choice([(pi / 6, pi / 3), (pi / 3, pi / 6), (pi / 4, pi / 4), (pi / 6, pi / 6)])
    G = a * sin(x) + cos(2 * y) if rng.random() < 0.5 else sin(x) * cos(y)
    K = simplify(G.subs({x: X, y: Y}))
    dy = -diff(G, x) / diff(G, y)
    if simplify(diff(G, y).subs({x: X, y: Y})) == 0: return None
    g = nsimplify(radsimp(simplify(dy.subs({x: X, y: Y}))))
    return Q(D4, 'Implicit differentiation', 'hard', 'A curve has equation\n%s = %s\nFind the exact gradient of the curve at the point (%s, %s).' % (F(G), F(K), F(X), F(Y)),
             scheme=[['M1', 'd/dx(cos 2y) = -2 sin 2y dy/dx' if G.has(cos(2 * y)) else 'product rule: d/dx(sin x cos y) = cos x cos y - sin x sin y dy/dx'], ['A1', '%s + (%s)dy/dx = 0' % (F(diff(G, x)), F(diff(G, y)))], ['M1', 'substitutes x = %s, y = %s: %s + (%s)dy/dx = 0' % (F(X), F(Y), F(nsimplify(simplify(diff(G, x).subs({x: X, y: Y})))), F(nsimplify(simplify(diff(G, y).subs({x: X, y: Y})))))], ['A1', 'dy/dx = ' + F(g) + ' oe']])

@rated(1800)
def imp_normal_triangle(rng):
    a = R(rng, 1, 3)
    X, Y = R(rng, 1, 3), R(rng, 1, 3)
    G = x ** 2 + a * x * y + y ** 2
    K = G.subs({x: X, y: Y}); dy = -diff(G, x) / diff(G, y); g = dy.subs({x: X, y: Y}); m = g
    xi = solve(m * (x - X) + Y, x)[0]; yi = (m * (0 - X) + Y)
    if xi <= 0 or yi <= 0 or a == 2: return None
    area = Rational(1, 2) * xi * yi
    return Q(D4, 'Implicit differentiation', 'exam', 'The curve C has equation %s = %d.\nThe tangent to C at the point P(%d, %d) meets the x-axis at A and the y-axis at B.\nFind the exact area of triangle OAB, where O is the origin.' % (F(G), K, X, Y),
             scheme=[['M1', 'implicit differentiation: %s + (%s) dy/dx = 0' % (F(diff(G, x)), F(diff(G, y)))], ['A1', 'dy/dx = ' + F(factor(dy))], ['A1', 'gradient at P = %s' % F(g)], ['M1', 'tangent: ' + line(m, X, Y)], ['A1', 'A(%s, 0), B(0, %s)' % (F(xi), F(yi))], ['A1', 'area = ' + F(area)]])

@rated(1850)
def imp_vertical(rng):
    a = rng.choice([1, 3, 4]); kk = R(rng, 1, 4)
    G = x ** 2 + a * x * y + y ** 2
    # dy/dx undefined: 2y + a x = 0 -> x = -2y/a
    K = simplify(G.subs(x, -2 * y / a).subs(y, a * kk))
    sols = solve([G - K, a * x + 2 * y], [x, y], dict=True)
    sols = [s_ for s_ in sols if s_[x].is_real]
    if len(sols) != 2 or K <= 0: return None
    return Q(D4, 'Implicit differentiation', 'exam', 'The curve C has equation %s = %s.\nFind the coordinates of the points on C where the tangent is parallel to the y-axis.' % (F(G), F(K)),
             scheme=[['M1', 'implicit differentiation: %s + (%s) dy/dx = 0' % (F(diff(G, x)), F(diff(G, y)))], ['A1', 'dy/dx = ' + F(factor(-diff(G, x) / diff(G, y)))], ['M1', 'tangent vertical: denominator %s = 0' % F(diff(G, y))], ['M1', 'substitutes x = %s into C' % F(-2 * y / a)], ['A1', ' and '.join('(%s, %s)' % (F(s_[x]), F(s_[y])) for s_ in sols)]],
             expl='A tangent parallel to the y-axis means dx/dy = 0, so the denominator of dy/dx is zero.')

@rated(1950)
def imp_xx(rng):
    kind = rng.choice(['xx', 'x1x', 'xln'])
    if kind == 'xx':
        return Q(D4, 'Implicit differentiation', 'exam', 'y = x^x, x > 0', parts=[
            ('By taking logarithms, show that dy/dx = x^x(1 + ln x).', [['M1', 'ln y = x ln x'], ['M1', '(1/y) dy/dx = ln x + 1'], ['A1', 'dy/dx = x^x(1 + ln x)']]),
            ('Find the exact coordinates of the stationary point of the curve y = x^x.', [['M1', 'ln x = -1'], ['A1', 'x = 1/e'], ['A1', 'y = (1/e)^(1/e) = e^(-1/e)']])])
    if kind == 'x1x':
        return Q(D4, 'Implicit differentiation', 'exam', 'y = x^(1/x), x > 0', parts=[
            ('Show that dy/dx = x^(1/x)(1 - ln x)/x^2.', [['M1', 'ln y = (ln x)/x'], ['M1', 'differentiates both sides: (1/y) dy/dx = (x(1/x) - ln x)/x^2'], ['A1', 'dy/dx = y(1 - ln x)/x^2 = x^(1/x)(1 - ln x)/x^2, cso']]),
            ('Hence find the exact coordinates of the stationary point and state its nature.', [['M1', '1 - ln x = 0'], ['A1', '(e, e^(1/e))'], ['A1', 'maximum, from the sign of dy/dx either side']])])
    a = R(rng, 2, 5)
    return Q(D4, 'Implicit differentiation', 'exam', 'y = %d^x' % a, parts=[
        ('Show that dy/dx = %d^x ln %d.' % (a, a), [['M1', 'ln y = x ln %d' % a], ['M1', '(1/y) dy/dx = ln %d' % a], ['A1', 'dy/dx = y ln %d = %d^x ln %d, cso' % (a, a, a)]]),
        ('Find the exact value of x at which the gradient of the curve y = %d^x is 1.' % a, [['M1', '%d^x ln %d = 1' % (a, a)], ['M1', 'x ln %d = -ln(ln %d)' % (a, a)], ['A1', 'x = -ln(ln %d)/ln %d' % (a, a)]])])

@rated(2000)
def imp_second(rng):
    a, b = R(rng, 1, 4), R(rng, 1, 5); c = R(rng, 4, 30)
    G = a * x ** 2 + b * y ** 2
    yp = -a * x / (b * y)
    ypp = simplify(-(a / Integer(b)) * (y - x * yp) / y ** 2)
    target = -Integer(a) * c / (b ** 2 * y ** 3)
    if simplify(ypp.subs(x, sqrt((c - b * y ** 2) / a)) - target) != 0: return None
    return Q(D4, 'Implicit differentiation', 'exam', 'The curve C has equation %s = %d.' % (F(G), c), parts=[
        ('Find dy/dx in terms of x and y.', [['M1', 'implicit differentiation: %s + %s dy/dx = 0' % (F(2 * a * x), F(2 * b * y))], ['A1', 'dy/dx = ' + F(yp)]]),
        ('Show that d^2y/dx^2 = %s' % F(target), [['M1', 'quotient rule on dy/dx: d^2y/dx^2 = %s(y - x dy/dx)/y^2' % F(Rational(-a, b))], ['M1', 'substitutes dy/dx = %s: %s(%s)/(%s)' % (F(yp), F(-a), F(b * y ** 2 + a * x ** 2), F(b ** 2 * y ** 3))], ['M1', 'uses %s = %d' % (F(G), c)], ['A1', 'd^2y/dx^2 = %s, cso' % F(target)]])],
        expl='Differentiate dy/dx again with the quotient rule, put dy/dx back in, then use the equation of the curve.')

# ---------- 1.4.0 Binomial expansion (Year 1) ----------
B0 = '1.4.0 Binomial expansion'

@rated(1600)
def bin_equal_coeff(rng):
    n_ = R(rng, 5, 10); r_ = R(rng, 1, 3)
    # coefficients of x^r and x^(r+1) in (1 + kx)^n equal: C(n,r) = C(n,r+1) k -> k = C(n,r)/C(n,r+1)
    k_ = Rational(binomial(n_, r_), binomial(n_, r_ + 1))
    return Q(B0, 'Finding unknowns', 'hard', 'In the binomial expansion of (1 + kx)^%d, where k is a non-zero constant, the coefficients of x^%d and x^%d are equal.\nFind the value of k.' % (n_, r_, r_ + 1) if r_ > 1 else 'In the binomial expansion of (1 + kx)^%d, where k is a non-zero constant, the coefficients of x and x^2 are equal.\nFind the value of k.' % n_,
             scheme=[['M1', 'coefficient of x^%d: %d k^%d' % (r_, binomial(n_, r_), r_)], ['M1', 'coefficient of x^%d: %d k^%d' % (r_ + 1, binomial(n_, r_ + 1), r_ + 1)], ['M1', '%d k^%d = %d k^%d, so k = %d/%d' % (binomial(n_, r_), r_, binomial(n_, r_ + 1), r_ + 1, binomial(n_, r_), binomial(n_, r_ + 1))], ['A1', 'k = ' + F(k_)]])

@rated(1750)
def bin_find_n_a(rng):
    n_ = R(rng, 5, 12); a = R(rng, -4, 4, (0, 1, -1)) * rng.choice([1, Rational(1, 2)])
    if not Rational(a).is_integer and n_ % 2: return None
    p = n_ * a; q = binomial(n_, 2) * a ** 2
    if not (Rational(p).is_integer and Rational(q).is_integer): return None
    return Q(B0, 'Finding unknowns', 'exam', 'In the binomial expansion of (1 + ax)^n, where n is a positive integer and a is a constant, the coefficient of x is %s and the coefficient of x^2 is %s.\nFind the values of n and a.' % (F(p), F(q)),
             scheme=[['B1', 'na = %s' % F(p)], ['B1', 'n(n - 1)a^2/2 = %s' % F(q)], ['M1', 'eliminates a: (n - 1)/(2n) x %s = %s' % (F(p * p), F(q))], ['A1', 'n = %d' % n_], ['A1', 'a = %s' % F(a)]],
             expl='Square the first equation and divide to cancel a.')

@rated(1700)
def bin_two_brackets(rng):
    n_ = R(rng, 4, 8); c = R(rng, -4, 4, (0,)); k_ = R(rng, -3, 3, (0,))
    coeff = expand((c + x) * (1 + k_ * x) ** n_).coeff(x, 2)
    # unknown k: coefficient of x^2 = c C(n,2) k^2 + n k  -> quadratic in k
    kk = symbols('k')
    sols = solve(c * binomial(n_, 2) * kk ** 2 + n_ * kk - coeff, kk)
    sols = [s_ for s_ in sols if s_.is_real]
    return Q(B0, 'Finding unknowns', 'hard', 'The coefficient of x^2 in the expansion of\n(%s)(1 + kx)^%d\nis %s. Find the possible values of the constant k.' % (F(c + x), n_, F(coeff)),
             scheme=[['M1', '(1 + kx)^%d = 1 + %dkx + %dk^2x^2 + ...' % (n_, n_, binomial(n_, 2))], ['M1', 'x^2 terms: %d x %dk^2 + 1 x %dk' % (c, binomial(n_, 2), n_)], ['A1', '%s = 0' % F(c * binomial(n_, 2) * kk ** 2 + n_ * kk - coeff)], ['A1', 'k = ' + ' or '.join(F(s_) for s_ in sols)]])

@rated(1800)
def bin_neg_power_term(rng):
    n_ = R(rng, 5, 9); a = R(rng, 1, 3); b = R(rng, 1, 4) * rng.choice([1, -1])
    terms = expand((a * x ** 2 + Rational(b) / x) ** n_)
    powers = [p for p in range(-n_, 2 * n_ + 1) if terms.coeff(x, p) != 0 and p not in (0, 2 * n_, -n_)]
    if not powers: return None
    p = rng.choice(powers); co = terms.coeff(x, p)
    r_ = [r for r in range(n_ + 1) if 2 * (n_ - r) - r == p][0]
    if r_ < 2 or r_ > n_ - 2: return None
    return Q(B0, 'Expansions and coefficients', 'exam', 'Find the coefficient of x^%d in the binomial expansion of\n(%s)^%d' % (p, F(a * x ** 2 + Rational(b) / x), n_) if p != 1 else 'Find the coefficient of x in the binomial expansion of\n(%s)^%d' % (F(a * x ** 2 + Rational(b) / x), n_),
             scheme=[['M1', 'general term C(%d, r)(%s)^(%d - r)(%s)^r' % (n_, F(a * x ** 2), n_, F(Rational(b) / x))], ['M1', 'power of x: 2(%d - r) - r = %d, so r = %d' % (n_, p, r_)], ['A1', 'C(%d, %d) x %d^%d x (%d)^%d' % (n_, r_, a, n_ - r_, b, r_)], ['A1', F(co)]],
             expl='Write the power of x in a general term, then pick r.')

@rated(1900)
def bin_conjugate(rng):
    n_ = R(rng, 3, 6); a = R(rng, 1, 3); b = rng.choice([2, 3, 5])
    v = expand((a + sqrt(b)) ** n_ + (a - sqrt(b)) ** n_)
    w = expand((a + sqrt(b)) ** n_)
    return Q(B0, 'Expansions and coefficients', 'exam', NC + 'Expand and simplify (%d + sqrt(%d))^%d + (%d - sqrt(%d))^%d, giving your answer as an integer.\nHence, or otherwise, explain why (%d + sqrt(%d))^%d is a little less than %s.' % (a, b, n_, a, b, n_, a, b, n_, F(v)) if a - sqrt(b) > 0 and a - sqrt(b) < 1 else
             NC + 'Show that (%d + sqrt(%d))^%d + (%d - sqrt(%d))^%d is an integer, and find its value.' % (a, b, n_, a, b, n_),
             scheme=[['M1', '(%d + sqrt(%d))^%d = %s' % (a, b, n_, ' + '.join('%dC%d (%d)^%d (sqrt(%d))^%d' % (n_, r, a, n_ - r, b, r) for r in range(3)) + ' + ...')], ['M1', 'odd powers of sqrt(%d) cancel in the sum, even powers double' % b], ['A1', '(%d + sqrt(%d))^%d = %s' % (a, b, n_, F(w))], ['A1', F(v)]] + ([['B1', '0 < (%d - sqrt(%d))^%d < 1, so (%d + sqrt(%d))^%d is %s minus a small positive number' % (a, b, n_, a, b, n_, F(v))]] if 0 < a - sqrt(b) < 1 else []),
             expl='The terms with odd powers of the surd have opposite signs and cancel.')

# ---------- 1.4.6 Binomial expansion, rational n ----------
B6 = '1.4.6 Binomial expansion, rational n'
def ser(f, n=3): return series(f, x, 0, n).removeO()

@rated(1550)
def br_neg_valid(rng):
    a = rng.choice([1, 2, 3, 4]); b = R(rng, 1, 5) * rng.choice([1, -1]); n_ = rng.choice([-1, -2, -3])
    f = (a + b * x) ** n_; s = ser(f, 4)
    return Q(B6, 'Validity', 'standard', 'Find the binomial expansion of\n%s\nin ascending powers of x, up to and including the term in x^3, and state the range of values of x for which the expansion is valid.' % F(f),
             scheme=([['M1', 'takes out %d^(%d): %s(%s)^(%d)' % (a, n_, F(Rational(a) ** n_), F(1 + Rational(b, a) * x, asc=True), n_)]] if a > 1 else []) + [['M1', '1 + (%d)(%s) + (%d)(%d)/2!(%s)^2 + (%d)(%d)(%d)/3!(%s)^3' % (n_, F(Rational(b, a) * x), n_, n_ - 1, F(Rational(b, a) * x), n_, n_ - 1, n_ - 2, F(Rational(b, a) * x))], ['A1', 'two of %s correct' % ', '.join(F(t_) for t_ in sorted(Add.make_args(s), key=lambda t_: degree(t_, x)) if t_.has(x))], ['A1', F(s, asc=True)], ['B1', '|x| < ' + F(Rational(a, abs(b))) + ' (or %s < x < %s)' % (F(-Rational(a, abs(b))), F(Rational(a, abs(b))))]])

@rated(1750)
def br_sqrt_estimate(rng):
    k_ = rng.choice([2, 4, 8]); c = rng.choice([100, 50, 25])
    f = sqrt(1 - k_ * x); s = ser(f, 3)
    X = Rational(1, c); v = 1 - k_ * X
    # sqrt(v) = sqrt(p/q); choose cases giving sqrt of an integer
    vv = nsimplify(sqrt(v))
    num_ = vv.as_coeff_Mul()
    if vv.is_rational: return None
    est = s.subs(x, X)
    surd = [a for a in vv.atoms(Pow) if a.exp == Rational(1, 2)]
    if len(surd) != 1: return None
    root = surd[0]; coef = vv / root
    return Q(B6, 'Approximations', 'exam', 'f(x) = sqrt(1 - %dx)' % k_, parts=[
        ('Find the binomial expansion of f(x) in ascending powers of x, up to and including the term in x^2.', [['M1', bin_line(Rational(1, 2), -k_ * x, 3)], ['A1', F(s, asc=True)]]),
        ('By substituting x = %s into your expansion, find an approximation for %s, giving your answer as a fraction.' % (F(X), F(root)), [['M1', 'sqrt(1 - %s) = sqrt(%s) = %s' % (F(k_ * X), F(v), F(vv))], ['M1', 'x = %s in the expansion: %s ~ %s, so %s ~ %s' % (F(X), F(vv), F(est), F(root), F(1 / coef) + ' x ' + F(est) if coef != 1 else F(est))], ['A1', F(root) + ' ~ ' + F(nsimplify(est / coef))]])],
        expl='Pick x so that the surd appears, then rearrange.')

@rated(1650)
def br_product(rng):
    a, b = R(rng, 1, 4), R(rng, 1, 3); n_ = rng.choice([-2, -1, Rational(1, 2), Rational(-1, 2)])
    f = (1 + a * x) * (1 - b * x) ** n_; s = ser(f, 3)
    return Q(B6, 'Expanding with rational n', 'hard', 'Find the first three terms, in ascending powers of x, of the binomial expansion of\n%s' % F(f),
             scheme=[['M1', '(1 - %sx)^(%s) = %s' % ('' if b == 1 else b, F(n_), bin_line(n_, -b * x, 3))], ['A1', F(ser((1 - b * x) ** n_, 3), asc=True)], ['M1', '(%s)(%s): x^2 terms %s + %s' % (F(1 + a * x, asc=True), F(ser((1 - b * x) ** n_, 3), asc=True), F(ser((1 - b * x) ** n_, 3).coeff(x, 2)), '%d x (%s)' % (a, F(ser((1 - b * x) ** n_, 3).coeff(x, 1))))], ['A1', F(s, asc=True)]])

@rated(1850)
def br_root_ratio(rng):
    a, b = R(rng, 1, 3), R(rng, 1, 3)
    f = sqrt((1 + a * x) / (1 - b * x)); s = ser(f, 3)
    return Q(B6, 'Expanding with rational n', 'exam', 'Show that the binomial expansion of\nsqrt((%s)/(%s))\nin ascending powers of x, up to and including the term in x^2, is %s, and state the values of x for which it is valid.' % (F(1 + a * x), F(1 - b * x), F(s, asc=True)),
             scheme=[['M1', 'writes as (%s)^(1/2)(%s)^(-1/2)' % (F(1 + a * x), F(1 - b * x))], ['A1', '(%s)^(1/2) = %s and (%s)^(-1/2) = %s' % (F(1 + a * x), F(ser(sqrt(1 + a * x), 3), asc=True), F(1 - b * x), F(ser(1 / sqrt(1 - b * x), 3), asc=True))], ['M1', '(%s)(%s), collecting terms up to x^2' % (F(ser(sqrt(1 + a * x), 3), asc=True), F(ser(1 / sqrt(1 - b * x), 3), asc=True))], ['A1', '%s, cso' % F(s, asc=True)], ['B1', '|x| < ' + F(Rational(1, max(a, b)))]])

@rated(1850)
def br_find_n_a(rng):
    n_ = rng.choice([-2, -3, Rational(1, 2), Rational(-1, 2), Rational(1, 3), Rational(-1, 3)]); a = R(rng, 2, 6) * rng.choice([1, -1])
    n_ = Rational(n_); p = n_ * a; q = n_ * (n_ - 1) * a ** 2 / 2
    if not (Rational(p).is_integer and Rational(q).is_integer): return None
    return Q(B6, 'Finding unknowns', 'exam', 'The binomial expansion of (1 + ax)^n, where a and n are constants and n is not a positive integer, begins\n1 %s %s + ...\nFind the values of a and n.' % (tm(p, 'x'), tm(q, 'x^2')),
             scheme=[['B1', 'na = %s' % F(p)], ['B1', 'n(n - 1)a^2/2 = %s' % F(q)], ['M1', 'eliminates a: a = %s/n, so (n - 1) x %s/(2n) = %s' % (F(p), F(p * p), F(q))], ['A1', 'n = %s' % F(n_)], ['A1', 'a = %s' % F(a)]])

@rated(1800)
def br_error(rng):
    a = rng.choice([9, 16, 25, 36]); b = R(rng, 1, 3) * rng.choice([1, -1]); X = rng.choice([1, 2])
    if abs(Rational(b * X, a)) > Rational(1, 4) or sqrt(a + b * X).is_rational: return None
    f = sqrt(a + b * x); s = ser(f, 3)
    est = s.subs(x, X); true = sqrt(a + b * X)
    pe = abs(float(est) - float(true)) / float(true) * 100
    return Q(B6, 'Approximations', 'exam', 'f(x) = sqrt(%s)' % F(a + b * x), parts=[
        ('Find the binomial expansion of f(x), in ascending powers of x, up to and including the term in x^2.', [['M1', 'takes out %d^(1/2): %d(1 %s)^(1/2)' % (a, sqrt(a), tm(Rational(b, a), 'x'))], ['M1', '%d(%s)' % (sqrt(a), bin_line(Rational(1, 2), Rational(b, a) * x, 3))], ['A1', F(s, asc=True)]]),
        ('Use your expansion with x = %s to estimate sqrt(%s), and find the percentage error, to 2 significant figures.' % (F(X), F(a + b * X)), [['M1', 'x = %s: %s' % (F(X), F(est))], ['A1', 'estimate %s = %s' % (F(est), '%.8g' % float(est))], ['M1', '|%s - %s| / %s x 100, where sqrt(%s) = %s' % ('%.8g' % float(est), '%.8g' % float(true), '%.8g' % float(true), F(a + b * X), '%.8g' % float(true))], ['A1', 'percentage error awrt %s%%' % num(pe, 2)]])])

# ---------- 1.4.x Sequences and series ----------
S1 = '1.4.1 Sequences'; S2 = '1.4.2 Sigma notation'; S3 = '1.4.3 Arithmetic series'; S4 = '1.4.4 Geometric series'; S5 = '1.4.5 Sequences in modelling'

@rated(1650)
def seq_find_k(rng):
    k_ = R(rng, 2, 5) * rng.choice([1, -1]); c = R(rng, -5, 5, (0,)); u1 = R(rng, 1, 6)
    kk = symbols('k')
    u2 = kk * u1 + c; u3 = kk * u2 + c
    S3_ = (u1 + u2 + u3).subs(kk, k_)
    sols = [s_ for s_ in solve(u1 + u2 + u3 - S3_, kk) if s_.is_real]
    return Q(S1, 'Recurrence relations', 'hard', 'A sequence is defined by\nu_1 = %d, u_(n+1) = k u_n %s\nwhere k is a constant. Given that u_1 + u_2 + u_3 = %s, find the possible values of k.' % (u1, sgn(c), F(S3_)),
             scheme=[['B1', 'u_2 = %s' % F(u2)], ['B1', 'u_3 = %s' % F(expand(u3))], ['M1', 'sum equated to %s, three-term quadratic' % F(S3_)], ['A1', '%s = 0' % F(expand(u1 + u2 + u3 - S3_))], ['A1', 'k = ' + ' or '.join(F(s_) for s_ in sols)]])

@rated(1600)
def seq_limit(rng):
    a = rng.choice([Rational(1, 2), Rational(1, 3), Rational(2, 3), Rational(1, 4), Rational(3, 4)]); b = R(rng, 2, 12); u1 = R(rng, 1, 30)
    L = b / (1 - a)
    if u1 == L: return None
    u = [Integer(u1)]
    for _ in range(3): u.append(a * u[-1] + b)
    return Q(S1, 'Increasing, decreasing and periodic', 'hard', 'A sequence is defined by\nu_1 = %d, u_(n+1) = %s u_n + %d' % (u1, F(a), b), parts=[
        ('Find u_2, u_3 and u_4.', [['M1', 'u_2 = %s(%d) + %d' % (F(a), u1, b)], ['A1', 'u_2 = %s, u_3 = %s, u_4 = %s' % tuple(F(v) for v in u[1:])]]),
        ('State whether the sequence is increasing or decreasing.', [['B1', 'increasing' if L > u1 else 'decreasing']]),
        ('The sequence converges to a limit L. Find the value of L.', [['M1', 'L = %s L + %d' % (F(a), b)], ['A1', 'L = ' + F(L)]])])

@rated(1800)
def seq_period3(rng):
    u1 = rng.choice([1, 2, 3, Rational(1, 2), 4]); Nn = rng.choice([50, 100, 60, 80, 31])
    u = [Rational(u1)]
    for _ in range(2): u.append(-1 / (u[-1] + 1))
    if -1 / (u[-1] + 1) != u[0]: return None
    full, rem = divmod(Nn, 3)
    tot = full * sum(u) + sum(u[:rem])
    return Q(S1, 'Increasing, decreasing and periodic', 'exam', 'A sequence is defined by\nu_1 = %s, u_(n+1) = -1/(u_n + 1)' % F(u1), parts=[
        ('Find u_2, u_3 and u_4, and describe the sequence.', [['M1', 'u_2 = -1/(%s + 1)' % F(u1)], ['A1', 'u_2 = %s, u_3 = %s, u_4 = %s' % (F(u[1]), F(u[2]), F(u1))], ['B1', 'periodic with order 3']]),
        ('Find sum_(r=1)^%d u_r.' % Nn, [['M1', '%d full cycles of sum %s' % (full, F(sum(u)))], ['M1', 'adds the remaining %d term%s' % (rem, '' if rem == 1 else 's') if rem else 'no terms left over'], ['A1', F(tot)]])])

@rated(1650)
def sig_from_k(rng):
    a, b = R(rng, 2, 6), R(rng, -5, 8); k0 = R(rng, 3, 10); n0 = R(rng, 15, 40)
    r_ = symbols('r')
    tot = summation(a * r_ + b, (r_, k0, n0))
    return Q(S2, 'Evaluating sums', 'hard', NC + 'Find the value of\nsum_(r=%d)^%d (%s)' % (k0, n0, F(a * x + b).replace('x', 'r')),
             scheme=[['M1', 'arithmetic series, first term %d, last term %d' % (a * k0 + b, a * n0 + b)], ['M1', 'number of terms %d' % (n0 - k0 + 1)], ['A1', F(tot)]],
             expl='Count the terms carefully: from r = %d to %d is %d terms.' % (k0, n0, n0 - k0 + 1))

@rated(1650)
def ap_exceed(rng):
    a = R(rng, 2, 20); d = R(rng, 2, 9); T_ = R(rng, 500, 5000)
    n_ = 1
    while n_ * (2 * a + (n_ - 1) * d) / 2 <= T_: n_ += 1
    return Q(S3, 'Sum of terms', 'hard', 'An arithmetic series has first term %d and common difference %d.\nFind the least number of terms for which the sum of the series exceeds %d.' % (a, d, T_),
             scheme=[['M1', 'n/2(%d + %d(n - 1)) > %d' % (2 * a, d, T_)], ['A1', '%s > 0' % F(expand(d * x ** 2 + (2 * a - d) * x - 2 * T_)).replace('x', 'n')], ['M1', 'solves %s = 0: n = %s (positive root)' % (F(expand(d * x ** 2 + (2 * a - d) * x - 2 * T_)).replace('x', 'n'), num(max(solve(d * x ** 2 + (2 * a - d) * x - 2 * T_, x), key=lambda v_: float(v_)), 4))], ['A1', 'n = %d' % n_]],
             expl='Round the positive root up, then check.')

@rated(1500)
def ap_three(rng):
    k_ = R(rng, 2, 9); p, q = R(rng, 1, 4), R(rng, -6, 6)
    # terms t1 = k + p, t2 = 2k + q, t3 = c k + e with 2 t2 = t1 + t3 -> choose c, solve e
    c = R(rng, 2, 5); kk = symbols('k')
    e_ = 2 * (2 * k_ + q) - (k_ + p) - c * k_
    t1, t2, t3 = kk + p, 2 * kk + q, c * kk + e_
    sol = solve(2 * t2 - t1 - t3, kk)
    if len(sol) != 1 or sol[0] != k_: return None
    d = (t2 - t1).subs(kk, k_); a1 = t1.subs(kk, k_)
    n2 = R(rng, 15, 30)
    return Q(S3, 'nth term', 'standard', 'The first three terms of an arithmetic series are\n%s, %s and %s\nwhere k is a constant.' % (F(t1).replace('x', 'k'), F(t2), F(t3)), parts=[
        ('Find the value of k.', [['M1', '(%s) - (%s) = (%s) - (%s)' % (F(t2), F(t1), F(t3), F(t2))], ['A1', 'k = %d' % k_]]),
        ('Find the sum of the first %d terms.' % n2, [['M1', 'a = %d, d = %d' % (a1, d)], ['A1', F(Rational(n2, 2) * (2 * a1 + (n2 - 1) * d))]])])

@rated(1700)
def gp_three(rng):
    r_ = rng.choice([2, 3, Rational(1, 2), Rational(3, 2), Rational(2, 3), -2]); a0 = R(rng, 1, 9)
    kk = symbols('k')
    # terms k, k + p, ... choose terms a0, a0 r, a0 r^2 expressed with k = a0: k, k + (a0 r - a0), (r^2 k)...
    p = a0 * r_ - a0; c = r_ ** 2
    if not Rational(p).is_integer or not Rational(c * a0).is_integer: return None
    t1, t2, t3 = kk, kk + p, a0 * r_ ** 2 + R(rng, 1, 5) * (kk - a0)
    sols = [s_ for s_ in solve(t2 ** 2 - t1 * t3, kk) if s_.is_real and s_ != 0]
    if not sols: return None
    out = []
    for s_ in sols:
        if t1.subs(kk, s_) == 0: continue
        rr = t2.subs(kk, s_) / t1.subs(kk, s_); out.append((s_, rr))
    if not out: return None
    conv = [(s_, rr) for s_, rr in out if abs(rr) < 1]
    last = ('For the value of k for which the series converges, find the sum to infinity.', [['M1', 'chooses |r| < 1: r = %s' % F(conv[0][1])], ['A1', F(conv[0][0] / (1 - conv[0][1]))]]) if conv else ('Explain why neither series has a sum to infinity.', [['B1', '|r| >= 1 in each case']])
    return Q(S4, 'nth term', 'exam', 'The first three terms of a geometric series are\n%s, %s and %s\nwhere k is a non-zero constant.' % ('k', F(t2).replace('x', 'k'), F(t3)), parts=[
        ('Show that k satisfies %s = 0 and find the possible values of k.' % F(expand(t2 ** 2 - t1 * t3)), [['M1', '(%s)^2 = k(%s)' % (F(t2), F(t3))], ['A1', '%s = %s, so %s = 0, cso' % (F(expand(t2 ** 2)), F(expand(t1 * t3)), F(expand(t2 ** 2 - t1 * t3)))], ['A1', 'k = ' + ' or '.join(F(s_) for s_, _ in out)]]),
        last])

@rated(1800)
def gp_close_to_inf(rng):
    a = R(rng, 4, 60); r_ = rng.choice([Rational(4, 5), Rational(9, 10), Rational(3, 4), Rational(2, 3), Rational(5, 6)]); pc = rng.choice([99, 99.9, 95, 98])
    Sinf = a / (1 - r_)
    n_ = 1
    while a * (1 - r_ ** n_) / (1 - r_) <= Sinf * pc / 100: n_ += 1
    return Q(S4, 'Sum to infinity', 'exam', 'A geometric series has first term %d and common ratio %s.\nFind the smallest value of n for which the sum of the first n terms is more than %g%% of the sum to infinity.' % (a, F(r_), pc),
             scheme=[['B1', 'S_inf = %s' % F(Sinf)], ['M1', '1 - (%s)^n > %g' % (F(r_), pc / 100)], ['M1', '(%s)^n < %g, takes logs' % (F(r_), round(1 - pc / 100, 4))], ['M1', 'n > log %g/log %s, sign reversed because log %s < 0' % (round(1 - pc / 100, 4), F(r_), F(r_))], ['A1', 'n = %d' % n_]],
             expl='Dividing by a negative log flips the inequality.')

@rated(1800)
def sm_salary(rng):
    s0 = R(rng, 20, 30) * 1000; pct = rng.choice([3, 4, 5]); inc = int(round(s0 * pct / 100 * rng.uniform(1.15, 1.45), -2))
    yr = 1
    while s0 * (1 + pct / 100) ** (yr - 1) <= s0 + (yr - 1) * inc: yr += 1
    Ntot = 10
    A_ = Ntot / 2 * (2 * s0 + (Ntot - 1) * inc); B_ = s0 * ((1 + pct / 100) ** Ntot - 1) / (pct / 100)
    return Q(S5, 'Arithmetic and geometric models', 'exam', 'Two job offers each start with a salary of £%d in year 1.\nOffer A: the salary rises by £%d each year.\nOffer B: the salary rises by %d%% each year.' % (s0, inc, pct), parts=[
        ('Find the total earned over the first %d years under each offer.' % Ntot, [['M1', 'arithmetic sum for A: %d/2(2 x %d + %d x %d)' % (Ntot, s0, Ntot - 1, inc)], ['A1', 'A: £%s' % format(round(A_), ',')], ['M1', 'geometric sum for B: %d(%s^%d - 1)/(%s - 1)' % (s0, 1 + pct / 100, Ntot, 1 + pct / 100)], ['A1', 'B: £%s' % format(round(B_), ',')]]),
        ('Find the first year in which the annual salary under offer B is higher than under offer A.', [['M1', '%d x %s^(n - 1) > %d + %d(n - 1)' % (s0, 1 + pct / 100, s0, inc)], ['A1', 'year %d' % yr]])])

@rated(1900)
def gp_ap_link(rng):
    a = R(rng, 2, 9) * rng.choice([1, -1]); Nn = R(rng, 10, 30)
    # a, a + d, a + 3d geometric -> d = a (d != 0)
    d = a
    return Q(S4, 'nth term', 'exam', 'An arithmetic series has first term %d and non-zero common difference d.\nThe first, second and fourth terms of the arithmetic series are the first three terms of a geometric series.' % a, parts=[
        ('Show that d = %d.' % a, [['M1', '(%d + d)^2 = %d(%d + 3d)' % (a, a, a)], ['M1', 'd^2 = %dd' % a], ['A1', 'd != 0 so d = %d' % a]]),
        ('Find the common ratio of the geometric series.', [['A1', 'r = 2']]),
        ('Find the sum of the first %d terms of the arithmetic series.' % Nn, [['M1', 'S = %d/2(2(%d) + %d(%d))' % (Nn, a, Nn - 1, d)], ['A1', F(Rational(Nn, 2) * (2 * a + (Nn - 1) * d))]])])

# ---------- 1.8.4 Substitution ----------
I4 = '1.8.4 Substitution and parts'

@rated(1500)
def sub_poly(rng):
    a = R(rng, 1, 9); n_ = R(rng, 3, 6); c = R(rng, 1, 4)
    f = c * x * (x ** 2 + a) ** n_
    Fi = Rational(c, 2 * (n_ + 1)) * (x ** 2 + a) ** (n_ + 1)
    assert same(diff(Fi, x), f)
    return Q(I4, 'Integration by substitution', 'standard', 'Use the substitution u = %s to find\n\\int %s dx' % (F(x ** 2 + a), F(f)),
             scheme=[['M1', 'du/dx = 2x so x dx = du/2'], ['A1', '\\int %su^%d du' % ('' if c == 2 else F(Rational(c, 2)) + ' ', n_)], ['M1', 'integrates to k u^%d and substitutes u = %s back' % (n_ + 1, F(x ** 2 + a))], ['A1', F(Fi) + ' + c']])

@rated(1600)
def sub_cubic_def(rng):
    a = R(rng, 1, 7); n_ = R(rng, 2, 4); k_ = R(rng, 1, 2)
    f = x ** 2 * (x ** 3 + a) ** n_
    v = integrate(f, (x, 0, k_))
    return Q(I4, 'Integration by substitution', 'hard', NC + 'Use the substitution u = %s to find the exact value of\nint_0^%d %s dx' % (F(x ** 3 + a), k_, F(f)),
             scheme=[['M1', 'du = 3x^2 dx'], ['B1', 'limits u = %d and u = %d' % (a, k_ ** 3 + a)], ['M1', '1/3 \\int u^%d du = u^%d/%d' % (n_, n_ + 1, 3 * (n_ + 1))], ['A1', F(v)]])

@rated(1650)
def sub_trig_power(rng):
    n_ = R(rng, 2, 5); top = rng.choice([pi / 3, pi / 2, pi / 4])
    f = sin(x) * cos(x) ** n_
    v = nsimplify(radsimp(simplify(integrate(f, (x, 0, top)))))
    return Q(I4, 'Integration by substitution', 'hard', NC + 'Use the substitution u = cos x to find the exact value of\nint_0^(%s) sin x cos^%d x dx' % (F(top), n_),
             scheme=[['M1', 'du = -sin x dx'], ['B1', 'limits u = 1 and u = %s' % F(cos(top))], ['M1', '-\\int u^%d du, or swaps the limits' % n_], ['A1', F(v)]])

@rated(1550)
def sub_lnx(rng):
    n_ = R(rng, 2, 5); k_ = R(rng, 1, 3); c = R(rng, 1, 3)
    v = Rational(c * k_ ** (n_ + 1), n_ + 1)
    return Q(I4, 'Integration by substitution', 'standard', 'Use the substitution u = ln x to find the exact value of\nint_1^(e^%d) %s(ln x)^%d/x dx' % (k_, '' if c == 1 else c, n_) if k_ > 1 else 'Use the substitution u = ln x to find the exact value of\nint_1^e %s(ln x)^%d/x dx' % ('' if c == 1 else c, n_),
             scheme=[['M1', 'du = dx/x'], ['B1', 'limits u = 0 and u = %d' % k_], ['M1', '\\int %su^%d du' % ('' if c == 1 else c, n_)], ['A1', F(v)]])

@rated(1850)
def sub_exp(rng):
    a = R(rng, 1, 4); k_ = R(rng, 2, 5)
    f = exp(2 * x) / (exp(x) + a)
    # u = e^x + a: e^x = u - a, dx = du/(u - a): integrand -> (u - a)/u du
    v = integrate((u - a) / u, (u, 1 + a, k_ + a))
    vt = '%d - %s ln(%s)' % (k_ - 1, '' if a == 1 else a, F(Rational(k_ + a, 1 + a)))
    chk = N(integrate(f, (x, 0, log(k_))))
    if abs(N(v) - chk) > 1e-8: return None
    if abs(N(v) - N(k_ - 1 - a * log(Rational(k_ + a, 1 + a)))) > 1e-9: return None
    return Q(I4, 'Integration by substitution', 'exam', 'Use the substitution u = e^x + %d to show that\nint_0^(ln %d) e^(2x)/(e^x + %d) dx = %s' % (a, k_, a, vt),
             scheme=[['M1', 'du = e^x dx, e^x = u - %d' % a], ['A1', '\\int (u - %d)/u du' % a], ['B1', 'limits u = %d and u = %d' % (1 + a, k_ + a)], ['M1', 'u - %sln u' % ('' if a == 1 else '%d ' % a)], ['A1', '(%d - %s) - (%d - %s) = %s, cso' % (k_ + a, ('' if a == 1 else '%d ' % a) + 'ln %d' % (k_ + a), 1 + a, ('' if a == 1 else '%d ' % a) + 'ln %d' % (1 + a), vt)]],
             expl='Write e^(2x) as e^x times e^x, and use e^x = u - %d.' % a)

@rated(1700)
def sub_linear_root(rng):
    c = R(rng, 1, 5); hi = rng.choice([sq * sq + c for sq in (2, 3, 4)]); lo = c + 1
    f = x * sqrt(x - c)
    v = integrate((u + c) * sqrt(u), (u, 1, hi - c))
    return Q(I4, 'Integration by substitution', 'hard', NC + 'Use the substitution u = x - %d to find the exact value of\nint_%d^%d x sqrt(x - %d) dx' % (c, lo, hi, c),
             scheme=[['M1', 'x = u + %d, dx = du' % c], ['A1', '\\int (u^(3/2) + %du^(1/2)) du' % c], ['B1', 'limits 1 and %d' % (hi - c)], ['M1', 'integrates: 2/5 u^(5/2) + %s u^(3/2)' % F(Rational(2 * c, 3))], ['A1', F(v)]])

@rated(1850)
def sub_root_frac(rng):
    a, b = sorted(rng.sample([1, 2, 3, 4, 5], 2))
    # int dx/(1 + sqrt x) from a^2 to b^2 with u = 1 + sqrt x: x = (u-1)^2, dx = 2(u - 1) du
    v = integrate(2 * (u - 1) / u, (u, 1 + a, 1 + b))
    vt = '%d - 2 ln(%s)' % (2 * (b - a), F(Rational(1 + b, 1 + a)))
    if abs(N(v) - N(2 * (b - a) - 2 * log(Rational(1 + b, 1 + a)))) > 1e-9: return None
    chk = N(integrate(1 / (1 + sqrt(x)), (x, a * a, b * b)))
    if abs(N(v) - chk) > 1e-8: return None
    return Q(I4, 'Integration by substitution', 'exam', 'Use the substitution u = 1 + sqrt(x) to show that\nint_%d^%d 1/(1 + sqrt(x)) dx = %s' % (a * a, b * b, vt),
             scheme=[['M1', 'x = (u - 1)^2, dx = 2(u - 1) du'], ['A1', '\\int 2(u - 1)/u du'], ['B1', 'limits %d and %d' % (1 + a, 1 + b)], ['M1', '[2u - 2 ln u] from %d to %d' % (1 + a, 1 + b)], ['A1', '(%d - 2 ln %d) - (%d - 2 ln %d) = %s, cso' % (2 + 2 * b, 1 + b, 2 + 2 * a, 1 + a, vt)]])

@rated(2050)
def sub_sine(rng):
    a = R(rng, 2, 6); top = rng.choice([(Rational(1, 2), pi / 6), (sqrt(3) / 2, pi / 3), (sqrt(2) / 2, pi / 4)])
    frac, th = top
    v = nsimplify(radsimp(simplify(integrate(sqrt(a ** 2 - x ** 2), (x, 0, a * frac)))))
    v2 = simplify(integrate(a ** 2 * cos(theta) ** 2, (theta, 0, th)))
    if abs(N(v) - N(v2)) > 1e-9: return None
    return Q(I4, 'Integration by substitution', 'exam', 'Use the substitution x = %d sin theta to find the exact value of\nint_0^(%s) sqrt(%d - x^2) dx' % (a, F(a * frac), a * a),
             scheme=[['M1', 'dx = %d cos theta dtheta, sqrt(%d - x^2) = %d cos theta' % (a, a * a, a)], ['A1', '\\int %d cos^2 theta dtheta' % (a * a)], ['B1', 'limits 0 and %s' % F(th)], ['M1', 'cos^2 theta = (1 + cos 2theta)/2'], ['M1', 'integrates: %s(theta + 1/2 sin 2theta)' % F(Rational(a * a, 2))], ['A1', F(expand(v2))]],
             expl='The substitution turns the root into a cosine; then use the double angle formula.')

@rated(1750)
def sub_tan_sec(rng):
    n_ = R(rng, 2, 5); top = rng.choice([pi / 3, pi / 4])
    v = nsimplify(radsimp(simplify(integrate(tan(x) * sec(x) ** n_, (x, 0, top)))))
    return Q(I4, 'Integration by substitution', 'hard', NC + 'Use the substitution u = sec x to find the exact value of\nint_0^(%s) tan x sec^%d x dx' % (F(top), n_),
             scheme=[['M1', 'du = sec x tan x dx, so tan x sec^%d x dx = sec^%d x du = u^%d du' % (n_, n_ - 1, n_ - 1)], ['B1', 'limits u = 1 and u = %s' % F(sec(top))], ['M1', '[u^%d/%d] from 1 to %s' % (n_, n_, F(sec(top)))], ['A1', F(v)]])

TEMPLATES = [(chain_tangent, 5), (chain_root_grad, 5), (product_stat_exp, 6), (quotient_trig, 5), (chain_exp_trig, 5), (product_normal, 3), (quotient_decreasing, 6), (chain_param_rate, 5), (prove_deriv, 6), (lnx_over_xn, 4), (e_pi, 1),
             (imp_basic, 6), (imp_exp, 5), (imp_trig, 5), (imp_normal_triangle, 5), (imp_vertical, 4), (imp_xx, 3), (imp_second, 5),
             (bin_equal_coeff, 6), (bin_find_n_a, 5), (bin_two_brackets, 6), (bin_neg_power_term, 6), (bin_conjugate, 5),
             (br_neg_valid, 6), (br_sqrt_estimate, 4), (br_product, 6), (br_root_ratio, 5), (br_find_n_a, 5), (br_error, 5),
             (seq_find_k, 5), (seq_limit, 5), (seq_period3, 4), (sig_from_k, 5), (ap_exceed, 5), (ap_three, 5), (gp_three, 5), (gp_close_to_inf, 5), (sm_salary, 5), (gp_ap_link, 4),
             (sub_poly, 6), (sub_cubic_def, 6), (sub_trig_power, 5), (sub_lnx, 5), (sub_exp, 5), (sub_linear_root, 5), (sub_root_frac, 5), (sub_sine, 5), (sub_tan_sec, 5)]

def register(B):
    for f, c in TEMPLATES:
        got = B.run(f, c)
        if got < c: print('short', f.__name__, got, c)

for f, c in TEMPLATES:
    for lab in ('easy', 'standard', 'hard', 'exam'): RATE[f.__name__ + ':' + lab] = f._r
