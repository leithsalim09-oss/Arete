"""Maths mock bank: 1.4.5 Sequences in modelling (22 Dec 2026).
All three real 1.4.5 questions (2019 P1 Q11, 2020 Nov P1 Q5, 2021 Nov P1 Q5) are twinned in 1.4.4, so this topic is
spec 4.6 fill (docs/maths-spec-coverage.md): "use sequences and series in modelling", with the spec's examples of
saving schemes that grow by the same amount (arithmetic) or the same percentage (geometric), and series defined by a
formula or a relation. Layouts follow the real questions (short parts: a value, a total, a first time something
happens, a limitation):
- saving scheme, arithmetic: a month's payment, a total, the first month the total passes a target;
- two salary schemes, arithmetic against geometric: values, totals, the first year one passes the other;
- loan with interest then a fixed repayment: the recurrence, the closed form via a geometric series, the year it is paid;
- a dose or restocking relation u_(n + 1) = f u_n + D: terms, the closed form, the long-term level;
- a bouncing ball: heights, the distance to a given bounce, the total distance (sum to infinity), a limitation;
- an output given by A + B r^(n - 1): a term, a total, the long-term level.
Every answer is checked by stepping the model year by year (exact Fractions where the money is exact)."""
import math
from fractions import Fraction as Fr
from core import Q, text_key

T = '1.4.5 Sequences in modelling'
AR, GE, RE, BOTH = 'Arithmetic models', 'Geometric models', 'Recurrence models', 'Arithmetic and geometric models'
RATE = {}


def item(sub, rate, q, parts=None, expl='', source='', tpl=''):
    it = Q(T, sub, 'exam', q, parts=parts, expl=expl, source=source)
    it['tpl'] = tpl; it['_r'] = rate
    return it


def M(v):
    v = Fr(v)
    return str(v.numerator) if v.denominator == 1 else '%.2f' % float(v)


def money(v):
    """a float money value to the nearest penny"""
    return '%.2f' % v


def near_edge(v, dp, tol=0.03):
    w = abs(v) * 10 ** dp
    return abs(w - math.floor(w) - 0.5) < tol


def gs(v):
    return ('%g' % v)


def dec(v):
    """a Fraction as a terminating decimal, else a/b"""
    v = Fr(v)
    d = v.denominator
    while d % 2 == 0: d //= 2
    while d % 5 == 0: d //= 5
    return gs(float(v)) if d == 1 else '%d/%d' % (v.numerator, v.denominator)


def m2(v):
    """metres to 2 dp, or whole when exact"""
    return str(int(round(v))) if abs(v - round(v)) < 1e-9 else ('%.2f' % v).rstrip('0').rstrip('.')


# ---------------------------------------------------------------- arithmetic saving scheme
def f_save():
    out = []
    names = ['Ali', 'Beth', 'Chen', 'Dev', 'Ella', 'Femi', 'Grace', 'Hugo', 'Isla', 'Jay', 'Kemi', 'Leo']
    for i, (a, d, k, N, Tg) in enumerate([(20, 5, 12, 24, 3000), (50, 10, 10, 36, 8000), (15, 3, 20, 30, 2500), (40, 4, 15, 24, 2000),
                                           (25, 6, 18, 36, 5000), (100, 20, 8, 24, 7000), (30, 2.5, 12, 48, 4000), (60, 5, 9, 30, 4500),
                                           (10, 4, 25, 40, 3500), (80, 15, 6, 20, 6000), (35, 7, 14, 30, 6000), (45, 8, 11, 24, 4000)]):
        a, d = Fr(a), Fr(str(d))
        uk = a + (k - 1) * d
        SN = Fr(N, 2) * (2 * a + (N - 1) * d)
        # least n with S_n > Tg
        tot, n = Fr(0), 0
        while tot <= Tg:
            n += 1
            tot += a + (n - 1) * d
        # quadratic root, for the scheme line
        A_, B_, C_ = d / 2, a - d / 2, -Fr(Tg)
        root = (-float(B_) + math.sqrt(float(B_) ** 2 - 4 * float(A_) * float(C_))) / (2 * float(A_))
        if abs(root - round(root)) < 0.02: continue
        assert math.ceil(root) == n
        nm = names[i % len(names)]
        q_ = ('%s starts a savings plan. In month 1, %s saves £%s. Each month after that, %s saves £%s more than the month before, '
              'so the amounts saved form an arithmetic sequence.' % (nm, nm, M(a), nm, M(d)))
        parts = [('Find the amount %s saves in month %d.' % (nm, k), [['M1', 'uses a + (n - 1)d with n = %d' % k], ['A1', '£%s' % M(uk)]]),
                 ('Find the total %s saves in the first %d months.' % (nm, N), [['M1', 'uses (n/2)(2a + (n - 1)d) with n = %d' % N], ['A1', '£%s' % M(SN)]]),
                 ('Find the month in which the total saved first exceeds £%d.' % Tg,
                  [['M1', '(n/2)(%s + %s(n - 1)) > %d' % (dec(2 * a), dec(d), Tg)], ['dM1', 'forms and solves the quadratic %sn^2 + %sn - %d = 0 (or > 0)' % (dec(A_) if A_ != 1 else '', dec(B_), Tg)],
                   ['A1', 'n = %.2f...' % root], ['A1', 'month %d' % n]])]
        out.append(item(AR, 1620, q_, parts=parts, source='Spec 4.6 (arithmetic saving scheme; layout of 2020 Nov P1 Q5)', tpl='mks_seqm_save',
                        expl='a = %s and d = %s. Month %d: %s. Total for %d months: %s. The total first passes %d when n > %.3f, so month %d (check: after %d months the total is %s).' % (
                            M(a), M(d), k, M(uk), N, M(SN), Tg, root, n, n - 1, M(Fr(n - 1, 2) * (2 * a + (n - 2) * d)))))
    return out


