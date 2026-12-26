"""Paper 3 Statistics 3 (26 Dec 2026): sampling, diagrams, regression, mean and standard deviation, outliers and cleaning.
Each kind twins a real 9MA0/31 question (docs/papers/paper3-statistics.md), named in `source`. See docs/paper3-guide.md.
Large data set questions test only the facts listed in that guide, and every set of figures is described as a sample."""
import math
from sympy import Rational as R_, symbols, integrate as sint
from fillkit import Fill, fr, near
from core import half_up
from p3kit import *

F = Fill(); RATE = F.RATE; register = F.register
SAM, DIA, REG, CEN, OUT = '2.1.0 Populations and sampling', '2.2.0 Single-variable diagrams', '2.2.1 Scatter and regression', '2.2.2 Central tendency and variation', '2.2.3 Outliers and cleaning'
dc = lambda v: g_(round(float(v), 6))
Q_ = lambda s: R_(str(s))
num2 = lambda v: ('%.2f' % float(v)).rstrip('0').rstrip('.')
ex_ = lambda v: num2(v) if abs(float(v) * 100 - round(float(v) * 100)) < 1e-6 else 'awrt ' + n3(v)  # exact when it has 2 decimal places or fewer

# ================================================================ 2.2.0 Diagrams
HIS, BOX, GRP = 'Histograms', 'Box plots', 'Grouped data'
h1 = F.kind(DIA, HIS, 'ps_hist_read', 1600, 'June 2023 Paper 31 Q6')
@F.fam
def f_h1():
    out = []
    for ctx, xl, ed, fq, xs, a, b in [('the times, t minutes, taken by a group of runners to finish a race', 't (minutes)', (20, 25, 30, 40, 60), (15, 30, 40, 20), 5, 27, 45), ('the masses, m kg, of the dogs at a show', 'm (kg)', (0, 5, 10, 20, 40), (12, 20, 35, 16), 5, 8, 25), ('the distances, d km, travelled to work by a group of people', 'd (km)', (0, 4, 8, 12, 20), (24, 32, 18, 12), 4, 6, 14),
            ('the heights, h cm, of a group of plants', 'h (cm)', (10, 20, 30, 35, 40, 50), (14, 28, 22, 19, 12), 5, 25, 38), ('the ages, y years, of the people at a concert', 'y (years)', (10, 20, 25, 30, 40, 60), (16, 25, 30, 42, 24), 10, 22, 50)]:
        fd = [R_(f, q - p) for f, p, q in zip(fq, ed, ed[1:])]; tri = [(max(a, p), min(b, q), d) for d, p, q in zip(fd, ed, ed[1:]) if min(b, q) > max(a, p)]; est = sum((y - x) * d for x, y, d in tri); N = sum(fq); v = xl.split()[0]
        parts = [('Show that %d of them are in the class %d ≤ %s < %d' % (fq[-1], ed[-2], v, ed[-1]), [['B1*', 'width × height: %d × %s = %d' % (ed[-1] - ed[-2], dc(fd[-1]), fq[-1])]]),
                 ('Find the total number in the group.', [['M1', 'adds the areas: %s' % ' + '.join(map(str, fq))], ['A1', '%d' % N]]),
                 ('Estimate the number in the group with %d < %s < %d' % (a, v, b), [['M1', ' + '.join('%d × %s' % (y - x, dc(d)) for x, y, d in tri)], ['A1', '%s' % (est if est.q == 1 else 'awrt %s' % n3(est))]]),
                 ('State an assumption that you have made in part (c).', [['B1', 'the values are spread evenly within each class']])]
        out.append(h1('The histogram summarises %s.' % ctx, parts, 'In a histogram the area is the frequency, so multiply the width by the height of each piece. When an interval starts part of the way through a bar, use only that part of its width.', diagram=histogram(ed, fq, xl, xs, ystep=1 if max(fd) < 8 else 2)))
    return out

h2 = F.kind(DIA, HIS, 'ps_hist_bar_size', 1720, 'Spec 2.1 (sizes of bars; layout of June 2023 Paper 31 Q6)')
@F.fam
def f_h2():
    out = []
    for ctx, v, cls, f, i, w, h, j in [('the time taken, t minutes, to serve customers', 't', [(0, 5), (5, 10), (10, 15), (15, 25), (25, 45)], (12, 26, 31, 18, 8), 1, 2, 6.5, 3), ('the length, x mm, of leaves', 'x', [(20, 30), (30, 35), (35, 40), (40, 50), (50, 80)], (18, 33, 27, 24, 21), 0, 3, 3.6, 3), ('the mass, m grams, of letters', 'm', [(0, 20), (20, 30), (30, 40), (40, 60), (60, 100)], (22, 35, 28, 26, 14), 1, 1.5, 7, 3),
            ('the distance, d km, that customers live from a shop', 'd', [(0, 2), (2, 4), (4, 6), (6, 10), (10, 20)], (24, 36, 18, 16, 10), 2, 2, 4.5, 3), ('the age, a years, of members of a club', 'a', [(10, 20), (20, 25), (25, 30), (30, 45), (45, 65)], (14, 32, 25, 24, 18), 0, 4, 2.8, 3)]:
        Wi, Wj = cls[i][1] - cls[i][0], cls[j][1] - cls[j][0]; w_, h_ = Q_(w), Q_(h); w2 = w_ * Wj / Wi; ar = w_ * h_; a2 = ar * f[j] / f[i]; h2_ = a2 / w2; N = sum(f); cum = 0
        for z, (p, q_) in enumerate(cls):
            if cum + f[z] >= R_(N, 2): break
            cum += f[z]
        med = p + (R_(N, 2) - cum) / f[z] * (q_ - p); mean = sum(R_(a + b, 2) * k for (a, b), k in zip(cls, f)) / N; assert abs(mean - med) / med > .03, (mean, med)
        Q = 'The table summarises %s, for a random sample of %d.\nClass | %s\nFrequency | %s\nA histogram is drawn to represent this data.\nThe bar for the class %d to %d has a width of %s cm and a height of %s cm.' % (ctx, N, ' | '.join('%d to %d' % c for c in cls), ' | '.join(map(str, f)), *cls[i], g_(w), g_(h))
        parts = [('Find the width and the height of the bar for the class %d to %d.' % cls[j], [['B1', 'width = %s cm' % dc(w2)], ['M1', '%s cm² represents %d, so %d needs %s cm²' % (dc(ar), f[i], f[j], ex_(a2))], ['A1', 'height = %s cm' % ex_(h2_)]]),
                 ('Use linear interpolation to estimate the median of %s.' % v, [['M1', '%d + (%s - %d)/%d × %d' % (p, dc(R_(N, 2)), cum, f[z], q_ - p)], ['A1', 'awrt %s' % n3(med)]]),
                 ('Estimate the mean of %s.' % v, [['M1', 'uses the midpoints: %s ÷ %d' % (dc(mean * N), N)], ['A1', 'awrt %s' % n3(mean)]]),
                 ('Use your answers to parts (b) and (c) to explain whether a normal distribution is a suitable model for %s.' % v, [['B1', 'the mean is %s than the median, so the data is not symmetric, and a normal distribution may not be suitable' % ('greater' if mean > med else 'less')]])]
        out.append(h2(Q, parts, 'Compare areas, not heights: %s cm² stands for %d. Then divide the new area by the new width.' % (dc(ar), f[i])))
    return out

h3 = F.kind(DIA, HIS, 'ps_hist_curve', 1840, 'June 2023 Paper 31 Q6')
@F.fam
def f_h3():
    x = symbols('x'); out = []
    for ctx, N, L_, b, obs, kind in [('the time, x minutes, that each of 120 customers waited', 120, 10, 3, 28, 'q'), ('the distance, x km, that each of 90 people cycled', 90, 6, 2, 41, 's'), ('the lifetime, x hours, of each of 200 candles', 200, 12, 4, 49, 'q'), ('the mass, x grams, of each of 80 shells', 80, 8, 2, 48, 's'), ('the depth, x metres, at each of 150 points in a lake', 150, 5, 1, 17, 'q')]:
        f = x * (L_ - x) if kind == 'q' else (L_ - x) ** 2; ft = 'x(%d - x)' % L_ if kind == 'q' else '(%d - x)^2' % L_; I = sint(f, (x, 0, L_)); k = N / I; ex = k * sint(f, (x, 0, b))
        near(ex, float(k) * sum(float(f.subs(x, (i + .5) * b / 400)) for i in range(400)) * b / 400, 1e-3); ok = abs(obs - ex) < 5; assert ok or abs(obs - ex) > 8, (obs, float(ex))
        kk = fr(k) if k.q == 1 else '(%s)' % fr(k)
        Q = 'A student draws a histogram, with frequency density on the vertical axis, to show %s.\nEvery value is between 0 and %d. The student models the tops of the bars by the curve with equation\ny = k%s     0 ≤ x ≤ %d\nwhere k is a constant, so that the area under the curve is equal to the total frequency.' % (ctx, L_, ft, L_)
        parts = [('Use calculus to show that k = %s' % fr(k), [['M1', 'k ∫_(0)^(%d) %s dx = %d' % (L_, ft, N)], ['M1', 'integrates: %s' % ('%sx^2 - x^3/3' % ('' if L_ == 2 else fr(R_(L_, 2)) if L_ % 2 == 0 else '(%s)' % fr(R_(L_, 2))) if kind == 'q' else '-(%d - x)^3/3' % L_)], ['A1', 'the integral is %s' % fr(I)], ['A1*', 'k = %d ÷ %s = %s' % (N, fr(I), fr(k))]]),
                 ('Use the model to estimate the number with a value of less than %d' % b, [['M1', '%s ∫_(0)^(%d) %s dx' % (kk, b, ft)], ['A1', ex_(ex) if ex.q == 1 else 'awrt ' + n3(ex)]]),
                 ('In fact, %d of the values were less than %d\nComment on the suitability of the model.' % (obs, b), [['B1ft', '%d is %s to %s, so the model %s' % (obs, 'close' if ok else 'not close', n3(ex), 'seems suitable for these values' if ok else 'may not be suitable')]])]
        out.append(h3(Q, parts, 'Area is frequency, so the whole area under the curve has to be %d. That gives an equation for k, and the same integral with a new limit gives the estimate.' % N))
    return out

