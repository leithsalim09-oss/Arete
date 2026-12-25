"""Mechanics twists (25 Dec 2026): longer Paper 3 style questions, one idea added to a familiar set-up.
No real 9MA0/32 paper is held, so `source` says "9MA0 Paper 3 style" and names the spec points, never a real question.
g = 9.8 throughout. Every answer is computed, and motion answers are checked by a second method."""
import math
import re
from sympy import Rational as R_, symbols, solve, sqrt, diff, integrate, S, nsimplify
from core import half_up, num
from t_mock184 import fr, poly_txt
from t_mockspec2 import item
from t_twist_stats import register_all
import svgfig

RATE = {}
G = 9.8
n3 = lambda v: num(v, 3)
g_ = lambda v: '%g' % v
TAKE = '\n[Take g = 9.8 m s^-2]'
TRI = {'3/4': (3, 4, 5), '4/3': (4, 3, 5), '5/12': (5, 12, 13), '12/5': (12, 5, 13), '7/24': (7, 24, 25)}


def f_proj_point():
    out = []
    for tan_, X, Y, ctx in [('3/4', 40, 10, 'A golf ball is hit from a point O on horizontal ground. It just clears the top of a tree'), ('4/3', 24, 14, 'A football is kicked from a point O on horizontal ground. It just clears the top of a fence'), ('3/4', 60, 21, 'A stone is thrown from a point O on horizontal ground. It just clears the top of a wall'), ('5/12', 48, 8, 'A ball is hit from a point O on horizontal ground. It just clears the top of a hedge'), ('4/3', 30, 22, 'An arrow is fired from a point O on horizontal ground. It just clears the top of a building')]:
        s, c, h = TRI[tan_]; ta = s / c; ca = c / h; sa = s / h
        drop = X * ta - Y; T = math.sqrt(2 * drop / G); U = X / (ca * T)
        assert abs(U * sa * T - G * T * T / 2 - Y) < 1e-9
        H = (U * sa) ** 2 / (2 * G); vy = U * sa - G * T
        up = vy > 0
        q = '%s which is %d metres high and %d metres horizontally from O.\nThe initial velocity is U m s^-1 at an angle α above the horizontal, where tan α = %s\nThe motion is modelled as that of a particle moving freely under gravity.' % (ctx, Y, X, tan_) + TAKE
        parts = [('Show that the time taken to reach the top of the %s is %s seconds, to 3 significant figures.' % (ctx.split()[-1], n3(T)), [['M1', 'horizontally: %d = (U cos α)T' % X], ['M1', 'vertically: %d = (U sin α)T - 4.9T^2' % Y], ['M1', 'divides, or replaces (U sin α)T by %d tan α = %s: 4.9T^2 = %s - %d = %s' % (X, g_(X * ta), g_(X * ta), Y, g_(drop))], ['A1*', 'T = %.4f, which is %s to 3 significant figures' % (T, n3(T))]]),
                 ('Find the value of U.', [['M1', 'U = %d/(T cos α) with cos α = %d/%d' % (X, c, h)], ['A1', 'U = %s (or %s)' % (n3(U), num(U, 2))]]),
                 ('Determine whether the %s is still rising as it passes over the %s.' % (ctx.split(' is ')[0].split(' ', 1)[1], ctx.split()[-1]), [['M1', 'vertical velocity = U sin α - 9.8T = %s - %s' % (n3(U * sa), n3(G * T))], ['A1', '%s m s^-1, so it is %s' % (n3(vy), 'still rising' if up else 'already falling')]]),
                 ('State one limitation of the model that could affect the value of U.', [['B1', 'for example, it ignores air resistance (or spin, wind, or the size of the object)']])]
        out.append(item('3.7.4 Projectiles', 'Passing through a point', 1830, q, parts=parts, source='9MA0 Paper 3 style (Spec 7.5)', tpl='twm_proj_point',
                        expl='U is unknown in both directions, but (U sin α)T is just (U cos α)T × tan α, which is the horizontal distance times tan α. That gets rid of U and leaves only T.'))
    return out


