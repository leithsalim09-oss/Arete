from core import *
import math
from scipy import stats as ss
R = lambda rng, a, b, ex=(): rng.choice([v for v in range(a, b + 1) if v not in ex])
F = fmt
def p4(v): return dp(v, 4)
def s4(v): return num(v, 4)
S = lambda topic, sub, diff, q, **kw: Q(topic, sub, diff, q, **kw)

# ---------- 2.1.0 Sampling ----------
T0 = '2.1.0 Populations and sampling'
def strat(rng):
    groups = rng.sample(['Year 12', 'Year 13', 'staff', 'Year 11', 'Year 10'], 3)
    sizes = [R(rng, 40, 300) for _ in groups]; tot = sum(sizes); n_ = rng.choice([30, 40, 50, 60])
    alloc = [round(s_ * n_ / tot) for s_ in sizes]
    if sum(alloc) != n_: return None
    return Q(T0, 'Sampling methods', 'easy', 'A school has %s. A stratified sample of size %d is to be taken.' % (', '.join('%d %s' % (s_, g) for s_, g in zip(sizes, groups)), n_), parts=[
        ('Find the number of people from each group in the sample.', [['M1', '%d/%d x %d' % (sizes[0], tot, n_)], ['A1', ', '.join('%s: %d' % (g, a) for g, a in zip(groups, alloc))]]),
        ('Describe how the sample from %s could be selected.' % groups[0], [['B1', 'number each member of the group 1 to %d' % sizes[0]], ['B1', 'use random numbers to choose %d different members' % alloc[0]]]),
        ('Give one advantage of stratified sampling over simple random sampling.', [['B1', 'sample reflects the population structure / proportions of groups']])], style='skill')

METH = [('simple random sampling', 'every sample of size n has an equal chance; free of bias', 'needs a sampling frame; can be slow for large populations'),
        ('systematic sampling', 'simple and quick to use; suitable for large populations', 'needs a sampling frame; can be biased if there is a pattern in the list'),
        ('stratified sampling', 'reflects the population structure; proportional representation', 'population must be classified into strata; selection within strata has the disadvantages of random sampling'),
        ('quota sampling', 'no sampling frame needed; quick and cheap', 'non-random so can introduce bias; non-responses not recorded'),
        ('opportunity sampling', 'easy and inexpensive', 'unlikely to be representative; highly dependent on the researcher'),
        ('cluster sampling', 'cheaper and quicker when the population is spread out', 'clusters may not be representative')]
HOW = {  # the two description marks for each method: what is listed or grouped, then how the members are picked
    'simple random sampling': ('a list (sampling frame) of all the %s, numbered from 1', 'random numbers pick the sample size wanted, say 50, ignoring repeats'),
    'systematic sampling': ('a numbered list of all the %s; k = population size / sample size', 'a random start between 1 and k, then every kth member'),
    'stratified sampling': ('the %s split into groups (strata), e.g. by age, with the sample split in proportion to each group size', 'a simple random sample of that size taken from each group'),
    'quota sampling': ('the %s split into groups with a quota for each, e.g. 25 men and 25 women', 'the researcher picks people (not at random) until each quota is filled'),
    'opportunity sampling': ('the first %s available at the time', 'e.g. the first 50 met at the entrance on one day, until the sample size is reached'),
    'cluster sampling': ('the %s split into clusters, e.g. by location or branch', 'some clusters chosen at random, then members sampled from those clusters'),
}
def method(rng):
    m, adv, dis = rng.choice(METH); ctx = rng.choice(['customers at a supermarket', 'members of a gym', 'residents of a town', 'employees of a company', 'students at a college', 'trees in a forest'])
    h1, h2 = HOW[m]
    return Q(T0, 'Sampling methods', 'easy', 'A researcher wants to find out about %s. They decide to use %s.' % ('the heights of trees in a forest' if ctx.startswith('trees') else 'the opinions of ' + ctx, m), parts=[
        ('Describe how %s could be carried out in this situation.' % m, [['B1', h1 % ctx], ['B1', h2]]),
        ('Give one advantage and one disadvantage of %s.' % m, [['B1', 'advantage: ' + adv], ['B1', 'disadvantage: ' + dis]])], style='skill')

def syst(rng):
    N = rng.choice([200, 300, 400, 500, 600, 800]); n_ = rng.choice([20, 25, 40, 50]); kk = N // n_
    return Q(T0, 'Sampling methods', 'standard', 'A list of %d customers is available. Explain how a systematic sample of %d customers could be taken, and state one reason why the sample might be biased.' % (N, n_),
             scheme=[['B1', 'every %dth customer' % kk], ['B1', 'start at a random number between 1 and %d' % kk], ['B1', 'bias if the list has a pattern, e.g. ordered by spending']])

def census(rng):
    ctx = rng.choice([('the lifetime of light bulbs made by a factory', 'testing destroys the bulbs'), ('the strength of cables', 'testing destroys the cables'), ('the heights of all 30 students in a class', None), ('the opinions of all 2 million voters in a city', 'too time consuming and costly')])
    if ctx[1] is None:
        return Q(T0, 'Census and sample', 'easy', 'A teacher wants to know %s. Explain whether a census or a sample should be used.' % ctx[0], scheme=[['B1', 'census: population is small, so it is practical and gives accurate results']], style='skill')
    return Q(T0, 'Census and sample', 'easy', 'A company wants to know %s. Explain why a sample should be used rather than a census, and define the sampling unit.' % ctx[0], scheme=[['B1', ctx[1]], ['B1', 'sampling unit: %s' % {'testing destroys the bulbs': 'one light bulb', 'testing destroys the cables': 'one cable', 'too time consuming and costly': 'one voter'}[ctx[1]]]], style='skill')

# ---------- 2.2.0 Diagrams ----------
T1 = '2.2.0 Single-variable diagrams'
def histo(rng):
    bounds = [0]; widths = rng.choice([[10, 10, 20, 30, 50], [5, 5, 10, 20, 20], [2, 2, 4, 6, 10], [10, 20, 20, 25, 25]])
    for w in widths: bounds.append(bounds[-1] + w)
    freqs = [R(rng, 4, 40) for _ in widths]
    fd = [Rational(f, w) for f, w in zip(freqs, widths)]
    lo = bounds[1] + widths[1] // 2; hi = bounds[3] + widths[3] // 2 if widths[3] % 2 == 0 else bounds[3]
    est = freqs[1] * Rational(bounds[2] - lo, widths[1]) + freqs[2] + freqs[3] * Rational(hi - bounds[3], widths[3])
    tbl = '\n'.join('%d <= t < %d: %d' % (bounds[i], bounds[i + 1], freqs[i]) for i in range(len(widths)))
    return Q(T1, 'Histograms', 'standard', 'The times, t minutes, taken by some people to complete a task are summarised below.\n' + tbl, parts=[
        ('A histogram is drawn. The bar for %d <= t < %d has width %s cm and height %s cm. Find the width and height of the bar for %d <= t < %d.' % (bounds[0], bounds[1], dp(widths[0] / 10 * 2, 1) if False else '2', '%s' % dp(float(fd[0]) * 2, 1) if False else str(R(rng, 3, 9)), bounds[3], bounds[4]) if False else
         'Calculate the frequency density for each class.', [['M1', 'frequency/class width, e.g. %d/%d' % (freqs[0], widths[0])], ['A1', ', '.join(dp(v, 2).rstrip('0').rstrip('.') for v in fd)]]),
        ('Estimate the number of people who took between %d and %d minutes.' % (lo, hi), [['M1', 'parts of classes in proportion: %s' % ' + '.join(['%d x %d/%d' % (freqs[1], bounds[2] - lo, widths[1]), str(freqs[2])] + (['%d x %d/%d' % (freqs[3], hi - bounds[3], widths[3])] if hi > bounds[3] else []))], ['A1', dp(est, 1).rstrip('0').rstrip('.')]])])

