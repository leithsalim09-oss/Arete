"""Top grade fill 2 (27 Dec 2026): more A* kinds for the calculus, trig and modelling topics that had only three or four. 1.3.2, 1.5.5,
1.5.6, 1.5.8, 1.6.6, 1.7.2, 1.7.3, 1.7.4, 1.7.5, 1.8.2, 1.8.5, 1.8.7. See t_top1.py."""
import math
import re
from math import sin, cos, tan, log, exp, atan, acos, asin, pi as PI, sqrt as rt
import sympy as sp
from sympy import Rational as R_, S, sqrt
from fillkit import Fill, NC, quad, near, dp, sf, fr, pfr, sd, roots_of, wk
from t_top1 import co, pm

F = Fill(); RATE = F.RATE; register = F.register
DE, IP, PF, AF, ST, AR, PE, AP, CP, GD, IM, TC = '1.7.5 Constructing differential equations', '1.8.7 Integration by parts', '1.8.5 Partial fractions in integration', '1.5.5 Addition, double angle, harmonic form', '1.5.6 Solving trig equations', '1.8.2 Definite integrals and areas', '1.3.2 Parametric equations', '1.7.2 Applications', '1.7.3 Chain, product, quotient', '1.6.6 Growth and decay', '1.7.4 Implicit and parametric', '1.5.8 Trig in context'
SE = 'with no errors seen'
c1 = lambda v: '' if v == 1 else str(v)
diff = lambda f, x, h=1e-5: (f(x + h) - f(x - h)) / 2 / h

# ================================================================ 1.7.5
e1 = F.kind(DE, 'Forming differential equations', 'tp_de_shrinking_sphere', 1925, 'Spec 8.7 with 7.5 (a rate proportional to surface area)')
@F.fam
def f_e1():
    out = []
    for th, u, a, R0 in [('A mothball', 'weeks', 10, 1.2), ('A ball of ice', 'minutes', 15, 3), ('A drop of water', 'seconds', 40, .4), ('A pellet of fertiliser', 'days', 6, .5), ('A ball of soap', 'days', 12, 2)]:
        T = a / (1 - .5 ** (1 / 3)); near((1 - a / T) ** 3, .5); fr8 = T / 2
        q = '%s is modelled as a sphere of radius r cm. It loses volume at a rate that is proportional to its surface area.\nAt time t %s, its volume is V cm^3\n[The volume of a sphere of radius r is (4/3)πr^3 and its surface area is 4πr^2]' % (th, u)
        parts = [('Show that dr/dt = -k, where k is a positive constant.', [['M1', 'dV/dt = -4kπr^2'], ['M1', 'dV/dr = 4πr^2 and dV/dt = dV/dr × dr/dt'], ['A1*', 'dr/dt = -k, ' + SE]]),
                 ('Initially r = %g\nThe volume has halved after %d %s. Show that\nk = %s(1 - (1/2)^(1/3))' % (R0, a, u, '%g' % (R0 / a) if abs(R0 / a * 1000 - round(R0 / a * 1000)) < 1e-9 else '(%s)' % fr(R_(str(R0)) / a)), [['M1', 'r = %g - kt' % R0], ['M1', 'half the volume means r = %g × (1/2)^(1/3)' % R0], ['A1*', '%g - %dk = %g × (1/2)^(1/3), which gives the result, ' % (R0, a, R0) + SE]]),
                 ('Find, according to the model, the time at which it disappears, giving your answer to 3 significant figures.', [['M1', 'r = 0, so t = %g/k = %d/(1 - (1/2)^(1/3))' % (R0, a)], ['A1', '%s %s' % (sf(T), u)]]),
                 ('State one reason why the model may not be suitable.', [['B1', 'for example, it may not stay in the shape of a sphere as it becomes smaller']])]
        out.append(e1(q, parts, 'The surface area is the derivative of the volume, so it cancels and the radius falls at a constant rate. Half the volume is not half the radius.'))
    return out

e2 = F.kind(DE, 'Modelling with differential equations', 'tp_de_mixing_tank', 1930, 'Spec 8.7 with 8.8 (a mixture that flows in and out)')
@F.fam
def f_e2():
    out = []
    for V, r, c, m0, cc in [(200, 4, 10, 0, 8), (500, 10, 6, 500, 5), (300, 5, 12, 600, 9), (100, 2, 20, 0, 15), (400, 8, 5, 400, 4)]:
        lim, T = c * V, V // r; assert V % r == 0; A = lim - m0; t = T * log(A / (lim - cc * V)); near(lim - A * exp(-t / T), cc * V); R = r * c
        q = 'A tank holds %d litres of water in which %s of salt %s dissolved. Water that contains %d grams of salt per litre flows into the tank at a rate of %d litres per minute. The mixture is stirred, and flows out of the tank at the same rate.\nAt time t minutes after the flow starts, there are m grams of salt in the tank.' % (V, 'no grams' if m0 == 0 else '%d grams' % m0, 'are', c, r)
        q = q.replace('in which no grams of salt are dissolved', 'that contains no salt')
        g0 = 'e^(-t/%d)' % T
        parts = [('Show that\ndm/dt = (%d - m)/%d' % (lim, T), [['B1', 'salt flows in at %d × %d = %d grams per minute' % (r, c, R)], ['M1', 'salt flows out at %d × m/%d grams per minute' % (r, V)], ['A1*', 'dm/dt = %d - m/%d = (%d - m)/%d, ' % (R, T, lim, T) + SE]]),
                 ('Solve the differential equation to find m in terms of t.', [['M1', '∫ 1/(%d - m) dm = ∫ 1/%d dt' % (lim, T)], ['A1', '-ln(%d - m) = t/%d + c' % (lim, T)], ['M1', 'uses m = %d when t = 0: c = -ln %d' % (m0, A)], ['A1', 'm = %d - %d%s' % (lim, A, g0)]]),
                 ('Find the time at which each litre of the mixture contains %d grams of salt, giving your answer to the nearest minute.' % cc, [['M1', 'm = %d, so %s = %s' % (cc * V, g0, fr(R_(lim - cc * V, A)))], ['A1', 't = %s minutes' % dp(t, 0)]]),
                 ('State, with a reason, the amount of salt in the tank after a very long time.', [['B1', '%d grams, because %s tends to 0' % (lim, g0)]])]
        out.append(e2(q, parts, 'Work out the rate in and the rate out separately. The amount that leaves depends on how much is there, which is m/%d for each litre.' % V))
    return out

e3 = F.kind(DE, 'Connected rates in differential equations', 'tp_de_oil_patch', 1935, 'Spec 8.7 with 7.5 (a circle whose growth slows down)')
@F.fam
def f_e3():
    out = []
    for r0, r1, t1, dr in [(2, 3, 5, 4), (1, 3, 13, 5), (3, 5, 14, 6), (2, 4, 7, 6), (1, 2, 7, 4)]:
        k3 = R_(r1 ** 3 - r0 ** 3, t1); k = k3 / 3; t = R_(dr ** 3 - r0 ** 3) / k3; near(float(k3 * t) + r0 ** 3, dr ** 3); dA = 2 * k / r1
        q = 'Oil leaks onto the surface of a lake and forms a circular patch. At time t hours after it is first seen, the radius of the patch is r metres and its area is A m^2\nThe radius increases at a rate that is inversely proportional to the square of the radius.'
        parts = [('Show that\ndA/dt = c/r\nwhere c is a positive constant.', [['B1', 'dr/dt = k/(r^2)'], ['M1', 'dA/dr = 2πr and dA/dt = dA/dr × dr/dt'], ['A1*', 'dA/dt = (2πk)/r, which is c/r with c = 2πk, ' + SE]]),
                 ('The radius is %d m when the patch is first seen, and %d m when t = %d. Show that\nr^3 = %s%s' % (r0, r1, t1, pfr(k3) + 't' if k3.q > 1 else co(k3, 't'), pm(r0 ** 3)), [['M1', '∫ r^2 dr = ∫ k dt'], ['A1', '(1/3)r^3 = kt + d'], ['M1', 'uses both pairs of values to find k and d'], ['A1*', '3k = %s and 3d = %d, ' % (fr(k3), r0 ** 3) + SE]]),
                 ('Find the time at which the radius is %d m, and the rate at which the area is increasing when r = %d' % (dr, r1), [['B1', 't = %s hours' % (fr(t) if t.q == 1 else sf(t))], ['B1', 'dA/dt = (2π × %s)/%d = %s m^2 per hour' % (fr(k), r1, sf(2 * PI * float(k) / r1))]])]
        out.append(e3(q, parts, 'Write what the words say first: dr/dt = k/(r^2). The chain rule turns this into a rate for the area, and separating the variables gives r in terms of t.'))
    return out

