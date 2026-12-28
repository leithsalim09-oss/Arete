"""Paper 3 Statistics 6 (27 Dec 2026): new kinds at grade B for the five Statistics topics (and 2.4.0, which was on the edge) that could not fill three 40 mark B papers in a row.
Every probability is worked out here from the distribution itself. See docs/mock-bank/paper3-fill.md."""
import math
from sympy import Rational as R_
from fillkit import Fill, near, dp, sf, wk, fr

F = Fill(); RATE = F.RATE; register = F.register
SA, RE, EV, BT, NT = '2.1.0 Populations and sampling', '2.2.1 Scatter and regression', '2.3.0 Mutually exclusive and independent', '2.5.1 Binomial hypothesis test', '2.5.2 Normal hypothesis test'
Phi = lambda z: .5 * (1 + math.erf(z / math.sqrt(2)))
def upto(k, n, p): return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))

# ================================================================ 2.1.0
a1 = F.kind(SA, 'Sampling methods', 'ps_samp_quota', 1620, 'Spec 1.1 (quota sampling, and how it differs from stratified sampling)')
@F.fam
def f_a1():
    out = []
    for who, place, g, n in [('Hana', 'a shopping centre', [('men', 24), ('women', 26)], 50), ('Omar', 'a railway station', [('people under 30', 25), ('people aged 30 or over', 35)], 60), ('Jess', 'a sports centre', [('members', 45), ('visitors', 15)], 60), ('Luca', 'a cinema', [('adults', 28), ('children', 12)], 40), ('Mina', 'a town centre', [('residents', 55), ('tourists', 25)], 80), ('Tom', 'a university', [('first-year students', 30), ('other students', 40)], 70)]:
        assert sum(v for _, v in g) == n; (a, na), (b, nb) = g
        out.append(a1('%s wants the opinions of people at %s. %s stops people as they walk past and asks them questions, until answers have been collected from exactly %d %s and %d %s.' % (who, place, who, na, a, nb, b),
                      [('Name this sampling method.', [['B1', 'quota sampling']]),
                       ('Give one advantage of this method in this situation.', [['B1', 'no sampling frame (a list of everyone at %s) is needed, or it is quick and cheap' % place]]),
                       ('Give one reason why the sample might be biased.', [['B1', '%s chooses which people to stop, so it is not random, or people who are in a hurry are less likely to stop' % who]]),
                       ('State what is needed to take a stratified sample instead, and how the people in each group would then be chosen.', [['B1', 'a list of the population, divided into the two groups'], ['B1', 'by taking a simple random sample from each group']])],
                      'Quota and stratified samples both have a fixed number from each group. The difference is that only a stratified sample is random within the groups.'))
    return out

a2 = F.kind(SA, 'Sampling methods', 'ps_samp_random_numbers', 1600, 'Spec 1.1 (a simple random sample taken with random numbers)')
@F.fam
def f_a2():
    out = []
    D = [('A manager wants a simple random sample of 5 from the 80 workers in a factory. The workers are numbered from 01 to 80.', 80, 5, [47, 93, 12, 47, 5, 88, 66, 31, 20]), ('A teacher wants a simple random sample of 4 from a list of 65 pupils. The pupils are numbered from 01 to 65.', 65, 4, [71, 38, 9, 38, 64, 90, 22, 15]), ('A farmer wants a simple random sample of 5 from 75 trees. The trees are numbered from 01 to 75.', 75, 5, [16, 82, 74, 3, 16, 99, 51, 40, 27]),
         ('A librarian wants a simple random sample of 4 from 90 books on a shelf. The books are numbered from 01 to 90.', 90, 4, [95, 60, 8, 60, 33, 97, 71, 54]), ('A coach wants a simple random sample of 5 from the 60 members of a club. The members are numbered from 01 to 60.', 60, 5, [59, 77, 24, 24, 6, 83, 41, 18, 30]), ('A nurse wants a simple random sample of 4 from a list of 72 patients. The patients are numbered from 01 to 72.', 72, 4, [80, 11, 68, 11, 94, 29, 45, 3])]
    for st, N, n, R in D:
        ch, big, rep = [], [], []
        for v in R:
            if len(ch) == n: break
            if v > N: big.append(v)
            elif v in ch: rep.append(v)
            else: ch.append(v)
        assert len(ch) == n and big and rep; f = lambda L_: ', '.join('%02d' % v for v in L_)
        out.append(a2('%s\nA calculator gives these random numbers, in this order.\n%s' % (st, ',  '.join('%02d' % v for v in R)),
                      [('Use the random numbers to find the numbers in the sample.', [['M1', 'leaves out numbers greater than %d' % N], ['M1', 'leaves out %s the second time that it appears' % f(rep[:1])], ['A1', f(ch)]]),
                       ('State the sampling frame.', [['B1', 'the numbered list of all %d' % N]]),
                       ('State what is meant by a simple random sample of size %d' % n, [['B1', 'every possible sample of size %d has the same chance of being chosen' % n]])],
                      'Go through the numbers in order. Ignore any that are not on the list and any that have already been used, and stop when the sample is full.'))
    return out

