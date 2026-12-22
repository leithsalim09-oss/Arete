"""Maths mock bank: 1.9.1 Iteration (22 Dec 2026).
Twin of the only real 1.9.1 question not twinned before: 2018 P1 Q4 (a log or exponential curve meets y = x once,
show the root's interval, decide from the figure whether x_(n+1) = g(x_n) can find it). The other real 1.9.1
questions are twinned where they were built first: 2019 P2 Q11 in 1.7.4; 2021 Nov P1 Q4, 2022 P1 Q8, 2023 P1 Q15,
2024 P2 Q6 and 2025 P1 Q9 in 1.7.3. Spec 9.1 fill (docs/maths-spec-coverage.md): rearranging to x = g(x) and
iterating to a root, a rearrangement that fails (|g'(α)| > 1) against one that works, and the exact limit of a
convergent iteration. Every iterate is computed in full precision; roots and limits are checked with sympy."""
import math
import re
from sympy import Rational as Q_, symbols, sqrt, nsimplify, solve, radsimp, nsolve, log, exp, cbrt, diff, N, real_root
from core import Q, text_key
import svgfig
from t_mock184 import fr, co, poly_txt

x = symbols('x', real=True)
T = '1.9.1 Iteration'
FP, CD = 'Fixed-point iteration', 'Convergence and diagrams'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def E(e):
    s_ = str(nsimplify(radsimp(e))).replace('**', '^')
    s_ = re.sub(r'sqrt\((\d+)\)', r'√\1', s_)
    return s_.replace('*', '')


def dp(v, n): return '%.*f' % (n, v)


def nv(v):
    return str(int(round(v))) if abs(v - round(v)) < 1e-12 else '%.3f' % v


def xs1(v): return ('%g' % v)


def edge(v, n):
    """True when v is within 1e-4 of a rounding edge at n dp"""
    s_ = v * 10 ** n
    return abs(s_ - math.floor(s_) - 0.5) < 0.02


def iterate(g, x1, n):
    xs = [x1]
    for _ in range(n): xs.append(g(xs[-1]))
    return xs