# ================================================================ 1.8.7
q1 = F.kind(IP, 'Integration by parts', 'tp_parts_bounded', 1925, 'Spec 8.5 (an integral that is always less than a fixed value)')
@F.fam
def f_q1():
    out = []
    for a in (2, 3, 4, 5, R_(1, 2)):
        f = lambda k: float(1 / a ** 2) - exp(-float(a) * k) * (float(1 / a) * k + float(1 / a ** 2)); near(f(1.7), quad(lambda x: x * exp(-float(a) * x), 0, 1.7)); e = 'e^(-%sx)' % (a if a != R_(1, 2) else '(1/2)'); ek = e.replace('x', 'k'); L = fr(1 / S(a) ** 2); ia = fr(1 / S(a)); ia_ = '(%s)' % ia if '/' in ia else ia
        q = NC + 'I = ∫_(0)^(k) x%s dx\nwhere k is a positive constant.' % e
        in_ = '(%s%s + 1)%s' % (co(S(a), 'k') if S(a).q == 1 else '(1/2)k', '', ek); q2 = S(a) ** 2
        res = '(1/%s)(1 - %s)' % (q2, in_) if S(a).q == 1 else '4(1 - %s)' % in_
        near((1 - (float(a) * 1.7 + 1) * exp(-float(a) * 1.7)) / float(q2), f(1.7))
        parts = [('Use integration by parts to show that\nI = %s' % res, [['M1', '-%sx%s + ∫ %s%s dx' % (ia_, e, ia_, e)], ['A1', '-%sx%s - %s%s' % (ia_, e, '(%s)' % L if '/' in L else L, e)], ['M1', 'substitutes the limits k and 0'], ['A1*', 'takes out the common factor, ' + SE]]),
                 ('Hence prove that I < %s for all positive values of k.' % L, [['M1', 'when k > 0, both %s + 1 and %s are positive' % (co(S(a), 'k') if S(a).q == 1 else '(1/2)k', ek)], ['A1', 'so 1 - %s < 1 and I < %s' % (in_, L)]]),
                 ('Interpret the result in part (b) in terms of the curve with equation y = x%s, x ≥ 0' % e, [['B1', 'the area between the curve and the x-axis, however far it goes to the right, is never as large as %s' % L]])]
        out.append(q1(q, parts, 'Integrate the exponential and differentiate x. In the last parts, do not calculate anything: say which factors are positive and what is being taken away.'))
    return out

q2 = F.kind(IP, 'Integration by parts', 'tp_sub_then_parts', 1940, 'Spec 8.5 (a substitution that leads to integration by parts)')
@F.fam
def f_q2():
    out = []
    u = sp.symbols('u', positive=True)
    for fn, lo, hi in [('e', 1, 2), ('e', 0, 3), ('e', 2, 3), ('ln', 1, 2), ('ln', 1, 3)]:
        if fn == 'e':
            I = lambda v: 2 * (v - 1) * exp(v); g = 'e^(√x)'; tx = '2ue^u'; near(I(hi) - I(lo), quad(lambda v: 2 * v * exp(v), lo, hi)); near(quad(lambda x: exp(rt(x)), max(lo ** 2, 0) + 1e-12, hi ** 2, 40000), I(hi) - I(lo), 1e-4)
            t = lambda v: '' if v == 1 else '%s%s' % (2 * (v - 1), 'e' if v == 1 else 'e^%d' % v)
            ans = '%s%s' % ('4e^3' if hi == 3 else '2e^2', {0: ' + 2', 1: '', 2: ' - 2e^2'}[lo]); near(eval(ans.replace('^', '**').replace('4e', '4*e').replace('2e', '2*e'), {'e': math.e}), I(hi) - I(lo))
            sch = [['M1', '2ue^u - ∫ 2e^u du'], ['A1', '2ue^u - 2e^u'], ['M1', 'substitutes the limits %d and %d' % (hi, lo)], ['A1', ans]]
        else:
            g = '(ln x)/√x'; tx = '4 ln u'; I = lambda v: 4 * (v * log(v) - v); near(I(hi) - I(lo), quad(lambda x: log(x) / rt(x), lo ** 2, hi ** 2)); ans = '%d ln %d - %d' % (4 * hi, hi, 4 * (hi - lo)); near(4 * hi * log(hi) - 4 * (hi - lo), I(hi) - I(lo))
            sch = [['M1', '4u ln u - ∫ 4u × (1/u) du'], ['A1', '4u ln u - 4u'], ['M1', 'substitutes the limits %d and %d' % (hi, lo)], ['A1', ans]]
        q = NC + 'I = ∫_(%d)^(%d) %s dx' % (lo ** 2, hi ** 2, g)
        parts = [('Use the substitution u = √x to show that\nI = ∫_(a)^(b) %s du\nwhere a and b are constants to be found.' % tx, [['B1', 'x = u^2, so dx = 2u du'], ['M1', 'writes the whole integral in terms of u' + (', using ln(u^2) = 2 ln u' if fn == 'ln' else '')], ['A1', 'a = %d and b = %d, ' % (lo, hi) + SE]]),
                 ('Hence find the exact value of I, giving your answer in its simplest form.', sch)]
        out.append(q2(q, parts, 'The root makes the integral impossible as it stands. Once it has gone, look at what is left: a product is a sign that integration by parts comes next.'))
    return out

q3 = F.kind(IP, 'Mixed with other topics', 'tp_parts_trig_square', 1935, 'Spec 8.5 with 5.6 (a trig identity before integration by parts)')
@F.fam
def f_q3():
    out = []
    x = sp.symbols('x')
    for fn, a, up in [('sin', 1, 2), ('cos', 1, 2), ('sin', 1, 1), ('cos', 2, 4), ('sin', 2, 4)]:
        b = sp.pi / up; f = x * (sp.sin(a * x) if fn == 'sin' else sp.cos(a * x)) ** 2; v = sp.simplify(sp.integrate(f, (x, 0, b))); near(float(v), quad(lambda t: t * (sin(a * t) if fn == 'sin' else cos(a * t)) ** 2, 0, PI / up))
        k = v.coeff(sp.pi ** 2) if v.has(sp.pi) else 0; w = sp.simplify(v - k * sp.pi ** 2); ans = '(π^2)/%s%s' % (1 / k, pm(w)); assert w.is_rational
        two = 2 * a; s = '-' if fn == 'sin' else '+'; o = '+' if s == '-' else '-'
        q = NC + 'The region R is bounded by the curve with equation y = x %s^2 %s, the x-axis and the line with equation x = %s, where 0 ≤ x ≤ %s' % (fn, co(a, 'x'), 'π/%d' % up if up > 1 else 'π', 'π/%d' % up if up > 1 else 'π')
        parts = [('Show that the area of R can be written as\n(1/2) ∫_(0)^(%s) (x %s x cos %dx) dx' % ('π/%d' % up if up > 1 else 'π', s, two), [['M1', 'uses cos %dx = %s' % (two, '1 - 2 sin^2 %s' % co(a, 'x') if fn == 'sin' else '2 cos^2 %s - 1' % co(a, 'x'))], ['A1*', '%s^2 %s = (1/2)(1 %s cos %dx), which gives the result, ' % (fn, co(a, 'x'), s, two) + SE]]),
                 ('Hence find the exact area of R.', [['B1', '∫ x dx = (1/2)x^2'], ['M1', '∫ x cos %dx dx = (1/%d)x sin %dx - ∫ (1/%d) sin %dx dx' % ((two,) * 5)], ['A1', '(1/%d)x sin %dx + (1/%d) cos %dx' % (two, two, two * two, two)], ['M1', 'substitutes both limits, remembering that cos 0 = 1'], ['A1', ans]])]
        near(float(w) + float(k) * PI ** 2, float(v))
        out.append(q3(q, parts, 'A squared sine or cosine cannot be integrated directly. Change it with the double angle formula first, and then only one part of the integral needs integration by parts.'))
    return out

