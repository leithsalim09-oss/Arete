"""Statistics twists (25 Dec 2026): longer Paper 3 style questions that join two topics or end with a deduction.
Held until the real Paper 3s arrived, then checked against docs/papers/paper3-statistics.md (26 Dec 2026): `source` names the nearest real question.
Every probability is computed with scipy and shown to 4 decimal places, as a calculator gives it."""
import math
from sympy import Rational as R_, symbols, solve, expand
from scipy.stats import norm, binom
from core import text_key, half_up, num
from t_mock184 import fr
from t_mockspec2 import item

RATE = {}
d4 = lambda v: half_up(v, 4)
n3 = lambda v: num(v, 3)
g_ = lambda v: '%g' % v


def f_norm_binom():
    out = []
    for th, unit, name, mu, sd, cut, n, k, m, xb, al in [
            ('jars of honey', 'grams', 'mass', 454, 6, 445, 12, 2, 20, 451.2, 5), ('bottles of juice', 'ml', 'volume', 752, 5, 745, 15, 3, 16, 749.9, 5),
            ('bags of rice', 'grams', 'mass', 1005, 8, 995, 10, 2, 25, 1008.9, 1), ('metal rods', 'mm', 'length', 240, 1.5, 238, 20, 4, 9, 241.1, 2.5), ('candles', 'hours', 'burning time', 42, 3, 38, 14, 2, 18, 40.6, 5)]:
        p = norm.cdf(cut, mu, sd); pb = 1 - binom.cdf(k - 1, n, float(d4(p))); assert abs(pb - (1 - binom.cdf(k - 1, n, p))) < .002
        low = xb < mu; tail = norm.cdf(xb, mu, sd / math.sqrt(m)) if low else norm.sf(xb, mu, sd / math.sqrt(m)); a = al / 100
        rej = tail < a; assert abs(tail - a) > .002
        pbt = '%.3f' % pb
        q = 'A machine produces %s. The %s, X %s, of one of these is modelled by a normal distribution with mean %s and standard deviation %s' % (th, name, unit, g_(mu), g_(sd))
        parts = [('Find P(X < %s).' % g_(cut), [['B1', 'awrt ' + d4(p)]]),
                 ('An item is rejected if X < %s\nA random sample of %d of the %s is taken. Find the probability that at least %d of them are rejected.' % (g_(cut), n, th, k),
                  [['M1', 'lets R be the number rejected, so R ~ B(%d, %s)' % (n, d4(p))], ['M1', 'P(R ≥ %d) = 1 - P(R ≤ %d)' % (k, k - 1)], ['A1', 'awrt %s' % pbt]]),
                 ('After the machine is serviced, the manager believes that the mean %s has %s. A random sample of %d of the %s has a mean %s of %s %s.\nAssuming that the standard deviation is still %s, test the manager\'s belief at the %s%% level of significance. State your hypotheses clearly.' % (name, 'decreased' if low else 'increased', m, th, name, g_(xb), unit, g_(sd), g_(al)),
                  [['B1', 'H0: μ = %s, H1: μ %s %s' % (g_(mu), '<' if low else '>', g_(mu))], ['M1', 'uses X̄ ~ N(%s, (%s/√%d)^2)' % (g_(mu), g_(sd), m)], ['A1', 'P(X̄ %s %s) = %s' % ('<' if low else '>', g_(xb), d4(tail))],
                   ['M1', '%s %s %s, so %s H0' % (d4(tail), '<' if rej else '>', g_(a), 'reject' if rej else 'do not reject')],
                   ['A1', 'there is %s evidence at the %s%% level that the mean %s of the %s has %s' % ('sufficient' if rej else 'insufficient', g_(al), name, th, 'decreased' if low else 'increased')]])]
        out.append(item('2.4.1 Normal distribution', 'Approximations and modelling', 1780, q, parts=parts, source='June 2022 Paper 31 Q2 joined with Oct 2020 Paper 31 Q5', tpl='tws_norm_binom',
                        expl='Three different distributions in one question: one item is normal, the number rejected is binomial, and the sample mean is normal with a smaller standard deviation.'))
    return out


