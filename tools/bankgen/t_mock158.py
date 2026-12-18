"""Maths mock bank: 1.5.8 Trig in context (18 Dec 2026). Twins of the real 9MA0 questions on this topic
(docs/pure-guide-evidence.md + 2026 P1 Q11 and 2026 P2 Q5). Same part structure, marks and wording as the real
question; scheme codes from the real scheme where held (2021 Nov P2). Every answer is checked numerically (root
finding on a fine grid) and kept away from rounding boundaries.
Already twinned elsewhere, so not repeated: 2019 P1 Q12 and 2022 P2 Q9 (1.2.6), 2023 P1 Q13 (1.2.10).
The harmonic-form questions here (2020 Nov P1 Q6, 2021 Nov P2 Q15, 2024 P1 Q12, 2026 P1 Q11) also cover 1.5.5:
1.5.5 must not twin them again."""
import math
import re
from core import Q, text_key

T = '1.5.8 Trig in context'
PER, HAR = 'Periodic models', 'Harmonic form in context'
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
RATE = {}
D2R = math.pi / 180


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_):
        return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def near(v, d, tol=0.03):
    f = abs(v) * 10 ** d
    return abs(f - math.floor(f) - 0.5) < tol


def dp(v, n):
    """working values: one more place when n places would sit on a rounding boundary"""
    while near(v, n): n += 1
    return '%.*f' % (n, v)


def dps(v, n):
    """final answers: never on a rounding boundary"""
    assert not near(v, n), (v, n)
    return '%.*f' % (n, v)


def sf(v, n=3):
    d = n - 1 - int(math.floor(math.log10(abs(v))))
    assert not near(v, d), (v, n)
    return ('%.' + str(max(d, 0)) + 'f') % v if d > 0 else str(int(round(v, d)))


def g(v):
    return '%g' % v


def clock(t, ampm=False):
    """hours after midnight -> nearest-minute clock time, kept away from a half minute"""
    m = t * 60
    assert abs(m - math.floor(m) - 0.5) > 0.08, t
    m = int(round(m)) % (24 * 60)
    h, mi = divmod(m, 60)
    if not ampm: return '%02d:%02d' % (h, mi)
    return '%d:%02d %s' % (12 if h % 12 == 0 else h % 12, mi, 'am' if h < 12 else 'pm')


def clock_word(t):
    """a given clock time for a question: 6.5 -> '6:30 am'"""
    h = int(t); mi = int(round((t - h) * 60))
    return '%d:%02d %s' % (12 if h % 12 == 0 else h % 12, mi, 'am' if h < 12 else 'pm')


def surd(n):
    r = math.isqrt(n)
    return str(r) if r * r == n else '√%d' % n


def roots(f, a, b, n=200000):
    """all sign changes of f on [a, b], refined by bisection"""
    out = []
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    fs = [f(v) for v in xs]
    for i in range(n):
        if fs[i] == 0: out.append(xs[i])
        elif fs[i] * fs[i + 1] < 0:
            lo, hi = xs[i], xs[i + 1]
            for _ in range(60):
                mid = (lo + hi) / 2
                if f(lo) * f(mid) <= 0: hi = mid
                else: lo = mid
            out.append((lo + hi) / 2)
    return out


