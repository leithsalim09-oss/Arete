from core import *
import math
R = lambda rng, a, b, ex=(): rng.choice([v for v in range(a, b + 1) if v not in ex])
F = fmt
def sgn(v): return ('+ ' + F(v)) if v >= 0 else ('- ' + F(-v))
def I(f, a=None, b=None):
    if a is None: return integrate(f, x)
    return simplify(integrate(f, (x, a, b)))


def cf(e):
    """c x g with a fraction c as (p/q)g, so (1/4)x sin 4x is not read as x sin 4x over 4"""
    e = sympify(e); c, rest = e.as_coeff_Mul()
    if c.is_Rational and not c.is_Integer and rest != 1:
        return ('-' if c < 0 else '') + '(' + F(abs(c)) + ')' + F(rest)
    return F(e)

def terms_of(e):
    """the terms of an integrated answer, for 'two of ... correct' rows"""
    return [F(t_) for t_ in Add.make_args(expand(e))]

def by_parts(f):
    """u, dv/dx, du/dx, v and what is left to integrate, the way a mark scheme writes the first application"""
    if f.has(log): u_ = log(x)
    else: u_ = Mul(*[a for a in Mul.make_args(f) if a.is_polynomial(x) and a.has(x)])
    dv = simplify(f / u_); v_ = integrate(dv, x); du = diff(u_, x); rest = simplify(v_ * du)
    again = not f.has(log) and any(a.is_polynomial(x) and a.has(x) for a in Mul.make_args(rest))
    first = '%s - \\int %s dx' % (cf(u_ * v_), cf(rest)) if rest.could_extract_minus_sign() is False else '%s + \\int %s dx' % (cf(u_ * v_), cf(-rest))
    setup = 'u = %s, dv/dx = %s, so du/dx = %s, v = %s' % (F(u_).replace('ln(x)', 'ln x'), F(dv), F(du), cf(v_))
    return setup, first, rest, again

# ---------- 1.8.0 Fundamental theorem ----------
I0 = '1.8.0 Fundamental theorem'
def ft_curve(rng):
    a, b, c = R(rng, 1, 6), R(rng, -6, 6), R(rng, 1, 5)
    p = rng.choice([Rational(1, 2), -2, Rational(-1, 2), 2, 3])
    d = a * x ** 2 + b + c * x ** p if p != -1 else a * x ** 2 + b
    X, Y = rng.choice([1, 4]), R(rng, -10, 20)
    F0 = integrate(d, x); C0 = Y - F0.subs(x, X)
    return Q(I0, 'Finding a curve from its gradient', 'standard', 'A curve with equation y = f(x) passes through the point (%d, %d).\nGiven that f\'(x) = %s, x > 0, find f(x).' % (X, Y, F(d)),
             scheme=[['M1', 'integrates, raising a power by 1: x^n -> x^(n+1)/(n+1) on one term'], ['A1', 'two of %s correct' % ', '.join(terms_of(F0))], ['A1', 'f(x) = %s + c, all correct' % F(F0)], ['M1', 'substitutes (%d, %d): %d = %s + c' % (X, Y, Y, F(F0.subs(x, X)))], ['A1', 'f(x) = ' + F(F0 + C0)]])

def ft_basic(rng):
    a, b, c = R(rng, 1, 9), R(rng, 1, 9), R(rng, 1, 5)
    p = rng.choice([Rational(1, 2), Rational(-1, 2), -2, -3, Rational(3, 2), Rational(1, 3)])
    f = a * x ** 3 - b * x ** p + c
    return Q(I0, 'Indefinite integration', 'easy', 'Find\n\\int (%s) dx\ngiving each term in its simplest form.' % F(f), scheme=[['M1', 'raises a power by 1: x^n -> x^(n+1)/(n+1) on one term'], ['A1', 'two of %s correct' % ', '.join(terms_of(integrate(f, x)))], ['A1', F(integrate(f, x)) + ' + c, all correct']], style='skill')

def ft_split(rng):
    a, b = R(rng, 1, 6), R(rng, 1, 9); p = rng.choice([2, 3])
    num_ = a * x ** p + b
    f = num_ / sqrt(x)
    return Q(I0, 'Indefinite integration', 'standard', 'Find\n\\int (%s)/sqrt(x) dx\ngiving each term in its simplest form.' % F(num_), scheme=[['M1', 'splits into %s' % F(expand(f))], ['M1', 'raises each power by 1, e.g. %s' % terms_of(integrate(expand(f), x))[0]], ['A1', F(integrate(expand(f), x)) + ' + c']])

# ---------- 1.8.1 Standard integrals ----------
I1 = '1.8.1 Standard integrals'
def std_int(rng):
    a, b, c = R(rng, 1, 6), R(rng, 1, 4), R(rng, 1, 5)
    terms = rng.sample([a * exp(b * x), Rational(c, 1) / x, a * sin(b * x), c * cos(b * x), a * sec(b * x) ** 2, c / (b * x + 1), a * exp(-b * x)], 3)
    f = sum(terms)
    res = sum(trigsimp(integrate(t_, x)) for t_ in terms)
    return Q(I1, 'Exponentials, logs and trig', 'standard', 'Find\n\\int (%s) dx' % F(f), scheme=[['B1', 'one of %s' % ', '.join(F(trigsimp(integrate(t_, x))) for t_ in terms)], ['B1', 'a second of them'], ['A1', F(res) + ' + c, all three correct']], style='skill')

def std_rev_chain(rng):
    a, b = R(rng, 2, 5), R(rng, -5, 5, (0,)); p = rng.choice([3, 4, 5, -2, -3, Rational(1, 2), Rational(-1, 2)])
    f = (a * x + b) ** p
    return Q(I1, 'Reverse chain rule', 'standard', 'Find\n\\int %s dx' % F(f), scheme=[['M1', 'form k(%s)^(%s)' % (F(a * x + b), F(p + 1))], ['A1', F(integrate(f, x)) + ' + c']])

def std_trig_id(rng):
    kind = rng.choice(['sin2', 'cos2', 'tan2', 'sincos'])
    a = R(rng, 1, 4)
    f = {'sin2': sin(a * x) ** 2, 'cos2': cos(a * x) ** 2, 'tan2': tan(a * x) ** 2, 'sincos': sin(a * x) * cos(a * x)}[kind]
    hint = {'sin2': 'cos 2A = 1 - 2 sin^2 A', 'cos2': 'cos 2A = 2cos^2 A - 1', 'tan2': '1 + tan^2 A = sec^2 A', 'sincos': 'sin 2A = 2 sin A cos A'}[kind]
    res = integrate(f.rewrite(cos) if kind != 'tan2' else sec(a * x) ** 2 - 1, x)
    res = {'sin2': x / 2 - sin(2 * a * x) / (4 * a), 'cos2': x / 2 + sin(2 * a * x) / (4 * a), 'tan2': tan(a * x) / a - x, 'sincos': -cos(2 * a * x) / (4 * a)}[kind]
    assert simplify(diff(res, x) - f) == 0
    return Q(I1, 'Using trig identities', 'hard', 'Find\n\\int %s dx' % F(f), scheme=[['M1', 'uses %s: %s' % (hint, {'sin2': '(1 - cos %dx)/2' % (2 * a), 'cos2': '(1 + cos %dx)/2' % (2 * a), 'tan2': 'sec^2 %s - 1' % F(a * x), 'sincos': '(1/2) sin %dx' % (2 * a)}[kind])], ['M1', 'integrates: %s' % {'sin2': 'cos %dx -> (1/%d) sin %dx' % (2 * a, 2 * a, 2 * a), 'cos2': 'cos %dx -> (1/%d) sin %dx' % (2 * a, 2 * a, 2 * a), 'tan2': 'sec^2 %s -> %s' % (F(a * x), cf(tan(a * x) / a)), 'sincos': 'sin %dx -> -(1/%d) cos %dx' % (2 * a, 2 * a, 2 * a)}[kind]], ['A1', F(res) + ' + c']])

def std_ln(rng):
    a, b = R(rng, 1, 5), R(rng, 1, 6)
    kind = rng.choice(['lin', 'fprime', 'tan'])
    if kind == 'lin': f = Rational(a, 1) / (b * x + 1); res = Rational(a, b) * log(b * x + 1)
    elif kind == 'fprime': f = (2 * x + a) / (x ** 2 + a * x + b); res = log(x ** 2 + a * x + b)
    else: f = tan(a * x); res = -log(cos(a * x)) / a
    return Q(I1, 'Reverse chain rule', 'hard', 'Find\n\\int %s dx' % F(f), scheme=[['M1', {'lin': 'k ln(%s) form' % F(b * x + 1), 'fprime': 'numerator is the derivative of %s, so ln(%s)' % (F(x ** 2 + a * x + b), F(x ** 2 + a * x + b)), 'tan': 'tan %s = sin %s/cos %s, so k ln(cos %s)' % ((F(a * x),) * 4)}[kind]], ['A1', F(res).replace('log', 'ln') + ' + c']])

