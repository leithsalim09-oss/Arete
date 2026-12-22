"""Maths mock bank: 1.7.0 First principles, second derivative (22 Dec 2026).
Twins of the real 9MA0 first principles questions (2024 P1 Q4, 2022 P2 Q4, 2026 P2 Q6, 2023 P1 Q12, 2018 P2 Q9), same
wording, marks and scheme as the real ones. The other real 1.7.0 questions are twinned where they were built first
(2018 P1 Q2, 2021 Nov P2 Q5, 2023 P2 Q1, 2024 P2 Q1 in 1.7.2; 2020 Nov P1 Q15 in 1.7.4), so they are not repeated.
Spec 7.1 bullets no real paper has asked get spec-fill families (docs/maths-spec-coverage.md): the gradient of a chord
tending to the tangent, sketching y = f'(x) from y = f(x), and stationary points where f''(x) = 0.
Every answer is checked with sympy."""
import math
from sympy import Rational as Q_, symbols, expand, diff, solve, simplify, limit, sin, cos, factor, Poly, nsimplify
from core import Q, text_key
import svgfig
from t_mock184 import fr, co, poly_txt

x, h = symbols('x h', real=True)
T = '1.7.0 First principles, second derivative'
FP, SD = 'First principles', 'Second derivative'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    def tidy(s_):
        return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def P(e):
    """polynomial in x as exam text"""
    pe = Poly(expand(e), x)
    return poly_txt([(pe.coeff_monomial(x ** i), 'x^%d' % i if i > 1 else 'x' if i == 1 else '') for i in range(pe.degree(), -1, -1)])


def Ph(e):
    """expression in x and h as exam text, ascending powers of h: 12 + 6h + h^2, 2x + h"""
    pe = Poly(expand(e), h)
    out = ''
    for i in range(0, pe.degree() + 1):
        c = nsimplify(pe.coeff_monomial(h ** i))
        if c == 0: continue
        body = 'h^%d' % i if i > 1 else 'h' if i == 1 else ''
        if c.free_symbols:
            ct = P(c)
            neg = False
            if len(Poly(c, x).terms()) > 1: t_ = ('(%s)%s' % (ct, body)) if body else ct
            else:
                neg = ct.startswith('-'); ct = ct.lstrip('-')
                t_ = ct + body
        else:
            neg = c < 0; a = abs(c)
            t_ = (fr(a) if (a != 1 or not body) else '') + body
            if '/' in fr(a) and body: t_ = '(%s)%s' % (fr(a), body)
        out += ('-' + t_ if neg else t_) if not out else ((' - ' if neg else ' + ') + t_)
    return out


# ---------------------------------------------------------------- 2024 P1 Q4 / 2022 P2 Q4: first principles for a x^2 (+ b x)
def f_fp_quad():
    out = []
    for a, b, src in [(1, 0, '2024 P1 Q4'), (2, 0, '2022 P2 Q4'), (3, 0, '2024 P1 Q4'), (4, 0, '2022 P2 Q4'), (5, 0, '2022 P2 Q4'),
                      (1, 3, '2024 P1 Q4'), (2, -5, '2022 P2 Q4'), (3, 4, '2022 P2 Q4')]:
        f = a * x ** 2 + b * x
        dq = expand((f.subs(x, x + h) - f) / h)
        assert limit(dq, h, 0) == diff(f, x)
        ft, dt = P(f), P(diff(f, x))
        q = 'Given that\ny = %s\nuse differentiation from first principles to show that\ndy/dx = %s' % (ft, dt)
        num = expand(f.subs(x, x + h) - f)
        sch = [['B1', 'gives or implies (%s)/h' % ((('%s(x + h)^2' % ('' if a == 1 else a)) + ('' if b == 0 else ' %s %s(x + h)' % ('+' if b > 0 else '-', '' if abs(b) == 1 else abs(b))) + ' - (' + ft + ')') if b else '%s(x + h)^2 - %s' % ('' if a == 1 else a, ft))],
               ['M1', 'expands and simplifies to %s, i.e. %s' % (Ph(num) + ' over h', Ph(dq))],
               ['A1*', 'as h → 0, %s → %s so dy/dx = %s cso' % (Ph(dq), dt, dt)]]
        out.append(item(FP, 1600, q, scheme=sch, source=src, tpl='mk170_fp_quad',
                        expl='Write the gradient of the chord from x to x + h, ((%s evaluated at x + h) - (%s))/h. The x^2 terms cancel, leaving %s, and as h → 0 this tends to %s. Twin of %s.' % (ft, ft, Ph(dq), dt, src)))
    return out


