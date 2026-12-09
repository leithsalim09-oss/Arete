from core import *
R = lambda rng, a, b, ex=(): rng.choice([v for v in range(a, b + 1) if v not in ex])
F = fmt
def sgn(v): return ('+ ' + F(v)) if v >= 0 else ('- ' + F(-v))

# ---------- 1.2.0 Indices ----------
T0 = '1.2.0 Indices'
def ind_form(rng):
    a = R(rng, 2, 5); p = R(rng, 2, 4); q = rng.choice([2, 3]); b = R(rng, 1, 6) * rng.choice([1, 2])
    num_ = (a * x ** p) ** q; den = b * sqrt(x)
    res = simplify(num_ / den)
    return Q(T0, 'Laws of indices', 'easy', 'Write\n(%dx^%d)^%d/(%d sqrt(x))\nin the form k x^n, where k and n are constants.' % (a, p, q, b),
             scheme=[['M1', 'applies (ab)^n and x^a/x^b rules to get a power of %s' % F(Rational(2 * p * q - 1, 2))], ['A1', F(res)]], style='skill', expl='Deal with the number and the power of x separately.')

def ind_split(rng):
    a = R(rng, 1, 9); b = R(rng, 1, 6); c = rng.choice([1, 2, 3]); p = rng.choice([2, 3])
    num_ = a * x ** p - b * x + c
    den_k = rng.choice([1, 2]); den = den_k * x * sqrt(x)
    e = expand(num_ / den)
    terms = Add.make_args(e)
    return Q(T0, 'Laws of indices', 'standard', 'Write\n(%s)/(%sx sqrt(x))\nin the form A x^p + B x^q + C x^r, where A, B, C, p, q and r are constants.' % (F(num_), '' if den_k == 1 else str(den_k)),
             scheme=[['M1', 'divides each term by %sx^(3/2)' % ('' if den_k == 1 else str(den_k))], ['A1', 'two of %s correct' % ', '.join(F(t_) for t_ in terms)], ['A1', F(e)]], expl='x sqrt(x) = x^(3/2). Split the fraction into separate terms.')

def ind_eq(rng):
    b1, b2, base = rng.choice([(4, 8, 2), (9, 27, 3), (8, 16, 2), (25, 125, 5), (4, 32, 2), (27, 81, 3)])
    e1 = log(b1, base); e2 = log(b2, base)
    a = R(rng, 1, 3); c = R(rng, -4, 4, (0,)); d = R(rng, 1, 3); f = R(rng, -4, 4)
    lhs = e1 * (a * x + c); rhs = e2 * (d * x + f)
    if simplify(lhs - rhs).free_symbols == set(): return None
    sol = solve(Eq(lhs, rhs), x)[0]
    return Q(T0, 'Index equations', 'standard', NC + 'Solve the equation\n%d^(%s) = %d^(%s)' % (b1, F(a * x + c), b2, F(d * x + f)),
             scheme=[['M1', 'writes both sides as powers of %d' % base], ['M1', 'equates powers: %s = %s' % (F(expand(lhs)), F(expand(rhs)))], ['A1', 'x = ' + F(sol)]], expl='Use a common base.')

def ind_eval(rng):
    a, b = rng.choice([(8, 27), (4, 9), (16, 81), (27, 64), (1, 8), (9, 25), (16, 25), (125, 8), (49, 4)])
    r_ = rng.choice([Rational(-2, 3), Rational(3, 2), Rational(-1, 2), Rational(2, 3), Rational(-3, 2), Rational(1, 3), Rational(-4, 3)])
    v = Rational(a, b) ** r_
    if not v.is_rational: return None
    return Q(T0, 'Fractional and negative indices', 'easy', NC + 'Find the exact value of (%d/%d)^(%s)' % (a, b, F(r_)),
             scheme=[['M1', '%s: (%d/%d)^(%s)%s' % ('flips for the negative power' if r_ < 0 else 'takes the root first', b if r_ < 0 else a, a if r_ < 0 else b, F(abs(r_)), (' = (%s)^%d' % (F(Rational(b, a) ** Rational(1, r_.q) if r_ < 0 else Rational(a, b) ** Rational(1, r_.q)), abs(r_.p)) if abs(r_.p) > 1 else ' = ' + F(Rational(b, a) ** Rational(1, r_.q) if r_ < 0 else Rational(a, b) ** Rational(1, r_.q))) if (Rational(a, b) ** Rational(1, r_.q)).is_rational else '')], ['A1', F(v)]], style='skill', expl='Root first, then power, then flip for a negative index.')

def ind_sub(rng):
    base = rng.choice([2, 3]); a = R(rng, 1, 3)
    kk = rng.choice([1, 2])
    # base^(2x+1) - k base^x ... show in y
    p = R(rng, 1, 4); q = R(rng, 1, 4)
    roots = [base ** p, base ** q]
    if p == q: return None
    s_, pr = sum(roots), roots[0] * roots[1]
    return Q(T0, 'Index equations', 'hard', NC + 'Solve\n%d^(2x) - %d(%d^x) + %d = 0' % (base, s_, base, pr),
             parts=None,
             scheme=[['M1', 'uses y = %d^x to get y^2 - %dy + %d = 0' % (base, s_, pr)], ['M1', 'solves: y = %d or y = %d' % tuple(roots)], ['A1', 'x = %d or x = %d' % (p, q)]],
             expl='A hidden quadratic in %d^x.' % base)

def ind_show(rng):
    a = R(rng, 2, 5); b = R(rng, 2, 5)
    # Given y = 2^x, express 4^(x+a) / 8^... in terms of y
    e = '%d^(x + %d)' % (4, a)
    val = 4 ** a
    c = R(rng, 1, 3)
    return Q(T0, 'Index equations', 'standard', 'Given that y = 2^x, express each of the following in terms of y.', parts=[
        ('4^(x + %d)' % a, [['M1', '4^(x + %d) = 2^(2x + %d)' % (a, 2 * a)], ['A1', '%dy^2' % val]]),
        ('8^x/2^(%d)' % c, [['B1', 'y^3/%d' % (2 ** c)]]),
        ('Hence solve 4^(x + %d) = %d(8^x/2^(%d))' % (a, val, c), [['M1', '%dy^2 = %d y^3/%d, so y = %d' % (val, val, 2 ** c, 2 ** c)], ['A1', 'x = %d' % c]])],
        expl='Write every power with base 2.')

