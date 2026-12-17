"""Maths mock bank, topic 1.7.2 Applications (Dec 2026 rebuild, docs/pure-guide.md v2).
Every question is a twin of a named real Edexcel 9MA0 question (in "source"): same parts, marks, wording and kind of
answer, with different numbers. Every answer is computed and checked here with sympy before it is written. Figures
only where the real question has one.
Already built elsewhere: 2018 P2 Q13 (1.8.4), 2018 P2 Q14, 2019 P1 Q3, Nov 2020 P1 Q9, 2024 P1 Q5 (1.7.3),
2019 P2 Q13 (1.2.10), Nov 2021 P2 Q7, 2024 P1 Q10 (1.8.2), 2025 P2 Q8 (1.2.6)."""
import math
from sympy import Rational as Q_, sqrt, symbols, solve, diff, expand, factor, integrate, simplify, cancel, apart, Poly, together
from core import Q, text_key
from svgfig import HEAD
from t_mock184 import fr, co, poly_txt

T = '1.7.2 Applications'
SP, OPT, INC = 'Stationary points', 'Optimisation', 'Increasing and decreasing functions'
x = symbols('x', real=True)
r = symbols('r', positive=True)
RATE = {}


def item(sub, rate, q, parts=None, expl='', source='', diagram=None, tpl=''):
    def tidy(t_):
        return t_.replace('**', '^').replace('*', ' ')
    parts = [(tidy(a), [[s_[0], tidy(s_[1])] for s_ in b]) for a, b in parts]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def rnd(v, d):
    v = float(v); f = abs(v) * 10 ** d
    assert abs(f - math.floor(f) - 0.5) > 0.02, ('boundary', v, d)
    return '%.*f' % (d, v)


def pt(expr):
    """polynomial in x as text"""
    P = Poly(expand(expr), x)
    terms = []
    for (k,), c in sorted(P.terms(), reverse=True):
        terms.append((c, '' if k == 0 else ('x' if k == 1 else 'x^%d' % k)))
    return poly_txt(terms)


# ---------------------------------------------------------------- 2018 P1 Q2: ax^2 + bx + c sqrt(x), verify and classify a stationary point
def f_2018p1q2():
    out = []
    for a_, c_, s_ in [(1, -36, 3), (-1, 16, 2), (2, -24, 2), (-2, 36, 3), (3, -64, 4), (1, -50, 5)]:
        X = s_ * s_
        b_ = -(2 * a_ * X + Q_(c_, 2 * s_))
        assert b_.q == 1 and b_ != 0
        y = a_ * x ** 2 + b_ * x + c_ * sqrt(x)
        d1 = diff(y, x); d2 = diff(y, x, 2)
        assert simplify(d1.subs(x, X)) == 0
        v2 = simplify(d2.subs(x, X)); assert v2 != 0
        nature = 'minimum' if v2 > 0 else 'maximum'
        ytxt = poly_txt([(a_, 'x^2'), (b_, 'x')]) + (' + ' if c_ > 0 else ' - ') + '%d sqrt(x)' % abs(c_)
        d1txt = poly_txt([(2 * a_, 'x'), (b_, ''), (Q_(c_, 2), 'x^(-1/2)')])
        d2txt = poly_txt([(2 * a_, ''), (Q_(-c_, 4), 'x^(-3/2)')])
        q = 'A curve C has equation\ny = %s,   x > 0' % ytxt
        parts = [('Find\n(i) dy/dx\n(ii) d^2y/dx^2',
                  [['M1', 'reduces one power by one, e.g. x^(1/2) -> x^(-1/2)'],
                   ['A1', 'dy/dx = %s' % d1txt],
                   ['A1ft', 'd^2y/dx^2 = %s' % d2txt]]),
                 ('Verify that C has a stationary point when x = %d' % X,
                  [['M1', 'substitutes x = %d into their dy/dx' % X],
                   ['A1*', 'dy/dx = %s = 0, so C has a stationary point when x = %d' % (' '.join(['%s' % fr(2 * a_ * X), ('+ ' if b_ > 0 else '- ') + str(abs(b_)), ('+ ' if c_ > 0 else '- ') + fr(abs(Q_(c_, 2 * s_)))]), X)]]),
                 ('Determine the nature of this stationary point, giving a reason for your answer.',
                  [['M1', 'substitutes x = %d into their d^2y/dx^2' % X],
                   ['A1ft', 'd^2y/dx^2 = %s %s 0 so it is a %s' % (fr(v2), '>' if v2 > 0 else '<', nature)]])]
        out.append(item(SP, 1600, q, parts=parts, source='2018 P1 Q2', tpl='mk172_root_sp',
                        expl='Write %d sqrt(x) as %dx^(1/2). At x = %d the root term gives %s, so dy/dx = 0. d^2y/dx^2 = %s there, so a %s. Codes follow the real 2018 P1 scheme (M1 A1 A1ft 1.1b; M1 1.1b, A1* 2.1; M1 1.1b, A1ft 2.4).' % (
                            c_, c_, X, fr(Q_(c_, 2 * s_)), fr(v2), nature)))
    return out