# ---------------------------------------------------------------- 2018 P1 Q4 twin
def f_cobweb():
    out = []
    cases = [('%d ln(%d - x)', lambda k, m: (lambda t: k * math.log(m - t)), lambda k, m: k * log(m - x), 3, 10),
             ('%d ln(%d - x)', lambda k, m: (lambda t: k * math.log(m - t)), lambda k, m: k * log(m - x), 2, 12),
             ('%d ln(%d - x)', lambda k, m: (lambda t: k * math.log(m - t)), lambda k, m: k * log(m - x), 6, 9),
             ('%d ln(%d - x)', lambda k, m: (lambda t: k * math.log(m - t)), lambda k, m: k * log(m - x), 5, 8),
             ('%d ln(x + %d)', lambda k, m: (lambda t: k * math.log(t + m)), lambda k, m: k * log(x + m), 2, 3),
             ('%d ln(x + %d)', lambda k, m: (lambda t: k * math.log(t + m)), lambda k, m: k * log(x + m), 3, 1),
             ('%d e^(-x) + %d', lambda k, m: (lambda t: k * math.exp(-t) + m), lambda k, m: k * exp(-x) + m, 4, 2),
             ('%d e^(-x) + %d', lambda k, m: (lambda t: k * math.exp(-t) + m), lambda k, m: k * exp(-x) + m, 20, 1),
             ('%d - e^(x/%d)', lambda k, m: (lambda t: k - math.exp(t / m)), lambda k, m: k - exp(x / m), 6, 2),
             ('%d - e^(x/%d)', lambda k, m: (lambda t: k - math.exp(t / m)), lambda k, m: k - exp(x / m), 9, 1)]
    for fmt, mk, sym, k, m in cases:
        g = mk(k, m); G = sym(k, m)
        gtxt = fmt % (k, m)
        # the single crossing in x >= 0
        xs = [i / 200 for i in range(0, 4000)]
        cross = []
        for a, b in zip(xs, xs[1:]):
            try:
                if (g(a) - a) * (g(b) - b) < 0: cross.append(a)
            except ValueError:
                break
        if len(cross) != 1: print('skip cobweb', gtxt, cross[:3]); continue
        al = float(nsolve(G - x, x, cross[0]))
        n0 = math.floor(al)
        if al - n0 < 0.08 or n0 + 1 - al < 0.08: print('skip near int', gtxt, al); continue
        h = lambda t: g(t) - t
        gd = float(diff(G, x).subs(x, al))
        x1 = n0 + 1 if abs(gd) < 1 or True else n0
        try:
            seq = iterate(g, float(x1), 60)
            conv = abs(seq[-1] - al) < 1e-6
        except (ValueError, OverflowError):
            conv = False
        assert conv == (abs(gd) < 1), (gtxt, gd, conv)
        shape = 'cobweb' if gd < 0 else 'staircase'
        # figure
        xmax = max(al * 1.8, x1 + 1.5)
        try:
            ytop = max(xmax, max(g(t) for t in [i * xmax / 100 for i in range(101)] if not (fmt.startswith('%d ln(%d - x)') and t >= m)))
        except ValueError:
            ytop = xmax
        F = svgfig.Frame(-0.4, xmax, -0.6, min(ytop, xmax * 1.4) * 1.05, W=340, H=240)
        F.axes()
        lim = (m - 0.02) if fmt.startswith('%d ln(%d - x)') else xmax
        F.curve(g, 0 if 'x +' not in fmt else max(-m + 0.05, -0.39), min(lim, xmax), n=400)
        F.line(0, 0, min(xmax, F.ymax), min(xmax, F.ymax), width=1.2)
        F.label(min(xmax, F.ymax) * 0.92, min(xmax, F.ymax) * 0.92, 'y = x', dx=-20, dy=-6, it=False)
        yy = g(xmax * 0.12) if True else 0
        lab = re.sub(r'e\^\(([^)]*)\)', r'e<tspan baseline-shift="super" font-size="11">\1</tspan>', 'y = ' + gtxt.replace(' - x', ' − x'))
        F.label(xmax * 0.12, min(yy, F.ymax * 0.95), lab, dx=34, dy=-8, it=False)
        q_ = ('The curve with equation y = %s meets the line y = x at a single point, x = α.' % gtxt)
        v1, v2 = h(n0), h(n0 + 1)
        parts = [('Show that %d < α < %d' % (n0, n0 + 1),
                  [['M1', 'f(x) = %s - x: f(%d) = %.3f, f(%d) = %.3f' % (gtxt, n0, v1, n0 + 1, v2)], ['A1', 'change of sign and f continuous, so %d < α < %d' % (n0, n0 + 1)]]),
                 ('Figure 1 shows the graph of y = %s and the graph of y = x.\nA student uses the iteration formula\nx_(n + 1) = %s,   n ∈ ℕ\nin an attempt to find an approximation for α.\nUsing the graph and starting with x_1 = %d, determine whether or not this iteration formula can be used to find an approximation for α, justifying your answer.' % (
                     gtxt, gtxt.replace('x', 'x_n'), x1),
                  [['M1', 'draws a %s diagram from x_1 = %d' % (shape, x1)],
                   ['A1', ('the %s converges to α, so the formula can be used' % shape) if conv else ('the %s moves away from α, so the formula cannot be used' % shape)]])]
        parts[1] = (parts[1][0].replace('e^(-x_n)', 'e^(-x_n)').replace('ln(x_n + ', 'ln(x_n + '), parts[1][1])
        out.append(item(CD, 1640, q_, parts=parts, diagram=F.svg(), source='2018 P1 Q4', tpl='mk191_cobweb',
                        expl='f(%d) and f(%d) have different signs and f is continuous, so the root is between them. Near α the gradient of y = %s is %.2f, so the diagram is a %s, and because |g\'(α)| %s 1 it %s: α = %.4f.' % (
                            n0, n0 + 1, gtxt, gd, shape, '<' if conv else '>', 'closes in on α' if conv else 'moves away from α', al)))
    return out


