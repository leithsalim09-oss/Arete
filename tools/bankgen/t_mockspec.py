"""Maths mock bank: spec-gap questions (17 Dec 2026, docs/maths-spec.md).
The 9MA0 spec lists some points that no held real paper has asked on these mock topics. These families cover them in
real Edexcel style (same part structure, wording and scheme habits as the nearest real question). Each is tagged
"Spec x.y" in "source", with the nearest real question named in the explanation. Every answer is checked with sympy."""
import math
from sympy import Rational as Q_, sqrt, symbols, solve, integrate, expand, simplify, pi, diff, nsimplify, factor
from core import Q, text_key
import svgfig
from t_mock184 import fr, co, poly_txt

x = symbols('x', real=True)
RATE = {}


def item(topic, sub, rate, q, parts=None, expl='', source='', diagram=None, tpl=''):
    def tidy(s_):
        import re
        s_ = s_.replace('**', '^').replace('*', ' ').replace('  ', ' ')
        return re.sub(r'(\d) ([xr])\b', r'\1\2', s_)
    parts = [(tidy(a), [[s_[0], tidy(s_[1])] for s_ in b]) for a, b in parts]
    it = Q(topic, sub, 'exam', tidy(q), parts=parts, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def rnd(v, d):
    v = float(v); f = abs(v) * 10 ** d
    assert abs(f - math.floor(f) - 0.5) > 0.02, ('boundary', v, d)
    return '%.*f' % (d, v)


# ---------------------------------------------------------------- Spec 2.7: y = a/(x + b) + c, asymptotes, intercepts, meets a line
def f_recip():
    out = []
    for a, b, c, p in [(4, -2, -1, -3), (-3, 2, 1, -1), (6, 1, -2, -2), (-6, 3, 3, -1), (8, -1, 3, 0)]:
        yx = a / (x + b) + c
        xint = Q_(-a, c) - b; yint = Q_(a, b) + c
        assert yx.subs(x, xint) == 0 and xint != 0 and yint != 0
        roots = sorted(solve(yx - (x + p), x), key=float)
        assert len(roots) == 2 and all(r_.is_rational for r_ in roots)
        eq = expand((x + p - c) * (x + b) - a)
        ytxt = 'y = %s/(x %s %d) %s %d' % (a, '+' if b > 0 else '-', abs(b), '+' if c > 0 else '-', abs(c))
        ltxt = 'y = x' + ('' if p == 0 else (' + %d' % p if p > 0 else ' - %d' % -p))
        q = 'The curve C has equation\n%s   x ≠ %d' % (ytxt, -b)
        parts = [('Sketch C, stating\n• the equations of the asymptotes\n• the coordinates of the points where C crosses the coordinate axes',
                  [['B1', 'correct shape: two branches in the correct quadrants relative to the asymptotes'],
                   ['B1', 'asymptote x = %d' % -b],
                   ['B1', 'asymptote y = %d' % c],
                   ['B1', 'crosses the axes at (%s, 0) and (0, %s)' % (fr(xint), fr(yint))]]),
                 ('Using algebra, find the x coordinates of the points where C meets the line with equation %s' % ltxt,
                  [['M1', 'sets %s = x %s and multiplies by (x %s %d)' % (ytxt[4:], ltxt[5:], '+' if b > 0 else '-', abs(b))],
                   ['dM1', 'forms and solves the 3TQ %s = 0' % poly_txt([(1, 'x^2'), (eq.coeff(x, 1), 'x'), (eq.coeff(x, 0), '')])],
                   ['A1', 'x = %s and x = %s' % (fr(roots[0]), fr(roots[1]))]])]
        out.append(item('1.2.6 Graphs of functions', 'Reciprocal graphs', 1620, q, parts=parts, source='Spec 2.7 (y = a/(x + b) + c)', tpl='mks_recip',
                        expl='The vertical asymptote is where the denominator is zero, x = %d; as x gets large the fraction tends to 0, so y = %d. Spec 2.7 lists these asymptotes; the nearest real question is 2019 P1 Q13 (a rational function with asymptotes).' % (-b, c)))
    return out


# ---------------------------------------------------------------- Spec 7.4: connected rates of change (no differential equation)
def f_rates():
    out = []
    r, t = symbols('r t', positive=True)
    V = [('sphere', 'A spherical balloon is being inflated.', 'volume', 'increasing', 40, 'cm^3', 5, 'cm'),
         ('sphere', 'A spherical snowball is melting.', 'volume', 'decreasing', 12, 'cm^3', 3, 'cm'),
         ('cube', 'A metal cube is being heated so that it expands.', 'volume', 'increasing', 3, 'cm^3', 6, 'cm'),
         ('circle', 'Oil leaking from a tanker forms a circular slick on the sea.', 'area', 'increasing', 50, 'm^2', 20, 'm'),
         ('cube', 'A block of ice in the shape of a cube is melting.', 'volume', 'decreasing', 9, 'cm^3', 3, 'cm')]
    for shape, ctx, qty, dirn, rate_, unit, rv, lu in V:
        sgn = 1 if dirn == 'increasing' else -1
        Vr = {'sphere': Q_(4, 3) * pi * r ** 3, 'cube': r ** 3, 'circle': pi * r ** 2}[shape]
        dVdr = diff(Vr, r)
        drdt = sgn * rate_ / dVdr
        k = simplify(drdt * {'sphere': r ** 2, 'cube': r ** 2, 'circle': r}[shape])
        var = 'x' if shape == 'cube' else 'r'
        powr = {'sphere': '%s^2' % var, 'cube': '%s^2' % var, 'circle': var}[shape]
        fq = Q_(rate_, {'sphere': 4, 'cube': 3, 'circle': 2}[shape])
        dn = ('' if fq.q == 1 else '%d' % fq.q) + ('pi ' if shape != 'cube' else '') + powr
        dn = dn.strip()
        shown = 'd%s/dt = %s%d/%s' % (var, '-' if sgn < 0 else '', fq.p, ('(%s)' % dn) if ' ' in dn or fq.q != 1 else dn)
        assert simplify(drdt - sgn * fq / ((pi if shape != 'cube' else 1) * r ** (1 if shape == 'circle' else 2))) == 0
        dr_now = float(drdt.subs(r, rv))
        S = {'sphere': 4 * pi * r ** 2, 'cube': 6 * r ** 2, 'circle': 2 * pi * r}[shape]
        dSdt = float((diff(S, r) * drdt).subs(r, rv))
        Sname = {'sphere': 'surface area', 'cube': 'surface area', 'circle': 'perimeter'}[shape]
        lens = {'sphere': 'radius r cm', 'cube': 'edge length x cm', 'circle': 'radius r m'}[shape]
        q = ('%s\nAt time t seconds the %s has %s and %s %s %s.\nThe %s is %s at a constant rate of %d %s per second.') % (
            ctx, 'slick' if shape == 'circle' else shape if shape != 'sphere' else 'balloon' if 'balloon' in ctx else 'snowball', lens,
            qty, 'A' if shape == 'circle' else 'V', unit, qty, dirn, rate_, unit)
        q = q.replace('has radius r cm and volume V cm^3', 'has radius r cm and volume V cm^3')
        parts = [('Show that\n%s' % shown,
                  [['M1', 'd%s/d%s = %s' % ('A' if shape == 'circle' else 'V', var, str(dVdr).replace('**', '^').replace('*', ' ').replace('r', var))],
                   ['M1', 'uses d%s/dt = (d%s/dt) ÷ (d%s/d%s) with d%s/dt = %s%d' % (var, 'A' if shape == 'circle' else 'V', 'A' if shape == 'circle' else 'V', var, 'A' if shape == 'circle' else 'V', '-' if sgn < 0 else '', rate_)],
                   ['A1*', '%s cso' % shown]]),
                 ('Find the rate at which the %s of the %s is changing at the instant when %s = %d%s' % (
                     Sname, 'slick' if shape == 'circle' else shape if shape != 'sphere' else 'balloon' if 'balloon' in ctx else 'snowball', var, rv, '.' if abs(abs(dSdt) - round(abs(dSdt))) < 1e-9 else ', giving your answer to 3 significant figures.'),
                  [['M1', 'd%s/dt = (d%s/d%s) × (d%s/dt) with d%s/d%s = %s' % ('P' if shape == 'circle' else 'S', 'P' if shape == 'circle' else 'S', var, var, 'P' if shape == 'circle' else 'S', var, str(diff(S, r)).replace('**', '^').replace('*', ' ').replace('r', var))],
                   ['dM1', 'substitutes %s = %d' % (var, rv)],
                   ['A1', '%s %s per second (%s)' % ((str(int(round(abs(dSdt)))) if abs(abs(dSdt) - round(abs(dSdt))) < 1e-9 else rnd(abs(dSdt), max(0, 2 - math.floor(math.log10(abs(dSdt)))))), unit.replace('^3', '^2').replace('^2', '') if shape == 'circle' else unit.replace('^3', '^2'), dirn)]])]
        out.append(item('1.7.3 Chain, product, quotient', 'Connected rates of change', 1700, q, parts=parts, source='Spec 7.4 (connected rates of change)', tpl='mks_rates',
                        expl='Chain rule: d%s/dt = (dV/dt) ÷ (dV/d%s). Then the rate for the %s is (d/d%s of it) × d%s/dt = %.4g at %s = %d. Spec 7.4 lists connected rates of change; on the real papers it is asked inside differential equation questions (2020 Nov P1 Q14(a), 2024 P1 Q14), which this mock leaves out, so this twins that part on its own.' % (
                            var, var, Sname, var, var, dSdt, var, rv)))
    return out


# ---------------------------------------------------------------- Spec 8.3: area between two curves
def f_twocurves():
    out = []
    for (p1, q1), (r1, s1) in [((4, 1), (-2, 1)), ((3, 5), (1, 1)), ((6, -2), (-4, 6)), ((1, 6), (3, 2)), ((5, 0), (-3, 0))]:
        f = -x ** 2 + p1 * x + q1; g = x ** 2 + r1 * x + s1
        xs = sorted(solve(f - g, x), key=float)
        assert len(xs) == 2 and all(v.is_integer for v in xs)
        a, b = xs
        area = integrate(f - g, (x, a, b))
        assert area > 0
        lo = min(float(min(f.subs(x, a), g.subs(x, a))), float(g.subs(x, -r1 / 2)), 0)
        hi = max(float(f.subs(x, Q_(p1, 2))), float(f.subs(x, a)), float(f.subs(x, b)), 0)
        span = b - a
        F = svgfig.Frame(float(min(a, 0)) - 0.3 * float(span), float(max(b, 0)) + 0.3 * float(span), lo - 0.25 * (hi - lo), hi + 0.25 * (hi - lo))
        F.shade([(float(a) + float(span) * i / 80, float(f.subs(x, a + span * Q_(i, 80)))) for i in range(81)] +
                [(float(a) + float(span) * i / 80, float(g.subs(x, a + span * Q_(i, 80)))) for i in range(80, -1, -1)])
        F.axes()
        x0, x1 = float(a) - 0.25 * float(span), float(b) + 0.25 * float(span)
        F.curve(lambda v: float(f.subs(x, v)), x0, x1); F.curve(lambda v: float(g.subs(x, v)), x0, x1)
        F.label(float(a + b) / 2, float((f + g).subs(x, (a + b) / 2)) / 2, 'R')
        ylo, yhi = lo - 0.25 * (hi - lo), hi + 0.25 * (hi - lo); H = yhi - ylo
        for h, nm in ((f, 'C1'), (g, 'C2')):
            for i in range(101):
                xv = x1 - (x1 - float(b)) * i / 100; yv = float(h.subs(x, xv))
                if ylo + 0.12 * H < yv < yhi - 0.1 * H and abs(yv) > 0.08 * H:
                    break
            F.label(xv, yv, nm, dx=10, dy=4, it=True, anchor='start')
        ftxt = poly_txt([(-1, 'x^2'), (p1, 'x'), (q1, '')]); gtxt = poly_txt([(1, 'x^2'), (r1, 'x'), (s1, '')])
        q = ('Figure 1 shows a sketch of the curves C1 and C2 with equations\nC1: y = %s\nC2: y = %s\nThe finite region R, shown shaded in Figure 1, is bounded by C1 and C2.') % (ftxt, gtxt)
        parts = [('Find the x coordinates of the points where C1 and C2 intersect.',
                  [['M1', 'sets %s = %s and solves the quadratic' % (ftxt, gtxt)],
                   ['A1', 'x = %s and x = %s' % (a, b)]]),
                 ('Use algebraic integration to find the exact area of R.',
                  [['M1', 'int (C1 - C2) dx = int (%s) dx (or the difference of two integrals)' % poly_txt([(-2, 'x^2'), (p1 - r1, 'x'), (q1 - s1, '')])],
                   ['A1', '%s' % poly_txt([(Q_(-2, 3), 'x^3'), (Q_(p1 - r1, 2), 'x^2'), (q1 - s1, 'x')])],
                   ['dM1', 'applies the limits %s and %s and subtracts' % (b, a)],
                   ['A1', '%s' % fr(area)]])]
        out.append(item('1.8.2 Definite integrals and areas', 'Area between two curves', 1650, q, parts=parts, source='Spec 8.3 (area between two curves)', diagram=F.svg(), tpl='mks_two_curves',
                        expl='Top curve minus bottom curve, integrated between the intersections: int_%s^%s (%s) dx = %s. Spec 8.3 names this case; the nearest real question is 2021 Nov P2 Q7 (curve and line).' % (
                            a, b, poly_txt([(-2, 'x^2'), (p1 - r1, 'x'), (q1 - s1, '')]), fr(area))))
    return out


# ---------------------------------------------------------------- Spec 2.11: reciprocal (inverse proportion) model
def f_inverse():
    out = []
    V = [('gas', 'The pressure, P kPa, of a fixed amount of gas in a container is inversely proportional to its volume, V cm^3, at a constant temperature.',
          'P', 'V', 1, 200, 150, 250, 118, 'the gas may turn to liquid at very high pressure, or the temperature may not stay constant; P becomes very large as V approaches 0'),
         ('light', 'The intensity, I lux, of light from a lamp is inversely proportional to the square of the distance, d metres, from the lamp.',
          'I', 'd', 2, 2, 450, 3, 210, 'the lamp is not a point source so the model fails very close to it; other light in the room is ignored'),
         ('workers', 'The time, T hours, taken to paint a fence is modelled as inversely proportional to the number of people, n, painting it.',
          'T', 'n', 1, 3, 8, 4, 7, 'people may get in each other\'s way, so adding people does not keep reducing the time; n must be a whole number'),
         ('sound', 'The intensity, I units, of sound from a speaker is inversely proportional to the square of the distance, d metres, from the speaker.',
          'I', 'd', 2, 4, 90, 6, 24, 'sound reflects off walls, and the speaker is not a point source'),
         ('gas2', 'The pressure, P kPa, of a fixed amount of gas in a syringe is inversely proportional to its volume, V cm^3, at a constant temperature.',
          'P', 'V', 1, 40, 105, 60, 72, 'the temperature may change as the gas is compressed; P becomes very large as V approaches 0')]
    for key, ctx, Y, X, n, x1, y1, x2, y2obs, lim in V:
        k = y1 * x1 ** n
        pred = Q_(k, x2 ** n)
        close = abs(float(pred) - y2obs) / y2obs < 0.05
        powtxt = X if n == 1 else '%s^2' % X
        q = ctx + '\nWhen %s = %d, %s = %d' % (X, x1, Y, y1)
        parts = [('Find an equation linking %s and %s.' % (Y, X),
                  [['M1', '%s = k/%s' % (Y, powtxt)],
                   ['A1', '%s = %d/%s' % (Y, k, powtxt)]]),
                 ('Find, according to the model, the value of %s when %s = %d' % (Y, X, x2),
                  [['B1ft', '%s = %s' % (Y, rnd(pred, 1) if pred.q != 1 else str(pred))]]),
                 ('In an experiment, %s = %d when %s = %d\nEvaluate the model in the light of this information.' % (Y, y2obs, X, x2),
                  [['M1', 'compares the model value %s with %d' % (rnd(pred, 1) if pred.q != 1 else str(pred), y2obs)],
                   ['A1', ('close, so the model is suitable' if close else 'not close, so the model is not suitable (or needs refining)')]]),
                 ('Give one limitation of the model.',
                  [['B1', 'e.g. %s' % lim]])]
        out.append(item('1.2.10 Functions in modelling', 'Inverse proportion models', 1600, q, parts=parts, source='Spec 2.11 (reciprocal model)', tpl='mks_inverse',
                        expl='"Inversely proportional to %s" means %s = k/%s. One data point gives k = %d. Then predict, compare with the measured value, and criticise. Spec 2.11 lists reciprocal models for inverse proportion; the part structure follows 2022 P1 Q5.' % (
                            powtxt, Y, powtxt, k)))
    return out


FAMILIES = [f_recip, f_rates, f_twocurves, f_inverse]
TPL_RATE = {'mks_recip': 1620, 'mks_rates': 1700, 'mks_two_curves': 1650, 'mks_inverse': 1600}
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