# ---------------------------------------------------------------- 2018 P2 Q11: improper partial fractions, then prove decreasing
def f_2018p2q11():
    out = []
    for A_, B_, C_, p_, q_ in [(2, 3, -1, 2, 3), (4, 5, -3, 1, 2), (3, 7, -2, 5, 1), (5, 2, -6, 4, 3), (1, 6, -5, 3, 4), (2, 1, -3, 2, 1)]:
        den = (x - p_) * (1 - q_ * x)
        num = expand(A_ * den + B_ * (1 - q_ * x) + C_ * (x - p_))
        f = num / den
        assert simplify(f - (A_ + B_ / (x - p_) + C_ / (1 - q_ * x))) == 0
        fd = diff(A_ + B_ / (x - p_) + C_ / (1 - q_ * x), x)
        t1 = -B_; t2 = C_ * q_
        assert t1 < 0 and t2 < 0 and simplify(fd - (t1 / (x - p_) ** 2 + t2 / (1 - q_ * x) ** 2)) == 0
        for xv in [p_ + 0.1, p_ + 1, p_ + 7]: assert float(fd.subs(x, xv)) < 0
        lin2 = '(1 - %sx)' % ('' if q_ == 1 else q_)
        P_ = Poly(num, x).all_coeffs()[::-1]
        numtxt = poly_txt([(P_[0], ''), (P_[1], 'x'), (P_[2], 'x^2')])
        q = '(%s)/((x - %d)%s) ≡ A + B/(x - %d) + C/%s' % (numtxt, p_, lin2, p_, lin2)
        parts = [('Find the values of the constants A, B and C.',
                  [['B1', 'A = %d' % A_],
                   ['M1', 'uses %s ≡ A(x - %d)%s + B%s + C(x - %d) and substitutes or compares coefficients' % (numtxt, p_, lin2, lin2, p_)],
                   ['A1', 'one of B = %d or C = %d' % (B_, C_)],
                   ['A1', 'both B = %d and C = %d' % (B_, C_)]]),
                 ('f(x) = (%s)/((x - %d)%s)   x > %d\nProve that f(x) is a decreasing function.' % (numtxt, p_, lin2, p_),
                  [['M1', 'differentiates their A + B/(x - %d) + C/%s to the form ±P/(x - %d)^2 ± R/%s^2' % (p_, lin2, p_, lin2)],
                   ['A1', "f'(x) = -%d/(x - %d)^2 - %d/%s^2" % (-t1, p_, -t2, lin2)],
                   ['A1*', "both squares are positive for x > %d, so f'(x) < 0 and f(x) is decreasing" % p_]])]
        out.append(item(INC, 1760, q, parts=parts, source='2018 P2 Q11', tpl='mk172_pf_decreasing',
                        expl="The numerator and denominator are both quadratics, so there is a constant A = %d. d/dx of C/%s is +%dC/%s^2, and with C = %d both terms of f'(x) are negative. Scheme modelled on the real 2018 P2 one. Also uses 1.2.9." % (
                            A_, lin2, q_, lin2, C_)))
    return out


