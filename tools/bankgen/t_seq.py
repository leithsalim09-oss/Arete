from core import *
R = lambda rng, a, b, ex=(): rng.choice([v for v in range(a, b + 1) if v not in ex])
F = fmt
def sgn(v): return ('+ ' + F(v)) if v >= 0 else ('- ' + F(-v))
def pt(p): return '(%s, %s)' % (F(p[0]), F(p[1]))
def line_eq(m, p):  # ax + by + c = 0 integers
    a, b = (m.q * 1, 1) if False else (None, None)
    e = expand((y - p[1]) - m * (x - p[0]))
    e = e * fraction(together(e))[1] if fraction(together(e))[1] != 1 else e
    e = expand(e * ilcm(*[term.as_coeff_Mul()[0].q for term in Add.make_args(e)]))
    if e.coeff(x) < 0 or (e.coeff(x) == 0 and e.coeff(y) < 0): e = -e
    return F(e) + ' = 0'

# ---------- 1.3.0 Straight lines ----------
T0 = '1.3.0 Straight lines'
def sl_perp(rng):
    A_ = (R(rng, -6, 6), R(rng, -6, 6)); B_ = (R(rng, -6, 6), R(rng, -6, 6))
    if A_[0] == B_[0] or A_[1] == B_[1]: return None
    m = Rational(B_[1] - A_[1], B_[0] - A_[0]); M = (Rational(A_[0] + B_[0], 2), Rational(A_[1] + B_[1], 2))
    mp = -1 / m
    return Q(T0, 'Perpendicular bisectors', 'standard', 'The points A and B have coordinates %s and %s respectively.\nFind an equation of the perpendicular bisector of AB, giving your answer in the form ax + by + c = 0, where a, b and c are integers.' % (pt(A_), pt(B_)),
             scheme=[['B1', 'gradient of AB = ' + F(m)], ['B1', 'midpoint ' + pt(M)], ['M1', 'uses gradient ' + F(mp) + ' through the midpoint'], ['A1', line_eq(mp, M)]])

def sl_area(rng):
    m1 = R(rng, 1, 3); c1 = R(rng, 1, 8); m2 = R(rng, -3, -1); c2 = R(rng, 9, 16)
    X = Rational(c2 - c1, m1 - m2); Y = m1 * X + c1
    xi1 = Rational(-c1, m1); xi2 = Rational(-c2, m2)
    area = Rational(1, 2) * (xi2 - xi1) * Y
    return Q(T0, 'Intersections and areas', 'hard', 'The line l_1 has equation y = %s and the line l_2 has equation y = %s.\nThe lines meet at P, and meet the x-axis at A and B respectively.' % (F(m1 * x + c1), F(m2 * x + c2)), parts=[
        ('Find the coordinates of P.', [['M1', 'solves %s = %s' % (F(m1 * x + c1), F(m2 * x + c2))], ['A1', pt((X, Y))]]),
        ('Find the exact area of triangle APB.', [['B1', 'A = (%s, 0), B = (%s, 0)' % (F(xi1), F(xi2))], ['M1', '1/2 x base x height'], ['A1', F(area)]])])

def sl_basic(rng):
    a, b, c = R(rng, 1, 6), R(rng, -6, 6, (0,)), R(rng, -12, 12)
    P = (R(rng, -5, 5), R(rng, -5, 5))
    m = Rational(-a, b); kind = rng.choice(['parallel', 'perpendicular'])
    mm = m if kind == 'parallel' else -1 / m
    return Q(T0, 'Parallel and perpendicular lines', 'easy', 'The line l has equation %s.\nFind an equation of the line that is %s to l and passes through %s. Give your answer in the form y = mx + c.' % (F(a * x + b * y + c) + ' = 0', kind, pt(P)),
             scheme=[['M1', 'gradient of l = ' + F(m)], ['M1', 'uses gradient %s through %s' % (F(mm), pt(P))], ['A1', 'y = ' + F(expand(mm * (x - P[0]) + P[1]))]], style='skill')

def sl_model(rng):
    a = R(rng, 20, 60); b = R(rng, 2, 9); t1, t2 = 2, R(rng, 5, 9)
    v1 = a + b * t1; v2 = a + b * t2
    return Q(T0, 'Linear models', 'standard', 'The cost, C pounds, of hiring a van for d days is modelled by a linear relationship. Hiring the van for %d days costs £%d and hiring it for %d days costs £%d.' % (t1, v1, t2, v2), parts=[
        ('Find an equation linking C and d.', [['M1', 'gradient = (%d - %d)/(%d - %d)' % (v2, v1, t2, t1)], ['A1', 'C = %dd + %d' % (b, a)]]),
        ('Interpret the gradient and the intercept in context.', [['B1', '£%d is the cost per day' % b], ['B1', '£%d is a fixed charge' % a]]),
        ('Explain why the model may not be valid for very long hire periods.', [['B1', 'e.g. discounts for long hires, so cost not linear']])])

# ---------- 1.3.1 Circles ----------
T1 = '1.3.1 Circles'
def circ_cts(rng):
    a, b = R(rng, -7, 7, (0,)), R(rng, -7, 7, (0,)); r2 = R(rng, 4, 60)
    e = expand((x - a) ** 2 + (y - b) ** 2 - r2)
    return Q(T1, 'Centre and radius', 'easy', 'The circle C has equation\n%s = 0\nFind the coordinates of the centre of C and the exact radius of C.' % F(e),
             scheme=[['M1', 'completes the square: (x %s)^2 + (y %s)^2 = %d' % (sgn(-a), sgn(-b), r2)], ['A1', 'centre (%d, %d)' % (a, b)], ['A1', 'radius ' + F(sqrt(r2))]], style='skill')

def circ_tangent(rng):
    a, b = R(rng, -5, 5), R(rng, -5, 5); dx, dy = rng.choice([(3, 4), (4, 3), (1, 2), (2, 1), (5, 12), (1, 3), (2, 3), (-3, 4), (-1, 2), (4, -3)])
    P = (a + dx, b + dy); r2 = dx * dx + dy * dy
    mr = Rational(dy, dx); mt = -1 / mr
    return Q(T1, 'Tangents and normals', 'standard', 'The circle C has centre (%d, %d) and passes through the point P%s.' % (a, b, pt(P)), parts=[
        ('Find an equation for C.', [['M1', 'r^2 = %d^2 + %d^2' % (dx, dy)], ['A1', F((x - a) ** 2) + ' + ' + F((y - b) ** 2) + ' = %d' % r2]]),
        ('Find an equation of the tangent to C at P, giving your answer in the form ax + by + c = 0.', [['B1', 'gradient of radius ' + F(mr)], ['M1', 'tangent gradient ' + F(mt)], ['A1', line_eq(mt, P)]])])

