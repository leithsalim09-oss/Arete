"""Maths mock bank: spec coverage fill for the live mock topics (22 Dec 2026, docs/maths-spec-coverage.md).
Leith's rule: twins are not about copying every past question, the bank must cover the WHOLE 9MA0 spec in true
Edexcel style. The coverage map found these spec points thin or missing on the live mock topics. Each family follows
the part structure, wording and scheme habits of the nearest real question (named in the explanation) and is tagged
"Spec x.y (...)" in source. B, A and A* only. Every answer is computed and checked with sympy."""
import math
import re
from sympy import (Rational as Q_, sqrt, symbols, solve, integrate, expand, simplify, pi, diff, nsimplify, factor, sec, csc, cot,
                   sin, cos, tan, log, exp, Poly, real_roots, atan, asin, acos, degree, div, cancel, S)
from core import Q, text_key
import svgfig
from t_mock184 import fr, co, poly_txt
from t_mockspec import item, rnd

x, t, h = symbols('x t h', real=True)
RATE = {}
_item = item


def _fix(s_):
    s_ = re.sub(r'√(\d+)([a-zA-Z(])', r'√\1 \2', s_)
    return s_


def item(*a, **k):
    it = _item(*a, **k)
    def walk(o):
        if isinstance(o, str): return _fix(o)
        if isinstance(o, list): return [walk(v) for v in o]
        if isinstance(o, dict): return {kk: (walk(vv) if kk not in ('diagram', 'tpl', 'source') else vv) for kk, vv in o.items()}
        return o
    return walk(it)


def sgnum(v, first=False):
    """'+ 3' / '- 3' (or '3' / '-3' first)"""
    v = nsimplify(v)
    if first: return fr(v)
    return ('- %s' % fr(-v)) if v < 0 else ('+ %s' % fr(v))


def lin(a, b, var='x'):
    return poly_txt([(a, var), (b, '')])


def E(e):
    """exact sympy number as exam text: 12*sqrt(3) -> 12√3, pi/3 -> pi/3"""
    import re
    s_ = str(nsimplify(e)).replace('**', '^')
    s_ = re.sub(r'sqrt\((\d+)\)', r'√\1', s_)
    s_ = s_.replace('*pi', 'pi').replace('*', '')
    return s_


def pline(m, x0, y0):
    """'y - 4 = -(1/2)(x - 3)', 'y + 2 = 5(x + 1)'"""
    m = nsimplify(m)
    ms = fr(m)
    ms = ('-(%s)' % ms[1:] if ms.startswith('-') else '(%s)' % ms) if '/' in ms else ms
    return '%s = %s%s' % ('y' if y0 == 0 else 'y %s' % sgnum(-y0), ms, 'x' if x0 == 0 else '(x %s)' % sgnum(-x0))


def sf3(v):
    v = float(v)
    d = max(0, 2 - math.floor(math.log10(abs(v))))
    return rnd(v, d)


# ---------------------------------------------------------------- Spec 2.7: y = a/x^2 (+ c), asymptotes, intersections give the number of roots
def f_recip_sq():
    out = []
    # a/x^2 + c meets y = m x + b ; the cubic m x^3 + (b - c) x^2 - a = 0
    for a, c, m, b in [(4, 0, 1, 0), (3, 0, -2, 1), (2, 1, 1, 3), (5, -2, -1, 0), (6, 0, 2, -1), (8, -1, 1, 1), (3, 2, -1, -2), (1, -3, 2, 4)]:
        yx = a / x ** 2 + c
        sg = 1 if m > 0 else -1
        cub = expand(sg * (m * x ** 3 + (b - c) * x ** 2 - a))
        n_real = len([r_ for r_ in real_roots(Poly(cub, x)) if r_ != 0])
        nr = len(set(float(r_) for r_ in real_roots(Poly(cub, x))))
        assert n_real == nr
        ytxt = 'y = %d/x^2%s' % (a, '' if c == 0 else (' + %d' % c if c > 0 else ' - %d' % -c))
        ltxt = 'y = ' + poly_txt([(m, 'x'), (b, '')])
        parts = [('Sketch C, stating the equations of any asymptotes%s.' % (
                      '' if c >= 0 else ' and the coordinates of any points where C crosses the x-axis'),
                  [['B1', 'two branches, one each side of the y-axis, both above %s and symmetrical in the y-axis' % ('the x-axis' if c == 0 else 'y = %d' % c)],
                   ['B1', 'asymptotes x = 0 and y = %d' % c]] +
                  ([['B1', 'crosses the x-axis at (±%s, 0)' % (str(sqrt(Q_(a, -c))).replace('sqrt', '√'))]] if c < 0 else [])),
                 ('On the same diagram, sketch the line l with equation %s' % ltxt,
                  [['B1', 'a straight line with gradient %s and y-intercept %s' % (fr(m), fr(b))]]),
                 ('Show that the x coordinates of the points where C meets l satisfy the equation\n%s = 0' % poly_txt(
                     [(sg * m, 'x^3'), (sg * (b - c), 'x^2'), (0, 'x'), (-sg * a, '')]),
                  [['M1', 'sets %s = %s and multiplies through by x^2' % (ytxt[4:], ltxt[4:])],
                   ['A1*', '%s = 0 cso' % poly_txt([(sg * m, 'x^3'), (sg * (b - c), 'x^2'), (-sg * a, '')])]]),
                 ('Hence state, with a reason, the number of real roots of this equation.',
                  [['B1ft', '%d, as C and l meet %s on the sketch' % (n_real, {1: 'once', 2: 'twice', 3: 'three times'}[n_real])]])]
        if c < 0: parts[0][1][0][1] = parts[0][1][0][1].replace('both above y = %d' % c, 'both approaching y = %d from above' % c)
        out.append(item('1.2.6 Graphs of functions', 'Reciprocal graphs', 1640, 'The curve C has equation\n%s   x ≠ 0' % ytxt, parts=parts,
                        source='Spec 2.7 (y = a/x^2, number of roots from a sketch)', tpl='mks2_recip_sq',
                        expl='y = %d/x^2 is always positive, so both branches sit above the x-axis%s, with x = 0 as an asymptote. Clearing x^2 turns the intersection into a cubic, and the sketch shows it has %d real root%s. Spec 2.7 asks for y = a/x^2 and its asymptotes and for solving equations by intersections; the structure follows 2018 P2 Q4 (sketch, then deduce the number of real solutions).' % (
                            a, '' if c == 0 else ' (then shifted to y = %d)' % c, n_real, '' if n_real == 1 else 's')))
    return out