# ---------------------------------------------------------------- arithmetic against geometric salaries
def f_compare():
    out = []
    for S1, d, S2, p, N in [(24000, 1000, 22000, 5, 10), (30000, 1200, 27000, 6, 10), (20000, 800, 18000, 5, 12), (26000, 1500, 25000, 4, 8),
                            (22000, 900, 21000, 4.5, 10), (28000, 1000, 24000, 7, 10), (18000, 600, 17000, 4, 12), (32000, 1500, 30000, 5.5, 10),
                            (25000, 1100, 23000, 5, 15), (21000, 700, 19500, 4, 10)]:
        r = 1 + p / 100
        a5 = S1 + 4 * d
        b5 = S2 * r ** 4
        SA = N / 2 * (2 * S1 + (N - 1) * d)
        SB = S2 * (r ** N - 1) / (r - 1)
        if near_edge(b5, 2) or near_edge(SB, 0, 0.05): continue
        n = 1
        while not (S2 * r ** (n - 1) > S1 + (n - 1) * d):
            n += 1
            if n > 60: break
        if n > 40 or n < 3: continue
        prev = (S1 + (n - 2) * d, S2 * r ** (n - 2))
        cur = (S1 + (n - 1) * d, S2 * r ** (n - 1))
        q_ = ('A company offers a new employee two salary schemes.\n'
              'Scheme A: £%d in year 1, rising by £%d each year.\n'
              'Scheme B: £%d in year 1, rising by %s%% each year.' % (S1, d, S2, gs(p)))
        parts = [('Find the salary in year 5 under each scheme.', [['B1', 'Scheme A: £%d' % a5], ['M1', '%d × %s^4' % (S2, gs(r))], ['A1', 'Scheme B: £%s' % money(b5)]]),
                 ('Find the total paid over the first %d years under each scheme, giving the Scheme B total to the nearest £.' % N,
                  [['M1', 'arithmetic sum (%d/2)(2 × %d + %d × %d)' % (N, S1, N - 1, d)], ['A1', 'Scheme A: £%d' % round(SA)],
                   ['M1', 'geometric sum %d(%s^%d - 1)/(%s - 1)' % (S2, gs(r), N, gs(r))], ['A1', 'Scheme B: £%d' % round(SB)]]),
                 ('Find the first year in which the salary under Scheme B is greater than the salary under Scheme A.',
                  [['M1', 'compares %d × %s^(n - 1) with %d + %d(n - 1) for values of n' % (S2, gs(r), S1, d)],
                   ['A1', 'year %d: A £%d, B £%s; year %d: A £%d, B £%s, so year %d' % (n - 1, prev[0], money(prev[1]), n, cur[0], money(cur[1]), n)]])]
        out.append(item(BOTH, 1720, q_, parts=parts, source='Spec 4.6 (arithmetic and geometric models of the same quantity; layout of 2020 Nov P1 Q5)', tpl='mks_seqm_compare',
                        expl='Scheme A is arithmetic (a = %d, d = %d); Scheme B is geometric (a = %d, r = %s). The geometric one starts lower but grows by a fixed percentage, so it overtakes in year %d.' % (S1, d, S2, gs(r), n)))
    return out


