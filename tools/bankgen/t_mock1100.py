"""Maths mock bank: 1.10.0 Vectors in 2D and 3D (22 Dec 2026).
No real 9MA0 question is tagged 1.10.0 on its own: column vectors and i, j, k notation sit inside the vector
questions twinned in 1.10.1, 1.10.3 and 1.10.4. So this topic is spec 10.1 / 10.3 fill (docs/maths-spec-coverage.md):
"use vectors in two dimensions and in three dimensions", column vectors and i, j (and k) unit vectors, and the
algebraic operations of addition and multiplication by scalars, parallel vectors. Layouts follow the short vector
parts of the real papers (2023 P1 Q3, 2018 P2 Q2):
- a, b and c in i, j, k form: a combination such as 2a - 3b + c and its magnitude;
- p a + q b = a given vector: the scalars p and q from the components (with a check on the third);
- a = 2i + pj - 6k parallel to b: the unknown components;
- a + λb with a zero component, or a + λb parallel to a coordinate axis;
- a column vector written in i, j, k form and back, then a resultant and a scalar multiple.
Every answer is checked exactly with Fractions."""
import math
from fractions import Fraction as Fr
from core import Q, text_key
from t_mock1104 import vt, F

T = '1.10.0 Vectors in 2D and 3D'
PV, VA = 'Parallel vectors', 'Vector arithmetic'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_): return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def add(*vs): return tuple(sum(c) for c in zip(*vs))
def mul(k, v): return tuple(Fr(k) * c for c in v)
def n2(v): return sum(Fr(c) ** 2 for c in v)


def surd(n):
    n = int(n)
    k, m = 1, n
    for f in range(2, int(math.isqrt(n)) + 1):
        while m % (f * f) == 0:
            m //= f * f; k *= f
    if m == 1: return str(k)
    return ('√%d' % m) if k == 1 else '%d√%d' % (k, m)


def comb_txt(cs, names):
    out = ''
    for c, nm in zip(cs, names):
        if c == 0: continue
        t = ('' if abs(c) == 1 else str(abs(c))) + nm
        out += (('-' if c < 0 else '') + t) if not out else (' - ' if c < 0 else ' + ') + t
    return out


# ---------------------------------------------------------------- combination and magnitude
def f_combo():
    out = []
    for a, b, c, (p, q, r) in [((2, -1, 3), (1, 2, -2), (0, 4, 1), (2, -3, 1)), ((3, 0, -1), (-1, 2, 4), (2, 1, 0), (1, 2, -1)), ((1, 4, -2), (2, -1, 1), (-3, 0, 2), (3, 1, 1)),
                                 ((4, -2, 1), (1, 1, -3), (0, -1, 2), (1, -2, 3)), ((-2, 3, 5), (3, -1, 2), (1, 2, -4), (2, 1, 1)), ((5, 1, -2), (2, 3, 0), (-1, -2, 3), (1, -1, 2)),
                                 ((1, -3, 2), (-2, 1, 4), (3, 0, -1), (3, 2, -1)), ((2, 2, -1), (0, -3, 2), (1, 1, 1), (2, -1, -3)), ((3, -2, 4), (1, 0, -2), (-2, 5, 1), (1, 3, 1)),
                                 ((0, 5, -3), (2, -1, 1), (4, 2, 0), (2, 1, -1))]:
        v = add(mul(p, a), mul(q, b), mul(r, c))
        L2 = n2(v)
        q_ = 'Relative to a fixed origin O, the vectors a, b and c are given by\na = %s\nb = %s\nc = %s' % (vt(a), vt(b), vt(c))
        parts = [('Find %s' % comb_txt((p, q, r), ('a', 'b', 'c')), [['M1', 'a correct method for at least two components'], ['A1', vt(v)]]),
                 ('Find |%s|, giving your answer as a simplified surd.' % comb_txt((p, q, r), ('a', 'b', 'c')), [['M1', '√(%s)' % ' + '.join('(%s)^2' % F(x) for x in v)], ['A1', surd(L2)]])]
        out.append(item(VA, 1600, q_, parts=parts, source='Spec 10.1 (vectors in three dimensions, i, j, k; layout of 2023 P1 Q3)', tpl='mks_v0_combo',
                        expl='%s = %s, so its magnitude is √%d = %s.' % (comb_txt((p, q, r), ('a', 'b', 'c')), vt(v), L2, surd(L2))))
    return out


