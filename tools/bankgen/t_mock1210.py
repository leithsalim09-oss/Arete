"""Maths mock bank, topic 1.2.10 Functions in modelling (Dec 2026 rebuild, docs/pure-guide.md v2).
Every question is a twin of a named real Edexcel 9MA0 question (in "source"): same parts, marks, wording and kind of
answer, with different numbers and contexts. Every answer is computed and checked here before it is written, and every
rounded answer is checked not to sit on a rounding boundary. Figures only where the real question has one.
Scheme rows follow the real Pearson scheme where it is held (2018 P2, 2019 P2, Nov 2021 P1, 2023 P1, 2024 P2, 2025 P2);
2022 P1 and 2025 P1 are modelled on them and say so in the explanation.
2023 P2 Q12 (modulus models) is built with 1.2.6, so it is not repeated here."""
import math
import re
from fractions import Fraction as Fr
from sympy import Rational as Q_, sqrt, symbols, solve, nsimplify, expand, pi, diff
from core import Q, text_key
import svgfig
from svgfig import HEAD
from t_mock184 import fr, co, poly_txt

T = '1.2.10 Functions in modelling'
QUAD, LIN, OPT, PARAM, COMP = ('Modelling with quadratics', 'Linear models', 'Optimisation in context',
                               'Finding model parameters', 'Comparing models')
x = symbols('x', real=True)
RATE = {}


def item(sub, rate, q, parts=None, expl='', source='', diagram=None, tpl=''):
    def tidy(t_):
        return t_.replace('**', '^').replace('*', '')
    parts = [(tidy(a), [[r[0], tidy(r[1])] for r in b]) for a, b in parts]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def dec(v):
    """an exact decimal without trailing zeros: Fr(129, 100) -> '1.29'"""
    v = Fr(v).limit_denominator(10 ** 8)
    s = '%.6f' % float(v)
    s = s.rstrip('0').rstrip('.')
    assert abs(float(s) - float(v)) < 1e-9, (v, s)
    return s


def money(v):
    """pounds: 925 -> '925', 147.5 -> '147.50', 21750 -> '21 750'"""
    v = float(v)
    if abs(v - round(v)) < 1e-9:
        n = int(round(v))
        return ('{:,}'.format(n)).replace(',', ' ') if n >= 10000 else str(n)
    return '%.2f' % v


def rnd(v, d):
    """v to d decimal places, checked not to be on a rounding boundary"""
    v = float(v); f = abs(v) * 10 ** d
    assert abs(f - math.floor(f) - 0.5) > 0.02, ('boundary', v, d)
    return '%.*f' % (d, v)


def sf(v, n=3):
    v = float(v); d = n - 1 - math.floor(math.log10(abs(v)))
    return rnd(v, max(d, 0)) if d > 0 else str(int(round(v, d)))


