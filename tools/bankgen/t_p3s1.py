"""Paper 3 Statistics 1 (26 Dec 2026): normal distribution, tests on a mean, binomial, approximations, binomial tests.
Each kind twins a real 9MA0/31 question (docs/papers/paper3-statistics.md), named in `source`. See docs/paper3-guide.md."""
import math
from scipy import integrate
from fillkit import Fill, fr, near
from sympy import Rational as R_
from p3kit import *

F = Fill(); RATE = F.RATE; register = F.register
NORM, BIN, SEL, LANG, BT, NT = '2.4.1 Normal distribution', '2.4.0 Binomial distribution', '2.4.2 Selecting distributions', '2.5.0 Language of hypothesis testing', '2.5.1 Binomial hypothesis test', '2.5.2 Normal hypothesis test'
FP, INV, FMS, APP = 'Finding probabilities', 'Inverse normal', 'Finding the mean or standard deviation', 'Approximations and modelling'
pc = lambda v: g_(v * 100)

# ================================================================ 2.4.1 Normal distribution
n1 = F.kind(NORM, INV, 'ps_norm_percentile', 1600, 'Oct 2021 Paper 31 Q5')
@F.fam
def f_n1():
    out = []
    for what, v, unit, m, s, p, lo, hi in [
            ('The wingspans of a species of butterfly', 'wingspan', 'mm', 62, 4.8, .02, 55, 70), ('The masses of eggs from a farm', 'mass', 'grams', 58, 5.2, .05, 50, 63),
            ('The lengths of telephone calls to a helpline', 'length', 'minutes', 14, 3.1, .01, 10, 18), ('The heights of sunflowers in a field', 'height', 'cm', 172, 11.5, .03, 160, 190),
            ('The amounts of water used by a washing machine in one cycle', 'amount', 'litres', 48, 2.6, .025, 45, 52), ('The speeds of cars passing a school', 'speed', 'km per hour', 44, 5.5, .04, 40, 50)]:
        k = N_inv(p, m, s); pb = N_lt(hi, m, s) - N_lt(lo, m, s); up = N_gt(hi, m, s); near(N_lt(k, m, s), p)
        q = '%s are normally distributed with\n- a mean of %s %s\n- a standard deviation of %s %s' % (what, g_(m), unit, g_(s), unit)
        parts = [('Given that %s%% of these %ss are less than k %s, find the value of k.' % (pc(p), v if v != 'mass' else 'masse', unit), [['M1', '(k - %s)/%s = %s, or uses the inverse normal with %s' % (g_(m), g_(s), d4(N_inv(p)), g_(p))], ['A1', 'k = awrt %s' % n3(k)]]),
                 ('Find the proportion that are between %s %s and %s %s.' % (g_(lo), unit, g_(hi), unit), [['B1', 'awrt %s' % n3(pb)]]),
                 ('One is selected at random from those that are more than %s %s.\nFind the probability that it is more than %s %s.' % (g_(lo), unit, g_(hi), unit), [['M1', 'P(X > %s) ÷ P(X > %s)' % (g_(hi), g_(lo))], ['A1', '%s ÷ %s = awrt %s' % (d4(up), d4(N_gt(lo, m, s)), n3(up / N_gt(lo, m, s)))]])]
        out.append(n1(q, parts, 'Part (a) works backwards from a small probability, so k has to be well below the mean. In part (c), being told it is more than %s makes that the new total.' % g_(lo)))
    return out

n2k = F.kind(NORM, FMS, 'ps_norm_show_sd', 1640, 'June 2022 Paper 31 Q2')
@F.fam
def f_n2():
    out = []
    for th, v, unit, m, cut, p, side, lo, hi, dp_ in [('bolts', 'diameter', 'mm', 12, 11.79, .04, 'less', 11.85, 12.2, 2), ('ribbons', 'length', 'cm', 90, 91.4, .08, 'more', 89, 92, 1), ('sacks of flour', 'mass', 'kg', 25, 24.62, .1, 'less', 24.8, 25.5, 1),
            ('candles', 'height', 'cm', 20, 20.33, .05, 'more', 19.8, 20.3, 1), ('tins of paint', 'volume', 'litres', 5.1, 5, .025, 'less', 5.05, 5.2, 2), ('floor tiles', 'width', 'cm', 30, 29.85, .07, 'less', 29.9, 30.1, 1)]:
        z = N_inv(p if side == 'less' else 1 - p); s = (cut - m) / z; S_ = half_up(s, dp_); s0 = float(S_); assert abs(s * 10 ** dp_ % 1 - .5) > .02
        pb = N_lt(hi, m, s0) - N_lt(lo, m, s0)
        q = 'A machine makes %s.\nThe %s of one of the %s, X %s, is normally distributed with\n- a mean of %s %s\n- a standard deviation of σ %s\nGiven that %s%% of the %s have a %s of %s than %s %s,' % (th, v, th, unit, g_(m), unit, unit, pc(p), th, v, side, g_(cut), unit)
        parts = [('show that σ = %s to %d decimal place%s.' % (S_, dp_, 's' if dp_ > 1 else ''), [['M1', '(%s - %s)/σ = %s' % (g_(cut), g_(m), d4(z))], ['A1*', 'σ = %s, which is %s to %d d.p.' % (half_up(s, dp_ + 2), S_, dp_)]]),
                 ('Using σ = %s, find the proportion of the %s that have a %s between %s %s and %s %s.' % (S_, th, v, g_(lo), unit, g_(hi), unit), [['B1', 'awrt %s' % n3(pb)]]),
                 ('A customer buys 3 of these %s, chosen at random. Find the probability that exactly 2 of them have a %s between %s %s and %s %s.' % (th, v, g_(lo), unit, g_(hi), unit), [['M1', '3 × %s^2 × (1 - %s)' % (n3(pb), n3(pb))], ['A1', 'awrt %s' % n3(3 * pb ** 2 * (1 - pb))]])]
        assert abs(3 * pb ** 2 * (1 - pb) - 3 * float(n3(pb)) ** 2 * (1 - float(n3(pb)))) < 1.5e-3
        out.append(n2k(q, parts, 'Use the z value, %s, not the probability, when you standardise. In a "show that", write σ to more places than the printed answer before you round.' % d4(z)))
    return out

n3k = F.kind(NORM, FP, 'ps_norm_two_events', 1670, 'June 2024 Paper 31 Q5')
@F.fam
def f_n3():
    out = []
    for grp, A, ua, ma, sa, ca, B_, ub, mb, sb, cb_txt, cb, ch in [
            ('a rowing club', 'the mass, W kg,', 'kg', 78, 7.5, 85, 'the time, T seconds, to row 2000 metres', 'seconds', 452, 21, '7 minutes', 420, ('has a mass of more than 85 kg', 'can row 2000 metres in less than 7 minutes')),
            ('a cycling club', 'the height, W cm,', 'cm', 176, 6.4, 180, 'the time, T minutes, to cycle 40 km', 'minutes', 71, 5.5, '1 hour', 60, ('is taller than 180 cm', 'can cycle 40 km in less than 1 hour')),
            ('a swimming squad', 'the arm span, W cm,', 'cm', 184, 7.2, 190, 'the time, T seconds, to swim 400 metres', 'seconds', 318, 16, '5 minutes', 300, ('has an arm span of more than 190 cm', 'can swim 400 metres in less than 5 minutes')),
            ('a climbing centre', 'the grip strength, W kg,', 'kg', 46, 8, 55, 'the time, T seconds, to finish the speed wall', 'seconds', 74, 11, '1 minute', 60, ('has a grip strength of more than 55 kg', 'can finish the speed wall in less than 1 minute')),
            ('an athletics squad', 'the mass, W kg,', 'kg', 64, 6, 70, 'the time, T minutes, to run 10 km', 'minutes', 68, 6.5, '1 hour', 60, ('has a mass of more than 70 kg', 'can run 10 km in less than 1 hour'))]:
        a, b = N_gt(ca, ma, sa), N_lt(cb, mb, sb); n = 5
        q = 'For the members of %s, %s is normally distributed with mean %s %s and standard deviation %s %s.\nFor the same members, %s is normally distributed with mean %s %s and standard deviation %s %s.' % (grp, A, g_(ma), ua, g_(sa), ua, B_, g_(mb), ub, g_(sb), ub)
        parts = [('Find the proportion of the members where W > %s' % g_(ca), [['B1', 'awrt %s' % n3(a)]]),
                 ('The coach wants to estimate the proportion of members for whom W > %s and who %s.\nState an assumption about W and T that the coach needs to make.' % (g_(ca), ch[1]), [['B1', 'W and T are independent']]),
                 ('Use this assumption to find the coach\'s estimate.', [['M1', 'P(T < %s) = %s' % (g_(cb), d4(b))], ['M1', 'multiplies: %s × %s' % (d4(a), d4(b))], ['A1', 'awrt %s' % n3(a * b)]]),
                 ('Give a reason why this assumption may not be suitable.', [['B1', 'for example, W may affect performance: bigger or stronger members may tend to be faster (or slower), so the two are linked']])]
        out.append(n3k(q, parts, 'Watch the units: %s is %s %s. You can only multiply the two probabilities because of the assumption in part (b).' % (cb_txt, g_(cb), ub)))
    return out

n4 = F.kind(NORM, FMS, 'ps_norm_mu_sigma', 1770, 'June 2025 Paper 31 Q5')
@F.fam
def f_n4():
    out = []
    for A, B_, v, unit, ma, sa, a, b, x1, p1, x2, p2 in [
            ('adult male penguins', 'adult female penguins', 'mass', 'kg', 36.5, 2.4, 34, 38, 30, .35, 33, .12), ('red apples', 'green apples', 'mass', 'grams', 152, 11, 140, 160, 130, .3, 150, .1),
            ('boys in Year 13', 'girls in Year 13', 'height', 'cm', 178, 6.6, 170, 175, 163, .4, 172, .08), ('trains from platform 1', 'trains from platform 2', 'journey time', 'minutes', 47, 3.5, 45, 50, 44, .25, 52, .15),
            ('oak leaves', 'beech leaves', 'length', 'mm', 98, 9.5, 90, 105, 60, .2, 78, .05), ('loaves from bakery A', 'loaves from bakery B', 'mass', 'grams', 806, 5.2, 800, 810, 795, .3, 805, .2)]:
        z1, z2 = N_inv(p1), N_inv(1 - p2); s = (x2 - x1) / (z2 - z1); m = x1 - z1 * s; near(N_lt(x1, m, s), p1); near(N_gt(x2, m, s), p2)
        pa = N_lt(b, ma, sa) - N_lt(a, ma, sa); mid = 1 - p1 - p2
        q = 'The %ss of %s are normally distributed with a mean of %s %s and a standard deviation of %s %s.' % (v if v != 'mass' else 'masse', A, g_(ma), unit, g_(sa), unit)
        parts = [('Find the probability that the %s of one of the %s, chosen at random, is between %s %s and %s %s.' % (v, A, g_(a), unit, g_(b), unit), [['B1', 'awrt %s' % n3(pa)]]),
                 ('The %ss of %s are normally distributed with a mean of μ %s and a standard deviation of σ %s.\nGiven that %s%% of these are less than %s %s and %s%% are more than %s %s, find the value of μ and the value of σ.\nShow your working clearly.' % (v if v != 'mass' else 'masse', B_, unit, unit, pc(p1), g_(x1), unit, pc(p2), g_(x2), unit),
                  [['M1', '(%s - μ)/σ = %s' % (g_(x1), d4(z1))], ['M1', '(%s - μ)/σ = %s' % (g_(x2), d4(z2))], ['dM1', 'subtracts: %s = %sσ' % (g_(x2 - x1), d4(z2 - z1))], ['A1', 'σ = awrt %s' % n3(s)], ['A1', 'μ = awrt %s' % n3(m)]]),
                 ('One of the %s and one of the %s are chosen at random.\nFind the probability that the first has a %s between %s %s and %s %s, and the second has a %s between %s %s and %s %s.' % (A, B_, v, g_(a), unit, g_(b), unit, v, g_(x1), unit, g_(x2), unit),
                  [['M1', 'P(%s < Y < %s) = 1 - %s - %s = %s' % (g_(x1), g_(x2), g_(p1), g_(p2), g_(mid))], ['M1', '%s × %s' % (d4(pa), g_(mid))], ['A1', 'awrt %s' % n3(pa * mid)]])]
        out.append(n4(q, parts, 'A sketch tells you the signs: %s cuts off the bottom %s%%, so its z value is negative. Part (c) needs no new normal calculation, because the percentages in part (b) already give the middle.' % (g_(x1), pc(p1))))
    return out