# ---------------------------------------------------------------- Spec 7.4: derivatives of sec, cosec, cot, then a tangent
def f_sec_deriv():
    out = []
    V = [('sec', 'sec x tan x', 3, 2, pi / 8), ('cosec', '-cosec x cot x', 2, 1, pi / 6), ('cot', '-cosec^2 x', 4, 3, pi / 4),
         ('sec', 'sec x tan x', 2, 2, pi / 6), ('cosec', '-cosec x cot x', 4, 2, pi / 12), ('cot', '-cosec^2 x', 2, 2, pi / 6),
         ('sec', 'sec x tan x', 5, 1, pi / 4), ('cosec', '-cosec x cot x', 3, 3, pi / 9)]
    for fn, d_txt, A_, k, x0 in V:
        F = {'sec': sec, 'cosec': csc, 'cot': cot}[fn]
        base = {'sec': '1/cos x', 'cosec': '1/sin x', 'cot': 'cos x/sin x'}[fn]
        assert simplify(diff(F(x), x) - {'sec': sec(x) * tan(x), 'cosec': -csc(x) * cot(x), 'cot': -csc(x) ** 2}[fn]) == 0
        y = A_ * F(k * x)
        m = nsimplify(simplify(diff(y, x).subs(x, x0)))
        y0 = nsimplify(simplify(y.subs(x, x0)))
        cc = nsimplify(simplify(y0 - m * x0))
        ytxt = 'y = %d %s %s' % (A_, fn, 'x' if k == 1 else '%dx' % k)
        kx = 'x' if k == 1 else '%dx' % k
        dydx = {'sec': '%d sec %s tan %s' % (A_ * k, kx, kx), 'cosec': '-%d cosec %s cot %s' % (A_ * k, kx, kx), 'cot': '-%d cosec^2 %s' % (A_ * k, kx)}[fn]
        assert simplify(diff(y, x) - {'sec': A_ * k * sec(k * x) * tan(k * x), 'cosec': -A_ * k * csc(k * x) * cot(k * x), 'cot': -A_ * k * csc(k * x) ** 2}[fn]) == 0
        lim = pi / (2 * k) if fn == 'sec' else pi / k
        assert 0 < x0 < lim
        dom = '0 < x < %s' % str(lim).replace('pi', 'pi')
        cc = expand(cc)
        mt = E(m)
        if '/' in mt and '√' not in mt: mt = co(m, 'x')[:-1]
        tline = ('y = %s x + %s' % (mt, E(cc))).replace('+ -', '- ').replace(') x', ')x')
        tline = tline.replace('y = 1 x', 'y = x').replace('y = -1 x', 'y = -x')
        x0t = str(x0).replace('pi', 'pi')
        p1 = ('Given that %s x = %s, show that\nd/dx (%s x) = %s' % (fn, base, fn, d_txt),
              [['M1', 'writes %s x = %s and uses the quotient rule or the chain rule' % (fn, base)],
               ['A1', 'a correct unsimplified derivative, e.g. %s' % {'sec': 'sin x/cos^2 x', 'cosec': '-cos x/sin^2 x', 'cot': '(-sin^2 x - cos^2 x)/sin^2 x'}[fn]],
               ['A1*', 'writes it as %s with no errors' % d_txt]])
        p2 = ('The curve C has equation\n%s   %s\nThe point P on C has x coordinate %s\nFind an equation of the tangent to C at P, giving your answer in the form y = mx + c, where m and c are exact constants to be found.' % (
                  ytxt, dom, x0t),
              [['M1', 'dy/dx = %s using part (a) and the chain rule' % dydx],
               ['M1', 'substitutes x = %s to find the gradient %s and y = %s' % (x0t, E(m), E(y0))],
               ['dM1', 'y %s = %s(x - %s)' % (('- ' + E(y0)) if y0 >= 0 else ('+ ' + E(-y0)), E(m) if m >= 0 and '/' not in E(m) else '(%s)' % E(m), x0t)],
               ['A1', tline]])
        out.append(item('1.7.3 Chain, product, quotient', 'Quotient rule', 1760, 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.',
                        parts=[p1, p2], source='Spec 7.4 (differentiate sec, cosec and cot)', tpl='mks2_sec_deriv',
                        expl='Write %s x as %s and use the quotient rule to get %s. For the curve, the chain rule multiplies by %d: at x = %s the gradient is %s and y = %s, giving %s. Spec 7.4 lists the derivatives of cosec, cot and sec; the shape follows 2018 P1 Q5 (a trig quotient "show that", then use it).' % (
                            fn, base, d_txt, k, x0t, E(m), E(y0), tline)))
    return out


