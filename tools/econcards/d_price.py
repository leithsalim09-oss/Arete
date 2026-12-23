from kit import *

TOPIC = 'Price determination in a competitive market'
SLUG = 'price-determination'
T = 'price'

_ds_supply = axes('Supply falls: S1 shifts left to S2, price rises from P1 to P2, quantity falls from Q1 to Q2',
                  'Quantity of coffee', 'Price of coffee',
                  [line('S1', 'S1', *S1, C_S), line('S2', 'S2', *S_LEFT, C_NEW), line('D', 'D', *D1)],
                  [eq('E1', 'S1', 'D', 'P1', 'Q1'), eq('E2', 'S2', 'D', 'P2', 'Q2')], [('S1', 'S2')])
_both = axes('Demand and supply both shift right: quantity rises from Q1 to Q2, price rises from P1 to P2 because demand shifts more',
             'Quantity of sand', 'Price of sand',
             [line('S1', 'S1', *S1, C_S), line('S2', 'S2', (18, 4), (92, 69), C_NEW), line('D1', 'D1', *D1),
              line('D2', 'D2', (40, 100), (92, 54.2), C_NEW)],
             [eq('E1', 'S1', 'D1', 'P1', 'Q1'), eq('E2', 'S2', 'D2', 'P2', 'Q2')], [('S1', 'S2'), ('D1', 'D2')])

CARDS = [
    B('Define effective demand.', 'The quantity of a good consumers are willing and able to buy at each price.', 'econ', 'def', T),
    B('What is the difference between a movement along a demand curve and a shift of the demand curve?',
      'A movement is caused by a change in the good\'s own price. A shift is caused by a change in any other factor, such as a rise in income.', 'econ', 'def', T),
    S('Name six causes of a rightward shift in the demand curve for a normal good.',
      ['A rise in real incomes', 'A rise in the price of a substitute', 'A fall in the price of a complement',
       'A change in tastes in favour of the good', 'Successful advertising', 'A rise in population'], 'econ', 'recall', T),
    S('Name five causes of a rightward shift in the supply curve.',
      ['A fall in the costs of production', 'An improvement in technology', 'A subsidy to producers',
       'A fall in indirect taxes', 'More firms entering the market'], 'econ', 'recall', T),
    B('Why does a higher price give firms an incentive to supply more?',
      'A higher price raises the profit made on each unit, so firms expand output and new firms are attracted into the market.', 'econ', 'def', T),
    B('Define excess demand.', 'When quantity demanded is greater than quantity supplied at the current price, creating a shortage.', 'econ', 'def', T),
    B('Define excess supply.', 'When quantity supplied is greater than quantity demanded at the current price, creating a surplus.', 'econ', 'def', T),
    B('Define market equilibrium.', 'The price at which quantity demanded equals quantity supplied, so there is no tendency for the price to change.', 'econ', 'def', T),
    S('With the help of a diagram, explain how the price mechanism responds to a fall in the supply of coffee beans after poor harvests. [9 marks]',
      ['Poor harvests cut output, so supply shifts left from S1 to S2',
       'At the old price P1 there is now excess demand',
       'The price rises to ration the scarce coffee to those most willing and able to pay',
       'The higher price signals scarcity and gives producers an incentive to supply more along S2',
       'Quantity demanded contracts along D as the price rises',
       'The new equilibrium is E2, at a higher price P2 and a lower quantity Q2',
       'Demand for coffee is price inelastic, so the price rises a lot and quantity falls only a little'],
      'econ', 'exam', T, dia=_ds_supply),
    S('With the help of a diagram, explain how cheaper transportation and a construction boom have led to growth in the market for sand. [9 marks]',
      ['Cheaper transport cuts firms\' costs, so supply shifts right from S1 to S2',
       'Sand has a derived demand: a construction boom raises demand for sand, so demand shifts right from D1 to D2',
       'At the old price there is excess demand, because demand has shifted further than supply',
       'The price rises, rationing sand and giving suppliers an incentive to expand output',
       'The new equilibrium E2 has a higher quantity Q2, so the market grows',
       'The price rises to P2 because the demand shift is larger than the supply shift'],
      'econ', 'exam', T, 'twin-2019-p1-q03', dia=_both),
    B('Define joint demand.', 'When two goods are demanded together, so a rise in demand for one raises demand for the other. Example: cars and petrol.', 'econ', 'def', T, 'related'),
    B('Define competitive demand.', 'When goods are substitutes, so a fall in the price of one reduces demand for the other. Example: tea and coffee.', 'econ', 'def', T, 'related'),
    B('Define composite demand.', 'When a good is demanded for more than one use, so more used for one purpose leaves less for the other. Example: milk for cheese and for butter.', 'econ', 'def', T, 'related'),
    B('Define derived demand.', 'When demand for a good or factor comes from demand for the final good it helps to produce. Example: demand for steel comes from demand for cars.', 'econ', 'def', T, 'related'),
    B('Define joint supply.', 'When producing one good also produces another, so more supply of one raises supply of the other. Example: beef and leather.', 'econ', 'def', T, 'related'),
    S('Name four assumptions of the demand and supply model of a competitive market.',
      ['Many buyers and sellers', 'Each buyer and seller is a price taker', 'Buyers and sellers have perfect information',
       'Other factors stay the same when price changes'], 'econ', 'recall', T),
]