# ---------- 1.2.1 Surds ----------
T1 = '1.2.1 Surds'
def surd_simp(rng):
    s = rng.choice([2, 3, 5, 6, 7])
    a, b, c = R(rng, 2, 6), R(rng, 2, 6), R(rng, 1, 4)
    v = a * a * s; w = b * b * s; z = c * c * s
    res = sqrt(v) + sqrt(w) - sqrt(z)
    return Q(T1, 'Simplifying surds', 'easy', NC + 'Simplify sqrt(%d) + sqrt(%d) - sqrt(%d), giving your answer in the form k sqrt(%d)' % (v, w, z, s),
             scheme=[['M1', 'at least two surds written as multiples of sqrt(%d)' % s], ['A1', F(res)]], style='skill')

def surd_rat(rng):
    a, b = R(rng, 1, 8), R(rng, 1, 5) * rng.choice([1, -1]); s = rng.choice([2, 3, 5, 7])
    c, d = R(rng, 1, 6), R(rng, 1, 4) * rng.choice([1, -1])
    if c * c == d * d * s: return None
    num_ = a + b * sqrt(s); den = c + d * sqrt(s)
    res = radsimp(num_ / den)
    res = nsimplify(expand(res))
    p, q = res.as_independent(sqrt(s))
    if not (p.is_rational and (q / sqrt(s)).is_rational): return None
    if res.is_rational: return None
    return Q(T1, 'Rationalising the denominator', rng.choice(['standard', 'standard', 'hard']), NC + 'Express\n(%s)/(%s)\nin the form p + q sqrt(%d), where p and q are rational numbers.' % (F(num_), F(den), s),
             scheme=[['M1', 'multiplies top and bottom by %s' % F(c - d * sqrt(s))], ['M1', 'denominator %d and numerator expanded' % (c * c - d * d * s)], ['A1', F(res)]], expl='Multiply by the conjugate of the denominator.')

def surd_eq(rng):
    s = rng.choice([2, 3, 5]); a = R(rng, 1, 4); b = R(rng, 1, 5); c = R(rng, 1, 6)
    # x sqrt(s) + b = c x + ... solve x(a sqrt s - c) = k
    if a * a * s == c * c: return None
    kk = R(rng, 2, 9)
    sol = nsimplify(radsimp(kk / (a * sqrt(s) - c)))
    return Q(T1, 'Surd equations', 'hard', NC + 'Solve the equation\n%sx sqrt(%d) - %d = %dx %s\ngiving your answer in the form p + q sqrt(%d), where p and q are rational.' % ('' if a == 1 else a, s, b, c, sgn(kk - b), s),
             scheme=[['M1', 'collects x terms: x(%s) = %d' % (F(a * sqrt(s) - c), kk)], ['M1', 'rationalises: x = %d(%s)/((%s)(%s)) = %d(%s)/%d' % (kk, F(a * sqrt(s) + c), F(a * sqrt(s) - c), F(a * sqrt(s) + c), kk, F(a * sqrt(s) + c), a * a * s - c * c)], ['A1', 'x = ' + F(expand(sol))]])

def surd_geo(rng):
    s = rng.choice([2, 3, 5]); a, b = R(rng, 2, 5), R(rng, 1, 4); c, d = R(rng, 1, 4), R(rng, 1, 3)
    L = a + b * sqrt(s); W = c + d * sqrt(s)
    A_ = expand(L * W)
    return Q(T1, 'Surds in context', 'standard', NC + 'A rectangle has length (%s) cm and width (%s) cm.' % (F(L), F(W)), parts=[
        ('Find the area of the rectangle, giving your answer in the form a + b sqrt(%d), where a and b are integers.' % s, [['M1', 'expands: %s + %s sqrt(%d) + %s sqrt(%d) + %s' % (a * c, a * d, s, b * c, s, b * d * s)], ['A1', F(A_) + ' cm^2']]),
        ('Find the exact length of a diagonal of the rectangle, giving your answer as sqrt(m + n sqrt(%d)).' % s, [['M1', 'uses Pythagoras: (%s)^2 + (%s)^2' % (F(L), F(W))], ['A1', 'sqrt(' + F(expand(L ** 2 + W ** 2)) + ')']])])

# ---------- 1.2.2 Quadratics ----------
T2 = '1.2.2 Quadratics'
def q_cts(rng):
    a = rng.choice([1, 1, 2, 3, -1, -2]); p = R(rng, -6, 6, (0,)); q = R(rng, -9, 9)
    f = expand(a * (x + p) ** 2 + q)
    return Q(T2, 'Completing the square', 'standard', 'f(x) = ' + F(f), parts=[
        ('Express f(x) in the form a(x + b)^2 + c, where a, b and c are constants.', [['M1', 'takes out %d and attempts (x %s)^2' % (a, sgn(p))], ['A1', 'two of a = %d, b = %d, c = %d correct' % (a, p, q)], ['A1', F(a) + '(x ' + sgn(p) + ')^2 ' + sgn(q)]]),
        ('Write down the coordinates of the %s point of the curve y = f(x).' % ('minimum' if a > 0 else 'maximum'), [['B1', '(%d, %d)' % (-p, q)]]),
        ('Find the range of values of k for which f(x) = k has no real roots.', [['M1', 'uses the %s value %d' % ('minimum' if a > 0 else 'maximum', q)], ['A1', 'k %s %d' % ('<' if a > 0 else '>', q)]])],
        expl='The turning point is (-b, c).')

def q_disc(rng):
    a = R(rng, 1, 4); b = R(rng, 1, 6)
    # kx^2 + (k + a)x + b = 0 equal roots? use x^2 + kx + c: k^2 - 4c ... with k in two places
    c = R(rng, 1, 5)
    disc = expand((k + a) ** 2 - 4 * k * c)
    sols = solve(disc, k)
    if not all(s_.is_rational for s_ in sols) or len(sols) != 2: 
        kind = 'no'
    else: kind = rng.choice(['equal', 'no'])
    q = 'The equation\nkx^2 + (k + %d)x + %d = 0\nwhere k is a constant, %s.' % (a, c, 'has equal roots' if kind == 'equal' else 'has no real roots')
    if kind == 'equal':
        return Q(T2, 'The discriminant', 'standard', q + '\nFind the possible values of k.', scheme=[['M1', 'uses b^2 - 4ac = 0: (k + %d)^2 - %dk = 0' % (a, 4 * c)], ['M1', 'solves ' + F(disc) + ' = 0'], ['A1', 'k = ' + ', '.join(F(s_) for s_ in sols)]])
    lo, hi = sorted(sols, key=lambda v: float(v))
    return Q(T2, 'The discriminant', 'hard', q, parts=[
        ('Show that ' + F(disc) + ' < 0', [['M1', 'uses b^2 - 4ac < 0 with b = k + %d and a = k, c = %d' % (a, c)], ['A1', '(k + %d)^2 - %dk < 0, so %s < 0, cso' % (a, 4 * c, F(disc))]]),
        ('Hence find the range of possible values of k.', [['M1', 'finds critical values k = ' + F(lo) + ', ' + F(hi)], ['A1', F(lo) + ' < k < ' + F(hi)]])])

