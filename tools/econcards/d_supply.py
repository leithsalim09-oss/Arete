from kit import *

TOPIC = 'Supply-side policies'
SLUG = 'supply-side-policies'
T = 'supply-side'

_F = 'font-family="Inter, sans-serif"'
_laffer = {'type': 'svg', 'alt': 'Laffer curve: tax revenue rises with the tax rate up to t*, where revenue is at its maximum, then falls as the rate rises towards 100%',
           'svg': ('<svg viewBox="0 0 380 290" xmlns="http://www.w3.org/2000/svg">'
                   '<line x1="56" y1="246" x2="56" y2="14" stroke="#8DA3AB" stroke-width="1.5"/><line x1="56" y1="246" x2="360" y2="246" stroke="#8DA3AB" stroke-width="1.5"/>'
                   f'<text x="12" y="130" fill="#8DA3AB" font-size="12" {_F} transform="rotate(-90 12 130)" text-anchor="middle">Tax revenue</text>'
                   f'<text x="208" y="276" fill="#8DA3AB" font-size="12" {_F} text-anchor="middle">Tax rate</text>'
                   '<path d="M56 246 C120 20 260 20 330 246" fill="none" stroke="#E7EEF0" stroke-width="2.4"/>'
                   '<line x1="193" y1="78" x2="193" y2="246" stroke="#8DA3AB" stroke-dasharray="3 3"/>'
                   f'<text x="193" y="260" fill="#E7EEF0" font-size="12" text-anchor="middle" {_F}>t*</text><text x="330" y="260" fill="#E7EEF0" font-size="12" text-anchor="middle" {_F}>100%</text>'
                   f'<text x="56" y="260" fill="#E7EEF0" font-size="12" text-anchor="middle" {_F}>0</text>'
                   '</svg>')}

CARDS = [
    B('What is the difference between supply-side policies and supply-side improvements?', 'Supply-side policies are government measures to raise the productive potential of the economy. Supply-side improvements are any rise in productive potential, and often come from the private sector, such as firms investing in new technology.', 'econ', 'def', T),
    S('Name four free-market supply-side policies.', ['Cutting income tax and corporation tax', 'Privatisation', 'Deregulation', 'Reducing trade union power and making labour markets more flexible'],
      'econ', 'recall', T, 'free-market'),
    S('Name four interventionist supply-side policies.', ['Spending on education and training', 'Spending on infrastructure', 'Subsidies for research and development', 'Industrial policy to support particular industries and regions'],
      'econ', 'recall', T, 'interventionist'),
    B('How do supply-side policies help keep inflation low?', 'They shift LRAS right, so AD can grow without creating a positive output gap.', 'econ', 'chain', T),
    B('How does training reduce cost-push inflation?', 'It raises labour productivity, so unit labour costs fall.', 'econ', 'chain', T),
    S('What does the Laffer curve show?', ['Tax revenue rises with the tax rate up to a maximum at t*', 'Above t*, higher rates cut the incentive to work and declare income, so revenue falls', 'So cutting a rate above t* can raise revenue'], 'econ', 'diagram', T, dia=_laffer),
    S('Name six evaluation points for any supply-side policy.', ['Time lags', 'Opportunity cost', 'They also shift AD', 'Extra capacity is unused without enough AD', 'Government failure', 'Effects are hard to measure'], 'econ', 'eval', T),
    B('Example for the time lag evaluation point.', 'The Apprenticeship Levy began in April 2017, a 0.5% charge on employers with a pay bill over £3 million, but apprenticeship starts fell at first, so any rise in productivity takes years to appear.', 'econ', 'example', T, 'evaluation'),
    B('Example for the corporation tax evaluation point.', 'UK corporation tax was cut from 28% in 2010 to 19% by 2017, yet UK business investment stayed among the lowest in the G7. It rose to 25% in April 2023.', 'econ', 'example', T, 'evaluation'),
    B('Example for the government failure evaluation point.', 'HS2: costs rose far above early estimates and the leg north of Birmingham was cancelled in October 2023.', 'econ', 'example', T, 'evaluation'),
    B('Example for the income tax cut and inequality evaluation point.', 'The top rate of income tax was cut from 50p to 45p in April 2013, which benefited only the highest earners and so widened inequality.', 'econ', 'example', T, 'evaluation'),
    B('Example of an investment incentive.', 'Full expensing, introduced in April 2023 and made permanent in November 2023, lets companies deduct the full cost of new plant and machinery from taxable profits in the year they buy it.', 'econ', 'example', T, 'free-market'),
    B('Why do firms underinvest in training?', 'Trained workers can leave for rival firms, so the firm does not get the full benefit.', 'econ', 'chain', T),
]
