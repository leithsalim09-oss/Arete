"""Paper 3 Statistics 5 (27 Dec 2026): more A* kinds for 2.3.1, 2.3.2 and 2.4.1, which had only three or four, so a second S paper
asked the same things again. See docs/paper3-guide.md."""
import math
from sympy import Rational as R_, sqrt
from fillkit import Fill, fr, near
from core import half_up
from p3kit import *

F = Fill(); RATE = F.RATE; register = F.register
CON, DIS, NOR = '2.3.1 Conditional probability', '2.3.2 Modelling with probability', '2.4.1 Normal distribution'
SE = 'with no errors seen'
c1 = lambda v: '' if v == 1 else str(v)

d1 = F.kind(DIS, 'Discrete distributions', 'pu_disc_largest', 1920, 'Spec 4.1 with 3.1 (the largest of several scores)')
@F.fam
def f_d1():
    out = []
    for n, l, k, lim in [(6, 5, 3, .99), (8, 6, 3, .95), (5, 4, 4, .99), (10, 7, 3, .9), (4, 3, 4, .95)]:
        near(sum(R_(2 * i - 1, n * n) for i in range(1, n + 1)), 1); p1 = 1 - R_((l - 1) ** 2, n * n); pk = R_(l ** k - (l - 1) ** k, n ** k); m = math.log(1 - lim) / math.log((n - 1) / n); M = math.floor(m) + 1; assert abs(m - round(m)) > .02 and 1 - ((n - 1) / n) ** M > lim > 1 - ((n - 1) / n) ** (M - 1)
        q = 'A fair spinner has %d equal sections, numbered 1 to %d\nThe spinner is spun twice. The random variable L represents the larger of the two scores, or the score itself if they are equal.' % (n, n)
        parts = [('Show that\nP(L = x) = (2x - 1)/%d\nfor x = 1, 2, ..., %d' % (n * n, n), [['M1', 'P(L ≤ x) = (x/%d)^2, as both scores must be at most x' % n], ['M1', 'P(L = x) = (x^2)/%d - ((x - 1)^2)/%d' % (n * n, n * n)], ['A1*', 'simplifies the numerator to 2x - 1, ' + SE]]),
                 ('Find P(L ≥ %d)' % l, [['M1', '1 - (%d/%d)^2' % (l - 1, n)], ['A1', fr(p1)]]),
                 ('The spinner is now spun %d times. Find the probability that the largest of the %d scores is %d' % (k, k, l), [['M1', '(%d/%d)^%d - (%d/%d)^%d' % (l, n, k, l - 1, n, k)], ['A1', '%s' % fr(pk)]]),
                 ('Find the least number of spins needed for the probability that at least one of the scores is %d to be more than %g' % (n, lim), [['M1', '1 - (%d/%d)^m > %g' % (n - 1, n, lim)], ['A1', 'm = %d' % M]])]
        out.append(d1(q, parts, 'The largest score is at most x only when every score is at most x. That probability is easy, so find it first and subtract.'))
    return out