# ---------------------------------------------------------------- 2018 P1 Q8: tide depth, boat must wait for the depth to rise again
def f_harbour_window():
    out = []
    # (A, B, trig, enter time, load hours, threshold)
    for A, B, fn, t0, load, d in [(6, 3, 'sin', 6.75, 1.5, 4.1), (7, 2.5, 'sin', 7.25, 2, 5.2), (4.5, 1.5, 'cos', 4.0, 2.5, 3.5),
                                  (8, 3.5, 'sin', 5.5, 3, 5.4), (5.5, 2, 'cos', 16.25, 2, 4.3)]:
        trig = math.sin if fn == 'sin' else math.cos
        D = lambda t: A + B * trig(30 * t * D2R)
        ready = t0 + load
        assert D(ready) < d                       # still too shallow when loading ends
        rs = [r for r in roots(lambda t: D(t) - d, 0, 24) if r > ready]
        tl = rs[0]
        assert D(tl + 0.01) > d                  # the depth is rising through d
        lows = [r for r in roots(lambda t: D(t) - d, 0, 24) if r < ready]
        r0 = (d - A) / B                           # trig value
        base = math.degrees(math.asin(r0)) if fn == 'sin' else math.degrees(math.acos(r0))
        D0 = D(t0)
        q = ('The depth of water, D metres, in a harbour on a particular day is modelled by the formula\nD = %s + %s %s(30t)°   0 ≤ t < 24\nwhere t is the number of hours after midnight.\n'
             'A boat enters the harbour at %s and it takes %s hours to load its cargo.\nThe boat requires the depth of water to be at least %s metres before it can leave the harbour.' % (
                 g(A), g(B), fn, clock_word(t0), g(load), g(d)))
        parts = [('Find the depth of the water in the harbour when the boat enters the harbour.',
                  [['B1', 'D = %s + %s %s(%s)° = awrt %s m' % (g(A), g(B), fn, g(30 * t0), dps(D0, 2))]]),
                 ('Find, to the nearest minute, the earliest time the boat can leave the harbour.\n(Solutions based entirely on graphical or numerical methods are not acceptable.)',
                  [['M1', 'sets %s + %s %s(30t) = %s, so %s(30t) = %s' % (g(A), g(B), fn, g(d), fn, dp(r0, 4))],
                   ['dM1', 'finds the solution after the boat has loaded: 30t = %s, so t = ...' % dp(30 * tl, 2)],
                   ['A1', 't = %s' % dp(tl, 3)], ['A1', '%s' % clock(tl, True)]])]
        out.append(item(PER, 1690, q, parts=parts, source='2018 P1 Q8', tpl='mk158_harbour_window',
                        expl='At t = %s the depth is %s m. The boat is loaded at t = %s, when the depth is %s m, less than %s m, so it must wait. %s(30t) = %s gives a principal value of %s°; the solution after t = %s is 30t = %s, t = %s, which is %s. Twin of 2018 P1 Q8.' % (
                            g(t0), dp(D0, 2), g(ready), dp(D(ready), 2), g(d), fn, dp(r0, 4), dp(base, 2), g(ready), dp(30 * tl, 2), dp(tl, 3), clock(tl, True))))
    return out


