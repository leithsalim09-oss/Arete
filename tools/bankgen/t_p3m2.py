"""Paper 3 Mechanics 2 (26 Dec 2026): friction, connected particles and calculus in kinematics.
Each kind twins a real 9MA0/32 question (docs/papers/paper3-mechanics.md), named in `source`. See docs/paper3-guide.md.
g = 9.8, and answers are given to 3 or 2 significant figures as the real schemes allow."""
import math
import re
from sympy import Rational as R_, symbols, diff, integrate, solve, sqrt, sstr, S as Sy
from fillkit import Fill, fr, near
from core import half_up
from p3kit import *
from p3kit import _svg

F = Fill(); RATE = F.RATE; register = F.register
FRI, CON, CAL = '3.8.5 Friction', '3.8.3 Connected particles', '3.7.3 Calculus in kinematics'
G = 9.8
dc = lambda v: g_(round(float(v), 6))
deg = lambda v: half_up(v, 1) + '°'
def mg(c, l='mg'):
    c = R_(c); return l if c == 1 else '%d%s' % (c, l) if c.q == 1 else ('%s%s/%d' if len(l) == 1 else '(%s%s)/%d') % ('' if c.p == 1 else c.p, l, c.q)
exs = lambda c, u='m': dc(c) + ' ' + u if abs(float(c) * 100 - round(float(c) * 100)) < 1e-7 else '%s %s' % (n3(c), u)

# ================================================================ 3.8.5 Friction
FH, FS, FL = 'Friction on horizontal surfaces', 'Friction on inclined planes', 'Limiting friction'
f1 = F.kind(FRI, FH, 'mx_fr_pull', 1580, 'June 2023 Paper 32 Q2')
@F.fam
def f_f1():
    out = []
    for m, P, a, nm in [(4, 25, 1.5, 'P'), (6, 40, 2.5, 'Q'), (2.5, 14, .8, 'P'), (8, 45, 1.2, 'P'), (12, 70, 2, 'Q')]:
        Fr = P - m * a; R = m * G; mu = Fr / R; assert .1 < mu < 1; v = a * 3; d = v * v / (2 * mu * G)
        Q = 'A particle %s has mass %s kg.\nThe particle is pulled along a rough horizontal plane by a horizontal force of magnitude %d N.\nThe only resistance to motion is a frictional force of magnitude F newtons, as shown in Figure 1.' % (nm, g_(m), P)
        parts = [('Find the magnitude of the normal reaction of the plane on %s' % nm, [['B1', m23(R, 'N')]]),
                 ('The particle is accelerating along the plane at %s m s^-2\nFind the value of F' % g_(a), [['M1', '%d - F = %s × %s' % (P, g_(m), g_(a))], ['A1', 'F = %s' % dc(Fr)]]),
                 ('The coefficient of friction between %s and the plane is μ\nFind the value of μ, giving your answer to 2 significant figures.' % nm, [['B1', '%s ÷ %s = %s' % (dc(Fr), n3(R), n2(mu))]]),
                 ('The %d N force is removed when the speed of %s is %s m s^-1\nFind the distance that %s moves before it comes to rest.' % (P, nm, g_(v), nm), [['M1', 'only friction acts: deceleration = %s ÷ %s = %s m s^-2' % (dc(Fr), g_(m), n3(Fr / m))], ['M1', '0 = %s^2 - 2 × %s × s' % (g_(v), n3(Fr / m))], ['A1', m23(v * v / (2 * Fr / m), 'm')]])]
        out.append(f1(Q, parts, 'Use F = ma along the plane to get the friction, then F = μR. Do not use F = μR first, because μ is what you are asked for.', diagram=floor_block(nm, '%s kg' % g_(m), force='%d N' % P, left='F N')))
    return out

f2 = F.kind(FRI, FL, 'mx_fr_limit', 1590, 'June 2024 Paper 32 Q1')
@F.fam
def f_f2():
    out = []
    for ob, m, mu, P in [('box', 6, .4, 20), ('crate', 25, .3, 60), ('parcel', 2.5, .6, 12), ('trunk', 18, .35, 50), ('sledge', 40, .25, 80)]:
        R = m * G; Fm = mu * R; a = .5; X = Fm + m * a; assert P < Fm - .5
        Q = 'A %s of mass %s kg is at rest on a rough horizontal floor.\nThe coefficient of friction between the %s and the floor is %s\nThe %s is modelled as a particle.' % (ob, g_(m), ob, g_(mu), ob)
        parts = [('Find the magnitude of the normal reaction of the floor on the %s.' % ob, [['B1', m23(R, 'N')]]),
                 ('Find the greatest possible magnitude of the frictional force acting on the %s.' % ob, [['M1', '%s × %s' % (g_(mu), n3(R))], ['A1', m23(Fm, 'N')]]),
                 ('A horizontal force of magnitude %d N is applied to the %s.\nState the magnitude of the frictional force that now acts on the %s, giving a reason.' % (P, ob, ob), [['B1', '%d N, because %d is less than %s, so the %s does not move and the forces balance' % (P, P, n3(Fm), ob)]]),
                 ('The force is increased to X newtons, and the %s now accelerates at %s m s^-2\nFind the value of X.' % (ob, g_(a)), [['M1', 'X - %s = %s × %s' % (n3(Fm), g_(m), g_(a))], ['A1', m23(X)]])]
        out.append(f2(Q, parts, 'μR is the greatest friction, not always the actual friction. If nothing moves, friction is just big enough to balance the other force.'))
    return out

f3 = F.kind(FRI, FH, 'mx_fr_dragged', 1670, 'June 2025 Paper 32 Q2')
@F.fam
def f_f3():
    out = []
    for ob, m, P, sn, mu2, v in [('box', 3, 10, (3, 4, 5), .25, 5), ('sledge', 8, 26, (5, 12, 13), .3, 3), ('crate', 5, 20, (3, 4, 5), .35, 6), ('suitcase', 12, 50, (7, 24, 25), .4, 2), ('parcel', 4, 13, (5, 12, 13), .2, 4)]:
        s, c = sn[0] / sn[2], sn[1] / sn[2]; R = m * G - P * s; R2 = m * G; d = v * v / (2 * mu2 * G)
        Q = 'A small %s B of mass %d kg is dragged in a straight line, along a rough horizontal plane, at a constant speed by a force of magnitude %d N.\nThe line of action of the force makes an angle α with the plane, where sin α = %d/%d, as shown in Figure 1.' % (ob, m, P, sn[0], sn[2])
        parts = [('Show that the magnitude of the normal reaction of the plane on the %s is %s N, to 3 significant figures.' % (ob, n3(R)), [['M1', 'vertically: R + %d sin α = %dg' % (P, m)], ['A1', 'correct equation'], ['A1*', 'R = %s - %s = %s' % (n3(m * G), dc(P * s), n3(R))]]),
                 ('At the instant when B is at the point O on the plane, the force of magnitude %d N is removed.\nDescribe the motion of the %s after the force is removed.' % (P, ob), [['B1', 'it slows down with constant deceleration until it stops']]),
                 ('Find the magnitude of the normal reaction of the plane on the %s after the force is removed.' % ob, [['B1', '%dg = %s' % (m, m23(R2, 'N'))]]),
                 ('The speed of the %s as it passes through O is %d m s^-1 and it comes to rest at the point X on the plane.\nThe coefficient of friction between the %s and the plane is now modelled as %s and the %s is modelled as a particle.\nUse the model to find the length OX.' % (ob, v, ob, g_(mu2), ob), [['M1', 'along the plane: -%s × %dg = %da' % (g_(mu2), m, m)], ['A1', 'a = -%s' % dc(mu2 * G)], ['M1', '0 = %d^2 - 2 × %s × OX' % (v, dc(mu2 * G))], ['A1', 'OX = %s' % m23(d, 'm')]]),
                 ('State one limitation of the model, apart from ignoring air resistance, that could affect your answer to part (d).', [['B1', 'for example, the friction may not be constant, or the size of the %s is ignored' % ob]])]
        out.append(f3(Q, parts, 'Pulling upwards takes some of the weight off the plane, so R is less than mg. When the force goes, R goes back to mg.', diagram=floor_block('B', '%d kg' % m, force='%d N' % P, ang='α', a=math.asin(s))))
    return out

f4 = F.kind(FRI, FS, 'mx_fr_slope_basic', 1680, 'June 2024 Paper 32 Q3')
@F.fam
def f_f4():
    out = []
    for ob, m, tn, mu, d in [('package', 2, '3/4', '1/4', 3), ('block', 5, '4/3', '1/2', 4), ('parcel', 3, '5/12', '1/6', 6), ('brick', 4, '3/4', '1/3', 2), ('box', 10, '8/15', '1/5', 5)]:
        s, c, k = TRI[tn]; m_ = R_(mu); af = R_(s, k) - m_ * R_(c, k); a = float(af) * G; v = math.sqrt(2 * a * d); assert a > 0
        Q = 'A %s of mass %d kg slides down a line of greatest slope of a rough plane.\nThe plane is inclined to the horizontal at an angle α, where tan α = %s, as shown in Figure 1.\nThe coefficient of friction between the %s and the plane is μ\nThe %s is modelled as a particle.' % (ob, m, tn, ob, ob)
        parts = [('Find, in terms of g, the magnitude of the normal reaction of the plane on the %s.' % ob, [['M1', 'R = %dg cos α' % m], ['A1', 'R = %s' % mg(R_(m * c, k), 'g')]]),
                 ('Show that the acceleration of the %s down the plane is (g(%d - %sμ))/%d' % (ob, s, c, k), [['M1', 'down the plane: %dg sin α - F = %da' % (m, m)], ['A1', 'correct equation'], ['M1', 'uses F = μR'], ['A1*', 'divides by %d and reaches the printed answer' % m]]),
                 ('Given that μ = %s and the %s starts from rest, find its speed when it has moved %d m.' % (mu, ob, d), [['M1', 'a = %s, and v^2 = 2 × %s × %d' % (n3(a), n3(a), d)], ['A1', m23(v, 'm s^-1')]]),
                 ('If μ = %s instead, describe what would happen when the %s is placed at rest on the plane.' % (fr(R_(s, c) + R_(1, 4)), ob), [['B1', 'it would stay at rest, because μ is more than tan α']])]
        out.append(f4(Q, parts, 'The mass cancels, so the acceleration depends only on the slope and μ. If the formula gives a negative value, the object does not move at all.', diagram=slope(s / c, '', '%d kg' % m)))
    return out

