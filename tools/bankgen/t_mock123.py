"""Maths mock bank: 1.2.3 Simultaneous equations (22 Dec 2026).
No real 9MA0 question has been set on simultaneous equations on their own (docs/pure-guide-evidence.md), so this topic
is spec 2.4 fill (docs/maths-spec-coverage.md): "solve simultaneous equations in two variables by elimination and by
substitution, including one linear and one quadratic equation", with the spec's examples y = 2x + 3, y = x^2 - 4x + 8
and 2x - 3y = 6, x^2 - y^2 + 3x = 50. Layouts follow the short algebra parts of the real papers:
- a line and a quadratic curve: the points of intersection, then the length AB as a surd;
- a line and a second-degree equation in x and y (the spec's x^2 - y^2 + 3x = 50 form), solved by substitution;
- a line and a circle: the points where they meet, and the value of k for which a line is a tangent;
- a problem in context leading to x + y = p, xy = q (or similar).
Every pair of equations is found by a search over small integer coefficients so that the solutions are exact, and every
solution is substituted back into both original equations with Fractions."""
import math
from fractions import Fraction as Fr
from core import Q, text_key

T = '1.2.3 Simultaneous equations'
LQ, LC, TG = 'Linear and quadratic', 'Line and circle', 'Tangency'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def F_(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else ('-' if v < 0 else '') + '%d/%d' % (abs(v.numerator), v.denominator)


def poly(cs):
    """[(coef, body)] -> text, body '' for a constant"""
    out = []
    for c, b in cs:
        c = Fr(c)
        if c == 0: continue
        a = abs(c)
        t = (F_(a) if (a != 1 or b == '') else '') + b
        if not out: out.append(('-' if c < 0 else '') + t)
        else: out.append(('- ' if c < 0 else '+ ') + t)
    return ' '.join(out) if out else '0'


def qsolve(a, b, c):
    """rational roots of ax^2 + bx + c, or None"""
    a, b, c = Fr(a), Fr(b), Fr(c)
    D = b * b - 4 * a * c
    if D < 0: return None
    rn, rd = math.isqrt(D.numerator), math.isqrt(D.denominator)
    if rn * rn != D.numerator or rd * rd != D.denominator: return None
    r = Fr(rn, rd)
    return sorted({(-b - r) / (2 * a), (-b + r) / (2 * a)})


def surd(n):
    k, m = 1, n
    for f in range(2, int(math.isqrt(n)) + 1):
        while m % (f * f) == 0:
            m //= f * f
            k *= f
    if m == 1: return str(k)
    return ('√%d' % m) if k == 1 else '%d√%d' % (k, m)


def pt(p):
    return '(%s, %s)' % (F_(p[0]), F_(p[1]))


# ---------------------------------------------------------------- line and quadratic curve, then AB
def f_curve():
    out = []
    seen = set()
    cands = []
    for m in (1, 2, 3, -1, -2, 4):
        for k in (3, -1, 5, 2, -4, 7):
            for p in (-4, -3, -2, 2, 3, 5):
                for q in (8, -2, 1, 6, -5, 4):
                    rts = qsolve(1, p - m, q - k)
                    if not rts or len(rts) != 2 or any(r.denominator != 1 for r in rts): continue
                    if rts[0] == rts[1] or abs(rts[0]) > 8 or abs(rts[1]) > 8: continue
                    cands.append((m, k, p, q, rts))
    for m, k, p, q, rts in cands[::7][:12]:
        P = [(r, m * r + k) for r in rts]
        for X, Y in P:
            assert Y == X * X + p * X + q and Y == m * X + k
        d2 = (P[1][0] - P[0][0]) ** 2 + (P[1][1] - P[0][1]) ** 2
        line = 'y = %s' % poly([(m, 'x'), (k, '')])
        curve = 'y = %s' % poly([(1, 'x^2'), (p, 'x'), (q, '')])
        key = (line, curve)
        if key in seen: continue
        seen.add(key)
        q_ = 'The line l has equation %s\nThe curve C has equation %s\nThe line l meets the curve C at the points A and B.' % (line, curve)
        parts = [('Use algebra to find the coordinates of A and B.', [['M1', 'eliminates y: %s = %s' % (poly([(1, 'x^2'), (p, 'x'), (q, '')]), poly([(m, 'x'), (k, '')]))],
                                                                     ['M1', 'collects and solves %s = 0' % poly([(1, 'x^2'), (p - m, 'x'), (q - k, '')])],
                                                                     ['A1', 'x = %s and x = %s' % (F_(rts[0]), F_(rts[1]))], ['A1', '%s and %s' % (pt(P[0]), pt(P[1]))]]),
                 ('Find the exact length of AB, giving your answer as a simplified surd.', [['M1', '√((%s)^2 + (%s)^2)' % (F_(P[1][0] - P[0][0]), F_(P[1][1] - P[0][1]))], ['A1', surd(int(d2))]])]
        out.append(item(LQ, 1600, q_, parts=parts, source='Spec 2.4 (one linear and one quadratic equation, the spec\'s y = 2x + 3, y = x^2 - 4x + 8 form; layout of 2020 Nov P1 Q7)', tpl='mks_sim_curve',
                        expl='Set the two expressions for y equal: %s = 0, so x = %s or %s. Substituting into the line gives %s and %s. AB = √%d = %s.' % (
                            poly([(1, 'x^2'), (p - m, 'x'), (q - k, '')]), F_(rts[0]), F_(rts[1]), pt(P[0]), pt(P[1]), d2, surd(int(d2)))))
    return out


# ---------------------------------------------------------------- the spec's 2x - 3y = 6, x^2 - y^2 + 3x = 50 form
def f_conic():
    out = []
    found = []
    for a, b, c in [(2, -3, 6), (1, 2, 7), (3, -1, 4), (1, -1, 2), (2, 1, 9), (1, 3, 5), (4, -3, 2), (3, 2, 12), (1, -2, -3), (5, -2, 3)]:
        for al, be, ga, de in [(1, -1, 3, 0), (1, 1, 0, -2), (2, -1, 0, 1), (1, 2, -1, 0), (1, -3, 0, 4), (3, 1, 2, 0), (1, 1, -4, 2), (2, 1, 0, -3), (1, -2, 5, 0)]:
            # x^2-term coefficient al, y^2 coefficient be, x coefficient ga, xy coefficient de; constant s from a nice point
            # substitute x from the line: a x + b y = c -> x = (c - b y)/a
            def Qf(X, Y): return al * X * X + be * Y * Y + ga * X + de * X * Y
            # pick an integer point on the line to fix s
            for y0 in range(-6, 7):
                X0 = Fr(c - b * y0, a)
                if X0.denominator != 1: continue
                s = Qf(X0, y0)
                # quadratic in y: al((c - b y)/a)^2 + be y^2 + ga (c - b y)/a + de y (c - b y)/a - s = 0
                A_ = Fr(al * b * b, a * a) + be - Fr(de * b, a)
                B_ = Fr(-2 * al * b * c, a * a) - Fr(ga * b, a) + Fr(de * c, a)
                C_ = Fr(al * c * c, a * a) + Fr(ga * c, a) - s
                if A_ == 0: continue
                rts = qsolve(A_, B_, C_)
                if not rts or len(rts) != 2: continue
                if any(abs(r) > 12 or r.denominator > 3 for r in rts): continue
                pts = [(Fr(c - b * r, a), r) for r in rts]
                if any(p[0].denominator > 3 for p in pts): continue
                if s == 0 or abs(s) > 120: continue
                found.append((a, b, c, al, be, ga, de, s, pts))
                break
            if len(found) >= 12: break
        if len(found) >= 12: break
    for a, b, c, al, be, ga, de, s, pts in found[:12]:
        for X, Y in pts:
            assert a * X + b * Y == c and al * X * X + be * Y * Y + ga * X + de * X * Y == s
        lin = '%s = %d' % (poly([(a, 'x'), (b, 'y')]), c)
        quad = '%s = %d' % (poly([(al, 'x^2'), (de, 'xy'), (be, 'y^2'), (ga, 'x')]), s)
        q_ = 'Solve the simultaneous equations\n%s\n%s' % (lin, quad)
        scheme = [['M1', 'makes x or y the subject of the linear equation and substitutes into the quadratic'],
                  ['A1', 'a correct three-term quadratic in one variable'], ['M1', 'solves their quadratic'],
                  ['A1', 'one correct pair'], ['A1', 'x = %s, y = %s and x = %s, y = %s' % (F_(pts[0][0]), F_(pts[0][1]), F_(pts[1][0]), F_(pts[1][1]))]]
        out.append(item(LQ, 1620, q_, scheme=scheme, source='Spec 2.4 (the spec\'s 2x - 3y = 6, x^2 - y^2 + 3x = 50 form; layout of 2020 Nov P1 Q7)', tpl='mks_sim_conic',
                        expl='Rearrange the linear equation and substitute: a quadratic in one variable with two solutions, each paired with its partner from the linear equation: %s and %s.' % (pt(pts[0]), pt(pts[1]))))
    return out


# ---------------------------------------------------------------- line and circle, tangency
def f_circle():
    out = []
    # circle (x - a)^2 + (y - b)^2 = r^2 with integer points where line meets
    cands = []
    for a, b in [(2, 1), (0, 0), (-1, 3), (3, -2), (1, 1), (-2, 0), (4, 2), (0, -3), (2, 2), (-3, -1), (5, 1), (-4, 3)]:
        for m, k in [(1, 2), (1, -1), (2, 0), (-1, 5), (1, 1), (-1, 3), (3, -10), (1, 5), (-1, 0), (2, 3), (-2, 4), (3, 1)]:
            for r2 in (5, 10, 13, 17, 20, 25, 26, 29, 34, 40, 45, 50):
                A_ = 1 + m * m; B_ = -2 * a + 2 * m * (k - b); C_ = a * a + (k - b) ** 2 - r2
                rts = qsolve(A_, B_, C_)
                if rts and len(rts) == 2 and all(r.denominator == 1 for r in rts):
                    cands.append(((a, b, r2), (m, k)))
    picked, usedc, usedl = [], set(), {}
    for rnd in range(3):
        for c_, l_ in cands:
            if len(picked) >= 18: break
            if (c_[:2], rnd) in usedc or usedl.get(l_, 0) > rnd or (c_, l_) in picked: continue
            if any(p[0][:2] == c_[:2] and p[1] == l_ for p in picked): continue
            usedc.add((c_[:2], rnd)); usedl[l_] = usedl.get(l_, 0) + 1; picked.append((c_, l_))
    for c_, l_ in cands[::5]:
        if len(picked) >= 18: break
        if (c_, l_) not in picked: picked.append((c_, l_))
    for (a, b, r2), (m, k) in picked:
        # y = m x + k into the circle
        A_ = 1 + m * m; B_ = -2 * a + 2 * m * (k - b); C_ = a * a + (k - b) ** 2 - r2
        rts = qsolve(A_, B_, C_)
        if not rts or len(rts) != 2: continue
        P = [(X, m * X + k) for X in rts]
        for X, Y in P:
            assert (X - a) ** 2 + (Y - b) ** 2 == r2
        circ = 'x^2 + y^2' + ('' if (a, b) == (0, 0) else ' ' + ('+ ' if poly([(-2 * a, 'x'), (-2 * b, 'y')])[0] != '-' else '- ') + poly([(-2 * a, 'x'), (-2 * b, 'y')]).lstrip('-')) + ' = %d' % (r2 - a * a - b * b)
        line = 'y = %s' % poly([(m, 'x'), (k, '')])
        q_ = 'The circle C has equation %s\nThe line l has equation %s' % (circ, line)
        parts = [('Find the coordinates of the points where l meets C.', [['M1', 'substitutes y = %s into C' % poly([(m, 'x'), (k, '')])], ['A1', '%s = 0 (or a multiple)' % poly([(A_, 'x^2'), (B_, 'x'), (C_, '')])],
                                                                         ['M1', 'solves for x and finds y'], ['A1', '%s and %s' % (pt(P[0]), pt(P[1]))]])]
        out.append(item(LC, 1620, q_, parts=parts, source='Spec 2.4 (a line meeting a circle by substitution; layout of 2023 P1 Q10)', tpl='mks_sim_circle',
                        expl='Substitute the line into the circle: %s = 0, so x = %s or %s, giving %s and %s.' % (poly([(A_, 'x^2'), (B_, 'x'), (C_, '')]), F_(rts[0]), F_(rts[1]), pt(P[0]), pt(P[1]))))
    # tangency: y = m x + k is a tangent to x^2 + y^2 = r2 -> k^2 = r2 (1 + m^2)
    for m, r2 in [(2, 5), (1, 8), (3, 10), (-2, 20), (-1, 18), (2, 45), (1, 2), (-3, 40), (1, 32), (2, 20), (-1, 50), (3, 40), (-2, 45), (1, 18)]:
        k2 = r2 * (1 + m * m)
        k = math.isqrt(k2)
        if k * k != k2: continue
        xt = Fr(-m * k, 1 + m * m); yt = m * xt + k
        assert xt * xt + yt * yt == r2
        q_ = 'The line with equation y = %s + k, where k is a positive constant, is a tangent to the circle with equation x^2 + y^2 = %d' % (poly([(m, 'x')]), r2)
        parts = [('Find the value of k.', [['M1', 'substitutes: x^2 + (%s + k)^2 = %d' % (poly([(m, 'x')]), r2)], ['M1', 'uses b^2 - 4ac = 0 for the quadratic in x'], ['A1', 'k = %d' % k]]),
                 ('Find the coordinates of the point of contact.', [['M1', 'solves the repeated root x = -b/(2a)'], ['A1', pt((xt, yt))]])]
        out.append(item(TG, 1700, q_, parts=parts, source='Spec 2.4 (a line tangent to a circle: one repeated solution; layout of 2023 P1 Q10)', tpl='mks_sim_tangent',
                        expl='Substituting gives %sx^2 + %dkx + k^2 - %d = 0. A tangent meets once, so the discriminant is 0: k^2 = %d, k = %d. The repeated root is x = %s, y = %s.' % (
                            1 + m * m, 2 * m, r2, k2, k, F_(xt), F_(yt))))
    return out


# ---------------------------------------------------------------- context
def f_context():
    out = []
    for kind, p, q in [('field', 50, 600), ('field', 34, 60), ('pen', 23, 120), ('field', 70, 1200), ('pen', 17, 72), ('field', 26, 168),
                       ('tile', 13, 40), ('tile', 19, 84)]:
        # sides x, y with x + y = p (half perimeter for field/pen) and xy = q
        rts = qsolve(1, -p, q)
        if not rts or len(rts) != 2: continue
        L, W = rts[1], rts[0]
        if kind == 'field':
            q_ = 'A rectangular field has a perimeter of %d m and an area of %d m^2. The field is x m long and y m wide, where x > y.' % (2 * p, q)
            eqs = 'x + y = %d and xy = %d' % (p, q)
        elif kind == 'pen':
            q_ = 'A farmer uses %d m of fencing to make a rectangular pen against a long straight wall, so fencing is needed on three sides only. The side parallel to the wall is x m and each of the other two sides is y m. The area of the pen is %d m^2.' % (2 * p, q)
            # x + 2y = 2p, xy = q -> different system
            rts2 = qsolve(2, -2 * p, q)
            if not rts2: continue
            sols = [(2 * p - 2 * y_, y_) for y_ in rts2 if 2 * p - 2 * y_ > 0]
            if len(sols) != 2: continue
            eqs = 'x + 2y = %d and xy = %d' % (2 * p, q)
            parts = [('Write down two equations in x and y.', [['B1', 'x + 2y = %d'], ['B1', 'xy = %d' % q]]),
                     ('Find the two possible pairs of dimensions of the pen.', [['M1', 'substitutes x = %d - 2y into xy = %d' % (2 * p, q)], ['M1', 'solves 2y^2 - %dy + %d = 0' % (2 * p, q)],
                                                                               ['A1', 'x = %s, y = %s or x = %s, y = %s' % (F_(sols[0][0]), F_(sols[0][1]), F_(sols[1][0]), F_(sols[1][1]))]])]
            parts[0][1][0][1] = 'x + 2y = %d' % (2 * p)
            for X, Y in sols: assert X + 2 * Y == 2 * p and X * Y == q
            out.append(item(LQ, 1620, q_, parts=parts, source='Spec 2.4 (simultaneous equations from a context; layout of 2025 P2 Q11)', tpl='mks_sim_pen',
                            expl='Fencing: x + 2y = %d. Area: xy = %d. Substituting gives 2y^2 - %dy + %d = 0, so y = %s or %s.' % (2 * p, q, 2 * p, q, F_(sols[0][1]), F_(sols[1][1]))))
            continue
        else:
            q_ = 'A rectangular tile has a perimeter of %d cm and an area of %d cm^2. Its sides are x cm and y cm, where x > y.' % (2 * p, q)
            eqs = 'x + y = %d and xy = %d' % (p, q)
        assert L + W == p and L * W == q
        parts = [('Write down two equations in x and y.', [['B1', 'x + y = %d (from 2x + 2y = %d)' % (p, 2 * p)], ['B1', 'xy = %d' % q]]),
                 ('Solve your equations to find x and y.', [['M1', 'substitutes y = %d - x into xy = %d' % (p, q)], ['M1', 'solves x^2 - %dx + %d = 0' % (p, q)], ['A1', 'x = %s, y = %s' % (F_(L), F_(W))]])]
        out.append(item(LQ, 1600, q_, parts=parts, source='Spec 2.4 (simultaneous equations from a context; layout of 2025 P2 Q11)', tpl='mks_sim_context',
                        expl='%s. Substituting gives x^2 - %dx + %d = 0, so x = %s and y = %s (taking x > y).' % (eqs, p, q, F_(L), F_(W))))
    return out


FAMILIES = [f_curve, f_conic, f_circle, f_context]
TPL_RATE = {'mks_sim_curve': 1600, 'mks_sim_conic': 1620, 'mks_sim_circle': 1620, 'mks_sim_tangent': 1700, 'mks_sim_context': 1600, 'mks_sim_pen': 1620}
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
