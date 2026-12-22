"""Maths mock bank: 1.5.1 Small-angle approximations (22 Dec 2026).
Twins of the real 9MA0 small-angle questions: 2018 P1 Q1 and 2024 P2 Q5 (a single fraction to a number),
2021 Nov P2 Q4 (an expression to a + bθ + cθ²), 2019 P1 Q2 (y = cos x figure, one root, estimate it),
2023 P1 Q4 (stationary point at a small α, then a tangent) and 2025 P2 Q6 (detailed reasoning, a fraction to a + bx²,
deduce its limit). 2019 P1 Q14 is twinned in 1.7.4. Spec 5.1 fill: angles given in degrees and the percentage error
of the approximation (docs/maths-spec-coverage.md). Every answer is checked with sympy (approximations substituted and
expanded) and against the true value numerically."""
import math
from sympy import Rational as Q_, symbols, expand, sqrt, nsimplify, Poly, sin, cos, tan, nsolve, pi, series, N, solve
from core import Q, text_key
import svgfig
from t_mock184 import fr, co, poly_txt

th, x = symbols('theta x', real=True)
T = '1.5.1 Small-angle approximations'
SUB = 'Small-angle approximations'
RATE = {}
SA = 'Given that θ is small and is measured in radians, use the small angle approximations'


import re


def th_txt(s_): return re.sub(r'(\d) θ', r'\1θ', s_)