# ---------------------------------------------------------------- Spec 7.4: connected rates, cone and trough
def f_cone():
    out = []
    V = [('cone', 'Water is poured into a container in the shape of an inverted right circular cone.', 'The radius of the water surface is half its depth.', Q_(1, 2), 30, 6, 'cm^3', 'cm'),
         ('cone', 'Sand is poured into a container in the shape of an inverted right circular cone.', 'The radius of the sand surface is one third of its depth.', Q_(1, 3), 12, 9, 'cm^3', 'cm'),
         ('cone', 'Oil drips into a funnel in the shape of an inverted right circular cone.', 'The radius of the oil surface is twice its depth.', 2, 5, 3, 'cm^3', 'cm'),
         ('cone', 'Water drains out of a tank in the shape of an inverted right circular cone.', 'The radius of the water surface is three quarters of its depth.', Q_(3, 4), -40, 8, 'cm^3', 'cm'),
         ('trough', 'A water trough is a prism of length 2 m whose cross-section is an inverted isosceles triangle.', 'When the depth of water is h m, the width of the water surface is h m.', 1, Q_(1, 50), Q_(2, 5), 'm^3', 'm'),
         ('trough', 'A feeding trough is a prism of length 3 m whose cross-section is an inverted isosceles triangle.', 'When the depth of water is h m, the width of the water surface is 2h m.', 2, Q_(3, 100), Q_(1, 4), 'm^3', 'm'),
         ('cone', 'Grain is poured into a hopper in the shape of an inverted right circular cone.', 'The radius of the grain surface is equal to its depth.', 1, 200, 10, 'cm^3', 'cm'),
         ('trough', 'A gutter is a prism of length 4 m whose cross-section is an inverted isosceles triangle.', 'When the depth of water is h m, the width of the water surface is 3h m.', 3, Q_(1, 20), Q_(1, 5), 'm^3', 'm')]
    for shape, ctx, rel, k, rate_, hv, vu, lu in V:
        k = nsimplify(k); rate_ = nsimplify(rate_); hv = nsimplify(hv)
        if shape == 'cone':
            Vh = pi * (k * h) ** 2 * h / 3
            Vtxt = 'V = %s pi h^3' % ('(%s)' % fr(k ** 2 / 3) if (k ** 2 / 3).q != 1 else fr(k ** 2 / 3))
            given = '[The volume of a cone is V = (1/3) pi r^2 h]'
        else:
            L = {1: 2, 2: 3, 3: 4}[k]
            Vh = Q_(1, 2) * k * h * h * L
            Vtxt = 'V = %s' % co(Q_(k * L, 2), 'h^2')
            given = ''
        cf = nsimplify(Vh / (pi * h ** 3) if shape == 'cone' else Vh / h ** 2)
        assert cf.is_rational and simplify(Vh - cf * (pi if shape == 'cone' else 1) * h ** (3 if shape == 'cone' else 2)) == 0
        dVdh = diff(Vh, h)
        dhdt = rate_ / dVdh.subs(h, hv)
        dirn = 'increasing' if rate_ > 0 else 'decreasing'
        noun = ctx.split()[0].lower() if shape == 'cone' else 'water'
        dVh_txt = E(dVdh.subs(h, hv))
        q = '%s\n%s\nAt time t seconds the depth is h %s and the volume is V %s.\n%s is %s at a constant rate of %s %s per second.' % (
            ctx, rel, lu, vu, ('The volume of ' + noun), 'flowing in, so V is increasing' if rate_ > 0 else 'flowing out, so V is decreasing', fr(abs(rate_)) if nsimplify(abs(rate_)).q == 1 else str(float(abs(rate_))), vu)
        q = q.replace('The volume of %s is flowing in, so V is increasing' % noun, 'The %s flows in, so V is increasing' % noun).replace(
            'The volume of %s is flowing out, so V is decreasing' % noun, 'The %s flows out, so V is decreasing' % noun)
        if given: q = given + '\n' + q
        ans = abs(float(dhdt))
        unit_rate = '%s per second' % lu
        parts = [('Show that %s' % Vtxt,
                  [['M1', 'uses %s' % ('r = %s and V = (1/3) pi r^2 h' % co(k, 'h').replace(' h', 'h') if shape == 'cone' else 'area of cross-section = (1/2) × %s × h, times the length' % co(k, 'h').replace(' h', 'h'))],
                   ['A1*', '%s cso' % Vtxt]]),
                 ('Find the rate at which the depth is %s at the instant when h = %s, giving your answer to 3 significant figures.' % (
                     'rising' if rate_ > 0 else 'falling', fr(hv) if nsimplify(hv).q == 1 else str(float(hv))),
                  [['M1', 'dV/dh = %s' % str(dVdh).replace('**', '^').replace('*', ' ')],
                   ['M1', 'dh/dt = (dV/dt) ÷ (dV/dh) with dV/dt = %s' % (fr(rate_) if nsimplify(rate_).q == 1 else str(float(rate_)))],
                   ['dM1', 'substitutes h = %s' % (fr(hv) if nsimplify(hv).q == 1 else str(float(hv)))],
                   ['A1', '%s %s' % (sf3(ans), unit_rate)]])]
        out.append(item('1.7.3 Chain, product, quotient', 'Connected rates of change', 1780, q, parts=parts, source='Spec 7.4 (connected rates of change)', tpl='mks2_cone',
                        expl='Write V in terms of h only, then dh/dt = (dV/dt) ÷ (dV/dh) = %s ÷ %s at h = %s, which is %s %s. Spec 7.4 names dV/dt = (dV/dr)(dr/dt); on the real papers it sits inside differential equation set-ups (2020 Nov P1 Q14(a), 2024 P1 Q14), so this asks it on its own.' % (
                            fr(rate_) if nsimplify(rate_).q == 1 else float(rate_), dVh_txt, fr(hv) if hv.q == 1 else float(hv), sf3(ans), unit_rate)))
    return out


# ---------------------------------------------------------------- Spec 8.5: f'(x)/f(x) = ln|f(x)|, exact value
def f_fdashf():
    out = []
    # (numerator, denominator, a, b, form)
    V = [(6 * x, 3 * x ** 2 + 2, 1, 3, 'x'), (4 * x + 2, x ** 2 + x + 1, 0, 2, 'x'), (x, x ** 2 + 5, 2, 6, 'x'),
         (3 * x ** 2, x ** 3 + 4, 0, 2, 'x'), (10 * x, 5 * x ** 2 - 1, 1, 2, 'x'), (2 * x - 3, x ** 2 - 3 * x + 4, 3, 4, 'x'),
         (exp(2 * x), exp(2 * x) + 3, 0, log(3), 'e'), (cos(x), 2 + sin(x), 0, pi / 2, 'trig'), (sin(2 * x), 3 - cos(2 * x), 0, pi / 2, 'trig'),
         (12 * x ** 2, 2 * x ** 3 + 1, 1, 2, 'x')]
    for num, den, a, b, kind in V:
        F = integrate(num / den, x)
        val = nsimplify(simplify(integrate(num / den, (x, a, b))))
        lam = simplify(num / diff(den, x))
        assert lam.is_number
        lam = nsimplify(lam)
        ln_arg = simplify(exp(val / lam)) if lam != 0 else None
        ln_arg = nsimplify(ln_arg)
        assert ln_arg.is_rational, (num, den, ln_arg)
        # answer in the form p ln q
        def T(e): return str(e).replace('**', '^').replace('*', '').replace('exp(2x)', 'e^(2x)').replace('log', 'ln')
        nt, dt_ = T(num), T(den)
        if kind == 'x':
            nt = poly_txt([(Poly(num, x).coeff_monomial(x ** i), ('x^%d' % i if i > 1 else 'x' if i == 1 else '')) for i in range(3, -1, -1)])
            dt_ = poly_txt([(Poly(den, x).coeff_monomial(x ** i), ('x^%d' % i if i > 1 else 'x' if i == 1 else '')) for i in range(3, -1, -1)])
        elif kind == 'e':
            nt, dt_ = 'e^(2x)', 'e^(2x) + 3'
        else:
            nt = {str(cos(x)): 'cos x', str(sin(2 * x)): 'sin 2x'}[str(num)]
            dt_ = {str(2 + sin(x)): '2 + sin x', str(3 - cos(2 * x)): '3 - cos 2x'}[str(den)]
        integrand = '(%s)/(%s)' % (nt, dt_) if ' ' in nt else '%s/(%s)' % (nt, dt_)
        lim_a = T(a).replace('ln(3)', 'ln 3'); lim_b = T(b).replace('ln(3)', 'ln 3')
        lamt = fr(lam)
        lam_ln = ('%s ln' % ('(%s)' % lamt if '/' in lamt else lamt)) if lam != 1 else 'ln'
        indef = '%s|%s| + c' % (lam_ln, dt_) if kind != 'e' and kind != 'trig' else '%s(%s) + c' % (lam_ln, dt_)
        parts = [('Find\n∫ %s dx' % integrand,
                  [['M1', 'recognises the form k ln|f(x)| with f(x) = %s' % dt_],
                   ['A1', indef]]),
                 ('Hence find the exact value of\n∫_(%s)^(%s) %s dx\ngiving your answer in the form p ln q, where p and q are rational constants to be found.' % (lim_a, lim_b, integrand),
                  [['M1', 'applies the limits %s and %s to their k ln|f(x)| and subtracts' % (lim_a, lim_b)],
                   ['dM1', 'uses ln A - ln B = ln(A/B)'],
                   ['A1', ('%s ln %s' % ('(%s)' % lamt if '/' in lamt else ('' if lam == 1 else lamt), fr(ln_arg) if '/' not in fr(ln_arg) else '(%s)' % fr(ln_arg))).strip()]])]
        rate = 1640 if kind == 'x' else 1700
        out.append(item('1.8.4 Integration by substitution', 'Integration by substitution', rate, 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.',
                        parts=parts, source="Spec 8.5 (f'(x)/f(x) integrates to ln|f(x)|)", tpl='mks2_fdashf' if kind == 'x' else 'mks2_fdashf_tr',
                        expl="The numerator is %s times the derivative of the denominator, so the integral is %sln|%s|. Between the limits this is %sln(%s). Spec 8.5 asks students to recognise f'(x)/f(x); the two-part structure follows 2026 P1 Q6 (a log integral, then an exact value)." % (
                            lamt, '' if lam == 1 else lamt + ' ', dt_, '' if lam == 1 else lamt + ' ', fr(ln_arg))))
    return out