def q_hidden(rng):
    p, q = rng.sample([1, 4, 9, 16, 25], 2)
    kind = rng.choice(['x4', 'sqrt'])
    if kind == 'x4':
        roots = sorted([sqrt(p), -sqrt(p), sqrt(q), -sqrt(q)], key=float)
        return Q(T2, 'Hidden quadratics', 'standard', NC + 'Solve x^4 - %dx^2 + %d = 0' % (p + q, p * q),
                 scheme=[['M1', 'treats as a quadratic in x^2: (x^2 - %d)(x^2 - %d) = 0' % (min(p, q), max(p, q))], ['M1', 'x^2 = %d or x^2 = %d' % (p, q)], ['A1', 'x = ' + ', '.join(F(v) for v in roots)]])
    a, b = sorted(rng.sample([1, 2, 3, 4, 5], 2))
    return Q(T2, 'Hidden quadratics', 'hard', NC + 'Solve x - %d sqrt(x) + %d = 0' % (a + b, a * b),
             scheme=[['M1', 'lets u = sqrt(x): u^2 - %du + %d = 0' % (a + b, a * b)], ['M1', 'sqrt(x) = %d or %d' % (a, b)], ['A1', 'x = %d or x = %d' % (a * a, b * b)]])

def q_model(rng):
    a = R(rng, 2, 5) / 10 if False else Rational(R(rng, 1, 9), 10)
    h0 = R(rng, 1, 3); vx = R(rng, 1, 3)
    # h = h0 + b x - a x^2
    b = Rational(R(rng, 5, 20), 10)
    hexpr = h0 + b * x - a * x ** 2
    xm = b / (2 * a); hm = hexpr.subs(x, xm)
    land = [s_ for s_ in solve(hexpr, x) if s_ > 0][0]
    return Q(T2, 'Modelling with quadratics', 'hard', 'A ball is thrown from a point %d m above horizontal ground. Its height h m above the ground when it is a horizontal distance x m from the point of release is modelled by\nh = %s' % (h0, F(hexpr)), parts=[
        ('Express h in the form A - B(x - C)^2, where A, B and C are constants.', [['M1', 'takes out -' + F(a)], ['A1', 'C = ' + F(xm)], ['A1', 'A = ' + F(hm) + ', B = ' + F(a)]]),
        ('Write down the maximum height of the ball and the horizontal distance at which it occurs.', [['B1', F(hm) + ' m at x = ' + F(xm) + ' m']]),
        ('Find the horizontal distance from the point of release to where the ball hits the ground. Give your answer to 3 significant figures.', [['M1', 'solves h = 0'], ['A1', num(land) + ' m']]),
        ('Give one limitation of the model.', [['B1', 'e.g. ignores air resistance, ball modelled as a particle, ground assumed flat']])])

# ---------- 1.2.3 Simultaneous equations ----------
T3 = '1.2.3 Simultaneous equations'
def sim_lq(rng):
    x1, x2 = rng.sample(range(-4, 6), 2); m = R(rng, -3, 3, (0,)); c = R(rng, -5, 5)
    a = rng.choice([1, 2]); # curve: y = a x^2 + px + q such that intersects line at x1,x2
    p = m - a * (x1 + x2); q = c + a * x1 * x2
    curve = a * x ** 2 + p * x + q
    pts = sorted([(x1, m * x1 + c), (x2, m * x2 + c)])
    lin = '%s' % F(y - m * x)
    return Q(T3, 'Linear and quadratic', 'standard', NC + 'Solve the simultaneous equations\n%s = %d\ny = %s' % (F(y - m * x), c, F(curve)),
             scheme=[['M1', 'substitutes y = %s into the quadratic' % F(m * x + c)], ['A1', F(expand(curve - m * x - c)) + ' = 0'], ['M1', 'solves: %s = 0, x = %d or %d' % (F(factor(expand(curve - m * x - c))), pts[0][0], pts[1][0])], ['A1', 'x = %d, y = %d and x = %d, y = %d' % (pts[0] + pts[1])]], style=rng.choice(['skill', 'exam']))

def sim_circle(rng):
    r2 = rng.choice([25, 50, 65, 85, 100, 130, 169, 170])
    pts = [(a, b) for a in range(-14, 15) for b in range(-14, 15) if a * a + b * b == r2]
    p1, p2 = rng.sample(pts, 2)
    if p1[0] == p2[0]: return None
    m = Rational(p2[1] - p1[1], p2[0] - p1[0]); c = p1[1] - m * p1[0]
    if not (m.is_integer and abs(m) <= 4) or m == 0: return None
    pp = sorted([p1, p2])
    return Q(T3, 'Line and circle', 'hard', NC + 'Find the coordinates of the points where the line y = %s meets the circle x^2 + y^2 = %d' % (F(m * x + c), r2),
             scheme=[['M1', 'substitutes: x^2 + (%s)^2 = %d' % (F(m * x + c), r2)], ['A1', F(expand(x ** 2 + (m * x + c) ** 2 - r2)) + ' = 0'], ['M1', 'solves: x = %d or %d, then y = %s' % (pp[0][0], pp[1][0], F(m * x + c))], ['A1', '(%d, %d) and (%d, %d)' % (pp[0] + pp[1])]])

def sim_tangent(rng):
    a = R(rng, 1, 3); b = R(rng, -5, 5); c = R(rng, 1, 9)
    # line y = kx + d? Find k such that y = kx - c' tangent to y = a x^2 + b x + c
    d = R(rng, -6, 2)
    e = expand(a * x ** 2 + (b - k) * x + c - d)
    disc = expand((b - k) ** 2 - 4 * a * (c - d))
    ks = solve(disc, k)
    if not all(v.is_rational for v in ks): return None
    return Q(T3, 'Tangency', 'exam', 'The line y = kx %s, where k is a constant, is a tangent to the curve y = %s.\nFind the possible values of k.' % (sgn(d), F(a * x ** 2 + b * x + c)),
             scheme=[['M1', 'sets equal: ' + F(e) + ' = 0'], ['M1', 'uses b^2 - 4ac = 0: ' + F(disc) + ' = 0'], ['M1', 'solves %s = 0: %s' % (F(disc), F(factor(disc)))], ['A1', 'k = ' + ' or '.join(F(v) for v in ks)]])

