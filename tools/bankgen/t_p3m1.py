"""Paper 3 Mechanics 1 (26 Dec 2026): projectiles and moments.
Each kind twins a real 9MA0/32 question (docs/papers/paper3-mechanics.md), named in `source`. See docs/paper3-guide.md.
g = 9.8 unless the question says otherwise, and answers are given to 3 or 2 significant figures as the real schemes allow."""
import math
from sympy import Rational as R_
from fillkit import Fill, fr, near
from core import half_up
from p3kit import *
from p3kit import _svg

F = Fill(); RATE = F.RATE; register = F.register
PRO, MOM = '3.7.4 Projectiles', '3.9.0 Moments'
G = 9.8
dc = lambda v: g_(round(float(v), 6))
LIM = 'for example, the model ignores %s'
def mg(c, l='Mg'):
    """a rational multiple of Mg as text"""
    c = R_(c); return l if c == 1 else '%d%s' % (c, l) if c.q == 1 else ('%s%s/%d' if len(l) == 1 else '(%s%s)/%d') % ('' if c.p == 1 else c.p, l, c.q)
deg = lambda v: half_up(v, 1) + '°'
FREE = 'is modelled as a particle moving freely under gravity.'

# ================================================================ 3.7.4 Projectiles
PM, PV = 'Projectile motion', 'Projectiles with vectors'
p1 = F.kind(PRO, PM, 'mx_proj_horizontal', 1600, 'Oct 2021 Paper 32 Q4')
@F.fam
def f_p1():
    out = []
    for ob, u, h, pl in [('stone', 12, 20, 'the top of a vertical cliff'), ('ball', 15, 8, 'a window of a tall building'), ('package', 40, 90, 'a helicopter flying horizontally'), ('dart', 18, .5, 'a point in a room'), ('pebble', 9, 32, 'the edge of a bridge')]:
        t = math.sqrt(2 * h / G); x = u * t; vy = G * t; v = math.hypot(u, vy); near(v * v, u * u + 2 * G * h); a_ = math.degrees(math.atan(vy / u))
        Q = 'A %s is projected horizontally with speed %d m s^-1 from %s. The point of projection is %s m above horizontal ground.\nThe %s %s' % (ob, u, pl, g_(h), ob, FREE)
        parts = [('Find the time taken by the %s to reach the ground.' % ob, [['M1', '%s = (1/2) × 9.8t^2' % g_(h)], ['A1', 't = %s' % m23(t, 's')]]),
                 ('Find the horizontal distance travelled by the %s before it reaches the ground.' % ob, [['M1', '%d × %s' % (u, n3(t))], ['A1', m23(x, 'm')]]),
                 ('Find the speed of the %s as it reaches the ground.' % ob, [['M1', 'vertical component: v = 9.8 × %s = %s' % (n3(t), n3(vy))], ['M1', '√(%d^2 + %s^2)' % (u, n3(vy))], ['A1', m23(v, 'm s^-1')]]),
                 ('State one limitation of the model that could affect your answers.', [['B1', LIM % ('air resistance (or the size, spin or shape of the %s, or wind)' % ob)]])]
        out.append(p1(Q, parts, 'Projected horizontally means that the vertical speed starts at 0. The horizontal speed never changes, so the two directions only share the time.'))
    return out

p2 = F.kind(PRO, PM, 'mx_proj_ground', 1640, 'June 2024 Paper 32 Q5')
@F.fam
def f_p2():
    out = []
    for ob, U, tn in [('golf ball', 35, '3/4'), ('football', 20, '4/3'), ('stone', 26, '5/12'), ('ball', 25, '3/4'), ('arrow', 39, '12/5')]:
        s, c, k = TRI[tn]; uy, ux = U * s / k, U * c / k; T_ = 2 * uy / G; X = ux * T_; H = uy * uy / (2 * G); near(H, uy * T_ / 2 - G / 2 * (T_ / 2) ** 2)
        Q = '%s is projected from a point O on horizontal ground with speed %d m s^-1 at an angle α above the horizontal, where tan α = %s\nIt first hits the ground at the point A, as shown in Figure 1.\nThe %s %s\nUsing this model,' % (('An ' if ob[0] in 'aeiou' else 'A ') + ob, U, tn, ob, FREE)
        parts = [('find the greatest height of the %s above the ground,' % ob, [['M1', '0 = (%d sin α)^2 - 2 × 9.8 × h, with %d sin α = %s' % (U, U, g_(uy))], ['A1', 'h = %s' % m23(H, 'm')]]),
                 ('find the time taken by the %s to move from O to A,' % ob, [['M1', '0 = %st - 4.9t^2' % g_(uy)], ['A1', 't = %s' % m23(T_, 's')]]),
                 ('find the distance OA.', [['M1', '%d cos α × %s = %s × %s' % (U, n3(T_), g_(ux), n3(T_))], ['A1', m23(X, 'm')]]),
                 ('The model is refined by including air resistance.\nState how this would change the value of OA.', [['B1', 'OA would be smaller']])]
        out.append(p2(Q, parts, 'Draw the 3, 4, 5 style triangle first to get sin α and cos α exactly. At the greatest height only the vertical speed is zero.', diagram=flight(U, s / c, ul='%d m s<tspan baseline-shift="super" font-size="10">-1</tspan>' % U)))
    return out

ij = lambda a, b: '(%si %s %sj)' % ('' if abs(a) == 1 and a > 0 else '-' if a == -1 else g_(a), '-' if b < 0 else '+', '' if abs(b) == 1 else g_(abs(b)))
p3 = F.kind(PRO, PV, 'mx_proj_vec_basic', 1620, 'Spec 7.5 (velocity in i, j form; layout of June 2019 Paper 32 Q5)')
@F.fam
def f_p3():
    out = []
    for a, b, t in [(12, 24.5, 2), (8, 19.6, 3), (15, 14.7, 1), (20, 29.4, 2.5), (9, 34.3, 4)]:
        vy = b - G * t; y = b * t - G / 2 * t * t; T_ = 2 * b / G; sp = math.hypot(a, vy); assert y > 0
        Q = 'In this question i and j are unit vectors, with i horizontal and j vertically upwards.\nA ball is projected from a point O on horizontal ground with velocity %s m s^-1\nThe ball %s' % (ij(a, b), FREE)
        parts = [('Find the speed of the ball %s seconds after it is projected.' % g_(t), [['M1', 'j component: %s - 9.8 × %s = %s' % (g_(b), g_(t), g_(round(vy, 3)))], ['M1', '√(%d^2 + (%s)^2)' % (a, g_(round(vy, 3)))], ['A1', m23(sp, 'm s^-1')]]),
                 ('Find the position vector of the ball, relative to O, at this time.', [['M1', 'i: %d × %s and j: %s × %s - 4.9 × %s^2' % (a, g_(t), g_(b), g_(t), g_(t))], ['A1', '%s m (or 2 significant figures)' % ij(a * t, float(n3(y)))]]),
                 ('Find the distance from O to the point where the ball lands.', [['M1', '%st - 4.9t^2 = 0, so t = %s' % (g_(b), g_(round(T_, 4)))], ['A1', '%d × %s = %s m' % (a, g_(round(T_, 4)), g_(round(a * T_, 3)))]]),
                 ('State the velocity of the ball as it lands, giving a reason.', [['B1', '%s m s^-1: the horizontal part does not change, and by symmetry the vertical part has the same size in the opposite direction' % ij(a, -b)]])]
        out.append(p3(Q, parts, 'The vector gives you the two components, so there is no resolving to do. Gravity only changes the j part.'))
    return out