d2 = F.kind(DIS, 'Discrete distributions', 'pu_disc_walk', 1945, 'Spec 4.1 with Pure 7.3 (a position after several moves, with an unknown probability)')
@F.fam
def f_d2():
    out = []
    for th, u, r in [('A counter', 'square', 2), ('A robot', 'metre', 3), ('A toy car', 'metre', 4), ('A frog', 'step', R_(3, 2)), ('A drone', 'metre', R_(1, 2))]:
        p = r / (1 + R_(r)); r4 = R_(r) ** 4; q_ = 1 - p; b = lambda k: math.comb(4, k) * p ** k * q_ ** (4 - k); near(sum(b(k) for k in range(5)), 1); assert b(4) == r4 * b(0); pos = b(3) + b(4); ans = b(4) / pos
        q = '%s starts at the origin of a number line. In each move it goes 1 %s in the positive direction with probability p, or 1 %s in the negative direction with probability 1 - p, independently of all the other moves, where 0 < p < 1\nThe random variable X represents its position after 4 moves.' % (th, u, u)
        parts = [('Write down the possible values of X.', [['B1', '-4, -2, 0, 2 and 4']]),
                 ('Show that P(X = 0) = 6p^2(1 - p)^2, and use calculus to find the greatest possible value of P(X = 0).', [['B1*', 'two moves each way, in any of 6 orders, ' + SE], ['M1', 'differentiates: 12p(1 - p)(1 - 2p) = 0'], ['A1', 'p = 1/2, as 0 < p < 1'], ['A1', '6 × 1/4 × 1/4 = 3/8']]),
                 ('Given instead that P(X = 4) = %s × P(X = -4), find the value of p.' % ('(%s)' % fr(r4) if r4.q > 1 else r4), [['M1', 'p^4 = %s(1 - p)^4, so p = %s(1 - p)' % (('(%s)' % fr(r4)) if r4.q > 1 else r4, ('(%s)' % fr(R_(r))) if R_(r).q > 1 else r)], ['A1', 'p = %s' % fr(p)]]),
                 ('For this value of p, find P(X = 4 | X > 0)', [['M1', '(p^4)/(p^4 + 4p^3(1 - p)) = p/(4 - 3p)'], ['A1', fr(ans)]])]
        near(float(p / (4 - 3 * p)), float(ans))
        out.append(d2(q, parts, 'Count how many of the four moves are positive. That number has a binomial distribution, and it fixes the position.'))
    return out

d3 = F.kind(DIS, 'Assumptions in models', 'pu_disc_match', 1935, 'Spec 4.1 with 3.3 (the first player to win two games)')
@F.fam
def f_d3():
    out = []
    for a, b, gm, w in [('Amir', 'Beth', 'chess', R_(3, 5)), ('Cara', 'Dev', 'table tennis', R_(2, 3)), ('Ella', 'Finn', 'tennis', R_(3, 4)), ('Gita', 'Hugo', 'pool', R_(7, 10)), ('Isla', 'Jude', 'darts', R_(4, 5))]:
        W = w ** 2 * (3 - 2 * w); q3 = 2 * w * (1 - w); near(w ** 2 + 2 * w * w * (1 - w), W); g3 = 2 * w * w * (1 - w) / W; g3b = 2 * (1 - w) / (3 - 2 * w); assert g3 == g3b
        q = '%s and %s play games of %s until one of them has won two games. That person wins the match. In a model, %s wins each game with probability p, independently of the other games, and no game is drawn.' % (a, b, gm, a)
        parts = [('Show that the probability that %s wins the match is p^2(3 - 2p)' % a, [['M1', 'wins in two games: p^2'], ['M1', 'wins in three games: 2p(1 - p) × p, as the last game must be a win'], ['A1*', 'adds and takes out the factor p^2, ' + SE]]),
                 ('Show that, given that %s wins the match, the probability that three games were played is\n(2 - 2p)/(3 - 2p)' % a, [['M1', '(2p^2(1 - p))/(p^2(3 - 2p))'], ['A1*', 'cancels p^2, ' + SE]]),
                 ('Given that p = %s, find the probability that\n(i) %s wins the match,\n(ii) the match has three games.' % (fr(w), a), [['B1', '(i) %s' % fr(W)], ['B1', '(ii) 2p(1 - p) = %s' % fr(q3)]]),
                 ('%s wins the first game of most matches, but often loses the second. State, with a reason, which assumption of the model may be wrong.' % a, [['B1', 'the games may not be independent, as the chance of winning the second game may depend on the result of the first']])]
        out.append(d3(q, parts, 'A match of three games has one loss, and the loss can only be in game one or game two. If you count three orders, one of them stops too early.'))
    return out

