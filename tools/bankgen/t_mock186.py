"""Maths mock bank: 1.8.6 Differential equations (23 Dec 2026).
Real questions twinned here (docs/pure-guide-evidence.md): 2018 P1 Q10 (roller coaster, dH/dt = H cos(bt)/c),
2019 P2 Q14 (given substitution, then a tree-height model), 2022 P2 Q14 (partial fractions, a delay and a limit),
2024 P2 Q12 (logistic cell model) and 2026 P1 Q14 (concentration, dx/dt = x(A - t)). The forming-led reals
(2018 P2 Q10, 2020 Nov P1 Q14, 2021 Nov P2 Q14, 2023 P2 Q11, 2024 P1 Q14, 2025 P2 Q10) are twinned whole in 1.7.5,
and 2024 P1 Q7 in 1.6.1.
Spec 8.8 / 8.9 fill: separable first order equations, general and particular solutions, "separation of variables may
require factorisation involving a common factor", and Newton's law of cooling solved and interpreted.
Every stated solution is put back into its differential equation at many points (central differences) and checked
against the initial condition; every number asked for is recomputed from the solution."""
import math
from core import Q, text_key

T = '1.8.6 Differential equations'
SEP, MOD = 'Separating variables', 'Modelling with differential equations'
RATE = {}
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_): return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def g(v, n=6):
    s = ('%.' + str(n) + 'f') % round(v, n)
    s = s.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def sig(v, n=3):
    s = '%.*g' % (n, v)
    if 'e' in s: s = '%d' % round(v)
    return s


def dnum(f, t, h=1e-6): return (f(t + h) - f(t - h)) / (2 * h)


def check_de(sol, rhs, ts, tol=1e-4):
    for t in ts:
        a, b = dnum(sol, t), rhs(t, sol(t))
        assert abs(a - b) < tol * max(1, abs(b)), (t, a, b)


def frac(a, b):
    from fractions import Fraction
    f = Fraction(a, b)
    return str(f.numerator) if f.denominator == 1 else '%d/%d' % (f.numerator, f.denominator)


def cf(f):
    """a coefficient in front of ln: '' for 1, '2 ' for 2, '(2/5) ' for 2/5"""
    if f == 1: return ''
    return ('%d ' % f.numerator) if f.denominator == 1 else '(%d/%d) ' % (f.numerator, f.denominator)


def fstr(a, b):
    from fractions import Fraction
    f = Fraction(str(a)) / Fraction(str(b))
    return frac(f.numerator, f.denominator)


def safe(v, places=1):
    """the value must not sit on a rounding boundary"""
    x = v * 10 ** places
    return abs(x - math.floor(x) - 0.5) > 0.03


