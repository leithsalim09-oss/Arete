"""Twists on familiar questions, macro topics of the February mock (25 Dec 2026, after the ninth review).

Each one starts from something AQA often asks and changes one thing, so that the usual routine alone is not enough. Nothing
goes beyond the 7136 specification (docs/econ-spec.md): no accelerator sums, no multiplier from withdrawals, no capital or
liquidity ratios. Every number is an example unless `real` or the explanation names a source."""
from topic import *

PC0 = lambda v: fmt(v, 0, True) + '%'
PC1 = lambda v: fmt(v, 1, True) + '%'
PC2 = lambda v: fmt(v, 2, True) + '%'
R1 = lambda v: fmt(v, 1) + '%'
R2 = lambda v: fmt(v, 2) + '%'
P0 = lambda v: money(v, 0)
P2 = lambda v: money(v, 2)
BN = lambda v: ('−' if v < 0 else '') + '£%s billion' % (num(abs(v)) if F(v).denominator == 1 else fmt(abs(v), 1))
TH = lambda v: num(v)

def register(B):
    adas(Topic(B, 'Aggregate demand and supply', 'twa'))
    measures(Topic(B, 'Measures of economic performance', 'twm'))
    objectives(Topic(B, 'Macroeconomic objectives and policy', 'two'))
    growth(Topic(B, 'Economic growth', 'twr'))
    finance(Topic(B, 'Financial markets and monetary policy', 'twb'))
    fiscal(Topic(B, 'Fiscal policy', 'twt'))
    supply(Topic(B, 'Supply-side policies', 'tws'))
    world(Topic(B, 'The international economy', 'twi'))

def adas(T):
    CF, CO, MU, SR, LR, EQ = 'National income and the circular flow', 'Components of aggregate demand', 'The multiplier and accelerator', 'Short-run aggregate supply', 'Long-run aggregate supply', 'Macroeconomic equilibrium and shocks'
    T.num(MU, (1810, 'part of the first round of spending leaks abroad before the multiplier starts'), 'AQA 2023 P3 MCQ 10 (multiplier, twist)',
          'Firms in a country spend an extra £10 billion on new machines, and 30% of these are bought from abroad. The marginal propensity to consume is 0.5, there is spare capacity, and all consumer goods are made at home.\n\nWhat is the total rise in national income?',
          14, [7, 20, 10, 17, 6], BN,
          'The machines bought from abroad raise investment and imports by the same £3 billion, so only £7 billion is spent at home. The multiplier is 1 ÷ (1 − 0.5) = 2, and 7 × 2 = £14 billion. How much a government or a firm can raise national income depends on where the money is first spent as well as on the marginal propensity to consume.')
    T.num(CO, (1830, 'saving ratio and income both change; consumption has to be found for each year'), 'Spec 4.2.2.3 (saving ratio, twist)',
          'Households\' disposable income is £1 500 billion and rises by 4%. In the same year their saving ratio falls from 10% to 8%.\n\nBy what percentage does consumption rise?',
          '6.3', ['2.0', '4.0', '6.0', '22.2', '5.8'], R1,
          'At first consumption is 90% of 1 500 = £1 350 billion. Income becomes £1 560 billion, and consumption 92% of it: £1 435.2 billion. The rise is 85.2 ÷ 1 350 = 6.3%. A fall in saving can make spending grow faster than income for a time, but it cannot do so for ever.')
    T.num(CO, (1780, 'weights used backwards: the growth of one component that offsets the fall of another'), 'Spec 4.2.2.3 (weights of AD, twist)',
          'Consumption makes up 60% of a country\'s aggregate demand and investment 15%. Next year investment is expected to fall by 12%. The other components will not change.\n\nBy how much must consumption rise to keep aggregate demand the same?',
          3, ['1.8', '12', '7.2', '4', '0.45'], lambda v: (fmt(v, 0) if F(v).denominator == 1 else fmt(v, 2 if F(v) < 1 else 1)) + '%',
          'The fall in investment takes 0.15 × 12 = 1.8% off aggregate demand. Consumption is 60% of the total, so it has to grow by 1.8 ÷ 0.6 = 3%. Investment is much smaller than consumption but changes far more from year to year, which is why it matters so much for the economic cycle.')
    T.mc(CF, (1680, 'unsold goods as a sign of disequilibrium in the circular flow'), 'Spec 4.2.2.1 (disequilibrium, twist)',
         'In a year firms make goods worth £50 billion more than they sell, and the goods pile up in warehouses. The government and foreign buyers do not change their plans. What is most likely to happen next?',
         'Firms cut output, and national income falls', ['Firms raise output, and national income rises', 'Prices rise, because there is a shortage', 'National income stays the same, because output equals income', 'Imports rise to replace the goods'],
         'Planned spending is less than output: planned withdrawals are greater than planned injections. Firms did not intend to hold these goods, so they produce less and may lay off workers. Income falls until planned spending and output are equal again. The model works through unsold stocks, long before any prices change.')
    T.mc(EQ, (1790, 'separates output from employment when productivity rises'), 'Spec 4.2.2.2 (AD/AS outcome, twist)',
         'In one year a country\'s price level falls slightly, its real output rises by 2% and its unemployment rate goes up. The size of the labour force does not change. Which is the most likely cause?',
         'New technology that raises output per worker by more than 2%', ['A fall in consumer confidence', 'A large cut in income tax', 'A rise in the world price of oil', 'Slower growth of labour productivity'],
         'Lower prices with higher output point to a rise in aggregate supply and not to a change in demand. If output per worker grows faster than output, fewer workers are needed. So higher output need not mean lower unemployment: aggregate demand has to grow as fast as productivity to keep people in work.')
    T.mc(CO, (1750, 'rising investment can be read two ways; asks which evidence tells them apart'), 'Spec 4.2.2.3 (investment, twist)',
         'Interest rates in a country rise and investment by firms rises as well. A newspaper says that this proves the theory of investment wrong. What is the best reply?',
         'Expected profits may have risen by more than the cost of borrowing', ['Firms prefer to borrow when it is more expensive', 'Investment does not depend on interest rates at all', 'Higher interest rates make machines cheaper', 'Saving and investment are the same thing'],
         'The theory says that a higher interest rate reduces investment if other things stay the same. In a boom other things change: sales grow, factories are full and firms expect high profits. Central banks also raise rates because demand is strong, so the two often rise together. That does not show that one causes the other.')
    T.num(LR, (1850, 'capacity and demand growth compared over two years; the gap must be compounded'), 'Spec 4.2.2.6 (capacity, twist)',
          'An economy starts at its normal capacity output of £2 000 billion. Over the next two years its capacity grows by 1.5% a year, while aggregate demand rises enough to buy 3% more output a year at the present price level.\n\nTo the nearest billion, how much greater than capacity is demand at the end of the second year?',
          61, [30, 60, 62, 121, 91], BN,
          'Capacity: 2 000 × 1.015² = £2 060 billion (2 060.45). Demand: 2 000 × 1.03² = £2 122 billion (2 121.80). The difference is 121.80 − 60.45 = £61 billion. Output cannot stay that far above normal capacity, so most of the extra demand will turn into higher prices.')
    T.mc(SR, (1720, 'one event that lowers costs for some firms and raises them for others; net effect must be judged'), 'Spec 4.2.2.5 (exchange rate and costs)',
         'The pound rises by 10%. British airlines buy fuel and aircraft in dollars and sell most of their tickets in pounds. What is the most direct effect on them, and on short-run aggregate supply in the UK?',
         'Their costs fall, which helps to shift SRAS to the right', ['Their costs rise, which helps to shift SRAS to the left', 'Their costs fall, which causes a movement along SRAS', 'Their costs do not change, because fuel is priced in dollars', 'Their costs rise, which shifts aggregate demand to the left'],
         'A stronger pound buys more dollars, so the same fuel costs fewer pounds. Lower costs of production at every price level shift SRAS to the right. At the same time British exports become dearer abroad, which reduces aggregate demand, so the effect on output as a whole is uncertain while the price level is likely to be lower.')

