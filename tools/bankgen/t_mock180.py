"""Maths mock bank: 1.8.0 Fundamental theorem (23 Dec 2026).
No real 9MA0 question in docs/papers/ is tagged 1.8.0 (docs/pure-guide-evidence.md), and the "curve from f'(x)" shape of
spec 8.1 already lives in 1.8.1. So this topic is spec 8.1 fill: "know and use the Fundamental Theorem of Calculus",
integration as the reverse of differentiation, in the Edexcel "(a) differentiate ... (b) hence find / hence show"
layout (the "hence" style of 2018 P1 Q13, 2019 P2 Q14(a) and 2025 P1 Q16):
- chain rule backwards: y = (ax^n + b)^m, √(ax^2 + b), ln(ax^n + b), then hence an indefinite or exact definite integral
  with a different coefficient;
- product rule backwards: x e^(kx), x ln x, x^2 ln x, x sin kx, x cos kx, then hence the integral of the leftover term;
- trig: ln(sec kx), sin^n x, tan^n x, e^(sin x), ln(a + b sin x), then hence an exact definite integral.
The topic tops out at A (grades.js TOPIC_CAP), so nothing here is rated A*. Every answer is written as text, parsed back
with SymPy, and differentiated (indefinite) or integrated exactly (definite) to check it."""
import re
from sympy import symbols, Rational, diff, integrate, simplify, exp, log, sin, cos, tan, sec, sqrt, pi, E, nsimplify
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor
from core import Q, text_key

T = '1.8.0 Fundamental theorem'
REV, DEF = 'Integration as reverse differentiation', 'Exact definite integrals'
RATE = {}
x = symbols('x')
TR = standard_transformations + (implicit_multiplication_application, convert_xor)


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_): return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def ptxt(s):
    """exam text -> sympy, to check what the question and scheme actually say"""
    s = re.sub(r'\s*\+ c$', '', s.strip()).replace('√(', ' sqrt(').replace('π', 'pi').replace('ln', 'log')
    s = re.sub(r'√(\w+)', r' sqrt(\1)', s)
    s = s.replace('e^', ' E^')
    s = re.sub(r'(?<![a-zA-Z])e(?![a-zA-Z])', 'E', s)
    s = re.sub(r'\b(sin|cos|tan|sec)\^(\d+) (\d*x)', r'\1(\3)^\2', s)
    s = re.sub(r'\b(sin|cos|tan|sec) (\d*x)', r' \1(\2)', s)
    return parse_expr(s, transformations=TR, local_dict={'E': E, 'pi': pi, 'x': x})


def same(a, b):
    d = simplify(a - b)
    if d == 0: return True
    for xv in (0.3, 0.7, 1.1, 1.9):
        try:
            if abs(complex(d.subs(x, xv).evalf())) > 1e-9: return False
        except TypeError: return False
    return True


def check_anti(ans_txt, integrand_txt):
    F, f = ptxt(ans_txt), ptxt(integrand_txt)
    assert same(diff(F, x), f), (ans_txt, integrand_txt, diff(F, x), f)


def check_def(val_txt, integrand_txt, a, b):
    f = ptxt(integrand_txt)
    v = integrate(f, (x, ptxt(a), ptxt(b)))
    assert abs(complex((v - ptxt(val_txt)).evalf())) < 1e-9, (val_txt, integrand_txt, a, b, v)


def fr(v):
    v = Rational(v)
    return str(v.p) if v.q == 1 else '%d/%d' % (v.p, v.q)


def cfx(v):
    """coefficient in front of a bracket or function: '', '3', '(1/12)', '-'"""
    v = Rational(v)
    if v == 1: return ''
    if v == -1: return '-'
    if v.q == 1: return str(v.p)
    return ('-' if v < 0 else '') + '(%d/%d)' % (abs(v.p), v.q)


