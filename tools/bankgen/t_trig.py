from core import *
import math
import re as _re
R = lambda rng, a, b, ex=(): rng.choice([v for v in range(a, b + 1) if v not in ex])
F = fmt
def sgn(v): return ('+ ' + F(v)) if v >= 0 else ('- ' + F(-v))
D = math.degrees

def angs(fn, val, lo, hi, period=360):
    """all angles in degrees in [lo, hi] with fn(angle) = val; fn in sin, cos, tan"""
    if fn != 'tan' and abs(val) > 1: return []
    if fn == 'sin': b = D(math.asin(val)); cands = [b, 180 - b]; P = 360
    elif fn == 'cos': b = D(math.acos(val)); cands = [b, -b]; P = 360
    else: b = D(math.atan(val)); cands = [b]; P = 180
    out = set()
    for c in cands:
        for kk in range(-6, 8):
            v = c + kk * P
            if lo - 1e-9 <= v <= hi + 1e-9: out.add(round(v, 6))
    return sorted(out)
def dl(vs, d=1): return ', '.join(('%g' % round(v, d)) if abs(v - round(v)) < 1e-6 else dp(v, d) for v in vs)

# ---------- 1.5.0 ----------
T0 = '1.5.0 Sine and cosine rules, radians'
def cos_rule(rng):
    a, b = R(rng, 4, 15), R(rng, 4, 15); C = R(rng, 25, 140)
    c = math.sqrt(a * a + b * b - 2 * a * b * math.cos(math.radians(C)))
    A_ = D(math.asin(a * math.sin(math.radians(C)) / c))
    if a > b and a > c: return None
    area = 0.5 * a * b * math.sin(math.radians(C))
    return Q(T0, 'Sine and cosine rules', 'standard', 'In triangle ABC, BC = %d cm, AC = %d cm and angle ACB = %d degrees.' % (a, b, C), parts=[
        ('Find the length of AB, to 3 significant figures.', [['M1', 'AB^2 = %d^2 + %d^2 - 2(%d)(%d)cos %d' % (a, b, a, b, C)], ['A1', num(c) + ' cm']]),
        ('Find the size of angle BAC, to 1 decimal place.', [['M1', 'sin A/%d = sin %d/AB' % (a, C)], ['A1', dp(A_, 1) + ' degrees']]),
        ('Find the area of the triangle, to 3 significant figures.', [['M1', '1/2 x %d x %d x sin %d' % (a, b, C)], ['A1', num(area) + ' cm^2']])])

def amb(rng):
    a = R(rng, 5, 12); b = R(rng, a + 1, a + 8); A_ = R(rng, 20, 50)
    s = b * math.sin(math.radians(A_)) / a
    if s >= 0.98: return None
    B1 = D(math.asin(s)); B2 = 180 - B1
    if A_ + B2 >= 180: return None
    return Q(T0, 'Sine and cosine rules', 'hard', 'In triangle PQR, PQ = %d cm, QR = %d cm and angle QPR = %d degrees.\nFind the two possible sizes of angle PRQ, to 1 decimal place.' % (b, a, A_),
             scheme=[['M1', 'sin R/%d = sin %d/%d' % (b, A_, a)], ['A1', dp(B1, 1) + ' degrees'], ['M1', '180 - ' + dp(B1, 1)], ['A1', dp(B2, 1) + ' degrees']], expl='Two triangles are possible because sin R = sin(180 - R).')

def sector(rng):
    r_ = R(rng, 3, 15); th = rng.choice([Rational(1, 1) * v / 10 for v in range(5, 25)])
    arc = r_ * th; area = Rational(1, 2) * r_ ** 2 * th
    seg = 0.5 * r_ * r_ * (float(th) - math.sin(float(th)))
    per = 2 * r_ + arc
    return Q(T0, 'Arcs and sectors', rng.choice(['easy', 'standard']), 'The sector OAB of a circle has centre O, radius %d cm and angle AOB = %s radians.' % (r_, dp(th, 1)), parts=[
        ('Find the perimeter of the sector.', [['M1', 'arc = r theta = ' + dp(arc, 2)], ['A1', dp(per, 2).rstrip('0').rstrip('.') + ' cm']]),
        ('Find the area of the sector.', [['M1', '1/2 r^2 theta'], ['A1', dp(area, 2).rstrip('0').rstrip('.') + ' cm^2']]),
        ('Find the area of the segment bounded by the chord AB and the arc AB, to 3 significant figures.', [['M1', 'sector - 1/2 r^2 sin theta'], ['A1', num(seg) + ' cm^2']])], style=rng.choice(['skill', 'exam']))

def sector_find(rng):
    r_ = R(rng, 4, 12); th = Rational(R(rng, 6, 20), 10)
    P = 2 * r_ + r_ * th; A_ = Rational(1, 2) * r_ ** 2 * th
    return Q(T0, 'Arcs and sectors', 'exam', 'A sector of a circle has radius r cm and angle theta radians. The perimeter of the sector is %s cm and its area is %s cm^2.' % (F(P), F(A_)), parts=[
        ('Show that %s = 0' % F(expand((P * r - 2 * r ** 2) / 2 - A_ ) * -1 if False else expand(r ** 2 - P * r / 2 + A_) * 2), [['M1', 'theta = (%s - 2r)/r' % F(P)], ['M1', 'substitutes into 1/2 r^2 theta = %s: (1/2) r(%s - 2r) = %s' % (F(A_), F(P), F(A_))], ['A1', 'rearranges to %s = 0, cso' % F(expand(r ** 2 - P * r / 2 + A_) * 2)]]),
        ('Find the possible values of r and theta.', [['M1', 'solves: r = %s' % ' or '.join(F(v) for v in solve(r ** 2 - P * r / 2 + A_, r))], ['A1', ' or '.join('r = %s, theta = %s' % (F(v), F((P - 2 * v) / v)) for v in solve(r ** 2 - P * r / 2 + A_, r) if v > 0 and (P - 2 * v) / v > 0 and (P - 2 * v) / v < 2 * pi)]])]) if all(v.is_rational for v in solve(r ** 2 - P * r / 2 + A_, r)) else None

