from kit import *

TOPIC = 'Elasticity'
SLUG = 'elasticity'
T = 'elasticity'

_inel_s = axes('Price inelastic supply: demand shifts right from D1 to D2, price rises a lot from P1 to P2, quantity rises a little from Q1 to Q2',
               'Quantity of student rooms', 'Rent',
               [line('S', 'S', (30, 8), (64, 96), C_S), line('D1', 'D1', *D1), line('D2', 'D2', *D_RIGHT, C_NEW)],
               [eq('E1', 'S', 'D1', 'P1', 'Q1'), eq('E2', 'S', 'D2', 'P2', 'Q2')], [('D1', 'D2')])

CARDS = [
    B('Define price elasticity of demand.', 'The responsiveness of quantity demanded to a change in the good\'s own price.', 'econ', 'def', T, 'ped'),
    B('Define income elasticity of demand.', 'The responsiveness of demand to a change in real income.', 'econ', 'def', T, 'yed'),
    B('Define cross elasticity of demand.', 'The responsiveness of demand for one good to a change in the price of another good.', 'econ', 'def', T, 'xed'),
    B('Define price elasticity of supply.', 'The responsiveness of quantity supplied to a change in the good\'s own price.', 'econ', 'def', T, 'pes'),
    Z('PED = {{c1::% change in quantity demanded}} ÷ {{c2::% change in price}}', 'econ', 'method', T, 'ped'),
    Z('YED = {{c1::% change in quantity demanded}} ÷ {{c2::% change in real income}}', 'econ', 'method', T, 'yed'),
    Z('XED of good A for good B = {{c1::% change in quantity demanded of A}} ÷ {{c2::% change in the price of B}}', 'econ', 'method', T, 'xed'),
    S('The price of a cinema ticket rises from £8.00 to £10.00 and weekly tickets sold fall from 2000 to 1700. Calculate the price elasticity of demand.',
      ['% change in quantity = −300 ÷ 2000 × 100 = −15%; % change in price = 2 ÷ 8 × 100 = +25%',
       'PED = −15 ÷ 25 = −0.6'], 'econ', 'calc', T, 'ped'),
    S('Demand for cinema tickets has a PED of −0.6. Explain what happens to total revenue when the price rises from £8.00 to £10.00 and sales fall from 2000 to 1700.',
      ['Demand is price inelastic because 0.6 is less than 1', 'Quantity falls by a smaller percentage than price rises',
       'Total revenue rises from £16 000 to £17 000'], 'econ', 'calc', T, 'ped'),
    Z('If demand is price {{c1::inelastic}}, a price rise raises total revenue. If demand is price {{c2::elastic}}, a price cut raises total revenue. If PED is {{c3::unitary}}, total revenue does not change.', 'econ', 'method', T, 'ped'),
    S('Explain three factors that determine the price elasticity of demand for a good.',
      ['More close substitutes make demand more elastic', 'A larger share of income spent on the good makes demand more elastic', 'Demand is more elastic in the long run'],
      'econ', 'recall', T, 'ped'),
    Z('A normal good has a YED {{c1::greater than 0}}. An inferior good has a YED {{c2::less than 0}}. A luxury good has a YED {{c3::greater than 1}}.', 'econ', 'method', T, 'yed'),
    Z('Substitutes have a {{c1::positive}} XED. Complements have a {{c2::negative}} XED. Unrelated goods have an XED of {{c3::zero}}.', 'econ', 'method', T, 'xed'),
    S('Incomes rise by 4% and demand for supermarket own-brand bread falls by 2%. Calculate the income elasticity of demand and state what type of good this is.',
      ['YED = −2 ÷ 4 = −0.5', 'Own-brand bread is an inferior good because its YED is negative'], 'econ', 'calc', T, 'yed'),
    B('What does a high positive XED between two goods show?', 'They are close substitutes.', 'econ', 'def', T, 'xed'),
    B('What does a large negative XED between two goods show?', 'They are strong complements.', 'econ', 'def', T, 'xed'),
    B('How do firms use cross elasticity of demand?', 'To predict how a rival\'s price change will affect their own sales.', 'econ', 'chain', T, 'xed'),
    B('How do regulators use cross elasticity of demand?', 'To define a market: goods with a high positive XED are close substitutes in the same market.', 'econ', 'chain', T, 'xed'),
    S('Explain four factors that determine the price elasticity of supply of a good.',
      ['Spare capacity makes supply more elastic', 'Large stocks make supply more elastic', 'Supply is more elastic in the long run', 'Mobile factors of production make supply more elastic'],
      'econ', 'recall', T, 'pes'),
    S('Why does a rise in student numbers cause a large rise in rents?', ['Demand for rooms shifts right from D1 to D2', 'Supply is price inelastic because new halls take years to build', 'So the rent rises a lot, from P1 to P2, and quantity rises a little'], 'econ', 'diagram', T, 'pes', dia=_inel_s),
    B('How does price inelastic demand change the effect of a minimum price on a demerit good?', 'Consumption falls only a little, so spending on the good rises.', 'econ', 'chain', T, 'ped'),
    B('When is the surplus from a minimum price largest?', 'When both demand and supply are price elastic.', 'econ', 'chain', T, 'pes'),
]
