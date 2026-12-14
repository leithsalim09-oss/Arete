from core import *
import math
R = lambda rng, a, b, ex=(): rng.choice([v for v in range(a, b + 1) if v not in ex])
F = fmt
def sgn(v): return ('+ ' + F(v)) if v >= 0 else ('- ' + F(-v))

# ---------- 1.6.0 Exponential functions ----------
E0 = '1.6.0 Exponential functions'
def exp_sketch(rng):
    a = R(rng, 1, 6); b = R(rng, -3, 3, (0,)); c = R(rng, -5, 5, (0,))
    f = a * exp(b * x) + c
    return Q(E0, 'Graphs of exponentials', 'easy', 'Sketch the curve with equation y = %s, stating the equation of the asymptote and the coordinates of the point where the curve crosses the y-axis.' % F(f),
             scheme=[['B1', '%s exponential shape' % ('increasing' if b > 0 else 'decreasing')], ['B1', 'asymptote y = %d' % c], ['B1', '(0, %d)' % (a + c)]], style='skill')

def exp_grad(rng):
    a = R(rng, 1, 6); b = R(rng, 1, 4) * rng.choice([1, -1]); X = R(rng, -2, 3)
    f = a * exp(b * x); g = diff(f, x).subs(x, X)
    return Q(E0, 'Gradient of e^(kx)', 'standard', 'The curve C has equation y = %s.' % F(f), parts=[
        ('Find the exact gradient of C at the point where x = %d.' % X, [['M1', 'dy/dx = %s' % F(diff(f, x))], ['A1', F(g)]]),
        ('Find the equation of the tangent to C at this point, in the form y = mx + c, giving m and c exactly.', [['M1', 'y - %s = %s(x - %d)' % (F(f.subs(x, X)), F(g), X)], ['A1', 'y = ' + F(expand(g * (x - X) + f.subs(x, X)))]])])

def exp_inter(rng):
    a = R(rng, 2, 6); b = R(rng, 1, 3)
    # e^(2x) - a e^x ... solve a e^x = b + ... use: y = e^(2x) and y = a e^x - c intersection
    p, q = sorted(rng.sample([1, 2, 3, 4, 5, 6], 2))
    return Q(E0, 'Exponential equations with e', 'hard', 'The curves y = e^(2x) and y = %d e^x - %d meet at two points.\nFind the exact x-coordinates of these points.' % (p + q, p * q),
             scheme=[['M1', 'forms e^(2x) - %de^x + %d = 0' % (p + q, p * q)], ['M1', '(e^x - %d)(e^x - %d) = 0' % (p, q)], ['A1', 'x = ' + ' and x = '.join(F(log(v)) for v in (p, q))]])

# ---------- 1.6.1 Exponential model ----------
E1 = '1.6.1 Exponential model'
def exp_model(rng):
    A0 = R(rng, 50, 900); kk = Rational(R(rng, 2, 30), 100); sign_ = rng.choice([1, -1]); T_ = R(rng, 3, 12)
    th = A0 * exp(sign_ * kk * t)
    tgt = A0 * rng.choice([2, 3, 5]) if sign_ > 0 else Rational(A0, rng.choice([2, 4, 5]))
    tt = log(tgt / A0) / (sign_ * kk)
    lbl = rng.choice([('the number of bacteria', 'hours'), ('the value of a car in hundreds of pounds', 'years'), ('the mass of a radioactive sample in grams', 'days'), ('the population of an island', 'years')])
    if sign_ > 0 and 'car' in lbl[0] or sign_ > 0 and 'radioactive' in lbl[0]: return None
    return Q(E1, 'Exponential models', 'standard', '%s, N, t %s after the start of an observation is modelled by\nN = %d e^(%gt)' % (lbl[0][0].upper() + lbl[0][1:], lbl[1], A0, float(sign_ * kk)), parts=[
        ('Write down the initial value of N.', [['B1', str(A0)]]),
        ('Find the value of N when t = %d.' % T_, [['B1', num(th.subs(t, T_), 3)]]),
        ('Find the value of t when N = %g.' % float(tgt), [['M1', 'e^(%gt) = %s' % (float(sign_ * kk), F(tgt / A0))], ['M1', 'takes ln: %gt = ln(%s)' % (float(sign_ * kk), F(tgt / A0))], ['A1', 't = ' + num(tt)]]),
        ('Find dN/dt when t = %d and interpret it.' % T_, [['M1', 'dN/dt = %s' % F(diff(th, t))], ['A1', num(diff(th, t).subs(t, T_)) + ' per ' + lbl[1][:-1] + ', the rate of change at that time']])])

def exp_model_find(rng):
    A0 = R(rng, 100, 2000); kk = Rational(R(rng, 5, 40), 100); t1 = R(rng, 2, 8)
    N1 = round(A0 * math.exp(-float(kk) * t1))
    kf = math.log(A0 / N1) / t1
    return Q(E1, 'Finding model parameters', 'hard', 'The temperature excess, theta degrees C, of a cooling object t minutes after it is removed from an oven is modelled by\ntheta = A e^(-kt)\nwhere A and k are positive constants. Initially theta = %d and after %d minutes theta = %d.' % (A0, t1, N1), parts=[
        ('Find the value of A and show that k = %s to 3 significant figures.' % num(kf), [['B1', 'A = %d' % A0], ['M1', '%d = %d e^(-%dk)' % (N1, A0, t1)], ['A1', 'k = ln(%d/%d)/%d = %s' % (A0, N1, t1, num(kf))]]),
        ('Find the rate at which theta is decreasing when t = %d.' % (t1 + 2), [['M1', 'dtheta/dt = -kAe^(-kt)'], ['A1', num(kf * A0 * math.exp(-kf * (t1 + 2))) + ' degrees C per minute']])])

# ---------- 1.6.2 Logarithms ----------
E2 = '1.6.2 Logarithms'
def log_eval(rng):
    b = rng.choice([2, 3, 4, 5, 8, 9, 27, 16]); p = rng.choice([Rational(1, 2), -1, 2, 3, Rational(3, 2), -2, Rational(1, 3), Rational(-1, 2)])
    v = Integer(b) ** p
    return Q(E2, 'Evaluating logs', 'easy', NC + 'Find the exact value of log_%d(%s).' % (b, F(v)), scheme=[['M1', 'writes %s as a power of %d' % (F(v), b)], ['A1', F(p)]], style='skill')

def log_solve_basic(rng):
    b = rng.choice([2, 3, 5, 10]); a = R(rng, 1, 5); c = R(rng, -5, 5); p = R(rng, 1, 4)
    sol = Rational(b ** p - c, a)
    return Q(E2, 'Solving with logs', 'easy', NC + 'Solve log_%d(%s) = %d' % (b, F(a * x + c), p), scheme=[['M1', '%s = %d^%d' % (F(a * x + c), b, p)], ['A1', 'x = ' + F(sol)]], style='skill')

