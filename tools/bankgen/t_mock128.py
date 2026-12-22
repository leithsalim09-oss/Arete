"""Maths mock bank: 1.2.8 Transformations (22 Dec 2026).
Twins of the real "transformations of one point" questions not twinned before: 2022 P1 Q1 (three maps, the last
combined), 2024 P2 Q3 ((i)(ii)(iii), one with a reflection) and 2026 P1 Q1 (two combined maps). The other real 1.2.8
questions are twinned where they were built first: 2019 P1 Q5 and 2025 P1 Q1 in 1.2.7, 2021 Nov P2 Q11 and
2025 P1 Q7 in 1.2.6. Spec 2.8 fill (docs/maths-spec-coverage.md): sketching y = f(x + a), af(x) from a figure with
turning points; one transformation described two ways (exponential, log and power graphs); a sin(bx) + d built from
y = sin x; a quadratic as a translation of y = x^2 then stretched or reflected. Every answer is checked with sympy."""
import math
import re
from sympy import Rational as Q_, symbols, expand, nsimplify, Poly, diff, solve, sin, cos, exp, log, simplify, E as e_, pi
from core import Q, text_key
import svgfig
from t_mock184 import fr, co, poly_txt

x = symbols('x', real=True)
T = '1.2.8 Transformations'
TG, CT = 'Transformations of graphs', 'Combined transformations'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def pt(p): return '(%s, %s)' % (fr(p[0]), fr(p[1]))


def fx(k=1, inner='x', c=0):
    """k f(inner) + c as text"""
    s_ = ('f(%s)' % inner) if k == 1 else ('-f(%s)' % inner) if k == -1 else ('%sf(%s)' % (fr(k) if nsimplify(k).q == 1 else '(%s)' % fr(k), inner))
    if c: s_ += ' %s %s' % ('+' if c > 0 else '-', fr(abs(c)))
    return s_


def lin(a, b):
    """inner a x + b as text: 2x, x - 2, -x, x + 3"""
    return poly_txt([(a, 'x'), (b, '')])


# maps: (text, function of (X, Y))
def T_shift_y(c): return ('y = ' + fx(1, 'x', c), lambda P: (P[0], P[1] + c))
def T_shift_x(c): return ('y = ' + fx(1, lin(1, -c)), lambda P: (P[0] + c, P[1]))
def T_str_y(k): return ('y = ' + fx(k), lambda P: (P[0], k * P[1]))
def T_str_x(k): return ('y = ' + fx(1, lin(k, 0)), lambda P: (Q_(P[0], 1) / k, P[1]))
def T_mod(): return ('y = |f(x)|', lambda P: (P[0], abs(P[1])))
def T_refx(): return ('y = f(-x)', lambda P: (-P[0], P[1]))
def T_comb(k, c, d): return ('y = ' + fx(k, lin(1, -c), d), lambda P: (P[0] + c, k * P[1] + d))
def T_comb_x(a, d): return ('y = ' + fx(1, lin(a, 0), d), lambda P: (Q_(P[0], 1) / a, P[1] + d))
def T_comb_refl(k, d): return ('y = ' + fx(k, '-x', d), lambda P: (-P[0], k * P[1] + d))
def T_comb_sx(k, a): return ('y = ' + fx(k, lin(a, 0)), lambda P: (Q_(P[0], 1) / a, k * P[1]))