# ---------------------------------------------------------------- pa + qb = given
def f_scalars():
    out = []
    for a, b, (p, q) in [((2, -1, 3), (1, 4, -1), (3, -2)), ((1, 2, 0), (3, -1, 2), (2, 1)), ((4, 1, -2), (1, -3, 1), (-1, 3)), ((3, 0, 1), (-1, 2, 5), (2, 3)),
                         ((1, -2, 4), (2, 1, -1), (4, -1)), ((5, 2, -1), (2, 1, 3), (1, -2)), ((2, 3, 1), (1, -1, 2), (-2, 5)), ((-1, 4, 2), (3, 1, -2), (2, 2)),
                         ((3, -1, -2), (1, 2, 4), (3, -1)), ((1, 1, 1), (2, -3, 1), (5, 2))]:
        v = add(mul(p, a), mul(q, b))
        # solve from the first two components, check the third
        d = a[0] * b[1] - a[1] * b[0]
        ps = Fr(v[0] * b[1] - v[1] * b[0], d); qs = Fr(a[0] * v[1] - a[1] * v[0], d)
        assert (ps, qs) == (p, q) and ps * a[2] + qs * b[2] == v[2]
        q_ = 'The vectors a and b are given by\na = %s\nb = %s\nGiven that pa + qb = %s, where p and q are constants,' % (vt(a), vt(b), vt(v))
        parts = [('find the value of p and the value of q.', [['M1', 'forms two equations from the i and j components'], ['M1', 'solves them simultaneously'], ['A1', 'p = %d, q = %d' % (p, q)]]),
                 ('show that your values are consistent with the k component.', [['B1', '%d(%s) %s %d(%s) = %s' % (p, F(a[2]), '+' if q >= 0 else '-', abs(q), F(b[2]), F(v[2]))]])]
        out.append(item(VA, 1620, q_, parts=parts, source='Spec 10.1 / 10.3 (algebraic operations on vectors; layout of 2018 P2 Q2)', tpl='mks_v0_scalars',
                        expl='i: %dp + %dq = %s and j: %dp + %dq = %s give p = %d, q = %d. The k components agree: %d × %s + %d × %s = %s.' % (
                            a[0], b[0], F(v[0]), a[1], b[1], F(v[1]), p, q, p, F(a[2]), q, F(b[2]), F(v[2]))))
    return out


# ---------------------------------------------------------------- parallel with unknown components
def f_parallel():
    out = []
    for a, k, unk in [((2, 3, -6), Fr(-3, 2), (1, 2)), ((1, -2, 4), 3, (0, 2)), ((4, -1, 2), Fr(1, 2), (1, 2)), ((-3, 6, 1), -2, (0, 1)), ((2, 5, -1), 4, (1, 2)),
                      ((6, -3, 9), Fr(2, 3), (0, 2)), ((1, 1, -3), -5, (1, 2)), ((5, 0, -2), 3, (0, 2)), ((-2, 4, 6), Fr(-1, 2), (0, 1)), ((3, -4, 1), 2, (1, 2))]:
        b = mul(k, a)
        if any(c.denominator != 1 for c in b): continue
        # hide components: in a, the unknown index unk[0] is 'p'; in b, unk[1] is 'q'
        i1, i2 = unk
        def txt(v, idx, name):
            parts = []
            for j, (c, u) in enumerate(zip(v, 'ijk')):
                if j == idx:
                    parts.append((None, name + u))
                elif c != 0:
                    parts.append((c, u))
            out_ = ''
            for c, u in parts:
                if c is None: t = u; out_ += t if not out_ else ' + ' + t; continue
                t = ('' if abs(c) == 1 else F(abs(c))) + u
                out_ += (('-' if c < 0 else '') + t) if not out_ else (' - ' if c < 0 else ' + ') + t
            return out_
        at = txt(a, i1, 'p'); bt = txt(b, i2, 'q')
        pv, qv = a[i1], b[i2]
        q_ = 'The vectors\na = %s\nb = %s\nwhere p and q are constants, are parallel.' % (at, bt)
        ref = [j for j in range(3) if j not in (i1, i2)][0]
        scheme = [['M1', 'uses b = λa with the %s components: λ = %s' % ('ijk'[ref], F(k))], ['A1', 'p = %s' % F(pv)], ['A1', 'q = %s' % F(qv)]]
        out.append(item(PV, 1600, q_ + '\nFind the value of p and the value of q.', scheme=scheme, source='Spec 10.3 (parallel vectors; layout of 2018 P2 Q2)', tpl='mks_v0_parallel',
                        expl='Parallel means b = λa. The %s components give %s = %sλ, so λ = %s, p = %s and q = %s.' % ('ijk'[ref], F(b[ref]), F(a[ref]), F(k), F(pv), F(qv))))
    return out


