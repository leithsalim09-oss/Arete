"""Maths mock bank: 1.8.5 Partial fractions in integration (22 Dec 2026).
Every real 1.8.5 question is twinned in another topic already: 2019 P1 Q13 (1.8.2), 2020 Nov P1 Q10 (1.8.4),
2023 P2 Q10 (1.2.9), and 2022 P2 Q14 and 2024 P2 Q12 are kept for 1.8.6 differential equations.
So this topic is spec 8.6 fill (docs/maths-spec-coverage.md), written in the layout of 2023 P2 Q10 (partial fractions,
then "hence" an exact integral): distinct linear factors, a repeated factor, an improper fraction, an area with a figure,
and the spec's other rational integrals 2/(3x + 5), x/(x^2 + 5), 2/(2x - 1)^4. Partial fractions come from SymPy apart;
the exact values are built term by term (ln laws applied to exact rationals) and checked against SymPy numerically."""
import math
import re
from fractions import Fraction as Fr
from sympy import symbols, apart, together, expand, Rational as Q_, S, integrate, log, N as SN, factor, Poly, simplify, diff
from core import Q, text_key
from t_mock184 import fr, poly_txt
import svgfig

x = symbols('x')
T = '1.8.5 Partial fractions in integration'
IND, DEF, AREA = 'Indefinite integrals', 'Definite integrals and exact answers', 'Areas and applications'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    fx = lambda t: re.sub(r'(?<![_\d.^])(\d+) ([x])(?![a-z(])', r'\1\2', t)
    q = fx(q); expl = fx(expl)
    parts = [(fx(a), [[c, fx(d)] for c, d in b]) for a, b in parts] if parts else parts
    if scheme: scheme = [[c, fx(d)] for c, d in scheme]
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def lin(p, a=1):
    """ax + p"""
    return poly_txt([(a, 'x'), (p, '')])


def F(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)


def exact_int(terms, lo, hi):
    """terms: list of ('ln', A, a, p) for A/(ax + p); ('sq', B, a, p) for B/(ax + p)^2; ('c', c).
    returns (rational part, {r: coeff}) for the definite integral from lo to hi"""
    rat = Fr(0); lns = {}
    for t in terms:
        if t[0] == 'c':
            rat += Fr(t[1]) * (hi - lo)
        elif t[0] == 'ln':
            _, A, a, p = t
            r = Fr(a * hi + p) / Fr(a * lo + p)
            assert (a * hi + p) * (a * lo + p) > 0
            r = abs(r)
            lns[r] = lns.get(r, Fr(0)) + Fr(A) / a
        else:
            _, B, a, p = t
            rat += Fr(-B, a) * (Fr(1) / (a * hi + p) - Fr(1) / (a * lo + p))
    return rat, lns


def ln_txt(lns):
    """combine c_i ln r_i into (1/d) ln R or k ln R text; returns (text, value)"""
    lns = {r: c for r, c in lns.items() if c != 0 and r != 1}
    if not lns: return '', 0.0
    d = 1
    for c in lns.values(): d = d * c.denominator // math.gcd(d, c.denominator)
    R = Fr(1)
    for r, c in lns.items():
        e = int(c * d)
        R *= r ** e if e >= 0 else Fr(1) / (r ** (-e))
    val = sum(float(c) * math.log(r) for r, c in lns.items())
    # pull a whole power out when R is a perfect power: keep simple
    if R.numerator > 1000 or R.denominator > 1000: return None, val
    rt = (' ' + F(R)) if R.denominator == 1 else '(%s)' % F(R)
    pre = '' if d == 1 else '(1/%d) ' % d
    return '%sln%s' % (pre, rt), val


def ans_txt(rat, lns):
    lt, lv = ln_txt(lns)
    if lt is None: return None, None
    if rat == 0: return lt, lv
    if not lt: return F(rat), float(rat)
    return '%s + %s' % (F(rat), lt) if lv > -1e9 else '', float(rat) + lv


def check(fexpr, lo, hi, val):
    num = float(integrate(fexpr, (x, lo, hi)).evalf(30))
    assert abs(num - val) < 1e-9, (fexpr, lo, hi, num, val)


