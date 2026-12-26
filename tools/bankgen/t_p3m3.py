"""Paper 3 Mechanics 3 (26 Dec 2026): constant acceleration, graphs, Newton's laws, resolving, weight, language and units.
Each kind twins a real 9MA0/32 question (docs/papers/paper3-mechanics.md), named in `source`. See docs/paper3-guide.md."""
import math, re
from sympy import Rational as R_, Symbol, expand, gcd_list, solve, sqrt
from fillkit import Fill, fr, near
from core import half_up
from p3kit import *
from p3kit import _svg
from t_p3m2 import vv, px, surd, ijd as _ijd, t, at

F = Fill(); RATE = F.RATE; register = F.register
SUV, GRA, N1, N2, WEI, RES, LAN, SIU = '3.7.2 Constant acceleration', '3.7.1 Kinematic graphs', "3.8.0 Newton's first law", "3.8.1 Newton's second law", '3.8.2 Weight and gravity', '3.8.4 Resultant forces', '3.7.0 Language of kinematics', '3.6.0 SI units'
G = 9.8
K_ = Symbol('k_')  # may be negative, unlike t
dc = lambda v: g_(round(float(v), 6))
c1 = lambda v: '' if abs(float(v)) == 1 else dc(abs(v))  # coefficient: 1T is written T
def ijd(x, y):
    x, y = [int(round(float(v))) if abs(float(v) - round(float(v))) < 1e-9 else (float(v) if not getattr(v, 'q', 0) else v) for v in (x, y)]
    return _ijd(x, y) if x and y else vv(x, y)
def fix(s_):
    s_ = re.sub(r'\((\d+(?:\.\d+)?)\)\^2', r'\1^2', s_); s_ = re.sub(r' [+-] 0T\b', '', s_); s_ = re.sub(r'(?<![\d.])1T\b', 'T', s_)
    return re.sub(r'\b([Aa]) (engine)', r'\1n \2', s_)
def kind(*a):
    f = F.kind(*a)
    return lambda Q, parts, expl, **k: f(fix(Q), [(fix(q), [[m, fix(w)] for m, w in rows]) for q, rows in parts], expl, **k)
deg = lambda v: half_up(v, 1) + '°'
S_ = lambda q: surd(q) if sqrt(R_(q)).is_rational else '%s or %s' % (surd(q), n3(math.sqrt(q)))  # a length from its square
brg = lambda x, y: (90 - math.degrees(math.atan2(float(y), float(x)))) % 360
bt = lambda b: (half_up(b, 0)).zfill(3) + '°'
IJ = 'In this question i and j are horizontal unit vectors.\n'
IJP = 'In this question i and j are horizontal unit vectors and position vectors are given relative to a fixed origin O.\n'
IJN = 'In this question i and j are horizontal unit vectors due east and due north respectively.\n'
ex = lambda v: dc(v) if abs(float(v) * 100 - round(float(v) * 100)) < 1e-7 else n3(v)

# ================================================================ 3.7.2 Constant acceleration
SE, TP, VG = 'SUVAT equations', 'Two particles', 'Vertical motion under gravity'
s1 = kind(SUV, SE, 'mx_su_from_rest', 1570, 'June 2023 Paper 32 Q1')
@F.fam
def f_s1():
    out = []
    for ob, a, T_, d in [('car', 2.5, 8, 50), ('motorbike', 3.6, 5, 36), ('train', .4, 45, 270), ('lorry', 1.2, 10, 48), ('bus', 1.5, 12, 81)]:
        v = a * T_; s = a * T_ * T_ / 2; b = v * v / (2 * d)
        Q = 'A %s is initially at rest on a straight horizontal %s.\nThe %s then accelerates along the %s with a constant acceleration of %s m s^-2 for %d s.' % (ob, 'track' if ob == 'train' else 'road', ob, 'track' if ob == 'train' else 'road', g_(a), T_)
        parts = [('Find the speed of the %s after %d s.' % (ob, T_), [['B1', '%s × %d = %s m s^-1' % (g_(a), T_, dc(v))]]),
                 ('Find the distance travelled by the %s in the first %d s.' % (ob, T_), [['M1', 's = (1/2) × %s × %d^2' % (g_(a), T_)], ['A1', '%s m' % dc(s)]]),
                 ('The brakes are then applied, and the %s comes to rest with constant deceleration in a further %d m.\nFind the deceleration.' % (ob, d), [['M1', '0 = %s^2 - 2 × a × %d' % (dc(v), d)], ['A1', '%s m s^-2' % ex(b)]])]
        out.append(s1(Q, parts, 'Write down s, u, v, a and t for each stage before you choose an equation. The final speed of the first stage is the starting speed of the second.'))
    return out

s2 = kind(SUV, SE, 'mx_su_signpost', 1600, 'June 2025 Paper 32 Q1')
@F.fam
def f_s2():
    out = []
    for ob, a, u, T_, V in [('car', 1.5, 12, 6, 24), ('van', .8, 10, 5, 18), ('motorbike', 2.4, 8, 5, 26), ('coach', .5, 15, 8, 21), ('taxi', 1.2, 9, 5, 21)]:
        v = u + a * T_; s = u * T_ + a * T_ * T_ / 2; d = (V * V - u * u) / (2 * a); t2 = (V - u) / a; near(d, u * t2 + a * t2 * t2 / 2)
        Q = 'A %s moves in a straight line along a horizontal road with constant acceleration %s m s^-2\nThe %s is moving with speed %d m s^-1 in the direction of the acceleration when it passes a signpost P on the road.\nThe %s is modelled as a particle.' % (ob, g_(a), ob, u, ob)
        parts = [('Use the model to find the speed of the %s %d s after passing P.' % (ob, T_), [['M1', '%d + %s × %d' % (u, g_(a), T_)], ['A1', '%s m s^-1' % dc(v)]]),
                 ('Find the distance of the %s from P at this time.' % ob, [['M1', '%d × %d + (1/2) × %s × %d^2' % (u, T_, g_(a), T_)], ['A1', '%s m' % dc(s)]]),
                 ('The %s passes a second signpost Q when its speed is %d m s^-1\nFind the distance PQ.' % (ob, V), [['M1', '%d^2 = %d^2 + 2 × %s × s' % (V, u, g_(a))], ['A1', '%s m' % ex(d)]]),
                 ('State one way in which the model may not be realistic.', [['B1', 'for example, the acceleration may not stay constant as the %s speeds up' % ob]])]
        out.append(s2(Q, parts, 'Part (c) does not give or ask for the time, so use the equation without t in it.'))
    return out

s3 = kind(SUV, VG, 'mx_su_thrown_up', 1630, 'Spec 7.3 (vertical motion; wording of Oct 2020 Paper 32 Q5)')
@F.fam
def f_s3():
    out = []
    for ob, u, h, pl in [('ball', 14, 1.5, 'a point'), ('stone', 9, 20, 'the edge of a cliff'), ('coin', 5, 12, 'a balcony'), ('small rocket', 28, 2, 'a stand'), ('pebble', 7, 30, 'the top of a tower')]:
        H = h + u * u / (2 * G); T_ = (u + math.sqrt(u * u + 2 * G * h)) / G; v = math.sqrt(u * u + 2 * G * h); near(-h, u * T_ - G / 2 * T_ ** 2)
        Q = 'A %s is projected vertically upwards with speed %d m s^-1 from %s which is %s m above horizontal ground.\nThe %s is modelled as a particle moving freely under gravity.' % (ob, u, pl, g_(h), ob)
        parts = [('Find the greatest height of the %s above the ground.' % ob, [['M1', '0 = %d^2 - 2 × 9.8 × s' % u], ['A1', 's = %s' % n3(u * u / 2 / G)], ['A1', '%s' % m23(H, 'm')]]),
                 ('Find the speed of the %s as it hits the ground.' % ob, [['M1', 'v^2 = %d^2 + 2 × 9.8 × %s' % (u, g_(h))], ['A1', m23(v, 'm s^-1')]]),
                 ('Find the time between the %s being projected and hitting the ground.' % ob, [['M1', '-%s = %dt - 4.9t^2, or uses v = u + at' % (g_(h), u)], ['A1', m23(T_, 's')]]),
                 ('The model is refined to include air resistance.\nState how this would affect the greatest height.', [['B1', 'it would be smaller']])]
        out.append(s3(Q, parts, 'Use one equation for the whole flight, with up as positive. The displacement is -%s because the ground is below the start.' % g_(h)))
    return out

s4 = kind(SUV, SE, 'mx_su_vec_bearing', 1650, 'June 2025 Paper 32 Q3')
@F.fam
def f_s4():
    out = []
    for m, a, u, T1, T2 in [(2, (1.5, -2), (-5, 9), 2, 4), (.5, (3, 2), (-4, -9), 3, 6), (4, (-1.5, 2.5), (8, -4), 2, 6), (3, (2, -1), (-3, -2), 4, 5), (.2, (-2, -4), (1, 7), 3, 2)]:
        f = (m * a[0], m * a[1]); v = (u[0] + a[0] * T1, u[1] + a[1] * T1); r = (u[0] * T2 + a[0] * T2 ** 2 / 2, u[1] * T2 + a[1] * T2 ** 2 / 2); assert v[0] and v[1]
        Q = IJN + 'A particle P of mass %s kg moves with constant acceleration (%s) m s^-2 on a smooth horizontal plane under the action of a constant horizontal force F N.' % (g_(m), ijd(*a))
        parts = [('Find F in terms of i and j.', [['B1', 'F = %s' % ijd(*f)]]),
                 ('At time t = 0, P is moving with velocity (%s) m s^-1\nFind the velocity of P at time t = %d seconds.' % (ijd(*u), T1), [['M1', 'v = (%s) + %d(%s)' % (ijd(*u), T1, ijd(*a))], ['A1', '(%s) m s^-1' % ijd(*v)]]),
                 ('Find the direction of motion of P at time t = %d seconds, giving your answer as a bearing in degrees.' % T1, [['M1', 'tan θ = %s/%s, or the other way up' % (dc(abs(v[0])), dc(abs(v[1])))], ['A1', '%s' % deg(math.degrees(math.atan(abs(v[0]) / abs(v[1]))))], ['A1', 'bearing %s' % bt(brg(*v))]]),
                 ('At time t = 0, P passes through the point O. At time t = %d seconds, P passes through the point A.\nFind the vector OA in terms of i and j.' % T2, [['M1', '%d(%s) + (1/2) × %d^2 × (%s)' % (T2, ijd(*u), T2, ijd(*a))], ['A1', '(%s) m' % (ijd(*r))]])]
        out.append(s4(Q, parts, 'Sketch the velocity before you find the bearing. The signs of i and j tell you which quarter of the compass it is in.'))
    return out

s5 = kind(SUV, SE, 'mx_su_vec_quadratic', 1660, 'Oct 2020 Paper 32 Q2')
@F.fam
def f_s5():
    out = []
    for a, u, T_, tv, k in [((4, -5), (-2, 2), 4, 2, None), ((2, 3), (1, -5), 6, 3, None), ((6, -2), (-3, 4), 7, 2, None), ((-1, 4), (3, 2), 3, 5, None), ((2, -4), (5, 6), 5, 1, None)]:
        Y = u[1] * T_ + R_(a[1], 2) * T_ ** 2; X = u[0] * T_ + R_(a[0], 2) * T_ ** 2; r = [z for z in solve(R_(a[1], 2) * t ** 2 + u[1] * t - Y, t) if z > 0]; assert r == [T_] or len(r) == 1, r; v = (u[0] + a[0] * tv, u[1] + a[1] * tv)
        Q = IJ + 'A particle P moves with acceleration (%s) m s^-2\nAt time t = 0, P is moving with velocity (%s) m s^-1' % (ijd(*a), ijd(*u))
        w_ = (1 if a[1] > 0 else -1) * (1 if a[1] % 2 == 0 else 2); q = px(expand(w_ * (R_(a[1], 2) * t ** 2 + u[1] * t - Y)))
        parts = [('Find the velocity of P at time t = %d seconds.' % tv, [['M1', 'v = (%s) + %d(%s)' % (ijd(*u), tv, ijd(*a))], ['A1', '(%s) m s^-1' % ijd(*v)]]),
                 ('At time t = 0, P passes through the origin O.\nAt time t = T seconds, where T > 0, P passes through the point A.\nThe position vector of A is (λi %s %sj) m relative to O, where λ is a constant.\nFind the value of T.' % ('-' if Y < 0 else '+', dc(abs(Y))), [['M1', 'uses s = ut + (1/2)at^2 for the j component'], ['A1', '%s = %sT %s %sT^2' % (dc(Y), u[1], '-' if a[1] < 0 else '+', dc(abs(a[1]) / 2))], ['M1', 'solves %s = 0' % q.replace('t', 'T')], ['A1', 'T = %d' % T_]]),
                 ('Hence find the value of λ', [['M1', 'i component: λ = %s × %d + (1/2) × %s × %d^2' % (u[0], T_, a[0] if a[0] > 0 else '(%d)' % a[0], T_)], ['A1', 'λ = %s' % dc(X)]])]
        out.append(s5(Q, parts, 'The i and j directions share the same time. The j position is known completely, so use it first to find T.'))
    return out