def f_norm_outlier():
    out = []
    z = norm.ppf(.75)
    for th, unit, mu, sd in [('times, T minutes, taken by runners to finish a race', 'minutes', 56, 8), ('heights, H cm, of a type of plant', 'cm', 34, 5), ('masses, M grams, of apples from a farm', 'grams', 142, 18), ('lengths, L mm, of leaves from a tree', 'mm', 85, 12), ('marks, M, in a large national test', 'marks', 61, 14)]:
        v = th.split(', ')[1].split()[0]
        q1, q3 = mu - z * sd, mu + z * sd; up = q3 + 1.5 * (q3 - q1); p = norm.sf(up, mu, sd)
        assert abs(p - .003488) < 1e-5
        q = 'The %s are modelled by a normal distribution with mean %d and standard deviation %d' % (th, mu, sd)
        parts = [('Find the lower quartile and the upper quartile of %s.' % v, [['M1', 'P(%s < Q3) = 0.75 (or uses z = ±0.6745)' % v], ['A1', 'Q3 = awrt %s' % n3(q3)], ['A1', 'Q1 = awrt %s, by symmetry about %d' % (n3(q1), mu)]]),
                 ('An outlier is defined as a value more than 1.5 × interquartile range above the upper quartile or more than 1.5 × interquartile range below the lower quartile.\nFind the probability that a randomly chosen value of %s is an outlier.' % v,
                  [['M1', 'upper limit = %.2f + 1.5(%.2f - %.2f) = %.1f' % (q3, q3, q1, up)], ['M1', 'P(%s > %.1f) = 0.0035' % (v, up)], ['A1', 'doubles by symmetry: awrt 0.007']]),
                 ('In a random sample of 200 of these values, 9 are outliers. State, with a reason, what this suggests about the model.',
                  [['M1', 'expected number = 200 × 0.007 = 1.4'], ['A1', '9 is far more than 1.4, so the normal distribution may not be a suitable model']])]
        out.append(item('2.4.1 Normal distribution', 'Inverse normal', 1760, q, parts=parts, source='June 2019 Paper 31 Q2 (percentiles of a normal) with the outlier rule', tpl='tws_norm_outlier',
                        expl='The quartiles cut off 25% at each end, so work backwards from 0.75. Keep the quartiles unrounded in your calculator for part (b).'))
    return out


def f_indep_quad():
    out = []; x = symbols('x')
    for pa, pb, ctx in [('3/5', '1/2', ('plays a sport', 'plays an instrument')), ('7/10', '2/5', ('owns a bicycle', 'owns a skateboard')), ('4/5', '1/2', ('has a pet', 'has a garden')), ('3/5', '7/10', ('studies a language', 'studies a science')), ('9/10', '2/5', ('uses a laptop', 'uses a tablet'))]:
        A, B = R_(pa), R_(pb); X = A * B; a = A - X; b = B - X; o = 1 - a - b - X
        dc = lambda v: g_(float(v))
        rts = solve(expand((x + a) * (x + b) - x), x); assert set(rts) == {X, o} and X > o
        s = 1 - a - b
        q = 'A student is chosen at random from a large college.\nA is the event that the student %s and B is the event that the student %s.\nThe probability that only A happens is %s, the probability that only B happens is %s and P(A ∩ B) = x\nGiven that A and B are independent,' % (ctx[0], ctx[1], dc(a), dc(b))
        parts = [('show that x^2 - %sx + %s = 0' % (dc(s), dc(a * b)), [['B1', 'P(A) = x + %s and P(B) = x + %s' % (dc(a), dc(b))], ['M1', 'independent, so (x + %s)(x + %s) = x' % (dc(a), dc(b))], ['A1*', 'x^2 + %sx + %s = x, which gives the printed equation' % (dc(a + b), dc(a * b))]]),
                 ('Given also that P(A ∩ B) is greater than the probability that neither A nor B happens, find the value of x.', [['M1', 'solves the quadratic: x = %s or x = %s' % (dc(X), dc(o))], ['M1', 'P(neither) = 1 - %s - %s - x = %s - x and compares' % (dc(a), dc(b), dc(s))], ['A1', 'x = %s (then P(neither) = %s, but x = %s would give P(neither) = %s)' % (dc(X), dc(o), dc(o), dc(X))]]),
                 ('Write down P(B | A\'), giving a reason.', [['B1', '%s, because A and B are independent so P(B | A\') = P(B)' % dc(B)]])]
        out.append(item('2.3.0 Mutually exclusive and independent', 'Independent events', 1830, q, parts=parts, source='June 2023 Paper 31 Q1 with a quadratic', tpl='tws_indep_quad',
                        expl='Independent means P(A) × P(B) = P(A ∩ B), and both P(A) and P(B) contain x, so you get a quadratic. The two roots are P(A ∩ B) and P(neither), swapped over.'))
    return out