# ================================================================ 1.8.5
r1 = F.kind(PF, 'Definite integrals and exact answers', 'tp_pf_repeated', 1935, 'Spec 8.6 with 2.10 (a repeated factor, integrated to an exact value)')
@F.fam
def f_r1():
    out = []; x = sp.symbols('x')
    for A, B, C, p, q_, lo, hi in [(2, 1, 3, 1, -1, 2, 4), (1, 2, 4, -1, 2, 2, 4), (3, -1, 2, 0, -2, 3, 4), (1, 1, 6, 2, -1, 2, 4), (4, -2, 3, 1, 1, 2, 5)][:]:
        # A/(x+p) + B/(x+q) + C/(x+q)^2
        if p == q_: p = 0
        f = A / (x + p) + B / (x + q_) + C / (x + q_) ** 2; num = sp.Poly(sp.expand(sp.cancel(f * (x + p) * (x + q_) ** 2)), x); a2, a1, a0 = num.all_coeffs() if num.degree() == 2 else [0] * (2 - num.degree()) + num.all_coeffs(); assert a2 != 0
        rat = sp.nsimplify(C * (R_(1, lo + q_) - R_(1, hi + q_))); L = R_(hi + p, lo + p) ** A * R_(hi + q_, lo + q_) ** B; near(quad(lambda t: float(f.subs(x, t)), lo, hi, 400), float(rat) + log(float(L)), 1e-6)
        g = lambda v: 'x' if v == 0 else '(x%s)' % pm(v); den = '%s%s^2' % (g(p), g(q_)); one = lambda c, v: 'ln %s' % ('x' if v == 0 else '|x%s|' % pm(v))
        T = lambda c, s, first=False: ('' if first else ' + ' if c > 0 else ' - ') + ('-' if first and c < 0 else '') + ('' if abs(c) == 1 else '%d ' % abs(c)) + s
        q = NC + 'f(x) = (%s%s%s)/(%s)   x > %d' % (co(a2, 'x^2'), pm(a1, 'x'), pm(a0), den, max(-p, -q_, 0))
        parts = [('Express f(x) in the form\nA/%s + B/%s + C/(%s^2)\nwhere A, B and C are constants to be found.' % (g(p), g(q_), g(q_)), [['M1', '%s%s%s = A%s^2 + B%s%s + C%s' % (co(a2, 'x^2'), pm(a1, 'x'), pm(a0), g(q_), g(p), g(q_), g(p))], ['A1', 'one correct constant'], ['A1', 'A = %d, B = %d and C = %d' % (A, B, C)]]),
                 ('Hence show that\n∫_(%d)^(%d) f(x) dx = p + ln q\nwhere p and q are rational numbers to be found.' % (lo, hi), [['M1', 'integrates to a logarithm for at least one term'], ['A1', '%s%s' % (T(A, one(A, p), True), T(B, one(B, q_)))], ['M1', 'integrates the last term: -%d/%s' % (C, g(q_))], ['M1', 'substitutes the limits and combines the logarithms'], ['A1', 'p = %s and q = %s' % (fr(rat), fr(L))]])]
        out.append(r1(q, parts, 'A repeated factor needs two fractions. The one with the square on the bottom does not give a logarithm when you integrate it, which is where the rational number p comes from.'))
    return out

r2 = F.kind(PF, 'Definite integrals and exact answers', 'tp_pf_sec', 1960, 'Spec 8.6 with 8.5 (a trig function integrated with no formula for it)')
@F.fam
def f_r2():
    out = []
    for fn, lo, hi, a, b, ans, av in [('sec', '0', 'π/6', '0', '1/2', '(1/2) ln 3', .5 * log(3)), ('cosec', 'π/3', 'π/2', '0', '1/2', '(1/2) ln 3', .5 * log(3)), ('sec', '0', 'π/3', '0', '√3/2', 'ln(2 + √3)', log(2 + rt(3))), ('cosec', 'π/4', 'π/2', '0', '√2/2', 'ln(1 + √2)', log(1 + rt(2))), ('sec', '0', 'π/4', '0', '√2/2', 'ln(1 + √2)', log(1 + rt(2)))]:
        V = {'0': 0, 'π/6': PI / 6, 'π/3': PI / 3, 'π/2': PI / 2, 'π/4': PI / 4}; near(quad(lambda t: 1 / (cos(t) if fn == 'sec' else sin(t)), V[lo], V[hi]), av)
        t, o = ('cos', 'sin') if fn == 'sec' else ('sin', 'cos'); du = 'du = cos x dx' if fn == 'sec' else 'du = -sin x dx'
        r = '(%s)' % b if '/' in b else b
        q = NC + 'I = ∫_(%s)^(%s) %s x dx' % (lo, hi, fn)
        parts = [('By writing %s x as (%s x)/(%s^2 x), and using the substitution u = %s x, show that\nI = ∫_(0)^(%s) 1/(1 - u^2) du' % (fn, t, t, o, b), [['B1', du], ['M1', '%s^2 x = 1 - u^2' % t], ['A1*', 'changes the limits to 0 and %s%s, ' % (b, ' and uses the minus sign to put them in this order' if fn == 'cosec' else '') + SE]]),
                 ('Express 1/(1 - u^2) in partial fractions.', [['M1', '1 = A(1 + u) + B(1 - u)'], ['A1', '1/(2(1 - u)) + 1/(2(1 + u))']]),
                 ('Hence find the exact value of I, giving your answer in its simplest form.', [['M1', '-(1/2) ln|1 - u| + (1/2) ln|1 + u|'], ['A1', '(1/2) ln((1 + %s)/(1 - %s))' % (r, r)], ['A1', ans]])]
        out.append(r2(q, parts, 'Watch the sign when you integrate 1/(1 - u): it gives -ln|1 - u|. The two logarithms then combine as a quotient.' + (' Rationalise the denominator to reach the simplest form.' if '√' in b else '')))
    return out

r3 = F.kind(PF, 'Definite integrals and exact answers', 'tp_pf_root_sub', 1930, 'Spec 8.6 with 8.5 (a root removed, then partial fractions)')
@F.fam
def f_r3():
    out = []
    for a, lo, hi in [(1, 2, 3), (2, 3, 4), (1, 3, 5), (2, 4, 6), (3, 4, 6)]:
        g = lambda u: R_(u - a, u + a); q_ = g(hi) / g(lo); near(quad(lambda x: 1 / (rt(x) * (x - a * a)), lo * lo, hi * hi), log(float(q_)) / a); c = fr(R_(1, a))
        q = NC + 'I = ∫_(%d)^(%d) 1/(√x (x - %d)) dx' % (lo * lo, hi * hi, a * a)
        parts = [('Use the substitution u = √x to show that\nI = ∫_(%d)^(%d) 2/(u^2 - %d) du' % (lo, hi, a * a), [['M1', 'x = u^2, so dx = 2u du'], ['M1', 'writes the integral in terms of u, and u cancels'], ['A1*', 'limits %d and %d, ' % (lo, hi) + SE]]),
                 ('Hence show that\nI = %sln(%s)' % ('' if a == 1 else '(%s) ' % c, fr(q_)), [['M1', '2/(u^2 - %d) = A/(u - %d) + B/(u + %d)' % (a * a, a, a)], ['A1', 'A = %s and B = -%s' % (c, c)], ['M1', '%s[ln(u - %d) - ln(u + %d)]' % ('' if a == 1 else '(%s)' % c, a, a)], ['M1', '%s(ln(%s) - ln(%s))' % ('' if a == 1 else '(%s)' % c, fr(g(hi)), fr(g(lo)))], ['A1*', 'combines the logarithms, ' + SE]])]
        out.append(r3(q, parts, 'After the substitution, the denominator is a difference of two squares. Factorise it to see the partial fractions.'))
    return out