def measures(T):
    IN, IX, INF, LS, CC = 'Economic indicators', 'Index numbers', 'Measuring inflation', 'National income and living standards', 'Comparing countries'
    T.num(IN, (1810, 'productivity per hour from three growth rates; hours per worker fall'), 'Spec 4.2.1.2 (productivity, twist)',
          'In a year a country\'s real GDP rises by 3.0%, the number of people in work rises by 2.0%, and the average hours that each of them works fall by 1.5%.\n\nWhat is the change in output per hour worked?',
          '2.5', ['1.0', '-0.5', '3.5', '0.5', '6.5'], PC1,
          'Total hours: 1.020 × 0.985 = 1.0047, so they rise by only 0.47%. Output per hour: 1.030 ÷ 1.0047 = 1.0252, a rise of 2.5%. Output per worker went up by only about 1%. With shorter hours the two measures of labour productivity can tell quite different stories.')
    T.num(INF, (1690, 'a hidden price rise: the pack shrinks and the price does not'), 'Spec 4.2.1.3 (hidden inflation, twist)',
          'A packet of biscuits still costs £1.80, but it now holds 180 grams and not 200 grams.\n\nBy what percentage has the price per gram risen?',
          '11.1', ['0', '10.0', '9.0', '20.0', '90.0'], R1,
          'Before, 100 grams cost 1.80 ÷ 2 = 90p. Now they cost 1.80 ÷ 1.8 = £1.00. The rise is 10 ÷ 90 = 11.1%. The packet is 10% smaller, but the price rise is larger than 10% because it is measured from the lower old price. Statisticians count this as inflation, although the price on the packet has not changed.')
    T.num(INF, (1860, 'works back from the target to the room that is left in the rest of the year'), 'AQA 2025 P3 MCQ 16 (CPI, twist)',
          'A country\'s consumer price index was 128.0 last December. In September this year it is 129.9. The central bank wants inflation over the year to December to be 2.0%.\n\nBy how much can prices rise between September and December?',
          '0.51', ['0.02', '0.50', '1.48', '2.00', '0.10'], R2,
          'The index may reach 128.0 × 1.02 = 130.56 in December. From September that is 0.66 points, or 0.66 ÷ 129.9 = 0.51%. An index point is not a per cent, unless the index happens to stand at 100. Most of the year\'s inflation has already taken place, so policy can no longer do much about it.')
    T.num(IN, (1770, 'the rate falls although nobody finds a job'), 'AQA Nov 2021 P3 MCQ 17 (rate, twist)',
          'A country has a labour force of 32.0 million, of whom 2.0 million are unemployed. During the year 400 000 of the unemployed give up looking for work. The number of people in work does not change.\n\nWhat is the new rate of unemployment?',
          '5.1', ['5.0', '6.3', '6.2', '7.5', '6.4'], R1,
          'Those who stop looking are no longer unemployed, and they are no longer in the labour force either: 1.6 ÷ 31.6 = 5.1%. The rate was 6.25% before. It has fallen by more than a percentage point although nobody has found a job. So the unemployment rate should be read together with the employment and inactivity rates.')
    T.num(LS, (1700, 'only what is produced in the year counts in GDP'), 'Spec 4.2.2.1 (what GDP counts, twist)',
          'A family sells a house that was built in 1950 for £300 000. It pays an estate agent £6 000 and a removal firm £900, and spends £1 100 on paint and brushes that were made this year in the same country.\n\nHow much does all this add to the country\'s GDP this year?',
          8000, [308000, 300000, 6900, 6000, 307100], P0,
          'GDP measures what is produced in the year. The house was produced in 1950, so its sale only changes the owner. The services of the agent and the removal firm and the paint are produced now: 6 000 + 900 + 1 100 = £8 000. A boom in house sales therefore adds to GDP mostly through fees and moving costs.')
    T.num(IX, (1740, 'two series with different base years are joined'), 'Spec 4.2.1.3 (linking two series, twist)',
          'An index of exports with 2015 = 100 stood at 120 in 2020, when it was replaced. The new index has 2020 = 100 and stands at 110 in 2025.\n\nBy what percentage did exports rise between 2015 and 2025?',
          32, [30, 10, 20, 15, '9.2'], lambda v: (fmt(v, 0) if F(v).denominator == 1 else fmt(v, 1)) + '%',
          'By 2020 exports were 1.20 times their level of 2015, and by 2025 they were 1.10 times that: 1.20 × 1.10 = 1.32, a rise of 32%. Adding 20 and 10 leaves out the growth on the first 20%. The new index looks lower than the old one only because it starts again from 100.')
    T.mc(CC, (1670, 'reads the gap between two rankings'), 'AQA 2025 P3 MCQ 12 (HDI, twist)',
         'A country is 30th in the world for income per head but only 75th for the Human Development Index. What does this suggest?',
         'Its health or education is poor for a country with its income', ['Its income is shared more equally than in most countries', 'Its currency is worth less than its purchasing power', 'Its income per head is lower than in most countries', 'Its people work shorter hours than in most countries'],
         'The Human Development Index combines income with life expectancy and years of schooling. If the income rank is much better than the total, the other two parts must be pulling it down. Countries that live from oil are sometimes like this. The index says nothing about how income is shared or how long people work.')
    T.mc(INF, (1760, 'the same rate of inflation, but different months explain it: base effects against current price rises'), 'Spec 4.2.1.3 (base effect, twist)',
         'In two countries prices are 4% higher than a year ago. In Country X they rose by 4% in the first month and have not changed since. In Country Y they have risen by about a third of a per cent in every month. Which statement is correct?',
         'Inflation is over in X for now but is still going on in Y', ['Inflation is higher in X than in Y', 'Inflation is still going on in X but is over in Y', 'The cost of living has risen by more in Y than in X', 'Prices will fall next month in X'],
         'The annual rate looks back over twelve months, so it is 4% in both. In X it comes from one jump, and once that month is more than a year ago the rate will drop to zero, if nothing else changes. In Y prices go on rising. Prices in X have not come down: they just rise no further. So a central bank has more reason to act in Y.')

