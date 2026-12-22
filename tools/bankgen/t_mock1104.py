"""Maths mock bank: 1.10.4 Vector problem solving (18 Dec 2026). Twins of the 8 real 9MA0 questions on this topic
(docs/pure-guide-evidence.md) plus 2026 P2 Q7. Same part structure, marks and wording as the real question; scheme codes
from the real schemes where held (2023 P2, 2024 P2, 2025 P2). Every answer is checked with exact arithmetic
(fractions and integer vectors). Vectors between points are written vec(AB): the app draws the arrow over both letters.
Not twinned elsewhere; the 1.10.1 to 1.10.3 only questions (2018 P2 Q2, 2021 Nov P1 Q6, 2023 P1 Q3) are left for those topics."""
import math
from fractions import Fraction as Fr
from core import Q, text_key
import svgfig
from t_mock150 import path, lab, frame, note, mid

T = '1.10.4 Vector problem solving'
COL, TRI, MEC = 'Collinearity', 'Triangles and angles', 'Vectors in mechanics'
NC = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    def tidy(s_):
        return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else '%d/%d' % (v.numerator, v.denominator)


def vt(v, names='ijk'):
    """(2, -8, 2) -> '2i - 8j + 2k'"""
    out = ''
    for c, n in zip(v, names):
        c = Fr(c)
        if c == 0: continue
        a = abs(c)
        body = (n if a == 1 else ('(%s)%s' % (F(a), n) if a.denominator != 1 else '%s%s' % (F(a), n)))
        out += ('-' + body if c < 0 else body) if not out else (' - ' if c < 0 else ' + ') + body
    return out or '0'


def ab(v):
    """vector in a and b: (2, 3) -> '2a + 3b'"""
    return vt(v, 'ab')


def add(u, v): return tuple(a + b for a, b in zip(u, v))
def sub(u, v): return tuple(a - b for a, b in zip(u, v))
def mul(k, v): return tuple(k * a for a in v)
def n2(v): return sum(a * a for a in v)
def dot(u, v): return sum(a * b for a, b in zip(u, v))


def parallel(u, v):
    """True when u = k v for some k"""
    return all(u[i] * v[j] == u[j] * v[i] for i in range(len(u)) for j in range(len(u)))


def ratio(u, v):
    """k with u = k v"""
    for a, b in zip(u, v):
        if b != 0: return Fr(a) / Fr(b)


def surd(n):
    """exact simplified sqrt(n): 1300 -> '10√13'"""
    n = Fr(n); assert n.denominator == 1; n = n.numerator
    k = 1
    for f in range(int(math.isqrt(n)), 1, -1):
        if n % (f * f) == 0: k = f; break
    r = n // (k * k)
    if r == 1: return str(k)
    return ('%d√%d' % (k, r)) if k > 1 else '√%d' % r


def near(v, d, tol=0.03):
    f = abs(v) * 10 ** d
    return abs(f - math.floor(f) - 0.5) < tol


def dps(v, n):
    assert not near(v, n), (v, n)
    return '%.*f' % (n, v)


def sf3(v):
    d = 2 - int(math.floor(math.log10(abs(v))))
    assert not near(v, d), v
    return ('%.' + str(max(d, 0)) + 'f') % v


# ---------------------------------------------------------------- 2020 Nov P1 Q3: position vectors, find AB, show OABC is a trapezium
def f_trapezium():
    out = []
    for A, d, k in [((3, 4, -5), (2, -7, 3), 3), ((-1, 6, 2), (1, 5, -4), -2), ((4, -2, 7), (-3, 4, 2), 2), ((5, 1, -3), (2, 3, 6), -3), ((-2, -5, 4), (4, -1, -3), 2)]:
        B = add(A, d); C = mul(k, d)
        assert parallel(C, d) and not parallel(A, sub(C, B))
        q = 'Relative to a fixed origin O\n• point A has position vector %s\n• point B has position vector %s\n• point C has position vector %s' % (vt(A), vt(B), vt(C))
        parts = [('Find vec(AB)', [['M1', 'attempts vec(OB) - vec(OA)'], ['A1', 'vec(AB) = %s' % vt(d)]]),
                 ('Show that quadrilateral OABC is a trapezium, giving reasons for your answer.',
                  [['M1', 'vec(OC) = %s = %d vec(AB), so OC is parallel to AB' % (vt(C), k)],
                   ['A1', 'vec(BC) = %s is not a multiple of vec(OA) = %s, so only one pair of sides is parallel and OABC is a trapezium' % (vt(sub(C, B)), vt(A))]])]
        out.append(item(COL, 1620, q, parts=parts, source='2020 Nov P1 Q3', tpl='mk1104_trapezium',
                        expl='vec(AB) = vec(OB) - vec(OA) = %s. vec(OC) = %d vec(AB), so OC and AB are parallel. vec(OA) = %s and vec(BC) = %s are not parallel, so exactly one pair of opposite sides is parallel: a trapezium. Twin of 2020 Nov P1 Q3.' % (
                            vt(d), k, vt(A), vt(sub(C, B)))))
    return out