# ---------------------------------------------------------------- 2018 P1 Q10: dH/dt = H cos(bt)/c, H(0) = H0
def f_coaster():
    out = []
    jobs = [(0.25, 40, 5, 'cos'), (0.5, 20, 4, 'cos'), (0.2, 25, 6, 'cos'), (0.25, 20, 3, 'cos'), (0.4, 50, 8, 'cos'), (0.5, 40, 10, 'cos'),
            (0.25, 40, 6, 'sin'), (0.5, 20, 5, 'sin'), (0.2, 50, 4, 'sin'), (0.4, 25, 7, 'sin')]
    for b, c, H0, fn in jobs:
        A_ = 1 / (b * c)
        if fn == 'cos':
            sol = lambda t: H0 * math.exp(A_ * math.sin(b * t))
            rhs = lambda t, H: H * math.cos(b * t) / c
            Hmax = H0 * math.exp(A_); Tsec = 5 * math.pi / (2 * b); ang = '5π/2'; form = '%de^(%s sin %st)' % (H0, g(A_), g(b))
            lnf = 'ln H = %s sin(%st) + c' % (g(A_), g(b))
        else:
            sol = lambda t: H0 * math.exp(A_ * (1 - math.cos(b * t)))
            rhs = lambda t, H: H * math.sin(b * t) / c
            Hmax = H0 * math.exp(2 * A_); Tsec = 3 * math.pi / b; ang = '3π'; form = '%de^(%s - %s cos %st)' % (H0, g(A_), g(A_), g(b))
            lnf = 'ln H = -%s cos(%st) + c' % (g(A_), g(b))
        check_de(sol, rhs, [0.3 * i for i in range(0, 100)])
        assert abs(sol(0) - H0) < 1e-12
        # numeric check of the second maximum
        ts = [i * 0.001 for i in range(0, int(Tsec * 1000 * 1.3))]
        hs = [sol(t) for t in ts]
        peaks = [ts[i] for i in range(1, len(ts) - 1) if hs[i] >= hs[i - 1] and hs[i] > hs[i + 1]]
        assert abs(peaks[1] - Tsec) < 0.01 if fn == 'cos' else abs(peaks[0] - math.pi / b) < 0.01 and abs(peaks[1] - Tsec) < 0.01
        if not safe(Tsec) or not safe(Hmax, 2): continue
        what = 'cos(%st)' % g(b) if fn == 'cos' else 'sin(%st)' % g(b)
        q_ = ('The height above ground, H metres, of a passenger on a roller coaster can be modelled by the differential equation\n'
              'dH/dt = H %s/%d\nwhere t is the time, in seconds, from the start of the ride.\nGiven that the passenger is %d m above the ground at the start of the ride,' % (what, c, H0))
        parts = [('show that\nH = %s' % form,
                  [['M1', 'separates: ∫ 1/H dH = ∫ %s/%d dt' % (what, c)], ['A1', lnf], ['M1', 'uses t = 0, H = %d to find c' % H0], ['dM1', 'makes H the subject using e'], ['A1*', 'H = %s' % form]]),
                 ('State the maximum height of the passenger above the ground.', [['B1', '%se^%s = awrt %s m' % (H0, g(A_ if fn == 'cos' else 2 * A_), g(Hmax, 2))]]),
                 ('The passenger reaches the maximum height, for the second time, T seconds after the start of the ride.\nFind the value of T.',
                  [['M1', '%st = %s' % (g(b), ang)], ['A1', 'T = %s = awrt %s' % (frac(int(round(5 / (2 * b) * 10 if fn == 'cos' else 3 / b * 10)), 10) + 'π' if False else ('%sπ' % g(5 / (2 * b) if fn == 'cos' else 3 / b)), g(Tsec, 1))]])]
        out.append(item(MOD, 1760, q_, parts=parts, source='2018 P1 Q10', tpl='mk186_coaster',
                        expl='Separating gives %s; H = %d at t = 0 gives H = %s. The exponent is greatest when %s = 1, so the maximum is %s m. %s for the second time when %st = %s, so T = %s s.' % (
                            lnf, H0, form, 'sin(%st)' % g(b) if fn == 'cos' else '1 - cos(%st) = 2, i.e. cos(%st)' % (g(b), g(b)) if False else ('sin(%st)' % g(b) if fn == 'cos' else '(1 - cos(%st))/2' % g(b)), g(Hmax, 2),
                            'This happens', g(b), ang, g(Tsec, 1))))
    return out