def item(rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    q, expl = th_txt(q), th_txt(expl)
    if parts: parts = [(th_txt(a), [[c[0], th_txt(c[1])] for c in b]) for a, b in parts]
    if scheme: scheme = [[c[0], th_txt(c[1])] for c in scheme]
    it = Q(T, SUB, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def ang(k, v='θ'):
    """k θ as text: 3θ, θ/2, 2θ/3"""
    k = nsimplify(k)
    if k == 1: return v
    if k.q == 1: return '%d%s' % (k.p, v)
    if k.p == 1: return '%s/%d' % (v, k.q)
    return '%d%s/%d' % (k.p, v, k.q)


def S_(e):
    """small angle substitution, kept to second order"""
    return e


def approx(expr, var=th, order=2):
    """replace sin, cos, tan by their small angle forms and keep powers up to var^order"""
    e = expr.replace(lambda a: a.func == sin, lambda a: a.args[0]).replace(lambda a: a.func == tan, lambda a: a.args[0]) \
        .replace(lambda a: a.func == cos, lambda a: 1 - a.args[0] ** 2 / 2)
    e = expand(e)
    return sum(e.coeff(var, k) * var ** k for k in range(order + 1))


# -------------------------------------------------------------- 2018 P1 Q1 and 2024 P2 Q5
def f_frac():
    out = []
    cases = [('A', 4, 2, 5), ('A', 6, 3, 2), ('A', 2, 3, 4), ('A', 8, 4, 5), ('A', 3, 2, 3),
             ('B', 2, 3, None), ('B', 3, 2, None), ('B', 5, 4, None), ('B', 4, 6, None), ('B', 6, 4, None)]
    for kind, a, b, c in cases:
        if kind == 'A':
            expr = (1 - cos(a * th)) / (b * th * sin(c * th))
            txt = '(1 - cos %dθ)/(%dθ sin %dθ)' % (a, b, c)
            val = Q_(a * a, 2) / (b * c)
            sch = [['M1', 'cos %dθ ≈ 1 - (%dθ)^2/2 = 1 - %sθ^2' % (a, a, fr(Q_(a * a, 2)))], ['M1', 'sin %dθ ≈ %dθ' % (c, c)],
                   ['A1', 'approximate value %s' % fr(val)]]
            src = '2018 P1 Q1'
        else:
            expr = th * tan(a * th) / (1 - cos(b * th))
            txt = 'θ tan %dθ/(1 - cos %dθ)' % (a, b)
            val = Q_(2 * a, b * b)
            sch = [['B1', 'tan %dθ ≈ %dθ or cos %dθ ≈ 1 - %sθ^2' % (a, a, b, fr(Q_(b * b, 2)))], ['M1', 'uses both and simplifies to a number'],
                   ['A1', 'approximate value %s' % fr(val)]]
            src = '2024 P2 Q5'
        # the true limit as θ -> 0 equals the approximation
        lim = series(expr, th, 0, 1).removeO()
        assert nsimplify(lim) == val and val != 1
        out.append(item(1600, '%s to find an approximate value of\n%s' % (SA, txt), scheme=sch, source=src, tpl='mk151_frac',
                        expl='Using sin kθ ≈ kθ, tan kθ ≈ kθ and cos kθ ≈ 1 - k^2θ^2/2, the θ^2 terms cancel and the fraction is about %s. Watch the square: (%dθ)^2/2 = %sθ^2.' % (
                            fr(val), b if kind == 'B' else a, fr(Q_((b if kind == 'B' else a) ** 2, 2)))))
    return out


# -------------------------------------------------------------- 2021 Nov P2 Q4
def f_quad():
    out = []
    # p S(aθ) + q C(bθ), S = sin or tan, C = cos or cos^2
    for p, fS, a, q, sq, b in [(6, 'sin', Q_(1, 2), 3, True, 1), (6, 'sin', Q_(1, 3), 2, True, 1), (2, 'tan', 2, 5, False, 2),
                               (9, 'sin', Q_(1, 3), 4, False, 1), (3, 'tan', 1, 2, True, 2), (8, 'sin', Q_(1, 4), 3, False, 2),
                               (5, 'tan', Q_(2, 5), 6, True, 1), (10, 'sin', Q_(1, 2), 4, False, 3)]:
        a = nsimplify(a); Sf = sin if fS == 'sin' else tan
        expr = p * Sf(a * th) + q * (cos(b * th) ** 2 if sq else cos(b * th))
        ap = approx(expr)
        A0, A1, A2 = [ap.coeff(th, k) for k in (0, 1, 2)]
        assert all(nsimplify(v).q == 1 for v in (A0, A1, A2)) and A2 != 0
        # the Maclaurin series agrees to second order
        ser = series(expr, th, 0, 3).removeO()
        assert expand(ser - ap) == 0
        ctxt = ('cos^2 %s' % ang(b) if b != 1 else 'cos^2 θ') if sq else 'cos %s' % ang(b)
        txt = '%d %s%s + %d %s' % (p, fS, (' ' + ang(a)) if a.q == 1 else '(%s)' % ang(a), q, ctxt)
        txt = txt.replace('sin θ', 'sin θ')
        res = th_txt(poly_txt([(A0, ''), (A1, 'θ'), (A2, 'θ^2')]))
        sch = [['M1', 'uses %s %s ≈ %s and %s' % (fS, ang(a), ang(a), ('cos %s ≈ 1 - %s' % (ang(b), fr(Q_(b * b, 2)) + 'θ^2' if b != 1 else 'θ^2/2')) if True else '')],
               ['dM1', 'substitutes, expands%s and collects terms' % (' (1 - %s)^2' % ('θ^2/2' if b == 1 else fr(Q_(b * b, 2)) + 'θ^2') if sq else '')],
               ['A1', '%s' % res]]
        sch[0][1] = sch[0][1].replace('1 - θ^2/2', '1 - θ^2/2')
        out.append(item(1610, 'Given that θ is small and is measured in radians, use the small angle approximations to show that\n%s ≈ a + bθ + cθ^2\nwhere a, b and c are integers to be found.' % txt,
                        scheme=sch, source='2021 Nov P2 Q4', tpl='mk151_quad',
                        expl='%s%s gives %s, so a = %s, b = %s, c = %s.%s' % (
                            '%s %s ≈ %s and cos %s ≈ 1 - %s. ' % (fS, ang(a), ang(a), ang(b), '%sθ^2' % fr(Q_(b * b, 2)) if b != 1 else 'θ^2/2'),
                            'Squaring keeps terms up to θ^2 only, ' if sq else '', res, fr(A0), fr(A1), fr(A2),
                            ' The θ^4 term from squaring is ignored because θ is small.' if sq else '')))
    return out


# -------------------------------------------------------------- 2019 P1 Q2
def cos_fig():
    F = svgfig.Frame(-7.2, 7.2, -1.5, 1.6, W=380, H=200)
    F.axes()
    F.curve(math.cos, -7.2, 7.2, n=500)
    return F.svg()


def f_root():
    out = []
    for p, q in [(3, Q_(1, 2)), (2, Q_(1, 3)), (4, Q_(1, 4)), (-2, Q_(1, 2)), (3, Q_(2, 3)), (-3, Q_(1, 3)), (2, Q_(3, 4)), (-4, Q_(1, 2))]:
        # cos x = p x + q; 1 - x^2/2 = p x + q  ->  x^2 + 2 p x + 2(q - 1) = 0
        r = solve(x ** 2 + 2 * p * x + 2 * (q - 1), x)
        small = min(r, key=lambda v: abs(float(v)))
        true = float(nsolve(cos(x) - p * x - q, x, float(small)))
        # only one real root: |p| > 1 so the line is steeper than y = cos x anywhere
        if not (abs(true - float(small)) < 0.01 and abs(true) < 0.3):
            print('skip root', p, q, true, float(small)); continue
        assert abs(p) > 1
        est = float(small)
        if abs((abs(est) * 1000) % 1 - 0.5) < 0.02: continue
        line = poly_txt([(p, 'x'), (q, '')])
        eq = poly_txt([(1, 'cos x'), (-p, 'x'), (-q, '')]) + ' = 0'
        parts = [('By drawing a suitable straight line on Figure 1, show why the equation\n%s\nhas only one real root, giving a reason for your answer.' % eq,
                  [['M1', 'draws the line y = %s (gradient %d, y intercept %s)' % (line, p, fr(q))], ['A1', 'the line meets y = cos x only once, so there is only one root']]),
                 ('Given that the root of the equation is α, and that α is small, use the small angle approximation for cos x to estimate the value of α to 3 decimal places.',
                  [['M1', 'uses cos α ≈ 1 - α^2/2 to form 1 - α^2/2 = %s' % line.replace('x', 'α')],
                   ['dM1', 'solves the quadratic α^2 %s%sα %s = 0' % ('+ ' if p > 0 else '- ', abs(2 * p), '- %s' % fr(2 * (1 - q)))],
                   ['A1', 'α = %.3f (the small root)' % est]])]
        out.append(item(1650, 'Figure 1 shows a plot of part of the curve with equation y = cos x, where x is measured in radians.', parts=parts,
                        source='2019 P1 Q2', diagram=cos_fig(), tpl='mk151_root',
                        expl='The line y = %s has gradient %d, steeper than any part of y = cos x, so it crosses the curve once. 1 - α^2/2 = %s gives α^2 %s %dα %s %s = 0, whose small root is α = %.3f (the true root is %.4f).' % (
                            line, p, line.replace('x', 'α'), '+' if p > 0 else '-', abs(2 * p), '-', fr(2 * (1 - q)), est, true)))
    return out


# -------------------------------------------------------------- 2023 P1 Q4
def f_stat():
    out = []
    for p, q, c, sg in [(6, 1, 3, 1), (8, 1, -2, -1), (5, 1, 4, 1), (9, 2, 1, -1), (10, 1, 5, 1), (12, 3, -4, 1), (7, 1, 2, -1), (8, 2, 6, 1)]:
        fd = p * x + sg * q * cos(x)
        # p x + sg q (1 - x^2/2) = 0
        r = solve(p * x + sg * q * (1 - x ** 2 / 2), x)
        small = min(r, key=lambda v: abs(float(v)))
        true = float(nsolve(fd, x, float(small)))
        assert abs(true - float(small)) < 0.005 and abs(true) < 0.4
        est = float(small)
        if abs((abs(est) * 1000) % 1 - 0.5) < 0.03: continue
        other = [v for v in r if v != small][0]
        ftxt = poly_txt([(p, 'x'), (sg * q, 'cos x')])
        grad = sg * q
        tang = 'y = %s' % poly_txt([(grad, 'x'), (c, '')])
        q_ = ('In this question you may use a calculator.\nA curve C has equation y = f(x).\nGiven that\n'
              '• f\'(x) = %s\n• the curve has a stationary point with x coordinate α\n• α is small' % ftxt)
        parts = [('Use the small angle approximation for cos x to estimate the value of α to 3 decimal places.',
                  [['M1', '%s = 0 formed' % re.sub(r'(\d) α', r'\1α', poly_txt([(p, 'α'), (sg * q, '(1 - α^2/2)')]))], ['dM1', 'solves the quadratic'],
                   ['A1', 'α = %.3f only (the other root, %.3f, is not small)' % (est, float(other))]]),
                 ('The point P(0, %d) lies on C.\nFind the equation of the tangent to the curve at P, giving your answer in the form y = mx + c, where m and c are constants to be found.' % c,
                  [['M1', 'f\'(0) = %d' % grad], ['A1', tang]])]
        out.append(item(1640, q_, parts=parts, source='2023 P1 Q4', tpl='mk151_stat',
                        expl='%s gives a quadratic with roots %.3f and %.3f; α is small so α = %.3f (the true root is %.4f). f\'(0) = %d, so the tangent at (0, %d) is %s.' % (
                            '%s = 0' % re.sub(r'(\d) α', r'\1α', poly_txt([(p, 'α'), (sg * q, '(1 - α^2/2)')])), est, float(other), est, true, grad, c, tang)))
    return out


# -------------------------------------------------------------- 2025 P2 Q6
def f_detailed():
    out = []
    for k, m, n in [(2, 2, 5), (3, 2, 2), (3, 4, 1), (2, 1, 3), (2, 4, 3), (3, 2, 6), (2, 5, 2), (2, 3, 4)]:
        num = 1 - cos(k * x) ** 2
        den = sin(x / m) * tan(x / n)
        a = m * n * k * k
        b = -Q_(m * n * k ** 4, 4)
        assert b.q == 1
        # (a): 1 - cos^2(kx) ≈ k^2 x^2 - k^4 x^4 / 4 from cos ≈ 1 - k^2x^2/2
        ca = expand(1 - (1 - (k * x) ** 2 / 2) ** 2)
        assert ca == k * k * x ** 2 - Q_(k ** 4, 4) * x ** 4
        # (b) and (c): the true limit is a
        assert nsimplify(series(num / den, x, 0, 1).removeO()) == a
        A_ = poly_txt([(k * k, 'x^2'), (-Q_(k ** 4, 4), 'x^4')])
        frac = '(1 - cos^2(%dx))/(sin(x/%d) tan(x/%d))' % (k, m, n) if m != 1 else '(1 - cos^2(%dx))/(sin x tan(x/%d))' % (k, n)
        if n == 1: frac = '(1 - cos^2(%dx))/(sin(x/%d) tan x)' % (k, m)
        parts = [('Given that x is small and in radians, use the small angle approximation for cos θ to show that\n1 - cos^2(%dx) ≈ %s' % (k, A_),
                  [['M1', 'cos %dx ≈ 1 - %s and squares' % (k, co(Q_(k * k, 2), 'x^2'))], ['A1*', '1 - cos^2(%dx) ≈ %s cso' % (k, A_)]]),
                 ('Given that x is small and in radians, use\n• the answer to part (a)\n• the small angle approximations for sin θ and tan θ\nto show that\n%s ≈ a + bx^2\nwhere a and b are constants to be found.' % frac,
                  [['M1', 'denominator ≈ x^2/%d' % (m * n)], ['A1', '%s' % poly_txt([(a, ''), (b, 'x^2')])]]),
                 ('Hence, given that x is very small, deduce an approximate value for\n%s\ngiving a reason for your answer.' % frac,
                  [['B1ft', '%d' % a], ['B1', 'because x^2 is very small, so %sx^2 is negligible' % fr(-b)]])]
        out.append(item(1760, 'In this question you must show detailed reasoning.', parts=parts, source='2025 P2 Q6', tpl='mk151_detailed',
                        expl='cos %dx ≈ 1 - %s, so 1 - cos^2(%dx) ≈ %s. The denominator is about (x/%d)(x/%d) = x^2/%d, so the fraction is about %s. As x → 0 the x^2 term vanishes, leaving %d.' % (
                            k, co(Q_(k * k, 2), 'x^2'), k, A_, m, n, m * n, poly_txt([(a, ''), (b, 'x^2')]), a)))
    return out


# -------------------------------------------------------------- spec 5.1: degrees and percentage error
def f_error():
    out = []
    for p, fS, a, q, b, deg in [(3, 'sin', 1, 2, 2, 10), (4, 'tan', 1, 6, 1, 12), (2, 'sin', 2, 4, 1, 9), (5, 'sin', 1, 1, 4, 5),
                                (6, 'tan', 1, 2, 3, 6), (2, 'tan', 3, 4, 2, 4), (8, 'sin', 1, 3, 2, 15), (3, 'sin', 2, 6, 1, 8),
                                (4, 'sin', 1, 2, 1, 20), (5, 'tan', 1, 3, 2, 10), (7, 'sin', 1, 4, 3, 5), (3, 'tan', 2, 2, 1, 6),
                                (2, 'sin', 3, 5, 2, 4), (9, 'sin', 1, 8, 1, 12)]:
        Sf = sin if fS == 'sin' else tan
        expr = p * Sf(a * th) + q * cos(b * th)
        ap = approx(expr)
        A0, A1, A2 = [ap.coeff(th, k) for k in (0, 1, 2)]
        if not all(nsimplify(v).q == 1 for v in (A0, A1, A2)): print('skip err', p, fS, a, q, b); continue
        rad = deg * pi / 180
        est = float(N(ap.subs(th, rad), 20)); true = float(N(expr.subs(th, rad), 20))
        pct = abs(est - true) / true * 100
        res = th_txt(poly_txt([(A0, ''), (A1, 'θ'), (A2, 'θ^2')]))
        txt = '%d %s %s + %d cos %s' % (p, fS, ang(a), q, ang(b))
        e4, t4 = '%#.4g' % est, '%#.4g' % true
        if e4 == t4 or pct < 1e-4: print('same', p, fS, a, q, b, deg); continue
        ptxt = '%.2g' % pct
        pv = float(ptxt)
        m3 = pct / 10 ** (math.floor(math.log10(pct)) - 1)
        if abs(m3 % 1 - 0.5) < 0.05: print('edge', p, fS, a, q, b, deg); continue  # rounding edge
        parts = [('Given that θ is small and is measured in radians, use the small angle approximations to show that\n%s ≈ %s' % (txt, res),
                  [['M1', 'uses %s %s ≈ %s and cos %s ≈ 1 - %s' % (fS, ang(a), ang(a), ang(b), co(Q_(b * b, 2), 'θ^2') if b != 1 else 'θ^2/2')],
                   ['A1*', res + ' cso']]),
                 ('Hence find an estimate for\n%d %s %d° + %d cos %d°\ngiving your answer to 4 significant figures.' % (p, fS, a * deg, q, b * deg),
                  [['M1', 'converts to radians: θ = %d° = %s' % (deg, ('π/%d' % (180 // deg)) if 180 % deg == 0 else '%dπ/180' % deg)],
                   ['A1', 'estimate %s' % e4]]),
                 ('Find the percentage error in this estimate, giving your answer to 2 significant figures.',
                  [['M1', '|estimate - true value| ÷ true value × 100 with true value %s' % t4], ['A1', '%s%%' % ptxt]])]
        out.append(item(1660, 'f(θ) = %s' % txt, parts=parts, source='Spec 5.1 (degrees to radians, error of the approximation; layout of 2021 Nov P2 Q4)', tpl='mks_small_error',
                        expl='The approximations give %s. The angle must be in radians, θ = %d° = %.5f, giving %s; the true value is %s, an error of %s%%.' % (
                            res, deg, float(rad), e4, t4, ptxt)))
    return out


FAMILIES = [f_frac, f_quad, f_root, f_stat, f_detailed, f_error]
TPL_RATE = {'mk151_frac': 1600, 'mk151_quad': 1610, 'mk151_root': 1650, 'mk151_stat': 1640, 'mk151_detailed': 1760, 'mks_small_error': 1660}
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
