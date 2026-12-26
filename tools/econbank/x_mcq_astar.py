"""Multiple choice at A* for every topic (26 Dec 2026). The bank had 668 at B and 123 at A*, and a topic's A* grade is
claimed partly on multiple choice. Each question joins two ideas or changes the usual routine, needs no knowledge outside
the 7136 specification, and can be done on a calculator in about two minutes. The right answer is computed in the call, and every wrong number is the
result of a named slip."""
from topic import *

S0 = lambda v: fmt(v, 0, True) + '%'
S1 = lambda v: fmt(v, 1, True) + '%'
U1 = lambda v: fmt(v, 1) + '%'
P0 = lambda v: money(v, 0)
P2 = lambda v: money(v, 2)
E2 = lambda v: fmt(v, 2, True)
N0 = lambda v: num(v)
G = lambda v: ('−' if v < 0 else '') + '£%s billion' % (num(abs(F(v))) if F(v).denominator == 1 else fmt(abs(F(v)), 1))
def chg_(unit, pre='£'): return lambda v: 'It does not change' if v == 0 else 'It %s by %s%s%s' % ('rises' if v > 0 else 'falls', pre, num(abs(F(v))) if F(v).denominator == 1 else fmt(abs(F(v)), 1), unit)

def register(B):
    micro(B); macro(B); rest(B)

