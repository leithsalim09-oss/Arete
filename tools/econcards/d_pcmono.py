from kit import *

TOPIC = 'Perfect competition and monopoly'
SLUG = 'perfect-competition-monopoly'
T = 'pc-monopoly'

_AR = ((8, 90), (80, 30))
_MR = ((8, 90), (50, 20))
_MC = ((8, 10), (80, 80))
_qm, _ = cross(_MC, _MR)
_mono = axes('Monopoly against competition: the monopolist produces Qm where MC = MR and charges Pm from the AR curve; a competitive industry produces Qc where MC = AR at the lower price Pc',
             'Quantity', 'Price and costs',
             [line('AR', 'AR = D', *_AR), line('MR', 'MR', *_MR, C_NEW), line('MC', 'MC', *_MC, C_S)],
             [at('', (round(_qm, 1), round(on(_MC, _qm), 1)), guides=False), at('M', (round(_qm, 1), round(on(_AR, _qm), 1)), 'Pm', 'Qm'),
              eq('C', 'MC', 'AR', 'Pc', 'Qc')])

CARDS = [
    S('Name four assumptions of perfect competition.', ['Many buyers and sellers', 'Identical products', 'Perfect information', 'Free entry and exit'], 'econ', 'recall', T, 'pc'),
    B('Why is a firm in perfect competition a price taker?', 'Each firm is too small to affect the market price and sells an identical product, so if it raised its price it would sell nothing.', 'econ', 'def', T, 'pc'),
    B('What happens in perfect competition when firms make supernormal profit in the short run?', 'No barriers to entry, so new firms enter, market supply shifts right and the price falls until only normal profit is made in the long run.', 'econ', 'def', T, 'pc'),
    Z('Productive efficiency is where output is at the lowest point of the {{c1::average cost}} curve. Allocative efficiency is where price equals {{c2::marginal cost}}.', 'econ', 'method', T, 'efficiency'),
    S('Explain how perfect competition should lead to outcomes which are both productively and allocatively efficient. [15 marks]',
      ['Productive efficiency is producing at minimum average cost; allocative efficiency is where P = MC',
       'Assumptions: many firms, identical products, perfect information, free entry and exit',
       'Each firm is a price taker, so its demand curve is horizontal and P = AR = MR',
       'Firms maximise profit where MC = MR, and since P = MR, price equals marginal cost: allocatively efficient',
       'In the short run firms can make supernormal profit, which attracts new entrants',
       'Market supply rises and the price falls until firms make normal profit',
       'In the long run P = AC at the lowest point of the AC curve: productively efficient',
       'Firms that do not minimise costs make losses and leave',
       'Diagrams: the industry with supply shifting right, and the firm with P = MC = AC'],
      'econ', 'exam', T, 'pc', 'twin-2021-nov-p1-q09'),
    B('Define a monopoly.', 'A pure monopoly is a single firm supplying the whole market. In UK law a firm with more than 25% market share has monopoly power.', 'econ', 'def', T, 'monopoly'),
    S('Name five sources of monopoly power.', ['High barriers to entry such as high sunk costs', 'Economies of scale', 'Legal barriers such as patents and licences',
                                               'Control of key resources', 'Brand loyalty from advertising'], 'econ', 'recall', T, 'monopoly'),
    S('With the help of a diagram, explain why prices of goods supplied by a monopoly are likely to be higher than in markets which are more competitive. [9 marks]',
      ['A monopoly is the only supplier, protected by barriers to entry, so it is a price maker',
       'It faces the downward-sloping market demand curve, so MR lies below AR',
       'It maximises profit where MC = MR, producing Qm',
       'It charges the price on the AR curve at Qm, which is Pm',
       'A competitive industry would produce where MC = AR, at Qc and the lower price Pc',
       'So the monopoly restricts output and raises the price',
       'Barriers to entry stop new firms entering, so the high price lasts into the long run'],
      'econ', 'exam', T, 'monopoly', 'twin-2021-nov-p1-q03', dia=_mono),
    S('Name three benefits and three costs of monopoly.', ['Benefit: economies of scale can lower average costs', 'Benefit: supernormal profit funds research and development, raising dynamic efficiency',
                                                           'Benefit: a natural monopoly avoids wasteful duplication of infrastructure', 'Cost: higher prices and lower output than competition',
                                                           'Cost: allocative inefficiency and a deadweight welfare loss', 'Cost: less incentive to cut costs, so productive inefficiency'],
      'econ', 'recall', T, 'monopoly'),
    B('Define a natural monopoly.', 'An industry where one firm can supply the whole market at a lower average cost than several firms could, because of very large economies of scale. Example: the water supply network.', 'econ', 'def', T, 'monopoly'),
    B('Define consumer surplus and producer surplus.', 'Consumer surplus is the difference between what consumers are willing to pay and what they actually pay. Producer surplus is the difference between the price producers receive and the lowest price they would accept.', 'econ', 'def', T, 'surplus'),
    B('How does a monopoly affect consumer and producer surplus compared with competition?', 'The higher price transfers part of consumer surplus to the monopolist as producer surplus. The lower output creates a deadweight welfare loss that nobody gains.', 'econ', 'def', T, 'surplus'),
    B('Define price discrimination.', 'Charging different prices to different consumers for the same good, for reasons not linked to differences in cost.', 'econ', 'def', T, 'discrimination'),
    S('Name the three conditions needed for price discrimination.', ['The firm has price-making power', 'The markets can be kept separate, so the good cannot be resold',
                                                                     'Each market has a different price elasticity of demand'], 'econ', 'recall', T, 'discrimination'),
    S('Name two benefits and two costs of price discrimination.', ['Benefit: some consumers pay less, such as off-peak rail passengers', 'Benefit: extra profit can fund investment and can keep loss-making services running',
                                                                    'Cost: consumer surplus is turned into producer surplus', 'Cost: consumers with inelastic demand pay higher prices'],
      'econ', 'recall', T, 'discrimination'),
]