p4 = F.kind(PRO, PM, 'mx_proj_cliff_height', 1740, 'June 2025 Paper 32 Q5')
@F.fam
def f_p4():
    out = []
    for U, tn, X in [(15, '3/4', 36), (20, '3/4', 48), (13, '5/12', 30), (25, '4/3', 75), (26, '5/12', 72)]:
        s, c, k = TRI[tn]; ux, uy = U * c / k, U * s / k; t = X / ux; H = G / 2 * t * t - uy * t; assert H > 5; mx = H + uy * uy / (2 * G); near(-H, X * s / c - G * X * X / (2 * ux * ux))
        Q = 'A small stone is projected with speed %d m s^-1 from a point O at the top of a cliff.\nThe point O is H metres vertically above the point N, which is on horizontal ground.\nThe stone is projected at an angle θ above the horizontal, where tan θ = %s\nThe stone hits the ground at the point A, where NA = %d m, as shown in Figure 1.\nThe stone %s\nUsing this model, find' % (U, tn, X, FREE)
        parts = [('the value of H', [['M1', 'horizontally: %d cos θ × t = %d' % (U, X)], ['A1', 't = %s' % g_(t)], ['M1', 'vertically: -H = %d sin θ × t - 4.9t^2' % U], ['A1', '-H = %s × %s - 4.9 × %s^2' % (g_(uy), g_(t), g_(t))], ['A1', 'H = %s' % m23(H)]]),
                 ('the greatest height of the stone above the ground.', [['M1', '0 = %s^2 - 2 × 9.8 × h' % g_(uy)], ['A1', 'h = %s' % n3(uy * uy / (2 * G))], ['A1', 'greatest height = %s + %s = %s' % (n3(uy * uy / (2 * G)), n3(H), m23(mx, 'm'))]])]
        out.append(p4(Q, parts, 'The value from v^2 = u^2 + 2as is the height above O, not above the ground. Add H at the end: many students forget to.', diagram=flight(U, s / c, H, hl='H m', xl='%d m' % X, ul='%d m s<tspan baseline-shift="super" font-size="10">-1</tspan>' % U, ang='θ')))
    return out

p5 = F.kind(PRO, PM, 'mx_proj_cliff_speed', 1780, 'Oct 2021 Paper 32 Q4')
@F.fam
def f_p5():
    out = []
    for ob, U, tn, t in [('stone', 25, '3/4', 4), ('ball', 25, '4/3', 5), ('pebble', 13, '5/12', 2), ('rock', 20, '3/4', 4), ('small package', 30, '4/3', 6)]:
        s, c, k = TRI[tn]; ux, uy = U * c // k, U * s // k; assert ux * k == U * c; h = 5 * t * t - uy * t; vy = 10 * t - uy; v2 = ux * ux + vy * vy; near(v2, U * U + 20 * h)
        Q = 'A %s is thrown with speed %d m s^-1 from a point A at the top of a vertical cliff, at an angle α above the horizontal, where tan α = %s\nThe point A is %d m above the point O, which is at sea level.\nThe %s hits the sea at the point B, as shown in Figure 1.\nThe %s %s\nThe acceleration due to gravity is modelled as having magnitude 10 m s^-2\nUsing the model,' % (ob, U, tn, h, ob, ob, FREE)
        parts = [('find the time taken for the %s to move from A to B,' % ob, [['M1', 'vertically: -%d = %d sin α × t - 5t^2' % (h, U)], ['A1', '5t^2 - %dt - %d = 0' % (uy, h)], ['M1', 'solves the quadratic'], ['A1', 't = %d (the other root is negative)' % t]]),
                 ('find the speed of the %s at the instant when it hits the sea.' % ob, [['B1', 'horizontal component = %d cos α = %d' % (U, ux)], ['M1', 'vertical component: v = %d - 10 × %d' % (uy, t)], ['A1', 'v = %d' % -vy], ['M1', '√(%d^2 + %d^2)' % (ux, vy)], ['A1', '√%d = %s m s^-1' % (v2, m23(math.sqrt(v2)))]]),
                 ('The model does not take air resistance into account.\nState one other limitation of the model.', [['B1', 'for example, g is not exactly 10, or the size or spin of the %s, or wind, is ignored' % ob]])]
        out.append(p5(Q, parts, 'Take up as positive and use one equation for the whole flight. The displacement is -%d because the sea is below A.' % h, diagram=flight(U, s / c, h, start='A', end='B', foot='O', hl='%d m' % h, ul='%d m s<tspan baseline-shift="super" font-size="10">-1</tspan>' % U, g=10)))
    return out

p6 = F.kind(PRO, PM, 'mx_proj_range_height', 1830, 'June 2022 Paper 32 Q5')
@F.fam
def f_p6():
    out = []
    for ob, X, H in [('golf ball', 80, 10), ('stone', 60, 5), ('cricket ball', 120, 15), ('football', 40, 20), ('hockey ball', 140, 10)]:
        a = R_(98, 10) * X / 2; b = 2 * R_(98, 10) * H; U2 = b + a * a / b; ta = R_(4 * H, X); near(U2 * ta / (1 + ta ** 2), a); near(U2 * ta ** 2 / (1 + ta ** 2), b)
        Q = 'A %s is at rest at the point A on horizontal ground.\nThe ball is hit and initially moves at an angle α to the ground.\nIt first hits the ground at the point B, where AB = %d m, as shown in Figure 1.\nThe motion is modelled as that of a particle, moving freely under gravity, whose initial speed is U m s^-1\nUsing this model,' % (ob, X)
        if ob == 'stone': Q = Q.replace('The ball is hit', 'The stone is hit')
        parts = [('show that U^2 sin α cos α = %s' % dc(a), [['M1', 'horizontally: U cos α × t = %d' % X], ['A1', 't = %d/(U cos α)' % X], ['M1', 'vertically: 0 = U sin α × t - 4.9t^2'], ['A1', 't = U sin α/4.9'], ['M1', 'eliminates t'], ['A1*', 'U^2 sin α cos α = 4.9 × %d = %s' % (X, dc(a))]]),
                 ('The ball reaches a greatest height of %d m above the ground.\nShow that U^2 = %s'.replace('The ball', 'The ' + ob) % (H, dc(U2)), [['M1', '0 = (U sin α)^2 - 2 × 9.8 × %d' % H], ['A1', 'U^2 sin^2 α = %s' % dc(b)], ['M1', 'divides the two results: tan α = %s' % fr(ta)], ['A1*', 'U^2 = %s ÷ sin^2 α = %s' % (dc(b), dc(U2))]]),
                 ('In a refinement to the model, the effect of air resistance is included. The initial speed is now V m s^-1, and the ball still moves from A to B.\nState which is greater, U or V, giving a reason for your answer.'.replace('the ball', 'the ' + ob), [['B1', 'V, because air resistance slows the %s down, so it needs a greater initial speed to go as far' % ob]]),
                 ('State one further refinement that would make the model more realistic.', [['B1', 'for example, include the size or spin of the %s, or the effect of wind' % ob]])]
        out.append(p6(Q, parts, 'Two facts about the flight give two equations in U and α. Dividing them leaves tan α, which is easier than using sin^2 α + cos^2 α = 1.', diagram=flight(math.sqrt(U2), float(ta), start='A', end='B', xl='%d m' % X)))
    return out

p7 = F.kind(PRO, PM, 'mx_proj_path', 1850, 'June 2024 Paper 32 Q5')
@F.fam
def f_p7():
    out = []
    for ob, U, tn in [('ball', 35, '3/4'), ('stone', 35, '4/3'), ('golf ball', 28, '3/4'), ('football', 14, '4/3'), ('cricket ball', 42, '3/4')]:
        s, c, k = TRI[tn]; cf = R_(98, 10) / (2 * U * U * R_(c, k) ** 2); X = R_(s, c) / cf; H = R_(s, c) * X / 2 - cf * X ** 2 / 4; near(X, 2 * U * U * s * c / k / k / G); near(H, (U * s / k) ** 2 / (2 * G))
        tx = '%dx/%d' % (s, c); x2 = 'x^2/%d' % cf.q if cf.p == 1 else '%dx^2/%d' % (cf.p, cf.q)
        Q = 'A %s is projected with speed %d m s^-1 from a point O on horizontal ground, at an angle α above the ground, where tan α = %s\nAt time t seconds, the horizontal distance of the %s from O is x metres and its height above the ground is y metres.\nThe %s %s\nUsing the model,' % (ob, U, tn, ob, ob, FREE)
        parts = [('show that y = %s - %s' % (tx, x2), [['M1', 'horizontally: x = %d cos α × t = %st' % (U, dc(R_(U * c, k)))], ['A1', 't = x/%s' % dc(R_(U * c, k))], ['M1', 'vertically: y = %d sin α × t - 4.9t^2' % U], ['A1', 'y = %st - 4.9t^2' % dc(R_(U * s, k))], ['M1', 'substitutes for t'], ['A1*', 'reaches y = %s - %s' % (tx, x2)]]),
                 ('find the distance from O to the point where the %s lands,' % ob, [['M1', 'y = 0: %s = %s' % (tn, x2.replace('x^2', 'x') if cf.p > 1 else 'x/%d' % cf.q)], ['A1', '%s m' % (dc(X) if X.q == 1 else m23(X))]]),
                 ('find the greatest height of the %s above the ground.' % ob, [['M1', 'uses x = %s, half way along (or 0 = (%d sin α)^2 - 2 × 9.8h)' % (dc(X / 2), U)], ['A1', '%s m' % (dc(H) if H.q == 1 else m23(H))]]),
                 ('The model is refined by including air resistance.\nState the effect of this on the greatest height.', [['B1', 'it would be smaller']]), ('State one limitation of the model, apart from air resistance.', [['B1', 'for example, the spin or size of the %s, or wind, is ignored' % ob]])]
        out.append(p7(Q, parts, 'To get y in terms of x, make t the subject of the horizontal equation and substitute. The path is a parabola, so its highest point is half way between the two places where y = 0.'))
    return out