h4 = F.kind(DIA, BOX, 'ps_box_compare', 1590, 'June 2018 Paper 3 Q4')
@F.fam
def f_h4():
    out = []
    for ctx, unit, A, B_, s1, s2, a, b, st in [('the times taken by two groups to solve a puzzle', 'minutes', 'group A', 'group B', (6, 11, 15, 18, 27), (4, 13, 19, 26, 34), 0, 40, 5), ('the ages of the members of two choirs', 'years', 'choir A', 'choir B', (18, 27, 34, 46, 62), (16, 22, 25, 31, 48), 10, 70, 10), ('the masses of the apples from two trees', 'grams', 'tree A', 'tree B', (90, 118, 126, 140, 170), (100, 122, 135, 142, 158), 80, 180, 20),
            ('the daily hours of sunshine at two towns in one summer', 'hours', 'town A', 'town B', (0, 3, 5, 9, 14), (1, 6, 8, 10, 13), 0, 16, 2), ('the marks of two classes in a test', 'marks', 'class A', 'class B', (21, 38, 52, 60, 78), (30, 44, 49, 55, 70), 10, 90, 10)]:
        i1, i2 = s1[3] - s1[1], s2[3] - s2[1]; hi = A if s1[2] > s2[2] else B_; nar = A if i1 < i2 else B_; assert i1 != i2
        Q = 'A student compares %s.\nThe box plot summarises the results for %s.\nThe results for %s are\nSmallest | Lower quartile | Median | Upper quartile | Largest\n%s' % (ctx, A, B_, ' | '.join(map(str, s2)))
        parts = [('Write down the median for %s.' % A, [['B1', '%d %s' % (s1[2], unit)]]),
                 ('Find the interquartile range for %s and for %s.' % (A, B_), [['B1', '%s: %d - %d = %d' % (A, s1[3], s1[1], i1)], ['B1', '%s: %d - %d = %d' % (B_, s2[3], s2[1], i2)]]),
                 ('Compare the two distributions, in context.', [['B1', 'the median for %s is higher (%d and %d), so its values are higher on average' % (hi, max(s1[2], s2[2]), min(s1[2], s2[2]))], ['B1', 'the interquartile range for %s is smaller (%d and %d), so its values are more consistent' % (nar, min(i1, i2), max(i1, i2))]]),
                 ('Give one reason why the interquartile range may be a better measure of spread than the range.', [['B1', 'it is not affected by one very large or very small value']])]
        out.append(h4(Q, parts, 'A comparison needs one sentence about an average and one about spread, each with numbers and in the words of the question.', diagram=boxplot(*s1, a, b, st, '%s (%s)' % (A, unit))))
    return out

h5 = F.kind(DIA, BOX, 'ps_box_changes', 1720, 'June 2018 Paper 3 Q4')
@F.fam
def f_h5():
    out = []
    for ctx, data, add in [('the number of emails received on each of 11 days', (12, 15, 17, 18, 21, 23, 24, 26, 29, 33, 41), (9, 28)), ('the length, in minutes, of each of 11 phone calls', (3, 5, 6, 8, 9, 11, 13, 16, 18, 22, 25), (7, 27)), ('the mass, in kg, of each of 11 parcels', (2, 4, 5, 7, 8, 10, 12, 13, 15, 19, 24), (1, 11)), ('the score in each of 11 games', (31, 36, 38, 40, 45, 47, 52, 55, 58, 63, 70), (42, 72)), ('the length, in metres, of each of 11 jumps', (3.1, 3.4, 3.5, 3.9, 4.2, 4.4, 4.7, 4.8, 5.1, 5.5, 6.2), (4.0, 6.4))]:
        s = (data[0], data[2], data[5], data[8], data[10]); d2 = sorted(data + add); t = (d2[0], d2[3], d2[6], d2[9], d2[12]); iq = s[3] - s[1]; up, lo = s[3] + 1.5 * iq, s[1] - 1.5 * iq; clean = data[0] >= lo and data[-1] <= up; assert clean
        ch = [(m, b) for m, a, b in zip(('smallest value', 'lower quartile', 'median', 'upper quartile', 'largest value'), s, t) if abs(a - b) > 1e-9]; assert 2 <= len(ch) <= 4, ch
        Q = 'Asha records %s. The results, in order, are\n%s' % (ctx, ', '.join(map(g_, data)))
        parts = [('Find the median and the quartiles.', [['B1', 'median = %s, the 6th value' % g_(s[2])], ['B1', 'lower quartile = %s (3rd) and upper quartile = %s (9th)' % (g_(s[1]), g_(s[3]))]]),
                 ('An outlier is defined as any value more than 1.5 × interquartile range above the upper quartile or below the lower quartile.\nShow that there are no outliers.', [['M1', 'limits: %s - 1.5 × %s = %s and %s + 1.5 × %s = %s' % (g_(s[1]), g_(iq), g_(lo), g_(s[3]), g_(iq), g_(up))], ['A1*', 'every value is between the limits']]),
                 ('Two more results, %s and %s, are added. For 13 results, the lower quartile is the 4th value and the upper quartile is the 10th.\nState which of the smallest value, lower quartile, median, upper quartile and largest value will change, and give the new values.' % tuple(map(g_, add)), [['M1', 'puts the 13 results in order'], ['A1', ', '.join('%s now %s' % (m, g_(b)) for m, b in ch)], ['A1', 'the others stay the same']])]
        out.append(h5(Q, parts, 'Work out the position first, then count along the ordered list. A new value at the end of the list always moves the end of the box plot, but it may leave the middle alone.'))
    return out

h6 = F.kind(DIA, GRP, 'ps_grouped_estimates', 1630, 'Spec 2.1 and 2.3 (grouped data; wording of June 2023 Paper 31 Q6)')
@F.fam
def f_h6():
    out = []
    for ctx, v, unit, cls, f, lim in [('the masses, m kg, of 80 suitcases', 'm', 'kg', [(5, 10), (10, 15), (15, 20), (20, 25), (25, 35)], (8, 22, 27, 16, 7), 23), ('the times, t minutes, of 60 phone calls', 't', 'minutes', [(0, 2), (2, 4), (4, 6), (6, 10), (10, 20)], (9, 17, 14, 12, 8), 9), ('the lengths, x cm, of 100 fish', 'x', 'cm', [(10, 20), (20, 25), (25, 30), (30, 40), (40, 50)], (14, 24, 31, 22, 9), 35),
            ('the speeds, v km per hour, of 120 vans', 'v', 'km per hour', [(30, 40), (40, 50), (50, 60), (60, 70), (70, 90)], (11, 34, 42, 25, 8), 65), ('the heights, h cm, of 50 seedlings', 'h', 'cm', [(2, 4), (4, 6), (6, 8), (8, 10), (10, 14)], (6, 13, 17, 10, 4), 9)]:
        N = sum(f); assert str(N) in ctx; cum = 0
        for z, (p, q_) in enumerate(cls):
            if cum + f[z] >= R_(N, 2): break
            cum += f[z]
        med = p + (R_(N, 2) - cum) / f[z] * (q_ - p); m = sum(R_(a + b, 2) * k for (a, b), k in zip(cls, f)) / N; pcs = [(b - max(a, lim), b - a, k) for (a, b), k in zip(cls, f) if b > lim]; ab = sum(R_(k * n_, d_) for n_, d_, k in pcs)
        Q = 'The table summarises %s.\nClass | %s\nFrequency | %s' % (ctx, ' | '.join('%d to %d' % k for k in cls), ' | '.join(map(str, f)))
        parts = [('Estimate the mean.', [['M1', 'midpoints × frequencies: total %s, divided by %d' % (dc(m * N), N)], ['A1', 'awrt %s %s' % (n3(m), unit)]]),
                 ('Use linear interpolation to estimate the median.', [['M1', '%d + (%s - %d)/%d × %d' % (p, dc(R_(N, 2)), cum, f[z], q_ - p)], ['A1', 'awrt %s %s' % (n3(med), unit)]]),
                 ('Estimate the number for which %s > %d' % (v, lim), [['M1', ' + '.join('%d/%d × %d' % z if z[0] != z[1] else str(z[2]) for z in pcs)], ['A1', 'awrt %s' % n3(ab) if ab.q > 1 else str(ab)]]),
                 ('Explain why your answer to part (a) is only an estimate.', [['B1', 'the exact values are not known, so the midpoint of each class has been used instead']])]
        out.append(h6(Q, parts, 'Interpolation goes a fraction of the way through the class: how many more you need, over how many are in the class, times the width.'))
    return out

h7 = F.kind(DIA, GRP, 'ps_grouped_sd', 1740, 'Spec 2.3 with 4.2 (sd of grouped data and a normal model; layout of June 2023 Paper 31 Q6)')
@F.fam
def f_h7():
    out = []
    for ctx, v, cls, f, cut in [('the masses, m grams, of 100 eggs', 'm', [(40, 45), (45, 50), (50, 55), (55, 60), (60, 70)], (7, 24, 38, 21, 10), 50), ('the times, t seconds, of 80 swimmers', 't', [(50, 60), (60, 65), (65, 70), (70, 75), (75, 90)], (9, 18, 26, 17, 10), 65), ('the lengths, x mm, of 120 screws', 'x', [(20, 24), (24, 26), (26, 28), (28, 30), (30, 34)], (12, 27, 41, 28, 12), 26),
            ('the waiting times, w minutes, of 90 patients', 'w', [(0, 5), (5, 10), (10, 20), (20, 40), (40, 80)], (36, 24, 13, 10, 7), 5), ('the prices, p pounds, of 60 coats', 'p', [(20, 40), (40, 60), (60, 80), (80, 120), (120, 200)], (22, 16, 9, 7, 6), 60)]:
        N = sum(f); assert str(N) in ctx; mid = [R_(a + b, 2) for a, b in cls]; s1 = sum(m * k for m, k in zip(mid, f)); s2 = sum(m * m * k for m, k in zip(mid, f)); mean = s1 / N; sd = math.sqrt(s2 / N - mean ** 2); rel = R_(sum(k for (a, b), k in zip(cls, f) if b <= cut), N); pn = N_lt(cut, float(mean), sd); ok = abs(pn - rel) < .035
        assert ok or abs(pn - rel) > .045, (ctx, pn, float(rel)); assert abs(pn - N_lt(cut, float(n3(mean)), float(n3(sd)))) < .008
        Q = 'The table summarises %s.\nClass | %s\nFrequency | %s\nUsing y for the midpoint of each class and f for the frequency,\nΣfy = %s     Σfy^2 = %s' % (ctx, ' | '.join('%d to %d' % k for k in cls), ' | '.join(map(str, f)), num2(s1), num2(s2))
        parts = [('Estimate the mean and the standard deviation.', [['B1', 'mean = %s ÷ %d = %s' % (num2(s1), N, ex_(mean))], ['M1', '√(%s/%d - %s^2)' % (num2(s2), N, n3(mean) if 'awrt' in ex_(mean) else ex_(mean))], ['A1', 'sd = awrt %s' % n3(sd)]]),
                 ('A student models %s by a normal distribution with this mean and standard deviation.\nUse the model to find P(%s < %d).' % (v, v, cut), [['M1', 'normal with mean %s and sd %s' % (n3(mean), n3(sd))], ['A1', 'awrt %s' % n2(pn)]]),
                 ('By comparing your answer to part (b) with the data, comment on the suitability of the model.', [['M1', 'from the table, %d/%d = %s' % (rel * N, N, n3(rel))], ['A1ft', 'this is %s to %s, so the model %s' % ('close' if ok else 'not close', n2(pn), 'seems suitable' if ok else 'does not seem suitable')]])]
        out.append(h7(Q, parts, 'Standard deviation is the root of "mean of the squares minus square of the mean". Keep the full mean in your calculator, because rounding it early changes the answer.'))
    return out