# ================================================================ 2.2.1
b1 = F.kind(RE, 'Coding with logarithms', 'ps_reg_log_power', 1660, 'Spec 2.1 with Pure 6.6 (a power model from a line of logarithms)')
@F.fam
def f_b1():
    out = []
    for x_, y_, u, c, m, X in [('the length of a fish, L cm,', 'its mass, M grams,', ('L', 'M'), -2.1, 3.1, 30), ('the diameter of a tree, d cm,', 'its height, h metres,', ('d', 'h'), .25, .62, 35), ('the mass of an animal, w kg,', 'its heart rate, r beats per minute,', ('w', 'r'), 2.38, -.25, 60), ('the area of an island, A km^2,', 'the number of types of bird, S,', ('A', 'S'), .85, .28, 500), ('the speed of a car, v km per hour,', 'the distance that it needs to stop, D metres,', ('v', 'D'), -1.9, 1.85, 80), ('the number of workers, k,', 'the time to finish a job, T hours,', ('k', 'T'), 2.05, -.88, 12)]:
        p, q = u; a = 10 ** c; Y = a * X ** m; near(math.log10(Y), c + m * math.log10(X)); ln = 'log_10 (%s) = %g %s %g log_10 (%s)' % (q, c, '-' if m < 0 else '+', abs(m), p)
        out.append(b1('A scientist collects data on %s and %s The data is coded with logarithms, and the equation of the regression line is\n%s' % (x_, y_.rstrip(',') + '.', ln),
                      [('Show that %s = a%s^n, where a and n are constants. State the value of n, and find the value of a to 3 significant figures.' % (q, p), [['M1', 'uses the laws of logarithms: %s = 10^(%g) × %s^(%g)' % (q, c, p, m)], ['A1', 'n = %g' % m], ['A1', 'a = %s' % sf(a)]]),
                       ('Use the model to estimate the value of %s when %s = %d. Give your answer to 2 significant figures.' % (q, p, X), [['M1', 'log_10 (%s) = %g + (%g) × log_10 (%d) = %s' % (q, c, m, X, wk(math.log10(Y), 4))], ['A1', two(Y)]])],
                      'When both variables are coded with logarithms, the model is a power of x. The gradient is the power, and the intercept is the logarithm of a.'))
    return out
def two(v):
    m = 10 ** (math.floor(math.log10(v)) - 1); f = v / m; assert abs(f - math.floor(f) - .5) > .03, v; r = round(f) * m
    return '%d' % round(r) if m >= 1 else dp(v, -round(math.log10(m)))

