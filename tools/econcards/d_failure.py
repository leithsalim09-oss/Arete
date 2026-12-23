from kit import *

TOPIC = 'Market failure'
SLUG = 'market-failure'
T = 'failure'

MSC = ((8, 32), (74, 90))
_neg = axes('Negative production externality: MSC above MPC, the market produces Qm where MPC = MPB, more than the social optimum Q* where MSC = MSB',
            'Quantity', 'Costs and benefits',
            [line('MPC', 'MPC', *S1, C_S), line('MSC', 'MSC', *MSC, C_NEW), line('MB', 'MPB = MSB', *D1s)],
            [eq('Market', 'MPC', 'MB', 'Pm', 'Qm'), eq('Optimum', 'MSC', 'MB', 'P*', 'Q*')])
_pos = axes('Positive consumption externality: MSB above MPB, the market consumes Qm where MPB = MPC, less than the social optimum Q* where MSB = MSC',
            'Quantity', 'Costs and benefits',
            [line('MC', 'MPC = MSC', *S1s, C_S), line('MPB', 'MPB', *D1), line('MSB', 'MSB', *D_RIGHT, C_NEW)],
            [eq('Market', 'MC', 'MPB', 'Pm', 'Qm'), eq('Optimum', 'MC', 'MSB', 'P*', 'Q*')])

_car = axes('Negative consumption externality: MSB below MPB, the market consumes Qm where MPB = MPC, more than the social optimum Q* where MSB = MSC',
            'Quantity of car journeys', 'Costs and benefits',
            [line('MC', 'MPC = MSC', *S1s, C_S), line('MPB', 'MPB', *D1), line('MSB', 'MSB', *D_LEFT, C_NEW)],
            [eq('Market', 'MC', 'MPB', 'Pm', 'Qm'), eq('Optimum', 'MC', 'MSB', 'P*', 'Q*')])

CARDS = [
    B('Define market failure.', 'When the price mechanism allocates resources inefficiently, so economic welfare is not maximised.', 'econ', 'def', T),
    B('What is the difference between complete and partial market failure?',
      'Complete market failure is a missing market: the good is not supplied at all. Partial market failure is when a market exists but produces the wrong quantity or charges the wrong price.', 'econ', 'def', T),
    S('Name the three functions of the price mechanism.', ['Rationing', 'Signalling', 'Incentive'], 'econ', 'recall', T, 'price-mechanism'),
    B('What is the rationing function of price?', 'When a good is scarce its price rises, so only those most willing and able to pay buy it.', 'econ', 'def', T, 'price-mechanism'),
    B('What is the signalling function of price?', 'Price changes tell producers and consumers where resources are wanted.', 'econ', 'def', T, 'price-mechanism'),
    B('What is the incentive function of price?', 'A higher price raises profit, giving firms an incentive to supply more.', 'econ', 'def', T, 'price-mechanism'),
    Z('A public good is {{c1::non-rival}}: one person\'s consumption does not reduce the amount left for others. It is {{c2::non-excludable}}: people cannot be stopped from using it once it is provided.', 'econ', 'method', T, 'public-goods'),
    B('Explain the free rider problem.', 'Because a public good is non-excludable, people can benefit without paying, so firms cannot make a profit supplying it and the market is missing.', 'econ', 'def', T, 'public-goods'),
    B('Define a quasi-public good.', 'A good that is only partly non-rival or partly non-excludable. Example: a road, which can become congested and can be tolled.', 'econ', 'def', T, 'public-goods'),
    B('How can technology turn a public good into a private good?', 'It can make the good excludable, so people who do not pay can be stopped from using it. Example: electronic road pricing.', 'econ', 'def', T, 'public-goods'),
    B('Define the tragedy of the commons.', 'When a shared resource with no property rights is overused because each user ignores the cost to others. Example: overfishing.', 'econ', 'def', T),
    B('Define an externality.', 'A cost or benefit to a third party who is not involved in the transaction.', 'econ', 'def', T, 'externalities'),
    Z('MSC = {{c1::MPC}} + {{c2::marginal external cost}}', 'econ', 'method', T, 'externalities'),
    Z('MSB = {{c1::MPB}} + {{c2::marginal external benefit}}', 'econ', 'method', T, 'externalities'),
    S('Why does a polluting firm overproduce in a free market?', ['It ignores the external cost, so MSC lies above MPC', 'The market produces Qm where MPC = MPB', 'The social optimum Q* is where MSC = MSB, so Qm is too high'], 'econ', 'diagram', T, 'externalities', dia=_neg),
    S('Why are car journeys overconsumed in a free market?', ['Exhaust fumes, noise and congestion harm third parties', 'Drivers ignore these costs, so MSB lies below MPB', 'The market consumes Qm, above the social optimum Q*'], 'econ', 'diagram', T, 'externalities', dia=_car),
    B('Why is there no market for clean air?', 'No one owns it: missing property rights.', 'econ', 'chain', T, 'externalities'),
    S('Why are vaccinations underconsumed in a free market?', ['A vaccinated person protects others, so MSB lies above MPB', 'Consumers buy Qm where MPB = MPC', 'The social optimum Q* is where MSB = MSC, so Qm is too low'], 'econ', 'diagram', T, 'externalities', dia=_pos),
    B('Define a merit good.', 'A good that is underconsumed in a free market because consumers undervalue its private benefits. Example: education.', 'econ', 'def', T, 'merit'),
    B('Define a demerit good.', 'A good that is overconsumed in a free market because consumers underestimate its private costs. Example: cigarettes.', 'econ', 'def', T, 'merit'),
    B('Why is calling a good a merit or demerit good a value judgement?', 'It depends on the government\'s view that people would be better off consuming more of a merit good and less of a demerit good.', 'econ', 'def', T, 'merit'),
    B('Define asymmetric information.', 'When one party to a transaction has more information than the other. Example: the seller of a used car knows more about its faults than the buyer.', 'econ', 'def', T, 'information'),
    B('How does imperfect information cause overconsumption of unhealthy food?', 'Consumers underestimate the long-term health costs, so they overstate their private benefit.', 'econ', 'chain', T, 'information'),
    B('How do producers use asymmetric information in the food market?', 'They know more about ingredients than consumers, so they use framing and advertising to make unhealthy food seem healthy.', 'econ', 'chain', T, 'information'),
    S('Name three causes of market failure other than externalities, public goods and information failure.',
      ['Monopoly power', 'Immobility of factors of production', 'An inequitable distribution of income and wealth'],
      'econ', 'recall', T),
]
