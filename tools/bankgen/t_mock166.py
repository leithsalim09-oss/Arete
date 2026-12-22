"""Maths mock bank: 1.6.6 Growth and decay (22 Dec 2026).
Twins of the two real 1.6.6 questions not twinned in 1.6.1: 2021 Nov P1 Q8 (N = Ae^(kt) doubling in a given time, rate
by differentiation, a second model equal at time T) and 2023 P2 Q4 (H = Ae^(-Bt) + room temperature, initial value
and initial rate of cooling). 2018 P2 Q14, 2019 P1 Q7 and 2025 P1 Q11 are twinned in 1.7.3 and 1.6.1.
Spec 6.7 fill (docs/maths-spec-coverage.md): cooling with long-term behaviour, radioactive half-life, continuous
compound interest, drug concentration with a second dose, an improved model with a limit. Every value is computed in
full precision and variants near a rounding edge are dropped."""
import math
import re
from sympy import log, exp, Rational as Q_, symbols, nsimplify, simplify
from core import Q, text_key

T = '1.6.6 Growth and decay'
CMP, HALF, RATE_S = 'Comparing models', 'Half-life and doubling time', 'Rates of change'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def edge(x, dp):
    """True when x is within 2% of a unit of a rounding edge at dp decimal places."""
    v = abs(x) * 10 ** dp
    return abs(v - math.floor(v) - 0.5) < 0.02


def sf(x, n=3):
    if x == 0: return '0'
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    if d <= 0:
        r = int(round(x, d))
        return '{:,}'.format(r).replace(',', ' ') if abs(r) >= 10000 else str(r)
    return '%.*f' % (d, round(x, d))


def sf_edge(x, n=3):
    d = n - 1 - int(math.floor(math.log10(abs(x))))
    return edge(x, d)


def num(x):
    return '{:,}'.format(x).replace(',', ' ') if isinstance(x, int) and abs(x) >= 10000 else str(x)


