"""Production, costs and revenue: Paper 1 Section A opening pairs, 01 (2 marks) and 02 (4 marks) on one Extract A.

Real shapes: 01 twins the 2-mark calculations of AQA 2023 P1 Q01 (index number), Nov 2021 P1 Q01 (profit from a
margin), 2019 P1 Q01 (percentage change) and 2025 P1 Q01 (share of a total), applied to spec points 4.1.4.1 to 4.1.4.8,
including the ones no paper has set (labour productivity, average product and costs from a table, specialisation).
02 twins the 4-mark "Explain how the data in Extract A show that ..." (2024 P1 Q02, Nov 2021 P1 Q02). All data is
Areté illustrative data and says so. Every figure quoted in a scheme is computed here, and the rounding is checked
to sit away from a .5 boundary. Every Figure is a drawn chart."""
from fractions import Fraction as F
from core import pct, fmt, money, num, lib, svg_chart
from t_el_data import safe, table, READ

T = 'Production, costs and revenue'
note = lib.note
ILL = 'Source: Areté illustrative data'
EXPL = ('Leith writes the answer by hand; Claude or Codex marks it. 01 is point-marked (2 for the right answer to the accuracy asked; 1 for a slip). '
        '02 gets one exact mark from the level descriptors (no ticking rows). The 0-mark rows are AQA-style indicative content. ')

def item(B, diagram, sub, rating, src, title, figs, p01, p02):
    q = title + '\n\nStudy Extract A and then answer both parts which follow.\n\nExtract A\n\n' + '\n\n'.join(figs)
    assert diagram and 'Figure 1' in p01[0] + p02[0]
    B.exam(T, sub, q, parts=[('01', p01[0], p01[1]), ('02', p02[0], lib.L4() + [note(x) for x in p02[1]] + [note(READ)])],
           source=src, rating=rating, explanation=EXPL + p02[2], tpl='pc_data', detail='Section A · Extract A (01 and 02)', diagram=diagram)

