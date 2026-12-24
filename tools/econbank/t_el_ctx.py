"""Elasticity: two full Paper 1 Section A contexts (40 marks each), the shape of AQA 2024 and 2025 P1 Q01–Q04.

Every number in a stem or scheme is computed here and checked. The data in both Extract As is real, checked at the source
on 24 December 2026; the people quoted in Extracts B and C are invented."""
from core import F, pct, fmt, money, num, svg_chart, svg_extract
from t_el_data import safe
from ctx import lines, where, context, lib

T = 'Elasticity'
XS1 = 'Source: Areté extract, using figures from the Department for Transport'
XS2 = 'Source: Areté extract, using figures from Ofgem and the Department for Energy Security and Net Zero'

def ped(p0, p1, q0, q1):
    return pct(q0, q1) / pct(p0, p1)

def register(B):
    # ================= Context: capping bus fares =================
    fare = [F(273, 100), F(2)]                                     # £, average single ticket that cost more than £2 before the cap
    sales = [('Single', 85), ('Return', -34), ('Day', -28), ('Monthly', 7)]     # % change in tickets sold, Jan–Oct 2022 to Jan–Oct 2023
    SRC = 'Source: Department for Transport, 2025'
    f1 = svg_chart('Average price of single bus tickets that cost more than £2 before the cap, England outside London (£)', ['Before the cap', 'Under the cap, 2023'],
                   [('Price', [float(x) for x in fare])], kind='bar', ymin=0, ylabel='£', source=SRC, label_fmt=lambda v: '%.2f' % v, fig='Figure 1', w=460, h=380, fs=13)
    f2 = svg_chart('Change in the number of bus tickets sold, January–October 2022 to January–October 2023 (%)', [n for n, _ in sales],
                   [('Change', [float(v) for _, v in sales])], kind='bar', ymin=-50, ylabel='% change', source=SRC, label_fmt=lambda v: ('+%d' % v if v > 0 else '−%d' % -v if v else '0'),
                   show=[(0, i) for i in range(4)], fig='Figure 2', w=460, h=380, fs=13)
    ext_a = svg_extract([f1, f2])
    dp = pct(fare[0], fare[1])
    c01 = safe(dp, 1)
    e1, xr, xd = 5 / dp, -34 / dp, -28 / dp
    assert F(-1, 4) < e1 < F(-3, 20) and xr > 1 and xd > 1

    b = lines([
        'In January 2023 the government capped the price of a single bus ticket in England outside London at £2. Before the cap, '
        'a single fare on some rural and longer routes cost £4 or more. The government paid bus companies to make up the money they '
        'lost on each capped ticket. In January 2025 the cap was raised to £3, and in July 2026 the government announced that it would '
        'go back to £2 from January 2027.',
        'In the first ten months of the cap, bus journeys outside London were about 13% higher than a year earlier, but the government\'s own '
        'study put only about 5% down to the cap. The rest was the recovery from the pandemic. Bus companies said that cutting '
        'fares brought in more passengers, but not enough to stop fare revenue falling. Many people who use buses have no car and '
        'would travel by bus whatever the fare, while most car owners did not switch, because for them the bus is slower and less convenient.',
        'Bus use outside London had been falling for decades. As incomes have risen, more households have bought cars, and many routes '
        'have been cut as passenger numbers fell, making buses less convenient still. Older and disabled people already travel free '
        'with a concessionary pass, so the cap mainly helped adults who pay full fares, many of them young people and workers on low incomes.',
        'Supporters of the cap say it helped households with the cost of living, and that each extra bus passenger can mean one less car '
        'on congested roads. Critics say that it cost the government £210 million in ten months, that the study put the benefits '
        'at only 71p to 90p for each £1 spent before counting any gain in wellbeing, and that much of the money went '
        'to people who would have taken the bus anyway.'])
    c = lines([
        'Transport campaigners argue that low fares should be made permanent. They say that higher bus use cuts congestion and pollution, '
        'and that a single low fare makes the bus simpler to use. Some want to go further: a few cities in Europe have made local public transport free.',
        'Many transport economists disagree. Studies of bus use find that passengers respond more to how often buses run, how reliable '
        'they are and how long the journey takes than to the fare. A bus that runs once an hour is no use to someone who must be at work '
        'by eight. Many routes in England have been withdrawn over the last fifteen years, and in many towns there are no buses in the evening or on Sundays.',
        'Others say the bus\'s main competitor is the car. Fuel duty has been frozen in cash terms for over a decade, so the cost of driving '
        'has fallen relative to bus fares. Bus lanes, parking charges and road pricing would make driving less attractive and buses '
        'faster, at little cost to the government.',
        'Some councils have taken back control of the routes and timetables in their area, but councils\' budgets are tight. \'The money spent '
        'keeping fares low would be better spent on running more buses,\' said one council leader. The chair of a passengers\' group disagreed: '
        '\'cheaper fares are the best way to get people out of their cars and onto buses.\''])
    q3, q4 = 'cutting fares brought in more passengers, but not enough to stop fare revenue falling', 'cheaper fares are the best way to get people out of their cars and onto buses'
    context(B, T, 'Elasticity in use', title='Capping bus fares', extract_a=ext_a,
        extracts=[('Extract B: Cheaper fares bring passengers back, but at a cost', b, XS1), ('Extract C: Is a cheap fare the best way to fill the buses?', c, XS1)],
        p01=('Using the data in Extract A (Figure 1), calculate the percentage change in the average price of these single bus tickets when the cap was introduced. Give your answer to one decimal place.',
             lib.calc2('%s%%' % fmt(c01, 1, True), '(%s − %s) ÷ %s × 100 = %s%%' % (money(fare[1]), money(fare[0]), money(fare[0]), fmt(dp, 3)),
                       'the right method with a rounding slip, or no minus sign and no word such as "fall"; OR the change divided by the new price (%s%%); OR the change in pounds only (73p)'
                       % fmt((fare[0] - fare[1]) * 100 / fare[1], 1))),
        p02=('Explain how the data in Extract A show that single tickets are a substitute for return and day tickets.',
             ['Substitutes: goods that meet the same need, so a fall in the price of one reduces demand for the other. Their cross elasticity of demand is positive',
              'Figure 1: the average price of these single tickets fell from %s to %s, about %s%%' % (money(fare[0]), money(fare[1]), fmt(-dp, 0)),
              'Figure 2: sales of return tickets then fell by 34% and of day tickets by 28%, while sales of single tickets rose by 85%',
              'So many passengers bought two single tickets in place of a return or a day ticket, because this had become cheaper',
              'The cross elasticity is roughly +%s for return tickets (−34 ÷ −%s) and +%s for day tickets (−28 ÷ −%s)' % (fmt(xr, 1), fmt(-dp, 1), fmt(xd, 1), fmt(-dp, 1)),
              'Monthly tickets rose by 7%, so they were not replaced: regular passengers still found them cheaper',
              'Good answers point out that the 85% rise in single tickets is not a rise of 85% in bus travel, and that all sales were also helped by the recovery from the pandemic'])
        , p03=('Extract B (%s) states that \'%s\'.\n\nWith the help of a diagram, explain why a cut in bus fares may reduce the total revenue that bus companies receive from fares.' % (where(b, q3), q3),
             ['Total revenue = price × quantity. When demand is price inelastic, a fall in price causes a proportionately smaller rise in quantity demanded, so total revenue falls',
              'Diagram: a steep demand curve for bus travel; the fare falls from P1 to P2 and journeys rise from Q1 to Q2. Revenue lost on journeys already made, (P1 − P2) × Q1, is larger than revenue gained on the extra journeys, P2 × (Q2 − Q1). Other accurate diagrams are credited',
              'Data: the price of these single tickets fell by %s%% (Figure 1), but the government\'s study put only about a 5%% rise in journeys down to the cap (Extract B %s): PED of very roughly %s. This is only a guide, because less than half of journeys were made on such tickets' % (fmt(-dp, 1), where(b, 'only about 5% down to the cap'), fmt(e1, 1)),
              'Why demand is inelastic: many passengers have no car, so there is no close substitute (Extract B %s)' % where(b, 'Many people who use buses have no car') + '; travel to work and school is a necessity; for car owners the bus is a poor substitute because it is slower and less convenient',
              'Non-price factors (frequency, reliability, journey time) matter more to many travellers than the fare, so a lower fare attracts few new passengers',
              'Concessionary pass holders pay nothing, so a fare change does not affect their journeys at all',
              'PED may be higher in the long run, as people change habits, sell a car or move job, so the fall in revenue may shrink over time',
              'Good answers note that bus companies were paid by the government for lost revenue, so their total income need not fall, even though fare revenue does',
              'A relevant, accurate diagram that is used is needed for the top of Level 3']),
        p04=('Extract C (%s) states that \'%s\'.\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that capping bus fares is the best way to increase the number of people who travel by bus.' % (where(c, q4), q4),
             ['Definitions: price elasticity of demand; a fare cap as a maximum price paid for by a subsidy to bus companies; cross and income elasticity of demand',
              'Context: the £2 cap from January 2023, £3 from January 2025 and back to £2 from January 2027 (Extract B); the price of the single tickets it covered fell by %s%% (Extract A), and about a 5%% rise in journeys was put down to the cap (Extract B)' % fmt(-dp, 0),
              'For the cap: a lower price raises quantity demanded (extension along the demand curve); helps low-income passengers with the cost of living (equity); each extra passenger may mean one less car journey, cutting congestion and pollution (negative externalities of car use); a simple fare is easier to understand',
              'Against: demand is price inelastic (PED of very roughly %s), so the cap buys few extra journeys per pound spent, and the official study put the direct benefits below the cost (about equal to it if gains in wellbeing are counted); much of the subsidy goes to passengers who would travel anyway (Extract B %s)' % (fmt(e1, 1), where(b, 'much of the money went to people who would have taken the bus anyway')),
              'o the rise in single tickets partly replaced return and day tickets (Figure 2), so passengers saved money without travelling more',
              'o opportunity cost of the subsidy: the same money could pay for more frequent services, new routes or evening and Sunday buses (Extract C)',
              'o non-price determinants: frequency, reliability and journey time shift the whole demand curve right, which a fare cut cannot do (Extract C)',
              'o cross elasticity with the car: for car owners the cross elasticity between bus fares and car use is low; making driving dearer (road pricing, parking charges, ending the fuel duty freeze) or slower may shift more people to buses',
              'o income elasticity: bus travel behaves as an inferior good, so as incomes rise demand falls (Extract B %s); a fare cap' % where(b, 'As incomes have risen, more households have bought cars') + ' works against a long-run trend',
              'Market failure arguments: car use has negative externalities that are not priced, so buses are under-used; bus travel may be under-consumed by low-income groups (equity)',
              'Government failure arguments: the cost to taxpayers; poor targeting (deadweight); councils lack money and information to plan routes well; policies such as road pricing are unpopular',
              'Evaluation: depends on PED in the long run, whether the cap is combined with better services, where it applies (rural vs urban), how it is funded, and on the aim (more bus use vs help with living costs); the word "best" should be challenged: better services or higher driving costs may raise bus use more per pound',
              'Examples: Germany\'s €49 monthly ticket (2023, dearer since), Luxembourg, where all public transport has been free since 2020, Greater Manchester\'s Bee Network, with buses under public control since 2023, and the London congestion charge (2003)',
              'An overall assessment of whether capping fares is the best way to increase bus use']),
        source='AQA 2024 P1 Q01–Q04 (shape)', rating=1820, tpl='el_ctx',
        real='Real, checked 24 Dec 2026: Extract A, the 13% and 5% rises, the cost of £210 million and the benefits of 71p to 90p for each £1, or at least £1 with wellbeing (Department for Transport, evaluation of the first 10 months of the £2 bus fare cap, 2025). Checked 23 Dec 2026 on gov.uk (national bus fare cap written statements): the £2 cap from January 2023, £3 from January 2025 and the return to £2 from January 2027 announced in July 2026, in England outside London; the fuel duty freeze. Recheck the cap if it changes again. The people quoted are invented. '
             '01 twins the percentage change of 2019 P1 Q01; 03 the inelastic-demand diagram of 2024 P1 Q03; 04 "evaluate the view that X is the best way to".')

    # ================= Context: household energy =================
    yrs = list(range(2019, 2026))
    price = [F(x, 10) for x in (1116, 1065, 1115, 1836, 2120, 1722, 1749)]        # index, 2015 = 100
    use = [F(x, 10) for x in (1000, 867, 883, 877, 893)]                           # index, 2021 = 100, corrected for the weather
    a21, a22, a23, a24, a25 = (yrs.index(y) for y in (2021, 2022, 2023, 2024, 2025))
    f1 = svg_chart('Price of household energy, UK, 2019 to 2025 (index, 2015 = 100)', [str(y) for y in yrs], [('Price', [float(x) for x in price])],
                   kind='line', ymin=50, ylabel='Index (2015 = 100)', source='Source: Office for National Statistics. Electricity, gas and other fuels', label_fmt=lambda v: '%.1f' % v, show=[(0, a21), (0, a23)], fig='Figure 1', w=460, h=380, fs=13)
    f2 = svg_chart('Average gas use per household, Great Britain, corrected for the weather, 2021 to 2025 (index, 2021 = 100)', [str(y) for y in yrs[2:]], [('Gas use', [float(x) for x in use])],
                   kind='bar', ymin=0, ylabel='Index (2021 = 100)', source='Source: Department for Energy Security and Net Zero', label_fmt=lambda v: '%.1f' % v, show=[(0, i) for i in range(5)], fig='Figure 2', w=460, h=380, fs=13)
    ext_a = svg_extract([f1, f2])
    use = [None, None] + use
    d1, d2, d3 = pct(price[a21], price[a22]), pct(price[a22], price[a23]), pct(price[a23], price[a24])
    c01 = safe(pct(price[a21], price[a23]), 1)
    eA = ped(price[a21], price[a22], use[a21], use[a22])
    assert -1 < eA < 0 and F(60) < d1 < F(66)                          # 'almost two thirds'

    b = lines([
        'After Russia invaded Ukraine in February 2022, the wholesale price of gas in Europe rose to several times its usual level. Europe '
        'had relied on Russia for much of its gas, and other suppliers could not raise their output quickly: new gas fields and import '
        'terminals take years to build.',
        'Most British homes are heated by gas boilers, and in the short run households have few alternatives. A household can turn the '
        'thermostat down, but it cannot replace its boiler or insulate its walls in a few weeks. So when the price of household energy rose by '
        'almost two thirds in 2022, average gas use fell by only about 13%, and households\' spending on energy rose steeply.',
        'To protect households, the government\'s Energy Price Guarantee limited the price per unit from October 2022, so that a household '
        'with typical use would pay around £2,500 a year, and every household received £400 off its electricity bills over the winter. '
        'Even so, many households fell into fuel poverty. Energy is a necessity, and the poorest households spend a much larger share of '
        'their income on it than the richest.',
        'As prices stayed high, some households fitted insulation, smart thermostats and heat pumps, and many changed their habits for good. '
        'When prices fell back in 2024, gas use did not rise.'])
    c = lines([
        'Heating homes is one of the largest sources of the UK\'s carbon emissions, and the UK has a legal target to reach net zero by 2050. '
        'Some economists argue that high energy prices are the most effective way to cut use. A higher price gives every household a reason '
        'to save energy, without the government having to decide how. They point out that the Energy Price Guarantee cost the government '
        'tens of billions of pounds and weakened that signal by holding prices down.',
        'Others say that because demand is so price inelastic in the short run, high prices mainly cause hardship rather than lower use. '
        'Low-income households, and tenants who cannot insulate a home they do not own, are the least able to respond. They favour grants '
        'for insulation and heat pumps, stricter energy efficiency standards for rented homes, and a lower \'social tariff\' for the poorest households.',
        'Heat pumps cost far more to install than gas boilers, although the government offers a grant of £7,500 towards one in England and '
        'Wales, and more for some rural homes. With electricity costing three to four times as much per unit as gas, many households would not save money by switching.',
        '\'Higher prices are the only reliable way to make households use less energy,\' argued one think tank. A charity for older people '
        'replied that \'cold homes cost lives, and the NHS pays the bill\'.'])
    q3, q4 = 'other suppliers could not raise their output quickly', 'Higher prices are the only reliable way to make households use less energy'
    context(B, T, 'Price elasticity of demand', title='Household energy', extract_a=ext_a,
        extracts=[('Extract B: Why households used only a little less gas when prices soared', b, XS2), ('Extract C: Should high prices be left to cut energy use?', c, XS2)],
        p01=('Using the data in Extract A (Figure 1), calculate the percentage change in the price of household energy between 2021 and 2023. Give your answer to one decimal place.',
             lib.calc2('%s%%' % fmt(c01, 1, True), '(%s − %s) ÷ %s × 100 = %s%%' % (fmt(price[a23], 1), fmt(price[a21], 1), fmt(price[a21], 1), fmt(c01, 3)),
                       'the right method with a rounding slip or no %% sign; OR the change divided by the 2023 value (%s%%). The change in index points (%s) is not a percentage change and scores 0'
                       % (fmt((price[a23] - price[a21]) * 100 / price[a23], 1), fmt(price[a23] - price[a21], 1)))),
        p02=('Explain how the data in Extract A suggest that the demand for household gas is price inelastic.',
             ['Price inelastic demand: quantity demanded changes by a smaller percentage than price (PED between 0 and −1)',
              '2021 to 2022: the price of energy rose by %s%% (%s to %s) but gas use fell by only %s%% (%s to %s): PED of roughly %s'
              % (fmt(d1, 1), fmt(price[a21], 1), fmt(price[a22], 1), fmt(-pct(use[a21], use[a22]), 1), fmt(use[a21], 1), fmt(use[a22], 1), fmt(eA, 1)),
              '2022 to 2023: the price rose by a further %s%% and gas use did not fall at all (%s to %s)' % (fmt(d2, 1), fmt(use[a22], 1), fmt(use[a23], 1)),
              '2023 to 2024: the price fell by %s%% but use hardly changed (%s to %s)' % (fmt(-d3, 1), fmt(use[a23], 1), fmt(use[a24], 1)),
              'Because the percentage change in use was much smaller than that in price, spending on energy rose in 2022',
              'Good answers note the limits: the price index covers electricity as well as gas, and falling real incomes, the Energy Price Guarantee and the £400 discount (Extract B) also affected use'])
        , p03=('Extract B (%s) states that \'%s\'.\n\nWith the help of a diagram, explain why a fall in the supply of gas in 2022 led to a large rise in its price.' % (where(b, q3), q3),
             ['Diagram: supply shifts left from S1 to S2 against a steep (price inelastic) demand curve, with a steep supply curve; price rises a lot (P1 to P2) and quantity falls a little (Q1 to Q2). Other accurate diagrams are credited',
              'Demand is price inelastic in the short run: gas is a necessity for heating and cooking, and there are few substitutes until a household changes its boiler or insulates (Extract B)',
              'Supply from other producers is price inelastic in the short run: new gas fields and import terminals take years to build, and storage is limited, so a higher price brings little extra supply',
              'With both curves inelastic, a large price rise is needed to cut the quantity demanded to the smaller quantity supplied: the rationing function of the price mechanism',
              'Data: the price of household energy rose by %s%% in 2022 while gas use fell by only %s%%' % (fmt(d1, 1), fmt(-pct(use[a21], use[a22]), 1)),
              'Demand may also have risen at the same time (stockpiling for winter, cold weather), adding to the rise in price',
              'The high price signals to producers to invest, so in the long run supply and demand become more elastic and the price falls back (Figure 1 after 2023)',
              'Good answers note that the Energy Price Guarantee held down the price households paid, so the rise they faced was smaller than the rise in the wholesale price',
              'A relevant, accurate diagram that is used is needed for the top of Level 3']),
        p04=('Extract C (%s) states that \'%s\'.\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that higher energy prices are the best way to reduce households\' use of energy.' % (where(c, q4), q4),
             ['Definitions: price elasticity of demand (short and long run); the signalling, incentive and rationing functions of price; negative externality',
              'Context: the price of energy rose by almost two thirds in 2022 and gas use fell by about 13%% (PED of roughly %s); use stayed low after prices fell in 2024 (Extract A)' % fmt(eA, 1),
              'For high prices: every household has an incentive to cut use, and the government does not need information on how each should do it; in the long run demand is more elastic as households insulate and switch to heat pumps; a carbon price makes the price reflect the external cost of emissions',
              'Against: in the short run demand is price inelastic, so high prices cut use little and mainly raise spending, causing hardship and fuel poverty (Extract B)',
              'o energy is a necessity with low income elasticity, so high prices are regressive: the poorest spend the largest share of income on it (Extract B)',
              'o some cannot respond: tenants cannot insulate a home they do not own (the landlord pays, the tenant benefits); households may not afford the upfront cost of insulation or a heat pump',
              'o cross price effects: with electricity three to four times the price of gas per unit (Extract C), switching to heat pumps does not pay; changing relative prices (lower levies on electricity) may matter more than the level of prices',
              'Alternatives: grants for insulation and heat pumps (subsidies for goods with positive externalities, such as the £7,500 grant); minimum efficiency standards for rented homes (regulation); a social tariff or targeted cash support that protects the poor while keeping the price signal; information such as smart meters',
              'Market failure arguments: emissions are a negative externality; information failure about savings from insulation; cold homes impose costs on the NHS (Extract C)',
              'Government failure arguments: the Energy Price Guarantee cost tens of billions and blunted the price signal (Extract C); grants may go to households who would have insulated anyway; regulation needs enforcement',
              'Evaluation: depends on the time period (PED rises over time), on how the poorest are protected, and on whether prices are combined with grants and standards; "best" and "only" should be challenged',
              'Examples: the Energy Price Guarantee (2022–23); Germany\'s 2022 plan, which paid households a lump sum based on past use so that each extra unit still cost the full price; the Boiler Upgrade Scheme grant of £7,500; Sweden\'s carbon tax (1991), with most homes now on heat pumps or district heating',
              'An overall assessment of whether higher prices are the best way to reduce household energy use']),
        source='AQA 2025 P1 Q01–Q04 (shape)', rating=1840, tpl='el_ctx',
        real='Real, checked 24 Dec 2026: the price index (Office for National Statistics, CPI for electricity, gas and other fuels, series D7CH); the changes in gas use, from which the index is worked out: down 13.3% in 2022, up 1.9% in 2023, down 12.3% from 2021 to 2024 and down 10.7% from 2021 to 2025 (Department for Energy Security and Net Zero, subnational consumption reports for 2024 and 2025). Checked 23 Dec 2026 on gov.uk: the Energy Price Guarantee (typical bill around £2,500 a year from October 2022) and the £400 Energy Bills Support Scheme discount; the Boiler Upgrade Scheme grant of £7,500 in England and Wales (£9,000 for some rural homes from 21 July 2026; recheck, it ends in 2028); the invasion in February 2022 and the 2050 net zero target. The people quoted are invented. '
             '01 is a percentage change from an index that is not at its base, where index points are the trap; 03 twins the inelastic-curves diagram of 2025 P1 Q03.')

def r_(x):
    from core import r
    return r(x, 0)
