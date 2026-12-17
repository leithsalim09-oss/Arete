"""Maths mock bank: 1.2.7 Composite and inverse functions (18 Dec 2026). Twins of the real 9MA0 questions on this topic
(docs/pure-guide-evidence.md + 2026 P1 Q4). Same part structure, marks and wording as the real question; scheme codes
from the real schemes where held. Every answer is checked with sympy.
Already twinned elsewhere, so not repeated: 2019 P2 Q6 and 2025 P2 Q12 (1.2.6), 2020 Nov P1 Q9 (1.7.3)."""
import math
import re
from sympy import Rational as Q_, symbols, solve, simplify, sqrt, together, fraction, expand, Poly, factor, nsimplify, oo, Abs
from core import Q, text_key
from t_mock184 import fr, co, poly_txt

T = '1.2.7 Composite and inverse functions'
x, y, a = symbols('x y a', real=True)
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_):
        s_ = s_.replace('**', '^').replace('*', ' ').replace('  ', ' ')
        return re.sub(r'(?<![\^\d])(\d+) ([xykt])(?![a-z])', r'\1\2', s_)
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def lin(p, q_, v='x'):
    return poly_txt([(p, v), (q_, '')]) if p != 0 else fr(q_)


def rat(p, q_, r, s, v='x'):
    """(px + q)/(rx + s) as text"""
    num = lin(p, q_, v); den = lin(r, s, v)
    if den == v: return '(%s)/%s' % (num, v) if (' ' in num) else '%s/%s' % (num, v)
    return '(%s)/(%s)' % (num, den) if ' ' in num or num.startswith('-') else '%s/(%s)' % (num, den)


def pf(v):
    v = nsimplify(v)
    return fr(v) if v.q == 1 and v >= 0 else '(%s)' % fr(v)


SUBS = {'comp': 'Composite functions', 'inv': 'Inverse functions', 'range': 'Composite and inverse'}


# ---------------------------------------------------------------- 2018 P2 Q1: g = (ax + b)/(x - c), x ≥ d: gg(d), range, inverse with domain
def f_restricted():
    out = []
    for p, q_, c, d in [(3, 4, 2, 4), (2, 7, 1, 3), (4, 3, 3, 5), (3, 2, 1, 2), (5, 6, 4, 6)]:
        g = (p * x + q_) / (x - c)
        assert p * c + q_ > 0 and d > c
        gd = g.subs(x, d); assert gd >= d
        ggd = simplify(g.subs(x, gd))
        inv = solve(simplify((p * y + q_) / (y - c) - x), y)[0]
        assert simplify(inv - (c * x + q_) / (x - p)) == 0
        q = 'g(x) = %s   x ≥ %d' % (rat(p, q_, 1, -c), d)
        parts = [('Find gg(%d).' % d, [['M1', 'g(%d) = %s, then substitutes into g' % (d, fr(gd))], ['A1', 'gg(%d) = %s' % (d, fr(ggd))]]),
                 ('State the range of g.', [['B1', '%d < g(x) ≤ %s' % (p, fr(gd))]]),
                 ('Find g^(-1)(x), stating its domain.',
                  [['M1', 'attempts to make x the subject of y = %s' % rat(p, q_, 1, -c)],
                   ['A1', 'g^(-1)(x) = %s' % rat(c, q_, 1, -p)],
                   ['B1ft', 'domain %d < x ≤ %s' % (p, fr(gd))]])]
        out.append(item(SUBS['comp'], 1640, q, parts=parts, source='2018 P2 Q1', tpl='mk127_restricted',
                        expl='g(%d) = %s, which is in the domain, so gg(%d) = g(%s) = %s. g is decreasing for x > %d, so its largest value is g(%d) = %s and it tends to %d as x grows: %d < g(x) ≤ %s. The inverse is %s, and its domain is the range of g. Twin of 2018 P2 Q1.' % (
                            d, fr(gd), d, fr(gd), fr(ggd), c, d, fr(gd), p, p, fr(gd), rat(c, q_, 1, -p))))
    return out