# ---------------------------------------------------------------- a + λb with a zero component / parallel to an axis
def f_lambda():
    out = []
    for a, b in [((3, -2, 5), (1, 4, -1)), ((2, 6, -1), (-1, 2, 3)), ((4, -3, 2), (2, 1, -4)), ((-5, 2, 4), (2, -1, 1)), ((1, 8, -3), (3, -2, 1)),
                 ((6, 1, -2), (-2, 3, 1)), ((2, -4, 6), (1, 2, -3)), ((-3, 5, 1), (1, -1, 2))]:
        # λ to kill the k component
        lam = Fr(-a[2], b[2])
        v = add(a, mul(lam, b))
        assert v[2] == 0
        # μ to make a + μb parallel to i + j, i.e. x = y component
        if a[0] - a[1] == 0 or b[0] == b[1]: continue
        mu = Fr(a[1] - a[0], b[0] - b[1])
        w = add(a, mul(mu, b))
        assert w[0] == w[1]
        q_ = 'The vectors a and b are given by\na = %s\nb = %s' % (vt(a), vt(b))
        parts = [('Find the value of λ for which a + λb has no k component, and write down a + λb for this value.', [['M1', '%s + %sλ = 0' % (F(a[2]), F(b[2]))], ['A1', 'λ = %s'], ['A1', vt(v)]]),
                 ('Find the value of μ for which the i and j components of a + μb are equal.', [['M1', '%s + %sμ = %s + %sμ' % (F(a[0]), F(b[0]), F(a[1]), F(b[1]))], ['A1', 'μ = %s' % F(mu)]])]
        parts[0][1][1][1] = 'λ = %s' % F(lam)
        out.append(item(VA, 1610, q_, parts=parts, source='Spec 10.1 / 10.3 (algebraic operations on vectors; layout of 2018 P2 Q2)', tpl='mks_v0_lambda',
                        expl='The k component of a + λb is %s + %sλ, zero when λ = %s, giving %s. Equal i and j components: %s + %sμ = %s + %sμ, so μ = %s.' % (
                            F(a[2]), F(b[2]), F(lam), vt(v), F(a[0]), F(b[0]), F(a[1]), F(b[1]), F(mu))))
    return out


# ---------------------------------------------------------------- 2D: column/ij, resultant
def f_2d():
    out = []
    for F1, F2, k in [((3, -2), (5, 6), 2), ((-4, 1), (2, 7), 3), ((6, 2), (-1, -5), 2), ((1, -3), (4, 7), 4), ((-2, -5), (8, 1), 3), ((7, 0), (-3, 4), 2),
                      ((2, 5), (-6, 3), 3), ((-1, 4), (5, -1), 2)]:
        R = add(F1, F2)
        Lr = n2(R)
        kR = mul(k, R)
        q_ = 'In this question i and j are perpendicular unit vectors.\nThe vectors p and q are given by p = %s and q = %s' % (vt(F1, 'ij'), vt(F2, 'ij'))
        parts = [('Find p + q', [['B1', vt(R, 'ij')]]),
                 ('Find |p + q|, giving your answer as a simplified surd or an integer.', [['M1', '√((%s)^2 + (%s)^2)' % (F(R[0]), F(R[1]))], ['A1', surd(Lr)]]),
                 ('The vector r is parallel to p + q and |r| = %d|p + q|. Find the two possible vectors r.' % k, [['M1', 'r = ±%d(p + q)' % k], ['A1', '%s or %s' % (vt(kR, 'ij'), vt(mul(-1, kR), 'ij'))]])]
        out.append(item(PV, 1600, q_, parts=parts, source='Spec 10.1 / 10.3 (vectors in two dimensions, parallel vectors; layout of 2023 P1 Q3)', tpl='mks_v0_2d',
                        expl='p + q = %s with magnitude √%d = %s. A parallel vector is a scalar multiple: r = ±%d(p + q) = %s or %s.' % (
                            vt(R, 'ij'), Lr, surd(Lr), k, vt(kR, 'ij'), vt(mul(-1, kR), 'ij'))))
    return out


FAMILIES = [f_combo, f_scalars, f_parallel, f_lambda, f_2d]
TPL_RATE = {'mks_v0_combo': 1600, 'mks_v0_scalars': 1620, 'mks_v0_parallel': 1600, 'mks_v0_lambda': 1610, 'mks_v0_2d': 1600}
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