def objectives(T):
    OB, UN, CA, CO, PH = 'Objectives and conflicts', 'Types and causes of unemployment', 'Causes of inflation', 'Consequences of inflation and deflation', 'The Phillips curve'
    T.num(CA, (1840, 'takes one item out of a weighted average to find the rest'), 'AQA 2022 P3 MCQ 04 (weights, twist)',
          'Consumer price inflation in a country is 2.0%, exactly on target. Energy has a weight of 10% in the index, and its price has fallen by 16% over the year.\n\nBy how much have all other prices risen on average?',
          '4.0', ['2.0', '3.6', '18.0', '0.4', '5.6'], R1,
          'Energy takes 0.10 × 16 = 1.6 percentage points off inflation. So the other 90% must add 2.0 + 1.6 = 3.6 points, and 3.6 ÷ 0.9 = 4.0%. Inflation is on target only because of cheaper energy. When energy stops falling, the rate will go up. This is why central banks also look at inflation without energy and food.')
    T.num(CA, (1810, 'compares the rise in unit cost with the rise in price to see what profit did'), 'Spec 4.2.3.3 (profit margins, twist)',
          'Wages are 60% of a firm\'s costs and materials 40%. In a year the wages paid for each unit rise by 5% and materials by 10%. The firm raises its price by 9%.\n\nBy how much did the cost of each unit rise, and what happened to profit as a share of the price?',
          7, ['7.5', 15, '5', '9', '3.5'], lambda v: 'By %s%%, and the share %s' % (num(v) if F(v).denominator == 1 else fmt(v, 1), 'rose' if v < 9 else 'did not change' if v == 9 else 'fell'),
          'Cost per unit: 0.6 × 5 + 0.4 × 10 = 7%. A simple average of the two rises would ignore the weights. The price went up by 9%, more than cost, so profit is a larger share of it. Dearer materials started the rise in prices, but wider profit margins added to it. Cost-push inflation is not always caused by wages.')
    T.num(PH, (1920, 'reads the slope as the cost of bringing inflation down over several years'), 'AQA 2023 P3 MCQ 16 (Phillips, twist)',
          'Inflation is 8% and a government wants to bring it down to 2%. Each percentage point off inflation needs unemployment to be 1.5 percentage points above its natural rate of 5% for one year. The government wants to spread this evenly over three years.\n\nWhat will unemployment be in each of the three years?',
          8, [14, 9, '6.5', '9.5', 7], lambda v: (num(v) if F(v).denominator == 1 else fmt(v, 1)) + '%',
          'Inflation has to fall by 6 points, which needs 6 × 1.5 = 9 points of extra unemployment in total. Over three years that is 3 points a year: 5 + 3 = 8%. If people believe that inflation will come down, wage claims fall and the cost is smaller. This is why the credibility of a central bank matters.')
    T.num(CO, (1830, 'deflation makes a fixed debt heavier; the change is compounded and divides'), 'Spec 4.2.3.3 (debt deflation, twist)',
          'A family owes £100 000, a sum that is fixed in money. Prices and wages fall by 2% a year for three years, and the family repays nothing.\n\nTo the nearest £100, what is the debt worth at the end, in the prices of the first year?',
          106200, [94000, 94100, 100000, 106000, 98000], P0,
          'After three years prices are 0.98³ = 0.941 of their old level. The debt is still £100 000, and 100 000 ÷ 0.9412 = £106 200 in the old prices. The family has lower pay but the same debt, so it has to cut its spending. This lowers aggregate demand further, which is one reason why deflation can feed itself.')
    T.mc(UN, (1750, 'uses vacancies and unemployment together to diagnose the type'), 'Spec 4.2.3.2 (vacancies, twist)',
         'A country has 1.2 million unemployed people and 1.2 million vacancies, and both numbers have been high for years. What does this suggest about its unemployment?',
         'It is mainly structural or frictional, so more demand would do little', ['It is mainly cyclical, so the government should cut taxes', 'It is mainly caused by real wages that are too low', 'There is no unemployment, because the numbers are equal', 'It is mainly seasonal, so it will soon disappear'],
         'There is work for everyone in total, so a lack of aggregate demand is not the main problem. People may lack the skills, live in the wrong place or not know about the jobs. Training, housing and better information would help more than higher demand, which would mostly raise the number of vacancies and wages.')
    T.num(OB, (1690, 'links pay, productivity and an inflation target'), 'Spec 4.2.3.3 (pay growth, twist)',
          'Output per worker in a country grows by 1.5% a year. Firms\' profit margins do not change, and wages are their only cost.\n\nWhich rate of growth of money wages is roughly in line with inflation of 2%?',
          '3.5', ['0.5', '1.5', '2.0', '5.0', '3.0'], R1,
          'If wages grow by 1.5%, the wage cost of each unit does not change, because each worker makes 1.5% more. For prices to rise by 2%, unit labour cost may rise by 2%: so wages can grow by about 1.5 + 2 = 3.5%. Then real wages rise by 1.5%, as fast as productivity, without extra inflation.')
    T.mc(OB, (1670, 'a trade policy judged against more than one objective'), 'Spec 4.2.3.4 (conflicts, twist)',
         'A government puts high tariffs on imports in order to save jobs in manufacturing. Which other macroeconomic objective is most directly put at risk?',
         'Low inflation', ['A smaller budget deficit', 'A smaller deficit on trade in goods', 'Lower regional unemployment', 'A higher level of exports'],
         'Tariffs raise the price of imported goods and materials, and firms at home that face less competition can charge more. This is a cost-push effect on the price level. Tariffs bring in some revenue, and imports fall at first. Exports are not an objective in themselves, but they may suffer too if other countries answer with tariffs of their own.')
    T.one(PH, (1930, 'asks whether the trade-off still exists; needs the short-run and long-run curves and evidence from different decades'), 'AQA style, spec 4.2.3.4', 25,
          """In 1975 inflation in the UK was above 20% while unemployment was rising. In 2019 only 3.8% of workers were unemployed, the lowest rate since the 1970s, and yet inflation was below its target of 2%. In 2022 inflation went above 11% although unemployment had hardly changed. Economists still use the Phillips curve. Some of them now think that it tells a government very little.""",
          'Assess the view that a government must accept higher inflation if it wants lower unemployment.',
          ['Short-run Phillips curve: higher AD lowers unemployment and raises inflation, as firms compete for workers (diagram)',
           'For the view: when an economy is near capacity, extra demand mainly raises wages and prices (AD/AS diagram)',
           'History: a rise in demand in the early 1970s and in 1988 brought lower unemployment and then higher inflation',
           'Against: in the long run the curve is vertical at the natural rate: people come to expect inflation, so unemployment returns to where it was and only inflation is higher',
           'So accepting inflation buys lower unemployment only for a time',
           'With spare capacity (a large negative output gap) demand can rise without much inflation: Keynesian AS curve',
           'In 2019 low unemployment came with low inflation: weak unions, competition from abroad, flexible contracts, and trust in the 2% target',
           'Supply shocks shift the curve: in 1975 and 2022 dearer oil or gas raised inflation without lower unemployment',
           'Supply-side policies lower the natural rate: training, childcare and better matching reduce unemployment without inflation, or even with less',
           'Unemployment that is structural or frictional does not respond much to demand',
           'Government failure: politicians before an election may choose a boom and leave the inflation to the next government; one reason for an independent central bank',
           'Evaluation: the trade-off is real in the short run near full capacity, but it is not stable and not permanent; "must" is too strong',
           'Examples: the UK in 1975, 1988, 2019 and 2022; the United States in 2019, with unemployment of about 3.5% and low inflation; Germany, whose apprenticeships keep youth unemployment low',
           'An overall assessment of whether lower unemployment must mean higher inflation'],
          real='UK figures from ONS series: inflation peaked at 11.1% in October 2022 (CPI); the unemployment rate was 3.8% in 2019; retail price inflation was about 24% in 1975. The other examples are from general knowledge.')

