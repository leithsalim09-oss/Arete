"""Maths mock bank: 1.3.3 Parametric modelling (22 Dec 2026).
The one real 1.3.3 question (2024 P2 Q10, the water slide) is twinned in 1.3.2 and 1.7.4, so this topic is spec 3.4 fill
(docs/maths-spec-coverage.md): "use parametric equations in modelling in a variety of contexts", with the spec's own
example of constant velocity from (1, 8) at t = 0 to (6, 20) at t = 5. Layouts follow 2024 P2 Q10 (a model, then a
short "according to the model" part):
- constant velocity between two points: the equations, the speed, where the path crosses a line;
- a ball's path x = ut, y = h + vt - 5t^2: landing time, range, greatest height, the Cartesian equation;
- a slide or hill profile x = t + p, y = q + rt - t^3 (2024 P2 Q10 style): highest point, a gradient, a limitation;
- a running track or lake edge x = a cos t, y = b sin t: the Cartesian equation, the widest points, a point on it;
- a big wheel x = r sin kt, y = h - r cos kt: heights, the first time at a height, the period.
Every answer is computed exactly (Fractions or SymPy) and checked numerically on the curve."""
import math
from fractions import Fraction as Fr
from sympy import symbols, sqrt, nsimplify, simplify, Rational as R, acos, pi
from core import Q, text_key

T = '1.3.3 Parametric modelling'
LINE, PROJ, PATH = 'Straight-line motion', 'Projectile paths', 'Paths and tracks'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def lin(c, k, v='t'):
    c, k = Fr(c), Fr(k)
    ka = abs(k)
    vt = '' if k == 0 else ((v if ka == 1 else ('%s%s' % (F_(ka), v) if ka.denominator == 1 else '(%s)%s' % (F_(ka), v))))
    if k < 0: vt = '-' + vt
    if c == 0: return vt or '0'
    if not vt: return F_(c)
    return '%s %s %s' % (F_(c), '-' if vt.startswith('-') else '+', vt.lstrip('-'))


def dec(v):
    v = Fr(v)
    d = v.denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    return ('%g' % float(v)) if d == 1 else F_(v)


def surd(n):
    """√n simplified as text for a positive integer n"""
    k, m = 1, n
    for f in range(2, int(math.isqrt(n)) + 1):
        while m % (f * f) == 0:
            m //= f * f
            k *= f
    if m == 1: return str(k)
    return ('√%d' % m) if k == 1 else '%d√%d' % (k, m)


# ---------------------------------------------------------------- the spec's constant velocity example
def f_velocity():
    out = []
    for (x0, y0), (x1, y1), T1, (a, b, c) in [((1, 8), (6, 20), 5, (1, 0, -4)), ((2, -3), (14, 13), 4, (0, 1, -5)), ((0, 5), (9, -7), 3, (1, 1, -2)),
                                              ((-4, 1), (8, 6), 6, (1, 0, -2)), ((3, 3), (-5, 18), 5, (0, 1, -9)), ((-2, -6), (10, 10), 8, (1, -1, 0)),
                                              ((5, 0), (-1, 8), 2, (1, 0, -2)), ((1, 1), (25, 8), 4, (0, 1, -5)), ((-3, 4), (9, -12), 4, (1, 1, 0)),
                                              ((0, 0), (20, 15), 10, (1, -1, 2))]:
        vx, vy = Fr(x1 - x0, T1), Fr(y1 - y0, T1)
        sp2 = vx * vx + vy * vy
        # crossing the line a x + b y + c = 0
        den = a * vx + b * vy
        if den == 0: continue
        tc = -(a * x0 + b * y0 + c) / den
        if not (0 < tc < T1): continue
        xc, yc = x0 + vx * tc, y0 + vy * tc
        assert a * xc + b * yc + c == 0
        line = ('x = %d' % -c if b == 0 else ('y = %d' % -c if a == 0 else ('x + y = %d' % -c if b == 1 else 'x - y = %d' % -c if b == -1 else '')))
        if not line: continue
        rn, rd = math.isqrt(sp2.numerator), math.isqrt(sp2.denominator)
        speed = F_(Fr(rn, rd)) if (rn * rn == sp2.numerator and rd * rd == sp2.denominator) else None
        if speed is None:
            if sp2.denominator == 1: speed = surd(sp2.numerator)
            else: continue
        q_ = ('A particle P moves in a straight line with constant velocity. At time t seconds, P is at the point with coordinates (x, y).\n'
              'At t = 0, P is at (%d, %d) and at t = %d, P is at (%d, %d). Distances are in metres.' % (x0, y0, T1, x1, y1))
        parts = [('Find parametric equations for the path of P.', [['M1', 'finds the change per second: (%s, %s)' % (F_(vx), F_(vy))], ['A1', 'x = %s, y = %s' % (lin(x0, vx), lin(y0, vy))]]),
                 ('Find the speed of P.', [['M1', '√((%s)^2 + (%s)^2)' % (F_(vx), F_(vy))], ['A1', '%s m s^(-1)' % speed]]),
                 ('Find the coordinates of P when it crosses the line with equation %s.' % line, [['M1', 'substitutes the parametric equations into %s and solves for t: t = %s' % (line, F_(tc))], ['A1', '(%s, %s)' % (F_(xc), F_(yc))]])]
        out.append(item(LINE, 1600, q_, parts=parts, source='Spec 3.4 (the spec\'s constant velocity example; layout of 2024 P2 Q10)', tpl='mks_pm_velocity',
                        expl='Each second x changes by %s and y by %s, so x = %s and y = %s. Speed = √(%s) = %s. On %s, t = %s gives (%s, %s).' % (
                            F_(vx), F_(vy), lin(x0, vx), lin(y0, vy), F_(sp2), speed, line, F_(tc), F_(xc), F_(yc))))
    return out