# ---------- 1.8.2 Definite integrals and areas ----------
I2 = '1.8.2 Definite integrals and areas'
def def_eval(rng):
    a, b = R(rng, 1, 6), R(rng, 1, 6); lo, hi = rng.choice([(1, 4), (1, 9), (4, 9), (1, 2), (0, 1), (0, 2)])
    p = rng.choice([Rational(1, 2), 2, 3, Rational(-1, 2)]) if lo > 0 else rng.choice([2, 3])
    f = a * x ** p + b
    v = I(f, lo, hi)
    return Q(I2, 'Definite integrals', 'easy', NC + 'Find the exact value of\nint_%d^%d (%s) dx' % (lo, hi, F(f)), scheme=[['M1', 'integrates: [%s] from %d to %d' % (F(integrate(f, x)), lo, hi)], ['M1', 'substitutes limits and subtracts: (%s) - (%s)' % (F(integrate(f, x).subs(x, hi)), F(integrate(f, x).subs(x, lo)))], ['A1', F(v)]], style='skill')

def def_find_k(rng):
    kk = R(rng, 2, 6); a = R(rng, 1, 4)
    f = a * x + 1
    v = I(f, 0, kk)
    return Q(I2, 'Definite integrals', 'standard', 'Given that\nint_0^k (%s) dx = %s\nwhere k is a positive constant, find the value of k.' % (F(f), F(v)), scheme=[['M1', 'integrates: %s' % F(integrate(f, x))], ['M1', 'forms ' + F(integrate(f, x).subs(x, k) - v) + ' = 0'], ['A1', 'k = %d (rejects negative root)' % kk]])

def area_curve_line(rng):
    r1, r2 = sorted(rng.sample(range(-1, 6), 2)); m = R(rng, -2, 3); c = R(rng, 0, 6)
    curve = -(x - r1) * (x - r2) + m * x + c
    line = m * x + c
    area = abs(I(curve - line, r1, r2))
    return Q(I2, 'Area between curves', 'hard', NC + 'The curve C has equation y = %s and the line l has equation y = %s.\nFind the exact area of the region bounded by C and l.' % (F(expand(curve)), F(line)),
             scheme=[['M1', 'finds intersections x = %d and x = %d' % (r1, r2)], ['M1', 'int (curve - line) dx = int (%s) dx' % F(expand(curve - line))], ['M1', '[%s] from %d to %d' % (F(integrate(expand(curve - line), x)), r1, r2)], ['A1', F(area)]])

def area_cross(rng):
    r1, r2 = sorted(rng.sample(range(-3, 4), 2)); 
    f = expand(x * (x - r1) * (x - r2)) if 0 not in (r1, r2) else None
    if f is None: return None
    rts = sorted([0, r1, r2])
    tot = abs(I(f, rts[0], rts[1])) + abs(I(f, rts[1], rts[2]))
    return Q(I2, 'Area under a curve', 'exam', NC + 'The curve C has equation y = %s.\nFind the total area of the regions enclosed between C and the x-axis.' % F(f),
             scheme=[['B1', 'roots x = %d, %d, %d' % tuple(rts)], ['M1', 'integrates: %s' % F(integrate(f, x))], ['M1', 'evaluates each region separately: int_%d^%d = %s, int_%d^%d = %s' % (rts[0], rts[1], F(I(f, rts[0], rts[1])), rts[1], rts[2], F(I(f, rts[1], rts[2])))], ['A1', 'areas %s and %s' % (F(abs(I(f, rts[0], rts[1]))), F(abs(I(f, rts[1], rts[2]))))], ['A1', 'total ' + F(tot)]])

def area_exp(rng):
    a, b = R(rng, 1, 4), R(rng, 1, 3); hi = rng.choice([1, 2, log(2), log(3)])
    f = a * exp(b * x) + R(rng, 1, 3) * x
    v = I(f, 0, hi)
    return Q(I2, 'Area under a curve', 'hard', 'Find the exact area of the region bounded by the curve y = %s, the coordinate axes and the line x = %s.' % (F(f), F(hi)),
             scheme=[['M1', 'integrates: e^(%sx) -> (1/%s)e^(%sx)' % ('' if b == 1 else b, b, '' if b == 1 else b) if b > 1 else 'integrates: e^x -> e^x, x -> x^2/2'], ['A1', F(integrate(f, x))], ['M1', 'uses limits 0 and %s' % F(hi)], ['A1', F(simplify(v))]])

# ---------- 1.8.3 Limit of a sum ----------
I3 = '1.8.3 Limit of a sum'
def limsum(rng):
    a, b = R(rng, 1, 5), R(rng, 2, 6); kind = rng.choice(['poly', 'sqrt', 'recip', 'exp'])
    if kind == 'poly': f = a * x ** 2 + 1; lo, hi = 0, b
    elif kind == 'sqrt': f = sqrt(a * x + 1); lo, hi = 0, b
    elif kind == 'recip': f = 1 / x; lo, hi = 1, b
    else: f = exp(a * x); lo, hi = 0, 1
    v = I(f, lo, hi)
    return Q(I3, 'Limit of a sum', 'standard', 'Show that\nlim_(dx -> 0) sum_(x=%d)^%d (%s) dx\ncan be written as an integral, and find its exact value.' % (lo, hi, F(f)),
             scheme=[['B1', 'int_%d^%d %s dx' % (lo, hi, F(f))], ['M1', 'integrates: [%s] from %d to %d' % (F(integrate(f, x)), lo, hi)], ['A1', F(v)]])

def limsum2(rng):
    a = R(rng, 1, 4); hi = R(rng, 2, 6)
    f = a / (x + 1) if rng.random() < .5 else a * x * exp(x ** 2)
    v = I(f, 0, hi) if f.has(exp) is False else I(f, 0, 1)
    up = hi if not f.has(exp) else 1
    return Q(I3, 'Limit of a sum', 'hard', 'The region R is bounded by the curve y = %s, the x-axis and the lines x = 0 and x = %d. The region is split into thin vertical strips of width dx.\nWrite down the limit, as dx -> 0, of the sum of the strip areas, and hence find the exact area of R.' % (F(f), up),
             scheme=[['B1', 'lim_(dx -> 0) sum y dx = int_0^%d %s dx' % (up, F(f))], ['M1', 'integrates: [%s] from 0 to %d' % (F(integrate(f, x)), up)], ['A1', F(v)]])

# ---------- 1.8.4 Substitution and parts ----------
I4 = '1.8.4 Substitution and parts'
def parts(rng):
    a, b = R(rng, 1, 4), R(rng, 1, 3)
    f = rng.choice([x * exp(a * x), x * sin(a * x), x * cos(a * x), x ** 2 * log(x), x * log(x), (x + b) * exp(-x), x ** 2 * exp(x), log(x)])
    lim = rng.random() < 0.5
    if lim:
        lo, hi = (1, rng.choice([2, E])) if f.has(log) else (0, rng.choice([1, pi / 2, pi]) if f.has(sin) or f.has(cos) else rng.choice([1, 2, log(2)]))
        v = simplify(integrate(f, (x, lo, hi)))
        setup, first, rest, again = by_parts(f)
        return Q(I4, 'Integration by parts', 'hard', 'Use integration by parts to find the exact value of\nint_%s^%s %s dx' % (F(lo), F(hi), F(f)),
                 scheme=[['M1', 'parts the right way round: ' + setup], ['A1', first], ['dM1', '%sintegrates fully and uses the limits: [%s] from %s to %s' % ('parts again on \\int %s dx, ' % cf(rest) if again else '', F(factor(integrate(f, x)) if not f.has(log) else expand(integrate(f, x))), F(lo), F(hi))], ['A1', F(v) + ' cao']])
    setup, first, rest, again = by_parts(f)
    return Q(I4, 'Integration by parts', 'standard', 'Find\n\\int %s dx' % F(f), scheme=[['M1', setup + ', into uv - \\int v (du/dx) dx'], ['A1', first + (', then parts again on \\int %s dx' % cf(rest) if again else '') + ' correct'], ['A1', F(factor(integrate(f, x)) if not f.has(log) else integrate(f, x)) + ' + c']], style='skill')