# ---------------------------------------------------------------- Nov 2021 P2 Q5: quartic, stationary point of inflection
def f_2021p2q5():
    out = []
    for p_, m_, c_, k_ in [(1, -2, 5, 4), (1, 4, 3, 4), (1, -5, -2, 4), (2, -1, 7, 4), (2, 5, 1, 4), (-1, 5, 6, 4)]:
        assert (2 * p_ + m_) % 3 == 0
        dy = k_ * (x - p_) ** 2 * (x - m_)
        y = integrate(expand(dy), x) + c_
        assert all(cf.q == 1 for cf in Poly(y, x).all_coeffs())
        d2 = diff(y, x, 2)
        lo, hi = p_ - Q_(1, 5), p_ + Q_(1, 5)
        vlo, vhi = d2.subs(x, lo), d2.subs(x, hi)
        assert vlo * vhi < 0 and d2.subs(x, p_) == 0 and diff(y, x).subs(x, p_) == 0
        q = 'A curve has equation\ny = %s' % pt(y)
        parts = [('Find\n(i) dy/dx\n(ii) d^2y/dx^2',
                  [['M1', 'reduces a power by one'],
                   ['A1', 'dy/dx = %s' % pt(diff(y, x))],
                   ['A1ft', 'd^2y/dx^2 = %s' % pt(d2)]]),
                 ('(i) Show that the curve has a stationary point at x = %d\n(ii) Show that this stationary point is a point of inflection, giving reasons for your answer.' % p_,
                  [['M1', '(i) substitutes x = %d into dy/dx' % p_],
                   ['A1', 'dy/dx = 0 so there is a stationary point'],
                   ['M1', '(ii) finds d^2y/dx^2 either side, e.g. at x = %s and x = %s' % (str(float(lo)), str(float(hi)))],
                   ['A1', 'd^2y/dx^2 = %s and %s: it changes sign, so a point of inflection' % (str(float(vlo)), str(float(vhi)))]])]
        out.append(item(SP, 1700, q, parts=parts, source='2021 Nov P2 Q5', tpl='mk172_inflection',
                        expl=('dy/dx = %d(x - %d)^2(x - %d), so x = %d is a repeated root. d^2y/dx^2 = 0 there is not enough: show it changes sign. Codes follow the real Nov 2021 P2 scheme (M1 A1 A1ft; M1 A1 2.1; M1 2.1 A1 2.2a).' % (
                            k_, p_, m_, p_)).replace('(x - -', '(x + ')))
    return out


# ---------------------------------------------------------------- 2023 P2 Q1: f''(x), solve f'' = 0, concave or convex range
def f_2023p2q1():
    out = []
    for a_, b_, c_, d_, ask in [(1, 5, -3, 2, 'concave'), (2, -3, 4, -1, 'concave'), (-1, 4, 2, 7, 'convex'),
                                (1, -7, 2, 9, 'convex'), (3, 2, -5, 4, 'concave'), (-2, 9, 1, -3, 'concave')]:
        f = a_ * x ** 3 + b_ * x ** 2 + c_ * x + d_
        f2 = diff(f, x, 2); x0 = solve(f2, x)[0]
        assert x0.q != 1
        # concave: f'' <= 0
        neg_left = f2.subs(x, x0 - 1) < 0
        if ask == 'concave': rng = ('x <= %s' if neg_left else 'x >= %s') % fr(x0)
        else: rng = ('x >= %s' if neg_left else 'x <= %s') % fr(x0)
        q = 'f(x) = %s' % pt(f)
        parts = [("Find f''(x)",
                  [['M1', "differentiates twice, reducing powers"],
                   ['A1cso', "f''(x) = %s" % pt(f2)]]),
                 ("(i) Solve f''(x) = 0\n(ii) Hence find the range of values of x for which f(x) is %s." % ask,
                  [['B1ft', 'x = %s' % fr(x0)],
                   ['B1ft', rng]])]
        out.append(item(SP, 1600, q, parts=parts, source='2023 P2 Q1', tpl='mk172_concave',
                        expl="f is concave where f''(x) <= 0 and convex where f''(x) >= 0. Here f''(x) = %s, which is zero at x = %s, so %s. Codes follow the real 2023 P2 scheme (M1 1.1b, A1cso 1.1b; B1ft 1.1b, B1ft 2.2a)." % (pt(f2), fr(x0), rng)))
    return out