# ---------------------------------------------------------------- 2026 P2 Q5: D = a + b sin(30t), fit from two readings, interpret a, evaluate with a third reading
def f_harbour_fit():
    out = []
    # (place, a, b, (t1, t2), (t3, actual))
    for place, a, b, (t1, t2), (t3, act) in [('harbour', 7, 3, (1, 9), (20.5, 4.1)), ('marina', 6, 2.5, (3, 7), (13.5, 8.9)),
                                             ('river estuary', 5, 1.8, (5, 9), (15.5, 4.2)), ('dock', 8, 3.4, (1, 3), (10.5, 5.5)),
                                             ('harbour', 4.6, 1.4, (11, 15), (21.5, 4.0))]:
        s1, s2 = math.sin(30 * t1 * D2R), math.sin(30 * t2 * D2R)
        d1, d2 = a + b * s1, a + b * s2
        for v in (s1, s2): assert abs(v * 2 - round(v * 2)) < 1e-9   # sin is 0, ±1/2 or ±1
        assert abs(d1 * 100 - round(d1 * 100)) < 1e-6 and abs(d2 * 100 - round(d2 * 100)) < 1e-6
        m3 = a + b * math.sin(30 * t3 * D2R)
        good = abs(m3 - act) <= 0.15
        verdict = ('the model gives %s m, which is close to %s m, so the model is a good fit at this time' if good else
                   'the model gives %s m, which is not close to %s m, so the model is not a good fit at this time') % (dp(m3, 2), g(act))
        q = ('The depth of water, D metres, in a %s on a particular day is modelled by the equation\nD = a + b sin(30t)°   0 ≤ t < 24\nwhere t is the number of hours after midnight and a and b are constants.\n'
             'The depth of water is %s m at %s and %s m at %s.' % (place, g(round(d1, 2)), clock_word(t1), g(round(d2, 2)), clock_word(t2)))
        sv = lambda s_: {0.5: '1/2', -0.5: '-1/2', 1.0: '1', -1.0: '-1', 0.0: '0'}[round(s_, 6)]
        lhs = lambda s_: {0.5: 'a + b/2', -0.5: 'a - b/2', 1.0: 'a + b', -1.0: 'a - b', 0.0: 'a'}[round(s_, 6)]
        parts = [('Find a complete equation for this model.',
                  [['M1', 'forms an equation: a + b sin(%s)° = %s, so %s = %s' % (g(30 * t1), g(round(d1, 2)), lhs(s1), g(round(d1, 2)))],
                   ['M1', 'forms the second equation %s = %s and solves the two equations' % (lhs(s2), g(round(d2, 2)))],
                   ['A1', 'D = %s + %s sin(30t)°' % (g(a), g(b))]]),
                 ('Give an interpretation of the value of a in this context.', [['B1', 'a = %s is the mean (average) depth of water in the %s, in metres' % (g(a), place)]]),
                 ('At %s on the same day the depth of water was measured as %s m.\nEvaluate the model in light of this information, giving a reason for your answer.' % (clock_word(t3), g(act)),
                  [['M1', 'substitutes t = %s: D = %s + %s sin(%s)° = %s' % (g(t3), g(a), g(b), g(30 * t3), dp(m3, 2))],
                   ['A1', verdict]])]
        out.append(item(PER, 1620, q, parts=parts, source='2026 P2 Q5', tpl='mk158_harbour_fit',
                        expl='sin(%s°) = %s and sin(%s°) = %s, so %s = %s and %s = %s, giving a = %s and b = %s. At t = %s the model gives %s m against %s m measured. Twin of 2026 P2 Q5.' % (
                            g(30 * t1), sv(s1), g(30 * t2), sv(s2), lhs(s1), g(round(d1, 2)), lhs(s2), g(round(d2, 2)), g(a), g(b), g(t3), dp(m3, 2), g(act))))
    return out


# ---------------------------------------------------------------- 2020 Nov P1 Q6: a sin x + b cos x = R sin(x + alpha); temperature model; maximum and its time of day
def f_temp_max():
    out = []
    for place, p, q_, s, c in [('a greenhouse', 2, 1, 2, 16), ('an office', 3, 1, 4, 19), ('a cold store', 1, 3, 2, -18),
                               ('a classroom', 2, 3, 1, 17), ('a garden shed', 3, 2, 5, 9)]:
        R2 = p * p + q_ * q_
        al = math.atan2(q_, p); dps(al, 3)
        assert 0 < al < math.pi / 2
        tm = 12 * (math.pi / 2 + s - al) / math.pi
        while tm < 0: tm += 24
        while tm >= 24: tm -= 24
        th = lambda t: c + p * math.sin(math.pi * t / 12 - s) + q_ * math.cos(math.pi * t / 12 - s)
        assert abs(th(tm) - (c + math.sqrt(R2))) < 1e-9
        Rt = surd(R2)
        stem = ('The temperature, θ °C, inside %s on a given day is modelled by the equation\nθ = %s + %s sin((πt)/12 - %d) + %s cos((πt)/12 - %d)   0 ≤ t < 24\nwhere t is the number of hours after midnight.\n'
                'Using the equation of the model and your answer to part (a),' % (place, g(c), '' if p == 1 else g(p), s, '' if q_ == 1 else g(q_), s)).replace(' + -', ' - ')
        stem = stem.replace('= -18 + ', '= -18 + ')
        fa = '%ssin x + %scos x' % ('' if p == 1 else '%d ' % p, '' if q_ == 1 else '%d ' % q_)
        parts = [('Express %s in the form R sin(x + α) where R and α are constants, R > 0 and 0 < α < π/2\nGive the exact value of R and give the value of α in radians to 3 decimal places.' % fa,
                  [['B1', 'R = %s' % Rt], ['M1', 'tan α = %s, so α = ...' % (('%d/%d' % (q_, p)) if p != 1 else str(q_))], ['A1', 'α = awrt %s' % dp(al, 3)]]),
                 (stem + '\ndeduce the maximum temperature inside the %s during this day,' % place.split(' ', 1)[1], [['B1ft', '%s + %s °C' % (g(c), Rt)]]),
                 ('find the time of day when the maximum temperature occurs, giving your answer to the nearest minute.',
                  [['M1', '(πt)/12 - %d + %s = π/2' % (s, dp(al, 3))], ['dM1', 'rearranges to t = %s' % dp(tm, 3)], ['A1', '%s' % clock(tm)]])]
        q = 'This question is about a model for the temperature inside %s.' % place
        out.append(item(HAR, 1720, q, parts=parts, source='2020 Nov P1 Q6', tpl='mk158_temp_max',
                        expl='%s = %s sin(x + %s). In the model the bracket is (πt)/12 - %d, so θ = %s + %s sin((πt)/12 - %d + %s). The maximum %s + %s °C happens when (πt)/12 - %d + %s = π/2, at t = %s, which is %s. Twin of 2020 Nov P1 Q6.' % (
                            fa, Rt, dp(al, 3), s, g(c), Rt, s, dp(al, 3), g(c), Rt, s, dp(al, 3), dp(tm, 3), clock(tm))))
    return out