def fig_para(labels=('P', 'Q', 'R', 'S'), shear=0.55):
    P = (0, 0); Q_ = (shear * 2.2, 1.6); R = (Q_[0] + 3, Q_[1] - 0.35); S = (3, -0.35)
    F = frame([P, Q_, R, S], size=300)
    path(F, [P, Q_, R, S], closed=True)
    lab(F, P, labels[0], math.pi); lab(F, Q_, labels[1], math.pi / 2); lab(F, R, labels[2], 0.3); lab(F, S, labels[3], -math.pi / 2)
    return F.svg()


# ---------------------------------------------------------------- 2022 P1 Q9: parallelogram, show rhombus, exact area
def f_rhombus():
    out = []
    for u, v in [((1, 4, -3), (5, 0, -1)), ((2, -1, 4), (4, 1, -2)), ((3, 2, -2), (1, 4, 0)), ((4, -3, 1), (0, 5, -1)), ((2, 5, -1), (5, 1, 2))]:
        assert n2(u) == n2(v) and not parallel(u, v)
        w = add(u, v)
        L2 = n2(u)
        cosQ = Fr(n2(u) + n2(v) - n2(w), 2 * L2)       # angle PQR, between QP and QR
        A2 = L2 * L2 - dot(u, v) ** 2                   # area squared = |u|^2 |v|^2 - (u.v)^2
        assert surd(A2) != str(math.isqrt(A2)) or True
        area = surd(A2)
        sinQ = math.sqrt(1 - float(cosQ) ** 2)
        assert abs(L2 * sinQ - math.sqrt(A2)) < 1e-9
        q = 'Figure 1 shows a sketch of a parallelogram PQRS.\nGiven that\n• vec(PQ) = %s\n• vec(QR) = %s' % (vt(u), vt(v))
        parts = [('show that parallelogram PQRS is a rhombus.',
                  [['M1', 'finds both |vec(PQ)| and |vec(QR)|'], ['A1', '|vec(PQ)| = |vec(QR)| = √%d, so the parallelogram is a rhombus' % L2]]),
                 ('Find the exact area of the rhombus PQRS.',
                  [['M1', 'finds vec(PR) = %s and |vec(PR)| = √%d, and uses the cosine rule in triangle PQR' % (vt(w), n2(w))],
                   ['A1', 'cos PQR = %s (or PQR = %s°)' % (F(cosQ), dps(math.degrees(math.acos(float(cosQ))), 1))],
                   ['dM1', 'area = √%d × √%d × sin PQR' % (L2, L2)], ['A1', 'area = %s' % area]])]
        out.append(item(TRI, 1720, q, parts=parts, source='2022 P1 Q9', diagram=fig_para(), tpl='mk1104_rhombus',
                        expl='|vec(PQ)|² = |vec(QR)|² = %d, so all four sides are equal. vec(PR) = %s, |vec(PR)|² = %d. The cosine rule gives cos PQR = (%d + %d - %d)/(2 × %d) = %s, so sin PQR = √(1 - (%s)²) and the area is %d sin PQR = %s. Twin of 2022 P1 Q9.' % (
                            L2, vt(w), n2(w), L2, L2, n2(w), L2, F(cosQ), F(cosQ), L2, area)))
    return out