p8 = F.kind(PRO, PM, 'mx_proj_show_speed', 1800, 'Oct 2020 Paper 32 Q5')
@F.fam
def f_p8():
    out = []
    for h, X, U in [(25, 100, 28), (20, 60, 21), (30, 150, 35), (40, 40, 14), (60, 120, 28)]:
        near(U * U, G * X * X / (X + h)); t = X * math.sqrt(2) / U; H = h + U * U / 4 / G
        Q = 'A small ball is projected with speed U m s^-1 from a point O at the top of a vertical cliff.\nThe point O is %d m vertically above the point N, which is on horizontal ground.\nThe ball is projected at an angle of 45° above the horizontal.\nThe ball hits the ground at a point A, where AN = %d m, as shown in Figure 1.\nThe motion of the ball is modelled as that of a particle moving freely under gravity.\nUsing the model,' % (h, X)
        parts = [('show that U = %d' % U, [['M1', 'horizontally: U cos 45° × t = %d' % X], ['A1', 't = %d√2/U' % X], ['M1', 'vertically: -%d = U sin 45° × t - 4.9t^2' % h], ['A1', '-%d = %d - 4.9t^2' % (h, X)], ['dM1', 't^2 = %s, and then t^2 = %d/U^2' % (half_up((X + h) / 4.9, 3), 2 * X * X)], ['A1*', 'U^2 = %d, so U = %d' % (U * U, U)]]),
                 ('find the greatest height of the ball above the ground.', [['M1', '0 = (%d sin 45°)^2 - 2 × 9.8h' % U], ['A1', 'h = %s' % dc(U * U / 4 / G)], ['A1', '%s m' % (dc(H) if abs(H * 10 - round(H * 10)) < 1e-6 else m23(H))]]),
                 ('In a refinement to the model, the effect of air resistance is included. This refined model is used to find a new value of U.\nHow would this new value of U compare with %d, the value given in part (a)?' % U, [['B1', 'it would be greater, because the ball needs a greater speed to go as far']]),
                 ('State one further refinement to the model that would make it more realistic.', [['B1', 'for example, include the size or spin of the ball, wind, or a more accurate value of g']])]
        out.append(p8(Q, parts, 'At 45° the horizontal and vertical components are equal, so U sin 45° × t is the same as the horizontal distance, %d. That removes U from the vertical equation.' % X, diagram=flight(U, 1, h, hl='%d m' % h, xl='%d m' % X, ul='U m s<tspan baseline-shift="super" font-size="10">-1</tspan>', ang='45°')))
    return out

p9 = F.kind(PRO, PM, 'mx_proj_two_angles', 1930, 'June 2023 Paper 32 Q5')
@F.fam
def f_p9():
    out = []
    for U, X, Y, r1, r2 in [(14, 10, 5, 1, 3), (21, 30, 10, 1, 2), (35, 50, 30, 1, 4), (28, 32, 32, 2, 3), (42, 60, 40, 1, 5)]:
        k = G * X * X / (2 * U * U); near(X / k, r1 + r2); near((Y + k) / k, r1 * r2); s2 = r2 * r2 / (1 + r2 * r2); H = U * U * s2 / (2 * G); assert U * U * r2 / (1 + r2 * r2) / G < X; tq = R_(X, U)
        Q = 'A small ball is projected with speed %d m s^-1 from a point O on horizontal ground.\nAfter moving for T seconds, the ball passes through the point A.\nThe point A is %d m horizontally and %d m vertically from the point O, as shown in Figure 1.\nThe motion of the ball from O to A is modelled as that of a particle moving freely under gravity.\nGiven that the ball is projected at an angle α to the ground, use the model to' % (U, X, Y)
        parts = [('show that T = %s' % ('%d/(%d cos α)' % (tq.p, tq.q)), [['M1', 'horizontally: %d cos α × T = %d' % (U, X)], ['A1*', 'T = %d/(%d cos α)' % (tq.p, tq.q)]]),
                 ('show that tan^2 α - %d tan α + %d = 0' % (r1 + r2, r1 * r2), [['M1', 'vertically: %d = %d sin α × T - 4.9T^2' % (Y, U)], ['A1', 'correct equation'], ['M1', 'substitutes for T: %d = %d tan α - %s sec^2 α' % (Y, X, dc(k))], ['M1', 'uses sec^2 α = 1 + tan^2 α'], ['A1*', '%s tan^2 α - %d tan α + %s = 0, then divides by %s' % (dc(k), X, dc(Y + k), dc(k)) if abs(k - 1) > 1e-9 else 'reaches the printed equation']]),
                 ('find the greatest possible height, in metres, of the ball above the ground as the ball moves from O to A.', [['M1', 'solves: tan α = %d or %d, and uses the larger one' % (r1, r2)], ['M1', '0 = (%d sin α)^2 - 2 × 9.8h, with sin^2 α = %d/%d' % (U, r2 * r2, 1 + r2 * r2)], ['A1', m23(H, 'm')]]),
                 ('The model does not include air resistance.\nState one other limitation of the model.', [['B1', 'for example, the size or spin of the ball, or wind, is ignored']])]
        out.append(p9(Q, parts, 'Two angles both take the ball through A. The steeper one goes higher, so use the larger value of tan α in part (c).', diagram=flight(U, r2, through=(X, Y, 'A'), hl='%d m' % Y, xl='%d m' % X, ul='%d m s<tspan baseline-shift="super" font-size="10">-1</tspan>' % U)))
    return out

p10 = F.kind(PRO, PM, 'mx_proj_collide', 1960, 'June 2019 Paper 32 Q5')
@F.fam
def f_p10():
    out = []
    for U, tn, t, D, h in [(25, '3/4', 2, 64, 0), (20, '3/4', 1.5, 45, 6), (26, '5/12', 2, 80, 10), (15, '4/3', 2, 30, 0), (30, '4/3', 2.5, 70, 15)]:
        s, c, k = TRI[tn]; ux, uy = U * c / k, U * s / k; vy = uy - G * t; qx = D / t - ux; qy = uy + h / t; u, th = math.hypot(qx, qy), math.degrees(math.atan2(qy, qx)); near(ux * t + qx * t, D); near(h + uy * t, qy * t); assert qy * t - G / 2 * t * t > 0 and qx > 0
        sp = math.hypot(ux, vy); an = math.degrees(math.atan(abs(vy) / ux))
        pos = 'The points A and B are on horizontal ground, with AB = %d m.' % D if h == 0 else 'The point A is %d m vertically above the point N, which is on horizontal ground. The point B is on the ground, with NB = %d m.' % (h, D)
        Q = '%s\nA small stone P is thrown from the point A with speed %d m s^-1 at an angle α above the horizontal, where tan α = %s\nAt the same instant, a small stone Q is thrown from the point B towards P with speed u m s^-1 at an angle θ above the horizontal.\nThe stones move in the same vertical plane and collide %s seconds after they are thrown.\nThe stones are modelled as particles moving freely under gravity.\nUsing the model,' % (pos, U, tn, g_(t))
        parts = [('find the speed and the direction of motion of P at the instant just before the collision,', [['B1', 'horizontal component = %d cos α = %s' % (U, g_(ux))], ['M1', 'vertical component = %d sin α - 9.8 × %s' % (U, g_(t))], ['A1', dc(vy)], ['M1', '√(%s^2 + (%s)^2)' % (g_(ux), dc(vy))], ['A1', 'speed = %s' % m23(sp, 'm s^-1')], ['A1', 'moving at %s %s the horizontal' % (deg(an), 'below' if vy < 0 else 'above')]]),
                 ('find the value of u and the value of θ.', [['M1', 'horizontally: %s × %s + u cos θ × %s = %d' % (g_(ux), g_(t), g_(t), D)], ['A1', 'u cos θ = %s' % g_(round(qx, 4))], ['M1', 'the heights are equal, and the -4.9t^2 terms cancel: %su sin θ × %s = %s × %s' % ('' if h == 0 else '', g_(t), '%d + %s' % (h, g_(uy)) if h else g_(uy), g_(t))], ['A1', 'u sin θ = %s' % g_(round(qy, 4))], ['A1', 'u = %s' % m23(u)], ['A1', 'θ = %s' % deg(th)]]),
                 ('State one limitation of the model.', [['B1', LIM % 'air resistance, or the size or spin of the stones']])]
        out.append(p10(Q, parts, 'Both stones fall by the same 4.9t^2, so gravity cancels when you compare their heights. That leaves simple equations for the two components of u.'))
    return out

