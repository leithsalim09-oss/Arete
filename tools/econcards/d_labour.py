from kit import *

TOPIC = 'The labour market'
SLUG = 'labour-market'
T = 'labour'

_ACL = ((8, 10), (80, 52.9))
_MCL = ((8, 10), (60, 90))
_MRP = ((8, 90), (80, 30))
_l1x, _ = cross(_MCL, _MRP)
_w1 = on(_ACL, _l1x)
_mono = axes('Monopsony: employment where MCL meets MRP at L1, the wage W1 is read off the ACL curve, below the competitive wage W2 and employment L2',
             'Quantity of labour', 'Wage',
             [line('ACL', 'ACL = S', *_ACL, C_S), line('MCL', 'MCL', *_MCL, C_NEW), line('MRP', 'MRP = D', *_MRP)],
             [at('', (round(_l1x, 1), round(on(_MCL, _l1x), 1)), guides=False), at('M', (round(_l1x, 1), round(_w1, 1)), 'W1', 'L1'),
              eq('C', 'ACL', 'MRP', 'W2', 'L2')])
_union = axes('Union in a competitive labour market: the union wage Wu above the competitive wage We, employment falls from Le to Ld and there is excess supply Ld to Ls',
              'Quantity of labour', 'Wage',
              [line('S', 'S', *S1, C_S), line('D', 'D = MRP', *D1s), line('Wu', 'Wu', (0, 64), (88, 64), C_X, True)],
              [eq('E', 'S', 'D', 'We', 'Le'), eq('', 'Wu', 'D', None, 'Ld'), eq('', 'Wu', 'S', None, 'Ls')])
_gap = axes('Perceived MRP is lower for the group: demand MRP1 instead of MRP2, so the wage is W1 not W2 and employment L1 not L2',
            'Quantity of labour', 'Wage',
            [line('S', 'S', *S1, C_S), line('D1', 'MRP1', *D1, C_NEW), line('D2', 'MRP2', *D_RIGHT)],
            [eq('E1', 'S', 'D1', 'W1', 'L1'), eq('E2', 'S', 'D2', 'W2', 'L2')])
_shift = axes('Demand for labour shifts right from MRP1 to MRP2, the wage rises from W1 to W2 and employment from L1 to L2',
              'Quantity of labour', 'Wage',
              [line('S', 'S', *S1, C_S), line('D1', 'MRP1', *D1), line('D2', 'MRP2', *D_RIGHT, C_NEW)],
              [eq('E1', 'S', 'D1', 'W1', 'L1'), eq('E2', 'S', 'D2', 'W2', 'L2')], [('D1', 'D2')])