s6 = kind(SUV, SE, 'mx_su_vec_points', 1780, 'June 2023 Paper 32 Q4')
@F.fam
def f_s6():
    out = []
    for a, u, T1, A_, T_ in [((2, 1), (-12, -4), 4, (30, 5), 10), ((1.2, -2), (-9, 5), 6, (24, 6), 10), ((3, .5), (-15, 2), 4, (20, -8), 8), ((-2, 1.5), (14, -4), 6, (-10, 3), 12), ((1.6, 1), (-8, -7), 5, (12, 10), 15)]:
        v = (u[0] + a[0] * T1, u[1] + a[1] * T1); X = A_[0] + u[0] * T_ + a[0] * T_ ** 2 / 2; Y = A_[1] + u[1] * T_ + a[1] * T_ ** 2 / 2; o = -2 * u[0] / a[0] - T_; assert T_ > T1 and o < T1 and abs(X - round(X)) < 1e-9, (o, X)
        Q = IJP + 'A particle P is moving on a smooth horizontal plane.\nThe particle has constant acceleration (%s) m s^-2\nAt time t = 0, P passes through the point A.\nAt time t = %d s, P passes through the point B.\nThe velocity of P as it passes through A is (%s) m s^-1' % (ijd(*a), T1, ijd(*u))
        sp = v[0] ** 2 + v[1] ** 2
        parts = [('Find the speed of P as it passes through B.', [['M1', 'v = (%s) + %d(%s)' % (ijd(*u), T1, ijd(*a))], ['A1', 'v = %s' % (ijd(*v))], ['M1', 'uses Pythagoras'], ['A1', '%s m s^-1' % (dc(math.sqrt(sp)) if abs(math.sqrt(sp) - round(math.sqrt(sp), 2)) < 1e-9 else n3(math.sqrt(sp)))]]),
                 ('The position vector of A is (%s) m.\nAt time t = T seconds, where T > %d, P passes through the point C. The position vector of C is (%si + cj) m.\nFind the value of T.' % (ijd(*A_), T1, dc(X)), [['M1', 'i component: %s = %s %s %sT %s %sT^2' % (dc(X), dc(A_[0]), '-' if u[0] < 0 else '+', dc(abs(u[0])), '-' if a[0] < 0 else '+', c1(a[0] / 2))], ['A1', 'correct equation'], ['A1', 'T = %d (the other root, %s, is less than %d)' % (T_, dc(o), T1)]]),
                 ('Find the value of c.', [['M1', 'j component: c = %s %s %s × %d %s (1/2) × %s × %d^2' % (dc(A_[1]), '-' if u[1] < 0 else '+', dc(abs(u[1])), T_, '-' if a[1] < 0 else '+', dc(abs(a[1])), T_)], ['A1', 'correct equation'], ['A1', 'c = %s' % dc(Y)]])]
        out.append(s6(Q, parts, 'P does not start at the origin, so add the position vector of A. The condition on T tells you which root of the quadratic to keep.'))
    return out

s7 = kind(SUV, SE, 'mx_su_vec_ratio', 1760, 'June 2019 Paper 32 Q2')
@F.fam
def f_s7():
    out = []
    for a, u, d, T_ in [((2, -3), (-1, 4), (3, -4), None), ((1, 2), (3, -6), (1, 1), None), ((-2, 1), (5, 2), (-1, 2), None), ((3, 1), (-7, 1), (2, 1), None), ((1, -2), (2, 5), (2, -1), None)]:
        T_ = solve((u[0] + a[0] * t) * d[1] - (u[1] + a[1] * t) * d[0], t); assert len(T_) == 1; T_ = T_[0]; assert T_ > 0, (a, u, d, T_); v = (u[0] + a[0] * T_, u[1] + a[1] * T_); assert v[0] * d[0] > 0; b = int(T_) + 2 if T_.q == 1 else 4; r = (u[0] * b + R_(a[0], 2) * b * b, u[1] * b + R_(a[1], 2) * b * b); D = r[0] ** 2 + r[1] ** 2
        Q = 'In this question i and j are horizontal unit vectors.\nA particle P moves with constant acceleration (%s) m s^-2\nAt time t = 0, the particle is at the point A and is moving with velocity (%s) m s^-1\nAt time t = T seconds, P is moving in the direction of the vector (%s).' % (ijd(*a), ijd(*u), ijd(*d))
        vt_ = lambda k: '%d %s %sT' % (u[k], '-' if a[k] < 0 else '+', '' if abs(a[k]) == 1 else abs(a[k]))
        parts = [('Find the value of T.', [['M1', 'v = (%s)i + (%s)j' % (vt_(0), vt_(1))], ['A1', 'correct velocity'], ['M1', 'uses the ratio of the components: (%s)/(%s) = %s' % (vt_(1), vt_(0), fr(R_(d[1], d[0])))], ['A1', 'T = %s' % fr(T_)]]),
                 ('At time t = %d seconds, P is at the point B.\nFind the distance AB.' % b, [['M1', 'uses s = ut + (1/2)at^2 with t = %d' % b], ['A1', 'AB = %s' % (ijd(*r))], ['M1', '√((%s)^2 + (%s)^2)' % (dc(r[0]), dc(r[1]))], ['A1', '%s m' % (S_(D) if D.is_integer else n3(math.sqrt(D)))]])]
        out.append(s7(Q, parts, 'Do not put the velocity equal to the direction vector. It is a multiple of it, so compare the ratio of the components.'))
    return out

s8 = kind(SUV, SE, 'mx_su_vec_two_stage', 1840, 'June 2018 Paper 3 Q8')
@F.fam
def f_s8():
    out = []
    for u, a, T1, b, T_ in [((2, -4), (3, 1), 4, (1, 4), None), ((-3, 5), (2, -2), 3, (-1, 3), None), ((4, 1), (.5, -1), 4, (0, 3), None), ((-1, -6), (3, 2), 2, (-2, 1), None), ((6, -2), (-1, 1.5), 2, (.5, 1), None)]:
        r = (u[0] * T1 + a[0] * T1 ** 2 / 2, u[1] * T1 + a[1] * T1 ** 2 / 2); v = (u[0] + a[0] * T1, u[1] + a[1] * T1); den = b[1] - b[0]; T_ = (v[0] - v[1]) / den; assert T_ > 0 and v[0] + b[0] * T_ > 0, (v, T_); M2 = a[0] ** 2 + a[1] ** 2
        Q = IJN + 'A particle P moves with constant acceleration.\nAt time t = 0, P is at the origin O and is moving with velocity (%s) m s^-1\nAt time t = %d seconds, P is at the point A with position vector (%s) m.' % (ijd(*u), T1, ijd(*r))
        parts = [('Show that the magnitude of the acceleration of P is %s m s^-2, to 3 significant figures.' % n3(math.sqrt(M2)), [['M1', 'uses s = ut + (1/2)at^2: %s = %d(%s) + %sa' % (ijd(*r), T1, ijd(*u), dc(T1 * T1 / 2))], ['A1', 'a = %s' % ijd(*a)], ['M1', '√(%s^2 + (%s)^2)' % (dc(a[0]), dc(a[1]))], ['A1*', n3(math.sqrt(M2))]]),
                 ('When P reaches A, its acceleration changes to (%s) m s^-2\nFind how long after leaving A the particle P is moving due north east.' % ijd(*b), [['M1', 'velocity at A = (%s) + %d(%s)' % (ijd(*u), T1, ijd(*a))], ['A1', '%s' % ijd(*v)], ['M1', 'sets the i and j components equal: %s %s %sT = %s %s %sT' % (dc(v[0]), '-' if b[0] < 0 else '+', c1(b[0]), dc(v[1]), '-' if b[1] < 0 else '+', c1(b[1]))], ['A1', 'T = %s seconds' % (dc(T_) if abs(T_ * 100 - round(T_ * 100)) < 1e-9 else n3(T_))]])]
        out.append(s8(Q, parts, 'Moving north east means that the i and j parts of the velocity are equal and positive. Start the clock again at A.'))
    return out

s9 = kind(SUV, SE, 'mx_su_three_points', 1740, 'Spec 7.3 (three points on a line; layout of June 2025 Paper 32 Q1)')
@F.fam
def f_s9():
    out = []
    for ob, u, a, t1, t2 in [('train', 8, .5, 6, 10), ('car', 5, 2, 4, 3), ('cyclist', 4, .4, 5, 10), ('tram', 6, 1, 8, 4), ('skier', 3, 1.5, 4, 4)]:
        s1_ = u * t1 + a * t1 ** 2 / 2; T_ = t1 + t2; s2_ = u * T_ + a * T_ ** 2 / 2 - s1_; vC = u + a * T_
        Q = 'A %s is moving in a straight line with constant acceleration.\nThe points A, B and C lie on the line in that order, with AB = %s m and BC = %s m.\nThe %s takes %d s to move from A to B and %d s to move from B to C.' % (ob, dc(s1_), dc(s2_), ob, t1, t2)
        parts = [('Find the acceleration of the %s and its speed at A.' % ob, [['M1', 'A to B: %s = %du + %sa' % (dc(s1_), t1, dc(t1 * t1 / 2))], ['A1', 'correct equation'], ['M1', 'A to C: %s = %du + %sa' % (dc(s1_ + s2_), T_, dc(T_ * T_ / 2))], ['A1', 'correct equation'], ['dM1', 'solves the two equations'], ['A1', 'a = %s m s^-2 and u = %s m s^-1' % (g_(a), g_(u))]]),
                 ('Find the speed of the %s at C.' % ob, [['M1', '%s + %s × %d' % (g_(u), g_(a), T_)], ['A1', '%s m s^-1' % dc(vC)]])]
        out.append(s9(Q, parts, 'Start both equations at A, so that they share the same u. If you start one of them at B, you bring in a third unknown.'))
    return out

s10 = kind(SUV, TP, 'mx_su_catch_up', 1800, 'Spec 7.3 (one vehicle catching another; layout of June 2024 Paper 32 Q2)')
@F.fam
def f_s10():
    out = []
    for A_, B_, V, a, w in [('lorry', 'police car', 20, 2.5, 0), ('cyclist', 'motorbike', 9, 3, 2), ('van', 'car', 15, 2, 4), ('bus', 'taxi', 12, 1.5, 0), ('truck', 'police car', 24, 4, 3)]:
        # V t = a (t - w)^2 / 2
        T_ = [z for z in solve(R_(str(a)) * (t - w) ** 2 / 2 - V * t, t) if z > w][0]; Tf = float(T_); d = V * Tf; vB = a * (Tf - w); tg = w + V / a; gap = V * tg - a * (tg - w) ** 2 / 2; near(d, a * (Tf - w) ** 2 / 2)
        Q = 'A %s moves along a straight horizontal road at a constant speed of %d m s^-1\nAt time t = 0, it passes a %s which is at rest at the side of the road.\n%s, the %s starts to move in the same direction as the %s with constant acceleration %s m s^-2\nThe vehicles are modelled as particles.' % (A_, V, B_, 'At the same instant' if w == 0 else 'At time t = %d seconds' % w, B_, A_, g_(a))
        parts = [('Find the value of t when the %s catches up with the %s.' % (B_, A_), [['B1', 'the %s has moved %dt' % (A_, V)], ['M1', 'the %s has moved (1/2) × %s × %s' % (B_, g_(a), 't^2' if w == 0 else '(t - %d)^2' % w)], ['M1', 'sets the distances equal and solves'], ['A1', 't = %s' % (dc(Tf) if T_.is_rational and abs(Tf * 100 - round(Tf * 100)) < 1e-9 else n3(Tf))]]),
                 ('Find the speed of the %s at this instant.' % B_, [['M1', '%s × %s' % (g_(a), ex(Tf - w))], ['A1', '%s m s^-1' % ex(vB)]]),
                 ('Find the greatest distance between the vehicles before the %s catches up.' % B_, [['M1', 'this happens when the speeds are equal, at t = %s' % ex(tg)], ['M1', '%d × %s - (1/2) × %s × %s^2' % (V, ex(tg), g_(a), ex(tg - w))], ['A1', '%s m' % ex(gap)]])]
        out.append(s10(Q, parts, 'While the %s is slower, the gap grows. Once it is faster, the gap shrinks. So the gap is greatest when the speeds are the same.' % B_))
    return out

s11 = kind(SUV, VG, 'mx_su_last_second', 1770, 'Spec 7.3 (falling past two points; wording of Oct 2021 Paper 32 Q4)')
@F.fam
def f_s11():
    out = []
    for ob, w, tw, h2 in [('stone', 6, .3, 10), ('ball', 9.1, .5, 15), ('brick', 4.2, .2, 8), ('coin', 11.2, .4, 20), ('tile', 3.5, .25, 12)]:
        u = (w - 4.9 * tw ** 2) / tw; ab = u * u / (2 * G); v = math.sqrt(u * u + 2 * G * (w + h2)); near(u * tw + 4.9 * tw ** 2, w); tt = v / G
        Q = 'A small %s falls from rest from the point O at the top of a tall building.\nIt passes the point A and, %s seconds later, it passes the point B, where B is %s m vertically below A.\nThe point B is %d m above horizontal ground.\nThe %s is modelled as a particle falling freely under gravity.' % (ob, g_(tw), g_(w), h2, ob)
        parts = [('Find the speed of the %s as it passes A.' % ob, [['M1', '%s = %su + (1/2) × 9.8 × %s^2' % (g_(w), g_(tw), g_(tw))], ['A1', 'correct equation'], ['A1', m23(u, 'm s^-1')]]),
                 ('Find the height of the building.', [['M1', 'O to A: %s^2 = 2 × 9.8 × OA' % n3(u)], ['A1', 'OA = %s' % n3(ab)], ['A1', '%s + %s + %d = %s' % (n3(ab), g_(w), h2, m23(ab + w + h2, 'm'))]]),
                 ('Find the total time that the %s takes to fall from O to the ground.' % ob, [['M1', '%s = (1/2) × 9.8t^2' % n3(ab + w + h2)], ['A1', m23(tt, 's')]]),
                 ('In reality the %s takes longer than this. Give a reason why.' % ob, [['B1', 'air resistance makes the acceleration less than 9.8 m s^-2']])]
        out.append(s11(Q, parts, 'Start with the stretch from A to B, because that is where you know a distance and a time. The speed at A then links it to the start.'))
    return out