# ---------------------------------------------------------------- 2021 Nov P2 Q15: p cos x - q sin x = R cos(x + alpha); water level H; maximum and its time; time spent below the mark
def f_tide_below():
    out = []
    for p, q_, m, c, k in [(3, 1, 1, 2, 0.5), (3, 2, 1, 2, 0.5), (4, 1, 1, 3, 0.5), (3, 4, 1, 4, 0.5), (1, 3, 2, 4, 0.4)]:
        R2 = p * p + q_ * q_
        R = math.sqrt(R2)
        al = math.atan2(q_, p); dps(al, 3)
        H = lambda t: c + m * p * math.cos(k * t) - m * q_ * math.sin(k * t)
        assert abs(H(1.3) - (c + m * R * math.cos(k * 1.3 + al))) < 1e-9
        r = c / (m * R)
        assert 0 < r < 1
        tmax = (2 * math.pi - al) / k
        dur = 2 * math.acos(r) / k
        zs = roots(H, 0, 4 * math.pi / k)
        assert abs((zs[1] - zs[0]) - dur) < 1e-6 or abs((zs[2] - zs[1]) - dur) < 1e-6
        Rt = surd(R2)
        mt = '' if m == 1 else '%d' % m
        mx = '%s + %s%s' % (g(c), (mt + ' × ') if m != 1 else '', Rt) if m != 1 else '%s + %s' % (g(c), Rt)
        ex = '%s cos x - %s sin x' % ('' if p == 1 else p, '' if q_ == 1 else q_)
        ex = ex.replace(' cos', 'cos', 1) if p == 1 else ex
        Hq = 'H = %s + %s cos(%st) - %s sin(%st)' % (g(c), g(m * p), g(k), '' if m * q_ == 1 else g(m * q_), g(k))
        stem = ('The height above a fixed mark, H metres, of the water level at a harbour wall is modelled by the equation\n%s\n'
                'where t hours is the time after midday. A negative value of H means the water level is below the mark.' % Hq)
        parts = [('Express %s in the form R cos(x + α), where R > 0 and 0 < α < π/2\nGive the exact value of R and give the value of α, in radians, to 3 decimal places.' % ex,
                  [['B1', 'R = %s' % Rt], ['M1', 'tan α = %s or sin α = %d/R or cos α = %d/R, so α = ...' % (('%d/%d' % (q_, p)) if p != 1 else str(q_), q_, p)], ['A1', 'α = %s' % dp(al, 3)]]),
                 (stem + '\nUsing the answer to part (a),\n(i) find the maximum value of H predicted by this model,\n(ii) find the value of t, t > 0, when this maximum first occurs.',
                  [['B1ft', '(i) %s m or awrt %s m' % (('%s + %s%s' % (g(c), mt, Rt)) if m != 1 else '%s + %s' % (g(c), Rt), dp(c + m * R, 2))],
                   ['M1', '(ii) %st + %s = 2π, so t = ...' % (g(k), dp(al, 3))], ['A1', '(ii) t = awrt %s' % dps(tmax, 1)]]),
                 ('Find, according to the model, the length of time in each cycle for which the water level is below the mark.\nGive your answer in hours to 3 significant figures.',
                  [['M1', 'sets %s + %s%s cos(%st + %s) = 0, so cos(%st + %s) = -%s' % (g(c), mt, Rt, g(k), dp(al, 3), g(k), dp(al, 3), dp(r, 4))],
                   ['dM1', 'solves to obtain at least one value of t'],
                   ['dM1', 'a full strategy: two consecutive times when H = 0, subtracted'], ['A1', '%s hours' % sf(dur)]]),
                 ('Give one way in which the model could be refined.', [['B1', 'e.g. the "%s" would need to vary, as the mean water level changes from day to day' % g(c)]])]
        out.append(item(HAR, 1780, 'This question is about a model for the water level at a harbour wall.', parts=parts, source='2021 Nov P2 Q15', tpl='mk158_tide_below',
                        expl='%s = %s cos(x + %s), so H = %s + %s%s cos(%st + %s). The maximum is %s m, first at %st + %s = 2π, t = %s. H < 0 when cos(%st + %s) < -%s; each cycle this lasts 2 arccos(%s)/%s = %s hours. Twin of 2021 Nov P2 Q15.' % (
                            ex, Rt, dp(al, 3), g(c), mt, Rt, g(k), dp(al, 3), dp(c + m * R, 2), g(k), dp(al, 3), dp(tmax, 2), g(k), dp(al, 3), dp(r, 4), dp(r, 4), g(k), sf(dur))))
    return out


