"""Macroeconomic objectives and policy (spec 4.2.1.1 and 4.2.3.2 to 4.2.3.4).

Real shapes: Nov 2021 P3 MCQ 4, 2022 P3 MCQ 10, 2023 P3 MCQ 12 and 16, 2025 P3 MCQ 5, 16 and 29, and the Paper 2 items on the main
objective (2022 Q05 to Q08), causes of inflation and deflation (2019 Q13 and Q14), the natural rate (2024 Q11 and Q12),
conflicts (2023 Q12) and low inflation (2025 Q12). The February mock bank already has the economic inactivity and Turkey inflation
contexts and the essay on inflation against unemployment."""
from topic import *

OB, UN, CI, CQ, PC = ('Objectives and conflicts', 'Types and causes of unemployment', 'Causes of inflation', 'Consequences of inflation and deflation', 'The Phillips curve')
p1 = lambda v: fmt(v, 1) + '%'
s1p = lambda v: fmt(v, 1, True) + '%'
XL, YL = 'Real national output', 'Price level'
def line(a, b, x0, x1): return [(x0, a + b * x0), (x1, a + b * x1)]
def ad(k, lab, **o): return (line(k, -1, max(8, k - 92), min(88, k - 8)), lab)
def sr(k, lab): return (line(k, 1, max(8, 8 - k), min(90, 92 - k)), lab)
def phillips(pts, guides):
    """SRPC1: y = 10 + 1200/x, SRPC2: y = 30 + 1200/x, LRPC at x = 40"""
    return sketch([(curve(lambda x: 10 + 1200 / x, 15, 88), 'SRPC₁'), (curve(lambda x: 30 + 1200 / x, 20, 88), 'SRPC₂'), ([(40, 0), (40, 94)], 'LRPC', -10, -6)],
                  'Unemployment (%)', 'Inflation (%)', 'Phillips curve diagram: two short-run Phillips curves, SRPC2 above SRPC1, and a vertical long-run Phillips curve at the natural rate, with points A, B and C',
                  guides=guides, pts=pts)
y6 = [2020, 2021, 2022, 2023, 2024, 2025]