# ---------------------------------------------------------------- 2026 P2 Q6: first principles for k x^3
def f_fp_cubic():
    out = []
    for a, b in [(5, 0), (2, 0), (4, 0), (3, 0), (1, 2), (2, -3)]:
        f = a * x ** 3 + b * x
        dq = expand((f.subs(x, x + h) - f) / h)
        assert limit(dq, h, 0) == diff(f, x)
        ft, dt = P(f), P(diff(f, x))
        q = 'Given that\ny = %s\nuse differentiation from first principles to show that\ndy/dx = %s' % (ft, dt)
        sch = [['B1', 'gives or implies (%s(x + h)^3%s - (%s))/h' % ('' if a == 1 else a, '' if b == 0 else ' %s %s(x + h)' % ('+' if b > 0 else '-', '' if abs(b) == 1 else abs(b)), ft)],
               ['M1', 'expands (x + h)^3 = x^3 + 3x^2 h + 3xh^2 + h^3'],
               ['A1', 'simplifies to %s' % Ph(dq)],
               ['A1*', 'as h → 0, dy/dx = %s cso' % dt]]
        out.append(item(FP, 1640, q, scheme=sch, source='2026 P2 Q6', tpl='mk170_fp_cubic',
                        expl='Expand (x + h)^3, cancel the x^3 terms and divide by h to get %s. Every term with h vanishes as h → 0, leaving %s. Twin of 2026 P2 Q6.' % (Ph(dq), dt)))
    return out


# ---------------------------------------------------------------- 2023 P1 Q12 / 2018 P2 Q9: first principles for sin and cos
def f_fp_trig():
    out = []
    for fn, k, src in [('sin', 1, '2023 P1 Q12'), ('cos', 1, '2018 P2 Q9'), ('sin', 3, '2023 P1 Q12'), ('cos', 2, '2018 P2 Q9'),
                       ('sin', 4, '2023 P1 Q12'), ('cos', 5, '2018 P2 Q9'), ('sin', 2, '2023 P1 Q12'), ('cos', 3, '2018 P2 Q9')]:
        F = sin if fn == 'sin' else cos
        f = k * F(x)
        d = diff(f, x)
        kk = '' if k == 1 else '%d ' % k
        ft = '%s%s x' % (kk, fn)
        dt = ('%scos x' % kk) if fn == 'sin' else ('-%ssin x' % kk)
        add = 'sin(A ± B) ≡ sin A cos B ± cos A sin B' if fn == 'sin' else 'cos(A ± B) ≡ cos A cos B ∓ sin A sin B'
        q = ('Given that x is measured in radians, prove, from first principles, that the derivative of %s is %s\n'
             'You may assume the formula for %s and that as h → 0, (sin h)/h → 1 and (cos h - 1)/h → 0') % (ft, dt, add.split(' ≡')[0].replace('(A ± B)', '(A ± B)'), ) if fn == 'cos' else (
            'f(x) = %s\nwhere x is measured in radians.\nUse differentiation from first principles to show that f\'(x) = %s\n'
            'You may use without proof the formula\n%s\nand that, as h → 0\n(sin h)/h → 1   and   (cos h - 1)/h → 0') % (ft, dt, add)
        if fn == 'sin':
            grp = '%ssin x((cos h - 1)/h) + %scos x((sin h)/h)' % (kk, kk)
        else:
            grp = '%scos x((cos h - 1)/h) - %ssin x((sin h)/h)' % (kk, kk)
        sch = [['B1', 'gives or implies (%s%s(x + h) - %s%s x)/h' % (kk, fn, kk, fn)],
               ['M1', 'uses the %s formula to expand %s(x + h)' % ('sine' if fn == 'sin' else 'cosine', fn)],
               ['M1', 'groups the terms: %s' % grp],
               ['A1', 'uses both limits: (cos h - 1)/h → 0 and (sin h)/h → 1'],
               ['A1*', 'concludes that as h → 0, the gradient → %s, so the derivative is %s cso' % (dt, dt)]]
        assert simplify(d - (k * cos(x) if fn == 'sin' else -k * sin(x))) == 0
        out.append(item(FP, 1720, q, scheme=sch, source=src, tpl='mk170_fp_trig',
                        expl='Expand %s(x + h) with the addition formula, then put the %s x terms together and the %s x terms together: %s. As h → 0 the first bracket → 0 and the second → 1, so the gradient tends to %s. The "as h → 0" statement is needed for the last mark. Twin of %s.' % (
                            fn, fn, 'cos' if fn == 'sin' else 'sin', grp, dt, src)))
    return out