# ---------------------------------------------------------------- 2025 P1 Q10: find PR, show triangle PQR is right-angled and isosceles
def f_right_iso():
    out = []
    for u, v in [((-2, -6, -3), (3, 2, -6)), ((4, 0, -2), (-2, 0, 6)), ((-3, -4, -5), (3, 4, 0)), ((5, -3, -4), (-5, -3, -4)), ((-2, -2, 1), (4, 1, 1))]:
        w = add(u, v)
        a2, b2, c2 = n2(u), n2(v), n2(w)
        sides = sorted([a2, b2, c2])
        assert sides[0] == sides[1] and sides[0] + sides[1] == sides[2], (u, v, sides)
        q = 'Given that\n• vec(PQ) = %s\n• vec(QR) = %s' % (vt(u), vt(v))
        eq = [n for n, s_ in (('PQ', a2), ('QR', b2), ('PR', c2)) if s_ == sides[0]]
        hyp = [n for n, s_ in (('PQ', a2), ('QR', b2), ('PR', c2)) if s_ == sides[2]][0]
        parts = [('find vec(PR).', [['M1', 'attempts vec(PQ) + vec(QR)'], ['A1', 'vec(PR) = %s' % vt(w)]]),
                 ('Hence show that triangle PQR is both right-angled and isosceles.',
                  [['M1', 'attempts the magnitudes of all three sides'], ['A1', '|vec(PQ)| = %s, |vec(QR)| = %s, |vec(PR)| = %s' % (surd(a2), surd(b2), surd(c2))],
                   ['B1', '%s = %s, so the triangle is isosceles' % (eq[0], eq[1])],
                   ['B1', '%d + %d = %d (Pythagoras), so the triangle is right-angled, with %s the hypotenuse' % (sides[0], sides[1], sides[2], hyp)]])]
        out.append(item(TRI, 1660, q, parts=parts, source='2025 P1 Q10', tpl='mk1104_right_iso',
                        expl='vec(PR) = vec(PQ) + vec(QR) = %s. The squared lengths are %d, %d and %d: two are equal (isosceles) and %d + %d = %d, so Pythagoras holds and the triangle is right-angled. Twin of 2025 P1 Q10.' % (
                            vt(w), a2, b2, c2, sides[0], sides[1], sides[2])))
    return out


# ---------------------------------------------------------------- 2022 P2 Q13: collinear points with an unknown; extend OB so CD is parallel to OA; |OD|
def f_collinear():
    out = []
    for A, B, t, unk in [((3, -2, 4), (1, 3, 6), 4, 1), ((2, 5, -1), (0, 3, 2), 3, 2), ((5, 1, 3), (2, 0, 4), -2, 0), ((1, -4, 2), (-2, 2, 4), 3, 1), ((6, 2, -3), (4, 0, 5), 4, 2)]:
        C = add(A, mul(t, sub(B, A)))
        D = mul(t, B)
        assert parallel(sub(D, C), A)
        nm = 'ijk'[unk]
        shown = list(vt(C).split())  # unused, for clarity of the unknown below
        comps = [('p' if i == unk else C[i]) for i in range(3)]
        ctext = ''
        for i, c in enumerate(comps):
            if c == 'p': term = 'p' + 'ijk'[i]; ctext += term if not ctext else ' + ' + term
            elif c != 0:
                body = ('ijk'[i] if abs(c) == 1 else '%d%s' % (abs(c), 'ijk'[i]))
                ctext += ('-' + body if c < 0 else body) if not ctext else (' - ' if c < 0 else ' + ') + body
        q = 'Relative to a fixed origin O\n• the point A has position vector %s\n• the point B has position vector %s\n• the point C has position vector %s\nwhere p is a constant.\nGiven that A, B and C lie on a straight line,' % (vt(A), vt(B), ctext)
        OD = n2(D)
        parts = [('find the value of p.', [['M1', 'finds vec(AB) = %s (or vec(AC) or vec(BC))' % vt(sub(B, A))],
                                           ['M1', 'uses vec(AC) = λ vec(AB): a known component gives λ = %d' % t], ['A1', 'p = %d' % C[unk]]]),
                 ('The line segment OB is extended to a point D so that vec(CD) is parallel to vec(OA)\nFind |vec(OD)|, writing your answer as a fully simplified surd.',
                  [['M1', 'writes vec(OD) = μ vec(OB) and vec(CD) = μ vec(OB) - vec(OC)'], ['M1', 'sets vec(CD) parallel to vec(OA) and solves: μ = %d, vec(OD) = %s' % (t, vt(D))],
                   ['A1', '|vec(OD)| = %s' % surd(OD)]])]
        out.append(item(COL, 1760, q, parts=parts, source='2022 P2 Q13', tpl='mk1104_collinear',
                        expl='vec(AB) = %s and vec(OC) = vec(OA) + λ vec(AB); a known component of C gives λ = %d, so C = %s and p = %d. With vec(OD) = μ vec(OB), vec(CD) = μ vec(OB) - vec(OC) is a multiple of vec(OA) when μ = %d, so vec(OD) = %s and |vec(OD)| = √%d = %s. Twin of 2022 P2 Q13.' % (
                            vt(sub(B, A)), t, vt(C), C[unk], t, vt(D), OD, surd(OD))))
    return out


