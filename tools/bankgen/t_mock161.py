"""Maths mock bank: 1.6.1 Exponential model (18 Dec 2026). Twins of the real 9MA0 questions on this topic
(docs/pure-guide-evidence.md + 2026 P2 Q8). Same part structure, marks and wording as the real question; scheme codes
from the real schemes where held. Every answer is checked numerically and kept away from rounding boundaries.
The log-graph questions in this list (2019 P2 Q9, 2021 Nov P2 Q10, 2023 P1 Q11, 2024 P2 Q13) are twinned here, so
1.6.5 should not twin them again; 2026 P2 Q9 is left for 1.6.5."""
import math
import re
from core import Q, text_key
import svgfig

T = '1.6.1 Exponential model'
MOD, PAR = 'Exponential models', 'Finding model parameters'
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    def tidy(s_):
        s_ = s_.replace('  ', ' ')
        return s_
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def near(v, d, tol=0.03):
    """True when v is close to a rounding boundary at d decimal places"""
    f = abs(v) * 10 ** d
    return abs(f - math.floor(f) - 0.5) < tol


def sf(v, n=3):
    d = n - 1 - int(math.floor(math.log10(abs(v))))
    assert not near(v, d), (v, n)
    return ('%.' + str(max(d, 0)) + 'f') % v if d > 0 else str(int(round(v, d)))


def dp(v, n):
    assert not near(v, n), (v, n)
    return '%.*f' % (n, v)


def the_(what):
    return 'the ' + what.split(' ', 1)[1]


def money(v):
    return '£{:,}'.format(int(round(v))).replace(',', ' ')


def g(v):
    return '%g' % v


# ---------------------------------------------------------------- 2018 P1 Q12: V = Ap^t from two dated values; interpret; first year above
def f_vintage():
    out = []
    for what, Y0, (y1, V1), (y2, V2), target, word in [
            ('a painting', 2003, (2006, 40000), (2014, 64000), 150000, 'exceeds'),
            ('a vintage guitar', 2000, (2004, 12000), (2013, 20000), 40000, 'exceeds'),
            ('a rare coin collection', 2005, (2008, 18000), (2015, 27000), 60000, 'exceeds'),
            ('a classic motorbike', 2002, (2005, 9000), (2011, 15000), 30000, 'exceeds'),
            ('an antique clock', 2001, (2006, 7000), (2012, 10500), 25000, 'exceeds')]:
        t1, t2 = y1 - Y0, y2 - Y0
        p = (V2 / V1) ** (1 / (t2 - t1)); p4 = float(dp(p, 4))
        A = V1 / p ** t1; A4 = V1 / p4 ** t1
        At = sf(A, 3); assert sf(A4, 3) == At
        tt = math.log(target / A) / math.log(p)
        assert 0.1 < tt - math.floor(tt) < 0.9
        year = Y0 + math.floor(tt)
        q = ('The value, £V, of %s t years after it was first valued on 1st January %d, is modelled by the equation\nV = Ap^t   where A and p are constants\n'
             'Given that the value of %s was %s on 1st January %d and %s on 1st January %d' % (what, Y0, the_(what), money(V1), y1, money(V2), y2))
        parts = [('(i) find p to 4 decimal places,\n(ii) show that A is approximately %s' % '{:,}'.format(int(float(At))).replace(',', ' '),
                  [['M1', 'divides the two equations: p^%d = %s' % (t2 - t1, g(round(V2 / V1, 6)))], ['A1', 'p = %s' % dp(p, 4)],
                   ['dM1', 'substitutes back: A = %d/%s^%d' % (V1, dp(p, 4), t1)], ['A1*', 'A = %.0f ≈ %s' % (A4, '{:,}'.format(int(float(At))).replace(',', ' '))]]),
                 ('With reference to the model, interpret\n(i) the value of the constant A,\n(ii) the value of the constant p.',
                  [['B1', 'A is the value of %s on 1st January %d' % (the_(what), Y0)],
                   ['B1', 'the value rises by about %s%% each year' % ('%.1f' % ((p4 - 1) * 100))]]),
                 ('find the year during which the value of %s first %s %s' % (the_(what), word, money(target)),
                  [['M1', 'sets %s × %s^t > %d' % (At.replace(',', ''), dp(p, 4), target)], ['dM1', 'uses logs to solve'], ['A1', 't = %.1f' % tt], ['A1', 'during %d' % year]])]
        out.append(item(PAR, 1700, q, parts=parts, source='2018 P1 Q12', tpl='mk161_vintage',
                        expl='Dividing %s = Ap^%d by %s = Ap^%d gives p^%d = %s, so p = %s. Then A = %d/p^%d ≈ %s, the value on 1st January %d. p = %s means a rise of about %.1f%% a year. Solving Ap^t = %d gives t = %.2f, which is during %d (t = 0 is 1st January %d). Twin of 2018 P1 Q12.' % (
                            V2, t2, V1, t1, t2 - t1, g(round(V2 / V1, 6)), dp(p, 4), V1, t1, At, Y0, dp(p, 4), (p4 - 1) * 100, target, tt, year, Y0)))
    return out


