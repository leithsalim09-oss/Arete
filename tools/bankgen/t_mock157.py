"""Maths mock bank: 1.5.7 Trig proofs (22 Dec 2026).
All four real 1.5.7 questions (2018 P2 Q12, 2019 P2 Q12, 2020 Nov P1 Q12, 2021 Nov P1 Q10) are twinned in 1.5.6, so this
topic is spec 5.8 fill (docs/maths-spec-coverage.md): "construct proofs involving trigonometric functions and
identities", with the spec's own example cos x cos 2x + sin x sin 2x ≡ cos x. Layout follows the real questions:
(a) prove an identity, (b) hence solve an equation in a multiple or shifted angle, with any lost roots excluded.
Every identity is checked numerically at many points; every hence solution set is found by a fine scan of the
interval, checked against the original (unsimplified) equation, and must match the stated answers exactly."""
import math
import re
from core import Q, text_key

T = '1.5.7 Trig proofs'
PROVE = 'Proving identities'
RATE = {}
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def A(n, v):
    """the angle n·v as text: θ, 2θ, 3x"""
    if n == 1: return v
    if n == int(n): return '%d%s' % (n, v)
    return '%s/%d' % (v, round(1 / n))


sec = lambda t: 1 / math.cos(t)
cosec = lambda t: 1 / math.sin(t)
cot = lambda t: math.cos(t) / math.sin(t)
S, C, TN = math.sin, math.cos, math.tan

