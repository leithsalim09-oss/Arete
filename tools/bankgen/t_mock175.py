"""Maths mock bank: 1.7.5 Constructing differential equations (23 Dec 2026).
Real questions twinned here (docs/pure-guide-evidence.md): 2018 P2 Q10 (dissolving mint, no DE printed), 2020 Nov P1 Q14
(deflating balloon, connected rates), 2021 Nov P2 Q14 (tank with inflow and a leak, h), 2023 P2 Q11 (cuboid tank,
inversely proportional to √h), 2024 P1 Q14 (growing balloon, inversely proportional to √r) and 2025 P2 Q10 (container
with inflow and outflow, V). In each the marks for forming the equation come first, then it is solved and interpreted,
so the whole question lives here; the solving-led reals (2018 P1 Q10, 2019 P2 Q14, 2022 P2 Q14, 2024 P2 Q12,
2026 P1 Q14) are twinned in 1.8.6. 2020 Nov P1 Q8 and 2024 P1 Q7 are twinned in 1.6.1.
Spec 7.6 fill: "construct simple differential equations in pure mathematics and in context (contexts may include
kinematics, population growth and modelling the relationship between price and demand)", in the short forming parts of
the reals: write the equation with a constant, find the constant from a given rate, then use it.
Every model is checked numerically: the stated solution is put back into the differential equation at many points and
must match the given conditions, and every answer is recomputed from the solution."""
import math
from core import Q, text_key
import svgfig

T = '1.7.5 Constructing differential equations'
FORM, CONN, MOD = 'Forming differential equations', 'Connected rates in differential equations', 'Modelling with differential equations'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    def tidy(s_): return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def g(v, n=6):
    v = round(v, n)
    s = ('%.' + str(n) + 'f') % v
    s = s.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


def sf(v, n=3): return '%s' % float('%.*g' % (n, v)) if abs(v) < 1e15 else str(v)


def sig(v, n=3):
    s = '%.*g' % (n, v)
    if 'e' in s: s = '%d' % round(v)
    if '.' in s or len(s.replace('-', '')) >= n: return s
    return s


def frs(a, b):
    from fractions import Fraction
    f = Fraction(a, b)
    return str(f.numerator) if f.denominator == 1 else '%d/%d' % (f.numerator, f.denominator)


def dnum(f, t, h=1e-6): return (f(t + h) - f(t - h)) / (2 * h)


def check_de(sol, rhs, ts):
    for t in ts:
        a, b = dnum(sol, t), rhs(t, sol(t))
        assert abs(a - b) < 1e-4 * max(1, abs(b)), (t, a, b)


