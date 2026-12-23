from kit import *

TOPIC = 'Aggregate demand and supply'
SLUG = 'ad-as'
T = 'adas'

_ad_right = axes('AD shifts right from AD1 to AD2 along SRAS: real GDP rises from Y1 to Y2 and the price level from P1 to P2',
                 'Real GDP', 'Price level',
                 [line('SRAS', 'SRAS', *S1, C_S), line('AD1', 'AD1', *D1), line('AD2', 'AD2', *D_RIGHT, C_NEW)],
                 [eq('E1', 'SRAS', 'AD1', 'P1', 'Y1'), eq('E2', 'SRAS', 'AD2', 'P2', 'Y2')], [('AD1', 'AD2')])
_sras_left = axes('SRAS shifts left from SRAS1 to SRAS2: the price level rises from P1 to P2 and real GDP falls from Y1 to Y2',
                  'Real GDP', 'Price level',
                  [line('S1', 'SRAS1', *S1, C_S), line('S2', 'SRAS2', *S_LEFT, C_NEW), line('AD', 'AD', *D1)],
                  [eq('E1', 'S1', 'AD', 'P1', 'Y1'), eq('E2', 'S2', 'AD', 'P2', 'Y2')], [('S1', 'S2')])
_lras = axes('LRAS shifts right from LRAS1 to LRAS2: potential output rises from Y1 to Y2 and the price level falls from P1 to P2',
             'Real GDP', 'Price level',
             [line('L1', 'LRAS1', (50, 4), (50, 96), C_S), line('L2', 'LRAS2', (72, 4), (72, 96), C_NEW), line('AD', 'AD', *D1)],
             [eq('E1', 'L1', 'AD', 'P1', 'Y1'), eq('E2', 'L2', 'AD', 'P2', 'Y2')], [('L1', 'L2')])

CARDS = [
    Z('AD = {{c1::C + I + G + (X − M)}}', 'econ', 'method', T),
    S('Name five determinants of consumption.',
      ['Real disposable income', 'Interest rates', 'Wealth', 'Consumer confidence', 'Availability of credit'], 'econ', 'recall', T, 'components'),
    S('Name four determinants of investment.',
      ['Interest rates', 'Business confidence and expectations', 'The rate of change of national income, the accelerator', 'Corporation tax and investment allowances'],
      'econ', 'recall', T, 'components'),
    B('Why does the AD curve slope downwards?', 'A lower price level raises the real value of wealth, makes UK goods more competitive abroad so net exports rise, and tends to lower interest rates, so real spending rises.', 'econ', 'def', T),
    S('How does a fall in interest rates shift AD?', ['Borrowing is cheaper and saving earns less, so consumption and investment rise', 'AD shifts right from AD1 to AD2', 'Real GDP rises from Y1 to Y2 and the price level rises from P1 to P2'], 'econ', 'diagram', T, dia=_ad_right),
    B('Why does a fall in interest rates raise consumption by homeowners?', 'Lower mortgage payments raise their disposable income.', 'econ', 'chain', T),
    B('Evaluation: when does a rise in AD mainly raise prices rather than real GDP?', 'When the economy is close to full capacity, because there are few spare resources.', 'econ', 'eval', T),
    B('Define the multiplier.', 'The process by which an initial change in an injection leads to a larger final change in national income.', 'econ', 'def', T, 'multiplier'),
    Z('Multiplier = {{c1::1 ÷ (1 − MPC)}}', 'econ', 'method', T, 'multiplier'),
    S('The marginal propensity to consume is 0.6. Government spending rises by £10bn. Calculate the final change in national income.',
      ['Multiplier = 1 ÷ (1 − 0.6) = 2.5', 'Change in national income = 2.5 × £10bn = £25bn'], 'econ', 'calc', T, 'multiplier'),
    B('Define the accelerator.', 'The idea that the level of investment depends on the rate of change of national income, so small changes in output growth cause large changes in investment.', 'econ', 'def', T, 'multiplier'),
    B('Why does an injection raise national income by more than the injection?', 'It becomes income for others, who spend part of it, so spending passes round in rounds: the multiplier.', 'econ', 'chain', T),
    B('What makes the multiplier larger?', 'A higher marginal propensity to consume, because less of each round leaks out in saving, tax and imports.', 'econ', 'chain', T),
    B('How do the multiplier and accelerator work together?', 'Higher investment has a multiplier effect that raises growth, and faster growth raises investment again through the accelerator.', 'econ', 'chain', T),
    B('Why do the multiplier and accelerator make the economic cycle more volatile?', 'They also work in reverse, so a small fall in spending becomes a large fall in output.', 'econ', 'chain', T),
    Z('Injections into the circular flow are {{c1::investment}}, {{c2::government spending}} and {{c3::exports}}. Withdrawals are {{c4::saving}}, {{c5::taxation}} and {{c6::imports}}.', 'econ', 'method', T, 'circular-flow'),
    S('Name four causes of a leftward shift of SRAS.',
      ['A rise in wage costs', 'A rise in raw material and energy prices', 'A rise in indirect taxes on firms', 'A fall in productivity'],
      'econ', 'recall', T, 'sras'),
    S('What does a leftward shift of SRAS do to the price level and real GDP?', ['The price level rises from P1 to P2', 'Real GDP falls from Y1 to Y2', 'This is cost-push inflation'], 'econ', 'diagram', T, dia=_sras_left),
    B('Why do wage rises above productivity growth shift SRAS left?', 'They raise unit labour costs.', 'econ', 'chain', T),
    S('Name six determinants of LRAS.',
      ['Technology', 'Productivity', 'Education and skills of the workforce', 'Mobility of factors', 'Incentives to work and invest', 'Institutions such as banks that fund investment'],
      'econ', 'recall', T, 'lras'),
    S('How does investment in education and training shift LRAS?', ['It raises skills and labour productivity', 'Productive capacity rises, so LRAS shifts right from LRAS1 to LRAS2', 'Potential output rises from Y1 to Y2'], 'econ', 'diagram', T, dia=_lras),
    B('Evaluation: what is the main drawback of education and training as a way to raise LRAS?', 'A long time lag: training takes years to raise productivity.', 'econ', 'eval', T),
    B('Describe the Keynesian AS curve.', 'Horizontal when there is a lot of spare capacity, so higher AD raises output without raising prices. It slopes upwards as the economy nears full capacity and becomes vertical at full employment output.', 'econ', 'def', T, 'lras'),
    B('Define a demand shock and a supply shock.', 'A demand shock is a sudden unexpected change in AD, such as a fall in exports when a trading partner enters recession. A supply shock is a sudden unexpected change in AS, such as a sharp rise in the world price of oil.', 'econ', 'def', T),
]
