"""Market failure (spec 4.1.8.1 to 4.1.8.6). Policies to correct it belong to Government intervention.

Real shapes: Nov 2021 P3 MCQ 3, 8 and 11, 2022 P3 MCQ 7 and 30, 2023 P3 MCQ 19 and 20, and the Paper 1 items on car use
(2018), sand (2019), the circular economy (Nov 2020), batteries (2023), the price mechanism and complete or partial market
failure (2022), and information failure in food (2024). The February mock bank already has disposable vapes, road charging,
obesity and flood defences, so those contexts are not repeated."""
from topic import *

PM, MF, PG, EX, MD, IN = ('The price mechanism', 'Complete and partial market failure', 'Public goods and common resources', 'Externalities', 'Merit and demerit goods', 'Information failure and other causes')
gbp0 = lambda v: money(v, 0)
gbp2 = lambda v: money(v, 2)
plain = lambda v: num(v)

def line(a, b, x0, x1): return [(x0, a + b * x0), (x1, a + b * x1)]
def neg_prod(**k):
    return sketch([(line(0, 1, 10, 84), 'MPC'), (line(20, 1, 6, 72), 'MSC'), (line(100, -1, 10, 88), 'MPB = MSB', -14, 15)], 'Quantity', 'Costs and benefits',
                  'Marginal private cost, marginal social cost above it, and marginal private benefit equal to marginal social benefit', **k)
def neg_cons(**k):
    return sketch([(line(0, 1, 10, 86), 'MPC = MSC'), (line(100, -1, 10, 88), 'MPB'), (line(80, -1, 6, 72), 'MSB')], 'Quantity', 'Costs and benefits',
                  'Marginal private cost equal to marginal social cost, marginal private benefit, and marginal social benefit below it', **k)
def pos_cons(**k):
    return sketch([(line(0, 1, 10, 86), 'MPC = MSC'), (line(90, -1, 6, 80), 'MPB'), (line(112, -1, 20, 92), 'MSB')], 'Quantity', 'Costs and benefits',
                  'Marginal private cost equal to marginal social cost, marginal private benefit, and marginal social benefit above it', **k)