def growth(T):
    CG, CY, OG, SU, SH = 'Causes of economic growth', 'The economic cycle', 'Output gaps', 'Costs, benefits and sustainability', 'Shocks and instability'
    T.num(CG, (1860, 'compound growth of two paths, then their ratio'), 'AQA 2023 P3 MCQ 11 (growth, twist)',
          'Two countries have the same real GDP per head today. In one it will grow by 2% a year and in the other by 1% a year.\n\nBy how much will GDP per head be higher in the first country after 35 years?',
          41, [1, 35, 58, 100, 70], lambda v: fmt(v, 0) + '%',
          '1.02³⁵ = 2.00 and 1.01³⁵ = 1.42, and 2.00 ÷ 1.42 = 1.41, so it will be 41% higher. Subtracting one from the other gives a gap measured against today\'s income and not against that of the slower country. One percentage point sounds small, but over a working life it decides how rich a country is.')
    T.num(CY, (1730, 'adds up the output lost in a recession and the recovery, measured against a rising trend'), 'Spec 4.2.3.1 (lost output, twist)',
          'A country\'s potential output is £1 000 billion this year and grows by 2% a year. Its actual output is £980 billion this year, £1 000 billion next year and equal to potential in the third year.\n\nHow much output is lost in all, compared with potential?',
          40, [20, 0, '60.4', 30, 50], BN,
          'This year the loss is 1 000 − 980 = £20 billion. Next year potential is £1 020 billion and actual output £1 000 billion, so another £20 billion is lost. In the third year there is none: £40 billion in all. Output next year is as high as potential was this year, but potential has moved on.')
    T.mc(CG, (1770, 'capital per worker: total capital grows but not fast enough'), 'Spec 4.2.3.1 (capital per worker, twist)',
         'Over ten years a country\'s stock of machines and buildings grows by 6% and its number of workers by 8%. Technology and skills do not change. What is most likely to happen?',
         'Total output rises but output per worker falls', ['Total output and output per worker both rise', 'Total output falls but output per worker rises', 'Total output and output per worker both fall', 'Neither total output nor output per worker changes'],
         'There are more machines and more workers, so the economy can make more: LRAS shifts to the right. But each worker has less capital to work with: 1.06 ÷ 1.08 = 0.98. So labour productivity is likely to fall, and with it output per head. A growing workforce raises living standards only if investment keeps up.')
    T.mc(OG, (1820, 'the gap changes because the estimate of capacity changes, not output'), 'Spec 4.2.3.1 (output gap, twist)',
         'Economists thought that a country had a negative output gap of 3%. They now think that its productive capacity is lower than they had believed, and that the gap is only 1%. Actual output has not changed. What follows for policy?',
         'There is less room to raise aggregate demand without inflation', ['There is more room to raise aggregate demand without inflation', 'Cyclical unemployment is higher than had been thought', 'The economy has grown by 2%', 'More of the budget deficit is cyclical than had been thought'],
         'The gap became smaller because potential output was revised down and not because output rose. Less of the unemployment is due to weak demand, and more of it is structural. The same goes for the budget deficit. A government that relied on the old figure might push demand beyond capacity. Output gaps can only be estimated.')
    T.mc(CY, (1660, 'signs that come before a turning point'), 'AQA 2022 P3 MCQ 22 (cycle, twist)',
         'A country\'s real GDP is still growing by 2% a year. Which set of news is the strongest warning that a recession may be near?',
         'Fewer new orders, falling business confidence and unsold stocks', ['Low unemployment, high tax revenue and rising wages', 'More new firms, higher share prices and more orders', 'Rising imports, full factories and long delivery times', 'Rising house prices, more lending and more overtime'],
         'GDP is published late and shows what has already happened. Orders and confidence show what firms will do next, and unsold stocks mean that output is already greater than sales. Low unemployment and high tax revenue are often found at the very end of a boom, so they are no protection against a recession.')
    T.mc(SH, (1760, 'a bubble with a lasting supply-side effect'), 'Spec 4.2.3.1 (bubbles, twist)',
         'Around the year 2000 investors spent huge sums on cables for the internet. Many of the companies failed when the bubble burst, but the cables stayed in the ground and were later used by others at low cost. What does this show?',
         'A bubble that ends in losses can still leave useful capital behind', ['A bubble always raises long-run growth', 'A bubble cannot affect the real economy', 'Investors in a bubble usually make a profit', 'Investment that makes a loss adds nothing to aggregate demand'],
         'The spending raised aggregate demand while it lasted, and its end lowered it. But the cables were real capital, so long-run aggregate supply was higher afterwards. This is not true of every bubble: when only the prices of existing houses or shares go up, nothing new is left. The loss of the investors and the gain of society are different things.')
    T.num(SU, (1840, 'growth of GDP, population and emissions per pound combined'), 'Spec 4.2.3.1 (emissions, twist)',
          'In ten years a country\'s population grows by 5% and its real GDP per head by 20%. The emissions produced for each pound of GDP fall by 30%.\n\nWhat is the change in the country\'s total emissions?',
          '-11.8', ['-5.0', '-16.0', '-10.0', '-30.0', '26.0'], PC1,
          'GDP: 1.05 × 1.20 = 1.26. Emissions: 1.26 × 0.70 = 0.882 of the old level, a fall of 11.8%. Adding the three percentages gives a wrong result, because they apply one after the other. The country has separated growth from emissions in part: output is up by a quarter and emissions are down, but by far less than 30%.')
    T.one(CG, (1920, 'a live topic AQA has not set as an essay; GDP against GDP per head is the test of a good answer'), 'AQA style, spec 4.2.3.1', 25,
          """In the year to June 2026 about 77,000 more people came to live in the UK than left it. Leaving out the pandemic, that was the smallest number since 1997. Three years before, net migration had been more than 900,000. The government wants fewer people to come. Hospitals, care homes and builders say that they cannot find enough staff, and the population of working age will soon hardly grow without migration. Some voters answer that real GDP per head rose very little when migration was at its highest.""",
          'Assess the view that high immigration is the best way for a country to increase its economic growth.',
          ['Meaning: growth of real GDP or of real GDP per head? Long-run growth is a rise in LRAS (diagram)',
           'More workers raise the quantity of labour: LRAS shifts right, and total GDP rises',
           'Migrants spend: consumption and demand for housing raise AD as well',
           'They may fill gaps: care, health, building; this lets others work and firms expand',
           'Most are of working age: they pay taxes and ease the burden of an ageing population, though they grow old too',
           'Skilled migrants may raise productivity and start firms, so GDP per head may rise',
           'Against: if output and population grow at the same rate, living standards do not change; UK GDP per head rose little in the years of high migration',
           'Capital per worker falls unless investment keeps up; housing, schools and roads are under pressure in the short run',
           'Some firms may use cheap labour and put off training and new machines',
           'Effects on wages are small on average, but may be negative for some low-paid workers and positive for others',
           'Loss of skilled people for the countries that they leave, against the money that they send home',
           'Alternatives: investment, education, research, planning reform, more people at home in work: they raise GDP per head more directly, but they take longer',
           'Government failure: rules cannot predict which skills will be needed; numbers change for political reasons',
           'Evaluation: migration can raise total GDP quickly; for living standards the skills of migrants and the investment that goes with them matter more than the number. It adds to productivity growth but does not replace it',
           'Examples: the UK, 2021 to 2026; Germany, where migrants filled many jobs after 2010; Canada, which cut its targets in 2024 because of housing; Japan, with little migration and a shrinking workforce but GDP per worker that has gone on rising',
           'An overall assessment of whether high immigration is the best way'],
          real='Checked 25 Dec 2026: ONS, 26 November 2026: net migration of 77,000 in the year to June 2026, the lowest since 1997 apart from the pandemic (ITV News). The peak of more than 900,000 was in 2023. The other examples are from general knowledge.')

