"""Maths mock bank: 1.5.0 Sine and cosine rules, radians (18 Dec 2026). Twins of the real 9MA0 questions on this topic
(docs/pure-guide-evidence.md + 2026 P1 Q7). Same part structure, marks and wording as the real question; scheme codes
from the real schemes where held. Every answer is checked numerically (areas by a polygon of the drawn region too).
Already twinned elsewhere, so not repeated: 2020 Nov P1 Q11 (1.3.1), 2022 P1 Q15 and 2025 P1 Q15 (1.7.2). The vector
questions in the evidence list (2021 Nov P1 Q6, 2022 P1 Q9, 2026 P2 Q7) are left for the vectors topics."""
import math
import re
from sympy import Rational as Q_, sqrt, pi, nsimplify
from core import Q, text_key
import svgfig
from t_mock184 import fr
from t_mock131 import eqframe

T = '1.5.0 Sine and cosine rules, radians'
ARC, RULES = 'Arcs and sectors', 'Sine and cosine rules'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    def tidy(s_):
        s_ = s_.replace('**', '^').replace('*', ' ').replace('  ', ' ')
        return re.sub(r'(?<![\^\d])(\d+) ([xykt])(?![a-z])', r'\1\2', s_)
    if parts: parts = [(tidy(a), [[c[0], tidy(c[1])] for c in b]) for a, b in parts]
    if scheme: scheme = [[c[0], tidy(c[1])] for c in scheme]
    it = Q(T, sub, 'exam', tidy(q), parts=parts, scheme=scheme, expl=tidy(expl), source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def bad(v, d):
    """True when v is too close to a rounding boundary at d decimal places"""
    f = abs(float(v)) * 10 ** d
    return abs(f - math.floor(f) - 0.5) < 0.03


def sf3(v):
    return float('%.3g' % v)


def s3(v):
    d = 2 - int(math.floor(math.log10(abs(v))))
    assert not bad(v, d), v
    return ('%.' + str(max(d, 0)) + 'f') % v


def rt(n):
    n = int(n)
    for f_ in range(int(math.isqrt(n)), 0, -1):
        if n % (f_ * f_) == 0:
            m = n // (f_ * f_)
            return str(f_) if m == 1 else (('√%d' % m) if f_ == 1 else '%d√%d' % (f_, m))


# ---------------------------------------------------------------- drawing helpers (maths coordinates, equal scale)
def arc(cx, cy, r, a0, a1, n=60):
    return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


def path(F, pts, closed=False, dash=False, width=1.5):
    F.out.append('<path d="M%s%s" fill="none" stroke="#000" stroke-width="%s"%s/>' % (
        ' L'.join('%.1f,%.1f' % (F.sx(a), F.sy(b)) for a, b in pts), ' Z' if closed else '', width, ' stroke-dasharray="5,4"' if dash else ''))


def poly_area(pts):
    return abs(sum(pts[i][0] * pts[i - 1][1] - pts[i - 1][0] * pts[i][1] for i in range(len(pts)))) / 2


def frame(pts, size=330, m=0.18):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    w = max(xs) - min(xs); h = max(ys) - min(ys); e = m * max(w, h)
    return eqframe(min(xs) - e, max(xs) + e, min(ys) - e, max(ys) + e, size=size)


def lab(F, p, s, d, it=True, dist=14):
    """label s near point p, pushed dist px in direction angle d (radians, maths sense)"""
    F.out.append(svgfig._t(F.sx(p[0]) + dist * math.cos(d), F.sy(p[1]) - dist * math.sin(d) + 5, s, it))


def centroid(pts):
    a = cx = cy = 0
    for i in range(len(pts)):
        x0, y0 = pts[i - 1]; x1, y1 = pts[i]
        c = x0 * y1 - x1 * y0; a += c; cx += (x0 + x1) * c; cy += (y0 + y1) * c
    return (cx / (3 * a), cy / (3 * a))


def mid(p, q_):
    return ((p[0] + q_[0]) / 2, (p[1] + q_[1]) / 2)


def note(F, s):
    F.out.append(svgfig._t(F.W - 8, 18, s, False, anchor='end'))


# ---------------------------------------------------------------- 2018 P1 Q3: sector, area given, perimeter = m × arc, exact r
def fig_sector(r, th, rl, tl, lA='A', lB='B'):
    A = (r * math.cos(th / 2), r * math.sin(th / 2)); B = (r * math.cos(-th / 2), r * math.sin(-th / 2))
    pts = [(0, 0)] + arc(0, 0, r, -th / 2, th / 2)
    F = frame(pts + [(0, r * 0.6), (0, -r * 0.6)], size=300)
    path(F, [(0, 0), A]); path(F, [(0, 0), B]); path(F, arc(0, 0, r, -th / 2, th / 2))
    lab(F, (0, 0), 'O', math.pi, False)
    lab(F, A, lA, th / 2); lab(F, B, lB, -th / 2)
    lab(F, mid((0, 0), A), rl, th / 2 + math.pi / 2, False, 12)
    lab(F, mid((0, 0), B), rl, -th / 2 - math.pi / 2, False, 12)
    lab(F, (0, 0), tl, 0, it=(tl == 'θ'), dist=30)
    return F.svg()


def f_sector_m():
    out = []
    for m_, S, u in [(3, 10, 'cm'), (5, 7, 'cm'), (6, 8, 'm'), (4, 15, 'cm'), (7, 5, 'm')]:
        th = Q_(2, m_ - 1); r2 = S * (m_ - 1); r = math.sqrt(r2)
        assert abs(0.5 * r2 * float(th) - S) < 1e-12 and abs(2 * r + r * float(th) - m_ * r * float(th)) < 1e-12
        q_ = ('Figure 1 shows a sector AOB of a circle with centre O and radius r %s.\nThe angle AOB is θ radians.\nThe area of the sector AOB is %d %s^2\n'
              'Given that the perimeter of the sector is %d times the length of the arc AB, find the exact value of r.' % (u, S, u, m_))
        sch = [['B1', 'states or uses 1/2 r^2θ = %d' % S],
               ['B1', 'states or uses 2r + rθ = %drθ' % m_],
               ['M1', 'attempts to solve: θ = %s, so r^2 = %d' % (fr(th), r2)],
               ['A1', 'r = %s' % rt(r2)]]
        out.append(item(ARC, 1660, q_, scheme=sch, source='2018 P1 Q3', tpl='mk150_sector_m', diagram=fig_sector(1, 1.0, 'r %s' % u, 'θ'),
                        expl='The perimeter is 2r + rθ, so 2r + rθ = %drθ gives 2 = %dθ and θ = %s. Then 1/2 r^2(%s) = %d gives r^2 = %d and r = %s. Twin of 2018 P1 Q3.' % (
                            m_, m_ - 1, fr(th), fr(th), S, r2, rt(r2))))
    return out


def pit(v):
    """rational multiple of π as text: π/4, 2π/9, 3π"""
    v = Q_(v)
    n = '' if v.p == 1 else str(v.p)
    return '%sπ' % n if v.q == 1 else '%sπ/%d' % (n, v.q)


# ---------------------------------------------------------------- 2019 P2 Q3: a student uses degrees in a radian formula
def f_degrees_error():
    out = []
    for r, d, kind in [(6, 50, 'area'), (8, 45, 'arc'), (4, 120, 'area'), (9, 80, 'arc'), (10, 36, 'area')]:
        thr = Q_(d, 180)  # θ = thr × π
        if kind == 'area':
            wrong = Q_(1, 2) * r * r * d; right = Q_(1, 2) * r * r * thr
            lines = 'Area of sector = 1/2 r^2θ\n= 1/2 × %d^2 × %d\n= %s cm^2' % (r, d, fr(wrong))
            what, form = 'area', '1/2 × %d^2 × %s' % (r, pit(thr))
            unit = 'cm^2'
        else:
            wrong = r * d; right = r * thr
            lines = 'Arc length = rθ\n= %d × %d\n= %s cm' % (r, d, fr(wrong))
            what, form = 'length of the arc AB', '%d × %s' % (r, pit(thr))
            unit = 'cm'
        ex = right
        ext = pit(ex)
        val = float(ex) * math.pi
        rad = pit(thr)
        q_ = ('Figure 1 shows a sector AOB of a circle with centre O, radius %d cm and angle AOB = %d°\nThe attempt of a student to find the %s of the sector is shown below.\n%s'
              % (r, d, what, lines))
        parts = [('Explain the error made by this student.',
                  [['B1', 'the angle has been used in degrees; the formula needs θ in radians']]),
                 ('Write out a correct solution.',
                  [['M1', 'converts %d° = %s radians and uses %s' % (d, rad, '1/2 r^2θ' if kind == 'area' else 'rθ')],
                   ['A1', '%s = %s %s (awrt %s)' % (form, ext, unit, s3(val))]])]
        out.append(item(ARC, 1600, q_, parts=parts, source='2019 P2 Q3', tpl='mk150_degrees_error', diagram=fig_sector(1, d * math.pi / 180, '%d cm' % r, '%d°' % d),
                        expl='The formula %s only works with θ in radians. %d° = %s radians, so the %s is %s = %s %s, which is about %s %s. Twin of 2019 P2 Q3.' % (
                            '1/2 r^2θ' if kind == 'area' else 'rθ', d, rad, what, form, ext, unit, s3(val), unit)))
    return out


# ---------------------------------------------------------------- 2021 Nov P2 Q6: three sectors on a straight line
def fig_three(a, b, th, ra='r', rb='2r'):
    al = (math.pi - th) / 2
    A = (-a, 0); D = (a, 0); Bp = (a * math.cos(math.pi - al), a * math.sin(math.pi - al)); Ep = (b * math.cos(math.pi - al), b * math.sin(math.pi - al))
    Fp = (b * math.cos(al), b * math.sin(al)); Cp = (a * math.cos(al), a * math.sin(al))
    pts = [A] + arc(0, 0, a, math.pi, math.pi - al) + [Ep] + arc(0, 0, b, math.pi - al, al) + [Cp] + arc(0, 0, a, al, 0) + [D]
    F = frame(pts + [(0, -0.25 * b)], size=340, m=0.12)
    path(F, pts + [A]); path(F, [(0, 0), Ep]); path(F, [(0, 0), Fp])
    lab(F, (0, 0), 'O', -math.pi / 2, False)
    lab(F, A, 'A', math.pi); lab(F, D, 'D', 0)
    lab(F, Bp, 'B', math.pi - al + 0.5); lab(F, Cp, 'C', al - 0.5)
    lab(F, Ep, 'E', math.pi - al); lab(F, Fp, 'F', al)
    lab(F, (0, 0), 'θ', math.pi / 2, dist=26)
    lab(F, mid((0, 0), A), ra, -math.pi / 2, False, 12)
    lab(F, mid((0, 0), D), ra, -math.pi / 2, False, 12)
    lab(F, (0.78 * Ep[0], 0.78 * Ep[1]), rb, math.pi - al + math.pi / 2, False, 14)
    return F.svg()


def sq_(x):
    return 'r^2' if x == 'r' else '(%s)^2' % x


def f_three_sectors():
    out = []
    for a, b in [(1, 3), (2, 3), (1, 4), (2, 5), (3, 4)]:
        ra = 'r' if a == 1 else '%dr' % a; rb = '%dr' % b
        k1, k2 = b * b - a * a, a * a  # area = 1/2 r^2(k1 θ + k2 π)
        th = 0.9
        num = a * a * ((math.pi - th) / 2) + 0.5 * b * b * th
        assert abs(num - 0.5 * (k1 * th + k2 * math.pi)) < 1e-12
        per = 2 * b + a * math.pi + (b - a) * th
        al = (math.pi - th) / 2
        assert abs(per - (2 * a + 2 * (b - a) + 2 * a * al + b * th)) < 1e-12
        ar_t = '1/2 r^2(%sθ + %sπ)' % (k1, '' if k2 == 1 else k2)
        per_t = 'r(%d + %sπ + %sθ)' % (2 * b, '' if a == 1 else a, '' if b - a == 1 else b - a)
        q_ = ('Figure 1 shows the plan of a flower bed ABEFCDA made from three sectors with common centre O, where\n'
              '• OAB and OCD are sectors of a circle of radius %s\n• OEF is a sector of a circle of radius %s\n'
              '• AOD is a straight line, B lies on OE and C lies on OF\n• angle EOF = θ radians and angle AOB = angle COD' % (ra, rb))
        parts = [('Find, in terms of θ, the size of angle AOB.', [['B1', 'angle AOB = (π - θ)/2']]),
                 ('Show that the area of the flower bed is\n%s' % ar_t,
                  [['M1', 'a full strategy: 2 × 1/2 %s((π - θ)/2) + 1/2 %sθ' % (sq_(ra), sq_(rb))],
                   ['A1*', '%s, cso' % ar_t]]),
                 ('Find the perimeter of the flower bed, giving your answer in simplest form in terms of r and θ.',
                  [['M1', 'a full strategy: %dr + 2%s((π - θ)/2) + %sθ' % (2 * b, ra, rb)],
                   ['A1', per_t]])]
        out.append(item(ARC, 1660, q_, parts=parts, source='2021 Nov P2 Q6', tpl='mk150_three_sectors', diagram=fig_three(a, b, 1.0, ra, rb),
                        expl='The three angles at O make a straight line, so angle AOB = (π - θ)/2. Area = 2 × 1/2 %s((π - θ)/2) + 1/2 %sθ = %s. The perimeter has straight parts OA + BE + FC + DO = %dr, two short arcs of total %s(π - θ) and the long arc %sθ, giving %s. Twin of 2021 Nov P2 Q6.' % (
                            sq_(ra), sq_(rb), ar_t, 2 * b, ra, rb, per_t)))
    return out


# ---------------------------------------------------------------- 2023 P1 Q8: stage plan, sector + two congruent triangles
def fig_stage(phi, r, half, ob):
    be = (math.pi - phi) / 2
    O = (0, 0); A = (-half, 0); G = (half, 0)
    C = (r * math.cos(math.pi - be), r * math.sin(math.pi - be)); E = (r * math.cos(be), r * math.sin(be))
    B = (ob * math.cos(math.pi - be), ob * math.sin(math.pi - be)); Fp = (ob * math.cos(be), ob * math.sin(be))
    D = (0, r)
    pts = [A, B, C] + arc(0, 0, r, math.pi - be, be) + [E, Fp, G]
    F = frame(pts + [(0, -0.12 * r)], size=360, m=0.14)
    path(F, pts, closed=True); path(F, [O, C]); path(F, [O, E])
    for p, s, d in [(A, 'A', -math.pi / 2), (G, 'G', -math.pi / 2), (O, 'O', -math.pi / 2), (B, 'B', math.pi - be), (Fp, 'F', be),
                    (C, 'C', -math.pi / 2 + 0.3), (E, 'E', -math.pi / 2 - 0.3), (D, 'D', math.pi / 2)]:
        lab(F, p, s, d, False)
    lab(F, O, 'φ', math.pi / 2, dist=24)
    F.out.append(svgfig._t(F.W / 2, 16, 'FRONT OF STAGE', False))
    F.out.append(svgfig._t(F.W / 2, F.H - 6, 'BACK OF STAGE', False))
    return F.svg()


def f_stage():
    out = []
    for phi, r, aog, bc in [(2.2, 10, 12, 3), (2.4, 11, 14, 3), (2.1, 14, 18, 4), (2.5, 8, 10, 3.5), (2.0, 13, 16, 3.2)]:
        L = round(phi * r, 4); be = (math.pi - phi) / 2
        assert not bad(be, 3)
        P = L + 2 * bc
        ob = r + bc
        sector = 0.5 * r * r * phi
        tri = 0.5 * (aog / 2) * ob * math.sin(round(be, 3)); tri_e = 0.5 * (aog / 2) * ob * math.sin(be)
        tot, tot_e = sector + 2 * tri, sector + 2 * tri_e
        assert round(tot) == round(tot_e) and abs(tot - math.floor(tot) - 0.5) > 0.06
        Lt = ('%g' % L); Pt = ('%g' % P); phit = '%g' % phi; bct = '%g' % bc; obt = '%g' % ob
        q_ = ('Figure 1 shows the plan view of a stage.\nThe plan view shows two congruent triangles ABO and GFO joined to a sector OCDEO of a circle, centre O, where\n'
              '• angle COE = %s radians\n• arc length CDE = %s m\n• AOG is a straight line of length %d m' % (phit, Lt, aog))
        parts = [('Show that OC = %d m.' % r, [['M1', 'OC × %s = %s' % (phit, Lt)], ['A1*', 'OC = %s/%s = %d m' % (Lt, phit, r)]]),
                 ('Show that the size of angle AOB is %.3f radians correct to 3 decimal places.' % be,
                  [['M1', '2 × angle AOB = π - %s' % phit], ['A1*', '(π - %s)/2 = %.3f rad' % (phit, be)]]),
                 ('Given that the total length of the front of the stage, BCDEF, is %s m,\nfind the total area of the stage, giving your answer to the nearest square metre.' % Pt,
                  [['M1', 'area OCDE = 1/2 × %d^2 × %s' % (r, phit)],
                   ['A1', '= %g m^2' % round(sector, 2)],
                   ['B1', 'OB = (%s - %s)/2 + %d = %s m' % (Pt, Lt, r, obt)],
                   ['M1', 'area of OAB = 1/2 × %s × %g × sin %.3f (= %.2f)' % (obt, aog / 2, be, tri)],
                   ['dM1', 'total area = %g + 2 × %.2f' % (round(sector, 2), tri)],
                   ['A1', 'awrt %d m^2' % round(tot)]])]
        out.append(item(ARC, 1800, q_, parts=parts, source='2023 P1 Q8', tpl='mk150_stage', diagram=fig_stage(phi, r, aog / 2, ob),
                        expl='Arc = rθ, so OC = %s/%s = %d. The angles at O on the straight line AOG add to π, and the triangles are congruent, so angle AOB = (π - %s)/2 = %.3f. BC = EF = (%s - %s)/2 = %s, so OB = %s. Area = 1/2(%d^2)(%s) + 2 × 1/2(%g)(%s) sin %.3f = %.1f, so %d m^2. Twin of 2023 P1 Q8.' % (
                            Lt, phit, r, phit, be, Pt, Lt, bct, obt, r, phit, aog / 2, obt, be, tot, round(tot))))
    return out


# ---------------------------------------------------------------- 2024 P1 Q11: badge, semicircle and an arc centre A
def fig_badge(R, v):
    A = (-R, 0); C = (R, 0); O = (0, 0); B = (-R / 2, R * math.sqrt(3) / 2)
    small = arc(-R, 0, R, 0, math.pi / 3)  # O to B, centre A
    if v == 1: reg = small + arc(0, 0, R, 2 * math.pi / 3, 0) + [O]
    else: reg = [A, O] + small + arc(0, 0, R, 2 * math.pi / 3, math.pi)
    F = frame([A, C, (0, R)], size=330, m=0.12)
    F.shade(reg)
    path(F, arc(0, 0, R, 0, math.pi) + [A], closed=True); path(F, small)
    for p, s, d in [(A, 'A', math.pi), (C, 'C', 0), (O, 'O', -math.pi / 2), (B, 'B', 2 * math.pi / 3)]:
        lab(F, p, s, d)
    lab(F, centroid(reg), 'R', 0, dist=0)
    return F.svg(), poly_area(reg)


def f_badge():
    out = []
    for D_, v in [(8, 1), (12, 1), (10, 2), (14, 1), (6, 2)]:
        R = Q_(D_, 2)
        if v == 1: a_, b_ = R * R / 4, R * R / 6
        else: a_, b_ = -R * R / 4, R * R / 3
        exact = float(a_) * math.sqrt(3) + float(b_) * math.pi
        svg, num = fig_badge(float(R), v)
        assert abs(num - exact) < 0.01 * exact
        bound = 'the arc OB, the arc BC and the line OC' if v == 1 else 'the line AO, the arc OB and the arc BA'
        if v == 1:
            steps = [['M1', 'triangle AOB is equilateral, so angle AOB = π/3 and angle BOC = 2π/3'],
                     ['M1', 'area of sector BOC = 1/2 (%s)^2(2π/3) or the segment on OB = 1/2 (%s)^2(π/3 - sin(π/3))' % (fr(R), fr(R))],
                     ['dM1', 'area R = sector BOC - segment on chord OB']]
        else:
            steps = [['M1', 'triangle AOB is equilateral, so angle OAB = angle AOB = π/3'],
                     ['M1', 'area of sector OAB (centre A) = 1/2 (%s)^2(π/3) or the segment on AB = 1/2 (%s)^2(π/3 - sin(π/3))' % (fr(R), fr(R))],
                     ['dM1', 'area R = sector (centre A) + segment on chord AB']]
        aa = abs(a_)
        at = ('-' if a_ < 0 else '') + (('%d√3' % aa.p) if aa.q == 1 else '%s√3/%d' % ('' if aa.p == 1 else aa.p, aa.q))
        ans = '(%s + %s) cm^2' % (at, pit(b_))
        q_ = ('Figure 1 shows the design of a badge.\nThe shape ABCOA is a semicircle with centre O and diameter %d cm.\nOB is the arc of a circle with centre A and radius %s cm.\n'
              'The region R, shown shaded in Figure 1, is bounded by %s.\nFind the exact area of R.\nGive your answer in the form (a√3 + bπ) cm^2, where a and b are rational numbers.' % (D_, fr(R), bound))
        out.append(item(ARC, 1780, q_, scheme=steps + [['A1', ans]], source='2024 P1 Q11', tpl='mk150_badge', diagram=svg,
                        expl='AO = AB = OB = %s, so triangle AOB is equilateral and every angle in it is π/3. %s This gives %s. Twin of 2024 P1 Q11.' % (
                            fr(R), 'Region R is the sector BOC (angle 2π/3) minus the segment cut off by the chord OB from the circle centre A.' if v == 1 else 'Region R is the sector of the circle centre A between AO and AB, plus the segment of the semicircle on the chord AB.', ans)))
    return out


# ---------------------------------------------------------------- 2025 P2 Q4: triangle with a sector inside, cosine rule
def fig_tri(AD, BD, BA, ang):
    B = (0, 0); A = (-BA, 0)
    D = (-BD * math.cos(ang), BD * math.sin(ang)); C = (-BA * math.cos(ang), BA * math.sin(ang))
    reg = [D, A] + arc(0, 0, BA, math.pi, math.pi - ang) + [C]
    F = frame([A, B, D], size=340, m=0.14)
    F.shade(reg)
    path(F, [A, B, D], closed=True); path(F, arc(0, 0, BA, math.pi, math.pi - ang))
    for p, s, d in [(A, 'A', -math.pi / 2), (B, 'B', -math.pi / 4), (D, 'D', math.pi / 2), (C, 'C', math.pi / 2 - ang)]:
        lab(F, p, s, d)
    lab(F, mid(A, D), '%g cm' % AD, math.pi, False, 22)
    lab(F, (0.3 * D[0], 0.3 * D[1]), '%g cm' % BD, math.pi / 2 - ang, False, 18)
    lab(F, mid(A, B), '%g cm' % BA, -math.pi / 2, False)
    lab(F, centroid(reg), 'R', 0, dist=0)
    note(F, 'Not to scale')
    return F.svg(), poly_area(reg)


def f_tri_sector():
    out = []
    for AD, BD, BA in [(5.2, 11, 7), (7.4, 14, 9), (4.8, 10, 6), (9.1, 15, 8), (6.8, 12, 7.5)]:
        c = (BA * BA + BD * BD - AD * AD) / (2 * BA * BD); ang = math.acos(c)
        at = s3(ang); a3 = float(at)
        Rex = 0.5 * BA * BD * math.sin(ang) - 0.5 * BA * BA * ang
        R3 = 0.5 * BA * BD * math.sin(a3) - 0.5 * BA * BA * a3
        assert s3(Rex) == s3(R3)
        svg, num = fig_tri(AD, BD, BA, ang)
        assert abs(num - Rex) < 0.01 * Rex
        g = lambda v: '%g' % v
        q_ = ('The shape ABCD, shown in Figure 1, consists of a triangle ABD containing a sector ABC of a circle with centre B.\nGiven that\n'
              '• AD = %s cm\n• BD = %s cm\n• BA = BC = %s cm' % (g(AD), g(BD), g(BA)))
        parts = [('Show that angle ABC = %s radians to 3 significant figures.' % at,
                  [['M1', '%s^2 = %s^2 + %s^2 - 2(%s)(%s) cos ABC' % (g(AD), g(BA), g(BD), g(BA), g(BD))],
                   ['A1*', 'angle ABC = arccos((%s^2 + %s^2 - %s^2)/(2 × %s × %s)) = %s rad' % (g(BA), g(BD), g(AD), g(BA), g(BD), at)]]),
                 ('The region R, shown shaded in Figure 1, is bounded by the line CD, the line DA and the arc AC.\nFind the area of R, giving the answer in cm^2 to 3 significant figures.\nYou must make your method clear.',
                  [['M1', 'area of sector ABC = 1/2 (%s)^2(%s) or area of triangle ABD = 1/2 (%s)(%s) sin %s' % (g(BA), at, g(BA), g(BD), at)],
                   ['dM1', 'area R = 1/2 (%s)(%s) sin %s - 1/2 (%s)^2(%s)' % (g(BA), g(BD), at, g(BA), at)],
                   ['A1', 'awrt %s' % s3(Rex)]])]
        out.append(item(RULES, 1680, q_, parts=parts, source='2025 P2 Q4', tpl='mk150_tri_sector', diagram=svg,
                        expl='The cosine rule in triangle ABD gives cos ABC = (%s^2 + %s^2 - %s^2)/(2 × %s × %s), so angle ABC = %s rad. Area R = triangle ABD - sector ABC = %.2f - %.2f = %s cm^2. Twin of 2025 P2 Q4.' % (
                            g(BA), g(BD), g(AD), g(BA), g(BD), at, 0.5 * BA * BD * math.sin(ang), 0.5 * BA * BA * ang, s3(Rex))))
    return out


# ---------------------------------------------------------------- 2026 P1 Q7: two segments in a semicircle, then Newton-Raphson
def fig_semi(th):
    A = (-1, 0); C = (1, 0); B = (math.cos(th), math.sin(th)); O = (0, 0)
    F = frame([A, C, (0, 1)], size=320, m=0.14)
    F.shade(arc(0, 0, 1, 0, th) + [C])
    F.shade(arc(0, 0, 1, th, math.pi) + [A])
    path(F, arc(0, 0, 1, 0, math.pi) + [A], closed=True)
    path(F, [O, B]); path(F, [A, B]); path(F, [B, C])
    for p, s, d in [(A, 'A', math.pi), (C, 'C', 0), (O, 'O', -math.pi / 2), (B, 'B', th)]:
        lab(F, p, s, d)
    lab(F, O, 'θ', th / 2, dist=26)
    m1 = (math.cos(th / 2) * 0.93, math.sin(th / 2) * 0.93); m2 = (math.cos((th + math.pi) / 2) * 0.93, math.sin((th + math.pi) / 2) * 0.93)
    lab(F, m1, 'R₁', th / 2, dist=18); lab(F, m2, 'R₂', (th + math.pi) / 2, dist=18)
    return F.svg()


def f_segments_nr():
    out = []
    # area R1 = k × area R2  ->  (k - 1) sin θ + (k + 1)θ - kπ = 0 (scaled to integers)
    for k, x0, say in [(Q_(3), 1.9, 'three times'), (Q_(3, 2), None, None), (Q_(4), 2.0, 'four times'), (Q_(5, 2), 1.9, None), (Q_(1, 2), 1.3, 'half')]:
        p_, q_c, s_ = k - 1, k + 1, k
        den = math.lcm(p_.q, q_c.q, s_.q); p_, q_c, s_ = int(p_ * den), int(q_c * den), int(s_ * den)
        g_ = math.gcd(math.gcd(abs(p_), q_c), s_); p_, q_c, s_ = p_ // g_, q_c // g_, s_ // g_
        f = lambda t: p_ * math.sin(t) + q_c * t - s_ * math.pi
        df = lambda t: p_ * math.cos(t) + q_c
        lo, hi = 0.01, math.pi - 0.01
        for _ in range(100):
            m = (lo + hi) / 2
            if f(lo) * f(m) <= 0: hi = m
            else: lo = m
        root = (lo + hi) / 2
        # check the area condition at the root
        R1 = 0.5 * (root - math.sin(root)); R2 = 0.5 * (math.pi - root - math.sin(root))
        assert abs(R1 - float(k) * R2) < 1e-9
        if x0 is None: x0 = round(root, 1)
        x1 = x0 - f(x0) / df(x0)
        assert not bad(x1, 3) and abs(x1 - x0) > 0.0005
        ratio = {Q_(3, 2): 'the ratio of the area of R₁ to the area of R₂ is 3 : 2', Q_(5, 2): 'the ratio of the area of R₁ to the area of R₂ is 5 : 2'}.get(k, 'the area of R₁ is %s the area of R₂' % say)
        def term(c, s):
            return ('' if c == 1 else '-' if c == -1 else str(c) + ' ') + s
        eq = '%s %s %sθ - %sπ = 0' % (term(p_, 'sin θ'), '+', q_c, '' if s_ == 1 else s_)
        if p_ < 0: eq = '%sθ - sin θ - %sπ = 0' % (q_c, '' if s_ == 1 else s_)
        q_ = ('Figure 1 shows a semicircle OABCO with centre O and radius r.\nThe point B lies on the arc AC and angle BOC = θ radians.\n'
              'The region R₁, shown shaded, is bounded by the arc BC and the chord BC.\nThe region R₂, shown shaded, is bounded by the arc AB and the chord AB.\nGiven that %s,' % ratio)
        parts = [('show that θ satisfies the equation\n%s' % eq,
                  [['M1', 'area of a segment = 1/2 r^2θ - 1/2 r^2 sin θ, used for R₁'],
                   ['M1', 'angle AOB = π - θ, so area R₂ = 1/2 r^2(π - θ) - 1/2 r^2 sin(π - θ)'],
                   ['M1', 'uses the given area condition and sin(π - θ) = sin θ'],
                   ['A1*', '%s, cso' % eq]]),
                 ('Using θ₀ = %g as a first approximation, apply the Newton-Raphson procedure once to find a second approximation for θ, giving your answer to 3 decimal places.' % x0,
                  [['B1', "f'(θ) = %s" % (('%scos θ + %d' % ('' if p_ == 1 else '%d ' % p_, q_c)) if p_ > 0 else '%d - cos θ' % q_c)],
                   ['M1', 'θ₁ = %g - f(%g)/f\'(%g)' % (x0, x0, x0)],
                   ['A1', 'θ₁ = %.3f' % x1]])]
        out.append(item(ARC, 1800, q_, parts=parts, source='2026 P1 Q7', tpl='mk150_segments_nr', diagram=fig_semi(root),
                        expl='Each region is a sector minus a triangle: R₁ = 1/2 r^2(θ - sin θ) and R₂ = 1/2 r^2(π - θ - sin θ), using sin(π - θ) = sin θ. The area condition rearranges to %s. With f(θ) the left side, θ₁ = θ₀ - f(θ₀)/f\'(θ₀) = %.3f (the root is %.4f). Twin of 2026 P1 Q7.' % (eq, x1, root)))
    return out


FAMILIES = [f_sector_m, f_degrees_error, f_three_sectors, f_stage, f_badge, f_tri_sector, f_segments_nr]
TPL_RATE = {'mk150_sector_m': 1660, 'mk150_degrees_error': 1600, 'mk150_three_sectors': 1660, 'mk150_stage': 1800,
            'mk150_badge': 1780, 'mk150_tri_sector': 1680, 'mk150_segments_nr': 1800}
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
