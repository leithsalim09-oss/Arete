"""Paper 3 Mechanics 5 (27 Dec 2026): more A* kinds for 3.7.3, 3.8.3 and 3.8.5, which had only four, so a second S paper asked the
same things again. See docs/paper3-guide.md. g = 9.8, and answers are given to 3 or 2 significant figures."""
import math
from sympy import Rational as R_, sqrt
from fillkit import Fill, fr, near, quad
from core import half_up
from p3kit import *
from p3kit import _svg

F = Fill(); RATE = F.RATE; register = F.register
FRI, CON, CAL = '3.8.5 Friction', '3.8.3 Connected particles', '3.7.3 Calculus in kinematics'
G = 9.8
SE = 'with no errors seen'
c1 = lambda v: '' if v == 1 else str(v)

k1 = F.kind(CAL, 'Variable acceleration', 'mz_cal_trig', 1945, 'Spec 7.4 with Pure 8.2 (a velocity with a sine, and an exact distance)')
@F.fam
def f_k1():
    out = []
    for A, w in [(2, 1), (3, 1), (6, 2), (4, 2), (5, 1)]:
        v = lambda t: A * (1 - 2 * math.sin(w * t)); T1, T2, T3 = math.pi / 6 / w, 5 * math.pi / 6 / w, math.pi / w; D = abs(quad(v, 0, T1)) + abs(quad(v, T1, T2)) + abs(quad(v, T2, T3))
        q_ = R_(A, w); ex = float(q_) * (4 * math.sqrt(3) - 4 - math.pi / 3); near(ex, D); wt = 't' if w == 1 else '%dt' % w; pi = lambda n, d: ('π' if n == 1 else '%dπ' % n) + ('/%d' % d if d > 1 else '')
        t1, t2, t3 = [pi(R_(n, d * w).p, R_(n, d * w).q) for n, d in ((1, 6), (5, 6), (1, 1))]; near(float(q_) * (w * T1 + 2 * math.cos(w * T1)) - 2 * float(q_), quad(v, 0, T1))
        res = '%s(4√3 - 4 - π/3)' % c1(q_)
        q = 'A particle P moves in a straight line. At time t seconds, where 0 ≤ t ≤ %s, the velocity of P is v m s^-1, where\nv = %d - %d sin %s\nWhen t = 0, P is at the point O.' % (t3, A, 2 * A, wt)
        parts = [('Find the values of t for which P is instantaneously at rest.', [['M1', 'sin %s = 1/2' % wt], ['A1', 't = %s and t = %s' % (t1, t2)]]),
                 ('Find the exact magnitude of the acceleration of P when it first comes to rest.', [['M1', 'a = -%d cos %s' % (2 * A * w, wt)], ['A1', '%s√3 m s^-2' % c1(A * w)]]),
                 ('Find the exact total distance travelled by P from t = 0 to t = %s' % t3, [['M1', 'integrates v'], ['A1', 's = %st + %s cos %s + c' % (c1(A), c1(2 * q_), wt)], ['M1', 'uses the times when P is at rest to split the motion into three stages'], ['M1', 'adds the sizes of the three displacements, two of which are positive and one negative'], ['A1', '%s m' % res]])]
        out.append(k1(q, parts, 'P turns round twice, so the distance is not the same as the displacement. Find how far it goes in each stage and add the sizes.'))
    return out