def lnval(k_, rat):
    """k ln(p/q) with a perfect power pulled out: (3/2) ln 9 -> 3 ln 3"""
    from fractions import Fraction
    p_, q_ = rat.numerator, rat.denominator
    best = (1, p_, q_)
    for m_ in range(6, 1, -1):
        rp, rq = round(p_ ** (1 / m_)), round(q_ ** (1 / m_))
        if rp ** m_ == p_ and rq ** m_ == q_: best = (m_, rp, rq); break
    m_, p_, q_ = best
    kk = Rational(k_) * m_
    arg = str(p_) if q_ == 1 else '(%d/%d)' % (p_, q_)
    lead = '' if kk == 1 else (str(kk.p) + ' ' if kk.q == 1 else '(%d/%d) ' % (kk.p, kk.q))
    return '%sln %s' % (lead, arg) if q_ == 1 else '%sln%s' % (lead, arg)


def poly(a, nn, b):
    """a x^n + b as text"""
    t = ('' if a == 1 else str(a)) + 'x' + ('^%d' % nn if nn > 1 else '')
    return t + (' + %d' % b if b > 0 else ' - %d' % -b)


# ---------------------------------------------------------------- chain rule backwards
def f_chain():
    out = []
    jobs = [(2, 2, 5, 4, 3), (3, 2, 1, 5, 6), (1, 3, 4, 3, 2), (2, 3, -1, 4, 5), (4, 2, 3, 3, 10), (1, 2, 9, 5, 4), (5, 2, -2, 3, 1), (2, 2, 1, 6, 9)]
    for a, nn, b, mm, c in jobs:
        inner = poly(a, nn, b)
        dy = a * mm * nn
        xp = 'x' if nn == 2 else 'x^%d' % (nn - 1)
        ycoef = '%d%s(%s)^%d' % (dy, xp, inner, mm - 1)
        integrand = '%s%s(%s)^%d' % ('' if c == 1 else c, xp, inner, mm - 1)
        k_ = Rational(c, dy)
        ans = '%s(%s)^%d + c' % (cfx(k_), inner, mm)
        check_anti(ans, integrand)
        assert same(diff(ptxt('(%s)^%d' % (inner, mm)), x), ptxt(ycoef))
        parts = [('Given that y = (%s)^%d, find dy/dx.' % (inner, mm), [['M1', 'chain rule: dy/dx = %d(%s)^%d × %d%s' % (mm, inner, mm - 1, a * nn, xp)], ['A1', 'dy/dx = %s' % ycoef]]),
                 ('Hence find\n∫ %s dx' % integrand, [['M1', 'uses the answer to (a): ∫ %s dx = %s(%s)^%d' % (integrand, cfx(k_) or '1 × ', inner, mm)], ['A1', ans]])]
        out.append(item(REV, 1620, 'In this question you must show all stages of your working.', parts=parts, source='Spec 8.1 (integration as the reverse of differentiation; "hence" layout of 2025 P1 Q16)', tpl='mk180_chain',
                        expl='Differentiating (%s)^%d gives %s. The integrand is %s of that, so the integral is %s.' % (inner, mm, ycoef, fr(k_), ans)))
    # square roots, definite and exact
    for a, b, c, lo, hi in [(1, 9, 3, 0, 4), (2, 1, 4, 0, 2), (1, 16, 5, 0, 3), (3, 1, 6, 1, 5), (1, 5, 2, 2, 4), (4, 9, 8, 0, 2), (1, 7, 3, 3, 9)]:
        inner = poly(a, 2, b)
        val = Rational(c, a) * (sqrt(a * hi * hi + b) - sqrt(a * lo * lo + b))
        val = nsimplify(val)
        if not val.is_Rational: continue
        integrand = '%sx/√(%s)' % ('' if c == 1 else c, inner)
        check_def(fr(val), integrand, str(lo), str(hi))
        parts = [('Given that y = √(%s), show that\ndy/dx = %sx/√(%s)' % (inner, '' if a == 1 else a, inner),
                  [['M1', 'dy/dx = (1/2)(%s)^(-1/2) × %dx' % (inner, 2 * a)], ['A1*', 'dy/dx = %sx/√(%s)' % ('' if a == 1 else a, inner)]]),
                 ('Hence find the exact value of\n∫_(%d)^(%d) %s dx' % (lo, hi, integrand),
                  [['M1', '∫ %s dx = %s√(%s)' % (integrand, cfx(Rational(c, a)) or '', inner)], ['dM1', 'substitutes the limits: %s(√%d - √%d)' % (cfx(Rational(c, a)) or '', a * hi * hi + b, a * lo * lo + b)], ['A1', fr(val)]])]
        out.append(item(DEF, 1660, 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.', parts=parts,
                        source='Spec 8.1 (integration as the reverse of differentiation; "hence" layout of 2025 P1 Q16)', tpl='mk180_root',
                        expl='Since d/dx √(%s) = %sx/√(%s), an antiderivative of %s is %s√(%s). Between %d and %d that is %s.' % (inner, '' if a == 1 else a, inner, integrand, cfx(Rational(c, a)) or '', inner, lo, hi, fr(val))))
    # logarithms
    for a, nn, b, c, lo, hi in [(1, 2, 1, 4, 0, 3), (2, 2, 1, 6, 0, 2), (1, 3, 1, 3, 0, 2), (1, 2, 4, 5, 0, 2), (3, 2, 1, 9, 1, 3), (1, 3, 8, 6, 0, 1)]:
        inner = poly(a, nn, b)
        xp = 'x' if nn == 2 else 'x^%d' % (nn - 1)
        dy = a * nn
        k_ = Rational(c, dy)
        top, bot = a * hi ** nn + b, a * lo ** nn + b
        integrand = '%s%s/(%s)' % ('' if c == 1 else c, xp, inner)
        from fractions import Fraction
        rat = Fraction(top, bot)
        arg = str(rat.numerator) if rat.denominator == 1 else '%d/%d' % (rat.numerator, rat.denominator)
        val = lnval(k_, rat)
        check_def(val, integrand, str(lo), str(hi))
        parts = [('Given that y = ln(%s), find dy/dx.' % inner, [['M1', 'dy/dx = (1/(%s)) × %d%s' % (inner, dy, xp)], ['A1', 'dy/dx = %d%s/(%s)' % (dy, xp, inner)]]),
                 ('Hence show that\n∫_(%d)^(%d) %s dx = %s' % (lo, hi, integrand, val),
                  [['M1', '∫ %s dx = %sln(%s)' % (integrand, cfx(k_) + ' ' if cfx(k_) else '', inner)], ['dM1', 'substitutes the limits: %s(ln %d - ln %d)' % (cfx(k_) or '', top, bot)], ['A1*', val]])]
        out.append(item(DEF, 1680, 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.', parts=parts,
                        source='Spec 8.1 (integration as the reverse of differentiation; "hence show" layout of 2018 P1 Q13)', tpl='mk180_ln',
                        expl='d/dx ln(%s) = %d%s/(%s), so the integrand is %s times that. Between the limits: %s(ln %d - ln %d) = %s.' % (inner, dy, xp, inner, fr(k_), cfx(k_), top, bot, val)))
    return out


