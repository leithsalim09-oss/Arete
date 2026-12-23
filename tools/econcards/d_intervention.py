from kit import *

TOPIC = 'Government intervention'
SLUG = 'government-intervention'
T = 'intervention'

_tax = axes('Indirect tax: supply shifts up from S1 to S1 + tax, price rises from P1 to P2, quantity falls from Q1 to Q2; the tax per unit is the vertical gap between the curves',
            'Quantity', 'Price',
            [line('S1', 'S1', *S1, C_S), line('S2', 'S1 + tax', (8, 32), (82, 98), C_NEW), line('D', 'D', *D1)],
            [eq('E1', 'S1', 'D', 'P1', 'Q1'), eq('E2', 'S2', 'D', 'P2', 'Q2')], [('S1', 'S2')])
_sub = axes('Subsidy: supply shifts down from S1 to S1 − subsidy, price falls from P1 to P2 and quantity rises from Q1 to Q2',
            'Quantity', 'Price',
            [line('S1', 'S1', *S1, C_S), line('S2', 'S1 − subsidy', (22, 6), (78, 55.6), C_NEW), line('D', 'D', *D1)],
            [eq('E1', 'S1', 'D', 'P1', 'Q1'), eq('E2', 'S2', 'D', 'P2', 'Q2')], [('S1', 'S2')])
_max = axes('Maximum price Pmax below the equilibrium price Pe: quantity supplied falls to Qs, quantity demanded rises to Qd, excess demand Qs to Qd',
            'Quantity', 'Price',
            [line('S', 'S', *S1, C_S), line('D', 'D', *D1), line('Pmax', 'Pmax', (0, 32), (86, 32), C_X, True)],
            [eq('E', 'S', 'D', 'Pe', 'Qe'), eq('', 'Pmax', 'S', None, 'Qs'), eq('', 'Pmax', 'D', None, 'Qd')])
_min = axes('Minimum price Pmin above the equilibrium price Pe: quantity demanded falls to Qd, quantity supplied rises to Qs, excess supply Qd to Qs',
            'Quantity', 'Price',
            [line('S', 'S', *S1, C_S), line('D', 'D', *D1), line('Pmin', 'Pmin', (0, 66), (86, 66), C_X, True)],
            [eq('E', 'S', 'D', 'Pe', 'Qe'), eq('', 'Pmin', 'D', None, 'Qd'), eq('', 'Pmin', 'S', None, 'Qs')])

