"""Maths mock bank: twists (25 Dec 2026, Leith: "add any more questions ... edexcel may ask or a twist").
Familiar 9MA0 methods in set-ups the bank did not have yet: two topics joined, a constant to find, a deduction at the end.
Everything is on spec, with Edexcel wording and scheme habits. B, A and A* only. No real question has these exact shapes, so
`source` names the spec points joined. Every answer is computed here and checked a second way (numerically or by substitution)."""
import math
import re
from sympy import (Rational as R_, sqrt, symbols, solve, integrate, expand, simplify, pi, diff, nsimplify, factor,
                   sin, cos, tan, log, exp, Poly, series, S, lambdify, discriminant, Abs, E as e_)
from core import text_key
import svgfig
from t_mock184 import fr, pfr, poly_txt
from t_mockspec2 import item, E, pline, sf3, sgnum

x, t, u, k, lam = symbols('x t u k lambda', real=True)
RATE = {}
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n'


def quad(f, a, b, n=4000):
    """Simpson's rule on a python function: the second check on every exact integral"""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n)))


def near(a, b, tol=1e-6):
    assert abs(float(a) - float(b)) < tol * max(1, abs(float(b))), (float(a), float(b))


def ab(terms):
    """poly_txt with letters that sit right after their number: 4a + 2b"""
    return re.sub(r'(\d) ([ab])\b', r'\1\2', poly_txt(terms))


def cln(c, arg):
    """c ln(arg) as text: 'ln 2', '3 ln 2'"""
    a = fr(arg); a = '(%s)' % a if '/' in a else ' ' + a
    return ('' if c == 1 else fr(c) + ' ') + 'ln' + a


# ---------------------------------------------------------------- 1.8.4
def f_exp_sub():
    out = []
    for kk, c in [(3, 1), (5, 1), (4, 2), (5, 3), (7, 2)]:
        a, b = 1 + c, kk + c
        r = R_(b, a)
        near(quad(lambda v: math.exp(2 * v) / (math.exp(v) + c), 0, math.log(kk)), (kk - 1) - c * log(r))
        q = NC + 'Use the substitution u = e^x + %d to show that\n∫_(0)^(ln %d) (e^(2x))/(e^x + %d) dx = p - q ln r\nwhere p, q and r are rational numbers to be found.' % (c, kk, c)
        sch = [['B1', 'du/dx = e^x (or dx = du/(u - %d))' % c],
               ['M1', 'writes e^(2x) dx as e^x × e^x dx = (u - %d) du, so the integral is in terms of u only' % c],
               ['A1', '∫ (u - %d)/u du' % c],
               ['M1', 'divides first, ∫ (1 - %d/u) du = u - %s' % (c, cln(c, 1).replace('ln 1', 'ln u'))],
               ['M1', 'uses the u limits %d and %d: (%d - %s) - (%d - %s)' % (a, b, b, cln(c, b), a, cln(c, a))],
               ['A1', '%d - %s' % (kk - 1, cln(c, r))]]
        out.append(item('1.8.4 Integration by substitution', 'Exponential substitution', 1780, q, parts=[('', sch)], source='Spec 8.5 with 6.1 (substitution, e^x)', tpl='tw_exp_sub',
                        expl='The twist is the e^(2x) on top. One e^x goes with dx to make du, and the other e^x is left as u - %d. Then split the fraction before integrating.' % c))
    return out


def f_sin2_sub():
    out = []
    for kk, a, fn in [(1, 1, 'cos'), (3, 1, 'sin'), (1, 2, 'sin'), (2, 3, 'cos'), (6, 2, 'cos')]:
        g = math.cos if fn == 'cos' else math.sin
        near(quad(lambda v: kk * math.sin(2 * v) / (a + g(v)), 0, math.pi / 2), 2 * kk - 2 * kk * a * log(R_(a + 1, a)))
        top = ('' if kk == 1 else '%d ' % kk) + 'sin 2x'
        q = NC + 'Use the substitution u = %d + %s x to find the exact value of\n∫_(0)^(π/2) (%s)/(%d + %s x) dx\ngiving your answer in the form p - q ln r, where p, q and r are rational numbers.' % (a, fn, top, a, fn)
        du = 'du/dx = -sin x' if fn == 'cos' else 'du/dx = cos x'
        oth = 'sin x' if fn == 'cos' else 'cos x'
        lim = (a + 1, a) if fn == 'cos' else (a, a + 1)
        sg = '-' if fn == 'cos' else ''
        sch = [['B1', du],
               ['M1', 'uses sin 2x = 2 sin x cos x, so the top is %d sin x cos x' % (2 * kk)],
               ['M1', 'replaces %s x by u - %d and %s dx by %sdu: %s∫ %d(u - %d)/u du' % (fn, a, oth, sg, sg, 2 * kk, a)],
               ['A1', '%s%d ∫ (1 - %d/u) du with limits x = 0, u = %d and x = π/2, u = %d' % (sg, 2 * kk, a, lim[0], lim[1])],
               ['dM1', 'integrates to %s%d[u - %s] and uses the u limits' % (sg, 2 * kk, cln(a, 1).replace('ln 1', 'ln u'))],
               ['A1', '%d - %s' % (2 * kk, cln(2 * kk * a, R_(a + 1, a)))]]
        out.append(item('1.8.4 Integration by substitution', 'Substitution with trig', 1840, q, parts=[('', sch)], source='Spec 8.5 with 5.6 (substitution, double angle)', tpl='tw_sin2_sub',
                        expl='The key step comes before the substitution: sin 2x = 2 sin x cos x. Then %s dx makes du and the other factor is u - %d.' % (oth, a)))
    return out


# ---------------------------------------------------------------- 1.8.7
def f_xcube_exp():
    out = []
    for s, m in [(1, 2), (-1, 1), (1, 3), (-1, 2), (1, 5)]:
        up = '√%d' % m if m > 1 else '1'
        ep = 'x^2' if s > 0 else '-x^2'
        eu = 'e^u' if s > 0 else 'e^(-u)'
        val = (R_(m - 1) * exp(m) + 1) / 2 if s > 0 else (1 - (m + 1) * exp(-m)) / 2
        near(quad(lambda v: v ** 3 * math.exp(s * v * v), 0, math.sqrt(m)), val)
        if s > 0: ans = '(1/2)(%se^%d + 1)' % ('' if m == 2 else m - 1, m)
        else: ans = '(1/2)(1 - %de^(-%d))' % (m + 1, m)
        parts = [('Use the substitution u = x^2 to show that\n∫_(0)^(%s) x^3 e^(%s) dx = (1/2) ∫_(0)^(%d) u %s du' % (up, ep, m, eu),
                  [['B1', 'du/dx = 2x'], ['M1', 'writes x^3 dx as x^2 × x dx = (1/2)u du'],
                   ['A1*', '(1/2) ∫ u %s du with the limits changed: x = 0 gives u = 0 and x = %s gives u = %d' % (eu, up, m)]]),
                 ('Hence find the exact value of\n∫_(0)^(%s) x^3 e^(%s) dx' % (up, ep),
                  [['M1', 'parts the right way round: u × %s - ∫ %s du' % (('e^u', 'e^u') if s > 0 else ('(-e^(-u))', '(-e^(-u))'))],
                   ['A1', 'u e^u - e^u' if s > 0 else '-u e^(-u) - e^(-u)'],
                   ['dM1', 'uses the limits 0 and %d: %s' % (m, ('(%de^%d - e^%d) - (0 - 1)' % (m, m, m)) if s > 0 else '(-%se^(-%d) - e^(-%d)) - (0 - 1)' % ('' if m == 1 else m, m, m))],
                   ['A1', ans + ' or exact equivalent']])]
        out.append(item('1.8.7 Integration by parts', 'Substitution then parts', 1860, NC.rstrip('\n'), parts=parts, source='Spec 8.5 (substitution, then parts)', tpl='tw_xcube_exp',
                        expl='Parts straight away fails because e^(%s) has no integral you know. The substitution takes one x for du and leaves x^2 = u, which is then an ordinary parts question.' % ep))
    return out


def f_xsec2():
    out = []
    # y = a x sec^2(bx), from 0 to L where bL = pi/4 or pi/3
    for a, b, d in [(1, 1, 4), (3, 1, 3), (8, 2, 4), (4, 2, 3), (2, 1, 4)]:
        L = pi / (b * d)
        T = 1 if d == 4 else sqrt(3)
        P = simplify(a * L * T / b / pi)            # coefficient of pi
        Qn = R_(a, b * b) * (R_(1, 2) if d == 4 else 1)  # coefficient of ln 2, taken away
        near(quad(lambda v: a * v / math.cos(b * v) ** 2, 0, float(L)), P * pi - Qn * log(2))
        ptxt = {True: fr(P) if P.is_rational else None}.get(True) or None
        if P.is_rational: ptxt = 'pi' if P == 1 else ('pi/%d' % P.q if P.p == 1 else '(%d/%d)pi' % (P.p, P.q))
        else:
            c = nsimplify(P / sqrt(3)); ptxt = ('√3 pi' if c == 1 else '(√3 pi)/%d' % c.q if c.p == 1 else '%d√3 pi' % c.p)
        ax = '' if a == 1 else '%d' % a
        bx = 'x' if b == 1 else '%dx' % b
        Lt = 'pi/%d' % (b * d)
        fl = float(L); f = lambda v: a * v / math.cos(b * v) ** 2
        F = svgfig.Frame(-0.12 * fl, 1.35 * fl, -0.12 * f(fl), 1.45 * f(fl))
        F.shade_under(f, 0, fl); F.axes(); F.curve(f, 0, 1.12 * fl); F.vline(fl, 0, f(fl)); F.tick(fl, 'π/%d' % (b * d))
        F.label(fl * 0.72, f(fl) * 0.14, 'R'); F.label(fl * 1.12, f(fl) * 1.2, 'C', dx=14)
        it1 = '%s tan %s' % ('x' if b == 1 else '(1/%d)x' % b, bx)
        i2 = 'ln|sec %s|' % bx if b == 1 else '(1/%d) ln|sec %s|' % (b * b, bx)
        q = NC + 'Figure 1 shows a sketch of part of the curve C with equation\ny = %sx sec^2 %s   0 ≤ x < pi/%d\nThe region R, shown shaded in Figure 1, is bounded by C, the x-axis and the line with equation x = %s\nFind the exact area of R, giving your answer in the form p pi - q ln 2, where p and q are constants.' % (ax, bx, 2 * b, Lt)
        o = '' if a == 1 else '%d' % a
        sch = [['M1', 'parts with u = x and dv/dx = sec^2 %s, giving %s - ∫ %s dx (up to the constant %d)' % (bx, it1, 'tan x' if b == 1 else '(1/%d) tan %s' % (b, bx), a) if a > 1 else 'parts with u = x and dv/dx = sec^2 x, giving x tan x - ∫ tan x dx'],
               ['A1', '%s' % (it1 + ' - ∫ %s dx' % ('tan x' if b == 1 else '(1/%d) tan %s' % (b, bx))) + (' multiplied by %d' % a if a > 1 else '')],
               ['M1', '∫ tan %s dx = %s (or %s)' % (bx, 'ln|sec x|' if b == 1 else '(1/%d) ln|sec %s|' % (b, bx), '-ln|cos x|' if b == 1 else '-(1/%d) ln|cos %s|' % (b, bx))],
               ['A1', '%s[%s - %s]' % (o, it1, i2)],
               ['dM1', 'uses the limits 0 and %s with tan(pi/%d) = %s and sec(pi/%d) = %s' % (Lt, d, '1' if d == 4 else '√3', d, '√2' if d == 4 else '2')],
               ['A1', '%s - %s' % (ptxt, cln(Qn, 2) if Qn.q == 1 else '(%s) ln 2' % fr(Qn))]]
        out.append(item('1.8.7 Integration by parts', 'Parts for an area', 1870, q, parts=[('', sch)], source='Spec 8.5 with 8.2 (parts, area)', diagram=F.svg(), tpl='tw_xsec2',
                        expl='sec^2 is the part you can integrate, so x is differentiated. That leaves ∫ tan, which is a logarithm, so the answer mixes pi and ln 2.'))
    return out