CARDS = [
    B('Why is the demand for labour a derived demand?', 'Firms demand labour for the output it produces, so demand for labour depends on demand for the final good.', 'econ', 'def', T),
    Z('MRP = {{c1::MPP}} × {{c2::MR}}', 'econ', 'method', T, 'mrp'),
    B('Define marginal revenue product of labour.', 'The extra revenue a firm earns from employing one more worker.', 'econ', 'def', T, 'mrp'),
    B('Why does the MRP curve of labour slope downwards?', 'Diminishing marginal returns: each extra worker adds less output than the one before, so MPP and MRP fall.', 'econ', 'def', T, 'mrp'),
    S('Name three causes of a rightward shift in the demand curve for labour.',
      ['A rise in demand for the final good, raising its price and MRP', 'A rise in labour productivity',
       'A rise in the price of capital that can replace labour'], 'econ', 'recall', T),
    S('Explain four factors that determine the elasticity of demand for labour.',
      ['More elastic demand for the final good makes labour demand more elastic', 'A larger share of labour in total costs makes it more elastic', 'Capital that is easy to substitute for labour makes it more elastic', 'Labour demand is more elastic in the long run'], 'econ', 'recall', T),
    S('Name five factors that shift the supply of labour to an industry.', ['Wages in other industries', 'Working conditions and job satisfaction', 'Training and qualifications needed', 'Size of the working population and migration', 'Out-of-work benefits'], 'econ', 'recall', T, 'supply'),
    B('Why does long training cut the supply of labour to a job?', 'Few workers can enter the job quickly. Example: doctors.', 'econ', 'chain', T, 'supply'),
    S('How does new technology raise wages in some industries?', ['It raises the MPP of skilled workers who use it', 'MRP rises, so labour demand shifts right from MRP1 to MRP2', 'The wage rises from W1 to W2 and employment from L1 to L2'], 'econ', 'diagram', T, 'demand', dia=_shift),
    B('Evaluation: when does a rise in labour demand raise wages most?', 'When labour supply is inelastic because the skills take years to learn.', 'econ', 'eval', T, 'demand'),
    B('Define a monopsony in the labour market.', 'A market with a single dominant buyer of labour.', 'econ', 'def', T, 'monopsony'),
    S('Why does a monopsony pay a lower wage and employ fewer workers?', ['To hire one more worker it must raise the wage for all, so MCL lies above ACL', 'It hires where MCL = MRP, at L1, and pays W1 from the ACL curve', 'A competitive market would employ L2 at W2'], 'econ', 'diagram', T, 'monopsony', dia=_mono),
    B('UK example of a monopsony employer.', 'The NHS, the dominant employer of nurses.', 'econ', 'example', T, 'monopsony'),
    S('What happens when a union raises the wage above equilibrium in a competitive labour market?', ['Employment falls from Le to Ld', 'Excess supply of labour from Ld to Ls', 'Fewer jobs are lost when labour demand is inelastic'], 'econ', 'diagram', T, 'unions', dia=_union),
    S('Explain how a trade union can raise both the wage and employment in a monopsony labour market.',
      ['The union sets a wage floor above the monopsony wage', 'MCL becomes horizontal at the union wage', 'The firm hires where this MCL meets MRP, so employment rises'],
      'econ', 'recall', T, 'unions', 'monopsony'),
    S('Name five sources of trade union power.',
      ['A high share of the workforce in the union', 'Inelastic demand for the labour',
       'Workers whose skills are hard to replace', 'Legal rights to strike', 'Public support for the workers'],
      'econ', 'recall', T, 'unions'),
    B('Example of union bargaining in the UK public sector.', 'In December 2022 the Royal College of Nursing held the first national strike in its history.', 'econ', 'example', T, 'unions'),
    B('What is the UK National Living Wage from April 2026?', '£12.71 an hour for workers aged 21 and over.', 'econ', 'example', T, 'nmw'),
    S('Explain two benefits and two costs of raising the national minimum wage.',
      ['Benefit: higher incomes for the low paid', 'Benefit: a stronger incentive to work', 'Cost: higher labour costs can cut jobs for the young and low skilled', 'Cost: firms may pass the cost on as higher prices'], 'econ', 'recall', T, 'nmw'),
    B('Evaluation: when does a higher minimum wage cause few job losses?', 'When demand for labour is inelastic.', 'econ', 'eval', T, 'minimum-wage'),
    B('Evaluation: how can a minimum wage raise employment?', 'In a monopsony labour market it can raise both the wage and employment.', 'econ', 'eval', T, 'minimum-wage'),
    B('What does the Low Pay Commission do?', 'It recommends minimum wage rises that avoid large job losses.', 'econ', 'def', T, 'minimum-wage'),
    B('Define wage discrimination.', 'When workers with the same productivity are paid different wages because of a characteristic such as gender or ethnicity.', 'econ', 'def', T, 'discrimination'),
    S('How does discrimination lower a group\'s pay on a labour market diagram?', ['Employers perceive the group\'s MRP as lower', 'Labour demand is further left, MRP1 instead of MRP2', 'The wage is W1 instead of W2 and employment L1 instead of L2'], 'econ', 'diagram', T, 'discrimination', dia=_gap),
    B('Define occupational immobility of labour.', 'When workers cannot move easily between jobs because they lack the skills needed.', 'econ', 'def', T),
    B('Define geographical immobility of labour.', 'When workers cannot move easily between areas to find work, because of high housing costs.', 'econ', 'def', T),
]
