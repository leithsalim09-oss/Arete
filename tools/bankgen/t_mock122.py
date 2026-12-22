"""Maths mock bank: 1.2.2 Quadratics (22 Dec 2026).
Twins of the three real 1.2.2 questions not twinned in another topic: 2020 Nov P1 Q7 (region between a quadratic and a
line from a figure: vertex and y-intercept give both equations), 2021 Nov P1 Q2 (complete the square, read off the
y-intercept and the minimum) and 2024 P1 Q15 (a quadratic is always positive; complete a proof by contradiction that a
product of two linear forms cannot equal a number). The other 17 real questions that use quadratics are twinned in
their own topics (see docs/mock-bank/1.2.2.md).
Spec 2.3 fill (docs/maths-spec-coverage.md): the discriminant with a parameter (a quadratic inequality in k) and
quadratic equations in a function of the unknown (2^x, e^x, √x, x^(1/3)). Every answer is checked with SymPy."""
import math
import re
from sympy import symbols, solve, expand, Rational as Q_, sqrt, log, exp, nsimplify, Poly, S, factor, simplify, discriminant
from core import Q, text_key
from t_mock184 import fr, poly_txt
import svgfig

x, k, y = symbols('x k y')
T = '1.2.2 Quadratics'
CTS, DISC, HID, MOD = 'Completing the square', 'The discriminant', 'Hidden quadratics', 'Modelling with quadratics'
RATE = {}


def item(sub, rate, q, parts=None, scheme=None, expl='', source='', diagram=None, tpl=''):
    fx = lambda t: re.sub(r'(?<![_\d.^])(\d+) ([xky])(?![a-z(])', r'\1\2', re.sub(r'(?<![_\d.^])(\d+) (kx)', r'\1\2', t))
    q = fx(q); expl = fx(expl)
    parts = [(fx(a), [[c, fx(d)] for c, d in b]) for a, b in parts] if parts else parts
    if scheme: scheme = [[c, fx(d)] for c, d in scheme]
    it = Q(T, sub, 'exam', q, parts=parts, scheme=scheme, expl=expl, source=source)
    if diagram: it['diagram'] = {'type': 'svg', 'svg': diagram}
    it['tpl'] = tpl; it['_r'] = rate
    return it


def sq(a, h, kk, v='x'):
    """a(x - h)^2 + k as text"""
    inner = '(%s %s %s)^2' % (v, '-' if h > 0 else '+', fr(abs(S(h)))) if h != 0 else '%s^2' % v
    a_t = '' if a == 1 else ('-' if a == -1 else fr(a))
    s = a_t + inner
    if kk != 0: s += ' %s %s' % ('+' if kk > 0 else '-', fr(abs(S(kk))))
    return s


def pt(a, b): return '(%s, %s)' % (fr(S(a)), fr(S(b)))