n5 = F.kind(NORM, FP, 'ps_norm_given_between', 1770, 'Oct 2021 Paper 31 Q5')
@F.fam
def f_n5():
    out = []
    for th, v, unit, m, s, a, b, c, t1, t2 in [
            ('A shop sells bags of sugar', 'mass', 'grams', 505, 4.2, 498, 512, 503, 'A bag is put on the shelf only if its mass is between 498 grams and 512 grams.', 'bag on the shelf'),
            ('A factory makes metal pins', 'length', 'mm', 30, .25, 29.6, 30.5, 30.1, 'A pin passes its inspection only if its length is between 29.6 mm and 30.5 mm.', 'pin that passes'),
            ('A farm grows cucumbers', 'length', 'cm', 28.5, 3.4, 24, 33, 31, 'A cucumber is sent to a supermarket only if its length is between 24 cm and 33 cm.', 'cucumber sent to the supermarket'),
            ('A company tests light bulbs', 'lifetime', 'hours', 1200, 95, 1050, 1400, 1300, 'A bulb is labelled as standard if its lifetime is between 1050 hours and 1400 hours.', 'standard bulb'),
            ('An airline weighs suitcases', 'mass', 'kg', 19.2, 2.7, 14, 23, 20, 'A suitcase is charged at the normal rate if its mass is between 14 kg and 23 kg.', 'suitcase charged at the normal rate')]:
        tot = N_lt(b, m, s) - N_lt(a, m, s); top = N_lt(b, m, s) - N_lt(c, m, s); r = top / tot
        k = N_inv(N_lt(a, m, s) + tot * .25, m, s)
        q = '%s.\nThe %s, X %s, of one of these is modelled by X ~ N(%s, %s^2)\n%s' % (th, v, unit, g_(m), g_(s), t1)
        parts = [('Find P(%s < X < %s).' % (g_(a), g_(b)), [['B1', 'awrt %s' % n3(tot)]]),
                 ('Find the probability that the %s of a randomly chosen %s is more than %s %s.' % (v, t2, g_(c), unit), [['M1', 'uses P(X > %s | %s < X < %s)' % (g_(c), g_(a), g_(b))], ['M1', 'P(%s < X < %s) ÷ P(%s < X < %s)' % (g_(c), g_(b), g_(a), g_(b))], ['A1', '%s ÷ %s' % (d4(top), d4(tot))], ['A1', 'awrt %s' % n3(r)]]),
                 ('Two of these, each a %s, are chosen at random. Find the probability that exactly one of them is more than %s %s.' % (t2, g_(c), unit), [['M1', '2 × %s × (1 - %s)' % (n3(r), n3(r))], ['A1', 'awrt %s' % n3(2 * r * (1 - r))]])]
        assert abs(2 * r * (1 - r) - 2 * float(n3(r)) * (1 - float(n3(r)))) < 9e-4
        out.append(n5(q, parts, 'The top of the fraction is only the overlap, between %s and %s, not everything above %s. That is the slip most students make here.' % (g_(c), g_(b), g_(c))))
    return out

n6 = F.kind(NORM, APP, 'ps_norm_profit', 1810, 'June 2022 Paper 31 Q2')
@F.fam
def f_n6():
    out = []
    for th, one, v, unit, m, s, lo, hi, cost, scrap, sell, fix, n, cur in [
            ('cakes', 'cake', 'mass', 'grams', 400, 9, 388, 415, 60, 20, 180, 15, 200, 'p'), ('candles', 'candle', 'height', 'cm', 15, .4, 14.4, 15.5, 45, 10, 125, 12, 400, 'p'),
            ('wooden shelves', 'shelf', 'length', 'cm', 80, .5, 79.2, 80.6, 250, 80, 700, 60, 300, 'p'), ('glass rods', 'rod', 'length', 'cm', 12, .08, 11.9, 12.1, 30, 4, 95, 18, 600, 'p'), ('bars of soap', 'bar', 'mass', 'grams', 100, 2.5, 96, 104, 35, 8, 110, 9, 500, 'p')]:
        p1, p3 = N_lt(lo, m, s), N_gt(hi, m, s); p2 = 1 - p1 - p3; e = p1 * scrap + p2 * sell + p3 * (sell - fix) - cost; tot = e * n / 100; assert abs(tot % 1 - .5) > .03
        q = 'A company makes %s.\nThe %s of a %s, X %s, is normally distributed with\n- a mean of %s %s\n- a standard deviation of %s %s\nIt costs %dp to make each %s.\nA %s\n- where X < %s is sold for scrap for %dp\n- where %s ≤ X ≤ %s is sold for £%.2f\n- where X > %s is trimmed for an extra cost of %dp and then sold for £%.2f' % (th, v, one, unit, g_(m), unit, g_(s), unit, cost, one, one, g_(lo), scrap, g_(lo), g_(hi), sell / 100, g_(hi), fix, sell / 100)
        parts = [('Find the proportion of the %s that are sold for scrap.' % th, [['B1', 'awrt %s' % n3(p1)]]),
                 ('Calculate the expected profit per %d of the %s.\nGive your answer to the nearest pound.' % (n, th), [['B1', 'P(X > %s) = %s and P(%s ≤ X ≤ %s) = %s' % (g_(hi), d4(p3), g_(lo), g_(hi), d4(p2))], ['M1', 'profits on one of each: %dp, %dp and %dp' % (scrap - cost, sell - cost, sell - fix - cost)],
                  ['M1', 'multiplies each by its probability and adds: %s × (%d) + %s × %d + %s × %d' % (d4(p1), scrap - cost, d4(p2), sell - cost, d4(p3), sell - fix - cost)], ['M1', 'multiplies by %d' % n], ['A1', '£%d' % round(tot)]]),
                 ('State one assumption you have made about sales in part (b).', [['B1', 'all of the %s are sold' % th]])]
        out.append(n6(q, parts, 'Work out the profit on one of each kind first, including the loss on scrap. Then it is just probability times profit, added up.'))
    return out

n7 = F.kind(NORM, INV, 'ps_norm_interpercentile', 1730, 'June 2019 Paper 31 Q2')
@F.fam
def f_n7():
    out = []
    for ctx, v, unit, n, mean, sd, p, obs in [('the daily mean temperature, x °C, at a weather station', 'temperature', '°C', 60, 15.3, 3.2, 10, 8.4), ('the time, x minutes, that patients waited at a clinic', 'waiting time', 'minutes', 50, 24, 6.5, 5, 28.7), ('the daily mean pressure, x hPa, at an airfield', 'pressure', 'hPa', 80, 1014, 8.1, 20, 13.9),
            ('the length, x mm, of fish caught in a lake', 'length', 'mm', 40, 215, 26, 10, 66), ('the speed, x km per hour, of the wind at the top of a hill', 'speed', 'km per hour', 90, 31, 7.4, 15, 21)]:
        sxx = n * sd * sd; z = N_inv(1 - p / 100); lo, hi = mean - z * sd, mean + z * sd; ipr = 2 * z * sd; inside = 1 - 2 * p / 100
        q = 'A student records %s, for a random sample of %d.\nThe results are summarised by\nΣx = %s     S_(xx) = %s' % (ctx, n, g_(n * mean) if n * mean < 1e6 else '%d' % (n * mean), ('%.1f' % sxx).rstrip('0').rstrip('.'))
        parts = [('Show that the standard deviation is %s %s.' % (g_(sd), unit), [['B1*', '√(%s/%d) = %s' % (('%.1f' % sxx).rstrip('0').rstrip('.'), n, g_(sd))]]),
                 ('The student models this %s by a normal distribution with the mean and standard deviation of the sample.\nUsing this model, calculate the %dth to %dth interpercentile range.' % (v, p, 100 - p), [['M1', 'finds one percentile, for example %s + %s × %s = %s' % (g_(mean), d4(z), g_(sd), half_up(hi, 2))], ['M1', 'subtracts: %s - %s' % (half_up(hi, 2), half_up(lo, 2))], ['A1', 'awrt %s %s' % (n3(ipr), unit)]]),
                 ('In the sample, the %dth to %dth interpercentile range is %s %s.\nComment on the suitability of the model in the light of this information.' % (p, 100 - p, g_(obs), unit), [['B1', '%s is %s %s, so the model %s' % (g_(obs), 'close to' if abs(obs - ipr) / ipr < .06 else 'much greater than' if obs > ipr else 'not close to', n3(ipr), 'may be suitable' if abs(obs - ipr) / ipr < .06 else 'may not be suitable')]])]
        assert abs(obs - ipr) / ipr < .06 or abs(obs - ipr) / ipr > .25, (obs, ipr)
        out.append(n7(q, parts, 'S_(xx) is already the sum of the squared distances from the mean, so you only divide by n and take the root. Interpercentile range means subtract, like the interquartile range.'))
    return out

n8 = F.kind(NORM, FP, 'ps_norm_lifetime', 1940, 'June 2018 Paper 3 Q5')
@F.fam
def f_n8():
    out = []
    for th, thing, one, m, s, a, b, k, r in [('A torch needs 3 batteries', 'batteries', 'battery', 25, 7, 20, 26, 3, 1), ('A garden light needs 4 bulbs', 'bulbs', 'bulb', 60, 20, 50, 60, 4, 2), ('A drone needs 4 motors', 'motors', 'motor', 90, 28, 80, 100, 4, 2), ('A pump needs 3 filters', 'filters', 'filter', 40, 14, 35, 42, 3, 1), ('A scoreboard needs 5 lamps', 'lamps', 'lamp', 120, 38, 100, 115, 5, 3)]:
        pa, pb = N_gt(a, m, s), N_gt(b, m, s); c = pb / pa; ex = b - a; pn = N_gt(ex, m, s); assert .9 < pn < .9999, pn; old = k - r
        A1, A2 = c ** k, c ** old * pn ** r; num_ = {1: 'one', 2: 'two', 3: 'three'}
        q = 'The lifetime, L hours, of a type of %s has a normal distribution with mean %d hours and standard deviation %d hours.\n%s and stops working when any one of them reaches the end of its lifetime.' % (one, m, s, th)
        w = th.split(' ', 1)[1].split(' needs')[0]
        parts = [('Find the probability that a randomly selected %s will last for longer than %d hours.' % (one, a), [['B1', 'awrt %s' % n3(pa)]]),
                 ('The %s starts with %d new %s and has been used for %d hours. It is still working, and is needed for another %d hours.\nFind the probability that the %s will not stop working during these %d hours.' % (w, k, thing, a, ex, w, ex),
                  [['M1', 'needs P(L > %d | L > %d)' % (b, a)], ['M1', 'P(L > %d) ÷ P(L > %d) = %s ÷ %s' % (b, a, d4(pb), d4(pa))], ['A1', 'awrt %s' % n3(c)], ['M1', 'raises this to the power %d' % k], ['A1', 'awrt %s' % n3(A1)]]),
                 ('Instead, after the first %d hours, %s of the %s, chosen at random, %s replaced with new ones.\nShow that the probability that the %s will not stop working during the next %d hours is now %s to 3 significant figures.' % (a, num_[r], thing, 'is' if r == 1 else 'are', w, ex, n3(A2)),
                  [['M1', 'P(L > %d) = %s for a new one' % (ex, d4(pn))], ['M1', '%s%s × %s%s' % (d4(c), '^%d' % old if old > 1 else '', d4(pn), '^%d' % r if r > 1 else '')], ['A1*', '%s, which is %s to 3 significant figures' % (half_up(A2, 5), n3(A2))]])]
        out.append(n8(q, parts, 'The old ones have already lasted %d hours, so each needs a conditional probability. The new ones start from zero, so they only need to last %d hours.' % (a, ex)))
    return out