# ---------------------------------------------------------------- product rule backwards
def f_product():
    out = []
    # x e^(kx): d/dx = e^(kx) + kxe^(kx); hence ∫ xe^(kx) dx
    for kk in (2, 3, 4, 5, Rational(1, 2), Rational(1, 3)):
        kk = Rational(kk)
        ks = fr(kk)
        ek = 'e^(%sx)' % ks if kk != 1 else 'e^x'
        ek = ek.replace('e^(1/2x)', 'e^(x/2)').replace('e^(1/3x)', 'e^(x/3)')
        kx = ('%sx' % ks) if kk.q == 1 else ('(%s)x' % ks)
        dtxt = '%s + %s%s' % (ek, kx, ek)
        ans = '%sx%s - %s%s + c' % (cfx(1 / kk), ek, cfx(1 / kk ** 2) or '', ek)
        check_anti(ans, 'x' + ek)
        assert same(diff(ptxt('x' + ek), x), ptxt(dtxt))
        parts = [('Find d/dx (x%s).' % ek, [['M1', 'product rule: %s + x × %s%s' % (ek, ks if kk.q == 1 else '(%s)' % ks, ek)], ['A1', dtxt]]),
                 ('Hence find\n∫ x%s dx' % ek, [['M1', 'rearranges: x%s = %s(d/dx(x%s) - %s)' % (ek, cfx(1 / kk) or '', ek, ek)], ['M1', 'integrates: %sx%s - %s∫ %s dx' % (cfx(1 / kk), ek, cfx(1 / kk), ek)], ['A1', ans]])]
        out.append(item(REV, 1720, 'In this question you must show all stages of your working.', parts=parts, source='Spec 8.1 (integration as the reverse of differentiation; "hence" layout of 2025 P1 Q16)', tpl='mk180_prod',
                        expl='d/dx(x%s) = %s, so integrating both sides: x%s = ∫ %s dx + %s∫ x%s dx. Rearranging gives ∫ x%s dx = %s.' % (ek, dtxt, ek, ek, kx.replace('x', ''), ek, ek, ans)))
    # x ln x and x^2 ln x
    for pw, a, lo_hi in [(1, None, ('1', 'e')), (1, None, ('1', 'e^2')), (2, None, ('1', 'e')), (2, None, ('1', 'e^2')), (3, None, ('1', 'e'))]:
        F = 'x%s ln x' % ('' if pw == 1 else '^%d' % pw)
        if pw == 1:
            dtxt = 'ln x + 1'; integrand = 'ln x'; ans = 'x ln x - x + c'
        else:
            dtxt = '%sx%s ln x + x%s' % (pw, '' if pw == 2 else '^%d' % (pw - 1), '' if pw == 2 else '^%d' % (pw - 1))
            integrand = 'x%s ln x' % ('' if pw == 2 else '^%d' % (pw - 1))
            ans = '(1/%d)x^%d ln x - (1/%d)x^%d + c' % (pw, pw, pw * pw, pw)
        assert same(diff(ptxt(F), x), ptxt(dtxt))
        check_anti(ans, integrand)
        lo, hi = lo_hi
        v = integrate(ptxt(integrand), (x, ptxt(lo), ptxt(hi)))
        v = simplify(v)
        vt = str(v).replace('exp(', 'e^(').replace('**', '^').replace('*', '')
        vt = re.sub(r'E\^?', 'e', vt)
        vt = vt.replace('e(', 'e^(')
        # tidy forms like 2e^2/9 + 1/9
        vt = nice(v)
        check_def(vt, integrand, lo, hi)
        parts = [('Find d/dx (%s).' % F, [['M1', 'product rule: %s' % ('ln x + x × (1/x)' if pw == 1 else '%sx%s ln x + x^%d × (1/x)' % (pw, '' if pw == 2 else '^%d' % (pw - 1), pw))], ['A1', dtxt]]),
                 ('Hence show that\n∫_(%s)^(%s) %s dx = %s' % (lo, hi, integrand, vt),
                  [['M1', 'rearranges and integrates: ∫ %s dx = %s' % (integrand, ans.replace(' + c', ''))], ['dM1', 'substitutes the limits %s and %s' % (hi, lo)], ['A1*', vt]])]
        out.append(item(DEF, 1740, 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.', parts=parts,
                        source='Spec 8.1 (integration as the reverse of differentiation; "hence show" layout of 2018 P1 Q13)', tpl='mk180_prodln',
                        expl='d/dx(%s) = %s, so %s. Between %s and %s this is %s.' % (F, dtxt, '∫ %s dx = %s' % (integrand, ans), lo, hi, vt)))
    # x sin kx, x cos kx
    for fn, kk, hi in [('sin', 1, 'π/2'), ('sin', 2, 'π/4'), ('cos', 1, 'π/2'), ('cos', 2, 'π/4'), ('sin', 3, 'π/6'), ('cos', 3, 'π/6'), ('sin', 1, 'π'), ('cos', 4, 'π/8')]:
        kx = '%sx' % ('' if kk == 1 else kk)
        F = 'x %s %s' % (fn, kx)
        if fn == 'sin':
            dtxt = 'sin %s + %sx cos %s' % (kx, '' if kk == 1 else kk, kx); integrand = 'x cos %s' % kx
            ans = '%sx sin %s + %scos %s + c' % (cfx(Rational(1, kk)), kx, cfx(Rational(1, kk * kk)), kx)
        else:
            dtxt = 'cos %s - %sx sin %s' % (kx, '' if kk == 1 else kk, kx); integrand = 'x sin %s' % kx
            ans = '-%sx cos %s + %ssin %s + c' % (cfx(Rational(1, kk)), kx, cfx(Rational(1, kk * kk)), kx)
        assert same(diff(ptxt(F), x), ptxt(dtxt)), (F, dtxt)
        check_anti(ans, integrand)
        v = simplify(integrate(ptxt(integrand), (x, 0, ptxt(hi))))
        vt = nice(v)
        check_def(vt, integrand, '0', hi)
        parts = [('Find d/dx (%s).' % F, [['M1', 'product rule'], ['A1', dtxt]]),
                 ('Hence find the exact value of\n∫_(0)^(%s) %s dx' % (hi, integrand),
                  [['M1', 'rearranges: ∫ %s dx = %s' % (integrand, ans.replace(' + c', ''))], ['dM1', 'substitutes the limits %s and 0' % hi], ['A1', vt]])]
        out.append(item(DEF, 1740, 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.', parts=parts,
                        source='Spec 8.1 (integration as the reverse of differentiation; "hence" layout of 2025 P1 Q16)', tpl='mk180_prodln',
                        expl='d/dx(%s) = %s. Integrating both sides and rearranging gives ∫ %s dx = %s, which between 0 and %s is %s.' % (F, dtxt, integrand, ans, hi, vt)))
    return out