# ================================================================ 2.2.1 Regression
RGL, LOGC, COR = 'Regression lines', 'Coding with logarithms', 'Correlation'
r1 = F.kind(REG, RGL, 'ps_reg_interpret', 1590, 'June 2025 Paper 31 Q4')
@F.fam
def f_r1():
    out = []
    for x, xn, xu, y, yn, a, b, lo, hi, ask, ext, itp in [('t', 'the outside temperature, in °C,', '°C', 'e', 'the electricity used by a house in a day, in kWh', 24.6, -.85, 2, 19, 12, 35, 'for each extra 1 °C, the electricity used in a day falls by about 0.85 kWh'), ('d', 'the distance of a flat from a station, in km,', 'km', 'r', 'the monthly rent, in pounds', 1240, -55, .5, 9, 4, 30, 'for each extra 1 km from the station, the monthly rent falls by about £55'),
            ('h', 'the number of hours of training', 'hours', 's', 'the score in a test, in marks', 31.5, 2.4, 1, 14, 10, 40, 'for each extra hour of training, the score goes up by about 2.4 marks'), ('a', 'the age of a tree, in years,', 'years', 'w', 'the width of its trunk, in cm', 3.8, 1.35, 4, 40, 20, 200, 'for each extra year of age, the width of the trunk goes up by about 1.35 cm'), ('p', 'the price of a ticket, in pounds,', 'pounds', 'n', 'the number of people at a show', 820, -13.5, 10, 45, 30, 60, 'for each extra £1 on the price, about 13.5 fewer people come to the show')]:
        sg = '+' if b > 0 else '-'
        Q = 'A student uses a random sample to investigate %s and %s.\nThe student calls these %s and %s.\nThe values of %s in the sample are from %s to %s\nThe equation of the regression line of %s on %s is\n%s = %s %s %s%s' % (xn, yn, x, y, x, g_(lo), g_(hi), y, x, y, g_(a), sg, g_(abs(b)), x)
        parts = [('State which of the two is the explanatory variable, giving a reason.', [['B1', '%s, because it is the one used to explain or predict %s' % (xn.split(',')[0], yn.split(',')[0])]]),
                 ('Give an interpretation of the gradient of the regression line.', [['B1', itp]]),
                 ('Use the regression line to estimate %s when %s = %s' % (y, x, g_(ask)), [['B1', '%s %s %s × %s = %s' % (g_(a), sg, g_(abs(b)), g_(ask), g_(a + b * ask))]]),
                 ('State, giving a reason, whether the regression line should be used to estimate %s when %s = %s' % (y, x, g_(ext)), [['B1', 'no: %s is outside the range of the data (%s to %s), so this is extrapolation and may be unreliable' % (g_(ext), g_(lo), g_(hi))]])]
        out.append(r1(Q, parts, 'An interpretation needs three things: the context, the number and the units. "As one goes up the other goes %s" is not enough.' % ('up' if b > 0 else 'down')))
    return out

r2 = F.kind(REG, COR, 'ps_reg_scatter', 1580, 'Oct 2021 Paper 31 Q2')
@F.fam
def f_r2():
    out = []
    for ctx, pts, xm, ym, xs, ys, who, cl, sg, ans in [
            ('the age of a car, x years, and its value, y thousand pounds, for 10 cars', [(1, 18), (2, 16.5), (3, 14), (4, 13.2), (5, 11), (6, 10.4), (7, 8), (8, 7.4), (9, 5.5), (10, 5)], 12, 20, 2, 5, 'Rosa', 'an older car always has a lower value', 'negative', 'not correct: the scatter diagram shows a trend, and there could be cars that do not follow it'),
            ('the hours of revision, x, and the mark, y, of 10 students', [(1, 22), (2, 35), (3, 30), (4, 46), (5, 44), (6, 58), (7, 53), (8, 67), (9, 72), (10, 70)], 12, 80, 2, 20, 'Will', 'the diagram proves that more revision causes a higher mark', 'positive', 'not correct: correlation does not prove cause, and students who revise more may differ in other ways as well'),
            ('the height above sea level, x hundred metres, and the temperature, y °C, at 9 places', [(1, 19), (2, 18.4), (3, 17), (5, 16.1), (6, 14.6), (8, 13.9), (9, 12), (11, 11.4), (12, 10)], 14, 20, 2, 5, 'Mia', 'there is no correlation between height and temperature', 'negative', 'not correct: the points lie close to a straight line that slopes down'),
            ('the number of ice creams, x, and the number of sunglasses, y, sold on 9 days', [(10, 4), (20, 9), (30, 8), (40, 14), (50, 17), (60, 16), (70, 22), (80, 27), (90, 26)], 100, 30, 20, 10, 'Omar', 'selling more ice creams causes more sunglasses to be sold', 'positive', 'not reasonable: both are probably caused by a third thing, such as sunny weather'),
            ('the length, x cm, and the mass, y grams, of 9 fish', [(12, 90), (15, 140), (17, 150), (20, 230), (22, 240), (25, 320), (27, 330), (30, 420), (32, 430)], 36, 500, 6, 100, 'Nell', 'longer fish tend to be heavier', 'positive', 'reasonable: the points show a clear trend upwards')]:
        n = len(pts); assert str(n) in ctx; mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n; r = sum((a - mx) * (b - my) for a, b in pts) / math.sqrt(sum((a - mx) ** 2 for a, _ in pts) * sum((b - my) ** 2 for _, b in pts)); cv = rcrit(n, .05); assert .93 < abs(r) and (r > 0) == (sg == 'positive'); rr = half_up(r, 2)
        parts = [('Describe the correlation between x and y.', [['B1', 'strong %s correlation' % sg]]),
                 ('%s says that "%s".\nComment on this claim.' % (who, cl), [['B1', ans]]),
                 ('One of these is the product moment correlation coefficient for the data.\n-1.04, %s, %s, -0.42, 0.42, 1.04\nState which one, giving a reason.' % tuple(sorted(('-' + rr.strip('-'), rr.strip('-')), key=float)), [['B1', '%s, because the points are close to a straight line with a %s gradient, and the value has to be between -1 and 1' % (rr, sg)]]),
                 ('Test, at the 5%% level of significance, whether there is evidence of a %s correlation between x and y.\nState your hypotheses clearly. The critical value for this test is %s%s' % (sg, '' if r > 0 else '-', cv), [['B1', 'H0: ρ = 0, H1: ρ %s 0' % ('>' if r > 0 else '<')], ['B1ft', '%s, so there is sufficient evidence of a %s correlation between x and y' % ('%s > %s' % (rr, cv) if r > 0 else '%s < -%s' % (rr, cv), sg)]])]
        out.append(r2('The scatter diagram shows %s.' % ctx, parts, 'Use the word correlation when you describe a scatter diagram, with its strength and direction. Cause is a separate question, and a diagram can never prove it.', diagram=scatter(pts, 'x', 'y', xm, ym, xs, ys)))
    return out

r3 = F.kind(REG, LOGC, 'ps_reg_log_simple', 1640, 'June 2019 Paper 31 Q3')
@F.fam
def f_r3():
    out = []
    for ctx, ty, c, m, at, v in [('the number of cells, N, in a sample after t hours', 'e', 2.3, .12, 5, 'N'), ('the value, V pounds, of a machine after t years', 'e', 3.9, -.08, 4, 'V'), ('the time, T seconds, for one swing of a pendulum of length x cm', 'p', -.7, .5, 64, 'T'), ('the number of visitors, V, to a website after t weeks', 'e', 1.6, .07, 10, 'V'), ('the mass, M grams, of a fish of length x cm', 'p', -1.9, 3.05, 20, 'M')]:
        e = ty == 'e'; a = 10 ** c; b = 10 ** m; val = a * b ** at if e else a * at ** m; sg = '+' if m > 0 else '-'; T_ = 't' if e else 'X'; pw = lambda z: g_(z) if z > 0 else '(%s)' % g_(z)
        Q = 'A scientist records %s.\nThe data is coded using Y = log_10 (%s)%s and the equation of the regression line of Y on %s is\nY = %s %s %s%s' % (ctx, v, '' if e else ' and X = log_10 (x),', T_, g_(c), sg, g_(abs(m)), T_)
        parts = [('Show that %s = %s, where a and b are constants, and find the value of a and the value of b, giving each to 3 significant figures.' % (v, 'ab^t' if e else 'ax^b'), [['M1', '%s = 10^Y, and Y = %s %s %s%s' % (v, g_(c), sg, g_(abs(m)), T_)], ['M1', 'splits this into 10^%s × %s' % (pw(c), '(10^%s)^t' % pw(m) if e else 'x^%s' % g_(m))], ['A1', 'a = awrt %s' % n3(a)], ['A1', 'b = %s' % ('awrt ' + n3(b) if e else g_(m))]]),
                 ('Hence estimate the value of %s when %s = %d' % (v, 't' if e else 'x', at), [['B1', 'awrt %s' % n2(val)]])]
        out.append(r3(Q, parts, 'Undo the log first: %s = 10^Y. Then use the index laws to pull the constant apart from the part with %s in it.' % (v, 't' if e else 'x')))
    return out

r4 = F.kind(REG, LOGC, 'ps_reg_log_log_test', 1780, 'June 2022 Paper 31 Q6')
@F.fam
def f_r4():
    out = []
    for ctx, xv, yv, n, r, c, m, al, at in [('the mass, m grams, and the wingspan, w cm, of birds', 'm', 'w', 12, .934, .92, .38, 1, 450), ('the population, p thousand, and the area, A km², of towns', 'p', 'A', 10, .871, -.35, .82, 5, 60), ('the distance, d million km, from a star, and the time, T days, to go round it, for planets', 'd', 'T', 8, .989, -.71, 1.5, 1, 150), ('the speed, v km per hour, and the stopping distance, s metres, of cars', 'v', 's', 14, .962, -1.55, 1.75, 2.5, 80), ('the depth, h metres, and the flow, F litres per second, of streams', 'h', 'F', 9, .903, 2.64, 1.6, 1, 1.4)]:
        cv = rcrit(n, al / 100); assert r > float(cv); a = 10 ** c; val = a * at ** m
        Q = 'A researcher records %s, for a random sample of %d.\nThe data is coded using x = log_10 (%s) and y = log_10 (%s)\nThe product moment correlation coefficient between x and y is %s' % (ctx, n, xv, yv, g_(r))
        parts = [('Test, at the %s%% level of significance, whether there is evidence of a positive correlation between x and y.\nState your hypotheses clearly. The critical value for this test is %s' % (g_(al), cv), [['B1', 'H0: ρ = 0, H1: ρ > 0'], ['M1', '%s > %s, so it is in the critical region' % (g_(r), cv)], ['A1', 'there is sufficient evidence of a positive correlation between x and y']]),
                 ('The equation of the regression line of y on x is y = %s + %sx\nShow that %s = a%s^k, where a and k are constants to be found to 2 significant figures.' % (g_(c), g_(m), yv, xv), [['M1', 'log_10 (%s) = %s + %s log_10 (%s)' % (yv, g_(c), g_(m), xv)], ['M1', '%s = 10^%s × %s^%s' % (yv, g_(c) if c > 0 else '(%s)' % g_(c), xv, g_(m))], ['A1', 'k = %s' % n2(m)], ['A1', 'a = awrt %s' % n2(a)]]),
                 ('Estimate %s when %s = %s, and state one condition for this estimate to be reliable.' % (yv, xv, g_(at)), [['B1', 'awrt %s, allowing for rounding in a and k' % n2(val)], ['B1', '%s = %s must be inside the range of the data' % (xv, g_(at))]])]
        out.append(r4(Q, parts, 'A straight line between two logs means a power law. The gradient becomes the power, and the constant becomes 10 to that number.'))
    return out