def f_btest_n():
    out = []
    for p, n, obs, al, thing, verb in [(.3, 25, 3, 5, 'customers at a cafe', 'pay with cash'), (.25, 30, 4, 5, 'visitors to a website', 'click on an advert'), (.4, 20, 3, 5, 'students at a college', 'walk to college'), (.2, 40, 4, 10, 'seeds of a certain type', 'fail to grow'), (.35, 30, 6, 5, 'drivers in a town', 'have a full tank')]:
        pv = binom.cdf(obs, n, p); a = al / 100; rej = pv < a; assert abs(pv - a) > .002
        cr = max([k for k in range(n) if binom.cdf(k, n, p) < a]); 
        N = math.floor(math.log(a) / math.log(1 - p)) + 1; assert (1 - p) ** N < a < (1 - p) ** (N - 1)
        q = 'In the past, %g%% of %s %s. A researcher believes that this percentage has now decreased.\nIn a random sample of %d of the %s, %d %s.' % (p * 100, thing, verb, n, thing, obs, verb)
        parts = [('Test the researcher\'s belief at the %d%% level of significance. State your hypotheses clearly.' % al, [['B1', 'H0: p = %g, H1: p < %g' % (p, p)], ['M1', 'X ~ B(%d, %g) and finds P(X ≤ %d)' % (n, p, obs)], ['A1', d4(pv)],
                  ['A1', '%s %s %g, so %s H0: there is %s evidence that the percentage has decreased' % (d4(pv), '<' if rej else '>', a, 'reject' if rej else 'do not reject', 'sufficient' if rej else 'insufficient')]]),
                 ('Find the critical region for this test, and state the actual level of significance.', [['M1', 'P(X ≤ %d) = %s and P(X ≤ %d) = %s' % (cr, d4(binom.cdf(cr, n, p)), cr + 1, d4(binom.cdf(cr + 1, n, p)))], ['A1', 'X ≤ %d' % cr], ['A1ft', '%s%%' % half_up(100 * binom.cdf(cr, n, p), 2)]]),
                 ('A second researcher wants to use a smaller sample of size n, with the same hypotheses and the same level of significance.\nFind the smallest value of n for which it is possible to reject H_0', [['M1', 'the strongest evidence is X = 0, so needs P(X = 0) = %g^n < %g' % (1 - p, a)], ['M1', 'n > (ln %g)/(ln %g) = %.2f (or trial of values)' % (a, 1 - p, math.log(a) / math.log(1 - p))], ['A1', 'n = %d' % N]])]
        out.append(item('2.5.1 Binomial hypothesis test', 'One-tailed tests', 1810, q, parts=parts, source='June 2023 Paper 31 Q2 with a sample size to find', tpl='tws_btest_n',
                        expl='In part (c), the test can only ever reject H0 if the most extreme result, 0, is in the critical region. Remember to swap the inequality sign when you divide by a negative log.'))
    return out