# ---------------------------------------------------------------- Spec 7.1: gradient of a chord PQ tending to the tangent
def f_chord():
    out = []
    for a, b, c, x0 in [(1, 0, 0, 2), (2, -3, 0, 2), (1, 0, 1, 3), (3, 1, 0, -1), (1, -2, 4, 3), (2, 0, -5, 2)]:
        # y = a x^3 + b x^2 + c x ... keep cubic or quadratic
        f = a * x ** 3 + b * x ** 2 + c if a != 3 else a * x ** 2 + b * x
        y0 = f.subs(x, x0)
        g = expand((f.subs(x, x0 + h) - y0) / h)
        m = diff(f, x).subs(x, x0)
        assert g.subs(h, 0) == m
        ft = P(f)
        q = 'The curve C has equation y = %s\nThe point P(%d, %s) lies on C.\nThe point Q, with x coordinate %d + h, also lies on C, where h ≠ 0' % (ft, x0, fr(y0), x0)
        q = q.replace('%d + h' % x0, '(%d + h)' % x0 if x0 < 0 else '%d + h' % x0)
        gt = Ph(g)
        parts = [('Show that the gradient of the line segment PQ is\n%s' % gt,
                  [['M1', 'finds the y coordinate of Q, %s, and uses (y_Q - %s)/h' % (('a(%d + h)^3' % x0) if False else 'f(%s + h)' % x0, fr(y0) if y0 >= 0 else '(%s)' % fr(y0))],
                   ['M1', 'expands and simplifies the numerator'],
                   ['A1*', gt + ' cso']]),
                 ('Explain how the answer to part (a) can be used to find the gradient of C at P, and state its value.',
                  [['B1', 'as h → 0, Q → P and the gradient of PQ tends to the gradient of the tangent at P'],
                   ['B1', 'gradient = %s' % fr(m)]])]
        out.append(item(FP, 1600, q, parts=parts, source='Spec 7.1 (gradient of the tangent as a limit)', tpl='mks_chord',
                        expl='The chord gradient is (f(%d + h) - f(%d))/h = %s. As Q slides towards P, h → 0, every h term vanishes and the chord becomes the tangent, gradient %s. Spec 7.1 names the gradient of the tangent as a limit; the layout follows 2024 P1 Q4 (first principles for x^2).' % (
                            x0, x0, gt, fr(m))))
    return out