# ---------------------------------------------------------------- loan recurrence
def f_loan():
    out = []
    for L0, p, P in [(12000, 5, 1000), (8000, 4, 600), (15000, 5, 1200), (20000, 4, 1500), (10000, 2, 900), (6000, 5, 500),
                     (25000, 4, 2000), (9000, 2, 1000), (18000, 5, 1500), (14000, 4, 1200)]:
        R = Fr(100 + p, 100)
        K = Fr(P) / (R - 1)            # L_n = R^n (L0 - K) + K
        if K <= L0 or K.denominator != 1: continue
        A_ = Fr(L0) - K
        L1 = R * L0 - P
        L2 = R * L1 - P
        n = 0
        L = Fr(L0)
        while L > 0:
            n += 1
            L = R * L - P
        nreal = math.log(float(K / -A_)) / math.log(float(R))
        if abs(nreal - round(nreal)) < 0.02: continue
        assert math.ceil(nreal) == n
        # check closed form
        for m in range(1, 6):
            Lm = Fr(L0)
            for _ in range(m): Lm = R * Lm - P
            assert Lm == R ** m * A_ + K
        q_ = ('A loan of £%d is taken out. At the end of each year, interest of %d%% of the amount owed is added, and then a repayment of £%d is made.\n'
              'The amount owed at the end of year n is £L_n, so L_0 = %d.' % (L0, p, P, L0))
        parts = [('Show that L_2 = %s' % M(L2), [['M1', 'L_1 = %s × %d - %d = %s' % (gs(float(R)), L0, P, M(L1))], ['A1*', 'L_2 = %s × %s - %d = %s' % (gs(float(R)), M(L1), P, M(L2))]]),
                 ('Write down a recurrence relation for L_(n + 1) in terms of L_n.', [['B1', 'L_(n + 1) = %sL_n - %d' % (gs(float(R)), P)]]),
                 ('Show that L_n = %d - %d(%s)^n' % (K, -A_, gs(float(R))),
                  [['M1', 'L_n = %d(%s)^n - %d(1 + %s + %s^2 + ... + %s^(n - 1))' % (L0, gs(float(R)), P, gs(float(R)), gs(float(R)), gs(float(R)))],
                   ['M1', 'sums the geometric series: %d(%s^n - 1)/%s' % (P, gs(float(R)), gs(float(R - 1)))],
                   ['A1*', 'collects to %d - %d(%s)^n' % (K, -A_, gs(float(R)))]]),
                 ('Find the year in which the loan is paid off.',
                  [['M1', '%d - %d(%s)^n ≤ 0 so (%s)^n ≥ %s' % (K, -A_, gs(float(R)), gs(float(R)), dec(K / -A_))],
                   ['M1', 'n ≥ ln(%s)/ln(%s) = %.2f' % (dec(K / -A_), gs(float(R)), nreal)], ['A1', 'year %d' % n]])]
        out.append(item(RE, 1780, q_, parts=parts, source='Spec 4.6 (series defined by a relation: loan with interest; layout of 2021 Nov P1 Q5)', tpl='mks_seqm_loan',
                        expl='Each year: multiply by %s, then subtract %d. Unrolling gives %d(%s)^n minus a geometric series in %s, which sums to %d - %d(%s)^n. This first reaches 0 or below when n = %d (n > %.3f).' % (
                            gs(float(R)), P, L0, gs(float(R)), gs(float(R)), K, -A_, gs(float(R)), n, nreal)))
    return out


# ---------------------------------------------------------------- dose / restocking relation with a limit
CTX_D = [('A patient takes a %d mg dose of a drug once a day. By the time of the next dose, %d%% of the drug in the body has been removed.\n'
          'The amount of the drug in the body just after the nth dose is u_n mg, so u_1 = %d.', 'mg', 'the amount of drug in the body', 'The safe maximum amount of the drug in the body is %d mg.'),
         ('A pond is stocked with %d fish at the start of each year. During each year, %d%% of the fish in the pond are lost.\n'
          'The number of fish in the pond just after the nth restocking is u_n, so u_1 = %d.', 'fish', 'the number of fish', 'The pond can support at most %d fish.'),
         ('Each week %d g of chlorine is added to a pool. During each week, %d%% of the chlorine in the pool breaks down.\n'
          'The amount of chlorine in the pool just after the nth addition is u_n grams, so u_1 = %d.', 'g', 'the amount of chlorine', 'The amount of chlorine must stay below %d g.')]


