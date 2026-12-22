"""Maths mock bank: 1.10.2 Vector operations (22 Dec 2026).
No real 9MA0 question is tagged 1.10.2 on its own: the vector-geometry reals (2021 Nov P1 Q6, 2022 P1 Q9, 2026 P2 Q7,
2023 P2 Q6, 2024 P2 Q7) are twinned in 1.10.4 and 1.10.3. So this topic is spec 10.3 / 10.5 fill
(docs/maths-spec-coverage.md): "add vectors diagrammatically and perform the algebraic operations of vector addition
and multiplication by scalars, and understand their geometrical interpretations", and "use vectors to solve problems
in pure mathematics". Layouts follow those reals (triangle OAB with vec(OA) = a, vec(OB) = b):
- |a + λb| = √N: the quadratic in λ;
- triangle OAB with ratio points: vectors in terms of a and b;
- vec(OC) = pa + qb with p + q = 1: show C lies on AB and give AC : CB;
- a, b not parallel: two combinations parallel, find k (quadratic);
- a, b not parallel: equate coefficients to find λ and μ;
- lines in triangle OAB meet at X: λ, μ and the ratio OX : XQ (A).
Every answer is checked exactly with Fractions."""
import math
from fractions import Fraction as Fr
from core import Q, text_key
from t_mock1104 import vt, F

T = '1.10.2 Vector operations'
CV, VG = 'Combining vectors', 'Vector geometry'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_): return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def co(c):
    c = Fr(c)
    if c == 1: return ''
    if c.denominator == 1: return str(c.numerator)
    return '(%d/%d)' % (c.numerator, c.denominator)


def lin(ca, cb, na='a', nb='b'):
    """ca a + cb b with exam signs, e.g. '-(1/2)a + 3b'."""
    out = ''
    for c, n in ((Fr(ca), na), (Fr(cb), nb)):
        if c == 0: continue
        t = co(abs(c)) + n
        out += (('-' if c < 0 else '') + t) if not out else (' - ' if c < 0 else ' + ') + t
    return out or '0'