def f_table_stop():
    out = []
    for mp, mq, mu, h in [(3, 2, '1/4', .8), (2, 1.5, '1/5', .6), (4, 3, '1/3', 1.2), (5, 4, '2/5', .9), (2.5, 2, '3/10', 1.0)]:
        m_ = float(R_(mu)); a = (mq * G - m_ * mp * G) / (mp + mq); T = mq * (G - a); v = math.sqrt(2 * a * h); d2 = v * v / (2 * m_ * G)
        assert abs(T - m_ * mp * G - mp * a) < 1e-9 and a > 0
        # energy check: mq g h - friction x total = 0 KE at the end (Q's KE is lost when it lands)
        assert abs(mq * G * h - m_ * mp * G * h - .5 * (mp + mq) * v * v) < 1e-9
        tot = h + d2
        F = svgfig.Frame(0, 10, 0, 6, W=360, H=210, pad=14)
        F.line(0.5, 4, 7, 4); F.line(7, 4, 7, 0.3); F.out.append('<circle cx="%.1f" cy="%.1f" r="11" fill="#fff" stroke="#000"/>' % (F.sx(7.3), F.sy(4.25)))
        yt = F.sy(4.25) - 11; F.out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000"/>' % (F.sx(2.6), yt, F.sx(7.3), yt))
        xr = F.sx(7.3) + 11; F.out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000"/>' % (xr, F.sy(4.25), xr, F.sy(2)))
        F.out.append('<circle cx="%.1f" cy="%.1f" r="5"/><circle cx="%.1f" cy="%.1f" r="5"/>' % (F.sx(2.6), F.sy(4) - 6, xr, F.sy(2)))
        F.label(2.6, 4, 'P', dy=-18); F.label(2.6, 4, '%s kg' % g_(mp), False, dy=20); F.out.append('<text x="%.1f" y="%.1f"><tspan font-style="italic">Q</tspan></text>' % (xr + 10, F.sy(2) + 5)); F.out.append('<text x="%.1f" y="%.1f">%s kg</text>' % (xr - 14, F.sy(2) + 24, g_(mq)))
        fr_ = m_ * mp * G
        q = 'Figure 1 shows a particle P of mass %s kg on a rough horizontal table. It is attached to a particle Q of mass %s kg by a light inextensible string which passes over a small smooth pulley at the edge of the table. Q hangs freely %s metres above a horizontal floor.\nThe coefficient of friction between P and the table is %s\nThe system is released from rest with the string taut. In the motion that follows, P does not reach the pulley.' % (g_(mp), g_(mq), g_(h), mu) + TAKE
        parts = [('Write down an equation of motion for P and an equation of motion for Q.', [['B1', 'friction = %s × %sg = %s N' % (mu, g_(mp), n3(fr_))], ['M1', 'P: T - %s = %sa' % (n3(fr_), g_(mp) if mp != 1 else '')], ['A1', 'Q: %sg - T = %sa' % (g_(mq), g_(mq))]]),
                 ('Find the acceleration of the particles and the tension in the string while Q is falling.', [['M1', 'adds the equations: %sg - %s = %sa' % (g_(mq), n3(fr_), g_(mp + mq))], ['A1', 'a = %s m s^-2' % n3(a)], ['A1', 'T = %s N' % n3(T)]]),
                 ('When Q hits the floor it does not bounce.\nFind the total distance that P moves.', [['M1', 'speed when Q lands: v^2 = 2 × %s × %s = %s' % (n3(a), g_(h), n3(v * v))], ['M1', 'the string goes slack, so only friction acts on P: deceleration = %s × 9.8 = %s m s^-2' % (mu, n3(m_ * G))], ['A1', 'extra distance = %s/(2 × %s) = %s m' % (n3(v * v), n3(m_ * G), n3(d2))], ['A1', 'total = %s + %s = %s m' % (g_(h), n3(d2), n3(tot))]]),
                 ('State how you have used the fact that the string is inextensible.', [['B1', 'P and Q have the same acceleration (magnitude) while the string is taut']])]
        out.append(item('3.8.3 Connected particles', 'After the string goes slack', 1920, q, parts=parts, source='9MA0 Paper 3 style (Spec 8.4 and 8.6)', diagram=F.svg(), tpl='twm_table_stop',
                        expl='There are two stages. The first ends when Q lands. After that the string is slack, so P has a new acceleration caused only by friction and you start suvat again.'))
    return out


