from core import *
import math
R = lambda rng, a, b, ex=(): rng.choice([v for v in range(a, b + 1) if v not in ex])
F = fmt
g = 9.8
def n3(v): return num(v, 3)
def n2(v): return num(v, 2)
def V(v):
    out = []
    for c, u_ in zip(v, 'ij'):
        if c == 0: continue
        a = abs(c); s = ('' if a == 1 else F(a)) + u_
        out.append(('-' if c < 0 else '') + s if not out else ('- ' if c < 0 else '+ ') + s)
    return '(' + (' '.join(out) if out else '0') + ')'

# ---------- 3.6.0 SI units ----------
M0 = '3.6.0 SI units'
CONV = [('km/h', 'm s^-1', lambda v: v / 3.6), ('g', 'kg', lambda v: v / 1000), ('cm', 'm', lambda v: v / 100), ('minutes', 's', lambda v: v * 60), ('km', 'm', lambda v: v * 1000), ('cm^2', 'm^2', lambda v: v / 10000), ('g cm^-3', 'kg m^-3', lambda v: v * 1000), ('kN', 'N', lambda v: v * 1000)]
def si(rng):
    picks = rng.sample(CONV, 3); vals = [R(rng, 2, 500) for _ in picks]
    return Q(M0, 'Units and conversions', 'easy', 'Convert each quantity to SI units.', parts=[('%d %s' % (v, a), [['B1', '%g %s' % (round(f(v), 4), b)]]) for v, (a, b, f) in zip(vals, picks)], style='skill')

def si_derived(rng):
    q = rng.choice([('force', 'newton (N)', 'kg m s^-2'), ('acceleration', 'metres per second squared', 'm s^-2'), ('weight', 'newton (N)', 'kg m s^-2'), ('velocity', 'metres per second', 'm s^-1'), ('moment', 'newton metre (N m)', 'kg m^2 s^-2')])
    return Q(M0, 'Base and derived units', 'easy', 'State the SI unit of %s and express it in terms of the base units kg, m and s.' % q[0], scheme=[['B1', q[1]], ['B1', q[2]]], style='skill')

def si_calc(rng):
    v = R(rng, 18, 144); m = R(rng, 500, 5000); t_ = R(rng, 2, 30)
    a = v / 3.6 / t_
    return Q(M0, 'Units and conversions', 'standard', 'A car of mass %d g... ' % m if False else 'A car of mass %d kg accelerates uniformly from rest to %d km/h in %d s. Find its acceleration in m s^-2 and the resultant force on it in N.' % (m, v, t_),
             scheme=[['M1', '%d km/h = %s m s^-1' % (v, n3(v / 3.6))], ['A1', 'a = %s m s^-2' % n3(a)], ['A1', 'F = %s N' % n3(m * a)]])

# ---------- 3.7.0 Language ----------
M1 = '3.7.0 Language of kinematics'
def lang_dist(rng):
    legs = [R(rng, 2, 20) * rng.choice([1, -1]) for _ in range(3)]
    if sum(legs) == 0: return None
    return Q(M1, 'Displacement and distance', 'easy', 'A particle moves along a straight line. It moves %d m %s, then %d m %s, then %d m %s.\nFind the total distance travelled and the final displacement from the start.' % tuple(v for l in legs for v in (abs(l), 'east' if l > 0 else 'west')),
             scheme=[['B1', 'distance %d m' % sum(abs(l) for l in legs)], ['B1', 'displacement %d m %s' % (abs(sum(legs)), 'east' if sum(legs) > 0 else 'west')]], style='skill')

def lang_speed(rng):
    d1, t1, d2, t2 = R(rng, 100, 900), R(rng, 20, 200), R(rng, 100, 900), R(rng, 20, 200)
    back = rng.random() < 0.5
    disp = d1 - d2 if back else d1 + d2
    return Q(M1, 'Speed and velocity', 'standard', '%s %d m due north in %d s, then %d m due %s in %d s.' % ('A runner runs' if max(d1 / t1, d2 / t2) < 8 else 'A cyclist rides' if max(d1 / t1, d2 / t2) < 14 else 'A car travels', d1, t1, d2, 'south' if back else 'north', t2), parts=[
        ('Find the average speed for the whole journey.', [['M1', 'total distance/total time = (%d + %d)/(%d + %d)' % (d1, d2, t1, t2)], ['A1', n3((d1 + d2) / (t1 + t2)) + ' m s^-1']]),
        ('Find the average velocity for the whole journey.', [['M1', 'displacement/total time = (%d %s %d)/(%d + %d)' % (d1, '-' if back else '+', d2, t1, t2)], ['A1', n3(abs(disp) / (t1 + t2)) + ' m s^-1 ' + ('north' if disp > 0 else 'south' if disp < 0 else '')]])])

def lang_vec(rng):
    v = [R(rng, -12, 12, (0,)), R(rng, -12, 12, (0,))]; t_ = R(rng, 2, 10); p0 = [R(rng, -10, 10), R(rng, -10, 10)]
    p1 = [p0[i] + v[i] * t_ for i in range(2)]
    return Q(M1, 'Speed and velocity', 'standard', 'A particle moves with constant velocity %s m s^-1. At t = 0 it is at the point with position vector %s m.' % (V(v), V(p0)), parts=[
        ('Find its speed.', [['M1', 'sqrt(%s^2 + %s^2)' % tuple('(%d)' % c if c < 0 else c for c in v)], ['A1', F(sqrt(v[0] ** 2 + v[1] ** 2)) + ' m s^-1']]),
        ('Find its position vector when t = %d.' % t_, [['M1', 'r = r_0 + vt = %s + %d%s' % (V(p0), t_, V(v))], ['A1', V(p1) + ' m']]),
        ('Find the direction of motion as a bearing, to the nearest degree.', [['M1', 'angle with north: tan theta = %d/%d, then the bearing from the signs of the components' % (abs(v[0]), abs(v[1]))], ['A1', '%03d degrees' % (round(math.degrees(math.atan2(v[0], v[1]))) % 360)]])])

# ---------- 3.7.1 Graphs ----------
M2 = '3.7.1 Kinematic graphs'
def vt_graph(rng):
    V_ = R(rng, 4, 30); t1 = R(rng, 2, 20); T_ = R(rng, 10, 120); t3 = R(rng, 3, 25)
    dist = 0.5 * V_ * t1 + V_ * T_ + 0.5 * V_ * t3
    return Q(M2, 'Velocity-time graphs', 'standard', 'A train starts from rest and accelerates uniformly for %d s to a speed of %d m s^-1. It travels at this speed for %d s, then decelerates uniformly to rest in %d s.' % (t1, V_, T_, t3), parts=[
        ('Sketch a velocity-time graph for the journey.', [['B1', 'trapezium: (0, 0) to (%d, %d), level to (%d, %d), down to (%d, 0)' % (t1, V_, t1 + T_, V_, t1 + T_ + t3)], ['B1', 'values %d, %d, %d, %d marked' % (V_, t1, t1 + T_, t1 + T_ + t3)]]),
        ('Find the total distance travelled.', [['M1', 'area under the graph: 1/2(%d + %d) x %d' % (T_, t1 + T_ + t3, V_)], ['A1', F(nsimplify(dist)) + ' m']]),
        ('Find the deceleration.', [['B1', F(Rational(V_, t3)) + ' m s^-2']])])