def f_point():
    out = []
    # 2022 P1 Q1 layout: (a) 1, (b) 1, (c) 2
    for P, a_, b_, c_ in [((-3, -4), T_shift_y(3), T_mod(), T_comb(2, 3, 1)), ((-1, -6), T_shift_y(-2), T_mod(), T_comb(3, -2, 4)),
                          ((-4, -2), T_shift_x(3), T_mod(), T_comb(4, 1, -3)), ((-5, -3), T_str_y(2), T_mod(), T_comb(2, 4, 5)),
                          ((-2, -7), T_shift_y(5), T_mod(), T_comb(-2, 1, 3)), ((-6, -1), T_shift_x(-2), T_mod(), T_comb(5, -1, -2)),
                          ((-3, -8), T_str_y(3), T_mod(), T_comb(Q_(1, 2), 2, 1))]:
        parts = []
        for tr, marks in [(a_, 1), (b_, 1), (c_, 2)]:
            img = tr[1](P)
            sch = [['B1', pt(img)]] if marks == 1 else [['M1', 'one coordinate correct'], ['A1', pt(img)]]
            parts.append((tr[0], sch))
        q_ = ('The point P%s lies on the curve with equation y = f(x), x ∈ ℝ\nFind the point to which P is mapped, when the curve with equation y = f(x) is transformed to the curve with equation' % pt(P))
        out.append(item(CT, 1600, q_, parts=parts, source='2022 P1 Q1', tpl='mk128_point',
                        expl='Changes inside the bracket act on x the opposite way to how they look; changes outside act on y as written. %s' % (
                            ' '.join('%s sends P to %s.' % (tr[0], pt(tr[1](P))) for tr, _ in [(a_, 1), (b_, 1), (c_, 2)]))))
    # 2024 P2 Q3 layout: (i) (ii) (iii), 4 marks in all
    for P, a_, b_, c_ in [((4, -3), T_shift_x(3), T_str_x(2), T_comb_refl(2, 5)), ((2, -5), T_shift_x(-1), T_str_x(4), T_comb_refl(3, 4)),
                          ((6, -1), T_shift_x(2), T_str_x(3), T_comb_refl(-2, 1)), ((5, -4), T_shift_x(4), T_str_x(2), T_comb_refl(2, 7)),
                          ((3, -6), T_shift_x(-3), T_str_x(Q_(1, 2)), T_comb_refl(Q_(1, 3), 2)), ((8, -2), T_shift_x(1), T_str_x(4), T_comb_refl(4, -3)),
                          ((-3, 4), T_shift_x(2), T_str_x(3), T_comb_refl(-1, 6))]:
        imgs = [t_[1](P) for t_ in (a_, b_, c_)]
        q_ = ('The point P%s lies on the curve with equation y = f(x)\nFind the coordinates of the point to which P is mapped when the curve with equation y = f(x) is transformed to the curve with equation\n'
              '(i) %s\n(ii) %s\n(iii) %s' % (pt(P), a_[0], b_[0], c_[0]))
        sch = [['B1', '(i) %s' % pt(imgs[0])], ['B1', '(ii) %s' % pt(imgs[1])], ['M1', '(iii) one coordinate correct'], ['A1', '(iii) %s' % pt(imgs[2])]]
        out.append(item(CT, 1600, q_, scheme=sch, source='2024 P2 Q3', tpl='mk128_point',
                        expl='(i) %s, (ii) %s, (iii) %s. In (iii) the -x reflects in the y-axis first, then the y coordinate is stretched and moved.' % tuple(pt(v) for v in imgs)))
    # 2026 P1 Q1 layout: two combined maps, 2 + 2
    for P, a_, b_ in [((-6, 3), T_comb_sx(3, 2), T_comb(1, -4, -3)), ((-4, 2), T_comb_sx(5, 2), T_comb(1, -2, 4)), ((9, -2), T_comb_sx(2, 3), T_comb(1, 5, -1)),
                      ((-8, 4), T_comb_sx(-3, 4), T_comb(1, 3, 2)), ((6, 5), T_comb_sx(2, 3), T_comb(1, -5, -6)), ((-10, -3), T_comb_sx(4, 2), T_comb(1, 6, 3))]:
        imgs = [a_[1](P), b_[1](P)]
        q_ = 'The point P%s lies on the curve with equation y = f(x)\nState the coordinates of the point to which P is mapped when the curve with equation y = f(x) is transformed to the curve with equation' % pt(P)
        parts = [(a_[0], [['B1', 'one coordinate correct'], ['B1', pt(imgs[0])]]), (b_[0], [['B1', 'one coordinate correct'], ['B1', pt(imgs[1])]])]
        out.append(item(CT, 1600, q_, parts=parts, source='2026 P1 Q1', tpl='mk128_point',
                        expl='%s halves or divides the x coordinate and multiplies the y coordinate: %s. %s moves the point: %s.' % (a_[0], pt(imgs[0]), b_[0], pt(imgs[1]))))
    return out


