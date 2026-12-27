"""Paper 3 Statistics 4 (27 Dec 2026): more B kinds for 2.4.2 and 2.5.0, which ran out first when the paper picker was asked for
several papers in a row, and two more A* kinds for 2.3.1. See docs/paper3-guide.md."""
import math
from sympy import Rational as R_, sqrt
from fillkit import Fill, fr, near
from core import half_up
from p3kit import *

pc = lambda p: '%g' % (p * 100)
F = Fill(); RATE = F.RATE; register = F.register
SEL, LAN, CON = '2.4.2 Selecting distributions', '2.5.0 Language of hypothesis testing', '2.3.1 Conditional probability'
CM, HL, TC = 'Choosing a model', 'Hypothesis test language', 'Testing correlation'

s1 = F.kind(SEL, CM, 'pt_sel_normal_then_count', 1660, 'Spec 4.2 with 4.1 and 4.3 (a normal probability used in a binomial)')
@F.fam
def f_s1():
    out = []
    for th, wh, mu, sg, u, lim, side, bad, n, k in [('screws', 'length', 40, .8, 'mm', 39, 'less than', 'rejected', 20, 3), ('bags of rice', 'mass', 505, 4, 'g', 500, 'less than', 'underweight', 15, 2), ('bottles', 'volume', 752, 3, 'ml', 750, 'less than', 'underfilled', 12, 5),
                                                   ('apples', 'mass', 150, 18, 'g', 180, 'more than', 'sold as large', 30, 3), ('journeys', 'time', 34, 5, 'minutes', 40, 'more than', 'late', 25, 4)]:
        p = N_lt(lim, mu, sg) if side == 'less than' else N_gt(lim, mu, sg); p4 = round(p, 4); a = 1 - bc(k - 1, n, p4); b = 1 - bc(k - 1, n, p)
        assert abs(a - b) < 6e-4
        q = 'The %s of %s, L %s, is modelled by a normal distribution with mean %d %s and standard deviation %s %s.\nThe %s with %s %s %s %d %s are %s.' % (wh, th, u, mu, u, g_(sg), u, th, 'a ' + wh if wh != 'time' else 'a time', '', side, lim, u, bad)
        q = q.replace('  ', ' ')
        parts = [('Find the probability that one of the %s, chosen at random, is %s.' % (th, bad), [['B1', 'awrt %s' % d4(p)]]),
                 ('%d of the %s are chosen at random.\nState a suitable distribution for the number that are %s, giving the values of its parameters.' % (n, th, bad), [['M1', 'binomial'], ['A1ft', 'B(%d, %s)' % (n, d4(p))]]),
                 ('Find the probability that at least %d of these %d %s are %s.' % (k, n, th, bad), [['M1', '1 - P(X ≤ %d)' % (k - 1)], ['A1', 'awrt %s' % n3(b)]]),
                 ('State one assumption that you have made in part (b).', [['B1', 'whether one is %s does not depend on the others (they are independent)' % bad]])]
        out.append(s1(q, parts, 'Measuring gives a normal distribution and counting gives a binomial one. The answer to part (a) becomes the p of the binomial, so keep all of its decimal places.'))
    return out