# ================================================================ 3.7.1 Graphs
VT, DT = 'Velocity-time graphs', 'Displacement-time graphs'
g1 = kind(GRA, VT, 'mx_gr_sprint', 1640, 'June 2024 Paper 32 Q2')
@F.fam
def f_g1():
    out = []
    for who, D, t1, V, t2, T_ in [('Aisha', 100, 4, 8, 10, 15), ('Tom', 200, 5, 9, 18, 26), ('Zara', 150, 4, 10, 12, 18), ('Owen', 200, 6, 10, 16, 24), ('Lily', 100, 3, 9, 9, 13)]:
        d2 = V * t1 / 2 + V * (t2 - t1); left = D - d2; U = 2 * left / (T_ - t2) - V; assert 0 < U < V, (who, U)
        fig = vt([(0, 0), (t1, V), (t2, V), (T_, U)], {t1: g_(t1), t2: g_(t2), T_: g_(T_)}, {V: g_(V), U: 'U'}, drop=[(t1, V), (t2, V), (T_, U)])
        Q = '%s runs a race of %d m along a straight track.\n%s starts from rest and accelerates uniformly to a speed of %d m s^-1 in %d s.\n%s then runs at this constant speed until t = %d s, and then slows down with constant deceleration, crossing the finishing line at t = %d s with speed U m s^-1\nFigure 1 shows a speed-time graph for the race.\nUsing this model,' % (who, D, who, V, t1, who, t2, T_)
        parts = [('find the acceleration of %s during the first %d s, stating the units of your answer,' % (who, t1), [['B1', '%d ÷ %d = %s' % (V, t1, ex(V / t1))], ['B1', 'm s^-2']]),
                 ('find the distance covered by %s during the first %d s,' % (who, t2), [['M1', 'area under the graph: (1/2) × %d × %d + %d × %d' % (t1, V, V, t2 - t1)], ['M1', 'both parts of the area included'], ['A1', '%s m' % dc(d2)]]),
                 ('find the value of U.', [['M1', 'distance left = %d - %s = %s' % (D, dc(d2), dc(left))], ['M1', '(1/2)(%d + U) × %d = %s' % (V, T_ - t2, dc(left))], ['A1', 'U = %s' % ex(U)]])]
        out.append(g1(Q, parts, 'Distance is the area under a speed-time graph. The last stage is a trapezium, and its area has to be what is left of the race.', diagram=fig))
    return out

g2 = kind(GRA, DT, 'mx_gr_displacement', 1570, 'Spec 7.2 (a displacement-time graph; layout of June 2024 Paper 32 Q2)')
@F.fam
def f_g2():
    out = []
    for ob, p in [('cyclist', [(0, 0), (40, 200), (70, 200), (120, 0)]), ('robot', [(0, 0), (10, 25), (15, 25), (35, -15)]), ('dog', [(0, 0), (8, 48), (20, 48), (36, 0)]), ('drone', [(0, 0), (20, 160), (50, 160), (75, 60)]), ('toy car', [(0, 0), (6, 9), (10, 9), (22, -3)])]:
        (_, _), (t1, h1), (t2, _), (t3, h3) = p; dist = h1 + abs(h3 - h1); v3 = (h3 - h1) / (t3 - t2); W, H = 420, 240; mn = min(0, h3); X = lambda v: 60 + v / t3 * 310; Y = lambda v: 190 - (v - mn) / (h1 - mn) * 160
        b = [L(60, Y(0), 398, Y(0), ar=True), L(60, 205, 60, 14, ar=True), T(400, Y(0) + 18, 't (s)'), T(68, 14, 'displacement (m)', a='start'), '<path d="M%s" fill="none" stroke="#000" stroke-width="1.8"/>' % ' L'.join('%.1f,%.1f' % (X(a), Y(c)) for a, c in p), T(54, Y(h1) + 5, g_(h1), a='end'), L(60, Y(h1), X(t1), Y(h1), .9, True)]
        for v, y_ in ((t1, h1), (t2, h1), (t3, h3)): b += [L(X(v), Y(0), X(v), Y(y_), .9, True)] + ([] if v == t3 else [T(X(v), Y(0) + 17, g_(v))])
        b.append(T(X(t3) - (0 if h3 >= 0 else 0), Y(0) + (17 if h3 >= 0 else -7), g_(t3), a='end'))
        if h3: b += [L(60, Y(h3), X(t3), Y(h3), .9, True), T(54, Y(h3) + 5, g_(h3), a='end')]
        Q = 'A %s moves in a straight line. Figure 1 shows a displacement-time graph for its motion, where the displacement is measured from the point O.' % ob
        parts = [('Find the velocity of the %s during the first %d seconds.' % (ob, t1), [['B1', '%d ÷ %d = %s m s^-1' % (h1, t1, ex(h1 / t1))]]),
                 ('Describe the motion of the %s between t = %d and t = %d' % (ob, t1, t2), [['B1', 'it is at rest, %d m from O' % h1]]),
                 ('Find the velocity of the %s during the last stage of its motion.' % ob, [['M1', '(%d - %d) ÷ (%d - %d)' % (h3, h1, t3, t2)], ['A1', '%s m s^-1, so it is moving in the opposite direction' % ex(v3)]]),
                 ('Find the average speed of the %s for the whole of its motion.' % ob, [['M1', 'total distance = %d + %d = %d m' % (h1, h1 - h3, dist)], ['A1', '%d ÷ %d = %s m s^-1' % (dist, t3, ex(dist / t3))]])]
        out.append(g2(Q, parts, 'On a displacement-time graph the gradient is the velocity. For average speed, use the total distance, which counts the way back as well.', diagram=_svg(W, H, b)))
    return out

g3 = kind(GRA, VT, 'mx_gr_three_stages', 1600, 'Spec 7.2 (sketching a graph; layout of June 2024 Paper 32 Q2)')
@F.fam
def f_g3():
    out = []
    for ob, V, t1, d2, a3 in [('train', 25, 50, 3000, .5), ('car', 18, 9, 720, 3), ('tram', 12, 15, 480, 1.5), ('bus', 14, 20, 700, 2), ('lift', 4, 5, 24, 1)]:
        t2 = d2 / V; t3 = V / a3; T_ = t1 + t2 + t3; D = V * t1 / 2 + d2 + V * t3 / 2
        Q = 'A %s starts from rest and accelerates uniformly for %d s until it reaches a speed of %d m s^-1\nIt then travels %d m at this constant speed.\nFinally, it decelerates uniformly at %s m s^-2 until it comes to rest.\nThe %s moves in a straight line throughout.' % (ob, t1, V, d2, g_(a3), ob)
        parts = [('Sketch a speed-time graph for the motion of the %s.' % ob, [['B1', 'a trapezium shape that starts and ends on the time axis'], ['B1', '%d marked on the speed axis and %d marked on the time axis' % (V, t1)]]),
                 ('Find the total time for which the %s is moving.' % ob, [['M1', 'constant speed: %d ÷ %d = %s s' % (d2, V, dc(t2))], ['M1', 'slowing down: %d ÷ %s = %s s' % (V, g_(a3), dc(t3))], ['A1', '%s s' % dc(T_)]]),
                 ('Find the total distance travelled by the %s.' % ob, [['M1', '(1/2) × %d × %d + %d + (1/2) × %s × %d' % (t1, V, d2, dc(t3), V)], ['A1', '%s m' % dc(D)]])]
        out.append(g3(Q, parts, 'Each stage gives one piece of the graph: up, flat, down. The times come from the middle and last stages, and the total area is the distance.'))
    return out

g4 = kind(GRA, VT, 'mx_gr_two_runners', 1800, 'June 2024 Paper 32 Q2 (two runners)')
@F.fam
def f_g4():
    out = []
    for D, t1, V, t2, W in [(100, 4, 9, 5, 10), (200, 4, 8, 6, 8.5), (400, 6, 7, 5, 6.5), (100, 3, 8, 5, 9), (200, 5, 10, 3, 9)]:
        TA, TB = (D + V * t1 / 2) / V, (D + W * t2 / 2) / W; assert abs(TA - TB) > .1; win, lose = ('A', 'B') if TA < TB else ('B', 'A'); Tm = min(TA, TB); dl = (W * t2 / 2 + W * (Tm - t2)) if win == 'A' else (V * t1 / 2 + V * (Tm - t1)); gap = D - dl; assert gap > 0
        near(V * t1 / 2 + V * (TA - t1), D)
        Q = 'Two runners, A and B, race over %d m along a straight track. They start from rest at the same instant.\nRunner A accelerates uniformly to a speed of %s m s^-1 in %d s and then keeps this speed until the finish.\nRunner B accelerates uniformly to a speed of %s m s^-1 in %d s and then keeps this speed until the finish.' % (D, g_(V), t1, g_(W), t2)
        parts = [('Sketch, on the same axes, a speed-time graph for each runner.', [['B1', 'each graph is a straight line from the origin, then a horizontal line'], ['B1', '%s and %s on the speed axis, %d and %d on the time axis, all in the correct places' % (g_(V), g_(W), t1, t2)]]),
                 ('Find which runner wins the race, and by how many seconds.', [['M1', 'runner A: (1/2) × %d × %s + %s(T - %d) = %d' % (t1, g_(V), g_(V), t1, D)], ['A1', 'T = %s' % n3(TA)], ['M1', 'the same method for runner B'], ['A1', 'T = %s' % n3(TB)], ['A1', 'runner %s wins by %s s' % (win, half_up(abs(TA - TB), 2))]]),
                 ('Find the distance between the runners when the winner finishes.', [['M1', 'distance run by %s in %s s = %s m' % (lose, n3(Tm), half_up(dl, 1))], ['A1', 'awrt %s m' % (half_up(gap, 1))]])]
        out.append(g4(Q, parts, 'Each runner covers the same area, %d, but with a different shape. Keep the unrounded times in your calculator, since the gap is small.' % D))
    return out

g5 = kind(GRA, VT, 'mx_gr_overtake', 1830, 'Spec 7.2 with 7.3 (two vehicles on one graph; layout of June 2024 Paper 32 Q2)')
@F.fam
def f_g5():
    out = []
    for V, W, t1, w in [(15, 20, 10, 0), (12, 18, 9, 5), (20, 25, 8, 0), (18, 30, 15, 4), (24, 30, 12, 3)]:
        # car A constant V from t=0; car B starts at t=w from rest, reaches W after t1 s, then constant
        T_ = (W * (w + t1) - W * t1 / 2) / (W - V); assert T_ > w + t1; d = V * T_; near(W * t1 / 2 + W * (T_ - w - t1), d); T_e = T_ * 1.1
        q = w + t1; W0, H0 = 420, 230; X = lambda v: 55 + v / T_e * 335; Y = lambda v: 190 - v / (W * 1.2) * 165
        b = [L(55, 190, 405, 190, ar=True), L(55, 190, 55, 12, ar=True), T(398, 210, 't (s)'), T(62, 16, 'speed (m s<tspan baseline-shift="super" font-size="10">-1</tspan>)', a='start'), L(55, Y(V), X(T_e), Y(V), 1.8), '<path d="M%.1f,190 L%.1f,%.1f L%.1f,%.1f" fill="none" stroke="#000" stroke-width="1.8"/>' % (X(w), X(q), Y(W), X(T_e), Y(W)), T(49, Y(V) + 5, g_(V), a='end'), T(49, Y(W) + 5, g_(W), a='end'), L(55, Y(W), X(q), Y(W), .9, True), L(X(q), 190, X(q), Y(W), .9, True), T(X(q), 207, g_(q)), T(X(T_e) + 10, Y(V) + 5, 'A', True), T(X(T_e) + 10, Y(W) + 5, 'B', True), T(47, 206, 'O', True)]
        if w: b.append(T(X(w), 207, g_(w)))
        Q = 'Figure 1 shows a speed-time graph for two cars, A and B, moving in the same direction along a straight road.\nAt time t = 0, car A passes the point P with a constant speed of %d m s^-1\nCar B starts from rest at P when t = %d. It accelerates uniformly until t = %d, when its speed is %d m s^-1, and it then moves at this constant speed.\nCar B overtakes car A when t = T.' % (V, w, q, W)
        parts = [('Find the acceleration of car B while it is speeding up.', [['B1', '%d ÷ %d = %s m s^-2' % (W, t1, ex(W / t1))]]),
                 ('Find the distance between the cars when t = %d' % q, [['M1', 'car A: %d × %d = %d, car B: (1/2) × %d × %d = %s' % (V, q, V * q, t1, W, dc(W * t1 / 2))], ['A1', '%s m' % dc(V * q - W * t1 / 2)]]),
                 ('Find the value of T.', [['M1', 'the areas are equal when t = T'], ['A1', '%dT = %s + %d(T - %d)' % (V, dc(W * t1 / 2), W, q)], ['dM1', 'solves for T'], ['A1', 'T = %s' % ex(T_)]]),
                 ('Find the distance of the cars from P when t = T.', [['B1', '%d × %s = %s m' % (V, ex(T_), ex(d))]])]
        out.append(g5(Q, parts, 'Overtaking means that the areas under the two graphs are equal. It is not where the lines cross, because that only shows equal speeds.', diagram=_svg(W0, H0, b)))
    return out