def f_up_down():
    out = []
    for tan_, mu, U in [('3/4', '1/2', 14), ('4/3', '1/2', 21), ('3/4', '1/4', 10), ('5/12', '1/5', 9), ('4/3', '1/4', 15)]:
        s, c, h = TRI[tan_]; sa, ca = s / h, c / h; m_ = float(R_(mu))
        a1 = G * (sa + m_ * ca); d = U * U / (2 * a1); a2 = G * (sa - m_ * ca); V = math.sqrt(2 * a2 * d); assert a2 > 0
        assert abs(V - U * math.sqrt(a2 / a1)) < 1e-9
        t1, t2 = U / a1, V / a2
        q = 'A particle P of mass m kg is projected with speed %d m s^-1 up a line of greatest slope of a rough plane from a point A.\nThe plane is inclined at an angle α to the horizontal, where tan α = %s\nThe coefficient of friction between P and the plane is %s' % (U, tan_, mu) + TAKE
        parts = [('Show that the deceleration of P as it moves up the plane is %s m s^-2, to 3 significant figures.' % n3(a1), [['B1', 'R = mg cos α = (%d/%d)mg' % (c, h)], ['M1', 'down the plane: mg sin α + %sR = ma' % ('(%s)' % mu)], ['A1*', 'a = 9.8(%d/%d + %s × %d/%d) = %s, with m cancelled' % (s, h, mu, c, h, n3(a1))]]),
                 ('Find the distance P moves up the plane before it comes to rest.', [['M1', '0 = %d^2 - 2 × %s × d' % (U, n3(a1))], ['A1', 'd = %s m' % n3(d)]]),
                 ('Show that P does not stay at rest at its highest point.', [['M1', 'compares mg sin α = %smg with the greatest friction %smg' % (g_(sa) if h != 13 else n3(sa), n3(m_ * ca))], ['A1', '%s > %s, so P slides back down' % (n3(sa), n3(m_ * ca))]]),
                 ('Find the speed of P when it returns to A.', [['M1', 'friction now acts up the plane: a = 9.8(%d/%d - %s × %d/%d)' % (s, h, mu, c, h)], ['A1', 'a = %s m s^-2' % n3(a2)], ['M1', 'v^2 = 2 × %s × %s' % (n3(a2), n3(d))], ['A1', 'v = %s m s^-1' % n3(V)]])]
        out.append(item('3.8.5 Friction', 'Up and back down a rough plane', 1850, q, parts=parts, source='9MA0 Paper 3 style (Spec 8.6 and 7.3)', tpl='twm_up_down',
                        expl='Friction changes direction when P turns round, so the size of the acceleration changes too. That is why P comes back slower than it left.'))
    return out


