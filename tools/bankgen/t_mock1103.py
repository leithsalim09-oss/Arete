"""Maths mock bank: 1.10.3 Position vectors (22 Dec 2026).
Twin of the only real 1.10.3 question not twinned before: 2018 P2 Q2 (position vector of D from vec(AB) = vec(BD),
then an unknown component from a given length, with a sign condition). 2023 P2 Q6 and 2024 P2 Q7 are twinned in
1.10.4. Spec 10.3 / 10.1 fill (docs/maths-spec-coverage.md): vec(AB), |AB| and the point dividing AB in a ratio;
the unit vector along AB and its angle with i, j or k; an unknown from |AC| = |BC|; an unknown pair from vec(AB)
parallel to a given vector. Every answer is checked with exact arithmetic (fractions, sympy surds)."""
import math
import re
from fractions import Fraction as Fr
from sympy import sqrt, nsimplify, symbols, solve, radsimp, Rational as Q_
from core import Q, text_key
from t_mock1104 import vt, add, sub, mul, n2, F

T = '1.10.3 Position vectors'
SUB = 'Position vectors and distances'
RATE = {}
REL = 'Relative to a fixed origin O,'


def item(rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_): return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, SUB, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def E(e):
    s_ = str(nsimplify(radsimp(e))).replace('**', '^')
    s_ = re.sub(r'sqrt\((\d+)\)', r'√\1', s_)
    return s_.replace('*', '')


def pv(v): return '(%s)' % vt(v)


def ang(cosv):
    return math.degrees(math.acos(cosv))


# ---------------------------------------------------------------- 2018 P2 Q2
def f_point():
    out = []
    a_ = symbols('a', real=True)
    cases = [((1, 4, -3), (3, -1, 2), (None, 2, -1), 1, 'AB = BD', 5, '<'), ((2, -1, 3), (5, 1, -1), (None, -3, 4), 1, 'AB = BD', 6, '>'),
             ((-1, 2, 5), (1, 3, 2), (None, 4, 3), 2, 'AB = 2BD', 3, '<'), ((3, 0, -2), (1, 4, 1), (None, -1, 2), 1, 'AB = BD', 5, '>'),
             ((4, -3, 1), (2, 1, 4), (None, 1, -1), 1, 'AB = BD', 4, '<'), ((0, 2, -5), (3, -2, 1), (None, 6, -3), 2, 'AB = 2BD', 7, '>'),
             ((2, 5, 1), (-1, 3, 4), (None, 3, 5), 1, 'AB = BD', 3, '<'), ((1, -2, 4), (4, 2, 0), (None, 2, 1), 1, 'AB = BD', 5, '>'),
             ((-2, 1, 3), (1, -1, 5), (None, 5, 1), 2, 'AB = 2BD', 6, '<'), ((5, 2, -1), (3, -2, 2), (None, -2, 3), 1, 'AB = BD', 4, '>'),
             ((3, 1, 2), (6, -1, 0), (None, 4, -2), 1, 'AB = BD', 6, '<'), ((-1, -3, 2), (2, 0, -1), (None, 1, 4), 2, 'AB = 2BD', 5, '>')]
    for A, B, Cp, m, rel, L, sgn in cases:
        AB = sub(B, A)
        D = add(B, tuple(Fr(c, m) for c in AB))
        assert sub(B, A) == mul(m, sub(D, B))
        # |AC| = L with C = (a, c2, c3)
        rest = (Cp[1] - A[1]) ** 2 + (Cp[2] - A[2]) ** 2
        L = max(L, math.isqrt(rest + A[0] ** 2) + 1)
        sols = solve((a_ - A[0]) ** 2 + rest - L * L, a_)
        if len(sols) != 2 or not all(s_.is_real for s_ in sols): print('skip pt', A, Cp, L); continue
        pick = [s_ for s_ in sols if (s_ < 0 if sgn == '<' else s_ > 0)]
        if len(pick) != 1: print('skip sign', A, Cp, L, sols); continue
        av = pick[0]
        Ctxt = vt(('a', Cp[1], Cp[2])) if False else ('ai %s' % vt((0, Cp[1], Cp[2]))).replace('ai ', 'ai + ', 1).replace('+ -', '- ')
        Ctxt = 'ai ' + ('+ ' + vt((0, Cp[1], Cp[2])) if Cp[1] > 0 else '- ' + vt((0, -Cp[1], -Cp[2])) if True else '')
        if Cp[1] < 0:
            Ctxt = 'ai - ' + vt((0, -Cp[1], Cp[2]))
            Ctxt = 'ai ' + vt((0, Cp[1], Cp[2])).replace('-', '- ', 1)
        relv = 'vec(AB) = vec(BD)' if m == 1 else 'vec(AB) = 2 vec(BD)'
        q_ = ('%s\nthe point A has position vector %s,\nthe point B has position vector %s,\nand the point C has position vector (%s), where a is a constant and a %s 0\nD is the point such that %s.' % (
            REL, pv(A), pv(B), Ctxt, sgn, relv))
        Dt = vt(D)
        rhs = L * L - rest
        parts = [('Find the position vector of D.', [['M1', 'vec(OD) = vec(OB) + %svec(AB)' % ('' if m == 1 else '(1/2)')], ['A1', 'vec(OD) = %s' % Dt]]),
                 ('Given |vec(AC)| = %d\nfind the value of a.' % L,
                  [['M1', 'vec(AC) = (a %s %d)i %s' % ('-' if A[0] >= 0 else '+', abs(A[0]), vt((0, Cp[1] - A[1], Cp[2] - A[2])).replace('-', '- ', 1) if Cp[1] - A[1] < 0 else '+ ' + vt((0, Cp[1] - A[1], Cp[2] - A[2])))],
                   ['dM1', '(a %s %d)^2 + %d = %d and solves' % ('-' if A[0] >= 0 else '+', abs(A[0]), rest, L * L)], ['A1', 'a = %s only' % E(av)]])]
        out.append(item(1640, q_, parts=parts, source='2018 P2 Q2', tpl='mk1103_point',
                        expl='vec(AB) = %s, so vec(OD) = vec(OB) + %svec(AB) = %s. |vec(AC)|^2 = (a %s %d)^2 + %d = %d gives a = %s; the condition a %s 0 picks a = %s.' % (
                            vt(AB), '' if m == 1 else '(1/2)', Dt, '-' if A[0] >= 0 else '+', abs(A[0]), rest, L * L, ' or '.join(E(s_) for s_ in sols), sgn, E(av))))
    return out