def finance(T):
    MM, BS, BK, MP, RE = 'Money and financial markets', 'Bonds and shares', 'Commercial and investment banks', 'Monetary policy', 'Regulation and financial stability'
    T.num(BS, (1800, 'a bond that is repaid: price plus interest, not a bond without a maturity date'), 'AQA 2022 P3 MCQ 25 (bonds, twist)',
          'A government bond will be repaid in exactly one year. On that day it pays £100 and a last £5 of interest. New bonds of the same kind now offer a return of 4% a year.\n\nTo the nearest penny, what is the bond worth today?',
          '100.96', ['101.00', '105.00', '125.00', '96.15', '99.04'], P2,
          'In a year the owner gets £105. A buyer wants 4%, so the price times 1.04 must equal 105: 105 ÷ 1.04 = £100.96. The rule of dividing the interest by the yield works only for a bond that is never repaid. The nearer the date of repayment, the closer the price stays to £100 when interest rates change.')
    T.num(BS, (1720, 'price and dividend both change; the yield has to be found again'), 'Spec 4.2.4.1 (dividend yield, twist)',
          'A share costs £8.00 and pays a dividend of 24p a year. After bad news the company halves its dividend and the share price falls to £6.00.\n\nWhat is the yearly dividend as a percentage of the new share price?',
          '2.0', ['1.5', '3.0', '4.0', '12.0', '2.5'], R1,
          'The new dividend is 12p, and 0.12 ÷ 6.00 = 2.0%. Before the news it was 0.24 ÷ 8.00 = 3.0%. The price fell by less than the dividend, by 25% and not by 50%, so buyers may expect the dividend to recover. Unlike the interest on a bond, a dividend can be cut without breaking a promise.')
    T.mc(BK, (1790, 'liquidity is about speed of sale, not about certainty of price'), 'Spec 4.2.4.2 (liquidity, twist)',
         'Government bonds are counted among a bank\'s liquid assets, although their price can fall. Why?',
         'They can be sold quickly for cash, even if at a loss', ['Their price is guaranteed by the government', 'They are repaid whenever the bank asks', 'They bring a higher return than loans to firms', 'They are a liability of the bank that holds them'],
         'An asset is liquid if it can be turned into cash fast and easily. There is always a buyer for government bonds, so they pass this test. The government promises to repay them on a fixed date, but not to keep the price steady before then. If interest rates have risen, a bank that has to sell early makes a loss. So liquid does not mean free of risk.')
    T.num(MM, (1750, 'real return after tax: three steps in the right order'), 'Spec 4.2.4.3 (real interest rate, twist)',
          'A savings account pays 4.0% interest a year. The saver pays tax of 20% on the interest. Inflation is 3.5%.\n\nWhat is the approximate real return after tax?',
          '-0.3', ['0.5', '0.4', '0.3', '-0.5', '-2.7'], PC1,
          'After tax 80% of the interest is left: 0.8 × 4.0 = 3.2%. Taking off inflation, 3.2 − 3.5 = −0.3%. The tax is charged on the money interest and not on the real gain, so with inflation it can take more than the whole of the real return. A saver can become poorer in an account whose balance goes up.')
    T.mc(MP, (1690, 'distribution effects of quantitative easing'), 'Spec 4.2.4.3 (QE, twist)',
         'A central bank buys a large amount of government bonds with new money. Who is most likely to gain directly?',
         'People who already own bonds, shares and houses', ['People who keep their savings in cash', 'People who rent and have no savings', 'People who are about to buy their first home', 'Banks that charge a fixed rate for loans they have already made'],
         'The purchases raise the price of bonds. Those who sold them buy other assets, so the prices of shares and houses tend to go up as well. Their owners become richer. People without assets gain only later, if higher spending brings more jobs and higher pay. This is why some critics say that the policy makes wealth more unequal.')
    T.num(RE, (1880, 'a promise to savers changes who bears the loss: works through one case without any ratio'), 'Spec 4.2.4.4 (moral hazard, twist)',
          'A bank\'s owners have put in £10 million, and savers £90 million that the state has promised to repay. The managers can make a safe loan of £100 million, which brings a certain profit of £3 million. Or they can make a risky one: with a chance of 50% it brings £30 million, and with a chance of 50% it loses £50 million.\n\nThe owners can lose no more than they put in. What is the average result of the risky loan for them?',
          10, [-10, 3, 15, 20, -20], lambda v: 'A %s of £%d million' % ('gain' if v > 0 else 'loss', abs(v)),
          'Good result: +30. Bad result: the bank loses 50, but the owners lose only their 10, and the state has to pay the other 40. On average: 0.5 × 30 − 0.5 × 10 = £10 million, more than the safe £3 million. For society the average is 0.5 × 30 − 0.5 × 50 = a loss of £10 million. This is moral hazard: those who choose the risk do not bear all of it.')
    T.num(MP, (1740, 'aggregate effect of a rate rise when only some loans are affected'), 'Spec 4.2.4.3 (transmission, twist)',
          'In a country 9 million households have a mortgage of £140 000 on average. One in six has a variable rate, and the others have fixed rates that do not end this year. Bank Rate goes up by 2 percentage points, and variable rates rise by the same amount.\n\nHow much more interest do these households pay in the next twelve months, in total?',
          '4.2', ['25.2', '21.0', '2.1', '42.0', '12.6'], BN,
          'Only 9 ÷ 6 = 1.5 million households are affected at once: 1.5 million × £140 000 × 0.02 = £4.2 billion. If all the loans had variable rates, it would be six times as much. The rest of the effect comes when fixed deals end. This is one reason why a change in Bank Rate takes up to two years to have its full effect.')