# identity bank: (lhs text in angle a, rhs text, lhs f, rhs f, scheme lines, restriction text, rhs kind for hence)
# lhs/rhs text functions take the variable text v; f's take the angle t (radians).
IDS = [
    (lambda v: 'cos %s cos %s + sin %s sin %s' % (v, A(2, v), v, A(2, v)), lambda v: 'cos %s' % v,
     lambda t: C(t) * C(2 * t) + S(t) * S(2 * t), lambda t: C(t),
     ['M1 uses cos 2x = 2cos^2 x - 1 (or 1 - 2sin^2 x) and sin 2x = 2 sin x cos x', 'M1 collects: 2cos^3 x - cos x + 2 sin^2 x cos x', 'M1 factorises cos x and uses sin^2 x + cos^2 x = 1', 'A1* cos x cso'],
     '', 'cos'),
    (lambda v: '(1 - cos %s)/(sin %s)' % (A(2, v), A(2, v)), lambda v: 'tan %s' % v,
     lambda t: (1 - C(2 * t)) / S(2 * t), lambda t: TN(t),
     ['M1 uses cos 2x = 1 - 2sin^2 x', 'M1 uses sin 2x = 2 sin x cos x', 'A1* (2sin^2 x)/(2 sin x cos x) = tan x cso'],
     'x ≠ nπ/2, n ∈ ℤ', 'tan'),
    (lambda v: '(sin %s)/(1 + cos %s)' % (A(2, v), A(2, v)), lambda v: 'tan %s' % v,
     lambda t: S(2 * t) / (1 + C(2 * t)), lambda t: TN(t),
     ['M1 uses cos 2x = 2cos^2 x - 1', 'M1 uses sin 2x = 2 sin x cos x', 'A1* (2 sin x cos x)/(2cos^2 x) = tan x cso'],
     'x ≠ (2n + 1)π/2, n ∈ ℤ', 'tan'),
    (lambda v: 'tan %s + cot %s' % (v, v), lambda v: '2 cosec %s' % A(2, v),
     lambda t: TN(t) + cot(t), lambda t: 2 * cosec(2 * t),
     ['M1 writes in sin x and cos x: sin x/cos x + cos x/sin x', 'M1 combines over sin x cos x and uses sin^2 x + cos^2 x = 1', 'M1 uses sin 2x = 2 sin x cos x', 'A1* 2/(sin 2x) = 2 cosec 2x cso'],
     'x ≠ nπ/2, n ∈ ℤ', 'cosec2'),
    (lambda v: 'cot %s - tan %s' % (v, v), lambda v: '2 cot %s' % A(2, v),
     lambda t: cot(t) - TN(t), lambda t: 2 * cot(2 * t),
     ['M1 writes in sin x and cos x and combines: (cos^2 x - sin^2 x)/(sin x cos x)', 'M1 uses cos 2x = cos^2 x - sin^2 x', 'M1 uses sin 2x = 2 sin x cos x', 'A1* 2 cos 2x/sin 2x = 2 cot 2x cso'],
     'x ≠ nπ/2, n ∈ ℤ', 'cot2'),
    (lambda v: 'sec^2 %s + cosec^2 %s' % (v, v), lambda v: 'sec^2 %s cosec^2 %s' % (v, v),
     lambda t: sec(t) ** 2 + cosec(t) ** 2, lambda t: sec(t) ** 2 * cosec(t) ** 2,
     ['M1 writes as 1/cos^2 x + 1/sin^2 x', 'M1 combines: (sin^2 x + cos^2 x)/(cos^2 x sin^2 x)', 'A1* uses sin^2 x + cos^2 x = 1 to give sec^2 x cosec^2 x cso'],
     'x ≠ nπ/2, n ∈ ℤ', None),
    (lambda v: '(cos %s - sin %s)^2' % (v, v), lambda v: '1 - sin %s' % A(2, v),
     lambda t: (C(t) - S(t)) ** 2, lambda t: 1 - S(2 * t),
     ['M1 expands: cos^2 x - 2 sin x cos x + sin^2 x', 'M1 uses sin^2 x + cos^2 x = 1', 'A1* uses sin 2x = 2 sin x cos x cso'],
     '', 'sin2m'),
    (lambda v: 'cosec %s - cot %s' % (A(2, v), A(2, v)), lambda v: 'tan %s' % v,
     lambda t: cosec(2 * t) - cot(2 * t), lambda t: TN(t),
     ['M1 writes as (1 - cos 2x)/(sin 2x)', 'M1 uses cos 2x = 1 - 2sin^2 x and sin 2x = 2 sin x cos x', 'A1* (2sin^2 x)/(2 sin x cos x) = tan x cso'],
     'x ≠ nπ/2, n ∈ ℤ', 'tan'),
    (lambda v: '(1 - tan^2 %s)/(1 + tan^2 %s)' % (v, v), lambda v: 'cos %s' % A(2, v),
     lambda t: (1 - TN(t) ** 2) / (1 + TN(t) ** 2), lambda t: C(2 * t),
     ['M1 uses 1 + tan^2 x = sec^2 x', 'M1 multiplies through by cos^2 x: cos^2 x - sin^2 x', 'A1* uses cos 2x = cos^2 x - sin^2 x cso'],
     'x ≠ (2n + 1)π/2, n ∈ ℤ', 'cos2'),
    (lambda v: 'cos^4 %s - sin^4 %s' % (v, v), lambda v: 'cos %s' % A(2, v),
     lambda t: C(t) ** 4 - S(t) ** 4, lambda t: C(2 * t),
     ['M1 difference of two squares: (cos^2 x - sin^2 x)(cos^2 x + sin^2 x)', 'M1 uses sin^2 x + cos^2 x = 1', 'A1* uses cos 2x = cos^2 x - sin^2 x cso'],
     '', 'cos2'),
    (lambda v: '(1 + sin %s)/(cos %s) + (cos %s)/(1 + sin %s)' % (v, v, v, v), lambda v: '2 sec %s' % v,
     lambda t: (1 + S(t)) / C(t) + C(t) / (1 + S(t)), lambda t: 2 * sec(t),
     ['M1 combines over cos x(1 + sin x)', 'M1 expands (1 + sin x)^2 + cos^2 x and uses sin^2 x + cos^2 x = 1 to get 2 + 2 sin x', 'A1* cancels 2(1 + sin x) to give 2/cos x = 2 sec x cso'],
     'x ≠ (2n + 1)π/2, n ∈ ℤ', 'sec'),
    (lambda v: 'cosec %s - sin %s' % (v, v), lambda v: 'cos %s cot %s' % (v, v),
     lambda t: cosec(t) - S(t), lambda t: C(t) * cot(t),
     ['M1 writes as (1 - sin^2 x)/sin x', 'M1 uses 1 - sin^2 x = cos^2 x', 'A1* (cos x)(cos x/sin x) = cos x cot x cso'],
     'x ≠ nπ, n ∈ ℤ', None),
    (lambda v: 'sec %s - cos %s' % (v, v), lambda v: 'sin %s tan %s' % (v, v),
     lambda t: sec(t) - C(t), lambda t: S(t) * TN(t),
     ['M1 writes as (1 - cos^2 x)/cos x', 'M1 uses 1 - cos^2 x = sin^2 x', 'A1* (sin x)(sin x/cos x) = sin x tan x cso'],
     'x ≠ (2n + 1)π/2, n ∈ ℤ', None),
    (lambda v: '(sin %s)/(sin %s) - (cos %s)/(cos %s)' % (A(2, v), v, A(2, v), v), lambda v: 'sec %s' % v,
     lambda t: S(2 * t) / S(t) - C(2 * t) / C(t), lambda t: sec(t),
     ['M1 uses sin 2x = 2 sin x cos x: first term is 2 cos x', 'M1 uses cos 2x = 2cos^2 x - 1 and combines over cos x', 'A1* (2cos^2 x - 2cos^2 x + 1)/cos x = sec x cso'],
     'x ≠ nπ/2, n ∈ ℤ', 'sec'),
    (lambda v: '2 cosec %s tan %s' % (A(2, v), v), lambda v: 'sec^2 %s' % v,
     lambda t: 2 * cosec(2 * t) * TN(t), lambda t: sec(t) ** 2,
     ['M1 uses sin 2x = 2 sin x cos x: 2/(2 sin x cos x)', 'M1 multiplies by sin x/cos x', 'A1* 1/cos^2 x = sec^2 x cso'],
     'x ≠ nπ/2, n ∈ ℤ', 'sec2'),
    (lambda v: 'cot^2 %s - cos^2 %s' % (v, v), lambda v: 'cot^2 %s cos^2 %s' % (v, v),
     lambda t: cot(t) ** 2 - C(t) ** 2, lambda t: cot(t) ** 2 * C(t) ** 2,
     ['M1 writes cot^2 x as cos^2 x/sin^2 x and takes out cos^2 x', 'M1 cos^2 x(1 - sin^2 x)/sin^2 x, then 1 - sin^2 x = cos^2 x', 'A1* cos^2 x × cos^2 x/sin^2 x = cot^2 x cos^2 x cso'],
     'x ≠ nπ, n ∈ ℤ', None),
    (lambda v: '(1 - cos %s)/(1 + cos %s)' % (A(2, v), A(2, v)), lambda v: 'tan^2 %s' % v,
     lambda t: (1 - C(2 * t)) / (1 + C(2 * t)), lambda t: TN(t) ** 2,
     ['M1 uses cos 2x = 1 - 2sin^2 x in the numerator', 'M1 uses cos 2x = 2cos^2 x - 1 in the denominator', 'A1* 2sin^2 x/2cos^2 x = tan^2 x cso'],
     'x ≠ (2n + 1)π/2, n ∈ ℤ', 'tan2'),
    (lambda v: '(1 - cos %s)/(sin %s)' % (v, v), lambda v: 'tan (%s/2)' % v,
     lambda t: (1 - C(t)) / S(t), lambda t: TN(t / 2),
     ['M1 uses cos x = 1 - 2sin^2 (x/2)', 'M1 uses sin x = 2 sin (x/2) cos (x/2)', 'A1* 2sin^2 (x/2)/(2 sin (x/2) cos (x/2)) = tan (x/2) cso'],
     'x ≠ nπ, n ∈ ℤ', None),
    (lambda v: 'sin(%s + y) sin(%s - y)' % (v, v), lambda v: 'sin^2 %s - sin^2 y' % v,
     lambda t: S(t + 0.7) * S(t - 0.7), lambda t: S(t) ** 2 - S(0.7) ** 2,
     ['M1 expands both with the compound angle formulae', 'M1 multiplies: sin^2 x cos^2 y - cos^2 x sin^2 y', 'M1 replaces cos^2 by 1 - sin^2', 'A1* sin^2 x - sin^2 y cso'],
     '', None),
    (lambda v: 'cos(%s + y) cos(%s - y)' % (v, v), lambda v: 'cos^2 %s - sin^2 y' % v,
     lambda t: C(t + 0.7) * C(t - 0.7), lambda t: C(t) ** 2 - S(0.7) ** 2,
     ['M1 expands both with the compound angle formulae', 'M1 multiplies: cos^2 x cos^2 y - sin^2 x sin^2 y', 'M1 replaces cos^2 y by 1 - sin^2 y and sin^2 x by 1 - cos^2 x', 'A1* cos^2 x - sin^2 y cso'],
     '', None),
    (lambda v: 'tan(%s + π/4)' % v, lambda v: '(1 + tan %s)/(1 - tan %s)' % (v, v),
     lambda t: TN(t + math.pi / 4), lambda t: (1 + TN(t)) / (1 - TN(t)),
     ['M1 uses tan(A + B) = (tan A + tan B)/(1 - tan A tan B)', 'B1 tan (π/4) = 1', 'A1* (tan x + 1)/(1 - tan x) cso'],
     '', None),
    (lambda v: '(sin %s + sin %s)/(1 + cos %s + cos %s)' % (v, A(2, v), v, A(2, v)), lambda v: 'tan %s' % v,
     lambda t: (S(t) + S(2 * t)) / (1 + C(t) + C(2 * t)), lambda t: TN(t),
     ['M1 uses sin 2x = 2 sin x cos x and cos 2x = 2cos^2 x - 1', 'M1 factorises: sin x(1 + 2cos x) over cos x(1 + 2cos x)', 'A1* cancels (1 + 2cos x) to give tan x cso'],
     'where defined', 'tan'),
    (lambda v: 'sin 3%s' % v if False else 'cos %s - cos 3%s' % (v, v) if False else '(sin %s + sin 3%s)/(cos %s + cos 3%s)' % (v, v, v, v), lambda v: 'tan 2%s' % v,
     lambda t: (S(t) + S(3 * t)) / (C(t) + C(3 * t)), lambda t: TN(2 * t),
     ['M1 writes 3x = 2x + x and x = 2x - x and expands with the compound angle formulae', 'M1 numerator 2 sin 2x cos x, denominator 2 cos 2x cos x', 'A1* cancels 2 cos x to give tan 2x cso'],
     'where defined', 'tan_2'),
]