def log_ln(rng):
    a = R(rng, 2, 9); b = R(rng, 1, 5); c = R(rng, 1, 4)
    sol = (log(a) - b) / c if rng.random() < 0.5 else None
    kind = rng.choice(['exp', 'ln'])
    if kind == 'exp':
        return Q(E2, 'Natural logarithms', 'standard', 'Solve e^(%s) = %d, giving your answer in the form p + q ln %d.' % (F(c * x - b), a, a), scheme=[['M1', '%s = ln %d' % (F(c * x - b), a)], ['A1', 'x = ' + F(Rational(b, c)) + ' + ' + F(Rational(1, c)) + ' ln %d' % a]])
    return Q(E2, 'Natural logarithms', 'standard', 'Solve ln(%s) = %d, giving your answer in exact form.' % (F(c * x + a), b), scheme=[['M1', '%s = e^%d' % (F(c * x + a), b)], ['A1', 'x = ' + F((exp(b) - a) / c)]])

# ---------- 1.6.3 Laws of logs ----------
E3 = '1.6.3 Laws of logs'
def laws_single(rng):
    b = rng.choice([2, 3, 5, 10]); p, q = R(rng, 2, 4), R(rng, 1, 3); c = R(rng, 1, 3)
    return Q(E3, 'Combining logs', 'easy', 'Write\n%d log_%d x - %slog_%d y + %d\nas a single logarithm.' % (p, b, '' if q == 1 else str(q) + ' ', b, c),
             scheme=[['M1', 'power law: log_%d x^%d, log_%d y^%d' % (b, p, b, q)], ['M1', '%d = log_%d %d' % (c, b, b ** c)], ['A1', 'log_%d(%d x^%d/y^%d)' % (b, b ** c, p, q) if q > 1 else 'log_%d(%d x^%d/y)' % (b, b ** c, p)]], style='skill')

def laws_solve(rng):
    b = rng.choice([2, 3, 5, 10]); p = R(rng, 1, 3)
    # log_b(x + a) + log_b(x - c) = p -> (x+a)(x-c) = b^p
    r1 = R(rng, 1, 10); a = R(rng, -3, 6); c_ = None
    # choose x root r1 > 0, solve for c such that (r1 + a)(r1 - c) = b^p
    target = b ** p
    if (r1 + a) <= 0 or target % (r1 + a): return None
    c = r1 - target // (r1 + a)
    if abs(c) > 15: return None
    sols = solve((x + a) * (x - c) - target, x)
    valid = [v for v in sols if v + a > 0 and v - c > 0]
    rej = [v for v in sols if v not in valid]
    return Q(E3, 'Solving with laws of logs', 'hard', NC + 'Solve\nlog_%d(%s) + log_%d(%s) = %d' % (b, F(x + a), b, F(x - c), p),
             scheme=[['M1', 'log_%d((%s)(%s)) = %d' % (b, F(x + a), F(x - c), p)], ['M1', '(%s)(%s) = %d' % (F(x + a), F(x - c), target)], ['M1', 'solves ' + F(expand((x + a) * (x - c) - target)) + ' = 0'], ['A1', 'x = ' + ', '.join(F(v) for v in valid) + ('' if not rej else ' (x = ' + ', '.join(F(v) for v in rej) + ' rejected)')]]) if valid else None

def laws_change(rng):
    b = rng.choice([2, 3, 4, 5, 9]); a = R(rng, 1, 6)
    # log_b x + k log_x b = c  -> y + k/y = c with y = log_b x
    p, q = rng.sample([1, 2, 3, -1, Rational(1, 2)], 2)
    s_, pr = p + q, p * q
    if pr == 0: return None
    return Q(E3, 'Change of base', 'exam', NC + 'Solve\nlog_%d x %s log_x %d = %s' % (b, ('+ ' + F(pr)) if pr > 0 else ('- ' + F(-pr)), b, F(s_)),
             scheme=[['M1', 'log_x %d = 1/log_%d x' % (b, b)], ['M1', 'y^2 - %s y + %s = 0 with y = log_%d x' % (F(s_), F(pr), b)], ['A1', 'log_%d x = %s or %s' % (b, F(p), F(q))], ['A1', 'x = ' + ' or '.join(F(Integer(b) ** v) for v in (p, q))]])

def laws_express(rng):
    a = rng.choice([2, 3, 5]); b = rng.choice([7, 11, 13]); p, q = R(rng, 2, 4), R(rng, 1, 3)
    return Q(E3, 'Combining logs', 'standard', 'Given that p = log_%d %d and q = log_%d %d, express in terms of p and q' % (b, a, b, 6), parts=[
        ('log_%d %d' % (b, a ** p * 6), [['M1', 'log_%d(%d^%d x 6) = %d log_%d %d + log_%d 6' % (b, a, p, p, b, a, b)], ['A1', '%dp + q' % p]]),
        ('log_%d(%d/%d)' % (b, b ** q, a), [['M1', 'quotient law: log_%d %d - log_%d %d = %d - log_%d %d' % (b, b ** q, b, a, q, b, a)], ['A1', '%d - p' % q]])])

# ---------- 1.6.4 Exponential equations ----------
E4 = '1.6.4 Exponential equations'
def expeq_one(rng):
    a, b = rng.choice([2, 3, 5, 7]), R(rng, 5, 60); c, d = R(rng, 1, 3), R(rng, -3, 3)
    sol = (log(b) / log(a) - d) / c
    return Q(E4, 'Using logs to solve', 'easy', 'Solve %d^(%s) = %d, giving your answer to 3 significant figures.' % (a, F(c * x + d), b), scheme=[['M1', '(%s) log %d = log %d' % (F(c * x + d), a, b)], ['A1', 'x = ' + num(sol)]], style='skill')

def expeq_two(rng):
    a, b = rng.sample([2, 3, 5, 7], 2); p, q = R(rng, 1, 3), R(rng, -3, 3, (0,))
    # a^(x + q) = b^(p x)
    sol = q * log(a) / (p * log(b) - log(a))
    return Q(E4, 'Using logs to solve', 'hard', 'Solve\n%d^(x %s) = %d^(%s)\ngiving your answer in the form ln m/ln n where m and n are rational, or otherwise exactly.' % (a, sgn(q), b, F(p * x)),
             scheme=[['M1', 'takes logs: (x %s) ln %d = %dx ln %d' % (sgn(q), a, p, b)], ['M1', 'collects x terms: x(%sln %d - ln %d) = %s' % ('' if p == 1 else '%d ' % p, b, a, ('%d ln %d' % (q, a)) if q != 1 else 'ln %d' % a)], ['A1', 'x = %d ln %d/(%s) (= %s)' % (q, a, ('ln %d' % b if p == 1 else '%d ln %d' % (p, b)) + ' - ln %d' % a, num(sol))]])