b2 = F.kind(RE, 'Regression lines', 'ps_reg_direction', 1630, 'Spec 2.1 (explanatory variable, a difference from the line, and a line used backwards)')
@F.fam
def f_b2():
    out = []
    for s, x_, y_, u, v, a, b, lo, hi, X, Y, big in [('A shop records', 'the number of hours of sunshine, s, each day', 'the number of ice creams sold, n', 's', 'n', 40, 12.5, 1, 11, 6, 122, 'ice creams'), ('A gardener records', 'the amount of water, w ml, given to a plant each day', 'the height of the plant, h cm, after a month', 'w', 'h', 8, .06, 50, 300, 200, 18.5, 'cm'), ('A coach records', 'the number of hours, t, that a runner trains each week', 'the time, m minutes, that the runner takes for a race', 't', 'm', 68, -1.8, 2, 14, 10, 53, 'minutes'),
                                     ('A school records', 'the number of days, d, that a pupil was absent', 'the mark, k, of the pupil in a test', 'd', 'k', 74, -1.4, 0, 20, 5, 71, 'marks'), ('A garage records', 'the age, a years, of a car', 'the cost, c pounds, of its service', 'a', 'c', 95, 18, 1, 12, 7, 210, 'pounds'), ('A cafe records', 'the temperature outside, x °C', 'the number of hot drinks sold, y', 'x', 'y', 180, -4.5, 0, 24, 16, 120, 'drinks')]:
        e = a + b * X; d = Y - e; assert abs(d) > .5
        out.append(b2('%s %s, and %s. The values of %s are from %d to %d.\nThe equation of the regression line of %s on %s is\n%s = %g %s %g%s' % (s, x_, y_, u, lo, hi, v, u, v, a, '-' if b < 0 else '+', abs(b), u),
                      [('State which variable is the explanatory variable.', [['B1', u]]),
                       ('One of the values recorded was %s = %g when %s = %g. Find how far this value is above or below the value given by the regression line.' % (v, Y, u, X), [['M1', '%g %s %g × %g = %g' % (a, '-' if b < 0 else '+', abs(b), X, e)], ['A1', '%g %s %s the line' % (round(abs(d), 6), big, 'above' if d > 0 else 'below')]]),
                       ('Give a reason why the equation should not be used to estimate %s when %s = %g' % (v, u, hi * 2), [['B1', '%g is outside the range of the data, so this is extrapolation and is unreliable' % (hi * 2)]]),
                       ('Give a reason why the equation should not be used to estimate a value of %s from a value of %s.' % (u, v), [['B1', 'it is the regression line of %s on %s, so it is only suitable for estimating %s' % (v, u, v)]])],
                      'A regression line of y on x is made for finding y. It only works for values of x that are inside the range of the data.'))
    return out

b3 = F.kind(RE, 'Correlation', 'ps_reg_compare_r', 1590, 'Spec 2.4 (values of r read and compared, and what they do not show)')
@F.fam
def f_b3():
    out = []
    for A, B, ra, rb, p, q in [('the height and the mass of 20 children', 'the height and the test mark of the same children', .91, .08, 'height', 'mass'), ('the age and the value of 15 cars', 'the age and the length of the same cars', -.88, .12, 'age', 'value'), ('the hours of sunshine and the sales of sun cream on 30 days', 'the hours of sunshine and the sales of bread on the same days', .84, -.05, 'hours of sunshine', 'sales of sun cream'),
                                ('the height above sea level and the temperature of 25 towns', 'the height above sea level and the population of the same towns', -.93, -.21, 'height above sea level', 'temperature'), ('the distance and the cost of 18 taxi journeys', 'the distance and the age of the driver for the same journeys', .96, -.11, 'distance', 'cost'), ('the number of lessons and the number of mistakes of 22 learner drivers', 'the number of lessons and the height of the same drivers', -.79, .15, 'number of lessons', 'number of mistakes')]:
        s = 'positive' if ra > 0 else 'negative'
        q_ = 'large' if ra > 0 else 'small'
        out.append(b3('The product moment correlation coefficient is worked out for two sets of data.\nData set 1: %s, with r = %g\nData set 2: %s, with r = %g' % (A, ra, B, rb),
                      [('Describe the correlation in data set 1, and explain what it means in this context.', [['B1', 'strong %s correlation' % s], ['B1', 'large values of the %s tend to go with %s values of the %s' % (p, q_, q)]]),
                       ('Describe the correlation in data set 2.', [['B1', 'little or no correlation (accept: very weak %s correlation)' % ('positive' if rb > 0 else 'negative')]]),
                       ('A student says that data set 1 proves that a change in the first variable causes a change in the second. Comment on this claim.', [['B1', 'correlation does not prove that one variable causes a change in the other']])],
                      'The sign of r gives the direction and its size gives the strength. Always answer in the words of the question, and never say that one thing causes the other.'))
    return out