# ================================================================ 1.5.5
h1 = F.kind(AF, 'Double angle formulae', 'tp_cos_fourth', 1920, 'Spec 5.6 (a fourth power written with multiple angles, then used)')
@F.fam
def f_h1():
    out = []
    for fn, val, root in [('cos', R_(1, 16), R_(1, 2)), ('cos', R_(9, 16), None), ('sin', R_(1, 4), None), ('sin', R_(1, 16), R_(1, 2)), ('cos', R_(1, 5), None)]:
        s = 1 if fn == 'cos' else -1; T = getattr(math, fn)
        for v in (.4, 1.1): near(T(v) ** 4, (3 + s * 4 * cos(2 * v) + cos(4 * v)) / 8)
        rhs = 8 * val - 3; r = float(val) ** .25; al = math.degrees(acos(r) if fn == 'cos' else asin(r)); sol = sorted([al, 180 - al]); sq = sqrt(val); ang = ['%d°' % round(v) if abs(v - round(v)) < 1e-7 else dp(v, 1) + '°' for v in sol]
        for v in sol: near(s * 4 * cos(math.radians(2 * v)) + cos(math.radians(4 * v)) + 9, float(rhs) + 9)
        nv = roots_of(lambda v: s * 4 * cos(2 * v) + cos(4 * v) - float(rhs), 0, PI); assert len(nv) == 2
        parts = [('Show that\n%s^4 θ ≡ (1/8)(3 %s 4 cos 2θ + cos 4θ)' % (fn, '+' if s > 0 else '-'), [['M1', '%s^2 θ = (1/2)(1 %s cos 2θ)' % (fn, '+' if s > 0 else '-')], ['A1', '%s^4 θ = (1/4)(1 %s 2 cos 2θ + cos^2 2θ)' % (fn, '+' if s > 0 else '-')], ['M1', 'cos^2 2θ = (1/2)(1 + cos 4θ)'], ['A1*', 'collects terms, ' + SE]]),
                 ('Hence solve, for 0 < θ < 180°, the equation\ncos 4θ %s 4 cos 2θ = %s\ngiving your answers to one decimal place where appropriate.' % ('+' if s > 0 else '-', fr(rhs)), [['M1', '8 %s^4 θ - 3 = %s' % (fn, fr(rhs))], ['A1', '%s^4 θ = %s' % (fn, fr(val))], ['M1', '%s θ = %s%s' % (fn, '±' if fn == 'cos' else '', wk(r, 4) if not sp.nsimplify(val ** R_(1, 4)).is_rational else fr(val ** R_(1, 4))) + ('' if fn == 'cos' else ', as sin θ > 0 for these angles')], ['A1', 'θ = %s and θ = %s' % tuple(ang)]])]
        out.append(h1(NC, parts, 'Use the double angle formula twice, once for the square and once for the square of the result. The equation then becomes a single power of %s θ.' % fn))
    return out

h2 = F.kind(AF, 'Addition formulae', 'tp_viewing_angle', 1950, 'Spec 5.6 with 7.3 (the best place to stand, from tan(A - B))')
@F.fam
def f_h2():
    out = []
    for th, wh, a, b in [('A painting', 'a gallery', 1, 4), ('A screen', 'a cinema', 2, 8), ('A sign', 'a building', 4, 9), ('A clock', 'a tower', 9, 16), ('A window', 'a church', 3, 12)]:
        d = b - a; P = a * b; m = math.isqrt(P); assert m * m == P; g = lambda x: atan(b / x) - atan(a / x); near(tan(g(3.3)), d * 3.3 / (3.3 ** 2 + P)); assert g(m) > g(m - .01) and g(m) > g(m + .01); best = R_(d, 2 * m)
        q = '%s is fixed to a vertical wall of %s. Its lower edge is %d m, and its upper edge is %d m, above the level of the eyes of a visitor.\nWhen the visitor stands x metres from the wall, the angle at the eyes between the lines to the upper edge and to the lower edge is θ' % (th, wh, a, b)
        parts = [('Show that\ntan θ = (%sx)/(x^2 + %d)' % (c1(d), P), [['B1', 'the angles above the horizontal have tangents %d/x and %d/x' % (b, a)], ['M1', 'uses tan(A - B): (%d/x - %d/x)/(1 + (%d/x)(%d/x))' % (b, a, b, a)], ['A1*', 'multiplies top and bottom by x^2, ' + SE]]),
                 ('Hence use calculus to find the value of x for which θ is greatest, and find the greatest value of θ in degrees to one decimal place.', [['M1', 'uses the quotient rule'], ['A1', '(%s(x^2 + %d) - %sx(2x))/((x^2 + %d)^2)' % (c1(d), P, c1(d), P)], ['M1', 'sets the numerator equal to 0: x^2 = %d' % P], ['A1', 'x = %d' % m], ['A1', 'tan θ = %s, so θ = %s°' % (fr(best), dp(math.degrees(atan(float(best))), 1))]]),
                 ('Explain why the greatest value of tan θ gives the greatest value of θ', [['B1', 'θ is acute, and tan θ increases as θ increases for acute angles']])]
        out.append(h2(q, parts, 'Draw the two right-angled triangles that share the distance x. The angle you want is the difference between two angles whose tangents are easy to write down.'))
    return out

# ================================================================ 1.5.6
i1 = F.kind(ST, 'Quadratics in a trig function', 'tp_homogeneous_tan', 1920, 'Spec 5.7 with 5.5 (every term of the second degree, so divide by cos squared)')
@F.fam
def f_i1():
    out = []
    for r1_, r2_, k, c in [(R_(1, 2), -3, 2, 1), (R_(3, 2), -1, 2, 2), (2, R_(1, 3), 3, 1), (4, R_(-1, 2), 2, 2), (R_(2, 3), -2, 3, 1)]:
        a, b, d = S(k), -S(k) * (r1_ + r2_), S(k) * r1_ * r2_; A, B, D = a + c, b, d + c; assert all(v.is_integer for v in (A, B, D)) and D != 0, (A, B, D)
        sol = sorted((math.degrees(atan(float(r))) % 180) for r in (r1_, r2_)); al = sol + [v + 180 for v in sol]
        for v in al: v = math.radians(v); near(float(A) * sin(v) ** 2 + float(B) * sin(v) * cos(v) + float(D) * cos(v) ** 2, c)
        ha = sorted(v / 2 for v in al); eq = '%s%s%s = %d' % (co(A, 'sin^2 2θ'), pm(B, 'sin 2θ cos 2θ'), pm(D, 'cos^2 2θ'), c)
        f2 = '%s%s%s = 0' % (co(a, 'tan^2 2θ'), pm(b, 'tan 2θ'), pm(d)); rr = sorted((S(r1_), S(r2_)), reverse=True)
        parts = [('Explain why cos 2θ = 0 does not give a solution of the equation\n%s' % eq, [['B1', 'if cos 2θ = 0 then sin^2 2θ = 1, and the left-hand side is %s, not %d' % (A, c)]]),
                 ('Show that the equation can be written as\n%s' % f2, [['M1', 'divides by cos^2 2θ, which is not zero'], ['M1', 'uses %ssec^2 2θ = %s + %stan^2 2θ' % (c1(c), c, c1(c))], ['A1*', 'collects terms, ' + SE]]),
                 ('Hence solve the equation for 0 ≤ θ < 180°, giving your answers to one decimal place where appropriate.', [['M1', 'tan 2θ = %s and tan 2θ = %s' % (fr(rr[0]), fr(rr[1]))], ['A1', 'one correct value of 2θ'], ['M1', 'finds all four values of 2θ between 0 and 360° before halving'], ['A1', 'θ = ' + ', '.join(('%g' % round(v, 1) if abs(v - round(v, 1)) < 1e-7 else dp(v, 1)) + '°' for v in ha)]])]
        sp_ = lambda v: re.sub(r'(\d)(sin|cos|tan|sec)', r'\1 \2', v); parts = [(sp_(x[0]), [[r[0], sp_(r[1])] for r in x[1]]) for x in parts]
        out.append(i1(NC, parts, 'Every term on the left has two trig factors. Dividing by cos squared turns all of them into powers of tan, and the number on the right into sec squared.'))
    return out