def check_identity(lf, rf):
    n = 0
    for i in range(1, 200):
        t = -3 + i * 0.0331
        try:
            a, b = lf(t), rf(t)
        except ZeroDivisionError:
            continue
        if abs(a) > 1e6 or abs(b) > 1e6: continue
        assert abs(a - b) < 1e-7 * max(1, abs(a)), (t, a, b)
        n += 1
    assert n > 100


def fdeg(v):
    if abs(v - round(v)) < 1e-6: return str(int(round(v)))
    return '%.1f' % v


def solve_deg(lf, c, lo, hi, m, shift=0):
    """roots in degrees of lf(m(θ) + shift) = c for lo < θ < hi (open), with lf defined; fine scan + bisection"""
    D = math.pi / 180
    def g(th):
        try:
            v = lf(m * th * D + shift * D)
        except ZeroDivisionError:
            return float('nan')
        return v - c if abs(v) < 1e7 else float('nan')
    out = []
    N = 72000
    xs = [lo + (hi - lo) * i / N for i in range(1, N)]
    for p, q in zip(xs, xs[1:]):
        gp, gq = g(p), g(q)
        if gp != gp or gq != gq: continue
        if gp == 0: out.append(p); continue
        if gp * gq < 0:
            a, b = p, q
            for _ in range(60):
                mm = (a + b) / 2
                if g(a) * g(mm) <= 0: b = mm
                else: a = mm
            r = (a + b) / 2
            if abs(g(r)) < 1e-6: out.append(r)
    return out