g6 = kind(GRA, VT, 'mx_gr_negative', 1740, 'Spec 7.2 (a velocity that changes sign; layout of June 2024 Paper 32 Q2)')
@F.fam
def f_g6():
    out = []
    for U, a, t2, t3 in [(12, 3, 7, 12), (10, 2, 8, 12), (20, 4, 9, 14), (6, 1.5, 6, 14), (15, 2.5, 10, 14)]:
        z = U / a; V = U - a * t2; assert V < 0; A1_, A2_, A3_ = U * z / 2, -V * (t2 - z) / 2, -V * (t3 - t2); D = A1_ + A2_ + A3_; s = A1_ - A2_ - A3_
        W0, H0 = 420, 240; X = lambda v: 55 + v / t3 * 320; Y = lambda v: 25 + (U - v) / (U - V) * 170
        b = [L(55, Y(0), 400, Y(0), ar=True), L(55, 215, 55, 8, ar=True), T(398, Y(0) + 18, 't (s)'), T(62, 14, 'v (m s<tspan baseline-shift="super" font-size="10">-1</tspan>)', a='start'), '<path d="M55,%.1f L%.1f,%.1f L%.1f,%.1f" fill="none" stroke="#000" stroke-width="1.8"/>' % (Y(U), X(t2), Y(V), X(t3), Y(V)), T(49, Y(U) + 5, g_(U), a='end'), T(49, Y(V) + 5, g_(V), a='end'), L(55, Y(V), X(t2), Y(V), .9, True), L(X(t2), Y(0), X(t2), Y(V), .9, True), T(X(t2), Y(0) - 6, g_(t2)), L(X(t3), Y(0), X(t3), Y(V), .9, True), T(X(t3) - 3, Y(0) - 6, g_(t3), a='end'), T(47, Y(0) + 5, 'O', True)]
        Q = 'A particle P moves along a straight line. At time t seconds, the velocity of P is v m s^-1\nFigure 1 shows a velocity-time graph for the motion of P from t = 0 to t = %d\nWhen t = 0, P is at the point A.' % t3
        parts = [('Find the acceleration of P during the first %d seconds.' % t2, [['M1', '(%s - %s) ÷ %d' % (g_(V), g_(U), t2)], ['A1', '-%s m s^-2' % g_(a)]]),
                 ('Find the value of t when P changes direction.', [['B1', 'v = 0 when t = %s' % ex(z)]]),
                 ('Find the total distance travelled by P.', [['M1', 'area above the axis = %s' % ex(A1_)], ['M1', 'area below the axis = %s + %s' % (ex(A2_), ex(A3_))], ['A1', '%s m' % ex(D)]]),
                 ('Find the displacement of P from A when t = %d' % t3, [['M1', 'takes the area below the axis away: %s - %s' % (ex(A1_), ex(A2_ + A3_))], ['A1', '%s m' % ex(s)]])]
        out.append(g6(Q, parts, 'Below the axis P is going backwards. Add the areas for distance, but subtract for displacement.', diagram=_svg(W0, H0, b)))
    return out

# ================================================================ 3.8.1 Newton's second law
FM, LI, FV = 'F = ma', 'Lifts', 'Forces as vectors'
n1 = kind(N2, FM, 'mx_nl_engine', 1590, 'June 2025 Paper 32 Q1')
@F.fam
def f_n1():
    out = []
    for ob, m, r, a, v in [('car', 900, 350, 1.8, 20), ('van', 1600, 520, 1.25, 16), ('motorbike', 250, 180, 3.2, 18), ('lorry', 6000, 1500, .6, 15), ('minibus', 2200, 640, .9, 24)]:
        D = m * a + r; b = r / m; d = v * v / 2 / b
        Q = 'A %s of mass %d kg moves in a straight line along a horizontal road.\nThe driving force of the engine has constant magnitude D newtons and the resistance to the motion of the %s has constant magnitude %d N.\nThe acceleration of the %s is %s m s^-2 in the direction of the driving force.\nThe %s is modelled as a particle.' % (ob, m, ob, r, ob, g_(a), ob)
        parts = [('Use the model to find the value of D.', [['M1', 'D - %d = %d × %s' % (r, m, g_(a))], ['A1', 'D = %s' % dc(D)]]),
                 ('When the speed of the %s is %d m s^-1, the engine is switched off.\nFind the deceleration of the %s, assuming that the resistance is unchanged.' % (ob, v, ob), [['M1', '%d = %da' % (r, m)], ['A1', '%s m s^-2' % ex(b)]]),
                 ('Find the distance that the %s travels before it comes to rest.' % ob, [['M1', '0 = %d^2 - 2 × %s × s' % (v, ex(b))], ['A1', m23(d, 'm')]]),
                 ('State one way in which the model for the resistance could be improved.', [['B1', 'let the resistance depend on the speed of the %s' % ob]])]
        out.append(n1(Q, parts, 'F in F = ma is the resultant force, so take the resistance away from the driving force first. With the engine off, only the resistance is left.'))
    return out

n2_ = kind(N2, LI, 'mx_nl_lift', 1620, 'Spec 8.2 and 8.4 (a person in a lift; wording of Oct 2020 Paper 32 Q1)')
@F.fam
def f_n2():
    out = []
    for M, m, a, up in [(400, 60, 1.5, True), (550, 80, .8, True), (320, 55, 1.2, False), (700, 90, 2, False), (480, 72, .5, True)]:
        s = 1 if up else -1; Ti = (M + m) * (G + s * a); R = m * (G + s * a); near(Ti - R - M * G, s * M * a)
        Q = 'A lift of mass %d kg contains a person of mass %d kg who is standing on its horizontal floor.\nThe lift is raised and lowered by a vertical cable, which is modelled as a light inextensible string.\nThe lift is moving vertically with an acceleration of %s m s^-2 %s.' % (M, m, g_(a), 'upwards' if up else 'downwards')
        e = 'T - %dg = %d × %s' % (M + m, M + m, g_(a)) if up else '%dg - T = %d × %s' % (M + m, M + m, g_(a)); e2 = 'R - %dg = %d × %s' % (m, m, g_(a)) if up else '%dg - R = %d × %s' % (m, m, g_(a))
        parts = [('Find the tension in the cable.', [['M1', 'the lift and the person together: %s' % e], ['A1', 'correct equation'], ['A1', m23(Ti, 'N')]]),
                 ('Find the magnitude of the force exerted on the person by the floor of the lift.', [['M1', 'the person only: %s' % e2], ['A1', m23(R, 'N')]]),
                 ('State the magnitude of this force when the lift moves at a constant speed, giving a reason.', [['B1', '%dg = %s N, because the acceleration is 0 and the forces balance' % (m, n3(m * G))]])]
        out.append(n2_(Q, parts, 'Use the whole system for the cable and the person alone for the floor. The force from the floor is %s than the weight when the acceleration is %s.' % (('greater', 'upwards') if up else ('less', 'downwards'))))
    return out

n3_ = kind(N2, FV, 'mx_nl_vec_basic', 1610, 'June 2022 Paper 32 Q3 (first steps)')
@F.fam
def f_n3():
    out = []
    for m, f1, f2, T_ in [(2, (3, -1), (5, 7), 3), (4, (-2, 5), (10, 1), 4), (.5, (1, 2), (2, -4), 2), (5, (7, 3), (-3, -6), 6), (3, (-4, -1), (1, 7), 5)]:
        R = (f1[0] + f2[0], f1[1] + f2[1]); a = (R[0] / m, R[1] / m); sp = math.hypot(*a) * T_
        Q = IJ + 'A particle P of mass %s kg is at rest on a smooth horizontal plane.\nAt time t = 0, two forces, F_1 = (%s) N and F_2 = (%s) N, are applied to P.' % (g_(m), ijd(*f1), ijd(*f2))
        parts = [('Find the resultant force acting on P.', [['B1', '(%s) N' % ijd(*R)]]),
                 ('Find the magnitude of the acceleration of P.', [['M1', 'uses F = ma: the magnitude of the resultant is %s' % (n3(math.hypot(*R)) if math.hypot(*R) % 1 else dc(math.hypot(*R)))], ['A1', '%s m s^-2' % ex(math.hypot(*a))]]),
                 ('Find the speed of P when t = %d' % T_, [['M1', '%s × %d' % (ex(math.hypot(*a)), T_)], ['A1', '%s m s^-1' % ex(sp)]]),
                 ('A third force F_3 is then applied so that P moves with constant velocity.\nWrite down F_3', [['B1', 'F_3 = (%s) N' % ijd(-R[0], -R[1])]])]
        out.append(n3_(Q, parts, 'Add the forces first, then use F = ma. Constant velocity means that the resultant is zero, so the third force has to undo the other two.'))
    return out

n4 = kind(N2, FM, 'mx_nl_crane', 1650, 'Spec 8.2 (lifting and lowering a load; wording of June 2025 Paper 32 Q2)')
@F.fam
def f_n4():
    out = []
    for ob, m, h, v, r in [('crate', 200, 4, 2, 0), ('girder', 500, 9, 3, 100), ('box', 60, 5, 1, 20), ('engine', 350, 8, 2, 50), ('beam', 800, 6, 1.5, 150)]:
        a = v * v / (2 * h); T1 = m * (G + a) + r; T3 = m * (G - a) + r
        Q = 'A %s of mass %d kg is raised vertically by a cable. It starts from rest and accelerates uniformly, and its speed is %s m s^-1 when it has risen %d m.\n%sThe %s is modelled as a particle and the cable as a light string.' % (ob, m, g_(v), h, 'The resistance to its motion has constant magnitude %d N.\n' % r if r else 'Resistance to its motion can be ignored.\n', ob)
        rr = ' - %d' % r if r else ''
        parts = [('Find the acceleration of the %s.' % ob, [['M1', '%s^2 = 2 × a × %d' % (g_(v), h)], ['A1', 'a = %s m s^-2' % ex(a)]]),
                 ('Find the tension in the cable while the %s is accelerating.' % ob, [['M1', 'T - %dg%s = %d × %s' % (m, rr, m, ex(a))], ['A1', 'correct equation'], ['A1', m23(T1, 'N')]]),
                 ('The %s then rises at constant speed.\nState how the tension changes, giving a reason.' % ob, [['B1', 'it decreases, because there is no acceleration, so the tension only has to balance the %s' % ('weight and the resistance' if r else 'weight')]])]
        out.append(n4(Q, parts, 'Work out the acceleration from the motion first. Then use F = ma upwards, with the weight pulling down.'))
    return out

n5 = kind(N2, FV, 'mx_nl_vec_direction', 1780, 'June 2022 Paper 32 Q3')
@F.fam
def f_n5():
    out = []
    for m, f1, d, lam, T_ in [(2, (3, -2), (2, 1), 5, 3), (5, (-1, 4), (1, 3), 6, 4), (4, (6, 1), (4, 3), 2, 5), (.5, (2, 5), (1, -2), 1, 2), (3, (-5, 2), (3, 1), 11, 6)]:
        # (f1x + λ) d2 = (f1y + μ) d1
        c = f1[0] * d[1] - f1[1] * d[0]; mu = R_((f1[0] + lam) * d[1], d[0]) - f1[1]; R = (f1[0] + lam, f1[1] + mu); assert R[0] * d[0] > 0; Rm = math.hypot(*map(float, R)); a = Rm / m; s = a * T_ ** 2 / 2
        co = lambda k, l: ('' if abs(k) == 1 else str(abs(k))) + l
        eq = '%s %s %s %s %d = 0' % ((co(d[1], 'λ') if d[1] > 0 else '-' + co(d[1], 'λ')), '-' if d[0] > 0 else '+', co(d[0], 'μ'), '+' if c >= 0 else '-', abs(c))
        if d[1] < 0: eq = '%s + %s %s %d = 0' % (co(d[1], 'λ'), co(d[0], 'μ'), '-' if c >= 0 else '+', abs(c))
        Q = IJ + 'A particle P of mass %s kg is at rest at the point A on a smooth horizontal plane.\nAt time t = 0, two forces, F_1 = (%s) N and F_2 = (λi + μj) N, where λ and μ are constants, are applied to P.\nP moves in the direction of the vector (%s).' % (g_(m), ijd(*f1), ijd(*d))
        parts = [('Show that %s' % eq, [['M1', 'adds the forces: (%d + λ)i + (%d + μ)j' % f1], ['M1', 'uses the ratio of the components: (%d + μ)/(%d + λ) = %s' % (f1[1], f1[0], fr(R_(d[1], d[0])))], ['A1', 'correct equation'], ['A1*', 'rearranges to the printed answer']]),
                 ('At time t = %d seconds, P passes through the point B.\nGiven that λ = %d, find the length of AB.' % (T_, lam), [['M1', 'μ = %s' % fr(mu)], ['A1', 'resultant = %s' % ijd(*R)], ['M1', 'uses F = ma: a = %s ÷ %s = %s' % (n3(Rm), g_(m), n3(a))], ['M1', 'AB = (1/2) × %s × %d^2' % (n3(a), T_)], ['A1', '%s m' % ex(s)]])]
        out.append(n5(Q, parts, 'P starts from rest, so it moves in the direction of the resultant force. The components of the resultant are in the same ratio as those of the direction.'))
    return out