def subst(rng):
    a, b = R(rng, 1, 5), R(rng, 1, 4)
    kind = rng.choice(['xsqrt', 'xpow', 'exp', 'sincos', 'xsqrtdef'])
    if kind == 'xsqrt':
        f = x * sqrt(x + a); sub = 'u = x + %d' % a; lo, hi = 0, rng.choice([5, 12, 21]) - a
        if hi <= 0: return None
    elif kind == 'xpow': f = x * (x ** 2 + a) ** b; sub = 'u = x^2 + %d' % a; lo, hi = 0, 1
    elif kind == 'exp': f = exp(x) / (exp(x) + a); sub = 'u = e^x + %d' % a; lo, hi = 0, log(a + 1)
    elif kind == 'sincos': f = sin(x) * cos(x) ** b; sub = 'u = cos x'; lo, hi = 0, pi / 3
    else: f = x / sqrt(2 * x + a); sub = 'u = 2x + %d' % a; lo, hi = 0, rng.choice([4, 12, 24]) - Rational(a, 2) if False else (Rational(9 - a, 2) if a < 9 else 1)
    v = simplify(integrate(f, (x, lo, hi)))
    # x in terms of u, and du/dx as a mark scheme writes it
    xu, dtxt = {'xsqrt': (u - a, 'du/dx = 1, x = u - %d' % a), 'xpow': (sqrt(u - a), 'du/dx = 2x, so x dx = du/2'), 'exp': (log(u - a), 'du/dx = e^x, so e^x dx = du'),
                'sincos': (acos(u), 'du/dx = -sin x, so sin x dx = -du'), 'xsqrtdef': ((u - a) / 2, 'du/dx = 2, so dx = du/2 and x = (u - %d)/2' % a)}[kind]
    gu = expand(simplify(f.subs(x, xu) * diff(xu, u))); ulo, uhi = simplify(xu.subs(u, u) * 0 + (f.subs(x, x) * 0) + {'xsqrt': lo + a, 'xpow': lo ** 2 + a, 'exp': exp(lo) + a, 'sincos': cos(lo), 'xsqrtdef': 2 * lo + a}[kind]), simplify({'xsqrt': hi + a, 'xpow': hi ** 2 + a, 'exp': exp(hi) + a, 'sincos': cos(hi), 'xsqrtdef': 2 * hi + a}[kind])
    Gu = integrate(gu, u)
    assert abs(N(Gu.subs(u, uhi) - Gu.subs(u, ulo) - v)) < 1e-9
    U = lambda e: F(e).replace('x', 'u')
    return Q(I4, 'Integration by substitution', rng.choice(['hard', 'exam']), 'Use the substitution %s to find the exact value of\nint_%s^%s %s dx' % (sub, F(lo), F(hi), F(f)),
             scheme=[['B1', dtxt], ['M1', 'rewrites the integral in terms of u: \\int %s du' % (('(' + U(gu.subs(u, x)) + ')') if isinstance(gu, Add) else U(gu.subs(u, x)))], ['B1', 'changes the limits: u = %s and u = %s' % (F(ulo), F(uhi))], ['M1', 'integrates in u: [%s] from %s to %s' % (U(Gu.subs(u, x)), F(ulo), F(uhi))], ['A1', F(nsimplify(v)) if v.is_number else F(v)]])

def subst_show(rng):
    a = R(rng, 2, 9)
    f = 1 / (x * (1 + sqrt(x)))
    lo, hi = 1, a * a
    v = simplify(integrate(f, (x, lo, hi)))
    return Q(I4, 'Integration by substitution', 'exam', 'Using the substitution u = sqrt(x), show that\nint_1^%d 1/(x(1 + sqrt(x))) dx = %s' % (a * a, F(v)),
             scheme=[['B1', 'dx = 2u du'], ['M1', 'int 2/(u(1 + u)) du'], ['M1', 'partial fractions 2/u - 2/(1 + u)'], ['M1', 'limits 1 and %d' % a], ['A1', F(v)]])

def mixed_method(rng):
    a = R(rng, 1, 3)
    f = rng.choice([x ** 3 * exp(x ** 2), sin(x) ** 3, x * sec(x) ** 2, exp(a * x) * sin(x), log(x) / x ** 2, x ** 3 * sqrt(1 + x ** 2)])
    res = integrate(f, x)
    how = {x ** 3 * exp(x ** 2): ('u = x^2, du = 2x dx: (1/2)\\int u e^u du', 'parts on u e^u: (1/2)(u e^u - e^u)'),
           sin(x) ** 3: ('sin^3 x = sin x(1 - cos^2 x), u = cos x: -\\int (1 - u^2) du', '-u + u^3/3, with u = cos x'),
           x * sec(x) ** 2: ('parts, u = x, dv/dx = sec^2 x: x tan x - \\int tan x dx', '\\int tan x dx = ln|sec x|'),
           exp(a * x) * sin(x): ('parts twice, I = \\int e^(%dx) sin x dx' % a if a > 1 else 'parts twice, I = \\int e^x sin x dx', 'I = %s I + ..., so (1 + %s)I = e^(%sx)(%s)' % ('-' + str(a * a) if a > 1 else '-', a * a, '' if a == 1 else a, F(expand(simplify(res * exp(-a * x) * (a * a + 1)))))),
           log(x) / x ** 2: ('parts, u = ln x, dv/dx = x^-2, v = -1/x: -(ln x)/x + \\int 1/x^2 dx', '\\int 1/x^2 dx = -1/x'),
           x ** 3 * sqrt(1 + x ** 2): ('u = 1 + x^2, du = 2x dx, x^2 = u - 1: (1/2)\\int (u - 1)u^(1/2) du', '(1/2)((2/5)u^(5/2) - (2/3)u^(3/2)), with u = 1 + x^2')}[f]
    return Q(I4, 'Mixed and choosing a method', 'exam', 'Find\n\\int %s dx' % F(f), scheme=[['M1', how[0]], ['M1', how[1]], ['A1', F(simplify(res)) + ' + c oe']])

# ---------- 1.8.5 Partial fractions in integration ----------
I5 = '1.8.5 Partial fractions in integration'
def pf_int(rng):
    a, b = rng.sample([1, 2, 3, -1, -2], 2); A_, B_ = R(rng, 1, 5), R(rng, -5, 5, (0,))
    e = A_ / (x + a) + B_ / (x + b)
    num_, den = fraction(together(e)); num_ = expand(num_)
    lo = max(-a, -b) + 1; hi = lo + R(rng, 1, 3)
    v = simplify(integrate(e, (x, lo, hi)))
    v2 = expand_log(logcombine(v, force=True), force=True)
    return Q(I5, 'Definite integrals and exact answers', 'hard', 'f(x) = (%s)/(%s)' % (F(num_), F(factor(den))), parts=[
        ('Express f(x) in partial fractions.', [['M1', 'A/(%s) + B/(%s), substitutes x = %d and x = %d or compares coefficients' % (F(x + a), F(x + b), -a, -b)], ['A1', F(e)]]),
        ('Hence find the exact value of int_%d^%d f(x) dx, giving your answer in the form ln k.' % (lo, hi), [['M1', 'integrates to ln terms: %s' % F(integrate(e, x))], ['M1', 'uses limits %d and %d and log laws to combine' % (lo, hi)], ['A1', 'ln(' + F(simplify(exp(v))) + ')']])])

def pf_indef(rng):
    a, b = rng.sample([1, 2, 3, 4, -1, -3], 2); A_, B_ = R(rng, 1, 6), R(rng, -6, 6, (0,))
    e = A_ / (x - a) + B_ / (x - b)
    num_, den = fraction(together(e)); num_ = expand(num_)
    return Q(I5, 'Indefinite integrals', 'standard', 'Find\n\\int (%s)/(%s) dx' % (F(num_), F(expand(den))), scheme=[['M1', 'factorises the denominator to (%s)(%s) and writes A/(%s) + B/(%s)' % (F(x - a), F(x - b), F(x - a), F(x - b))], ['A1', F(e)], ['M1', 'integrates to ln: A ln(%s) + B ln(%s) form' % (F(x - a), F(x - b))], ['A1', ' '.join([F(integrate(t_, x)) if i_ == 0 else (('- ' + F(-integrate(t_, x))) if t_.as_coeff_Mul()[0] < 0 else '+ ' + F(integrate(t_, x))) for i_, t_ in enumerate(Add.make_args(e))]) + ' + c']])