# ---------------------------------------------------------------- 2020 Nov P1 Q7
def f_region():
    out = []
    for a, h, kv in [(2, -3, 5), (3, -1, 4), (1, -4, 2), (2, 2, 3), (4, -1, 7), (3, 2, -5), (1, 3, 6), (2, -2, -3), (5, 1, 2), (1, -5, 4)]:
        if (a, h, kv) == (3, -2, 13): continue
        c = a * h * h + kv
        m = Q_(c - kv, 0 - h)
        f = a * (x - h) ** 2 + kv
        assert f.subs(x, 0) == c and f.subs(x, h) == kv
        lo, hi = min(h, 0), max(h, 0)
        # line above curve between
        mid = Q_(lo + hi, 2)
        assert m * mid + c > f.subs(x, mid)
        fl = lambda t: a * (t - h) ** 2 + kv
        ll = lambda t: float(m) * t + c
        xs = [lo - 1.4 * (hi - lo) * 0.6, hi + 0.6 * (hi - lo)]
        X0, X1 = min(xs[0], -0.8), max(xs[1], 0.8)
        ys = [fl(t) for t in (X0, X1, h)] + [ll(X0), ll(X1), 0]
        Y0, Y1 = min(ys + [0]) - 1, max(ys) + 1
        F = svgfig.Frame(X0, X1, Y0, Y1, W=360, H=260)
        poly = [(lo + (hi - lo) * i / 60, fl(lo + (hi - lo) * i / 60)) for i in range(61)] + [(hi, ll(hi)), (lo, ll(lo))]
        F.shade(poly)
        F.axes(); F.curve(fl, X0, X1); F.curve(ll, X0, X1)
        F.dot(h, kv); F.label(h, kv, pt(h, kv), it=False, dx=(6 if h < 0 else -6), dy=18, anchor='start' if h < 0 else 'end')
        F.dot(0, c); F.label(0, c, pt(0, c), it=False, dx=(-8 if h < 0 else 8), dy=-8, anchor='end' if h < 0 else 'start')
        F.label(lo + (hi - lo) * 0.5, (fl(mid) + ll(mid)) / 2, 'R', dy=5)
        F.label(X1 - (X1 - X0) * 0.05, fl(X1 - (X1 - X0) * 0.05), 'C', dx=-10)
        F.label(X0 + (X1 - X0) * 0.08, ll(X0 + (X1 - X0) * 0.08), 'l', dx=-8)
        lt = poly_txt([(m, 'x'), (c, '')])
        ft = sq(a, h, kv)
        q_ = ('Figure 1 shows a sketch of a curve C with equation y = f(x) and a straight line l.\nThe curve C meets l at the points %s and %s as shown.\n'
              'The shaded region R is bounded by C and l as shown in Figure 1.\nGiven that\n• f(x) is a quadratic function in x\n• %s is the minimum turning point of y = f(x)\n'
              'use inequalities to define R.') % (pt(h, kv), pt(0, c), pt(h, kv))
        sch = [['M1', 'uses the vertex form y = a(x %s %d)^2 %s %d' % ('-' if h > 0 else '+', abs(h), '+' if kv >= 0 else '-', abs(kv))], ['A1', 'f(x) = %s from (0, %d)' % (ft, c)],
               ['B1', 'l: y = %s' % lt], ['M1', 'inequalities between their curve and line'], ['A1', '%s <= y <= %s' % (ft, lt)]]
        out.append(item(MOD, 1780, q_, scheme=sch, diagram=F.svg(), source='2020 Nov P1 Q7', tpl='mk122_region',
                        expl='With minimum %s, f(x) = a%s; (0, %d) gives a = %d, so f(x) = %s. The line through %s and %s has gradient %s: y = %s. R lies above C and below l, so %s <= y <= %s.' % (
                            pt(h, kv), sq(1, h, kv)[0:], c, a, ft, pt(h, kv), pt(0, c), fr(m), lt, ft, lt)))
    return out


# ---------------------------------------------------------------- 2021 Nov P1 Q2
def f_cts():
    out = []
    for a, b, c in [(1, -6, 11), (1, 8, 19), (1, -10, 28), (1, 4, 9), (2, -12, 23), (3, 12, 17), (1, -3, 5), (2, 8, 3), (1, 5, 7), (3, -18, 29)]:
        if (a, b, c) == (1, -4, 5): continue
        h = Q_(-b, 2 * a); kv = c - Q_(b * b, 4 * a)
        f = a * x ** 2 + b * x + c
        assert expand(a * (x - h) ** 2 + kv - f) == 0
        ft = poly_txt([(a, 'x^2'), (b, 'x'), (c, '')])
        form = '(x + a)^2 + b, where a and b are constants' if a == 1 else 'a(x + b)^2 + c, where a, b and c are constants'
        q_ = 'f(x) = %s' % ft
        parts = [('Write f(x) in the form\n%s' % form, [['M1', 'attempts %s' % ('(x %s %s)^2 ...' % ('-' if h > 0 else '+', fr(abs(h))) if a == 1 else 'to take out %d and complete the square' % a)], ['A1', 'f(x) = %s' % sq(a, h, kv)]]),
                 ('The curve with equation y = f(x)\n• meets the y-axis at the point P\n• has a minimum turning point at the point Q\nWrite down\n(i) the coordinates of P\n(ii) the coordinates of Q',
                  [['B1', 'P %s' % pt(0, c)], ['B1ft', 'Q %s' % pt(h, kv)]])]
        out.append(item(CTS, 1600, q_, parts=parts, source='2021 Nov P1 Q2', tpl='mk122_cts',
                        expl='%sf(x) = %s. P is where x = 0, so P%s (write the coordinates, not just %d). The minimum is where the bracket is 0, so Q%s.' % (
                            'Take out %d first: ' % a if a != 1 else '', sq(a, h, kv), pt(0, c), c, pt(h, kv))))
    return out