def vt_find(rng):
    V_ = R(rng, 5, 25); t1 = R(rng, 4, 20); t3 = R(rng, 4, 20); D = R(rng, 500, 3000)
    T_ = (D - 0.5 * V_ * (t1 + t3)) / V_
    if T_ <= 0: return None
    return Q(M2, 'Velocity-time graphs', 'hard', 'A car moves along a straight road between two sets of traffic lights. It accelerates uniformly from rest to %d m s^-1 in %d s, travels at constant speed for T s, then decelerates uniformly to rest in %d s. The distance between the lights is %d m.' % (V_, t1, t3, D), parts=[
        ('Find T.', [['M1', 'area: 1/2(%d)(%d) + %dT + 1/2(%d)(%d) = %d' % (t1, V_, V_, t3, V_, D)], ['A1', 'T = ' + n3(T_)]]),
        ('Find the total time taken.', [['A1', n3(T_ + t1 + t3) + ' s']])])

def st_graph(rng):
    d1, t1, w, d2 = R(rng, 100, 800), R(rng, 60, 400), R(rng, 30, 300), R(rng, 100, 800)
    t2 = R(rng, 60, 400)
    return Q(M2, 'Displacement-time graphs', 'easy', 'A cyclist rides %d m from home in %d s, stops for %d s, then rides %d m further in %d s.\nSketch a displacement-time graph and find the average speed for the whole journey, including the stop.' % (d1, t1, w, d2, t2),
             scheme=[['B1', 'straight lines (0, 0) to (%d, %d), horizontal to (%d, %d), then to (%d, %d)' % (t1, d1, t1 + w, d1, t1 + w + t2, d1 + d2)], ['M1', 'total distance/total time = %d/%d' % (d1 + d2, t1 + w + t2)], ['A1', n3((d1 + d2) / (t1 + w + t2)) + ' m s^-1']], style='skill')

# ---------- 3.7.2 SUVAT ----------
M3 = '3.7.2 Constant acceleration'
SUV = {('s', ('u', 'a', 't')): 's = ut + 1/2 at^2 = %s(%s) + 1/2(%s)(%s)^2', ('v', ('u', 'a', 't')): 'v = u + at = %s + %s(%s)',
       ('s', ('u', 'v', 't')): 's = (u + v)t/2 = (%s + %s)(%s)/2', ('s', ('u', 'v', 'a')): 'v^2 = u^2 + 2as: %s^2 = %s^2 + 2(%s)s', ('t', ('u', 'v', 'a')): 'v = u + at: %s = %s + %st',
       ('s', ('v', 'a', 't')): 's = vt - 1/2 at^2 = %s(%s) - 1/2(%s)(%s)^2'}
SUVA = {('s', ('u', 'a', 't')): 'utat', ('v', ('u', 'a', 't')): 'uat', ('s', ('u', 'v', 't')): 'uvt', ('s', ('u', 'v', 'a')): 'vua', ('t', ('u', 'v', 'a')): 'vua', ('s', ('v', 'a', 't')): 'vtat'}
def suvat(rng):
    u_ = R(rng, 0, 20); a = rng.choice([0.5, 1, 1.5, 2, 2.5, 3, -1, -2, -0.5]); t_ = R(rng, 2, 12)
    v = u_ + a * t_; s = u_ * t_ + 0.5 * a * t_ * t_
    if v < 0: return None
    known = rng.choice([('u', 'a', 't'), ('u', 'v', 't'), ('u', 'v', 'a'), ('v', 'a', 't')])
    vals = {'u': u_, 'v': v, 'a': a, 't': t_, 's': s}
    desc = {'u': 'initial speed %g m s^-1', 'v': 'final speed %g m s^-1', 'a': 'acceleration %g m s^-2', 't': 'time %g s'}
    want = [k_ for k_ in 'svt' if k_ not in known][:2]
    return Q(M3, 'SUVAT equations', 'easy', 'A particle moves in a straight line with constant acceleration. Given ' + ', '.join(desc[k_] % vals[k_] for k_ in known) + ', find ' + ' and '.join({'s': 'the displacement', 'v': 'the final speed', 't': 'the time taken'}[k_] for k_ in want) + '.',
             scheme=[['M1', 'selects suitable suvat equations: ' + '; '.join(SUV[(k_, known)] % tuple(('(%g)' if vals[c_] < 0 else '%g') % vals[c_] for c_ in SUVA[(k_, known)]) for k_ in want)]] + [['A1', '%s = %s' % (k_, num(vals[k_], 3))] for k_ in want], style='skill')

def suvat_two(rng):
    u1 = R(rng, 0, 10); a1 = rng.choice([1, 2, 3, 1.5]); u2 = R(rng, 5, 20); gap = R(rng, 20, 200)
    # car A from rest with acc a1 passes point; car B constant u2 starting ahead by gap: when A catches B
    T_ = (u2 + math.sqrt(u2 * u2 + 2 * a1 * gap)) / a1
    return Q(M3, 'Two particles', 'exam', 'Car A starts from rest at point P and accelerates uniformly at %g m s^-2. At the same instant, car B passes a point %d m ahead of P, moving in the same direction at a constant %d m s^-1.\nFind the time taken for A to catch B and the distance A has travelled by then.' % (a1, gap, u2),
             scheme=[['M1', 's_A = %s t^2' % F(nsimplify(a1 / 2))], ['M1', 's_B = %d + %dt' % (gap, u2)], ['M1', 'solves %s t^2 - %dt - %d = 0' % (F(nsimplify(a1 / 2)), u2, gap)], ['A1', 't = %s s' % n3(T_)], ['A1', '%s m' % n3(0.5 * a1 * T_ * T_)]])