# ---------- 1.5.1 Small angles ----------
T1 = '1.5.1 Small-angle approximations'
def small(rng):
    a, b, c = R(rng, 1, 5), R(rng, 1, 5), R(rng, 1, 4)
    kind = rng.choice([1, 2, 3])
    if kind == 1:
        e = (1 - cos(a * x)) / (x * sin(b * x)); lim = Rational(a * a, 2 * b); txt = '(1 - cos %sx)/(x sin %sx)' % (a if a > 1 else '', b if b > 1 else '')
        txt = txt.replace('cos x', 'cos x').replace('cos 1x', 'cos x')
    elif kind == 2:
        e = (sin(a * x) + tan(b * x)) / (c * x); lim = Rational(a + b, c); txt = '(sin %sx + tan %sx)/(%dx)' % (a if a > 1 else '', b if b > 1 else '', c)
    else:
        e = (a * x * tan(b * x)) / (1 - cos(c * x)); lim = Rational(2 * a * b, c * c); txt = '%dx tan %sx/(1 - cos %sx)' % (a, b if b > 1 else '', c if c > 1 else '')
    if limit(e, x, 0) != lim: return None
    return Q(T1, 'Small-angle approximations', rng.choice(['standard', 'hard']), 'Given that x is small and measured in radians, use small-angle approximations to show that\n%s\nis approximately equal to %s.' % (txt.replace(' x', ' x'), F(lim)),
             scheme=[['M1', 'uses sin x ~ x, tan x ~ x, cos x ~ 1 - x^2/2: %s' % {1: '(%s)/(x(%s))' % (F((a * x) ** 2 / 2), F(b * x)), 2: '(%s + %s)/(%s)' % (F(a * x), F(b * x), F(c * x)), 3: '(%s)/(%s)' % (F(a * b * x ** 2), F((c * x) ** 2 / 2))}[kind]], ['M1', 'simplifies: %s' % {1: '%s/%s' % (F(Rational(a * a, 2) * x ** 2), F(b * x ** 2)), 2: '%s/%s' % (F((a + b) * x), F(c * x)), 3: '%s/%s' % (F(a * b * x ** 2), F(Rational(c * c, 2) * x ** 2))}[kind]], ['A1', F(lim)]])

def small_poly(rng):
    a, b = R(rng, 2, 5), R(rng, 1, 4)
    e = 3 * cos(a * x) + b * sin(x) if True else 0
    approx = expand(3 * (1 - (a * x) ** 2 / 2) + b * x)
    X = rng.choice([0.05, 0.1, 0.02])
    deg_ = R(rng, 30, 60)
    return Q(T1, 'Small-angle approximations', 'exam', 'Given that theta is small and measured in radians,', parts=[
        ('show that 3 cos %dtheta + %ssin theta can be approximated by %s' % (a, '' if b == 1 else str(b) + ' ', F(approx.subs(x, theta))), [['M1', 'cos %dtheta ~ 1 - (%dtheta)^2/2 and sin theta ~ theta' % (a, a)], ['A1', '3(1 - %s) + %s = %s, cso' % (F((a * theta) ** 2 / 2), F(b * theta), F(approx.subs(x, theta)))]]),
        ('Use your approximation with theta = %g to estimate the value of the expression, and find the percentage error to 2 significant figures.' % X, [['B1', dp(approx.subs(x, X), 4)], ['M1', 'compares with the true value ' + dp(e.subs(x, X), 4)], ['A1', num(abs(float(e.subs(x, X) - approx.subs(x, X))) / float(e.subs(x, X)) * 100, 2) + '%']]),
        ('Explain why the approximation would not be suitable for theta = %d degrees.' % deg_, [['B1', '%d degrees = %s radians is not small, so the approximations are poor (and the angle must be in radians)' % (deg_, num(math.radians(deg_), 3))]])])

def small_ctx(rng):
    L = R(rng, 2, 9); d = R(rng, 1, 6)
    return Q(T1, 'Small-angle approximations', 'hard', 'A pendulum of length %d m swings through a small angle theta radians from the vertical. The horizontal displacement of the bob is %d sin theta m and its rise above the lowest point is %d(1 - cos theta) m.\nShow that, for small theta, the rise is approximately %s theta^2 m, and find the rise when the horizontal displacement is %s m.' % (L, L, L, F(Rational(L, 2)), F(Rational(d, 10))),
             scheme=[['M1', 'cos theta ~ 1 - theta^2/2'], ['A1', '%s theta^2' % F(Rational(L, 2))], ['M1', 'theta ~ %s/%d' % (F(Rational(d, 10)), L)], ['A1', F(Rational(L, 2) * Rational(d, 10 * L) ** 2) + ' m']])

# ---------- 1.5.2 Graphs and exact values ----------
T2 = '1.5.2 Trig graphs and exact values'
EX = {0: 0, 30: Rational(1, 2), 45: sqrt(2) / 2, 60: sqrt(3) / 2, 90: 1}
def exact(rng):
    a1, a2 = rng.choice([30, 45, 60, 120, 135, 150, 210, 225, 240, 300, 315, 330]), rng.choice([30, 45, 60, 120, 135, 150, 210, 240, 300, 330])
    f1, f2 = rng.choice(['sin', 'cos', 'tan']), rng.choice(['sin', 'cos'])
    v = nsimplify(radsimp({'sin': sin, 'cos': cos, 'tan': tan}[f1](a1 * pi / 180) * {'sin': sin, 'cos': cos}[f2](a2 * pi / 180)))
    return Q(T2, 'Exact values', 'easy', NC + 'Find the exact value of %s %d degrees x %s %d degrees.' % (f1, a1, f2, a2), scheme=[['M1', 'exact values with correct signs: %s %d = %s, %s %d = %s' % (f1, a1, F(nsimplify({'sin': sin, 'cos': cos, 'tan': tan}[f1](a1 * pi / 180))), f2, a2, F(nsimplify({'sin': sin, 'cos': cos}[f2](a2 * pi / 180))))], ['A1', F(v)]], style='skill')

def graph_tr(rng):
    a = rng.choice([30, 45, 60, 90, -30, -45, -60]); fn = rng.choice(['sin', 'cos'])
    zeros = [v for v in range(-360, 721) if abs(math.__dict__[fn](math.radians(v + a))) < 1e-9 and 0 <= v <= 360]
    yint = {'sin': sin, 'cos': cos}[fn](a * pi / 180)
    return Q(T2, 'Trig graphs', 'standard', 'Sketch the graph of y = %s(x %s), 0 <= x <= 360 degrees, giving the coordinates of all points where the graph meets the coordinate axes.' % (fn, ('+ %d' % a) if a > 0 else ('- %d' % -a)),
             scheme=[['B1', '%s shape translated %d degrees %s' % (fn, abs(a), 'left' if a > 0 else 'right')], ['B1', 'x-intercepts ' + ', '.join('(%d, 0)' % z for z in zeros)], ['B1', 'y-intercept (0, %s)' % F(nsimplify(yint))]], style='skill')

def graph_period(rng):
    a, b, c = R(rng, 2, 5), R(rng, 2, 4), R(rng, -3, 3)
    fn = rng.choice(['sin', 'cos', 'tan'])
    per = Rational(360 if fn != 'tan' else 180, b)
    return Q(T2, 'Trig graphs', 'easy', 'For the graph of y = %d %s %dx %s, write down the period%s.' % (a, fn, b, sgn(c), '' if fn == 'tan' else ', the maximum value and the minimum value'),
             scheme=[['B1', 'period ' + F(per) + ' degrees']] + ([] if fn == 'tan' else [['B1', 'max %d, min %d' % (a + c, -a + c)]]), style='skill')