f5 = F.kind(FRI, FL, 'mx_fr_about_to_slide', 1740, 'Oct 2020 Paper 32 Q1')
@F.fam
def f_f5():
    out = []
    for ob, m, tn, m2 in [('brick', 'm', '3/4', '2m'), ('block', 'm', '5/12', '3m'), ('stone', 'M', '8/15', '2M'), ('crate', 'M', '7/24', '4M'), ('box', 'm', '4/3', '5m')]:
        s, c, k = TRI[tn]; mu = R_(s, c); a2 = 0; F1 = R_(2 * s, k)
        Q = 'A rough plane is inclined to the horizontal at an angle α, where tan α = %s\nA %s P of mass %s is placed on the plane, as shown in Figure 1.\nThe coefficient of friction between P and the plane is μ\nThe %s is in equilibrium and on the point of sliding down the plane.\nThe %s is modelled as a particle.\nUsing the model,' % (tn, ob, m, ob, ob)
        parts = [('find, in terms of %s and g, the magnitude of the normal reaction of the plane on P,' % m, [['M1', 'R = %sg cos α' % m], ['A1', 'R = %s' % mg(R_(c, k), m + 'g')]]),
                 ('show that μ = %s' % fr(mu), [['M1', 'up the plane: F = %sg sin α' % m], ['A1', 'F = %s' % mg(R_(s, k), m + 'g')], ['M1', 'uses F = μR'], ['A1*', 'μ = tan α = %s' % fr(mu)]]),
                 ('For parts (c) and (d), you are not required to do any further calculations.\nP is now removed from the plane and a much heavier %s Q, of mass %s, is placed on it.\nThe coefficient of friction between Q and the plane is also %s\nExplain why Q also stays at rest.' % (ob, m2, fr(mu)), [['B1', 'the mass cancels: the component of the weight down the plane and the greatest friction both go up in the same ratio']]),
                 ('Q is now projected down the plane, along a line of greatest slope, with speed 0.5 m s^-1\nDescribe the motion of Q, giving a reason for your answer.', [['B1', 'it moves down the plane at a constant speed of 0.5 m s^-1'], ['B1', 'because the friction still equals the component of the weight down the plane, so the resultant force is zero']])]
        out.append(f5(Q, parts, 'On the point of sliding with no other force always gives μ = tan α, whatever the mass. That one fact answers parts (b), (c) and (d).', diagram=slope(s / c, 'P')))
    return out

f6 = F.kind(FRI, FH, 'mx_fr_handle', 1780, 'June 2018 Paper 3 Q7')
@F.fam
def f_f6():
    out = []
    for ob, m, P, tn, mu in [('crate', 20, 120, '5/12', '1/4'), ('trolley', 15, 80, '3/4', '1/5'), ('sledge', 30, 130, '5/12', '1/5'), ('suitcase', 12, 75, '7/24', '3/10'), ('box', 10, 60, '3/4', '1/4')]:
        s, c, k = TRI[tn]; mu_ = float(R_(mu)); R = m * G - P * s / k; a = (P * c / k - mu_ * R) / m; R2 = m * G + P * s / k; a2 = (P * c / k - mu_ * R2) / m; assert a > 0 and a2 > 0
        Q = 'A %s of mass %d kg is pulled along rough horizontal ground by a force of magnitude %d N acting on its handle.\nThe handle is inclined at an angle α to the horizontal, where tan α = %s, as shown in Figure 1.\nThe coefficient of friction between the %s and the ground is %s\nThe %s is modelled as a particle.' % (ob, m, P, tn, ob, mu, ob)
        parts = [('Using this model, find the acceleration of the %s.' % ob, [['M1', 'vertically: R + %d sin α = %dg' % (P, m)], ['A1', 'R = %s' % n3(R)], ['M1', 'horizontally: %d cos α - F = %da' % (P, m)], ['A1', 'correct equation'], ['B1', 'uses F = %s × R' % mu], ['A1', m23(a, 'm s^-2')]]),
                 ('The %s is now pushed along the same ground by a force of the same size acting along the handle, which is still at the angle α to the horizontal, with the force acting downwards.\nExplain, without a calculation, why the acceleration is now less than in part (a).' % ob, [['M1', 'the force now has a downward component, so the normal reaction is greater'], ['A1', 'the friction is therefore greater, and the horizontal component is the same, so the acceleration is less']])]
        out.append(f6(Q, parts, 'R is not mg here, because the force on the handle has a vertical part. Pulling lifts, so R is smaller. Pushing presses down, so R is bigger.', diagram=floor_block('', '%d kg' % m, force='%d N' % P, ang='α', a=math.atan2(s, c))))
    return out

f7 = F.kind(FRI, FS, 'mx_fr_held_then_released', 1840, 'June 2022 Paper 32 Q2')
@F.fam
def f_f7():
    out = []
    for m, tn, X, mu in [(4, '3/4', 20, '1/2'), (3, '3/4', 30, '1/4'), (5, '4/3', 40, '3/5'), (2, '5/12', 4, '1/5'), (6, '3/4', 60, '1/3')]:
        s, c, k = TRI[tn]; mu_ = float(R_(mu)); s_, c_ = s / k, c / k; R = m * G * c_ + X * s_; Fr = m * G * s_ - X * c_; a = G * (s_ - mu_ * c_); assert abs(Fr) > .8 and abs(Fr) < mu_ * R and a > 0
        Q = 'A rough plane is inclined to the horizontal at an angle α, where tan α = %s\nA small block B of mass %d kg is held in equilibrium on the plane by a horizontal force of magnitude %d newtons, as shown in Figure 1.\nThe force acts in a vertical plane which contains a line of greatest slope of the inclined plane.\nThe block B is modelled as a particle.' % (tn, m, X)
        parts = [('Using the model, find the magnitude of the frictional force acting on B, and state its direction.', [['M1', 'parallel to the plane: %dg sin α and %d cos α both used' % (m, X)], ['A1', 'F = %s - %s' % (n3(m * G * s_), dc(X * c_)) if Fr > 0 else 'F = %s - %s' % (dc(X * c_), n3(m * G * s_))], ['A1', m23(abs(Fr), 'N')], ['B1', '%s the plane' % ('up' if Fr > 0 else 'down')]]),
                 ('Find the magnitude of the normal reaction of the plane on B.', [['M1', 'R = %dg cos α + %d sin α' % (m, X)], ['A1', m23(R, 'N')]]),
                 ('The horizontal force is now removed and B moves down the plane.\nGiven that the coefficient of friction between B and the plane is %s, find the acceleration of B down the plane.' % mu, [['M1', 'R is now %dg cos α' % m], ['A1', 'R = %s' % n3(m * G * c_)], ['M1', '%dg sin α - F = %da' % (m, m)], ['A1', 'correct equation'], ['M1', 'uses F = %s × R' % mu], ['A1', m23(a, 'm s^-2')]])]
        out.append(f7(Q, parts, 'The horizontal push also presses B into the plane. When the push goes, work out R again from scratch, because it has changed.', diagram=slope(s / c, 'B', '%d kg' % m, force=('push', '%d N' % X))))
    return out

f8 = F.kind(FRI, FL, 'mx_fr_range', 1960, 'Spec 8.6 (least and greatest force on a slope; layout of June 2022 Paper 32 Q2)')
@F.fam
def f_f8():
    out = []
    for tn, mu, m in [('3/4', '1/3', 5), ('4/3', '1/2', 4), ('3/4', '1/4', 8), ('5/12', '1/5', 10), ('12/5', '1/3', 3)]:
        t_, m_ = R_(tn), R_(mu); lo, hi = (t_ - m_) / (1 + m_ * t_), (t_ + m_) / (1 - m_ * t_); assert 0 < lo < hi; s, c, k = TRI[tn]
        near(math.tan(math.atan(float(t_)) - math.atan(float(m_))), lo); near(math.tan(math.atan(float(t_)) + math.atan(float(m_))), hi)
        Q = 'A particle P of mass %d kg is held in equilibrium on a rough plane by a horizontal force of magnitude X newtons, as shown in Figure 1.\nThe force acts in a vertical plane which contains a line of greatest slope of the plane.\nThe plane is inclined to the horizontal at an angle α, where tan α = %s\nThe coefficient of friction between P and the plane is %s' % (m, tn, mu)
        parts = [('Show that P could not stay in equilibrium without the horizontal force.', [['M1', 'compares %dg sin α with the greatest friction, %s × %dg cos α' % (m, mu, m)], ['A1', 'tan α = %s is more than %s, so P would slide down' % (tn, mu)]]),
                 ('Find the least possible value of X.', [['M1', 'at right angles to the plane: R = %dg cos α + X sin α' % m], ['M1', 'P is about to slide down, so friction acts up the plane: X cos α + F = %dg sin α' % m], ['A1', 'both equations correct'], ['dM1', 'uses F = %s × R and solves for X' % mu], ['A1', 'X = %s = %s' % (mg(m * lo, 'g'), m23(m * float(lo) * G))]]),
                 ('Find the greatest possible value of X.', [['M1', 'P is about to slide up, so friction acts down the plane: X cos α = %dg sin α + F' % m], ['dM1', 'uses the same R with F = %s × R' % mu], ['A1', 'X = %s = %s' % (mg(m * hi, 'g'), m23(m * float(hi) * G))]])]
        out.append(f8(Q, parts, 'Least X means friction is helping to hold P up. Greatest X means friction is acting down the plane. Only the sign of F changes.', diagram=slope(s / c, 'P', '%d kg' % m, force=('push', 'X N'))))
    return out

f9 = F.kind(FRI, FH, 'mx_fr_best_angle', 2060, 'Spec 8.6 with 5.6 (least force to drag a box; set-up of June 2018 Paper 3 Q7)')
@F.fam
def f_f9():
    out = []
    for ob, m, mu in [('box', 20, '3/4'), ('crate', 30, '5/12'), ('sledge', 25, '7/24'), ('trunk', 16, '8/15'), ('block', 12, '4/3')]:
        s, c, k = TRI[mu]; P = R_(s, k); th = math.degrees(math.atan2(s, c)); val = m * G * s / k; near(val, min(float(R_(mu)) * m * G / (math.cos(x / 1e4) + float(R_(mu)) * math.sin(x / 1e4)) for x in range(1, 15700)), 1e-4)
        Q = 'A %s of mass %d kg is pulled along rough horizontal ground by a rope.\nThe rope is inclined at an angle θ to the horizontal, where 0 < θ < 90°, and the tension in the rope is T newtons, as shown in Figure 1.\nThe coefficient of friction between the %s and the ground is %s\nThe %s moves at a constant speed. It is modelled as a particle and the rope is modelled as a light string.' % (ob, m, ob, mu, ob)
        parts = [('Show that T = (%dg)/(%d cos θ + %d sin θ)' % (m * s, c, s), [['M1', 'vertically: R + T sin θ = %dg' % m], ['M1', 'horizontally: T cos θ = F'], ['A1', 'both equations correct'], ['M1', 'uses F = %s × R' % mu], ['A1*', 'T(cos θ + (%s) sin θ) = %s, then multiplies by %d' % (mu, mg(R_(m * s, c), 'g'), c)]]),
                 ('Express %d cos θ + %d sin θ in the form R cos(θ - β), where R > 0 and 0 < β < 90°\nGive the value of β to one decimal place.' % (c, s), [['B1', 'R = √(%d^2 + %d^2) = %d' % (c, s, k)], ['M1', 'tan β = %s' % mu], ['A1', 'β = %s' % deg(th)]]),
                 ('Hence find the least possible value of T and the value of θ for which it occurs.', [['M1', 'T is least when the bottom is greatest, so cos(θ - β) = 1'], ['A1', 'T = %s = %s' % (mg(R_(m * s, k), 'g'), m23(val))], ['A1', 'θ = %s' % deg(th)]])]
        out.append(f9(Q, parts, 'Pulling at an angle lifts the load a little, which cuts the friction. The best angle has tan θ = μ, and it comes from the greatest value of the R cos form.', diagram=floor_block('', '%d kg' % m, force='T N', ang='θ')))
    return out