def vert(rng):
    u_ = R(rng, 5, 30); h = R(rng, 0, 40)
    T_ = (u_ + math.sqrt(u_ * u_ + 2 * g * h)) / g; H = u_ * u_ / (2 * g)
    return Q(M3, 'Vertical motion under gravity', 'hard', 'A ball is projected vertically upwards at %d m s^-1 from %s. Take g = 9.8 m s^-2.' % (u_, 'a point %d m above the ground' % h if h else 'ground level'), parts=[
        ('Find the greatest height of the ball above the ground.', [['M1', '0 = %d^2 - 2(9.8)s' % u_], ['A1', n3(H + h) + ' m']]),
        ('Find the time taken for the ball to reach the ground.', [['M1', '-%d = %dt - 4.9t^2' % (h, u_)], ['M1', 'solves 4.9t^2 - %dt - %d = 0: t = (%d + sqrt(%d^2 + 19.6 x %d))/9.8' % (u_, h, u_, u_, h)], ['A1', n3(T_) + ' s']]),
        ('Find the speed of the ball as it hits the ground.', [['M1', 'v^2 = %d^2 + 2(9.8)(%d)' % (u_, h)], ['A1', n3(math.sqrt(u_ * u_ + 2 * g * h)) + ' m s^-1']]),
        ('State one modelling assumption.', [['B1', 'ball is a particle; no air resistance']])])

def suvat_nth(rng):
    u_ = R(rng, 1, 10); a = rng.choice([1, 2, 3, 4]); n_ = R(rng, 3, 10)
    sn = u_ * n_ + 0.5 * a * n_ * n_ - (u_ * (n_ - 1) + 0.5 * a * (n_ - 1) ** 2)
    return Q(M3, 'SUVAT equations', 'exam', 'A particle moves in a straight line with constant acceleration. It travels %s m in the %dth second and %s m in the %dth second.\nFind its initial speed and acceleration.' % (num(sn, 4), n_, num(sn + a, 4), n_ + 1),
             scheme=[['M1', 'distance in nth second = s(n) - s(n - 1) = u + (2n - 1)a/2'], ['M1', 'u + %sa = %s and u + %sa = %s' % (F(Rational(2 * n_ - 1, 2)), num(sn, 4), F(Rational(2 * n_ + 1, 2)), num(sn + a, 4))], ['A1', 'a = %d m s^-2' % a], ['A1', 'u = %d m s^-1' % u_]])

# ---------- 3.7.3 Calculus kinematics ----------
M4 = '3.7.3 Calculus in kinematics'
def calc_v(rng):
    a, b, c = R(rng, 1, 3), R(rng, -12, 12), R(rng, -20, 20)
    v = a * t ** 2 + b * t + c if rng.random() < 0.5 else (3 * a * t ** 2 - 2 * b * t + c)
    rts = [s_ for s_ in solve(v, t) if s_.is_real and s_ > 0]
    T_ = R(rng, 1, 6)
    acc = diff(v, t)
    disp = integrate(v, (t, 0, T_))
    return Q(M4, 'Variable acceleration', 'standard', 'A particle P moves along a straight line. At time t seconds its velocity is v m s^-1, where\nv = %s, t >= 0' % F(v), parts=[
        ('Find the acceleration of P when t = %d.' % T_, [['M1', 'dv/dt = %s' % F(acc)], ['A1', F(acc.subs(t, T_)) + ' m s^-2']]),
        ('Find the displacement of P from its starting point when t = %d.' % T_, [['M1', 'integrates: [%s] from 0 to %d' % (F(integrate(v, t)), T_)], ['A1', F(disp) + ' m']]),
        ('Find the values of t for which P is at instantaneous rest.' if rts else 'Show that P is never at rest.', [['M1', 'v = 0: %s = 0' % F(v)], ['A1', ', '.join('t = ' + F(r_) for r_ in rts) if rts else 'no positive roots (discriminant %s), so v is never 0 for t >= 0' % F(Poly(v, t).discriminant()) if Poly(v, t).discriminant() < 0 else 'both roots are negative, so v is never 0 for t >= 0']])])

def calc_dist(rng):
    r1 = R(rng, 1, 4); r2 = r1 + R(rng, 1, 4); T_ = r2 + R(rng, 1, 3)
    v = expand(3 * (t - r1) * (t - r2))
    if v.subs(t, 0) == 0: return None
    d = abs(integrate(v, (t, 0, r1))) + abs(integrate(v, (t, r1, r2))) + abs(integrate(v, (t, r2, T_)))
    return Q(M4, 'Variable acceleration', 'exam', 'A particle moves along a straight line with velocity v = %s m s^-1 at time t s.\nFind the total distance travelled in the first %d seconds.' % (F(v), T_),
             scheme=[['M1', 'v = 0 at t = %d and t = %d' % (r1, r2)], ['M1', 'integrates: s = %s' % F(integrate(v, t))], ['M1', 'separate intervals 0-%d, %d-%d, %d-%d' % (r1, r1, r2, r2, T_)], ['A1', F(d) + ' m']])

def calc_vec(rng):
    a, b, c = R(rng, 1, 4), R(rng, 1, 6), R(rng, -5, 5, (0,))
    rx = a * t ** 2 - b * t; ry = c * t + R(rng, 1, 5)
    T_ = R(rng, 1, 4)
    vx, vy = diff(rx, t), diff(ry, t)
    sp = sqrt(vx.subs(t, T_) ** 2 + vy.subs(t, T_) ** 2)
    return Q(M4, 'Calculus with vectors', 'hard', 'A particle moves in a plane so that its position vector at time t seconds is\nr = (%s)i + (%s)j m' % (F(rx), F(ry)), parts=[
        ('Find the velocity of the particle at time t.', [['M1', 'v = dr/dt: differentiates each component, d/dt(%s) = %s' % (F(rx), F(vx))], ['A1', 'v = (%s)i %s j' % (F(vx), ('+ ' + F(vy)) if vy > 0 else ('- ' + F(-vy)))]]),
        ('Find the speed when t = %d.' % T_, [['M1', 'speed = sqrt((%s)^2 + (%s)^2)' % (F(vx.subs(t, T_)), F(vy.subs(t, T_)))], ['A1', F(sp) + ' m s^-1']]),
        ('Find the time at which the particle is moving parallel to j.', [['M1', 'i-component of v = 0: %s = 0' % F(vx)], ['A1', 't = ' + F(Rational(b, 2 * a))]])])

def calc_acc(rng):
    a, b = R(rng, 1, 6), R(rng, 1, 4); u_ = R(rng, 0, 10)
    acc = a - b * t
    v = u_ + integrate(acc, (t, 0, t))
    tm = Rational(a, b)
    return Q(M4, 'Variable acceleration', 'hard', 'A particle starts from the origin with velocity %d m s^-1 and moves along a straight line with acceleration (%s) m s^-2 at time t s.' % (u_, F(acc)), parts=[
        ('Find an expression for the velocity at time t.', [['M1', 'integrates: v = %d + ∫ (%s) dt, with v = %d at t = 0' % (u_, F(acc), u_)], ['A1', 'v = ' + F(v)]]),
        ('Find the maximum velocity.', [['M1', 'a = 0 at t = ' + F(tm)], ['A1', F(v.subs(t, tm)) + ' m s^-1']])])