def circ_diam(rng):
    A_ = (R(rng, -6, 6), R(rng, -6, 6)); B_ = (A_[0] + 2 * R(rng, -4, 4), A_[1] + 2 * R(rng, -4, 4))
    if A_ == B_: return None
    C_ = ((A_[0] + B_[0]) // 2, (A_[1] + B_[1]) // 2); r2 = (A_[0] - C_[0]) ** 2 + (A_[1] - C_[1]) ** 2
    return Q(T1, 'Circle equations', 'standard', 'The points A%s and B%s are the ends of a diameter of the circle C.\nFind an equation for C.' % (pt(A_), pt(B_)),
             scheme=[['B1', 'centre %s' % pt(C_)], ['M1', 'radius^2 from centre to A'], ['A1', F((x - C_[0]) ** 2) + ' + ' + F((y - C_[1]) ** 2) + ' = %d' % r2]])

def circ_k(rng):
    a, b = R(rng, -6, 6, (0,)), R(rng, -6, 6, (0,))
    # x^2+y^2 + 2a x + 2b y + k = 0 represents a circle -> k < a^2+b^2 ; also C does not meet x axis -> k > a^2 ... 
    e = x ** 2 + y ** 2 - 2 * a * x - 2 * b * y + k
    lo = a * a  # meets x-axis when (x-a)^2 = a^2 + b^2 - k - b^2 ... y=0: x^2 - 2ax + k = 0 no roots iff k > a^2
    hi = a * a + b * b
    return Q(T1, 'Circle problem solving', 'exam', 'The circle C has equation\n%s + k = 0\nwhere k is a constant.' % F(e - k), parts=[
        ('Find the coordinates of the centre of C.', [['B1', '(%d, %d)' % (a, b)]]),
        ('Find the range of possible values of k.', [['M1', 'r^2 = %d - k > 0' % hi], ['A1', 'k < %d' % hi]]),
        ('Given that C does not meet the x-axis, find the range of possible values of k.', [['M1', 'sets y = 0: %s + k = 0 with b^2 - 4ac < 0' % F(x ** 2 - 2 * a * x)], ['A1', '%d < k < %d' % (lo, hi)]])])

def circ_line(rng):
    a, b = R(rng, -4, 4), R(rng, -4, 4); r2 = rng.choice([5, 10, 13, 20, 25])
    m = R(rng, -3, 3)
    # line y = m x + c tangent: distance |m a - b + c|/sqrt(m^2+1) = r
    cs = solve(Eq((m * a - b + k) ** 2, r2 * (m * m + 1)), k)
    if not all(v.is_rational for v in cs): kind = 'exact'
    return Q(T1, 'Tangents and normals', 'exam', 'The circle C has equation %s + %s = %d.\nThe line y = %s is a tangent to C.\nFind the possible values of the constant k.' % (F((x - a) ** 2), F((y - b) ** 2), r2, F(m * x + k)),
             scheme=[['M1', 'substitutes y = %s into the equation of C' % F(m * x + k)], ['A1', '%s = 0' % ' + '.join(('(%s)' % F(c_) if isinstance(c_, Add) else F(c_)) + ('x^2' if p_ == 2 else 'x' if p_ == 1 else '') for p_, c_ in zip((2, 1, 0), Poly(expand((x - a) ** 2 + (m * x + k - b) ** 2 - r2), x).all_coeffs()) if c_ != 0)], ['M1', 'uses b^2 - 4ac = 0: %s = 0' % F(expand(Poly(expand((x - a) ** 2 + (m * x + k - b) ** 2 - r2), x).discriminant()))], ['A1', 'k = ' + ' or '.join(F(v) for v in cs)]])

def circ_tri(rng):
    # angle in semicircle: show AB is a diameter
    a, b = R(rng, -4, 4), R(rng, -4, 4)
    pts = [(dx, dy) for dx in range(-10, 11) for dy in range(-10, 11) if dx * dx + dy * dy == 25]
    p, q = rng.sample(pts, 2)
    A_ = (a + p[0], b + p[1]); B_ = (a - p[0], b - p[1]); C_ = (a + q[0], b + q[1])
    if C_ in (A_, B_): return None
    return Q(T1, 'Circle problem solving', 'hard', 'The points A%s, B%s and C%s lie on a circle.' % (pt(A_), pt(B_), pt(C_)), parts=[
        ('Show that angle ACB = 90 degrees.', [['M1', 'gradient AC = %s, gradient BC = %s (or Pythagoras)' % ('undefined' if C_[0] == A_[0] else F(Rational(C_[1] - A_[1], C_[0] - A_[0])), 'undefined' if C_[0] == B_[0] else F(Rational(C_[1] - B_[1], C_[0] - B_[0])))], ['A1', 'product of gradients = -1 (or AC^2 + BC^2 = AB^2), so 90 degrees']]),
        ('Hence find an equation of the circle.', [['M1', 'AB is a diameter: centre (%d, %d)' % (a, b)], ['A1', F((x - a) ** 2) + ' + ' + F((y - b) ** 2) + ' = 25']])])

# ---------- 1.3.2 Parametric equations ----------
T2 = '1.3.2 Parametric equations'
def par_cart(rng):
    kind = rng.choice(['lin', 'trig', 'trig2', 'recip'])
    a, b, c = R(rng, 1, 5), R(rng, -5, 5, (0,)), R(rng, 2, 6)
    if kind == 'lin':
        xs = a * t + b; ys = t ** 2 - c
        cart = expand(((x - b) / a) ** 2 - c)
        return Q(T2, 'Converting to Cartesian', 'easy', 'A curve has parametric equations\nx = %s, y = %s\nFind a Cartesian equation of the curve.' % (F(xs), F(ys)), scheme=[['M1', 't = (x %s)/%d' % (sgn(-b), a) if a > 1 else 't = x %s' % sgn(-b)], ['A1', 'y = ' + F(cart)]], style='skill')
    if kind == 'trig':
        return Q(T2, 'Converting to Cartesian', 'standard', 'A curve has parametric equations\nx = %d cos t %s, y = %d sin t %s, 0 <= t < 2pi\nShow that the curve is a circle and state its centre and radius.' % (c, sgn(b), c, sgn(a)),
                 scheme=[['M1', 'uses cos^2 t + sin^2 t = 1'], ['A1', '(x %s)^2 + (y %s)^2 = %d' % (sgn(-b), sgn(-a), c * c)], ['A1', 'centre (%d, %d), radius %d' % (b, a, c)]])
    if kind == 'trig2':
        return Q(T2, 'Converting to Cartesian', 'hard', 'A curve has parametric equations\nx = %d sin t, y = %d cos 2t, -pi/2 <= t <= pi/2' % (c, a), parts=[
            ('Show that a Cartesian equation of the curve is y = %s, giving the domain.' % F(a - Rational(2 * a, c * c) * x ** 2), [['M1', 'uses cos 2t = 1 - 2 sin^2 t'], ['A1', 'y = %s' % F(a - Rational(2 * a, c * c) * x ** 2)], ['B1', '-%d <= x <= %d' % (c, c)]]),
            ('State the range of y.', [['B1', '-%d <= y <= %d' % (a, a)]])])
    xs = c / (t + 1); ys = a * t - b
    cart = simplify(a * (c / x - 1) - b)
    return Q(T2, 'Converting to Cartesian', 'standard', 'A curve has parametric equations\nx = %s, y = %s, t > -1\nShow that a Cartesian equation of the curve is y = (A + Bx)/x, stating the values of A and B.' % (F(xs), F(ys)),
             scheme=[['M1', 't = %d/x - 1' % c], ['M1', 'substitutes into y'], ['A1', 'y = (%s)/x' % F(expand(a * c - (a + b) * x))]])

def par_points(rng):
    a = R(rng, 1, 4); b = R(rng, 1, 9); c = R(rng, -6, 6)
    xs = t ** 2 - b; ys = a * t + c
    # meets y-axis where t^2 = b ; choose b perfect square
    b = rng.choice([1, 4, 9, 16]); xs = t ** 2 - b
    tv = sqrt(b)
    return Q(T2, 'Points on parametric curves', 'standard', 'The curve C has parametric equations\nx = %s, y = %s' % (F(xs), F(ys)), parts=[
        ('Find the coordinates of the points where C meets the y-axis.', [['M1', 't^2 = %d, t = +/-%s' % (b, F(tv))], ['A1', '(0, %s) and (0, %s)' % (F(a * tv + c), F(-a * tv + c))]]),
        ('Find the coordinates of the point where C meets the line y = %d.' % (a * 3 + c), [['M1', 't = 3'], ['A1', '(%d, %d)' % (9 - b, a * 3 + c)]])])

def par_area(rng):
    a = R(rng, 1, 4); b = R(rng, 1, 3)
    xs = a * t ** 2; ys = b * t ** 3 if False else b * t
    t1 = R(rng, 1, 3)
    area = integrate(ys * diff(xs, t), (t, 0, t1))
    return Q(T2, 'Area under parametric curves', 'exam', 'The curve C has parametric equations\nx = %s, y = %s, t >= 0\nThe region R is bounded by C, the x-axis and the line x = %d.' % (F(xs), F(ys), a * t1 * t1), parts=[
        ('Show that the area of R is given by int_0^%d %s dt' % (t1, F(expand(ys * diff(xs, t)))), [['M1', 'uses area = int y dx/dt dt'], ['B1', 'dx/dt = ' + F(diff(xs, t))], ['A1', 'correct limits 0 and %d' % t1]]),
        ('Hence find the exact area of R.', [['M1', 'integrates: [%s] from 0 to %d' % (F(integrate(expand(ys * diff(xs, t)), t)), t1)], ['A1', F(area)]])])

# ---------- 1.3.3 Parametric modelling ----------
T3 = '1.3.3 Parametric modelling'
def pm_ball(rng):
    u_ = R(rng, 10, 25); v_ = R(rng, 10, 25); g = Rational(49, 10)
    xs = u_ * t; ys = v_ * t - g * t ** 2
    tl = Rational(v_, 1) / g; rng_ = u_ * tl; tm = tl / 2; hm = ys.subs(t, tm)
    return Q(T3, 'Projectile paths', 'hard', 'A ball is kicked from a point O on horizontal ground. Its position t seconds later is modelled by\nx = %d t, y = %d t - 4.9t^2\nwhere x m is the horizontal distance from O and y m is the height above the ground.' % (u_, v_), parts=[
        ('Find the horizontal distance travelled by the ball before it hits the ground, to 3 significant figures.', [['M1', 'y = 0: t = %s' % num(tl)], ['A1', num(rng_) + ' m']]),
        ('Find a Cartesian equation of the path, in the form y = ax - bx^2.', [['M1', 't = x/%d' % u_], ['A1', 'y = %s x - %s x^2' % (F(Rational(v_, u_)), F(g / u_ ** 2) if False else num(g / u_ ** 2, 3))]]),
        ('Find the maximum height reached, to 3 significant figures.', [['M1', 'dy/dt = 0 or symmetry'], ['A1', num(hm) + ' m']])])

def pm_track(rng):
    a = R(rng, 20, 60); b = R(rng, 10, 40)
    return Q(T3, 'Paths and tracks', 'exam', 'A race track is modelled by the curve with parametric equations\nx = %d cos t, y = %d sin 2t, 0 <= t < 2pi\nwhere x and y are in metres.' % (a, b), parts=[
        ('Find the maximum value of y and the values of t at which it occurs.', [['M1', 'sin 2t = 1'], ['A1', 'y = %d at t = pi/4 and t = 5pi/4' % b]]),
        ('Find the coordinates of the points where the track crosses itself.', [['M1', 'x = 0 when t = pi/2, 3pi/2; y = 0 there'], ['A1', '(0, 0)']]),
        ('Show that a Cartesian equation of the track is y^2 = %s x^2 (1 - x^2/%d)' % (F(Rational(4 * b * b, a * a)), a * a), [['M1', 'y = %d sin t cos t, so y^2 = %d sin^2 t cos^2 t' % (2 * b, 4 * b * b)], ['M1', 'cos t = x/%d and sin^2 t = 1 - x^2/%d' % (a, a * a)], ['A1', 'y^2 = %d(x^2/%d)(1 - x^2/%d) = %s x^2 (1 - x^2/%d), cso' % (4 * b * b, a * a, a * a, F(Rational(4 * b * b, a * a)), a * a)]])])

def pm_line(rng):
    a, b = R(rng, 1, 6), R(rng, 1, 6); c, d = R(rng, -5, 5), R(rng, -5, 5)
    T_ = R(rng, 2, 6)
    speed = sqrt(a * a + b * b)
    return Q(T3, 'Straight-line motion', 'standard', 'A drone moves so that its position at time t seconds is (x, y), where\nx = %s, y = %s, t >= 0, and distances are in metres.' % (F(a * t + c), F(b * t + d)), parts=[
        ('Show that the drone moves along a straight line and find its equation.', [['M1', 'eliminates t: t = (%s)/%d, so y = %s' % (F(x - c), a, F(b * (x - c) / a + d) if a > 1 else F(b * (x - c) + d))], ['A1', 'y = ' + F(expand(Rational(b, a) * (x - c) + d)) + ', a straight line']]),
        ('Find the distance travelled in the first %d seconds, giving an exact answer.' % T_, [['M1', 'distance = %d x sqrt(%d^2 + %d^2)' % (T_, a, b)], ['A1', F(T_ * speed) + ' m']])])

# ---------- 1.4.0 Binomial (positive n) ----------
B0 = '1.4.0 Binomial expansion'
def bin_exp(rng):
    a = R(rng, 1, 4); b = R(rng, -4, 4, (0,)); nn = R(rng, 4, 8)
    e = expand((a + b * x) ** nn)
    terms = [e.coeff(x, i) * x ** i for i in range(4)]
    return Q(B0, 'Expansions and coefficients', 'easy', 'Find the first 4 terms, in ascending powers of x, of the binomial expansion of\n(%s)^%d\ngiving each term in its simplest form.' % (F(a + b * x) if a != 0 else '', nn),
             scheme=[['M1', 'binomial coefficients with powers of x: %s' % ' + '.join(('%s(%s)^%d(%s)^%d' % ('%dC%d' % (nn, i_) if i_ else '', a, nn - i_, F(b * x), i_)).replace('(%s)^0' % F(b * x), '').replace('^1(', '(').replace(')^1', ')').replace('(1)^%d' % (nn - i_), '') or '1' for i_ in range(4))], ['B1', 'first term %d' % (a ** nn)], ['A1', 'two of %s correct' % ', '.join(F(t_) for t_ in terms[1:])], ['A1', ' + '.join(F(t_) for t_ in terms).replace('+ -', '- ')]], style='skill')

def bin_unknown(rng):
    nn = R(rng, 5, 9); kk = R(rng, -5, 5, (0, 1, -1)); i, j = rng.sample([1, 2, 3], 2)
    ci = binomial(nn, i) * kk ** i; cj = binomial(nn, j) * kk ** j
    return Q(B0, 'Finding unknowns', 'hard', 'In the binomial expansion of (1 + kx)^%d, where k is a non-zero constant, the coefficient of x^%d is %s times the coefficient of x^%d.\nFind the value of k, and hence the coefficient of x^%d.' % (nn, j, F(Rational(cj, ci) if True else 0) if False else F(Rational(binomial(nn, j), binomial(nn, i)) * kk ** (j - i)), i, j) if False else
             'In the binomial expansion of (1 + kx)^%d, where k is a non-zero constant, the coefficient of x is %s.\nFind the value of k, and hence the coefficient of x^%d.' % (nn, F(nn * kk), j),
             scheme=[['M1', 'coefficient of x is %dC1 k: %dk = %d' % (nn, nn, nn * kk)], ['A1', 'k = %d' % kk], ['M1', '%dC%d k^%d = %d x (%d)^%d' % (nn, j, j, binomial(nn, j), kk, j)], ['A1', F(cj)]]) if i == 1 else None

def bin_unknown2(rng):
    nn = R(rng, 5, 10); kk = R(rng, -4, 4, (0, 1, -1))
    c2 = binomial(nn, 2) * kk ** 2; c3 = binomial(nn, 3) * kk ** 3
    ratio = Rational(c3, c2)
    return Q(B0, 'Finding unknowns', 'exam', 'In the binomial expansion of (1 + kx)^%d, where k is a constant, the coefficient of x^3 is %s times the coefficient of x^2.' % (nn, F(ratio)), parts=[
        ('Find the value of k.', [['M1', 'coefficients %dC2 k^2 = %dk^2 and %dC3 k^3 = %dk^3' % (nn, binomial(nn, 2), nn, binomial(nn, 3))], ['dM1', '%dk^3 = %s x %dk^2, so %dk = %s' % (binomial(nn, 3), F(ratio), binomial(nn, 2), binomial(nn, 3), F(ratio * binomial(nn, 2)))], ['A1', 'k = %d' % kk]]),
        ('Find the coefficient of x^4.', [['M1', '%dC4 k^4 = %d x (%d)^4' % (nn, binomial(nn, 4), kk)], ['A1', F(binomial(nn, 4) * kk ** 4)]])])

def bin_approx(rng):
    nn = R(rng, 6, 10); a = rng.choice([2, 1]); b = rng.choice([1, -1, 2, -2, 3])
    X = rng.choice([Rational(1, 100), Rational(1, 50), Rational(1, 20), Rational(1, 200)])
    val = a + b * X
    e = expand((a + b * x) ** nn)
    approx = sum(e.coeff(x, i) * X ** i for i in range(4))
    return Q(B0, 'Approximations', 'standard', '', parts=[
        ('Find the first four terms, in ascending powers of x, of the binomial expansion of (%s)^%d.' % (F(a + b * x), nn), [['M1', 'binomial coefficients'], ['A1', ' + '.join(F(e.coeff(x, i) * x ** i) for i in range(4)).replace('+ -', '- ')]]),
        ('Use your expansion, with a suitable value of x, to find an estimate for %s^%d. Give your answer to 4 decimal places.' % (dp(val, 3 if X.q > 100 else 2) if True else '', nn), [['B1', 'x = ' + F(X)], ['M1', 'substitutes into the expansion'], ['A1', dp(approx, 4)]])]) if False else \
        Q(B0, 'Approximations', 'standard', 'f(x) = (%s)^%d' % (F(a + b * x), nn), parts=[
        ('Find the first four terms, in ascending powers of x, of the binomial expansion of f(x).', [['M1', 'binomial coefficients: %dC1, %dC2, %dC3 = %d, %d, %d with powers of %d and %s' % (nn, nn, nn, binomial(nn, 1), binomial(nn, 2), binomial(nn, 3), a, F(b * x))], ['A1', ' + '.join(F(e.coeff(x, i) * x ** i) for i in range(4)).replace('+ -', '- ')]]),
        ('Use your expansion, with a suitable value of x, to find an estimate for %s^%d. Give your answer to 4 decimal places.' % (str(float(val)), nn), [['B1', 'x = ' + F(X)], ['M1', 'substitutes x = %s: %s' % (F(X), ' + '.join(F(e.coeff(x, i)) + ('(%s)^%d' % (F(X), i) if i > 1 else '(%s)' % F(X) if i == 1 else '') for i in range(4)).replace('+ -', '- '))], ['A1', dp(approx, 4)]])])

def bin_product(rng):
    nn = R(rng, 5, 8); a = R(rng, 1, 3); b = R(rng, -3, 3, (0,)); c = R(rng, 1, 4) * rng.choice([1, -1])
    e = expand((1 + c * x) * (a + b * x) ** nn)
    co = e.coeff(x, 2)
    return Q(B0, 'Expansions and coefficients', 'hard', 'Find the coefficient of x^2 in the expansion of\n(%s)(%s)^%d' % (F(1 + c * x), F(a + b * x), nn),
             scheme=[['M1', '(%s)^%d = %s + %s + %s + ...' % (F(a + b * x), nn, F(a ** nn), F(expand((a + b * x) ** nn).coeff(x, 1) * x), F(expand((a + b * x) ** nn).coeff(x, 2) * x ** 2))], ['M1', 'x^2 terms: 1 x %s + (%d) x %s' % (F(expand((a + b * x) ** nn).coeff(x, 2)), c, F(expand((a + b * x) ** nn).coeff(x, 1)))], ['A1', F(co)]])

def bin_const(rng):
    nn = rng.choice([4, 6, 8]); a = R(rng, 1, 3); b = R(rng, 1, 4) * rng.choice([1, -1])
    e = expand((a * x + b / x) ** nn)
    const = e.coeff(x, 0)
    return Q(B0, 'Expansions and coefficients', 'exam', 'Find the term independent of x in the binomial expansion of\n(%s)^%d' % (F(a * x + b / x), nn),
             scheme=[['M1', 'general term %dCr (%dx)^(%d - r)(%d/x)^r' % (nn, a, nn, b)], ['M1', 'powers: %d - 2r = 0 so r = %d' % (nn, nn // 2)], ['A1', '%dC%d x %d^%d x (%d)^%d = %s' % (nn, nn // 2, a, nn // 2, b, nn // 2, F(const))]])

# ---------- 1.4.1 Sequences ----------
S1 = '1.4.1 Sequences'
def seq_rec(rng):
    a = R(rng, 1, 4); b = R(rng, -5, 5, (0,)); u1 = R(rng, -3, 5)
    us = [u1]
    for _ in range(4): us.append(a * us[-1] + b)
    return Q(S1, 'Recurrence relations', 'easy', 'A sequence is defined by\nu_1 = %d, u_(n+1) = %s' % (u1, F(a * symbols('u_n') + b)), parts=[
        ('Find u_2, u_3 and u_4.', [['B1', 'u_2 = %d' % us[1]], ['B1', 'u_3 = %d, u_4 = %d' % (us[2], us[3])]]),
        ('Find sum_(r=1)^4 u_r', [['B1', str(sum(us[:4]))]])], style='skill')

def seq_unknown(rng):
    kk = R(rng, -4, 6, (0,)); u1 = R(rng, 1, 5); c = R(rng, -5, 5, (0,))
    u2 = kk * u1 + c; u3 = kk * u2 + c
    a = symbols('k')
    return Q(S1, 'Recurrence relations', 'standard', 'A sequence is defined by\nu_1 = %d, u_(n+1) = k u_n %s\nwhere k is a constant. Given that u_3 = %d,' % (u1, sgn(c), u3), parts=[
        ('show that ' + F(u1 * a ** 2 + c * a + c - u3) + ' = 0', [['M1', 'u_2 = ' + F(u1 * a + c)], ['A1', 'u_3 = k(%s) %s = %d, so %s = 0, cso' % (F(u1 * a + c), sgn(c), u3, F(u1 * a ** 2 + c * a + c - u3))]]),
        ('find the possible values of k.', [['M1', 'solves %s = 0, e.g. %s' % (F(u1 * a ** 2 + c * a + c - u3), ('factorises: ' + F(factor(u1 * a ** 2 + c * a + c - u3))) if all(v.is_rational for v in solve(u1 * a ** 2 + c * a + c - u3, a)) else 'by the formula')], ['A1', 'k = ' + ' or '.join(F(v) for v in solve(u1 * a ** 2 + c * a + c - u3, a))]])])

def seq_period(rng):
    p = rng.choice([2, 3]); a = R(rng, 2, 9)
    if p == 2:
        u = [a, Rational(6, a) if False else None]
        kk = R(rng, 5, 15); u = [a, kk - a]
        tot = 50 * (u[0] + u[1]) if True else 0
        return Q(S1, 'Increasing, decreasing and periodic', 'standard', 'A sequence is defined by\nu_1 = %d, u_(n+1) = %d - u_n' % (a, kk), parts=[
            ('Describe the sequence.', [['B1', 'periodic with period 2: %d, %d, %d, ...' % (a, kk - a, a)]]),
            ('Find sum_(r=1)^100 u_r', [['M1', '50 pairs of (%d + %d)' % (a, kk - a)], ['A1', str(50 * kk)]])])
    u = [a]; f = lambda v: Rational(-1, 1) / (v - 1) if False else 1 - 1 / v
    for _ in range(3): u.append(f(u[-1]))
    if u[3] != a: return None
    s3 = sum(u[:3])
    return Q(S1, 'Increasing, decreasing and periodic', 'hard', 'A sequence is defined by\nu_1 = %d, u_(n+1) = 1 - 1/u_n' % a, parts=[
        ('Find u_2, u_3 and u_4 and hence state the order of the sequence.', [['M1', 'u_2 = %s, u_3 = %s' % (F(u[1]), F(u[2]))], ['A1', 'u_4 = %d, periodic of order 3' % a]]),
        ('Find sum_(r=1)^60 u_r', [['M1', '20 x (%s)' % F(s3)], ['A1', F(20 * s3)]])])

def seq_nth(rng):
    a, b, c = R(rng, 1, 3), R(rng, -6, 6), R(rng, -9, 9)
    un = a * n ** 2 + b * n + c
    tgt = R(rng, 4, 15); val = un.subs(n, tgt)
    return Q(S1, 'nth term', 'easy', 'The nth term of a sequence is u_n = %s.' % F(un), parts=[
        ('Find the first three terms.', [['B1', ', '.join(str(un.subs(n, i)) for i in (1, 2, 3))]]),
        ('Show that %d is a term of the sequence and find its position.' % val, [['M1', 'solves %s = %d' % (F(un), val)], ['A1', 'n = %d (rejects any non-integer or negative root)' % tgt]]),
        ('Determine whether the sequence is increasing.', [['B1', 'u_(n+1) - u_n = %s > 0 for n >= 1, so increasing' % F(expand(un.subs(n, n + 1) - un))]])], style='skill') if all(expand(un.subs(n, n + 1) - un).subs(n, i) > 0 for i in range(1, 30)) else None

# ---------- 1.4.2 Sigma notation ----------
S2 = '1.4.2 Sigma notation'
def sig_ap(rng):
    a, b = R(rng, 2, 9), R(rng, -6, 12); N = R(rng, 10, 40); s0 = R(rng, 1, 5)
    v = sum(a * i + b for i in range(s0, N + 1))
    return Q(S2, 'Sigma with AP and GP', 'easy', NC + 'Find sum_(r=%d)^%d (%s)' % (s0, N, F(a * r + b)),
             scheme=[['M1', 'recognises an arithmetic series with a = %d, d = %d, %d terms' % (a * s0 + b, a, N - s0 + 1)], ['M1', 'uses S_n = n/2(a + l)'], ['A1', str(v)]], style='skill')

def sig_gp(rng):
    a = R(rng, 1, 5); rr = rng.choice([2, 3, Rational(1, 2), Rational(1, 3)]); N = R(rng, 6, 12)
    v = sum(a * rr ** i for i in range(1, N + 1))
    return Q(S2, 'Sigma with AP and GP', 'standard', NC + 'Find the exact value of sum_(r=1)^%d %s' % (N, F(a * symbols('R') ** r).replace('R', F(rr) if rr.is_integer else '(' + F(rr) + ')')),
             scheme=[['M1', 'geometric with first term %s and ratio %s' % (F(a * rr), F(rr))], ['M1', 'uses S_n = a(1 - r^n)/(1 - r)'], ['A1', F(v)]])

def sig_inf(rng):
    a = R(rng, 1, 20); rr = rng.choice([Rational(1, 2), Rational(1, 3), Rational(2, 3), Rational(3, 4), Rational(-1, 2), Rational(1, 4)])
    s0 = R(rng, 0, 2)
    v = a * rr ** s0 / (1 - rr)
    return Q(S2, 'Sigma with AP and GP', 'hard', NC + 'Find the value of sum_(r=%d)^inf %d(%s)^r' % (s0, a, F(rr)),
             scheme=[['M1', 'first term %s, ratio %s' % (F(a * rr ** s0), F(rr))], ['M1', 'S_inf = a/(1 - r)'], ['A1', F(v)]])

def sig_write(rng):
    a = R(rng, 2, 7); d = R(rng, 2, 6); N = R(rng, 10, 30)
    last = a + (N - 1) * d
    return Q(S2, 'Writing in sigma notation', 'standard', 'Write the series\n%d + %d + %d + ... + %d\nin sigma notation, and find its sum.' % (a, a + d, a + 2 * d, last),
             scheme=[['M1', 'general term %s' % F(d * r + a - d)], ['A1', 'sum_(r=1)^%d (%s)' % (N, F(d * r + a - d))], ['A1', 'sum = %d' % (N * (a + last) // 2)]])

def sig_mix(rng):
    a = R(rng, 1, 4); N = R(rng, 5, 10); c = R(rng, 1, 5)
    v = sum(2 ** i + c * i for i in range(1, N + 1))
    return Q(S2, 'Evaluating sums', 'exam', NC + 'Find the value of sum_(r=1)^%d (2^r + %dr)' % (N, c),
             scheme=[['M1', 'splits: sum_(r=1)^%d 2^r + %d sum_(r=1)^%d r' % (N, c, N)], ['M1', 'sum 2^r = 2(2^%d - 1) = %d' % (N, 2 ** (N + 1) - 2)], ['M1', 'sum %dr = %d' % (c, c * N * (N + 1) // 2)], ['A1', str(v)]])

def sig_find_n(rng):
    a = R(rng, 1, 6); d = R(rng, 2, 6); N = R(rng, 8, 30)
    Sn = N * (2 * a + (N - 1) * d) // 2 if (N * (2 * a + (N - 1) * d)) % 2 == 0 else None
    if Sn is None: return None
    return Q(S2, 'Evaluating sums', 'hard', 'Given that sum_(r=1)^n (%s) = %d, find the value of n.' % (F(d * r + a - d), Sn),
             scheme=[['M1', 'sum = n/2(%d + %s)' % (a, F(d * n + a - d))], ['M1', 'forms a quadratic: %s = 0' % F(expand(n * (2 * a + (n - 1) * d) - 2 * Sn))], ['A1', 'n = %d' % N]])

# ---------- 1.4.3 Arithmetic series ----------
S3 = '1.4.3 Arithmetic series'
def ap_two(rng):
    a = R(rng, -10, 20); d = R(rng, -5, 8, (0,)); p, q = sorted(rng.sample(range(3, 25), 2)); N = R(rng, 20, 50)
    up = a + (p - 1) * d; uq = a + (q - 1) * d
    return Q(S3, 'nth term', 'standard', 'The %dth term of an arithmetic series is %d and the %dth term is %d.' % (p, up, q, uq), parts=[
        ('Find the first term and the common difference.', [['M1', 'a + %dd = %d and a + %dd = %d' % (p - 1, up, q - 1, uq)], ['A1', 'd = %d'% d], ['A1', 'a = %d' % a]]),
        ('Find the sum of the first %d terms.' % N, [['M1', 'S_n = n/2(2a + (n - 1)d)'], ['A1', str(N * (2 * a + (N - 1) * d) // 2)]])])

def ap_proof(rng):
    return Q(S3, 'Proving the sum formula', 'standard', 'Prove that the sum of the first n terms of an arithmetic series with first term a and common difference d is\nS_n = n/2(2a + (n - 1)d)',
             scheme=[['B1', 'S_n = a + (a + d) + ... + (a + (n - 1)d)'], ['M1', 'reverses: S_n = (a + (n - 1)d) + (a + (n - 2)d) + ... + a'], ['M1', 'adds the two: 2S_n = n(2a + (n - 1)d)'], ['A1', 'S_n = n/2(2a + (n - 1)d), cso']], style='skill')

def ap_ctx(rng):
    a = R(rng, 100, 300); d = R(rng, 10, 40); N = R(rng, 10, 24); tgt_n = R(rng, 30, 60)
    total = N * (2 * a + (N - 1) * d) // 2 if (N * (2 * a + (N - 1) * d)) % 2 == 0 else None
    if total is None: return None
    T_ = rng.choice([5000, 10000, 20000, 15000])
    nf = solve(n * (2 * a + (n - 1) * d) / 2 - T_, n)
    nf = [v for v in nf if v > 0][0]; nmin = ceiling(nf)
    return Q(S3, 'Problems in context', 'exam', 'Sam saves £%d in month 1, and each month after that saves £%d more than in the previous month.' % (a, d), parts=[
        ('Find the amount saved in month %d.' % N, [['M1', '%d + %d x %d' % (a, N - 1, d)], ['A1', '£%d' % (a + (N - 1) * d)]]),
        ('Find the total saved in the first %d months.' % N, [['M1', '%d/2(2 x %d + %d x %d)' % (N, a, N - 1, d)], ['A1', '£%d' % total]]),
        ('Find the month in which Sam\'s total savings first exceed £%d.' % T_, [['M1', 'n/2(%d + %d(n - 1)) > %d' % (2 * a, d, T_)], ['M1', 'solves the quadratic: n = %s' % num(nf, 4)], ['A1', 'month %d' % nmin]])])

def ap_show(rng):
    a = R(rng, 2, 15); d = R(rng, 2, 7)
    S = lambda m: m * (2 * a + (m - 1) * d) // 2 if (m * (2 * a + (m - 1) * d)) % 2 == 0 else Rational(m * (2 * a + (m - 1) * d), 2)
    p = R(rng, 5, 12); q = 2 * p
    return Q(S3, 'Sum of terms', 'hard', 'An arithmetic series has first term a and common difference d. The sum of the first %d terms is %s and the sum of the first %d terms is %s.\nFind a and d.' % (p, S(p), q, S(q)),
             scheme=[['M1', '%d/2(2a + %dd) = %s' % (p, p - 1, S(p))], ['M1', '%d/2(2a + %dd) = %s' % (q, q - 1, S(q))], ['M1', 'simplifies to %s and %s, then solves simultaneously' % (F(expand(p * (2 * y + (p - 1) * x))).replace('y', 'a').replace('x', 'd') + ' = %s' % F(2 * S(p)), F(expand(q * (2 * y + (q - 1) * x))).replace('y', 'a').replace('x', 'd') + ' = %s' % F(2 * S(q)))], ['A1', 'a = %d, d = %d' % (a, d)]])

# ---------- 1.4.4 Geometric series ----------
S4 = '1.4.4 Geometric series'
def gp_two(rng):
    a = R(rng, 2, 50) * rng.choice([1, 1, -1]); rr = rng.choice([2, 3, Rational(1, 2), Rational(-1, 2), Rational(2, 3), Rational(3, 2), -2])
    p = R(rng, 2, 4); q = p + rng.choice([2, 3])
    up = a * rr ** (p - 1); uq = a * rr ** (q - 1)
    if (q - p) % 2 == 0 and rr < 0: return None
    return Q(S4, 'nth term', 'standard', 'The %s term of a geometric series is %s and the %s term is %s.' % (['', '', 'second', 'third', 'fourth'][p], F(up), ['', '', '', '', 'fourth', 'fifth', 'sixth', 'seventh'][q], F(uq)), parts=[
        ('Find the common ratio and the first term.', [['M1', 'r^%d = %s' % (q - p, F(uq / up))], ['A1', 'r = ' + F(rr)], ['A1', 'a = ' + F(a)]]),
        ('Find the sum of the first 10 terms, to 3 significant figures if not exact.', [['M1', 'S_n = a(1 - r^n)/(1 - r)'], ['A1', F(a * (1 - rr ** 10) / (1 - rr)) if abs(a * (1 - rr ** 10) / (1 - rr)) < 100000 and (a * (1 - rr ** 10) / (1 - rr)).is_integer else num(a * (1 - rr ** 10) / (1 - rr))]])])

def gp_inf(rng):
    rr = rng.choice([Rational(1, 2), Rational(1, 3), Rational(1, 4), Rational(2, 3), Rational(3, 4), Rational(2, 5), Rational(3, 5), Rational(-1, 2), Rational(-1, 3)])
    a = R(rng, 4, 60)
    Sinf = a / (1 - rr)
    return Q(S4, 'Sum to infinity', 'hard', 'A geometric series has common ratio r and first term a. The sum to infinity is %s and the second term is %s.' % (F(Sinf), F(a * rr)), parts=[
        ('Show that %s r^2 - %s r + %s = 0' % tuple(F(v) for v in Poly(expand((symbols('S') * 0 + Sinf) * r * (1 - r) - a * rr), r).all_coeffs()) if False else 'Show that r satisfies ' + F(-primitive(expand(Sinf * r * (1 - r) - a * rr))[1]) + ' = 0', [['M1', 'a/(1 - r) = %s and ar = %s' % (F(Sinf), F(a * rr))], ['A1', 'a = (%s)/r, so (%s)/(r(1 - r)) = %s, giving %s = 0, cso' % (F(a * rr), F(a * rr), F(Sinf), F(-primitive(expand(Sinf * r * (1 - r) - a * rr))[1]))]]),
        ('Given that the series is convergent with %s, find r and a.' % ('r > 0' if rr > 0 else 'r < 0'), [['M1', 'solves the quadratic: r = %s, picks |r| < 1 with the right sign' % ' or '.join(F(v) for v in solve(Sinf * r * (1 - r) - a * rr, r))], ['A1', 'r = ' + F(rr)], ['A1', 'a = ' + F(a)]])]) if len([v for v in solve(Sinf * r * (1 - r) - a * rr, r) if abs(v) < 1 and (v > 0) == (rr > 0)]) == 1 else None

def gp_n(rng):
    a = R(rng, 1, 9); rr = rng.choice([Rational(3, 2), Rational(5, 4), Rational(6, 5), 2, Rational(11, 10)]); T_ = rng.choice([1000, 5000, 10000, 500])
    nf = log(1 + T_ * (rr - 1) / a) / log(rr)
    nmin = ceiling(nf)
    return Q(S4, 'Sum of terms', 'exam', 'A geometric series has first term %d and common ratio %s.\nFind the smallest value of n for which the sum of the first n terms exceeds %d.' % (a, F(rr), T_),
             scheme=[['M1', '%d(%s^n - 1)/(%s) > %d' % (a, F(rr) if rr.is_integer else '(' + F(rr) + ')', F(rr - 1), T_)], ['M1', 'uses logs: n > ' + num(nf, 4)], ['A1', 'n = %d' % nmin]])

def gp_proof(rng):
    return Q(S4, 'Proving the sum formula', 'standard', 'Prove that the sum of the first n terms of a geometric series with first term a and common ratio r is\nS_n = a(1 - r^n)/(1 - r), r != 1',
             scheme=[['B1', 'S_n = a + ar + ... + ar^(n - 1)'], ['M1', 'rS_n = ar + ar^2 + ... + ar^n'], ['M1', 'subtracts: S_n - rS_n = a - ar^n'], ['A1', 'factorises and divides by (1 - r)']], style='skill')

def gp_ctx(rng):
    P = R(rng, 10, 40) * 1000; g = rng.choice([2, 3, 4, 5, 6]); N = R(rng, 5, 12)
    rr = 1 + Rational(g, 100)
    return Q(S4, 'Problems in context', 'exam', 'A company\'s profit in year 1 is £%d. The profit is modelled to increase by %d%% each year.' % (P, g), parts=[
        ('Show that the profit in year 3 is £%s.' % dp(P * rr ** 2, 2), [['M1', '%d x %s^2' % (P, dp(rr, 2))], ['A1', '£' + dp(P * rr ** 2, 2)]]),
        ('Find the total profit over the first %d years, to the nearest £.' % N, [['M1', 'S_n with a = %d, r = %s' % (P, dp(rr, 2))], ['A1', '£%d' % round(P * (rr ** N - 1) / (rr - 1))]]),
        ('Find the first year in which the profit exceeds £%d.' % (2 * P), [['M1', '%d x %s^(n - 1) > %d' % (P, dp(rr, 2), 2 * P)], ['M1', 'uses logs: n - 1 > log 2/log %s = %s' % (dp(rr, 2), num(log(2) / log(rr), 4))], ['A1', 'year %d' % (floor(log(2) / log(rr)) + 2)]])])

# ---------- 1.4.5 Sequences in modelling ----------
S5 = '1.4.5 Sequences in modelling'
def sm_loan(rng):
    L_ = R(rng, 5, 30) * 1000; i_ = rng.choice([2, 3, 4, 5]); P = R(rng, 1, 4) * 500
    rr = 1 + Rational(i_, 100)
    vals = [L_]
    for _ in range(3): vals.append(vals[-1] * rr - P)
    return Q(S5, 'Recurrence models', 'hard', 'A loan of £%d is taken out. At the end of each year, interest of %d%% is added to the amount owed and then a repayment of £%d is made. The amount owed after n years is A_n, with A_0 = %d.' % (L_, i_, P, L_), parts=[
        ('Write down a recurrence relation for A_(n+1) in terms of A_n.', [['B1', 'A_(n+1) = %s A_n - %d' % (dp(rr, 2), P)]]),
        ('Find the amount owed after 3 years, to the nearest penny.', [['M1', 'A_1 = %s, A_2 = %s, then A_3 = %s A_2 - %d' % (dp(vals[1], 2), dp(vals[2], 2), dp(rr, 2), P)], ['A1', '£' + dp(vals[3], 2)]]),
        ('Show that A_n = %s(%s^n) + %s' % (F(L_ - P / (rr - 1)), dp(rr, 2), F(P / (rr - 1))) if L_ - P / (rr - 1) != 0 else 'Explain what happens to A_n in the long term.', [['M1', 'A_n = %d(%s^n) - %d(1 + %s + ... + %s^(n - 1)) = %d(%s^n) - %d(%s^n - 1)/%s' % (L_, dp(rr, 2), P, dp(rr, 2), dp(rr, 2), L_, dp(rr, 2), P, dp(rr, 2), dp(rr - 1, 2))], ['A1', '= (%d - %s)%s^n + %s, cso' % (L_, F(P / (rr - 1)), dp(rr, 2), F(P / (rr - 1)))]])])

def sm_ap(rng):
    a = R(rng, 3, 15); d = R(rng, 1, 4); N = R(rng, 15, 40)
    return Q(S5, 'Arithmetic models', 'standard', 'A runner trains every day. On day 1 they run %d km, and each day they run %s km more than the day before.' % (a, F(Rational(d, 2))), parts=[
        ('Find the distance run on day %d.' % N, [['M1', '%d + %d x %s' % (a, N - 1, F(Rational(d, 2)))], ['A1', F(a + (N - 1) * Rational(d, 2)) + ' km']]),
        ('Find the total distance run in the first %d days.' % N, [['M1', '%d/2(2 x %d + %d x %s)' % (N, a, N - 1, F(Rational(d, 2)))], ['A1', F(N * (2 * a + (N - 1) * Rational(d, 2)) / 2) + ' km']]),
        ('State one reason why this model is unrealistic in the long term.', [['B1', 'e.g. by day 100 the model says %s km in one day: the distance grows without limit, which a runner cannot do' % F(a + 99 * Rational(d, 2))]])])

def sm_bounce(rng):
    h = R(rng, 2, 10); e = rng.choice([Rational(1, 2), Rational(2, 3), Rational(3, 4), Rational(3, 5), Rational(4, 5)])
    total = h + 2 * h * e / (1 - e)
    return Q(S5, 'Geometric models', 'exam', 'A ball is dropped from a height of %d m. After each bounce it rises to %s of the height from which it fell.' % (h, F(e)), parts=[
        ('Find the height reached after the 4th bounce, to 3 significant figures.', [['M1', '%d x (%s)^4' % (h, F(e))], ['A1', num(h * e ** 4) + ' m']]),
        ('Find the total distance travelled by the ball before it comes to rest, according to the model.', [['M1', '%d + 2 x S_inf of heights after bounces' % h], ['M1', 'S_inf = %s/(1 - %s)' % (F(h * e), F(e))], ['A1', F(total) + ' m']]),
        ('Comment on the model.', [['B1', 'e.g. the model has infinitely many bounces, but a real ball stops after a finite number (or: air resistance and energy loss are not exactly %s each bounce)' % F(e)]])])

# ---------- 1.4.6 Binomial rational n ----------
B6 = '1.4.6 Binomial expansion, rational n'
def br_exp(rng):
    nn = rng.choice([Rational(1, 2), Rational(-1, 2), -1, -2, -3, Rational(1, 3), Rational(-1, 3), Rational(3, 2), Rational(2, 3)])
    a = rng.choice([1, 1, 4, 9, 2, 8, 27]); b = R(rng, -4, 4, (0,))
    if nn.q == 3 and a not in (1, 8, 27): return None
    if nn.q == 2 and a not in (1, 4, 9): return None
    e = (a + b * x) ** nn
    ser = series(e, x, 0, 4).removeO()
    terms = [ser.coeff(x, i) * x ** i for i in range(4)]
    val = Rational(a, abs(b))
    return Q(B6, 'Expanding with rational n', 'standard' if a == 1 else 'hard', 'Find the binomial expansion of\n(%s)^(%s)\nin ascending powers of x, up to and including the term in x^3. Give each coefficient as a simplified fraction.' % (F(a + b * x), F(nn)) if nn.q != 1 else
             'Find the binomial expansion of\n1/(%s)%s\nin ascending powers of x, up to and including the term in x^3. Give each coefficient as a simplified fraction.' % (F(a + b * x), '' if nn == -1 else '^' + str(-nn)),
             scheme=([['M1', 'takes out %s: (%s)^(%s) = %s(%s)^(%s)' % (F(a ** nn), F(a + b * x), F(nn), F(a ** nn), F(1 + Rational(b, a) * x, asc=True), F(nn))]] if a != 1 else []) + [['M1', bin_line(nn, Rational(b, a) * x, 4)], ['A1', 'first two terms ' + F(terms[0]) + ' ' + tm(terms[1].coeff(x, 1), 'x')], ['A1', F(ser, asc=True) + ' (all four terms correct)']] + [['B1', 'valid for |x| < ' + F(val)]])

def br_approx(rng):
    nn = rng.choice([Rational(1, 2), Rational(-1, 2), Rational(1, 3)]); b = rng.choice([-2, -4, 2, 4, 3, -3])
    X = rng.choice([Rational(1, 100), Rational(1, 10), Rational(1, 20), Rational(1, 50)])
    if abs(b * X) >= 1: return None
    e = (1 + b * x) ** nn
    ser = series(e, x, 0, 3).removeO()
    val = (1 + b * X)
    return Q(B6, 'Approximations', 'exam', 'f(x) = (%s)^(%s)' % (F(1 + b * x), F(nn)), parts=[
        ('Find the first three terms of the binomial expansion of f(x) in ascending powers of x.', [['M1', bin_line(nn, b * x, 3)], ['A1', 'two of %s correct' % ', '.join(F(ser.coeff(x, i) * x ** i) for i in range(3))], ['A1', F(ser, asc=True)]]),
        ('State the range of values of x for which the expansion is valid.', [['B1', '|x| < ' + F(Rational(1, abs(b)))]]),
        ('Use x = %s in your expansion to find an approximation to (%s)^(%s), giving your answer to 5 decimal places.' % (F(X), F(val), F(nn)), [['M1', 'x = %s gives (1 %s)^(%s) = (%s)^(%s); %s' % (F(X), tm(b * X, ''), F(nn), F(val), F(nn), ' '.join([F(ser.coeff(x, 0))] + [tm(ser.coeff(x, i), '(%s)%s' % (F(X), '^2' if i == 2 else '')) for i in (1, 2)]))], ['A1', dp(ser.subs(x, X), 5) + ' cao']]),
        ('Find the percentage error of this approximation, to 2 significant figures.', [['M1', '|%s - %s| / %s x 100, where (%s)^(%s) = %s' % (dp(val ** nn, 8), dp(ser.subs(x, X), 5), dp(val ** nn, 8), F(val), F(nn), dp(val ** nn, 8))], ['A1', 'awrt ' + num(abs(val ** nn - ser.subs(x, X)) / val ** nn * 100, 2) + '%']])])

def br_pf(rng):
    a, b = rng.sample([1, 2, 3, -1, -2], 2); A_, B_ = R(rng, 1, 5), R(rng, 1, 5) * rng.choice([1, -1])
    if a == -b: return None  # 1 + ax and 1 - bx would be the same factor
    e = A_ / (1 + a * x) + B_ / (1 - b * x) ** 2
    num_, den = fraction(together(e)); num_ = expand(num_)
    ser = series(e, x, 0, 3).removeO()
    if not (Poly(num_, x).degree() < 3): return None
    L = lambda c: '(1 %s)' % (('+ ' if c > 0 else '- ') + ('' if abs(c) == 1 else str(abs(c))) + 'x')
    return Q(B6, 'With partial fractions', 'exam', 'f(x) = (%s)/(%s%s^2)' % (F(num_), L(a), L(-b)), parts=[
        ('Express f(x) in partial fractions of the form A/%s + B/%s + C/%s^2.' % (L(a), L(-b), L(-b)), [['B1', 'A%s + B%s + C%s = %s' % (L(-b) + '^2', L(a) + L(-b), L(a), F(num_))], ['M1', 'substitutes x = %s and x = %s, and compares x^2 coefficients' % (F(Rational(-1, a)), F(Rational(1, b)))], ['A1', F(apart(e, x))]]),
        ('Hence find the expansion of f(x) in ascending powers of x, up to and including the term in x^2.', [['M1', '%d%s^-1 = %s' % (A_, L(a), F(expand(series(A_ / (1 + a * x), x, 0, 3).removeO()), asc=True))], ['M1', '%d%s^-2 = %s' % (B_, L(-b), F(expand(series(B_ / (1 - b * x) ** 2, x, 0, 3).removeO()), asc=True))], ['A1', F(expand(ser), asc=True)]])])

def br_unknown(rng):
    nn = rng.choice([Rational(1, 2), Rational(-1, 2), -2, -1, Rational(-1, 3)]); kk = R(rng, -5, 5, (0,))
    c1 = nn * kk; c2 = nn * (nn - 1) / 2 * kk ** 2
    return Q(B6, 'Finding unknowns', 'exam', 'In the binomial expansion of (1 + kx)^(%s), the coefficient of x is %s.' % (F(nn), F(c1)), parts=[
        ('Find the value of k.', [['M1', 'coefficient of x is nk: (%s)k = %s' % (F(nn), F(c1))], ['A1', 'k = %d' % kk]]),
        ('Find the coefficient of x^2.', [['M1', '(%s)(%s)/2! x (%d)^2' % (F(nn), F(nn - 1), kk)], ['A1', F(c2)]]),
        ('State the values of x for which the expansion is valid.', [['B1', '|x| < 1/%d' % abs(kk) if abs(kk) > 1 else '|x| < 1']])])

def register(B):
    for f, c in [(sl_perp, 14), (sl_area, 12), (sl_basic, 12), (sl_model, 6),
                 (circ_cts, 8), (circ_tangent, 12), (circ_diam, 8), (circ_k, 8), (circ_line, 8), (circ_tri, 6),
                 (par_cart, 18), (par_points, 10), (par_area, 12),
                 (pm_ball, 16), (pm_track, 12), (pm_line, 14),
                 (bin_exp, 12), (bin_unknown, 8), (bin_unknown2, 8), (bin_approx, 6), (bin_product, 10), (bin_const, 6),
                 (seq_rec, 12), (seq_unknown, 12), (seq_period, 10), (seq_nth, 10),
                 (sig_ap, 10), (sig_gp, 8), (sig_inf, 8), (sig_write, 8), (sig_mix, 4), (sig_find_n, 6),
                 (ap_two, 16), (ap_proof, 1), (ap_ctx, 12), (ap_show, 12),
                 (gp_two, 12), (gp_inf, 10), (gp_n, 8), (gp_proof, 1), (gp_ctx, 12),
                 (sm_loan, 14), (sm_ap, 14), (sm_bounce, 14),
                 (br_exp, 16), (br_approx, 10), (br_pf, 10), (br_unknown, 8)]:
        got = B.run(f, c)
        if got < c: print('short', f.__name__, got, c)
