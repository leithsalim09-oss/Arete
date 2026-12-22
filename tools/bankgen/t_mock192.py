"""Maths mock bank: 1.9.2 Newton-Raphson (22 Dec 2026).
Twins of all three real Newton-Raphson questions: 2018 P2 Q5 (show the N-R formula for a cubic with no x term, two
iterations, why x_1 = 0 fails), 2022 P2 Q6 (a sin(x/k) - bx + c with a figure: the local maximum to the right of the
root, root interval, one N-R step) and 2024 P1 Q3 (x plus a tan term in a half or third angle: sign change on a 0.1
interval, f'(x), one N-R step). Spec 9.3 fill (docs/maths-spec-coverage.md): failure near a stationary point with the
numbers shown, and N-R to a root then a sign-change check of the accuracy. Every value is computed in full precision
(SymPy for derivatives, floats for iteration); variants near a rounding edge are dropped."""
import math
import re
from sympy import symbols, diff, lambdify, sin, cos, tan, exp, log, Rational as Q_, nsimplify
from core import Q, text_key
from t_mock184 import fr, poly_txt
import svgfig

x = symbols('x')
T = '1.9.2 Newton-Raphson'
NR, FAIL = 'Newton-Raphson', 'When Newton-Raphson fails'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    fx = lambda t: re.sub(r'(?<![_\d.])(\d+) ([x])\b', r'\1\2', t)
    q = fx(q); expl = fx(expl)
    parts = [(fx(a), [[c, fx(d)] for c, d in b]) for a, b in parts] if parts else parts
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def edge(v, dp):
    w = abs(v) * 10 ** dp
    return abs(w - math.floor(w) - 0.5) < 0.03


def sfd(v, n=3):
    d = n - 1 - int(math.floor(math.log10(abs(v))))
    return d


def sf(v, n=3):
    d = sfd(v, n)
    return ('%.*f' % (d, round(v, d))) if d > 0 else str(int(round(v, d)))


def bisect(f, a, b, it=200):
    fa = f(a)
    for _ in range(it):
        m = (a + b) / 2
        if (f(m) > 0) == (fa > 0): a, fa = m, f(m)
        else: b = m
    return (a + b) / 2


# ---------------------------------------------------------------- 2018 P2 Q5
def f_formula():
    out = []
    for a, b, c, x1 in [(2, 3, -4, 1), (3, 1, -2, 1), (1, 2, -5, 1), (2, -1, -3, 2), (4, 1, -6, 1), (1, 3, -2, 1), (3, -2, -4, 2), (2, 5, -3, 1), (1, 1, -3, 2), (5, 2, -4, 1), (3, 2, -5, 1), (2, 2, -7, 2), (1, 2, -3, 1), (4, 3, -2, 1)]:
        f = a * x ** 3 + b * x ** 2 + c
        fp = diff(f, x)
        # exactly one real root
        disc = 18 * a * b * 0 * c - 4 * b ** 3 * c + 0 - 4 * a * 0 - 27 * a ** 2 * c ** 2
        if disc >= 0: print('skip formula disc', a, b, c); continue
        g = lambdify(x, x - f / fp)
        xs = [float(x1)]
        for _ in range(2): xs.append(g(xs[-1]))
        if any(edge(v, 3) for v in xs[1:]): print('skip formula edge', a, b, c); continue
        if (a, b, c) == (2, 1, -1): continue
        num_ = poly_txt([(2 * a, 'x_n^3'), (b, 'x_n^2'), (-c, '')])
        den_ = poly_txt([(3 * a, 'x_n^2'), (2 * b, 'x_n')])
        ftxt = poly_txt([(a, 'x^3'), (b, 'x^2'), (c, '')])
        q_ = 'f(x) = %s\nThe equation f(x) = 0 has exactly one real root, α.' % ftxt
        parts = [('Show that the Newton-Raphson formula for finding α can be written as\nx_(n + 1) = (%s)/(%s)' % (num_, den_),
                  [['B1', 'f\'(x) = %s' % poly_txt([(3 * a, 'x^2'), (2 * b, 'x')])], ['M1', 'x_(n + 1) = x_n - (%s)/(%s) with x_n' % (ftxt.replace('x', 'x_n'), poly_txt([(3 * a, 'x_n^2'), (2 * b, 'x_n')]))],
                   ['A1*', 'combines over one denominator to the given form']]),
                 ('Starting with x_1 = %d\nfind (i) the value of x_2 to 3 decimal places,\n(ii) the value of x_3 to 3 decimal places.' % x1,
                  [['M1', 'substitutes x_1 = %d into the formula' % x1], ['A1', 'x_2 = %.3f and x_3 = %.3f' % (xs[1], xs[2])]]),
                 ('Explain why the Newton-Raphson method cannot be used with x_1 = 0', [['B1', 'f\'(0) = 0, so the formula divides by zero (the tangent at x = 0 is horizontal and does not meet the x-axis)']])]
        out.append(item(NR, 1620, q_, parts=parts, source='2018 P2 Q5', tpl='mk192_formula',
                        expl='f\'(x) = %s, so x_(n + 1) = x_n - f(x_n)/f\'(x_n); over one denominator the numerator is x_n(%s) - (%s) = %s. From x_1 = %d: x_2 = %.3f, x_3 = %.3f. At x = 0 the derivative %s is 0, so the formula is undefined.' % (
                            poly_txt([(3 * a, 'x^2'), (2 * b, 'x')]), poly_txt([(3 * a, 'x_n^2'), (2 * b, 'x_n')]), ftxt.replace('x', 'x_n'), num_, x1, xs[1], xs[2], poly_txt([(3 * a, 'x^2'), (2 * b, 'x')]))))
    return out


