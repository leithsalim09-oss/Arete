"""Maths mock bank, topic 1.2.6 Graphs of functions (Dec 2026 rebuild, docs/pure-guide.md v2).
Every question is a twin of a named real Edexcel 9MA0 question (in "source"): same parts, marks, wording and kind of
answer, with different numbers. Every answer is computed and checked here with sympy before it is written. Figures
only where the real question has one. Scheme rows follow the real Pearson scheme of the source where it is held
(2018 P2, 2019 P1, Nov 2021 P2, 2023 P2, 2025 P2); the rest are modelled on them and say so in the explanation."""
import math
import re
from sympy import (Rational as Q_, sqrt, exp, sin, cos, atan, asin, pi, symbols, diff, solve, simplify, nsimplify,
                   expand, factor, Abs, N, Integer, S, degree, Poly)
from core import Q, text_key
import svgfig
from t_mock184 import fr, pfr, co, poly_txt, signed

T = '1.2.6 Graphs of functions'
MOD, SKETCH, CONTEXT = 'Modulus', 'Curve sketching', 'Graphs in context'
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n'
x, t, k = symbols('x t k', real=True)
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    def tidy(t_):
        if not isinstance(t_, str): return t_
        t_ = re.sub(r'(\d) ([kt])\b', r'\1\2', t_)  # 5 k -> 5k, 2 t -> 2t
        return re.sub(r'(\d)\*sqrt', r'\1 sqrt', t_)
    if parts: parts = [(tidy(a), [[r[0], tidy(r[1])] for r in b]) for a, b in parts]
    if scheme: scheme = [[r[0], tidy(r[1])] for r in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def lin(a, b, var='x'):
    """a*var + b as text: lin(3, -2) = '3x - 2'"""
    return poly_txt([(a, var), (b, '')]) or '0'


def setn(var, *conds):
    """set notation: setn('x', 'x < 2', 'x > 5') = '{x : x < 2} ∪ {x : x > 5}'"""
    return ' ∪ '.join('{%s : %s}' % (var, c) for c in conds)


def s3(v):
    """3 significant figures as text"""
    v = float(v)
    s = '%.3g' % v
    if 'e' in s: s = '%.0f' % v
    if '.' in s or len(s.replace('-', '')) >= 3: return s
    # pad 2 -> 2.00, 2.5 -> 2.50
    digits = len(s.replace('-', '').replace('.', '').lstrip('0'))
    return ('%.' + str(max(0, 3 - len(str(int(abs(v)))))) + 'f') % v if digits < 3 else s


# ---------------------------------------------------------------- 2018 P2 Q3: counter example; |x| + c sketch and inequality
def f_2018p2q3():
    stmts = [
        ('“If p and q are irrational numbers, where p ≠ q, then p + q is also irrational.”', 'p = 1 + sqrt(2), q = 1 - sqrt(2)', 'p + q = 2', '2 is rational, so the statement is untrue'),
        ('“If a is an irrational number, then a^2 is also irrational.”', 'a = sqrt(3)', 'a^2 = 3', '3 is not irrational, so the statement is untrue'),
        ('“If m and n are irrational numbers, where m ≠ n, then m/n is also irrational.”', 'm = sqrt(8), n = sqrt(2)', 'm/n = sqrt(4) = 2', '2 is rational, so the statement is untrue'),
        ('“If x and y are irrational numbers, where x ≠ y, then x - y is also irrational.”', 'x = 2 + sqrt(3), y = sqrt(3)', 'x - y = 2', '2 is rational, so the statement is untrue'),
        ('“If n is a prime number, then 2^n - 1 is also a prime number.”', 'n = 11', '2^11 - 1 = 2047 = 23 x 89', '2047 is not prime, so the statement is untrue'),
    ]
    # check each counter example
    assert simplify((1 + sqrt(2)) + (1 - sqrt(2))) == 2 and sqrt(3) ** 2 == 3 and simplify(sqrt(8) / sqrt(2)) == 2
    assert 2 ** 11 - 1 == 2047 == 23 * 89
    out = []
    for (st, ex, calc, concl), c_ in zip(stmts, [2, 4, 5, 1, 6]):
        # |x| + c >= |x + c| for every x: check on a grid, equality exactly when x >= 0
        for xv in [Q_(i, 4) for i in range(-40, 41)]:
            lhs, rhs = abs(xv) + c_, abs(xv + c_)
            assert lhs >= rhs and ((lhs == rhs) == (xv >= 0))
        parts = [('Disprove this statement by means of a counter example.',
                  [['M1', 'chooses a counter example, e.g. %s' % ex],
                   ['A1', '%s, and %s' % (calc, concl)]]),
                 ('(i) Sketch the graph of y = |x| + %d\n(ii) Explain why |x| + %d >= |x + %d| for all real values of x.' % (c_, c_, c_),
                  [['B1', '(i) V shape symmetrical about the y-axis, vertex at (0, %d) on the positive y-axis' % c_],
                   ['M1', '(ii) compares the two: e.g. sketches y = |x + %d| on the same axes, or considers x >= 0 and x < 0' % c_],
                   ['A1', 'for x >= 0 both sides equal x + %d; for x < 0, |x| + %d = %d - x > |x + %d|, so |x| + %d >= |x + %d| for all x' % (c_, c_, c_, c_, c_, c_)]])]
        out.append(item(MOD, 1600, 'Statement: ' + st, parts=parts, source='2018 P2 Q3', tpl='mk126_counter_mod',
                        expl='Part (a) is a counter example (1.1.0); part (b) needs both cases, x >= 0 and x < 0. Codes follow the real 2018 P2 scheme.'))
    return out


# ---------------------------------------------------------------- 2019 P1 Q12: damped oscillation and a bouncing ball
def f_2019p1q12():
    out = []
    for A_, kk in [(25, 2), (10, 3), (8, 5), (6, 6)]:
        f = A_ * exp(-x / kk) * sin(x)
        d = simplify(diff(f, x) / (A_ * exp(-x / kk)))
        assert simplify(d - (cos(x) - sin(x) / kk)) == 0  # f' = 0 <=> tan x = k
        t2 = math.pi + math.atan(kk)
        Hc = A_ * math.exp(-t2 / kk) * abs(math.sin(t2))
        t1 = math.atan(kk); H1 = A_ * math.exp(-t1 / kk) * math.sin(t1)
        ex = 'e^(-0.5x)' if kk == 2 else ('e^(-0.2x)' if kk == 5 else 'e^(-x/%d)' % kk)
        ext = ex.replace('x', 't')
        dcoef = Q_(A_, kk)
        Fg = svgfig.Frame(-0.4, 3.3 * math.pi, -A_ * 0.45, A_ * 0.95)
        Fg.axes(); Fg.curve(lambda xv: A_ * math.exp(-xv / kk) * math.sin(xv), 0, 3.25 * math.pi)
        parts = [('Show that the x coordinates of the turning points of the curve with equation y = f(x) satisfy the equation tan x = %d' % kk,
                  [['M1', 'product rule: f\'(x) = ±P%s sin x ± Q%s cos x' % (ex, ex)],
                   ['A1', 'f\'(x) = -%s sin x + %d%s cos x' % (co(dcoef, ex), A_, ex)],
                   ['M1', 'sets f\'(x) = 0 and cancels %s to an equation in sin x and cos x only' % ex],
                   ['A1*', '%s sin x = %d%s cos x, so sin x/cos x = %d ÷ %s, giving tan x = %d *' % (co(dcoef, ex), A_, ex, A_, pfr(dcoef), kk)]]),
                 ('Sketch the graph of H against t where\nH(t) = |%d%s sin t|, t >= 0\nshowing the long-term behaviour of this curve.' % (A_, ext),
                  [['M1', 'correct shape for 2 loops above the t-axis, the second lower than the first'],
                   ['A1', 'at least 4 loops with decreasing heights, cusps on the t-axis, tending to 0']]),
                 ('The function H(t) is used to model the height, in metres, of a ball above the ground t seconds after it has been kicked.\n'
                  'Using this model, find the maximum height of the ball above the ground between the first and second bounce.',
                  [['M1', 'solves tan t = %d and substitutes a solution into H(t)' % kk],
                   ['M1', 'uses the second solution, t = pi + arctan %d = %.2f: H(%.2f) = |%d%s sin(%.2f)|' % (kk, t2, t2, A_, ext.replace('t', '(%.2f)' % t2), t2)],
                   ['A1', 'awrt %s (metres)' % ('%.2f' % Hc if Hc < 10 else '%.1f' % Hc)]]),
                 ('Explain why this model should not be used to predict the time of each bounce.',
                  [['B1', 'in the model the bounces are always pi seconds apart, but as the heights get smaller the time between bounces should get shorter']])]
        stem = 'f(x) = %d%s sin x, x >= 0\nFigure 1 shows a sketch of part of the curve with equation y = f(x).' % (A_, ex)
        out.append(item(CONTEXT, 1900, stem, parts=parts, source='2019 P1 Q12', diagram=Fg.svg(), tpl='mk126_damped',
                        expl='The first hump (t = arctan %d, height %.2f) is before the first bounce, so (c) needs the second solution, pi + arctan %d. Codes follow the real 2019 P1 scheme. Also uses 1.7.3.' % (kk, H1, kk)))
    return out


# ---------------------------------------------------------------- Nov 2021 P2 Q11: modulus with a parameter k
def kt(v):
    """rational multiple of k as text: 3/2 -> '3k/2', 1 -> 'k', -2 -> '-2k'"""
    v = Q_(v)
    if v == 0: return '0'
    sg = '-' if v < 0 else ''
    a = abs(v)
    num = '' if a.p == 1 else str(a.p)
    return sg + num + 'k' + ('' if a.q == 1 else '/%d' % a.q)


def f_2021p2q11():
    out = []
    #  f(x) = c k - |p x - q k|, line y = x - L k (L k = left x-intercept), transformation y = al + be f(x/ga)
    for (c_, p_, q_), (al, be, ga) in zip([(1, 2, 5), (1, 3, 4), (3, 2, 5), (1, 4, 5), (2, 3, 5)],
                                         [(4, -2, 2), (1, 3, Q_(1, 2)), (-2, 4, 3), (5, -3, Q_(1, 3)), (2, -1, 2)]):
        L = Q_(q_ - c_, p_); Rx = Q_(q_ + c_, p_); V = (Q_(q_, p_), Q_(c_)); Y0 = Q_(c_ - q_)
        kk = symbols('kk', positive=True)
        f = lambda xv: c_ * kk - Abs(p_ * xv - q_ * kk)
        assert simplify(f(L * kk)) == 0 and simplify(f(Rx * kk)) == 0 and simplify(f(0) - Y0 * kk) == 0
        # f(x) > x - L k on (L k, R2 k): right arm (c + q)k - p x = x - L k
        R2 = (Q_(c_ + q_) + L) / (p_ + 1)
        assert L < V[0] < R2 < Rx
        g = lambda xv: c_ - abs(p_ * xv - q_)  # f with k = 1
        for xv in [L - Q_(1, 3), L, (L + R2) / 2, V[0], R2, R2 + Q_(1, 5), Rx + 1]:
            assert (g(xv) > xv - L) == (L < xv < R2)
        TV = (ga * V[0], al + be * V[1])
        fx = '%s - |%s|' % (kt(c_), poly_txt([(p_, 'x'), (-q_, 'k')]))
        line = 'y = x - %s' % kt(L) if L != 0 else 'y = x'
        gtxt = ('x/%d' % ga) if Q_(ga).q == 1 and ga != 1 else ('%dx' % (1 / Q_(ga)))
        tr = 'y = %s%sf(%s)' % (al, (' + ' if be > 0 else ' - ') + ('' if abs(be) == 1 else str(abs(be))), gtxt)
        q = 'f(x) = %s, x ∈ ℝ\nwhere k is a positive constant.' % fx
        parts = [('Sketch the graph with equation y = f(x), showing the coordinates, in terms of k, of each point where the graph meets the coordinate axes and of the vertex.',
                  [['B1', '∧ shape (an inverted V) in any position'],
                   ['B1', 'x-intercepts (%s, 0) and (%s, 0)' % (kt(L), kt(Rx))],
                   ['B1', 'y-intercept (0, %s)' % kt(Y0)],
                   ['B1', 'vertex (%s, %s)' % (kt(V[0]), kt(V[1]))]]),
                 ('Find, in terms of k, the set of values of x for which\nf(x) > x - %s\ngiving your answer in set notation.' % kt(L),
                  [['B1', 'deduces the critical value x = %s (the line meets the graph on the x-axis)' % kt(L)],
                   ['M1', 'solves %s - (%s) = x - %s, x = ...' % (kt(c_), poly_txt([(p_, 'x'), (-q_, 'k')]), kt(L))],
                   ['A1', 'x = %s' % kt(R2)],
                   ['A1', '{x : %s < x < %s} (set notation required)' % (kt(L), kt(R2))]]),
                 ('Find, in terms of k, the coordinates of the vertex of the graph with equation\n%s' % tr,
                  [['B1ft', 'x = %s or y = %s' % (kt(TV[0]), poly_txt([(al, ''), (be * c_, 'k')]))],
                   ['B1ft', 'x = %s and y = %s' % (kt(TV[0]), poly_txt([(al, ''), (be * c_, 'k')]))]])]
        out.append(item(MOD, 1750, q, parts=parts, source='2021 Nov P2 Q11', tpl='mk126_mod_k',
                        expl='The line y = x - %s goes through the left x-intercept, so one critical value is read off; the other comes from the right arm. Codes follow the real Nov 2021 P2 scheme (the question paper is not held, so the stem is rebuilt from the scheme).' % kt(L)))
    return out


# ---------------------------------------------------------------- 2022 P1 Q6: cubic from a sketch, set notation
def f_2022p1q6():
    out = []
    for b_, lam in [(3, 1), (9, Q_(1, 9)), (12, Q_(1, 16)), (6, Q_(1, 2)), (6, Q_(-1, 4))]:
        lam = Q_(lam)
        f = lam * x * (x - b_) ** 2
        a_ = Q_(b_, 3); h = f.subs(x, a_)
        st = sorted(solve(diff(f, x), x))
        assert st == [a_, b_] and h.is_integer and f.subs(x, 0) == 0 and f.subs(x, b_) == 0
        up = lam > 0  # max then min
        Fg = svgfig.Frame(-0.25 * b_, 1.3 * b_, (-0.45 if up else -1.35) * abs(h), (1.35 if up else 0.45) * abs(h))
        Fg.axes(); Fg.curve(lambda xv: float(lam) * xv * (xv - b_) ** 2, -0.18 * b_, 1.22 * b_)
        Fg.dot(float(a_), float(h)); Fg.label(float(a_), float(h), '(%s, %s)' % (fr(a_), fr(h)), it=False, dy=-10 if up else 20)
        Fg.tick(b_, str(b_)) if up else Fg.label(b_, 0, str(b_), it=False, dy=-8)
        Fg.label(1.2 * b_, float(f.subs(x, Q_(6, 5) * b_)) * 0.8, 'C')
        tp1, tp2 = ('maximum', 'minimum') if up else ('minimum', 'maximum')
        q = ('Figure 1 shows a sketch of a curve C with equation y = f(x) where f(x) is a cubic expression in x.\nThe curve\n'
             '- passes through the origin\n- has a %s turning point at (%s, %s)\n- has a %s turning point at (%d, 0)') % (tp1, fr(a_), fr(h), tp2, b_)
        ineq = "f'(x) < 0" if up else "f'(x) > 0"
        kset = setn('k', 'k < 0', 'k > %s' % fr(h)) if up else setn('k', 'k < %s' % fr(h), 'k > 0')
        parts = [('Write down the set of values of x for which\n%s' % ineq,
                  [['B1', '{x : %s < x < %d} or %s < x < %d' % (fr(a_), b_, fr(a_), b_)]]),
                 ('The line with equation y = k, where k is a constant, intersects C at only one point.\nFind the set of values of k, giving your answer in set notation.',
                  [['M1', 'uses the turning points: k < %s or k > %s' % ((0, fr(h)) if up else (fr(h), 0))],
                   ['A1', kset]]),
                 ('Find the equation of C. You may leave your answer in factorised form.',
                  [['M1', 'y = Ax(x - %d)^2' % b_],
                   ['dM1', 'uses (%s, %s) to find A' % (fr(a_), fr(h))],
                   ['A1', 'y = %s' % co(lam, 'x(x - %d)^2' % b_)]])]
        out.append(item(SKETCH, 1600, q, parts=parts, source='2022 P1 Q6', diagram=Fg.svg(), tpl='mk126_cubic_sketch',
                        expl='A turning point on the x-axis gives a repeated root, so y = Ax(x - %d)^2. Scheme modelled on the real pattern (no official 2022 P1 scheme held).' % b_))
    return out


# ---------------------------------------------------------------- 2022 P2 Q1: |a - bx| = c + x
def f_2022p2q1():
    out = []
    for a_, b_, c_ in [(5, 3, 9), (4, 3, 6), (7, 2, 11), (2, 5, 8), (9, 4, 6)]:
        r1 = Q_(a_ - c_, b_ + 1); r2 = Q_(a_ + c_, b_ - 1)
        sols = [s_ for s_ in [r1, r2] if abs(a_ - b_ * s_) == c_ + s_]
        assert len(sols) == 2 and c_ + r1 > 0 and c_ + r2 > 0
        v = a_ / b_
        Fg = svgfig.Frame(-0.6 * v, 2.6 * v, -0.15 * a_, 1.5 * a_)
        Fg.axes(); Fg.curve(lambda xv: abs(a_ - b_ * xv), -0.5 * v, 2.5 * v)
        Fg.label(2.15 * v, abs(a_ - b_ * 2.15 * v), 'y = |%d - %dx|' % (a_, b_), it=False, dx=-8, dy=-6, anchor='end')
        q = NC + 'Figure 1 shows a sketch of the graph with equation y = |%d - %dx|\nSolve\n|%d - %dx| = %d + x' % (a_, b_, a_, b_, c_)
        sch = [['M1', 'solves %d - %dx = %d + x' % (a_, b_, c_)],
               ['A1', 'x = %s' % fr(r1)],
               ['M1', 'solves %dx - %d = %d + x (or -(%d - %dx) = %d + x)' % (b_, a_, c_, a_, b_, c_)],
               ['A1', 'x = %s (both values, and no others)' % fr(r2)]]
        out.append(item(MOD, 1600, q, scheme=sch, source='2022 P2 Q1', diagram=Fg.svg(), tpl='mk126_mod_eq',
                        expl='Both branches give valid roots here (check %d + x > 0 for each). Scheme modelled on the real pattern (no official 2022 P2 scheme held).' % c_))
    return out


def side_by_side(svgs, captions, W=360, H=240):
    """several Frame svgs in one picture, each with its own figure caption under it"""
    n = len(svgs); TW, TH = W * n, H + 26
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" style="width:%dpx;max-width:100%%;height:auto" font-family="Times New Roman,serif" font-size="15"><rect width="100%%" height="100%%" fill="#fff"/>' % (TW, TH, int(TW * 1.2))]
    for i, (s_, cap) in enumerate(zip(svgs, captions)):
        inner = s_.replace('<svg xmlns="http://www.w3.org/2000/svg" ', '<svg x="%d" y="0" width="%d" height="%d" ' % (i * W, W, H), 1)
        inner = inner.replace(' style="width:%dpx;max-width:100%%;height:auto"' % int(W * 1.4), '')
        inner = inner.replace('id="ar"', 'id="ar%d"' % i).replace('url(#ar)', 'url(#ar%d)' % i)
        out.append(inner)
        out.append('<text x="%d" y="%d" text-anchor="middle" font-family="sans-serif" font-size="13">%s</text>' % (i * W + W // 2, H + 18, cap))
    return '\n'.join(out + ['</svg>'])


def wheel_svg(W=360, H=240):
    cx, cy, r = W / 2, 108, 86
    o = [svgfig.HEAD.format(W=W, H=H, w=int(W * 1.4)), '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#000" stroke-width="1.6"/>' % (cx, cy, r)]
    for i in range(12):
        a = i * math.pi / 6
        o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="0.8"/>' % (cx, cy, cx + r * math.cos(a), cy + r * math.sin(a)))
        o.append('<rect x="%.1f" y="%.1f" width="9" height="9" fill="#fff" stroke="#000"/>' % (cx + r * math.cos(a) - 4.5, cy + r * math.sin(a) - 1))
    o.append('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f" fill="none" stroke="#000" stroke-width="1.4"/>' % (cx - 50, cy + r + 14, cx, cy, cx + 50, cy + r + 14))
    o.append('<line x1="20" y1="%.1f" x2="%d" y2="%.1f" stroke="#000" stroke-width="1.4"/>' % (cy + r + 14, W - 20, cy + r + 14))
    return '\n'.join(o + ['</svg>'])


# ---------------------------------------------------------------- 2022 P2 Q9: Ferris wheel, H = |A sin(bt + alpha)°|
def f_2022p2q9():
    out = []
    for M_, H0, Tr in [(40, 2, 600), (60, Q_(3, 2), 900), (32, 1, 480), (45, 2, 1200), (36, 1, 540)]:
        b_ = Q_(180, Tr); al = math.degrees(math.asin(float(Q_(H0) / M_)))
        Hf = lambda tv: abs(M_ * math.sin(math.radians(float(b_) * tv + al)))
        assert abs(Hf(0) - float(H0)) < 1e-9 and abs(max(Hf(Tr * i / 2000) for i in range(2001)) - M_) < 1e-3 and abs(Hf(Tr) - float(H0)) < 1e-6
        G = svgfig.Frame(-0.05 * Tr, 1.12 * Tr, -0.12 * M_, 1.2 * M_)
        G.axes('t', 'H'); G.curve(Hf, 0, Tr)
        fig = side_by_side([wheel_svg(), G.svg()], ['Figure 1', 'Figure 2'])
        h0t = fr(H0) if Q_(H0).q == 1 else str(float(H0))
        q = ('Figure 1 shows a sketch of a Ferris wheel.\n'
             'The height above the ground, H m, of a passenger on the Ferris wheel, t seconds after the wheel starts turning, is modelled by the equation\n'
             'H = |A sin(bt + alpha)°|\nwhere A, b and alpha are constants.\n'
             'Figure 1 shows a sketch of the graph of H against t, for one revolution of the wheel.\nGiven that\n'
             '- the maximum height of the passenger above the ground is %d m\n'
             '- the passenger is %s m above the ground when the wheel starts turning\n'
             '- the wheel takes %d seconds to complete one revolution') % (M_, h0t, Tr)
        parts = [('find a complete equation for the model, giving the exact value of A, the exact value of b and the value of alpha to 3 significant figures.',
                  [['B1', 'A = %d' % M_],
                   ['M1', 'one revolution is one hump of |sin|, so 180/b = %d' % Tr],
                   ['A1', 'b = %s' % fr(b_)],
                   ['B1', '%d sin alpha = %s, so alpha = %s, giving H = |%d sin(%st + %s)°|' % (M_, h0t, s3(al), M_, ('(%s)' % fr(b_)) if b_.q != 1 else fr(b_), s3(al))]]),
                 ('Explain why an equation of the form\nH = |A sin(bt + alpha)°| + d\nwhere d is a positive constant, would be a more appropriate model.',
                  [['B1', 'the model gives H = 0, so the passenger would touch the ground; adding d keeps the passenger above the ground at the lowest point']])]
        out.append(item(CONTEXT, 1750, q, parts=parts, source='2022 P2 Q9', diagram=fig, tpl='mk126_ferris',
                        expl='The trap is b: |sin| repeats every 180°, not 360°, so one revolution is 180/b = %d. Scheme modelled on the real pattern (no official 2022 P2 scheme held). Also uses 1.5.8.' % Tr))
    return out


# ---------------------------------------------------------------- 2023 P2 Q12: two modulus models
def f_2023p2q12():
    out = []
    for p_, q_, r_, Wn in [(2, 3, 7, 4), (4, 5, 10, 7), (3, 2, 7, 5), (2, 5, 8, 4), (5, 3, 12, 9)]:
        NA = lambda tv: abs(tv - p_) + q_
        NB = lambda tv: r_ - abs(2 * tv - 2 * p_)
        t1 = Q_(3 * p_ + q_ - r_, 3); t2 = Q_(3 * p_ + r_ - q_, 3)
        d0 = NA(0) - NB(0)
        assert d0 > 0 and 0 < t1 < p_ < t2 < Wn + 1 and NA(t1) == NB(t1) and NA(t2) == NB(t2)
        for tv in [Q_(i, 7) for i in range(0, 7 * (Wn + 2))]:
            assert (NA(tv) > NB(tv)) == (tv < t1 or tv > t2)
        tneg = Q_(2 * p_ + r_, 2)
        assert NB(tneg) == 0 and tneg > p_
        G = svgfig.Frame(-0.06 * Wn, Wn * 1.12, -0.1 * r_, 1.25 * max(r_, NA(Wn)))
        G.axes('t', 'N'); G.curve(lambda tv: abs(tv - p_) + q_, 0, Wn); G.curve(lambda tv: r_ - abs(2 * tv - 2 * p_), 0, Wn)
        G.tick(Wn, str(Wn))
        sub = 'N<tspan font-size="11" dy="4">%s</tspan>'
        G.label(Wn, float(NA(Wn)), sub % 'A', dx=8, dy=4, anchor='start'); G.label(Wn, float(NB(Wn)), sub % 'B', dx=8, dy=4, anchor='start')
        G.vline(Wn, 0, float(max(NA(Wn), NB(Wn))), dashed=True)
        q = ('The number of subscribers to two different music streaming companies is being monitored.\n'
             'The number of subscribers, N_A, in thousands, to company A is modelled by the equation\nN_A = |t - %d| + %d   t >= 0\n'
             'where t is the time in years since monitoring began.\n'
             'The number of subscribers, N_B, in thousands, to company B is modelled by the equation\nN_B = %d - |2t - %d|   t >= 0\n'
             'where t is the time in years since monitoring began.\n'
             'Figure 1 shows a sketch of the graph of N_A and the graph of N_B over a %d-year period.\n'
             'Use the equations of the models to answer parts (a), (b), (c) and (d).') % (p_, q_, r_, 2 * p_, Wn)
        parts = [('Find the initial difference between the number of subscribers to company A and the number of subscribers to company B.',
                  [['M1', 'uses t = 0 in both models: N_A - N_B = (%d + %d) - (%d - %d) = ...' % (p_, q_, r_, 2 * p_)],
                   ['A1', '%d000 (subscribers)' % d0]]),
                 ('When t = T company A reduced its subscription prices and the number of subscribers increased.\nSuggest a value for T, giving a reason for your answer.',
                  [['B1', 'T = %d' % p_],
                   ['B1', 'this is when company A had its lowest number of subscribers (the vertex of N_A)']]),
                 ('Find the range of values of t for which N_A > N_B giving your answer in set notation.',
                  [['B1', 'forms one valid equation, e.g. %s = %s or %s = %s' % (lin(-1, p_ + q_, 't'), lin(2, r_ - 2 * p_, 't'), lin(1, q_ - p_, 't'), lin(-2, r_ + 2 * p_, 't'))],
                   ['M1', 'solves one valid equation for t'],
                   ['A1', 'one critical value: t = %s or t = %s' % (fr(t1), fr(t2))],
                   ['A1ft', 'chooses the outside region: t < %s, t > %s' % (fr(t1), fr(t2))],
                   ['A1', '%s' % setn('t', 't < %s' % fr(t1), 't > %s' % fr(t2))]]),
                 ('State a limitation of the model used for company B.',
                  [['B1', 'the number of subscribers would become negative (for t > %s)' % fr(tneg)]])]
        out.append(item(CONTEXT, 1800, q, parts=parts, source='2023 P2 Q12', diagram=G.svg(), tpl='mk126_mod_models',
                        expl='Write each modulus as two straight lines either side of t = %d, then solve on each side. Codes follow the real 2023 P2 scheme.' % p_))
    return out


# ---------------------------------------------------------------- 2024 P1 Q6: a|x - b| + c, equation with a rejected root, line meeting twice
def f_2024p1q6():
    out = []
    for a_, b_, c_, d_, e_, m_ in [(2, 3, 1, 13, 3, -2), (4, 1, 3, 20, 5, 1), (2, 4, 3, 17, 3, 1), (5, 2, 4, 30, 6, 2), (3, 3, 2, 20, 4, -1)]:
        g = lambda xv: a_ * abs(xv - b_) + c_
        rR = Q_(d_ + a_ * b_ - c_, a_ + e_)   # right arm: d - e x = a(x - b) + c
        rL = Q_(a_ * b_ + c_ - d_, a_ - e_)   # left arm:  d - e x = -a(x - b) + c
        assert rR > b_ and not rL < b_ and g(rR) == d_ - e_ * rR and g(rL) != d_ - e_ * rL
        k1 = Q_(c_ - m_, b_)
        assert m_ < c_ and 0 < k1 < a_ and m_ < g(0)
        # count meetings of y = kx + m with the graph for sample k
        def meets(kv):
            sols = set()
            if kv != a_:
                xr = Q_(c_ - a_ * b_ - m_, kv - a_)
                if xr >= b_: sols.add(xr)
            if kv != -a_:
                xl = Q_(a_ * b_ + c_ - m_, kv + a_)
                if xl <= b_: sols.add(xl)
            return len(sols)
        for kv in [k1 + Q_(1, 10), (k1 + a_) / 2, a_ - Q_(1, 10)]: assert meets(kv) == 2
        for kv in [k1 - Q_(1, 10), Q_(a_ + 1), -a_ - 1, Q_(0)]: assert meets(kv) != 2
        R = 1.6 * b_ + 2
        Fg = svgfig.Frame(-0.35 * R, R, -0.12 * g(R), 1.1 * g(R) if g(R) > g(-0.35 * R) else 1.1 * g(-0.35 * R))
        Fg.axes(); Fg.curve(lambda xv: a_ * abs(xv - b_) + c_, -0.3 * R, R * 0.97)
        Fg.dot(b_, c_); Fg.label(b_, c_, 'P', dy=18)
        q = 'Figure 1 shows a sketch of the graph with equation\ny = %d|x - %d| + %d\nThe vertex of the graph is at the point P, shown in Figure 1.' % (a_, b_, c_)
        ln_ = 'y = kx %s %d' % ('+' if m_ > 0 else '-', abs(m_))
        parts = [('Find the coordinates of P.', [['B1', 'x = %d' % b_], ['B1', 'P(%d, %d)' % (b_, c_)]]),
                 ('Solve the equation\n%d - %dx = %d|x - %d| + %d' % (d_, e_, a_, b_, c_),
                  [['M1', 'solves %d - %dx = %d(x - %d) + %d (the arm with x > %d)' % (d_, e_, a_, b_, c_, b_)],
                   ['A1', 'x = %s only (the other arm gives x = %s, which is not less than %d, so it is rejected)' % (fr(rR), fr(rL), b_)]]),
                 ('A line l has equation %s, where k is a constant.\nGiven that l intersects y = %d|x - %d| + %d at 2 distinct points,\nfind the range of values of k.' % (ln_, a_, b_, c_),
                  [['M1', 'the line through P has gradient (%d - %s)/%d = %s, and the line must be less steep than the right arm, gradient %d' % (c_, pfr(m_), b_, fr(k1), a_)],
                   ['A1', '%s < k < %d' % (fr(k1), a_)]])]
        out.append(item(MOD, 1650, q, parts=parts, source='2024 P1 Q6', diagram=Fg.svg(), tpl='mk126_mod_vertex',
                        expl='Part (b): a root from the wrong arm must be rejected. Part (c): the line pivots about (0, %d) between the line through P and the gradient of the right arm. Scheme modelled on the real pattern (no official 2024 P1 scheme held). Also uses 1.2.4.' % m_))
    return out


# ---------------------------------------------------------------- 2025 P1 Q7: quartic from a sketch
def f_2025p1q7():
    out = []
    for p_, q_, lam in [(-2, 4, 2), (-1, 3, 4), (-3, 1, 2), (-2, 6, 1), (-1, 7, 1)]:
        f = -lam * (x - p_) ** 2 * (x - q_) ** 2
        m_ = Q_(p_ + q_, 2); Y = f.subs(x, 0); mn = f.subs(x, m_)
        assert sorted(solve(diff(f, x), x)) == [p_, m_, q_] and Y < 0 and mn < 0
        Fg = svgfig.Frame(p_ - 0.45 * (q_ - p_), q_ + 0.45 * (q_ - p_), 1.25 * float(min(Y, mn)), -0.3 * float(min(Y, mn)))
        Fg.axes(); Fg.curve(lambda xv: -lam * (xv - p_) ** 2 * (xv - q_) ** 2, p_ - 0.35 * (q_ - p_), q_ + 0.35 * (q_ - p_))
        for v in (p_, m_, q_): Fg.label(float(v), 0, fr(v), it=False, dy=-8)
        Fg.ytick(float(Y), fr(Y)); Fg.label(q_ + 0.3 * (q_ - p_), float(f.subs(x, q_ + Q_(3, 10) * (q_ - p_))), 'C', dx=10)
        q = ('Figure 1 shows a sketch of a curve C with equation y = f(x), where f(x) is a quartic expression in x.\nThe curve\n'
             '- has maximum turning points at (%d, 0) and (%d, 0)\n- crosses the y-axis at (0, %s)\n- has a minimum turning point at x = %s') % (p_, q_, fr(Y), fr(m_))
        parts = [("Find the set of values of x for which\nf'(x) >= 0\nwriting your answer in set notation.",
                  [['B1', 'one correct interval: x <= %d or %s <= x <= %d' % (p_, fr(m_), q_)],
                   ['B1', setn('x', 'x <= %d' % p_, '%s <= x <= %d' % (fr(m_), q_))]]),
                 ('Find the equation of C. You may leave your answer in factorised form.',
                  [['M1', 'y = A(x %s)^2(x - %d)^2' % (('+ %d' % -p_) if p_ < 0 else ('- %d' % p_), q_)],
                   ['dM1', 'uses (0, %s) to find A' % fr(Y)],
                   ['A1', 'y = %s(x %s)^2(x - %d)^2' % ('-' if lam == 1 else '-%d' % lam, ('+ %d' % -p_) if p_ < 0 else ('- %d' % p_), q_)]]),
                 ('The curve C_1 has equation y = f(x) + k, where k is a constant.\nGiven that the graph of C_1 intersects the x-axis at exactly four places,\nfind the range of possible values for k.',
                  [['M1', 'finds f(%s) = %s, giving the critical values 0 and %s' % (fr(m_), fr(mn), fr(-mn))],
                   ['A1', '0 < k < %s' % fr(-mn)]])]
        out.append(item(SKETCH, 1650, q, parts=parts, source='2025 P1 Q7', diagram=Fg.svg(), tpl='mk126_quartic_sketch',
                        expl='Two maxima on the x-axis are two repeated roots. Moving the curve up by k gives four crossings while the minimum stays below the axis. Scheme modelled on the real pattern (no official 2025 P1 scheme held). Also uses 1.2.8.'))
    return out


# ---------------------------------------------------------------- 2025 P2 Q8: quartic with an unknown a, range of k for 4 solutions
def f_2025p2q8():
    out = []
    for m_, n_, top in [(2, 1, -6), (3, 3, -40), (2, 2, -6), (3, 2, -25), (3, 4, -30)]:
        a_ = Q_(-4 * m_ ** 2, n_)
        base = x ** 4 + Q_(4, 3 * n_) * x ** 3 - 2 * m_ ** 2 * x ** 2 + a_ * x
        c_ = top - base.subs(x, -m_)  # makes f(-m) = top
        f = base + c_
        fd = diff(f, x)
        assert expand(fd - 4 * (x + Q_(1, n_)) * (x ** 2 - m_ ** 2)) == 0
        ymax = f.subs(x, -Q_(1, n_)); lo = f.subs(x, -m_); lo2 = f.subs(x, m_)
        assert lo > lo2 and ymax > lo and diff(f, x, 2).subs(x, -Q_(1, n_)) < 0
        ftxt = 'f(x) = x^4 + %s - %dx^2 + ax %s' % (co(Q_(4, 3 * n_), 'x^3'), 2 * m_ ** 2, ('+ ' + fr(c_)) if c_ > 0 else ('- ' + fr(-c_)))
        X = 1.6 * m_
        Fg = svgfig.Frame(-X * 1.1, X * 1.1, float(lo2) * 1.25, max(float(ymax), 1) * 1.6 + 2)
        ff = lambda xv: xv ** 4 + 4 / (3 * n_) * xv ** 3 - 2 * m_ ** 2 * xv ** 2 + float(a_) * xv + float(c_)
        Fg.axes(); Fg.curve(ff, -X, X); Fg.label(X * 0.97, ff(X * 0.97), 'C', dx=10)
        q = '%s\nwhere a is a constant.\nFigure 1 shows a sketch of the curve C with equation y = f(x)\nGiven that C has a local maximum at x = %s' % (ftxt, fr(-Q_(1, n_)))
        fdt = '4x^3 + %s - %dx %s' % (co(Q_(4, n_), 'x^2'), 4 * m_ ** 2, '+ a')
        fac = '(%s)(x^2 - %d)' % (lin(n_, 1), m_ ** 2) if n_ == 4 else ('4(x + 1)(x^2 - %d)' % m_ ** 2 if n_ == 1 else '4(x + 1/%d)(x^2 - %d)' % (n_, m_ ** 2))
        parts = [('show that a = %s' % fr(a_),
                  [['M1', 'differentiates: reduces a power by one for any term'],
                   ['A1', "f'(x) = %s" % fdt],
                   ['dM1', "substitutes x = %s into f'(x), sets it equal to 0 and solves for a" % fr(-Q_(1, n_))],
                   ['A1*', 'a = %s *' % fr(a_)]]),
                 ('find the exact y coordinate of the local maximum.', [['B1', fr(ymax)]]),
                 ('The equation f(x) = k, where k is a constant, has 4 distinct solutions.\nUsing algebra and showing all stages of your working, find the range of values of k.\nGive the answer using set notation.\n(Solutions relying on calculator technology are not acceptable.)',
                  [['M1', "uses the factor theorem to take out (%s) from f'(x)" % (lin(n_, 1) if n_ > 1 else 'x + 1')],
                   ['A1', "f'(x) = %s, so the other turning points are at x = ±%d" % (fac, m_)],
                   ['M1', 'f(-%d) = %s (the higher minimum, as f(%d) = %s), so %s < k < %s' % (m_, fr(lo), m_, fr(lo2), fr(lo), fr(ymax))],
                   ['A1ft', '{k : %s < k < %s}' % (fr(lo), fr(ymax))]])]
        out.append(item(SKETCH, 1850, q, parts=parts, source='2025 P2 Q8', diagram=Fg.svg(), tpl='mk126_quartic_k',
                        expl='Four solutions need k between the higher of the two minima and the local maximum. The factor for x = %s comes from part (a). Codes follow the real 2025 P2 scheme. Also uses 1.7.2.' % fr(-Q_(1, n_))))
    return out


# ---------------------------------------------------------------- 2025 P2 Q12: A|x - B| - C, gf range, kx with no solutions
def f_2025p2q12():
    out = []
    for A_, B_, C_, gp, gq in [(3, 2, 4, 2, 11), (5, 2, 6, 3, 20), (2, 4, 3, 4, 15), (6, 3, 8, 1, 10), (4, 2, 5, 3, 19)]:
        f = lambda xv: A_ * abs(xv - B_) - C_
        assert A_ * B_ > C_ and f(1) != f(-1)
        gmin = gp * (-C_) + gq
        kv = Q_(-C_, B_)
        assert -A_ < kv
        # no solutions of f(x) = kx exactly for -A <= k < -C/B
        def nsol(kk):
            sols = set()
            if kk != A_:
                xr = Q_(A_ * B_ + C_, A_ - kk)
                if xr >= B_: sols.add(xr)
            if kk != -A_:
                xl = Q_(A_ * B_ - C_, A_ + kk)
                if xl <= B_: sols.add(xl)
            return len(sols)
        for kk in [Q_(-A_), (kv - A_) / 2, kv - Q_(1, 100)]: assert nsol(kk) == 0
        for kk in [kv, Q_(-A_) - Q_(1, 10), Q_(0), Q_(A_)]: assert nsol(kk) > 0
        R = B_ * 2.4
        Fg = svgfig.Frame(-0.5 * B_, R, -1.35 * C_, 1.1 * f(R))
        Fg.axes(); Fg.curve(lambda xv: A_ * abs(xv - B_) - C_, -0.45 * B_, R * 0.97)
        q = 'Figure 1 shows a sketch of the graph with equation y = f(x) where\nf(x) = %d|x - %d| - %d   x ∈ ℝ\nGiven that a is a constant and |a| = 1' % (A_, B_, C_)
        parts = [('find the possible values of f(a)',
                  [['M1', '%d|1 - %d| - %d = ... or %d|-1 - %d| - %d = ...' % (A_, B_, C_, A_, B_, C_)],
                   ['A1', '%d and %d' % tuple(sorted([f(1), f(-1)]))]]),
                 ('The function g is defined by\ng(x) = %s   x ∈ ℝ\nFind the range of gf(x)' % lin(gp, gq),
                  [['M1', 'uses the minimum of f, -%d: %s' % (C_, ('%d(-%d) + %d = ...' % (gp, C_, gq)) if gp != 1 else '-%d + %d = ...' % (C_, gq))],
                   ['A1', 'gf(x) >= %d' % gmin]]),
                 ('The function h is defined by\nh(x) = kx   x ∈ ℝ\nwhere k is a constant.\nGiven that the equation f(x) = h(x) has no solutions,\nfind the range of values of k.',
                  [['B1', 'deduces k >= -%d (the gradient of the left arm)' % A_],
                   ['M1', 'uses the vertex (%d, -%d): the line through O and the vertex has k = %s' % (B_, C_, fr(kv))],
                   ['A1ft', 'k < %s' % fr(kv)],
                   ['A1', '-%d <= k < %s' % (A_, fr(kv))]])]
        out.append(item(MOD, 1850, q, parts=parts, source='2025 P2 Q12', diagram=Fg.svg(), tpl='mk126_mod_fn',
                        expl='|a| = 1 means a = 1 or a = -1. For no solutions, the line y = kx must pass between the vertex and the left arm, so k = -%d is included and k = %s is not. Codes follow the real 2025 P2 scheme. Also uses 1.2.7.' % (A_, fr(kv))))
    return out


# ---------------------------------------------------------------- 2019 P2 Q6: piecewise function
def f_2019p2q6():
    out = []
    for p_, q_, r_, V, w in [(3, 2, 5, 30, Q_(-1, 2)), (1, 3, 2, 15, Q_(-2)), (2, 3, 3, 21, Q_(-1, 2)), (4, 1, 2, 21, Q_(3, 2))]:
        s_ = r_ * p_ - q_
        g = lambda xv: (xv - p_) ** 2 + q_ if xv <= p_ else r_ * xv - s_
        assert (p_ - p_) ** 2 + q_ == r_ * p_ - s_  # continuous
        g0 = g(0); gg0 = g(g0); assert g0 > p_
        xq = p_ - sqrt(V - q_); xl = Q_(V + s_, r_)
        assert xl > p_ and simplify(g(xq) - V) == 0 and N(xq) <= p_ and N(p_ + sqrt(V - q_)) > p_
        hw = g(w); assert w <= p_
        Fg = svgfig.Frame(p_ - 3.2, p_ + 3.5, -0.15 * (q_ + 9), (q_ + 9) * 1.15)
        Fg.axes(); Fg.curve(lambda xv: (xv - p_) ** 2 + q_ if xv <= p_ else r_ * xv - s_, p_ - 3, p_ + min(3.2, (q_ + 9 + s_) / r_ - p_))
        lin2 = lin(r_, -s_)
        q = 'Figure 1 shows a sketch of the graph of y = g(x), where\ng(x) = (x - %d)^2 + %d   for x <= %d\ng(x) = %s   for x > %d' % (p_, q_, p_, lin2, p_)
        sq = sqrt(V - q_); sqt = str(sq).replace('sqrt(', 'sqrt(')
        parts = [('Find the value of gg(0).', [['M1', 'g(0) = %d, then g(%d) = %s' % (g0, g0, lin2.replace('x', '(%d)' % g0))], ['A1', str(gg0)]]),
                 ('Find all values of x for which\ng(x) = %d' % V,
                  [['M1', 'solves (x - %d)^2 + %d = %d' % (p_, q_, V)],
                   ['A1', 'x = %s only (%s is rejected as it is not <= %d)' % (str(xq).replace('sqrt', 'sqrt'), str(p_ + sq), p_)],
                   ['M1', 'solves %s = %d' % (lin2, V)],
                   ['A1', 'x = %s' % fr(xl)]]),
                 ('The function h is defined by\nh(x) = (x - %d)^2 + %d   x <= %d\nExplain why h has an inverse but g does not.' % (p_, q_, p_),
                  [['B1', 'h is one-to-one, g is many-to-one (e.g. g(x) = %d has two solutions)' % V]]),
                 ('Solve the equation\nh^-1(x) = %s' % fr(w),
                  [['M1', 'uses x = h(%s)' % fr(w)],
                   ['dM1', 'x = (%s - %d)^2 + %d' % (fr(w), p_, q_)],
                   ['A1', 'x = %s' % fr(hw)]])]
        out.append(item(SKETCH, 1700, q, parts=parts, source='2019 P2 Q6', diagram=Fg.svg(), tpl='mk126_piecewise',
                        expl='(b) needs a value from each piece, keeping only roots inside that piece\'s domain. (d) is one line: x = h(%s). Scheme modelled on the real pattern (no official 2019 P2 scheme held). Also uses 1.2.7.' % fr(w)))
    return out


FAMILIES = [f_2018p2q3, f_2019p1q12, f_2021p2q11, f_2022p1q6, f_2022p2q1, f_2022p2q9, f_2023p2q12, f_2024p1q6,
            f_2025p1q7, f_2025p2q8, f_2025p2q12, f_2019p2q6]
TPL_RATE = {'mk126_counter_mod': 1600, 'mk126_damped': 1900, 'mk126_mod_k': 1750, 'mk126_cubic_sketch': 1600, 'mk126_mod_eq': 1600,
            'mk126_ferris': 1750, 'mk126_mod_models': 1800, 'mk126_mod_vertex': 1650, 'mk126_quartic_sketch': 1650,
            'mk126_quartic_k': 1850, 'mk126_mod_fn': 1850, 'mk126_piecewise': 1700}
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