def f_dose():
    out = []
    i = 0
    for D, pc, cap in [(100, 20, 600), (60, 25, 200), (200, 40, 500), (80, 10, 750), (150, 30, 450), (120, 15, 900), (50, 20, 240), (90, 30, 320),
                       (40, 10, 350), (300, 50, 650)]:
        f = Fr(100 - pc, 100)
        u = [Fr(D)]
        for _ in range(3): u.append(f * u[-1] + D)
        lim = Fr(D) / (1 - f)
        safe = lim < cap
        txt, unit, what, captxt = CTX_D[i % 3]
        i += 1
        q_ = txt % (D, pc, D) + '\n' + captxt % cap
        parts = [('Find u_2 and u_3.', [['M1', 'u_2 = %s × %d + %d' % (gs(float(f)), D, D)], ['A1', 'u_2 = %s and u_3 = %s' % (M(u[1]), M(u[2]))]]),
                 ('Show that u_n = %s(1 - %s^n)' % (M(lim), gs(float(f))),
                  [['M1', 'u_n = %d(1 + %s + %s^2 + ... + %s^(n - 1))' % (D, gs(float(f)), gs(float(f)), gs(float(f)))],
                   ['A1*', 'sums the geometric series: %d(1 - %s^n)/(1 - %s) = %s(1 - %s^n)' % (D, gs(float(f)), gs(float(f)), M(lim), gs(float(f)))]]),
                 ('Use the model to decide whether %s will stay within the limit in the long term. Give a reason for your answer.' % what,
                  [['M1', 'as n → ∞, %s^n → 0 so u_n → %s' % (gs(float(f)), M(lim))],
                   ['A1', '%s %s %d, so %s' % (M(lim), '<' if safe else '>', cap, 'it stays within the limit' if safe else 'it will eventually go over the limit')]])]
        out.append(item(RE, 1660, q_, parts=parts, source='Spec 4.6 (series defined by a relation, with a long-term limit; layout of 2021 Nov P1 Q5)', tpl='mks_seqm_dose',
                        expl='u_(n + 1) = %su_n + %d. Each dose leaves a geometric trail, so u_n = %d(1 - %s^n)/(1 - %s). The limit is %d/(1 - %s) = %s, %s %d.' % (
                            gs(float(f)), D, D, gs(float(f)), gs(float(f)), D, gs(float(f)), M(lim), 'below' if safe else 'above', cap)))
    return out


