"""Elasticity: Paper 1 Section A 9-mark parts (with a short numbered extract) and Section B essay pairs (15 + 25).

9-mark shapes: AQA 2024 P1 Q03 (demand shifts against inelastic supply, with a diagram), 2025 P1 Q03 (supply shifts
against inelastic demand), 2024 P1 Q07 ("explain how and to what extent", answered with elasticity). Essay shapes:
AQA 2019 P1 Q13-Q14 (minimum price and PED/PES), Nov 2021 P1 Q11-Q12 (cross elasticity), 2023 P3 Q32 (price
fluctuations), and for spec points no paper has set as an essay (factors affecting PED, YED and PES, spec 4.1.3.2 and
4.1.3.4) the 15-mark "Explain the factors ..." shape of 2023 P1 Q11. Quote line numbers are computed from the extract."""
import re
from core import lib, cite

T = 'Elasticity'
note = lib.note
SRC = lib.ILLUS_X + ', 2025'
EXPL9 = ('Leith writes the answer by hand; Claude or Codex marks it with one exact mark from the level descriptors (no ticking rows). '
         'The 0-mark rows are AQA-style indicative content. ')

def nine(B, sub, rating, src, title, lines, phrase, cmd, diagram, points, note_=''):
    ref = lib.lines_of(lines, phrase)
    q = title + '\n\nStudy Extract B and then answer the question which follows.\n\nExtract B\n\n' + lib.numbered(lines) + '\n\n' + SRC
    stem = "Extract B (%s) states that '%s'.\n\n%s" % (ref, phrase, cmd)
    at = lambda t: cite(t, lambda p: lib.lines_of(lines, p))  # [[phrase]] -> its computed line numbers
    B.exam(T, sub, q, parts=[('03', stem, lib.L9() + [note('Suggested diagram: ' + at(diagram))] + [note(at(p)) for p in points])],
           source=src, rating=rating, explanation=EXPL9 + note_, tpl='el_nine', detail='Section A · 9-mark')

def essay(B, sub, rating, src, labels, stim, p15, p25, note_):
    B.exam(T, sub, stim, parts=[(labels[0], p15[0], lib.L15() + [note(x) for x in p15[1]]),
                                (labels[1], p25[0], lib.L25(data=False) + [note(x) for x in p25[1]])],
           source=src, rating=rating, explanation=lib.ESS_EXPL + note_, tpl='el_essay', detail='Section B · essay pair')