# ---------------------------------------------------------------- 2019 P2 Q14: u = a - √h, then dh/dt = t^p (a - √h)/c
def f_tree():
    out = []
    jobs = [(4, 0.25, 20, 1, 12), (5, 0.25, 25, 1, 20), (3, 0.5, 10, 1, 7), (6, 0.25, 30, 2, 30), (4, 0.5, 15, 2, 10),
            (5, 0.5, 20, 1, 16), (3, 0.25, 12, 0.5, 6), (6, 0.5, 25, 1, 25), (7, 0.25, 40, 2, 36), (4, 0.25, 16, 0.5, 9)]
    for a, pw, c, h0, h1 in jobs:
        assert h0 < h1 < a * a
        F = lambda h: -2 * a * math.log(a - math.sqrt(h)) - 2 * math.sqrt(h)
        # dF/dh = 1/(a - √h)
        for h in [0.3 + 0.1 * i for i in range(0, int((a * a - 0.5) * 10))]:
            if h < a * a - 0.2: assert abs(dnum(F, h) - 1 / (a - math.sqrt(h))) < 1e-5
        rhsI = F(h1) - F(h0)
        tt = ((pw + 1) * c * rhsI) ** (1 / (pw + 1))
        # check by integrating the DE numerically (RK4)
        hh, t, dt = h0, 0.0, tt / 20000
        f = lambda t, h: t ** pw * (a - math.sqrt(h)) / c
        for _ in range(20000):
            k1 = f(t, hh); k2 = f(t + dt / 2, hh + dt * k1 / 2); k3 = f(t + dt / 2, hh + dt * k2 / 2); k4 = f(t + dt, hh + dt * k3)
            hh += dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6; t += dt
        assert abs(hh - h1) < 1e-3, (hh, h1)
        if not safe(tt, 1 if tt < 100 else 0): continue
        ptxt = {0.25: '0.25', 0.5: '0.5'}[pw]
        pint = {0.25: 't^1.25/(1.25 × %d) = t^1.25/%s' % (c, g(1.25 * c)), 0.5: 't^1.5/(1.5 × %d) = t^1.5/%s' % (c, g(1.5 * c))}[pw]
        q_ = NC + '\n'
        parts = [('Use the substitution u = %d - √h to show that\n∫ 1/(%d - √h) dh = -%d ln|%d - √h| - 2√h + k\nwhere k is a constant.' % (a, a, 2 * a, a),
                  [['M1', 'h = (%d - u)^2, so dh = -2(%d - u) du' % (a, a)], ['M1', '∫ 1/(%d - √h) dh = ∫ -2(%d - u)/u du' % (a, a)], ['A1', '= ∫ (-%d/u + 2) du' % (2 * a)],
                   ['M1', 'integrates: -%d ln|u| + 2u' % (2 * a)], ['A1', '-%d ln|u| + 2u + c' % (2 * a)], ['A1*', 'substitutes u = %d - √h: -%d ln|%d - √h| - 2√h + k (the %d is absorbed into k)' % (a, 2 * a, a, 2 * a)]]),
                 ('A team of scientists is studying a species of tree.\nThe height, h metres, of a tree of this species is modelled by the differential equation\ndh/dt = t^%s(%d - √h)/%d   0 ≤ h < %d\nwhere t is the time, in years, after the tree was planted.\n'
                  'Find, according to the model, the range in heights of trees of this species.' % (ptxt, a, c, a * a),
                  [['M1', 'dh/dt > 0 while √h < %d, and dh/dt → 0 as √h → %d' % (a, a)], ['A1', '0 < h < %d' % (a * a)]]),
                 ('One of these trees is %s m high when it is first planted.\nThe model predicts that this tree will grow to a height of %s m.\nUse the model to find the time it takes this tree to grow to a height of %s m. Give your answer to 3 significant figures.' % (g(h0), g(h1), g(h1)),
                  [['B1', 'separates: ∫ 1/(%d - √h) dh = ∫ t^%s/%d dt' % (a, ptxt, c)], ['M1', 'integrates the right side: %s' % pint], ['M1', 'uses h = %s at t = 0 with the result of (a)' % g(h0)],
                   ['A1', 'correct constant: k = %s' % g(-F(h0), 4)], ['M1', 'substitutes h = %s' % g(h1)], ['dM1', 'makes t the subject: t^%s = %s' % (g(pw + 1), g((pw + 1) * c * rhsI, 4))], ['A1', 't = %s years' % sig(tt, 3)]])]
        out.append(item(MOD, 1940, q_.strip(), parts=parts, source='2019 P2 Q14', tpl='mk186_tree',
                        expl='(a) h = (%d - u)^2 gives dh = -2(%d - u) du, and the integrand splits into -%d/u + 2. (b) The rate is positive only while √h < %d, so 0 < h < %d. (c) [-%d ln(%d - √h) - 2√h] from %s to %s = %s, which equals t^%s/%s, so t = %s years.' % (
                            a, a, 2 * a, a, a * a, 2 * a, a, g(h0), g(h1), g(rhsI, 4), g(pw + 1), g((pw + 1) * c), sig(tt, 3))))
    return out


