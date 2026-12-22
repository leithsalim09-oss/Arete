"""Maths mock bank, topics 1.8.4 Integration by substitution and 1.8.7 Integration by parts (one topic, "1.8.4 Substitution
and parts", until 22 Dec 2026; Dec 2026 rebuild, docs/pure-guide.md v2).
Every question is a twin of a named real Edexcel 9MA0 question (in "source"): same parts, marks, wording and kind of
answer, with different numbers or functions. Every answer is computed and checked here with sympy before it is
written. Figures only where the real question has one. Scheme rows follow the real Pearson scheme of the source
where it is held (2018 P1, 2018 P2, Nov 2021 P1, Nov 2021 P2, 2023 P2, 2024 P2, 2025 P2); the rest are modelled
on them and noted in the explanation."""
import math
import re
from sympy import (Rational as Q_, sqrt, log, exp, pi, E, symbols, integrate, simplify, nsimplify, diff, solve,
                   series, factor, Integer, gcd, lcm, sin, cos, tan, cot, N, Abs, expand)
from core import Q, text_key
import svgfig

T_SUB, T_PARTS = '1.8.4 Integration by substitution', '1.8.7 Integration by parts'
SUB, PARTS, MIXED = 'Integration by substitution', 'Integration by parts', 'Mixed with other topics'
# a question that uses integration by parts anywhere goes to 1.8.7, even when it mixes in another method
PARTS_TPL = {'mk184_trap_parts'}
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n'
NC2 = 'In this question you must show all stages of your working.\nSolutions relying on calculator technology are not acceptable.\n'
x, u, th = symbols('x u theta', positive=True)
RATE = {}


def fr(v):
    """rational -> '3', '-3/4'"""
    v = nsimplify(v)
    return str(v.p) if v.q == 1 else '%d/%d' % (v.p, v.q)


def pfr(v):
    """rational in brackets if it is a fraction or negative: '(3/4)', '(-2)', '5'"""
    s = fr(v)
    return s if ('/' not in s and not s.startswith('-')) else '(' + s + ')'


def co(v, body):
    """coefficient times a body: co(1, 'x') = 'x', co(-1, 'x') = '-x', co(3/4, 'x^3') = '(3/4)x^3', co(2, 'x') = '2x'"""
    v = nsimplify(v)
    if body == '': return fr(v)
    if v == 1: return body
    if v == -1: return '-' + body
    s_ = fr(v)
    if '/' in s_: return ('-(%s)' % s_[1:] if s_.startswith('-') else '(%s)' % s_) + body
    return s_ + (' ' if body[:1].isalpha() and body[:1] not in 'xue' or body.startswith(('sqrt', 'sin', 'cos', 'tan', 'ln')) else '') + body


def poly_txt(terms):
    """[(coef, body), ...] -> 'x - x^2 + (3/4)x^3'"""
    out = ''
    for c_, b in terms:
        c_ = nsimplify(c_)
        if c_ == 0: continue
        t_ = co(abs(c_), b)
        out += (('-' + t_) if c_ < 0 else t_) if not out else ((' - ' if c_ < 0 else ' + ') + t_)
    return out


def signed(v, body='', first=False):
    v = nsimplify(v)
    if v == 0: return ''
    a = abs(v)
    s = (fr(a) if (a != 1 or not body) else '') + (body if body else '')
    if body and a != 1 and '/' in fr(a): s = '(' + fr(a) + ')' + body
    elif body and a != 1: s = fr(a) + body
    if first: return ('-' if v < 0 else '') + s
    return (' - ' if v < 0 else ' + ') + s


def surd_split(v, c):
    """v = A + B sqrt(c) exactly -> (A, B)"""
    v = expand(v)
    B = v.coeff(sqrt(c)); A = simplify(v - B * sqrt(c))
    assert simplify(A + B * sqrt(c) - v) == 0 and A.is_Rational and B.is_Rational
    return A, B