def graph_k(rng):
    a = R(rng, 2, 5); c = R(rng, -2, 2)
    return Q(T2, 'Trig graphs', 'hard', 'The curve y = %d sin x %s is drawn for 0 <= x <= 360 degrees.\nFind the set of values of k for which the equation %d sin x %s = k has exactly two solutions in this interval.' % (a, sgn(c), a, sgn(c)),
             scheme=[['M1', 'max %d and min %d' % (a + c, -a + c)], ['A1', '%d < k < %d, k != %d' % (-a + c, a + c, c) if False else '%d < k < %d' % (-a + c, a + c)]], expl='At k = %d there are three solutions (0, 180, 360).' % c) if c != 0 else None

# ---------- 1.5.3 Reciprocal and inverse ----------
T3 = '1.5.3 Reciprocal and inverse trig'
def recip_solve(rng):
    fn = rng.choice(['sec', 'cosec', 'cot']); kk = rng.choice([2, -2, 3, Rational(3, 2), Rational(5, 2), 4, -3, Rational(5, 3)])
    base = {'sec': 'cos', 'cosec': 'sin', 'cot': 'tan'}[fn]
    v = Rational(1) / kk
    sol = angs(base, float(v), 0, 360)
    if not sol: return None
    return Q(T3, 'Reciprocal functions', 'standard', 'Solve, for 0 <= theta < 360 degrees,\n%s theta = %s\ngiving your answers to 1 decimal place.' % (fn, F(kk)),
             scheme=[['M1', '%s theta = %s' % (base, F(v))], ['A1', 'one of %s' % dl(sol)], ['A1', 'theta = ' + dl(sol)]], style='skill')

def recip_quad(rng):
    p, q = rng.sample([1, 2, 3, -1, -2, Rational(1, 2), -3], 2)
    kind = rng.choice(['tan', 'cot'])
    # sec^2 - 1 = tan^2 : equation a tan^2 + b sec... use: tan^2 x = sec^2 x - 1 ; quadratic in tan: (tan - p)(tan - q)=0 rewrite: sec^2 x - (p+q) tan x + pq - 1 = 0
    sols = sorted(set(angs('tan', float(p), 0, 360) + angs('tan', float(q), 0, 360)))
    return Q(T3, 'Reciprocal identities', 'hard', 'Solve, for 0 <= x < 360 degrees,\nsec^2 x %s %s = 0\ngiving your answers to 1 decimal place where appropriate.' % (tm(-(p + q), 'tan x'), tm(p * q - 1, '')),
             scheme=[['M1', 'uses sec^2 x = 1 + tan^2 x'], ['A1', poly_in([1, -(p + q), p * q], 'tan x') + ' = 0'], ['M1', 'solves: tan x = %s or %s' % (F(p), F(q))], ['A1', 'x = ' + dl(sols)]]) if p + q != 0 else None

def inverse(rng):
    kind = rng.choice(['cos(arcsin)', 'tan(arccos)', 'sec(arctan)'])
    a, b = rng.choice([(3, 5), (5, 13), (8, 17), (7, 25), (1, 3), (2, 3), (1, 4)])
    v = Rational(a, b)
    if kind == 'cos(arcsin)': ans = sqrt(1 - v ** 2); txt = 'cos(arcsin(%s))' % F(v)
    elif kind == 'tan(arccos)': ans = sqrt(1 - v ** 2) / v; txt = 'tan(arccos(%s))' % F(v)
    else: ans = sqrt(1 + v ** 2); txt = 'sec(arctan(%s))' % F(v)
    return Q(T3, 'Inverse functions', 'hard', NC + 'Find the exact value of %s.' % txt, scheme=[['M1', {'cos(arcsin)': 'sin theta = %s, so cos theta = sqrt(1 - (%s)^2) (triangle or identity)', 'tan(arccos)': 'cos theta = %s, so sin theta = sqrt(1 - (%s)^2) and tan theta = sin theta/cos theta', 'sec(arctan)': 'tan theta = %s, so sec theta = sqrt(1 + (%s)^2)'}[kind] % (F(v), F(v))], ['A1', F(nsimplify(radsimp(ans)))]])

def inverse_dom(rng):
    fn = rng.choice(['arcsin', 'arccos', 'arctan'])
    dom = {'arcsin': '-1 <= x <= 1', 'arccos': '-1 <= x <= 1', 'arctan': 'x in R'}[fn]
    rngs = {'arcsin': '-pi/2 <= y <= pi/2', 'arccos': '0 <= y <= pi', 'arctan': '-pi/2 < y < pi/2'}[fn]
    a = R(rng, 2, 4)
    return Q(T3, 'Inverse functions', 'standard', 'f(x) = %s(x/%d)' % (fn, a), parts=[
        ('State the domain and range of y = %s x.' % fn, [['B1', 'domain ' + dom], ['B1', 'range ' + rngs]]),
        ('State the domain of f.', [['B1', '-%d <= x <= %d' % (a, a) if fn != 'arctan' else 'x in R']]),
        ('Solve f(x) = pi/6.', [['M1', 'x/%d = %s(pi/6)' % (a, fn[3:])], ['A1', 'x = ' + F(a * {'arcsin': sin, 'arccos': cos, 'arctan': tan}[fn](pi / 6))]])])

# ---------- 1.5.4 Identities ----------
T4 = '1.5.4 Identities'
def id_quad(rng):
    p = rng.choice([Rational(1, 2), Rational(-1, 2), Rational(1, 3), Rational(2, 3), Rational(-1, 3), Rational(1, 4), Rational(3, 4), Rational(-1, 4)]); q = rng.choice([2, 3, -2, -3, Rational(3, 2)])
    a = R(rng, 1, 3)
    # equation in sin^2 and cos: a(1 - cos^2) + ... -> want cos roots p,q ; a cos^2 - a(p+q)cos + a pq = 0 ; write a sin^2 x = a - a cos^2
    c = symbols('c')
    A2 = a * p.q * (q.q if hasattr(q, 'q') else 1)
    poly_ = expand(A2 * (c - p) * (c - q))
    co = Poly(poly_, c).all_coeffs()  # A c^2 + B c + C
    # rewrite: A c^2 = A - A sin^2 -> -A sin^2 + B c + (C + A) = 0  ->  A sin^2 x - B cos x - (C + A) = 0
    A_, B_, C_ = co
    sols = angs('cos', float(p), 0, 360)
    txt = ' '.join(v for v in [tm(A_, 'sin^2 x', True), tm(-B_, 'cos x'), tm(-(C_ + A_), '')] if v) + ' = 0'
    return Q(T4, 'Using identities to solve', 'hard', 'Solve, for 0 <= x < 360 degrees,\n%s\ngiving your answers to 1 decimal place.' % txt,
             scheme=[['M1', 'uses sin^2 x = 1 - cos^2 x'], ['A1', poly_in(co, 'cos x') + ' = 0'], ['M1', 'cos x = %s (cos x = %s has no solutions)' % (F(p), F(q))], ['A1', 'x = ' + dl(sols)]])