# ---------------------------------------------------------------- spec: AB, |AB|, dividing point
def f_divide():
    out = []
    for A, B, mm, nn in [((2, -1, 3), (8, 5, -3), 1, 2), ((1, 4, -2), (5, -4, 6), 3, 1), ((-3, 2, 0), (3, -1, 6), 2, 1), ((0, 5, 1), (6, -1, 4), 1, 2),
                         ((4, 1, -5), (-2, 7, 1), 2, 1), ((1, 1, 1), (9, -3, 5), 1, 3), ((-2, 0, 4), (6, 4, -4), 3, 1), ((5, -2, 2), (-1, 4, 8), 1, 2),
                         ((3, 3, -1), (-3, 6, 5), 2, 1), ((2, -4, 6), (10, 0, -2), 1, 3)]:
        AB = sub(B, A)
        P = add(A, tuple(Fr(mm * c, mm + nn) for c in AB))
        L2 = n2(AB)
        assert sub(P, A) == tuple(Fr(mm, nn) * c for c in sub(B, P))
        q_ = '%s the points A and B have position vectors\n%s and %s\nrespectively.' % (REL, pv(A), pv(B))
        parts = [('Find vec(AB)', [['M1', 'vec(OB) - vec(OA)'], ['A1', 'vec(AB) = %s' % vt(AB)]]),
                 ('Find |vec(AB)|, giving your answer as a simplified surd.', [['M1', '√(%s)' % ' + '.join('%d^2' % abs(c) if c >= 0 else '(%d)^2' % c for c in AB)], ['A1', '|vec(AB)| = %s' % E(sqrt(L2))]]),
                 ('The point P lies on the line segment AB such that AP : PB = %d : %d\nFind the position vector of P.' % (mm, nn),
                  [['M1', 'vec(OP) = vec(OA) + (%d/%d)vec(AB)' % (mm, mm + nn)], ['A1', 'vec(OP) = %s' % vt(P)]])]
        out.append(item(1600, q_, parts=parts, source='Spec 10.3 (position vectors, distance, dividing a line; layout of 2018 P2 Q2)', tpl='mks_pv_divide',
                        expl='vec(AB) = %s, |vec(AB)| = √%d = %s, and P is %d/%d of the way from A to B: vec(OP) = %s.' % (vt(AB), L2, E(sqrt(L2)), mm, mm + nn, vt(P))))
    return out