s2 = F.kind(SEL, CM, 'pt_sel_name_each', 1600, 'Spec 4.3 (choosing between models)')
@F.fam
def f_s2():
    out = []
    for items in [
            [('the number of sixes when a fair dice is rolled 30 times', 'binomial, B(30, 1/6)'), ('the mass of a baby born in a large hospital', 'normal: it is continuous, and most values are close to the mean'), ('the number of times that a dice is rolled until the first six', 'neither: the number of trials is not fixed')],
            [('the number of heads when a fair coin is thrown 12 times', 'binomial, B(12, 0.5)'), ('the height of a woman chosen at random from a large town', 'normal: it is continuous, and most values are close to the mean'), ('the score when a fair dice is rolled once', 'neither: it is a discrete uniform distribution')],
            [('the number of defective bulbs in a random sample of 40 when 3% of bulbs are defective', 'binomial, B(40, 0.03)'), ('the time that a machine takes to fill a bottle', 'normal: it is continuous, and most values are close to the mean'), ('the number of red cards when 5 cards are taken from a pack of 10 without being put back', 'neither: the probability changes each time')],
            [('the number of correct answers when a student guesses 20 questions that each have 4 choices', 'binomial, B(20, 0.25)'), ('the length of a leaf from a certain tree', 'normal: it is continuous, and most values are close to the mean'), ('the number of cars that pass a school in one hour', 'neither: there is not a fixed number of trials')],
            [('the number of days in a week on which a bus is late, when the probability is 0.15 each day', 'binomial, B(7, 0.15)'), ('the error, in grams, when a scale weighs a bag', 'normal: it is continuous, and most values are close to the mean'), ('the yearly income of an adult chosen at random', 'neither: a few very large incomes make the distribution skewed')]]:
        q = 'Each of the following random variables may be modelled by a binomial distribution, by a normal distribution or by neither of these.'
        parts = [('State, with a reason, which model is suitable for\n(i) %s\n(ii) %s\n(iii) %s' % tuple(a for a, _ in items), [['B1', '(i) ' + items[0][1].split(',')[0]], ['B1', '(i) %s, as there is a fixed number of independent trials with two outcomes and the same probability' % items[0][1].split(', ', 1)[1]], ['B1', '(ii) ' + items[1][1].split(':')[0]], ['B1', '(ii) reason: ' + items[1][1].split(': ')[1]], ['B1', '(iii) ' + items[2][1]]])]
        out.append(s2(q, parts, 'Ask two questions. Am I counting successes in a fixed number of trials? Am I measuring something that bunches around a mean? If both answers are no, neither model fits.'))
    return out

s3 = F.kind(SEL, 'Checking a normal model', 'pt_sel_is_normal_ok', 1640, 'Spec 4.3 (judging a normal model from its mean and standard deviation)')
@F.fam
def f_s3():
    out = []
    for th, u, n, mu, sg, md, lo in [('the times that customers wait for a table', 'minutes', 120, 12, 9, 8.5, 0), ('the amounts that visitors spend in a shop', 'pounds', 200, 24, 20, 15, 0), ('the distances that pupils travel to school', 'km', 150, 3.2, 2.6, 2.1, 0), ('the lengths of phone calls to an office', 'minutes', 90, 6, 5, 3.8, 0), ('the daily rainfall at a weather station', 'mm', 184, 2.5, 4, .4, 0)]:
        p = N_lt(0, mu, sg)
        q = 'A researcher records %s, in %s, for a sample of %d.\nThe mean is %s, the median is %s and the standard deviation is %s\nThe researcher suggests that N(%s, %s^2) is a suitable model.' % (th, u, n, g_(mu), g_(md), g_(sg), g_(mu), g_(sg))
        parts = [('Use this model to find the probability of a value that is less than 0', [['B1', 'awrt %s' % n3(p)]]),
                 ('Hence comment on the suitability of the model.', [['B1', 'a value below 0 is impossible, but the model gives it a probability of about %s%%, so the model is not suitable' % half_up(p * 100, 0)]]),
                 ('Give another reason, using the mean and the median, why the model may not be suitable.', [['M1', 'the mean is greater than the median, but for a normal distribution they are equal'], ['A1', 'so the data are positively skewed and not symmetrical']])]
        out.append(s3(q, parts, 'A normal curve is symmetrical and almost all of it lies within three standard deviations of the mean. If mean - 3 × sd is far below 0 for something that cannot be negative, the model fails.'))
    return out