def register(B):
    T = Topic(B, 'Macroeconomic objectives and policy', 'mo')

    # =============================== OBJECTIVES ===============================
    T.mc(OB, (1690, 'Nov 2021 P3 Q4 twin with the table of evidence'), 'Nov 2021 P3 MCQ 04', 'The table shows an economy in two years.\n\n' + tab(['Year', 'Jobless (%)', 'Inflation (%)', 'Current account (% of GDP)'], ['2024', '6.1', '2.0', '−1.2'], ['2025', '4.4', '2.1', '−3.5']) + '\n\nWhich trade-off between objectives do the data show?', 'Lower unemployment with a larger current account deficit',
         ['Lower inflation with a smaller current account deficit', 'Lower inflation with higher unemployment', 'Lower unemployment with much higher inflation', 'Lower unemployment with slower economic growth'],
         'Unemployment fell by 1.7 percentage points while the current account deficit went from 1.2% to 3.5% of GDP. Higher incomes are spent partly on imports. Inflation hardly changed, and the table says nothing about growth.')
    T.mc(OB, (1570, 'the four main objectives'), 'Spec 4.2.1.1 (MCQ shape)', 'Which one of the following is usually one of the main macroeconomic objectives of a government?', 'A stable price level', ['A high exchange rate', 'A rise in the national debt', 'Equal incomes for everyone', 'No imports from other countries'],
         'The four main objectives are growth, price stability, low unemployment and a stable current account. Governments may also aim to balance the budget and to share income fairly, but no government aims for equal incomes or for no imports.')
    T.mc(OB, (1640, 'why growth may worsen the current account'), 'AQA 2023 P2 Q12 (MCQ shape)', 'Why may fast growth in consumer spending conflict with the objective of a stable current account?', 'Some of the extra spending goes on imports', ['Exports always rise when spending rises', 'Higher spending lowers the price level', 'The government\'s budget balance is part of the current account', 'Unemployment always rises when spending rises'],
         'When incomes rise people buy more from abroad as well as at home. Firms may also sell to home customers what they would have exported. Growth led by exports or by productivity does not cause this conflict.')
    T.mc(OB, (1650, 'growth and environment'), 'AQA 2023 P2 Q14 (MCQ shape)', 'Which pair of objectives is most likely to conflict when a government lowers fuel taxes to raise consumer spending?', 'Faster growth and protecting the environment', ['Faster growth and lower unemployment', 'Lower unemployment and higher exports', 'Lower inflation and lower fuel prices', 'Protecting the environment and a balanced budget'],
         'Lower fuel prices leave people with more to spend, but they drive more and burn more fuel. Growth and unemployment usually improve together. The tax cut also makes the budget worse, but environmental aims and a balanced budget would both gain from keeping the tax.')
    T.mc(OB, (1670, 'priorities change with conditions'), 'AQA 2022 P2 Q08 (MCQ shape)', 'In 2020 governments in many countries stopped worrying about their budget deficits. In 2022 their main concern became inflation. What does this show?', 'The priority given to each objective depends on economic conditions', ['Budget deficits do not matter', 'Inflation is always the most important objective', 'Governments can achieve all their objectives at once', 'Objectives are set by international law'],
         'In a deep slump jobs and incomes come first, even at the cost of borrowing. When prices rise at 10% a year, inflation becomes the main problem. Elections and events change priorities as well. This is why the word "always" in an essay title should be questioned.')
    T.mc(OB, (1660, 'policy that eases conflict'), 'AQA 2023 P2 Q12 (MCQ shape)', 'Which policy is most likely to help a government reduce both unemployment and inflation in the long run?', 'Better training for people without skills', ['A large increase in spending on benefits', 'A rise in interest rates', 'A rise in VAT', 'A tariff on food imports'],
         'Training lowers structural unemployment and removes shortages of skills that push up pay. LRAS moves right, so output can rise without extra pressure on prices. Higher interest rates and VAT cut demand or raise prices, and a tariff raises the price of food.')
    T.num(OB, (1680, 'difference of two means: 2022 P2 Q5, in percentage points'), 'AQA 2022 P2 Q05 (MCQ shape)', 'Unemployment in Country A was 4.2%, 5.1% and 5.4% in three years. In Country B it was 7.8%, 9.0% and 9.6%.\n\nTo one decimal place, what is the difference between the two countries\' mean unemployment rates?', F(39, 10), [F(36, 10), F(42, 10), F(117, 10), F(88, 10), F(18, 10)], lambda v: fmt(v, 1) + ' percentage points',
          'Means: A (4.2 + 5.1 + 5.4) ÷ 3 = 4.9% and B (7.8 + 9.0 + 9.6) ÷ 3 = 8.8%. The difference is 3.9. The difference between two percentages is measured in percentage points. In percentage terms B\'s rate is about 80% higher than A\'s.')
    T.mc(OB, (1700, 'which policy mix fits two problems'), 'AQA 2023 P2 Q12 (MCQ shape)', 'A country has 9% unemployment, inflation of 1% and a large current account deficit. Which combination of policies fits all three problems best?', 'A lower exchange rate and spending on infrastructure', ['A higher exchange rate and lower taxes', 'Higher interest rates and a higher exchange rate', 'Higher interest rates and lower government spending', 'Tariffs on machinery and higher income tax'],
         'With much spare capacity and low inflation there is room to raise demand. A lower exchange rate raises exports and discourages imports, and infrastructure adds jobs now and capacity later. Cutting demand would lower imports but raise unemployment further.')
    T.mc(OB, (1910, 'ranks outcomes using a stated loss rule: a decision tool that no paper sets, but it is the logic behind "main objective" essays'), 'AQA 2022 P2 Q08 (MCQ shape)', 'A government judges its economy by adding the unemployment rate to twice the distance of inflation from 2%. A lower total is better. The table shows the expected results of four policies.\n\n' + tab(['Policy', 'J', 'K', 'L', 'M'], ['Jobless (%)', '4.0', '5.0', '6.5', '8.0'], ['Inflation (%)', '5.0', '3.5', '2.5', '1.0']) + '\n\nWhich policy will it choose?', 'Policy L', ['Policy J', 'Policy K', 'Policy M'],
         'J: 4.0 + 2 × 3.0 = 10.0. K: 5.0 + 2 × 1.5 = 8.0. L: 6.5 + 2 × 0.5 = 7.5. M: 8.0 + 2 × 1.0 = 10.0, because inflation below 2% also counts as a miss. L is the lowest. A government that cared only about jobs would choose J, so the choice depends on the weight given to each objective.')

    # =============================== UNEMPLOYMENT ===============================
    T.mc(UN, (1600, '2025 P3 Q5 twin'), 'AQA 2025 P3 MCQ 05', 'A government closes the website that lists all the vacancies in the country. Which type of unemployment is most likely to rise?', 'Frictional', ['Cyclical', 'Real wage', 'Seasonal', 'Structural'],
         'Frictional unemployment is the time that people spend between jobs. With less information they take longer to find a vacancy. Their skills (structural), the level of demand (cyclical) and the level of pay (real wage) have not changed.')
    T.mc(UN, (1610, 'structural unemployment by example'), 'AQA 2024 P2 Q11 (MCQ shape)', 'Typists lose their jobs because office workers now use software that turns speech into text. They have no other skills that employers want. This is an example of', 'structural unemployment', ['cyclical unemployment', 'frictional unemployment', 'real wage unemployment', 'seasonal unemployment'],
         'The structure of the economy has changed and their skills are no longer needed. A rise in aggregate demand would not bring back typing jobs. Retraining, or time, is needed. It can last for many years and is often concentrated in certain places or age groups.')
    T.mc(UN, (1590, 'cyclical unemployment by cause'), 'AQA 2023 P2 Q07 (MCQ shape)', 'What is the main cause of cyclical unemployment?', 'A lack of aggregate demand', ['A lack of information about jobs', 'A mismatch between skills and vacancies', 'Changes in the weather during the year', 'Wages held above the market level'],
         'When spending falls, firms sell less and need fewer workers, since the demand for labour is derived from the demand for output. It is also called demand-deficient unemployment. It rises in a recession and falls in a recovery.')
    f = sketch([([(10, 14), (88, 92)], 'S'), ([(8, 92), (90, 10)], 'D')], 'Quantity of labour', 'Real wage', 'Labour market: demand and supply cross at W1; at a higher real wage W2 firms want 28 million workers and 68 million people want to work',
               guides=[(48, 52, '48', 'W₁'), (28, 72, '28', 'W₂'), (68, 72, '68', '')])
    T.num(UN, (1720, 'real wage unemployment from a diagram: listed as untested; the excess supply, not the fall in jobs'), 'Spec 4.2.3.2 (MCQ shape)', 'Figure 1 shows the market for labour in a country. The numbers on the horizontal axis are in millions. Trade unions raise the real wage from W₁ to W₂.\n\nHow much real wage unemployment is there at W₂?', 40, [20, 48, 68, 28], lambda v: '%s million' % num(v),
          'At W₂ 68 million people want to work but firms want only 28 million, so 40 million are without work. Employment has fallen by 20 million (from 48 to 28), and another 20 million have joined the labour force because of the higher wage. If the wage could fall back to W₁, the unemployment would disappear.', f)
    T.mc(UN, (1640, 'voluntary or involuntary, listed as untested'), 'Spec 4.2.3.2 (MCQ shape)', 'Which person is involuntarily unemployed?', 'A cook who would work at the going wage but cannot find a job', ['A chef who turned down three jobs at the going wage', 'A student who is not looking for work', 'A waiter who left to travel for six months', 'A woman who has retired early'],
         'Involuntary unemployment means wanting a job at the current wage and not finding one. Someone who refuses jobs at the going wage is voluntarily unemployed. The student, the traveller and the retired person are not in the labour force at all.')
    T.mc(UN, (1670, 'natural rate and its parts: cyclical is excluded (2024 P2 Q11 error)'), 'AQA 2024 P2 Q11 (MCQ shape)', 'Which change would raise the natural rate of unemployment?', 'New technology that makes many workers\' skills out of date', ['A fall in consumer confidence', 'A fall in exports during a world recession', 'A rise in Bank Rate for one year', 'A temporary cut in government spending'],
         'The natural rate is what remains when the labour market is in balance: structural and frictional unemployment. Changes in demand move unemployment away from the natural rate for a time. Examiners in 2024 said that many answers wrongly included cyclical unemployment.')
    T.mc(UN, (1650, 'consequence of long-term unemployment: hysteresis'), 'AQA 2024 P2 Q12 (MCQ shape)', 'Unemployment stays high for years after a recession has ended. Which one of the following best explains this?', 'People out of work for a long time lose skills and confidence', ['Aggregate demand has returned to its old level', 'Employers prefer workers who have had a long rest', 'Interest rates are lower than before the recession', 'The labour force has become smaller'],
         'Cyclical unemployment can turn into structural unemployment. Skills go out of date and employers are wary of long gaps, so the natural rate rises. This effect, hysteresis, is a reason for acting quickly in a recession.')
    T.num(UN, (1680, 'cost of unemployment to the budget: two effects added'), 'AQA 2024 P2 Q12 (MCQ shape)', 'A worker who earned £28 000 a year and paid £5 600 of it in taxes loses their job. They now receive £6 200 a year in benefits and pay no tax.\n\nBy how much does the government\'s yearly budget balance worsen?', 11800, [6200, 5600, 600, 34200, 21800], lambda v: '£' + num(v),
          'The government loses £5 600 in tax and pays out £6 200 in benefits: £11 800 in all. The country also loses the £28 000 of output, or more, that the worker would have produced. Many answers mention only the benefits.')
    T.num(UN, (1930, 'flows into and out of unemployment to a new rate with a changing labour force: a stock and flow problem beyond Nov 2021 P3 Q17'), 'Nov 2021 P3 MCQ 17 (shape)', 'A country has 30.0 million people in work and 2.0 million unemployed. During a year 1.8 million workers lose their jobs, 2.1 million unemployed people find jobs, 0.3 million unemployed people give up looking, and 0.5 million young people leave school and look for work without success.\n\nTo one decimal place, what is the unemployment rate at the end of the year?', F(19) / F(322) * 100, [F(19, 303) * 100, F(19, 320) * 100, F(22, 325) * 100, F(20, 320) * 100, F(14, 317) * 100], p1,
          'Unemployed: 2.0 + 1.8 − 2.1 − 0.3 + 0.5 = 1.9 million. In work: 30.0 − 1.8 + 2.1 = 30.3 million. The labour force is 32.2 million, so the rate is 1.9 ÷ 32.2 × 100 = 5.9%. Dividing by those in work gives 6.3%. The number unemployed looks steady, but millions of people have passed through.')

    # =============================== CAUSES OF INFLATION ===============================
    f = sketch([ad(100, 'AD'), sr(0, 'SRAS₁'), sr(24, 'SRAS₂')], XL, YL, 'AD/AS diagram: SRAS shifts left from SRAS1 to SRAS2 along AD; the price level rises and real output falls', guides=[(50, 50, 'Y₁', 'P₁'), (38, 62, 'Y₂', 'P₂')])
    T.mc(CI, (1600, 'cost-push recognised from a diagram'), 'AQA 2023 P3 MCQ 12 (shape)', 'Figure 1 shows a change in an economy.\n\nWhat type of inflation does it show, and what could cause it?', 'Cost-push inflation, caused by a rise in the price of imported energy', ['Cost-push inflation, caused by a cut in income tax', 'Demand-pull inflation, caused by a rise in exports', 'Demand-pull inflation, caused by a rise in wages', 'Demand-pull inflation, caused by higher consumer confidence'],
         'SRAS has shifted left: at every price level firms are willing to supply less, because their costs have risen. Prices go up and output goes down. Demand-pull inflation comes from a rightward shift in AD, and then output rises.', f)
    T.mc(CI, (1590, 'demand-pull cause'), 'AQA 2019 P2 Q13 (MCQ shape)', 'Which change is most likely to cause demand-pull inflation in an economy that is close to full employment?', 'A large cut in income tax', ['A fall in the exchange rate that raises the cost of materials', 'A poor harvest', 'A rise in the price of oil', 'A rise in employers\' national insurance contributions'],
         'With more to spend, households try to buy more than firms can produce, so prices are bid up. The other changes raise costs. A fall in the exchange rate can do both, but dearer materials are a cost-push effect.')
    T.mc(CI, (1670, 'commodity prices, listed as untested'), 'Spec 4.2.3.3 (MCQ shape)', 'China\'s economy grows quickly for several years. How might this raise inflation in the UK?', 'By raising the world price of oil, metals and food', ['By increasing the number of Chinese goods for sale', 'By lowering wages in Chinese factories', 'By raising the exchange rate of the pound', 'By reducing the demand for British exports'],
         'A large economy that grows fast needs more energy and materials, so world prices rise and with them costs in every country that imports them. It also buys more British exports. More Chinese goods or lower wages there would tend to reduce prices in the UK.')
    T.mc(CI, (1680, '2023 P3 Q16 idea: expectations'), 'AQA 2023 P3 MCQ 16 (shape)', 'Workers and firms come to expect inflation of 8% next year. Why might this cause inflation of about 8%, even if nothing else changes?', 'Workers ask for higher pay and firms put up prices in advance', ['Households save more and spend less', 'The central bank is bound by law to meet expectations', 'The money supply always falls when prices are expected to rise', 'Workers accept lower pay to keep their jobs'],
         'If people think prices will rise by 8%, workers want at least 8% more pay, and firms raise prices to cover it. Expectations can therefore come true. This is why central banks try hard to convince people that they will meet their target.')
    T.num(CI, (1700, '2022 P3 Q10 skill (19% right): quantity theory with index numbers'), 'AQA 2022 P3 MCQ 10', 'The money supply (M) has an index of 120, its velocity of circulation (V) is 95 and the volume of output (Q) is 104. All were 100 in the base year.\n\nUsing MV = PQ, what is the index of the price level (P), to one decimal place?', F(120 * 95, 104), [F(111), F(1140, 10), F(1186, 10), F(1314, 10), F(1192, 10)], lambda v: fmt(v, 1),
          'As index numbers: P = 120 × 95 ÷ 104 = 109.6. Adding and subtracting the changes (+20 − 5 − 4) gives 111.0. In 2022 only 19% got the real question right, mainly because they subtracted when they should have divided.')
    T.mc(CI, (1690, 'quantity theory assumptions'), 'AQA 2022 P3 MCQ 10 (shape)', 'Monetarists say that a faster growth of the money supply causes inflation in the long run. Which assumption does this depend on?', 'The velocity of circulation is stable', ['Aggregate demand never changes', 'Costs of production are fixed', 'Prices rise at the same rate in all countries', 'The exchange rate is fixed'],
         'In MV = PQ a rise in M must raise P if V is stable and Q is set by the economy\'s capacity. If V falls when money is created, as it did after 2009, prices need not rise. Critics also argue that the money supply may respond to prices, and not the other way round.')
    T.mc(CI, (1640, 'wage-price spiral'), 'AQA 2019 P2 Q13 (MCQ shape)', 'Which sequence describes a wage-price spiral?', 'Higher prices, higher wage claims, higher costs, higher prices', ['Higher prices, lower spending, lower output, lower prices', 'Higher taxes, lower profits, lower investment, higher prices', 'Higher wages, higher productivity, lower costs, lower prices', 'Lower wages, lower spending, lower prices, lower wages'],
         'When prices rise workers ask for more to protect their real pay. Firms pass on the higher cost, prices rise again, and the process repeats. It is more likely when unemployment is low and people expect inflation. If productivity grows as fast as wages, unit costs do not rise.')
    T.num(CI, (1660, 'contribution of energy to inflation through its weight'), 'AQA 2022 P3 MCQ 04 (shape)', 'Energy has a weight of 7% in a consumer price index. Its price rises by 40% in a year, and the prices of all other goods and services rise by 2%.\n\nTo one decimal place, what is the overall rate of inflation?', F(7 * 40 + 93 * 2, 100), [F(28, 10), F(48, 10), 21, F(42), F(30, 10)], p1,
          '0.07 × 40 + 0.93 × 2 = 2.8 + 1.86 = 4.7%. Energy alone adds 2.8 percentage points. Adding the full 2% to 2.8 gives 4.8%, but the other goods make up only 93% of the index. When energy stops rising, its contribution falls to zero.')
    T.mc(CI, (1920, 'two shocks with a policy reaction: the source of inflation has to be inferred from output, unemployment and profit data'), 'AQA 2023 P3 MCQ 12 (shape)', 'In one year inflation in a country rises from 2% to 6%. Real GDP grows by 4%, unemployment falls from 6% to 4%, import prices do not change, and wages rise by 5% after rising by 2% the year before. What is the most likely origin of the inflation?', 'A rise in aggregate demand, with higher wages as a result of it', ['A fall in productivity that raised unemployment', 'A rise in import costs, with higher wages as a result of it', 'A rise in trade union power that shifted SRAS left and cut output', 'A rise in the natural rate of unemployment'],
         'Output rose and unemployment fell, so AD must have grown: a cost shock would have lowered output. Import prices did not change. Wages went up because workers became scarce, so the higher labour cost is a consequence of demand and not the first cause. Without looking at output, the two are easily confused.')

    # =============================== CONSEQUENCES ===============================
    T.mc(CQ, (1610, '2025 P3 Q29 twin'), 'AQA 2025 P3 MCQ 29', 'Who is most likely to gain from a period of high inflation that nobody expected?', 'A family with a large mortgage at a fixed rate', ['A bank that has lent money at a fixed rate', 'A pensioner with a fixed yearly income', 'A saver with cash at home', 'A worker whose pay is fixed for three years'],
         'The debt is fixed in pounds, and each pound is now worth less, so the real value of what the family owes falls. As wages rise the payments become easier. The gain is a loss to lenders and savers. Anyone with a fixed money income loses.')
    T.mc(CQ, (1650, 'disinflation against deflation, listed as untested'), 'Spec 4.2.3.3 (MCQ shape)', 'A country\'s price index was 100, 106, 110, 112 and 111 in five years running. Which sequence describes what happened after the first year?', 'Inflation, disinflation, disinflation, deflation', ['Inflation, deflation, deflation, deflation', 'Inflation, disinflation, deflation, deflation', 'Inflation, inflation, inflation, disinflation', 'Inflation, inflation, disinflation, disinflation'],
         'Prices rose by 6.0%, 3.8% and 1.8%, and then fell by 0.9%. While the rate is falling but still above zero, that is disinflation: prices go on rising, more slowly. Deflation is a fall in the price level, which happened only in the last year.')
    T.mc(CQ, (1660, 'why deflation can be harmful'), 'AQA 2019 P2 Q14 (MCQ shape)', 'Why might falling prices reduce consumer spending?', 'People wait to buy because goods will be cheaper later', ['Falling prices reduce the real value of savings', 'People have less money because prices are lower', 'The real value of debts becomes smaller', 'The real wage falls when prices fall and pay does not'],
         'If a new car will be cheaper next year, some will wait. The real burden of debts also grows, so borrowers cut back. Lower spending leads to lower output and to further falls in prices. Real wages and the real value of savings rise when prices fall.')
    T.mc(CQ, (1680, 'benign against malign deflation'), 'AQA 2019 P2 Q14 (MCQ shape)', 'In which situation is a fall in the price level most likely to be good for an economy?', 'New technology has lowered firms\' costs', ['Banks have stopped lending', 'Consumers have lost confidence in the economy', 'The government has cut its spending sharply', 'Unemployment has doubled in a year'],
         'When productivity rises, SRAS and LRAS shift right: prices fall while output and real incomes rise. When prices fall because demand has collapsed, output and jobs fall too. The effect of deflation depends on its cause.')
    T.mc(CQ, (1630, 'competitiveness'), 'AQA 2022 P2 Q08 (MCQ shape)', 'A country has higher inflation than its trading partners, and its exchange rate is fixed. What is the most likely effect?', 'Its exports become less competitive', ['Its currency falls to make up the difference', 'Its imports become less attractive to buyers at home', 'Its real interest rates rise', 'Its trade balance improves'],
         'Its goods become dearer compared with those of other countries, so it sells less abroad and buys more from abroad. With a floating rate the currency would tend to fall and offset part of this. The effect depends on inflation compared with rivals, not on the rate alone.')
    T.mc(CQ, (1640, 'menu, shoe-leather and uncertainty'), 'AQA 2025 P2 Q12 (MCQ shape)', 'Why may high and variable inflation reduce investment by firms?', 'It is harder to forecast costs and revenue', ['Firms no longer need to print new price lists', 'It lowers the prices that firms can charge', 'It raises the real value of firms\' cash', 'It reduces the money value of firms\' profits'],
         'A factory pays for itself over many years. If nobody knows what wages, materials and prices will be, the risk is greater and firms wait. Low, stable inflation makes planning easier, which is one reason for having a target.')
    T.num(CQ, (1690, 'real value of savings after several years: compounding'), 'AQA 2024 P1 Q01 (MCQ shape)', 'A person keeps £10 000 in cash for two years. Inflation is 5% in each year.\n\nTo the nearest £10, what is the cash worth at the end, in the prices of the first day?', F(10000) / F(105, 100) ** 2, [9000, 9025, 11025, 9520, 9500], lambda v: '£' + num(int(round(float(v) / 10) * 10)),
          'The price level is 1.05 × 1.05 = 1.1025 times as high, so the cash buys 10 000 ÷ 1.1025 = £9 070 worth of goods at the old prices. Taking 10% off gives £9 000. Multiplying by 0.95 twice (about £9 020) is also wrong, because a 5% rise in prices cuts what a pound buys by 4.8%.')
    T.mc(CQ, (1660, 'fiscal drag and inflation'), 'AQA 2022 P2 Q08 (MCQ shape)', 'Inflation is 8% and wages rise by 8%. Tax thresholds do not change. What happens to workers\' real income after tax?', 'It falls, because more of their pay is taxed', ['It does not change, because wages have kept up with prices', 'It falls, because their pay has fallen', 'It rises, because their pay has gone up by 8%', 'It rises, because the tax rate has fallen'],
         'Before tax real pay is unchanged. But the tax-free amount buys less than before and more of the pay lies above it, or in a higher band, so the average rate of tax rises. The government gains from inflation without announcing a tax increase.')
    T.num(CQ, (1940, 'real cost of a loan with inflation different from what was expected; compares expected and actual real rates and turns them into pounds'), 'AQA 2025 P3 MCQ 29 (shape)', 'A bank lends £200 000 for one year at 7% interest, expecting inflation of 3%. Inflation turns out to be 9%.\n\nTo the nearest £100, what is the real value of the repayment, at the prices of the day the money was lent, compared with what the bank had expected?', F(214000) / F(109, 100) - F(214000) / F(103, 100), [-12000, -3700, 7800], lambda v: ('£%s less' if v < 0 else '£%s more') % num(int(round(abs(float(v)) / 100) * 100)),
          'The bank is paid £214 000. At 3% inflation this would have been worth 214 000 ÷ 1.03 = £207 800. At 9% it is worth 214 000 ÷ 1.09 = £196 300, less than was lent. The difference is about £11 400. Unexpected inflation moves wealth from lenders to borrowers. Taking 6% of £200 000 gives £12 000, which is only roughly right.')

    # =============================== PHILLIPS ===============================
    gd = [(40, 40, 'U₁', 'I₁'), (24, 60, 'U₂', 'I₂')]
    f = phillips([(40, 40, 'A', 7, -6), (24, 60, 'B', 7, -6), (40, 60, 'C', 7, -6)], gd)
    T.mc(PC, (1700, '2023 P3 Q16 twin: 32% right'), 'AQA 2023 P3 MCQ 16', 'Figure 1 shows short-run and long-run Phillips curves.\n\nWhat could cause the economy to move from point B to point C?', 'People come to expect higher inflation', ['A fall in the natural rate of unemployment', 'A further rise in aggregate demand', 'People come to expect lower inflation', 'The government cuts taxes'],
         'At B inflation is higher than people had expected, so real wages are lower than workers bargained for. When they realise this they ask for more pay. The short-run curve shifts up to SRPC₂ and unemployment goes back to its natural rate, now with higher inflation. Only 32% got the 2023 question right.', f)
    T.mc(PC, (1660, 'movement along SRPC'), 'AQA 2023 P3 MCQ 16 (shape)', 'Figure 1 shows short-run and long-run Phillips curves. The economy starts at point A.\n\nWhat could cause a move from A to B?', 'A cut in interest rates that raises aggregate demand', ['A fall in expected inflation', 'A new training scheme that lowers the natural rate', 'A rise in the price of imported oil', 'A rise in the natural rate of unemployment'],
         'Higher demand raises output and employment along the short-run curve, and wages and prices rise faster. An oil shock or a change in expectations would shift the whole short-run curve, and training would move the long-run curve to the left.', f)
    T.mc(PC, (1640, 'meaning of a vertical LRPC'), 'AQA 2023 P2 Q12 (MCQ shape)', 'What does a vertical long-run Phillips curve suggest about policy?', 'Raising demand cannot keep unemployment below its natural rate', ['Inflation is always zero in the long run', 'Lower inflation always means higher unemployment in the long run', 'The government can choose any combination of inflation and unemployment', 'Unemployment is always zero in the long run'],
         'In the long run there is no trade-off: unemployment returns to the natural rate whatever the rate of inflation. Demand policy can set inflation, but only supply-side policy can lower the natural rate. This is why monetarists see price stability as costless in the long run.')
    T.mc(PC, (1650, 'why SRPC slopes down'), 'AQA 2022 P2 Q06 (MCQ shape)', 'Why does the short-run Phillips curve slope downwards?', 'When unemployment is low, firms must pay more to find workers', ['When inflation is high, workers prefer to be unemployed', 'When unemployment is high, firms must raise their prices', 'When unemployment is low, demand for goods is weak', 'When wages rise, more people leave the labour force'],
         'A tight labour market pushes up wages, costs and prices. When many people are looking for work, there is little pressure on pay. The curve shows a relationship in the short run while expected inflation stays the same.')
    T.mc(PC, (1690, 'shift from supply shock: stagflation'), 'AQA 2022 P2 Q06 (MCQ shape)', 'In one year a country\'s unemployment rises from 5% to 8%, and its inflation rises from 3% to 10%. How is this shown on a Phillips curve diagram?', 'A shift of the short-run curve to the right', ['A movement down along the short-run curve', 'A movement up along the short-run curve', 'A shift of the long-run curve to the left', 'A shift of the short-run curve to the left'],
         'Both got worse, so the economy cannot have moved along one downward-sloping curve. The short-run trade-off itself is worse, for example after a rise in energy prices or in expected inflation. This happened in many countries in the 1970s and is called stagflation.')
    T.num(PC, (1680, 'reading a trade-off with numbers'), 'AQA 2022 P2 Q06 (MCQ shape)', 'On a country\'s short-run Phillips curve, each fall of 1 percentage point in unemployment raises inflation by 1.5 percentage points. Unemployment is 7% and inflation 2%. The government does not want inflation above 5%.\n\nWhat is the lowest rate of unemployment that it can reach in the short run?', 5, [2, 4, F(55, 10), 3, F(65, 10)], p1,
          'Inflation can rise by 5 − 2 = 3 percentage points. At 1.5 for each point of unemployment, that allows 3 ÷ 1.5 = 2 points: 7 − 2 = 5.0%. In the long run, if the natural rate is 7%, unemployment will go back there as people come to expect higher inflation.')
    T.mc(PC, (1650, 'credible policy and expectations'), 'AQA 2023 P2 Q12 (MCQ shape)', 'A central bank has always met its inflation target. How does this make it easier to reduce inflation after a shock?', 'People expect inflation to fall, so wage claims stay low', ['It can raise the inflation target without anyone noticing', 'It does not need to change its interest rate at all', 'The long-run Phillips curve becomes flatter', 'The natural rate of unemployment rises'],
         'If workers and firms trust the bank, the short-run curve shifts back down quickly and less unemployment is needed to bring inflation down. If nobody believes the target, the bank has to prove itself with a long period of high interest rates.')
    T.mc(PC, (1700, 'shift of LRPC'), 'AQA 2022 P3 MCQ 18 (shape)', 'Which policy would shift the long-run Phillips curve to the left?', 'Retraining people whose industries have closed', ['A cut in Bank Rate', 'A higher target for inflation', 'An increase in public sector pay', 'Lower expected inflation'],
         'The long-run curve stands at the natural rate of unemployment. To move it, structural or frictional unemployment has to fall. Expected inflation shifts the short-run curve. Demand-side policies cause movements along the short-run curve.')
    T.num(PC, (1950, 'expectations-augmented curve in numbers over three periods: goes well beyond 2023 P3 Q16, which only 32% got right in its simplest form'), 'AQA 2023 P3 MCQ 16 (shape)', 'The natural rate of unemployment is 6%. Inflation each year equals last year\'s inflation, plus 1 percentage point for each point by which unemployment is below 6%. Last year inflation was 2% and unemployment was 6%. The government keeps unemployment at 4% for three years and then lets it return to 6%.\n\nWhat is inflation in the year after unemployment has returned to 6%?', 8, [2, 4, 6, 10, 0], lambda v: num(v) + '%',
          'Each year at 4% unemployment adds 6 − 4 = 2 points: inflation is 4%, 6% and 8%. When unemployment goes back to 6% nothing is added or taken away, so inflation stays at 8%. To bring it down again the government would need unemployment above 6%. The extra jobs were temporary, but the inflation remains.')

    # =============================== EXTRACT A PAIRS ===============================
    f = chart('Inflation and unemployment in the United States, 1961 to 1969 (%)', list(range(1961, 1970)), [('Inflation', [F(x, 10) for x in (11, 12, 12, 13, 16, 30, 28, 43, 55)]), ('Unemployment', [F(x, 10) for x in (67, 55, 57, 52, 45, 38, 38, 36, 35)])], '%', ymin=0, fmt_=lambda v: '%.1f' % v, source='Source: US Bureau of Labor Statistics; World Bank')
    T.pair(PC, (1710, '01 a change in percentage points against per cent, with a sign; 02 the 2022 P2 Q6 task: no credit for arguing against'), 'AQA 2022 P2 Q05–Q06', 'You cannot have both',
           [table('Table 1: The United States (millions of people)', ['Year', 'In work', 'Unemployed'], [['1961', '65.7', '4.7'], ['1965', '71.1', '3.4'], ['1969', '77.9', '2.8']], source='Source: US Bureau of Labor Statistics')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the rate of unemployment between 1961 and 1969. Give your answer to one decimal place.',
           calc2(chg(67, 35), '(3.5 − 6.7) ÷ 6.7 × 100 = %s%%' % fmt(pct(F(67), F(35)), 2, True), 'the right method with a slip in rounding or no minus sign; 3.2 percentage points earns 1 mark'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that there may be a trade-off between unemployment and inflation.',
           ['A trade-off means that one objective can be improved only at the cost of the other, as on a short-run Phillips curve',
            'Figure 1: from 1961 to 1969 unemployment fell from 6.7% to 3.5% while inflation rose from 1.1% to 5.5%',
            'Inflation rose fastest once unemployment was below 4%, from 1966',
            'Table 1 suggests why: 12 million more people were in work and the number looking for a job fell from 4.7 to 2.8 million, so firms had to compete for workers',
            'Higher pay raises costs and spending, which raises prices',
            'Good answers use figures for both variables and explain the link. Arguments against the claim earn nothing here'],
           'Real data, checked 24 Dec 2026: US Bureau of Labor Statistics, Current Population Survey (employment and unemployment); World Bank (consumer price inflation).')
    f = chart('World price of oil and inflation in the UK, 2020 to 2025', y6, [('Oil (US$ a barrel)', [F(x) for x in (42, 71, 101, 82, 81, 69)]), ('Inflation (%)', [F(x, 10) for x in (9, 26, 91, 73, 25, 34)])], 'US$ a barrel or %', ymin=0, fmt_=lambda v: ('%.1f' % v).replace('.0', '') if v >= 40 else '%.1f' % v, show=[(0, 2), (1, 2)], source='Source: US Energy Information Administration; ONS')
    T.pair(CI, (1720, '01 % change; 02 commodity prices and inflation (untested spec point) with a lag to notice'), 'Spec 4.2.3.3 with 2022 P2 Q05–Q06', 'From the oil field to the bakery',
           [table('Table 1: World price of natural gas in Europe (index, 2021 = 100) and UK unemployment', ['Year', '2021', '2022', '2023', '2025'], [['Gas price', 100, 250, 81, 74], ['Jobless (%)', '4.6', '3.8', '4.1', '4.9']], source='Source: World Bank; ONS')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the price of oil between 2020 and 2022. Give your answer to one decimal place.',
           calc2(chg(42, 101), '(101 − 42) ÷ 42 × 100 = %s%%' % fmt(pct(F(42), F(101)), 2, True), 'the right method with a slip in rounding, or no % sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that inflation in the UK in 2022 may have been mainly cost-push.',
           ['Cost-push inflation occurs when higher costs of production shift SRAS to the left',
            'Figure 1: the price of oil rose from $42 to $101 a barrel between 2020 and 2022, and inflation rose from 0.9% to 9.1%',
            'Table 1: the price of gas was two and a half times as high in 2022 as in 2021. The UK buys much of its energy from abroad',
            'Oil and gas are used in transport, heating, electricity and plastics, so they affect the costs of nearly every firm, down to a bakery',
            'As oil and gas fell back in 2023 and 2024, inflation came down too, from 9.1% to 2.5%, with a delay',
            'Good answers note that unemployment also fell, to 3.8% in 2022, a sign of strong demand for workers, so part of the inflation may have been demand-pull'],
           'Real data, checked 24 Dec 2026: EIA (Brent crude, yearly average); World Bank Pink Sheets (natural gas, Europe); ONS series D7G7 (inflation) and MGSX (unemployment).')
    f = chart('Minimum wage for people aged 18 to 20 in the UK (£ an hour, from April)', [2022, 2025], [('Minimum wage', [F(683, 100), F(10)])], '£ an hour', kind='bar', ymin=0, fmt_=lambda v: '%.2f' % v if v % 1 else '%d' % v, show=[(0, 0), (0, 1)], source='Source: GOV.UK')
    T.pair(UN, (1910, '01 a change in a real wage, with prices on a base that is not either year; 02 real wage unemployment, a spec point never set, must be inferred'), 'Spec 4.2.3.2 (Extract A shape)', 'Priced out?',
           [table('Table 1: The UK, 2022 and 2025', ['Year', 'CPI (2015 = 100)', 'Unemployment, aged 18–24 (%)', 'Unemployment, all ages (%)'], [['2022', '121.7', '9.3', '3.8'], ['2025', '138.4', '12.9', '4.9']], source='Source: Office for National Statistics')], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate the percentage change in the real minimum wage for people aged 18 to 20 between 2022 and 2025. Give your answer to one decimal place.',
           calc2(s1p(safe((F(10) / F(683, 100) * F(1217, 1384) - 1) * 100, 1)), '£10.00 ÷ 138.4 × 121.7 = £%s at 2022 prices; (%s − 6.83) ÷ 6.83 × 100 = %s%%' % (fmt(F(10) * F(1217, 1384), 2), fmt(F(10) * F(1217, 1384), 2), fmt((F(10) / F(683, 100) * F(1217, 1384) - 1) * 100, 2)), 'the right method with one slip; OR the correct change in prices (+13.7%) and in the wage (+46.4%) without combining them. The change without allowing for prices (46.4%) scores 0 on its own'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that part of the rise in unemployment among young people may be real wage unemployment.',
           ['Real wage unemployment occurs when real wages are above the level at which the demand for and supply of labour are equal',
            'Figure 1: the minimum wage for people aged 18 to 20 rose from £6.83 to £10.00 an hour, by about 46%',
            'Table 1: consumer prices rose by only about 14%, so in real terms these workers cost firms much more than before',
            'If their productivity has not risen as fast, firms take on fewer of them, or hire older workers instead',
            'Table 1: unemployment at ages 18 to 24 rose by 3.6 percentage points (9.3% to 12.9%), but by only 1.1 points for all ages, which fits a cause that affects the young most',
            'Good answers note other causes: demand was weak, employers\' National Insurance rose in April 2025, and young people usually lose jobs first in a slowdown'],
           'Real data, checked 24 Dec 2026: minimum wage rates (gov.uk), ONS series D7BT (CPI), YBVQ (unemployment, 18 to 24) and MGSX (all, 16 and over). The rise in employers\' National Insurance in April 2025 is general knowledge.')
    f = chart('Consumer prices in Japan, 1998 to 2005 (index, 1998 = 100)', list(range(1998, 2006)), [('Consumer prices', [F(x, 10) for x in (1000, 997, 990, 983, 973, 971, 971, 968)])], 'Index (1998 = 100)', ymin=96, fmt_=lambda v: '%.1f' % v, show=[(0, 2), (0, 5)], source='Source: World Bank')
    T.pair(CQ, (1730, '01 rate from an index with a negative sign; 02 consequences of deflation supported by data'), 'Nov 2021 P2 Q05–Q06', 'Cheaper tomorrow',
           [table('Table 1: Japan', ['Year', '1997', '1998', '2000', '2002', '2005'], [['Jobless (%)', '3.4', '4.1', '4.7', '5.4', '4.4'], ['GDP (tn yen)', '554', '544', '544', '532', '537']], source='Source: OECD; World Bank. GDP is at current prices, in trillions of yen')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the price level in Japan between 2000 and 2005. Give your answer to one decimal place.',
           calc2(chg(F(990), F(968)), '(96.8 − 99.0) ÷ 99.0 × 100 = %s%%' % fmt(pct(F(990), F(968)), 2, True), 'the right method with a slip in rounding or no minus sign; OR the change since 1998 (−3.2%)'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that deflation may have harmed the economy of Japan.',
           ['Deflation is a fall in the general price level: the index fell in almost every year, from 100.0 in 1998 to 96.8 in 2005',
            'If people expect prices to fall further, they delay spending, so AD falls and firms sell less',
            'Table 1: GDP in money terms fell from 544 to 532 trillion yen between 1998 and 2002, so firms and the government had less income',
            'Debts are fixed in money, so their real burden rises as prices and incomes fall. Those with debts cut their spending',
            'Unemployment rose from 3.4% in 1997 to 5.4% in 2002, very high for Japan at that time',
            'Good answers explain the link from falling prices to spending or debt. They may note that weak demand could also be the cause of the deflation, and that unemployment fell again by 2005 while prices were still falling slightly'],
           'Real data, checked 24 Dec 2026: World Bank (consumer price index; GDP in current dollars, turned into yen at yearly average exchange rates); OECD through FRED (unemployment, aged 15 and over).')

    # =============================== NINE-MARKERS ===============================
    T.nine(CI, (1740, 'SRAS left with a second round through wages; 2019 P2 Q13 in short form'), 'AQA 2019 P2 Q13 (9-mark shape)', 'Wheat after the invasion',
           """Russia and Ukraine together sold about 30% of the world's exports of wheat before the war. In March 2022, the month after Russia's invasion, the world price of wheat rose by about a fifth. Bakers, brewers and chicken farmers in the UK, whose birds eat little else, all faced higher costs, and by the end of the year bread and cereals cost about a sixth more than a year earlier. Nurses, railway workers and teachers went on strike for pay rises that would keep up with prices.""",
           'the world price of wheat rose by about a fifth', 'With the help of a diagram, explain how a rise in the price of a basic commodity may cause inflation.',
           'SRAS shifts left from SRAS1 to SRAS2 along AD: the price level rises from P1 to P2 and real output falls from Y1 to Y2',
           ['A commodity such as wheat, oil or copper is a cost for many firms ([[Bakers, brewers and chicken farmers]])',
            'Costs of production rise, so at each price level less is supplied: SRAS shifts left (diagram)',
            'Firms pass on part of the cost, so the price level rises: cost-push inflation ([[bread and cereals cost about a sixth more]])',
            'Demand for food is inelastic, so most of the cost can be passed on',
            'Second-round effects: workers ask for higher pay to protect real wages ([[pay rises that would keep up with prices]]), which raises costs again',
            'Expectations of inflation may rise if the shock is large',
            'A single rise in price raises inflation for a year; it lasts longer only if wages and expectations follow',
            'Good answers separate the first effect on costs from the later spiral'],
           real='Checked 24 Dec 2026: the share of exports and the rise in the price of wheat are from the World Economic Forum, using figures from the FAO; bread and cereals cost 16.6% more in November 2022 than a year earlier (ONS). The strikes and the feed of chickens are from general knowledge.',
           facts='the Office for National Statistics and press reports')
    T.nine(UN, (1730, 'real wage unemployment (untested) through the labour market diagram'), 'Spec 4.2.3.2 (9-mark shape)', 'Tuna and the minimum wage',
           """American Samoa is a group of small islands in the Pacific, and canning tuna is its largest private industry. Wages there used to be far below those on the American mainland. In 2007 the US Congress decided to raise the islands' minimum wage by 50 cents an hour every year. Two years later one of the two canneries closed. It had employed almost a third of all the workers on the islands. The other cut its staff. The owners could buy canned fish from Thailand, where wages were much lower. Congress later slowed the increases down.""",
           'one of the two canneries closed', 'With the help of a diagram, explain how a wage above the market level may cause unemployment.',
           'labour market: at W2 above the equilibrium W1 the quantity of labour demanded falls from Q1 to Q2 and the quantity supplied rises to Q3; Q3 − Q2 is unemployed',
           ['Real wage (classical) unemployment occurs when the real wage is held above the level that clears the market',
            'Diagram: the minimum wage W2 is above W1',
            'Demand for labour falls: workers whose MRP is below the new wage are not worth employing ([[The other cut its staff]])',
            'Supply rises: more people are willing to work at the higher wage',
            'Excess supply of labour (Q3 − Q2) is the unemployment. It is larger than the fall in jobs ([[It had employed almost a third of all the workers]])',
            'Demand for labour is elastic, because the fish can be canned elsewhere ([[from Thailand, where wages were much lower]]), so the effect is strong',
            'If employers have monopsony power, employment may not fall; many studies of minimum wages in richer places find little effect',
            'Good answers show the unemployment on the diagram and explain both sides of it'],
           real='Checked 24 Dec 2026: the yearly rises from July 2007, the closure of September 2009 and the share of workers are from the US Government Accountability Office (2010). The staff cuts at the other cannery and the competition from Thailand are from general knowledge. Costs of shipping and trade rules also played a part in the closure.',
           facts='the US Government Accountability Office')
    T.nine(PC, (1810, 'Phillips curves are the hardest diagram in the topic (2023 P3 Q16: 32%); both curves have to be used'), 'AQA 2023 P3 MCQ 16 (9-mark shape)', 'The Barber boom',
           """In the Budget of 1972 the UK Chancellor, Anthony Barber, cut taxes sharply in order to raise growth and create jobs. For a time it worked. The economy grew by more than 6% in 1973 and unemployment fell to under 3%. But inflation, about 7% in 1972, passed 9% in 1973 and 24% in 1975. Unions had begun to ask for pay rises that covered the inflation they expected in the coming year. By 1976 unemployment was above 5%, higher than when the boom began.""",
           'By 1976 unemployment was above 5%', 'With the help of a diagram, explain why a rise in aggregate demand may reduce unemployment only in the short run.',
           'Phillips curve diagram: from A on the LRPC up SRPC1 to B, then SRPC shifts to SRPC2 and the economy returns to C on the LRPC at higher inflation',
           ['The rise in AD increases output and the demand for labour, so unemployment falls below its natural rate ([[unemployment fell to under 3%]]): A to B along SRPC1',
            'With few spare workers wages and prices rise faster',
            'At first workers do not expect this, so real wages fall and firms employ more',
            'Then expectations change: workers ask for pay rises to match ([[the inflation they expected in the coming year]]). SRPC shifts up',
            'Real wages return to their old level and firms cut jobs: unemployment goes back to the natural rate at C',
            'Inflation is now higher than at the start ([[24% in 1975]])',
            'So the long-run Phillips curve is vertical; only supply-side changes lower the natural rate',
            'The rise in the price of oil in 1973 also shifted SRAS left, so not all of the inflation came from demand',
            'Good answers explain the part played by expectations and label both curves'],
           real='Checked 24 Dec 2026: prices rose by 7.1% in 1972, 9.2% in 1973 and 24.2% in 1975, and real GDP by 6.5% in 1973 (World Bank and ONS data); the tax cuts and the fall in unemployment are from Wikipedia (1972 budget). The unemployment rates are from general knowledge, rounded.',
           facts='the Office for National Statistics')

    # =============================== ESSAYS ===============================
    T.essay(UN, (1890, '15 on types of unemployment including real wage (untested); 25 on unemployment caused by technology needs a match of policy to cause'), 'AQA 2024 P2 Q11–Q12 (shape)', ('09', '10'),
            'In 1930 John Maynard Keynes warned of a new disease called "technological unemployment". Nearly a hundred years later, computer programs write reports, answer customers and check contracts. Some economists expect them to replace millions of office workers. Others point out that the tractor and the cash machine were expected to do the same, and that more people are in work today than ever before.',
            'Explain the main causes of unemployment in an economy.',
            ['Define unemployment: people without a job who want one and are looking for it',
             'Cyclical: a fall in AD lowers the demand for labour (AD/AS diagram)',
             'Structural: the skills or location of workers do not match vacancies; decline of industries, new technology',
             'Frictional: time spent moving between jobs; depends on information and benefits',
             'Seasonal: tourism, farming',
             'Real wage: wages held above the market level (labour market diagram)',
             'Demand-side against supply-side causes; the natural rate includes structural and frictional but not cyclical unemployment',
             'Causes overlap: long cyclical unemployment can become structural',
             'Good answers explain how each cause leads to unemployment and do not only list types'],
            'Evaluate policies that a government could use to deal with unemployment caused by new technology.',
            ['Nature of the problem: structural, concentrated in certain jobs and ages; technology also raises productivity, lowers prices and creates new jobs',
                  'So how large is the lasting problem? The past suggests that total employment recovers, but some groups lose for good',
                  'Retraining and lifelong learning: aimed at the cause; costly, slow, less effective for older workers; hard to know which skills will be needed',
                  'Education: general skills that machines lack',
                  'Mobility: housing and transport; regional policy to bring new firms to areas that lose jobs',
                  'Income support during retraining: generous benefits with conditions (Danish model); risk of weaker incentives',
                  'Wage subsidies or lower taxes on employment: keep labour attractive compared with machines; deadweight',
                  'Taxing robots or slowing change: protects jobs now but lowers productivity and competitiveness',
                  'Shorter working week: shares work, but raises costs unless pay falls',
                  'Demand management: new industries need customers; no cure for a mismatch of skills',
                  'Government failure and opportunity cost, with high public debt',
                  'Evaluation: a package of training, mobility and support is better than trying to stop the technology; speed of change decides how much is needed',
                  "Examples: SkillsFuture in Singapore (since 2015), which gives every adult credit for courses; Denmark's mix of easy dismissal, generous benefits and training; Germany's subsidies for training in firms that change their methods; the UK's Lifelong Learning Entitlement; coal mining towns after 1984, where unemployment lasted for decades",
                  'An overall assessment of the policies'],
            'Keynes used the phrase in Economic Possibilities for our Grandchildren (1930).')
    T.essay(CI, (1880, '15 on world events and UK inflation (commodity prices untested); 25 on what policy can do about imported inflation'), 'AQA 2019 P2 Q13 (shape)', ('11', '12'),
            'The UK imports about 40% of its food and much of its energy. In 2022, after Russia invaded Ukraine, inflation in the UK reached 11.1%, the highest for forty years. In 2026 another conflict pushed up the price of oil and gas. The energy price cap for January to March 2027 was set about 26% higher than the one before, and the Bank of England expected inflation to peak at around 4% in the middle of the year.',
            'Explain how events in the rest of the world can affect the rate of inflation in the UK.',
            ['Commodity prices: oil, gas, metals and food are costs for UK firms; SRAS shifts left (diagram)',
             'Some imports are bought by households directly, such as fuel and food, and raise the CPI at once',
             'Growth in large economies raises demand for commodities; wars and poor harvests reduce supply',
             'Demand: faster growth abroad raises UK exports and AD (demand-pull)',
             'Exchange rate: higher interest rates abroad may lower the pound, making imports dearer',
             'Prices of manufactured imports: globalisation and Chinese production held them down for years; broken supply chains raised them in 2021',
             'Second-round effects through wages and expectations',
             'It works in both directions: a world recession or cheap oil lowers UK inflation',
             'Good answers separate cost-push from demand-pull effects and use a diagram'],
            'Evaluate the view that there is little that UK policy makers can do about inflation that is caused by events abroad.',
            ["Context: energy and food shocks in 2022 and 2026; the Bank's 2% target",
                  'For the view: Bank Rate cannot change the world price of gas; raising it cuts output when incomes are already squeezed',
                  'It takes up to two years to work, by when the shock may have passed',
                  'Against: monetary policy can stop second-round effects and keep expectations near 2%; without action a price shock can become a wage-price spiral',
                  'Higher Bank Rate may raise the pound and lower import prices',
                  'Fiscal: price caps, subsidies for bills and tax cuts on fuel lower measured inflation; costly, weaken the incentive to save energy, add to AD',
                  'Aimed help for poor households protects those who lose most without holding down prices for all',
                  'Supply side: home-produced renewable energy, insulation, storage, more varied suppliers: less exposed to the next shock, but slow',
                  'Trade: lower tariffs reduce import prices a little',
                  'Evidence: countries with different energy supplies had very different inflation in 2022',
                  'It depends on the size and length of the shock, on expectations and on spare capacity',
                  'Evaluation: policy cannot prevent the first rise in prices but decides how long it lasts and who pays; long-run energy policy can make the country less exposed',
                  'Examples: the Energy Price Guarantee (2022–23); France, which held down electricity prices and had a peak of about 6–7%; Switzerland, with a strong currency and a peak of about 3.5%; the UK in the 1970s, where the oil shock turned into a wage-price spiral',
                  'An overall assessment of whether there is little that policy makers can do'],
            'Checked 23 Dec 2026: Bank of England minutes, December 2026 (Ofgem cap up about 26% to £2 166; CPI expected to peak at around 4% in mid-2027). CPI inflation peaked at 11.1% in October 2022.')
    T.essay(OB, (1920, '15 is known ground; 25 asks for the long-run view (LRPC, LRAS), where 2023 answers listed conflicts and did not reconcile them'), 'AQA 2023 P2 Q12', ('13', '14'),
            'Between 2021 and 2023 the Bank of England raised its interest rate from 0.1% to 5.25%. Inflation fell from 11% to about 2% by the middle of 2024, but the economy hardly grew and unemployment rose. Some economists see this as proof that a government cannot have growth, jobs and stable prices at once. However, others say that such conflicts last only for a few years, and that in the end low inflation, high employment and steady growth go together.',
            'Explain how a government\'s macroeconomic objectives may conflict with each other in the short run.',
            ['State the main objectives: growth, low unemployment, stable prices, stable current account; also the budget and income distribution',
             'Unemployment and inflation: short-run Phillips curve; tight labour markets raise wages (diagram)',
             'Growth and inflation: AD rises along SRAS towards capacity (diagram)',
             'Growth and the current account: higher incomes raise imports',
             'Inflation and growth: higher interest rates reduce investment',
             'Growth and the environment or equality',
             'Budget balance and employment: higher taxes and lower spending cut AD',
             'The conflict depends on spare capacity: with a large negative output gap growth and inflation need not conflict',
             'Good answers explain the mechanism for two or three conflicts and use a diagram'],
            'Assess the view that there is no conflict between the main macroeconomic objectives in the long run.',
            ['Meaning of the long run: wages, prices and expectations have adjusted; capacity can change',
                  'For: the long-run Phillips curve is vertical (diagram): unemployment returns to its natural rate whatever the inflation rate, so low inflation costs no jobs',
                  'Low, stable inflation helps growth: certainty raises investment; competitiveness improves the current account',
                  'Supply-side improvements shift LRAS right: more output and jobs, lower prices, more exports',
                  'Many rich countries had steady growth, low inflation and falling unemployment between 1995 and 2007',
                  'Against: hysteresis. High unemployment used to cut inflation may last, so short-run choices have long-run effects',
                  'Growth may still damage the environment and use up resources',
                  'Growth may bring more inequality, as gains go to those with skills and capital',
                  'Ageing populations put lasting pressure on the budget',
                  'A country that grows faster than its partners may have a deficit for many years',
                  'Shocks keep coming: the long run is a series of short runs in which governments must choose',
                  'Supply-side policies can have conflicts of their own (cost, equity) and may not succeed',
                  'Evaluation: there is little conflict between inflation and employment in the long run, but conflicts with equality and the environment remain and need policy',
                  'Examples: the UK from 1997 to 2007; the USA in the 1990s, with new technology, falling unemployment and low inflation together; Spain and Greece after 2010, where unemployment stayed high for years; China, with fast growth but heavy pollution and wider inequality',
                  'An overall assessment of whether there is no conflict between the main objectives in the long run'],
            'Figures from general knowledge, rounded: CPI inflation peaked at 11.1% in October 2022 and was 2.0% in May 2024.')

    # =============================== CONTEXTS ===============================
    ys = list(range(1995, 2006))
    f1 = chart('Inflation and the Bank of Japan\'s interest rate (end of year), 1995 to 2005 (%)', ys, [('Inflation', [F(x, 10) for x in (-1, 1, 18, 7, -3, -7, -7, -9, -3, 0, -3)]), ('Interest rate', [F(x, 100) for x in (50, 50, 50, 25, 0, 25, 0, 0, 0, 0, 0)])], '%', ymin=-1, fmt_=lambda v: ('−' if v < 0 else '') + '%.1f' % abs(v), show=[(0, 2), (0, 7)], half=True, source='World Bank; Bank of Japan')
    f2 = chart('Real GDP of Japan, 1995 to 2005 (index, 1995 = 100)', ys, [('Real GDP', [F(x, 10) for x in (1000, 1031, 1041, 1028, 1025, 1053, 1057, 1058, 1074, 1097, 1117)])], 'Index (1995 = 100)', ymin=98, fmt_=lambda v: '%.1f' % v, fig=2, show=[(0, 2), (0, 4)], half=True, source='Penn World Table')
    T.context(CQ, (1880, '02 real interest rate from two series; 04 is 2019 P2 Q14 with extracts: many could not separate low inflation from falling prices in 2025'), 'AQA 2019 P2 Q14 with 2025 P2 Q12', 'Japan\'s years of falling prices', [f1, f2],
              ('Waiting for a better price', ["Japan was the first rich country since the 1930s to live with falling prices for years on end. A boom in property and share prices had collapsed at the start of the 1990s. Many firms and households were left with large debts, and banks with loans that would never be repaid. In 1997 the government raised the tax on consumption and several big financial firms failed. From 1999 consumer prices fell almost every year until 2005.",
                                              "The falls were small, usually less than 1% a year, but people came to expect them. Shoppers had good reason to put off buying a car or a television that would soon be cheaper. Firms saw little point in adding capacity when the prices of their products were falling. Repayments on old loans stayed the same while sales revenue shrank, so many firms used their profits to pay off debt and not to invest.",
                                              "Japanese firms were reluctant to cut the pay of their permanent staff. Instead they hired fewer of them. Young people who left school or university in these years often found only temporary or part-time work. The Bank of Japan cut its interest rate to almost zero in 1999 and began to buy government bonds in 2001. Banks had plenty of cash to lend, but found few customers with a good reason to borrow it."]),
              ('Was it really so bad?', ["Not everyone in Japan lost from falling prices. Pensioners and savers found that their money bought a little more each year. Unemployment never rose much above 5%, far less than in many European countries at the time. The population was growing old and would soon begin to shrink, so output per person of working age did better than the total. Some economists argue that the real problems were bad debts and an ageing population, and that falling prices were only a symptom.",
                                        "They also point to what can happen at the other extreme. In Turkey inflation passed 80% in October 2022, after the central bank had cut interest rates while prices were rising. Shops changed their price labels again and again, pay fell behind, and people hurried to turn their savings into dollars or gold. Few Turkish families would have called Japan unlucky.",
                                        "Critics reply that a slow illness is still an illness. Tax revenue fell with prices and incomes, and government debt rose to more than twice the country's yearly income. A little inflation, they argue, makes it easier for wages and relative prices to adjust, because nobody has to take a cut in pay. In recent years Japan has had inflation of 2% to 3% and faster growth in wages. In December 2026 its central bank raised interest rates to 1.5%, the highest for 31 years."]),
              'Using the data in Extract A (Figure 2), calculate the percentage change in real GDP between 1997 and 1999. Give your answer to one decimal place.',
              calc2(chg(F(1041), F(1025)), '(102.5 − 104.1) ÷ 104.1 × 100 = %s%%' % fmt(pct(F(1041), F(1025)), 2, True), 'the right method with a slip in rounding or no minus sign; −1.6 (index points) scores 0'),
              'Explain how the data in Extract A show that the central bank may have found it hard to raise spending in Japan.',
              ['A central bank cuts its interest rate to encourage borrowing and spending. What matters is the real rate: the interest rate minus inflation',
               'Figure 1: the rate was cut from 0.5% in 1997 to zero in 1999, so there was little left to cut',
               'Inflation was −0.9% in 2002, so the real interest rate was about +0.9% although the nominal rate was zero',
               'In 1997 the real rate was lower: 0.5 − 1.8 = −1.3%, so in real terms borrowing had become dearer',
               'Figure 2: real GDP fell from 104.1 in 1997 to 102.5 in 1999 and hardly rose between 2000 and 2002',
               'Good answers work out a real rate, or explain why zero is a limit; some note that growth was faster after 2002'],
              ('B', 'Shoppers had good reason to put off buying', 'With the help of a diagram, explain how expectations of falling prices may reduce real output.'),
              ['Diagram: AD shifts left from AD1 to AD2: the price level falls from P1 to P2 and real output from Y1 to Y2',
               'Consumers delay buying goods that will be cheaper later, especially durable goods ([[B:a car or a television that would soon be cheaper]]), so consumption falls',
               'Firms expect lower revenue and put off investment ([[B:little point in adding capacity]])',
               'The real value of debts rises, so borrowers spend less ([[B:Repayments on old loans stayed the same]])',
               'Real interest rates are higher, because money repaid is worth more',
               'Money wages do not fall easily, so firms cut jobs, and incomes and AD fall again ([[B:Instead they hired fewer of them]])',
               'The fall in AD lowers prices further: a deflationary spiral',
               'Good answers show how expectations feed the process'],
              ('C', 'A little inflation, they argue, makes it easier for wages and relative prices to adjust', 'Using the data in the extracts and your knowledge of economics, evaluate the view that inflation is always preferable to deflation.'),
              ['Definitions: inflation, deflation, disinflation. Context: prices in Japan fell in almost every year from 1999 to 2005 (Extract A)',
               'For the view: deflation delays spending ([[B:put off buying]]) and raises real debt, for firms, families and the government ([[C:government debt rose]])',
               'Interest rates cannot go far below zero, so monetary policy loses its power',
               'Rigid wages: deflation leads to job losses; low inflation lets real wages adjust ([[C:nobody has to take a cut in pay]])',
               'Real GDP in 1999 was lower than in 1997',
               'Against: high inflation is far worse than mild deflation: over 80% in Turkey destroys savings and certainty ([[C:people hurried to turn their savings into dollars or gold]])',
               'Benefits of falling prices: savers and pensioners gain ([[C:their money bought a little more]]), exports become more competitive',
               'Cause matters: deflation from higher productivity raises real incomes (LRAS right); from weak demand it means unemployment',
               'Was deflation the cause or the result? Bad debts and an ageing population may explain slow growth ([[C:only a symptom]]); real GDP grew by over 5% from 2002 to 2005 while prices were still flat or falling',
               'Size and expectations matter: 0.7% deflation, 2% inflation and 80% inflation are different problems',
               'Policy: central banks know how to reduce inflation, though at a cost; escaping deflation took Japan more than a decade',
               'Government failure: raising the consumption tax in 1997 weakened demand ([[B:raised the tax on consumption]]), and Turkey cut interest rates when inflation was high',
               'Examples: Japan (1999–2012); the USA in the 1930s, with falling prices and 25% unemployment; Switzerland (2015), with falling prices and little harm; Turkey (2022); Zimbabwe (2008)',
               'Evaluation: low, stable inflation is preferable to deflation caused by weak demand; but high inflation is worse than either, so "always" is wrong',
               'An overall assessment of whether inflation is always preferable to deflation'],
              'Checked 24 Dec 2026: inflation is the World Bank series and real GDP the Penn World Table, both read from FRED and rounded; the rate rise of December 2026 is as reported by the press. The Bank of Japan\'s interest rates for 1995 to 2005 and the figures for Turkey are from general knowledge, rounded.',
              facts='the World Bank, the Penn World Table and press reports')

    ys = list(range(2013, 2026, 2))
    f1 = chart('Unemployment in Spain by age, 2013 to 2025 (%)', ys, [('Aged 15 to 24', [F(x, 10) for x in (554, 483, 386, 325, 351, 287, 249)]), ('Aged 25 and over', [F(x, 10) for x in (238, 202, 157, 128, 135, 109, 94)])], '%', ymin=0, fmt_=lambda v: '%.1f' % v, half=True, source='OECD')
    f2 = chart('Unemployment among 15 to 24-year-olds in six Spanish regions, end of 2025 (%)', ['Basque C.', 'Catalonia', 'Madrid', 'Valencia', 'Andalusia', 'Extremadura'], [('Aged 15 to 24', [F(x, 10) for x in (151, 170, 181, 292, 317, 371)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, fig=2, half=True, source='Spanish labour force survey')
    T.context(UN, (1910, '01 a ratio of two rates; 02 structural reading of a recovery that left the young behind; 04 low unemployment as a priority: 2024 P2 Q12, where the benefits were often forgotten'), 'AQA 2024 P2 Q11–Q12 with 2023 P2 Q07', 'Young and out of work in Spain', [f1, f2],
              ('No experience, no job', ["Spain has been one of the fastest-growing large economies in Europe since the pandemic, and more people are in work there than ever before. The young have gained less than others. About one in four of those aged 15 to 24 who want a job cannot find one, close to three times the rate for older workers. Unemployment is lowest in the industrial north and highest in the south and west, where much of the work is in farming and tourism and lasts only for a season.",
                                       "Some of the causes lie in education. In 2024 13% of young people in Spain had left school early, compared with about 9% in the European Union as a whole. Very few vocational students train inside a firm: under 3% in 2023, against about a quarter across the EU. Employers complain that they cannot find electricians, technicians and carers, but many say that training a beginner costs too much when a rival can hire the worker away afterwards.",
                                       "Employment law has played a part too. For years firms avoided giving young people permanent contracts, because dismissing a permanent worker was expensive. Temporary staff were the first to go in 2009 and again in 2020. A reform at the end of 2021 limited such contracts, and the share of young workers who have one has fallen, but it was still about 40% in 2024. Long periods without work early in life tend to lower a person's pay for many years."]),
              ('How far should a government go?', ["Since 2013 European Union governments have promised every young person a job, a training place or a course within four months of leaving school or losing work. Supporters of this Youth Guarantee want Spain to spend far more on it. The money would come back, they claim, in taxes paid and benefits saved. For them no other objective can come first while a quarter of the young are out of work.",
                                                "Others are more cautious. Spain's government debt is about as large as its yearly income. Schemes that pay firms to hire can be wasteful, because some would have taken on a young worker anyway and others let one go to make room for another who comes with a grant. The best help for the young, on this view, is an economy with low inflation and steady growth, in which firms want to hire without being paid to do so.",
                                                "There is also the question of what kind of unemployment it is. Where young people lack the skills that firms need, or live far from the jobs, more government spending may only push up the pay of workers who already have those skills. Spain has raised its minimum wage by about 60% since 2018. Unemployment has gone on falling, but some economists worry that beginners have become too expensive for small firms in the poorest regions."]),
              'Using the data in Extract A (Figure 1), calculate the ratio of the unemployment rate for those aged 15 to 24 to the rate for those aged 25 and over in 2025. Give your answer to two decimal places.',
              calc2('2.65 to 1', '24.9 ÷ 9.4 = 2.649', 'the right method with a slip in rounding; 0.38 (the wrong way round) scores 0'),
              'Explain how the data in Extract A show that much of the unemployment among young people may be structural.',
              ['Structural unemployment is caused by a mismatch between the skills or location of workers and the jobs available',
               'Figure 1: unemployment among those aged 25 and over fell from 23.8% in 2013 to 9.4% in 2025, so demand for labour has largely recovered',
               'But 24.9% of those aged 15 to 24 were still unemployed in 2025, after more than ten years in which it had been falling',
               'Figure 2: the rate was 37.1% in Extremadura but 15.1% in the Basque Country, so the jobs are not where many of the unemployed live: geographical immobility',
               'If lack of demand were the main cause, the two age groups and the regions would be closer together',
               'Good answers note a limit: the youth rate did fall by more than half from 2013, so a large part of it then was cyclical'],
              ('B', 'training a beginner costs too much', 'With the help of a diagram, explain how a government subsidy to employers who train young workers may reduce unemployment.'),
              ['Diagram: demand for young workers shifts right from D1 to D2 (or their cost to firms falls), so employment rises from Q1 to Q2; an AD/AS diagram with LRAS shifting right is also credited',
               'Beginners produce little at first, so their MRP is below the wage',
               'The subsidy lowers the cost to the firm, so it is worth employing more of them',
               'Market failure: firms train too few because others gain from trained workers (positive externality) ([[B:a rival can hire the worker away]])',
               'Training raises skills and later MRP, so workers can fill the vacancies ([[B:electricians, technicians and carers]])',
               "Structural unemployment and the natural rate fall; it avoids the lasting harm of early unemployment ([[B:lower a person's pay for many years]])",
               'Good answers link the subsidy to the decision of the firm and then to unemployment'],
              ('C', 'no other objective can come first', "Using the data in the extracts and your knowledge of economics, assess the view that reducing unemployment should be the government's most important macroeconomic objective."),
              ['Definitions: macroeconomic objectives, types of unemployment. Context: 24.9% of young people unemployed, but 9.4% of those aged 25 and over (Extract A)',
               'For: lost output inside the PPF; lower incomes and tax revenue, higher benefits; poverty and inequality',
               "Lasting harm to health and earnings ([[B:lower a person's pay for many years]]); hysteresis raises the natural rate",
               'Higher employment helps other objectives: growth and the budget ([[C:in taxes paid and benefits saved]])',
               'Against: extra demand may raise prices and pay and not jobs when skills are short (short-run Phillips curve)',
               'In the long run demand cannot keep unemployment below the natural rate (LRPC)',
               'High inflation would harm investment and competitiveness, and so jobs later. Spain cannot set its own interest rate or devalue',
               "Public finances: debt limits what can be spent ([[C:about as large as its yearly income]])",
               'Government failure: deadweight and displacement ([[C:another who comes with a grant]]); laws meant to protect workers may shut out the young ([[B:dismissing a permanent worker was expensive]])',
               'The type of unemployment matters: structural, so training, apprenticeships and help with moving are needed, not only more AD ([[C:live far from the jobs]])',
               'Supply-side policy for the young need not conflict with low inflation: it relieves shortages of skills',
               'Priorities change: in a recession jobs come first, in a boom inflation',
               "Examples: Germany and Switzerland, where apprenticeships keep youth unemployment low; the EU Youth Guarantee (2013); the UK's Future Jobs Fund (2009) and Kickstart (2020); Spain's own fall in youth unemployment from 55% to 25% as the economy recovered",
               'Evaluation: in Spain youth unemployment deserves priority because its costs last for decades, but mainly through supply-side measures, with inflation and debt kept under control',
               'An overall assessment of whether reducing unemployment should be the most important objective'],
              'Checked 24 Dec 2026: unemployment by age is the OECD series read from FRED (yearly averages); the regional rates for the last quarter of 2025 and the figures for early leaving, training in firms and temporary contracts are as listed by Wikipedia from official statistics. Debt and the rise in the minimum wage are from general knowledge, rounded.',
              facts='the OECD and Spanish and EU official statistics')
