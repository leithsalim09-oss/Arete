from kit import *

TOPIC = 'Production, costs and revenue'
SLUG = 'production-costs-revenue'
T = 'costs'

_F = 'font-family="Inter, sans-serif"'
_lrac = {'type': 'svg', 'alt': 'Long-run average cost curve: LRAC falls as output rises because of economies of scale, is flat from the minimum efficient scale MES, then rises because of diseconomies of scale',
         'svg': ('<svg viewBox="0 0 380 290" xmlns="http://www.w3.org/2000/svg">'
                 '<line x1="56" y1="246" x2="56" y2="14" stroke="#8DA3AB" stroke-width="1.5"/><line x1="56" y1="246" x2="360" y2="246" stroke="#8DA3AB" stroke-width="1.5"/>'
                 f'<text x="12" y="130" fill="#8DA3AB" font-size="12" {_F} transform="rotate(-90 12 130)" text-anchor="middle">Average cost</text>'
                 f'<text x="208" y="276" fill="#8DA3AB" font-size="12" {_F} text-anchor="middle">Output</text>'
                 '<path d="M76 40 Q130 170 180 170 L260 170 Q300 170 340 80" fill="none" stroke="#E7EEF0" stroke-width="2.4"/>'
                 '<line x1="180" y1="170" x2="180" y2="246" stroke="#8DA3AB" stroke-dasharray="3 3"/>'
                 f'<text x="180" y="260" fill="#E7EEF0" font-size="12" text-anchor="middle" {_F}>MES</text><text x="342" y="74" fill="#E7EEF0" font-size="13" {_F} text-anchor="end">LRAC</text>'
                 f'<text x="96" y="200" fill="#8DA3AB" font-size="11" {_F}>Economies</text><text x="96" y="213" fill="#8DA3AB" font-size="11" {_F}>of scale</text>'
                 f'<text x="276" y="200" fill="#8DA3AB" font-size="11" {_F}>Diseconomies</text><text x="276" y="213" fill="#8DA3AB" font-size="11" {_F}>of scale</text>'
                 '</svg>')}