# ---------------------------------------------------------------- 2024 P1 Q12: a cos - b sin = K cos(theta + alpha) in degrees; two population models
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def f_two_pop():
    out = []
    # (prey, predator, a, b, prey maximum, actual minimum (month index, 'middle'/'start'/'end'), predator c, d, beta)
    for prey, pred, a, b, M, (mi, when), (c2, d2, be) in [
            ('rabbits', 'foxes', 180, 240, 1300, (4, 'start'), (90, 40, 50)),
            ('voles', 'owls', 100, 240, 900, (3, 'end'), (30, 12, 80)),
            ('mice', 'kestrels', 160, 300, 1100, (5, 'middle'), (40, 15, 100)),
            ('squirrels', 'buzzards', 200, 210, 800, (4, 'middle'), (25, 10, 40)),
            ('fish', 'herons', 240, 700, 2500, (3, 'middle'), (60, 20, 130))]:
        K = math.hypot(a, b)
        assert abs(K - round(K)) < 1e-9
        K = int(round(K))
        al = math.degrees(math.atan2(b, a)); dps(al, 2)
        A = M - K
        tmin = (180 - al) / 30
        centre = {'start': mi + 0.1, 'middle': mi + 0.5, 'end': mi + 0.9}[when]
        fits = abs(tmin - centre) < 0.35
        T_ = (270 - be) / 30
        assert 0 < T_ < 12
        RT = A + K * math.cos((30 * T_ + al) * D2R)
        assert abs(RT - (A + a * math.cos(30 * T_ * D2R) - b * math.sin(30 * T_ * D2R))) < 1e-6
        assert abs(RT - math.floor(RT) - 0.5) > 0.05
        q = ('A scientist studies the number of %s and the number of %s in a wood for one year.' % (prey, pred)) if prey not in ('fish',) else \
            'A scientist studies the number of fish and the number of herons at a lake for one year.'
        Pn = prey[0].upper()
        parts = [('Express %d cos θ - %d sin θ in the form K cos(θ + α)\nwhere K > 0 and 0 < α < 90°\nState the value of K and give the value of α, in degrees, to 2 decimal places.' % (a, b),
                  [['B1', 'K = %d' % K], ['M1', 'tan α = %d/%d, so α = ...' % (b, a)], ['A1', 'α = awrt %s°' % dp(al, 2)]]),
                 ('The number of %s, %s, is modelled by the equation\n%s = A + %d cos(30t)° - %d sin(30t)°\nwhere t months is the time after the start of the year and A is a constant.\n'
                  'Given that, during the year, the maximum number of %s is %d\n(i) find a complete equation for this model.\n(ii) Hence write down the minimum number of %s during the year according to the model.' % (
                      prey, Pn, Pn, a, b, prey, M, prey),
                  [['B1', '(i) %s = %d + %d cos(30t)° - %d sin(30t)° or %s = %d + %d cos(30t + %s)°' % (Pn, A, a, b, Pn, A, K, dp(al, 2))], ['B1ft', '(ii) %d' % (A - K)]]),
                 ('The actual number of %s is at its minimum value %s %s.\nUse this information to comment on the model for the number of %s.' % (
                     prey, {'start': 'at the start of', 'middle': 'in the middle of', 'end': 'at the end of'}[when], MONTHS[mi], prey),
                  [['M1', 'the model has its minimum when 30t + %s = 180, so t = %s' % (dp(al, 2), dp(tmin, 2))],
                   ['A1', ('t = %s is %s %s, so the model is suitable' if fits else 't = %s is not %s %s, so the model is not suitable (or needs refining)') % (
                       dp(tmin, 2), {'start': 'at the start of', 'middle': 'in the middle of', 'end': 'at the end of'}[when], MONTHS[mi])]]),
                 ('The number of %s, %s, during the same year is modelled by the equation\n%s = %d + %d sin(30t + %d)°\nThe number of %s is at its minimum value after T months.\n'
                  'Find, according to the models, the number of %s at time T months.' % (pred, pred[0].upper(), pred[0].upper(), c2, d2, be, pred, prey),
                  [['M1', '30T + %d = 270' % be], ['A1', 'T = %s' % (g(T_) if abs(T_ * 3 - round(T_ * 3)) > 1e-9 or T_ == int(T_) else '%d/3' % round(T_ * 3))],
                   ['M1', 'substitutes T into their model for %s' % prey], ['A1', 'awrt %d' % round(RT)]])]
        out.append(item(HAR, 1800, q, parts=parts, source='2024 P1 Q12', tpl='mk158_two_pop',
                        expl='K = √(%d² + %d²) = %d and tan α = %d/%d gives α = %s°. The maximum %d = A + %d gives A = %d, so the minimum is %d. The model minimum is at 30t + %s = 180, t = %s. %s is least when 30T + %d = 270, T = %s, and then %s = %d + %d cos(%s)° = %s. Twin of 2024 P1 Q12.' % (
                            a, b, K, b, a, dp(al, 2), M, K, A, A - K, dp(al, 2), dp(tmin, 2), pred[0].upper(), be, g(round(T_, 4)), Pn, A, K, dp(30 * T_ + al, 2), dp(RT, 1))))
    return out