n6 = kind(N2, LI, 'mx_nl_lift_stages', 1760, 'Spec 8.2 with 7.2 (a lift in three stages; layout of June 2024 Paper 32 Q2)')
@F.fam
def f_n6():
    out = []
    for m, a1, t1, t2, a3 in [(70, 1.4, 3, 6, 2.1), (50, 1, 4, 10, 2), (80, 1.2, 5, 8, 1.5), (65, .8, 5, 12, 1.6), (90, 1.5, 2, 5, 1)]:
        V = a1 * t1; t3 = V / a3; D = V * t1 / 2 + V * t2 + V * t3 / 2; R1, R3 = m * (G + a1), m * (G - a3)
        Q = 'A person of mass %d kg stands on the horizontal floor of a lift, which moves vertically upwards.\nThe lift starts from rest and accelerates uniformly for %d s. During this time the force exerted on the person by the floor is %s N.\nThe lift then moves at constant speed for %d s.\nFinally, the lift decelerates uniformly to rest, and during this time the force exerted on the person by the floor is %s N.' % (m, t1, dc(R1), t2, dc(R3))
        parts = [('Find the acceleration of the lift during the first %d s.' % t1, [['M1', '%s - %dg = %da' % (dc(R1), m, m)], ['A1', '%s m s^-2' % g_(a1)]]),
                 ('Find the time for which the lift decelerates.', [['M1', '%dg - %s = %d × d, so the deceleration is %s' % (m, dc(R3), m, g_(a3))], ['B1', 'constant speed = %s × %d = %s' % (g_(a1), t1, dc(V))], ['A1', '%s ÷ %s = %s s' % (dc(V), g_(a3), ex(t3))]]),
                 ('Find the total distance moved by the lift.', [['M1', 'area of a speed-time graph: (1/2) × %d × %s + %d × %s + (1/2) × %s × %s' % (t1, dc(V), t2, dc(V), ex(t3), dc(V))], ['A1', '%s m' % ex(D)]])]
        out.append(n6(Q, parts, 'The force from the floor tells you the acceleration in each stage. A quick speed-time sketch then gives the time and the distance.'))
    return out

n7 = kind(N2, FV, 'mx_nl_vec_magnitude', 1830, 'June 2022 Paper 32 Q3 (with a given magnitude)')
@F.fam
def f_n7():
    out = []
    for m, A_, B_, am in [(2, (-6, -2), (2, -1), 5), (.5, (-3, -1), (2, -1), 10), (4, (-6, -5), (4, -1), 2.5), (5, (-6, -4), (3, -1), 2), (2, (-6, -4), (2, 1), 6.5)]:
        # R = A + kB; |R| = m am
        M2 = R_(str(m * am)) ** 2; q = [B_[0] ** 2 + B_[1] ** 2, 2 * (A_[0] * B_[0] + A_[1] * B_[1]), A_[0] ** 2 + A_[1] ** 2 - M2]; r = sorted(solve(q[0] * K_ ** 2 + q[1] * K_ + q[2], K_)); assert all(z.is_rational for z in r) and len(r) == 2, (m, r)
        kp = [z for z in r if z > 0]; assert len(kp) == 1; k = kp[0]; R = (A_[0] + k * B_[0], A_[1] + k * B_[1]); an = brg(*R)
        h_ = gcd_list([R_(z) for z in q]) or 1; q = [z / h_ for z in q]
        fk = lambda b_, l: ('' if abs(b_) == 1 else str(abs(b_))) + 'λ' + l
        Q = IJN + 'Two forces, F_1 = (%s) N and F_2 = (%s%s %s %s) N, where λ is a positive constant, act on a particle P of mass %s kg.\nP moves on a smooth horizontal plane, and the magnitude of its acceleration is %s m s^-2' % (ijd(*A_), '-' if B_[0] < 0 else '', fk(B_[0], 'i'), '-' if B_[1] < 0 else '+', fk(B_[1], 'j'), g_(m), g_(am))
        cmpt = lambda i: '%d %s %s' % (A_[i], '-' if B_[i] < 0 else '+', fk(B_[i], ''))
        parts = [('Show that %s = 0' % px(q[0] * t ** 2 + q[1] * t + q[2]).replace('t', 'λ'), [['M1', 'resultant = (%s)i + (%s)j' % (cmpt(0), cmpt(1))], ['B1', 'magnitude of the resultant = %s × %s = %s' % (g_(m), g_(am), dc(m * am))], ['M1', '(%s)^2 + (%s)^2 = %s' % (cmpt(0), cmpt(1), dc(M2))], ['A1*', 'multiplies out']]),
                 ('Hence find the value of λ', [['M1', 'solves the quadratic'], ['A1', 'λ = %s (the other root, %s, is negative)' % (fr(k), fr([z for z in r if z != k][0]))]]),
                 ('Find the direction of the acceleration of P, giving your answer as a bearing.', [['M1', 'resultant = %s' % ijd(*R)], ['M1', 'uses tan with its components'], ['A1', bt(an)]])]
        out.append(n7(Q, parts, 'The magnitude of the acceleration gives the magnitude of the resultant force, by F = ma. Squaring the components then gives a quadratic in λ.'))
    return out

n8 = kind(N2, FM, 'mx_nl_into_sand', 1800, 'Spec 8.2 with 7.3 (falling and then being stopped; layout of June 2025 Paper 32 Q2)')
@F.fam
def f_n8():
    out = []
    for ob, m, h, d, st in [('stone', 2, 5, .08, 'soft ground'), ('ball', .5, 3, .4, 'deep water'), ('hammer', 1.5, 8, .05, 'sand'), ('metal block', 6, 2.5, .1, 'mud'), ('diver', 60, 10, 3.5, 'a pool')]:
        v = math.sqrt(2 * G * h); a = v * v / (2 * d); R = m * (a + G); near(R * d, m * G * (h + d)); tt = v / G + v / a
        Q = 'A %s of mass %s kg falls from rest at a height of %s m above the surface of %s.\nAfter it reaches the surface, the %s moves vertically downwards for a further %s m before it comes to rest for the first time.\nThe %s is modelled as a particle which falls freely under gravity until it reaches the surface.' % (ob, g_(m), g_(h), st, ob, g_(d), ob)
        parts = [('Find the speed of the %s as it reaches the surface.' % ob, [['M1', 'v^2 = 2 × 9.8 × %s' % g_(h)], ['A1', m23(v, 'm s^-1')]]),
                 ('After the %s passes the surface, the resistance to its motion is modelled as a constant force of magnitude R newtons.\nFind the value of R.' % ob, [['M1', '0 = %s^2 - 2 × a × %s' % (n3(v), g_(d))], ['A1', 'deceleration = %s' % n3(a)], ['M1', 'R - %sg = %s × %s' % (g_(m), g_(m), n3(a))], ['A1', 'correct equation'], ['A1', 'R = %s' % m23(R)]]),
                 ('Find the total time for which the %s is moving.' % ob, [['M1', '%s ÷ 9.8 + %s ÷ %s' % (n3(v), n3(v), n3(a))], ['A1', m23(tt, 's')]]),
                 ('State one way in which the model for the resistance could be improved.', [['B1', 'for example, let it change with the speed or the depth of the %s' % ob]])]
        out.append(n8(Q, parts, 'The weight still acts after the %s goes below the surface, so R has to be bigger than the weight. Forgetting the weight is the usual slip.' % ob))
    return out

# ================================================================ 3.8.4 Resultant forces
RF, RV, IP = 'Resolving forces', 'Resultants as vectors', 'Inclined planes'
z1 = kind(RES, IP, 'mx_rs_smooth_slope', 1600, 'June 2024 Paper 32 Q3 (a smooth plane)')
@F.fam
def f_z1():
    out = []
    for ob, m, tn, d in [('block', 4, '3/4', 5), ('parcel', 2.5, '5/12', 3), ('box', 6, '8/15', 4), ('ring', .5, '7/24', 2), ('brick', 3, '4/3', 6)]:
        s, c, k = TRI[tn]; R = m * G * c / k; a = G * s / k; v = math.sqrt(2 * a * d)
        Q = 'A %s of mass %s kg is released from rest on a smooth plane and slides down a line of greatest slope.\nThe plane is inclined to the horizontal at an angle α, where tan α = %s, as shown in Figure 1.\nThe %s is modelled as a particle.' % (ob, g_(m), tn, ob)
        parts = [('Find the magnitude of the normal reaction of the plane on the %s.' % ob, [['M1', 'R = %sg cos α, with cos α = %d/%d' % (g_(m), c, k)], ['A1', m23(R, 'N')]]),
                 ('Find the acceleration of the %s down the plane.' % ob, [['M1', '%sg sin α = %sa' % (g_(m), g_(m))], ['A1', m23(a, 'm s^-2')]]),
                 ('Find the speed of the %s when it has moved %d m.' % (ob, d), [['M1', 'v^2 = 2 × %s × %d' % (n3(a), d)], ['A1', m23(v, 'm s^-1')]]),
                 ('A heavier %s is released on the same plane.\nState, giving a reason, how its acceleration compares with your answer to part (b).' % ob, [['B1', 'it is the same, because the mass cancels']])]
        out.append(z1(Q, parts, 'Split the weight into two parts: mg cos α into the plane and mg sin α down it. Only the second one makes the %s move.' % ob, diagram=slope(s / c, '', '%s kg' % g_(m))))
    return out

z2 = kind(RES, RV, 'mx_rs_vec_resultant', 1620, 'June 2022 Paper 32 Q3 (resultant and bearing)')
@F.fam
def f_z2():
    out = []
    for fs, m in [(((3, 4), (-1, 5), (6, -2)), 2), (((-5, 1), (2, -8), (-4, 2)), 4), (((7, -3), (1, -6), (-2, 1)), 5), (((2, 9), (-8, 1), (1, 2)), 3), (((-3, -4), (9, 6), (4, -7)), .5)]:
        R = (sum(f[0] for f in fs), sum(f[1] for f in fs)); M_ = math.hypot(*R); b = brg(*R)
        Q = IJN + 'Three forces, (%s) N, (%s) N and (%s) N, act on a particle P of mass %s kg.\nThe resultant of the three forces is R.' % (*[ijd(*f) for f in fs], g_(m))
        parts = [('Find R in terms of i and j.', [['M1', 'adds the i components and adds the j components'], ['A1', 'R = %s' % ijd(*R)]]),
                 ('Find the magnitude of R.', [['M1', '√((%d)^2 + (%d)^2)' % R], ['A1', '%s N' % S_(R[0] ** 2 + R[1] ** 2)]]),
                 ('Find the direction of R, giving your answer as a bearing.', [['M1', 'tan θ = %s, or the other way up' % fr(R_(abs(R[0]), abs(R[1])))], ['A1', bt(b)]]),
                 ('Find the magnitude of the acceleration of P.', [['B1', '%s ÷ %s = %s m s^-2' % (n3(M_), g_(m), n3(M_ / m))]])]
        out.append(z2(Q, parts, 'Add the components separately, then draw the resultant. A bearing goes clockwise from north, which is the direction of j.'))
    return out

z3 = kind(RES, RF, 'mx_rs_two_ropes', 1660, 'Spec 8.5 (two ropes; wording of June 2025 Paper 32 Q2)')
@F.fam
def f_z3():
    out = []
    for ob, m, P, tn, res in [('barge', 5000, 1300, '5/12', 400), ('log', 200, 250, '3/4', 160), ('boat', 1500, 500, '7/24', 210), ('sledge', 80, 65, '5/12', 48), ('crate', 120, 170, '8/15', 90)]:
        s, c, k = TRI[tn]; f = 2 * P * c / k; a = (f - res) / m
        Q = 'A %s of mass %d kg is pulled along horizontally by two ropes, each with tension %d N.\nThe ropes are horizontal and make an angle α with the direction of motion, one on each side, where tan α = %s\nThe resistance to the motion of the %s has constant magnitude %d N and acts directly against the motion.\nThe %s is modelled as a particle and the ropes as light strings.' % (ob, m, P, tn, ob, res, ob)
        parts = [('Explain why the resultant of the two tensions acts in the direction of motion.', [['B1', 'the components at right angles to the motion are equal and opposite, so they cancel']]),
                 ('Find the magnitude of the resultant of the two tensions.', [['M1', '2 × %d cos α' % P], ['A1', '2 × %d × %d/%d = %s N' % (P, c, k, dc(f))]]),
                 ('Find the acceleration of the %s.' % ob, [['M1', '%s - %d = %da' % (dc(f), res, m)], ['A1', '%s m s^-2' % ex(a)]]),
                 ('The tensions stay the same but the angle α is made larger.\nState the effect of this on the acceleration, giving a reason.', [['B1', 'it gets smaller, because cos α is smaller, so the resultant of the tensions is smaller']])]
        out.append(z3(Q, parts, 'Resolve along the direction of motion. Each rope gives P cos α that way, and the sideways parts cancel by symmetry.'))
    return out