i2 = F.kind(ST, 'Double angle equations', 'tp_tan_double_k', 1935, 'Spec 5.7 with 5.6 (a root that is lost by cancelling, then all possible constants)')
@F.fam
def f_i2():
    out = []
    for k in (3, 4, 5, 6, 8):
        t2 = R_(k - 2, k); al = math.degrees(atan(rt(float(t2)))); sol = [0, al, 180 - al, 180, 180 + al, 360 - al]
        for v in sol[1:3]: near(tan(math.radians(2 * v)), k * tan(math.radians(v)), 1e-6)
        ex = abs(al - round(al)) < 1e-7; g = lambda v: '%d°' % round(v) if abs(v - round(v)) < 1e-7 else dp(v, 1) + '°'
        parts = [('Show that the solutions of the equation\ntan 2x = k tan x\nwhere k is a non-zero constant, satisfy\ntan x = 0   or   tan^2 x = (k - 2)/k', [['M1', 'uses tan 2x = (2 tan x)/(1 - tan^2 x)'], ['M1', '2 tan x = k tan x (1 - tan^2 x), and takes out the factor tan x without cancelling it'], ['A1*', 'tan x = 0 or 2 = k(1 - tan^2 x), which gives the result, ' + SE]]),
                 ('Solve, for 0 ≤ x < 360°, the equation tan 2x = %d tan x, giving your answers to one decimal place where appropriate.' % k, [['B1', 'x = 0 and x = 180°'], ['M1', 'tan x = ±%s' % sd(sqrt(t2)) if t2.q in (1, 4, 9) or sqrt(t2).is_rational else 'tan x = ±√(%s)' % fr(t2)], ['A1', 'x = ' + ', '.join(g(v) for v in (sol[1], sol[2], sol[4], sol[5]))]]),
                 ('Find the set of positive values of k for which x = 0 and x = 180° are the only solutions for 0 ≤ x < 360°', [['M1', 'needs (k - 2)/k ≤ 0, as (k - 2)/k = 0 gives only tan x = 0'], ['A1', '0 < k ≤ 2']])]
        out.append(i2(NC, parts, 'Never cancel tan x from both sides, because that throws away the solutions where it is zero. For the last part, ask when the square of tan x would have to be negative.'))
    return out