# ---------------------------------------------------------------- 2019 P1 Q7: form an exponential model from two values; reliability; adapt
def f_depreciation():
    out = []
    for thing, V0, V1, n, Vn in [('motorbike', 12000, 9600, 8, 1000), ('laptop', 1500, 1050, 5, 400), ('boat', 45000, 40500, 12, 5000), ('van', 30000, 25500, 10, 9000), ('phone', 900, 630, 4, 100)]:
        r = V1 / V0; k = -math.log(r)
        model = V0 * r ** n
        close = abs(model - Vn) / Vn < 0.25
        q = ('In a simple model, the value, £V, of a %s depends on its age, t, in years.\nThe following information is available for %s A\n• its value when new is %s\n• its value after one year is %s' % (thing, thing, money(V0), money(V1)))
        parts = [('Use an exponential model to form, for %s A, a possible equation linking V with t.' % thing,
                  [['M1', 'chooses V = Ae^(-kt) or V = Ar^t'], ['M1', 'A = %d' % V0], ['M1', 'uses t = 1, V = %d: e^(-k) = %s or r = %s' % (V1, g(r), g(r))],
                   ['A1', 'V = %d × %s^t or V = %de^(-%st)' % (V0, g(r), V0, '%.3f' % k)]]),
                 ('The value of %s A is monitored over a %d-year period.\nIts value after %d years is %s\nEvaluate the reliability of your model in light of this information.' % (thing, n, n, money(Vn)),
                  [['M1', 'finds the model value at t = %d: %d × %s^%d = %s' % (n, V0, g(r), n, money(model))],
                   ['A1', 'compares it with %s and concludes the model is %s' % (money(Vn), 'fairly reliable' if close else 'not reliable')]]),
                 ('The following information is available for %s B\n• it has the same value, when new, as %s A\n• its value depreciates more slowly than that of %s A\nExplain how you would adapt the equation found in (a) so that it could be used to model the value of %s B.' % (thing, thing, thing, thing),
                  [['B1', 'keep A = %d and use a value of r between %s and 1 (or a smaller value of k)' % (V0, g(r))]])]
        out.append(item(MOD, 1640, q, parts=parts, source='2019 P1 Q7', tpl='mk161_depreciation',
                        expl='V = %d × %s^t fits both values (%s new, %s after a year). At t = %d it gives %s, against a real value of %s, so the model is %s. For slower depreciation keep the starting value and move the ratio closer to 1. Twin of 2019 P1 Q7.' % (
                            V0, g(r), money(V0), money(V1), n, money(model), money(Vn), 'fairly reliable' if close else 'not reliable')))
    return out


# ---------------------------------------------------------------- 2019 P2 Q9: d = kV^n from a log-log graph; a stopping decision
def two_figs(a, b):
    def inner(s_, x0):
        m = re.search(r'viewBox="0 0 (\d+) (\d+)"', s_); W, H = int(m.group(1)), int(m.group(2))
        s_ = re.sub(r'<svg [^>]*>', '<svg x="%d" y="0" width="%d" height="%d" viewBox="0 0 %d %d">' % (x0, W, H, W, H), s_, count=1)
        return s_, W, H
    s1, W1, H1 = inner(a, 0); s2, W2, H2 = inner(b, 0)
    s2, W2, H2 = inner(b, W1 + 10)
    W = W1 + W2 + 10; H = max(H1, H2)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:%dpx;max-width:100%%;height:auto" font-family="Times New Roman,serif" font-size="15">'
            '<defs><marker id="ar" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L6,3 L0,6" fill="none" stroke="#000"/></marker></defs>%s%s</svg>') % (W, H, int(W * 1.25), s1, s2)