k2 = F.kind(CAL, 'Calculus with vectors', 'mz_cal_collide', 1950, 'Spec 7.4 with 7.3 (two particles that meet)')
@F.fam
def f_k2():
    out = []
    # P: v = (2t + a) i + (3t^2 - b) j from O.  Q: constant velocity (c i + d j) from (e, f)
    for a, b, c, T_, S_, d in [(1, 4, 8, 3, 4, 2), (2, 5, 7, 2, 3, -3), (1, 2, 6, 1, 4, 5), (3, 6, 10, 3, 4, 5), (2, 9, 9, 2, 5, -2)]:
        e = -T_ * S_; assert c - a == T_ + S_; xs = T_ * T_ + a * T_; ys = T_ ** 3 - b * T_; f_ = ys - d * T_; assert f_ and S_ ** 3 - b * S_ != f_ + d * S_
        near(c * T_ + e, xs)
        # x: t^2 + a t = c t + e -> t^2 - (T+S)t + TS = 0
        vx, vy = 2 * T_ + a, 3 * T_ * T_ - b; dot = vx * c + vy * d; ang = math.degrees(math.acos(dot / math.hypot(vx, vy) / math.hypot(c, d))); assert ang > 3
        ij = lambda x, y: '(%s%s)' % (('%si' % ('' if x == 1 else '-' if x == -1 else x)), (' + ' if y > 0 else ' - ') + ('' if abs(y) == 1 else str(abs(y))) + 'j')
        th1 = math.degrees(math.atan2(vy, vx)); th2 = math.degrees(math.atan2(d, c))
        q = 'In this question i and j are horizontal unit vectors and position vectors are given relative to a fixed origin O.\nAt time t seconds, where t ≥ 0, the velocity of a particle P is v m s^-1, where\nv = (2t + %d)i + (3t^2 - %d)j\nWhen t = 0, P is at O.\nA second particle Q moves with constant velocity %s m s^-1. When t = 0, Q is at the point with position vector %s m.' % (a, b, ij(c, d), ij(e, f_))
        parts = [('Find, in terms of t, the position vector of P and the position vector of Q at time t seconds.', [['M1', 'integrates v'], ['A1', 'P: (t^2 + %st)i + (t^3 - %st)j' % (c1(a), c1(b))], ['B1', 'Q: (%dt - %d)i + (%s)j' % (c, -e, ('%st %s %d' % ({1: '', -1: '-'}.get(d, d), '+' if f_ > 0 else '-', abs(f_))))]]),
                 ('Show that P and Q meet, and find the position vector of the point where they meet.', [['M1', 'equates the i components: t^2 - %dt + %d = 0' % (T_ + S_, T_ * S_)], ['A1', 't = %d or t = %d' % tuple(sorted((T_, S_)))], ['M1', 'checks the j components for both values of t'], ['A1', 'they agree only when t = %d, so P and Q meet at %s m' % (T_, ij(xs, ys))]]),
                 ('Find the angle between the directions in which P and Q are moving when they meet, giving your answer to the nearest degree.', [['B1', 'the velocity of P is then %s m s^-1' % ij(vx, vy)], ['M1', 'finds the angle that each velocity makes with i: %s° and %s°' % (half_up(th1, 1), half_up(th2, 1))], ['A1', '%s°' % half_up(ang, 0)]])]
        near(abs(th1 - th2), ang); assert abs(ang % 1 - .5) > .05
        out.append(k2(q, parts, 'To meet, the particles must be at the same place at the same time. One pair of components gives the possible times, and the other pair decides which of them works.'))
    return out

c1_ = F.kind(CON, 'Towing', 'mz_con_tow_hill', 1935, 'Spec 8.4 with 8.2 (towing up a hill, then the tow bar breaks)')
@F.fam
def f_c1():
    out = []
    for M, m, n, R1, R2, a, u in [(1200, 800, 14, 400, 300, .4, 12), (1500, 600, 20, 500, 200, .5, 15), (1400, 700, 10, 350, 250, .3, 10), (1000, 500, 25, 300, 200, .6, 14), (1800, 900, 12, 600, 350, .25, 11)]:
        D = (M + m) * a + (M + m) * G / n + R1 + R2; T_ = m * a + m * G / n + R2; a2 = G / n + R2 / m; s = u * u / 2 / a2; a3 = (D - R1 - M * G / n) / M; near(D - T_ - R1 - M * G / n, M * a)
        q = 'A car of mass %d kg is towing a trailer of mass %d kg up a straight road that is inclined to the horizontal at an angle θ, where sin θ = 1/%d\nThe tow bar joining them is light and parallel to the road. The resistances to the motion of the car and of the trailer are constant and have magnitudes %d N and %d N respectively.\nThe acceleration of the car and the trailer is %s m s^-2' % (M, m, n, R1, R2, g_(a))
        parts = [('Find the driving force of the engine of the car.', [['M1', 'D - %d - %d - %dg sin θ = %d × %s' % (R1, R2, M + m, M + m, g_(a))], ['A1', 'correct equation'], ['A1', m23(D, 'N')]]),
                 ('Find the tension in the tow bar.', [['M1', 'for the trailer: T - %d - %dg sin θ = %d × %s' % (R2, m, m, g_(a))], ['A1', m23(T_, 'N')]]),
                 ('When the speed is %d m s^-1 the tow bar breaks. The resistances and the driving force do not change.\nFind\n(i) the distance that the trailer moves up the road before it comes to rest,\n(ii) the acceleration of the car after the tow bar breaks.' % u, [['M1', '(i) deceleration = (%d + %dg sin θ)/%d = %s' % (R2, m, m, n3(a2))], ['M1', '0 = %d^2 - 2 × %s × s' % (u, n3(a2))], ['A1', m23(s, 'm')], ['M1', '(ii) D - %d - %dg sin θ = %da' % (R1, M, M)], ['A1', m23(a3, 'm s^-2')]])]
        out.append(c1_(q, parts, 'For the driving force, treat the car and trailer as one object. For the tension, look at the trailer alone, because it has fewer forces.'))
    return out