def fiscal(T):
    TX, PR, BD, CS, EF = 'Taxes and government spending', 'Progressive, proportional and regressive taxes', 'Budget balance and national debt', 'Cyclical and structural deficits', 'Effects of fiscal policy'
    T.num(PR, (1920, 'a tax-free allowance that is withdrawn: the hidden marginal rate'), 'AQA 2022 P3 MCQ 17 (tax rates, twist)',
          'In England income above £50 270 is taxed at 40%. For every £2 that a person earns above £100 000, the amount of income that is free of tax is cut by £1.\n\nHow much more income tax does a person pay if their earnings rise from £100 000 to £101 000?',
          600, [400, 500, 200, 800, 900], P0,
          'The extra £1 000 is taxed at 40%: £400. The tax-free amount is also cut by £500, so £500 of other income is now taxed at 40%: £200. In total £600, a marginal rate of 60%. This is higher than the 45% paid by people with the highest incomes. A tax system can be progressive on average and still have odd marginal rates that weaken incentives.')
    T.num(EF, (1930, 'a cut in spending also cuts tax revenue; the multiplier enters twice'), 'Spec 4.2.5.1 (cuts and deficit, twist)',
          'A government cuts its spending by £10 billion. National income then falls by £15 billion. Taxes are 40% of national income, and spending on benefits does not change.\n\nBy how much does the budget deficit fall?',
          4, [10, 6, 16, 5, '8.5'], BN,
          'Tax revenue falls by 0.4 × 15 = £6 billion, so the deficit falls by only 10 − 6 = £4 billion. If the multiplier were larger, a cut in spending might not reduce the deficit at all. This is most likely in a recession. When the economy is at full capacity, private spending can take the place of public spending, and the cut works better.')
    T.num(BD, (1770, 'the cost of a higher interest rate depends on how much debt is renewed each year'), 'Spec 4.2.5.1 (debt interest, twist)',
          'A government has a debt of £2 900 billion. Each year a tenth of it has to be repaid with new loans. The old loans cost 2% a year and the new ones cost 5%.\n\nBy how much is the yearly interest bill higher after one year of this, if the total debt does not change?',
          '8.7', ['14.5', '87.0', '29.0', '58.0', '4.9'], BN,
          'Only £290 billion is renewed in the year, and on this the rate is 3 percentage points higher: 290 × 0.03 = £8.7 billion. The remaining loans still cost 2%. But the bill grows by the same amount each year until all the old loans have gone: after ten years it would be £87 billion higher. So a rise in interest rates reaches the budget slowly but lasts.')
    T.num(TX, (1780, 'frozen threshold: tax grows faster than pay'), 'Spec 4.2.5.1 (frozen threshold, twist)',
          'The first £12 000 of income is free of tax, and the rest is taxed at 20%. A worker\'s pay rises by 5%, from £30 000 to £31 500, but the tax-free amount stays the same.\n\nBy what percentage does the worker\'s tax bill rise?',
          '8.3', ['5.0', '1.0', '20.0', '4.8', '12.5'], R1,
          'Tax was 20% of 18 000 = £3 600 and becomes 20% of 19 500 = £3 900: a rise of 300 ÷ 3 600 = 8.3%. If prices have also gone up by 5%, the worker is worse off, although pay has kept up with prices. This is called fiscal drag. It lets a government raise more tax without changing any rate.')
    T.num(TX, (1790, 'a rise in cash spending is turned into a real rise for each person'), 'Spec 4.2.5.1 (real spending, twist)',
          'A government raises its spending on health by 3.0% in a year. Prices rise by 2.5% and the population grows by 1.0%.\n\nTo one decimal place, what is the change in real spending per person?',
          '-0.5', ['0.5', '1.5', '-1.0', '3.0', '6.5'], PC1,
          '1.030 ÷ (1.025 × 1.010) = 1.030 ÷ 1.03525 = 0.995, a fall of 0.5%. Ministers can say that spending has never been higher, and it is true in pounds. What patients notice is what the money buys for each of them. With an ageing population even a steady real sum per person may not be enough.')
    T.num(BD, (1750, 'separates borrowing for investment from borrowing for daily spending'), 'Spec 4.2.5.1 (current budget, twist)',
          'In a year a government receives £1 200 billion in taxes. It spends £1 185 billion on wages, benefits, interest and other current items and £75 billion on new roads, hospitals and other capital.\n\nHow much of its borrowing is needed to pay for current spending?',
          0, [60, 15, 75, 45, 135], lambda v: 'None of it' if v == 0 else BN(v),
          'Tax revenue is £15 billion more than current spending, so there is a surplus on the current budget. The government borrows 1 185 + 75 − 1 200 = £60 billion, all of it for investment. Many economists think that borrowing for investment is easier to justify, because it may raise future output and tax revenue, and because those who use the roads later help to pay for them.')
    T.mc(CS, (1810, 'an apparent improvement in the budget that is not a change of policy'), 'Spec 4.2.5.1 (structural deficit, twist)',
         'A country\'s budget deficit falls from 4% to 2% of GDP in a year of boom. The government has cut some tax rates during the year. What has most likely happened to the two parts of the deficit?',
         'The cyclical part fell and the structural part rose', ['The cyclical part rose and the structural part fell', 'Both parts fell', 'Both parts rose', 'The structural part fell and the cyclical part did not change'],
         'In a boom tax revenue rises and spending on benefits falls by themselves, which reduces the cyclical part. The tax cuts will still be there when the boom is over, so the structural part is larger. The deficit looks better, but the government\'s finances have become weaker. The next recession will show it.')
    T.mc(TX, (1660, 'a tax base that shrinks as technology changes'), 'Spec 4.2.5.1 (fuel duty, twist)',
         'Fuel duty is charged on petrol and diesel, and more drivers now buy electric cars. What problem does this bring for the government?',
         'Revenue falls although people drive as much as before', ['The external cost of congestion disappears', 'Fuel duty becomes a direct tax', 'Drivers of petrol cars pay no more tax', 'The demand for roads falls'],
         'Electric cars use the same roads and cause the same queues, but no fuel duty is paid on what drives them. The money has to come from somewhere else, or spending has to fall. In the UK a charge for each mile driven by electric cars has been announced from 2028. A good tax needs a base that does not disappear.')
    T.one(TX, (1890, 'a classic comparison that the bank did not have; both equity and efficiency are needed, and the choice of tax within each group'), 'AQA style, spec 4.2.5.1', 25,
          """In 2026–27 the UK government expects to raise about £580 billion from income tax and national insurance and £186 billion from value added tax (VAT). Some countries rely much more on taxes on spending. In Denmark VAT is 25% and is charged on almost everything, food included. Supporters of such taxes say that people should be taxed on what they take out of the economy and not on what they put in. Others reply that a pensioner pays the same VAT on a new coat as a millionaire.""",
          'Evaluate the view that governments should rely more on indirect taxes and less on direct taxes.',
          ['Direct taxes: on income, wealth and profit; indirect taxes: on spending',
           'For: lower income tax raises the reward for work, saving and risk: LRAS may shift right (diagram)',
           'Indirect taxes can correct negative externalities: fuel, tobacco, alcohol (diagram)',
           'They are harder to avoid, and are also paid by tourists and by people who hide their income',
           'People can choose what to buy, and saving is not taxed',
           'Against: most are regressive, because poorer households spend a larger share of their income; inequality rises',
           'Higher VAT raises the price level at once, and may lead to higher wage claims: cost-push inflation',
           'Revenue from some of them falls if demand is elastic or if habits change, as with tobacco',
           'Incentives: the evidence that lower income tax makes people work much more is mixed; a tax on spending also lowers what an hour of work can buy',
           'Direct taxes are better automatic stabilisers, since they fall sharply in a recession',
           'It can be made fairer: zero rates for food, or higher benefits paid for by the tax',
           'Government failure: many different rates of VAT mean lobbying and disputes about what counts as a cake or a biscuit',
           'Evaluation: the mix matters more than the total: taxes on harmful goods have a good case; replacing income tax by VAT in general gives small gains in efficiency at a clear cost in equality, unless the poor are compensated',
           'Examples: Denmark, with high VAT, high income tax and generous benefits; the UK, where VAT rose from 17.5% to 20% in 2011; the soft drinks levy (2018); New Zealand, which charges a single rate on almost everything',
           'An overall assessment of whether governments should rely more on indirect taxes'],
          real='Checked 25 Dec 2026: OBR, brief guide to the public finances: £580 billion from income tax and national insurance together and £186 billion from VAT, forecast for 2026–27. The other examples are from general knowledge.')