def f_brake():
    out = []
    for c, (V0, d0), S, tau, D in [(-1.70, (40, 34), 70, 0.9, 130), (-1.82, (50, 48), 80, 0.7, 135), (-1.65, (30, 24), 50, 1.0, 80), (-1.74, (60, 71), 50, 0.8, 65), (-1.85, (45, 33), 90, 0.75, 150)]:
        k = round(10 ** c, 3)
        n = math.log(d0 / k) / math.log(V0)
        ns = sf(n, 3); n3 = float(ns)
        brake = k * S ** n3; react = S / 3.6 * tau; tot = brake + react
        assert abs(tot - D) > 2 and abs(tot - D) < 25
        stops = tot < D
        # figures
        F1 = svgfig.Frame(0, V0 * 1.6, 0, d0 * 2.6, W=230, H=190)
        F1.axes('V', 'd'); F1.curve(lambda v: k * v ** n3, 0, V0 * 1.6); F1.dot(V0, d0); F1.label(V0, d0, '(%d, %d)' % (V0, d0), False, dx=-6, dy=-8, anchor='end')
        F2 = svgfig.Frame(-0.6, 2.4, c - 0.5, 3.0, W=230, H=190)
        F2.axes('log₁₀ V', 'log₁₀ d'); F2.line(0, c, 2.3, c + 2.3 * n3)
        F2.out.append(svgfig._t(F2.sx(0) - 6, F2.sy(c) + 5, '%.2f' % c, False, anchor='end'))
        F2.out.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000"/>' % (F2.sx(0) - 3, F2.sy(c), F2.sx(0) + 3, F2.sy(c)))
        svg = two_figs(F1.svg(), F2.svg())
        q = ('A research engineer is testing the effectiveness of the braking system of a car when it is driven in wet conditions.\nThe engineer measures and records the braking distance, d metres, when the brakes are applied from a speed of V km h^-1\n'
             'Graphs of d against V and log₁₀ d against log₁₀ V were plotted.\nThe results are shown in Figure 1, the graph of d against V on the left and the graph of log₁₀ d against log₁₀ V on the right, together with a data point from the first graph and the intercept of the second.')
        parts = [('Explain how the graph of log₁₀ d against log₁₀ V would lead the engineer to believe that the braking distance should be modelled by the formula\nd = kV^n   where k and n are constants\nwith k ≈ %s' % g(k),
                  [['B1', 'the graph of log₁₀ d against log₁₀ V is a straight line'], ['M1', 'log₁₀ d = log₁₀ k + n log₁₀ V'], ['A1', 'the intercept is %.2f, so k = 10^(%.2f) ≈ %s' % (c, c, g(k))]]),
                 ('Using the data point (%d, %d), with k = %s, find a complete equation for the model giving the value of n to 3 significant figures.' % (V0, d0, g(k)),
                  [['M1', '%d = %s × %d^n' % (d0, g(k), V0)], ['M1', 'takes logs: n = log(%d/%s)/log %d' % (d0, g(k), V0)], ['A1', 'd = %s V^%s' % (g(k), ns)]]),
                 ('Sam is driving this car at %d km h^-1 in wet conditions when he notices a large puddle in the road %d m ahead. It takes him %s seconds to react before applying the brakes.\nUse your formula to find out if Sam will be able to stop before reaching the puddle.' % (S, D, g(tau)),
                  [['M1', 'braking distance %s × %d^%s = %.1f m' % (g(k), S, ns, brake)], ['M1', 'reaction distance %d ÷ 3.6 × %s = %.1f m' % (S, g(tau), react)],
                   ['A1', 'total %.1f m %s %d m, so he %s' % (tot, '<' if stops else '>', D, 'stops before the puddle' if stops else 'does not stop before the puddle')]])]
        out.append(item(PAR, 1820, q, parts=parts, source='2019 P2 Q9', tpl='mk161_brake', diagram=svg,
                        expl='A straight line on the log-log graph means log₁₀ d = log₁₀ k + n log₁₀ V, so d = kV^n with k = 10^(%.2f) ≈ %s. The point (%d, %d) gives n = %s. At %d km h^-1 the braking distance is %.1f m and the reaction distance is %d/3.6 × %s = %.1f m, %.1f m in total, so he %s. Twin of 2019 P2 Q9.' % (
                            c, g(k), V0, d0, ns, S, brake, S, g(tau), react, tot, 'stops in time' if stops else 'does not stop in time')))
    return out


# ---------------------------------------------------------------- 2020 Nov P1 Q8: a model from a proportionality statement
def f_proportional():
    out = []
    for ctx, var, sym, grow in [('A new video was uploaded to a website.\nThe website monitored the total number of views, N, at time t hours after the video was uploaded.\nThe website observed that, during this time,', 'views', 'N', True),
                                ('A sample of a radioactive substance is being studied.\nThe mass, m grams, of the substance remaining t years after the study began is recorded.\nThe scientists observed that, during this time,', 'mass', 'm', False),
                                ('A colony of bacteria is growing in a dish.\nThe number of bacteria, B, at time t hours after the colony was placed in the dish is recorded.\nIt is observed that, during this time,', 'bacteria', 'B', True),
                                ('A hot drink is left to cool in a room.\nThe difference, D °C, between the temperature of the drink and the temperature of the room, t minutes after the drink was made, is recorded.\nIt is observed that, during this time,', 'difference', 'D', False),
                                ('A new game app was launched by a company.\nThe company monitored the total number of downloads, n, at time t days after the app was launched.\nThe company observed that, during this time,', 'downloads', 'n', True)]:
        word = 'increase' if grow else 'decrease'
        q = '%s\nthe rate of %s of %s was proportional to %s\nUse this information to write down a suitable equation for %s in terms of t.\n(You do not need to evaluate any unknown constants in your equation.)' % (ctx, word, sym, sym, sym)
        sch = [['M1', 'an exponential form %s = Ae^(kt) (or d%s/dt = %sk%s as a start)' % (sym, sym, '' if grow else '-', sym)], ['A1', '%s = Ae^(%skt) with A, k positive constants' % (sym, '' if grow else '-')]]
        out.append(item(MOD, 1600, q, scheme=sch, source='2020 Nov P1 Q8', tpl='mk161_proportional',
                        expl='"The rate of %s of %s is proportional to %s" means d%s/dt = %sk%s, whose solution is %s = Ae^(%skt). Twin of 2020 Nov P1 Q8.' % (word, sym, sym, sym, '' if grow else '-', sym, sym, '' if grow else '-')))
    return out