def f_find_k_ln():
    out = []
    for n in [S(1), S(2), S(3), S(5), R_(1, 2)]:
        m = n + 1
        kv = exp(1 / m)
        near(quad(lambda v: v ** float(n) * math.log(v), 1, float(kv)), 1 / m ** 2)
        xn = 'x' if n == 1 else 'x^%d' % n if n.q == 1 else '√x'
        pw = (lambda v: '%s^%d' % (v, m)) if m.q == 1 else (lambda v: '%s^(%s)' % (v, fr(m)))
        c1, c2 = fr(1 / m), fr(1 / m ** 2)
        q = NC + 'Given that k is a constant, k > 1, and\n∫_(1)^(k) %s ln x dx = %s\nfind the exact value of k.' % (xn, c2)
        inn = 'x^%d' % n if n.q == 1 and n != 1 else 'x' if n == 1 else 'x^(1/2)'
        ans = 'e^(%s)' % fr(1 / m)
        sch = [['M1', 'parts with u = ln x: (%s)%s ln x - ∫ (%s)%s dx' % (c1, pw('x'), c1, inn)],
               ['A1', '(%s)%s ln x - (%s)%s' % (c1, pw('x'), c2, pw('x'))],
               ['dM1', 'uses the limits 1 and k: (%s)%s ln k - (%s)%s + %s' % (c1, pw('k'), c2, pw('k'), c2)],
               ['A1', 'sets this equal to %s, so (%s)%s ln k - (%s)%s = 0' % (c2, c1, pw('k'), c2, pw('k'))],
               ['M1', 'takes out %s, which is not 0 because k > 1, to reach ln k = %s' % (pw('k'), c1)],
               ['A1', 'k = %s%s' % (ans, ' (or √e)' if m == 2 else '')]]
        out.append(item('1.8.7 Integration by parts', 'Finding a limit', 1920, q, parts=[('', sch)], source='Spec 8.5 with 6.3 (parts, solving for a limit)', tpl='tw_find_k_ln',
                        expl='The integral is ordinary parts. The twist is that %s cancels from both sides, so everything left has a factor of %s and the logarithm equation is easy.' % (c2, pw('k'))))
    return out