# ================================================================ 2.3.0
c1 = F.kind(EV, 'Independent events', 'ps_event_two_way', 1610, 'Spec 3.1 (independence from a two-way table)')
@F.fam
def f_c1():
    out = []
    D = [('80 people at a gym', 'Swims', 'Does not swim', 'Under 40', '40 or over', 18, 30, 12, 20, 'swims', 'is under 40'), ('120 pupils', 'Walks', 'Does not walk', 'Year 7', 'Year 8', 27, 33, 30, 30, 'walks', 'is in Year 7'), ('200 customers', 'Pays by card', 'Pays by cash', 'Morning', 'Afternoon', 60, 20, 90, 30, 'pays by card', 'comes in the morning'),
         ('150 books', 'Fiction', 'Not fiction', 'Hardback', 'Paperback', 20, 25, 58, 47, 'is fiction', 'is a hardback'), ('100 cars', 'Electric', 'Not electric', 'Red', 'Not red', 6, 14, 24, 56, 'is electric', 'is red'), ('60 dogs', 'Trained', 'Not trained', 'Puppy', 'Adult', 5, 15, 24, 16, 'is trained', 'is a puppy')]
    for w, c1_, c2_, r1, r2, a, b, c, d, ea, eb in D:
        n = a + b + c + d; assert str(n) == w.split()[0]; pa, pb, pab = R_(a + c, n), R_(a + b, n), R_(a, n); ind = pa * pb == pab
        noun = {'people at a gym': 'person'}.get(w.split(' ', 1)[1], w.split(' ', 1)[1].rstrip('s'))
        out.append(c1_mk(w, noun, c1_, c2_, r1, r2, a, b, c, d, ea, eb, n, pa, pb, pab, ind))
    assert sum('are independent' in str(q) and 'not independent' not in str(q['parts'][2]) for q in out) >= 1; return out
def c1_mk(w, noun, c1_, c2_, r1, r2, a, b, c, d, ea, eb, n, pa, pb, pab, ind):
    return c1('The two-way table gives information about %s.\nGroup | %s | %s\n%s | %d | %d\n%s | %d | %d\nOne %s is chosen at random. A is the event that the %s %s and B is the event that the %s %s.' % (w, c1_, c2_, r1, a, b, r2, c, d, noun, noun, ea, noun, eb),
              [('Find P(A) and P(B).', [['B1', 'P(A) = %d/%d = %s' % (a + c, n, fr(pa)) if fr(pa) != '%d/%d' % (a + c, n) else 'P(A) = ' + fr(pa)], ['B1', 'P(B) = %d/%d = %s' % (a + b, n, fr(pb)) if fr(pb) != '%d/%d' % (a + b, n) else 'P(B) = ' + fr(pb)]]),
               ('Find P(A ∪ B).', [['M1', '%s + %s - %s, or adds three numbers in the table and divides by %d' % (fr(pa), fr(pb), fr(pab), n)], ['A1', fr(pa + pb - pab)]]),
               ('Determine whether or not the events A and B are independent.', [['M1', 'P(A) × P(B) = %s and P(A ∩ B) = %s' % (fr(pa * pb), fr(pab))], ['A1', 'these are equal, so A and B are independent' if ind else 'these are not equal, so A and B are not independent']])],
              'Independent events have P(A) × P(B) = P(A ∩ B). Work out both sides separately and compare them. A guess from the numbers gets no marks.')

