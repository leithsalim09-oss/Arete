"""Maths mock bank: 1.10.1 Magnitude and direction (22 Dec 2026).
The four real 1.10.1 questions (2018 P2 Q2, 2021 Nov P1 Q6, 2022 P1 Q9, 2023 P1 Q3) are already twinned in 1.10.3,
1.10.4 and 1.5.0, and the unit vector along vec(AB) with its angle to i, j or k lives in 1.10.3. So this topic is
spec 10.2 fill (docs/maths-spec-coverage.md): "calculate the magnitude and direction of a vector and convert between
component form and magnitude/direction form", with the guidance "find a unit vector in the direction of a". Layouts
follow the short vector parts of the real papers (2023 P1 Q3, 2018 P2 Q2):
- magnitude/direction form to component form, exact (special angles) and to 3 s.f.;
- component form to magnitude and direction (angle with the positive x-axis, or a bearing);
- the unit vector in the direction of a, then a vector parallel to a with a given magnitude;
- an unknown component from a given magnitude (two values, then a sign condition);
- |a + λb| given, a quadratic in λ (the A-grade part), and a + λb parallel to a given vector.
Every answer is checked with exact arithmetic (Fractions, sympy surds) and the angles numerically."""
import math
import re
from fractions import Fraction as Fr
from sympy import sqrt, nsimplify, radsimp, cos, sin, pi, Rational as R_, simplify
from core import Q, text_key
from t_mock1104 import vt, F