def micro(B):
    T = Topic(B, 'Elasticity', 'sel')
    T.num('Price elasticity of supply', (1910, 'an elasticity and a separate loss of output, which have to be multiplied and not added'), 'Spec 4.1.3.4 (PES, two steps)',
          'The price of strawberries is 20% higher than last year. The price elasticity of supply is 0.5. Growers planted for the higher price, but frost then destroyed 15% of the crop.\n\nWhat is the change in the quantity supplied compared with last year?',
          (F(110, 100) * F(85, 100) - 1) * 100, [-5, 10, -15, F(85, 10)], S1,
          'The higher price raises the planned quantity by 0.5 × 20 = 10%. The frost leaves 85% of that: 1.10 × 0.85 = 0.935, a fall of 6.5%. Subtracting 15 from 10 gives −5.0%, but the frost destroys 15% of the larger crop and not of last year\'s.')
    T.num('Price elasticity of demand', (1930, 'two groups with different elasticities: the average has to be weighted by quantity'), 'Spec 4.1.3.2 (PED of groups)',
          'A museum sells 600 adult tickets and 400 student tickets a day at the same price. The price elasticity of demand is −0.5 for adults and −2.0 for students. It raises the price by 10% for everybody.\n\nWhat is the price elasticity of demand for all of its tickets together?',
          F(-11, 10), [F(-125, 100), F(-25, 10), F(-5, 10), F(-14, 10)], E2,
          'Adults buy 5% fewer (30 tickets) and students 20% fewer (80 tickets). Together that is 110 of 1 000 tickets, or −11%, and −11 ÷ 10 = −1.10. The simple average of the two elasticities, −1.25, is wrong because adults buy more of the tickets.')
    T.num('Income elasticity of demand', (1920, 'YED and PED set against each other to keep quantity the same'), 'Spec 4.1.3.2 (YED with PED)',
          'The income elasticity of demand for holidays is +1.2 and the price elasticity of demand is −0.8. Incomes rise by 5%. Assume that the two effects can be added.\n\nBy how much must the price of holidays rise to keep the number sold the same?',
          F(12, 10) * 5 / F(8, 10), ['4.8', '6.0', '1.5', '9.6'], U1,
          'Higher incomes raise the quantity demanded by 1.2 × 5 = 6%. The price must cut it by 6%: 6 ÷ 0.8 = 7.5%. Multiplying 6 by 0.8 gives 4.8%, which would be too small to offset the rise.')
    T.num('Cross elasticity of demand', (1950, 'PED, XED and the revenue of two products of one firm'), 'Spec 4.1.3.2 (XED and revenue)',
          'A firm earns £200 000 a year from product X and £100 000 from product Y. It cuts the price of X by 10%. The price elasticity of demand for X is −1.5. The cross elasticity of demand for Y with respect to the price of X is +0.6, and the price of Y does not change.\n\nWhat happens to the firm\'s total revenue?',
          200 * (F(9, 10) * F(115, 100) - 1) - 6, [7, -6, 13, 24], chg_(' 000'),
          'X: price × 0.90 and quantity × 1.15 gives 1.035, so revenue rises by £7 000. Y is a substitute: its sales fall by 0.6 × 10 = 6%, or £6 000. The total rises by only £1 000. A firm with several products must count the sales that it takes from itself.')
    T.mc('PED and total revenue', (1910, 'from the sign of the revenue change to costs and profit, one step beyond the usual rule'), 'AQA 2023 P3 MCQ (PED, one step further)',
         'At its present price the demand for a firm\'s product has a price elasticity of −0.6. It costs the firm something to make each unit. Which one of the following must be true?', 'A small rise in price would raise its profit',
         ['A small cut in price would raise its revenue', 'Its present price is the one that maximises its profit', 'Its total revenue is as high as it can be', 'Its product has many close substitutes'],
         'With inelastic demand a higher price raises total revenue. Fewer units are sold, so total cost falls as well, and profit must rise. It follows that a firm maximising profit never stays where demand is inelastic. Revenue is as high as it can be only where the elasticity is −1.')

    T = Topic(B, 'Price determination in a competitive market', 'spd')
    T.num('Market equilibrium', (1940, 'a percentage shift of demand at every price, then a new equilibrium quantity'), 'Spec 4.1.3.5 (equilibrium, equations)',
          'The demand for a product is Q = 120 − 2P and the supply is Q = 2.5P − 15, where P is in £. Demand then becomes 25% greater at every price.\n\nWhat is the percentage change in the quantity sold?',
          pct(60, F(675, 10)), ['25.0', '10.0', '7.5', '15.0'], lambda v: fmt(v, 1, True) + '%',
          'At first 120 − 2P = 2.5P − 15, so P = £30 and Q = 60. New demand is 150 − 2.5P, so 150 − 2.5P = 2.5P − 15, P = £33 and Q = 67.5. That is 12.5% more. The quantity rises by less than 25% because the price rises too, by 10%.')
    T.num('Supply', (1950, 'supply decided on last year\'s price, followed for two years'), 'Spec 4.1.3.5 (time lag in supply)',
          'Farmers decide how much garlic to plant by looking at last year\'s price: they supply Q = 2 × (last year\'s price) − 20. Demand each year is Q = 100 − P. Last year\'s price was £50.\n\nWhat will the price be next year, one year after this year\'s harvest?',
          80, [20, 40, 50, 60, 100, 90], P0,
          'This year\'s supply is 2 × 50 − 20 = 80, which sells at 100 − 80 = £20. For next year farmers plan 2 × 20 − 20 = 20, which sells at £80. The price that would balance the market is £40, but a lag in supply can make it jump from one side to the other.')
    T.num('Market equilibrium', (1960, 'two markets joined into one, then the flow between them'), 'Spec 4.1.3.5 (markets joined)',
          'In the north of a country demand is Q = 100 − P and supply is Q = P − 20. In the south demand is Q = 80 − P and supply is Q = P. A new road makes it free to move the product from one region to the other.\n\nHow many units will be sent from the south to the north?',
          20, [10, 40, 30, 50], N0,
          'Together demand is 180 − 2P and supply is 2P − 20, so there is one price of £50. In the north 50 are demanded and 30 supplied, so 20 come from the south, where 50 are supplied and 30 demanded. Before the road the prices were £60 and £40.')
    T.num('Market equilibrium', (1910, 'excess demand at a price below equilibrium, turned into lost revenue on a fixed supply'), 'AQA 2024 P3 MCQ (excess demand, twist)',
          'A hall has 2 000 seats. The demand for tickets to a concert is Q = 5 000 − 50P, where P is in £. The band sets a price of £40 so that young fans can come.\n\nHow much revenue does the band give up by not charging the price that just fills the hall?',
          40000, [60000, 120000, 20000, 80000], P0,
          'The hall is just full where 5 000 − 50P = 2 000, at £60. The band loses £20 on each of the 2 000 seats: £40 000. At £40 there are 3 000 buyers, but only 2 000 seats can be sold, so the other 1 000 do not count.')
    T.num('Related markets', (1930, 'joint supply worked out with values per animal'), 'Spec 4.1.3.6 (joint supply)',
          'Each sheep gives 20 kg of meat and 5 kg of wool. The price of wool falls from £4 to £1 a kilogram.\n\nBy how much must the price of meat rise, per kilogram, for farmers to earn as much from each sheep as before?',
          F(15, 20), [3, F(15, 100), F(6, 10), F(5, 10)], P2,
          'The farmer loses 5 × £3 = £15 of wool on each sheep. Spread over 20 kg of meat that is £0.75 a kilogram. Meat and wool are in joint supply, so less demand for one makes the other scarcer and dearer.')

    T = Topic(B, 'The labour market', 'slm')
    T.num('Wages in a competitive market', (1950, 'an inflow of workers raises total employment and lowers that of the first group'), 'Spec 4.1.6.3 (labour supply shift)',
          'In a competitive labour market the demand for labour is L = 200 − 10W and the supply is L = 10W, where L is in thousands and W is the hourly wage (£). Then 40 thousand workers from abroad arrive who will work at any wage.\n\nWhat happens to the employment of the workers who were there before?',
          -20, [-40, 0, 20, 40, -60, -100], chg_(' thousand', ''),
          'Before: 200 − 10W = 10W, so W = £10 and 100 thousand work. After: 200 − 10W = 10W + 40, so W = £8. At £8 only 80 thousand of the first group wish to work, 20 thousand fewer. Total employment rises to 120 thousand, because the lower wage raises the quantity of labour demanded.')
    T.num('Wage discrimination', (1900, 'the part of a pay gap that is not explained, on the right base'), 'Spec 4.1.6.7 (pay gap)',
          'In a firm men earn £20 an hour on average and women £16. A study finds that £2.50 of the difference is due to different jobs and hours.\n\nWhat is the unexplained part of the gap, as a percentage of men\'s pay?',
          F(15, 10) / 20 * 100, ['20.0', '12.5', '9.4', '37.5', '2.5', '5.0'], U1,
          'The gap is £4, of which £1.50 is not explained: 1.50 ÷ 20 = 7.5%. Dividing by women\'s pay gives 9.4%, and 37.5% is the share of the gap that is not explained. The unexplained part may be discrimination, but it may also be due to something that was not measured.')
    T.num('Supply of labour', (1920, 'higher pay weighed against the cost of replacing workers'), 'Spec 4.1.6.3 (turnover)',
          'A firm has 200 workers, each of whom works 1 800 hours a year. Every year 30% of them leave, and each one costs £3 000 to replace. A rise in pay of £1 an hour would cut the share who leave to 10%. Nothing else changes.\n\nWhat would the rise do to the firm\'s yearly profit?',
          -240, [-360, -180, 120, -420, -480], chg_(' 000'),
          'The rise costs 200 × 1 800 × £1 = £360 000. The number who leave falls from 60 to 20, which saves 40 × £3 000 = £120 000. Profit falls by £240 000. Higher pay can partly pay for itself, but here it would need workers to produce more as well.')
    T.num('Demand for labour', (1940, 'derived demand: from the wage through costs and price to jobs'), 'AQA 2018 P1 Q07 (derived demand, as MCQ)',
          'Wages are 40% of a firm\'s costs. Wages rise by 10%, and the firm raises its price by the same percentage as its costs. The price elasticity of demand for its product is −1.5, and it needs the same number of workers for each unit.\n\nWhat is the change in the number of workers it employs?',
          -6, [-15, -4, -10, F(-27, 10), 6], S1,
          'Costs and price rise by 0.40 × 10 = 4%. Sales fall by 1.5 × 4 = 6%, and so does employment. The demand for labour is less elastic when wages are a small part of costs. If they were all of the costs, 15% of the jobs would go.')
    T.mc('The national minimum wage', (1920, 'the one market condition under which a wage floor raises employment, picked from a set of plausible ones'), 'AQA 2022 P1 (monopsony wage, as MCQ)',
         'A minimum wage is raised by 10%. The number of people working in hotels on a small island then goes up, although the number of tourists has not changed. Which one of the following would best explain this?', 'Workers had been paid less than their marginal revenue product by a few hotel owners',
         ['Hotels could easily replace workers with machines', 'Many hotels had been competing for workers at the market wage', 'The demand for hotel workers was perfectly elastic', 'The supply of hotel workers was perfectly inelastic'],
         'When a few owners are the only buyers of labour they can hold pay below marginal revenue product and hire fewer people. A minimum wage then stops an extra worker from raising the pay of all the others, so it is worth hiring more. In a competitive market a wage above equilibrium would cut employment.')

    T = Topic(B, 'Market failure', 'smf')
    T.num('Externalities', (1970, 'a ban compared with the free market, using surplus and total external cost'), 'Spec 4.1.8.4 (welfare)',
          'For a product, marginal private benefit is 50 − Q, where Q is thousands a week and values are in £. Marginal private cost is constant at £10. Each unit causes external costs of £30. The government bans the product.\n\nWhat happens to weekly welfare, compared with the free market?',
          400, [-800, 1200, -50, 0], chg_(' thousand'),
          'The free market sells 40 thousand (50 − Q = 10). Consumers gain ½ × 40 × 40 = £800 thousand and external costs are 40 × 30 = £1 200 thousand, a net loss of £400 thousand. The ban ends that loss. A smaller output of 10 thousand would be better still, with a gain of £50 thousand.')
    T.mc('Public goods and common resources', (1930, 'total benefit against total cost, then who gains from an equal charge'), 'Spec 4.1.8.3 (public goods, numbers)',
         'A flood wall costs £90 000 and protects 1 000 homes. It is worth £200 to each of 400 homes and £50 to each of the other 600. The council thinks of building it and charging every home £90. Which one of the following is correct?', 'The wall adds to total welfare, but most homes would lose from the equal charge',
         ['The wall adds to total welfare, and every home would gain from the equal charge', 'The wall reduces total welfare, although the equal charge covers its cost', 'The wall should not be built, because most homes value it at less than £90', 'The 400 homes that gain most would build it without the council'],
         'The wall is worth 400 × 200 + 600 × 50 = £110 000, more than its cost of £90 000, so it raises total welfare. But 600 homes would pay £90 for something worth £50 to them. The other 400 value it at only £80 000 in all, which is less than it costs.')
    T.num('Externalities', (1940, 'property rights: the cheapest of three outcomes and the joint gain'), 'AQA 2023 P1 Q04 (property rights, MCQ)',
          'Smoke from a factory does £700 of damage a week to a laundry next door. The factory makes a profit of £500 a week. A filter that stops all of the smoke would cost £300 a week. At present nothing is done.\n\nBy how much a week could the two owners gain together from the best agreement?',
          400, [200, 500, 700, 100, 1200], P0,
          'Closing the factory would save £700 and lose £500, a gain of £200. The filter saves £700 for £300, a gain of £400, so it is the best agreement. The laundry could pay for it if the factory has the right to pollute, or the factory if it has not. Clear property rights and few owners make such an agreement likely.')
    T.num('Information failure and other causes', (1950, 'an average price drives out one group, so the average itself changes'), 'Spec 4.1.8.6 (asymmetric information)',
          'An insurer cannot tell who is healthy. Of 150 customers, 100 will each cost it £200 a year and 50 will each cost it £1 100. Healthy people will pay at most £400 for insurance, and the others at most £1 500. The insurer must cover its costs.\n\nWhat price will it end up charging?',
          1100, [200, 500, 650, 400, 1500, 1300], P0,
          'If all buy, the average cost is (100 × 200 + 50 × 1 100) ÷ 150 = £500. The healthy will not pay £500, so they leave. Then each customer costs £1 100 and the price must be £1 100. Healthy people end up without insurance although it would cost less than they are willing to pay: asymmetric information has destroyed part of the market.')

    T = Topic(B, 'Government intervention', 'sgi')
    T.num('Price controls', (1920, 'a guaranteed price with the surplus sold at a loss'), 'Spec 4.1.8.9 (minimum price)',
          'A government promises farmers £200 a tonne for wheat. At this price they supply 620 thousand tonnes, and buyers at home want 500 thousand. The government buys what is left over and sells it abroad at £140 a tonne.\n\nWhat does the policy cost the government?',
          F(72, 10), ['24.0', '16.8', '37.2', '30.0', '3.6', '6.0'], lambda v: '£%s million' % fmt(v, 1),
          'The surplus is 620 − 500 = 120 thousand tonnes. The government loses 200 − 140 = £60 on each: 120 000 × 60 = £7.2 million. Buying it costs £24.0 million, but £16.8 million comes back. Consumers at home also pay more than the world price.')
    T.num('Indirect taxes and subsidies', (1980, 'the cost of a subsidy against the gains in surplus'), 'Spec 4.1.8.9 (subsidy and welfare)',
          'In a market with no externalities demand is Q = 100 − P and supply is Q = P − 20, where P is in £ and Q is thousands a week. The government pays producers a subsidy of £10 a unit.\n\nBy how much a week does the cost of the subsidy exceed the total gain of consumers and producers?',
          25, [50, 225, 450, 400, 5, 10], lambda v: '£%s thousand' % num(v),
          'Without the subsidy Q = 40. With it Q = 45, so it costs 45 × 10 = £450 thousand. Consumers pay £5 less and producers receive £5 more: together they gain 10 × (40 + 45) ÷ 2 = £425 thousand. The difference, ½ × 5 × 10 = £25 thousand, is a welfare loss, as units are made that cost more than they are worth.')
    T.num('Regulation, permits and state provision', (1920, 'the cheapest mix of cutting and buying, with a limit on cutting'), 'AQA 2022 P1 (pollution permits, numbers)',
          'A firm emits 130 tonnes of a gas and has permits for 100. It can cut up to 20 tonnes at a cost of £25 a tonne. Permits cost £40 each, and one is needed for each tonne.\n\nWhat is the lowest cost of keeping to the law?',
          900, [750, 1200, 500, 1300], P0,
          'The firm must deal with 30 tonnes. Cutting is cheaper than buying, but only 20 tonnes can be cut: 20 × 25 = £500. It buys 10 permits for £400, which makes £900. Permits lead each firm to cut where cutting is cheaper than the permit price.')
    T.num('Price controls', (1930, 'the most that buyers would pay for the reduced quantity under a maximum price'), 'Spec 4.1.8.9 (maximum price)',
          'In a market demand is Q = 180 − 2P and supply is Q = 2P − 20, where P is in £. The government sets a maximum price of £40.\n\nWhat is the highest price at which all of the units supplied could be sold again illegally?',
          60, [40, 50, 90, 70], P0,
          'At £40 firms supply 2 × 40 − 20 = 60 units. Buyers would pay up to P where 180 − 2P = 60, which is £60. That is more than the free-market price of £50, because the maximum price has made the product scarcer. The gap of £20 is the reward for breaking the law.')
    T.num('Indirect taxes and subsidies', (1940, 'a tax that is avoided by changing the product'), 'Spec 4.1.8.9 (tax and incentives)',
          'A drinks firm sells 10 million litres a year and makes a profit of 50p on each before tax. A new tax of 24p a litre falls on drinks with a lot of sugar, and the firm cannot raise its price. It could avoid the tax with a new recipe that costs £1.5 million a year and loses 8% of its sales.\n\nHow much more profit a year does the new recipe give than paying the tax?',
          F(5, 10), ['0.9', '2.4', '3.1', '1.3', '0.2', '0.3'], lambda v: '£%s million' % fmt(v, 1),
          'Paying the tax leaves 10 million × 26p = £2.6 million. The new recipe gives 9.2 million × 50p − £1.5 million = £3.1 million, which is £0.5 million more. A tax can work by changing what is sold, and then it raises little revenue.')