# ---------- 1.2.4 Inequalities ----------
T4 = '1.2.4 Inequalities'
def ineq_quad(rng):
    r1, r2 = sorted(rng.sample(range(-6, 8), 2)); a = rng.choice([1, 2, 3, -1])
    f = expand(a * (x - r1) * (x - r2))
    op = rng.choice(['>', '<', '>=', '<='])
    inside = (op in '<=') == (a > 0) if op in ('<', '<=') else (a < 0)
    if op in ('<', '<='): inside = a > 0
    else: inside = a < 0
    o2 = op.replace('>', '<') if len(op) == 1 else ('<=' if op in ('>=', '<=') else op)
    strict = len(op) == 1
    lt = '<' if strict else '<='; gt = '>' if strict else '>='
    if inside: ans = '%d %s x %s %d' % (r1, lt, lt, r2); setn = '{x : %d %s x %s %d}' % (r1, lt, lt, r2)
    else: ans = 'x %s %d or x %s %d' % (lt, r1, gt, r2); setn = '{x : x %s %d} U {x : x %s %d}' % (lt, r1, gt, r2)
    return Q(T4, 'Quadratic inequalities', 'easy', 'Find the set of values of x for which\n%s %s 0\nGive your answer in set notation.' % (F(f), op),
             scheme=[['M1', 'critical values x = %d, %d' % (r1, r2)], ['M1', 'chooses the %s region, %s' % ('inside' if inside else 'outside', ('between %d and %d' % (r1, r2)) if inside else ('x below %d or x above %d' % (r1, r2)))], ['A1', setn]], style='skill')

def ineq_both(rng):
    a = R(rng, 2, 5); b = R(rng, -8, 8); c = R(rng, 1, 20)
    lin_b = Rational(c - b, a)  # a x + b > c  ->  x > (c-b)/a
    r1, r2 = sorted(rng.sample(range(-5, 9), 2))
    f = expand((x - r1) * (x - r2))
    lo = max(lin_b, r1); hi = r2
    if lo >= hi:
        res = 'no values of x' if lin_b >= r2 else None
        return None
    ans = '%s < x < %d' % (F(lo), hi)
    return Q(T4, 'Combined inequalities', 'standard', 'Find the set of values of x for which both\n%dx %s > %d\nand\n%s < 0' % (a, sgn(b), c, F(f)),
             scheme=[['B1', 'x > ' + F(lin_b)], ['M1', 'critical values %d and %d'% (r1, r2)], ['A1', '%d < x < %d' % (r1, r2)], ['A1', ans]])

def ineq_k(rng):
    a = R(rng, 1, 3); c = R(rng, 1, 8)
    # x^2 + kx + (something with k) ... equation a x^2 + k x + k + c? disc = k^2 - 4a(k + c) > 0 two distinct
    disc = expand(k ** 2 - 4 * a * (k + c))
    ks = solve(disc, k)
    if len(ks) != 2: return None
    lo, hi = sorted(ks, key=float)
    exact = all(v.is_rational for v in ks)
    return Q(T4, 'Inequalities from the discriminant', 'exam', 'The equation\n%s + kx + k + %d = 0\nhas two distinct real roots.\nFind the range of possible values of k.%s' % (F(a * x ** 2), c, '' if exact else ' Give your answer in exact form.'),
             scheme=[['M1', 'b^2 - 4ac > 0: k^2 - %d(k + %d) > 0' % (4 * a, c)], ['A1', F(disc) + ' > 0'], ['M1', 'finds critical values ' + F(lo) + ', ' + F(hi)], ['A1', 'k < ' + F(lo) + ' or k > ' + F(hi)]])

def ineq_region(rng):
    m = R(rng, 1, 4); c = R(rng, 1, 8); r1, r2 = sorted(rng.sample(range(-3, 6), 2))
    f = expand((x - r1) * (x - r2))
    return Q(T4, 'Regions', 'standard', 'Sketch on the same axes the curve y = %s and the line y = %s.\nShade the region R that satisfies y > %s and y < %s, and describe R using inequalities.' % (F(f), F(m * x + c), F(f), F(m * x + c)),
             scheme=[['B1', 'U-shaped curve crossing the x-axis at %d and %d' % (r1, r2)], ['B1', 'line with gradient %d and y-intercept %d' % (m, c)], ['B1', 'region above the curve and below the line shaded'], ['B1', 'y > %s, y < %s' % (F(f), F(m * x + c))]], style='skill')

def ineq_frac(rng):
    a = R(rng, 1, 6); b = R(rng, 1, 6)
    # a/(x) > b etc: x != 0; solve a/x < b with x > 0 ... use (x - p)/(x + q) < 0 style by multiplying by square
    p = R(rng, 1, 6); q = R(rng, 1, 6)
    return Q(T4, 'Rational inequalities', 'exam', NC + 'Find the set of values of x for which\n%d/(x + %d) > %d' % (a, q, b),
             scheme=[['M1', 'multiplies by (x + %d)^2: %d(x + %d) > %d(x + %d)^2' % (q, a, q, b, q)], ['M1', 'critical values x = -%d and x = %s' % (q, F(Rational(a, b) - q))], ['A1', '-%d < x < %s' % (q, F(Rational(a, b) - q))]],
             expl='Multiply by the square of the denominator so the inequality sign does not flip.')

# ---------- 1.2.5 Polynomials ----------
T5 = '1.2.5 Polynomials'
def poly_factor(rng):
    rts = [R(rng, -4, 4, (0,)) for _ in range(3)]
    a = rng.choice([1, 2])
    if a == 2: rts[2] = Rational(R(rng, -5, 5, (0, 2, -2, 4, -4)), 2)
    f = expand(a * (x - rts[0]) * (x - rts[1]) * (x - rts[2]))
    cs = Poly(f, x).all_coeffs()
    hide = rng.choice([1, 2])
    fq = a * x ** 3 + (cs[1] if hide != 1 else symbols('p')) * x ** 2 + (cs[2] if hide != 2 else symbols('p')) * x + cs[3]
    fact = factor(f)
    return Q(T5, 'Factor theorem', 'standard', 'f(x) = %s, where p is a constant.\nGiven that (x %s) is a factor of f(x),' % (F(fq), sgn(-rts[0])), parts=[
        ('find the value of p.', [['M1', 'f(%d) = 0: %s = 0' % (rts[0], F(expand(fq.subs(x, rts[0]))))], ['A1', 'p = %d' % cs[hide]]]),
        ('Hence factorise f(x) completely.', [['M1', 'divides by (x %s): %s' % (sgn(-rts[0]), F(quo(f, x - rts[0])))], ['M1', 'factorises the quadratic: %s' % F(factor(quo(f, x - rts[0])))], ['A1', F(fact)]]),
        ('Hence solve f(x) = 0.', [['B1', 'x = ' + ', '.join(F(v) for v in sorted(set(rts), key=float))]])])