T = '1.10.1 Magnitude and direction'
MU, DI = 'Magnitude and unit vectors', 'Direction'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    def tidy(s_): return s_.replace('  ', ' ')
    if parts: parts = [(tidy(p), [[c[0], tidy(c[1])] for c in b]) for p, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def E(e):
    s_ = str(nsimplify(radsimp(e))).replace('**', '^')
    s_ = re.sub(r'sqrt\((\d+)\)', r'√\1', s_)
    s_ = s_.replace('*', '')
    return s_


def n2(v): return sum(Fr(c) ** 2 for c in v)


def surd2(n):
    """sqrt of a positive integer as exam text"""
    return E(sqrt(n))


def ijx(e, name):
    """sympy coefficient e times unit name, e.g. 5√3 i -> '5√3 i', -5 j"""
    t = E(e)
    if t in ('1', '-1'): t = t[:-1]
    if '/' in t and not t.startswith('-'): t = '(%s)' % t
    elif '/' in t: t = '-(%s)' % t[1:]
    return t + ('' if t in ('', '-') else (' ' if '√' in t else '')) + name


def comb2(ex, ey):
    a = ijx(ex, 'i') if ex != 0 else ''
    b = ijx(ey, 'j') if ey != 0 else ''
    if not a: return b
    if not b: return a
    return a + (' - ' + b[1:] if b.startswith('-') else ' + ' + b)


def bearing(dx, dy):
    """i east, j north"""
    return math.degrees(math.atan2(dx, dy)) % 360


def edge(v, dp=1):
    f = v * 10 ** dp
    return abs(f % 1 - 0.5) < 0.02


# ---------------------------------------------------------------- magnitude/direction -> components
def f_tocomp():
    out = []
    for m, th in [(10, 30), (8, 60), (6, 45), (12, 120), (4, 135), (14, 150), (20, 210), (10, 240), (6, 300), (18, 330), (16, 225), (2, 315)]:
        ex, ey = simplify(m * cos(pi * th / 180)), simplify(m * sin(pi * th / 180))
        assert abs(float(ex) - m * math.cos(math.radians(th))) < 1e-9 and abs(float(ey) - m * math.sin(math.radians(th))) < 1e-9
        ans = comb2(ex, ey)
        q_ = 'The vector v has magnitude %d and makes an angle of %d° with the positive x-axis, measured anticlockwise.' % (m, th)
        parts = [('Write v in the form ai + bj, giving a and b as exact values.', [['M1', 'uses a = %d cos %d° and b = %d sin %d°' % (m, th, m, th)], ['A1', 'v = %s' % ans]])]
        out.append(item(DI, 1600, q_, parts=parts, source='Spec 10.2 (magnitude/direction form to component form; layout of 2023 P1 Q3)', tpl='mks_mag_tocomp',
                        expl='a = %d cos %d° = %s and b = %d sin %d° = %s, so v = %s.' % (m, th, E(ex), m, th, E(ey), ans)))
    # 3 s.f. versions, with a check part
    for m, th in [(25, 40), (13, 115), (9, 200), (30, 310), (17, 72), (40, 165)]:
        ex, ey = m * math.cos(math.radians(th)), m * math.sin(math.radians(th))
        if any(edge(abs(v) / 10 ** (math.floor(math.log10(abs(v))) - 2), 0) for v in (ex, ey)): continue
        def s3(v):
            d = max(0, 2 - math.floor(math.log10(abs(v))))
            return '%.*f' % (d, v)
        ans = '%si %s %sj' % (s3(ex), '-' if ey < 0 else '+', s3(abs(ey)))
        q_ = 'A displacement vector d has magnitude %d m and makes an angle of %d° with the unit vector i, measured anticlockwise.' % (m, th)
        parts = [('Write d in the form pi + qj, giving p and q to 3 significant figures.', [['M1', 'p = %d cos %d°, q = %d sin %d°' % (m, th, m, th)], ['A1', 'd = %s' % ans]]),
                 ('Show that your answer to (a) has magnitude %d m to 3 significant figures.' % m, [['B1', '√((%s)^2 + (%s)^2) = %s' % (s3(ex), s3(ey), '%.3g' % math.hypot(float(s3(ex)), float(s3(ey))))]])]
        if '%.3g' % math.hypot(float(s3(ex)), float(s3(ey))) != '%.3g' % m: continue
        out.append(item(DI, 1600, q_, parts=parts, source='Spec 10.2 (magnitude/direction form to component form; layout of 2023 P1 Q3)', tpl='mks_mag_tocomp',
                        expl='p = %d cos %d° = %s and q = %d sin %d° = %s.' % (m, th, s3(ex), m, th, s3(ey))))
    return out


# ---------------------------------------------------------------- components -> magnitude and direction
def f_todir():
    out = []
    for p, q in [(3, 4), (-5, 12), (8, -15), (-7, -24), (6, 2), (-4, 9), (12, -5), (-1, -3), (2, 7), (-9, 4), (5, -11), (-6, -8)]:
        L2 = p * p + q * q
        th = math.degrees(math.atan2(q, p)) % 360
        if edge(th): continue
        q_ = 'The vector a = %s' % vt((p, q), 'ij')
        parts = [('Find |a|, giving your answer as an exact value.', [['M1', '√((%d)^2 + (%d)^2)' % (p, q)], ['A1', '|a| = %s' % surd2(L2)]]),
                 ('Find the angle between a and the positive x-axis, measured anticlockwise, giving your answer in degrees to one decimal place.',
                  [['M1', 'tan α = %d/%d for the acute angle' % (abs(q), abs(p))], ['M1', 'adjusts for the quadrant'], ['A1', '%.1f°' % th]])]
        out.append(item(DI, 1610, q_, parts=parts, source='Spec 10.2 (component form to magnitude/direction form; layout of 2023 P1 Q3)', tpl='mks_mag_todir',
                        expl='|a| = √%d = %s. The acute angle with the x-axis is arctan(%d/%d) = %.1f°; a points %s, so the angle is %.1f°.' % (
                            L2, surd2(L2), abs(q), abs(p), math.degrees(math.atan(abs(q) / abs(p))),
                            ['into the first quadrant', 'into the second quadrant', 'into the third quadrant', 'into the fourth quadrant'][int(th // 90)], th)))
    # bearings: i east, j north, two legs
    for (p1, q1), (p2, q2) in [((3, 4), (5, -2)), ((-2, 6), (-4, 2)), ((7, 1), (-1, -9)), ((-3, -5), (-6, 2)), ((4, 4), (2, -7)), ((-8, 3), (5, 6)),
                               ((1, -6), (-7, -2)), ((6, 5), (3, -1))]:
        dx, dy = p1 + p2, q1 + q2
        b = bearing(dx, dy)
        if edge(b) or edge(math.hypot(dx, dy) % 1000, 2): continue
        q_ = ('In this question i and j are unit vectors due east and due north respectively, and distances are in km.\n'
              'A boat leaves the harbour H and sails with displacement (%s) km, then with displacement (%s) km, to reach the buoy B.') % (vt((p1, q1), 'ij'), vt((p2, q2), 'ij'))
        parts = [('Find vec(HB)', [['B1', vt((dx, dy), 'ij')]]),
                 ('Find the distance HB, giving your answer to 3 significant figures.', [['M1', '√((%d)^2 + (%d)^2)' % (dx, dy)], ['A1', '%s km' % ('%.3g' % math.hypot(dx, dy))]]),
                 ('Find the bearing of B from H, giving your answer to the nearest 0.1°', [['M1', 'a correct trig ratio for an angle in the triangle'], ['A1', '%05.1f°' % b]])]
        out.append(item(DI, 1640, q_, parts=parts, source='Spec 10.2 (direction of a vector as a bearing; layout of 2018 P2 Q2)', tpl='mks_mag_bearing',
                        expl='vec(HB) = %s, so HB = √%d = %.3g km. The bearing is the angle clockwise from north: %05.1f°.' % (vt((dx, dy), 'ij'), dx * dx + dy * dy, math.hypot(dx, dy), b)))
    return out


# ---------------------------------------------------------------- unit vector, then parallel with a given magnitude
def f_unit():
    out = []
    for v, k, sgn in [((2, -1, 2), 4, 1), ((3, 4, 12), 2, -1), ((6, -2, 3), 3, 1), ((1, 4, -8), 2, -1), ((4, 4, -7), 3, 1), ((2, 6, -9), 2, -1),
                      ((8, -4, 1), 2, 1), ((12, 3, -4), 2, -1), ((2, 3, 6), 5, 1), ((-6, 6, 7), 2, 1), ((9, -12, 20), 2, -1), ((3, 0, -4), 6, 1)]:
        L = math.isqrt(int(n2(v))); assert L * L == n2(v)
        u = tuple(Fr(c, L) for c in v)
        w = tuple(sgn * k * c for c in v)
        M = k * L
        assert n2(w) == M * M and all(a * k * sgn == b for a, b in zip(v, w))
        q_ = 'Relative to a fixed origin O, the vector a = %s' % vt(v)
        dirw = 'in the same direction as a' if sgn > 0 else 'in the opposite direction to a'
        parts = [('Find a unit vector in the direction of a.', [['M1', '|a| = √(%s) = %d' % (' + '.join('%d^2' % abs(c) for c in v if c), L)], ['A1', '(1/%d)(%s)' % (L, vt(v))]]),
                 ('Find the vector b, where b has magnitude %d and is %s.' % (M, dirw), [['M1', 'b = %s%d × the unit vector' % ('' if sgn > 0 else '-', M)], ['A1', 'b = %s' % vt(w)]])]
        out.append(item(MU, 1600, q_, parts=parts, source='Spec 10.2 (a unit vector in the direction of a; layout of 2023 P1 Q3)', tpl='mks_mag_unit',
                        expl='|a| = %d, so the unit vector is (1/%d)(%s). b = %s%d(1/%d)(%s) = %s.' % (L, L, vt(v), '' if sgn > 0 else '-', M, L, vt(v), vt(w))))
    return out


# ---------------------------------------------------------------- unknown from a magnitude
def f_unknown():
    out = []
    # v = (p, p + d, c) or (2p, c, p - d); |v| = sqrt(N)
    for (a1, b1), (a2, b2), c, N, cond in [((1, 0), (1, 2), -3, 29, 'a > 0'), ((2, 0), (1, -3), 4, 41, 'a < 0'), ((1, 0), (2, -1), 5, 54, 'a > 0'),
                                          ((1, 1), (1, -1), 6, 0, 'a > 0'), ((3, 0), (1, 4), -2, 0, 'a < 0'), ((1, -2), (2, 0), 3, 0, 'a > 0'),
                                          ((2, 1), (1, 3), -4, 0, 'a > 0'), ((1, 3), (3, 0), 1, 0, 'a < 0'), ((2, 0), (2, -5), 3, 0, 'a > 0'),
                                          ((1, 0), (1, 4), 2, 0, 'a < 0')]:
        # pick N so roots are rational with one each side of 0 when cond decides
        found = None
        for pr in range(1, 7):
            for q in range(-7, 0):
                for pp in ((pr, q), (q, pr)):
                    r1, r2 = pp
                    # (a1 p + b1)^2 + (a2 p + b2)^2 + c^2 = N  ->  A a^2 + B p + C - N = 0
                    A = a1 * a1 + a2 * a2; B = 2 * (a1 * b1 + a2 * b2); C = b1 * b1 + b2 * b2 + c * c
                    # roots r1, r2 need sum -B/A and product (C - N)/A
                    if Fr(-B, A) != r1 + r2: continue
                    Nn = C - A * r1 * r2
                    if Nn <= 0: continue
                    found = (sorted((r1, r2)), Nn); break
                if found: break
            if found: break
        if not found:
            # allow fractional second root
            A = a1 * a1 + a2 * a2; B = 2 * (a1 * b1 + a2 * b2); C = b1 * b1 + b2 * b2 + c * c
            for r1 in (3, -3, 2, -2, 4, -4, 5, -5):
                r2 = Fr(-B, A) - r1
                Nn = C - A * r1 * r2
                if Nn > 0 and r1 * r2 < 0:
                    found = (sorted((Fr(r1), r2)), Nn); break
        if not found: continue
        (r1, r2), Nn = found
        if Nn != int(Nn): continue
        Nn = int(Nn)
        ints = [r for r in (r1, r2) if Fr(r).denominator == 1]
        if not ints: continue
        keep = Fr(ints[-1]) if cond == 'a > 0' or len(ints) == 1 else Fr(ints[0])
        cond = 'a > 0' if keep > 0 else 'a < 0'
        if r1 * r2 >= 0: continue
        def comp(a, b):
            if a == 0: return str(b)
            t = ('' if a == 1 else str(a)) + 'a'
            return t if b == 0 else '%s %s %d' % (t, '+' if b > 0 else '-', abs(b))
        cs = [comp(a1, b1), comp(a2, b2), str(c)]
        vtxt = '(%s)i + (%s)j %s %sk' % (cs[0], cs[1], '+' if c > 0 else '-', '' if abs(c) == 1 else abs(c))
        vtxt = vtxt.replace('(a)i', 'ai').replace('(a)j', 'aj')
        for r in (r1, r2):
            assert (a1 * r + b1) ** 2 + (a2 * r + b2) ** 2 + c * c == Nn
        vk = (a1 * keep + b1, a2 * keep + b2, c)
        q_ = 'The vector v = %s, where a is a constant.\nGiven that |v| = %s' % (vtxt, surd2(Nn))
        A = a1 * a1 + a2 * a2; B = 2 * (a1 * b1 + a2 * b2); C = b1 * b1 + b2 * b2 + c * c - Nn
        g = math.gcd(math.gcd(A, B), C)
        quad = '%s = 0' % ' '.join(x for x in [('%da^2' % (A // g)).replace('1a^2', 'a^2') if A // g == 1 else '%da^2' % (A // g),
                                                ('%s %da' % ('+' if B > 0 else '-', abs(B // g))).replace(' 1a', ' a') if B else '',
                                                '%s %d' % ('+' if C > 0 else '-', abs(C // g)) if C else ''] if x)
        parts = [('find the two possible values of a.', [['M1', 'sets the sum of the squared components equal to %d' % Nn], ['A1', quad], ['M1', 'solves'], ['A1', 'a = %s, a = %s' % (F(r1), F(r2))]]),
                 ('Given also that %s, find a unit vector in the direction of v.' % cond, [['M1', 'substitutes a = %s and divides by %s' % (F(keep), surd2(Nn))], ['A1', '(1/%s)(%s)' % (den_(Nn), vt(vk))]])]
        out.append(item(MU, 1640, q_, parts=parts, source='Spec 10.2 (an unknown component from a magnitude; layout of 2018 P2 Q2)', tpl='mks_mag_unknown',
                        expl='Squaring the magnitude: %s, so a = %s or %s. With %s, a = %s and v = %s, giving (1/%s)(%s).' % (
                            quad, F(r1), F(r2), cond, F(keep), vt(vk), den_(Nn), vt(vk))))
    return out


# ---------------------------------------------------------------- a + λb: given magnitude (A), parallel to c (B)
def f_lambda():
    out = []
    for a, b, lams in [((2, 1), (1, -3), (1, -2)), ((3, -1), (1, 2), (2, -1)), ((1, 4), (2, -1), (3, -1)), ((-2, 3), (1, 1), (4, 1)),
                       ((4, 2), (-1, 3), (2, -3)), ((1, -5), (2, 1), (1, 3)), ((5, 0), (-1, 2), (1, 5)), ((-3, -2), (2, 1), (2, 3))]:
        # |a + λb|^2 = N has roots lams: (b.b) λ^2 + 2(a.b) λ + a.a - N = 0
        bb = n2(b); ab_ = a[0] * b[0] + a[1] * b[1]; aa = n2(a)
        if Fr(-2 * ab_, bb) != sum(lams):
            # choose b-scaled roots instead: second root from the sum
            l1 = lams[0]; l2 = Fr(-2 * ab_, bb) - l1
        else:
            l1, l2 = lams
        N = aa - bb * l1 * l2
        if N <= 0 or N != int(N): continue
        N = int(N)
        if l1 == l2: continue
        for l in (l1, l2):
            assert n2((a[0] + l * b[0], a[1] + l * b[1])) == N
        q_ = 'The vectors a and b are given by\na = %s\nb = %s' % (vt(a, 'ij'), vt(b, 'ij'))
        parts = [('Find the values of the constant λ for which |a + λb| = %s' % surd2(N),
                  [['M1', 'a + λb = (%s)i + (%s)j' % (lin(a[0], b[0]), lin(a[1], b[1]))], ['M1', 'squares and adds the components, sets equal to %d' % N],
                   ['A1', '%s = 0' % quadtxt(bb, 2 * ab_, aa - N)], ['A1', 'λ = %s, λ = %s' % (F(min(l1, l2)), F(max(l1, l2)))]])]
        out.append(item(MU, 1700, q_, parts=parts, source='Spec 10.2 (magnitude of a + λb leading to a quadratic; layout of 2018 P2 Q2)', tpl='mks_mag_lambda',
                        expl='a + λb = (%s)i + (%s)j. Its magnitude squared is %s = %d, so %s = 0 and λ = %s or %s.' % (
                            lin(a[0], b[0]), lin(a[1], b[1]), quadtxt(bb, 2 * ab_, aa), N, quadtxt(bb, 2 * ab_, aa - N), F(min(l1, l2)), F(max(l1, l2)))))
    for a, b, c in [((2, 1), (1, -3), (1, 1)), ((3, -1), (1, 2), (2, 1)), ((1, 4), (2, -1), (1, -2)), ((-2, 3), (1, 1), (3, 1)),
                    ((4, 2), (-1, 3), (1, 2)), ((1, -5), (2, 1), (1, -1)), ((5, 0), (-1, 2), (0, 1)), ((-3, -2), (2, 1), (1, 2))]:
        # (a + λb) parallel to c: (a0 + λ b0) c1 = (a1 + λ b1) c0
        den = b0c1 = b[0] * c[1] - b[1] * c[0]
        if den == 0: continue
        lam = Fr(a[1] * c[0] - a[0] * c[1], den)
        w = (a[0] + lam * b[0], a[1] + lam * b[1])
        assert w[0] * c[1] == w[1] * c[0]
        q_ = 'The vectors a and b are given by\na = %s\nb = %s' % (vt(a, 'ij'), vt(b, 'ij'))
        parts = [('Given that a + λb is parallel to %s, find the value of the constant λ.' % vt(c, 'ij'),
                  [['M1', 'a + λb = (%s)i + (%s)j' % (lin(a[0], b[0]), lin(a[1], b[1]))], ['M1', 'sets the ratio of components equal to %d : %d' % c], ['A1', 'λ = %s' % F(lam)]]),
                 ('Hence find the magnitude of a + λb for this value of λ.', [['M1', 'substitutes λ'], ['A1', surd_fr(n2(w))]])]
        out.append(item(DI, 1620, q_, parts=parts, source='Spec 10.2 (direction: a vector parallel to a given vector; layout of 2018 P2 Q2)', tpl='mks_mag_parallel',
                        expl='a + λb = (%s)i + (%s)j. Parallel to %s means the components are in the ratio %d : %d, giving λ = %s and a + λb = %s, of magnitude %s.' % (
                            lin(a[0], b[0]), lin(a[1], b[1]), vt(c, 'ij'), c[0], c[1], F(lam), vt(w, 'ij'), surd_fr(n2(w)))))
    return out


def lin(p, q):
    """p + qλ text"""
    if q == 0: return str(p)
    t = ('' if abs(q) == 1 else str(abs(q))) + 'λ'
    if p == 0: return ('-' if q < 0 else '') + t
    return '%d %s %s' % (p, '-' if q < 0 else '+', t)


def quadtxt(A, B, C):
    A, B, C = int(A), int(B), int(C)
    g = math.gcd(math.gcd(A, B), C) or 1
    A, B, C = A // g, B // g, C // g
    out = ('' if A == 1 else str(A)) + 'λ^2'
    if B: out += ' %s %sλ' % ('+' if B > 0 else '-', '' if abs(B) == 1 else abs(B))
    if C: out += ' %s %d' % ('+' if C > 0 else '-', abs(C))
    return out


def surd_fr(v):
    v = Fr(v)
    t = E(sqrt(R_(v.numerator, v.denominator)))
    if '/' in t and '√' in t.split('/')[0] and not t.split('/')[0].startswith('√'): t = '(%s)/%s' % tuple(t.split('/'))
    return t


def den_(n):
    t = E(sqrt(n))
    return '(%s)' % t if not t.startswith('√') and '√' in t else t


FAMILIES = [f_tocomp, f_todir, f_unit, f_unknown, f_lambda]
TPL_RATE = {'mks_mag_tocomp': 1600, 'mks_mag_todir': 1610, 'mks_mag_bearing': 1640, 'mks_mag_unit': 1600, 'mks_mag_unknown': 1640,
            'mks_mag_lambda': 1700, 'mks_mag_parallel': 1620}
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
