"""Elasticity: two full Paper 1 Section A contexts (40 marks each), the shape of AQA 2024 and 2025 P1 Q01–Q04.

Every number in a stem or scheme is computed here and checked; all data is Areté illustrative data and says so. The
few real facts are named in each item's explanation."""
from core import F, pct, fmt, money, num, svg_chart, svg_extract
from t_el_data import safe
from ctx import lines, where, context, lib

T = 'Elasticity'
XS = 'Source: Areté illustrative extract, modelled on news reports, 2025'

def ped(p0, p1, q0, q1):
    return pct(q0, q1) / pct(p0, p1)

def register(B):
    # ================= Context: capping bus fares =================
    yrs = list(range(2015, 2026))
    fare = [F(x, 100) for x in (210, 215, 220, 225, 232, 238, 245, 250, 192, 194, 261)]       # £, average adult single fare paid
    jour = [F(x) for x in (1250, 1225, 1200, 1180, 1165, 560, 760, 1040, 1101, 1118, 1072)]   # millions of fare-paying adult journeys
    i22, i23, i24, i25 = (yrs.index(y) for y in (2022, 2023, 2024, 2025))
    SRC = 'Source: Areté illustrative data, modelled on Department for Transport bus statistics'
    f1 = svg_chart('Average adult single bus fare paid, England outside London, 2015 to 2025 (£)', [str(y) for y in yrs],
                   [('Fare', [float(x) for x in fare])], kind='line', ymin=1.5, ylabel='£', source=SRC, label_fmt=lambda v: '%.2f' % v,
                   show=[(0, i22), (0, i23), (0, i24)], fig='Figure 1', w=460, h=380, fs=13)
    f2 = svg_chart('Fare-paying adult bus journeys, England outside London, 2015 to 2025 (millions)', [str(y) for y in yrs],
                   [('Journeys', [float(x) for x in jour])], kind='bar', ylabel='Millions of journeys', source=SRC, label_fmt=lambda v: num(int(v)),
                   show=[(0, i22), (0, i23), (0, i24)], fig='Figure 2', w=460, h=380, fs=13)
    ext_a = svg_extract([f1, f2])
    c01 = safe(pct(fare[i24], fare[i25]), 1)
    e1, e2 = ped(fare[i22], fare[i23], jour[i22], jour[i23]), ped(fare[i24], fare[i25], jour[i24], jour[i25])
    tr = {y: fare[yrs.index(y)] * jour[yrs.index(y)] for y in (2022, 2023, 2024, 2025)}
    assert -1 < e1 < 0 and -1 < e2 < 0 and tr[2023] < tr[2022] and tr[2025] > tr[2024]
    assert all(x < jour[4] for x in jour[5:])   # journeys never got back to their 2019 level

    b = lines([
        'In January 2023 the government capped the price of a single bus ticket in England outside London at £2. Before the cap, '
        'a single fare on many rural and longer routes cost £4 or more. The government paid bus companies to make up the money they '
        'lost on each capped ticket. In January 2025 the cap was raised to £3, and in July 2026 the government announced that it would '
        'go back to £2 from January 2027.',
        'Passenger numbers rose after the cap was introduced, but by much less than some had hoped. Bus companies said that cutting '
        'fares brought in more passengers, but not enough to stop fare revenue falling. Many people who use buses have no car and '
        'would travel by bus whatever the fare, while most car owners did not switch, because for them the bus is slower and less convenient.',
        'Bus use outside London had been falling for decades. As incomes have risen, more households have bought cars, and many routes '
        'have been cut as passenger numbers fell, making buses less convenient still. Older and disabled people already travel free '
        'with a concessionary pass, so the cap mainly helped adults who pay full fares, many of them young people and workers on low incomes.',
        'Supporters of the cap say it helped households with the cost of living, and that each extra bus passenger can mean one less car '
        'on congested roads. Critics point out that the cap cost the government a large sum each year, and that much of the money went '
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
        extracts=[('Extract B: Cheaper fares bring passengers back, but at a cost', b, XS), ('Extract C: Is a cheap fare the best way to fill the buses?', c, XS)],
        p01=('Using the data in Extract A (Figure 1), calculate the percentage change in the average adult single bus fare paid between 2024 and 2025. Give your answer to one decimal place.',
             lib.calc2('%s%%' % fmt(c01, 1, True), '(%s − %s) ÷ %s × 100 = %s%%' % (money(fare[i25]), money(fare[i24]), money(fare[i24]), fmt(pct(fare[i24], fare[i25]), 3)),
                       'the right method with a rounding slip or no %% sign; OR the change divided by the 2025 fare (%s%%); OR the change in pounds only (%s)'
                       % (fmt((fare[i25] - fare[i24]) * 100 / fare[i25], 1), money(fare[i25] - fare[i24])))),
        p02=('Explain how the data in Extract A show that the demand for bus travel is price inelastic.',
             ['Price inelastic demand: the percentage change in quantity demanded is smaller than the percentage change in price (PED between 0 and −1)',
              'When the cap came in (2022 to 2023) the average fare fell from %s to %s (%s%%), but journeys rose only from %s million to %s million (%s%%): PED about %s'
              % (money(fare[i22]), money(fare[i23]), fmt(pct(fare[i22], fare[i23]), 1), num(jour[i22]), num(jour[i23]), fmt(pct(jour[i22], jour[i23]), 1, True), fmt(e1, 2)),
              'When the cap was raised (2024 to 2025) the fare rose %s%% (%s to %s) and journeys fell only %s%% (%s million to %s million): PED about %s'
              % (fmt(pct(fare[i24], fare[i25]), 1), money(fare[i24]), money(fare[i25]), fmt(-pct(jour[i24], jour[i25]), 1), num(jour[i24]), num(jour[i25]), fmt(e2, 2)),
              'So fare revenue moved with the fare: about £%s million in 2022, £%s million in 2023 (lower after the cut) and £%s million in 2025 (higher after the rise)'
              % (num(int(r_(tr[2022]))), num(int(r_(tr[2023]))), num(int(r_(tr[2025])))),
              'Values read from the figures may be approximate: credit any reasonable reading',
              'Good answers note the limits: journeys were still recovering after the pandemic (below their 2019 level), so not all of the 2023 rise was caused by the fare, and the figures are averages for all routes'])
        , p03=('Extract B (%s) states that \'%s\'.\n\nWith the help of a diagram, explain why a cut in bus fares may reduce the total revenue that bus companies receive from fares.' % (where(b, q3), q3),
             ['Total revenue = price × quantity. When demand is price inelastic, a fall in price causes a proportionately smaller rise in quantity demanded, so total revenue falls',
              'Diagram: a steep demand curve for bus travel; the fare falls from P1 to P2 and journeys rise from Q1 to Q2. Revenue lost on journeys already made, (P1 − P2) × Q1, is larger than revenue gained on the extra journeys, P2 × (Q2 − Q1). Other accurate diagrams are credited',
              'Data: the fare fell %s%% in 2023 but journeys rose only %s%%' % (fmt(-pct(fare[i22], fare[i23]), 1), fmt(pct(jour[i22], jour[i23]), 1)),
              'Why demand is inelastic: many passengers have no car, so there is no close substitute (Extract B %s)' % where(b, 'Many people who use buses have no car') + '; travel to work and school is a necessity; for car owners the bus is a poor substitute because it is slower and less convenient',
              'Non-price factors (frequency, reliability, journey time) matter more to many travellers than the fare, so a lower fare attracts few new passengers',
              'Concessionary pass holders pay nothing, so a fare change does not affect their journeys at all',
              'PED may be higher in the long run, as people change habits, sell a car or move job, so the fall in revenue may shrink over time',
              'Good answers note that bus companies were paid by the government for lost revenue, so their total income need not fall, even though fare revenue does',
              'A relevant, accurate diagram that is used is needed for the top of Level 3']),
        p04=('Extract C (%s) states that \'%s\'.\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that capping bus fares is the best way to increase the number of people who travel by bus.' % (where(c, q4), q4),
             ['Definitions: price elasticity of demand; a fare cap as a maximum price paid for by a subsidy to bus companies; cross and income elasticity of demand',
              'Context: the £2 cap from January 2023, £3 from January 2025 and back to £2 from January 2027 (Extract B); average fare fell from %s to %s and journeys rose from %s million to %s million (Extract A)' % (money(fare[i22]), money(fare[i23]), num(jour[i22]), num(jour[i23])),
              'For the cap: a lower price raises quantity demanded (extension along the demand curve); helps low-income passengers with the cost of living (equity); each extra passenger may mean one less car journey, cutting congestion and pollution (negative externalities of car use); a simple fare is easier to understand',
              'Against: demand is price inelastic (PED about %s), so the cap buys few extra journeys per pound spent; most of the subsidy goes to passengers who would travel anyway (Extract B %s)' % (fmt(e1, 2), where(b, 'much of the money went to people who would have taken the bus anyway')),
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
        real='Real, checked 23 Dec 2026 on gov.uk (national bus fare cap written statements): the £2 cap from January 2023, £3 from January 2025 and the return to £2 from January 2027 announced in July 2026, in England outside London; the fuel duty freeze. Recheck the cap if it changes again. All figures are illustrative. '
             '01 twins the percentage change of 2019 P1 Q01; 03 the inelastic-demand diagram of 2024 P1 Q03; 04 "evaluate the view that X is the best way to".')

    # ================= Context: household energy =================
    yrs = list(range(2019, 2026))
    price = [F(x, 10) for x in (38, 36, 41, 82, 94, 64, 62)]                       # pence per kWh
    use = [F(x) for x in (12400, 12700, 12300, 10800, 10400, 10600, 10500)]       # kWh per household per year
    a21, a22, a23, a24 = (yrs.index(y) for y in (2021, 2022, 2023, 2024))
    SRC = 'Source: Areté illustrative data, modelled on Ofgem and DESNZ energy statistics'
    f1 = svg_chart('Average price of household gas, Great Britain, 2019 to 2025 (pence per kWh)', [str(y) for y in yrs], [('Price', [float(x) for x in price])],
                   kind='line', ylabel='Pence per kWh', source=SRC, label_fmt=lambda v: '%.1f' % v, show=[(0, a21), (0, a22)], fig='Figure 1', w=460, h=380, fs=13)
    f2 = svg_chart('Average gas use per household, Great Britain, 2019 to 2025 (kWh a year)', [str(y) for y in yrs], [('Gas use', [float(x) for x in use])],
                   kind='bar', ymin=0, ylabel='kWh a year', source=SRC, label_fmt=lambda v: num(int(v)), show=[(0, a21), (0, a22)], fig='Figure 2', w=460, h=380, fs=13)
    ext_a = svg_extract([f1, f2])
    sp = [p * u / 100 for p, u in zip(price, use)]                                 # £ a year
    d01 = sp[a22] - sp[a21]
    assert abs(d01 - int(d01) - F(1, 2)) > F(1, 20)
    ans = int(r_(d01))
    eA, eB, eC = ped(price[a21], price[a22], use[a21], use[a22]), ped(price[a22], price[a23], use[a22], use[a23]), ped(price[a23], price[a24], use[a23], use[a24])
    assert all(-1 < e < 0 for e in (eA, eB, eC)) and price[a22] == 2 * price[a21]
    assert F(1, 10) < -pct(use[a21], use[a22]) / 100 < F(13, 100)       # 'by little more than a tenth'

    b = lines([
        'After Russia invaded Ukraine in February 2022, the wholesale price of gas in Europe rose to several times its usual level. Europe '
        'had relied on Russia for much of its gas, and other suppliers could not raise their output quickly: new gas fields and import '
        'terminals take years to build.',
        'Most British homes are heated by gas boilers, and in the short run households have few alternatives. A household can turn the '
        'thermostat down, but it cannot replace its boiler or insulate its walls in a few weeks. So when the price of household gas doubled '
        'in 2022, average use fell by little more than a tenth, and households\' spending on gas rose steeply.',
        'To protect households, the government\'s Energy Price Guarantee limited the price per unit from October 2022, so that a household '
        'with typical use would pay around £2,500 a year, and every household received £400 off its electricity bills over the winter. '
        'Even so, many households fell into fuel poverty. Energy is a necessity, and the poorest households spend a much larger share of '
        'their income on it than the richest.',
        'As prices stayed high, some households fitted insulation, smart thermostats and heat pumps, and many changed their habits for good. '
        'When prices fell back in 2024, gas use hardly rose.'])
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
        extracts=[('Extract B: Why households used only a little less gas when prices soared', b, XS), ('Extract C: Should high prices be left to cut energy use?', c, XS)],
        p01=('Using the data in Extract A (Figures 1 and 2), calculate the change in the average household\'s annual spending on gas between 2021 and 2022. Give your answer to the nearest pound.',
             lib.calc2('+£%d (a rise of £%d)' % (ans, ans), 'spending = price × use: 2021 %s p × %s kWh = %s; 2022 %s p × %s kWh = %s; change = %s'
                       % (fmt(price[a21], 1), num(use[a21]), money(sp[a21]), fmt(price[a22], 1), num(use[a22]), money(sp[a22]), money(d01)),
                       'the right method with a rounding slip; OR the answer left in pence (%s p); OR the right method with a slip in one year\'s spending'
                       % num(int(r_(d01 * 100))))),
        p02=('Explain how the data in Extract A show that the demand for household gas was price inelastic between 2021 and 2024.',
             ['Price inelastic demand: quantity demanded changes by a smaller percentage than price (PED between 0 and −1)',
              '2021 to 2022: price doubled (%s p to %s p, +100%%) but use fell only %s%% (%s to %s kWh): PED about %s'
              % (fmt(price[a21], 1), fmt(price[a22], 1), fmt(-pct(use[a21], use[a22]), 1), num(use[a21]), num(use[a22]), fmt(eA, 2)),
              '2022 to 2023: price rose a further %s%% and use fell %s%%: PED about %s' % (fmt(pct(price[a22], price[a23]), 1), fmt(-pct(use[a22], use[a23]), 1), fmt(eB, 2)),
              '2023 to 2024: price fell %s%% but use rose only %s%%: PED about %s' % (fmt(-pct(price[a23], price[a24]), 1), fmt(pct(use[a23], use[a24]), 1), fmt(eC, 2)),
              'So spending on gas rose with the price: about %s a year in 2021, %s in 2022 and %s in 2023' % (money(sp[a21], 0), money(sp[a22], 0), money(sp[a23], 0)),
              'Values read from the figures may be approximate: credit any reasonable reading',
              'Good answers note the limits: weather, the Energy Price Guarantee and the £400 discount (Extract B) and falling real incomes also affected use; the small rise after 2023 may show lasting changes (insulation, habits), which are long-run effects'])
        , p03=('Extract B (%s) states that \'%s\'.\n\nWith the help of a diagram, explain why a fall in the supply of gas in 2022 led to a large rise in its price.' % (where(b, q3), q3),
             ['Diagram: supply shifts left from S1 to S2 against a steep (price inelastic) demand curve, with a steep supply curve; price rises a lot (P1 to P2) and quantity falls a little (Q1 to Q2). Other accurate diagrams are credited',
              'Demand is price inelastic in the short run: gas is a necessity for heating and cooking, and there are few substitutes until a household changes its boiler or insulates (Extract B)',
              'Supply from other producers is price inelastic in the short run: new gas fields and import terminals take years to build, and storage is limited, so a higher price brings little extra supply',
              'With both curves inelastic, a large price rise is needed to cut the quantity demanded to the smaller quantity supplied: the rationing function of the price mechanism',
              'Data: the household price doubled (%s p to %s p) while use fell %s%%' % (fmt(price[a21], 1), fmt(price[a22], 1), fmt(-pct(use[a21], use[a22]), 1)),
              'Demand may also have risen at the same time (stockpiling for winter, cold weather), adding to the rise in price',
              'The high price signals to producers to invest, so in the long run supply and demand become more elastic and the price falls back (Figure 1 after 2023)',
              'Good answers note that the Energy Price Guarantee held down the price households paid, so the rise they faced was smaller than the rise in the wholesale price',
              'A relevant, accurate diagram that is used is needed for the top of Level 3']),
        p04=('Extract C (%s) states that \'%s\'.\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that higher energy prices are the best way to reduce households\' use of energy.' % (where(c, q4), q4),
             ['Definitions: price elasticity of demand (short and long run); the signalling, incentive and rationing functions of price; negative externality',
              'Context: price doubled in 2022 and use fell by little more than a tenth (PED about %s); use stayed low after prices fell in 2024 (Extract A)' % fmt(eA, 2),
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
        real='Real, checked 23 Dec 2026 on gov.uk: the Energy Price Guarantee (typical bill around £2,500 a year from October 2022) and the £400 Energy Bills Support Scheme discount; the Boiler Upgrade Scheme grant of £7,500 in England and Wales (£9,000 for some rural homes from 21 July 2026; recheck, it ends in 2028); the invasion in February 2022 and the 2050 net zero target. All figures are illustrative. '
             '01 is a two-step calculation (spending = price × quantity) with a pence-to-pounds conversion; 03 twins the inelastic-curves diagram of 2025 P1 Q03.')

def r_(x):
    from core import r
    return r(x, 0)