def surd_factored(A, B, c):
    """A + B sqrt(c) -> 'g(m + n sqrt(c))' with integer m, n"""
    A, B = nsimplify(A), nsimplify(B)
    g = Q_(gcd(A.p, B.p), lcm(A.q, B.q))
    m, n_ = A / g, B / g
    if m < 0 and n_ < 0: g, m, n_ = -g, -m, -n_
    if m == 0: return co(g * n_, 'sqrt(%d)' % c)
    inner = poly_txt([(m, ''), (n_, 'sqrt(%d)' % c)]) if m > 0 else poly_txt([(n_, 'sqrt(%d)' % c), (m, '')])
    if g == 1: return '(' + inner + ')' if False else inner
    gs = fr(g)
    return ('(%s)' % gs if '/' in gs else gs) + '(' + inner + ')'


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    def bare(t):
        if not isinstance(t, str): return t
        t = re.sub(r'\bint (?=\S)', '∫', t)  # a bare int with no limits only renders as ∫
        t = re.sub(r'int_(-[0-9a-z./]+)\^', r'int_(\1)^', t)  # negative lower limit in brackets
        t = re.sub(r'int_(\d+[a-z]+)\^', r'int_(\1)^', t)  # lower limit like 3a in brackets
        t = re.sub(r'(int_\S+?\^)(e\^\d+)', r'\1(\2)', t)  # upper limit e^2 in brackets
        return re.sub(r'(int_\S+?\^)(\d+[a-z]+)\b', r'\1(\2)', t)  # upper limit like 3a in brackets
    if parts: parts = [(bare(p[0]), [[r[0], bare(r[1])] for r in p[1]]) for p in parts]
    if scheme: scheme = [[r[0], bare(r[1])] for r in scheme]
    T = T_PARTS if sub == PARTS or tpl in PARTS_TPL else T_SUB
    it = Q(T, sub, 'exam', bare(q), parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


# ---------------------------------------------------------------- 2018 P1 Q13: substitution not given, show a given surd answer
def f_2018p1q13():
    out = []
    # (k, p, q, a, b, kind) integrand k x sqrt(px + q) or k x / sqrt(px + q) from a to b; pa + q not a square, pb + q a square
    for k_, p_, q_, a_, b_, kind in [(4, 2, 3, 0, 3, 'm'), (3, 1, 3, 0, 6, 'm'), (2, 1, 5, 0, 4, 'm'), (5, 1, 7, 0, 2, 'm'),
                                    (8, 2, 5, 0, 2, 'm'), (3, 1, 3, 0, 6, 'd'), (5, 2, 5, 0, 2, 'd')]:
        lo, hi = p_ * a_ + q_, p_ * b_ + q_
        r_hi = int(math.isqrt(hi)); assert r_hi * r_hi == hi and math.isqrt(lo) ** 2 != lo
        f = k_ * x * sqrt(p_ * x + q_) if kind == 'm' else k_ * x / sqrt(p_ * x + q_)
        val = simplify(integrate(f, (x, a_, b_)))
        A, B = surd_split(val, lo)
        ans = surd_factored(A, B, lo)
        c0 = Q_(2 * k_, p_ ** 2)
        if kind == 'm':
            integrand_u = '(' + poly_txt([(c0, 'u^4'), (-c0 * q_, 'u^2')]) + ') du'
            F = poly_txt([(c0 / 5, 'u^5'), (-c0 * q_ / 3, 'u^3')])
            Fv = lambda w: c0 * (w ** 5 / 5 - q_ * w ** 3 / 3)
            fx = '%dx sqrt(%s)' % (k_, ('x + %d' % q_) if p_ == 1 else '%dx + %d' % (p_, q_))
        else:
            integrand_u = '(' + poly_txt([(c0, 'u^2'), (-c0 * q_, '')]) + ') du'
            F = poly_txt([(c0 / 3, 'u^3'), (-c0 * q_, 'u')])
            Fv = lambda w: c0 * (w ** 3 / 3 - q_ * w)
            fx = '%dx/sqrt(%s)' % (k_, ('x + %d' % q_) if p_ == 1 else '%dx + %d' % (p_, q_))
        assert abs(N(Fv(r_hi) - Fv(sqrt(lo)) - val)) < 1e-12
        lin = ('x + %d' % q_) if p_ == 1 else '%dx + %d' % (p_, q_)
        xin = 'u^2 - %d' % q_ if p_ == 1 else '(u^2 - %d)/%d' % (q_, p_)
        q = 'Show that\nint_%d^%d %s dx = %s' % (a_, b_, fx, ans)
        dxs = 'u du' if p_ == 1 else co(Q_(2, p_), 'u du')
        if p_ == 1: dxs = '2u du'
        duds = ('1/(2 sqrt(%s))' % lin) if p_ == 1 else ('1/sqrt(%s)' % lin if p_ == 2 else '%d/(2 sqrt(%s))' % (p_, lin))
        sch = [['M1', 'chooses a substitution, u = sqrt(%s) (or u = %s), and changes every term and the limits to u' % (lin, lin)],
               ['B1', 'u = sqrt(%s) so x = %s and dx = %s (or du/dx = %s)' % (lin, xin, dxs, duds)],
               ['M1', 'all in u: int %s' % integrand_u],
               ['dM1', 'integrates each power of u: %s' % ('P u^5 + Q u^3' if kind == 'm' else 'P u^3 + Q u')],
               ['A1', '%s' % F],
               ['ddM1', 'uses the limits %s and %d the right way round (or returns to x and uses %d and %d)' % ('sqrt(%d)' % lo, r_hi, a_, b_)],
               ['A1*', '%s cso' % ans],
               ['', 'Alternative: parts with u = %dx, dv/dx = %s, scores M1 (method), B1 (v), M1 dM1 A1 ddM1 A1* in the same way' % (k_, ('sqrt(%s)' % lin) if kind == 'm' else '1/sqrt(%s)' % lin)]]
        out.append(item(SUB, 1950, q, scheme=sch, source='2018 P1 Q13', tpl='mk184_sub_show',
                        expl='No substitution is given: u = sqrt(%s) turns the root into u, and the upper limit %d gives u = %d. Scheme codes follow the real 2018 P1 scheme.' % (lin, b_, r_hi)))
    return out


# ---------------------------------------------------------------- Nov 2021 P2 Q12: u = c + sqrt(x), then division
def f_2021p2q12():
    out = []
    for c_, m_ in [(2, 3), (3, 2), (2, 4), (1, 3), (3, 3)]:
        top = m_ * m_; u1, u2 = c_, c_ + m_
        f = x / (c_ + sqrt(x))
        val = simplify(integrate(f, (x, 0, top)))
        F = lambda w: 2 * (w ** 3 / 3 - Q_(3 * c_, 2) * w ** 2 + 3 * c_ ** 2 * w - c_ ** 3 * log(w))
        val2 = simplify(F(u2) - F(u1))
        assert abs(N(val - val2)) < 1e-12
        rat = 2 * (Q_(u2 ** 3 - u1 ** 3, 3) - Q_(3 * c_, 2) * (u2 ** 2 - u1 ** 2) + 3 * c_ ** 2 * (u2 - u1))
        assert abs(N(rat - 2 * c_ ** 3 * log(Q_(u2, u1)) - val, 30)) < 1e-20
        ratio = Q_(u2, u1)
        lnpart = 'ln %s' % fr(ratio) if ratio.q == 1 else 'ln(%s)' % fr(ratio)
        ans = '%s - %d %s' % (fr(rat), 2 * c_ ** 3, lnpart)
        q = NC2 + ''
        parts = [
            ('Use the substitution u = %d + sqrt(x) to show that\nint_0^%d x/(%d + sqrt(x)) dx = int_%d^%d 2(u - %d)^3/u du' % (c_, top, c_, u1, u2, c_),
             [['B1', 'x = (u - %d)^2 so dx/du = 2(u - %d), or du/dx = 1/(2 sqrt(x))' % (c_, c_)],
              ['M1', 'int ((u - %d)^2/u) x 2(u - %d) du, every part in u' % (c_, c_)],
              ['A1*', 'int_%d^%d 2(u - %d)^3/u du with the limits from x = 0 and x = %d' % (u1, u2, c_, top)]]),
            ('Hence, using algebraic integration, find the exact value of\nint_0^%d x/(%d + sqrt(x)) dx\ngiving your answer in the form a + b ln k, where a, b and k are rational constants to be found.' % (top, c_),
             [['M1', 'expands and divides: 2(u^2 - %du + %d - %d/u)' % (3 * c_, 3 * c_ ** 2, c_ ** 3)],
              ['A1', '2(u^3/3 - %su^2 + %du - %d ln u)' % (pfr(Q_(3 * c_, 2)) if Q_(3 * c_, 2).q != 1 else str(3 * c_ // 2), 3 * c_ ** 2, c_ ** 3)],
              ['dM1', 'applies the limits %d and %d to their integral' % (u2, u1)],
              ['A1', ans + ' (oe)']])]
        q = NC
        out.append(item(SUB, 1920, q.strip(), parts=parts, source='2021 Nov P2 Q12', tpl='mk184_sub_div',
                        expl='Part (a) is the whole substitution with limits; part (b) needs polynomial division before integrating. Codes follow the real Nov 2021 P2 scheme (B1 M1 A1, M1 A1 dM1 A1).'))
    return out


# ---------------------------------------------------------------- Nov 2020 P1 Q10: x = u^2 + c, then partial fractions to ln a
def f_2020p1q10():
    out = []
    for K, p_, q_, c_, u1, u2 in [(2, 1, 2, 2, 1, 3), (5, 5, 3, 3, 1, 2), (4, 2, 3, 4, 2, 4), (3, 3, 4, 1, 1, 3), (6, 4, 3, 2, 2, 3)]:
        x1, x2 = u1 ** 2 + c_, u2 ** 2 + c_
        f = K / ((x - c_) * (p_ + q_ * sqrt(x - c_)))
        val = integrate(2 * K / (u * (p_ + q_ * u)), (u, u1, u2))
        A_, B_ = Q_(2 * K, p_), -Q_(2 * K * q_, p_)
        assert simplify(2 * K / (u * (p_ + q_ * u)) - (A_ / u + B_ / (p_ + q_ * u))) == 0
        a_ = (Q_(u2, u1) * Q_(p_ + q_ * u1, p_ + q_ * u2)) ** A_
        assert abs(N(val - log(a_))) < 1e-12 and abs(N(integrate(f, (x, x1, x2)) - log(a_))) < 1e-9
        rt = 'sqrt(x - %d)' % c_
        den = '(x - %d)(%s)' % (c_, ('%d + %s' % (p_, rt)) if q_ == 1 else '%d + %d %s' % (p_, q_, rt))
        uden = 'u(%d + %du)' % (p_, q_) if q_ != 1 else 'u(%d + u)' % p_
        parts = [
            ('Use the substitution x = u^2 + %d to show that\nint_%d^%d %d/(%s) dx = int_p^q %d/(%s) du\nwhere p and q are positive constants to be found.' % (c_, x1, x2, K, den, 2 * K, uden),
             [['B1', 'dx = 2u du'],
              ['M1', 'int %d/(u^2(%d + %du)) x 2u du' % (K, p_, q_)],
              ['A1', 'int %d/(%s) du' % (2 * K, uden)],
              ['B1', 'p = %d and q = %d' % (u1, u2)]]),
            ('Hence, using algebraic integration, show that\nint_%d^%d %d/(%s) dx = ln a\nwhere a is a rational constant to be found.' % (x1, x2, K, den),
             [['M1', '%d/(%s) = A/u + B/(%d + %du)' % (2 * K, uden, p_, q_)],
              ['A1', 'A = %s, B = %s' % (fr(A_), fr(B_))],
              ['M1', 'integrates to alpha ln u + beta ln(%d + %du)' % (p_, q_)],
              ['A1', '%s ln u %s' % (fr(A_), ('- %s ln(%d + %du)' % (fr(A_), p_, q_)) if q_ != 1 else '')],
              ['dM1', 'applies the limits %d and %d and combines the logs into one (dependent on the second M1)' % (u2, u1)],
              ['A1', 'ln(%s), so a = %s' % (fr(a_), fr(a_))]])]
        out.append(item(MIXED, 1960, 'In this question you must show all stages of your working.', parts=parts, source='2020 Nov P1 Q10', tpl='mk184_sub_pf',
                        expl='The substitution turns the root into u, then partial fractions and log laws give a single log. Scheme modelled on the real pattern (no official Nov 2020 P1 scheme held).'))
    return out


# ---------------------------------------------------------------- 2024 P1 Q13: trig substitution with a letter constant, k pi a^2
def f_2024p1q13():
    out = []
    a = symbols('a', positive=True)
    for p_, q_ in [(1, 3), (1, 5), (2, 5), (3, 8)]:
        d = q_ - p_
        lo, hi = ('a' if p_ == 1 else '%da' % p_), '%da' % q_
        xsub = '%s + %da sin^2 theta' % (lo, d)
        coef = Q_(d * d, 2)
        coef_s = co(coef, 'a^2')
        k_ = Q_(d * d, 8)
        # check with a = 1 and a = 2 numerically
        for av in (1, 2):
            v = integrate(sqrt((x - p_ * av) * (q_ * av - x)), (x, p_ * av, q_ * av))
            assert abs(N(v - k_ * pi * av ** 2)) < 1e-9
            w = integrate(coef * av ** 2 * sin(2 * th) ** 2, (th, 0, pi / 2))
            assert abs(N(w - k_ * pi * av ** 2)) < 1e-9
        integ = '(x - %s)^(1/2)(%s - x)^(1/2)' % (lo, hi)
        parts = [
            ('use the substitution x = %s to show that\nint_%s^%s %s dx = %s int_0^(pi/2) sin^2 2theta dtheta' % (xsub, lo, hi, integ, coef_s),
             [['B1', 'dx = %da sin theta cos theta dtheta' % (2 * d)],
              ['M1', 'x - %s = %da sin^2 theta and %s - x = %da cos^2 theta, so the integrand becomes %da sin theta cos theta x %da sin theta cos theta' % (lo, d, hi, d, d, 2 * d)],
              ['dM1', 'uses sin 2theta = 2 sin theta cos theta: %da^2 sin^2 theta cos^2 theta = %s sin^2 2theta' % (2 * d * d, coef_s)],
              ['A1*', 'x = %s gives theta = 0 and x = %s gives theta = pi/2 (taking the root with sin theta, cos theta >= 0); fully correct cso' % (lo, hi)]]),
            ('Hence use algebraic integration to show that\nint_%s^%s %s dx = k pi a^2\nwhere k is a constant to be found.' % (lo, hi, integ),
             [['M1', 'sin^2 2theta = (1 - cos 4theta)/2'],
              ['A1', '%s[theta - (1/4) sin 4theta]' % co(coef / 2, 'a^2')],
              ['dM1', 'applies the limits 0 and pi/2'],
              ['A1', '%s pi a^2, so k = %s' % (pfr(k_), fr(k_))]])]
        out.append(item(SUB, 2000, 'Given that a is a positive constant,', parts=parts, source='2024 P1 Q13', tpl='mk184_trig_pi',
                        expl='The substitution makes both roots into sin and cos, then a double angle identity finishes it. Scheme modelled on the real pattern (no official 2024 P1 scheme held).'))
    return out


# ---------------------------------------------------------------- 2024 P2 Q11: area by parts twice, with a figure
def fig_area(f, xmax_draw, ymax, a, b, xlab_b, extra=None):
    F = svgfig.Frame(-0.06 * xmax_draw, xmax_draw * 1.05, -0.08 * ymax, ymax * 1.18)
    F.shade_under(f, a, b)
    F.axes()
    F.curve(f, max(0.0, F.xmin), xmax_draw)
    F.vline(b, 0, f(b))
    if a > 0.0001: F.vline(a, 0, f(a)); F.tick(a, extra or '')
    F.tick(b, xlab_b)
    return F


def f_2024p2q11():
    out = []
    for k_, m_, c_ in [(6, 2, 1), (4, 1, 2), (16, 2, 2), (27, 3, 1), (2, 1, 3)]:
        c_ = Q_(c_)
        f = k_ * x ** 2 * exp(-m_ * x)
        val = simplify(integrate(f, (x, 0, c_)))
        A_ = Q_(2 * k_, m_ ** 3)
        B_ = simplify((val - A_) * exp(m_ * c_))
        assert B_.is_Rational and simplify(A_ + B_ * exp(-m_ * c_) - val) == 0
        P1, P2 = Q_(k_, m_), Q_(2 * k_, m_)
        fn = lambda xv: k_ * xv * xv * math.exp(-m_ * xv)
        peak = 2.0 / m_
        Fg = fig_area(fn, max(3 * peak, float(c_) * 1.6), fn(peak), 0, float(c_), fr(c_))
        Fg.label(float(c_) * 0.45, fn(float(c_) * 0.45) * 0.35, 'R')
        Fg.label(min(peak * 1.6, float(c_) * 1.35 if float(c_) > peak else peak * 1.6), fn(peak) * 1.08, 'C')
        ce = '-%dx' % m_ if m_ != 1 else '-x'
        q = NC + 'Figure 1 shows a sketch of part of the curve C with equation\ny = %dx^2 e^(%s), x >= 0\nThe finite region R, shown shaded in Figure 1, is bounded by\n- the curve C\n- the line with equation x = %s\n- the x-axis\nFind the exact area of R, giving your answer in the form\nA + Be^(-%s)\nwhere A and B are rational numbers to be found.' % (k_, ce, fr(c_), fr(m_ * c_))
        e1 = 'e^(%s)' % ce
        sch = [['M1', 'parts once: %s + %s' % (co(-P1, 'x^2 ' + e1), co(P2, 'int x ' + e1 + ' dx'))],
               ['M1', 'parts again: int x %s dx = %s + %s' % (e1, co(-Q_(1, m_), 'x ' + e1), co(Q_(1, m_), 'int ' + e1 + ' dx'))],
               ['A1', poly_txt([(-P1, 'x^2 ' + e1), (-Q_(2 * k_, m_ ** 2), 'x ' + e1), (-Q_(2 * k_, m_ ** 3), e1)])],
               ['dM1', 'applies the limits %s and 0, using e^0 = 1 (dependent on both M marks)' % fr(c_)],
               ['A1', poly_txt([(A_, ''), (B_, 'e^(-%s)' % fr(m_ * c_))])]]
        out.append(item(PARTS, 1800, q, scheme=sch, source='2024 P2 Q11', diagram=Fg.svg(), tpl='mk184_parts_area',
                        expl='Integration by parts twice, then the lower limit does not vanish (it gives %s). Codes follow the real 2024 P2 scheme.' % fr(A_)))
    return out


# ---------------------------------------------------------------- 2022 P1 Q12: show int_1^(e^k) x^n ln x dx = a e^m + b
def f_2022p1q12():
    out = []
    for n_, k_ in [(2, 1), (2, 2), (4, 1), (3, 1), (5, 1)]:
        val = simplify(integrate(x ** n_ * log(x), (x, 1, exp(k_))))
        m_ = (n_ + 1) * k_
        a_ = simplify(val.coeff(exp(m_))); b_ = simplify(val - a_ * exp(m_))
        assert a_.is_Rational and b_.is_Rational
        up = 'e' if k_ == 1 else 'e^%d' % k_
        q = NC2 + 'Show that\nint_1^%s x^%d ln x dx = ae^%d + b\nwhere a and b are rational constants to be found.' % (up, n_, m_)
        sch = [['M1', 'parts with u = ln x, dv/dx = x^%d: (x^%d/%d) ln x - int (x^%d/%d) x (1/x) dx' % (n_, n_ + 1, n_ + 1, n_ + 1, n_ + 1)],
               ['A1', '(x^%d/%d) ln x - int x^%d/%d dx' % (n_ + 1, n_ + 1, n_, n_ + 1)],
               ['dM1', 'integrates to (x^%d/%d) ln x - x^%d/%d and applies the limits %s and 1' % (n_ + 1, n_ + 1, n_ + 1, (n_ + 1) ** 2, up)],
               ['A1', 'uses ln %s = %d and ln 1 = 0' % (up, k_)],
               ['A1', 'a = %s, b = %s cso' % (fr(a_), fr(b_))]]
        out.append(item(PARTS, 1750, q, scheme=sch, source='2022 P1 Q12', tpl='mk184_parts_ln',
                        expl='u = ln x is the right choice for parts. Scheme modelled on the real pattern (no official 2022 P1 scheme held).'))
    return out


# ---------------------------------------------------------------- Nov 2021 P1 Q11: trapezium then exact (ln x)^2 by parts twice
def f_2021p1q11():
    out = []
    for a_, b_, base, pa, pb in [(3, 9, 3, 1, 2), (2, 8, 2, 1, 3), (4, 16, 2, 2, 4), (5, 25, 5, 1, 2), (3, 27, 3, 1, 3)]:
        h = Q_(b_ - a_, 4)
        xs = [a_ + i * h for i in range(5)]
        ys = [round(float(log(v) ** 2), 4) for v in xs]
        est = float(h) / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:4]))
        L = log(base)
        val = expand(simplify(integrate(log(x) ** 2, (x, a_, b_)).subs(log(a_), pa * L).subs(log(b_), pb * L)))
        val = expand((x * log(x) ** 2 - 2 * x * log(x) + 2 * x).subs(x, b_) - (x * log(x) ** 2 - 2 * x * log(x) + 2 * x).subs(x, a_))
        val = expand(val.subs(log(b_), pb * L).subs(log(a_), pa * L).subs(log(Integer(b_)), pb * L))
        cA = val.coeff(L ** 2); rem = expand(val - cA * L ** 2); cB = rem.coeff(L); cC = expand(rem - cB * L)
        assert all(v.is_Integer for v in (cA, cB, cC))
        assert abs(float(cA * L ** 2 + cB * L + cC) - float(integrate(log(x) ** 2, (x, a_, b_)))) < 1e-9
        hs = fr(h)
        def xstr(v): return fr(v) if nsimplify(v).q == 1 else str(float(v)).rstrip('0').rstrip('.')
        f = lambda xv: math.log(xv) ** 2
        Fg = svgfig.Frame(-0.06 * b_ * 1.1, b_ * 1.12, -0.08 * f(b_), f(b_) * 1.18)
        Fg.shade_under(f, a_, b_); Fg.axes(); Fg.curve(f, 0.25, b_ * 1.08)
        Fg.vline(a_, 0, f(a_)); Fg.vline(b_, 0, f(b_)); Fg.tick(a_, str(a_)); Fg.tick(b_, str(b_))
        Fg.label((a_ + b_) / 2, f((a_ + b_) / 2) * 0.4, 'R')
        table = 'x | ' + ' | '.join(xstr(v) for v in xs) + '\ny | ' + ' | '.join('%.4f' % v for v in ys)
        q = ('Figure 1 shows a sketch of part of the curve with equation\ny = (ln x)^2, x > 0\nThe finite region R, shown shaded in Figure 1, is bounded by the curve, the line with equation x = %d, the x-axis and the line with equation x = %d\n'
             'The table below shows corresponding values of x and y, with the values of y given to 4 decimal places.\n%s') % (a_, b_, table)
        Ls = 'ln %d' % base
        parts = [
            ('Use the trapezium rule, with all the values of y in the table, to obtain an estimate for the area of R, giving your answer to 3 significant figures.',
             [['B1', 'h = %s' % hs],
              ['M1', '(1/2)(%s)[%.4f + %.4f + 2(%.4f + %.4f + %.4f)]' % (hs, ys[0], ys[-1], ys[1], ys[2], ys[3])],
              ['A1', '%s' % ('%.3g' % est if est < 100 else '%d' % round(est))]]),
            ('Use algebraic integration to find the exact area of R, giving your answer in the form\na(%s)^2 + b %s + c\nwhere a, b and c are integers to be found.' % (Ls, Ls),
             [['M1', 'parts with u = (ln x)^2, dv/dx = 1: x(ln x)^2 - int 2 ln x dx'],
              ['A1', 'x(ln x)^2 - int 2 ln x dx'],
              ['dM1', 'parts again (dependent on the first M1): int ln x dx = x ln x - x'],
              ['A1', 'x(ln x)^2 - 2x ln x + 2x'],
              ['A1', 'limits with ln %d = %d ln %d%s: %d(%s)^2 %s %d %s %s %d' % (b_, pb, base, (' and ln %d = %d ln %d' % (a_, pa, base)) if pa != 1 else '', cA, Ls, '-' if cB < 0 else '+', abs(cB), Ls, '-' if cC < 0 else '+', abs(cC))]])]
        out.append(item(MIXED, 1950, q, parts=parts, source='2021 Nov P1 Q11', diagram=Fg.svg(), tpl='mk184_trap_parts',
                        expl='Part (a) is a B trapezium estimate (also 1.9.3); part (b) is the A* part: parts twice, and (ln x)^2 is not 2 ln x. Codes follow the real Nov 2021 P1 scheme.'))
    return out


# ---------------------------------------------------------------- 2018 P2 Q13: normal to k x ln x and an area, 10 marks, figure
def f_2018p2q13():
    out = []
    for k_, s_ in [(1, 2), (2, 1), (Q_(1, 2), 1), (3, 1)]:
        k_ = Q_(k_)
        Px = exp(s_); Py = k_ * s_ * exp(s_)
        g = k_ * (s_ + 1)
        X = simplify(Px + g * Py)
        area = simplify(integrate(k_ * x * log(x), (x, 1, Px)) + Q_(1, 2) * (X - Px) * Py)
        e2 = exp(2 * s_)
        A_ = simplify(area.coeff(e2)); B_ = simplify(area - A_ * e2)
        assert A_.is_Rational and B_.is_Rational
        cs = '' if k_ == 1 else (fr(k_) if k_.q == 1 else '(%s)' % fr(k_))
        eq = 'y = %sx ln x' % cs
        ex = 'e' if s_ == 1 else 'e^%d' % s_
        rex = lambda r: (('' if r == 1 else str(r.p)) + ex) if r.q == 1 else ('%s%s/%d' % ('' if r.p == 1 else r.p, ex, r.q))
        Pys = rex(Q_(k_ * s_))
        f = lambda xv: float(k_) * xv * math.log(xv) if xv > 0 else 0.0
        Xf, Pxf, Pyf = float(X), float(Px), float(Py)
        Fg = svgfig.Frame(-0.05 * Xf, Xf * 1.08, -0.25 * Pyf, Pyf * 1.35)
        poly = [(1.0, 0.0)] + [(1 + (Pxf - 1) * i / 100, f(1 + (Pxf - 1) * i / 100)) for i in range(101)] + [(Xf, 0.0)]
        Fg.shade(poly); Fg.axes(); Fg.curve(f, 0.02, min(Xf * 0.62, Pxf * 1.5))
        Fg.line(Pxf - 0.18 * (Xf - Pxf), Pyf + 0.18 * Pyf, Xf + 0.04 * (Xf - Pxf), -0.04 * Pyf)
        Fg.dot(Pxf, Pyf); Fg.label(Pxf, Pyf, 'P(%s, %s)' % (ex, Pys), dx=4, dy=-10, anchor='start')
        Fg.label((1 + Pxf) / 2 + 0.25 * (Xf - Pxf), Pyf * 0.25, 'R'); Fg.label(Pxf * 1.45, f(Pxf * 1.45) * 1.05 if Pxf * 1.45 < Xf * 0.62 else Pyf * 1.25, 'C')
        Fg.label(Xf - 0.12 * (Xf - Pxf), Pyf * 0.3, 'l')
        q = ('Figure 1 shows a sketch of part of the curve C with equation %s, x > 0\nThe line l is the normal to C at the point P(%s, %s)\n'
             'The region R, shown shaded in Figure 1, is bounded by the curve C, the line l and the x-axis.\n'
             'Show that the exact area of R is Ae^%d + B where A and B are rational numbers to be found.') % (eq, ex, Pys, 2 * s_)
        dydx = ('%s(ln x + 1)' % cs if k_ != 1 else 'ln x + 1') if k_.q == 1 else '%s(ln x + 1)' % cs
        Xs = rex(Q_(simplify(X / Px)))
        Iv = simplify(integrate(k_ * x * log(x), (x, 1, Px))); TA = simplify(area - Iv)
        sch = [['M1', 'dy/dx = %s' % dydx],
               ['A1', 'gradient at P = %s, so the normal has gradient %s' % (fr(g), fr(-1 / g))],
               ['M1', 'normal: y - %s = %s(x - %s) meets y = 0 at x = %s' % (Pys, '-' if g == 1 else '-(%s)' % fr(1 / g), ex, Xs)],
               ['M1', 'splits R: the area under C from x = 1 to x = %s plus a triangle' % ex],
               ['M1', 'parts: int x ln x dx = (x^2/2) ln x - int x/2 dx'],
               ['A1', '%s' % (('(x^2/2) ln x - x^2/4') if k_ == 1 else co(k_, '((x^2/2) ln x - x^2/4)'))],
               ['dM1', 'limits %s and 1: area under C = %s' % (ex, poly_txt([(simplify(Iv.coeff(e2)), 'e^%d' % (2 * s_)), (simplify(Iv - Iv.coeff(e2) * e2), '')]))],
               ['M1', 'triangle = (1/2)(%s - %s)(%s) = %s' % (Xs, ex, Pys, co(simplify(TA / e2), 'e^%d' % (2 * s_)))],
               ['dM1', 'adds the two parts'],
               ['A1', 'A = %s, B = %s cso' % (fr(A_), fr(B_))]]
        out.append(item(PARTS, 1980, q, scheme=sch, source='2018 P2 Q13', diagram=Fg.svg(), tpl='mk184_normal_area',
                        expl='Ten marks with no structure: find the normal, split R into the area under C (by parts) and a triangle. Scheme modelled on the real 2018 P2 one.'))
    return out


# ---------------------------------------------------------------- 2023 P2 Q13: binomial estimate, then exact by substitution
def f_2023p2q13():
    out = []
    for c_, k_, p_, q_ in [(2, 4, Q_(1, 10), Q_(3, 10)), (5, 10, Q_(1, 5), Q_(1, 2)), (2, 3, Q_(1, 5), Q_(2, 5)), (4, 12, Q_(1, 10), Q_(2, 5)), (5, 5, Q_(1, 2), Q_(1))]:
        t0, t1, t2 = Q_(1, c_ ** 2), Q_(-2, c_ ** 3), Q_(3, c_ ** 4)
        assert expand(series((c_ + x) ** -2, x, 0, 3).removeO() - (t0 + t1 * x + t2 * x ** 2)) == 0
        g = expand(k_ * x * (t0 + t1 * x + t2 * x ** 2))
        est = integrate(g, (x, p_, q_))
        exact = simplify(integrate(k_ * x / (c_ + x) ** 2, (x, p_, q_)))
        aL = k_; bL = Q_(c_ + q_) / Q_(c_ + p_)
        cc = simplify(exact - aL * log(bL))
        assert cc.is_Rational and abs(N(aL * log(bL) + cc - exact)) < 1e-12
        f4 = '%.4g' % float(est)
        lim = lambda v: str(float(v)).rstrip('0').rstrip('.') if v.q != 1 else str(v)
        fx = '%dx/(%d + x)^2' % (k_, c_)
        gt = [fr(k_ * t0), fr(k_ * t1), fr(k_ * t2)]
        parts = [
            ('Find the first three terms, in ascending powers of x, of the binomial expansion of\n(%d + x)^-2\nwriting each term in simplest form.' % c_,
             [['M1', '(%d + x)^-2 = %d^-2(1 + x/%d)^-2' % (c_, c_, c_)],
              ['M1', '1 + (-2)(x/%d) + ((-2)(-3)/2)(x/%d)^2' % (c_, c_)],
              ['A1', 'two terms correct: %s' % poly_txt([(t0, ''), (t1, 'x')])],
              ['A1', poly_txt([(t0, ''), (t1, 'x'), (t2, 'x^2')])]]),
            ('Using the answer to part (a) and using algebraic integration, estimate the value of\nint_%s^%s %s dx\ngiving your answer to 4 significant figures.' % (lim(p_), lim(q_), fx),
             [['M1', 'multiplies by %dx: %s' % (k_, poly_txt([(k_ * t0, 'x'), (k_ * t1, 'x^2'), (k_ * t2, 'x^3')]))],
              ['A1', 'integrates: [%s]' % poly_txt([(k_ * t0 / 2, 'x^2'), (k_ * t1 / 3, 'x^3'), (k_ * t2 / 4, 'x^4')])],
              ['dM1', 'applies the limits %s and %s' % (lim(q_), lim(p_))],
              ['A1', f4]]),
            ('Find, using algebraic integration, the exact value of\nint_%s^%s %s dx\ngiving your answer in the form a ln b + c, where a, b and c are constants to be found.' % (lim(p_), lim(q_), fx),
             [['M1', 'u = %d + x, so the integral becomes int %d(u - %d)/u^2 du (or writes %dx = %d(%d + x) - %d)' % (c_, k_, c_, k_, k_, c_, k_ * c_)],
              ['M1', 'int (%d/u - %d/u^2) du' % (k_, k_ * c_)],
              ['A1', '%d ln u + %d/u' % (k_, k_ * c_)],
              ['ddM1', 'limits %s and %s (or %s and %s in x)' % (fr(c_ + q_), fr(c_ + p_), lim(q_), lim(p_))],
              ['A1', '%d ln(%s) %s %s (oe)' % (k_, fr(bL), '-' if cc < 0 else '+', fr(abs(cc)))]])]
        out.append(item(MIXED, 1950, NC.strip(), parts=parts, source='2023 P2 Q13', tpl='mk184_binom_exact',
                        expl='A binomial estimate, then the exact value by substitution: the two should be close (%s and %.5f). Codes follow the real 2023 P2 scheme. Also uses 1.4.6.' % (f4, float(exact))))
    return out


# ---------------------------------------------------------------- 2025 P1 Q13: show int x/(px + q)^3 dx = fraction
def f_2025p1q13():
    out = []
    for p_, q_, b_ in [(3, 1, 1), (2, 1, 4), (1, 2, 2), (2, 3, 3), (4, 1, 2)]:
        val = integrate(x / (p_ * x + q_) ** 3, (x, 0, b_))
        assert val.is_Rational
        lin = '%dx + %d' % (p_, q_) if p_ != 1 else 'x + %d' % q_
        hi = p_ * b_ + q_
        q = NC2 + 'Show that\nint_0^%d x/(%s)^3 dx = %s' % (b_, lin, fr(val))
        cu = Q_(1, p_ ** 2)
        sch = [['M1', 'chooses a method: u = %s, so x = (u - %d)/%d and dx = du/%d (or writes x as (1/%d)(%s) - %d/%d)' % (lin, q_, p_, p_, p_, lin, q_, p_) if p_ != 1 else 'chooses a method: u = %s, x = u - %d, dx = du' % (lin, q_)],
               ['A1', 'int_%d^%d %s(u - %d)/u^3 du = %s int (%s) du' % (q_, hi, pfr(cu), q_, pfr(cu), poly_txt([(1, 'u^-2'), (-q_, 'u^-3')]))],
               ['dM1', 'integrates the powers: %s(%s)' % (pfr(cu), poly_txt([(-1, 'u^-1'), (Q_(q_, 2), 'u^-2')]))],
               ['A1', 'correct with the limits %d and %d' % (hi, q_)],
               ['A1*', '%s cso' % fr(val)]]
        out.append(item(SUB, 1780, q, scheme=sch, source='2025 P1 Q13', tpl='mk184_rational_show',
                        expl='No method is given; a linear substitution (or splitting the numerator) leaves powers of u. Scheme modelled on the real pattern (no official 2025 P1 scheme held).'))
    return out


# ---------------------------------------------------------------- 2025 P1 Q16: area with a given trig substitution, figure
def f_2025p1q16():
    out = []
    for kind, a_, x1, x2, u1, u2, x1s, x2s in [
            ('cosec', 3, Q_(3, 2), 3 * sqrt(3) / 2, pi / 6, pi / 3, '3/2', '(3 sqrt(3))/2'),
            ('cosec', 2, sqrt(2), sqrt(3), pi / 4, pi / 3, 'sqrt(2)', 'sqrt(3)'),
            ('cosec', 4, 2, 2 * sqrt(3), pi / 6, pi / 3, '2', '2 sqrt(3)'),
            ('sec', 2, 0, sqrt(3), 0, pi / 3, '0', 'sqrt(3)'),
            ('sec', 3, 0, Q_(3, 2), 0, pi / 6, '0', '3/2'),
            ('sec', 4, 2, 2 * sqrt(2), pi / 6, pi / 4, '2', '2 sqrt(2)')]:
        if kind == 'cosec':
            f = 1 / (x ** 2 * sqrt(a_ ** 2 - x ** 2)); eq = 'y = 1/(x^2 sqrt(%d - x^2))' % (a_ * a_)
            val = Q_(1, a_ ** 2) * (cot(u1) - cot(u2)); prim = '-cot u'
        else:
            f = 1 / (a_ ** 2 - x ** 2) ** Q_(3, 2); eq = 'y = 1/(%d - x^2)^(3/2)' % (a_ * a_)
            val = Q_(1, a_ ** 2) * (tan(u2) - tan(u1)); prim = 'tan u'
        val = nsimplify(simplify(val))
        assert abs(N(integrate(f, (x, x1, x2)) - val)) < 1e-9
        fn = (lambda xv, a=a_: 1 / (xv * xv * math.sqrt(a * a - xv * xv))) if kind == 'cosec' else (lambda xv, a=a_: (a * a - xv * xv) ** -1.5)
        x1f, x2f = float(x1), float(x2)
        ytop = fn(x2f) * 1.6 if kind == 'sec' else fn(x1f) * 1.25
        Fg = svgfig.Frame(-0.08 * a_, a_ * 1.15, -0.06 * ytop, ytop)
        Fg.shade_under(lambda v: min(fn(v), ytop), x1f, x2f); Fg.axes()
        lo_draw = 0.02 if kind == 'sec' else a_ * 0.18
        Fg.curve(lambda v: fn(v) if v > 0 or kind == 'sec' else float('nan'), lo_draw if kind == 'cosec' else -0.06 * a_, a_ * 0.999)
        Fg.vline(a_, 0, ytop, dashed=True)
        if x1f > 0: Fg.vline(x1f, 0, min(fn(x1f), ytop)); Fg.tick(x1f, x1s.replace('sqrt(3)', '√3').replace('sqrt(2)', '√2').replace('(3 √3)/2', '3√3/2'))
        Fg.vline(x2f, 0, min(fn(x2f), ytop)); Fg.tick(x2f, x2s.replace('sqrt(3)', '√3').replace('sqrt(2)', '√2').replace('(3 √3)/2', '3√3/2'))
        Fg.label((x1f + x2f) / 2, min(fn((x1f + x2f) / 2), ytop) * 0.35, 'R'); Fg.label(a_ * 0.9, ytop * 0.92, 'C')
        dom = '0 < x < %d' % a_ if kind == 'cosec' else '-%d < x < %d' % (a_, a_)
        bound = ('the line with equation x = %s, the x-axis and the line with equation x = %s' % (x1s, x2s)) if x1f > 0 else ('the y-axis, the x-axis and the line with equation x = %s' % x2s)
        q = 'Figure 1 shows a sketch of the curve C with equation\n%s, %s\nThe region R, shown shaded in Figure 1, is bounded by C, %s' % (eq, dom, bound)
        fn_u = 'cosec^2 u' if kind == 'cosec' else 'sec^2 u'
        k_ = Q_(1, a_ ** 2)
        vq = nsimplify(val); vs = fr(vq) if vq.is_Rational else None
        if vs is None:
            num_, den_ = vq.as_numer_denom(); vs = '(%s)/%s' % (str(num_).replace('*', ' ').replace('sqrt(', 'sqrt('), den_)
            if num_.is_Mul and len(num_.args) == 2 or num_.is_Pow: vs = '%s/%s' % (str(num_).replace('*', ' '), den_)
            vs = vs.replace('(sqrt(3))', 'sqrt(3)')
        parts = [
            ('Use the substitution x = %d sin u to show that the area of R is given by\nint_a^b k %s du\nwhere a, b and k are constants to be found.' % (a_, fn_u),
             [['B1', 'dx = %d cos u du' % a_],
              ['M1', 'substitutes fully: %s' % (('%d cos u/(%d sin^2 u sqrt(%d - %d sin^2 u))' % (a_, a_ * a_, a_ * a_, a_ * a_)) if kind == 'cosec' else '%d cos u/(%d - %d sin^2 u)^(3/2)' % (a_, a_ * a_, a_ * a_))],
              ['dM1', 'uses 1 - sin^2 u = cos^2 u and simplifies to (1/%d) %s' % (a_ * a_, fn_u)],
              ['A1', 'k = %s, a = %s, b = %s' % (fr(k_), str(u1).replace('pi', 'pi'), str(u2).replace('pi', 'pi'))]]),
            ('Hence, using algebraic integration, find the exact area of R.\nGive your answer in simplest form.',
             [['M1', 'int %s du = %s' % (fn_u, prim)],
              ['dM1', 'applies the limits %s and %s' % (str(u2), str(u1))],
              ['A1', '%s cao' % vs]])]
        out.append(item(SUB, 1950, q, parts=parts, source='2025 P1 Q16', diagram=Fg.svg(), tpl='mk184_trig_area',
                        expl='x = %d sin u turns the root into %d cos u; the limits become exact angles. Scheme modelled on the real pattern (no official 2025 P1 scheme held).' % (a_, a_)))
    return out


# ---------------------------------------------------------------- 2025 P2 Q15: stationary point, x = k tan theta, area, figure
def f_2025p2q15():
    out = []
    for k_ in [2, 3, 4]:
        f = (k_ ** 2 - x ** 2) / (k_ ** 2 + x ** 2) ** 2
        crit = solve(diff(f, x), x)
        xs = sorted([c for c in [sqrt(3) * k_, -sqrt(3) * k_]])
        assert all(simplify(diff(f, x).subs(x, c)) == 0 for c in xs)
        Py = simplify(f.subs(x, -sqrt(3) * k_))
        area = simplify(integrate(f, (x, -k_, k_)))
        assert area == Q_(1, k_) and Py == Q_(-1, 8 * k_ ** 2)
        fn = lambda xv, k=k_: (k * k - xv * xv) / (k * k + xv * xv) ** 2
        top = fn(0)
        Fg = svgfig.Frame(-3.2 * k_, 3.2 * k_, -0.5 * top, top * 1.2)
        Fg.shade_under(fn, -k_, k_); Fg.axes(); Fg.curve(fn, -3.1 * k_, 3.1 * k_)
        Fg.tick(-k_, '-%d' % k_); Fg.tick(k_, str(k_)); Fg.label(0.3 * k_, top * 0.35, 'R')
        Fg.dot(-sqrt(3) * k_ * 1.0, float(Py)); Fg.dot(sqrt(3) * k_ * 1.0, float(Py))
        Fg.label(float(-sqrt(3) * k_), float(Py), 'P', dy=16); Fg.label(float(sqrt(3) * k_), float(Py), 'Q', dy=16)
        q = NC2 + ('Figure 1 shows a sketch of part of the curve with equation y = f(x), where\nf(x) = (%d - x^2)/(%d + x^2)^2\nThe curve\n- intersects the x-axis at -%d and %d\n- has minimum turning points at P and Q\nas shown in Figure 1.') % (k_ * k_, k_ * k_, k_, k_)
        num_ = '-2x(%d + x^2) - 4x(%d - x^2)' % (k_ * k_, k_ * k_)
        parts = [
            ('Use calculus to find the exact coordinates of P.',
             [['M1', 'quotient rule: f\'(x) = (-2x(%d + x^2)^2 - (%d - x^2) x 2(%d + x^2) x 2x)/(%d + x^2)^4' % (k_ * k_, k_ * k_, k_ * k_, k_ * k_)],
              ['A1', 'f\'(x) = (%s)/(%d + x^2)^3 = 2x(x^2 - %d)/(%d + x^2)^3' % (num_, k_ * k_, 3 * k_ * k_, k_ * k_)],
              ['dM1', 'sets f\'(x) = 0: x^2 = %d' % (3 * k_ * k_)],
              ['ddM1', 'chooses x = -%d sqrt(3) for P and finds y' % k_],
              ['A1', 'P(-%s, -1/%d)' % (('%d sqrt(3)' % k_), 8 * k_ * k_)]]),
            ('Using the substitution x = %d tan theta show that\nint_-%d^%d f(x) dx = int_alpha^beta %s cos 2theta dtheta\nwhere alpha and beta are constants to be found.' % (k_, k_, k_, '(1/%d)' % k_),
             [['B1', 'alpha = -pi/4 and beta = pi/4'],
              ['B1', 'dx = %d sec^2 theta dtheta' % k_],
              ['M1', 'substitutes: (%d - %d tan^2 theta)/(%d sec^2 theta)^2 x %d sec^2 theta' % (k_ * k_, k_ * k_, k_ * k_, k_)],
              ['dM1', 'uses 1 + tan^2 theta = sec^2 theta and cos^2 theta - sin^2 theta = cos 2theta: (1/%d)(cos^2 theta - sin^2 theta)' % k_],
              ['A1*', 'int_(-pi/4)^(pi/4) (1/%d) cos 2theta dtheta cso' % k_]]),
            ('The finite region R, shown shaded in Figure 1, is bounded by the x-axis and the curve.\nUse algebraic integration to find the area of R.',
             [['M1', 'int cos 2theta dtheta = (1/2) sin 2theta'],
              ['dM1', 'applies the limits pi/4 and -pi/4: (1/%d) x (1/2)(1 - (-1))' % k_],
              ['A1', '1/%d' % k_]])]
        out.append(item(MIXED, 1980, q, parts=parts, source='2025 P2 Q15', diagram=Fg.svg(), tpl='mk184_tan_area',
                        expl='A quotient rule stationary point, then x = %d tan theta reduces the integral to (1/%d) cos 2theta. Codes follow the real 2025 P2 scheme. Also uses 1.7.3.' % (k_, k_)))
    return out


FAMILIES = [f_2018p1q13, f_2021p2q12, f_2020p1q10, f_2024p1q13, f_2024p2q11, f_2022p1q12, f_2021p1q11, f_2018p2q13,
            f_2023p2q13, f_2025p1q13, f_2025p1q16, f_2025p2q15]


TPL_RATE = {'mk184_sub_show': 1950, 'mk184_sub_div': 1920, 'mk184_sub_pf': 1960, 'mk184_trig_pi': 2000, 'mk184_parts_area': 1800,
            'mk184_parts_ln': 1750, 'mk184_trap_parts': 1950, 'mk184_normal_area': 1980, 'mk184_binom_exact': 1950,
            'mk184_rational_show': 1780, 'mk184_trig_area': 1950, 'mk184_tan_area': 1980}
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