def pf_improper_int(rng):
    a = R(rng, 1, 3); b = R(rng, 1, 4)
    e = 1 + Rational(a, 1) / (x + b) - Rational(a, 1) / (x + b + 1)
    num_, den = fraction(together(e)); num_ = expand(num_); den = expand(den)
    v = simplify(integrate(e, (x, 0, 2)))
    return Q(I5, 'Areas and applications', 'exam', 'The region R is bounded by the curve y = (%s)/(%s), the coordinate axes and the line x = 2.\nShow that the area of R is %s, where you should simplify the logarithm.' % (F(num_), F(den), F(v)),
             scheme=[['M1', 'divides: 1 + %d/((%s)(%s))' % (a, F(x + b), F(x + b + 1))], ['M1', 'partial fractions: %d/((%s)(%s)) = A/(%s) + B/(%s)' % (a, F(x + b), F(x + b + 1), F(x + b), F(x + b + 1))], ['A1', F(e)], ['M1', '[x + %sln(%s) - %sln(%s)] from 0 to 2' % ('' if a == 1 else '%d ' % a, F(x + b), '' if a == 1 else '%d ' % a, F(x + b + 1))], ['A1', F(v)]])

# ---------- 1.8.6 Differential equations ----------
I6 = '1.8.6 Differential equations'
def de_sep(rng):
    kind = rng.choice(['xy', 'ey', 'y2', 'lin'])
    X0, Y0 = 0, R(rng, 1, 5)
    a = R(rng, 1, 4)
    if kind == 'xy':
        rhs = a * x * y; sol = Y0 * exp(Rational(a, 2) * x ** 2); txt = 'dy/dx = %sxy' % ('' if a == 1 else a)
    elif kind == 'ey':
        rhs = exp(x - y); sol = log(exp(x) + exp(Y0) - 1); txt = 'dy/dx = e^(x - y)'
    elif kind == 'y2':
        rhs = a * y ** 2; Y0 = rng.choice([1, 2]); sol = 1 / (Rational(1, Y0) - a * x); txt = 'dy/dx = %sy^2' % ('' if a == 1 else a)
    else:
        rhs = (y + a) * cos(x); sol = (Y0 + a) * exp(sin(x)) - a; txt = 'dy/dx = (y + %d)cos x' % a
    assert simplify(diff(sol, x) - rhs.subs(y, sol)) == 0
    sep, both = {'xy': ('\\int 1/y dy = \\int %s dx' % F(a * x), 'ln y = %s + c' % F(a * x ** 2 / 2)), 'ey': ('\\int e^y dy = \\int e^x dx', 'e^y = e^x + c'),
                 'y2': ('\\int y^-2 dy = \\int %d dx' % a, '-1/y = %s + c' % F(a * x)), 'lin': ('\\int 1/(y + %d) dy = \\int cos x dx' % a, 'ln(y + %d) = sin x + c' % a)}[kind]
    return Q(I6, 'Separating variables', 'hard', 'Find the particular solution of the differential equation\n%s\nfor which y = %d when x = 0, giving your answer in the form y = f(x).' % (txt, Y0),
             scheme=[['M1', 'separates the variables: ' + sep], ['A1', both], ['M1', 'uses x = 0, y = %d to find the constant' % Y0], ['A1', 'y = ' + F(sol)]])

def de_model(rng):
    T_ = R(rng, 15, 25); th0 = R(rng, 70, 95); t1 = R(rng, 3, 10); th1 = R(rng, T_ + 20, th0 - 5)
    kk = math.log((th0 - T_) / (th1 - T_)) / t1
    tgt = R(rng, T_ + 5, th1 - 3)
    tt = math.log((th0 - T_) / (tgt - T_)) / kk
    return Q(I6, 'Modelling with differential equations', 'exam', 'A hot drink is placed in a room at %d degrees C. The temperature theta degrees C of the drink t minutes later satisfies\ndtheta/dt = -k(theta - %d)\nwhere k is a positive constant. Initially theta = %d. After %d minutes theta = %d.' % (T_, T_, th0, t1, th1), parts=[
        ('Solve the differential equation to show that theta = %d + %d e^(-kt).' % (T_, th0 - T_), [['M1', 'separates: int 1/(theta - %d) dtheta = int -k dt' % T_], ['A1', 'ln(theta - %d) = -kt + c' % T_], ['M1', 'uses t = 0, theta = %d: c = ln %d' % (th0, th0 - T_)], ['A1', 'theta - %d = %d e^(-kt), so theta = %d + %d e^(-kt), cso' % (T_, th0 - T_, T_, th0 - T_)]]),
        ('Find the value of k to 3 significant figures.', [['M1', '%d = %d e^(-%dk)' % (th1 - T_, th0 - T_, t1)], ['A1', 'k = ' + num(kk)]]),
        ('Find the time at which the temperature is %d degrees C.' % tgt, [['M1', 'e^(-kt) = %s' % F(Rational(tgt - T_, th0 - T_))], ['A1', 't = ' + num(tt) + ' minutes']])])