t1 = F.kind(LAN, HL, 'pt_lang_write_hyp', 1590, 'Spec 5.1 (hypotheses from words)')
@F.fam
def f_t1():
    out = []
    for A, B, C in [(('A seed company claims that 85% of its seeds germinate. A gardener believes that fewer than this germinate.', 'H_0: p = 0.85, H_1: p < 0.85'), ('A machine fills bags with a mean mass of 500 g. The manager wants to know whether the mean has changed.', 'H_0: μ = 500, H_1: μ ≠ 500'), ('A doctor believes that there is a positive correlation between age and blood pressure.', 'H_0: ρ = 0, H_1: ρ > 0')),
                    (('In the past, 30% of customers paid in cash. A shopkeeper thinks that this proportion has changed.', 'H_0: p = 0.3, H_1: p ≠ 0.3'), ('The mean time for a journey was 42 minutes. A driver claims that a new road has reduced it.', 'H_0: μ = 42, H_1: μ < 42'), ('A teacher wants to know whether there is any correlation between hours of sleep and test marks.', 'H_0: ρ = 0, H_1: ρ ≠ 0')),
                    (('A dice is thought to be biased so that it shows a six too often.', 'H_0: p = 1/6, H_1: p > 1/6'), ('The mean life of a battery was 30 hours. The maker claims that a new design lasts longer.', 'H_0: μ = 30, H_1: μ > 30'), ('A farmer believes that there is a negative correlation between rainfall in May and the mass of the crop.', 'H_0: ρ = 0, H_1: ρ < 0')),
                    (('A clinic says that 1 in 5 patients miss an appointment. After sending messages, a nurse believes that the proportion is lower.', 'H_0: p = 0.2, H_1: p < 0.2'), ('Adult fish of one kind have a mean length of 24 cm. A scientist believes that those in a certain lake are longer.', 'H_0: μ = 24, H_1: μ > 24'), ('A runner wants to know whether there is any correlation between temperature and running time.', 'H_0: ρ = 0, H_1: ρ ≠ 0')),
                    (('A coin is thought to be biased, but nobody knows in which direction.', 'H_0: p = 0.5, H_1: p ≠ 0.5'), ('The mean mark in a test was 61. A school believes that a new course has raised it.', 'H_0: μ = 61, H_1: μ > 61'), ('An engineer believes that there is a positive correlation between the speed of a machine and the number of faults.', 'H_0: ρ = 0, H_1: ρ > 0'))]:
        two = [x for x in (('a', A), ('b', B), ('c', C)) if '≠' in x[1][1]]
        parts = [('Write down suitable hypotheses for a test in this case.\n%s' % A[0], [['B1', A[1]]]), ('Write down suitable hypotheses for a test in this case.\n%s' % B[0], [['B1', B[1]]]), ('Write down suitable hypotheses for a test in this case.\n%s' % C[0], [['B1', C[1]]]),
                 ('State which of these tests, if any, are two-tailed, and explain how a 5% level of significance is used in a two-tailed test.', [['B1', ' and '.join('part (%s)' % l for l, _ in two) + (' is' if len(two) == 1 else ' are') + ' two-tailed' if two else 'none of them'], ['B1', '2.5% is used in each tail']])]
        out.append(t1('The letters p, μ and ρ stand for a proportion, a mean and a correlation coefficient in a population.', parts, 'H_0 always has an equals sign. The words "fewer", "longer" or "positive" give a one-tailed test, and "changed" or "any" gives a two-tailed one.'))
    return out

t2 = F.kind(LAN, HL, 'pt_lang_critical_region', 1660, 'Spec 5.2 (critical region and actual level of significance)')
@F.fam
def f_t2():
    out = []
    for th, p, n, up, obs, bel in [('patients recover within a week', .4, 25, True, 14, 'a new drug has increased the proportion'), ('emails are spam', .3, 40, False, 7, 'a new filter has reduced the proportion'), ('voters support a plan', .4, 30, True, 19, 'the proportion has increased'),
                                   ('parcels arrive late', .2, 50, False, 6, 'the proportion has decreased'), ('students cycle to college', .15, 40, True, 11, 'the proportion has increased')]:
        if up: c = next(k for k in range(n) if 1 - bc(k - 1, n, p) < .05); al = 1 - bc(c - 1, n, p); nxt = 1 - bc(c - 2, n, p); cr = 'X ≥ %d' % c; rej = obs >= c; r = [['M1', 'P(X ≥ %d) = %s and P(X ≥ %d) = %s' % (c - 1, d4(nxt), c, d4(al))]]
        else: c = max(k for k in range(n) if bc(k, n, p) < .05); al = bc(c, n, p); nxt = bc(c + 1, n, p); cr = 'X ≤ %d' % c; rej = obs <= c; r = [['M1', 'P(X ≤ %d) = %s and P(X ≤ %d) = %s' % (c, d4(al), c + 1, d4(nxt))]]
        assert abs(al - .05) > .001 and abs(nxt - .05) > .001
        q = 'In the past, %s%% of %s.\nA researcher believes that %s. A random sample of %d is taken and X is the number in the sample for which this is true.' % (pc(p), th.split(' ')[0] + ' ' + ' '.join(th.split(' ')[1:]), bel, n)
        parts = [('Write down suitable hypotheses for a test of this belief.', [['B1', 'H_0: p = %s, H_1: p %s %s' % (g_(p), '>' if up else '<', g_(p))]]),
                 ('Using a 5% level of significance, find the critical region for the test.', r + [['A1', cr]]),
                 ('State the actual level of significance of this test.', [['B1ft', '%s (or %s%%)' % (d4(al), half_up(al * 100, 2))]]),
                 ('In the sample, X = %d\nState, with a reason, whether there is evidence to support the belief of the researcher.' % obs, [['M1', '%d is %s the critical region' % (obs, 'in' if rej else 'not in')], ['A1', 'so there is %s that %s' % (evid(rej), bel)]])]
        out.append(t2(q, parts, 'The critical region is the set of results that would make you reject H_0. Its total probability must be less than 5%, so go to the first value that brings it under.'))
    return out