def register(B):
    # ---------- 1. A car plant: productivity index (01) and economies of scale (02) ----------
    yrs = [2020, 2021, 2022, 2023, 2024]
    cars = [F(212000), F(236000), F(281000), F(318000), F(342000)]
    staff = [F(5300), F(5450), F(5900), F(6150), F(6200)]
    avc = [F(18400), F(17600), F(16300), F(15500), F(15200)]          # £ per car
    opw = [c / s for c, s in zip(cars, staff)]
    idx = safe(opw[4] / opw[0] * 100, 1)
    t1 = table('Table 1: Cars made and workers employed at a UK car plant, 2020 to 2024', ['Year', 'Cars made', 'Workers'],
               [[y, num(c), num(s)] for y, c, s in zip(yrs, cars, staff)], ILL)
    fig = svg_chart('Average cost of making a car at the plant, 2020 to 2024 (£)', [str(y) for y in yrs], [('Average cost', [float(a) for a in avc])],
                    kind='line', ymin=14000, ylabel='£ per car', source=ILL, label_fmt=lambda v: num(int(v)))
    assert all(a > b for a, b in zip(avc, avc[1:])) and all(a < b for a, b in zip(cars, cars[1:]))
    item(B, fig, 'Productivity', 1640, 'AQA 2023 P1 Q01–Q02 (shape)', 'A car plant',
         [t1],
         ('Using the data in Extract A (Table 1), calculate an index of output per worker at the plant for 2024, using 2020 as the base year (2020 = 100). Give your answer to one decimal place.',
          lib.calc2(fmt(idx, 1), 'output per worker 2020 = %s ÷ %s = %s; 2024 = %s ÷ %s = %s; index = %s ÷ %s × 100 = %s'
                    % (num(cars[0]), num(staff[0]), fmt(opw[0], 3), num(cars[4]), num(staff[4]), fmt(opw[4], 3), fmt(opw[4], 3), fmt(opw[0], 3), fmt(opw[4] / opw[0] * 100, 3)),
                    'the right method with a rounding slip or a slip in one division; OR the index of total output (%s) instead of output per worker; OR the percentage change (%s%%) instead of the index'
                    % (fmt(cars[4] / cars[0] * 100, 1), fmt(idx - 100, 1)))),
         ('Explain how the data in Extract A (Table 1 and Figure 1) show that the plant has benefited from economies of scale.',
          ['Economies of scale: long-run average cost falls as the scale of output rises',
           'Output rose every year, from %s to %s cars (+%s%%)' % (num(cars[0]), num(cars[4]), fmt(pct(cars[0], cars[4]), 1)),
           'Average cost fell every year, from £%s to £%s a car (%s%%), so the rise in scale came with lower unit costs' % (num(avc[0]), num(avc[4]), fmt(pct(avc[0], avc[4]), 1)),
           'Output per worker rose from %s to %s cars (index %s): technical economies such as more automated lines and greater specialisation of labour' % (fmt(opw[0], 1), fmt(opw[4], 1), fmt(idx, 1)),
           'The fall in average cost slowed (£%s in 2021–22, £%s in 2023–24) as output grew: the plant may be nearing its minimum efficient scale' % (num(avc[1] - avc[2]), num(avc[3] - avc[4])),
           'Good answers note that the data cannot prove the cause: cheaper inputs or new technology (an inward shift of the whole LRAC curve) could also lower average cost'],
          'Twins the opening pair of a Paper 1 context: 01 an index calculation, 02 explain how the data show a claim.'))

    # ---------- 2. A bakery: average product (01) and diminishing marginal returns (02) ----------
    mp = [110, 160, 210, 170, 120, 80, 45]
    tp = [sum(mp[:k + 1]) for k in range(len(mp))]
    wage = 96
    ap6 = safe(F(tp[5], 6), 1)
    mcl = [F(wage * 100, m) for m in mp]          # pence per loaf
    t1 = '\n'.join(['Table 1: Loaves baked per day at a bakery with one oven, by number of bakers employed', '',
                    'Bakers         | ' + ' | '.join('%5d' % (k + 1) for k in range(len(tp))),
                    'Loaves per day | ' + ' | '.join('%5s' % num(t) for t in tp), '', ILL + '. Each baker is paid £%d a day' % wage])
    fig = svg_chart('Marginal cost of a loaf: the wage of each extra baker divided by the extra loaves they produce (pence)', [ORD(k + 1) for k in range(len(mp))],
                    [('Marginal cost', [float(m) for m in mcl])], kind='bar', ylabel='Pence per loaf', source=ILL, label_fmt=lambda v: '%.1f' % v, show=[(0, 2)])   # the lowest, quoted in 02
    assert all(mp[k] > mp[k - 1] for k in (1, 2)) and all(mp[k] < mp[k - 1] for k in range(3, 7))
    item(B, fig, 'Diminishing marginal returns', 1620, 'AQA 2019 P1 Q01–Q02 (shape)', 'A bakery',
         [t1],
         ('Using the data in Extract A (Table 1), calculate the average product of labour when 6 bakers are employed. Give your answer to one decimal place.',
          lib.calc2('%s loaves per baker' % fmt(ap6, 1), 'average product = total output ÷ workers = %s ÷ 6 = %s' % (num(tp[5]), fmt(F(tp[5], 6), 3)),
                    'the right method with a rounding slip; OR the marginal product of the 6th baker (%d) instead; OR the average for 5 or 7 bakers (%s or %s)'
                    % (mp[5], fmt(F(tp[4], 5), 1), fmt(F(tp[6], 7), 1)))),
         ('Explain how the data in Extract A (Table 1 and Figure 1) show that the bakery is subject to diminishing marginal returns.',
          ['Diminishing marginal returns: in the short run, with at least one factor fixed (one oven), adding more of a variable factor eventually adds less and less to output',
           'From Table 1 the extra loaves from each baker are %s: they rise up to the 3rd baker, then fall from the 4th' % ', '.join(str(m) for m in mp),
           'Figure 1 shows the other side of this: marginal cost falls to %s p for the 3rd baker, then rises to %s p for the 7th, because each extra baker costs £%d but adds fewer loaves' % (fmt(mcl[2], 1), fmt(mcl[6], 1), wage),
           'The reason is the fixed oven: bakers start to queue for it, so the variable factor has less of the fixed factor to work with',
           'Total output still rises with every baker (to %s loaves), so diminishing marginal returns is not the same as falling total output' % num(tp[6]),
           'Good answers link the falling marginal product to the rising part of the short-run MC curve, and note that a second oven (the long run) would change the picture'],
          'Twins the opening pair: 01 a calculation from a table (spec 4.1.4.4, never set), 02 explain how the data show a claim.'))

    # ---------- 3. Solar panels: % difference in average cost (01) and MES and market structure (02) ----------
    cap = [50, 100, 200, 400, 800, 1600]
    ac = [F(184), F(152), F(129), F(117), F(117), F(122)]
    market = 900
    d = safe(-pct(ac[0], ac[3]), 1)
    t1 = table('Table 1: UK demand for a type of solar panel and number of UK makers, 2023 to 2025', ['Year', 'Panels bought (thousands)', 'UK makers'],
               [[2023, num(810), 4], [2024, num(860), 3], [2025, num(market), 3]], ILL)
    fig = svg_chart('Long-run average cost of a solar panel by size of factory (£ per panel)', ['%s' % num(c) for c in cap],
                    [('Average cost', [float(a) for a in ac])], kind='line', ymin=100, ylabel='£ per panel', source=ILL, xlabel='Factory capacity (thousand panels a year)',
                    label_fmt=lambda v: '%g' % v, show=[(0, 3)])   # 01 reads the 400 thousand value
    mes = cap[ac.index(min(ac))]
    assert mes == 400 and ac.count(min(ac)) == 2
    item(B, fig, 'Economies of scale', 1720, 'AQA 2019 P1 Q01–Q02 (shape)', 'Solar panels',
         [t1],
         ('Using the data in Extract A (Figure 1), calculate the percentage by which average cost in a factory making 400 thousand panels a year is lower than in one making 50 thousand. Give your answer to one decimal place.',
          lib.calc2('%s%% lower' % fmt(d, 1), '(%s − %s) ÷ %s × 100 = %s%%' % (ac[0], ac[3], ac[0], fmt(F(ac[0] - ac[3]) * 100 / ac[0], 3)),
                    'the right method with a rounding slip; OR dividing by the lower cost (%s%%); OR the fall in pounds (£%s) only' % (fmt(F(ac[0] - ac[3]) * 100 / ac[3], 1), ac[0] - ac[3]))),
         ('Explain how the data in Extract A (Table 1 and Figure 1) show that the market for these solar panels is likely to be supplied by only a few firms.',
          ['Minimum efficient scale (MES) is the lowest output at which long-run average cost is at its lowest',
           'Figure 1: average cost falls from £%s to £%s as capacity rises from %s to %s thousand panels, is flat to %s thousand, then rises to £%s (diseconomies of scale)' % (ac[0], ac[3], cap[0], mes, num(cap[4]), ac[5]),
           'So the MES is about %s thousand panels a year, while UK demand in 2025 is %s thousand (Table 1): only about %s firms can produce at the MES' % (mes, market, fmt(F(market, mes), 1)),
           'A smaller firm faces much higher costs (£%s a panel at %s thousand, %s%% more than at the MES), so it cannot compete on price: a barrier to entry' % (ac[0], cap[0], fmt(pct(ac[3], ac[0]), 1)),
           'This is consistent with only 3 UK makers (Table 1), down from 4 in 2023: firms that cannot reach the MES leave or merge',
           'Good answers note limits: imports, firms selling abroad as well, or a firm making several products could change the conclusion'],
          'Twins the opening pair: 01 a percentage difference read from a figure, 02 explain how the data show a claim (MES, spec 4.1.4.5).'))

    # ---------- 4. Coffee shops: profit from a margin (01) and the role of profit (02) ----------
    yrs = [2019, 2020, 2021, 2022, 2023, 2024]
    margin = [F(184, 10), F(171, 10), F(152, 10), F(126, 10), F(108, 10), F(94, 10)]
    outlets = [F(3100), F(3550), F(4300), F(5200), F(5900), F(6250)]
    rev = F(312)                # £ million
    prof = safe(rev * margin[5] / 100, 1)
    chains = [24, 27, 33, 38, 41, 42]
    t1 = table('Table 1: Coffee shop chains and outlets in the UK, 2019 to 2024', ['Year', 'Chains', 'Outlets'], [[y, c, num(o)] for y, c, o in zip(yrs, chains, outlets)], ILL)
    fig = svg_chart('Average profit of UK coffee shop chains as a percentage of their revenue, 2019 to 2024', [str(y) for y in yrs],
                    [('Profit margin', [float(m) for m in margin])], kind='line', ymin=0, ylabel='Per cent of revenue', source=ILL, label_fmt=lambda v: '%.1f' % v)
    assert all(a > b for a, b in zip(margin, margin[1:])) and all(a < b for a, b in zip(outlets, outlets[1:]))
    item(B, fig, 'Profit', 1680, 'AQA Nov 2021 P1 Q01–Q02 (shape)', 'Coffee shops',
         [t1],
         ('A coffee shop chain had revenue of £%s million in 2024 and made the average profit margin shown in Extract A (Figure 1). Calculate its profit in 2024. Give your answer in £ million to one decimal place.' % num(rev),
          lib.calc2('£%s million' % fmt(prof, 1), '£%s million × %s%% = £%s million' % (num(rev), fmt(margin[5], 1), fmt(rev * margin[5] / 100, 3)),
                    'the right method with a rounding slip or a missing £ million; OR the right method with the 2019 margin (£%s million)' % fmt(rev * margin[0] / 100, 1))),
         ('Explain how the data in Extract A (Table 1 and Figure 1) illustrate the role of profit in allocating resources in a market economy.',
          ['Profit is a signal and an incentive: high (supernormal) profit shows consumers want more of a good and attracts resources into the market',
           'In 2019 the average profit margin was %s%%, a sign of supernormal profit' % fmt(margin[0], 1),
           'Outlets rose every year, from %s to %s (+%s%%): the number of chains rose from %d to %d as new firms entered, and existing chains expanded, moving labour and capital into coffee shops' % (num(outlets[0]), num(outlets[5]), fmt(pct(outlets[0], outlets[5]), 1), chains[0], chains[5]),
           'As supply grew, competition cut prices and each shop\'s share of customers, so the margin fell every year to %s%% in 2024' % fmt(margin[5], 1),
           'This is the process that, with free entry, pushes profit towards normal profit in the long run',
           'Good answers note the data shows correlation: rising costs (rents, wages, coffee beans) could also have cut margins'],
          'Twins the opening pair: 01 profit from a margin (Nov 2021 P1 Q01 did this for drug development), 02 explain how the data illustrate a role of profit (spec 4.1.4.7).'))

    # ---------- 5. Recorded music: share of a total (01) and creative destruction (02) ----------
    yrs = [2014, 2016, 2018, 2020, 2022, 2024]
    physical = [F(5450), F(4280), F(3190), F(2380), F(2210), F(2050)]   # tenths of £ million, so the chart shows whole £ million
    stream = [F(1560), F(3180), F(5420), F(7350), F(9210), F(10840)]
    share = safe(stream[5] / (stream[5] + physical[5]) * 100, 1)
    shops = [F(1200), F(1010), F(820), F(640), F(590), F(560)]
    jobs = [F(98, 10), F(83, 10), F(67, 10), F(52, 10), F(48, 10), F(45, 10)]
    t1 = table('Table 1: Specialist music shops in the UK and the people they employ, 2014 to 2024', ['Year', 'Shops', 'Jobs (thousands)'],
               [[y, num(s), fmt(j, 1)] for y, s, j in zip(yrs, shops, jobs)], ILL)
    m10 = lambda v: F(v, 10)
    fig = svg_chart('UK recorded music revenue by format, 2014 to 2024 (£ million)', [str(y) for y in yrs],
                    [('Physical (CDs and vinyl)', [float(m10(p)) for p in physical]), ('Streaming', [float(m10(s)) for s in stream])],
                    kind='line', ymin=0, ylabel='£ million', source=ILL, label_fmt=lambda v: num(int(v)))
    item(B, fig, 'Technological change', 1700, 'AQA 2025 P1 Q01–Q02 (shape)', 'Recorded music',
         [t1],
         ('Using the data in Extract A (Figure 1), calculate streaming revenue as a percentage of total recorded music revenue in 2024. Give your answer to one decimal place.',
          lib.calc2('%s%%' % fmt(share, 1), '%s ÷ (%s + %s) × 100 = %s ÷ %s × 100 = %s%%' % (num(int(m10(stream[5]))), num(int(m10(stream[5]))), num(int(m10(physical[5]))), num(int(m10(stream[5]))), num(int(m10(stream[5] + physical[5]))), fmt(share, 3)),
                    'the right method with a rounding slip; OR streaming as a percentage of physical revenue (%s%%)' % fmt(stream[5] / physical[5] * 100, 1))),
         ('Explain how the data in Extract A (Table 1 and Figure 1) illustrate the process of creative destruction.',
          ['Creative destruction (Schumpeter): innovation creates new products, firms and markets and in doing so destroys old ones; resources move from the old to the new',
           'Figure 1: streaming revenue rose from £%s million to £%s million, overtaking physical sales in %s' % (num(int(m10(stream[0]))), num(int(m10(stream[5]))), next(y for y, p, s in zip(yrs, physical, stream) if s > p)),
           'Physical revenue fell from £%s million to £%s million (%s%%): the old product is being destroyed' % (num(int(m10(physical[0]))), num(int(m10(physical[5]))), fmt(pct(physical[0], physical[5]), 1)),
           'Table 1: specialist shops fell from %s to %s (%s%%): firms close, and jobs fell from %s thousand to %s thousand, so labour and premises must move to other uses' % (num(shops[0]), num(shops[5]), fmt(pct(shops[0], shops[5]), 1), fmt(jobs[0], 1), fmt(jobs[5], 1)),
           'Total revenue grew from £%s million to £%s million: the new market more than replaced the old, the "creative" side of the process' % (num(int(m10(stream[0] + physical[0]))), num(int(m10(stream[5] + physical[5])))),
           'Good answers note that the decline of physical sales slowed after 2020 (a niche vinyl market survives), and that the gains and losses fall on different firms and workers'],
          'Twins the opening pair: 01 a share of a total, 02 explain how the data illustrate creative destruction (spec 4.1.4.8, never set as a data question).'))

    # ---------- 6. A furniture workshop: % change in productivity (01) and the division of labour (02) ----------
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    output = [F(372), F(368), F(380), F(452), F(530), F(548)]          # chairs a month
    workers = [F(12), F(12), F(12), F(12), F(13), F(13)]
    absence = [F(21, 10), F(23, 10), F(20, 10), F(26, 10), F(34, 10), F(41, 10)]
    opw = [o / w for o, w in zip(output, workers)]
    ch = safe(pct(opw[2], opw[5]), 1)
    t1 = table('Table 1: A furniture workshop, January to June 2025. In April each worker stopped making whole chairs and began to do one stage of the work (cutting, joining, sanding or finishing)',
               ['Month', 'Chairs made', 'Workers'], [[m, num(o), num(w)] for m, o, w in zip(months, output, workers)], ILL)
    fig = svg_chart('Share of working days lost to sickness absence at the workshop, January to June 2025 (%)', months, [('Absence', [float(a) for a in absence])],
                    kind='bar', ylabel='Per cent of working days', source=ILL, label_fmt=lambda v: '%.1f' % v, show=[(0, 2)])   # March, quoted in 02
    item(B, fig, 'Specialisation and the division of labour', 1600, 'AQA 2019 P1 Q01–Q02 (shape)', 'The division of labour in a workshop',
         [t1],
         ('Using the data in Extract A (Table 1), calculate the percentage change in output per worker between March and June 2025. Give your answer to one decimal place.',
          lib.calc2('%s%%' % fmt(ch, 1, True), 'output per worker March = %s ÷ %s = %s; June = %s ÷ %s = %s; (%s − %s) ÷ %s × 100 = %s%%'
                    % (num(output[2]), num(workers[2]), fmt(opw[2], 3), num(output[5]), num(workers[5]), fmt(opw[5], 3), fmt(opw[5], 3), fmt(opw[2], 3), fmt(opw[2], 3), fmt(pct(opw[2], opw[5]), 3)),
                    'the right method with a rounding slip; OR the percentage change in total output (%s%%) instead of output per worker' % fmt(pct(output[2], output[5]), 1))),
         ('Explain how the data in Extract A (Table 1 and Figure 1) show both an advantage and a disadvantage of the division of labour.',
          ['The division of labour splits production into separate tasks, each done by different workers',
           'Advantage: output per worker rose from %s chairs a month in March to %s in June (%s%%) once each worker did one stage: practice, no time lost switching tasks, specialist tools'
           % (fmt(opw[2], 1), fmt(opw[5], 1), fmt(ch, 1, True)),
           'Total output rose from %s to %s chairs a month, while the workforce rose only from %s to %s' % (num(output[2]), num(output[5]), num(workers[2]), num(workers[5])),
           'Disadvantage: Figure 1 shows sickness absence rose from %s%% of days in March to %s%% in June: repetitive work can lower motivation and raise absence' % (fmt(absence[2], 1), fmt(absence[5], 1)),
           'If one stage stops (one absent sander), the whole line can stop: interdependence',
           'Good answers note the short period and that other changes (new orders, the 13th worker) may also explain the data'],
          'Twins the opening pair: 01 a percentage change in productivity (spec 4.1.4.1, never set), 02 explain how the data show both sides of the division of labour (4.1.4.2).'))

def ORD(n):
    return '%d%s' % (n, {1: 'st', 2: 'nd', 3: 'rd'}.get(n if n < 20 else n % 10, 'th'))