# ---------------------------------------------------------------- 2021 Nov P2 Q10: Y = aX^b from a log-log line through two points
def f_power_line():
    out = []
    rows = [('The time, T seconds, for one complete swing of a pendulum of length l metres is modelled by\nT = al^b', 'T', 'l', (-0.6, 0.0), (0.3, 0.40), 'the time for one swing of a pendulum of length 1 m'),
            ('The resting heart rate, H beats per minute, of a mammal of mass m kg is modelled by\nH = am^b', 'H', 'm', (0.0, 2.4), (2.0, 1.9), 'the resting heart rate of a mammal of mass 1 kg'),
            ('The height, h metres, of a type of tree with trunk diameter D metres is modelled by\nh = aD^b', 'h', 'D', (-1.0, 0.6), (0.2, 1.38), 'the height of a tree with trunk diameter 1 m'),
            ('The time, P days, for a moon to orbit a planet at a mean distance of r thousand km is modelled by\nP = ar^b', 'P', 'r', (1.0, 0.2), (2.0, 1.7), 'the orbit time of a moon 1 thousand km from the planet'),
            ('The flow rate, F m^3 s^-1, of a river of depth d metres is modelled by\nF = ad^b', 'F', 'd', (-0.8, 0.0), (0.6, 2.0), 'the flow rate of a river 1 metre deep')]
    for ctx, Y, X, (x1, y1), (x2, y2), meaning in rows:
        b = (y2 - y1) / (x2 - x1); la = y1 - b * x1; a = 10 ** la
        bs = sf(b, 3); as_ = sf(a, 3)
        xs = [x1, x2, 0]; ys = [y1, y2, 0]
        F = svgfig.Frame(min(xs) - 0.4, max(xs) + 0.5, min(ys + [la]) - 0.4, max(ys + [la]) + 0.4, W=300, H=220)
        F.axes('log₁₀ %s' % X, 'log₁₀ %s' % Y)
        xa, xb = min(xs) - 0.25, max(x1, x2) + 0.3
        F.line(xa, y1 + b * (xa - x1), xb, y1 + b * (xb - x1))
        for px, py in [(x1, y1), (x2, y2)]:
            F.dot(px, py); F.label(px, py, '(%s, %s)' % (g(px), g(py)), False, dx=8, dy=16 if b > 0 else -8, anchor='start')
        q = '%s\nwhere a and b are constants.' % ctx
        parts = [('Show that\nlog₁₀ %s = log₁₀ a + b log₁₀ %s' % (Y, X),
                  [['M1', 'takes logs of both sides and uses the addition law: log₁₀ %s = log₁₀ a + log₁₀ %s^b' % (Y, X)], ['A1*', 'uses the power law: log₁₀ %s = log₁₀ a + b log₁₀ %s' % (Y, X)]]),
                 ('Figure 1 shows the linear relationship between log₁₀ %s and log₁₀ %s, a straight line through the points (%s, %s) and (%s, %s).\nFind a complete equation for the model, giving the values of a and b to 3 significant figures.' % (Y, X, g(x1), g(y1), g(x2), g(y2)),
                  [['B1', 'b = %s' % bs], ['M1', 'uses a point to find log₁₀ a = %s, so a = 10^(%s)' % ('%.4g' % la, '%.4g' % la)], ['A1', '%s = %s %s^%s' % (Y, as_, X, bs)]]),
                 ('With reference to the model, interpret the value of the constant a.', [['B1', 'a is %s' % meaning]])]
        out.append(item(PAR, 1760, q, parts=parts, source='2021 Nov P2 Q10', tpl='mk161_power_line', diagram=F.svg(),
                        expl='Taking logs gives a straight line: log₁₀ %s = log₁₀ a + b log₁₀ %s, with gradient b and intercept log₁₀ a. The gradient is (%s - %s)/(%s - %s) = %s, and log₁₀ a = %s, so a = %s and %s = %s %s^%s. Putting %s = 1 shows a is %s. Twin of 2021 Nov P2 Q10.' % (
                            Y, X, g(y2), g(y1), g(x2), g(x1), bs, '%.4g' % la, as_, Y, as_, X, bs, X, meaning)))
    return out