def expeq_quad(rng):
    p, q = rng.sample([1, 2, 3, 4, 5, 6, 7, 8], 2); b = rng.choice([2, 3, 'e'])
    if b == 'e':
        return Q(E4, 'Hidden quadratics', 'hard', 'Solve\ne^(2x) - %de^x + %d = 0\ngiving your answers in exact form.' % (p + q, p * q), scheme=[['M1', 'quadratic in e^x: (e^x - %d)(e^x - %d) = 0' % (p, q)], ['M1', 'e^x = %d or %d' % (p, q)], ['A1', 'x = ' + ', '.join(F(log(v)) for v in sorted((p, q)))]])
    return Q(E4, 'Hidden quadratics', 'exam', 'Solve\n%d^(2x) - %d(%d^x) + %d = 0\ngiving your answers to 3 significant figures where appropriate.' % (b, p + q, b, p * q),
             scheme=[['M1', 'lets y = %d^x: y^2 - %dy + %d = 0' % (b, p + q, p * q)], ['M1', 'y = %d or y = %d' % (p, q)], ['M1', 'x = log %d/log %d or x = log %d/log %d' % (p, b, q, b)], ['A1', 'x = ' + ', '.join(num(math.log(v) / math.log(b)) if math.log(v) / math.log(b) != int(math.log(v) / math.log(b)) else str(int(math.log(v) / math.log(b))) for v in sorted((p, q)))]])

def expeq_e(rng):
    a = R(rng, 2, 9); b = R(rng, 1, 5); c = R(rng, 1, 4)
    # 3e^x - 2e^-x = 5 style: multiply by e^x
    p = Rational(R(rng, 1, 5), 1); qq = R(rng, 1, 6)
    # a e^x - b e^-x = c -> a y^2 - c y - b = 0
    sols = [v for v in solve(a * y ** 2 - c * y - b, y) if v > 0]
    return Q(E4, 'Equations with e', 'exam', 'Solve\n%de^x - %de^(-x) = %d\ngiving your answer in exact form.' % (a, b, c), scheme=[['M1', 'multiplies by e^x: %de^(2x) - %se^x - %d = 0' % (a, '' if c == 1 else c, b)], ['M1', 'solves the quadratic in e^x: e^x = %s' % ' or '.join(F(v) for v in solve(a * y ** 2 - c * y - b, y))], ['A1', 'rejects e^x = %s because e^x > 0' % ' and '.join(F(v) for v in solve(a * y ** 2 - c * y - b, y) if v <= 0)], ['A1', 'x = ' + ', '.join(F(log(v)) for v in sols)]])

# ---------- 1.6.5 Log graphs ----------
E5 = '1.6.5 Log graphs'
def loggraph_pow(rng):
    a = R(rng, 2, 20); n_ = rng.choice([Rational(1, 2), Rational(3, 2), 2, Rational(5, 2), 3, Rational(-1, 2), Rational(2, 3)])
    lga = math.log10(a)
    X1 = R(rng, 1, 5); X2 = X1 + R(rng, 2, 5)
    return Q(E5, 'Reducing y = ax^n to a line', 'hard', 'Two variables y and x satisfy y = ax^n. A graph of log_10 y against log_10 x is a straight line passing through (%s, %s) and (%s, %s).' % (dp(0.1 * X1, 1), dp(lga + float(n_) * 0.1 * X1, 3), dp(0.1 * X2, 1), dp(lga + float(n_) * 0.1 * X2, 3)), parts=[
        ('Show that log_10 y = n log_10 x + log_10 a.', [['M1', 'takes logs of both sides: log_10 y = log_10(ax^n) = log_10 a + log_10 x^n'], ['A1', 'power law: log_10 x^n = n log_10 x, so log_10 y = n log_10 x + log_10 a, cso']]),
        ('Find the values of a and n, giving a to the nearest integer.', [['M1', 'gradient n = ' + F(n_)], ['M1', 'intercept log_10 a = ' + dp(lga, 3)], ['A1', 'n = %s, a = %d' % (F(n_), a)]])])

def loggraph_exp(rng):
    A0 = R(rng, 2, 50); b = rng.choice([1.2, 1.5, 2, 2.5, 3, 0.8, 0.5])
    m = math.log10(b); c = math.log10(A0)
    wk = R(rng, 10, 30)
    return Q(E5, 'Reducing y = ab^x to a line', 'exam', 'The number of visitors, V, to a website t weeks after launch is modelled by V = ab^t. A graph of log_10 V against t is a straight line with gradient %s and intercept %s on the vertical axis.' % (dp(m, 4), dp(c, 4)), parts=[
        ('Find the values of a and b, giving each to 2 significant figures.', [['M1', 'log_10 V = t log_10 b + log_10 a'], ['M1', 'b = 10^%s, a = 10^%s' % (dp(m, 4), dp(c, 4))], ['A1', 'a = %s, b = %s' % (num(A0, 2), num(b, 2))]]),
        ('Interpret the value of b in context.', [['B1', 'the number of visitors is multiplied by %s each week' % num(b, 2)]]),
        ('Use the model to predict the number of visitors in week %d, and comment on its reliability.' % wk, [['B1', 'V = %s x %s^%d = %s (using the 2 s.f. values; awrt)' % (num(A0, 2), num(b, 2), wk, num(float(num(A0, 2)) * float(num(b, 2)) ** wk, 3))], ['B1', ('unreliable: week %d is likely beyond the data the model came from, and %s' % (wk, 'growth like this cannot carry on for ever' if b > 1 else 'the model predicts the visitors die away to almost zero'))]])])

# ---------- 1.6.6 Growth and decay ----------
E6 = '1.6.6 Growth and decay'
def half_life(rng):
    hl = R(rng, 2, 40); M0 = R(rng, 20, 500); tt = R(rng, 5, 80)
    kk = math.log(2) / hl
    return Q(E6, 'Half-life and doubling time', 'hard', 'A radioactive substance has a half-life of %d years. Its mass, m grams, t years after it is first measured is modelled by m = %d e^(-kt).' % (hl, M0), parts=[
        ('Show that k = ln 2/%d.' % hl, [['M1', '%s = %d e^(-%dk)' % (F(Rational(M0, 2)), M0, hl)], ['A1', 'e^(-%dk) = 1/2 so k = ln 2/%d' % (hl, hl)]]),
        ('Find the mass remaining after %d years, to 3 significant figures.' % tt, [['M1', 'substitutes t = %d' % tt], ['A1', num(M0 * math.exp(-kk * tt)) + ' g']]),
        ('Find the time taken for the mass to fall below 1 gram.', [['M1', 'e^(-kt) = 1/%d' % M0], ['A1', 't = ' + num(math.log(M0) / kk) + ' years']])])