# ================================================================ 1.8.2
j1 = F.kind(AR, 'Area between two curves', 'tp_area_two_trig', 1935, 'Spec 8.3 with 5.7 (two regions between trig curves)')
@F.fam
def f_j1():
    out = []
    for a, k, al, s, c2, R1, R2 in [(1, 1, 'π/6', '1/2', '1/2', '1/4', '1/4'), (4, 1, 'π/6', '1/2', '1/2', '1', '1'), (4, sqrt(3), 'π/3', '√3/2', '-1/2', '3', '7 - 4√3'), (2, sqrt(2), 'π/4', '√2/2', '0', '1', '3 - 2√2'), (4, sqrt(2), 'π/4', '√2/2', '0', '2', '6 - 4√2')]:
        A = {'π/6': PI / 6, 'π/3': PI / 3, 'π/4': PI / 4}[al]; K = float(k); v1 = quad(lambda x: a * (K * cos(x) - sin(2 * x)), 0, A); v2 = quad(lambda x: a * (sin(2 * x) - K * cos(x)), A, PI / 2)
        ev = lambda t: float(sp.sympify(t.replace('√3', '*sqrt(3)').replace('√2', '*sqrt(2)').replace('- 4*', '- 4*').lstrip('*'))); near(v1, ev(R1)); near(v2, ev(R2))
        ak = sp.simplify(a * k); f = '%s sin 2x' % c1(a); g = '%s cos x' % ('' if ak == 1 else sd(ak)); f, g = f.strip(), g.strip()
        q = NC + 'The curve C_1 has equation y = %s and the curve C_2 has equation y = %s, where 0 ≤ x ≤ π/2' % (f, g)
        parts = [('Use algebra to show that the curves meet when x = %s and when x = π/2' % al, [['M1', '%s sin x cos x = %s' % (2 * a, g)], ['A1', 'cos x = 0 or sin x = %s' % s], ['A1*', 'x = π/2 or x = %s for these values of x, ' % al + SE]]),
                 ('The region R_1 is bounded by C_1, C_2 and the y-axis. The region R_2 is bounded by C_1 and C_2 only. Find the exact area of each region.', [['M1', 'integrates (%s) - (%s) from 0 to %s' % (g, f, al)], ['A1', '%s sin x + %s cos 2x' % ('' if ak == 1 else sd(ak), '(1/2)' if a == 1 else c1(a // 2))], ['M1', 'substitutes the limits 0 and %s' % al], ['A1', 'area of R_1 = %s' % R1], ['M1', 'integrates (%s) - (%s) from %s to π/2' % (f, g, al)], ['A1', 'area of R_2 = %s' % R2]])]
        parts[1][1][1][1] = parts[1][1][1][1].strip().replace('  ', ' ').replace('+  cos', '+ cos')
        out.append(j1(q, parts, 'The curves cross, so the one on top changes. Do each region separately, and always take the lower curve away from the upper one. Do not cancel cos x when you find where they meet.'))
    return out

j2 = F.kind(AR, 'Area under a curve', 'tp_area_tangent_root', 1930, 'Spec 8.3 with 7.3 (a tangent at an unknown point, found from an area)')
@F.fam
def f_j2():
    out = []
    for a in (4, 9, 16, 25, 36):
        s = math.isqrt(a); ar = R_(s ** 3, 3); near(quad(lambda x: (x + a) / (2 * s), -a, a) - 2 / 3 * s ** 3, float(ar))
        q = NC + 'The curve C has equation y = √x, x ≥ 0\nThe point P on C has x coordinate a, where a > 0'
        parts = [('Show that the tangent to C at P meets the x-axis at the point (-a, 0).', [['M1', 'dy/dx = 1/(2√x)'], ['A1', 'the tangent is y - √a = (1/(2√a))(x - a)'], ['A1*', 'y = 0 gives -2a = x - a, so x = -a, ' + SE]]),
                 ('The region R is bounded by C, the tangent to C at P and the x-axis. Show that the area of R is (1/3)a^(3/2)', [['M1', 'area of the triangle = (1/2) × 2a × √a'], ['M1', 'integrates √x to (2/3)x^(3/2)'], ['A1', 'a^(3/2) - (2/3)a^(3/2)'], ['A1*', '(1/3)a^(3/2), ' + SE]]),
                 ('Given that the area of R is %s, find the coordinates of P.' % fr(ar), [['M1', 'a^(3/2) = %d, so a = %d^(2/3)' % (s ** 3, s ** 3)], ['A1', 'P is (%d, %d)' % (a, s)]])]
        out.append(j2(q, parts, 'Sketch the tangent first. It meets the axis on the left of the origin, so the triangle is wider than the region under the curve, and R is the difference between the two.'))
    return out

# ================================================================ 1.3.2
k1 = F.kind(PE, 'Lines and parametric curves', 'tp_param_two_tangents', 1945, 'Spec 3.3 with 7.5 (two tangents to a parabola, in general)')
@F.fam
def f_k1():
    out = []
    for a in (1, 2, 3, 4, 5):
        p, q_ = 1.7, -.6; X, Y = a * p * q_, a * (p + q_); near(p * Y, X + a * p * p); near(q_ * Y, X + a * q_ * q_)
        A = c1(a); q = 'The curve C has parametric equations\nx = %st^2,  y = %dt   t ∈ ℝ\nThe points P and Q lie on C, where t = p and t = q respectively, and p and q are not zero and are not equal.' % (A, 2 * a)
        parts = [('Show that an equation of the tangent to C at P is\npy = x + %sp^2' % A, [['M1', 'dy/dx = %d/(%dt) = 1/t' % (2 * a, 2 * a)], ['M1', 'y - %dp = (1/p)(x - %sp^2)' % (2 * a, A)], ['A1*', 'multiplies by p and collects terms, ' + SE]]),
                 ('The tangents to C at P and Q meet at the point R. Show that the coordinates of R are (%spq, %s(p + q))' % (A, A) if a > 1 else 'The tangents to C at P and Q meet at the point R. Show that the coordinates of R are (pq, p + q)', [['M1', 'subtracts the equations of the tangents: (p - q)y = %s(p^2 - q^2)' % A], ['A1', 'y = %s, as p ≠ q' % ('%d(p + q)' % a if a > 1 else 'p + q')], ['A1*', 'x = py - %sp^2 = %spq, ' % (A, A) + SE]]),
                 ('Given that the tangents at P and Q are perpendicular, show that R lies on a fixed vertical line and state its equation.', [['M1', '(1/p) × (1/q) = -1, so pq = -1'], ['A1', 'x = -%d for every such P and Q' % a]])]
        out.append(k1(q, parts, 'The gradient at a point is simply 1/t, so keep p and q as letters all the way through. Dividing by p - q is allowed because the points are different.'))
    return out

k2 = F.kind(PE, 'Parametric curves', 'tp_param_least_distance', 1935, 'Spec 3.3 with 2.3 (the closest point of a curve, by completing the square)')
@F.fam
def f_k2():
    out = []
    for a, b, h in [(3, 2, 1), (5, 4, 1), (5, 3, 2), (2, 1, 1), (4, 2, 1)]:
        A = a * a - b * b; c = R_(a * h, A); m = h * h + b * b - R_(a * a * h * h, A); f = lambda t: (a * cos(t) - h) ** 2 + (b * sin(t)) ** 2; near(min(f(i / 5000) for i in range(16000)), float(m), 1e-5); assert c < 1; y2 = b * b * (1 - c * c); near(rt((a * float(c) - h) ** 2 + float(y2)), rt(float(m)))
        q = 'The curve C has parametric equations\nx = %d cos t,  y = %s sin t   0 ≤ t < 2π\nThe point A has coordinates (%d, 0) and the point P is any point on C.' % (a, c1(b), h)
        ct = lambda n: '(x^2)/%d' % n; yy = 'y^2' if b == 1 else '(y^2)/%d' % (b * b)
        parts = [('Find a Cartesian equation for C.', [['M1', 'uses cos^2 t + sin^2 t = 1'], ['A1', '(x^2)/%d + %s = 1' % (a * a, yy)]]),
                 ('Show that\nPA^2 = %d cos^2 t - %d cos t + %d' % (A, 2 * a * h, h * h + b * b), [['M1', 'PA^2 = (%d cos t - %d)^2 + %s sin^2 t' % (a, h, c1(b * b))], ['M1', 'replaces sin^2 t by 1 - cos^2 t'], ['A1*', 'collects terms, ' + SE]]),
                 ('Hence find the exact least distance from A to a point on C, and the exact x coordinate of the points where this occurs.', [['M1', 'completes the square: %d(cos t - %s)^2 + %s' % (A, fr(c), fr(m))], ['A1', 'the least value is when cos t = %s, which is possible as it is between -1 and 1' % fr(c)], ['A1', 'least distance = %s' % sd(sqrt(m))], ['A1', 'x = %s' % fr(a * c)]])]
        out.append(k2(q, parts, 'It is easier to find the least value of the square of the distance. It is a quadratic in cos t, but you must check that the value of cos t you need is possible.'))
    return out

# ================================================================ 1.7.2
l1 = F.kind(AP, 'Tangents and normals', 'tp_tangent_origin_ln', 1935, 'Spec 7.3 with 6.3 (a tangent through the origin that counts the roots)')
@F.fam
def f_l1():
    out = []
    for a in (1, 2, 3, 4, 5):
        g = '%d/e' % a; x = 'x' if a == 1 else '%dx' % a; L = 'ln x' if a == 1 else 'ln(%dx)' % a; pt = 'e' if a == 1 else 'e/%d' % a; near(log(a * math.e / a), 1); near(a / math.e * math.e / a, 1)
        assert max(log(a * v / 1000) / (v / 1000) for v in range(1, 9000)) <= a / math.e + 1e-9
        P = 'p' if a == 1 else '%dp' % a; Lp = 'ln p' if a == 1 else 'ln(%dp)' % a
        q = NC + 'The curve C has equation y = %s, where x > 0\nThe line l passes through the origin and is a tangent to C at the point P.' % L
        parts = [('Find the exact coordinates of P and show that the gradient of l is %s' % g, [['M1', 'dy/dx = 1/x, so at x = p the tangent is y - %s = (1/p)(x - p)' % Lp], ['M1', 'it passes through (0, 0): -%s = -1' % Lp], ['A1', 'P is (%s, 1)' % pt], ['A1*', 'gradient = 1/p = %s, ' % g + SE]]),
                 ('Hence find the set of values of k for which the equation %s = kx has\n(i) exactly two real roots,\n(ii) no real roots.' % L, [['M1', 'compares the line y = kx with the tangent l, using a sketch or an explanation'], ['A1', '(i) 0 < k < %s' % g], ['A1', '(ii) k > %s' % g]]),
                 ('Deduce that e^(%s) ≥ %s for all x > 0' % (('ax'.replace('a', '') if a == 1 else '%dx' % a) + '/e' if False else '(%sx)/e' % c1(a), x), [['M1', 'C is never above l, so %s ≤ (%sx)/e' % (L, c1(a))], ['A1', 'the exponential function is increasing, so %s ≤ e^((%sx)/e)' % (x, c1(a))]])]
        for v in (.5, 1, 3, 9): assert exp(a * v / math.e) >= a * v - 1e-9
        out.append(l1(q, parts, 'The tangent through the origin is the boundary between lines that cut the curve twice and lines that miss it. One tangent answers every part of the question.'))
    return out

l2 = F.kind(AP, 'Increasing and decreasing functions', 'tp_increasing_exp_k', 1940, 'Spec 7.3 with 6.4 (increasing for every x, from a quadratic in e^x)')
@F.fam
def f_l2():
    out = []
    for c, k, u in [(2, 5, (R_(1, 2), 2)), (8, 10, (1, 4)), (8, 17, (R_(1, 2), 8)), (4, 9, (R_(1, 2), 4)), (3, 7, (R_(1, 2), 3))]:
        for v in u: assert 2 * v * v - k * v + c == 0
        kk = 2 * sqrt(2 * c); lx = lambda v: '0' if v == 1 else 'ln %s' % fr(S(v)) if S(v).q == 1 else 'ln(%s)' % fr(S(v)); assert k > float(kk)
        q = NC + 'f(x) = e^(2x) - ke^x + %dx   x ∈ ℝ\nwhere k is a positive constant.' % c
        parts = [('Given that f is an increasing function for all values of x, show that k ≤ %s' % sd(kk), [['B1', "f'(x) = 2e^(2x) - ke^x + %d" % c], ['M1', "needs f'(x) ≥ 0 for all x, a quadratic in e^x"], ['M1', 'completes the square: 2(e^x - k/4)^2 + %d - (k^2)/8, where e^x can equal k/4 as k > 0' % c], ['A1*', '%d - (k^2)/8 ≥ 0, so k ≤ %s, ' % (c, sd(kk)) + SE]]),
                 ('Given instead that k = %d, find the exact x coordinates of the stationary points of the curve with equation y = f(x), and determine the nature of each.' % k, [['M1', '2e^(2x) - %de^x + %d = 0, so e^x = %s or e^x = %s' % (k, c, fr(S(u[0])), fr(S(u[1])))], ['A1', 'x = %s and x = %s' % (lx(u[0]), lx(u[1]))], ['M1', "f''(x) = 4e^(2x) - %de^x, evaluated at each point: %s and %s" % (k, fr(S(4 * u[0] ** 2 - k * u[0])), fr(S(4 * u[1] ** 2 - k * u[1])))], ['A1', 'x = %s gives a maximum and x = %s gives a minimum' % (lx(u[0]), lx(u[1]))]])]
        assert 4 * u[0] ** 2 - k * u[0] < 0 < 4 * u[1] ** 2 - k * u[1]
        out.append(l2(q, parts, 'Replace e^x by a letter such as u and the derivative is a quadratic. Because u can only be positive, check that the lowest point of the quadratic is at a positive value of u.'))
    return out

# ================================================================ 1.7.3
m1 = F.kind(CP, 'Mixed and proving', 'tp_damped_relation', 1925, 'Spec 7.4 with 7.1 (a relation between y and its derivatives, then used)')
@F.fam
def f_m1():
    out = []
    for p, q_, fn in [(2, 1, 'cos'), (1, 2, 'sin'), (1, 3, 'cos'), (3, 1, 'sin'), (2, 3, 'sin')]:
        f = lambda x: exp(-p * x) * getattr(math, fn)(q_ * x); h = 1e-4; x = .7; d1_ = diff(f, x); d2_ = (f(x + h) - 2 * f(x) + f(x - h)) / h / h; near(d2_ + 2 * p * d1_ + (p * p + q_ * q_) * f(x) + 1, 1, 1e-4)
        e = 'e^(-%sx)' % c1(p); X = co(q_, 'x'); N = p * p + q_ * q_; o = 'sin' if fn == 'cos' else 'cos'; sg = '-' if fn == 'cos' else ''
        # y' = -p y + e^{-px} * (sg q o(qx))
        da = '-%s%s %s %s %s %s' % (c1(p), e, fn, X, '-' if fn == 'cos' else '+', ('%s%s %s %s' % (c1(q_), e, o, X)))
        r = (atan(-p / q_) if fn == 'cos' else atan(q_ / p)) / q_; r = r if r > 0 else r + PI / q_; near(diff(f, r) + 1, 1, 1e-6); tv = ('-' + fr(R_(p, q_))) if fn == 'cos' else fr(R_(q_, p)); mx = f(r) > 0
        q = 'The curve C has equation\ny = %s %s %s   x ≥ 0\nwhere x is measured in radians.' % (e, fn, X)
        parts = [('Find dy/dx', [['M1', 'uses the product rule'], ['A1', da]]),
                 ('Show that\nd^2y/dx^2 + %d dy/dx + %dy = 0' % (2 * p, N), [['M1', 'differentiates dy/dx with the product rule'], ['A1', 'd^2y/dx^2 = %s%s %s %s %s %d%s %s %s' % (('%d' % (p * p - q_ * q_)) if abs(p * p - q_ * q_) != 1 else ('' if p * p - q_ * q_ == 1 else '-'), e, fn, X, '+' if fn == 'cos' else '-', 2 * p * q_, e, o, X)], ['A1*', 'substitutes and shows that every term cancels, ' + SE]]),
                 ('Use the result in part (b) to show that a stationary point of C is a maximum if it is above the x-axis.', [['M1', 'at a stationary point dy/dx = 0, so d^2y/dx^2 = -%dy' % N], ['A1', 'if y > 0 then d^2y/dx^2 < 0, so the point is a maximum']]),
                 ('Find the x coordinate of the stationary point with the smallest x coordinate, giving your answer to 3 significant figures.', [['M1', 'tan %s = %s' % (X, tv)], ['A1', 'x = %s' % sf(r)]])]
        assert abs((p * p - q_ * q_)) > 0
        near((p * p - q_ * q_) * f(x) + (1 if fn == 'cos' else -1) * 2 * p * q_ * exp(-p * x) * getattr(math, o)(q_ * x), d2_, 1e-4)
        out.append(m1(q, parts, 'Part (c) needs no new differentiation. Put dy/dx = 0 into the relation from part (b) and the sign of the second derivative depends only on the sign of y.'))
    return out

m2 = F.kind(CP, 'Mixed and proving', 'tp_arctan_derivative', 1930, 'Spec 7.5 with 7.4 (the derivative of an inverse function, then a tangent)')
@F.fam
def f_m2():
    out = []
    for a in (1, 2, 3, 4, 5):
        near(diff(lambda x: atan(x / a), 1.3), a / (1.3 ** 2 + a * a)); w = 'x' if a == 1 else 'x/%d' % a; T = 'x = %stan y' % ('' if a == 1 else '%d ' % a)
        A = a - a * PI / 2; near(PI / 4 + (A - a) / (2 * a) + 1, 1)
        q = 'The curve C has equation y = arctan(%s), x ∈ ℝ' % w
        parts = [('By writing the equation as %s, show that\ndy/dx = %d/(x^2 + %d)' % (T, a, a * a), [['M1', 'dx/dy = %ssec^2 y' % ('' if a == 1 else '%d ' % a)], ['M1', 'uses sec^2 y = 1 + tan^2 y = 1 + %s' % ('x^2' if a == 1 else '(x^2)/%d' % (a * a))], ['A1*', 'dy/dx = 1/(dx/dy), which gives the result, ' + SE]]),
                 ('State the greatest gradient of C, and explain why C has no stationary points.', [['B1', '%s, when x = 0' % fr(R_(1, a))], ['B1', '%d/(x^2 + %d) is always positive, so it is never 0' % (a, a * a)]]),
                 ('The tangent to C at the point where x = %d meets the x-axis at the point A. Find the exact x coordinate of A.' % a, [['B1', 'the point is (%d, π/4)' % a], ['M1', 'gradient = 1/%d, so y - π/4 = (1/%d)(x - %d)' % (2 * a, 2 * a, a)], ['A1', 'x = %s' % ('1 - π/2' if a == 1 else '%d - π' % a if a == 2 else '%d - %sπ' % (a, a // 2) if a % 2 == 0 else '%d - (%dπ)/2' % (a, a))]])]
        out.append(m2(q, parts, 'You are not expected to know the derivative of arctan. Turn the equation round, differentiate with respect to y, and take the reciprocal at the end.'))
    return out

# ================================================================ 1.6.6
n1 = F.kind(GD, 'Rates of change', 'tp_two_exponentials', 1945, 'Spec 6.7 with 7.4 (the difference of two exponentials, as in a medicine)')
@F.fam
def f_n1():
    out = []
    for A, a, lv in [(50, R_(1, 5), 8), (100, R_(1, 10), 16), (40, R_(1, 4), 6.4), (200, R_(3, 10), 18), (80, R_(1, 2), 12.8)]:
        al = float(a); f = lambda t: A * (exp(-al * t) - exp(-2 * al * t)); tm = log(2) / al; near(f(tm), A / 4); u = [(1 - rt(1 - 4 * lv / A)) / 2, (1 + rt(1 - 4 * lv / A)) / 2]; t1, t2 = -log(u[1]) / al, -log(u[0]) / al; near(f(t1), lv); near(f(t2), lv)
        s = '%g' % al; d = '%g' % (2 * al); cu = '%g' % (lv / A)
        q = 'A patient swallows a tablet. The concentration of the drug in the blood, C milligrams per litre, t hours later, is modelled by the equation\nC = %d(e^(-%st) - e^(-%st))   t ≥ 0' % (A, s, d)
        parts = [('Show that C is greatest when t = %s ln 2, and find the greatest value of C.' % fr(1 / S(a)) if (1 / S(a)).q == 1 else 'Show that C is greatest when t = (%s) ln 2, and find the greatest value of C.' % fr(1 / S(a)), [['M1', 'dC/dt = %d(-%se^(-%st) + %se^(-%st))' % (A, s, s, d, d)], ['M1', 'sets this equal to 0: e^(%st) = 2' % s], ['A1*', '%st = ln 2, which gives the result, ' % s + SE], ['A1', 'C = %d(1/2 - 1/4) = %s' % (A, fr(R_(A, 4)))]]),
                 ('The drug has an effect only while C is at least %g\nBy using the substitution u = e^(-%st), find the length of time for which the drug has an effect, giving your answer in hours to 3 significant figures.' % (lv, s), [['M1', 'u - u^2 = %s' % cu], ['A1', 'u = %g and u = %g' % (round(u[0], 6), round(u[1], 6))], ['M1', 't = %s and t = %s' % (wk(t1, 4), wk(t2, 4))], ['A1', '%s hours' % sf(t2 - t1)]]),
                 ('State what the model predicts for the concentration after a very long time.', [['B1', 'C tends to 0, as both exponential terms tend to 0']])]
        out.append(n1(q, parts, 'The second exponential is the square of the first. That is why the substitution turns the inequality into a quadratic.'))
    return out

n2 = F.kind(GD, 'Comparing models', 'tp_heat_then_cool', 1920, 'Spec 6.7 (two exponential models, one after the other)')
@F.fam
def f_n2():
    out = []
    for ov, r, t1, T1, c, T2, T3 in [(220, 20, 20, 170, 10, 95, 45), (200, 20, 15, 140, 8, 80, 40), (180, 18, 25, 130, 12, 74, 32), (240, 22, 10, 132, 6, 77, 40), (210, 15, 30, 145, 15, 80, 40)]:
        k = log((ov - r) / (ov - T1)) / t1; m = log((T1 - r) / (T2 - r)) / c; tt = log((T1 - r) / (T3 - r)) / m; near(ov - (ov - r) * exp(-k * t1), T1); near(r + (T1 - r) * exp(-m * tt), T3); ra, rb = R_(ov - r, ov - T1), R_(T1 - r, T2 - r)
        ln = lambda v: 'ln %s' % fr(v) if v.q == 1 else 'ln(%s)' % fr(v)
        q = 'A pie at a temperature of %d °C is put into an oven that is kept at %d °C. After t minutes in the oven, the temperature of the pie, θ °C, is modelled by the equation\nθ = %d - Ae^(-kt)\nwhere A and k are positive constants. After %d minutes the temperature of the pie is %d °C.' % (r, ov, ov, t1, T1)
        parts = [('Find the value of A and show that k = (1/%d) %s' % (t1, ln(ra)), [['B1', 'A = %d' % (ov - r)], ['M1', '%d = %d - %de^(-%dk), so e^(-%dk) = %s' % (T1, ov, ov - r, t1, t1, fr(1 / ra))], ['A1*', 'takes logarithms, ' + SE]]),
                 ('The pie is then taken out and left in a kitchen that is kept at %d °C. After T minutes in the kitchen, its temperature is modelled by the equation\nθ = %d + Be^(-mT)\nwhere B and m are positive constants. After %d minutes in the kitchen, its temperature is %d °C.\nFind the value of B and the exact value of m.' % (r, r, c, T2), [['B1', 'B = %d' % (T1 - r)], ['M1', '%d = %d + %de^(-%dm)' % (T2, r, T1 - r, c)], ['A1', 'm = (1/%d) %s' % (c, ln(rb))]]),
                 ('The pie can be eaten when its temperature is %d °C. Find the total time, to the nearest minute, from when the pie is put into the oven until it can be eaten.' % T3, [['M1', 'e^(-mT) = %s' % fr(R_(T3 - r, T1 - r))], ['A1', 'T = %s' % wk(tt, 3)], ['A1', '%s minutes' % dp(t1 + tt, 0)]])]
        out.append(n2(q, parts, 'Each model starts its own clock. The temperature at the end of the first stage is the starting temperature of the second, which gives B at once.'))
    return out

# ================================================================ 1.7.4
o1 = F.kind(IM, 'Implicit differentiation', 'tp_folium', 1945, 'Spec 7.5 (a stationary point of an implicit curve, in exact form)')
@F.fam
def f_o1():
    out = []
    for a in (1, 2, 3, 4, 5):
        x, y = a * 2 ** (1 / 3), a * 2 ** (2 / 3); near(x ** 3 + y ** 3, 3 * a * x * y); near(a * y - x * x + 1, 1); A = c1(a); A2 = '' if a == 1 else '%d × ' % a
        q = NC + 'The curve C has equation\nx^3 + y^3 = %dxy' % (3 * a)
        parts = [('Show that\ndy/dx = (%sy - x^2)/(y^2 - %sx)' % (A, A), [['M1', 'differentiates y^3 to 3y^2 dy/dx'], ['M1', 'uses the product rule on %dxy' % (3 * a)], ['A1', '3x^2 + 3y^2 dy/dx = %dy + %dx dy/dx' % (3 * a, 3 * a)], ['A1*', 'collects the terms in dy/dx and divides, ' + SE]]),
                 ('The point P on C is not the origin, and the tangent to C at P is parallel to the x-axis. Find the exact coordinates of P, giving each one in the form %s2^k, where k is a rational number.' % A2, [['M1', '%sy = x^2' % A], ['M1', 'substitutes y = %s into the equation of C' % ('x^2' if a == 1 else '(x^2)/%d' % a)], ['A1', 'x^6 = %dx^3' % (2 * a ** 3)], ['A1', 'x = %s2^(1/3), as x ≠ 0' % A2], ['A1', 'y = %s2^(2/3)' % A2]])]
        near(x ** 6, 2 * a ** 3 * x ** 3)
        out.append(o1(q, parts, 'A tangent parallel to the x-axis means that the top of the fraction is 0. That gives a second equation, and the point must satisfy both it and the equation of the curve.'))
    return out

o2 = F.kind(IM, 'Parametric differentiation', 'tp_astroid', 1950, 'Spec 7.5 with 5.5 (a tangent whose length between the axes is constant)')
@F.fam
def f_o2():
    out = []
    for a in (2, 4, 6, 8, 10):
        t = .6; dx = -3 * a * cos(t) ** 2 * sin(t); dy = 3 * a * sin(t) ** 2 * cos(t); near(dy / dx, -tan(t)); near(a * sin(t) ** 3 + tan(t) * a * cos(t) ** 3, a * sin(t))
        q = NC + 'The curve C has parametric equations\nx = %d cos^3 t,  y = %d sin^3 t   0 < t < π/2\nThe point P lies on C, where t = p' % (a, a)
        parts = [('Show that the gradient of the tangent to C at P is -tan p', [['M1', 'dx/dt = -%d cos^2 t sin t and dy/dt = %d sin^2 t cos t' % (3 * a, 3 * a)], ['A1*', 'divides and cancels, ' + SE]]),
                 ('Show that an equation of the tangent to C at P is\ny = -x tan p + %d sin p' % a, [['M1', 'y - %d sin^3 p = -tan p (x - %d cos^3 p)' % (a, a)], ['M1', 'the constant term is %d sin^3 p + %d sin p cos^2 p' % (a, a)], ['A1*', '%d sin p (sin^2 p + cos^2 p) = %d sin p, ' % (a, a) + SE]]),
                 ('The tangent meets the x-axis at A and the y-axis at B. Prove that the length of AB does not depend on p, and state its value.', [['M1', 'A is (%d cos p, 0) and B is (0, %d sin p)' % (a, a)], ['A1', 'AB^2 = %d(cos^2 p + sin^2 p), so AB = %d for every value of p' % (a * a, a)]]),
                 ('Find a Cartesian equation of the curve on which the midpoint of AB lies as p varies.', [['M1', 'the midpoint is (%d cos p, %d sin p)' % (a // 2, a // 2)], ['A1', 'x^2 + y^2 = %d' % (a * a // 4)]])]
        for p in parts:
            for r in p[1]: r[1] = r[1].replace('(1 cos p, 1 sin p)', '(cos p, sin p)')
        out.append(o2(q, parts, 'The working looks heavy until sin squared plus cos squared appears. Look for that identity each time you have a cube and a product.'))
    return out

# ================================================================ 1.5.8
w1 = F.kind(TC, 'Periodic models', 'tp_clock_hands', 1935, 'Spec 5.9 with 5.1 (the distance between the hands of a clock)')
@F.fam
def f_w1():
    out = []
    for a, b, D in [(8, 6, 12), (12, 5, 15), (10, 7, 14), (15, 8, 20), (9, 6, 12)]:
        N, M = a * a + b * b, 2 * a * b; c = (N - D * D) / M; th = math.degrees(acos(c)); t = [th / 5.5, (360 - th) / 5.5]; assert t[1] < 65
        mt = 90 / 5.5; r90 = PI * 5.5 / 180
        q = 'The minute hand of a clock is %d cm long and the hour hand is %d cm long. At time t minutes after 12 noon, the distance between the tips of the hands is d cm.' % (a, b)
        parts = [('Show that the angle between the hands increases at 5.5° per minute after 12 noon.', [['M1', 'the minute hand turns through 6° each minute and the hour hand through 0.5°'], ['A1*', '6 - 0.5 = 5.5, ' + SE]]),
                 ('Hence show that\nd^2 = %d - %d cos(5.5t)°' % (N, M), [['B1*', 'uses the cosine rule with sides %d and %d and the angle (5.5t)°' % (a, b)]]),
                 ('Find the first two times after 12 noon at which d = %d, giving your answers to the nearest minute.' % D, [['M1', 'cos(5.5t)° = %s' % fr(R_(N - D * D, M))], ['A1', '5.5t = %s or 5.5t = %s' % (wk(th, 4), wk(360 - th, 4))], ['M1', 'divides by 5.5: t = %s and t = %s' % (wk(t[0], 4), wk(t[1], 4))], ['A1', '%s' % ' and '.join('12:%02d' % int(dp(v, 0)) if v < 59.4 else '1:%02d' % (int(dp(v, 0)) - 60) for v in t) + ' pm']]),
                 ('Find the time between one occasion when d is greatest and the next, giving your answer to the nearest second.', [['M1', '5.5t = 360'], ['A1', '65 minutes 27 seconds']])]
        out.append(w1(q, parts, 'What matters is the angle between the hands, so use the difference between their speeds. The two hands and the line between their tips make a triangle for the cosine rule.'))
    near(360 / 5.5 * 60, 65 * 60 + 27.27, 1e-4)
    return out