n9 = F.kind(NORM, INV, 'ps_norm_cut_off', 1960, 'Oct 2020 Paper 31 Q5')
@F.fam
def f_n9():
    out = []
    for ctx, v, m, s, c, unit, who in [('time, T minutes, that a customer spends on the phone to a bank', 'call', 6, 3.8, 1.5, 'minutes', 'The bank'), ('time, T minutes, that a vet spends on an appointment', 'appointment', 12, 7.1, 4, 'minutes', 'The vet'), ('distance, T km, of a delivery made by a van', 'delivery', 9, 5.4, 2, 'km', 'The company'),
            ('time, T hours, that a visitor stays in a car park', 'visit', 3, 1.8, .5, 'hours', 'The car park'), ('time, T minutes, that a student takes to finish a quiz', 'quiz', 8, 4.6, 3, 'minutes', 'The teacher')]:
        pc_, p0 = N_lt(c, m, s), N_gt(0, m, s); con = (pc_ - (1 - p0)) / p0; half = N_gt(c, m, s) / 2; med = N_inv(1 - half, m, s); near(N_gt(med, m, s) * 2, 1 - pc_)
        q = 'The %s is modelled by the normal distribution T ~ N(%s, %s^2)' % (ctx, g_(m), g_(s))
        parts = [('Using this model, find P(T < %s).' % g_(c), [['B1', 'awrt %s' % n3(pc_)]]),
                 ('Find P(T < %s | T > 0).' % g_(c), [['M1', 'P(0 < T < %s) ÷ P(T > 0)' % g_(c)], ['A1', '%s ÷ %s' % (d4(pc_ - 1 + p0), d4(p0))], ['A1', 'awrt %s' % n3(con)]]),
                 ('Hence explain why this normal distribution may not be a good model for T.', [['B1', 'the answers to (a) and (b) are quite different, because the model gives a probability of about %s to negative values of T, which are impossible' % n2(1 - p0)]]),
                 ('%s decides to use a refined model that only includes values of T > %s\nFind the median of T using this refined model, giving your answer in %s correct to one decimal place.' % (who, g_(c), unit),
                  [['M1', 'P(T > %s) = %s' % (g_(c), d4(1 - pc_))], ['M1', 'the median t has half of this above it: P(T > t) = %s' % d4(half)], ['A1', 'so P(T < t) = %s' % d4(1 - half)], ['M1', '(t - %s)/%s = %s' % (g_(m), g_(s), d4(N_inv(1 - half)))], ['A1', 't = %s' % half_up(med, 1)]])]
        assert abs(med * 10 % 1 - .5) > .03
        out.append(n9(q, parts, 'The refined model throws away everything below %s and shares the rest out again. So the median cuts P(T > %s) in half, not the whole curve. Sketch it and mark the two equal areas.' % (g_(c), g_(c))))
    return out

n10 = F.kind(NORM, FMS, 'ps_norm_k_then_approx', 1930, 'June 2019 Paper 31 Q5')
@F.fam
def f_n10():
    out = []
    for th, v, unit, m, a, pa, mid, n, frac, fw in [('cartons of milk', 'volume of milk, V ml, in a carton', 'ml', 1010, 1003, .12, .5, 150, .5, 'fewer than half'), ('packets of crisps', 'mass of crisps, V grams, in a packet', 'grams', 26, 25.2, .2, .35, 240, 1 / 3, 'fewer than a third'), ('jars of jam', 'mass of jam, V grams, in a jar', 'grams', 344, 340, .1, .55, 180, .6, 'more than 60%'),
            ('tubes of toothpaste', 'volume of toothpaste, V ml, in a tube', 'ml', 76, 75.1, .15, .3, 200, .25, 'fewer than a quarter'), ('sachets of coffee', 'mass of coffee, V grams, in a sachet', 'grams', 2.1, 2.02, .05, .4, 250, .44, 'more than 44%')]:
        s = (a - m) / N_inv(pa); k = N_inv(pa + mid, m, s); near(N_lt(k, m, s) - N_lt(a, m, s), mid); d = 2 if m < 100 else 1; assert abs(k * 10 ** d % 1 - .5) > .03
        mu, sd = n * mid, math.sqrt(n * mid * (1 - mid)); c = round(n * frac); less = fw.startswith('fewer'); lim = c - .5 if less else c + .5; pr = N_lt(lim, mu, sd) if less else N_gt(lim, mu, sd); assert .02 < pr < .98
        q = 'A machine fills %s.\nThe %s, follows a normal distribution with mean %s %s\nGiven that %s%% of the %s contain less than %s %s,' % (th, v, g_(m), unit, pc(pa), th, g_(a), unit)
        parts = [('find, to %d decimal place%s, the value of k such that P(%s < V < k) = %s' % (d, 's' if d > 1 else '', g_(a), g_(mid)), [['M1', '(%s - %s)/σ = %s' % (g_(a), g_(m), d4(N_inv(pa)))], ['A1', 'σ = awrt %s' % n3(s)], ['M1', 'P(V < k) = %s + %s = %s' % (g_(pa), g_(mid), g_(pa + mid))], ['M1', '(k - %s)/%s = %s' % (g_(m), n3(s), d4(N_inv(pa + mid)))], ['A1', 'k = %s' % half_up(k, d)]]),
                 ('A random sample of %d of these %s is taken.\nUsing a normal approximation, find the probability that %s of them contain between %s %s and k %s.' % (n, th, fw, g_(a), unit, unit), [['B1', 'uses N(%s, %s)' % (g_(mu), g_(n * mid * (1 - mid)))], ['M1', 'continuity correction: P(Y %s %s)' % ('<' if less else '>', g_(lim))], ['A1', 'awrt %s' % n3(pr)]])]
        out.append(n10(q, parts, 'k is not found from %s directly. You need everything below it, which is %s + %s. In part (b) the count is binomial with p = %s, so the continuity correction belongs there and not in part (a).' % (g_(mid), g_(pa), g_(mid), g_(mid))))
    return out

n11 = F.kind(NORM, APP, 'ps_norm_set_machine', 1920, 'Spec 4.2 with 4.1 (choosing a mean so that few fail, then a sample; layout of June 2022 Paper 31 Q2)')
@F.fam
def f_n11():
    out = []
    for th, one, v, unit, lab_, s, p, m2, k, n in [('bottles of water', 'bottle', 'volume', 'ml', 500, 3.5, .01, 505, 2, 60), ('bags of rice', 'bag', 'mass', 'grams', 1000, 8, .02, 1012, 5, 80), ('tubs of ice cream', 'tub', 'volume', 'ml', 900, 6, .015, 910, 4, 50), ('sacks of compost', 'sack', 'volume', 'litres', 40, .9, .025, 41.5, 4, 75), ('cans of soup', 'can', 'mass', 'grams', 400, 4.2, .005, 409, 2, 90)]:
        mu = lab_ - N_inv(p) * s; p2 = N_lt(lab_, m2, s); pr = 1 - bc(k - 1, n, p2); smax = (lab_ - m2) / N_inv(p); assert .03 < pr < .97 and p2 > p
        q = 'A machine fills %s that are labelled %s %s.\nThe %s put into each %s is normally distributed with standard deviation %s %s. The mean can be changed by the operator.\nA %s is underfilled if it contains less than %s %s.' % (th, g_(lab_), unit, v, one, g_(s), unit, one, g_(lab_), unit)
        parts = [('Find the smallest mean that the operator can use if at most %s%% of the %s are to be underfilled.' % (pc(p), th), [['M1', '(%s - μ)/%s = %s' % (g_(lab_), g_(s), d4(N_inv(p)))], ['A1', 'μ = %s %s (or awrt %s)' % (half_up(mu, 1), unit, half_up(mu, 2))]]),
                 ('The operator sets the mean to %s %s.\nA random sample of %d of the %s is taken. Find the probability that at least %d of them are underfilled.' % (g_(m2), unit, n, th, k), [['B1', 'P(underfilled) = %s' % d4(p2)], ['M1', 'uses B(%d, %s)' % (n, d4(p2))], ['M1', 'P(Y ≥ %d) = 1 - P(Y ≤ %d)' % (k, k - 1)], ['A1', 'awrt %s' % n2(pr)]]),
                 ('The company buys a new machine and keeps the mean at %s %s.\nFind the greatest standard deviation the new machine can have if at most %s%% of the %s are to be underfilled.' % (g_(m2), unit, pc(p), th), [['M1', '(%s - %s)/σ = %s' % (g_(lab_), g_(m2), d4(N_inv(p)))], ['A1', 'σ = awrt %s %s' % (n3(smax), unit)]]),
                 ('Give one reason why the company might prefer a new machine to a higher mean.', [['B1', 'a higher mean gives away more in every %s, which costs money each time' % one]])]
        assert abs(pr - (1 - bc(k - 1, n, float(d4(p2))))) < .004
        out.append(n11(q, parts, 'The same z value, %s, is used twice: once to find a mean with σ fixed and once to find σ with the mean fixed. Part (b) counts bottles, so it is binomial.'.replace('bottles', th) % d4(N_inv(p))))
    return out

# ================================================================ 2.5.2 Tests on a mean
def mean_test(m, s, n, xb, tail, a, claim, sup=True):
    """scheme rows for a test on a mean. tail: '<', '>' or 'two'"""
    se = s / math.sqrt(n); lo = xb < m; p = N_lt(xb, m, se) if lo else N_gt(xb, m, se); lev = a / 2 if tail == 'two' else a; rej = fair(p, lev)
    return p, rej, [['B1', 'H0: μ = %s, H1: μ %s %s' % (g_(m), '≠' if tail == 'two' else tail, g_(m))], ['M1', 'uses X̄ ~ N(%s, (%s/√%d)^2)' % (g_(m), g_(s), n)], ['A1', 'P(X̄ %s %s) = %s (or z = %s)' % ('<' if lo else '>', g_(xb), d4(p), half_up((xb - m) / se, 2))],
                    ['A1', '%s: there is %s %s' % (cmpr(d4(p), g_(lev), rej), evid(rej), claim)]]

CT = [('A coffee machine', 'the amount of coffee, in ml, put into a cup', 'the mean amount of coffee', 200, 4.5, 'less', 25, 198.2, 5), ('A bus company', 'the time, in minutes, for a journey', 'the mean journey time', 38, 5, 'more', 30, 39.1, 5), ('A farmer', 'the mass, in kg, of a sack of potatoes', 'the mean mass', 25, .8, 'less', 16, 24.55, 1),
      ('A gym', 'the time, in minutes, that a member stays', 'the mean time', 54, 12, 'more', 40, 57.9, 5), ('A factory', 'the breaking strength, in newtons, of a cable', 'the mean breaking strength', 850, 32, 'less', 36, 841.5, 5), ('An online shop', 'the delivery time, in hours,', 'the mean delivery time', 47, 9, 'more', 50, 49.6, 1)]
t1 = F.kind(NT, 'Testing a mean', 'ps_ntest_one', 1640, 'Oct 2020 Paper 31 Q5')
@F.fam
def f_t1():
    out = []
    for who, v, cl, m, s, dr, n, xb, al in CT:
        gt = dr == 'more'; c = m + s if gt else m - 1.2 * s; p0 = N_gt(c, m, s) if gt else N_lt(c, m, s)
        p, rej, rows = mean_test(m, s, n, xb, '>' if gt else '<', al / 100, 'that %s is %s than %s' % (cl, dr, g_(m)))
        q = '%s claims that %s can be modelled by a normal distribution with a mean of %s and a standard deviation of %s' % (who, v, g_(m), g_(s)) if not v.endswith(',') else '%s claims that %s can be modelled by a normal distribution with a mean of %s and a standard deviation of %s' % (who, v[:-1], g_(m), g_(s))
        parts = [('Using this model, find the probability that a randomly chosen value is %s than %s' % (dr, g_(c)), [['B1', 'awrt %s' % n3(p0)]]),
                 ('An inspector believes that %s is %s than %s\nA random sample of %d is taken, and the sample mean is %s\nAssuming that the standard deviation is %s, use a suitable test to assess the inspector\'s belief.\n%s' % (cl, dr, g_(m), n, g_(xb), g_(s), STEPS % al), rows),
                 ('State the probability of wrongly rejecting the null hypothesis in this test.', [['B1', '%s' % g_(al / 100)]])]
        out.append(t1(q, parts, 'The test is about the sample mean, so the standard deviation is %s ÷ √%d. Always work out the probability as if H0 is true, with %s as the mean.' % (g_(s), n, g_(m))))
    return out

