"""Maths mock bank: 1.8.1 Standard integrals (22 Dec 2026).
Twins of the two real 1.8.1 questions not twinned before: 2023 P1 Q1 (a fractional power times a linear bracket over a
constant, each term in simplest form) and 2025 P2 Q2 (a sum of powers including a root). 2018 P1 Q7, 2023 P1 Q4 and
2023 P2 Q5 are twinned in 1.8.2, 1.5.1 and 1.7.2.
Spec 8.1 and 8.2 fill (docs/maths-spec-coverage.md): f(x) from f'(x) and a point (the spec's (x + 2)^2/x^2 example),
standard functions e^(kx), 1/x, sin kx, cos kx, sec^2 kx with related sums, trig identities for sin^2, cos^2, tan^2, and
exact definite integrals of e^(kx) and 1/x. Every answer comes from SymPy integrate and is checked by differentiating."""
import math
import re
from sympy import (symbols, integrate, diff, simplify, expand, Rational as Q_, sqrt, exp, log, sin, cos, tan, sec, pi,
                   nsimplify, Poly, together, fraction, ilcm, S)
from core import Q, text_key
from t_mock184 import fr

x = symbols('x', positive=True)
T = '1.8.1 Standard integrals'
POW, STD, TRIG = 'Powers', 'Exponentials, logs and trig', 'Using trig identities'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def cf(c, first=False):
    """coefficient text in front of a term: '', '-', '3', '(4/15)'"""
    c = S(c)
    if c == 1: return ''
    if c == -1: return '-'
    return str(c) if c.q == 1 else ('-' if c < 0 else '') + '(%s)' % fr(abs(c))


def xp(p):
    p = S(p)
    if p == 0: return ''
    if p == 1: return 'x'
    if p.q == 1 and p > 0: return 'x^%d' % p
    return 'x^(%s)' % fr(p)


def poly_terms(pairs):
    """pairs of (coef, power) -> 'a x^p + ...' with Edexcel signs"""
    out = ''
    for c, p in pairs:
        c = S(c)
        if c == 0: continue
        body = (fr(abs(c)) if p == 0 else cf(abs(c)) + xp(p))
        if not out: out = ('-' if c < 0 else '') + body
        else: out += (' - ' if c < 0 else ' + ') + body
    return out


def powers_of(expr):
    e = expand(expr)
    pairs = []
    for t in e.as_ordered_terms():
        c, rest = t.as_coeff_Mul()
        p = S(0) if rest == 1 else (S(1) if rest == x else rest.as_base_exp()[1])
        pairs.append((c, p))
    return sorted(pairs, key=lambda cp: -cp[1])


def check_antideriv(F, f):
    assert simplify(diff(F, x) - f) == 0


# ---------------------------------------------------------------- 2023 P1 Q1
def f_powlin():
    out = []
    for r, a, b, c in [(Q_(1, 2), 3, -4, 2), (Q_(1, 2), 4, 1, 5), (Q_(-1, 2), 6, -5, 3), (Q_(3, 2), 2, 7, 4), (Q_(1, 2), 5, -2, 3),
                       (Q_(-1, 2), 2, 9, 4), (Q_(1, 2), 6, 1, 4), (Q_(3, 2), 3, -1, 2), (Q_(-1, 2), 4, -3, 5), (Q_(1, 2), 7, 3, 2)]:
        if (r, a, b, c) == (Q_(1, 2), 2, -5, 3): continue
        f = x ** r * (a * x + b) / c
        F = integrate(f, x)
        check_antideriv(F, f)
        fp = powers_of(f); Fp = powers_of(F)
        lin = '%sx %s %d' % ('' if a == 1 else a, '-' if b < 0 else '+', abs(b))
        if r == Q_(1, 2): integrand = '(√x(%s))/%d' % (lin, c)
        elif r == Q_(-1, 2): integrand = '(%s)/(%d√x)' % (lin, c)
        else: integrand = '(x√x(%s))/%d' % (lin, c)
        q_ = 'Find\n∫ %s dx\nwriting each term in simplest form.' % integrand
        ans = poly_terms(Fp) + ' + c'
        sch = [['M1', 'expands to %s' % poly_terms(fp)], ['M1', 'raises a power by one: x^n → x^(n + 1)'], ['A1', 'one term correct and simplified'], ['A1', ans]]
        out.append(item(POW, 1620, q_, scheme=sch, source='2023 P1 Q1', tpl='mk181_powlin',
                        expl='Write the integrand as powers of x: %s. Add one to each power and divide by the new power: %s. Without + c the last mark is lost.' % (poly_terms(fp), ans)))
    return out