def de_logistic(rng):
    Kc = rng.choice([100, 200, 500, 1000]); P0 = Kc // rng.choice([4, 5, 10]); a = rng.choice([Rational(1, 10), Rational(1, 5), Rational(1, 2)])
    P = Kc / (1 + (Kc / P0 - 1) * exp(-a * t))
    return Q(I6, 'Modelling with differential equations', 'exam', 'The population P of a species at time t years satisfies\ndP/dt = %s P(%d - P)/%d\nGiven that P = %d when t = 0,' % (F(a), Kc, Kc, P0), parts=[
        ('Express %d/(P(%d - P)) in partial fractions.' % (Kc, Kc), [['M1', 'A/P + B/(%d - P)' % Kc], ['A1', '1/P + 1/(%d - P)' % Kc]]),
        ('Hence show that P = %d/(1 + %d e^(-%s t)).' % (Kc, Kc // P0 - 1, F(a)), [['M1', 'separates variables: \\int %d/(P(%d - P)) dP = \\int %s dt' % (Kc, Kc, F(a))], ['M1', 'ln P - ln(%d - P) = %s t + c' % (Kc, F(a))], ['M1', 'uses t = 0, P = %d: c = ln(%s)' % (P0, F(Rational(P0, Kc - P0)))], ['A1', 'P/(%d - P) = %s e^(%s t), rearranged to P = %d/(1 + %d e^(-%s t)), cso' % (Kc, F(Rational(P0, Kc - P0)), F(a), Kc, Kc // P0 - 1, F(a))]]),
        ('State the long-term population.', [['B1', str(Kc)]])])

def de_tank(rng):
    a = R(rng, 1, 4); h0 = rng.choice([4, 9, 16, 25]); kk = Rational(R(rng, 1, 5), 10)
    tt = 2 * sqrt(h0) / kk
    return Q(I6, 'Separating variables', 'exam', 'Water leaks from a tank. The depth h m of water after t hours satisfies dh/dt = -%s sqrt(h). Initially the depth is %d m.' % (F(kk), h0), parts=[
        ('Solve the differential equation to find h in terms of t.', [['M1', 'separates: int h^(-1/2) dh = -%s int dt' % F(kk)], ['A1', '2 sqrt(h) = -%s t + c' % F(kk)], ['A1', 'h = (%s - %s t)^2' % (F(sqrt(h0)), F(kk / 2))]]),
        ('Find the time taken for the tank to empty.', [['M1', 'h = 0'], ['A1', F(tt) + ' hours']])])

# ---------- 1.9.x numerical ----------
N0 = '1.9.0 Locating roots'
def cos_change(rng):
    a, b = R(rng, 1, 5), R(rng, 1, 9)
    fs = [x ** 3 - a * x - b, exp(x) - a * x - 1 if a > 1 else None, x ** 2 - b * sin(x) if b > 1 else None, log(x) + x - a]
    f = rng.choice([v for v in fs if v is not None])
    fn = lambdify(x, f)
    for lo in [i / 10 for i in range(1, 60)]:
        try:
            if fn(lo) * fn(lo + 0.1) < 0: break
        except Exception: continue
    else: return None
    hi = lo + 0.1
    return Q(N0, 'Change of sign', 'easy', 'f(x) = %s\nShow that the equation f(x) = 0 has a root between x = %s and x = %s.' % (F(f), dp(lo, 1), dp(hi, 1)),
             scheme=[['M1', 'f(%s) = %s and f(%s) = %s' % (dp(lo, 1), num(fn(lo)), dp(hi, 1), num(fn(hi)))], ['A1', 'change of sign and f is continuous on [%s, %s], so a root lies between them' % (dp(lo, 1), dp(hi, 1))]], style='skill')

def cos_fail(rng):
    a = R(rng, 1, 5)
    return Q(N0, 'When change of sign fails', 'standard', 'f(x) = 1/(x - %d) + 1\n%s' % (a, 'Show that f(%s) and f(%s) have different signs, and explain why this does not show that there is a root between them.' % (dp(a - 0.5, 1), dp(a + 0.5, 1))),
             scheme=[['M1', 'f(%s) = -1 and f(%s) = 3' % (dp(a - 0.5, 1), dp(a + 0.5, 1))], ['A1', 'f is not continuous at x = %d (vertical asymptote), so the sign change does not imply a root' % a]])

def cos_upper(rng):
    a, b = R(rng, 2, 6), R(rng, 1, 5)
    f = x ** 3 + a * x ** 2 - b * 10
    rts = [v for v in Poly(f, x).nroots() if v.is_real and v > 0]
    if not rts: return None
    rt = float(rts[0])
    lo = math.floor(rt * 100) / 100; hi = lo + 0.01
    fn = lambdify(x, f)
    if fn(lo - 0.005) * fn(lo + 0.005) < 0: return None
    lb, ub = round(rt - 0.005 if False else math.floor(rt * 100 + 0.5) / 100 - 0.005, 3), round(math.floor(rt * 100 + 0.5) / 100 + 0.005, 3)
    return Q(N0, 'Change of sign', 'hard', 'f(x) = %s\nThe equation f(x) = 0 has a positive root alpha. Show that alpha = %s correct to 2 decimal places.' % (F(f), dp(math.floor(rt * 100 + 0.5) / 100, 2)),
             scheme=[['M1', 'chooses the interval [%s, %s]' % (dp(lb, 3), dp(ub, 3))], ['M1', 'f(%s) = %s, f(%s) = %s' % (dp(lb, 3), num(fn(lb)), dp(ub, 3), num(fn(ub)))], ['A1', 'change of sign and continuity, so alpha = %s to 2 d.p.' % dp(math.floor(rt * 100 + 0.5) / 100, 2)]])

N1 = '1.9.1 Iteration'
def iterate(rng):
    a, b = R(rng, 2, 9), R(rng, 1, 5)
    kind = rng.choice(['cbrt', 'sqrt', 'ln'])
    if kind == 'cbrt': g = (a * x + b) ** Rational(1, 3); f = x ** 3 - a * x - b; x0 = 2
    elif kind == 'sqrt': g = sqrt(a + b / x); f = x ** 3 - a * x - b; x0 = 2
    else: g = log(a * x + b); f = exp(x) - a * x - b; x0 = 2
    gn = lambdify(x, g)
    xs = [x0]
    for _ in range(40): xs.append(gn(xs[-1]))
    if abs(xs[-1] - xs[-2]) > 1e-9: return None
    return Q(N1, 'Fixed-point iteration', 'standard', 'f(x) = %s' % F(f), parts=[
        ('Show that f(x) = 0 can be rearranged into the form x = %s.' % F(g), [['M1', {'cbrt': 'x^3 = %s, then takes the cube root' % F(a * x + b), 'sqrt': 'x^3 = %s, divides by x: x^2 = %s' % (F(a * x + b), F(a + b / x)), 'ln': 'e^x = %s, then takes ln' % F(a * x + b)}[kind]], ['A1', 'x = %s, cso' % F(g)]]),
        ('Using the iteration formula x_(n+1) = %s with x_1 = %d, find x_2, x_3 and x_4 to 4 decimal places.' % (F(g).replace('x', 'x_n'), x0), [['M1', 'x_2 = %s' % F(g).replace('x', '2')], ['A1', 'x_2 = %s' % dp(xs[1], 4)], ['A1', 'x_3 = %s, x_4 = %s' % (dp(xs[2], 4), dp(xs[3], 4))]]),
        ('Find the root to 3 decimal places, showing your interval check.', [['M1', 'evaluates f at %s and %s' % (dp(xs[-1] - 0.0005, 4), dp(xs[-1] + 0.0005, 4))], ['A1', dp(xs[-1], 3)]])])

def iter_diag(rng):
    kind = rng.choice(['staircase', 'cobweb'])
    return Q(N1, 'Convergence and diagrams', 'standard', 'Explain what is meant by a %s diagram for the iteration x_(n+1) = g(x_n), and state the condition on g\'(x) near the root for convergence.' % kind,
             scheme=[['B1', '%s: lines drawn between y = g(x) and y = x %s' % (kind, 'approaching the root from one side' if kind == 'staircase' else 'spiralling around the root')], ['B1', 'converges if |g\'(x)| < 1 near the root; %s' % ('0 < g\'(x) < 1 gives a staircase' if kind == 'staircase' else '-1 < g\'(x) < 0 gives a cobweb')]], style='skill')

def iter_fail(rng):
    a, b = R(rng, 2, 6), R(rng, 1, 5)
    g = (x ** 3 - b) / a
    f = x ** 3 - a * x - b
    rts = sorted(float(v) for v in Poly(f, x).nroots() if v.is_real)
    big = rts[-1]
    gd = 3 * big ** 2 / a
    if gd <= 1: return None
    return Q(N1, 'Convergence and diagrams', 'hard', 'The equation %s = 0 has a root alpha = %s to 3 decimal places.\nExplain why the iteration x_(n+1) = (x_n^3 - %d)/%d will not converge to alpha, however close x_1 is to alpha.' % (F(f), dp(big, 3), b, a),
             scheme=[['M1', 'g\'(x) = ' + F(3 * x ** 2 / a)], ['M1', 'g\'(alpha) = %s' % dp(gd, 3)], ['A1', '|g\'(alpha)| > 1 so the iteration diverges']])

N2 = '1.9.2 Newton-Raphson'
def nr(rng):
    a, b = R(rng, 2, 9), R(rng, 1, 6)
    f = rng.choice([x ** 3 - a * x - b, exp(x) - a * x, x ** 2 - b * cos(x) if b > 1 else x ** 2 - 3 * cos(x), log(x) + x ** 2 - a])
    fn = lambdify(x, f); fd = lambdify(x, diff(f, x))
    x0 = rng.choice([1.5, 2, 2.5, 3, 1])
    try:
        x1 = x0 - fn(x0) / fd(x0); x2 = x1 - fn(x1) / fd(x1)
    except Exception: return None
    if not (0 < x1 < 20): return None
    return Q(N2, 'Newton-Raphson', 'standard', 'f(x) = %s' % F(f), parts=[
        ("Find f'(x).", [['B1', "f'(x) = " + F(diff(f, x))]]),
        ('Taking x_0 = %g as a first approximation to a root of f(x) = 0, apply the Newton-Raphson method twice to find x_2, giving your answer to 3 decimal places.' % x0, [['M1', "x_1 = %g - f(%g)/f'(%g)" % (x0, x0, x0)], ['A1', 'x_1 = ' + dp(x1, 4)], ['A1', 'x_2 = ' + dp(x2, 3)]])])

def nr_fail(rng):
    a = R(rng, 2, 6)
    f = x ** 3 - 3 * a ** 2 * x + R(rng, 1, 5)
    return Q(N2, 'When Newton-Raphson fails', 'hard', 'f(x) = %s\nExplain why x_0 = %d cannot be used as a first approximation when applying the Newton-Raphson method to f(x) = 0.' % (F(f), a),
             scheme=[['M1', "f'(x) = %s, f'(%d) = 0" % (F(diff(f, x)), a)], ['A1', 'stationary point: division by zero, tangent is parallel to the x-axis']])

N3 = '1.9.3 Trapezium rule'
def trap(rng):
    a = R(rng, 1, 4); kind = rng.choice(['sqrt', 'ln', 'exp', 'recip'])
    f = {'sqrt': sqrt(x ** 2 + a), 'ln': log(x + a), 'exp': exp(-x ** 2 / a), 'recip': 1 / (1 + x ** 3)}[kind]
    lo = 0; hi = rng.choice([1, 2]); nn = rng.choice([4, 5]) if hi == 1 else rng.choice([4])
    h = Rational(hi - lo, nn)
    xs = [lo + i * h for i in range(nn + 1)]; ys = [float(f.subs(x, v)) for v in xs]
    T_ = float(h) / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1]))
    true = float(Integral(f, (x, lo, hi)).evalf())
    conc = diff(f, x, 2)
    return Q(N3, 'Trapezium rule', 'standard', 'y = %s' % F(f), parts=[
        ('Complete a table of values of y for x = %s, giving values to 4 decimal places.' % ', '.join(F(v) for v in xs), [['B1', 'y values: ' + ', '.join(dp(v, 4) for v in ys)]]),
        ('Use the trapezium rule with all the values in your table to find an estimate for int_%d^%d %s dx, giving your answer to 3 decimal places.' % (lo, hi, F(f)), [['B1', 'h = ' + F(h)], ['M1', 'h/2 (y_0 + y_%d + 2(sum of the others))' % nn], ['A1', dp(T_, 3)]]),
        ('Explain how the estimate could be improved.', [['B1', 'use more strips (smaller h)']])], style=rng.choice(['skill', 'exam']))