CARDS = [
    B('Define a specific indirect tax.', 'A fixed amount of tax on each unit sold. Example: fuel duty.', 'econ', 'def', T, 'tax'),
    B('Define an ad valorem indirect tax.', 'A tax charged as a percentage of the price. Example: VAT at 20%.', 'econ', 'def', T, 'tax'),
    S('What does an indirect tax do to supply, price and quantity?', ['Supply shifts up from S1 to S1 + tax', 'The price rises from P1 to P2', 'Quantity falls from Q1 to Q2'], 'econ', 'diagram', T, 'tax', dia=_tax),
    B('What size of tax moves output to the social optimum?', 'A tax equal to the marginal external cost.', 'econ', 'def', T, 'tax'),
    B('Evaluation: why may a tax barely cut consumption of a demerit good?', 'Demand is price inelastic, so quantity falls only a little.', 'econ', 'eval', T, 'tax'),
    B('Example of an indirect tax used to correct market failure in the UK.', 'The Soft Drinks Industry Levy from April 2018, 18p a litre on drinks with 5g of sugar per 100ml and 24p on drinks with 8g. Many producers cut the sugar in their drinks before it began.', 'econ', 'example', T, 'tax'),
    S('What does a subsidy do to supply, price and quantity?', ['Supply shifts down from S1 to S1 − subsidy', 'The price falls from P1 to P2', 'Quantity rises from Q1 to Q2'], 'econ', 'diagram', T, 'subsidy', dia=_sub),
    B('What size of subsidy moves consumption to the social optimum?', 'A subsidy equal to the marginal external benefit.', 'econ', 'def', T, 'subsidy'),
    B('Evaluation: what is the main cost of a subsidy?', 'Its opportunity cost: the money could have been spent elsewhere.', 'econ', 'eval', T, 'subsidy'),
    S('What does a maximum price below equilibrium cause?', ['Quantity demanded rises to Qd and quantity supplied falls to Qs', 'Excess demand from Qs to Qd', 'Rationing by queues and a black market'], 'econ', 'diagram', T, 'prices', dia=_max),
    B('Example of a maximum price in the UK.', 'The Ofgem energy price cap, which limits the unit rates and standing charges suppliers can charge households on default tariffs, in place since January 2019.', 'econ', 'example', T, 'price-controls'),
    S('What does a minimum price above equilibrium cause?', ['Quantity demanded falls to Qd and quantity supplied rises to Qs', 'Excess supply from Qd to Qs', 'Consumption falls, by more when demand is price elastic'], 'econ', 'diagram', T, 'prices', dia=_min),
    B('Example of a minimum price in the UK.', 'Minimum unit pricing for alcohol in Scotland: 50p a unit from May 2018, raised to 65p in September 2024.', 'econ', 'example', T, 'price-controls'),
    B('How do tradable pollution permits work?', 'The government caps total pollution and issues permits to pollute. Firms that cut pollution cheaply sell spare permits to firms that cannot, so pollution is cut at the lowest cost. The cap is lowered over time.', 'econ', 'def', T, 'permits'),
    B('Example of a tradable pollution permit scheme.', 'The UK Emissions Trading Scheme, which replaced the EU scheme from January 2021.', 'econ', 'example', T, 'permits'),
    B('Define government failure.', 'When government intervention leads to a misallocation of resources and a net welfare loss.', 'econ', 'def', T, 'gov-failure'),
    S('Name five causes of government failure.',
      ['Imperfect information', 'Unintended consequences', 'Administrative costs', 'Conflicting objectives', 'Regulatory capture'],
      'econ', 'recall', T, 'gov-failure'),
    B('Example of government failure in the UK.', 'HS2: its cost rose far above early estimates and the leg north of Birmingham was cancelled in October 2023.', 'econ', 'example', T, 'gov-failure'),
    B('Define regulatory capture.', 'When a regulator acts in the interests of the firms it regulates rather than consumers.', 'econ', 'def', T, 'regulation'),
    B('What does the Competition and Markets Authority do?', 'It investigates mergers and markets, blocks mergers that would reduce competition substantially, and acts against cartels and abuse of market power.', 'econ', 'def', T, 'competition'),
    B('Example of the CMA blocking a merger.', 'In April 2019 the CMA blocked the merger of Sainsbury\'s and Asda because it would have led to higher prices and lower quality for shoppers.', 'econ', 'example', T, 'competition'),
    B('Define privatisation.', 'The transfer of a firm or industry from the public sector to the private sector.', 'econ', 'def', T, 'ownership'),
    B('Define nationalisation.', 'The transfer of a firm or industry from the private sector to the public sector.', 'econ', 'def', T, 'ownership'),
    B('Define deregulation.', 'Removing rules that restrict competition, so new firms can enter a market. Example: bus services outside London in 1986.', 'econ', 'def', T, 'ownership'),
    B('UK examples of privatisation and of a return to public ownership.', 'Privatisation: BT in 1984 and water in England and Wales in 1989. Public ownership: rail franchises are returning to public ownership as their contracts end, starting with South Western Railway in May 2025.', 'econ', 'example', T, 'ownership'),
    B('Why should privatisation raise productive efficiency?', 'The profit motive gives private owners an incentive to cut costs.', 'econ', 'chain', T, 'ownership'),
    B('Evaluation: why may privatising a natural monopoly not raise efficiency?', 'It creates a private monopoly, not competition, so any gain depends on regulation.', 'econ', 'eval', T, 'ownership'),
    B('Example of weak regulation after privatisation.', 'Ofwat failed to stop water companies taking on large debts and under-investing.', 'econ', 'example', T, 'ownership'),
    B('Evaluation: why may a tax on sugary drinks barely cut consumption?', 'Demand is price inelastic, so quantity falls little, and the tax is regressive.', 'econ', 'eval', T, 'tax'),
    B('How did the Soft Drinks Industry Levy cut sugar intake?', 'Producers cut the sugar in their drinks before it began in April 2018, to avoid the levy.', 'econ', 'example', T, 'tax'),
    B('Evaluation: why is it hard to set a tax equal to the external cost?', 'The government lacks the information to value the external cost: government failure.', 'econ', 'eval', T, 'tax'),
    S('Name three alternatives to a tax on sugary drinks.', ['Nudges', 'Advertising bans', 'Education about the health risks'], 'econ', 'recall', T, 'tax'),
]