def macro(B):
    T = Topic(B, 'Aggregate demand and supply', 'sad')
    T.num('The multiplier and accelerator', (1950, 'gap, multiplier and a leak into imports in one chain'), 'AQA 2024 P2 Q01 (multiplier, extended)',
          'Real output is £1 960 billion and the normal capacity level is £2 000 billion. The marginal propensity to consume is 0.6. The government will spend more in order to close the gap, but 20% of its extra spending will go straight on imports. Consumers buy only goods made at home.\n\nHow much more must it spend?',
          40 / F(25, 10) / F(8, 10), [16, 40, F(128, 10), 12, 50, 100], G,
          'The multiplier is 1 ÷ (1 − 0.6) = 2.5, so £40 billion of extra output needs 40 ÷ 2.5 = £16 billion spent at home. Only 80% of the spending stays at home: 16 ÷ 0.8 = £20 billion.')
    T.num('Components of aggregate demand', (1920, 'both trade flows weighted by their shares, with the sign of imports'), 'Spec 4.2.2.3 (weights of AD)',
          'A country\'s exports are equal to 30% of its aggregate demand and its imports to 25%. Its currency rises in value. The volume of exports falls by 8% and the volume of imports rises by 6%. Nothing else changes.\n\nWhat is the change in real aggregate demand?',
          F(-39, 10), ['-0.9', '-2.4', '-14.0', '0.9'], S1,
          'Lower exports take away 0.30 × 8 = 2.4% and higher imports 0.25 × 6 = 1.5%. Both reduce net exports, so aggregate demand falls by 3.9%. Taking one from the other (−0.9%) forgets that a rise in imports lowers aggregate demand.')
    T.num('Short-run aggregate supply', (1940, 'costs weighted by shares, with productivity taken off wages only'), 'Spec 4.2.2.5 (costs and SRAS)',
          'Wages are 60% of firms\' costs, energy 10% and imported materials 30%. In a year wages per hour rise by 4%, output per hour by 2%, energy prices by 30% and the price of imported materials by 5%.\n\nTo one decimal place, by how much do costs per unit of output rise?',
          (F(60, 100) * (F(104, 102) - 1) + F(3, 100) + F(15, 1000)) * 100, ['6.9', '4.9', '13.0', '39.0'], U1,
          'Labour cost per unit rises by 1.04 ÷ 1.02 = 1.96%. Weighted, that is 0.6 × 1.96 = 1.2%, energy adds 0.1 × 30 = 3.0% and materials 0.3 × 5 = 1.5%: together 5.7%. Without productivity the answer would be 6.9%. SRAS shifts left, mostly because of energy.')
    T.num('Macroeconomic equilibrium and shocks', (1980, 'a supply shock and then the demand policy that restores output, read as a price level'), 'AQA 2023 P2 Q05–Q08 (supply shock, MCQ)',
          'Aggregate demand is Y = 1 200 − 4P and short-run aggregate supply is Y = 200 + 6P, where Y is real output (£ billion) and P is the price level (index). Higher energy costs cut supply by £60 billion at every price level. The government then raises aggregate demand by just enough to bring output back to where it began.\n\nWhat is the price level at the end?',
          110, [100, 106, 104, 116, 120, 126], N0,
          'At first 1 200 − 4P = 200 + 6P, so P = 100 and Y = 800. After the shock supply is Y = 140 + 6P. Without a policy P would be 106 and Y = 776. To supply 800 again firms need 140 + 6P = 800, so P = 110. Restoring output after a supply shock costs more inflation.')

    T = Topic(B, 'Fiscal policy', 'sfi')
    T.num('Taxes and government spending', (1960, 'a revenue-neutral reform: the tax base shrinks, so the rate has to rise'), 'Spec 4.2.5.1 (tax reform, revenue)',
          'A country taxes all income at 20%. Its 30 million workers earn £900 billion in all, and each of them earns more than £10 000. The government decides that the first £10 000 of everybody\'s income will be free of tax, and it wants to collect as much as before.\n\nWhat rate must it charge on the rest?',
          30, [20, 25, 40, 50, 27], lambda v: '%d%%' % v,
          'It collects 20% of 900 = £180 billion now. The free amount covers 30 million × £10 000 = £300 billion, which leaves £600 billion to tax, and 180 ÷ 600 = 30%. The reform makes the tax progressive, because the free amount is a larger share of a low income, but every extra £1 earned is now taxed at 30% and not 20%.')
    T.num('Budget balance and national debt', (1930, 'tax on the extra output set against the interest, not the output itself'), 'Spec 4.2.5.1 (borrowing to invest)',
          'A government borrows £12 billion at 3% interest to build a railway. The railway raises GDP by £1.5 billion a year. Taxes are 40% of GDP.\n\nOnce the railway is open, by how much a year does it improve the government\'s budget balance?',
          240, [600, 1140, 1500, 360, 144], lambda v: '£%s million' % num(v),
          'Extra tax is 40% of 1 500 = £600 million, and interest is 3% of 12 000 = £360 million, so the balance improves by £240 million a year. The debt is still there, but borrowing to invest can pay for its own interest. Borrowing for current spending that adds nothing to GDP cannot.')
    T.mc('Progressive, proportional and regressive taxes', (1910, 'one regressive and one progressive tax added together'), 'AQA 2025 P3 MCQ (types of tax, combined)',
         'Household L has an income of £20 000 and spends 90% of it. Household H has an income of £100 000 and spends 60% of it. A sales tax takes 10% of all spending. Income tax takes 5% of L\'s income and 10% of H\'s. Which one of the following describes the taxes?', 'The sales tax is regressive, but the two taxes together are progressive',
         ['The sales tax is proportional, and the two taxes together are progressive', 'The sales tax is regressive, and the two taxes together are regressive', 'The sales tax is regressive, but the two taxes together are proportional', 'The sales tax is progressive, because H pays more of it than L'],
         'The sales tax takes 9% of L\'s income and 6% of H\'s, so it is regressive, although H pays more pounds. With income tax added, L pays 14% and H 16%: the system is progressive. A tax system has to be judged as a whole.')
    T.num('Taxes and government spending', (1910, 'the break-even fall in the tax base, which is not the rise in the rate'), 'Spec 4.2.5.1 (Laffer curve, numbers)',
          'A government raises the top rate of income tax from 45% to 50%. Some of those who pay it work less, move abroad or report less income.\n\nBy how much can the income taxed at this rate fall before the government collects less than it did?',
          10, ['5.0', '11.1', '50.0', '4.5'], U1,
          'Revenue is the rate times the income taxed. It stays the same if the income falls to 45 ÷ 50 = 90% of what it was, a fall of 10%. The rate itself rises by 11.1%, but the fall is measured from the old income. Beyond this point the economy would be on the far side of the Laffer curve.')
    T.num('Cyclical and structural deficits', (1920, 'automatic stabilisers on both sides of the budget, in pounds'), 'AQA 2024 P2 Q14 (deficit, as MCQ)',
          'A government expects a GDP of £2 500 billion. A recession makes GDP 3% lower. Taxes are 40% of GDP, and spending on benefits is £5 billion higher than planned.\n\nBy how much does the recession raise the budget deficit?',
          35, [75, 30, 80, 25], G,
          'GDP is £75 billion lower, so tax revenue falls by 0.4 × 75 = £30 billion. With £5 billion more on benefits the deficit is £35 billion higher. Nothing has been decided by the government: this is the cyclical part of the deficit, which goes when output recovers.')

    T = Topic(B, 'Financial markets and monetary policy', 'sfm')
    T.num('Bonds and shares', (1960, 'coupon and capital gain on the price paid, then corrected for inflation'), 'Spec 4.2.4.1 (bond return)',
          'An investor buys a government bond for £950. In one year it pays £40 of interest and is repaid at £1 000. Prices rise by 3% over the year.\n\nTo one decimal place, what is the real return?',
          (F(1040, 950) / F(103, 100) - 1) * 100, ['9.5', '4.0', '1.2', '6.8'], U1,
          'The investor receives £1 040 for £950, a gain of 9.47%. In real terms that is 1.0947 ÷ 1.03 = 1.063, or 6.3%. A bond bought below £1 000 gives a gain when it is repaid as well as its interest, so its return is higher than its yearly payment suggests.')
    T.num('Money and financial markets', (1940, 'a foreign interest rate and a move in the exchange rate'), 'Spec 4.2.4.3 (exchange rate channel)',
          'A British saver puts money in an American account that pays 5% a year. During the year the pound rises by 4% against the dollar.\n\nTo one decimal place, what is the saver\'s return in pounds?',
          (F(105, 104) - 1) * 100, ['5.0', '9.2', '-1.0', '9.0'], S1,
          'Each dollar becomes 1.05 dollars, but a dollar now buys fewer pounds: 1.05 ÷ 1.04 = 1.0096, a gain of 1.0%. If the pound had fallen, the saver would have gained twice. Expected changes in exchange rates matter as much as interest rates when money moves between countries.')
    T.num('Monetary policy', (1930, 'the effect of a higher rate on what is left to spend, not on the bill'), 'AQA 2023 P2 Q05–Q08 (mortgages, as MCQ)',
          'A family has £40 000 a year after tax. It spends £24 000 on essentials and pays only the interest on a mortgage of £200 000. The interest rate on the mortgage goes up from 2% to 5%.\n\nBy how much does the money left for other spending fall?',
          50, ['15.0', '150.0', '37.5', '3.0'], U1,
          'Interest goes from £4 000 to £10 000. What is left falls from 40 000 − 24 000 − 4 000 = £12 000 to £6 000, or by 50%. The £6 000 is only 15% of the family\'s income, but it all comes out of spending that can be cut. This is why higher rates hit restaurants and shops hard.')
    T.num('Regulation and financial stability', (1920, 'a loss on loans falls on the owners\' capital and not on deposits'), 'Spec 4.2.4.2 (bank balance sheet)',
          'A bank has loans of £180 billion, government bonds of £15 billion and cash of £5 billion. It owes £185 billion to depositors, and the rest is its owners\' capital. In a recession 6% of its loans are never repaid.\n\nHow much capital does it have left?',
          F(42, 10), ['14.1', '9.0', '10.8', '15.0', '2.4', '3.0'], G,
          'Assets are £200 billion, so capital is 200 − 185 = £15 billion. The loss is 6% of 180 = £10.8 billion, which leaves £4.2 billion. Depositors are owed as much as before. A loss of 6% on loans destroys almost three quarters of the capital, and so regulators ask banks to hold enough of it.')
    T.num('Bonds and shares', (1930, 'new shares sold at a lower price and what they do to an owner\'s stake'), 'Spec 4.2.4.1 (issuing shares)',
          'A company has 20 million shares, and its founder owns 2 million of them. The company needs £25 million for a new factory. To sell enough new shares it has to offer them at £4 each, although the price had been £5. The founder buys none.\n\nWhat share of the company does the founder own afterwards?',
          F(2) / F(2625, 100) * 100, ['8.0', '10.0', '6.3', '12.5'], U1,
          'The company must sell 25 ÷ 4 = 6.25 million shares, so there are 26.25 million. The founder has 2 ÷ 26.25 = 7.6%. At £5 only 5 million new shares would have been needed. New shares do not have to be repaid like a loan, but the owners give up part of the company.')

    T = Topic(B, 'Supply-side policies', 'sss')
    T.num('Interventionist policies', (1960, 'the free-rider problem in training turned into the smallest grant that works'), 'AQA 2024 P2 (training, as MCQ)',
          'Training a worker costs a firm £9 000. For the next four years the worker produces £4 000 a year more and is paid £1 000 a year more. The firm expects that half of those it trains will leave for a rival after one year. It wants only to cover its costs.\n\nWhat is the smallest grant per worker that would persuade it to train?',
          1500, [3000, 4500, 7000, 6000, 500, 1000, 750], P0,
          'The firm gains £3 000 in the first year and on average half of £3 000 in each of the next three: 3 000 + 4 500 = £7 500. That is £1 500 less than the cost. The training adds £16 000 of output for £9 000, so it is worth having, but part of the gain goes to rivals and to the worker.')
    T.num('Free-market policies', (1900, 'a lower rate on a larger base: the cost of a tax cut after the response'), 'Spec 4.2.5.2 (tax cuts)',
          'Firms make taxable profits of £400 billion. The government cuts the tax on profits from 25% to 20%. More investment makes taxable profits 10% higher.\n\nBy how much does the cut reduce tax revenue?',
          12, [20, 8, 10, 40], G,
          'Revenue was 25% of 400 = £100 billion. It becomes 20% of 440 = £88 billion, £12 billion less. The larger profits win back £8 billion of the £20 billion that the cut would otherwise cost. Profits would have to rise by 25% for the cut to pay for itself.')
    T.num('Effects on the economy', (1940, 'productivity rises through a move between sectors, not within them'), 'Spec 4.2.3.1 (productivity mix)',
          'In a country 40% of workers are in farming and produce £30 an hour. The other 60% are in industry and services and produce £60 an hour. A quarter of the farm workers move to the other sector. Output per hour in each sector does not change.\n\nBy how much does the country\'s output per hour rise?',
          pct(48, 51), ['10.0', '25.0', '3.0', '100.0', '2.5', '5.9'], U1,
          'At first the average is 0.4 × 30 + 0.6 × 60 = £48. A quarter of 40% is 10% of all workers, so the average becomes 0.3 × 30 + 0.7 × 60 = £51, a rise of 6.3%. Policies that help workers to change jobs can raise productivity although nobody works better than before in the same job.')
    T.num('Unemployment and incentives to work', (1900, 'which kinds of unemployment each policy can reach'), 'AQA 2024 P2 Q11 (unemployment, as MCQ)',
          'A country\'s unemployment rate is 6.0%: 1.5% is frictional, 3.0% is structural and the rest is due to weak demand. A training scheme cuts structural unemployment by a third, and aggregate demand returns to its normal level.\n\nWhat is the new unemployment rate?',
          F(35, 10), ['4.0', '5.0', '4.5', '3.0', '2.0', '1.5'], U1,
          'Weak demand accounts for 6.0 − 1.5 − 3.0 = 1.5%, which goes. Structural unemployment falls from 3.0% to 2.0%. That leaves 1.5 + 2.0 = 3.5%. A return of demand alone would leave 4.5%, the natural rate before the scheme.')

    T = Topic(B, 'The international economy', 'sie')
    T.num('Exchange rate systems', (1930, 'a weaker currency raises revenue in pounds and the cost of imported parts'), 'Spec 4.2.6.4 (exporter\'s profit)',
          'A British firm sells a machine in the USA for $1 500. It costs £800 to make, and £300 of this is for parts that are priced in dollars. The pound falls from $1.50 to $1.20. The dollar prices of the machine and of the parts do not change.\n\nWhat is the firm\'s new profit on each machine?',
          375, [200, 250, 450, 425, 175], P0,
          'The firm now gets 1 500 ÷ 1.20 = £1 250 and not £1 000. The parts cost $450, which is now £375 and not £300, so the machine costs £875 to make. Profit is 1 250 − 875 = £375, up from £200. A weaker pound helps exporters less when they use imported parts.')
    T.num('Trade and protectionism', (1960, 'trade diversion: the gain to buyers set against the tariff revenue that is lost'), 'Spec 4.2.6.2 (trade diversion, numbers)',
          'A country puts a tariff of 25% on all imported bicycles. It buys 1 million a year from country A, which sells them at £100. Country B sells the same bicycle at £110. The country then forms a customs union with B, and still buys 1 million a year.\n\nHow much does the country as a whole lose each year?',
          10, [15, 25, 40, 5], lambda v: '£%d million' % v,
          'Before, buyers paid £125 for a bicycle from A, and £25 of that went to their own government. Now they pay £110 for one from B without a tariff. Buyers gain £15 on each, the government loses £25, and the country loses £10, which is the extra cost of buying from B. This is trade diversion.')
    T.num('Trade and protectionism', (1970, 'a tariff on the finished product and its effect on the value added at home'), 'Spec 4.2.6.2 (tariffs, value added)',
          'A bicycle costs £200 on the world market. A firm at home makes bicycles from imported parts that cost £120 for each one. The government puts a tariff of 20% on imported bicycles but none on parts, and the firm raises its price to match.\n\nBy how much does the amount that the firm keeps on each bicycle, after paying for the parts, rise?',
          50, [20, 40, 25, 33, 60, 100], lambda v: '%d%%' % v,
          'The price goes from £200 to £240. After paying £120 for parts the firm keeps £120 and not £80, a rise of 50%. A tariff of 20% can therefore protect the work done at home much more than 20%. The reverse is true if there is a tariff on the parts as well.')
    T.num('Exchange rate systems', (1940, 'how long reserves can hold a fixed rate, with the currency turned into dollars'), 'Nov 2020 P2 Q14 (fixed rate, as MCQ)',
          'A central bank keeps its currency, the crown, at $0.50. At this rate people want to sell 55 million crowns a week and to buy 40 million. The bank has reserves of $60 million.\n\nFor how many weeks can it hold the rate, if nothing changes?',
          8, [4, 2, 3, 16], lambda v: '%d weeks' % v,
          'Each week the bank must buy 55 − 40 = 15 million crowns, which costs 15 × 0.50 = $7.5 million. 60 ÷ 7.5 = 8 weeks. Dividing 60 by 15 gives 4, but the reserves are in dollars and the gap is in crowns. Before the end the bank would probably raise interest rates or let the crown fall.')
    T.num('Economic growth and development', (1910, 'from output made in a country to income that belongs to its people'), 'Spec 4.2.6.5 (GDP and GNI)',
          'A country of 20 million people has a GDP of $50 billion. Foreign mining companies earn $8 billion there and take it home. Its own citizens earn $5 billion on short jobs abroad and bring it back.\n\nWhat is the average national income per person?',
          2350, [2500, 2750, 2100, 3150], lambda v: '$' + num(v),
          'Income that belongs to the country\'s people is 50 − 8 + 5 = $47 billion, and 47 billion ÷ 20 million = $2 350. GDP per head, $2 500, counts what is made in the country, whoever earns it. The two can differ a lot where foreign firms own the main industry.')

    T = Topic(B, 'Macroeconomic objectives and policy', 'smo')
    T.num('The Phillips curve', (1970, 'expected inflation catches up each year while unemployment is held below its natural rate'), 'Spec 4.2.3.4 (Phillips, expectations)',
          'The natural rate of unemployment is 5%. For each percentage point that unemployment is below 5%, inflation is half a percentage point higher than people expected. People always expect last year\'s inflation, which was 3%. The government now keeps unemployment at 3%.\n\nWhat is inflation in the third year of this policy?',
          6, [4, 3, 9, 5], lambda v: '%d%%' % v,
          'Unemployment is 2 points too low, which adds 1 point to expected inflation every year: 3 + 1 = 4% in the first year, 5% in the second and 6% in the third. Unemployment below the natural rate brings inflation that keeps on rising, and so there is no trade-off in the long run.')
    T.num('Types and causes of unemployment', (1930, 'stock, flow and average duration'), 'Spec 4.2.3.2 (stocks and flows)',
          'In a country 1.5 million people are unemployed. Each month 300 000 people become unemployed, and the same number find a job. The total does not change.\n\nHow long does a person stay unemployed on average?',
          5, [3, 12, 20, 2, 4], lambda v: '%d months' % v,
          'If 300 000 of 1.5 million leave each month, it takes 1 500 000 ÷ 300 000 = 5 months on average for the whole group to be replaced. The same rate of unemployment is much less harmful if many people are out of work for a short time than if a few are out of work for years.')
    T.num('Types and causes of unemployment', (1950, 'unemployment due to immobility separated from a lack of jobs'), 'AQA 2023 P2 Q07 (structural, as MCQ)',
          'In the north of a country there are 200 thousand unemployed people and 50 thousand vacancies. In the south there are 80 thousand unemployed people and 120 thousand vacancies. Any unemployed person could do any of the jobs, but nobody moves from one region to the other.\n\nHow many people stay unemployed only because nobody moves?',
          40, [110, 150, 170, 70], lambda v: '%d thousand' % v,
          'If nobody moves, 150 thousand stay unemployed in the north and none in the south, where 40 thousand vacancies are left. If people could move, 280 − 170 = 110 thousand would still have no job. The difference, 40 thousand, is due to geographical immobility. The other 110 thousand are due to a lack of jobs.')
    T.num('Consequences of inflation and deflation', (1920, 'two years of high inflation against two years on target, compounded'), 'AQA 2025 P3 MCQ 16 (target, twist)',
          'A central bank has a target of 2% inflation a year. Inflation was 8% in one year and 5% in the next.\n\nTo one decimal place, how much higher is the price level than it would have been with inflation on target in both years?',
          (F(108, 100) * F(105, 100) / F(102, 100) ** 2 - 1) * 100, ['13.4', '3.0', '6.0', '11.4'], U1,
          'Prices rose by 1.08 × 1.05 = 1.134 and not by 1.02² = 1.0404. 1.134 ÷ 1.0404 = 1.090, so they are 9.0% higher. When inflation returns to 2% this gap stays: prices go on rising from the higher level, which is why people still feel poorer.')

    T = Topic(B, 'Economic growth', 'seg')
    T.num('Causes of economic growth', (1930, 'two growth rates combined and compounded over ten years'), 'Spec 4.2.1.2 (GDP per head over time)',
          'A country\'s real GDP grows by 4% a year and its population by 1.5% a year.\n\nTo the nearest per cent, by how much does real GDP per head rise in 20 years?',
          (F(1040, 1015) ** 20 - 1) * 100, [50, 119, 69, 80], lambda v: fmt(v, 0) + '%',
          'Each year GDP per head grows by 1.04 ÷ 1.015 = 1.0246, or 2.46%. Over 20 years that is 1.0246²⁰ = 1.63, a rise of 63%. Total GDP rises by 119%. Adding 2.5% twenty times gives 50%, which leaves out growth on earlier growth.')
    T.num('Output gaps', (1950, 'actual and potential output grow at different rates for two years'), 'Spec 4.2.3.4 (output gap)',
          'An economy\'s output is 2% below its potential. For two years output grows by 3% a year, while potential output grows by 1.5% a year.\n\nTo one decimal place, what is the output gap at the end, as a percentage of potential output?',
          (F(98, 100) * F(103, 100) ** 2 / F(1015, 1000) ** 2 - 1) * 100, ['-0.5', '-2.0', '3.0', '4.1'], S1,
          'Take potential as 100 and output as 98. After two years output is 98 × 1.03² = 103.97 and potential is 100 × 1.015² = 103.02. The gap is 103.97 ÷ 103.02 − 1 = +0.9%. The economy has moved from spare capacity to overheating, so inflation is likely to rise.')
    T.num('Costs, benefits and sustainability', (1940, 'growth and falling emissions per pound, over ten years'), 'AQA 2023 P2 Q14 (growth, as MCQ)',
          'A country\'s real GDP grows by 2% a year. The carbon dioxide emitted for each £1 of GDP falls by 5% a year.\n\nTo the nearest per cent, how do its yearly emissions change over ten years?',
          ((F(102, 100) * F(95, 100)) ** 10 - 1) * 100, [-30, -40, 22, -50], S0,
          'Emissions are GDP times emissions per £1 of GDP: 1.02 × 0.95 = 0.969 each year. After ten years 0.969¹⁰ = 0.73, a fall of 27%. Without growth the fall would have been 40%. Growth and lower emissions are possible together, but only if technology improves faster than output grows.')
    T.num('The economic cycle', (1920, 'a fall and an equal rise, measured against the old trend'), 'AQA 2024 P2 Q09 (recovery, as MCQ)',
          'An economy normally grows by 2% a year. In a recession real GDP falls by 8% in one year. In the next year it rises by 8%.\n\nTo one decimal place, how far is it below the level that it would have reached with normal growth in both years?',
          -(F(92, 100) * F(108, 100) / F(102, 100) ** 2 - 1) * 100, ['0.6', '4.0', '8.0', '2.0'], U1,
          '0.92 × 1.08 = 0.9936, so output is 0.6% lower than before the recession. With normal growth it would have been 1.02² = 1.0404. 0.9936 ÷ 1.0404 = 0.955, which is 4.5% below the old path. Fast growth in a recovery does not show that the lost output has been made up.')