def id_tan(rng):
    a, b = R(rng, 1, 5), R(rng, 1, 5) * rng.choice([1, -1]); m = R(rng, 1, 3); sh = rng.choice([0, 0, 20, 30, 15])
    v = Rational(b, a)
    sol = [(s_ - sh) / m for s_ in angs('tan', float(v), sh, 360 * m + sh)]
    sol = [s_ for s_ in sol if 0 <= s_ < 360]
    arg = ('%dx' % m if m > 1 else 'x') if sh == 0 else '(%sx + %d)' % ('' if m == 1 else m, sh)
    return Q(T4, 'Using identities to solve', 'standard', 'Solve, for 0 <= x < 360 degrees,\n%d sin %s = %d cos %s\ngiving your answers to 1 decimal place.' % (a, arg, b, arg),
             scheme=[['M1', 'tan %s = %s' % (arg, F(v))], ['M1', 'principal value %s = %s, then adds 180 degrees for more values of %s in range' % (arg, dp(D(math.atan(float(v))), 1), arg)], ['A1', 'two of %s' % dl(sol)], ['A1', 'x = ' + dl(sol) + ' and no extras']])

def id_show(rng):
    opts = [('(1 - cos^2 x)/(sin x cos x) = tan x', 'uses 1 - cos^2 x = sin^2 x', 'cancels sin x, sin x/cos x = tan x'),
            ('(sin^4 x - cos^4 x) = 1 - 2cos^2 x', 'difference of two squares: (sin^2 x - cos^2 x)(sin^2 x + cos^2 x)', 'uses sin^2 x + cos^2 x = 1 and sin^2 x = 1 - cos^2 x'),
            ('tan x + 1/tan x = 1/(sin x cos x)', 'writes as sin x/cos x + cos x/sin x', 'combines: (sin^2 x + cos^2 x)/(sin x cos x)'),
            ('(1 + sin x)(1 - sin x) = cos^2 x', 'expands to 1 - sin^2 x', 'uses sin^2 x + cos^2 x = 1: 1 - sin^2 x = cos^2 x'),
            ('cos x/(1 - sin x) - cos x/(1 + sin x) = 2 tan x', 'common denominator: (cos x(1 + sin x) - cos x(1 - sin x))/(1 - sin^2 x)', 'numerator 2 sin x cos x, denominator cos^2 x'),
            ('(sin x + cos x)^2 = 1 + 2 sin x cos x', 'expands: sin^2 x + 2 sin x cos x + cos^2 x', 'uses sin^2 x + cos^2 x = 1')]
    s, m1, m2 = rng.choice(opts)
    kk = R(rng, 2, 5)
    return Q(T4, 'Proving identities', 'standard', 'Show that\n' + s, scheme=[['M1', m1], ['M1', m2], ['A1', 'reaches %s, cso (complete proof)' % s.split(' = ')[1]]], style='skill')

# ---------- 1.5.5 Addition, double angle, harmonic ----------
T5 = '1.5.5 Addition, double angle, harmonic form'
def harm(rng):
    a, b = R(rng, 1, 8), R(rng, 1, 8); kind = rng.choice(['cos-', 'sin+', 'sin-', 'cos+'])
    Rv = sqrt(a * a + b * b)
    alpha = D(math.atan2(b, a)) if kind in ('cos-', 'sin+') else D(math.atan2(b, a))
    if kind == 'cos-': expr = '%d cos x + %d sin x' % (a, b); form = 'R cos(x - alpha)'; al = D(math.atan(b / a))
    elif kind == 'cos+': expr = '%d cos x - %d sin x' % (a, b); form = 'R cos(x + alpha)'; al = D(math.atan(b / a))
    elif kind == 'sin+': expr = '%d sin x + %d cos x' % (a, b); form = 'R sin(x + alpha)'; al = D(math.atan(b / a))
    else: expr = '%d sin x - %d cos x' % (a, b); form = 'R sin(x - alpha)'; al = D(math.atan(b / a))
    expr = expr.replace(' 1 cos', ' cos').replace(' 1 sin', ' sin')
    expr = _re.sub(r'^1 ', '', expr)
    sign_ = -1 if kind in ('cos-', 'sin-') else 1
    # max of expression = R; occurs at x where inner = 0 (cos) or 90 (sin)
    if kind == 'cos-': xmax = al
    elif kind == 'cos+': xmax = 360 - al
    elif kind == 'sin+': xmax = 90 - al
    else: xmax = 90 + al
    xmax %= 360
    cst = R(rng, 1, 10)
    return Q(T5, 'Harmonic form', rng.choice(['hard', 'exam']), 'f(x) = ' + expr + ', where x is in degrees.', parts=[
        ('Express %s in the form %s, where R > 0 and 0 < alpha < 90 degrees. Give the exact value of R and the value of alpha to 2 decimal places.' % (expr, form), [['B1', 'R = ' + F(Rv)], ['M1', 'tan alpha = %s' % F(Rational(b, a) if kind[:3] == 'cos' else Rational(b, a))], ['A1', 'alpha = ' + dp(al, 2) + ' degrees']]),
        ('Hence find the maximum value of %d + %s and the smallest positive value of x at which it occurs.' % (cst, expr), [['B1', 'max ' + F(cst + Rv)], ['M1', '%s = %s' % ({'cos-': 'x - %s' % dp(al, 2), 'cos+': 'x + %s' % dp(al, 2), 'sin+': 'x + %s' % dp(al, 2), 'sin-': 'x - %s' % dp(al, 2)}[kind], '360' if kind == 'cos+' else '0' if kind == 'cos-' else '90')], ['A1', 'x = ' + dp(xmax, 2) + ' degrees']]),
        ('Find the minimum value of %s/(%d + %s).' % (F(cst * 2), cst + int(Rv) + 1, expr) if False else 'State the minimum value of (%s)^2.' % expr, [['B1', '0']])]) if True else None

def dbl_exact(rng):
    a, b = rng.choice([(3, 5), (5, 13), (8, 17), (7, 25), (1, 3), (2, 3), (1, 4), (12, 13)])
    quad = rng.choice(['acute', 'obtuse'])
    s = Rational(a, b); c = sqrt(1 - s ** 2) * (1 if quad == 'acute' else -1)
    which = rng.choice(['sin 2A', 'cos 2A', 'tan 2A'])
    v = {'sin 2A': 2 * s * c, 'cos 2A': 1 - 2 * s ** 2, 'tan 2A': 2 * s * c / (1 - 2 * s ** 2)}[which]
    if which == 'tan 2A' and 1 - 2 * s ** 2 == 0: return None
    return Q(T5, 'Double angle formulae', 'standard', NC + 'Given that sin A = %s and that A is %s, find the exact value of %s.' % (F(s), quad, which),
             scheme=[['B1', 'cos A = ' + F(nsimplify(c))], ['M1', {'sin 2A': 'sin 2A = 2 sin A cos A = 2(%s)(%s)', 'cos 2A': 'cos 2A = 1 - 2 sin^2 A = 1 - 2(%s)^2%s', 'tan 2A': 'tan 2A = sin 2A/cos 2A, with sin A = %s, cos A = %s'}[which] % ((F(s), F(nsimplify(c))) if which != 'cos 2A' else (F(s), ''))], ['A1', F(nsimplify(radsimp(v)))]])