t3 = F.kind(LAN, TC, 'pt_lang_corr_two_tail', 1630, 'Spec 5.1 (a two-tailed test for correlation)')
@F.fam
def f_t3():
    out = []
    for a, b, n, r in [('the temperature at noon', 'the number of ice creams sold', 12, .61), ('the age of a tree', 'the number of birds in it', 20, .39), ('the time spent on social media', 'the hours of sleep', 16, -.54), ('the price of a house', 'its distance from the centre of a city', 24, -.36), ('the height of a pupil', 'the time to run 100 m', 10, -.58)]:
        cv = rcrit(n, .025); rej = abs(r) > float(cv); assert abs(abs(r) - float(cv)) > .01
        q = 'A random sample of %d is used to find out whether there is any correlation between %s and %s.\nThe product moment correlation coefficient for the sample is %s' % (n, a, b, g_(r))
        parts = [('Test, at the 5% level of significance, whether there is evidence of a correlation.\nState your hypotheses and the critical value used.', [['B1', 'H_0: ρ = 0, H_1: ρ ≠ 0'], ['M1', 'critical value ±%s (2.5%% in each tail, n = %d)' % (cv, n)], ['A1', '%s %s %s, so there is %s of a correlation between %s and %s' % (g_(abs(r)), '>' if rej else '<', cv, evid(rej), a, b)]]),
                 ('A student says that this shows that %s %s %s.\nComment on this statement.' % (('a change in ' + a), 'causes a change in', b), [['B1', 'correlation does not mean that one causes the other; another variable could affect both' if rej else 'there is not enough evidence of a correlation, and correlation would not prove a cause in any case']]),
                 ('State what is meant by the population in this test.', [['B1', 'all of the pairs of values from which the sample was taken, not just the %d in the sample' % n]])]
        out.append(t3(q, parts, 'The word "any" means a two-tailed test, so look up half of the significance level. Compare the size of r with the critical value and ignore its sign.'))
    return out

t4 = F.kind(LAN, HL, 'pt_lang_terms_used', 1580, 'Spec 5.1 (the words of a test, each used on one example)')
@F.fam
def f_t4():
    out = []
    for who, p, n, cr, obs, th, up in [('Mia', .25, 20, 9, 7, 'winning a game', True), ('Noah', .6, 15, 5, 4, 'passing a test at the first attempt', False), ('Priya', .1, 30, 7, 8, 'finding a fault in a phone', True), ('Tomos', .5, 18, 5, 6, 'a coin showing heads', False), ('Zara', .35, 24, 13, 13, 'a customer buying a drink', True)]:
        al = 1 - bc(cr - 1, n, p) if up else bc(cr, n, p); assert al < .05 and ((1 - bc(cr - 2, n, p)) if up else bc(cr + 1, n, p)) > .05, (who, al); rej = obs >= cr if up else obs <= cr
        q = '%s tests H_0: p = %s against H_1: p %s %s at the 5%% level of significance, where p is the probability of %s.\nThe test statistic is X, the number of times that this happens in %d trials.\nThe critical region is X %s %d' % (who, g_(p), '>' if up else '<', g_(p), th, n, '≥' if up else '≤', cr)
        parts = [('State the distribution of X when H_0 is true.', [['B1', 'B(%d, %s)' % (n, g_(p))]]), ('Explain what is meant by the critical region.', [['B1', 'the values of X for which H_0 is rejected']]),
                 ('State the range of values of X for which H_0 is not rejected.', [['B1', '0 to %d' % (cr - 1) if up else '%d to %d' % (cr + 1, n)]]),
                 ('Find the probability that H_0 is rejected when it is in fact true.', [['B1', 'P(X %s %d) = %s' % ('≥' if up else '≤', cr, d4(al))]]),
                 ('The value of X is %d\nState the conclusion of the test in context.' % obs, [['B1', '%s H_0: there is %s that the probability of %s is %s than %s' % ('reject' if rej else 'do not reject', evid(rej), th, 'greater' if up else 'less', g_(p))]])]
        out.append(t4(q, parts, 'Each word has one exact meaning. The actual significance level is the probability of landing in the critical region by chance, when H_0 is true.'))
    return out