# ---------------------------------------------------------------- Spec 8.5: reverse chain rule by inspection, exact value
def f_revchain():
    out = []
    V = [(x, 3 * x ** 2 - 2, 4, 0, 1), (x ** 2, x ** 3 + 1, 3, 0, 1), (x, 2 * x ** 2 + 1, Q_(1, 2), 0, 2), (x, 4 - x ** 2, Q_(3, 2), 0, 2),
         (x ** 2, 2 * x ** 3 + 1, 2, 0, 1), (x, x ** 2 + 9, -Q_(1, 2), 0, 4), (x ** 3, x ** 4 + 1, 2, 0, 1), (x, 5 * x ** 2 + 4, Q_(1, 2), 0, 1)]
    for g, inner, n, a, b in V:
        f_ = g * inner ** n
        F = integrate(f_, x)
        val = nsimplify(simplify(integrate(f_, (x, a, b))))
        assert val.is_rational or val.is_algebraic
        lam = nsimplify(simplify(g / diff(inner, x)))
        indef_F = nsimplify(lam / (n + 1))
        assert simplify(diff(indef_F * inner ** (n + 1), x) - f_) == 0
        terms = [(Poly(inner, x).coeff_monomial(x ** i), ('x^%d' % i if i > 1 else 'x' if i == 1 else '')) for i in range(4, -1, -1)]
        if Poly(inner, x).LC() < 0: terms = terms[::-1]
        it = poly_txt(terms)
        gt = 'x' if g == x else 'x^%d' % degree(g, x)
        nt = fr(n)
        powtxt = '(%s)^%s' % (it, nt if '/' not in nt and not nt.startswith('-') else '(%s)' % nt)
        integrand = '%s%s' % (gt, powtxt)
        ans_pow = fr(n + 1)
        ans = '%s(%s)^%s + c' % ('(%s)' % fr(indef_F) if '/' in fr(indef_F) or fr(indef_F).startswith('-') else ('' if indef_F == 1 else fr(indef_F)), it, ans_pow if '/' not in ans_pow and not ans_pow.startswith('-') else '(%s)' % ans_pow)
        vt = str(val).replace('sqrt', '√').replace('**', '^').replace('*', '')
        parts = [('Find\n∫ %s dx' % integrand,
                  [['M1', 'k(%s)^%s, any constant k' % (it, ans_pow if '/' not in ans_pow else '(%s)' % ans_pow)],
                   ['A1', ans]]),
                 ('Hence find the exact value of\n∫_(%s)^(%s) %s dx' % (a, b, integrand),
                  [['M1', 'applies the limits %s and %s to their answer and subtracts' % (b, a)],
                   ['A1', vt]])]
        frac = '/' in nt
        out.append(item('1.8.4 Integration by substitution', 'Integration by substitution', 1660 if frac else 1610,
                        'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.',
                        parts=parts, source='Spec 8.5 (reverse chain rule, the inverse of the chain rule)', tpl='mks2_revchain_f' if frac else 'mks2_revchain',
                        expl='%s is a constant times the derivative of %s, so try k(%s)^(%s) and differentiate to fix k = %s. Then the definite integral is %s. Spec 8.5 says substitution is understood as the inverse of the chain rule; the structure follows 2026 P1 Q6 (find, then hence an exact value).' % (
                            gt, it, it, ans_pow, fr(indef_F), vt)))
    return out