# ---------------------------------------------------------------- 2022 P2 Q6
def f_trigmax():
    out = []
    for A, k, B, C in [(6, 2, 2, 8), (10, 2, 4, 12), (8, 3, 2, 10), (9, 2, 3, 7), (12, 3, 3, 15), (7, 2, 2, 6), (10, 4, 2, 14), (6, 3, 1, 4), (9, 3, 2, 11), (8, 2, 2, 5), (12, 2, 5, 14), (5, 2, 1, 3), (10, 2, 3, 8), (8, 2, 3, 12), (6, 2, 2, 10), (9, 2, 4, 15), (12, 3, 2, 9), (10, 3, 2, 12)]:
        if len(out) >= 10: break
        if (A, k, B, C) == (8, 2, 3, 9): continue
        r = B * k / A
        if not 0 < r < 1: continue
        f = A * sin(x / k) - B * x + C
        fl = lambdify(x, f); fpl = lambdify(x, diff(f, x))
        th = math.acos(r)
        maxes = [k * (2 * n * math.pi + th) for n in range(6)]
        # roots: scan
        xsamp = [i * 0.01 for i in range(1, 20000)]
        roots = [bisect(fl, xsamp[i], xsamp[i + 1]) for i in range(len(xsamp) - 1) if (fl(xsamp[i]) > 0) != (fl(xsamp[i + 1]) > 0)]
        if len(roots) != 1: print('skip trigmax roots', A, k, B, C, len(roots)); continue
        al = roots[0]
        if not (fl(maxes[0]) > 0 and maxes[0] < al): print('skip trigmax m0', A, k, B, C); continue
        P = [m for m in maxes if m > al][0]
        if fl(P) >= 0 or P > 60: continue
        nlo = math.floor(al)
        if al - nlo < 0.15 or nlo + 1 - al < 0.15: print('skip trigmax int', A, k, B, C); continue
        x0 = nlo + 1
        x1 = x0 - fl(x0) / fpl(x0)
        if edge(P, sfd(P)) or edge(x1, sfd(x1)): print('skip trigmax edge', A, k, B, C); continue
        n = maxes.index(P)
        F = svgfig.Frame(-0.5, P * 1.15, min(fl(P) * 1.6, -2), max(fl(maxes[0]) * 1.25, 3), W=360, H=240)
        F.axes(); F.curve(fl, 0.0, P * 1.12)
        F.dot(P, fl(P)); F.label(P, fl(P), 'P', dy=18)
        F.label(al, 0, 'α', dx=-6, dy=-8)
        F.label(P * 0.75, fl(P * 0.75), 'y = f(x)', dx=30, dy=-12, it=True, anchor='start') if False else None
        ktxt = 'x/%d' % k
        ft = '%d sin(%s) - %dx + %d' % (A, ktxt, B, C) if B != 1 else '%d sin(%s) - x + %d' % (A, ktxt, C)
        q_ = 'Figure 1 shows a sketch of part of the curve with equation y = f(x), where\nf(x) = %s,   x > 0\nThe curve cuts the x-axis at the point where x = α, as shown in Figure 1.\nThe point P, shown in Figure 1, is a local maximum point on the curve.' % ft
        parts = [('Using calculus and the sketch in Figure 1, find the x coordinate of P, giving your answer to 3 significant figures.',
                  [['M1', 'f\'(x) = %s cos(%s) - %d' % (fr(Q_(A, k)), ktxt, B)], ['M1', 'sets f\'(x) = 0: cos(%s) = %s' % (ktxt, fr(Q_(B * k, A)))],
                   ['M1', 'uses the sketch to choose the solution: x = %d(%dπ + arccos(%s))' % (k, 2 * n, fr(Q_(B * k, A)))], ['A1', 'x = %s' % sf(P)]]),
                 ('Show that α lies in the interval [%d, %d]' % (nlo, nlo + 1),
                  [['B1', 'f(%d) = %.3f > 0 and f(%d) = %.3f < 0; sign change and f is continuous, so α is in [%d, %d]' % (nlo, fl(nlo), nlo + 1, fl(nlo + 1), nlo, nlo + 1)]]),
                 ('Using x_0 = %d as a first approximation to α, apply the Newton-Raphson procedure once to obtain a second approximation for α, giving your answer to 3 significant figures.' % x0,
                  [['M1', 'x_1 = %d - f(%d)/f\'(%d) = %d - (%.3f)/(%.3f)' % (x0, x0, x0, x0, fl(x0), fpl(x0))], ['A1', 'x_1 = %s' % sf(x1)]])]
        out.append(item(NR, 1800, q_, parts=parts, diagram=F.svg(), source='2022 P2 Q6', tpl='mk192_trigmax',
                        expl='f\'(x) = %s cos(%s) - %d = 0 gives cos(%s) = %s. The first maximum, x = %d arccos(%s) = %.2f, is to the left of α, and P is the first maximum after α, so x = %d(%dπ + arccos(%s)) = %s. f(%d) and f(%d) have opposite signs. One N-R step from %d gives %s.' % (
                            fr(Q_(A, k)), ktxt, B, ktxt, fr(Q_(B * k, A)), k, fr(Q_(B * k, A)), maxes[0], k, 2 * n, fr(Q_(B * k, A)), sf(P), nlo, nlo + 1, x0, sf(x1))))
    return out


