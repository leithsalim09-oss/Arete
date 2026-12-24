"""Production, costs and revenue: two full Paper 1 Section A contexts (40 marks each), the shape of AQA 2025 P1 Q05–Q08
(the MES nine-marker) and 2024 P1 Q05–Q08 (the "how and to what extent" nine-marker).

Every number in a stem or scheme is computed here and checked. The data in both Extract As is real, checked at the source
on 24 December 2026; the people quoted in Extracts B and C are invented."""
from core import F, pct, fmt, money, num, r, svg_chart, svg_extract
from t_el_data import safe
from ctx import lines, where, context, lib

T = 'Production, costs and revenue'
XS1 = 'Source: Areté extract, using figures from HM Treasury and the Society of Independent Brewers'
XS2 = 'Source: Areté extract, using figures from the 2022 trial and the Bank of England'

def register(B):
    # ================= Context: craft breweries =================
    size = [1000, 2000, 5000, 10000, 20000]                            # hectolitres a year
    cost = [F(x) for x in (138, 127, 114, 105, 96)]                     # £ per hectolitre before duty: HM Treasury's line of best fit, 316.52 × output^−0.12
    assert all(round(316.52 * n ** -0.12) == c for n, c in zip(size, cost))
    yrs = [2023, 2024, 2025, 2026]
    brew = [F(x) for x in (1828, 1815, 1715, 1578)]
    f1 = svg_chart('Average cost of brewing beer before duty, by yearly output of the brewery (£ per hectolitre)', [num(n) for n in size], [('Average cost', [float(x) for x in cost])],
                   kind='bar', ymin=0, ylabel='£ per hectolitre', source='Source: HM Treasury, line of best fit from a survey of brewers in 2019', label_fmt=lambda v: '%g' % v, show=[(0, i) for i in range(5)], xlabel='Output (hectolitres a year; 1 hectolitre = 176 pints)', fig='Figure 1', w=460, h=380, fs=13)
    f2 = svg_chart('Number of breweries in the UK on 1 January, 2023 to 2026', [str(y) for y in yrs], [('Breweries', [float(x) for x in brew])],
                   kind='bar', ymin=0, ylabel='Breweries', source='Source: Society of Independent Brewers', label_fmt=lambda v: num(int(v)), show=[(0, i) for i in range(4)], fig='Figure 2', w=460, h=380, fs=13)
    ext_a = svg_extract([f1, f2])
    idx = safe(brew[-1] / brew[0] * 100, 1)
    share = cost[-1] / cost[0] * 100
    assert all(a > b for a, b in zip(cost, cost[1:])) and all(a > b for a, b in zip(brew, brew[1:]))

    b = lines([
        'The number of breweries in the UK grew from fewer than 450 in 2002 to almost 2,000 in 2019, as drinkers turned to craft beers made by small, independent brewers. '
        'Many started with second-hand equipment in a railway arch or on an industrial estate, making a few thousand pints a week. Small '
        'brewers pay a lower rate of beer duty than large ones, which helped many of them get started.',
        'Since 2023, however, more breweries have closed than opened. Energy prices rose sharply, and so did the cost of malt, cans and '
        'carbon dioxide. Large brewers buy these inputs in huge quantities on long-term contracts and spread the cost of automated brewing '
        'and canning lines over millions of pints. One study found that brewers making 60,000 hectolitres a year had about a third of the cost per pint of the smallest.',
        'Some craft brewers have grown quickly by selling to supermarkets, only to find that their cost per pint stopped falling. Running '
        'several sites, managing hundreds of staff and keeping the quality the same in every batch proved harder than they expected. Others '
        'have been bought by global brewers, which can put the brands into thousands of pubs and supermarkets.',
        'Access to customers is another problem. Many pubs are owned by pub companies or large brewers and stock mainly their own beers, '
        'and supermarkets prefer suppliers that can deliver large volumes at a low price.'])
    c = lines([
        'Despite the closures, many small brewers are confident about the future. They cannot match the costs of the global brewers, so '
        'they do not try. Instead they sell distinctive beers at premium prices to drinkers who are willing to pay more for something local '
        'and different: a pint of craft beer in a pub often costs a pound or more above a standard lager.',
        'Many sell directly to customers through their own taprooms and online, which cuts out wholesalers and lets them keep more of the '
        'price. Some share equipment: in several cities, small brewers have clubbed together to hire a mobile canning line or to buy malt '
        'in bulk, and brewers in the same area share skilled staff and suppliers.',
        'Others are less optimistic. The duty relief for small brewers falls as their output rises, which some say discourages them from '
        'growing to a more efficient size. When household budgets are squeezed, drinkers may switch to cheaper beers or drink at home. '
        '\'In the long run, small breweries simply cannot compete with the costs of the global brewers,\' said one industry analyst. '
        '\'Those that survive will be the ones that are bought by them.\''])
    q3, q4 = 'only to find that their cost per pint stopped falling', 'In the long run, small breweries simply cannot compete with the costs of the global brewers'
    context(B, T, 'Economies of scale', title='Craft breweries', extract_a=ext_a,
        extracts=[('Extract B: Craft brewers feel the squeeze', b, XS1), ('Extract C: Can small brewers survive?', c, XS1)],
        p01=('Using the data in Extract A (Figure 2), calculate the number of breweries in the UK in 2026 as an index number, using 2023 as the base year (2023 = 100). Give your answer to one decimal place.',
             lib.calc2(fmt(idx, 1), '%s ÷ %s × 100 = %s' % (num(brew[-1]), num(brew[0]), fmt(brew[-1] / brew[0] * 100, 3)),
                       'the right method with a rounding slip; OR the percentage change (%s%%) instead of the index; OR an index with 2026 as the base (%s)'
                       % (fmt(pct(brew[0], brew[-1]), 1), fmt(brew[0] / brew[-1] * 100, 1)))),
        p02=('Explain how the data in Extract A (Figure 1) show that larger breweries benefit from economies of scale.',
             ['Economies of scale: long-run average cost falls as the scale of production rises',
              'Average cost falls from £%s a hectolitre in a brewery making 1,000 hectolitres a year to £%s in one making 20,000: about %s%% of the cost of the smaller one' % (num(cost[0]), num(cost[-1]), fmt(share, 0)),
              'Cost falls at every step, so each larger size has lower average cost than the one before',
              'The fall slows down: doubling from 1,000 to 2,000 hectolitres saves £%s a hectolitre, and doubling from 10,000 to 20,000 saves £%s for ten times as much extra output' % (num(cost[0] - cost[1]), num(cost[3] - cost[4])),
              'The causes named in Extract B fit: bulk buying of malt, cans and CO2 (purchasing economies) and automated lines spread over millions of pints (technical economies)',
              'Good answers note that the figure is a line of best fit for different breweries at one time, not one brewery growing, and that costs varied widely between breweries of the same size'])
        , p03=('Extract B (%s) states that some craft brewers have grown quickly, \'%s\'.\n\nWith the help of a diagram, explain how a brewery\'s long-run average cost is likely to change as it grows.' % (where(b, q3), q3),
             ['Diagram: a U-shaped (or L-shaped) LRAC curve, with economies of scale to the minimum efficient scale (MES), constant costs, then diseconomies of scale. Other accurate diagrams are credited',
              'Economies of scale as output grows: technical (larger brewing vessels and automated canning lines; the cost of a vessel rises less than its capacity), purchasing (bulk malt, cans and CO2 on long-term contracts), marketing, financial (cheaper borrowing) and managerial (specialist managers)',
              'Figure 1: average cost falls from £%s to £%s a hectolitre as output rises to 20,000, and each extra hectolitre brings a smaller saving. The figure stops before the MES, so it does not show where cost stops falling' % (num(cost[0]), num(cost[-1])),
              'Diseconomies of scale: running several sites, managing hundreds of staff and keeping quality the same in every batch (Extract B %s) raise average cost: problems of control, coordination, communication and motivation' % where(b, 'Running several sites'),
              'So a brewer that grows beyond the MES may find its cost per pint stops falling or starts to rise (the quotation)',
              'Moving along LRAC (internal economies) is different from LRAC shifting: higher energy and malt prices shift the whole curve up; shared equipment and suppliers among brewers in one area (external economies) shift it down',
              'Good answers link the shape to the data and use the diagram in the explanation',
              'A relevant, accurate diagram that is used is needed for the top of Level 3']),
        p04=('Extract C (%s) states that \'%s\'.\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that small breweries will not be able to survive in competition with large brewers.' % (where(c, q4), q4),
             ['Definitions: economies and diseconomies of scale; minimum efficient scale; profit = total revenue − total cost; internal and external economies',
              'Context: the number of breweries fell from %s in 2023 to %s in 2026 (index %s, 2023 = 100); a brewery making 20,000 hectolitres has about %s%% of the average cost of one making 1,000 (Extract A)'
              % (num(brew[0]), num(brew[-1]), fmt(idx, 1), fmt(share, 0)),
              'For the view: large brewers have lower average costs (purchasing and technical economies), so they can charge lower prices and still make a profit; they control access to many pubs and supply supermarkets (Extract B); rising input costs hit small brewers hardest; global brewers can buy successful craft brands',
              'Against: small brewers do not compete on cost; product differentiation lets them charge a premium price (a pound or more a pint, Extract C), so price can exceed their higher average cost and they can make a profit',
              'o selling direct through taprooms and online keeps more of the price (higher revenue per pint)',
              'o external economies and cooperation (shared canning lines, bulk buying, shared staff) lower small brewers\' costs (Extract C)',
              'o large brewers face diseconomies of scale; the MES may be small relative to a niche market, so a small firm can be efficient enough',
              'o technological change: cheaper small-scale brewing kit and online selling lower the cost of being small',
              'o duty relief for small brewers lowers their costs, but tapers as output rises, which may stop them growing to a more efficient size (Extract C)',
              'Demand side: craft beer may be income elastic (a luxury), so in a squeeze drinkers switch to cheaper beers; tastes may change back',
              'Evaluation: depends on the size of the cost gap compared with the price premium, on the segment of the market, on access to pubs and shops, on the time period, and on whether "survive" means staying independent; "cannot" should be challenged, since some small brewers survive and grow while many close',
              'Examples: Camden Town Brewery, bought by the owner of Budweiser in 2015, and Beavertown, bought by Heineken; independent bookshops, which have grown in number in spite of Amazon; small bakeries beside factory bread; the many craft breweries that have closed since 2023',
              'An overall assessment of whether small breweries can survive against large brewers']),
        source='AQA 2025 P1 Q05–Q08 (shape)', rating=1830, tpl='pc_ctx',
        real='Real, checked 24 Dec 2026: costs before duty, worked out from the line of best fit in HM Treasury\'s Small Brewers Relief consultation of January 2021 (cost = 316.52 × output to the power −0.12, from its 2019 survey); numbers of breweries in 2002 and 2019 and the study of brewers of 60,000 hectolitres (same document); breweries on 1 January 2023 to 2026 (Society of Independent Brewers, as listed by ICAEW). Checked 23 Dec 2026 on gov.uk (HMRC Beer Manual BEER4010): Small Producer Relief, which replaced Small Brewers Relief in August 2023, gives small producers a lower rate of duty that tapers away as production rises. Recheck from 1 February 2027, when the relief changes. The people quoted are invented. '
             '01 twins the index number of 2023 P1 Q01 (over half scored 0); 03 twins the MES nine-marker of 2025 P1 Q07.')

    # ================= Context: the four-day week =================
    qs = ['Q3 2025', 'Q4 2025', 'Q1 2026', 'Q2 2026', 'Q3 2026']
    oph = [F(x, 10) for x in (1062, 1063, 1073, 1075, 1088)]           # index, 2019 average = 100
    ctry = ['UK', 'France', 'Germany', 'USA']
    g1, g2 = [F(x, 10) for x in (25, 24, 22, 29)], [F(x, 10) for x in (3, 7, 10, 15)]      # % a year, 1998–2007 and 2008–2019
    f1 = svg_chart('Output per hour worked, UK, July–September 2025 (Q3) to July–September 2026 (index, 2019 = 100)', qs, [('Output per hour', [float(x) for x in oph])],
                   kind='line', ymin=100, ylabel='Index (2019 = 100)', source='Source: Office for National Statistics', label_fmt=lambda v: '%.1f' % v, show=[(0, i) for i in range(5)], fig='Figure 1', w=460, h=380, fs=13)
    f2 = svg_chart('Average yearly growth in output per hour worked by firms, 1998 to 2019 (%)', ctry, [('1998–2007', [float(x) for x in g1]), ('2008–2019', [float(x) for x in g2])],
                   kind='bar', ymin=0, ylabel='Per cent a year', source='Source: Bank of England staff, Bank Underground, 2026', label_fmt=lambda v: '%.1f' % v, show=[(k, i) for k in (0, 1) for i in range(4)], fig='Figure 2', w=460, h=380, fs=13)
    ext_a = svg_extract([f1, f2])
    c01 = safe(pct(oph[1], oph[-1]), 1)
    assert r(oph[-1] - oph[1], 1) != r(c01, 1)                         # the index-point trap gives a different answer
    pay = F(1) / F(4, 5)                                              # same weekly pay for 80% of the hours
    ulc10 = pay / F(11, 10) - 1
    assert pay == F(5, 4)

    b = lines([
        'In 2022, 61 companies in the UK took part in a six-month trial of a four-day working week. Around 2,900 staff kept their full pay '
        'while working around a fifth fewer hours, on condition that output did not fall. Most of the firms were small, office-based '
        'businesses in sectors such as marketing, finance, software and charities.',
        'At the end of the trial, 56 of the 61 firms chose to carry on with a shorter week. Revenue was broadly unchanged, so output per hour '
        'worked rose in most of the firms. Staff took fewer sick days, fewer of them left, and managers said it had become easier to recruit.',
        'Managers said the gains came from cutting long meetings, using technology to automate routine tasks and giving staff more time to '
        'rest. Workers who are less tired make fewer mistakes, and the prospect of a three-day weekend encouraged many to work more intensively.',
        'However, a firm that pays the same weekly wage for fewer hours is paying more for each hour worked. Unless output per hour rises by '
        'enough to make up for this, the cost of producing each unit of output will rise. Some firms found it hard to keep output up and '
        'returned to a five-day week.'])
    c = lines([
        'Output per hour worked in the UK has grown far more slowly since the financial crisis of 2008 than in the decades before. Economists '
        'call this the productivity puzzle, and they disagree about its causes.',
        'Supporters of a four-day week say it forces firms to look hard at how they use their workers\' time, and that rested, motivated '
        'staff work better. They point out that some of the countries with the highest output per hour, such as Germany and Denmark, also '
        'have some of the shortest working hours.',
        'Critics argue that the trial firms volunteered and were mostly office-based, so the results may not apply across the economy. A '
        'care worker, a bus driver or a shop assistant cannot do five days\' work in four. Many economists think the root causes lie '
        'elsewhere: business investment in machinery and technology, which in the UK has been among the lowest in the G7 for many years, '
        'poor management in many firms, gaps in workers\' skills, and weak transport links outside London.',
        'The government has tried to raise investment by letting companies deduct the full cost of new machinery from their taxable profits. '
        '\'A four-day week is the simplest way to fix Britain\'s productivity problem,\' said one campaigner. \'It costs the taxpayer nothing.\''])
    q3, q4 = 'a firm that pays the same weekly wage for fewer hours is paying more for each hour worked', 'A four-day week is the simplest way to fix Britain\'s productivity problem'
    context(B, T, 'Productivity', title='The four-day week', extract_a=ext_a,
        extracts=[('Extract B: Four days\' work for five days\' pay', b, XS2), ('Extract C: Is a shorter week the answer to the productivity puzzle?', c, XS2)],
        p01=('Using the data in Extract A (Figure 1), calculate the percentage change in output per hour worked in the UK between the fourth quarter (Q4) of 2025 and the third quarter (Q3) of 2026. Give your answer to one decimal place.',
             lib.calc2('%s%%' % fmt(c01, 1, True), '(%s − %s) ÷ %s × 100 = %s%%' % (fmt(oph[-1], 1), fmt(oph[1], 1), fmt(oph[1], 1), fmt(c01, 3)),
                       'the right method with a rounding slip or no %% sign. The change in index points (%s) is not a percentage change and scores 0 (the 2022 P1 Q05 trap)'
                       % fmt(oph[-1] - oph[1], 1))),
        p02=('Explain how the data in Extract A show that labour productivity in the UK grew slowly after 2008.',
             ['Labour productivity: output per worker or per hour worked',
              'Figure 2: output per hour grew by only %s%% a year from 2008 to 2019, against %s%% a year from 1998 to 2007' % (fmt(g2[0], 1), fmt(g1[0], 1)),
              'At %s%% a year, output per hour would rise by less than 4%% in twelve years; at %s%% it would rise by about a third' % (fmt(g2[0], 1), fmt(g1[0], 1)),
              'Growth also slowed in the other countries, but by less: the UK went from second of the four to last, behind France (%s%%), Germany (%s%%) and the USA (%s%%)' % tuple(fmt(x, 1) for x in g2[1:]),
              'Figure 1: by the third quarter of 2026 output per hour was still only %s%% above its 2019 average, after nearly seven years' % fmt(oph[-1] - 100, 1),
              'Good answers note the limits: the figures show growth, not the level of productivity; Figure 1 shows faster growth in the last year; and neither figure says why growth was slow'])
        , p03=('Extract B (%s) states that \'%s\'.\n\nWith the help of a diagram, explain how and to what extent a four-day week with no cut in pay is likely to affect a firm\'s average cost of production.' % (where(b, q3), q3),
             ['Same weekly pay for 80%% of the hours means the wage per hour rises by a quarter (1 ÷ 0.8 = %s)' % fmt(pay, 2),
              'Labour cost per unit of output = wage per hour ÷ output per hour. If output per hour rises by 25%, the same output in four days, labour cost per unit is unchanged',
              'If output per hour rises by less, labour cost per unit rises: for example, a 10%% rise in output per hour means labour cost per unit rises by %s%% (1.25 ÷ 1.10)' % fmt(ulc10 * 100, 1),
              'Diagram: the average cost curve shifts up (AC1 to AC2) if unit labour costs rise, or down if productivity rises by more than 25% and other costs fall. Average and marginal cost curves may both shift. Other accurate diagrams are credited',
              'Other costs may fall: fewer sick days and lower staff turnover mean lower recruitment, training and agency costs (Extract B); fewer mistakes mean less waste',
              'To what extent: depends on the share of labour in total costs (high in services); on the type of work (output tied to hours in care, retail and transport, Extract C); on whether staff can work more intensively for long; on fixed costs such as premises, which do not change',
              'Good answers distinguish output per hour (which may rise) from output per worker (which may fall), and recognise that the evidence comes from firms that volunteered',
              'A relevant, accurate diagram that is used is needed for the top of Level 3']),
        p04=('Extract C (%s) states that \'%s\'.\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that a four-day working week is the best way for UK firms to raise labour productivity.' % (where(c, q4), q4),
             ['Definitions: labour productivity (output per hour worked or per worker); specialisation; capital investment; technological change',
              'Context: UK output per hour grew by %s%% a year from 2008 to 2019, less than in France, Germany or the USA, though it has grown faster in the last year (Extract A); 56 of 61 trial firms kept the shorter week (Extract B)' % fmt(g2[0], 1),
              'For a four-day week: rested, motivated staff work more intensively and make fewer mistakes; firms cut waste such as long meetings; lower absence and staff turnover keep skills in the firm; it costs the taxpayer nothing (Extract C)',
              'Against: the trial firms volunteered and were mostly office-based (selection bias); in care, transport and retail output is tied to hours (Extract C); the hourly wage rises by a quarter, so unless output per hour rises by 25% unit labour costs rise (Extract B); gains may be one-off',
              'o output per hour may rise while total output and output per worker fall, which is not what firms or the economy need',
              'Alternatives: capital investment (more machinery per worker), encouraged by letting firms deduct the full cost from taxable profits (Extract C); technological change and process innovation, such as automation and AI; training and skills (human capital); better management; specialisation and the division of labour; better transport links',
              'Market failure arguments: firms under-invest in training because trained workers may leave (positive externalities, free riding); short-termism and limited access to finance hold back investment',
              'Government failure arguments: tax reliefs for investment cost revenue and may reward investment that would have happened anyway; information problems in choosing which skills to fund',
              'Evaluation: depends on the type of firm and sector, on whether the gains last, on the time period, and on combining a shorter week with investment; "best" and "simplest" should be challenged: the root causes named in Extract C need investment and skills',
              'Examples: Microsoft Japan (2019), which reported higher sales per worker in a one-month trial; the Icelandic public sector trials of 2015 to 2019; Belgium, where workers may fit full-time hours into four days; Germany and Denmark, with short hours and high output per hour but also more capital per worker',
              'An overall assessment of whether a four-day week is the best way for UK firms to raise labour productivity']),
        source='AQA 2024 P1 Q05–Q08 (shape)', rating=1870, tpl='pc_ctx',
        real='Real, checked 24 Dec 2026: output per hour against its 2019 average (Office for National Statistics, UK productivity introduction, July to September 2026); yearly growth of output per hour in the market sector (Bank Underground, 27 August 2026). Checked 23 Dec 2026: the 2022 UK four-day week trial (61 companies, around 2,900 staff, 56 continued; Autonomy and 4 Day Week Global report, February 2023); full expensing for companies, made permanent in 2023 (gov.uk policy paper); Germany and Denmark\'s short hours and high output per hour (OECD). The people quoted are invented. '
             '01 is a percentage change of an index, where index points are the trap (2022 P1 Q05: almost 40% used the wrong base); 03 twins the "how and to what extent" nine-marker of 2024 P1 Q07.')