# ---------------------------------------------------------------- 2022 P2 Q14: dV/dt = cV/((at - b)(t + d)), a delay and a limit
def f_delay():
    out = []
    jobs = [(2, 1, 1, 1, 3, 2), (3, 1, 2, 1, 4, 1), (2, 1, 3, 1, 6, 2), (4, 1, 1, 1, 5, 1), (3, 2, 1, 1, 2, 2), (2, 1, 2, 2, 8, 3),
            (4, 3, 2, 1, 11, 3), (3, 1, 1, 2, 5, 3), (5, 2, 1, 1, 7, 1), (2, 3, 1, 1, 6, 3)]
    for a, b, d, mpow, Vt, Tg in jobs:
        c = mpow * (a * d + b)
        if Tg <= b / a: continue
        ratio = (a * Tg - b) / (Tg + d)
        K = Vt / ratio ** mpow
        from fractions import Fraction
        Kf = Fraction(Vt) / Fraction(a * Tg - b, Tg + d) ** mpow
        if Kf.denominator != 1: continue
        K = int(Kf)
        sol = lambda t: K * ((a * t - b) / (t + d)) ** mpow
        check_de(sol, lambda t, V: c * V / ((a * t - b) * (t + d)), [b / a + 0.2 + 0.1 * i for i in range(0, 60)])
        assert abs(sol(Tg) - Vt) < 1e-9
        P_, Q_ = Fraction(a * c, a * d + b), Fraction(-c, a * d + b)
        lim = K * a ** mpow
        delay = Fraction(b, a)
        dmin = delay * 60
        den = '(%st - %d)(t + %d)' % ('' if a == 1 else a, b, d)
        Vf = '%d(%s)/(t + %d)' % (K, '%st - %d' % ('' if a == 1 else a, b), d) if mpow == 1 else '%d((%st - %d)/(t + %d))^2' % (K, '' if a == 1 else a, b, d)
        q_ = ('The volume, V m^3, of water in a tank t hours after a tap starts to fill it is modelled by the differential equation\n'
              'dV/dt = %dV/(%s)   V ≥ 0, t ≥ k\nwhere k is a positive constant.' % (c, den))
        pf = '%s/(%st - %d) - %s/(t + %d)' % (frac(P_.numerator, P_.denominator), '' if a == 1 else a, b, frac(-Q_.numerator, Q_.denominator), d)
        parts = [('Express %d/(%s) in partial fractions.' % (c, den),
                  [['M1', '%d = A(t + %d) + B(%st - %d)' % (c, d, '' if a == 1 else a, b)], ['A1', 'A = %s, B = %s' % (frac(P_.numerator, P_.denominator), frac(Q_.numerator, Q_.denominator))], ['A1', pf]]),
                 ('Given that V = %d when t = %d, solve the differential equation to show that\nV = %s' % (Vt, Tg, Vf),
                  [['B1', 'separates: ∫ 1/V dV = ∫ %d/(%s) dt' % (c, den)], ['M1', 'integrates using the partial fractions: ln V = %sln(%st - %d) - %sln(t + %d) + c' % (cf(P_ / a), '' if a == 1 else a, b, cf(-Q_), d)],
                   ['A1', 'correct integration'], ['M1', 'uses V = %d, t = %d to find the constant' % (Vt, Tg)], ['A1*', 'V = %s' % Vf]]),
                 ('(i) Find the time, in minutes, it takes for water to start flowing into the tank.\n(ii) Find, according to the model, the maximum volume of water the tank can hold.',
                  [['B1', 'V = 0 when %st = %d: t = %s hours, which is %s minutes' % ('' if a == 1 else a, b, frac(delay.numerator, delay.denominator), g(float(dmin)))], ['B1', 'as t → ∞, V → %d m^3' % lim]])]
        out.append(item(MOD, 1920, q_, parts=parts, source='2022 P2 Q14', tpl='mk186_delay',
                        expl='Partial fractions: %s. Separating, ln V = ln((%st - %d)/(t + %d))%s + c, and V = %d at t = %d gives V = %s. V = 0 when t = %s hours (%s minutes). As t → ∞ the fraction tends to %d, so V → %d.' % (
                            pf, '' if a == 1 else a, b, d, '' if mpow == 1 else ' × 2', Vt, Tg, Vf, frac(delay.numerator, delay.denominator), g(float(dmin)), a, lim)))
    return out


# ---------------------------------------------------------------- 2024 P2 Q12: logistic dV/dt = V(L - V)/c
def f_logistic():
    out = []
    jobs = [(25, 10, 20, 24), (20, 8, 16, 19), (30, 15, 20, 28), (40, 20, 32, 38), (16, 4, 12, 15), (50, 25, 40, 48),
            (24, 12, 18, 23), (36, 18, 27, 35), (60, 30, 48, 57), (45, 15, 36, 43), (30, 10, 24, 29), (20, 5, 15, 18)]
    for L, c, V0, V1 in jobs:
        kr = L / c
        B_ = (L - V0) / V0
        sol = lambda t: L / (1 + B_ * math.exp(-kr * t))
        check_de(sol, lambda t, V: V * (L - V) / c, [0.05 * i for i in range(0, 60)])
        t1 = (c / L) * (math.log(V1 / (L - V1)) - math.log(V0 / (L - V0)))
        assert abs(sol(t1) - V1) < 1e-9
        mins = t1 * 60
        if not safe(mins, 0): continue
        from fractions import Fraction
        Bf = Fraction(L - V0, V0)
        if Bf.numerator != 1: continue
        # V = A/(B + e^(-kt)) with A = L/Bf, B = 1/Bf
        Af, B2 = Fraction(L) / Bf, 1 / Bf
        A_s = frac(Af.numerator, Af.denominator); B_s = frac(B2.numerator, B2.denominator)
        if B2.denominator != 1 and Bf.numerator != 1:
            # write it with integers: multiply through
            A_s = str(Af.numerator) if Af.denominator == 1 else A_s
        kt = g(kr)
        inside = Fraction(V1 * (L - V0), V0 * (L - V1))
        lnarg = frac(inside.numerator, inside.denominator)
        coef = frac(c, L)
        q_ = ('(a) parts' if False else 'The volume of a plant cell, V microlitres, at time t hours after it is placed in a solution is modelled by the differential equation\n'
              'dV/dt = V(%d - V)/%d\nGiven that the volume of the cell is initially %d microlitres,' % (L, c, V0))
        parts = [('Express 1/(V(%d - V)) in partial fractions.' % L,
                  [['M1', '1 = A(%d - V) + BV' % L], ['A1', '1/(%dV) + 1/(%d(%d - V))' % (L, L, L)]]),
                 ('Find, according to the model, the time taken, in minutes, for the volume of the cell to reach %d microlitres.' % V1,
                  [['M1', 'separates: ∫ %d/(V(%d - V)) dV = ∫ 1 dt' % (c, L)], ['A1ft', '(%s) ln V - (%s) ln(%d - V) = t + k' % (coef, coef, L)],
                   ['M1', 'uses t = 0, V = %d to find k' % V0], ['dM1', 'substitutes V = %d: t = (%s) ln(%s) hours' % (V1, coef, lnarg)], ['A1', '%d minutes' % round(mins)]]),
                 ('Show that\nV = A/(B + e^(-kt))\nwhere A, B and k are constants to be found.',
                  [['M1', 'ln(V/(%d - V)) = %st + ln(%s)' % (L, kt, frac(V0, L - V0))], ['M1', 'V/(%d - V) = %se^(%st) and makes V the subject' % (L, frac(V0, L - V0), kt)], ['A1', 'V = %s/(%s + e^(-%st))' % (A_s, B_s, kt)]]),
                 ('The model predicts that there is an upper limit, L microlitres, on the volume of the cell.\nFind the value of L, giving a reason for your answer.',
                  [['B1', 'as t → ∞, e^(-%st) → 0' % kt], ['B1', 'L = %s/%s = %d' % (A_s, B_s, L)]])]
        out.append(item(MOD, 1920, q_, parts=parts, source='2024 P2 Q12', tpl='mk186_logistic',
                        expl='1/(V(%d - V)) = 1/(%dV) + 1/(%d(%d - V)). Separating gives ln(V/(%d - V)) = %st + ln(%s). V = %d at t = (%s) ln(%s) hours = %d minutes (hours to minutes is the trap). Rearranging, V = %s/(%s + e^(-%st)), which tends to %d.' % (
                            L, L, L, L, L, kt, frac(V0, L - V0), V1, coef, lnarg, round(mins), A_s, B_s, kt, L)))
    return out