# ---------------------------------------------------------------- 2024 P1 Q3
def f_tan():
    out = []
    for m, q, k in [(1, 2, 2), (2, 3, 2), (1, 3, 2), (3, 2, 2), (2, 5, 2), (1, 1, 3), (2, 3, 3), (1, 2, 3), (3, 4, 3), (2, 1, 2), (3, 7, 2), (1, 4, 2), (2, 7, 2), (3, 5, 2), (1, 3, 3), (3, 5, 3), (2, 5, 3)]:
        if len(out) >= 10: break
        if (m, q, k) == (1, 1, 2): continue
        f = m * x + q * tan(x / k)
        lo, hi = (math.pi, 1.5 * math.pi) if k == 2 else (1.5 * math.pi, 2 * math.pi)
        lot, hit = ('π', '3π/2') if k == 2 else ('3π/2', '2π')
        fl = lambdify(x, f); fpl = lambdify(x, diff(f, x))
        if fl(hi - 1e-9) <= 0: print('skip tan none', m, q, k); continue
        al = bisect(fl, lo + 1e-6, hi - 1e-6)
        a = math.floor(al * 10) / 10
        if al - a < 0.01 or a + 0.1 - al < 0.01 or a <= lo: print('skip tan int', m, q, k); continue
        fa, fb = fl(a), fl(a + 0.1)
        x1 = round(a + 0.1, 1)
        x2 = x1 - fl(x1) / fpl(x1)
        if edge(x2, 3) or edge(fa, 3) or edge(fb, 3): print('skip tan edge', m, q, k); continue
        ft = poly_txt([(m, 'x'), (q, 'tan(x/%d)' % k)])
        fd = '%s + %ssec^2(x/%d)' % (m, '' if Q_(q, k) == 1 else (fr(Q_(q, k)) if Q_(q, k).q == 1 else '(%s)' % fr(Q_(q, k))), k)
        q_ = 'f(x) = %s,   %s < x < %s\nThe equation f(x) = 0 has a single root, α.' % (ft, lot, hit)
        parts = [('Show that α lies in the interval [%.1f, %.1f]' % (a, a + 0.1),
                  [['M1', 'f(%.1f) = %.3f and f(%.1f) = %.3f (radians)' % (a, fa, a + 0.1, fb)], ['A1', 'sign change and f(x) is continuous on [%.1f, %.1f], so α lies in the interval' % (a, a + 0.1)]]),
                 ('Find f\'(x).', [['M1', 'tan(x/%d) differentiates to (1/%d)sec^2(x/%d)' % (k, k, k)], ['A1', 'f\'(x) = %s' % fd]]),
                 ('Using x_1 = %.1f as a first approximation for α, apply the Newton-Raphson method once to find a second approximation for α. Give your answer to 3 decimal places.' % x1,
                  [['M1', 'x_2 = %.1f - f(%.1f)/f\'(%.1f) = %.1f - (%.4f)/(%.4f)' % (x1, x1, x1, x1, fl(x1), fpl(x1))], ['A1', 'x_2 = %.3f' % x2]])]
        out.append(item(NR, 1640, q_, parts=parts, source='2024 P1 Q3', tpl='mk192_tan',
                        expl='In radians f(%.1f) = %.3f and f(%.1f) = %.3f, a change of sign on an interval where f is continuous (the asymptote is outside it). By the chain rule f\'(x) = %s. Then x_2 = %.1f - f(%.1f)/f\'(%.1f) = %.3f.' % (
                            a, fa, a + 0.1, fb, fd, x1, x1, x1, x2)))
    return out


