"""The labour market (spec 4.1.6.1 to 4.1.6.7). Individual labour supply and the backward-bending curve are not required.

Real shapes: Nov 2021 P3 MCQ 1, 15 and 27, 2022 P3 MCQ 27, 28 and 30, 2023 P3 MCQ 25 and 26, 2025 P3 MCQ 21 and 22, and the
Paper 1 contexts and essays on automation (2018), minimum wages (2019), the ethnic pay gap (Nov 2021), gig work and unions
(2022), in-work poverty, labour supply and monopsony (2023), and union pay (2024). The February mock bank already has care
workers, youth wages, resident doctors, the gender pay gap and migration, so those contexts are not repeated."""
from topic import *

LD, LS, WG, IM, MW, DI = ('Demand for labour', 'Supply of labour', 'Wages in a competitive market', 'Monopsony and trade unions', 'The national minimum wage', 'Wage discrimination')
gbp0 = lambda v: money(v, 0)
gbp2 = lambda v: money(v, 2)
DL, SL = [(10, 90), (86, 14)], [(10, 12), (86, 88)]

def monop(extra=(), guides=None, w=440):
    return sketch([([(8, 20), (88, 60)], 'S = ACL'), ([(8, 24), (64, 92)], 'MCL'), ([(8, 92), (88, 18)], 'D = MRP', -30, 16)] + list(extra), 'Quantity of labour', 'Wage rate',
                  'A monopsony labour market: supply of labour (average cost of labour), marginal cost of labour above it, and demand (marginal revenue product)', guides=guides or [], w=w)
# geometry: S: w = 20 + (x-8)/2; MCL: w = 24 + (x-8)*68/56; D: w = 92 - (x-8)*74/80
xm = 8 + (92 - 24) / (68 / 56 + 74 / 80); xc = 8 + 72 / (0.5 + 74 / 80)
sm = 20 + (xm - 8) / 2; mm = 24 + (xm - 8) * 68 / 56; wc = 20 + (xc - 8) / 2