f10 = F.kind(FRI, FS, 'mx_fr_up_back_ratio', 1990, 'Spec 8.6 with 7.3 (up and back down, in letters; layout of Oct 2020 Paper 32 Q1)')
@F.fam
def f_f10():
    out = []
    for tn, r in [('3/4', 2), ('4/3', 2), ('5/12', 3), ('3/4', 3), ('12/5', 2)]:
        t_ = R_(tn); mu = t_ * R_(r * r - 1, r * r + 1); s, c, k = TRI[tn]; a1 = R_(s, k) + mu * R_(c, k); a2 = R_(s, k) - mu * R_(c, k); assert a1 == a2 * r * r; d = 1 / (2 * a1)
        half = {2: 'half', 3: 'one third of'}[r]
        Q = 'A particle P of mass m is projected with speed U from a point A on a rough plane. It moves up a line of greatest slope of the plane.\nThe plane is inclined to the horizontal at an angle α, where tan α = %s\nThe coefficient of friction between P and the plane is μ\nP comes to instantaneous rest at the point B and then slides back down to A.\nThe speed of P when it returns to A is %s its original speed.' % (tn, half if r == 2 else 'one third of')
        Q = Q.replace('is half its', 'is half of its')
        parts = [('Show that, while P is moving up the plane, its deceleration is (g(%d + %dμ))/%d' % (s, c, k), [['M1', 'mg sin α + F = ma, with friction acting down the plane'], ['M1', 'uses F = μmg cos α'], ['A1*', 'divides by m and uses sin α = %d/%d and cos α = %d/%d' % (s, k, c, k)]]),
                 ('Find the value of μ', [['B1', 'moving down: a = (g(%d - %dμ))/%d' % (s, c, k)], ['M1', 'the same distance AB in v^2 = u^2 + 2as for both stages'], ['A1', 'U^2 = 2 × AB × (g(%d + %dμ))/%d and U^2/%d = 2 × AB × (g(%d - %dμ))/%d' % (s, c, k, r * r, s, c, k)], ['dM1', 'divides: %d + %dμ = %d(%d - %dμ)' % (s, c, r * r, s, c)], ['A1', 'μ = %s' % fr(mu)]]),
                 ('Find AB in terms of U and g.', [['M1', 'deceleration going up = %s' % mg(a1, 'g')], ['A1', 'AB = U^2/(2 × %s) = %s' % (mg(a1, 'g'), ('(%sU^2)/(%sg)' % ('' if d.p == 1 else d.p, '' if d.q == 1 else d.q)) if d.q > 1 else '(%sU^2)/g' % ('' if d.p == 1 else d.p))]])]
        out.append(f10(Q, parts, 'Friction changes direction at the top, so there are two different accelerations over the same distance. Dividing the two equations removes the distance, U and g together.'))
    return out

f11 = F.kind(FRI, FS, 'mx_fr_slope_then_floor', 1930, 'Spec 8.6 with 7.3 (a slope and then level ground; layout of June 2025 Paper 32 Q2)')
@F.fam
def f_f11():
    out = []
    for ob, tn, mu, d in [('sledge', '3/4', '1/4', 10), ('box', '4/3', '1/2', 6), ('block', '5/12', '1/6', 12), ('parcel', '3/4', '1/3', 5), ('case', '8/15', '1/5', 9)]:
        s, c, k = TRI[tn]; m_ = R_(mu); a = R_(s, k) - m_ * R_(c, k); x = a * d / m_; v = math.sqrt(2 * float(a) * G * d); near(float(x), v * v / (2 * float(m_) * G)); t = v / (float(a) * G) + v / (float(m_) * G)
        Q = 'A %s of mass m slides from rest down a line of greatest slope of a rough plane, from the point A to the point B at the bottom of the plane, where AB = %d m.\nThe plane is inclined to the horizontal at an angle α, where tan α = %s\nThe %s then moves along rough horizontal ground until it comes to rest at the point C.\nThe coefficient of friction between the %s and both surfaces is %s\nIn a model, the %s is a particle and its speed does not change as it passes from the plane to the ground.\nUsing the model,' % (ob, d, tn, ob, ob, mu, ob)
        parts = [('show that the acceleration of the %s as it moves down the plane is %s' % (ob, mg(a, 'g')), [['B1', 'R = mg cos α'], ['M1', 'mg sin α - %s × mg cos α = ma' % mu], ['A1*', 'reaches %s, with m cancelled' % mg(a, 'g')]]),
                 ('find the distance BC,', [['M1', 'at B: v^2 = 2 × %s × %d' % (mg(a, 'g'), d)], ['M1', 'on the ground the deceleration is %s' % mg(m_, 'g')], ['M1', '0 = v^2 - 2 × %s × BC' % mg(m_, 'g')], ['A1', 'BC = %s m' % (dc(x) if x.q in (1, 2, 4, 5, 10) else '%s or %s' % (fr(x), n3(x)))]]),
                 ('find the total time taken by the %s to move from A to C.' % ob, [['M1', 'v = %s, and t = v/a for each stage' % n3(v)], ['A1', '%s and %s' % (n3(v / (float(a) * G)), n3(v / (float(m_) * G)))], ['A1', m23(t, 's')]]),
                 ('In reality the %s loses some speed at B.\nState the effect of this on the distance BC.' % ob, [['B1', 'BC would be smaller']])]
        out.append(f11(Q, parts, 'R changes from mg cos α to mg at the bottom, so the friction changes too. Keep v^2 in terms of g and it cancels when you find BC.'))
    return out

# ================================================================ 3.8.3 Connected particles
PU, TO = 'Pulleys', 'Towing'
c1 = F.kind(CON, TO, 'mx_con_tow', 1600, 'June 2025 Paper 32 Q1')
@F.fam
def f_c1():
    out = []
    for car, tr, M, m, r1, r2, a in [('car', 'trailer', 1200, 400, 350, 150, .8), ('van', 'trailer', 2000, 600, 500, 200, .5), ('tractor', 'cart', 3500, 900, 800, 450, .4), ('car', 'caravan', 1500, 1100, 400, 350, .6), ('truck', 'boat', 2400, 750, 620, 280, 1.2)]:
        D = (M + m) * a + r1 + r2; T_ = m * a + r2; near(D - T_ - r1, M * a)
        Q = 'A %s of mass %d kg is towing a %s of mass %d kg along a straight horizontal road.\nThe two vehicles are joined by a light rod which is parallel to the road.\nThe resistances to the motion of the %s and the %s have constant magnitudes %d N and %d N respectively.\nThe %s and the %s have an acceleration of %s m s^-2\nThe vehicles are modelled as particles.' % (car, M, tr, m, car, tr, r1, r2, car, tr, g_(a))
        parts = [('Find the driving force of the engine of the %s.' % car, [['M1', 'both vehicles together: D - %d - %d = %d × %s' % (r1, r2, M + m, g_(a))], ['A1', 'correct equation'], ['A1', '%s N' % g_(D)]]),
                 ('Find the tension in the rod.', [['M1', '%s only: T - %d = %d × %s' % (tr, r2, m, g_(a))], ['A1', '%s N' % g_(T_)]]),
                 ('State how you have used the fact that the vehicles are joined by a rod that does not stretch.', [['B1', 'the %s and the %s have the same acceleration' % (car, tr)]])]
        out.append(c1(Q, parts, 'Treat both vehicles as one object to find the driving force, because the tension then cancels. Use one vehicle alone to find the tension.'))
    return out

def two_hang(n1, m1, n2, m2, floor=None):
    b = [L(120, 20, 300, 20, 2), L(210, 20, 210, 52), C(210, 52, 24, '#fff'), C(210, 52, 2, '#000'), L(186, 52, 186, 135), L(234, 52, 234, 135)]
    for x, n, m, a_, dx in ((186, n1, m1, 'end', -20), (234, n2, m2, 'start', 20)): b += [Pg([(x - 13, 135), (x + 13, 135), (x + 13, 161), (x - 13, 161)], '#fff'), T(x, 153, n, True), T(x + dx, 153, '(%s)' % m, a=a_)]
    if floor: b += [L(110, 215, 310, 215)] + [L(x, 215, x - 8, 223, .8) for x in range(122, 311, 13)] + [L(234, 163, 234, 213, .9, ar=True), L(234, 213, 234, 163, .9, ar=True), T(242, 193, floor, a='start')]
    return _svg(420, 232 if floor else 172, b)

def table(m1, m2, rough=False, h=None):
    b = [L(60, 70, 300, 70, 2), L(300, 70, 300, 205), C(311, 60, 12, '#fff'), L(300, 70, 311, 60), Pg([(120, 44), (150, 44), (150, 70), (120, 70)], '#fff'), T(135, 62, 'P', True), T(135, 34, '(%s)' % m1), L(150, 48, 311, 48), L(323, 60, 323, 125), Pg([(310, 125), (336, 125), (336, 151), (310, 151)], '#fff'), T(323, 143, 'Q', True), T(343, 143, '(%s)' % m2, a='start')]
    if h: b += [L(300, 205, 400, 205), L(323, 153, 323, 203, .9, ar=True), L(323, 203, 323, 153, .9, ar=True), T(331, 183, h, a='start')]
    return _svg(420, 215, b)