# ---------------------------------------------------------------- 2023 P2 Q5: turning point P gives k, integrate, y-intercept
def f_2023p2q5():
    out = []
    for a_, b_, c_, p_, yq in [(2, -6, 4, 3, -7), (4, -3, -2, 1, 5), (2, -9, 8, 3, -4), (4, 3, -6, -1, 2), (2, 3, -10, 2, -12), (4, -9, 4, 2, 3)]:
        g = a_ * x ** 3 + b_ * x ** 2 + c_ * x
        k_ = -g.subs(x, p_)
        dy = g + k_
        y0 = integrate(dy, x)
        cst = yq - y0.subs(x, p_)
        y = y0 + cst
        assert y.subs(x, p_) == yq and dy.subs(x, p_) == 0 and k_ != 0
        q = ('The curve C has equation y = f(x)\nThe curve\n• passes through the point P(%d, %d)\n• has a turning point at P\nGiven that\ndy/dx = %s + k\nwhere k is a constant,') % (
            p_, yq, pt(g))
        parts = [('show that k = %d' % k_,
                  [['M1', 'sets dy/dx = 0 at x = %d: %s + k = 0' % (p_, fr(g.subs(x, p_)))],
                   ['A1*', 'k = %d' % k_]]),
                 ('Hence find the coordinates of the point where C crosses the y-axis.',
                  [['M1', 'integrates: y = %s + c' % pt(y0).replace('(', '(').strip()],
                   ['dM1', 'uses (%d, %d) to find c' % (p_, yq)],
                   ['A1', '(0, %s)' % fr(cst)]])]
        out.append(item(SP, 1620, q, parts=parts, source='2023 P2 Q5', tpl='mk172_turning_k',
                        expl='A turning point means dy/dx = 0 at P, which gives k. Integrate dy/dx (remember + c), use P to find c, and the y-intercept is (0, c). Codes follow the real 2023 P2 scheme (M1 1.1b, A1* 1.1b; M1 3.1a, dM1 1.1b, A1 2.2a). Also uses 1.8.1.'))
    return out


# ---------------------------------------------------------------- 2024 P2 Q1: cubic, dy/dx and d2y/dx2, exact x where d2y/dx2 = 0
def f_2024p2q1():
    out = []
    for a_, b_, c_, d_ in [(2, -5, 3, -8), (5, 4, -6, 3), (3, -8, 7, 12), (-4, 3, 9, -2), (6, 5, -1, 4), (2, 9, -4, -7)]:
        y = a_ * x ** 3 + b_ * x ** 2 + c_ * x + d_
        d2 = diff(y, x, 2); x0 = solve(d2, x)[0]
        assert x0.q != 1
        q = 'y = %s' % pt(y)
        parts = [('Find in simplest form\n(i) dy/dx\n(ii) d^2y/dx^2',
                  [['M1', 'reduces a power by one'],
                   ['A1', 'dy/dx = %s' % pt(diff(y, x))],
                   ['A1ft', 'd^2y/dx^2 = %s' % pt(d2)]]),
                 ('Hence find the exact value of x when d^2y/dx^2 = 0',
                  [['M1', 'sets their d^2y/dx^2 = 0 and solves'],
                   ['A1', 'x = %s' % fr(x0)]])]
        out.append(item(SP, 1600, q, parts=parts, source='2024 P2 Q1', tpl='mk172_second_deriv',
                        expl='Differentiate twice; d^2y/dx^2 = %s = 0 gives x = %s (exact, so leave it as a fraction). Codes follow the real 2024 P2 scheme (M1 A1 A1ft 1.1b; M1 A1 1.1b).' % (pt(d2), fr(x0))))
    return out


