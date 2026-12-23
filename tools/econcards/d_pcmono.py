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
    B('Why is perfect competition allocatively efficient?', 'Firms are price takers, so P = MR, and they produce where MC = MR, so P = MC.', 'econ', 'chain', T, 'pc'),
    B('Why is perfect competition productively efficient in the long run?', 'Entry drives the price down to the lowest point of the AC curve, where firms make normal profit.', 'econ', 'chain', T, 'pc'),
    B('Define a monopoly.', 'A pure monopoly is a single firm supplying the whole market. In UK law a firm with more than 25% market share has monopoly power.', 'econ', 'def', T, 'monopoly'),
    S('Name five sources of monopoly power.', ['High barriers to entry such as high sunk costs', 'Economies of scale', 'Legal barriers such as patents and licences',
                                               'Control of key resources', 'Brand loyalty from advertising'], 'econ', 'recall', T, 'monopoly'),
    S('How does a monopoly set its output and price?', ['It produces where MC = MR, at Qm', 'It charges the price on the AR curve at Qm, which is Pm', 'Competition would give the higher output Qc and the lower price Pc'], 'econ', 'diagram', T, 'monopoly', dia=_mono),
    S('Name three benefits of monopoly.', ['Economies of scale can lower average costs', 'Supernormal profit funds research and development', 'A natural monopoly avoids wasteful duplication of infrastructure'], 'econ', 'recall', T, 'monopoly'),
    S('Name three costs of monopoly.', ['Higher prices and lower output than competition', 'Allocative inefficiency and a deadweight welfare loss', 'Less incentive to cut costs, so productive inefficiency'], 'econ', 'recall', T, 'monopoly'),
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