def poly_rem(rng):
    a, b = symbols('a b')
    A_, B_ = R(rng, -6, 6, (0,)), R(rng, -9, 9, (0,))
    p1, p2 = rng.sample([-3, -2, -1, 1, 2, 3], 2)
    f = x ** 3 + A_ * x ** 2 + B_ * x + R(rng, -8, 8)
    fq = x ** 3 + a * x ** 2 + b * x + f.subs(x, 0)
    r1 = f.subs(x, p1); r2 = f.subs(x, p2)
    return Q(T5, 'Remainder theorem', 'hard', 'f(x) = %s, where a and b are constants.\nWhen f(x) is divided by (x %s) the remainder is %d.\nWhen f(x) is divided by (x %s) the remainder is %d.\nFind the value of a and the value of b.' % (F(fq), sgn(-p1), r1, sgn(-p2), r2),
             scheme=[['M1', 'f(%d) = %d: %s = %d' % (p1, r1, F(expand(fq.subs(x, p1) - fq.subs({x: p1, a: 0, b: 0}))), r1 - fq.subs({x: p1, a: 0, b: 0}))], ['M1', 'f(%d) = %d: %s = %d' % (p2, r2, F(expand(fq.subs(x, p2) - fq.subs({x: p2, a: 0, b: 0}))), r2 - fq.subs({x: p2, a: 0, b: 0}))], ['M1', 'solves the two linear equations simultaneously'], ['A1', 'a = %d'% A_], ['A1', 'b = %d' % B_]])

def poly_div(rng):
    q0 = R(rng, -5, 5); q1 = R(rng, -5, 5); a = rng.choice([1, 2, 3]); d = R(rng, -4, 4, (0,)); rem = R(rng, -9, 9)
    quot = a * x ** 2 + q1 * x + q0
    f = expand(quot * (x - d) + rem)
    return Q(T5, 'Algebraic division', 'easy', 'Divide %s by (x %s), giving the quotient and the remainder.' % (F(f), sgn(-d)),
             scheme=[['M1', 'long division or equating coefficients, first term %s' % F(a * x ** 2)], ['A1', 'quotient ' + F(quot)], ['A1', 'remainder %d' % rem]], style='skill')

def poly_sketch(rng):
    r1, r2 = sorted(rng.sample(range(-5, 6), 2)); sq = rng.choice([True, False])
    if sq: f = (x - r1) ** 2 * (x - r2); ys = f.subs(x, 0)
    else:
        r3 = R(rng, -5, 5, (r1, r2)); f = (x - r1) * (x - r2) * (x - r3); ys = f.subs(x, 0)
    sgnr = rng.choice([1, -1]); f = sgnr * f; ys = sgnr * ys
    return Q(T5, 'Sketching polynomials', 'easy', 'Sketch the curve with equation\ny = %s\nshowing clearly the coordinates of the points where the curve meets the coordinate axes.' % F(f),
             scheme=[['B1', 'cubic shape, %s' % ('positive' if sgnr > 0 else 'negative') + ' x^3 coefficient'], ['B1', 'crosses or touches at ' + ', '.join('(%d, 0)' % v for v in sorted(set(Poly(f, x).ground_roots().keys())))], ['B1', 'meets the y-axis at (0, %d)' % ys]] + ([['B1', 'touches the x-axis at (%d, 0)' % r1]] if sq else []), style='skill')

# ---------- 1.2.6 Graphs of functions ----------
T6 = '1.2.6 Graphs of functions'
def mod_eq(rng):
    a = R(rng, 1, 4); b = R(rng, -8, 8, (0,)); c = R(rng, 1, 3) * rng.choice([1, -1]); d = R(rng, -6, 6)
    sols = []
    for s_ in [1, -1]:
        for v in solve(Eq(s_ * (a * x + b), c * x + d), x):
            if a * v + b != 0 and (s_ * (a * v + b) >= 0) and (c * v + d >= 0): sols.append(v)
    if not sols: return None
    return Q(T6, 'Modulus', 'hard', NC + 'Solve the equation\n|%s| = %s' % (F(a * x + b), F(c * x + d)),
             scheme=[['M1', 'solves %s = %s' % (F(a * x + b), F(c * x + d))], ['M1', 'solves -(%s) = %s' % (F(a * x + b), F(c * x + d))], ['A1', 'x = ' + ' or '.join(F(v) for v in sorted(set(sols), key=float))], ['A1', 'rejects any value that makes %s negative' % F(c * x + d)]],
             expl='Check each answer in the original equation, because the right-hand side cannot be negative.')

def mod_ineq(rng):
    a = R(rng, 1, 3); b = R(rng, -6, 6, (0,)); c = R(rng, 1, 9)
    lo = Rational(-c - b, a); hi = Rational(c - b, a)
    op = rng.choice(['<', '>'])
    ans = '%s < x < %s' % (F(lo), F(hi)) if op == '<' else 'x < %s or x > %s' % (F(lo), F(hi))
    return Q(T6, 'Modulus', 'standard', 'Solve the inequality |%s| %s %d' % (F(a * x + b), op, c), scheme=[['M1', 'critical values from %s = %d and %s = -%d' % (F(a * x + b), c, F(a * x + b), c)], ['A1', ans]], style='skill')

def recip_inter(rng):
    a = rng.choice([2, 3, 4, 6, 8, 12]); m = R(rng, 1, 3); c = R(rng, -7, 7)
    sols = solve(Eq(a / x, m * x + c), x)
    if not all(v.is_rational for v in sols) or len(sols) < 2: return None
    pts = sorted([(v, a / v) for v in sols])
    return Q(T6, 'Reciprocal graphs', 'standard', NC + 'The curve C has equation y = %d/x and the line l has equation y = %s.' % (a, F(m * x + c)), parts=[
        ('Sketch C and l on the same axes, showing where l meets the coordinate axes.', [['B1', 'two-branch reciprocal curve in quadrants 1 and 3'], ['B1', 'line through (0, %d) and (%s, 0)' % (c, F(Rational(-c, m)))]]),
        ('Find the coordinates of the points where C meets l.', [['M1', 'forms %s = 0' % F(m * x ** 2 + c * x - a)], ['M1', 'solves: %s = 0, x = %s or %s' % (F(factor(m * x ** 2 + c * x - a)), F(pts[0][0]), F(pts[1][0]))], ['A1', '(%s, %s) and (%s, %s)' % tuple(F(v) for p_ in pts for v in p_)]])])