# ---------------------------------------------------------------- 2019 P1 Q5: completed square, sketch, disguised translation, range of k/f
def f_square_range():
    out = []
    # f = A(x + B)^2 + C; translation (h, v); h(x) = K/f
    for A_, B_, C_, h, v, s_, K in [(3, 2, 5, 3, -2, 2, 15), (2, -1, 3, -2, 4, 3, 12), (2, 3, 1, 1, 3, -1, 7), (3, -1, 4, 2, -3, 2, 20), (4, 1, 2, -1, 5, 1, 18)]:
        f = A_ * (x + B_) ** 2 + C_
        fe = expand(f); cf = Poly(fe, x).all_coeffs()
        g = expand(f.subs(x, x - h) + v)
        # disguise: g = A(x - s)^2 + m x + n
        rest = expand(g - A_ * (x - s_) ** 2); rc = Poly(rest, x).all_coeffs()
        m_, n_ = (rc[-2] if len(rc) > 1 else 0), rc[-1]
        assert m_ != 0
        gt = '%d(x %s %d)^2 %s' % (A_, '-' if s_ > 0 else '+', abs(s_), poly_txt([(m_, 'x'), (n_, '')]) if poly_txt([(m_, 'x'), (n_, '')]).startswith('-') else '+ ' + poly_txt([(m_, 'x'), (n_, '')]))
        gt = gt.replace('+ -', '- ')
        hmax = Q_(K, C_)
        tp = (-B_, C_)
        q = 'f(x) = %s   x ∈ ℝ' % poly_txt([(cf[0], 'x^2'), (cf[1], 'x'), (cf[2], '')])
        parts = [('Write f(x) in the form a(x + b)^2 + c, where a, b and c are integers to be found.',
                  [['B1', 'a = %d' % A_], ['M1', 'a full method for b and c'], ['A1', 'f(x) = %d(x %s %d)^2 + %d' % (A_, '+' if B_ > 0 else '-', abs(B_), C_)]]),
                 ('Sketch the curve with equation y = f(x) showing any points of intersection with the coordinate axes and the coordinates of any turning point.',
                  [['B1', 'a U-shaped parabola entirely above the x-axis'], ['B1', 'y-intercept (0, %d)' % cf[2]], ['B1', 'minimum at (%d, %d)' % tp]]),
                 ('(i) Describe fully the transformation that maps the curve with equation y = f(x) onto the curve with equation y = g(x) where\ng(x) = %s   x ∈ ℝ\n(ii) Find the range of the function\nh(x) = %d/(%s)   x ∈ ℝ' % (
                     gt, K, poly_txt([(cf[0], 'x^2'), (cf[1], 'x'), (cf[2], '')])),
                  [['M1', 'expands g(x) and completes the square: g(x) = %d(x %s %d)^2 %s %d' % (A_, '+' if B_ - h > 0 else '-', abs(B_ - h), '+' if C_ + v >= 0 else '-', abs(C_ + v))],
                   ['A1', 'a translation by the vector (%d, %d)' % (h, v)],
                   ['M1', 'uses the minimum value of f, %d, to find an end of the range' % C_],
                   ['A1', '0 < h(x) ≤ %s' % fr(hmax)]])]
        out.append(item(SUBS['range'], 1700, q, parts=parts, source='2019 P1 Q5', tpl='mk127_square_range',
                        expl='f(x) = %d(x %s %d)^2 + %d, so the minimum point is (%d, %d) and the curve never meets the x-axis. Expanding g(x) and completing the square gives %d(x %s %d)^2 %s %d, which is f(x - %s) %s %d: a translation by (%d, %d). f(x) ≥ %d, so h(x) = %d/f(x) has a largest value %s and is always positive: 0 < h(x) ≤ %s. Twin of 2019 P1 Q5.' % (
                            A_, '+' if B_ > 0 else '-', abs(B_), C_, -B_, C_, A_, '+' if B_ - h > 0 else '-', abs(B_ - h), '+' if C_ + v >= 0 else '-', abs(C_ + v),
                            pf(h), '+' if v >= 0 else '-', abs(v), h, v, C_, K, fr(hmax), fr(hmax))))
    return out