p11 = F.kind(PRO, PM, 'mx_proj_height_then_point', 2010, 'June 2018 Paper 3 Q10')
@F.fam
def f_p11():
    out = []
    for h, X, tn in [(5, 40, R_(3, 4)), (5, 20, R_(3, 2)), (6, 24, R_(3, 2)), (9, 48, R_(5, 4)), (10, 60, R_(1))]:
        a = R_(X * X, 4 * h); Y = a * tn ** 2 - X * tn; assert Y > 0; oth = 1 / (a / X) - tn; assert oth < 0; U2 = 2 * G * h * (1 + 1 / float(tn) ** 2); t = X / math.sqrt(U2 / (1 + float(tn) ** 2)); near(-float(Y), float(X * tn) - G / 2 * t * t)
        Q = 'A small stone is projected from a point O at the top of a vertical cliff with speed U m s^-1 at an angle α above the horizontal.\nThe greatest height of the stone above the level of O is %d m.\nThe stone %s' % (h, FREE)
        gh = R_(98, 5) * h
        parts = [('Show that U^2 = %s/(sin^2 α)' % dc(gh), [['M1', '0 = (U sin α)^2 - 2 × 9.8 × %d' % h], ['A1*', 'U^2 = %s/(sin^2 α)' % dc(gh)]]),
                 ('The stone hits the horizontal ground at the point A, which is %d m horizontally and %s m vertically below O.\nFind the value of tan α.' % (X, fr(Y)), [['M1', 'horizontally: U cos α × t = %d' % X], ['M1', 'vertically: -%s = U sin α × t - 4.9t^2' % fr(Y)], ['A1', '-%s = %d tan α - 4.9 × %d/(U^2 cos^2 α)' % (fr(Y), X, X * X)], ['M1', 'uses part (a) to replace U^2: the last term is %s tan^2 α' % fr(a)], ['A1', '%s tan^2 α - %d tan α - %s = 0' % (fr(a), X, fr(Y))], ['A1', 'tan α = %s (the other root, %s, is negative)' % (fr(tn), fr(oth))]]),
                 ('Find the time taken by the stone to move from O to A.', [['M1', 'U = %s, from part (a)' % n3(math.sqrt(U2))], ['M1', 't = %d/(U cos α)' % X], ['A1', m23(t, 's')]]),
                 ('State one limitation of the model that could affect your answer to part (c).', [['B1', LIM % 'air resistance, or the size or spin of the stone']])]
        out.append(p11(Q, parts, 'Part (a) turns U^2 cos^2 α into something with tan α only, because sin^2 α over cos^2 α is tan^2 α. After that it is one quadratic.'))
    return out

p12 = F.kind(PRO, PM, 'mx_proj_slow_time', 1940, 'Spec 7.5 (time below a given speed; layout of June 2018 Paper 3 Q10)')
@F.fam
def f_p12():
    out = []
    for ob, U, tn, V in [('ball', 25, '4/3', 17), ('stone', 26, '12/5', 12.5), ('firework', 35, '4/3', 29), ('rocket', 39, '12/5', 25), ('ball', 15, '4/3', 10.2)]:
        s, c, k = TRI[tn]; ux, uy = U * c / k, U * s / k; w = math.sqrt(V * V - ux * ux); assert 0 < w < uy; d = 2 * w / G; h = (U * U - V * V) / 2 / G; near(h, (uy * uy - w * w) / 2 / G)
        Q = 'A %s is projected from a point O on horizontal ground with speed %d m s^-1 at an angle α above the horizontal, where tan α = %s\nThe motion of the %s until it returns to the ground is modelled as that of a particle moving freely under gravity.\nUsing the model,' % (ob, U, tn, ob)
        parts = [('write down the least speed of the %s during its motion, giving a reason,' % ob, [['B1', '%s m s^-1' % g_(ux)], ['B1', 'at the highest point the vertical component is 0, and the horizontal component is always %s' % g_(ux)]]),
                 ('find the length of time for which the speed of the %s is less than %s m s^-1' % (ob, g_(V)), [['M1', 'when the speed is %s: %s^2 + v^2 = %s^2' % (g_(V), g_(ux), g_(V))], ['A1', 'v = %s and v = -%s' % (dc(w), dc(w))], ['M1', 'the vertical velocity changes from %s to -%s, so 9.8t = %s' % (dc(w), dc(w), dc(2 * w))], ['A1', 't = %s' % m23(d, 's')]]),
                 ('find the height of the %s above the ground when its speed is %s m s^-1' % (ob, g_(V)), [['M1', '%s^2 = %s^2 - 2 × 9.8h' % (dc(w), g_(uy))], ['A1', m23(h, 'm')]]),
                 ('The model is refined to include air resistance.\nExplain why the least speed would no longer be at the highest point.', [['B1', 'the horizontal component would keep getting smaller, so the speed would still be falling at the highest point']])]
        out.append(p12(Q, parts, 'The speed depends only on the vertical part, because the horizontal part is fixed. The motion is symmetrical, so the slow stretch is centred on the top.'))
    return out

p13 = F.kind(PRO, PM, 'mx_proj_range_general', 2060, 'Spec 7.5 with 5.6 (the range formula; layout of June 2022 Paper 32 Q5)')
@F.fam
def f_p13():
    out = []
    for U, tn in [(28, '1/2'), (35, '1/3'), (21, '1/2'), (42, '2/3'), (49, '1/3')]:
        t_ = R_(tn); s2 = 2 * t_ / (1 + t_ ** 2); X = R_(U * U * 10, 98) * s2; a1 = math.degrees(math.atan(float(t_))); a2 = 90 - a1; mx = R_(U * U * 10, 98); h1, h2 = U * U * math.sin(math.radians(a1)) ** 2 / 2 / G, U * U * math.sin(math.radians(a2)) ** 2 / 2 / G; near(h1 + h2, U * U / 2 / G)
        Q = 'A ball is projected from a point O on horizontal ground with speed U m s^-1 at an angle α above the horizontal, where 0 < α < 90°\nThe ball first hits the ground at a distance R metres from O.\nThe ball %s' % FREE
        parts = [('Show that R = (U^2 sin 2α)/g', [['M1', 'vertically: 0 = U sin α × t - (1/2)gt^2, so t = 2U sin α/g'], ['M1', 'horizontally: R = U cos α × t'], ['A1*', 'R = 2U^2 sin α cos α/g, and 2 sin α cos α = sin 2α']]),
                 ('Given that U = %d, find the greatest possible value of R, and state the value of α for which this happens.' % U, [['B1', 'sin 2α = 1, so α = 45°'], ['B1', 'R = %d^2/9.8 = %s' % (U, dc(mx))]]),
                 ('Given instead that U = %d and R = %s, find the two possible values of α.' % (U, dc(X) if X.q in (1, 2, 5, 10) else n3(X)), [['M1', 'sin 2α = 9.8 × R/%d^2 = %s' % (U, dc(s2) if s2.q in (1, 5, 25, 10) else n3(s2))], ['A1', 'α = %s' % deg(a1)], ['A1', 'α = 90° - %s = %s' % (deg(a1), deg(a2))]]),
                 ('The two greatest heights for the angles in part (c) are H_1 metres and H_2 metres.\nShow that H_1 + H_2 = %s' % dc(R_(U * U * 10, 196)), [['M1', 'greatest height = U^2 sin^2 α/(2g)'], ['M1', 'the angles add up to 90°, so the second one has sin^2 (90° - α) = cos^2 α'], ['A1*', 'the sum is U^2(sin^2 α + cos^2 α)/(2g) = %d/19.6 = %s' % (U * U, dc(R_(U * U * 10, 196)))]])]
        out.append(p13(Q, parts, 'sin 2α takes the same value for 2α and 180° - 2α, so the two angles always add up to 90°. That is the key to the last part.'))
    return out