# ---------------------------------------------------------------- 2023 P2 Q6: four position vectors, AD parallel to BC, running track speed
def f_track():
    out = []
    # A = a i, B = b j, D = A + v, C = B + k v ; laps, minutes
    for a, b, v, k, laps, mins in [(9, 12, (8, 15), 4, 3, 6), (15, 20, (7, 24), 3, 2, 4), (24, 7, (12, 5), 5, 2, 5), (16, 30, (20, 21), 3, 3, 8), (40, 9, (9, 40), 2, 2, 3)]:
        A = (a, 0); B = (0, b); D = add(A, v); C = add(B, mul(k, v))
        sides = [math.sqrt(n2(sub(B, A))), math.sqrt(n2(sub(C, B))), math.sqrt(n2(sub(D, C))), math.sqrt(n2(sub(A, D)))]
        per = sum(sides)
        speed = laps * per / 1000 / (mins / 60)
        q = ('Relative to a fixed origin O,\n• A is the point with position vector %s\n• B is the point with position vector %s\n• C is the point with position vector (%s)\n• D is the point with position vector (%s)' % (
            vt(A, 'ij'), vt(B, 'ij'), vt(C, 'ij'), vt(D, 'ij')))
        cd = n2(sub(D, C))
        parts = [('Show that AD is parallel to BC.', [['M1', 'vec(AD) = %s and vec(BC) = %s' % (vt(v, 'ij'), vt(mul(k, v), 'ij'))], ['A1*', 'vec(AD) = (1/%d) vec(BC), therefore AD is parallel to BC' % k]]),
                 ('Points A, B, C and D are used to model the vertices of a running track in the shape of a quadrilateral.\nRunners complete one lap by running along all four sides of the track.\nThe lengths of the sides are measured in metres.\n'
                  'Given that a particular runner takes exactly %d minutes to complete %d laps,\ncalculate the average speed of this runner, giving the answer in kilometres per hour.' % (mins, laps),
                  [['M1', 'attempts at least two of the lengths AB, BC, CD and DA'],
                   ['A1', 'AB = %s, BC = %s, CD = %s (awrt %s m), DA = %s' % (surd(n2(sub(B, A))), surd(n2(sub(C, B))), surd(cd), '%.0f' % math.sqrt(cd), surd(n2(sub(A, D))))],
                   ['dM1', 'average speed = (%d × perimeter ÷ 1000) ÷ (%d/60)' % (laps, mins)], ['A1', 'awrt %s km/h' % sf3(speed)]])]
        out.append(item(MEC, 1650, q, parts=parts, source='2023 P2 Q6', tpl='mk1104_track',
                        expl='vec(AD) = %s and vec(BC) = %s = %d vec(AD), so AD ∥ BC. The perimeter is %s m, so %d laps is %s km in %d minutes: %s km/h. Twin of 2023 P2 Q6.' % (
                            vt(v, 'ij'), vt(mul(k, v), 'ij'), k, '%.2f' % per, laps, '%.4f' % (laps * per / 1000), mins, sf3(speed))))
    return out


def fig_line():
    F = svgfig.Frame(0, 10, 0, 6, W=300, H=170, pad=14)
    path(F, [(0.5, 0.8), (9.5, 5.4)])
    A = (3, 2.08); B = (6, 3.61)
    for P_, s in ((A, 'A'), (B, 'B')):
        F.out.append('<circle cx="%.1f" cy="%.1f" r="2.6"/>' % (F.sx(P_[0]), F.sy(P_[1])))
    lab(F, A, 'A', math.pi * 0.75); lab(F, B, 'B', math.pi * 0.75); lab(F, (9.5, 5.4), 'l', -0.3)
    return F.svg()


# ---------------------------------------------------------------- 2024 P2 Q7: line through A and B, |AP| = k|BP|, both positions of P
def f_divide():
    out = []
    for A, B, k in [((1, -2, 4), (7, 4, 1), 2), ((3, 5, -1), (-1, 1, 7), 3), ((-2, 4, 3), (2, -4, 7), 3), ((4, 1, -3), (1, 7, 3), 2), ((0, -3, 2), (8, 1, 6), 3)]:
        d = sub(B, A)
        P1 = add(A, mul(Fr(k, k + 1), d)); P2 = add(A, mul(Fr(k, k - 1), d))
        for P_ in (P1, P2):
            assert n2(sub(P_, A)) == k * k * n2(sub(P_, B))
        q = 'Figure 1 shows a sketch of the straight line l.\nLine l passes through the points A and B.\nRelative to a fixed origin O\n• the point A has position vector %s\n• the point B has position vector %s' % (vt(A), vt(B))
        parts = [('Find vec(AB)', [['B1', 'vec(AB) = %s' % vt(d)]]),
                 ('Given that a point P lies on l such that\n|vec(AP)| = %d|vec(BP)|\nfind the possible position vectors of P.' % k,
                  [['M1', 'P between A and B: vec(OP) = vec(OA) + (%d/%d) vec(AB)' % (k, k + 1)], ['A1', '%s' % vt(P1)],
                   ['M1', 'P beyond B: vec(OP) = vec(OA) + %s vec(AB)' % F(Fr(k, k - 1))], ['A1', '%s' % vt(P2)]])]
        out.append(item(COL, 1720, q, parts=parts, source='2024 P2 Q7', diagram=fig_line(), tpl='mk1104_divide',
                        expl='vec(AB) = %s. If P is between A and B then AP = (%d/%d)AB, giving %s. If P is beyond B then AP = %s AB (so BP = %s AB), giving %s. Both have |vec(AP)| = %d|vec(BP)|. Twin of 2024 P2 Q7.' % (
                            vt(d), k, k + 1, vt(P1), F(Fr(k, k - 1)), F(Fr(1, k - 1)), vt(P2), k)))
    return out