# ---------------------------------------------------------------- bouncing ball
def f_bounce():
    out = []
    for H, r, k, m in [(2, 0.6, 3, 5), (3, 0.75, 4, 6), (4, 0.8, 3, 5), (5, 0.5, 3, 4), (6, 0.4, 2, 4), (2.5, 0.7, 4, 5), (8, 0.65, 3, 6),
                       (1.5, 0.9, 5, 6), (10, 0.55, 3, 5), (3.6, 0.85, 4, 7)]:
        hk = H * r ** k
        # distance travelled when it hits the ground for the m-th time: H + 2(Hr + ... + Hr^(m-1))
        Dm = H + 2 * H * r * (1 - r ** (m - 1)) / (1 - r)
        Dinf = H + 2 * H * r / (1 - r)
        step = H
        for j in range(1, m): step += 2 * H * r ** j
        assert abs(step - Dm) < 1e-9
        if near_edge(hk, 2) or near_edge(Dm, 2) or near_edge(Dinf, 2): continue
        q_ = ('A ball is dropped from a height of %s m onto horizontal ground. After each bounce, the ball rises to %d%% of the height from which it last fell.' % (gs(H), round(r * 100)))
        parts = [('Find the height the ball reaches after the %s bounce, giving your answer in metres to 2 decimal places.' % {2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth'}[k],
                  [['M1', '%s × %s^%d' % (gs(H), gs(r), k)], ['A1', '%.2f m' % hk]]),
                 ('Find the total distance travelled by the ball when it hits the ground for the %s time.' % {4: 'fourth', 5: 'fifth', 6: 'sixth', 7: 'seventh'}[m],
                  [['M1', 'a geometric series for the rises (and falls): %s × %s(1 - %s^%d)/(1 - %s)' % (gs(H), gs(r), gs(r), m - 1, gs(r))],
                   ['M1', 'doubles it and adds the first drop of %s m' % gs(H)], ['A1', '%.2f m' % Dm]]),
                 ('Show that, according to the model, the total distance travelled by the ball can never exceed %s m.' % m2(Dinf),
                  [['M1', 'uses S∞ = a/(1 - r) with |r| < 1: %s × %s/(1 - %s)' % (gs(H), gs(r), gs(r))], ['A1*', '%s + 2 × %s = %s m' % (gs(H), m2(H * r / (1 - r)), m2(Dinf))]]),
                 ('Give one limitation of the model.', [['B1', 'the model has the ball bouncing for ever; in reality it stops after a finite number of bounces (or the percentage would not stay fixed, or air resistance)']])]
        out.append(item(GE, 1720, q_, parts=parts, source='Spec 4.6 (geometric series in a bouncing model; layout of 2019 P1 Q11)', tpl='mks_seqm_bounce',
                        expl='The heights after each bounce form a geometric sequence %s, %s, ... with r = %s. Each height is travelled twice (up and down), apart from the first drop. The rises sum to %s × %s/(1 - %s) in the limit.' % (
                            gs(H * r), gs(round(H * r * r, 4)), gs(r), gs(H), gs(r), gs(r))))
    return out


# ---------------------------------------------------------------- output A + B r^(n - 1)
def f_formula():
    out = []
    for A_, B_, r, k, N, unit, what in [(5000, 3000, 0.8, 4, 10, 'tonnes', 'A mine produces P_n tonnes of ore in year n'),
                                         (2000, 6000, 0.9, 5, 12, 'visitors', 'The number of visitors to a museum in year n is P_n'),
                                         (800, 1200, 0.75, 3, 8, 'units', 'A factory makes P_n units in week n'),
                                         (12000, -6000, 0.5, 4, 10, 'cars', 'A dealer sells P_n cars in year n'),
                                         (300, 900, 0.6, 3, 10, 'kg', 'A farm harvests P_n kg of fruit in week n'),
                                         (4500, -2000, 0.8, 5, 15, 'members', 'The number of members of a club in year n is P_n'),
                                         (1000, 4000, 0.7, 4, 10, 'downloads', 'An app has P_n downloads in month n'),
                                         (6000, 2500, 0.85, 6, 12, 'litres', 'A spring produces P_n litres of water in day n'),
                                         (250, -150, 0.6, 4, 20, 'customers', 'A shop has P_n new customers in week n'),
                                         (9000, 5000, 0.95, 3, 10, 'tonnes', 'A quarry produces P_n tonnes of stone in year n')]:
        Pk = A_ + B_ * r ** (k - 1)
        SN = N * A_ + B_ * (1 - r ** N) / (1 - r)
        chk = sum(A_ + B_ * r ** (j - 1) for j in range(1, N + 1))
        assert abs(chk - SN) < 1e-6
        if near_edge(Pk, 0, 0.05) or near_edge(SN, 0, 0.05): continue
        sB = ('+ %d' % B_) if B_ > 0 else ('- %d' % -B_)
        q_ = '%s, where\nP_n = %d %s(%s)^(n - 1)' % (what, A_, sB, gs(r))
        parts = [('Find P_%d, giving your answer to the nearest whole number.' % k, [['B1', 'P_%d = %d' % (k, round(Pk))]]),
                 ('Find the total over the first %d %s, giving your answer to the nearest whole number.' % (N, 'years' if 'year' in what else ('weeks' if 'week' in what else ('months' if 'month' in what else 'days'))),
                  [['M1', 'splits the sum: %d × %d plus a geometric series'% (N, A_)], ['M1', '%d(1 - %s^%d)/(1 - %s)' % (B_, gs(r), N, gs(r))], ['A1', '%d %s' % (round(SN), unit)]]),
                 ('State the long-term value of P_n according to the model.', [['B1', '%d %s (as (%s)^(n - 1) → 0)' % (A_, unit, gs(r))]])]
        out.append(item(GE, 1640, q_, parts=parts, source='Spec 4.6 (a series defined by a formula; layout of 2021 Nov P1 Q5)', tpl='mks_seqm_formula',
                        expl='Sum the constant part and the geometric part separately: %d × %d + %d(1 - %s^%d)/(1 - %s) = %.1f. As n grows, %s^(n - 1) → 0 so P_n → %d.' % (
                            N, A_, B_, gs(r), N, gs(r), SN, gs(r), A_)))
    return out


FAMILIES = [f_save, f_compare, f_loan, f_dose, f_bounce, f_formula]
TPL_RATE = {'mks_seqm_save': 1620, 'mks_seqm_compare': 1720, 'mks_seqm_loan': 1780, 'mks_seqm_dose': 1660, 'mks_seqm_bounce': 1720, 'mks_seqm_formula': 1640}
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