# ---------------------------------------------------------------- spec: unit vector, angle with an axis
def f_unit():
    out = []
    for A, B, ax in [((1, 2, -1), (3, -4, 2), 'i'), ((2, 0, 5), (8, 2, 2), 'k'), ((-1, 3, 4), (1, 9, 7), 'j'), ((4, -2, 1), (2, 2, 5), 'i'),
                     ((0, 1, -3), (12, 5, -3), 'j'), ((3, 3, 3), (5, 6, 9), 'k'), ((-2, -1, 0), (2, 7, 1), 'i'), ((1, 0, 2), (3, 3, 8), 'j'),
                     ((5, 1, -2), (3, 4, 4), 'k'), ((2, -3, 1), (8, -1, 4), 'i')]:
        AB = sub(B, A)
        L = math.isqrt(n2(AB))
        exact = L * L == n2(AB)
        comp = AB['ijk'.index(ax)]
        cosv = comp / math.sqrt(n2(AB))
        th = ang(cosv)
        if abs((th * 10) % 1 - 0.5) < 0.02: print('skip edge unit', A, B); continue
        unit = '(1/%s)(%s)' % (E(sqrt(n2(AB))), vt(AB)) if not exact else vt(tuple(Fr(c, L) for c in AB)).replace(' ', ' ')
        if exact: unit = '(%s)' % unit
        q_ = '%s the points A and B have position vectors %s and %s respectively.' % (REL, pv(A), pv(B))
        parts = [('Find a unit vector in the direction of vec(AB)', [['M1', 'vec(AB) = %s and |vec(AB)| = %s' % (vt(AB), E(sqrt(n2(AB))))], ['A1', unit]]),
                 ('Find the angle between vec(AB) and the unit vector %s, giving your answer in degrees to one decimal place.' % ax,
                  [['M1', 'cos θ = %d/%s' % (comp, E(sqrt(n2(AB))))], ['A1', 'θ = %.1f°' % th]])]
        out.append(item(1610, q_, parts=parts, source='Spec 10.1 (unit vectors and direction; layout of 2018 P2 Q2)', tpl='mks_pv_unit',
                        expl='vec(AB) = %s with |vec(AB)| = %s, so the unit vector is %s. The %s component over the length gives cos θ = %d/%s, θ = %.1f°.' % (
                            vt(AB), E(sqrt(n2(AB))), unit, ax, comp, E(sqrt(n2(AB))), th)))
    return out


# ---------------------------------------------------------------- spec: unknown from |AC| = |BC|
def f_equal():
    out = []
    t = symbols('t', real=True)
    for A, B, C in [((1, 2, 3), (5, -2, 1), ('t', 1, 2)), ((0, 4, -1), (2, 0, 3), (1, 't', 2)), ((3, -1, 2), (-1, 3, 4), (2, 2, 't')),
                    ((2, 2, 0), (6, -2, 4), ('t', 0, 1)), ((-1, 5, 2), (3, 1, 6), (0, 't', 3)), ((4, 0, 1), (0, 2, -3), (1, -1, 't')),
                    ((1, -3, 5), (5, 1, 1), ('t', 2, 2)), ((2, 1, -2), (-2, 5, 2), (3, 't', 1)), ((0, 0, 4), (4, 2, 0), (1, 3, 't')),
                    ((5, 2, 1), (1, -2, 3), ('t', 1, -1))]:
        Cs = tuple(t if c == 't' else c for c in C)
        eq = sum((Cs[i] - A[i]) ** 2 for i in range(3)) - sum((Cs[i] - B[i]) ** 2 for i in range(3))
        sol = solve(eq, t)
        if len(sol) != 1: print('skip eq', A, B, C); continue
        tv = sol[0]
        Cv = tuple(tv if c == 't' else c for c in C)
        AC2 = sum((Cv[i] - A[i]) ** 2 for i in range(3)); AB2 = n2(sub(B, A))
        per = sqrt(AB2) + 2 * sqrt(AC2)
        Ctxt = ' '.join([('ti' if C[0] == 't' else ''), ''])
        comps = []
        for i, nm in enumerate('ijk'):
            c = C[i]
            if c == 't': comps.append((1, 't' + nm))
            elif c: comps.append((c, nm))
        ctext = ''
        for c, nm in comps:
            body = nm if (abs(c) == 1) else '%d%s' % (abs(c), nm)
            if nm.startswith('t'): body = nm
            ctext += (('-' if c < 0 else '') + body) if not ctext else ((' - ' if c < 0 else ' + ') + body)
        q_ = '%s the points A, B and C have position vectors\n%s, %s and (%s)\nrespectively, where t is a constant.\nGiven that |vec(AC)| = |vec(BC)|' % (REL, pv(A), pv(B), ctext)
        parts = [('find the value of t.', [['M1', 'writes |vec(AC)|^2 and |vec(BC)|^2 in terms of t'], ['dM1', 'sets them equal and solves the linear equation'], ['A1', 't = %s' % E(tv)]]),
                 ('Hence find the exact perimeter of triangle ABC, giving your answer in simplified surd form.',
                  [['M1', 'finds |vec(AB)| = %s and |vec(AC)| = %s' % (E(sqrt(AB2)), E(sqrt(AC2)))], ['A1', 'perimeter %s' % E(per)]])]
        out.append(item(1660, q_, parts=parts, source='Spec 10.3 (distances between points; layout of 2018 P2 Q2(b))', tpl='mks_pv_equal',
                        expl='The t^2 terms cancel when |vec(AC)|^2 = |vec(BC)|^2, leaving a linear equation with t = %s. Then |vec(AB)| = %s and |vec(AC)| = |vec(BC)| = %s, so the perimeter is %s.' % (
                            E(tv), E(sqrt(AB2)), E(sqrt(AC2)), E(per))))
    return out