# ---------- 3.7.4 Projectiles ----------
M5 = '3.7.4 Projectiles'
def proj(rng):
    U = R(rng, 10, 40); al = rng.choice([20, 25, 30, 35, 40, 45, 50, 60]); h = rng.choice([0, 0, R(rng, 2, 30)])
    ux = U * math.cos(math.radians(al)); uy = U * math.sin(math.radians(al))
    T_ = (uy + math.sqrt(uy * uy + 2 * g * h)) / g
    H = uy * uy / (2 * g)
    return Q(M5, 'Projectile motion', 'hard' if h else 'standard', 'A particle is projected from a point %s with speed %d m s^-1 at an angle of %d degrees above the horizontal. Take g = 9.8.' % ('O on horizontal ground' if not h else '%d m above horizontal ground' % h, U, al), parts=[
        ('Find the greatest height above %s.' % ('the ground' if not h else 'the point of projection'), [['M1', 'vertical: 0 = (%d sin %d)^2 - 2gs' % (U, al)], ['A1', n3(H) + ' m']]),
        ('Find the time of flight.', [['M1', 'vertical: %s = %d sin %d t - 4.9t^2' % ('0' if not h else '-%d' % h, U, al)], ['A1', n3(T_) + ' s']]),
        ('Find the horizontal distance travelled.', [['M1', '%d cos %d x t' % (U, al)], ['A1', n3(ux * T_) + ' m']])])

def proj_speed(rng):
    U = R(rng, 10, 30); al = rng.choice([30, 40, 45, 50, 60]); t1 = rng.choice([0.5, 1, 1.5, 2])
    ux = U * math.cos(math.radians(al)); uy = U * math.sin(math.radians(al)); vy = uy - g * t1
    sp = math.hypot(ux, vy); ang = math.degrees(math.atan2(abs(vy), ux))
    return Q(M5, 'Projectile motion', 'exam', 'A ball is projected with speed %d m s^-1 at %d degrees above the horizontal. Find the speed of the ball and its direction of motion %g s after projection.' % (U, al, t1),
             scheme=[['B1', 'horizontal component %d cos %d = %s' % (U, al, n3(ux))], ['M1', 'vertical: %d sin %d - 9.8(%g) = %s' % (U, al, t1, n3(vy))], ['A1', 'speed %s m s^-1' % n3(sp)], ['A1', '%s degrees %s the horizontal' % (n3(ang), 'above' if vy > 0 else 'below')]])

def proj_tri(rng):
    U = R(rng, 10, 40); kk = rng.choice([(3, 4, 5), (4, 3, 5), (5, 12, 13), (12, 5, 13), (7, 24, 25)])
    tan_ = Rational(kk[1], kk[0])
    ux = U * Rational(kk[0], kk[2]); uy = U * Rational(kk[1], kk[2])
    T_ = 2 * float(uy) / g
    return Q(M5, 'Projectile motion', 'exam', 'A particle is projected from a point on horizontal ground with speed %d m s^-1 at angle alpha above the horizontal, where tan alpha = %s.' % (U, F(tan_)), parts=[
        ('Find the time for which the particle is in the air.', [['B1', 'sin alpha = %s, cos alpha = %s' % (F(Rational(kk[1], kk[2])), F(Rational(kk[0], kk[2])))], ['M1', '0 = %s t - 4.9t^2' % F(uy)], ['A1', n3(T_) + ' s']]),
        ('Find the range.', [['M1', 'horizontal distance = %s x %s' % (F(ux), n3(T_))], ['A1', n3(float(ux) * T_) + ' m']]),
        ('Find the length of time for which the particle is at least %d m above the ground.' % max(1, int(float(uy) ** 2 / (2 * g) / 2)), [['M1', 'solves %d = %s t - 4.9t^2' % (max(1, int(float(uy) ** 2 / (2 * g) / 2)), F(uy))], ['A1', n3(math.sqrt(float(uy) ** 2 - 2 * g * max(1, int(float(uy) ** 2 / (2 * g) / 2))) * 2 / g) + ' s']])])

def proj_vec(rng):
    ux, uy = R(rng, 2, 12), R(rng, 5, 20); T_ = R(rng, 1, 3)
    vy = uy - g * T_
    return Q(M5, 'Projectiles with vectors', 'hard', 'A particle is projected from the origin with velocity %s m s^-1, where i is horizontal and j is vertically upwards. Take g = 9.8.' % V([ux, uy]), parts=[
        ('Find the position vector of the particle after %d s.' % T_, [['M1', 'r = ut + 1/2 g t^2'], ['A1', '(%si %s %sj) m' % (n3(ux * T_), '+' if uy * T_ >= 4.9 * T_ * T_ else '-', n3(abs(uy * T_ - 4.9 * T_ * T_)))]]),
        ('Find its velocity at this time.', [['A1', '(%di %sj) m s^-1' % (ux, ('+ ' + n3(vy)) if vy >= 0 else ('- ' + n3(-vy)))]])])

# ---------- 3.8.0 Newton's first law ----------
M6 = "3.8.0 Newton's first law"
def equil(rng):
    a1 = rng.choice([30, 40, 45, 50, 60]); a2 = rng.choice([30, 35, 40, 45, 55, 60]); W_ = R(rng, 5, 50)
    # two strings at angles a1, a2 to the vertical supporting weight W
    s1, s2 = math.sin(math.radians(a1)), math.sin(math.radians(a2)); c1, c2 = math.cos(math.radians(a1)), math.cos(math.radians(a2))
    T2 = W_ * s1 / (s1 * c2 + s2 * c1); T1 = T2 * s2 / s1
    return Q(M6, 'Equilibrium', 'hard', 'A particle of weight %d N hangs in equilibrium, held by two light strings. One string makes an angle of %d degrees with the vertical and the other makes an angle of %d degrees with the vertical, on the other side.\nFind the tension in each string.' % (W_, a1, a2),
             scheme=[['M1', 'resolves horizontally: T_1 sin %d = T_2 sin %d' % (a1, a2)], ['M1', 'resolves vertically: T_1 cos %d + T_2 cos %d = %d' % (a1, a2, W_)], ['M1', 'solves: substitutes T_1 = T_2 sin %d/sin %d into the vertical equation' % (a2, a1)], ['A1', 'T_1 = %s N' % n3(T1)], ['A1', 'T_2 = %s N' % n3(T2)]])

def const_vel(rng):
    F1 = [R(rng, -10, 10), R(rng, -10, 10)]; F2 = [R(rng, -10, 10), R(rng, -10, 10)]
    F3 = [-F1[0] - F2[0], -F1[1] - F2[1]]
    return Q(M6, 'Constant velocity', 'easy', 'A particle moves with constant velocity under the action of three forces %s N, %s N and F N.\nFind F and its magnitude.' % (V(F1), V(F2)),
             scheme=[['M1', 'resultant is zero (Newton\'s first law)'], ['A1', 'F = %s' % V(F3)], ['A1', '|F| = %s N' % F(sqrt(F3[0] ** 2 + F3[1] ** 2))]], style='skill')

