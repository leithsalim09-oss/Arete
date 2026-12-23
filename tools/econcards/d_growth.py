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
    B('What causes short-run economic growth?', 'A rise in AD that uses spare capacity.', 'econ', 'def', T),
    S('Name three causes of long-run economic growth.', ['More factors of production, such as net migration', 'Better skills from education and training', 'Investment in capital and new technology'], 'econ', 'recall', T),
    S('How does research and development raise long-run growth?', ['New technology raises the productivity of labour and capital', 'LRAS shifts right from LRAS1 to LRAS2', 'Potential output rises from Y1 to Y2'], 'econ', 'diagram', T, dia=_lras),
    S('Name four benefits of economic growth.', ['Higher real incomes and living standards', 'Lower unemployment', 'Higher tax revenue for public services', 'More profit for firms to invest'], 'econ', 'recall', T),
    S('Name four costs of economic growth.', ['Pollution and depletion of resources', 'Inflation if growth exceeds the trend rate', 'Wider inequality', 'A current account deficit as imports rise'], 'econ', 'recall', T),
    B('Define sustainable growth.', 'Growth that meets the needs of the present without reducing the ability of future generations to meet their own needs.', 'econ', 'def', T),
    S('Name four causes of economic instability.',
      ['Rapid growth of credit and debt', 'Asset price bubbles', 'Speculation', 'Animal spirits and herding behaviour'], 'econ', 'recall', T, 'cycle'),
]