c2 = F.kind(CON, PU, 'mx_con_hang', 1620, 'Spec 8.4 (two hanging particles; wording of June 2019 Paper 32 Q3)')
@F.fam
def f_c2():
    out = []
    for m1, m2, d in [(2, 3, 1.5), (4, 7, 2), (1.5, 2.5, .8), (5, 6, 1), (3, 8, 1.2)]:
        a = (m2 - m1) * G / (m1 + m2); T_ = 2 * m1 * m2 * G / (m1 + m2); v = math.sqrt(2 * a * d); near(m2 * G - T_, m2 * a)
        Q = 'Two small balls, P and Q, have masses %s kg and %s kg respectively.\nThe balls are attached to the ends of a light inextensible string which passes over a small smooth fixed pulley.\nThe system is held at rest with the string taut and the hanging parts of the string vertical, as shown in Figure 1.\nThe system is released from rest and Q moves downwards.\nThe balls are modelled as particles moving without air resistance.' % (g_(m1), g_(m2))
        parts = [('Write down an equation of motion for P and an equation of motion for Q.', [['B1', 'P: T - %sg = %sa' % (g_(m1), g_(m1))], ['B1', 'Q: %sg - T = %sa' % (g_(m2), g_(m2))]]),
                 ('Find the acceleration of the balls.', [['M1', 'adds the equations: %sg = %sa' % (g_(m2 - m1) if m2 - m1 != 1 else '', g_(m1 + m2))], ['A1', m23(a, 'm s^-2')]]),
                 ('Find the tension in the string.', [['M1', 'puts a into one of the equations'], ['A1', m23(T_, 'N')]]),
                 ('Find the speed of Q when it has moved %s m, given that P has not reached the pulley.' % g_(d), [['M1', 'v^2 = 2 × %s × %s' % (n3(a), g_(d))], ['A1', m23(v, 'm s^-1')]]),
                 ('State what the word "smooth" tells you about the pulley.', [['B1', 'there is no friction at the pulley, so the tension is the same on both sides']])]
        out.append(c2(Q, parts, 'Write F = ma for each ball in the direction it moves. The tension has the same size in both, so adding the equations removes it.', diagram=two_hang('P', '%s kg' % g_(m1), 'Q', '%s kg' % g_(m2))))
    return out

c3 = F.kind(CON, PU, 'mx_con_table', 1660, 'Oct 2021 Paper 32 Q2 (on a table)')
@F.fam
def f_c3():
    out = []
    for m1, m2, Fr, h in [(5, 2, 6, 1), (4, 3, 10, .9), (8, 5, 14, 1.5), (3, 1.5, 4, .7), (6, 4, 12, 1.2)]:
        a = (m2 * G - Fr) / (m1 + m2); T_ = m2 * (G - a); t = math.sqrt(2 * h / a); near(T_ - Fr, m1 * a); mu = Fr / (m1 * G)
        Q = 'A block P of mass %s kg is on a rough horizontal table. It is attached to a small ball Q of mass %s kg by a light inextensible string which passes over a small smooth pulley fixed at the edge of the table. Q hangs freely, as shown in Figure 1.\nThe system is released from rest with the string taut. A constant frictional force of magnitude %d N acts on P as it moves.\nThe block and the ball are modelled as particles.' % (g_(m1), g_(m2), Fr)
        parts = [('Find the acceleration of the system.', [['M1', 'P: T - %d = %sa' % (Fr, g_(m1))], ['A1', 'Q: %sg - T = %sa' % (g_(m2), g_(m2))], ['A1', m23(a, 'm s^-2')]]),
                 ('Find the tension in the string.', [['M1', 'puts a into one of the equations'], ['A1', m23(T_, 'N')]]),
                 ('Q reaches the floor after falling %s m, before P reaches the pulley.\nFind the time taken for Q to reach the floor.' % g_(h), [['M1', '%s = (1/2) × %s × t^2' % (g_(h), n3(a))], ['A1', m23(t, 's')]]),
                 ('Find the coefficient of friction between P and the table.', [['M1', '%d ÷ %sg' % (Fr, g_(m1))], ['A1', m23(mu)]])]
        out.append(c3(Q, parts, 'P moves along and Q moves down, but the size of the acceleration is the same for both. Only the weight of Q drives the motion.', diagram=table('%s kg' % g_(m1), '%s kg' % g_(m2), h='%s m' % g_(h))))
    return out

c4 = F.kind(CON, TO, 'mx_con_brake', 1760, 'Spec 8.4 (braking while towing; wording of June 2025 Paper 32 Q1)')
@F.fam
def f_c4():
    out = []
    for M, m, r1, r2, u, d in [(1500, 900, 400, 200, 20, 80), (1200, 600, 300, 150, 15, 45), (2000, 1000, 500, 350, 18, 54), (1800, 800, 450, 250, 25, 125), (1400, 700, 380, 120, 12, 30)]:
        a = u * u / (2 * d); B = (M + m) * a - r1 - r2; Th = m * a - r2; assert B > 0 and Th > 0; near(M * a, B + r1 - Th)
        Q = 'A car of mass %d kg is towing a trailer of mass %d kg along a straight horizontal road. The tow bar joining them is light and parallel to the road.\nThe resistances to the motion of the car and the trailer have constant magnitudes %d N and %d N respectively.\nThe car and trailer are moving at %d m s^-1 when the driver applies the brakes of the car. The brakes produce a constant force of magnitude B newtons on the car, and the vehicles come to rest in a distance of %d m.\nThe vehicles are modelled as particles.' % (M, m, r1, r2, u, d)
        parts = [('Show that the deceleration of the vehicles is %s m s^-2' % g_(a), [['M1', '0 = %d^2 - 2 × a × %d' % (u, d)], ['A1*', 'a = %s' % g_(a)]]),
                 ('Find the value of B.', [['M1', 'both vehicles: B + %d + %d = %d × %s' % (r1, r2, M + m, g_(a))], ['A1', 'correct equation'], ['A1', 'B = %s' % g_(B)]]),
                 ('Find the magnitude of the force in the tow bar while the brakes are on, and state whether it is a tension or a thrust.', [['M1', 'trailer: %d + S = %d × %s' % (r2, m, g_(a))], ['A1', '%s N' % g_(Th)], ['B1', 'a thrust, because the tow bar has to push back on the trailer to slow it down']]),
                 ('State one limitation of modelling the resistances as constant.', [['B1', 'in reality the resistances get smaller as the speed falls']])]
        out.append(c4(Q, parts, 'When the car brakes, the trailer still wants to keep going. The bar pushes back on it, so the force in the bar is a thrust and not a tension.'))
    return out

c5 = F.kind(CON, PU, 'mx_con_floor_stop', 1840, 'June 2019 Paper 32 Q3 (hanging particles)')
@F.fam
def f_c5():
    out = []
    for m1, m2, h in [(2, 5, 1.4), (3, 4, 2.1), (1, 1.5, 1), (4, 6, .8), (2.5, 4.5, 1.05)]:
        a = (m2 - m1) * G / (m1 + m2); v2 = 2 * a * h; ex = v2 / (2 * G); H = 2 * h + ex; t = 2 * math.sqrt(v2) / G; T_ = m1 * (G + a); near(m2 * G - T_, m2 * a)
        Q = 'Two particles P and Q have masses %s kg and %s kg respectively. They are attached to the ends of a light inextensible string which passes over a small smooth fixed pulley.\nThe particles are held at rest with the string taut and the hanging parts vertical. Each particle is %s m above horizontal ground, as shown in Figure 1.\nThe system is released from rest. When Q hits the ground it does not bounce, and P does not reach the pulley in the motion that follows.' % (g_(m1), g_(m2), g_(h))
        parts = [('Find the tension in the string while Q is falling.', [['M1', 'P: T - %sg = %sa' % (g_(m1), g_(m1) if m1 != 1 else '')], ['A1', 'Q: %sg - T = %sa' % (g_(m2), g_(m2))], ['dM1', 'solves: a = %s' % n3(a)], ['A1', m23(T_, 'N')]]),
                 ('Find the greatest height of P above the ground.', [['M1', 'speed when Q lands: v^2 = 2 × %s × %s = %s' % (n3(a), g_(h), n3(v2))], ['M1', 'the string is then slack, so P moves freely: 0 = v^2 - 2 × 9.8 × s'], ['A1', 's = %s' % n3(ex)], ['A1', '2 × %s + %s = %s' % (g_(h), n3(ex), m23(H, 'm'))]]),
                 ('Find the length of time for which the string is slack.', [['M1', 'P goes up and comes back to the same level: t = 2v ÷ 9.8'], ['A1', m23(t, 's')]])]
        out.append(c5(Q, parts, 'P has already risen %s m when Q lands, and it started %s m up. Add the free flight on top of both of those.' % (g_(h), g_(h)), diagram=two_hang('P', '%s kg' % g_(m1), 'Q', '%s kg' % g_(m2), '%s m' % g_(h))))
    return out

c6 = F.kind(CON, PU, 'mx_con_slope_pull', 1870, 'Oct 2021 Paper 32 Q2')
@F.fam
def f_c6():
    out = []
    for tn, mu, k in [('3/4', '1/4', 2), ('4/3', '1/3', 3), ('5/12', '1/5', 2), ('3/4', '1/2', 3), ('8/15', '1/4', 2)]:
        s, c, h = TRI[tn]; m_ = R_(mu); fr_ = m_ * R_(c, h); a = (k - R_(s, h) - fr_) / (k + 1); T_ = R_(s, h) + fr_ + a; assert a > 0 and T_ == k * (1 - a)
        Q = 'A small stone A of mass m is attached to one end of a string.\nA small stone B of mass %dm is attached to the other end of the string.\nInitially A is held at rest on a fixed rough plane which is inclined to the horizontal at an angle α, where tan α = %s\nThe string passes over a pulley P that is fixed at the top of the plane. The part of the string from A to P is parallel to a line of greatest slope of the plane.\nStone B hangs freely below P, as shown in Figure 1.\nThe coefficient of friction between A and the plane is %s\nStone A is released from rest and begins to move up the plane.\nThe stones are modelled as particles, the pulley is modelled as being small and smooth, and the string is modelled as being light and inextensible.\nUsing the model for the motion of the system before A reaches the pulley,' % (k, tn, mu)
        parts = [('write down an equation of motion for B,', [['M1', '%dmg, T and %dma all used' % (k, k)], ['A1', '%dmg - T = %dma' % (k, k)]]),
                 ('show that the acceleration of B is %s' % mg(a, 'g'), [['B1', 'R = mg cos α = %s' % mg(R_(c, h))], ['M1', 'uses F = μR'], ['A1', 'F = %s' % mg(fr_)], ['M1', 'A: T - mg sin α - F = ma'], ['A1', 'correct equation'], ['dM1', 'eliminates T'], ['A1*', 'a = %s' % mg(a, 'g')]]),
                 ('sketch a velocity-time graph for the motion of A, from the instant when A is released from rest to the instant just before A reaches the pulley, explaining your answer.', [['B1', 'a straight line sloping up from the origin'], ['B1', 'because the acceleration is constant']]),
                 ('In reality, the string is not light.\nState how this would affect the working in part (b).', [['B1', 'the tensions at A and at B would be different (or the acceleration would not be constant)']])]
        out.append(c6(Q, parts, 'A moves up the plane, so the friction on A acts down it, on the same side as the weight component. Every term has m, which cancels.', diagram=slope(s / c, 'A', 'm', pulley=('B', '%dm' % k))))
    return out