# ---------------------------------------------------------------- distinct linear factors
def f_distinct():
    out = []
    for (a1, p1), (a2, p2), num, lo, hi in [((1, 1), (1, 3), (2, 8), 0, 1), ((1, 2), (1, -1), (5, 1), 2, 4), ((2, 1), (1, 1), (3, 1), 0, 2), ((1, 4), (1, 2), (2, 2), 0, 2),
                                             ((1, -2), (1, 3), (5, 5), 3, 7), ((3, 1), (1, 2), (5, 5), 1, 3), ((1, 1), (2, -1), (4, 5), 1, 2), ((1, 5), (1, 1), (3, 7), 0, 3),
                                             ((1, -3), (1, 1), (6, -2), 4, 7), ((2, 3), (1, 1), (4, 5), 0, 1), ((1, 2), (3, -1), (8, 3), 1, 3), ((1, 3), (1, 1), (3, 5), 0, 3), ((1, -1), (1, 2), (4, 5), 2, 4),
                                             ((1, 2), (1, 6), (3, 10), 0, 2), ((1, 1), (1, -4), (3, -2), 5, 6), ((1, 3), (1, 5), (2, 6), 1, 3), ((1, 1), (1, 4), (2, 5), 0, 2)]:
        if len(out) >= 10: break
        fe = (num[0] * x + num[1]) / ((a1 * x + p1) * (a2 * x + p2))
        # simpler: coefficients by cover-up on the given factors
        A = Q_(num[0] * Q_(-p1, a1) + num[1], a2 * Q_(-p1, a1) + p2)
        B = Q_(num[0] * Q_(-p2, a2) + num[1], a1 * Q_(-p2, a2) + p1)
        assert simplify(A / (a1 * x + p1) + B / (a2 * x + p2) - fe) == 0
        if A == 0 or B == 0 or A.q != 1 or B.q != 1: print('skip distinct', num); continue
        if any((a * lo + p) * (a * hi + p) <= 0 for a, p in ((a1, p1), (a2, p2))): print('skip distinct sign', num); continue
        rat, lns = exact_int([('ln', A, a1, p1), ('ln', B, a2, p2)], lo, hi)
        at, av = ans_txt(rat, lns)
        if at is None: print('skip distinct big', num); continue
        check(fe, lo, hi, av)
        ft = '(%s)/((%s)(%s))' % (poly_txt([(num[0], 'x'), (num[1], '')]), lin(p1, a1), lin(p2, a2))
        pft = '%s/(%s) %s %s/(%s)' % (fr(A), lin(p1, a1), '+' if B > 0 else '-', fr(abs(B)), lin(p2, a2))
        ind = '%s %s %s + c' % (('%sln|%s|' % ('' if Q_(A, a1) == 1 else ('-' if Q_(A, a1) == -1 else ('%s ' % fr(Q_(A, a1)) if Q_(A, a1).q == 1 else '(%s)' % fr(Q_(A, a1)))), lin(p1, a1))),
                                '+' if B / a2 > 0 else '-', '%sln|%s|' % ('' if abs(Q_(B, a2)) == 1 else (fr(abs(Q_(B, a2))) + ' ' if Q_(B, a2).q == 1 else '(%s)' % fr(abs(Q_(B, a2)))), lin(p2, a2)))
        q_ = 'f(x) = %s,   x > %s' % (ft, fr(max(Q_(-p1, a1), Q_(-p2, a2))))
        parts = [('Express f(x) in partial fractions.', [['M1', 'A(%s) + B(%s) ≡ %s' % (lin(p2, a2), lin(p1, a1), poly_txt([(num[0], 'x'), (num[1], '')]))], ['A1', 'one constant correct'], ['A1', 'f(x) = %s' % pft]]),
                 ('Hence show that\n∫_%s^%s f(x) dx = %s' % (lo, hi, at), [['M1', 'integrates to ln terms: %s' % ind], ['A1', 'correct integral'], ['M1', 'substitutes the limits and uses ln laws'], ['A1*', at]])]
        out.append(item(DEF, 1660, q_, parts=parts, source='Spec 8.6 (partial fractions with linear factors; layout of 2023 P2 Q10)', tpl='mks_pf_distinct',
                        expl='Cover-up gives f(x) = %s. Each term integrates to a ln: %s. Between %d and %d the ln laws combine the terms into %s.' % (pft, ind, lo, hi, at)))
    return out