# ---------------------------------------------------------------- 2026 P1 Q11: p cos x - q sin x = R cos(x + alpha); demand model; minimum and its time; rate at a clock time
def f_demand():
    out = []
    for p, q_, s, c, t3, what in [(3, 11, 0.1, 28, 15, 'in a town'), (6, 7, 0.4, 32, 14, 'across a region'), (5, 8, 0.2, 34, 11, 'on an island'),
                                  (7, 4, 0.45, 40, 17, 'in a country'), (2, 9, 0.3, 26, 12, 'in a small city')]:
        R2 = p * p + q_ * q_; R = math.sqrt(R2)
        al = math.atan2(q_, p); dps(al, 3)
        ph = s + al
        tmin = 12 * (math.pi - ph) / math.pi
        while tmin < 0: tmin += 24
        assert 0 < tmin < 24
        D = lambda t: c + p * math.cos(math.pi * t / 12 + s) - q_ * math.sin(math.pi * t / 12 + s)
        assert abs(D(tmin) - (c - R)) < 1e-9
        rate = -R * math.pi / 12 * math.sin(math.pi * t3 / 12 + ph)
        h = 1e-6
        assert abs(rate - (D(t3 + h) - D(t3 - h)) / (2 * h)) < 1e-5 and rate > 0
        un = 'GW' if what in ('across a region', 'in a country') else 'MW'
        unit = 'gigawatts (GW)' if un == 'GW' else 'megawatts (MW)'
        Rt = surd(R2)
        stem = NC
        mod = ('The demand for electricity %s, D %s, is modelled by the equation\nD = %d + %d cos((πt)/12 + %s) - %d sin((πt)/12 + %s)   0 < t < 24\nwhere t is the number of hours after midnight on a particular day.\n'
               'Use the equation of the model and the answer to part (a) to' % (what, unit, c, p, g(s), q_, g(s)))
        tc = clock_word(t3)
        parts = [('Express %d cos x - %d sin x in the form R cos(x + α), where R > 0 and 0 < α < π/2\nGive the exact value of R and give the value of α, in radians, to 3 decimal places.' % (p, q_),
                  [['B1', 'R = %s' % Rt], ['M1', 'tan α = %d/%d, so α = ...' % (q_, p)], ['A1', 'α = %s' % dp(al, 3)]]),
                 (mod + '\n(i) find the minimum demand,\n(ii) find the time of day when this minimum occurs, giving your answer to the nearest minute.',
                  [['B1ft', '(i) %d - %s or awrt %s %s' % (c, Rt, dp(c - R, 1), un)],
                   ['M1', '(ii) (πt)/12 + %s + %s = π' % (g(s), dp(al, 3))], ['A1', 't = awrt %s' % dp(tmin, 2)], ['A1', '%s' % clock(tmin)]]),
                 ('At %s the demand is increasing at a rate of k %s per hour.\nFind the value of k, giving your answer to 3 significant figures.' % (tc, un),
                  [['M1', 'differentiates: dD/dt = -%s × (π/12) sin((πt)/12 + %s)' % (Rt, dp(ph, 3))], ['dM1', 'substitutes t = %d' % t3], ['A1', 'k = %s' % sf(rate)]]),
                 ('Give a reason why the model should not be used to predict the demand for electricity on every day of the year.',
                  [['B1', 'e.g. demand changes with the season (colder or darker days), so a model fitted to one day will not fit every day']])]
        out.append(item(HAR, 1800, stem, parts=parts, source='2026 P1 Q11', tpl='mk158_demand',
                        expl='%d cos x - %d sin x = %s cos(x + %s), so D = %d + %s cos((πt)/12 + %s). The minimum %d - %s ≈ %s happens when (πt)/12 + %s = π, t = %s, which is %s. dD/dt = -%s(π/12) sin((πt)/12 + %s); at t = %d this is %s. Twin of 2026 P1 Q11.' % (
                            p, q_, Rt, dp(al, 3), c, Rt, dp(ph, 3), c, Rt, dp(c - R, 2), dp(ph, 3), dp(tmin, 3), clock(tmin), Rt, dp(ph, 3), t3, sf(rate))))
    return out


FAMILIES = [f_harbour_window, f_harbour_fit, f_temp_max, f_tide_below, f_two_pop, f_demand]
TPL_RATE = {'mk158_harbour_window': 1690, 'mk158_harbour_fit': 1620, 'mk158_temp_max': 1720, 'mk158_tide_below': 1780,
            'mk158_two_pop': 1800, 'mk158_demand': 1800}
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