def compare_models(rng):
    a1, b1 = R(rng, 100, 500), Rational(R(rng, 3, 9), 100); a2, b2 = R(rng, 600, 1200), Rational(R(rng, 1, 2), 100)
    if a2 <= a1 or b1 <= b2: return None
    tc = math.log(a2 / a1) / float(b1 - b2)
    return Q(E6, 'Comparing models', 'exam', 'Two towns have populations modelled by\nP_A = %d e^(%gt) and P_B = %d e^(%gt)\nwhere t is the time in years since 2020.\nFind the year in which the population of town A first exceeds the population of town B.' % (a1, float(b1), a2, float(b2)),
             scheme=[['M1', 'sets P_A = P_B'], ['M1', 'e^(%gt) = %s' % (float(b1 - b2), F(Rational(a2, a1)))], ['M1', 't = ln(%s)/%g = %s' % (F(Rational(a2, a1)), float(b1 - b2), num(tc))], ['A1', str(2020 + math.ceil(tc))]])

def growth_rate(rng):
    a = R(rng, 100, 900); kk = Rational(R(rng, 1, 20), 100); r_ = R(rng, 10, 200)
    tt = math.log(r_ / (a * float(kk))) / float(kk)
    if tt <= 0: return None
    return Q(E6, 'Rates of change', 'hard', 'The number of fish, N, in a lake t years after stocking is modelled by\nN = %d e^(%gt)\nFind the value of t at which the population is increasing at a rate of %d fish per year.' % (a, float(kk), r_),
             scheme=[['M1', 'dN/dt = %g e^(%gt)' % (float(a * kk), float(kk))], ['M1', 'sets equal to %d and takes ln' % r_], ['A1', 't = ' + num(tt)]])

# ---------- 1.7.0 First principles, second derivative ----------
D0 = '1.7.0 First principles, second derivative'
def fp_poly(rng):
    a = R(rng, 1, 5) * rng.choice([1, -1]); b = R(rng, -6, 6); p = rng.choice([2, 3])
    f = a * x ** p + b * x
    h = symbols('h')
    num_ = expand(f.subs(x, x + h) - f)
    return Q(D0, 'Differentiation from first principles', 'standard', 'Prove, from first principles, that the derivative of %s is %s.' % (F(f), F(diff(f, x))),
             scheme=[['B1', 'f(x + h) - f(x) = ' + F(num_).replace('h', 'h')], ['M1', 'divides by h: ' + F(expand(num_ / h))], ['A1', 'as h -> 0, f\'(x) = %s, with limit notation' % F(diff(f, x))]])

def fp_trig(rng):
    fn = rng.choice(['sin', 'cos']); a = rng.choice([1, 2, 3])
    res = ('%scos %sx' % ('' if a == 1 else str(a) + ' ', '' if a == 1 else a)) if fn == 'sin' else ('-%ssin %sx' % ('' if a == 1 else str(a) + ' ', '' if a == 1 else a))
    arg = 'x' if a == 1 else '%dx' % a
    return Q(D0, 'Differentiation from first principles', 'exam', 'Given that %s is in radians, prove, from first principles, that the derivative of %s %s is %s.\nYou may assume the formula for %s(A + B) and that, as h -> 0, (sin h)/h -> 1 and (cos h - 1)/h -> 0.' % ('x', fn, arg, res, fn),
             scheme=[['B1', 'uses %s(%s + %sh)' % (fn, arg, '' if a == 1 else a)], ['M1', 'expands: %s' % ('sin(%s + %sh) = sin %s cos %sh + cos %s sin %sh' % (arg, '' if a == 1 else a, arg, '' if a == 1 else a, arg, '' if a == 1 else a) if fn == 'sin' else 'cos(%s + %sh) = cos %s cos %sh - sin %s sin %sh' % (arg, '' if a == 1 else a, arg, '' if a == 1 else a, arg, '' if a == 1 else a))], ['M1', 'groups the terms in (cos %sh - 1)/h and (sin %sh)/h' % (('', '') if a == 1 else (a, a))], ['A1', 'correct limit to ' + res]])

def second_deriv(rng):
    a, b, c = R(rng, 1, 3), R(rng, -9, 9), R(rng, -20, 20)
    f = a * x ** 3 + b * x ** 2 + c * x
    st = solve(diff(f, x), x)
    if not st or not all(v.is_rational for v in st) or len(st) < 2: return None
    rows = [['M1', 'dy/dx = %s' % F(diff(f, x))], ['M1', 'solves dy/dx = 0']]
    pts = ', '.join('(%s, %s)' % (F(v), F(f.subs(x, v))) for v in st)
    nat = '; '.join('x = %s: d2y/dx2 = %s, %s' % (F(v), F(diff(f, x, 2).subs(x, v)), 'minimum' if diff(f, x, 2).subs(x, v) > 0 else 'maximum') for v in st)
    return Q(D0, 'Second derivative', 'standard', 'The curve C has equation y = %s.' % F(f), parts=[
        ('Find the coordinates of the stationary points of C.', rows + [['A1', pts]]),
        ('Use the second derivative to determine the nature of each stationary point.', [['M1', 'd2y/dx2 = %s' % F(diff(f, x, 2))], ['A1', nat]]),
        ('Find the range of values of x for which C is concave.', [['M1', 'd2y/dx2 < 0'], ['A1', 'x < %s' % F(solve(diff(f, x, 2), x)[0])]])])

def inflection(rng):
    a = R(rng, 1, 3); b = R(rng, -6, 6, (0,)); c = R(rng, -5, 5)
    f = x ** 4 / 12 * a * 12 if False else a * x ** 4 + b * x ** 3 + c * x
    pts = solve(diff(f, x, 2), x)
    nz = [v for v in pts if v != 0]
    return Q(D0, 'Points of inflection', 'hard', 'The curve C has equation y = %s.\nShow that C has a point of inflection at x = %s, and find the interval on which C is convex.' % (F(f), F(nz[0])),
             scheme=[['M1', 'd2y/dx2 = %s' % F(diff(f, x, 2))], ['M1', 'd2y/dx2 = 0 at x = 0 and x = %s' % F(nz[0])], ['A1', 'sign of d2y/dx2 changes at x = %s'% F(nz[0])], ['A1', 'convex for x < %s and x > %s' % tuple(F(v) for v in sorted(pts, key=float))]]) if nz else None

# ---------- 1.7.1 Standard functions ----------
D1 = '1.7.1 Standard functions'
def diff_powers(rng):
    a, b, c = R(rng, 1, 8), R(rng, 1, 9), R(rng, 1, 6)
    p = rng.choice([Rational(1, 2), Rational(3, 2), Rational(-1, 2), -1, -2, Rational(5, 2)])
    f = a * x ** 3 - b * x ** p + c / x if False else a * x ** 3 - b * x ** p + Rational(c, 1) * x
    X = rng.choice([1, 4, 9])
    return Q(D1, 'Powers of x', 'easy', 'Given that y = %s, find dy/dx and the value of dy/dx when x = %d.' % (F(f), X),
             scheme=[['M1', 'reduces a power by 1'], ['A1', 'dy/dx = ' + F(diff(f, x))], ['A1', F(diff(f, x).subs(x, X))]], style='skill')