# ================================================================ 3.9.0 Moments
BEA, TIL, NON, LAD, MO = 'Beams in equilibrium', 'Tilting', 'Non-uniform beams', 'Ladders', 'Moments'
b1 = F.kind(MOM, BEA, 'mx_mom_supports', 1580, 'Spec 9.1 (a beam on two supports; wording of June 2018 Paper 3 Q9)')
@F.fam
def f_b1():
    out = []
    for L_, M, c, d, m, x, ob in [(6, 30, 1, 1, 50, 2, 'child'), (8, 40, 0, 2, 60, 5, 'person'), (5, 24, .5, 1, 10, 3, 'box'), (10, 80, 2, 2, 70, 4, 'gymnast'), (4, 12, 0, 1, 8, 1, 'bag')]:
        sp = L_ - c - d; RD = (M * (L_ / 2 - c) + m * (x - c)) / sp; RC = M + m - RD; near(RC * sp, M * (L_ - d - L_ / 2) + m * (L_ - d - x)); assert RC > 0 and RD > 0
        C_ = 'A' if c == 0 else 'C'
        Q = 'A uniform beam AB has length %s m and mass %d kg. It rests horizontally in equilibrium on two supports at %s and D, where %sDB = %s m.\nA %s of mass %d kg is on the beam at the point E, where AE = %s m, as shown in Figure 1.\nThe beam is modelled as a rod and the %s is modelled as a particle.\nUsing the model,' % (g_(L_), M, C_, '' if c == 0 else 'AC = %s m and ' % g_(c), g_(d), ob, m, g_(x), ob)
        parts = [('find the magnitude of the reaction of the support at D on the beam,', [['M1', 'moments about %s: %sR_D = %dg × %s + %dg × %s' % (C_, g_(sp), M, g_(L_ / 2 - c), m, g_(x - c))], ['A1', 'correct equation'], ['A1', '%s' % m23(RD * G, 'N')]]),
                 ('find the magnitude of the reaction of the support at %s on the beam.' % C_, [['M1', 'vertically: R_%s + R_D = %dg + %dg' % (C_, M, m)], ['A1', m23(RC * G, 'N')]]),
                 ('State how you have used the fact that the beam is uniform.', [['B1', 'the weight of the beam acts at its midpoint, %s m from A' % g_(L_ / 2)]])]
        out.append(b1(Q, parts, 'Take moments about one support, because the reaction there then drops out. A moment needs a weight, so do not leave out g.', diagram=beam(L_, sup=((c, C_), (L_ - d, 'D')), loads=((x, 'E'),), dist=((0, L_, '%s m' % g_(L_)),))))
    return out

b2 = F.kind(MOM, TIL, 'mx_mom_tilt', 1620, 'Spec 9.1 (on the point of tilting; wording of June 2018 Paper 3 Q9)')
@F.fam
def f_b2():
    out = []
    for L_, M, c, e, ob in [(8, 30, 1, 2, 'box'), (6, 24, .5, 1, 'child'), (10, 45, 2, 2, 'person'), (5, 20, 1, 1.5, 'bucket'), (9, 36, 1, 3, 'toolbox')]:
        m = M * (L_ / 2 - e) / e; R = M + m
        Q = 'A uniform plank AB has length %s m and mass %d kg. It rests horizontally on two supports at C and D, where AC = %s m and DB = %s m, as shown in Figure 1.\nWhen a %s of mass m kg is placed at B, the plank is on the point of tilting about D.\nThe plank is modelled as a rod and the %s is modelled as a particle.' % (g_(L_), M, g_(c), g_(e), ob, ob)
        parts = [('State the magnitude of the reaction at C, giving a reason.', [['B1', '0, because the plank is about to lift off the support at C']]),
                 ('Find the value of m.', [['M1', 'moments about D: mg × %s = %dg × %s' % (g_(e), M, g_(L_ / 2 - e))], ['A1', 'correct equation'], ['A1', 'm = %s' % dc(m)]]),
                 ('Find the magnitude of the reaction at D.', [['M1', '%dg + %sg' % (M, dc(m))], ['A1', m23(R * G, 'N')]]),
                 ('The %s is moved from B towards A.\nState, giving a reason, whether the plank will tilt.' % ob, [['B1', 'no: the moment of the %s about D gets smaller, so the plank stays on both supports' % ob]])]
        out.append(b2(Q, parts, '"On the point of tilting about D" is code for "the reaction at C is zero". Then one moments equation about D is enough.', diagram=beam(L_, sup=((c, 'C'), (L_ - e, 'D')), loads=((L_, ''),), dist=((0, c, '%s m' % g_(c)), (L_ - e, L_, '%s m' % g_(e))))))
    return out

b3 = F.kind(MOM, NON, 'mx_mom_ropes', 1650, 'Spec 9.1 (a non-uniform rod held by two ropes; wording of June 2018 Paper 3 Q9)')
@F.fam
def f_b3():
    out = []
    for L_, M, c, k, m in [(5, 30, 4, 3, 5), (6, 40, 5, 4, 8), (8, 24, 6, 2, 4), (4, 15, 3, 2, 3), (10, 60, 8, 3, 10)]:
        x = R_(k * c, k + 1); TA = M / (k + 1); tc2 = (M * float(x) + m * L_) / c; ta2 = M + m - tc2; assert ta2 > 0
        Q = 'A non-uniform beam AB has length %d m and mass %d kg. It is held horizontally in equilibrium by two vertical ropes, one attached at A and the other at C, where AC = %d m, as shown in Figure 1.\nThe tension in the rope at C is %s times the tension in the rope at A.\nThe beam is modelled as a rod and the ropes are modelled as light strings.\nUsing the model,' % (L_, M, c, {2: '2', 3: '3', 4: '4'}[k])
        parts = [('find the tension in the rope at A,', [['M1', 'vertically: T + %dT = %dg' % (k, M)], ['A1', m23(TA * G, 'N')]]),
                 ('find the distance of the centre of mass of the beam from A.', [['M1', 'moments about A: %dg × x = %dT × %d' % (M, k, c)], ['A1', 'x = %s m' % (dc(x) if x.q in (1, 2, 4, 5) else fr(x))]]),
                 ('A particle of mass %d kg is now attached at B and the beam stays horizontal.\nFind the new tension in the rope at C.' % m, [['M1', 'moments about A: %d × T_C = %dg × %s + %dg × %d' % (c, M, dc(x) if x.q in (1, 2, 4, 5) else fr(x), m, L_)], ['A1', 'correct equation'], ['A1', m23(tc2 * G, 'N')]]),
                 ('State what the word "light" tells you about the ropes in this model.', [['B1', 'the weight of each rope is ignored']])]
        out.append(b3(Q, parts, 'Non-uniform means that the weight does not act in the middle, so call its distance x. The ratio of the tensions tells you where it is.', diagram=beam(L_, ropes=((0, 'A'), (c, 'C')), dist=((0, c, '%d m' % c),))))
    return out