c7 = F.kind(CON, PU, 'mx_con_pulley_force', 1800, 'Spec 8.4 with 8.5 (the force on a pulley; wording of Oct 2021 Paper 32 Q2)')
@F.fam
def f_c7():
    out = []
    for m1, m2 in [(3, 2), (4, 1), (5, 3), (2, 2.5), (6, 4)]:
        a = m2 * G / (m1 + m2); T_ = m1 * a; f = T_ * math.sqrt(2); m3 = 2 * m1; T2 = m1 * m2 * G / (m1 + m2); near(T2, T_)
        Q = 'A particle P of mass %s kg is on a smooth horizontal table. It is attached to a particle Q of mass %s kg by a light inextensible string which passes over a small smooth pulley fixed at the edge of the table. Q hangs freely, as shown in Figure 1.\nThe system is released from rest with the string taut.' % (g_(m1), g_(m2))
        parts = [('Find the tension in the string before P reaches the pulley.', [['M1', 'P: T = %sa' % g_(m1)], ['A1', 'Q: %sg - T = %sa' % (g_(m2) if m2 != 1 else '', g_(m2) if m2 != 1 else '')], ['dM1', 'solves for T'], ['A1', m23(T_, 'N')]]),
                 ('Find the magnitude and the direction of the force exerted on the pulley by the string.', [['M1', 'the two parts of the string pull with T, one horizontally and one vertically'], ['M1', '√(T^2 + T^2) = T√2'], ['A1', m23(f, 'N')], ['A1', 'at 45° below the horizontal, towards the table']]),
                 ('The table is now modelled as rough.\nState, giving a reason, how this would change the acceleration of the system.', [['B1', 'it would be smaller, because friction acts against the motion of P']])]
        out.append(c7(Q, parts, 'The string pulls on the pulley in two directions at right angles, with the same T each time. So the total is T√2, not 2T.', diagram=table('%s kg' % g_(m1), '%s kg' % g_(m2))))
    return out

c8 = F.kind(CON, PU, 'mx_con_slope_slack', 1970, 'June 2019 Paper 32 Q3')
@F.fam
def f_c8():
    out = []
    for tn, mu, ma, mb in [('5/12', '2/3', 2, 3), ('3/4', '1/3', 1, 2), ('3/4', '7/8', 2, 5), ('8/15', '1/3', 1, 3), ('4/3', '1/2', 1, 4)]:
        s, c, h = TRI[tn]; m_ = R_(mu); fr_ = ma * m_ * R_(c, h); a = (mb - ma * R_(s, h) - fr_) / (ma + mb); T_ = mb * (1 - a); assert a > 0 and T_ == ma * R_(s, h) + fr_ + ma * a; stay = m_ > R_(s, c)
        A_ = '' if ma == 1 else ma
        Q = 'Two blocks, A and B, of masses %sm and %dm respectively, are attached to the ends of a light string.\nInitially A is held at rest on a fixed rough plane. The plane is inclined at angle α to the horizontal ground, where tan α = %s\nThe string passes over a small smooth pulley, P, fixed at the top of the plane. The part of the string from A to P is parallel to a line of greatest slope of the plane. Block B hangs freely below P, as shown in Figure 1.\nThe coefficient of friction between A and the plane is %s\nThe blocks are released from rest with the string taut and A moves up the plane.\nThe tension in the string immediately after the blocks are released is T.\nThe blocks are modelled as particles and the string is modelled as being inextensible.' % (A_, mb, tn, mu)
        parts = [('Show that T = %s' % mg(T_), [['M1', 'B: %dmg - T = %dma' % (mb, mb)], ['A1', 'correct equation'], ['M1', 'A: T - %smg sin α - F = %sma' % (A_, A_)], ['A1', 'correct equation'], ['B1', 'R = %smg cos α' % A_], ['M1', 'uses F = %s × R = %s' % (mu, mg(fr_))], ['dM1', 'eliminates a, where a = %s' % mg(a, 'g')], ['A1*', 'T = %s' % mg(T_)]]),
                 ('After B reaches the ground, A continues to move up the plane until it comes to rest before reaching P.\nDetermine whether A will remain at rest, carefully justifying your answer.', [['M1', 'compares %smg sin α = %s with the greatest friction, %s' % (A_, mg(ma * R_(s, h)), mg(fr_))], ['A1', 'the %s, so A will %s' % (('friction can be large enough', 'remain at rest') if stay else ('weight component is greater', 'not remain at rest, and slides back down'))]]),
                 ('Suggest two refinements to the model that would make it more realistic.', [['B1', 'for example, include air resistance'], ['B1', 'for example, allow for friction at the pulley, or for the weight of the string, or let the string stretch']])]
        out.append(c8(Q, parts, 'In part (b) the string is slack, so only the weight and friction are left. A stays put when μ is more than tan α.', diagram=slope(s / c, 'A', '%sm' % A_, pulley=('B', '%dm' % mb))))
    return out

def two_slopes(t1, t2, n1, m1, n2, m2):
    a1, a2 = math.atan(t1), math.atan(t2); H = min(120, 200 * t1, 200 * t2); tx = 40 + H / t1; ex = tx + H / t2; y0, ty = 190, 190 - H; b = [L(40, y0, ex, y0), L(40, y0, tx, ty), L(tx, ty, ex, y0), C(tx, ty - 11, 10, '#fff')]
    def blk(x0, a, sg, n, m):
        Lp = H / math.sin(a); s = Lp * .45; ux, uy = sg * math.cos(a), -math.sin(a); nx, ny = -sg * math.sin(a), -math.cos(a); x, y = x0 + s * ux, y0 + s * uy; q = lambda u, v: (x + u * ux + v * nx, y + u * uy + v * ny); m0 = q(0, 11); e = q(14, 11); g2 = q(-10, 40)
        return [Pg([q(-14, 0), q(14, 0), q(14, 22), q(-14, 22)], '#fff'), T(m0[0], m0[1] + 5, n, True), T(g2[0], g2[1], '(%s)' % m), L(*e, tx + 10 * nx, ty - 11 + 10 * ny)]
    b += blk(40, a1, 1, n1, m1) + blk(ex, a2, -1, n2, m2) + [T(40 + 40, y0 - 7, 'α', True), T(ex - 40, y0 - 7, 'β', True)]
    return _svg(int(ex + 40), 205, b)

c9 = F.kind(CON, PU, 'mx_con_two_slopes', 1990, 'Spec 8.4 and 8.6 (two slopes; wording of June 2019 Paper 32 Q3)')
@F.fam
def f_c9():
    out = []
    for t1, t2, m1, m2, mu in [('3/4', '4/3', 2, 5, '1/4'), ('5/12', '3/4', 3, 6, '1/6'), ('3/4', '12/5', 3, 4, '1/3'), ('8/15', '4/3', 4, 5, '1/5'), ('3/4', '4/3', 2, 6, '1/2')]:
        s1, c1_, k1 = TRI[t1]; s2, c2_, k2 = TRI[t2]; mm = float(R_(mu)); Fr = mm * m1 * G * c1_ / k1; a = (m2 * G * s2 / k2 - m1 * G * s1 / k1 - Fr) / (m1 + m2); T_ = m2 * (G * s2 / k2 - a); assert a > .5; near(T_ - m1 * G * s1 / k1 - Fr, m1 * a); v = math.sqrt(2 * a); a2 = G * (s1 / k1 + mm * c1_ / k1); ex = v * v / 2 / a2
        Q = 'Figure 1 shows a wedge with two faces, which is fixed on horizontal ground. The left face is rough and is inclined at an angle α to the horizontal, where tan α = %s\nThe right face is smooth and is inclined at an angle β to the horizontal, where tan β = %s\nA particle P of mass %d kg on the left face is attached to a particle Q of mass %d kg on the right face by a light inextensible string. The string passes over a small smooth pulley at the top of the wedge and lies along lines of greatest slope.\nThe coefficient of friction between P and the left face is %s\nThe system is released from rest with the string taut, and Q moves down.' % (t1, t2, m1, m2, mu)
        parts = [('Find the acceleration of the particles.', [['B1', 'friction on P = %s × %dg cos α = %s' % (mu, m1, n3(Fr))], ['M1', 'P: T - %dg sin α - F = %sa' % (m1, m1 if m1 > 1 else '')], ['A1', 'correct equation'], ['M1', 'Q: %dg sin β - T = %da' % (m2, m2)], ['A1', 'correct equation'], ['A1', m23(a, 'm s^-2')]]),
                 ('Find the tension in the string.', [['M1', 'puts a into one of the equations'], ['A1', m23(T_, 'N')]]),
                 ('When each particle has moved 1 m the string breaks.\nFind how much further P moves up the plane before it comes to rest, given that it does not reach the pulley.', [['M1', 'v^2 = 2 × %s × 1 = %s' % (n3(a), n3(v * v))], ['M1', 'the deceleration of P is now g sin α + %s × g cos α = %s' % (mu, n3(a2))], ['A1', m23(ex, 'm')]])]
        out.append(c9(Q, parts, 'Each particle has its own slope, so resolve each weight with its own angle. After the string breaks, P has only its weight and friction, both slowing it down.', diagram=two_slopes(s1 / c1_, s2 / c2_, 'P', '%d kg' % m1, 'Q', '%d kg' % m2)))
    return out

c10 = F.kind(CON, PU, 'mx_con_find_mass', 2040, 'Spec 8.4 and 8.6 (finding a mass from a range; letters as in Oct 2021 Paper 32 Q2)')
@F.fam
def f_c10():
    out = []
    for tn, mu, k in [('3/4', '1/2', 2), ('4/3', '1/2', 3), ('3/4', '1/4', 2), ('5/12', '1/4', 1), ('4/3', '1/3', 2)]:
        s, c, h = TRI[tn]; m_ = R_(mu); lo, hi = R_(s, h) - m_ * R_(c, h), R_(s, h) + m_ * R_(c, h); assert lo > 0; a = (k - hi) / (k + 1); assert a > 0
        Q = 'A particle A of mass m is on a fixed rough plane which is inclined to the horizontal at an angle α, where tan α = %s\nA is attached to a particle B of mass km, where k is a constant, by a light inextensible string. The string passes over a small smooth pulley P fixed at the top of the plane. The part of the string from A to P is parallel to a line of greatest slope of the plane, and B hangs freely below P, as shown in Figure 1.\nThe coefficient of friction between A and the plane is %s\nThe system is released from rest with the string taut.' % (tn, mu)
        parts = [('Find the range of values of k for which the system stays in equilibrium.', [['M1', 'B is at rest, so T = kmg'], ['M1', 'the greatest friction is %s × mg cos α = %s' % (mu, mg(m_ * R_(c, h)))], ['M1', 'A about to slide down: T + F = mg sin α'], ['A1', 'k = %s' % fr(lo)], ['M1', 'A about to slide up: T = mg sin α + F'], ['A1', 'k = %s, so %s ≤ k ≤ %s' % (fr(hi), fr(lo), fr(hi))]]),
                 ('Given instead that k = %d, find the acceleration of the system in terms of g.' % k, [['M1', '%smg - T = %sma and T - mg sin α - F = ma' % (('' if k == 1 else k,) * 2)], ['dM1', 'adds the equations: %dma = %smg - %s' % (k + 1, '' if k == 1 else k, mg(hi))], ['A1', mg(a, 'g')]]),
                 ('State, giving a reason, whether the acceleration would ever be more than g, however large k is.', [['B1', 'no: a = ((k - %s)g)/(k + 1), and the top is always less than (k + 1)g' % fr(hi)]])]
        up = lambda z: re.sub(r'\b(k|\d*)m(g|a)?\b', r'\1M\2', z); Q = up(Q); parts = [(up(q), [[x, up(y)] for x, y in rows]) for q, rows in parts]  # "km" would read as kilometres
        out.append(c10(Q, parts, 'Friction can point either way while the system is at rest. That is why there is a range of masses and not just one.', diagram=slope(s / c, 'A', 'M', pulley=('B', 'kM'))))
    return out