# ---------------------------------------------------------------- 2025 P2 Q2
def f_sumroot():
    out = []
    for a, m, b, n, c, root in [(8, 3, 6, 3, 5, 2), (6, 2, 4, 2, 3, 2), (10, 4, 3, 4, 9, 2), (12, 3, 8, 5, 2, 3), (4, 1, 5, 2, 6, 2),
                                (15, 4, 2, 3, 7, 2), (9, 2, 6, 4, 4, 3), (5, 4, 12, 3, 3, 2), (7, 6, 9, 2, 8, 2), (3, 2, 10, 6, 5, 3)]:
        f = a * x ** m - b / x ** n + c * x ** Q_(1, root)
        F = integrate(f, x); check_antideriv(F, f)
        rt = '√x' if root == 2 else '∛x'
        integrand = '%sx%s - %d/x^%d + %d%s' % (a, '' if m == 1 else '^%d' % m, b, n, c, rt)
        q_ = 'Find\n∫ (%s) dx\ngiving your answer in simplest form.' % integrand
        Fp = powers_of(F)
        ans = poly_terms(Fp) + ' + c'
        sch = [['M1', 'raises a power by one on any term (x^%d → x^%d, x^(-%d) → x^(-%d) or x^(1/%d) → x^(%d/%d))' % (m, m + 1, n, n - 1, root, root + 1, root)],
               ['A1', 'two terms correct, unsimplified'], ['A1', 'all three terms correct and simplified'], ['A1', ans]]
        out.append(item(POW, 1600, q_, scheme=sch, source='2025 P2 Q2', tpl='mk181_sumroot',
                        expl='Write each term as a power: %sx^%d - %dx^(-%d) + %dx^(1/%d). Integrate term by term: %s. Leave negative powers as they are or as fractions; both are simplest form.' % (
                            a, m, b, n, c, root, ans)))
    return out


# ---------------------------------------------------------------- spec 8.1/8.2: curve from f'(x) and a point
def f_curve():
    out = []
    for kind, p, q_v, x0, y0 in [('sq', 2, 0, 1, 5), ('sq', 3, 0, 1, -2), ('sq', -1, 0, 4, 4), ('sq', 1, 0, 4, 10), ('root', 1, 3, 4, 6), ('root', 2, 5, 1, 7),
                                  ('root', 3, 2, 9, 20), ('sq', 4, 0, 1, 1), ('root', 1, 6, 9, 0), ('sq', -2, 0, 1, 3)]:
        if kind == 'sq':
            fp = (x + p) ** 2 / sqrt(x)
            fpt = '(x %s %d)^2/√x' % ('+' if p > 0 else '-', abs(p))
        else:
            fp = (p * x - q_v) / sqrt(x)
            fpt = '(%sx - %d)/√x' % ('' if p == 1 else p, q_v)
        F = integrate(fp, x)
        cc = y0 - F.subs(x, x0)
        cc = nsimplify(cc)
        if not cc.is_rational: print('skip curve', kind, p); continue
        f = F + cc
        check_antideriv(f, fp)
        assert f.subs(x, x0) == y0
        # text of f(x): powers part plus log-free
        pairs = powers_of(F)
        pairs = [(c_, e_) for c_, e_ in pairs if e_ != 0] + ([(cc + sum(c_ for c_, e_ in pairs if e_ == 0), 0)] if (cc + sum(c_ for c_, e_ in pairs if e_ == 0)) != 0 else [])
        ft = poly_terms(pairs)
        q_ = 'A curve has equation y = f(x), x > 0\nGiven that\n• f\'(x) = %s\n• the curve passes through the point (%d, %d)\nfind f(x), giving each term in simplest form.' % (fpt, x0, y0)
        sch = [['M1', 'writes f\'(x) as separate powers: %s' % poly_terms(powers_of(fp))], ['M1', 'integrates, raising a power by one'], ['A1', 'f(x) = %s + c' % poly_terms(powers_of(F))],
               ['dM1', 'substitutes (%d, %d) to find c' % (x0, y0)], ['A1', 'f(x) = %s' % ft]]
        out.append(item(POW, 1640, q_, scheme=sch, source='Spec 8.2 (f(x) from f\'(x) and a point, the spec\'s (x + 2)^2/√x example; layout of 2023 P2 Q5)', tpl='mks_int_curve',
                        expl='Split first: f\'(x) = %s. Integrating gives %s + c, and the point (%d, %d) gives c = %s, so f(x) = %s.' % (
                            poly_terms(powers_of(fp)), poly_terms(powers_of(F)), x0, y0, fr(cc), ft)))
    return out