def add_exact(rng):
    a, b = rng.choice([(45, 30), (60, 45), (45, 60), (30, 45), (135, 30), (120, 45)])
    op = rng.choice(['+', '-']); fn = rng.choice(['sin', 'cos', 'tan'])
    tot = a + b if op == '+' else a - b
    if tot in (0, 90, 180) or (fn == 'tan' and tot % 180 == 90): return None
    v = {'sin': sin, 'cos': cos, 'tan': tan}[fn](tot * pi / 180)
    v = nsimplify(radsimp(expand(v.rewrite(sqrt))))
    v2 = expand({'sin': sin(a * pi / 180) * cos(b * pi / 180) + (1 if op == '+' else -1) * cos(a * pi / 180) * sin(b * pi / 180), 'cos': cos(a * pi / 180) * cos(b * pi / 180) - (1 if op == '+' else -1) * sin(a * pi / 180) * sin(b * pi / 180), 'tan': radsimp((tan(a * pi / 180) + (1 if op == '+' else -1) * tan(b * pi / 180)) / (1 - (1 if op == '+' else -1) * tan(a * pi / 180) * tan(b * pi / 180)))}[fn])
    assert abs(N(v2 - v)) < 1e-9
    return Q(T5, 'Addition formulae', 'standard', NC + 'Using %s(%d %s %d) degrees, find the exact value of %s %d degrees, giving your answer in the form a(sqrt(b) + c) or as a simplified surd.' % (fn, a, op, b, fn, tot),
             scheme=[['M1', {'sin': 'sin(A %s B) = sin A cos B %s cos A sin B', 'cos': 'cos(A %s B) = cos A cos B %s sin A sin B', 'tan': 'tan(A %s B) = (tan A %s tan B)/(1 %s tan A tan B)'}[fn] % ((op, op) if fn == 'sin' else (op, '-' if op == '+' else '+') if fn == 'cos' else (op, op, '-' if op == '+' else '+'))], ['M1', 'substitutes exact values for %d and %d degrees: %s' % (a, b, ', '.join('%s %d = %s' % (g_, ang_, F(nsimplify({'sin': sin, 'cos': cos, 'tan': tan}[g_](ang_ * pi / 180)))) for ang_ in (a, b) for g_ in (('tan',) if fn == 'tan' else ('sin', 'cos'))))], ['A1', F(v2) + ' oe']], style='skill')

def add_solve(rng):
    a = rng.choice([30, 45, 60]); kk = R(rng, 2, 4)
    # sin(x + a) = k sin x -> sin x cos a + cos x sin a = k sin x -> tan x = sin a/(k - cos a)
    tv = sin(a * pi / 180) / (kk - cos(a * pi / 180))
    tv = nsimplify(radsimp(tv))
    sol = angs('tan', float(tv), 0, 360)
    return Q(T5, 'Addition formulae', 'exam', 'Solve, for 0 <= x < 360 degrees,\nsin(x + %d) = %d sin x\ngiving your answers to 1 decimal place.' % (a, kk),
             scheme=[['M1', 'expands: sin x cos %d + cos x sin %d' % (a, a)], ['M1', 'collects and divides by cos x: tan x(%d - cos %d) = sin %d' % (kk, a, a)], ['A1', 'tan x = ' + F(tv)], ['A1', 'x = ' + dl(sol)]])

