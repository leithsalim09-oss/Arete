from kit import *

TOPIC = 'Income and wealth distribution'
SLUG = 'income-wealth-distribution'
T = 'income'

_F = 'font-family="Inter, sans-serif"'
_lorenz = {'type': 'svg', 'alt': 'Lorenz curve: the 45 degree line of equality and a Lorenz curve that sags below it; area A lies between them and area B lies under the Lorenz curve; a second curve further from the line shows more inequality',
           'svg': ('<svg viewBox="0 0 380 290" xmlns="http://www.w3.org/2000/svg">'
                   '<line x1="80" y1="246" x2="80" y2="16" stroke="#8DA3AB" stroke-width="1.5"/><line x1="80" y1="246" x2="310" y2="246" stroke="#8DA3AB" stroke-width="1.5"/>'
                   f'<text x="30" y="131" fill="#8DA3AB" font-size="11" {_F} transform="rotate(-90 30 131)" text-anchor="middle">Cumulative % of income</text>'
                   f'<text x="195" y="274" fill="#8DA3AB" font-size="11" {_F} text-anchor="middle">Cumulative % of households</text>'
                   '<line x1="310" y1="16" x2="310" y2="246" stroke="#8DA3AB" stroke-dasharray="3 3"/>'
                   '<line x1="80" y1="246" x2="310" y2="16" stroke="#E7EEF0" stroke-width="2.2"/>'
                   '<path d="M80 246 Q250 236 310 16" fill="none" stroke="#7FD4B5" stroke-width="2.4"/>'
                   '<path d="M80 246 Q292 246 310 16" fill="none" stroke="#B9ADFF" stroke-width="2" stroke-dasharray="6 4"/>'
                   f'<text x="168" y="104" fill="#E7EEF0" font-size="12" {_F} text-anchor="end">Line of equality</text>'
                   f'<text x="218" y="162" fill="#FFB020" font-size="15" font-weight="700" {_F}>A</text>'
                   f'<text x="284" y="234" fill="#FFB020" font-size="15" font-weight="700" {_F}>B</text>'
                   f'<text x="258" y="112" fill="#7FD4B5" font-size="12" {_F} text-anchor="end">L1</text>'
                   f'<text x="291" y="204" fill="#B9ADFF" font-size="12" {_F}>L2</text>'
                   f'<text x="72" y="20" fill="#8DA3AB" font-size="11" {_F} text-anchor="end">100</text><text x="310" y="260" fill="#8DA3AB" font-size="11" {_F} text-anchor="middle">100</text>'
                   '</svg>')}

CARDS = [
    B('What is the difference between income and wealth?', 'Income is a flow of money received over a period of time, such as wages, rent, interest and profit. Wealth is a stock of assets owned at a point in time, such as property, shares and savings.', 'econ', 'def', T),
    B('What is the difference between equality and equity?', 'Equality means everyone has the same income or wealth. Equity means fairness: a distribution that is judged to be fair, which need not be equal.', 'econ', 'def', T),
    B('What does a Lorenz curve show?', 'The cumulative percentage of income received by the cumulative percentage of households, ranked from poorest to richest. The further the curve is from the 45 degree line of equality, the more unequal the distribution.', 'econ', 'def', T, 'lorenz', dia=_lorenz),
    Z('On a Lorenz diagram the Gini coefficient equals {{c1::A ÷ (A + B)}}. A Gini of {{c2::0}} is perfect equality and a Gini of {{c3::1}} is perfect inequality.', 'econ', 'method', T, 'lorenz'),
    S('How does a Lorenz diagram show rising inequality?', ['The Lorenz curve moves further from the line of equality, from L1 to L2', 'Area A grows', 'So the Gini coefficient rises'], 'econ', 'diagram', T, 'lorenz', dia=_lorenz),
    B('Evaluation: what is a weakness of the Gini coefficient?', 'It is a single number, so different shapes of Lorenz curve can give the same Gini.', 'econ', 'eval', T, 'lorenz'),
    S('Name five causes of inequality in pre-tax incomes.', ['Differences in marginal revenue product', 'Differences in education and skills', 'Discrimination', 'Immobility of labour', 'Unequal wealth producing rent, interest and dividends'], 'econ', 'recall', T, 'causes'),
    B('Why do skilled workers earn more than unskilled workers?', 'Their skills are scarce and they are more productive, so their MRP is higher.', 'econ', 'chain', T, 'causes'),
    B('Define absolute poverty.', 'When a household\'s income is too low to pay for the basic necessities of life: food, shelter, clothing and clean water.', 'econ', 'def', T, 'poverty'),
    B('Define relative poverty.', 'When a household\'s income is below a set share of the average income in that country. The UK measure is below 60% of median household income.', 'econ', 'def', T, 'poverty'),
    S('Name five policies a government can use to reduce income inequality.', ['Progressive income tax', 'Means-tested welfare benefits', 'A higher national minimum wage',
                                                                              'Spending on education and training', 'Inheritance tax to reduce wealth inequality'], 'econ', 'recall', T, 'policy'),
    S('Name three benefits of reducing inequality.', ['Higher spending, because poorer households have a higher marginal propensity to consume', 'Less relative poverty, so better health and education', 'More social cohesion and less crime'], 'econ', 'recall', T, 'policy'),
    S('Name three costs of reducing inequality.', ['Higher taxes reduce the incentive to work and invest', 'Benefits can create a poverty trap', 'Less reward for taking risks and gaining skills'], 'econ', 'recall', T, 'policy'),
    B('Why does wealth inequality feed income inequality?', 'Wealth produces income from rent, interest and dividends.', 'econ', 'chain', T),
    B('Why does wealth inequality cut social mobility?', 'Wealth passes between generations through inheritance.', 'econ', 'chain', T),
    B('Evaluation: why is income inequality easier to reduce than wealth inequality?', 'Income can be redistributed quickly through tax and benefits, but wealth taxes are hard to collect.', 'econ', 'eval', T),
]