# ---------------------------------------------------------------- 2020 Nov P1 Q4: f^(-1) at a point, ff(x) = (ax + b)/(x - c)
def f_inv_ff():
    out = []
    for c, b, k in [(3, 11, 6), (4, 19, 7), (2, 5, 5), (3, 13, 2), (1, 7, 4)]:
        p = c + 1
        f = (p * x - b) / (x - c)
        xs = solve(f - k, x); assert len(xs) == 1
        ff = factor(simplify(f.subs(x, f)))
        A_ = p * p - b; C_ = b - c * c
        assert simplify(ff - (A_ * x - b) / (x - C_)) == 0
        q = 'The function f is defined by\nf(x) = %s   x ∈ ℝ, x ≠ %d' % (rat(p, -b, 1, -c), c)
        parts = [('Find f^(-1)(%d)' % k, [['M1', 'sets %s = %d and solves, or finds f^(-1)(x) = %s and substitutes' % (rat(p, -b, 1, -c), k, rat(c, -b, 1, -p))],
                                          ['A1', fr(xs[0])]]),
                 ('Show that ff(x) = (ax + b)/(x - %d) where a and b are integers to be found.' % C_ if C_ > 0 else 'Show that ff(x) = (ax + b)/(x + %d) where a and b are integers to be found.' % -C_,
                  [['M1', 'ff(x) = (%d × %s - %d)/(%s - %d)' % (p, rat(p, -b, 1, -c), b, rat(p, -b, 1, -c), c)],
                   ['dM1', 'multiplies top and bottom by (x - %d) and simplifies' % c],
                   ['A1', 'ff(x) = %s' % rat(A_, -b, 1, -C_)]])]
        out.append(item(SUBS['inv'], 1640, q, parts=parts, source='2020 Nov P1 Q4', tpl='mk127_inv_ff',
                        expl='f^(-1)(%d) is the x with f(x) = %d: %d(x - %d) = %s gives x = %s. For ff(x), put f(x) into f and clear the fractions by multiplying top and bottom by (x - %d): ff(x) = %s, so a = %d and b = %d. Twin of 2020 Nov P1 Q4.' % (
                            k, k, k, c, lin(p, -b), fr(xs[0]), c, rat(A_, -b, 1, -C_), A_, -b)))
    return out