t2 = F.kind(NT, 'Testing a mean', 'ps_ntest_two_p', 1750, 'June 2023 Paper 31 Q4')
@F.fam
def f_t2():
    out = []
    for A, B_, v, unit, m, s, x0, n, xb, al in [('oak trees in forest A', 'oak trees in forest B', 'height', 'metres', 21.4, 3.2, 25, 48, 20.4, 5), ('adult badgers in region A', 'adult badgers in region B', 'mass', 'kg', 10.8, 1.5, 13, 36, 11.4, 5), ('workers at company A', 'workers at company B', 'journey time', 'minutes', 34.5, 8.4, 45, 60, 36.1, 10),
            ('strawberries from farm A', 'strawberries from farm B', 'mass', 'grams', 18.2, 2.9, 22, 45, 17.3, 1), ('runners in club A', 'runners in club B', 'resting heart rate', 'beats per minute', 58, 6.5, 65, 50, 59.7, 5), ('shells on beach A', 'shells on beach B', 'length', 'mm', 42.6, 5.1, 50, 64, 41.2, 5)]:
        p, rej, rows = mean_test(m, s, n, xb, 'two', al / 100, 'that the mean %s of %s is different from %s' % (v, B_, g_(m)))
        q = 'The %s of %s is normally distributed with a mean of %s %s and a standard deviation of %s %s.' % (v, A, g_(m), unit, g_(s), unit)
        parts = [('Find the proportion of %s with a %s of more than %s %s.' % (A, v, g_(x0), unit), [['B1', 'awrt %s' % n3(N_gt(x0, m, s))]]),
                 ('A student claims that the mean %s of %s is different from that of %s.\nA random sample of %d of the %s has a mean %s of %s %s.\nThe student assumes that the standard deviation is %s %s for both.\nUse a suitable test to assess the student\'s claim.\n%s' % (v, B_, A, n, B_, v, g_(xb), unit, g_(s), unit, STEPS % al), rows),
                 ('Find the p-value for the test in part (b).', [['B1', '2 × %s = awrt %s' % (d4(p), n3(2 * p))]])]
        out.append(t2(q, parts, '"Different" means two-tailed, so each tail gets half of %d%%. The p-value counts both tails, so it is double the probability in part (b) and is compared with the whole %d%%.' % (al, al)))
    return out

t3 = F.kind(NT, 'Critical regions for the mean', 'ps_ntest_region', 1760, 'Spec 5.3 (critical region for a sample mean; wording of Oct 2021 Paper 31 Q5)')
@F.fam
def f_t3():
    out = []
    for th, v, unit, m, s, n, dr, al, xb, m1 in [('bags of cement', 'mass', 'kg', 25, .6, 20, 'less', 5, 24.81, 24.7), ('light bulbs', 'lifetime', 'hours', 1500, 85, 25, 'more', 5, 1524, 1540), ('steel wires', 'diameter', 'mm', 2.4, .09, 30, 'different', 5, 2.43, 0), ('cartons of juice', 'volume', 'ml', 330, 4, 16, 'different', 10, 327.9, 0), ('batteries', 'lifetime', 'hours', 40, 3.6, 36, 'more', 1, 41.6, 42)]:
        se = s / math.sqrt(n); a = al / 100; two = dr == 'different'; d = 2 if m >= 20 else 3
        z = N_inv(1 - (a / 2 if two else a)); c1, c2 = m - z * se, m + z * se; f = lambda x: half_up(x, d)
        reg = 'X̄ < %s or X̄ > %s' % (f(c1), f(c2)) if two else ('X̄ < %s' % f(c1) if dr == 'less' else 'X̄ > %s' % f(c2)); inn = xb < c1 or xb > c2 if two else xb < c1 if dr == 'less' else xb > c2
        assert min(abs(xb - c1), abs(xb - c2)) > .04 * se
        q = 'The %s of %s made by a company, X %s, is normally distributed with standard deviation %s %s.\nThe company claims that the mean is %s %s.\nA quality manager believes that the mean is %s %s and takes a random sample of %d of the %s.' % (v, th, unit, g_(s), unit, g_(m), unit, dr + (' from' if two else ' than'), g_(m), n, th)
        parts = [('State suitable hypotheses for a test of the manager\'s belief.', [['B1', 'H0: μ = %s, H1: μ %s %s' % (g_(m), '≠' if two else '<' if dr == 'less' else '>', g_(m))]]),
                 ('Using a %d%% level of significance, find the critical region for the sample mean X̄' % al, [['M1', 'uses X̄ ~ N(%s, (%s/√%d)^2)' % (g_(m), g_(s), n)], ['M1', '(x - %s)/(%s/√%d) = %s%s' % (g_(m), g_(s), n, '±' if two else '-' if dr == 'less' else '', d4(z))], ['A1', reg] + ([] if True else [])]),
                 ('The mean of the sample is %s %s.\nComment on the manager\'s belief.' % (g_(xb), unit), [['B1ft', '%s is %sin the critical region, so there is %s to support the manager\'s belief that the mean %s is %s %s %s' % (g_(xb), '' if inn else 'not ', evid(inn), v, dr, 'from' if two else 'than', g_(m) + ' ' + unit)]])]
        if not two:
            bt = N_gt(c1, m1, se) if dr == 'less' else N_lt(c2, m1, se)
            parts.append(('In fact the mean is %s %s.\nFind the probability that a sample of this size would not lead to the null hypothesis being rejected.' % (g_(m1), unit), [['M1', 'P(X̄ %s %s) using a mean of %s' % ('>' if dr == 'less' else '<', f(c1 if dr == 'less' else c2), g_(m1))], ['A1', 'awrt %s' % n2(bt)]]))
        out.append(t3(q, parts, 'A critical region is a set of values of X̄, not a probability. Find it once, and any sample mean can be tested just by looking at which side it falls.'))
    return out

t4 = F.kind(NT, 'Testing a mean', 'ps_ntest_after_change', 1720, 'June 2019 Paper 31 Q5')
@F.fam
def f_t4():
    out = []
    for th, v, unit, m, c, p, s2, dr, n, xb, al, ch in [('a machine that fills bags of nuts', 'mass of nuts in a bag', 'grams', 150, 146, .08, 2.1, 'less', 20, 149.1, 5, 'The machine is serviced'), ('an oven that bakes loaves', 'mass of a loaf', 'grams', 800, 815, .1, 9.5, 'more', 25, 803.6, 5, 'The recipe is changed'),
            ('a printer', 'time to print a page', 'seconds', 6.2, 7, .05, .4, 'less', 30, 6.05, 1, 'The printer is given new software'), ('a tap in a factory', 'volume of water used in a wash', 'ml', 420, 390, .12, 20, 'less', 40, 414.5, 5, 'A new tap is fitted'), ('a type of car', 'distance travelled on one charge', 'km', 310, 340, .06, 17, 'more', 24, 316.8, 5, 'The battery is redesigned')]:
        gt = c > m; s1 = (c - m) / N_inv(1 - p if gt else p); P, rej, rows = mean_test(m, s2, n, xb, '>' if dr == 'more' else '<', al / 100, 'that the mean %s is %s than %s %s' % (v, dr, g_(m), unit))
        q = 'For %s, the %s is normally distributed with a mean of %s %s.\nThe probability that a value is %s than %s %s is %s' % (th, v, g_(m), unit, 'more' if gt else 'less', g_(c), unit, g_(p))
        parts = [('Find the standard deviation.', [['M1', '(%s - %s)/σ = %s' % (g_(c), g_(m), d4(N_inv(1 - p if gt else p)))], ['A1', 'σ = awrt %s' % n3(s1)]]),
                 ('%s, and the standard deviation is now %s %s.\nThe manager believes that the mean is now %s than %s %s.\nA random sample of %d values has a mean of %s %s.\nTest the manager\'s belief at the %d%% level of significance.\nYou should state your hypotheses clearly.' % (ch, g_(s2), unit, dr, g_(m), unit, n, g_(xb), unit, al), rows),
                 ('State one assumption about the distribution that you have made in part (b).', [['B1', 'the %s is still normally distributed after the change' % v]])]
        out.append(t4(q, parts, 'Two standard deviations appear in this question. Part (b) uses the new one, %s, and divides it by √%d.' % (g_(s2), n)))
    return out

t5 = F.kind(NT, 'Critical regions for the mean', 'ps_ntest_size', 1840, 'Spec 5.3 with 4.2 (smallest sample that would be significant; wording of June 2023 Paper 31 Q4)')
@F.fam
def f_t5():
    out = []
    for v, unit, m, s, dr, n, xb, al in [('the time taken to serve a customer', 'seconds', 95, 22, 'more', 20, 101, 5), ('the mass of a letter', 'grams', 24, 5, 'less', 25, 22.7, 5), ('the length of a film', 'minutes', 104, 15, 'more', 18, 108, 5), ('the life of a tyre', 'thousand km', 45, 6.2, 'less', 15, 43.2, 1), ('the height of a wave', 'cm', 68, 14, 'more', 30, 72, 2.5)]:
        a = al / 100; p, rej, rows = mean_test(m, s, n, xb, '>' if dr == 'more' else '<', a, 'that the mean of %s is %s than %s %s' % (v, dr, g_(m), unit)); assert not rej
        z = N_inv(1 - a); d = abs(xb - m); x = (z * s / d) ** 2; N = math.floor(x) + 1; pf = lambda k: N_gt(d, 0, s / math.sqrt(k)); assert pf(N) < a < pf(N - 1)
        q = 'It is known that %s has a normal distribution with standard deviation %s %s.\nThe mean is thought to be %s %s, but a researcher believes that it is %s than this.\nA random sample of %d values has a mean of %s %s.' % (v, g_(s), unit, g_(m), unit, dr, n, g_(xb), unit)
        parts = [('Test the researcher\'s belief.\n%s' % (STEPS % g_(al)), rows),
                 ('A second researcher takes a larger random sample of n values and finds the same sample mean.\nFind the smallest value of n for which this result would be significant at the %s%% level.' % g_(al), [['M1', '%s/(%s/√n) > %s' % (g_(d), g_(s), d4(z))], ['M1', '√n > %s, so n > %s' % (half_up(math.sqrt(x), 3), half_up(x, 1))], ['A1', 'n = %d' % N]]),
                 ('Explain why the same sample mean can be significant for one sample size and not for another.', [['B1', 'the standard deviation of the sample mean, %s/√n, gets smaller as n gets larger, so the same difference from %s becomes less likely by chance' % (g_(s), g_(m))]])]
        out.append(t5(q, parts, 'Everything in part (a) stays the same except n, so set the z value of the sample mean equal to the critical z and solve for √n. Round up, because a smaller n is not quite enough.'))
    return out

t6 = F.kind(NT, 'Critical regions for the mean', 'ps_ntest_decide', 1660, 'Spec 5.3 (reading a finished test; wording of June 2023 Paper 31 Q4)')
@F.fam
def f_t6():
    out = []
    for v, unit, m, s, n, xb, al, dr in [('the mass of a tin of beans', 'grams', 415, 6, 9, 411.4, 5, 'less'), ('the time for a train journey', 'minutes', 82, 5, 25, 83.9, 5, 'more'), ('the length of a pencil', 'mm', 175, 1.8, 16, 174.1, 1, 'less'), ('the temperature of an oven', '°C', 180, 7, 12, 183.1, 10, 'more'), ('the mass of a parcel', 'kg', 3.2, .7, 30, 3.05, 5, 'less')]:
        se = s / math.sqrt(n); z = (xb - m) / se; zc = N_inv(1 - al / 100) * (1 if dr == 'more' else -1); rej = z > zc if dr == 'more' else z < zc; assert abs(z - zc) > .04
        q = 'The mean of %s is claimed to be %s %s. The standard deviation is known to be %s %s.\nPriya believes that the mean is %s than this. She takes a random sample of %d values and tests her belief at the %d%% level of significance.' % (v, g_(m), unit, g_(s), unit, dr, n, al)
        parts = [('State what Priya must assume about the distribution of %s.' % v, [['B1', 'it is normally distributed']]),
                 ('Write down the distribution of the sample mean X̄, assuming that the null hypothesis is true.', [['B1', 'normal with mean %s' % g_(m)], ['B1', 'variance %s^2/%d = %s' % (g_(s), n, n3(se * se) if se * se < 100 else g_(se * se))]]),
                 ('The mean of Priya\'s sample is %s %s.\nComplete the test, stating your hypotheses and conclusion clearly.' % (g_(xb), unit), [['B1', 'H0: μ = %s, H1: μ %s %s' % (g_(m), '>' if dr == 'more' else '<', g_(m))], ['M1', 'z = (%s - %s)/(%s/√%d) = %s, compared with %s' % (g_(xb), g_(m), g_(s), n, half_up(z, 2), d4(zc))], ['A1', '%s: there is %s that the mean of %s is %s than %s %s' % ('significant' if rej else 'not significant', evid(rej), v, dr, g_(m), unit)]])]
        out.append(t6(q, parts, 'The hypotheses are about μ, the mean of everything, never about the sample mean. Finish in words that match what Priya believed.'))
    return out

