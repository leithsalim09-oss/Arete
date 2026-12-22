"""Maths mock bank: 1.2.9 Partial fractions (22 Dec 2026).
Twins of the real 9MA0 partial fraction questions not twinned before: 2025 P2 Q7 (improper fraction to
Ax + B + C/(x + a) + D/(x - b)) and 2023 P2 Q10 (partial fractions in terms of k, then k from a definite integral).
Already twinned elsewhere: 2018 P2 Q11 in 1.7.2, 2019 P1 Q13 in 1.8.2, 2021 Nov P1 Q9 in 1.4.6, 2022 P2 Q10 in 1.2.7.
2022 P2 Q14 and 2024 P2 Q12 (partial fractions inside a differential equation) are left for 1.8.6.
Spec 2.10 fill (docs/maths-spec-coverage.md): two linear factors, three linear factors (cubic factorised first by the
factor theorem), and a repeated linear factor. Every decomposition is checked with sympy apart / together."""
import math
import re
from sympy import Rational as Q_, symbols, expand, nsimplify, apart, together, simplify, factor, log, integrate, solve, Poly, cancel
from core import Q, text_key
from t_mock184 import fr, co, poly_txt

x, k = symbols('x k', real=True)
T = '1.2.9 Partial fractions'
LF, RF, IF = 'Linear factors', 'Repeated factors', 'Improper fractions'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    fx_ = lambda t: re.sub(r'(\d) ([kx])', r'\1\2', t)
    q, expl = fx_(q), fx_(expl)
    if parts: parts = [(fx_(a), [[c[0], fx_(c[1])] for c in b]) for a, b in parts]
    if scheme: scheme = [[c[0], fx_(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def lf(a):
    """(x + a) text"""
    return '(x %s %d)' % ('+' if a > 0 else '-', abs(a)) if a else 'x'


def lfn(p, a):
    """(px + a)"""
    return '(%s)' % poly_txt([(p, 'x'), (a, '')])


def ptxt(e):
    P = Poly(expand(e), x)
    return poly_txt([(P.coeff_monomial(x ** d), {3: 'x^3', 2: 'x^2', 1: 'x', 0: ''}[d]) for d in range(P.degree(), -1, -1)])


def frac_term(c, den):
    c = nsimplify(c)
    s_ = '%s/%s' % (fr(abs(c)), den)
    return s_, c < 0


def pf_txt(terms):
    """[(coef, den_text), ...] -> 'A/(x + 1) - B/(x - 3)'"""
    out = ''
    for c, den in terms:
        c = nsimplify(c)
        if c == 0: continue
        body = '%s/%s' % (fr(abs(c)), den)
        out += (('-' if c < 0 else '') + body) if not out else ((' - ' if c < 0 else ' + ') + body)
    return out


# ---------------------------------------------------------------- 2025 P2 Q7
def f_improper():
    out = []
    for A, B, C, D, a, b in [(2, 3, 5, -1, 1, 2), (4, -1, 3, 2, 2, 3), (3, 1, -2, 6, 1, 4), (2, -5, 7, 3, 3, 1), (5, 2, 4, -3, 2, 5),
                             (3, -4, -1, 5, 4, 2), (2, 1, 6, -5, 1, 3), (4, 3, -3, 4, 3, 2), (6, -1, 2, 1, 2, 1), (3, 2, 5, -4, 1, 5)]:
        den = (x + a) * (x - b)
        num = expand((A * x + B) * den + C * (x - b) + D * (x + a))
        assert simplify(num / den - (A * x + B + C / (x + a) + D / (x - b))) == 0
        q_ = 'Given that\n(%s)/(%s%s) ≡ Ax + B + C/%s + D/%s   x ∈ ℝ, x ≠ %d, %d\nfind the value of each of the constants A, B, C and D.' % (
            ptxt(num), lf(a), lf(-b), lf(a), lf(-b), -a, b)
        sch = [['B1', 'A = %d' % A], ['M1', 'a full method for B, C and D (division or equating coefficients, substitution x = %d and x = %d)' % (-a, b)],
               ['A1', 'two of B = %d, C = %d, D = %d' % (B, C, D)], ['A1', 'all of A = %d, B = %d, C = %d, D = %d' % (A, B, C, D)]]
        out.append(item(IF, 1700, q_, scheme=sch, source='2025 P2 Q7', tpl='mk129_improper',
                        expl='Multiply through: %s ≡ (Ax + B)%s%s + C%s + D%s. x = %d gives C = %d, x = %d gives D = %d, the x^3 terms give A = %d and the constant term gives B = %d.' % (
                            ptxt(num), lf(a), lf(-b), lf(-b), lf(a), -a, C, b, D, A, B)))
    return out


# ---------------------------------------------------------------- 2023 P2 Q10
def f_k():
    out = []
    cands = []
    for r, a in [(5, 1), (3, 3), (4, 3), (6, 5), (5, 2), (3, 1), (7, 3), (4, 1), (6, 2)]:
        b = r + 1 - a
        if a == b: continue
        done = False
        for p in (2, 3, 4, 5):
            for qm in (1, 2, 3, 4, 5):
                q = qm * (a + b)
                if (p * a) % (a + b) or (p * b) % (a + b): continue
                cands.append((r, a, p, q, (r * 3 + a * 2 + p) % 20 + 10)); done = True; break
            if done: break
        if not done:
            p = a + b
            cands.append((r, a, p, a + b, (r * 3 + a) % 20 + 10))
    for r, a, p, q, V in cands:
        b = r + 1 - a
        f = (p * k * x - q) / ((x + a) * (x - b))
        Ak = cancel((p * k * (-a) - q) / (-a - b)); Bk = cancel((p * k * b - q) / (b + a))
        assert simplify(f - (Ak / (x + a) + Bk / (x - b))) == 0
        lo, hi = 1 - a, r - a
        assert lo + a == 1 and hi + a == r and hi < b and lo < b
        I = simplify(Ak * log(Q_(hi + a, lo + a)) + Bk * (log(abs(hi - b)) - log(abs(lo - b))))
        for V in [v for d in range(V, V + 80) for v in (d, -d)]:
            kval = solve(I - V, k)[0]
            if float(kval) > 0.5: break
        else:
            print('skip neg k', r, a); continue
        # numeric integral check
        import scipy.integrate as si
        kf = float(kval)
        num = si.quad(lambda t: (p * kf * t - q) / ((t + a) * (t - b)), lo, hi)[0]
        assert abs(num - V) < 1e-6
        c1 = Poly(Ak, k); c2 = Poly(Bk, k)
        At = poly_txt([(c1.coeff_monomial(k), 'k'), (c1.coeff_monomial(1), '')])
        Bt = poly_txt([(c2.coeff_monomial(k), 'k'), (c2.coeff_monomial(1), '')])
        if not all(nsimplify(v).q == 1 for v in (c1.coeff_monomial(k), c1.coeff_monomial(1), c2.coeff_monomial(k), c2.coeff_monomial(1))):
            print('skip k', r, a, p, q); continue
        diffk = simplify(Ak - Bk)
        dk = poly_txt([(Poly(diffk, k).coeff_monomial(k), 'k'), (Poly(diffk, k).coeff_monomial(1), '')])
        al_, be_ = Poly(diffk, k).coeff_monomial(k), Poly(diffk, k).coeff_monomial(1)
        assert simplify(kval - (V / (al_ * log(r)) - be_ / al_)) == 0
        rv = Q_(V, 1) / al_
        first = ('%s%d/ln %d' % ('' if rv > 0 else '-', abs(rv.p), r)) if rv.q == 1 else ('%s%d/(%d ln %d)' % ('' if rv > 0 else '-', abs(rv.p), rv.q, r))
        ktxt = first + ('' if be_ == 0 else (' - %s' % fr(be_ / al_) if be_ / al_ > 0 else ' + %s' % fr(-be_ / al_)))
        q_ = 'f(x) = (%s)/(%s%s)   where k is a positive constant' % (poly_txt([(p, 'kx'), (-q, '')]), lf(a), lf(-b))
        parts = [('Express f(x) in partial fractions in terms of k.',
                  [['B1', 'correct form A/%s + B/%s' % (lf(a), lf(-b))], ['M1', 'substitutes x = %d or x = %d (or compares coefficients)' % (-a, b)],
                   ['A1', '(%s)/%s + (%s)/%s' % (At, lf(a), Bt, lf(-b))]]),
                 ('Hence find the exact value of k for which\n∫_(%d)^(%d) f(x) dx = %d' % (lo, hi, V),
                  [['M1', 'integrates to (%s) ln|x %s %d| + (%s) ln|x %s %d|' % (At, '+' if a > 0 else '-', abs(a), Bt, '-', b)], ['A1ft', 'correct integration with their constants'],
                   ['dM1', 'uses the limits and combines the logs to (%s) ln %d = %d' % (dk, r, V)], ['A1', 'k = %s' % ktxt]])]
        out.append(item(LF, 1780, q_, parts=parts, source='2023 P2 Q10', tpl='mk129_k',
                        expl='x = %d and x = %d give the numerators %s and %s. Integrating from %d to %d gives (%s) ln %d - (%s) ln %d = (%s) ln %d, so (%s) ln %d = %d and k = %s ≈ %.4f.' % (
                            -a, b, At, Bt, lo, hi, At, r, Bt, r, dk, r, dk, r, V, ktxt, float(kval))))
    return out


# ---------------------------------------------------------------- spec 2.10: two linear factors
def f_two():
    out = []
    for A, B, pa, a, pb, b in [(3, 2, 1, 1, 1, -2), (5, -1, 1, 3, 1, -1), (2, 7, 2, 1, 1, -3), (4, -3, 1, -4, 3, 1), (1, 6, 1, 5, 2, -1),
                               (6, 1, 3, -2, 1, 2), (-2, 5, 1, 2, 1, -5), (3, 4, 2, -1, 1, 3), (7, -2, 1, 1, 4, -1), (2, 3, 3, 2, 1, -4),
                               (5, 4, 1, -3, 2, 5), (4, 1, 2, 3, 1, -2)]:
        den = (pa * x + a) * (pb * x + b)
        num = expand(A * (pb * x + b) + B * (pa * x + a))
        assert simplify(apart(num / den, x) - (A / (pa * x + a) + B / (pb * x + b))) == 0
        q_ = 'f(x) = (%s)/(%s%s)' % (ptxt(num), lfn(pa, a), lfn(pb, b))
        res = pf_txt([(A, lfn(pa, a)), (B, lfn(pb, b))])
        sch = [['B1', 'correct form A/%s + B/%s' % (lfn(pa, a), lfn(pb, b))], ['M1', 'substitutes x = %s or x = %s, or compares coefficients' % (fr(Q_(-a, pa)), fr(Q_(-b, pb)))],
               ['A1', res]]
        out.append(item(LF, 1600, '%s\nExpress f(x) in partial fractions.' % q_, scheme=sch, source='Spec 2.10 (two linear factors; layout of 2023 P2 Q10(a))', tpl='mks_pf_two',
                        expl='%s ≡ A%s + B%s. x = %s gives A = %d and x = %s gives B = %d, so f(x) = %s.' % (
                            ptxt(num), lfn(pb, b), lfn(pa, a), fr(Q_(-a, pa)), A, fr(Q_(-b, pb)), B, res)))
    return out


# ---------------------------------------------------------------- spec 2.10: three linear factors, cubic factorised first
def f_three():
    out = []
    for r1, r2, r3, A, B, C in [(1, -2, 3, 2, -1, 3), (-1, 2, -3, 1, 4, -2), (2, -1, 4, 3, 2, -1), (1, 3, -4, -2, 5, 1), (-2, 1, 5, 4, -3, 2),
                                (3, -1, -2, 1, 2, 3), (1, -3, 2, 5, -1, -2), (-1, 4, 2, 2, 3, -4), (2, -3, -1, -1, 2, 4), (1, -4, 3, 3, 1, -2)]:
        den = expand((x - r1) * (x - r2) * (x - r3))
        num = expand(A * (x - r2) * (x - r3) + B * (x - r1) * (x - r3) + C * (x - r1) * (x - r2))
        if Poly(num, x).degree() < 1: continue
        assert simplify(apart(num / den, x) - (A / (x - r1) + B / (x - r2) + C / (x - r3))) == 0
        dtxt = ptxt(den)
        facs = '%s%s%s' % (lf(-r1), lf(-r2), lf(-r3))
        res = pf_txt([(A, lf(-r1)), (B, lf(-r2)), (C, lf(-r3))])
        q_ = 'g(x) = %s\nf(x) = (%s)/(%s)' % (dtxt, ptxt(num), dtxt)
        parts = [('Use the factor theorem to show that %s is a factor of g(x), and hence factorise g(x) completely.' % lf(-r1),
                  [['M1', 'g(%d) = 0'% r1], ['M1', 'divides or compares coefficients to find the quadratic factor'], ['A1', 'g(x) = %s' % facs]]),
                 ('Hence express f(x) in partial fractions.',
                  [['B1', 'form A/%s + B/%s + C/%s' % (lf(-r1), lf(-r2), lf(-r3))], ['M1', 'substitutes x = %d, %d, %d' % (r1, r2, r3)], ['A1', 'two correct'], ['A1', res]])]
        out.append(item(LF, 1630, q_, parts=parts, source='Spec 2.10 (three linear factors; factor theorem from 2.3)', tpl='mks_pf_three',
                        expl='g(%d) = 0, so %s is a factor and g(x) = %s. Then %s ≡ A%s%s + B%s%s + C%s%s; x = %d, %d, %d give A = %d, B = %d, C = %d.' % (
                            r1, lf(-r1), facs, ptxt(num), lf(-r2), lf(-r3), lf(-r1), lf(-r3), lf(-r1), lf(-r2), r1, r2, r3, A, B, C)))
    return out


# ---------------------------------------------------------------- spec 2.10: repeated factor
def f_rep():
    out = []
    for A, B, C, a, b in [(2, -1, 3, 1, -2), (3, 2, -4, -1, 3), (1, 4, 2, 2, -1), (4, -3, 5, -3, 1), (-2, 5, 1, 1, 2),
                          (5, -2, -3, 2, -3), (3, 1, 6, -2, 1), (2, 3, -5, 4, -1), (1, -4, 2, -1, -3), (6, -1, 4, 3, -2)]:
        den = (x + a) * (x + b) ** 2
        num = expand(A * (x + b) ** 2 + B * (x + a) * (x + b) + C * (x + a))
        assert simplify(apart(num / den, x) - (A / (x + a) + B / (x + b) + C / (x + b) ** 2)) == 0
        res = pf_txt([(A, lf(a)), (B, lf(b)), (C, lf(b) + '^2')])
        q_ = 'f(x) = (%s)/(%s%s^2)\nGiven that f(x) can be expressed in the form\nA/%s + B/%s + C/%s^2\nfind the values of the constants A, B and C.' % (
            ptxt(num), lf(a), lf(b), lf(a), lf(b), lf(b))
        sch = [['M1', 'multiplies out: %s ≡ A%s^2 + B%s%s + C%s' % (ptxt(num), lf(b), lf(a), lf(b), lf(a))],
               ['B1', 'x = %d gives A = %d or x = %d gives C = %d' % (-a, A, -b, C)], ['M1', 'compares x^2 terms (or substitutes another x) for B'], ['A1', 'A = %d, B = %d, C = %d' % (A, B, C)]]
        out.append(item(RF, 1650, q_, scheme=sch, source='Spec 2.10 (repeated linear factor; layout of 2021 Nov P1 Q9(a))', tpl='mks_pf_rep',
                        expl='%s ≡ A%s^2 + B%s%s + C%s. x = %d gives A = %d, x = %d gives C = %d, and the x^2 terms give A + B = %d, so B = %d. f(x) = %s.' % (
                            ptxt(num), lf(b), lf(a), lf(b), lf(a), -a, A, -b, C, A + B, B, res)))
    return out


FAMILIES = [f_improper, f_k, f_two, f_three, f_rep]
TPL_RATE = {'mk129_improper': 1700, 'mk129_k': 1780, 'mks_pf_two': 1600, 'mks_pf_three': 1630, 'mks_pf_rep': 1650}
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