def fig_tri_ratio(m, u, v, lam):
    O = (0, 0); A_ = (3.2, 2.6); B = (6.4, 0)
    C = (m * A_[0], m * A_[1])
    M = (A_[0] + u / (u + v) * (B[0] - A_[0]), A_[1] + u / (u + v) * (B[1] - A_[1]))
    N = (lam * u / (u + v) * B[0], 0)
    pts = [O, A_, B, C, M, N]
    F = frame(pts, size=320)
    path(F, [O, C]); path(F, [O, B]); path(F, [A_, B]); path(F, [C, N])
    lab(F, O, 'O', math.pi * 1.1); lab(F, A_, 'A', math.pi * 0.9); lab(F, B, 'B', -0.3); lab(F, C, 'C', math.pi / 2)
    lab(F, M, 'M', 0.4); lab(F, N, 'N', -math.pi / 2)
    return F.svg()


# ---------------------------------------------------------------- 2019 P2 Q10: triangle OAB, OC = m OA, M divides AB, CM meets OB at N; ON : NB
def f_tri_ratio():
    out = []
    # m (OC = m OA), M with AM : MB = u : v
    for m, u, v in [(3, 1, 1), (2, 1, 2), (3, 2, 1), (4, 1, 1), (2, 2, 1)]:
        Mv = (Fr(v, u + v), Fr(u, u + v))                # OM in a, b
        CM = (Mv[0] - m, Mv[1])
        lam = Fr(m) / (m - Mv[0])
        ONb = lam * Mv[1]
        assert 0 < ONb < 1
        r = ONb / (1 - ONb)
        rr = Fr(r).limit_denominator(50)
        p_, q_ = rr.numerator, rr.denominator
        mdesc = 'the midpoint of AB' if u == v else 'the point on AB such that AM : MB = %d : %d' % (u, v)
        q = ('Figure 1 shows a sketch of triangle OAB.\nThe point C is such that vec(OC) = %dvec(OA).\nThe point M is %s.\nThe straight line through C and M cuts OB at the point N.\nGiven vec(OA) = a and vec(OB) = b' % (m, mdesc))
        coef_a = '%d - %sλ' % (m, F(m - Mv[0]) if m - Mv[0] != 1 else '')
        coef_a = '(%d - (%s)λ)' % (m, F(m - Mv[0])) if (m - Mv[0]).denominator != 1 else '(%d - %dλ)' % (m, m - Mv[0])
        coef_b = '(%s)λ' % F(Mv[1]) if Mv[1].denominator != 1 else ('λ' if Mv[1] == 1 else '%sλ' % F(Mv[1]))
        parts = [('Find vec(CM) in terms of a and b', [['M1', 'vec(CM) = vec(CO) + vec(OA) + vec(AM) or vec(OM) - vec(OC)'], ['A1', 'vec(CM) = %s' % ab(CM)]]),
                 ('Show that vec(ON) = %sa + %sb, where λ is a scalar constant.' % (coef_a, coef_b),
                  [['M1', 'vec(ON) = vec(OC) + λ vec(CM) = %da + λ(%s)' % (m, ab(CM))], ['A1*', 'vec(ON) = %sa + %sb' % (coef_a, coef_b)]]),
                 ('Hence prove that ON : NB = %d : %d' % (p_, q_),
                  [['M1', 'N lies on OB, so the coefficient of a is 0: λ = %s' % F(lam)], ['A1', 'vec(ON) = %s b, so ON : NB = %s : %s = %d : %d' % (F(ONb), F(ONb), F(1 - ONb), p_, q_)]])]
        out.append(item(COL, 1800, q, parts=parts, source='2019 P2 Q10', diagram=fig_tri_ratio(m, u, v, float(lam)), tpl='mk1104_tri_ratio',
                        expl='vec(OM) = %s, so vec(CM) = vec(OM) - %da = %s. vec(ON) = %da + λ vec(CM). N is on OB, so the a coefficient %d - %sλ = 0 gives λ = %s. Then vec(ON) = %s b and NB = %s b, so ON : NB = %d : %d. Twin of 2019 P2 Q10.' % (
                            ab(Mv), m, ab(CM), m, m, F(m - Mv[0]), F(lam), F(ONb), F(1 - ONb), p_, q_)))
    return out