# ---------------------------------------------------------------- spec 5.8: prove an identity (B)
def f_prove():
    out = []
    for i, (lt, rt, lf, rf, sch, restr, kind) in enumerate(IDS):
        check_identity(lf, rf)
        v = 'x' if i % 3 else 'θ'
        lhs, rhs = lt(v), rt(v)
        sch_v = [s_.replace(' x', ' ' + v).replace('x)', v + ')').replace('(x', '(' + v).replace('2x', A(2, v)).replace('x/2', v + '/2') for s_ in sch]
        rr = (',   ' + restr.replace('x', v)) if restr and restr != 'where defined' else ''
        q_ = 'Prove that\n%s ≡ %s%s' % (lhs, rhs, rr)
        scheme = [[s_.split(' ', 1)[0], s_.split(' ', 1)[1]] for s_ in sch_v]
        out.append(item(PROVE, 1640 if len(scheme) <= 3 else 1660, q_, scheme=scheme, expl='Start from the more complicated side, write everything in sin and cos (or use the double angle and compound angle formulae), simplify, and finish on the other side exactly.', source='Spec 5.8 (prove a trig identity; the spec\'s cos x cos 2x + sin x sin 2x ≡ cos x form; layout of 2021 Nov P1 Q10(a))', tpl='mks_trig_prove3' if len(scheme) <= 3 else 'mks_trig_prove4'))
    return out


# ---------------------------------------------------------------- spec 5.8 + 5.7: prove, then hence solve (A)
HENCE = {
    'tan': [(2, 0, 0, 180, 3), (1, 30, 0, 360, -2), (2, 0, 0, 180, -0.5), (1, -20, 0, 360, 4), (3, 0, 0, 180, 1)],
    'cos': [(2, 0, 0, 360, 0.3), (1, 40, 0, 360, -0.6)],
    'cosec2': [(1, 0, 0, 180, 5), (1, 0, 0, 180, 3), (2, 0, 0, 90, 4)],
    'cot2': [(1, 0, 0, 180, 3), (1, 0, 0, 180, -1)],
    'sin2m': [(1, 0, 0, 360, 0.4), (1, 0, 0, 180, 1.5)],
    'cos2': [(1, 0, 0, 180, 0.2), (1, 0, 0, 360, -0.7), (1, 15, 0, 180, 0.5)],
    'sec': [(1, 0, 0, 360, 3), (1, 0, 0, 360, -2.5)],
    'sec2': [(1, 0, 0, 180, 4), (2, 0, 0, 180, 3)],
    'tan2': [(1, 0, 0, 180, 5), (2, 0, 0, 180, 3)],
    'tan_2': [(1, 0, 0, 180, 2), (1, 0, 0, 180, -3)],
}