r5 = F.kind(REG, COR, 'ps_reg_curved', 1740, 'June 2024 Paper 31 Q2')
@F.fam
def f_r5():
    out = []
    for ctx, k, base, sc, ts, xm, ym, xs, ys in [('the time of day, t hours after midnight, and the number, y, of people in a park', 14, 90, -1.4, (7, 8, 10, 11, 13, 14, 16, 17, 19, 21), 24, 100, 4, 20), ('the speed, t km per hour, and the fuel used, y litres per 100 km, by a car', 80, 5, .0011, (32, 40, 50, 60, 70, 82, 95, 108, 120, 130), 140, 10, 20, 2), ('the age, t years, and the reaction time, y hundredths of a second, of ten people', 26, 21, .02, (6, 10, 14, 20, 26, 32, 38, 42, 46, 51), 60, 40, 10, 10),
            ('the amount of water, t litres, and the height, y cm, of ten tomato plants', 5.5, 70, -1.8, (1, 2, 3, 4, 5, 6.5, 8, 9, 10, 11), 12, 80, 2, 20), ('the temperature, t °C, and the number, y, of seeds that grow', 23, 48, -.16, (8, 11, 14, 17, 20, 23, 26, 29, 32, 36), 40, 60, 5, 10)]:
        jit = (1, -1.2, .6, -.7, 1, .2, -1, .8, -.5, .9); P_ = [(t, base + sc * (t - k) ** 2 + j * ym / 55) for t, j in zip(ts, jit)]; assert all(0 < p[1] < ym for p in P_), P_
        def cor(D):
            ma, mb = sum(a for a, _ in D) / 10, sum(b for _, b in D) / 10; return sum((a - ma) * (b - mb) for a, b in D) / math.sqrt(sum((a - ma) ** 2 for a, _ in D) * sum((b - mb) ** 2 for _, b in D))
        rr, r2_ = cor(P_), cor([((a - k) ** 2, b) for a, b in P_]); cv = rcrit(10, .05); assert .05 < abs(rr) < float(cv) - .05, (ctx, rr); assert abs(r2_) > .93; up = rr > 0; pos = sc > 0
        Q = 'The scatter diagram shows %s.\nThe product moment correlation coefficient between t and y is %s' % (ctx, half_up(rr, 2))
        parts = [('Test, at the 5%% level of significance, whether there is evidence of a %s correlation between t and y.\nState your hypotheses clearly. The critical value for this test is %s%s' % ('positive' if up else 'negative', '' if up else '-', cv), [['B1', 'H0: ρ = 0, H1: ρ %s 0' % ('>' if up else '<')], ['B1', '%s is not in the critical region, so there is insufficient evidence of a %s correlation between t and y' % (half_up(rr, 2), 'positive' if up else 'negative')]]),
                 ('Use the scatter diagram to explain why this does not mean that t and y are unrelated.', [['B1', 'the points lie close to a curve, so there is a relationship, but it is not linear']]),
                 ('The data is coded using u = (t - k)^2, where k is a constant. The correlation coefficient between u and y is close to %s\nSuggest a suitable value of k, giving a reason.' % ('1' if pos else '-1'), [['B1', 'k close to %s' % g_(k)], ['B1', 'the curve has its %s point near t = %s and looks symmetrical about it' % ('lowest' if pos else 'highest', g_(k))]]),
                 ('The equation of the regression line of y on u is y = p + qu.\nState, with a reason, whether q is positive or negative.', [['B1', '%s, because y %s as t moves away from %s' % ('positive' if pos else 'negative', 'increases' if pos else 'decreases', g_(k))]])]
        out.append(r5(Q, parts, 'The correlation coefficient only measures how close points are to a straight line. (t - k)^2 measures how far t is from the turning point, which is what straightens this curve.', diagram=scatter(P_, 't', 'y', xm, ym, xs, ys)))
    return out

r6 = F.kind(REG, RGL, 'ps_reg_coded_line', 1730, 'Spec 2.2 with 2.3 (a regression line from coded data; wording of June 2025 Paper 31 Q4)')
@F.fam
def f_r6():
    out = []
    for ctx, cx, dx, cy, dy, uu, vv, p, q_, at, lo, hi, itp in [('the year, x, and the average price, y pounds, of a house', 2000, 1, 0, 1000, 'x - 2000', 'y/1000', 124, 6.5, 2014, 2000, 2020, 'the average price went up by about £6500 each year'), ('the height above sea level, x metres, and the pressure, y hPa,', 0, 100, 1000, 1, 'x/100', 'y - 1000', 13.2, -11.4, 450, 100, 900, 'the pressure falls by about 0.114 hPa for each metre of height'),
            ('the mass hung on a spring, x kg, and its length, y mm,', 0, .5, 200, 1, '2x', 'y - 200', 4.6, 12.5, 3, .5, 5, 'the length goes up by about 25 mm for each extra kg'), ('the temperature, x °C, and the daily sales, y pounds, of a kiosk', 15, 1, 0, 100, 'x - 15', 'y/100', 8.4, .65, 22, 10, 28, 'the daily sales go up by about £65 for each extra 1 °C'), ('the speed, x km per hour, and the noise, y decibels, of a train', 100, 10, 60, 1, '(x - 100)/10', 'y - 60', 14.5, 2.8, 170, 80, 220, 'the noise goes up by about 0.28 decibels for each extra 1 km per hour')]:
        b = Q_(dy) * Q_(q_) / Q_(dx); a = cy + Q_(dy) * Q_(p) - b * cx; val = a + b * at; near(val, cy + dy * (p + q_ * (at - cx) / dx)); assert '%s' % dc(abs(b)) in itp; sg = '+' if q_ > 0 else '-'
        Q = 'A student records %s for a random sample. The values of x are from %s to %s\nThe data is coded using u = %s and v = %s\nThe equation of the regression line of v on u is\nv = %s %s %su' % (ctx, g_(lo), g_(hi), uu, vv, g_(p), sg, g_(abs(q_)))
        parts = [('Find the equation of the regression line of y on x, giving your answer in the form y = a + bx', [['M1', 'substitutes for u and v: %s = %s %s %s(%s)' % (vv, g_(p), sg, g_(abs(q_)), uu)], ['M1', 'multiplies out and makes y the subject'], ['A1', 'y = %s %s %sx' % (dc(a) if abs(a) < 1e6 else int(a), '+' if b > 0 else '-', dc(abs(b)))]]),
                 ('Interpret the value of b in context.', [['B1', itp]]),
                 ('Estimate the value of y when x = %s, and comment on the reliability of your estimate.' % g_(at), [['B1', dc(val)], ['B1', '%s is inside the range of the data, so it should be reliable' % g_(at)]])]
        out.append(r6(Q, parts, 'You can check the estimate without part (a): turn x into u, use the coded line to get v, then undo the coding of y.'))
    return out

# ================================================================ 2.2.2 Mean and standard deviation
MSD, COD, CMB = 'Mean and standard deviation', 'Coding', 'Combining data sets'
m1 = F.kind(CEN, MSD, 'ps_mean_sums', 1600, 'June 2022 Paper 31 Q3')
@F.fam
def f_m1():
    out = []
    for ctx, n, mean, sd, oth, om, os_ in [('the daily mean temperature, x °C, for a random sample of 30 days at a weather station in the south of the UK', 30, 15.2, 2.4, 'a weather station in the north of the UK', 11.8, 2.9), ('the daily mean wind speed, x knots, for a random sample of 25 days at a weather station by the sea', 25, 12.4, 4.6, 'a weather station inland', 7.9, 2.8), ('the time, x minutes, for a random sample of 40 journeys on a new bus route', 40, 23.5, 3.2, 'the old route', 26.1, 5.7),
            ('the mass, x grams, of a random sample of 50 eggs from farm A', 50, 57.6, 4.1, 'farm B', 61.3, 4), ('the daily sunshine, x hours, for a random sample of 20 days in June', 20, 6.8, 3.5, 'October', 3.1, 2.6)]:
        sx = n * mean; sxx = round(n * (sd * sd + mean * mean), 1); s = math.sqrt(sxx / n - mean ** 2); same = abs(os_ - sd) < .2
        Q = 'A student records %s.\nThe results are summarised by\nΣx = %s     Σx^2 = %s' % (ctx, num2(sx), num2(sxx))
        parts = [('Calculate the mean and the standard deviation of these results.', [['B1', 'mean = %s/%d = %s' % (num2(sx), n, g_(mean))], ['M1', '√(%s/%d - %s^2)' % (num2(sxx), n, g_(mean))], ['A1', 'sd = awrt %s' % n3(s)]]),
                 ('For a sample of the same size from %s, the mean is %s and the standard deviation is %s\nCompare the two samples.' % (oth, g_(om), g_(os_)), [['B1', 'the mean for %s is %s (%s and %s)' % (oth, 'higher' if om > mean else 'lower', g_(om), g_(mean))], ['B1', 'the standard deviations are almost the same, so the spread is similar' if same else 'the standard deviation for %s is %s (%s and %s), so its results are %s' % (oth, 'larger' if os_ > sd else 'smaller', g_(os_), g_(sd), 'more varied' if os_ > sd else 'more consistent')]])]
        out.append(m1(Q, parts, 'Square the mean, not the sum. If the number under the root comes out negative, you have forgotten to divide Σx^2 by %d.' % n))
    return out