# ---------------------------------------------------------------- 2024 P1 Q15
def f_proof():
    out = []
    cands = []
    forms = [((1, 1), (3, 2)), ((1, 2), (2, 1)), ((1, 1), (2, 3)), ((2, 1), (1, 3)), ((1, 1), (4, 3)), ((1, 3), (2, 1)), ((1, 1), (3, 4)), ((1, 2), (3, 1)), ((2, 1), (3, 1)), ((1, 1), (5, 2))]
    for (p1, q1), (p2, q2) in forms:
        for N in range(12, 61):
            if ((p1, q1), (p2, q2), N) == ((1, 1), (3, 2), 28): continue
            if any((p1 * xx + q1 * yy) * (p2 * xx + q2 * yy) == N for xx in range(1, N) for yy in range(1, N)): continue
            pr = [d for d in range(1, N + 1) if N % d == 0 and d >= p1 + q1 and N // d >= p2 + q2]
            if 2 <= len(pr) <= 4:
                cands.append(((p1, q1), (p2, q2), N)); break
    quads = [(-4, 5), (6, 10), (-2, 3), (8, 17), (-6, 11), (10, 26), (-8, 20), (4, 7), (-10, 27), (2, 6), (-12, 40)]
    for ((p1, q1), (p2, q2), N), (B_, C_) in zip(cands, quads):
        if len(out) >= 8: break
        if ((p1, q1), (p2, q2), N) == ((1, 1), (3, 2), 28): continue
        # solutions in positive integers?
        sols = [(xx, yy) for xx in range(1, N + 1) for yy in range(1, N + 1) if (p1 * xx + q1 * yy) * (p2 * xx + q2 * yy) == N]
        if sols: print('skip proof sols', N); continue
        lo1, lo2 = p1 + q1, p2 + q2
        pairs = [(d, N // d) for d in range(1, N + 1) if N % d == 0 and d >= lo1 and N // d >= lo2]
        if len(pairs) < 2: print('skip proof pairs', N); continue
        rows = []
        for d, e in pairs:
            s_ = solve([p1 * x + q1 * y - d, p2 * x + q2 * y - e], [x, y])
            rows.append((d, e, s_[x], s_[y]))
        assert all(not (r[2].is_integer and r[3].is_integer and r[2] > 0 and r[3] > 0) for r in rows)
        A1 = poly_txt([(p1, 'x'), (q1, 'y')]); A2 = poly_txt([(p2, 'x'), (q2, 'y')])
        kq = poly_txt([(1, 'k^2'), (B_, 'k'), (C_, '')])
        hh = Q_(-B_, 2); kk = C_ - Q_(B_ * B_, 4)
        if kk <= 0: continue
        first = rows[0]
        q_ = 'Given that k is a real number,'
        parts = [('(i) show that\n%s\nis positive for all real values of k.' % kq,
                  [['M1', 'completes the square: (k %s %s)^2 %s' % ('-' if hh > 0 else '+', fr(abs(hh)), '+ ' + fr(kk))], ['A1', '(k %s %s)^2 >= 0 so (k %s %s)^2 + %s > 0 for all k' % ('-' if hh > 0 else '+', fr(abs(hh)), '-' if hh > 0 else '+', fr(abs(hh)), fr(kk))]]),
                 (('(ii) A student is attempting to prove by contradiction that there are no positive integers x and y such that\n(%s)(%s) = %d\n'
                   'The student starts the proof as follows:\nAssume there exist positive integers x and y such that (%s)(%s) = %d\n'
                   'As x and y are positive integers, %s >= %d and %s >= %d\nIf %s = %d and %s = %d then x = %s and y = %s, which are not both positive integers\n'
                   'Show the calculations and statements needed to complete the proof.') % (A1, A2, N, A1, A2, N, A1, lo1, A2, lo2, A1, first[0], A2, first[1], fr(first[2]), fr(first[3])),
                  [['M1', 'considers the other factor pairs: %s' % ', '.join('%s = %d and %s = %d' % (A1, d, A2, e) for d, e, _, _ in rows[1:])],
                   ['A1', 'solves each: %s' % '; '.join('x = %s, y = %s' % (fr(a_), fr(b_)) for _, _, a_, b_ in rows[1:])],
                   ['A1', 'states every case gives x or y not a positive integer'], ['A1', 'this contradicts the assumption, so there are no positive integers x and y such that (%s)(%s) = %d' % (A1, A2, N)]])]
        out.append(item(CTS, 1760, q_, parts=parts, source='2024 P1 Q15', tpl='mk122_proof',
                        expl='(i) %s = (k %s %s)^2 + %s, a square plus a positive number. (ii) %s >= %d and %s >= %d leave the factor pairs %s. Each pair gives %s, never two positive integers, which contradicts the assumption.' % (
                            kq, '-' if hh > 0 else '+', fr(abs(hh)), fr(kk), A1, lo1, A2, lo2, ', '.join('%d × %d' % (d, e) for d, e, _, _ in rows),
                            '; '.join('(%s, %s)' % (fr(a_), fr(b_)) for _, _, a_, b_ in rows))))
    return out


# ---------------------------------------------------------------- spec 2.3: discriminant with a parameter
def f_disc():
    out = []
    import itertools
    pool = []
    for A, B, C in itertools.product([(1, 0), (1, 1), (1, 2), (1, -1), (2, 0), (1, 3)], [(0, 4), (0, 6), (1, 0), (1, 2), (2, 0), (0, 8), (1, 4)], [(0, 1), (1, 0), (0, 3), (1, 1), (0, 2), (1, -2)]):
        a_ = A[0] * k + A[1]; b_ = B[0] * k + B[1]; c_ = C[0] * k + C[1]
        P = Poly(expand(b_ ** 2 - 4 * a_ * c_), k)
        if P.degree() != 2: continue
        rr = solve(P.as_expr(), k)
        if len(rr) == 2 and all(r_.is_rational for r_ in rr) and all(abs(r_) <= 12 for r_ in rr):
            pool.append((A, B, C))
    picks = pool[::max(1, len(pool) // 10)][:10]
    kinds = ['two distinct', 'no', 'equal', 'no', 'two distinct', 'no', 'equal', 'two distinct', 'no', 'two distinct']
    for (A, B, C), kind in zip(picks, kinds):
        # coefficients linear in k: (ak + b)
        a_ = A[0] * k + A[1]; b_ = B[0] * k + B[1]; c_ = C[0] * k + C[1]
        D = expand(b_ ** 2 - 4 * a_ * c_)
        P = Poly(D, k)
        if P.degree() == 2:
            cf = P.all_coeffs(); g = math.gcd(*[int(abs(t)) for t in cf if t != 0]); cf = [t / g for t in cf]
            if cf[0] < 0: cf = [-t for t in cf]; flip = True
            else: flip = False
        else:
            print('skip disc deg', A, B, C); continue
        Dn = Poly(cf, k).as_expr()
        rts = sorted(solve(Dn, k), key=lambda r: float(r))
        if len(rts) != 2 or not all(r.is_rational for r in rts): print('skip disc rts', A, B, C, rts); continue
        sign = {'two distinct': '>', 'no': '<', 'equal': '='}[kind]
        ineq_sign = sign if not flip else {'>': '<', '<': '>', '=': '='}[sign]
        Dt = poly_txt([(cf[0], 'k^2'), (cf[1], 'k'), (cf[2], '')]) + ' %s 0' % ineq_sign
        eq = poly_txt([(1, '(%s)x^2' % poly_txt([(A[0], 'k'), (A[1], '')])) if A[1] else (A[0], 'kx^2') if A[0] else (A[1], 'x^2'),
                       ])
        def lin(cc): return poly_txt([(cc[0], 'k'), (cc[1], '')])
        def term(cc, v):
            if cc[0] == 0: return (cc[1], v)
            if cc[1] == 0: return (cc[0], 'k' + v)
            return (1, '(%s)%s' % (lin(cc), v))
        eqt = poly_txt([term(A, 'x^2'), term(B, 'x'), term(C, '')]) + ' = 0'
        r1, r2 = rts
        bad = solve(a_, k)
        if kind == 'equal':
            good = [r_ for r_ in (r1, r2) if r_ not in bad]
            ans = ' or '.join('k = %s' % fr(r_) for r_ in good) + (' (k = %s is rejected: the equation would not be a quadratic)' % fr(bad[0]) if len(good) == 1 else '')
            ask = 'Given that the equation has equal roots, find the possible values of k.'
        else:
            inside = (ineq_sign == '<')
            ans = '%s < k < %s' % (fr(r1), fr(r2)) if inside else 'k < %s or k > %s' % (fr(r1), fr(r2))
            ask = 'Hence find the range of possible values of k.'
        # exclude where leading coefficient zero matters
        lead_zero = solve(a_, k)
        note = ''
        if lead_zero and kind != 'equal':
            z = lead_zero[0]
            if (r1 < z < r2) if ineq_sign == '<' else (z < r1 or z > r2): note = ' (k ≠ %s, as the equation would not be a quadratic)' % fr(z)
        q_ = 'The equation\n%s\nwhere k is a constant, has %s real roots.' % (eqt, kind if kind != 'equal' else 'equal')
        if kind == 'equal':
            q_ = 'The equation\n%s\nwhere k is a constant, has equal roots.' % eqt
            parts = [('Show that\n%s' % (poly_txt([(cf[0], 'k^2'), (cf[1], 'k'), (cf[2], '')]) + ' = 0'), [['M1', 'uses b^2 - 4ac with a = %s, b = %s, c = %s' % (lin(A), lin(B), lin(C))], ['A1*', 'correct equation']]),
                     ('Find the %s of k.' % ('value' if len(good) == 1 else 'possible values'), [['M1', 'solves the quadratic in k'], ['A1', ans]])]
        else:
            parts = [('Show that\n%s' % Dt, [['M1', 'uses b^2 - 4ac %s 0 with a = %s, b = %s, c = %s' % (sign, lin(A), lin(B), lin(C))], ['A1*', 'correct inequality, no errors']]),
                     (ask, [['M1', 'critical values k = %s and k = %s' % (fr(r1), fr(r2))], ['M1', 'chooses the %s region' % ('inside' if ineq_sign == '<' else 'outside')], ['A1', ans + note]])]
        out.append(item(DISC, 1640, q_, parts=parts, source='Spec 2.3 (discriminant conditions with a parameter; layout of 2021 Nov P1 Q3)', tpl='mks_quad_disc',
                        expl='%s real roots means b^2 - 4ac %s 0. Here b^2 - 4ac = %s, which simplifies to the given result. The critical values are %s and %s, so %s%s.' % (
                            kind.capitalize() if kind != 'equal' else 'Equal', sign, str(D).replace('**', '^').replace('*', ''), fr(r1), fr(r2), ans, note)))
    return out


# ---------------------------------------------------------------- spec 2.3: quadratic in a function of the unknown
def f_hidden():
    out = []
    for kind, r1, r2, co in [('2', 1, 4, 1), ('3', 3, 9, 1), ('e', 2, 5, 1), ('sqrt', 2, 5, 1), ('cbrt', -1, 2, 1), ('2', 2, 8, 1), ('e', 3, 4, 2), ('5', 1, 5, 1), ('sqrt', 1, 3, 2), ('e', -2, 3, 1)]:
        u = symbols('u')
        quad = expand(co * (u - r1) * (u - r2))
        cu = Poly(quad, u).all_coeffs()
        if kind in ('2', '3', '5'):
            b = int(kind); var = '%d^x' % b; eqt = poly_txt([(cu[0], '%d^(2x)' % b), (cu[1], '(%s)' % var), (cu[2], '')]) + ' = 0'
            sols = []
            for r in (r1, r2):
                if r <= 0: continue
                v = log(r) / log(b); v = nsimplify(simplify(v))
                sols.append(fr(v) if v.is_rational else 'log_%d %d' % (b, r))
            hint = 'Using the substitution u = %d^x, or otherwise,' % b
            sub = 'u = %d^x' % b
        elif kind == 'e':
            var = 'e^x'; eqt = poly_txt([(cu[0], 'e^(2x)'), (cu[1], 'e^x'), (cu[2], '')]) + ' = 0'
            sols = ['ln %d' % r if r != 1 else '0' for r in (r1, r2) if r > 0]
            hint = 'Using the substitution u = e^x, or otherwise,'; sub = 'u = e^x'
        elif kind == 'sqrt':
            var = '√x'; eqt = poly_txt([(cu[0], 'x'), (cu[1], '√x'), (cu[2], '')]) + ' = 0'
            sols = [fr(S(r) ** 2) for r in (r1, r2) if r >= 0]
            hint = 'Using the substitution u = √x, or otherwise,'; sub = 'u = √x'
        else:
            var = 'x^(1/3)'; eqt = poly_txt([(cu[0], 'x^(2/3)'), (cu[1], 'x^(1/3)'), (cu[2], '')]) + ' = 0'
            sols = [fr(S(r) ** 3) for r in (r1, r2)]
            hint = 'Using the substitution u = x^(1/3), or otherwise,'; sub = 'u = x^(1/3)'
        rej = [r for r in (r1, r2) if (kind in ('2', '3', '5', 'e') and r <= 0) or (kind == 'sqrt' and r < 0)]
        q_ = '%s solve\n%s\nGive your answers in exact form.' % (hint, eqt) if kind in ('2', '3', '5', 'e') else '%s solve\n%s' % (hint, eqt)
        qu = poly_txt([(cu[0], 'u^2'), (cu[1], 'u'), (cu[2], '')]) + ' = 0'
        sch = [['M1', 'writes %s with %s' % (qu, sub)], ['M1', 'solves: u = %d or u = %d' % (r1, r2)],
               ['M1', 'undoes the substitution%s' % ('; rejects u = %d as %s > 0' % (rej[0], var) if rej else '')], ['A1', 'x = %s' % ' or x = '.join(sols)]]
        out.append(item(HID, 1620, q_, scheme=sch, source='Spec 2.3 (quadratic equations in a function of the unknown; layout of 2023 P2 Q3)', tpl='mks_quad_hidden',
                        expl='With %s the equation is %s, so u = %d or u = %d.%s Then x = %s.' % (sub, qu, r1, r2, (' %s cannot be %d.' % (var, rej[0])) if rej else '', ' or x = '.join(sols))))
    return out


FAMILIES = [f_region, f_cts, f_proof, f_disc, f_hidden]
TPL_RATE = {'mk122_region': 1780, 'mk122_cts': 1600, 'mk122_proof': 1760, 'mks_quad_disc': 1640, 'mks_quad_hidden': 1620}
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