def prop(rng):
    kind = rng.choice([('y is directly proportional to x^2', lambda kk, X: kk * X ** 2, x ** 2), ('y is inversely proportional to x', lambda kk, X: kk / X, 1 / x), ('y is inversely proportional to sqrt(x)', lambda kk, X: kk / sqrt(X), 1 / sqrt(x)), ('y is directly proportional to x^3', lambda kk, X: kk * X ** 3, x ** 3)])
    kk = R(rng, 2, 12); X1 = rng.choice([1, 4, 9, 2, 3]); X2 = rng.choice([4, 9, 16, 25, 5, 6])
    if X1 == X2: return None
    Y1 = kind[1](kk, X1); Y2 = kind[1](kk, X2)
    if not Y1.is_rational if hasattr(Y1, 'is_rational') else False: return None
    return Q(T6, 'Proportion', 'easy', 'Given that %s, and that y = %s when x = %d, find y when x = %d.' % (kind[0], F(nsimplify(Y1)), X1, X2),
             scheme=[['M1', 'finds the constant: k = %d' % kk], ['A1', 'y = ' + F(nsimplify(Y2))]], style='skill')

# ---------- 1.2.7 Composite and inverse ----------
T7 = '1.2.7 Composite and inverse functions'
def comp_inv(rng):
    a = R(rng, 2, 5); b = R(rng, -6, 6, (0,)); c = R(rng, 1, 5); d = R(rng, 1, 6)
    kind = rng.choice(['frac', 'sq', 'ln', 'exp'])
    if kind == 'frac':
        f = c / (x + d); fdom = 'x > -%d' % d; finv = solve(Eq(y, f), x)[0].subs(y, x); frng = 'f(x) > 0'; finvdom = 'x > 0'
    elif kind == 'sq':
        f = (x - d) ** 2 + c; fdom = 'x >= %d' % d; finv = d + sqrt(x - c); frng = 'f(x) >= %d' % c; finvdom = 'x >= %d' % c
    elif kind == 'ln':
        f = log(a * x + d) if True else None; fdom = 'x > %s' % F(Rational(-d, a)); finv = (exp(x) - d) / a; frng = 'f(x) is any real number'; finvdom = 'x in R'
    else:
        f = c * exp(x) + d; fdom = 'x in R'; finv = log((x - d) / c); frng = 'f(x) > %d' % d; finvdom = 'x > %d' % d
    g = a * x + b
    X0 = R(rng, 1, 4) + (d if kind == 'sq' else 0)
    fg = f.subs(x, g)
    gf = g.subs(x, f)
    val = nsimplify(gf.subs(x, X0))
    return Q(T7, 'Composite and inverse', rng.choice(['standard', 'hard']), 'The functions f and g are defined by\nf(x) = %s, %s\ng(x) = %s, x in R' % (F(f), fdom, F(g)), parts=[
        ('State the range of f.', [['B1', frng]]),
        ('Find gf(%d), giving an exact answer.' % X0, [['M1', 'f(%d) = %s then applies g' % (X0, F(nsimplify(f.subs(x, X0))))], ['A1', F(val)]]),
        ('Find f^(-1)(x), stating its domain.', [['M1', 'y = %s, rearranges to x = %s' % (F(f), F(simplify(finv)).replace('x', 'y'))], ['A1', 'f^(-1)(x) = ' + F(simplify(finv))], ['B1', finvdom + ' (the range of f)']])])

def comp_solve(rng):
    a = R(rng, 2, 4); b = R(rng, 1, 7); c = R(rng, 1, 5)
    f = x ** 2 + c; g = a * x - b
    t_ = R(rng, -3, 5)
    K = expand(f.subs(x, g)).subs(x, t_)
    sols = solve(Eq(f.subs(x, g), K), x)
    return Q(T7, 'Composite functions', 'standard', 'f(x) = %s and g(x) = %s, x in R.\nSolve fg(x) = %d' % (F(f), F(g), K),
             scheme=[['M1', 'fg(x) = (%s)^2 + %d' % (F(g), c)], ['M1', '(%s)^2 = %d'% (F(g), K - c)], ['A1', 'x = ' + ' or '.join(F(v) for v in sorted(sols, key=float))]])

def inv_graph(rng):
    a = R(rng, 2, 5); b = R(rng, 1, 9)
    f = (a * x + b) / (x - 1) if rng.random() < 0.5 else (a * x - b) / (x + 2)
    finv = simplify(solve(Eq(y, f), x)[0].subs(y, x))
    sf = 'f(x) = %s, x > %d' % (F(f), 1 if '(x - 1)' in F(f) else -2)
    return Q(T7, 'Inverse functions', 'hard', sf, parts=[
        ('Find f^(-1)(x).', [['M1', 'y(x %s) = %s, so x(y - %d) = %s' % (sgn(fraction(together(f))[1].subs(x, 0)), F(fraction(together(f))[0]), a, F(fraction(together(f))[0].subs(x, 0) - fraction(together(f))[1].subs(x, 0) * y))], ['A1', 'f^(-1)(x) = ' + F(finv)]]),
        ('Explain how the graphs of y = f(x) and y = f^(-1)(x) are related.', [['B1', 'reflections of each other in the line y = x']]),
        ('Find ff(x) in its simplest form.', [['M1', 'f(f(x)) = (%d(%s) %s)/((%s) %s)' % (a, F(f), sgn(fraction(together(f))[0].subs(x, 0)), F(f), sgn(fraction(together(f))[1].subs(x, 0)))], ['A1', 'ff(x) = ' + F(simplify(f.subs(x, f)))]])])

# ---------- 1.2.8 Transformations ----------
T8 = '1.2.8 Transformations'
TR = [('y = f(x + %d)', lambda p, q, a: (p[0] - a, p[1])), ('y = f(x) + %d', lambda p, q, a: (p[0], p[1] + a)), ('y = %df(x)', lambda p, q, a: (p[0], a * p[1])),
      ('y = f(%dx)', lambda p, q, a: (Rational(p[0], a), p[1])), ('y = -f(x) + %d', lambda p, q, a: (p[0], -p[1] + a)), ('y = f(x - %d) - 1', lambda p, q, a: (p[0] + a, p[1] - 1)),
      ('y = %df(x + 1)', lambda p, q, a: (p[0] - 1, a * p[1])), ('y = f(-x) + %d', lambda p, q, a: (-p[0], p[1] + a))]
def transf(rng):
    P = (R(rng, -6, 6, (0,)), R(rng, -6, 6, (0,))); a = R(rng, 2, 4)
    picks = rng.sample(TR, 3)
    parts = []
    for tmpl, fn in picks:
        Pt = fn(P, None, a)
        parts.append(('the curve with equation ' + tmpl % a, [['B1', '(%s, %s)' % (F(Pt[0]), F(Pt[1]))]]))
    kind = rng.choice(['maximum', 'minimum'])
    return Q(T8, 'Transformations of graphs', 'easy', 'The curve with equation y = f(x) has a %s point at (%d, %d).\nWrite down the coordinates of the turning point on' % (kind, P[0], P[1]), parts=parts, style='skill')

