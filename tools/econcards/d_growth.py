from kit import *

TOPIC = 'Economic growth'
SLUG = 'economic-growth'
T = 'growth'

_lras = axes('R&D raises productivity: LRAS shifts right from LRAS1 to LRAS2, potential output rises from Y1 to Y2',
             'Real GDP', 'Price level',
             [line('L1', 'LRAS1', (50, 4), (50, 96), C_S), line('L2', 'LRAS2', (72, 4), (72, 96), C_NEW), line('AD', 'AD', *D1)],
             [eq('E1', 'L1', 'AD', 'P1', 'Y1'), eq('E2', 'L2', 'AD', 'P2', 'Y2')], [('L1', 'L2')])

CARDS = [
    B('Define economic growth.', 'An increase in the real GDP of an economy over time.', 'econ', 'def', T),
    B('What is the difference between short-run and long-run economic growth?', 'Short-run growth is a rise in actual output, using spare capacity, caused by a rise in AD. Long-run growth is a rise in the productive potential of the economy, shown by LRAS shifting right.', 'econ', 'def', T),
    B('Define a recession.', 'Two consecutive quarters of negative real GDP growth.', 'econ', 'def', T, 'cycle'),
    B('Define a positive output gap.', 'When actual output is above potential output, so resources are overused and inflation tends to rise.', 'econ', 'def', T, 'cycle'),
    B('Define a negative output gap.', 'When actual output is below potential output, so there is spare capacity and unemployment.', 'econ', 'def', T, 'cycle'),
    S('Name the four phases of the economic cycle.', ['Boom', 'Downturn', 'Recession', 'Recovery'], 'econ', 'recall', T, 'cycle'),
    S('Name four indicators used to judge where an economy is in the economic cycle.',
      ['Real GDP growth', 'Unemployment', 'Inflation', 'Business and consumer confidence'], 'econ', 'recall', T, 'cycle'),
    S('Explain possible causes of economic growth. [15 marks]',
      ['Short run: a rise in AD from consumption, investment, government spending and net exports uses spare capacity',
       'Lower interest rates raise consumption and investment, shifting AD right',
       'Long run: a rise in the quantity of factors, such as net migration raising the labour force',
       'A rise in the quality of factors: education and training raise labour productivity',
       'Investment in capital and new technology raises productivity',
       'Each long-run cause shifts LRAS right, raising potential output',
       'Example: UK real GDP grew strongly in 2021 after the 2020 lockdowns, as consumption recovered and AD rose'],
      'econ', 'exam', T, 'twin-2023-p2-q13'),
    S('With the help of a diagram, explain how investment in research and development can help to increase the long-run growth rate of an economy. [9 marks]',
      ['R&D leads to new technology and better production methods',
       'This raises the productivity of labour and capital',
       'The productive capacity of the economy rises, so LRAS shifts right from LRAS1 to LRAS2',
       'Potential output rises from Y1 to Y2',
       'New products and processes keep raising productivity, so growth can be sustained',
       'Without a matching rise in AD the price level falls from P1 to P2'],
      'econ', 'exam', T, 'twin-2021-nov-p2-q07', dia=_lras),
    S('Name four benefits and four costs of economic growth.',
      ['Benefit: higher real incomes and living standards', 'Benefit: lower unemployment', 'Benefit: higher tax revenue for public services',
       'Benefit: firms earn more profit to invest', 'Cost: pollution and depletion of resources', 'Cost: inflation if growth exceeds the trend rate',
       'Cost: inequality can widen', 'Cost: a current account deficit as imports rise'], 'econ', 'recall', T),
    B('Define sustainable growth.', 'Growth that meets the needs of the present without reducing the ability of future generations to meet their own needs.', 'econ', 'def', T),
    S('Name four causes of economic instability.',
      ['Rapid growth of credit and debt', 'Asset price bubbles', 'Speculation', 'Animal spirits and herding behaviour'], 'econ', 'recall', T, 'cycle'),
]