# ---------------------------------------------------------------- 2022 P1 Q15: sector prism of fixed volume, minimise S
def prism_svg(theta):
    W, H = 340, 300
    o = [HEAD.format(W=W, H=H, w=int(W * 1.3))]
    ax_, ay = 50, 40; R = 190; dh = 60
    a1 = 0.05; a2 = a1 + min(float(theta), 1.0) * 0.9
    Bx, By = ax_ + R * math.cos(a1), ay + R * math.sin(a1)
    Cx, Cy = ax_ + R * math.cos(a2), ay + R * math.sin(a2)
    path = lambda X0, Y0, X1, Y1: '<path d="M%.1f,%.1f A%d,%d 0 0 1 %.1f,%.1f" fill="none" stroke="#000" stroke-width="1.5"/>' % (X0, Y0, R, R, X1, Y1)
    line = lambda a, b, c, d, dash=False: '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#000" stroke-width="1.5"%s/>' % (a, b, c, d, ' stroke-dasharray="4,3"' if dash else '')
    o += [line(ax_, ay, Bx, By), line(ax_, ay, Cx, Cy), path(Bx, By, Cx, Cy)]
    o += [line(ax_, ay, ax_, ay + dh), line(Cx, Cy, Cx, Cy + dh), line(Bx, By, Bx, By + dh)]
    o += [line(ax_, ay + dh, Cx, Cy + dh), path(Bx, By + dh, Cx, Cy + dh), line(ax_, ay + dh, Bx, By + dh, True)]
    t = lambda X, Y, s, it=True: '<text x="%.1f" y="%.1f" text-anchor="middle"%s>%s</text>' % (X, Y, ' font-style="italic"' if it else '', s)
    o += [t(ax_ - 10, ay - 6, 'A', False), t(Bx + 12, By, 'B', False), t(Cx - 14, Cy + 2, 'C', False), t(ax_ - 12, ay + dh + 4, 'D', False),
          t(Bx + 12, By + dh + 4, 'E', False), t(Cx - 2, Cy + dh + 16, 'F', False), t((ax_ + Bx) / 2, (ay + By) / 2 - 6, 'r'),
          t(ax_ - 12, ay + dh / 2 + 5, 'h'), t(ax_ + 52, ay + 30, '%s rad' % theta, False), t(W / 2, H - 6, 'Figure 1', False)]
    return '\n'.join(o + ['</svg>'])