def three(m1, m2, m3):
    b = [L(120, 70, 330, 70), L(120, 70, 120, 172), L(330, 70, 330, 172), C(109, 62, 11, '#fff'), C(341, 62, 11, '#fff'), L(120, 70, 109, 62), L(330, 70, 341, 62), Pg([(205, 40), (245, 40), (245, 70), (205, 70)], '#fff'), T(225, 60, 'B', True), T(225, 32, '(%s)' % m2),
         L(109, 51, 205, 51), L(245, 51, 341, 51), L(98, 62, 98, 130), L(352, 62, 352, 130)]
    for x, n, m, s in ((98, 'A', m1, -1), (352, 'C', m3, 1)): b += [Pg([(x - 14, 130), (x + 14, 130), (x + 14, 158), (x - 14, 158)], '#fff'), T(x, 149, n, True), T(x + s * 20, 149, '(%s)' % m, a='start' if s > 0 else 'end')]
    return _svg(450, 178, b)

c2 = F.kind(CON, 'Pulleys', 'mz_con_three', 1955, 'Spec 8.4 with 8.6 (three particles and two strings)')
@F.fam
def f_c2():
    out = []
    for A, B, C_, mu in [(2, 4, 5, R_(1, 4)), (1, 5, 4, R_(1, 5)), (3, 6, 8, R_(1, 3)), (2, 3, 6, R_(1, 2)), (4, 5, 9, R_(2, 5))]:
        Fr = mu * B; a = (C_ - A - Fr) / R_(A + B + C_); assert a > 0; T1 = A * (1 + a) * G; T2 = C_ * (1 - a) * G; near(float(T2 - T1 - Fr * G), float(B * a * G)); v2 = 2 * a * G * 1; T1, T2 = float(T1), float(T2)
        # string BC breaks after 1 m: A pulls back: decel of A and B = (A g + mu B g)/(A+B)
        d = float((A + Fr) / R_(A + B)) * G; s = float(v2) / 2 / d
        q = 'Figure 1 shows a particle B of mass %d kg on a rough horizontal table. It is attached by two light inextensible strings to a particle A of mass %d kg and a particle C of mass %d kg. Each string passes over a small smooth pulley at an edge of the table, and A and C hang freely.\nThe coefficient of friction between B and the table is %s\nThe system is released from rest with both strings taut, and C moves down.' % (B, A, C_, fr(mu))
        parts = [('Write down an equation of motion for each of the three particles.', [['B1', 'A: S - %sg = %sa' % (c1(A), c1(A))], ['B1', 'C: %dg - T = %da' % (C_, C_)], ['M1', 'B: T - S - %s × %dg = %da' % (fr(mu), B, B)], ['A1', 'correct equation, with friction acting towards A']]),
                 ('Find the acceleration of the system and the tension in each string.', [['M1', 'adds the three equations: %dg - %sg - %s × %dg = %da' % (C_, c1(A), fr(mu), B, A + B + C_)], ['A1', 'a = %s' % m23(float(a) * G, 'm s^-2')], ['A1', 'S = %s and T = %s' % (m23(T1, 'N'), m23(T2, 'N'))]]),
                 ('When each particle has moved 1 m, the string between B and C breaks.\nFind how much further B moves before it first comes to rest, given that it does not reach the edge of the table.', [['M1', 'v^2 = 2 × %s × 1' % n3(float(a) * G)], ['M1', 'for A and B together: %sg + %s × %dg = %d × deceleration, so the deceleration is %s' % (c1(A), fr(mu), B, A + B, n3(d))], ['A1', m23(s, 'm')]])]
        out.append(c2(q, parts, 'The two strings have different tensions, because friction acts on B. After one string breaks, the other is still taut, so A and B slow down together.', diagram=three('%d kg' % A, '%d kg' % B, '%d kg' % C_)))
    return out