# ---------------------------------------------------------------- spec: sketch from a figure with turning points
def f_sketch():
    out = []
    for a, m1, m2, d, sh, k in [(1, -1, 1, 3, 2, 3), (2, -1, 1, 1, -3, 2), (1, -2, 0, 5, 1, 2), (1, 0, 2, 2, -2, 3),
                                (2, -2, 0, 1, 3, 2), (1, -1, 3, 9, 2, 2), (1, -3, 1, 20, -1, 2), (2, 0, 2, 4, 4, 3)]:
        f = expand(a * (x ** 3 - Q_(3, 2) * (m1 + m2) * x ** 2 + 3 * m1 * m2 * x) + d)
        assert set(solve(diff(f, x), x)) == {m1, m2}
        A = (m1, f.subs(x, m1)); B = (m2, f.subs(x, m2))
        if not all(nsimplify(v).q == 1 for v in (A[1], B[1])): continue
        # figure: the curve, with the max A and min B marked, coordinates given in text
        lo, hi = min(m1, m2) - 1.6, max(m1, m2) + 1.6
        fl = lambda t, f=f: float(f.subs(x, t))
        ys = [fl(lo + (hi - lo) * i / 100) for i in range(101)]
        F = svgfig.Frame(min(lo, -0.5), max(hi, 0.5), min(min(ys), -1), max(ys) * 1.1 + 0.5, W=340, H=240)
        F.axes(); F.curve(fl, lo, hi)
        F.dot(float(A[0]), float(A[1])); F.label(float(A[0]), float(A[1]), 'A', dy=-8)
        F.dot(float(B[0]), float(B[1])); F.label(float(B[0]), float(B[1]), 'B', dy=18)
        A2 = (A[0] + sh, A[1]); B2 = (B[0] + sh, B[1])
        A3 = (A[0], k * A[1]); B3 = (B[0], k * B[1])
        lo_k, hi_k = B[1], A[1]
        # three roots check for f(x) = c between the turning values
        cmid = (lo_k + hi_k) / 2
        assert len([r for r in Poly(f - cmid, x).nroots() if abs(complex(r).imag) < 1e-9]) == 3
        q_ = ('Figure 1 shows a sketch of the curve with equation y = f(x).\nThe curve has a maximum turning point at A%s and a minimum turning point at B%s.' % (pt(A), pt(B)))
        sh_txt = fx(1, lin(1, -sh))
        parts = [('Sketch the curve with equation\ny = %s\nOn your sketch state the coordinates of the turning points.' % sh_txt,
                  [['B1', 'same shape moved %d unit%s %s' % (abs(sh), '' if abs(sh) == 1 else 's', 'right' if sh > 0 else 'left')], ['B1', 'turning points %s and %s' % (pt(A2), pt(B2))]]),
                 ('Sketch the curve with equation\ny = %s\nOn your sketch state the coordinates of the turning points.' % fx(k),
                  [['B1', 'stretch parallel to the y-axis, same x values'], ['B1', 'turning points %s and %s' % (pt(A3), pt(B3))]]),
                 ('Find the range of values of k for which the equation f(x) = k has three distinct real roots.',
                  [['M1', 'uses the y coordinates of A and B'], ['A1', '%s < k < %s' % (fr(lo_k), fr(hi_k))]])]
        out.append(item(TG, 1650, q_, parts=parts, diagram=F.svg(), source='Spec 2.8 (sketching y = f(x + a), af(x); layout of 2025 P1 Q7)', tpl='mks_trans_sketch',
                        expl='y = %s moves every point %s, so the turning points go to %s and %s. y = %s multiplies y coordinates by %d: %s and %s. A horizontal line y = k meets the curve 3 times only between the turning values, %s < k < %s.' % (
                            sh_txt, '%d right' % sh if sh > 0 else '%d left' % -sh, pt(A2), pt(B2), fx(k), k, pt(A3), pt(B3), fr(lo_k), fr(hi_k))))
    return out


