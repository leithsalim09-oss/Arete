"""Maths mock bank: twins of new June 2026 shapes (docs/papers/2026-p1.md, 2026-p2.md) on topics already live.
2026 P2 Q11 (1.8.4), 2026 P1 Q12 (1.2.6), 2026 P1 Q10 (1.8.2), 2026 P2 Q13 (1.7.4). No 2026 mark scheme is held, so
the splits follow the printed part marks and the nearest real scheme (named in each family). Answers checked with sympy."""
import itertools
from sympy import Rational as Q_, sqrt, symbols, solve, integrate, simplify, diff, nsimplify, log, expand, radsimp, Eq
from core import Q, text_key
import svgfig
from t_mock184 import fr, co, poly_txt

x, y, u = symbols('x y u', real=True)
RATE = {}
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n'


def item(topic, sub, rate, q, parts=None, expl='', source='', diagram=None, tpl=''):
    def tidy(s_):
        import re
        s_ = s_.replace('**', '^').replace('*', ' ').replace('  ', ' ')
        return re.sub(r'(\d) ([xyu])\b', r'\1\2', s_)
    parts = [(tidy(a), [[s_[0], tidy(s_[1])] for s_ in b]) for a, b in parts]
    it = Q(topic, sub, 'exam', tidy(q), parts=parts, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def rt2(r, s):
    """r + s sqrt2 as text, e.g. 10 - 3√2/2, -8/7 - (12/7)√2"""
    r, s = nsimplify(r), nsimplify(s)
    def sp(a):
        a = nsimplify(a)
        if a == 1: return '√2'
        if a.q == 1: return '%d√2' % a.p
        return '(%s)√2' % fr(a)
    if r == 0: return ('-' if s < 0 else '') + sp(abs(s))
    return fr(r) + (' + ' if s > 0 else ' - ') + sp(abs(s))


def sr(v):
    v = expand(v); b_ = v.coeff(sqrt(2)); return simplify(v - b_ * sqrt(2)), b_


# ---------------------------------------------------------------- 2026 P2 Q11: u = sqrt(ax - b), 1/(c + sqrt(ax - b))
def f_sub_root():
    out = []
    for a, b, c, u1, u2 in [(5, 2, 3, 1, 5), (3, 1, 2, 1, 4), (2, 3, 4, 2, 8), (5, 1, 1, 2, 8), (7, 3, 2, 2, 6), (3, 2, 5, 1, 13)]:
        if (a, b, c, u1, u2) == (5, 2, 3, 1, 5): continue      # the real one
        lo, hi = Q_(u1 ** 2 + b, a), Q_(u2 ** 2 + b, a)
        f = 1 / (c + sqrt(a * x - b))
        val = integrate(Q_(2, a) * u / (c + u), (u, u1, u2))
        num = (val - integrate(f, (x, lo, hi))).evalf(); assert abs(num) < 1e-9
        ratio = Q_(u2 + c, u1 + c); assert ratio.q == 1 and ratio.p in (2, 3)
        A, B = Q_(2 * (u2 - u1), a), -Q_(2 * c, a)
        assert abs((A + B * log(ratio.p) - val).evalf()) < 1e-12
        lg = 'ln %d' % ratio.p
        rt = '√(%dx - %d)' % (a, b)
        q = NC.rstrip('\n')
        parts = [('Use the substitution u = %s to show that ∫_(%s)^(%s) 1/(%d + %s) dx = k ∫_p^q u/(%d + u) du, where k, p and q are constants to be found and q > p.' % (rt, fr(lo), fr(hi), c, rt, c),
                  [['B1', 'dx/du = (2/%d)u or du/dx = %d/(2√(%dx - %d)) o.e.' % (a, a, a, b)],
                   ['M1', 'substitutes fully, replacing dx and the root, to get an integral in u only'],
                   ['A1', 'k = 2/%d with integrand u/(%d + u)' % (a, c)],
                   ['B1', 'limits p = %d and q = %d' % (u1, u2)]]),
                 ('Hence, using algebraic integration, show that ∫_(%s)^(%s) 1/(%d + %s) dx = A + B %s where A and B are simplified rational constants to be found.' % (fr(lo), fr(hi), c, rt, lg),
                  [['M1', 'writes u/(%d + u) as 1 - %d/(%d + u) (or uses v = %d + u)' % (c, c, c, c)],
                   ['A1', 'integrates to u - %s' % co(c, 'ln(%d + u)' % c)],
                   ['dM1', 'applies limits %d and %d and uses a log law to combine the ln terms' % (u2, u1)],
                   ['A1', '%s - %s' % (fr(A), co(-B, lg))]])]
        out.append(item('1.8.4 Integration by substitution', 'Integration by substitution', 1800, q, parts=parts, source='2026 P2 Q11', tpl='mk26_sub_root',
                        expl='With u = %s, x = (u^2 + %d)/%d so dx = (2/%d)u du, and the limits %s and %s become %d and %d. Then u/(%d + u) = 1 - %d/(%d + u) integrates to u - %s. This gives (2/%d)[%d - %s] = %s - %s. Twin of 2026 P2 Q11.' % (
                            rt, b, a, a, fr(lo), fr(hi), u1, u2, c, c, c, co(c, 'ln(%d + u)' % c), a, u2 - u1, co(c, 'ln %d' % ratio.p), fr(A), co(-B, lg))))
    return out


# ---------------------------------------------------------------- 2026 P1 Q12: y = |px - q| and y = k/x at 3 points
def f_mod_recip():
    out = []
    for p_, q_ in [('p', 'q'), (2, 8), (3, 12), (4, 6), ('m', 'n')]:
        sym = isinstance(p_, str)
        if sym:
            P, Qv = symbols(p_ + ' ' + q_, positive=True)
        else:
            P, Qv = p_, q_
        kc = Qv ** 2 / (4 * P)
        if not sym:
            kc = nsimplify(kc)
            # count intersections at test k values
            for kk, want in [(kc / 2, 3), (kc * 2, 1)]:
                roots = [r for r in solve(Eq(abs(P * x - Qv), kk / x), x) if r.is_real and r > 0]
                assert len(roots) == want, (p_, q_, kk, roots)
        lin = ('%sx - %s' % (p_, q_)) if sym else ('%dx - %d' % (P, Qv))
        vtx = ('%s/%s' % (q_, p_)) if sym else fr(Q_(Qv, P))
        yint = q_ if sym else str(Qv)
        kc_t = ('%s^2/(4%s)' % (q_, p_)) if sym else fr(kc)
        if sym:
            q = 'In this question %s and %s are positive constants.' % (p_, q_)
            pa = 'Sketch the graph with equation y = |%s| where %s and %s are positive constants. State, on your sketch, the coordinates of all points where the graph meets or cuts the coordinate axes.' % (lin, p_, q_)
            pb = 'The curve C has equation y = k/x where k is a positive constant. Given that C intersects the graph with equation y = |%s| at 3 distinct points, find, in terms of %s and %s, the range of values of k.' % (lin, p_, q_)
        else:
            q = NC.rstrip('\n')
            pa = 'Sketch the graph with equation y = |%s|. State, on your sketch, the coordinates of all points where the graph meets or cuts the coordinate axes.' % lin
            pb = 'The curve C has equation y = k/x where k is a positive constant. Given that C intersects the graph with equation y = |%s| at 3 distinct points, find the range of values of k.' % lin
        refl = ('%s - %sx' % (q_, p_)) if sym else ('%d - %dx' % (Qv, P))
        tq = ('%sx^2 - %sx + k = 0' % (p_, q_)) if sym else ('%dx^2 - %dx + k = 0' % (P, Qv))
        parts = [(pa, [['B1', 'V shape with its vertex on the positive x-axis'],
                       ['B1', 'vertex at (%s, 0)' % vtx],
                       ['B1', 'meets the y-axis at (0, %s)' % yint]]),
                 (pb, [['M1', 'sets k/x = %s (the reflected part of the graph)' % refl],
                       ['M1', 'forms the 3TQ %s and uses b^2 - 4ac > 0' % tq],
                       ['A1', 'critical value k = %s' % kc_t],
                       ['A1', '0 < k < %s' % kc_t]])]
        out.append(item('1.2.6 Graphs of functions', 'Modulus', 1920, q, parts=parts, source='2026 P1 Q12', tpl='mk26_mod_recip',
                        expl='y = k/x (k > 0) always meets the right-hand branch y = %s once. It meets the reflected part y = %s twice when %s has two distinct roots, both between 0 and %s. So b^2 - 4ac > 0 gives 0 < k < %s. Twin of 2026 P1 Q12.' % (
                            lin, refl, tq, vtx, kc_t)))
    return out


# ---------------------------------------------------------------- 2026 P1 Q10: normal to y = ax/sqrt(bx^2 + c), area with y-axis
def fig_normal(a, b, c, x0, m, yq):
    f = lambda v: a * v / (b * v * v + c) ** 0.5
    xe = float(yq / -m)
    X1 = max(xe, x0) * 1.15
    F = svgfig.Frame(-0.55 * X1, X1, -0.35 * float(yq), float(yq) * 1.15, W=340, H=280)
    F.shade([(0, float(yq))] + [(x0 * i / 60, f(x0 * i / 60)) for i in range(61)][::-1][:1] + [(x0, f(x0))] +
            [(x0 * (60 - i) / 60, f(x0 * (60 - i) / 60)) for i in range(61)])
    F.axes()
    F.curve(f, -0.5 * X1, X1 * 0.98)
    lx0, lx1 = -0.12 * X1, min(X1 * 0.95, float((-0.25 * float(yq) - float(yq)) / m))
    F.line(lx0, float(yq + m * lx0), lx1, float(yq + m * lx1))
    F.vline(x0, 0, f(x0), dashed=True)
    F.label(x0 + 0.05 * X1, f(x0) - 0.03 * float(yq), 'P', anchor='start')
    F.label(0, float(yq), 'Q', dx=-12, dy=4)
    F.label(0.3 * x0, (float(yq) + f(0.5 * x0)) / 2, 'R')
    F.label(X1 * 0.92, f(X1 * 0.92), 'C', dy=-10)
    F.label(lx1, float(yq + m * lx1), 'l', dx=8)
    F.tick(x0, str(x0))
    return F.svg()


def f_normal_area():
    out = []
    for a, b, c, x0 in [(8, 3, 9, 3), (9, 8, 4, 2), (2, 3, 1, 1), (9, 2, 1, 2), (6, 3, 16, 4)]:
        f = a * x / sqrt(b * x ** 2 + c)
        y0 = f.subs(x, x0); assert y0.is_Rational
        g = simplify(diff(f, x)).subs(x, x0); assert g.is_Rational and g > 0
        m = -1 / g
        yq = y0 - m * x0
        # line ax + by + c = 0 with integers
        L = nsimplify(y - y0 - m * (x - x0))
        den = 1
        for t_ in (m, y0, yq): den = den * t_.q // __import__('math').gcd(den, t_.q)
        A_, B_, C_ = int(-m * den), den, int(-yq * den)
        g_ = __import__('math').gcd(__import__('math').gcd(A_, B_), abs(C_)); A_, B_, C_ = A_ // g_, B_ // g_, C_ // g_
        assert simplify(A_ * x + B_ * (m * (x - x0) + y0) + C_) == 0
        area = integrate(yq + m * x - f, (x, 0, x0)); assert area.is_Rational and area > 0
        # line above the curve on (0, x0)
        for t_ in [x0 * i / 10 for i in range(1, 10)]:
            assert float(yq + m * t_) > float(f.subs(x, t_))
        rev = Q_(a, b)
        yt = '%dx/√(%dx^2 + %d)' % (a, b, c) if b != 1 else '%dx/√(x^2 + %d)' % (a, c)
        q = (NC + 'Figure 1 shows a sketch of part of the curve C with equation\ny = %s\nThe point P lies on C and has x coordinate %d\n'
             'The line l, also shown in Figure 1, is the normal to C at P.') % (yt, x0)
        eq = '%s = 0' % poly_txt([(A_, 'x'), (B_, 'y'), (C_, '')])
        parts = [('Use calculus to find an equation for l. Give the answer in the form ax + by + c = 0, where a, b and c are integers.',
                  [['M1', 'quotient or product rule (or chain rule on (%dx^2 + %d)^(-1/2)) attempted' % (b, c)],
                   ['A1', 'correct derivative, any form'],
                   ['M1', 'substitutes x = %d to get the gradient %s and finds y = %s' % (x0, fr(g), fr(y0))],
                   ['dM1', 'uses the normal gradient %s with (%d, %s)' % (fr(m), x0, fr(y0))],
                   ['A1', eq]]),
                 ('The line l intersects the y-axis at the point Q. Write down the exact y coordinate of Q.',
                  [['B1ft', fr(yq)]]),
                 ('The region R, shown shaded in Figure 1, is bounded by C, l and the y-axis. Use algebraic integration to find the exact area of R.',
                  [['M1', 'integrates %s to k(%dx^2 + %d)^(1/2)' % (yt, b, c)],
                   ['A1', '%s(%dx^2 + %d)^(1/2)' % (fr(rev), b, c)],
                   ['M1', 'area under l from 0 to %d (trapezium or integration): %s' % (x0, fr(integrate(yq + m * x, (x, 0, x0))))],
                   ['dM1', 'subtracts the area under C, %s, using limits 0 and %d' % (fr(integrate(f, (x, 0, x0))), x0)],
                   ['A1', fr(area)]])]
        out.append(item('1.8.2 Definite integrals and areas', 'Area between a curve and a line', 1800, q, parts=parts, source='2026 P1 Q10',
                        diagram=fig_normal(a, b, c, x0, m, yq), tpl='mk26_normal_area',
                        expl='At x = %d the gradient of C is %s, so the normal has gradient %s through (%d, %s): %s, and Q = (0, %s). The area under C uses the reverse chain rule: ∫ %s dx = %s(%dx^2 + %d)^(1/2). Area of R = area under l from 0 to %d minus area under C = %s - %s = %s. Twin of 2026 P1 Q10.' % (
                            x0, fr(g), fr(m), x0, fr(y0), eq, fr(yq), yt, fr(rev), b, c, x0, fr(integrate(yq + m * x, (x, 0, x0))), fr(integrate(f, (x, 0, x0))), fr(area))))
    return out


# ---------------------------------------------------------------- 2026 P2 Q13: implicit curve, normal gradient a + b sqrt2 at a surd point
def f_implicit_surd():
    out = []
    found = []
    for al, be, ga, de, r1, s1, r2, s2 in itertools.product([-3, -2, 2, 3], [-2, -1, 1, 2], range(-6, 7), range(-6, 7), [1, 2, 3, -1, -2], [1, 2, 3, 4, -2], [2, 3, 4, 5, 6], [Q_(1, 2), Q_(-1, 2), Q_(3, 2), Q_(-3, 2), 1, -1, 2]):
        irr = 2 * r1 * s1 + al * 2 * r2 * s2 + be * (r1 * s2 + r2 * s1) + ga * s1 + de * s2
        if irr != 0 or ga == 0 or de == 0: continue
        found.append((al, be, ga, de, r1, s1, r2, s2))
    import random
    random.seed(2026)
    random.shuffle(found)
    used = set()
    for al, be, ga, de, r1, s1, r2, s2 in found:
        if len(out) == 5: break
        if (al, be) in used: continue
        X0, Y0 = r1 + s1 * sqrt(2), r2 + s2 * sqrt(2)
        Fpoly = x ** 2 + al * y ** 2 + be * x * y + ga * x + de * y
        eps = -expand(Fpoly.subs({x: X0, y: Y0}))
        if not eps.is_Integer or eps == 0 or abs(eps) > 120: continue
        F = Fpoly + eps
        Fx, Fy = diff(F, x), diff(F, y)
        fxv, fyv = expand(Fx.subs({x: X0, y: Y0})), expand(Fy.subs({x: X0, y: Y0}))
        if fxv == 0 or fyv == 0: continue
        ng = radsimp(fyv / fxv)
        ng = expand(ng)
        bb = ng.coeff(sqrt(2)); aa = simplify(ng - bb * sqrt(2))
        if not (aa.is_Rational and bb.is_Rational) or aa == 0 or bb == 0: continue
        if aa.q > 30 or bb.q > 30 or abs(aa.p) > 60 or abs(bb.p) > 60: continue
        assert simplify(aa + bb * sqrt(2) - (-1 / (-fxv / fyv))) == 0
        used.add((al, be))
        dydx = -Fx / Fy
        num_t = poly_txt([(-2, 'x'), (-be, 'y'), (-ga, '')]); den_t = poly_txt([(2 * al, 'y'), (be, 'x'), (de, '')])
        eqt = poly_txt([(1, 'x^2'), (al, 'y^2'), (be, 'xy'), (ga, 'x'), (de, 'y'), (eps, '')]) + ' = 0'
        Pt = 'P(%s, %s)' % (rt2(r1, s1), rt2(r2, s2))
        q = NC + 'The curve C has equation\n%s' % eqt
        parts = [('Find an expression for dy/dx in terms of x and y.',
                  [['M1', 'implicit differentiation: y^2 term to ky dy/dx'],
                   ['A1', '2x, %s, %s and %s correct' % (co(2 * al, 'y dy/dx'), fr(ga), co(de, 'dy/dx'))],
                   ['M1', 'product rule on %s' % co(be, 'xy')],
                   ['dM1', 'collects the dy/dx terms and factorises'],
                   ['A1', 'dy/dx = (%s)/(%s) o.e.' % (num_t, den_t)]]),
                 ('The point %s lies on C. Show that the gradient of the normal to C at P is a + b√2 where a and b are fully simplified rational numbers to be found.' % Pt,
                  [['M1', 'substitutes the coordinates of P into their dy/dx'],
                   ['dM1', 'uses the normal gradient -dx/dy and rationalises the denominator'],
                   ['A1', '%s' % rt2(aa, bb)]])]
        out.append(item('1.7.4 Implicit and parametric', 'Implicit differentiation', 1780, q, parts=parts, source='2026 P2 Q13', tpl='mk26_implicit_surd',
                        expl='Differentiate term by term: %s needs the product rule. dy/dx = (%s)/(%s). At P this is %s, so the normal gradient is the negative reciprocal; rationalising gives %s. Twin of 2026 P2 Q13.' % (
                            co(be, 'xy'), num_t, den_t, '(%s)/(%s)' % (rt2(*sr(-fxv)), rt2(*sr(fyv))), rt2(aa, bb))))
    assert len(out) == 5
    return out


FAMILIES = [f_sub_root, f_mod_recip, f_normal_area, f_implicit_surd]
TPL_RATE = {'mk26_sub_root': 1800, 'mk26_mod_recip': 1920, 'mk26_normal_area': 1800, 'mk26_implicit_surd': 1780}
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