def supply(T):
    PO, FR, IV, UN, EF = 'Policies and improvements', 'Free-market policies', 'Interventionist policies', 'Unemployment and incentives to work', 'Effects on the economy'
    T.num(IV, (1810, 'the gross cost of a policy less the tax it brings back'), 'Spec 4.2.5.2 (childcare, twist)',
          'Free childcare costs a government £4.0 billion a year. It lets 120 000 more parents work. On average each of them produces £38 000 a year, and 35% of this goes to the government in taxes and lower benefits.\n\nWhat is the net cost of the policy to the government in a year?',
          '2.4', ['4.0', '1.6', '-0.6', '0.6', '5.6'], BN,
          'Extra output: 120 000 × 38 000 = £4.56 billion. The government gets 35% of it back: £1.6 billion. The net cost is 4.0 − 1.6 = £2.4 billion. The economy produces £4.56 billion more, so the policy may still be worth while for society although it does not pay for itself. Those are two different questions.')
    T.num(IV, (1830, 'the smallest grant that changes the firm\'s decision when trained workers may leave'), 'Spec 4.2.5.2 (training, twist)',
          'Training a worker costs a firm £7 500. The worker will then bring in £10 000 of extra profit if they stay, and nothing for this firm if they leave. The firm thinks that 40% of trained workers leave.\n\nWhat is the smallest grant for each worker that would make the training worth while for the firm on average?',
          1500, [2500, 3500, 7500, 3000, 1000], P0,
          'On average the firm expects 60% of £10 000 = £6 000, which is £1 500 less than the cost. Workers who leave take their skills to other firms, so society gains the whole £10 000 each time. This is a positive externality of training: without help firms provide too little of it, even though it is worth more than it costs.')
    T.num(EF, (1820, 'time lag before the gain starts: years of building plus years of gain'), 'Spec 4.2.5.2 (infrastructure, twist)',
          'A new railway costs £12 billion and takes five years to build. From the sixth year on, it raises the output of an economy with a GDP of £2 400 billion by 0.1% a year above what it would have been. Ignore growth and interest.\n\nHow many years after the start of the work has the extra output added up to the cost?',
          10, [5, 6, 50, 15, 12], lambda v: '%d years' % v,
          'The gain is 0.1% of 2 400 = £2.4 billion a year, so 12 ÷ 2.4 = 5 years of use are needed, after 5 years of building: 10 years. The gain is the same higher level of output each year and not a higher rate of growth. Two elections will have passed by then, which is one reason why governments put off such projects.')
    T.mc(EF, (1910, 'output and average productivity move in opposite directions; needs a weighted average'), 'Spec 4.2.5.2 (productivity, twist)',
         'In a country 30 million workers produce £50 000 each a year on average. A reform brings another million people into work, who produce £20 000 each. What happens?',
         'Total output rises by 1.3%, and output per worker falls by 1.9%', ['Total output rises by 3.3%, and output per worker does not change', 'Total output rises by 1.3%, and output per worker rises by 1.3%', 'Total output falls by 1.9%, and output per worker rises by 1.3%', 'Total output rises by 3.3%, and output per worker falls by 1.9%'],
         'Output rises from £1 500 billion to £1 520 billion: +1.3%. Output per worker is £1 520 billion ÷ 31 million = about £49 000: −1.9%. Nobody has become less productive. The average falls because the new workers start below it. So lower average productivity need not mean that a supply-side policy has failed.')
    T.mc(FR, (1690, 'trade policy seen as a supply-side policy'), 'Spec 4.2.5.2 (free market, twist)',
         'A government ends its tariff on imported steel. Why might an economist call this a free-market supply-side policy?',
         'It lowers costs for firms that use steel and adds to competition', ['It protects workers in steel making', 'It raises the government\'s revenue from tariffs', 'It raises government spending on industry', 'It increases aggregate demand for steel made at home'],
         'Cheaper steel lowers the costs of makers of cars, ships and buildings, and steel firms at home have to become more efficient or close. The state does less, so it is a free-market policy. The gains are spread over many firms, while the losses fall on a few steel towns, which is why such a policy is hard to carry out.')
    T.mc(IV, (1660, 'the time that different supply-side policies need'), 'Spec 4.2.5.2 (time lags)',
         'Hospitals in a country have thousands of vacancies for nurses. Which policy is likely to raise the supply of nurses most quickly?',
         'Making it easier for trained nurses from abroad to get a visa', ['Building new colleges for nurses', 'Extending the training of nurses by a year', 'Improving science teaching in primary schools', 'Offering grants to students who begin a degree in nursing', 'Reducing the rate of corporation tax'],
         'Someone who is already trained can start within months. A degree takes three years, a new college longer, and better primary schools need fifteen years or more. The quick policy has a cost as well: it does not add to skills at home, and it may leave poorer countries short of nurses. Many governments use one policy for now and another for later.')
    T.mc(FR, (1780, 'a reform with effects of opposite sign on employment and productivity'), 'Spec 4.2.5.2 (flexible contracts, twist)',
         'A country makes it much easier for firms to hire workers for only a few weeks. Unemployment falls, but output per hour grows more slowly than before. What best explains both?',
         'Hiring is less risky for firms, but they train short-term staff less', ['Firms hire fewer workers but buy more machines', 'Workers on short contracts are paid more and so work less', 'Aggregate demand falls, so firms need fewer hours', 'Trade unions become stronger and demand more training'],
         'If a worker can leave or be sent away after a few weeks, a firm takes less of a risk by hiring, so more people find work. For the same reason it has little cause to pay for training that would bear fruit years later. So a policy can improve one part of the supply side and weaken another. Its effect on LRAS has to be judged in total.')
    T.one(UN, (1880, 'inactivity and not unemployment: students must see that lower benefits alone do not deal with illness or care'), 'AQA style, spec 4.2.5.2', 25,
          """In the autumn of 2026 about 2.7 million people of working age in the UK were neither in work nor looking for it because of long-term illness. They are not counted as unemployed. Others are students, look after children or relatives, or have retired early. Employers complain about vacancies that they cannot fill, and the government pays more in benefits and receives less in tax than it could.""",
          'Evaluate the view that cutting benefits is the best way to bring people who are economically inactive back into work.',
          ['Economically inactive: neither working nor looking for work, so not in the labour force and not in the unemployment rate',
           'If they returned: larger labour force, LRAS shifts right (diagram), more output, more tax revenue and a smaller deficit',
           'For: lower benefits widen the gap between income in and out of work, so the reward for work rises; it saves money at once',
           'Some studies find that tighter rules on benefits raise the number who look for work',
           'Against: many cannot work because of illness: a lower benefit does not cure them, and poverty may make their health worse',
           'Carers and parents need childcare or care for relatives; students are investing in human capital',
           'So the best policy depends on the reason why people are inactive',
           'Alternatives, health: shorter waiting lists, treatment for mental health and back pain, help from employers to come back in steps',
           'Alternatives, incentives: benefits that fall slowly as earnings rise; the right to try a job without losing the benefit',
           'Alternatives, demand for labour: jobs must exist where people live; grants for employers; part-time and home work',
           'Opportunity cost: these cost money first and save it later, and a budget deficit makes that hard',
           'Equity: cuts fall on some of the poorest; a value judgement about what society owes to the ill',
           'Government failure: tests of who is fit for work make mistakes, and rules that take the benefit away after a failed attempt discourage people from trying',
           'Evaluation: cuts may move some people who could work, but for the largest group health is the cause; treatment together with a safe way to try work is likely to do more',
           'Examples: UK reforms of disability benefits, some of them given up after protests in 2025; Denmark, with generous benefits but strict duties and much training; the Netherlands, where employers pay for two years of sick leave and so have a reason to help people return',
           'An overall assessment of whether cutting benefits is the best way'],
          real='Checked 25 Dec 2026: ONS Labour Force Survey, August to October 2026: 2.70 million people aged 16 to 64 inactive because of long-term sickness, slightly fewer than a year before. The other examples are from general knowledge.')