def f_two_layer():
    out = []
    for thing, p, n, k, box, m, j, big in [('light bulb', .04, 25, 1, 'box', 12, 10, 1), ('tulip bulb', .1, 20, 2, 'tray', 10, 8, 1), ('tile', .05, 30, 1, 'pack', 15, 10, 1), ('battery', .02, 40, 1, 'carton', 20, 18, 1), ('fuse', .08, 12, 1, 'pack', 16, 13, 1)]:
        a_ = 'a'
        p1 = binom.cdf(k, n, p); r1 = float(d4(p1)); p2 = 1 - binom.cdf(j - 1, m, r1); assert abs(p2 - (1 - binom.cdf(j - 1, m, p1))) < .001
        N = 600; mu = N * p; sd = math.sqrt(N * p * (1 - p)); c = int(mu + 1.3 * sd); pr = norm.sf(c - .5, mu, sd)
        pl = 'batteries' if thing == 'battery' else thing + 's'
        q = 'The probability that %s %s is faulty is %g, independently of all the others. The %s are sold in %s of %d' % (a_, thing, p, pl, box + ('es' if box == 'box' else 's'), n)
        parts = [('Find the probability that a randomly chosen %s contains at most %d faulty %s.' % (box, k, thing if k == 1 else pl), [['M1', 'X ~ B(%d, %g) and P(X ≤ %d)' % (n, p, k)], ['A1', 'awrt %s' % d4(p1)]]),
                 ('A shop buys %d %s. Find the probability that at least %d of them contain at most %d faulty %s.' % (m, box + ('es' if box == 'box' else 's'), j, k, thing if k == 1 else pl), [['M1', 'Y ~ B(%d, %s), using the answer to part (a)' % (m, d4(p1))], ['M1', 'P(Y ≥ %d) = 1 - P(Y ≤ %d)' % (j, j - 1)], ['A1', 'awrt %.3f' % p2]]),
                 ('A factory checks a random sample of %d of the %s. Use a normal approximation to estimate the probability that at least %d are faulty.' % (N, pl, c), [['B1', 'mean %g × %g = %g and variance %g' % (N, p, mu, N * p * (1 - p))], ['M1', 'uses N(%g, %g) with a continuity correction: P(F > %s)' % (mu, N * p * (1 - p), '%.1f' % (c - .5))], ['A1', 'awrt %.3f' % pr]]),
                 ('Give a reason why a normal approximation is suitable in part (c) but not for the number of faulty %s in one %s.' % (pl, box), [['B1', '%d × %g = %g is large (greater than 5), but %d × %g = %g is too small' % (N, p, mu, n, p, n * p)]])]
        out.append(item('2.4.2 Selecting distributions', 'Normal approximation', 1770, q, parts=parts, source='June 2024 Paper 31 Q1', tpl='tws_two_layer',
                        expl='In part (b) the thing being counted changes from faulty items to good %s, so the probability of success is your answer to part (a).' % (box + ('es' if box == 'box' else 's'))))
    return out


def f_sd_change():
    out = []
    for n, mean, sd, d, ctx in [(20, 54, 8, 5, 'marks in a test'), (25, 32, 6, 9, 'ages of the members of a club'), (16, 70, 10, 4, 'heart rates, in beats per minute, of a group of patients'), (30, 45, 5, 8, 'times, in minutes, taken to finish a puzzle'), (24, 18, 4, 3, 'hours worked in a week by a group of students')]:
        sx = n * mean; sxx = n * (sd * sd + mean * mean)
        new = sxx + (mean - d) ** 2 + (mean + d) ** 2; N = n + 2; var = new / N - mean ** 2; s2 = math.sqrt(var)
        inc = d > sd; assert (s2 > sd) == inc
        q = 'The %s are recorded for %d people. The results, x, are summarised by\nΣx = %d   Σx^2 = %d' % (ctx, n, sx, sxx)
        parts = [('Find the mean and the standard deviation of these results.', [['B1', 'mean = %d/%d = %d' % (sx, n, mean)], ['M1', '√(%d/%d - %d^2)' % (sxx, n, mean)], ['A1', '%d' % sd]]),
                 ('Two more people are added, with results a and b, where a < b. The mean does not change.\nGiven that b - a = %d, find the value of a and the value of b.' % (2 * d), [['M1', 'the mean of a and b is also %d, so a + b = %d' % (mean, 2 * mean)], ['A1', 'a = %d and b = %d' % (mean - d, mean + d)]]),
                 ('Without doing any further calculations, explain whether the standard deviation increases or decreases when these two results are included.', [['M1', 'both new results are %d from the mean, which is %s than the standard deviation, %d' % (d, 'more' if inc else 'less', sd)], ['A1', 'so the standard deviation %s' % ('increases' if inc else 'decreases')]])]
        out.append(item('2.2.2 Central tendency and variation', 'Combining data sets', 1660, q, parts=parts, source='Oct 2020 Paper 31 Q3', tpl='tws_sd_change',
                        expl='Standard deviation measures the typical distance from the mean. Values further away than one standard deviation pull it up, and values closer pull it down.'))
    return out