def first_law_words(rng):
    words = rng.choice([('A car travels at a constant velocity along a straight horizontal road. Explain what this tells you about the forces acting on the car.', 'so the driving force is equal to the total resistance (and the normal reaction is equal to the weight)'),
                        ('A lift moves upwards at a constant speed. Compare the tension in the cable with the weight of the lift.', 'so the tension in the cable is equal to the weight of the lift')])
    return Q(M6, 'Constant velocity', 'easy', words[0],
             scheme=[['B1', 'the resultant force is zero (Newton\'s first law), because the velocity is constant'], ['B1', words[1]]], style='skill')

# ---------- 3.8.1 Newton's second law ----------
M7 = "3.8.1 Newton's second law"
def f_ma(rng):
    m = R(rng, 2, 2000); a = rng.choice([0.5, 1, 1.5, 2, 2.5, 3, 0.2, 0.8]); Rr = R(rng, 10, 900)
    D = m * a + Rr
    return Q(M7, 'F = ma', 'easy', ('A car of mass %d kg moves along a straight horizontal road. The resistance to motion is %d N and the car accelerates at %g m s^-2.\nFind the driving force.' if m >= 600 else 'A crate of mass %d kg is pulled along a straight horizontal track by a horizontal cable. The resistance to motion is %d N and the crate accelerates at %g m s^-2.\nFind the tension in the cable.') % (m, Rr, a), scheme=[['M1', ('D' if m >= 600 else 'T') + ' - %d = %d x %g' % (Rr, m, a)], ['A1', '%s N' % num(D, 4)]], style='skill')

def lift(rng):
    m = R(rng, 300, 1200); p = R(rng, 40, 100); a = rng.choice([0.5, 1, 1.5, 2, 0.8]); dirn = rng.choice(['upwards', 'downwards'])
    sgn_ = 1 if dirn == 'upwards' else -1
    T_ = (m + p) * (g + sgn_ * a); Rn = p * (g + sgn_ * a)
    return Q(M7, 'Lifts', 'standard', 'A lift of mass %d kg carries a person of mass %d kg. The lift accelerates %s at %g m s^-2. Take g = 9.8.' % (m, p, dirn, a), parts=[
        ('Find the tension in the lift cable.', [['M1', 'T - %dg = %d(%s%g)' % (m + p, m + p, '' if sgn_ > 0 else '-', a)], ['A1', n3(T_) + ' N']]),
        ('Find the force exerted by the floor on the person.', [['M1', 'R - %dg = %d(%s%g)' % (p, p, '' if sgn_ > 0 else '-', a)], ['A1', n3(Rn) + ' N']])])

def f_vec(rng):
    m = R(rng, 2, 8); Fv = [R(rng, -12, 12, (0,)), R(rng, -12, 12, (0,))]; u_ = [R(rng, -5, 5), R(rng, -5, 5)]; T_ = R(rng, 2, 6)
    a = [Rational(c, m) for c in Fv]; v = [u_[i] + a[i] * T_ for i in range(2)]
    return Q(M7, 'Forces as vectors', 'hard', 'A particle of mass %d kg moves under a single force %s N. At t = 0 its velocity is %s m s^-1.' % (m, V(Fv), V(u_)), parts=[
        ('Find the acceleration.', [['M1', 'a = F/m'], ['A1', '(%s i %s j) m s^-2' % (F(a[0]), ('+ ' + F(a[1])) if a[1] > 0 else ('- ' + F(-a[1])))]]),
        ('Find the speed of the particle when t = %d.' % T_, [['M1', 'v = u + at'], ['A1', F(sqrt(v[0] ** 2 + v[1] ** 2)) + ' m s^-1']])])

def brake(rng):
    m = R(rng, 800, 2000); u_ = R(rng, 10, 30); d = R(rng, 20, 100)
    a = u_ * u_ / (2 * d); Fb = m * a
    return Q(M7, 'F = ma', 'standard', 'A car of mass %d kg travelling at %d m s^-1 brakes and comes to rest in %d m. Assuming a constant braking force, find the braking force.' % (m, u_, d),
             scheme=[['M1', '0 = %d^2 - 2a(%d)' % (u_, d)], ['A1', 'a = %s m s^-2' % n3(a)], ['A1', '%s N' % n3(Fb)]])

# ---------- 3.8.2 Weight and gravity ----------
M8 = '3.8.2 Weight and gravity'
def weight(rng):
    m = R(rng, 1, 100); gm = rng.choice([('the Moon', 1.6), ('Mars', 3.7), ('Jupiter', 24.8)])
    return Q(M8, 'Weight', 'easy', 'A rock has mass %d kg. Find its weight on Earth (g = 9.8) and on %s (g = %g), and explain the difference between mass and weight.' % (m, gm[0], gm[1]),
             scheme=[['B1', '%s N (or %s N)' % (num(m * g, 2), num(m * g, 3))], ['B1', '%s N' % num(m * gm[1], 4)], ['B1', 'mass is the amount of matter (kg); weight is the gravitational force (N)']], style='skill')

def drop(rng):
    h = R(rng, 5, 100); m = R(rng, 1, 10); Rr = rng.choice([0, R(rng, 1, 5)])
    a = g - Rr / m
    if a <= 0: return None
    T_ = math.sqrt(2 * h / a); v = a * T_
    return Q(M8, 'Gravity and resistance', 'standard', 'A stone of mass %d kg is dropped from rest from a height of %d m. %s' % (m, h, 'Air resistance is negligible.' if not Rr else 'It experiences a constant air resistance of %d N.' % Rr), parts=[
        ('Find the acceleration of the stone.', [['M1', '%dg - %d = %da' % (m, Rr, m)] if Rr else ['M1', 'only weight acts: a = g'], ['A1', n3(a) + ' m s^-2']]),
        ('Find the time taken to reach the ground and the speed with which it hits the ground.', [['M1', 's = 1/2 at^2'], ['A1', 't = %s s' % n3(T_)], ['A1', 'v = %s m s^-1' % n3(v)]])])

def g_value(rng):
    return Q(M8, 'Gravity and resistance', 'easy', 'Explain why answers that use g = 9.8 m s^-2 are usually given to 2 or 3 significant figures, and state one assumption made when modelling an object falling under gravity.',
             scheme=[['B1', 'g is given to 2 s.f. (it varies slightly over the Earth)'], ['B1', 'e.g. no air resistance, object is a particle, g constant']], style='skill')