# ================================================================ 2.4.0 Binomial
BP, BC = 'Binomial probabilities', 'Binomial in context'
b1 = F.kind(BIN, BP, 'ps_bin_two_props', 1580, 'Oct 2021 Paper 31 Q1')
@F.fam
def f_b1():
    out = []
    for gp, one, p, n, r, k, wh, p2, wh2, n2_, m in [('a large school', 'students', .12, 30, 3, 6, 'play chess', .25, 'play in the chess team', 60, 3), ('a city', 'adults', .15, 24, 2, 7, 'own a dog', .3, 'own more than one dog', 40, 2), ('a large company', 'workers', .35, 20, 6, 10, 'cycle to work', .2, 'cycle to work on an electric bicycle', 35, 4), ('a university', 'students', .22, 25, 5, 9, 'study a language', .45, 'study Spanish', 32, 3), ('a town', 'homes', .18, 28, 4, 8, 'have solar panels', .5, 'have solar panels with a battery', 45, 5)]:
        pp = p * p2
        q = 'In %s, %s%% of the %s %s.\nA random sample of %d of these %s is taken.\nThe random variable X represents the number in the sample who %s.' % (gp, pc(p), one, wh, n, one, wh) if one != 'homes' else 'In %s, %s%% of the %s %s.\nA random sample of %d of these %s is taken.\nThe random variable X represents the number in the sample that %s.' % (gp, pc(p), one, wh, n, one, wh)
        parts = [('Using a suitable model for X, find\n(i) P(X = %d)\n(ii) P(X ≥ %d)' % (r, k), [['M1', 'X ~ B(%d, %s)' % (n, g_(p))], ['A1', '(i) awrt %s' % n3(bp(r, n, p))], ['A1', '(ii) 1 - P(X ≤ %d) = awrt %s' % (k - 1, n3(1 - bc(k - 1, n, p)))]]),
                 ('Of the %s that %s, %s%% %s.\nFind the probability that one of the %s, chosen at random from all of them, %s.' % (one, wh, pc(p2), wh2, one, _3(wh2)), [['B1', '%s × %s = %s' % (g_(p), g_(p2), g_(pp))]]),
                 ('A new random sample of %d of the %s is taken.\nFind the probability that fewer than %d of them %s.' % (n2_, one, m, wh2), [['M1', 'Y ~ B(%d, %s) and P(Y ≤ %d)' % (n2_, g_(pp), m - 1)], ['A1', 'awrt %s' % n3(bc(m - 1, n2_, pp))]])]
        out.append(b1(q, parts, '"Fewer than %d" means %d or fewer. Write the inequality down before you touch the calculator.' % (m, m - 1)))
    return out

def _3(w):
    """play chess -> plays chess"""
    a, b = w.split(' ', 1); also = ''
    if a == 'also': also = 'also '; a, b = b.split(' ', 1)
    return also + {'have': 'has', 'study': 'studies'}.get(a, a + 's') + ' ' + b

b2 = F.kind(BIN, BC, 'ps_bin_boxes', 1660, 'June 2023 Paper 31 Q2')
@F.fam
def f_b2():
    out = []
    for th, one, feat, p, n, r, m, box, k, j in [('packets of seeds', 'packet', 'a free voucher', R_(1, 9), 36, 4, 2, 'crate', 6, 2), ('chocolate bars', 'bar', 'a golden wrapper', R_(2, 15), 40, 5, 3, 'box', 5, 1), ('tins of paint', 'tin', 'a dent', R_(1, 12), 30, 2, 2, 'pallet', 8, 3), ('cereal boxes', 'box', 'a toy', R_(3, 20), 25, 4, 2, 'case', 7, 2), ('drinks cans', 'can', 'a winning code', R_(2, 25), 48, 4, 2, 'tray', 10, 1)]:
        P_ = float(p); a, b = bp(r, n, P_), bc(m - 1, n, P_); c = bp(j, k, b); assert abs(c - bp(j, k, float(n3(b)))) < 2e-3
        q = 'A factory makes %s, and %s of them have %s.\nThe %s are packed at random into %s, with %d in each %s.\nThe random variable T represents the number of %s in a %s that have %s.' % (th, fr(p), feat, th, _pl(box), n, box, th, box, feat)
        parts = [('State a condition needed for T to be modelled by B(%d, %s).' % (n, fr(p)), [['B1', 'the probability that a %s has %s is constant (or whether one %s has %s is independent of the others)' % (one, feat, one, feat)]]),
                 ('A %s is selected at random.\nUsing T ~ B(%d, %s), find\n(i) the probability that exactly %d of the %s have %s,\n(ii) the probability that fewer than %d of the %s have %s.' % (box, n, fr(p), r, th, feat, m, th, feat), [['B1', '(i) awrt %s' % n3(a)], ['B1', '(ii) P(T ≤ %d) = awrt %s' % (m - 1, n3(b))]]),
                 ('A shop buys %d of these %s.\nFind the probability that exactly %d of the %d %s %s fewer than %d %s with %s.' % (k, _pl(box), j, k, _pl(box), 'has' if j == 1 else 'have', m, th, feat), [['M1', 'uses B(%d, %s)' % (k, n3(b))], ['A1', 'awrt %s' % n3(c)]]),
                 ('Find the expected number of %s with %s in the %d %s.' % (th, feat, k, _pl(box)), [['B1', '%d × %d × %s = %s' % (k, n, fr(p), g_(float(k * n * p)) if (k * n * p).q in (1, 2, 4, 5) else n3(k * n * p))]])]
        out.append(b2(q, parts, 'In part (c) the thing being counted changes from %s to %s, so p changes too. It becomes your answer to (b)(ii).' % (th, _pl(box))))
    return out

def _pl(w): return w + ('es' if w[-1] in 'xs' else 's')

b3 = F.kind(BIN, BC, 'ps_bin_batches', 1760, 'June 2022 Paper 31 Q2')
@F.fam
def f_b3():
    out = []
    for th, p, n, c, aim, k, j in [('plates', .02, 120, 5, 90, 12, 11), ('screws', .012, 250, 6, 95, 20, 18), ('phone cases', .025, 160, 7, 93, 10, 9), ('pens', .03, 100, 6, 90, 15, 14), ('glass jars', .008, 300, 5, 92, 25, 24)]:
        a = bc(c - 1, n, p); P2 = 1 - bc(j - 1, k, a); assert abs(a - aim / 100) > .004; ok = a > aim / 100; ps = p / 2; q2 = bc(c - 1, n, ps)
        q = 'A manufacturer makes %s in large batches.\nEach one has a probability of %s of having a fault, independently of the others.\nA random sample of %d is taken from each batch, and the batch is accepted if fewer than %d of the sample are faulty.\nThe manufacturer\'s aim is for %d%% of batches to be accepted.' % (th, g_(p), n, c, aim)
        parts = [('Explain whether the manufacturer is likely to achieve this aim.', [['M1', 'F ~ B(%d, %s)' % (n, g_(p))], ['M1', 'P(F < %d) = P(F ≤ %d)' % (c, c - 1)], ['A1', 'awrt %s' % n3(a)], ['A1ft', '%s is %s than %s, so the manufacturer is %s to achieve the aim' % (n3(a), 'more' if ok else 'less', g_(aim / 100), 'likely' if ok else 'unlikely')]]),
                 ('On one day, %d batches are made.\nFind the probability that at least %d of them are accepted.' % (k, j), [['M1', 'uses B(%d, %s) and P(Y ≥ %d) = 1 - P(Y ≤ %d)' % (k, n3(a), j, j - 1)], ['A1', 'awrt %s' % n2(P2)]]),
                 ('The manufacturer finds a way to halve the probability of a fault.\nFind the new probability that a batch is accepted.', [['B1', 'B(%d, %s) gives awrt %s' % (n, g_(ps), n3(q2))]])]
        assert abs(P2 - (1 - bc(j - 1, k, float(n3(a))))) < .006
        out.append(b3(q, parts, 'This is not a hypothesis test. Find the probability that one batch is accepted and compare it with the aim. p is too small here for a normal approximation.'))
    return out

b4 = F.kind(BIN, BC, 'ps_bin_fit', 1770, 'June 2019 Paper 31 Q4')
@F.fam
def f_b4():
    out = []
    for ctx, day, v, n, p, days, fq, r, k, after in [
            ('A café has 6 tables outside. For 120 days, the owner records the number of these tables in use at noon', 'days', 'tables in use', 6, .7, 120, [0, 2, 6, 21, 38, 37, 16], 5, 5, (16, 12)),
            ('A bus has 5 fold-down seats. For 150 journeys, the driver records the number of these seats in use', 'journeys', 'seats in use', 5, .6, 150, [2, 11, 35, 51, 39, 12], 3, 4, (12, 9)),
            ('A park has 7 tennis courts. For 100 days, a warden records the number of these courts in use at 5 pm', 'days', 'courts in use', 7, .55, 100, [12, 9, 8, 14, 13, 16, 12, 16], 4, 6, (16, 13)),
            ('A library has 8 computers. For 160 days, a librarian records the number of these computers in use at midday', 'days', 'computers in use', 8, .65, 160, [0, 1, 5, 13, 30, 45, 41, 20, 5], 5, 7, (20, 14))]:
        assert sum(fq) == days; obs = sum(fq[k:]) / days; mod = 1 - bc(k - 1, n, p); ex = days * bp(r, n, p); near(len(fq), n + 1)
        fit = abs(obs - mod) < .04 and abs(ex - fq[r]) < 5; unfit = abs(obs - mod) > .06 and abs(ex - fq[r]) > 8; assert fit or unfit, (obs, mod, ex, fq[r])
        q = '%s.\nThe results are in the table.\n%s | %s\nFrequency | %s' % (ctx, 'Number', ' | '.join(str(i) for i in range(n + 1)), ' | '.join(map(str, fq)))
        parts = [('One of the %s is chosen at random. Find the probability that the number of %s was at least %d.' % (day, v, k), [['B1', '%d/%d = %s' % (sum(fq[k:]), days, n3(obs))]]),
                 ('The number of %s is modelled by X ~ B(%d, %s).\nUsing this model, find\n(i) P(X ≥ %d)\n(ii) the expected number of the %d %s with exactly %d %s, giving your answer to one decimal place.' % (v, n, g_(p), k, days, day, r, v), [['M1', '1 - P(X ≤ %d)' % (k - 1)], ['A1', '(i) awrt %s' % n3(mod)], ['M1', '%d × P(X = %d) = %d × %s' % (days, r, days, d4(bp(r, n, p)))], ['A1', '(ii) %s' % half_up(ex, 1)]]),
                 ('Explain whether or not your answers to part (b) support the use of this model.', [['B1', '%s is %s %s and %s is %s %d, so %s' % (n3(mod), 'close to' if fit else 'not close to', n3(obs), half_up(ex, 1), 'close to' if fit else 'not close to', fq[r], 'they support the model' if fit else 'they do not support the model')]]),
                 ('There were %d %s when all %d were in use. On %d of these, all %d were in use the next time as well.\nComment on the suitability of the binomial model in the light of this information.' % (after[0], day, n, after[1], n), [['M1', '%d/%d = %s is much greater than the overall proportion with all %d in use, %d/%d = %s' % (after[1], after[0], n3(after[1] / after[0]), n, fq[n], days, n3(fq[n] / days))], ['A1', 'so the results are not independent (or p is not constant), and the binomial model may not be suitable']])]
        out.append(b4(q, parts, 'Compare the model with the data using both numbers from part (b), not just one. "Busy periods come together" is another way to say that the results are not independent.'))
    return out

