"""Elasticity: Paper 1 Section A opening pairs, 01 (2 marks) and 02 (4 marks) on one Extract A.

Real shapes: 01 is the 2-mark calculation (AQA 2019 P1 Q01 percentage change, 2024 P1 Q01 real terms, 2023 P1 Q01 index),
here applied to the elasticity calculations the spec lists (4.1.3.2 PED, YED, XED; 4.1.3.4 PES; PED and total revenue),
which no real 01 has asked yet. 02 is the 4-mark "Explain how the data in Extract A show that ..." (AQA 2024 P1 Q02,
2022 P1 Q02). All data is Areté illustrative data and says so. Every answer, percentage and revenue figure quoted in a
scheme is computed here; the rounding is checked to sit well away from a .5 boundary."""
from fractions import Fraction as F
from core import pct, fmt, money, num, big, lib, svg_chart

T = 'Elasticity'
note = lib.note
EXPL = ('Leith writes the answer by hand; Claude or Codex marks it. 01 is point-marked (2 for the right answer to the accuracy asked; 1 for a slip). '
        '02 gets one exact mark from the level descriptors (no ticking rows). The 0-mark rows are AQA-style indicative content. ')

def safe(x, dp):
    """the value must not sit near a rounding boundary at dp, so the answer is not open to dispute"""
    v = abs(F(x)) * 10 ** dp
    frac = v - int(v)
    assert abs(frac - F(1, 2)) > F(1, 100), (float(x), dp)
    return x

def table(title, head, rows, source):
    w = [max(len(str(c)) for c in col) for col in zip(head, *rows)]
    line = lambda r: ' | '.join(str(c).ljust(w[i]) if i == 0 else str(c).rjust(w[i]) for i, c in enumerate(r))
    return '\n'.join([title, '', line(head)] + [line(r) for r in rows] + ['', source])

READ = 'Values read from the figure, where it does not label them, may be approximate: credit any reasonable reading'

def item(B, diagram, sub, rating, src, title, figs, p01, p02):
    """figs: the text parts of Extract A (tables). diagram: the chart for Figure 1, drawn for real under the text (it carries its own title)."""
    q = title + '\n\nStudy Extract A and then answer both parts which follow.\n\nExtract A\n\n' + '\n\n'.join(figs)
    assert ('Figure' not in p01[0] + p02[0]) or diagram, title   # a question that says Figure always has a real chart
    B.exam(T, sub, q, parts=[('01', p01[0], p01[1]), ('02', p02[0], lib.L4() + [note(x) for x in p02[1]] + ([note(READ)] if diagram else []))],
           source=src, rating=rating, explanation=EXPL + p02[2], tpl='el_data', detail='Section A · Extract A (01 and 02)', diagram=diagram)