# ---------------------------------------------------------------- 2022 P1 Q10: two exponential models; a rate; when they are equal
def f_two_models():
    out = []
    for (n1, n2), (c1, A1, k), (c2, A2), tau, dpn in [(('rabbits', 'foxes'), (30, 150, 0.04), (5, 600), 12, 2), (('sparrows', 'starlings'), (20, 180, 0.06), (8, 900), 5, 2),
                                                     (('red squirrels', 'grey squirrels'), (12, 90, 0.08), (15, 720), 8, 2), (('trout', 'pike'), (50, 260, 0.03), (20, 1150), 12, 2),
                                                     (('ants', 'beetles'), (40, 300, 0.05), (25, 1500), 6, 2)]:
        rate = A1 * k * math.exp(k * tau)
        r2 = sf(rate, 2)
        # c1 + A1 u = c2 + A2/u, u = e^(kT)
        aa, bb, cc = A1, c1 - c2, -A2
        u = (-bb + math.sqrt(bb * bb - 4 * aa * cc)) / (2 * aa)
        Tv = math.log(u) / k
        q = ('A scientist is studying the number of %s and the number of %s on an island.\nThe number of %s, measured in thousands, N₁, is modelled by the equation\nN₁ = %d + %de^(%st)\nwhere t is the number of years from the start of the study.\nAccording to the model,' % (n1, n2, n1, c1, A1, g(k)))
        parts = [('find the number of %s at the start of the study,' % n1, [['B1', '%d thousand' % (c1 + A1)]]),
                 ('show that, exactly %d years after the start of the study, the number of %s was increasing at a rate of approximately %s thousand per year.' % (tau, n1, r2),
                  [['M1', 'dN₁/dt = %s e^(%st)' % (g(round(A1 * k, 6)), g(k))], ['dM1', 'substitutes t = %d' % tau], ['A1*', '%.2f ≈ %s thousand per year' % (rate, r2)]]),
                 ('The number of %s, measured in thousands, N₂, is modelled by the equation\nN₂ = %d + %de^(-%st)\nwhere t is the number of years from the start of the study.\nWhen t = T, according to the models, there are an equal number of %s and %s.\nFind the value of T to 2 decimal places.' % (n2, c2, A2, g(k), n1, n2),
                  [['M1', 'sets %d + %de^(%sT) = %d + %de^(-%sT)' % (c1, A1, g(k), c2, A2, g(k))], ['M1', 'multiplies by e^(%sT) to get a quadratic in e^(%sT): %de^(%sT) %s %de^(%sT) - %d = 0' % (g(k), g(k), A1, g(2 * k), '+' if bb >= 0 else '-', abs(bb), g(k), A2)],
                   ['dM1', 'solves: e^(%sT) = %.4f' % (g(k), u)], ['A1', 'T = %s' % dp(Tv, dpn)]])]
        out.append(item(MOD, 1700, q, parts=parts, source='2022 P1 Q10', tpl='mk161_two_models',
                        expl='At t = 0, N₁ = %d + %d = %d thousand. dN₁/dt = %se^(%st), which is %.2f at t = %d. Setting the models equal and multiplying by e^(%sT) gives a quadratic in u = e^(%sT) with positive root u = %.4f, so T = ln(%.4f)/%s = %s. Twin of 2022 P1 Q10.' % (
                            c1, A1, c1 + A1, g(round(A1 * k, 6)), g(k), rate, tau, g(k), g(k), u, u, g(k), dp(Tv, dpn))))
    return out


# ---------------------------------------------------------------- 2023 P1 Q11: log₁₀ V against t is a straight line through two points
def f_log_line():
    out = []
    for what, unit, Y0, (t1, y1), (t2v, Vact) in [
            ('a laptop', 'months', 3.2, (10, 2.95), (24, 700)), ('a bike', 'months', 2.9, (12, 2.66), (30, 230)), ('a car', 'years', 4.3, (5, 3.95), (8, 5500)),
            ('a games console', 'months', 2.7, (20, 2.38), (36, 160)), ('a camera', 'months', 3.0, (15, 2.73), (40, 300))]:
        m = (y1 - Y0) / t1
        a = 10 ** Y0; b = 10 ** m
        bs = sf(b, 3)
        model = a * float(bs) ** t2v
        rel = abs(model - Vact) / Vact
        F = svgfig.Frame(-t1 * 0.15, t1 * 1.6, -0.15 * Y0, Y0 * 1.25, W=300, H=200)
        F.axes('t', 'log₁₀ V'); F.line(0, Y0, t1 * 1.4, Y0 + m * t1 * 1.4)
        F.dot(0, Y0); F.dot(t1, y1)
        F.label(0, Y0, '(0, %s)' % g(Y0), False, dx=8, dy=-8, anchor='start'); F.label(t1, y1, '(%d, %s)' % (t1, g(y1)), False, dx=4, dy=-10, anchor='start')
        aval = round(a)
        q = ('The value, V pounds, of %s, t %s after it was bought, is modelled by\nV = ab^t\nwhere a and b are constants.\nFigure 1 shows the linear relationship between log₁₀ V and t.\nThe line passes through the points (0, %s) and (%d, %s) as shown.\nUsing these points,' % (what, unit, g(Y0), t1, g(y1)))
        parts = [('find the initial value of %s,' % the_(what), [['M1', 'V = 10^%s' % g(Y0)], ['A1', '£%s' % ('{:,}'.format(aval).replace(',', ' ') if abs(a - aval) < 1e-6 else '%.2f (or the same value to 3 significant figures)' % a)]]),
                 ('find a complete equation for V in terms of t, giving the exact value of a and giving the value of b to 3 significant figures.',
                  [['B1', 'a = 10^%s' % g(Y0)], ['M1', 'gradient = %s = log₁₀ b' % g(round(m, 6))], ['A1', 'V = 10^%s × %s^t' % (g(Y0), bs)]]),
                 ('Exactly %d %s after it was bought, the value of %s was £%d\nUse this information to evaluate the reliability of the model.' % (t2v, unit, the_(what), Vact),
                  [['M1', 'model value at t = %d: %.0f' % (t2v, model)], ['A1', 'compares with £%d: the model is %s' % (Vact, 'reliable (close)' if rel < 0.1 else 'not very reliable (it %s the value)' % ('overestimates' if model > Vact else 'underestimates'))]])]
        out.append(item(PAR, 1680, q, parts=parts, source='2023 P1 Q11', tpl='mk161_log_line', diagram=F.svg(),
                        expl='log₁₀ V = log₁₀ a + t log₁₀ b, so the intercept gives a = 10^%s and the gradient %s gives b = 10^(%s) = %s. At t = %d the model gives £%.0f against a real value of £%d, so it is %s. Twin of 2023 P1 Q11.' % (
                            g(Y0), g(round(m, 6)), g(round(m, 6)), bs, t2v, model, Vact, 'reliable' if rel < 0.1 else 'not very reliable')))
    return out