def nice(v):
    """an exact sympy value -> exam text: 2e^2/9 + 1/9 -> (2e^2 + 1)/9, sqrt(3)/2, pi/4"""
    from sympy import together, fraction, Add, Mul, Pow, Integer
    v = simplify(v)
    num, den = fraction(together(v))
    s = str(num)
    s = s.replace('exp(', 'e^(').replace('**', '^').replace('*', '').replace('pi', 'π').replace('sqrt(', '√(')
    s = re.sub(r'\bE\^', 'e^', s)
    s = re.sub(r'\bE\b', 'e', s)
    s = re.sub(r'√\((\d+)\)', r'√\1', s)
    s = re.sub(r'\^\((\d)\)', r'^\1', s)
    m_ = re.fullmatch(r'-(\S+) \+ (\S+)', s)
    if m_: s = '%s - %s' % (m_.group(2), m_.group(1))
    m_ = re.fullmatch(r'(\d+) \+ (\S+)', s)
    if m_: s = '%s + %s' % (m_.group(2), m_.group(1))
    if den != 1:
        s = ('(%s)' % s if (' + ' in s or ' - ' in s) else s) + '/%s' % den
    return s


# ---------------------------------------------------------------- trig and exponential, exact definite integrals
def f_trig():
    out = []
    jobs = []
    # ln(sec kx) -> tan kx
    for kk, hi, val in [(1, 'π/3', 'ln 2'), (1, 'π/4', '(1/2) ln 2'), (2, 'π/6', '(1/2) ln 2'), (1, 'π/6', 'ln(2/√3)'), (3, 'π/9', '(1/3) ln 2'), (2, 'π/8', '(1/4) ln 2')]:
        kx = '%sx' % ('' if kk == 1 else kk)
        jobs.append(('Show that\nd/dx (ln(sec %s)) = %stan %s' % (kx, '' if kk == 1 else '%d ' % kk, kx),
                     [['M1', 'd/dx(sec %s) = %ssec %s tan %s' % (kx, '' if kk == 1 else kk, kx, kx)], ['A1*', '(1/sec %s) × %ssec %s tan %s = %stan %s' % (kx, '' if kk == 1 else kk, kx, kx, '' if kk == 1 else '%d ' % kk, kx)]],
                     'tan %s' % kx, '0', hi, val, 'ln(sec %s)' % kx, Rational(1, kk), 'mk180_trig'))
    # sin^n x cos x
    for nn, hi in [(3, 'π/2'), (4, 'π/2'), (2, 'π/6'), (5, 'π/2'), (3, 'π/6'), (2, 'π/2')]:
        v = simplify(integrate(sin(x) ** (nn - 1) * cos(x), (x, 0, ptxt(hi))))
        jobs.append(('Find d/dx (sin^%d x).' % nn,
                     [['M1', 'chain rule: %d sin^%d x × cos x' % (nn, nn - 1) if nn > 2 else 'chain rule: 2 sin x × cos x'], ['A1', '%d sin%s x cos x' % (nn, '^%d' % (nn - 1) if nn > 2 else '')]],
                     'sin%s x cos x' % ('^%d' % (nn - 1) if nn > 2 else ''), '0', hi, nice(v), 'sin^%d x' % nn, Rational(1, nn), 'mk180_trig'))
    # tan^n x sec^2 x
    for nn, hi in [(2, 'π/4'), (3, 'π/4'), (4, 'π/4'), (2, 'π/3'), (3, 'π/3')]:
        v = simplify(integrate(tan(x) ** (nn - 1) * sec(x) ** 2, (x, 0, ptxt(hi))))
        jobs.append(('Find d/dx (tan^%d x).' % nn,
                     [['M1', 'chain rule with d/dx(tan x) = sec^2 x'], ['A1', '%d tan%s x sec^2 x' % (nn, '^%d' % (nn - 1) if nn > 2 else '')]],
                     'tan%s x sec^2 x' % ('^%d' % (nn - 1) if nn > 2 else ''), '0', hi, nice(v), 'tan^%d x' % nn, Rational(1, nn), 'mk180_trig'))
    # e^(sin x), ln(a + b sin x)
    for c, hi in [(1, 'π/2'), (2, 'π/6'), (3, 'π/2')]:
        ev = 'e' if hi == 'π/2' else '√e'
        val = '%s%s - %d' % ('' if c == 1 else c, ev, c)
        jobs.append(('Find d/dx (e^(sin x)).', [['M1', 'chain rule'], ['A1', 'cos x e^(sin x)']],
                     '%scos x e^(sin x)' % ('' if c == 1 else '%d ' % c), '0', hi, val, 'e^(sin x)', Rational(c), 'mk180_trig'))
    for a, b, c, hi in [(1, 1, 2, 'π/2'), (3, 1, 1, 'π/2'), (2, 1, 3, 'π/6'), (1, 3, 6, 'π/2')]:
        from fractions import Fraction
        sv = Fraction(1) if hi == 'π/2' else Fraction(1, 2)
        val = lnval(Rational(c, b), (a + b * sv) / a)
        den = '%d + %ssin x' % (a, '' if b == 1 else '%d ' % b)
        jobs.append(('Find d/dx (ln(%s)).' % den, [['M1', 'chain rule: (1/(%s)) × %scos x' % (den, '' if b == 1 else '%d ' % b)], ['A1', '%scos x/(%s)' % ('' if b == 1 else '%d ' % b, den)]],
                     '%scos x/(%s)' % ('' if c == 1 else '%d ' % c, den), '0', hi, val, 'ln(%s)' % den, Rational(c, b), 'mk180_trig'))
    for qa, sa, integrand, lo, hi, val, F, k_, tpl in jobs:
        check_def(val, integrand, lo, hi)
        assert same(diff(ptxt(F), x) * k_, ptxt(integrand)), (F, integrand)
        parts = [(qa, sa), ('Hence find the exact value of\n∫_(%s)^(%s) %s dx' % (lo, hi, integrand),
                            [['M1', '∫ %s dx = %s%s' % (integrand, cfx(k_) + (' ' if cfx(k_) and not cfx(k_).endswith(')') else ''), F)], ['dM1', 'substitutes %s and %s' % (hi, lo)], ['A1', val]])]
        out.append(item(DEF, 1660, 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.', parts=parts,
                        source='Spec 8.1 (integration as the reverse of differentiation; "hence" layout of 2025 P1 Q16)', tpl=tpl,
                        expl='The derivative in (a) is a multiple of the integrand, so an antiderivative is %s%s. Between %s and %s this gives %s.' % (cfx(k_) + ' ' if cfx(k_) else '', F, lo, hi, val)))
    return out


def nice_ln(v):
    """c ln(p/q) as exam text"""
    from sympy import logcombine, expand_log
    v = logcombine(simplify(v), force=True)
    c, rest = v.as_coeff_Mul()
    arg = rest.args[0] if rest.func == log else None
    assert arg is not None, v
    a = str(arg).replace('/', '/')
    a = a if '/' not in a else '(%s)' % a
    lead = '' if c == 1 else (str(c) + ' ' if Rational(c).q == 1 else '(%s) ' % c)
    return '%sln %s' % (lead, a) if '(' not in a else '%sln%s' % (lead, a)


FAMILIES = [f_chain, f_product, f_trig]
TPL_RATE = {'mk180_chain': 1620, 'mk180_root': 1660, 'mk180_ln': 1680, 'mk180_prod': 1720, 'mk180_prodln': 1740, 'mk180_trig': 1660}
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