# ---------------------------------------------------------------- Spec 7.3: normals and tangents on explicit curves
def f_normal():
    out = []
    # y = p x^2 + q/x  or polynomial; normal at x = x0 meets axes, triangle with O
    V = [(x ** 2 - 4 * x + 5, 3), (2 * x ** 2 - 3 * x - 1, 1), (x ** 3 - 3 * x ** 2 + 4, 3), (8 / x + x, 2), (x ** 2 + 4 / x, 2),
         (3 * x - x ** 2 + 2, 2), (2 * sqrt(x) + x, 4), (12 / x ** 2 + x, 2)]
    for f, x0 in V:
        m = nsimplify(diff(f, x).subs(x, x0)); y0 = nsimplify(f.subs(x, x0))
        assert m != 0
        mn = -1 / m
        # normal: y - y0 = mn (x - x0) -> a x + b y + c = 0 with integers
        A_, B_, C_ = -mn, 1, -(y0 - mn * x0)
        L = 1
        for v in (A_, B_, C_): L = L * nsimplify(v).q // math.gcd(L, nsimplify(v).q)
        A_, B_, C_ = [int(v * L) for v in (A_, B_, C_)]
        g = math.gcd(math.gcd(abs(A_), abs(B_)), abs(C_))
        A_, B_, C_ = A_ // g, B_ // g, C_ // g
        if A_ < 0: A_, B_, C_ = -A_, -B_, -C_
        xi = Q_(-C_, A_); yi = Q_(-C_, B_)
        assert xi != 0 and yi != 0
        area = abs(xi * yi) / 2
        def T(e): return str(e).replace('**', '^').replace('*', '').replace('sqrt(x)', '√x')
        ft = {str(x ** 2 - 4 * x + 5): 'x^2 - 4x + 5', str(2 * x ** 2 - 3 * x - 1): '2x^2 - 3x - 1', str(x ** 3 - 3 * x ** 2 + 4): 'x^3 - 3x^2 + 4',
              str(8 / x + x): 'x + 8/x', str(x ** 2 + 4 / x): 'x^2 + 4/x', str(3 * x - x ** 2 + 2): '2 + 3x - x^2', str(2 * sqrt(x) + x): 'x + 2√x',
              str(12 / x ** 2 + x): 'x + 12/x^2'}[str(f)]
        dom = '   x > 0' if '/' in ft or '√' in ft else ''
        eq = re.sub(r'(\d) y', r'\1y', poly_txt([(A_, 'x'), (B_, 'y'), (C_, '')])) + ' = 0'
        q = 'The curve C has equation\ny = %s%s\nThe point P lies on C and has x coordinate %d' % (ft, dom, x0)
        parts = [('Find an equation of the normal to C at P, giving your answer in the form ax + by + c = 0, where a, b and c are integers.',
                  [['M1', 'differentiates: dy/dx = %s' % T(diff(f, x)).replace('-8/x^2 + 1', '1 - 8/x^2')],
                   ['M1', 'substitutes x = %d: gradient of tangent %s, so gradient of normal %s' % (x0, fr(m), fr(mn))],
                   ['dM1', '%s with P(%d, %s)' % (pline(mn, x0, y0), x0, fr(y0))],
                   ['A1', eq]]),
                 ('The normal to C at P meets the x-axis at A and the y-axis at B.\nFind the exact area of triangle OAB, where O is the origin.',
                  [['M1', 'finds A(%s, 0) and B(0, %s) from their normal' % (fr(xi), fr(yi))],
                   ['A1', 'area = (1/2) × %s × %s = %s' % (fr(abs(xi)), fr(abs(yi)), fr(area))]])]
        out.append(item('1.7.2 Applications', 'Tangents and normals', 1640, q, parts=parts, source='Spec 7.3 (equation of a normal at a point)', tpl='mks2_normal',
                        expl='At x = %d the tangent gradient is %s, so the normal gradient is %s and the normal is %s. It cuts the axes at (%s, 0) and (0, %s), so the triangle has area %s. Spec 7.3 lists tangents and normals at points on a curve; the shape follows 2026 P1 Q3 (differentiate, then hence a line in a given form).' % (
                            x0, fr(m), fr(mn), eq, fr(xi), fr(yi), fr(area))))
    # cubic: tangent at P meets the curve again at Q
    for a2, a1, a0, p in [(-3, 1, 4, 2), (2, -5, 1, -1), (-6, 9, 2, 1), (0, -4, 3, 1), (3, 0, -2, -2), (-1, -2, 5, 2), (-4, 2, 1, 3), (1, -3, 0, 1)]:
        f = x ** 3 + a2 * x ** 2 + a1 * x + a0
        m = diff(f, x).subs(x, p); y0 = f.subs(x, p)
        tline = m * (x - p) + y0
        sols = solve(f - tline, x)
        others = [s_ for s_ in sols if s_ != p]
        assert len(others) == 1
        xq = others[0]; yq = f.subs(x, xq)
        assert xq == -a2 - 2 * p
        ft = poly_txt([(1, 'x^3'), (a2, 'x^2'), (a1, 'x'), (a0, '')])
        tl = 'y = ' + poly_txt([(m, 'x'), (y0 - m * p, '')])
        cubtxt = poly_txt([(1, 'x^3'), (a2, 'x^2'), (a1 - m, 'x'), (a0 - y0 + m * p, '')])
        q = 'The curve C has equation\ny = %s\nThe point P(%d, %d) lies on C.' % (ft, p, y0)
        parts = [('Find an equation of the tangent to C at P, giving your answer in the form y = mx + c', [
                     ['M1', 'dy/dx = %s' % poly_txt([(3, 'x^2'), (2 * a2, 'x'), (a1, '')])],
                     ['M1', 'substitutes x = %d to get gradient %d%s' % (p, m, ' and uses %s' % pline(m, p, y0) if m else ', so the tangent is horizontal')],
                     ['A1', tl]]),
                 ('The tangent to C at P meets C again at the point Q.\nUsing algebra, find the coordinates of Q.', [
                     ['M1', 'sets %s = %s to get %s = 0' % (ft, tl[4:], cubtxt)],
                     ['M1', 'uses (x %s)^2 as a factor (P is a point of contact)' % sgnum(-p)],
                     ['dM1', 'finds the third factor %s' % ('x' if xq == 0 else '(x %s)' % sgnum(-xq))],
                     ['A1', 'Q(%d, %d)' % (xq, yq)]])]
        out.append(item('1.7.2 Applications', 'Tangents and normals', 1770, 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n' + q,
                        parts=parts, source='Spec 7.3 (tangent at a point, meets the curve again)', tpl='mks2_tangent_again',
                        expl='The tangent at P touches C there, so (x %s)^2 is a factor of the cubic %s; the remaining factor gives x = %d, so Q is (%d, %d). Spec 7.3 lists tangents at points; the "meets the curve again" step follows the normal in 2018 P2 Q13.' % (
                            sgnum(-p), cubtxt, xq, xq, yq)))
    return out


# ---------------------------------------------------------------- Spec 2.6: algebraic division form and simplifying rational expressions
def f_rational():
    out = []
    for (P, d), shape in [((2 * x ** 3 - 5 * x ** 2 + 4 * x - 7, 2), 'div'), ((3 * x ** 3 + x ** 2 - 8 * x + 2, -1), 'div'),
                          ((x ** 3 + 2 * x ** 2 - 11 * x + 5, 3), 'div'), ((4 * x ** 3 - 9 * x + 1, -2), 'div')]:
        qt, r_ = div(Poly(P, x), Poly(x - d, x))
        qc = qt.all_coeffs(); R = r_.as_expr()
        assert R != 0 and len(qc) == 3
        pt = poly_txt([(Poly(P, x).coeff_monomial(x ** i), ('x^%d' % i if i > 1 else 'x' if i == 1 else '')) for i in range(3, -1, -1)])
        dt_ = lin(1, -d)
        q = 'f(x) = (%s)/(%s)   x ≠ %d' % (pt, dt_, d)
        parts = [('Write f(x) in the form\nAx^2 + Bx + C + D/(%s)\nwhere A, B, C and D are constants to be found.' % dt_,
                  [['M1', 'divides by (%s) or compares coefficients, reaching a quadratic quotient' % dt_],
                   ['A1', 'A = %d, B = %d' % (qc[0], qc[1])], ['A1', 'C = %d, D = %d' % (qc[2], R)]]),
                 ('Hence find\n∫ f(x) dx',
                  [['M1', 'integrates the quotient and D/(%s) to D ln|%s|' % (dt_, dt_)],
                   ['A1ft', '%s %s ln|%s| + c' % (poly_txt([(Q_(qc[0], 3), 'x^3'), (Q_(qc[1], 2), 'x^2'), (qc[2], 'x')]), sgnum(R), dt_)]])]
        assert simplify(qt.as_expr() + R / (x - d) - P / (x - d)) == 0
        out.append(item('1.2.5 Polynomials', 'Algebraic division', 1620, q, parts=parts, source='Spec 2.6 (algebraic division by a linear expression)', tpl='mks2_divform',
                        expl='Dividing by (%s) gives quotient %s and remainder %s, so f(x) = %s %s/(%s). Integrating term by term gives the log term from the remainder. Spec 2.6 limits division to linear divisors; the "form, then hence" layout follows 2018 P2 Q11 and 2026 P2 Q10.' % (
                            dt_, poly_txt([(qc[0], 'x^2'), (qc[1], 'x'), (qc[2], '')]), R, poly_txt([(qc[0], 'x^2'), (qc[1], 'x'), (qc[2], '')]), sgnum(R), dt_)))
    for num, den in [((x ** 3 + 8), (x ** 2 - 4)), ((2 * x ** 2 + 7 * x - 4), (x ** 3 + 4 * x ** 2)), ((x ** 3 - 27), (x ** 2 + x - 12)),
                     ((3 * x ** 2 - 5 * x - 2), (x ** 3 - 8)), ((x ** 3 - x), (x ** 2 + 4 * x + 3)), ((2 * x ** 3 + 2), (x ** 2 - 2 * x - 3))]:
        s_ = factor(cancel(num / den))
        n2, d2 = s_.as_numer_denom()
        def P_(e): return poly_txt([(Poly(e, x).coeff_monomial(x ** i), ('x^%d' % i if i > 1 else 'x' if i == 1 else '')) for i in range(3, -1, -1)])
        common = factor(cancel(num / expand(n2 if Poly(n2, x).degree() > 0 else 1)))
        cf = factor(num), factor(den)
        def ftxt(e):
            return str(factor(e)).replace('**', '^').replace('*', '')
        stxt = '(%s)/(%s)' % (str(expand(n2)).replace('**', '^').replace('*', ''), ftxt(d2)) if Poly(d2, x).degree() > 0 else str(expand(n2))
        def br(e):
            t_ = ftxt(e)
            return t_ if re.fullmatch(r'\(.*\)', t_) and t_.count('(') == 1 or re.fullmatch(r'x\^\d|x', t_) or re.fullmatch(r'[\dx]*\([^()]*\)', t_) else '(%s)' % t_
        stxt = '%s/%s' % (br(n2), br(d2))
        q = 'Write\n(%s)/(%s)\nas a single fraction in its simplest form.' % (P_(num), P_(den))
        parts = [('', [['M1', 'factorises the numerator: %s' % ftxt(num)], ['M1', 'factorises the denominator: %s' % ftxt(den)],
                       ['A1', stxt]])]
        q2 = 'Express\n(%s)/(%s)\nin its simplest form.' % (P_(num), P_(den))
        out.append(item('1.2.5 Polynomials', 'Simplifying rational expressions', 1570 + 30, q2, parts=parts,
                        source='Spec 2.6 (simplify rational expressions by factorising)', tpl='mks2_simplify',
                        expl='Factorise top (%s) and bottom (%s) and cancel the common factor: %s. Spec 2.6 gives x^3 + a^3 over x^2 - a^2 as an example; on the real papers this step sits inside partial fraction and function questions (2018 P2 Q11).' % (
                            ftxt(num), ftxt(den), stxt)))
    return out