z4 = kind(RES, IP, 'mx_rs_uphill', 1770, 'Spec 8.5 (a vehicle on a hill; layout of June 2025 Paper 32 Q1 and Q2)')
@F.fam
def f_z4():
    out = []
    for ob, m, n, r, a, v in [('car', 1200, 20, 400, .8, 15), ('van', 1800, 15, 550, .5, 12), ('motorbike', 240, 12, 160, 1.5, 18), ('lorry', 5000, 25, 1200, .3, 10), ('car', 950, 14, 320, 1.1, 14)]:
        D = m * G / n + r + m * a; b = G / n + r / m; d = v * v / 2 / b
        Q = 'A %s of mass %d kg moves up a straight road which is inclined at an angle θ to the horizontal, where sin θ = 1/%d\nThe resistance to the motion of the %s has constant magnitude %d N.\nThe %s has an acceleration of %s m s^-2 up the road.\nThe %s is modelled as a particle.' % (ob, m, n, ob, r, ob, g_(a), ob)
        parts = [('Find the driving force of the engine.', [['M1', 'up the road: D - %dg sin θ - %d = %d × %s' % (m, r, m, g_(a))], ['A1', 'correct equation'], ['A1', '%s N' % (n3(D) if D < 1000 else '%s or %s' % (n3(D), n2(D)))]]),
                 ('When the speed of the %s is %d m s^-1, the engine is switched off.\nFind how much further the %s moves up the road before it comes to rest.' % (ob, v, ob), [['M1', '%dg sin θ + %d = %d × deceleration' % (m, r, m)], ['A1', 'deceleration = %s' % n3(b)], ['M1', '0 = %d^2 - 2 × %s × s' % (v, n3(b))], ['A1', m23(d, 'm')]]),
                 ('Determine whether the %s would then start to roll back down the road, if the greatest possible resistance is still %d N.' % (ob, r), [['M1', 'compares %dg sin θ = %s N with %d N' % (m, n3(m * G / n), r)], ['A1', 'it %s' % ('would roll back, because the component of the weight is greater' if m * G / n > r else 'would not, because the resistance is large enough to balance the component of the weight')]])]
        out.append(z4(Q, parts, 'Going up, both the weight component and the resistance act down the road. sin θ is given, so there is no need to find the angle.'))
    return out

def two_strings(ta, tb, m):
    aa, bb = math.atan(ta), math.atan(tb); y = 150; h = 120; xa, xb = h / ta, h / tb; k = min(1, 300 / (xa + xb)); xa, xb, h = xa * k, xb * k, h * k; cx = 60 + xa; top = y - h
    b = [L(30, top, 90 + xa + xb, top, 2), L(60, top, cx, y), L(60 + xa + xb, top, cx, y), C(cx, y, 5, '#000'), T(cx + 14, y + 16, 'P', True), T(cx, y + 34, '(%s)' % m), T(56, top - 8, 'A', True), T(64 + xa + xb, top - 8, 'B', True), T(60 + 44, top + 17, 'α', True), T(60 + xa + xb - 44, top + 17, 'β', True)]
    return _svg(int(120 + xa + xb), int(y + 45), b)

z5 = kind(RES, RF, 'mx_rs_two_strings', 1790, 'Spec 8.5 (a particle hanging from two strings; wording of Oct 2020 Paper 32 Q1)')
@F.fam
def f_z5():
    out = []
    for m, a, b in [(5, '3/4', '4/3'), (2, '5/12', '12/5'), (4, '4/3', '4/3'), (6, '3/4', '5/12'), (3, '7/24', '24/7')]:
        s1_, c1_, k1 = TRI[a]; s2_, c2_, k2 = TRI[b]; S1, C1, S2, C2 = s1_ / k1, c1_ / k1, s2_ / k2, c2_ / k2; den = S1 * C2 + C1 * S2; TA, TB = m * G * C2 / den, m * G * C1 / den; near(TA * S1 + TB * S2, m * G); near(TA * C1, TB * C2)
        Q = 'A particle P of mass %d kg hangs in equilibrium from two light inextensible strings, AP and BP.\nThe ends A and B are fixed to a horizontal ceiling.\nAP makes an angle α with the horizontal, where tan α = %s, and BP makes an angle β with the horizontal, where tan β = %s, as shown in Figure 1.' % (m, a, b)
        parts = [('By resolving horizontally, find the tension in BP in terms of the tension in AP.', [['M1', 'T_A cos α = T_B cos β'], ['A1', 'T_B = %s' % ('T_A' if R_(c1_ * k2, k1 * c2_) == 1 else '(%s)T_A' % fr(R_(c1_ * k2, k1 * c2_)))]]),
                 ('Find the tension in each string.', [['M1', 'vertically: T_A sin α + T_B sin β = %dg' % m], ['A1', 'correct equation'], ['dM1', 'substitutes and solves'], ['A1', 'T_A = %s' % m23(TA, 'N')], ['A1', 'T_B = %s' % m23(TB, 'N')]]),
                 ('State where in your working you have used the fact that P is in equilibrium.', [['B1', 'the resultant force is zero, so the forces balance both horizontally and vertically']])]
        out.append(z5(Q, parts, 'Two unknown tensions need two equations: one across and one up. The across equation has no weight in it, so it links the tensions simply.', diagram=two_strings(s1_ / c1_, s2_ / c2_, '%d kg' % m)))
    return out

z6 = kind(RES, RF, 'mx_rs_find_angle', 1820, 'Spec 8.5 (the resultant of two forces; layout of June 2022 Paper 32 Q3)')
@F.fam
def f_z6():
    out = []
    for P, q_, th in [(5, 8, 60), (10, 7, 40), (12, 15, 110), (6, 9, 75), (20, 14, 130)]:
        c, s = math.cos(math.radians(th)), math.sin(math.radians(th)); X, Y = P + q_ * c, q_ * s; R = math.hypot(X, Y); an = math.degrees(math.atan2(Y, X)); near(R * R, P * P + q_ * q_ + 2 * P * q_ * c)
        perp = math.degrees(math.acos(-P / q_)) if q_ > P else None
        Q = 'Two horizontal forces act on a particle. One has magnitude %d N and the other has magnitude %d N.\nThe angle between the directions of the forces is θ\nThe resultant of the two forces has magnitude R newtons.' % (P, q_)
        parts = [('Given that θ = %d°, find the value of R.' % th, [['M1', 'along the %d N force: %d + %d cos %d° = %s' % (P, P, q_, th, n3(X))], ['M1', 'at right angles to it: %d sin %d° = %s' % (q_, th, n3(Y))], ['A1', 'R = %s' % n3(R)]]),
                 ('For this value of θ, find the angle between the resultant and the %d N force.' % P, [['M1', 'tan of the angle = %s/%s' % (n3(Y), n3(X))], ['A1', deg(an)]]),
                 (('Find the value of θ for which the resultant is at right angles to the %d N force.' % P, [['M1', 'the component along the %d N force is zero: %d + %d cos θ = 0' % (P, P, q_)], ['A1', 'θ = %s' % deg(perp)]]) if perp else ('Find the value of θ for which the resultant is at right angles to the %d N force.' % q_, [['M1', 'the component along the %d N force is zero: %d + %d cos θ = 0' % (q_, q_, P)], ['A1', 'θ = %s' % deg(math.degrees(math.acos(-q_ / P)))]])),
                 ('State the least possible value of R as θ varies.', [['B1', '%d, when the forces act in opposite directions' % abs(P - q_)]])]
        out.append(z6(Q, parts, 'Choose one direction along one of the forces, so that only the other force has to be resolved. Then Pythagoras gives the size and tan gives the angle.'))
    return out

z7 = kind(RES, IP, 'mx_rs_held_smooth', 1840, 'June 2022 Paper 32 Q2 (a smooth plane)')
@F.fam
def f_z7():
    out = []
    for m, tn, f in [(5, '3/4', 2), (2, '5/12', 3), (8, '7/24', 2), (3, '4/3', 2), (10, '8/15', 3)]:
        s, c, k = TRI[tn]; X = m * G * s / c; R = m * G * k / c; near(R * c / k, m * G); near(X * c / k, m * G * s / k); a2 = (f * X * c / k - m * G * s / k) / m; near(a2, (f - 1) * G * s / k)
        Q = 'A block B of mass %d kg is held in equilibrium on a smooth plane by a horizontal force of magnitude X newtons, as shown in Figure 1.\nThe plane is inclined to the horizontal at an angle α, where tan α = %s\nThe force acts in a vertical plane which contains a line of greatest slope of the plane.\nThe block is modelled as a particle.' % (m, tn)
        parts = [('Find the value of X.', [['M1', 'parallel to the plane: X cos α = %dg sin α' % m], ['A1', 'X = %dg tan α' % m], ['A1', m23(X)]]),
                 ('Find the magnitude of the normal reaction of the plane on B.', [['M1', 'vertically: R cos α = %dg (or R = %dg cos α + X sin α)' % (m, m)], ['A1', m23(R, 'N')]]),
                 ('The force is now changed to %dX newtons, in the same direction.\nFind the acceleration of B up the plane.' % f, [['M1', 'parallel to the plane: %dX cos α - %dg sin α = %da' % (f, m, m)], ['A1', 'correct equation'], ['A1', m23(a2, 'm s^-2')]]),
                 ('State the effect of this change on the magnitude of the normal reaction.', [['B1', 'it increases, because the component of the force into the plane is greater']])]
        out.append(z7(Q, parts, 'With no friction there are only three forces: X, the weight and the reaction. Resolving along the plane leaves the reaction out.', diagram=slope(s / c, 'B', '%d kg' % m, force=('push', 'X N'))))
    return out

# ================================================================ 3.8.0 Newton's first law (stops at B)
EQ, CVE = 'Equilibrium', 'Constant velocity'
e1 = kind(N1, CVE, 'mx_n1_constant_speed', 1570, 'June 2025 Paper 32 Q2 (constant speed)')
@F.fam
def f_e1():
    out = []
    for ob, m, r, v, D2 in [('car', 1100, 450, 20, 1000), ('lorry', 4000, 1300, 18, 2500), ('cyclist and bicycle', 90, 27, 7, 63), ('train', 60000, 9000, 40, 24000), ('van', 1500, 600, 16, 1200)]:
        a = (D2 - r) / m
        Q = 'The mass of a %s is %d kg.\nIt moves along a straight horizontal %s at a constant speed of %d m s^-1\nThe resistance to the motion has constant magnitude %d N.\nThe %s modelled as a particle.' % (ob, m, 'track' if ob == 'train' else 'road', v, r, ob + ' is' if 'and' not in ob else ob + ' are together')
        parts = [('State the magnitude of the driving force, giving a reason for your answer.', [['B1', '%d N' % r], ['B1', 'the speed is constant, so the resultant force is zero']]),
                 ('The driving force is increased to %d N.\nFind the acceleration.' % D2, [['M1', '%d - %d = %da' % (D2, r, m)], ['A1', '%s m s^-2' % ex(a)]]),
                 ('Explain why, in reality, the acceleration would not stay constant.', [['B1', 'the resistance gets bigger as the speed increases']])]
        out.append(e1(Q, parts, 'Constant speed in a straight line means no acceleration, so the forces balance. It does not mean that there are no forces.'))
    return out

e2 = kind(N1, EQ, 'mx_n1_vec_equilibrium', 1600, "Spec 8.1 and 8.4 (forces as vectors in equilibrium; wording of June 2022 Paper 32 Q3)")
@F.fam
def f_e2():
    out = []
    for f1, p, q, f3 in [((3, -5), (2, 1), None, (-7, 4)), ((-2, 6), (1, 3), None, (5, -9)), ((8, 1), (3, 1), None, (-2, -7)), ((-4, -3), (1, 2), None, (9, 1)), ((6, 2), (2, 5), None, (4, -12))]:
        # F2 = (a i + b j), F1+F2+F3 = 0
        a, b = -(f1[0] + f3[0]), -(f1[1] + f3[1]); m2 = f1[0] ** 2 + f1[1] ** 2
        Q = IJ + 'Three forces act on a particle P.\nF_1 = (%s) N, F_2 = (ai + bj) N and F_3 = (%s) N, where a and b are constants.\nP is in equilibrium.' % (ijd(*f1), ijd(*f3))
        parts = [('Find the value of a and the value of b.', [['M1', 'the i components add up to 0 and the j components add up to 0'], ['A1', 'a = %d' % a], ['A1', 'b = %d' % b]]),
                 ('Find the magnitude of F_1', [['M1', '√((%d)^2 + (%d)^2)' % f1], ['A1', '%s N' % S_(m2)]]),
                 ('The force F_1 is now removed.\nState the magnitude and the direction of the resultant of F_2 and F_3', [['B1', 'the same magnitude as F_1, in the opposite direction']])]
        out.append(e2(Q, parts, 'In equilibrium the three forces add up to zero. So any two of them together are equal and opposite to the third.'))
    return out

e3 = kind(N1, EQ, 'mx_n1_hanging', 1590, 'Spec 8.1 with 8.3 (a load in equilibrium; wording of Oct 2020 Paper 32 Q1)')
@F.fam
def f_e3():
    out = []
    for ob, m, P in [('crate', 40, 150), ('box', 25, 100), ('statue', 120, 700), ('bucket', 8, 30), ('piano', 210, 1200)]:
        R = m * G - P; assert R > 0
        Q = 'A %s of mass %d kg is at rest on horizontal ground. A vertical cable is attached to the top of the %s.\nThe %s is modelled as a particle and the cable as a light string.' % (ob, m, ob, ob)
        parts = [('The tension in the cable is %d N and the %s stays on the ground.\nFind the magnitude of the normal reaction of the ground on the %s.' % (P, ob, ob), [['M1', 'R + %d = %dg' % (P, m)], ['A1', m23(R, 'N')]]),
                 ('The tension is slowly increased.\nFind the tension when the %s is about to leave the ground.' % ob, [['M1', 'the reaction is then 0'], ['A1', 'T = %dg = %s' % (m, m23(m * G, 'N'))]]),
                 ('The %s is then raised at a constant speed.\nState the tension in the cable, giving a reason.' % ob, [['B1', '%s N, because the speed is constant, so the forces still balance' % n3(m * G)]]),
                 ('State what is meant by a light string in this model.', [['B1', 'the mass (or weight) of the cable is ignored']])]
        out.append(e3(Q, parts, 'The cable takes some of the weight, so the ground pushes back less. About to leave the ground means that the reaction has just reached zero.'))
    return out