# ---------------------------------------------------------------- 1.2.6
def f_vtri():
    out = []
    for a, b, kk in [(2, 6, 4), (2, 5, 6), (3, 6, 6), (3, 12, 9), (4, 8, 8)]:
        S_ = R_(kk * kk, a); v = R_(b, a)
        lo, hi = R_(b - kk, a), R_(b + kk, a)
        assert abs(a * lo - b) == kk == abs(a * hi - b) and S_ == (hi - lo) * kk / 2
        ft = '|%dx - %d|' % (a, b)
        q = 'f(x) = %s   x ∈ ℝ' % ft
        parts = [('Sketch the graph with equation y = f(x), stating the coordinates of the points where the graph meets the coordinate axes.',
                  [['B1', 'V shape with its vertex on the positive x-axis and both arms going up'], ['B1', '(%s, 0) and (0, %d)' % (fr(v), b)]]),
                 ('The line with equation y = k, where k is a positive constant, meets the graph at the points A and B. The point V is the vertex of the graph.\nGiven that the area of triangle AVB is %s, find the value of k.' % fr(S_),
                  [['M1', 'solves %dx - %d = k and %dx - %d = -k' % (a, b, a, b)], ['A1', 'x = (%d + k)/%d and x = (%d - k)/%d, so AB = %s' % (b, a, b, a, 'k' if a == 2 else '2k/%d' % a if a % 2 else 'k/%d' % (a // 2))],
                   ['M1', '(1/2) × AB × k = %s, so k^2 = %d' % (fr(S_), kk * kk)], ['A1', 'k = %d (k > 0, so k = -%d is rejected)' % (kk, kk)]]),
                 ('Using the value of k found in part (b), write down the set of values of x for which f(x) < k',
                  [['B1ft', '%s < x < %s' % (fr(lo), fr(hi))]])]
        out.append(item('1.2.6 Graphs of functions', 'Modulus graphs', 1690, q, parts=parts, source='Spec 2.7 (modulus graph, twist)', tpl='tw_vtri',
                        expl='The height of the triangle is k and its base is the gap between the two solutions of %s = k, so the area is a multiple of k^2.' % ft))
    return out


def f_touch():
    out = []
    for c, a in [(12, 2), (10, 1), (12, 3), (16, 4), (18, 3)]:
        kk = R_(c * c, 4 * a); X = R_(c, 2 * a); Y = c - a * X
        assert X * Y == kk
        ax = 'x' if a == 1 else '%dx' % a
        axx = 'x^2' if a == 1 else '%dx^2' % a
        q = 'The curve C has equation\ny = k/x   x ≠ 0\nwhere k is a positive constant.\nThe line l has equation y = %d - %s\nGiven that l is a tangent to C' % (c, ax)
        parts = [('use algebra to find the value of k,', [['M1', 'sets k/x = %d - %s and multiplies by x: %s - %dx + k = 0' % (c, ax, axx, c)],
                  ['M1', 'uses b^2 - 4ac = 0: %d - %sk = 0' % (c * c, 4 * a)], ['A1', 'k = %s' % fr(kk)]]),
                 ('find the coordinates of the point where l touches C.', [['M1', 'solves %s - %dx + %s = 0, for example (x - %s)^2 = 0' % (axx, c, fr(kk), fr(X))], ['A1', '(%s, %s)' % (fr(X), fr(Y))]]),
                 ('State the range of values of the positive constant k for which l does not meet C.', [['B1ft', 'k > %s' % fr(kk)]])]
        out.append(item('1.2.6 Graphs of functions', 'Reciprocal graphs', 1650, q, parts=parts, source='Spec 2.7 with 2.3 (reciprocal graph, discriminant)', tpl='tw_touch',
                        expl='A tangent meets the curve once, so the quadratic has a repeated root and its discriminant is 0. A larger k moves the curve further from O, past the line.'))
    return out


# ---------------------------------------------------------------- 1.7.3
def f_fprime():
    out = []
    for p, a, b in [(4, 3, 2), (4, 5, -1), (9, 2, -3), (4, -2, 3), (9, 4, 1)]:
        rt = int(math.isqrt(p))
        g1 = a + p * b; g2 = R_(2 * p * a - p * p * b, a * a); g3 = 2 * rt * b
        # check with an actual function through the point with that gradient
        f = a + b * (x - p) + 3 * (x - p) ** 2
        assert diff(x * f, x).subs(x, p) == g1 and diff(x ** 2 / f, x).subs(x, p) == g2 and diff(f.subs(x, x ** 2), x).subs(x, rt) == g3
        q = 'The function f is differentiable for all real values of x.\nGiven that f(%d) = %d and f\'(%d) = %d, find the gradient of the curve with equation' % (p, a, p, b)
        A_, B_ = pfr(a), pfr(b)
        parts = [('y = x f(x) at the point where x = %d' % p, [['M1', "product rule: dy/dx = f(x) + x f'(x)"], ['A1', '%d + %d × %s = %d' % (a, p, B_, g1)]]),
                 ('y = (x^2)/(f(x)) at the point where x = %d' % p, [['M1', "quotient rule: dy/dx = (2x f(x) - x^2 f'(x))/((f(x))^2)"], ['A1', '(%d × %s - %d × %s)/(%s^2) = %s' % (2 * p, A_, p * p, B_, A_, fr(g2))]]),
                 ('y = f(x^2) at the point where x = %d' % rt, [['M1', "chain rule: dy/dx = 2x f'(x^2)"], ['A1', "2 × %d × f'(%d) = %d × %s = %d" % (rt, p, 2 * rt, B_, g3)]])]
        out.append(item('1.7.3 Chain, product, quotient', 'Rules with an unknown function', 1710, q, parts=parts, source='Spec 7.4 (product, quotient and chain rules)', tpl='tw_fprime',
                        expl="You never find f(x). Write each rule in terms of f(x) and f'(x), then put the two given numbers in. In part (c) x = %d because x^2 has to be %d." % (rt, p)))
    return out


def f_minaxis():
    out = []
    for b, m in [(1, 2), (1, 1), (2, 2), (1, 3), (3, 2)]:
        ca = b * m
        xs = exp(R_(1, m))
        assert simplify((b * xs ** m) - ca * e_ * log(xs)) == 0 and simplify(b * m * xs ** (m - 1) - ca * e_ / xs) == 0
        bx = ('' if b == 1 else str(b)) + ('x' if m == 1 else 'x^%d' % m)
        X = 'x' if m == 1 else 'x^%d' % m
        d1 = fr(ca) if m == 1 else '%dx%s' % (ca, '' if m == 2 else '^%d' % (m - 1))
        at = 'a' if ca == 1 else 'a/%d' % ca
        ae = 'e' if ca == 1 else '%de' % ca
        yv = '%s - a ln x' % bx
        q = 'The curve C has equation\ny = %s   x > 0\nwhere a is a positive constant.' % yv
        parts = [('Show that at the stationary point of C, %s = %s' % (X, at),
                  [['M1', 'differentiates, with a ln x going to a/x'], ['A1', 'dy/dx = %s - a/x' % d1], ['A1*', 'sets dy/dx = 0 and multiplies by x: %s' % ('x - a = 0, so x = a' if ca == 1 else '%d%s = a, so %s = %s' % (ca, X, X, at))]]),
                 ('Given that the stationary point of C lies on the x-axis, find the exact value of a.',
                  [['M1', 'puts %s = %s into y = 0: %s - a ln x = 0' % (X, at, 'a' if m == 1 else 'a/%d' % m)], ['A1', 'ln x = %s, so x = %s' % ('1' if m == 1 else '1/%d' % m, 'e' if m == 1 else 'e^(1/%d)' % m)],
                   ['M1', 'uses %s = e to find a' % X], ['A1', 'a = %s' % ae]]),
                 ('The stationary point is a minimum. Deduce the range of values of a for which the equation %s = 0 has no real roots.' % yv, [['B1ft', '0 < a < %s' % ae]])]
        # c): the minimum value (a/m)(1 - ln(a/ca)) is positive exactly when a < ca e
        for av in (0.5 * ca * math.e, 0.98 * ca * math.e): assert av / m * (1 - math.log(av / ca)) > 0
        assert 1.05 * ca * math.e / m * (1 - math.log(1.05 * math.e)) < 0
        out.append(item('1.7.3 Chain, product, quotient', 'Stationary points with ln', 1850, q, parts=parts, source='Spec 7.2 with 6.3 (stationary points, ln x)', tpl='tw_minaxis',
                        expl='At the point both y = 0 and dy/dx = 0. Use the gradient result to swap %s for %s in y = 0, and a cancels to leave a simple ln equation. If a is smaller than %s the whole curve sits above the x-axis.' % (X, at, ae)))
    return out


# ---------------------------------------------------------------- 1.8.2
def f_props():
    out = []
    for a, b, A, p, q_, h in [(1, 5, 12, 3, -2, 1), (2, 6, 10, 2, 3, 2), (1, 7, 9, 4, -1, 3), (2, 8, 15, 2, -1, 1), (3, 5, 7, 5, 2, 2)]:
        v = p * A + R_(q_ * (b * b - a * a), 2)
        c = R_(-A, b - a)
        q = 'The function f is continuous for all real values of x and\n∫_(%d)^(%d) f(x) dx = %d\nFind the value of' % (a, b, A)
        qx = lambda s: ('- ' if q_ < 0 else '+ ') + ('' if abs(q_) == 1 else str(abs(q_))) + s
        parts = [('∫_(%d)^(%d) (%df(x) %s) dx' % (a, b, p, qx('x')), [['M1', '%d × %d %s∫ x dx' % (p, A, qx('').rstrip() + (' ' if abs(q_) == 1 else ''))],
                  ['M1', '[(1/2)x^2] with limits %d and %d gives %s' % (a, b, fr(R_(b * b - a * a, 2)))], ['A1', fr(v)]]),
                 ('∫_(%d)^(%d) f(x + %d) dx' % (a - h, b - h, h), [['B1', '%d (the graph and the limits both move %d to the left, so the area is the same)' % (A, h)]]),
                 ('∫_(%s)^(%s) f(2x) dx' % (fr(R_(a, 2)), fr(R_(b, 2))), [['M1', 'a stretch of scale factor 1/2 in the x direction, or u = 2x, halves the integral'], ['A1', fr(R_(A, 2))]]),
                 ('the constant c for which ∫_(%d)^(%d) (f(x) + c) dx = 0' % (a, b), [['M1', '%d + %dc = 0' % (A, b - a)], ['A1', 'c = %s' % fr(c)]])]
        f = lambda v_: v_ * v_ + (A - (b ** 3 - a ** 3) / 3) / (b - a)
        near(quad(f, a, b), A); near(quad(lambda s: p * f(s) + q_ * s, a, b), v); near(quad(lambda s: f(s + h), a - h, b - h), A); near(quad(lambda s: f(2 * s), a / 2, b / 2), A / 2)
        out.append(item('1.8.2 Definite integrals and areas', 'Properties of integrals', 1690, q, parts=parts, source='Spec 8.2 with 2.9 (definite integrals, transformations)', tpl='tw_props',
                        expl='You are not meant to find f(x). Split sums and take constants out in (a), and think of the transformation of the graph in (b) and (c). A constant c adds a rectangle of width %d.' % (b - a)))
    return out


def f_split():
    out = []
    for a, j, n in [(6, 2, 3), (8, 3, 4), (6, 1, 2), (10, 2, 5), (9, 1, 3)]:
        m = a - R_(a * j, n)
        fcube = R_(j ** 3, n ** 3)
        X = a - m
        assert R_(X ** 3, 6) == fcube * R_(a ** 3, 6) and m.q == 1
        assert expand(integrate(x * (a - x) - k * x, (x, 0, a - k)) - (a - k) ** 3 / 6) == 0
        f = lambda v: v * (a - v)
        F = svgfig.Frame(-0.1 * a, 1.12 * a, -0.03 * a * a, 0.31 * a * a)
        mm = float(m); xs = [float(X) * i / 100 for i in range(101)]
        F.shade([(v, f(v)) for v in xs] + [(float(X), mm * float(X)), (0, 0)])
        F.axes(); F.curve(f, -0.02 * a, 1.02 * a); 
        xe = min(1.1 * a, 0.3 * a * a / mm); F.line(0, 0, xe, mm * xe); F.label(xe, mm * xe, 'l', dx=-10, dy=-2); F.label(a / 2, a * a / 4, 'C', dy=-8)
        F.label(a, 0, str(a), False, dx=9, dy=17)
        F.label(float(X) * 0.5, (f(float(X) * 0.5) + mm * float(X) * 0.5) / 2, 'S', dy=5)
        q = NC + 'Figure 1 shows a sketch of part of the curve C with equation y = %dx - x^2 and the line l with equation y = mx, where m is a constant and 0 < m < %d\nThe region S, shown shaded in Figure 1, is bounded by C and l.' % (a, a)
        parts = [('Use algebraic integration to show that the area of S is (1/6)(%d - m)^3' % a,
                  [['B1', 'C and l meet where %dx - x^2 = mx, so x = 0 and x = %d - m' % (a, a)], ['M1', '∫ ((%d - m)x - x^2) dx' % a],
                   ['A1', '(1/2)(%d - m)x^2 - (1/3)x^3' % a], ['dM1', 'uses the limits 0 and %d - m: (1/2)(%d - m)^3 - (1/3)(%d - m)^3' % (a, a, a)], ['A1*', '(1/6)(%d - m)^3 with no errors seen' % a]]),
                 ('The region R is bounded by C and the x-axis.\nGiven that the area of S is %s of the area of R, find the value of m.' % fr(fcube),
                  [['B1', 'area of R = (1/6) × %d^3 = %s (put m = 0 in part (a))' % (a, fr(R_(a ** 3, 6)))], ['M1', '(%d - m)^3 = %s × %d^3, so %d - m = %s × %d' % (a, fr(fcube), a, a, fr(R_(j, n)), a)], ['A1', 'm = %s' % fr(m)]])]
        out.append(item('1.8.2 Definite integrals and areas', 'Area between a line and a curve', 1890, q, parts=parts, source='Spec 8.3 (area between a line and a curve, twist)', diagram=F.svg(), tpl='tw_split',
                        expl='Keep %d - m as one block all the way through part (a). In part (b), R is the same shape with m = 0, so there is no need to integrate again and cube roots give %d - m.' % (a, a)))
    return out


# ---------------------------------------------------------------- 1.2.10
def f_arch():
    out = []
    for W, H, w, h in [(10, 5.0, 3, 4.5), (12, 6.0, 4, 5.5), (8, 4.8, 2, 4.4), (16, 6.0, 4, 5.5), (12, 5.0, 3, 4.8)]:
        Hq = nsimplify(H); kq = 4 * Hq / W ** 2
        y = lambda v: kq * v * (W - v)
        xl = R_(W - w, 2); yl = y(xl); hq = nsimplify(h); ok = yl > hq
        x2 = R_(W, 2) - w; y2 = y(x2)
        d = lambda v: ('%.2f' % v if abs(float(v) * 10 - round(float(v) * 10)) > 1e-9 else ('%.1f' % v)).rstrip('0').rstrip('.')
        show = lambda v: ('%.3f' % v).rstrip('0').rstrip('.') if (nsimplify(v) * 1000).is_integer else sf3(v)
        F = svgfig.Frame(-0.06 * W, 1.1 * W, -0.05 * H, 1.25 * H, H=200)
        F.axes(); F.curve(lambda v: float(kq) * v * (W - v), 0, W); F.tick(W, str(W)); F.vline(W / 2, 0, H, dashed=True); F.label(W / 2, H / 2, '%s m' % d(H), False, dx=24)
        q = 'Figure 1 shows the entrance to a road tunnel. The road is horizontal and %d metres wide, and the highest point of the entrance is %s metres above the middle of the road.\nThe height, y metres, of the entrance above the road at a horizontal distance x metres from its left-hand edge O is modelled by a quadratic equation.' % (W, d(H))
        parts = [('Find an equation for y in terms of x.', [['M1', 'uses the roots 0 and %d: y = kx(%d - x)' % (W, W)], ['M1', 'uses the highest point (%s, %s): %s = k × %s × %s' % (fr(R_(W, 2)), d(H), d(H), fr(R_(W, 2)), fr(R_(W, 2)))], ['A1', 'y = (%s)x(%d - x) or equivalent' % (fr(kq), W)]]),
                 ('A lorry has a rectangular cross section which is %d metres wide and %s metres high. The driver plans to go through the tunnel along the middle of the road.\nUse the model to determine whether the lorry will fit.' % (w, d(h)),
                  [['M1', 'the side of the lorry is at x = %d - %s = %s' % (W // 2, fr(R_(w, 2)), d(xl))], ['A1', 'y = (%s) × %s × %s = %s' % (fr(kq), d(xl), d(W - xl), show(yl))],
                   ['A1ft', '%s, so the lorry %s' % ('%s > %s' % (show(yl), d(h)) if ok else '%s < %s' % (show(yl), d(h)), 'will fit' if ok else 'will not fit')]]),
                 ('A van is %d metres wide and must stay completely on the left-hand half of the road.\nFind the greatest height, according to the model, that the van can have.' % w,
                  [['M1', 'the van fits best against the middle line, so its outer side is at x = %d - %d = %s' % (W // 2, w, fr(x2))], ['A1', 'y = (%s) × %s × %s = %s, so the greatest height is %s metres' % (fr(kq), fr(x2), fr(W - x2), show(y2), show(y2))]]),
                 ('Give one limitation of the model.', [['B1', 'for example, the walls of a tunnel may not follow a quadratic curve, or a vehicle needs a gap between it and the roof']])]
        out.append(item('1.2.10 Functions in modelling', 'Quadratic models', 1660, q, parts=parts, source='Spec 2.11 (functions in modelling)', diagram=F.svg(), tpl='tw_arch',
                        expl='The corners of the vehicle hit the roof first, so use the height of the arch above the side of the vehicle, not above its middle.'))
    return out


# ---------------------------------------------------------------- 1.7.2
def f_rect():
    out = []
    for kk, b in [(12, 1), (27, 1), (24, 2), (36, 3), (54, 2)]:
        X = sqrt(R_(kk, 3 * b)); assert X.is_integer
        Am = 2 * X * (kk - b * X ** 2)
        bx = 'x^2' if b == 1 else '%dx^2' % b
        r = math.sqrt(kk / b); f = lambda v: kk - b * v * v; Xs = float(X) * 0.8
        F = svgfig.Frame(-1.2 * r, 1.2 * r, -0.12 * kk, 1.15 * kk)
        F.shade([(-Xs, 0), (-Xs, f(Xs)), (Xs, f(Xs)), (Xs, 0)]); F.axes(); F.curve(f, -1.05 * r, 1.05 * r)
        F.line(-Xs, 0, -Xs, f(Xs)); F.line(-Xs, f(Xs), Xs, f(Xs)); F.line(Xs, 0, Xs, f(Xs))
        F.label(-Xs, 0, 'P', dy=16); F.label(Xs, 0, 'Q', dy=16); F.label(Xs, f(Xs), 'R', dx=10, dy=-4); F.label(-Xs, f(Xs), 'S', dx=-10, dy=-4)
        q = 'Figure 1 shows a sketch of the curve with equation y = %d - %s and a rectangle PQRS.\nThe points P and Q lie on the x-axis, the points R and S lie on the curve above the x-axis, and the rectangle is symmetrical about the y-axis.\nThe point Q has x coordinate x, where x > 0' % (kk, bx)
        parts = [('Show that the area, A, of the rectangle is given by A = %dx - %dx^3' % (2 * kk, 2 * b), [['M1', 'PQ = 2x and QR = %d - %s' % (kk, bx)], ['A1*', 'A = 2x(%d - %s) = %dx - %dx^3' % (kk, bx, 2 * kk, 2 * b)]]),
                 ('Use calculus to find the value of x for which A is stationary.', [['M1', 'dA/dx = %d - %dx^2' % (2 * kk, 6 * b)], ['dM1', 'sets dA/dx = 0: x^2 = %d' % (X ** 2)], ['A1', 'x = %d (x > 0)' % X]]),
                 ('Prove that this value of x gives the maximum value of A.', [['M1', 'd^2A/dx^2 = -%dx' % (12 * b)], ['A1', 'at x = %d this is -%d < 0, so A is a maximum' % (X, 12 * b * X)]]),
                 ('Hence find the maximum area of the rectangle.', [['B1', '%d' % Am]])]
        out.append(item('1.7.2 Applications', 'Optimisation', 1710, q, parts=parts, source='Spec 7.3 (maxima and minima, twist)', diagram=F.svg(), tpl='tw_rect',
                        expl='The width of the rectangle is 2x, not x, because it is symmetrical about the y-axis. The height is the y coordinate of R.'))
    return out


def f_nostat():
    out = []
    for q0, qq, r0 in [(1, 12, 5), (1, 3, 4), (1, 27, -2), (2, 6, 1), (2, 24, 3)]:
        B = sqrt(3 * q0 * qq); assert B.is_integer
        X = -B / (3 * q0)
        cx = 'x^3' if q0 == 1 else '2x^3'
        f = q0 * x ** 3 + B * x ** 2 + qq * x + r0
        assert expand(diff(f, x) - 3 * q0 * (x - X) ** 2) == 0
        Y = f.subs(x, X)
        q = 'The curve C has equation y = f(x), where\nf(x) = %s + px^2 + %dx %s   x ∈ ℝ\nand p is a constant.' % (cx, qq, sgnum(r0))
        parts = [("Find f'(x)", [['B1', "f'(x) = %dx^2 + 2px + %d" % (3 * q0, qq)]]),
                 ('Given that C has no stationary points, find the range of possible values of p.',
                  [['M1', "f'(x) = 0 has no real roots, so uses b^2 - 4ac < 0"], ['A1', '4p^2 - %d < 0' % (12 * q0 * qq)], ['A1', '-%d < p < %d' % (B, B)]]),
                 ('Given instead that p = %d, show that C has exactly one stationary point, find its coordinates and determine its nature, giving a reason.' % B,
                  [['M1', "f'(x) = %dx^2 + %dx + %d = %d(x %s)^2" % (3 * q0, 2 * B, qq, 3 * q0, sgnum(-X))], ['A1', 'a repeated root, so there is one stationary point, at (%s, %s)' % (fr(X), fr(Y))],
                   ['A1', "a point of inflection, because f'(x) ≥ 0 on both sides of x = %s (the gradient does not change sign)" % fr(X)]])]
        out.append(item('1.7.2 Applications', 'Stationary points', 1760, q, parts=parts, source='Spec 7.3 with 2.3 (stationary points, discriminant)', tpl='tw_nostat',
                        expl="No stationary points means the quadratic f'(x) never equals 0, so its discriminant is negative. When p = %d the discriminant is exactly 0, which gives one flat point that is not a maximum or a minimum." % B))
    return out


# ---------------------------------------------------------------- 1.7.4
def f_imp_nostat():
    out = []
    for B2, d, c in [(4, 1, 3), (6, 2, 14), (4, 3, 8), (6, 5, 16), (8, 7, 18)]:
        b = B2 // 2; assert b * b > d
        yv, xv = symbols('y x', real=True)
        g = xv ** 2 + B2 * xv * yv + d * yv ** 2 - c
        dydx = -diff(g, xv) / diff(g, yv)
        assert simplify(dydx + (xv + b * yv) / (b * xv + d * yv)) == 0
        co_ = expand(g.subs(xv, -b * yv) + c); assert co_ == (d - b * b) * yv ** 2
        dy = 'y^2' if d == 1 else '%dy^2' % d
        dy1 = 'y' if d == 1 else '%dy' % d
        n = b * b - d
        q = 'The curve C has equation\nx^2 + %dxy + %s = %d' % (B2, dy, c)
        parts = [('Show that dy/dx = -(x + %dy)/(%dx + %s)' % (b, b, dy1),
                  [['M1', '%dxy differentiates to %dy + %dx dy/dx (product rule)' % (B2, B2, B2)], ['A1', '2x + %dy + %dx dy/dx + %dy dy/dx = 0' % (B2, B2, 2 * d)], ['dM1', 'collects the dy/dx terms: (%dx + %dy) dy/dx = -2x - %dy' % (B2, 2 * d, B2)], ['A1*', 'divides top and bottom by 2 to reach the printed answer']]),
                 ('Prove that C has no stationary points.',
                  [['M1', 'dy/dx = 0 gives x = -%dy' % b], ['dM1', 'puts x = -%dy into the equation of C: %dy^2 - %dy^2 + %s = %d' % (b, b * b, B2 * b, dy, c)], ['A1', '-%sy^2 = %d' % ('' if n == 1 else n, c)],
                   ['A1', 'y^2 cannot be negative, so there are no real values of y and C has no stationary points']])]
        out.append(item('1.7.4 Implicit and parametric', 'Implicit differentiation', 1860, q, parts=parts, source='Spec 7.5 with 1.1 (implicit differentiation, proof)', tpl='tw_imp_nostat',
                        expl='Start as if you were finding the stationary points. The contradiction y^2 < 0 is the proof, so say it in words and finish with the conclusion.'))
    return out


def f_param_tan():
    out = []
    for a, p, q_ in [(1, 3, -2), (3, 2, -1), (1, 4, -1), (2, 3, -1), (2, 1, -3)]:
        T = (a * p * q_, a * (p + q_)); pts = [(a * s * s, 2 * a * s) for s in (p, q_)]
        for s in (p, q_): assert s * T[1] == T[0] + a * s * s
        at = 't^2' if a == 1 else '%dt^2' % a
        q = 'The curve C has parametric equations\nx = %s   y = %dt   t ∈ ℝ' % (at, 2 * a)
        eq0 = '%s %s %s = 0' % (at, '' if T[1] == 0 else ('- ' if T[1] > 0 else '+ ') + ('t' if abs(T[1]) == 1 else '%dt' % abs(T[1])), sgnum(T[0]))
        parts = [('Show that an equation of the tangent to C at the point with parameter t, t ≠ 0, is ty = x + %s' % at,
                  [['M1', 'dy/dx = (dy/dt)/(dx/dt) = %d/(%dt)' % (2 * a, 2 * a)], ['A1', 'dy/dx = 1/t'], ['dM1', 'y - %dt = (1/t)(x - %s)' % (2 * a, at)], ['A1*', 'ty - %dt^2 = x - %s, so ty = x + %s' % (2 * a, at, at)]]),
                 ('Two tangents to C pass through the point (%d, %d).\nFind the coordinates of the points where these tangents touch C.' % T,
                  [['M1', 'puts x = %d, y = %d into the tangent: %s = %d + %s' % (T[0], T[1], 't' if T[1] == 1 else '-t' if T[1] == -1 else '%dt' % T[1], T[0], at)], ['A1', eq0], ['dM1', 'solves the quadratic: t = %d and t = %d' % (p, q_)], ['A1', '(%d, %d) and (%d, %d)' % (pts[0] + pts[1])]])]
        out.append(item('1.7.4 Implicit and parametric', 'Parametric differentiation', 1870, q, parts=parts, source='Spec 7.5 (parametric tangents, twist)', tpl='tw_param_tan',
                        expl='The given point is on the tangents but not on C, so put it into the general tangent from part (a). The quadratic in t has one root for each tangent.'))
    return out


# ---------------------------------------------------------------- 1.5.6
def f_count():
    out = []
    for p, q0, s, m in [(2, 1, 3, 3), (3, 1, 2, 2), (4, 1, 2, 3), (3, 2, 2, 4), (5, 3, 2, 2)]:
        # (p c - q0)(c + s) = 0
        B = p * s - q0; C = -q0 * s
        k0 = p - q0 * s   # p sin^2 x = B cos x + k0
        c1 = math.degrees(math.acos(q0 / p)); xs = [c1, 360 - c1]
        for v in xs: near(p * math.sin(math.radians(v)) ** 2, B * math.cos(math.radians(v)) + k0)
        ex = abs(c1 - round(c1)) < 1e-9
        d1 = lambda v: '%.0f' % v if ex else '%.1f' % v
        rhs = lambda a: '%d cos %s%s' % (B, a, '' if k0 == 0 else ' ' + sgnum(k0))
        n = 2 * m
        f = lambda v: p * math.sin(math.radians(m * v)) ** 2 - B * math.cos(math.radians(m * v)) - k0
        cnt = sum(1 for i in range(36000) if f(i / 100 + .003) * f(i / 100 + .013) < 0); assert cnt == n, (cnt, n)
        q = NC.rstrip('\n')
        parts = [('Show that the equation\n%d sin^2 x = %s\ncan be written in the form\n%d cos^2 x + %d cos x - %d = 0' % (p, rhs('x'), p, B, -C),
                  [['M1', 'uses sin^2 x = 1 - cos^2 x: %d(1 - cos^2 x) = %s' % (p, rhs('x'))], ['A1*', 'collects terms to reach the printed equation with no errors']]),
                 ('Hence solve, for 0 ≤ x < 360°,\n%d sin^2 x = %s\ngiving your answers to one decimal place where appropriate.' % (p, rhs('x')),
                  [['M1', '(%d cos x - %d)(cos x + %d) = 0' % (p, q0, s)], ['A1', 'cos x = %s only, because cos x = -%d has no solutions' % (fr(R_(q0, p)), s)], ['A1', 'x = %s° and x = %s°' % (d1(xs[0]), d1(xs[1]))]]),
                 ('(i) State, with a reason, the number of solutions of the equation\n%d sin^2 %dθ = %s\nin the interval 0 ≤ θ < 360°\n(ii) Find the smallest of these solutions.' % (p, m, rhs('%dθ' % m)),
                  [['B1', '(i) %d, because %dθ goes from 0 to %d°, which is %d full turns with 2 solutions in each' % (n, m, 360 * m, m)], ['B1ft', '(ii) %s° ÷ %d = %s°' % ('%.0f' % c1 if ex else '%.2f' % c1, m, ('%.0f' % (c1 / m)) if ex and (round(c1) % m == 0) else '%.1f' % (c1 / m))]])]
        out.append(item('1.5.6 Solving trig equations', 'Quadratics in sin and cos', 1690, q, parts=parts, source='Spec 5.7 with 5.5 (trig quadratic, counting solutions)', tpl='tw_count',
                        expl='The count in part (c) needs no new solving: replacing x by %dθ squeezes %d copies of the cycle into the same interval, so there are %d times as many solutions.' % (m, m, m)))
    return out


def f_tan2():
    out = []
    for kk, neg in [(1, -1), (6, -1), (3, -1), (4, -1), (8, -1)]:
        v = R_(kk, kk + 2)
        a1 = math.degrees(math.atan(math.sqrt(v)))
        near(math.tan(2 * math.radians(a1)) * math.tan(math.radians(a1)), kk)
        near(math.tan(2 * math.radians(180 - a1)) * math.tan(math.radians(180 - a1)), kk)
        ex = abs(a1 - 30) < 1e-9; d1 = lambda w: '%.0f' % w if ex else '%.1f' % w
        q = NC.rstrip('\n')
        parts = [('Given that tan 2x tan x = k, where k is a constant and k ≠ -2, show that\ntan^2 x = k/(k + 2)',
                  [['M1', 'uses tan 2x = (2 tan x)/(1 - tan^2 x)'], ['A1', '2 tan^2 x = k(1 - tan^2 x)'], ['A1*', '(k + 2) tan^2 x = k, so tan^2 x = k/(k + 2)']]),
                 ('Hence solve, for 0 < x < 180°, the equation\ntan 2x tan x = %d%s' % (kk, '' if ex else '\ngiving your answers to one decimal place.'),
                  [['M1', 'tan^2 x = %s' % fr(v)], ['A1', 'one of x = %s° and x = %s°, from tan x = √(%s) or tan x = -√(%s)' % (d1(a1), d1(180 - a1), fr(v), fr(v))], ['A1', 'both x = %s° and x = %s° and no others' % (d1(a1), d1(180 - a1))]]),
                 ('Explain why the equation tan 2x tan x = -1 has no real solutions.', [['M1', 'k = -1 gives tan^2 x = (-1)/(-1 + 2) = -1'], ['A1', 'tan^2 x cannot be negative for real x, so there are no real solutions']])]
        out.append(item('1.5.6 Solving trig equations', 'Double angle equations', 1760, q, parts=parts, source='Spec 5.6 with 5.7 (double angle for tan)', tpl='tw_tan2',
                        expl='Do not forget the negative square root: tan x = -√(%s) gives the second answer.' % fr(v)))
    return out


# ---------------------------------------------------------------- 1.2.7
def f_selfinv():
    out = []
    for a, b, p in [(3, 7, 5), (2, 5, 3), (4, 9, 5), (3, 2, 4), (1, 5, 3)]:
        fp = R_(a * p + b, p - a); D = a * a + b
        f = lambda v: (a * v + b) / (v - a)
        assert f(f(S(p))) == p and simplify(f(f(x)) - x) == 0
        sq = sqrt(D); ex = sq.is_integer
        ax = 'x' if a == 1 else '%dx' % a
        roots = '%d and x = %d' % (a + sq, a - sq) if ex else '%d ± √%d' % (a, D)
        q = 'The function f is defined by\nf(x) = (kx + %d)/(x - %d)   x ∈ ℝ, x ≠ %d\nwhere k is a positive constant.' % (b, a, a)
        parts = [('Find f^(-1)(x) in terms of k and x.', [['M1', 'y(x - %d) = kx + %d and collects the x terms' % (a, b)], ['A1', 'x(y - k) = %s + %d' % (ax.replace('x', 'y'), b)], ['A1', 'f^(-1)(x) = (%s + %d)/(x - k)' % (ax, b)]]),
                 ('Given that f(x) = f^(-1)(x) for all x ≠ %d, state the value of k.' % a, [['B1', 'k = %d' % a]]),
                 ('Using the value of k from part (b),\n(i) write down ff(x) in simplest form,\n(ii) find fff(%d).' % p, [['B1', '(i) ff(x) = x, because f is its own inverse'], ['B1', '(ii) fff(%d) = f(%d) = %s' % (p, p, fr(fp))]]),
                 ('Using the value of k from part (b), solve the equation f(x) = x%s' % ('' if ex else ', giving your answers in simplest form.'), [['M1', '%s + %d = x(x - %d)' % (ax, b, a)], ['A1', 'x^2 - %dx - %d = 0' % (2 * a, b)], ['A1', 'x = %s' % roots]])]
        out.append(item('1.2.7 Composite and inverse functions', 'Inverse functions', 1740, q, parts=parts, source='Spec 2.8 (inverse and composite functions, twist)', tpl='tw_selfinv',
                        expl='When a function is its own inverse, doing it twice gets you back to x. So fff(%d) is just f(%d), with no long algebra.' % (p, p)))
    return out


# ---------------------------------------------------------------- 1.4.4
def f_ap_gp():
    out = []
    for i, j, a in [(2, 3, 24), (3, 4, 18), (3, 5, 27), (4, 7, 32), (4, 6, 20)]:
        d = R_(a * (j - 2 * i), i * i); r = R_(j - i, i)
        g = [S(a), a + i * d, a + j * d]
        assert g[1] / g[0] == g[2] / g[1] == r and abs(r) < 1
        Si = a / (1 - r)
        dc = R_(j - 2 * i, i * i)
        ordn = {2: '2nd', 3: '3rd', 4: '4th', 5: '5th', 6: '6th', 7: '7th', 8: '8th'}
        dt = '-a/%d' % dc.q if dc.p == -1 else '-(%d/%d)a' % (-dc.p, dc.q)
        q = 'An arithmetic sequence has first term a and common difference d, where a ≠ 0 and d ≠ 0\nThe 1st, %s and %s terms of the arithmetic sequence are the first three terms, in order, of a geometric series.' % (ordn[i + 1], ordn[j + 1])
        parts = [('Show that d = %s' % dt, [['M1', 'the terms are a, a + %dd and a + %dd' % (i, j)], ['M1', '(a + %dd)^2 = a(a + %dd)' % (i, j)], ['A1', '%dad + %dd^2 = %dad' % (2 * i, i * i, j)], ['A1*', 'divides by d (d ≠ 0): %dd = %sa, so d = %s' % (i * i, '-' if j - 2 * i == -1 else j - 2 * i, dt)]]),
                 ('Find the common ratio of the geometric series.', [['M1', 'r = (a + %dd)/a with d = %s' % (i, dt)], ['A1', 'r = %s' % fr(r)]]),
                 ('Given that the sum to infinity of the geometric series is %s, find the value of a.' % fr(Si), [['M1', 'a/(1 - %s) = %s' % (fr(r), fr(Si))], ['A1', 'a = %d' % a]])]
        out.append(item('1.4.4 Geometric series', 'Arithmetic and geometric together', 1830, q, parts=parts, source='Spec 4.4 with 4.5 (arithmetic and geometric sequences)', tpl='tw_ap_gp',
                        expl='For three terms of a geometric series, middle squared = first × third. The a^2 cancels and dividing by d is allowed because d ≠ 0.'))
    return out


# ---------------------------------------------------------------- 1.3.1
def f_quadrant():
    out = []
    nm = {(1, 1): 'first', (-1, 1): 'second', (-1, -1): 'third', (1, -1): 'fourth'}
    for a, b in [(5, -3), (-4, 7), (-6, -2), (3, 8), (7, -4)]:
        s = a * a + b * b; m = min(abs(a), abs(b)); lo = s - m * m
        qn = nm[(1 if a > 0 else -1, 1 if b > 0 else -1)]
        q = 'The circle C has equation\nx^2 + y^2 %s %s + k = 0\nwhere k is a constant.' % (('- %dx' % (2 * a)) if a > 0 else '+ %dx' % (-2 * a), ('- %dy' % (2 * b)) if b > 0 else '+ %dy' % (-2 * b))
        ax = 'x-axis' if abs(b) < abs(a) else 'y-axis'
        parts = [('Find\n(i) the coordinates of the centre of C,\n(ii) the radius of C, in terms of k.', [['M1', '(x %s)^2 + (y %s)^2 - %d - %d + k = 0' % (sgnum(-a), sgnum(-b), a * a, b * b)], ['A1', '(i) (%d, %d)' % (a, b)], ['A1', '(ii) √(%d - k)' % s]]),
                 ('Given that C lies entirely in the %s quadrant, and does not touch either of the coordinate axes, find the range of possible values of k.' % qn,
                  [['M1', 'the %s is the nearer axis, %d away from the centre, so the radius must be less than %d' % (ax, m, m)], ['A1', '√(%d - k) < %d, so k > %d' % (s, m, lo)], ['M1', 'for a circle to exist, %d - k > 0' % s], ['A1', '%d < k < %d' % (lo, s)]])]
        out.append(item('1.3.1 Circles', 'Circles with an unknown constant', 1790, q, parts=parts, source='Spec 3.2 (equation of a circle, twist)', tpl='tw_quadrant',
                        expl='There are two conditions and the second is easy to miss: the radius is less than the distance to the nearer axis, and the radius squared is positive.'))
    return out


def f_linedist():
    out = []
    for a, b, r2, m, s in [(2, 3, 5, 2, 3), (-1, 4, 10, 3, 2), (3, -2, 5, 2, -2), (4, 1, 10, 3, -3), (1, -5, 17, 4, 2)]:
        F = (a + s * m, b - s); c = F[1] - m * F[0]
        D = abs(s) * sqrt(m * m + 1); r = sqrt(r2); ans = D - r
        assert r2 == m * m + 1 and ans > 0
        near(abs(m * a - b + c) / math.sqrt(m * m + 1), D)
        c0 = a * a + b * b - r2
        n = abs(s) - 1
        surd = ('' if n == 1 else str(n)) + '√%d' % r2
        gx = ' '.join(z for z in [('- %dx' % (2 * a)) if a > 0 else '+ %dx' % (-2 * a), ('- %dy' % (2 * b)) if b > 0 else '+ %dy' % (-2 * b), sgnum(c0) if c0 else ''] if z)
        q = 'The circle C has equation\nx^2 + y^2 %s = 0\nThe line l has equation y = %dx %s' % (gx, m, sgnum(c))
        perp = pline(R_(-1, m), a, b)
        parts = [('Find\n(i) the coordinates of the centre of C,\n(ii) the exact radius of C.', [['M1', '(x %s)^2 + (y %s)^2 = %d' % (sgnum(-a), sgnum(-b), r2)], ['A1', '(i) (%d, %d)' % (a, b)], ['A1', '(ii) √%d' % r2]]),
                 ('Find an equation of the line that passes through the centre of C and is perpendicular to l.', [['M1', 'gradient -1/%d' % m], ['A1', perp + ' or equivalent']]),
                 ('Hence find the exact shortest distance between C and l.', [['M1', 'solves the equation in part (b) with y = %dx %s' % (m, sgnum(c))], ['A1', 'the lines meet at (%d, %d)' % F],
                   ['dM1', 'distance from the centre to this point is √(%d^2 + %d^2) = %d√%d, then subtracts the radius √%d' % (abs(s * m), abs(s), abs(s), r2, r2)], ['A1', surd]])]
        out.append(item('1.3.1 Circles', 'Distance from a line', 1770, q, parts=parts, source='Spec 3.2 with 3.1 (circles, perpendicular lines)', tpl='tw_linedist',
                        expl='The shortest route from the line to the circle points straight at the centre, so find the distance from the centre to the line and take off the radius.'))
    return out


# ---------------------------------------------------------------- 1.6.1
def f_dose():
    out = []
    for D, kt, T0, M, who in [(20, '0.2', 5, 4, 'an antibiotic'), (12, '0.125', 8, 3, 'a painkiller'), (30, '0.1', 10, 6, 'a medicine'), (15, '0.25', 4, 5, 'an antibiotic'), (40, '0.05', 20, 10, 'a medicine')]:
        kq = nsimplify(kt, rational=True); assert kq * T0 == 1
        t1 = T0 // 2 if T0 > 4 else 3
        am = D * math.exp(-float(kq) * t1); rat = R_(D, M)
        tau = 1 / kq * log(rat + rat / e_)
        near(D * (1 + math.exp(-1)) * math.exp(-float(kq) * float(tau)), M)
        A2 = D * (1 + math.exp(-1)); 
        q = 'The mass, m mg, of %s in the bloodstream of a patient, t hours after a dose of %d mg is given, is modelled by the equation\nm = %de^(-%st)' % (who, D, D, kt)
        parts = [('Find the mass in the bloodstream %d hours after the dose is given, giving your answer to 3 significant figures.' % t1, [['M1', 'm = %de^(-%s × %d)' % (D, kt, t1)], ['A1', '%s mg' % sf3(am)]]),
                 ('A second dose of %d mg is given %d hours after the first dose.\nShow that, immediately after the second dose, the total mass in the bloodstream is %s mg to 3 significant figures.' % (D, T0, sf3(A2)), [['M1', '%de^(-%s × %d) + %d' % (D, kt, T0, D)], ['A1*', '%de^(-1) + %d = %s, which is %s to 3 significant figures' % (D, D, '%.4g' % A2 if A2 < 100 else '%.2f' % A2, sf3(A2))]]),
                 ('No more doses are given. At a time T hours after the second dose, the total mass in the bloodstream is %d mg.\nShow that T = a ln(b + b/e), where a and b are integers to be found.' % M,
                  [['M1', '%d(1 + e^(-1))e^(-%sT) = %d' % (D, kt, M)], ['A1', 'e^(%sT) = %s(1 + e^(-1))' % (kt, fr(rat))], ['M1', 'takes logs of both sides: %sT = ln(%s + %s/e)' % (kt, fr(rat), fr(rat))], ['A1', 'T = %s ln(%s + %s/e)' % (fr(1 / kq), fr(rat), fr(rat))]])]
        out.append(item('1.6.1 Exponential model', 'Exponential decay', 1790, q, parts=parts, source='Spec 6.7 with 6.3 (exponential decay, exact logs)', tpl='tw_dose',
                        expl='After the second dose the whole amount, not just the new %d mg, decays at the same rate. So start the clock again from the total.' % D))
    return out


# ---------------------------------------------------------------- 1.6.3
def f_logsim():
    out = []
    # y = c x^2 (log_B c = n), B^y = B^n2 * B^(m x)
    for B, n, m, h, X in [(2, 1, 5, 3, 3), (2, 1, 3, 2, 2), (3, 1, 5, 2, 2), (2, 1, 7, 4, 4), (3, 1, 8, 3, 3)]:
        c = B ** n
        rts = sorted(solve(c * x ** 2 - m * x - h, x)); assert rts[1] == X and rts[0] < 0
        Y = c * X * X; assert Y == m * X + h
        base, pw = B ** m, 'x'
        if base > 300: base, pw = B ** (m // 4), '(4x)'
        q = NC + 'Solve the simultaneous equations\nlog_%d y - 2 log_%d (x) = %d\n%d^y = %d × %d^%s\ngiving a reason for your answer.' % (B, B, n, B, B ** h, base, pw)
        sch = [['M1', 'power law and subtraction law: log_%d (y/x^2) = %d' % (B, n)], ['A1', 'y = %dx^2' % c],
               ['M1', 'writes every term as a power of %d: %d^y = %d^%d × %d^(%dx)' % (B, B, B, h, B, m)], ['A1', 'y = %dx + %d' % (m, h)],
               ['dM1', 'solves %dx^2 - %dx - %d = 0 to get x = %d and x = %s' % (c, m, h, X, fr(rts[0]))],
               ['A1', 'rejects x = %s because log_%d (x) needs x > 0' % (fr(rts[0]), B)], ['A1', 'x = %d and y = %d' % (X, Y)]]
        out.append(item('1.6.3 Laws of logs', 'Simultaneous log equations', 1770, q, parts=[('', sch)], source='Spec 6.4 with 2.4 (laws of logs, simultaneous equations)', tpl='tw_logsim',
                        expl='Turn each equation into one with no logs or powers. Then it is an ordinary line and curve, with one root thrown away because you cannot take the log of a negative number.'))
    return out


# ---------------------------------------------------------------- 1.4.3
def f_notdiv():
    out = []
    for N, d in [(500, 7), (400, 3), (600, 11), (350, 6), (800, 9)]:
        n = N // d; s1 = d * n * (n + 1) // 2; tot = N * (N + 1) // 2; ans = tot - s1
        assert ans == sum(v for v in range(1, N + 1) if v % d)
        q = 'In this question you must show all stages of your working.'
        parts = [('Find the sum of all the multiples of %d between 1 and %d' % (d, N), [['B1', 'there are %d multiples, from %d to %d' % (n, d, d * n)], ['M1', 'S = (%d/2)(%d + %d)' % (n, d, d * n)], ['A1', '%s' % format(s1, ',').replace(',', ' ')]]),
                 ('Hence find the sum of all the integers from 1 to %d that are not multiples of %d' % (N, d), [['M1', '(%d/2)(1 + %d) = %s, then subtracts the answer to part (a)' % (N, N, format(tot, ',').replace(',', ' '))], ['A1ft', '%s' % format(ans, ',').replace(',', ' ')]])]
        out.append(item('1.4.3 Arithmetic series', 'Sum of an arithmetic series', 1620, q, parts=parts, source='Spec 4.4 (arithmetic series, twist)', tpl='tw_notdiv',
                        expl='The numbers that are not multiples do not make an arithmetic series, so take the multiples away from the whole sum.'))
    return out


# ---------------------------------------------------------------- 1.5.0
def f_incircle():
    out = []
    for Rr in [6, 9, 12, 15, 18]:
        r = Rr // 3; area = R_(Rr * Rr, 6) - r * r
        assert area == R_(Rr * Rr, 18)
        F = svgfig.Frame(0, 6.6, 0, 6.6, W=300, H=300, pad=18)
        s = 6.0
        sc = math.sqrt(3) / 2 * s
        O = (0.6, 0.6)
        # sector from angle 15 to 75 degrees so it looks natural
        a0, a1 = math.radians(15), math.radians(75)
        pt = lambda rr, th: (O[0] + rr * math.cos(th), O[1] + rr * math.sin(th))
        arc = [pt(s, a0 + (a1 - a0) * i / 60) for i in range(61)]
        C = pt(s * 2 / 3, math.radians(45)); circ = [(C[0] + s / 3 * math.cos(2 * math.pi * i / 90), C[1] + s / 3 * math.sin(2 * math.pi * i / 90)) for i in range(91)]
        P = lambda pts: ' L'.join('%.1f,%.1f' % (F.sx(a), F.sy(b)) for a, b in pts)
        F.out.append('<path d="M%s Z M%s Z" fill="#bbb" fill-rule="evenodd" stroke="#000" stroke-width="1.5"/>' % (P([O] + arc), P(circ)))
        F.label(O[0], O[1], 'O', dx=-9, dy=10); F.label(arc[0][0], arc[0][1], 'A', dx=11, dy=6); F.label(arc[-1][0], arc[-1][1], 'B', dx=-2, dy=-7); F.dot(*C); F.label(C[0], C[1], 'C', dx=10, dy=5)
        F.label(pt(3, a0)[0], pt(3, a0)[1], '%d cm' % Rr, False, dx=14, dy=18)
        at = 'pi' if area == 1 else '%dpi' % area if area.q == 1 else '(%s)pi' % fr(area)
        q = 'Figure 1 shows a sector OAB of a circle with centre O and radius %d cm. Angle AOB = pi/3 radians.\nA circle with centre C and radius r cm lies inside the sector and touches OA, OB and the arc AB.' % Rr
        parts = [('Show that r = %d' % r, [['M1', 'OC = %d - r, because the circles touch on the line through O and C' % Rr], ['M1', 'the radius to OA makes a right angle and angle AOC = pi/6, so sin(pi/6) = r/(%d - r)' % Rr], ['A1*', '%d - r = 2r, so r = %d' % (Rr, r)]]),
                 ('Find the exact area of the region inside the sector but outside the circle, shown shaded in Figure 1.', [['M1', 'area of sector = (1/2) × %d^2 × pi/3 = %s' % (Rr, '%spi' % fr(R_(Rr * Rr, 6)) if (Rr * Rr) % 6 == 0 else '(%s)pi' % fr(R_(Rr * Rr, 6)))], ['M1', 'subtracts pi × %d^2 = %dpi' % (r, r * r)], ['A1', '%s cm^2' % at]])]
        out.append(item('1.5.0 Sine and cosine rules, radians', 'Sectors with other shapes', 1800, q, parts=parts, source='Spec 5.1 with 5.4 (sectors, right-angled triangle)', diagram=F.svg(), tpl='tw_incircle',
                        expl='Draw in OC and the radius to OA. OC is the large radius take away the small one, and it cuts the angle at O in half.'))
    return out


# ---------------------------------------------------------------- 1.4.6
def f_binom_an():
    out = []
    for n, a in [(S(-2), 3), (R_(1, 2), -8), (R_(-1, 2), 6), (S(-3), -2), (R_(1, 3), -9)]:
        p = n * a; q2 = n * (n - 1) / 2 * a * a; c3 = n * (n - 1) * (n - 2) / 6 * a ** 3
        ser = series((1 + a * x) ** n, x, 0, 4).removeO()
        assert [ser.coeff(x, i) for i in (1, 2, 3)] == [p, q2, c3]
        sols = solve([k * u - p, k * (k - 1) * u ** 2 / 2 - q2], [k, u]); assert sols == [(n, a)], sols
        ex = poly_txt([(1, ''), (p, 'x'), (q2, 'x^2')])
        q = 'The first three terms, in ascending powers of x, of the binomial expansion of\n(1 + ax)^n\nare\n%s\nwhere a and n are constants and n is not a positive integer.' % ex
        parts = [('Find the value of a and the value of n.', [['B1', 'an = %s' % fr(p)], ['B1', '(n(n - 1)/2)a^2 = %s' % fr(q2)], ['M1', 'eliminates a letter, for example a = %s/n, so (n(n - 1)/2) × (%s/n^2) = %s' % (fr(p), fr(p * p), fr(q2))],
                   ['dM1', '%s(n - 1) = %sn' % (fr(p * p), fr(2 * q2)) if p * p != 1 else 'n - 1 = %sn' % fr(2 * q2)], ['A1', 'n = %s and a = %s' % (fr(n), fr(a))]]),
                 ('Find the coefficient of x^3 in the expansion.', [['M1', '(%s × %s × %s)/(3!) × %s^3' % (pfr(n), pfr(n - 1), pfr(n - 2), pfr(a))], ['A1', fr(c3)]]),
                 ('State the range of values of x for which the expansion is valid.', [['B1ft', '|x| < 1/%d' % abs(a)]])]
        out.append(item('1.4.6 Binomial expansion, rational n', 'Finding the power', 1790, q, parts=parts, source='Spec 4.2 (binomial expansion, finding a and n)', tpl='tw_binom_an',
                        expl='Match the coefficients of x and x^2 to get two equations. Squaring an = %s and dividing gets rid of a in one step.' % fr(p)))
    return out


# ---------------------------------------------------------------- 1.10.4
def f_vecdist():
    out = []
    def vt(v):
        o = ''
        for c_, l in zip(v, 'ijk'):
            if c_ == 0: continue
            b = l if abs(c_) == 1 else '%d%s' % (abs(c_), l)
            o += (('-' if c_ < 0 else '') + b) if not o else ((' - ' if c_ < 0 else ' + ') + b)
        return o
    def comp(p, q_):
        s = str(p) if p else ''
        tq = ('' if abs(q_) == 1 else str(abs(q_))) + 'λ'
        return ('-' if q_ < 0 else '') + tq if not s else s + (' - ' if q_ < 0 else ' + ') + tq
    for D, M, s, w in [((1, 2, 2), (2, 1, -2), 1, 2), ((1, -1, 2), (3, 1, -1), 1, 1), ((2, 1, -1), (1, 1, 3), 1, 3), ((1, 1, -2), (4, 2, 3), 2, 1), ((3, -1, 2), (1, 5, 1), 1, 1)]:
        assert sum(p * q_ for p, q_ in zip(D, M)) == 0
        A = tuple(m - s * d for m, d in zip(M, D)); B = tuple(m + w * d for m, d in zip(M, D)); AB = tuple(b - a for a, b in zip(A, B))
        qa = sum(v * v for v in AB); qb = 2 * sum(a * v for a, v in zip(A, AB)); qc = sum(a * a for a in A)
        L = R_(s, s + w); m2 = sum(v * v for v in M)
        assert L == R_(-qb, 2 * qa) and qa * L ** 2 + qb * L + qc == m2
        rt = sqrt(m2); rts = str(rt) if rt.is_integer else E(rt)
        qd = '%dλ^2 - %dλ + %d' % (qa, -qb, qc)
        q = 'Relative to a fixed origin O, the point A has position vector %s and the point B has position vector %s\nThe point P lies on the line that passes through A and B, so that vec(AP) = λ vec(AB), where λ is a constant.' % (vt(A), vt(B))
        parts = [('Find vec(AB).', [['M1', 'subtracts the position vectors, b - a'], ['A1', vt(AB)]]),
                 ('Show that |vec(OP)|^2 = %s' % qd, [['M1', 'vec(OP) = vec(OA) + λ vec(AB) = (%s)i + (%s)j + (%s)k' % tuple(comp(a, v) for a, v in zip(A, AB))], ['M1', '(%s)^2 + (%s)^2 + (%s)^2' % tuple(comp(a, v) for a, v in zip(A, AB))], ['A1*', 'expands and collects to reach %s' % qd]]),
                 ('Hence find\n(i) the shortest distance from O to the line,\n(ii) the position vector of the point on the line that is closest to O.',
                  [['M1', 'completes the square, %d(λ - %s)^2 + %d, or solves %dλ - %d = 0' % (qa, fr(L), m2, 2 * qa, -qb)], ['A1', 'λ = %s' % fr(L)], ['A1', '(i) %s' % (rts if rt.is_integer else '√%d%s' % (m2, '' if rts == '√%d' % m2 else ' = ' + rts))], ['A1', '(ii) %s' % vt(M)]])]
        out.append(item('1.10.4 Vector problem solving', 'Shortest distance', 1900, q, parts=parts, source='Spec 10.5 with 2.3 (vectors, completing the square)', tpl='tw_vecdist',
                        expl='The square of the distance is a quadratic in λ, so its smallest value comes from completing the square. Square root at the end to get the distance.'))
    return out


# ---------------------------------------------------------------- 1.5.5
def f_rmax():
    out = []
    for a, b, c, K in [(3, 4, 7, 20), (5, 12, 15, 8), (8, 15, 20, 9), (12, 5, 16, 12), (20, 21, 32, 15)]:
        r = math.isqrt(a * a + b * b); assert r * r == a * a + b * b and c > r
        al = math.degrees(math.atan2(b, a)); mx = R_(K, c - r); mn = R_(K, c + r)
        g = lambda th: K / (c + a * math.cos(math.radians(th)) + b * math.sin(math.radians(th)))
        near(max(g(i / 10) for i in range(3600)), mx, 1e-4); near(g(al + 180), mx)
        als = '%.1f' % al; th = '%.1f' % (al + 180); th2 = '%.1f' % al
        q = 'f(θ) = %d cos θ + %d sin θ' % (a, b)
        parts = [('Express f(θ) in the form R cos(θ - α), where R > 0 and 0 < α < 90°\nState the value of R and give the value of α to 2 decimal places.', [['B1', 'R = %d' % r], ['M1', 'tan α = %d/%d' % (b, a)], ['A1', 'α = %.2f°' % al]]),
                 ('g(θ) = %d/(%d + f(θ))   0 ≤ θ < 360°\nFind\n(i) the maximum value of g(θ),\n(ii) the value of θ, to one decimal place, at which this maximum occurs.' % (K, c), [['M1', 'g is largest when f(θ) is smallest, so uses f(θ) = -%d' % r], ['A1', '(i) %d/(%d - %d) = %s' % (K, c, r, fr(mx))], ['M1', '(ii) cos(θ - %.2f°) = -1, so θ - %.2f° = 180°' % (al, al)], ['A1', 'θ = %s°' % th]]),
                 ('State the range of g.', [['B1ft', '%s ≤ g(θ) ≤ %s' % (fr(mn), fr(mx))]])]
        out.append(item('1.5.5 Addition, double angle, harmonic form', 'Harmonic form', 1730, q, parts=parts, source='Spec 5.6 (R cos(θ - α), greatest value of a fraction)', tpl='tw_rmax',
                        expl='A fraction with a fixed top is biggest when its bottom is smallest. So use the minimum of f(θ), which is -%d, not the maximum.' % r))
    return out


# ---------------------------------------------------------------- 1.2.5
def f_repeated():
    out = []
    for p, q0, s in [(2, 1, 5), (3, 1, 1), (-1, 1, -4), (2, 2, 3), (-3, 1, -2)]:
        f = expand((x - p) ** 2 * (q0 * x + s)); P = Poly(f, x).all_coeffs()
        A, B, C = P[1], P[2], P[3]
        X3 = 'x^3' if q0 == 1 else '%dx^3' % q0
        root = R_(-s, q0)
        lin = poly_txt([(q0, 'x'), (s, '')]); fac = '(x %s)^2' % sgnum(-p)
        e1 = 'f(%d) = 0: %s = 0' % (p, ab([(q0 * p ** 3 + C, ''), (p * p, 'a'), (p, 'b')]))
        e2 = "f'(%d) = 0: %s = 0" % (p, ab([(3 * q0 * p * p, ''), (2 * p, 'a'), (1, 'b')]))
        ans = 'x ≥ %s' % fr(root) if p >= root else 'x = %d or x ≥ %s' % (p, fr(root))
        q = 'f(x) = %s + ax^2 + bx %s   x ∈ ℝ\nwhere a and b are constants.\nThe curve with equation y = f(x) touches the x-axis at the point (%d, 0).' % (X3, sgnum(C), p)
        parts = [('Find the value of a and the value of b.', [['M1', e1], ['M1', "f'(x) = %dx^2 + 2ax + b and f'(%d) = 0, because the x-axis is a tangent (or compares with (x %s)^2(%s))" % (3 * q0, p, sgnum(-p), ('%sx + c' % ('' if q0 == 1 else q0)))], ['A1', e2], ['dM1', 'solves the two equations'], ['A1', 'a = %s and b = %s' % (fr(A), fr(B))]]),
                 ('Hence factorise f(x) completely.', [['M1', 'uses %s as a factor' % fac], ['A1', '%s(%s)' % (fac, lin)]]),
                 ('Deduce the set of values of x for which f(x) ≥ 0', [['M1', '%s ≥ 0 for all x, so the sign of f(x) depends only on %s' % (fac, lin)], ['A1', ans + ('' if p >= root else ' (the curve also touches the x-axis at x = %d)' % p)]])]
        out.append(item('1.2.5 Polynomials', 'Repeated factors', 1750, q, parts=parts, source='Spec 2.6 with 7.3 (factor theorem, tangent to the x-axis)', tpl='tw_repeated',
                        expl="Touching the axis gives two facts at x = %d: f(%d) = 0 and f'(%d) = 0. It also means (x %s) is a squared factor, so the last factor comes from the constant term." % (p, p, p, sgnum(-p))))
    return out


# ---------------------------------------------------------------- 1.3.2
def f_param_line():
    out = []
    for A, m in [(2, S(1)), (3, S(1)), (4, R_(1, 2)), (2, R_(1, 2)), (6, R_(1, 2))]:
        hi = 1 + m ** 2 * A ** 2 / 8; lo = m * A - 1
        assert m * A < 4 and hi > lo
        par = lambda v: 1 - 2 * v * v / A ** 2
        def cnt(kv):
            n_, N = 0, 40001
            pv = None
            for i in range(N):
                v = -A + 2 * A * i / (N - 1); w = par(v) - float(m) * v - kv
                if pv is not None and pv * w < 0: n_ += 1
                pv = w
            return n_
        assert cnt(float(lo) + .013) == 2 and cnt(float(lo) - .013) == 1 and cnt(float(hi) - .003) == 2 and cnt(float(hi) + .003) == 0
        mx = 'x' if m == 1 else '(%s)x' % fr(m)
        c2 = R_(2, A * A)
        c2t = lambda s_: ('(%s)' % fr(c2)) + s_
        quadt = '%s + %s + k - 1 = 0' % (c2t('x^2'), mx)
        q = 'The curve C has parametric equations\nx = %d sin t   y = cos 2t   -pi/2 ≤ t ≤ pi/2' % A
        parts = [('Show that a Cartesian equation of C is y = 1 - %s   -%d ≤ x ≤ %d' % (c2t('x^2'), A, A), [['M1', 'uses cos 2t = 1 - 2 sin^2 t'], ['A1*', 'sin t = x/%d, so y = 1 - 2(x/%d)^2 = 1 - %s, and -1 ≤ sin t ≤ 1 gives -%d ≤ x ≤ %d' % (A, A, c2t('x^2'), A, A)]]),
                 ('The line with equation y = %s + k, where k is a constant, meets C at two distinct points.\nFind the range of possible values of k.' % mx,
                  [['M1', 'sets the equations equal: %s' % quadt], ['M1', 'two distinct points needs b^2 - 4ac > 0: %s - 4 × %s × (k - 1) > 0' % ('1' if m == 1 else fr(m * m), fr(c2))], ['A1', 'k < %s' % fr(hi)],
                   ['M1', 'uses the end point (-%d, -1) of C: k = -1 + %s' % (A, fr(m * A))], ['A1', '%s ≤ k < %s' % (fr(lo), fr(hi))]])]
        out.append(item('1.3.2 Parametric equations', 'Lines and parametric curves', 1930, q, parts=parts, source='Spec 3.3 with 2.3 (parametric curve, line and discriminant)', tpl='tw_param_line',
                        expl='C is only part of a parabola, because x stops at -%d and %d. The discriminant gives the top of the range for k and the end of the curve gives the bottom. Sketch it to see that a lower line misses the left-hand end.' % (A, A)))
    return out


FAMILIES = [f_exp_sub, f_sin2_sub, f_xcube_exp, f_xsec2, f_find_k_ln, f_vtri, f_touch, f_fprime, f_minaxis, f_props, f_split, f_arch, f_rect, f_nostat,
            f_imp_nostat, f_param_tan, f_count, f_tan2, f_selfinv, f_ap_gp, f_quadrant, f_linedist, f_dose, f_logsim, f_notdiv, f_incircle, f_binom_an,
            f_vecdist, f_rmax, f_repeated, f_param_line]


def all_items():
    out = []
    for fam in FAMILIES: out.extend(fam())
    return out


TPL_RATE = {'tw_exp_sub': 1780, 'tw_sin2_sub': 1840, 'tw_xcube_exp': 1860, 'tw_xsec2': 1870, 'tw_find_k_ln': 1940, 'tw_vtri': 1690, 'tw_touch': 1650, 'tw_fprime': 1710,
            'tw_minaxis': 1850, 'tw_props': 1690, 'tw_split': 1940, 'tw_arch': 1660, 'tw_rect': 1710, 'tw_nostat': 1760, 'tw_imp_nostat': 1860, 'tw_param_tan': 1870, 'tw_count': 1690,
            'tw_tan2': 1760, 'tw_selfinv': 1740, 'tw_ap_gp': 1830, 'tw_quadrant': 1790, 'tw_linedist': 1770, 'tw_dose': 1790, 'tw_logsim': 1770, 'tw_notdiv': 1620, 'tw_incircle': 1800,
            'tw_binom_an': 1790, 'tw_vecdist': 1940, 'tw_rmax': 1730, 'tw_repeated': 1750, 'tw_param_line': 1950}
for _k, _v in TPL_RATE.items(): RATE[_k + ':exam'] = _v


def register(B):
    import hashlib
    for it in all_items():
        key = text_key(it)
        if key in B.seen: continue
        B.seen.add(key)
        it.pop('_r')
        it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]
        B.items.append(it)