e1 = F.kind(CON, 'Tree diagrams', 'pu_cond_two_bags', 1930, 'Spec 3.2 (a counter moved between bags, with an unknown number)')
@F.fam
def f_e1():
    out = []
    for r, b, b2, n in [(3, 4, 2, 5), (2, 3, 4, 4), (5, 3, 3, 6), (1, 4, 2, 7), (4, 5, 5, 3)]:
        t = r + b; P = R_(r, t) * R_(n + 1, n + 1 + b2) + R_(b, t) * R_(n, n + 1 + b2); assert P == R_(t * n + r, t * (n + b2 + 1)); g = R_(r, t) * R_(n + 1, n + 1 + b2) / P
        q = 'Bag A contains %d red counter%s and %d blue counters. Bag B contains n red counters and %d blue counters.\nA counter is taken at random from bag A and put into bag B. A counter is then taken at random from bag B.' % (r, 's' if r > 1 else '', b, b2)
        parts = [('Show that the probability that the counter taken from bag B is red is\n(%dn + %d)/(%d(n + %d))' % (t, r, t, b2 + 1), [['B1', 'bag B then contains n + %d counters' % (b2 + 1)], ['M1', '%d/%d × (n + 1)/(n + %d) + %d/%d × n/(n + %d)' % (r, t, b2 + 1, b, t, b2 + 1)], ['A1*', 'adds the fractions, ' + SE]]),
                 ('Given that this probability is %s, find the value of n.' % fr(P), [['M1', '%d(%dn + %d) = %d(n + %d)' % (P.q, t, r, P.p * t, b2 + 1)], ['A1', 'n = %d' % n]]),
                 ('Given that the counter taken from bag B is red, find the probability that the counter taken from bag A was blue.', [['M1', '(%d/%d × %d/%d)/(%s)' % (b, t, n, n + b2 + 1, fr(P))], ['A1', fr(1 - g)]]),
                 ('Explain why the colours of the two counters are not independent.', [['B1', 'the probability that the counter from bag B is red depends on the colour of the first counter: %s after a red one and %s after a blue one' % (fr(R_(n + 1, n + b2 + 1)), fr(R_(n, n + b2 + 1)))]])]
        out.append(e1(q, parts, 'Draw the tree with n on the second set of branches. The number of counters in bag B goes up by one whatever colour is moved.'))
    return out

e2 = F.kind(CON, 'Conditional probability with Venn diagrams', 'pu_cond_indep_proof', 1935, 'Spec 3.1 and 3.2 (a proof about independent events, then used)')
@F.fam
def f_e2():
    out = []
    for k, p in [(2, R_(1, 4)), (3, R_(1, 5)), (2, R_(3, 10)), (4, R_(1, 10)), (3, R_(1, 4))]:
        u = p + k * p - k * p * p; g = (1 - p) * k * p / u; oth = R_(k + 1, k) - p; assert oth > 1 or k * oth > 1
        q = 'A and B are independent events.'
        parts = [("Use the fact that P(A' ∩ B) = P(B) - P(A ∩ B) to prove that A' and B are also independent.", [['M1', "P(A' ∩ B) = P(B) - P(A) × P(B)"], ['A1*', "= P(B)(1 - P(A)) = P(A') × P(B), so they are independent, " + SE]]),
                 ('Given that P(A) = p, P(B) = %dp and P(A ∪ B) = %s, find the value of p.' % (k, fr(u)), [['M1', 'p + %dp - %dp^2 = %s' % (k, k, fr(u))], ['A1', 'p = %s or p = %s' % (fr(p), fr(oth))], ['A1', 'p = %s, as P(B) cannot be more than 1' % fr(p)]]),
                 ("Find\n(i) P(B | A')\n(ii) P(B | A ∪ B)", [['B1', "(i) P(B) = %s, as A' and B are independent" % fr(k * p)], ['M1', '(ii) P(B) ÷ P(A ∪ B)'], ['A1', fr(k * p / u)]])]
        near(k * p * p + k * p * (1 - p), k * p)
        out.append(e2(q, parts, 'Independent means that you can multiply. In the last part, every outcome in B is also in A ∪ B, so the top of the fraction is simply P(B).'))
    return out