# ---------------------------------------------------------------- repeated factor
def f_repeated():
    out = []
    for (a1, p1), (a2, p2), A, B, C, lo, hi in [((1, 1), (1, 2), 2, -2, 3, 0, 2), ((1, 3), (1, 1), 1, 2, -4, 0, 1), ((1, -1), (1, 1), 3, -3, 2, 2, 3), ((2, 1), (1, 1), 4, -2, 1, 0, 1),
                                                 ((1, 2), (1, -1), 1, 1, 3, 2, 5), ((1, 4), (1, 2), 2, 1, -2, 0, 2), ((1, 1), (2, 1), 3, -6, 2, 0, 1), ((1, -2), (1, 1), 2, -1, 3, 3, 5),
                                                 ((1, 5), (1, 1), 1, 3, -1, 1, 3), ((1, 3), (1, -1), 4, 2, 1, 2, 3), ((1, 3), (1, -1), 1, 2, 1, 2, 3), ((1, 2), (1, 1), 3, -1, 2, 0, 2)]:
        fe = A / (a1 * x + p1) + B / (a2 * x + p2) + C / (a2 * x + p2) ** 2
        tf = together(fe)
        n_, d_ = tf.as_numer_denom()
        n_ = expand(n_)
        P = Poly(n_, x)
        if P.degree() < 1: print('skip rep', A, B, C); continue
        g = 1
        nt = poly_txt([(P.coeff_monomial(x ** 2), 'x^2'), (P.coeff_monomial(x), 'x'), (P.coeff_monomial(1), '')])
        ft = '(%s)/((%s)(%s)^2)' % (nt, lin(p1, a1), lin(p2, a2))
        assert simplify(n_ / ((a1 * x + p1) * (a2 * x + p2) ** 2) - fe) == 0
        rat, lns = exact_int([('ln', A, a1, p1), ('ln', B, a2, p2), ('sq', C, a2, p2)], lo, hi)
        at, av = ans_txt(rat, lns)
        if at is None: print('skip rep big', A, B, C); continue
        check(fe, lo, hi, av)
        pft = '%s/(%s) %s %s/(%s) %s %s/(%s)^2' % (fr(S(A)), lin(p1, a1), '+' if B > 0 else '-', abs(B), lin(p2, a2), '+' if C > 0 else '-', abs(C), lin(p2, a2))
        q_ = 'f(x) = %s,   x > %s\nGiven that f(x) can be expressed in the form\nA/(%s) + B/(%s) + C/(%s)^2\nwhere A, B and C are constants,' % (
            ft, fr(max(Q_(-p1, a1), Q_(-p2, a2))), lin(p1, a1), lin(p2, a2), lin(p2, a2))
        parts = [('find the values of A, B and C.', [['B1', 'A = %d or C = %d by substitution' % (A, C)], ['M1', 'compares coefficients (or another value of x) for B'], ['A1', 'A = %d, B = %d, C = %d' % (A, B, C)]]),
                 ('Hence show that\n∫_%s^%s f(x) dx = %s' % (lo, hi, at),
                  [['M1', 'A/(ax + b) → (A/a) ln|ax + b|'], ['M1', 'C/(ax + b)^2 → -C/(a(ax + b))'], ['A1', 'all three terms correct'], ['M1', 'substitutes the limits and uses ln laws'], ['A1*', at]])]
        out.append(item(DEF, 1760, q_, parts=parts, source='Spec 8.6 (partial fractions with a repeated factor; layout of 2023 P2 Q10)', tpl='mks_pf_repeated',
                        expl='f(x) = %s. The ln terms combine by the laws of logs; the squared term integrates to a fraction, not a log. The value is %s.' % (pft, at)))
    return out