b5 = F.kind(BIN, BC, 'ps_bin_rival_model', 1820, 'June 2018 Paper 3 Q3')
@F.fam
def f_b5():
    out = []
    for A, B_, act, who, p, n, k, f, c0, N in [('Hana', 'Oscar', 'scores a penalty', 'player', .2, 10, 4, 3, .02, 8), ('Dev', 'Maria', 'pots a ball', 'player', .15, 12, 3, 4, .05, 6), ('Lucy', 'Sam', 'hits the bullseye', 'archer', .1, 10, 3, 4, .03, 10), ('Omar', 'Beth', 'knocks down a skittle', 'child', .25, 8, 4, 2, .04, 5), ('Zara', 'Leo', 'throws the ball into the hoop', 'child', .12, 15, 4, 5, .01, 9)]:
        al = (1 - N * R_(str(c0))) / R_(N * (N - 1), 2); assert al > 0; mod = R_(str(c0)) + (f - 1) * al; geo = (1 - p) ** (f - 1) * p
        q = 'In a game, each %s has repeated attempts.\nFor each %s, the random variable X represents the number of successes in the first %d attempts, where a success is when the %s %s.\n%s models X as B(%d, %s).' % (who, who, n, who, act, A, n, g_(p))
        parts = [('State two assumptions that %s needs to make to use this model.' % A, [['B1', 'the probability of a success is the same on every attempt'], ['B1', 'the attempts are independent of each other']]),
                 ('Using %s\'s model, find P(X ≥ %d).' % (A, k), [['B1', 'awrt %s' % n3(1 - bc(k - 1, n, p))]]),
                 ('For each %s, the random variable F represents the number of the attempt on which the first success happens.\nUsing %s\'s assumptions, find P(F = %d).' % (who, A, f), [['M1', '%s^%d × %s' % (g_(1 - p), f - 1, g_(p)) if f > 2 else '%s × %s' % (g_(1 - p), g_(p))], ['A1', 'awrt %s' % n3(geo)]]),
                 ('%s assumes that every %s has a first success within %d attempts, and models P(F = n) as\nP(F = n) = %s + (n - 1) × α\nwhere α is a constant.\nFind the value of α.' % (B_, who, N, g_(c0)), [['M1', 'the probabilities for n = 1 to %d add up to 1' % N], ['M1', 'arithmetic series: (%d/2)(2 × %s + %dα) = 1' % (N, g_(c0), N - 1)], ['A1', '%s + %dα = 1' % (g_(N * c0), N * (N - 1) // 2)], ['A1', 'α = %s%s' % (fr(al), '' if al.q in (10, 20, 25, 50, 100) else ' (or awrt %s)' % n3(al))]]),
                 ('Explain how the two models differ in describing the probability of a success.', [['B1', 'in %s\'s model it stays the same on every attempt, but in %s\'s model it gets larger as the attempts go on' % (A, B_)]])]
        out.append(b5(q, parts, 'P(F = %d) means %d failures and then one success, in that order, so there is no nCr. The second model is an arithmetic sequence whose terms have to add up to 1.' % (f, f - 1)))
    return out

b6 = F.kind(BIN, BP, 'ps_bin_least_n', 1740, 'Spec 4.1 with 1.6.4 (at least one success; wording of June 2024 Paper 31 Q1)')
@F.fam
def f_b6():
    out = []
    for th, wh, p, n, k, P_ in [('seeds of a rare plant', 'grow', .08, 40, 5, .95), ('raffle tickets', 'win a prize', .05, 30, 3, .9), ('oysters', 'contain a pearl', .02, 60, 2, .75), ('emails sent by a charity', 'lead to a donation', .015, 100, 3, .99), ('rocks on a beach', 'contain a fossil', .12, 25, 5, .98)]:
        N = math.floor(math.log(1 - P_) / math.log(1 - p)) + 1; assert (1 - p) ** N < 1 - P_ < (1 - p) ** (N - 1); v = math.log(1 - P_) / math.log(1 - p); assert abs(v - round(v)) > .02
        q = 'It is known that %s%% of %s %s.\nA random sample of %d is taken.' % (pc(p), th, wh, n)
        parts = [('Find the probability that at least %d of the sample %s.' % (k, wh), [['M1', 'X ~ B(%d, %s) and 1 - P(X ≤ %d)' % (n, g_(p), k - 1)], ['A1', 'awrt %s' % n3(1 - bc(k - 1, n, p))]]),
                 ('A new random sample of n is taken.\nFind an expression, in terms of n, for the probability that at least one of them will %s.' % wh, [['B1', '1 - %s^n' % g_(1 - p)]]),
                 ('Hence find the smallest value of n for which this probability is more than %s' % g_(P_), [['M1', '%s^n < %s' % (g_(1 - p), g_(round(1 - P_, 4)))], ['M1', 'n > (ln %s)/(ln %s) = %s' % (g_(round(1 - P_, 4)), g_(1 - p), half_up(v, 2))], ['A1', 'n = %d' % N]])]
        out.append(b6(q, parts, '"At least one" is always quickest as 1 minus none. When you divide by ln %s, which is negative, the inequality sign turns round.' % g_(1 - p)))
    return out

# ================================================================ 2.4.2 Choosing and approximating
MOD, CHK, NAP = 'Choosing a model', 'Checking a normal model', 'Normal approximation'
s1 = F.kind(SEL, NAP, 'ps_sel_approx', 1630, 'June 2022 Paper 31 Q1')
@F.fam
def f_s1():
    out = []
    for who, act, p, n, r, k, N, c, w in [('Aisha', 'serves an ace', .36, 20, 7, 11, 300, 95, 'fewer'), ('Ben', 'solves a crossword', .45, 12, 4, 8, 200, 100, 'more'), ('Carla', 'scores a free throw', .72, 18, 14, 16, 250, 170, 'fewer'), ('Dylan', 'catches a fish on a cast', .28, 25, 6, 10, 400, 125, 'more'), ('Esme', 'wins a round of a game', .55, 16, 9, 12, 180, 90, 'fewer'), ('Femi', 'hits the target', .64, 10, 5, 8, 350, 240, 'more')]:
        mu, va = N * p, N * p * (1 - p); lim = c - .5 if w == 'fewer' else c + .5; pr = N_lt(lim, mu, math.sqrt(va)) if w == 'fewer' else N_gt(lim, mu, math.sqrt(va)); assert .01 < pr < .99
        q = 'Each time %s tries, the probability that %s %s is %s\nThe random variable X represents the number of times that %s %s in %d tries.' % (who, who, act, g_(p), who, act, n)
        parts = [('Find\n(i) P(X = %d)\n(ii) P(X ≥ %d)' % (r, k), [['M1', 'X ~ B(%d, %s)' % (n, g_(p))], ['A1', '(i) awrt %s' % n3(bp(r, n, p))], ['A1', '(ii) awrt %s' % n3(1 - bc(k - 1, n, p))]]),
                 ('%s now tries %d times.\nUse a normal approximation to calculate the probability that %s %s %s than %d times.' % (who, N, who, act, w, c), [['B1', 'uses N(%s, %s)' % (g_(mu), g_(va) if len(g_(va)) < 7 else half_up(va, 2))], ['M1', 'P(Y %s %s), with the continuity correction' % ('<' if w == 'fewer' else '>', g_(lim))], ['A1', 'awrt %s' % n3(pr)]]),
                 ('Give a reason why a normal approximation is suitable in part (b).', [['B1', 'n = %d is large and p = %s is close to 0.5' % (N, g_(p))]])]
        out.append(s1(q, parts, '"%s than %d" leaves %d out, so the correction goes to %s. The variance is np(1 - p), and you need its square root on the calculator.' % (w.capitalize(), c, c, g_(lim))))
    return out

s2 = F.kind(SEL, NAP, 'ps_sel_days', 1760, 'June 2024 Paper 31 Q1')
@F.fam
def f_s2():
    out = []
    for who, act, unit, n, p, r, D, k, c in [('Tara spins a fair 5-sided spinner numbered 1 to 5', 'the spinner lands on 3', 'day', 12, R_(1, 5), 3, 50, 14, 130), ('Milo rolls a fair 8-sided die numbered 1 to 8', 'the die lands on 8', 'day', 16, R_(1, 8), 2, 40, 13, 90), ('Isla, using a full pack of 52 cards, picks a card at random and replaces it', 'the card is a heart', 'day', 10, R_(1, 4), 4, 60, 11, 160), ('Noah spins a biased coin', 'the coin lands on heads', 'day', 15, R_(2, 5), 6, 30, 8, 170), ('Ruby rolls a fair die', 'the die lands on 1 or 2', 'day', 9, R_(1, 3), 3, 45, 13, 145)]:
        P_ = float(p); a = bp(r, n, P_); b = 1 - bc(k - 1, D, a); M = n * D; mu, va = M * P_, M * P_ * (1 - P_); pr = N_gt(c + .5, mu, math.sqrt(va)); assert .01 < pr < .99 and .03 < b < .97; near(b, 1 - bc(k - 1, D, float(d4(a))), .01)
        q = '%s %d times.\nThe random variable X represents the number of times that %s.%s' % (who, n, act, '\nThe probability that the coin lands on heads is %s' % fr(p) if 'biased' in who else '')
        parts = [('Using a suitable distribution for X, find P(X = %d).' % r, [['M1', 'X ~ B(%d, %s)' % (n, fr(p))], ['A1', 'awrt %s' % n3(a)]]),
                 ('%s repeats this each day for %d days and records the number of days when X = %d\nFind the probability that there were at least %d days when X = %d' % (who.split()[0].strip(','), D, r, k, r), [['M1', 'Y ~ B(%d, %s)' % (D, n3(a))], ['M1', '1 - P(Y ≤ %d)' % (k - 1)], ['A1', 'awrt %s' % n2(b)]]),
                 ('Find an estimate for the total number of times that %s during these %d days.' % (act, D), [['B1', '%d × %d × %s = %s' % (D, n, fr(p), g_(mu))]]),
                 ('Use a normal approximation to estimate the probability that this total is more than %d' % c, [['M1', 'normal with mean %s' % g_(mu)], ['A1', 'variance %d × %s × %s = %s' % (M, fr(p), fr(1 - p), g_(va) if len(g_(va)) < 6 else half_up(va, 1))], ['M1', 'P(S > %s)' % g_(c + .5)], ['A1', 'awrt %s' % n3(pr)]])]
        out.append(s2(q, parts, 'There are three different variables: successes in one day, days with exactly %d, and successes in all %d tries. Name each one before you use it.' % (r, M)))
    return out

s3 = F.kind(SEL, MOD, 'ps_sel_is_binomial', 1590, 'June 2022 Paper 31 Q3')
@F.fam
def f_s3():
    D = [('A weather station finds that the proportion of days with no rain, from May to October, is 0.4\nA festival lasts for 10 days in July. The organiser models the number of days with no rain at the festival by B(10, 0.4)', 10, .4, 6, 'no rain on at least 6 of the 10 days', 'whether it rains one day may depend on the day before, so the days are not independent (or the proportion in July may not be 0.4)', 'days with no rain'),
         ('A goalkeeper saves 30% of the penalties that are taken against her in practice.\nIn a match there is a penalty shoot-out with 5 penalties. The number that she saves is modelled by B(5, 0.3)', 5, .3, 2, 'she saves at least 2 of the 5', 'the penalties are taken by different players, so the probability of a save may not be constant (or a match may be different from practice)', 'saves'),
         ('A train company says that 12% of its trains are late.\nMia catches 20 of these trains in the same week. The number that are late is modelled by B(20, 0.12)', 20, .12, 5, 'at least 5 of the 20 trains are late', 'one late train can make the next one late, so the trains are not independent', 'late trains'),
         ('In a large town, 25% of homes have a cat.\nThe 15 homes in one street are chosen. The number that have a cat is modelled by B(15, 0.25)', 15, .25, 6, 'at least 6 of the 15 homes have a cat', 'homes in one street are not a random sample of the town, so the probability may not be 0.25 for each of them', 'homes with a cat'),
         ('A shop finds that 8% of its customers buy batteries.\nOn 24 December, 50 customers visit the shop. The number who buy batteries is modelled by B(50, 0.08)', 50, .08, 7, 'at least 7 of the 50 customers buy batteries', 'the day before Christmas is unusual, so the probability may be higher than 0.08', 'customers who buy batteries')]
    out = []
    for ctx, n, p, k, ev, why, v in D:
        parts = [('Using this model, find the probability that %s.' % ev, [['M1', '1 - P(X ≤ %d)' % (k - 1)], ['A1', 'awrt %s' % n3(1 - bc(k - 1, n, p))]]),
                 ('Find the expected number of %s.' % v, [['B1', '%d × %s = %s' % (n, g_(p), g_(n * p))]]),
                 ('Give a reason, in context, why this binomial distribution might not be a suitable model.', [['B1', why]])]
        out.append(s3(ctx, parts, 'For a binomial model you need a fixed number of trials, two outcomes, a constant probability and independence. The first two are clear here, so talk about one of the last two, using the story.'))
    return out

s4 = F.kind(SEL, NAP, 'ps_sel_normal_then_count', 1810, 'June 2019 Paper 31 Q5')
@F.fam
def f_s4():
    out = []
    for th, v, unit, m, s, cut, side, n, c, w in [('adults who visit a clinic', 'systolic blood pressure', 'mmHg', 126, 13, 130, 'more', 250, 100, 'at least'), ('loaves of bread', 'mass', 'grams', 412, 9, 405, 'less', 300, 60, 'fewer than'), ('salmon in a river', 'length', 'cm', 71, 6.4, 75, 'more', 220, 70, 'at least'), ('songs on a radio station', 'length', 'seconds', 208, 27, 180, 'less', 400, 70, 'more than'), ('marathon runners', 'finishing time', 'minutes', 268, 41, 240, 'less', 500, 120, 'fewer than')]:
        p = N_gt(cut, m, s) if side == 'more' else N_lt(cut, m, s); P_ = float(d4(p)); mu, va = n * P_, n * P_ * (1 - P_); lim = c - .5 if w in ('at least', 'fewer than') else c + .5; pr = N_lt(lim, mu, math.sqrt(va)) if w == 'fewer than' else N_gt(lim, mu, math.sqrt(va)); assert .015 < pr < .985
        ex = bc(c - 1, n, p) if w == 'fewer than' else 1 - bc(c - 1 if w == 'at least' else c, n, p); assert abs(ex - pr) < .012
        q = 'The %s of %s, X %s, is modelled by X ~ N(%s, %s^2)' % (v, th, unit, g_(m), g_(s))
        parts = [('Find P(X %s %s).' % ('>' if side == 'more' else '<', g_(cut)), [['B1', 'awrt %s' % n3(p)]]),
                 ('A random sample of %d of these %s is taken.\nUse a suitable approximation to find the probability that %s %d of them have a %s of %s than %s %s.' % (n, th, w, c, v, side, g_(cut), unit),
                  [['M1', 'the number in the sample is B(%d, %s)' % (n, d4(p))], ['M1', 'approximates by a normal with mean %s and variance %s' % (half_up(mu, 1), half_up(va, 1))], ['M1', 'continuity correction: %s' % g_(lim)], ['A1', 'awrt %s' % n2(pr)]]),
                 ('State which of your two uses of the normal distribution needed a continuity correction, and why.', [['B1', 'only part (b), because the number of %s is discrete, but X is continuous' % th.split()[0]]])]
        out.append(s4(q, parts, 'Start with one of them, which is normal. Then count how many out of %d, which is binomial, and that is what gets approximated.' % n))
    return out

s5 = F.kind(SEL, NAP, 'ps_sel_find_n_p', 1830, 'Spec 4.3 with 4.1 (mean and variance of the binomial behind an approximation; wording of June 2024 Paper 31 Q1)')
@F.fam
def f_s5():
    out = []
    for ctx, n, p, c in [('the number of people, out of n, who pass a driving theory test', 200, R_(2, 5), 90), ('the number of letters, out of n, that are delivered the next day', 150, R_(4, 5), 112), ('the number of voters, out of n, who support a plan', 400, R_(3, 10), 130), ('the number of games, out of n, that a team wins', 180, R_(1, 3), 52), ('the number of plants, out of n, that have pink flowers', 240, R_(1, 4), 70)]:
        mu, va = n * p, n * p * (1 - p); assert mu.q == 1 and va.q == 1; up = c > mu; pr = N_gt(c - .5, float(mu), math.sqrt(va)) if up else N_lt(c + .5, float(mu), math.sqrt(va))
        q = 'The random variable X represents %s.\nX has a binomial distribution, which is approximated by the normal distribution N(%s, %s)' % (ctx, mu, va)
        parts = [('Find the value of n and the value of p.', [['M1', 'np = %s and np(1 - p) = %s' % (mu, va)], ['M1', 'divides: 1 - p = %s/%s = %s' % (va, mu, fr(1 - p))], ['A1', 'p = %s and n = %d' % (fr(p), n)]]),
                 ('Use the normal approximation to find P(X %s %d).' % ('≥' if up else '≤', c), [['M1', 'P(Y %s %s)' % ('>' if up else '<', g_(c - .5 if up else c + .5))], ['A1', 'awrt %s' % n3(pr)]]),
                 ('Explain why a normal approximation would not be suitable if n were 10 and p were unchanged.', [['B1', 'n would not be large%s' % (', so the distribution would be too far from a smooth curve' if .3 < p < .7 else ', and with p = %s the distribution would be skewed' % fr(p))]])]
        out.append(s5(q, parts, 'The second number in N(%s, %s) is the variance, np(1 - p). Dividing it by the mean, np, leaves 1 - p.' % (mu, va)))
    return out

# ================================================================ 2.5.1 Binomial tests
ONE, TWO = 'One-tailed tests', 'Two-tailed tests'
def btest_rows(n, p, obs, tail, a, claim):
    pv = bc(obs, n, p) if tail == '<' else 1 - bc(obs - 1, n, p); rej = fair(pv, a)
    return pv, rej, [['B1', 'H0: p = %s, H1: p %s %s' % (g_(p), tail, g_(p))], ['M1', 'uses X ~ B(%d, %s)' % (n, g_(p))], ['A1', 'P(X %s %d) = %s' % ('≤' if tail == '<' else '≥', obs, d4(pv))], ['A1', '%s: there is %s %s' % (cmpr(d4(pv), g_(a), rej), evid(rej), claim)]]

h1 = F.kind(BT, ONE, 'ps_btest_context', 1650, 'June 2023 Paper 31 Q2')
@F.fam
def f_h1():
    out = []
    for th, wh, p, tail, n, obs, al, r, m in [('customers at a garage', 'pay by phone', .3, '>', 40, 18, 5, 12, 40), ('parcels sent by a company', 'arrive damaged', .06, '<', 90, 1, 5, 2, 30), ('patients at a surgery', 'miss their appointment', .15, '<', 60, 5, 5, 3, 20), ('visitors to a museum', 'buy a guidebook', .22, '>', 50, 17, 5, 10, 50), ('pupils at a school', 'have a school lunch', .55, '<', 35, 15, 10, 20, 35), ('eggs from a farm', 'have a double yolk', .04, '>', 75, 6, 5, 2, 25)]:
        dr = 'less' if tail == '<' else 'more'; claim = 'that the proportion of %s that %s is %s than %s' % (th, wh, dr, g_(p)); pv, rej, rows = btest_rows(n, p, obs, tail, al / 100, claim)
        q = 'In the past, %s%% of %s %s.' % (pc(p), th, wh)
        parts = [('A random sample of %d %s is taken.\nUsing a binomial distribution, find the probability that exactly %d of them %s.' % (m, th, r, wh), [['M1', 'B(%d, %s)' % (m, g_(p))], ['A1', 'awrt %s' % n3(bp(r, m, p))]]),
                 ('The manager believes that the proportion of %s that %s is now %s than %s\nA new random sample of %d is taken, and %d of them %s.\nUse a suitable test to assess the manager\'s belief.\n%s' % (th, wh, dr, g_(p), n, obs, wh, STEPS % al), rows)]
        out.append(h1(q.replace(' that pay', ' who pay'), parts, 'Test the whole tail, P(X %s %d), not just P(X = %d). Then finish with a sentence that uses the manager\'s own words.' % ('≤' if tail == '<' else '≥', obs, obs)))
    return out

h2 = F.kind(BT, TWO, 'ps_btest_two_region', 1750, 'June 2024 Paper 31 Q4')
@F.fam
def f_h2():
    out = []
    for th, wh, p, n, obs, who, grp in [('adults in a country', 'are vegetarian', .12, 50, 13, 'Nadia', 'adults who live near the coast'), ('people in a region', 'have blue eyes', .2, 45, 12, 'Kofi', 'people in one village'), ('cars on a motorway', 'are red', .15, 40, 1, 'Elena', 'cars parked at a station'), ('homes in a county', 'have an open fire', .25, 35, 15, 'Ryan', 'homes in one village'), ('dogs at a rescue centre', 'are spaniels', .08, 60, 9, 'Megan', 'dogs at a second centre'), ('phones sold by a shop', 'are returned', .18, 30, 9, 'Jamal', 'phones that the shop sells online')]:
        lo = max([k for k in range(n) if bc(k, n, p) < .025], default=-1); hi = min(k for k in range(n) if 1 - bc(k - 1, n, p) < .025); assert lo >= 0
        a, b = bc(lo, n, p), 1 - bc(hi - 1, n, p); inn = obs <= lo or obs >= hi
        q = 'It is known that %s%% of %s %s.\n%s believes that the proportion for %s is different from %s%%.\n%s takes a random sample of %d of these.' % (pc(p), th, wh, who, grp, pc(p), who, n)
        parts = [('Find the critical region for a suitable test of this belief.\nYou should\n- state your hypotheses clearly\n- use a 5% level of significance\n- state the probability of rejection in each tail, which should be less than 0.025', [['B1', 'H0: p = %s, H1: p ≠ %s' % (g_(p), g_(p))], ['M1', 'uses X ~ B(%d, %s)' % (n, g_(p))], ['A1', 'P(X %s %d) = %s or P(X ≥ %d) = %s' % ('≤' if lo else '=', lo, d4(a), hi, d4(b))], ['A1', 'both probabilities, and the critical region is X %s %d or X ≥ %d' % ('≤' if lo else '=', lo, hi)]]),
                 ('Write down the actual significance level of the test in part (a).', [['B1ft', '%s + %s = %s' % (d4(a), d4(b), d4(float(d4(a)) + float(d4(b))))]]),
                 ('In the sample, %s.\nWith reference to your answer to part (a), comment on %s\'s belief.' % ('%d of them %s' % (obs, wh) if obs > 1 else 'only one of them is red', who), [['B1', '%d is %sin the critical region, so there is %s to support %s\'s belief that the proportion is different from %s%%' % (obs, '' if inn else 'not ', evid(inn), who, pc(p))]])]
        out.append(h2(q.replace('people in a region have', 'people in a region have'), parts, 'Each tail has to be under 0.025 on its own. Write the region as values of X, and do not forget the low end%s.' % ('' if lo else ', even though it is only X = 0')))
    return out

h3 = F.kind(BT, TWO, 'ps_btest_small_p', 1740, 'June 2025 Paper 31 Q3')
@F.fam
def f_h3():
    out = []
    for th, bad, p, n1_, r, k, n, obs in [('circuit boards', 'faulty', .02, 40, 1, 3, 240, 11), ('windscreens', 'scratched', .035, 30, 2, 3, 180, 1), ('light switches', 'defective', .012, 50, 1, 2, 300, 8), ('bricks', 'cracked', .025, 60, 2, 4, 200, 10), ('contact lenses', 'imperfect', .03, 45, 2, 4, 150, 1)]:
        up = obs > n * p; pv = 1 - bc(obs - 1, n, p) if up else bc(obs, n, p); rej = fair(pv, .025)
        q = 'A company makes %s.\nOn average %s%% of them are %s.' % (th, pc(p), bad)
        parts = [('Using a suitable model, find the probability that in a random sample of %d of the %s there are\n(i) exactly %d %s,\n(ii) more than %d %s.' % (n1_, th, r, bad, k, bad), [['M1', 'B(%d, %s)' % (n1_, g_(p))], ['A1', '(i) awrt %s' % n3(bp(r, n1_, p))], ['A1', '(ii) 1 - P(X ≤ %d) = awrt %s' % (k, n3(1 - bc(k, n1_, p)))]]),
                 ('Each year, the company tests whether the proportion has changed, using the hypotheses\nH_0: p = %s     H_1: p ≠ %s\nA random sample of %d of the %s is taken, and %d %s found to be %s.\nUsing a 5%% level of significance, complete the test.' % (g_(p), g_(p), n, th, obs, 'is' if obs == 1 else 'are', bad), [['M1', 'Y ~ B(%d, %s) and P(Y %s %d)' % (n, g_(p), '≥' if up else '≤', obs)], ['A1', 'awrt %s' % n3(pv)], ['A1', '%s: there is %s that the proportion of %s that are %s has changed' % (cmpr(n3(pv), '0.025', rej), evid(rej), th, bad)]]),
                 ('Find the p-value of this test.', [['B1', '2 × %s = awrt %s' % (n3(pv), n3(2 * pv))]])]
        out.append(h3(q, parts, 'H1 has ≠ in it, so this is two-tailed and one tail is compared with 0.025. You would expect about %s, so %d is on the %s side.' % (g_(n * p), obs, 'high' if up else 'low')))
    return out

h4 = F.kind(BT, ONE, 'ps_btest_one_region', 1650, 'Spec 5.2 (one-tailed critical region; wording of June 2022 Paper 31 Q4)')
@F.fam
def f_h4():
    out = []
    for th, wh, p, n, tail, al, obs in [('seeds of one type', 'grow', .7, 30, '>', 5, 25), ('passengers on a train', 'have no ticket', .1, 80, '<', 5, 2), ('members of a gym', 'visit on a Sunday', .35, 40, '>', 5, 19), ('calls to a help desk', 'are about passwords', .4, 25, '<', 10, 7), ('new books', 'are written by a first-time author', .16, 50, '>', 1, 14)]:
        a = al / 100; up = tail == '>'
        c = min(k for k in range(n + 1) if 1 - bc(k - 1, n, p) < a) if up else max(k for k in range(n) if bc(k, n, p) < a); lev = 1 - bc(c - 1, n, p) if up else bc(c, n, p); nxt = 1 - bc(c - 2, n, p) if up else bc(c + 1, n, p); inn = obs >= c if up else obs <= c
        ev = lambda k: 'P(X %s %d)' % ('≥' if up else '≤', k)
        q = 'A report says that %s%% of %s %s.\nA student believes that the true proportion is %s than this and takes a random sample of %d.' % (pc(p), th, wh, 'higher' if up else 'lower', n)
        parts = [('Write down suitable hypotheses for a test of the student\'s belief.', [['B1', 'H0: p = %s, H1: p %s %s' % (g_(p), tail, g_(p))]]),
                 ('Using a %d%% level of significance, find the critical region for this test.' % al, [['M1', 'uses B(%d, %s) near the edge: %s = %s' % (n, g_(p), ev(c), d4(lev))], ['A1', '%s = %s is too big' % (ev(c - 1 if up else c + 1), d4(nxt))], ['A1', 'X %s %d' % ('≥' if up else '≤', c)]]),
                 ('Find the actual level of significance of the test.', [['B1ft', d4(lev) + ' (or %s%%)' % half_up(100 * lev, 2)]]),
                 ('In the sample, %d of them %s.\nComment on the student\'s belief.' % (obs, wh), [['B1ft', '%d is %sin the critical region, so there is %s that the proportion is %s than %s%%' % (obs, '' if inn else 'not ', evid(inn), 'higher' if up else 'lower', pc(p))]])]
        out.append(h4(q, parts, 'Show both probabilities, one each side of %s%%. That proves you have the right edge.' % al))
    return out

h5 = F.kind(BT, ONE, 'ps_btest_unknown_claim', 1800, 'Spec 5.2 with 4.1 (which claims would be rejected; layout of June 2022 Paper 31 Q4)')
@F.fam
def f_h5():
    out = []
    for th, wh, n, p, obs, al, p2 in [('biscuits', 'are broken', 20, .1, 5, 5, .3), ('tyres', 'last for 40 000 km', 15, .9, 11, 5, .6), ('plants', 'flower in the first year', 12, .75, 6, 5, .5), ('phones', 'need a repair', 25, .08, 5, 5, .25), ('darts thrown by Kim', 'hit the board', 18, .85, 12, 10, .65)]:
        up = obs > n * p; a = al / 100; pv = 1 - bc(obs - 1, n, p) if up else bc(obs, n, p); rej = fair(pv, a)
        c = min(k for k in range(n + 1) if 1 - bc(k - 1, n, p) < a) if up else max(k for k in range(n) if bc(k, n, p) < a)
        pw = 1 - bc(c - 1, n, p2) if up else bc(c, n, p2); tail = '>' if up else '<'
        q = 'It is claimed that %s%% of %s %s.\nAn inspector thinks that the true figure is %s and will test this at the %d%% level of significance, using a random sample of %d.' % (pc(p), th, wh, 'higher' if up else 'lower', al, n)
        parts = [('In the sample, %d of them %s.\nCarry out the test, stating your hypotheses clearly.' % (obs, wh), btest_rows(n, p, obs, tail, a, 'that the proportion is %s than %s' % ('higher' if up else 'lower', g_(p)))[2]),
                 ('Find the critical region for this test.', [['M1', 'P(X %s %d) = %s, but P(X %s %d) = %s' % ('≥' if up else '≤', c, d4(1 - bc(c - 1, n, p) if up else bc(c, n, p)), '≥' if up else '≤', c - 1 if up else c + 1, d4(1 - bc(c - 2, n, p) if up else bc(c + 1, n, p)))], ['A1', 'X %s %d' % ('≥' if up else '≤', c)]]),
                 ('In fact, the true proportion is %s%%.\nFind the probability that the inspector\'s test leads to the correct conclusion.' % pc(p2), [['M1', 'uses B(%d, %s) with the critical region: P(X %s %d)' % (n, g_(p2), '≥' if up else '≤', c)], ['A1', 'awrt %s' % n3(pw)]])]
        out.append(h5(q, parts, 'The correct conclusion is to reject the claim, which happens when X lands in the critical region. In part (c) keep the same region, but use the true value of p.'))
    return out

# ================================================================ 2.5.0 Language of tests
LC, LR, LS = 'Testing correlation', 'Critical regions and significance', 'Hypothesis test language'
l1 = F.kind(LANG, LC, 'ps_lang_corr', 1600, 'June 2022 Paper 31 Q6')
@F.fam
def f_l1():
    out = []
    for x, y, n, r, dr, al in [('the age of a car', 'its value', 14, -.618, 'negative', .05), ('hours of revision', 'the mark in a test', 11, .487, 'positive', .05), ('the height of a tree', 'the width of its trunk', 20, .402, 'positive', .025), ('the price of a ticket', 'the number of tickets sold', 9, -.563, 'negative', .05), ('hours of sleep', 'the time to finish a puzzle', 25, -.351, 'a', .1), ('the length of a river', 'the area it drains', 16, .611, 'a', .05)]:
        two = dr == 'a'; t = al / 2 if two else al; cv = rcrit(n, t); rej = abs(r) > float(cv); assert abs(abs(r) - float(cv)) > .008
        sg = '-' if r < 0 else ''; cl = 'a correlation' if two else 'a %s correlation' % dr
        q = 'A student takes a random sample of %d and records %s and %s for each one.\nThe product moment correlation coefficient between these two variables is %s' % (n, x, y, g_(r))
        parts = [('Test whether or not there is evidence of %s between %s and %s.\nYou should\n- state your hypotheses clearly\n- use a %s%% level of significance\n- state the critical value used' % (cl, x, y, pc(al)), [['B1', 'H0: ρ = 0, H1: ρ %s 0' % ('≠' if two else '<' if r < 0 else '>')], ['M1', 'critical value %s%s' % ('±' if two else sg, cv)], ['A1', '%s %s: there is %s of %s between %s and %s' % (g_(r), 'is in the critical region' if rej else 'is not in the critical region', evid(rej), cl, x, y)]]),
                 ('State what your conclusion tells you about whether changes in %s cause changes in %s.' % (x, y), [['B1', 'nothing for certain: correlation does not show that one causes the other']])]
        out.append(l1(q, parts, 'ρ is the correlation for everything, and r is only for the sample, so the hypotheses use ρ.%s' % (' "A correlation" does not say which way, so use half of %s%% in each tail when you read the table.' % pc(al) if two else '')))
    return out

l2 = F.kind(LANG, LS, 'ps_lang_pvalue', 1660, 'June 2025 Paper 31 Q4')
@F.fam
def f_l2():
    out = []
    for who, x, y, src, n, r, pv, al, dr, pop in [('A teacher', 'daily rainfall', 'daily sunshine', 'every day in June 2024 at one weather station', 30, -.38, .019, 5, 'negative', 'every day in every June at that station'), ('A manager', 'the age of a worker', 'the number of days off sick', '40 workers chosen at random from a factory', 40, .21, .097, 5, 'positive', 'all the workers at the factory'), ('A scientist', 'the depth of a lake', 'the temperature at the bottom', '25 lakes chosen at random in Scotland', 25, -.47, .009, 1, 'negative', 'all the lakes in Scotland'), ('A coach', 'the mass of a player', 'the time to run 20 metres', '35 players chosen at random from a league', 35, .31, .035, 5, 'positive', 'all the players in the league'), ('A shop owner', 'the daily temperature', 'the number of umbrellas sold', '60 days chosen at random last year', 60, -.19, .073, 5, 'negative', 'every day last year')]:
        rej = pv < al / 100
        q = '%s believes that there is a %s correlation between %s and %s.\nUsing data from %s, the product moment correlation coefficient is found to be %s\nIn a suitable test, the p-value was %s' % (who, dr, x, y, src, g_(r), g_(pv))
        parts = [('State the hypotheses for this test.', [['B1', 'H0: ρ = 0, H1: ρ %s 0' % ('<' if r < 0 else '>')]]),
                 ('Using a %d%% level of significance, state the conclusion of the test in context.' % al, [['B1', '%s %s %s, so there is %s of a %s correlation between %s and %s' % (g_(pv), '<' if rej else '>', g_(al / 100), evid(rej), dr, x, y)]]),
                 ('For this test, describe\n(i) the sample,\n(ii) a possible population.', [['B1', '(i) the values of %s and %s for %s' % (x, y, src)], ['B1', '(ii) the values for %s' % pop]]),
                 ('Explain what a p-value of %s means in this test.' % g_(pv), [['B1', 'if there were no correlation, the probability of getting a sample with a correlation coefficient of %s or %s would be %s' % (g_(r), 'less' if r < 0 else 'more', g_(pv))]])]
        out.append(l2(q, parts, 'Compare the p-value with the significance level, never with the correlation coefficient. The population has to contain the sample.'))
    return out

l3 = F.kind(LANG, LS, 'ps_lang_find_errors', 1620, 'Spec 5.1 (spotting errors in a test; from the examiner reports for 2022 to 2025)')
@F.fam
def f_l3():
    out = []
    for who, th, wh, p, n, obs, al in [('Alfie', 'people', 'prefer tea', .4, 30, 18, 5), ('Bella', 'students', 'walk to school', .25, 40, 16, 5), ('Chidi', 'cars', 'fail a test', .2, 25, 9, 5), ('Daisy', 'flights', 'leave late', .3, 20, 11, 1), ('Ethan', 'orders', 'are sent back', .1, 50, 9, 5)]:
        wrong = bp(obs, n, p); pv = 1 - bc(obs - 1, n, p); a = al / 100; rej = fair(pv, a)
        q = 'A company says that %s%% of %s %s. %s believes that the proportion is higher.\nIn a random sample of %d, %d of them %s. %s writes\nH_0: x = %s     H_1: x > %s\nP(X = %d) = %s\n%s < %s so accept H1' % (pc(p), th, wh, who, n, obs, wh, who, g_(p), g_(p), obs, d4(wrong), d4(wrong), g_(a))
        parts = [('Identify two errors in this working.', [['B1', 'the hypotheses should be about p, the proportion in the population, not x'], ['B1', 'it should use P(X ≥ %d), not P(X = %d)' % (obs, obs)]]),
                 ('Carry out the test correctly at the %d%% level of significance, giving your conclusion in context.' % al, [['M1', 'P(X ≥ %d) = 1 - P(X ≤ %d) using B(%d, %s)' % (obs, obs - 1, n, g_(p))], ['A1', d4(pv)], ['A1', '%s: there is %s that the proportion of %s that %s is higher than %s%%' % (cmpr(d4(pv), g_(a), rej), evid(rej), th, wh, pc(p))]])]
        out.append(l3(q, parts, 'A test looks at the result you got or anything more extreme, which is why the whole tail is used. The last line should also be about the %s, not just "accept H1".' % th))
    return out