# ================================================================ 3.7.3 Calculus in kinematics
VA, CV = 'Variable acceleration', 'Calculus with vectors'
t = symbols('t', positive=True); T0 = symbols('T', positive=True)
def px(e, v=t):
    """a sum of powers of t as exam text: 3t^2 - 4t + 1, 6t^(1/2)"""
    e = Sy(e).expand(); terms = sorted(e.as_ordered_terms(), key=lambda q: -float(q.as_coeff_exponent(v)[1])); o = ''
    for q in terms:
        c, p = q.as_coeff_exponent(v); neg = c < 0; c = abs(c); pw = '' if p == 0 else 't' if p == 1 else 't^%s' % (p if p.is_integer and p > 0 else '(%s)' % p)
        if not c.is_rational: b = surd(c ** 2) + pw
        elif c.q == 1: b = ('' if c == 1 and p != 0 else str(c)) + pw
        else: b = '(%s%s)/%d' % ('' if c.p == 1 else c.p, pw, c.q) if p != 0 and '^(' not in pw else ('(%s)%s' % (fr(c), pw) if p != 0 else fr(c))
        o += (' - ' if neg else ' + ') + b if o else ('-' if neg else '') + b
    return o or '0'
def vv(x, y, v=t):
    """x i + y j as text, with brackets round any component of more than one term"""
    def c(e, l):
        s = px(e, v); m = len(Sy(e).expand().as_ordered_terms()) > 1; s = ('-(%s)' % s[1:] if s[0] == '-' else '(%s)' % s) if '/' in s and s[-1].isdigit() and 't' not in s and not m else s; return ('(%s)%s' % (s, l)) if m or (s.startswith('(') and 't' in s) else ('' if s == '1' else '-' if s == '-1' else s) + l
    x, y = Sy(x).expand(), Sy(y).expand()
    if x == 0: return c(y, 'j')
    if y == 0: return c(x, 'i')
    j = c(y, 'j'); return c(x, 'i') + (' - ' + j[1:] if j.startswith('-') else ' + ' + j)
ijd = lambda x, y: '%si %s %sj' % (dc(x), '-' if y < 0 else '+', dc(abs(y)))
def surd(q):
    r = sqrt(Sy(q)); co, ra = r.as_coeff_Mul(); return str(co) if ra == 1 else ('' if co == 1 else str(co) if co.q == 1 else '(%s)' % co) + '√' + str(ra ** 2)
HOR = 'In this question i and j are horizontal unit vectors and position vectors are given relative to a fixed origin O.\n'
d_ = lambda e: diff(e, t); at = lambda e, a: Sy(e).subs(t, a)

k1 = F.kind(CAL, CV, 'mx_cal_vec_basic', 1580, 'June 2022 Paper 32 Q1')
@F.fam
def f_k1():
    out = []
    for vx, vy, a, b, r, c in [(4 * t, 3 * t ** 2, 1, 3, (2, 5), 1), (6 * t ** 2, -8 * t, 1, 2, (10, -3), 1), (3 * t ** 2, 2 * t - 5, 2, 3, (20, 4), 1), (2 * t + 1, 6 * t ** 2, 2, 2, (3, 9), 1), (12 * t, -3 * t ** 2, 2, 4, (0, 8), 2)]:
        sx, sy = at(vx, a), at(vy, a); sp = sx ** 2 + sy ** 2; ix, iy = integrate(vx, t), integrate(vy, t); Cx, Cy = r[0] - at(ix, b), r[1] - at(iy, b); ex, ey = at(ix, c) + Cx, at(iy, c) + Cy
        Q = HOR + 'At time t seconds, where t > 0, a particle P has velocity v m s^-1, where\nv = %s' % vv(vx, vy)
        parts = [('Find the speed of P at time t = %d seconds.' % a, [['M1', 'v = %s, and uses Pythagoras' % vv(sx, sy)], ['A1', '%s m s^-1' % (surd(sp) if sqrt(sp).is_integer else '%s or %s' % (surd(sp), n3(math.sqrt(sp))))]]),
                 ('Find an expression, in terms of t, i and j, for the acceleration of P at time t seconds.', [['M1', 'differentiates v'], ['A1', '%s m s^-2' % ('(%s)' % vv(d_(vx), d_(vy)))]]),
                 ('At time t = %d seconds, the position vector of P is (%s) m.\nFind the position vector of P at time t = %d.' % (b, vv(*r), c), [['M1', 'integrates v'], ['A1', '%s + C' % vv(ix, iy)], ['M1', 'uses t = %d to find C = %s' % (b, vv(Cx, Cy))], ['A1', '(%s) m' % vv(ex, ey)]])] if b != c else None
        out.append(k1(Q, parts, 'Speed is the size of the velocity, so it is a number. When you integrate you need a constant vector, and the given position tells you what it is.'))
    return out

k2 = F.kind(CAL, CV, 'mx_cal_vec_direction', 1620, 'June 2023 Paper 32 Q3')
@F.fam
def f_k2():
    out = []
    for vx, vy, dr, T_, perp in [(t ** 2 - 2 * t + 5, 2 * t ** 2 - t - 1, (1, 1), 2, 'i'), (t ** 2 - 6 * t + 11, t ** 2 - 1, (1, 1), 2, 'i'), (t ** 2 - 2 * t + 3, t ** 2 - 6 * t + 11, (1, 1), 2, 'j'), (2 * t ** 2 - 3 * t + 1, t ** 2 - 2 * t + 7, (1, 1), 3, 'j'), (t ** 2 - 5 * t + 9, 2 * t ** 2 + t - 7, (1, 1), 2, 'i')]:
        rs = [q for q in solve(vx - vy, t) if q > 0]; rs = [q for q in rs if q.is_rational]; assert len(rs) == 1 and at(vx, rs[0]) > 0, (vx, vy, rs)
        sp = at(vx, 0) ** 2 + at(vy, 0) ** 2; ax, ay = d_(vx), d_(vy); w = solve(ax if perp == 'i' else ay, t); assert w and w[0] > 0
        Q = 'At time t seconds, where t ≥ 0, a particle P has velocity v m s^-1, where\nv = %s' % vv(vx, vy)
        parts = [('Find the speed of P at time t = 0', [['M1', 'v = %s' % vv(at(vx, 0), at(vy, 0))], ['M1', 'uses Pythagoras'], ['A1', '%s m s^-1' % (surd(sp) if sqrt(sp).is_integer else '%s or %s' % (surd(sp), n3(math.sqrt(sp))))]]),
                 ('Find the value of t when P is moving parallel to (i + j)', [['M1', 'sets the components equal: %s = %s' % (px(vx), px(vy))], ['A1', 't = %s' % fr(rs[0])]]),
                 ('Find the acceleration of P at time t seconds.', [['M1', 'differentiates v'], ['A1', '(%s) m s^-2' % vv(ax, ay)]]),
                 ('Find the value of t when the direction of the acceleration of P is perpendicular to %s' % perp, [['M1', 'the %s component of the acceleration is 0: %s = 0' % (perp, px(ax if perp == 'i' else ay))], ['A1', 't = %s' % fr(w[0])]])]
        out.append(k2(Q, parts, '"Moving parallel to" is about the velocity. Perpendicular to %s means that there is no %s part at all.' % (perp, perp)))
    return out

k3 = F.kind(CAL, VA, 'mx_cal_line', 1610, 'Spec 7.4 (motion in a line with calculus; layout of June 2022 Paper 32 Q1)')
@F.fam
def f_k3():
    out = []
    for v, a in [(3 * t ** 2 - 12 * t + 9, 4), (3 * t ** 2 - 15 * t + 12, 5), (6 * t ** 2 - 18 * t + 12, 3), (3 * t ** 2 - 21 * t + 30, 6), (6 * t ** 2 - 30 * t + 24, 5)]:
        r = sorted(solve(v, t)); s = integrate(v, t); acc = d_(v); w = solve(acc, t)[0]; mn = at(v, w)
        Q = 'A particle P moves along the x-axis. At time t seconds, where t ≥ 0, the velocity of P in the positive x direction is v m s^-1, where\nv = %s\nWhen t = 0, P is at the origin O.' % px(v)
        parts = [('Find the values of t when P is instantaneously at rest.', [['M1', '%s = 0' % px(v)], ['A1', 't = %s and t = %s' % tuple(map(fr, r))]]),
                 ('Find the acceleration of P when t = %d' % a, [['M1', 'differentiates: a = %s' % px(acc)], ['A1', '%s m s^-2' % at(acc, a)]]),
                 ('Find the least velocity of P.', [['M1', 'acceleration = 0 when t = %s' % fr(w)], ['A1', '%s m s^-1' % dc(mn)]]),
                 ('Find the displacement of P from O when t = %d' % a, [['M1', 'integrates: x = %s, with x = 0 when t = 0' % px(s)], ['A1', '%s m' % dc(at(s, a))]])]
        out.append(k3(Q, parts, 'Differentiate to go from velocity to acceleration, and integrate to go to displacement. The constant velocity formulas do not work, because the acceleration changes.'))
    return out