# ---------------------------------------------------------------- spec: one map, two descriptions
def f_describe():
    out = []
    cases = [
        ('f(x) = e^x', 'g(x) = e^(x + 3)', exp(x), exp(x + 3), 'a translation by the vector (-3, 0)', 'a stretch parallel to the y-axis, scale factor e^3', 'e^(x + 3) = e^3 × e^x'),
        ('f(x) = e^x', 'g(x) = e^(x - 2)', exp(x), exp(x - 2), 'a translation by the vector (2, 0)', 'a stretch parallel to the y-axis, scale factor e^(-2)', 'e^(x - 2) = e^(-2) × e^x'),
        ('f(x) = ln x, x > 0', 'g(x) = ln 4x, x > 0', log(x), log(4 * x), 'a stretch parallel to the x-axis, scale factor 1/4', 'a translation by the vector (0, ln 4)', 'ln 4x = ln 4 + ln x'),
        ('f(x) = ln x, x > 0', 'g(x) = ln(x/3), x > 0', log(x), log(x / 3), 'a stretch parallel to the x-axis, scale factor 3', 'a translation by the vector (0, -ln 3)', 'ln(x/3) = ln x - ln 3'),
        ('f(x) = 2^x', 'g(x) = 2^(x + 3)', 2 ** x, 2 ** (x + 3), 'a translation by the vector (-3, 0)', 'a stretch parallel to the y-axis, scale factor 8', '2^(x + 3) = 2^3 × 2^x = 8 × 2^x'),
        ('f(x) = 3^x', 'g(x) = 9 × 3^x', 3 ** x, 9 * 3 ** x, 'a stretch parallel to the y-axis, scale factor 9', 'a translation by the vector (-2, 0)', '9 × 3^x = 3^2 × 3^x = 3^(x + 2)'),
        ('f(x) = x^2', 'g(x) = 9x^2', x ** 2, 9 * x ** 2, 'a stretch parallel to the y-axis, scale factor 9', 'a stretch parallel to the x-axis, scale factor 1/3', '9x^2 = (3x)^2'),
        ('f(x) = x^3', 'g(x) = 8x^3', x ** 3, 8 * x ** 3, 'a stretch parallel to the y-axis, scale factor 8', 'a stretch parallel to the x-axis, scale factor 1/2', '8x^3 = (2x)^3'),
    ]
    for ftxt, gtxt, f, g, d1, d2, why in cases:
        # check both descriptions numerically
        def apply(desc, h):
            m = re.match(r'a translation by the vector \((.+), (.+)\)', desc)
            if m:
                tx = nsimplify(m.group(1)); ty = log(3) * -1 if m.group(2) == '-ln 3' else log(4) if m.group(2) == 'ln 4' else nsimplify(m.group(2))
                return h.subs(x, x - tx) + ty
            m = re.match(r'a stretch parallel to the (x|y)-axis, scale factor (.+)', desc)
            sf = m.group(2).replace('e^3', 'exp(3)').replace('e^(-2)', 'exp(-2)')
            from sympy import sympify
            sf = sympify(sf)
            return h * sf if m.group(1) == 'y' else h.subs(x, x / sf)
        for dsc in (d1, d2):
            assert simplify(apply(dsc, f) - g) == 0, (gtxt, dsc)
        q_ = 'The curve C₁ has equation y = %s\nThe curve C₂ has equation y = %s' % (ftxt.split('=', 1)[1].strip(), gtxt.split('=', 1)[1].strip())
        first, second = ('translation', 'stretch') if d1.startswith('a translation') else ('stretch', 'translation') if d2.startswith('a translation') else ('stretch parallel to the y-axis', 'stretch parallel to the x-axis')
        parts = [('Describe fully the single %s that maps C₁ onto C₂.' % first, [['M1', d1.split(',')[0].split(' by')[0]], ['A1', d1]]),
                 ('Show that C₁ can also be mapped onto C₂ by a single %s, and describe it fully.' % second, [['M1', 'rewrites: %s' % why], ['A1', d2]])]
        out.append(item(TG, 1690, q_, parts=parts, source='Spec 2.8 (describe a transformation; layout of 2019 P1 Q5(c))', tpl='mks_trans_describe',
                        expl='%s. So C₂ is %s, and also %s.' % (why, d1, d2)))
    return out