# ---------------------------------------------------------------- 2021 Nov P2 Q2 and 2026 P1 Q4: range of a quadratic, gf(value), g^(-1)
def f_range_gf_inv(src):
    out = []
    if src == '2021 Nov P2 Q2':
        rows = [(11, 4, 1.5, (2, 0, 3, -1)), (10, 3, 1.8, (2, 0, 5, -1)), (6, 4, 1.2, (6, 0, 5, -1)), (6, 2, 1.7, (3, 0, 5, -1)), (10, 2, 1.5, (4, 0, 6, -1))]
    else:
        rows = [(-4, -2, 2, (3, -2, 1, -5)), (-5, -3, 3, (4, 1, 1, -6)), (-1, -4, 2, (2, 5, 1, -3)), (-3, -2, 1, (5, -1, 1, -2)), (-7, -2, 3, (3, 4, 1, -7))]
    for P_, Qc, v, (m_, n_, s_, t_) in rows:
        # f(x) = P - Q x^2 (2021 style, Q > 0) or f(x) = |Q| x^2 - |P| (2026 style)
        if src == '2021 Nov P2 Q2':
            f = P_ - Qc * x ** 2; ft = '%d - %s' % (P_, co(Qc, 'x^2')); rng = 'f(x) ≤ %d' % P_
        else:
            f = -Qc * x ** 2 + P_; ft = '%s - %d' % (co(-Qc, 'x^2'), -P_); rng = 'f(x) ≥ %d' % P_
        g = (m_ * x + n_) / (s_ * x + t_)
        vv = nsimplify(v)
        fv = f.subs(x, vv); gfv = g.subs(x, fv)
        assert s_ * fv + t_ != 0
        inv = solve((m_ * y + n_) / (s_ * y + t_) - x, y)[0]
        # g^(-1)(x) = (-t x + n)/(s x - m)
        assert simplify(inv - (-t_ * x + n_) / (s_ * x - m_)) == 0
        if src == '2021 Nov P2 Q2':
            gt_ = '%s/(%s)' % (co(m_, 'x'), lin(s_, t_)); dom = 'x ∈ ℝ, x ≠ %s' % fr(Q_(-t_, s_))
            gft = ('%.4f' % float(gfv)).rstrip('0').rstrip('.')
            assert len(gft) < 9
            gi = '%s/(%s)' % ('x' if t_ == -1 else co(-t_, 'x'), lin(s_, -m_))
        else:
            gt_ = rat(m_, n_, s_, t_); dom = 'x ∈ ℝ, x ≠ %s' % fr(Q_(-t_, s_))
            gft = fr(gfv)
            gi = rat(-t_, n_, s_, -m_)
        q = 'The functions f and g are defined by\nf(x) = %s   x ∈ ℝ\ng(x) = %s   %s' % (ft, gt_, dom)
        parts = [('State the range of f.', [['B1', rng]]),
                 ('Find gf(%s).' % ('%g' % v), [['M1', 'f(%s) = %s, then substitutes into g' % ('%g' % v, ('%g' % float(fv)) if src == '2021 Nov P2 Q2' else fr(fv))], ['A1', 'gf(%s) = %s' % ('%g' % v, gft)]]),
                 ('Find g^(-1)(x).', [['M1', 'attempts to make x the subject of y = %s' % gt_], ['A1', 'g^(-1)(x) = %s' % gi]])]
        out.append(item(SUBS['comp'], 1620, q, parts=parts, source=src, tpl='mk127_range_gf_inv' + ('_26' if src != '2021 Nov P2 Q2' else ''),
                        expl='x^2 ≥ 0, so %s. f(%s) = %s and g of that is %s. For the inverse, set y = %s, multiply out, collect the x terms on one side and factorise: g^(-1)(x) = %s. Twin of %s.' % (
                            rng, '%g' % v, ('%g' % float(fv)) if src == '2021 Nov P2 Q2' else fr(fv), gft, gt_, gi, src)))
    return out