def register(B):
    T = Topic(B, 'The labour market', 'lm')

    # =============================== DEMAND FOR LABOUR ===============================
    for i, (firm, unit, p, mp, w, r_) in enumerate([('A strawberry farm', 'kilograms picked a day', 2, [70, 95, 90, 75, 60, 45], 130, 1650), ('A parcel firm', 'parcels delivered a day', 3, [50, 64, 60, 48, 41, 30], 135, 1660), ('A call centre', 'calls handled a day', 4, [30, 42, 40, 34, 27, 20], 110, 1660)]):
        mrp = [p * m for m in mp]; n = max(k + 1 for k, v in enumerate(mrp) if v >= w)
        T.num(LD, (r_, 'marginal product to MRP to the hiring rule: the 2023 P3 Q13 table idea with one more step'), 'AQA 2023 P3 MCQ 13 (shape)',
              '%s sells its output in a perfectly competitive market at £%d a unit. It can hire any number of workers at a wage of £%d a day. The table shows each worker\'s marginal product (%s).\n\n%s\n\nHow many workers should the firm employ to maximise profit?'
              % (firm, p, w, unit, tab(['Worker', 1, 2, 3, 4, 5, 6], ['Extra output'] + mp)),
              n, [mp.index(max(mp)) + 1, n + 1, 6, n - 1, 1], lambda v: num(v),
              'MRP = marginal product × price: %s. Each worker adds to profit while MRP is at least the wage of £%d. Worker %d brings in £%d, worker %d only £%d, so the firm stops at %d. Marginal product is highest for worker %d, but later workers still bring in more than they cost.'
              % (', '.join('£%d' % v for v in mrp), w, n, mrp[n - 1], n + 1, mrp[n], n, mp.index(max(mp)) + 1))
    T.mc(LD, (1570, 'derived demand for labour, definition level'), 'AQA 2023 P3 MCQ 25 (shape)', 'The demand for labour is described as a derived demand because',
         'firms want labour for the goods and services it helps to produce', ['firms demand less labour when the wage rises', 'the government sets the lowest wage that can be paid', 'the supply of labour depends on the wage rate', 'workers demand higher wages when prices rise'],
         'Labour is not wanted for its own sake. A firm hires workers because of the demand for what they make, so when demand for the product changes, demand for the workers changes too. That demand falls when the wage rises is true, but it describes the slope of the curve.')
    T.mc(LD, (1600, 'which change shifts demand for labour: one step, Nov 2021 P3 Q27 with the curve switched'), 'Nov 2021 P3 MCQ 27 (shape)', 'Which one of the following is most likely to shift the demand curve for lorry drivers to the right?',
         'A rise in online shopping', ['A cut in the cost of the lorry driving test', 'A fall in the wage paid to lorry drivers', 'A rise in the state pension age', 'A fall in the price of rail freight'],
         'More online shopping means more goods to deliver, so firms want more drivers at every wage: derived demand. A lower wage is a movement along the demand curve, a cheaper test or later retirement changes the supply of drivers, and cheaper rail freight, a substitute, would cut demand for drivers.')
    T.mc(LD, (1630, '2023 P3 Q26 twin: share of labour in total costs; not among that paper\'s hardest'), 'AQA 2023 P3 MCQ 26', 'The demand for labour in an industry is likely to be more wage elastic when',
         'wages are a large share of the industry\'s total costs', ['consumers have no close substitutes for the industry\'s product', 'it is difficult to replace workers with machines', 'the time period considered is very short', 'wages are a small share of the industry\'s total costs'],
         'If wages are most of the total cost, a rise in the wage raises total cost and the product\'s price by a lot, so sales and jobs fall by more. Few substitutes for the product, few machines to replace workers and a short time period all make demand for labour less elastic.')
    T.mc(LD, (1610, 'Nov 2021 P3 Q1 twin: higher MRP explains graduate pay'), 'Nov 2021 P3 MCQ 01', 'According to marginal productivity theory, experienced surgeons are paid more than hospital porters mainly because surgeons',
         'have a higher marginal revenue product', ['are a larger share of the hospital\'s workforce', 'are more likely to be members of a trade union', 'have a more elastic supply', 'work in less pleasant conditions'],
         'The theory says that demand for labour, and so the wage, depends on MRP: what an extra worker adds to output multiplied by the value of that output. Surgeons\' skills make their MRP high. Their supply is inelastic because training takes years, which raises pay further.')
    fig = sketch([([(10, 78), (74, 14)], 'D1'), ([(26, 92), (94, 24)], 'D2'), (SL, 'S')], 'Quantity of software engineers', 'Wage rate', 'The labour market for software engineers: demand shifts right from D1 to D2 along supply S',
                 guides=[(43, 45, 'Q1', 'W1'), (58, 60, 'Q2', 'W2')])
    T.mc(LD, (1620, '2018 P1 Q7 as an item: technology raises MRP'), 'AQA 2018 P1 Q07 (MCQ shape)', 'Figure 1 shows a change in the labour market for software engineers.\n\nWhich one of the following is most likely to have caused the change from D1 to D2?',
         'A rise in the productivity of software engineers', ['A fall in the price of the software they produce', 'A fall in the number of graduates in computer science', 'A rise in the wage paid to software engineers', 'An increase in the number of engineers from abroad'],
         'Higher productivity raises marginal product and so MRP, and MRP is the demand curve for labour. A lower price for their software would cut MRP. The number of graduates and of engineers from abroad affects supply, and a change in the wage is a movement along the curve.', fig)
    p0, p1, mp, w0, w1 = 5, 4, [40, 50, 44, 36, 31, 26, 21], 100, 118
    n0 = max(k + 1 for k, m in enumerate(mp) if p0 * m >= w0); n1 = max(k + 1 for k, m in enumerate(mp) if p1 * m >= w1)
    nw = max(k + 1 for k, m in enumerate(mp) if p0 * m >= w1); np_ = max(k + 1 for k, m in enumerate(mp) if p1 * m >= w0)
    T.num(LD, (1920, 'two changes at once through MRP: both must be applied, like dividing indices in 2022 P3 Q10 (19%)'), 'AQA 2023 P3 MCQ 13 (shape)',
          'A firm in a perfectly competitive product market can hire any number of workers at the going wage. The table shows the marginal product of each worker (units a day).\n\n%s\n\nThe price of the product falls from £%d to £%d and the daily wage rises from £%d to £%d. By how many workers does the profit-maximising level of employment fall?'
          % (tab(['Worker', 1, 2, 3, 4, 5, 6, 7], ['Extra output'] + mp), p0, p1, w0, w1),
          n0 - n1, [n0 - nw, n0, n1, 0, 3], lambda v: num(v),
          'Hire while price × marginal product is at least the wage. At first £5 × marginal product must be at least £100, so marginal product must be at least 20: %d workers. Afterwards £4 × marginal product must be at least £118, so at least 29.5: %d workers. Employment falls by %d. Changing only the wage or only the price gives a fall of 1.' % (n0, n1, n0 - n1))
    assert (n0, n1, nw, np_) == (7, 5, 6, 6)

    # =============================== SUPPLY OF LABOUR ===============================
    fig = sketch([(DL, 'D'), ([(8, 32), (66, 90)], 'S2'), ([(22, 8), (92, 78)], 'S1')], 'Quantity of secondary school teachers', 'Wage rate', 'The labour market for teachers: supply shifts left from S1 to S2', guides=[(57, 43, 'Q1', 'W1'), (38, 62, 'Q2', 'W2')])
    T.mc(LS, (1600, 'Nov 2021 P3 Q27 twin'), 'Nov 2021 P3 MCQ 27', 'Figure 1 shows a change in the labour market for secondary school teachers.\n\nWhich one of the following is most likely to have caused the shift from S1 to S2?',
         'A rise in teachers\' workload', ['A fall in the number of school-age children', 'A fall in the wage paid to teachers', 'A shorter training course for new teachers', 'Longer holidays for teachers'],
         'S1 to S2 is a fall in supply: fewer people are willing to teach at every wage. A heavier workload makes the job less attractive, a non-monetary factor. A lower wage is a movement along the curve, fewer children cuts demand for teachers, and shorter training or longer holidays would raise supply.', fig)
    T.mc(LS, (1590, 'non-monetary factors told apart from monetary, one idea; 2023 P1 Q11 calls the topic accessible'), 'AQA 2023 P1 Q11 (MCQ shape)', 'Which one of the following is a non-monetary factor that affects the supply of labour to an occupation?',
         'The chance to work from home', ['A performance bonus', 'The employer\'s contribution to a pension', 'The rate of pay for overtime', 'The wage paid in other occupations'],
         'Non-monetary factors are features of the job other than pay: hours, location, risk, status, job satisfaction, flexibility. Bonuses, overtime and pensions are all part of the money reward, and pay elsewhere is a monetary reason to choose another job.')
    for ex, ans, r_, why in [('A former steelworker in south Wales cannot get any of the many jobs for web designers advertised in the same town.', 'occupational immobility of labour', 1580, 'The jobs are close by but need skills the worker does not have: occupational immobility. Retraining is the usual policy answer.'),
                             ('A nurse in Middlesbrough turns down a better-paid job in Oxford because she cannot afford to rent a home there.', 'geographical immobility of labour', 1570, 'The nurse has the right skills, but housing costs stop the move: geographical immobility (2022 P3 Q30, 93% right).')]:
        T.mc(LS, (r_, '2022 P3 Q30 twin: one of the easiest items of its paper'), 'AQA 2022 P3 MCQ 30', ex + '\n\nThis is an example of', ans,
             [x for x in ['occupational immobility of labour', 'geographical immobility of labour', 'monopsony power', 'seasonal unemployment', 'wage discrimination'] if x != ans], why)
    T.mc(LS, (1640, '2022 P3 Q27 twin'), 'AQA 2022 P3 MCQ 27', 'Wages for similar office jobs are lower in a small coastal town than in a big city, yet employers in the town fill their vacancies easily. Which one of the following best explains this?',
         'The cost of living is lower in the town', ['Office workers in the town have a higher marginal revenue product', 'The demand for office workers is higher in the town', 'The national minimum wage does not apply in the town', 'There are fewer office workers than jobs in the town'],
         'Workers care about what their pay will buy and about where they live. If housing is cheaper and the sea is close, they accept a lower money wage, so the supply of labour in the town is higher at each wage. Higher demand or a shortage of workers would push the town\'s wages up.')
    T.mc(LS, (1660, 'elasticity of labour supply: training time; one step but often reversed'), 'AQA 2023 P3 MCQ 26 (shape)', 'The short-run supply of airline pilots is likely to be less wage elastic than the supply of cabin crew because',
         'pilots need years of training', ['airlines need more cabin crew than pilots on each flight', 'cabin crew earn less than pilots', 'the demand for air travel is income elastic', 'wages are a small share of an airline\'s total costs'],
         'If pay for pilots rises today, few extra people can qualify for years, so the quantity supplied hardly changes. Cabin crew can be trained in weeks. The share of wages in costs and the demand for flights affect the demand for labour, not its supply.')
    T.mc(LS, (1620, 'benefits and the incentive to work: 2023 P1 Q7 as an item'), 'AQA 2023 P1 Q07 (MCQ shape)', 'The government cuts out-of-work benefits. Other things being equal, what is the most likely effect in the market for low-skilled labour?',
         'The supply of labour rises and the wage falls', ['The demand for labour falls and the wage falls', 'The demand for labour rises and the wage rises', 'The supply of labour falls and the wage rises', 'The supply of labour rises and the wage rises'],
         'With less income when out of work, more people are willing to take a job at each wage: supply shifts right, and the wage falls along the demand curve. The policy works through workers\' choices, not through how much labour firms want.')
    # A*: total labour supply numbers: participation x population
    a0, b0, a1, b1 = F(42), F(78), F(44), F(75)
    s0, s1 = a0 * b0 / 100, a1 * b1 / 100
    T.num(LS, (1910, '2025 P3 Q21 twin with inverted sign trap: two products then a % change; the rate falls by 3 points but numbers hardly move'), 'AQA 2025 P3 MCQ 21',
          'In 2015 a country had %d million people of working age, and %d%% of them were in the labour force. In 2025 it had %d million people of working age, and %d%% of them were in the labour force.\n\nWhat was the percentage change in the size of the labour force?' % (a0, b0, a1, b1),
          pct(s0, s1), [b1 - b0, pct(b0, b1), pct(a0, a1), -pct(s0, s1), pct(a0, a1) - pct(b0, b1)], lambda v: fmt(v, 1, True) + '%',
          'Labour force = working-age population × participation rate: %s million in 2015 and %s million in 2025, a change of %s%%. The fall in the rate is 3 percentage points or %s%%, and the rise in population is %s%%; neither is the change in the number of workers.'
          % (fmt(s0, 2), fmt(s1, 2), fmt(pct(s0, s1), 1, True), fmt(-pct(b0, b1), 1), fmt(pct(a0, a1), 1)))

    # =============================== WAGES IN A COMPETITIVE MARKET ===============================
    T.mc(WG, (1690, '2023 P3 Q25 twin: two causes that both raise the wage'), 'AQA 2023 P3 MCQ 25', 'Which one of the following pairs of changes would be certain to raise the equilibrium wage of electricians in a competitive labour market?',
         'A longer apprenticeship and a rise in the building of new homes', ['A longer apprenticeship and a fall in the building of new homes', 'A rise in the number of electricians from abroad and a rise in the building of new homes', 'A shorter apprenticeship and a fall in the building of new homes', 'Better working conditions and a rise in the building of new homes'],
         'A longer apprenticeship makes it harder to qualify, so supply shifts left; more house building raises derived demand, so demand shifts right. Both push the wage up. In each other pair at least one change pushes the wage down, so the result is either lower or uncertain.')
    T.mc(WG, (1610, 'adjustment in a labour market with excess demand, 2024 P1 Q7 idea'), 'AQA 2024 P1 Q07 (MCQ shape)', 'In a perfectly competitive labour market the wage is below its equilibrium level. Which one of the following is most likely to happen?',
         'Employers offer higher wages to fill vacancies', ['The demand curve for labour shifts to the left', 'Unemployment rises as firms cut jobs', 'Workers accept lower wages to keep their jobs', 'The supply curve of labour shifts to the left'],
         'Below equilibrium firms want more workers than are willing to work: excess demand, seen as unfilled vacancies. Firms bid the wage up, which attracts more workers and leads firms to want fewer, until the two are equal. These are movements along the curves, not shifts.')
    T.mc(WG, (1590, 'wage taker in a competitive labour market, definition level'), 'AQA 2022 P3 MCQ 20 (shape)', 'A small firm hires workers in a perfectly competitive labour market. The supply of labour to this firm is',
         'perfectly elastic at the market wage', ['perfectly inelastic at the current level of employment', 'the same as the supply of labour to the whole market', 'downward sloping', 'upward sloping and below the marginal cost of labour'],
         'The firm is one of many, so it can hire as many workers as it wants at the going wage and none below it: it is a wage taker. An upward-sloping supply below the marginal cost of labour describes a monopsonist.')
    for i, (job, dd, ss, r_) in enumerate([('plumbers', (60, 1), (12, 1), 1740), ('chefs', (90, 2), (15, 1), 1750)]):
        a, b_ = dd; c, d = ss; sh = 6
        w0 = F(a - c, b_ + d); w1 = F(a + sh - c, b_ + d); q1 = c + d * w1
        T.num(WG, (r_, 'linear labour demand and supply: Level 2 maths, two steps'), 'AQA 2023 P3 MCQ 10 (shape)',
              'In the competitive labour market for %s in a city, demand is Ld = %d − %sW and supply is Ls = %d + W, where W is the hourly wage (£) and L is thousands of workers.\n\nDemand rises by 6 thousand workers at every wage. How many workers are employed at the new equilibrium?' % (job, a, b_ if b_ > 1 else '', c),
              q1, [c + d * w0, c + d * w0 + sh, w1, q1 + sh, q1 - 1], lambda v: fmt(v, 0 if v == int(v) else 1) + ' thousand',
              'Set %d − %sW = %d + W: W = £%s, so employment is %d + %s = %s thousand. At the old wage of £%s it was %s thousand. Employment rises by less than the 6 thousand shift, because the higher wage makes firms want fewer workers.'
              % (a + sh, b_ if b_ > 1 else '', c, fmt(w1, 2), c, fmt(w1, 2), fmt(q1, 0), fmt(w0, 2), fmt(c + d * w0, 0)))
    T.mc(WG, (1650, 'relative wages between two occupations, spec 4.1.6.3 (never tested as such)'), 'Nov 2021 P3 MCQ 01 (shape)', 'In competitive labour markets, train cleaners and train drivers are equally hard to do without. Which one of the following best explains why train drivers are paid more?',
         'The supply of qualified drivers is smaller relative to the demand for them', ['Drivers have a lower opportunity cost of working than cleaners', 'Passengers buy tickets because of the drivers and not the cleaners', 'The demand for cleaners is not a derived demand', 'The supply of cleaners is less elastic than the supply of drivers'],
         'Pay depends on demand and supply together. Many people are able to clean a train with little training, so supply is large and the wage low; few are trained to drive one. Both jobs are in derived demand, and being essential does not by itself make pay high.')
    ny, inf, h = F(8), F(5), F(-10)
    real = ((1 + ny / 100) * (1 + h / 100) / (1 + inf / 100) - 1) * 100
    T.num(WG, (1950, 'real weekly pay from three changes: 2024 P1 Q1 real terms (under 10% full marks) with one more factor'), 'AQA 2024 P1 Q01 (MCQ shape)',
          'Over two years the hourly wage of warehouse workers rises by 8%, the number of hours they work each week falls by 10%, and consumer prices rise by 5%.\n\nWhat is the percentage change in their real weekly pay?',
          real, [ny - inf, ny + h, ny + h - inf, ((1 + ny / 100) / (1 + inf / 100) - 1) * 100, ((1 + ny / 100) * (1 + h / 100) - 1) * 100], lambda v: fmt(v, 1, True) + '%',
          'Weekly pay = hourly wage × hours, so it changes by a factor of 1.08 × 0.90 = 0.972. Divide by the price level: 0.972 ÷ 1.05 = %s, a change of %s%%. Real hourly pay has risen by %s%%, but workers have less to spend. Adding and subtracting the percentages gives only an approximation.'
          % (fmt(1 + real / 100, 4), fmt(real, 1, True), fmt(((1 + ny / 100) / (1 + inf / 100) - 1) * 100, 1)))

    # =============================== MONOPSONY AND UNIONS ===============================
    fig = monop(guides=[(xm, mm, None, 'W3'), (xm, sm, 'Q1', 'W1'), (xc, wc, 'Q2', 'W2')])
    for ask, ans, r_, why in [('What wage will the monopsonist pay, and how many workers will it employ?', 'W1 and Q1', 1740, 'The monopsonist hires up to the point where the marginal cost of labour equals MRP, at Q1. It then pays only the wage needed to attract Q1 workers, read from the supply curve: W1. W3 is the MRP of the last worker, not the wage.'),
                              ('What would the wage and employment be if this labour market were perfectly competitive?', 'W2 and Q2', 1710, 'With many employers no firm affects the wage, so the outcome is where supply equals demand: W2 and Q2. A monopsonist pays less (W1) and employs fewer (Q1).')]:
        T.mc(IM, (r_, '2022 P3 Q28 twin; that item had 65%+ facility, but monopsony diagrams were weak in three Paper 1 sittings'), 'AQA 2022 P3 MCQ 28', 'Figure 1 shows a labour market with a single employer, a monopsonist.\n\n' + ask, ans, [x for x in ['W1 and Q1', 'W1 and Q2', 'W2 and Q1', 'W2 and Q2', 'W3 and Q1'] if x != ans], why, fig)
    fig2 = monop([([(0, wc), (xc + 14, wc)], 'Wu', 4, 4, True)], guides=[(xm, sm, 'Q1', 'W1'), (xc, wc, 'Q2', None)])
    T.mc(IM, (1900, 'a union wage in a monopsony raises pay and jobs: bilateral monopoly diagrams were weak in three sittings (Nov 2020 Q7, 2022 Q3, 2023 Q12)'), 'AQA 2023 P1 Q12 (MCQ shape)',
         'Figure 1 shows a monopsony labour market. A trade union then negotiates a wage of Wu for all workers.\n\nWhat is the effect on employment?', 'It rises from Q1 to Q2, because the marginal cost of hiring another worker is now the constant wage Wu',
         ['It falls below Q1, because a higher wage always reduces the quantity of labour demanded', 'It stays at Q1, because the employer still faces the same marginal cost of labour', 'It falls from Q2 to Q1, because the union restricts the supply of labour', 'It rises from Q1 to Q2, because the demand curve for labour shifts to the right'],
         'Before the agreement each extra worker meant paying every worker more, so MCL was above the wage and the firm stopped at Q1. With one agreed wage, hiring another worker costs just Wu, up to the point where the supply curve crosses Wu. The firm hires until MRP = Wu, which is Q2. Demand for labour has not shifted.', fig2)
    for i, (firm, w, mrp, r_) in enumerate([('A mining company in a remote town', [100, 110, 120, 130, 140, 150], [220, 200, 180, 160, 140, 120], 1900), ('The only hospital in a region', [80, 90, 100, 110, 120, 130], [170, 155, 140, 128, 118, 105], 1910)]):
        tc = [w[k] * (k + 1) for k in range(6)]; mcl = [tc[0]] + [y_ - x_ for x_, y_ in zip(tc, tc[1:])]
        n = max(k + 1 for k in range(6) if mcl[k] <= mrp[k]); comp = max(k + 1 for k in range(6) if w[k] <= mrp[k])
        assert n != comp
        T.num(IM, (r_, 'the marginal cost of labour has to be worked out from the wage bill; most will compare MRP with the wage'), 'AQA 2025 P3 MCQ 08 (shape)',
              '%s is the only employer of a type of skilled worker. To hire more workers it must raise the daily wage of all of them. The table shows the wage needed to attract each number of workers, and their marginal revenue product (MRP).\n\n%s\n\nWhat daily wage will the employer pay if it maximises profit?'
              % (firm, tab(['Workers', 1, 2, 3, 4, 5, 6], ['Wage (£)'] + w, ['MRP (£)'] + mrp)),
              w[n - 1], [w[comp - 1], mrp[n - 1], mcl[n - 1] if mcl[n - 1] != mrp[n - 1] else mcl[n], w[0], w[n]], gbp0,
              'Wage bill = wage × workers: %s. The marginal cost of labour is the change in the wage bill: %s. It is no more than MRP up to %d workers, and the wage that attracts %d is £%d. Comparing MRP with the wage itself would give %d workers at £%d, the competitive result.'
              % (', '.join('£%d' % x for x in tc), ', '.join('£%d' % x for x in mcl), n, n, w[n - 1], comp, w[comp - 1]))
    T.mc(IM, (1600, 'what gives a union power: one idea'), 'AQA 2022 P1 Q03 (MCQ shape)', 'A trade union is most likely to win a large pay rise for its members without many job losses when',
         'the demand for its members\' labour is wage inelastic', ['a large share of the workforce does not belong to the union', 'firms can easily replace its members with machines', 'the industry sells its product in a very competitive world market', 'there is high unemployment among workers with the same skills'],
         'If demand for labour is inelastic, firms cut few jobs when the wage rises, so the union can push harder. Low membership, easy automation, tough competition and a queue of unemployed workers with the same skills all weaken the union\'s position.')
    fig = sketch([(DL, 'D'), (SL, 'S'), ([(0, 70), (92, 70)], 'Wu', 4, 4, True)], 'Quantity of labour', 'Wage rate', 'A competitive labour market with a union wage above the equilibrium', guides=[(30, 70, 'Q1', None), (49, 51, 'Q2', 'We'), (68, 70, 'Q3', None)])
    T.mc(IM, (1620, 'union wage in a competitive market, jobs lost against total excess supply'), 'AQA 2024 P1 Q08 (MCQ shape)', 'Figure 1 shows a competitive labour market in which a trade union then negotiates a wage of Wu.\n\nBy how much does employment fall?',
         'Q1Q2', ['OQ1', 'OQ2', 'Q1Q3', 'Q2Q3'],
         'At the equilibrium wage OQ2 workers are employed. At Wu firms want only OQ1, so employment falls by Q1Q2. The excess supply of labour is larger, Q1Q3, because the higher wage also attracts Q2Q3 more people to look for this work.', fig)
    T.num(IM, (1720, '2025 P3 Q21 twin: number = employees × rate, then a % change'), 'AQA 2025 P3 MCQ 21', 'In 2005 there were 24.0 million employees in a country and 30.0% of them were trade union members. In 2025 there were 28.0 million employees and 22.5% were members.\n\nWhat was the percentage change in the number of trade union members?',
          pct(F(72, 10), F(63, 10)), [F(-75, 10), pct(30, F(225, 10)), pct(24, 28), pct(F(63, 10), F(72, 10)) * -1, F(125, 10)], lambda v: fmt(v, 1, True) + '%',
          'Members: 24.0m × 30.0% = 7.2m and 28.0m × 22.5% = 6.3m. The change is −0.9 ÷ 7.2 × 100 = −12.5%. The rate fell by 7.5 percentage points, or 25%, but there were more employees, so the number of members fell by less.')

    # =============================== NATIONAL MINIMUM WAGE ===============================
    fig = sketch([(DL, 'D'), (SL, 'S'), ([(0, 68), (92, 68)], 'NMW', 4, 4, True)], 'Quantity of labour', 'Wage rate', 'A competitive labour market with a national minimum wage above the equilibrium', guides=[(32, 68, 'Q1', None), (49, 51, 'Q2', 'We'), (66, 68, 'Q3', None)])
    T.mc(MW, (1610, 'reads unemployment off the standard diagram'), 'Nov 2021 P3 MCQ 15 (shape)', 'Figure 1 shows a competitive labour market after a national minimum wage (NMW) is introduced.\n\nWhat is the excess supply of labour at the NMW?', 'Q1Q3', ['OQ1', 'Q1Q2', 'Q2Q3', 'OQ3'],
         'At the NMW firms demand OQ1 workers and OQ3 people want to work, so Q1Q3 cannot find a job in this market. Only Q1Q2 of them have lost a job; Q2Q3 have been attracted by the higher wage.', fig)
    T.mc(MW, (1580, 'Nov 2021 P3 Q15 twin'), 'Nov 2021 P3 MCQ 15', 'A rise in the national minimum wage will cause the smallest loss of jobs in an industry where', 'the demand for labour is wage inelastic',
         ['most workers already earn less than the new minimum', 'the product has many close substitutes from abroad', 'wages are most of the total cost of production', 'workers can easily be replaced by machines'],
         'The more inelastic the demand for labour, the smaller the fall in jobs when the wage is pushed up. Easy automation, wages as most of total cost, and strong foreign competition all make labour demand more elastic, so more jobs would go.')
    T.mc(MW, (1590, 'a floor below equilibrium has no effect; a common trap at an easy level'), 'AQA 2025 P3 MCQ 14 (shape)', 'The equilibrium wage for plasterers is £22 an hour. The national minimum wage rises from £12.71 to £13.21 an hour. What is the most likely direct effect on the market for plasterers?', 'No change in wages or employment',
         ['A fall in wages and a rise in employment', 'A rise in wages and a fall in employment', 'A rise in wages and a rise in employment', 'Excess supply of plasterers'],
         'A minimum wage only binds when it is above the wage the market would set. Plasterers already earn more, so nothing changes directly. Some employers may later raise pay to keep the gap between skilled and unskilled workers.')
    T.mc(MW, (1600, 'who pays the minimum wage: a mistake reported on P3 Nov 2020 B33'), 'AQA 2019 P1 Q14 (MCQ shape)', 'Which one of the following statements about the UK\'s national minimum wage is correct?', 'It is a legal minimum that employers must pay from their own revenue',
         ['It is a benefit paid by the government to low-paid workers', 'It is set by negotiation between trade unions and each employer', 'It is the wage at which the demand for labour equals the supply', 'It is a target that large employers are encouraged to meet'],
         'Employers pay it, not the government, and it is the law and not a target. The government sets the rates after advice from the Low Pay Commission. It is usually above the wage that some low-paid markets would reach without it.')
    T.num(MW, (1850, 'real-terms change, the most failed calculation in any report (2024 P1 Q1, under 10% full marks), eased by options to choose from'), 'AQA 2024 P1 Q01 (MCQ shape)', 'The national minimum wage for workers aged 21 and over was £11.44 an hour in 2024 and £12.71 an hour in 2026. Consumer prices rose by 7% over the same period.\n\nWhich one of the following is closest to the percentage rise in the minimum wage in real terms?',
          pct(F(1144) * F(107, 100), 1271), [pct(1144, 1271), pct(1144, 1271) + 7, 7, pct(1271, 1144) * -1, F(127, 10)], lambda v: fmt(v, 1) + '%',
          'Divide the change in the money wage by the change in prices: (12.71 ÷ 11.44) ÷ 1.07 = 1.038, a real rise of 3.8%. The money rise is 11.1%. Subtracting inflation (4.1%) is only an approximation.')
    T.num(MW, (1930, 'wage bill after a minimum wage with an elasticity: three linked steps, and earnings can rise while jobs fall'), 'AQA 2022 P3 MCQ 08 (shape)',
          'In a low-paid industry 50 000 people each work 30 hours a week at £12 an hour. A minimum wage of £13.20 is introduced. The wage elasticity of demand for labour is −0.4, and hours per worker do not change.\n\nWhat happens to the total weekly earnings of workers in the industry?',
          F(48000) * 30 * F(132, 10) - F(50000) * 30 * 12, [F(50000) * 30 * F(12, 10), F(-2000) * 30 * 12, F(48000) * 30 * F(12, 10), F(-2000) * 30 * F(132, 10)], lambda v: ('They rise by £%s' if v > 0 else 'They fall by £%s') % num(abs(v)),
          'The wage rises by 10%, so employment falls by 0.4 × 10% = 4%, to 48 000. Earnings go from 50 000 × 30 × £12 = £18 000 000 to 48 000 × 30 × £13.20 = £19 008 000, a rise of £1 008 000. The workers who keep their jobs gain more in total than the 2 000 who lose them, because demand for labour is inelastic.')
    w, mrp = [100, 110, 120, 130, 140], [210, 180, 138, 132, 120]
    tc = [w[k] * (k + 1) for k in range(5)]; mcl = [tc[0]] + [y_ - x_ for x_, y_ in zip(tc, tc[1:])]
    n = max(k + 1 for k in range(5) if mcl[k] <= mrp[k]); floor = 130
    m = max(k + 1 for k in range(5) if max(w[k], floor) == floor and mrp[k] >= floor)
    T.mc(MW, (1940, 'minimum wage in a monopsony with numbers: needs MCL before and after; monopsony weak in three sittings'), 'AQA 2023 P1 Q12 (MCQ shape)',
         'A town has only one large employer of packing workers. The table shows the daily wage needed to attract each number of workers (hundreds) and the marginal revenue product (MRP) of labour.\n\n%s\n\nThe employer maximises profit. The government then sets a minimum wage of £%d a day. What happens to employment?' % (tab(['Workers', 1, 2, 3, 4, 5], ['Wage (£)'] + w, ['MRP (£)'] + mrp), floor),
         'It rises by 200 workers', ['It falls by 100 workers', 'It falls by 200 workers', 'It does not change', 'It rises by 100 workers'],
         'Before: the wage bill is %s, so the marginal cost of labour is %s. That is no more than MRP up to %d hundred workers, at a wage of £%d. After: every worker up to 4 hundred costs £%d, and MRP is at least £%d up to %d hundred, so employment rises by 200. In a monopsony a minimum wage between the old wage and MRP can raise both pay and jobs.'
         % (', '.join('£%d' % x for x in tc), ', '.join('£%d' % x for x in mcl), n, w[n - 1], floor, floor, m))
    assert m - n == 2

    # =============================== DISCRIMINATION ===============================
    T.mc(DI, (1640, '2025 P3 Q22 twin: best example of wage discrimination'), 'AQA 2025 P3 MCQ 22', 'Which one of the following is the best example of wage discrimination?',
         'An employer pays an older worker less than a younger one who does the same job equally well', ['A bank pays its cashiers in London more than its cashiers in Leeds, where living costs are lower', 'A factory pays a premium to workers who agree to do night shifts', 'A football club pays its best player more than its reserve goalkeeper', 'A school pays its head teacher more than a newly qualified teacher'],
         'Wage discrimination means paying different wages for reasons unrelated to productivity or the features of the job. Differences that reflect skill, responsibility, unpleasant hours or the local cost of living are not discrimination.')
    T.mc(DI, (1620, 'conditions for wage discrimination, spec 4.1.6.7'), 'AQA 2022 P3 MCQ 09 (shape)', 'An employer with the power to set wages wants to practise wage discrimination in order to cut its wage bill. Which one of the following is necessary?',
         'It can identify groups of workers with different elasticities of supply', ['All workers must have the same marginal revenue product', 'The workers must all belong to a trade union', 'There must be many other employers of the same workers', 'There must be a national minimum wage'],
         'The employer pays each group just enough to attract it, so it must be able to tell the groups apart and they must differ in how easily they would leave. With many other employers, workers paid too little would move, so the employer needs some monopsony power.')
    T.num(DI, (1660, 'pay gap formula with the right base (2022 P1 Q5: almost 40% used the wrong base)'), 'AQA 2022 P1 Q05 (MCQ shape)', 'The median hourly pay of men in an industry is £21.50 and the median hourly pay of women is £18.92. The gender pay gap is the difference as a percentage of men\'s pay.\n\nWhat is the gender pay gap?',
          pct(F(2150), F(1892)) * -1, [pct(1892, 2150), F(258, 100), 88, F(258, 40), pct(1892 + 2150, 2 * 2150)], lambda v: fmt(v, 1) + '%',
          '(21.50 − 18.92) ÷ 21.50 × 100 = 12.0%. Dividing by women\'s pay gives how much more men earn than women, 13.6%, which is not how the gap is defined.')
    T.mc(DI, (1650, 'effect of employer prejudice on demand for labour, Nov 2021 P1 Q7'), 'Nov 2021 P1 Q07 (MCQ shape)', 'Some employers wrongly believe that workers with foreign qualifications are less productive. What is the most likely effect on the market for these workers?',
         'Demand for them is lower, so their wage and employment are lower', ['Demand for them is higher, so their wage and employment are higher', 'Supply of them is higher, so their wage is lower and employment is higher', 'Supply of them is lower, so their wage is higher and employment is lower', 'Their wage is lower, so more of them are employed'],
         'Demand for labour depends on what employers think a worker\'s MRP is. If they underestimate it, demand for this group is below what it should be: both the wage and the number hired are too low. The error comes from the employers\' side, not from the number of workers.')
    T.mc(DI, (1690, 'cost of discrimination to the employer: reasoning, not recall'), 'Nov 2021 P1 Q08 (MCQ shape)', 'In a competitive product market, an employer that refuses to hire women who are as productive as men is likely to find that its costs are higher than its rivals\'. This is because it',
         'recruits from a smaller supply of labour, so it must pay a higher wage', ['employs workers with a higher marginal product', 'faces a more elastic demand for its product', 'gains from economies of scale', 'has to pay women more than men'],
         'Cutting out part of the workforce shifts the supply of labour to the firm left, so it pays more for the same work. Rivals that do not discriminate have lower costs, which is why some economists expect competition to reduce discrimination over time. In practice it may take a long time.')
    menA, wA, pA, menB, wB, pB = 80, 40, 15, 20, 60, 25   # jobs: senior £25, junior £15
    mm_ = F(20 * 15 + 80 * 25, 100); ww_ = F(60 * 15 + 40 * 25, 100)
    T.num(DI, (1950, 'a pay gap with equal pay in every job: weighted means, the 2025 P3 Q30 trap plus the interpretation most miss'), 'AQA 2025 P3 MCQ 30 (shape)',
          'A firm pays every junior worker £15 an hour and every senior worker £25 an hour. It employs 100 men, of whom 80 are senior, and 100 women, of whom 40 are senior.\n\nWhat is the firm\'s mean gender pay gap, as a percentage of men\'s mean pay?',
          (mm_ - ww_) / mm_ * 100, [0, (mm_ - ww_) / ww_ * 100, 40, 50, mm_ - ww_], lambda v: fmt(v, 1) + '%',
          'Men\'s mean pay = (80 × 25 + 20 × 15) ÷ 100 = £%s. Women\'s mean pay = (40 × 25 + 60 × 15) ÷ 100 = £%s. The gap is £%s ÷ £%s = %s%%. Men and women in the same job are paid the same, so the gap comes from who holds the senior jobs. That may reflect discrimination in promotion, career breaks or choice of job, which the figure cannot show.'
          % (fmt(mm_, 2), fmt(ww_, 2), fmt(mm_ - ww_, 2), fmt(mm_, 2), fmt((mm_ - ww_) / mm_ * 100, 1)))

    # =============================== EXTRACT A PAIRS ===============================
    f = chart('Median hourly pay of HGV (lorry) drivers in the UK (£)', [2021, 2022, 2024, 2025], [('HGV drivers', [F(x, 100) for x in (1255, 1420, 1578, 1625)])], '£ an hour', kind='bar', ymin=0, fmt_=lambda v: '%.2f' % v, show=[(0, 1), (0, 2)], source='Source: ONS; Department for Transport')
    T.pair(WG, (1660, '01 a one-step % change (about 55% full marks); 02 links vacancies to pay'), 'AQA 2024 P1 Q05–Q06 (shape)', 'Lorry drivers\' pay',
           [table('Table 1: Survey of UK firms that employ HGV drivers (% of firms)', ['Firms', 'Oct–Dec 2021', 'Jul–Sep 2023'], [['With vacancies', 43, 23], ['Raised pay', 46, 17]], source='Source: Department for Transport. Raised pay: in the last three months')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the median hourly pay of HGV drivers between 2021 and 2022. Give your answer to one decimal place.',
           calc2(chg(1255, 1420), '(14.20 − 12.55) ÷ 12.55 × 100 = %s%%' % fmt(pct(1255, 1420), 3), 'the right method with a slip in rounding, or the wrong base (%s%%); the rise in pounds (£1.65) on its own scores 0' % fmt(pct(1420, 1255) * -1, 1)),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that a shortage of HGV drivers caused their pay to rise.',
           ['A shortage is excess demand for labour at the current wage: firms cannot fill their vacancies and bid the wage up',
            'Table 1: at the end of 2021, 43% of firms had vacancies for drivers, and 46% had raised pay in the last three months',
            'Figure 1: median pay rose from £12.55 to £14.20 an hour between 2021 and 2022 (%s)' % chg(1255, 1420),
            'By 2023 only 23% of firms had vacancies and only 17% had raised pay: as the shortage eased, fewer firms needed to pay more',
            'Pay then grew more slowly: from £14.20 to £15.78 over the two years to 2024, and by %s in 2025' % chg(1578, 1625),
            'Good answers explain how the wage adjusts, and may note that prices were also rising fast in 2022, so part of the rise was general inflation'],
           'Real data, checked 24 Dec 2026: Department for Transport, HGV driver vacancies reports for 2023, 2024 and 2025 (median pay from ONS, Annual Survey of Hours and Earnings; 2025 provisional).')
    f = chart('Output per hour worked and real average pay in the UK, 2000 to 2019 (index, 2000 = 100)', [2000, 2005, 2010, 2015, 2019], [('Output per hour', [100, 109, 116, 119, 127]), ('Real average pay', [100, 113, 116, 113, 117])], 'Index (2000 = 100)', ymin=90, source='Source: ONS; World Bank (consumer prices)')
    T.pair(LD, (1700, '01 output for each £1 of pay in two years, then the change in pence (2019 P1 Q5 type); 02 productivity and pay with a gap to notice'), 'AQA 2019 P1 Q05–Q06 (shape)', 'Productivity and pay',
           [table('Table 1: Output and pay in the UK (£ billion)', ['Year', 'Value of output (GDP)', 'Total cost of employees'], [['2019', '2 263', '1 094'], ['2025', '3 048', '1 520']], source='Source: ONS')], f,
           'Using the data in Extract A (Table 1), calculate the change between 2019 and 2025 in the value of output for each £1 spent on employees. Give your answer to the nearest penny.',
           calc2('−6p (a fall of 6p)', '2019: 2 263 ÷ 1 094 = £2.069; 2025: 3 048 ÷ 1 520 = £2.005; change = −£0.063', 'both values right with no change worked out, or no minus sign and no word such as "fall"; OR the right method with one slip'),
           'Explain how the data in Extract A (Figure 1) show that rising productivity is likely to have increased the demand for labour in the UK.',
           ['Demand for labour depends on marginal revenue product: marginal product × the value of output. Higher productivity raises MRP, so firms will pay more for each worker',
            'Output per hour rose from 100 to 127 between 2000 and 2019, a rise of 27%',
            'Real pay rose over the same period from 100 to 117: a higher real wage is what we expect if demand for labour has shifted right',
            'From 2000 to 2005 both rose quickly. From 2010 to 2015, when productivity grew by only about 3%, real pay fell',
            'Pay rose by less than productivity, so part of the gain went to profits, pensions or other costs: bargaining power also matters',
            'Good answers note that the figure does not show employment, so a change in the supply of labour could also explain the change in pay'],
           'Real data, checked 24 Dec 2026: ONS series LZVB (output per hour), KAB9 (average weekly earnings), YBHA (GDP) and DTWM (compensation of employees); pay is put in real terms with the World Bank\'s consumer price index for the UK.')
    DFE = 'Source: Department for Education, Graduate labour market statistics 2024'
    f = chart('Median yearly pay by qualification and sex, England, 2024 (£000)', ['Postgraduate', 'Graduate', 'Non-graduate'], [('Men', [F(505, 10), F(485, 10), F(335, 10)]), ('Women', [F(45), F(38), F(275, 10)])], '£ thousand', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 1), (1, 1)], source=DFE)
    gapd = F(105, 485) * 100
    T.pair(DI, (1690, '01 pay gap on the right base (2022 P1 Q5: almost 40% zero); 02 needs "same qualification" explained'), 'Nov 2021 P1 Q05–Q06 (shape)', 'Pay and qualifications',
           [table('Table 1: Graduates of working age in England, 2024 (%)', ['Graduates', 'In work', 'In a high-skilled job'], [['Men', '89.5', '71.6'], ['Women', '85.9', '64.6']], source=DFE)], f,
           'Using the data in Extract A (Figure 1), calculate the gap between the median pay of men and women who are graduates, as a percentage of men\'s pay. Give your answer to one decimal place.',
           calc2(fmt(gapd, 1) + '%', '(48.5 − 38.0) ÷ 48.5 × 100 = %s%%' % fmt(gapd, 3), 'the right method with a slip in rounding, or no % sign; OR women\'s pay as the base ({}%)'.format(fmt(F(105, 380) * 100, 1))),
           'Explain how the data in Extract A (Figure 1) show that there may be wage discrimination against women.',
           ['Wage discrimination: workers who are equally productive are paid different wages',
            'Qualifications are a rough guide to productivity, so comparing people with the same qualification removes one reason for a pay difference',
            'At every level men earn more: £48 500 against £38 000 for graduates, and £33 500 against £27 500 for non-graduates',
            'The gap is largest for graduates (£10 500 a year, %s%% of men\'s pay) and smallest for postgraduates (£5 500)' % fmt(gapd, 1),
            'So something other than qualifications affects pay, and discrimination is one possible reason',
            'Good answers explain why it is only "may": the figure does not compare the same job, subject, experience or hours, and Table 1 shows that fewer women graduates are in high-skilled jobs'],
           'Real data, checked 24 Dec 2026: Department for Education, Graduate labour market statistics 2024. The pay of graduate women and non-graduate men is worked out from the gaps the department gives.')

    # =============================== NINE-MARKERS ===============================
    T.nine(IM, (1870, 'monopsony diagram required: weak in three sittings (Nov 2020 Q7, 2022 Q3, 2023 Q12)'), 'AQA 2022 P1 Q03 (shape)', 'The biggest employer in town',
           '''When an online retailer opened a giant warehouse outside a former mining town, it became the employer of one in eight local workers. Few people in the town own a car and the nearest city is over an hour away by bus.
           Pay at the warehouse is lower than at the same company's site near Birmingham, where several large firms compete for staff. 'If we wanted another two hundred people here we would have to raise pay for everyone,' said a manager, 'so we manage with fewer.' ''',
           'If we wanted another two hundred people here we would have to raise pay for everyone', 'With the help of a diagram, explain why wages and employment may be lower in a labour market dominated by one large employer.',
           'monopsony: upward-sloping supply (ACL), MCL above it, demand (MRP); employment Q1 where MCL = MRP, wage W1 read from supply; compared with the competitive wage and employment (W2, Q2)',
           ['Monopsony: a single or dominant buyer of labour ([[the employer of one in eight local workers]])',
            'The firm faces the market supply curve, so to attract more workers it must raise the wage for all of them ([[we would have to raise pay for everyone]]). The marginal cost of labour is therefore above the wage',
            'It employs labour up to MCL = MRP and pays only the wage on the supply curve, so workers are paid less than their MRP',
            'Compared with a competitive market, both the wage and employment are lower',
            'Workers cannot easily leave: supply to the firm is inelastic because of geographical immobility ([[Few people in the town own a car]])',
            'Near Birmingham [[several large firms compete for staff]], so the outcome is closer to the competitive wage',
            'Common error: reading the wage from the MCL or MRP curve and not from the supply curve'])
    T.nine(LD, (1760, '2018 P1 Q7 twin turned round: a fall in MRP for one group'), 'AQA 2018 P1 Q07 (shape)', 'Translators and artificial intelligence',
           '''Companies once paid professional translators to turn every manual, website and contract into other languages. Much of that work is now done in seconds by artificial intelligence, with a person paid only to check the result.
           The rate paid for each thousand words has fallen by about a third in five years. Interpreters who work face to face in courts and hospitals have seen little change. 'My clients have not stopped needing translation,' said one translator. 'They have stopped needing me.' ''',
           'The rate paid for each thousand words has fallen by about a third in five years', 'With the help of a diagram, explain how new technology may lead to lower wages in some occupations.',
           'labour market for translators: demand (MRP) shifts left from D1 to D2; the wage falls from W1 to W2 and employment from Q1 to Q2',
           ['Demand for labour is derived and depends on MRP. A cheaper substitute for labour, capital in the form of AI, cuts what a human translator adds ([[Much of that work is now done in seconds by artificial intelligence]])',
            'Demand for translators shifts left. At the old wage there is excess supply of translators, who accept lower rates to get work',
            'The wage falls to W2 and some translators leave for other jobs',
            'If they cannot easily retrain (occupational immobility) supply is inelastic, so the wage falls further',
            'Where labour is hard to replace, demand hardly changes ([[Interpreters who work face to face in courts and hospitals]])',
            'Technology can also be a complement: demand rises for workers who build, run or check it, so some wages rise',
            'Good answers explain why MRP falls and do not just say that jobs are lost'])
    T.nine(LS, (1740, 'supply shift with monetary and non-monetary causes; 2023 P1 Q11 says factors get listed and not developed'), 'AQA 2023 P1 Q07 (shape)', 'Who wants to be a chef?',
           '''Restaurants across the UK say that they cannot find enough chefs. Many experienced chefs left during the pandemic, found jobs with regular daytime hours and did not come back. Fewer cooks now arrive from other European countries.
           Kitchens are hot, shifts end after midnight, and most weekends are worked. Some restaurants have closed on Mondays and Tuesdays to give staff two days off, and others have raised pay by a fifth.''',
           'others have raised pay by a fifth', 'With the help of a diagram, explain why a fall in the supply of chefs is likely to raise their wages.',
           'supply of chefs shifts left (S1 to S2); excess demand for chefs at W1; the wage rises to W2 and employment falls to Q2',
           ['The supply of labour to an occupation is the number willing and able to work at each wage. It depends on pay and on non-monetary factors',
            'Non-monetary factors have reduced it: [[shifts end after midnight]], compared with [[jobs with regular daytime hours]]',
            '[[Fewer cooks now arrive from other European countries]]: a smaller pool of qualified labour',
            'At the old wage restaurants cannot fill their vacancies: excess demand for labour. They compete by offering more, and the wage rises until the market clears',
            'The higher wage extends supply along S2 and reduces the number of chefs restaurants want',
            'The size of the rise depends on elasticities: training takes time, so supply is inelastic in the short run; demand is more elastic if meals out are price elastic and wages are a big share of costs',
            'Better conditions ([[two days off]]) are another way to bring supply back without raising the wage'])
    T.nine(MW, (1800, '"how and to what extent" (2024 P1 Q7: few answered the second half) on a minimum wage'), 'AQA 2024 P1 Q07', 'The minimum wage and small hotels',
           '''The national minimum wage for adults rose from £12.71 to £13.21 an hour in 2027. Hotels and cafes on the Lancashire coast employ thousands of cleaners, kitchen staff and waiters, nearly all of them at or close to the minimum.
           Wages are more than a third of a typical hotel's costs, and guests can easily choose a holiday abroad. Some owners say that they will cut hours or use self-check-in screens. Others report that staff now stay longer, which saves the cost of training new ones.''',
           'Some owners say that they will cut hours or use self-check-in screens', 'With the help of a diagram, explain how and to what extent a rise in the national minimum wage is likely to affect employment in hotels.',
           'competitive labour market with the minimum wage raised further above equilibrium: quantity demanded falls from Q1 to Q2 and excess supply grows. A monopsony diagram showing little or no loss of jobs is also credited',
           ['A higher legal minimum raises the cost of each hour worked. Firms move up their demand curve for labour and employ fewer hours; more people want the jobs, so excess supply rises',
            'How: fewer hours, fewer staff, or capital in place of labour ([[self-check-in screens]])',
            'To what extent: elasticity of demand for labour. Wages are a large share of costs ([[more than a third]]) and the product has substitutes ([[a holiday abroad]]), so demand may be fairly elastic',
            'Some tasks, such as cleaning rooms, are hard to automate, which makes demand less elastic',
            'Offsetting effects: lower staff turnover and higher effort raise productivity ([[staff now stay longer]]); all rivals in the UK face the same rise; low-paid workers spend more',
            'If hotels have monopsony power in small towns, employment may not fall',
            'The rise is just under 4%, so after inflation the real increase, and so the effect, is probably small'],
           'Real, checked 23 Dec 2026 on gov.uk: the National Living Wage (21 and over) is £12.71 from April 2026 and £13.21 from April 2027 (announced 28 October 2026). Recheck once the April 2028 rate is announced.')

    # =============================== ESSAYS ===============================
    T.essay(IM, (1930, '2023 P1 Q12 twin with a monopsony 15: the least popular essay of its paper, and monopsony diagrams weak in three sittings'), 'AQA 2023 P1 Q11–Q12 (shape)', ('09', '10'),
            'In some labour markets a few large employers hire most of the workers: the National Health Service employs most of the nurses in the UK, and a handful of firms employ most warehouse workers in some regions. Trade union membership has fallen from around a third of employees in 1995 to just over a fifth in 2025, although it rose slightly in the latest year. Some economists argue that stronger unions would make labour markets fairer and even raise employment.',
            'Explain how the existence of monopsony power affects the wage rate and the level of employment in a labour market.',
            ['Monopsony: one dominant buyer of labour, able to influence the wage. Examples: NHS nurses, a large factory in a remote town',
             'Compare with perfect competition: many small employers, each a wage taker, wage and employment where demand meets supply',
             'The monopsonist faces an upward-sloping supply curve; to hire one more worker it raises the wage for all, so MCL lies above ACL (supply)',
             'Profit maximisation: employ up to MCL = MRP, then pay the wage on the supply curve',
             'Diagram: lower wage (W1 below W2) and lower employment (Q1 below Q2) than in competition; workers paid less than their MRP',
             'The less elastic the supply of labour, the bigger the gap: workers who cannot move easily have weaker bargaining positions',
             'Degrees of monopsony power: a few large employers may act in a similar way; new employers or home working weaken it',
             'A minimum wage or union wage makes the marginal cost of labour constant up to the supply curve, so both wage and employment can rise',
             'Good answers use the diagram to explain why the employer chooses to hire fewer workers'],
            'Evaluate the view that stronger trade unions are the best way to protect workers against powerful employers.',
            ['Define trade union, collective bargaining and monopsony power; "protect" covers pay, conditions and jobs',
                  'For: a union matches one seller of labour against one buyer (bilateral monopoly); the wage can rise towards MRP and employment can rise too (diagram)',
                  'Unions also deal with safety, sick pay and unfair dismissal, give workers information, and may lower staff turnover and raise productivity',
                  'Against: in a competitive labour market a union wage above equilibrium cuts employment; insiders gain and outsiders lose',
                  'Strikes harm third parties (patients, passengers, pupils) and output; higher wages may be passed on as higher prices',
                  'Few private-sector workers are members (about one in eight in 2025), so stronger unions may help public-sector workers most',
                  'Alternatives: a national minimum wage reaches non-members and is simple, but only helps the lowest paid; competition policy and better transport give workers more employers to choose from; employment law on contracts and dismissal; training raises MRP and mobility',
                  'The outcome of bilateral bargaining is uncertain and depends on relative strength, on the state of the economy and on the elasticity of demand for labour',
                  'Government failure: laws to strengthen unions may be captured by groups with political links; laws to restrict them may leave workers exposed',
                  'Evaluation: unions are most useful where monopsony power is real and workers cannot move; elsewhere a minimum wage or more competition between employers may do more. "Best" depends on the market and on whose interests count',
                  'Examples: resident doctors in England won a 22% rise over two years in 2024 after a long series of strikes; workers at Amazon in Coventry narrowly voted against union recognition in 2024; Sweden has high union membership and no legal minimum wage',
                  'An overall assessment of whether stronger unions are the best way to protect workers against powerful employers'],
            'Real, checked 23 Dec 2026 (Department for Business and Trade, Trade Union Statistics 2025): 32.4% of employees were members in 1995 and 22.4% in 2025 (22.0% in 2024); private sector 12.1%, public sector 48.5%.')
    T.essay(WG, (1850, '15 relative wages between occupations (spec 4.1.6.3, not yet set); 25 on whether markets set pay well'), 'Nov 2021 P1 Q05–Q08 (essay shape)', ('11', '12'),
            'A top footballer in England can earn more in a week than a paramedic earns in several years. Delivery riders, cleaners and care workers, who were praised as key workers during the pandemic, are among the lowest paid. Some people say that this shows pay has nothing to do with the value of a job to society. Others reply that wages simply reflect demand and supply.',
            'Explain why wages differ between occupations.',
            ['In a competitive market the wage is set by the demand for and supply of labour in each occupation. Two diagrams side by side work well',
             'Demand side: MRP = marginal product × the value of output. A top footballer attracts millions of viewers and sponsors, so MRP is very high; a paramedic\'s output is not sold in a market',
             'Supply side: talent, qualifications and length of training limit the number able to do the job; supply of elite footballers is almost perfectly inelastic',
             'Non-monetary factors: unpleasant, risky or unsocial work may need higher pay; satisfying or flexible work may be done for less',
             'Many people can do low-skilled jobs, so supply is large and elastic, and pay low',
             'Labour is immobile (occupational and geographical), so differences do not disappear',
             'Imperfections: monopsony employers hold down pay (NHS), unions raise it (train drivers), discrimination affects groups',
             'Government: minimum wage, public sector pay policy',
             'Good answers apply both demand and supply to two named occupations'],
            'Assess the view that the government should not interfere with the wages set by market forces.',
            ['Market forces set wages that ration labour, signal where workers are needed and reward skill',
                  "For: wage differences give an incentive to train and to move; interference can cause unemployment or shortages (minimum or maximum wage diagram); governments do not know each worker's MRP",
                  'High pay may be needed to attract talent that could move abroad; high earners pay a large share of income tax',
                  'Against: real labour markets are not perfectly competitive. Monopsony, poor information, discrimination and immobility mean pay may be below MRP',
                  'The market wage ignores positive externalities: care workers and paramedics give benefits to society beyond what anyone pays for',
                  'Equity: very low pay causes poverty even in work and adds to spending on benefits',
                  'Policies: national minimum wage (effects on jobs have been small in the UK so far, partly because of monopsony), anti-discrimination law, maximum pay ratios, higher public sector pay, training',
                  'Tax and benefits can change final incomes while leaving wages alone: this keeps the signals but may blunt incentives',
                  'Government failure: pay caps in the public sector can cause shortages; rules may push work into the informal economy',
                  'Evaluation: strong case for wages to be mainly set by markets, with intervention where power is unequal or pay is below a decent minimum; depends on how competitive each market is and on value judgements about fairness',
                  'Examples: the UK minimum wage has risen from £3.60 in 1999 to £12.71 in 2026; limits on public sector pay from 2010 to 2017 were followed by shortages of nurses and teachers; Sweden leaves minimum pay to agreements between unions and employers',
                  'An overall assessment of whether the government should interfere with wages set by market forces'],
            'The comparisons in the stimulus are well-known orders of magnitude (checked 23 Dec 2026: several Premier League players earn over £300 000 a week; a newly qualified paramedic earns under £40 000 a year).')
    T.essay(DI, (1920, 'wage discrimination as a 15 has not been set as an essay; needs a two-market monopsony or MRP explanation, and 25 has a qualifier ("only")'), 'Nov 2021 P1 Q07–Q08 (essay shape)', ('13', '14'),
            'In April 2026 the median hourly pay of women working full time in the UK was 6.8% below that of men; for all employees the gap was 12.3%. The Office for National Statistics points out that these figures compare all jobs, not pay for the same work. Large employers must already publish their gender pay gaps, and the government plans to extend this to pay gaps by ethnicity and disability.',
            'Explain how wage discrimination can affect the wages and employment of different groups of workers.',
            ['Wage discrimination: paying equally productive workers different wages. Paying more for greater skill or unpleasant hours is not discrimination',
             'Prejudice or poor information leads employers to underestimate a group\'s MRP: demand for that group shifts left, so its wage and employment are lower (diagram)',
             'Demand for the favoured group may be higher, so its wage rises: side-by-side diagrams',
             'A monopsonist can pay each group the lowest wage that attracts it, less to groups whose supply is inelastic because of caring duties or few local alternatives',
             'Crowding: a group kept out of some occupations increases the supply to others, and wages there fall',
             'Long-run effect: lower expected pay cuts the incentive to train, so differences in productivity appear that are the result of discrimination',
             'Conditions: employers with wage-setting power, groups that can be identified, little movement between employers',
             'Good answers explain a mechanism with a diagram, and do not just describe unfair treatment'],
            'Assess the view that wage gaps between groups of workers can only be reduced by government intervention.',
            ['A wage gap is an average difference; discrimination is only one cause. Others: occupation, hours, experience, career breaks, qualifications, region',
                  'For intervention: discrimination and poor information are market failures; the Equality Act makes unequal pay for equal work illegal; publishing pay gaps gives workers and customers information',
                  'Free childcare hours and shared parental leave tackle the cause of the larger gap for older workers',
                  'A minimum wage helps groups that are over-represented in low-paid work',
                  'Against: competitive markets punish firms that discriminate, since rivals can hire good workers cheaply; shortages of skilled workers push firms to widen recruitment',
                  "Firms act for themselves: flexible work, blind recruitment, returners' schemes; unions bargain for equal pay; attitudes change over time",
                  "Evidence: the full-time gap has fallen from over 16% to under 7% in 25 years, while women's education, attitudes and the law all changed, so causes are hard to separate",
                  'Costs of intervention: compliance costs, risk of tokenism, quotas may be seen as unfair and may miss the reasons why people choose different jobs',
                  'Government failure: a published average can mislead (a firm with equal pay for each job may still show a gap)',
                  'Evaluation: "only" is too strong; law sets the minimum and speeds up change, but the remaining gap depends on childcare, choice of occupation and promotion, where firms and families matter too',
                  'Examples: the UK Equal Pay Act 1970; compulsory gender pay reports for large employers since 2017; Iceland requires large firms to prove that they pay equally (2018); more free childcare in England since 2024 and 2025',
                  'An overall assessment of whether wage gaps can only be reduced by government intervention'],
            'Real, checked 23 Dec 2026 (ONS, Gender pay gap in the UK: 2026, provisional): full-time gap 6.8% (7.2% in 2025, 16.4% 25 years earlier); all employees 12.3%. Ethnicity and disability pay gap reporting is planned for large employers and not yet in force: recheck.')

    # =============================== CONTEXTS ===============================
    # Institute of Student Employers, Student Recruitment Survey 2025 (years of recruitment) and its reports of October 2024 and 2025
    ap, gv = [F(x) for x in (38, 86, 140, 140)], [F(6), F(4), F(-8)]
    f1 = chart('Average number of applications for each graduate job at large UK employers, 2002–03 to 2024–25', ['2002–03', '2022–23', '2023–24', '2024–25'], [('Applications', ap)], 'Applications per job', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(4)], half=True, source='Source: Institute of Student Employers, 2025')
    f2 = chart('Change in the number of graduate jobs at large UK employers, 2022–23 to 2024–25 (% on the year before)', ['2022–23', '2023–24', '2024–25'], [('Change', gv)], '% change', kind='bar', ymin=-10, fmt_=lambda v: ('−' if v < 0 else '') + '%d' % abs(v), show=[(0, i) for i in range(3)], fig=2, half=True, source='Source: Institute of Student Employers, 2025')
    c01 = safe(pct(ap[1], ap[-1]), 1)
    T.context(LD, (1850, '01 one-step % rise; 03 MRP shift down for one group and up for another (2018 P1 Q7); 04 markets or the state, 2018 P1 Q8'), 'AQA 2018 P1 Q05–Q08 (shape)', 'Artificial intelligence and graduate jobs', [f1, f2],
              ('The missing first rung', ['''For decades a degree was a reliable route into a well-paid office job. New graduates at law firms, banks and consultancies began by checking documents, summarising reports and building spreadsheets. In return for a modest starting salary they learned the business and moved up.''',
                         '''Much of that first-year work can now be done by artificial intelligence (AI) in minutes. Several large employers have cut the number of graduates they take on, and those that still recruit report hundreds of applications for a single place. Starting salaries in some of these jobs have not risen for three years, although prices have.''',
                         '''The effect is not the same everywhere. Firms are competing hard for engineers who can build and run AI systems, and pay for the best of them has soared. Employers of nurses, electricians and teachers still cannot find enough staff. Economists point out that rising employment costs and a slow economy have also made firms cautious, so AI is not the only cause. What worries many of them most is that a generation may never get the first job that leads to all the others.''']),
              ('What should be done?', ['''Some economists expect the market to adjust. When cash machines arrived, banks at first needed fewer cashiers in each branch, but the lower cost of running a branch led them to open more. New technology has destroyed jobs for two centuries, they say, and has always created more. Students are already moving towards courses in healthcare, engineering and skilled trades.''',
                                      '''Others fear that this time is different, because AI can do the thinking as well as the lifting. If firms stop training beginners, they may run short of experienced staff in ten years' time. No single firm has a reason to solve that problem, because the workers it trains can leave for a rival. Unemployment among recent graduates is already higher than for the workforce as a whole, and many are taking jobs in shops and bars that do not need a degree.''',
                                      '''Suggestions include a tax on firms that replace workers with AI, grants for employers that take on graduates, and free retraining for anyone whose job disappears. 'Governments cannot pick the jobs of the future,' said one business leader. 'They should leave the labour market to sort itself out.' ''']),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the average number of applications for each graduate job between 2022–23 and 2024–25. Give your answer to one decimal place.',
              calc2(fmt(c01, 1, True) + '%', '(140 − 86) ÷ 86 × 100 = %s%%' % fmt(pct(ap[1], ap[-1]), 3), 'the right method with a slip in rounding; OR the wrong base (38.6%, dividing by 140); the rise in applications (54) on its own scores 0'),
              'Explain how the data in Extract A show that there is excess supply in the market for graduate jobs.',
              ['Excess supply of labour: more people want to work at the current wage than firms want to hire',
               'Figure 1: applications for each job rose from 38 in 2002–03 to 140 in 2024–25, nearly four times as many',
               'Figure 2: the number of jobs grew by 6% and then 4%, but fell by 8% in 2024–25',
               'Applications per job rose from 86 to 140 in a year in which jobs were still growing, so the fall in jobs is not the only cause',
               'If the market cleared, the wage would fall or jobs would rise until the numbers matched; the widening gap shows that it has not',
               'Good answers note that one person makes many applications, and online applying is easy, so applications overstate the number of people'],
              ('B', 'Firms are competing hard for engineers who can build and run AI systems', 'With the help of a diagram, explain how advances in artificial intelligence may raise the wages of some workers and lower the wages of others.'),
              ['Diagram: two labour markets. For AI engineers, demand (MRP) shifts right and the wage rises steeply along an inelastic supply curve; for junior office staff, demand shifts left and the wage falls. One accurate, used diagram can reach Level 3 if the other case is explained',
               'Demand for labour is derived and depends on MRP',
               'Complements: AI raises what engineers produce and the value of it, so their MRP and demand rise ([[B:pay for the best of them has soared]])',
               'Supply of such engineers is inelastic in the short run because training is long, so most of the effect is on the wage',
               'Substitutes: AI does the first-year tasks more cheaply ([[B:in minutes]]), so the MRP of junior staff and the demand for them fall',
               'Excess supply of graduates holds wages down: money pay has been flat while prices rose, so the real wage has fallen ([[B:have not risen for three years]])',
               'Jobs that AI cannot do are hardly affected ([[B:nurses, electricians and teachers]])',
               'Good answers explain why MRP changes in each case'],
              ('C', 'They should leave the labour market to sort itself out', 'Using the data in the extracts and your knowledge of economics, evaluate the view that the government should not intervene when new technology changes the demand for labour.'),
              ['Definitions: derived demand, structural unemployment, occupational immobility, market forces',
                  'Context: graduate jobs fell by 8% in 2024–25, and applications per job rose by almost two thirds in two years (Extract A)',
                  'For no intervention: wages signal where labour is wanted; students are already responding ([[C:moving towards courses in healthcare]]); lower costs create new jobs, as with cash machines',
                  'A tax on AI would slow productivity growth, push firms abroad and be hard to define; governments have a poor record of picking winners',
                  'Against: retraining takes time and money, and workers are occupationally immobile, so unemployment can last and cause a permanent loss of skills',
                  'Market failure: training has positive externalities. A firm that trains a beginner may lose them to a rival ([[C:the workers it trains can leave for a rival]]), so too little training takes place',
                  'Information failure: students choose courses years before they know which skills will be wanted',
                  'Equity: the gains go to owners and a few engineers, so inequality may rise',
                  'Policies: retraining and lifelong learning; grants to employers who take on graduates (deadweight: some would have been hired anyway); better careers information; income support while people move; a tax on AI',
                  'Government failure: the state may train people for the wrong jobs, and programmes are slow in a fast-moving field',
                  'Other causes matter: a slow economy and higher employment costs ([[B:AI is not the only cause]]), so the answer may be better demand management and not technology policy',
                  'Evaluation: depends on the speed of change, on whether AI replaces or helps workers, and on time period. Markets may adjust in the long run, but the case for help with training and moving is strong; the case for taxing the technology is weaker',
                  'Examples: Denmark combines easy hiring and firing with generous benefits and retraining ("flexicurity"); UK coalfields that lost jobs in the 1980s still have lower employment, which shows the cost of leaving adjustment to the market',
                  'An overall assessment of whether the government should intervene when technology changes the demand for labour'],
              'Real, checked 24 Dec 2026: applications and jobs are from the Institute of Student Employers (surveys of 2024 and 2025). The Institute itself puts the rise in applications per job in 2023–24 at 59%, slightly less than its yearly averages imply. Extracts B and C are illustrative news text.')

    # ONS, Annual Survey of Hours and Earnings, April 2026, provisional; DBT, Trade union membership 1995 to 2025
    td, md = F(74376), F(40911)
    f1 = chart('Median yearly pay of full-time employees in the UK, April 2026 (£)', ['Train and tram drivers', 'All employees'], [('Median pay', [td, md])], '£', kind='bar', ymin=0, fmt_=lambda v: '%d %03d' % divmod(int(v), 1000) if v >= 1000 else '%d' % v, show=[(0, 0), (0, 1)], half=True, source='Source: Office for National Statistics, 2026 (provisional)')
    f2 = chart('Share of UK employees who belong to a trade union, 2025 (%)', ['Private', 'Transport', 'Education', 'Public'], [('Union members', [F(x, 10) for x in (121, 332, 474, 485)])], 'Per cent', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v if v % 1 else '%d' % v, show=[(0, i) for i in range(4)], xlabel='Private = private sector; Public = public sector', fig=2, half=True, source='Source: Department for Business and Trade, 2026')
    diff1 = td / md; c01 = safe(diff1 * 100 - 100, 1)
    T.context(IM, (1880, '01 "how much more than" needs the right base (2022 P1 Q5: almost 40% zero); 03 union wage diagram; 04 a two-sided 25 on unions (2024 P1 Q8)'), 'AQA 2024 P1 Q05–Q08 (shape)', 'Train drivers and their union', [f1, f2],
              ('Why are train drivers so well paid?', ['''Train drivers are among the best paid workers in Britain who do not need a degree. A new driver trains for a year or more, and each driver must learn every signal and gradient on a route before driving it alone. Train companies often poach drivers from each other because it is cheaper than training their own.''',
                         '''Nearly all train drivers belong to the same trade union. If they stop work the trains stop too, because nobody else is allowed to take their place. A day without trains costs the companies millions of pounds in lost fares and keeps commuters away from work.''',
                         '''In a long dispute that ended in 2024, drivers took part in many days of strikes and refused to work overtime. They accepted a pay rise of about 15% spread over three years. Their union said that members had gone five years without a rise while prices soared. Ministers said that the strikes had cost the economy more than the pay rise.''',
                         '''Hotel cleaners, who are rarely in a union, have no such power. Most earn close to the minimum wage, and many have more than one job. When they are unhappy they leave, and somebody else is hired within days.''']),
              ('Good for whom?', ['''Supporters of trade unions say that drivers show what can be won when workers stand together. A single worker has little choice but to accept what an employer offers, while a union can bargain as an equal. Unions also press for safer working hours, and a tired driver is a danger to everybody on the train.''',
                                 '''Critics reply that someone else pays for the higher wages. Passengers pay higher fares and taxpayers cover much of the railway's losses. Working practices agreed long ago, such as making Sunday work voluntary, lead to cancelled trains. Some companies abroad have introduced driverless trains, and critics say that high pay will bring that day closer in Britain. They add that a long strike does the most harm to people who had no part in the argument, such as nurses and shop workers who cannot work from home.''',
                                 '''Others point to the wider labour market. Most private sector workers have no union to speak for them, and their pay has grown slowly for more than a decade once inflation is taken into account. 'If more workers had a strong union,' one economist argued, 'Britain would have higher pay, better jobs and a fairer economy.' ''']),
              'Using the data in Extract A (Figure 1), calculate how much higher, in percentage terms, the median pay of train drivers was than the median pay of all employees in 2026. Give your answer to one decimal place.',
              calc2(fmt(c01, 1) + '%', '(74 376 − 40 911) ÷ 40 911 × 100 = %s%%' % fmt(diff1 * 100 - 100, 3), 'the right method with a slip in rounding, or no %% sign; OR the wrong base (%s%%, dividing by 74 376)' % fmt((td - md) / td * 100, 1)),
              'Explain how the data in Extract A show that trade unions may raise the pay of their members.',
              ['A union bargains for its members as a group, so where membership is high we would expect higher pay than the market would give',
               'Figure 2: 33.2% of employees in transport are in a union, almost three times the 12.1% in the private sector as a whole (and nearly all train drivers: Extract B)',
               'Figure 1: the median pay of drivers was £74 376 in 2026, against £40 911 for all employees',
               'So a group with a strong union is paid far more than the typical worker, which fits the claim',
               'Good answers see the limits: the data are for one year only, so they show that high pay and membership go together and not that one causes the other',
               'Training and responsibility also explain a high wage, and Figure 2 is for all transport workers and not only for drivers: hence "may"'],
              ('B', 'If they stop work the trains stop too', 'With the help of a diagram, explain how a trade union may be able to raise the wage of train drivers without causing many job losses.'),
              ['Diagram: labour market with a union wage Wu above the equilibrium We against a steep (wage inelastic) demand curve; employment falls only from Q1 to Q2. A monopsony diagram in which the wage rises with no fall in employment is also credited',
               'A union acts as a single seller of labour and uses collective bargaining, backed by the threat of strikes ([[B:many days of strikes]])',
               'The threat is strong because drivers cannot be replaced ([[B:nobody else is allowed to take their place]]) and lost fares are large ([[B:millions of pounds in lost fares]])',
               'Demand for drivers is inelastic: no close substitute for a driver, long training, and one driver serves hundreds of passengers, so the wage is a small part of the cost of each journey',
               'With inelastic demand a higher wage leads to a small fall in the quantity of labour demanded',
               'The union can also limit supply through rules on training and overtime, which raises the wage by shifting supply left',
               'In the long run demand is more elastic: automation and fewer services become possible',
               'Good answers link the elasticity of demand to the union\'s bargaining power'],
              ('C', 'Britain would have higher pay, better jobs and a fairer economy', 'Using the data in the extracts and your knowledge of economics, evaluate the view that an increase in the power of trade unions would benefit the UK economy.'),
              ['Definitions: trade union, collective bargaining; "benefit the economy" covers workers, firms, consumers and taxpayers',
                  'Context: 12.1% of private sector employees are members against 48.5% in the public sector (Extract A)',
                  'For: where employers have monopsony power, a union can raise both pay and employment (diagram); it gives weak workers a voice ([[C:a union can bargain as an equal]])',
                  'Better conditions and safety ([[C:safer working hours]]) may raise productivity and cut staff turnover; higher pay raises consumption',
                  'Less inequality if low-paid workers gain; higher wages may push firms to invest in capital',
                  'Against: in competitive markets a union wage above equilibrium causes unemployment; gains go to insiders',
                  'Costs passed to others: [[C:Passengers pay higher fares and taxpayers cover much]]; strikes impose external costs on commuters and other firms ([[B:keeps commuters away from work]])',
                  'Resistance to change ([[C:making Sunday work voluntary]]) holds back productivity; UK firms may lose competitiveness, and wage rises above productivity growth can add to cost-push inflation',
                  'High pay may speed up automation ([[C:driverless trains]])',
                  'Alternatives: minimum wage, better training, employment law, more competition between employers',
                  'Government failure: laws that favour unions may respond to political pressure and not to economic need',
                  'Evaluation: depends on the market (monopsony or competitive), on whether pay rises are matched by productivity, and on how unions use their power; train drivers are an unusual case, since few workers can stop a whole industry',
                  'Examples: 2022 to 2023 had the most working days lost to strikes in the UK since 1989; in Germany workers sit on the boards of large companies; the Employment Rights Act 2025 makes it easier for UK unions to organise',
                  'An overall assessment of whether more powerful unions would benefit the UK economy'],
              'Real, checked 23 Dec 2026: the train drivers\' dispute ended in September 2024 with a rise worth about 15% over three years; union membership in 2025 was 12.1% of private and 48.5% of public sector employees (Trade Union Statistics 2025). Checked 24 Dec 2026: median pay is from the ONS survey of April 2026 (provisional), as listed by Pay Precision; membership in transport (33.2%) and education (47.4%) is from the same government bulletin. The hotel cleaners and the quotations are illustrative.')