m2 = F.kind(CEN, COD, 'ps_mean_coded', 1620, 'Oct 2021 Paper 31 Q3')
@F.fam
def f_m2():
    out = []
    for ctx, a, b, n, my, sy, ut in [('the daily mean air pressure, x hPa, at an airfield for a random sample of 20 days', 1000, 1, 20, 13.4, 6.2, 'hPa'), ('the distance, x km, cycled by 25 people in a year', 500, 10, 25, 8.4, 3.6, 'km'), ('the mass, x grams, of 40 bags of sugar', 1000, .5, 40, 5.2, 2.4, 'grams'), ('the attendance, x, at 16 matches', 4000, 100, 16, 14.5, 3.4, ''), ('the salary, x pounds, of 30 workers', 20000, 1000, 30, 6.8, 4.2, 'pounds')]:
        s1 = n * my; s2 = round(n * (sy * sy + my * my), 1); s = math.sqrt(s2 / n - my * my); X, SX = a + b * my, b * s; cd = 'y = x - %d' % a if b == 1 else 'y = (x - %d)/%s' % (a, g_(b))
        Q = 'A student records %s.\nThe data is coded using %s\nThe coded data is summarised by\nΣy = %s     Σy^2 = %s' % (ctx, cd, num2(s1), num2(s2))
        parts = [('Find the mean and the standard deviation of the coded data.', [['B1', 'mean of y = %s' % g_(my)], ['M1', '√(%s/%d - %s^2)' % (num2(s2), n, g_(my))], ['A1', 'sd of y = awrt %s' % n3(s)]]),
                 ('Hence find the mean and the standard deviation of x.', [['B1ft', ('mean = %d + %s%s = %s %s' % (a, '' if b == 1 else g_(b) + ' × ', g_(my), num2(X), ut)).strip()], ['B1ft', ('sd = the same, awrt %s %s' % (n3(SX), ut) if b == 1 else 'sd = %s × %s = awrt %s %s' % (g_(b), n3(s), n3(SX), ut)).strip()]]),
                 ('Give one reason for coding the data.', [['B1', 'it makes the numbers smaller, so they are easier to work with']])]
        out.append(m2(Q, parts, 'Undo the coding for the mean in full. For the standard deviation, ignore the %d, because adding the same amount to everything does not change the spread.' % a))
    return out

m3 = F.kind(CEN, CMB, 'ps_mean_combine', 1590, 'Oct 2020 Paper 31 Q3')
@F.fam
def f_m3():
    out = []
    for ctx, unit, n1_, m1_, n2_, mt, wr, rt in [('the masses of the 18 players in a squad', 'kg', 18, 79.5, 22, 80.25, 68, 86), ('the marks of the 24 students in a class', 'marks', 24, 61.5, 30, 62.7, 36, 63), ('the times of the 15 runners in a club', 'minutes', 15, 42.4, 20, 41.9, 47, 41), ('the ages of the 32 members of a gym', 'years', 32, 37.25, 40, 36.3, 63, 36), ('the prices of the 25 meals on a menu', 'pounds', 25, 14.6, 30, 15.1, 18, 13)]:
        t1_, t2_ = Q_(m1_) * n1_, Q_(mt) * n2_; k = n2_ - n1_; mk = (t2_ - t1_) / k; new = (t2_ - wr + rt) / n2_
        parts = [('Find the total of these %d values.' % n1_, [['B1', '%d × %s = %s' % (n1_, g_(m1_), dc(t1_))]]),
                 ('%d more values are added. The mean of all %d is now %s %s.\nFind the mean of the %d values that were added.' % (k, n2_, g_(mt), unit, k), [['M1', '%d × %s - %s = %s' % (n2_, g_(mt), dc(t1_), dc(t2_ - t1_))], ['A1', '%s ÷ %d = %s' % (dc(t2_ - t1_), k, ex_(mk))]]),
                 ('One of the %d values was recorded as %d, but it should have been %d\nFind the correct mean.' % (n2_, wr, rt), [['M1', '(%s - %d + %d) ÷ %d' % (dc(t2_), wr, rt, n2_)], ['A1', ex_(new)]]),
                 ('State, giving a reason, whether the median must also change when the error is corrected.', [['B1', 'no: the median only changes if the correction changes the value or values in the middle']])]
        out.append(m3('The mean of %s is %s %s.' % (ctx, g_(m1_), unit), parts, 'Means cannot be added or averaged directly. Turn each one into a total, work with the totals, then divide at the end.'))
    return out

m4 = F.kind(CEN, MSD, 'ps_mean_argue', 1710, 'June 2025 Paper 31 Q2')
@F.fam
def f_m4():
    out = []
    for ctx, A, B_, vals, mb, sb, cut, cl, one in [('the times, in minutes, that 8 students took to solve a puzzle after being taught by method A', 'method A', 'method B', (12, 15, 11, 14, 13, 16, 12, 15), 13.5, 4.8, 4, 'under 4 minutes', 'student'), ('the distances, in metres, that 8 athletes with coach A threw a javelin', 'coach A', 'coach B', (52, 55, 49, 53, 51, 54, 50, 52), 51.5, 7.4, 66, 'more than 66 metres', 'athlete'), ('the marks of 9 students in class A in a test', 'class A', 'class B', (61, 58, 64, 60, 66, 57, 63, 59, 61), 60.4, 14.2, 88, 'more than 88 marks', 'student'),
            ('the masses, in grams, of 8 tomatoes grown with feed A', 'feed A', 'feed B', (84, 88, 81, 86, 90, 83, 85, 87), 84.9, 13.6, 112, 'more than 112 grams', 'tomato'), ('the times, in seconds, that 9 swimmers in squad A took for 50 metres', 'squad A', 'squad B', (31, 33, 32, 34, 30, 32, 33, 31, 32), 32.4, 4.1, 24, 'under 24 seconds', 'swimmer')]:
        n = len(vals); assert str(n) in ctx; m = sum(vals) / n; s = math.sqrt(sum(v * v for v in vals) / n - m * m); za, zb = abs(cut - m) / s, abs(cut - mb) / sb; assert za > 4 and zb < 2.1, (za, zb)
        parts = [('Find the mean and the standard deviation of these values.', [['B1', 'mean = awrt %s' % n3(m)], ['B1', 'sd = awrt %s' % n3(s)]]),
                 ('For the same number of results from %s, the mean is %s and the standard deviation is %s\nCompare %s and %s.' % (B_, g_(mb), g_(sb), A, B_), [['B1', 'the means are almost the same (%s and %s)' % (n3(m), g_(mb))], ['B1', '%s has a much smaller standard deviation (%s and %s), so its results are more consistent' % (A, n3(s), g_(sb))]]),
                 ('One other %s had a result of %s, but it is not known which group this was from.\nUse the means and standard deviations to decide which is more likely.' % (one, cl), [['M1', '%d is %s standard deviations from the mean for %s, but only %s for %s' % (cut, half_up(za, 1), A, half_up(zb, 1), B_)], ['A1', 'so it is much more likely to be %s, because its results are more spread out' % B_]])]
        out.append(m4('Here are %s.\n%s' % (ctx, ', '.join(map(str, vals))), parts, 'When the means are about equal, the spread decides. A big standard deviation makes extreme values, good and bad, more likely.'))
    return out

m5 = F.kind(CEN, COD, 'ps_mean_coded_two', 1740, 'Oct 2021 Paper 31 Q3')
@F.fam
def f_m5():
    out = []
    for ctx, a, n1_, m1_, sd1, n2_, m2_, sd2, w1, w2 in [('the daily mean pressure, x hPa, at an airfield', 1010, 30, 4.2, 6.1, 20, 7.7, 5.4, 'June', 'July'), ('the mass, x grams, of jars of jam', 340, 24, 2.5, 3.6, 36, 5, 2.8, 'machine A', 'machine B'), ('the height, x cm, of adults', 170, 40, 6.4, 7.5, 60, -3.6, 6.8, 'the men', 'the women'), ('the time, x seconds, to run 400 metres', 60, 15, -2.6, 3.1, 25, 1.4, 4.2, 'team A', 'team B'), ('the mass, x kg, of calves', 150, 10, 12, 9, 15, 3, 11, 'farm A', 'farm B')]:
        S1, S2 = n1_ * m1_, n2_ * m2_; Q1, Q2 = round(n1_ * (sd1 ** 2 + m1_ ** 2)), round(n2_ * (sd2 ** 2 + m2_ ** 2)); N = n1_ + n2_; m = (S1 + S2) / N; s = math.sqrt((Q1 + Q2) / N - m * m); s1 = math.sqrt(Q1 / n1_ - m1_ ** 2)
        Q = 'A student records %s. The data is coded using y = x - %d\nFor %s there are %d values, with Σy = %s and Σy^2 = %d\nFor %s there are %d values, with Σy = %s and Σy^2 = %d' % (ctx, a, w1, n1_, num2(S1), Q1, w2, n2_, num2(S2), Q2)
        parts = [('Find the mean and the standard deviation of x for %s.' % w1, [['B1', 'mean = %d %s %s = %s' % (a, '+' if m1_ > 0 else '-', num2(abs(m1_)), num2(a + m1_))], ['M1', '√(%d/%d - (%s)^2)' % (Q1, n1_, num2(m1_))], ['A1', 'sd = awrt %s' % n3(s1)]]),
                 ('Find the mean and the standard deviation of x for all %d values together.' % N, [['M1', 'adds the sums: Σy = %s and Σy^2 = %d' % (num2(S1 + S2), Q1 + Q2)], ['A1', 'mean = awrt %s' % half_up(a + m, 1)], ['M1', '√(%d/%d - (%s)^2)' % (Q1 + Q2, N, n3(m))], ['A1', 'sd = awrt %s' % n3(s)]]),
                 ('Explain why the standard deviation of x is the same as the standard deviation of y.', [['B1', 'taking %d away from every value moves them all by the same amount, so the spread does not change' % a]])]
        out.append(m5(Q, parts, 'Sums can be added, but means and standard deviations cannot. Combine Σy and Σy^2 for both groups, then use the usual formula once.'))
    return out