def register(B):
    T = Topic(B, 'Market failure', 'mf')

    # =============================== THE PRICE MECHANISM ===============================
    fn = ['incentive', 'rationing', 'signalling', 'redistributive']
    for ex, ans, r_, why in [
            ('Tickets for a cup final are sold to whoever will pay most. Fans who value the match at less than the ticket price stay at home.', 'rationing', 1570, 'Seats are scarce, and the price shares them out: only those willing and able to pay get one. That is rationing. Signalling is about the information that a price change gives, and the incentive function is about the reward for acting on it.'),
            ('The price of rooftop solar panels rises sharply. From this, firms outside the industry learn that buyers want more panels than are being made.', 'signalling', 1600, 'The price change carries information about a shortage: that is the signal. The higher profit that makes a firm act on it is the incentive, and rationing is about who gets the panels that exist.'),
            ('When the price of wheat rises, a farmer switches a field from barley to wheat because growing wheat now earns more profit.', 'incentive', 1590, 'The chance of more profit is what makes the farmer act: the incentive function. The rise in price also signals that wheat is scarcer, but the question describes the reward that changes behaviour.')]:
        T.mc(PM, (r_, 'functions of price: 2022 P1 Q9 was the least popular essay but naming one from an example is easier'), 'AQA 2022 P1 Q09 (MCQ shape)', ex + '\n\nWhich function of the price mechanism does this best illustrate?', 'The %s function' % ans, ['The %s function' % x for x in fn if x != ans], why)
    T.mc(PM, (1640, 'the chain from demand to resources: order matters'), 'AQA 2022 P1 Q09 (MCQ shape)', 'Consumers start to prefer oat milk to cows\' milk. How would a free market move resources from one to the other?',
         'The price of oat milk rises, its makers earn more profit, and they hire more workers and machines', ['The price of oat milk falls, consumers buy more of it, and its makers earn less profit', 'The government sees the shortage, sets a higher price, and dairy farmers leave the industry', 'The price of cows\' milk rises, dairy farmers earn less profit, and they produce more', 'The price of oat milk stays the same, and its makers produce more because it is popular'],
         'Higher demand causes excess demand at the old price, so the price rises. That signals scarcity and gives makers a profit incentive to expand. In the market for cows\' milk the reverse happens. Nobody has to plan the change.')
    T.mc(PM, (1590, 'advantage of the price mechanism; definition level'), 'AQA 2022 P1 Q09 (MCQ shape)', 'Which one of the following is an advantage of allocating resources through the price mechanism?',
         'Firms respond to consumers\' wishes without a central plan', ['Goods go to the people who need them most', 'Incomes are shared out equally', 'Prices always include the costs to third parties', 'Public goods are supplied in the quantity society wants'],
         'Prices pass on information automatically, so what consumers are willing to pay for gets produced: consumer sovereignty. Goods go to those able to pay, not those in most need, and the market ignores external costs and public goods.')
    T.mc(PM, (1660, 'extending the price mechanism (spec 4.1.8.1), never tested as an item'), 'Spec 4.1.8.1 (MCQ shape)', 'Some countries pay people who give blood; the UK relies on unpaid donors. Which one of the following is an economic argument against paying donors?',
         'People may hide health problems in order to be paid', ['A price would give people an incentive to give blood', 'A price would signal when stocks of blood are low', 'Hospitals would have to compete for donors', 'The supply of blood would become more elastic'],
         'Payment attracts people for whom the money matters most, and they know more about their health than the buyer does: asymmetric information. Payment may also put off those who give out of kindness. That a price rewards donors and signals shortages are arguments for a market in blood.')
    # A*: crowding out
    pr, paid, vol = [0, 10, 20, 30, 40], [0, 9, 20, 34, 50], [48, 40, 36, 33, 31]; dem = [70, 66, 62, 58, 54]
    tot = [a + b for a, b in zip(paid, vol)]; k = min(i for i in range(5) if tot[i] >= dem[i])
    assert k == 3
    T.num(PM, (1930, 'two supplies move in opposite directions and must be added before meeting demand; the obvious column gives a wrong price'), 'Spec 4.1.8.1 (MCQ shape)',
          'A country is thinking of paying blood donors. The table shows, at each payment, how many units a week people would give for the money, how many units existing volunteers would still give free, and how many units hospitals would want.\n\n%s\n\nWhat is the lowest payment in the table at which hospitals would get all the blood they want?'
          % tab(['Payment (£)'] + pr, ['Paid givers'] + paid, ['Volunteers'] + vol, ['Hospitals'] + dem),
          pr[k], [0, 10, 20, 40], gbp0,
          'Add the two groups at each payment: %s. Hospitals want %s. At £20 total supply is %d against %d wanted; at £30 it is %d against %d. If volunteers had kept giving 48 units, £20 would have been enough: paying puts some of them off, so the market needs a higher price.'
          % (', '.join(str(x) for x in tot), ', '.join(str(x) for x in dem), tot[2], dem[2], tot[3], dem[3]))
    assert paid[2] + vol[0] >= dem[2]

    # =============================== COMPLETE AND PARTIAL ===============================
    T.mc(MF, (1560, 'definition of market failure'), 'AQA 2022 P1 Q11 (MCQ shape)', 'Market failure exists when', 'the free market leads to a misallocation of resources',
         ['a firm makes a loss and leaves the industry', 'government intervention makes the use of resources worse', 'the price of a product rises faster than incomes', 'there is excess supply in a market for a short time'],
         'Market failure means that the market, left alone, uses resources in a way that is not best for society: too much, too little or none of something. Making things worse by intervening is government failure, and a firm that closes may be a sign that the market is working.')
    for ex, ans, r_, why in [
            ('No private firm is willing to provide a sea wall, although the whole town would benefit from it.', 'Complete market failure, because there is a missing market', 1600, 'Nobody can be kept from the benefit, so nobody can be made to pay: the market provides none at all. A complete failure means a missing market, as with public goods.'),
            ('Private gyms exist, but fewer people join than would be best for society, because members ignore the savings to the health service.', 'Partial market failure, because too little is consumed', 1610, 'A market exists, but it provides the wrong quantity: partial market failure. The external benefit is ignored, so consumption is below the social optimum.')]:
        T.mc(MF, (r_, '2022 P1 Q11 as an item: that essay had the highest share of Level 3, so the distinction is accessible'), 'AQA 2022 P1 Q11 (MCQ shape)', ex + '\n\nWhich one of the following best describes this situation?', ans,
             [x for x in ['Complete market failure, because there is a missing market', 'Partial market failure, because too little is consumed', 'Partial market failure, because too much is consumed', 'Complete market failure, because the price is too high'] if x != ans], why)
    T.mc(MF, (1650, 'which is not a market failure: needs the idea applied to four cases'), 'AQA 2022 P1 Q11 (MCQ shape)', 'Which one of the following is not an example of market failure?',
         'A bad harvest raises the price of coffee', ['A dominant firm restricts output to raise its price', 'A factory\'s waste harms a fishing business downstream', 'Patients cannot judge whether a treatment is needed', 'Workers cannot afford to move to towns with vacancies'],
         'A higher price after a poor harvest is the market doing its job: rationing scarce coffee and rewarding growers who can supply more. The others are monopoly power, a negative externality, information failure and immobility, all of which misallocate resources.')
    T.mc(MF, (1620, 'inequality as a market failure is debated; spec 4.1.8.2 causes'), 'Spec 4.1.8.2 (MCQ shape)', 'A market is likely to lead to the over-production of a good when', 'part of the cost of making it falls on third parties',
         ['consumers are unaware of some of its benefits', 'it is non-rival and non-excludable', 'one firm supplies the whole market', 'using it benefits people other than the buyer'],
         'If producers do not pay the full cost, their private cost and so the price are too low, and too much is made. Unknown benefits, external benefits and monopoly power all lead to too little, and a public good to none.')
    # A*: monopoly and an external cost together. P = 60 - Q, MPC = 12, external cost e
    a, c, e = 60, 12, 24
    qc, qm, qs = a - c, F(a - c, 2), a - c - e
    assert qm == qs
    e2 = 16; qs2 = a - c - e2
    T.num(MF, (1960, 'two failures at once: monopoly output, competitive output and the social optimum all have to be found, then compared'), 'AQA 2023 P3 MCQ 20 (shape)',
          'The demand for a chemical is P = %d − Q, where Q is tonnes a day and P is the price (£). Each tonne costs its producer £%d to make and does £%d of damage to a river. There are no other costs or benefits.\n\nBy how many tonnes a day does the output of a single profit-maximising monopolist differ from the socially optimum output?' % (a, c, e2),
          abs(qs2 - qm), [qc - qs2, qc - qm, qs2, qm, 0], lambda v: num(v) + ' tonnes',
          'Social optimum: price equals marginal social cost, %d − Q = %d, so Q = %d. Monopoly: marginal revenue is %d − 2Q, set equal to £%d, so Q = %d. The monopolist makes %d tonnes too few. A competitive industry would make %d, which is %d too many. Two market failures can partly cancel out.'
          % (a, c + e2, qs2, a, c, qm, qs2 - qm, qc, qc - qs2))

    # =============================== PUBLIC GOODS ===============================
    T.mc(PG, (1560, 'the definition in full'), 'Nov 2021 P3 MCQ 08 (shape)', 'A pure public good is', 'non-rival and non-excludable', ['non-rival and excludable', 'provided free by the government', 'rival and excludable', 'rival and non-excludable'],
         'Non-rival: one person\'s use leaves no less for others. Non-excludable: nobody can be stopped from using it. Whether the government provides it is not part of the definition: state schools and hospitals are free but are not public goods.')
    T.mc(PG, (1590, 'Nov 2021 P3 Q8 twin'), 'Nov 2021 P3 MCQ 08', 'A village asks every household to give £20 towards a fireworks display on the green. Most people say that they will watch but do not pay. This is an example of', 'the free-rider problem',
         ['asymmetric information', 'diminishing marginal utility', 'the tragedy of the commons', 'the principle of diminishing returns'],
         'The display can be seen by everyone, so each household gains by letting others pay. If enough people do this there will be no display. In the tragedy of the commons the problem is overuse of a rival resource, not failure to pay for it.')
    T.mc(PG, (1580, '2025 P1 Q9: the 15 had its paper\'s highest mean; the NHS trap is documented'), 'AQA 2025 P1 Q09 (MCQ shape)', 'Which one of the following is the best example of a public good?', 'Street lighting', ['A National Health Service operation', 'A place at a state school', 'A public swimming pool', 'A subscription to a streaming service'],
         'Light from a street lamp reaches everyone who passes and is not used up. An operation, a school place and space in a pool are rival and people can be turned away: being paid for by the state does not make something a public good. Streaming is non-rival but excludable.')
    T.mc(PG, (1640, 'quasi-public goods, flagged in the spec map as due'), 'AQA 2025 P1 Q09 (MCQ shape)', 'A city park is open to all. On most days there is plenty of space, but on hot Sundays it is so full that visitors spoil each other\'s enjoyment. The park is best described as a', 'quasi-public good', ['demerit good', 'private good', 'pure public good', 'free good with no opportunity cost'],
         'On quiet days one more visitor harms nobody, so the park is non-rival; on hot Sundays it becomes rival. A good with public good features only some of the time, or only partly, is a quasi-public good. The land has other uses, so it does have an opportunity cost.')
    T.mc(PG, (1620, 'technology makes goods excludable (spec 4.1.8.3)'), 'Spec 4.1.8.3 (MCQ shape)', 'Satellite television signals reach every house, but only subscribers have the decoder needed to watch. The decoder has made the service', 'excludable but still non-rival', ['non-excludable but rival', 'rival and excludable', 'rival but still non-excludable', 'non-rival and non-excludable'],
         'One more viewer takes nothing from others, so the service is still non-rival. The decoder lets the firm shut out people who do not pay, so it is now excludable and can be sold in a market. This is how technology can turn a public good into something firms will supply.')
    T.mc(PG, (1660, 'commons separated from public goods by rivalry'), 'Nov 2021 P3 Q32 (MCQ shape)', 'Open-sea fish stocks are likely to be overused because fish in the open sea are', 'rival but non-excludable', ['excludable but non-rival', 'non-rival and non-excludable', 'rival and excludable', 'demerit goods'],
         'Each fish caught is one fewer for everyone else, so they are rival, but no one owns them and boats cannot be kept out. Each boat gains by taking more before others do: the tragedy of the commons. A public good is not used up, so it cannot be overused in this way.')
    T.mc(PG, (1650, 'why property rights solve the commons'), 'AQA 2022 P3 MCQ 07 (shape)', 'Which one of the following changes is most likely to prevent the tragedy of the commons on shared grazing land?', 'Giving one farmer ownership of all the land',
         ['Allowing more farmers to use the land', 'Paying farmers for each animal they graze', 'Raising the price of milk and beef', 'Telling farmers that the land is free to use'],
         'An owner bears the whole cost of worn-out land, so has a reason to limit the number of animals or charge others for access. The other changes give people a reason to put even more animals on land that nobody has to look after.')
    # A*: vertical sum of benefits
    mb = [('Asha', [40, 30, 18, 9, 3]), ('Ben', [26, 20, 14, 6, 2]), ('Cara', [15, 10, 6, 4, 1])]; mc = 35
    s = [sum(m[1][i] for m in mb) for i in range(5)]; best = sum(1 for v in s if v >= mc); alone = sum(1 for v in mb[0][1] if v >= mc)
    assert (best, alone) == (3, 1)
    T.num(PG, (1950, 'benefits of a non-rival good add up across people: an idea not taught as a rule, so has to be reasoned out'), 'AQA 2023 P3 MCQ 20 (shape)',
          'Three neighbours share a private road. Each new street lamp costs £%d a year and lights the road for all of them. The table shows the benefit that each neighbour gets from each extra lamp (£ a year).\n\n%s\n\nHow many lamps would maximise the neighbours\' total welfare?' % (mc, tab(['Lamp', 1, 2, 3, 4, 5], *[[n] + v for n, v in mb])),
          best, [alone, 0, 2, 4, 5], plain,
          'Light is non-rival, so one lamp benefits all three at once and the benefits are added: £%s. Lamps are worth having while this total is at least £%d, which is up to lamp %d. Left to themselves, Asha would buy %d and the others would free-ride, so the market provides too few.' % (', £'.join(str(v) for v in s), mc, best, alone))
    boats = [1, 2, 3, 4, 5, 6]; catch = [30, 56, 78, 92, 100, 102]; cost = 20
    avg = [F(t, n) for t, n in zip(catch, boats)]; mg = [catch[0]] + [y - x for x, y in zip(catch, catch[1:])]
    nm = max(n for n, v in zip(boats, avg) if v >= cost); ns = max(n for n, v in zip(boats, mg) if v >= cost)
    assert (nm, ns) == (5, 3)
    T.num(PG, (1970, 'average against marginal in a commons: each boat looks at the average catch and ignores what it takes from others'), 'Nov 2021 P3 Q32 (MCQ shape)',
          'Any boat may fish on a lake. The table shows the total weekly catch, which is shared equally between the boats. Fish sell for £1 a kilogram and it costs £%d a week to run a boat.\n\n%s\n\nBoats join as long as each one at least covers its costs. By how many does the number of boats exceed the number that would maximise the total profit from the lake?'
          % (cost, tab(['Boats'] + boats, ['Catch (kg)'] + catch)),
          nm - ns, [0, nm, ns, 1, 4], plain,
          'Each boat earns the average catch: %s kg. That covers £%d with up to %d boats. Total profit is greatest while an extra boat adds at least £%d: the extra catches are %s, so %d boats. The other %d join because they ignore the fall in everyone else\'s catch, which is an external cost.'
          % (', '.join(fmt(v, 1) for v in avg), cost, nm, cost, ', '.join(str(v) for v in mg), ns, nm - ns))

    # =============================== EXTERNALITIES ===============================
    names = ['A negative externality in consumption', 'A negative externality in production', 'A positive externality in consumption', 'A positive externality in production']
    pp = sketch([(line(20, 1, 6, 72), 'MPC'), (line(0, 1, 10, 84), 'MSC'), (line(100, -1, 10, 88), 'MPB = MSB', -14, 15)], 'Quantity', 'Costs and benefits', 'Marginal private cost, marginal social cost below it, and marginal private benefit equal to marginal social benefit')
    for f, ans, stem, r_, why in [(neg_cons(), 0, 'late-night bars', 1650, 'MSB lies below MPB: people outside the market lose when the product is consumed, for example neighbours kept awake. MPC equals MSC, so there is no externality in production.'),
                                  (pp, 3, 'honey', 1670, 'MSC lies below MPC: making the product lowers costs for others, here bees that pollinate nearby crops. A positive externality in production means that society\'s cost is less than the producer\'s, so the market makes too little.')]:
        T.mc(EX, (r_, 'Nov 2021 P3 Q3 twin: read which pair of curves has split'), 'Nov 2021 P3 MCQ 03', 'Figure 1 shows the market for %s.\n\nWhich externality does it show?' % stem, names[ans], [x for i, x in enumerate(names) if i != ans], why, f)
    f = neg_prod(guides=[(40, 60, 'Q1', 'P2'), (50, 50, 'Q2', 'P1')], pts=[(40, 60, 'E', -4, -8), (50, 50, 'G', 7, 4), (50, 70, 'F', 7, 9)], notes=())
    T.mc(EX, (1740, 'names the welfare loss triangle; the 2023 P1 Q3 report says it is often mis-drawn'), 'AQA 2023 P1 Q03 (MCQ shape)', 'Figure 1 shows the market for cement, whose production causes pollution.\n\nWhich area shows the loss of welfare in the free market?', 'EFG', ['P1P2EG', 'OQ1EP2', 'OQ2GP1', 'Q1Q2GE'],
         'The market produces Q2, where MPB equals MPC, but the social optimum is Q1. For every unit between Q1 and Q2 marginal social cost is above marginal social benefit, and the gap adds up to triangle EFG. It points at the social optimum, E.', f)
    f = pos_cons(guides=[(45, 45, 'Q1', 'P1'), (56, 56, 'Q2', 'P2')])
    T.mc(EX, (1600, 'market and social optimum read from the standard diagram'), 'AQA 2023 P3 MCQ 20 (shape)', 'Figure 1 shows the market for electric bicycles.\n\nWhich one of the following is correct?', 'The free market output is Q1 and the socially optimum output is Q2',
         ['The free market output is Q2 and the socially optimum output is Q1', 'The free market output is Q1 and there is over-consumption', 'The free market output is Q2 and there is a negative externality', 'The free market output and the socially optimum output are both Q2'],
         'Buyers and sellers look only at private benefits and costs: MPB = MPC at Q1. Society\'s best output is where MSB = MSC, at Q2. The product is under-consumed because buyers ignore the benefit to others, such as cleaner air and emptier roads.', f)
    for i, (prod, mpc, ext, msb, r_) in enumerate([('concrete blocks', [4, 6, 8, 10, 12, 14], [2, 2, 3, 3, 4, 4], [18, 15, 12, 10, 9, 8], 1700), ('dyed cloth', [5, 6, 8, 11, 15, 20], [1, 2, 3, 4, 5, 6], [22, 18, 15, 15, 15, 14], 1720)]):
        msc = [x + y for x, y in zip(mpc, ext)]; opt = max(k + 1 for k in range(6) if msb[k] >= msc[k]); mk = max(k + 1 for k in range(6) if msb[k] >= mpc[k])
        assert opt != mk
        T.num(EX, (r_, '2023 P3 Q20 as a table with one step more: social cost has to be built first'), 'AQA 2023 P3 MCQ 20', 'The table shows the marginal costs and benefits (£) of producing %s. There are no external benefits.\n\n%s\n\nHow many units would be produced at the social optimum?'
              % (prod, tab(['Unit', 1, 2, 3, 4, 5, 6], ['Private cost'] + mpc, ['External cost'] + ext, ['Benefit'] + msb)), opt, [mk, opt - 1, opt + 2 if opt + 2 != mk else 6, 6, 1], plain,
              'Marginal social cost = private + external cost: %s. Units are worth producing while the benefit is at least this, up to unit %d. The free market ignores the external cost and produces %d.' % (', '.join('£%d' % x for x in msc), opt, mk))
    T.mc(EX, (1580, 'example of a positive externality in production'), 'Nov 2021 P3 MCQ 03 (shape)', 'Which one of the following is an example of a positive externality in production?', 'A firm trains workers who later move to other firms',
         ['A firm cuts its average cost by growing larger', 'A firm pays a higher dividend to its shareholders', 'A neighbour enjoys the scent of someone\'s garden', 'A parent has a child vaccinated, which protects others'],
         'The other firms gain skills they did not pay for, so the benefit of production spills over to third parties. Vaccination and gardens give benefits to others from consumption. Lower average cost and dividends are private gains.')
    T.mc(EX, (1590, 'private against social cost: definition'), 'Spec 4.1.8.4 (MCQ shape)', 'The marginal social cost of a flight is equal to', 'its marginal private cost plus its marginal external cost',
         ['its marginal external cost minus its marginal private cost', 'the marginal external cost only', 'the price paid by the passengers', 'the total cost of the flight divided by the number of passengers'],
         'Social cost counts everyone: the airline\'s own costs, such as fuel and crew, plus costs to third parties such as noise and carbon emissions. The external cost is only the second part.')
    T.mc(EX, (1660, '2022 P3 Q7 twin turned to a different owner'), 'AQA 2022 P3 MCQ 07', 'A paint factory lets waste run into a lake that nobody owns. The government gives a fishing club the legal right to a clean lake. What is the most likely result?', 'The factory\'s private costs rise towards its social costs',
         ['The external cost of the waste rises', 'The factory\'s output rises to the social optimum', 'The fishing club has to pay the factory to cut its waste', 'The lake becomes a public good'],
         'With the right to clean water, the club can demand payment or take the factory to court. The factory now has to count the damage as a cost of its own, so it makes less paint and waste. If the factory had held the right, the club would have had to pay.')
    T.mc(EX, (1610, 'over-production because the price is too low'), 'AQA 2023 P1 Q03 (MCQ shape)', 'If the production of steel causes pollution, then in a free market the price of steel will be', 'too low, and too much steel will be produced',
         ['too high, and too little steel will be produced', 'too high, and too much steel will be produced', 'too low, and too little steel will be produced', 'equal to its marginal social cost'],
         'Steel makers set output using their own costs. The cost of pollution is left out, so the price is below marginal social cost, and the low price encourages buyers to use too much steel.')
    # linear external cost: Qd = a - P ; MPC = c + Q
    for i, (g, a, c, e, r_) in enumerate([('leather', 100, 20, 16, 1760), ('plastic toys', 90, 10, 20, 1770)]):
        qm = F(a - c, 2); qo = F(a - c - e, 2)
        T.num(EX, (r_, 'linear externality: set up two equations and compare; Level 2 maths'), 'AQA 2023 P3 MCQ 20 (shape)', 'For %s, marginal private benefit is %d − Q and marginal private cost is %d + Q, where Q is thousands of units a week and values are in £. Each unit causes external costs of £%d.\n\nBy how much does free market output exceed the socially optimum output?' % (g, a, c, e),
              qm - qo, [e, qo, qm, 0, F(e, 4)], lambda v: num(v) + ' thousand units',
              'Free market: %d − Q = %d + Q, so Q = %d. Social optimum: %d − Q = %d + Q + %d, so Q = %d. The excess is %d thousand. It is not %d thousand: as output falls the benefit of the last unit rises and its private cost falls, so a £%d gap closes after half as many units.' % (a, c, qm, a, c, e, qo, qm - qo, e, e))
    a, c, e = 120, 20, 20
    qm, qo = F(a - c, 2), F(a - c - e, 2)
    dwl = (qm - qo) * e / 2
    T.num(EX, (1940, 'size of the welfare loss: find both outputs, then the triangle, not the total external cost'), 'AQA 2023 P1 Q03 (MCQ shape)',
          'For a chemical, marginal private benefit is 120 − Q and marginal private cost is 20 + Q, where Q is tonnes a week and values are in £. Each tonne causes external costs of £20. There are no external benefits.\n\nWhat is the weekly loss of welfare in the free market?',
          dwl, [(qm - qo) * e, qm * e, qo * e, qm - qo, e], gbp0,
          'Free market output is %d tonnes; the social optimum, 120 − Q = 40 + Q, is %d. On the last tonne social cost exceeds benefit by £20, and on the %dth by nothing, so the loss is a triangle: ½ × %d × £20 = £%d. The total external cost, £%s, is larger, but most of those tonnes are worth more to society than they cost.'
          % (qm, qo, qo, qm - qo, dwl, num(qm * e)))
    # both externalities. MPB 80-Q, MPC 20+Q, external benefit 6, external cost 14
    a, c, eb, ec = 80, 20, 6, 14
    qm, qo = F(a - c, 2), F(a + eb - c - ec, 2)
    T.num(EX, (1920, 'two externalities on opposite sides: Nov 2021 P3 Q3 with numbers'), 'Nov 2021 P3 MCQ 03 (shape)',
          'Building new homes in a town has marginal private benefits of 80 − Q and marginal private costs of 20 + Q, where Q is homes a year and values are in £ thousand. Each home also brings external benefits of £6 thousand (more customers for local shops) and external costs of £14 thousand (lost countryside).\n\nCompared with the social optimum, the free market builds',
          qm - qo, [-(qm - qo), F(ec, 2), -F(eb, 2), F(ec + eb, 2)], lambda v: '%s too %s homes a year' % (num(abs(v)), 'many' if v > 0 else 'few'),
          'Free market: 80 − Q = 20 + Q gives %d. Social optimum: 86 − Q = 34 + Q gives %d. The market builds %d too many. External costs are larger than external benefits by £8 thousand a home, and half that gap is the difference in output.' % (qm, qo, qm - qo))

    # =============================== MERIT AND DEMERIT ===============================
    T.mc(MD, (1600, 'value judgement in classing goods: spec wording'), 'Spec 4.1.8.5 (MCQ shape)', 'Whether a product is a merit good or a demerit good depends on', 'a value judgement about how good or bad it is for people',
         ['how much the government spends on providing it', 'whether its demand is income elastic', 'whether it is rival and excludable', 'whether more than one firm supplies it'],
         'Calling something a merit good says that people ought to consume more of it than they choose to. That is a normative view: people disagree over opera, private schooling or alcohol. Rivalry and excludability define public goods.')
    T.mc(MD, (1610, '2020 P1 Q13 idea as an item'), 'Nov 2020 P1 Q13 (MCQ shape)', 'Demerit goods are over-consumed in a free market because consumers', 'underestimate the harm the goods do to them',
         ['cannot be excluded from using them', 'expect their prices to rise', 'know more about them than the sellers do', 'overestimate the harm the goods do to others'],
         'Imperfect information, or a focus on today\'s pleasure, makes the expected benefit look higher than it really is. They may also cause external costs, but the special feature of a demerit good is that the consumer\'s own judgement is mistaken.')
    f = sketch([(line(0, 1, 10, 86), 'MPC = MSC'), (line(84, -1, 6, 76), 'D1'), (line(108, -1, 16, 90), 'D2')], 'Quantity of dental check-ups', 'Costs and benefits', 'Supply of dental check-ups with a lower demand curve D1 and a higher demand curve D2', guides=[(42, 42, 'Q1', None), (54, 54, 'Q2', None)])
    T.mc(MD, (1680, 'information failure on a demand diagram: which curve is which'), 'AQA 2024 P1 Q09 (MCQ shape)', 'In Figure 1, one demand curve shows how many dental check-ups people actually choose. The other shows how many they would choose if they knew all the benefits to themselves. Check-ups are a merit good.\n\nWhich one of the following is correct?',
         'D1 is actual demand, and there is under-consumption of Q1Q2', ['D1 is actual demand, and there is over-consumption of Q1Q2', 'D2 is actual demand, and there is over-consumption of Q1Q2', 'D2 is actual demand, and there is under-consumption of Q1Q2', 'D2 is actual demand, and Q2 is the best output for society'],
         'People underestimate the benefits of a merit good, so what they actually demand, D1, is less than they would with full information, D2. They have Q1 check-ups when Q2 would be best for them, so consumption is too low by Q1Q2.', f)
    T.mc(MD, (1690, 'spec warning: not every externality good is a merit or demerit good'), 'Spec 4.1.8.5 (MCQ shape)', 'A student plays loud music. They know exactly how much they enjoy it, but it disturbs the neighbours. The music is best described as', 'causing a negative externality without being a demerit good',
         ['a demerit good without causing a negative externality', 'a merit good, because the student enjoys it', 'a public good, because the neighbours cannot avoid it', 'an example of asymmetric information'],
         'There is an external cost to the neighbours. But the student is not mistaken about what the music is worth to them, which is what makes something a demerit good. The two ideas often go together, as with smoking, but they are not the same.')
    T.mc(MD, (1590, 'merit good example with two reasons'), 'AQA 2024 P1 Q10 (MCQ shape)', 'Adult evening classes are often described as a merit good. Which one of the following is the best reason?', 'Adults may not realise how much they would gain from them',
         ['Colleges can keep out anyone who has not paid', 'Fewer adults attend when the price rises', 'One college provides most of the classes in each town', 'The classes are more expensive in some towns than others'],
         'A merit good is one that people undervalue, usually from a lack of information about its long-run benefits, so too little is bought. Exclusion, a downward-sloping demand curve and local monopoly could apply to any product.')
    # A*: information + externality. perceived MPB 60-Q, true +10, external +8, MPC=10+Q
    T.num(MD, (1950, 'separates the part of under-consumption due to poor information from the part due to the externality'), 'AQA 2024 P1 Q09 (MCQ shape)',
          'For a health check, the marginal benefit that people think they get is 60 − Q, where Q is thousands of checks a month and values are in £. The true benefit to each person is £12 higher than they think, and each check also gives £8 of benefits to other people. Marginal cost, private and social, is 10 + Q.\n\nIf people were given perfect information but nothing else changed, how far below the social optimum would the number of checks be?',
          4, [10, 6, 8, 0, 25], lambda v: num(v) + ' thousand',
          'Today: 60 − Q = 10 + Q gives 25 thousand. With perfect information: 72 − Q = 10 + Q gives 31 thousand. Social optimum: 80 − Q = 10 + Q gives 35 thousand. Information closes 6 of the 10 thousand gap; the other 4 thousand remains because people still ignore the £8 benefit to others.')

    # =============================== INFORMATION AND OTHER CAUSES ===============================
    T.mc(IN, (1600, 'Nov 2021 P3 Q11 twin'), 'Nov 2021 P3 MCQ 11', 'Buyers of old houses fear hidden damp that sellers know about but do not mention, so some of them decide not to buy at all. This is an example of market failure caused by', 'asymmetric information',
         ['a missing market', 'a negative externality', 'geographical immobility', 'monopoly power'],
         'One side, the seller, knows more than the other. Buyers who cannot tell a good house from a bad one hold back, so trades that would benefit both sides do not happen. No third party is harmed, so it is not an externality.')
    T.mc(IN, (1650, '2024 P1 Q9: many could not separate imperfect from asymmetric'), 'AQA 2024 P1 Q09 (MCQ shape)', 'Which one of the following is an example of imperfect information that is not asymmetric information?', 'Nobody yet knows the long-term effects of a new sweetener',
         ['A builder knows that a cheaper repair would work', 'A food company does not tell shoppers how much salt it adds', 'A worker knows how hard they work but the employer does not', 'An applicant for insurance hides an illness'],
         'Information is imperfect when facts are missing. It is asymmetric when one side of a deal has facts that the other does not. For the new sweetener, buyers and sellers are equally in the dark; in the other cases someone in the deal knows.')
    T.mc(IN, (1620, 'immobility as a market failure, 2022 P3 Q30 linked to allocation'), 'AQA 2022 P3 MCQ 30 (shape)', 'Factor immobility is a cause of market failure because it means that', 'resources stay unemployed although they are wanted elsewhere',
         ['consumers do not know the true quality of a product', 'firms can set a price above marginal cost', 'third parties bear some of the costs of production', 'workers move too often between jobs'],
         'If workers or capital cannot move to where demand has risen, the price signal does not work: shortages exist beside unemployed resources. That is a misallocation. The other answers describe information failure, monopoly power and externalities.')
    f = sketch([(line(90, -0.9, 6, 90), 'D = AR'), (line(90, -1.8, 6, 46), 'MR'), ([(6, 36), (92, 36)], 'MC')], 'Quantity', 'Price and cost', 'A monopoly with demand, marginal revenue and constant marginal cost',
               guides=[(30, 63, 'Q1', 'P1'), (60, 36, 'Q2', None)], pts=[(30, 63, 'E', 5, -5), (30, 36, 'F', -12, 14), (60, 36, 'G', 5, -6)])
    T.mc(IN, (1700, 'monopoly as market failure on a diagram: three sittings weak on surplus areas'), 'AQA 2024 P1 Q11 (MCQ shape)', 'Figure 1 shows a monopolist with constant marginal cost.\n\nWhich area shows the loss of welfare compared with a perfectly competitive market?', 'EFG', ['OQ1EP1', 'Q1Q2GE', 'Q1Q2GF'],
         'A competitive market would produce Q2, where price equals marginal cost. The monopolist stops at Q1. The units from Q1 to Q2 are worth more to consumers than they cost to make but are not produced: triangle EFG is lost to everyone. Monopoly profit is a transfer from consumers, not a loss to society.', f)
    T.mc(IN, (1640, 'monopoly power misallocates by restricting output'), 'AQA 2022 P1 Q11 (MCQ shape)', 'A town has only one supplier of broadband. Why may this lead to market failure?', 'Output is restricted, so too few resources go into broadband',
         ['Broadband becomes non-excludable, so nobody pays', 'Output is too high, so too many resources go into broadband', 'Price equals marginal cost, so the supplier makes a loss', 'The supplier\'s customers impose costs on third parties'],
         'With no rivals the firm can raise the price above marginal cost and sell less than consumers would like at a competitive price. Too little is produced: under-allocation of resources, the opposite of a negative externality.')
    T.mc(IN, (1610, 'signals that reduce asymmetric information'), 'Nov 2021 P3 MCQ 11 (shape)', 'Which one of the following is most likely to reduce asymmetric information in the market for second-hand phones?', 'Sellers offer a one-year guarantee',
         ['Buyers earn higher incomes', 'More buyers enter the market', 'New phones become more expensive', 'Sellers raise their prices together'],
         'Only a seller who believes the phone is sound can afford to promise free repairs, so the guarantee passes on private knowledge. The other changes affect demand or price but tell buyers nothing about quality.')
    vals = [900, 700, 500, 300]
    # sellers accept 80% of value? design unravel: buyers pay average of cars offered
    res = [800, 560, 380, 220]
    cur = list(range(4)); steps = []
    while True:
        p = F(sum(vals[i] for i in cur), len(cur)); steps.append((len(cur), p)); nxt = [i for i in cur if res[i] <= p]
        if nxt == cur: break
        cur = nxt
    assert [s_[0] for s_ in steps] == [4, 3, 2], steps
    T.num(IN, (1980, 'the market unravels in rounds: stopping after one round gives a neat wrong answer'), 'Nov 2021 P3 MCQ 11 (shape)',
          'Four used laptops are for sale. Each seller knows which laptop is theirs; buyers cannot tell them apart, so they will pay only the average value of the laptops on sale. Sellers withdraw if the price is below the least they will accept.\n\n%s\n\nHow many laptops are sold once no more sellers withdraw?'
          % tab(['Laptop', 'A', 'B', 'C', 'D'], ['Value (£)'] + vals, ['Accepts (£)'] + res),
          len(cur), [4, 3, 1, 0], plain,
          'With all four on sale buyers pay £%d, less than the £800 that A will accept, so A withdraws. The average falls to £%d, so B withdraws too. C and D then sell at £%d, which both accept. All four laptops are worth more to buyers than to sellers, so with full information all would be sold: asymmetric information has driven out the best ones.' % (steps[0][1], steps[1][1], steps[2][1]))

    # =============================== EXTRACT A PAIRS ===============================
    st = [F(x) for x in (12856, 11304, 8656, 6389, 5337, 3166)]
    f = chart('North-east Atlantic mackerel: weight of the adult stock at spawning time (thousand tonnes)', [2014, 2016, 2018, 2020, 2022, 2024], [('Stock', st)], 'Thousand tonnes', ymin=0, fmt_=lambda v: ('%d %03d' % divmod(int(v), 1000)) if v >= 1000 else '%d' % v, source='Source: International Council for the Exploration of the Sea, 2025')
    T.pair(PG, (1670, '01 one-step % fall (about 55% full marks); 02 needs rival and non-excludable tied to the data'), 'AQA 2024 P1 Q05–Q06 (shape)', 'Too many boats, too few fish',
           [table('Table 1: North-east Atlantic mackerel (thousand tonnes)', ['Year', '2018', '2020', '2022', '2024'], [['Advised limit', 551, 922, 795, 739], ['Sum of quotas', 998, '1 091', '1 188', 991], ['Catch', '1 024', '1 032', '1 047', 898]], source='Source: International Council for the Exploration of the Sea, 2025. Advised limit: the most that scientists said should be caught. Sum of quotas: the catches that each country set for its own boats, added up')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the mackerel stock between 2014 and 2024. Give your answer to one decimal place.',
           calc2(chg(st[0], st[-1]), '(3 166 − 12 856) ÷ 12 856 × 100 = %s%%' % fmt(pct(st[0], st[-1]), 3), 'the right method with a slip in rounding, or no minus sign and no word such as "fall"; the fall in tonnes (9 690 thousand) on its own scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that open-sea fishing may suffer from the tragedy of the commons.',
           ['Tragedy of the commons: a resource that is rival but non-excludable is overused, because each user takes the whole gain and shares the cost with everyone',
            'Figure 1: the stock fell from 12.9 million tonnes in 2014 to 3.2 million in 2024, about three-quarters',
            'Table 1: the catch was above the advised limit in every year shown, for example 1 047 against 795 thousand tonnes in 2022, which is about 32% too much',
            'The quotas that countries set for themselves added up to more than the advice every time: no single authority owns the stock, so each country takes a larger share',
            'A country that held back alone would lose income while the others caught the fish, so the external cost of overfishing is ignored',
            'Good answers add that a shared, enforced quota could help, and that other causes such as fewer young fish surviving may also have cut the stock'],
           'Real data, checked 24 Dec 2026: ICES advice on north-east Atlantic mackerel, September 2025 (stock, table 11; advice, quotas and catch, table 6).')
    f = chart('External costs of driving one more kilometre by car in London, 2030 (pence, 2010 prices)', ['Congestion', 'Accidents', 'Climate', 'Air quality', 'Noise', 'Road wear'], [('External cost', [F(x, 10) for x in (720, 37, 26, 7, 3, 1)])], 'Pence per kilometre', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(6)], source='Source: Department for Transport forecasts')
    T.pair(EX, (1710, '01 a share of a total that has to be added up first: six readings and the right base; 02 external costs explained from two sources'), 'AQA 2023 P1 Q01–Q02 (shape)', 'The full cost of a car journey',
           [table('Table 1: External cost of congestion in London (pence per kilometre, 2010 prices)', ['Year', '2030', '2035', '2040', '2045'], [['Cost', '72.0', '84.3', '97.3', '107.2']], source='Source: Department for Transport forecasts')], f,
           'Using the data in Extract A (Figure 1), calculate the cost of congestion as a percentage of the total external cost of driving one more kilometre. Give your answer to one decimal place.',
           calc2(fmt(safe(F(720, 794) * 100, 1), 1) + '%', 'total = 72.0 + 3.7 + 2.6 + 0.7 + 0.3 + 0.1 = 79.4p; 72.0 ÷ 79.4 × 100 = %s%%' % fmt(F(720, 794) * 100, 3), 'the right method with one slip in adding or rounding, or no % sign; dividing by the other five costs added together scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that car journeys in London cause negative externalities.',
           ['A negative externality is a cost to third parties that the person making the decision does not pay, so marginal social cost is above marginal private cost',
            'Figure 1: each extra kilometre costs other people about 79p, on top of what the driver pays for fuel and wear on the car',
            'Congestion is the largest part (72.0p): one more car slows everyone else on the road, and the driver ignores this',
            'Accidents (3.7p), climate (2.6p), air quality and noise harm people who may not be driving at all',
            'Table 1: the cost of congestion is forecast to rise from 72.0p to 107.2p by 2045 (%s), so the gap between social and private cost will widen' % chg(F(720), F(1072)),
            'Good answers explain why this leads to too many journeys, and may note that these are forecasts and that drivers already pay some of the cost through fuel duty or the congestion charge'],
           'Real data, checked 24 Dec 2026: Department for Transport, TAG Unit A5.4 Marginal External Costs, tables B2 and B3 (weighted averages for cars in London, forecasts).')
    yS = ['2022–23', '2023–24', '2024–25']
    f = chart('Money lost by players on online slot games in Great Britain (£ billion)', yS, [('Money lost', [F(32, 10), F(36, 10), F(42, 10)])], '£ billion', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v if v % 1 else '%d' % v, show=[(0, i) for i in range(3)], source='Source: Gambling Commission. Money lost: stakes minus winnings paid out')
    T.pair(MD, (1690, '01 two shares of a total and the change in percentage points (a unit error in 2022 P2 reports); 02 demerit good from data'), 'AQA 2023 P1 Q01–Q02 (shape)', 'Online slot games',
           [table('Table 1: Online gambling in Great Britain', ['Year', 'All casino games (£bn)', 'Patients who used slots (%)'], [['2022–23', '4.0', 38], ['2023–24', '4.4', 41], ['2024–25', '5.0', 46]], source='Source: Gambling Commission; GambleAware. All casino games: money lost on every kind of online casino game, slots included. Patients: people in treatment for gambling who had played slots online')], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate the change in online slots as a share of the money lost on all online casino games between 2022–23 and 2024–25.',
           calc2('+4 percentage points', '2022–23: 3.2 ÷ 4.0 = 80%; 2024–25: 4.2 ÷ 5.0 = 84%; 84 − 80 = 4 percentage points', 'both shares right without the change; OR 4 given as %'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that online slot games may be a demerit good.',
           ['A demerit good is over-consumed because people underestimate the harm it does them; calling it one is a value judgement',
            'Figure 1: players lost £4.2 billion on online slots in 2024–25, up from £3.2 billion two years before (%s), so consumption is large and growing' % chg(F(32), F(42)).replace('31.2', '31.3'),
            'Table 1: 46% of people in treatment for gambling had played slots online, up from 38%. They have found out about the harm only after it happened',
            'This suggests imperfect information: when people start to play, they do not expect to lose control, so they buy more than they would if they knew',
            'There may also be external costs to families, employers and health services',
            'Good answers note the limits: most players never need treatment, more people may now know that help exists, and some of the rise in money lost is inflation'],
           'Real data, checked 24 Dec 2026: Gambling Commission industry statistics for the three years to March 2025; GambleAware statistics on treatment in Great Britain, 2024–25.')
    f = chart('Total spending by UK employers on training staff (£ billion, 2024 prices)', [2011, 2017, 2022, 2024], [('Spending', [F(651, 10), F(639, 10), F(59), F(53)])], '£ billion', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 1), (0, 2)], source='Source: Department for Education, Employer Skills Survey 2024')
    T.pair(MF, (1700, '01 a total divided by a sum per head in two years, then the change: units; 02 under-provision of training from data'), 'AQA 2022 P1 Q01–Q02 (shape)', 'Who will train the workers?',
           [table('Table 1: Employers and training in the UK', ['Year', 'Employers that train (%)', 'Spending per employee (£)', 'Vacancies short of skills (%)'], [['2017', 66, '–', 22], ['2022', 60, '1 960', 36], ['2024', 59, '1 700', 27]], source='Source: Department for Education, Employer Skills Survey 2024. Spending in 2024 prices. Vacancies short of skills: hard to fill because applicants lack skills')], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate the change in the total number of employees between 2022 and 2024. Give your answer in millions to one decimal place.',
           calc2('+1.1 million (a rise of 1.1 million)', 'employees = total spending ÷ spending per employee: 2022 = £59.0bn ÷ £1 960 = 30.10m; 2024 = £53.0bn ÷ £1 700 = 31.18m; change = 1.07m', 'the right method with one slip in rounding or units; OR both numbers of employees without the change'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the market may provide too little training.',
           ['Market failure is a misallocation of resources; here a partial failure, because training happens but in too small a quantity',
            'Training has positive externalities: rivals gain when trained staff move to them, and the firm that paid does not get the whole benefit, so firms spend less than is best for society',
            'Figure 1: real spending on training fell from £65.1 billion in 2011 to £53.0 billion in 2024 (%s)' % chg(F(651), F(530)),
            'Table 1: the share of employers that train fell from 66% in 2017 to 59% in 2024, and spending per employee from £1 960 to £1 700 in two years',
            'More than a quarter of vacancies in 2024 (27%) were hard to fill because applicants lacked skills: a sign that too few people are being trained',
            'Good answers add that other causes are possible, such as higher costs or cheaper online training, and that too little means below the social optimum'],
           'Real data, checked 24 Dec 2026: Department for Education, Employer Skills Survey 2024.')

    # =============================== NINE-MARKERS ===============================
    T.nine(EX, (1760, '2018 P1 Q9 and 2023 P1 Q3 shape: the right externality diagram is what separates levels'), 'AQA 2023 P1 Q03 (shape)', 'Cheap flights, noisy nights',
           '''Around 60 000 people live under the flight path of a fast-growing regional airport. Ten years ago the last plane landed before eleven; now cargo and holiday flights arrive until four in the morning.
           Doctors in the area link broken sleep to stress and heart disease, and two primary schools have fitted thicker windows at their own expense. The airlines point out that their fares have never been lower, and that every flight they run is full.''',
           'their fares have never been lower', 'With the help of a diagram, explain why the market for air travel may lead to an inefficient allocation of resources.',
           'negative externality in production: MSC above MPC, MPB = MSB; market output Q1 above the social optimum Q2; triangle of welfare loss between Q2 and Q1 pointing at the optimum',
           ['Market failure: the free market does not give the output that is best for society',
            'Third parties bear costs that the airline does not pay: lost sleep and poor health ([[stress and heart disease]]), and schools\' spending ([[at their own expense]])',
            'So marginal social cost is above marginal private cost. Carbon emissions add a wider external cost',
            'Airlines set output where MPB = MPC. The price is too low because it leaves out these costs ([[their fares have never been lower]])',
            'Output is above the social optimum, where MSB = MSC: over-production and over-consumption',
            'The welfare loss is the sum of the gaps between MSC and MSB on the extra flights',
            'A flight that is full and profitable may still be a bad use of resources: private and social benefit differ',
            'A consumption externality diagram, with MSB below MPB, is also acceptable if it is explained'])
    T.nine(PG, (1780, 'commons and missing property rights with a diagram; seen only inside a Paper 3 investigation'), 'Nov 2021 P3 Q32 (shape)', 'Water under the fields',
           '''In a dry farming region hundreds of growers pump water from the same underground store. No one owns it, no one records how much is taken, and the water costs nothing beyond the electricity for the pump.
           The water level has dropped by eleven metres in fifteen years. Each season farmers drill deeper and buy stronger pumps. 'If I leave it in the ground, my neighbour will have it,' said one. Hydrologists expect some wells to run dry within ten years.''',
           'If I leave it in the ground, my neighbour will have it', 'With the help of a diagram, explain why a resource that nobody owns is likely to be overused.',
           'negative externality in production: each farmer sees only MPC (electricity), while MSC includes the lower water level for everyone; use is Q1 and the best level is Q2',
           ['The water is rival, since what one farmer pumps is not there for another, but non-excludable because [[No one owns it]]',
            'Each farmer gets the whole benefit of the water pumped, while the cost of a lower water level is shared by all',
            'So MPC ([[nothing beyond the electricity]]) is below MSC, and more is pumped than is best for all the farmers together',
            'It is rational for each to pump fast, because saving water only leaves more for others ([[my neighbour will have it]]): the tragedy of the commons',
            'Higher costs follow for everyone ([[drill deeper and buy stronger pumps]]), and future farmers lose the resource',
            'With property rights an owner would count the future value of the water, and could charge for it or limit it',
            'Good answers explain the clash between what is rational for one farmer and what is best for the group'])
    T.nine(IN, (1790, '2024 P1 Q9: many could not link information failure to market failure; here with a diagram'), 'AQA 2024 P1 Q09 (shape)', 'New teeth at any price',
           '''A growing number of young adults buy a 'smile makeover' seen on social media. Healthy teeth are filed down to pegs and covered with crowns. Clinics' advertisements show the result on the first day.
           Fewer mention that crowns have to be replaced every ten to fifteen years, or that some patients end up with nerve damage. Dentists who refuse to do the treatment say that patients arrive with their minds made up. 'They ask about the colour,' said one. 'They never ask what happens at forty.' ''',
           'Fewer mention that crowns have to be replaced every ten to fifteen years', 'With the help of a diagram, explain how information failure may lead to over-consumption.',
           'demand with poor information (D1) lies to the right of demand with full information (D2); consumption is Q1 when Q2 would be best for consumers. MPB above the true benefit on an externality-style diagram is also credited',
           ['Imperfect information: buyers lack facts they need. Asymmetric information: the clinic knows about the risks and the patient does not',
            'Patients see only the benefit ([[the result on the first day]]) and underestimate later costs ([[nerve damage]])',
            'So the benefit they expect is above the true benefit, and demand is further right than it would be with full information',
            'Too many treatments are bought: resources go into them that would be better used elsewhere, which is a market failure',
            'Sellers gain from the gap in knowledge, so they have no reason to close it',
            'Present bias makes it worse: costs far in the future are given little weight ([[They never ask what happens at forty]])',
            'Good answers link the information gap to the wrong quantity, and do not stop at "people do not know"'])
    T.nine(MD, (1730, 'positive externality and merit good diagram; both causes credited'), 'AQA 2022 P1 Q10 (shape)', 'Learning to swim',
           '''Nearly a third of eleven-year-olds in one city cannot swim 25 metres. Lessons cost more than £8 each, and several council pools have closed. Parents who never learned are the least likely to book lessons for their children.
           Those who do learn tend to keep exercising as adults and need less treatment for heart problems. Lifeboat crews say that every confident swimmer is one fewer rescue. 'Nobody thinks about that when they look at the price list,' said a pool manager.''',
           'Nobody thinks about that when they look at the price list', 'With the help of a diagram, explain why swimming lessons are likely to be under-consumed in a free market.',
           'positive externality in consumption: MSB above MPB, MPC = MSC; market quantity Q1 below the social optimum Q2; welfare loss triangle between them',
           ['A merit good is one that people undervalue; swimming lessons also give benefits to third parties',
            'External benefits: lower spending on health care ([[less treatment for heart problems]]) and fewer rescues ([[one fewer rescue]]), so MSB is above MPB',
            'Families decide on private costs and benefits only, so Q1 is below Q2, where MSB = MSC',
            'Information failure: parents who cannot swim may not know the long-run benefits ([[Parents who never learned]]), so MPB itself is too low',
            'Price and low income add to the problem, but low income alone is a matter of distribution and not of an externality',
            'Welfare loss: lessons between Q1 and Q2 would be worth more to society than they cost',
            'Good answers keep the two reasons apart: benefits to others that are ignored, and benefits to the child that are not known'])

    # =============================== ESSAYS ===============================
    T.essay(PM, (1920, '15 is the 2022 P1 Q9 twin (lowest mean of its paper); 25 extends the price mechanism to a new area, which has never been set'), 'AQA 2022 P1 Q09 (15 shape); spec 4.1.8.1', ('09', '10'),
            'Thousands of people in the UK are waiting for a kidney. Donors, living or dead, are not paid: buying and selling organs is illegal. A few economists argue that a legal, regulated market would end the shortage, as it does for almost everything else that people want. Many doctors and patients find the idea repugnant.',
            'Explain how the price mechanism allocates scarce resources between different uses.',
            ['Scarcity means that choices have to be made; in a market economy prices make them, without a central plan',
             'Rationing: a higher price discourages buyers until the quantity wanted equals the quantity available',
             'Signalling: a change in price tells consumers and producers that conditions have changed',
             'Incentive: higher prices raise profits, which rewards firms that move resources into the market; losses drive resources out',
             'Diagram: demand shifts right, excess demand at the old price, price and quantity rise to a new equilibrium',
             'A linked market, such as labour or land, moves too: derived demand raises wages in the growing industry',
             'Worked example: a switch from petrol to electric cars pulls lithium, engineers and factory space into batteries and out of engines',
             'Good answers keep the three functions apart and follow one example through from consumers to factors of production'],
            'Assess the view that markets should be allowed to operate in new areas such as the supply of human organs.',
            ['Explain what extending the price mechanism means: things now given, shared or rationed by queue would be bought and sold',
                  'At a legal maximum price of zero there is excess demand for kidneys (diagram). A price would raise the quantity supplied and end or cut the queue',
                  'Benefits: lives saved, less spending on dialysis, donors rewarded, and an illegal and unsafe trade undercut',
                  'Consumer sovereignty and voluntary exchange: both sides gain or they would not trade',
                  'Against: ability to pay replaces need. The poor would supply the organs and the rich receive them, unless the state is the only buyer',
                  'Information failure: donors may underestimate the risk to their health, and hide illness from buyers',
                  'Paying may crowd out altruism: some who give free would stop, so supply may rise by less than expected',
                  'Ethical limits: some economists argue that putting a price on a thing changes its value. This is a value judgement, but it affects policy',
                  'Other new areas differ: road space, water, carbon emissions and school places raise fewer objections, and prices can improve efficiency there',
                  "Alternatives: presumed consent (opting out), paired exchanges, paying donors' costs",
                  'Regulation can deal with some problems, but at a cost and with a risk of government failure',
                  'Evaluation: depends on elasticity of supply, on how the market is designed and on which area is considered. The case is stronger where goods are not essential to life and information is good',
                  'Examples: Iran is the only country with a legal, paid market for kidneys, and its waiting list is short, but most sellers are poor; England presumes consent to donation after death since 2020; paid blood plasma from the USA supplies much of the world',
                  'An overall assessment of whether markets should be allowed to operate in new areas'],
            'Checked 23 Dec 2026: paying for organs is illegal in the UK (Human Tissue Act 2004). England moved to presumed consent, with a right to opt out, in May 2020.')
    T.essay(PG, (1910, '15 twins 2025 P1 Q9 with technology added; the 25 needs public goods theory applied to a real funding choice with a qualifier'), 'AQA 2025 P1 Q09–Q10 (shape)', ('11', '12'),
            'When radio began, nobody could be stopped from listening, so in the UK it was paid for by a licence fee. Today almost all television can be locked behind a password. Streaming services earn billions of pounds from subscriptions, while the number of households paying the television licence falls each year. The government is considering how the BBC should be paid for after its current charter ends in 2027.',
            'Explain, with examples, how changes in technology can affect whether a good is a public good, a quasi-public good or a private good.',
            ['Private good: rival and excludable (a sandwich). Public good: non-rival and non-excludable (a warning siren)',
             'Quasi-public goods have these features only partly or some of the time: roads, parks, beaches',
             'Non-excludability causes free-riding, so private firms cannot make people pay and a missing market results',
             'Technology can make exclusion possible or cheap: encryption for television, electronic tolls for roads, apps that unlock bicycles',
             'The good may still be non-rival: one more viewer costs nothing. So a price keeps out people who could have watched at no cost to anyone',
             'Technology can also work the other way: easy copying of music and films made them harder to exclude people from',
             'Roads: number-plate cameras make tolls cheap to collect, but a crowded road is rival anyway',
             'Good answers use both features for each example and show what the change means for whether a market can supply the good'],
            'Assess the view that broadcasting no longer needs public funding, because technology now allows viewers to be charged.',
            ['The old case: broadcasting was a public good, so a market would not supply it. Encryption removes non-excludability, so subscriptions work, as streaming firms show',
                  'For the view: people pay only for what they watch; competition gives an incentive to innovate and cut costs; the licence fee is a flat charge that takes a larger share of low incomes',
                  'Against: broadcasting is still non-rival. The marginal cost of another viewer is about zero, so any price above zero shuts out viewers who would have gained: allocative inefficiency',
                  "Merit good argument: news, education and children's programmes may be undervalued by viewers",
                  'Positive externalities: an informed public, shared national events, training for the wider creative industry',
                  "A subscription service would aim at those able to pay; adverts are another option, but may lead to programmes for the largest audiences and reduce rivals' income",
                  'Monopoly and concentration: a few global streaming firms could dominate',
                  'Middle ways: public money only for programmes that the market will not make, paid from general tax or a household charge; a basic free service with paid extras',
                  'Government failure: a broadcaster paid by the state may face political pressure; a protected income can weaken cost control',
                  'Evaluation: excludability removes one reason for public funding but leaves others. The answer depends on how large the external benefits are, and on what the market would fail to provide',
                  "Examples: Netflix and Disney+ show that viewers can be excluded and charged; France ended its television licence fee in 2022 and pays from general taxes; BBC local radio and children's programmes have few commercial rivals",
                  'An overall assessment of whether broadcasting still needs public funding'],
            'Checked 23 Dec 2026: the BBC\'s Royal Charter runs to 31 December 2027. Recheck if a new funding model is announced.')
    T.essay(MF, (1880, '15 on two named causes; 25 asks for a judgement between causes of market failure, not policies: a less rehearsed task'), 'AQA 2022 P1 Q11 (shape)', ('13', '14'),
            'A shirt that costs £4 may have used 2 700 litres of water, much of it polluted by dye. The buyer may not know this, may not care, or may not be told. A few very large online firms now sell a growing share of the clothes bought in the UK, and most of what they sell is thrown away within a few years. Economists disagree about which market failure matters most.',
            'Explain how negative externalities and imperfect information can each cause market failure in the market for clothing.',
            ['Market failure: resources are misallocated in a free market; here too many clothes are made and bought',
             'Negative externality in production: dye in rivers, water use, carbon emissions. MSC above MPC; output is above the social optimum (diagram)',
             'Negative externality in consumption: waste sent to landfill or shipped abroad, plastic fibres from washing',
             'The low price leaves these costs out, so it gives the wrong signal and the wrong incentive',
             'Imperfect information: buyers do not know how a shirt was made or how long it will last, so they overvalue it. Demand is further right than with full information (diagram)',
             'Asymmetric information: the seller knows more than the buyer, and vague claims such as "eco" make it worse',
             'The two differ: with perfect information a selfish buyer would still ignore the harm to others',
             'Good answers explain each separately, with its own route to over-consumption'],
            'Evaluate the view that negative externalities are the most serious cause of market failure in modern economies.',
            ['Set out the main causes: externalities, public goods, merit and demerit goods, information failure, monopoly power, factor immobility, and (some argue) inequality',
                  '"Serious" could mean the size of the welfare loss, how many markets are affected, or how hard the failure is to correct',
                  'For: climate change affects everyone and future generations; the damage may be irreversible; the atmosphere is a global commons that no single government can protect; air pollution shortens lives',
                  'Against: public goods are a complete failure. Without defence, law and flood protection other markets could not work at all',
                  'Information failure is spreading as products become more complex and are sold online: finance, health, data. It also makes externalities worse',
                  'Monopoly power: a few technology firms can restrict choice and gather information about consumers; but large firms may also innovate and have low costs',
                  'Immobility leaves whole regions with lasting unemployment, a cost seen in the macroeconomy',
                  'Inequality: markets answer to money and not need, though whether this is a market failure is debated',
                  'Some externalities are small, or can be settled by private bargaining when property rights are clear',
                  'The causes overlap in most real markets: clothing has externalities, poor information and dominant sellers together',
                  'Evaluation: on a global and long-run view external costs of carbon are probably largest, but the answer depends on the country, the time scale and the criterion chosen',
                  'Examples: the Stern Review (2006) called climate change the greatest market failure the world has seen; the collapse of Lehman Brothers in 2008 shows information failure and moral hazard; UK water companies show monopoly power together with pollution',
                  'Government failure: taxes on external costs may be set at the wrong level or moved abroad, so a serious failure is not always one that government can correct',
                  'An overall assessment of whether negative externalities are the most serious cause of market failure'],
            'The figure of about 2 700 litres of water for a cotton shirt is a widely quoted estimate (WWF); treat it as an order of magnitude.')

    # =============================== CONTEXTS ===============================
    y = list(range(2016, 2026))
    ph = [F(x) for x in (52, 55, 61, 66, 72, 81, 90, 98, 109, 117)]; vis = [F(x) for x in (840, 835, 822, 790, 810, 731, 668, 607, 552, 498)]
    f1 = chart('Phosphate in the River Arden (micrograms per litre) and chicken farms in its valley (number), 2016 to 2025', y, [('Phosphate', ph), ('Chicken farms', [F(x) for x in (34, 38, 43, 49, 56, 63, 70, 74, 79, 82)])], 'Micrograms per litre; farms', ymin=0, fmt_=lambda v: '%d' % v, half=True)
    f2 = chart('Visitors to the Arden valley, 2016 to 2025 (thousands)', y, [('Visitors', vis)], 'Thousands', kind='bar', fmt_=lambda v: '%d' % v, fig=2, half=True)
    c01 = safe(pct(ph[0], ph[-1]), 1)
    T.context(EX, (1850, '01 one-step % rise; 03 production externality diagram (2023 P1 Q3); 04 a market-or-state 25 with property rights'), 'AQA 2023 P1 Q01–Q04 (shape)', 'The green river', [f1, f2],
              ('Cheap chicken, dead water', ["The Arden was once famous for salmon. In summer it now turns the colour of pea soup, as thick algae feed on phosphate washed from the fields and choke the plants and fish beneath. Anglers who used to book a year ahead have stopped coming, two canoe-hire firms have closed, and the council has put up signs warning swimmers to keep out.",
                                             "Upstream, the number of large chicken farms has more than doubled in ten years. Together they house over twenty million birds. The birds produce far more manure than the valley's soil can absorb, but spreading it on nearby land is the cheapest way to get rid of it. The farms supply supermarkets on tight contracts, and shoppers have come to expect a whole chicken for less than the price of a coffee and a sandwich.",
                                             "Farming is not the only source. The water company's treatment works also release phosphate, and in heavy rain untreated sewage is let into the river to stop pipes from flooding homes. 'Everyone takes something from this river and nobody is asked to pay for it,' said a retired river keeper. The chicken industry replies that it employs four thousand people locally and breaks no law."]),
              ('Whose river is it?', ["Campaigners want a ban on new chicken farms, a tax on every bird and fines large enough to hurt. They argue that a river, once dead, may take decades to recover, and that the visitors it used to attract supported more small businesses than the farms do. Some would go further and give the river legal rights of its own, so that people acting for it could take polluters to court.",
                                   "Others think that the parties can sort it out for themselves. One supermarket has offered to pay farmers a little more if they send their manure to other counties, where crop growers want it as fertiliser. A plant that turns manure into gas is planned. If the river had a clear owner, say some economists, that owner would charge anyone who polluted it, and the farms would soon find cleaner methods.",
                                   "The government agency in charge has fewer inspectors than it did ten years ago and has never fined a farm in the valley. It says that proving which farm caused which patch of algae is almost impossible. Farmers warn that if rules are too strict, production will simply move abroad, to places where nobody checks at all. 'Consumers could end this tomorrow by paying the true price,' said one farmer, 'but they never will.'"]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in phosphate in the River Arden between 2016 and 2025. Give your answer to one decimal place.',
              calc2(fmt(c01, 1, True) + '%', '(117 − 52) ÷ 52 × 100 = %s%%' % fmt(pct(ph[0], ph[-1]), 3), 'the right method with a slip in rounding, or 2025 as the base (55.6%); the rise in micrograms (65) on its own scores 0'),
              'Explain how the data in Extract A show that chicken farming may have imposed costs on other businesses.',
              ['External costs: costs that fall on third parties, here tourism firms that do not produce or buy chicken',
               'Figure 1: farms rose from 34 to 82 and phosphate rose from 52 to 117 micrograms per litre; the two rose together every year',
               'Figure 2: visitors fell from 840 000 to 498 000 (%s), with most of the fall after 2020 when phosphate rose fastest' % chg(vis[0], vis[-1]),
               'Fewer visitors means less income for anglers\' guides, hotels and boat hire',
               'So the social cost of chicken is above the private cost that farms and shoppers pay',
               'Good answers note that moving together does not prove the cause: other pollution, travel costs or other attractions could also explain fewer visitors'],
              ('B', 'Everyone takes something from this river and nobody is asked to pay for it', 'With the help of a diagram, explain why the production of cheap chicken may lead to market failure.'),
              ['Diagram: negative externality in production: MSC above MPC, MPB = MSB; the market produces Q1 at P1, above the social optimum Q2 at P2; welfare loss triangle',
               'Market failure: a misallocation of resources, here too much chicken',
               'Farms choose the lowest private cost ([[B:spreading it on nearby land is the cheapest way]]) and ignore the damage downstream',
               'External costs: dead fish, lost tourism ([[B:two canoe-hire firms have closed]]), no swimming',
               'The price shoppers pay leaves these out, so it is too low and too much is bought',
               'Missing property rights: the river is a common resource, so no one charges polluters ([[B:nobody is asked to pay for it]])',
               'Information failure adds to it if shoppers do not know the effect of what they buy',
               'Good answers explain why the market gives Q1 and why Q2 would be better, and use the case'],
              ('C', 'the parties can sort it out for themselves', 'Using the data in the extracts and your knowledge of economics, evaluate the view that environmental damage such as river pollution is best solved by market forces and not by government intervention.'),
              ['Definitions: externality, property rights, market forces, government failure',
                  'Context: phosphate more than doubled in nine years and visitors fell by about 40% (Extract A)',
                  'For market forces: consumers and supermarkets can reward cleaner farms ([[C:pay farmers a little more]]); waste has a value elsewhere, so there is a profit in moving it ([[C:turns manure into gas]])',
                  "Property rights: an owner of the river would charge polluters or take them to court, which brings the external cost into farms' own costs. The state has to create and enforce the right, so this is a mixed solution",
                  'Against: many polluters and many victims make bargaining costly; it is hard to prove who caused what ([[C:which patch of algae]]); victims free-ride on each other',
                  'Voluntary schemes rely on shoppers who say they care but buy on price ([[C:but they never will]])',
                  'Tax on birds: raises MPC towards MSC (diagram), raises revenue and leaves farms to choose; but the right rate is hard to find, and demand for chicken may be price inelastic',
                  'Regulation and bans: certain and quick to understand, and suited to damage that may be permanent ([[C:may take decades to recover]]); but blunt, and useless without inspectors ([[C:has never fined a farm]])',
                  'Government failure: poor information, capture by a large local employer, output and pollution moving abroad ([[C:where nobody checks at all]])',
                  'Equity: cheap chicken matters most to low-income households; jobs are concentrated locally',
                  'Evaluation: market solutions work when parties are few and rights are clear; with many sources and lasting harm the state is needed at least to set the limits, while markets find the cheapest way to meet them',
                  'Examples: Thames Water was fined a record £122.7 million in 2025 for sewage and dividend breaches; New York City pays farmers upstream to keep its water clean, a bargain like the ones Coase described; storm overflows in England spilled 291,492 times in 2025',
                  'An overall assessment of whether river pollution is best solved by market forces'],
              'The River Arden here is illustrative, but the pattern (phosphate from poultry units and sewage, algal growth, falling tourism) follows public reports on real UK rivers. Checked 23 Dec 2026: the Environment Agency recorded 291 492 storm overflow spills in England in 2025, 35% fewer than in 2024, mostly because the year was dry.')

    yv = ['2015–16', '2016–17', '2023–24', '2024–25', '2025–26']   # the years whose values UKHSA states in its reports
    up = [F(x, 10) for x in (919, 916, 889, 889, 879)]; cs = [F(x) for x in (526, 265, 968, 797, 79, 2, 53, 367, 2911, 958)]
    f1 = chart('Two-year-olds vaccinated against measles in England, years to March, 2015–16 to 2025–26 (%)', yv, [('Vaccinated', up)], 'Per cent', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(5)], half=True, source='Source: UK Health Security Agency')
    f2 = chart('Confirmed measles cases in England, 2016 to 2025', y, [('Cases', cs)], 'Number of cases', kind='bar', fmt_=lambda v: ('%d %03d' % divmod(int(v), 1000)) if v >= 1000 else '%d' % v, fig=2, half=True, show=[(0, i) for i in range(10)], source='Source: UK Health Security Agency')
    births = 600000; n0, n1 = (int((100 - up[k]) * births / 100) for k in (1, -1)); assert (n0, n1) == (50400, 72600)
    T.context(MD, (1870, '01 a difference of two percentages turned into children, which needs a new method; 03 positive consumption externality; 04 information against compulsion'), 'AQA 2024 P1 Q09–Q10 (context shape)', 'The missing jabs', [f1, f2],
              ('Why parents wait', ["Measles is one of the most infectious diseases known. A child who catches it can pass it to nine out of ten people nearby who are not protected. Two doses of a vaccine that has been used for over fifty years stop almost every case. In the UK the vaccine is free, yet the share of children who receive it has slipped for most of the past decade.",
                                   "When about 95% of people are vaccinated, the disease cannot spread. That protects babies who are too young for the jab and patients whose illness makes it unsafe for them. Doctors call this herd immunity. Few parents have heard of it, and fewer still would give it as their reason for booking an appointment.",
                                   "The causes of the fall are disputed. Some parents have read false claims online that the vaccine is dangerous. Many more simply find it hard to get an appointment, or to take time off work for one. And because the vaccine worked so well, most young parents have never seen a child with measles. 'They can imagine the side effects because someone has described them,' said a health visitor. 'Nobody has described the disease.'"]),
              ('Persuade or compel?', ["Several countries, including France and Italy, do not leave the choice to parents. Children there must normally be vaccinated before they can start nursery or school. Uptake rose after the rules were tightened. In Australia, some family benefits are stopped if a child's vaccinations are not up to date.",
                                    "Many British doctors are against copying them. They fear that force would turn worried parents into determined opponents, and that children shut out of nursery would be those who most need to be there. They point to cheaper steps that have worked in parts of England: text reminders, evening clinics, and jabs offered at nurseries, in mosques and at supermarkets. Trained local volunteers who speak the parents' language have been especially effective.",
                                    "Some economists say that both sides miss the point. A family that skips the jab enjoys the protection paid for by the small risk and trouble that others have taken. As long as that is so, they argue, information alone will never be enough. An outbreak is expensive as well as dangerous: tracing the contacts of a single case takes days of work, and one in five unvaccinated people who catch measles may need a hospital bed."]),
              'Assume that there were 600 000 two-year-olds in England in each year. Using the data in Extract A (Figure 1), calculate the change between 2016–17 and 2025–26 in the number of two-year-olds who were not vaccinated.',
              calc2('+22 200 children (a rise of 22 200)', '8.4% × 600 000 = 50 400; 12.1% × 600 000 = 72 600; 72 600 − 50 400 = 22 200 (or 3.7% × 600 000)', 'the right method with one slip; OR the correct percentage point change (3.7) without turning it into children'),
              'Explain how the data in Extract A show that the fall in vaccination may have had costs for society.',
              ['Vaccination gives external benefits: it protects others as well as the child. When uptake falls these benefits are lost',
               'Figure 1: the share vaccinated fell from 91.9% to 87.9% in ten years, further below the level of about 95% that stops measles spreading',
               'Figure 2: there were 2 911 cases in 2024 and 958 in 2025, against 526 in 2016',
               'Costs: illness, hospital care paid for by taxpayers, parents\' lost earnings, time spent tracing contacts',
               'Cases do not rise in step with uptake: there were only 2 in 2021, when people met less, so a small fall in uptake can matter little until an outbreak starts',
               'Good answers use both figures and note that cases measure harm only partly'],
              ('B', 'Few parents have heard of it', 'With the help of a diagram, explain why vaccinations are likely to be under-consumed if the decision is left to individuals.'),
              ['Diagram: positive externality in consumption: MSB above MPB, MPC = MSC; Q1 chosen, Q2 the social optimum; welfare loss triangle. Because the vaccine is free, a price of zero with too little demand is also credited',
               'External benefit: each vaccinated child cannot infect others, which protects babies and patients ([[B:too young for the jab]])',
               'Parents weigh private costs, such as time off work, against private benefits, and do not count the benefit to others',
               'Merit good: they may also underestimate the benefit to their own child, because the disease is rarely seen ([[B:never seen a child with measles]])',
               'Information failure: [[B:false claims online]] raise the expected cost',
               'Free-riding: if most others are vaccinated, one family can stay safe without it. Herd immunity has the features of a public good',
               'A price of zero does not solve the problem, since the costs are time and worry',
               'Good answers separate the benefit to the child from the benefit to third parties'],
              ('C', 'information alone will never be enough', 'Using the data in the extracts and your knowledge of economics, evaluate the view that the government should make childhood vaccination compulsory.'),
              ['Definitions: merit good, positive externality, information failure, free-rider problem',
                  'Context: uptake fell by 4 percentage points in ten years, and cases reached 2 911 in 2024 (Extract A)',
                  'For: the external benefit is large and needs about 95% uptake, so the market failure is serious; a rule deals directly with free-riding ([[C:enjoys the protection paid for by]])',
                  'Uptake rose where rules were tightened ([[C:France and Italy]]); saves health spending and lost working days',
                  'Against: a rule cannot reach parents who find it hard to get an appointment. If access is the main cause, compulsion punishes the wrong people',
                  'Unintended consequences: opposition hardens ([[C:determined opponents]]); children lose nursery places; costs of enforcement and exemptions',
                  'Value judgement: personal freedom and the right to refuse medical treatment against protection of others',
                  'Alternatives: information and trusted local volunteers correct information failure; easier access lowers the private cost; reminders and default appointments are nudges; payments or loss of benefits change incentives but bear most on poor families',
                  'Combining policies: easy access first, with rules for nursery entry if uptake stays low',
                  'Government failure: poor information about why uptake fell; trust in government may itself be a cause',
                  'Evaluation: depends on the cause of the fall, on how far below the safe level uptake is and on time: an outbreak may justify stronger measures. The size of the external benefit makes some intervention hard to argue against',
                  'Examples: Italy made ten vaccines compulsory for school in 2017 and France eleven in 2018, and uptake rose in both; Australia ties some family benefits to vaccination; England relies on information and free vaccines',
                  'An overall assessment of whether childhood vaccination should be made compulsory'],
              'Real, checked 24 Dec 2026 (UK Health Security Agency). The number of two-year-olds in 01 is rounded to keep the sum simple. In 2025 to 2026 87.9% of children in England had a first MMR dose by 24 months and 83.8% had two doses by age five; the ten-year peaks were 91.6% and 87.6% in 2016 to 2017. In 2026 England\'s routine vaccine also covers chickenpox (MMRV).')