# ---------------------------------------------------------------- 2021 Nov P1 Q8
def f_rate():
    out = []
    W = {2: 'doubles', 3: 'triples'}
    for ctx, sym, unit, N0, m, P, t1, ratio, c, B0 in [
            ('A population of bacteria', 'N', 'hours', 800, 2, 4, 6, 2, 1.5, 400),
            ('The number of users of a new website', 'N', 'days', 1800, 3, 6, 10, 3, 1.2, None),
            ('A colony of insects', 'N', 'weeks', 600, 2, 3, 5, 4, 1.8, None),
            ('A population of rabbits on an island', 'P', 'months', 240, 3, 8, 12, 3, 1.25, None),
            ('The number of downloads of an app', 'N', 'days', 5000, 2, 6, 9, 2, 1.6, None),
            ('A culture of yeast cells', 'N', 'hours', 1200, 2, 2, 3, 4, 1.5, None),
            ('A population of fish in a lake', 'F', 'months', 400, 2, 10, 15, 2, 1.25, None),
            ('The number of followers of a social media account', 'N', 'weeks', 3000, 3, 4, 6, 3, 1.5, None),
            ('A population of algae in a pond', 'G', 'days', 1600, 2, 5, 7, 8, 1.6, None),
            ('A population of mice in a barn', 'M', 'weeks', 180, 3, 5, 8, 9, 1.5, None)]:
        k = math.log(m) / P
        rate = k * N0 * math.exp(k * t1)
        if sf_edge(rate, 2): print('skip rate', ctx); continue
        B = N0 / ratio
        if B != int(B): print('skip B', ctx); continue
        B = int(B)
        Tst = P * math.log(ratio) / ((c - 1) * math.log(m))
        Tex = nsimplify(Q_(P) * log(ratio) / ((nsimplify(c) - 1) * log(m)))
        exact = Tex.is_rational
        if not exact and sf_edge(Tst, 3): print('skip T', ctx); continue
        Tt = str(Tex) if exact and Tex.q == 1 else (('%g' % float(Tex)) if exact else sf(Tst, 3))
        ct = ('%g' % c)
        S2 = 'M' if sym != 'M' else 'Q'
        kx = 'ln %d/%d' % (m, P)
        q_ = ('%s is being studied.\nThe number, %s, at time t %s after the study began is modelled by the equation\n%s = Ae^(kt)\n'
              'where A and k are constants.\nGiven that\n• there were %s at the start of the study\n• the number %s in exactly %d %s') % (
            ctx, sym, unit, sym, num(N0), W[m], P, unit)
        parts = [('Find a complete equation for the model, giving the value of k as an exact value.',
                  [['B1', 'A = %s' % num(N0)], ['M1', '%d = e^(%dk) or %s = %se^(%dk)' % (m, P, num(m * N0), num(N0), P)], ['M1', 'takes ln of both sides correctly'], ['A1', '%s = %se^(t ln %d/%d)' % (sym, num(N0), m, P)]]),
                 ('Hence find, according to the model, the rate of increase of the number exactly %d %s after the start of the study, giving your answer to 2 significant figures.' % (t1, unit),
                  [['M1', 'differentiates: d%s/dt = %s × (%s)e^(kt) and substitutes t = %d' % (sym, num(N0), kx, t1)], ['A1', '%s per %s' % (sf(rate, 2), unit[:-1])]]),
                 ('A second population, %s, at time t %s after the start of the study is modelled by the equation\n%s = %se^(%skt)\nwhere k has the value found in part (a).\nGiven that the two numbers are equal at time T %s, find the value of T%s.' % (
                     S2, unit, S2, num(B), ct, unit, '' if exact else ' to 3 significant figures'),
                  [['M1', '%se^(kT) = %se^(%skT)' % (num(N0), num(B), ct)], ['M1', 'takes ln: ln %d = %skT'.replace('%sk', '(%s - 1)k') % (ratio, ct) if True else ''], ['A1', 'T = %s' % Tt]])]
        out.append(item(CMP, 1760, q_, parts=parts, source='2021 Nov P1 Q8', tpl='mk166_rate',
                        expl='A = %s and %d = e^(%dk), so k = ln %d/%d. The rate is dN/dt = kN = %s × (ln %d/%d)e^(%d ln %d/%d) ≈ %s per %s. Setting %se^(kT) = %se^(%skT) gives %d = e^(%skT), so T = ln %d/(%sk) = %s.' % (
                            num(N0), m, P, m, P, num(N0), m, P, t1, m, P, sf(rate, 2), unit[:-1], num(N0), num(B), ct, ratio, '%g' % (c - 1), ratio, '%g' % (c - 1), Tt)))
    return out


# ---------------------------------------------------------------- 2023 P2 Q4
COOL = [('A cup of tea is made and left to cool.', 'tea', 'H', 'minutes', 'minute', 20),
        ('A metal bar is taken out of a furnace and left to cool.', 'bar', 'θ', 'minutes', 'minute', 18),
        ('A cake is taken out of an oven and left to cool on a worktop.', 'cake', 'C', 'minutes', 'minute', 22),
        ('A bowl of soup is served and left to cool.', 'soup', 'S', 'minutes', 'minute', 21),
        ('A beaker of hot water is placed in a laboratory.', 'water', 'W', 'minutes', 'minute', 19)]