m6 = F.kind(CEN, CMB, 'ps_mean_add_two', 1770, 'Oct 2020 Paper 31 Q3')
@F.fam
def f_m6():
    out = []
    for ctx, data, a, b in [('the ages, in years, of the 10 members of a team', (19, 20, 20, 21, 22, 23, 24, 25, 28, 38), 23, 25), ('the masses, in kg, of 10 dogs', (8, 9, 11, 12, 13, 14, 17, 19, 21, 36), 15, 17), ('the marks of 10 students in a quiz', (12, 14, 15, 17, 18, 19, 20, 22, 25, 38), 19, 21), ('the numbers of goals scored in a season by 10 players', (2, 3, 4, 5, 6, 7, 9, 10, 12, 22), 7, 9), ('the times, in minutes, of 10 phone calls', (3, 4, 5, 6, 7, 8, 10, 12, 16, 29), 9, 11)]:
        S_ = sum(data); m = R_(S_, 10); assert m == R_(a + b, 2), (ctx, m); sd = math.sqrt(sum(v * v for v in data) / 10 - float(m) ** 2); med = R_(data[4] + data[5], 2); new = sorted(data + (a, b)); med2 = R_(new[5] + new[6], 2); assert med2 > med and (b - a) / 2 < sd; lim = float(m) + 2 * sd; o = [v for v in data if v > lim]; assert len(o) == 1 and abs(o[0] - lim) > .5
        parts = [('Find the mean and the standard deviation of these values.', [['B1', 'mean = %s' % dc(m)], ['M1', '√(%d/10 - %s^2)' % (sum(v * v for v in data), dc(m))], ['A1', 'sd = awrt %s' % n3(sd)]]),
                 ('An outlier is a value more than 2 standard deviations from the mean.\nFind any outliers.', [['B1', 'the upper limit is %s + 2 × %s = %s, so %d is the only outlier' % (dc(m), n3(sd), n3(lim), o[0])]]),
                 ('Two more values, a and b, are added, where a < b.\nThe mean stays the same, but the median goes up.\nGiven that b - a = %d, find a and b, and show that the median does go up.' % (b - a), [['M1', 'a + b = 2 × %s = %s, so that the mean is unchanged' % (dc(m), dc(2 * m))], ['A1', 'a = %d and b = %d' % (a, b)], ['B1', 'the median goes from %s to %s' % (dc(med), dc(med2))]]),
                 ('Without calculating another standard deviation, explain what happens to the standard deviation when a and b are added.', [['B1', 'both are less than one standard deviation (%s) from the mean, so the standard deviation gets smaller' % n3(sd)]])]
        out.append(m6('Here are %s.\n%s' % (ctx, ', '.join(map(str, data))), parts, 'To keep the mean, the two new values have to balance around it. "Close to the mean" is not enough for part (d): say that both are less than one standard deviation away.'))
    return out

m7 = F.kind(CEN, CMB, 'ps_mean_combine_sd', 1790, 'Spec 2.3 (combining two standard deviations; layout of Oct 2020 Paper 31 Q3)')
@F.fam
def f_m7():
    out = []
    for ctx, unit, na, ma, sa, nb, mb, sb, d, ch in [('the masses, in kg, of parcels', 'kg', 20, 6.5, 1.2, 30, 8, 1.5, .2, 'It is found that the scales were wrong, and 0.2 kg must be added to every mass.'), ('the heights, in cm, of plants', 'cm', 40, 32, 5, 60, 27, 4, 3, 'Each height was measured from the top of the pot, and 3 cm must be added to every one.'), ('the times, in minutes, for a journey', 'minutes', 15, 48, 6, 10, 55, 9, -2, 'It is found that 2 minutes must be taken off every time.'),
            ('the marks in a test', 'marks', 25, 64, 11, 35, 58, 13, 4, 'Every student is given 4 extra marks, because one question had a mistake in it.'), ('the lengths, in cm, of fish', 'cm', 50, 24, 3.5, 30, 28, 4.5, .5, 'The ruler was worn, and 0.5 cm must be added to every length.')]:
        N = na + nb; m = (na * ma + nb * mb) / N; Sa, Sb = na * (sa * sa + ma * ma), nb * (sb * sb + mb * mb); s = math.sqrt((Sa + Sb) / N - m * m); near(s * s, (na * sa ** 2 + nb * sb ** 2) / N + na * nb * (ma - mb) ** 2 / N ** 2)
        Q = 'Two groups of data are collected on %s.\nGroup | Number | Mean | Standard deviation\nA | %d | %s | %s\nB | %d | %s | %s' % (ctx, na, g_(ma), g_(sa), nb, g_(mb), g_(sb))
        parts = [('Find the mean of the two groups combined.', [['M1', '(%d × %s + %d × %s) ÷ %d' % (na, g_(ma), nb, g_(mb), N)], ['A1', ex_(m)]]),
                 ('Find the standard deviation of the two groups combined.', [['M1', 'group A: Σx^2 = %d(%s^2 + %s^2) = %s' % (na, g_(sa), g_(ma), num2(Sa))], ['A1', 'group B: Σx^2 = %s' % num2(Sb)], ['M1', '√((%s + %s)/%d - %s^2)' % (num2(Sa), num2(Sb), N, ex_(m).replace('awrt ', ''))], ['A1', 'awrt %s %s' % (n3(s), unit)]]),
                 ('%s\nState the effect of this on the combined mean and on the combined standard deviation.' % ch, [['B1', 'the mean goes %s by %s' % ('up' if d > 0 else 'down', g_(abs(d)))], ['B1', 'the standard deviation does not change']])]
        out.append(m7(Q, parts, 'Go back to Σx^2 for each group, because those can be added. The combined standard deviation is not the average of the two, since the groups have different means.'))
    return out

# ================================================================ 2.2.3 Outliers and cleaning
IDO, CLN = 'Identifying outliers', 'Cleaning data'
o1 = F.kind(OUT, IDO, 'ps_out_mean_sd', 1600, 'Oct 2020 Paper 31 Q3')
@F.fam
def f_o1():
    out = []
    for ctx, n, m, s, k, hi, lo, w in [('the daily mean wind speed, in knots, on 40 days', 40, 8.6, 3.1, 2, (14.4, 15.9), 2.9, 'a storm'), ('the time, in minutes, of 50 train journeys', 50, 64, 4.5, 3, (71, 79), 55, 'a signal failure'), ('the mass, in grams, of 30 tomatoes', 30, 92, 11, 2, (110, 118), 73, 'one plant having more light'), ('the number of customers in a shop on 60 days', 60, 145, 22, 3, (205, 230), 96, 'a sale'), ('the length, in cm, of 25 newborn babies', 25, 50.4, 2.2, 2, (54.1, 55.3), 46.5, 'a baby born late')]:
        up, dn = m + k * s, m - k * s; assert hi[0] < up < hi[1] and dn < lo
        Q = 'A student records %s.\nThe mean is %s and the standard deviation is %s\nThe two largest values are %s and %s, and the smallest value is %s\nAn outlier is defined as any value more than %d standard deviations from the mean.' % (ctx, g_(m), g_(s), g_(hi[0]), g_(hi[1]), g_(lo), k)
        parts = [('Show that there is exactly one outlier.', [['M1', '%s + %d × %s = %s and %s - %d × %s = %s' % (g_(m), k, g_(s), g_(up), g_(m), k, g_(s), g_(dn))], ['A1*', '%s > %s, but %s < %s and %s > %s, so only %s is an outlier' % (g_(hi[1]), g_(up), g_(hi[0]), g_(up), g_(lo), g_(dn), g_(hi[1]))]]),
                 ('The outlier is removed. Find the mean of the values that are left.', [['M1', '(%d × %s - %s) ÷ %d' % (n, g_(m), g_(hi[1]), n - 1)], ['A1', 'awrt %s' % n3((n * m - hi[1]) / (n - 1))]]),
                 ('State the effect of removing it on the standard deviation.', [['B1', 'the standard deviation gets smaller, because the value furthest from the mean has gone']]),
                 ('Give one reason for keeping this outlier in the data.', [['B1', 'it may be a true value, for example one caused by %s, and not a mistake' % w]])]
        out.append(o1(Q, parts, 'Work out both limits and compare every named value with them. "Removing it" means taking it off the total and dividing by one fewer.'))
    return out

o2 = F.kind(OUT, IDO, 'ps_out_quartiles', 1620, 'June 2019 Paper 31 Q2')
@F.fam
def f_o2():
    out = []
    for ctx, d in [('the numbers of goals scored by 11 teams in a season', (31, 38, 42, 44, 47, 49, 52, 55, 58, 61, 90)), ('the times, in seconds, taken by 11 people to finish a task', (12, 34, 37, 39, 40, 42, 45, 46, 48, 51, 55)), ('the rainfall, in mm, on 11 wet days', (0.8, 1.2, 1.9, 2.3, 2.6, 3.1, 3.5, 4.2, 4.9, 5.6, 14.8)), ('the ages, in years, of 11 people on a coach trip', (22, 57, 60, 61, 63, 65, 66, 68, 70, 71, 74)), ('the prices, in pounds, of 11 pairs of shoes', (28, 32, 35, 38, 40, 45, 48, 52, 55, 60, 120))]:
        q1, q2, q3 = d[2], d[5], d[8]; iq = q3 - q1; up, lo = q3 + 1.5 * iq, q1 - 1.5 * iq; o = [v for v in d if v > up or v < lo]; assert len(o) == 1; rest = [v for v in d if v not in o]
        Q = 'Here are %s.\n%s\nAn outlier is any value more than 1.5 × interquartile range above the upper quartile or more than 1.5 × interquartile range below the lower quartile.' % (ctx, ', '.join(map(g_, d)))
        parts = [('Find the median and the interquartile range.', [['B1', 'median = %s' % g_(q2)], ['M1', 'quartiles are the 3rd and 9th values: %s and %s' % (g_(q1), g_(q3))], ['A1', 'interquartile range = %s' % g_(iq)]]),
                 ('Show that there is one outlier.', [['M1', '%s + 1.5 × %s = %s and %s - 1.5 × %s = %s' % (g_(q3), g_(iq), g_(up), g_(q1), g_(iq), g_(lo))], ['A1*', 'only %s is outside these limits' % g_(o[0])]]),
                 ('A box plot of the data is drawn, with the outlier marked by a cross.\nWrite down the two values where the whiskers end.', [['B1', '%s and %s, the most extreme values that are not outliers' % (g_(rest[0]), g_(rest[-1]))]]),
                 ('State, giving a reason, whether the mean or the median is the better average for this data.', [['B1', 'the median, because the mean is affected by the outlier']])]
        out.append(o2(Q, parts, 'The whisker stops at the last value that is not an outlier. It does not go to the limit, and it does not go to the cross.'))
    return out

