"""Production, market structures, perfect competition and monopoly: more multiple choice (Leith, 26 Dec 2026). Twins of the AQA questions that had none, then new ones."""
from mcfig import *

def register(B):
    production(Topic(B, 'Production, costs and revenue', 'mpr'))
    structures(Topic(B, 'Market structures', 'mms'))
    monopoly(Topic(B, 'Perfect competition and monopoly', 'mpc'))

def ucurve(x0, y0, a, lo, hi, n=40):
    """a U-shaped average cost curve with its lowest point at (x0, y0), and the marginal cost curve that cuts it there"""
    xs = [lo + (hi - lo) * k / n for k in range(n + 1)]
    ac = [(x, y0 + a * (x - x0) ** 2) for x in xs]
    mc = [(x, y0 + a * (x - x0) ** 2 + 2 * a * x * (x - x0)) for x in xs]   # MC = AC + Q x slope of AC
    return ac, [(x, y) for x, y in mc if 2 <= y <= 96]

def production(T):
    PR, SP, RT, CO, EC, RV, PF, TC = 'Productivity', 'Specialisation and the division of labour', 'Diminishing returns and returns to scale', 'Costs', 'Economies of scale', 'Revenue', 'Profit', 'Technological change'
    mc, nu = T.mc, T.num
    # ---- twins of past questions
    mc(RT, (1690, 'returns to scale from a table'), 'AQA 2017 P3 MCQ 05', 'The table shows a firm\'s inputs and output.\n\n' + tab(['Plan', 'Workers', 'Machines', 'Output'], ['A', 10, 4, 100], ['B', 20, 8, 200], ['C', 30, 12, 330], ['D', 40, 12, 400]) + '\n\nBetween which two plans does the firm have constant returns to scale?',
       'A and B', ['A and C', 'B and C', 'B and D', 'C and D'],
       'Returns to scale compare plans in which all inputs change by the same percentage. From A to B inputs and output both double: constant returns. From B to C inputs rise by 50% and output by 65%: increasing returns. From C to D only labour changes, so this is about the short run.')
    mc(TC, (1590, 'invention against innovation'), 'AQA 2017 P3 MCQ 06', 'A scientist discovers a new material. Ten years later a firm uses it to make lighter bicycles that sell well. Which one of the following is correct?',
       'The discovery is an invention and the bicycle an innovation', ['The discovery is an innovation and the bicycle an invention', 'Both are inventions, because both are new', 'Both are innovations, because the material is sold', 'Neither is technological change, because bicycles existed before'],
       'An invention is a new idea or discovery. An innovation puts it to use in a product or method that is sold. Many inventions never become innovations.')
    nu(PF, (1660, 'output with the highest total profit, not the highest profit for each unit'), 'AQA 2017 P3 MCQ 07', 'The table shows a firm\'s revenue and cost for each unit.\n\n' + tab(['Output', 100, 200, 300, 400, 500], ['Price (£)', 20, 18, 16, 14, 12], ['ATC (£)', 15, 11, 10, 10, '10.50']) + '\n\nWhich of these outputs brings the most profit?',
       300, [100, 200, 400, 500], lambda v: num(v), 'Profit is (price − average cost) × output: £500, £1 400, £1 800, £1 600 and £750. It is highest at 300. The profit on each unit is largest at 200 (£7), but there it is earned on fewer units.')
    nu(RT, (1690, 'where diminishing returns begin, from average product'), 'AQA 2018 P3 MCQ 14', 'The table shows a firm\'s average product of labour. Its other inputs are fixed.\n\n' + tab(['Workers', 1, 2, 3, 4, 5], ['Average', 10, 12, 14, 13, 12]) + '\n\nWith which worker do diminishing marginal returns begin?',
       4, [2, 3, 5], lambda v: 'The %s' % {2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth'}[int(v)], 'Total product is 10, 24, 42, 52 and 60, so marginal product is 10, 14, 18, 10 and 8. It falls for the first time with the fourth worker. Marginal product has to be worked out from totals, as the average changes more slowly.')
    mc(EC, (1610, 'economies of scale and LRAC'), 'AQA 2018 P3 MCQ 20', 'Over a range of output a firm\'s long-run average cost falls. Which one of the following could explain this?',
       'It can use larger machines at full capacity', ['It has too many levels of management', 'It pays its fixed costs over fewer units', 'It meets diminishing returns to a fixed factor', 'Its workers feel that nobody notices their work'],
       'Large machines cost less for each unit if they are kept busy: a technical economy of scale. Long chains of command and bored workers cause diseconomies. Fixed factors and diminishing returns belong to the short run.')
    nu(CO, (1650, 'fixed cost found first, then AFC'), 'AQA 2019 P3 MCQ 11', 'The table shows a firm\'s total cost.\n\n' + tab(['Output', 0, 10, 20, 30, 40], ['Cost (£)', 240, 400, 520, 660, 880]) + '\n\nWhat is average fixed cost at an output of 30?',
       8, [22, 14, 240, 6, 12], P2, 'Total cost at an output of 0 is fixed cost: £240. Average fixed cost is 240 ÷ 30 = £8. The average total cost is 660 ÷ 30 = £22, of which £14 is variable.')
    f = svg_plot(xmax=100, ymax=600, xticks=[0, 20, 40, 60, 80, 100], yticks=[0, 100, 200, 300, 400, 500, 600], lines=[([(x, F(20 * x) - F(x * x, 5)) for x in range(0, 97, 4)], 'TR', (2, 4), False)], xlabel='Output', ylabel='Total revenue (£)', alt='A total revenue curve that rises to £500 at an output of 50 and then falls', guides=[(50, 500)])
    mc(RV, (1720, 'AR and MR from the shape of TR'), 'AQA Nov 2020 P3 MCQ 11', 'Figure 1 shows a firm\'s total revenue (TR) curve. Which statement about an output of 50 is correct?',
       'Average revenue is £10 and marginal revenue is zero', ['Average revenue is £10 and marginal revenue is £10', 'Average revenue is zero and marginal revenue is £10', 'Average revenue is £500 and marginal revenue is zero', 'Average revenue and marginal revenue are both zero'],
       'Average revenue is 500 ÷ 50 = £10, which is the price. The TR curve is flat at its highest point, so one more unit adds nothing: marginal revenue is zero. Beyond it marginal revenue is negative.', f)
    mc(SP, (1570, 'why specialisation raises output'), 'AQA Nov 2020 P3 MCQ 14', 'Why may output per worker rise when each worker does only one task?',
       'Workers become quicker with practice and do not lose time between tasks', ['Workers can no longer be replaced by machines', 'Workers need more training for each task', 'Workers no longer depend on one another', 'Workers share out the output equally'],
       'Practice, no time lost in changing tools and matching people to what they do well all raise output. Workers in fact depend on one another more: if one stage stops, all do. Simple tasks are also easier to hand over to machines.')
    nu(RV, (1650, 'marginal revenue for a price taker\'s opposite'), 'AQA 2024 P3 MCQ 13', 'The table shows the demand for a firm\'s product.\n\n' + tab(['Price (£)', 30, 28, 26, 24], ['Quantity', 10, 20, 30, 40]) + '\n\nWhat is the marginal revenue of each extra unit when output rises from 20 to 30?',
       22, [26, 220, 2, 28, 18], P0, 'Total revenue rises from 28 × 20 = £560 to 26 × 30 = £780. The change of £220 is spread over 10 units: £22. Marginal revenue is below the price, because the price has been cut on the first 20 units as well.')
    ac, mcv = ucurve(55, 34, .018, 8, 96)
    f = sketch([(ac, 'SRAC', 4, 4)], 'Output', 'Cost for each unit', 'A U-shaped short-run average cost curve', guides=[(55, 34, 'Q', None)])
    mc(CO, (1660, 'why SRAC falls at first'), 'AQA 2024 P3 MCQ 18', 'Figure 1 shows a firm\'s short-run average cost curve (SRAC). Which one of the following helps to explain why the curve falls up to Q?',
       'Fixed costs are spread over more units', ['Diminishing marginal returns set in', 'The firm buys larger premises', 'The firm has economies of scale', 'Total cost falls as output rises'],
       'Average fixed cost falls all the time as output grows, and at first workers become more productive as well. Beyond Q diminishing returns outweigh this. Economies of scale and larger premises belong to the long run, when no factor is fixed. Total cost rises all the time.', f)
    mc(CO, (1550, 'definition of AFC'), 'AQA Specimen P3 MCQ 01', 'Average fixed cost is found by',
       'dividing total fixed cost by output', ['adding fixed cost and variable cost', 'dividing total cost by output', 'dividing the change in total cost by the change in output', 'multiplying fixed cost by output'],
       'It falls steadily as output rises, because the same cost is shared by more units. Dividing total cost gives average total cost, and dividing the changes gives marginal cost.')
    f = sketch([(smooth([(0, 0), (12, 10), (26, 34), (40, 60), (52, 76), (64, 83), (72, 84.5), (82, 82), (94, 72)]), 'TP', -4, 20)], 'Number of workers', 'Total product', 'A total product curve with points W, X, Y and Z', pts=[(26, 34, 'W', -16, -4), (52, 76, 'X', -10, -9), (72, 84.5, 'Y', -4, -9), (94, 72, 'Z', -4, -11)], guides=[])
    mc(RT, (1680, 'marginal product at the top of total product'), 'AQA Specimen P3 MCQ 24', 'Figure 1 shows how a firm\'s total product (TP) changes with the number of workers. At which point is the marginal product of labour zero?',
       'Y', ['W', 'X', 'Z'],
       'Marginal product is the slope of the total product curve. At Y the curve is flat, as total product is at its highest. At W it is steep, at X diminishing returns have set in but extra workers still add something, and at Z marginal product is negative.', f)
    mc(EC, (1590, 'definition of economies of scale'), 'AQA AS 2023 P1 MCQ 04', 'A firm has economies of scale when',
       'long-run average cost falls as output rises', ['short-run average cost falls as output rises', 'total cost falls as output rises', 'output per worker rises when one more worker is hired', 'profit rises as output rises'],
       'Scale is about the long run, when the firm can change all of its inputs. Total cost normally rises with output, only less quickly than output. Profit also depends on revenue.')
    nu(CO, (1660, 'fixed cost from average total and average variable cost'), 'AQA AS 2023 P1 MCQ 09', 'At an output of 250 units a firm\'s average total cost is £18 and its average variable cost is £12.\n\nWhat is its total fixed cost?',
       1500, [6, 3000, 4500, 7500, 1250], P0, 'Average fixed cost is 18 − 12 = £6 for each unit, so total fixed cost is 6 × 250 = £1 500. It is the same at every output in the short run.')
    mc(SP, (1570, 'identifies division of labour'), 'AQA AS 2023 P1 MCQ 14', 'In a kitchen one cook makes only sauces, another only meat and a third only desserts. This is an example of',
       'the division of labour', ['a diseconomy of scale', 'diminishing returns', 'immobility of labour', 'returns to scale'],
       'Making a meal has been split into tasks, each done by a different person. It should raise productivity, but the work may become dull, and the kitchen has a problem if one cook is ill.')
    f = sketch([(smooth([(8, 82), (20, 60), (35, 44), (52, 36), (68, 38), (84, 50), (94, 62)]), 'LRAC', 2, -6)], 'Output', 'Cost for each unit', 'A U-shaped long-run average cost curve with points X and Y on its falling part and Z on its rising part', pts=[(20, 60, 'X', 7, -4), (52, 36, 'Y', -4, -9), (84, 50, 'Z', -14, -6)])
    mc(EC, (1660, 'cause of a movement along LRAC'), 'AQA AS 2022 P1 MCQ 03', 'Figure 1 shows a firm\'s long-run average cost curve (LRAC). Which one of the following could explain a move from Y to Z?',
       'Managers find it harder to coordinate the work', ['The firm gets larger discounts on its materials', 'The firm\'s fixed costs are spread over more units', 'Wages rise in the whole industry', 'A new technology lowers costs at every output'],
       'Beyond Y average cost rises with output: diseconomies of scale, for example through slow decisions and poor communication. Bulk discounts would lower cost. Higher wages or new technology would shift the whole curve.', f)
    mc(PR, (1650, 'output and productivity by month'), 'AQA AS 2022 P1 MCQ 11', 'The table shows a workshop.\n\n' + tab(['Month', 'April', 'May', 'June'], ['Output', 600, 660, 720], ['Workers', 20, 22, 25]) + '\n\nWhich one of the following is correct?',
       'Productivity did not change in May and fell in June', ['Productivity rose in both months', 'Productivity rose in May and fell in June', 'Productivity fell in May and rose in June', 'Productivity did not change in either month'],
       'Output per worker was 600 ÷ 20 = 30 in April, 660 ÷ 22 = 30 in May and 720 ÷ 25 = 28.8 in June. Output rose each month, but in June it rose by less than the number of workers.')
    mc(CO, (1590, 'costs in the long run'), 'AQA AS 2022 P1 MCQ 13', 'Why are there no fixed costs in the long run?',
       'The firm can change the amount of every factor of production', ['Average fixed cost falls to zero as output grows', 'The firm has paid all of its debts', 'The firm\'s output is constant', 'The prices of all inputs stay the same'],
       'In the long run the firm can rent another factory or give one up, so rent also depends on output. In the short run at least one factor is fixed. Average fixed cost gets smaller with output but never reaches zero.')
    nu(PF, (1650, 'change in profit'), 'AQA AS 2022 P1 MCQ 15', 'A cafe sells 900 cups of coffee a week at £3.00. Each cup costs £1.20 in variable costs, and fixed costs are £1 000 a week. Then the cafe next door closes, and sales rise to 1 300 cups.\n\nBy how much does weekly profit rise?',
       720, [1200, 1340, 480, 620, 400], P0, 'Each extra cup brings in 3.00 − 1.20 = £1.80 above its variable cost. 400 × 1.80 = £720. Fixed costs do not change, so they do not matter here. Profit goes from £620 to £1 340.')
    # ---- new
    nu(PR, (1650, 'productivity with changed hours'), 'AQA 2022 P3 MCQ 06 (shape)', 'A firm makes 5 000 units a week with 50 workers who each work 40 hours. It cuts the week to 32 hours, and output falls to 4 400 units.\n\nHow does output per hour change?',
       10, [-12, -20, 12, 25, 8], SP0, 'Before: 5 000 ÷ 2 000 hours = 2.5 units an hour. After: 4 400 ÷ 1 600 = 2.75. That is a rise of 10%. Output per worker fell by 12%, so the measure matters.')
    mc(PR, (1580, 'cause of higher labour productivity'), 'AQA 2022 P3 MCQ 06 (shape)', 'Which one of the following is most likely to raise labour productivity in a warehouse?',
       'Robots that bring the goods to the workers', ['A rise in the number of orders at Christmas', 'A second warehouse with the same equipment', 'Hiring more workers of the same skill', 'Longer opening hours'],
       'With more and better capital each worker handles more goods in an hour. More workers, more hours or a second warehouse raise output, but not output per hour worked.')
    mc(RT, (1700, 'diminishing returns against decreasing returns to scale'), 'AQA 2023 P3 MCQ 07 (shape)', 'A farmer hires more and more workers for the same field, and each new worker adds less to the harvest. This is an example of',
       'diminishing marginal returns, because the amount of land is fixed', ['decreasing returns to scale, because output grows more slowly than inputs', 'diseconomies of scale, because average cost rises in the long run', 'diminishing marginal utility, because the harvest is worth less', 'falling labour supply, because workers are less willing to work'],
       'Only one factor changes while another is fixed, so this is the short run. Returns to scale would compare a field and a workforce that both grow by the same percentage.')
    nu(CO, (1700, 'marginal cost from average cost'), 'AQA 2025 P3 MCQ 06 (shape)', 'A firm\'s average total cost is £20.00 when it makes 9 units and £19.50 when it makes 10 units.\n\nWhat is the marginal cost of the tenth unit?',
       15, [19.5, 0.5, 19, 5, 20.5], P2, 'Total cost is 9 × 20 = £180 and 10 × 19.50 = £195, so the tenth unit costs £15. It is below the average, and this is what pulls the average down.')
    mc(CO, (1690, 'relation of MC and AC'), 'AQA 2025 P3 MCQ 06 (shape)', 'A firm\'s marginal cost is rising, but it is still below average total cost. What is happening to average total cost as output rises?',
       'It is falling', ['It is at its lowest point', 'It is constant', 'It is rising', 'It is equal to average fixed cost'],
       'If the next unit costs less than the average, the average goes down, whether marginal cost itself is rising or falling. Average cost starts to rise only when marginal cost is above it. The two are equal at the lowest point.')
    mc(EC, (1610, 'type of economy of scale'), 'AQA 2024 P3 MCQ 18 (shape)', 'A large supermarket pays less for each tin of beans than a corner shop does. Which type of economy of scale is this?',
       'Purchasing', ['External', 'Financial', 'Managerial', 'Technical'],
       'Buying in bulk gives the supermarket power to ask for discounts. A technical economy comes from larger or better machines, a financial one from cheaper loans, and an external one from the growth of the whole industry.')
    mc(EC, (1690, 'minimum efficient scale and structure'), 'AQA 2024 P3 MCQ 18 (shape)', 'In an industry a firm reaches its lowest average cost with 2% of the market. What does this suggest?',
       'Many firms can exist side by side at the lowest cost', ['One firm will supply the whole market', 'Only the largest firm can make a profit', 'The industry is a natural monopoly', 'Economies of scale have no limit'],
       'With a small minimum efficient scale about 50 firms could each produce at the lowest cost, so size is no barrier to entry. If the scale were as large as the market, one firm would have the lowest cost: a natural monopoly.')
    nu(RV, (1590, 'average revenue'), 'AQA 2024 P3 MCQ 13 (shape)', 'A theatre sells 300 seats at £20 and 100 seats at £12.\n\nWhat is its average revenue for each seat sold?',
       18, [16, 72, 20, 14, 12], P2, 'Total revenue is 6 000 + 1 200 = £7 200, and 7 200 ÷ 400 = £18. The mean of the two prices, £16, is wrong, because three times as many seats were sold at £20.')
    mc(RV, (1660, 'MR and AR in the two kinds of market'), 'AQA 2024 P3 MCQ 13 (shape)', 'A firm\'s marginal revenue is equal to its average revenue at every output. What does this show?',
       'The firm can sell any amount at the same price', ['The demand for its product is perfectly inelastic', 'The firm is a monopoly', 'The firm makes no profit', 'The firm must lower its price to sell more'],
       'If the price does not have to fall, each extra unit adds the full price to revenue. This is a price taker in perfect competition. For all other firms marginal revenue is below average revenue.')
    nu(PF, (1650, 'economic profit after opportunity cost'), 'AQA 2023 P3 MCQ 09 (shape)', 'A baker\'s yearly revenue is £150 000. Wages, rent and materials cost £95 000. In another job the baker could earn £40 000, and £50 000 of the baker\'s own money in the business could earn 4%.\n\nWhat is the baker\'s supernormal profit?',
       13000, [55000, 15000, 53000, 5000, 11000], P0, 'The opportunity costs are £40 000 for the baker\'s time and 0.04 × 50 000 = £2 000 for the money. 150 000 − 95 000 − 42 000 = £13 000. The accounting profit of £55 000 leaves these out.')
    mc(PF, (1600, 'normal profit and staying in the market'), 'AQA 2023 P3 MCQ 09 (shape)', 'A firm makes normal profit. What does this mean for its owners?',
       'They earn just as much as in the next best use of their resources', ['They earn nothing and will leave the industry', 'They earn more than in any other use of their resources', 'Their revenue is just equal to wages and materials', 'Their marginal cost is higher than their marginal revenue'],
       'Normal profit is counted as a cost, because the owners\' time and money could be used elsewhere. Total revenue equals total cost, and there is no reason to leave or for others to come in.')
    mc(TC, (1650, 'effects on market structure'), 'AQA 2025 P3 MCQ 07 (shape)', 'Small breweries can now buy cheap equipment that is controlled by computer. How is this most likely to affect the market for beer?',
       'It becomes less concentrated, as more small firms can compete', ['It becomes a monopoly, as costs fall', 'It becomes more concentrated, as small firms leave', 'It is not affected, as beer is an old product', 'Its barriers to entry become higher'],
       'The technology lowers the cost of producing on a small scale, so entry is easier. In other markets, such as online search, technology has worked the other way and helped one firm to grow very large.')
    mc(TC, (1690, 'creative destruction'), 'AQA 2025 P3 MCQ 07 (shape)', 'Which one of the following is the best example of creative destruction?',
       'Phones with cameras lead makers of photographic film to close', ['A fire destroys a factory, which is built again', 'A firm closes because its owner retires', 'A recession leads shops to dismiss staff', 'Two makers of film merge to save costs'],
       'New products and methods destroy old ones. Jobs and firms are lost in one place and created in another, and in the long run this is an important source of growth. A recession also destroys firms, but not through innovation.')

def structures(T):
    OB, MC_, OL, CN, EF = "Firms' objectives", 'Monopolistic competition', 'Oligopoly', 'Contestability and competition', 'Efficiency'
    mc, nu = T.mc, T.num
    # monopoly diagram: AR 90 - .6x, MR 90 - 1.2x, AC lowest at (62, 30), MC through it
    ac, mcv = ucurve(62, 30, .012, 16, 92)
    AR, MR = lambda x: 90 - .6 * x, lambda x: 90 - 1.2 * x
    A = lambda x: 30 + .012 * (x - 62) ** 2
    M = lambda x: A(x) + .024 * x * (x - 62)
    def root(g, lo, hi):
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if g(m) > 0 else (lo, m)
        return lo
    q1 = root(lambda x: MR(x) - M(x), 42, 75); q2 = root(lambda x: AR(x) - M(x), 42, 90); qr = 75; qs = root(lambda x: AR(x) - A(x), 62, 95)
    curves = [([(4, AR(4)), (92, AR(92))], 'AR', 4, 4), ([(4, MR(4)), (74, MR(74))], 'MR', -36, 2), (ac, 'AC', 4, 4), ([p for p in mcv if p[0] > 38], 'MC', 4, 6)]
    # ---- twins of past questions
    f = sketch(curves, 'Output', 'Costs and revenue', 'A monopoly with AR, MR, AC and MC curves and four outputs', guides=[(q1, AR(q1), 'Q1', None), (62, 30, 'Q2', None), (q2, AR(q2), 'Q3', None)])
    assert q1 < 60 < 64 < q2, (q1, q2)
    mc(EF, (1680, 'productive efficiency on a monopoly figure'), 'AQA 2017 P3 MCQ 08', 'Figure 1 shows a firm with market power. At which output is it productively efficient?',
       'Q2', ['Q1', 'Q3', 'At none of the outputs, because it is a monopoly', 'At any output below Q1'],
       'Productive efficiency means producing at the lowest point of the average cost curve, where marginal cost cuts it: Q2. A firm that maximises profit chooses Q1 (MC = MR), and Q3 is allocatively efficient (price = MC). Any firm could produce at Q2, but a monopoly has little reason to.', f)
    mc(CN, (1640, 'globalisation raises contestability'), 'AQA 2018 P3 MCQ 24', 'How has selling over the internet from abroad affected the UK market for clothes?',
       'It is more contestable, as foreign firms can enter without opening shops', ['It is less contestable, as foreign firms face higher sunk costs', 'It is less contestable, as British shops have closed', 'It has become perfectly competitive, as all clothes are now identical', 'It is not affected, as contestability depends on the number of firms'],
       'Contestability depends on how easily firms can enter and leave. Without shops, sunk costs are low. The threat of entry puts pressure on prices even if few new firms come. The number of firms in the market is not the test.')
    mc(OL, (1580, 'measure of concentration'), 'AQA 2018 P3 MCQ 26', 'A market has a four-firm concentration ratio of 85%. What does this tell us?',
       'The four largest firms make 85% of the sales in the market', ['Four firms each make 85% of the sales', 'There are only four firms in the market', 'The four largest firms make a profit of 85%', '85% of firms in the market are large'],
       'It shows that a few firms dominate, as in an oligopoly. There may be many small firms that share the other 15%. The ratio does not say how the four share the 85%, or how hard they compete.')
    mc(MC_, (1600, 'the firm\'s demand curve is average revenue'), 'AQA 2019 P3 MCQ 01', 'A hairdresser in a city with many hairdressers faces a demand curve that slopes downwards. This curve is also the firm\'s',
       'average revenue curve', ['average cost curve', 'marginal cost curve', 'marginal revenue curve', 'total revenue curve'],
       'Average revenue is total revenue divided by quantity, which is the price, so the demand curve shows it at each output. It slopes downwards because each hairdresser is a little different and keeps some customers when the price goes up.')
    f = sketch([([(8, 76), (46, 58)], '', 0, 0), ([(46, 58), (74, 14)], 'AR', 5, 4)], 'Quantity', 'Price', 'A kinked demand curve that is flatter above the price P and steeper below it', guides=[(46, 58, 'Q', 'P')])
    mc(OL, (1690, 'reads elasticities off a kinked curve'), 'AQA 2019 P3 MCQ 18', 'Figure 1 shows the kinked demand curve of a firm in an oligopoly. The price is P. Why does the firm not raise its price?',
       'Its rivals would not follow, and it would lose many customers', ['Its rivals would follow, and nobody would change supplier', 'Its marginal cost would rise', 'Its customers would buy more, but it has no more to sell', 'The government fixes the price at P'],
       'Above P demand is price elastic, because other firms keep their prices and win customers. Below P demand is price inelastic, because rivals match a cut. Either change lowers revenue, so the price tends to stay where it is.', f)
    ca, cm = lambda x: 92 - .72 * x, lambda x: 92 - 1.44 * x
    f = sketch([([(3, ca(3)), (92, ca(92))], 'AR', 4, 4), ([(3, cm(3)), (61, cm(61))], 'MR', 5, 0), ([(0, 34), (94, 34)], 'AC = MC', -20, -8)], 'Output', 'Costs and revenue', 'A market with constant average and marginal cost', guides=[(58 / 1.44, ca(58 / 1.44), 'Q1', 'P1'), (58 / .72, 34, 'Q2', 'P2')])
    mc(CN, (1700, 'price in a contestable market'), 'AQA 2019 P3 MCQ 27', 'Figure 1 shows the only firm in a market. New firms could enter and leave at no cost. What price is the firm likely to charge?',
       'P2, because a higher price would attract new firms', ['P1, because it is the only firm', 'P1, because marginal cost equals marginal revenue', 'A price above P1, because demand is inelastic', 'A price below P2, because it has to make a loss'],
       'In a perfectly contestable market any supernormal profit brings in rivals. To keep them out the firm sets price equal to average cost and makes normal profit. A firm that is safe from entry would charge P1.', f)
    # long run: AR 84.48 - .62x tangent to AC at q0; AC = h + a (x - xm)^2 with slope -.62 at q0
    q0, xm, a = 38, 62, .62 / (2 * 24)
    ar = lambda x: 84.48 - .62 * x
    h0 = ar(q0) - a * 24 ** 2
    ACf = lambda x: h0 + a * (x - xm) ** 2
    acl = [(x, ACf(x)) for x in range(10, 95, 3)]
    mcl = [(x, ACf(x) + 2 * a * x * (x - xm)) for x in range(24, 82, 2)]
    mrr = lambda x: 84.48 - 1.24 * x
    assert abs(mrr(q0) - (ACf(q0) + 2 * a * q0 * (q0 - xm))) < 1e-6
    flr = lambda alt: sketch([([(4, ar(4)), (92, ar(92))], 'AR', 4, 4), ([(4, mrr(4)), (66, mrr(66))], 'MR', 5, -2), (acl, 'AC', 4, 4), ([p for p in mcl if 0 < p[1] < 92], 'MC', 5, 4)], 'Output', 'Costs and revenue', alt, guides=[(q0, ar(q0), 'Q', 'P')])
    mc(MC_, (1650, 'long-run position'), 'AQA Nov 2020 P3 MCQ 08', 'Figure 1 shows a firm in monopolistic competition in the long run, producing Q. Which statement is correct?',
       'It makes normal profit but does not produce at the lowest average cost', ['It makes normal profit and is productively efficient', 'It makes supernormal profit, because its price is above marginal cost', 'It makes a loss, because marginal revenue is below price', 'It is allocatively efficient, because marginal cost equals marginal revenue'],
       'At Q the AR curve just touches AC, so price equals average cost: normal profit. This happens on the falling part of AC, so more output would lower average cost. Price is above marginal cost, so the firm is not allocatively efficient either.', flr('A firm in monopolistic competition in long-run equilibrium: AR touches AC at output Q'))
    mc(MC_, (1690, 'how the long run is reached'), 'AQA 2024 P3 MCQ 11', 'Firms in monopolistic competition make supernormal profit. What moves the market to its long-run position?',
       'New firms enter, so each firm\'s demand curve shifts to the left', ['New firms enter, so each firm\'s demand curve shifts to the right', 'Firms leave, so each firm\'s demand curve shifts to the right', 'Barriers to entry keep others out, so profits last', 'All products become identical, so firms are price takers'],
       'The profit attracts others, and entry is easy. Customers are shared among more firms, so each sells less at any price. Entry stops when only normal profit is left. The products stay different, so demand still slopes downwards.')
    mc(OL, (1640, 'assumption of the kinked model'), 'AQA 2024 P3 MCQ 12', 'The kinked demand curve model is used mainly to explain',
       'why prices in an oligopoly may stay the same when costs change', ['how a firm in an oligopoly sets its first price', 'why cartels are against the law', 'why firms in an oligopoly spend money on research', 'why firms in an oligopoly make only normal profit'],
       'At the kink the marginal revenue curve has a vertical gap, so marginal cost can move within the gap without changing the best price. The model does not say how the price was reached in the first place, which is its main weakness.')
    mc(EF, (1590, 'condition for productive efficiency'), 'AQA 2024 P3 MCQ 20', 'A firm is productively efficient in the short run when',
       'marginal cost equals average total cost', ['average revenue equals average total cost', 'average revenue equals marginal cost', 'marginal cost equals marginal revenue', 'marginal revenue equals zero'],
       'Marginal cost cuts average total cost at its lowest point, so this is where each unit costs least. AR = ATC gives normal profit, AR = MC allocative efficiency, MC = MR the highest profit and MR = 0 the highest revenue.')
    f = sketch(curves, 'Output', 'Costs and revenue', 'A firm with market power producing where MC = MR', guides=[(q1, AR(q1), 'Q', 'P1'), (q1, A(q1), None, 'P2'), (q1, MR(q1), None, 'P3')])
    mc(OB, (1690, 'reads the objective from an output'), 'AQA Nov 2021 P3 MCQ 21', 'Figure 1 shows a firm that produces Q and charges P1. Which one of the following is correct?',
       'The firm maximises its profit and makes supernormal profit', ['The firm maximises its revenue and makes supernormal profit', 'The firm maximises its sales and makes normal profit', 'The firm maximises its profit and makes only normal profit', 'The firm charges a price equal to marginal cost'],
       'At Q marginal cost equals marginal revenue, so no other output brings more profit. Price P1 is above average cost P2, so there is supernormal profit of P1 − P2 on each unit. Revenue would be highest where MR = 0, at a larger output.', f)
    mc(OB, (1690, 'consequence of divorce of ownership and control'), 'AQA 2023 P3 MCQ 15', 'A company has thousands of small shareholders. Its managers make just enough profit to avoid complaints and otherwise do as they like. This behaviour is called',
       'satisficing', ['collusion', 'price leadership', 'profit maximisation', 'sales maximisation'],
       'Ownership and control are separate, and no single shareholder has a strong reason to check the managers. They aim for a satisfactory profit and not the highest one. Sales maximisation is a particular aim: the largest output with at least normal profit.')
    mc(CN, (1600, 'source of monopoly power'), 'AQA AS 2023 P1 MCQ 07', 'Which one of the following gives a firm more market power?',
       'Its customers are very loyal to its brand', ['Its product has many close substitutes', 'Its rivals can copy its product', 'New firms can enter at low cost', 'Shoppers can compare all prices easily'],
       'Loyal customers do not leave when the price goes up, so demand is less price elastic. Substitutes, copies, new firms and easy comparison let customers go elsewhere, which limits the price that a firm can charge.')
    nu(OL, (1600, 'concentration ratio with market size computed'), 'AQA AS 2023 P1 MCQ 12', 'The table shows the sales of all the firms in a market.\n\n' + tab(['Firm', 'V', 'W', 'X', 'Y', 'Z'], ['£ million', 36, 30, 24, 18, 12]) + '\n\nWhat is the two-firm concentration ratio?',
       55, [66, 75, 30, 45, 40], PC0, 'Total sales are £120 million. The two largest firms sell 36 + 30 = £66 million, and 66 ÷ 120 = 55%. The three-firm ratio is 75%.')
    mc(MC_, (1570, 'characteristics'), 'AQA AS 2023 P1 MCQ 20', 'Which set of features describes monopolistic competition?',
       'Many firms, differentiated products and low barriers to entry', ['A few firms, differentiated products and high barriers to entry', 'Many firms, identical products and no barriers to entry', 'Many firms, differentiated products and high barriers to entry', 'One firm, a unique product and high barriers to entry'],
       'Cafes and hairdressers are examples. A few interdependent firms make an oligopoly, identical products point to perfect competition, and one firm with high barriers is a monopoly.')
    mc(CN, (1590, 'type of barrier'), 'AQA AS 2022 P1 MCQ 16', 'Which one of the following is a barrier to entry?',
       'The need to spend heavily on advertising to become known', ['A fall in the cost of equipment', 'Large profits made by the firms in the market', 'The end of a patent', 'The right of new firms to use existing networks'],
       'Money spent on advertising cannot be recovered on leaving: it is a sunk cost, so entry is risky. High profits attract entry. When a patent ends or networks are opened, entry becomes easier.')
    # ---- new
    f = sketch(curves, 'Output', 'Costs and revenue', 'A firm with market power with four outputs marked', guides=[(q1, AR(q1), 'Q1', None), (62, 30, 'Q2', None), (75, AR(75), 'Q3', None), (qs, AR(qs), 'Q4', None)])
    assert 66 < 75 < qs - 3, qs
    mc(OB, (1720, 'sales maximisation on a figure'), 'AQA Nov 2021 P3 MCQ 21 (shape)', 'Figure 1 shows a firm that wants to sell as much as possible while making at least normal profit. Which output will it choose?',
       'Q4', ['Q1', 'Q2', 'Q3'],
       'Normal profit means that average revenue equals average cost. The largest output at which this is true is Q4. Beyond it the firm would make a loss. Q1 gives the highest profit, Q2 the lowest average cost and Q3 the highest revenue, where MR = 0.', f)
    mc(OB, (1640, 'why a firm may not maximise short-run profit'), 'AQA 2023 P3 MCQ 15 (shape)', 'An online shop keeps its prices low and makes hardly any profit for ten years while it grows. Which explanation fits best?',
       'It gives up profit now to gain market power and profit later', ['It cannot tell the difference between revenue and profit', 'It is a price taker in a perfectly competitive market', 'It wants its rivals to enter the market', 'Its owners do not care about profit in the long run'],
       'A large market share can bring economies of scale, loyal customers and power over price. So growth now may be the way to the highest profit in the long run. Shareholders have to be willing to wait.')
    mc(OL, (1700, 'game theory and the dominant strategy'), 'AQA 2022 P3 MCQ 08 (shape)', 'Two airlines choose between a high and a low fare. Whatever the other does, each earns more with the low fare. But both would earn more if both chose the high fare. What is the most likely result without an agreement?',
       'Both choose the low fare', ['Both choose the high fare', 'Each changes its fare every day', 'One chooses the high and one the low fare', 'Both leave the market'],
       'The low fare is each airline\'s best choice in either case, so both end up with it and are worse off than they could be: a prisoner\'s dilemma. It explains why firms want to collude, why cartels are unstable, and why customers gain from competition.')
    mc(OL, (1600, 'tacit against overt collusion'), 'AQA 2022 P3 MCQ 08 (shape)', 'Four petrol companies meet in secret and agree on their prices. This is an example of',
       'overt collusion', ['barometric price leadership', 'non-price competition', 'price discrimination', 'tacit collusion'],
       'There is a real agreement, so it is overt (a cartel), even though it is secret. In tacit collusion firms avoid competing on price without ever talking about it. Overt collusion is illegal in the UK and can lead to large fines.')
    mc(OL, (1660, 'why oligopolists avoid price wars'), 'AQA 2023 P3 MCQ 14 (shape)', 'Why do supermarkets often compete with loyalty cards and long opening hours in place of lower prices?',
       'A price cut can be matched at once, so nobody would gain customers', ['Loyalty cards cost them nothing', 'Price competition is against the law', 'Their customers do not care about prices', 'Longer hours lower their average costs'],
       'If all cut prices, each keeps its share and earns less. A good card scheme or a new service is harder to copy. Non-price competition does cost money, and price wars do break out from time to time.')
    mc(EF, (1640, 'names X-inefficiency or static against dynamic'), 'AQA 2025 P3 MCQ 11 (shape)', 'A firm without rivals employs more staff than it needs and wastes materials. Its costs are higher than they have to be at its output. This is an example of',
       'X-inefficiency', ['a diseconomy of scale', 'allocative efficiency', 'dynamic efficiency', 'the minimum efficient scale'],
       'Without competition there is little pressure to keep costs down, so the firm produces above its average cost curve. Diseconomies of scale are different: they raise the lowest possible cost of a very large firm.')
    mc(EF, (1690, 'dynamic against static efficiency trade-off'), 'AQA 2025 P3 MCQ 11 (shape)', 'A government shortens the life of patents from 20 years to 5. What is the most likely effect?',
       'Lower prices soon, but fewer new products later', ['Higher prices soon, and more new products later', 'Lower prices soon, and more research by private firms', 'No effect on prices, as patents protect ideas only', 'Higher profits for the firms that own patents'],
       'Rivals can copy sooner, so prices fall towards cost: static efficiency improves. But the reward for research is smaller, so firms may do less of it, and dynamic efficiency suffers. The right length balances the two.')
    nu(EF, (1590, 'allocative efficiency from a table'), 'AQA 2025 P3 MCQ 11 (shape)', 'The table shows a market without externalities.\n\n' + tab(['Output', 10, 20, 30, 40, 50], ['Price (£)', 20, 18, 16, 14, 12], ['MC (£)', 8, 10, 12, 14, 17], ['MR (£)', 18, 14, 10, 6, 2]) + '\n\nWhich output is allocatively efficient?',
       40, [20, 30, 50, 10], TH, 'Price shows what the last unit is worth to buyers, and marginal cost what it costs. They are equal, at £14, when output is 40. A firm that maximises profit would stop between 20 and 30, where MC = MR.')
    mc(CN, (1650, 'short-run and long-run competition'), 'Spec 4.1.5.8 (MCQ shape)', 'Which one of the following shows competition on something other than price?',
       'A phone maker brings out a model with a better camera', ['A garage charges a penny less than its neighbour', 'A shop matches any lower price that a customer finds', 'An airline sells its last seats cheaply', 'Two supermarkets cut the price of milk'],
       'Firms also compete through quality, design, service and advertising. In the long run such competition may matter more to consumers than small price cuts, because it brings new and better products.')

def monopoly(T):
    PC, MO, PD, CS = 'Perfect competition', 'Monopoly', 'Price discrimination', 'Consumer and producer surplus'
    mc, nu = T.mc, T.num
    ac, mcv = ucurve(46, 34, .016, 8, 92)
    A = lambda x: 34 + .016 * (x - 46) ** 2
    M = lambda x: A(x) + .032 * x * (x - 46)
    def at(p):
        lo, hi = 40.0, 90.0
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if M(m) < p else (lo, m)
        return lo
    mcl = [(x, y) for x, y in mcv if x > 26]
    # ---- twins of past questions
    qp = at(60)
    f = sketch([(ac, 'AC', 4, 4), (mcl, 'MC', 4, 6), ([(0, 60), (92, 60)], 'P = AR = MR', -305, -8)], 'Output', 'Costs and revenue', 'A firm in perfect competition with price above its lowest average cost', guides=[(34, 60, 'Q1', None), (46, 34, 'Q2', None), (qp, 60, 'Q3', None)])
    assert qp > 52
    mc(PC, (1650, 'profit-maximising output of a price taker'), 'AQA 2018 P3 MCQ 21', 'Figure 1 shows a firm in perfect competition. Which output maximises its profit?',
       'Q3', ['Q1', 'Q2', 'None, as it makes only normal profit'],
       'For a price taker marginal revenue equals the price. Profit is highest where marginal cost has risen to that level: Q3. At Q2 average cost is lowest, but each further unit still costs less than it brings in. Price is above average cost, so the firm makes supernormal profit in the short run.', f)
    nu(PC, (1650, 'P = MC from a table of total cost'), 'AQA Nov 2020 P3 MCQ 28', 'A firm in perfect competition can sell its product at £9. The table shows its total cost.\n\n' + tab(['Output', 1, 2, 3, 4, 5, 6], ['Cost (£)', 14, 19, 25, 32, 41, 53]) + '\n\nWhich output maximises its profit, if it makes the last unit that does not lower profit?',
       5, [3, 4, 6, 2], TH, 'Marginal cost is 5, 6, 7, 9 and 12 for units two to six. The fifth unit costs £9, just what it sells for, and the sixth costs £12. So the firm stops at 5. Profit is 45 − 41 = £4.')
    f = sketch([(ac, 'AC', 4, 4), (mcl, 'MC', 4, 6), ([(0, 34), (92, 34)], 'P = AR = MR', -34, 16)], 'Output', 'Costs and revenue', 'A firm in perfect competition with price equal to its lowest average cost', guides=[(46, 34, 'Q', None)])
    mc(PC, (1660, 'long-run equilibrium read from a figure'), 'AQA Specimen P3 MCQ 26', 'Figure 1 shows a firm in perfect competition, producing Q. Which one of the following is correct?',
       'It is in long-run equilibrium and is both allocatively and productively efficient', ['It is in long-run equilibrium, but it is not productively efficient', 'It makes a loss and will leave the industry', 'It makes supernormal profit, so new firms will enter', 'It could raise its profit by charging a higher price'],
       'Price equals average cost, so there is normal profit and no reason to enter or leave. Average cost is at its lowest (productive efficiency), and price equals marginal cost (allocative efficiency). At a higher price the firm would sell nothing.', f)
    fig = sketch([([(0, 90), (44, 90 - 1.6 * 44)], 'AR', 4, 2), ([(0, 90), (26, 90 - 3.2 * 26)], 'MR', 4, 2), ([(0, 26), (46, 26)], '', 0, 0),
                  ([(54, 0), (54, 100)], '', 0, 0), ([(54, 58), (98, 58 - .6 * 44)], 'AR', 4, 4), ([(54, 58), (96, 58 - 1.2 * 42)], 'MR', 4, 4), ([(54, 26), (98, 26)], 'MC', 5, 3)],
                 'Quantity (Market X on the left, Market Y on the right)', 'Price', 'Two markets of one firm with the same marginal cost: steep demand in X and flatter demand in Y', guides=[(20, 58, None, 'P1'), (54 + (58 - 26) / 1.2, 42, None, 'P2')], notes=[(24, 96, 'Market X'), (78, 96, 'Market Y')])
    mc(PD, (1720, 'price discrimination in two markets'), 'AQA Specimen P3 MCQ 30', 'Figure 1 shows a firm that sells the same product in two separate markets, X and Y, with the same marginal cost (MC). It charges P1 in Market X and P2 in Market Y. Why is P1 higher?',
       'Demand is less price elastic in Market X', ['Demand is more price elastic in Market X', 'It costs more to supply Market X', 'More units are sold in Market X', 'The product is of better quality in Market X'],
       'In each market the firm sells the quantity at which marginal revenue equals marginal cost. The demand curve in X is steeper: buyers there react less to a higher price, so the best price is higher. Cost and product are the same, which is why this is price discrimination.', fig)
    mc(PC, (1560, 'conditions of perfect competition'), 'AQA AS 2022 P1 MCQ 06', 'Which condition must be met in a perfectly competitive market?',
       'Buyers and sellers know all prices', ['A few large firms set the price', 'Each firm has its own brand', 'New firms need a licence that is hard to get', 'Firms spend heavily on advertising'],
       'The model assumes many buyers and sellers, identical products, perfect information and no barriers to entry or exit. With identical products and full information, brands and advertising make no sense.')
    # ---- new
    nu(PC, (1700, 'shut-down or stay from AVC and AFC'), 'AQA 2022 P3 MCQ 09 (shape)', 'A firm in perfect competition sells 200 units a day at £10. Its variable costs are £1 700 a day and its fixed costs £500 a day.\n\nWhat is its best choice in the short run, and what is its daily result?',
       -200, [-500, -700, 300], lambda v: {-200: 'Go on producing, with a loss of £200', -500: 'Stop producing, with a loss of £500', -700: 'Go on producing, with a loss of £700', 300: 'Go on producing, with a profit of £300'}[int(v)], 'Revenue is £2 000 and total cost £2 200: a loss of £200. If the firm stopped, it would still have to pay £500. As revenue covers variable costs, it should go on for now. In the long run it will leave unless the price rises.')
    mc(PC, (1690, 'effect of a cost change on market and firm'), 'AQA 2022 P3 MCQ 09 (shape)', 'A perfectly competitive industry is in long-run equilibrium. A new method, open to all firms, lowers costs. What happens in the long run?',
       'The price falls, and firms make normal profit', ['The price does not change, and firms make supernormal profit', 'The price falls, and firms make supernormal profit', 'The price rises, and firms make normal profit', 'The price does not change, and some firms leave'],
       'At first firms earn supernormal profit. This attracts new firms, market supply grows, and the price falls until it equals the new, lower average cost. The gain from the new method goes to consumers.')
    mc(PC, (1590, 'allocative efficiency in the model'), 'AQA 2025 P3 MCQ 10 (shape)', 'Why is a perfectly competitive market said to be allocatively efficient?',
       'Each firm produces where price equals marginal cost', ['Each firm charges a different price', 'Each firm produces where marginal revenue is zero', 'Each firm spends its profit on research', 'Each firm makes supernormal profit in the long run'],
       'The price shows how much buyers value the last unit, and marginal cost what society gives up to make it. When the two are equal, no other output would be better. This holds only if there are no externalities.')
    mc(MO, (1610, 'monopoly price and output'), 'AQA 2023 P3 MCQ 08 (shape)', 'A competitive industry becomes a monopoly. Costs and demand do not change. What is the most likely result?',
       'A higher price and a lower output', ['A higher price and a higher output', 'A lower price and a higher output', 'A lower price and a lower output', 'The same price and a lower output'],
       'The monopoly produces where marginal cost equals marginal revenue, which is less than the output at which price equals marginal cost. Fewer units can be sold at a higher price. Economies of scale could change this result, but here costs stay the same.')
    nu(MO, (1690, 'profit-maximising price from a table'), 'AQA 2023 P3 MCQ 08 (shape)', 'A monopolist has fixed costs of £50 and a constant marginal cost of £10. The table shows its demand.\n\n' + tab(['Price (£)', 50, 40, 30, 20], ['Quantity', 2, 5, 9, 14]) + '\n\nWhich price maximises its profit?',
       30, [50, 40, 20], P0, 'Revenue less variable cost: 2 × 40 = £80, 5 × 30 = £150, 9 × 20 = £180 and 14 × 10 = £140. After fixed costs of £50 the best is £130, at a price of £30. Fixed costs do not change which price is best.')
    mc(MO, (1640, 'limits of monopoly power'), 'AQA 2023 P3 MCQ 08 (shape)', 'A town\'s only cinema raises its price by 20% and loses half of its visitors. What does this suggest?',
       'Its monopoly power is limited by substitutes such as streaming', ['A pure monopoly can always raise its price without losing customers', 'Demand for the cinema is price inelastic', 'Its marginal revenue is equal to its price', 'The cinema is a natural monopoly'],
       'Quantity fell by 50% after a price rise of 20%, so demand is price elastic (PED −2.5). The cinema has no direct rival, but people can do other things in the evening. The width of the market decides how much power a firm has.')
    mc(MO, (1700, 'dynamic case for monopoly'), 'AQA 2025 P3 MCQ 10 (shape)', 'Which argument could justify leaving a drugs company with high monopoly profits alone?',
       'The profits pay for research into new drugs', ['High profits show that the price equals marginal cost', 'Monopoly profits always go to consumers in the end', 'The company has no fixed costs', 'Without the profits, demand for drugs would fall'],
       'This is the case for dynamic efficiency: Schumpeter argued that profit gives both the reason and the money for innovation. It is strong only if the company really spends the money in this way, and if research would not take place otherwise.')
    mc(PD, (1580, 'reason for discrimination'), 'AQA 2022 P3 MCQ 10 (shape)', 'Why do airlines ask many business travellers to pay more than tourists for the same kind of seat?',
       'Business travellers\' demand is less price elastic', ['Business travellers buy more seats in total', 'It costs more to fly a business traveller', 'Tourists can sell their tickets to business travellers', 'Tourists have a lower price elasticity of demand'],
       'A meeting cannot wait, and the employer pays, so business travellers react little to the fare. Airlines separate the groups by time of booking and by rules. If tickets could be resold, the scheme would break down.')
    nu(PD, (1660, 'revenue gain from separating buyers'), 'AQA 2022 P3 MCQ 10 (shape)', 'A gym could sell 400 memberships at £30 a month to workers, or 1 000 at £18 to workers and students together (400 workers and 600 students).\n\nHow much more revenue a month would it earn by charging workers £30 and students £18, compared with the better single price?',
       4800, [22800, 10800, 6000, 1200, 12000], P0, 'Single price: 400 × 30 = £12 000 or 1 000 × 18 = £18 000, so £18 is better. With two prices: 12 000 + 600 × 18 = £22 800. The gain is £4 800, all of it consumer surplus that workers had before.')
    f = sketch([(dem(), 'D'), (sup(), 'S')], 'Quantity', 'Price', 'Demand and supply with areas W, X, Y and Z', guides=[(50, 50, 'Q', 'P')], areas=[([(0, 100), (0, 50), (50, 50)], 'W', 15, 65, '#e4e4e4'), ([(0, 50), (0, 0), (50, 50)], 'X', 15, 34, '#f1f1f1'), (None, 'Y', 34, 12), (None, 'Z', 72, 50)])
    mc(CS, (1590, 'names an area'), 'AQA 2024 P3 MCQ 04 (shape)', 'Figure 1 shows a market in equilibrium at price P. Which area shows consumer surplus?',
       'W', ['X', 'W + X', 'X + Y', 'Y'],
       'Consumer surplus lies below the demand curve and above the price: area W. Area X, between the price and the supply curve, is producer surplus. Y is the cost of producing Q, and X + Y is total revenue.', f)
    nu(CS, (1650, 'consumer surplus from linear demand'), 'AQA 2024 P3 MCQ 04 (shape)', 'Demand is a straight line. Nobody buys at £40, and 100 units are sold at a price of £20. The price then falls to £10, and 150 units are sold.\n\nBy how much does consumer surplus rise?',
       1250, [1000, 2250, 1500, 500, 250], P0, 'Before: ½ × 100 × (40 − 20) = £1 000. After: ½ × 150 × (40 − 10) = £2 250. The rise is £1 250: £1 000 on units that were already bought and £250 on the new ones.')
    mc(CS, (1640, 'effect of a supply shift on surplus'), 'AQA 2024 P3 MCQ 04 (shape)', 'A bad harvest shifts the supply of wheat to the left. Demand does not change. What happens to consumer surplus?',
       'It falls, because people pay more and buy less', ['It falls, because the demand curve shifts to the left', 'It rises, because the price rises', 'It rises, because wheat becomes more valuable to consumers', 'It does not change, because demand does not change'],
       'Consumer surplus is the area between the demand curve and the price. A higher price makes it smaller, although the demand curve has not moved. Producer surplus may rise or fall, depending on the elasticity of demand.')
    mc(CS, (1830, 'welfare loss after monopoly'), 'AQA 2025 P3 MCQ 10 (shape)', 'A market becomes a monopoly and the price rises. Some buyers still buy, and others stop buying. Which part of the lost consumer surplus is a net loss to society?',
       'The part lost on units that are no longer bought', ['All of it', 'None of it, as the monopoly gains the same amount', 'The part lost on units that are still bought', 'The part equal to the monopoly\'s fixed costs'],
       'On units that are still sold, the higher price only moves money from buyers to the firm. Units that are no longer sold were worth more to buyers than they cost to make, and nobody gets this value now: the deadweight loss.')