def f_cool():
    out = []
    for i, (H0, r) in enumerate([(90, 8), (80, 6.5), (95, 9), (75, 4.8), (88, 7.2), (70, 5.4), (92, 10), (85, 6), (78, 5.6), (96, 8.4)]):
        ctx, obj, s, unit, u1, R = COOL[i % 5]
        A = H0 - R
        B = r / A
        if edge(B, 3): print('skip cool', H0, r); continue
        q_ = ('%s\nThe temperature, %s °C, of the %s, t %s after it was made, is modelled by the equation\n%s = Ae^(-Bt) + %d,   t >= 0\nwhere A and B are positive constants.\n'
              'Given that the initial temperature of the %s was %d °C,') % (ctx, s, obj, unit, s, R, obj, H0)
        parts = [('state the value of A.', [['B1', 'A = %d' % A]]),
                 ('Given also that the initial rate of decrease of the temperature of the %s was %g °C per %s,\nfind a complete equation linking %s and t, giving the value of B to 3 decimal places.' % (obj, r, u1, s),
                  [['M1', 'd%s/dt = -%dBe^(-Bt)' % (s, A)], ['M1', 'sets t = 0 and %dB = %g' % (A, r)], ['A1', '%s = %de^(-%.3ft) + %d cso' % (s, A, round(B, 3), R)]])]
        out.append(item(RATE_S, 1620, q_, parts=parts, source='2023 P2 Q4', tpl='mk166_cool',
                        expl='At t = 0, %s = A + %d = %d, so A = %d. d%s/dt = -%dBe^(-Bt), which is -%dB at t = 0; the initial rate of decrease is %g, so B = %g/%d = %.3f (3 dp).' % (
                            s, R, H0, A, s, A, A, r, r, A, round(B, 3))))
    return out


def f_cool_ext():
    out = []
    for i, (A, B, X, t2) in enumerate([(70, 0.06, 40, 10), (60, 0.044, 35, 15), (75, 0.08, 30, 5), (65, 0.05, 50, 12), (80, 0.07, 45, 8), (55, 0.04, 30, 20), (68, 0.052, 38, 9), (72, 0.062, 42, 6)]):
        ctx, obj, s, unit, u1, R = COOL[(i + 2) % 5]
        H0 = A + R
        Ht = A * math.exp(-B * t2) + R
        tx = math.log(A / (X - R)) / B
        if sf_edge(Ht, 3) or edge(tx, 1): print('skip coolx', A, B); continue
        q_ = ('%s\nThe temperature, %s °C, of the %s, t %s later, is modelled by the equation\n%s = %de^(-%gt) + %d,   t >= 0') % (ctx, s, obj, unit, s, A, B, R)
        parts = [('State the initial temperature of the %s.' % obj, [['B1', '%d °C' % H0]]),
                 ('Find the temperature of the %s %d %s later, giving your answer to 3 significant figures.' % (obj, t2, unit), [['B1', '%s °C' % sf(Ht)]]),
                 ('Find the time taken for the temperature of the %s to fall to %d °C, giving your answer to one decimal place.' % (obj, X),
                  [['M1', '%de^(-%gt) = %d'.replace('%d)', ')') % (A, B, X - R) if False else '%de^(-%gt) = %d' % (A, B, X - R)], ['M1', 't = ln(%d/%d)/%g' % (A, X - R, B)], ['A1', '%.1f %s' % (tx, unit)]]),
                 ('State, with a reason, the temperature of the %s predicted by the model in the long term, and give one limitation of the model.' % obj,
                  [['B1', 'e^(-%gt) → 0 so %s → %d °C (room temperature)' % (B, s, R)], ['B1', 'e.g. the room temperature may change, so the %s would not settle at exactly %d °C' % (obj, R)]])]
        out.append(item(RATE_S, 1640, q_, parts=parts, source='Spec 6.7 (behaviour for large t, limitations; set-up of 2023 P2 Q4)', tpl='mks_cool_ext',
                        expl='At t = 0 the temperature is %d + %d = %d °C. After %d %s it is %de^(-%g × %d) + %d = %s °C. %de^(-%gt) = %d gives t = ln(%d/%d)/%g = %.1f. As t grows e^(-%gt) → 0, so the temperature tends to %d °C, the room temperature in the model.' % (
                            A, R, H0, t2, unit, A, B, t2, R, sf(Ht), A, B, X - R, A, X - R, B, tx, B, R)))
    return out