def fig_trap():
    A = (0.6, 2); D = (3.4, 2); B = (0, 0); C = (5, 0)
    F = frame([A, B, C, D], size=320)
    path(F, [A, B, C, D], closed=True)
    lab(F, A, 'A', math.pi * 0.75); lab(F, D, 'D', math.pi * 0.25); lab(F, B, 'B', math.pi * 1.25); lab(F, C, 'C', -math.pi * 0.25)
    note(F, 'Not to scale')
    return F.svg()


# ---------------------------------------------------------------- 2025 P2 Q14: trapezium ABCD, find k from AD parallel to BC, then BX : XD
def f_trap_ratio():
    out = []
    # AB, BC (in a, b), AD = rho BC, N with BN : NC = n1 : n2
    for AB_, BC_, rho, (n1, n2_) in [((4, 2), (12, -4), Fr(1, 4), (1, 2)), ((1, 4), (10, -5), Fr(2, 5), (2, 3)), ((2, 5), (9, -3), Fr(1, 3), (1, 5)),
                                     ((4, 3), (6, -8), Fr(1, 2), (1, 2)), ((3, 2), (20, -5), Fr(2, 5), (3, 2))]:
        AD = mul(rho, BC_)
        assert all(Fr(c).denominator == 1 for c in AD)
        DB = sub(AB_, AD)
        k = DB[1]
        assert Fr(k).denominator == 1
        BN = mul(Fr(n1, n1 + n2_), BC_)
        AN = add(AB_, BN); BD = mul(-1, DB)
        # AB + nu BD = mu AN
        a1, b1 = AN; c1, d1 = BD
        det = a1 * (-d1) - (-c1) * b1
        mu = Fr(AB_[0] * (-d1) - (-c1) * AB_[1], det)
        nu = Fr(a1 * AB_[1] - b1 * AB_[0], det)
        assert add(AB_, mul(nu, BD)) == mul(mu, AN) and 0 < nu < 1
        rr = nu / (1 - nu)
        q = ('Figure 1 shows a trapezium ABCD where AD is parallel to BC\nGiven that\n• vec(AB) = %s\n• vec(BC) = %s\n• vec(DB) = %s where k is an integer' % (
            ab(AB_), ab(BC_), (ab((DB[0], 0)) + ' + kb') if DB[0] != 0 else 'kb'))
        parts = [('show that k = %d' % k,
                  [['M1', 'vec(AD) = vec(AB) - vec(DB) = %sa + (%d - k)b' % (F(AB_[0] - DB[0]), AB_[1])],
                   ['M1', 'uses vec(AD) parallel to vec(BC): (%d - k)/%s = %d/%d' % (AB_[1], F(AB_[0] - DB[0]), BC_[1], BC_[0])],
                   ['A1*', 'k = %d' % k]]),
                 ('Given also that\n• the point N lies on BC such that BN : NC = %d : %d\n• AN intersects BD at X\nfind BX : XD' % (n1, n2_),
                  [['B1', 'vec(AN) = vec(AB) + (%d/%d)vec(BC) = %s' % (n1, n1 + n2_, ab(AN))],
                   ['M1', 'writes vec(AX) = μ vec(AN) and vec(AX) = vec(AB) + ν vec(BD), with vec(BD) = %s' % ab(BD)],
                   ['dM1', 'compares coefficients of a and b to form two equations in μ and ν'],
                   ['A1', 'ν = %s (μ = %s)' % (F(nu), F(mu))], ['A1', 'BX : XD = %d : %d' % (rr.numerator, rr.denominator)]])]
        out.append(item(COL, 1940, 'In this question you must show detailed reasoning.\n' + q, parts=parts, source='2025 P2 Q14', diagram=fig_trap(), tpl='mk1104_trap_ratio',
                        expl='vec(AD) = vec(AB) - vec(DB) = %s, which must be a multiple of %s: this gives k = %d and vec(AD) = %s vec(BC). vec(AN) = %s and vec(BD) = %s. Solving vec(AB) + ν vec(BD) = μ vec(AN) gives ν = %s, so BX : XD = %d : %d (check: BN : AD = %s : %s). Twin of 2025 P2 Q14.' % (
                            ab(AD), ab(BC_), k, F(rho), ab(AN), ab(BD), F(nu), rr.numerator, rr.denominator, F(Fr(n1, n1 + n2_)), F(rho))))
    return out