def f_ladder_climb():
    out = []
    for L, W_, P, tan_, mu in [(6, 200, 700, '12/5', '1/3'), (5, 150, 600, '12/5', '3/10'), (8, 240, 720, '4/3', '1/2'), (4, 120, 650, '12/5', '1/4'), (10, 300, 750, '4/3', '2/5')]:
        ta = R_(tan_); m_ = R_(mu); R = W_ + P; F = m_ * R
        x = (F * L * ta - R_(W_ * L, 2)) / P; frac = x / L
        assert 0 < frac < 1
        assert abs(float(F * L * ta - (R_(W_ * L, 2) + P * x))) < 1e-9
        s, c, h = TRI[tan_]
        q = 'A uniform ladder AB has length %d m and weight %d N. The end A is on rough horizontal ground and the end B rests against a smooth vertical wall. The ladder is in a vertical plane perpendicular to the wall and makes an angle θ with the ground, where tan θ = %s\nThe coefficient of friction between the ladder and the ground is %s\nA window cleaner of weight %d N climbs the ladder. The ladder is modelled as a rod and the window cleaner as a particle.' % (L, W_, tan_, mu, P)
        parts = [('Find the magnitude of the normal reaction of the ground on the ladder.', [['B1', 'R = %d + %d = %d N' % (W_, P, R)]]),
                 ('Find the greatest distance the window cleaner can climb up the ladder from A before the ladder slips.', [['M1', 'limiting friction: F = %s × %d = %s N' % (mu, R, n3(F))], ['B1', 'horizontally: the reaction of the wall S = F'],
                  ['M1', 'moments about A: S × %d sin θ = %d × %s cos θ + %d × x cos θ' % (L, W_, fr(R_(L, 2)), P)], ['A1', 'divides by cos θ: %s × %d × %s = %s + %dx' % (n3(F), L, tan_, fr(R_(W_ * L, 2)), P)], ['A1', 'x = %s m' % n3(x)]]),
                 ('State what would happen to your answer to part (b) if the wall were rough, giving a reason.', [['B1', 'it would increase, because friction at the wall would act upwards and help to stop the ladder from slipping']]),
                 ('State one way in which you have used the fact that the ladder is uniform.', [['B1', 'the weight of the ladder acts at its midpoint, %s m from A' % g_(L / 2)]])]
        out.append(item('3.9.0 Moments', 'Climbing a ladder', 1930, q, parts=parts, source='9MA0 Paper 3 style (Spec 9.1 and 8.6)', tpl='twm_ladder_climb',
                        expl='Take moments about A because both the friction and the reaction from the ground go through A. Dividing by cos θ turns everything into tan θ, which is given.'))
    return out


def f_beam_two():
    out = []
    # rod AB length L, supports C (c from A), D (e from B); on point of tilting about C with m1 at A; about D with m2 at B
    for L, c, e, M, xg in [(6, 1, 1, 20, R_(5, 2)), (8, 2, 2, 24, R_(7, 2)), (10, 2, 3, 30, R_(4)), (5, 1, 1, 12, R_(2)), (9, 1, 2, 14, R_(4))]:
        m1 = M * (xg - c) / c; m2 = M * (L - e - xg) / e
        assert m1 > 0 and m2 > 0
        x, Ms = symbols('x M'); sol = solve([m1 * c - Ms * (x - c), m2 * e - Ms * (L - e - x)], [x, Ms], dict=True)[0]; assert sol[x] == xg and sol[Ms] == M
        q = 'A non-uniform plank AB has length %d m and mass M kg. It rests horizontally on two supports at C and D, where AC = %d m and DB = %d m.\nThe centre of mass of the plank is x m from A.\nWhen a block of mass %s kg is placed at A, the plank is on the point of tilting about C.\nWhen the block is removed and a different block of mass %s kg is placed at B, the plank is on the point of tilting about D.\nThe plank is modelled as a rod and the blocks as particles.' % (L, c, e, g_(float(m1)), g_(float(m2)))
        parts = [('Explain why the reaction at D is zero when the plank is on the point of tilting about C.', [['B1', 'the plank is about to lift off the support at D, so there is no contact force there']]),
                 ('Show that M(x - %d) = %s' % (c, g_(float(m1 * c))), [['M1', 'moments about C: %sg × %d = Mg × (x - %d)' % (g_(float(m1)), c, c)], ['A1*', 'divides by g to reach M(x - %d) = %s' % (c, g_(float(m1 * c)))]]),
                 ('Find the value of x and the value of M.', [['M1', 'moments about D: Mg(%d - x) = %sg × %d' % (L - e, g_(float(m2)), e)], ['A1', 'M(%d - x) = %s' % (L - e, g_(float(m2 * e)))], ['dM1', 'adds or divides the equations to remove a letter: %dM = %s' % (L - e - c, g_(float(m1 * c + m2 * e)))], ['A1', 'M = %d' % M], ['A1', 'x = %s' % g_(float(xg))]])]
        out.append(item('3.9.0 Moments', 'Finding a centre of mass', 1840, q, parts=parts, source='9MA0 Paper 3 style (Spec 9.1)', tpl='twm_beam_two',
                        expl='Each tilting fact gives one moments equation about the support it tilts on, where the other reaction is zero. Adding the two equations removes x straight away.'))
    return out