# ---------------------------------------------------------------- Spec 7.1: sketch y = f'(x) from y = f(x)
def f_gradfn():
    out = []
    # cubic y = k(x - r1)(x - r2)(x - r3) + d with integer stationary points p < q
    V = [(1, -1, 3), (-1, 0, 4), (1, -3, 1), (-1, -2, 2), (1, 0, 2), (-1, -4, 0), (1, 1, 5), (-1, -1, 3)]
    for sgn, p, q_ in V:
        fp = sgn * 3 * (x - p) * (x - q_)
        f = expand(sum([0]) + 0) + 0
        from sympy import integrate
        f = integrate(expand(fp), x)
        f = f - f.subs(x, 0) + 2  # passes through (0, 2)
        ypmax, yqmax = f.subs(x, p), f.subs(x, q_)
        assert diff(f, x).subs(x, p) == 0 and diff(f, x).subs(x, q_) == 0
        f0p = expand(fp).subs(x, 0)
        mn = (p + q_) / 2
        xs = [p - 1.6, q_ + 1.6]
        vals = [float(f.subs(x, xs[0] + (xs[1] - xs[0]) * i / 80)) for i in range(81)]
        lo, hi = min(vals + [0]), max(vals + [0])
        F = svgfig.Frame(min(xs[0], -0.5), max(xs[1], 0.5), lo - 0.12 * (hi - lo), hi + 0.12 * (hi - lo))
        F.axes(); F.curve(lambda w: float(f.subs(x, w)), xs[0], xs[1])
        for xv, yv in ((p, ypmax), (q_, yqmax)):
            F.dot(float(xv), float(yv))
            if xv != 0:
                F.vline(float(xv), 0, float(yv), dashed=True)
                if yv < 0: F.label(float(xv), 0, str(xv), it=False, dy=-7)
                else: F.tick(float(xv), str(xv))
        yl, yr = float(f.subs(x, xs[0])), float(f.subs(x, xs[1]))
        if yr >= yl: F.label(xs[1], yr, 'y = f(x)', dx=-10, dy=2, anchor='end')
        else: F.label(xs[0], yl, 'y = f(x)', dx=10, dy=2, anchor='start')
        kind = 'maximum' if sgn < 0 else 'minimum'
        other = 'minimum' if sgn < 0 else 'maximum'
        q = ('Figure 1 shows a sketch of the curve with equation y = f(x), where f(x) is a cubic expression.\n'
             'The curve has a local %s at x = %d and a local %s at x = %d, as shown in Figure 1.') % ('maximum' if sgn > 0 else 'minimum', p, 'minimum' if sgn > 0 else 'maximum', q_)
        concave = ('x < %s' % fr(Q_(p + q_, 2))) if sgn > 0 else ('x > %s' % fr(Q_(p + q_, 2)))
        convex_wrong = 'x < %s' % fr(Q_(p + q_, 2)) if sgn > 0 else 'x > %s' % fr(Q_(p + q_, 2))
        parts = [('On a separate diagram, sketch the curve with equation y = f\'(x)\nShow clearly the coordinates of any points where the curve meets the x-axis.',
                  [['B1', 'a %s-shaped parabola (the gradient of f is %s, then %s, then %s)' % ('∪' if sgn > 0 else '∩', 'positive' if sgn > 0 else 'negative', 'negative' if sgn > 0 else 'positive', 'positive' if sgn > 0 else 'negative')],
                   ['B1', 'meets the x-axis at (%d, 0) and (%d, 0)' % (p, q_)]]),
                 ('State the x coordinate of the point of inflection of y = f(x)',
                  [['B1', 'x = %s (the turning point of y = f\'(x))' % fr(Q_(p + q_, 2))]]),
                 ('State the range of values of x for which y = f(x) is concave.',
                  [['M1', 'f\'(x) is decreasing, so f\'\'(x) < 0'], ['A1', concave]])]
        assert all((diff(f, x, 2).subs(x, v) < 0) for v in ([Q_(p + q_, 2) - 1] if sgn > 0 else [Q_(p + q_, 2) + 1]))
        out.append(item(SD, 1660, q, parts=parts, source='Spec 7.1 (sketch the gradient function)', diagram=F.svg(), tpl='mks_gradfn',
                        expl='The gradient is zero at the stationary points x = %d and x = %d, so y = f\'(x) crosses the x-axis there; between them f is %s, so f\'(x) is %s there. The gradient changes fastest halfway, so the inflection is at x = %s, and f is concave where f\'(x) decreases: %s. Spec 7.1 asks for sketching the gradient function; the curve set-up follows 2022 P1 Q6.' % (
                            p, q_, 'decreasing' if sgn > 0 else 'increasing', 'negative' if sgn > 0 else 'positive', fr(Q_(p + q_, 2)), concave)))
    return out