# ---------------------------------------------------------------- spec 9.3: failure near a stationary point
def f_fail():
    out = []
    for s, c, near in [(2, 3, 0.1), (3, 10, 0.2), (1, 1, 0.05), (2, 5, 0.1), (3, 20, 0.2), (2, 10, 0.1), (1, 0.5, 0.1), (4, 30, 0.2), (3, 6, 0.1), (2, 1, 0.1), (1, 2, 0.1)]:
        # f(x) = x^3 - 3s^2 x + c: stationary points at x = ±s; take the root below -s
        cc = nsimplify(c)
        f = x ** 3 - 3 * s ** 2 * x + cc
        fl = lambdify(x, f); fpl = lambdify(x, diff(f, x))
        xs = [i * 0.001 - 20 for i in range(40000)]
        roots = [bisect(fl, xs[i], xs[i + 1]) for i in range(len(xs) - 1) if (fl(xs[i]) > 0) != (fl(xs[i + 1]) > 0)]
        al = roots[0]
        n0 = math.floor(al)
        if al - n0 < 0.1 or n0 + 1 - al < 0.1: print('skip fail int', s, c); continue
        x0 = n0
        it = [float(x0)]
        for _ in range(3): it.append(it[-1] - fl(it[-1]) / fpl(it[-1]))
        xn = s + near
        x1n = xn - fl(xn) / fpl(xn)
        if any(edge(v, 3) for v in it[1:3]) or edge(x1n, 2): print('skip fail edge', s, c); continue
        if abs(x1n - al) < 3: print('skip fail near', s, c); continue
        ft = poly_txt([(1, 'x^3'), (-3 * s ** 2, 'x'), (cc, '')])
        q_ = 'f(x) = %s\nThe equation f(x) = 0 has a root α in the interval [%d, %d].' % (ft, n0, n0 + 1)
        parts = [('Taking x_1 = %d as a first approximation to α, use the Newton-Raphson method twice to find x_2 and x_3, giving your answers to 3 decimal places.' % x0,
                  [['B1', 'f\'(x) = 3x^2 - %d' % (3 * s ** 2)], ['M1', 'x_2 = %d - f(%d)/f\'(%d)' % (x0, x0, x0)], ['A1', 'x_2 = %.3f and x_3 = %.3f' % (it[1], it[2])]]),
                 ('Explain why x_1 = %d cannot be used as a first approximation in the Newton-Raphson method.' % s,
                  [['B1', 'f\'(%d) = 0: x = %d is a stationary point, so the tangent there is horizontal and does not meet the x-axis (division by zero)' % (s, s)]]),
                 ('A student uses x_1 = %g instead.\nFind x_2 to 2 decimal places and explain why this starting value is not suitable for finding α.' % xn,
                  [['M1', 'x_2 = %g - f(%g)/f\'(%g)' % (xn, xn, xn)], ['A1', 'x_2 = %.2f' % x1n], ['B1', 'f\'(%g) is close to 0 (near a stationary point), so the tangent is almost horizontal and x_2 is thrown far from α' % xn]])]
        out.append(item(FAIL, 1660, q_, parts=parts, source='Spec 9.3 (failure near small gradients; layout of 2018 P2 Q5)', tpl='mks_nr_fail',
                        expl='f\'(x) = 3x^2 - %d. From %d: x_2 = %.3f, x_3 = %.3f, heading to α = %.4f. f\'(%d) = 0, so the formula divides by zero. From %g the gradient is %.3f, nearly flat, so x_2 = %.2f lands far from α.' % (
                            3 * s ** 2, x0, it[1], it[2], al, s, xn, fpl(xn), x1n)))
    return out


