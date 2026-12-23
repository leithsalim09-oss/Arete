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
    S('Explain how supply-side policies can help to achieve a low, stable rate of inflation. [15 marks]',
      ['Supply-side policies raise the productive capacity of the economy, shifting LRAS right',
       'Training raises labour productivity, so unit labour costs fall and SRAS shifts right',
       'Deregulation and privatisation raise competition, so firms cut costs and prices',
       'Infrastructure spending cuts transport costs for firms',
       'With more capacity, AD can grow without creating a positive output gap, so demand-pull inflation stays low',
       'Lower costs reduce cost-push inflation',
       'Diagram: LRAS shifts right, so the price level falls and real output rises'],
      'econ', 'exam', T, 'twin-2025-p2-q11'),
    S('With the help of a diagram, explain the Laffer curve.',
      ['At a zero tax rate, tax revenue is zero', 'As the rate rises, revenue rises up to a maximum at t*',
       'Above t*, higher rates reduce the incentive to work, invest and declare income, so revenue falls',
       'So cutting a tax rate that is above t* can raise tax revenue'], 'econ', 'diagram', T, 'free-market', dia=_laffer),
    S('Name six evaluation points for any supply-side policy.',
      ['Time lags: training and infrastructure take years to raise LRAS',
       'Cost: the opportunity cost of spending, and lost revenue from tax cuts',
       'Supply-side policies also affect AD, which can raise inflation in the short run',
       'Without enough AD, extra capacity is not used',
       'Government failure: projects can overrun and pick the wrong industries',
       'Effects are hard to measure because many factors change at once'],
      'econ', 'essay', T, 'evaluation'),
    B('Example for the time lag evaluation point.', 'The Apprenticeship Levy began in April 2017, a 0.5% charge on employers with a pay bill over £3 million, but apprenticeship starts fell at first, so any rise in productivity takes years to appear.', 'econ', 'example', T, 'evaluation'),
    B('Example for the corporation tax evaluation point.', 'UK corporation tax was cut from 28% in 2010 to 19% by 2017, yet UK business investment stayed among the lowest in the G7. It rose to 25% in April 2023.', 'econ', 'example', T, 'evaluation'),
    B('Example for the government failure evaluation point.', 'HS2: costs rose far above early estimates and the leg north of Birmingham was cancelled in October 2023.', 'econ', 'example', T, 'evaluation'),
    B('Example for the income tax cut and inequality evaluation point.', 'The top rate of income tax was cut from 50p to 45p in April 2013, which benefited only the highest earners and so widened inequality.', 'econ', 'example', T, 'evaluation'),
    B('Example of an investment incentive.', 'Full expensing, introduced in April 2023 and made permanent in November 2023, lets companies deduct the full cost of new plant and machinery from taxable profits in the year they buy it.', 'econ', 'example', T, 'free-market'),
    S('Plan: evaluate the view that supply-side improvements in the UK economy can best be achieved through the use of interventionist policies. [25 marks]',
      ['Analysis: interventionist policies such as training and infrastructure fix market failures, since firms underinvest in training',
       'Analysis: free-market policies such as tax cuts raise incentives to work and invest, shifting LRAS right',
       'Evaluation: interventionist policies take years to work and cost public money',
       'Evaluation: free-market policies can widen inequality and may not work: corporation tax cuts did not raise UK investment much',
       'Evaluation: some free-market policies need intervention, such as laws to reform unions',
       'Evaluation: effectiveness depends on the problem: low UK productivity suggests skills and infrastructure gaps',
       'Conclusion: a mix works best; interventionist policies suit the UK\'s low investment and skills gaps'],
      'econ', 'essay', T, 'twin-2022-p2-q12'),
]