e4 = kind(N1, CVE, 'mx_n1_vec_constant', 1640, "Spec 8.1 with 7.3 (constant velocity in vectors; layout of June 2025 Paper 32 Q3)")
@F.fam
def f_e4():
    out = []
    for f1, f2, v, T_, r0 in [((5, -2), (-1, 6), (3, -4), 5, (1, 2)), ((-3, 4), (7, 1), (5, 12), 4, (-2, 0)), ((2, 2), (-6, 5), (-8, 6), 3, (4, -1)), ((4, -9), (1, 3), (2, 1), 10, (0, 5)), ((-6, -1), (2, -3), (-1, 3), 8, (6, 6))]:
        f3 = (-(f1[0] + f2[0]), -(f1[1] + f2[1])); r = (r0[0] + v[0] * T_, r0[1] + v[1] * T_)
        Q = IJP + 'A particle P moves with constant velocity (%s) m s^-1 under the action of three forces.\nTwo of the forces are F_1 = (%s) N and F_2 = (%s) N.' % (ijd(*v), ijd(*f1), ijd(*f2))
        parts = [('Find the third force, F_3, giving a reason for your method.', [['B1', 'the velocity is constant, so the resultant force is zero'], ['B1', 'F_3 = (%s) N' % ijd(*f3)]]),
                 ('Find the speed of P.', [['M1', '√((%d)^2 + (%d)^2)' % v], ['A1', '%s m s^-1' % S_(v[0] ** 2 + v[1] ** 2)]]),
                 ('When t = 0, P is at the point with position vector (%s) m.\nFind the position vector of P when t = %d' % (ijd(*r0) if all(r0) else vv(*r0), T_), [['M1', 'r = r_0 + vt'], ['A1', '(%s) m' % ijd(*r)]])]
        out.append(e4(Q, parts, 'Constant velocity means no change in speed or direction, so the forces add up to zero. With no acceleration, the displacement is velocity × time.'))
    return out

e5 = kind(N1, EQ, 'mx_n1_angled_pull', 1670, 'June 2025 Paper 32 Q2 (parts a to c)')
@F.fam
def f_e5():
    out = []
    for ob, m, P, tn in [('box', 5, 15, '3/4'), ('sledge', 12, 26, '5/12'), ('suitcase', 9, 50, '7/24'), ('crate', 16, 34, '8/15'), ('trolley', 20, 65, '5/12')]:
        s, c, k = TRI[tn]; Fr = P * c / k; R = m * G - P * s / k
        Q = 'A %s of mass %d kg is pulled along a rough horizontal floor in a straight line at a constant speed.\nThe pulling force has magnitude %d N and acts at an angle α above the horizontal, where tan α = %s, as shown in Figure 1.\nThe only resistance to motion is a frictional force of magnitude F newtons.\nThe %s is modelled as a particle.' % (ob, m, P, tn, ob)
        parts = [('Find the value of F.', [['M1', 'constant speed, so horizontally: F = %d cos α' % P], ['A1', 'F = %s' % dc(Fr)]]),
                 ('Find the magnitude of the normal reaction of the floor on the %s.' % ob, [['M1', 'vertically: R + %d sin α = %dg' % (P, m)], ['A1', 'correct equation'], ['A1', m23(R, 'N')]]),
                 ('State what would happen to the %s if the angle α were made smaller and the friction stayed the same.' % ob, [['B1', 'it would accelerate, because the horizontal component of the pull would be greater than F']])]
        out.append(e5(Q, parts, 'There is no acceleration in any direction, so the forces balance across and up. R is less than the weight because the pull lifts a little.', diagram=floor_block('', '%d kg' % m, force='%d N' % P, ang='α', left='F N', a=math.atan2(s, c))))
    return out

# ================================================================ 3.8.2 Weight and gravity (stops at B)
WE, GR = 'Weight', 'Gravity and resistance'
w1 = kind(WEI, WE, 'mx_wt_moon', 1560, 'Spec 8.3 (weight on another planet; wording of June 2023 Paper 32 Q2)')
@F.fam
def f_w1():
    out = []
    for ob, m, pl, g2, h in [('camera', 4.5, 'the Moon', 1.6, 2), ('rover', 180, 'Mars', 3.7, 1.5), ('drill', 32, 'Mercury', 3.7, 3), ('box of tools', 14, 'the Moon', 1.6, 1.2), ('probe', 260, 'Titan', 1.4, 5)]:
        te, tm = math.sqrt(2 * h / G), math.sqrt(2 * h / g2)
        Q = 'A %s has mass %s kg.\nThe acceleration due to gravity is modelled as 9.8 m s^-2 on Earth and as %s m s^-2 on %s.' % (ob, g_(m), g_(g2), pl)
        parts = [('Find the weight of the %s on Earth.' % ob, [['B1', '%s × 9.8 = %s' % (g_(m), m23(m * G, 'N'))]]), ('Find the weight of the %s on %s.' % (ob, pl), [['B1', '%s × %s = %s N' % (g_(m), g_(g2), dc(m * g2))]]),
                 ('State the mass of the %s on %s.' % (ob, pl), [['B1', '%s kg, because mass does not change' % g_(m)]]),
                 ('The %s is dropped from rest at a height of %s m above the ground on %s.\nFind the time that it takes to reach the ground.' % (ob, g_(h), pl), [['M1', '%s = (1/2) × %s × t^2' % (g_(h), g_(g2))], ['A1', m23(tm, 's')]])]
        out.append(w1(Q, parts, 'Mass is how much there is, in kg, and it is the same everywhere. Weight is a force, in newtons, and it depends on g.'))
    return out

w2 = kind(WEI, GR, 'mx_wt_parachute', 1620, 'Spec 8.3 (falling with resistance; layout of June 2025 Paper 32 Q2)')
@F.fam
def f_w2():
    out = []
    for m, r1, r2, who in [(75, 300, 1500, 'skydiver'), (60, 210, 990, 'parachutist'), (90, 480, 1400, 'skydiver'), (12, 40, 200, 'package'), (82, 350, 1250, 'parachutist')]:
        a1, a2 = G - r1 / m, r2 / m - G; assert a1 > 0 and a2 > 0
        Q = 'A %s of mass %d kg falls vertically.\nThe %s is modelled as a particle which is acted on by its weight and by a resistance.' % (who, m, who)
        parts = [('Find the acceleration of the %s when the resistance is %d N.' % (who, r1), [['M1', '%dg - %d = %da' % (m, r1, m)], ['A1', m23(a1, 'm s^-2')]]),
                 ('The parachute opens, and the resistance becomes %d N.\nFind the magnitude and the direction of the acceleration at this instant.' % r2, [['M1', '%d - %dg = %da' % (r2, m, m)], ['A1', m23(a2, 'm s^-2')], ['B1', 'upwards (so the %s slows down)' % who]]),
                 ('Later, the %s falls at a constant speed.\nFind the magnitude of the resistance.' % who, [['B1', '%dg = %s, because the forces balance' % (m, m23(m * G, 'N'))]])]
        out.append(w2(Q, parts, 'Compare the resistance with the weight, %dg. If it is smaller, the speed goes up. If it is bigger, the speed goes down. If they are equal, the speed is constant.' % m))
    return out

w3 = kind(WEI, GR, 'mx_wt_up_down_resist', 1680, 'Spec 8.3 with 7.3 (a ball with constant resistance; wording of Oct 2020 Paper 32 Q5)')
@F.fam
def f_w3():
    out = []
    for m, r, u in [(.5, .6, 15), (2, 3, 12), (.4, .32, 20), (1.5, 2.7, 18), (.2, .3, 10)]:
        a1, a2 = G + r / m, G - r / m; h = u * u / 2 / a1; v = math.sqrt(2 * a2 * h)
        Q = 'A ball of mass %s kg is projected vertically upwards with speed %d m s^-1 from a point A.\nThe resistance to the motion of the ball is modelled as a constant force of magnitude %s N.\nThe ball is modelled as a particle.' % (g_(m), u, g_(r))
        parts = [('Show that the deceleration of the ball as it moves upwards is %s m s^-2' % dc(a1), [['M1', '%sg + %s = %sa' % (g_(m), g_(r), g_(m))], ['A1*', 'a = %s' % dc(a1)]]),
                 ('Find the greatest height of the ball above A.', [['M1', '0 = %d^2 - 2 × %s × s' % (u, dc(a1))], ['A1', m23(h, 'm')]]),
                 ('Find the speed of the ball when it returns to A.', [['M1', 'the resistance now acts upwards: %sg - %s = %sa, so a = %s' % (g_(m), g_(r), g_(m), dc(a2))], ['M1', 'v^2 = 2 × %s × %s' % (dc(a2), n3(h))], ['A1', m23(v, 'm s^-1')]])]
        out.append(w3(Q, parts, 'Resistance always acts against the motion. It adds to the weight on the way up and works against it on the way down, so the two accelerations are different.'))
    return out

w4 = kind(WEI, WE, 'mx_wt_value_of_g', 1600, 'Oct 2021 Paper 32 Q4 (the value of g)')
@F.fam
def f_w4():
    out = []
    for ob, m, h in [('stone', 3, 20), ('ball', .4, 45), ('brick', 2.5, 5), ('bag of sand', 25, 80), ('hammer', 1.2, 31.25)]:
        t10, t98 = math.sqrt(2 * h / 10), math.sqrt(2 * h / 9.8)
        Q = 'A %s of mass %s kg is dropped from rest at a height of %s m above horizontal ground.\nThe %s is modelled as a particle falling freely under gravity.\nIn an initial model, the acceleration due to gravity is taken to be 10 m s^-2' % (ob, g_(m), g_(h), ob)
        parts = [('Use the initial model to find the weight of the %s.' % ob, [['B1', '%s × 10 = %s N' % (g_(m), dc(m * 10))]]),
                 ('Use the initial model to find the time taken for the %s to reach the ground.' % ob, [['M1', '%s = (1/2) × 10t^2' % g_(h)], ['A1', '%s s' % dc(t10)]]),
                 ('In a refined model, the acceleration due to gravity is taken to be 9.8 m s^-2\nState, without a further calculation, how this changes your answers to parts (a) and (b).', [['B1', 'the weight is smaller'], ['B1', 'the time is longer']]),
                 ('State one other refinement that would make the model more realistic.', [['B1', 'for example, include air resistance']])]
        out.append(w4(Q, parts, 'A smaller g means a smaller weight and a slower fall. The mass does not change the time in this model, because it cancels.'))
    return out

# ================================================================ 3.7.0 Language of kinematics (stops at B)
DD, SV = 'Displacement and distance', 'Speed and velocity'
l1 = kind(LAN, DD, 'mx_ln_there_and_back', 1560, 'Spec 7.1 (distance and displacement; wording of June 2024 Paper 32 Q2)')
@F.fam
def f_l1():
    out = []
    for who, d1, t1, d2, t2, u in [('Sam', 240, 60, 90, 30, 'm'), ('Ana', 500, 125, 200, 75, 'm'), ('Finn', 1200, 300, 1200, 500, 'm'), ('Maya', 84, 12, 30, 8, 'm'), ('Jon', 360, 45, 144, 27, 'm')]:
        D, s, T_ = d1 + d2, d1 - d2, t1 + t2
        Q = '%s runs %d m due east along a straight track in %d s.\n%s then turns round and runs %d m due west along the same track in %d s.\nThe time taken to turn round is ignored.' % (who, d1, t1, who, d2, t2)
        parts = [('Find the total distance that %s runs.' % who, [['B1', '%d m' % D]]), ('Find the final displacement of %s from the starting point.' % who, [['B1', '%s' % ('%d m due east' % s if s else '0 m')]]),
                 ('Find the average speed for the whole run.', [['M1', '%d ÷ %d' % (D, T_)], ['A1', '%s m s^-1' % ex(D / T_)]]),
                 ('Find the average velocity for the whole run.', [['B1', '%d ÷ %d = %s m s^-1%s' % (s, T_, ex(s / T_), ' due east' if s else '')]]),
                 ('Explain why your answers to parts (c) and (d) are different.', [['B1', 'speed uses the total distance, but velocity uses the displacement, which has a direction']])]
        out.append(l1(Q, parts, 'Distance adds up everything. Displacement only looks at where you finish compared with where you started.'))
    return out

