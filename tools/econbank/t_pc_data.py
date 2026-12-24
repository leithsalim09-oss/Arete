"""Production, costs and revenue: Paper 1 Section A opening pairs, 01 (2 marks) and 02 (4 marks) on one Extract A.

Real shapes: 01 twins the 2-mark calculations of AQA 2023 P1 Q01 (index number), Nov 2021 P1 Q01 (profit from a
margin), 2019 P1 Q01 (percentage change) and 2025 P1 Q01 (share of a total), applied to spec points 4.1.4.1 to 4.1.4.8,
including the ones no paper has set (labour productivity, average product and costs from a table, specialisation).
02 twins the 4-mark "Explain how the data in Extract A show that ..." (2024 P1 Q02, Nov 2021 P1 Q02). Four of the six
use real data, checked at the source on 24 December 2026; the bakery and the workshop are worked examples and say so. Every figure quoted in a scheme is computed here, and the rounding is checked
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
    # ---------- 1. US dairy farms: an index of a share (01) and economies of scale (02) ----------
    USDA = 'Source: US Department of Agriculture'
    farms = [F(94050), F(37667)]                # 1997 and 2017, all farms with 10 cows or more
    large = [F(878), F(1953)]                   # of these, 1 000 cows or more
    share = [l / f * 100 for l, f in zip(large, farms)]
    idx = safe(share[1] / share[0] * 100, 1)
    cost = [F(3354, 100), F(2777, 100), F(2368, 100), F(2085, 100)]
    t1 = table('Table 1: Dairy farms in the United States', ['Measure', '1997', '2017'],
               [['All farms', num(farms[0]), num(farms[1])], ['Large farms', num(large[0]), num(large[1])], ['Cows on them', '17.5%', '55.2%']],
               USDA + '. Large farms have 1 000 cows or more. The last row is the share of all cows that are on large farms')
    fig = svg_chart('Average cost of 100 pounds (45 kg) of milk in the United States by size of herd, 2016 (US$)', ['10–49', '50–99', '100–199', '200–499'], [('Average cost', [float(c) for c in cost])],
                    kind='bar', ymin=0, ylabel='US$', source=USDA, xlabel='Cows on the farm', label_fmt=lambda v: '%.2f' % v)
    assert all(a > b for a, b in zip(cost, cost[1:]))
    item(B, fig, 'Economies of scale', 1640, 'AQA 2023 P1 Q01–Q02 (shape)', 'Fewer farms, more cows',
         [t1],
         ('Using the data in Extract A (Table 1), calculate an index of the share of dairy farms that were large in 2017, using 1997 as the base year (1997 = 100). Give your answer to one decimal place.',
          lib.calc2(fmt(idx, 1), 'share in 1997 = %s ÷ %s = %s%%; in 2017 = %s ÷ %s = %s%%; index = %s ÷ %s × 100 = %s'
                    % (num(large[0]), num(farms[0]), fmt(share[0], 3), num(large[1]), num(farms[1]), fmt(share[1], 3), fmt(share[1], 3), fmt(share[0], 3), fmt(idx, 2)),
                    'the right method with a rounding slip or a slip in one division; OR the index of the number of large farms (%s) instead of their share; OR the percentage change (%s%%) instead of the index'
                    % (fmt(large[1] / large[0] * 100, 1), fmt(idx - 100, 1)))),
         ('Explain how the data in Extract A (Table 1 and Figure 1) show that there are economies of scale in dairy farming.',
          ['Economies of scale: long-run average cost falls as the scale of output rises',
           'Figure 1: 100 pounds of milk cost $%s on farms with 10 to 49 cows and $%s on those with 200 to 499, %s%% less' % (fmt(cost[0], 2), fmt(cost[3], 2), fmt(-pct(cost[0], cost[3]), 1)),
           'A milking parlour, machines and a manager cost much the same for 100 cows as for 50, so the fixed cost of each litre is lower on a larger farm (technical and managerial economies)',
           'Table 1 fits this: farms with 1 000 cows or more had 17.5% of all cows in 1997 and 55.2% in 2017',
           'Small farms with higher costs could not earn a normal profit at the market price and left: the number of farms fell from %s to %s' % (num(farms[0]), num(farms[1])),
           'Good answers note that the fall in cost becomes smaller from one size to the next ($%s, then $%s, then $%s), and that new technology or better managers on large farms may explain part of it' % tuple(fmt(cost[k] - cost[k + 1], 2) for k in range(3))],
          'Real data, checked 24 Dec 2026: USDA Economic Research Service, Scale economies provide advantages to large dairy farms, 2020. Twins the opening pair of a Paper 1 context: 01 an index calculation, 02 explain how the data show a claim.'))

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

    # ---------- 3. Beef plants: a percentage difference (01) and minimum efficient scale (02) ----------
    cap = [175, 300, 425, 850, 1100, 1350]     # thousand cattle a year
    ac = [F(1307, 10), F(1107, 10), F(100), F(85), F(807, 10), F(786, 10)]
    d = safe(-pct(ac[0], ac[5]), 1)
    t1 = table('Table 1: Beef plants in the United States (% of all cattle)', ['Handled by', 'Earlier', 'Later'],
               [['Largest plants', '34 (1992)', '63 (1997)'], ['Largest firms', 'under 40 (around 1980)', 'nearly 80 (around 2000)']],
               USDA + '. Largest plants: over 1 million cattle a year. Largest firms: the four largest, steers and heifers only')
    fig = svg_chart('Average cost of preparing beef in the United States by size of plant, 1992 (425 thousand cattle a year = 100)', [num(F(c)) for c in cap],
                    [('Average cost', [float(a) for a in ac])], kind='line', ymin=60, ylabel='Index', source=USDA, xlabel='Size of plant (thousand cattle a year)',
                    label_fmt=lambda v: '%.1f' % v)
    item(B, fig, 'Economies of scale', 1720, 'AQA 2019 P1 Q01–Q02 (shape)', 'Four firms and a million cattle',
         [t1],
         ('Using the data in Extract A (Figure 1), calculate the percentage by which average cost in a plant that handles 1 350 thousand cattle a year is lower than in one that handles 175 thousand. Give your answer to one decimal place.',
          lib.calc2('%s%% lower' % fmt(d, 1), '(%s − %s) ÷ %s × 100 = %s%%' % (fmt(ac[0], 1), fmt(ac[5], 1), fmt(ac[0], 1), fmt(d, 2)),
                    'the right method with a rounding slip; OR dividing by the lower cost (%s%%); OR the fall in index points (%s) only' % (fmt(pct(ac[5], ac[0]), 1), fmt(ac[0] - ac[5], 1)))),
         ('Explain how the data in Extract A (Table 1 and Figure 1) show that the market for beef is likely to be supplied by only a few firms.',
          ['Minimum efficient scale (MES) is the lowest output at which long-run average cost is at its lowest',
           'Figure 1: average cost falls all the way, from %s to %s, as plants grow from 175 to 1 350 thousand cattle a year. Most of the fall comes before 850 thousand' % (fmt(ac[0], 1), fmt(ac[5], 1)),
           'So the MES is very large, and there is room for only a limited number of such plants in one country',
           'A small plant has much higher costs (%s%% above the largest), so it cannot compete on price: a barrier to entry' % fmt(pct(ac[5], ac[0]), 1),
           'Table 1: plants with over 1 million cattle raised their share from 34% to 63% in only five years, and the four largest firms from under 40% to nearly 80% in about twenty',
           'Good answers note limits: these costs leave out the cattle themselves, which are most of the total cost, so the difference in the final price is small, and one firm may own several plants'],
          'Real data, checked 24 Dec 2026: USDA Economic Research Service, Consolidation in U.S. meatpacking, 2000 (its estimate from census data; slaughter and cutting costs only). Twins the opening pair: 01 a percentage difference read from a figure, 02 explain how the data show a claim (MES, spec 4.1.4.5).'))

    # ---------- 4. A pub company: profit from a margin (01) and the role of profit (02) ----------
    yrs = [1995, 2005, 2015, 2022, 2025]
    pubs = [110, 655, 951, 852, 794]
    sales = [F(68536, 1000), F(809861, 1000), F(1513923, 1000), F(1740477, 1000), F(2127524, 1000)]     # £ million
    pbt = [F(9713, 1000), F(47177, 1000), F(77798, 1000), F(-30448, 1000), F(81445, 1000)]
    margin = [F(round(p / v * 1000), 10) for p, v in zip(pbt, sales)]
    rev = F(2400)
    prof = safe(rev * margin[4] / 100, 1)
    JDW = 'Source: J D Wetherspoon plc, 2025'
    t1 = table('Table 1: The pub company J D Wetherspoon', ['Year', 'Pubs', 'Sales (£ million)'], [[y, p, num(F(round(v)))] for y, p, v in zip(yrs, pubs, sales)], JDW)
    fig = svg_chart('Profit of J D Wetherspoon before tax as a percentage of its sales', [str(y) for y in yrs],
                    [('Profit margin', [float(m) for m in margin])], kind='bar', ymin=-5, ylabel='Per cent of sales', source=JDW, label_fmt=lambda v: ('%.1f' % v).replace('-', '−'))
    item(B, fig, 'Profit', 1680, 'AQA Nov 2021 P1 Q01–Q02 (shape)', 'The rise and fall of a pub chain',
         [t1],
         ('Suppose that the sales of the company rise to £%s million and that its profit margin stays as in 2025 in Extract A (Figure 1). Calculate its profit. Give your answer in £ million to one decimal place.' % num(rev),
          lib.calc2('£%s million' % fmt(prof, 1), '£%s million × %s%% = £%s million' % (num(rev), fmt(margin[4], 1), fmt(prof, 2)),
                    'the right method with a rounding slip or a missing £ million; OR the right method with the margin of another year (for example £%s million with 2015)' % fmt(rev * margin[2] / 100, 1))),
         ('Explain how the data in Extract A (Table 1 and Figure 1) illustrate the role of profit in allocating resources in a market economy.',
          ['Profit is a signal and an incentive: high profit shows that consumers want more of a good and draws resources into the market; losses drive them out',
           'Figure 1: in 1995 the company kept %s%% of its sales as profit, a sign that its kind of pub was wanted' % fmt(margin[0], 1),
           'Table 1: it grew from %d pubs in 1995 to %d in 2015, so labour, buildings and capital moved to where the profit was. Profit also paid for part of this' % (pubs[0], pubs[2]),
           'As it grew the margin fell, to %s%% in 2005 and %s%% in 2015: the best places had gone, and rivals competed for the same customers' % (fmt(margin[1], 1), fmt(margin[2], 1)),
           'In 2022 it made a loss (%s%%). By 2025 it had %d pubs, and the buildings it sold could be put to another use' % (fmt(margin[3], 1), pubs[4]),
           'Good answers note that profit was not the only influence: the pandemic closed pubs in 2020 and 2021, and sales went on rising while the number of pubs fell, because the remaining ones were larger or busier'],
          'Real data, checked 24 Dec 2026: J D Wetherspoon, preliminary results, October 2025 (years to July; profit before tax and separately disclosed items). Twins the opening pair: 01 profit from a margin (Nov 2021 P1 Q01 did this for drug development), 02 explain how the data illustrate a role of profit (spec 4.1.4.7).'))

    # ---------- 5. Recorded music: share of a total (01) and creative destruction (02) ----------
    total = [F(1060), F(2390)]
    phys = [F(519), F(330)]
    stream = [F(251), F(2020)]
    share = safe(stream[1] / total[1] * 100, 1)
    other = [t - p - q for t, p, q in zip(total, phys, stream)]
    t1 = table('Table 1: Spending on recorded music in the UK (£ million)', ['Format', '2015', '2024'],
               [['All formats', num(total[0]), num(total[1])], ['Downloads', num(other[0]), num(other[1])]],
               'Source: BPI (2015); Digital Entertainment and Retail Association (2024). Downloads include any other small formats')
    fig = svg_chart('Spending on recorded music in the UK by format (£ million)', ['2015', '2024'],
                    [('Physical (CDs and vinyl)', [float(v) for v in phys]), ('Streaming', [float(v) for v in stream])],
                    kind='bar', ymin=0, ylabel='£ million', source='Source: BPI (2015); Digital Entertainment and Retail Association (2024)', label_fmt=lambda v: num(int(v)))
    item(B, fig, 'Technological change', 1700, 'AQA 2025 P1 Q01–Q02 (shape)', 'Recorded music',
         [t1],
         ('Using the data in Extract A (Table 1 and Figure 1), calculate spending on streaming as a percentage of all spending on recorded music in 2024. Give your answer to one decimal place.',
          lib.calc2('%s%%' % fmt(share, 1), '%s ÷ %s × 100 = %s%%' % (num(stream[1]), num(total[1]), fmt(share, 2)),
                    'the right method with a rounding slip; OR streaming as a percentage of streaming and physical together (%s%%)' % fmt(stream[1] / (stream[1] + phys[1]) * 100, 1))),
         ('Explain how the data in Extract A (Table 1 and Figure 1) illustrate the process of creative destruction.',
          ['Creative destruction (Schumpeter): innovation creates new products, firms and markets and in doing so destroys old ones; resources move from the old to the new',
           'Figure 1: spending on streaming rose from £%s million to £%s million, about eight times as much' % (num(stream[0]), num(stream[1])),
           'Spending on CDs and vinyl fell from £%s million to £%s million (%s%%), so many shops and factories lost their market' % (num(phys[0]), num(phys[1]), fmt(pct(phys[0], phys[1]), 1)),
           'Table 1: downloads fell from £%s million to about £%s million. They were themselves the innovation that hurt the CD, so the destroyer was destroyed in turn' % (num(other[0]), num(other[1])),
           'Total spending more than doubled, from £%s million to £%s million: the new market more than replaced the old, the "creative" side of the process' % (num(total[0]), num(total[1])),
           'Good answers note that the old product has not vanished, since £%s million was still spent on it, that prices also rose, and that gains and losses fall on different firms and workers' % num(phys[1])],
          'Real data, checked 24 Dec 2026: BPI figures for 2015 as reported by Music Business Worldwide (physical 49% and subscription streaming 23.7% of £1.06 billion); ERA figures for 2024 as reported by Music Week. Downloads are what is left of the total. Twins the opening pair: 01 a share of a total, 02 explain how the data illustrate creative destruction (spec 4.1.4.8, never set as a data question).'))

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