def register(B):
    # ---------------- 9-markers ----------------
    L = ["A stadium tour by one of the world's best-known singers sold out within minutes last",
         "year. The venues held 70 000 to 90 000 people a night, and the number of dates was",
         "fixed months in advance. Fans who missed out turned to resale websites, where some",
         "tickets changed hands for more than ten times their face value.",
         "Promoters point out that a venue cannot add seats when demand rises, and that the",
         "singer's diary allowed no extra nights. 'When the number of seats is fixed, any rise",
         "in demand shows up only in the price,' said one ticketing analyst."]
    nine(B, 'Perfectly inelastic supply', 1700, 'AQA 2024 P1 Q03', 'Concert tickets', L,
         "When the number of seats is fixed, any rise in demand shows up only in the price",
         'With the help of a diagram, explain why an increase in demand for tickets to a popular concert tour can lead to a very large rise in their market price.',
         'supply of seats perfectly price inelastic (vertical at the venue capacity, [[The venues held 70 000 to 90 000 people a night]]); demand shifts right from D1 to D2; price rises from P1 to P2 with no change in quantity. A steep (inelastic) supply curve with a small rise in quantity is also credited',
         ['Why demand rose: popularity of the artist, social media, incomes, few substitutes for seeing that singer live',
          'Supply is fixed in the short run: capacity of the venues and the number of dates ([[the number of dates was fixed months in advance]]; [[a venue cannot add seats when demand rises]]), so PES = 0',
          'At the old price there is excess demand; tickets are rationed by price on resale sites ([[turned to resale websites]]), price rises until quantity demanded falls back to the number of seats',
          'Demand for the tickets is itself price inelastic for keen fans (few substitutes, a one-off event), so a large price rise is needed to choke off the excess demand',
          'The size of the price rise depends on how far demand shifts and on PES; the face value set by promoters does not change the market-clearing price, it just moves the gain to resellers',
          'Level 3 answers use the diagram to show the excess demand at the face value and the adjustment to the new equilibrium'])

    L = ["Spain grows almost half the world's olive oil. Two years of drought and record",
         "summer heat cut its harvest roughly in half, and the price of olive oil in British",
         "shops more than doubled. Olive trees take years to recover from drought, and new",
         "groves take four or five years to produce a crop.",
         "Shoppers kept buying. Many cooks see olive oil as a staple with no real",
         "substitute, and even at the higher price a bottle lasts several weeks. Sales",
         "volumes fell, but by much less than prices rose."]
    nine(B, 'PED and price changes', 1720, 'AQA 2025 P1 Q03', 'The price of olive oil', L,
         "Sales volumes fell, but by much less than prices rose",
         'With the help of a diagram, explain why a fall in the supply of olive oil led to a large rise in its price.',
         'supply shifts left (S1 to S2) against a steep (price inelastic) demand curve; price rises from P1 to P2 by proportionately more than quantity falls (Q1 to Q2). A second, flatter demand curve showing a smaller price rise for the same supply shift is credited',
         ['Drought and heat reduce yields ([[Two years of drought and record summer heat cut its harvest roughly in half]]): at every price less is supplied, so supply shifts left',
          'Excess demand at the old price; price rises to ration the smaller quantity',
          'Demand is price inelastic: few close substitutes in many recipes, habit, a small share of the household budget (a bottle lasts weeks, [[even at the higher price a bottle lasts several weeks]])',
          'So the % fall in quantity demanded is much smaller than the % rise in price ([[Sales volumes fell, but by much less than prices rose]]); the price must rise a long way to clear the market',
          'Supply is also inelastic in the short run: trees take years to recover and new groves four or five years to crop ([[Olive trees take years to recover from drought, and new groves take four or five years to produce a crop]]), so higher prices bring little extra supply quickly',
          'Total spending on olive oil rises because demand is inelastic: a link Level 3 answers may make'])

    L = ["Since 2018 drinks makers in the UK have paid a levy on soft drinks with added",
         "sugar, charged per litre and higher for the most sugary drinks. Many firms cut the",
         "sugar in their recipes to avoid it, but some best-selling brands kept their recipes",
         "and passed most of the levy on to shoppers.",
         "From January 2028 it will also cover bottled milkshakes and sweetened milk drinks.",
         "Retailers warn that, for brands with loyal customers, 'most of any tax ends up in",
         "the price, so people pay more and drink almost as much as before'."]
    nine(B, 'Elasticity and the incidence of a tax', 1760, 'AQA 2024 P1 Q03 (shape)', 'The soft drinks levy', L,
         "most of any tax ends up in the price, so people pay more and drink almost as much as before",
         'With the help of a diagram, explain how the price elasticity of demand for a sugary drink affects how much of a tax on it is paid by consumers.',
         'supply shifts vertically up by the tax (S to S + tax) against a steep demand curve; consumers\' share (P2 − P1) larger than producers\' share (P1 − P3); tax revenue rectangle shown. A second diagram with elastic demand, where producers bear most, is credited',
         ['A specific tax is a cost to the firm; supply shifts up by the amount of the tax per litre',
          'The incidence (who pays) depends on the relative elasticities of demand and supply',
          'Price inelastic demand (brand loyalty, habit, few close substitutes for that brand, [[some best-selling brands kept their recipes and passed most of the levy on to shoppers]]) means firms can pass most of the tax on: price rises by nearly the full tax and quantity falls little ([[drink almost as much as before]])',
          'With elastic demand (many substitutes, for example own-label or sugar-free versions) firms would lose many sales if they raised price, so producers bear more of the tax',
          'So an inelastic demand raises tax revenue but changes behaviour little: links to the aim of reducing consumption',
          'Reformulation ([[Many firms cut the sugar in their recipes to avoid it]]) is a way for firms to escape the tax altogether'])

    L = ["A large technology firm has announced a new research campus on the edge of a small",
         "university city, bringing around 4 000 well-paid jobs over the next three years.",
         "Estate agents expect rents to rise sharply. The city is ringed by green belt land,",
         "most building plots are already in use, and new homes take two to three years to",
         "plan and build. Developers say they are keen to build more, but only once they can",
         "secure land and planning permission. Some landlords have already begun to",
         "convert offices into flats."]
    nine(B, 'Price elasticity of supply: determinants', 1790, 'AQA 2024 P1 Q07', 'Housing near a new campus', L,
         "new homes take two to three years to plan and build",
         'With the help of a diagram, explain how, and to what extent, the arrival of the new jobs is likely to affect rents in the city.',
         'demand for rented housing shifts right (D1 to D2) against a steep (price inelastic) supply curve: rent rises from R1 to R2 by much more than the quantity of homes (Q1 to Q2). A long-run supply curve that is more elastic, with a smaller rise in rent, is credited',
         ['Demand rises: 4 000 new well-paid jobs, many filled by people moving in ([[bringing around 4 000 well-paid jobs over the next three years]]); higher incomes raise demand for better housing',
          'Excess demand at the old rent; rents rise to ration the existing homes',
          'How far depends on PES: supply is inelastic in the short run because land is scarce (green belt, [[The city is ringed by green belt land, most building plots are already in use]]), building takes two to three years, and planning permission is slow ([[only once they can secure land and planning permission]])',
          'Extent: a large rise in rent in the short run, smaller in the long run as new homes and office conversions ([[convert offices into flats]]) add supply; also depends on how many workers commute from elsewhere',
          '"To what extent" is answered by naming the elasticity and the time period, as the 2024 examiners\' report asks'])

    L = ["In January 2023 the government capped single bus fares in most of England at £2.",
         "The cap was raised to £3 in January 2025. Bus companies were compensated for the",
         "difference while the £2 cap lasted.",
         "Studies of bus travel suggest that passengers respond only a little to fare changes",
         "in the short run: many have no car and no other way to get to work or school. Over",
         "several years, though, higher fares can push people towards cars, bikes and lifts,",
         "so the long-run response is larger."]
    nine(B, 'PED and total revenue', 1730, 'AQA 2025 P1 Q03 (shape)', 'Bus fares', L,
         "passengers respond only a little to fare changes in the short run",
         'With the help of a diagram, explain why raising the fare cap from £2 to £3 is likely to increase the total revenue from bus fares in the short run.',
         'a steep (price inelastic) demand curve with two revenue rectangles: P1 × Q1 at £2 and P2 × Q2 at £3; the revenue gained from the higher fare (P2 − P1) × Q2 is larger than the revenue lost from fewer passengers (Q1 − Q2) × P1',
         ['Total revenue = price × number of journeys; a fare rise raises revenue when demand is price inelastic (PED between 0 and −1)',
          'Demand is inelastic in the short run: few substitutes for people with no car ([[many have no car and no other way to get to work or school]]), bus fares a necessity for getting to work or school',
          'The 50% rise in the fare (£2 to £3) causes a smaller % fall in journeys, so revenue rises',
          'In the long run demand becomes more elastic as people switch to cars, bikes and lifts ([[higher fares can push people towards cars, bikes and lifts]]), so revenue gains may shrink or reverse',
          'Not all fares are at the cap, and concession passes are unaffected, so the effect on total revenue is diluted'])

    L = ["Households in England can get a grant of £7 500 towards the cost of replacing a gas",
         "boiler with a heat pump. The grant was raised from £5 000 in 2023 to boost",
         "take-up, which had been far below the government's target.",
         "Installers say demand jumped after the rise, but there are too few trained",
         "engineers to fit heat pumps, and training a new installer takes months. Some",
         "firms have long waiting lists and have raised their prices."]
    nine(B, 'Elasticity and subsidies', 1820, 'AQA 2024 P1 Q07 (shape)', 'Heat pump grants', L,
         "there are too few trained engineers to fit heat pumps, and training a new installer takes months",
         'With the help of a diagram, explain how, and to what extent, a larger grant is likely to increase the number of heat pumps installed.',
         'demand for installed heat pumps shifts right by the extra grant (a grant to the buyer lowers the net price), against an inelastic (steep) supply curve: the price charged rises from P1 to P2 and quantity rises only a little (Q1 to Q2). A subsidy shown as a supply shift with the same result is credited',
         ['The grant lowers the net cost to households, so at each price charged more households want a heat pump: demand rises ([[Installers say demand jumped after the rise]])',
          'The rise in installations depends on PES: with too few engineers and slow training ([[there are too few trained engineers to fit heat pumps, and training a new installer takes months]]), supply is price inelastic in the short run',
          'So much of the grant is taken up by higher prices charged by installers ([[have raised their prices]]) rather than more installations: the incidence of a subsidy falls on the less elastic side',
          'Over time PES rises as more engineers are trained and firms expand, so installations rise more in the long run',
          'Also depends on PED: if heat pumps are still seen as dear and disruptive, demand may be fairly unresponsive to a lower net price',
          '"To what extent" is answered by the elasticities and the time period'])

    L = ["Good weather has given British farmers one of the biggest potato harvests for a",
         "decade. But many growers say it has been a bad year. Supermarkets have cut the",
         "prices they pay, and some farmers have left potatoes in the ground because the price",
         "would not cover the cost of lifting them.",
         "'Consumers don't eat twice as many chips just because potatoes are cheap,' said",
         "one grower. 'A big crop can mean a small income.'"]
    nine(B, 'PED and total revenue', 1750, 'AQA 2025 P1 Q03 (shape)', 'A bumper harvest', L,
         "A big crop can mean a small income",
         'With the help of a diagram, explain why a bumper harvest can reduce the total revenue that farmers receive.',
         'supply shifts right (S1 to S2) against a steep (price inelastic) demand curve; price falls from P1 to P2 by proportionately more than quantity rises (Q1 to Q2); the revenue rectangles show P2 × Q2 smaller than P1 × Q1',
         ['Good weather raises yields, so supply shifts right ([[Good weather has given British farmers one of the biggest potato harvests]])',
          'Excess supply at the old price; price falls until the extra potatoes are bought',
          'Demand for potatoes is price inelastic: a staple, a small share of spending, people do not eat much more when it is cheaper ([[Consumers don\'t eat twice as many chips just because potatoes are cheap]])',
          'So the % fall in price is larger than the % rise in quantity sold, and total revenue (P × Q) falls',
          'Some of the crop is not even sold ([[some farmers have left potatoes in the ground]]): if the price is below the cost of lifting, farmers leave it, which cuts their revenue further',
          'Supermarkets\' buying power ([[Supermarkets have cut the prices they pay]]) may push farm-gate prices down even more'])

    # ---------------- essay pairs ----------------
    essay(B, 'Elasticity and minimum prices', 1850, 'AQA 2019 P1 Q13–Q14', ('13', '14'),
          'In 2018 Scotland introduced a minimum price for each unit of alcohol, later raised. Supporters point to '
          'an official estimate that it cut deaths caused directly by alcohol by around 13%. Critics argue that heavy '
          'drinkers, whose demand is least responsive to price, simply cut back on other spending, while supermarkets '
          'keep the extra revenue.',
          ('Explain how the effects of a minimum price for a good depend on its price elasticity of demand and its price elasticity of supply.',
           ['Definition: a minimum price is a legal floor set above the equilibrium price; diagram with excess supply at the floor',
            'PED decides how far consumption falls: with inelastic demand quantity demanded falls little, so a minimum price raises spending and cuts consumption only a little; with elastic demand consumption falls a lot',
            'PES decides how much extra is offered at the higher price: with elastic supply, excess supply is large (for a farm product, surpluses the state may have to buy); with inelastic supply, little extra is offered',
            'The size of the excess supply at the floor grows with both elasticities: two diagrams with different slopes',
            'Revenue: with inelastic demand, sellers\' revenue rises (they keep the extra margin, unlike a tax)',
            'Elasticities differ between groups (heavy vs moderate drinkers) and between the short and long run',
            'Level 3: a selection of these, developed with diagrams, linked to the question; no evaluation needed']),
          ('Evaluate the view that a minimum unit price is the best way for a government to reduce the harm caused by alcohol.',
           ['Market failure: alcohol a demerit good, negative consumption externalities (NHS costs, crime), information failure and present bias',
                  'For: targets cheap, strong drinks bought by heavy drinkers; the 13% fall in deaths; raises price without raising tax; no extra cost to the state',
                  "Against: heavy drinkers' demand is the least price elastic, so they may keep drinking and cut spending on food; regressive; revenue goes to retailers, not the government",
                  'Alternatives: higher alcohol duty (revenue for the NHS, but firms may absorb it in price-cutting), advertising limits and labelling, nudges, treatment services, licensing hours',
                  'Risks: cross-border shopping, illegal sales, substitution to other drugs (positive XED); government failure from setting the wrong price',
                  'Depends on: the PED of different groups, the level of the price, how it is combined with other policies, the time period',
                  'Examples: Scotland (50p a unit from 2018, 65p from 2024) and Wales (50p from 2020); the reform of UK alcohol duty in 2023, which taxes stronger drinks more; the sugar levy of 2018, where firms changed their recipes',
                  'An overall assessment of whether a minimum unit price is the "best" way, judging it against named alternatives']),
          'Twins the 2019 P1 essay pair (minimum price and elasticities, then a policy judgement). The Scotland facts in the stimulus are real (minimum unit pricing from May 2018; Public Health Scotland\'s 2023 estimate of about a 13% fall in deaths wholly caused by alcohol).')

    essay(B, 'Cross and income elasticity of demand', 1870, 'AQA Nov 2021 P1 Q11–Q12', ('11', '12'),
          'When a large supermarket raised the price of its branded breakfast cereals, sales of its own-label cereals '
          'rose sharply. During the cost-of-living squeeze of 2022 and 2023, discount supermarkets gained market share '
          'while restaurant chains closed branches. Firms watch these patterns closely when setting prices and planning '
          'which products to sell.',
          ('Explain how firms can use estimates of cross elasticity of demand and income elasticity of demand when making decisions.',
           ['Definitions and formulas of XED and YED; signs and values (substitutes +, complements −, unrelated 0; inferior −, necessity 0 to 1, luxury above 1)',
            'XED and pricing: a firm with close substitutes (high positive XED with rivals) will lose sales if it raises its price, so may compete on non-price factors; it can set prices across its own range to avoid cannibalising sales',
            'XED and complements: pricing one good low to sell a complement (printers and ink, consoles and games); bundles',
            'YED and planning: in a recession demand for luxuries falls most and inferior goods gain (the stimulus); firms can change their product mix, plan capacity and stock, target markets as incomes grow abroad',
            'YED and long-run growth: products with high YED grow faster than the economy',
            'Limits: estimates are based on past data and other things change; values differ between consumers and over time',
            'Level 3: a selection developed with examples, both XED and YED used']),
          ('Assess the view that a firm facing price inelastic demand for its product will always be able to increase its profits by raising its price.',
           ['Inelastic demand: a price rise increases total revenue; fewer units sold cut total cost, so profit rises: diagram with revenue rectangles',
                  'But PED varies along a demand curve: as price rises demand becomes more elastic, so repeated rises eventually cut revenue',
                  "The firm's own demand is more elastic than the market's: rivals' prices, XED with substitutes, entry by new firms attracted by profit (contestability)",
                  'Long run: consumers find substitutes, so demand becomes more elastic; reputation and loyalty may be damaged',
                  'Regulation and competition policy (for example price caps in utilities), bad publicity',
                  'A profit maximiser already at MC = MR would not gain from a further price rise; a monopolist always prices on the elastic part of its demand curve',
                  'Objectives other than profit (market share, growth, satisficing)',
                  'Examples: Netflix, which raised prices several times and still gained customers; Royal Mail, whose first-class stamp more than doubled in price in five years while letters fell away; UK water and energy companies, whose prices are limited by regulators; EpiPen in the USA, where a series of price rises ended in public anger',
                  'An overall assessment, challenging the word "always"']),
          'Twins the Nov 2021 P1 essay 2 (cross elasticity, then a judgement). The 15-marker extends Q11 to YED, a 4.1.3.2 point no essay has set.')

    essay(B, 'Determinants of PED', 1880, 'AQA 2023 P1 Q11–Q12 (shape)', ('09', '10'),
          'The main rate of UK fuel duty has not risen since 2011. It was cut by 5p a litre in March 2022, and at Budget '
          '2026 the government extended the cut to the end of June 2027. The government says this has '
          'helped households and firms with the cost of driving. Environmental groups argue that higher fuel duty is '
          'needed to cut emissions and congestion, though motoring groups say drivers have little choice but to keep '
          'driving.',
          ('Explain the factors that determine the price elasticity of demand for a good, and why it is often greater in the long run than in the short run.',
           ['Definition and formula; ranges (inelastic, elastic, unitary, perfectly elastic and inelastic)',
            'Availability and closeness of substitutes; whether the good is defined broadly (fuel) or narrowly (one brand of fuel)',
            'Share of income spent on the good; necessity vs luxury; habit and addiction',
            'Time: in the short run consumers are tied to existing habits and equipment (their car, where they live and work); over time they find and switch to substitutes (more efficient or electric cars, public transport, moving home), so demand becomes more elastic',
            'Examples: fuel, cigarettes, a single brand vs the whole product',
            'Level 3: several factors, each with a mechanism and example, and a clear explanation of the time factor']),
          ('Evaluate the view that the government should raise fuel duty to reduce emissions and congestion.',
           ['Market failure: negative production and consumption externalities of driving (CO2, local air pollution, congestion); MSC above MPC; diagram with a tax equal to the external cost',
                  'For: internalises the externality, raises revenue (which could fund public transport), long-run demand more elastic so behaviour changes over time',
                  "Against: short-run demand is very inelastic, so emissions fall little at first (the motoring groups' point); regressive; hits rural households and firms with no alternatives; raises costs and inflation",
                  'Fuel duty is a poor match for congestion, which depends on where and when people drive: road pricing targets congestion better',
                  'Alternatives: road pricing, regulation (the phase-out of new petrol and diesel cars), subsidies for public transport and EVs, information and nudges',
                  'Political and government failure: the long freeze shows the difficulty of raising it; the EV transition shrinks the tax base',
                  'Examples: the London congestion charge (2003), which aims at place and time; the protests in France in 2018, which stopped a rise in fuel tax; Norway, where low taxes on electric cars made them almost all of new sales',
                  'An overall assessment of whether raising fuel duty is the right policy, and in what form']),
          'Factors affecting PED (spec 4.1.3.2) have not had their own essay; this borrows the 15-mark "Explain the determinants of ..." shape of 2023 P1 Q11. The stimulus facts are real and were checked on 23 Dec 2026: the main rate has not risen since 2011; the 5p cut of March 2022 (unleaded 52.95p a litre) was extended at Budget 2026 to 30 June 2027, with the full rate plus RPI due back on 1 July 2027 (HMRC policy paper "Extension to the cut in Fuel Duty rates to July 2027", 10 Dec 2026). Recheck before reuse after June 2027.')

    essay(B, 'Price elasticity of supply: determinants', 1910, 'AQA 2023 P3 Q32 (shape)', ('11', '12'),
          'The world prices of farm products such as cocoa, coffee, wheat and olive oil swing far more than the prices of '
          'most manufactured goods. In some years prices double; in others they fall below the cost of production. Some '
          'economists argue that governments should hold buffer stocks to smooth these swings; others say that '
          'intervention usually makes things worse.',
          ('Explain the factors that influence the price elasticity of supply of a product, and why the prices of agricultural products tend to fluctuate more than the prices of manufactured goods.',
           ['Definition and formula of PES; ranges',
            'Factors: time (momentary, short run, long run); spare capacity; stocks and how easily the good can be stored; mobility of factors of production; how quickly output can be produced (growing seasons, trees take years)',
            'Farm supply is inelastic in the short run (planted a season or years ahead) and shifts with the weather and disease; demand for food is price inelastic',
            'With both curves inelastic, a supply shift (good or bad harvest) causes a large change in price: diagram',
            'Manufactured goods: spare capacity, stocks and quick production give elastic supply, so shifts in demand are met with output rather than price',
            'Both rises and falls should be explained (the 2023 P3 Q32 scheme asked for both)']),
          ('Assess the view that governments should use buffer stocks to stabilise the prices of agricultural products.',
           ['How a buffer stock works: buy at a floor price in good years, sell from stocks at a ceiling in bad years; diagram',
                  'For: stable incomes for farmers and steady supplies for consumers, encourages investment, protects poor farmers in developing countries, food security',
                  'Against: setting the right price band needs information the government lacks; floors set too high build ever larger stocks (the EU butter mountains); storage and waste costs; perishable goods cannot be stored',
                  'Funding and opportunity cost; international schemes have collapsed (for example coffee and tin agreements); lobbying and government failure',
                  'Alternatives: futures markets and insurance, income support rather than price support, diversification, investment in irrigation and resilient crops',
                  'Depends on the product (storable grain vs fresh fruit), the size of the fluctuations, and whether the scheme is national or international',
                  "Examples: the EU's butter and grain mountains of the 1980s; the International Tin Council, which ran out of money in 1985; India, which holds large stocks of rice and wheat for poor families; Ghana's cocoa board, which fixes the price paid to farmers for a season",
                  'An overall assessment of the view']),
          'Factors affecting PES (spec 4.1.3.4) and their link to price instability; the 15-marker twins the 2023 P3 Q32 tea question\'s mechanism without its context.')