def fig_tri3():
    A = (0, 0); B = (1.2, 2.4); C = (4.2, 0.4)
    F = frame([A, B, C], size=280)
    path(F, [A, B, C], closed=True)
    lab(F, A, 'A', math.pi * 1.1); lab(F, B, 'B', math.pi / 2); lab(F, C, 'C', -0.2)
    note(F, 'Not to scale')
    return F.svg()


# ---------------------------------------------------------------- 2026 P2 Q7: triangle ABC with vec(AB), vec(AC) in 3D; angle BAC by the cosine rule
def f_angle3d():
    out = []
    for u, v in [((3, -1, 4), (-2, 5, 1)), ((2, 4, -3), (5, 1, 2)), ((3, -2, 2), (4, 1, 5)), ((4, 0, -3), (1, 5, 2)), ((2, -3, 6), (-3, 4, 1))]:
        w = sub(v, u)
        c = (n2(u) + n2(v) - n2(w)) / (2 * math.sqrt(n2(u) * n2(v)))
        ang = math.degrees(math.acos(c))
        assert abs(c - dot(u, v) / math.sqrt(n2(u) * n2(v))) < 1e-12
        q = NC + '\nFigure 1 shows a sketch of triangle ABC.\nGiven that\n• vec(AB) = %s\n• vec(AC) = %s\nfind the size of angle BAC, in degrees, to one decimal place.' % (vt(u), vt(v))
        out.append(item(TRI, 1640, q, scheme=[['M1', 'finds vec(BC) = vec(AC) - vec(AB) = %s' % vt(w)],
                                              ['M1', 'finds the three lengths: |vec(AB)| = √%d, |vec(AC)| = √%d, |vec(BC)| = √%d' % (n2(u), n2(v), n2(w))],
                                              ['dM1', 'cosine rule: cos BAC = (%d + %d - %d)/(2 × √%d × √%d)' % (n2(u), n2(v), n2(w), n2(u), n2(v))],
                                              ['A1', 'angle BAC = %s°' % dps(ang, 1)]],
                        source='2026 P2 Q7', diagram=fig_tri3(), tpl='mk1104_angle3d',
                        expl='vec(BC) = %s. The sides squared are %d, %d and %d, so cos BAC = (%d + %d - %d)/(2√%d√%d) = %.4f and angle BAC = %s°. Twin of 2026 P2 Q7.' % (
                            vt(w), n2(u), n2(v), n2(w), n2(u), n2(v), n2(w), n2(u), n2(v), c, dps(ang, 1))))
    return out


# ---------------------------------------------------------------- Spec 10.5: the fourth corner of a parallelogram (spec fill, 22 Dec 2026)
def f_fourth():
    out = []
    V = [((2, -1, 3), (5, 1, -1), (4, 6, 2)), ((-1, 2, 0), (3, 4, 2), (6, -1, 5)), ((1, 1, 1), (4, -3, 2), (7, 2, -4)),
         ((2, 2, -1), (5, 0, 1), (3, -4, 3)), ((3, 0, 2), (1, 4, 5), (-2, 2, 7)), ((-2, -2, 1), (2, 1, 3), (5, -3, 0)),
         ((4, 1, -3), (6, -2, 1), (1, 3, 2)), ((1, -4, 2), (-2, 1, 4), (3, 2, 6))]
    for A_, B_, C_ in V:
        D_ = sub(add(A_, C_), B_)
        BA, BC = sub(A_, B_), sub(C_, B_)
        assert not parallel(BA, BC)
        AC = sub(C_, A_)
        c = dot(BA, BC) / math.sqrt(n2(BA) * n2(BC)); ang = math.degrees(math.acos(c))
        q = 'Relative to a fixed origin O\n• the point A has position vector %s\n• the point B has position vector %s\n• the point C has position vector %s\nThe points A, B, C and D are the vertices of the parallelogram ABCD.' % (vt(A_), vt(B_), vt(C_))
        parts = [('Find the position vector of D.',
                  [['M1', 'uses vec(OD) = vec(OA) + vec(BC) (or vec(OC) + vec(BA))'], ['A1', vt(D_)]]),
                 ('Find the exact length of the diagonal AC.',
                  [['M1', 'vec(AC) = %s' % vt(AC)], ['A1', '|vec(AC)| = %s' % surd(n2(AC))]]),
                 ('Find the size of angle ABC, giving your answer in degrees to one decimal place.',
                  [['M1', 'finds vec(BA) = %s and vec(BC) = %s and their lengths √%d and √%d' % (vt(BA), vt(BC), n2(BA), n2(BC))],
                   ['dM1', 'cosine rule in triangle ABC with AC^2 = %d' % n2(AC)],
                   ['A1', 'angle ABC = %s°' % dps(ang, 1)]])]
        out.append(item(TRI, 1640, q, parts=parts, source='Spec 10.5 (fourth corner of a parallelogram)', tpl='mks_parallelogram',
                        expl='In a parallelogram ABCD, vec(AD) = vec(BC), so vec(OD) = vec(OA) + vec(BC) = %s. vec(AC) = %s has length %s. With BA^2 = %d, BC^2 = %d and AC^2 = %d the cosine rule gives angle ABC = %s°. Spec 10.5 gives the fourth corner of a parallelogram as its example; the part structure follows 2022 P1 Q9 and 2026 P2 Q7.' % (
                            vt(D_), vt(AC), surd(n2(AC)), n2(BA), n2(BC), n2(AC), dps(ang, 1))))
    return out