# ---------------------------------------------------------------- 2026 P1 Q14: dx/dt = x(A - t), two conditions
def f_lake():
    out = []
    jobs = [(0.3, 21, 4, 0.1), (0.5, 20, 3, 0.2), (0.2, 12, 4, 0.05), (0.4, 30, 5, 0.1), (0.6, 18, 3, 0.2), (0.25, 15, 4, 0.1),
            (0.5, 40, 4, 0.1), (0.8, 24, 3, 0.4), (0.3, 9, 2, 0.1), (0.2, 16, 5, 0.05)]
    for x0, x1, T1, x2 in jobs:
        A_ = (math.log(x1 / x0) + T1 * T1 / 2) / T1
        sol = lambda t: x0 * math.exp(A_ * t - t * t / 2)
        check_de(sol, lambda t, x: x * (A_ - t), [0.05 * i for i in range(0, 200)])
        assert abs(sol(T1) - x1) < 1e-9
        xmax = x0 * math.exp(A_ * A_ / 2)
        Tq = A_ + math.sqrt(A_ * A_ - 2 * math.log(x2 / x0))
        assert abs(sol(Tq) - x2) < 1e-9 and Tq > A_
        if not (safe(xmax / 10 ** math.floor(math.log10(xmax) - 2), 0) and safe(Tq, 2)): continue
        rat = x1 / x0
        rs = g(rat)
        Aexact = '%s + (ln %s)/%d' % (g(T1 / 2), rs, T1)
        q_ = ('The concentration of a chemical in a lake, x milligrams per litre, t years after the chemical first enters the lake is modelled by the differential equation\n'
              'dx/dt = x(A - t)\nwhere A is a positive constant.\nGiven that\n• x = %s when t = 0\n• x = %s when t = %d' % (g(x0), g(x1), T1))
        parts = [('solve the differential equation to show that\nx = %se^(At - t^2/2)\nand find the exact value of A.' % g(x0),
                  [['M1', 'separates: ∫ 1/x dx = ∫ (A - t) dt'], ['A1', 'ln x = At - t^2/2 + c'], ['M1', 'uses t = 0, x = %s: c = ln %s' % (g(x0), g(x0))],
                   ['dM1', 'uses t = %d, x = %s: ln %s = %dA - %s' % (T1, g(x1), rs, T1, g(T1 * T1 / 2))], ['A1', 'A = %s' % Aexact]]),
                 ('Use the model to find the maximum concentration of the chemical in the lake, giving your answer to 3 significant figures.',
                  [['M1', 'dx/dt = 0 when t = A'], ['dM1', 'x = %se^(A^2/2)' % g(x0)], ['A1', '%s mg per litre' % sig(xmax, 3)]]),
                 ('The chemical is considered safe once its concentration falls below %s milligrams per litre.\nFind, according to the model, the time T years after the chemical enters the lake when it first becomes safe, giving your answer to 3 significant figures.' % g(x2),
                  [['M1', 'sets %se^(At - t^2/2) = %s: t^2/2 - At + ln(%s) = 0' % (g(x0), g(x2), fstr(x2, x0))], ['dM1', 'solves the quadratic and takes the root after the maximum'], ['A1', 'T = %s' % sig(Tq, 3)]])]
        out.append(item(MOD, 1800, NC + '\n' + q_ if False else q_, parts=parts, source='2026 P1 Q14', tpl='mk186_lake',
                        expl='Separating: ln x = At - t^2/2 + c, with c = ln %s. The second condition gives %dA = ln %s + %s, so A = %s ≈ %s. The maximum is at t = A: x = %s. Solving %se^(At - t^2/2) = %s and taking the larger root gives T = %s years.' % (
                            g(x0), T1, rs, g(T1 * T1 / 2), Aexact, g(A_, 4), sig(xmax, 3), g(x0), g(x2), sig(Tq, 3))))
    return out


