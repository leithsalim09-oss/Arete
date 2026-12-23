from kit import *

TOPIC = 'Measures of economic performance'
SLUG = 'measures-of-performance'
T = 'measures'

CARDS = [
    B('Define real GDP.', 'The value of all goods and services produced in an economy in a year, adjusted for inflation.', 'econ', 'def', T),
    B('Why is real GDP per capita a better measure of living standards than real GDP?', 'It divides output by the population, so it shows the average output per person rather than the size of the economy.', 'econ', 'def', T),
    B('What is the difference between the CPI and the RPI?', 'The RPI includes housing costs such as mortgage interest payments and council tax, which the CPI leaves out. The CPI is the measure used for the 2% inflation target.', 'econ', 'def', T, 'inflation'),
    B('How is the CPI constructed?', 'A survey finds what an average household spends on a basket of goods and services. Each item is weighted by its share of spending, and price changes are measured each month against a base year of 100.', 'econ', 'def', T, 'inflation'),
    Z('Index number = {{c1::value in the year}} ÷ {{c2::value in the base year}} × {{c3::100}}, with no units', 'econ', 'method', T, 'index'),
    S('Real GDP was £250bn in 2015 and £286.3bn in 2018. With 2015 as the base year, calculate the index of real GDP in 2018 to one decimal place. [2 marks]',
      ['286.3 ÷ 250 × 100', '114.5'], 'econ', 'calc', T, 'index', 'shape-2022-p2-q01'),
    Z('Real value = {{c1::nominal value}} ÷ {{c2::price index}} × 100', 'econ', 'method', T, 'real'),
    S('A worker\'s pay rose from £30 000 to £33 000 while the price index rose from 100 to 115. Calculate the percentage change in real pay to one decimal place. [2 marks]',
      ['Real pay = 33 000 ÷ 115 × 100 = £28 696', 'Change = (28 696 − 30 000) ÷ 30 000 × 100 = −4.3%'], 'econ', 'calc', T, 'real'),
    Z('Percentage change = {{c1::(new − old) ÷ old}} × 100', 'econ', 'method', T),
    B('What is the difference between a percentage change and a percentage point change?', 'A percentage point change is the difference between two percentages. A rise in the unemployment rate from 4% to 5% is 1 percentage point, which is a 25% rise.', 'econ', 'def', T),
    B('What is the difference between the claimant count and the Labour Force Survey measure of unemployment?', 'The claimant count counts people claiming unemployment benefits. The Labour Force Survey counts people without a job who have looked for work in the past four weeks and can start within two weeks, the ILO definition. The LFS measure is usually higher.', 'econ', 'def', T, 'unemployment'),
    B('Define purchasing power parity.', 'An exchange rate that equalises the purchasing power of currencies, so the same basket of goods costs the same in each country.', 'econ', 'def', T, 'living-standards'),
    S('Explain the main limitations of using national income data to assess differences in living standards between countries. [15 marks]',
      ['GDP per capita is an average, so it hides the distribution of income: a high Gini coefficient means many are poor',
       'The hidden economy is not recorded, so GDP understates output where it is large',
       'Non-market output such as housework and subsistence farming is left out, which is larger in developing countries',
       'Exchange rates distort comparisons, so PPP exchange rates are needed',
       'GDP ignores the quality of life: leisure time, life expectancy, education and pollution',
       'Output that harms welfare, such as cleaning up pollution, still adds to GDP',
       'Data quality differs between countries'],
      'econ', 'exam', T, 'living-standards', 'twin-2025-p2-q13'),
]