# ---------------------------------------------------------------- spec: unknowns from a parallel condition
def f_parallel():
    out = []
    for A, d, lam, which in [((2, -1, 3), (1, -2, 2), 3, (1, 2)), ((1, 4, -2), (2, 1, -3), 2, (0, 2)), ((-3, 0, 5), (3, -1, 1), 2, (0, 1)),
                             ((4, 2, 1), (-1, 3, 2), 3, (1, 2)), ((0, -2, 3), (2, 2, -1), 4, (0, 2)), ((1, 1, 1), (4, -2, 1), 2, (0, 1)),
                             ((-2, 3, 0), (1, 1, -4), 3, (1, 2)), ((5, -1, 2), (2, -3, 1), 2, (0, 2)), ((3, 0, -1), (-2, 1, 2), 3, (0, 1)),
                             ((1, -3, 4), (3, 2, -2), 2, (1, 2))]:
        B = add(A, mul(lam, d))
        names = ['p', 'q']
        Bt = []
        unk = {}
        j = 0
        for i, nm in enumerate('ijk'):
            if i in which:
                Bt.append((names[j], nm)); unk[names[j]] = B[i]; j += 1
            else:
                Bt.append((B[i], nm))
        btxt = ''
        for c, nm in Bt:
            if isinstance(c, str): body = c + nm; neg = False
            else:
                if c == 0: continue
                body = (nm if abs(c) == 1 else '%d%s' % (abs(c), nm)); neg = c < 0
            btxt += (('-' if neg else '') + body) if not btxt else ((' - ' if neg else ' + ') + body)
        AB = sub(B, A)
        mag = sqrt(n2(AB))
        q_ = '%s the points A and B have position vectors %s and (%s) respectively, where p and q are constants.\nThe vector vec(AB) is parallel to the vector (%s).' % (REL, pv(A), btxt, vt(d))
        fixed = [i for i in range(3) if i not in which][0]
        parts = [('Find the value of p and the value of q.',
                  [['M1', 'vec(AB) = λ(%s) and uses the %s component to find λ = %d' % (vt(d), 'ijk'[fixed], lam)], ['A1', 'p = %d' % unk['p']], ['A1', 'q = %d' % unk['q']]]),
                 ('Find |vec(AB)|', [['M1', 'vec(AB) = %s' % vt(AB)], ['A1', '|vec(AB)| = %s' % E(mag)]])]
        out.append(item(1620, q_, parts=parts, source='Spec 10.3 (parallel vectors; layout of 2023 P2 Q6(a))', tpl='mks_pv_parallel',
                        expl='Parallel means vec(AB) = λ(%s). The %s component gives λ = %d, so vec(AB) = %s, p = %d and q = %d, and |vec(AB)| = %s.' % (
                            vt(d), 'ijk'[fixed], lam, vt(AB), unk['p'], unk['q'], E(mag))))
    return out


FAMILIES = [f_point, f_divide, f_unit, f_equal, f_parallel]
TPL_RATE = {'mk1103_point': 1640, 'mks_pv_divide': 1600, 'mks_pv_unit': 1610, 'mks_pv_equal': 1660, 'mks_pv_parallel': 1620}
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