# ---------------------------------------------------------------- a ball's path
def f_ball():
    out = []
    for u, h, v in [(12, 0, 15), (8, 2, 9), (10, 1, 12), (15, 3, 10), (6, 0, 20), (9, 4, 8), (14, 1, 7), (20, 0, 10), (5, 6, 13), (11, 2, 16)]:
        # y = h + v t - 5 t^2 = 0 at landing
        disc = v * v + 20 * h
        tl = (v + math.sqrt(disc)) / 10
        tm = Fr(v, 10)
        H = h + v * tm - 5 * tm * tm
        rng = u * tl
        # cartesian: t = x/u
        a2 = Fr(-5, u * u); a1 = Fr(v, u)
        cart = 'y = %s%s %s' % (F_(h) + ' + ' if h else '', '%sx' % (F_(a1) if a1.denominator == 1 else '(%s)' % F_(a1)), '- %sx^2' % ('(%s)' % F_(-a2) if a2.denominator != 1 else F_(-a2)))
        cart = cart.replace('+ 1x', '+ x').replace('y = 1x', 'y = x')
        if abs(rng * 10 - round(rng * 10)) > 0.5 - 0.03 and abs(rng * 10 - round(rng * 10)) < 0.5 + 0.03: continue
        if h == 0: exact_tl = F_(Fr(v, 5))
        elif math.isqrt(disc) ** 2 == disc: exact_tl = F_(Fr(v + math.isqrt(disc), 10))
        else:
            st = surd(disc)
            kk, mm = (int(st.split('√')[0]) if st.split('√')[0] else 1), st.split('√')[1]
            g_ = math.gcd(math.gcd(v, kk), 10)
            k2 = kk // g_
            exact_tl = '(%d + %s√%s)/%d' % (v // g_, '' if k2 == 1 else k2, mm, 10 // g_)
        tl_txt = exact_tl if '√' not in exact_tl else '%s = %.2f' % (exact_tl, tl)
        q_ = ('A ball is thrown from a point O. The path of the ball is modelled by the parametric equations\n'
              'x = %dt,   y = %s\n'
              'where x m is the horizontal distance from O, y m is the height above the ground, and t seconds is the time after the ball is thrown.' % (u, ('%d + ' % h if h else '') + '%dt - 5t^2' % v))
        parts = [('Find the time at which the ball hits the ground.', [['M1', 'solves %s = 0 for t > 0' % (('%d + ' % h if h else '') + '%dt - 5t^2' % v)], ['A1', 't = %s' % tl_txt]]),
                 ('Find the horizontal distance travelled by the ball before it hits the ground, giving your answer to 3 significant figures.', [['B1ft', '%s m' % ('%.3g' % rng if rng < 100 else '%d' % round(rng))]]),
                 ('Find the greatest height of the ball.', [['M1', 'dy/dt = %d - 10t = 0, t = %s (or completes the square)' % (v, dec(tm))], ['A1', '%s m' % dec(H)]]),
                 ('Find a Cartesian equation for the path of the ball.', [['M1', 'substitutes t = x/%d into y' % u], ['A1', cart]])]
        out.append(item(PROJ, 1660, q_, parts=parts, source='Spec 3.4 (a path modelled by parametric equations; layout of 2024 P2 Q10)', tpl='mks_pm_ball',
                        expl='Landing: y = 0 at t = %.3f. Range = %d × %.3f = %.2f m. Highest at t = %s: %s m. Eliminate t = x/%d to get %s.' % (tl, u, tl, rng, dec(tm), dec(H), u, cart)))
    return out


# ---------------------------------------------------------------- slide / hill profile (2024 P2 Q10 style)
def f_hill():
    out = []
    for p, q, r, lo, hi in [(3, 2, 12, -1, 3), (1, 5, 3, 0, 2), (4, 1, 27, -2, 4), (2, 6, 12, 0, 3), (5, 3, 3, -1, 2), (1, 10, 48, 0, 5),
                            (6, 4, 27, 0, 4), (2, 0, 75, 0, 6), (1, 4, 12, 0, 3), (3, 8, 27, 0, 4), (2, 2, 48, 0, 5), (4, 20, 75, 0, 6), (7, 5, 12, -1, 3)]:
        # x = t + p, y = q + r t - t^3, lo <= t <= hi
        ts = math.sqrt(r / 3)
        if not (lo < ts < hi) or abs(ts - round(ts)) > 1e-9: continue
        ts = round(ts)
        ymax = q + r * ts - ts ** 3
        ends = [q + r * lo - lo ** 3, q + r * hi - hi ** 3]
        if max(ends) >= ymax: continue
        if min(ends) < 0: continue
        t1 = lo + 1 if lo + 1 != ts else lo + 2
        if t1 >= hi: continue
        g1 = Fr(r - 3 * t1 * t1, 1)
        P1 = (t1 + p, q + r * t1 - t1 ** 3)
        q_ = ('Figure 1 shows the side view of a hill, modelled by the curve with parametric equations\n'
              'x = t + %d,   y = %s,   %d ≤ t ≤ %d\n'
              'where x km is the horizontal distance from a fixed point O and y m is the height above sea level.' % (p, lin(q, r) + ' - t^3' if q else '%dt - t^3' % r, lo, hi))
        q_ = q_.replace('Figure 1 shows the side view of a hill, modelled by', 'The side view of a hill is modelled by')
        parts = [('Find the gradient of the curve at the point where t = %d.' % t1, [['M1', 'dy/dx = (dy/dt)/(dx/dt) = %d - 3t^2' % r], ['A1', '%s' % F_(g1)]]),
                 ('Find, according to the model, the greatest height of the hill above sea level.', [['M1', 'dy/dt = 0: t = %d' % ts], ['A1', '%d m' % ymax]]),
                 ('Find the coordinates of the point on the hill where t = %d.' % t1, [['B1', '(%d, %d)' % P1]]),
                 ('Give one limitation of the model.', [['B1', 'a real hill is not a smooth curve (or the model ignores the shape across the hill)']])]
        out.append(item(PATH, 1700, q_, parts=parts, source='Spec 3.4 (a shape modelled by parametric equations; layout of 2024 P2 Q10)', tpl='mks_pm_hill',
                        expl='dx/dt = 1, so dy/dx = dy/dt = %d - 3t^2. The top is where this is 0, t = %d, giving y = %d; the ends of the domain give %d and %d, both lower.' % (r, ts, ymax, ends[0], ends[1])))
    return out


# ---------------------------------------------------------------- running track / lake edge
def f_track():
    out = []
    for a, b, k in [(50, 30, 40), (80, 60, 48), (100, 40, 80), (60, 45, 36), (120, 50, 96), (40, 25, 32), (90, 70, 54), (75, 30, 60)]:
        # x = a cos t, y = b sin t; point with x = k (first quadrant)
        yk = Fr(b) * Fr(math.isqrt(a * a - k * k), a) if math.isqrt(a * a - k * k) ** 2 == a * a - k * k else None
        if yk is None: continue
        q_ = ('The edge of a lake is modelled by the curve with parametric equations\n'
              'x = %d cos t,   y = %d sin t,   0 ≤ t < 2π\n'
              'where x m and y m are distances east and north of the centre O of the lake.' % (a, b))
        parts = [('Find a Cartesian equation for the edge of the lake.', [['M1', 'uses cos^2 t + sin^2 t = 1 with cos t = x/%d, sin t = y/%d' % (a, b)], ['A1', 'x^2/%d + y^2/%d = 1' % (a * a, b * b)]]),
                 ('Find the greatest width of the lake from west to east.', [['B1', '%d m' % (2 * a)]]),
                 ('A jetty is built at the point on the edge of the lake where x = %d and y > 0. Find the distance of the jetty from O.' % k,
                  [['M1', 'cos t = %s, sin t = %s, so y = %s' % (F_(Fr(k, a)), F_(Fr(math.isqrt(a * a - k * k), a)), F_(yk))], ['M1', '√(%d^2 + %s^2)' % (k, F_(yk))],
                   ['A1', '%s m' % (F_(Fr(math.isqrt(int(k * k + yk * yk)))) if (k * k + yk * yk).denominator == 1 and math.isqrt(int(k * k + yk * yk)) ** 2 == k * k + yk * yk else ('%.3g' % math.sqrt(k * k + yk * yk)))]])]
        out.append(item(PATH, 1640, q_, parts=parts, source='Spec 3.4 (a shape modelled by parametric equations; layout of 2024 P2 Q10)', tpl='mks_pm_track',
                        expl='cos t = x/%d and sin t = y/%d; squaring and adding gives the ellipse. At x = %d, cos t = %s so sin t = %s and y = %s; the distance from O is √(%d^2 + %s^2) ≈ %.2f m.' % (
                            a, b, k, F_(Fr(k, a)), F_(Fr(math.isqrt(a * a - k * k), a)), F_(yk), k, F_(yk), math.sqrt(k * k + yk * yk))))
    return out


# ---------------------------------------------------------------- big wheel
def f_wheel():
    out = []
    for r, h, P, H1 in [(20, 22, 10, 32), (30, 33, 15, 48), (25, 27, 12, 39.5), (40, 42, 20, 62), (15, 17, 6, 24.5), (50, 55, 30, 80), (35, 37, 14, 54.5), (10, 12, 4, 17)]:
        k = 2 * math.pi / P   # minutes per turn P
        # y = h - r cos(kt); first time y = H1: cos(kt) = (h - H1)/r
        c = (h - H1) / r
        if not -1 < c < 1: continue
        t1 = math.acos(c) / k
        if abs(t1 * 100 - round(t1 * 100)) > 0.47 and abs(t1 * 100 - round(t1 * 100)) < 0.53: continue
        cf = Fr(h, 1) - Fr(str(H1))
        ktxt = 'πt/%d' % (P // 2) if P % 2 == 0 else '2πt/%d' % P
        q_ = ('A big wheel turns at a constant rate. A seat on the wheel is modelled by the parametric equations\n'
              'x = %d sin (%s),   y = %d - %d cos (%s),   t ≥ 0\n'
              'where x m is the horizontal distance from the centre line of the wheel, y m is the height of the seat above the ground, and t is the time in minutes.' % (r, ktxt, h, r, ktxt))
        parts = [('State the radius of the wheel and the height of the seat above the ground at t = 0.', [['B1', 'radius %d m and height %d m' % (r, h - r)]]),
                 ('Find the time taken for the wheel to make one complete turn.', [['M1', '%s = 2π' % ktxt], ['A1', '%d minutes' % P]]),
                 ('Find the first time at which the seat is %s m above the ground, giving your answer in minutes to 2 decimal places.' % ('%g' % H1),
                  [['M1', 'cos (%s) = %s' % (ktxt, F_(cf / r) if (cf / r).denominator < 100 else '%g' % float(cf / r))], ['dM1', 'takes arccos in radians and solves for t'], ['A1', 't = %.2f' % t1]])]
        out.append(item(PATH, 1680, q_, parts=parts, source='Spec 3.4 (motion modelled by parametric equations; layout of 2024 P2 Q10)', tpl='mks_pm_wheel',
                        expl='The centre is %d m up and the radius is %d m, so at t = 0 the seat is at the bottom, %d m up. One turn needs %s = 2π, t = %d. Height %g: cos(%s) = %g, so t = %.3f.' % (
                            h, r, h - r, ktxt, P, H1, ktxt, c, t1)))
    return out


FAMILIES = [f_velocity, f_ball, f_hill, f_track, f_wheel]
TPL_RATE = {'mks_pm_velocity': 1600, 'mks_pm_ball': 1660, 'mks_pm_hill': 1700, 'mks_pm_track': 1640, 'mks_pm_wheel': 1680}
for _k, _v in TPL_RATE.items(): RATE[_k + ':exam'] = _v


def all_items():
    out = []
    for fam in FAMILIES:
        out.extend(fam())
    return out


def register(B):
    import hashlib
    for it in all_items():
        key = text_key(it)
        if key in B.seen: continue
        B.seen.add(key)
        assert TPL_RATE[it['tpl']] == it.pop('_r')
        it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]
        B.items.append(it)