# ---------------------------------------------------------------- spec 8.8: particular solutions of separable equations
def f_sep():
    out = []
    jobs = []
    # dy/dx = x(ay + b): common factor
    for a, b, y0 in [(1, 3, 1), (2, 4, 1), (1, -2, 5), (3, 6, 0), (2, -1, 3), (1, 5, 2)]:
        Bc = a * y0 + b
        sol = (lambda a, b, Bc: lambda x: (Bc * math.exp(a * x * x / 2) - b) / a)(a, b, Bc)
        rhs = (lambda a, b: lambda x, y: a * x * y + b * x)(a, b)
        dex = '%sxy %s %sx' % ('' if a == 1 else a, '+' if b > 0 else '-', '' if abs(b) == 1 else abs(b))
        ex = 'x^2' if a == 2 else '%sx^2/2' % ('' if a == 1 else a)
        from fractions import Fraction
        Af, Bf = Fraction(Bc, a), Fraction(b, a)
        ans = 'y = %se^(%s) %s %s' % ('' if Af == 1 else (str(Af.numerator) if Af.denominator == 1 else '(%d/%d)' % (Af.numerator, Af.denominator)), ex, '-' if b > 0 else '+', frac(abs(Bf.numerator), Bf.denominator))
        ans = ans.replace('e^(1x^2)', 'e^(x^2)')
        jobs.append((1620, 'dy/dx = %s' % dex, 'y = %d when x = 0' % y0, 'y in terms of x', [
            ['M1', 'factorises: dy/dx = x(%s)' % ('%sy %s %d' % ('' if a == 1 else a, '+' if b > 0 else '-', abs(b)))],
            ['M1', 'separates: ∫ 1/(%sy %s %d) dy = ∫ x dx' % ('' if a == 1 else a, '+' if b > 0 else '-', abs(b))],
            ['A1', '%sln|%sy %s %d| = x^2/2 + c' % ('' if a == 1 else '(1/%d)' % a, '' if a == 1 else a, '+' if b > 0 else '-', abs(b))],
            ['M1', 'uses x = 0, y = %d to find c' % y0], ['A1', ans]], sol, rhs, 0, y0, [(-1.2 + 0.1 * i) for i in range(25)], 'factor'))
    # dy/dx = ky cos x
    for kk, y0 in [(2, 3), (3, 1), (1, 4), (4, 2)]:
        sol = (lambda kk, y0: lambda x: y0 * math.exp(kk * math.sin(x)))(kk, y0)
        rhs = (lambda kk: lambda x, y: kk * y * math.cos(x))(kk)
        ans = 'y = %se^(%ssin x)' % ('' if y0 == 1 else y0, '' if kk == 1 else '%d ' % kk)
        jobs.append((1620, 'dy/dx = %sy cos x' % ('' if kk == 1 else kk), 'y = %d when x = 0' % y0, 'y in terms of x', [
            ['M1', 'separates: ∫ 1/y dy = ∫ %scos x dx' % ('' if kk == 1 else kk)], ['A1', 'ln|y| = %ssin x + c' % ('' if kk == 1 else '%d ' % kk)],
            ['M1', 'uses x = 0, y = %d: c = ln %d' % (y0, y0)], ['A1', ans]], sol, rhs, 0, y0, [0.1 * i for i in range(-20, 30)], 'trig'))
    # dy/dx = e^(x - y)
    for y0 in (0, 1, 2):
        sol = (lambda y0: lambda x: math.log(math.exp(x) + math.exp(y0) - 1))(y0)
        rhs = lambda x, y: math.exp(x - y)
        C = 'e^%d - 1' % y0 if y0 > 1 else ('e - 1' if y0 == 1 else '0')
        ans = 'y = ln(e^x + %s)' % C if y0 else 'y = x'
        if y0 == 0: continue
        jobs.append((1660, 'dy/dx = e^(x - y)', 'y = %d when x = 0' % y0, 'y in terms of x', [
            ['M1', 'writes e^(x - y) = e^x e^(-y) and separates: ∫ e^y dy = ∫ e^x dx'], ['A1', 'e^y = e^x + c'], ['M1', 'uses x = 0, y = %d: c = %s' % (y0, C)], ['A1', ans]],
            sol, rhs, 0, y0, [0.1 * i for i in range(-10, 20)], 'exp'))
    # dy/dx = (x + a)/y, y > 0
    for a, y0 in [(2, 3), (1, 2), (3, 4), (4, 5)]:
        sol = (lambda a, y0: lambda x: math.sqrt(x * x + 2 * a * x + y0 * y0))(a, y0)
        rhs = lambda x, y, a=a: (x + a) / y
        ans = 'y = √(x^2 + %dx + %d)' % (2 * a, y0 * y0)
        jobs.append((1620, 'dy/dx = (x + %d)/y   y > 0' % a, 'y = %d when x = 0' % y0, 'y in terms of x', [
            ['M1', 'separates: ∫ y dy = ∫ (x + %d) dx' % a], ['A1', 'y^2/2 = x^2/2 + %dx + c' % a], ['M1', 'uses x = 0, y = %d: c = %s' % (y0, g(y0 * y0 / 2))], ['A1', ans]],
            sol, rhs, 0, y0, [0.1 * i for i in range(0, 30)], 'alg'))
    # dy/dx = y tan x, 0 ≤ x < π/2
    for y0 in (2, 3, 5):
        sol = (lambda y0: lambda x: y0 / math.cos(x))(y0)
        rhs = lambda x, y: y * math.tan(x)
        jobs.append((1680, 'dy/dx = y tan x   0 ≤ x < π/2', 'y = %d when x = 0' % y0, 'y in terms of x', [
            ['M1', 'separates: ∫ 1/y dy = ∫ tan x dx'], ['A1', 'ln|y| = ln|sec x| + c'], ['M1', 'uses x = 0, y = %d: c = ln %d' % (y0, y0)], ['A1', 'y = %d sec x' % y0]],
            sol, rhs, 0, y0, [0.05 * i for i in range(0, 28)], 'trig'))
    # dy/dx = ky/(x(x + a)), x > 0: partial fractions
    for a, kk, x0, y0 in [(2, 2, 2, 1), (1, 1, 1, 3), (3, 3, 1, 2), (4, 4, 4, 1), (1, 2, 1, 2)]:
        sol = (lambda a, kk, x0, y0: lambda x: y0 * ((x / (x + a)) / (x0 / (x0 + a))) ** (kk / a))(a, kk, x0, y0)
        rhs = lambda x, y, a=a, kk=kk: kk * y / (x * (x + a))
        from fractions import Fraction
        Cf = Fraction(y0) / (Fraction(x0, x0 + a)) ** (kk // a) if kk % a == 0 else None
        if Cf is None: continue
        pw = kk // a
        Cs = frac(Cf.numerator, Cf.denominator)
        ans = ('y = %sx/(x + %d)' % ('' if Cs == '1' else Cs, a)) if pw == 1 else ('y = %s(x/(x + %d))^%d' % ('' if Cs == '1' else Cs, a, pw))
        jobs.append((1720, 'dy/dx = %sy/(x(x + %d))   x > 0, y > 0' % ('' if kk == 1 else kk, a), 'y = %d when x = %d' % (y0, x0), 'y in terms of x', [
            ['M1', 'separates: ∫ 1/y dy = ∫ %d/(x(x + %d)) dx' % (kk, a)], ['M1', 'partial fractions: %d/(x(x + %d)) = %s/x - %s/(x + %d)' % (kk, a, frac(kk, a), frac(kk, a), a)],
            ['A1', 'ln y = %s(ln x - ln(x + %d)) + c' % ('' if pw == 1 else pw, a)], ['M1', 'uses x = %d, y = %d to find c' % (x0, y0)], ['A1', ans]],
            sol, rhs, x0, y0, [0.3 + 0.1 * i for i in range(30)], 'pf'))
    # dy/dx = x√y, y > 0
    for y0 in (1, 4, 9):
        r0 = math.sqrt(y0)
        sol = (lambda r0: lambda x: (x * x / 4 + r0) ** 2)(r0)
        rhs = lambda x, y: x * math.sqrt(y)
        ans = 'y = (x^2/4 + %d)^2' % r0 if True else ''
        jobs.append((1640, 'dy/dx = x√y   y > 0', 'y = %d when x = 0' % y0, 'y in terms of x', [
            ['M1', 'separates: ∫ y^(-1/2) dy = ∫ x dx'], ['A1', '2√y = x^2/2 + c'], ['M1', 'uses x = 0, y = %d: c = %d' % (y0, 2 * r0)], ['A1', ans]],
            sol, rhs, 0, y0, [0.1 * i for i in range(0, 30)], 'alg'))
    for rate, de, ic, form_, sch, sol, rhs, xa, ya, xs, kind in jobs:
        check_de(sol, rhs, xs)
        assert abs(sol(xa) - ya) < 1e-9
        q_ = 'Given that %s, solve the differential equation\n%s\ngiving your answer as %s.' % (ic, de, form_)
        tpl = {1620: 'mk186_sep', 1640: 'mk186_sep', 1660: 'mk186_sepx', 1680: 'mk186_sepx', 1720: 'mk186_seppf'}[rate]
        rr = {'mk186_sep': 1620, 'mk186_sepx': 1660, 'mk186_seppf': 1720}[tpl]
        out.append(item(SEP, rr, q_, scheme=sch, source='Spec 8.8 (separable differential equations; layout of 2018 P1 Q10(a))', tpl=tpl,
                        expl='Separate the variables, integrate both sides with one constant, use the condition, then make y the subject: %s.' % sch[-1][1]))
    return out


# ---------------------------------------------------------------- spec 8.8 / 8.9: Newton's law of cooling, solved and interpreted
def f_cool():
    out = []
    jobs = [(20, 90, 5, 70, 40), (18, 80, 10, 60, 30), (15, 95, 4, 75, 35), (22, 100, 6, 82, 40), (20, 85, 8, 59, 30), (16, 76, 5, 56, 26), (25, 95, 3, 81, 45), (20, 70, 10, 45, 25)]
    for room, th0, T1, th1, th2 in jobs:
        kk = math.log((th0 - room) / (th1 - room)) / T1
        sol = lambda t: room + (th0 - room) * math.exp(-kk * t)
        check_de(sol, lambda t, th: -kk * (th - room), [0.5 * i for i in range(0, 100)])
        assert abs(sol(T1) - th1) < 1e-9
        t2 = math.log((th0 - room) / (th2 - room)) / kk
        assert abs(sol(t2) - th2) < 1e-9
        if not safe(t2, 1): continue
        from fractions import Fraction
        rf = Fraction(th0 - room, th1 - room)
        q_ = ('A hot drink is poured and left to cool in a room where the temperature is a constant %d °C.\nThe temperature of the drink t minutes after it is poured is θ °C.\n'
              'The temperature of the drink is modelled by the differential equation\ndθ/dt = -k(θ - %d)\nwhere k is a positive constant.\nGiven that the drink is %d °C when it is poured,' % (room, room, th0))
        parts = [('solve the differential equation to show that\nθ = %d + %de^(-kt)' % (room, th0 - room),
                  [['M1', 'separates: ∫ 1/(θ - %d) dθ = ∫ -k dt' % room], ['A1', 'ln|θ - %d| = -kt + c' % room], ['M1', 'uses t = 0, θ = %d: c = ln %d' % (th0, th0 - room)], ['A1*', 'θ = %d + %de^(-kt)' % (room, th0 - room)]]),
                 ('Given also that the temperature of the drink is %d °C after %d minutes, find the exact value of k.' % (th1, T1),
                  [['M1', '%d = %d + %de^(-%dk)' % (th1, room, th0 - room, T1)], ['A1', 'k = (1/%d) ln(%s)' % (T1, frac(rf.numerator, rf.denominator))]]),
                 ('Find, according to the model, the time taken for the drink to cool to %d °C, giving your answer to one decimal place.' % th2,
                  [['M1', '%d = %d + %de^(-kt), so t = ln(%s)/k' % (th2, room, th0 - room, frac(th0 - room, th2 - room))], ['A1', '%s minutes' % g(round(t2, 1), 1)]]),
                 ('Explain, with reference to the model, why the temperature of the drink never falls below %d °C.' % room,
                  [['B1', 'e^(-kt) > 0 for all t, so θ > %d; θ → %d as t → ∞ (the room temperature)' % (room, room)]])]
        out.append(item(MOD, 1680, q_, parts=parts, source='Spec 8.8/8.9 (solving and interpreting; layout of 2024 P1 Q7)', tpl='mk186_cool',
                        expl='Separating: ln(θ - %d) = -kt + ln %d, so θ = %d + %de^(-kt). θ = %d at t = %d gives k = (1/%d) ln(%s) ≈ %s. Setting θ = %d gives t = %s minutes. The exponential is always positive, so θ stays above %d.' % (
                            room, th0 - room, room, th0 - room, th1, T1, T1, frac(rf.numerator, rf.denominator), g(kk, 4), th2, g(round(t2, 1), 1), room)))
    return out


FAMILIES = [f_coaster, f_tree, f_delay, f_logistic, f_lake, f_sep, f_cool]
TPL_RATE = {'mk186_coaster': 1760, 'mk186_tree': 1940, 'mk186_delay': 1920, 'mk186_logistic': 1920, 'mk186_lake': 1800, 'mk186_sep': 1620, 'mk186_sepx': 1660,
            'mk186_seppf': 1720, 'mk186_cool': 1680}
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