def register(B):
    ILL = 'Source: Areté illustrative data'

    # ---------- 1. Streaming subscriptions: PED (01) and inelastic demand (02) ----------
    yrs = [2021, 2022, 2023, 2024, 2025]
    price = [F(899), F(999), F(1099), F(1199), F(1299)]          # pence per month
    subs = [F(1520), F(1540), F(1490), F(1470), F(1450)]          # thousands
    rev = [p * s * 12 / 100 / 1000 for p, s in zip(price, subs)]  # £ million a year
    e = safe(pct(subs[1], subs[4]) / pct(price[1], price[4]), 2)
    t1 = table('Table 1: Monthly price of a standard subscription to StreamCo, a UK video streaming service, and number of UK subscribers, 2021 to 2025',
               ['Year', 'Monthly price (£)', 'Subscribers (thousands)'], [[y, '%.2f' % (p / 100), num(s)] for y, p, s in zip(yrs, price, subs)], ILL + ', modelled on company reports')
    fig = svg_chart('StreamCo, UK subscription revenue, 2021 to 2025 (£ million a year)', [str(y) for y in yrs], [('Revenue', [float(r_) for r_ in rev])],
                    kind='bar', ylabel='£ million', source=ILL, label_fmt=lambda v: '%.1f' % v)
    for i in range(1, 5): assert rev[i] > rev[i - 1]

    item(B, fig, 'PED and total revenue', 1640, 'AQA 2019 P1 Q01–Q02 (shape)', 'A video streaming service',
         [t1],
         ('Using the data in Extract A (Table 1), calculate the price elasticity of demand for StreamCo subscriptions between 2022 and 2025. Give your answer to two decimal places.',
          lib.calc2('%s' % fmt(e, 2), '%% change in subscribers = (%s − %s) ÷ %s × 100 = %s%%; %% change in price = (%s − %s) ÷ %s × 100 = %s%%; PED = %s ÷ %s = %s'
                    % (num(subs[4]), num(subs[1]), num(subs[1]), fmt(pct(subs[1], subs[4]), 2), '%.2f' % (price[4] / 100), '%.2f' % (price[1] / 100), '%.2f' % (price[1] / 100),
                       fmt(pct(price[1], price[4]), 2), fmt(pct(subs[1], subs[4]), 2), fmt(pct(price[1], price[4]), 2), fmt(e, 4)),
                    'the right answer with wrong rounding (for example −0.2 or −0.195), or a positive sign; OR a correct method with a wrong answer (for example the ratio upside down). An answer with a % sign gets 1 mark: PED has no units') + [note('Accept the answer without the minus sign for 1 mark only: the sign shows that price and quantity move in opposite directions')]),
         ('Explain how the data in Extract A (Table 1 and Figure 1) show that the demand for StreamCo subscriptions is price inelastic.',
          ['Demand is price inelastic when the percentage change in quantity demanded is smaller than the percentage change in price (PED between 0 and −1), so total revenue moves in the same direction as price',
           'Price rose every year, from £%.2f in 2021 to £%.2f in 2025, a rise of %s%%' % (price[0] / 100, price[4] / 100, fmt(pct(price[0], price[4]), 1)),
           'Subscribers fell by only %s%%, from %s thousand to %s thousand (they even rose to %s thousand in 2022)' % (fmt(-pct(subs[0], subs[4]), 1), num(subs[0]), num(subs[4]), num(subs[1])),
           'So the %% fall in quantity is much smaller than the %% rise in price: PED between 2022 and 2025 is about %s' % fmt(e, 2),
           'Revenue rose every year, from £%sm to £%sm (+%s%%): if demand were price elastic, higher prices would have cut revenue' % (fmt(rev[0], 1), fmt(rev[4], 1), fmt(pct(rev[0], rev[4]), 1)),
           'Good answers may say why: few close substitutes for its exclusive shows, habit, the subscription is a small share of income; and may note that other factors (rising incomes, new content) also shifted demand, so the data does not isolate PED'],
          'Twins the opening pair of a Paper 1 context: 01 a calculation, 02 explain how the data show a claim.'))

    # ---------- 2. Cigarettes: PED (01) and tax revenue (02) ----------
    yrs = [2020, 2021, 2022, 2023, 2024]
    price = [F(1180), F(1260), F(1340), F(1450), F(1560)]   # pence a pack
    packs = [F(1640), F(1590), F(1550), F(1490), F(1430)]   # millions
    duty = [F(800), F(856), F(905), F(980), F(1050)]        # pence a pack in tax (duty plus VAT)
    taxrev = [d * q / 100 / 1000 for d, q in zip(duty, packs)]  # £ billion
    e = safe(pct(packs[0], packs[4]) / pct(price[0], price[4]), 2)
    t1 = table('Table 1: Cigarettes in the UK, 2020 to 2024: average price of a pack of 20, tax paid per pack and packs sold', ['Year', 'Average price (£)', 'Tax per pack (£)', 'Packs sold (millions)'],
               [[y, '%.2f' % (p / 100), '%.2f' % (d / 100), num(q)] for y, p, d, q in zip(yrs, price, duty, packs)], ILL + ', modelled on HMRC tobacco bulletins')
    fig = svg_chart('Tax revenue from cigarettes in the UK, 2020 to 2024 (£ billion)', [str(y) for y in yrs], [('Tax revenue', [float(r_) for r_ in taxrev])],
                    kind='line', ymin=12, ylabel='£ billion', source=ILL, label_fmt=lambda v: '%.2f' % v)
    for i in range(1, 5): assert taxrev[i] > taxrev[i - 1]

    item(B, fig, 'Price elasticity of demand: calculation', 1650, 'AQA 2019 P1 Q01–Q02 (shape)', 'Tobacco taxes',
         [t1],
         ('Using the data in Extract A (Table 1), calculate the price elasticity of demand for cigarettes between 2020 and 2024. Give your answer to two decimal places.',
          lib.calc2(fmt(e, 2), '%% change in packs sold = (%s − %s) ÷ %s × 100 = %s%%; %% change in price = (%.2f − %.2f) ÷ %.2f × 100 = %s%%; PED = %s'
                    % (num(packs[4]), num(packs[0]), num(packs[0]), fmt(pct(packs[0], packs[4]), 2), price[4] / 100, price[0] / 100, price[0] / 100, fmt(pct(price[0], price[4]), 2), fmt(e, 4)),
                    'the right answer with wrong rounding or a missing minus sign; OR a correct method with a wrong answer (for example using the tax per pack instead of the price, or the ratio upside down)')),
         ('Explain how the data in Extract A show that raising the tax on cigarettes has increased the government\'s tax revenue.',
          ['Tax revenue = tax per pack × packs sold; it rises after a tax increase if the % fall in sales is smaller than the % rise in tax per pack, which happens when demand is price inelastic',
           'Tax per pack rose from £%.2f to £%.2f (+%s%%) between 2020 and 2024' % (duty[0] / 100, duty[4] / 100, fmt(pct(duty[0], duty[4]), 1)),
           'Packs sold fell only from %s million to %s million (%s%%)' % (num(packs[0]), num(packs[4]), fmt(pct(packs[0], packs[4]), 1)),
           'Tax revenue rose every year, from £%sbn to £%sbn (+%s%%)' % (fmt(taxrev[0], 2), fmt(taxrev[4], 2), fmt(pct(taxrev[0], taxrev[4]), 1)),
           'Price rose %s%% while sales fell %s%%: PED about %s, inelastic, because nicotine is addictive and there are few close substitutes' % (fmt(pct(price[0], price[4]), 1), fmt(-pct(packs[0], packs[4]), 1), fmt(e, 2)),
           'Good answers may note that other factors (vaping as a substitute, falling smoking rates, illegal sales) also cut sales, so not all the fall is caused by the tax'],
          'Twins the opening pair of a Paper 1 context. Tax revenue figures are computed from tax per pack × packs sold.'))

    # ---------- 3. YED: eating out and own-brand groceries ----------
    yrs = [2021, 2022, 2023, 2024, 2025]
    inc = [F(1000), F(982), F(968), F(989), F(1012)]            # index of real household disposable income per head (2021 = 100.0)
    meals = [F(412), F(395), F(380), F(399), F(421)]            # meals out per 100 households per week
    own = [F(472), F(498), F(517), F(505), F(491)]              # own-brand share of grocery spending, % x 10
    e = safe(pct(meals[2], meals[4]) / pct(inc[2], inc[4]), 2)
    t1 = table('Table 1: Real household disposable income per head, UK, index (2021 = 100) and meals eaten out, 2021 to 2025', ['Year', 'Real income index', 'Meals out per 100 households per week'],
               [[y, fmt(i_ / 10, 1), num(m)] for y, i_, m in zip(yrs, inc, meals)], ILL + ', modelled on ONS and industry data')
    fig = svg_chart('Supermarket own-brand products as a share of grocery spending, UK, 2021 to 2025 (%)', [str(y) for y in yrs], [('Own-brand share', [float(o / 10) for o in own])],
                    kind='line', ymin=44, ylabel='Per cent of grocery spending', source=ILL, label_fmt=lambda v: '%.1f' % v)

    item(B, fig, 'Income elasticity of demand', 1700, 'AQA 2023 P1 Q01–Q02 (shape)', 'Spending and the cost of living',
         [t1],
         ('Using the data in Extract A (Table 1), calculate the income elasticity of demand for meals eaten out between 2023 and 2025. Give your answer to two decimal places.',
          lib.calc2(fmt(e, 2), '%% change in meals out = (%s − %s) ÷ %s × 100 = %s%%; %% change in real income = (%s − %s) ÷ %s × 100 = %s%%; YED = %s'
                    % (num(meals[4]), num(meals[2]), num(meals[2]), fmt(pct(meals[2], meals[4]), 2), fmt(inc[4] / 10, 1), fmt(inc[2] / 10, 1), fmt(inc[2] / 10, 1), fmt(pct(inc[2], inc[4]), 2), fmt(e, 4)),
                    'the right answer with wrong rounding; OR a correct method with a wrong answer (for example using the change in index points, %s, instead of the percentage change, or the ratio upside down)' % fmt((inc[4] - inc[2]) / 10, 1))),
         ('Explain how the data in Extract A show that supermarket own-brand products are an inferior good.',
          ['An inferior good has negative income elasticity of demand: demand falls as real income rises and rises as real income falls',
           'Real income fell from %s in 2021 to %s in 2023 (%s%%) and own-brand share rose from %s%% to %s%% (+%s percentage points)' % (fmt(inc[0] / 10, 1), fmt(inc[2] / 10, 1), fmt(pct(inc[0], inc[2]), 1), fmt(own[0] / 10, 1), fmt(own[2] / 10, 1), fmt((own[2] - own[0]) / 10, 1)),
           'Real income then rose to %s in 2025 (%s%%) and own-brand share fell back to %s%% (%s percentage points)' % (fmt(inc[4] / 10, 1), fmt(pct(inc[2], inc[4]), 1, True), fmt(own[4] / 10, 1), fmt((own[4] - own[2]) / 10, 1)),
           'So own-brand demand moved in the opposite direction to real income in both periods, which is what negative YED means; by contrast meals out moved with income (YED about %s, a luxury)' % fmt(e, 2),
           'Good answers note the limits: the data is a share of spending, not a quantity; prices (food inflation) changed too, which could cause switching on its own'],
          'Twins the opening pair of a Paper 1 context. The 2022 to 2023 fall in real incomes is the real cost-of-living squeeze; the figures themselves are illustrative.'))

    # ---------- 4. XED: petrol price and car registrations ----------
    yrs = [2021, 2022, 2023, 2024]
    petrol = [F(1330), F(1650), F(1490), F(1420)]       # pence per litre x 10
    pet_cars = [F(7600), F(6800), F(7050), F(7200)]     # hundreds of new petrol cars
    evs = [F(1900), F(2670), F(3150), F(3820)]          # hundreds of new battery electric cars
    x = safe(pct(pet_cars[0], pet_cars[1]) / pct(petrol[0], petrol[1]), 2)
    t1 = table('Table 1: Average UK pump price of unleaded petrol, 2021 to 2024 (pence per litre)', ['Year', 'Price (pence per litre)', 'Change on previous year (%)'],
               [[y, fmt(p / 10, 1), '' if i == 0 else fmt(pct(petrol[i - 1], p), 1, True)] for i, (y, p) in enumerate(zip(yrs, petrol))], ILL + ', modelled on government fuel price data')
    fig = svg_chart('New car registrations in the UK by fuel type, 2021 to 2024 (thousands)', [str(y) for y in yrs],
                    [('Petrol cars', [float(a / 10) for a in pet_cars]), ('Battery electric cars', [float(b / 10) for b in evs])],
                    kind='bar', ylabel='Thousands', source=ILL + ', modelled on SMMT data', label_fmt=lambda v: '%g' % v, show=[(0, 1)])   # 01 reads petrol cars in 2022
    assert all((a / 10).denominator == 1 and (b / 10).denominator == 1 for a, b in zip(pet_cars, evs))

    item(B, fig, 'Cross elasticity of demand', 1720, 'AQA 2019 P1 Q01–Q02 (shape)', 'Petrol prices and the car market',
         [t1],
         ('Using the data in Extract A, calculate the cross elasticity of demand for new petrol cars with respect to the price of petrol between 2021 and 2022. Give your answer to two decimal places.',
          lib.calc2(fmt(x, 2), '%% change in petrol car registrations = (%s − %s) ÷ %s × 100 = %s%%; %% change in petrol price = (%s − %s) ÷ %s × 100 = %s%%; XED = %s'
                    % (num(pet_cars[1] / 10), num(pet_cars[0] / 10), num(pet_cars[0] / 10), fmt(pct(pet_cars[0], pet_cars[1]), 2), fmt(petrol[1] / 10, 1), fmt(petrol[0] / 10, 1), fmt(petrol[0] / 10, 1), fmt(pct(petrol[0], petrol[1]), 2), fmt(x, 4)),
                    'the right answer with wrong rounding or the wrong sign; OR a correct method with a wrong answer (for example the ratio upside down, or battery electric cars used instead of petrol cars)')),
         ('Explain how the data in Extract A show that new petrol cars and petrol are complements, and that battery electric cars are a substitute for petrol cars.',
          ['Complements have a negative XED: a rise in the price of one reduces demand for the other. Substitutes for a good gain sales when the cost of using that good rises',
           'In 2022 the petrol price rose %s%% (%sp to %sp) and petrol car registrations fell %s%% (%s thousand to %s thousand): XED about %s, negative, so complements'
           % (fmt(pct(petrol[0], petrol[1]), 1), fmt(petrol[0] / 10, 1), fmt(petrol[1] / 10, 1), fmt(-pct(pet_cars[0], pet_cars[1]), 1), num(pet_cars[0] / 10), num(pet_cars[1] / 10), fmt(x, 2)),
           'When petrol fell back in 2023 (%s%%) and 2024 (%s%%), petrol car registrations recovered to %s thousand and %s thousand' % (fmt(pct(petrol[1], petrol[2]), 1), fmt(pct(petrol[2], petrol[3]), 1), num(pet_cars[2] / 10), num(pet_cars[3] / 10)),
           'Battery electric registrations rose fastest when petrol rose most: +%s%% in 2022 compared with +%s%% in 2023, consistent with EVs replacing petrol cars when running a petrol car becomes dearer'
           % (fmt(pct(evs[0], evs[1]), 1), fmt(pct(evs[1], evs[2]), 1)),
           'Good answers note the limits: EV sales kept rising when petrol prices fell, so other factors (falling EV prices, more models, the 2030/2035 phase-out rules, company car tax) explain much of the trend'],
          'Twins the opening pair of a Paper 1 context. Petrol did spike in 2022; the figures are illustrative.'))

    # ---------- 5. PES: housing ----------
    yrs = [2019, 2020, 2021, 2022, 2023, 2024]
    hp = [F(2340), F(2500), F(2740), F(2930), F(2860), F(2900)]      # £ hundreds: average new-build price in a region (£000 x 10)
    comp = [F(3120), F(2650), F(3180), F(3260), F(3210), F(3150)]     # completions (tens)
    s_ = safe(pct(comp[0], comp[3]) / pct(hp[0], hp[3]), 2)
    t1 = table('Table 1: Average price of a new-build home in a region of England, 2019 to 2024 (£ thousand)', ['Year', 'Average price (£ thousand)', 'Change on previous year (%)'],
               [[y, fmt(p / 10, 1), '' if i == 0 else fmt(pct(hp[i - 1], p), 1, True)] for i, (y, p) in enumerate(zip(yrs, hp))], ILL + ', modelled on ONS house price data')
    perms = [36100, 33900, 35200, 34800, 30200, 28900]
    fig = svg_chart('New homes completed and planning permissions granted in the region, 2019 to 2024', [str(y) for y in yrs],
                    [('Completions', [float(c * 10) for c in comp]), ('Planning permissions granted', [float(x) for x in perms])],
                    kind='line', ymin=20000, ylabel='Number of homes', source=ILL, label_fmt=lambda v: num(int(v)), show=[(0, 3)])   # 01 reads completions in 2022

    item(B, fig, 'Price elasticity of supply: calculation', 1740, 'AQA 2024 P1 Q01–Q02 (shape)', 'Housing supply',
         [t1],
         ('Using the data in Extract A, calculate the price elasticity of supply of new-build homes in the region between 2019 and 2022. Give your answer to two decimal places.',
          lib.calc2(fmt(s_, 2), '%% change in completions = (%s − %s) ÷ %s × 100 = %s%%; %% change in price = (%s − %s) ÷ %s × 100 = %s%%; PES = %s'
                    % (num(comp[3] * 10), num(comp[0] * 10), num(comp[0] * 10), fmt(pct(comp[0], comp[3]), 2), fmt(hp[3] / 10, 1), fmt(hp[0] / 10, 1), fmt(hp[0] / 10, 1), fmt(pct(hp[0], hp[3]), 2), fmt(s_, 4)),
                    'the right answer with wrong rounding; OR a correct method with a wrong answer (for example using planning permissions instead of completions, or the ratio upside down)')),
         ('Explain how the data in Extract A show that the supply of new homes in the region is price inelastic.',
          ['Supply is price inelastic when the % change in quantity supplied is smaller than the % change in price (PES between 0 and 1)',
           'Between 2019 and 2022 the average price rose from £%sk to £%sk (+%s%%) but completions rose only from %s to %s (+%s%%): PES about %s'
           % (fmt(hp[0] / 10, 1), fmt(hp[3] / 10, 1), fmt(pct(hp[0], hp[3]), 1), num(comp[0] * 10), num(comp[3] * 10), fmt(pct(comp[0], comp[3]), 1), fmt(s_, 2)),
           'Prices kept rising in 2021 (+%s%%) and 2022 (+%s%%) yet completions barely changed after 2021, staying close to %s to %s a year' % (fmt(pct(hp[1], hp[2]), 1), fmt(pct(hp[2], hp[3]), 1), num(comp[5] * 10), num(comp[3] * 10)),
           'Planning permissions fell from %s to %s' % (num(perms[0]), num(perms[-1])) + ', so the land with permission to build, not price, limits supply: a reason for inelastic supply',
           'Good answers note that 2020 completions fell for reasons other than price (building sites closed in the pandemic) and that building takes time, so supply responds with a lag'],
          'Twins the opening pair of a Paper 1 context (2024 P1 Context 1 also had inelastic housing supply, for students, which this does not copy).'))

    fig = None   # two tables, no figure
    # ---------- 6. A firm vs the market: PED and total revenue ----------
    yrs = ['2023', '2024']
    mk_p, mk_q = [F(340), F(374)], [F(9500), F(9120)]          # market average price of a takeaway coffee (pence) and cups (millions)
    ch_p, ch_q = [F(320), F(368)], [F(860), F(688)]            # one chain (pence, millions)
    tr0, tr1 = ch_p[0] * ch_q[0] / 100, ch_p[1] * ch_q[1] / 100   # £ million
    d = safe(pct(tr0, tr1), 1)
    ped_m, ped_c = pct(mk_q[0], mk_q[1]) / pct(mk_p[0], mk_p[1]), pct(ch_q[0], ch_q[1]) / pct(ch_p[0], ch_p[1])
    assert abs(ped_m) < 1 < abs(ped_c)
    t1 = table('Table 1: The UK market for takeaway coffee, 2023 and 2024', ['Year', 'Average price of a cup (£)', 'Cups sold (millions)'],
               [[y, '%.2f' % (p / 100), num(q)] for y, p, q in zip(yrs, mk_p, mk_q)], ILL)
    t2 = table('Table 2: BeanCo, a chain of coffee shops, 2023 and 2024', ['Year', 'Price of a cup (£)', 'Cups sold (millions)'],
               [[y, '%.2f' % (p / 100), num(q)] for y, p, q in zip(yrs, ch_p, ch_q)], ILL)
    item(B, fig, 'PED and total revenue', 1790, 'AQA 2024 P1 Q01–Q02 (shape)', 'The takeaway coffee market',
         [t1, t2],
         ('Using the data in Extract A (Table 2), calculate the percentage change in BeanCo\'s total revenue from coffee between 2023 and 2024. Give your answer to one decimal place.',
          lib.calc2('%s%% (a fall)' % fmt(d, 1), 'revenue 2023 = £%.2f × %s million = £%s million; 2024 = £%.2f × %s million = £%s million; (%s − %s) ÷ %s × 100 = %s%%'
                    % (ch_p[0] / 100, num(ch_q[0]), big(tr0, 1), ch_p[1] / 100, num(ch_q[1]), big(tr1, 1), big(tr1, 1), big(tr0, 1), big(tr0, 1), fmt(d, 3)),
                    'the right answer with wrong rounding or without the %% sign; OR a correct method with a wrong answer (for example adding the %% changes in price and quantity: %s%% and %s%% added give %s%%)'
                    % (fmt(pct(ch_p[0], ch_p[1]), 1, True), fmt(pct(ch_q[0], ch_q[1]), 1), fmt(pct(ch_p[0], ch_p[1]) + pct(ch_q[0], ch_q[1]), 1)))),
         ('Explain how the data in Extract A show that the demand for one firm\'s coffee is more price elastic than the demand for takeaway coffee as a whole.',
          ['PED measures how far quantity demanded responds to a change in price; the more substitutes, the more elastic demand',
           'For the market, price rose %s%% (£%.2f to £%.2f) and cups sold fell %s%%: PED about %s, inelastic' % (fmt(pct(mk_p[0], mk_p[1]), 1), mk_p[0] / 100, mk_p[1] / 100, fmt(-pct(mk_q[0], mk_q[1]), 1), fmt(ped_m, 2)),
           'For BeanCo, price rose %s%% (£%.2f to £%.2f) and cups sold fell %s%%: PED about %s, elastic' % (fmt(pct(ch_p[0], ch_p[1]), 1), ch_p[0] / 100, ch_p[1] / 100, fmt(-pct(ch_q[0], ch_q[1]), 1), fmt(ped_c, 2)),
           'So BeanCo\'s revenue fell (by %s%%) after its price rise, while market spending rose from £%sm to £%sm' % (fmt(-d, 1), big(mk_p[0] * mk_q[0] / 100, 0), big(mk_p[1] * mk_q[1] / 100, 0)),
           'Why: other chains\' coffee is a close substitute for BeanCo\'s, but there are few substitutes for takeaway coffee as a whole; BeanCo also raised its price by more than the market average, so its cups became relatively dearer',
           'Good answers note that only two years are shown and other factors (quality, new shops, rivals\' offers) may have changed'],
          'A-grade twin of the opening pair: 01 needs two revenue figures first (like the two-step 2024 P1 Q01).'))