VEN, TREE = 'Conditional probability with Venn diagrams', 'Tree diagrams'
c1 = F.kind(CON, TREE, 'pt_cond_screen_repeat', 1940, 'Spec 3.2 with 3.3 (a screening test used more than once)')
@F.fam
def f_c1():
    out = []
    for dis, pv, a, b in [('a virus', R_(1, 50), R_(9, 10), R_(1, 20)), ('a rare allergy', R_(1, 100), R_(19, 20), R_(1, 25)), ('a disease', R_(1, 40), R_(4, 5), R_(1, 10)), ('a blood condition', R_(3, 100), R_(9, 10), R_(1, 10)), ('an infection', R_(1, 25), R_(17, 20), R_(1, 20))]:
        t = pv * a + (1 - pv) * b; one = pv * a / t; two = pv * a * a / (pv * a * a + (1 - pv) * b * b); k = 2
        p = 1.0 * float(pv); seq = []
        m = 0
        while p < .999: p = p * float(a) / (p * float(a) + (1 - p) * float(b)); m += 1
        rr = float(a / b); od = float(pv / (1 - pv)); assert m == math.ceil(math.log(999 / od) / math.log(rr)); assert abs(math.log(999 / od) / math.log(rr) - round(math.log(999 / od) / math.log(rr))) > .02
        f = lambda v: g_(float(v))
        q = 'The proportion of people in a town who have %s is %s\nA test is positive for a proportion %s of the people who have it, and for a proportion %s of the people who do not have it.\nFor any one person, the results of repeated tests are independent.' % (dis, f(pv), f(a), f(b))
        parts = [('A person chosen at random tests positive. Find the probability that the person has %s.' % dis, [['M1', 'P(positive) = %s × %s + %s × %s = %s' % (f(pv), f(a), f(1 - pv), f(b), f(t))], ['A1', '%s ÷ %s = awrt %s' % (f(pv * a), f(t), n3(float(one)))]]),
                 ('The same person is tested again and is positive again.\nShow that the probability that the person has %s is now %s, to 3 significant figures.' % (dis, n3(float(two))), [['M1', '%s × %s^2 for a person who has it, and %s × %s^2 for one who does not' % (f(pv), f(a), f(1 - pv), f(b))], ['A1*', '%s ÷ (%s + %s), which rounds to the result' % (f(pv * a * a), f(pv * a * a), f((1 - pv) * b * b))]]),
                 ('Find the least number of positive tests in a row for which the probability that the person has %s is greater than 0.999' % dis, [['M1', '(%s × %s^n)/(%s × %s^n + %s × %s^n) > 0.999' % (f(pv), f(a), f(pv), f(a), f(1 - pv), f(b))], ['M1', 'rearranges to %s^n > 999 × %s ÷ %s and takes logs, or tries values of n' % (g_(rr) if abs(rr - round(rr, 2)) < 1e-9 else '(%s ÷ %s)' % (f(a), f(b)), f(1 - pv), f(pv))], ['A1', 'n = %d' % m]])]
        out.append(c1(q, parts, 'Most people do not have it, so the few false positives from a large group can outnumber the true ones. Each extra positive test multiplies the odds by the same number.'))
    return out