# ---------------------------------------------------------------- improper fraction
def f_improper():
    out = []
    for c0, (a1, p1), (a2, p2), A, B, lo, hi in [(2, (1, 1), (1, 2), 3, -1, 0, 2), (1, (1, -1), (1, 3), 2, 4, 2, 3), (3, (1, 2), (1, 1), -2, 5, 0, 1), (1, (1, 1), (1, -2), 4, 1, 3, 5),
                                                  (2, (1, 3), (1, 1), 1, 3, 0, 1), (1, (1, 4), (1, 1), 6, -2, 0, 2), (3, (1, -1), (1, 1), 2, 2, 2, 4), (2, (1, 2), (1, -1), -1, 6, 2, 3), (1, (1, 1), (1, 3), 2, -1, 0, 1), (2, (1, -1), (1, 2), 3, 1, 2, 4), (1, (1, 2), (1, 4), 4, -2, 0, 2)]:
        fe = c0 + Q_(A) / (a1 * x + p1) + Q_(B) / (a2 * x + p2)
        tf = together(fe); n_, d_ = tf.as_numer_denom(); n_ = expand(n_)
        P = Poly(n_, x)
        nt = poly_txt([(P.coeff_monomial(x ** 2), 'x^2'), (P.coeff_monomial(x), 'x'), (P.coeff_monomial(1), '')])
        assert simplify(n_ / ((a1 * x + p1) * (a2 * x + p2)) - fe) == 0
        rat, lns = exact_int([('c', c0), ('ln', A, a1, p1), ('ln', B, a2, p2)], lo, hi)
        at, av = ans_txt(rat, lns)
        if at is None: print('skip improper', c0, A, B); continue
        check(fe, lo, hi, av)
        ft = '(%s)/((%s)(%s))' % (nt, lin(p1, a1), lin(p2, a2))
        pft = '%d %s %d/(%s) %s %d/(%s)' % (c0, '+' if A > 0 else '-', abs(A), lin(p1, a1), '+' if B > 0 else '-', abs(B), lin(p2, a2))
        q_ = 'f(x) = %s,   x > %s' % (ft, fr(max(Q_(-p1, a1), Q_(-p2, a2))))
        parts = [('Express f(x) in the form\nA + B/(%s) + C/(%s)\nwhere A, B and C are constants to be found.' % (lin(p1, a1), lin(p2, a2)),
                  [['B1', 'A = %d (leading coefficients, or by division)' % c0], ['M1', 'a full method for B and C'], ['A1', 'f(x) = %s' % pft]]),
                 ('Hence find the exact value of\n∫_%s^%s f(x) dx\ngiving your answer in the form p + ln q, where p and q are rational constants.' % (lo, hi) if not at.count('(1/') else
                  'Hence find the exact value of\n∫_%s^%s f(x) dx' % (lo, hi),
                  [['M1', 'integrates to %dx and ln terms' % c0], ['A1', 'correct integral'], ['M1', 'substitutes the limits and combines the logs'], ['A1', at]])]
        out.append(item(DEF, 1780, q_, parts=parts, source='Spec 8.6 (improper rational function by partial fractions; layout of 2023 P2 Q10)', tpl='mks_pf_improper',
                        expl='The numerator and denominator have the same degree, so there is a constant term: f(x) = %s. Integrating and substituting gives %s.' % (pft, at)))
    return out


# ---------------------------------------------------------------- area with a figure
def f_area():
    out = []
    for k_, (p1, p2), lo, hi in [(6, (1, 3), 0, 3), (8, (2, 4), 0, 2), (4, (1, 2), 1, 4), (10, (1, 6), 0, 4), (12, (2, 5), 1, 4), (6, (3, 5), 0, 3), (9, (1, 4), 0, 5), (15, (2, 7), 0, 3)]:
        fe = Q_(k_) / ((x + p1) * (x + p2))
        A = Q_(k_, p2 - p1); B = -A
        assert simplify(A / (x + p1) + B / (x + p2) - fe) == 0
        rat, lns = exact_int([('ln', A, 1, p1), ('ln', B, 1, p2)], lo, hi)
        at, av = ans_txt(rat, lns)
        if at is None: print('skip area'); continue
        check(fe, lo, hi, av)
        fl = lambda t: k_ / ((t + p1) * (t + p2))
        Fm = svgfig.Frame(-0.6, hi * 1.25 + 0.5, -0.1 * fl(0), fl(0) * 1.2, W=340, H=220)
        Fm.shade_under(fl, lo, hi); Fm.axes(); Fm.curve(fl, 0, hi * 1.25 + 0.4)
        if lo: Fm.vline(lo, 0, fl(lo)); Fm.tick(lo, str(lo))
        Fm.vline(hi, 0, fl(hi)); Fm.tick(hi, str(hi))
        Fm.label((lo + hi) / 2, fl((lo + hi) / 2) * 0.4, 'R')
        q_ = ('Figure 1 shows a sketch of part of the curve with equation\ny = %d/((x + %d)(x + %d)),   x >= 0\nThe region R, shown shaded in Figure 1, is bounded by the curve, the x-axis, the y-axis%s and the line with equation x = %d.' % (
            k_, p1, p2, '' if lo == 0 else '', hi)) if lo == 0 else ('Figure 1 shows a sketch of part of the curve with equation\ny = %d/((x + %d)(x + %d)),   x >= 0\nThe region R, shown shaded in Figure 1, is bounded by the curve, the x-axis and the lines with equations x = %d and x = %d.' % (k_, p1, p2, lo, hi))
        pft = '%s/(x + %d) - %s/(x + %d)' % (fr(A), p1, fr(A), p2)
        parts = [('Express %d/((x + %d)(x + %d)) in partial fractions.' % (k_, p1, p2), [['M1', 'A(x + %d) + B(x + %d) ≡ %d' % (p2, p1, k_)], ['A1', pft]]),
                 ('Use calculus to show that the exact area of R is %s' % at, [['M1', 'integrates to ln terms'], ['A1', '%s ln(x + %d) - %s ln(x + %d)' % (fr(A), p1, fr(A), p2)], ['M1', 'uses the limits %d and %d and the ln laws' % (lo, hi)], ['A1*', at]])]
        out.append(item(AREA, 1720, q_, parts=parts, diagram=Fm.svg(), source='Spec 8.6 (area by partial fractions; layout of 2019 P1 Q13)', tpl='mks_pf_area',
                        expl='%d/((x + %d)(x + %d)) = %s. The area is the integral from %d to %d: %s.' % (k_, p1, p2, pft, lo, hi, at)))
    return out