b4 = F.kind(MOM, LAD, 'mx_mom_ladder_basic', 1760, 'June 2025 Paper 32 Q6')
@F.fam
def f_b4():
    out = []
    for M, l, tn in [(20, 6, '12/5'), (15, 5, '4/3'), (25, 8, '24/7'), (18, 4, '15/8'), (30, 10, '12/5')]:
        ta = R_(tn); S_ = M * G / (2 * float(ta)); mu = 1 / (2 * ta); s, c, k = TRI[tn]; near(S_ * l * s / k, M * G * l / 2 * c / k)
        Q = 'A uniform ladder AB has mass %d kg and length %d m.\nThe end A is on rough horizontal ground and the end B is against a smooth vertical wall.\nThe ladder is in equilibrium in a vertical plane perpendicular to the wall, and makes an angle θ with the ground, where tan θ = %s, as shown in Figure 1.\nThe ladder is modelled as a uniform rod.\nUsing the model,' % (M, l, tn)
        parts = [('find the magnitude of the normal reaction of the ground on the ladder,', [['B1', '%dg = %s' % (M, m23(M * G, 'N'))]]),
                 ('show that the magnitude of the normal reaction of the wall on the ladder is %s N, to 3 significant figures,' % n3(S_), [['M1', 'moments about A: S × %d sin θ = %dg × %s cos θ' % (l, M, g_(l / 2))], ['A1', 'correct equation'], ['A1*', 'S = %dg/(2 tan θ) = %s' % (M, n3(S_))]]),
                 ('find the least possible value of the coefficient of friction between the ladder and the ground.', [['B1', 'horizontally: F = S'], ['M1', 'uses F ≤ μR: μ ≥ %s/%s' % (n3(S_), n3(M * G))], ['A1', '%s or %s' % (fr(mu), n3(mu))]]),
                 ('A builder stands on the ladder at its midpoint.\nState, giving a reason, whether your answer to part (c) would change.', [['B1', 'no: the total weight still acts at the midpoint, so F and R both increase in the same ratio']])]
        out.append(b4(Q, parts, 'Moments about A get rid of both forces at the ground, so S comes straight out. The wall is smooth, so there is no friction there.', diagram=ladder(float(ta))))
    return out

b5 = F.kind(MOM, MO, 'mx_mom_hinge', 1820, 'June 2018 Paper 3 Q9')
@F.fam
def f_b5():
    out = []
    for M, l, m, tn in [(10, 4, 5, '3/4'), (8, 3, 12, '4/3'), (12, 5, 4, '5/12'), (6, 2, 7, '3/4'), (20, 6, 15, '4/3')]:
        s, c, k = TRI[tn]; T_ = (M / 2 + m) * G * k / s; X = T_ * c / k; Y = (M + m) * G - T_ * s / k; near(Y, M * G / 2); R = math.hypot(X, Y); an = math.degrees(math.atan(Y / X))
        Q = 'A uniform rod AB has mass %d kg and length %d m. The end A is freely hinged to a vertical wall.\nA particle of mass %d kg is attached to the rod at B.\nThe rod is held in equilibrium in a horizontal position by a light string. One end of the string is attached to B and the other end is attached to the wall at the point D, vertically above A.\nThe string makes an angle α with the rod, where tan α = %s, as shown in Figure 1.' % (M, l, m, tn)
        parts = [('Find the tension in the string.', [['M1', 'moments about A: T sin α × %d = %dg × %s + %dg × %d' % (l, M, g_(l / 2), m, l)], ['A1', 'correct equation'], ['A1', 'T = %s' % m23(T_, 'N')]]),
                 ('Find the magnitude of the force exerted on the rod by the hinge at A.', [['M1', 'horizontally: X = T cos α'], ['A1', 'X = %s' % n3(X)], ['M1', 'vertically: Y + T sin α = %dg' % (M + m)], ['A1', 'Y = %s' % n3(Y)], ['M1', '√(X^2 + Y^2)'], ['A1', m23(R, 'N')]]),
                 ('State how you have used the fact that the string is light.', [['B1', 'the tension is the same all the way along the string (its weight is ignored)']])]
        out.append(b5(Q, parts, 'A hinge can push in any direction, so give it two components, X and Y. Moments about A avoid both, which gives T first.', diagram=wall_rod(s / c, load=(1, ''))))
    return out

b6 = F.kind(MOM, BEA, 'mx_mom_walk', 1790, 'Spec 9.1 (how far someone can walk; layout of June 2018 Paper 3 Q9)')
@F.fam
def f_b6():
    out = []
    for L_, M, c, m, Tm, who in [(8, 40, 6, 60, 70, 'painter'), (10, 50, 8, 75, 82, 'gymnast'), (6, 30, 5, 50, 54, 'student'), (12, 60, 9, 80, 104, 'builder'), (5, 20, 4, 45, 35, 'child')]:
        x = R_(Tm * c * 2 - M * L_, 2 * m); assert 0 < x < L_, x; ta = M + m - Tm; assert ta > 0
        Q = 'A uniform plank AB has length %d m and mass %d kg. It is held horizontally in equilibrium by two vertical ropes attached at A and at C, where AC = %d m, as shown in Figure 1.\nA %s of mass %d kg stands on the plank at a distance x metres from A.\nThe plank is modelled as a rod, the ropes as light strings and the %s as a particle.' % (L_, M, c, who, m, who)
        parts = [('Show that the tension in the rope at C is (%s(%s + %sx))/%d newtons.' % ('g', g_(M * L_ / 2), m, c), [['M1', 'moments about A: %dT = %dg × %s + %dg × x' % (c, M, g_(L_ / 2), m)], ['A1', 'correct equation'], ['A1*', 'divides by %d' % c]]),
                 ('The rope at C will break if its tension is more than %dg newtons.\nFind the greatest value of x for which the rope does not break.' % Tm, [['M1', '(%s + %sx)/%d = %d' % (g_(M * L_ / 2), m, c, Tm)], ['A1', 'x = %s' % (dc(x) if x.q in (1, 2, 4, 5, 10) else '%s or %s' % (fr(x), n3(x)))]]),
                 ('Find the tension in the rope at A when x has this value.', [['M1', 'vertically: T_A = %dg + %dg - %dg' % (M, m, Tm)], ['A1', m23(ta * G, 'N')]]),
                 ('State one way in which the model could be made more realistic.', [['B1', 'for example, allow the plank to bend, or do not treat the %s as standing at a single point' % who]])]
        out.append(b6(Q, parts, 'Find the tension in terms of x first. "Greatest x" then means putting the tension equal to its largest allowed value.', diagram=beam(L_, ropes=((0, 'A'), (c, 'C')), loads=((min(float(x) * .8, L_ * .55), ''),), dist=((0, c, '%d m' % c),))))
    return out

b7 = F.kind(MOM, LAD, 'mx_mom_ladder_two', 1940, 'June 2025 Paper 32 Q6')
@F.fam
def f_b7():
    out = []
    for k, f, tn in [(3, R_(1, 2), '4/3'), (4, R_(3, 2), '12/5'), (2, R_(1, 2), '4/3'), (5, R_(8, 5), '15/8'), (3, R_(4, 3), '12/5')]:
        ta = R_(tn); S1 = (R_(1, 2) + k * f / 2) / ta; S2 = (R_(1, 2) + k) / ta; mu = S2 / (1 + k); assert mu < 1
        ac = mg(f, 'a')
        Q = 'A uniform ladder AB has mass M and length 2a.\nThe end A is on rough horizontal ground and the end B is against a smooth vertical wall.\nA particle of mass %dM is attached to the ladder at the point C, where AC = %s\nThe ladder is in equilibrium in a vertical plane perpendicular to the wall, and makes an angle θ with the ground, where tan θ = %s, as shown in Figure 1.\nThe ladder is modelled as a rod.' % (k, ac, tn)
        parts = [('Find, in terms of M and g, the magnitude of the normal reaction of the ground on the ladder at A.', [['B1', '%dMg' % (k + 1)]]),
                 ('Show that the magnitude of the normal reaction of the wall on the ladder at B is %s' % mg(S1), [['M1', 'moments about A: S × 2a sin θ = Mga cos θ + %dMg × %s cos θ' % (k, ac)], ['A1', 'correct equation'], ['A1*', 'divides by 2a sin θ and uses tan θ = %s' % tn]]),
                 ('In a new model the wall is rough.\nExplain how this would affect the magnitude of the normal reaction at A.', [['B1', 'it would be smaller, because friction at B acts upwards and supports some of the weight']]),
                 ('The wall is again modelled as smooth. The particle is moved from C to B, and the ladder is now in limiting equilibrium.\nFind the coefficient of friction between the ladder and the ground.', [['M1', 'moments about A: S × 2a sin θ = Mga cos θ + %dMg × 2a cos θ' % k], ['A1', 'S = %s' % mg(S2)], ['B1', 'horizontally: F = S'], ['M1', 'uses F = μ × %dMg' % (k + 1)], ['dM1', 'solves for μ'], ['A1', 'μ = %s' % (fr(mu) if mu.q < 100 else '%s or %s' % (fr(mu), n3(mu)))]])]
        out.append(b7(Q, parts, 'Moving the particle up does not change the reaction at the ground, but it increases the moment about A. So S, and the friction needed, both go up.', diagram=ladder(float(ta), mark=(float(f) / 2, 'C', '(%dM)' % k))))
    return out