def f_vec_dir():
    out = []
    t = symbols('t', positive=True)
    for vx, vy, dx, dy, T0, m in [((0, 6, 0), (3, 0, -9), 1, 1, 0, 2), ((2, 0, -6), (0, 4, 0), 1, 1, 0, .5), ((3, 0, -4), (0, 4, 0), 1, 1, 0, 4), ((2, 0, -5), (0, 3, 4), 1, 1, 0, 3), ((1, 0, 3), (0, 2, 6), 1, 1, 0, 6)]:
        f = lambda c: c[0] * t ** 2 + c[1] * t + c[2]
        X, Y = f(vx), f(vy)
        roots = [r for r in solve(X - Y, t) if r.is_rational and r > 0 and X.subs(t, r) > 0]; assert len(roots) == 1, roots
        T = roots[0]
        ax, ay = diff(X, t), diff(Y, t)
        gl = lambda s_: re.sub(r'(\d) t', r'\1t', s_)
        tx = lambda c: gl(poly_txt([(c[0], 't^2'), (c[1], 't'), (c[2], '')]))
        lin = lambda c: gl(poly_txt([(2 * c[0], 't'), (c[1], '')]))
        AX, AY = ax.subs(t, T), ay.subs(t, T); F2 = AX ** 2 + AY ** 2; Fm = m * math.sqrt(float(F2))
        rx, ry = integrate(X, (t, 0, T)), integrate(Y, (t, 0, T)); d = math.hypot(float(rx), float(ry))
        ix = lambda c: gl(poly_txt([(R_(c[0], 3), 't^3'), (R_(c[1], 2), 't^2'), (c[2], 't')]))
        br = lambda s: '(%s)' % s
        sg = lambda v, l: fr(v) + l
        jn = lambda a, b: '%si %s %sj' % (g_(float(a)), '-' if b < 0 else '+', g_(abs(float(b))))
        q = 'In this question i and j are perpendicular horizontal unit vectors.\nA particle P of mass %s kg moves under the action of a single force F newtons. At time t seconds, t ≥ 0, the velocity of P is v m s^-1, where\nv = (%s)i + (%s)j\nAt time t = 0, P is at the fixed point O.' % (g_(m), tx(vx), tx(vy))
        parts = [('Find the value of t at the instant when P is moving parallel to the vector i + j', [['M1', 'sets the components of v equal: %s = %s' % (tx(vx), tx(vy))], ['A1', 't = %s (t > 0)' % fr(T)]]),
                 ('Find the magnitude of F at this instant.', [['M1', 'differentiates v: a = (%s)i + (%s)j' % (lin(vx) or '0', lin(vy) or '0')], ['A1', 'at t = %s, a = %s' % (fr(T), jn(AX, AY))], ['M1', 'F = ma, so |F| = %s√(%s + %s)' % (g_(m), fr(AX ** 2), fr(AY ** 2))], ['A1', '|F| = %s N' % n3(Fm)]]),
                 ('Find the distance of P from O at this instant.', [['M1', 'integrates v: r = (%s)i + (%s)j, with r = 0 when t = 0' % (ix(vx), ix(vy))], ['A1', 'at t = %s, r = %s' % (fr(T), jn(rx, ry))], ['A1', 'distance = %s m' % n3(d)]])]
        out.append(item('3.7.3 Calculus in kinematics', 'Vectors with calculus', 1770, q, parts=parts, source='9MA0 Paper 3 style (Spec 7.4 and 8.2)', tpl='twm_vec_dir',
                        expl='Moving parallel to i + j is about the velocity, so the i and j parts of v are equal. Differentiate v for the force and integrate v for the position.'))
    return out