def trap_err(rng):
    a = R(rng, 1, 4)
    f = x ** 2 + a if rng.random() < 0.5 else sqrt(x + a)
    lo, hi, nn = 0, 2, 4
    h = Rational(hi - lo, nn); xs = [lo + i * h for i in range(nn + 1)]; ys = [float(f.subs(x, v)) for v in xs]
    T_ = float(h) / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1]))
    true = integrate(f, (x, lo, hi))
    over = 'overestimate' if diff(f, x, 2).subs(x, 1) > 0 else 'underestimate'
    return Q(N3, 'Accuracy of the trapezium rule', 'hard', 'Use the trapezium rule with 4 strips to estimate int_0^2 %s dx, giving your answer to 4 significant figures.\nFind the exact value of the integral by integration, hence find the percentage error of the estimate, and explain whether the estimate is an overestimate or an underestimate.' % F(f),
             scheme=[['M1', 'h = 0.5 and the trapezium rule'], ['A1', num(T_, 4)], ['M1', 'exact value ' + F(simplify(true))], ['A1', 'percentage error ' + num(abs(T_ - float(true)) / float(true) * 100, 2) + '%'], ['B1', over + ', because the curve is ' + ('convex' if over == 'overestimate' else 'concave')]])

N4 = '1.9.4 Numerical methods in context'
def nm_ctx(rng):
    a = R(rng, 2, 6); b = R(rng, 10, 40)
    # height of rocket h = b t - a t^2 ... use h = 20 t e^(-t/2) + ... simpler: H(t) = b t e^(-0.4 t) - a
    k_ = rng.choice([0.2, 0.3, 0.4, 0.5])
    H = b * t * exp(-k_ * t) - a
    fn = lambdify(t, H); fd = lambdify(t, diff(H, t))
    t0 = 0.5
    # find late root
    late = None
    for s_ in [i / 10 for i in range(5, 400)]:
        if fn(s_) > 0 and fn(s_ + 0.1) < 0: late = s_; break
    if late is None: return None
    x0 = round(late)
    if x0 <= 0: return None
    x1 = x0 - fn(x0) / fd(x0)
    return Q(N4, 'Numerical methods in context', 'exam', 'The height above the ground, H m, of a model rocket t seconds after launch is modelled by\nH = %d t e^(-%gt) - %d' % (b, k_, a), parts=[
        ('Show that the rocket lands between t = %s and t = %s.' % (dp(late, 1), dp(late + 0.1, 1)), [['M1', 'H(%s) = %s, H(%s) = %s' % (dp(late, 1), num(fn(late)), dp(late + 0.1, 1), num(fn(late + 0.1)))], ['A1', 'sign change and H is continuous, so H = 0 (the rocket lands) between t = %s and t = %s' % (dp(late, 1), dp(late + 0.1, 1))]]),
        ('Using t_0 = %d, apply the Newton-Raphson method once to find an improved estimate of the landing time, to 3 decimal places.' % x0, [['M1', 'dH/dt = ' + F(diff(H, t))], ['M1', 't_1 = %d - H(%d)/H\'(%d) = %d - (%s)/(%s)' % (x0, x0, x0, x0, num(fn(x0), 4), num(fd(x0), 4))], ['A1', dp(x1, 3)]]),
        ('Give one criticism of the model.', [['B1', 'e.g. H is negative at t = 0, so the model starts below ground; ignores air resistance']])])

def nm_area(rng):
    a = R(rng, 2, 5)
    f = 10 * sin(pi * x / a) * exp(-x / 10) if False else sqrt(1 + x ** 3)
    xs = [0, 0.5, 1, 1.5, 2]; ys = [float(f.subs(x, v)) for v in xs]
    T_ = 0.25 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1]))
    w = R(rng, 2, 8)
    return Q(N4, 'Numerical methods in context', 'hard', 'The cross-section of a river channel is modelled as the region between the x-axis and the curve y = sqrt(1 + x^3), 0 <= x <= 2, where x and y are in metres. Water flows through the channel at %d m s^-1.' % w, parts=[
        ('Use the trapezium rule with 4 strips to estimate the area of the cross-section, to 3 significant figures.', [['B1', 'y values ' + ', '.join(dp(v, 4) for v in ys)], ['M1', 'trapezium rule with h = 0.5'], ['A1', num(T_) + ' m^2']]),
        ('Hence estimate the volume of water flowing through the channel each minute.', [['M1', 'area x %d x 60' % w], ['A1', num(T_ * w * 60) + ' m^3']])]) if True else None

# ---------- 1.10 vectors ----------
V0 = '1.10.0 Vectors in 2D and 3D'
def vec(v): return '(' + ', '.join(F(c) for c in v) + ')' if False else ' '.join([]) or (F(v[0]) + 'i ' + ('+ ' + F(v[1]) if v[1] >= 0 else '- ' + F(-v[1])) + 'j' + ((' ' + ('+ ' + F(v[2]) if v[2] >= 0 else '- ' + F(-v[2])) + 'k') if len(v) > 2 else '')).replace(' 1i', ' i').replace(' 1j', ' j').replace(' 1k', ' k')
def V(v):
    out = []
    for c, u_ in zip(v, 'ijk'):
        if c == 0: continue
        a = abs(c); s = ('' if a == 1 else F(a)) + u_
        out.append(('-' if c < 0 else '') + s if not out else ('- ' if c < 0 else '+ ') + s)
    return ' '.join(out) if out else '0'
def vbasics(rng):
    a = [R(rng, -6, 6) for _ in range(3)]; b = [R(rng, -6, 6) for _ in range(3)]
    p, q = R(rng, 2, 4), R(rng, -3, 3, (0,))
    res = [p * a[i] + q * b[i] for i in range(3)]
    return Q(V0, 'Vector arithmetic', 'easy', 'a = %s and b = %s.\nFind %da %s.' % (V(a), V(b), p, tm(q, 'b').replace(' b', 'b') if abs(q) != 1 else tm(q, 'b')),
             scheme=[['M1', 'component-wise: (%s)i + (%s)j + (%s)k' % tuple('%d(%d) %s %d(%d)' % (p, a[i], '+' if q > 0 else '-', abs(q), b[i]) for i in range(3))], ['A1', V(res)]], style='skill')

def vparallel(rng):
    a = [R(rng, -5, 5, (0,)) for _ in range(3)]; m = rng.choice([2, 3, -2, -3])
    b = [m * c for c in a]
    i = rng.randrange(3); j = (i + 1) % 3
    bq = list(b); bq[i] = symbols('p'); bq[j] = symbols('q')
    txt = ' '.join(['', ''])
    parts_ = []
    for k_ in range(3):
        c_ = bq[k_]; u_ = 'ijk'[k_]
        if isinstance(c_, Symbol): parts_.append(('' if not parts_ else '+ ') + str(c_) + u_)
        else: parts_.append((('-' if c_ < 0 else '') if not parts_ else ('- ' if c_ < 0 else '+ ')) + ('' if abs(c_) == 1 else F(abs(c_))) + u_)
    return Q(V0, 'Parallel vectors', 'standard', 'The vectors %s and %s are parallel.\nFind the values of the constants p and q.' % (V(a), ' '.join(parts_)),
             scheme=[['M1', 'second vector = lambda x first, lambda = ' + F(m)], ['A1', 'p = ' + F(b[i])], ['A1', 'q = ' + F(b[j])]])

V1 = '1.10.1 Magnitude and direction'
def vmag(rng):
    trip = rng.choice([(2, 3, 6), (1, 4, 8), (2, 6, 9), (4, 4, 7), (1, 2, 2), (2, 10, 11), (3, 4, 12), (6, 6, 7)])
    s = [rng.choice([1, -1]) * c for c in trip[:3]]; rng.shuffle(s)
    m = sqrt(sum(c * c for c in s))
    return Q(V1, 'Magnitude and unit vectors', 'easy', 'The vector v = %s.\nFind |v| and a unit vector in the direction of v.' % V(s), scheme=[['M1', '|v| = sqrt(%s)' % ' + '.join('(%d)^2' % c for c in s) if any(c < 0 for c in s) else '|v| = sqrt(%s)' % ' + '.join('%d^2' % c for c in s)], ['A1', '|v| = ' + F(m)], ['A1', '(1/%s)(%s)' % (F(m), V(s))]], style='skill')