# ---------------------------------------------------------------- Spec 7.1: stationary points where f''(x) = 0
def f_f2zero():
    out = []
    V = [3 * x ** 4 - 8 * x ** 3 + 5, x ** 4 - 4 * x ** 3 + 2, 3 * x ** 4 + 4 * x ** 3 - 1, 3 * x ** 4 - 16 * x ** 3,
         expand((x - 2) ** 4 + 3), x ** 5 - 5 * x ** 4 + 2, 3 * x ** 5 - 5 * x ** 3, expand((x + 1) ** 4 - 2 * (x + 1) ** 3 + 4), 3 * x ** 4 + 8 * x ** 3 + 1]
    for f in V:
        c = 0
        fp, fpp = diff(f, x), diff(f, x, 2)
        sps = sorted(set(solve(fp, x)), key=lambda v: complex(v).real)
        sps = [s_ for s_ in sps if s_.is_real]
        res = []
        for s_ in sps:
            v2 = fpp.subs(x, s_)
            if v2 != 0:
                res.append((s_, 'minimum' if v2 > 0 else 'maximum', v2))
            else:
                l, r = fp.subs(x, s_ - Q_(1, 10)), fp.subs(x, s_ + Q_(1, 10))
                res.append((s_, 'point of inflection' if l * r > 0 else ('minimum' if l < 0 else 'maximum'), 0))
        assert any(v2 == 0 for _, _, v2 in res) or c != 0
        ft = P(f)
        coords = ', '.join('(%s, %s)' % (fr(s_), fr(f.subs(x, s_))) for s_, _, _ in res)
        q = 'The curve C has equation\ny = %s' % ft
        zero = [s_ for s_, _, v2 in res if v2 == 0]
        if not zero:
            continue
        z = zero[0]
        parts = [('Find the coordinates of the stationary points of C.',
                  [['M1', 'dy/dx = %s' % P(fp)], ['M1', 'sets dy/dx = 0 and factorises: %s = 0' % str(factor(fp)).replace('**', '^').replace('*', '')],
                   ['A1', coords]]),
                 ('Show that d^2y/dx^2 = 0 at the stationary point where x = %s' % fr(z),
                  [['M1', 'd^2y/dx^2 = %s' % P(fpp)], ['A1', 'substitutes x = %s to get 0' % fr(z)]]),
                 ('Determine the nature of each stationary point of C, giving reasons for your answers.',
                  [['M1', 'for x = %s, considers the sign of dy/dx either side (e.g. at x = %s and x = %s), since the second derivative test fails' % (fr(z), fr(z - Q_(1, 10)), fr(z + Q_(1, 10)))]] +
                  [['A1', 'x = %s: %s%s' % (fr(s_), kind, (' (dy/dx has the same sign either side)' if kind == 'point of inflection' else ' (dy/dx changes sign)') if v2 == 0 else ' (d^2y/dx^2 = %s %s 0)' % (fr(v2), '>' if v2 > 0 else '<'))] for s_, kind, v2 in res])]
        out.append(item(SD, 1740, q, parts=parts, source='Spec 7.1 (stationary points where f\'\'(x) = 0)', tpl='mks_f2zero',
                        expl='dy/dx = %s. At x = %s the second derivative is 0, so it says nothing: check the gradient either side. %s. Spec 7.1 names the cases where f\'\'(x) = 0 at a stationary point (e.g. y = x^n, n > 2); the part structure follows 2021 Nov P2 Q5.' % (
                            str(factor(fp)).replace('**', '^').replace('*', ''), fr(z), '; '.join('x = %s is a %s' % (fr(s_), kind) for s_, kind, _ in res))))
    return out


FAMILIES = [f_fp_quad, f_fp_cubic, f_fp_trig, f_chord, f_gradfn, f_f2zero]
TPL_RATE = {'mk170_fp_quad': 1600, 'mk170_fp_cubic': 1640, 'mk170_fp_trig': 1720, 'mks_chord': 1600, 'mks_gradfn': 1660, 'mks_f2zero': 1740}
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