k4 = F.kind(CAL, VA, 'mx_cal_line_distance', 1780, 'Spec 7.4 (total distance; layout of June 2025 Paper 32 Q4)')
@F.fam
def f_k4():
    out = []
    for ac, u, e in [(6 * t - 18, 24, 5), (6 * t - 15, 12, 5), (2 * t - 6, 5, 6), (12 * t - 30, 24, 3), (6 * t - 24, 36, 7)]:
        v = integrate(ac, t) + u; r = sorted(q for q in solve(v, t) if q < e); s = integrate(v, t); pts = [Sy(0)] + r + [Sy(e)]; ds = [at(s, b) - at(s, a) for a, b in zip(pts, pts[1:])]; tot = sum(abs(q) for q in ds); assert len(r) in (1, 2) and all(q.is_rational for q in r) and any(q < 0 for q in ds)
        Q = 'A particle P moves in a straight line. At time t seconds, where t ≥ 0, the acceleration of P is a m s^-2, where\na = %s\nWhen t = 0, P is at the point O and is moving with speed %d m s^-1 in the positive direction.' % (px(ac), u)
        parts = [('Show that P is instantaneously at rest when t = %s%s' % (fr(r[0]), ', and find the other value of t when this happens.'), [['M1', 'integrates a'], ['A1', 'v = %s' % px(v)], ['A1*', 'v = 0 when t = %s' % fr(r[0])], ['A1', 't = %s' % fr([q for q in solve(v, t) if q != r[0]][0])]]),
                 ('Find the total distance travelled by P in the first %d seconds.' % e, [['M1', 'integrates v: s = %s' % px(s)], ['A1', 'values of s: %s' % ', '.join('%s at t = %s' % (fr(at(s, q)), fr(q)) for q in pts[1:])], ['M1', 'splits the motion where v = 0 and adds the sizes: %s' % ' + '.join(dc(abs(q)) if abs(q).q in (1, 2, 4, 5) else fr(abs(q)) for q in ds)], ['A1', '%s m' % (dc(tot) if tot.q in (1, 2, 4, 5) else '%s or %s' % (fr(tot), n3(tot)))]]),
                 ('State the direction in which P is moving when t = %s, giving a reason.' % dc((r[0] + (r[1] if len(r) > 1 else e)) / 2), [['B1', 'in the negative direction, because v is negative']])]
        out.append(k4(Q, parts, 'Distance is not the same as displacement. P turns round when v = 0, so find how far it goes in each direction and add the sizes.'))
    return out

k5 = F.kind(CAL, CV, 'mx_cal_two_positions', 1760, 'June 2018 Paper 3 Q6')
@F.fam
def f_k5():
    out = []
    for vx, vy, a, b in [(3 * t ** 2, 6 * sqrt(t), 1, 4), (4 * t, 3 * sqrt(t), 1, 4), (6 * sqrt(t), 2 * t - 3, 1, 9), (2 * t + 1, 9 * sqrt(t), 1, 4), (3 * t ** 2 - 4, 12 * sqrt(t), 0, 4)]:
        ix, iy = integrate(vx, t), integrate(vy, t); dx, dy = at(ix, b) - at(ix, a), at(iy, b) - at(iy, a); D = dx ** 2 + dy ** 2
        Q = HOR + 'At time t seconds, where t ≥ 0, a particle P moves so that its velocity v m s^-1 is given by\nv = %s\nWhen t = %d, P is at the point A, and when t = %d, P is at the point B.' % (vv(vx, vy), a, b)
        parts = [('Find, in its simplest exact form, the distance AB.', [['M1', 'integrates v'], ['A1', 'r = %s + C' % vv(ix, iy)], ['M1', 'uses t = %d and t = %d and subtracts, so C cancels' % (a, b)], ['A1', 'AB = %s' % vv(dx, dy)], ['M1', '√(%s + %s)' % (dx ** 2, dy ** 2)], ['A1', '%s m' % surd(D)]]),
                 ('Find the acceleration of P when t = 4', [['M1', 'differentiates v: a = %s' % vv(d_(vx), d_(vy))], ['A1', '(%s) m s^-2' % vv(at(d_(vx), 4), at(d_(vy), 4))]])]
        out.append(k5(Q, parts, 'You are not told where P starts, and you do not need to be. The constant cancels when you subtract the two positions.'))
    return out

k6 = F.kind(CAL, CV, 'mx_cal_bearing', 1840, 'June 2024 Paper 32 Q4')
@F.fam
def f_k6():
    out = []
    for vx, k_, p, T1, brg, t2 in [(3 * t ** 2, 2, 1, 2, 135, 4), (t ** 2 + 2, 3, 1, 4, 45, 2), (2 * t + 3, 1, 2, 4, 135, 5), (t ** 2, 4, 1, 3, 225, 6), (4 * t, 1, 2, 2, 45, 5)]:
        # v = X i + (c - k t^p) j; at t=T1 the bearing fixes c
        s = {45: 1, 135: -1, 225: 1}[brg]
        if brg == 225: vx = -vx
        c = s * at(vx, T1) + k_ * T1 ** p; vy = c - k_ * t ** p; cs = symbols('c'); assert at(vy, T1) == s * at(vx, T1); ax, ay = d_(vx), d_(vy); sp = at(vx, t2) ** 2 + at(vy, t2) ** 2
        g3 = [q for q in solve(ax + 2 * ay, t)] if p == 1 else []
        A2 = at(ax, t2) ** 2 + at(ay, t2) ** 2; ab = (90 - math.degrees(math.atan2(float(at(ay, t2)), float(at(ax, t2))))) % 360
        txt = 'c - %s%s' % ('' if k_ == 1 else k_, 't' if p == 1 else 't^2')
        Q = 'In this question i and j are horizontal unit vectors due east and due north respectively.\nAt time t seconds, where t ≥ 0, a particle P has velocity v m s^-1, where\nv = %s + (%s)j\nand c is a constant.\nWhen t = %d, P is moving on a bearing of %03d°' % (vv(vx, 0), txt, T1, brg)
        parts = [('Show that c = %s' % c, [['M1', 'on this bearing, the j component is %s the i component' % ('equal to' if s == 1 else 'minus')], ['M1', 'c - %d = %s' % (k_ * T1 ** p, s * at(vx, T1))], ['A1*', 'c = %s' % c]]),
                 ('Find the speed of P when t = %d' % t2, [['M1', 'v = %s' % vv(at(vx, t2), at(vy, t2))], ['M1', 'uses Pythagoras'], ['A1', '%s m s^-1' % (surd(sp) if sqrt(sp).is_integer else '%s or %s' % (surd(sp), n3(math.sqrt(sp))))]]),
                 ('Find the magnitude and the bearing of the acceleration of P when t = %d' % t2, [['M1', 'differentiates v: a = %s' % vv(ax, ay)], ['A1', 'a = %s' % vv(at(ax, t2), at(ay, t2))], ['A1', '%s m s^-2' % n3(math.sqrt(A2))], ['M1', 'uses tan to find an angle'], ['A1', 'bearing %s' % (half_up(ab, 0).zfill(3) + '°')]])]
        out.append(k6(Q, parts, 'A bearing is measured clockwise from north, and north is j. On a bearing of %03d° the two components have the same size, so only the signs matter.' % brg))
    return out

k7 = F.kind(CAL, CV, 'mx_cal_perpendicular', 1820, 'June 2025 Paper 32 Q4')
@F.fam
def f_k7():
    out = []
    for rx, ry, a, m_ in [(2 * t ** 2, t ** 3, 3, R_(1, 2)), (t ** 3, 6 * t ** 2, 2, 3), (5 * t ** 2, t ** 3 - 4 * t, 3, R_(1, 3)), (t ** 3 - 3 * t, 4 * t ** 2, 3, 2), (3 * t ** 2, 2 * t ** 3, 1, R_(1, 4))]:
        # acceleration perpendicular to y = m x  ->  ax + m ay = 0; use the line with negative gradient -m so t > 0
        m1 = -m_; vx, vy = d_(rx), d_(ry); ax, ay = d_(vx), d_(vy); q = [z for z in solve(ax + m1 * ay, t) if z > 0]; assert len(q) == 1; D = at(rx, a) ** 2 + at(ry, a) ** 2
        ln = 'y = -%s' % ('x/%d' % m_.q if isinstance(m_, R_) and R_(m_).q > 1 else '%sx' % m_)
        Q = 'In this question, position vectors are given relative to a fixed origin O.\nAt time t seconds, where t > 0, the position vector of a particle P is r metres, where\nr = %s' % vv(rx, ry)
        parts = [('Find the position vector of P when t = %d' % a, [['B1', '(%s) m' % vv(at(rx, a), at(ry, a))]]),
                 ('Find the exact distance of P from O when t = %d' % a, [['M1', '√(%s + %s)' % (at(rx, a) ** 2, at(ry, a) ** 2)], ['A1', '%s m' % surd(D)]]),
                 ('Find an expression for the velocity of P at time t seconds, giving your answer in terms of t, i and j', [['M1', 'differentiates r'], ['A1', '(%s) m s^-1' % vv(vx, vy)]]),
                 ('When t = T, the acceleration of P is in a direction that is perpendicular to the line with equation %s\nFind the value of T.' % ln, [['M1', 'differentiates v'], ['A1', 'a = %s' % vv(ax, ay)], ['M1', 'the direction at right angles to the line has gradient %s, so the j component is %s times the i component' % (fr(1 / R_(m_)), fr(1 / R_(m_)))], ['A1', 'T = %s' % fr(q[0])]])]
        out.append(k7(Q, parts, 'Gradients of perpendicular lines multiply to give -1. The gradient of a vector is its j part divided by its i part.'))
    return out

k8 = F.kind(CAL, CV, 'mx_cal_two_particles', 1800, 'Oct 2020 Paper 32 Q3')
@F.fam
def f_k8():
    out = []
    for ax, ay, u, dx, rx, ry, V in [(6 * t, 4, (-12, 5), 'j', t ** 2, 4 * t, 5), (2 * t, -3, (-9, 20), 'j', 6 * t, t ** 2 - 1, 10), (4, 6 * t, (3, -27), 'i', 3 * t ** 2, 8 * t, 10), (12 * t, 5, (-24, 1), 'j', t ** 2, 5 * t, 13), (3, 4 * t, (2, -18), 'i', 6 * t, 2 * t ** 2, 10)]:
        vx, vy = integrate(ax, t) + u[0], integrate(ay, t) + u[1]; z = vx if dx == 'j' else vy; oth = 'i' if dx == 'j' else 'j'; q = [w for w in solve(z, t) if w > 0]; assert len(q) == 1 and q[0].is_rational
        wx, wy = d_(rx), d_(ry); T_ = [w for w in solve(wx ** 2 + wy ** 2 - V * V, t) if w > 0]; assert len(T_) == 1 and T_[0].is_rational, T_
        Q = 'In this question i and j are horizontal unit vectors.'
        parts = [('At time t seconds, where t ≥ 0, a particle P moves with acceleration a m s^-2, where a = %s\nWhen t = 0, the velocity of P is (%s) m s^-1\nFind the velocity of P at time t seconds.' % (vv(ax, ay), vv(*u)), [['M1', 'integrates a'], ['A1', 'v = %s + C' % vv(integrate(ax, t), integrate(ay, t))], ['A1', 'v = %s' % vv(vx, vy)]]),
                 ('Find the time when P is moving in a direction perpendicular to %s' % oth, [['M1', 'the %s component of v is 0: %s = 0' % (oth, px(z))], ['A1', 't = %s' % fr(q[0])]]),
                 ('At time t seconds, where t ≥ 0, another particle Q has position vector r metres, relative to a fixed origin O, where r = %s\nFind the value of t when the speed of Q is %d m s^-1' % (vv(rx, ry), V), [['M1', 'differentiates r'], ['A1', 'v = %s' % vv(wx, wy)], ['M1', '(%s)^2 + (%s)^2 = %d^2' % (px(wx), px(wy), V)], ['dM1', 'solves for t'], ['A1', 't = %s' % fr(T_[0])]])]
        out.append(k8(Q, parts, 'Two particles, so keep their working apart. For P you integrate, and for Q you differentiate and then use the speed.'))
    return out