def f_2022p1q15():
    out = []
    V = [('0.5', 150, 'a piece of cake'), ('1.2', 360, 'a slice of pie'), ('0.6', 180, 'a piece of cheese'),
         ('1', 200, 'a wedge of cheese'), ('0.4', 120, 'a slice of cake'), ('1.5', 300, 'a slice of pizza')]
    for th_s, Vol, look in V:
        th = Q_(th_s)
        h = 2 * Vol / (th * r ** 2)
        S = expand(th * r ** 2 + (2 + th) * r * h)
        K = S - th * r ** 2
        Kc = simplify(K * r); assert Kc.q == 1
        dS = diff(S, r); r3 = solve(dS, r)[0]
        rv = float(r3)
        assert abs(rv ** 3 - float(Kc / (2 * th))) < 1e-6
        d2 = diff(S, r, 2); assert float(d2.subs(r, rv)) > 0
        th_t = th_s
        q = ('A company makes toys for children.\nFigure 1 shows the design for a solid toy that looks like %s.\nThe toy is modelled so that\n'
             '• face ABC is a sector of a circle with radius r cm and centre A\n• angle BAC = %s\n• faces ABC and DEF are congruent\n'
             '• edges AD, CF and BE are perpendicular to faces ABC and DEF\n• edges AD, CF and BE have length h cm\nGiven that the volume of the toy is %d cm^3') % (look, th_t + (' radian' if th == 1 else ' radians'), Vol)
        Stxt = '%sr^2 + %d/r' % ('' if th == 1 else th_t, Kc)
        parts = [('show that the surface area of the toy, S cm^2, is given by\nS = %s\nmaking your method clear.' % Stxt,
                  [['M1', 'volume: (1/2)r^2(%s)h = %d' % (th_t, Vol)],
                   ['M1', 'surface area: S = 2 × (1/2)r^2(%s) + 2rh + %srh' % (th_t, '' if th == 1 else th_t)],
                   ['dM1', 'substitutes h = %s/r^2' % fr(2 * Vol / th)],
                   ['A1*', 'S = %s cso' % Stxt]]),
                 ('Using algebraic differentiation,\nfind the value of r for which S has a stationary point.',
                  [['M1', 'dS/dr = %sr - %d/r^2' % ('' if 2 * th == 1 else fr(2 * th) if (2 * th).q == 1 else str(float(2 * th)), Kc)],
                   ['A1', 'correct derivative'],
                   ['dM1', 'sets dS/dr = 0 and reaches r^3 = %s' % (fr(Kc / (2 * th)))],
                   ['A1', 'r = %s' % rnd(rv, 2)]]),
                 ('Prove, by further differentiation, that this value of r gives the minimum surface area of the toy.',
                  [['M1', 'd^2S/dr^2 = %s + %d/r^3 and substitutes their r' % (fr(2 * th) if (2 * th).q == 1 else str(float(2 * th)), 2 * Kc)],
                   ['A1', 'd^2S/dr^2 = %s > 0 so the surface area is a minimum' % rnd(float(d2.subs(r, rv)), 2)]])]
        out.append(item(OPT, 1800, q, parts=parts, source='2022 P1 Q15', diagram=prism_svg(th_t), tpl='mk172_sector_prism',
                        expl='Volume = sector area × h gives h = %s/r^2. S = two sectors + two rectangles r × h + the curved face (arc %sr) × h. dS/dr = 0 gives r^3 = %s, r = %s. Scheme modelled on the real pattern (no official 2022 P1 scheme held). Also uses 1.5.0.' % (
                            fr(2 * Vol / th), '' if th == 1 else th_t, fr(Kc / (2 * th)), rnd(rv, 2))))
    return out


# ---------------------------------------------------------------- 2025 P1 Q15: sector joined to a rectangle, fixed area, minimise P
def plan_svg(k):
    W, H = 330, 280
    o = [HEAD.format(W=W, H=H, w=int(W * 1.2))]
    ox, oy, R = 150, 140, 115
    th = 2.2; w = R * float(k)
    Ax, Ay = ox + R * math.cos(th), oy - R * math.sin(th)
    o.append('<path d="M%d,%d L%.1f,%.1f A%d,%d 0 0 1 %.1f,%.1f L%d,%.1f L%d,%.1f Z" fill="none" stroke="#000" stroke-width="1.5"/>' % (
        ox, oy, Ax, Ay, R, R, ox + R, oy, ox + R, oy + w, ox, oy + w))
    o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#000" stroke-width="1"/>' % (ox, oy, ox + R, oy))
    t = lambda X, Y, s: '<text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (X, Y, s)
    o += [t(Ax - 8, Ay - 4, 'A'), t(ox - 12, oy + 4, 'O'), t(ox + R + 12, oy + 4, 'B'), t(ox + R + 12, oy + w + 10, 'C'), t(ox - 12, oy + w + 10, 'D'),
          t(W / 2, H - 6, 'Figure 1')]
    return '\n'.join(o + ['</svg>'])