def diff_std(rng):
    a, b, c = R(rng, 1, 6), R(rng, 1, 5), R(rng, 1, 4)
    f = a * exp(b * x) + c * log(x) - R(rng, 1, 5) * sin(R(rng, 1, 3) * x)
    return Q(D1, 'Exponentials, logs and trig', 'standard', 'Differentiate with respect to x\ny = %s' % F(f), scheme=[['B1', 'derivative of e term: %s' % F(diff(a * exp(b * x), x))], ['B1', 'derivative of ln term: %s' % F(c / x)], ['B1', 'derivative of trig term: %s' % F(diff([t_ for t_ in Add.make_args(f) if t_.has(sin)][0], x))], ['A1', 'dy/dx = ' + F(diff(f, x))]], style='skill')

def diff_ax(rng):
    a = rng.choice([2, 3, 5, 10]); kk = R(rng, 1, 3); X = R(rng, 1, 3)
    # Keep the gradient coefficient within four digits for exact, non-calculator working.
    if kk * a ** (kk * X) > 9999: return None
    # Keep the coefficient outside ln. simplify() can turn 1250 ln(5) into ln(5**1250).
    gradient = diff(a ** (kk * x), x)
    return Q(D1, 'Exponentials, logs and trig', 'hard', 'The curve C has equation y = %d^(%sx).\nFind the exact gradient of C at the point where x = %d.' % (a, '' if kk == 1 else kk, X),
             scheme=[['M1', 'dy/dx = ' + F(gradient)], ['A1', F(gradient.subs(x, X))]])

def diff_tangent(rng):
    a, b = R(rng, 1, 4), R(rng, -6, 6, (0,)); X = rng.choice([1, 4])
    f = a * x ** 2 + b * sqrt(x)
    g = diff(f, x).subs(x, X); Y = f.subs(x, X)
    if g == 0: return None
    nm = -1 / g
    return Q(D1, 'Tangents and normals', 'standard', 'The curve C has equation y = %s, x > 0.\nFind an equation of the normal to C at the point where x = %d, giving your answer in the form ax + by + c = 0, where a, b and c are integers.' % (F(f), X),
             scheme=[['M1', 'dy/dx = %s' % F(diff(f, x))], ['A1', 'gradient at x = %d is %s' % (X, F(g))], ['M1', 'normal gradient %s through (%d, %s)' % (F(nm), X, F(Y))], ['A1', F(primitive(expand((y - Y) * fraction(nm)[0] - (x - X) * fraction(nm)[1] * 1) if False else expand((y - Y) * fraction(nm)[1] - fraction(nm)[0] * (x - X)))[1] * (1 if True else 1)) + ' = 0']])

# ---------- 1.7.2 Applications ----------
D2 = '1.7.2 Applications'
def opt_box(rng):
    kind = rng.choice(['box', 'cyl', 'pen'])
    if kind == 'pen':
        L = R(rng, 40, 200)
        A_ = x * (L - 2 * x)
        xm = Rational(L, 4)
        return Q(D2, 'Optimisation', 'standard', 'A farmer uses %d m of fencing to make a rectangular pen against a straight wall, so only three sides need fencing. The sides perpendicular to the wall have length x m.' % L, parts=[
            ('Show that the area A m^2 of the pen is A = %dx - 2x^2.' % L, [['M1', 'other side = %d - 2x' % L], ['A1', 'A = x(%d - 2x)' % L]]),
            ('Use calculus to find the maximum area, justifying that it is a maximum.', [['M1', 'dA/dx = %d - 4x = 0' % L], ['A1', 'x = ' + F(xm)], ['M1', 'd2A/dx2 = -4 < 0 so maximum'], ['A1', 'A = ' + F(A_.subs(x, xm)) + ' m^2']])])
    if kind == 'box':
        V = R(rng, 2, 9) * 125 * 2
        # open box square base side x, height h, V = x^2 h, S = x^2 + 4xh = x^2 + 4V/x
        S = x ** 2 + 4 * V / x
        xm = (2 * V) ** Rational(1, 3)
        return Q(D2, 'Optimisation', 'exam', 'An open box has a square base of side x cm and height h cm. Its volume is %d cm^3.' % V, parts=[
            ('Show that the external surface area S cm^2 is S = x^2 + %d/x.' % (4 * V), [['M1', 'x^2 h = %d so h = %d/x^2' % (V, V)], ['A1', 'S = x^2 + 4xh = x^2 + %d/x' % (4 * V)]]),
            ('Use calculus to find the minimum value of S, to 3 significant figures, and justify that it is a minimum.', [['M1', 'dS/dx = 2x - %d/x^2' % (4 * V)], ['M1', 'sets to 0: x^3 = %d' % (2 * V)], ['A1', 'x = ' + num(xm)], ['M1', 'd2S/dx2 = 2 + %d/x^3 > 0'% (8 * V)], ['A1', 'S = ' + num(S.subs(x, xm))]])])
    V = R(rng, 2, 10) * 100
    S = 2 * pi * r ** 2 + 2 * V / r
    rm = (V / (2 * pi)) ** Rational(1, 3)
    return Q(D2, 'Optimisation', 'exam', 'A closed cylindrical can has radius r cm and volume %d cm^3.' % V, parts=[
        ('Show that the surface area S cm^2 is S = 2pi r^2 + %d/r.' % (2 * V), [['M1', 'pi r^2 h = %d' % V], ['A1', 'S = 2pi r^2 + 2pi r h = 2pi r^2 + %d/r' % (2 * V)]]),
        ('Find the value of r for which S is stationary, to 3 significant figures, and find the minimum surface area.', [['M1', 'dS/dr = 4pi r - %d/r^2' % (2 * V)], ['M1', 'r^3 = %d/(2pi)' % V], ['A1', 'r = ' + num(rm)], ['A1', 'S = ' + num(S.subs(r, rm))]]),
        ('Justify that this is a minimum.', [['M1', 'd2S/dr2 = 4pi + %d/r^3' % (4 * V)], ['A1', '> 0 so minimum']])])

def incr(rng):
    a = R(rng, 1, 2); r1, r2 = sorted(rng.sample(range(-5, 6), 2))
    f = integrate(a * 3 * (x - r1) * (x - r2), x)
    return Q(D2, 'Increasing and decreasing functions', 'standard', 'f(x) = %s\nFind the set of values of x for which f(x) is decreasing.' % F(expand(f)),
             scheme=[['M1', "f'(x) = %s" % F(expand(diff(f, x)))], ['M1', "f'(x) < 0, critical values %d and %d" % (r1, r2)], ['A1', '{x : %d < x < %d}' % (r1, r2)]])