# ---------------------------------------------------------------- 2022 P2 Q10: f^(-1) at a point, A + B/(cx + d), range of g^(-1) and fg^(-1)
def f_split_range():
    out = []
    for (p, q_, r, s), P_, k in [((6, 1, 2, 1), 9, Q_(5, 2)), ((9, 2, 3, 4), 25, Q_(2)), ((4, 7, 2, 1), 16, Q_(3)), ((10, 3, 2, 3), 36, Q_(4)), ((6, 11, 3, 2), 4, Q_(3))]:
        f = (p * x + q_) / (r * x + s)
        A_ = Q_(p, r); B_ = q_ - A_ * s
        assert simplify(f - (A_ + B_ / (r * x + s))) == 0 and B_ != 0
        xs = solve(f - k, x); assert len(xs) == 1 and xs[0] > Q_(-s, r)
        R = int(math.isqrt(P_)); assert R * R == P_
        e0, e1 = f.subs(x, 0), f.subs(x, R)
        lo_, hi_ = min(e0, e1), max(e0, e1)
        bt = '%s + %s/(%s)' % (fr(A_), fr(B_), lin(r, s)) if B_ > 0 else '%s - %s/(%s)' % (fr(A_), fr(-B_), lin(r, s))
        q = 'The function f is defined by\nf(x) = %s   x > %s' % (rat(p, q_, r, s), fr(Q_(-s, r)))
        parts = [('Find f^(-1)(%s)' % fr(k), [['M1', 'sets %s = %s and solves' % (rat(p, q_, r, s), fr(k))], ['A1', fr(xs[0])]]),
                 ('Show that\nf(x) = A + B/(%s)\nwhere A and B are constants to be found.' % lin(r, s),
                  [['M1', 'divides or compares coefficients: %s = A(%s) + B' % (lin(p, q_), lin(r, s))], ['A1', 'A = %s, B = %s' % (fr(A_), fr(B_))]]),
                 ('The function g is defined by\ng(x) = %d - x^2   0 ≤ x ≤ %d\nState the range of g^(-1)' % (P_, R),
                  [['B1', '0 ≤ g^(-1)(x) ≤ %d' % R]]),
                 ('Find the range of fg^(-1)',
                  [['M1', 'uses the range of g^(-1) as the domain of f: [0, %d]' % R],
                   ['M1', 'f is %s on this interval (from (b)), so finds f(0) = %s and f(%d) = %s' % ('increasing' if B_ < 0 else 'decreasing', fr(e0), R, fr(e1))],
                   ['A1', '%s ≤ fg^(-1)(x) ≤ %s' % (fr(lo_), fr(hi_))]])]
        out.append(item(SUBS['range'], 1800, q, parts=parts, source='2022 P2 Q10', tpl='mk127_split_range',
                        expl='Solving f(x) = %s gives f^(-1)(%s) = %s. f(x) = %s, so f is %s for x > %s. g^(-1) takes values from 0 to %d, so fg^(-1) takes the values of f on [0, %d]: from %s to %s. Twin of 2022 P2 Q10.' % (
                            fr(k), fr(k), fr(xs[0]), bt, 'increasing' if B_ < 0 else 'decreasing', fr(Q_(-s, r)), R, R, fr(lo_), fr(hi_))))
    return out


# ---------------------------------------------------------------- 2023 P1 Q7: f = p + √(x - q), g = K/(x - r); f(a^2 + q) = g(a)
def f_root_func():
    out = []
    for p, q_, K, v in [(2, 1, 10, 10), (4, 3, 29, 12), (1, 4, 17, 13), (5, 2, 7, 18), (2, 5, 23, 14)]:
        r = p
        f = p + sqrt(x - q_); g = K / (x - r)
        sv = v - q_; assert math.isqrt(sv) ** 2 == sv
        fv = f.subs(x, v); gfv = g.subs(x, fv)
        sols = [s_ for s_ in solve(p + Abs(a) - K / (a - r), a)]
        good = [s_ for s_ in solve((p + a) * (a - r) - K, a) if s_ > 0]
        assert len(good) == 1
        av = good[0]
        assert simplify(f.subs(x, av ** 2 + q_) - g.subs(x, av)) == 0
        neg = -av
        assert simplify(p + abs(float(neg)) - K / (float(neg) - r)) != 0
        avt = str(av).replace('sqrt(', '√(').replace('*', '')
        avt = re.sub(r'√\((\d+)\)', r'√\1', avt)
        q = 'The function f is defined by\nf(x) = %d + √(x - %d)   x ∈ ℝ, x > %d' % (p, q_, q_)
        parts = [('State the range of f', [['B1', 'f(x) > %d' % p]]),
                 ('Find f^(-1)', [['M1', 'attempts to change the subject: x = (y - %d)^2 + %d' % (p, q_)], ['A1', 'f^(-1)(x) = (x - %d)^2 + %d' % (p, q_)], ['B1', 'x > %d' % p]]),
                 ('The function g is defined by\ng(x) = %d/(x - %d)   x ∈ ℝ, x ≠ %d\nFind gf(%d)' % (K, r, r, v), [['M1', 'f(%d) = %s, then substitutes into g' % (v, fr(fv))], ['A1', 'gf(%d) = %s' % (v, fr(gfv))]]),
                 ('Find the exact value of the constant a for which\nf(a^2 + %d) = g(a)' % q_,
                  [['M1', 'f(a^2 + %d) = %d + a, so (%d + a)(a - %d) = %d' % (q_, p, p, r, K)], ['A1', 'a = %s only (the negative root does not satisfy the equation)' % avt]])]
        out.append(item(SUBS['inv'], 1760, q, parts=parts, source='2023 P1 Q7', tpl='mk127_root_func',
                        expl='√(x - %d) > 0 for x > %d, so f(x) > %d. Swapping and rearranging gives f^(-1)(x) = (x - %d)^2 + %d, x > %d. f(%d) = %s, so gf(%d) = %d/(%s - %d) = %s. f(a^2 + %d) = %d + |a|; with a > 0 this gives a^2 = %d, so a = %s. The negative root makes g(a) negative, so it fails. Twin of 2023 P1 Q7.' % (
                            q_, q_, p, p, q_, p, v, fr(fv), v, K, fr(fv), r, fr(gfv), q_, p, p * p + K, avt)))
    return out