def world(T):
    GL, TR, BP, ER, DV = 'Globalisation', 'Trade and protectionism', 'The balance of payments', 'Exchange rate systems', 'Economic growth and development'
    T.mc(TR, (1950, 'turns comparative advantage into money costs: the wage that lets both countries sell'), 'AQA 2023 P3 MCQ 22 (twist)',
         'In one hour a worker in Country A makes 6 shirts or 3 lamps. In Country B a worker makes 2 shirts or 2 lamps. Labour is the only cost, there are no transport costs, and the wage in B is £8 an hour.\n\nAt which hourly wage in A will A sell shirts to B and B sell lamps to A?',
         '£18', ['£8', '£10', '£26', '£30'],
         'In B a shirt costs 8 ÷ 2 = £4 and a lamp also £4. A sells shirts if its wage divided by 6 is less than £4, so the wage must be below £24. B sells lamps if A\'s wage divided by 3 is more than £4, so it must be above £12. Only £18 lies between the two. A is better at both goods, and its higher wage is what allows B to compete.')
    T.num(ER, (1820, 'the return on a foreign asset combines interest with the change in the currency'), 'Spec 4.2.6.4 (return in dollars, twist)',
          'An American buys a British bond that pays 5.0% interest and is repaid in a year. During the year the pound falls by 3.0% against the dollar.\n\nWhat is the American\'s return in dollars?',
          '1.9', ['2.0', '8.0', '5.0', '8.2', '-3.0'], PC1,
          'In pounds the investment grows to 1.05 of its size, and each pound is worth 0.97 of its old value in dollars: 1.05 × 0.97 = 1.0185, a return of about 1.9%. If American bonds pay 4%, the British one was the worse choice. So higher interest rates attract money from abroad only if investors do not expect the currency to fall.')
    T.num(ER, (1730, 'a weighted average of changes against several currencies'), 'Spec 4.2.6.4 (effective rate, twist)',
          'A country does 50% of its trade with the euro area, 30% with the USA and 20% with others. In a year its currency rises by 4% against the euro and falls by 5% against the dollar. It does not change against the others.\n\nWeighted by trade, what is the average change in its currency?',
          '0.5', ['-0.3', '-1.0', '3.5', '-0.5', '1.0'], PC1,
          '0.5 × 4 + 0.3 × (−5) + 0.2 × 0 = 2.0 − 1.5 = +0.5%. The fall against the dollar makes headlines, but most of the trade is in euros, so on average the country\'s goods have become slightly dearer abroad. To judge competitiveness one should look at the average and not at a single rate.')
    T.mc(TR, (1910, 'the exchange rate undoes part of a tariff: two policies and a market in one chain'), 'Spec 4.2.6.2 (tariff, twist)',
         'A large country puts a tariff of 10% on all imports. Its currency then rises by about 10%. What is the most likely result?',
         'Imports cost about the same as before, and exports become dearer abroad', ['Imports become about 20% dearer, and exports do not change', 'Imports become about 20% dearer, and exports become cheaper abroad', 'Imports cost about the same as before, and exports become cheaper abroad', 'Imports and exports both become about 10% cheaper for foreigners'],
         'If a country buys less from abroad, it sells less of its own currency, so the currency may rise. This makes imports about 10% cheaper before the tariff is added, and the two effects roughly cancel out. But exporters now have a harder time, although nobody put a tariff on them. So a tariff may do little for the balance of trade as a whole.')
    T.num(DV, (1740, 'debt payments as a share of export income when the price of the export falls'), 'Spec 4.2.6.5 (commodity prices, twist)',
          'A poor country earns $2 000 million a year from selling copper and pays $500 million a year in interest on its foreign debt. The world price of copper falls by 20%, and it sells the same quantity.\n\nWhat share of its export income now goes on interest?',
          '31.25', ['25', '20', '30', '45', '5'], lambda v: fmt(v, 2) + '%' if F(v).denominator != 1 else num(v) + '%',
          'Export income falls to 0.8 × 2 000 = $1 600 million, but the interest stays the same: 500 ÷ 1 600 = 31.25%. Before it was 25%. Less money is left for imported medicine and machines. Countries that depend on one commodity can fall into difficulties without having done anything wrong, which is one argument for a wider range of exports.')
    T.num(BP, (1750, 'uses the fact that the accounts must balance'), 'Spec 4.2.6.3 (balancing accounts, twist)',
          'In a year a country has a deficit of £50 billion on its current account and a surplus of £2 billion on its capital account. There are no errors in the figures.\n\nHow much more must foreigners have invested in or lent to the country than its residents invested in or lent to other countries?',
          48, [50, 52, 2, 100, 0], BN,
          'A country that spends more abroad than it earns there has to pay for the difference. The capital account brings in £2 billion, so 50 − 2 = £48 billion net has to come from sales of assets or from loans, which are recorded in the financial account. That is why a deficit can last as long as others are willing to lend or to buy. Later the interest and profits flow out.')
    T.mc(GL, (1690, 'who gains from a cheap import: thinking beyond the industry that competes with it'), 'Spec 4.2.6.1 (winners and losers, twist)',
         'Cheap imported solar panels force most makers of panels in a country to close. Which group in that country is most likely to gain?',
         'Firms that fit solar panels on roofs', ['Firms that supply glass to the makers of panels', 'Workers with skills that only panel makers need', 'Owners of shares in the panel makers', 'The council of a town that has a panel factory'],
         'Cheaper panels mean that more households want them, so the demand for people who fit them rises: the two are in joint demand. There are often more jobs in fitting panels than in making them. Those who supplied the factories lose with them. Trade creates winners and losers in the same country, and the losers are easier to see.')
    T.num(ER, (1880, 'speculation that doubles each week against limited reserves'), 'Spec 4.2.6.4 (fixed rate, twist)',
          'A central bank has reserves of $60 billion and uses them to keep its currency at a fixed rate. In the first week investors sell enough of the currency to cost it $4 billion. The sales double in every following week.\n\nAt the end of which week will the reserves have gone?',
          4, [3, 5, 8, 15, 6], lambda v: 'Week %d' % v,
          'The bank pays out 4 + 8 + 16 + 32 = $60 billion in four weeks, more than half of it in the last one. When investors see that the reserves are running out, they expect the currency to fall and sell even more. This is why fixed rates often end suddenly, and why governments also raise interest rates to defend them, at a cost to the economy at home.')
    T.one(TR, (1910, 'retaliation as a strategic choice; the bank had only protectionism in general'), 'AQA style, spec 4.2.6.2', 25,
          """In 2018 the United States put tariffs on steel and aluminium from the European Union (EU). The EU answered with tariffs on American goods worth €2.8 billion. It chose products that people would notice, such as Harley-Davidson motorcycles, jeans and bourbon whiskey. Harley-Davidson said that it would move some of its production out of the United States. In 2021 the two sides agreed to suspend most of these tariffs, but new ones followed in 2025. Some economists say that a country which answers a tariff with a tariff only hurts itself a second time.""",
          'Assess the view that a country should always answer tariffs on its exports with tariffs of its own.',
          ['A tariff on imports: higher price, less imported, more made at home, revenue; consumer surplus falls and there is a net loss of welfare (diagram)',
           'So an answer with tariffs harms consumers and firms at home that use the imported goods, in addition to the lost exports',
           'For: it may bring the other side back to the table: a threat works only if it is believed',
           'It raises the political cost abroad when goods from particular regions are chosen',
           'Without an answer the other country may gain from its tariff and go further',
           'It protects jobs at home for a time, and it seems fair to voters: a moral as well as an economic argument',
           'Against: a trade war: each step brings another, world trade and output fall and uncertainty lowers investment',
           'A small country has little power: its tariffs hardly affect a large one, but it pays the whole cost itself',
           'Cost-push inflation: SRAS shifts left, just when exports and AD are falling',
           'Comparative advantage: the gains from trade do not depend on what others do; even free trade on one side only brings cheaper goods',
           'Alternatives: a complaint to the World Trade Organization (slow, and its court of appeal has not worked since 2019); trade agreements with other countries; help for the industries that are hit',
           'Government failure: protected industries fight to keep the tariff long after the quarrel is over',
           'Evaluation: a limited and well-chosen answer by a large market can work, as a means to an end; "always" is wrong for small countries and for goods that a country needs itself',
           'Examples: the EU and the United States (2018 to 2021); the United States and China since 2018, with tariffs on both sides; the 1930s, when tariffs spread after an American law of 1930 and world trade collapsed; the UK in 2025, which chose to negotiate about car tariffs and did not answer',
           'An overall assessment of whether a country should always answer with tariffs of its own'],
          real='Checked 25 Dec 2026: €2.8 billion of American goods, June 2018 (Fortune). The later events and the other examples are from general knowledge.')