b8 = F.kind(MOM, LAD, 'mx_mom_rod_wall', 1960, 'June 2023 Paper 32 Q6')
@F.fam
def f_b8():
    out = []
    for tn, far in [('4/3', True), ('5/4', False), ('3/2', True), ('5/6', False), ('2', True)]:
        ta = R_(tn); mu = 1 / (2 * ta); R = math.sqrt(1 + float(mu) ** 2)
        Q = 'A rod AB has mass M and length 2a.\nThe rod has its end A on rough horizontal ground and its end B against a smooth vertical wall.\nThe rod makes an angle θ with the ground, as shown in Figure 1.\nThe rod is at rest in limiting equilibrium.\nThe magnitude of the normal reaction of the wall on the rod at B is S.\nIn an initial model, the rod is modelled as being uniform. Use this model to answer parts (b), (c) and (d).'
        parts = [('State the direction (left or right on Figure 1) of the frictional force acting on the rod at A. Give a reason for your answer.', [['B1', 'to the right, because it has to balance the reaction of the wall, which acts to the left']]),
                 ('By taking moments about A, show that S = (Mg cot θ)/2', [['M1', 'moments about A'], ['A1', 'S × 2a sin θ = Mg × a cos θ'], ['A1*', 'S = (Mg cot θ)/2']]),
                 ('The coefficient of friction between the rod and the ground is μ\nGiven that tan θ = %s, find the value of μ' % tn, [['B1', 'vertically: R = Mg'], ['B1', 'horizontally: F = S'], ['M1', 'uses F = μR'], ['M1', 'μMg = (1/2)Mg × %s' % fr(1 / ta)], ['A1', 'μ = %s' % fr(mu)]]),
                 ('Find, in terms of M and g, the magnitude of the resultant force acting on the rod at A.', [['M1', 'the resultant of R and F: √(R^2 + F^2)'], ['A1', 'Mg√(1 + (%s)^2)' % fr(mu)], ['A1', '%sMg' % n3(R)]]),
                 ('In a new model, the rod is modelled as being non-uniform, with its centre of mass closer to %s than it is to %s.\nState how this would affect the magnitude of the normal reaction of the wall, giving a reason.' % (('B', 'A') if far else ('A', 'B')), [['B1', 'it would be %s, because the moment of the weight about A would be %s' % (('greater',) * 2 if far else ('smaller',) * 2)]])]
        out.append(b8(Q, parts, 'With letters only, a length a cancels from every term in the moments equation. The force at A is the resultant of R and F, not just R.', diagram=ladder(float(ta))))
    return out

b9 = F.kind(MOM, MO, 'mx_mom_string', 1980, 'June 2022 Paper 32 Q4')
@F.fam
def f_b9():
    out = []
    for k, f, cs in [(2, R_(1, 2), (4, 3, 5)), (3, R_(1), (3, 4, 5)), (1, R_(3, 2), (4, 3, 5)), (4, R_(1, 2), (12, 5, 13)), (2, R_(5, 4), (4, 3, 5))]:
        co, si = R_(cs[0], cs[2]), R_(cs[1], cs[2]); t = (1 + k * f) / 2; V = 1 + k - t * co ** 2; Fr = t * co * si; mu = Fr / V; assert V > 0
        ac = mg(f, 'a')
        Q = 'A uniform rod AB has mass M and length 2a\nA particle of mass %sM is attached to the rod at the point C, where AC = %s\nThe rod rests with its end A on rough horizontal ground.\nThe rod is held in equilibrium at an angle θ to the ground by a light string that is attached to the end B of the rod.\nThe string is perpendicular to the rod, as shown in Figure 1.' % ('' if k == 1 else k, ac)
        parts = [('Explain why the frictional force acting on the rod at the point A acts horizontally to the right on the diagram.', [['B1', 'the tension has a horizontal component to the left, and the only other horizontal force is the friction, so it has to act to the right']]),
                 ('The tension in the string is T\nShow that T = %s' % (mg(t) + ' cos θ' if t.q == 1 else '(%s cos θ)/%d' % (mg(t.p), t.q)), [['M1', 'moments about A'], ['A1', 'T × 2a = Mg × a cos θ + %sMg × %s cos θ' % ('' if k == 1 else k, ac)], ['A1*', 'divides by 2a']]),
                 ('Given that cos θ = %s, show that the magnitude of the vertical force exerted by the ground on the rod at A is %s' % (fr(co), mg(V)), [['M1', 'vertically: V + T cos θ = %dMg' % (k + 1)], ['A1', 'V = %dMg - %s × (%s)^2' % (k + 1, mg(t), fr(co))], ['A1*', mg(V)]]),
                 ('The coefficient of friction between the rod and the ground is μ\nGiven that the rod is in limiting equilibrium, show that μ = %s' % fr(mu), [['M1', 'horizontally: F = T sin θ'], ['A1', 'F = %s' % mg(Fr)], ['M1', 'uses F = μV'], ['A1*', 'μ = %s' % fr(mu)]])]
        out.append(b9(Q, parts, 'The string is at right angles to the rod, so its distance from A is the full 2a. Resolve T afterwards: T cos θ is vertical and T sin θ is horizontal.', diagram=rod_peg(cs[1] / cs[0], 1, string=True, mark=(float(f) / 2, 'C', '(%sM)' % ('' if k == 1 else k)))))
    return out

b10 = F.kind(MOM, MO, 'mx_mom_peg', 2010, 'June 2024 Paper 32 Q6')
@F.fam
def f_b10():
    out = []
    for cf, tn in [(R_(3, 2), '3/4'), (R_(4, 3), '4/3'), (R_(8, 5), '3/4'), (R_(3, 2), '5/12'), (R_(6, 5), '4/3')]:
        s, c, k = TRI[tn]; co, si = R_(c, k), R_(s, k); S_ = co / cf; V = 1 - S_ * co; mu = S_ * si / V; assert 0 < mu < 1.3
        Q = 'A uniform rod AB has mass M and length 2a\nThe rod rests with its end A on rough horizontal ground and rests against a small smooth peg at the point C of the rod, where AC = %s\nThe rod is in a vertical plane and makes an angle α with the ground, where tan α = %s, as shown in Figure 1.\nThe rod is in limiting equilibrium.' % (mg(cf, 'a'), tn)
        parts = [('Show that the magnitude of the reaction of the peg on the rod is %s' % mg(S_), [['M1', 'moments about A'], ['A1', 'S × %s = Mg × a cos α' % mg(cf, 'a')], ['A1*', 'S = %s × %s = %s' % (mg(1 / cf), fr(co), mg(S_))]]),
                 ('Find the coefficient of friction between the rod and the ground.', [['M1', 'vertically: R + S cos α = Mg'], ['A1', 'R = %s' % mg(V)], ['M1', 'horizontally: F = S sin α'], ['A1', 'F = %s' % mg(S_ * si)], ['dM1', 'uses F = μR'], ['A1', 'μ = %s' % ('%s or %s' % (fr(mu), n3(mu)) if mu.q > 1 else fr(mu))]]),
                 ('State the direction of the reaction of the peg on the rod, giving a reason.', [['B1', 'at right angles to the rod, because the peg is smooth']])]
        out.append(b10(Q, parts, 'The reaction at a smooth peg is at right angles to the rod, never vertical. That is the most common mistake on this question.', diagram=rod_peg(s / c, float(cf) / 2, peg='', ang='α')))
    return out