# ---------------------------------------------------------------- other rational integrals from the spec
def f_other():
    out = []
    for a, b, c, (m, n), (p_, q_, r_) in [(2, 3, 5, (1, 5), (2, 2, 1)), (4, 2, 1, (3, 4), (3, 3, 2)), (3, 5, 2, (1, 7), (6, 3, 1)), (6, 2, 3, (2, 3), (4, 2, 5)), (5, 4, 3, (1, 9), (2, 4, 3)),
                                            (1, 2, 7, (3, 2), (8, 2, 1)), (7, 3, 1, (1, 3), (5, 5, 2)), (8, 4, 5, (2, 5), (3, 3, 4)), (9, 2, 1, (1, 4), (6, 2, 3)), (4, 3, 4, (4, 1), (9, 3, 1))]:
        e1 = Q_(a) / (b * x + c)
        e2 = m * x / (x ** 2 + n)
        e3 = Q_(p_) / (q_ * x - r_) ** 4
        F1 = '%sln|%s| + c' % ('' if Q_(a, b) == 1 else (fr(Q_(a, b)) + ' ' if Q_(a, b).q == 1 else '(%s)' % fr(Q_(a, b))), lin(c, b))
        F2 = '%sln(x^2 + %d) + c' % ('' if Q_(m, 2) == 1 else (fr(Q_(m, 2)) + ' ' if Q_(m, 2).q == 1 else '(%s)' % fr(Q_(m, 2))), n)
        c3 = Q_(-p_, 3 * q_)
        F3 = '%s/(%s)^3 + c' % (fr(c3) if c3.q == 1 else '-(%s)' % fr(-c3), lin(-r_, q_)) if c3.q != 1 else '%s/(%s)^3 + c' % (fr(c3), lin(-r_, q_))
        c3 = Q_(p_, 3 * q_)
        F3 = ('-%d/(%d(%s)^3) + c' % (c3.p, c3.q, lin(-r_, q_))) if c3.q != 1 else '-%d/(%s)^3 + c' % (c3.p, lin(-r_, q_))
        # check each
        from sympy import log as L_, Abs
        assert simplify(diff(Q_(a, b) * L_(b * x + c), x) - e1) == 0
        assert simplify(diff(Q_(m, 2) * L_(x ** 2 + n), x) - e2) == 0
        assert simplify(diff(-Q_(p_, 3 * q_) / (q_ * x - r_) ** 3, x) - e3) == 0
        q__ = 'Find\n(i) ∫ %d/(%s) dx\n(ii) ∫ %s/(x^2 + %d) dx\n(iii) ∫ %d/(%s)^4 dx' % (a, lin(c, b), '%dx' % m if m != 1 else 'x', n, p_, lin(-r_, q_))
        sch = [['M1', '(i) k ln|%s|' % lin(c, b)], ['A1', F1], ['M1', '(ii) k ln(x^2 + %d)' % n], ['A1', F2], ['M1', '(iii) k(%s)^(-3)' % lin(-r_, q_)], ['A1', F3]]
        out.append(item(IND, 1640, q__, scheme=sch, source='Spec 8.6 (the spec\'s 2/(3x + 5), x/(x^2 + 5) and 2/(2x - 1)^4; layout of 2025 P2 Q2)', tpl='mks_pf_other',
                        expl='(i) A linear denominator gives a ln, divided by its x coefficient: %s. (ii) The numerator is a multiple of the derivative of x^2 + %d: %s. (iii) Write it as a power and use the reverse chain rule: %s.' % (F1, n, F2, F3)))
    return out


FAMILIES = [f_distinct, f_repeated, f_improper, f_area, f_other]
TPL_RATE = {'mks_pf_distinct': 1660, 'mks_pf_repeated': 1760, 'mks_pf_improper': 1780, 'mks_pf_area': 1720, 'mks_pf_other': 1640}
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