# ---------------------------------------------------------------- Spec 3.2: right angle in a semicircle, circumcircle, tangent
def f_circum():
    out = []
    # choose centre (a, b), radius^2, and A, C as diameter ends, B another point on the circle with integer coordinates
    V = [((2, 1), (-1, -3), (6, 4)), ((3, -2), (-2, -2), (7, 1)), ((-1, 4), (-6, 4), (2, 8)), ((4, 3), (-1, 3), (8, 6)),
         ((0, 2), (-5, 2), (3, 6)), ((1, -3), (-4, -3), (4, 1)), ((5, 5), (0, 5), (8, 9)), ((-2, -1), (-7, -1), (1, 3))]
    for (a, b), A, B in V:
        r2 = (A[0] - a) ** 2 + (A[1] - b) ** 2
        assert (B[0] - a) ** 2 + (B[1] - b) ** 2 == r2
        C = (2 * a - A[0], 2 * b - A[1])
        mAB = Q_(B[1] - A[1], B[0] - A[0]); mBC = Q_(C[1] - B[1], C[0] - B[0])
        assert mAB * mBC == -1
        # tangent at B
        mr = Q_(B[1] - b, B[0] - a) if B[0] != a else None
        assert mr is not None and mr != 0
        mt = -1 / mr
        A_, B_, C_ = -mt, 1, -(B[1] - mt * B[0])
        L = 1
        for v in (A_, B_, C_): L = L * nsimplify(v).q // math.gcd(L, nsimplify(v).q)
        A_, B_, C_ = [int(v * L) for v in (A_, B_, C_)]
        g = math.gcd(math.gcd(abs(A_), abs(B_)), abs(C_)); A_, B_, C_ = A_ // g, B_ // g, C_ // g
        if A_ < 0: A_, B_, C_ = -A_, -B_, -C_
        tan_eq = re.sub(r'(\d) y', r'\1y', poly_txt([(A_, 'x'), (B_, 'y'), (C_, '')])) + ' = 0'
        circ = '(x %s)^2 + (y %s)^2 = %d' % (sgnum(-a), sgnum(-b), r2)
        circ = circ.replace('(x + 0)', 'x').replace('(y + 0)', 'y').replace('x)^2', 'x)^2')
        circ = circ.replace('x^2', 'x^2') if a else circ
        if a == 0: circ = circ.replace('(x - 0)^2', 'x^2')
        q = 'The points A(%d, %d), B(%d, %d) and C(%d, %d) lie on a circle.' % (A[0], A[1], B[0], B[1], C[0], C[1])
        parts = [('Show that angle ABC = 90°',
                  [['M1', 'gradient AB = %s and gradient BC = %s' % (fr(mAB), fr(mBC))],
                   ['A1*', 'product of gradients = -1 so AB is perpendicular to BC, angle ABC = 90°']]),
                 ('Hence find an equation for the circle.',
                  [['M1', 'AC is a diameter (angle in a semicircle), so the centre is the midpoint of AC, (%d, %d)' % (a, b)],
                   ['M1', 'radius^2 = %d from a point and the centre' % r2],
                   ['A1', circ]]),
                 ('Find an equation of the tangent to the circle at B, giving your answer in the form ax + by + c = 0, where a, b and c are integers.',
                  [['M1', 'gradient of radius to B = %s, so the tangent gradient is %s' % (fr(mr), fr(mt))],
                   ['dM1', pline(mt, B[0], B[1])],
                   ['A1', tan_eq]])]
        out.append(item('1.3.1 Circles', 'Tangents and chords', 1720, q, parts=parts, source='Spec 3.2 (angle in a semicircle, circumcircle)', tpl='mks2_circum',
                        expl='The gradients of AB and BC multiply to -1, so angle ABC is a right angle and AC must be a diameter. The centre is the midpoint of AC, (%d, %d), and r^2 = %d. The tangent at B is perpendicular to the radius, giving %s. Spec 3.2 names the semicircle property and the circumcircle of a triangle; the layout follows 2018 P1 Q6 (centre, tangent, then a constant).' % (
                            a, b, r2, tan_eq)))
    # perpendicular bisector of a chord through the centre: centre on a given line
    for P, Qp, (lm, lc) in [((1, 7), (5, 3), (2, 0)), ((-2, 3), (4, 5), (1, -1)), ((2, -1), (6, 3), (2, 3)), ((0, 4), (6, 2), (-1, 9)), ((-3, 0), (1, 4), (-2, 1))]:
        cx_, cy_ = symbols('cx cy')
        sol = solve([(P[0] - cx_) ** 2 + (P[1] - cy_) ** 2 - (Qp[0] - cx_) ** 2 - (Qp[1] - cy_) ** 2, cy_ - lm * cx_ - lc], [cx_, cy_], dict=True)[0]
        a, b = sol[cx_], sol[cy_]
        r2 = (P[0] - a) ** 2 + (P[1] - b) ** 2
        mid = (Q_(P[0] + Qp[0], 2), Q_(P[1] + Qp[1], 2)); mpq = Q_(Qp[1] - P[1], Qp[0] - P[0])
        assert a.is_rational and b.is_rational
        bis = 'y - %s = %s(x - %s)' % (fr(mid[1]), fr(-1 / mpq), fr(mid[0]))
        line = 'y = ' + poly_txt([(lm, 'x'), (lc, '')])
        circ = '(x %s)^2 + (y %s)^2 = %s' % (sgnum(-a), sgnum(-b), fr(r2))
        q = 'The points P(%d, %d) and Q(%d, %d) lie on a circle C.\nThe centre of C lies on the line with equation %s' % (P[0], P[1], Qp[0], Qp[1], line)
        parts = [('Find an equation of the perpendicular bisector of PQ.',
                  [['M1', 'midpoint (%s, %s) and gradient PQ = %s' % (fr(mid[0]), fr(mid[1]), fr(mpq))],
                   ['M1', 'perpendicular gradient %s' % fr(-1 / mpq)], ['A1', bis + ' or equivalent']]),
                 ('Hence find an equation for C.',
                  [['M1', 'the centre lies on the perpendicular bisector: solves it with %s' % line],
                   ['A1', 'centre (%s, %s)' % (fr(a), fr(b))], ['M1', 'r^2 = %s' % fr(r2)], ['A1', circ]])]
        out.append(item('1.3.1 Circles', 'Equation of a circle', 1700, q, parts=parts, source='Spec 3.2 (perpendicular from the centre bisects a chord)', tpl='mks2_bisector',
                        expl='The perpendicular bisector of any chord passes through the centre, so the centre is where %s meets %s: (%s, %s), and r^2 = %s. Spec 3.2 names this chord property; the part structure follows 2022 P1 Q3 and 2018 P1 Q6.' % (
                            bis, line, fr(a), fr(b), fr(r2))))
    return out