# ---------------------------------------------------------------- spec 6.7: radioactive decay
def f_half():
    out = []
    for name, m0, h, unit, t2, p in [('carbon-11', 50, 20, 'minutes', 45, 10), ('iodine-131', 120, 8, 'days', 30, 5), ('a radioactive isotope', 200, 12, 'years', 30, 15),
                                      ('strontium-90', 80, 29, 'years', 50, 20), ('phosphorus-32', 40, 14, 'days', 40, 10), ('a sample of radon', 64, 4, 'days', 10, 20),
                                      ('cobalt-60', 150, 5, 'years', 12, 8), ('a medical tracer', 30, 6, 'hours', 15, 12)]:
        k = math.log(2) / h
        m2 = m0 * math.exp(-k * t2)
        tp = math.log(100 / p) / k
        if sf_edge(m2, 3): print('skip half', name); continue
        whole = math.ceil(tp)
        if whole - tp < 0.03: print('skip half t', name); continue
        unit1 = unit[:-1]
        q_ = ('A sample of %s has an initial mass of %d grams.\nThe mass, m grams, remaining t %s after the start is modelled by the equation\nm = %de^(-kt)\nwhere k is a positive constant.\n'
              'The half-life of %s is %d %s.') % (name, m0, unit, m0, name, h, unit)
        parts = [('Show that k = ln 2/%d' % h, [['M1', '%g = %de^(-%dk) or 1/2 = e^(-%dk)' % (m0 / 2, m0, h, h)], ['A1*', 'k = ln 2/%d with the ln step shown' % h]]),
                 ('Find the mass remaining after %d %s, giving your answer to 3 significant figures.' % (t2, unit), [['M1', '%de^(-%d ln 2/%d)' % (m0, t2, h)], ['A1', '%s grams' % sf(m2)]]),
                 ('Find, according to the model, the number of complete %s after which the mass remaining is first less than %d%% of the initial mass.' % (unit, p),
                  [['M1', 'e^(-kt) < %g' % (p / 100)], ['dM1', 't > ln(%g)/k = %.2f' % (100 / p, tp)], ['A1', '%d %s' % (whole, unit)]])]
        out.append(item(HALF, 1620, q_, parts=parts, source='Spec 6.7 (radioactive decay; layout of 2021 Nov P1 Q8)', tpl='mks_half',
                        expl='Half the mass remains after %d %s: 1/2 = e^(-%dk), so k = ln 2/%d. After %d %s, m = %de^(-%dk) = %s g. %d%% left means e^(-kt) = %g, so t = %d ln(%g)/ln 2 = %.2f; the first whole %s after that is %d.' % (
                            h, unit, h, h, t2, unit, m0, t2, sf(m2), p, p / 100, h, 100 / p, tp, unit1, whole)))
    return out


# ---------------------------------------------------------------- spec 6.7: continuous compound interest
def f_interest():
    out = []
    for P, r, n, dbl, n2 in [(5000, 4, 10, 12, 8), (2000, 3.5, 15, 10, 20), (8000, 5, 6, 15, 10), (1500, 2.8, 20, 18, 12),
                              (12000, 4.5, 8, 9, 5), (3000, 6, 5, 14, 15), (6000, 3, 12, 20, 25), (2500, 5.5, 7, 11, 9)]:
        Aval = P * math.exp(r / 100 * n)
        rr = math.log(2) / dbl * 100
        cont = P * math.exp(r / 100 * n2)
        ann = P * (1 + r / 100) ** n2
        if edge(Aval, 2) or edge(rr, 2) or edge(cont - ann, 2): print('skip int', P); continue
        q_ = ('An amount of money is invested in an account that pays interest compounded continuously.\nThe value, £V, of the investment t years after it is made is modelled by\nV = %se^(rt/100)\n'
              'where r is the interest rate as a percentage.') % num(P)
        parts = [('Given that r = %g, find the value of the investment after %d years.' % (r, n), [['M1', '%se^(%g × %d/100)' % (num(P), r, n)], ['A1', '£%s' % '{:.2f}'.format(Aval)]]),
                 ('Find the value of r, to 2 decimal places, for which the value of the investment doubles in exactly %d years.' % dbl,
                  [['M1', 'e^(%dr/100) = 2'], ['dM1', 'r = 100 ln 2/%d' % dbl], ['A1', 'r = %.2f' % rr]]),
                 ('A second account pays interest at %g%% per year, added once at the end of each year.\nFind the difference between the values of %s invested in each account for %d years, when r = %g in the first account.' % (r, '£' + num(P), n2, r),
                  [['M1', '%s × %g^%d for the second account' % (num(P), 1 + r / 100, n2)], ['M1', 'subtracts the two values'], ['A1', '£%s' % '{:.2f}'.format(cont - ann)]])]
        out.append(item(CMP, 1640, q_, parts=parts, source='Spec 6.7 (continuous compound interest; layout of 2021 Nov P1 Q8)', tpl='mks_interest',
                        expl='V = %se^(%g × %d/100) = £%s. Doubling needs e^(%dr/100) = 2, so r = 100 ln 2/%d = %.2f. After %d years the continuous account gives £%s and the annual account %s × %g^%d = £%s, a difference of £%s.' % (
                            num(P), r, n, '{:.2f}'.format(Aval), dbl, dbl, rr, n2, '{:.2f}'.format(cont), num(P), 1 + r / 100, n2, '{:.2f}'.format(ann), '{:.2f}'.format(cont - ann))))
    for it in out:
        it['parts'][1]['scheme'][0][1] = it['parts'][1]['scheme'][0][1].replace('%dr', re.search(r'exactly (\d+) years', it['parts'][1]['q']).group(1) + 'r')
    return out