g1 = F.kind(NOR, 'Finding probabilities', 'pu_norm_two_machines', 1925, 'Spec 4.2 with 3.2 (two normal distributions and a conditional probability)')
@F.fam
def f_g1():
    out = []
    for th, u, pa, m1, s1, m2, s2, x in [('bolts', 'mm', 60, 50, .4, 50.3, .5, 50.8), ('tiles', 'g', 70, 400, 5, 404, 6, 410), ('cables', 'cm', 55, 120, 1.5, 121, 2, 123), ('candles', 'g', 65, 200, 4, 203, 5, 208), ('pipes', 'cm', 75, 300, 2, 302, 3, 304)]:
        a, b = N_gt(x, m1, s1), N_gt(x, m2, s2); P = pa / 100 * a + (1 - pa / 100) * b; g = (1 - pa / 100) * b / P; n = 10; z = 1 - (1 - P) ** n - n * P * (1 - P) ** (n - 1)
        P4 = round(P, 4); assert abs(1 - (1 - P4) ** n - n * P4 * (1 - P4) ** (n - 1) - z) < 5e-4 and abs(g - (1 - pa / 100) * round(b, 4) / P4) < 6e-4
        wh = 'mass' if u == 'g' else 'length'
        q = 'A factory has two machines that make %s. Machine A makes %d%% of them, and the %ses, in %s, are modelled by N(%s, %s^2). Machine B makes the rest, and the %ses, in %s, are modelled by N(%s, %s^2)\nA %s is too %s if its %s is more than %s %s.' % (th, pa, wh, u, g_(m1), g_(s1), wh, u, g_(m2), g_(s2), th[:-1], 'heavy' if u == 'g' else 'long', wh, g_(x), u)
        q = q.replace('lengthes', 'lengths'); hv = 'heavy' if u == 'g' else 'long'
        parts = [('Show that the probability that a randomly chosen %s is too %s is %s, to 4 decimal places.' % (th[:-1], hv, d4(P)), [['B1', 'machine A: awrt %s' % d4(a)], ['B1', 'machine B: awrt %s' % d4(b)], ['M1', '%g × %s + %g × %s' % (pa / 100, d4(a), 1 - pa / 100, d4(b))], ['A1*', '%s, ' % d4(P) + SE]]),
                 ('Given that a %s is too %s, find the probability that it was made by machine B.' % (th[:-1], hv), [['M1', '(%g × %s)/%s' % (1 - pa / 100, d4(b), d4(P))], ['A1', 'awrt %s' % n3(g)]]),
                 ('Find the probability that, in a random sample of %d of the %s, at least 2 are too %s.' % (n, th, hv), [['M1', 'uses B(%d, %s)' % (n, d4(P))], ['M1', '1 - P(X ≤ 1)'], ['A1', 'awrt %s' % n3(z)]])]
        out.append(g1(q, parts, 'There are two normal distributions, so there are two calculations. Join them with a tree diagram whose first branches are the machines.'))
    return out

g2 = F.kind(NOR, 'Finding the mean or standard deviation', 'pu_norm_mu_multiple', 1940, 'Spec 4.2 (a standard deviation that is a fraction of the mean)')
@F.fam
def f_g2():
    out = []
    for c, m, pk, x, px in [(3, R_(3, 2), .05, 20, .1), (4, R_(5, 4), .1, 45, .2), (5, R_(6, 5), .025, 60, .05), (2, R_(3, 2), .1, 12, .3), (4, R_(3, 2), .01, 30, .15)]:
        z1 = (float(m) - 1) * c; a = N_gt(z1, 0, 1); z = N_inv(1 - pk); k = 1 + z / c; zl = N_inv(px); mu = x / (1 + zl / c); near(N_lt(x, mu, mu / c), px); near(N_gt(k * mu, mu, mu / c), pk)
        q = 'The random variable X has the normal distribution N(μ, σ^2), where μ is positive and μ = %dσ' % c
        parts = [('Find P(X > %sμ)' % ('(%s)' % fr(m)), [['M1', 'P(Z > (%sμ - μ)/σ) = P(Z > %s)' % ('(%s)' % fr(m), g_(z1))], ['A1', 'awrt %s' % n3(a)]]),
                 ('Find, to 3 significant figures, the value of the constant k for which P(X > kμ) = %g' % pk, [['M1', '(kμ - μ)/σ = %s' % d4(z)], ['M1', '%d(k - 1) = %s' % (c, d4(z))], ['A1', 'k = %s' % n3(k)]]),
                 ('Given that P(X < %d) = %g, find the value of μ to 3 significant figures.' % (x, px), [['M1', '(%d - μ)/σ = %s' % (x, d4(zl))], ['M1', 'replaces σ by μ/%d and solves for μ' % c], ['A1', 'μ = %s' % n3(mu)]])]
        out.append(g2(q, parts, 'Standardise first and replace μ by %dσ. The σ cancels, so the first two answers do not need the value of either.' % c))
    return out