def f_log_reg():
    out = []
    for c, m, n, r, cv, al, lo, hi, what, per in [(1.8, .06, 10, .964, .5494, 5, 0, 9, 'the number of bacteria, y, in a dish', 'hour'), (3.2, -.04, 12, -.941, .4973, 5, 0, 11, 'the value, £y, of a van', 'year'), (2.1, .05, 8, .887, .6215, 5, 1, 8, 'the number, y, of members of a website', 'week'), (1.5, .09, 9, .952, .7498, 1, 0, 8, 'the number, y, of plants in a pond', 'month'), (2.7, -.03, 10, -.873, .5494, 5, 0, 18, 'the mass, y grams, of a substance', 'day')]:
        a, b = 10 ** c, 10 ** m; pc = (b - 1) * 100; pos = m > 0
        q = 'A student records %s, at time t %ss. The %d pairs of values are coded using w = log_10 (y)\nThe equation of the regression line of w on t is w = %g %s %gt, for values of t from %d to %d\nThe product moment correlation coefficient between t and w is %g' % (what, per, n, c, '+' if pos else '-', abs(m), lo, hi, r)
        parts = [('Test, at the %d%% level of significance, whether there is evidence of a %s correlation between t and w. The critical value is %s%.4f. State your hypotheses clearly.' % (al, 'positive' if pos else 'negative', '' if pos else '-', cv), [['B1', 'H0: ρ = 0, H1: ρ %s 0' % ('>' if pos else '<')], ['M1', '%g %s %s%.4f, so reject H0' % (r, '>' if pos else '<', '' if pos else '-', cv)], ['A1', 'there is evidence of a %s correlation between t and w' % ('positive' if pos else 'negative')]]),
                 ('Show that y = ab^t, giving the value of a and the value of b to 3 significant figures.', [['M1', 'y = 10^(%g %s %gt)' % (c, '+' if pos else '-', abs(m))], ['M1', '= 10^%g × (10^(%g))^t' % (c, m)], ['A1', 'a = awrt %s' % n3(a)], ['A1', 'b = awrt %s' % n3(b)]]),
                 ('Interpret the value of b in this model.', [['B1', 'each %s, y %s by about %s%%' % (per, 'increases' if pos else 'decreases', num(abs((float(n3(b)) - 1) * 100), 2))]]),
                 ('State, with a reason, whether the model should be used to estimate y when t = %d' % (hi * 4), [['B1', 'no, t = %d is a long way outside the data (%d to %d), so this is extrapolation and may not be reliable' % (hi * 4, lo, hi)]])]
        out.append(item('2.2.1 Scatter and regression', 'Coding with logarithms', 1730, q, parts=parts, source='June 2022 Paper 31 Q6', tpl='tws_log_reg',
                        expl='A straight line for log y against t means an exponential model. The number on its own gives a, and the gradient gives b as a power of 10.'))
    return out


FAMILIES = [f_norm_binom, f_norm_outlier, f_indep_quad, f_btest_n, f_two_layer, f_sd_change, f_log_reg]
NC = 'zzz'


def register_all(B, fams):
    import hashlib
    for fam in fams:
        for it in fam():
            key = text_key(it)
            if key in B.seen: continue
            B.seen.add(key); it.pop('_r')
            it['id'] = hashlib.sha1(key.encode()).hexdigest()[:12]
            B.items.append(it)


for _f in FAMILIES:
    _i = _f()[0]; RATE[_i['tpl'] + ':exam'] = _i['_r']


def register(B): register_all(B, FAMILIES)