f1 = F.kind(FRI, 'Limiting friction', 'mz_fr_force_ratio', 1945, 'Spec 8.6 with 8.4 (the least and the greatest force along a slope)')
@F.fam
def f_f1():
    out = []
    for tn, r, m, X in [('3/4', 3, 4, 0), ('5/12', 2, 6, 0), ('4/3', 4, 5, 0), ('3/4', 2, 8, 0), ('8/15', 5, 3, 0)]:
        s, c, h = TRI[tn]; mu = R_(r - 1, r + 1) * R_(s, c); lo = R_(s, h) - mu * R_(c, h); hi = R_(s, h) + mu * R_(c, h); assert hi == r * lo
        q = 'A particle P of mass %d kg is on a rough plane that is inclined to the horizontal at an angle α, where tan α = %s\nThe coefficient of friction between P and the plane is μ\nP is held in equilibrium by a force of magnitude X newtons that acts up the plane along a line of greatest slope, as shown in Figure 1.' % (m, tn)
        parts = [('Show that the least possible value of X is %dg(sin α - μ cos α), given that μ < tan α' % m, [['B1', 'R = %dg cos α' % m], ['M1', 'P is about to slide down, so friction acts up the plane and is μR'], ['A1*', 'X + μR = %dg sin α, which gives the result, ' % m + SE]]),
                 ('The greatest possible value of X is %s the least possible value.\nFind the exact value of μ' % ('twice' if r == 2 else '%d times' % r), [['B1', 'greatest value: X = %dg(sin α + μ cos α)' % m], ['M1', 'sin α + μ cos α = %d(sin α - μ cos α)' % r], ['M1', '%dμ cos α = %s sin α, so μ = %s tan α' % (r + 1, c1(r - 1), '(%s)' % fr(R_(r - 1, r + 1)))], ['A1', 'μ = %s' % fr(mu)]]),
                 ('The force is removed. Find the acceleration of P down the plane.', [['M1', '%dg sin α - μ × %dg cos α = %da' % (m, m, m)], ['A1', m23(float(lo) * G, 'm s^-2')]])]
        out.append(f1(q, parts, 'At the least force the block is about to slide down, so friction helps to hold it. At the greatest force it is about to slide up, and friction changes direction.', diagram=slope(s / c, 'P', '%d kg' % m, force=('up', 'X N'))))
    return out

f2 = F.kind(FRI, 'Friction on inclined planes', 'mz_fr_time_ratio', 1950, 'Spec 8.6 with 7.3 (a rough slope and a smooth slope compared)')
@F.fam
def f_f2():
    out = []
    for tn, n, d in [('3/4', 2, 6), ('4/3', 2, 10), ('5/12', 3, 13), ('3/4', 3, 5), ('15/8', 2, 17)]:
        s, c, h = TRI[tn]; mu = R_(s, c) * (1 - R_(1, n * n)); a = G * s / h; ar = float(R_(s, h) - mu * R_(c, h)) * G; near(ar, a / n / n); t = math.sqrt(2 * d / ar); near(math.sqrt(2 * d / a) * n, t)
        q = 'Two planes are both inclined to the horizontal at an angle α, where tan α = %s\nOne plane is smooth. The other is rough, and the coefficient of friction between a small block and this plane is μ\nThe block is released from rest on the smooth plane and slides a distance d down a line of greatest slope in T seconds. It is then released from rest on the rough plane, and slides the same distance d in %dT seconds.' % (tn, n)
        parts = [('Show that the acceleration on the rough plane is %s of the acceleration on the smooth plane.' % ('one quarter' if n == 2 else 'one ninth'), [['M1', 'uses d = (1/2)aT^2 for each plane'], ['A1*', 'a_1 T^2 = a_2 (%dT)^2, which gives the result, ' % n + SE]]),
                 ('Hence find the exact value of μ', [['B1', 'smooth plane: a_1 = g sin α'], ['M1', 'rough plane: a_2 = g sin α - μg cos α'], ['M1', 'g sin α - μg cos α = (%s)g sin α, so μ = (%s) tan α' % (fr(R_(1, n * n)), fr(1 - R_(1, n * n)))], ['A1', 'μ = %s' % fr(mu)]]),
                 ('Given that d = %d m, find the speed of the block at the end of its slide down the rough plane.' % d, [['M1', 'v^2 = 2 × %s × %d' % (n3(ar), d)], ['A1', m23(math.sqrt(2 * ar * d), 'm s^-1')]]),
                 ('State how the answer to part (b) would change if the mass of the block were doubled, giving a reason.', [['B1', 'it would not change, because the mass cancels in the equation of motion']])]
        out.append(f2(q, parts, 'The distance and the starting speed are the same on both planes, so the acceleration depends only on the time. Mass never matters here because it cancels.'))
    return out