l2 = kind(LAN, SV, 'mx_ln_vec_velocity', 1610, 'Spec 7.1 (velocity and speed as vectors; wording of June 2025 Paper 32 Q3)')
@F.fam
def f_l2():
    out = []
    for A_, B_, T_ in [((2, -3), (14, 13), 4), ((-5, 1), (10, 9), 5), ((6, 2), (-8, 50), 10), ((0, 7), (24, -11), 6), ((-4, -9), (17, 11), 2)]:
        d = (B_[0] - A_[0], B_[1] - A_[1]); v = (d[0] / T_, d[1] / T_); D2 = d[0] ** 2 + d[1] ** 2; sp = math.hypot(*v)
        P = lambda q: ijd(*q) if all(q) else vv(*q)
        Q = IJN + 'Position vectors are given relative to a fixed origin O.\nA particle P moves with constant velocity from the point A to the point B in %d seconds.\nThe position vector of A is (%s) m and the position vector of B is (%s) m.' % (T_, P(A_), P(B_))
        parts = [('Find the displacement of B from A.', [['B1', '(%s) m' % ijd(*d)]]), ('Find the distance AB.', [['M1', '√((%d)^2 + (%d)^2)' % d], ['A1', '%s m' % S_(D2)]]),
                 ('Find the velocity of P.', [['B1', '(%s) m s^-1' % ijd(*v)]]), ('Find the speed of P.', [['B1', '%s ÷ %d = %s m s^-1' % (n3(math.sqrt(D2)) if math.sqrt(D2) % 1 else dc(math.sqrt(D2)), T_, ex(sp))]]),
                 ('Find the bearing on which P is moving.', [['M1', 'uses tan with the components of the displacement'], ['A1', bt(brg(*d))]])]
        out.append(l2(Q, parts, 'Displacement is "end minus start". Velocity is a vector and keeps its i and j. Speed is its size, so it is just a number.'))
    return out

l3 = kind(LAN, SV, 'mx_ln_model_words', 1580, 'June 2019 to June 2025 Paper 32 (the words used in models)')
@F.fam
def f_l3():
    out = []
    for Q, ps in [
            ('A stone is dropped down a well. The stone is modelled as a particle falling freely under gravity.', [('particle', 'its size and any spin are ignored (its mass acts at one point)'), ('falling freely under gravity', 'the only force on it is its weight, so there is no air resistance')]),
            ('A crate is pulled across a floor by a rope. The crate is modelled as a particle, the rope as a light inextensible string and the floor as smooth.', [('light', 'the mass of the rope is ignored'), ('inextensible', 'the rope does not stretch, so the crate and the end of the rope have the same acceleration')]),
            ('A plank rests on two supports. The plank is modelled as a uniform rod.', [('uniform', 'its weight acts at its midpoint'), ('rod', 'it has length but no thickness, and it does not bend')]),
            ('Two blocks are joined by a string which passes over a pulley. The pulley is modelled as small and smooth.', [('smooth', 'there is no friction at the pulley, so the tension is the same on both sides'), ('small', 'the size of the pulley can be ignored')]),
            ('A box slides down a slope. The box is modelled as a particle and the slope as a rough plane.', [('rough', 'there is friction between the box and the slope'), ('plane', 'the slope is flat')])]:
        lim = {'A stone': ('include air resistance', 'longer'), 'A crate': None}.get(Q[:7])
        ref = {'A s': 'include air resistance', 'A c': 'include friction between the crate and the floor', 'A p': 'let the plank bend, or let the weight act at another point', 'Two': 'include friction at the pulley, or the mass of the string', 'A b': 'include air resistance'}[Q[:3]]
        parts = [('State what the word%s "%s" tell%s you about the model.' % ('s' if ' ' in w else '', w, '' if ' ' in w else 's'), [['B1', a]]) for w, a in ps]
        parts += [('Suggest one refinement that would make the model more realistic.', [['B1', 'for example, %s' % ref]]), ('Give one reason for using a simple model even though it is not exact.', [['B1', 'the calculations are easier, and the answers are often close enough']])]
        out.append(l3(Q, parts, 'Each word in a model switches something off: light means no mass, smooth means no friction, a particle has no size. Learn them, because they come up every year.'))
    return out

l4 = kind(LAN, SV, 'mx_ln_average', 1630, 'Spec 7.1 (average speed over two stages; wording of June 2024 Paper 32 Q2)')
@F.fam
def f_l4():
    out = []
    for ob, d1, v1, v2, t2 in [('car', 1200, 15, 20, 40), ('cyclist', 900, 6, 4, 50), ('train', 9000, 30, 45, 100), ('runner', 800, 5, 4, 90), ('bus', 2400, 12, 16, 50)]:
        t1 = d1 / v1; d2 = v2 * t2; D, T_ = d1 + d2, t1 + t2; av = D / T_
        Q = 'A %s travels %d m along a straight road at a constant speed of %d m s^-1\nIt then travels for %d s at a constant speed of %d m s^-1 in the same direction.'.replace('straight road', 'straight track' if ob in ('train', 'runner') else 'straight road') % (ob, d1, v1, t2, v2)
        assert abs(av - (v1 + v2) / 2) > .05
        parts = [('Find the time taken for the first part of the journey.', [['B1', '%d ÷ %d = %s s' % (d1, v1, dc(t1))]]), ('Find the average speed of the %s for the whole journey.' % ob, [['M1', 'total distance = %d + %d × %d = %d m' % (d1, v2, t2, D)], ['M1', '%d ÷ %s' % (D, dc(T_))], ['A1', '%s m s^-1' % ex(av)]]),
                 ('A student says that the average speed is (%d + %d) ÷ 2 = %s m s^-1\nExplain the mistake that the student has made.' % (v1, v2, g_((v1 + v2) / 2)), [['B1', 'the %s does not spend the same time at each speed, so the two speeds cannot just be averaged' % ob]]),
                 ('Give your answer to part (b) in km per hour.', [['B1', '%s × 3.6 = %s km per hour' % (ex(av), n3(av * 3.6))]])]
        out.append(l4(Q, parts, 'Average speed is always total distance over total time. Averaging the speeds only works when the two times are equal.'))
    return out

# ================================================================ 3.6.0 SI units (stops at B)
UC, BD = 'Units and conversions', 'Base and derived units'
u1 = kind(SIU, UC, 'mx_si_mixed', 1580, 'Spec 6.1 (units in a calculation; wording of June 2025 Paper 32 Q1)')
@F.fam
def f_u1():
    out = []
    for ob, m, mu_, kmh, T_ in [('car', 1.2, 'tonnes', 72, 8), ('lorry', 7.5, 'tonnes', 54, 20), ('ball', 160, 'grams', 90, .05), ('train', 240, 'tonnes', 108, 60), ('trolley', 850, 'grams', 9, 2)]:
        M = m * 1000 if mu_ == 'tonnes' else m / 1000; v = kmh / 3.6; a = v / T_; f = M * a; d = v * T_ / 2
        Q = 'A %s has a mass of %s %s.\nIt accelerates uniformly from rest to a speed of %d km per hour in %s seconds.' % (ob, g_(m), mu_, kmh, g_(T_))
        parts = [('Write the mass of the %s in kg.' % ob, [['B1', '%s kg' % dc(M)]]), ('Convert %d km per hour to m s^-1' % kmh, [['M1', '%d × 1000 ÷ 3600' % kmh], ['A1', '%s m s^-1' % dc(v)]]),
                 ('Find the resultant force acting on the %s, stating the units of your answer.' % ob, [['M1', 'acceleration = %s ÷ %s = %s m s^-2' % (dc(v), g_(T_), ex(a))], ['A1', '%s × %s = %s N' % (dc(M), ex(a), dc(f) if abs(f * 100 - round(f * 100)) < 1e-6 else n3(f))]]),
                 ('Find the distance travelled in this time.', [['B1', '%s m' % ex(d)]])]
        out.append(u1(Q, parts, 'F = ma only gives newtons when the mass is in kg and the acceleration is in m s^-2. Convert first, then calculate.'))
    return out

u2 = kind(SIU, BD, 'mx_si_constant', 1640, 'Spec 6.1 (the units of a constant; wording of June 2024 Paper 32 Q2)')
@F.fam
def f_u2():
    out = []
    for tx, eq, ls, rs, ans, chk in [
            ('The resistance to the motion of a car, R newtons, is modelled by R = kv^2, where v m s^-1 is the speed of the car and k is a constant.', 'k = R/v^2', 'N = kg m s^-2', 'v^2 has units m^2 s^-2', 'kg m^-1', ('R = 180 when v = 15', '0.8', 'R when v = 20', '320 N')),
            ('The tension in a spring, T newtons, is modelled by T = kx, where x metres is the extension of the spring and k is a constant.', 'k = T/x', 'N = kg m s^-2', 'x has units m', 'kg s^-2', ('T = 12 when x = 0.05', '240', 'T when x = 0.08', '19.2 N')),
            ('The resistance to the motion of a ball in oil, R newtons, is modelled by R = kv, where v m s^-1 is the speed of the ball and k is a constant.', 'k = R/v', 'N = kg m s^-2', 'v has units m s^-1', 'kg s^-1', ('R = 0.9 when v = 0.3', '3', 'R when v = 0.5', '1.5 N')),
            ('The distance fallen by a stone, s metres, is modelled by s = kt^2, where t seconds is the time and k is a constant.', 'k = s/t^2', 's has units m', 't^2 has units s^2', 'm s^-2', ('s = 19.6 when t = 2', '4.9', 's when t = 3', '44.1 m')),
            ('The power of an engine, P watts, is modelled by P = kv, where v m s^-1 is the speed and k is a constant. One watt is one newton metre per second.', 'k = P/v', 'W = N m s^-1', 'v has units m s^-1', 'N', ('P = 9000 when v = 15', '600', 'P when v = 22', '13 200 W'))]:
        parts = [('Find the units of k%s.' % ('' if ans == 'N' else ', in terms of kg, m and s where they are needed'), [['M1', '%s, and %s' % (eq, ls)], ['M1', rs], ['A1', ans]]), ('Given that %s, find the value of k.' % chk[0], [['B1', chk[1]]]), ('Use the model to find the value of %s' % chk[2], [['B1', chk[3]]])]
        out.append(u2(tx, parts, 'Both sides of an equation must have the same units. Make k the subject, then put in the units of everything else.'))
    return out

u3 = kind(SIU, BD, 'mx_si_derived_check', 1600, 'Spec 6.1 (checking an equation by its units; wording of Oct 2021 Paper 32 Q4)')
@F.fam
def f_u3():
    out = []
    for tx, good, bad, why, q in [
            ('A student cannot remember the equation for the distance travelled from rest with constant acceleration.', 's = (1/2)at^2', 's = (1/2)at', 'a × t has units m s^-1, which is a speed and not a distance', ('acceleration', 'm s^-2')),
            ('A student cannot remember the equation for the final speed of an object that starts from rest.', 'v^2 = 2as', 'v = 2as', 'a × s has units m^2 s^-2, which is a speed squared and not a speed', ('speed', 'm s^-1')),
            ('A student cannot remember the equation for the moment of a force about a point.', 'moment = force × distance', 'moment = force ÷ distance', 'the units of a moment are N m, but force ÷ distance has units N m^-1', ('force', 'kg m s^-2')),
            ('A student cannot remember the equation for density.', 'density = mass ÷ volume', 'density = mass × volume', 'density has units kg m^-3, but mass × volume has units kg m^3', ('volume', 'm^3')),
            ('A student cannot remember the equation for the weight of an object.', 'W = mg', 'W = m/g', 'm/g has units kg m^-1 s^2, which is not a force', ('weight', 'kg m s^-2'))]:
        ps = [good, bad] if len(good) % 2 else [bad, good]
        parts = [('Write down the units of %s in terms of the base units kg, m and s, where they are needed.' % q[0], [['B1', q[1]]]),
                 ('The student thinks that the equation is one of these.\n- %s\n- %s\nUse units to show that one of them must be wrong, and state which one.' % tuple(ps), [['M1', 'finds the units of both sides'], ['A1', '%s must be wrong: %s' % (bad, why)]]),
                 ('Explain why units alone cannot prove that the other equation is correct.', [['B1', 'a number such as 1/2 or 2 has no units, so it could be wrong or missing']]),
                 ('State the three SI base units that are used in mechanics.', [['B1', 'kilogram, metre and second']])]
        out.append(u3(tx, parts, 'Units can show that an equation is wrong, but not that it is right. It is a quick check to make at the end of any mechanics question.'))
    return out

u4 = kind(SIU, UC, 'mx_si_convert_all', 1560, 'Spec 6.1 (converting units; wording of June 2025 Paper 32 Q1)')
@F.fam
def f_u4():
    out = []
    for sp, den, ar, tm, mat in [(63, 2.7, 45, 2.5, 'aluminium'), (81, 7.8, 120, 1.2, 'steel'), (36, 8.9, 16, .75, 'copper'), (99, .92, 250, 3.4, 'ice'), (126, 19.3, 8, .4, 'gold')]:
        v = sp / 3.6; D = den * 1000; A_ = ar / 1e4; V = A_ * tm; M = D * V
        Q = 'A metal bar'.replace('metal bar', 'bar of %s' % mat) + ' is being moved by a lorry which travels at %d km per hour.\nThe bar has a cross-section of area %s cm^2 and a length of %s m. The density of %s is %s g cm^-3' % (sp, g_(ar), g_(tm), mat, g_(den))
        parts = [('Convert the speed of the lorry to m s^-1', [['M1', '%d × 1000 ÷ 3600' % sp], ['A1', '%s m s^-1' % dc(v)]]), ('Convert the area to m^2', [['B1', '%s ÷ 10 000 = %s m^2' % (g_(ar), '%.4f' % A_)]]), ('Convert the density to kg m^-3', [['M1', '%s ÷ 1000 × 1 000 000' % g_(den)], ['A1', '%s kg m^-3' % dc(D)]]),
                 ('Find the weight of the bar.', [['M1', 'mass = %s × %s × %s = %s kg' % (dc(D), '%.4f' % A_, g_(tm), n3(M))], ['A1', m23(M * G, 'N')]])]
        out.append(u4(Q, parts, 'There are 100 cm in a metre, so there are 100 × 100 cm^2 in a square metre and 100 × 100 × 100 cm^3 in a cubic metre.'))
    return out