def dbl_solve(rng):
    a = R(rng, 1, 4); kind = rng.choice(['sin', 'cos'])
    if kind == 'sin':
        # sin 2x = k sin x  -> sin x (2 cos x - k) = 0, k < 2
        kk = rng.choice([1, -1, Rational(1, 2), Rational(3, 2), sqrt(2), sqrt(3)])
        sols = sorted(set(angs('sin', 0, 0, 360 - 1e-6) + angs('cos', float(kk / 2), 0, 360 - 1e-6)))
        return Q(T5, 'Double angle formulae', 'hard', 'Solve, for 0 <= x < 360 degrees,\nsin 2x = %s sin x' % F(kk), scheme=[['M1', '2 sin x cos x = %s sin x' % F(kk)], ['M1', 'factorises: sin x(2 cos x - %s) = 0' % F(kk)], ['A1', 'sin x = 0 gives x = 0, 180'], ['A1', 'x = ' + dl(sols)]])
    cc = rng.choice([1, 2, 3])
    # cos 2x + c cos x + d = 0  -> 2cos^2 + c cos + (d - 1) = 0 ; choose roots
    r1 = rng.choice([Rational(1, 2), Rational(-1, 2), Rational(1, 4), Rational(-1, 4), Rational(3, 4), Rational(1, 3)]); r2 = rng.choice([2, -2, -3, 3, Rational(3, 2)])
    cpoly = expand(2 * (x - r1) * (x - r2)) * (r1.q if 2 * r1.q % 2 else 1)
    co = Poly(expand(2 * (x - r1) * (x - r2)), x).all_coeffs()
    if not all(Rational(v).is_integer for v in co): 
        mult = ilcm(*[Rational(v).q for v in co]); co = [v * mult for v in co]
    else: mult = 1
    A_, B_, C_ = co
    # A cos^2 = (A/2)(1 + cos 2x)
    if A_ % 2: return None
    sols = angs('cos', float(r1), 0, 360 - 1e-6)
    return Q(T5, 'Double angle formulae', 'exam', 'Solve, for 0 <= x < 360 degrees,\n%s = 0\ngiving your answers to 1 decimal place.' % ' '.join(v for v in [tm(A_ // 2, 'cos 2x', True), tm(B_, 'cos x'), tm(C_ + A_ // 2, '')] if v),
             scheme=[['M1', 'uses cos 2x = 2cos^2 x - 1'], ['A1', poly_in([A_, B_, C_], 'cos x') + ' = 0'], ['M1', 'solves: cos x = %s (cos x = %s rejected)' % (F(r1), F(r2))], ['A1', 'x = ' + dl(sols)]])

# ---------- 1.5.6 Solving trig equations ----------
T6 = '1.5.6 Solving trig equations'
def solve_shift(rng):
    fn = rng.choice(['sin', 'cos', 'tan']); m = R(rng, 1, 3); sh = rng.choice([0, 10, 20, 30, 40, 45, 60, -20, -30]); v = rng.choice([0.3, 0.4, 0.6, -0.2, -0.5, 0.5, 0.8, 2, -1.5] if fn == 'tan' else [0.3, 0.4, 0.6, -0.2, -0.5, 0.5, 0.8, -0.7, 0.25])
    raw = angs(fn, v, sh, 360 * m + sh - 1e-9)
    sol = [(s_ - sh) / m for s_ in raw if 0 <= (s_ - sh) / m < 360]
    arg = ('%dx' % m if m > 1 else 'x') if sh == 0 else '(%sx %s %d)' % ('' if m == 1 else m, '+' if sh > 0 else '-', abs(sh))
    if not sol: return None
    return Q(T6, 'Solving in degrees', 'standard' if m == 1 else 'hard', 'Solve, for 0 <= x < 360 degrees,\n%s %s = %g\ngiving your answers to 1 decimal place.' % (fn, arg, v),
             scheme=[['M1', 'principal value %s' % dp(D({'sin': math.asin, 'cos': math.acos, 'tan': math.atan}[fn](v)), 1)], ['M1', 'uses the range %d <= %s < %d' % (sh, arg.strip('()'), 360 * m + sh)], ['A1', 'at least half of x = ' + dl(sol)], ['A1', 'x = ' + dl(sol) + ' only']], style=rng.choice(['skill', 'exam']))

def solve_rad(rng):
    fn = rng.choice(['sin', 'cos']); v = rng.choice([Rational(1, 2), -Rational(1, 2), sqrt(3) / 2, -sqrt(3) / 2, sqrt(2) / 2, -sqrt(2) / 2]); m = R(rng, 1, 2)
    sols = solveset(Eq({'sin': sin, 'cos': cos}[fn](m * theta), v), theta, Interval.Ropen(0, 2 * pi))
    sols = sorted(sols, key=float)
    return Q(T6, 'Solving in radians', 'standard', NC + 'Solve, for 0 <= theta < 2pi,\n%s %stheta = %s\ngiving your answers in terms of pi.' % (fn, '' if m == 1 else m, F(v)),
             scheme=[['M1', 'principal value: %stheta = %s' % ('' if m == 1 else m, F({'sin': asin, 'cos': acos}[fn](v)))], ['M1', 'second value from the symmetry of %s (%s), then all values of %stheta in 0 to %s' % (fn, 'pi - first' if fn == 'sin' else '2pi - first', '' if m == 1 else m, '2pi' if m == 1 else '%dpi' % (2 * m))], ['A1', 'theta = ' + ', '.join(F(s_) for s_ in sols)]])

def solve_quad(rng):
    fn = rng.choice(['sin', 'cos', 'tan']); r1 = rng.choice([Rational(1, 2), Rational(-1, 2), Rational(1, 3), Rational(2, 3), Rational(-1, 4), Rational(3, 5)]); r2 = rng.choice([2, -2, 3, Rational(-3, 2)] if fn != 'tan' else [2, -1, 3, Rational(1, 4)])
    co = Poly(expand((x - r1) * (x - r2)), x).all_coeffs(); mult = ilcm(*[Rational(v).q for v in co]); co = [v * mult for v in co]
    if r1 == r2: return None
    sols = sorted(set(angs(fn, float(r1), 0, 360 - 1e-6) + (angs(fn, float(r2), 0, 360 - 1e-6))))
    return Q(T6, 'Quadratic trig equations', 'hard', 'Solve, for 0 <= x < 360 degrees,\n%s = 0\ngiving your answers to 1 decimal place.' % poly_in(co, fn + ' x'),
             scheme=[['M1', 'factorises: %s = 0' % F(factor(sum(c_ * symbols('s') ** (2 - i_) for i_, c_ in enumerate(co)))).replace('s', fn + ' x')], ['A1', '%s x = %s or %s' % (fn, F(r1), F(r2))], ['M1', 'rejects any value outside [-1, 1] and finds angles in range' if fn != 'tan' else 'finds angles in range for both values'], ['A1', 'x = ' + dl(sols)]])

def solve_hence(rng):
    a, b = R(rng, 1, 3), R(rng, 2, 5)
    kk = rng.choice([1, 2, 3])
    # hence questions: given identity 2 tan x / (1 + tan^2 x) = sin 2x, solve
    v = rng.choice([0.4, 0.6, 0.3, -0.5, 0.8])
    raw = angs('sin', v, 0, 720 - 1e-6); sol = [s_ / 2 for s_ in raw]
    return Q(T6, 'Quadratic trig equations', 'exam', 'This question uses the identity sin 2x = 2 sin x cos x.', parts=[
        ('Show that 2 tan x/(1 + tan^2 x) = sin 2x', [['M1', '1 + tan^2 x = sec^2 x'], ['M1', '2 (sin x/cos x) cos^2 x'], ['A1', '= 2 sin x cos x = sin 2x']]),
        ('Hence solve, for 0 <= x < 360 degrees, %d tan x/(1 + tan^2 x) = %g, giving your answers to 1 decimal place.' % (2 * kk, v * kk), [['M1', 'sin 2x = %g' % v], ['M1', 'solves in 0 <= 2x < 720'], ['A1', 'x = ' + dl(sol)]])])

# ---------- 1.5.7 Trig proofs ----------
T7 = '1.5.7 Trig proofs'
PROOFS = [  # each step names the identity used and the line it gives; the last step is the A1 line
    ('cos^4 x - sin^4 x = cos 2x', ['factorises: (cos^2 x - sin^2 x)(cos^2 x + sin^2 x)', 'uses cos^2 x + sin^2 x = 1: cos^2 x - sin^2 x', 'cos^2 x - sin^2 x = cos 2x'], 'standard'),
    ('(1 - cos 2x)/sin 2x = tan x', ['1 - cos 2x = 2 sin^2 x', 'sin 2x = 2 sin x cos x, so (2 sin^2 x)/(2 sin x cos x)', 'cancels to sin x/cos x = tan x'], 'standard'),
    ('sin 3x = 3 sin x - 4 sin^3 x', ['sin(2x + x) = sin 2x cos x + cos 2x sin x', 'double angles: 2 sin x cos^2 x + (1 - 2 sin^2 x) sin x', 'uses cos^2 x = 1 - sin^2 x: 2 sin x(1 - sin^2 x) + sin x - 2 sin^3 x', '= 3 sin x - 4 sin^3 x'], 'exam'),
    ('cos 3x = 4 cos^3 x - 3 cos x', ['cos(2x + x) = cos 2x cos x - sin 2x sin x', 'double angles: (2cos^2 x - 1) cos x - 2 sin^2 x cos x', 'uses sin^2 x = 1 - cos^2 x: 2cos^3 x - cos x - 2cos x(1 - cos^2 x)', '= 4 cos^3 x - 3 cos x'], 'exam'),
    ('(sin x + cos x)^2 = 1 + sin 2x', ['expands: sin^2 x + 2 sin x cos x + cos^2 x', 'uses sin^2 x + cos^2 x = 1: 1 + 2 sin x cos x', '2 sin x cos x = sin 2x, so 1 + sin 2x'], 'easy'),
    ('cosec 2x + cot 2x = cot x', ['writes as 1/sin 2x + cos 2x/sin 2x = (1 + cos 2x)/sin 2x', '1 + cos 2x = 2cos^2 x and sin 2x = 2 sin x cos x: (2cos^2 x)/(2 sin x cos x)', 'cancels to cos x/sin x = cot x'], 'hard'),
    ('tan x + cot x = 2 cosec 2x', ['sin x/cos x + cos x/sin x = (sin^2 x + cos^2 x)/(sin x cos x)', 'uses sin^2 x + cos^2 x = 1: 1/(sin x cos x)', 'sin x cos x = (1/2) sin 2x, so 2/sin 2x = 2 cosec 2x'], 'hard'),
    ('sec^2 x - cosec^2 x = (tan x - cot x)(tan x + cot x)', ['right side is a difference of two squares: tan^2 x - cot^2 x', 'uses tan^2 x = sec^2 x - 1', 'uses cot^2 x = cosec^2 x - 1: (sec^2 x - 1) - (cosec^2 x - 1) = sec^2 x - cosec^2 x'], 'standard'),
    ('(cos x + sin x)/(cos x - sin x) = sec 2x + tan 2x', ['multiplies top and bottom by (cos x + sin x): (cos x + sin x)^2/(cos^2 x - sin^2 x)', 'numerator 1 + 2 sin x cos x = 1 + sin 2x, denominator cos 2x', 'splits: 1/cos 2x + sin 2x/cos 2x = sec 2x + tan 2x'], 'exam'),
    ('cot x - tan x = 2 cot 2x', ['writes as cos x/sin x - sin x/cos x = (cos^2 x - sin^2 x)/(sin x cos x)', 'uses cos^2 x - sin^2 x = cos 2x and sin x cos x = (1/2) sin 2x', '= 2 cos 2x/sin 2x = 2 cot 2x'], 'hard'),
    ('sin(x + y) sin(x - y) = sin^2 x - sin^2 y', ['expands both: (sin x cos y + cos x sin y)(sin x cos y - cos x sin y)', 'difference of two squares: sin^2 x cos^2 y - cos^2 x sin^2 y', 'replaces cos^2 using 1 - sin^2: sin^2 x(1 - sin^2 y) - (1 - sin^2 x)sin^2 y = sin^2 x - sin^2 y'], 'exam'),
    ('(1 + cos 2x)/(1 - cos 2x) = cot^2 x', ['1 + cos 2x = 2cos^2 x', '1 - cos 2x = 2 sin^2 x', '(2cos^2 x)/(2 sin^2 x) = cot^2 x'], 'standard'),
    ('sec x - cos x = sin x tan x', ['1/cos x - cos x = (1 - cos^2 x)/cos x', 'uses 1 - cos^2 x = sin^2 x: sin^2 x/cos x', '= sin x(sin x/cos x) = sin x tan x'], 'easy'),
    ('(1 + tan^2 x)/(1 - tan^2 x) = sec 2x', ['multiplies top and bottom by cos^2 x: (cos^2 x + sin^2 x)/(cos^2 x - sin^2 x)', 'numerator cos^2 x + sin^2 x = 1', 'denominator cos^2 x - sin^2 x = cos 2x, so 1/cos 2x = sec 2x'], 'hard'),
    ('2 sin(x + 30 degrees) = sqrt(3) sin x + cos x', ['expands: 2(sin x cos 30 + cos x sin 30)', 'uses cos 30 = sqrt(3)/2, sin 30 = 1/2', '2((sqrt(3)/2) sin x + (1/2) cos x) = sqrt(3) sin x + cos x'], 'easy'),
    ('cos(x + 60 degrees) + cos(x - 60 degrees) = cos x', ['expands both: (cos x cos 60 - sin x sin 60) + (cos x cos 60 + sin x sin 60)', 'sin terms cancel: 2 cos x cos 60', '2 x cos x x 1/2 = cos x'], 'standard'),
    ('sin 2x/(1 + cos 2x) = tan x', ['sin 2x = 2 sin x cos x', '1 + cos 2x = 2cos^2 x', '(2 sin x cos x)/(2cos^2 x) = sin x/cos x = tan x'], 'standard'),
    ('cosec x - sin x = cos x cot x', ['1/sin x - sin x = (1 - sin^2 x)/sin x', 'uses 1 - sin^2 x = cos^2 x: cos^2 x/sin x', '= cos x(cos x/sin x) = cos x cot x'], 'easy'),
    ('tan(x + 45 degrees) = (1 + tan x)/(1 - tan x)', ['tan addition formula: (tan x + tan 45)/(1 - tan x tan 45)', 'tan 45 = 1', '= (tan x + 1)/(1 - tan x)'], 'easy'),
    ('sin^2 x cos^2 x = (1 - cos 4x)/8', ['sin x cos x = (1/2) sin 2x, so sin^2 x cos^2 x = (1/4) sin^2 2x', 'sin^2 2x = (1 - cos 4x)/2', '(1/4)(1 - cos 4x)/2 = (1 - cos 4x)/8'], 'exam'),
    ('cos^2 x - sin^2 x sec^2 x ... no', [], 'x'),
    ('(sec x - 1)(sec x + 1) = tan^2 x', ['expands to sec^2 x - 1', 'uses 1 + tan^2 x = sec^2 x', 'sec^2 x - 1 = tan^2 x'], 'easy'),
    ('2 cosec 2x = sec x cosec x', ['cosec 2x = 1/sin 2x = 1/(2 sin x cos x)', '2 cosec 2x = 2/(2 sin x cos x) = 1/(sin x cos x)', '= (1/cos x)(1/sin x) = sec x cosec x'], 'standard'),
    ('sin(A + B) + sin(A - B) = 2 sin A cos B', ['expands both: (sin A cos B + cos A sin B) + (sin A cos B - cos A sin B)', 'cos A sin B terms cancel', '= 2 sin A cos B'], 'standard'),
]
PROOFS = [p for p in PROOFS if p[1]]
def tproof(rng):
    s, steps, d = rng.choice(PROOFS)
    sch = [['M1', st] for st in steps[:-1]] + [['A1', steps[-1] + ', cso (complete proof, no errors)']]
    kind = rng.choice(['Prove that', 'Show that', 'Prove the identity'])
    return Q(T7, 'Proving identities', d, '%s\n%s' % (kind, s), scheme=sch, style='exam')

def tproof_hence(rng):
    a = rng.choice([Rational(1, 2), Rational(1, 3), Rational(-1, 2), Rational(2, 3), Rational(1, 4)])
    sols = angs('cos', float(a), 0, 360 - 1e-6); sol2 = [s_ / 2 for s_ in angs('cos', float(a), 0, 720 - 1e-6)]
    return Q(T7, 'Proving identities', 'exam', 'x is not an odd multiple of 90 degrees.', parts=[
        ('Prove that (1 - tan^2 x)/(1 + tan^2 x) = cos 2x', [['M1', '1 + tan^2 x = sec^2 x'], ['M1', 'multiplies by cos^2 x'], ['A1', 'cos^2 x - sin^2 x = cos 2x']]),
        ('Hence solve, for 0 <= x < 360 degrees, (1 - tan^2 x)/(1 + tan^2 x) = %s, giving your answers to 1 decimal place.' % F(a), [['M1', 'cos 2x = %s' % F(a)], ['M1', '2x in the range 0 to 720'], ['A1', 'x = ' + dl(sol2)]])])

def tproof_contra(rng):
    return Q(T7, 'Proof by contradiction', 'exam', 'Prove by contradiction that there is no real value of x for which\nsin x + cos x > 3/2',
             scheme=[['B1', 'assume sin x + cos x > 3/2 for some x'], ['M1', 'sin x + cos x = sqrt(2) sin(x + 45 degrees)'], ['M1', 'so sin x + cos x <= sqrt(2) ~ 1.414'], ['A1', '1.414 < 1.5, a contradiction']], style='exam')

# ---------- 1.5.8 Trig in context ----------
T8 = '1.5.8 Trig in context'
def tide(rng):
    a, b = R(rng, 4, 10), R(rng, 1, 3) * rng.choice([1, 2]); w = rng.choice([30, 29, 24, 15])
    H = '%d + %d cos(%dt)' % (a, b, w)
    tgt = a + b * rng.choice([0.5, -0.5, 0.25, 0.75])
    sols = [s_ / w for s_ in angs('cos', (tgt - a) / b, 0, w * 24)]
    sols = [s_ for s_ in sols if s_ <= 360 / w]
    return Q(T8, 'Periodic models', 'hard', 'The depth of water, D metres, in a harbour t hours after midnight is modelled by\nD = %s\nwhere %dt is in degrees.' % (H, w), parts=[
        ('Find the maximum and minimum depth.', [['B1', 'max %d m, min %d m' % (a + b, a - b)]]),
        ('Find the time of the first low tide after midnight.', [['M1', 'cos(%dt) = -1, %dt = 180' % (w, w)], ['A1', 't = %s, so %s' % (F(Rational(180, w)), '%d:%02d' % (int(180 // w), round((180 / w - 180 // w) * 60)))]]),
        ('Find the times between t = 0 and t = %s when the depth is %g m.' % (F(Rational(360, w)), tgt), [['M1', 'cos(%dt) = %g' % (w, (tgt - a) / b)], ['A1', 't = ' + ', '.join(dp(s_, 2) for s_ in sols)]])])

def wheel(rng):
    Rr = R(rng, 10, 60); h0 = Rr + R(rng, 1, 5); T_ = R(rng, 10, 30)
    w = Rational(360, T_)
    tgt = h0 + Rational(Rr, 2)
    first = (360 - D(math.acos(0.5)) - 180) / float(w)
    return Q(T8, 'Periodic models', 'exam', 'A Ferris wheel has radius %d m and its centre is %d m above the ground. It completes one revolution every %d minutes. A passenger boards at the lowest point at t = 0. Their height, h m, after t minutes is modelled by\nh = %d - %d cos(%st)\nwhere the angle is in degrees.' % (Rr, h0, T_, h0, Rr, F(w)), parts=[
        ('Write down the maximum height of the passenger.', [['B1', '%d m' % (h0 + Rr)]]),
        ('Find the length of time, in each revolution, for which the passenger is more than %s m above the ground.' % F(tgt), [['M1', 'cos(%st) = -1/2' % F(w)], ['M1', '%st = 120 and 240' % F(w)], ['A1', F(Rational(120, 1) / w) + ' minutes']]),
        ('Give one limitation of the model.', [['B1', 'e.g. wheel may not turn at constant speed; stops to let passengers on']])])

def harm_ctx(rng):
    a, b = R(rng, 1, 6), R(rng, 1, 6); c = R(rng, 15, 25); w = 15
    Rv = sqrt(a * a + b * b); al = D(math.atan(b / a))
    return Q(T8, 'Harmonic form in context', 'exam', 'The temperature, theta degrees C, in a greenhouse t hours after midnight is modelled by\ntheta = %d + %d cos(15t) + %d sin(15t)\nwhere the angles are in degrees.' % (c, a, b), parts=[
        ('Express %d cos(15t) + %d sin(15t) in the form R cos(15t - alpha), where R > 0 and 0 < alpha < 90. Give R exactly and alpha to 2 decimal places.' % (a, b), [['B1', 'R = ' + F(Rv)], ['M1', 'tan alpha = %s' % F(Rational(b, a))], ['A1', 'alpha = ' + dp(al, 2)]]),
        ('Find the maximum temperature predicted by the model and the time, to the nearest minute, at which it first occurs.', [['B1', F(c + Rv) + ' degrees C, ~ ' + num(c + float(Rv))], ['M1', '15t = ' + dp(al, 2)], ['A1', 't = %s hours, %d:%02d' % (dp(al / 15, 3), int(al / 15), round((al / 15 - int(al / 15)) * 60))]])])

def id_tan2(rng):
    a, b = rng.choice([(1, 3), (3, 1), (1, 1), (4, 1), (1, 4), (9, 1), (2, 1), (5, 2)])
    v = sqrt(Rational(b, a))
    sols = sorted(set(angs('tan', float(v), 0, 360 - 1e-6) + angs('tan', -float(v), 0, 360 - 1e-6)))
    m = rng.choice([1, 2])
    if m == 2: sols = [s_ / 2 for s_ in sorted(set(angs('tan', float(v), 0, 720 - 1e-6) + angs('tan', -float(v), 0, 720 - 1e-6)))]
    arg = 'x' if m == 1 else '2x'
    return Q(T4, 'Using identities to solve', 'standard', 'Solve, for 0 <= x < 360 degrees,\n%s = %s\ngiving your answers to 1 decimal place where appropriate.' % (tm(a, 'sin^2 ' + arg, True), tm(b, 'cos^2 ' + arg, True)),
             scheme=[['M1', 'tan^2 %s = %s' % (arg, F(Rational(b, a)))], ['M1', 'tan %s = +/- %s' % (arg, F(v))], ['A1', 'x = ' + dl(sols)]])

def register(B):
    for f, c in [(cos_rule, 15), (amb, 10), (sector, 12), (sector_find, 6),
                 (small, 25), (small_poly, 10), (small_ctx, 8),
                 (exact, 16), (graph_tr, 10), (graph_period, 12), (graph_k, 6),
                 (recip_solve, 14), (recip_quad, 10), (inverse, 12), (inverse_dom, 8),
                 (id_quad, 14), (id_tan, 16), (id_show, 6), (id_tan2, 12),
                 (harm, 14), (dbl_exact, 12), (add_exact, 8), (add_solve, 6), (dbl_solve, 10),
                 (solve_shift, 20), (solve_rad, 12), (solve_quad, 10), (solve_hence, 5),
                 (tproof, 36), (tproof_hence, 5), (tproof_contra, 1),
                 (tide, 15), (wheel, 15), (harm_ctx, 12)]:
        got = B.run(f, c)
        if got < c: print('short', f.__name__, got, c)