# ---------------------------------------------------------------- spec 8.2: standard functions
def tx(c, body):
    return cf(c) + body


def f_std():
    out = []
    sets = [(3, 2, 5, 4, 'sin', 2), (6, 3, 2, 1, 'cos', 4), (4, -2, 3, 2, 'sec', 3), (8, 4, 7, 3, 'sin', 5), (5, Q_(1, 2), 3, 2, 'cos', 3),
            (2, -3, 9, 1, 'sec', 2), (10, 5, 1, 2, 'sin', 4), (7, Q_(1, 3), 5, 3, 'cos', 2), (9, -1, 3, 4, 'sec', 5), (12, 6, 5, 1, 'sin', 3)]
    for A, k, B, Bd, trig, m in sets:
        e1 = A * exp(k * x)
        e2 = Q_(B, Bd) / x
        e3 = {'sin': sin(m * x), 'cos': cos(m * x), 'sec': sec(m * x) ** 2}[trig] * (m if trig != 'sec' else 1) * 2
        f = e1 - e2 + e3
        F = integrate(f, x)
        check_antideriv(F, f)
        kt = ('%sx' % ('' if k == 1 else '-' if k == -1 else fr(k) if S(k).q == 1 else '')) if S(k).q == 1 else 'x/%d' % S(k).q
        et = 'e^(%s)' % kt
        rt = '%d/x' % B if Bd == 1 else '%d/(%dx)' % (B, Bd)
        c3 = (m if trig != 'sec' else 1) * 2
        tt = {'sin': '%d sin %dx' % (c3, m), 'cos': '%d cos %dx' % (c3, m), 'sec': '%d sec^2 %dx' % (c3, m)}[trig]
        integrand = '%d%s - %s + %s' % (A, et, rt, tt)
        # answer text
        a1 = '%s%s' % (cf(Q_(A) / k) if Q_(A) / k != 1 else '', et)
        a2 = '%sln x' % cf(Q_(B, Bd))
        a3 = {'sin': '%s cos %dx' % ('-' + (str(c3 // m) if c3 // m != 1 else ''), m), 'cos': '%s sin %dx' % (str(c3 // m) if c3 // m != 1 else '', m),
              'sec': '%s tan %dx' % (cf(Q_(c3, m)), m)}[trig].strip()
        ans = '%s - %s %s %s + c' % (a1, a2, '' if a3.startswith('-') else '+', a3)
        ans = re.sub(r'\s+', ' ', ans).replace('+ -', '- ').replace(' - -', ' + ').replace(' -2', ' - 2').replace(' -(', ' - (')
        ans = re.sub(r'(\d|\))ln x', r'\1 ln x', ans)
        ans = re.sub(r' -(\d)', r' - \1', ans)
        q_ = 'Find\n∫ (%s) dx' % integrand
        sch = [['M1', 'e^(%s) integrates to a multiple of e^(%s)' % (kt, kt)], ['A1', a1], ['B1', '-%s' % a2], ['M1', '%s integrates to a multiple of %s' % (tt.split(' ', 1)[1], {'sin': 'cos', 'cos': 'sin', 'sec': 'tan'}[trig] + ' %dx' % m)],
               ['A1', ans]]
        out.append(item(STD, 1640, q_, scheme=sch, source='Spec 8.2 (e^(kx), 1/x, sin kx, cos kx, sec^2 kx and related sums; layout of 2025 P2 Q2)', tpl='mks_int_std',
                        expl='Use ∫ e^(kx) dx = (1/k)e^(kx), ∫ 1/x dx = ln x, ∫ sin mx dx = -(1/m)cos mx, ∫ cos mx dx = (1/m)sin mx, ∫ sec^2 mx dx = (1/m)tan mx. Here: %s. Differentiate to check.' % ans))
    return out


# ---------------------------------------------------------------- spec 8.2: trig identities
def exact_txt(v):
    v = nsimplify(simplify(v))
    basis = [pi, sqrt(3), sqrt(2), S(1)]
    ex = expand(v)
    cs = {}
    rest = ex
    for b_ in basis[:-1]:
        c_ = ex.coeff(b_)
        cs[b_] = nsimplify(c_)
        rest = expand(rest - c_ * b_)
    cs[S(1)] = nsimplify(rest)
    assert all(c_.is_rational for c_ in cs.values()), v
    D = 1
    for c_ in cs.values(): D = ilcm(D, c_.q)
    names = {pi: 'π', sqrt(3): '√3', sqrt(2): '√2', S(1): ''}
    terms = [(cs[b_] * D, b_) for b_ in basis if cs[b_] != 0]
    terms.sort(key=lambda t: bool(t[0] < 0))
    s = ''
    for n_, b_ in terms:
        body = ('' if abs(n_) == 1 and names[b_] else str(abs(n_))) + names[b_]
        s += (' - ' if n_ < 0 else ' + ') + body if s else ('-' if n_ < 0 else '') + body
    if D == 1: return s
    return ('%s/%d' % (s, D)) if len(terms) == 1 else '(%s)/%d' % (s, D)


def f_trig():
    out = []
    for fn, m, A, hi in [('sin', 2, 4, pi / 4), ('cos', 3, 6, pi / 6), ('tan', 2, 1, pi / 8), ('cos', 2, 4, pi / 8), ('sin', 3, 2, pi / 6), ('tan', 3, 3, pi / 12),
                         ('sin', 4, 8, pi / 12), ('cos', 4, 2, pi / 16), ('tan', 1, 2, pi / 3), ('sin', 1, 6, pi / 3)]:
        f = A * {'sin': sin(m * x) ** 2, 'cos': cos(m * x) ** 2, 'tan': tan(m * x) ** 2}[fn]
        F = integrate(f, x)
        check_antideriv(F, f)
        dv = simplify(F.subs(x, hi) - F.subs(x, 0))
        try:
            dt = exact_txt(dv)
        except AssertionError:
            print('skip trig', fn, m); continue
        mx = '%dx' % m if m != 1 else 'x'
        ft = '%s%s^2 %s' % ('' if A == 1 else '%d ' % A, fn, mx)
        ident = {'sin': 'sin^2 %s = (1 - cos %dx)/2' % (mx, 2 * m), 'cos': 'cos^2 %s = (1 + cos %dx)/2' % (mx, 2 * m), 'tan': 'tan^2 %s = sec^2 %s - 1' % (mx, mx)}[fn]
        if fn == 'sin': indef = '%sx - %s sin %dx + c' % (fr(Q_(A, 2)) if A != 2 else '', fr(Q_(A, 4 * m)) if Q_(A, 4 * m) != 1 else '', 2 * m)
        elif fn == 'cos': indef = '%sx + %s sin %dx + c' % (fr(Q_(A, 2)) if A != 2 else '', fr(Q_(A, 4 * m)) if Q_(A, 4 * m) != 1 else '', 2 * m)
        else: indef = '%s tan %s - %sx + c' % (fr(Q_(A, m)) if Q_(A, m) != 1 else '', mx, A if A != 1 else '')
        indef = re.sub(r'(\d+)/(\d+) (sin|tan)', r'(\1/\2) \3', indef).replace('  ', ' ').strip()
        hit = {pi / 4: 'π/4', pi / 6: 'π/6', pi / 8: 'π/8', pi / 12: 'π/12', pi / 16: 'π/16', pi / 3: 'π/3'}[hi]
        q_ = 'Using an appropriate trigonometric identity,'
        parts = [('find\n∫ %s dx' % ft, [['M1', 'uses %s' % ident], ['M1', 'integrates to the form px + q sin %dx' % (2 * m) if fn != 'tan' else 'integrates to the form p tan %s - qx' % mx], ['A1', indef]]),
                 ('Hence show that\n∫_0^(%s) %s dx = %s' % (hit, ft, dt), [['M1', 'substitutes x = %s and x = 0 into their answer and subtracts' % hit], ['A1*', '%s with no errors' % dt]])]
        out.append(item(TRIG, 1720, q_, parts=parts, source='Spec 8.2 (trig identities to integrate sin^2, cos^2, tan^2; layout of 2023 P1 Q1)', tpl='mks_int_trig',
                        expl='%s, so the integral is %s. Between 0 and %s this gives %s.' % (ident[0].upper() + ident[1:], indef, hit, dt)))
    return out


# ---------------------------------------------------------------- spec 8.2: exact definite integrals of e^(kx) and 1/x
def f_defexp():
    out = []
    for a, k, b, lo, hi, lt, ht in [(4, 2, 3, 0, log(2), '0', 'ln 2'), (6, 3, 2, 0, log(2), '0', 'ln 2'), (2, 1, 5, 1, 3, '1', '3'), (9, 1, 4, 0, log(3), '0', 'ln 3'),
                                     (8, 2, 6, 0, log(3), '0', 'ln 3'), (3, 1, 2, 2, 4, '2', '4'), (10, -2, 3, 0, log(2), '0', 'ln 2'), (5, 1, 3, 1, 5, '1', '5')]:
        if lo == 0:
            f = a * exp(k * x) + b * exp(-x)
            kk = '%dx' % k if k not in (1, -1) else ('x' if k == 1 else '-x')
            ftxt = ('%de^%s' if kk == 'x' else '%de^(%s)') % (a, kk) + ' + %se^(-x)' % ('' if b == 1 else b)
        else:
            f = a * exp(x - lo) + Q_(b) / x
            ftxt = '%de^(x - %d) + %d/x' % (a, lo, b)
        dv = simplify(integrate(f, (x, lo, hi)))
        if lo == 0:
            assert dv.is_rational
            dt = fr(dv)
        else:
            r_ = Q_(hi, lo)
            want = a * exp(hi - lo) - a + b * log(r_)
            assert simplify(dv - want) == 0
            dt = '%de^%d - %d + %d ln %s' % (a, hi - lo, a, b, fr(r_) if r_.q == 1 else '(%s)' % fr(r_))
        q_ = 'Show that\n∫_%s^(%s) (%s) dx = %s' % (lt, ht, ftxt, dt)
        sch = [['M1', 'integrates each term: e^(kx) → (1/k)e^(kx)%s' % (', 1/x → ln x' if lo else '')], ['A1', 'correct integral'], ['M1', 'substitutes the limits, using e^(ln n) = n'], ['A1*', dt]]
        out.append(item(STD, 1640, q_, scheme=sch, source='Spec 8.2 (exact definite integrals of e^(kx) and 1/x; layout of 2018 P1 Q7)', tpl='mks_int_defexp',
                        expl='Integrate term by term, then use e^(ln n) = n and ln laws when substituting the limits. The value is %s.' % dt))
    return out


FAMILIES = [f_powlin, f_sumroot, f_curve, f_std, f_trig, f_defexp]
TPL_RATE = {'mk181_powlin': 1620, 'mk181_sumroot': 1600, 'mks_int_curve': 1640, 'mks_int_std': 1640, 'mks_int_trig': 1720, 'mks_int_defexp': 1640}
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