# ---------------------------------------------------------------- spec: rearrange and iterate
def f_rearr():
    out = []
    cases = []
    for p, q in [(3, 7), (2, 9), (5, 4), (4, 11), (1, 6), (6, 5), (2, 15), (7, 3), (1, 12), (3, 20), (2, 5), (4, 25), (1, 20), (2, 30), (3, 13), (5, 40)]:
        cases.append(('poly', p, q))
    for k in [5, 7, 9, 4, 6, 10, 3, 8, 12, 15, 20, 11]:
        cases.append(('exp', k, None))
    for kind, p, q in cases:
        if kind == 'poly':
            F_ = x ** 3 + p * x - q
            ftxt = 'x^3 %s - %d' % (co(p, 'x').join(['+ ', '']), q)
            g = lambda t: (q - p * t) ** (1 / 3) if q - p * t >= 0 else -((p * t - q) ** (1 / 3))
            gtxt = '∛(%d - %s)' % (q, co(p, 'x'))
            show = 'x = ∛(%d - %s)' % (q, co(p, 'x'))
            how = 'x^3 = %d - %s, then takes the cube root' % (q, co(p, 'x'))
        else:
            F_ = exp(x) + x ** 2 - p
            ftxt = 'e^x + x^2 - %d' % p
            g = lambda t: math.log(p - t * t)
            gtxt = 'ln(%d - x^2)' % p
            show = 'x = ln(%d - x^2)' % p
            how = 'e^x = %d - x^2, then takes ln of both sides' % p
        # the positive root
        rts = [float(r) for r in [nsolve(F_, x, s_) for s_ in (0.5, 1.0, 1.5, 2.0)] if float(r) > 0]
        al = min(rts)
        n0 = math.floor(al)
        if al - n0 < 0.05 or n0 + 1 - al < 0.05: print('skip near int', ftxt, al); continue
        gd = float(diff(F_, x).subs(x, al))
        x1 = n0 + 0.5 if kind == 'poly' else max(n0, 1)
        try:
            seq = iterate(g, float(x1), 80)
        except ValueError:
            print('skip domain', ftxt); continue
        if abs(seq[-1] - al) > 1e-6: print('skip diverge', ftxt); continue
        if any(edge(v, 3) for v in seq[1:4]) or edge(al, 2): print('skip edge', ftxt); continue
        r2 = round(al, 2)
        lo, hi = r2 - 0.005, r2 + 0.005
        flo, fhi = float(F_.subs(x, lo)), float(F_.subs(x, hi))
        assert flo * fhi < 0
        fn = lambda v: float(F_.subs(x, v))
        q_ = 'f(x) = %s' % ftxt
        parts = [('Show that the equation f(x) = 0 has a root α in the interval [%d, %d]' % (n0, n0 + 1),
                  [['M1', 'f(%d) = %s and f(%d) = %s' % (n0, nv(fn(n0)), n0 + 1, nv(fn(n0 + 1)))], ['A1', 'change of sign and f continuous, so a root in [%d, %d]' % (n0, n0 + 1)]]),
                 ('Show that the equation f(x) = 0 can be written as\n%s' % show, [['B1', '%s' % how]]),
                 ('Using the iteration formula\nx_(n + 1) = %s\nwith x_1 = %s, find, to 3 decimal places, the values of x_2, x_3 and x_4' % (gtxt.replace('x', 'x_n'), xs1(x1)),
                  [['M1', 'attempts the iteration'], ['A1', 'x_2 = %s' % dp(seq[1], 3)], ['A1', 'x_3 = %s and x_4 = %s' % (dp(seq[2], 3), dp(seq[3], 3))]]),
                 ('By choosing a suitable interval, show that α = %s correct to 2 decimal places.' % dp(r2, 2),
                  [['M1', 'f(%s) and f(%s) evaluated' % (dp(lo, 3), dp(hi, 3))], ['A1', 'f(%s) = %.4f, f(%s) = %.4f: change of sign, so α = %s to 2 dp' % (dp(lo, 3), flo, dp(hi, 3), fhi, dp(r2, 2))]])]
        out.append(item(FP, 1620, q_, parts=parts, source='Spec 9.1 (rearrange to x = g(x) and iterate; layout of 2021 Nov P1 Q4)', tpl='mks_iter_rearr',
                        expl='f changes sign between %d and %d. Rearranging, %s. Iterating from x_1 = %s gives %s, %s, %s, ... → α = %.5f, and the sign change over [%s, %s] confirms %s to 2 dp.' % (
                            n0, n0 + 1, how, xs1(x1), dp(seq[1], 3), dp(seq[2], 3), dp(seq[3], 3), al, dp(lo, 3), dp(hi, 3), dp(r2, 2))))
    return out