CARDS = [
    B('Define labour productivity.', 'Output per worker over a period of time.', 'econ', 'def', T),
    S('A factory with 40 workers produces 2600 units a week. After new machines, 36 workers produce 2700 units. Calculate the percentage change in labour productivity to one decimal place. [2 marks]',
      ['Productivity rises from 2600 ÷ 40 = 65 to 2700 ÷ 36 = 75 units per worker', 'Change = 10 ÷ 65 × 100 = 15.4%'], 'econ', 'calc', T),
    B('Define the division of labour.', 'Splitting production into separate tasks, each done by a different worker who specialises in it.', 'econ', 'def', T, 'specialisation'),
    S('Name three benefits and two costs of the division of labour.', ['Benefit: workers become skilled at their task, raising productivity', 'Benefit: no time is lost moving between tasks',
                                                                    'Benefit: machines can be used for repetitive tasks', 'Cost: repetitive work lowers motivation',
                                                                    'Cost: production stops if one stage fails'], 'econ', 'recall', T, 'specialisation'),
    B('Why does specialisation need money as a medium of exchange?', 'Specialists produce only one thing and must trade for everything else. Money avoids the need for a double coincidence of wants under barter.', 'econ', 'def', T, 'specialisation'),
    B('What is the difference between the short run and the long run?', 'In the short run at least one factor of production is fixed. In the long run all factors are variable.', 'econ', 'def', T),
    B('State the law of diminishing marginal returns.', 'In the short run, as more of a variable factor is added to a fixed factor, the marginal product of the variable factor eventually falls.', 'econ', 'def', T),
    B('Define increasing, constant and decreasing returns to scale.', 'When all inputs rise by a given percentage, output rises by a larger percentage with increasing returns, by the same percentage with constant returns and by a smaller percentage with decreasing returns.', 'econ', 'def', T),
    Z('Average cost = {{c1::total cost ÷ output}}. Marginal cost = {{c2::change in total cost ÷ change in output}}. Total cost = {{c3::fixed cost + variable cost}}.', 'econ', 'method', T),
    S('A firm\'s total cost is £500 at 100 units and £560 at 110 units. Calculate the marginal cost of each of the extra units and the average cost at 110 units.',
      ['Marginal cost = 60 ÷ 10 = £6 a unit', 'Average cost = 560 ÷ 110 = £5.09'], 'econ', 'calc', T),
    S('Name five internal economies of scale.', ['Technical: larger, more efficient machines', 'Purchasing: bulk-buying discounts', 'Financial: cheaper borrowing for large firms',
                                                 'Managerial: specialist managers', 'Risk-bearing: spreading risk across many products and markets'], 'econ', 'recall', T, 'scale'),
    B('Define external economies of scale.', 'Falls in a firm\'s average costs that come from the growth of the whole industry. Example: a pool of skilled workers when firms cluster in one area.', 'econ', 'def', T, 'scale'),
    S('Name three causes of diseconomies of scale.', ['Communication problems in a large firm', 'Coordination and control problems', 'Lower worker motivation'], 'econ', 'recall', T, 'scale'),
    S('With the help of a diagram, explain the shape of the long-run average cost curve and the minimum efficient scale.',
      ['LRAC falls at first as output rises because of economies of scale',
       'The minimum efficient scale is the lowest output at which long-run average cost is minimised',
       'LRAC may then be flat over a range of output, with constant returns to scale',
       'At high output LRAC rises because of diseconomies of scale',
       'A high MES compared with market size means only a few firms survive, so the industry is concentrated'],
      'econ', 'diagram', T, 'scale', dia=_lrac),
    S('Explain, using examples, how the existence of economies and diseconomies of scale affect firms\' average costs of production. [15 marks]',
      ['Economies of scale are falls in long-run average cost as output rises',
       'Technical: a large car maker uses automated production lines, spreading their cost over more units',
       'Purchasing: Tesco buys in bulk and gets lower prices per unit from suppliers',
       'Financial: large firms borrow at lower interest rates because they are seen as less risky',
       'External economies: firms in the same area share skilled labour and suppliers',
       'Diseconomies of scale are rises in long-run average cost as output rises',
       'Poor communication and coordination in very large firms raise average cost',
       'Diagram: LRAC falls to the MES, then rises with diseconomies',
       'Diseconomies of scale are not diminishing returns: they happen in the long run when all factors vary'],
      'econ', 'exam', T, 'scale', 'twin-2024-p1-q13'),
    B('Why is the average revenue curve the demand curve?', 'Average revenue is total revenue divided by quantity, which equals the price, and the demand curve shows the price at each quantity.', 'econ', 'def', T, 'revenue'),
    Z('Total revenue = {{c1::price × quantity}}. Marginal revenue = {{c2::change in total revenue ÷ change in quantity}}. Total revenue is at its maximum when marginal revenue is {{c3::zero}}.', 'econ', 'method', T, 'revenue'),
    B('What is the difference between normal and supernormal profit?', 'Normal profit is the minimum profit needed to keep a firm in the industry, where total revenue equals total cost including opportunity cost. Supernormal profit is any profit above that.', 'econ', 'def', T, 'profit'),
    S('Explain the role of profit in a market economy. [15 marks]',
      ['Profit is total revenue minus total cost',
       'Signal: high profits show which goods consumers want',
       'Incentive: supernormal profit attracts new firms into a market, raising supply',
       'Losses signal firms to leave, freeing resources for other uses',
       'Profit is a reward for enterprise and risk-taking',
       'Retained profit is the main source of finance for investment, raising productivity',
       'Profit funds research and development, raising dynamic efficiency',
       'So profit allocates resources to where they are most valued'],
      'econ', 'exam', T, 'profit', 'twin-2018-p1-q13'),
    B('What is the difference between invention and innovation?', 'Invention is creating a new idea. Innovation is putting an invention into commercial use.', 'econ', 'def', T, 'technology'),
    B('Define creative destruction.', 'When new technology and innovation create new products and markets while destroying old ones. Example: streaming replacing DVD rental.', 'econ', 'def', T, 'technology'),
]