def incr_proof(rng):
    a, b = R(rng, 1, 6), R(rng, 1, 9)
    f = x ** 3 + a * x ** 2 + (a * a // 3 + b) * x
    d = diff(f, x)
    return Q(D2, 'Increasing and decreasing functions', 'hard', 'Show that f(x) = %s is an increasing function for all real x.' % F(f),
             scheme=[['M1', "f'(x) = %s" % F(d)], ['M1', "completes the square, or discriminant of f'(x): %s < 0" % F(Poly(d, x).discriminant())], ['A1', "f'(x) = 3(x %s)^2 %s > 0, so increasing" % (sgn(Rational(a, 3)), sgn(simplify(d.subs(x, Rational(-a, 3)))))]]) if d.subs(x, Rational(-a, 3)) > 0 else None

def rates(rng):
    kind = rng.choice(['sphere', 'cube', 'circle'])
    rate = R(rng, 2, 20); val = R(rng, 2, 10)
    if kind == 'sphere':
        res = rate / (4 * pi * val ** 2)
        return Q(D2, 'Connected rates of change', 'exam', 'A spherical balloon is inflated so that its volume increases at %d cm^3 s^-1. Find the rate of increase of the radius when the radius is %d cm.' % (rate, val),
                 scheme=[['B1', 'dV/dr = 4pi r^2'], ['M1', 'dr/dt = dV/dt / dV/dr = %d/(4pi x %d^2)' % (rate, val)], ['A1', F(res) + ' = ' + num(res) + ' cm s^-1']])
    if kind == 'cube':
        res = 12 * val * Rational(rate, 3 * val ** 2)
        return Q(D2, 'Connected rates of change', 'exam', 'The volume of a cube increases at %d cm^3 s^-1. Find the rate of increase of its surface area when the side length is %d cm.' % (rate, val),
                 scheme=[['M1', 'dx/dt = %d/(3x^2)' % rate], ['M1', 'dA/dt = 12x dx/dt'], ['A1', F(res) + ' cm^2 s^-1']])
    res = 2 * pi * val * rate
    return Q(D2, 'Connected rates of change', 'hard', 'The radius of a circular ripple increases at %d cm s^-1. Find the rate of increase of its area when the radius is %d cm.' % (rate, val),
             scheme=[['B1', 'dA/dr = 2pi r'], ['M1', 'chain rule: dA/dt = dA/dr x dr/dt = 2pi(%d) x %d' % (val, rate)], ['A1', F(res) + ' cm^2 s^-1']])

# ---------- 1.7.3 Chain, product, quotient ----------
D3 = '1.7.3 Chain, product, quotient'
INN = [lambda rng: R(rng, 2, 5) * x + R(rng, -5, 5, (0,)), lambda rng: x ** 2 + R(rng, 1, 6), lambda rng: R(rng, 1, 3) * x ** 2 - R(rng, 1, 5) * x]
def chain(rng):
    u_ = rng.choice(INN)(rng); outer = rng.choice(['pow', 'exp', 'ln', 'sin', 'cos', 'sqrt'])
    p = rng.choice([3, 4, 5, -2, -1, Rational(3, 2)])
    f = {'pow': u_ ** p, 'exp': exp(u_), 'ln': log(u_), 'sin': sin(u_), 'cos': cos(u_), 'sqrt': sqrt(u_)}[outer]
    # Preserve the exponent as written in the question so it renders without nested brackets.
    answer = diff(f, x)
    if outer == 'pow': answer = factor(answer)
    elif outer != 'exp': answer = simplify(answer)
    return Q(D3, 'Chain rule', 'easy' if outer in ('pow', 'exp') else 'standard', 'Differentiate with respect to x\ny = %s' % F(f), scheme=[['M1', 'chain rule: derivative of the inside %s' % F(diff(u_, x))], ['A1', 'dy/dx = ' + F(answer)]], style='skill')

def product(rng):
    a = R(rng, 1, 3); b = R(rng, 1, 4)
    f1 = rng.choice([x ** a, x ** 2 + b, (2 * x - 1)])
    f2 = rng.choice([exp(b * x), log(x), sin(b * x), cos(b * x), (x + b) ** 3])
    f = f1 * f2
    return Q(D3, 'Product rule', 'standard', 'Differentiate with respect to x\ny = %s' % F(f), scheme=[['M1', 'product rule with u = %s, v = %s: u\'v + uv\'' % (F(f1), F(f2))], ['A1', 'one of %s, %s correct' % (F(diff(f1, x) * f2), F(f1 * diff(f2, x)))], ['A1', 'dy/dx = ' + F(expand(diff(f, x)) if f2.func != Pow else factor(diff(f, x)))]], style='skill')

def quotient(rng):
    a, b = R(rng, 1, 5), R(rng, 1, 6)
    top = rng.choice([x ** 2, a * x + b, exp(a * x), sin(x)]); bot = rng.choice([x + b, x ** 2 + b, 2 * x - a, cos(x) + 2])
    if top == bot: return None
    f = top / bot
    return Q(D3, 'Quotient rule', 'standard', 'Differentiate with respect to x, simplifying your answer\ny = %s' % F(f), scheme=[['M1', "quotient rule (vu' - uv')/v^2 with u = %s, v = %s" % (F(top), F(bot))], ['A1', '((%s)(%s) - (%s)(%s))/(%s)^2' % (F(bot), F(diff(top, x)), F(top), F(diff(bot, x)), F(bot))], ['A1', 'dy/dx = ' + F(factor(simplify(diff(f, x))))]], style='skill')

def mixed_stat(rng):
    a = R(rng, 1, 3); b = R(rng, 1, 4)
    kind = rng.choice(['xe', 'x2e', 'xlnx', 'ex/x'])
    if kind == 'xe': f = (a * x + b) * exp(-x)
    elif kind == 'x2e': f = x ** 2 * exp(a * x)
    elif kind == 'xlnx': f = x ** a * log(x) if a > 1 else x * log(x)
    else: f = exp(a * x) / x
    d = simplify(diff(f, x))
    st = [v for v in solve(diff(f, x), x) if v.is_real and (kind not in ('xlnx', 'ex/x') or v > 0)]
    if not st: return None
    return Q(D3, 'Mixed and proving', 'exam', 'The curve C has equation y = %s%s.' % (F(f), ', x > 0' if kind in ('xlnx', 'ex/x') else ''), parts=[
        ('Find dy/dx.', [['M1', ('quotient rule: (x(%s) - e^(%sx))/x^2' % (F(diff(exp(a * x), x)), '' if a == 1 else a)) if kind == 'ex/x' else 'product rule: %s' % F(Add(*[diff(m_, x) * (f / m_) for m_ in [Mul(*[g_ for g_ in Mul.make_args(f) if not g_.has(exp, log)]), Mul(*[g_ for g_ in Mul.make_args(f) if g_.has(exp, log)])]], evaluate=False))], ['A1', 'dy/dx = ' + F(factor(d))]]),
        ('Hence find the exact coordinates of the stationary point%s of C.' % ('s' if len(st) > 1 else ''), [['M1', 'dy/dx = 0: %s = 0' % F(Mul(*[m_ for m_ in Mul.make_args(factor(fraction(together(d))[0])) if m_.has(x) and not m_.has(exp) and not (kind in ('xlnx', 'ex/x') and (m_ == x or (m_.is_Pow and m_.base == x)))]))], ['A1', 'x = ' + ', '.join(F(v) for v in st)], ['A1', ', '.join('(%s, %s)' % (F(v), F(simplify(f.subs(x, v)))) for v in st)]])])

def quotient_show(rng):
    a = R(rng, 1, 4); b = R(rng, 1, 5)
    f = (x ** 2 + a) / (x - b) if rng.random() < 0.5 else exp(a * x) / (x + b)
    d = factor(simplify(diff(f, x)))
    return Q(D3, 'Mixed and proving', 'hard', 'Given that y = %s, show that dy/dx = %s' % (F(f), F(d)),
             scheme=[['M1', 'quotient rule with u = %s and v = %s' % (F(fraction(f)[0]), F(fraction(f)[1]))], ['A1', '((%s)(%s) - (%s)(%s))/(%s)^2' % (F(fraction(f)[1]), F(diff(fraction(f)[0], x)), F(fraction(f)[0]), F(diff(fraction(f)[1], x)), F(fraction(f)[1]))], ['A1', 'numerator simplified to %s, so dy/dx = %s, cso' % (F(factor(fraction(together(diff(f, x)))[0])), F(d))]])

def dxdy(rng):
    a, b = R(rng, 1, 5), R(rng, 1, 5)
    kind = rng.choice(['tan', 'sec', 'cosec'])
    if kind == 'tan':
        return Q(D3, 'Mixed and proving', 'exam', 'Given that x = tan(%sy), show that dy/dx = 1/(%s)' % ('' if a == 1 else a, F(a + a * x ** 2)),
                 scheme=[['M1', 'dx/dy = %ssec^2(%sy)' % ('' if a == 1 else a, '' if a == 1 else a)], ['M1', 'uses 1 + tan^2 = sec^2'], ['M1', 'dy/dx = 1/(dx/dy) = 1/(%ssec^2(%sy)) = 1/(%s(1 + x^2))' % ('' if a == 1 else a, '' if a == 1 else a, a)], ['A1', 'dy/dx = 1/(%s), cso' % F(a + a * x ** 2)]])
    return Q(D3, 'Mixed and proving', 'exam', 'Prove that d/dx(%s x) = %s' % (kind, '-cosec x cot x' if kind == 'cosec' else 'sec x tan x'),
             scheme=[['M1', 'writes as 1/%s x = (%s x)^-1' % (('sin', 'sin') if kind == 'cosec' else ('cos', 'cos'))], ['M1', 'chain rule: %s' % ('-(sin x)^-2 x cos x = -cos x/sin^2 x' if kind == 'cosec' else '-(cos x)^-2 x (-sin x) = sin x/cos^2 x')], ['A1', '%s, cso' % ('= -(1/sin x)(cos x/sin x) = -cosec x cot x' if kind == 'cosec' else '= (1/cos x)(sin x/cos x) = sec x tan x')]])

# ---------- 1.7.4 Implicit and parametric ----------
D4 = '1.7.4 Implicit and parametric'
def implicit(rng):
    a, b, c = R(rng, 1, 4), R(rng, -4, 4, (0,)), R(rng, 1, 3)
    pts = [(X, Y) for X in range(-4, 5) for Y in range(-4, 5) if (X, Y) != (0, 0)]
    X, Y = rng.choice(pts)
    G = x ** 2 + b * x * y + c * y ** 2 + a * x
    K = G.subs({x: X, y: Y})
    dy = -diff(G, x) / diff(G, y)
    g = dy.subs({x: X, y: Y})
    if diff(G, y).subs({x: X, y: Y}) == 0: return None
    return Q(D4, 'Implicit differentiation', rng.choice(['standard', 'hard']), 'The curve C has equation\n%s = %s\nThe point P(%d, %d) lies on C.' % (F(G), F(K), X, Y), parts=[
        ('Find dy/dx in terms of x and y.', [['M1', 'differentiates implicitly, product rule on the xy term: d/dx(%s) = %s' % (F(b * x * y), F(b * y) + (' - ' + F(-b * x) if b < 0 else ' + ' + F(b * x)) + ' dy/dx')], ['A1', '%s + (%s)dy/dx = 0' % (F(diff(G, x)), F(diff(G, y)))], ['A1', 'dy/dx = ' + F(factor(dy))]]),
        ('Find an equation of the tangent to C at P, in the form ax + by + c = 0.', [['M1', 'gradient at P = ' + F(g)], ['A1', F(primitive(expand((y - Y) * fraction(g)[1] - fraction(g)[0] * (x - X)))[1]) + ' = 0']])])

def implicit_stat(rng):
    a = R(rng, 1, 4); b = R(rng, 1, 3)
    # x^2 + y^2 + a x y = K? stationary dy/dx=0 => 2x + a y = 0 -> y = -2x/a
    K = rng.choice([12, 27, 48, 3 * a * a, 75])
    G = x ** 2 + y ** 2 + a * x * y
    sols = solve([G - K, 2 * x + a * y], [x, y], dict=True)
    sols = [s_ for s_ in sols if s_[x].is_real]
    if not sols or a == 2: return None
    return Q(D4, 'Implicit differentiation', 'exam', 'The curve C has equation x^2 + y^2 %s = %d.\nFind the exact coordinates of the points on C where dy/dx = 0.' % (('+ %dxy' % a) if a > 1 else '+ xy', K),
             scheme=[['M1', 'differentiates implicitly, product rule on %sxy' % ('' if a == 1 else a)], ['A1', '2x + 2y dy/dx + %s(x dy/dx + y) = 0' % ('' if a == 1 else a)], ['M1', 'dy/dx = 0 gives %s = 0, so x = %s' % (F(2 * x + a * y), F(-a * y / 2))], ['M1', 'substitutes into C: %s = %d' % (F(simplify(G.subs(x, -a * y / 2))), K)], ['A1', ', '.join('(%s, %s)' % (F(s_[x]), F(s_[y])) for s_ in sols)]])

def param_tangent(rng):
    a, b = R(rng, 1, 4), R(rng, 1, 5); kind = rng.choice(['poly', 'trig', 'exp'])
    if kind == 'poly': xs, ys, T_ = a * t ** 2, b * t ** 3 - t, R(rng, 1, 3)
    elif kind == 'trig': xs, ys, T_ = a * cos(t), b * sin(2 * t), rng.choice([pi / 6, pi / 3, pi / 4])
    else: xs, ys, T_ = exp(t) + a, exp(2 * t) - b * t, rng.choice([0, log(2)])
    dydx = diff(ys, t) / diff(xs, t)
    g = nsimplify(simplify(dydx.subs(t, T_))); X0 = simplify(xs.subs(t, T_)); Y0 = simplify(ys.subs(t, T_))
    if diff(xs, t).subs(t, T_) == 0: return None
    return Q(D4, 'Parametric differentiation', rng.choice(['standard', 'hard']), 'A curve has parametric equations\nx = %s, y = %s' % (F(xs), F(ys)), parts=[
        ('Find dy/dx in terms of t.', [['M1', 'dy/dx = (dy/dt)/(dx/dt)'], ['A1', 'dy/dx = ' + F(simplify(dydx))]]),
        ('Find an equation of the tangent to the curve at the point where t = %s.' % F(T_), [['B1', 'point (%s, %s)' % (F(X0), F(Y0))], ['M1', 'gradient ' + F(g)], ['A1', 'y = ' + F(expand(g * (x - X0) + Y0))]])])

def param_stat(rng):
    a, b = R(rng, 1, 3), R(rng, 2, 12)
    xs = t ** 2 + a; ys = t ** 3 - b * t
    tv = sqrt(Rational(b, 3))
    pts = ['(%s, %s)' % (F(xs.subs(t, s_)), F(simplify(ys.subs(t, s_)))) for s_ in (tv, -tv)]
    return Q(D4, 'Parametric differentiation', 'exam', 'A curve C has parametric equations\nx = %s, y = %s, t in R' % (F(xs), F(ys)), parts=[
        ('Find the exact coordinates of the stationary points of C.', [['M1', 'dy/dt = 3t^2 - %d = 0' % b], ['A1', 't = +/-' + F(tv)], ['A1', ' and '.join(pts)]]),
        ('Find the coordinates of the point where C meets the y-axis or explain why it does not.', [['B1', 'x = t^2 + %d >= %d > 0, so C does not meet the y-axis' % (a, a)]])])

# ---------- 1.7.5 Constructing differential equations ----------
D5 = '1.7.5 Constructing differential equations'
DE = [
    ('The rate of increase of the number of bacteria, N, at time t hours is proportional to the number of bacteria present.', 'dN/dt = kN, k > 0'),
    ('The rate at which the temperature, theta, of a cup of tea falls is proportional to the difference between its temperature and the room temperature of %d degrees C.', 'dtheta/dt = -k(theta - %d), k > 0'),
    ('The volume, V cm^3, of a spherical snowball decreases at a rate proportional to its surface area.', 'dV/dt = -kr^2 or dr/dt = -c, using V = 4/3 pi r^3'),
    ('Water leaks from a tank at a rate proportional to the square root of the depth, h m, of water in the tank.', 'dh/dt = -k sqrt(h), k > 0'),
    ('The rate of growth of a population P is proportional to the product of P and (%d - P).', 'dP/dt = kP(%d - P), k > 0'),
    ('The rate of decrease of the mass, m grams, of a dissolving tablet is inversely proportional to the square of the time t seconds since it was placed in water.', 'dm/dt = -k/t^2, k > 0'),
    ('Liquid is poured into a container at a constant rate of %d cm^3 s^-1 and leaks out at a rate proportional to the volume V of liquid in the container.', 'dV/dt = %d - kV, k > 0'),
    ('The rate of change of the gradient of a curve is equal to the y-coordinate multiplied by x.', 'd2y/dx2 = xy'),
    ('The radius r cm of a circular oil slick increases at a rate inversely proportional to r.', 'dr/dt = k/r, k > 0'),
    ('The value, V pounds, of a car decreases at a rate proportional to its value.', 'dV/dt = -kV, k > 0'),
]
def de_form(rng):
    s, a = rng.choice(DE); c = R(rng, 15, 25) if '%d' in s else None
    if c is not None:
        if 'P(' in s: c = rng.choice([500, 1000, 2000, 5000])
        if 'constant rate' in s: c = R(rng, 5, 40)
        s = s % c; a = a % c
    return Q(D5, 'Forming differential equations', rng.choice(['easy', 'standard']), s + '\nWrite down a differential equation to model this situation.', scheme=[['M1', 'the rate of change as a derivative, with k for "proportional to": ' + a.split(',')[0].split(' where')[0]], ['A1', a]], style='skill')

def de_connect(rng):
    kk = R(rng, 2, 10); h0 = R(rng, 1, 5)
    return Q(D5, 'Connected rates in differential equations', 'exam', 'A container is in the shape of an inverted cone. When the depth of water is h cm, the volume of water is V = %s pi h^3 cm^3. Water flows in at %d cm^3 s^-1 and leaks out at a rate of %d h cm^3 s^-1.' % (F(Rational(1, 12)), kk * 10, kk),
             scheme=[['M1', 'dV/dt = %d - %dh' % (kk * 10, kk)], ['M1', 'dV/dh = pi h^2/4'], ['M1', 'dh/dt = dV/dt / dV/dh'], ['A1', 'dh/dt = %d(%d - h)/(pi h^2)' % (4 * kk, 10)]]) if True else None

def de_verify(rng):
    A0 = R(rng, 2, 9); kk = R(rng, 1, 4)
    return Q(D5, 'Forming differential equations', 'standard', 'Show that y = %d e^(%dx^2) satisfies the differential equation dy/dx = %dxy, and that y = %d when x = 0.' % (A0, kk, 2 * kk, A0),
             scheme=[['M1', 'dy/dx = %dx e^(%dx^2) x %d' % (2 * kk, kk, A0)], ['A1', '= %dx y'% (2 * kk)], ['B1', 'x = 0 gives y = %d' % A0]])

def register(B):
    for f, c in [(exp_sketch, 16), (exp_grad, 16), (exp_inter, 12),
                 (exp_model, 22), (exp_model_find, 20),
                 (log_eval, 16), (log_solve_basic, 14), (log_ln, 14),
                 (laws_single, 12), (laws_solve, 14), (laws_change, 10), (laws_express, 6),
                 (expeq_one, 14), (expeq_two, 12), (expeq_quad, 10), (expeq_e, 10),
                 (loggraph_pow, 22), (loggraph_exp, 20),
                 (half_life, 16), (compare_models, 14), (growth_rate, 12),
                 (fp_poly, 14), (fp_trig, 6), (second_deriv, 14), (inflection, 10),
                 (diff_powers, 12), (diff_std, 12), (diff_ax, 8), (diff_tangent, 12),
                 (opt_box, 16), (incr, 10), (incr_proof, 6), (rates, 12),
                 (chain, 14), (product, 10), (quotient, 8), (mixed_stat, 8), (quotient_show, 6), (dxdy, 4),
                 (implicit, 18), (implicit_stat, 6), (param_tangent, 16), (param_stat, 8),
                 (de_form, 25), (de_connect, 6), (de_verify, 12)]:
        got = B.run(f, c)
        if got < c: print('short', f.__name__, got, c)