def rest(B):
    T = Topic(B, 'Measures of economic performance', 'sep')
    T.num('Index numbers', (1920, 'two series with different base years joined'), 'Spec 4.2.1.3 (index numbers)',
          'A price index with 2015 = 100 stood at 110 in 2018 and 120 in 2020. A new index with 2020 = 100 stands at 115 in 2025.\n\nTo one decimal place, by how much did prices rise from 2018 to 2025?',
          pct(110, 138), ['4.5', '28.0', '15.0', '24.1'], U1,
          'On the old base the 2025 value is 120 × 1.15 = 138. From 2018 that is 138 ÷ 110 = 1.255, a rise of 25.5%. The two indices cannot be compared directly, because each 100 stands for the prices of a different year. A change of 28 points is not 28% either.')
    T.num('National income and living standards', (1950, 'average income rises while most people gain nothing'), 'Spec 4.2.1.4 (limits of averages)',
          'The richest tenth of people receive 40% of all income. In one year the income of the richest tenth rises by 10%, and average income rises by 4%. The number of people does not change.\n\nWhat happens to the average income of everybody else?',
          0, ['-3.3', '4.0', '-6.0', '2.4', '10.0'], S1,
          'Take total income as 100: the rich have 40 and the others 60. The total becomes 104 and the rich have 44, so the others still have 60: no change. The whole of the growth went to the richest tenth. An average says nothing about how income is shared.')
    T.num('Economic indicators', (1920, 'unemployment and employment rise together when more people look for work'), 'Spec 4.2.1.2 (labour market indicators)',
          'A country has 40 million people of working age. The share who are in the labour force rises from 75% to 78%, and the unemployment rate rises from 4% to 6%.\n\nTo two decimal places, what is the change in the number of people in work?',
          F(528, 1000), ['-0.60', '1.20', '-0.80', '0.67'], lambda v: fmt(v, 2, True) + ' million',
          'At first 40 × 0.75 × 0.96 = 28.80 million were in work, and later 40 × 0.78 × 0.94 = 29.33 million: 0.53 million more. Unemployment rose as well, because more people were looking for a job. One indicator alone would give the wrong idea of the labour market.')

    T = Topic(B, 'Economic methodology and the economic problem', 'smt')
    T.num('Scarcity, choice and opportunity cost', (1900, 'costs that would be paid in any case are not part of opportunity cost'), 'Spec 4.1.1.4 (opportunity cost)',
          'Fees for a three-year degree are £9 500 a year. Rent and food would cost a student £12 000 a year at university and the same at home. Without the degree the student would earn £20 000 a year after tax.\n\nWhat is the opportunity cost of the degree?',
          88500, [64500, 124500, 28500, 60000], P0,
          'The student gives up the fees and the earnings: 3 × (9 500 + 20 000) = £88 500. Rent and food are paid whatever the student does, so they are not a cost of the degree. The best alternative, a job, is usually the largest part of the cost.')
    T.mc('Economic methodology', (1900, 'the word "should" used for a prediction: wording alone does not settle it'), 'AQA 2022 P3 MCQ (normative, twist)',
         'Which one of the following statements could be tested with evidence?', 'A cut in fuel duty should lead people to drive more',
         ['A cut in fuel duty would be unfair to people without cars', 'The government should cut fuel duty, because people would drive more', 'The government spends too much on roads', 'It is wrong to tax people for driving to work'],
         'A positive statement can be tested, whether it is true or not. Here "should lead" means "is expected to lead", which can be checked against data on traffic. "The government should cut" is about what ought to be done. The reason given with it can be tested, but the advice cannot.')
    T.num('Production possibility diagrams', (1950, 'two limited resources, so the opportunity cost changes along the frontier'), 'Spec 4.1.1.5 (PPF from resources)',
          'A workshop has 100 hours of labour and 70 hours of machine time a week. A table needs 2 hours of labour and 1 hour of machine time. A chair needs 1 hour of labour and 1 hour of machine time. It makes 20 tables and as many chairs as it can.\n\nHow many chairs must it give up to make 40 tables?',
          30, [20, 40, 10, 50], N0,
          'With 20 tables there are 60 hours of labour and 50 of machine time left, so 50 chairs. With 40 tables there are 20 hours of labour and 30 of machine time left, so 20 chairs. It gives up 30. At first machines are the limit and later labour is, and so the opportunity cost of a table goes up.')

    T = Topic(B, 'Individual economic decision making', 'sid')
    T.num('Rational choice and utility', (1940, 'marginal utility per pound with a budget that runs out in the middle'), 'Spec 4.1.2.1 (marginal utility)',
          'A pastry costs £2 and a sandwich £4. The table shows the extra satisfaction (units) from each one.\n\nNumber     |  1 |  2 |  3 |  4\nPastries   | 20 | 16 | 12 |  9\nSandwiches | 36 | 28 | 20 | 12\n\nA rational consumer has £16 to spend. How much satisfaction can they get?',
          121, [120, 112, 105, 132, 153], lambda v: '%d units' % v,
          'Per £1 the pastries give 10, 8, 6 and 4.5 units and the sandwiches 9, 7, 5 and 3. The best order is pastry, sandwich, pastry, sandwich, pastry, which costs £14, and the £2 left buys a fourth pastry: 57 + 64 = 121 units. Two pastries and three sandwiches also cost £16 but give 36 + 84 = 120.')
    T.num('Behavioural economics', (1910, 'loss aversion set against expected value'), 'Spec 4.1.2.3 (loss aversion)',
          'A game costs nothing to enter. Half of the players win a prize and the other half must pay £100. A player feels a loss twice as strongly as a gain of the same size.\n\nHow large must the prize be for this player just to be willing to play?',
          200, [50, 100, 150, 400], P0,
          'A loss of £100 feels like £200, so with equal chances the prize must be £200. Someone who weighed gains and losses equally would play for anything above £100. Loss aversion can explain why people refuse offers that would make them better off on average.')
    T.mc('Behavioural economics', (1910, 'the one result that a rational consumer would not produce, among three that they would'), 'Spec 4.1.2.3 (sunk costs)',
         'Which one of the following is hardest to explain if people are rational and maximise their utility?', 'Diners who paid in advance for a buffet eat until they feel ill, to get their money\'s worth',
         ['Drivers queue for ten minutes to buy cheaper petrol', 'More umbrellas are sold on wet days, although the price is the same', 'Shoppers pay more for a brand that has been reliable in the past', 'Some people stop a film half way, although they paid for it'],
         'Money that has been paid and cannot be got back should not affect what a rational person does next. Eating until ill lowers utility and saves nothing. The other choices compare benefits with costs still to come: time against money, a changed need, or useful information about quality.')

    T = Topic(B, 'Market structures', 'sms')
    T.num('Oligopoly', (1910, 'a merger that brings another firm into the top four'), 'Spec 4.1.5.5 (concentration ratio)',
          'The five largest firms in a market have shares of 30%, 22%, 14%, 9% and 7%. The second and third largest firms merge, and the new firm loses 4 percentage points of the market to very small firms.\n\nWhat is the four-firm concentration ratio after the merger?',
          78, [82, 71, 75, 85], lambda v: '%d%%' % v,
          'The new firm has 22 + 14 − 4 = 32%. The four largest are now 32, 30, 9 and 7, which add up to 78%. Before the merger the ratio was 75%. The old fifth firm moves up into the top four, so the ratio can rise although the merged firm lost customers.')
    T.num('Oligopoly', (1930, 'a pay-off matrix and the penalty that changes the best reply'), 'Spec 4.1.5.5 (game theory)',
          'Two firms each choose a high or a low price. The table shows the yearly profit (£ million) of firm X, and firm Y is in the same position.\n\nPrices    | Y high | Y low\nX high    |     10 |     2\nX low     |     14 |     6\n\nA trade body can fine a member for charging the low price. How large must the fine be, at least, for a high price to be as good a choice as a low one?',
          4, [8, 12, 2, 10], lambda v: '£%d million' % v,
          'Without a fine a low price is better whatever the rival does: 14 is more than 10, and 6 is more than 2. The difference is £4 million in both cases, so a fine of £4 million makes the two equal. Collusion is hard to keep up without a penalty, and such an agreement would break competition law.')
    T.num('Contestability and competition', (1920, 'only the part of the investment that cannot be recovered is a sunk cost'), 'Spec 4.1.5.9 (contestable markets)',
          'To enter a market a firm must buy equipment for £500 000. It would make £60 000 a year before the cost of the equipment. It expects large rivals to drive it out after two years, when it could sell the equipment for 70% of what it paid.\n\nWhat would it gain or lose in all?',
          -30, [-380, 120, -150, -80], lambda v: ('A gain' if v > 0 else 'A loss') + ' of £%d 000' % abs(v),
          'The firm earns 2 × 60 000 = £120 000. It gets back 0.7 × 500 000 = £350 000, so the sunk cost is £150 000. The total is 120 000 − 150 000 = −£30 000, and it stays out. If the equipment could be sold for 80% it would enter: low sunk costs make a market contestable.')

    T = Topic(B, 'Perfect competition and monopoly', 'spm')
    T.num('Perfect competition', (1900, 'the loss from producing compared with the loss from closing'), 'Spec 4.1.5.3 (short-run loss)',
          'A firm in perfect competition sells 100 units a day at £14 each. Its total cost is £1 800 a day, of which £600 is fixed.\n\nBy how much a day would its loss be larger in the short run if it stopped producing?',
          200, [400, 600, 1000, 100], P0,
          'Producing gives 1 400 − 1 800 = a loss of £400. If it stops it still pays its fixed costs, a loss of £600, which is £200 more. Price (£14) is above average variable cost (£12), so each unit pays for part of the fixed costs. In the long run the firm will leave.')
    T.num('Monopoly', (1970, 'three prices for a natural monopoly; the lowest that covers all costs'), 'Spec 4.1.5.6 (natural monopoly rules)',
          'A water company is a monopoly. Demand is P = 50 − Q (£, thousands of units). It has fixed costs of £300 thousand, and each unit costs £10 to supply.\n\nWhat is the lowest price at which it can cover all of its costs?',
          20, [10, 30, 40, 25], P0,
          'Total revenue less total cost is (50 − Q)Q − 300 − 10Q = 40Q − Q² − 300, which is zero at Q = 10 and Q = 30. The larger output has the lower price, 50 − 30 = £20. A price equal to marginal cost (£10) would lose £300 thousand, and the price that maximises profit is £30.')
    T.num('Price discrimination', (1960, 'perfect price discrimination: total welfare, not only profit'), 'Spec 4.1.5.7 (price discrimination)',
          'Demand for a monopolist\'s product is P = 60 − Q, so its marginal revenue is 60 − 2Q. Every unit costs £20 to make, there are no fixed costs, and Q is in thousands. The firm then finds a way to charge each buyer the most that they will pay.\n\nWhat happens to the total of consumer surplus and profit?',
          200, [400, -200, 0, 800], chg_(' thousand'),
          'With one price 60 − 2Q = 20, so Q = 20 and P = £40. Profit is £400 thousand and consumer surplus ½ × 20 × 20 = £200 thousand, together £600 thousand. Charging each buyer their limit, the firm sells 40 thousand and makes ½ × 40 × 40 = £800 thousand. The total rises by £200 thousand, although consumers lose everything they had.')

    T = Topic(B, 'Production, costs and revenue', 'sco')
    T.num('Economies of scale', (1900, 'savings from a merger found from average costs, not from their difference'), 'Spec 4.1.4.5 (economies of scale)',
          'Firm A makes 100 000 units a year at an average cost of £10. Firm B makes 300 000 units at an average cost of £8. If they merged they would make 400 000 units at an average cost of £7.50.\n\nHow much would the merger save each year?',
          400000, [600000, 200000, 1000000, 150000], P0,
          'Separately the costs are 100 000 × 10 + 300 000 × 8 = £3.4 million. Together they are 400 000 × 7.50 = £3.0 million, which saves £400 000. The simple average of £10 and £8 is £9, but most of the units were already made at £8.')
    T.num('Costs', (1930, 'from average product to marginal product and then to marginal cost'), 'Spec 4.1.4.3 (returns and costs)',
          'Four workers in a bakery make 20 loaves an hour each on average. When a fifth worker is added, the average falls to 19 loaves. Each worker is paid £12 an hour, and flour and other materials cost £0.50 a loaf.\n\nWhat is the marginal cost of a loaf when the fifth worker is added?',
          F(130, 100), [F(113, 100), F(80, 100), F(110, 100), F(63, 100), F(140, 100), F(170, 100)], P2,
          'Output goes from 4 × 20 = 80 to 5 × 19 = 95 loaves, so the fifth worker adds 15. Their pay is 12 ÷ 15 = £0.80 for each extra loaf, and materials make it £1.30. Using the average of 19 loaves gives £1.13. When marginal product falls, marginal cost rises.')

    T = Topic(B, 'Income and wealth distribution', 'siw')
    T.num('Lorenz curve and Gini coefficient', (1940, 'the Gini coefficient from the areas under a simple Lorenz curve'), 'Spec 4.1.7.1 (Gini coefficient)',
          'In a country the poorer half of households share 20% of all income equally, and the richer half share the other 80% equally. The Lorenz curve is therefore two straight lines.\n\nWhat is the Gini coefficient?',
          F(30, 100), ['0.20', '0.60', '0.80', '0.35'], lambda v: fmt(v, 2),
          'The area under the Lorenz curve is ½ × 0.5 × 0.2 + ½ × 0.5 × (0.2 + 1) = 0.05 + 0.30 = 0.35. The area under the line of equality is 0.50, so the gap is 0.15, and 0.15 ÷ 0.50 = 0.30. The Gini coefficient is the gap as a share of the whole triangle and not the gap itself.')
    T.num('Poverty', (1930, 'a family that is better off but falls into relative poverty'), 'Spec 4.1.7.2 (relative poverty)',
          'The poverty line is 60% of median income. The median income is £24 000, and a family has £14 600. Over some years, in real terms, the median rises by 10% and the family\'s income by 5%.\n\nWhere is the family at the end?',
          -510, [200, 930, -1240, 490], lambda v: '£%s %s the poverty line' % (num(abs(v)), 'above' if v > 0 else 'below'),
          'The first poverty line is £14 400, so the family is £200 above it. At the end the line is 0.6 × 26 400 = £15 840 and the family has 14 600 × 1.05 = £15 330, which is £510 below. The family can buy more than before, but it is now in relative poverty.')
    T.num('Redistribution policies', (1910, 'a small tax on wealth as a share of the income from that wealth'), 'Spec 4.1.7.3 (wealth tax, numbers)',
          'A government puts a yearly tax of 2% on the part of each person\'s wealth that is above £1 million. A person has wealth of £4 million, which earns 5% a year.\n\nWhat share of the yearly income from this wealth does the tax take?',
          30, ['1.5', '2.0', '40.0', '25.0', '35.0'], U1,
          'The tax is 2% of £3 million = £60 000. The wealth earns 5% of £4 million = £200 000, and 60 000 ÷ 200 000 = 30%. A wealth tax with a low rate can be a large tax on the income from wealth, which is why it may reduce saving or lead rich people to move abroad.')