k9 = F.kind(CAL, CV, 'mx_cal_root_t', 1940, 'Oct 2021 Paper 32 Q5')
@F.fam
def f_k9():
    out = []
    for k_, B_, c0, V in [(8, 3, (1, 2), 20), (4, 1, (5, -1), 15), (6, 2, (0, 3), 12), (12, 5, (-2, 4), 13), (8, 6, (2, 0), 10)]:
        # v = (B t) i - (k sqrt t) j with speed V
        vx, vy = B_ * t, -k_ * sqrt(t); q = [w for w in solve(B_ ** 2 * t ** 2 + k_ ** 2 * t - V * V, t) if w > 0]; assert len(q) == 1
        if not q[0].is_rational: raise AssertionError((k_, q))
        T_ = q[0]; ax, ay = d_(vx), d_(vy); t1 = R_(k_, 2 * B_) ** 2; ix, iy = integrate(vx, t), integrate(vy, t); X, Y = at(ix, T_), at(iy, T_); D = X ** 2 + Y ** 2
        Q = HOR + 'At time t seconds, where t ≥ 0, the velocity of a particle P is v m s^-1, where\nv = %s\nWhen t = 0, P is at the point A with position vector (%s) m.' % (vv(vx, vy), vv(*c0))
        parts = [('Find the acceleration of P at time t seconds, where t > 0', [['M1', 'differentiates v'], ['A1', '(%s) m s^-2' % vv(ax, ay)]]),
                 ('Find the value of t at the instant when the acceleration of P is in the direction of i - j', [['M1', 'the components have the same size: %d = %s' % (B_, px(-ay))], ['M1', 'solves for t'], ['A1', 't = %s' % fr(t1)]]),
                 ('Find the position vector of P at time t seconds.', [['M1', 'integrates v'], ['A1', '%s + C' % vv(ix, iy)], ['A1', 'r = %s' % vv(ix + c0[0], iy + c0[1])]]),
                 ('Find the exact distance of P from A at the instant when the speed of P is %d m s^-1' % V, [['M1', '(%s)^2 + (%s)^2 = %d^2' % (px(vx), px(-vy), V)], ['A1', '%s = 0' % px(B_ ** 2 * t ** 2 + k_ ** 2 * t - V * V)], ['A1', 't = %s (the other root is negative)' % fr(T_)], ['M1', 'uses this in r and subtracts the position vector of A'], ['A1', '%s' % vv(X, Y)], ['A1', '%s m' % surd(D)]])]
        out.append(k9(Q, parts, 'Squaring √t gives t, so the speed equation is a quadratic. The distance is from A, not from O, so leave the constant out.'))
    return out

k10 = F.kind(CAL, CV, 'mx_cal_least_speed', 1970, 'Spec 7.4 (least speed; layout of Oct 2021 Paper 32 Q5)')
@F.fam
def f_k10():
    out = []
    for a, b, c, e, r0 in [(2, 6, 1, 7, (0, 0)), (1, 5, 2, 5, (3, 1)), (3, 10, 1, 10, (2, 0)), (2, 9, 1, 2, (0, 4)), (1, 8, 3, 14, (-1, 2))]:
        vx, vy = a * t - b, c * t + e - 2 * e if e == 0 else c * t - e; s2 = (vx ** 2 + vy ** 2).expand(); w = solve(diff(s2, t), t)[0]; mn = at(s2, w); assert w > 0 and mn > 0; A2 = a * a + c * c; assert w.q in (1, 2, 5, 10)
        rx, ry = integrate(vx, t) + r0[0], integrate(vy, t) + r0[1]
        Q = HOR + 'At time t seconds, where t ≥ 0, the velocity of a particle P is v m s^-1, where\nv = %s\nWhen t = 0, %s' % (vv(vx, vy), 'P is at O.' if r0 == (0, 0) else 'the position vector of P is (%s) m.' % vv(*r0))
        parts = [('Show that the speed of P, V m s^-1, is given by V^2 = %s' % px(s2), [['M1', 'V^2 = (%s)^2 + (%s)^2' % (px(vx), px(vy))], ['A1*', 'multiplies out']]),
                 ('Hence find the least speed of P, and the time when it occurs.', [['M1', 'differentiates V^2 (or completes the square) and sets it to 0'], ['A1', 't = %s' % dc(w)], ['M1', 'uses this in V^2'], ['A1', 'V = √%s = %s m s^-1' % (dc(mn), n3(math.sqrt(mn)))]]),
                 ('Show that, at this time, the acceleration of P is perpendicular to its velocity.', [['B1', 'a = %s' % vv(a, c)], ['M1', 'v = %s, so the gradients are %s and %s' % (ijd(at(vx, w), at(vy, w)), fr(R_(c, a)), fr(at(vy, w) / at(vx, w)))], ['A1', 'the gradients multiply to give -1']]),
                 ('Find the position vector of P at time t seconds.', [['M1', 'integrates v'], ['A1', 'r = %s' % vv(rx, ry)]])]
        out.append(k10(Q, parts, 'The least value of V^2 happens at the same time as the least value of V, and it has no square root in it, so it is much easier to differentiate.'))
    return out

k11 = F.kind(CAL, VA, 'mx_cal_two_stage', 2000, 'Spec 7.4 (motion in two stages; layout of June 2025 Paper 32 Q4)')
@F.fam
def f_k11():
    out = []
    for ob, a, b, T1 in [('train', 6, 1, 4), ('cyclist', 12, 2, 4), ('tram', 9, 1, 6), ('car', 15, 2, 5), ('sprinter', 12, 3, 3)]:
        v1 = (a * t - b * t ** 2).expand() ; V = at(v1, T1); assert V > 0; k_ = V * T1 ** 2; d1 = at(integrate(v1, t), T1); far = d1 + k_ / T1; x_ = 2 * T1; d2 = k_ / T1 - k_ / x_; w = solve(diff(v1, t), t)[0]; mx = at(v1, w); assert w < T1
        half = far
        Q = 'A %s moves in a straight line. At time t seconds after it leaves the point O, its velocity is v m s^-1, where\nv = %s for 0 ≤ t ≤ %d\nv = k/t^2 for t > %d\nand k is a constant. The velocity of the %s does not jump when t = %d' % (ob, '%dt - %st^2' % (a, '' if b == 1 else b), T1, T1, ob, T1)
        parts = [('Show that k = %s' % k_, [['M1', 'puts t = %d into the first formula: v = %s' % (T1, V)], ['A1*', 'k = %s × %d^2 = %s' % (V, T1, k_)]]),
                 ('Find the greatest speed of the %s.' % ob, [['M1', 'dv/dt = %s = 0' % px(diff(v1, t))], ['A1', 't = %s' % fr(w)], ['A1', '%s m s^-1' % dc(mx)]]),
                 ('Find the distance travelled by the %s in the first %d seconds.' % (ob, x_), [['M1', 'integrates the first formula from 0 to %d' % T1], ['A1', fr(d1)], ['M1', 'integrates %st^(-2) from %d to %d: -%s/t' % (k_, T1, x_, k_)], ['A1', fr(d2)], ['A1', '%s m' % (fr(d1 + d2) if (d1 + d2).q == 1 else '%s or %s' % (fr(d1 + d2), n3(d1 + d2)))]]),
                 ('According to the model, the distance of the %s from O is always less than D metres.\nFind the least possible value of D.' % ob, [['M1', 'the second integral from %d to t is %s - %s/t, and %s/t gets close to 0' % (T1, fr(k_ / T1), k_, k_)], ['A1', 'D = %s + %s = %s' % (fr(d1), fr(k_ / T1), fr(far) if far.q == 1 else '%s or %s' % (fr(far), n3(far)))]])]
        out.append(k11(Q, parts, 'Each formula only works for its own times, so the integral has to be split at t = %d. The two pieces are then added.' % T1))
    return out

k12 = F.kind(CAL, VA, 'mx_cal_exp', 2050, 'Spec 7.4 with 6.3 (velocity with an exponential; layout of June 2024 Paper 32 Q4)')
@F.fam
def f_k12():
    out = []
    for A_, B_, ln, tt in [(8, R_(1, 2), 2, 4), (12, R_(1, 4), 4, 6), (20, R_(1, 5), 5, 10), (6, 1, 1, 3), (15, R_(1, 3), 3, 9)]:
        # v = A t e^(-B t)
        b = float(B_); vm = A_ / (b * math.e); s = lambda x: A_ / b ** 2 - math.exp(-b * x) * (A_ * x / b + A_ / b ** 2); far = R_(A_) / B_ ** 2; ds = s(tt)
        near(ds, sum(A_ * (i + .5) * tt / 4000 * math.exp(-b * (i + .5) * tt / 4000) for i in range(4000)) * tt / 4000, 1e-4)
        ex = 'e^(-t)' if B_ == 1 else 'e^(-t/%d)' % B_.q if R_(B_).p == 1 else ''; bi = R_(1) / R_(B_)
        Q = 'A particle P moves in a straight line. At time t seconds, where t ≥ 0, the velocity of P is v m s^-1, where\nv = %dt%s\nWhen t = 0, P is at the point O.' % (A_, ex)
        parts = [('Find an expression for the acceleration of P at time t seconds.', [['M1', 'uses the product rule'], ['A1', 'a = %d%s - %st%s' % (A_, ex, fr(A_ * R_(B_)) if (A_ * R_(B_)).q == 1 else '(%s)' % fr(A_ * R_(B_)), ex)]]),
                 ('Hence find the greatest speed of P, giving your answer in terms of e.', [['M1', 'a = 0 and %s is never 0, so t = %s' % (ex, fr(bi))], ['A1', 'v = %s/e m s^-1' % fr(A_ * bi)]]),
                 ('Show that the displacement of P from O at time t seconds is %s - %s(t + %s)%s metres.' % (fr(far), fr(A_ * bi), fr(bi), ex), [['M1', 'integrates by parts: -%st%s + ∫ %s%s dt' % (fr(A_ * bi), ex, fr(A_ * bi), ex)], ['A1', '-%st%s - %s%s + c' % (fr(A_ * bi), ex, fr(far), ex)], ['M1', 'uses s = 0 when t = 0'], ['A1*', 'c = %s, and factorises' % fr(far)]]),
                 ('Describe what happens to the position of P as t becomes very large.', [['B1', 'P gets closer and closer to the point %s m from O, and never reaches it' % fr(far)]])]
        out.append(k12(Q, parts, 'Greatest speed means that the acceleration is zero, just like any maximum. The displacement needs integration by parts, because v is t times an exponential.'))
    return out