# ---------------------------------------------------------------- Spec 4.5: prove the sum formula, then logs for n
def f_gp_proof():
    out = []
    V = [(5, Q_(6, 5), 1000), (200, Q_(9, 10), 1900), (8, Q_(5, 4), 5000), (1500, Q_(4, 5), 7400), (3, Q_(3, 2), 10000),
         (60, Q_(11, 10), 2500), (400, Q_(3, 4), 1590), (12, Q_(7, 5), 40000)]
    nn = symbols('n', positive=True)
    for a, r, X in V:
        Sn = lambda n: a * (1 - r ** n) / (1 - r)
        if r < 1:
            assert X < a / (1 - r)
        n_min = next(n for n in range(1, 400) if Sn(n) > X)
        # inequality to logs
        if r > 1:
            ineq = 'r^n > %s' % fr(1 + X * (r - 1) / a)
            bound = math.log(float(1 + X * (r - 1) / a)) / math.log(float(r))
        else:
            ineq = 'r^n < %s' % fr(1 - X * (1 - r) / a)
            bound = math.log(float(1 - X * (1 - r) / a)) / math.log(float(r))
        assert n_min - 1 < bound < n_min, (a, r, X, bound, n_min)
        rt = str(float(r)) if len(str(float(r))) <= 4 else fr(r)
        q = 'A geometric series has first term a and common ratio r, where r ≠ 1'
        parts = [('Prove that the sum of the first n terms of this series is given by\nS_n = a(1 - r^n)/(1 - r)',
                  [['B1', 'S_n = a + ar + ar^2 + ... + ar^(n - 1)'], ['M1', 'rS_n = ar + ar^2 + ... + ar^n'],
                   ['M1', 'subtracts: S_n - rS_n = a - ar^n'], ['A1*', 'factorises and divides by (1 - r) to reach S_n = a(1 - r^n)/(1 - r)']]),
                 ('For a particular geometric series, a = %d and r = %s\nFind the smallest value of n for which S_n > %d' % (a, rt, X),
                  [['M1', 'sets %d(1 - %s^n)/(1 - %s) > %d' % (a, rt, rt, X)],
                   ['M1', 'rearranges to %s and takes logs' % ineq.replace('r^n', '%s^n' % rt)],
                   ['A1', 'n %s %s' % ('>' if r > 1 else '>', rnd(bound, 2))],
                   ['A1', 'n = %d' % n_min]])]
        out.append(item('1.4.4 Geometric series', 'Sum of a geometric series', 1730, q, parts=parts, source='Spec 4.5 (proof of the sum formula, logs to find n)', tpl='mks2_gp_proof',
                        expl='Write out S_n and rS_n, subtract so the middle terms cancel, and divide by 1 - r. Then S_n > %d becomes %s, so n > %s (dividing by log %s%s), giving n = %d. Spec 4.5 says the proof should be known and logs used to find n; part (b) follows 2018 P1 Q12(c) (first exceeds, with logs).' % (
                            X, ineq.replace('r^n', '%s^n' % rt), rnd(bound, 2), rt, ', which is negative, so the inequality turns' if r < 1 else '', n_min)))
    return out


# ---------------------------------------------------------------- Spec 5.1: the ambiguous case of the sine rule
def f_ambiguous():
    out = []
    # AB = c, AC = b, angle ABC = B (degrees); b < c, b > c sin B -> two triangles
    V = [(10, 7, 40), (12, 9, 45), (8, 6, 44), (15, 11, 35), (9, 7, 48), (14, 10, 42), (11, 8, 38), (13, 10, 46), (16, 12, 41), (10, 8, 47), (17, 13, 39), (12, 10, 52)]
    for c, b, Bd in V:
        if len(out) == 8: break
        try:
            for v, d in ((math.degrees(math.asin(c * math.sin(math.radians(Bd)) / b)), 1),): rnd(v, d)
        except AssertionError:
            continue
        sB = math.sin(math.radians(Bd))
        sC = c * sB / b
        assert b < c and 0 < sC < 1
        C1 = math.degrees(math.asin(sC)); C2 = 180 - C1
        A1 = 180 - Bd - C1; A2 = 180 - Bd - C2
        assert A2 > 0
        a1 = b * math.sin(math.radians(A1)) / sB; a2 = b * math.sin(math.radians(A2)) / sB
        ar2 = 0.5 * c * a2 * sB
        try:
            for v, d in ((C1, 1), (C2, 1), (A2, 1), (a1, 2), (a2, 2)): rnd(v, d)
            sf3(ar2); sf3(a1 - a2)
        except AssertionError:
            continue
        q = 'In triangle ABC\n• AB = %d cm\n• AC = %d cm\n• angle ABC = %d°\nThere are two possible triangles that satisfy these conditions.' % (c, b, Bd)
        parts = [('Find the two possible sizes of angle ACB, giving your answers to one decimal place.',
                  [['M1', 'sine rule: sin C/%d = sin %d°/%d' % (c, Bd, b)], ['A1', 'C = %s°' % rnd(C1, 1)], ['B1ft', 'C = 180° - %s° = %s°' % (rnd(C1, 1), rnd(C2, 1))]]),
                 ('Given that angle ACB is obtuse, find the area of triangle ABC, giving your answer to 3 significant figures.',
                  [['M1', 'angle BAC = 180° - %d° - %s° = %s°' % (Bd, rnd(C2, 1), rnd(A2, 1))],
                   ['M1', 'finds BC = %s cm (sine rule or cosine rule) and uses (1/2) ac sin B' % rnd(a2, 2)],
                   ['A1', '%s cm^2' % sf3(ar2)]]),
                 ('Find the difference between the two possible lengths of BC.',
                  [['M1', 'finds both lengths, %s cm and %s cm' % (rnd(a1, 2), rnd(a2, 2))], ['A1', '%s cm' % sf3(a1 - a2)]])]
        out.append(item('1.5.0 Sine and cosine rules, radians', 'Sine and cosine rules', 1720, q, parts=parts, source='Spec 5.1 (the ambiguous case of the sine rule)', tpl='mks2_ambiguous',
                        expl='sin C = %d sin %d°/%d = %.4f gives C = %s° or its supplement %s°, both possible because AC < AB. In the obtuse case angle A = %s°, BC = %s cm and the area is %s cm^2. Spec 5.1 names the ambiguous case; the triangle work follows 2025 P2 Q4.' % (
                            c, Bd, b, sC, rnd(C1, 1), rnd(C2, 1), rnd(A2, 1), rnd(a2, 2), sf3(ar2))))
    return out