def boxplot(rng):
    q1 = R(rng, 20, 40); q2 = q1 + R(rng, 3, 10); q3 = q2 + R(rng, 3, 12); lo = q1 - R(rng, 3, 15); hi = q3 + R(rng, 3, 40)
    iqr = q3 - q1; ub = q3 + 1.5 * iqr; lb = q1 - 1.5 * iqr
    return Q(T1, 'Box plots', 'standard', 'For a set of data, the smallest value is %d, Q1 = %d, the median is %d, Q3 = %d and the largest value is %d.\nAn outlier is a value more than 1.5 times the interquartile range above Q3 or below Q1.' % (lo, q1, q2, q3, hi), parts=[
        ('Show that the largest value is %san outlier.' % ('' if hi > ub else 'not '), [['M1', 'Q3 + 1.5 x %d = %s' % (iqr, dp(ub, 1).rstrip('0').rstrip('.'))], ['A1', '%d %s %s, so %s' % (hi, '>' if hi > ub else '<', dp(ub, 1).rstrip('0').rstrip('.'), 'outlier' if hi > ub else 'not an outlier')]]),
        ('Draw a box plot for the data.', [['B1', 'box from %d to %d with median %d' % (q1, q3, q2)], ['B1', 'whiskers to %d and %s' % (lo if lo >= lb else 'the smallest non-outlier (outlier %d marked with a cross)' % lo, hi if hi <= ub else 'the largest non-outlier (outlier %d marked with a cross)' % hi)]]),
        ('Describe the skewness of the data, giving a reason.', [['B1', ('positive' if q3 - q2 > q2 - q1 else 'negative' if q3 - q2 < q2 - q1 else 'symmetric') + ' skew since Q3 - Q2 = %d and Q2 - Q1 = %d' % (q3 - q2, q2 - q1)]])])

def cumfreq(rng):
    bounds = [0, 10, 20, 30, 40, 50]; freqs = [R(rng, 2, 20) for _ in range(5)]; tot = sum(freqs)
    cf = [sum(freqs[:i + 1]) for i in range(5)]
    def interp(pos):
        for i in range(5):
            if cf[i] >= pos:
                prev = cf[i - 1] if i else 0
                return bounds[i] + (pos - prev) / freqs[i] * 10
    med = interp(tot / 2)
    tbl = '\n'.join('%d <= m < %d: %d' % (bounds[i], bounds[i + 1], freqs[i]) for i in range(5))
    return Q(T1, 'Grouped data', 'standard', 'The masses, m kg, of %d parcels are summarised below.\n%s' % (tot, tbl), parts=[
        ('Use linear interpolation to estimate the median.', [['M1', 'position %s: %s' % (F(Rational(tot, 2)), next('%d + (%s - %d)/%d x 10' % (bounds[i], F(Rational(tot, 2)), cf[i - 1] if i else 0, freqs[i]) for i in range(5) if cf[i] >= tot / 2))], ['A1', dp(med, 2)]]),
        ('Estimate the mean mass.', [['M1', 'uses midpoints: sum fx/n = %d/%d' % (sum(f * (b + 5) for f, b in zip(freqs, bounds)), tot)], ['A1', dp(sum(f * (b + 5) for f, b in zip(freqs, bounds)) / tot, 2)]])], style='skill')

# ---------- 2.2.1 Scatter and regression ----------
T2 = '2.2.1 Scatter and regression'
def reg_interp(rng):
    a = R(rng, 5, 60); b = Rational(R(rng, 5, 40), 10) * rng.choice([1, -1]); lo, hi = R(rng, 2, 10), R(rng, 20, 40)
    ctx = rng.choice([('the number of hours of revision, h', 'test score, s', 'h', 's'), ('temperature, t degrees C', 'ice creams sold, c', 't', 'c'), ('the age of a car, a years', 'its value, v hundred pounds', 'a', 'v'), ('the length, l cm, of a fish', 'its mass, m g', 'l', 'm')])
    x1 = R(rng, lo + 1, hi - 1); x2 = hi + R(rng, 10, 30)
    return Q(T2, 'Regression lines', 'standard', 'Data were collected on %s and %s for values of %s from %d to %d. The regression line of %s on %s is\n%s = %s %s %s%s' % (ctx[0], ctx[1], ctx[2], lo, hi, ctx[3], ctx[2], ctx[3], a, '+' if b > 0 else '-', dp(abs(b), 1), ctx[2]), parts=[
        ('Interpret the gradient of the regression line in context.', [['B1', {'h': 'each extra hour of revision is linked with a test score %s marks %s on average', 't': 'for each 1 degree C rise in temperature, %s %s ice creams are sold on average', 'a': 'for each extra year of age, the value of a car is %s hundred pounds %s on average', 'l': 'for each extra 1 cm of length, the mass of a fish is %s g %s on average'}[ctx[2]] % (dp(abs(b), 1), ('more' if ctx[2] == 't' else 'higher') if b > 0 else ('fewer' if ctx[2] == 't' else 'lower'))]]),
        ('Estimate %s when %s = %d.' % (ctx[3], ctx[2], x1), [['B1', dp(a + b * x1, 1)]]),
        ('Comment on the reliability of using the line to estimate %s when %s = %d.' % (ctx[3], ctx[2], x2), [['B1', 'unreliable: extrapolation outside the data range %d to %d' % (lo, hi)]])], style='skill')

def reg_log(rng):
    a = rng.choice([0.3, 0.5, 0.8, 1.2, 1.5]); b = rng.choice([0.05, 0.1, 0.15, 0.2, 0.25])
    kind = rng.choice(['exp', 'pow'])
    if kind == 'exp':
        A_ = 10 ** a; B_ = 10 ** b
        return Q(T2, 'Coding with logarithms', 'exam', 'A scientist models the number of bacteria y after x hours. A graph of log_10 y against x has a regression line\nlog_10 y = %g + %gx\nShow that the model can be written as y = ab^x, giving a and b to 3 significant figures, and interpret b.' % (a, b),
                 scheme=[['M1', 'y = 10^(%g + %gx) = 10^%g x (10^%g)^x' % (a, b, a, b)], ['A1', 'a = %s' % num(A_)], ['A1', 'b = %s' % num(B_)], ['B1', 'the number of bacteria is multiplied by %s each hour' % num(B_)]])
    n_ = rng.choice([0.5, 1.5, 2, 2.5, 3])
    return Q(T2, 'Coding with logarithms', 'exam', 'For a set of data, the regression line of log_10 y on log_10 x is\nlog_10 y = %g + %g log_10 x\nShow that y = ax^n, stating the values of a (to 3 significant figures) and n.' % (a, n_),
             scheme=[['M1', 'log_10 y = log_10 10^%g + log_10 x^%g' % (a, n_)], ['A1', 'a = %s' % num(10 ** a)], ['A1', 'n = %g' % n_]])