c2 = F.kind(EV, 'Mutually exclusive events', 'ps_event_either', 1650, 'Spec 3.1 (an unknown probability for exclusive and for independent events)')
@F.fam
def f_c2():
    out = []
    for a, u in [((2, 5), (7, 10)), ((1, 4), (5, 8)), ((3, 10), (4, 5)), ((1, 3), (3, 4)), ((1, 5), (3, 5)), ((3, 8), (3, 4))]:
        pa, pu = R_(*a), R_(*u); ex = pu - pa; ind = (pu - pa) / (1 - pa); assert 0 < ex < ind < 1; near(float(pa + ind - pa * ind), float(pu))
        out.append(c2('The events A and B are such that\nP(A) = %s     P(B) = p     P(A ∪ B) = %s' % (fr(pa), fr(pu)),
                      [('Find the value of p in the case when A and B are mutually exclusive.', [['M1', 'P(A ∩ B) = 0, so %s + p = %s' % (fr(pa), fr(pu))], ['A1', 'p = %s' % fr(ex)]]),
                       ('Find the value of p in the case when A and B are independent.', [['M1', 'P(A ∩ B) = %sp' % ('(%s)' % fr(pa))], ['M1', '%s + p - (%s)p = %s' % (fr(pa), fr(pa), fr(pu))], ['A1', 'p = %s' % fr(ind)]])],
                      'Both cases use P(A ∪ B) = P(A) + P(B) - P(A ∩ B). The last term is 0 for mutually exclusive events, and it is the product of the two probabilities for independent events.'))
    return out

# ================================================================ 2.5.1
d1 = F.kind(BT, 'Two-tailed tests', 'ps_btest_two_tail', 1670, 'Spec 5.2 (a two-tailed test with half of the significance level in each tail)')
@F.fam
def f_d1():
    out = []
    for st, p, n, x_, what in [('A spinner has 5 equal sections, one of which is blue. Ravi thinks that the spinner may be biased. In 40 spins, it lands on blue 14 times.', .2, 40, 14, 'the probability of landing on blue has changed from 0.2'), ('A coin is thrown 30 times and shows heads 10 times. Nell wants to test whether the coin is biased.', .5, 30, 10, 'the coin is biased'), ('In the past, 35% of the visitors to a museum bought a guidebook. The museum changes the cover of the book. In a random sample of 50 visitors, 9 buy one.', .35, 50, 9, 'the proportion of visitors who buy a guidebook has changed'),
                                ('A dice is thrown 60 times and shows a six 16 times. Kofi wants to test whether the probability of a six is different from 1/6', 1 / 6, 60, 16, 'the probability of a six is different from 1/6'), ('It is known that 60% of seeds of one type grow. The seeds are kept in a new kind of box. In a random sample of 45 seeds, 34 grow.', .6, 45, 34, 'the proportion of seeds that grow has changed'), ('In the past, 45% of the members of a club voted in its election. This year, in a random sample of 35 members, 10 voted.', .45, 35, 10, 'the proportion of members who vote has changed')]:
        up = x_ > n * p; pr = 1 - upto(x_ - 1, n, p) if up else upto(x_, n, p); rej = pr < .025; assert abs(pr - .025) > .001; pt = '1/6' if abs(p - 1 / 6) < 1e-9 else '%g' % p; ev = 'P(X ≥ %d)' % x_ if up else 'P(X ≤ %d)' % x_
        out.append(d1('%s\nTest, at the 5%% level of significance, whether there is evidence that %s. State your hypotheses clearly.' % (st, what),
                      [['B1', 'H_0: p = %s, H_1: p ≠ %s' % (pt, pt)], ['M1', 'uses X ~ B(%d, %s) to find %s' % (n, pt, ev)], ['A1', '%s = %s' % (ev, dp(pr, 4))], ['M1', 'compares with 0.025, as the test has two tails: %s %s 0.025' % (dp(pr, 4), '<' if rej else '>')], ['A1', '%s H_0. There is %s that %s' % ('reject' if rej else 'do not reject', 'evidence' if rej else 'not enough evidence', what)]],
                      'The question asks about any change, so half of the 5% goes in each tail. Find the probability of the result or anything more extreme, on the side where the result is.'))
    return out