# ---------- 3.8.3 Connected particles ----------
M9 = '3.8.3 Connected particles'
def pulley(rng):
    m1, m2 = sorted(rng.sample(range(1, 12), 2), reverse=True)
    a = (m1 - m2) * g / (m1 + m2); T_ = m2 * (g + a)
    h = R(rng, 1, 3)
    v = math.sqrt(2 * a * h)
    return Q(M9, 'Pulleys', 'standard', 'Particles A of mass %d kg and B of mass %d kg are attached to the ends of a light inextensible string which passes over a smooth fixed pulley. The system is released from rest with the string taut and A %d m above the ground.' % (m1, m2, h), parts=[
        ('Find the acceleration of the particles and the tension in the string.', [['M1', 'A: %dg - T = %da' % (m1, m1)], ['M1', 'B: T - %dg = %da' % (m2, m2)], ['A1', 'a = %s m s^-2' % n3(a)], ['A1', 'T = %s N' % n3(T_)]]),
        ('Find the speed of A as it hits the ground.', [['M1', 'v^2 = 2a(%d)' % h], ['A1', n3(v) + ' m s^-1']]),
        ('State where the assumption that the string is inextensible is used.', [['B1', 'the particles have the same acceleration']])])

def table_pulley(rng):
    m1, m2 = R(rng, 1, 10), R(rng, 1, 10); mu = rng.choice([0, 0, 0.2, 0.3, 0.4, 0.5])
    a = (m2 * g - mu * m1 * g) / (m1 + m2)
    if a <= 0: return None
    T_ = m1 * a + mu * m1 * g
    return Q(M9, 'Pulleys', 'hard', 'A particle P of mass %d kg rests on a %s horizontal table. It is attached by a light inextensible string, passing over a smooth pulley at the edge of the table, to a particle Q of mass %d kg hanging freely.%s The system is released from rest.\nFind the acceleration of the system and the tension in the string.' % (m1, 'smooth' if mu == 0 else 'rough', m2, '' if mu == 0 else ' The coefficient of friction between P and the table is %g.' % mu),
             scheme=([['B1', 'friction = %g x %dg' % (mu, m1)]] if mu else []) + [['M1', 'P: T %s= %da' % ('- %s ' % n3(mu * m1 * g) if mu else '', m1)], ['M1', 'Q: %dg - T = %da' % (m2, m2)], ['A1', 'a = %s m s^-2' % n3(a)], ['A1', 'T = %s N' % n3(T_)]])

def tow(rng):
    m1, m2 = R(rng, 800, 1600), R(rng, 200, 800); R1, R2 = R(rng, 100, 500), R(rng, 50, 300); D = R(rng, 2000, 5000)
    a = (D - R1 - R2) / (m1 + m2)
    if a <= 0: return None
    T_ = m2 * a + R2
    return Q(M9, 'Towing', 'standard', 'A car of mass %d kg tows a trailer of mass %d kg along a straight horizontal road using a light rigid tow bar. The resistances to motion are %d N on the car and %d N on the trailer. The driving force is %d N.' % (m1, m2, R1, R2, D), parts=[
        ('Find the acceleration.', [['M1', 'whole system: %d - %d - %d = %da' % (D, R1, R2, m1 + m2)], ['A1', n3(a) + ' m s^-2']]),
        ('Find the tension in the tow bar.', [['M1', 'trailer: T - %d = %da' % (R2, m2)], ['A1', n3(T_) + ' N']])])

# ---------- 3.8.4 Resultant forces ----------
M10 = '3.8.4 Resultant forces'
def resultant(rng):
    Fs = [(R(rng, 2, 20), rng.choice([0, 30, 45, 60, 90, 120, 150, 180, 210, 270])) for _ in range(3)]
    X = sum(f * math.cos(math.radians(a)) for f, a in Fs); Y = sum(f * math.sin(math.radians(a)) for f, a in Fs)
    if abs(X) < 0.5 and abs(Y) < 0.5: return None
    return Q(M10, 'Resolving forces', 'hard', 'Three forces act on a particle: %s. The angles are measured anticlockwise from the positive x-direction.\nFind the magnitude and direction of the resultant force.' % '; '.join('%d N at %d degrees' % fa for fa in Fs),
             scheme=[['M1', 'resolves: x-component %s' % n3(X)], ['M1', 'y-component %s' % n3(Y)], ['A1', 'magnitude %s N' % n3(math.hypot(X, Y))], ['A1', 'direction %s degrees anticlockwise from the x-axis' % n3(math.degrees(math.atan2(Y, X)) % 360)]])

def resultant_vec(rng):
    F1 = [R(rng, -10, 10), R(rng, -10, 10)]; F2 = [symbols('p') * 1, R(rng, -10, 10)]
    p_ = R(rng, -8, 8); Rv = [F1[0] + p_, F1[1] + F2[1]]
    if Rv[0] == 0: return None
    m = Rational(Rv[1], Rv[0])
    tgt = rng.choice(['parallel to i', 'parallel to (i + j)', 'parallel to (i - j)'])
    if tgt == 'parallel to i': Rv = [F1[0] + p_, 0]; F2[1] = -F1[1]
    elif tgt == 'parallel to (i + j)': F2[1] = F1[0] + p_ - F1[1]
    else: F2[1] = -(F1[0] + p_) - F1[1]
    return Q(M10, 'Resultants as vectors', 'standard', 'Two forces, %s N and (pi %s j) N, act on a particle. Their resultant is %s.\nFind the value of p.' % (V(F1), ('+ ' + str(F2[1])) if F2[1] >= 0 else ('- ' + str(-F2[1])), tgt) if tgt != 'parallel to i' else
             'Two forces, %s N and (pi %s j) N, act on a particle. Their resultant has magnitude %d N and acts parallel to i, in the positive direction.\nFind the value of p.' % (V(F1), ('+ ' + str(F2[1])) if F2[1] >= 0 else ('- ' + str(-F2[1])), abs(F1[0] + p_)),
             scheme=[['M1', 'resultant = (%d + p)i + (%d)j' % (F1[0], F1[1] + F2[1])], ['M1', {'parallel to i': 'j-component is 0 and |%d + p| = %d' % (F1[0], abs(F1[0] + p_)), 'parallel to (i + j)': 'i- and j-components equal: %d + p = %d' % (F1[0], F1[1] + F2[1]), 'parallel to (i - j)': 'i-component = -(j-component): %d + p = %d' % (F1[0], -(F1[1] + F2[1]))}[tgt]], ['A1', 'p = %d' % p_]]) if (tgt != 'parallel to i' or F1[0] + p_ > 0) else None

def incline_smooth(rng):
    m = R(rng, 1, 20); al = rng.choice([10, 15, 20, 25, 30, 35, 40]); d = R(rng, 2, 10)
    a = g * math.sin(math.radians(al)); v = math.sqrt(2 * a * d)
    return Q(M10, 'Inclined planes', 'standard', 'A particle of mass %d kg slides down a smooth plane inclined at %d degrees to the horizontal, starting from rest.' % (m, al), parts=[
        ('Find the acceleration of the particle and the normal reaction.', [['M1', 'resolves parallel: %dg sin %d = %da' % (m, al, m)], ['A1', 'a = %s m s^-2' % n3(a)], ['A1', 'R = %dg cos %d = %s N' % (m, al, n3(m * g * math.cos(math.radians(al))))]]),
        ('Find its speed after it has moved %d m.' % d, [['M1', 'v^2 = 2as'], ['A1', n3(v) + ' m s^-1']])])