# ---------------------------------------------------------------- spec 9.3: iterate then confirm accuracy
def f_confirm():
    out = []
    for kind, p, q, x1 in [('ln', 1, 3, 2), ('ln', 2, 5, 2), ('exp', 3, 0, 2), ('exp', 4, 1, 2), ('ln', 1, 6, 4), ('exp', 2, 0, 1), ('sqrt', 3, 1, 1), ('sqrt', 2, 5, 3), ('ln', 3, 4, 1), ('exp', 5, 2, 2), ('ln', 1, 4, 3), ('exp', 3, 1, 2), ('sqrt', 4, 2, 3), ('ln', 2, 7, 3), ('exp', 2, 3, 2)]:
        if kind == 'ln':
            f = log(x) + p * x - q; ft = 'ln x + %sx - %d' % ('' if p == 1 else p, q); dom = 'x > 0'
        elif kind == 'exp':
            f = exp(x) - p * x - q; ft = poly_txt([(1, 'e^x'), (-p, 'x'), (-q, '')]); dom = 'x ∈ ℝ'
        else:
            f = x ** 2 - p * x ** Q_(1, 2) - q; ft = poly_txt([(1, 'x^2'), (-p, '√x'), (-q, '')]); dom = 'x > 0'
        fl = lambdify(x, f); fpl = lambdify(x, diff(f, x))
        it = [float(x1)]
        for _ in range(6): it.append(it[-1] - fl(it[-1]) / fpl(it[-1]))
        al = it[-1]
        if abs(fl(al)) > 1e-10 or edge(al, 3) or edge(it[1], 4) or edge(it[2], 4): print('skip confirm', kind, p, q); continue
        lo, hi = round(al, 3) - 0.0005, round(al, 3) + 0.0005
        if (fl(lo) > 0) == (fl(hi) > 0): continue
        fdt = {'ln': '1/x + %d' % p, 'exp': 'e^x - %d' % p, 'sqrt': '2x - %s/√x' % fr(Q_(p, 2)) if p % 2 else '2x - %d/(2√x)' % p}[kind]
        if kind == 'sqrt': fdt = '2x - %s x^(-1/2)' % fr(Q_(p, 2))
        q_ = 'f(x) = %s,   %s\nThe equation f(x) = 0 has a root α near x = %d.' % (ft, dom, x1)
        parts = [('Find f\'(x).', [['B1', 'f\'(x) = %s' % fdt]]),
                 ('Using x_1 = %d, apply the Newton-Raphson method twice to find x_2 and x_3, giving your answers to 4 decimal places.' % x1,
                  [['M1', 'x_2 = %d - f(%d)/f\'(%d)' % (x1, x1, x1)], ['A1', 'x_2 = %.4f'.replace('%.4f', '%.4f') % it[1]], ['A1', 'x_3 = %.4f' % it[2]]]),
                 ('Show that α = %.3f correct to 3 decimal places.' % al,
                  [['M1', 'chooses the interval [%.4f, %.4f] and finds f at both ends' % (lo, hi)], ['A1', 'f(%.4f) = %s and f(%.4f) = %s: sign change, f continuous, so α = %.3f to 3 dp' % (lo, sf(fl(lo), 2), hi, sf(fl(hi), 2), al)]])]
        out.append(item(NR, 1620, q_, parts=parts, source='Spec 9.3 (Newton-Raphson then a sign-change check; layout of 2024 P1 Q3)', tpl='mks_nr_confirm',
                        expl='f\'(x) = %s. From x_1 = %d the method gives %.4f then %.4f and settles at %.5f. A root that rounds to %.3f must lie in [%.4f, %.4f]; f changes sign across it, so α = %.3f to 3 dp.' % (
                            fdt, x1, it[1], it[2], al, al, lo, hi, al)))
    return out


FAMILIES = [f_formula, f_trigmax, f_tan, f_fail, f_confirm]
TPL_RATE = {'mk192_formula': 1620, 'mk192_trigmax': 1800, 'mk192_tan': 1640, 'mks_nr_fail': 1660, 'mks_nr_confirm': 1620}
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