def f_hence():
    out = []
    for i, (lt, rt, lf, rf, sch, restr, kind) in enumerate(IDS):
        if kind not in HENCE: continue
        for m, sh, lo, hi, c in HENCE[kind]:
            fac = [1, 1.5, 2, 0.5][i % 4] if kind not in ('cos', 'cos2', 'sin2m') else [1, 0.5][i % 2]
            c = c * fac
            if c == int(c): c = int(c)
            ang = A(m, 'θ')
            if sh: ang = '%s %s %d°' % (ang, '+' if sh > 0 else '-', abs(sh))
            arg = ang if (m == 1 and not sh) else '(%s)' % ang
            lhs_h = lt(arg)
            # tidy "cos (2θ)" -> "cos 2θ" and doubled multiples "2(2θ)" -> "4θ"
            lhs_h = re.sub(r'(\d+)\((\d*)θ\)', lambda mo: A(int(mo.group(1)) * int(mo.group(2) or 1), 'θ'), lhs_h)
            lhs_h = re.sub(r'(\d+)θ\b', lambda mo: mo.group(0), lhs_h)
            lhs_h = re.sub(r'(sin|cos|tan|cot|sec|cosec)(\^2)? \((\d*θ)\)', r'\1\2 \3', lhs_h)
            ctxt = fdeg(c) if c != int(c) else str(int(c))
            eq = '%s = %s' % (lhs_h, ctxt)
            sols = solve_deg(lf, c, lo, hi, m, sh)
            if not sols or len(sols) > 6: continue
            if any(abs(s_ * 10 - math.floor(s_ * 10) - 0.5) < 0.02 for s_ in sols): continue
            # lost roots: solutions of the simplified rhs that are not allowed in the lhs
            rsols = solve_deg(rf, c, lo, hi, m, sh)
            lost = [r for r in rsols if all(abs(r - s_) > 1e-4 for s_ in sols)]
            ans = ', '.join(fdeg(s_) for s_ in sorted(sols))
            v = 'x'
            lhs, rhs = lt(v), rt(v)
            rr = (',   ' + restr) if restr and restr != 'where defined' else ''
            scheme_a = [[s_.split(' ', 1)[0], s_.split(' ', 1)[1]] for s_ in sch]
            red = rt(arg)
            red = re.sub(r'(\d+)\((\d*)θ\)', lambda mo: A(int(mo.group(1)) * int(mo.group(2) or 1), 'θ'), red)
            red = re.sub(r'(sin|cos|tan|cot|sec|cosec)(\^2)? \((\d*θ)\)', r'\1\2 \3', red)
            parts = [('Prove that\n%s ≡ %s%s' % (lhs, rhs, rr), scheme_a),
                     ('Hence solve, for %d° < θ < %d°, the equation\n%s\ngiving your answers to one decimal place where appropriate.' % (lo, hi, eq),
                      [['M1', 'uses part (a): %s = %s' % (red, ctxt)],
                       ['dM1', 'finds a principal value and uses the period to find further values of %s' % ang],
                       ['A1', 'one correct value of θ'],
                       ['A1', 'θ = %s only%s' % (ans, '' if not lost else ' (any value making the original expression undefined is excluded)')]])]
            out.append(item(PROVE, 1760, NC, parts=parts, source='Spec 5.8 (prove, then hence solve in a multiple angle; layout of 2020 Nov P1 Q12)', tpl='mks_trig_hence_%d' % i,
                            expl='Part (a) turns the left side into %s, so the equation becomes %s = %s. Solve for the angle %s over the stretched interval, then divide back to θ: %s.' % (rhs, red, ctxt, ang, ans)))
    return out


FAMILIES = [f_prove, f_hence]
TPL_RATE = {'mks_trig_prove3': 1640, 'mks_trig_prove4': 1660, 'mks_trig_hence': 1760}
# one family per identity, so a paper can use several of these (it takes at most 2 from a family)
TPL_RATE.update({'mks_trig_hence_%d' % i: 1760 for i in range(len(IDS))})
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