# ---------------------------------------------------------------- spec: a sin(bx) + d from y = sin x
def f_trig():
    out = []
    for fn, a, b, d in [('sin', 3, 2, 1), ('cos', 2, 3, -1), ('sin', 4, Q_(1, 2), 2), ('cos', 5, 2, 3), ('sin', 2, 4, -3), ('cos', 3, Q_(1, 2), 1),
                        ('sin', 5, 3, 2), ('cos', 4, 4, -2)]:
        F = sin if fn == 'sin' else cos
        D = pi / 180
        yv = a * F(b * x * D) + d
        bt = fr(b) if nsimplify(b).q == 1 else '(%s)' % fr(b)
        btxt = ('%sx' % bt) if b != 1 else 'x'
        if nsimplify(b).q != 1: btxt = '(x/%d)' % nsimplify(b).q
        eq = 'y = %d %s %s %s %d' % (a, fn, btxt, '+' if d > 0 else '-', abs(d))
        period = Q_(360, 1) / b
        # first maximum for x > 0
        xm = (Q_(90, 1) / b) if fn == 'sin' else period
        assert simplify(yv.subs(x, xm) - (a + d)) == 0
        # any larger value? scan
        from sympy import lambdify
        fl = lambdify(x, yv, 'math'); mx = max(fl(t / 8) for t in range(0, 2881))
        assert abs(mx - (a + d)) < 1e-9
        q_ = 'The curve C has equation\n%s,   0° <= x <= 360°' % eq
        sf_x = fr(Q_(1, 1) / b)
        parts = [('Describe fully a sequence of three transformations that map the curve y = %s x onto C.' % fn,
                  [['B1', 'stretch parallel to the x-axis, scale factor %s' % sf_x], ['B1', 'stretch parallel to the y-axis, scale factor %d' % a],
                   ['B1', 'translation by (0, %d) (after the stretches)' % d]]),
                 ('State the maximum value of y and the coordinates of the first maximum point on C for x > 0', [['B1', 'maximum %d' % (a + d)], ['B1', '(%s°, %d)' % (fr(xm), a + d)]]),
                 ('State the period of C.', [['B1', '%s°' % fr(period)]])]
        out.append(item(TG, 1660, q_, parts=parts, source='Spec 2.8 with 5.3 (combinations of transformations on a trig graph)', tpl='mks_trans_trig',
                        expl='%s x → %s %s is a stretch parallel to the x-axis with scale factor %s; multiplying by %d stretches parallel to the y-axis; adding %d translates by (0, %d). The maximum is %d + %d = %d, first at x = %s°, and the period is 360° ÷ %s = %s°.' % (
                            fn, fn, btxt, sf_x, a, d, d, a, d, a + d, fr(xm), fr(b), fr(period))))
    return out


# ---------------------------------------------------------------- spec: a quadratic as a translation of y = x^2
def f_quad():
    out = []
    for p, q, act, k in [(-6, 11, 'stretch', 3), (4, 9, 'reflect', None), (-8, 19, 'stretch', 2), (10, 27, 'reflect', None),
                         (-2, 7, 'stretch', 4), (6, 5, 'reflect', None), (-4, 1, 'stretch', 2), (8, 20, 'reflect', None)]:
        f = x ** 2 + p * x + q
        h = Q_(-p, 2); c = q - h * h
        assert expand((x - h) ** 2 + c - f) == 0
        if act == 'stretch':
            g = expand(k * f); tp = (h, k * c); how = 'stretched parallel to the y-axis with scale factor %d' % k
        else:
            g = expand(-f); tp = (h, -c); how = 'reflected in the x-axis'
        assert set(solve(diff(g, x), x)) == {h} and g.subs(x, h) == tp[1]
        gt = 'y = ' + poly_txt([(g.coeff(x, 2), 'x^2'), (g.coeff(x, 1), 'x'), (g.coeff(x, 0), '')])
        sq = '(x %s %s)^2 %s %s' % ('-' if h > 0 else '+', fr(abs(h)), '+' if c >= 0 else '-', fr(abs(c)))
        q_ = 'The curve C has equation y = %s' % poly_txt([(1, 'x^2'), (p, 'x'), (q, '')])
        parts = [('Write %s in the form (x + a)^2 + b, where a and b are integers to be found.' % poly_txt([(1, 'x^2'), (p, 'x'), (q, '')]),
                  [['M1', '(x %s %s)^2 ...' % ('-' if h > 0 else '+', fr(abs(h)))], ['A1', sq]]),
                 ('Describe fully the single transformation that maps the curve with equation y = x^2 onto C.', [['B1', 'translation'], ['B1ft', 'by the vector (%s, %s)' % (fr(h), fr(c))]]),
                 ('The curve C is %s to give the curve D.\nFind an equation for D in the form y = px^2 + qx + r, and state the coordinates of the turning point of D.' % how,
                  [['M1', 'multiplies f(x) by %s' % (k if act == 'stretch' else -1)], ['A1', gt], ['B1', 'turning point %s' % pt(tp)]])]
        out.append(item(TG, 1620, q_, parts=parts, source='Spec 2.8 (translation and stretch of a quadratic; layout of 2019 P1 Q5)', tpl='mks_trans_quad',
                        expl='Completing the square gives %s, so C is y = x^2 translated by (%s, %s). D is C %s: %s with turning point %s.' % (
                            sq, fr(h), fr(c), how, gt, pt(tp))))
    return out


FAMILIES = [f_point, f_sketch, f_describe, f_trig, f_quad]
TPL_RATE = {'mk128_point': 1600, 'mks_trans_sketch': 1650, 'mks_trans_describe': 1690, 'mks_trans_trig': 1660, 'mks_trans_quad': 1620}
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