def f_2025p1q15():
    out = []
    V = [(200, Q_(1, 2), 'a stage'), (150, Q_(1, 3), 'a patio'), (320, Q_(3, 4), 'a lawn'),
         (180, Q_(1, 4), 'a stage'), (260, Q_(2, 3), 'a flower bed'), (210, Q_(2, 5), 'a play area')]
    th = symbols('theta', positive=True)
    for Ar, k, what in V:
        area = Q_(1, 2) * r ** 2 * th + r * k * r
        thsol = solve(area - Ar, th)[0]
        P = simplify(r * th + 2 * r + 2 * k * r).subs(th, thsol)
        P = expand(P)
        assert simplify(P - (2 * r + 2 * Ar / r)) == 0
        rv = math.sqrt(Ar)
        assert rv != int(rv) and float(thsol.subs(r, rv)) > 0
        d2 = 4 * Ar / rv ** 3
        name = what.split(' ', 1)[1]
        q = ('Figure 1 shows the plan view for the design of %s.\nThe shape of this design consists of a sector of a circle AOB joined to a rectangle OBCD.\nGiven that\n'
             '• the radius of the sector is r metres and angle AOB is theta radians\n• the length and width of the rectangle are r metres and %s metres respectively\n'
             '• the total area of the %s is %d m^2') % (what, co(k, 'r'), name, Ar)
        parts = [('show that the perimeter of the %s, P metres, is given by\nP = 2r + %d/r\nYou must make your method clear.' % (name, 2 * Ar),
                  [['M1', 'area: (1/2)r^2 theta + %s = %d' % (co(k, 'r^2'), Ar)],
                   ['M1', 'perimeter: P = r theta + 2r + %s' % co(2 * k, 'r')],
                   ['dM1', 'eliminates theta, e.g. r theta = %d/r - %s' % (2 * Ar, co(2 * k, 'r'))],
                   ['A1*', 'P = 2r + %d/r cso' % (2 * Ar)]]),
                 ('Using algebraic differentiation,\nfind the value of r for which P has a stationary value.',
                  [['M1', 'dP/dr = 2 - %d/r^2' % (2 * Ar)],
                   ['dM1', 'sets dP/dr = 0 and solves, r^2 = %d' % Ar],
                   ['A1', 'r = %s (awrt %s)' % ('sqrt(%d)' % Ar, rnd(rv, 1))]]),
                 ('Prove, by further differentiation, that this value of r gives the minimum perimeter of the %s.' % name,
                  [['M1', 'd^2P/dr^2 = %d/r^3 and substitutes their r' % (4 * Ar)],
                   ['A1', 'd^2P/dr^2 = %s > 0 so P is a minimum' % rnd(d2, 3)]])]
        out.append(item(OPT, 1780, q, parts=parts, source='2025 P1 Q15', diagram=plan_svg(k), tpl='mk172_sector_rect',
                        expl='The perimeter is arc + three rectangle sides + radius OA. The %s terms cancel when theta is eliminated, leaving P = 2r + %d/r. r = sqrt(%d) = %s. Scheme modelled on the real pattern (no official 2025 P1 scheme held): M1 3.1a, M1, dM1, A1*; M1, dM1, A1; M1, A1 2.4. Also uses 1.5.0.' % (
                            co(2 * k, 'r'), 2 * Ar, Ar, rnd(rv, 2))))
    return out


FAMILIES = [f_2018p1q2, f_2018p2q11, f_2021p2q5, f_2022p1q15, f_2023p2q1, f_2023p2q5, f_2024p2q1, f_2025p1q15]
TPL_RATE = {'mk172_root_sp': 1600, 'mk172_pf_decreasing': 1760, 'mk172_inflection': 1700, 'mk172_sector_prism': 1800,
            'mk172_concave': 1600, 'mk172_turning_k': 1620, 'mk172_second_deriv': 1600, 'mk172_sector_rect': 1780}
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