# ---------------------------------------------------------------- 2024 P1 Q7: leaking tank, dH/dt = -αe^(-βt)
def fig_tank(Ht, B, H):
    F = svgfig.Frame(-1.2, 2.4, -0.3, Ht * 1.15 + 0.3, W=260, H=240)
    o = F.out
    def ell(cx, cy, rx, ry, dash=False):
        o.append('<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="none" stroke="#000" stroke-width="1.4"%s/>' % (F.sx(cx), F.sy(cy), F.sx(cx + rx) - F.sx(cx), F.sy(cy) - F.sy(cy + ry), ' stroke-dasharray="4,3"' if dash else ''))
    ell(0.5, Ht, 0.9, 0.12); ell(0.5, 0, 0.9, 0.12); ell(0.5, H, 0.9, 0.12, True)
    F.line(-0.4, 0, -0.4, Ht); F.line(1.4, 0, 1.4, Ht)
    F.dot(1.4, B); F.label(1.4, B, 'L', dx=10, dy=4, anchor='start')
    F.line(1.9, 0, 1.9, H); F.label(1.9, H / 2, 'H m', False, dx=6, anchor='start')
    F.line(-0.8, 0, -0.8, Ht); F.label(-0.8, Ht / 2, '%s m' % g(Ht), False, dx=-6, anchor='end')
    F.out.append(svgfig._t(F.W - 6, 16, 'Diagram not drawn to scale.', False, anchor='end'))
    return F.svg()