def f_train():
    out = []
    for V, tot, d, k in [(30, 240, 6300, 2), (25, 180, 3750, 3), (40, 300, 9600, 2), (24, 150, 2880, 1.5), (20, 200, 3400, 2)]:
        # accelerate T s, constant, decelerate kT s
        T = 2 * (tot - R_(d, V)) / (1 + nsimplify(k)); assert T > 0
        const = tot - T * (1 + nsimplify(k)); assert const > 0
        assert V * T / 2 + V * const + V * T * nsimplify(k) / 2 == d
        half = d / 2 
        # time to reach half way
        th = T + (R_(d, 2) - V * T / 2) / V; assert T < th < T + const
        F = svgfig.Frame(0, tot * 1.1, 0, V * 1.25, H=200); F.axes('t', 'v', True)
        F.line(0, 0, float(T), V); F.line(float(T), V, float(T + const), V); F.line(float(T + const), V, tot, 0); F.tick(tot, str(tot)); F.vline(float(T), 0, V, True); F.tick(float(T), 'T'); F.ytick(V, str(V)) if False else F.label(0, V, str(V), False, dx=-13, dy=5)
        F.out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-dasharray="5,4"/>' % (F.sx(0), F.sy(V), F.sx(float(T)), F.sy(V)))
        kt = '%sT' % g_(k); 
        q = 'A train travels along a straight horizontal track between two stations. It starts from rest and accelerates uniformly for T seconds until it reaches a speed of %d m s^-1. It then moves at this constant speed before decelerating uniformly to rest in %s seconds.\nFigure 1 shows a speed-time graph for the journey, which takes %d seconds. The stations are %s metres apart.' % (V, kt, tot, format(d, ',').replace(',', ' '))
        parts = [('Find the value of T.', [['M1', 'time at constant speed = %d - T - %s = %d - %sT' % (tot, kt, tot, g_(1 + k))], ['M1', 'area under the graph = (1/2) × %d × (%d + %d - %sT) = %d' % (V, tot, tot, g_(1 + k), d)], ['A1', '%d - %sT = %s' % (2 * tot, g_(1 + k), fr(R_(2 * d, V)))], ['A1', 'T = %s' % g_(float(T)) if (T * 100).is_integer else 'T = %s' % n3(T)]]),
                 ('Find the deceleration of the train.', [['M1', '%d/%s' % (V, g_(float(T * nsimplify(k))))], ['A1', '%s m s^-2' % n3(V / (T * nsimplify(k)))]]),
                 ('Find the time at which the train is halfway between the stations.', [['M1', 'distance while accelerating = (1/2) × %s × %d = %s m, so %s m is left to halfway' % (g_(float(T)), V, g_(float(V * T / 2)), g_(float(R_(d, 2) - V * T / 2)))], ['M1', '%s + %s/%d' % (g_(float(T)), g_(float(R_(d, 2) - V * T / 2)), V)], ['A1', '%s seconds' % (g_(float(th)))]]),
                 ('State how the model could be refined to make it more realistic.', [['B1', 'for example, let the acceleration change smoothly instead of jumping from one value to another']])]
        assert (T * 4).is_integer, T
        out.append(item('3.7.1 Kinematic graphs', 'Speed-time graph with an unknown time', 1720, q, parts=parts, source='9MA0 Paper 3 style (Spec 7.2)', diagram=F.svg(), tpl='twm_train',
                        expl='The area under a speed-time graph is the distance. Use the trapezium formula with the whole time and the constant-speed time as the parallel sides.'))
    return out