def ratio(m, n):
    g = math.gcd(m, n); return '%d : %d' % (m // g, n // g)


def frac_ratio(x):
    """x = OX/OQ in (0,1): OX : XQ."""
    x = Fr(x); return ratio(x.numerator, x.denominator - x.numerator)


# ---------------------------------------------------------------- |a + λb| = √N
def f_modlam():
    out = []
    import itertools
    picks = [((1, -1, 2), 1, (3, -2)), ((2, 1, -1), -1, (2, -3)), ((1, 2, 2), 2, (4, -2)), ((2, -1, 2), -2, (1, -3)), ((1, 1, -1), 3, (4, -1)),
             ((3, -1, 1), 1, (2, -1)), ((1, -2, 1), -1, (1, -2)), ((2, 2, -1), 1, (3, -2)), ((1, 3, -1), -2, (1, -3)), ((2, -1, -1), 2, (3, -1))]
    for b, S, (l1, l2) in picks:
        assert l1 + l2 == S
        A = sum(x * x for x in b)
        if (A * S) % 2: continue
        target = -A * S // 2
        a = next(v for v in itertools.product((3, -2, 4, 1, -3, 2, 5, -1, 0), repeat=3)
                 if sum(x * y for x, y in zip(v, b)) == target and v.count(0) == 0 and len(set(map(abs, v))) == 3 and v != b)
        B = 2 * sum(x * y for x, y in zip(a, b)); C = sum(x * x for x in a)
        N = C - A * l1 * l2
        if N <= 0: continue
        for l in (l1, l2):
            assert sum((x + l * y) ** 2 for x, y in zip(a, b)) == N
        q_ = 'The vectors a and b are given by\na = %s\nb = %s\nGiven that |a + λb| = √%d, where λ is a constant,\nfind the possible values of λ.' % (vt(a), vt(b), N)
        lo, hi = sorted((l1, l2))
        def tm(x, y): return '(%s %s %sλ)' % (F(x), '+' if y >= 0 else '-', str(abs(y)) if abs(y) != 1 else '')
        scheme = [['M1', 'a + λb = ' + ' + '.join(tm(x, y) + u for x, y, u in zip(a, b, 'ijk'))],
                  ['M1', 'forms ' + ' + '.join(tm(x, y) + '^2' for x, y in zip(a, b)) + ' = %d' % N],
                  ['M1', '%dλ^2 %s %dλ %s %d = 0, solves' % (A, '+' if B >= 0 else '-', abs(B), '+' if C - N >= 0 else '-', abs(C - N))],
                  ['A1', 'λ = %d or λ = %d' % (lo, hi)]]
        out.append(item(CV, 1620, q_, scheme=scheme, source='Spec 10.3 (magnitude of a combination; layout of 2018 P2 Q2)', tpl='mks_v2_modlam',
                        expl='Square the magnitude: %dλ^2 %s %dλ + %d = %d, so %dλ^2 %s %dλ %s %d = 0, giving λ = %d or λ = %d.' % (
                            A, '+' if B >= 0 else '-', abs(B), C, N, A, '+' if B >= 0 else '-', abs(B), '+' if C - N >= 0 else '-', abs(C - N), lo, hi)))
    return out


# ---------------------------------------------------------------- triangle with ratio points
def f_triangle():
    out = []
    for (m1, n1), (m2, n2) in [((1, 2), (1, 1)), ((2, 1), (1, 3)), ((3, 1), (2, 3)), ((1, 3), (3, 1)), ((2, 3), (1, 2)), ((1, 1), (2, 1)), ((3, 2), (1, 4)),
                               ((1, 4), (3, 2)), ((2, 5), (1, 1)), ((4, 1), (2, 1))]:
        # P on OA with OP : PA = m1 : n1 ; Q on AB with AQ : QB = m2 : n2
        p = Fr(m1, m1 + n1); t = Fr(m2, m2 + n2)
        OP = (p, 0); AB = (-1, 1); OQ = (1 - t, t); PQ = (1 - t - p, t); BP = (p, -1)
        q_ = 'In the triangle OAB, vec(OA) = a and vec(OB) = b.\nThe point P lies on OA such that OP : PA = %d : %d\nThe point Q lies on AB such that AQ : QB = %d : %d' % (m1, n1, m2, n2)
        parts = [('Find vec(AB) in terms of a and b.', [['B1', 'vec(AB) = b - a']]),
                 ('Find vec(OQ) in terms of a and b, giving your answer in simplest form.', [['M1', 'vec(OQ) = vec(OA) + %svec(AB)' % (co(t) + ' ' if co(t) else '')], ['A1', 'vec(OQ) = ' + lin(*OQ)]]),
                 ('Find vec(PQ) in terms of a and b, giving your answer in simplest form.', [['M1', 'vec(PQ) = vec(PO) + vec(OQ) = -%sa + vec(OQ)' % co(p)], ['A1', 'vec(PQ) = ' + lin(*PQ)]]),
                 ('Find vec(BP) in terms of a and b.', [['B1', 'vec(BP) = ' + lin(*BP)]])]
        out.append(item(VG, 1600, q_, parts=parts, source='Spec 10.3 (vector geometry; layout of 2022 P1 Q9)', tpl='mks_v2_triangle',
                        expl='vec(AB) = b - a. Q is %s of the way along AB, so vec(OQ) = a + %s(b - a) = %s. vec(OP) = %sa, so vec(PQ) = %s and vec(BP) = %s.' % (
                            F(t), co(t) or '1', lin(*OQ), co(p), lin(*PQ), lin(*BP))))
    return out


# ---------------------------------------------------------------- C on AB from vec(OC)
def f_onab():
    out = []
    for s_, t_ in [((1, 4)), ((2, 3)), ((3, 2)), ((1, 3)), ((3, 4)), ((2, 5)), ((4, 3)), ((5, 2))]:
        t = Fr(s_, s_ + t_)  # AC = t AB, so OC = (1-t)a + t b
        OC = (1 - t, t); AC = (-t, t); CB = (-(1 - t), 1 - t)
        q_ = 'Relative to a fixed origin O, the points A and B have position vectors a and b respectively, where a and b are not parallel.\nThe point C has position vector %s' % lin(*OC)
        parts = [('Find vec(AC) and vec(CB) in terms of a and b.', [['M1', 'vec(AC) = vec(OC) - vec(OA)'], ['A1', 'vec(AC) = %s, vec(CB) = %s' % (lin(*AC), lin(*CB))]]),
                 ('Hence show that C lies on the line segment AB, and find the ratio AC : CB.', [['M1', 'vec(AC) = %svec(CB) %s' % (co(t / (1 - t)) + ' ' if co(t / (1 - t)) else '', 'so AC is parallel to CB with C common')],
                                                                                                    ['A1', 'AC : CB = ' + ratio(s_, t_)]])]
        out.append(item(VG, 1640, q_, parts=parts, source='Spec 10.3 (geometrical interpretation; layout of 2022 P1 Q9)', tpl='mks_v2_onab',
                        expl='vec(AC) = %s = %s(b - a) and vec(CB) = %s = %s(b - a). They are parallel and share C, so A, C and B are collinear, with AC : CB = %s.' % (
                            lin(*AC), F(t), lin(*CB), F(1 - t), ratio(s_, t_))))
    return out


# ---------------------------------------------------------------- not parallel: two combinations parallel
def f_nonpar():
    out = []
    # (k + p)a + q b parallel to r a + (k + s) b  =>  (k+p)(k+s) = q r
    for p, q, r, s in [(-1, 4, 3, 3), (2, 6, 1, -3), (1, 5, 2, 4), (-2, 3, 4, 2), (3, 2, 5, -1), (0, 8, 2, 2), (-3, 6, 2, 1), (1, 3, 4, -2), (2, 4, 6, 1), (-1, 2, 9, 2)]:
        # k^2 + (p+s)k + ps - qr = 0
        bq, cq = p + s, p * s - q * r
        D = bq * bq - 4 * cq
        r_ = math.isqrt(D) if D >= 0 else -1
        if r_ * r_ != D: continue
        ks = sorted({Fr(-bq + r_, 2), Fr(-bq - r_, 2)})
        if any(k.denominator != 1 for k in ks) or len(ks) < 2: continue
        if any(k + p == 0 or k + s == 0 for k in ks): continue
        for k in ks: assert (k + p) * (k + s) == q * r
        def kterm(c): return 'k' if c == 0 else '(k %s %d)' % ('+' if c > 0 else '-', abs(c))
        u = '%sa + %db' % (kterm(p), q); v = '%sa + %sb' % (r if r != 1 else '', kterm(s))
        q_ = 'The vectors a and b are not parallel.\nGiven that the vectors %s and %s are parallel, where k is a constant,\nfind the possible values of k.' % (u, v)
        quad = 'k^2 %s %s %s' % ('+' if bq >= 0 else '-', (str(abs(bq)) if abs(bq) != 1 else '') + 'k', ('+ %d' % cq) if cq >= 0 else ('- %d' % -cq))
        if bq == 0: quad = 'k^2 %s' % (('+ %d' % cq) if cq >= 0 else ('- %d' % -cq))
        scheme = [['M1', '%s = μ(%s) for a scalar μ'.replace('%s = ', '(%s) = ' if False else '%s = ') % (u, v)], ['M1', 'compares coefficients: %s = %sμ and %d = μ%s' % (kterm(p).strip('()'), r if r != 1 else '', q, kterm(s))],
                  ['M1', 'eliminates μ: %s%s = %d, so %s = 0' % (kterm(p), kterm(s), q * r, quad)], ['A1', 'k = %d or k = %d' % (ks[0], ks[1])]]
        out.append(item(CV, 1680, q_, scheme=scheme, source='Spec 10.3 (parallel vectors, scalar multiples; layout of 2022 P1 Q9)', tpl='mks_v2_nonpar',
                        expl='Parallel means one is a scalar multiple of the other. Since a and b are not parallel the coefficients must match: %s = %dμ and %d = μ%s, so %s%s = %d, i.e. %s = 0, giving k = %d or k = %d.' % (
                            kterm(p), r, q, kterm(s), kterm(p), kterm(s), q * r, quad, ks[0], ks[1])))
    return out


# ---------------------------------------------------------------- not parallel: equate coefficients
def f_equate():
    out = []
    # (αλ + βμ) a + (γλ + δμ) b = e a + f b
    for al, be, ga, de, lam, mu in [(2, 1, 1, -3, 3, -1), (1, 2, 3, -1, 2, 1), (3, -1, 1, 2, -1, 2), (1, 1, 2, -1, 4, -2), (2, -3, 1, 1, 1, 3),
                                    (4, 1, -1, 2, 1, -3), (1, -2, 3, 1, -2, -1), (3, 2, 2, -1, 2, -1), (2, 1, -3, 2, -1, 4), (1, 3, 2, 1, 3, -1)]:
        e = al * lam + be * mu; f = ga * lam + de * mu
        if al * de - be * ga == 0: continue
        def c2(x, y): return lin(x, y, 'λ', 'μ')
        q_ = 'The vectors a and b are not parallel.\nGiven that\n(%s)a + (%s)b = %s\nwhere λ and μ are constants,\nfind the value of λ and the value of μ.' % (c2(al, be), c2(ga, de), lin(e, f))
        scheme = [['M1', 'equates coefficients: %s = %d and %s = %d' % (c2(al, be), e, c2(ga, de), f)], ['M1', 'solves simultaneously'], ['A1', 'λ = %d, μ = %d' % (lam, mu)]]
        out.append(item(CV, 1600, q_, scheme=scheme, source='Spec 10.3 (algebraic operations on vectors; layout of 2021 Nov P1 Q6)', tpl='mks_v2_equate',
                        expl='a and b are not parallel, so the coefficients of a and of b must each match: %s = %d and %s = %d, giving λ = %d and μ = %d.' % (c2(al, be), e, c2(ga, de), f, lam, mu)))
    return out


# ---------------------------------------------------------------- intersection in triangle OAB (A)
def f_meet():
    out = []
    for (m1, n1), (m2, n2) in [((1, 1), (1, 2)), ((2, 1), (1, 1)), ((1, 2), (1, 1)), ((3, 1), (1, 2)), ((2, 1), (1, 3)), ((1, 1), (2, 1)), ((3, 2), (1, 1)), ((1, 3), (1, 1))]:
        # P on OA with OP:PA = m1:n1, Q on AB with AQ:QB = m2:n2. Lines OQ and BP meet at X.
        p = Fr(m1, m1 + n1); t = Fr(m2, m2 + n2)
        OQ = (1 - t, t)
        # λ OQ = OB + μ BP = (μ p, 1 - μ)
        # λ(1-t) = μ p ; λ t = 1 - μ  =>  μ = λ(1-t)/p, λ t = 1 - λ(1-t)/p
        lam = 1 / (t + (1 - t) / p); mu = lam * (1 - t) / p
        assert lam * (1 - t) == mu * p and lam * t == 1 - mu and 0 < lam < 1 and 0 < mu < 1
        q_ = 'In the triangle OAB, vec(OA) = a and vec(OB) = b.\nThe point P lies on OA such that OP : PA = %d : %d\nThe point Q lies on AB such that AQ : QB = %d : %d\nThe lines OQ and BP meet at the point X.' % (m1, n1, m2, n2)
        parts = [('Find vec(OQ) and vec(BP) in terms of a and b.', [['M1', 'vec(OQ) = vec(OA) + %svec(AB)' % (co(t) + ' ' if co(t) else '')], ['A1', 'vec(OQ) = %s and vec(BP) = %s' % (lin(*OQ), lin(p, -1))]]),
                 ('Given that vec(OX) = λ vec(OQ) and vec(BX) = μ vec(BP), find the value of λ and the value of μ.',
                  [['M1', 'vec(OX) = vec(OB) + μ vec(BP) = %s'.replace('%s', lin(0, 1) + ' + μ(' + lin(p, -1) + ')')],
                   ['M1', 'equates coefficients of a and b: %sλ = %sμ and %sλ = 1 - μ' % (co(1 - t), co(p), co(t))],
                   ['A1', 'λ = %s, μ = %s' % (F(lam), F(mu))]]),
                 ('Hence find the ratio OX : XQ', [['B1ft', 'OX : XQ = ' + frac_ratio(lam)]])]
        out.append(item(VG, 1760, q_, parts=parts, source='Spec 10.5 (vectors to solve problems; layout of 2022 P1 Q9 / 2026 P2 Q7)', tpl='mks_v2_meet',
                        expl='vec(OQ) = %s. Going O to B then along BP: vec(OX) = b + μ(%s). Matching coefficients with λ(%s): %sλ = %sμ and %sλ = 1 - μ, so λ = %s and μ = %s, and OX : XQ = %s.' % (
                            lin(*OQ), lin(p, -1), lin(*OQ), co(1 - t), co(p), co(t), F(lam), F(mu), frac_ratio(lam))))
    return out


FAMILIES = [f_modlam, f_triangle, f_onab, f_nonpar, f_equate, f_meet]
TPL_RATE = {'mks_v2_modlam': 1620, 'mks_v2_triangle': 1600, 'mks_v2_onab': 1640, 'mks_v2_nonpar': 1680, 'mks_v2_equate': 1600, 'mks_v2_meet': 1760}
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