# ---------------------------------------------------------------- 2024 P1 Q8: fg(v), g^(-1), gf and its range, f = h no real roots
def f_no_real():
    out = []
    for (P_, Qc), (m_, s_, t_), v, (u, w) in [((5, 2), (3, 2, 11), 3, (1, 4)), ((3, 4), (7, 3, 10), 2, (2, -2)), ((2, 1), (6, 1, 3), 4, (3, 8)),
                                              ((6, 5), (4, 5, 32), 6, (1, -6)), ((1, 2), (9, 4, 5), 1, (4, 3))]:
        f = P_ - Qc * x ** 2; g = m_ / (s_ * x - t_)
        assert s_ * v - t_ != 0
        fgv = f.subs(x, g.subs(x, v))
        inv = solve(m_ / (s_ * y - t_) - x, y)[0]
        assert simplify(inv - (t_ * x + m_) / (s_ * x)) == 0
        gf = simplify(g.subs(x, f))
        D0 = s_ * P_ - t_; assert D0 < 0
        gfmin = Q_(m_, D0)
        # gf = -m/(s Q x^2 + t - s P)
        gft = '-%d/(%s)' % (m_, poly_txt([(s_ * Qc, 'x^2'), (t_ - s_ * P_, '')]))
        assert simplify(gf + m_ / (s_ * Qc * x ** 2 + t_ - s_ * P_)) == 0
        kc = P_ + Q_(w * w, 4 * (u + Qc))
        q = 'The functions f and g are defined by\nf(x) = %d - %s   x ∈ ℝ\ng(x) = %d/(%s)   x ∈ ℝ, x ≠ %s' % (P_, co(Qc, 'x^2'), m_, lin(s_, -t_), fr(Q_(t_, s_)))
        ht = poly_txt([(u, 'x^2'), (w, 'x')]) + ' + k'
        parts = [('Find fg(%d)' % v, [['M1', 'g(%d) = %s, then substitutes into f' % (v, fr(g.subs(x, v)))], ['A1', 'fg(%d) = %s' % (v, fr(fgv))]]),
                 ('Find g^(-1)', [['M1', 'attempts to change the subject of y = %d/(%s)' % (m_, lin(s_, -t_))], ['A1', 'g^(-1)(x) = %s' % rat(t_, m_, s_, 0)], ['B1', 'x ≠ 0']]),
                 ('(i) Find gf(x), giving your answer as a simplified fraction.\n(ii) Deduce the range of gf(x).',
                  [['M1', 'gf(x) = %d/(%d(%d - %s) - %d)' % (m_, s_, P_, co(Qc, 'x^2'), t_)], ['A1', 'gf(x) = %s' % gft], ['A1', '%s ≤ gf(x) < 0' % fr(gfmin)]]),
                 ('The function h is defined by\nh(x) = %s   x ∈ ℝ\nwhere k is a constant.\nFind the range of values of k for which the equation\nf(x) = h(x)\nhas no real solutions.' % ht,
                  [['M1', 'sets f(x) = h(x) and collects terms: %s = 0' % poly_txt([(u + Qc, 'x^2'), (w, 'x'), (1, 'k'), (-P_, '')])],
                   ['M1', 'uses b^2 - 4ac < 0: %d - 4(%d)(k - %d) < 0' % (w * w, u + Qc, P_)],
                   ['A1', 'k > %s' % fr(kc)]])]
        out.append(item(SUBS['comp'], 1780, q, parts=parts, source='2024 P1 Q8', tpl='mk127_no_real',
                        expl='g(%d) = %s, so fg(%d) = %s. g^(-1)(x) = %s. gf(x) = %s: the denominator is smallest at x = 0, so gf(0) = %s is the lowest value, and gf(x) tends to 0 from below as x grows: %s ≤ gf(x) < 0. f(x) = h(x) gives %s = 0, and no real roots means the discriminant is negative: k > %s. Twin of 2024 P1 Q8.' % (
                            v, fr(g.subs(x, v)), v, fr(fgv), rat(t_, m_, s_, 0), gft, fr(gfmin), fr(gfmin), poly_txt([(u + Qc, 'x^2'), (w, 'x'), (1, 'k'), (-P_, '')]), fr(kc))))
    return out