def f_two_balls():
    out = []
    for H, u, w in [(40, 20, 0), (60, 25, 0), (30, 15, 1), (50, 25, 1), (44.1, 21, 1)]:
        # A dropped from height H at t=0; B thrown up from ground at u at t=w
        # H - 4.9 t^2 = u(t-w) - 4.9(t-w)^2
        t_ = (H + u * w + 4.9 * w * w) / (u + 9.8 * w)
        yA = H - 4.9 * t_ ** 2; yB = u * (t_ - w) - 4.9 * (t_ - w) ** 2; assert abs(yA - yB) < 1e-9 and yA > 0 and t_ > w
        vB = u - 9.8 * (t_ - w)
        q = 'A ball A is dropped from rest from a point %s metres above horizontal ground.\n%s a second ball B is projected vertically upwards with speed %d m s^-1 from a point on the ground directly below A.\nThe balls are modelled as particles moving freely under gravity. They collide T seconds after A is dropped.' % (g_(H), 'At the same instant' if w == 0 else 'One second later', u) + TAKE
        sB = '%dT - 4.9T^2' % u if w == 0 else '%d(T - 1) - 4.9(T - 1)^2' % u
        parts = [('Show that T = %s%s' % (n3(t_) if abs(t_ * 100 - round(t_ * 100)) > 1e-9 else g_(t_), ' to 3 significant figures' if abs(t_ * 100 - round(t_ * 100)) > 1e-9 else ''), [['B1', 'height of A = %s - 4.9T^2' % g_(H)], ['M1', 'height of B = %s' % sB], ['M1', 'sets the heights equal, and the T^2 terms cancel: %s' % ('%s = %dT' % (g_(H), u) if w == 0 else '%s = %sT - %s' % (g_(H), g_(u + 9.8), g_(u + 4.9)))], ['A1*', 'T = %s' % (n3(t_) if abs(t_ * 1000 - round(t_ * 1000)) > 1e-9 else g_(round(t_, 4)))]]),
                 ('Find the height above the ground at which the balls collide.', [['M1', '%s - 4.9T^2' % g_(H)], ['A1', '%s m (or %s m)' % (n3(yA), num(yA, 2))]]),
                 ('Determine whether B is moving up or down when the balls collide.', [['M1', 'velocity of B = %d - 9.8%s' % (u, 'T' if w == 0 else '(T - 1)')], ['A1', '%s m s^-1, so B is moving %s' % (n3(vB), 'up' if vB > 0 else 'down')]]),
                 ('State how the value of T would be affected, if at all, by using balls with twice the mass in this model. Give a reason.', [['B1', 'no effect, because the acceleration is g whatever the mass']])]
        out.append(item('3.7.2 Constant acceleration', 'Two particles moving vertically', 1750, q, parts=parts, source='9MA0 Paper 3 style (Spec 7.3)', tpl='twm_two_balls',
                        expl='Write both heights above the ground at the same time T. Both have the same -4.9T^2, so it cancels and the equation is linear.'))
    return out


FAMILIES = [f_proj_point, f_table_stop, f_up_down, f_ladder_climb, f_beam_two, f_vec_dir, f_train, f_two_balls]
NC = 'zzz'
for _f in FAMILIES:
    try: _i = _f()[0]; RATE[_i['tpl'] + ':exam'] = _i['_r']
    except AssertionError as _e: print(_f.__name__, repr(_e)); raise


def register(B): register_all(B, FAMILIES)