o3 = F.kind(OUT, CLN, 'ps_clean_trace', 1580, 'June 2025 Paper 31 Q4')
@F.fam
def f_o3():
    out = []
    for vals, who in [(['0.4', 'tr', '1.2', '0', '3.8', 'missing', 'tr', '6.6'], 'Hugo'), (['tr', '2.4', '0', '0.6', 'tr', '9.8', '1.4', 'missing'], 'Ines'), (['5.2', '0', 'tr', '0.8', 'missing', '2.2', 'tr', '12.4'], 'Kai'), (['0', 'tr', 'tr', '7.6', '3.2', '0.2', 'missing', '1.6'], 'Lena'), (['1.8', 'missing', '0.4', 'tr', '4.6', '0', '10.2', 'tr'], 'Milo')]:
        nums = [float(v) for v in vals if v not in ('tr', 'missing')]; k = sum(v != 'missing' for v in vals); s0 = sum(nums); nt = vals.count('tr')
        Q = '%s has a random sample of values of daily total rainfall, in mm, recorded in the same way as in the large data set.\n%s\nThe entry "missing" means that the reading is not available.' % (who, ',  '.join(vals))
        parts = [('State what tr stands for, and the amount of rainfall that it represents.', [['B1', 'trace: less than 0.05 mm of rain']]),
                 ('Describe how the data should be cleaned, giving a reason for what is done with each of the entries that is not a number.', [['B1', 'replace tr by 0 (or a small value such as 0.025), because there was almost no rain'], ['B1', 'leave out the missing entry, because there is no reading for that day']]),
                 ('Calculate the mean of the cleaned data.', [['M1', '%s ÷ %d' % (num2(s0), k)], ['A1', 'awrt %s mm (or awrt %s mm if tr is taken as 0.025)' % (n3(s0 / k), n3((s0 + nt * .025) / k))]]),
                 ('%s\'s friend leaves out the tr entries as well as the missing entry.\nState whether this makes the mean too large or too small, giving a reason.' % who, [['B1', 'too large, because days with almost no rain have been left out (it gives %s mm)' % n3(s0 / len(nums))]])]
        out.append(o3(Q, parts, 'tr is a reading, so it still counts as a day. A missing entry is not a reading, so it does not. That is the difference between dividing by %d and by %d.' % (k, len(nums))))
    return out

o4 = F.kind(OUT, IDO, 'ps_out_box_normal', 1750, 'June 2019 Paper 31 Q2')
@F.fam
def f_o4():
    out = []
    for ctx, unit, n, q1, q2, q3, lows, highs, a, b, st, mean, sd in [('the daily mean temperature, x °C, on 60 days', '°C', 60, 11.5, 13, 15.5, (3.5, 5.2, 7), (20, 21, 22.5), 0, 25, 5, 13.2, 3.1), ('the time, x minutes, for 80 journeys', 'minutes', 80, 26, 29, 32, (14, 18, 20), (38, 40, 43), 10, 50, 10, 29.1, 4.7), ('the mass, x kg, of 50 sheep', 'kg', 50, 62, 66, 72, (44, 50, 53), (84, 90, 91), 40, 100, 10, 66.9, 8.2),
            ('the mark, x, of 100 students in a test', 'marks', 100, 48, 55, 60, (22, 28, 35), (74, 76, 81), 20, 90, 10, 54.1, 10.3), ('the height, x cm, of 40 plants', 'cm', 40, 24, 28, 30, (12, 16, 17), (35, 38, 41), 10, 45, 5, 27.3, 5.2)]:
        iq = q3 - q1; up, lo = q3 + 1.5 * iq, q1 - 1.5 * iq; ol = [v for v in lows if v < lo]; oh = [v for v in highs if v > up]; wl = min(v for v in lows if v >= lo); wh = max(v for v in highs if v <= up); assert ol and oh or ol or oh; sxx = n * sd * sd; pr = N_gt(up, mean, sd)
        Q = 'A partly completed box plot is drawn to summarise %s.\nThe three smallest values are %s, %s and %s and the three largest values are %s, %s and %s\nAn outlier is defined as a value more than 1.5 × IQR below Q_1 or more than 1.5 × IQR above Q_3' % (ctx, *map(g_, lows), *map(g_, highs))
        parts = [('Complete the box plot, showing clearly any outliers.', [['M1', 'limits: %s - 1.5 × %s = %s and %s + 1.5 × %s = %s' % (g_(q1), g_(iq), g_(lo), g_(q3), g_(iq), g_(up))], ['A1', 'outliers: %s' % ', '.join(map(g_, ol + oh))], ['A1', 'whiskers end at %s and %s, with each outlier marked by a cross' % (g_(wl), g_(wh))]]),
                 ('The mean is %s and S_(xx) = %s\nShow that the standard deviation is %s to 3 significant figures.' % (g_(mean), num2(sxx), n3(sd)), [['B1*', '√(%s/%d) = %s' % (num2(sxx), n, n3(sd))]]),
                 ('A normal distribution with this mean and standard deviation is used as a model for x.\nFind how many of the %d values the model would expect to be above %s' % (n, g_(up)), [['M1', 'P(X > %s) = %s' % (g_(up), d4(pr))], ['A1', '%d × %s = awrt %s' % (n, d4(pr), n2(n * pr))]])]
        out.append(o4(Q, parts, 'Find both limits first, then sort each named value into "outlier" or "not". The whisker goes to the last one that is not an outlier.', diagram=boxplot(0, q1, q2, q3, 0, a, b, st, 'x (%s)' % unit, box_only=True)))
    return out

o5 = F.kind(OUT, CLN, 'ps_clean_sums', 1730, 'June 2023 Paper 31 Q3')
@F.fam
def f_o5():
    out = []
    for ctx, n, mean, sd, bad, right, why in [('the daily mean wind speed, x knots, for 30 days', 30, 9.2, 3.4, 71, 17, 'a daily mean of 71 knots is far above any normal value'), ('the mass, x grams, of 40 oranges', 40, 188, 21, 1175, 175, 'an orange cannot have a mass of more than 1 kg'), ('the age, x years, of 25 patients', 25, 46, 14, 193, 39, 'nobody is 193 years old'), ('the time, x minutes, for 50 deliveries', 50, 27, 6, 245, 24.5, '245 minutes is about ten times the usual time, so the decimal point is probably missing'), ('the daily maximum temperature, x °C, for 20 days in the UK', 20, 18.6, 3.2, 61, 16, 'it is never 61 °C in the UK')]:
        S2, Q2 = round(n * mean, 1), round(n * (sd ** 2 + mean ** 2)); S_, Q0 = S2 - right + bad, Q2 - right ** 2 + bad ** 2; m2_ = S2 / n; s2 = math.sqrt(Q2 / n - m2_ ** 2)
        Q = 'A student records %s.\nThe data is summarised by\nΣx = %s     Σx^2 = %s\nThe student notices that one of the values has been entered as %s' % (ctx, num2(S_), num2(Q0), g_(bad))
        parts = [('Give a reason why this value is likely to be an error.', [['B1', why]]),
                 ('The value should have been %s\nFind the correct mean and the correct standard deviation.' % g_(right), [['M1', 'Σx = %s - %s + %s = %s' % (num2(S_), g_(bad), g_(right), num2(S2))], ['A1', 'mean = %s' % ex_(m2_)], ['M1', 'Σx^2 = %s - %s^2 + %s^2 = %s' % (num2(Q0), g_(bad), g_(right), num2(Q2))], ['A1', 'sd = awrt %s' % n3(s2)]]),
                 ('State, giving a reason, whether it would have been better to leave the value out than to correct it.', [['B1', 'no: if the true value is known it should be used, so that none of the sample is lost']])]
        out.append(o5(Q, parts, 'Correct both sums, not just the first. In Σx^2 you take away the square of the wrong value and add the square of the right one.'))
    return out

o6 = F.kind(OUT, CLN, 'ps_clean_missing', 1710, 'June 2023 Paper 31 Q3')
@F.fam
def f_o6():
    out = []
    for nm, ntr, sx, sxx, na, n in [('Leeming', 6, 38.4, 212.6, 2, 26), ('Hurn', 4, 45.2, 308.4, 1, 24), ('Camborne', 7, 62.6, 430.2, 3, 30), ('Leuchars', 5, 29.8, 141.4, 2, 22), ('Heathrow', 8, 38.6, 240.8, 1, 32)]:
        k = n - na; m = sx / k; s = math.sqrt(sxx / k - m * m); assert ntr * .025 / k < .01
        Q = 'Rosie has a random sample of %d days from the large data set for %s. She is investigating the daily total rainfall, x mm.\nIn her sample, %d of the entries are tr and %d %s missing.\nRosie replaces each tr by 0 and leaves out anything missing. For the entries that are left, she finds that\nΣx = %s     Σx^2 = %s' % (n, nm, ntr, na, 'is' if na == 1 else 'are', g_(sx), g_(sxx))
        parts = [('Explain why Rosie needed to clean the data before calculating.', [['B1', 'tr and a missing entry are not numbers, so they cannot be used in a calculation']]),
                 ('Calculate the mean and the standard deviation of the cleaned data.', [['B1', '%d values are left' % k], ['B1', 'mean = %s ÷ %d = awrt %s' % (g_(sx), k, n3(m))], ['M1', '√(%s/%d - %s^2)' % (g_(sxx), k, n3(m))], ['A1', 'sd = awrt %s' % n3(s)]]),
                 ('Rosie could have replaced each tr by 0.025\nWithout further calculation, state the effect that this would have on the mean, and how much it matters.', [['B1', 'the mean would be very slightly larger, and the change is too small to matter']]),
                 ('Rosie wants to use her mean to estimate the mean daily rainfall at %s for a whole year.\nUsing your knowledge of the large data set, explain why this may not be suitable.' % nm, [['B1', 'the large data set only covers May to October, so the winter months are left out']])]
        out.append(o6(Q, parts, 'Decide first how many values are left, because that is what you divide by. The large data set only has May to October, and that fact comes up almost every year.'))
    return out

o7 = F.kind(OUT, CLN, 'ps_clean_decide', 1600, 'Spec 2.4 (missing data and errors; wording of June 2023 Paper 31 Q3)')
@F.fam
def f_o7():
    out = []
    for ctx, vals, i, corr, why in [('the ages, in years, of 9 people who used a library', ['34', '27', '-41', '52', 'missing', '38', '61', '29', '45'], 2, 41, 'an age cannot be negative'), ('the heights, in cm, of 9 adults', ['172', '165', '1.81', '178', '169', 'missing', '183', '174', '160'], 2, 181, 'it has been entered in metres, not cm'), ('the scores, out of 20, of 9 students', ['14', '17', '11', '71', '19', '8', 'missing', '15', '12'], 3, 17, 'the score cannot be more than 20'), ('the cloud cover, in oktas, on 9 days', ['7', '5', '8', '6', '70', '3', '7', 'missing', '4'], 4, 7, 'oktas only go from 0 to 8'), ('the times, in minutes, that 9 runners took for 5 km', ['24', '31', '27', '2.8', '35', '26', '29', '33', 'missing'], 3, 28, 'nobody can run 5 km in 2.8 minutes')]:
        ok = [corr if j == i else float(v) for j, v in enumerate(vals) if v != 'missing']; m = sum(ok) / 8; sd = math.sqrt(sum(v * v for v in ok) / 8 - m * m); z = sorted(ok)
        parts = [('Identify the value that must be an error, giving a reason.', [['B1', '%s: %s' % (vals[i], why)]]),
                 ('The value is corrected to %d and the missing entry is left out.\nFind the mean and the standard deviation of the 8 values.' % corr, [['B1', 'mean = %s' % ex_(m)], ['M1', '√(%s/8 - %s^2), or a calculator' % (num2(sum(v * v for v in ok)), ex_(m).replace('awrt ', ''))], ['A1', 'sd = awrt %s' % n3(sd)]]),
                 ('Find the median of the 8 values.', [['B1', g_((z[3] + z[4]) / 2)]]),
                 ('Suggest one problem with replacing the missing entry by 0', [['B1', 'the true value is not known, and 0 would be far from the others, so it would make the mean too small and the standard deviation too large']])]
        out.append(o7('Here are %s.\n%s' % (ctx, ',  '.join(vals)), parts, 'Cleaning means correcting what is clearly a slip, leaving out what cannot be known, and never inventing a value.'))
    return out