# ================================================================ 2.5.2
e1 = F.kind(NT, 'Testing a mean', 'ps_ntest_two_tail', 1660, 'Spec 5.3 (a two-tailed test for a mean with a p-value)')
@F.fam
def f_e1():
    out = []
    for st, u, mu, sd_, n, xb, lev in [('The time that a bus takes to complete its route is normally distributed with mean 42 minutes and standard deviation 5 minutes. The route is changed. The mean time of a random sample of 25 journeys on the new route is 44.3 minutes.', 'time', 42, 5, 25, 44.3, .05), ('The mass of a loaf made by a baker is normally distributed with mean 800 g and standard deviation 12 g. The baker buys a new oven. A random sample of 16 loaves has a mean mass of 795.2 g.', 'mass of a loaf', 800, 12, 16, 795.2, .05),
                                       ('The length of a bolt made by a machine is normally distributed with mean 30 mm and standard deviation 0.4 mm. After a repair, a random sample of 20 bolts has a mean length of 30.19 mm.', 'length of a bolt', 30, .4, 20, 30.19, .05), ('The score in a computer game is normally distributed with mean 150 and standard deviation 24. The rules are changed. The mean of a random sample of 36 scores is 143.5', 'score', 150, 24, 36, 143.5, .1),
                                       ('The volume of juice in a carton is normally distributed with mean 330 ml and standard deviation 4 ml. The machine is moved to a new factory. A random sample of 10 cartons has a mean volume of 332.1 ml.', 'volume of juice in a carton', 330, 4, 10, 332.1, .05), ('The time that a pupil takes for a puzzle is normally distributed with mean 95 seconds and standard deviation 15 seconds. A new picture is used. A random sample of 30 pupils has a mean time of 88.6 seconds.', 'time', 95, 15, 30, 88.6, .05)]:
        se = sd_ / math.sqrt(n); z = (xb - mu) / se; pr = 1 - Phi(z) if z > 0 else Phi(z); h = lev / 2; rej = pr < h; assert abs(pr - h) > .001; ev = 'P(X̄ %s %s)' % ('>' if z > 0 else '<', xb)
        out.append(e1('%s\nAssume that the standard deviation has not changed.' % st,
                      [('Write down hypotheses for a test of whether the mean has changed.', [['B1', 'H_0: μ = %d, H_1: μ ≠ %d' % (mu, mu)]]),
                       ('Carry out the test at the %d%% level of significance. State your conclusion in context.' % round(lev * 100), [['M1', 'uses X̄ ~ N(%d, (%g^2)/%d)' % (mu, sd_, n)], ['A1', '%s = %s' % (ev, dp(pr, 4))], ['M1', 'compares with %g, half of the significance level' % h], ['A1', '%s %s %g, so there is %s that the mean %s has changed' % (dp(pr, 4), '<' if rej else '>', h, 'evidence' if rej else 'not enough evidence', u)]])],
                      'The sample mean has a smaller variance than a single value, so divide by n. "Changed" means two tails, so compare the probability with half of the significance level.'))
    return out