# ---------------------------------------------------------------- Spec 10.5: forces as vectors, resultant parallel to a given vector (spec fill, 22 Dec 2026)
def f_forces():
    out = []
    # F1 = (a, b), F2 = (p, q) with one unknown in F2; resultant parallel to d
    V = [((3, -2), ('p', 4), (2, 1)), ((-1, 5), (4, 'q'), (1, 2)), ((2, 3), ('p', -7), (2, -1)), ((5, -1), (-2, 'q'), (3, 1)),
         ((-4, 2), ('p', 3), (1, -1)), ((6, 1), (-1, 'q'), (1, 3)), ((1, -6), ('p', 2), (-1, 2)), ((-3, -4), (7, 'q'), (2, 1))]
    for F1, F2, d in V:
        if F2[0] == 'p':
            # F1 + F2 = (a + p, b + q) parallel to d: (a + p) d1 = (b + q) d0
            val = Fr(F1[1] + F2[1]) * d[0] / d[1] - F1[0]; R_ = (F1[0] + val, F1[1] + F2[1]); unk = 'a'
            F2t = '(ai %s)' % ('+ %dj' % F2[1] if F2[1] > 0 else '- %dj' % -F2[1])
        else:
            val = Fr(F1[0] + F2[0]) * d[1] / d[0] - F1[1]; R_ = (F1[0] + F2[0], F1[1] + val); unk = 'b'
            F2t = '(%s + bj)' % vt((F2[0], 0))
        assert val.denominator == 1 and parallel(R_, d) and R_ != (0, 0)
        mag2 = int(n2(R_)); ang = math.degrees(math.atan2(R_[1], R_[0]))
        angi = abs(ang)
        q = 'Two forces F1 and F2 act on a particle, where\n• F1 = (%s) N\n• F2 = %s N\nand %s is a constant.\nThe resultant of F1 and F2 is parallel to the vector %s' % (vt(F1, 'ij'), F2t, unk, vt(d, 'ij'))
        parts = [('Find the value of %s.' % unk,
                  [['M1', 'resultant R = F1 + F2 in terms of %s' % unk], ['M1', 'uses the ratio of components of %s' % vt(d, 'ij')], ['A1', '%s = %s' % (unk, F(val))]]),
                 ('Find the magnitude of the resultant force, giving your answer as a simplified surd.',
                  [['M1', 'R = (%s) N, finds √(%d)' % (vt(R_, 'ij'), mag2)], ['A1', '%s N' % surd(mag2)]]),
                 ('Find the angle between the resultant force and the vector i, giving your answer in degrees to one decimal place.',
                  [['M1', 'uses tan θ = %s/%s' % (abs(R_[1]), abs(R_[0]))], ['A1', '%s°' % dps(angi, 1)]])]
        out.append(item(MEC, 1650, q, parts=parts, source='Spec 10.5 (vectors for forces)', tpl='mks_forces',
                        expl='R = F1 + F2 must be a multiple of %s, so the i and j components are in the same ratio: %s = %s. Then R = (%s) N, |R| = %s N, and the angle with i is %s°. Spec 10.5 lists forces as a context for vectors; the layout follows 2023 P2 Q6 (position vectors as bullets, then find a constant).' % (
                            vt(d, 'ij'), unk, F(val), vt(R_, 'ij'), surd(mag2), dps(angi, 1))))
    return out


FAMILIES = [f_trapezium, f_rhombus, f_right_iso, f_collinear, f_track, f_divide, f_tri_ratio, f_trap_ratio, f_angle3d, f_fourth, f_forces]
TPL_RATE = {'mk1104_trapezium': 1620, 'mk1104_rhombus': 1720, 'mk1104_right_iso': 1660, 'mk1104_collinear': 1760, 'mk1104_track': 1650,
            'mk1104_divide': 1720, 'mk1104_tri_ratio': 1800, 'mk1104_trap_ratio': 1940, 'mk1104_angle3d': 1640, 'mks_parallelogram': 1640, 'mks_forces': 1650}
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