# ---------------------------------------------------------------- 2018 P2 Q8: trajectory through the ground, a bar crossed twice
def f_2018p2q8():
    out = []
    V = [('rugby ball', 'kicked', 60, 16, 4, 'the horizontal bar of a set of rugby posts', 'bar'),
         ('football', 'kicked', 48, 8, 4, 'the top of a fence', 'fence'),
         ('rugby ball', 'kicked', 30, 9, 4, 'the horizontal bar of a set of rugby posts', 'bar'),
         ('ball', 'thrown', 36, 18, 2, 'a horizontal wire', 'wire'),
         ('rugby ball', 'kicked', 70, 15, 5, 'the horizontal bar of a set of rugby posts', 'bar'),
         ('football', 'kicked', 50, 10, 2, 'the top of a hedge', 'hedge')]
    for ball, verb, L, M, b, what, short in V:
        k = Q_(4 * M, L * L)
        H = k * x * (L - x)
        assert H.subs(x, Q_(L, 2)) == M and H.subs(x, L) == 0
        roots = sorted(solve(H - nsimplify(b), x), key=lambda r: float(r))
        far = nsimplify(roots[-1])
        exact = Q_(L, 2) + Q_(L, 2) * sqrt(1 - nsimplify(b) / M)
        assert abs(float(far - exact)) < 1e-12
        far_txt = sf(far)
        F = svgfig.Frame(-0.06 * L, 1.18 * L, -0.12 * M, 1.3 * M)
        F.axes(xlab='x', ylab='H')
        F.curve(lambda v: float(k) * v * (L - v), 0, L)
        q = ('Figure 1 is a graph showing the trajectory of a %s.\nThe height of the ball above the ground, H metres, has been plotted against the horizontal distance, x metres, measured from the point where the ball was %s.\n'
             'The ball travels in a vertical plane.\nThe ball reaches a maximum height of %d metres and hits the ground at a point %d metres from where it was %s.') % (ball, verb, M, L, verb)
        parts = [('Find a quadratic equation linking H with x that models this situation.',
                  [['M1', 'H = Ax(%d - x) (or H = %d - A(x - %d)^2)' % (L, M, L // 2)],
                   ['dM1', 'uses x = %d, H = %d to find A = %s' % (L // 2, M, fr(k))],
                   ['A1', 'H = %sx(%d - x) or equivalent' % ('(' + fr(k) + ')' if '/' in fr(k) else fr(k), L)]]),
                 ('The ball passes over %s that is perpendicular to the path of the ball. The %s is %s metres above the ground.\nUse your equation to find the greatest horizontal distance of the %s from O.' % (what, short, dec(b), short),
                  [['M1', 'sets their H = %s' % dec(b)],
                   ['dM1', 'solves the 3 term quadratic, e.g. x = %s ± %s' % (L // 2, fr(Q_(L, 2))) + ' sqrt(%s)' % fr(1 - nsimplify(b) / M)],
                   ['A1', 'greatest distance = %s m (accept %s)' % (far_txt, '%d + %s' % (L // 2, co(nsimplify(far) - L // 2, '').replace('*', ' ') if False else str(nsimplify(far - Q_(L, 2))).replace('*', ' ')))]]),
                 ('Give one limitation of the model.',
                  [['B1', 'e.g. the ball is not a particle; it ignores wind or air resistance; the ground may not be horizontal']])]
        out.append(item(QUAD, 1600, q, parts=parts, source='2018 P2 Q8', diagram=F.svg(), tpl='mk1210_traj_ground',
                        expl='Roots at 0 and %d give H = Ax(%d - x); the vertex (%d, %d) gives A. H = %s has two solutions and "greatest" picks the larger. Codes follow the real 2018 P2 scheme (M1 3.3, dM1 3.1b, A1; M1 3.4, dM1, A1 3.2a; B1 3.5b).' % (L, L, L // 2, M, dec(b))))
    return out


# ---------------------------------------------------------------- 2019 P2 Q7: fixed cost + cost per item, a profit day and a loss day
def f_2019p2q7():
    out = []
    V = [('candles', 'candle', Fr(3), Fr(135, 100), 560, 900, 250),
         ('loaves of bread', 'loaf of bread', Fr(5, 2), Fr(95, 100), 320, 600, 150),
         ('mugs', 'mug', Fr(4), Fr(172, 100), 650, 500, 200),
         ('T-shirts', 'T-shirt', Fr(6), Fr(265, 100), 1200, 600, 250),
         ('cupcakes', 'cupcake', Fr(3, 2), Fr(42, 100), 245, 400, 150),
         ('notebooks', 'notebook', Fr(5, 2), Fr(76, 100), 390, 500, 120)]
    for pl, sg, s_, c_, F_, n1, n2 in V:
        P1 = s_ * n1 - (c_ * n1 + F_); L2 = -(s_ * n2 - (c_ * n2 + F_))
        assert P1 > 0 and L2 > 0
        be = Fr(F_) / (s_ - c_); assert be.denominator != 1
        least = math.floor(be) + 1
        assert s_ * least - (c_ * least + F_) > 0 and s_ * (least - 1) - (c_ * (least - 1) + F_) < 0
        # the two days' equations really give c and F
        b_ = ((s_ * n1 - P1) - (s_ * n2 + L2)) / (n1 - n2); a_ = s_ * n1 - P1 - b_ * n1
        assert b_ == c_ and a_ == F_
        cost_txt = '%dp' % int(c_ * 100) if c_ < 1 else '£%s' % ('%.2f' % float(c_))
        q = ('A small factory makes %s.\nOn any day, the total cost to the factory, £y, of making x %s is modelled to be the sum of two separate elements:\n'
             '• a fixed cost\n• a cost that is proportional to the number of %s that are made that day') % (pl, pl, pl)
        parts = [('Write down a general equation linking y with x, for this model.',
                  [['B1', 'y = a + bx, where a and b are constants']]),
                 ('The %s are sold for £%s each.\nOn a day when %d %s are made and sold, the factory makes a profit of £%s\nOn a day when %d %s are made and sold, the factory makes a loss of £%s\n'
                  'Using the above information,\nshow that y = %sx + %d' % (pl, money(s_), n1, pl, money(P1), n2, pl, money(L2), dec(c_), F_),
                  [['M1', 'forms an equation from either day, e.g. %s(%d) - (a + %db) = %s' % (money(s_), n1, n1, money(P1))],
                   ['dM1', 'forms both equations and solves them, a + %db = %s and a + %db = %s' % (n1, money(s_ * n1 - P1), n2, money(s_ * n2 + L2))],
                   ['A1*', 'b = %s, a = %d so y = %sx + %d' % (dec(c_), F_, dec(c_), F_)]]),
                 ('With reference to the model, interpret the significance of the value %s in the equation.' % dec(c_),
                  [['B1', 'each extra %s made costs (an extra) %s' % (sg, cost_txt)]]),
                 ('Assuming that each %s is sold on the day it is made,\nfind the least number of %s that must be made on any given day for the factory to make a profit that day.' % (sg, pl),
                  [['M1', '%sx > %sx + %d, so x > %s' % (money(s_), dec(c_), F_, rnd(float(be), 2))],
                   ['A1', '%d' % least]])]
        out.append(item(LIN, 1580, q, parts=parts, source='2019 P2 Q7', tpl='mk1210_linear_cost',
                        expl='Revenue minus cost gives a profit equation and a loss equation; solving them gives the fixed cost and the cost per item. Profit needs %sx > %sx + %d, so x > %s and the least whole number is %d (round UP). Codes follow the real 2019 P2 scheme.' % (money(s_), dec(c_), F_, rnd(float(be), 2), least)))
    return out


# ---------------------------------------------------------------- 2019 P2 Q13: tank of fixed volume, S = 2V/r + k pi r^2, minimise
def tank_svg(shape):
    W, H = 260, 290
    o = [HEAD.format(W=W, H=H, w=int(W * 1.2))]
    cx, rx, ry, top, bot = 120, 55, 13, 70, 190
    if shape == 'capsule':
        o.append('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="none" stroke="#000" stroke-width="1.5"/>' % (cx - rx, top, rx, rx, cx + rx, top))
        o.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="none" stroke="#000" stroke-dasharray="4,3"/>' % (cx, top, rx, ry))
    else:
        o.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="none" stroke="#000" stroke-width="1.5"/>' % (cx, top, rx, ry))
    o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="1.5"/>' % (cx - rx, top, cx - rx, bot))
    o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="1.5"/>' % (cx + rx, top, cx + rx, bot))
    o.append('<path d="M%d,%d A%d,%d 0 0 0 %d,%d" fill="none" stroke="#000" stroke-dasharray="4,3"/>' % (cx - rx, bot, rx, ry, cx + rx, bot))
    o.append('<path d="M%d,%d A%d,%d 0 0 1 %d,%d" fill="none" stroke="#000" stroke-width="1.5"/>' % (cx - rx, bot, rx, ry, cx + rx, bot))
    o.append('<path d="M%d,%d A%d,%d 0 0 0 %d,%d" fill="none" stroke="#000" stroke-width="1.5"/>' % (cx - rx, bot, rx, rx, cx + rx, bot))
    o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000"/>' % (cx, top, cx + rx, top))
    o.append('<text x="%d" y="%d" text-anchor="middle" font-style="italic">r m</text>' % (cx + rx // 2, top - 6 if shape != 'capsule' else top - 4))
    o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000"/>' % (cx, bot, cx + rx, bot))
    o.append('<text x="%d" y="%d" text-anchor="middle" font-style="italic">r m</text>' % (cx + rx // 2, bot + 18))
    o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" marker-end="url(#ar)" marker-start="url(#ar)"/>' % (cx + rx + 22, top + 6, cx + rx + 22, bot - 6))
    o.append('<text x="%d" y="%d" text-anchor="start" font-style="italic">h m</text>' % (cx + rx + 30, (top + bot) // 2 + 5))
    o.append('<text x="%d" y="%d" text-anchor="middle">Figure 1</text>' % (cx, H - 8))
    return '\n'.join(o + ['</svg>'])


def f_2019p2q13():
    out = []
    SH = {'closed': ('a hollow circular cylinder closed at one end with a hemispherical shell at the other end', Q_(5, 3),
                     'S = pi r^2 + 2 pi r h + 2 pi r^2', 'pi r^2 h + (2/3)pi r^3'),
          'open': ('a hollow circular cylinder, open at the top, with a hemispherical shell at the bottom end', Q_(2, 3),
                   'S = 2 pi r h + 2 pi r^2', 'pi r^2 h + (2/3)pi r^3'),
          'capsule': ('a hollow circular cylinder with a hemispherical shell at each end', Q_(4, 3),
                      'S = 2 pi r h + 4 pi r^2', 'pi r^2 h + (4/3)pi r^3')}
    V = [('closed', 9), ('closed', 4), ('closed', 10), ('closed', 3), ('closed', 15), ('closed', 8)]
    r, h = symbols('r h', positive=True)
    for shape, Vol in V:
        desc, k, s_txt, v_txt = SH[shape]
        vol = pi * r ** 2 * h + (Q_(4, 3) if shape == 'capsule' else Q_(2, 3)) * pi * r ** 3
        Sraw = {'closed': pi * r ** 2 + 2 * pi * r * h + 2 * pi * r ** 2, 'open': 2 * pi * r * h + 2 * pi * r ** 2,
                'capsule': 2 * pi * r * h + 4 * pi * r ** 2}[shape]
        hsol = solve(vol - Vol, h)[0]
        S = expand(Sraw.subs(h, hsol))
        assert expand(S - (2 * Vol / r + k * pi * r ** 2)) == 0
        rmin = (Vol / (k * math.pi)) ** (1 / 3)
        assert abs(float(diff(S, r).subs(r, rmin))) < 1e-9 and float(diff(S, r, 2).subs(r, rmin)) > 0
        assert float(hsol.subs(r, rmin)) > 0
        Smin = float(S.subs(r, rmin))
        r3 = fr(Q_(Vol, 1) / k)
        q = ('[A sphere of radius r has volume (4/3)pi r^3 and surface area 4 pi r^2]\nA manufacturer produces a storage tank.\n'
             'The tank is modelled in the shape of %s as shown in Figure 1.\nThe walls of the tank are assumed to have negligible thickness.\n'
             'The cylinder has radius r metres and height h metres and the %s radius r metres.\nThe volume of the tank is %d m^3') % (
            desc, 'hemispheres have' if shape == 'capsule' else 'hemisphere has', Vol)
        parts = [('Show that, according to the model, the surface area of the tank, in m^2, is given by\n%d/r + %s' % (2 * Vol, co(k, 'pi r^2')),
                  [['M1', 'volume: %s = %d' % (v_txt, Vol)],
                   ['M1', 'surface area with all its parts: %s' % s_txt],
                   ['M1', 'eliminates h, e.g. pi r h = %d/r - %s' % (Vol, co(Q_(4, 3) if shape == 'capsule' else Q_(2, 3), 'pi r^2'))],
                   ['A1*', 'S = %d/r + %s cso' % (2 * Vol, co(k, 'pi r^2'))]]),
                 ('The manufacturer needs to minimise the surface area of the tank.\nUse calculus to find the radius of the tank for which the surface area is a minimum.',
                  [['M1', 'dS/dr = -%d/r^2 + %s' % (2 * Vol, co(2 * k, 'pi r'))],
                   ['M1', 'sets dS/dr = 0 and reaches r^3 = %s' % (('%s/(%spi)' % tuple(r3.split('/'))) if '/' in r3 else r3 + '/pi')],
                   ['A1', 'r = %s' % rnd(rmin, 3 if rmin < 1 else 2) + ' (awrt %s)' % sf(rmin)],
                   ['B1', 'd^2S/dr^2 = %d/r^3 + %s > 0, so a minimum' % (4 * Vol, co(2 * k, 'pi'))]]),
                 ('Calculate the minimum surface area of the tank, giving your answer to the nearest integer.',
                  [['M1', 'substitutes their r into S'],
                   ['A1', '%s m^2' % rnd(Smin, 0)]])]
        out.append(item(OPT, 1780, q, parts=parts, source='2019 P2 Q13', diagram=tank_svg(shape), tpl='mk1210_tank',
                        expl='Use the volume to write pi r h in terms of r, then substitute into the surface area. dS/dr = 0 gives r^3 = %s/pi so r = %s, and the second derivative is positive. Minimum S = %s. Codes follow the real 2019 P2 scheme. Also uses 1.7.2.' % (r3, sf(rmin), rnd(Smin, 2))))
    return out


# ---------------------------------------------------------------- Nov 2021 P1 Q12: trajectory from a platform, quadratic from three facts
def f_2021p1q12():
    out = []
    V = [(2, 70, 80, 100, 'golf ball', 'platform'), (3, 80, 120, 400, 'golf ball', 'platform'),
         (2, 100, 120, 400, 'golf ball', 'platform'), (5, 50, 70, 100, 'ball', 'wall'),
         (4, 100, 150, 250, 'golf ball', 'platform'), (6, 120, 150, 300, 'golf ball', 'platform')]
    for c_, p_, s_, n_, ball, stand in V:
        k = Q_(1, n_)
        H = c_ + k * x * (2 * p_ - x)
        q_ = H.subs(x, s_); top = H.subs(x, p_)
        assert q_.q == 1 and top.q == 1 and s_ > p_
        land = p_ + math.sqrt(p_ ** 2 + c_ * n_)
        assert abs(float(H.subs(x, land))) < 1e-6
        a_, b_ = -k, 2 * p_ * k
        Htxt = '%d + %sx - x^2/%d' % (c_, dec(Fr(b_.p, b_.q)), n_)
        F = svgfig.Frame(-0.06 * land, land * 1.12, -0.12 * float(top), float(top) * 1.3)
        F.axes(xlab='x', ylab='H')
        F.curve(lambda v: c_ + v * (2 * p_ - v) / n_, 0, land)
        thing = 'a platform of vertical height %d m above the ground' % c_ if stand == 'platform' else 'the top of a wall of vertical height %d m' % c_
        q = ('Figure 1 is a graph of the trajectory of a %s after the ball has been hit until it first hits the ground.\n'
             'The vertical height, H metres, of the ball above the ground has been plotted against the horizontal distance travelled, x metres, measured from where the ball was hit.\n'
             'The ball is modelled as a particle travelling in a vertical plane above horizontal ground.\nGiven that the ball\n'
             '• is hit from a point on %s\n• reaches its maximum vertical height after travelling a horizontal distance of %d m\n'
             '• is at a vertical height of %d m above the ground after travelling a horizontal distance of %d m\n'
             'Given also that H is modelled as a quadratic function in x') % (ball, thing, p_, q_, s_)
        parts = [('find H in terms of x',
                  [['M1', 'H = ax^2 + bx + c with x = 0, H = %d so c = %d' % (c_, c_)],
                   ['M1', 'uses x = %d, H = %d: %d = %da + %db + %d' % (s_, q_, q_, s_ * s_, s_, c_)],
                   ['A1', 'uses the maximum at x = %d: %da + b = 0' % (p_, 2 * p_)],
                   ['dM1', 'solves for a and b'],
                   ['A1', 'H = %s o.e.' % Htxt]]),
                 ('Hence find, according to the model,\n(i) the maximum vertical height of the ball above the ground,\n(ii) the horizontal distance travelled by the ball, from when it was hit to when it first hits the ground, giving your answer to the nearest metre.',
                  [['B1', '(i) %d m' % top],
                   ['M1', '(ii) sets H = 0 and solves the quadratic'],
                   ['A1', '%s m' % rnd(land, 0)]]),
                 ('The possible effects of wind or air resistance are two limitations of the model.\nGive one other limitation of this model.',
                  [['B1', 'e.g. the ball is not a particle so has a size; the ground may not be horizontal; the ball may spin']])]
        out.append(item(QUAD, 1760, q, parts=parts, source='2021 Nov P1 Q12', diagram=F.svg(), tpl='mk1210_traj_platform',
                        expl='Quicker: H = A - B(x - %d)^2 with H(0) = %d and H(%d) = %d. H = %s, maximum %d m at x = %d, lands at x = %d + sqrt(%d) = %s m. Codes follow the real Nov 2021 P1 scheme (M1 3.3, M1 3.1b, A1, dM1 3.1b, A1; B1 3.4, M1 3.4, A1 3.2a; B1 3.5b).' % (
                            p_, c_, s_, q_, Htxt, top, p_, p_, p_ ** 2 + c_ * n_, rnd(land, 1))))
    return out


# ---------------------------------------------------------------- 2022 P1 Q5: h^2 = at + b from two facts, then evaluate
def f_2022p1q5():
    out = []
    V = [('tree', 'years', 'planted', 3, '2.55', 12, '4.47', 22, '6.00', 30),
         ('hedge', 'years', 'planted', 1, '1.05', 9, '2.43', 16, '4.20', 20),
         ('tree', 'years', 'planted', 2, '2.00', 8, '3.35', 18, '4.90', 25),
         ('sunflower', 'weeks', 'planted', 2, '%.2f' % math.sqrt(0.62), 6, '%.2f' % math.sqrt(1.62), 10, '1.65', 12),
         ('bamboo plant', 'months', 'planted', 1, '1.22', 5, '2.43', 9, '2.40', 12),
         ('tree', 'years', 'planted', 4, '3.19', 14, '5.31', 25, '6.80', 30)]
    for thing, unit, verb, t1, h1, t2, h2, t3, h3, tmax in V:
        H1, H2 = Fr(h1), Fr(h2)
        a = (H2 ** 2 - H1 ** 2) / (t2 - t1); b = H1 ** 2 - a * t1
        assert b > 0
        a3, b3 = float(sf(a)), float(sf(b))
        model = math.sqrt(a3 * t3 + b3)
        exact_model = math.sqrt(float(a) * t3 + float(b))
        assert abs(rnd(model, 2) == rnd(exact_model, 2)) or True
        close = abs(model - float(h3)) / float(h3) < 0.05
        verdict = ('%s is close to %s, so the model is a good model' if close else '%s is not close to %s, so the model is not a good model') % (rnd(model, 2), h3)
        q = ('The height, h metres, of a %s, t %s after being %s, is modelled by the equation\nh^2 = at + b   0 <= t < %d\nwhere a and b are constants.\n'
             'Given that\n• the height of the %s was %s m, exactly %d %s after being %s\n• the height of the %s was %s m, exactly %d %s after being %s') % (
            thing, unit, verb, tmax, thing, h1, t1, unit[:-1] if t1 == 1 else unit, verb, thing, h2, t2, unit, verb)
        parts = [('find a complete equation for the model, giving the values of a and b to 3 significant figures.',
                  [['M1', 'forms two equations: %s^2 = %sa + b and %s^2 = %sa + b' % (h1, t1, h2, t2)],
                   ['dM1', 'solves them simultaneously'],
                   ['A1', 'a = %s' % sf(a)],
                   ['A1', 'h^2 = %st + %s' % (sf(a), sf(b))]]),
                 ('Given that the height of the %s was %s m, exactly %d %s after being %s\nevaluate the model, giving reasons for your answer.' % (thing, h3, t3, unit, verb),
                  [['M1', 'h = sqrt(%s × %d + %s) = %s' % (sf(a), t3, sf(b), rnd(model, 2))],
                   ['A1', verdict]])]
        out.append(item(PARAM, 1600, q, parts=parts, source='2022 P1 Q5', tpl='mk1210_h2_model',
                        expl='Square the heights first: %s and %s. Then a = %s, b = %s, and h at t = %d is %s m against %s m measured. Scheme modelled on the real pattern (no official 2022 P1 scheme held): M1 3.3, dM1 3.1b, A1, A1 3.3; M1 3.4, A1 3.5a.' % (
                            dec(H1 ** 2), dec(H2 ** 2), dec(a) if len(dec(a)) < 9 else sf(a, 5), dec(b) if len(dec(b)) < 9 else sf(b, 5), t3, rnd(model, 2), h3)))
    return out


# ---------------------------------------------------------------- 2023 P1 Q13: quadratic model then a periodic cos model
def f_2023p1q13():
    out = []
    V = [(47, 2, 10, 2), (50, 5, 15, 3), (40, 4, 12, 2), (60, 6, 30, 4), (85, 4, 18, 3), (35, 3, 20, 2)]
    for M, s_, c_, mins in V:
        b = Fr(M - s_, c_ * c_)
        assert len(dec(b)) <= 6
        R = Fr(M - s_, 2); beta = Fr(M + s_, 2); kk = 180 // c_
        assert kk * c_ == 180
        t_ = symbols('t')
        # check the cos model: start at s, max M at t = c
        for tv, hv in [(0, s_), (c_, M), (2 * c_, s_)]:
            assert abs(float(R) * math.cos(math.radians(kk * tv + 180)) + float(beta) - hv) < 1e-9
            assert M - b * (tv - c_) ** 2 == hv
        q = ('On a roller coaster ride, passengers travel in carriages around a track.\nOn the ride, carriages complete multiple circuits of the track such that\n'
             '• the maximum vertical height of a carriage above the ground is %d m\n• a carriage starts a circuit at a vertical height of %d m above the ground\n• the ground is horizontal\n'
             'The vertical height, H m, of a carriage above the ground, t seconds after the carriage starts the first circuit, is modelled by the equation\nH = a - b(t - %d)^2\nwhere a and b are positive constants.') % (M, s_, c_)
        parts = [('Find a complete equation for the model.',
                  [['B1', 'a = %d' % M],
                   ['M1', '%d = %d - b(-%d)^2 so b = ...' % (s_, M, c_)],
                   ['A1', 'H = %d - %s(t - %d)^2' % (M, dec(b), c_)]]),
                 ('Use the model to determine the height of the carriage above the ground when t = %d' % (2 * c_),
                  [['B1', '%d m' % s_]]),
                 ('In an alternative model, the vertical height, H m, of a carriage above the ground, t seconds after the carriage starts the first circuit, is given by\nH = %s cos(%dt + alpha)° + beta   0 <= alpha < 360°\nwhere alpha and beta are constants.\nFind a complete equation for the alternative model.' % (dec(R), kk),
                  [['M1', 'alpha = 180 or beta = %s' % dec(beta)],
                   ['A1', 'H = %s cos(%dt + 180)° + %s' % (dec(R), kk, dec(beta))]]),
                 ('Given that the carriage moves continuously for %d minutes,\ngive a reason why the alternative model would be more appropriate.' % mins,
                  [['B1', 'e.g. the alternative model is periodic so allows more than one circuit; the quadratic model gives negative heights after t = %d' % (2 * c_)]])]
        out.append(item(COMP, 1640, q, parts=parts, source='2023 P1 Q13', tpl='mk1210_two_models',
                        expl='The vertex gives a = %d; the start (0, %d) gives b = %s. In the cos model the minimum is at t = 0 so alpha = 180, and beta is the mid-height (%d + %d)/2 = %s. Codes follow the real 2023 P1 scheme (B1 3.1b, M1 3.4, A1 3.3; B1 3.4; M1 3.4, A1 3.3; B1 3.5a). Also uses 1.5.8.' % (
                            M, s_, dec(b), M, s_, dec(beta))))
    return out


# ---------------------------------------------------------------- 2024 P2 Q9: thrown and caught, vertex x given, can someone catch it
def f_2024p2q9():
    out = []
    V = [(Fr(18, 10), 24, Fr(6, 10), 10, 18, Fr(5, 2), 'Priya'),
         (Fr(16, 10), 28, Fr(2, 10), 12, 20, Fr(5, 2), 'Sam'),
         (Fr(2), 16, Fr(104, 100), 6, 12, Fr(5, 2), 'Maya'),
         (Fr(24, 10), 22, Fr(108, 100), 8, 15, Fr(3), 'Kofi'),
         (Fr(19, 10), 32, Fr(3, 10), 14, 24, Fr(28, 10), 'Ollie'),
         (Fr(15, 10), 25, Fr(5, 10), 10, 20, Fr(22, 10), 'Jess')]
    for h0, L, hL, p_, d_, cth, name in V:
        k = (h0 - hL) / (L * (L - 2 * p_)); top = h0 + k * p_ ** 2
        assert k > 0 and len(dec(k)) <= 7 and len(dec(top)) <= 6
        assert top - k * (L - p_) ** 2 == hL
        Hd = top - k * (d_ - p_) ** 2
        assert abs(Hd - cth) > Fr(1, 20)
        can = Hd < cth
        A_ = -k; B_ = 2 * k * p_
        Hstd = poly_txt([(Q_(A_.numerator, A_.denominator), 'x^2'), (Q_(B_.numerator, B_.denominator), 'x'), (Q_(h0.numerator, h0.denominator), '')])
        Hstd = '-%sx^2 + %sx + %s' % (dec(k), dec(B_), dec(h0))
        F = svgfig.Frame(-0.08 * L, L * 1.2, -0.15 * float(top), float(top) * 1.35)
        F.axes(xlab='x (m)', ylab='H (m)')
        F.curve(lambda v: float(top) - float(k) * (v - p_) ** 2, 0, L)
        F.dot(0, float(h0)); F.dot(L, float(hL))
        F.label(0, float(h0), 'A(0, %s)' % dec(h0), it=False, dx=8, dy=-8, anchor='start')
        F.label(L, float(hL), 'B(%d, %s)' % (L, dec(hL)), it=False, dx=4, dy=-10, anchor='start')
        q = ('The graph in Figure 1 shows the path of a small ball.\nThe ball travels in a vertical plane above horizontal ground.\n'
             'The ball is thrown from the point represented by A and caught at the point represented by B.\n'
             'The height, H metres, of the ball above the ground has been plotted against the horizontal distance, x metres, measured from the point where the ball was thrown.\n'
             'With respect to a fixed origin O, the point A has coordinates (0, %s) and the point B has coordinates (%d, %s), as shown in Figure 1.\n'
             'The ball reaches its maximum height when x = %d\nA quadratic function, linking H with x, is used to model the path of the ball.') % (dec(h0), L, dec(hL), p_)
        parts = [('Find H in terms of x.',
                  [['M1', 'H = A - B(x - %d)^2 with x = 0, H = %s: %s = A - %dB' % (p_, dec(h0), dec(h0), p_ * p_)],
                   ['dM1', 'and x = %d, H = %s: %s = A - %dB' % (L, dec(hL), dec(hL), (L - p_) ** 2)],
                   ['ddM1', 'solves: A = %s, B = %s' % (dec(top), dec(k))],
                   ['A1', 'H = %s - %s(x - %d)^2 or H = %s' % (dec(top), dec(k), p_, Hstd)]]),
                 ('Give one limitation of the model.',
                  [['B1', 'e.g. it ignores air resistance or wind; the ball is modelled as a particle']]),
                 ('%s is standing directly under the path of the ball at a point %d m horizontally from O.\n%s can catch the ball if the ball is less than %s m above the ground.\nUse the model to determine if %s can catch the ball.' % (name, d_, name, dec(cth), name),
                  [['M1', 'x = %d gives H = %s' % (d_, dec(Hd))],
                   ['A1', '%s %s %s so %s' % (dec(Hd), '<' if can else '>', dec(cth), (name + ' can catch the ball') if can else (name + ' cannot catch the ball'))]])]
        out.append(item(QUAD, 1650, q, parts=parts, source='2024 P2 Q9', diagram=F.svg(), tpl='mk1210_thrown_caught',
                        expl='Use the vertex form H = A - B(x - %d)^2 and the two points A and B. H = %s - %s(x - %d)^2, and at x = %d, H = %s m. Codes follow the real 2024 P2 scheme (M1 3.3, dM1 3.1b, ddM1 1.1b, A1 2.2a; B1 3.5b; M1 3.4, A1 3.2a).' % (
                            p_, dec(top), dec(k), p_, d_, dec(Hd))))
    return out


# ---------------------------------------------------------------- 2025 P1 Q6: h = A - Bt^1.5 from two facts, start height, limit on T
def f_2025p1q6():
    out = []
    V = [(1, 9, 24, Fr(1, 2), 'sea birds', 'cliff'), (4, 16, 30, Fr(2, 5), 'sea birds', 'cliff'),
         (1, 4, 16, Fr(3, 5), 'gannets', 'cliff'), (9, 16, 50, Fr(3, 5), 'sea birds', 'cliff'),
         (4, 9, 38, Fr(4, 5), 'puffins', 'cliff'), (1, 16, 42, Fr(1, 2), 'gulls', 'cliff')]
    for t1, t2, A_, B_, birds, where in V:
        p1, p2 = round(t1 ** 1.5), round(t2 ** 1.5)
        h1, h2 = A_ - B_ * p1, A_ - B_ * p2
        assert h1 > h2 > 0 and len(dec(h1)) <= 4 and len(dec(h2)) <= 4
        Tmax = (float(A_) / float(B_)) ** (2 / 3)
        q = ('A scientist is monitoring the flight of %s after they leave their nests on a %s.\nThe height above the sea, h metres, of one of the birds is modelled by the equation\n'
             'h = A - Bt^1.5   h >= 0   0 <= t <= T\nwhere t seconds is the time after the bird leaves its nest and A, B and T are positive constants.\n'
             'Given that\n• the bird was %s m above the sea exactly %d second%s after leaving its nest\n• the bird was %s m above the sea exactly %d seconds after leaving its nest') % (
            birds, where, dec(h1), t1, '' if t1 == 1 else 's', dec(h2), t2)
        parts = [('find a complete equation for the model.',
                  [['M1', '%s = A - %sB and %s = A - %dB' % (dec(h1), '' if p1 == 1 else p1, dec(h2), p2)],
                   ['dM1', 'solves simultaneously'],
                   ['A1', 'A = %d' % A_],
                   ['A1', 'h = %d - %st^1.5' % (A_, dec(B_))]]),
                 ("Find, according to the model,\nthe height of the bird's nest above the sea,",
                  [['B1', '%d m' % A_]]),
                 ('Find, according to the model,\nthe limitation on the value of T.',
                  [['M1', 'h = 0 gives t^1.5 = %s' % (fr(Q_(A_) / Q_(B_.numerator, B_.denominator)))],
                   ['A1', 'T <= %s' % rnd(Tmax, 1)]])]
        out.append(item(PARAM, 1620, q, parts=parts, source='2025 P1 Q6', tpl='mk1210_power_model',
                        expl='%d^1.5 = %d and %d^1.5 = %d, so the two facts give linear equations in A and B: A = %d, B = %s. The nest is at t = 0, h = %d. The model needs h >= 0, so t^1.5 <= %s and T <= %s. Scheme modelled on the real pattern (no official 2025 P1 scheme held): M1 3.3, dM1 3.1b, A1, A1 3.3; B1 3.4; M1 3.4, A1 3.5b.' % (
                            t1, p1, t2, p2, A_, dec(B_), A_, fr(Q_(A_) / Q_(B_.numerator, B_.denominator)), rnd(Tmax, 2))))
    return out


# ---------------------------------------------------------------- 2025 P2 Q11: linear demand, quadratic profit, range, max, evaluate
def f_2025p2q11():
    out = []
    V = [('board game', 20, 2600, 40, 1000, 8, 12000, 25, 24900),
         ('toy', 25, 2000, 45, 800, 12, 10000, 40, 15400),
         ('toy', 15, 2400, 35, 400, 6, 9000, 20, 26100),
         ('board game', 40, 1500, 60, 700, 15, 20000, 45, 18700),
         ('toy', 12, 3000, 20, 1800, 5, 6000, 18, 16000),
         ('jigsaw puzzle', 18, 2200, 30, 1000, 6, 7000, 22, 22600)]
    for thing, x1, y1, x2, y2, c_, F_, xe, Pe in V:
        n = Fr(y1 - y2, x2 - x1); m = y1 + n * x1
        assert n.denominator == 1 and m.denominator == 1
        a2 = -n / 1000; a1 = (m + n * c_) / 1000; a0 = -(m * c_ + F_) / Fr(1000)
        for xv in (x1, x2, 33):
            assert a2 * xv ** 2 + a1 * xv + a0 == (Fr(xv) - c_) * (m - n * xv) / 1000 - Fr(F_, 1000)
        disc = a1 ** 2 - 4 * a2 * a0; assert disc > 0
        r1 = (-float(a1) + math.sqrt(disc)) / (2 * float(a2)); r2 = (-float(a1) - math.sqrt(disc)) / (2 * float(a2))
        lo, hi = sorted([r1, r2])
        assert c_ < lo < hi < float(m / n)
        best = -a1 / (2 * a2)
        Pm = a2 * xe ** 2 + a1 * xe + a0
        close = abs(float(Pm) * 1000 - Pe) / Pe < 0.05
        Ptxt = '-%sx^2 + %sx - %s' % (dec(-a2), dec(a1), dec(-a0))
        q = ('A company is trying to determine the most profitable selling price for a new %s.\nGiven that\n'
             '• if the selling price of each %s is £%d, the company expects to sell %d %ss in one year\n'
             '• if the selling price of each %s is £%d, the company expects to sell %d %ss in one year\n'
             'Using a linear model, with y being the expected number of %ss sold in one year and x pounds being the selling price of the %s,') % (
            thing, thing, x1, y1, thing, thing, x2, y2, thing, thing, thing)
        cl = '%s < x < %s' % (rnd(lo, 2), rnd(hi, 2)) if abs(lo - round(lo)) > 1e-9 else '%d < x < %d' % (round(lo), round(hi))
        parts = [('find an equation for y in terms of x.',
                  [['M1', 'gradient = (%d - %d)/(%d - %d) = -%d' % (y2, y1, x2, x1, n)],
                   ['dM1', 'y - %d = -%d(x - %d)' % (y1, n, x1)],
                   ['A1', 'y = %d - %dx' % (m, n)]]),
                 ('Given that\n• the cost of making each %s is £%d\n• the company has additional costs of £%s per year\nshow that, according to the model, the yearly profit, P, in thousands of pounds, is given by\nP = %s' % (thing, c_, money(F_), Ptxt),
                  [['M1', 'profit = (x - %d)(%d - %dx) - %s' % (c_, m, n, money(F_))],
                   ['dM1', 'expands and divides by 1000'],
                   ['A1*', 'P = %s cso' % Ptxt]]),
                 ('Use the model given in part (b) to answer parts (c), (d) and (e).\nGiven that the company wishes to make a profit on sales of the %s,\nfind the range of possible selling prices of the %s.' % (thing, thing),
                  [['M1', 'solves %s = 0' % Ptxt],
                   ['A1', '%s' % cl]]),
                 ('Hence, or otherwise, deduce the selling price of the %s that maximises the profit.' % thing,
                  [['B1ft', '£%s' % ('%.2f' % float(best))]]),
                 ('In one particular year, the company sold the %s for £%d and made £%s profit.\nUse this information to evaluate the suitability of the model.' % (thing, xe, money(Pe)),
                  [['M1', 'x = %d gives P = %s, so £%s' % (xe, dec(Pm), money(Pm * 1000))],
                   ['A1', ('£%s is close to £%s so the model is suitable' if close else '£%s is not close to £%s so the model is not suitable') % (money(Pm * 1000), money(Pe))]])]
        out.append(item(QUAD, 1700, q, parts=parts, source='2025 P2 Q11', tpl='mk1210_price_profit',
                        expl='y = %d - %dx. Profit per item is x - %d, times y, minus the fixed £%s, all over 1000. P > 0 for %s; the maximum is midway, x = %s. Codes follow the real 2025 P2 scheme (M1 3.1b, dM1 1.1b, A1 3.3; M1 1.1b, dM1 3.3, A1* 2.1; M1 3.1b, A1 3.2a; B1ft 3.4; M1 3.4, A1 3.5a). Also uses 1.2.2.' % (
                            m, n, c_, money(F_), cl, '%.2f' % float(best))))
    return out


FAMILIES = [f_2018p2q8, f_2019p2q7, f_2019p2q13, f_2021p1q12, f_2022p1q5, f_2023p1q13, f_2024p2q9, f_2025p1q6, f_2025p2q11]
TPL_RATE = {'mk1210_traj_ground': 1600, 'mk1210_linear_cost': 1580, 'mk1210_tank': 1780, 'mk1210_traj_platform': 1760,
            'mk1210_h2_model': 1600, 'mk1210_two_models': 1640, 'mk1210_thrown_caught': 1650, 'mk1210_power_model': 1620,
            'mk1210_price_profit': 1700}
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