# ---------------------------------------------------------------- Spec 8.3: area between a cubic and a quadratic (more two-curve shapes)
def f_twocurves2():
    out = []
    # C1: y = x^3 + p x^2 + q x + s ; C2: y = u x^2 + v x + s ; difference x(x - a)(x - b)
    for a, b, (u, v, s) in [(1, 3, (1, 0, 1)), (2, 4, (-1, 2, 2)), (1, 4, (1, -1, 0)), (2, 5, (-1, 1, 3)), (1, 2, (1, 0, -1)), (3, 5, (-1, 3, 4))]:
        dpol = expand(x * (x - a) * (x - b))
        g = u * x ** 2 + v * x + s
        f = expand(g + dpol)
        A1 = integrate(f - g, (x, 0, a)); A2 = integrate(g - f, (x, a, b))
        assert A1 > 0 and A2 > 0
        tot = A1 + A2
        ft = poly_txt([(Poly(f, x).coeff_monomial(x ** i), ('x^%d' % i if i > 1 else 'x' if i == 1 else '')) for i in range(3, -1, -1)])
        gt = poly_txt([(u, 'x^2'), (v, 'x'), (s, '')])
        xs = [-0.3, float(b) + 0.3]
        vals = [float(f.subs(x, xs[0] + (xs[1] - xs[0]) * i / 60)) for i in range(61)] + [float(g.subs(x, xs[0] + (xs[1] - xs[0]) * i / 60)) for i in range(61)]
        lo, hi = min(vals + [0]), max(vals + [0])
        F = svgfig.Frame(xs[0] - 0.4, xs[1] + 0.3, lo - 0.15 * (hi - lo), hi + 0.15 * (hi - lo))
        F.shade([(a * i / 60, float(f.subs(x, Q_(a * i, 60)))) for i in range(61)] + [(a * i / 60, float(g.subs(x, Q_(a * i, 60)))) for i in range(60, -1, -1)])
        F.shade([(a + (b - a) * i / 60, float(g.subs(x, a + Q_((b - a) * i, 60)))) for i in range(61)] + [(a + (b - a) * i / 60, float(f.subs(x, a + Q_((b - a) * i, 60)))) for i in range(60, -1, -1)])
        F.axes(); F.curve(lambda w: float(f.subs(x, w)), xs[0], xs[1]); F.curve(lambda w: float(g.subs(x, w)), xs[0], xs[1])
        F.label(a / 2, float((f + g).subs(x, Q_(a, 2))) / 2, 'R1', dy=4); F.label((a + b) / 2, float((f + g).subs(x, Q_(a + b, 2))) / 2, 'R2', dy=4)
        F.label(xs[1], float(f.subs(x, xs[1])), 'C1', dx=6, dy=4, anchor='start'); F.label(xs[1], float(g.subs(x, xs[1])), 'C2', dx=6, dy=16, anchor='start')
        q = ('Figure 1 shows a sketch of the curves C1 and C2 with equations\nC1: y = %s\nC2: y = %s\nThe curves meet at three points, '
             'where x = 0, x = %d and x = %d\nThe regions R1 and R2, shown shaded in Figure 1, are bounded by C1 and C2.') % (ft, gt, a, b)
        parts = [('Show that the curves meet where x = 0, x = %d and x = %d' % (a, b),
                  [['M1', 'sets the equations equal: %s = 0' % poly_txt([(1, 'x^3'), (-(a + b), 'x^2'), (a * b, 'x')])],
                   ['A1*', 'factorises to x(x - %d)(x - %d) = 0' % (a, b)]]),
                 ('Use algebraic integration to find the exact total area of R1 and R2.',
                  [['M1', 'integrates ±(%s)' % poly_txt([(1, 'x^3'), (-(a + b), 'x^2'), (a * b, 'x')])],
                   ['A1', poly_txt([(Q_(1, 4), 'x^4'), (Q_(-(a + b), 3), 'x^3'), (Q_(a * b, 2), 'x^2')])],
                   ['M1', 'uses limits 0 to %d and %d to %d separately (or makes both areas positive)' % (a, a, b)],
                   ['A1', 'R1 = %s, R2 = %s' % (fr(A1), fr(A2))], ['A1', 'total %s' % fr(tot)]])]
        out.append(item('1.8.2 Definite integrals and areas', 'Area between two curves', 1790, 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n' + q,
                        parts=parts, source='Spec 8.3 (area between two curves)', diagram=F.svg(), tpl='mks2_two_curves',
                        expl='C1 - C2 = x(x - %d)(x - %d). C1 is on top from 0 to %d and C2 on top from %d to %d, so the two integrals are taken separately: %s + %s = %s. Integrating across x = %d in one go would cancel part of the area. Spec 8.3 names the area between two curves; the "areas on both sides of a crossing" trap follows 2019 P1 Q8.' % (
                            a, b, a, a, b, fr(A1), fr(A2), fr(tot), a)))
    return out


FAMILIES = [f_recip_sq, f_sec_deriv, f_cone, f_fdashf, f_revchain, f_normal, f_rational, f_circum, f_gp_proof, f_ambiguous, f_twocurves2]
TPL_RATE = {'mks2_recip_sq': 1640, 'mks2_sec_deriv': 1760, 'mks2_cone': 1780, 'mks2_fdashf': 1640, 'mks2_fdashf_tr': 1700,
            'mks2_revchain': 1610, 'mks2_revchain_f': 1660, 'mks2_normal': 1640, 'mks2_tangent_again': 1770, 'mks2_divform': 1620,
            'mks2_simplify': 1600, 'mks2_circum': 1720, 'mks2_bisector': 1700, 'mks2_gp_proof': 1730, 'mks2_ambiguous': 1720,
            'mks2_two_curves': 1790}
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