def pmcc_interp(rng):
    r_ = rng.choice([0.92, 0.85, -0.88, 0.12, -0.05, 0.67, -0.71, 0.98, -0.95])
    word = ('strong' if abs(r_) > 0.8 else 'moderate' if abs(r_) > 0.5 else 'weak or no') + (' positive' if r_ > 0 else ' negative')
    return Q(T2, 'Correlation', 'easy', 'The product moment correlation coefficient between the daily mean temperature and the daily total rainfall for a town is %g.\nInterpret this value and explain whether a linear regression model is appropriate.' % r_,
             scheme=[['B1', word + ' linear correlation'], ['B1', 'linear model %s appropriate' % ('is' if abs(r_) > 0.7 else 'is not')]], style='skill')

# ---------- 2.2.2 Central tendency and variation ----------
T3 = '2.2.2 Central tendency and variation'
def summ(rng):
    n_ = R(rng, 10, 40); mu = R(rng, 10, 80); sd = R(rng, 2, 15)
    sx = n_ * mu; sxx = n_ * (sd * sd + mu * mu)
    new_ = mu + R(rng, -5, 15)
    return Q(T3, 'Mean and standard deviation', 'standard', 'For %d values of x, sum x = %d and sum x^2 = %d.' % (n_, sx, sxx), parts=[
        ('Find the mean and the standard deviation of x.', [['B1', 'mean = %d' % mu], ['M1', 'sqrt(%d/%d - %d^2)' % (sxx, n_, mu)], ['A1', 'sd = %d' % sd]]),
        ('One more value, %d, is added. Find the new mean.' % new_, [['M1', '(%d + %d)/%d' % (sx, new_, n_ + 1)], ['A1', num(Rational(sx + new_, n_ + 1), 3)]])], style='skill')

def coding(rng):
    a = R(rng, 10, 200); b = rng.choice([2, 5, 10, 4]); my = Rational(R(rng, -20, 40), 10); sdy = Rational(R(rng, 5, 30), 10)
    mx = a + b * my; sdx = b * sdy
    return Q(T3, 'Coding', 'hard', 'Data on a variable x are coded using y = (x - %d)/%d. The coded data have mean %s and standard deviation %s.\nFind the mean and standard deviation of x.' % (a, b, dp(my, 1), dp(sdy, 1)),
             scheme=[['M1', 'x = %d + %dy'% (a, b)], ['A1', 'mean of x = %s' % dp(mx, 1)], ['A1', 'sd of x = %s' % dp(sdx, 1)]])

def combine(rng):
    n1, n2 = R(rng, 10, 30), R(rng, 10, 30); m1, m2 = R(rng, 20, 60), R(rng, 20, 60); s1, s2 = R(rng, 2, 10), R(rng, 2, 10)
    sx = n1 * m1 + n2 * m2; sxx = n1 * (s1 ** 2 + m1 ** 2) + n2 * (s2 ** 2 + m2 ** 2); N = n1 + n2
    mean = sx / N; sd = math.sqrt(sxx / N - mean ** 2)
    return Q(T3, 'Combining data sets', 'exam', 'Group A has %d values with mean %d and standard deviation %d. Group B has %d values with mean %d and standard deviation %d.\nFind the mean and standard deviation of all %d values combined.' % (n1, m1, s1, n2, m2, s2, N),
             scheme=[['M1', 'sum x = %d' % sx], ['A1', 'mean = %s' % num(mean)], ['M1', 'sum x^2 for each group: n(s^2 + mean^2), total %d' % sxx], ['M1', 'sd = sqrt(sum x^2/n - mean^2)'], ['A1', 'sd = %s' % num(sd)]])

