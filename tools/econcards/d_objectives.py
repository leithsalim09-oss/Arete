from kit import *

TOPIC = 'Macroeconomic objectives and policy'
SLUG = 'macro-objectives'
T = 'objectives'

_F = 'font-family="Inter, sans-serif"'
_phillips = {'type': 'svg', 'alt': 'Phillips curves: the short-run Phillips curve SRPC1 slopes down; higher expected inflation shifts it up to SRPC2; the long-run Phillips curve LRPC is vertical at the natural rate of unemployment',
             'svg': ('<svg viewBox="0 0 380 290" xmlns="http://www.w3.org/2000/svg">'
                     '<line x1="56" y1="246" x2="56" y2="14" stroke="#8DA3AB" stroke-width="1.5"/><line x1="56" y1="246" x2="360" y2="246" stroke="#8DA3AB" stroke-width="1.5"/>'
                     f'<text x="12" y="130" fill="#8DA3AB" font-size="12" {_F} transform="rotate(-90 12 130)" text-anchor="middle">Inflation rate</text>'
                     f'<text x="208" y="276" fill="#8DA3AB" font-size="12" {_F} text-anchor="middle">Unemployment rate</text>'
                     '<path d="M80 60 Q130 210 330 232" fill="none" stroke="#E7EEF0" stroke-width="2.4"/>'
                     '<path d="M110 20 Q160 170 350 192" fill="none" stroke="#B9ADFF" stroke-width="2.4"/>'
                     '<line x1="190" y1="20" x2="190" y2="246" stroke="#7FD4B5" stroke-width="2.4"/>'
                     f'<text x="296" y="222" fill="#E7EEF0" font-size="13" {_F}>SRPC1</text><text x="300" y="176" fill="#B9ADFF" font-size="13" {_F}>SRPC2</text>'
                     f'<text x="196" y="30" fill="#7FD4B5" font-size="13" {_F}>LRPC</text><text x="190" y="260" fill="#E7EEF0" font-size="12" text-anchor="middle" {_F}>NRU</text>'
                     '</svg>')}

CARDS = [
    S('Name the four main macroeconomic objectives of UK governments.',
      ['Economic growth', 'Low and stable inflation, the 2% CPI target', 'Low unemployment', 'A satisfactory current account balance'],
      'econ', 'recall', T),
    B('Define cyclical unemployment.', 'Unemployment caused by a lack of aggregate demand, usually in a recession.', 'econ', 'def', T, 'unemployment'),
    B('Define structural unemployment.', 'Long-term unemployment caused by a mismatch between workers\' skills or location and the jobs available, often after an industry declines.', 'econ', 'def', T, 'unemployment'),
    B('Define frictional unemployment.', 'Short-term unemployment of workers moving between jobs.', 'econ', 'def', T, 'unemployment'),
    B('Define seasonal unemployment.', 'Unemployment caused by regular changes in demand at certain times of the year. Example: tourism workers in winter.', 'econ', 'def', T, 'unemployment'),
    B('Define real wage unemployment.', 'Unemployment caused when real wages are held above the market-clearing level, creating an excess supply of labour.', 'econ', 'def', T, 'unemployment'),
    B('Define the natural rate of unemployment.', 'The rate of unemployment when the labour market is in equilibrium, made up of frictional and structural unemployment. It never includes cyclical unemployment.', 'econ', 'def', T, 'unemployment'),
    S('Explain the factors which determine the natural rate of unemployment. [15 marks]',
      ['The NRU is the unemployment left when the labour market is in equilibrium: frictional plus structural',
       'Occupational immobility: workers lack the skills for the jobs available',
       'Geographical immobility: high housing costs stop workers moving to where jobs are',
       'Information: poor information about vacancies lengthens job search, raising frictional unemployment',
       'Benefits: generous out-of-work benefits reduce the incentive to take a job',
       'Labour market rigidities: high minimum wages and union power cause real wage unemployment',
       'The pace of structural change: technology destroys jobs faster than workers retrain',
       'Supply-side policies such as training lower the NRU'],
      'econ', 'exam', T, 'unemployment', 'twin-2024-p2-q11'),
    B('Define inflation.', 'A sustained rise in the general price level.', 'econ', 'def', T, 'inflation'),
    B('Define deflation and disinflation.', 'Deflation is a sustained fall in the general price level. Disinflation is a fall in the rate of inflation, so prices are still rising but more slowly.', 'econ', 'def', T, 'inflation'),
    B('Define demand-pull inflation.', 'Inflation caused by AD growing faster than the economy\'s ability to supply, often with a positive output gap.', 'econ', 'def', T, 'inflation'),
    B('Define cost-push inflation.', 'Inflation caused by rising costs of production, such as wages and imported raw materials, shifting SRAS left.', 'econ', 'def', T, 'inflation'),
    Z('The Fisher equation: {{c1::MV = PT}}. If V and T are constant, a rise in the {{c2::money supply}} causes an equal rise in the {{c3::price level}}.', 'econ', 'method', T, 'inflation'),
    B('UK example of cost-push inflation.', 'CPI inflation reached 11.1% in October 2022, mainly because world energy and food prices rose after Russia invaded Ukraine.', 'econ', 'example', T, 'inflation'),
    S('Name four costs of high inflation.',
      ['It erodes the real incomes of people on fixed incomes and savers', 'Menu and shoe leather costs for firms and households',
       'UK exports become less price competitive, worsening the current account', 'Uncertainty discourages firms from investing'],
      'econ', 'recall', T, 'inflation'),
    S('Name three reasons why deflation can be damaging.',
      ['Consumers delay spending because they expect lower prices, so AD falls', 'The real value of debt rises, so borrowers cut spending',
       'Firms cut output and jobs, which can cause a deflationary spiral'], 'econ', 'recall', T, 'inflation'),
    S('With the help of a diagram, explain the short-run and long-run Phillips curves.',
      ['The short-run Phillips curve shows an inverse relationship between unemployment and inflation',
       'Higher AD cuts unemployment but raises inflation, a movement along SRPC1',
       'Workers then expect higher inflation and bargain for higher wages, so the SRPC shifts up to SRPC2',
       'Unemployment returns to the natural rate with higher inflation',
       'The long-run Phillips curve is vertical at the natural rate of unemployment',
       'So in the long run there is no trade-off: only supply-side policies can cut unemployment permanently'],
      'econ', 'exam', T, 'phillips', dia=_phillips),
    S('Name three conflicts between macroeconomic objectives.',
      ['Growth against inflation: rapid demand-led growth raises inflation', 'Growth against the current account: higher incomes raise imports',
       'Low unemployment against low inflation: the short-run Phillips curve trade-off'], 'econ', 'recall', T),
]
