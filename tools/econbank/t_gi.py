"""Government intervention (spec 4.1.8.7 to 4.1.8.10). Detailed competition law is not required.

Real shapes: Nov 2021 P3 MCQ 9 and 18, 2023 P3 MCQ 24, 2025 P3 MCQ 6, 14, 27 and 28, and the Paper 1 items on air pollution
(2018), railways (2019), government failure (2022), electric cars and privatisation (2023), housing and public ownership (2024).
The February mock bank already has the soft drinks levy, ticket resale caps, road charging and rent controls, so those contexts
are not repeated."""
from topic import *

TX, PC, RG, CP, OW, GF = ('Indirect taxes and subsidies', 'Price controls', 'Regulation, permits and state provision', 'Competition policy', 'Public ownership and privatisation', 'Government failure')
gbp0 = lambda v: money(v, 0)
gbp2 = lambda v: money(v, 2)
plain = lambda v: num(v)
def line(a, b, x0, x1): return [(x0, a + b * x0), (x1, a + b * x1)]
DD = line(100, -1, 10, 90); SS = line(0, 1, 10, 88)

def register(B):
    T = Topic(B, 'Government intervention', 'gi')

    # =============================== TAXES AND SUBSIDIES ===============================
    f = sketch([(DD, 'D'), (SS, 'S1'), (line(20, 1, 6, 74), 'S2')], 'Quantity (thousands a week)', 'Price (£)', 'A specific tax shifts supply from S1 to S2', guides=[(50, 50, '250', '15'), (40, 60, '200', '18'), (40, 40, None, '12')])
    T.num(TX, (1650, 'Nov 2021 P3 Q18 twin: tax per unit × the new quantity'), 'Nov 2021 P3 MCQ 18', 'Figure 1 shows the effect of a specific tax on a product.\n\nHow much tax revenue does the government receive each week?', 1200, [750, 600, 1500, 3600], lambda v: '£%s thousand' % num(v),
          'The tax is the vertical distance between S1 and S2 at the new quantity: £18 − £12 = £6. Revenue = £6 × 200 thousand = £1 200 thousand. Using the old quantity gives £1 500 thousand, and using only the rise in price (£3) gives £600 thousand.', f)
    f = sketch([(DD, 'D'), (SS, 'S1'), (line(-20, 1, 26, 94), 'S2')], 'Quantity (thousands a year)', 'Price (£)', 'A subsidy shifts supply from S1 to S2', guides=[(50, 50, '50', '20'), (60, 40, '60', '16'), (60, 60, None, '24')])
    T.num(TX, (1700, 'cost of a subsidy: same skill as Nov 2021 P3 Q18 but the subsidy per unit must be read from the producer\'s price'), 'Nov 2021 P3 MCQ 18 (shape)', 'Figure 1 shows the effect of a subsidy to the producers of a product.\n\nWhat is the yearly cost of the subsidy to the government?', 480, [400, 240, 960, 1440], lambda v: '£%s thousand' % num(v),
          'After the subsidy consumers pay £16 and producers receive £24, so the subsidy is £8 a unit. It is paid on all 60 thousand units: £480 thousand. The price to consumers has fallen by only £4, because producers keep part of the subsidy.', f)
    T.num(TX, (1660, 'who gains from a subsidy, from numbers'), 'Nov 2021 P3 MCQ 18 (shape)', 'A subsidy of £50 is paid to the makers of each bicycle. The price paid by consumers falls from £400 to £370.\n\nWhat percentage of the subsidy goes to consumers?', 60, [40, F(75, 10), 30, F(125, 10)], lambda v: fmt(v, 0 if v == int(v) else 1) + '%',
          'Consumers pay £30 less, out of a subsidy of £50: 30 ÷ 50 × 100 = 60%. Producers keep the other £20 as a higher price per unit. The share going to consumers is larger when demand is less elastic than supply.')
    T.mc(TX, (1570, 'specific against ad valorem: definition'), 'Nov 2021 P3 MCQ 18 (shape)', 'A tax of 20% is charged on the price of a product. This is an example of', 'an ad valorem tax',
         ['a direct tax', 'a progressive tax', 'a specific tax', 'a tradable permit'],
         'Ad valorem means according to value: the tax is a percentage of the price, like VAT. A specific tax is a fixed amount for each unit, like the duty on a litre of petrol. Both are indirect taxes, paid to the government by the seller.')
    T.mc(TX, (1620, 'tax on an inelastic product raises revenue but changes behaviour little'), 'Nov 2020 P1 Q14 (MCQ shape)', 'A government puts a large tax on a product whose demand is very price inelastic. Compared with a product whose demand is elastic, the tax will', 'raise more revenue but reduce consumption by less',
         ['raise less revenue and reduce consumption by less', 'raise less revenue but reduce consumption by more', 'raise more revenue and reduce consumption by more', 'fall mostly on producers and not on consumers'],
         'Consumers keep buying when demand is inelastic, so the tax is paid on many units and most of it is passed on in the price. That is good for revenue but poor for changing behaviour, which is why taxes on addictive goods are often combined with other policies.')
    T.mc(TX, (1650, '2025 P3 Q6 twin'), 'AQA 2025 P3 MCQ 06', 'Repairing household goods causes less waste than replacing them. The government removes VAT from repairs. Which one of the following is the most likely result?', 'Resources move from making new goods to repairing old ones',
         ['Fewer people work in repair shops', 'The external cost of each new good falls to zero', 'The price of repairs rises towards marginal social cost', 'The private cost of buying a new good falls'],
         'Without VAT repairs are cheaper compared with new goods, so more are bought and fewer goods replaced. Workers and other resources follow demand. Changing relative prices changes the pattern of economic activity, although each new good still causes the same external cost.')
    T.mc(TX, (1690, 'what the tax should equal: the word "optimum" is the trap'), 'AQA 2018 P1 Q10 (MCQ shape)', 'To correct a negative externality in production exactly, a tax on each unit should be equal to', 'the marginal external cost at the socially optimum output',
         ['the marginal external cost at the free market output', 'the marginal private cost at the free market output', 'the marginal social cost at the socially optimum output', 'the total external cost at the free market output'],
         'The tax should raise private cost to social cost at the output society wants, so it equals the external cost of the last unit at that output. If external cost per unit rises with output, measuring it at the larger free market output would make the tax too high.')
    f = sketch([(line(90, -1, 0, 90), 'D', -36, -42), ([(0, 40), (92, 40)], 'S')], 'Bus journeys', 'Price', 'Demand for bus journeys with supply at a constant price', guides=[(50, 40, 'Q1', 'P')], pts=[(0, 90, 'A', 6, -2), (50, 40, 'E', 6, -6), (90, 0, 'F', 4, -8)])
    T.mc(TX, (1740, 'Nov 2021 P3 Q9 twin: the gain is a trapezium, a documented surplus weakness'), 'Nov 2021 P3 MCQ 09', 'In Figure 1 bus passengers pay a fare of P. The city council then pays the bus firms so that travel is free.\n\nWhich area shows the increase in consumer surplus?', 'OPEF',
         ['APE', 'OAF', 'OPEQ1', 'Q1EF'],
         'At fare P consumer surplus is APE. When travel is free it is the whole area under the demand curve, OAF. The gain is the difference, OPEF: people who already travelled save the fare (OPEQ1) and new passengers gain Q1EF.', f)
    # A*: MEC rises with output. MPB 100-Q, MPC 20+Q, MEC Q/2
    T.num(TX, (1960, 'external cost rises with output, so the tax must be measured at the optimum and not at the market output: two steps most will merge'), 'AQA 2018 P1 Q10 (MCQ shape)',
          'For a product, marginal private benefit is 100 − Q and marginal private cost is 20 + Q, where Q is thousands of units a week and values are in £. The marginal external cost of the Qth thousand units is ½Q.\n\nWhat tax per unit would bring output to the social optimum?',
          16, [20, 32, 40, 8], gbp0,
          'Social optimum: 100 − Q = 20 + Q + ½Q, so 80 = 2.5Q and Q = 32. The external cost there is ½ × 32 = £16, which is the tax needed. Check: with the tax, 100 − Q = 36 + Q gives Q = 32. At the free market output of 40 the external cost is £20, but a £20 tax would cut output to 30, below the optimum.')
    T.num(TX, (1920, 'a target quantity turned into a subsidy and then a budget cost; the obvious route uses the old price or the old quantity'), 'Nov 2021 P3 MCQ 18 (shape)',
          'Demand for home insulation is Q = 80 − P and supply is Q = P − 20, where P is the price (£ hundred) and Q is thousands of homes a year. The government wants 40 thousand homes a year to be insulated and will pay firms a subsidy for each home.\n\nWhat will the subsidy cost in total each year?',
          80, [60, 40, 160, 240], lambda v: '£%s million' % num(v),
          'For people to buy 40 thousand the price must be £40 hundred (80 − 40). For firms to supply 40 thousand they must receive £60 hundred (40 + 20). The subsidy is the gap, £2 000 a home, paid on all 40 thousand homes: £80 million. Counting only the 10 thousand extra homes, or the old 30 thousand, understates the cost.')

    # =============================== PRICE CONTROLS ===============================
    f = sketch([(DD, 'D'), (SS, 'S'), ([(0, 34), (92, 34)], 'Pmax', 4, 4, True)], 'Quantity', 'Price', 'A maximum price below the equilibrium price', guides=[(34, 34, 'Q1', None), (50, 50, 'Q2', 'Pe'), (66, 34, 'Q3', None)])
    T.mc(PC, (1610, '2025 P3 Q14 family; shortages on diagrams are often missed on Paper 1 (2024 Q4, 2025 Q4)'), 'AQA 2025 P3 MCQ 14 (shape)', 'Figure 1 shows a market in which the government sets a maximum price of Pmax.\n\nHow much is bought and sold, and what is the shortage?', 'OQ1 is sold and the shortage is Q1Q3',
         ['OQ1 is sold and the shortage is Q1Q2', 'OQ2 is sold and there is no shortage', 'OQ3 is sold and the shortage is Q1Q3', 'OQ3 is sold and the shortage is Q2Q3'],
         'At Pmax firms supply only OQ1, so that is all that can be bought. Consumers want OQ3. The shortage, or excess demand, is Q1Q3. More people want the good, but fewer get it than before.', f)
    f = sketch([(DD, 'D'), (SS, 'S'), ([(0, 65), (92, 65)], 'Pmin', 4, 4, True)], 'Quantity (thousand tonnes)', 'Price (£ per tonne)', 'A minimum price above the equilibrium price', guides=[(35, 65, '35', '130'), (50, 50, '50', '100'), (65, 65, '65', None)])
    T.num(PC, (1680, 'government buys the surplus at the minimum price: which quantity and which price'), 'AQA 2025 P3 MCQ 14 (shape)', 'Figure 1 shows a minimum price of £130 a tonne for a crop. The government buys any crop that farmers cannot sell at that price.\n\nHow much does the government spend?', 3900, [1500, 1950, 8450, 4550], lambda v: '£%s thousand' % num(v),
          'At £130 farmers supply 65 thousand tonnes and consumers buy 35 thousand. The government buys the surplus of 30 thousand at the minimum price: 30 thousand × £130 = £3 900 thousand. Consumers pay the other £4 550 thousand that farmers receive.', f)
    T.mc(PC, (1590, 'control that does not bind'), 'AQA 2025 P3 MCQ 14 (shape)', 'The equilibrium price of a train ticket is £40. The government sets a maximum price of £50. What is the most likely result?', 'No change in the price or the quantity sold',
         ['A fall in the price to below £40', 'A rise in the price to £50', 'A shortage of tickets', 'A surplus of tickets'],
         'A maximum price stops the price from rising above £50, but the market price is already lower. It has an effect only if it is set below the equilibrium. A minimum price has an effect only if it is above it.')
    T.mc(PC, (1600, 'consequence of a maximum price'), 'AQA 2024 P1 Q04 (MCQ shape)', 'Which one of the following is most likely to appear when a maximum price is set well below the equilibrium price?', 'An illegal market at a higher price',
         ['A fall in the quantity demanded', 'A fall in the time spent queuing', 'A government-owned stock of unsold goods', 'An increase in the number of sellers'],
         'Some consumers who cannot buy at the low legal price would pay more, so sellers have a reason to trade illegally. Queues get longer, sellers leave, and there are no unsold goods: those go with a minimum price.')
    T.mc(PC, (1640, 'minimum price for alcohol: who keeps the extra money'), 'AQA 2024 P1 Q10 (MCQ shape)', 'Scotland has a legal minimum price for each unit of alcohol. Compared with a tax that raised prices by the same amount, a minimum price', 'gives the extra revenue to sellers and not to the government',
         ['gives the extra revenue to the government and not to sellers', 'has a bigger effect on expensive wines and whiskies', 'has no effect on the quantity of alcohol bought', 'raises the price of all drinks by the same percentage'],
         'With a minimum price shops charge more and keep the difference; with a tax the Treasury takes it. The minimum price only affects drinks that were sold for less than the minimum, so cheap strong drinks rise in price and expensive ones do not.')
    # A*: change in consumer surplus
    T.num(PC, (1970, 'change in consumer surplus under a price cap: a gain on units still sold and a loss on units no longer sold; surplus was poorly understood in two sittings'), 'AQA 2024 P1 Q11 (MCQ shape)',
          'In a market, demand is Q = 100 − P and supply is Q = P − 20, where P is in £ and Q is thousands a week. The government sets a maximum price of £50, and the good goes to the consumers who value it most.\n\nWhat is the change in weekly consumer surplus?',
          250, [300, 450, 400, -50], lambda v: ('+' if v > 0 else '−') + '£%s thousand' % num(abs(v)),
          'Without the control, P = £60 and Q = 40. At £50 firms supply only 30. Consumers who still buy save £10 on each of 30 thousand units: +£300 thousand. The 10 thousand units no longer sold were worth up to £10 more than their price of £60: ½ × 10 × £10 = £50 thousand lost. The net change is +£250 thousand. It would be smaller if people who value the good less got some of it.')
    T.num(PC, (1720, 'linear price floor: only the smaller of demand and supply is traded'), 'AQA 2025 P3 MCQ 14 (shape)', 'In a market, demand is Q = 90 − 2P and supply is Q = P, where P is in £ and Q is thousands a week. The government sets a minimum price of £36 and does not buy any surplus.\n\nBy how much does the quantity sold fall?', 12, [6, 18, 36, 30], lambda v: num(v) + ' thousand',
          'Equilibrium: 90 − 2P = P gives P = £30 and Q = 30. At £36 consumers buy only 90 − 72 = 18 thousand, although firms would like to sell 36. Sales fall from 30 to 18: 12 thousand. The surplus is 18 thousand.')

    # =============================== REGULATION, PERMITS, STATE PROVISION ===============================
    T.mc(RG, (1640, '2025 P3 Q28 twin'), 'AQA 2025 P3 MCQ 28', 'A government runs a market in pollution permits. It announces that the number of permits will be cut by 5% every year. What is the most likely result?', 'The price of permits rises and cleaner technology becomes more worthwhile',
         ['Firms that can cut pollution cheaply buy more permits', 'The price of permits falls because fewer are needed', 'The price of permits rises and total pollution increases', 'The total amount of pollution is decided by the price of permits'],
         'Supply of permits falls, so the price rises. Every tonne of pollution now costs more, so more firms gain by investing in cleaner methods. The government fixes the total; the market fixes the price and who does the cutting.')
    T.mc(RG, (1650, 'who buys and sells permits: compares two numbers for each firm'), 'AQA 2025 P3 MCQ 28 (shape)', 'The table shows the cost to three firms of cutting carbon emissions by one more tonne. The price of a permit to emit one tonne is £60.\n\n%s\n\nWhich of the firms will gain by cutting emissions and selling permits?' % tab(['Firm', 'X', 'Y', 'Z'], ['Cost (£)', 35, 58, 90]), 'X and Y only',
         ['X only', 'X, Y and Z', 'Y and Z only', 'Z only'],
         'A firm gains by cutting a tonne if that costs less than the £60 it can get for the permit: X (£35) and Y (£58). Firm Z would spend £90, so it is cheaper to buy a permit. Pollution is cut where it costs least.')
    T.num(RG, (1950, 'saving from trading against equal cuts: each firm\'s limit has to be used, then two totals compared'), 'AQA 2025 P3 MCQ 28 (shape)',
          'Three firms each emit 40 tonnes of a gas a day. The government wants the total cut by 30 tonnes. The table shows the cost of cutting each tonne and the most that each firm is able to cut.\n\n%s\n\nHow much cheaper would it be to meet the target with tradable permits than with a rule that every firm must cut 10 tonnes?'
          % tab(['Firm', 'X', 'Y', 'Z'], ['£ a tonne', 10, 30, 50], ['Most (tonnes)', 20, 25, 30]),
          400, [900, 500, 600, 200], lambda v: gbp0(v) + ' a day',
          'Equal cuts: 10 × (£10 + £30 + £50) = £900. With permits the cheapest cuts happen first: X cuts 20 tonnes for £200 and Y cuts 10 for £300, a total of £500, and Z buys permits. The saving is £400. The environment gets the same result, 30 tonnes less, at a lower cost.')
    T.mc(RG, (1610, 'regulation against tax: certainty of the outcome'), 'AQA 2018 P1 Q10 (MCQ shape)', 'A chemical is so toxic that even small amounts in drinking water cause deaths. Why may a ban be better than a tax on its use?', 'The outcome of a ban is more certain',
         ['A ban gives firms that can pay the choice of using it', 'A ban needs no inspection or penalties', 'A ban raises more revenue for the government', 'A tax would reduce its use to exactly zero'],
         'A tax leaves firms free to pay and pollute, and nobody knows in advance how many will. When any use is unacceptable a ban gives a clear limit. It does still need inspectors and penalties to work.')
    T.mc(RG, (1620, 'property rights as a policy, 2022 P3 Q7 family'), 'AQA 2022 P3 MCQ 07 (shape)', 'A government gives a village the legal right to its forest, which outsiders had been cutting down for nothing. Why may this protect the forest?', 'The village can charge for the trees or refuse access',
         ['Outsiders no longer want any timber', 'The forest becomes non-excludable', 'The government has to pay for new trees', 'Timber becomes a public good'],
         'With clear property rights the forest is excludable: an owner loses if it is destroyed, so has a reason to look after it and can make users pay. The right must be enforceable, for example through the courts, to have an effect.')
    T.mc(RG, (1580, 'why the state provides public goods'), 'Spec 4.1.8.9 (MCQ shape)', 'Which one of the following is the strongest economic case for the government to provide a service itself, paid for by taxation?', 'Private firms cannot make those who benefit pay for it',
         ['Consumers would prefer to pay less for it', 'Private firms make a profit from it', 'The demand for it is price elastic', 'The service has many close substitutes'],
         'If people cannot be excluded they free-ride, so there is no profit to be made and no market: a public good such as flood defences or street lighting. Taxation makes everyone contribute. A profitable service with many substitutes is one that a market can supply.')
    T.mc(RG, (1630, 'state provision of a merit good at zero price: a side effect'), 'AQA 2022 P1 Q10 (MCQ shape)', 'A government makes dental treatment free for everyone but does not train any more dentists. What is the most likely result?', 'Waiting lists grow, as treatment is rationed by queues',
         ['Dentists treat more patients because the price has fallen', 'Everyone who wants treatment receives it at once', 'The demand curve for treatment shifts to the left', 'The opportunity cost of treatment falls to zero'],
         'At a price of zero the quantity demanded rises, but the number of dentists is fixed, so there is excess demand. If price does not ration treatment, something else must: waiting time. The resources used still have an opportunity cost, which taxpayers bear.')
    T.mc(RG, (1600, 'policy for an information failure'), 'AQA 2024 P1 Q10 (MCQ shape)', 'Which policy deals most directly with asymmetric information in the market for food?', 'Requiring a label that shows salt, sugar and fat',
         ['A maximum price for fruit and vegetables', 'A subsidy to farmers who grow vegetables', 'A tax on imported food', 'Allowing supermarkets to merge'],
         'The producer knows what is in the food and the shopper does not. A label closes that gap. Taxes, subsidies and price controls change the price but leave the shopper no better informed.')

    # =============================== COMPETITION POLICY ===============================
    T.mc(CP, (1560, 'purpose of competition policy'), 'AQA 2025 P3 MCQ 27 (shape)', 'The main aim of competition policy is to', 'stop firms from using market power against the interests of consumers',
         ['help domestic firms to grow by merging', 'keep the price of every product as low as possible', 'make sure that every firm earns a profit', 'replace private firms with publicly owned ones'],
         'Competition policy looks at monopolies, mergers and agreements between firms, and acts where they raise prices, cut quality or restrict choice. Large firms are not banned: they may have lower costs or invest more.')
    T.mc(CP, (1610, '2025 P3 Q27 twin'), 'AQA 2025 P3 MCQ 27', 'Which one of the following is most likely to lead the Competition and Markets Authority to investigate an industry?', 'Four firms have most of the market and prices are rising faster than costs',
         ['Many small firms are leaving because demand has fallen', 'New firms are entering and prices are falling', 'Profits are low because imports have become cheaper', 'Spending on research and development is rising'],
         'A concentrated market with prices rising faster than costs suggests that firms may be using market power or colluding. Entry, falling prices and strong import competition are signs that competition is working.')
    T.mc(CP, (1600, 'which merger raises most concern'), 'AQA 2022 P1 Q08 (MCQ shape)', 'Which one of the following mergers is most likely to be stopped by a competition authority?', 'The two largest cinema chains in the same country',
         ['A brewery and a chain of hotels abroad', 'A car maker and a firm that insures cars', 'Two small bakeries in towns 200 miles apart', 'Two small firms that supply a market with 50 others'],
         'A horizontal merger between the two largest rivals removes the main competition that each faces, so prices are likely to rise. The others join firms that do not compete with each other or that have many rivals left.')
    T.mc(CP, (1650, 'benefit that may justify a merger'), 'AQA 2022 P1 Q08 (MCQ shape)', 'Two firms ask to be allowed to merge although this would raise concentration. Which argument is most likely to persuade the competition authority?', 'Lower average costs would lead to lower prices',
         ['Higher profits would allow bigger dividends', 'It would be harder for new firms to enter', 'The firms would no longer need to advertise against each other', 'The merged firm would be able to choose its own price'],
         'An authority weighs less competition against benefits to consumers. Economies of scale matter only if they are large, need the merger, and are passed on. The other answers are gains to the firm that come from having less competition.')
    T.mc(CP, (1640, 'secret agreement: the most serious breach'), 'Spec 4.1.8.7 (MCQ shape)', 'Three road-building firms secretly agree which of them will put in the lowest bid for each council contract. The most likely effect is that', 'councils pay more than they would in a competitive market',
         ['each firm\'s output of roads rises', 'councils gain from the firms\' economies of scale', 'the firms\' costs per mile of road fall', 'more firms bid for each contract'],
         'This is collusion, a cartel that rigs bids. The council thinks that firms are competing, but the "lowest" bid is above the competitive price. Cartels are illegal in the UK: firms can be fined and the people involved banned as directors.')
    T.num(CP, (1700, 'a fine as a share of turnover against the gain: expected value idea kept simple'), 'AQA 2022 P1 Q05 (MCQ shape)', 'A cartel of four firms raised the price of a chemical from £250 to £290 a tonne for three years. The firms sold 120 000 tonnes a year in total at the higher price.\n\nHow much extra did customers pay over the three years because of the cartel?', F(144, 10), [F(48, 10), F(1044, 10), 90, 36], lambda v: '£%s million' % fmt(v, 0 if v == int(v) else 1),
          'The overcharge is £40 on each tonne. Over three years 360 000 tonnes were sold: £40 × 360 000 = £14.4 million. For one year it is £4.8 million. Total spending, £104.4 million, includes the £250 that customers would have paid anyway. Customers also lost out on tonnes they no longer bought.')
    # A*: merger, cost saving, price. competitive 40 -> MC 20, D: P = 100 - Q
    T.num(CP, (1980, 'merger trade-off: competitive price, then a monopoly price at a lower cost through MR = MC; most will pass on the whole cost saving'), 'AQA 2022 P1 Q08 (MCQ shape)',
          'In a market, demand is P = 100 − Q, where P is in £ and Q is thousands of units. Many firms compete, so the price is equal to their constant marginal cost of £40. The firms ask to merge into one, which would cut marginal cost to £20 and maximise profit. There are no fixed costs.\n\nWhat would happen to the price?',
          20, [-20, 0, 30, 40], lambda v: 'It would %s' % ('not change' if v == 0 else ('rise' if v > 0 else 'fall') + ' by £%s' % num(abs(v))),
          'Marginal revenue is 100 − 2Q. Set equal to £20 it gives Q = 40 and P = £60, up £20 from £40. Costs have halved, yet consumers pay more, because the firm no longer has rivals to force it to pass the saving on. Profit is £40 × 40 thousand = £1.6 million. Society gains from lower costs but loses from lower output, so the authority has to weigh the two.')

    # =============================== PUBLIC OWNERSHIP ===============================
    T.mc(OW, (1560, 'definition'), 'AQA 2023 P1 Q14 (MCQ shape)', 'Privatisation is', 'the transfer of assets from public to private ownership', ['the removal of rules that limit competition', 'the purchase of a private firm by the government', 'the sale of goods by a private firm to the public', 'the setting of price limits for private firms'],
         'Privatisation sells state-owned firms or assets to private owners. Removing rules is deregulation, which can happen without a change of owner, and buying a private firm is nationalisation.')
    T.mc(OW, (1590, 'deregulation told from privatisation; the 2023 report says the two are assumed to go together'), 'AQA 2023 P1 Q14 (MCQ shape)', 'A city stops limiting the number of taxi licences, so that anyone who passes a safety check can drive a taxi. This is an example of', 'deregulation',
         ['nationalisation', 'privatisation', 'regulatory capture', 'state provision'],
         'The rule that kept new firms out has been removed. Taxi firms were already private, so nothing has been privatised. Deregulation aims to increase competition by lowering barriers to entry.')
    T.mc(OW, (1640, 'natural monopoly argument for public ownership'), 'AQA 2019 P1 Q08 (MCQ shape)', 'Which one of the following is the strongest argument for the public ownership of a water supply network?', 'It is a natural monopoly, so competition would waste resources',
         ['It would have an incentive to maximise profit', 'Its managers would face the threat of takeover', 'New firms could easily build a second network', 'Water has many close substitutes'],
         'Fixed costs are so high that one network has the lowest average cost: two sets of pipes would be wasteful. A single private owner could charge a high price for something with no substitute, so the state may own it, or regulate it instead.')
    T.mc(OW, (1620, 'argument for privatisation; documented trap that it creates competition automatically'), 'AQA 2023 P1 Q14 (MCQ shape)', 'A government sells a state-owned monopoly to private shareholders but allows no other firm to enter. Which one of the following is most likely?', 'Costs fall as managers try to raise profit, but the price may not',
         ['Costs rise because shareholders do not mind losses', 'The firm sets price equal to marginal cost', 'The market becomes more competitive', 'The price falls because the firm has new owners'],
         'Shareholders want profit, so managers have a reason to cut waste. But a private monopoly keeps its market power, so there is little to make it pass savings on. Privatisation changes who owns a firm; competition comes from allowing rivals to enter.')
    T.mc(OW, (1630, '2023 P3 Q24 twin'), 'AQA 2023 P3 MCQ 24', 'Senior staff at an energy regulator often leave for well-paid jobs at the firms they used to regulate, and its decisions come to favour those firms. This is an example of', 'regulatory capture',
         ['a conflict between equity and efficiency', 'a natural monopoly', 'deregulation', 'the principle of diminishing returns'],
         'Regulatory capture happens when the body that should protect the public comes to act in the interests of the firms it watches. It relies on them for information, and its staff may want to work for them. It is a cause of government failure.')
    T.num(OW, (1680, 'price cap with inflation minus an efficiency factor'), 'Spec 4.1.8.8 (MCQ shape)', 'A regulator lets a water firm raise its prices each year by the rate of inflation minus 2 percentage points. The average bill is £450 and inflation is 5%.\n\nWhat is the highest average bill that the firm may charge next year?', F(46350, 100), [F(47250, 100), 441, F(48150, 100), 453], gbp2,
          'The allowed rise is 5% − 2% = 3%: £450 × 1.03 = £463.50. In real terms bills fall by about 2%. The firm keeps any extra saving if it cuts its costs by more than this, which gives it a reason to become more efficient.')
    rev, cst = F(500), F(420); r1, c1 = rev * F(101, 100), cst * F(95, 100)
    T.num(OW, (1930, 'cap applied to revenue and cost cut applied to costs: percentage change in the small gap between two large numbers'), 'Spec 4.1.8.8 (MCQ shape)',
          'A privatised network has revenue of £500 million and costs of £420 million. Its regulator limits price rises to inflation minus 3 percentage points, and inflation is 4%. The firm sells the same quantity as before, raises its price as far as it can, and cuts its total costs by 5%.\n\nWhat is the percentage change in its profit?',
          pct(rev - cst, r1 - c1), [6, 1, pct(rev - cst, rev * F(101, 100) - cst * F(99, 100)), pct(rev - cst, rev * F(104, 100) - c1)], lambda v: fmt(v, 1, True) + '%',
          'The price may rise by 1%, so revenue becomes £505 million. Costs fall to £399 million. Profit rises from £80 million to £106 million: 26 ÷ 80 × 100 = +32.5%. Small percentage changes in large totals make a big change in the gap between them, which is why price caps give strong incentives to cut costs, and why customers may feel that caps are too generous.')

    # =============================== GOVERNMENT FAILURE ===============================
    T.mc(GF, (1570, 'definition'), 'AQA 2022 P1 Q12 (MCQ shape)', 'Government failure happens when', 'intervention leads to a worse allocation of resources',
         ['a government loses an election', 'government spending is greater than tax revenue', 'the free market produces too little of a good', 'the government does not intervene in a market'],
         'Government failure means that intervention meant to correct a market failure leaves resources worse allocated than before. A budget deficit is not a failure in this sense, and under-production by the free market is market failure.')
    for ex, ans, r_, why in [
            ('A government pays people for every rat\'s tail they hand in. Some people start to breed rats.', 'unintended consequences', 1590, 'The policy changed incentives in a way that its designers did not expect, and the number of rats rose. People respond to the reward itself, not to its purpose.'),
            ('A government subsidises coal to protect miners\' jobs and, in the same year, taxes carbon emissions to protect the climate.', 'conflicting policy objectives', 1600, 'Each policy has a sensible aim, but one encourages coal and the other discourages it. Money is spent on both and they partly cancel out.'),
            ('A government sets a tax on noise from factories, but it has no way to measure how much harm the noise does.', 'inadequate information', 1610, 'Without knowing the size of the external cost the government can only guess at the tax. If it guesses badly, output may be further from the social optimum than before.')]:
        T.mc(GF, (r_, 'causes of government failure from an example; 2022 P1 Q12 says causes must be central'), 'AQA 2022 P1 Q12 (MCQ shape)', ex + '\n\nWhich cause of government failure does this best illustrate?', 'The problem of %s' % ans,
             ['The problem of %s' % x for x in ('administrative costs', 'conflicting policy objectives', 'inadequate information', 'unintended consequences') if x != ans], why)
    T.mc(GF, (1640, 'compares cost and benefit of a scheme'), 'AQA 2022 P1 Q12 (MCQ shape)', 'A grant scheme for small firms brings benefits to society of £30 million. Paying out the grants uses staff and computers that cost £34 million. This is best described as', 'government failure, because administration costs more than the benefits',
         ['government failure, because small firms should never be helped', 'market failure, because the grants change behaviour', 'market failure, because firms free-ride on the scheme', 'productive efficiency, because the benefits are positive'],
         'The resources used to run the scheme have an opportunity cost of £34 million, more than the £30 million gained. Society would be better off without it, even if the aim was good and the firms were pleased.')
    T.mc(GF, (1660, 'tax with an evasion effect; side effects in a second market'), 'AQA 2022 P1 Q12 (MCQ shape)', 'A tax on waste taken to official tips is doubled. The amount of waste at official tips falls by a third. Why may this not show that the policy has worked?', 'More waste may be dumped illegally',
         ['Firms may have found ways to recycle more', 'Tax revenue may have risen', 'The price of using tips has risen', 'The social cost of waste is above its private cost'],
         'The aim is less waste, not less waste in one place. If the tax gives people a reason to dump waste in the countryside, the external cost could be higher than before. More recycling would be a sign of success.')
    # A*: tax set too high
    T.num(GF, (1990, 'compares two welfare losses: the original one and the one caused by a tax set too high; needs both triangles'), 'AQA 2022 P1 Q12 (MCQ shape)',
          'For a product, marginal private benefit is 100 − Q and marginal private cost is 20 + Q, where Q is thousands of units a week and values are in £. Each unit causes external costs of £10. The government overestimates the harm and sets a tax of £30 a unit.\n\nCompared with no intervention, the weekly loss of welfare is',
          75, [-25, 100, 25, 0], lambda v: 'unchanged' if v == 0 else '£%s thousand %s' % (num(abs(v)), 'larger' if v > 0 else 'smaller'),
          'Free market: Q = 40. Social optimum: 100 − Q = 30 + Q, so Q = 35. Loss without the tax: ½ × 5 × £10 = £25 thousand. With the tax 100 − Q = 50 + Q, so Q = 25. There, benefit is £75 and social cost £55, a gap of £20, so the loss is ½ × 10 × £20 = £100 thousand. The loss is £75 thousand larger: government failure, although the product really did cause an external cost.')

    # =============================== EXTRACT A PAIRS ===============================
    yL = ['2015–16', '2018–19', '2021–22', '2024–25']
    rL = [F(919), F(683), F(667), F(486)]; tL = [F(8260, 100), F(8895, 100), F(9670, 100), F(10370, 100)]
    f = chart('Revenue from the UK tax on waste sent to landfill, years to March (£ million)', yL, [('Revenue', rL)], '£ million', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(4)], source='Source: HM Revenue and Customs')
    T.pair(GF, (1700, '01 quantity in two years from revenue and a tax per unit, then a change: units; 02 unintended consequence explained from data'), 'AQA 2022 P1 Q01–Q02 (shape)', 'The price of dumping',
           [table('Table 1: Tax on waste sent to landfill in the UK, standard rate (£ per tonne)', ['Year', '2015–16', '2018–19', '2021–22', '2024–25'], [['Tax', '82.60', '88.95', '96.70', '103.70']], source='Source: HM Revenue and Customs. The tax is paid on each tonne sent to landfill'),
            table('Table 2: Fly-tipping in England (million cases dealt with by councils)', ['Year', '2023–24', '2024–25'], [['Cases', '1.15', '1.26']], source='Source: Department for Environment, Food and Rural Affairs. Fly-tipping: dumping waste illegally')], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate the change in the quantity of waste sent to landfill between 2015–16 and 2024–25. Assume that all of it paid the standard rate. Give your answer in million tonnes to one decimal place.',
           calc2('−%s million tonnes (a fall of %s million tonnes)' % ((fmt(safe(rL[0] / tL[0] - rL[3] / tL[3], 1), 1),) * 2), 'quantity = revenue ÷ tax per tonne: 919 ÷ 82.60 = %sm; 486 ÷ 103.70 = %sm; the difference is %sm' % (fmt(rL[0] / tL[0], 2), fmt(rL[3] / tL[3], 2), fmt(rL[0] / tL[0] - rL[3] / tL[3], 2)), 'the right method with one slip in rounding or units; OR both quantities right without the change'),
           'Explain how the data in Extract A (Table 1, Table 2 and Figure 1) show that the tax on waste may have led to government failure.',
           ['Government failure: intervention leaves resources worse allocated; here through an unintended consequence',
            'Table 1: the tax rose from £82.60 to £103.70 a tonne. The aim was to make firms count the external cost of waste and send less of it to landfill',
            'Figure 1: revenue fell from £919 million to £486 million although the tax was higher, so much less waste was taken to landfill, which looks like success',
            'But councils dealt with 1.26 million cases of fly-tipping in 2024–25, up from 1.15 million a year before: the tax gives some people a reason to dump waste illegally',
            'Illegal dumping has higher external costs (polluted land, clean-up paid for by councils and farmers) than waste taken to a managed site',
            'Good answers note what is missing: how much waste was recycled or burned instead, and whether fly-tipping rose because of the tax, since most of it may be household waste'],
           'Real data, checked 24 Dec 2026: HMRC landfill tax bulletin and rates; Defra fly-tipping statistics for England, 2024 to 2025. Some waste pays a lower rate, so the tonnes worked out here are lower than the true total.')
    yH = ['2022–23', '2023–24', '2024–25', '2025–26']
    nH, gH = [F(x) for x in (9952, 13835, 25207, 31104)], [F(x, 10) for x in (500, 884, 1888, 2331)]
    f = chart('Heating systems installed with a government grant in England and Wales (thousands)', yH, [('Installed', [safe(x / 1000, 1) for x in nH])], 'Thousands', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v if v % 1 else '%d' % v, show=[(0, i) for i in range(4)], source='Source: Ofgem, 2026. Almost all are heat pumps')
    T.pair(TX, (1690, '01 average subsidy as spending ÷ quantity in two years, with units in thousands and millions (a documented unit trap); 02 effect of a subsidy from data'), 'AQA 2023 P1 Q01–Q02 (shape)', 'Paying homes to change their heating',
           [table('Table 1: The Boiler Upgrade Scheme', ['Year', '2022–23', '2023–24', '2024–25', '2025–26'], [['Grants (£m)', '50.0', '88.4', '188.8', '233.1']], source='Source: Ofgem, 2026. Grants (£m): total paid by the government. The grant for a heat pump rose from £5 000 to £7 500 in October 2023')], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate the change in the average grant paid for each heating system between 2022–23 and 2025–26. Give your answer to the nearest £10.',
           calc2('+£%s (a rise of £%s)' % (('2 ' + str(int(round(float((F(2331, 10) / F(311, 10) - F(500, 10) / F(100, 10)) * 1000), -1)))[1:],) * 2), 'average = total ÷ number: 2025–26 = £233.1m ÷ 31 100 = £%d; 2022–23 = £50.0m ÷ 10 000 = £%d' % (round(float(F(233100000, 31100))), 5000), 'the right method with one slip in units or rounding; OR one correct average'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that a government grant may have increased the number of homes with low-carbon heating.',
           ['A grant is a subsidy: it lowers the price that buyers pay, or raises what sellers receive, so the quantity bought rises',
            'Figure 1: installations with a grant rose from 10.0 to 31.1 thousand a year between 2022–23 and 2025–26, about three times as many',
            'Table 1: the grant rose from £5 000 to £7 500 in October 2023. In the first full year after that (2024–25) installations rose from 13.8 to 25.2 thousand (%s)' % chg(F(138), F(252)),
            'So the biggest rise followed the larger grant, which is what a movement along the demand curve predicts when the price to the buyer falls',
            'Heating without burning gas has external benefits (less carbon dioxide), so more installations may move the market towards the social optimum',
            'Good answers note other causes, such as gas prices and more trained fitters, and that some homes would have changed anyway, so part of the £233.1 million had no effect'],
           'Real data, checked 24 Dec 2026: Ofgem, Boiler Upgrade Scheme annual report, April 2025 to March 2026.')
    inds = ['Power', 'Cement', 'Refining', 'Steel']
    eA, eB = [F(x) for x in (962, 122, 117, 118)], [F(x) for x in (555, 78, 101, 86)]
    f = chart('Carbon dioxide from four industries in the EU permit scheme (million tonnes)', inds, [('2019', eA), ('2025', eB)], 'Million tonnes', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(s, i) for s in (0, 1) for i in range(4)], source='Source: European Commission, 2026. Power includes other plants that burn fuel for energy')
    T.pair(RG, (1720, '01 value of permits in two years, where price and quantity move in opposite directions; 02 what makes a permit market work, from data'), 'AQA 2024 P1 Q01–Q02 (shape)', 'A market in pollution',
           [table('Table 1: Pollution permits and the cement industry in the EU', ['Year', '2024', '2025'], [['Permit price', '€65', '€74'], ['Cement CO2', '91', '78']], source='Source: European Securities and Markets Authority; European Commission. Permit price: average for one tonne of carbon dioxide. Cement CO2: million tonnes')], f,
           'Firms need one permit for each tonne of carbon dioxide. Using the data in Extract A (Table 1), calculate the change in the total value of the permits needed by the cement industry between 2024 and 2025.',
           calc2('−€143 million (a fall of €143 million)', '2024: 91m × €65 = €5 915m; 2025: 78m × €74 = €5 772m; 5 772 − 5 915 = −€143m', 'the right method with one slip in units or arithmetic; OR both values without the change'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that a market in pollution permits may reduce emissions.',
           ['A permit allows its owner to emit a set amount. The government fixes the total number, and firms may trade them, so pollution has a price',
            'Table 1: a permit cost about €74 a tonne in 2025, up from €65, so each tonne avoided saved a firm more money than before',
            'Table 1: emissions from cement fell from 91 to 78 million tonnes in the same year (%s)' % chg(F(91), F(78)),
            'Figure 1: emissions fell in all four industries between 2019 and 2025, for example by 42% in power (962 to 555 million tonnes)',
            'The cuts were uneven: refining changed by only %s. Firms that can cut cheaply do so and sell permits; those that cannot buy them, so the total falls at a lower cost' % chg(eA[2], eB[2]),
            'Good answers note that other causes are possible, such as lower output of cement and steel or subsidies for wind and solar power, and that some firms receive free permits'],
           'Real data, checked 24 Dec 2026: European Commission, Climate Action Progress Report 2026 (emissions by sector); ESMA, Carbon Markets Report 2026 (average price of EU allowances).')
    yF = [2004, 2007, 2010, 2013, 2016, 2019]; pF = [F(x) for x in (1835, 2288, 2713, 3225, 3649, 4115)]
    f = chart('Average price of a simple funeral in the UK (£)', yF, [('Price', pF)], '£', ymin=0, fmt_=lambda v: '%d %03d' % divmod(int(v), 1000) if v >= 1000 else '%d' % v, source='Source: SunLife, Cost of Dying Report 2025')
    T.pair(CP, (1730, '01 real-terms change with prices: deflate by an index (2024 P1 Q1: under 10% full marks), here from a base that is not 100'), 'AQA 2024 P1 Q01–Q02 (shape)', 'The price of a funeral',
           [table('Table 1: Consumer prices index (2015 = 100)', ['Year', '2004', '2010', '2019'], [['CPI', '76.5', '89.4', '107.8']], source='Source: Office for National Statistics'),
            table('Table 2: The UK funeral market before 2019', ['Fact', 'Measure', 'Value'], [['Size', 'Share of branches owned by the two largest firms', '30%'], ['Largest firm', 'Fees above those of other funeral directors', 'About £800'], ['Second largest', 'Fees above those of other funeral directors', 'About £1 400']], source='Source: Competition and Markets Authority, 2020')], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate the price of a funeral in 2019 at 2004 prices. Give your answer to the nearest pound.',
           calc2('£2 920', '£4 115 ÷ 107.8 × 76.5 = £%s' % fmt(F(4115) / F(1078) * 765, 2), 'the right method with a slip in rounding, or no pound sign; dividing by 107.8 alone gives the price at 2015 prices (£3 817), which scores 1'),
           'Explain how the data in Extract A (Table 1, Table 2 and Figure 1) show that the Competition and Markets Authority may have had good reason to investigate the market in 2019.',
           ['Competition authorities look for signs that firms have market power and are using it against consumers',
            'Figure 1: the price rose from £1 835 to £4 115 between 2004 and 2019 (%s)' % chg(pF[0], pF[-1]),
            'Table 1: consumer prices rose by only %s over the same years, so the real price of a funeral rose by about 59%%' % chg(F(765), F(1078)).lstrip('+'),
            'Table 2: the two largest firms charged about £800 and £1 400 more than others and still kept customers, which would be hard in a competitive market',
            'Buyers are grieving, pressed for time and rarely shop around, so demand is inelastic and information poor: market power is easier to use',
            'Good answers note that this is evidence for an investigation and not proof: the two largest firms own only 30% of branches, and costs or quality may differ'],
           'Real data, checked 24 Dec 2026: SunLife (simple attended funeral), ONS series D7BT, and the final report summary of the CMA funerals market investigation (December 2020). The CMA opened it in March 2019.')
    safe(F(4115) / F(1078) * 765, 0)
    safe(F(5030) / F(1375, 10) * 100, 0)

    # =============================== NINE-MARKERS ===============================
    T.nine(PC, (1770, 'minimum price diagram: excess supply and the effect on heavy drinkers; "consumption" not "revenue" is the point'), 'AQA 2024 P1 Q03 (shape)', 'Sixty-five pence a unit',
           '''In Scotland a shop may not sell alcohol for less than 65p a unit. A bottle of strong cider that once cost less than £3 now costs over £14, while the price of most wine and nearly all whisky has not changed.
           The law is aimed at the heaviest drinkers, who buy most of the cheapest alcohol. Health researchers think that it has saved lives. Shopkeepers near the English border say that some of their customers now drive to Carlisle.''',
           'a shop may not sell alcohol for less than 65p a unit', 'With the help of a diagram, explain how a minimum price may reduce the consumption of a demerit good.',
           'minimum price above equilibrium: quantity demanded falls from Q1 to Q2, quantity supplied rises to Q3, excess supply Q2Q3; quantity traded is Q2',
           ['A minimum price is a legal floor. It has an effect only when it is set above the market price, as for strong cider',
            'The price rises to the floor, quantity demanded contracts along the demand curve, and less alcohol is drunk',
            'Alcohol is a demerit good: people underestimate the harm; it also has external costs for hospitals, families and the police',
            'The policy is targeted: [[most wine and nearly all whisky]] cost more than the minimum already, so moderate drinkers are little affected',
            'Demand by addicted drinkers may be inelastic, so consumption may fall by less, and they may cut spending on food',
            'Avoidance: buying across the border ([[drive to Carlisle]]) weakens the effect',
            'Shops, not the government, keep the higher price; firms may want to sell more than consumers buy (excess supply)',
            'Good answers explain why the price must be above equilibrium and apply this to cheap, strong drinks'],
           'Checked 23 Dec 2026: Scotland\'s minimum unit price has been 65p since 30 September 2024 (50p from 2018). A 3-litre bottle of 7.5% cider has 22.5 units, so at least £14.63. Recheck if the Scottish Parliament changes the rate.')
    T.nine(RG, (1810, 'permit market with a fixed supply: a diagram rarely practised; policy named in 2018 P1 Q10 and 2025 P3 Q28'), 'AQA 2025 P3 MCQ 28 (9-mark shape)', 'Cap and trade',
           '''Large factories, power stations and airlines in the UK must hold a permit for every tonne of carbon dioxide they emit. Permits can be bought and sold, and the total number issued falls each year.
           A glass maker in Yorkshire spent £9 million on an electric furnace last year. 'When a permit was cheap it was not worth it,' said its finance director. 'Now each tonne we save is a permit we can sell.' A rival with older equipment has chosen to buy permits and wait.''',
           'the total number issued falls each year', 'With the help of a diagram, explain how a market in pollution permits can reduce emissions.',
           'market for permits: vertical supply shifting left from S1 to S2, demand for permits D; the price rises from P1 to P2 and emissions fall from Q1 to Q2',
           ['Pollution is a negative externality: without a policy firms do not pay for the harm',
            'A permit gives a price to each tonne, so the external cost becomes a private cost',
            'The government fixes the quantity. Supply is vertical; when fewer are issued it shifts left and the price of a permit rises',
            'A higher price is an incentive to invest in cleaner methods ([[an electric furnace]]), since permits not needed can be sold',
            'Firms with high costs of cutting pollution buy permits ([[A rival with older equipment]]), so the cuts are made where they are cheapest',
            'The total is certain, unlike with a tax, where the government sets the price and firms decide the quantity',
            'It works only if the total is tight enough, emissions are measured and fines are larger than the price of a permit'],
           'Checked 23 Dec 2026: the UK Emissions Trading Scheme covers energy-intensive industry, power and aviation (and UK shipping since July 2026). The UK and the EU have agreed to link their schemes from 1 January 2028. The glass maker is illustrative.')
    T.nine(TX, (1740, 'subsidy diagram with a positive externality or a simple shift; 2023 P1 Q2 family'), 'AQA 2023 P1 Q03 (shape)', 'Swapping the boiler',
           '''A heat pump warms a home using electricity and emits far less carbon than a gas boiler. Fitting one costs about £12 000, against £3 000 for a new boiler. Without help few families would choose one.
           The government now offers most households a grant of £7 500 for a new heat pump. Installers say that enquiries have trebled, but that they have too few trained engineers and that quotes have started to rise.''',
           'The government now offers most households a grant of £7 500 for a new heat pump', 'With the help of a diagram, explain how a subsidy can correct the under-consumption of a good.',
           'subsidy shifts supply right (S1 to S2): price to consumers falls from P1 to P2 and quantity rises from Q1 to Q2, the social optimum. MPB and MSB may be drawn to show why Q1 is too low',
           ['Under-consumption: heat pumps have external benefits, less carbon ([[far less carbon than a gas boiler]]), that buyers do not count, so Q1 is below the social optimum',
            'A subsidy is a payment that lowers cost to the producer, or the price to the buyer. Supply shifts right by the amount of the subsidy',
            'The price to consumers falls and the quantity demanded extends to Q2',
            'If the subsidy equals the marginal external benefit, output moves to where MSB = MSC',
            'Part of the grant may go to installers: with [[too few trained engineers]] supply is inelastic, so the price falls by less than £7 500 ([[quotes have started to rise]])',
            'The size of the effect depends on elasticities: the more elastic demand and supply are, the larger the rise in quantity',
            'Good answers explain why there was under-consumption in the first place'],
           'Checked 23 Dec 2026: the Boiler Upgrade Scheme in England and Wales gives £7 500 towards a heat pump, and since 21 July 2026 £9 000 for homes that now use heating oil. Recheck if the scheme changes.')
    T.nine(CP, (1830, 'less competition after a merger: a monopoly diagram with the competitive outcome; mergers seldom set as a 9'), 'AQA 2022 P1 Q08 (9-mark shape)', 'Two cables or three?',
           '''In December 2026 the Competition and Markets Authority blocked a £2 billion deal between two firms that own fibre broadband networks. In parts of the Midlands and the north of England, covering about 2.5 million homes and businesses, it would have cut the number of networks from three to two.
           The firms said that together they could invest more. The Authority was not convinced: it expected internet providers to pay more for using the networks, and households to pay more in the end.''',
           'it would have cut the number of networks from three to two', 'With the help of a diagram, explain why a merger between two large firms may be against the interests of consumers.',
           'profit-maximising firm with market power: output Q1 where MC = MR and price P1 above MC, compared with a lower price and larger output with more competition (P2, Q2); welfare loss triangle',
           ['A horizontal merger joins firms at the same stage of the same industry, so it removes a rival and raises concentration',
            'With fewer rivals demand for each firm is less elastic, and the firm can raise price above marginal cost',
            'Diagram: price rises from P2 to P1 and output falls from Q2 to Q1; consumer surplus falls, partly turned into profit and partly lost',
            'With two firms left, collusion is easier, open or silent',
            'Less choice and weaker incentives to improve quality or invest',
            'High fixed costs of laying cable are a barrier to entry, so new rivals are unlikely to appear',
            'The other side: economies of scale could lower costs ([[together they could invest more]]), but consumers gain only if savings are passed on ([[not convinced]])',
            'Good answers link the number of firms to elasticity of demand and so to price'],
           'Real, checked 23 Dec 2026: the CMA announced on 14 December 2026 that it had blocked nexfibre\'s purchase of Substantial; about 2.5 million premises, mainly in the Midlands and the north of England, would have been left with two networks.')

    # =============================== ESSAYS ===============================
    T.essay(RG, (1890, '15 on two instruments for one demerit good; 25 a new policy (a generational ban) to weigh against taxes: well-prepared students have the theory, so A not A*'), 'Nov 2020 P1 Q13–Q14 (shape)', ('09', '10'),
            'From 1 January 2027 it will be against the law in the UK to sell tobacco to anyone born on or after 1 January 2009, however old they become. Taxes already make up most of the price of a packet of cigarettes. Supporters of the ban say that no other product kills so many of its users. Critics say that it treats adults like children and will be a gift to smugglers.',
            'Explain how indirect taxes and regulation can each be used to reduce the consumption of a demerit good.',
            ['Demerit good: over-consumed because people underestimate the harm it does them; tobacco also has external costs',
             'Indirect tax: raises costs, supply shifts left, the price rises and consumption falls (diagram). It makes users pay for some of the external cost and raises revenue',
             'The effect depends on elasticity: demand for cigarettes is price inelastic, but less so for the young and over a long time',
             'Regulation: legal limits on who may buy, where a product may be used, how it is packed or advertised, with penalties for breaking them',
             'Bans on advertising and plain packets shift demand left; age limits remove some buyers',
             'Regulation works directly on quantity and does not depend on price elasticity, but needs enforcement',
             'The two work together: tax for existing smokers, rules to stop new ones starting',
             'Good answers use a diagram for the tax and explain how a rule changes the market'],
            'Evaluate the view that banning the sale of a harmful product is a better policy than taxing it.',
            ['Criteria for "better": effect on consumption, cost, fairness, revenue, freedom, side effects',
                  'For a ban: if the harm is large and any use is harmful, the best quantity may be close to zero; a tax leaves use at a level that people can afford',
                  'Addiction means that demand is inelastic, so very high taxes would be needed, and these are regressive because smoking is more common among low-income groups',
                  'A ban on the next generation prevents addiction starting and avoids taking the product from existing users',
                  'Against a ban: illegal markets, with no quality control and no tax revenue, may grow; enforcement falls on shop staff',
                  'Loss of consumer surplus to people who understand the risk; value judgement about freedom',
                  'A tax raises money that can pay for treatment, and can be changed as evidence builds up. But very high tax also encourages smuggling',
                  'Products differ: a ban suits lead in petrol or toxic chemicals; tax suits sugar or alcohol, where moderate use does little harm',
                  'Other policies: information, plain packets, help to stop, nudges. These deal with the information failure itself',
                  'Government failure: poor information about the size of the harm, lobbying, dependence on tobacco tax revenue',
                  'Evaluation: depends on how harmful and addictive the product is, on how easy the ban is to enforce, and on what replaces it. A mix is usual in practice',
                  'Examples: smoking among UK adults fell from 20.2% in 2011 to 9.8% in 2025 with high taxes, plain packs and a ban on smoking in public places; Bhutan banned tobacco sales in 2004 and ended the ban in 2021 because of smuggling; the USA gave up its ban on alcohol in 1933',
                  'An overall assessment of whether a ban is a better policy than a tax'],
            'Real, checked 23 Dec 2026 on nhs.uk and with ASH: the Tobacco and Vapes Act became law on 29 April 2026 and the sales ban starts on 1 January 2027. ASH, a campaign group, puts illegal cigarettes at 10% of the market in 2023 to 2024, down from 20% in 2000 to 2001.')
    T.essay(GF, (1930, '2022 P1 Q12 twin: the 25 had few Level 4 and 5 answers because government failure was not made central; the 15 asks for causes in depth'), 'AQA 2022 P1 Q11–Q12 (shape)', ('11', '12'),
            'A scheme in Northern Ireland once paid businesses more for each unit of green heat than the fuel cost them, so some heated empty buildings with the windows open. Elsewhere, a tax on homes with many windows led owners to brick them up. Economists collect such stories. Yet few of them would want to live in a country without food safety laws, state schools or a police force.',
            'Explain the main causes of government failure.',
            ['Government failure: intervention that leads to a worse allocation of resources than before',
             'Inadequate information: the government cannot measure external costs or benefits, or foresee demand, so a tax or subsidy is set at the wrong level (diagram: a tax that is too large takes output below the optimum)',
             'Unintended consequences: people respond to the incentive and not to the aim, as with the heat scheme',
             'Conflicting objectives: low fuel tax for households against lower emissions; jobs against the environment',
             'Administrative costs: collecting, checking and enforcing use resources that have an opportunity cost',
             'Regulatory capture and lobbying: decisions favour producers who are organised over consumers who are not',
             'Short political time scales: benefits before an election, costs after it',
             'New distortions: price controls cause shortages and illegal markets; subsidies create dependence',
             'Good answers take three or four causes and develop each with an example'],
            'Assess the view that the risk of government failure means that governments should leave markets alone.',
            ['Weigh one imperfect system against another: the question is not whether intervention is perfect but whether it is better than the market outcome',
                  'For the view: examples of large and costly failures; markets often correct themselves as firms find profitable answers; intervention tends to grow and is hard to withdraw',
                  'Prices use information that no planner has; property rights can solve some externalities without continuing intervention',
                  'Against: complete market failure. Public goods such as defence and law are not supplied at all, and markets themselves need courts and property rights',
                  'Large negative externalities (climate, air pollution) will not solve themselves; the loss from inaction may be far larger than the loss from an imperfect tax',
                  'Merit goods and equity: universal schooling and health care have raised productivity as well as fairness',
                  'Monopoly power: competition policy makes markets work better, so intervention can support markets',
                  'Government failure can be made smaller: trials, independent regulators, simple rules, policies that work through prices, dropping schemes that fail',
                  'Use a diagram to compare the welfare loss with no tax and with a tax that is too high',
                  'It depends on the market, on the quality of government in a country and on the policy chosen',
                  'Evaluation: the risk is a reason to design policy with care and sometimes to do nothing, but not a reason to leave all markets alone',
                  'Examples: failure: the Northern Ireland heat scheme (2012 to 2016) and the northern part of HS2, cancelled in 2023 after costs rose; success: the ban on smoking in public places, the plastic bag charge and the NHS',
                  'An overall assessment of whether the risk of government failure means that markets should be left alone'],
            'The heat scheme is the Renewable Heat Incentive in Northern Ireland (closed to new applicants in 2016), the subject of a public inquiry that reported in 2020. The window tax lasted in Britain from 1696 to 1851.')
    T.essay(OW, (1910, '2023 P1 Q14 and 2024 P1 Q14 family: the 2023 report says many assume that privatisation brings competition; the 25 covers "natural monopoly" and a qualifier'), 'AQA 2024 P1 Q13–Q14 (shape)', ('13', '14'),
            'In England and Wales water and sewerage have been run by private regional monopolies since 1989. In Scotland they are run by a single public corporation. Private companies have invested large sums but have also paid large dividends and built up debts. In 2025 the government announced that the regulator, Ofwat, would be abolished and replaced. It has said that it does not plan to nationalise the industry.',
            'Explain why some industries are natural monopolies and why this may be a problem for consumers.',
            ['Natural monopoly: average cost falls over the whole range of market demand, so one firm can supply the market more cheaply than two',
             'Cause: very high fixed costs (pipes, reservoirs, track) and low marginal cost',
             'Diagram: LRAC falling throughout, with MC below it',
             'Competition would mean two networks in each street: wasteful duplication',
             'Problem: a single firm with no substitute can restrict output and charge P1 where MC = MR, above marginal cost; allocative inefficiency and a loss of consumer surplus',
             'Little pressure to cut costs or raise quality, because customers cannot leave',
             'If price is set equal to marginal cost the firm makes a loss, because average cost is higher; so a subsidy or a price in between is needed',
             'Demand for water is inelastic, so consumers are easy to exploit',
             'Good answers use the LRAC diagram and explain both parts of the question'],
            'Evaluate the view that natural monopolies should always be publicly owned.',
            ['Options: public ownership, regulated private ownership, competition for the right to run the service (franchising), breaking the industry up',
                  'For public ownership: no need to pay dividends; price can be set nearer marginal cost; external costs (sewage in rivers) and long-run investment can be put first; the state can borrow more cheaply',
                  'Equity: essential services can be priced so that everyone can afford them',
                  'Against: no profit motive or threat of takeover, so costs may rise; investment competes with hospitals and schools for limited public money; political interference in prices',
                  'Private owners with a price cap have a reason to cut costs, since they keep part of the saving',
                  'But the regulator may lack information or be captured; firms may cut quality, pay out dividends and build up debt',
                  'Buying the industry back is costly and uses public funds with an opportunity cost, but the state gains an asset',
                  'Technology changes what is a natural monopoly: in energy and telephones only the network is, while supply can be competitive',
                  'Evidence is mixed: public Scottish Water and private English firms both have old pipes; compare investment, bills, leaks and pollution, not only one measure',
                  '"Always" is too strong: depends on the industry, on the quality of the regulator and of public management',
                  'Evaluation: ownership may matter less than incentives, information and enough investment; the case is strongest where external costs are large and competition is impossible',
                  'Examples: Scottish Water (public) and Thames Water (private, about £20 billion in debt); Network Rail was brought into public ownership after Railtrack failed in 2001 and 2002; most train companies in Great Britain are now returning to public ownership',
                  '"Always" is the weak point: a public owner may be better for water and worse for a network where technology changes quickly, such as broadband',
                  'An overall assessment of whether natural monopolies should always be publicly owned'],
            'Checked 23 Dec 2026: the government announced in July 2025 that Ofwat would be abolished; no government Bill had yet passed. Recheck the status of the new regulator and of Thames Water.')

    # =============================== CONTEXTS ===============================
    y = list(range(2016, 2026))
    # Competition and Markets Authority, final decision on vets, March 2026: prices January 2016 to December 2023; share of practices in 2013 and at the decision
    vp, cp = [F(100), F(163)], [F(100), F(132)]
    f1 = chart('Average price of veterinary treatment and consumer prices, January 2016 and December 2023 (index, January 2016 = 100)', ['January 2016', 'December 2023'], [('Vet prices', vp), ('Consumer prices', cp)], 'Index', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 0), (1, 0), (0, 1), (1, 1)], half=True, source='Source: Competition and Markets Authority, 2026')
    f2 = chart('Share of vet practices in the UK owned by six large groups, 2013 and 2026 (%)', ['2013', '2026'], [('Share', [F(10), F(60)])], 'Per cent', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, show=[(0, 0), (0, 1)], half=True, source='Source: Competition and Markets Authority, 2026')
    c01 = safe((vp[-1] / cp[-1] - 1) * 100, 1)
    T.context(CP, (1920, '01 a real-terms change from two index numbers: 2024 P1 Q1 had under 10% full marks; 03 needs a monopoly-type diagram; 04 light remedies against stronger ones, with a qualifier'), 'AQA 2022 P1 Q05–Q08 (shape)', 'The price of a poorly pet', [f1, f2],
              ('Who owns your vet?', ["Ten years ago most vets in the UK owned the practice they worked in. Today six large groups own about six in every ten practices. Often the old name stays above the door, so many customers do not know that their vet, the emergency clinic across town, the laboratory that tests the blood sample and the online shop that sells the tablets all belong to the same company.",
                                      "The Competition and Markets Authority (CMA) spent more than two years studying the market. It found that vets' prices had risen far faster than prices in general. The large groups charged on average about 18% more than independent practices in the same period, and prices at practices bought by some of the groups went on to rise by more than those elsewhere. Few practices showed any prices on their websites.",
                                      "The groups reply that they have paid for scanners, better training and round-the-clock care that small practices could never afford, and that a national shortage of vets has pushed up wages. Pet owners rarely shop around. 'Nobody asks for three quotes when the dog has been hit by a car,' said one vet. Many only learn the cost when they are handed the bill, and those with insurance may not look at it at all."]),
              ('Sunlight or stronger medicine?', ["In March 2026 the CMA announced its remedies. Practices must publish a price list, say who owns them, and give a written estimate before treatment that is likely to cost £500 or more. Owners must be told that medicines may be cheaper online. The fee for writing a prescription is capped at £21 for the first medicine. A website will let customers compare practices near them.",
                                               "The CMA decided against wider price controls, and it will not make the large groups sell any of their practices. It argued that when customers can see prices and quality, competition will do the rest. It estimated that owners had overpaid by about £1 billion in five years.",
                                               "Consumer groups welcomed the changes but doubted that they would be enough. A price list is little use in a town where every practice belongs to the same company, they said, and a frightened owner is in no state to compare websites. Some vets, on the other hand, fear that form-filling will add to costs that customers will end up paying. 'Capping prices would only drive more of us out of the profession,' said one. 'You cannot regulate your way to more vets.'"]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the real price of veterinary treatment between January 2016 and December 2023. Give your answer to one decimal place.',
              calc2(fmt(c01, 1, True) + '%', '163 ÷ 132 = 1.2348, so real prices rose by %s%%' % fmt((vp[-1] / cp[-1] - 1) * 100, 2), 'the right method with a slip in rounding; OR 163 − 132 = 31 with a statement that this is only approximate. 63% (the money change) scores 0'),
              'Explain how the data in Extract A show that the growth of large groups may have reduced competition between vets.',
              ['Less competition means that customers have fewer independent firms to choose between, so firms have more power over price',
               'Figure 2: six groups owned 10% of practices in 2013 and 60% in 2026; in a local area the share may be much higher',
               'Figure 1: vet prices rose by 63% in eight years while consumer prices rose by 32%, so vets\' prices rose in real terms',
               'The two happened together, which fits the view that concentration let firms raise prices',
               'But the figures cover different years, and two dates for each cannot show whether ownership or prices moved first',
               'Good answers note other causes, such as higher wages or better treatment, and that the figures do not separate large groups from independents'],
              ('B', 'Pet owners rarely shop around', 'With the help of a diagram, explain why prices may be high in a market where a few large firms have market power.'),
              ['Diagram: a firm with market power: MC = MR at Q1, price P1 on the demand curve, above MC and AC; abnormal profit shaded; compare with a lower competitive price. An inelastic demand curve is also creditworthy',
               'Market power: the ability to set price above marginal cost without losing most customers',
               'Demand is price inelastic: treatment is urgent, there is no close substitute ([[B:when the dog has been hit by a car]]) and insurers may pay',
               'High concentration ([[B:six in every ten practices]]) leaves fewer rivals, and hidden ownership makes choice look wider than it is ([[B:the old name stays above the door]])',
               'Information failure: owners cannot judge what treatment is needed, and see no prices in advance',
               'Barriers to entry: cost of equipment, shortage of vets',
               'Higher prices may also reflect higher costs ([[B:a national shortage of vets has pushed up wages]]), shown as higher MC and AC',
               'Good answers use the diagram to explain why firms choose a price above the competitive level'],
              ('C', 'when customers can see prices and quality, competition will do the rest', 'Using the data in the extracts and your knowledge of economics, evaluate the view that giving consumers better information is the best way to protect them from firms with market power.'),
              ['Definitions: market power, asymmetric information, competition policy, price control',
                  'Context: real vet prices rose by almost a quarter in eight years as six groups came to own most practices (Extract A)',
                  'For information: it deals with a cause of the problem. Price lists and estimates let owners compare, demand becomes more elastic, and firms have to compete ([[C:let customers compare practices]])',
                  'It is cheap, keeps the price mechanism working and carries less risk of government failure than price caps',
                  'Against: information is little help without choice ([[C:every practice belongs to the same company]]), or in an emergency ([[C:in no state to compare websites]]). Bounded rationality: people may not use it',
                  "Published prices could even make it easier for firms to follow each other's prices",
                  'Price controls: quick relief, but a cap below equilibrium causes a shortage (diagram) and may drive vets away ([[C:drive more of us out of the profession]]). The cap on prescription fees is a limited version',
                  'Break-up or limits on further takeovers: more rivals in each town, but loses economies of scale and is slow and costly',
                  'Raise supply: train more vets, let nurses do more; attacks the shortage behind high costs',
                  'Public ownership or a public service for low-income owners: high opportunity cost',
                  'Government failure: compliance costs passed on ([[C:form-filling will add to costs]]), capture by large groups',
                  'Evaluation: information works best where customers have time and several independent sellers. In concentrated local markets it needs support from structural remedies. "Best" may be a combination, judged after a few years',
                  "Examples: calorie labels on menus in England since 2022; the CMA's 2026 decision on vets combines published prices with a £21 limit on prescription fees; petrol stations must now publish their prices for comparison apps",
                  'An overall assessment of whether better information is the best way to protect consumers from firms with market power'],
              'Real, checked 24 Dec 2026 (CMA final decision, March 2026): vet prices rose 63% from January 2016 to December 2023 against 32% for general inflation; six groups own over 60% of practices (about 10% in 2013) and charged 18.3% more on average than independents; detriment of about £1 billion over five years; prescription fee cap of £21 for the first medicine and £12.50 for others; written estimates for treatment of £500 or more.')

    pj, ld = [F(x, 10) for x in (2330, 2266, 2240, 2186, 2197, 2167, 2109, 2085, 2016)], [F(55), F(37)]
    f1 = chart('Bus journeys in Greater Manchester, years ending March 2009 to 2017 (millions)', list(range(2009, 2018)), [('Journeys', pj)], 'Millions', ymin=150, fmt_=lambda v: '%.1f' % v, half=True, source='Source: Transport for Greater Manchester and Department for Transport')
    f2 = chart('Bus journeys per person in England outside London, years ending March 2009 and 2025', [2009, 2025], [('Journeys per person', ld)], 'Journeys per person', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, half=True, source='Source: Department for Transport')
    c02 = safe(pct(pj[0], pj[-1]), 1)
    T.context(OW, (1880, '01 a % fall over eight years, where the final year is the tempting base; 03 external benefits of bus travel; 04 deregulated markets against public control, 2019 P1 Q8 family'), 'AQA 2019 P1 Q05–Q08 (shape)', 'Who should run the buses?', [f1, f2],
              ('Forty years of competition', ["In 1986 the government deregulated bus services in Great Britain outside London. Councils lost the power to plan routes and set fares. Any safe operator could run a bus wherever it hoped to make a profit, and most council bus companies were sold. Competition, ministers promised, would bring lower fares, more passengers and less waste of public money.",
                                             "On some busy roads it did, for a while. Rival buses raced each other to the stops and small minibuses reached estates that had never had a service. But within a few years most of the small firms had gone. In many cities one or two national groups now run nearly every route, and rarely compete for the same passengers. Routes that made a loss were cut in the evenings and on Sundays, or kept alive with payments from the council.",
                                             "Outside London, passenger numbers fell for most of the next four decades. Cars became cheaper to run and more people could afford one. Each passenger lost to the car made the roads more crowded and the buses slower, which drove more passengers away. In London, where buses were never fully deregulated, private firms run the routes but the city decides on the timetable and the fares, and takes the risk if passengers stay at home."]),
              ('Taking back control', ["Greater Manchester was the first area to go back. Between 2023 and 2025 its buses came under public control again. Operators now bid for contracts to run routes that the city region designs, in a single colour, with one ticket for buses and trams. Several other areas have decided to follow, and a new law has made it easier for them to do so.",
                                      "Supporters say that a planned network can use profits from busy routes to pay for quiet ones, so that a nurse finishing a night shift still has a bus home. It can also set fares with traffic and air quality in mind. A cap on single fares in England, cut to £2 from January 2027, is paid for by the government for the same reasons.",
                                      "Others see a bill that will only grow. The risk of falling passenger numbers has moved from shareholders to taxpayers, and councils that are already short of money must hire people who know how to run a network. 'A private operator that wastes money goes out of business,' said one bus company manager. 'A council just raises the council tax.' Bus companies point out that they, too, could run more services if roads were less crowded, and that this costs very little: a pot of paint for a bus lane."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the number of bus journeys in Greater Manchester between 2009 and 2017. Give your answer to one decimal place.',
              calc2(fmt(c02, 1, True) + '%', '(201.6 − 233.0) ÷ 233.0 × 100 = %s%%' % fmt(pct(pj[0], pj[-1]), 3), 'the right method with a slip in rounding, or no minus sign and no word such as "fall"; OR 15.6% (the 2017 figure used as the base). The fall in journeys (31.4 million) on its own scores 0'),
              'Explain how the data in Extract A show that bus travel in England outside London has been in decline.',
              ['Decline: people use the service less over a long period, and not only in one bad year',
               'Figure 1: journeys in Greater Manchester fell from 233.0 million in 2009 to 201.6 million in 2017 (%s)' % chg(pj[0], pj[-1]),
               'They fell in every year but one (2013), so this was a trend',
               'Figure 2: outside London each person made 37 bus journeys on average in 2025, against 55 in 2009, a fall of about a third',
               'Journeys per person allow for the growth of the population, so the fall in use is larger than total journeys suggest',
               'Good answers point out that Figure 1 covers one city region and ends in 2017, and that part of the fall in Figure 2 came from the pandemic, which had a different cause'],
              ('B', 'Each passenger lost to the car made the roads more crowded', 'With the help of a diagram, explain why bus travel may be under-consumed when it is left to market forces.'),
              ['Diagram: positive externality in consumption: MSB above MPB, MPC = MSC; Q1 below the social optimum Q2; welfare loss triangle. A diagram of the over-consumption of car travel (MSC above MPC) used to explain the same point is also credited',
               'Passengers weigh the fare and the time against their own benefit, and ignore the gain to others',
               'External benefits: less congestion, cleaner air, fewer accidents. A bus takes many cars off the road ([[B:made the roads more crowded and the buses slower]])',
               'So MSB is above MPB and the free market gives too few journeys',
               'Private operators run only what pays: [[B:Routes that made a loss were cut]], although they may have been worth it to society',
               'Drivers do not pay for the congestion they cause, so the price of a car journey is too low compared with the bus',
               'Loss of access to jobs for people without cars is an equity point that can support the argument',
               'Good answers explain the size of the gap between private and social benefit in a crowded city'],
              ('C', 'A private operator that wastes money goes out of business', 'Using the data in the extracts and your knowledge of economics, evaluate the view that services such as local buses should be left to private firms in a deregulated market.'),
              ['Definitions: deregulation, privatisation, franchising (competition for the market), externality',
                  'Context: journeys in Greater Manchester fell by more than an eighth in eight years under private control; journeys per person outside London fell by a third from 2009 to 2025 (Extract A)',
                  'For a deregulated market: the profit motive cuts waste and finds new routes; losses fall on shareholders ([[C:goes out of business]]); no need for the council to know what passengers want',
                  'Against: the market became concentrated ([[B:one or two national groups]]), so passengers got neither competition nor planning. Deregulation does not guarantee competition',
                  'Externalities: a private firm ignores the benefit of less traffic and cleaner air',
                  'Equity: evening and Sunday services matter most to people without cars',
                  'Franchising: firms still compete, for contracts, while the public body sets routes and fares; profits on busy routes pay for quiet ones ([[C:pay for quiet ones]])',
                  'But risk moves to taxpayers ([[C:from shareholders to taxpayers]]); councils need skills and money; the opportunity cost is other local services',
                  'Government failure: political pressure to keep empty routes; poor information; operators may bid too low and then fail',
                  'Other policies that work with any owner: subsidies and fare caps, bus lanes ([[C:a pot of paint]]), charges for car use',
                  'Falling numbers had other causes (cheaper cars, home working), so ownership alone may change little; London has always had public control but has lost passengers too in recent years',
                  'Evaluation: the case for free entry is weak where the market tends to local monopoly and externalities are large; in small towns the cost of public control may be greater than the gain. Depends on how well the public body does the job',
                  'Examples: Greater Manchester took control of its buses between 2023 and January 2025 and reported more passengers; London never deregulated in 1986; the national fare cap of £3 falls to £2 in January 2027',
                  'An overall assessment of whether local buses should be left to private firms in a deregulated market'],
              'Real, checked 24 Dec 2026: journeys in Greater Manchester (Greater Manchester Combined Authority, bus market paper, table 1, using Transport for Greater Manchester and Department for Transport figures); journeys per person outside London (Department for Transport, year ending March 2025, revised in March 2026). The people quoted are invented. Checked 23 Dec 2026: the Transport Act 1985 deregulated buses outside London from October 1986; Greater Manchester completed its move to franchising in January 2025; the cap on single fares in England outside London falls from £3 to £2 on 1 January 2027 for the whole of 2027; in the year to March 2026 journeys outside London were 91% of their level before the pandemic and in London 84%.')