def mins_secs(tm):
    s = int(round(tm * 60))
    return '%d minutes %d seconds' % (s // 60, s % 60)


# ---------------------------------------------------------------- 2018 P2 Q10: dissolving sphere, rate inversely proportional to r^p
def f_mint():
    out = []
    jobs = [(5, 3, 4, 2), (6, 4, 5, 2), (4, 3, 2, 2), (8, 6, 10, 2), (5, 4, 3, 2), (10, 8, 12, 2), (6, 5, 3, 1), (9, 6, 7, 1), (4, 2, 3, 1), (7, 5, 6, 1), (3, 2, 2, 2), (12, 9, 15, 1)]
    for R0, R1, Tm, pw in jobs:
        e = pw + 1
        c = (R0 ** e - R1 ** e) / Tm
        sol = lambda t: (R0 ** e - c * t) ** (1 / e)
        kk = c / e
        check_de(sol, lambda t, r: -kk / r ** pw, [0.1 * i for i in range(1, int(Tm * 10))])
        assert abs(sol(Tm) - R1) < 1e-9
        tend = R0 ** e / c
        if abs(tend * 60 - round(tend * 60)) > 0.4: continue
        word = 'the square of its radius' if pw == 2 else 'its radius'
        ctxt = g(c, 4)
        rel = 'r^%d = %d - %st' % (e, R0 ** e, ctxt)
        if abs(c * 1000 - round(c * 1000)) > 1e-6:
            # keep the exact fraction form
            rel = 'r^%d = %d - (%d/%d)t' % (e, R0 ** e, R0 ** e - R1 ** e, Tm)
            ctxt = '%d/%d' % (R0 ** e - R1 ** e, Tm)
        q_ = ('A spherical mint of radius %d mm is placed in the mouth and sucked.\n%d minutes later, the radius of the mint is %d mm.\n'
              'In a model, the rate of decrease of the radius of the mint is inversely proportional to %s.\n'
              'Using this model and the information given,' % (R0, Tm, R1, word))
        parts = [('find an equation linking the radius of the mint and the time.\n(You should define the variables that you use.)',
                  [['B1', 'r mm is the radius and t minutes the time after it is placed in the mouth: dr/dt = -k/r%s' % ('^2' if pw == 2 else '')],
                   ['M1', 'separates and integrates: ∫ r%s dr = ∫ -k dt' % ('^2' if pw == 2 else '')], ['A1', 'r^%d/%d = -kt + c' % (e, e)],
                   ['M1', 'uses t = 0, r = %d and t = %d, r = %d to find both constants' % (R0, Tm, R1)], ['A1', rel]]),
                 ('Hence find the time taken for the mint to completely dissolve. Give your answer in minutes and seconds to the nearest second.',
                  [['M1', 'sets r = 0: t = %d ÷ %s' % (R0 ** e, ctxt)], ['A1', '%s' % mins_secs(tend)]]),
                 ('Suggest a limitation of the model.',
                  [['B1', 'e.g. the mint will not stay a sphere as it dissolves, or the rate depends on how hard it is sucked']])]
        out.append(item(MOD, 1760, q_, parts=parts, source='2018 P2 Q10', tpl='mk175_mint',
                        expl='dr/dt = -k/r%s separates to r^%d/%d = -kt + c. At t = 0, r^%d = %d; at t = %d, r^%d = %d, so %s. It dissolves when r = 0, at t = %s minutes, which is %s.' % (
                            '^2' if pw == 2 else '', e, e, e, R0 ** e, Tm, e, R1 ** e, rel, g(tend, 4), mins_secs(tend))))
    return out


# ---------------------------------------------------------------- 2020 Nov P1 Q14: volume decreasing at a constant rate, dr/dt = -k/r^2
def f_deflate():
    out = []
    jobs = [('spherical balloon', 'radius', 'r', 40, 20, 5, 'cm', 'seconds', 's'), ('spherical balloon', 'radius', 'r', 30, 15, 4, 'cm', 'seconds', 's'),
            ('spherical snowball', 'radius', 'r', 12, 6, 14, 'cm', 'hours', 'h'), ('spherical balloon', 'radius', 'r', 20, 10, 7, 'cm', 'seconds', 's'),
            ('spherical snowball', 'radius', 'r', 10, 5, 21, 'cm', 'hours', 'h'), ('cube of ice', 'edge length', 'x', 6, 3, 35, 'cm', 'minutes', 'min'),
            ('cube of ice', 'edge length', 'x', 8, 4, 28, 'cm', 'minutes', 'min'), ('spherical balloon', 'radius', 'r', 25, 20, 3, 'cm', 'seconds', 's'),
            ('cube of ice', 'edge length', 'x', 10, 5, 14, 'cm', 'minutes', 'min'), ('spherical snowball', 'radius', 'r', 15, 10, 19, 'cm', 'hours', 'h')]
    for shape, what, v, R0, R1, Tm, un, tu, tsh in jobs:
        dif = R0 ** 3 - R1 ** 3
        Tm = min((d for d in range(2, 40) if dif % d == 0), key=lambda d: abs(d - Tm))
        c = dif // Tm
        sol = lambda t: (R0 ** 3 - c * t) ** (1 / 3)
        check_de(sol, lambda t, r: -(c / 3) / r ** 2, [Tm * i / 50 for i in range(1, 50)])
        tend = R0 ** 3 / c
        from fractions import Fraction
        tf = Fraction(R0 ** 3, c)
        tt = str(tf) if tf.denominator != 1 else str(tf.numerator)
        Vf = '(4/3)π%s^3' % v if 'sphere' in shape or 'spherical' in shape else '%s^3' % v
        dVd = '4π%s^2' % v if 'spherical' in shape else '3%s^2' % v
        kk = 'k = λ/(4π)' if 'spherical' in shape else 'k = λ/3'
        q_ = ('A %s is %s. In a simple model, the volume of the %s is decreasing at a constant rate.\nThe %s of the %s is %s %s at time t %s.' % (
            shape, 'deflating' if 'balloon' in shape else 'melting', shape.split()[-1], what, shape.split()[-1], v, un, tu))
        parts = [('Show that\nd%s/dt = -k/%s^2\nwhere k is a positive constant.' % (v, v),
                  [['M1', 'V = %s, so dV/d%s = %s' % (Vf, v, dVd)], ['M1', 'dV/dt = -λ and d%s/dt = (dV/dt) ÷ (dV/d%s) = -λ/(%s)' % (v, v, dVd)], ['A1*', 'd%s/dt = -k/%s^2 with %s' % (v, v, kk)]]),
                 ('Given that\n• the initial %s of the %s is %d %s\n• the %s of the %s %d %s later is %d %s\n• the volume continues to decrease at a constant rate until the %s is empty\n'
                  'solve the differential equation to find a complete equation linking %s and t.' % (what, shape.split()[-1], R0, un, what, shape.split()[-1], Tm, tu, R1, un, shape.split()[-1] if 'balloon' in shape else '%s has melted' % shape.split()[-1], v),
                  [['M1', 'separates: ∫ %s^2 d%s = ∫ -k dt' % (v, v)], ['A1', '%s^3/3 = -kt + c' % v], ['M1', 'uses t = 0, %s = %d: c = %s' % (v, R0, frs(R0 ** 3, 3))],
                   ['dM1', 'uses t = %d, %s = %d to find k: k = %s' % (Tm, v, R1, frs(c, 3))], ['A1', '%s^3 = %d - %dt' % (v, R0 ** 3, c)]]),
                 ('Find the limitation on the values of t for which the equation in part (b) is valid.',
                  [['M1', 'sets %s = 0: t = %d/%d' % (v, R0 ** 3, c)], ['A1', '0 ≤ t ≤ %s' % tt]])]
        q_ = q_.replace('%s is empty' % shape.split()[-1] + ' has melted', 'it has melted')
        parts[1] = (parts[1][0].replace('until the snowball has melted is empty', 'until it has melted'), parts[1][1])
        out.append(item(CONN, 1740, q_, parts=parts, source='2020 Nov P1 Q14', tpl='mk175_deflate',
                        expl='Constant rate: dV/dt = -λ. With dV/d%s = %s the chain rule gives d%s/dt = -k/%s^2. Separating gives %s^3 = -3kt + %d, and %s = %d at t = %d gives %s^3 = %d - %dt. It is valid until %s = 0, at t = %s.' % (
                            v, dVd, v, v, v, R0 ** 3, v, R1, Tm, v, R0 ** 3, c, v, tt)))
    return out


# ---------------------------------------------------------------- 2021 Nov P2 Q14: tank, constant inflow, leak proportional to h
def f_tank_h():
    out = []
    jobs = [(0.48, 0.1, 24, 2, 5), (0.6, 0.15, 30, 1, 4.5), (0.36, 0.08, 18, 1.5, 5), (0.5, 0.125, 20, 1, 4.5), (0.3, 0.075, 15, 0.5, 4.5),
            (0.72, 0.2, 36, 1, 4), (0.4, 0.1, 16, 1, 4.5), (0.54, 0.12, 27, 2, 5), (0.45, 0.1, 25, 1.5, 5)]
    from fractions import Fraction
    for qin, lk, Ar, h0, Hmax in jobs:
        Fq, Fl, FA = Fraction(str(qin)), Fraction(str(lk)), Fraction(Ar)
        # A dh/dt = qin - lk h  -> multiply to integers: N dh/dt = a - b h
        mult = 1
        while True:
            a_, b_, n_ = Fq * mult / Fraction(1), Fl * mult, FA * mult
            if a_.denominator == 1 and b_.denominator == 1 and n_.denominator == 1: break
            mult += 1
        a_, b_, n_ = int(a_), int(b_), int(n_)
        from math import gcd
        gg = gcd(gcd(a_, b_), n_); a_, b_, n_ = a_ // gg, b_ // gg, n_ // gg
        L = a_ / b_
        if not (h0 < L < Hmax): continue
        kr = b_ / n_
        sol = lambda t: L - (L - h0) * math.exp(-kr * t)
        check_de(sol, lambda t, h: (qin - lk * h) / Ar, [10 * i for i in range(0, 60)])
        kfr = Fraction(b_, n_)
        kt = 't/%d' % kfr.denominator if kfr.numerator == 1 else '%st' % g(float(kfr), 6) if len(g(float(kfr), 6)) < 7 else '%dt/%d' % (kfr.numerator, kfr.denominator)
        q_ = ('Water flows at a constant rate into a large tank.\nThe tank is a cuboid, with all sides of negligible thickness.\nThe base of the tank is horizontal and has area %d m^2.\n'
              'Water flows into the tank at a constant rate of %s m^3 min^-1\nAt time t minutes, the depth of water in the tank is h metres.\nWater leaks from a hole in the base of the tank at a rate of %sh m^3 min^-1' % (Ar, g(qin), g(lk)))
        parts = [('Show that\n%d dh/dt = %d - %dh' % (n_, a_, b_),
                  [['B1', 'V = %dh, so dV/dt = %d dh/dt' % (Ar, Ar)], ['B1', 'dV/dt = %s - %sh' % (g(qin), g(lk))], ['M1', '%d dh/dt = %s - %sh' % (Ar, g(qin), g(lk))], ['A1*', 'multiplies by %d: %d dh/dt = %d - %dh' % (n_ // Ar if n_ % Ar == 0 else 0, n_, a_, b_) if n_ % Ar == 0 else 'rearranges to %d dh/dt = %d - %dh' % (n_, a_, b_)]]),
                 ('Given that the depth of water in the tank is %s metres when t = 0, solve the differential equation to show that\nh = %s - %se^(-%s)' % (g(h0), g(L), g(L - h0), kt),
                  [['M1', 'separates: ∫ %d/(%d - %dh) dh = ∫ 1 dt' % (n_, a_, b_)], ['A1', '-(%d/%d) ln|%d - %dh| = t + c' % (n_, b_, a_, b_)], ['M1', 'uses t = 0, h = %s to find c' % g(h0)],
                   ['A1', 'correct equation with c, e.g. -(%d/%d) ln|%d - %dh| = t - (%d/%d) ln %s' % (n_, b_, a_, b_, n_, b_, g(a_ - b_ * h0))], ['A1*', 'h = %s - %se^(-%s)' % (g(L), g(L - h0), kt)]]),
                 ('The tank is %s m tall. Explain why, according to the model, the tank will never become full.' % g(Hmax),
                  [['M1', 'as t → ∞, e^(-%s) → 0 so h → %s' % (kt, g(L))], ['A1', 'h is always less than %s, which is less than %s, so the tank never fills' % (g(L), g(Hmax))]])]
        out.append(item(MOD, 1900, q_, parts=parts, source='2021 Nov P2 Q14', tpl='mk175_tank_h',
                        expl='Volume = %dh, so dV/dt = %d dh/dt = %s - %sh, which scales to %d dh/dt = %d - %dh. Separating and using h(0) = %s gives h = %s - %se^(-%s). The exponential term only shrinks, so h stays below %s m < %s m.' % (
                            Ar, Ar, g(qin), g(lk), n_, a_, b_, g(h0), g(L), g(L - h0), kt, g(L), g(Hmax))))
    return out


# ---------------------------------------------------------------- 2025 P2 Q10: container, inflow and outflow proportional to V
def f_tank_v():
    out = []
    jobs = [(0.45, 0.3, 0.25, 2), (0.6, 0.4, 0.5, 2), (0.36, 0.2, 0.3, 1.5), (0.8, 0.5, 0.4, 2), (0.24, 0.2, 0.2, 1), (0.9, 0.6, 1, 2), (0.5, 0.4, 0.25, 1),
            (0.7, 0.35, 0.5, 2.5), (0.28, 0.4, 0.1, 1), (1.2, 0.5, 1, 3)]
    from fractions import Fraction
    from math import gcd
    for qin, kv, V0, cap in jobs:
        Fq, Fk = Fraction(str(qin)), Fraction(str(kv))
        mult = 1
        while (Fq * mult).denominator != 1 or (Fk * mult).denominator != 1: mult += 1
        a_, b_ = int(Fq * mult), int(Fk * mult)
        gg = gcd(gcd(a_, b_), mult); a_, b_, n_ = a_ // gg, b_ // gg, mult // gg
        if n_ == 1: continue
        P_ = qin / kv; Qv = P_ - V0
        if not (V0 < P_) or Qv <= 0: continue
        sol = lambda t: P_ - Qv * math.exp(-kv * t)
        check_de(sol, lambda t, V: qin - kv * V, [0.5 * i for i in range(0, 60)])
        full = P_ >= cap
        q_ = ('A container is being filled with water.\nThe volume of water in the container is V m^3 at time t hours after it starts to be filled.\nIn a model,\n'
              '• water flows into the container at a constant rate of %s m^3 per hour\n• water leaks out of the container at a rate proportional to the volume of water in it, %sV m^3 per hour' % (g(qin), g(kv)))
        parts = [('Show that\n%d dV/dt = %d - %dV' % (n_, a_, b_),
                  [['M1', 'dV/dt = %s - %sV' % (g(qin), g(kv))], ['A1*', 'multiplies by %d: %d dV/dt = %d - %dV' % (n_, n_, a_, b_)]]),
                 ('Given that the container initially holds %s m^3 of water, solve the differential equation to show that\nV = P - Qe^(-kt)\nwhere P, Q and k are positive constants to be found.' % g(V0),
                  [['B1', 'separates: ∫ %d/(%d - %dV) dV = ∫ 1 dt' % (n_, a_, b_)], ['M1', '-(%d/%d) ln|%d - %dV| = t + c' % (n_, b_, a_, b_)], ['A1', 'correct integration'],
                   ['dM1', 'uses t = 0, V = %s and makes V the subject' % g(V0)], ['A1', 'V = %s - %se^(-%st)' % (g(P_), '' if Qv == 1 else g(Qv), g(kv))]]),
                 ('The capacity of the container is %s m^3\nDetermine, according to the model, whether the container will ever become full, giving a reason for your answer.' % g(cap),
                  [['M1', 'as t → ∞, V → %s' % g(P_)], ['A1ft', ('%s < %s, so the container never becomes full' % (g(P_), g(cap))) if not full else ('%s > %s, so the container does become full, at t = %s hours' % (g(P_), g(cap), g(-math.log((P_ - cap) / Qv) / kv, 3)))]])]
        out.append(item(MOD, 1780, q_, parts=parts, source='2025 P2 Q10', tpl='mk175_tank_v',
                        expl='Rate in minus rate out: dV/dt = %s - %sV, scaled by %d. Separating and using V(0) = %s gives V = %s - %se^(-%st), so P = %s, Q = %s, k = %s. In the long term V → %s, %s the capacity %s.' % (
                            g(qin), g(kv), n_, g(V0), g(P_), g(Qv), g(kv), g(P_), g(Qv), g(kv), g(P_), 'below' if not full else 'above', g(cap))))
    return out


# ---------------------------------------------------------------- 2023 P2 Q11: cuboid tank, dV/dt inversely proportional to √h
def fig_cuboid(L, W, H):
    F = svgfig.Frame(-0.5, L + W * 0.6 + 1.5, -0.8, H + W * 0.45 + 0.8, W=320, H=220)
    o = F.out
    dx, dy = W * 0.6, W * 0.45
    pts = [(0, 0), (L, 0), (L, H), (0, H)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]): F.line(x0, y0, x1, y1)
    F.line(0, H, dx, H + dy); F.line(L, H, L + dx, H + dy); F.line(dx, H + dy, L + dx, H + dy)
    F.line(L, 0, L + dx, dy); F.line(L + dx, dy, L + dx, H + dy)
    F.label(L / 2, -0.65, '%s m' % g(L), False)
    F.label(L + dx / 2 + 0.5, dy / 2 - 0.1, '%s m' % g(W), False, anchor='start')
    F.label(-0.15, H / 2, '%s m' % g(H), False, anchor='end')
    o.append(svgfig._t(F.W - 6, 16, 'Diagram not drawn to scale.', False, anchor='end'))
    return F.svg()


def f_cuboid():
    out = []
    jobs = [(20, 10, 5, 1.2, 1.8, 8), (16, 10, 4, 1.1, 1.5, 6), (25, 12, 6, 1.3, 2.1, 10), (20, 8, 5, 0.9, 1.6, 9), (18, 10, 4, 0.8, 1.4, 7),
            (24, 15, 6, 1.5, 2.0, 5), (30, 10, 5, 1.0, 1.7, 12), (15, 12, 4, 1.2, 1.6, 4)]
    for L, W, H, s0, s1, Tm in jobs:
        h0, h1 = s0 * s0, s1 * s1
        A_ = (s1 ** 3 - s0 ** 3) / Tm; B_ = s0 ** 3
        sol = lambda t: (A_ * t + B_) ** (2 / 3)
        lam = A_ * 2 / 3
        check_de(sol, lambda t, h: lam / math.sqrt(h), [Tm * i / 20 for i in range(0, 40)])
        tfill = (H ** 1.5 - B_) / A_
        assert tfill > Tm
        base = L * W
        q_ = ('Figure 1 shows a tank in the shape of a cuboid.\nThe base of the tank is %d m by %d m.\nThe height of the tank is %d m.\nAt time t minutes after water started flowing into the tank the height of the water is h m and the volume of water in the tank is V m^3\n'
              'In a model,\n• the sides of the tank have negligible thickness\n• the rate of change of V is inversely proportional to the square root of h' % (L, W, H))
        parts = [('Show that\ndh/dt = λ/√h\nwhere λ is a constant.',
                  [['B1', 'V = %dh, so dV/dt = %d dh/dt' % (base, base)], ['M1', 'dV/dt = k/√h, so %d dh/dt = k/√h' % base], ['A1*', 'dh/dt = λ/√h with λ = k/%d' % base]]),
                 ('Given that\n• when the tank was empty it took %d minutes... ' % 0 if False else
                  'Given that\n• initially the height of the water in the tank was %s m\n• %d minutes later, the height of the water in the tank was %s m\nuse the model to find an equation, in terms of h and t, of the form\nh^(3/2) = At + B\nwhere A and B are constants to be found.' % (g(h0), Tm, g(h1)),
                  [['M1', 'separates: ∫ √h dh = ∫ λ dt'], ['A1', '(2/3)h^(3/2) = λt + c'], ['dM1', 'uses t = 0, h = %s: B = %s^(3/2) = %s' % (g(h0), g(h0), g(B_, 4))],
                   ['ddM1', 'uses t = %d, h = %s: %s = %dA + %s' % (Tm, g(h1), g(s1 ** 3, 4), Tm, g(B_, 4))], ['A1', 'h^(3/2) = %st + %s' % (g(A_, 4), g(B_, 4))]]),
                 ('Hence find the time taken, from when water started flowing into the tank, for the tank to be completely full.',
                  [['M1', 'sets h = %d: t = (%d^(3/2) - %s)/%s' % (H, H, g(B_, 4), g(A_, 4))], ['A1', 'awrt %s minutes' % sig(tfill, 3)]])]
        out.append(item(MOD, 1900, q_, parts=parts, source='2023 P2 Q11', tpl='mk175_cuboid', diagram=fig_cuboid(L, W, H),
                        expl='V = %dh and dV/dt = k/√h give dh/dt = λ/√h. Separating: (2/3)h^(3/2) = λt + c, so h^(3/2) = At + B. h = %s at t = 0 gives B = %s; h = %s at t = %d gives A = %s. Full when h = %d: t = %s minutes.' % (
                            base, g(h0), g(B_, 4), g(h1), Tm, g(A_, 4), H, sig(tfill, 3))))
    return out


# ---------------------------------------------------------------- 2024 P1 Q14: growing balloon, dr/dt inversely proportional to r^p
def f_grow():
    out = []
    jobs = [(10, 16, 0.9, 0.5, 20), (5, 9, 1.2, 0.5, 15), (4, 25, 0.4, 0.5, 12), (6, 4, 1.5, 0.5, 20), (8, 16, 0.5, 0.5, 30),
            (10, 20, 0.6, 1, 25), (4, 10, 1.5, 1, 12), (5, 8, 2.5, 1, 15), (3, 6, 2, 2, 10), (6, 5, 1.2, 2, 20)]
    for T1, R1, D, pw, Tq in jobs:
        kk = D * R1 ** pw
        e = pw + 1
        cst = R1 ** e - e * kk * T1
        if cst <= 0: continue
        sol = lambda t: (e * kk * t + cst) ** (1 / e)
        check_de(sol, lambda t, r: kk / r ** pw, [T1 / 2 + 0.5 * i for i in range(0, 80)])
        rq = sol(Tq)
        mm = rq * 10
        if abs(mm - math.floor(mm) - 0.5) < 0.05: continue
        prop = {0.5: 'the square root of the radius', 1: 'the radius', 2: 'the square of the radius'}[pw]
        rr = {0.5: '√r', 1: 'r', 2: 'r^2'}[pw]
        etxt = {0.5: '3/2', 1: '2', 2: '3'}[pw]
        lhs = {0.5: 'r^(3/2)', 1: 'r^2', 2: 'r^3'}[pw]
        ecoef = e * kk
        intl = {0.5: '(2/3)r^(3/2)', 1: 'r^2/2', 2: 'r^3/3'}[pw]
        q_ = ('A spherical balloon is being inflated.\nIn a model,\n• the balloon is modelled as a sphere\n• the rate of increase of the radius of the balloon is inversely proportional to %s\n'
              'At time t seconds, the radius of the balloon is r cm.' % prop)
        parts = [('Write down a differential equation to model this situation.', [['B1', 'dr/dt = k/%s' % rr]]),
                 ('Given that, at time t = %d,\n• the radius of the balloon is %s cm\n• the radius of the balloon is increasing at %s cm per second\nshow that\n%s = %st + %s' % (T1, g(R1), g(D), lhs, g(ecoef, 4), g(cst, 4)),
                  [['M1', 'uses dr/dt = %s and r = %s: k = %s' % (g(D), g(R1), g(kk, 4))], ['M1', 'separates and integrates: ∫ %s dr = ∫ k dt' % rr.replace('√r', '√r').replace('r^2', 'r^2') if pw != 0.5 else 'separates and integrates: ∫ √r dr = ∫ k dt'],
                   ['A1', '%s = kt + c' % intl], ['dM1', 'uses t = %d, r = %s to find c' % (T1, g(R1))], ['A1*', '%s = %st + %s' % (lhs, g(ecoef, 4), g(cst, 4))]]),
                 ('Find, according to the model, the radius of the balloon at time t = %d, giving your answer to the nearest millimetre.' % Tq,
                  [['M1', '%s = %s × %d + %s' % (lhs, g(ecoef, 4), Tq, g(cst, 4))], ['A1', 'r = %.1f cm' % rq]]),
                 ('Suggest a limitation of the model.', [['B1', 'e.g. the radius cannot keep increasing forever: the balloon will burst']])]
        out.append(item(MOD, 1760, q_, parts=parts, source='2024 P1 Q14', tpl='mk175_grow',
                        expl='dr/dt = k/%s with dr/dt = %s at r = %s gives k = %s. Separating gives %s = kt + c, and r = %s at t = %d fixes c, so %s = %st + %s. At t = %d, r = %.1f cm. The model lets r grow without limit, which a real balloon cannot.' % (
                            rr, g(D), g(R1), g(kk, 4), intl, g(R1), T1, lhs, g(ecoef, 4), g(cst, 4), Tq, rq)))
    return out


# ---------------------------------------------------------------- spec 7.6 fill: forming a differential equation and finding the constant
def f_form():
    out = []
    # (stem, (a) question, (a) answer, data sentence, k working, k value, (c) question, (c) M1, (c) A1, check)
    jobs = []
    # Newton's law of cooling
    for th0, room, rate in [(80, 20, 3), (90, 18, 4.5), (75, 15, 2.4), (100, 22, 3.9), (65, 20, 1.8), (85, 25, 2.4)]:
        k_ = rate / (th0 - room)
        th2 = (th0 + room) / 2 + 5
        r2 = k_ * (th2 - room)
        jobs.append(('A cup of tea is left to cool in a room where the temperature is a constant %d °C.\nThe temperature of the tea is θ °C, t minutes after it is poured.\nIn a model, the rate of decrease of the temperature of the tea is proportional to the difference between the temperature of the tea and the temperature of the room.' % room,
                     'Write down a differential equation, in terms of θ, t and a positive constant k, to model this situation.', 'dθ/dt = -k(θ - %d)' % room,
                     'When the temperature of the tea is %d °C, it is falling at a rate of %s °C per minute.\nFind the value of k.' % (th0, g(rate)), '%s = k(%d - %d)' % (g(rate), th0, room), g(k_, 4),
                     'Find, according to the model, the rate at which the temperature of the tea is falling when the temperature is %s °C.' % g(th2), '%s × (%s - %d)' % (g(k_, 4), g(th2), room), '%s °C per minute' % g(r2, 4)))
    # population: births proportional to P, fixed number removed
    for P0, rem, rate in [(2000, 150, 90), (5000, 300, 100), (1200, 90, 90), (800, 60, 100), (3000, 240, 60)]:
        k_ = (rate + rem) / P0
        P2 = P0 * 2
        r2 = k_ * P2 - rem
        jobs.append(('A population of fish in a lake is P at time t years.\nIn a model,\n• fish are born at a rate proportional to the size of the population\n• fish are caught at a constant rate of %d per year' % rem,
                     'Write down a differential equation, in terms of P, t and a positive constant k, to model this situation.', 'dP/dt = kP - %d' % rem,
                     'When the population is %d, it is increasing at a rate of %d fish per year.\nFind the value of k.' % (P0, rate), '%d = %dk - %d' % (rate, P0, rem), g(k_, 4),
                     'Find, according to the model, the size of the population at which it would stay constant.', 'dP/dt = 0: %sP = %d' % (g(k_, 4), rem), 'P = %s' % g(rem / k_, 2)))
    # price and demand
    for p0, D0, rate in [(5, 2000, 800), (4, 3000, 1125), (10, 1200, 300), (8, 5000, 1500), (6, 1800, 900)]:
        k_ = rate * p0 / D0
        jobs.append(('The demand, D thousand units, for a product depends on its price, £p.\nIn a model, the rate of decrease of D with respect to p is proportional to D and inversely proportional to p.',
                     'Write down a differential equation, in terms of D, p and a positive constant k, to model this situation.', 'dD/dp = -kD/p',
                     'When the price is £%d, the demand is %d thousand units and is decreasing at a rate of %d thousand units per £1 increase in price.\nFind the value of k.' % (p0, D0, rate), '%d = k × %d/%d' % (rate, D0, p0), g(k_, 4),
                     'Find, according to the model, the rate of decrease of demand with respect to price when the price is £%d and the demand is %d thousand units.' % (p0 * 2, D0 // 2), '%s × %d/%d' % (g(k_, 4), D0 // 2, p0 * 2), '%s thousand units per £1' % g(k_ * (D0 / 2) / (p0 * 2), 4)))
    # kinematics: resistance proportional to v^2
    for v0, dec in [(20, 4), (30, 3.6), (25, 5), (40, 6.4), (15, 1.8)]:
        k_ = dec / v0 ** 2
        v2 = v0 / 2
        jobs.append(('A boat is moving in a straight line with its engine switched off.\nAt time t seconds, the speed of the boat is v m s^-1\nIn a model, the boat decelerates at a rate proportional to the square of its speed.',
                     'Write down a differential equation, in terms of v, t and a positive constant k, to model this situation.', 'dv/dt = -kv^2',
                     'When the speed of the boat is %d m s^-1, its deceleration is %s m s^-2\nFind the value of k.' % (v0, g(dec)), '%s = k × %d^2' % (g(dec), v0), g(k_, 6),
                     'Find, according to the model, the deceleration of the boat when its speed is %s m s^-1' % g(v2), '%s × %s^2' % (g(k_, 6), g(v2)), '%s m s^-2' % g(k_ * v2 * v2, 4)))
    # pure: gradient proportional to the product of x and y
    for x0, y0, gr in [(1, 2, 6), (2, 3, 18), (1, 4, 10), (2, 5, 30), (3, 2, 6)]:
        k_ = gr / (x0 * y0)
        jobs.append(('A curve C passes through the point (%d, %d).\nAt every point (x, y) on C, the gradient of C is proportional to the product of x and y.' % (x0, y0),
                     'Write down a differential equation, in terms of x, y and a constant k, to model this situation.', 'dy/dx = kxy',
                     'The gradient of C at (%d, %d) is %d\nFind the value of k.' % (x0, y0, gr), '%d = k × %d × %d' % (gr, x0, y0), g(k_, 4),
                     'Hence find an equation of the curve C in the form y = f(x).', 'separates: ln|y| = %sx^2/2 + c, uses (%d, %d)' % (g(k_, 4), x0, y0), 'y = %se^(%sx^2 - %s)' % ('' if y0 == 1 else y0, g(k_ / 2, 4), g(k_ / 2 * x0 * x0, 4))))
    for stem, qa, aa, qb, wb, kb, qc, wc, ac in jobs:
        sub = FORM
        parts = [(qa, [['B1', aa]]), (qb, [['M1', wb], ['A1', 'k = %s' % kb]]), (qc, [['M1', wc], ['A1', ac]])]
        rate = 1640 if 'curve C' not in stem else 1680
        out.append(item(sub, rate, stem, parts=parts, source='Spec 7.6 (constructing differential equations; layout of 2024 P1 Q14(a) and 2020 Nov P1 Q8)', tpl='mk175_form' if rate == 1640 else 'mk175_formc',
                        expl='"Proportional to" means a constant k times it, with a minus sign for a decrease: %s. The given rate fixes k = %s. Then %s.' % (aa, kb, ac)))
    # checks for the pure curve family
    for x0, y0, gr in [(1, 2, 6), (2, 3, 18), (1, 4, 10), (2, 5, 30), (3, 2, 6)]:
        k_ = gr / (x0 * y0)
        sol = lambda x: y0 * math.exp(k_ / 2 * (x * x - x0 * x0))
        check_de(sol, lambda x, y: k_ * x * y, [x0 + 0.05 * i for i in range(-10, 10)])
    return out


FAMILIES = [f_mint, f_deflate, f_tank_h, f_tank_v, f_cuboid, f_grow, f_form]
TPL_RATE = {'mk175_mint': 1760, 'mk175_deflate': 1740, 'mk175_tank_h': 1900, 'mk175_tank_v': 1780, 'mk175_cuboid': 1900, 'mk175_grow': 1760, 'mk175_form': 1640, 'mk175_formc': 1680}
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