def vangle(rng):
    a = [R(rng, -5, 5, (0,)), R(rng, -5, 5, (0,))]
    ax = rng.choice(['i', 'j'])
    ang = math.degrees(math.atan2(a[1], a[0]))
    with_i = ang if ax == 'i' else math.degrees(math.acos(a[1] / math.hypot(*a)))
    val = abs(with_i) if ax == 'i' else with_i
    return Q(V1, 'Direction', 'standard', 'Find the angle between the vector %s and the positive %s-direction, to 1 decimal place.' % (V(a + [0]), ax),
             scheme=[['M1', ('tan theta = %d/%d, then adjusts for the quadrant' % (abs(a[1]), abs(a[0]))) if ax == 'i' else 'cos theta = %d/sqrt(%d)' % (a[1], a[0] ** 2 + a[1] ** 2)], ['A1', dp(val, 1) + ' degrees']])

def v3dangle(rng):
    a = [R(rng, -6, 6, (0,)) for _ in range(3)]; ax = rng.randrange(3)
    m = math.sqrt(sum(c * c for c in a)); ang = math.degrees(math.acos(a[ax] / m))
    return Q(V1, 'Direction', 'hard', 'Find the angle that the vector %s makes with the positive %s-axis, to 1 decimal place.' % (V(a), 'xyz'[ax]),
             scheme=[['M1', 'cos theta = %d/sqrt(%d)' % (a[ax], sum(c * c for c in a))], ['A1', dp(ang, 1) + ' degrees']])

V2 = '1.10.2 Vector operations'
def vops(rng):
    a = [R(rng, -5, 5) for _ in range(3)]; b = [R(rng, -5, 5) for _ in range(3)]; c = R(rng, 2, 4)
    if a == b: return None
    lam = symbols('lambda')
    s_ = [a[i] + lam * b[i] for i in range(3)]
    tgt = R(rng, -3, 3); mag2 = sum((a[i] + tgt * b[i]) ** 2 for i in range(3))
    sols = solve(sum(v ** 2 for v in s_) - mag2, lam)
    if sum(v * v for v in b) == 0: return None
    return Q(V2, 'Combining vectors', 'hard', 'a = %s and b = %s.\nGiven that |a + lambda b| = sqrt(%d), find the possible values of lambda.' % (V(a), V(b), mag2),
             scheme=[['M1', 'a + lambda b = (%s)i + (%s)j + (%s)k' % tuple(F(v) for v in s_)], ['M1', 'sum of squares = %d' % mag2], ['A1', 'lambda = ' + ' or '.join(F(v) for v in sols)]])

def vgeo(rng):
    return Q(V2, 'Vector geometry', 'exam', 'OABC is a parallelogram with OA = a and OC = c. M is the midpoint of AB and the line OM meets AC at P.\nGiven that OP = mu OM and AP = lambda AC, find the values of mu and lambda.',
             scheme=[['B1', 'OM = a + 1/2 c'], ['M1', 'OP = a + lambda(c - a)'], ['M1', 'mu(a + 1/2 c) = (1 - lambda)a + lambda c, so mu = 1 - lambda and mu/2 = lambda'], ['A1', 'mu = 2/3'], ['A1', 'lambda = 1/3']]) if rng.random() < 0.2 else None

def vgeo2(rng):
    p, q = rng.choice([(1, 2), (1, 3), (2, 3), (1, 1), (3, 1), (2, 1)])
    # OAB triangle, P divides AB in p:q, find OP
    return Q(V2, 'Vector geometry', 'standard', 'In triangle OAB, OA = a and OB = b. The point P lies on AB with AP : PB = %d : %d.\nFind OP in terms of a and b.' % (p, q),
             scheme=[['M1', 'OP = a + %s(b - a)' % F(Rational(p, p + q))], ['A1', 'OP = %s a + %s b' % (F(Rational(q, p + q)), F(Rational(p, p + q)))]], style='skill')

V3 = '1.10.3 Position vectors'
def vpos(rng):
    A_ = [R(rng, -6, 6) for _ in range(3)]; B_ = [R(rng, -6, 6) for _ in range(3)]
    if A_ == B_: return None
    AB = [B_[i] - A_[i] for i in range(3)]
    m = sqrt(sum(c * c for c in AB))
    p, q = rng.choice([(1, 2), (2, 1), (1, 3), (3, 2)])
    P = [A_[i] + Rational(p, p + q) * AB[i] for i in range(3)]
    return Q(V3, 'Position vectors and distances', 'standard', 'Relative to a fixed origin O, the points A and B have position vectors %s and %s respectively.' % (V(A_), V(B_)), parts=[
        ('Find the vector AB.', [['M1', 'AB = b - a = (%s) - (%s)' % (V(B_), V(A_))], ['A1', V(AB)]]),
        ('Find the exact distance AB.', [['A1', 'sqrt(%d) = %s' % (sum(c * c for c in AB), F(m)) if F(m) != 'sqrt(%d)' % sum(c * c for c in AB) else F(m)]]),
        ('The point P lies on AB such that AP : PB = %d : %d. Find the position vector of P.' % (p, q), [['M1', 'a + %s AB' % F(Rational(p, p + q))], ['A1', V(P)]])])

def vpara(rng):
    A_ = [R(rng, -5, 5) for _ in range(3)]; B_ = [R(rng, -5, 5) for _ in range(3)]; C_ = [R(rng, -5, 5) for _ in range(3)]
    D_ = [A_[i] + C_[i] - B_[i] for i in range(3)]
    return Q(V3, 'Position vectors and distances', 'hard', 'ABCD is a parallelogram. The points A, B and C have position vectors %s, %s and %s.\nFind the position vector of D.' % (V(A_), V(B_), V(C_)),
             scheme=[['M1', 'AD = BC, so d = a + c - b'], ['A1', V(D_)]])

V4 = '1.10.4 Vector problem solving'
def vtri(rng):
    A_ = [R(rng, -4, 4) for _ in range(3)]; B_ = [R(rng, -4, 4) for _ in range(3)]; C_ = [R(rng, -4, 4) for _ in range(3)]
    AB = Matrix([B_[i] - A_[i] for i in range(3)]); AC = Matrix([C_[i] - A_[i] for i in range(3)]); BC = AC - AB
    if AB.norm() == 0 or AC.norm() == 0 or BC.norm() == 0: return None
    ab, ac, bc = AB.norm(), AC.norm(), BC.norm()
    cosA = (ab ** 2 + ac ** 2 - bc ** 2) / (2 * ab * ac)
    if abs(float(cosA)) > 0.999: return None
    angA = math.degrees(math.acos(float(cosA)))
    area = 0.5 * float(ab) * float(ac) * math.sin(math.radians(angA))
    return Q(V4, 'Triangles and angles', 'exam', 'The points A, B and C have position vectors %s, %s and %s respectively.' % (V(A_), V(B_), V(C_)), parts=[
        ('Find the lengths AB, AC and BC, giving exact answers.', [['M1', 'AB = %s, AC = %s, BC = %s, then sqrt of the sum of squares' % (V(list(AB)), V(list(AC)), V(list(BC)))], ['A1', 'AB = %s, AC = %s, BC = %s' % (F(ab), F(ac), F(bc))]]),
        ('Find angle BAC, to 1 decimal place.', [['M1', 'cosine rule: cos A = (%s + %s - %s)/(2 x %s x %s)' % (F(ab ** 2), F(ac ** 2), F(bc ** 2), F(ab), F(ac))], ['A1', dp(angA, 1) + ' degrees']]),
        ('Find the area of triangle ABC, to 3 significant figures.', [['M1', '1/2 x %s x %s x sin %s' % (F(ab), F(ac), dp(angA, 1))], ['A1', num(area)]])])

def vforce(rng):
    F1 = [R(rng, -8, 8), R(rng, -8, 8)]; F2 = [R(rng, -8, 8), R(rng, -8, 8)]; m = R(rng, 2, 5)
    Rv = [F1[0] + F2[0], F1[1] + F2[1]]
    if Rv == [0, 0]: return None
    acc = [Rational(c, m) for c in Rv]
    return Q(V4, 'Vectors in mechanics', 'hard', 'Two forces F_1 = (%s) N and F_2 = (%s) N act on a particle of mass %d kg.' % (V(F1 + [0]), V(F2 + [0]), m), parts=[
        ('Find the resultant force.', [['M1', 'adds components: (%d + %d)i + (%d + %d)j' % (F1[0], F2[0], F1[1], F2[1])], ['A1', V(Rv + [0]) + ' N']]),
        ('Find the magnitude of the acceleration of the particle.', [['M1', 'a = F/m: |F| = sqrt(%d), a = sqrt(%d)/%d' % (Rv[0] ** 2 + Rv[1] ** 2, Rv[0] ** 2 + Rv[1] ** 2, m)], ['A1', F(sqrt(sum(c * c for c in acc))) + ' m s^-2']]),
        ('Find the angle between the resultant force and the vector i, to 1 decimal place.', [['M1', 'tan theta = %d/%d, adjusted for the quadrant' % (abs(Rv[1]), abs(Rv[0]))], ['A1', dp(abs(math.degrees(math.atan2(Rv[1], Rv[0]))), 1) + ' degrees']])])

