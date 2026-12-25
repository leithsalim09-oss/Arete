"""Price determination in a competitive market (spec 4.1.3.1, 4.1.3.3, 4.1.3.5, 4.1.3.6).

Real shapes: 2023 P3 MCQ 1 (movement or shift), Nov 2021 P3 MCQ 24 (which pair of changes), 2025 P3 MCQ 9 (composite
demand for land), 2025 P3 MCQ 14 (rent below equilibrium), 2023 P3 MCQ 19 (competing uses of the same inputs), 2019 P1
Q01-Q04 (sand), 2024 P1 Q01-Q04 (student housing), 2025 P1 Q01-Q04 (rice). Elasticity sums belong to the Elasticity topic."""
from topic import *

DEM, SUP, EQ, REL = 'Demand', 'Supply', 'Market equilibrium', 'Related markets'
gbp0 = lambda v: money(v, 0)
gbp2 = lambda v: money(v, 2)
D1, S1 = [(12, 88), (84, 16)], [(12, 14), (84, 86)]

def register(B):
    T = Topic(B, 'Price determination in a competitive market', 'pd')

    # =============================== DEMAND ===============================
    fig = sketch([([(12, 88), (88, 12)], 'D')], 'Quantity of raspberries', 'Price (£)', 'A demand curve D with a movement along it from point X to point Y at a lower price and a larger quantity',
                 guides=[(36, 64, 'Q1', 'P1'), (62, 38, 'Q2', 'P2')], pts=[(36, 64, 'X'), (62, 38, 'Y')])
    T.mc(DEM, (1590, '2023 P3 Q1 twin: movement along or shift, neither among the easiest nor the hardest'), 'AQA 2023 P3 MCQ 01',
         'Figure 1 shows the demand curve for raspberries in a competitive market.\n\nWhich one of the following is most likely to have caused the move from point X to point Y?',
         'Good weather that led to an unusually large raspberry harvest',
         ['A fall in the price of strawberries, a substitute for raspberries', 'A rise in the incomes of people who buy raspberries',
          'News reports that eating raspberries improves health', 'Higher wages for the workers who pick raspberries'],
         'X to Y is a movement along the demand curve: the price fell and people bought more. Demand has not shifted, so the change came from the supply side. A larger harvest shifts supply right and lowers the price. '
         'A change in incomes, tastes or the price of a substitute would shift the demand curve itself, and higher picking wages would shift supply left and raise the price.', fig)
    T.mc(DEM, (1570, 'definition of a demand curve, one idea; 2022 P3 set of easy items had 65%+ facility'), 'AQA 2023 P3 MCQ 01 (shape)',
         'A demand curve for a good is drawn on the assumption that',
         'incomes, tastes and the prices of other goods do not change',
         ['consumers always buy the good at the lowest price', 'supply of the good does not change as its price changes', 'the good has no close substitutes', 'the market for the good is in equilibrium'],
         'A demand curve shows how much people plan to buy at each price, ceteris paribus: everything else that affects demand is held constant. When one of those other factors changes, the whole curve shifts.')
    for i, (good, sub_, comp, r_) in enumerate([('tennis rackets', 'squash rackets', 'tennis balls', 1580), ('printers', 'photocopying services', 'printer ink', 1590), ('petrol cars', 'electric cars', 'petrol', 1600)]):
        T.mc(DEM, (r_, 'one-step cause of a demand shift, substitutes and complements told apart; easier than 2025 P3 Q9'), 'AQA 2023 P3 MCQ 01 (shape)',
             'Which one of the following is most likely to cause the demand curve for %s to shift to the right?' % good,
             'A fall in the price of %s' % comp,
             ['A fall in the cost of producing %s' % good, 'A fall in the price of %s' % good, 'A fall in the price of %s' % sub_, 'A rise in the price of %s' % comp],
             '%s and %s are complements: they are used together, so when %s become%s cheaper, using %s costs less and more are demanded at every price. A fall in the good\'s own price is a movement along the demand curve, '
             'cheaper production shifts supply, and dearer complements or cheaper substitutes shift demand to the left.' % (good.capitalize(), comp, comp, '' if comp.endswith('s') else 's', good))
    T.mc(DEM, (1620, 'inferior good in a recession: 2023 P3 mid-range items on income'), 'AQA 2023 P3 MCQ 01 (shape)',
         'During a recession, average real incomes fall. Other things being equal, what is the most likely effect on the market for a supermarket\'s cheapest value-range pasta, an inferior good?',
         'Demand shifts to the right and the price tends to rise',
         ['Demand shifts to the left and the price tends to fall', 'There is a movement down the demand curve and the price falls', 'There is a movement up the demand curve and the price rises', 'Supply shifts to the left and the price tends to rise'],
         'Demand for an inferior good rises when incomes fall, as people trade down from dearer brands. At the old price there is excess demand, so the price tends to rise. The change begins with incomes, not the price, so it is a shift and not a movement along the curve.')
    T.mc(DEM, (1610, 'diminishing marginal utility behind the demand curve, a definition; 2022 P3 Q21 was not among its hardest'), 'AQA 2022 P3 MCQ 21 (shape)',
         'Which one of the following best explains why an individual consumer\'s demand curve for a good usually slopes downwards?',
         'Each extra unit gives less extra satisfaction, so the consumer will only buy more at a lower price',
         ['Consumers have unlimited wants, so they buy more of every good when they can', 'Each extra unit costs more to produce, so the consumer will only buy more at a lower price',
          'Firms gain from economies of scale, so larger quantities are sold at lower prices', 'Total satisfaction falls with every unit bought, so the consumer will only buy more at a lower price'],
         'Diminishing marginal utility: each extra unit adds less satisfaction than the one before, so the most a consumer will pay for it falls. Total utility can still be rising. Costs and economies of scale affect supply, not the consumer\'s demand curve.')
    for i, (good, grp, rows, p) in enumerate([
            ('gym classes', ['Students', 'Workers', 'Retired'], [[90, 70, 50, 30], [120, 105, 90, 75], [60, 40, 20, 0]], 2),
            ('museum tickets', ['Residents', 'UK tourists', 'Overseas'], [[200, 160, 120, 80], [310, 280, 250, 220], [150, 145, 140, 135]], 2)]):
        prices = [4, 6, 8, 10]
        tot = [sum(rw[k] for rw in rows) for k in range(4)]
        T.num(DEM, (1600 + 10 * i, 'market demand by adding across: one step from a table'), 'AQA 2023 P3 MCQ 13 (shape)',
              'The table shows the quantity of %s demanded each week by three groups at different prices. These groups are the whole market.\n\n%s\n\nBy how much does the market quantity demanded change when the price rises from £%d to £%d?'
              % (good, tab(['Price (£)'] + prices, *[[g] + rw for g, rw in zip(grp, rows)]), prices[1], prices[2]),
              tot[2] - tot[1], [tot[2] - tot[0], tot[1] - tot[2], tot[2], rows[0][2] - rows[0][1], tot[3] - tot[1], F(tot[2] - tot[1], 3), rows[1][2] - rows[1][1] + rows[2][2] - rows[2][1]],
              lambda v: fmt(v, 0, True),
              'Add the three groups at each price: %d at £%d and %d at £%d, a change of %s. The market demand curve is the horizontal sum of the individual demand curves. Wrong answers come from using one or two groups only, the wrong pair of prices, or the wrong sign.'
              % (tot[1], prices[1], tot[2], prices[2], fmt(tot[2] - tot[1], 0, True)))
    T.mc(DEM, (1920, 'price and quantity both rise yet demand still slopes down; twin of the reversed cause in 2023 P3 Q19, under 30% right'), 'AQA 2023 P3 MCQ 19 (shape)',
         'Between 2022 and 2024 the average price of a cinema ticket in a country rose by 12% while the number of tickets sold rose by 9%. Average incomes and costs of production also changed.\n\nWhich one of the following can be concluded from this information alone?',
         'Demand for cinema tickets must have increased',
         ['Cinema tickets must be a normal good', 'Demand for cinema tickets must be price inelastic', 'Supply of cinema tickets must have decreased', 'The demand curve for cinema tickets must slope upwards', 'Supply of cinema tickets must not have changed'],
         'If the demand curve had not moved, a higher price would mean fewer tickets sold. More were sold at a higher price, so the demand curve must have shifted right. Nothing more follows: supply may have shifted either way by a smaller amount, the cause might be tastes and not incomes, '
         'and elasticity cannot be worked out from two points on different demand curves.')

    # =============================== SUPPLY ===============================
    fig = sketch([([(14, 16), (80, 82)], 'S1'), ([(34, 16), (92, 74)], 'S2')], 'Quantity of bread', 'Price (£)', 'The supply curve for bread shifts to the right from S1 to S2')
    T.mc(SUP, (1580, 'one-step cause of a supply shift from a figure (Nov 2021 P3 Q27 shape)'), 'Nov 2021 P3 MCQ 27 (shape)',
         'Figure 1 shows a change in the supply of bread.\n\nWhich one of the following is most likely to have caused the shift from S1 to S2?',
         'A fall in the price of flour', ['A fall in the price of bread', 'A rise in the demand for bread', 'A rise in the minimum wage paid to bakery workers', 'A new tax on each loaf sold'],
         'S1 to S2 is an increase in supply: more is supplied at every price. Cheaper flour lowers the cost of making each loaf. A change in the price of bread, including one caused by a change in demand, is a movement along the supply curve. Higher wages or a tax raise costs and shift supply left.', fig)
    T.mc(SUP, (1600, 'why supply slopes up, spec 4.1.3.3 wording; a definition item'), 'AQA 2022 P3 MCQ 14 (shape)',
         'Other things being equal, a rise in the market price of a good leads firms to supply more of it because',
         'a higher price makes it more profitable to expand production',
         ['a higher price attracts more consumers to the good', 'a higher price lowers the cost of producing each unit', 'a higher price shifts the supply curve to the right', 'firms must cover their higher fixed costs'],
         'With costs unchanged, a higher price means a higher profit on each unit, which is an incentive to expand output and for new firms to enter. This is a movement along the supply curve, not a shift, and a higher price reduces the quantity demanded.')
    for i, (firmn, n, mcs, p, r_) in enumerate([('candle makers', 200, [4, 5, 7, 9, 12, 16], 9, 1690), ('dairy farms', 500, [18, 20, 23, 27, 32, 40], 28, 1720), ('oyster farms', 80, [30, 34, 40, 48, 58, 70], 50, 1720)]):
        q = max(k + 1 for k, m in enumerate(mcs) if m <= p); tc = sum(mcs)
        T.num(SUP, (r_, 'supply as the MC curve then scaled to the industry: two steps, 2023 P3 Q13 level plus one'), 'AQA 2023 P3 MCQ 13 (shape)',
              'A perfectly competitive industry is made up of %d identical %s. The table shows the marginal cost of each unit for one firm. At the market price every firm more than covers its variable costs.\n\n%s\n\nWhat quantity will the industry supply when the market price is £%d?'
              % (n, firmn, tab(['Unit'] + list(range(1, 7)), ['MC (£)'] + mcs), p),
              n * q, [n * (q + 1), n * (q - 1), n * 6, n, n * p, F(n * p, q)], num,
              'Under perfect competition a firm\'s supply curve is its marginal cost curve: it makes every unit whose marginal cost is no more than the price. At £%d each firm makes %d units (unit %d would cost £%d), so the industry supplies %d × %d = %s.'
              % (p, q, q + 1, mcs[q], n, q, num(n * q)))
    T.mc(SUP, (1640, 'subsidy and tax as supply shifts, measured vertically; Nov 2021 P3 Q18 neighbourhood'), 'Nov 2021 P3 MCQ 18 (shape)',
         'The government starts to pay firms a subsidy of £5 for each unit of a good they produce. On a supply and demand diagram this is shown by',
         'a vertical shift down in the supply curve of £5',
         ['a fall in the equilibrium price of £5, whatever the shape of the curves', 'a movement along the supply curve until the price is £5 higher', 'a shift to the right in the demand curve of 5 units', 'a vertical shift up in the supply curve of £5'],
         'The subsidy cuts the cost of supplying each unit by £5, so firms will supply any quantity at a price £5 lower: the curve moves down by £5. The market price falls by less than £5 unless demand is perfectly inelastic or supply is perfectly elastic.')
    T.mc(SUP, (1610, 'expected future price and present supply: one step of reasoning'), 'Nov 2021 P3 MCQ 27 (shape)',
         'Owners of stored grain expect its price to be much higher in three months\' time. Which one of the following is the most likely effect on the market for grain today?',
         'Supply falls and the price rises', ['Demand falls and the price falls', 'Supply falls and the price falls', 'Supply rises and the price falls', 'Supply rises and the price rises'],
         'If owners expect a higher price later they hold grain back now, so today\'s supply shifts left and today\'s price rises. Buyers who expect a higher price may also buy now, which pushes the price up further.')
    T.mc(SUP, (1630, 'weather, technology, costs: which one is a movement and not a shift'), 'AQA 2023 P3 MCQ 01 (shape)',
         'Which one of the following would cause a movement along the supply curve for salmon, and not a shift of the supply curve?',
         'A health campaign that encourages people to eat more salmon',
         ['A disease that kills young farmed salmon', 'A fall in the price of fish food', 'A new licence fee for every salmon farm', 'The invention of a better vaccine for farmed salmon'],
         'The campaign shifts demand for salmon. The price rises and firms respond by supplying more: a movement up the supply curve. Disease, feed prices, vaccines and licence fees change the cost or amount of supply at any given price, so they shift the curve.')
    # A*: industry supply with entry
    mcA, mcB, p0, p1 = [6, 8, 11, 15, 20], [9, 13, 18, 24, 31], 11, 18
    qa = lambda p: sum(1 for m in mcA if m <= p); qb = lambda p: sum(1 for m in mcB if m <= p)
    s0, s1 = 100 * qa(p0) + 60 * qb(p0), 100 * qa(p1) + 60 * qb(p1)
    T.num(SUP, (1910, 'supply curve built from two sets of MC data, then a % change on the right base (2022 P1 Q5: almost 40% used the wrong base); few see supply = MC'), 'AQA 2022 P1 Q05 (MCQ shape)',
          'A perfectly competitive industry has 100 low-cost firms and 60 high-cost firms. The table shows the marginal cost (£) of each unit for one firm of each type. All prices below cover variable costs.\n\n%s\n\nThe market price rises from £%d to £%d. By what percentage does the quantity supplied by the industry increase?'
          % (tab(['Unit', 1, 2, 3, 4, 5], ['Low-cost'] + mcA, ['High-cost'] + mcB), p0, p1),
          pct(s0, s1), [pct(s1, s0) * -1, pct(p0, p1), pct(100 * qa(p0), 100 * qa(p1)), pct(qa(p0) + qb(p0), qa(p1) + qb(p1)), F(s1 - s0, 10)], lambda v: fmt(v, 1) + '%',
          'Each firm supplies every unit with a marginal cost no more than the price. At £%d: 100 × %d + 60 × %d = %d. At £%d: 100 × %d + 60 × %d = %d. The change is %d ÷ %d × 100 = %s%%. Dividing by the new quantity, ignoring the number of firms of each type, or using the change in price gives a different figure.'
          % (p0, qa(p0), qb(p0), s0, p1, qa(p1), qb(p1), s1, s1 - s0, s0, fmt(pct(s0, s1), 1)))

    # =============================== EQUILIBRIUM ===============================
    for i, (good, unit, P, Qd, Qs, r_) in enumerate([('second-hand bikes', 'bikes a week', [40, 60, 80, 100, 120], [900, 780, 660, 540, 420], [300, 480, 660, 840, 1020], 1570),
                                                       ('cut flowers', 'thousand bunches a week', [2, 3, 4, 5, 6], [140, 120, 100, 80, 60], [40, 60, 80, 100, 120], 1610)]):
        if i == 0:
            T.num(EQ, (r_, 'excess demand read from a schedule: one subtraction'), 'AQA 2025 P3 MCQ 14 (shape)',
                  'The table shows the market for %s (%s).\n\n%s\n\nAt a price of £60 there is' % (good, unit, tab(['Price (£)'] + P, ['Demand'] + Qd, ['Supply'] + Qs)),
                  Qd[1] - Qs[1], [Qs[1] - Qd[1], Qd[1] - Qs[2], Qs[3] - Qd[1], Qd[0] - Qs[0], Qs[3] - Qd[3], Qd[2] - Qs[1]],
                  lambda v: 'excess %s of %d' % ('demand' if v > 0 else 'supply', abs(v)),
                  'At £60 buyers want 780 and sellers offer 480, so there is excess demand of 300. The price will be bid up to £80, where both are 660.')
        else:
            T.num(EQ, (r_, 'reads the market-clearing price when supply rises by a fixed amount: two steps'), 'AQA 2023 P3 MCQ 13 (shape)',
                  'The table shows the market for %s (%s).\n\n%s\n\nLower energy costs for growers then increase supply by 60 thousand bunches a week at every price. What is the new equilibrium price?' % (good, unit, tab(['Price (£)'] + P, ['Demand'] + Qd, ['Supply'] + Qs)),
                  3, [4, 5, 2, 6, F(9, 2)], gbp0,
                  'Add 60 to supply at every price: 100, 120, 140, 160, 180. Demand is 120 at £3, so the market now clears at £3. The old equilibrium lay between £4 and £5, where demand and supply were both 90.')
    T.mc(EQ, (1600, '2025 P3 Q14 twin without the figure; not among the hardest of its paper'), 'AQA 2025 P3 MCQ 14',
         'The price of parking spaces in a city centre is held below the equilibrium price. Which one of the following is most likely?',
         'Some drivers who would pay the current price cannot find a space',
         ['All drivers can find a space because parking is cheaper', 'Owners of parking spaces have an incentive to provide more of them', 'There is excess supply of parking spaces', 'The demand curve for parking spaces shifts to the left'],
         'Below equilibrium the quantity demanded is greater than the quantity supplied: excess demand. Spaces are then shared out by queueing or luck and not by price. The low price is a movement along both curves, and it weakens the incentive to supply spaces.')
    fig = sketch([(D1, 'D1'), (S1, 'S1'), ([(34, 14), (98, 78)], 'S2', -4, -6), ([(28, 98), (98, 28)], 'D2', -4, 14)], 'Quantity', 'Price',
                 'Demand shifts right from D1 to D2 and supply shifts right from S1 to S2; the equilibrium moves from E to F', pts=[(49, 51, 'E', -14, 4), (73, 53, 'F', 8, 4)])
    T.mc(EQ, (1680, 'Nov 2021 P3 Q24 and Q30 twin: each wrong pair has exactly one shift wrong'), 'Nov 2021 P3 MCQ 24',
         'Figure 1 shows the market for electric bikes, which move from equilibrium E to equilibrium F.\n\nWhich one of the following combinations could have caused this change?',
         'A fall in the price of batteries and a rise in petrol prices',
         ['A fall in the price of batteries and a fall in bus fares', 'A rise in the price of batteries and a rise in petrol prices', 'A new tax on electric bikes and a rise in consumers\' incomes', 'A subsidy to makers of electric bikes and a fall in the number of cycle lanes'],
         'Both curves have shifted right. Cheaper batteries, an input, increase supply; dearer petrol, the fuel for a substitute, increases demand. Each of the other pairs has at least one shift in the wrong direction: anything that makes cycling less attractive or a rival cheaper would cut demand, while a tax or dearer parts would cut supply.', fig)
    combos = [('demand increases and supply increases', 'quantity rises, but price may rise or fall', 'oat milk', 1660), ('demand increases and supply decreases', 'price rises, but quantity may rise or fall', 'olive oil', 1670), ('demand decreases and supply increases', 'price falls, but quantity may rise or fall', 'printed newspapers', 1680)]
    allr = ['quantity rises, but price may rise or fall', 'price rises, but quantity may rise or fall', 'price falls, but quantity may rise or fall', 'quantity falls, but price may rise or fall', 'price and quantity both rise', 'price and quantity both fall']
    for sh, res, good, r_ in combos:
        T.mc(EQ, (r_, 'two shifts with one uncertain result (2019 P1 Q03 idea as an item)'), 'AQA 2019 P1 Q03 (MCQ shape)',
             'In the market for %s, %s. The sizes of the shifts are not known. What is the effect on the equilibrium?' % (good, sh), res, [x for x in allr if x != res],
             'Take one shift at a time. When %s, the two shifts push one of price and quantity the same way and the other in opposite ways. So %s, depending on which shift is larger.' % (sh, res))
    T.mc(EQ, (1650, 'the adjustment process, which 2024 and 2025 P1 reports say few explain'), 'AQA 2024 P1 Q03 (MCQ shape)',
         'Demand for a good increases while its supply curve does not change. Which one of the following gives the correct order of events as the market moves to its new equilibrium?',
         'Excess demand at the old price, then a rise in price, then an extension of supply and a contraction of demand',
         ['A rise in price, then excess supply, then a fall in price back to the old equilibrium', 'Excess demand at the old price, then a rise in supply, then a fall in price',
          'Excess supply at the old price, then a rise in price, then a contraction of supply', 'A shortage at the old price, then a shift of supply to the left, then a rise in price'],
         'The shift in demand creates excess demand at the old price. Buyers bid the price up; the higher price rations demand (a contraction along the new demand curve) and gives firms an incentive to supply more (an extension along the unchanged supply curve) until the two are equal. The supply curve itself never shifts.')
    T.mc(EQ, (1620, 'assumptions of the competitive model, spec 4.1.3.5; definition level'), 'AQA 2022 P3 MCQ 20 (shape)',
         'The model of demand and supply is most useful for explaining price changes in a market where',
         'there are many buyers and sellers of a similar product',
         ['a few large firms agree the price between them', 'one large buyer sets the price it is willing to pay', 'the government fixes the price by law', 'one firm holds the patent for the product'],
         'The model assumes a competitive market: many buyers and sellers, a similar product, good information and a price that is free to move. Where one firm, a group of firms, one buyer or the government sets the price, other models are needed.')
    # equations
    for i, (a, b, c, d, sh, good, r_) in enumerate([(100, 2, 10, 1, 15, 'wool', 1760), (240, 4, 0, 2, 30, 'honey', 1760), (500, 5, 50, 4, 90, 'firewood', 1780)]):
        pe = F(a - c, b + d); p2 = F(a + sh - c, b + d); q2 = c + d * p2; q1 = c + d * pe
        T.num(EQ, (r_, 'linear equations solved twice; Level 2 maths but unusual on AQA, so above the table items'), 'AQA 2023 P3 MCQ 10 (shape)',
              'In the market for %s, the quantity demanded is Qd = %d − %dP and the quantity supplied is Qs = %s%sP, where P is the price in pounds.\n\nAn increase in demand raises the quantity demanded by %d at every price. What is the new equilibrium price?' % (good, a, b, ('%d + ' % c) if c else '', d if d > 1 else '', sh),
              p2, [pe, pe + F(sh, b), pe + F(sh, d), pe - F(sh, b + d), F(a + sh, b + d), pe + sh], gbp2,
              'New demand is Qd = %d − %dP. Set it equal to supply: %d − %dP = %s%sP, so %dP = %d and P = %s. The old price was %s. Demand rose by %d, but the price rises by only %s because quantity supplied extends as the price rises.'
              % (a + sh, b, a + sh, b, ('%d + ' % c) if c else '', d if d > 1 else '', b + d, a + sh - c, gbp2(p2), gbp2(pe), sh, gbp2(p2 - pe)))
    fig = sketch([(D1, 'D'), (S1, 'S'), ([(0, 68), (96, 68)], 'Pmin', 4, 4, True)], 'Quantity of milk', 'Price', 'Demand and supply for milk with a dashed line for a price above the equilibrium',
                 guides=[(32, 68, 'Q1', None), (49, 51, 'Q2', 'Pe'), (66, 68, 'Q3', None)])
    T.mc(EQ, (1630, 'reads excess supply off a figure; 2025 P3 Q14 mirrored'), 'AQA 2025 P3 MCQ 14 (shape)',
         'Figure 1 shows the market for milk. Producers keep the price at Pmin and no one buys up what is unsold.\n\nWhat is the quantity of milk bought by consumers?',
         'OQ1', ['OQ2', 'OQ3', 'Q1Q2', 'Q1Q3'],
         'At Pmin consumers demand only OQ1, read from the demand curve. Producers would like to sell OQ3, so there is excess supply of Q1Q3. OQ2 is the quantity at the equilibrium price.', fig)
    # A* : tax + demand shift arithmetic, and the shortage trap
    # held price then released
    T.num(EQ, (1930, 'a price fixed below equilibrium after a supply cut: the quantity traded is the short side; 2024 and 2025 P1 reports say most miss the shortage'), 'AQA 2025 P1 Q04 (MCQ shape)',
          'The table shows the weekly market for rental vans in a town.\n\n%s\n\nThe council does not allow the price to rise above £30. A fire then destroys some of the vans, so that supply is 60 fewer at every price. How many customers who are willing to pay £30 are now unable to rent a van?'
          % tab(['Price (£)', 30, 40, 50, 60], ['Demand', 220, 180, 140, 100], ['Supply', 150, 180, 210, 240]),
          130, [60, 70, 90, 220, 10], lambda v: num(v),
          'At £30 the quantity demanded is 220. Supply at £30 was 150 and is now 90, so 220 − 90 = 130 customers go without. 60 is only the vans lost in the fire, and 70 is the shortage before it. If the price were free to move it would rise until the shortage disappeared.')
    T.mc(EQ, (1940, 'separates a shift from a movement across two linked changes; the 2024 P1 Q7 error (a shortage shifts supply) was made by most'), 'AQA 2024 P1 Q07 (MCQ shape)',
         'A drought cuts the potato harvest. The price of potatoes rises, and newspapers report that \'the potato shortage has now ended, although fewer potatoes are being sold than before the drought\'.\n\nWhich one of the following explains why the shortage ended?',
         'The higher price reduced the quantity demanded until it equalled the smaller supply',
         ['Demand for potatoes fell back to its level before the drought', 'Farmers supplied as many potatoes as before the drought because the price was higher', 'The higher price shifted the demand curve for potatoes to the left', 'The shortage shifted the supply curve further to the left until the market cleared', 'The supply curve shifted back to where it was before the drought'],
         'The drought shifted supply left, which created excess demand at the old price. As the price rose, consumers moved up their demand curve and farmers up the new supply curve until the two quantities were equal at a higher price and a lower quantity. Neither curve needed to shift again: price rationed the smaller harvest.')

    # =============================== RELATED MARKETS ===============================
    names = ['joint demand', 'competitive demand', 'composite demand', 'derived demand', 'joint supply']
    for ex, ans, why, r_ in [('A rise in house building increases the demand for bricklayers.', 'derived demand', 'Bricklayers are wanted because of what they help to make: demand for them is derived from the demand for houses.', 1570),
                             ('Crude oil is refined into petrol, diesel and jet fuel at the same time, so making more petrol also makes more diesel.', 'joint supply', 'Producing one good automatically produces the other from the same input: joint supply.', 1590),
                             ('Milk is bought to drink, to make cheese and to make yoghurt, so more milk used for cheese leaves less for the other uses.', 'composite demand', 'One good is demanded for several different uses, so a rise in demand for one use reduces what is left for the others: composite demand.', 1620),
                             ('A rise in sales of electric toothbrushes increases the demand for replacement brush heads.', 'joint demand', 'The two goods are used together, so demand for them moves together: joint demand, or complements.', 1580)]:
        T.mc(REL, (r_, 'names the relationship from an example; derived and joint demand are often mixed up (2023 P1 Q2, 2024 P1 Q3)'), 'AQA 2025 P3 MCQ 09 (shape)', ex + '\n\nThis is an example of', ans, [n for n in names if n != ans],
             why + ' Competitive demand is between substitutes; derived demand is for an input because of the demand for the final product.')
    fig = sketch([([(12, 80), (80, 12)], 'D1'), ([(30, 92), (94, 28)], 'D2'), ([(12, 14), (84, 86)], 'S1', 4, 0)], 'Quantity of land used for solar farms', 'Rent per hectare', 'The market for land used for solar farms: demand shifts right from D1 to D2 along supply S1',
                 guides=[(45, 47, 'Q1', 'R1'), (60, 62, 'Q2', 'R2')])
    T.mc(REL, (1740, '2025 P3 Q9 twin: composite demand for land, above its paper\'s mean difficulty'), 'AQA 2025 P3 MCQ 09',
         'Farmland can be used for growing wheat or for solar farms. Figure 1 shows a change in the market for land used for solar farms.\n\nOther things being equal, what is the most likely effect on the market for land used for growing wheat?',
         'Supply shifts to the left and the rent rises',
         ['Demand shifts to the left and the rent falls', 'Demand shifts to the right and the rent rises', 'Supply shifts to the right and the rent falls', 'There is a movement down the supply curve and the rent falls'],
         'Land is in composite demand. When solar farms pay a higher rent, landowners move land out of wheat, so at every rent less land is supplied for wheat: supply shifts left and the rent for wheat land rises too. Demand for wheat, and so for land to grow it, has not changed.', fig)
    T.mc(REL, (1910, '2023 P3 Q19 twin: under 30% right, 42% chose the prominent distractor'), 'AQA 2023 P3 MCQ 19',
         'A bakery can use the same ovens and staff to make either pies or bread. The market price of pies rises.\n\nWhich one of the following describes the most likely effect on supply?',
         'A movement up the supply curve for pies and a shift to the left of the supply curve for bread',
         ['A movement up the supply curve for pies and a movement down the supply curve for bread', 'A shift to the right of the supply curve for pies and a movement down the supply curve for bread',
          'A shift to the right of the supply curve for pies and a shift to the left of the supply curve for bread', 'A shift to the right of the supply curves for both pies and bread'],
         'The higher price of pies is an incentive to make more pies: a movement along the pie supply curve, because the change began with the price of pies. The ovens and staff come from bread, so less bread is supplied at every price: the bread supply curve shifts left. The price mechanism has moved resources from bread to pies.')
    T.mc(REL, (1930, 'joint supply traced through two markets; the same idea behind 2023 P3 Q19 (under 30%), with one more step'), 'AQA 2023 P3 MCQ 19 (shape)',
         'Beef and leather are produced together. A growing number of people stop eating beef, and at the same time the demand for leather is unchanged.\n\nWhat is the most likely effect on the market for leather?',
         'The price rises and the quantity falls',
         ['The price falls and the quantity falls', 'The price falls and the quantity rises', 'The price rises and the quantity rises', 'The price and quantity do not change'],
         'Less demand for beef lowers its price, so fewer cattle are kept. Beef and leather are in joint supply, so the supply of leather shifts left: its price rises and its quantity falls, although demand for leather has not changed. Treating the two as substitutes or complements in demand leads to a shift of the wrong curve.')
    T.mc(REL, (1640, 'complement and supply shift, two markets: 2022 P3 mid-range'), 'Nov 2021 P3 MCQ 24 (shape)',
         'A new technology makes games consoles much cheaper to produce. What is the most likely effect on the market for console games?',
         'Demand rises, so the price and quantity sold rise', ['Demand falls, so the price and quantity sold fall', 'Supply falls, so the price rises and the quantity sold falls', 'Supply rises, so the price falls and the quantity sold rises'],
         'Cheaper production shifts the supply of consoles right and lowers their price. Games are used with consoles, so they are in joint demand: more consoles are bought and the demand curve for games shifts right.')
    T.mc(REL, (1660, 'substitute effect through a tax in another market'), 'Nov 2021 P3 MCQ 24 (shape)',
         'The government puts a new tax on short flights within the UK. What is the most likely effect on the market for rail travel?',
         'Demand increases, so fares tend to rise', ['Demand decreases, so fares tend to fall', 'Demand increases, so fares tend to fall', 'Supply decreases, so fares tend to rise', 'Supply increases, so fares tend to fall'],
         'The tax raises the price of flights. Flights and trains are substitutes (competitive demand), so some travellers switch: demand for rail shifts right and fares tend to rise, unless there is plenty of spare capacity.')

    # =============================== EXTRACT A PAIRS ===============================
    sv, sp = [F(x) for x in (471, 431, 454)], [F(x, 100) for x in (442, 437, 489)]; Y3 = [2023, 2024, 2025]
    f = chart('Average farm gate price of UK strawberries, 2023 to 2025 (£ per kilogram)', Y3, [('Price', sp)], '£ per kg', kind='bar', ymin=0, fmt_=lambda v: '%.2f' % v, show=[(0, 1)], source='Source: Defra')
    T.pair(EQ, (1720, 'a quantity worked back from value and price in two years, then a % change (2024 P1 Q5 level, almost 60% full, with an extra step); 02 one claim'), 'AQA 2019 P1 Q01–Q02 (shape)', 'The market for strawberries',
           [table('Table 1: UK strawberry crop, 2023 to 2025', ['Year'] + Y3, [['Value (£m)'] + sv], source='Source: Defra. In 2025 the area planted hardly changed, but the average yield per hectare fell by 3.5%')], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate the percentage change in the quantity of strawberries sold between 2023 and 2025. Give your answer to one decimal place.',
           calc2(chg(sv[0] / sp[0], sv[2] / sp[2]), 'quantity = value ÷ price: 2023 = £471m ÷ £4.42 = %sm kg; 2025 = £454m ÷ £4.89 = %sm kg; change = %s%%' % (fmt(sv[0] / sp[0], 2), fmt(sv[2] / sp[2], 2), fmt(pct(sv[0] / sp[0], sv[2] / sp[2]), 3)),
                 'the right method with a slip in rounding or in one quantity; OR the answer without a minus sign, the word "fall" or a percentage sign. The change in value alone (%s) or in price alone (%s) scores 0' % (chg(sv[0], sv[2]), chg(sp[0], sp[2]))),
           'Explain how the data in Extract A show that a fall in supply was the main cause of the change in the strawberry market between 2024 and 2025.',
           ['If supply falls and demand does not, we expect a higher price and a smaller quantity: a movement up the demand curve',
            'Figure 1: the price rose from £4.37 in 2024 to £4.89 per kg in 2025 (%s)' % chg(sp[1], sp[2]),
            'The value of the crop rose by less (£431m to £454m, %s), so the quantity sold must have fallen: from about %s to %s million kg' % (chg(sv[1], sv[2]), fmt(sv[1] / sp[1], 0), fmt(sv[2] / sp[2], 0)),
            'Price and quantity moved in opposite directions, which is what a shift of supply along the demand curve produces. A rise in demand would have raised both',
            'Table 1 gives the cause: the yield per hectare fell by 3.5% while the area planted hardly changed',
            'Good answers use both sources and may note the contrast with 2023 to 2024, when price and quantity both fell, which points to weaker demand'],
           'Real data, checked 24 Dec 2026: Defra, Agriculture in the UK 2025, chapter 7 (value and farm gate price, 2025 provisional) and Horticulture statistics 2025 (area and yield).')
    yrs2 = [2020, 2021, 2022, 2023, 2024, 2025]
    io, us = [F(x, 10) for x in (1206, 1094, 1002)], [F(x, 10) for x in (1000, 1029, 1056)]
    real = io[2] / us[2] * 100
    f = chart('Floor space of new buildings started in China, 2023 to 2025 (million square metres)', Y3, [('New buildings started', [954, 739, 588])], 'Million square metres', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 1)], source='Source: National Bureau of Statistics of China')
    T.pair(DEM, (1900, '2024 P1 Q1 twin: a real-terms % change, under 10% full marks, the most failed calculation in any report'), 'AQA 2024 P1 Q01–Q02', 'The price of iron ore',
           [table('Table 1: World price of iron ore (US$ per tonne) and US consumer price index (2023 = 100)', ['Year'] + Y3, [['Iron ore', '120.6', '109.4', '100.2'], ['Price index', '100.0', '102.9', '105.6']], source='Source: World Bank; US Bureau of Labor Statistics. Iron ore is used to make steel, much of which goes into buildings')], f,
           'Using the data in Extract A (Table 1), calculate the percentage change in the price of iron ore, in real terms, between 2023 and 2025. Give your answer to one decimal place.',
           calc2(fmt(safe(pct(io[0], real), 1), 1, True) + '%', '100.2 ÷ 1.056 = $%s in 2023 prices; (%s − 120.6) ÷ 120.6 × 100 = %s%%' % (fmt(real, 2), fmt(real, 2), fmt(pct(io[0], real), 2)),
                 'the right method with a slip in rounding, or no minus sign and no word such as "fall"; OR the nominal change minus inflation (−16.9 − 5.6 = −22.5). The nominal change (−16.9%) on its own scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the demand for iron ore is likely to be a derived demand.',
           ['Derived demand: a good is wanted because of the demand for what it is used to make. Iron ore is made into steel, and steel goes into buildings',
            'Figure 1: new building in China fell from 954 to 588 million square metres (%s)' % chg(954, 588),
            'Table 1: over the same years the price of iron ore fell from $120.6 to $100.2 a tonne (%s), while prices in general rose by 5.6%%' % chg(io[0], io[2]),
            'Both fell in each year, 2024 and 2025',
            'The link: fewer new buildings need less steel, so demand for iron ore shifts left and its price falls',
            'Good answers note that the price fell by less than building did, so other uses of steel, other countries and the supply of ore also matter'],
           'Real data, checked 24 Dec 2026: World Bank Pink Sheet, January 2026 (iron ore); BLS annual average CPI-U changes of 2.9% in 2024 and 2.6% in 2025, chained; National Bureau of Statistics of China, yearly real estate releases for 2023, 2024 and 2025.')
    f = chart('Average weekly rent in England, 2023/24 (£)', ['Social rent', 'Affordable rent', 'Private rent'], [('Rent', [103, 141, 297])], '£ a week', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 1)], source='Source: Ministry of Housing; ONS (private rent, March 2024)')
    T.pair(EQ, (1660, '01 one ratio (2022 P1 Q1 shape, under half full marks); 02 needs excess demand explained'), 'AQA 2022 P1 Q01–Q02 (shape)', 'Waiting for a council home',
           [table('Table 1: Social housing in England, 2023/24 (thousands)', ['Thousands', 'Waiting list', 'Homes let', 'Homes added', 'Homes lost'], [['Number', '1 331', '260', '19.9', '20.6']], source='Source: Ministry of Housing; Shelter. Waiting list: households in 2024. Homes let: new lettings in the year')], f,
           'Using the data in Extract A (Table 1), calculate the number of households on the waiting list for each social home let in the year. Give your answer to one decimal place.',
           calc2('5.1', '1 331 ÷ 260 = 5.12 households for each home let (5.1:1)', 'the ratio upside down but correctly worked (260 ÷ 1 331 = 0.2); OR the right method with a slip in rounding'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the market for social housing is in disequilibrium.',
           ['Disequilibrium: the quantity demanded and the quantity supplied are not equal at the current price',
            'Table 1: 1.33 million households were waiting but only 260 000 homes were let in the year, so there is excess demand',
            'Figure 1: the average social rent was £103 a week against £297 for a private home, so the rent is held well below the market level',
            'At a rent of about a third of the private rent more households want a social home, and the rent does not rise to clear the shortage: a queue does the rationing instead',
            'Supply is not closing the gap: 19 900 homes were added and 20 600 were lost',
            'Good answers explain that in a free market the excess demand would push the rent up, and may note that private rents include dearer homes and areas, so the two are not exactly alike'],
           'Real data, checked 24 Dec 2026: Ministry of Housing, Social housing lettings 2024 to 2025 (lettings and average rents for 2023/24); Shelter, using the ministry\'s figures (waiting list, homes added and lost); ONS, average private rent in England in March 2024, £1,285 a month.')
    Y5 = [2021, 2022, 2023, 2024, 2025]; gx, ux = [100, 250, 81, 68, 74], [100, 145, 74, 70, 87]
    f = chart('World prices of natural gas in Europe and of urea fertiliser, 2021 to 2025 (index, 2021 = 100)', Y5, [('Natural gas', gx), ('Urea', ux)], 'Index (2021 = 100)', ymin=0, show=[(0, i) for i in range(1, 5)] + [(1, 1), (1, 4)], source='Source: World Bank')
    T.pair(REL, (1700, '01 index number change read as a % between two later years (points are the trap); 02 links two markets'), 'AQA 2019 P1 Q01–Q02 (shape)', 'Natural gas and fertiliser',
           [table('Table 1: World price of urea fertiliser (US$ per tonne)', ['Year'] + Y5, [['Urea', '483', '700', '358', '338', '423']], source='Source: World Bank. Urea is made from ammonia, and most ammonia is made from natural gas')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the price of natural gas between 2022 and 2024. Give your answer to the nearest whole number.',
           calc2(chg(250, 68, 0), '(68 − 250) ÷ 250 × 100 = %s%%' % fmt(pct(250, 68), 1), 'the right method with a slip in rounding, or no minus sign and no word such as "fall"; 182 (index points) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that natural gas is an important input in the production of urea fertiliser.',
           ['An input is something used to make another good. If its price rises, the cost of making the other good rises and its supply shifts left, raising its price',
            'Figure 1: between 2021 and 2022 gas rose from 100 to 250; Table 1: urea rose from $483 to $700 a tonne (%s) in the same year' % chg(483, 700),
            'When gas fell to 81 in 2023, urea fell to $358 (%s); both fell a little more in 2024' % chg(700, 358),
            'Both rose again in 2025: gas from 68 to 74, urea from $338 to $423',
            'Urea rose by less than gas in 2022, as we expect when gas is only part of its cost',
            'Good answers explain the link through costs and supply, do not just say that the lines look alike, and may note that urea rose faster than gas in 2025, so something else was at work too'],
           'Real data, checked 24 Dec 2026: World Bank Pink Sheets of January 2024 and January 2026 (natural gas, Europe, and urea, yearly averages; index numbers worked out from them).')

    # =============================== NINE-MARKERS ===============================
    T.nine(EQ, (1700, '2025 P1 Q3 shape: one supply shift with a diagram, the easier 9-marker of its paper'), 'AQA 2025 P1 Q03 (shape)', 'The price of eggs',
           '''Bird flu has forced British egg producers to cull millions of hens since 2021 and to keep the rest indoors for months at a time. A new flock takes about five months to start laying.
           Shops put limits on the number of boxes each customer could buy when shelves emptied, and the price of a box of six rose by almost half in two years. Eggs are used in thousands of products, from cakes to pasta, and few
           shoppers see anything else that would do the same job.''', 'shelves emptied', 'With the help of a diagram, explain how an outbreak of bird flu may affect the market price of eggs.',
           'supply shifts left (S1 to S2) against a fairly steep demand curve; at the old price P1 there is excess demand; the price rises to P2 and the quantity falls to Q2',
           ['Fewer hens means fewer eggs can be supplied at every price: supply shifts left ([[cull millions of hens]])',
            'At the old price the quantity demanded is greater than the quantity supplied. This excess demand is why [[shelves emptied]] and shops rationed boxes',
            'Buyers compete for the eggs available and sellers raise the price: the rationing function. The higher price also gives farmers an incentive to rebuild flocks',
            'Demand is price inelastic because there are few substitutes ([[few shoppers see anything else that would do the same job]]), so the price rises by proportionately more than the quantity falls',
            'Supply is slow to recover ([[A new flock takes about five months to start laying]]), so the price stays high for some time',
            'Common error: saying the shortage shifts supply. The fall in supply creates the shortage'])
    T.nine(EQ, (1760, '2019 P1 Q3 twin: both curves shift and the price effect is uncertain; more to explain than one shift'), 'AQA 2019 P1 Q03', 'Air fryers',
           '''Five years ago few British kitchens had an air fryer; now more than half do. Rising energy bills persuaded many households that a small appliance was cheaper to run than an oven, and recipes for air fryers
           spread quickly on social media. At the same time dozens of new manufacturers entered the market and factories in China cut the cost of the heating element and fan by about a third.
           Sales have multiplied, yet the average price of an air fryer is lower than when they were first sold.''', 'Sales have multiplied, yet the average price of an air fryer is lower',
           'With the help of a diagram, explain how changes in both demand and supply have affected the market for air fryers.',
           'demand shifts right (D1 to D2) and supply shifts right by more (S1 to S2); the new equilibrium is at a much larger quantity and a lower price',
           ['Demand rises: [[Rising energy bills]] make a cheap-to-run appliance more attractive than its substitute, the oven, and tastes change as [[recipes for air fryers spread quickly on social media]]',
            'Supply rises: [[new manufacturers entered the market]] and costs fell ([[cut the cost of the heating element and fan]])',
            'Both shifts raise the quantity, so sales grow a great deal',
            'The shifts push the price in opposite directions. The rise in demand alone would raise it, the rise in supply alone would lower it',
            'The price has fallen, so the shift in supply must have been larger than the shift in demand. Good answers draw it that way',
            'High early prices and profits acted as a signal and an incentive for new firms to enter'])
    T.nine(REL, (1800, 'needs two linked markets, which 2022 and 2025 P3 reports say few students join up; under 30% saw the supply link in 2023 P3 Q19'), 'AQA 2023 P3 MCQ 19 (9-mark shape)', 'Rapeseed or wheat',
           '''Farmers in eastern England choose each autumn between planting wheat and planting rapeseed, which is crushed to make cooking oil. The same fields, tractors and workers can be used for either.
           After the war in Ukraine cut exports of sunflower oil, food manufacturers switched to rapeseed oil and its price more than doubled within months. The following autumn the area planted with rapeseed rose by about a fifth.
           'When one crop pays much better, land moves,' said one grower.''', 'When one crop pays much better, land moves',
           'With the help of a diagram, explain how a rise in the price of rapeseed may affect the market for wheat.',
           'two linked diagrams, or one for wheat: demand for rapeseed shifts right and its price rises (movement along rapeseed supply); the supply of wheat shifts left, so its price rises and its quantity falls',
           ['Sunflower oil and rapeseed oil are substitutes, so demand for rapeseed rises when sunflower oil is scarce ([[food manufacturers switched to rapeseed oil]])',
            'The higher price of rapeseed makes it more profitable: an incentive to plant more, a movement along its supply curve',
            'Land, tractors and workers are limited and can be used for either crop ([[The same fields, tractors and workers can be used for either]]), so the opportunity cost of growing wheat has risen',
            'Less wheat is planted at every wheat price: its supply shifts left. At the old price there is excess demand, so the price of wheat rises and its quantity falls',
            'The price mechanism has moved resources between markets through its signalling and incentive functions',
            'The size of the effect depends on how much land switches (rapeseed area rose by about a fifth), on crop rotation, and on imports of wheat at the world price',
            'The change takes a season, because planting happens once a year'])
    T.nine(DEM, (1720, 'joint demand and derived demand with one clear shift; 2024 P1 Q3 shape'), 'AQA 2024 P1 Q03 (shape)', 'Pet food',
           '''Around three million UK households took on a pet during the pandemic. Pet food makers struggled to keep up and some shelves of cat food were empty for weeks.
           Four years later, rising living costs have changed the picture. Rescue centres report record numbers of pets being given up, and fewer puppies and kittens are being bought. 'We now have more tins than customers,' said one manufacturer.''',
           'We now have more tins than customers', 'With the help of a diagram, explain how a fall in the number of pets is likely to affect the market for pet food.',
           'demand shifts left (D1 to D2); at the old price P1 there is excess supply; the price falls to P2 and the quantity to Q2',
           ['Pets and pet food are in joint demand (complements): fewer pets means less pet food is wanted at every price, so demand shifts left ([[fewer puppies and kittens are being bought]])',
            'At the old price there is excess supply: unsold stock builds up ([[more tins than customers]])',
            'Firms cut prices to clear stocks. As the price falls, quantity demanded extends and quantity supplied contracts until they are equal',
            'The lower price is a signal that fewer resources are wanted here: some producers cut output or leave',
            'Rising living costs may also cut spending on premium brands (a normal good) while raising demand for the cheapest brands (inferior goods)',
            'The fall in price depends on elasticity: demand from remaining owners is price inelastic, so the price may need to fall a long way to sell the surplus'])

    # =============================== ESSAYS ===============================
    T.essay(EQ, (1860, '15 on the price mechanism (2022 P1 Q9 had the lowest essay mean of its paper); 25 an "always" claim to challenge'), 'AQA 2022 P1 Q09–Q10 (shape)', ('09', '10'),
            'When the price of gas rose sharply in 2021 and 2022, European households and factories cut their use, ships carrying liquefied gas changed course towards Europe, and investment in insulation and renewable energy increased. By 2024 gas prices had fallen well below their peak. Supporters of free markets saw this as proof that the price mechanism works. However, many low-income households had been unable to heat their homes.',
            'Explain how a competitive market moves to a new equilibrium when the supply of a good falls.',
            ['Equilibrium: the price at which quantity demanded equals quantity supplied, so there is no tendency to change',
             'Supply shifts left (higher costs, a fall in the resource available). Diagram: S1 to S2 along D',
             'At the old price there is excess demand. Buyers compete, stocks run down, and sellers find they can raise the price',
             'Rationing function: as the price rises, those least willing or able to pay drop out (a contraction of demand)',
             'Incentive function: the higher price raises profit per unit, so quantity supplied extends along S2',
             'Signalling function: the price tells consumers to economise and firms, including those in other markets, where resources are wanted',
             'The process stops when excess demand is gone, at a higher price and lower quantity',
             'How far price and quantity change depends on PED and PES; both are lower in the short run',
             'Related markets: demand for substitutes rises, demand for complements falls',
             'Good answers explain the process and apply it to a market such as gas, and do not simply state the start and end points'],
            'Assess the view that the free market is always the best way to deal with a shortage of an essential good.',
            ["Definitions: free market, shortage (excess demand), essential good (a necessity, price inelastic and a large share of poor households' spending)",
                  'For the market: the price rise ends the shortage without anyone having to plan it; consumers economise; firms expand and new suppliers enter; long-run investment in alternatives (gas: imports, insulation, renewables)',
                  'Prices carry information that a government does not have; no cost of administration; no queues or black markets',
                  'Against: price rations by ability to pay and not by need, so low-income households lose essentials; the effect is regressive',
                  'Demand and supply are both inelastic in the short run, so the price may rise a very long way before the shortage ends',
                  'Market failure: monopoly power may keep supply low; positive externalities of warm homes and good nutrition (health); poor information and panic buying',
                  'Alternatives: maximum price (diagram: it makes the shortage larger), rationing by coupon, subsidies or cash payments to poor households, state stockpiles, help for suppliers',
                  'Examples: when gas prices rose in 2022, the UK Energy Price Guarantee and a £400 discount protected households at a very large cost (about £44 billion for all the energy bill schemes) and weakened the incentive to save energy, while high prices brought more shipments of gas to Europe',
                  'Government failure: controls cut the incentive to supply; subsidies are costly and poorly targeted; emergency policies are hard to remove',
                  'Cash help for poor households may keep the price signal while dealing with fairness',
                  'Evaluation: "always" is hard to defend. Markets are strong at ending shortages and weak at fairness. The answer depends on how long the shortage lasts, on elasticities, on how essential the good is and on income distribution',
                  'An overall assessment of whether the free market is always the best way to deal with such a shortage'],
            'Real, checked 23 Dec 2026: European gas prices peaked in August 2022 and were far lower by 2024; the UK Energy Price Guarantee ran from October 2022 and the £400 discount was paid over winter 2022–23. 15 builds the theory that 25 evaluates, as on the real paper.')
    T.essay(REL, (1910, 'no paper has set 4.1.3.6 alone; joint supply (under 30% on 2023 P3 Q19) and derived demand are the documented weak points, and 25 needs both sides of a wide claim'), 'Nov 2021 P1 Q11–Q12 (shape)', ('11', '12'),
            'Governments in several countries have required fuel companies to blend ethanol made from maize and sugar cane into petrol, to cut carbon emissions. The policy has raised farmers\' incomes. But the same maize feeds people and livestock, and critics say that blending has pushed up the price of food and encouraged farmers to clear forest for crops.',
            'Explain, using examples, how a change in the market for one good can affect the markets for other goods.',
            ['Markets are linked through demand and through supply; a price change in one shifts a curve in another',
             'Competitive demand (substitutes): dearer petrol raises demand for electric cars and rail travel',
             'Joint demand (complements): cheaper consoles raise demand for games',
             'Derived demand: more house building raises demand for bricks and bricklayers',
             'Composite demand: maize used for ethanol, food and animal feed; more demand for one use leaves less for the others and raises the price for all',
             'Joint supply: beef and leather, or petrol and diesel; more of one means more of the other, so its supply shifts right and its price falls',
             'Competing uses of the same resources: land moved into maize shifts the supply of soya left',
             'Linked diagrams: demand for maize shifts right, its price rises, and the supply of beef shifts left because feed costs more',
             'The size of the effect depends on how close the link is (XED), on PES, and on time',
             'Good answers develop two or three links fully with named examples and say which curve shifts and why'],
            'Evaluate the view that governments should not interfere in the market for one good because of the effects on other markets.',
            ['Meaning: intervention (taxes, subsidies, regulation, price controls) in one market has knock-on effects through related markets; some are unintended consequences, a form of government failure',
                  'For the view: ethanol blending raised food prices, which hurts the poor most, and led to forest being cleared (new externalities)',
                  'Examples: over a third of the US maize crop goes to ethanol; Berlin froze rents in 2020 and the number of homes advertised to let fell; the UK Soft Drinks Industry Levy of 2018 led firms to cut sugar and shifted demand to other drinks',
                  'Governments lack the information to predict every link; new distortions may be worse than the first problem; policies are hard to reverse once groups depend on them',
                  'Against the view: effects on other markets can be the aim or a benefit, for example a carbon tax that raises demand for renewables, or a sugar levy that shifts demand to water',
                  'If the first market fails (externalities, monopoly, information failure), leaving it alone also harms related markets: pollution from petrol affects health and farming',
                  'Good policy design can limit side effects: use waste oil and not food crops, phase policies in, combine a tax with help for low-income households',
                  'Size matters: an effect through a weak link (low XED, small share of costs) can be ignored; ethanol took a large share of the maize crop in some countries, so its effect was large',
                  'Free markets also transmit shocks between markets, so doing nothing does not avoid knock-on effects',
                  'Evaluation: judge each case on whether the total gain in welfare exceeds the total loss, counting the related markets; the existence of side effects is a reason for care, not a reason never to act',
                  'An overall assessment of whether knock-on effects are a good enough reason not to intervene'],
            'Checked 24 Dec 2026: ethanol took 36% of the maize used in the USA in 2024/25 (US Department of Agriculture). That the USA, Brazil and India have rules on blending ethanol is from general knowledge.')
    T.essay(DEM, (1840, '15 a list of determinants, developed (2025 P1 Q9 type, high mean); 25 "best way" with an alternative to weigh (2025 P1 Q4: fewer Level 5s)'), 'AQA 2025 P1 Q03–Q04 (essay shape)', ('13', '14'),
            'House prices in England have risen much faster than earnings since the late 1990s: an average home cost about four times average earnings then and close to eight times in recent years. Lower interest rates, a growing population and more people living alone have all been blamed, and so have strict planning rules. The government elected in 2024 set a target of 1.5 million new homes in England over the Parliament.',
            'Explain the main factors that affect the demand for houses in an area.',
            ['Demand for housing: the quantity people are willing and able to buy at each price; shown by a shift of the curve',
             'Real incomes and confidence: housing is a normal good and probably income elastic',
             'The cost and availability of mortgages: most buyers borrow, so a rise in interest rates makes the same house cost more each month and shifts demand left',
             'Population and household size: migration, longer lives and more people living alone increase the number of homes wanted',
             'The price of substitutes (renting) and of complements (commuting costs)',
             'Expected future prices: if buyers expect prices to rise they buy sooner, so rising prices can feed demand; investors and speculation',
             'Features of the area: jobs, schools, transport links, crime',
             'Taxes and schemes: stamp duty, help for first-time buyers',
             'Diagram: demand shifts right against an inelastic supply curve, so the price rises a long way',
             'Good answers develop two or three factors with a chain to demand, and do not confuse them with factors affecting supply'],
            'Evaluate the view that building more houses is the best way to make housing more affordable.',
            ['Affordability: the price of a home compared with incomes, and the cost of a mortgage or rent',
                  'For: prices are high because demand has grown against inelastic supply; planning reform and more building shift supply right and make it more elastic (diagram)',
                  'Building also creates jobs and helps workers move to where the jobs are (geographical mobility)',
                  'Limits: 203,690 homes were added in England in 2025 to 2026, only 0.8% of the stock, so prices respond slowly; builders may hold land back if prices start to fall; there are shortages of skilled workers',
                  'External costs of building: loss of green space, congestion, pressure on schools and surgeries',
                  'Alternatives on the demand side: higher interest rates (affect the whole economy), limits on lending, higher taxes on second homes',
                  'Subsidies to first-time buyers raise demand and may only raise prices when supply is inelastic',
                  'Rent controls: a maximum price causes excess demand and landlords may leave',
                  'State provision: council and social housing helps low-income households directly but costs taxpayers',
                  'Government failure: planning rules are themselves an intervention that limits supply; house-building targets are often missed',
                  'Evaluation: depends on where homes are built, on PES, on the time period, and on whether the problem is price, income or the cost of borrowing; best may be a mixture',
                  "Examples: Auckland in New Zealand allowed denser building in 2016 and construction rose sharply; Help to Buy in England (2013 to 2023) raised demand and was criticised for raising prices; England's average home cost 7.6 times average earnings in 2025, but 10.6 times in London and 5.0 in the North East, so the answer differs by region",
                  'An overall assessment of whether building more houses is the best way to make housing more affordable'],
            'Real, checked 23 Dec 2026: the house price to earnings ratio in England (ONS) was about 3.5 in 1997 and about 8 in recent years; the 1.5 million homes target was set in 2024.')

    # =============================== CONTEXTS ===============================
    # US Geological Survey, Mineral Commodity Summaries 2026 (price, real, 2025 estimated; world consumption 2024 and 2025) and 2025 (consumption 2023)
    th = lambda v: '%d %03d' % divmod(int(v), 1000) if v >= 1000 else '%d' % v
    li = [F(x, 10) for x in (117, 637, 390, 118, 90)]; dem = [F(x) for x in (170, 220, 263)]
    f1 = chart('World price of lithium carbonate, yearly average, 2021 to 2025 (US$ thousand per tonne, adjusted for inflation)', list(range(2021, 2026)), [('Price', li)], 'US$ thousand per tonne', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v if v % 10 else '%d' % v, show=[(0, i) for i in range(5)], half=True, source='Source: US Geological Survey, 2026')
    f2 = chart('World consumption of lithium, 2023 to 2025 (thousand tonnes)', [2023, 2024, 2025], [('Consumption', dem)], 'Thousand tonnes', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 0), (0, 1), (0, 2)], fig=2, half=True, source='Source: US Geological Survey, 2025 and 2026')
    c01 = safe(pct(li[1], li[4]), 1)
    T.context(EQ, (1840, '01 a one-step % fall; 03 inelastic demand and supply (2023 P3 B32: only a small minority analysed it); 04 market forces or intervention, 2019 P1 Q4'), 'AQA 2019 P1 Q01–Q04 (shape)', 'The price of lithium', [f1, f2],
              ('White gold', ['''Lithium is a soft, light metal used in the rechargeable batteries that power electric cars, phones and laptops, and in the large batteries that store electricity from wind and solar farms. Because it is wanted for what it helps to make, demand for lithium depends on how fast those industries grow.''',
                              '''In 2021 and 2022 sales of electric cars grew much faster than mining companies had expected and battery makers scrambled for supplies. The price of lithium rose more than sixfold in under two years. Mining firms earned record profits and rushed to open new mines in Australia, South America, China and Africa.''',
                              '''A new lithium mine takes several years to plan and build, and once it is running its owners are reluctant to close it. By the time many of the new mines opened, growth in electric car sales had slowed and battery makers were using up their stocks. The price collapsed. Some mines closed, thousands of workers lost their jobs, and planned projects were cancelled.''',
                              '''In 2026 the price climbed again as demand for grid batteries surged and several large mines stayed shut, only to fall back when some of them restarted. Traders who had bought lithium in the hope of a further rise sold it quickly, and the price moved by more in a single week than it once had in a whole year.''']),
              ('Living with the swings', ['''Sudden changes in the price of lithium cause problems for everyone in the industry. Car makers find it hard to plan the price of new models, since the battery is the most expensive part of an electric car. Mining regions swing between boom and unemployment. Banks see lithium mines as risky and charge them more to borrow, which means that fewer are built than the world is likely to need in the long run.''',
                                        '''Some governments have stepped in. Several have bought lithium for national stockpiles, others offer mines a guaranteed minimum price, and a few countries with large reserves have nationalised them or limited exports to encourage battery factories at home. Environmental groups want stricter rules, because extraction can use large amounts of water in some of the driest places on earth.''',
                                        '''Others think governments should keep out. High prices have already led battery makers to develop cells that use sodium, which is cheap and plentiful, and to recycle old batteries. Low prices close the least efficient mines. 'The market has solved every lithium shortage and every lithium glut so far,' said one trader. 'Governments would only get in the way.' ''']),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the price of lithium between 2022 and 2025. Give your answer to one decimal place.',
              calc2(fmt(c01, 1, True) + '%', '(9.0 − 63.7) ÷ 63.7 × 100 = %s%%' % fmt(pct(li[1], li[4]), 3), 'the right method with a slip in rounding, or no minus sign and no word such as "fall"; OR the wrong base (%s%%, dividing by 9.0)' % fmt(pct(li[4], li[1]), 1)),
              'Explain how the data in Extract A (Figure 1 and Figure 2) show that changes in demand alone cannot explain changes in the price of lithium.',
              ['If only demand mattered, rising demand would mean a rising price',
               'Figure 2: the world used more lithium every year, up from 170 000 tonnes in 2023 to 263 000 in 2025 (%s)' % chg(170, 263),
               'Figure 1: over the same two years the price fell from $39 000 to $9 000 a tonne (%s)' % chg(390, 90),
               'So the price fell while consumption was rising. Supply must have grown faster than demand in those years',
               'Good answers name the missing influence (supply), or note that consumption can rise because the price has fallen: a movement along the demand curve and not a shift'],
              ('B', 'A new lithium mine takes several years to plan and build', 'With the help of a diagram, explain why the price of lithium has risen and fallen so sharply.'),
              ['Diagram: steep (price inelastic) short-run demand and supply curves; demand shifts right and the price rises a long way; later supply shifts right and the price falls a long way. Two diagrams, or one with both shifts, are credited',
               'Derived demand: demand for lithium depends on sales of electric cars and grid batteries ([[B:wanted for what it helps to make]])',
               'Supply is price inelastic in the short run: it takes years to open a mine, and owners are slow to close one ([[B:reluctant to close it]])',
               'Demand is price inelastic in the short run: battery makers have few substitutes and need lithium to meet orders',
               'So a rise in demand creates a large excess demand at the old price, and the price must rise a long way to remove it ([[B:rose more than sixfold in under two years]])',
               'High prices and profits are a signal and an incentive to open mines ([[B:rushed to open new mines]]), but the extra supply arrives late, when demand growth has slowed: excess supply and a collapse in price',
               'Stocks and expectations add to the swings: firms buy ahead when prices rise and run stocks down when they fall',
               'Good answers explain both the rise and the fall, and why the same shift would matter less with elastic curves'],
              ('C', 'The market has solved every lithium shortage and every lithium glut so far', 'Using the data in the extracts and your knowledge of economics, assess the view that changes in the price of lithium are best left to market forces.'),
              ['Definitions: market forces (demand and supply), the functions of price, price stability, intervention',
                  'Context: the price went from $11 700 to $63 700 a tonne and back to $9 000 within four years (Extract A)',
                  'For market forces: high prices rationed lithium to those who valued it most, signalled the need for mines, and encouraged substitutes and recycling ([[C:develop cells that use sodium]]); low prices closed the least efficient mines ([[C:Low prices close the least efficient mines]])',
                  'Governments do not know the right price; stockpiles and guaranteed prices cost taxpayers money and can keep inefficient mines open',
                  'Against: large swings create uncertainty that cuts investment in mines and in electric cars ([[C:Banks see lithium mines as risky]]); short-run inelasticity means the market overshoots in both directions',
                  'Costs fall on workers and regions, with unemployment when mines shut; labour is geographically and occupationally immobile',
                  'Market failure: external costs of extraction, such as water use in dry places ([[C:large amounts of water]]), are not in the price; producers with large reserves may use market power',
                  'Security: electric cars and energy storage matter for climate policy, so dependence on a few suppliers may justify stockpiles',
                  'Policies: a buffer stock or stockpile (needs money, storage and a good guess at the long-run price); guaranteed minimum price (excess supply if set too high); long-term contracts and futures markets as private answers; tax or regulation for the external costs',
                  'Government failure: export limits and nationalisation may cut world supply and invite retaliation; policies may arrive as late as the mines do',
                  'Evaluation: depends on the aim (stable prices, clean extraction, secure supply), on the time period, and on whether private contracts can deal with risk. The market has ended each shortage, but slowly and at a high cost; intervention is easier to defend for external costs than for price',
                  'Examples: Chile brought its lithium industry under more state control from 2023; the Democratic Republic of Congo stopped cobalt exports in February 2025 to raise the price; the US sold oil from its strategic reserve in 2022 to hold the price of petrol down',
                  'An overall assessment of whether changes in the price of lithium are best left to market forces'],
              'Real, checked 23 Dec 2026 (trade press on lithium carbonate prices): the sixfold rise to the late 2022 peak, the collapse to 2025, the 2026 climb to a two-year high in May and the fall when a large Chinese mine restarted in June. Checked 24 Dec 2026: price and world consumption are from the US Geological Survey (Mineral Commodity Summaries 2025 and 2026; the price for 2025 is its estimate).')

    # Auto Trader Retail Price Index, December 2022 (yearly averages); new cars: Society of Motor Manufacturers and Traders
    up = [F(x) for x in (12999, 13538, 15204, 17548)]
    f1 = chart('Average price of a used car in the UK, yearly average, 2019 to 2022 (£)', [2019, 2020, 2021, 2022], [('Average price', up)], '£', kind='bar', ymin=0, fmt_=th, show=[(0, i) for i in range(4)], half=True, source='Source: Auto Trader, 2023')
    nc = [F(x, 100) for x in (254, 237, 231, 163, 165, 161, 190, 195, 202)]
    f2 = chart('New cars registered in the UK, 2017 to 2025 (millions)', list(range(2017, 2026)), [('New cars', nc)], 'Millions', kind='bar', ymin=0, fmt_=lambda v: '%.2f' % v if v % 1 else '%d' % v, show=[(0, i) for i in range(2, 7)], fig=2, half=True, source='Source: Society of Motor Manufacturers and Traders')
    mean3 = sum(nc[3:6]) / 3; c01 = safe(mean3, 2)
    T.context(REL, (1850, '01 a mean of three values (2024 P1 Q5 type, almost 60% full); 03 two linked markets, a documented weak point; 04 "most efficient" needs efficiency and fairness'), 'AQA 2024 P1 Q01–Q04 (shape)', 'The market for used cars', [f1, f2],
              ('Why did old cars become so expensive?', ['''Most drivers in the UK never buy a new car. They buy one that somebody else has already owned, usually when it is between three and eight years old. The number of used cars for sale therefore depends on how many new cars were sold several years earlier.''',
                         '''During the pandemic, car factories closed and then ran short of computer chips. Around two and a half million fewer new cars were sold in the UK than would have been expected. Buyers who could not get a new car turned to a used one instead, and many people who had relied on buses and trains decided that they would rather drive.''',
                         '''Prices of used cars jumped by more than a quarter in little over a year. Some one-year-old cars sold for more than the same model brand new, because the buyer could drive away that day and not wait for months. Dealers paid more for stock, and owners who had planned to sell found their cars were worth more than they expected.''',
                         '''The cars that were never built are still missing. Dealers say that in 2026 there are far fewer cars aged five to seven years for sale, and that older cars are holding their value.''']),
              ('Who gets the car?', ['''The rise in price did its job, according to many economists. Drivers who could manage without a car sold it. Some households kept their old car for longer, garages repaired vehicles that would once have been scrapped, and more second-hand cars were brought in from abroad. There were no queues and no waiting lists for a used car, only higher prices.''',
                                    '''Others point to those who lost out. In towns with few buses, a car is the only way to get to work, and a low-income household may spend a large part of its income on running one. Such buyers were outbid. Many borrowed at high interest rates to buy older, less reliable cars that pollute more, and some gave up jobs that they could no longer reach.''',
                                    '''Buyers also know less than sellers about whether a car has been in a crash or has a hidden fault, though vehicle history checks are now cheap and easy to find online. 'Prices are the most efficient way of deciding who gets a car,' said one dealer. 'Nobody needs to draw up a list.' A charity for rural communities disagreed: 'Prices ask who can pay. They never ask who needs it.' ''']),
              'Using the data in Extract A (Figure 2), calculate the mean number of new cars registered per year between 2020 and 2022. Give your answer to two decimal places.',
              calc2(fmt(c01, 2) + ' million', '(1.63 + 1.65 + 1.61) ÷ 3 = %s million' % fmt(mean3, 3), 'the right method with a slip in rounding, or the units (million) missing'),
              'Explain how the data in Extract A (Figure 1 and Figure 2) show that new cars and used cars are substitutes.',
              ['Substitutes: when less of one is available, or its price rises, demand for the other rises',
               'Figure 2: new registrations fell from 2.31 million in 2019 to 1.61 million in 2022 (%s)' % chg(nc[2], nc[5]),
               'Figure 1: the average price of a used car rose from £12 999 in 2019 to £17 548 in 2022 (%s)' % chg(up[0], up[3]),
               'The large rises in used prices, in 2021 and 2022, came after the sharp fall in new cars in 2020',
               'New registrations stayed near 1.6 million in all three years from 2020 to 2022, and used prices rose in each of them',
               'The link: buyers who could not get a new car switched to used cars, so demand for used cars shifted right',
               'Good answers note that the effect on price also comes through supply, since fewer new cars today means fewer used cars later'],
              ('B', 'Buyers who could not get a new car turned to a used one instead', 'With the help of a diagram, explain how a shortage of new cars can affect the market for used cars both now and in later years.'),
              ['Diagram: used cars, with demand shifting right (D1 to D2) at once, and supply shifting left (S1 to S2) some years later; both raise the price. Two separate diagrams are credited',
               'Now: new and used cars are substitutes (competitive demand), so demand for used cars rises ([[B:turned to a used one instead]]). There is excess demand at the old price and the price is bid up',
               'Supply of used cars is price inelastic in the short run: no one can make more three-year-old cars, though a higher price brings some owners to sell',
               'Later: used cars come from past sales of new ones ([[B:how many new cars were sold several years earlier]]), so the missing cars mean supply shifts left ([[B:far fewer cars aged five to seven years for sale]])',
               'The price is high at first because of demand and stays high later because of supply. The quantity rises a little at first and falls later',
               'Extent: smaller if new car output recovers, if imports of used cars rise, or if buses and trains win passengers back',
               'Good answers keep the two time periods apart and use the diagram for each'],
              ('C', 'Prices are the most efficient way of deciding who gets a car', 'Using the data in the extracts and your knowledge of economics, evaluate the view that the price mechanism is the best way to allocate used cars between buyers.'),
              ['Definitions: price mechanism, rationing, signalling and incentive functions; allocative efficiency; equity',
                  'Context: the average price rose from about £13 000 to £17 500 between 2019 and 2022 while new registrations fell by almost a third (Extract A)',
                  'For: the price rose until the market cleared, so there was no queue ([[C:no queues and no waiting lists]]); cars went to those willing to pay most; owners had an incentive to sell, repair or import ([[C:garages repaired vehicles that would once have been scrapped]])',
                  'It is cheap to run and needs no central plan; the market has many buyers and sellers, so it is close to competitive',
                  'Against: willingness to pay depends on ability to pay. Low-income workers in places without buses may need a car more than those who outbid them ([[C:a car is the only way to get to work]])',
                  'Market failures: asymmetric information (a seller knows of hidden faults), which can drive good cars out of the market; negative externalities from older, dirtier cars ([[C:older, less reliable cars that pollute more]])',
                  'Alternatives: a maximum price would cause excess demand, waiting lists and hidden payments; a voucher or grant for low-income rural workers keeps the price signal; better buses reduce the need for a car; vehicle checks and consumer law deal with information',
                  'Government failure: price controls would be very hard to enforce in a market with millions of private sellers; grants cost taxpayers money and may push prices up while supply is inelastic',
                  'Wider point: rationing by price is efficient given the distribution of income; whether that is "best" is partly a value judgement',
                  'Evaluation: strong case for prices to allocate cars, with separate help for those who lose out and rules on information and pollution; depends on whether "best" means efficient or fair, and on how long the shortage lasts',
                  'Examples: London paid people to scrap older, dirtier cars when it extended its low emission zone in 2023; the UK car scrappage scheme of 2009 raised demand for new cars and took older ones off the market',
                  'An overall assessment of whether the price mechanism is the best way to allocate used cars'],
              'Real, checked 23 Dec 2026 (Auto Trader, January 2026): about 2.5 million new cars were not sold during the pandemic, the average used car cost about £17 300 in January 2026, and cars aged five to seven years are in short supply. Checked 24 Dec 2026: yearly average prices are from Auto Trader (Retail Price Index, December 2022), new registrations from the SMMT, as listed by car.co.uk.')