b11 = F.kind(MOM, LAD, 'mx_mom_inequality', 2050, 'Oct 2021 Paper 32 Q3')
@F.fam
def f_b11():
    out = []
    for tn, mu in [('5/4', '1/4'), ('4/3', '1/5'), ('3/4', '1/2'), ('1', '1/3'), ('3/2', '1/4')]:
        ta, m_ = R_(tn), R_(mu); S_ = 1 / (2 * ta); lo, hi = S_ - m_, S_ + m_; assert lo > 0
        Q = 'A beam AB has mass m and length 2a.\nThe beam rests in equilibrium with A on rough horizontal ground and with B against a smooth vertical wall.\nThe beam is inclined to the horizontal at an angle θ, as shown in Figure 1.\nThe coefficient of friction between the beam and the ground is μ\nThe beam is modelled as a uniform rod resting in a vertical plane that is perpendicular to the wall.\nUsing the model,'
        parts = [('show that μ ≥ (cot θ)/2', [['M1', 'moments about A: S × 2a sin θ = mg × a cos θ'], ['A1', 'S = (mg cot θ)/2'], ['B1', 'vertically R = mg, and horizontally F = S'], ['M1', 'uses F ≤ μR'], ['A1*', '(mg cot θ)/2 ≤ μmg, so μ ≥ (cot θ)/2']]),
                 ('A horizontal force of magnitude kmg, where k is a constant, is now applied to the beam at A. It acts in the direction from the point A towards the wall.\nGiven that tan θ = %s and μ = %s, find the range of values of k for which the beam stays in equilibrium.' % (tn, mu), [['M1', 'the force acts at A, so S is still (mg cot θ)/2 = %s' % mg(S_, 'mg')], ['M1', 'horizontally: kmg and the friction together balance S'], ['A1', 'about to slide away from the wall: k + %s = %s' % (mu, fr(S_))], ['A1', 'about to slide towards the wall: k - %s = %s' % (mu, fr(S_))], ['A1', '%s ≤ k ≤ %s' % (fr(lo), fr(hi))]])]
        out.append(b11(Q, parts, 'Friction can act either way at A. The least k has friction helping the push, and the greatest k has friction against it.', diagram=ladder(float(ta))))
    return out

b12 = F.kind(MOM, MO, 'mx_mom_ramp', 2000, 'June 2019 Paper 32 Q4')
@F.fam
def f_b12():
    out = []
    for M, l, ac, sn, ob in [(20, 6, 5, (7, 24, 25), 'ramp'), (25, 5, 4, (3, 4, 5), 'ramp'), (12, 4, 3, (5, 12, 13), 'plank'), (30, 8, 6, (7, 24, 25), 'ramp'), (16, 10, 8, (3, 4, 5), 'beam')]:
        si, co = sn[0] / sn[2], sn[1] / sn[2]; S_ = M * G * l / 2 * co / ac; V = M * G - S_ * co; Fr = S_ * si; R = math.hypot(V, Fr); near(R ** 2, (M * G) ** 2 + S_ ** 2 - 2 * M * G * S_ * co)
        Q = 'A %s, AB, of length %d m and mass %d kg, rests in equilibrium with the end A on rough horizontal ground.\nThe %s rests on a smooth solid cylindrical drum which is partly under the ground. The drum is fixed with its axis at the same horizontal level as A.\nThe point of contact between the %s and the drum is C, where AC = %d m, as shown in Figure 1.\nThe %s is at rest in a vertical plane which is perpendicular to the axis of the drum, at an angle θ to the horizontal, where sin θ = %d/%d\nThe %s is modelled as a uniform rod.' % (ob, l, M, ob, ob, ac, ob, sn[0], sn[2], ob)
        parts = [('Explain why the reaction from the drum on the %s at the point C acts in a direction which is perpendicular to the %s.' % (ob, ob), [['B1', 'the drum is smooth, so there is no friction at C and the only force there is a normal reaction']]),
                 ('Find the magnitude of the resultant force acting on the %s at A.' % ob, [['M1', 'moments about A: %dS = %dg × %s cos θ' % (ac, M, g_(l / 2))], ['A1', 'correct equation'], ['A1', 'S = %s' % n3(S_)], ['M1', 'vertically: R + S cos θ = %dg' % M], ['A1', 'R = %s' % n3(V)], ['M1', 'horizontally: F = S sin θ'], ['A1', 'F = %s' % n3(Fr)], ['M1', '√(R^2 + F^2)'], ['A1', m23(R, 'N')]]),
                 ('The %s is still in equilibrium in the position shown in Figure 1 but the %s is not now modelled as being uniform.\nGiven that the centre of mass of the %s is assumed to be closer to A than to B, state how this would affect the magnitude of the normal reaction between the %s and the drum at C.' % ((ob,) * 4), [['B1', 'it would be smaller, because the moment of the weight about A would be smaller']])]
        out.append(b12(Q, parts, 'There are three unknown forces, S, R and F, so you need three equations: one of moments and two of resolving. The resultant at A combines R and F.', diagram=drum(sn[0] / sn[1], ac / l)))
    return out

b13 = F.kind(MOM, MO, 'mx_mom_block_x', 1970, 'June 2018 Paper 3 Q9')
@F.fam
def f_b13():
    out = []
    for k, tn, xb, Tm in [(3, '4/3', 2, 5), (2, '3/4', 1, 4), (2, '4/3', 2, 3), (4, '3/4', 1, 6), (3, '3/4', 2, 7)]:
        s, c, h = TRI[tn]; q_ = R_(h, 3 * s); f = lambda x: q_ * (2 + k * R_(x)); X = f(xb) * R_(c, h); Y = 1 + k - f(xb) * R_(s, h); mx = (R_(Tm) / q_ - 2) / k; assert 0 < mx < 4, mx; assert Y != 0
        cof = '(%sMg(2a + %dx))/(%da)' % ('' if q_.p == 1 else q_.p, k, q_.q)
        Q = 'A plank AB, of length 4a and mass M, is held in a horizontal position with the end A against a rough vertical wall.\nThe plank is held by a light rope. One end of the rope is attached to the plank at C, where AC = 3a, and the other end is attached to the wall at the point D, vertically above A.\nThe rope makes an angle α with the plank, where tan α = %s, as shown in Figure 1.\nA small block of mass %dM is placed on the plank at a distance x from A. The plank is in equilibrium.\nThe plank is modelled as a uniform rod and the block as a particle.\nUsing the model,' % (tn, k)
        parts = [('show that the tension in the rope is %s' % cof, [['M1', 'moments about A: T sin α × 3a = Mg × 2a + %dMg × x' % k], ['A1', 'correct equation'], ['A1*', 'uses sin α = %d/%d' % (s, h)]]),
                 ('Given that the horizontal component of the force exerted on the plank at A by the wall has magnitude %s, find x in terms of a.' % mg(X), [['M1', 'horizontally: T cos α = %s' % mg(X)], ['A1', 'x = %sa' % ('' if xb == 1 else xb)]]),
                 ('For this value of x, find the magnitude and direction of the vertical component of the force exerted on the plank at A by the wall.', [['M1', 'vertically: Y + T sin α = %dMg' % (k + 1)], ['A1', 'Y = %s' % mg(abs(Y))], ['A1', 'upwards' if Y > 0 else 'downwards']]),
                 ('The rope will break if its tension is greater than %dMg\nFind the greatest possible value of x, in terms of a.' % Tm, [['M1', '%s = %dMg' % (cof, Tm)], ['dM1', 'solves for x'], ['A1', 'x = %s' % mg(mx, 'a')]])]
        out.append(b13(Q, parts, 'Take moments about A so that the unknown force from the wall drops out. After that each part is one equation with T known.', diagram=wall_rod(s / c, .75, load=(.35, '(%dM)' % k))))
    return out

def drum(tan_, frac):
    """a ramp AB with A on the ground resting on a half-buried drum at C"""
    a = math.atan(tan_); R = min(270, 345 / (frac * (1 / math.cos(a) + tan_))); gx, gy = 50, 200; ac = frac * R; r = ac * math.tan(a); ox = gx + ac / math.cos(a); cx, cy = gx + ac * math.cos(a), gy - ac * math.sin(a)
    b = [L(20, 200, ox - r, 200), L(ox + r, 200, 400, 200), '<path d="M%.1f,200 A%.1f,%.1f 0 0 1 %.1f,200" fill="none" stroke="#000" stroke-width="1.4"/>' % (ox - r, r, r, ox + r)]
    b += [L(gx, gy, gx + R * math.cos(a), gy - R * math.sin(a), 3), T(gx - 6, gy - 8, 'A', True, 'end'), T(gx + R * math.cos(a) + 10, gy - R * math.sin(a), 'B', True), T(cx - 6, cy - 9, 'C', True)]
    b += [T(gx + 66 * math.cos(a / 2), gy - 66 * math.sin(a / 2) + 5, 'θ', True), '<path d="M%.1f,%.1f A52,52 0 0 0 %.1f,%.1f" fill="none" stroke="#000"/>' % (gx + 52, gy, gx + 52 * math.cos(a), gy - 52 * math.sin(a))]
    return _svg(420, 225, b)