def f_tank():
    out = []
    for al, be, H0, H1 in [(0.15, 0.25, 2.0, 1.7), (0.08, 0.1, 1.8, 1.4), (0.3, 0.5, 2.5, 2.1), (0.06, 0.2, 1.2, 1.05), (0.24, 0.3, 3.0, 2.5)]:
        A = al / be; B = H0 - A
        assert B > 0 and B < H1 < H0
        tt = -math.log((H1 - B) / A) / be
        mins = tt * 60; assert abs(mins - math.floor(mins) - 0.5) > 0.08
        mt = int(round(mins)); hm = '%d hours %d minutes' % (mt // 60, mt % 60)
        q = ('Figure 1 shows a cylindrical tank of height %s m.\nInitially the tank is full of water.\nThe water starts to leak from a small hole, at a point L, in the side of the tank.\n'
             'While the tank is leaking, the depth, H metres, of the water in the tank is modelled by the differential equation\ndH/dt = -%se^(-%st)\nwhere t hours is the time after the leak starts.\nUsing the model,' % (g(H0), g(al), g(be)))
        parts = [('show that\nH = Ae^(-%st) + B\nwhere A and B are constants to be found,' % g(be),
                  [['M1', 'integrates: H = %se^(-%st) + c' % (g(round(A, 6)), g(be))], ['M1', 'uses t = 0, H = %s to find c' % g(H0)], ['A1', 'H = %se^(-%st) + %s' % (g(round(A, 6)), g(be), g(round(B, 6)))]]),
                 ('find the time taken for the depth of the water to decrease to %s m. Give your answer in hours and minutes, to the nearest minute.' % g(H1),
                  [['M1', 'sets %s = %se^(-%st) + %s' % (g(H1), g(round(A, 6)), g(be), g(round(B, 6)))], ['dM1', 'uses ln correctly: t = %.4f' % tt], ['A1', hm]]),
                 ('In the long term, the water level in the tank falls to the same height as the hole.\nFind, according to the model, the height of the hole from the bottom of the tank.',
                  [['M1', 'as t → ∞, e^(-%st) → 0' % g(be)], ['A1', '%s m' % g(round(B, 6))]])]
        out.append(item(MOD, 1740, q, parts=parts, source='2024 P1 Q7', tpl='mk161_tank', diagram=fig_tank(H0, B, (H0 + B) / 2),
                        expl='Integrating gives H = %se^(-%st) + c and H = %s at t = 0 gives c = %s. Setting H = %s gives e^(-%st) = %s, so t = %.3f hours, which is %s. In the long term the exponential term vanishes, so H → %s m: the hole is %s m above the bottom. Twin of 2024 P1 Q7.' % (
                            g(round(A, 6)), g(be), g(H0), g(round(B, 6)), g(H1), g(be), g(round((H1 - B) / A, 6)), tt, hm, g(round(B, 6)), g(round(B, 6)))))
    return out


# ---------------------------------------------------------------- 2024 P2 Q13: P = ab^t from a log line's gradient and intercept
def f_log_gi():
    out = []
    for what, Ps, unit, Y0, yrs, grad, ic, Yq in [('The population of a country, P millions,', 'P', 'millions', 2000, '2000 to 2004', 0.0082, 1.47, 2040),
                                                 ('The number of users of a social media app, U millions,', 'U', 'millions', 2015, '2015 to 2018', 0.112, 1.18, 2030),
                                                 ('The number of electric cars registered in a city, C thousands,', 'C', 'thousands', 2018, '2018 to 2021', 0.146, 0.62, 2035),
                                                 ('The world population of a species of bird, B thousands,', 'B', 'thousands', 2010, '2010 to 2014', -0.031, 2.35, 2050),
                                                 ('The number of visitors to a museum, V thousands per year,', 'V', 'thousands', 2012, '2012 to 2016', 0.0213, 2.11, 2035)]:
        a = 10 ** ic; b = 10 ** grad
        a3, b3 = dp(a, 3), dp(b, 3)
        est = float(a3) * float(b3) ** (Yq - Y0)
        q = ('%s is modelled by the equation\n%s = ab^t\nwhere a and b are constants and t is the number of years after %d\nUsing figures for the years from %s, a graph is plotted of log₁₀ %s against t.\nThe points lie approximately on a straight line with\n• gradient %s\n• intercept %s on the log₁₀ %s axis' % (
            what, Ps, Y0, yrs, Ps, g(grad), g(ic), Ps))
        parts = [('Estimate, to 3 decimal places, the value of a and the value of b.',
                  [['M1', 'log₁₀ %s = log₁₀ a + t log₁₀ b' % Ps], ['M1', 'a = 10^%s or b = 10^%s' % (g(ic), g(grad))], ['A1', 'a = %s' % a3], ['A1', 'b = %s' % b3]]),
                 ('In the context of the model,\n(i) interpret the value of the constant a,\n(ii) interpret the value of the constant b.',
                  [['B1', 'a is the value of %s (in %s) in %d' % (Ps, unit, Y0)], ['B1', '%s %s by about %.1f%% each year' % (Ps, 'rises' if b > 1 else 'falls', abs(b - 1) * 100)]]),
                 ('Use the model to estimate the value of %s in %d' % (Ps, Yq), [['M1', '%s × %s^%d' % (a3, b3, Yq - Y0)], ['A1', 'about %s %s' % (sf(est, 3), unit)]]),
                 ('Comment on the reliability of the answer to part (c).', [['B1', 'unreliable: it extrapolates far beyond the data used (%s)' % yrs]])]
        out.append(item(PAR, 1660, q, parts=parts, source='2024 P2 Q13', tpl='mk161_log_gi',
                        expl='Taking logs, log₁₀ %s = log₁₀ a + t log₁₀ b, so a = 10^%s = %s and b = 10^%s = %s. a is the value in %d and b gives a %.1f%% change each year. In %d, t = %d and the model gives %s %s, but that is extrapolation well outside %s. Twin of 2024 P2 Q13.' % (
                            Ps, g(ic), a3, g(grad), b3, Y0, (b - 1) * 100, Yq, Yq - Y0, sf(est, 3), unit, yrs)))
    return out


# ---------------------------------------------------------------- 2025 P1 Q11: V = F + Ae^(-kt), exact A, k to 3 sf, show dV/dt = -k(V - F)
def f_floor():
    out = []
    for thing, sym, F_, V0, (t1, V1), unit, lim in [('The value of a boat, £V, is modelled by the equation', 'V', 2000, 30000, (3, 16000), 'years', 'the value can never fall below £2000, but a boat could become worthless'),
                                                  ('The temperature, θ °C, of a cup of tea t minutes after it is made is modelled by the equation', 'θ', 20, 90, (5, 62), 'minutes', 'the room temperature is assumed to stay at 20 °C'),
                                                  ('The value of a tractor, £V, is modelled by the equation', 'V', 3000, 45000, (4, 21000), 'years', 'the value can never fall below £3000, but in reality it could'),
                                                  ('The temperature, θ °C, of a metal bar t minutes after it is taken out of a furnace is modelled by the equation', 'θ', 15, 615, (10, 240), 'minutes', 'the surrounding temperature is assumed to stay at 15 °C'),
                                                  ('The value of a printer, £V, is modelled by the equation', 'V', 50, 650, (2, 350), 'years', 'the value can never fall below £50, and it does not allow for breakdowns')]:
        A = V0 - F_
        k = -math.log((V1 - F_) / A) / t1
        ks = sf(k, 3)
        age = 'the age of the %s in %s' % (thing.split(' ')[4].rstrip(','), unit) if sym == 'V' else 'the time in minutes'
        q = NC + '\n%s\n%s = %d + Ae^(-kt)\nwhere A and k are positive constants and t is %s.\nGiven that\n• the initial %s was %s\n• the %s was %s when t = %s' % (
            thing, sym, F_, age, 'value' if sym == 'V' else 'temperature', money(V0) if sym == 'V' else '%d °C' % V0, 'value' if sym == 'V' else 'temperature', money(V1) if sym == 'V' else '%d °C' % V1, g(t1))
        parts = [('find a complete equation for the model, giving the exact value of A and the value of k to 3 significant figures.',
                  [['B1', 'A = %d' % A], ['M1', '%d = %d + %de^(-%sk)' % (V1, F_, A, g(t1))], ['dM1', 'k = -(1/%s) ln(%s)' % (g(t1), '%d/%d' % (V1 - F_, A))], ['A1', '%s = %d + %de^(-%st)' % (sym, F_, A, ks)]]),
                 ('Show that the rate of change of the %s can be expressed in the form\n-k(%s - %d)' % ('value of the ' + thing.split(' ')[4].rstrip(',') if sym == 'V' else 'temperature', sym, F_),
                  [['M1', 'd%s/dt = -kAe^(-kt)' % sym], ['M1', 'uses Ae^(-kt) = %s - %d' % (sym, F_)], ['A1*', 'd%s/dt = -k(%s - %d)' % (sym, sym, F_)]]),
                 ('State a limitation of this model.', [['B1', lim]])]
        out.append(item(MOD, 1780, q, parts=parts, source='2025 P1 Q11', tpl='mk161_floor',
                        expl='At t = 0, %s = %d + A, so A = %d. Then %d = %d + %de^(-%sk) gives e^(-%sk) = %d/%d and k = %s. Differentiating, d%s/dt = -kAe^(-kt), and Ae^(-kt) = %s - %d, so d%s/dt = -k(%s - %d). A limitation: %s. Twin of 2025 P1 Q11.' % (
                            sym, F_, A, V1, F_, A, g(t1), g(t1), V1 - F_, A, ks, sym, sym, F_, sym, sym, F_, lim)))
    return out


# ---------------------------------------------------------------- 2026 P2 Q8: logistic mass M = P/(Q + ke^(-rt))
def f_logistic():
    out = []
    for (P_, Q_, r), M0, M1, ctx in [((300, 6, 0.2), 30, 40, 'The mass, M grams, of a culture of mould t days after it was set up'),
                                     ((120, 4, 0.12), 12, 24, 'The number of people, N hundreds, who have heard a rumour t hours after it started'),
                                     ((500, 2, 0.3), 50, 200, 'The mass, M kg, of a crop of pumpkins t days after planting'),
                                     ((90, 3, 0.25), 6, 25, 'The height, h cm, of a sunflower t days after it was planted'),
                                     ((400, 8, 0.1), 20, 40, 'The mass, M grams, of yeast in a vat t hours after the start')]:
        sym = ctx.split(',')[1].split()[0]
        k = P_ / M0 - Q_
        assert k > 0 and float(k) == int(k)
        k = int(k)
        Tt = -math.log((P_ / M1 - Q_) / k) / r
        Ts = sf(Tt, 3)
        L = P_ / Q_
        Lt = g(L) if L == int(L) else '%s' % g(round(L, 4))
        q = NC + '\n%s, is modelled by\n%s = %d/(%d + ke^(-%st))\nwhere k is a constant.' % (ctx, sym, P_, Q_, g(r))
        parts = [('Given that %s = %d when t = 0, find the value of k.' % (sym, M0), [['M1', '%d = %d/(%d + k)' % (M0, P_, Q_)], ['A1', 'k = %d' % k]]),
                 ('Find the value of t when %s = %d, giving your answer to 3 significant figures.' % (sym, M1),
                  [['M1', '%d = %d/(%d + %de^(-%st))' % (M1, P_, Q_, k, g(r))], ['M1', 'e^(-%st) = %s' % (g(r), g(round((P_ / M1 - Q_) / k, 6)))], ['A1', 't = %s' % Ts]]),
                 ('According to the model, %s has an upper limit L.\nState the value of L, giving a reason for your answer.' % sym,
                  [['B1', 'L = %s' % Lt], ['B1', 'as t → ∞, e^(-%st) → 0 so %s → %d/%d' % (g(r), sym, P_, Q_)]])]
        out.append(item(MOD, 1680, q, parts=parts, source='2026 P2 Q8', tpl='mk161_logistic',
                        expl='At t = 0, %d = %d/(%d + k) gives k = %d. Setting %s = %d gives e^(-%st) = %s, so t = %s. As t grows, e^(-%st) → 0 and %s → %d/%d = %s. Twin of 2026 P2 Q8.' % (
                            M0, P_, Q_, k, sym, M1, g(r), g(round((P_ / M1 - Q_) / k, 6)), Ts, g(r), sym, P_, Q_, Lt)))
    return out


FAMILIES = [f_vintage, f_depreciation, f_brake, f_proportional, f_power_line, f_two_models, f_log_line, f_tank, f_log_gi, f_floor, f_logistic]
TPL_RATE = {'mk161_vintage': 1700, 'mk161_depreciation': 1640, 'mk161_brake': 1820, 'mk161_proportional': 1600, 'mk161_power_line': 1760,
            'mk161_two_models': 1700, 'mk161_log_line': 1680, 'mk161_tank': 1740, 'mk161_log_gi': 1660, 'mk161_floor': 1780, 'mk161_logistic': 1680}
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