def vcollinear(rng):
    A_ = [R(rng, -5, 5) for _ in range(3)]; d = [R(rng, -3, 3) for _ in range(3)]
    if d == [0, 0, 0]: return None
    l1, l2 = R(rng, 1, 3), R(rng, 4, 6)
    B_ = [A_[i] + l1 * d[i] for i in range(3)]; C_ = [A_[i] + l2 * d[i] for i in range(3)]
    return Q(V4, 'Collinearity', 'standard', 'The points A, B and C have position vectors %s, %s and %s.\nShow that A, B and C are collinear and find the ratio AB : BC.' % (V(A_), V(B_), V(C_)),
             scheme=[['M1', 'AB = %s, BC = %s' % (V([l1 * c for c in d]), V([(l2 - l1) * c for c in d]))], ['M1', 'BC = %sAB, so AB and BC are parallel, and they share the point B, so A, B and C are collinear' % ('' if l2 - l1 == l1 else F(Rational(l2 - l1, l1)) + ' ')], ['A1', 'AB : BC = %d : %d' % (l1 // gcd(l1, l2 - l1), (l2 - l1) // gcd(l1, l2 - l1))]])

def vops_par(rng):
    a = [R(rng, -5, 5) for _ in range(3)]; b = [R(rng, -4, 4) for _ in range(3)]
    i = rng.randrange(3)
    # a + lambda b has zero component i (parallel to a plane) -> choose component to vanish
    if b[i] == 0: return None
    lam_ = Rational(-a[i], b[i])
    res = [a[j] + lam_ * b[j] for j in range(3)]
    return Q(V2, 'Combining vectors', 'standard', 'a = %s and b = %s.\nFind the value of lambda for which a + lambda b is perpendicular to the %s-axis (has no %s component), and find the resulting vector.' % (V(a), V(b), 'xyz'[i], 'ijk'[i]),
             scheme=[['M1', '%d + %d lambda = 0' % (a[i], b[i])], ['A1', 'lambda = ' + F(lam_)], ['A1', V(res)]])

def vops_mag(rng):
    a = [R(rng, -6, 6, (0,)) for _ in range(2)] + [R(rng, -6, 6)]
    m2 = sum(c * c for c in a); kk = R(rng, 2, 5)
    return Q(V2, 'Combining vectors', 'easy', 'Given that v = %s, find the possible values of the constant k for which |kv| = %s.' % (V(a), F(kk * sqrt(m2))),
             scheme=[['M1', '|v| = ' + F(sqrt(m2))], ['A1', 'k = %d or k = -%d' % (kk, kk)]], style='skill')

def vops_sub(rng):
    a = [R(rng, -6, 6) for _ in range(3)]; b = [R(rng, -6, 6) for _ in range(3)]; c = [R(rng, -6, 6) for _ in range(3)]
    s_, t_ = R(rng, -3, 3, (0,)), R(rng, -3, 3, (0,))
    tgt = [s_ * a[i] + t_ * b[i] for i in range(3)]
    M = Matrix([[a[0], b[0]], [a[1], b[1]]])
    if M.det() == 0: return None
    return Q(V2, 'Combining vectors', 'hard', 'a = %s and b = %s.\nGiven that sa + tb = %s, find the values of the constants s and t.' % (V(a), V(b), V(tgt)),
             scheme=[['M1', 'components: %s' % ', '.join('%s = %d' % (F(a[i] * symbols('s') + b[i] * symbols('t')), tgt[i]) for i in range(3))], ['M1', 'solves the first two simultaneously'], ['A1', 's = %d, t = %d' % (s_, t_)], ['B1', 'checks the third: %s = %d' % (F(a[2] * s_ + b[2] * t_), tgt[2])]])

def cos_more(rng):
    a = R(rng, 2, 9)
    f = rng.choice([x ** 2 - a * cos(x) if False else None, sin(x) - x / a, exp(-x) - x / a, x * exp(x) - a, sqrt(x) - cos(x) * 0 - log(x + a) if False else x ** 4 - a * x - 1])
    if f is None: return None
    fn = lambdify(x, f)
    for lo in [i / 10 for i in range(1, 60)]:
        try:
            if fn(lo) * fn(lo + 0.1) < 0: break
        except Exception: continue
    else: return None
    hi = lo + 0.1
    return Q(N0, 'Change of sign', 'standard', 'f(x) = %s, where x is in radians where relevant.\nShow that f(x) = 0 has a root alpha in the interval [%s, %s], and state why the method is valid.' % (F(f), dp(lo, 1), dp(hi, 1)),
             scheme=[['M1', 'f(%s) = %s, f(%s) = %s' % (dp(lo, 1), num(fn(lo)), dp(hi, 1), num(fn(hi)))], ['A1', 'sign change and f is continuous on [%s, %s], so alpha lies in the interval' % (dp(lo, 1), dp(hi, 1))]])

def nm_ctx2(rng):
    a = R(rng, 20, 60); b = R(rng, 2, 6)
    P = a * log(t + 1) - b * t
    fn = lambdify(t, P); fd = lambdify(t, diff(P, t))
    late = None
    for s_ in [i / 10 for i in range(10, 2000)]:
        if fn(s_) > 0 and fn(s_ + 0.1) < 0: late = s_; break
    if late is None: return None
    x0 = round(late); x1 = x0 - fn(x0) / fd(x0)
    return Q(N4, 'Numerical methods in context', 'hard', 'The profit, P thousand pounds, of a new product t months after launch is modelled by\nP = %d ln(t + 1) - %dt' % (a, b), parts=[
        ('Find the time at which the profit is greatest, and the maximum profit, to 3 significant figures.', [['M1', 'dP/dt = %d/(t + 1) - %d = 0' % (a, b)], ['A1', 't = ' + F(Rational(a, b) - 1)], ['A1', 'P = ' + num(fn(a / b - 1))]]),
        ('Show that the profit falls to zero between t = %s and t = %s.' % (dp(late, 1), dp(late + 0.1, 1)), [['M1', 'P(%s) = %s, P(%s) = %s' % (dp(late, 1), num(fn(late)), dp(late + 0.1, 1), num(fn(late + 0.1)))], ['A1', 'sign change and P is continuous, so P = 0 between t = %s and t = %s' % (dp(late, 1), dp(late + 0.1, 1))]]),
        ('Use one iteration of the Newton-Raphson method with t_0 = %d to estimate this time to 2 decimal places.' % x0, [['M1', 't_1 = %d - P(%d)/P\'(%d) = %d - (%s)/(%s)' % (x0, x0, x0, x0, num(fn(x0), 4), num(fd(x0), 4))], ['A1', dp(x1, 2)]])])

def register(B):
    for f, c in [(ft_curve, 18), (ft_basic, 14), (ft_split, 10),
                 (std_int, 18), (std_rev_chain, 12), (std_trig_id, 8), (std_ln, 8),
                 (def_eval, 12), (def_find_k, 8), (area_curve_line, 10), (area_cross, 8), (area_exp, 8),
                 (limsum, 28), (limsum2, 14),
                 (parts, 18), (subst, 16), (subst_show, 6), (mixed_method, 6),
                 (pf_int, 16), (pf_indef, 14), (pf_improper_int, 12),
                 (de_sep, 14), (de_model, 12), (de_logistic, 8), (de_tank, 10),
                 (cos_change, 20), (cos_fail, 5), (cos_upper, 16), (cos_more, 10),
                 (iterate, 26), (iter_diag, 2), (iter_fail, 12),
                 (nr, 34), (nr_fail, 8),
                 (trap, 34), (trap_err, 12),
                 (nm_ctx, 30), (nm_area, 6), (nm_ctx2, 10),
                 (vbasics, 20), (vparallel, 20),
                 (vmag, 16), (vangle, 14), (v3dangle, 12),
                 (vops, 18), (vgeo, 1), (vgeo2, 6), (vops_par, 10), (vops_mag, 6), (vops_sub, 8), 
                 (vpos, 24), (vpara, 16),
                 (vtri, 18), (vforce, 14), (vcollinear, 10)]:
        got = B.run(f, c)
        if got < c: print('short', f.__name__, got, c)
