"""Elasticity: Paper 3 Section A multiple choice twins (1 mark each).

Real shapes: XED calculation (AQA 2023 P3 MCQ 03), total revenue read from a demand figure (2022 P3 MCQ 08), PES and
spare capacity (2022 P3 MCQ 14), PES of a supply curve over two price ranges (2025 P3 MCQ 13), unitary PED and
revenue (Nov 2021 P3 MCQ 20). Unexamined spec points (PED, YED and PES calculations, tax incidence, revenue from a
percentage price change) borrow the 2023 P3 MCQ 03 calculation shape. Wrong options come from named wrong methods
(sign flipped, ratio upside down, new value used as the base, adding instead of multiplying), as in the real keys."""
from fractions import Fraction as F
from core import pct, fmt, money, num, order_numeric, order_text, svg_plot, variants_num, variants_text, natural

T = 'Elasticity'
ST = 'Before each question there are four possible answers: A, B, C and D. Select one answer.'  # not printed; app shows options

def el(show_dp=2):
    return lambda v: fmt(v, show_dp, sign=True) if v > 0 else fmt(v, show_dp)

def register(B):
    # ---------- XED calculations (twin AQA 2023 P3 MCQ 03) ----------
    xed = [
        ('the price of a jar of instant coffee', 'the price of instant coffee', 'packets of tea bags', F(400), F(420), 12000, 12900, 'substitutes'),
        ('the price of a tub of butter', 'the price of butter', 'tubs of margarine', F(200), F(230), 50000, 56000, 'substitutes'),
        ('the price of an off-peak train ticket from London to Manchester', 'the train fare', 'coach tickets on the same route', F(4000), F(4200), 30000, 34500, 'substitutes'),
        ('the price of an ink cartridge for a brand of printer', 'the price of the ink cartridge', 'printers of that brand', F(2000), F(2500), 8000, 7000, 'complements'),
        ('the price of a games console', 'the price of the console', 'games for that console', F(40000), F(36000), 25000, 29000, 'complements'),
        ('the price of a litre of petrol', 'the price of petrol', 'large petrol cars at a group of car dealers', F(140), F(154), 2000, 1840, 'complements'),
    ]
    for i, (pa, pshort, gb, p0, p1, q0, q1, rel) in enumerate(xed):
        dp_, dq = pct(p0, p1), pct(q0, q1)
        v = dq / dp_
        assert (v > 0) == (rel == 'substitutes')
        nb = (F(q1 - q0) / q1) / (F(p1 - p0) / p1)   # new values used as the base
        V = variants_num(v, [-v, 1 / v, -1 / v, nb, -nb, 1 / nb], el(2))
        pp = lambda x: money(x / 100) if x >= 100 else '%dp' % x
        q = ('When %s changes from %s to %s, weekly sales of %s change from %s to %s.\n\n'
             'Assuming nothing else has changed, the cross elasticity of demand for %s with respect to %s is'
             % (pa, pp(p0), pp(p1), gb, num(q0), num(q1), gb.split(' at ')[0], pshort))
        expl = ('XED = %% change in quantity demanded of %s ÷ %% change in %s = %s%% ÷ %s%% = %s. '
                'The sign is %s, so the goods are %s. Wrong options come from the sign flipped, the ratio upside down (%% change in price ÷ %% change in quantity) or the new values used as the base.'
                % (gb.split(' at ')[0], pshort, fmt(dq, 2, True), fmt(dp_, 2, True), fmt(v, 2, True), 'positive' if v > 0 else 'negative', rel))
        B.mcqv(T, 'Cross elasticity of demand', q, V, source='AQA 2023 P3 MCQ 03', rating=1600 + 15 * i, explanation=expl, tpl='el_xed')

    # ---------- PED calculations: original values as the base ----------
    ped = [
        ('a cinema raises the price of an evening ticket', F(800), F(900), 2400, 2250, 'tickets sold each week'),
        ('a bus company raises the single fare', F(200), F(250), 9000, 8100, 'journeys made each day'),
        ('a supermarket cuts the price of a pack of avocados', F(250), F(200), 4000, 5200, 'packs sold each week'),
        ('a gym raises its monthly membership fee', F(3000), F(3300), 1200, 1020, 'members'),
        ('a theatre cuts the price of a matinee ticket', F(4000), F(3600), 500, 540, 'tickets sold for each matinee'),
    ]
    for i, (what, p0, p1, q0, q1, unit) in enumerate(ped):
        v = pct(q0, q1) / pct(p0, p1)
        newbase = (F(q1 - q0) / q1) / (F(p1 - p0) / p1)
        V = variants_num(v, [1 / v, newbase, -v, -1 / v, 1 / newbase, -newbase], el(2))
        q = ('When %s from %s to %s, the number of %s changes from %s to %s.\n\n'
             'Using the original values, the price elasticity of demand is'
             % (what, money(p0 / 100), money(p1 / 100), unit, num(q0), num(q1)))
        expl = ('PED = %% change in quantity demanded ÷ %% change in price = %s%% ÷ %s%% = %s, so demand is price %s. '
                'Common slips: the ratio upside down (%s), the new values used as the base (%s), the sign dropped (%s).'
                % (fmt(pct(q0, q1), 2, True), fmt(pct(p0, p1), 2, True), fmt(v, 2), 'elastic' if abs(v) > 1 else 'inelastic',
                   fmt(1 / v, 2), fmt(newbase, 2), fmt(-v, 2, True)))
        B.mcqv(T, 'Price elasticity of demand: calculation', q, V, source='AQA 2023 P3 MCQ 03 (shape)', rating=1580 + 15 * i, explanation=expl, tpl='el_ped')

    # ---------- YED: value and type of good ----------
    yed = [
        ('foreign holidays', 30000, 31500, 8000, 9200, 'holidays a year'),
        ('own-brand baked beans', 30000, 32400, 60000, 57600, 'tins a week'),
        ('bread', 28000, 30800, 40000, 41200, 'loaves a week'),
        ('restaurant meals', 32000, 33600, 15000, 16500, 'meals a week'),
        ('second-hand cars', 26000, 28600, 5000, 4750, 'cars a year'),
    ]
    def kind(v):
        return 'an inferior good' if v < 0 else ('a normal good and a necessity' if v < 1 else 'a normal good and a luxury')
    for i, (g, y0, y1, q0, q1, u) in enumerate(yed):
        v = pct(q0, q1) / pct(y0, y1)
        assert abs(v) not in (0, 1)
        wrongkind = {'an inferior good': 'a normal good and a necessity', 'a normal good and a necessity': 'a normal good and a luxury',
                     'a normal good and a luxury': 'a normal good and a necessity'}
        nb = (F(q1 - q0) / q1) / (F(y1 - y0) / y1)
        lab = lambda x, k=None: fmt(x, 1, True) + ' and ' + (k or kind(x))
        cands = [(v, lab(v)),
                 (v, lab(v, wrongkind[kind(v)])),     # right value, wrong reading of it
                 (1 / v, lab(1 / v)),                  # ratio upside down
                 (-v, lab(-v)),                        # sign wrong
                 (-1 / v, lab(-1 / v))]
        if lab(nb) != lab(v): cands.append((nb, lab(nb)))
        cands = list({c[1]: c for c in cands}.values())
        corr = cands[0][1]
        vals = {c[1]: (float(c[0]), c[1]) for c in cands}
        V = variants_text(corr, [c[1] for c in cands[1:]], key=lambda t: vals[t])
        q = ('Average real disposable income in an area rises from %s to %s a year. Over the same period, and with nothing '
             'else changing, the quantity of %s demanded rises or falls from %s to %s %s.\n\n'
             'Which one of the following gives the income elasticity of demand for %s and correctly describes the good?'
             % (money(y0, 0), money(y1, 0), g, num(q0), num(q1), u, g))
        q = q.replace('rises or falls', 'rises' if q1 > q0 else 'falls')
        expl = ('YED = %% change in quantity demanded ÷ %% change in income = %s%% ÷ %s%% = %s. So it is %s: negative YED is an inferior good, '
                'between 0 and +1 a normal good and a necessity (income inelastic), above +1 a normal good and a luxury (income elastic). '
                'Wrong options come from the right value read the wrong way, the ratio upside down, and the sign wrong.'
                % (fmt(pct(q0, q1), 1, True), fmt(pct(y0, y1), 1, True), fmt(v, 1, True), kind(v)))
        B.mcqv(T, 'Income elasticity of demand', q, V, source='AQA 2023 P3 MCQ 03 (shape)', rating=1620 + 15 * i, explanation=expl, tpl='el_yed')

    # ---------- PES calculations ----------
    pes = [
        ('the price of strawberries at the farm gate', F(300), F(330), 2000, 2050, 'punnets supplied each day by a farm in the middle of the season'),
        ('the price paid for a rented e-scooter journey', F(200), F(250), 40000, 60000, 'journeys offered each week by operators with spare scooters in storage'),
        ('the price of new homes in a city', F(25000000), F(27500000), 1500, 1560, 'new homes completed a year'),
    ]
    for i, (what, p0, p1, q0, q1, unit) in enumerate(pes):
        v = pct(q0, q1) / pct(p0, p1)
        nb = (F(q1 - q0) / q1) / (F(p1 - p0) / p1)
        shown = lambda x: fmt(x, 2, True) + (', price elastic' if abs(x) > 1 else ', price inelastic')
        vals = [v, 1 / v, nb, -v, 1 / nb, -1 / v, pct(q0, q1) / 100]
        V = variants_num(v, vals[1:], shown)
        pshow = lambda x: money(x / 100, 0 if x >= 100000 else 2)
        q = ('When %s rises from %s to %s, the number of %s rises from %s to %s.\n\n'
             'Which one of the following gives the price elasticity of supply and describes supply correctly?'
             % (what, pshow(p0), pshow(p1), unit, num(q0), num(q1)))
        expl = ('PES = %% change in quantity supplied ÷ %% change in price = %s%% ÷ %s%% = %s, so supply is price %s. '
                'Wrong options: the ratio upside down, the new values used as the base, and a negative sign (supply curves slope upwards, so PES is positive).'
                % (fmt(pct(q0, q1), 2, True), fmt(pct(p0, p1), 2, True), fmt(v, 2, True), 'elastic' if v > 1 else 'inelastic'))
        B.mcqv(T, 'Price elasticity of supply: calculation', q, V, source='AQA 2023 P3 MCQ 03 (shape)', rating=1610 + 20 * i, explanation=expl, tpl='el_pes')

    # ---------- total revenue from a percentage price change ----------
    trc = [
        (F(10), F(-4, 10), 'A train company raises its fares by 10%. The price elasticity of demand for its tickets is −0.4.'),
        (F(5), F(-2), 'A chocolate maker raises the price of its bars by 5%. The price elasticity of demand for its bars is −2.0.'),
        (F(-20), F(-1, 2), 'A museum cuts its entry price by 20%. The price elasticity of demand for entry is −0.5.'),
    ]
    for i, (dp_, e, stem) in enumerate(trc):
        dq = e * dp_
        tr = (1 + dp_ / 100) * (1 + dq / 100) * 100 - 100
        show = lambda x: ('a fall of %s%%' if x < 0 else 'a rise of %s%%') % fmt(abs(x), 1)
        pool = [dq, dp_, (dp_ - dq) if dq * dp_ < 0 else dp_ + dq, -tr, -dq, -dp_]
        # adding the two changes is the approximation: never offer it, it is too close to the exact answer
        pool = [w for w in pool if abs(w - tr) > 2]
        V = variants_num(tr, pool, show)
        q = stem + '\n\nAssuming nothing else changes, what is the percentage change in the total revenue received?'
        expl = ('Quantity demanded changes by %s × %s%% = %s%%. New revenue = %s × %s = %s of the old revenue, so revenue changes by %s%%. '
                'Wrong options come from the quantity change only, the price change only, the two changes combined the wrong way, or the direction reversed.'
                % (fmt(e, 1), fmt(dp_, 0, True), fmt(dq, 1, True), str(float(1 + dp_ / 100)), str(float(1 + dq / 100)), str(float((1 + dp_ / 100) * (1 + dq / 100))), fmt(tr, 1, True)))
        B.mcqv(T, 'PED and total revenue', q, V, source='AQA 2022 P3 MCQ 08 (shape)', rating=1720 + 25 * i, explanation=expl, tpl='el_tr_pct')

    # ---------- total revenue read from a demand figure (twin AQA 2022 P3 MCQ 08) ----------
    # linear demand P = a - b Q; the two prices sit on one side of the midpoint, so the PED range is clear
    figs = [
        ('a ticket for a theme park', 'Price (£)', 'Quantity of tickets (thousands per week)', 60, F(60, 30), F(50), F(40)),   # P = 60 - 2Q, Q in 0..30
        ('a bag of compost', 'Price (£)', 'Quantity (thousands of bags per week)', 20, F(20, 40), F(8), F(6)),   # P = 20 - 0.5Q
        ('a monthly phone contract', 'Price (£)', 'Quantity (thousands of contracts)', 50, F(50, 25), F(14), F(18)),   # P = 50 - 2Q
        ('a city-centre parking space for a day', 'Price (£)', 'Quantity (hundreds of spaces per day)', 40, F(40, 80), F(32), F(24)),  # P = 40 - 0.5Q
    ]
    for i, (good, yl, xl, a, b, p0, p1) in enumerate(figs):
        Q = lambda p: (a - p) / b
        q0, q1 = Q(p0), Q(p1)
        assert q0.denominator == 1 and q1.denominator == 1
        mid = F(a, 2)
        assert (p0 - mid) * (p1 - mid) > 0, 'both prices must be on one side of the midpoint'
        elastic = p0 > mid
        tr0, tr1 = p0 * q0, p1 * q1
        d = tr1 - tr0
        unit_k = 'thousand' if 'thousand' in xl else 'hundred'
        mult = 1000 if unit_k == 'thousand' else 100
        dm = d * mult
        fall = p1 < p0
        corr = 'Demand is price %s, so total revenue %s by %s' % ('elastic' if elastic else 'inelastic', 'rises' if dm > 0 else 'falls', money(abs(dm), 0))
        lose, gain = abs(p1 - p0) * min(q0, q1) * mult, abs(q1 - q0) * min(p0, p1) * mult  # the two rectangles
        other = ('inelastic' if elastic else 'elastic', 'falls' if dm > 0 else 'rises')
        same = ('elastic' if elastic else 'inelastic', 'rises' if dm > 0 else 'falls')
        wrong = ['Demand is price %s, so total revenue %s by %s' % (other + (money(abs(dm), 0),)),
                 'Demand is price %s, so total revenue %s by %s' % (same + (money(max(lose, gain), 0),)),
                 'Demand is price %s, so total revenue %s by %s' % (other + (money(lose + gain, 0),)),
                 'Demand is price %s, so total revenue %s by %s' % (same + (money(lose + gain, 0),)),
                 'Demand is price %s, so total revenue %s by %s' % (other + (money(max(lose, gain), 0),)),
                 'Demand is price %s, so total revenue %s by %s' % (same + (money(min(lose, gain), 0),))]
        V = variants_text(corr, [w for w in dict.fromkeys(wrong) if w != corr])
        xmax = a / b
        step = 5 if xmax <= 40 else 10
        diag = svg_plot(xmax=xmax, ymax=a, xticks=sorted({0, int(q0), int(q1), int(xmax)}), yticks=sorted({0, int(p0), int(p1), a}),
                        lines=[([(0, a), (xmax, 0)], 'D', (5, -8), False)], guides=[(q0, p0), (q1, p1)], xlabel=xl, ylabel=yl,
                        alt='A straight-line demand curve D for %s, with dashed lines from the prices £%s and £%s to the quantities %s and %s' % (good, p0, p1, q0, q1))
        q = ('Figure 1 shows the demand curve for %s.\n\nThe price %s from £%s to £%s. Which one of the following is correct?'
             % (good, 'falls' if fall else 'rises', p0, p1))
        expl = ('Revenue before = £%s × %s %s = %s; after = £%s × %s %s = %s; change = %s. Revenue moves %s price, so demand is price %s over this range. '
                'Check: both prices are %s the midpoint price of £%s, where PED = −1; a straight-line demand curve is elastic above its midpoint and inelastic below it. '
                'Wrong options: the right change with the wrong elasticity, only one of the two revenue rectangles, and the two rectangles added.'
                % (p0, q0, unit_k, money(tr0 * mult, 0), p1, q1, unit_k, money(tr1 * mult, 0), money(dm, 0), 'against' if elastic else 'with',
                   'elastic' if elastic else 'inelastic', 'above' if elastic else 'below', mid))
        B.mcqv(T, 'PED and total revenue', q, V, source='AQA 2022 P3 MCQ 08', rating=1650 + 20 * i, explanation=expl, tpl='el_tr_fig', diagram=diag)

    # ---------- PES over two price ranges from a figure (twin AQA 2025 P3 MCQ 13) ----------
    # supply drawn as two straight pieces: flat while there is spare capacity, steep near full capacity (or the reverse)
    pes_figs = [
        ('cardboard boxes', [(0, 2), (40, 6), (50, 16)], (3, 4), (10, 14), ('elastic', 'inelastic'), ('thousand', 'Quantity supplied (thousands of boxes per week)')),
        ('hotel rooms in a seaside town', [(0, 20), (30, 50), (36, 110)], (30, 40), (70, 100), ('elastic', 'inelastic'), ('hundred', 'Rooms offered (hundreds per night)')),
        ('a vaccine made under licence', [(10, 10), (25, 40), (55, 50)], (20, 30), (42, 48), ('inelastic', 'elastic'), ('thousand', 'Quantity supplied (thousands of doses per week)')),
    ]
    for i, (good, pts, rngA, rngB, want, (uk, xlab)) in enumerate(pes_figs):
        def qs(p):
            for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
                if y0 <= p <= y1: return x0 + F(p - y0) * (x1 - x0) / (y1 - y0)
            raise ValueError(p)
        got = []
        for lo, hi in (rngA, rngB):
            a_, b_ = qs(lo), qs(hi)
            e1 = pct(a_, b_) / pct(lo, hi)
            e2 = (F(b_ - a_) / ((a_ + b_) / 2)) / (F(hi - lo) / F(lo + hi, 2))
            k1, k2 = ('elastic' if e1 > 1 else 'inelastic'), ('elastic' if e2 > 1 else 'inelastic')
            assert k1 == k2 and abs(e1 - 1) > F(1, 5), (good, e1, e2)
            got.append((k1, a_, b_, e1))
        assert (got[0][0], got[1][0]) == want, (good, got)
        args = (rngA[0], rngA[1], rngB[0], rngB[1])
        K = ['price elastic', 'price inelastic', 'unit elastic']   # unit elastic: the classic slip for a straight supply line
        say = lambda k1, k2: 'Supply is %s between £%s and £%s and %s between £%s and £%s' % (k1, rngA[0], rngA[1], k2, rngB[0], rngB[1])
        corr = say('price ' + want[0], 'price ' + want[1])
        V = variants_text(corr, [say(k1, k2) for k1 in K for k2 in K if say(k1, k2) != corr])
        xmax = max(x for x, _ in pts) + 10
        ymax = max(y for _, y in pts) + (2 if pts[-1][1] < 30 else 10)
        xt = sorted({0} | {int(v) for g in got for v in (g[1], g[2]) if F(v).denominator == 1})
        yt = sorted({0, rngA[0], rngA[1], rngB[0], rngB[1]})
        diag = svg_plot(xmax=xmax, ymax=ymax, xticks=xt, yticks=yt, lines=[(pts, 'S', (6, 4), False)],
                        guides=[(qs(p), p) for p in yt if p], xlabel=xlab, ylabel='Price (£)',
                        alt='A supply curve S for %s in two straight sections, with dashed lines from prices £%s, £%s, £%s and £%s' % ((good,) + args))
        q = 'Figure 1 shows the supply curve for %s.\n\nWhich one of the following is correct?' % good
        expl = (('Between £%s and £%s, quantity supplied goes from %s to %s ' + uk + ': PES = %s, so %s. Between £%s and £%s it goes from %s to %s ' + uk + ': PES = %s, so %s. '
                'Quick check for a straight section: extended, a line that would cut the price axis is price elastic and one that would cut the quantity axis is price inelastic (slope alone does not decide it).')
                % (rngA[0], rngA[1], num(got[0][1]), num(got[0][2]), fmt(got[0][3], 2), got[0][0], rngB[0], rngB[1], num(got[1][1]), num(got[1][2]), fmt(got[1][3], 2), got[1][0]))
        B.mcqv(T, 'Price elasticity of supply: figure', q, V, source='AQA 2025 P3 MCQ 13', rating=1690 + 25 * i, explanation=expl, tpl='el_pes_fig', diagram=diag)

    # ---------- incidence of a specific tax, read from a figure ----------
    # linear D: P = a - b Q, S: P = c + d Q; tax t shifts S up
    taxes = [
        ('soft drinks', 'litres (millions per month)', F(3), F(1, 20), F(1, 2), F(3, 40), F(1, 2), ('litre', 'million litres', 1000000)),
        ('cigarettes', 'packs (millions per month)', F(20), F(3, 4), F(4), F(1, 4), F(4), ('pack', 'million packs', 1000000)),
        ('restaurant meals', 'meals (thousands per week)', F(40), F(1, 2), F(10), F(1), F(9), ('meal', 'thousand meals', 1000)),
    ]
    def seg(c0, m, xmax, ymax):
        """straight line P = c0 + m Q, clipped to the plotting box 0..xmax by 0..ymax"""
        def clip(x):
            y = c0 + m * x
            if y > ymax: x = (ymax - c0) / m
            if y < 0: x = -c0 / m
            return (x, c0 + m * x)
        return [clip(F(0)), clip(xmax)]
    for i, (good, xl, a, b, c, d, t, (u1, uq, um)) in enumerate(taxes):
        q0 = (a - c) / (b + d); p0 = a - b * q0
        q1 = (a - c - t) / (b + d); p1 = a - b * q1
        pc = p1 - p0; pp_ = t - pc
        share_c = pc / t
        assert q0.denominator == 1 and q1.denominator == 1 and (p0 * 100).denominator == 1 and (p1 * 100).denominator == 1, (good, q0, q1, p0, p1)
        assert share_c != F(1, 2)
        # which side is less elastic at the old equilibrium decides who pays more
        ped0, pes0 = (1 / b) * p0 / q0, (1 / d) * p0 / q0
        assert (ped0 < pes0) == (share_c > F(1, 2))
        corr = share_c
        pool = [1 - share_c, F(1, 2), F(1), F(0)] + ([pc] if pc < 1 else [])   # producers' share, a half, all, none, £ read as %
        def show(x): return '%s%%' % fmt(x * 100, 0)
        V = variants_num(corr, pool, show)
        ps = lambda v: money(v, 2)
        xmax = F(int(q0 * F(9, 5)))
        ymax = min(a, (p1 * F(8, 5)).__ceil__())
        diag = svg_plot(xmax=xmax, ymax=ymax, xticks=sorted({0, int(q1), int(q0)}), yticks=sorted({0, p1 - t, p0, p1}),
                        lines=[(seg(a, -b, xmax, ymax), 'D', (6, -2), False), (seg(c, d, xmax, ymax), 'S', (6, 12), False),
                               (seg(c + t, d, xmax, ymax), 'S + tax', (-60 if c + t + d * xmax > ymax else -56, 4 if c + t + d * xmax > ymax else -10), False)],
                        guides=[(q0, p0), (q1, p1), (q1, p1 - t)], xlabel='Quantity of ' + xl, ylabel='Price (£)',
                        ytick_fmt=lambda v: '0' if v == 0 else '%.2f' % v,
                        alt='Demand D, supply S and supply after a specific tax (S + tax) for %s' % good)
        q = ('Figure 1 shows the market for %s before and after the government introduces a specific tax of %s per %s.\n\n'
             'What percentage of the tax is paid by consumers?' % (good, ps(t), u1))
        expl = ('Before the tax the price is %s and %s %s are sold; after it consumers pay %s and quantity falls to %s %s. Consumers pay %s − %s = %s of the %s tax, so %s%%; '
                'producers now receive %s instead of %s, so they bear the other %s. Demand is %s price elastic than supply here, so %s bear more of the tax. '
                'Tax revenue = %s × %s %s = %s. Wrong options come from the producers\' share, an even split, all or none of it, or the price rise in pounds read as a percentage.'
                % (ps(p0), num(q0), uq, ps(p1), num(q1), uq, ps(p1), ps(p0), ps(pc), ps(t), fmt(share_c * 100, 0), ps(p1 - t), ps(p0), ps(pp_),
                   'less' if share_c > F(1, 2) else 'more', 'consumers' if share_c > F(1, 2) else 'producers', ps(t), num(q1), uq, money(t * q1 * um, 0)))
        B.mcqv(T, 'Elasticity and the incidence of a tax', q, V, source='AQA Nov 2021 P3 MCQ 18', rating=1760 + 25 * i, explanation=expl, tpl='el_tax_fig', diagram=diag)

    # ---------- concept items ----------
    C = [
        ('Determinants of YED',
         'Which one of the following goods is most likely to have a positive income elasticity of demand greater than +1 in the UK?',
         'Cruises and other long-haul holidays',
         ['Electricity for household use', 'Own-brand white bread', 'Public bus journeys'],
         'Income elasticity is high for goods people see as luxuries and buy more of as they become better off, such as long-haul holidays. Electricity is a necessity (positive but below +1), and own-brand bread and bus journeys are often inferior goods, with negative YED, as people switch to branded food and cars when incomes rise.',
         'AQA 2023 P3 MCQ 03 (shape, spec 4.1.3.2)', 1610),
        ('Determinants of YED',
         'Which one of the following is most likely to explain why the income elasticity of demand for a good falls as a country becomes richer?',
         'Households already buy as much of the good as they want, so extra income is spent on other things',
         ['The good has more close substitutes, so its price elasticity of demand rises',
          'The price of the good rises faster than incomes, so demand falls',
          'Firms producing the good reach full capacity, so supply becomes price inelastic'],
         'YED depends on how far a good is seen as a necessity or a luxury, and on the level of income. Once households have enough of a good, further income goes elsewhere, so YED falls (for example food in rich countries). The other options are about PED, price changes or PES, not the response of demand to income.',
         'AQA 2023 P3 MCQ 03 (shape, spec 4.1.3.2)', 1760),
        ('Determinants of XED',
         'Which one of the following pairs of goods is likely to have the highest positive cross elasticity of demand?',
         'Two brands of unleaded petrol sold at neighbouring filling stations',
         ['Cars and car insurance', 'Tea and coffee', 'Tennis rackets and tennis balls'],
         'A positive XED means substitutes, and the closer the substitute, the higher the value. Petrol from two neighbouring stations is almost identical, so a small price rise at one sends many drivers to the other. Tea and coffee are weaker substitutes; cars and insurance, and rackets and balls, are complements, with negative XED.',
         'AQA 2023 P3 MCQ 03 (shape, spec 4.1.3.2)', 1630),
        ('Interpreting elasticity values',
         'The demand for a good is perfectly price inelastic. Which one of the following is correct?',
         'The price elasticity of demand is zero and the demand curve is vertical',
         ['The price elasticity of demand is infinite and the demand curve is horizontal', 'The price elasticity of demand is −1 and total spending on the good never changes',
          'The price elasticity of demand is zero and the demand curve is horizontal'],
         'Perfectly inelastic demand means quantity demanded does not change at all when price changes: PED = 0, a vertical demand curve. A horizontal curve is perfectly elastic (PED infinite). PED = −1 everywhere is unitary elasticity.',
         'AQA Nov 2021 P3 MCQ 20 (shape)', 1550),
        ('Interpreting elasticity values',
         'A small firm in a perfectly competitive market sells its product at the market price. Which one of the following describes the price elasticity of demand for the firm\'s own output?',
         'Perfectly elastic, because if it raised its price above the market price it would sell nothing',
         ['Perfectly inelastic, because the firm cannot change the market price', 'Unitary, because the firm\'s total revenue is the same at every price',
          'Price inelastic, because consumers buy the same quantity whatever the firm charges'],
         'A price taker faces a horizontal demand (AR) curve at the market price: PED is infinite. Any price above the market price loses all its customers to identical rivals.',
         'AQA 2022 P3 MCQ 20 (shape)', 1700),
        ('Unitary price elasticity of demand',
         'The price elasticity of demand for a firm\'s product is −1 at every price.\n\nIf the firm raises its price, which one of the following will happen, other things being equal?',
         'Total revenue will stay the same and total costs will fall, so profit will rise',
         ['Total revenue will fall and total costs will fall, so profit is unchanged',
          'Total revenue will rise and total costs will stay the same, so profit will rise',
          'Total revenue will stay the same and total costs will rise, so profit will fall'],
         'With PED = −1 everywhere, the percentage fall in quantity always equals the percentage rise in price, so total revenue does not change. Fewer units are made, so total cost falls and profit rises.',
         'AQA Nov 2021 P3 MCQ 20', 1690),
        ('Determinants of PES',
         'Demand for bicycles rises suddenly. Which one of the following would allow the quantity of bicycles supplied to rise by the largest percentage in response to the higher price?',
         'Bicycle makers have plenty of spare capacity and unused stocks of parts',
         ['Bicycle makers are already working at full capacity', 'Bicycles are made to order, so makers hold no finished stock', 'Each bicycle takes several months to build'],
         'With spare capacity, firms can raise output quickly and cheaply when price rises, so quantity supplied responds strongly: PES is high. The other three all make supply less responsive.',
         'AQA 2022 P3 MCQ 14', 1580),
        ('Determinants of PES',
         'Which one of the following best explains why the supply of fresh flowers on Valentine\'s Day is likely to be price inelastic?',
         'Flowers take weeks to grow and cannot be stored for long, so growers cannot quickly add to supply',
         ['Consumers have few close substitutes for flowers on Valentine\'s Day', 'Flowers are a small share of most consumers\' income',
          'Many firms sell flowers, so the market is competitive'],
         'PES depends on how easily producers can change output: growing time and perishability limit the supply response. The two demand-side options are about PED, not PES, and the number of sellers does not make supply inelastic.',
         'AQA 2022 P3 MCQ 14 (shape)', 1620),
        ('Determinants of PED',
         'Which one of the following is most likely to make the demand for a product more price inelastic?',
         'Spending on the product is a small share of consumers\' income',
         ['Several close substitutes for the product become available', 'The time period considered becomes longer', 'The product is a luxury that consumers can easily do without'],
         'When a good takes a small share of income, a price change makes little difference to what consumers can afford, so quantity demanded changes little. More substitutes, a longer time period and being easy to do without all make demand more price elastic.',
         'AQA 2022 P3 MCQ 14 (shape)', 1570),
        ('Short run and long run elasticity',
         'Petrol prices rise sharply and stay high. Which one of the following is the most likely pattern for the price elasticity of demand for petrol?',
         'More elastic in the long run than in the short run, because drivers can switch to more efficient or electric cars over time',
         ['Less elastic in the long run than in the short run, because drivers become used to higher prices',
          'More elastic in the short run than in the long run, because drivers cut back at first and then return to old habits',
          'The same in the short and long run, because petrol has no close substitutes'],
         'In the short run drivers are tied to the cars, jobs and homes they have, so demand is very inelastic. Over time they can buy more efficient or electric cars, move or change how they travel, so demand becomes more elastic.',
         'AQA 2022 P3 MCQ 14 (shape)', 1650),
        ('Elasticity and the incidence of a tax',
         'A government puts a specific tax on a good. Which one of the following combinations would make consumers pay the largest share of the tax?',
         'Price inelastic demand and price elastic supply',
         ['Price elastic demand and price elastic supply', 'Price elastic demand and price inelastic supply', 'Price inelastic demand and price inelastic supply'],
         'The side of the market that is less able to respond bears more of a tax. When demand is inelastic and supply is elastic, firms can cut output easily but consumers keep buying, so most of the tax is passed on in a higher price.',
         'AQA Nov 2021 P3 MCQ 18 (shape)', 1700),
        ('Elasticity and government',
         'A government wants to raise as much tax revenue as possible from a new indirect tax while changing consumers\' behaviour as little as possible. On which one of the following goods should it place the tax?',
         'A good with price inelastic demand and few close substitutes',
         ['A good with income elastic demand that is mostly bought by people on high incomes', 'A good with price elastic demand and many close substitutes',
          'A good with price elastic supply and spare capacity in the industry'],
         'With inelastic demand, quantity falls little after the tax, so revenue (tax × quantity) stays high and behaviour changes little. Elastic demand means sales fall sharply and revenue is lost.',
         'AQA Nov 2021 P3 MCQ 18 (shape)', 1640),
        ('Elasticity along a linear demand curve',
         'A firm faces a straight-line demand curve. It currently sets its price at the midpoint of the curve. Which one of the following is correct?',
         'Marginal revenue is zero and total revenue is at its maximum',
         ['Demand is perfectly price inelastic, so the firm should raise its price', 'Marginal revenue is positive, so a price cut would raise total revenue',
          'Price elasticity of demand is the same at every point on the curve'],
         'On a straight-line demand curve PED falls from very elastic at the top to very inelastic at the bottom. At the midpoint PED = −1, marginal revenue is zero and total revenue is at its maximum.',
         'AQA 2023 P3 MCQ 14 (shape)', 1730),
        ('Cross elasticity of demand',
         'The cross elasticity of demand between good X and good Y is −0.6. Which one of the following is most likely to be true?',
         'X and Y are complements, so a rise in the price of Y reduces the demand for X',
         ['X and Y are complements, so a rise in the price of Y increases the demand for X', 'X and Y are substitutes, so a rise in the price of Y increases the demand for X',
          'X and Y are unrelated, because the value is less than 1'],
         'A negative XED means that when the price of one good rises, demand for the other falls: the goods are complements (used together). The size, 0.6, shows the relationship is fairly weak, not that the goods are unrelated.',
         'AQA 2023 P3 MCQ 03 (shape)', 1590),
        ('Income elasticity of demand',
         'During a recession average real incomes fall by 3%. Which one of the following firms is most likely to see the demand for its product rise?',
         'A discount supermarket whose own-brand goods have an income elasticity of demand of −0.4',
         ['A car maker whose cars have an income elasticity of demand of +1.8', 'A bakery whose bread has an income elasticity of demand of +0.2',
          'A travel firm whose holidays have an income elasticity of demand of +2.5'],
         'Demand rises when income falls only for an inferior good (negative YED): −0.4 × −3% = +1.2%. Every positive YED means demand falls in a recession, most of all for the income elastic luxuries.',
         'AQA 2023 P3 MCQ 03 (shape)', 1600),
        ('Elasticity and price discrimination',
         'An airline charges business travellers more than leisure travellers for seats on the same flight. Which one of the following best explains why this can increase the airline\'s total revenue?',
         'Business travellers have more price inelastic demand, so a higher price for them raises revenue',
         ['Business travellers have more price elastic demand, so a higher price for them raises revenue', 'Leisure travellers have more price inelastic demand, so a lower price for them raises revenue',
          'The cost of carrying a business traveller is higher than the cost of carrying a leisure traveller'],
         'A price discriminating firm charges the higher price in the market where demand is less price elastic: business travellers often have to travel at set times and their employer pays. The cost option is not price discrimination at all.',
         'AQA 2025 P3 MCQ 20 (shape)', 1660),
        ('Elasticity and price volatility',
         'Which one of the following best explains why the prices of many agricultural products fluctuate more than the prices of most manufactured goods?',
         'Both demand and supply are price inelastic in the short run, and supply changes with the weather',
         ['Both demand and supply are price elastic, so small shifts in demand change prices a lot', 'Demand is income elastic and incomes change a lot from year to year',
          'Farmers can change output quickly when prices change, so supply shifts often'],
         'With inelastic demand and supply, a shift in supply caused by a good or bad harvest needs a large price change to clear the market. Manufacturers can store goods and adjust output, so their prices are more stable.',
         'AQA 2023 P3 MCQ 01 (shape)', 1680),
        ('Elasticity and subsidies',
         'A government gives producers a subsidy of a fixed amount per unit. In which one of the following cases will consumers gain the largest share of the subsidy through a lower price?',
         'Demand is price inelastic and supply is price elastic',
         ['Demand is perfectly price elastic', 'Demand is price elastic and supply is price inelastic', 'Supply is perfectly price inelastic'],
         'A subsidy shifts supply down by the subsidy. The less elastic side of the market gains more: with inelastic demand and elastic supply the price falls by most of the subsidy. With perfectly elastic demand, or perfectly inelastic supply, the price does not fall at all and producers keep it all.',
         'AQA 2025 P3 MCQ 06 (shape)', 1790),
        ('Perfectly inelastic supply',
         'A football stadium has 60 000 seats and every match sells out. Demand for tickets to a cup final rises sharply. Which one of the following is most likely, other things being equal?',
         'The market price of tickets rises and the number of tickets sold stays the same',
         ['The market price of tickets and the number of tickets sold both rise', 'The market price of tickets stays the same and the number of tickets sold rises',
          'The number of tickets sold rises until supply is price elastic'],
         'With a fixed number of seats, supply is perfectly price inelastic (vertical) at 60 000. An increase in demand can only raise the market price; quantity cannot change.',
         'AQA 2023 P3 MCQ 01 (shape)', 1560),
        ('Elasticity and the incidence of a tax',
         'A specific tax of 20p per unit is placed on a good. The price paid by consumers rises from £1.00 to £1.15. Which one of the following is correct?',
         'Demand is less price elastic than supply, and producers bear 5p of the tax per unit',
         ['Demand is less price elastic than supply, and producers bear 15p of the tax per unit', 'Demand is more price elastic than supply, and producers bear 15p of the tax per unit',
          'Demand is more price elastic than supply, and producers bear 5p of the tax per unit'],
         'Consumers pay 15p of the 20p tax (£1.15 − £1.00), so producers receive £0.95 and bear 5p. Consumers bear the larger share, which happens when demand is less price elastic than supply.',
         'AQA Nov 2021 P3 MCQ 18 (shape)', 1740),
    ]
    # the last one is a calculation: check it
    assert F(115 - 100) == 15 and 20 - 15 == 5
    for sub, q, corr, wrong, expl, src, rating in C:
        B.mcqv(T, sub, q, variants_text(corr, wrong), source=src, rating=rating, explanation=expl, tpl='el_concept')