def freqtable(rng):
    vals = list(range(R(rng, 0, 3), R(rng, 0, 3) + 5)); fr = [R(rng, 1, 15) for _ in vals]; N = sum(fr)
    mean = sum(v * f for v, f in zip(vals, fr)) / N; var = sum(v * v * f for v, f in zip(vals, fr)) / N - mean ** 2
    srt = sorted(v for v, f in zip(vals, fr) for _ in range(f))
    med = (srt[(N - 1) // 2] + srt[N // 2]) / 2
    return Q(T3, 'Mean and standard deviation', 'easy', 'The number of goals scored in some matches is recorded.\n' + '\n'.join('%d goals: %d matches' % (v, f) for v, f in zip(vals, fr)), parts=[
        ('Find the mean and the median number of goals.', [['B1', 'mean = ' + num(mean)], ['B1', 'median = %g' % med]]),
        ('Find the standard deviation.', [['M1', 'sqrt(%d/%d - %s^2)' % (sum(v * v * f for v, f in zip(vals, fr)), N, num(mean))], ['A1', num(math.sqrt(var))]])], style='skill')

# ---------- 2.2.3 Outliers ----------
T4 = '2.2.3 Outliers and cleaning'
def outl_sd(rng):
    mu = R(rng, 20, 80); sd = R(rng, 3, 12); v = mu + rng.choice([1, -1]) * R(rng, 2 * sd - 3, 3 * sd)
    out = abs(v - mu) > 2 * sd
    return Q(T4, 'Identifying outliers', 'easy', 'A data set has mean %d and standard deviation %d. An outlier is defined as a value more than 2 standard deviations from the mean.\nDetermine whether the value %d is an outlier.' % (mu, sd, v),
             scheme=[['M1', 'limits %d and %d' % (mu - 2 * sd, mu + 2 * sd)], ['A1', '%d is %san outlier' % (v, '' if out else 'not ')]], style='skill')

def outl_clean(rng):
    vals = sorted(R(rng, 10, 30) for _ in range(9)); bad = R(rng, 80, 150); allv = vals + [bad]
    n_ = len(allv); m1 = sum(allv) / n_; m2 = sum(vals) / len(vals)
    return Q(T4, 'Cleaning data', 'standard', 'The ages of 10 members of a club are\n%s\nThe value %d is believed to be a recording error.' % (', '.join(map(str, allv)), bad), parts=[
        ('Find the mean age with and without this value.', [['B1', 'with: ' + num(m1)], ['B1', 'without: ' + num(m2)]]),
        ('Explain why the median may be a better measure of average for the original data.', [['B1', 'the median is not affected by the extreme value']]),
        ('Explain whether the value should be removed.', [['B1', 'yes if it is an error (an age of %d is implausible); otherwise outliers should be kept' % bad]])])

def outl_iqr(rng):
    q1 = R(rng, 10, 40); iqr = R(rng, 4, 20); q3 = q1 + iqr
    cand = [q3 + R(rng, 1, 2 * iqr), q1 - R(rng, 1, 2 * iqr)]
    res = ['%d is %san outlier' % (c, '' if (c > q3 + 1.5 * iqr or c < q1 - 1.5 * iqr) else 'not ') for c in cand]
    return Q(T4, 'Identifying outliers', 'standard', 'For a data set, Q1 = %d and Q3 = %d. Outliers are values more than 1.5 x IQR beyond the quartiles.\nDetermine whether each of the values %d and %d is an outlier.' % (q1, q3, cand[0], cand[1]),
             scheme=[['M1', 'fences %s and %s' % (dp(q1 - 1.5 * iqr, 1).rstrip('0').rstrip('.'), dp(q3 + 1.5 * iqr, 1).rstrip('0').rstrip('.'))], ['A1', '; '.join(res)]])

# ---------- 2.3.0 Mutually exclusive and independent ----------
T5 = '2.3.0 Mutually exclusive and independent'
def venn_ind(rng):
    pa = Rational(R(rng, 2, 7), 10); pb = Rational(R(rng, 2, 7), 10)
    ind = rng.random() < 0.5
    pab = pa * pb if ind else pa * pb + Rational(rng.choice([-1, 1]) * R(rng, 1, 3), 100)
    if pab <= 0 or pab >= min(pa, pb) or pa + pb - pab > 1: return None
    return Q(T5, 'Independent events', 'standard', 'Events A and B are such that P(A) = %s, P(B) = %s and P(A n B) = %s.' % (dp(pa, 2), dp(pb, 2), dp(pab, 2)), parts=[
        ('Find P(A u B).', [['M1', 'P(A) + P(B) - P(A n B) = %s + %s - %s' % (dp(pa, 2), dp(pb, 2), dp(pab, 2))], ['A1', dp(pa + pb - pab, 2)]]),
        ('Determine whether A and B are independent.', [['M1', 'P(A) x P(B) = %s' % dp(pa * pb, 4).rstrip('0')], ['A1', ('equals' if ind else 'does not equal') + ' P(A n B), so %sindependent' % ('' if ind else 'not ')]]),
        ("Find P(A' n B).", [['B1', dp(pb - pab, 2)]])])

def venn_find(rng):
    pa = Rational(R(rng, 3, 6), 10); pb = Rational(R(rng, 2, 5), 10); pab = pa * pb
    p_none = 1 - (pa + pb - pab)
    return Q(T5, 'Independent events', 'hard', 'Events A and B are independent with P(A) = %s and P(A u B) = %s.\nFind P(B) and P(neither A nor B).' % (dp(pa, 1), dp(pa + pb - pab, 2)),
             scheme=[['M1', 'P(A u B) = P(A) + P(B) - P(A)P(B)'], ['M1', '%s = %s + %s P(B)' % (dp(pa + pb - pab, 2), dp(pa, 1), dp(1 - pa, 1))], ['A1', 'P(B) = %s' % dp(pb, 1)], ['A1', 'P(neither) = %s' % dp(p_none, 2)]])

def mutex(rng):
    pa, pb = Rational(R(rng, 1, 4), 10), Rational(R(rng, 1, 4), 10)
    pc = 1 - pa - pb - Rational(R(rng, 1, 3), 10)
    return Q(T5, 'Mutually exclusive events', 'easy', 'Events A, B and C are mutually exclusive. P(A) = %s, P(B) = %s and P(A u B u C) = %s.' % (dp(pa, 1), dp(pb, 1), dp(pa + pb + pc, 1)), parts=[
        ('Find P(C).', [['B1', dp(pc, 1)]]),
        ('Draw a Venn diagram to represent this information.', [['B1', 'three non-overlapping circles with %s outside' % dp(1 - pa - pb - pc, 1)]]),
        ('State, with a reason, whether A and B are independent.', [['B1', 'not independent: P(A n B) = 0 but P(A)P(B) = %s' % dp(pa * pb, 2)]])], style='skill')

# ---------- 2.3.1 Conditional ----------
T6 = '2.3.1 Conditional probability'
def tree(rng):
    pa = Rational(R(rng, 2, 8), 10); pba = Rational(R(rng, 1, 9), 10); pbna = Rational(R(rng, 1, 9), 10)
    pb = pa * pba + (1 - pa) * pbna
    ctx = rng.choice([('a student takes the bus to school', 'the student is late'), ('a component comes from machine A', 'the component is faulty'), ('it rains on match day', 'the match is cancelled'), ('a patient has a condition', 'the test is positive'), ('a customer is a member', 'the customer buys a coffee')])
    return Q(T6, 'Tree diagrams', 'standard', 'The probability that %s is %s. If so, the probability that %s is %s; otherwise the probability that %s is %s.' % (ctx[0], dp(pa, 1), ctx[1], dp(pba, 1), ctx[1], dp(pbna, 1)), parts=[
        ('Draw a tree diagram.', [['B1', 'two branches %s, %s, then %s, %s and %s, %s on the second branches' % (dp(pa, 1), dp(1 - pa, 1), dp(pba, 1), dp(1 - pba, 1), dp(pbna, 1), dp(1 - pbna, 1))]]),
        ('Find the probability that %s.' % ctx[1], [['M1', '%s x %s + %s x %s' % (dp(pa, 1), dp(pba, 1), dp(1 - pa, 1), dp(pbna, 1))], ['A1', dp(pb, 2)]]),
        ('Given that %s, find the probability that %s.' % (ctx[1], ctx[0]), [['M1', '%s x %s / %s' % (dp(pa, 1), dp(pba, 1), dp(pb, 2))], ['A1', F(pa * pba / pb) + ' or ' + num(pa * pba / pb)]])])

def twoway(rng):
    a, b, c, d = [R(rng, 5, 60) for _ in range(4)]; N = a + b + c + d
    return Q(T6, 'Two-way tables', 'easy', '%d students were asked whether they study Maths and whether they study Physics.\n%d study both, %d study Maths only, %d study Physics only and %d study neither.' % (N, a, b, c, d), parts=[
        ('Find the probability that a randomly chosen student studies Physics.', [['B1', F(Rational(a + c, N))]]),
        ('Given that a student studies Maths, find the probability that they also study Physics.', [['M1', '%d/%d' % (a, a + b)], ['A1', F(Rational(a, a + b))]]),
        ('Determine whether studying Maths and studying Physics are independent.', [['M1', 'compares P(P | M) = %s with P(P) = %s' % (F(Rational(a, a + b)), F(Rational(a + c, N)))], ['A1', 'not equal, so not independent' if Rational(a, a + b) != Rational(a + c, N) else 'independent']])], style='skill')

def cond_venn(rng):
    pa = Rational(R(rng, 3, 6), 10); pb = Rational(R(rng, 2, 5), 10); pab = Rational(R(rng, 1, 10), 100)
    if pab >= min(pa, pb) or pa + pb - pab > 1: return None
    return Q(T6, 'Conditional probability with Venn diagrams', 'hard', 'P(A) = %s, P(B) = %s, P(A n B) = %s.\nFind P(A | B), P(B | A\') and P(A\' | B\').' % (dp(pa, 1), dp(pb, 1), dp(pab, 2)),
             scheme=[['M1', 'P(A | B) = P(A n B)/P(B)'], ['A1', F(pab / pb)], ['M1', 'P(B n A\')/P(A\') = %s/%s' % (dp(pb - pab, 2), dp(1 - pa, 1))], ['A1', F((pb - pab) / (1 - pa))], ['A1', F((1 - pa - pb + pab) / (1 - pb))]])

# ---------- 2.3.2 Modelling with probability ----------
T7 = '2.3.2 Modelling with probability'
def dist_k(rng):
    vals = [1, 2, 3, 4] if rng.random() < 0.5 else [0, 1, 2, 3, 4]
    kind = rng.choice(['kx', 'k(x + 1)', 'kx^2', 'k(5 - x)', 'k(x + 2)'])
    f = {'kx': lambda v: v, 'k(x + 1)': lambda v: v + 1, 'kx^2': lambda v: v * v, 'k(5 - x)': lambda v: 5 - v, 'k(x + 2)': lambda v: v + 2}[kind]
    tot = sum(f(v) for v in vals)
    if tot == 0: return None
    kk = Rational(1, tot)
    pg = sum(kk * f(v) for v in vals if v >= 2)
    ex = sum(kk * f(v) * v for v in vals)
    return Q(T7, 'Discrete distributions', 'standard', 'The discrete random variable X has probability function\nP(X = x) = %s, x = %s' % (kind.replace('x', 'x'), ', '.join(map(str, vals))), parts=[
        ('Show that k = %s.' % F(kk), [['M1', 'sum of probabilities = 1'], ['A1', '%dk = 1']] if False else [['M1', 'sum of probabilities = 1: %dk = 1' % tot], ['A1', 'k = ' + F(kk)]]),
        ('Find P(X >= 2).', [['B1', F(pg)]]),
        ('Find the probability that the sum of two independent observations of X is 4.', [['M1', 'pairs %s' % ', '.join('(%d, %d)' % (a, 4 - a) for a in vals if (4 - a) in vals)], ['A1', F(sum(kk * f(a) * kk * f(4 - a) for a in vals if (4 - a) in vals))]])])

def dice_model(rng):
    a = R(rng, 2, 5)
    return Q(T7, 'Discrete distributions', 'easy', 'A fair %d-sided spinner numbered 1 to %d is spun. X is the number shown.\nState the distribution of X, find P(X > %d) and P(X is even).' % (a * 2, a * 2, a),
             scheme=[['B1', 'discrete uniform, P(X = x) = 1/%d' % (2 * a)], ['B1', 'P(X > %d) = 1/2' % a], ['B1', 'P(even) = 1/2']], style='skill')

def assump(rng):
    ctx = rng.choice(['the number of defective items in a box', 'the number of heads in 10 tosses of a coin', 'the number of patients who recover'])
    return Q(T7, 'Assumptions in models', 'standard', 'A probability model is used for %s. State two assumptions needed for a binomial model and explain one way in which they might fail.' % ctx,
             scheme=[['B1', 'fixed number of trials; two outcomes; constant probability; independent trials (any two)'], ['B1', 'a reason in context, e.g. probability changes over time or trials are not independent']])

# ---------- 2.4.0 Binomial ----------
T8 = '2.4.0 Binomial distribution'
def bin_probs(rng):
    n_ = R(rng, 8, 30); p = rng.choice([0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6, 0.7])
    r1 = R(rng, 1, n_ // 2); r2 = r1 + R(rng, 2, 5); r2 = min(r2, n_)
    B_ = ss.binom(n_, p)
    return Q(T8, 'Binomial probabilities', 'standard', 'The random variable X ~ B(%d, %g). Find' % (n_, p), parts=[
        ('P(X = %d)' % r1, [['M1', '%dC%d (%g)^%d (%g)^%d' % (n_, r1, p, r1, 1 - p, n_ - r1)], ['A1', p4(B_.pmf(r1))]]),
        ('P(X <= %d)' % r2, [['B1', p4(B_.cdf(r2))]]),
        ('P(%d < X <= %d)' % (r1, r2), [['M1', 'P(X <= %d) - P(X <= %d)' % (r2, r1)], ['A1', p4(B_.cdf(r2) - B_.cdf(r1))]])], style='skill')

def bin_ctx(rng):
    n_ = R(rng, 10, 40); p = rng.choice([0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4]); r_ = R(rng, 1, max(2, int(n_ * p)))
    B_ = ss.binom(n_, p)
    ctx = rng.choice(['seeds germinate', 'emails are spam', 'customers buy a drink', 'components are faulty', 'students walk to school'])
    one = ctx if r_ > 1 else {'seeds germinate': 'seed germinates', 'emails are spam': 'email is spam', 'customers buy a drink': 'customer buys a drink', 'components are faulty': 'component is faulty', 'students walk to school': 'student walks to school'}[ctx]
    had = {'seeds germinate': 'seeds that germinate', 'emails are spam': 'emails that are spam', 'customers buy a drink': 'customers who buy a drink', 'components are faulty': 'faulty components', 'students walk to school': 'students who walk to school'}[ctx]
    return Q(T8, 'Binomial in context', 'hard', 'It is known that %d%% of %s. A random sample of %d is taken.' % (round(p * 100), ctx, n_), parts=[
        ('State a suitable distribution for the number X, and one assumption needed.', [['B1', 'X ~ B(%d, %g)' % (n_, p)], ['B1', 'independence / constant probability in context']]),
        ('Find the probability that exactly %d %s.' % (r_, one), [['B1', p4(B_.pmf(r_))]]),
        ('Find the probability that more than %d %s.' % (r_ + 1, ctx), [['M1', '1 - P(X <= %d)' % (r_ + 1)], ['A1', p4(1 - B_.cdf(r_ + 1))]]),
        ('Ten such samples are taken. Find the probability that exactly 2 of them have more than %d %s.' % (r_ + 1, had), [['M1', 'B(10, %s)' % p4(1 - B_.cdf(r_ + 1))], ['A1', p4(ss.binom(10, 1 - B_.cdf(r_ + 1)).pmf(2))]])])

def bin_n(rng):
    p = rng.choice([0.1, 0.2, 0.05, 0.3, 0.15]); tgt = rng.choice([0.9, 0.95, 0.99])
    n_ = math.ceil(math.log(1 - tgt) / math.log(1 - p))
    return Q(T8, 'Binomial in context', 'exam', 'The probability that a randomly chosen bolt is faulty is %g. Find the least number of bolts that must be checked for the probability of finding at least one faulty bolt to exceed %g.' % (p, tgt),
             scheme=[['M1', '1 - %g^n > %g' % (1 - p, tgt)], ['M1', 'uses logs: n > %s' % num(math.log(1 - tgt) / math.log(1 - p))], ['A1', 'n = %d' % n_]])

# ---------- 2.4.1 Normal ----------
T9 = '2.4.1 Normal distribution'
def norm_p(rng):
    mu = R(rng, 20, 200); sd = R(rng, 2, 25); a = mu + R(rng, -2 * sd, sd); b = a + R(rng, 1, 2 * sd)
    N_ = ss.norm(mu, sd)
    return Q(T9, 'Finding probabilities', 'standard', 'The random variable X ~ N(%d, %d^2). Find' % (mu, sd), parts=[
        ('P(X > %d)' % a, [['B1', s4(1 - N_.cdf(a))]]),
        ('P(%d < X < %d)' % (a, b), [['M1', 'P(X < %d) - P(X < %d)' % (b, a)], ['A1', s4(N_.cdf(b) - N_.cdf(a))]])], style='skill')

def norm_inv(rng):
    mu = R(rng, 20, 200); sd = R(rng, 2, 25); p = rng.choice([0.05, 0.1, 0.2, 0.25, 0.3, 0.9, 0.95, 0.8, 0.75])
    v = ss.norm(mu, sd).ppf(1 - p)
    ctx = rng.choice(['lifetimes, in hours, of batteries', 'masses, in grams, of apples', 'times, in seconds, for a race', 'heights, in cm, of plants'])
    return Q(T9, 'Inverse normal', 'standard', 'The %s are normally distributed with mean %d and standard deviation %d.\nFind the value of k such that %d%% of them are greater than k.' % (ctx, mu, sd, round(p * 100)),
             scheme=[['M1', 'P(X > k) = %g, z = %s' % (p, num(ss.norm.ppf(1 - p), 4))], ['M1', '(k - %d)/%d = z' % (mu, sd)], ['A1', 'k = ' + num(v, 4)]])

def norm_find(rng):
    mu = R(rng, 30, 150); sd = R(rng, 3, 20)
    p1 = rng.choice([0.1, 0.2, 0.05, 0.15]); p2 = rng.choice([0.1, 0.2, 0.3, 0.05])
    a = round(ss.norm(mu, sd).ppf(p1)); b = round(ss.norm(mu, sd).ppf(1 - p2))
    pa = ss.norm(mu, sd).cdf(a); pb = 1 - ss.norm(mu, sd).cdf(b)
    za, zb = ss.norm.ppf(round(pa, 4)), ss.norm.ppf(1 - round(pb, 4))
    sd_f = (b - a) / (zb - za); mu_f = a - za * sd_f
    return Q(T9, 'Finding the mean or standard deviation', 'exam', 'The random variable X is normally distributed. P(X < %d) = %s and P(X > %d) = %s.\nFind the mean and the standard deviation of X.' % (a, p4(pa), b, p4(pb)),
             scheme=[['M1', 'z-values %s and %s' % (num(za, 4), num(zb, 4))], ['M1', '(%d - mu)/sigma = %s and (%d - mu)/sigma = %s' % (a, num(za, 4), b, num(zb, 4))], ['M1', 'solves: sigma = (%d - %d)/(%s - (%s))' % (b, a, num(zb, 4), num(za, 4))], ['A1', 'mu = ' + num(mu_f, 3)], ['A1', 'sigma = ' + num(sd_f, 3)]])

def norm_approx(rng):
    n_ = R(rng, 50, 200); p = rng.choice([0.3, 0.4, 0.5, 0.45, 0.35, 0.6]); a = round(n_ * p) + R(rng, -8, 8)
    mu = n_ * p; sd = math.sqrt(n_ * p * (1 - p))
    appr = 1 - ss.norm(mu, sd).cdf(a - 0.5); exact_ = 1 - ss.binom(n_, p).cdf(a - 1)
    return Q(T9, 'Approximations and modelling', 'exam', 'X ~ B(%d, %g).' % (n_, p), parts=[
        ('Explain why X can be approximated by a normal distribution, and state its parameters.', [['B1', 'n large and p close to 0.5 (np, nq > 5)'], ['B1', 'Y ~ N(%g, %s)' % (mu, num(n_ * p * (1 - p), 4))]]),
        ('Use the approximation to estimate P(X >= %d).' % a, [['M1', 'continuity correction: P(Y > %s)' % dp(a - 0.5, 1)], ['A1', s4(appr)]]),
        ('The exact value is %s. Comment on the accuracy.' % p4(exact_), [['B1', '%s and %s differ by %s, so the approximation is good' % (s4(appr), p4(exact_), num(abs(float(s4(appr)) - float(p4(exact_))), 1) if s4(appr) != p4(exact_) else 'less than 0.0001')]])])

def norm_ctx(rng):
    mu = R(rng, 300, 1000); sd = R(rng, 5, 30); lim = mu - R(rng, 1, 2) * sd
    p = ss.norm(mu, sd).cdf(lim); n_ = R(rng, 5, 12)
    return Q(T9, 'Approximations and modelling', 'hard', 'The masses of bags of flour are normally distributed with mean %d g and standard deviation %d g. A bag is underweight if its mass is less than %d g.' % (mu, sd, lim), parts=[
        ('Find the probability that a randomly chosen bag is underweight.', [['B1', s4(p)]]),
        ('%d bags are chosen at random. Find the probability that at least one is underweight.' % n_, [['M1', '1 - (1 - %s)^%d' % (s4(p), n_)], ['A1', s4(1 - (1 - p) ** n_)]]),
        ('Given that a bag weighs less than %d g, find the probability that it is underweight.' % mu, [['M1', 'P(X < %d)/P(X < %d)' % (lim, mu)], ['A1', s4(p / 0.5)]])])

# ---------- 2.4.2 Selecting distributions ----------
T10 = '2.4.2 Selecting distributions'
SEL = [('the number of sixes in 30 rolls of a fair dice', 'binomial B(30, 1/6): fixed trials, independent, constant probability'),
       ('the heights of adult men in a town', 'normal: continuous, symmetric about the mean'),
       ('the score on a single roll of a fair dice', 'discrete uniform: each outcome equally likely'),
       ('the number of faulty items in a batch of 500, where 2% are faulty', 'binomial B(500, 0.02)'),
       ('the time taken by students to run 100 m', 'normal: continuous, clustered about a mean'),
       ('the number of correct answers when guessing a 20-question multiple choice test with 4 options', 'binomial B(20, 0.25)')]
def select(rng):
    ctx, ans = rng.choice(SEL)
    return Q(T10, 'Choosing a model', 'easy', 'Suggest a suitable probability distribution to model %s, giving a reason.' % ctx, scheme=[['B1', ans.split(':')[0]], ['B1', 'reason: ' + (ans.split(':')[1] if ':' in ans else 'fixed number of independent trials with constant probability')]], style='skill')

def select_check(rng):
    mu = R(rng, 30, 80); sd = R(rng, 5, 15); xbar = mu + R(rng, -2, 2); s = sd + R(rng, -2, 2)
    q1 = round(mu - 0.6745 * sd, 1); q3 = round(mu + 0.6745 * sd, 1)
    return Q(T10, 'Checking a normal model', 'hard', 'A sample of data has mean %d, standard deviation %d, lower quartile %s and upper quartile %s.\nUse these to assess whether a normal distribution N(%d, %d^2) is a suitable model.' % (xbar, s, q1, q3, mu, sd),
             scheme=[['M1', 'for N(%d, %d^2), Q1 = %s and Q3 = %s' % (mu, sd, num(mu - 0.6745 * sd, 3), num(mu + 0.6745 * sd, 3))], ['A1', 'values close to the data, so the model is suitable; quartiles roughly symmetric about the mean']])

def select_points(rng):
    mu = R(rng, 30, 80); sd = R(rng, 4, 12)
    return Q(T10, 'Checking a normal model', 'standard', 'The random variable X ~ N(%d, %d^2). Find the points of inflection of the normal curve, and the probability that X lies within these values.' % (mu, sd),
             scheme=[['B1', 'x = %d and x = %d' % (mu - sd, mu + sd)], ['B1', '0.6827']], style='skill')

# ---------- 2.5.0 Language of hypothesis testing ----------
T11 = '2.5.0 Language of hypothesis testing'
def lang(rng):
    n_ = R(rng, 10, 30); p = rng.choice([0.2, 0.25, 0.3, 0.4, 0.5]); a = rng.choice([0.05, 0.1, 0.01])
    B_ = ss.binom(n_, p)
    c = next(i for i in range(n_ + 1, -1, -1) if 1 - B_.cdf(i - 1) > a) + 1
    if c > n_: return None
    asl = 1 - B_.cdf(c - 1)
    return Q(T11, 'Critical regions and significance', 'standard', 'A test is carried out of H0: p = %g against H1: p > %g using X ~ B(%d, p), at the %g%% significance level.' % (p, p, n_, a * 100), parts=[
        ('Find the critical region.', [['M1', 'P(X >= %d) = %s and P(X >= %d) = %s' % (c - 1, p4(1 - B_.cdf(c - 2)), c, p4(asl))], ['A1', 'X >= %d' % c]]),
        ('State the actual significance level.', [['B1', p4(asl)]]),
        ('Explain what is meant by the critical region and the significance level.', [['B1', 'critical region: values of the test statistic that lead to rejecting H0'], ['B1', 'significance level: probability of rejecting H0 when it is true']])])

def lang_pmcc(rng):
    n_ = rng.choice([10, 12, 15, 20, 25, 30]); r_ = rng.choice([0.45, 0.52, 0.61, 0.38, -0.55, 0.72, -0.48]); a = rng.choice([0.05, 0.025, 0.01])
    tcrit = ss.t.ppf(1 - a, n_ - 2); rc = tcrit / math.sqrt(n_ - 2 + tcrit ** 2)
    tail = '>' if r_ > 0 else '<'
    rej = abs(r_) > rc
    return Q(T11, 'Testing correlation', 'exam', 'A random sample of %d pairs of data has product moment correlation coefficient r = %g.\nTest, at the %g%% significance level, whether there is evidence of %s correlation in the population.' % (n_, r_, a * 100, 'positive' if r_ > 0 else 'negative'),
             scheme=[['B1', 'H0: rho = 0, H1: rho %s 0' % tail], ['B1', 'critical value %s' % dp(rc, 4)], ['M1', 'compares: |r| = %g %s %s' % (abs(r_), '>' if rej else '<', dp(rc, 4))], ['A1', ('reject H0: evidence of ' if rej else 'do not reject H0: insufficient evidence of ') + ('positive' if r_ > 0 else 'negative') + ' correlation']])

def lang_words(rng):
    terms = [('null hypothesis', 'the assumed value of the parameter, H0, which is assumed true unless there is evidence against it'), ('alternative hypothesis', 'H1, what we conclude if H0 is rejected'), ('test statistic', 'the value calculated from the sample used to test H0'), ('p-value', 'the probability of a result at least as extreme as the observed one, assuming H0 is true'), ('one-tailed test', 'H1 specifies a direction (greater than or less than)')]
    t1, d1 = rng.choice(terms)
    return Q(T11, 'Hypothesis test language', 'easy', 'Explain what is meant by the %s.' % t1, scheme=[['B1', d1]], style='skill')

# ---------- 2.5.1 Binomial test ----------
T12 = '2.5.1 Binomial hypothesis test'
def btest(rng):
    n_ = R(rng, 10, 40); p0 = rng.choice([0.1, 0.15, 0.2, 0.25, 0.3, 0.4, 0.5]); a = rng.choice([0.05, 0.1, 0.01])
    dirn = rng.choice(['>', '<']); B_ = ss.binom(n_, p0)
    obs = round(n_ * p0) + (R(rng, 2, 6) if dirn == '>' else -R(rng, 1, 4))
    if not 0 <= obs <= n_: return None
    pv = 1 - B_.cdf(obs - 1) if dirn == '>' else B_.cdf(obs)
    rej = pv < a
    ctx = rng.choice([('a spinner lands on red', 'the spinner is biased'), ('a patient recovers with the standard treatment', 'a new treatment changes the recovery rate'), ('a customer buys a drink', 'a promotion has changed the proportion'), ('a seed germinates', 'a new fertiliser changes the germination rate')])
    return Q(T12, 'One-tailed tests', 'exam' if a < 0.05 else 'hard', 'The probability that %s is %g. In a sample of %d, %d were observed. Test, at the %g%% level of significance, whether the probability has %s.' % (ctx[0], p0, n_, obs, a * 100, 'increased' if dirn == '>' else 'decreased'),
             scheme=[['B1', 'H0: p = %g, H1: p %s %g' % (p0, dirn, p0)], ['M1', 'X ~ B(%d, %g)' % (n_, p0)], ['M1', 'P(X %s %d) = %s' % ('>=' if dirn == '>' else '<=', obs, p4(pv))], ['A1', '%s %s %g, so %s' % (p4(pv), '<' if rej else '>', a, 'reject H0' if rej else 'do not reject H0')], ['A1', ('there is evidence that' if rej else 'insufficient evidence that') + ' the probability has %s' % ('increased' if dirn == '>' else 'decreased')]])

def btest2(rng):
    n_ = R(rng, 15, 40); p0 = rng.choice([0.2, 0.25, 0.3, 0.4, 0.5]); a = rng.choice([0.05, 0.1])
    B_ = ss.binom(n_, p0)
    lo = max([c for c in range(n_ + 1) if B_.cdf(c) <= a / 2] or [-1]); hi = min([c for c in range(n_ + 1) if 1 - B_.cdf(c - 1) <= a / 2] or [n_ + 1])
    if lo < 0 or hi > n_: return None
    asl = B_.cdf(lo) + 1 - B_.cdf(hi - 1)
    return Q(T12, 'Two-tailed tests', 'exam', 'A test of H0: p = %g against H1: p != %g uses a sample of %d, at the %g%% significance level.' % (p0, p0, n_, a * 100), parts=[
        ('Find the critical region, with the probability in each tail as close as possible to, but not exceeding, %g%%.' % (a * 50), [['M1', 'lower tail P(X <= %d) = %s' % (lo, p4(B_.cdf(lo)))], ['M1', 'upper tail P(X >= %d) = %s' % (hi, p4(1 - B_.cdf(hi - 1)))], ['A1', 'X <= %d or X >= %d' % (lo, hi)]]),
        ('Find the actual significance level of the test.', [['B1', p4(asl)]])])

# ---------- 2.5.2 Normal test ----------
T13 = '2.5.2 Normal hypothesis test'
def ntest(rng):
    mu0 = R(rng, 20, 200); sd = R(rng, 2, 20); n_ = rng.choice([9, 16, 20, 25, 30, 36, 40, 50]); a = rng.choice([0.05, 0.01, 0.1, 0.025])
    dirn = rng.choice(['>', '<', '!='])
    se = sd / math.sqrt(n_)
    shift = rng.choice([0.8, 1.5, 2.2, 2.7, 1.2]) * se * (1 if dirn != '<' else -1)
    xbar = round(mu0 + shift, 2)
    z = (xbar - mu0) / se
    pv = (1 - ss.norm.cdf(z)) if dirn == '>' else ss.norm.cdf(z) if dirn == '<' else 2 * (1 - ss.norm.cdf(abs(z)))
    rej = pv < a
    return Q(T13, 'Testing a mean', 'exam', 'The masses of items produced by a machine are normally distributed with mean %d g and standard deviation %d g. After a service, a random sample of %d items has mean %s g.\nTest, at the %g%% level, whether the mean mass has %s. Assume the standard deviation is unchanged.' % (mu0, sd, n_, dp(xbar, 2), a * 100, {'>': 'increased', '<': 'decreased', '!=': 'changed'}[dirn]),
             scheme=[['B1', 'H0: mu = %d, H1: mu %s %d' % (mu0, dirn, mu0)], ['M1', 'X̄ ~ N(%d, (%d^2)/%d)' % (mu0, sd, n_)], ['M1', 'P(X̄ %s %s) = %s or z = %s' % ('>' if (dirn == '>' or (dirn == '!=' and z > 0)) else '<', dp(xbar, 2), s4(pv / (2 if dirn == '!=' else 1)), num(z, 4))], ['A1', 'compares with %g%s: %s' % (a, ' (each tail %g)' % (a / 2) if dirn == '!=' else '', 'reject H0' if rej else 'do not reject H0')], ['A1', ('evidence' if rej else 'insufficient evidence') + ' that the mean has %s' % {'>': 'increased', '<': 'decreased', '!=': 'changed'}[dirn]]])

def ntest_cr(rng):
    mu0 = R(rng, 20, 200); sd = R(rng, 2, 20); n_ = rng.choice([16, 25, 36, 49, 64]); a = rng.choice([0.05, 0.01])
    se = sd / math.sqrt(n_); z = ss.norm.ppf(1 - a)
    return Q(T13, 'Critical regions for the mean', 'hard', 'A random sample of size %d is taken from N(mu, %d^2). Find the critical region for the sample mean in a test of H0: mu = %d against H1: mu > %d at the %g%% level.' % (n_, sd, mu0, mu0, a * 100),
             scheme=[['M1', 'X̄ ~ N(%d, %s)' % (mu0, num(sd * sd / n_, 4))], ['M1', 'z = %s' % num(z, 4)], ['A1', 'X̄ > %s' % num(mu0 + z * se, 4)]])

def ntest_n(rng):
    mu0 = R(rng, 50, 100); sd = R(rng, 5, 15); xbar = mu0 + R(rng, 1, 3); a = 0.05
    z = ss.norm.ppf(1 - a)
    nmin = math.ceil((z * sd / (xbar - mu0)) ** 2 + 1e-9)
    return Q(T13, 'Critical regions for the mean', 'exam', 'X ~ N(mu, %d^2). A sample of size n has mean %d. A test of H0: mu = %d against H1: mu > %d at the 5%% level leads to H0 being rejected.\nFind the smallest possible value of n.' % (sd, xbar, mu0, mu0),
             scheme=[['M1', '(%d - %d)/(%d/sqrt(n)) > 1.6449' % (xbar, mu0, sd)], ['M1', 'sqrt(n) > %s' % num(z * sd / (xbar - mu0), 4)], ['A1', 'n = %d' % nmin]])

def dist_table(rng):
    vals = sorted(rng.sample(range(0, 7), 4))
    known = [Rational(R(rng, 1, 3), 10), Rational(R(rng, 1, 3), 10)]
    rest = 1 - sum(known)
    if rest <= 0: return None
    pv, qv = Rational(R(rng, 1, int(rest * 10) - 1), 10) if rest * 10 > 1 else None, None
    if pv is None: return None
    qv = rest - pv
    if qv <= 0: return None
    tab = [known[0], pv, known[1], qv]
    cond = tab[2] + tab[3]
    return Q(T7, 'Discrete distributions', 'hard', 'The discrete random variable X takes the values %s with probabilities %s, p, %s and q respectively.\nGiven that P(X >= %d) = %s, find p and q.' % (', '.join(map(str, vals)), dp(known[0], 1), dp(known[1], 1), vals[2], dp(cond, 1)),
             scheme=[['M1', 'sum of probabilities: p + q = %s' % dp(rest, 1)], ['M1', 'p + %s + q = %s' % (dp(known[1], 1), dp(cond, 1))] if False else ['M1', '%s + q = %s' % (dp(known[1], 1), dp(cond, 1))], ['A1', 'p = %s, q = %s' % (dp(pv, 1), dp(qv, 1))]]) if cond != 1 else None

def dist_two(rng):
    a, b = R(rng, 3, 6), R(rng, 3, 6)
    op = rng.choice(['sum', 'product', 'difference'])
    f = {'sum': lambda i, j: i + j, 'product': lambda i, j: i * j, 'difference': lambda i, j: abs(i - j)}[op]
    outs = [f(i, j) for i in range(1, a + 1) for j in range(1, b + 1)]
    tgt = rng.choice(sorted(set(outs)))
    pr = Rational(outs.count(tgt), len(outs)); pg = Rational(sum(1 for o in outs if o > tgt), len(outs))
    return Q(T7, 'Discrete distributions', 'standard', 'A fair spinner numbered 1 to %d and a fair spinner numbered 1 to %d are spun. The random variable X is the %s of the two scores.' % (a, b, op), parts=[
        ('Find P(X = %d).' % tgt, [['M1', 'sample space of %d outcomes' % len(outs)], ['A1', F(pr)]]),
        ('Find P(X > %d).' % tgt, [['A1', F(pg)]])], style=rng.choice(['skill', 'exam']))

def register(B):
    for f, c in [(strat, 16), (method, 18), (syst, 6), (census, 4),
                 (histo, 18), (boxplot, 14), (cumfreq, 12),
                 (reg_interp, 22), (reg_log, 12), (pmcc_interp, 9),
                 (summ, 14), (coding, 12), (combine, 10), (freqtable, 8),
                 (outl_sd, 15), (outl_clean, 14), (outl_iqr, 14),
                 (venn_ind, 16), (venn_find, 12), (mutex, 14),
                 (tree, 18), (twoway, 12), (cond_venn, 12),
                 (dist_k, 8), (dice_model, 4), (assump, 3), (dist_table, 15), (dist_two, 16),
                 (bin_probs, 16), (bin_ctx, 16), (bin_n, 10),
                 (norm_p, 12), (norm_inv, 12), (norm_find, 10), (norm_approx, 8), (norm_ctx, 8),
                 (select, 6), (select_check, 20), (select_points, 15),
                 (lang, 22), (lang_pmcc, 16), (lang_words, 5),
                 (btest, 28), (btest2, 14),
                 (ntest, 24), (ntest_cr, 10), (ntest_n, 8)]:
        got = B.run(f, c)
        if got < c: print('short', f.__name__, got, c)
