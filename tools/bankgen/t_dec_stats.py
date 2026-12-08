"""Short normal distribution questions (2.4.1) for the December 2026 assessment: 2 to 5 marks each, rated in RATE."""
from core import *
from scipy import stats as ss
R = lambda rng, a, b, ex=(): rng.choice([v for v in range(a, b + 1) if v not in ex])
def p4(v): return dp(v, 4)
def s3(v): return num(v, 3)
T9 = '2.4.1 Normal distribution'
RATE = {}
def rated(r):
    def wrap(f):
        f._r = r; return f
    return wrap

@rated(1350)
def norm_symmetry(rng):
    mu = R(rng, 20, 200); a = R(rng, 2, 15); p = rng.choice([0.1, 0.15, 0.2, 0.25, 0.3, 0.05])
    return Q(T9, 'Finding probabilities', 'standard', 'The random variable X ~ N(%d, sigma^2). Given that P(X < %d) = %g, find\n(i) P(X > %d)\n(ii) P(%d < X < %d)' % (mu, mu - a, p, mu + a, mu - a, mu + a),
             scheme=[['B1', '(i) %g, by symmetry about %d' % (p, mu)], ['M1', '(ii) 1 - 2 x %g' % p], ['A1', '%g' % round(1 - 2 * p, 4)]], expl='The normal curve is symmetrical about the mean.')

@rated(1550)
def norm_find_mu(rng):
    sd = R(rng, 2, 15); mu = R(rng, 30, 300); a = mu + R(rng, -2 * sd, 2 * sd, (0,))
    p = round(float(ss.norm.cdf(a, mu, sd)), 4)
    z = float(ss.norm.ppf(p)); mu_f = a - z * sd
    ctx = rng.choice(['The masses, in grams, of bags of sugar', 'The lengths, in mm, of bolts', 'The times, in seconds, taken to run a race', 'The heights, in cm, of plants'])
    return Q(T9, 'Finding the mean or standard deviation', 'standard', '%s are normally distributed with standard deviation %d. Given that %g%% are less than %d, find the mean.' % (ctx, sd, round(p * 100, 2), a),
             scheme=[['M1', 'z = %s' % dp(z, 4)], ['M1', '(%d - mu)/%d = %s' % (a, sd, dp(z, 4))], ['A1', 'mu = %s' % s3(mu_f)]])

@rated(1650)
def norm_sym_sd(rng):
    mu = R(rng, 40, 400); a = R(rng, 3, 30); p = rng.choice([0.6, 0.7, 0.8, 0.9, 0.95, 0.5])
    z = float(ss.norm.ppf((1 + p) / 2)); sd = a / z
    return Q(T9, 'Finding the mean or standard deviation', 'hard', 'The random variable X ~ N(%d, sigma^2). Given that P(%d < X < %d) = %g, find the value of sigma.' % (mu, mu - a, mu + a, p),
             scheme=[['M1', 'P(X < %d) = %g by symmetry' % (mu + a, round((1 + p) / 2, 4))], ['M1', '%d/sigma = %s' % (a, dp(z, 4))], ['A1', 'sigma = %s' % s3(sd)]], expl='Split the middle probability evenly either side of the mean.')

@rated(1750)
def norm_conditional(rng):
    mu = R(rng, 50, 200); sd = R(rng, 3, 20); b = mu + R(rng, -sd, sd // 2); a = b + R(rng, 1, sd)
    pa = 1 - ss.norm.cdf(a, mu, sd); pb = 1 - ss.norm.cdf(b, mu, sd)
    return Q(T9, 'Finding probabilities', 'hard', 'The random variable X ~ N(%d, %d^2).\nFind P(X > %d | X > %d).' % (mu, sd, a, b),
             scheme=[['M1', 'P(X > %d)/P(X > %d)' % (a, b)], ['A1', '%s/%s' % (p4(pa), p4(pb))], ['A1', p4(pa / pb)]], expl='X > %d is inside X > %d, so the intersection is just X > %d.' % (a, b, a))

@rated(1700)
def norm_three(rng):
    mu = R(rng, 100, 500); sd = R(rng, 5, 30); a = mu + R(rng, -sd, sd, (0,))
    ctx = rng.choice([('The volumes of juice in bottles', 'ml', 'bottles', 'contains'), ('The masses of bags of flour', 'g', 'bags', 'has a mass of'), ('The masses of parcels', 'g', 'parcels', 'has a mass of')])
    p = 1 - ss.norm.cdf(a, mu, sd)
    return Q(T9, 'Finding probabilities', 'hard', '%s are normally distributed with mean %d %s and standard deviation %d %s. Three %s are chosen at random.\nFind the probability that exactly one of the three %s more than %d %s.' % (ctx[0], mu, ctx[1], sd, ctx[1], ctx[2], ctx[3], a, ctx[1]),
             scheme=[['M1', 'P(X > %d) = %s' % (a, p4(p))], ['M1', '3 x p x (1 - p)^2'], ['A1', p4(3 * p * (1 - p) ** 2)]])

TEMPLATES = [(norm_symmetry, 5), (norm_find_mu, 6), (norm_sym_sd, 6), (norm_conditional, 6), (norm_three, 5)]
def register(B):
    for f, c in TEMPLATES:
        got = B.run(f, c)
        if got < c: print('short', f.__name__, got, c)
for f, c in TEMPLATES:
    for lab in ('easy', 'standard', 'hard', 'exam'): RATE[f.__name__ + ':' + lab] = f._r