def transf_mod(rng):
    A_ = (R(rng, -6, -1), 0); B_ = (0, R(rng, -6, 6, (0,))); C_ = (R(rng, 1, 6), R(rng, -6, -1))
    return Q(T8, 'Modulus transformations', 'hard', 'The curve y = f(x) passes through A(%d, 0), meets the y-axis at B(0, %d) and has a minimum point at C(%d, %d). The curve has no other turning points and f(x) -> infinity as x -> infinity and as x -> -infinity.' % (A_[0], B_[1], C_[0], C_[1]), parts=[
        ('Sketch y = |f(x)|, giving the coordinates of the images of A, B and C.', [['B1', 'shape: part below the x-axis reflected up'], ['B1', '(%d, 0), (0, %d), (%d, %d)' % (A_[0], abs(B_[1]), C_[0], abs(C_[1]))]]),
        ('Sketch y = f(|x|), giving the coordinates of the images of B and C.', [['B1', 'right-hand side kept and reflected in the y-axis'], ['B1', '(0, %d), (%d, %d) and (%d, %d)' % (B_[1], C_[0], C_[1], -C_[0], C_[1])]]),
        ('State the number of solutions of f(|x|) = %d.' % (C_[1] + 1 if C_[1] + 1 < B_[1] or B_[1] < C_[1] + 1 else C_[1]), [['B1', 'reads from the sketch, with a reason']])]) if False else None

def transf_fn(rng):
    a = R(rng, 1, 4); b = R(rng, -5, 5, (0,)); c = R(rng, 2, 3)
    base = rng.choice([x ** 2, 1 / x, x ** 3, sqrt(x)])
    g = c * base.subs(x, x + b) + a
    desc = ['translation by vector (%d, 0)' % -b, 'vertical stretch, scale factor %d' % c, 'translation by vector (0, %d)' % a]
    return Q(T8, 'Combined transformations', 'standard', 'Describe a sequence of transformations that maps the curve y = %s onto the curve y = %s' % (F(base), F(g)),
             scheme=[['B1', desc[0]], ['B1', desc[1]], ['B1', desc[2] + ' (stretch before the vertical translation)']], style='skill')

def transf_vertex(rng):
    p = R(rng, -5, 5, (0,)); q = R(rng, -6, 6); a = R(rng, 2, 3); b = R(rng, -4, 4, (0,)); c = R(rng, -5, 5, (0,))
    return Q(T8, 'Combined transformations', 'hard', 'The curve y = f(x) has a single turning point, a maximum at (%d, %d).\nFind the coordinates of the turning point on each of these curves and state whether it is a maximum or a minimum.' % (p, q), parts=[
        ('y = %df(x %s) %s' % (a, sgn(b), sgn(c)), [['M1', 'x-coordinate %d'% (p - b)], ['A1', '(%d, %d), maximum' % (p - b, a * q + c)]]),
        ('y = -f(%dx)' % a, [['M1', 'x-coordinate ' + F(Rational(p, a))], ['A1', '(%s, %d), minimum' % (F(Rational(p, a)), -q)]])])

# ---------- 1.2.9 Partial fractions ----------
T9 = '1.2.9 Partial fractions'
def pf_lin(rng):
    a, b, c = rng.sample(range(-5, 6), 3)
    A_, B_, C_ = [R(rng, -6, 6, (0,)) for _ in range(3)]
    three = rng.random() < 0.4
    e = A_ / (x - a) + B_ / (x - b) + (C_ / (x - c) if three else 0)
    num_, den = fraction(together(e)); num_ = expand(num_); den = factor(den)
    if Poly(num_, x).degree() >= Poly(expand(den), x).degree(): return None
    return Q(T9, 'Linear factors', 'easy' if not three else 'standard', 'Express\n(%s)/(%s)\nin partial fractions.' % (F(num_), F(den)),
             scheme=[['M1', 'form %s' % ' + '.join(L_ + '/(%s)' % F(x - v_) for L_, v_ in zip('ABC', (a, b, c) if three else (a, b)))], ['M1', 'substitutes x = %s into %s' % (', '.join(str(v_) for v_ in ((a, b, c) if three else (a, b))), F(num_))], ['A1', 'two of %s correct' % ', '.join('%s = %d' % (L_, v_) for L_, v_ in zip('ABC', (A_, B_, C_) if three else (A_, B_)))], ['A1', F(apart(e, x))]], style='skill')

def pf_rep(rng):
    a, b = rng.sample(range(-4, 5), 2)
    A_, B_, C_ = [R(rng, -5, 5, (0,)) for _ in range(3)]
    e = A_ / (x - a) + B_ / (x - b) + C_ / (x - b) ** 2
    num_, den = fraction(together(e)); num_ = expand(num_)
    return Q(T9, 'Repeated factors', 'hard', 'Express\n(%s)/(%s)\nin partial fractions.' % (F(num_), F(factor(den))),
             scheme=[['B1', 'form A/(x %s) + B/(x %s) + C/(x %s)^2' % (sgn(-a), sgn(-b), sgn(-b))], ['M1', 'substitutes x = %d and x = %d to find A and C' % (a, b)], ['M1', 'compares x^2 coefficients (or another value of x) to find B'], ['A1', F(apart(e, x))]])

def pf_improper(rng):
    a, b = rng.sample(range(-4, 5), 2); A_, B_ = R(rng, -5, 5, (0,)), R(rng, -5, 5, (0,)); c = R(rng, 1, 3); d = R(rng, -4, 4)
    e = c + A_ / (x - a) + B_ / (x - b) if rng.random() < 0.5 else c * x + d + A_ / (x - a) + B_ / (x - b)
    num_, den = fraction(together(e)); num_ = expand(num_); den = expand(den)
    return Q(T9, 'Improper fractions', 'exam', 'Given that\n(%s)/(%s) = %s + C/(%s) + D/(%s)\nfind the values of the constants.' % (F(num_), F(den), 'A' if Poly(num_, x).degree() == 2 else 'Ax + B', F(x - a), F(x - b)),
             scheme=[['M1', 'divides by %s, or compares x^2 coefficients, for the polynomial part' % F(den)], ['A1', 'polynomial part ' + F(c if Poly(num_, x).degree() == 2 else c * x + d)], ['M1', 'substitutes x = %d and x = %d' % (a, b)], ['A1', 'C = %d' % A_], ['A1', 'D = %d' % B_]])