e2 = F.kind(NT, 'Testing a mean', 'ps_ntest_error', 1640, 'Spec 5.3 (mistakes found in a test that has been written out)')
@F.fam
def f_e2():
    out = []
    for nm, it, u, mu, s, n, xb in [('Ava', 'the mass of an apple', 'g', 150, 12, 16, 155.4), ('Ben', 'the length of a phone call', 'minutes', 8, 2, 25, 8.9), ('Cleo', 'the time for a delivery', 'minutes', 35, 6, 9, 38.7), ('Dev', 'the height of a plant', 'cm', 60, 5, 20, 62.2), ('Ella', 'the life of a battery', 'hours', 40, 3, 12, 41.7), ('Finn', 'the volume of a drink', 'ml', 500, 8, 30, 502.8)]:
        wrong = 1 - Phi((xb - mu) / s); pr = 1 - Phi((xb - mu) / (s / math.sqrt(n))); assert wrong > .06 and pr < .048 
        out.append(e2('%s knows that, in the past, %s was normally distributed with mean %d %s and standard deviation %d %s. %s believes that the mean has increased. A random sample of %d has a mean of %s %s.\n%s writes:\nH_0: x̄ = %d, H_1: x̄ > %d\nX ~ N(%d, %d^2), so P(X > %s) = %s\n%s > 0.05, so there is no evidence that the mean has increased.' % (nm, it, mu, u, s, u, nm, n, xb, u, nm, mu, mu, mu, s, xb, dp(wrong, 4), dp(wrong, 4)),
                      [('State the mistake in the hypotheses, and write them correctly.', [['B1', 'H_0: μ = %d, H_1: μ > %d, as hypotheses are about the mean of the population, not the sample' % (mu, mu)]]),
                       ('State the mistake in the distribution that has been used.', [['B1', 'the distribution of the sample mean should be used, with variance (%d^2)/%d' % (s, n)]]),
                       ('Carry out the test correctly at the 5% level of significance.', [['M1', 'P(X̄ > %s) with X̄ ~ N(%d, (%d^2)/%d)' % (xb, mu, s, n)], ['A1', '= %s' % dp(pr, 4)], ['A1', '%s < 0.05, so there is evidence that the mean has increased' % dp(pr, 4)]])],
                      'A mean of many values varies much less than one value does. Using the standard deviation of a single value makes the result look more likely than it is.'))
    return out

# ================================================================ 2.4.0
g1 = F.kind('2.4.0 Binomial distribution', 'Binomial probabilities', 'ps_bin_conditions', 1610, 'Spec 4.1 (when a binomial model is suitable, then two probabilities)')
@F.fam
def f_g1():
    out = []
    for who, ev, p, n, k, bad in [('Lena shoots at a target', 'hits the target', .7, 15, 9, 'she gets tired, so the probability of a hit goes down as she shoots'), ('Marek takes penalty kicks', 'scores', .8, 12, 8, 'he becomes more confident after each goal, so the kicks are not independent'), ('Noor answers questions in a quiz', 'gives the correct answer', .6, 20, 10, 'the questions become harder, so the probability of a correct answer changes'),
                                      ('Owen throws a ring at a peg', 'gets the ring onto the peg', .3, 18, 7, 'he improves with practice, so the probability of success goes up'), ('Pia telephones customers', 'gets an answer', .45, 25, 14, 'more people are at home in the evening, so the probability of an answer changes'), ('Raj plays games of chess against a computer', 'wins', .35, 16, 6, 'he learns from each game, so the games are not independent')]:
        e = upto(k, n, p) - upto(k - 1, n, p); m = 1 - upto(k, n, p); nm = who.split(' ')[0]; near(e, math.comb(n, k) * p ** k * (1 - p) ** (n - k))
        out.append(g1('%s %d times. The random variable X is the number of times that %s %s. X is modelled by B(%d, %g).' % (who, n, nm, ev, n, p),
                      [('State two assumptions that are needed for this model.', [['B1', 'the probability that %s %s is the same each time (%g)' % (nm, ev, p)], ['B1', 'the attempts are independent of each other']]),
                       ('Find P(X = %d), giving your answer to 4 decimal places.' % k, [['B1', dp(e, 4)]]),
                       ('Find the probability that %s %s more than %d times, giving your answer to 4 decimal places.' % (nm, ev, k), [['M1', '1 - P(X ≤ %d)' % k], ['A1', dp(m, 4)]]),
                       ('Suggest a reason why the model might not be suitable.', [['B1', bad]])],
                      'A binomial model needs a fixed number of trials, two outcomes, a constant probability and independence. "More than" does not include the number itself.'))
    return out
