from kit import *

TOPIC = 'Market structures'
SLUG = 'market-structures'
T = 'structures'

_kink = axes('Kinked demand curve: demand is elastic above the current price P* and inelastic below it, so the price stays at P* and output at Q*',
             'Quantity', 'Price',
             [line('D1', 'Elastic', (44, 58), (8, 74), C_D), line('D2', 'Inelastic', (44, 58), (62, 8), C_NEW)],
             [at('Kink', (44, 58), 'P*', 'Q*')])

CARDS = [
    S('Name three features used to place a market on the spectrum from perfect competition to monopoly.', ['The number of firms', 'How differentiated the products are', 'How easy it is to enter the market'], 'econ', 'recall', T),
    B('At what output does a firm maximise profit?', 'Where marginal cost equals marginal revenue, MC = MR, in every market structure.', 'econ', 'def', T, 'objectives'),
    S('Name five objectives firms may pursue other than profit maximisation.', ['Survival', 'Growth', 'Sales revenue maximisation', 'Market share', 'Quality'], 'econ', 'recall', T, 'objectives'),
    B('Define satisficing.', 'Making enough profit to keep shareholders content rather than maximising profit, so managers can pursue their own goals.', 'econ', 'def', T, 'objectives'),
    B('Explain the divorce of ownership from control.', 'In large companies shareholders own the firm but managers run it. Managers may pursue their own aims, such as growth and high salaries, instead of maximising profit for shareholders: the principal-agent problem.', 'econ', 'def', T, 'objectives'),
    S('Name four features of monopolistic competition.', ['Many firms', 'Differentiated products', 'Low barriers to entry and exit', 'Each firm has some price-making power'], 'econ', 'recall', T, 'monopolistic'),
    B('What happens in monopolistic competition in the long run?', 'Low barriers let new firms enter, so each firm\'s demand curve shifts left until AR is tangent to AC: normal profit.', 'econ', 'chain', T, 'monopolistic'),
    B('Why is monopolistic competition productively inefficient in the long run?', 'The tangency is on the falling part of AC, so output is below minimum AC: excess capacity.', 'econ', 'chain', T, 'monopolistic'),
    B('Why is monopolistic competition allocatively inefficient in the long run?', 'Firms produce where MC = MR, and price is above MR, so price is above MC.', 'econ', 'chain', T, 'monopolistic'),
    S('Name five features of oligopoly.', ['A few large firms dominate the market', 'High barriers to entry', 'Interdependence: each firm must consider rivals\' reactions',
                                           'Non-price competition', 'A high concentration ratio'], 'econ', 'recall', T, 'oligopoly'),
    B('Define a concentration ratio.', 'The combined market share of the largest firms in a market. A five-firm ratio is the share of the five biggest firms.', 'econ', 'def', T, 'oligopoly'),
    S('Six supermarkets have market shares of 27%, 16%, 14%, 12%, 10% and 8%. Calculate the four-firm concentration ratio.',
      ['27 + 16 + 14 + 12', '69%'], 'econ', 'calc', T, 'oligopoly'),
    B('What is the difference between collusive and non-collusive oligopoly?', 'In collusive oligopoly firms cooperate to fix prices and output to raise joint profit. In non-collusive oligopoly firms compete, so prices are stable but price wars can break out.', 'econ', 'def', T, 'oligopoly'),
    B('Define a cartel.', 'A formal agreement between firms to fix prices and limit output. Cartels are illegal in the UK.', 'econ', 'def', T, 'oligopoly'),
    S('Why does the kinked demand curve make prices sticky?', ['Raise the price: rivals do not follow, so demand is elastic', 'Cut the price: rivals follow, so demand is inelastic', 'Any price change cuts revenue, so the price stays at P*'], 'econ', 'diagram', T, 'oligopoly', dia=_kink),
    B('Evaluation: what is the main weakness of the kinked demand curve model?', 'It does not explain how the price P* was set in the first place.', 'econ', 'eval', T, 'oligopoly'),
    B('Define price leadership.', 'When one dominant firm sets its price and the other firms in the market follow it, without a formal agreement.', 'econ', 'def', T, 'oligopoly'),
    B('Define a contestable market.', 'A market where new firms can enter and leave easily because there are low barriers to entry and no sunk costs, so existing firms face the threat of competition.', 'econ', 'def', T, 'contestability'),
    B('Define sunk costs.', 'Costs that cannot be recovered if a firm leaves the market. Example: advertising spending.', 'econ', 'def', T, 'contestability'),
    B('Define hit-and-run competition.', 'When a firm enters a market to take a share of supernormal profit and leaves before incumbents can respond, which is possible only when there are no sunk costs.', 'econ', 'def', T, 'contestability'),
    B('Why do firms in a contestable market make only normal profit?', 'Supernormal profit would attract hit-and-run entrants, so incumbents keep prices close to average cost.', 'econ', 'chain', T, 'contestability'),
    B('How does contestability affect efficiency?', 'The threat of entry forces firms to keep costs down and prices near marginal cost.', 'econ', 'chain', T, 'contestability'),
    B('What is the difference between static and dynamic efficiency?', 'Static efficiency is efficiency at a point in time: productive and allocative efficiency. Dynamic efficiency is improvement over time from investment, innovation and new technology.', 'econ', 'def', T, 'efficiency'),
]