# ---------- 3.8.5 Friction ----------
M11 = '3.8.5 Friction'
def fric_horiz(rng):
    m = R(rng, 2, 20); P = R(rng, 20, 120); ang = rng.choice([0, 20, 30, 40]); mu = rng.choice([0.1, 0.2, 0.25, 0.3, 0.4, 0.5])
    Rn = m * g - P * math.sin(math.radians(ang)); Fr = mu * Rn
    a = (P * math.cos(math.radians(ang)) - Fr) / m
    if a <= 0 or Rn <= 0: return None
    return Q(M11, 'Friction on horizontal surfaces', 'hard' if ang else 'standard', 'A box of mass %d kg is pulled along rough horizontal ground by a rope %s, with tension %d N. The coefficient of friction is %g.\nFind the acceleration of the box.' % (m, 'which is horizontal' if not ang else 'inclined at %d degrees above the horizontal' % ang, P, mu),
             scheme=[['M1', 'R = %dg%s = %s' % (m, '' if not ang else ' - %d sin %d' % (P, ang), n3(Rn))], ['M1', 'F = %gR = %s' % (mu, n3(Fr))], ['M1', '%s - F = %da' % (('%d' % P) if not ang else '%d cos %d' % (P, ang), m)], ['A1', 'a = %s m s^-2' % n3(a)]])

def fric_incline(rng):
    m = R(rng, 1, 15); al = rng.choice([15, 20, 25, 30, 35, 40]); mu = rng.choice([0.1, 0.2, 0.25, 0.3, 0.4])
    s, c = math.sin(math.radians(al)), math.cos(math.radians(al))
    a = g * (s - mu * c)
    if a <= 0: return None
    d = R(rng, 2, 10)
    return Q(M11, 'Friction on inclined planes', 'exam', 'A particle of mass %d kg is released from rest on a rough plane inclined at %d degrees to the horizontal. The coefficient of friction between the particle and the plane is %g.' % (m, al, mu), parts=[
        ('Find the acceleration of the particle down the plane.', [['M1', 'R = %dg cos %d' % (m, al)], ['M1', '%dg sin %d - %gR = %da' % (m, al, mu, m)], ['A1', 'a = %s m s^-2' % n3(a)]]),
        ('Find the time taken to travel %d m down the plane.' % d, [['M1', 's = 1/2 at^2'], ['A1', n3(math.sqrt(2 * d / a)) + ' s']])])

def fric_limit(rng):
    m = R(rng, 2, 20); al = rng.choice([10, 15, 20, 25, 30]); mu = rng.choice([0.3, 0.4, 0.5, 0.6, 0.7, 0.8])
    s, c = math.sin(math.radians(al)), math.cos(math.radians(al))
    P = m * g * (s + mu * c)
    return Q(M11, 'Limiting friction', 'exam', 'A box of mass %d kg rests on a rough plane inclined at %d degrees to the horizontal. The coefficient of friction is %g. A force of P N, acting up the line of greatest slope, is applied, and the box is on the point of moving up the plane.\nFind P.' % (m, al, mu),
             scheme=[['M1', 'R = %dg cos %d' % (m, al)], ['B1', 'friction acts down the plane, F = %gR' % mu], ['M1', 'P = %dg sin %d + F' % (m, al)], ['A1', 'P = %s N' % n3(P)]])

def fric_mu(rng):
    m = R(rng, 2, 20); u_ = R(rng, 3, 15); d = R(rng, 5, 40)
    a = u_ * u_ / (2 * d); mu = a / g
    return Q(M11, 'Friction on horizontal surfaces', 'standard', 'A puck of mass %d kg is projected across rough horizontal ice at %d m s^-1 and comes to rest after travelling %d m.\nFind the coefficient of friction.' % (m, u_, d),
             scheme=[['M1', 'deceleration from v^2 = u^2 + 2as: %s' % n3(a)], ['M1', 'mu(%dg) = %d x a' % (m, m)], ['A1', 'mu = %s' % n2(mu)]])

# ---------- 3.9.0 Moments ----------
M12 = '3.9.0 Moments'
def beam_supports(rng):
    L = R(rng, 4, 12); W_ = R(rng, 50, 300); mass_pos = R(rng, 1, L - 1); m2 = R(rng, 20, 200)
    # uniform beam AB length L, supports at A and B, extra load at distance from A
    RB = (W_ * L / 2 + m2 * mass_pos) / L; RA = W_ + m2 - RB
    return Q(M12, 'Beams in equilibrium', 'standard', 'A uniform beam AB of length %d m and weight %d N rests horizontally on supports at A and B. A load of weight %d N is placed on the beam %d m from A.\nFind the reaction at each support.' % (L, W_, m2, mass_pos),
             scheme=[['M1', 'moments about A: %d R_B = %d(%s) + %d(%d)' % (L, W_, F(Rational(L, 2)), m2, mass_pos)], ['A1', 'R_B = %s N' % n3(RB)], ['M1', 'resolves vertically: R_A + R_B = %d + %d' % (W_, m2)], ['A1', 'R_A = %s N' % n3(RA)]])