# ---------------------------------------------------------------- spec: one rearrangement fails, the other works
def f_fail():
    out = []
    for a, b in [(5, 3), (6, 2), (7, 4), (4, 2), (8, 5), (9, 3), (5, 1), (10, 4)]:
        F_ = x ** 3 - a * x - b
        al = float(max(r for r in [nsolve(F_, x, s_) for s_ in (2.0, 3.0, 4.0)]))
        gA = lambda t: (t ** 3 - b) / a
        gB = lambda t: (a * t + b) ** (1 / 3)
        gdA = 3 * al ** 2 / a; gdB = a / (3 * (a * al + b) ** (2 / 3))
        assert gdA > 1 and gdB < 1
        x1 = round(al * 2) / 2
        if abs(x1 - al) < 0.03: x1 += 0.5
        sA = iterate(gA, float(x1), 3)
        sB = iterate(gB, float(x1), 60)
        assert abs(sB[-1] - al) < 1e-9 and abs(sA[3] - al) > abs(sA[1] - al)
        if any(edge(v, 3) for v in sA[1:4]) or edge(al, 3): print('skip edge fail', a, b); continue
        q_ = 'The equation\nx^3 - %dx - %d = 0\nhas exactly one positive root, α.' % (a, b)
        parts = [('A student uses the iteration formula\nx_(n + 1) = (x_n^3 - %d)/%d\nwith x_1 = %s\nFind x_2, x_3 and x_4, giving your answers to 3 decimal places, and comment on what happens.' % (b, a, xs1(x1)),
                  [['M1', 'attempts the iteration'], ['A1', 'x_2 = %s, x_3 = %s, x_4 = %s' % (dp(sA[1], 3), dp(sA[2], 3), dp(sA[3], 3))], ['B1', 'the values move away from α (diverge)']]),
                 ('By considering the gradient of y = (x^3 - %d)/%d near x = α, explain why this formula cannot be used to find α.' % (b, a),
                  [['M1', 'gradient 3x^2/%d at x ≈ %s'% (a, dp(al, 1))], ['A1', 'gradient ≈ %.1f, greater than 1, so the iteration diverges' % gdA]]),
                 ('Using a suitable rearrangement of the form x = ∛(px + q), with x_1 = %s, find α correct to 3 decimal places.' % xs1(x1),
                  [['B1', 'x = ∛(%dx + %d)' % (a, b)], ['M1', 'iterates enough times to see 3 dp settle'], ['A1', 'α = %s' % dp(al, 3)]])]
        out.append(item(FP, 1720, q_, parts=parts, source='Spec 9.1 (why an iteration fails; layout of 2018 P1 Q4)', tpl='mks_iter_fail',
                        expl='With g(x) = (x^3 - %d)/%d, g\'(α) = 3α^2/%d ≈ %.1f > 1, so the values %s, %s, %s run away. With g(x) = ∛(%dx + %d), |g\'(α)| ≈ %.2f < 1 and the iteration settles on α = %.4f.' % (
                            b, a, a, gdA, dp(sA[1], 3), dp(sA[2], 3), dp(sA[3], 3), a, b, gdB, al)))
    return out


# ---------------------------------------------------------------- spec: the exact limit of an iteration
def f_limit():
    out = []
    cases = [('sqrt', 3, 10, 1), ('sqrt', 2, 8, 1), ('sqrt', 1, 6, 0), ('sqrt', 4, 5, 2), ('sqrt', 2, 3, 1),
             ('frac', 3, 4, 2), ('frac', 5, 6, 3), ('frac', 2, 3, 1), ('frac', 4, 1, 2), ('frac', 6, 2, 4)]
    for kind, a, b, x1 in cases:
        if kind == 'sqrt':
            g = lambda t, a=a, b=b: math.sqrt(a * t + b)
            gtxt = '√(%s + %d)' % (co(a, 'x_n'), b)
            L = max(solve(x ** 2 - a * x - b, x))
            eqt = 'L = √(%sL + %d), so L^2 - %sL - %d = 0' % (a if a != 1 else '', b, a if a != 1 else '', b)
        else:
            g = lambda t, a=a, b=b: (a * t + b) / (t + 1)
            gtxt = '(%s + %d)/(x_n + 1)' % (co(a, 'x_n'), b)
            L = max(solve(x * (x + 1) - a * x - b, x))
            eqt = 'L(L + 1) = %dL + %d, so L^2 - %dL - %d = 0' % (a, b, a - 1, b)
            eqt = eqt.replace('- 1L', '- L').replace(' - 0L', '')
        seq = iterate(g, float(x1), 80)
        assert abs(seq[-1] - float(L)) < 1e-9
        if any(edge(v, 3) for v in seq[1:4]): print('skip edge lim', kind, a, b); continue
        q_ = 'A sequence is defined by\nx_(n + 1) = %s,   x_1 = %d' % (gtxt, x1)
        parts = [('Find the values of x_2, x_3 and x_4, giving your answers to 3 decimal places.', [['M1', 'attempts x_2 and x_3'], ['A1', '%s, %s, %s' % (dp(seq[1], 3), dp(seq[2], 3), dp(seq[3], 3))]]),
                 ('Given that the sequence converges to the limit L, find the exact value of L.',
                  [['M1', 'sets L = g(L): %s' % eqt], ['dM1', 'solves the quadratic'], ['A1', 'L = %s (the positive root)' % E(L)]])]
        out.append(item(FP, 1660, q_, parts=parts, source='Spec 9.1 (the limit of an iteration; layout of 2024 P2 Q6(c))', tpl='mks_iter_limit',
                        expl='Iterating gives %s, %s, %s, ... At the limit x_(n + 1) = x_n = L, so %s, and L = %s ≈ %.4f because the terms are positive.' % (
                            dp(seq[1], 3), dp(seq[2], 3), dp(seq[3], 3), eqt, E(L), float(L))))
    return out


FAMILIES = [f_cobweb, f_rearr, f_fail, f_limit]
TPL_RATE = {'mk191_cobweb': 1640, 'mks_iter_rearr': 1620, 'mks_iter_fail': 1720, 'mks_iter_limit': 1660}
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
