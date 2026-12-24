"""Elasticity: Paper 1 Section A opening pairs, 01 (2 marks) and 02 (4 marks) on one Extract A.

Real shapes: 01 is the 2-mark calculation (AQA 2019 P1 Q01 percentage change, 2024 P1 Q01 real terms, 2023 P1 Q01 index),
here applied to the elasticity calculations the spec lists (4.1.3.2 PED, YED, XED; 4.1.3.4 PES; PED and total revenue),
which no real 01 has asked yet. 02 is the 4-mark "Explain how the data in Extract A show that ..." (AQA 2024 P1 Q02,
2022 P1 Q02). All data is real, checked at the source on 24 December 2026. Every answer, percentage and revenue figure quoted in a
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
    S = lambda y: [str(v) for v in y]

    # ---------- 1. Air fares: PED and total revenue ----------
    r_b, r_l = safe(pct(100, F(110) * F(98, 100)), 1), safe(pct(100, F(110) * F(89, 100)), 1)
    t1 = table('Table 1: Price elasticity of demand (PED) for flights from UK airports', ['Passengers', 'Business', 'Leisure', 'All'], [['PED', '−0.2', '−1.1', '−0.9']],
               'Source: Department for Transport, 2022. Business: people travelling for work. Leisure: people on holiday or visiting friends and family')
    item(B, None, 'PED and total revenue', 1640, 'AQA 2019 P1 Q01–Q02 (shape)', 'Flying for work and for fun', [t1],
         ('Suppose that airlines raise all fares by 10%. Using the data in Extract A (Table 1), calculate the percentage change in total revenue from business passengers. Give your answer to one decimal place.',
          lib.calc2('%s%%' % fmt(r_b, 1, True), 'quantity changes by −0.2 × 10%% = −2%%; revenue = 1.10 × 0.98 = 1.078 times its old level, a rise of %s%%' % fmt(r_b, 1),
                    'the correct fall in quantity (2%) without the change in revenue; OR a correct method with one slip; OR the two changes added (+8%)')),
         ('Explain how the data in Extract A (Table 1) show that airlines may gain by charging business passengers more than leisure passengers.',
          ['PED measures how far quantity demanded responds to a change in price. Between 0 and −1 demand is inelastic; beyond −1 it is elastic',
           'Business: PED is −0.2, so a 10%% rise in fares cuts trips by only 2%% and revenue rises by %s%%' % fmt(r_b, 1),
           'Leisure: PED is −1.1, so the same rise cuts trips by 11%% and revenue falls by %s%%' % fmt(-r_l, 1),
           'So a higher fare brings in more from business passengers, while a higher fare for leisure passengers loses money',
           'Why: a business trip is often fixed in time and place and the firm pays, while people on holiday can choose another date, go somewhere else or stay at home',
           'Good answers note that these are averages for all airlines: demand for one airline is more elastic, because passengers can switch to a rival'],
          'Real data, checked 24 Dec 2026: Department for Transport, econometric models of air passenger demand (March 2022), table 2, averages for all business and all leisure passengers.'))

    # ---------- 2. Household gas: calculating PED ----------
    yrs = [2021, 2022, 2023, 2024]
    gp, use = [F(x, 10) for x in (867, 1647, 1950, 1462)], [F(100), F(867, 10), F(883, 10), F(876, 10)]
    e = safe(pct(use[0], use[1]) / pct(gp[0], gp[1]), 2)
    t1 = table('Table 1: Gas used by the average home in Great Britain (index, 2021 = 100)', ['Year'] + S(yrs), [['Gas used'] + [fmt(u, 1) for u in use]],
               'Source: Department for Energy Security and Net Zero, 2025')
    fig = svg_chart('Consumer price of gas in the UK, 2021 to 2024 (index, 2015 = 100)', S(yrs), [('Price of gas', [float(v) for v in gp])], kind='line', ymin=0, ylabel='Index (2015 = 100)',
                    source='Source: Office for National Statistics', label_fmt=lambda v: '%.1f' % v, show=[(0, i) for i in range(4)])
    item(B, fig, 'Price elasticity of demand: calculation', 1650, 'AQA 2019 P1 Q01–Q02 (shape)', 'The gas bill',
         [t1],
         ('Using the data in Extract A (Table 1 and Figure 1), calculate the price elasticity of demand for gas used at home between 2021 and 2022. Give your answer to two decimal places.',
          lib.calc2(fmt(e, 2), '%% change in gas used = (86.7 − 100) ÷ 100 × 100 = %s%%; %% change in price = (164.7 − 86.7) ÷ 86.7 × 100 = %s%%; PED = %s' % (fmt(pct(use[0], use[1]), 1), fmt(pct(gp[0], gp[1]), 2), fmt(e, 4)),
                    'the right answer with wrong rounding or a missing minus sign; OR a correct method with a wrong answer (for example using the change in index points, 78, as the percentage change in price, or the ratio upside down)')),
         ('Explain how the data in Extract A (Table 1 and Figure 1) show that the demand for gas used at home is price inelastic.',
          ['Demand is price inelastic when the percentage change in quantity demanded is smaller than the percentage change in price (PED between 0 and −1)',
           'Figure 1: the price of gas rose from 86.7 to 164.7 between 2021 and 2022, a rise of %s%%' % fmt(pct(gp[0], gp[1]), 1),
           'Table 1: gas used by the average home fell by only 13.3%%, so PED was about %s' % fmt(e, 2),
           'In 2023 the price rose again (to 195.0) but the gas used did not fall any further (88.3)',
           'Why: a home with a gas boiler has no close substitute in the short run, and heating is a necessity. Households can turn the heating down, but only so far',
           'Good answers note that other things changed too, such as government help with bills, falling real incomes and the end of the lockdowns, so the data do not isolate the effect of price'],
          'Real data, checked 24 Dec 2026: ONS series D7DU (CPI, gas); DESNZ sub-national gas statistics 2024 (average use per home down 13.3% in 2022, up 1.9% in 2023, down 0.8% in 2024, turned into an index here).'))

    # ---------- 3. Income elasticity: where people fly ----------
    t1 = table('Table 1: Income elasticity of demand (YED) for leisure flights by UK residents', ['Destination', 'UK', 'Europe', 'Rich countries outside Europe', 'Rest of world'], [['YED', '1.0', '1.0', '1.3', '2.0']],
               'Source: Department for Transport, 2022.')
    fig = svg_chart('Income elasticity of demand for flights from UK airports, by reason for travel', ['All leisure', 'All business'], [('YED', [1.3, 0.9])], kind='bar', ymin=0, ylabel='YED', source='Source: Department for Transport, 2022', label_fmt=lambda v: '%.1f' % v if v % 1 else '%d' % v)
    item(B, fig, 'Income elasticity of demand', 1700, 'AQA 2023 P1 Q01–Q02 (shape)', 'Where people fly as they get richer', [t1],
         ('Suppose that real incomes rise by 2.5% and an airline carries 640 000 UK holidaymakers a year to rich countries outside Europe. Using the data in Extract A (Table 1), calculate how many more it would expect to carry if nothing else changes.',
          lib.calc2('20 800', '% change in quantity = 1.3 × 2.5% = 3.25%; 640 000 × 0.0325 = 20 800', 'the correct percentage (3.25%) without the number of passengers; OR the new total (660 800); OR a correct method with one slip')),
         ('Explain how the data in Extract A (Table 1 and Figure 1) show that long-distance holidays are a luxury good.',
          ['Income elasticity of demand (YED) measures how far demand responds to a change in real income. A luxury has a YED above 1: demand rises by a larger percentage than income',
           'Table 1: YED for leisure flights to the rest of the world is 2.0, so a 10% rise in income raises demand by 20%',
           'It is also above 1 for rich countries outside Europe (1.3), but only 1.0 for flights within the UK and to Europe, where demand just keeps pace with income',
           'So as people get richer, long-distance holidays take a growing share of their spending',
           'Figure 1: demand for leisure flights as a whole (1.3) responds more to income than demand for business flights (0.9)',
           'Good answers note the other side: in a recession the demand for long-distance flights would also fall fastest, and these are averages that may change as flying becomes more common'],
          'Real data, checked 24 Dec 2026: Department for Transport, econometric models of air passenger demand (March 2022), table 2. The number of passengers in 01 is an example.'))

    # ---------- 4. Cross elasticity: drinks ----------
    n = safe(400 * (1 + F(12, 100) * F(26, 100)), 0)
    t1 = table('Table 1: Cross elasticity of demand (XED) for alcoholic drinks in the UK', ['Price of', 'Demand for', 'XED'],
               [['Beer in pubs', 'Spirits in pubs', '+0.26'], ['Beer in pubs', 'Wine in pubs', '+0.10'], ['Beer in shops', 'Spirits in shops', '−0.11'], ['Beer in shops', 'Wine in shops', '−0.08']],
               'Source: HM Revenue and Customs, 2014, from the spending of UK households, 2007 to 2012. Pubs include bars and restaurants')
    item(B, None, 'Cross elasticity of demand', 1720, 'AQA 2019 P1 Q01–Q02 (shape)', 'What else is in the basket', [t1],
         ('A pub raises the price of a pint of beer from £5.00 to £5.60. It sells 400 measures of spirits a week. Using the data in Extract A (Table 1), calculate how many measures it would expect to sell if nothing else changes. Give your answer to the nearest whole number.',
          lib.calc2(fmt(n, 0), '%% change in price = 0.60 ÷ 5.00 × 100 = 12%%; %% change in demand for spirits = 12%% × 0.26 = 3.12%%; 400 × 1.0312 = %s' % fmt(n, 2), 'the correct percentage change in demand (3.12%) without the number; OR the increase alone (12); OR a correct method with one slip')),
         ('Explain how the data in Extract A (Table 1) show that beer and spirits may be substitutes in pubs but complements in shops.',
          ['Cross elasticity of demand (XED) measures how far demand for one good responds to a change in the price of another. It is positive for substitutes and negative for complements',
           'In pubs XED is +0.26: if beer becomes 10% dearer, demand for spirits rises by 2.6%, because some people switch from one drink to the other',
           'In shops XED is −0.11: if beer becomes 10% dearer, demand for spirits falls by 1.1%. People who buy several drinks in one trip buy less of everything or make fewer trips',
           'Wine follows the same pattern (+0.10 in pubs and −0.08 in shops)',
           'So the same two goods can be related in different ways in different markets',
           'Good answers note that all four numbers are close to zero: these drinks are only weak substitutes or complements, and the data are from 2007 to 2012, so habits may have changed'],
          'Real data, checked 24 Dec 2026: HMRC Working Paper 16, Estimation of price elasticities of demand for alcohol in the United Kingdom (2014), table 5A. The pub in 01 is an example. The reason given for the pattern in shops is an interpretation.'))

    # ---------- 5. PES: housing ----------
    yrs = ['2015–16', '2018–19', '2021–22', '2024–25']
    hp, nd = [F(x) for x in (204, 232, 263, 286)], [F(195530), F(247770), F(234460), F(208820)]
    s_ = safe(pct(nd[0], nd[3]) / pct(hp[0], hp[3]), 2)
    t1 = table('Table 1: Average price of a home in England (£ thousand)', ['Year'] + yrs, [['Price'] + [fmt(p, 0) for p in hp]], 'Source: UK House Price Index. Average of the twelve months from April to March')
    fig = svg_chart('Homes added to the housing stock in England, years to March', yrs, [('Homes added', [float(v) for v in nd])], kind='bar', ymin=0, ylabel='Number of homes',
                    source='Source: Ministry of Housing, Communities and Local Government', label_fmt=lambda v: num(int(v)), show=[(0, i) for i in range(4)])
    item(B, fig, 'Price elasticity of supply: calculation', 1740, 'AQA 2024 P1 Q01–Q02 (shape)', 'Housing supply', [t1],
         ('Using the data in Extract A (Table 1 and Figure 1), calculate the price elasticity of supply of homes in England between 2015–16 and 2024–25. Give your answer to two decimal places.',
          lib.calc2(fmt(s_, 2), '%% change in homes added = (%s − %s) ÷ %s × 100 = %s%%; %% change in price = (286 − 204) ÷ 204 × 100 = %s%%; PES = %s' % (num(nd[3]), num(nd[0]), num(nd[0]), fmt(pct(nd[0], nd[3]), 2), fmt(pct(hp[0], hp[3]), 2), fmt(s_, 4)),
                    'the right answer with wrong rounding; OR a correct method with a wrong answer (for example the ratio upside down)')),
         ('Explain how the data in Extract A (Table 1 and Figure 1) show that the supply of homes in England is price inelastic.',
          ['Supply is price inelastic when the % change in quantity supplied is smaller than the % change in price (PES between 0 and 1)',
           'Table 1: the average price rose from £204 000 to £286 000, about %s%%' % fmt(pct(hp[0], hp[3]), 0),
           'Figure 1: the number of homes added in a year rose only from %s to %s (%s%%), so PES was about %s' % (num(nd[0]), num(nd[3]), fmt(pct(nd[0], nd[3]), 1, True), fmt(s_, 2)),
           'After 2018–19 the price kept rising but the number of homes added fell, so something other than price was limiting supply',
           'Why: it takes years to find land, get planning permission and build, and there may be too few skilled workers and too little land',
           'Good answers note that costs also rose, which shifts the supply curve to the left: the data mix movements along the curve with shifts of it, so they give only a rough guide to PES'],
          'Real data, checked 24 Dec 2026: UK House Price Index (England, monthly, averaged over each financial year); MHCLG, net additional dwellings, England.'))

    # ---------- 6. Tobacco: has the tax reached its limit? ----------
    real = F(5689) * F(1007) / F(1384); d = safe(pct(F(7585), real), 1)
    t1 = table('Table 1: Tax on cigarettes and consumer prices in the UK', ['Year', 'Tax revenue (£m)', 'CPI (2015 = 100)'], [['2016–17', '7 585', '100.7'], ['2025–26', '5 689', '138.4']],
               'Source: HM Revenue and Customs; Office for National Statistics. CPI is for 2016 and 2025')
    cy = [2010, 2012, 2014, 2016, 2018, 2020, 2022, 2024]; cp = [F(x, 100) for x in (586, 710, 840, 930, 1023, 1111, 1261, 1585)]
    fig = svg_chart('Average price of 20 cigarettes in the UK, 2010 to 2024 (£)', S(cy), [('Price', [float(v) for v in cp])], kind='line', ymin=0, ylabel='£', source='Source: Office for National Statistics',
                    label_fmt=lambda v: '%.2f' % v if v % 1 else '%d' % v, show=[(0, 0), (0, 3), (0, 7)])
    item(B, fig, 'PED and total revenue', 1790, 'AQA 2024 P1 Q01–Q02 (shape)', 'A tax that brings in less', [t1],
         ('Using the data in Extract A (Table 1), calculate the percentage change in tax revenue from cigarettes in real terms between 2016–17 and 2025–26. Give your answer to one decimal place.',
          lib.calc2('%s%% (a fall)' % fmt(d, 1), 'real revenue in 2025–26 at 2016 prices = £5 689m ÷ 138.4 × 100.7 = £%sm; (%s − 7 585) ÷ 7 585 × 100 = %s%%' % (big(real, 1), big(real, 1), fmt(d, 2)),
                    'the real value without the percentage change; OR the right method with one slip. The change without allowing for prices (−25.0%) scores 0')),
         ('Explain how the data in Extract A (Table 1 and Figure 1) show that raising the tax on cigarettes may no longer bring in more revenue.',
          ['Tax revenue = tax per pack × packs sold. A higher tax raises revenue only if packs sold fall by a smaller percentage than the tax rises, which needs price inelastic demand',
           'Figure 1: the average price of a pack rose from £9.30 in 2016 to £15.85 in 2024 (%s%%), and most of the price is tax' % fmt(pct(F(930), F(1585)), 1, True),
           'Table 1: revenue still fell from £7 585 million to £5 689 million (%s%%), and by much more in real terms' % fmt(pct(F(7585), F(5689)), 1),
           'The tax on each pack went up, so the number of packs sold must have fallen by enough to outweigh it',
           'Demand may have become more elastic, because vapes are now a close substitute for cigarettes and illegal cigarettes are cheaper',
           'Good answers separate the two causes: some of the fall is a shift of demand (fewer young people start to smoke), not a movement along the curve, and less smoking may be the main aim of the tax'],
          'Real data, checked 24 Dec 2026: HMRC tobacco bulletin commentary, July 2026; ONS series CZMP (price of 20 cigarettes) and D7BT (CPI). Duty alone was about 61% of the price of one cheap brand in September 2025 (Action on Smoking and Health).'))