def pf_series(rng):
    a, b = rng.sample([1, 2, 3, -1, -2, -3], 2); A_, B_ = R(rng, 1, 5), R(rng, -5, 5, (0,))
    e = A_ / (1 + a * x) + B_ / (1 + b * x)
    num_ = expand(A_ * (1 + b * x) + B_ * (1 + a * x))
    ser = series(e, x, 0, 3).removeO()
    L = lambda c: '(1 %s)' % (('+ ' if c > 0 else '- ') + ('' if abs(c) == 1 else str(abs(c))) + 'x')
    fr = lambda A, c: '%d/%s' % (A, L(c))
    pf = fr(A_, a) + (' + ' + fr(B_, b) if B_ > 0 else ' - ' + fr(-B_, b))
    return Q(T9, 'Linear factors', 'exam', 'f(x) = (%s)/(%s%s)' % (F(num_), L(a), L(b)), parts=[
        ('Express f(x) in partial fractions.', [['M1', 'A/%s + B/%s, substitutes x = %s and x = %s' % (L(a), L(b), F(Rational(-1, a)), F(Rational(-1, b)))], ['A1', pf]]),
        ('Hence find the series expansion of f(x) in ascending powers of x, up to and including the term in x^2.', [['M1', '%d%s^-1 = %s' % (A_, L(a), F(expand(series(A_ / (1 + a * x), x, 0, 3).removeO()), asc=True))], ['M1', '%d%s^-1 = %s, then adds' % (B_, L(b), F(expand(series(B_ / (1 + b * x), x, 0, 3).removeO()), asc=True))], ['A1', F(expand(ser), asc=True)]]),
        ('State the range of values of x for which the expansion is valid.', [['B1', '|x| < 1/%d' % max(abs(a), abs(b)) if max(abs(a), abs(b)) > 1 else '|x| < 1']])])

# ---------- 1.2.10 Functions in modelling ----------
T10 = '1.2.10 Functions in modelling'
def model_profit(rng):
    a = Rational(R(rng, 1, 5), 10); b = R(rng, 4, 20); c = R(rng, 10, 60)
    P = -a * x ** 2 + b * x - c
    xm = b / (2 * a); Pm = P.subs(x, xm)
    if Pm <= 0: return None
    br = sorted([v for v in solve(P, x)], key=float)
    return Q(T10, 'Quadratic models', 'standard', 'A company models its daily profit, P thousand pounds, when it sells x hundred items, by\nP = %s' % F(P), parts=[
        ('Find the profit when no items are sold and explain its meaning in context.', [['B1', 'P = -%d: a loss of £%d000, e.g. fixed costs' % (c, c)]]),
        ('Find the number of items that should be sold to maximise profit and state the maximum profit.', [['M1', 'dP/dx = %s = 0, or completes the square' % F(diff(P, x))], ['A1', 'x = %s (hundred items)' % F(xm)], ['A1', 'P = %s thousand pounds' % F(Pm)]]),
        ('Find the range of x for which the company makes a profit, to 3 significant figures.', [['M1', 'solves P = 0'], ['A1', '%s < x < %s' % (num(br[0]), num(br[1]))]])])

def model_exp_fn(rng):
    A0 = R(rng, 20, 90); kk = Rational(R(rng, 2, 9), 100); T_ = R(rng, 15, 25)
    th = T_ + A0 * exp(-kk * t)
    tt = R(rng, 5, 20)
    tgt = T_ + R(rng, 2, A0 // 2)
    sol = log(A0 / (tgt - T_)) / kk
    return Q(T10, 'Exponential models', 'hard', 'The temperature, theta degrees C, of a cup of tea t minutes after it is made is modelled by\ntheta = %d + %d e^(-%gt)' % (T_, A0, float(kk)), parts=[
        ('State the initial temperature.', [['B1', '%d degrees C' % (T_ + A0)]]),
        ('Find the temperature after %d minutes, to 1 decimal place.' % tt, [['B1', dp(th.subs(t, tt), 1) + ' degrees C']]),
        ('Find the time taken for the temperature to fall to %d degrees C, to 3 significant figures.' % tgt, [['M1', 'e^(-%gt) = %s' % (float(kk), F(Rational(tgt - T_, A0)))], ['M1', 'takes ln of both sides: -%gt = ln(%s)' % (float(kk), F(Rational(tgt - T_, A0)))], ['A1', num(sol) + ' minutes']]),
        ('State the temperature of the room according to the model, with a reason.', [['B1', '%d degrees C, since the exponential term tends to 0' % T_]])])

def model_mod(rng):
    a = R(rng, 2, 6); b = R(rng, 2, 9); c = R(rng, 10, 30)
    return Q(T10, 'Modulus models', 'exam', 'The height above the ground, h m, of a bouncing ball after t seconds is modelled by\nh = %d - |%d - %dt|, for 0 <= t <= %s' % (c, c, a * 2, F(Rational(c, a))), parts=[
        ('Find the maximum height reached by the ball and the time at which it occurs.', [['M1', 'modulus is 0 when t = ' + F(Rational(c, 2 * a))], ['A1', '%d m at t = %s s' % (c, F(Rational(c, 2 * a)))]]),
        ('Find the times when the ball is %d m above the ground.' % b, [['M1', '|%d - %dt| = %d' % (c, 2 * a, c - b)], ['A1', 't = %s and t = %s' % (F(Rational(b, 2 * a)), F(Rational(2 * c - b, 2 * a)))]]),
        ('Comment on the suitability of the model.', [['B1', 'the graph is made of straight lines, so the speed is constant; a real ball follows a curved path']])]) if c - b > 0 else None

def register(B):
    for f, c in [(ind_form, 12), (ind_split, 10), (ind_eq, 10), (ind_eval, 6), (ind_sub, 6), (ind_show, 6),
                 (surd_simp, 10), (surd_rat, 15), (surd_eq, 8), (surd_geo, 10),
                 (q_cts, 14), (q_disc, 12), (q_hidden, 8), (q_model, 10),
                 (sim_lq, 18), (sim_circle, 12), (sim_tangent, 12),
                 (ineq_quad, 12), (ineq_both, 10), (ineq_k, 10), (ineq_region, 6), (ineq_frac, 6),
                 (poly_factor, 14), (poly_rem, 10), (poly_div, 10), (poly_sketch, 8),
                 (mod_eq, 12), (mod_ineq, 10), (recip_inter, 10), (prop, 10),
                 (comp_inv, 18), (comp_solve, 12), (inv_graph, 10),
                 (transf, 14), (transf_fn, 12), (transf_vertex, 14),
                 (pf_lin, 14), (pf_rep, 10), (pf_improper, 10), (pf_series, 8),
                 (model_profit, 15), (model_exp_fn, 15), (model_mod, 10)]:
        got = B.run(f, c)
        if got < c: print('short', f.__name__, got, c)