def beam_tilt(rng):
    L = R(rng, 4, 10); W_ = R(rng, 50, 200); c = R(rng, 1, L // 2); d = R(rng, L // 2 + 1, L - 1)
    # supports at C (c from A) and D (d from A); load at end B; on point of tilting about D: R_C = 0
    X = W_ * (d - Rational(L, 2)) / (L - d) if L != d else None
    return Q(M12, 'Tilting', 'exam', 'A uniform plank AB of length %d m and weight %d N rests horizontally on two supports at C and D, where AC = %d m and AD = %d m. A load of weight X N is placed at B, and the plank is on the point of tilting about D.\nFind X.' % (L, W_, c, d),
             scheme=[['B1', 'on the point of tilting about D, so the reaction at C is 0'], ['M1', 'moments about D: %d x %s = X x %d' % (W_, F(d - Rational(L, 2)), L - d)], ['A1', 'X = %s' % n3(X)]]) if d > Rational(L, 2) and X else None

def beam_nonuni(rng):
    L = R(rng, 4, 10); W_ = R(rng, 50, 300); RA, RB = None, None
    G = Rational(R(rng, 1, 2 * L - 1), 2)
    RB = W_ * G / L; RA = W_ - RB
    return Q(M12, 'Non-uniform beams', 'hard', 'A non-uniform rod AB of length %d m and weight %d N rests horizontally on supports at A and B. The reaction at B is %s N.\nFind the distance of the centre of mass from A, and the reaction at A.' % (L, W_, n3(RB)),
             scheme=[['M1', 'moments about A: %d x %s = %d x d' % (L, n3(RB), W_)], ['A1', 'd = %s m' % F(G)], ['A1', 'R_A = %s N' % n3(RA)]])

def ladder(rng):
    L = R(rng, 3, 8); W_ = R(rng, 100, 400); al = rng.choice([50, 55, 60, 65, 70, 75])
    # uniform ladder rough ground smooth wall, limiting: mu = (W/2 cot? ) S = W L/2 cos / (L sin) = W/(2 tan al)
    S = W_ / (2 * math.tan(math.radians(al))); mu = S / W_
    return Q(M12, 'Ladders', 'exam', 'A uniform ladder of length %d m and weight %d N rests with its foot on rough horizontal ground and its top against a smooth vertical wall. The ladder makes an angle of %d degrees with the ground and is in limiting equilibrium.\nFind the coefficient of friction between the ladder and the ground.' % (L, W_, al),
             scheme=[['M1', 'R = %d (resolving vertically)' % W_], ['M1', 'moments about the foot: S x %d sin %d = %d x %s cos %d' % (L, al, W_, F(Rational(L, 2)), al)], ['A1', 'S = %s N' % n3(S)], ['M1', 'F = S = mu R'], ['A1', 'mu = %s' % n3(mu)]])

def moment_simple(rng):
    Fs = [(R(rng, 2, 20), R(rng, 1, 5), rng.choice(['clockwise', 'anticlockwise'])) for _ in range(3)]
    net = sum(f * d * (1 if s == 'clockwise' else -1) for f, d, s in Fs)
    if net == 0: return None
    return Q(M12, 'Moments', 'easy', 'Three forces act on a light rod pivoted at P: %s.\nFind the resultant moment about P.' % '; '.join('%d N at %d m, turning %s' % fds for fds in Fs),
             scheme=[['M1', 'force x perpendicular distance, clockwise positive: ' + ' '.join(('%s %d x %d' % ('+' if s == 'clockwise' else '-', f, d)) for f, d, s in Fs).lstrip('+ ')], ['A1', '%d N m %s' % (abs(net), 'clockwise' if net > 0 else 'anticlockwise')]], style='skill')

def equil_slope(rng):
    m = R(rng, 1, 20); al = rng.choice([15, 20, 25, 30, 35, 40, 45])
    kind = rng.choice(['horizontal', 'parallel'])
    if kind == 'parallel':
        P = m * g * math.sin(math.radians(al)); Rn = m * g * math.cos(math.radians(al))
    else:
        P = m * g * math.tan(math.radians(al)); Rn = m * g / math.cos(math.radians(al))
    return Q(M6, 'Equilibrium', 'standard', 'A particle of mass %d kg is held in equilibrium on a smooth plane inclined at %d degrees to the horizontal by a force P N acting %s.\nFind P and the normal reaction.' % (m, al, 'up the line of greatest slope' if kind == 'parallel' else 'horizontally'),
             scheme=[['M1', ('parallel to the plane: P = %dg sin %d; perpendicular: R = %dg cos %d' % (m, al, m, al)) if kind == 'parallel' else ('parallel to the plane: P cos %d = %dg sin %d; vertically: R cos %d = %dg' % (al, m, al, al, m))], ['A1', 'P = %s N' % n3(P)], ['A1', 'R = %s N' % n3(Rn)]])

def equil_vec(rng):
    F1 = [R(rng, -9, 9), R(rng, -9, 9)]; a, b = R(rng, -9, 9, (0,)), R(rng, -9, 9, (0,))
    F3 = [-(F1[0] + a), -(F1[1] + b)]
    return Q(M6, 'Equilibrium', 'standard', 'A particle is in equilibrium under the forces %s N, (ai %s j) N and (%di + bj) N.\nFind the values of a and b.' % (V(F1), ('+ %d' % b) if b > 0 else ('- %d' % -b), F3[0]),
             scheme=[['M1', 'sum of i-components = 0 and sum of j-components = 0'], ['A1', 'a = %d' % a], ['A1', 'b = %d' % F3[1]]])

def hang(rng):
    m = R(rng, 1, 50); a = rng.choice([0, 0, 0.5, 1.2, 2])
    T_ = m * (g + a)
    return Q(M8, 'Weight', 'easy', 'A particle of mass %d kg hangs from a light string. %s\nFind the tension in the string.' % (m, 'It is at rest.' if a == 0 else 'The string is used to raise the particle with acceleration %g m s^-2.' % a),
             scheme=[['M1', 'T - %dg = %d(%g)' % (m, m, a)], ['A1', '%s N' % n3(T_)]], style='skill')

def up_resist(rng):
    m = rng.choice([0.2, 0.5, 1, 2]); u_ = R(rng, 8, 25); Rr = rng.choice([0.5, 1, 1.5, 2])
    a = g + Rr / m; H = u_ * u_ / (2 * a)
    return Q(M8, 'Gravity and resistance', 'exam', 'A ball of mass %g kg is thrown vertically upwards at %d m s^-1. Air resistance is modelled as a constant %g N.\nFind the greatest height reached, and explain why the time to fall back down is longer than the time to rise.' % (m, u_, Rr),
             scheme=[['M1', '-(%gg + %g) = %ga' % (m, Rr, m)], ['A1', 'deceleration %s m s^-2' % n3(a)], ['A1', 'height %s m' % n3(H)], ['B1', 'on the way down resistance acts upwards, so the acceleration is smaller (%s m s^-2)' % n3(g - Rr / m)]]) if g - Rr / m > 0 else None

def register(B):
    for f, c in [(si, 20), (si_derived, 5), (si_calc, 18),
                 (lang_dist, 14), (lang_speed, 14), (lang_vec, 14),
                 (vt_graph, 16), (vt_find, 14), (st_graph, 12),
                 (suvat, 20), (suvat_two, 8), (vert, 10), (suvat_nth, 6),
                 (calc_v, 14), (calc_dist, 10), (calc_vec, 10), (calc_acc, 8),
                 (proj, 16), (proj_speed, 10), (proj_tri, 8), (proj_vec, 8),
                 (equil, 18), (const_vel, 18), (first_law_words, 2), (equil_slope, 10), (equil_vec, 8),
                 (f_ma, 10), (lift, 12), (f_vec, 10), (brake, 10),
                 (weight, 14), (drop, 22), (g_value, 1), (hang, 8), (up_resist, 10),
                 (pulley, 16), (table_pulley, 14), (tow, 12),
                 (resultant, 16), (resultant_vec, 12), (incline_smooth, 14),
                 (fric_horiz, 12), (fric_incline, 12), (fric_limit, 10), (fric_mu, 8),
                 (beam_supports, 12), (beam_tilt, 8), (beam_nonuni, 8), (ladder, 8), (moment_simple, 8)]:
        got = B.run(f, c)
        if got < c: print('short', f.__name__, got, c)