# ================================================================ 2.1.0 Sampling
MET, CNS = 'Sampling methods', 'Census and sample'
s1 = F.kind(SAM, MET, 'ps_samp_systematic', 1570, 'June 2025 Paper 31 Q4')
@F.fam
def f_s1():
    out = []
    for who, th, lst, N, n, bias in [('A head teacher', 'students', 'alphabetical order', 1260, 60, 'students next to each other in the list are often from one family, so they can never both be chosen'), ('A factory manager', 'items', 'the order in which they were made', 960, 40, 'if the machine makes a faulty item at regular intervals, the sample could miss all of them or contain too many'), ('A librarian', 'books', 'the order on the shelves', 5400, 90, 'shelves may be arranged in a regular way that matches the interval'), ('A scientist', 'days in the UK part of the large data set for one year and one station', 'date order', 184, 23, 'the interval could match a regular pattern in the weather'), ('A gym owner', 'members', 'the order in which they joined', 800, 32, 'the interval could match a pattern in the list, such as pairs of friends who joined together')]:
        k = N // n; assert k * n == N; th2 = 'days' if 'days' in th else th
        Q = '%s wants a systematic sample of %d from a list of all %d %s, which are in %s.' % (who, n, N, th, lst)
        parts = [('Describe how this sample can be taken.', [['B1', 'number the %s from 1 to %d and use a random number to pick a start between 1 and %d' % (th2, N, k)], ['B1', 'then take every %dth one' % k if k not in (2, 3) else '']]),
                 ('Give one advantage of a systematic sample over a simple random sample.', [['B1', 'it is quicker or easier to carry out with a long list']]),
                 ('Give one possible disadvantage of a systematic sample in this situation.', [['B1', 'for example, ' + bias]])]
        out.append(s1(Q, parts, 'The interval is %d ÷ %d = %d. Marks are lost for leaving out the random start.' % (N, n, k)))
    return out

s2 = F.kind(SAM, MET, 'ps_samp_stratified', 1580, 'Spec 1.1 (stratified sampling; wording of June 2018 Paper 3 Q4)')
@F.fam
def f_s2():
    out = []
    for ctx, gs, ns, n, why in [('A school has students in three year groups.', ('Year 11', 'Year 12', 'Year 13'), (240, 180, 140), 56, 'students in different years may have different opinions'), ('A company has workers at three sites.', ('North', 'South', 'West'), (315, 225, 90), 42, 'working conditions may be different at each site'), ('A club has three kinds of member.', ('Adult', 'Junior', 'Senior'), (420, 200, 180), 40, 'the age groups may use the club differently'), ('A farm has three breeds of sheep.', ('Breed A', 'Breed B', 'Breed C'), (144, 96, 60), 25, 'the breeds may have different masses'), ('A hospital has staff in three groups.', ('Doctors', 'Nurses', 'Others'), (160, 440, 200), 60, 'each group may work different hours')]:
        N = sum(ns); ex = [R_(v * n, N) for v in ns]; assert all(e.q == 1 for e in ex), ex
        Q = '%s\nGroup | %s\nNumber | %s\nA stratified sample of %d is to be taken.' % (ctx, ' | '.join(gs), ' | '.join(map(str, ns)), n)
        parts = [('Find the number in the sample from each group.', [['M1', '%d/%d × %d' % (ns[0], N, n)], ['A1', '%s' % ', '.join('%s: %d' % z for z in zip(gs, ex))]]),
                 ('Describe how those from the group "%s" should be chosen.' % gs[0], [['B1', 'number them from 1 to %d' % ns[0]], ['B1', 'use random numbers to choose %d different ones' % ex[0]]]),
                 ('Give a reason, in context, for using a stratified sample here.', [['B1', 'it represents each group in proportion, which matters because %s' % why]])]
        out.append(s2(Q, parts, 'Each group gets the same fraction, %s. Inside a group the choice still has to be random, which is what makes it different from a quota sample.' % fr(R_(n, N))))
    return out

s3 = F.kind(SAM, CNS, 'ps_samp_census', 1560, 'June 2018 Paper 3 Q4')
@F.fam
def f_s3():
    out = []
    for ctx, pop, adv, dis, fram in [('A company makes 4000 light bulbs a day and wants to know how long they last.', 'all of the light bulbs made that day', 'it would give a completely accurate result', 'every bulb would have to be tested until it stopped working, so there would be none left to sell', 'a numbered list of all the bulbs made that day'), ('A council wants to know what the 23 000 adults in a town think of a new road.', 'all 23 000 adults in the town', 'every opinion would be included, so there would be no bias', 'it would take a long time and cost a lot to ask 23 000 people', 'the list of voters in the town'), ('A bakery makes 600 cakes a day and wants to know what they taste like.', 'all 600 cakes made that day', 'every cake would be checked', 'the cakes are eaten in the test, so there would be none left to sell', 'a numbered list of the cakes made that day'),
            ('A school wants to know how its 1400 students travel to school.', 'all 1400 students at the school', 'the results would be accurate, because every student is included', 'it would take a long time to collect and check 1400 answers', 'the school register'), ('A company wants to know what its 8500 customers think of its new website.', 'all 8500 customers of the company', 'every opinion would be included, so there would be no bias', 'it would take a long time to ask 8500 customers, and some would never reply', 'the company\'s list of customer accounts')]:
        parts = [('State what is meant by a census.', [['B1', 'a census measures or asks every member of the population']]), ('Describe the population in this situation.', [['B1', pop]]),
                 ('Give one advantage and one disadvantage of using a census here.', [['B1', 'advantage: ' + adv], ['B1', 'disadvantage: ' + dis]]), ('Suggest a sampling frame that could be used to take a sample instead.', [['B1', fram]])]
        out.append(s3(ctx, parts, 'Answer in context, with the thing being tested or the people being asked. A sampling frame is a list of the whole population.'))
    return out

s4_ = F.kind(SAM, MET, 'ps_samp_opportunity', 1570, 'June 2018 Paper 3 Q4')
@F.fam
def f_s4():
    out = []
    for ctx, a1_, quota, better in [('Bella wants to find out how much time adults in her city spend on exercise. She asks the first 50 adults who come out of a gym one evening.', 'people at a gym are likely to exercise more than most adults', 'decide how many men and women in each age group to ask, then ask people until each group is full', 'ask people in many different places and at different times'), ('Dan wants to know what customers think of a supermarket. He asks the first 40 customers who arrive on a Monday morning.', 'people who shop on a Monday morning may be older or not at work, so they do not represent all customers', 'decide how many customers of each age and sex to ask, then ask people until each group is full', 'ask on different days and at different times'), ('Carys wants to know how many books teenagers read. She asks 30 of her friends.', 'friends often have the same interests, so they may not represent all teenagers', 'decide how many boys and girls of each age to ask, then ask people until each group is full', 'choose at random from the registers of several schools'),
            ('Jay wants to know the mean mass of the fish in a lake. He uses the first 20 fish that are caught with one net near the shore.', 'fish near the shore, or fish that cannot get through the net, may be bigger or smaller than the rest', 'decide how many fish of each type to catch, then catch fish until each group is full', 'use nets with different holes in several parts of the lake'), ('Priya wants to know how people travel to a festival. She asks the first 60 people who get off a bus at the gate.', 'everyone she asks has come by bus, so other ways of travelling are left out', 'decide how many people to ask at each entrance, then ask people until each number is reached', 'ask people inside the festival, chosen at random by ticket number')]:
        parts = [('Write down the name of this sampling method.', [['B1', 'opportunity (or convenience) sampling']]), ('Give a reason why this sample may be biased.', [['B1', a1_]]), ('Describe how a quota sample could be taken instead.', [['B1', quota]]),
                 ('State one disadvantage of a quota sample.', [['B1', 'it is not random, so it can still be biased']]), ('Suggest one other way to improve the sample.', [['B1', better]])]
        out.append(s4_(ctx, parts, 'Opportunity means taking whoever is there. Quota sets numbers for each group first, but the people are still not chosen at random.'))
    return out

s5 = F.kind(SAM, CNS, 'ps_samp_lds', 1590, 'Oct 2020 Paper 31 Q2 and June 2025 Paper 31 Q4 (large data set)')
@F.fam
def f_s5():
    out = []
    for who, v, pop, how, meth, n, use, ans in [('Finn', 'the daily mean temperature at Heathrow', 'the 184 days from May to October 2015', 'He numbers the days and uses random numbers to choose 30 of them.', 'simple random', 30, 'the mean temperature at Heathrow for the whole of 2015', 'the large data set only covers May to October, so the winter months are left out and the estimate would be too high'), ('Gwen', 'the daily total sunshine at Leuchars', 'the 31 days of July 1987', 'She uses the first 10 days of the month.', 'opportunity (or convenience)', 10, 'the mean daily sunshine at Leuchars for that summer', '10 days in a row may all have had the same weather, so they do not represent the summer'),
            ('Harry', 'the daily mean pressure at Perth', 'the 184 days from May to October 2015', 'He picks a random day from the first 8 and then uses every 8th day.', 'systematic', 23, 'the mean pressure in Australia for those months', 'one place cannot represent a whole country'), ('Isha', 'the daily mean wind speed at Camborne', 'the 184 days from May to October 1987', 'She numbers the days and uses random numbers to choose 40 of them.', 'simple random', 40, 'the mean wind speed in the UK for those months', 'Camborne is near the coast, where it is usually windier, so it does not represent the whole of the UK'), ('Jack', 'the daily total rainfall at Hurn', 'the 30 days of June 2015', 'He picks a random day from the first 3 and then uses every 3rd day.', 'systematic', 10, 'the mean daily rainfall at Hurn for the whole of 2015', 'one month in summer does not represent the whole year')]:
        Q = '%s uses the large data set to investigate %s.\nThe sample is taken from %s.\n%s' % (who, v, pop, how)
        parts = [('Name the sampling method that has been used.', [['B1', meth + ' sampling']]), ('State the population from which the sample was taken.', [['B1', '%s, at the station named' % pop]]),
                 ('%s wants to use the sample to estimate %s.\nExplain why this may not be suitable.' % (who, use), [['B1', ans]]),
                 ('State one variable that is recorded for UK stations in the large data set but not for overseas stations.', [['B1', 'for example sunshine, cloud cover, humidity, visibility or maximum gust']])]
        out.append(s5(Q, parts, 'Know the large data set: five UK stations and three overseas, 1987 and 2015, May to October only.'))
    return out