# ---------------------------------------------------------------- 2025 P1 Q1: where one point goes under three transformations
def f_point_map():
    out = []
    for (px, py), (ta, ma), (m_, n_) in [((5, -3), ('y = f(x - 3)', (8, -3)), (3, 2)), ((-2, 7), ('y = f(x + 4)', (-6, 7)), (2, -5)), ((4, -6), ('y = f(2x)', (2, -6)), (2, 1)),
                                          ((-3, -5), ('y = f(x) + 6', (-3, 1)), (4, -9)), ((8, 2), ('y = f(1/2 x)', (16, 2)), (3, -4))]:
        cx = (px, m_ * abs(py) + n_)
        q = 'The point P(%d, %d) lies on the curve with equation y = f(x), x ∈ ℝ\nFind the point to which P is mapped when the curve with equation y = f(x) is transformed to the curve with equation' % (px, py)
        parts = [(ta, [['B1', '(%d, %d)' % ma]]),
                 ('y = f^(-1)(x)', [['B1', '(%d, %d)' % (py, px)]]),
                 ('y = %d|f(x)| %s %d' % (m_, '+' if n_ >= 0 else '-', abs(n_)), [['B1', 'x = %d' % px], ['B1', 'y = %d' % cx[1]]])]
        out.append(item('Inverse functions', 1600, q, parts=parts, source='2025 P1 Q1', tpl='mk127_point_map',
                        expl='%s moves P to (%d, %d). The graph of y = f^(-1)(x) is the reflection of y = f(x) in y = x, so the coordinates swap: (%d, %d). For y = %d|f(x)| %s %d, x stays %d and y becomes %d × %d %s %d = %d. Twin of 2025 P1 Q1.' % (
                            ta, ma[0], ma[1], py, px, m_, '+' if n_ >= 0 else '-', abs(n_), px, m_, abs(py), '+' if n_ >= 0 else '-', abs(n_), cx[1])))
    return out


FAMILIES = [f_restricted, f_square_range, f_inv_ff, lambda: f_range_gf_inv('2021 Nov P2 Q2'), lambda: f_range_gf_inv('2026 P1 Q4'),
            f_split_range, f_root_func, f_no_real, f_point_map]
TPL_RATE = {'mk127_restricted': 1640, 'mk127_square_range': 1700, 'mk127_inv_ff': 1640, 'mk127_range_gf_inv': 1620, 'mk127_range_gf_inv_26': 1620,
            'mk127_split_range': 1800, 'mk127_root_func': 1760, 'mk127_no_real': 1780, 'mk127_point_map': 1600}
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