# ---------------------------------------------------------------- spec 6.7: drug concentration, second dose
def f_drug():
    out = []
    for C0, T1, C1, t2, thr in [(10, 4, 5, 6, 2), (8, 3, 6, 5, 3), (12, 6, 4, 8, 3), (20, 5, 10, 7, 4), (15, 2, 12, 4, 5), (9, 4, 3, 6, 2), (16, 8, 8, 10, 5), (6, 3, 4, 5, 2)]:
        k = math.log(C0 / C1) / T1
        c2 = C0 * math.exp(-k * t2) + C0 * math.exp(-k * (t2 - T1))
        tth = math.log(C0 * (1 + math.exp(k * T1)) / thr) / k
        if tth <= t2 or sf_edge(c2, 3) or edge(tth, 1): print('skip drug', C0); continue
        g = math.gcd(C0, C1)
        kt = ('ln(%d/%d)/%d' % (C0 // g, C1 // g, T1)) if C0 % C1 else ('ln %d/%d' % (C0 // C1, T1))
        q_ = ('A patient is given a dose of a drug.\nThe concentration of the drug, C mg/l, in the patient\'s blood, t hours after the dose is given, is modelled by\nC = %de^(-kt)\nwhere k is a positive constant.\n'
              'Given that the concentration is %d mg/l exactly %d hours after the dose,') % (C0, C1, T1)
        parts = [('find the exact value of k.', [['M1', '%d = %de^(-%dk)' % (C1, C0, T1)], ['A1', 'k = %s' % kt]]),
                 ('A second, identical dose is given %d hours after the first.\nThe concentration t hours after the first dose, for t >= %d, is then modelled by\nC = %de^(-kt) + %de^(%dk - kt)\nFind the concentration %d hours after the first dose, giving your answer to 3 significant figures.' % (T1, T1, C0, C0, T1, t2),
                  [['M1', 'substitutes t = %d with their k' % t2], ['A1', '%s mg/l' % sf(c2)]]),
                 ('The patient needs another dose when the concentration first falls below %d mg/l.\nFind the time, after the first dose, when this happens, giving your answer to one decimal place.' % thr,
                  [['M1', 'writes C = %de^(-kt)(1 + e^(%dk))' % (C0, T1)], ['dM1', 'sets equal to %d and takes ln' % thr], ['A1', 't = %.1f hours' % tth]])]
        out.append(item(RATE_S, 1780, q_, parts=parts, source='Spec 6.7 (drug concentration decay; layout of 2021 Nov P1 Q8)', tpl='mks_drug',
                        expl='%d = %de^(-%dk) gives k = %s. At t = %d, C = %de^(-%dk) + %de^(-%dk) = %s mg/l. C = %de^(-kt)(1 + e^(%dk)) = %d gives t = ln(%d(1 + e^(%dk))/%d)/k = %.1f hours.' % (
                            C1, C0, T1, kt, t2, C0, t2, C0, t2 - T1, sf(c2), C0, T1, thr, C0, T1, thr, tth)))
    return out


# ---------------------------------------------------------------- spec 6.7: an improved model with a limit
def f_refine():
    out = []
    for ctx, sym, unit, P0, P1, t1, L, t2 in [('The number of deer in a forest', 'D', 'years', 200, 250, 2, 600, 10), ('The number of members of a sports club', 'M', 'years', 150, 210, 3, 400, 12),
                                               ('The number of seals in a colony', 'S', 'years', 80, 100, 1, 300, 15), ('The number of trees in a new woodland', 'N', 'years', 500, 650, 4, 1500, 20),
                                               ('The number of subscribers to a magazine', 'N', 'months', 1200, 1500, 2, 4000, 24), ('The number of birds on a nature reserve', 'B', 'years', 320, 400, 2, 900, 12),
                                               ('The number of goats on an island', 'G', 'years', 60, 75, 1, 180, 10), ('The number of customers of a new café', 'C', 'weeks', 90, 120, 2, 300, 20)]:
        k = math.log(P1 / P0) / t1
        e2 = P0 * math.exp(k * t2)
        c = math.log((L - P0) / (L - P1)) / t1
        r2 = L - (L - P0) * math.exp(-c * t2)
        if edge(k, 4) or edge(c, 4) or edge(e2, 0) or edge(r2, 0): print('skip refine', ctx); continue
        q_ = ('%s is being monitored.\nIn the first model, the number, %s, t %s after monitoring began is given by\n%s = %de^(kt)\nwhere k is a constant.\n'
              'Given that %s = %d when t = %d,') % (ctx, sym, unit, sym, P0, sym, P1, t1)
        parts = [('find the value of k, giving your answer to 4 significant figures.', [['M1', '%d = %de^(%dk)' % (P1, P0, t1)], ['A1', 'k = %s' % sf(k, 4)]]),
                 ('Use the first model to predict the value of %s when t = %d, and explain why this model is not suitable in the long term.' % (sym, t2),
                  [['B1', '%s = %d' % (sym, round(e2))], ['B1', 'e^(kt) grows without limit, but the number cannot keep increasing for ever (limited space, food or demand)']]),
                 ('In a second model,\n%s = %d - Be^(-ct)\nwhere B and c are positive constants.\nUsing the same two values of %s,\n(i) find the value of B,\n(ii) find the value of c to 4 significant figures,\n(iii) predict the value of %s when t = %d.' % (sym, L, sym, sym, t2),
                  [['B1', 'B = %d' % (L - P0)], ['M1', '%d = %d - %de^(-%dc)' % (P1, L, L - P0, t1)], ['A1', 'c = %s' % sf(c, 4)], ['A1', '%s = %d' % (sym, round(r2))]]),
                 ('State the long-term value of %s according to the second model.' % sym, [['B1', '%d' % L]])]
        out.append(item(CMP, 1760, q_, parts=parts, source='Spec 6.7 (limitations and refinements of exponential models; layout of 2021 Nov P1 Q8)', tpl='mks_refine',
                        expl='%d = %de^(%dk) gives k = ln(%g)/%d = %s. The first model predicts %d at t = %d and grows without limit. In the second, t = 0 gives B = %d - %d = %d; %d = %d - %de^(-%dc) gives c = %s and %d at t = %d. As t grows, e^(-ct) → 0 so the number tends to %d.' % (
                            P1, P0, t1, P1 / P0, t1, sf(k, 4), round(e2), t2, L, P0, L - P0, P1, L, L - P0, t1, sf(c, 4), round(r2), t2, L)))
    return out


FAMILIES = [f_rate, f_cool, f_cool_ext, f_half, f_interest, f_drug, f_refine]
TPL_RATE = {'mk166_rate': 1760, 'mk166_cool': 1620, 'mks_cool_ext': 1640, 'mks_half': 1620, 'mks_interest': 1640, 'mks_drug': 1780, 'mks_refine': 1760}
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
