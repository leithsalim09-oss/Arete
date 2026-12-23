"""Economic growth (spec 4.2.3.1).

Real shapes: Nov 2021 P3 MCQ 22 and 25, 2022 P3 MCQ 22 (39% right), 2023 P3 MCQ 11 (discounted by AQA), 2025 P3 MCQ 11, and the Paper 2
items on output gaps (2022 Q11), growth and living standards (2023 Q13 and Q14) and recession (2024 Q09). The February mock
bank already has the essay on output gaps and on growth against the environment, so the essays here ask other things."""
from topic import *

CA, EC, OG, CB, SI = ('Causes of economic growth', 'The economic cycle', 'Output gaps', 'Costs, benefits and sustainability', 'Shocks and instability')
p1 = lambda v: fmt(v, 1) + '%'
s1p = lambda v: fmt(v, 1, True) + '%'
bn = lambda v: ('−' if v < 0 else '') + '£%s billion' % num(abs(v))
XL, YL = 'Real national output', 'Price level'
def line(a, b, x0, x1): return [(x0, a + b * x0), (x1, a + b * x1)]
def ad(k, lab, **o): return (line(k, -1, max(8, k - 92), min(88, k - 8)), lab)
def sr(k, lab): return (line(k, 1, max(8, 8 - k), min(90, 92 - k)), lab)
def lr(x, lab): return ([(x, 0), (x, 92)], lab, -12, -6)
def asad(lines, guides, alt, pts=()): return sketch(lines, XL, YL, alt, guides=guides, pts=pts)

def register(B):
    T = Topic(B, 'Economic growth', 'eg')

    # =============================== CAUSES ===============================
    T.mc(CA, (1580, 'short-run against long-run growth'), 'AQA 2023 P2 Q13 (MCQ shape)', 'Which change is most likely to cause long-run economic growth?', 'More young people learning engineering', ['A cut in Bank Rate during a recession', 'A rise in consumer confidence', 'A temporary cut in VAT', 'A world cup that brings in tourists for a month'],
         'Long-run growth is an increase in what the economy is able to produce. Better skills raise the productivity of labour and shift LRAS to the right. The other changes raise demand, which uses existing capacity more fully but does not add to it.')
    f = asad([ad(80, 'AD₁'), ad(104, 'AD₂'), sr(0, 'SRAS'), lr(66, 'LRAS')], [(40, 40, 'Y₁', 'P₁'), (52, 52, 'Y₂', 'P₂')], 'AD/AS diagram: AD shifts right along SRAS, real output rises from Y1 to Y2, both below a vertical LRAS')
    T.mc(CA, (1590, 'reads short-run growth on AD/AS'), 'AQA 2023 P2 Q13 (MCQ shape)', 'Figure 1 shows a change in an economy.\n\nWhat does the move from Y₁ to Y₂ show?', 'Short-run growth, using spare capacity', ['Long-run growth, using new capacity', 'Long-run growth, with a fall in demand', 'Short-run growth, beyond normal capacity', 'Short-run growth, caused by lower costs'],
         'LRAS has not moved, so the economy cannot permanently produce more than before. AD has risen and output has moved closer to LRAS, so some idle resources are now in use. Lower costs would have moved SRAS and reduced the price level.', f)
    T.mc(CA, (1620, 'investment on both sides'), 'AQA 2022 P2 Q13 (MCQ shape)', 'Why can investment raise both short-run and long-run growth?', 'It is part of aggregate demand and adds to the capital stock', ['It is a withdrawal now and an injection later', 'It is always paid for by the government', 'It lowers consumption now and in the future', 'It raises the price level now and in the future'],
         'Spending on machines and buildings is demand for the output of other firms at once. When they are finished, workers have more and better equipment, so LRAS shifts right. Investment that only replaces worn-out machines adds less to capacity.')
    T.mc(CA, (1640, 'net investment'), 'AQA 2023 P2 Q13 (MCQ shape)', 'In one year a country\'s firms spend £90 billion on new capital, and £100 billion worth of old capital wears out. Other things being equal, what happens to the country\'s productive capacity?', 'It falls, because the capital stock is smaller', ['It does not change, because old capital has been replaced', 'It falls, because investment reduces aggregate demand', 'It rises, because new capital is always better', 'It rises, because investment is positive'],
         'Net investment is 90 − 100 = −£10 billion. A country has to invest enough to replace what wears out before it can add to its capital stock. New capital may embody better technology, but the question holds other things equal.')
    T.num(CA, (1650, 'compound growth over three years'), 'Nov 2021 P3 MCQ 25 (shape)', 'A country\'s potential output is £600 billion and grows by 2.5% a year.\n\nTo the nearest billion, what will it be in three years\' time?', F(600) * F(1025, 1000) ** 3, [645, 615, 630, 675], lambda v: '£%s billion' % num(int(round(float(v)))),
          '600 × 1.025 × 1.025 × 1.025 = 646.1, so £646 billion. Adding 7.5% gives £645 billion, because it leaves out growth on the growth of earlier years. The gap between the two methods becomes large over decades.')
    T.mc(CA, (1610, 'demand-side causes in an open economy'), 'AQA 2023 P2 Q13 (MCQ shape)', 'A small country that sells most of its output abroad has a year of very fast growth, although its workforce and capital have hardly changed. What is the most likely cause?', 'Its main customers\' incomes rose quickly', ['Its currency rose sharply', 'Its government raised income tax', 'Its households decided to save more', 'Its natural rate of unemployment rose'],
         'When incomes abroad rise, export demand grows and so does AD. A stronger currency, higher taxes and more saving would all reduce AD. The growth can last only until the country runs out of spare capacity.')
    T.num(CA, (1720, 'labour input and productivity combined by multiplying'), 'AQA 2023 P3 MCQ 11 (shape)', 'Over ten years the number of hours worked in a country rises by 8% and output per hour rises by 15%.\n\nTo one decimal place, what is the growth in total output?', (F(108 * 115, 10000) - 1) * 100, [23, 7, F(65, 10), 120], p1,
          '1.08 × 1.15 = 1.242, a rise of 24.2%. Adding gives 23%, which misses the extra output of the additional hours. Growth has only two sources, more work or more output from each hour. When the workforce stops growing, only the second is left.')
    T.mc(CA, (1670, 'institutions as a source of growth'), 'AQA 2023 P2 Q13 (MCQ shape)', 'Two countries have similar resources and populations. In one, courts are honest and contracts are kept. In the other, officials often seize successful firms. Why is long-run growth likely to be faster in the first?', 'Firms expect to keep the rewards of investment', ['Firms do not have to compete with each other', 'Households save less of their income', 'Its government collects no taxes', 'Its workers are paid less'],
         'Investment pays off years later, so it depends on trust in property rights and the law. Where a successful firm may be taken away, few people take risks or develop new products. Honest courts do not remove competition or taxes.')
    T.num(CA, (1930, 'when one compounding path overtakes another: needs repeated division or trial, and adding growth rates gives a listed wrong answer'), 'AQA 2023 P3 MCQ 11 (shape)', 'Real GDP is $800 billion in Country A and $1 000 billion in Country B. A grows by 5% a year and B by 2% a year.\n\nAfter how many full years will A\'s real GDP first be larger than B\'s?', 8, [5, 7, 9, 13], lambda v: '%s years' % num(v),
          'A closes the gap by a factor of 1.05 ÷ 1.02 = 1.0294 each year, and it needs 1 000 ÷ 800 = 1.25. After 7 years the factor is 1.225, and after 8 it is 1.261. So A leads after 8 years. Dividing the gap of 25% by the difference of 3% gives 8.3, or 9 full years, because it ignores compounding.')

    # =============================== THE CYCLE ===============================
    T.mc(EC, (1560, 'definition of recession used in the UK'), 'AQA 2024 P2 Q09 (MCQ shape)', 'In the UK a recession is usually defined as', 'two quarters in a row in which real GDP falls', ['a year in which growth is below its trend', 'any quarter in which unemployment rises', 'two quarters in a row in which the price level falls', 'two years in a row in which the government has a budget deficit'],
         'Real GDP has to be falling and not only growing slowly. When growth drops from 3% to 1%, output is still rising. Unemployment usually rises in a recession, but it is a result and not the definition.')
    T.num(EC, (1660, 'applies the definition to data with a single negative quarter as a trap'), 'AQA 2025 P3 MCQ 11 (shape)', 'The table shows the growth of real GDP in each quarter (%).\n\n' + tab(['Quarter', '1', '2', '3', '4', '5', '6', '7', '8'], ['Growth', '0.4', '−0.2', '0.1', '−0.3', '−0.4', '−0.1', '0.5', '0.2']) + '\n\nHow many quarters did the recession last?', 3, [1, 2, 4, 5], lambda v: num(v),
          'Real GDP fell in quarters 4, 5 and 6: three quarters in a row. The fall in quarter 2 was followed by a rise, so it was not a recession. In quarter 7 output was rising again, though still below its level in quarter 3.')
    T.mc(EC, (1740, '2022 P3 Q22 twin: 39% right'), 'AQA 2022 P3 MCQ 22', 'Which combination is most likely in an economy at the peak of a boom?', 'Rising imports, many vacancies and rising inflation', ['Falling imports, few vacancies and falling inflation', 'Falling imports, many vacancies and rising inflation', 'Rising imports, few vacancies and rising inflation', 'Rising imports, many vacancies and falling inflation'],
         'High incomes draw in imports, and firms have trouble finding workers, so vacancies are high. Shortages push up wages and prices. Only 39% got the 2022 question right. Many expected imports to fall because home output is high.')
    T.mc(EC, (1660, 'lagging indicator'), 'AQA 2025 P3 MCQ 11 (shape)', 'Real GDP starts to grow again after a recession, but unemployment goes on rising for some months. Which is the best explanation?', 'Firms use their existing workers more fully before they hire', ['Firms hire new workers as soon as sales stop falling', 'More workers retire when the economy recovers', 'The recession has not yet ended', 'Unemployment rises whenever output rises'],
         'At first firms are not sure that the recovery will last. They give their staff more hours and use idle machines. Only later do they take on more people. For this reason unemployment is called a lagging indicator.')
    cyc = lambda x: 26 + 0.5 * x + 17 * __import__('math').sin(x * 6.283 / 72 - 0.6)
    pts = [(x, cyc(x), l, dx, dy) for x, l, dx, dy in ((14, 'A', -12, -4), (26, 'B', 0, -8), (40, 'C', 10, -6), (58, 'D', 0, 16))]
    f = sketch([(curve(cyc, 3, 88), 'Actual'), ([(3, 27.5), (88, 70)], 'Trend')], 'Time', 'Real GDP', 'Economic cycle: actual real GDP moves in waves around a rising trend line. A is on the way up, B just below the peak, C on the way down and above trend, D in the trough below trend', pts=pts)
    T.mc(EC, (1820, '2025 P3 Q11 twin (just over 25% right): needs both the direction of change and the position against trend'), 'AQA 2025 P3 MCQ 11', 'Figure 1 shows actual and trend real GDP over time.\n\nAt which point is unemployment most likely to be rising although there is still a positive output gap?', 'C', ['A', 'B', 'D'],
         'Unemployment depends on whether output is rising or falling, and the output gap on whether it is above or below trend. At C output is above trend, so the gap is positive, but it is falling. At A and B output is still rising. At D the gap is negative.', f)
    T.mc(EC, (1640, 'automatic effect on the budget'), 'AQA 2024 P2 Q09 (MCQ shape)', 'What usually happens to a government\'s budget balance in a recession, if it does not change its policy?', 'It worsens, as tax revenue falls and benefits rise', ['It improves, as fewer people use public services', 'It improves, as interest rates fall', 'It does not change, as policy is the same', 'It worsens, as tax rates rise'],
         'Incomes, profits and spending fall, and all of them are taxed. More people claim benefits. These automatic stabilisers support demand without any decision by ministers. The deficit shrinks again when output recovers.')
    T.mc(EC, (1650, 'recovery against boom'), 'AQA 2022 P3 MCQ 22 (shape)', 'Real GDP is growing by 3% a year. Unemployment is falling but is still high, and inflation is low and stable. Which phase of the economic cycle does this describe?', 'Recovery', ['Boom', 'Peak', 'Recession', 'Trough'],
         'Output is growing, so it is not a recession, but high unemployment and stable inflation show that there is still spare capacity. In a boom unemployment would be low and inflation rising. The trough is the turning point where output stops falling.')
    T.mc(EC, (1670, 'which spending is most cyclical'), 'AQA 2024 P2 Q09 (MCQ shape)', 'Which firm\'s sales are likely to change most over the economic cycle?', 'A maker of cranes for building sites', ['A maker of bread', 'A maker of heart pills', 'A supplier of water to homes', 'A supermarket that sells basic foods'],
         'Investment can be put off, and firms do not need more cranes when construction is falling. Households go on buying bread, water and medicine whatever their income, as income elasticity is low. This is why regions that make capital goods suffer most in a recession.')
    T.num(EC, (1920, 'actual and trend paths compounded over four years; the return to the old level comes two years before the return to trend'), 'AQA 2023 P3 MCQ 11 (shape)', 'At the end of 2023 a country\'s real GDP is equal to its trend level. Trend growth is 2% a year. Real GDP falls by 3% in 2024 and then grows by 4% a year.\n\nIn which year does real GDP first get back to its trend level?', 2027, [2025, 2026, 2028], lambda v: str(int(v)),
          'With 2023 = 100, actual GDP is 97.0, 100.9, 104.9 and 109.1 at the end of 2024 to 2027. The trend is 102.0, 104.0, 106.1 and 108.2. Actual output passes its old level in 2025 but passes the trend only in 2027. The output lost in between is never produced.')

    # =============================== OUTPUT GAPS ===============================
    T.mc(OG, (1570, 'definition: 2022 P2 Q11 confusion'), 'AQA 2022 P2 Q11 (MCQ shape)', 'A negative output gap exists when', 'actual output is below potential output', ['a country\'s imports are greater than its exports', 'actual output is above potential output', 'government spending is greater than tax revenue', 'real GDP is falling'],
         'The gap compares what is produced with what could be produced at normal capacity. Output can be rising while the gap is still negative, as in a recovery. Examiners in 2022 found answers that confused output gaps with trade or budget deficits.')
    T.num(OG, (1690, 'Nov 2021 P3 Q25 twin'), 'Nov 2021 P3 MCQ 25', 'At the start of a year actual and potential output are both £400 billion. During the year potential output grows by 3% and actual output by 1.5%.\n\nWhat is the output gap at the end of the year?', -6, [6, -12, -18, F(-15, 10)], lambda v: ('+' if v > 0 else '−') + '£%s billion' % num(abs(v)),
          'Potential output is 400 × 1.03 = £412 billion and actual output 400 × 1.015 = £406 billion. The gap is 406 − 412 = −£6 billion. Output has risen, but more slowly than it could have done.')
    T.num(OG, (1680, 'gap as a percentage of potential'), 'Nov 2021 P3 MCQ 25 (shape)', 'A country\'s actual output is £1 560 billion and its potential output is £1 600 billion.\n\nTo one decimal place, what is its output gap as a percentage of potential output?', F(-40, 1600) * 100, [F(40, 1600) * 100, F(-40, 1560) * 100, F(-40, 10), F(975, 10)], s1p,
          '(1 560 − 1 600) ÷ 1 600 × 100 = −2.5%. The gap is measured against what the economy could produce. Dividing by actual output gives −2.6%. The minus sign shows that there is spare capacity.')
    T.mc(OG, (1770, '2023 P3 Q11 idea with a clearer margin: compares two growth paths'), 'AQA 2023 P3 MCQ 11', 'An economy begins with no output gap. Its trend rate of growth is 3% a year. Real GDP grows by 1% in the first year and by 4% in the second. What is its output gap?', 'Negative at the end of both years', ['Negative and then positive', 'Negative and then zero', 'Positive at the end of both years', 'Zero and then positive'],
         'Trend output goes from 100 to 103.0 and 106.1. Actual output goes from 100 to 101.0 and 105.0, which is below trend both times. Growth above trend in the second year makes the gap smaller but does not close it. The usual error is to compare only the growth rates of the second year.')
    f = asad([ad(118, 'AD'), sr(0, 'SRAS'), lr(46, 'LRAS')], [(59, 59, 'Y₁', 'P₁')], 'AD/AS diagram: AD and SRAS cross at output Y1, to the right of a vertical LRAS')
    T.mc(OG, (1650, 'positive gap on AD/AS'), 'AQA 2022 P2 Q11 (MCQ shape)', 'Figure 1 shows an economy producing at Y₁.\n\nWhat is most likely to happen next, if the government does nothing?', 'Wages rise and SRAS shifts to the left', ['Unemployment rises and AD shifts to the right', 'Wages fall and SRAS shifts to the right', 'Wages rise and LRAS shifts to the left', 'Wages rise and SRAS shifts to the right'],
         'Y₁ is to the right of LRAS, so there is a positive output gap. Firms are short of workers and bid up pay. Costs rise, SRAS shifts left, and output returns to its normal level at a higher price level.', f)
    T.mc(OG, (1620, 'evidence for a positive gap'), 'AQA 2022 P2 Q11 (MCQ shape)', 'Which evidence suggests that an economy has a positive output gap?', 'Firms report long overtime hours and shortages of staff', ['Banks have more cash than borrowers want', 'Many factories have closed for part of the week', 'Pay is growing more slowly than prices', 'Unemployment is above its natural rate'],
         'Output can go above its normal level for a time if people work extra hours and machines are not stopped for repairs. This cannot last. Closed factories and high unemployment are signs of spare capacity.')
    T.mc(OG, (1660, 'why gaps are hard to measure'), 'AQA 2022 P2 Q11 (MCQ shape)', 'Why do economists often disagree about the size of an output gap?', 'Potential output cannot be observed directly', ['Actual output is never measured', 'Potential output is set by the government', 'Potential output never changes', 'Real GDP does not take account of prices'],
         'Nobody can see how much an economy could produce at normal capacity. It has to be estimated from unemployment, surveys and past trends. Figures for GDP are revised too. If a central bank misjudges the gap, it may set the wrong interest rate.')
    T.mc(OG, (1680, 'Nov 2021 P3 Q22 idea: policy and the gap'), 'Nov 2021 P3 MCQ 22 (shape)', 'An economy moves from a negative to a positive output gap. Which combination of changes could have caused this?', 'A higher marginal propensity to consume and a weaker currency', ['A higher marginal propensity to consume and a stronger currency', 'A higher marginal propensity to save and a weaker currency', 'A lower marginal propensity to consume and higher taxes', 'Lower exports and higher Bank Rate'],
         'AD has to rise faster than potential output. If people spend more of each extra pound, the multiplier is larger. A weaker currency raises net exports. In every other option at least one change reduces demand.')
    T.num(OG, (1930, 'builds potential output from labour force, natural rate and productivity, then a % gap: four steps, no paper gives this many'), 'Nov 2021 P3 MCQ 25 (shape)', 'A country has a labour force of 20 million. Its natural rate of unemployment is 5%, and at normal capacity each worker produces £50 000 a year. This year unemployment is 8% and each worker produces £49 000.\n\nTo one decimal place, what is the output gap as a percentage of potential output?', (F(92 * 49, 95 * 50) - 1) * 100, [-3, -2, F(-98, 10), F(51, 10), F(-32, 10)], s1p,
          'Potential: 19 million × £50 000 = £950 billion. Actual: 18.4 million × £49 000 = £901.6 billion. The gap is −48.4 ÷ 950 × 100 = −5.1%. The 5% who are unemployed at the natural rate are not spare capacity. Using the whole labour force of 20 million gives a potential of £1 000 billion and −9.8%.')

    # =============================== COSTS, BENEFITS, SUSTAINABILITY ===============================
    T.mc(CB, (1570, 'fiscal benefit of growth'), 'AQA 2023 P2 Q14 (MCQ shape)', 'How can economic growth help a government to improve public services without raising tax rates?', 'Tax revenue rises as incomes and spending rise', ['Fewer people need schools when incomes rise', 'The government can borrow without paying interest', 'The national debt falls by the same amount as growth', 'Wages in public services fall when the economy grows'],
         'When people earn and spend more, revenue from income tax and VAT rises even though the rates are the same. Spending on unemployment benefits also falls. This is sometimes called a fiscal dividend. Public sector pay usually rises with growth, which uses up part of it.')
    T.mc(CB, (1580, 'definition of sustainable growth'), 'AQA 2023 P2 Q14 (MCQ shape)', 'Growth is sustainable if it', 'does not reduce the ability of future generations to meet their needs', ['is faster than the growth of other countries', 'is the same in every year', 'raises real GDP by at least 2% a year', 'uses no natural resources at all'],
         'Growth that uses up fish, soil or a stable climate leaves people in the future worse off. Sustainable growth can use resources, as long as they are renewed, replaced or used more efficiently. The term is also used for growth that does not end in inflation or a debt crisis.')
    T.mc(CB, (1620, 'cost of growth as external cost'), 'AQA 2023 P2 Q14 (MCQ shape)', 'A country\'s factories double their output, and its rivers become too dirty to swim in. Why may real GDP overstate the improvement in living standards?', 'The damage to the rivers is not deducted from GDP', ['GDP counts only services', 'GDP falls when a river is polluted', 'Real GDP does not take account of rising prices', 'The extra factory output is not part of GDP'],
         'The pollution is an external cost that nobody pays for, so it does not appear in the figures. If the rivers are later cleaned, the money spent on it is even added to GDP. Real GDP does take account of prices.')
    T.num(CB, (1700, 'mean growth hides distribution: works out the overall rate from two groups'), 'AQA 2023 P2 Q14 (MCQ shape)', 'The richest fifth of a country\'s households receive 45% of total income. In one year their income rises by 8%, and the income of all other households does not change.\n\nWhat is the growth of total income?', F(36, 10), [8, 4, F(16, 10), F(44, 10)], p1,
          '45% of income grows by 8%: 0.45 × 8 = 3.6%. Total and mean income rise by 3.6% although four households in five have gained nothing. Taking a fifth of 8% gives 1.6%, but the group\'s share of income matters here and not its share of the population.')
    T.num(CB, (1720, 'renewable resource used faster than it grows: two steps in the right order'), 'AQA 2023 P2 Q14 (MCQ shape)', 'A sea holds 400 000 tonnes of fish. Each year the stock grows by 10%, and then 50 000 tonnes are caught.\n\nHow many tonnes are left after two years?', 379000, [380000, 390000, 340000, 384000], lambda v: '%s tonnes' % num(v),
          'Year 1: 400 000 × 1.10 − 50 000 = 390 000. Year 2: 390 000 × 1.10 − 50 000 = 379 000. The catch is greater than the natural growth, so the stock shrinks, and it shrinks faster each year. A catch of 40 000 tonnes would be sustainable.')
    T.num(CB, (1730, 'growth and efficiency multiplied'), 'AQA 2023 P3 MCQ 11 (shape)', 'In one year real GDP grows by 5% and the emissions produced for each pound of GDP fall by 3%.\n\nTo two decimal places, what is the change in total emissions?', (F(105 * 97, 10000) - 1) * 100, [2, 8, F(-3), F(-185, 100)], lambda v: fmt(v, 2, True) + '%',
          '1.05 × 0.97 = 1.0185, so emissions rise by 1.85%. Production has become cleaner, but the growth of output is larger. Emissions fall only when the gain in efficiency is greater than the growth of output.')
    T.mc(CB, (1640, 'opportunity cost of growth'), 'Spec 4.2.3.1 (MCQ shape)', 'An economy at full employment decides to grow faster by building more machines. What is the opportunity cost in the short run?', 'Fewer consumer goods now', ['Fewer consumer goods in the long run', 'Fewer machines in the future', 'Higher unemployment now', 'Lower productivity in the future'],
         'With all resources in use, more capital goods means fewer consumer goods today: a move along the production possibility boundary. The reward is a boundary further out in the future. If there were unemployed resources, the cost would be smaller or zero.')
    T.mc(CB, (1650, 'benefit is conditional: growth and employment'), 'AQA 2023 P2 Q14 (MCQ shape)', 'Real GDP in a country grows by 2% and output per worker by 3%. What happens to employment?', 'It falls, because fewer workers are needed', ['It does not change, because output has grown', 'It rises by about 1%', 'It rises by about 2%', 'It rises by about 5%'],
         'Employment changes by about 2% − 3% = −1%. Growth creates jobs only when output grows faster than productivity. "Jobless growth" may raise average incomes and still leave some people worse off.')
    T.num(CB, (1920, 'the improvement in efficiency needed for a target: ratio of two changed levels, where every simple addition is a listed trap'), 'AQA 2023 P3 MCQ 11 (shape)', 'A country wants its total emissions to be 40% lower in ten years\' time, while its real GDP grows by 25% over the same period.\n\nBy how much must emissions per pound of GDP fall?', (1 - F(60, 125)) * 100, [40, 65, 15, 32], lambda v: num(v) + '%',
          'With both at 100 now, emissions must be 60 and GDP will be 125. Emissions per pound go from 1 to 60 ÷ 125 = 0.48, a fall of 52%. Adding 40 and 25 gives 65%. The faster the economy grows, the more efficient it has to become, which is the heart of the debate about green growth.')

    # =============================== SHOCKS ===============================
    T.mc(SI, (1570, 'supply shock'), 'AQA 2024 P2 Q09 (MCQ shape)', 'Which one of the following is a negative supply-side shock?', 'A flood that destroys factories and roads', ['A collapse in share prices that worries households', 'A discovery of cheap natural gas', 'A recession in the country\'s main export market', 'A sudden rise in Bank Rate'],
         'The flood reduces the capital stock and raises costs, so less can be produced at each price level. Falling share prices, weaker exports and a higher Bank Rate reduce demand. The discovery of gas is a supply shock too, but a positive one.')
    T.mc(SI, (1600, 'animal spirits'), 'Spec 4.2.3.1 (MCQ shape)', 'Keynes wrote that investment depends on "animal spirits". What did he mean?', 'Decisions are often driven by waves of confidence or fear', ['Firms copy the methods of farmers', 'Firms invest only when interest rates fall', 'Investment depends only on last year\'s profit', 'Managers work out the exact return on every project'],
         'The return on a project over twenty years cannot be known, so optimism and pessimism matter. When many firms lose confidence together, investment falls and causes the slump that they were afraid of. This helps to explain why investment is so unstable.')
    T.mc(SI, (1610, 'herding, a term to recognise'), 'Spec 4.2.3.1 (MCQ shape)', 'Many people buy shares in a new technology only because their friends have done so and made money. Economists call this', 'herding', ['anchoring', 'moral hazard', 'price discrimination', 'the wealth effect'],
         'People copy the group and do not study what the shares are worth. Buying pushes the price up, which attracts more buyers. The same behaviour works in reverse when people begin to sell, so herding makes both booms and crashes larger.')
    T.mc(SI, (1620, 'asset price bubble'), 'AQA 2024 P2 Q14 (MCQ shape)', 'What is the best evidence that house prices in a city are a bubble?', 'Prices have doubled while rents and incomes have hardly changed', ['Prices have risen because the population has grown quickly', 'Prices have risen in line with incomes for many years', 'Prices fell last year after a rise in interest rates', 'Prices have risen because planning rules limit new building'],
         'In a bubble the price rises far above what the asset is worth from the income or use that it gives. People buy because they expect to sell for more. Growing numbers of people, higher incomes or limited supply are reasons why a higher price may last.')
    T.mc(SI, (1660, 'debt as an amplifier'), 'AQA 2024 P2 Q09 (MCQ shape)', 'Why is a recession likely to be deeper if households have large debts when it begins?', 'They cut spending sharply to keep up repayments', ['Banks are obliged to cancel the debts', 'Debts reduce the marginal propensity to save', 'Households with debts gain when unemployment rises', 'The real value of debts falls in a recession'],
         'When income falls the repayments stay the same, so nearly all of the loss has to come from spending. Some families cannot pay, banks lose money and lend less. A given shock to demand is made larger by debt.')
    T.num(SI, (1690, 'leverage: loss as a share of own money'), 'Spec 4.2.3.1 (MCQ shape)', 'An investor buys a flat for £200 000, using £20 000 of their own money and a loan of £180 000. The price of the flat falls by 8%.\n\nWhat percentage of their own money has the investor lost?', 80, [8, 72, 10, 92], lambda v: num(v) + '%',
          'The price falls by £16 000. The loan has not changed, so the whole loss falls on the investor: 16 000 ÷ 20 000 × 100 = 80%. If the price had risen by 8%, they would have gained 80%. This is why cheap credit makes speculation attractive and dangerous.')
    T.mc(SI, (1680, 'separates demand from supply shocks with output and inflation'), 'AQA 2024 P2 Q09 (MCQ shape)', 'Real GDP growth in a country falls from 3% to −2%, and inflation falls from 4% to 1%. What kind of shock is the most likely cause?', 'A negative demand-side shock', ['A negative supply-side shock', 'A positive demand-side shock', 'A positive supply-side shock'],
         'Output and inflation fell together, so AD must have shifted left. A negative supply shock lowers output but raises inflation. A positive supply shock lowers inflation and raises output.')
    T.mc(SI, (1650, 'positive feedback in credit booms'), 'Spec 4.2.3.1 (MCQ shape)', 'House prices rise, so banks regard loans on houses as safe and lend more. Why does this make the economy less stable?', 'The extra lending pushes house prices up again', ['Banks run out of customers with houses', 'Rising prices always reduce the demand for houses', 'The extra lending reduces consumption', 'The extra lending lowers house prices at once'],
         'Lending raises prices, and higher prices encourage more lending. The process feeds itself until something breaks it, such as higher interest rates. Then it runs backwards: prices fall, banks lend less, and prices fall further. Regulators limit such lending for this reason.')
    T.num(SI, (1950, 'the correction needed to bring a price back to its first ratio with rents: four plausible routes, only one right'), 'Spec 4.2.3.1 (MCQ shape)', 'House prices in a city rise by 15% a year for three years, and rents by 3% a year.\n\nTo one decimal place, by what percentage would house prices then have to fall to return to their original ratio to rents, if rents stay the same?', (1 - (F(103, 115)) ** 3) * 100, [36, (F(115, 103) ** 3 - 1) * 100, (1 - F(100, 115) ** 3) * 100, F(104, 10)], p1,
          'Prices are 1.15³ = 1.521 times and rents 1.03³ = 1.093 times their first level. For the old ratio prices must be 1.093 ÷ 1.521 = 0.7185 of their present level, a fall of 28.2%. The ratio has risen by 39.2%, but a smaller percentage fall undoes it, because it is taken from a higher level. A fall of 34.2% would bring prices back to where they began.')

    # =============================== EXTRACT A PAIRS ===============================
    f = chart('Investment as a percentage of GDP in two countries, 2005 to 2025', list(range(2005, 2030, 5)), [('Bardia', [F(x) for x in (18, 22, 27, 29, 30)]), ('Corvina', [F(x) for x in (21, 19, 18, 16, 17)])], '% of GDP', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 2), (1, 2)])
    T.pair(CA, (1700, '01 % change from an index table; 02 link from investment to growth with a second factor in the data'), 'AQA 2024 P2 Q05–Q06', 'Bardia builds',
           [table('Table 1: The two countries', ['Measure', 'Bardia', 'Corvina'], [['GDP 2005 ($bn)', 240, 310], ['GDP 2025 ($bn)', 562, 417], ['Patents 2025', '9 400', '2 100']], source='Source: Areté illustrative data (GDP at constant prices)')], f,
           'Using the data in Extract A (Table 1), calculate the percentage change in the real GDP of Bardia between 2005 and 2025. Give your answer to one decimal place.',
           calc2(chg(240, 562), '(562 − 240) ÷ 240 × 100 = %s%%' % fmt(pct(F(240), F(562)), 2, True), 'the right method with a slip in rounding, or no % sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that investment may be a cause of long-run economic growth.',
           ['Investment is spending on new capital. It raises the capital stock and productivity, so LRAS shifts right',
            'Figure 1: investment in Bardia rose from 18% of GDP in 2005 to 30% in 2025, while in Corvina it fell from 21% to 17%',
            'Table 1: real GDP grew by 134% in Bardia but by only 35% in Corvina',
            'So the country that invested more, and raised its investment, grew much faster over a long period',
            'Patents (9 400 against 2 100) suggest that new capital also brought new technology',
            'Good answers use both countries and note that fast growth may itself encourage firms to invest'])
    qs = ['Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'Q6', 'Q7', 'Q8']
    f = chart('Real GDP of one country in eight quarters (index, first quarter = 100)', qs, [('Real GDP', [F(x, 10) for x in (1000, 1008, 1013, 996, 971, 958, 967, 981)])], 'Index (Q1 = 100)', ymin=94, fmt_=lambda v: '%.1f' % v, show=[(0, 2), (0, 5)])
    T.pair(EC, (1710, '01 peak to trough, where the peak has to be found; 02 indicators over the cycle'), 'AQA 2024 P2 Q05–Q06', 'Two years in eight quarters',
           [table('Table 1: The same country', ['Quarter', 'Jobless (%)', 'Inflation (%)', 'Car sales (000)'], [['Q3', '4.1', '3.8', 212], ['Q6', '6.6', '1.5', 148], ['Q8', '6.9', '1.3', 171]])], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in real GDP from its highest to its lowest level. Give your answer to one decimal place.',
           calc2(chg(F(1013), F(958)), '(95.8 − 101.3) ÷ 101.3 × 100 = %s%%' % fmt(pct(F(1013), F(958)), 2, True), 'the right method with a slip in rounding or no minus sign; −5.5 (index points) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the economy went through a recession and began to recover.',
           ['A recession is usually defined as two or more quarters in a row of falling real GDP',
            'Figure 1: real GDP fell in quarters 4, 5 and 6, from 101.3 to 95.8',
            'Table 1: over the same time unemployment rose from 4.1% to 6.6%, inflation fell from 3.8% to 1.5% and car sales fell by 30%',
            'In quarters 7 and 8 real GDP rose, to 98.1, and car sales recovered to 171 000: a recovery',
            'Unemployment was still rising in Q8 (6.9%), because it lags behind output',
            'Good answers use the definition and explain why one indicator moves later than the others'])
    y7 = list(range(2019, 2026))
    act = [F(x) for x in (802, 771, 806, 845, 878, 884, 891)]; pot = [F(x) for x in (800, 814, 828, 841, 854, 868, 882)]
    f = chart('Actual and potential output in one country, 2019 to 2025 (£ billion)', y7, [('Actual', act), ('Potential', pot)], '£ billion', ymin=740, fmt_=lambda v: '%d' % v, show=[(0, 1), (1, 1), (0, 4), (1, 4)])
    T.pair(OG, (1720, '01 gap as % of potential, with a sign; 02 the positive gap that 2022 answers confused with other balances'), 'AQA 2022 P2 Q11 (data shape)', 'Running hot',
           [table('Table 1: The same country', ['Year', 'Jobless (%)', 'Pay growth (%)', 'Inflation (%)'], [['2020', '7.4', '1.1', '0.7'], ['2023', '3.3', '6.4', '5.2'], ['2025', '3.9', '4.3', '3.1']])], f,
           'Using the data in Extract A (Figure 1), calculate the output gap in 2020 as a percentage of potential output. Give your answer to one decimal place.',
           calc2(chg(814, 771), '(771 − 814) ÷ 814 × 100 = %s%%' % fmt(pct(F(814), F(771)), 2, True), 'the right method with a slip in rounding or no minus sign; −5.6 (divided by actual output) earns 1 mark'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the economy had a positive output gap in 2023.',
           ['A positive output gap exists when actual output is above potential output',
            'Figure 1: in 2023 actual output was £878 billion and potential output £854 billion, a gap of +£24 billion (2.8%)',
            'Table 1: unemployment was only 3.3%, down from 7.4% in 2020, so firms were short of workers',
            'Pay growth rose from 1.1% to 6.4%, as firms competed for staff',
            'Inflation went from 0.7% to 5.2%: demand was greater than normal capacity',
            'Good answers link each indicator to the shortage of resources, and note that by 2025 the gap was smaller and inflation was falling'])
    f = chart('Real GDP and carbon emissions in one country, 2000 to 2025 (index, 2000 = 100)', list(range(2000, 2030, 5)), [('Real GDP', [F(x) for x in (100, 114, 121, 135, 142, 156)]), ('Carbon emissions', [F(x) for x in (100, 98, 87, 76, 61, 55)])], 'Index (2000 = 100)', ymin=40, fmt_=lambda v: '%d' % v)
    T.pair(CB, (1900, '01 emissions per unit of output as a ratio of indices, then a change: few got full marks on the 2024 P1 index item; 02 sustainability with missing evidence to spot'), 'AQA 2023 P2 Q14 (data shape)', 'More from less',
           [table('Table 1: The same country', ['Year', 'Renewables (% of power)', 'Imported goods (% of GDP)', 'Forest (million ha)'], [['2000', 4, 17, '3.1'], ['2025', 47, 26, '3.6']])], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in carbon emissions per unit of real GDP between 2000 and 2025. Give your answer to one decimal place.',
           calc2(s1p((F(55, 156) - 1) * 100), '55 ÷ 156 = %s, a change of %s%%' % (fmt(F(55, 156), 4), fmt((F(55, 156) - 1) * 100, 2, True)), 'the right method with a slip in rounding or no minus sign; −45% (total emissions) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that growth in this country may have become more sustainable.',
           ['Sustainable growth meets the needs of people today without harming the ability of future generations to meet theirs',
            'Figure 1: real GDP rose by 56% from 2000 to 2025 while carbon emissions fell by 45%, so the two are no longer linked',
            'Table 1: renewable sources went from 4% to 47% of power, so growth depends less on fuels that will run out',
            'The area of forest grew from 3.1 to 3.6 million hectares, which stores carbon and protects other species',
            'So each pound of output does much less damage than before',
            'Good answers notice that imported goods rose from 17% to 26% of GDP, so some emissions may only have moved abroad'])

    # =============================== NINE-MARKERS ===============================
    T.nine(CA, (1700, 'long-run growth on AD/AS or a PPB: 2023 P2 Q13 in short form'), 'AQA 2023 P2 Q13 (9-mark shape)', 'The cable under the sea',
           '''Until 2019 the islands of Tarrow had one slow telephone line to the rest of the world. Now they have a cable that can carry a million films at once. Doctors read scans for hospitals abroad, and a school teaches coding to farmers' children.
           'My father could sell his fish to one buyer on the quay,' says a boat owner. 'I sell mine in an online auction before I have landed them.' Output per worker has risen by a quarter.''',
           'Output per worker has risen by a quarter', 'With the help of a diagram, explain how investment in infrastructure may cause long-run economic growth.',
           'LRAS shifts right from LRAS1 to LRAS2: potential output rises from Y1 to Y2 (a PPB that shifts outwards is also credited)',
           ['Long-run growth is an increase in the productive capacity of the economy',
            'Infrastructure is capital that every firm uses, so it raises the productivity of workers and of other capital ([[Output per worker has risen by a quarter]])',
            'Costs fall: information and transport are cheaper and markets work better ([[an online auction before I have landed them]])',
            'New industries become possible ([[Doctors read scans for hospitals abroad]])',
            'It encourages private investment and training ([[teaches coding]])',
            'LRAS shifts right (diagram): higher output with less pressure on prices',
            'The building work also raises AD in the short run',
            'Good answers explain why capacity rises and do not only say that investment is part of AD'])
    T.nine(SI, (1780, 'asset prices to AD: spec 4.2.3.1 instability, not tested in this form'), 'AQA 2024 P2 Q09 (9-mark shape)', 'The street of empty flats',
           '''Three years ago people in Port Sella queued all night to buy flats that had not been built. Taxi drivers owned four. Banks lent the whole price and asked few questions.
           In March the price of a flat fell for the first time. By June it had halved, and half the cranes had left the city. Restaurants that were full of builders and estate agents are closing, and the two largest banks have stopped lending to anyone.''',
           'By June it had halved', 'With the help of a diagram, explain how the bursting of an asset price bubble may cause a recession.',
           'AD shifts left from AD1 to AD2: real output falls from Y1 to Y2 and the price level falls from P1 to P2',
           ['A bubble: the price of an asset is pushed far above its real worth by speculation ([[queued all night to buy flats]])',
            'When prices fall, owners feel poorer and spend less: negative wealth effect on consumption',
            'Those who borrowed owe more than the flat is worth and cut spending to repay ([[Banks lent the whole price]])',
            'Investment falls: building stops ([[half the cranes had left]])',
            'Banks lose money and lend less ([[stopped lending to anyone]]), so consumption and investment fall further',
            'AD shifts left (diagram); output and employment fall, and the multiplier makes the fall larger ([[Restaurants that were full of builders]])',
            'Confidence and herding: everyone tries to sell at the same time',
            'Good answers follow the chain from asset prices to components of AD'])
    T.nine(OG, (1760, 'positive output gap: 2022 P2 Q11 was one of the worst-answered 15s'), 'AQA 2022 P2 Q11 (9-mark shape)', 'No beds, no bricks, no bakers',
           '''The new stadium, the new railway and the tax cut have all arrived in the same year. Builders say that they cannot find bricks. Hotels turn guests away because they have nobody to clean the rooms.
           One bakery has offered its night staff a third more pay and still has two empty places. Order books have never been longer, says the national employers' group, and nor have delivery times.''',
           'still has two empty places', 'With the help of a diagram, explain why a positive output gap may cause inflation.',
           'AD shifts right along SRAS to Y2, beyond LRAS at Y1: the price level rises from P1 to P2 (or a cycle diagram with actual above trend output)',
           ['A positive output gap: actual output is above the normal capacity of the economy',
            'AD has risen ([[The new stadium, the new railway and the tax cut]]) faster than capacity',
            'Shortages of materials ([[cannot find bricks]]) and labour ([[nobody to clean the rooms]]) appear, so costs rise',
            'Firms bid up wages ([[a third more pay]]) and pass the cost on in prices',
            'With long order books firms can raise prices without losing sales: demand-pull inflation',
            'Diagram: equilibrium to the right of LRAS at a higher price level',
            'Rising wages shift SRAS left until output returns to normal, at a still higher price level',
            'Good answers explain why output cannot stay above capacity'])

    # =============================== ESSAYS ===============================
    T.essay(CB, (1870, '15 is 2023 Q13, where many answered on policies and not causes; 25 turns 2023 Q14 to the distribution of the gains'), 'AQA 2023 P2 Q13–Q14', ('09', '10'),
            'Between 1990 and 2025 income per head in China rose more than tenfold, and hundreds of millions of people escaped extreme poverty. In many rich countries growth has been much slower, and people in some regions feel that they have had no share of it. In 2026 real household income per head in the UK was no higher than a year before, although real GDP had grown.',
            'Explain the main causes of economic growth.',
            ['Define growth: an increase in real GDP; short run (use of spare capacity) and long run (rise in potential output)',
             'Demand side: rises in C, I, G or net exports shift AD right (diagram)',
             'What moves them: interest rates, confidence, tax, incomes abroad, exchange rate; the multiplier',
             'Supply side: quantity of labour (population, migration, participation) and capital (net investment)',
             'Quality: education, training, health; technology and innovation; better organisation',
             'Institutions: law, property rights, stable policy, competition',
             'LRAS or PPB shifts outwards (diagram)',
             'Investment works on both sides',
             'Good answers separate short-run from long-run causes and explain how each leads to growth'],
            'Evaluate the view that economic growth benefits everyone in a society.',
            ['Meaning of benefit: income, but also health, work, security and environment',
             'For: higher incomes and more jobs; the fall in poverty in fast-growing Asian countries',
             'Tax revenue rises: better schools, health care and benefits, which reach people whose pay has not risen',
             'Without growth one group can gain only if another loses, so conflict over income is sharper',
             'Against: gains may go to owners of capital and skilled workers; the mean can rise while the median does not (UK household income in 2026)',
             'Structural change destroys jobs in some industries and regions; retraining is slow',
             'External costs: pollution and congestion often fall on poor districts; future generations lose if resources are used up',
             'Rising house prices help owners and harm young buyers',
             'Population growth: total GDP may rise and income per head not',
             'Policy decides: progressive tax, benefits, education, regional policy, environmental rules',
             'Source of growth matters: more output per worker raises pay; longer hours or more workers do not in the same way',
             'Evaluation: growth makes it possible for everyone to gain but does not guarantee it; who benefits depends on the type of growth and on policy',
             'An overall assessment of whether growth benefits everyone'],
            'Checked 23 Dec 2026: ONS, UK real household disposable income per head was flat on the year in Q3 2026 while real GDP was 1.8% higher. World Bank series for China for the long-run change.')
    T.essay(EC, (1880, '15 is 2024 Q09; 25 asks about lasting damage (hysteresis), which few answers in 2024 reached'), 'AQA 2024 P2 Q09–Q10 (shape)', ('11', '12'),
            'In 2020 UK real GDP fell by about 10%, the largest yearly fall for three centuries, and then recovered most of the loss within two years. After the financial crisis of 2008, output took five years to return to its old level. Productivity has never returned to its earlier path.',
            'Explain the possible causes of a recession.',
            ['Define recession: two or more quarters in a row of falling real GDP',
             'Demand side: fall in confidence (animal spirits), higher interest rates, higher taxes or spending cuts, fall in exports in a world slump',
             'Financial causes: collapse of asset prices, high debt, banks that stop lending',
             'AD shifts left (diagram); the multiplier and falling investment deepen the fall',
             'Supply side: jump in energy prices, war, pandemic, natural disaster: SRAS shifts left, with higher inflation',
             'Policy mistakes: tightening too late or too much',
             'Causes often come together, as in 2008 and 2020',
             'Good answers explain how the cause leads to a fall in output and use a diagram'],
            'Assess the view that recessions do no lasting harm to an economy.',
            ['The traditional view: the cycle moves around a trend that depends on supply; output returns to its trend',
             'Prices and wages adjust, or policy raises AD; the fast UK recovery after 2020 fits this view',
             'Some argue that recessions help: weak firms close and resources move to better ones; inflation falls',
             'Against: hysteresis. Long unemployment destroys skills and motivation, so the natural rate rises',
             'Investment and research fall, so the capital stock and technology are behind for years: LRAS lower than it would have been (diagram)',
             'Evidence from 2008: UK productivity never went back to its earlier path. But other causes may explain part of this',
             'Young people who enter work in a recession earn less for many years',
             'Public debt rises and may lead to spending cuts later, for example in public investment',
             'Output lost in the recession is never recovered, even if growth returns',
             'It depends on cause, depth and length: a financial crisis leaves more damage than a short closure',
             'Policy matters: furlough in 2020 kept workers attached to their firms',
             'Evaluation: short, shallow recessions may leave few traces; long ones caused by financial crises do lasting harm, which supports early action',
             'An overall assessment of whether recessions do no lasting harm'],
            'UK real GDP fell by about 10% in 2020 (ONS, after revisions). Output passed its early 2008 level in 2013.')
    T.essay(SI, (1930, '15 needs several indicators explained over the cycle; 25 on credit, bubbles and herding, spec content that no paper has set as an essay'), 'Spec 4.2.3.1 (essay shape)', ('13', '14'),
            'In 1929, 2000 and 2008 the prices of shares or houses rose for years, and then collapsed within months. Each time a recession followed. The slumps of 1973 and 2020 began in another way, with a sudden rise in the price of oil and with a new virus. In 2026 some economists worried that investment in artificial intelligence had begun to look like a bubble.',
            'Explain how the main economic indicators are likely to change over the course of the economic cycle.',
            ['The economic cycle: actual output fluctuates around its trend (diagram): boom, recession, trough, recovery',
             'Real GDP: grows above trend in recovery and boom, falls in recession',
             'Unemployment: falls in a boom and rises in a recession, with a lag; low vacancies in a slump',
             'Inflation: rises with a positive output gap as resources are short, falls with a negative gap',
             'Investment and confidence: most volatile; durable goods and building fall most',
             'Budget balance: improves in a boom and worsens in a recession (automatic stabilisers)',
             'Current account: imports rise in a boom, so it tends to worsen',
             'Exception: a supply shock can bring falling output with rising inflation',
             'Good answers explain why each indicator changes and link it to the output gap'],
            'Evaluate the view that credit and speculation are the main causes of economic instability.',
            ['Meaning: large swings in output, employment and prices',
             'For: speculation pushes asset prices above their real worth; herding and expectations of further gains; 1929, 2000, 2008',
             'Credit feeds it: rising prices make loans look safe, so banks lend more, and prices rise again',
             'When it bursts: wealth effect, households and firms repay debt, banks cut lending; AD falls sharply (diagram)',
             'High debt makes any shock larger, even one with another cause',
             'Against: supply shocks such as oil in 1973, the pandemic in 2020, energy in 2022',
             'Demand shocks: slumps in export markets, changes in government spending',
             'Policy errors: interest rates too low for too long can start a credit boom, so the first cause may be policy',
             'Animal spirits: changes in confidence affect real investment even with little debt',
             'Not every bubble does the same harm: 2000 (shares, little bank debt) was mild; 2008 (houses, much bank debt) was severe',
             'So credit seems to matter more than speculation alone',
             'Regulation since 2008: more capital, limits on mortgages; instability may move to lenders outside banking',
             'Evaluation: credit booms are behind the deepest and longest slumps, but shocks from elsewhere are frequent; the damage depends on how much debt there is when they come',
             'An overall assessment of whether credit and speculation are the main causes'],
            'Checked 23 Dec 2026: the bubbles named and the slumps of 1973 and 2020 are matters of record; the comparison with AI investment is an opinion that has been widely reported.')

    # =============================== CONTEXTS ===============================
    y10 = list(range(2016, 2026))
    f1 = chart('House prices and average earnings in Calder, 2016 to 2025 (index, 2016 = 100)', y10, [('House prices', [F(x) for x in (100, 108, 118, 131, 148, 171, 196, 218, 203, 169)]), ('Earnings', [F(x) for x in (100, 102, 105, 108, 111, 115, 120, 125, 127, 126)])], 'Index (2016 = 100)', ymin=60, fmt_=lambda v: '%d' % v, show=[(0, 7), (1, 7)], half=True)
    f2 = chart('Growth of real GDP and of bank lending in Calder, 2020 to 2025 (%)', list(range(2020, 2026)), [('Real GDP', [F(x, 10) for x in (31, 42, 48, 45, 6, -34)]), ('Bank lending', [F(x, 10) for x in (92, 134, 171, 158, 21, -62)])], '% change on a year earlier', kind='bar', ymin=-10, fmt_=lambda v: ('−' if v < 0 else '') + '%.1f' % abs(v), fig=2, show=[(0, 2), (1, 2)], half=True)
    T.context(SI, (1920, '01 a ratio of two indices; 04 whether policy should lean against booms: no paper has asked it, and it needs monetary, regulatory and fiscal tools weighed'), 'AQA 2024 P2 Q09, 2025 P2 (shape)', 'The party in Calder', [f1, f2],
              ('Everybody was a genius', ["For six years nobody in Calder could lose money. A nurse bought a flat, sold it eleven months later and earned more than she had been paid in two years at the hospital. Her colleagues bought two each. Newspapers printed lists of streets where prices would double. When one professor said that houses cost far more than people's wages could justify, a minister told him to cheer up.",
                                         "The banks were cheerful too. Every loan was secured on a house, and houses only went up. They lent five, six and then seven times a buyer's income. They borrowed abroad to do it, for a few weeks at a time, because it was cheaper than asking savers at home. Builders worked at night under lamps. One worker in seven was employed in building or selling homes.",
                                         "It ended on a Tuesday. A bank in another country asked for its money back, and the largest lender in Calder could not find it. Within a week mortgages were almost impossible to get. Sellers cut their prices, then cut them again. Families who had felt rich in the spring looked at what they owed in the autumn and stopped going out to eat."]),
              ('Who takes away the drinks?', ["The central bank of Calder had seen the figures. It kept its interest rate at 2% because consumer prices were rising by exactly 2%, which was its target. House prices were not its job, it said. A higher rate would have punished exporters and farmers for what was going on in the property market. It might also have caused the very slump that everyone wanted to avoid.",
                                              "Other tools were on the table. The regulator could have limited loans to four times income, or made banks hold more capital in good years. It was asked to do both and refused. No one could be certain that it was a bubble, its chairman explained. Perhaps people were simply paying more because Calder had become a better place to live. 'If I had stopped young families from buying a home,' he said, 'you would have had my head.'",
                                              "The bill has now arrived. The state has spent 20% of national income on saving two banks. Unemployment has doubled to 9%. A former governor of the bank has little patience with excuses. It is the duty of a central bank, he once said, to take away the drinks just as the party gets going. His critics reply that poor countries become rich through people who take risks, and that a country which never had a boom would never have had much growth."]),
              'Using the data in Extract A (Figure 1), calculate the ratio of the house price index to the earnings index in 2023. Give your answer to two decimal places.',
              calc2('1.74 to 1', '218 ÷ 125 = 1.744', 'the right method with a slip in rounding; 0.57 (the wrong way round) scores 0'),
              'Explain how the data in Extract A show that the rise in house prices in Calder may have been an asset price bubble.',
              ['An asset price bubble occurs when the price rises far above the level that is justified by income or use, and then collapses',
               'Figure 1: between 2016 and 2023 house prices rose by 118% but earnings by only 25%, so buyers\' incomes cannot explain the rise',
               'Figure 2: bank lending grew by 17.1% in 2022, more than three times as fast as real GDP (4.8%), so credit was behind the rise',
               'Prices fell from 218 in 2023 to 169 in 2025, and lending and real GDP fell as well',
               'Good answers compare prices with earnings or lending with GDP, and use the fall as part of the evidence'],
              ('B', 'Within a week mortgages were almost impossible to get', 'With the help of a diagram, explain how a fall in bank lending may cause a fall in real output.'),
              ['Diagram: AD shifts left from AD1 to AD2: real output falls from Y1 to Y2 and the price level from P1 to P2',
               'Consumption: households cannot borrow, so they buy fewer houses, cars and furniture',
               'Investment: firms cannot finance projects, and builders stop work ([[B:One worker in seven was employed in building or selling homes]])',
               'House prices fall because buyers need loans ([[B:Sellers cut their prices]]); negative wealth effect',
               'Families with large debts cut spending to repay them ([[B:stopped going out to eat]])',
               'The multiplier: builders and shop workers who lose their jobs spend less',
               'Falling prices weaken banks further, so they lend even less',
               'Good answers link lending to parts of AD and explain the second-round effects'],
              ('C', 'to take away the drinks just as the party gets going', 'Using the data in the extracts and your knowledge of economics, evaluate the view that governments and central banks should act to prevent booms in asset prices.'),
              ['Context: house prices up 118% in seven years, then a fall in real GDP of 3.4% in 2025 (Extract A)',
               'For: the cost of the slump is high: unemployment has doubled to 9%, 20% of national income spent on banks ([[C:saving two banks]])',
               'Bubbles feed themselves through herding and credit, so markets do not correct themselves early ([[B:Her colleagues bought two each]])',
               'Moral hazard: banks take more risk if they expect to be rescued',
               'Tool 1: higher Bank Rate slows borrowing (diagram) but hits the whole economy ([[C:punished exporters and farmers]]) when CPI inflation is on target',
               'Tool 2: limits on loans to income and more bank capital are aimed at the problem; lending may move to other firms or abroad',
               'Tool 3: taxes on property, more house building: slower, but deal with supply',
               'Against: bubbles are hard to recognise in time ([[C:No one could be certain that it was a bubble]])',
               'Acting may cause the slump, or stop useful risk-taking ([[C:would never have had much growth]])',
               'Limits on mortgages hurt first-time buyers without rich parents ([[C:stopped young families from buying a home]])',
               'Alternative: let it burst and clean up with low interest rates and spending; costly if banks fail',
               'Political pressure: nobody thanks those who end a boom, so an independent regulator is needed',
               'It depends on how the boom is financed: with bank debt the danger is far greater than with savings',
               'Evaluation: credit limits and bank capital are better than higher interest rates; the case for acting is strong when lending grows much faster than incomes, as in Calder (17.1% against 4.8%)',
               'An overall assessment of whether governments and central banks should act'],
              'Calder is illustrative. The line about the party comes from a 1955 speech by William McChesney Martin, then chairman of the US Federal Reserve ("punch bowl").')

    ys = [2005, 2009, 2013, 2017, 2021, 2025]
    f1 = chart('Real GDP per head and the forest area of Lumora, 2005 to 2025 (index, 2005 = 100)', ys, [('Real GDP per head', [F(x) for x in (100, 121, 149, 183, 214, 252)]), ('Forest area', [F(x) for x in (100, 93, 84, 73, 65, 58)])], 'Index (2005 = 100)', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 2), (1, 2)], half=True)
    f2 = chart('Lumora: people in extreme poverty and people with safe water, 2005 and 2025 (%)', ['Poverty', 'Safe water', 'School to 16'], [('2005', [F(x) for x in (46, 38, 29)]), ('2025', [F(x) for x in (11, 81, 74)])], '% of population', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, show=[(0, 1), (1, 1)], half=True)
    T.context(CB, (1880, '01 total % change; 04 costs against benefits of fast growth in a poor country: 2023 Q14 answers rarely weighed the two for the same people'), 'AQA 2023 P2 Q14 and 2025 P2 Q14', 'The price of a road', [f1, f2],
              ('What growth has done', ["When Josefa was a girl it took her mother two days to carry a sick child to a doctor. Now it takes forty minutes by bus. The road was built by a timber company in 2008, and nearly everything in Lumora has come along it since: electricity, a school, a clinic, a sawmill and a factory that turns wood into flat-pack furniture for export.",
                                       "The factory pays three times what a family can earn from a small farm. Half its workers are women, and most of them are the first in their families to have a wage of their own. They spend it on tin roofs, telephones and school uniforms, so there are shops where there used to be a weekly market. The government's tax revenue has grown sixfold, and it has hired nine thousand teachers.",
                                       "Economists who study the country talk about a virtuous circle. Higher incomes pay for better health and education. Healthier, better educated workers produce more, and that attracts new firms. A child born in Lumora today can expect to live eleven years longer than her grandmother did, and she is far less likely to have to leave the country to find work."]),
              ('What growth has cost', ["From the air the road looks like the spine of a fish. On both sides, smaller tracks run into what used to be forest. The company has planted new trees, but they grow in rows and will be cut again in fifteen years. The birds have not come back. Farmers down the valley say that the river now floods every spring and is almost dry by August, because no roots hold the water in the hills.",
                                       "Not everyone has had a share of the new wealth. A fifth of the land now belongs to six families. In the capital the traffic hardly moves, and doctors at the clinic see more children with bad lungs than with malaria. If the forest goes on shrinking at the present rate, the factory will have no local wood by the middle of the century.",
                                       "Some people have asked the government to slow everything down. The finance minister, who grew up without electricity, has a short answer. 'Those who tell us to stop growing already have hospitals,' she says. 'We will clean the river when we can afford to, as they did.' The country's best-known scientist does not agree. A river can be cleaned, she says, but a forest that took a thousand years to grow cannot be bought back at any price."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the forest area of Lumora between 2013 and 2025. Give your answer to one decimal place.',
              calc2(chg(84, 58), '(58 − 84) ÷ 84 × 100 = %s%%' % fmt(pct(F(84), F(58)), 2, True), 'the right method with a slip in rounding or no minus sign; −26 (index points) scores 0'),
              'Explain how the data in Extract A show that economic growth may have improved living standards in Lumora.',
              ['Living standards depend on income and on health, education and other parts of life',
               'Figure 1: real GDP per head rose by 152% between 2005 and 2025, so the average person can buy two and a half times as much',
               'Figure 2: extreme poverty fell from 46% to 11%, so the poorest have gained as well',
               'The share of people with safe water rose from 38% to 81%, and of young people at school to 16 from 29% to 74%',
               'Growth raises family incomes and tax revenue, which pay for water and schools',
               'Good answers use both figures and may note that the smaller forest (down 42%) is a cost that income does not show'],
              ('B', 'Economists who study the country talk about a virtuous circle', 'With the help of a diagram, explain how better health and education may lead to economic growth.'),
              ['Diagram: LRAS shifts right from LRAS1 to LRAS2: potential output rises from Y1 to Y2 (or an outward shift of the PPB)',
               'Education raises human capital: workers have more skills and can use better technology, so output per worker rises',
               'Better health means fewer days lost and longer working lives ([[B:live eleven years longer]])',
               'A skilled workforce attracts investment ([[B:that attracts new firms]])',
               'More women in paid work increase the labour force ([[B:Half its workers are women]])',
               'Higher incomes raise AD and tax revenue, which pays for more teachers ([[B:it has hired nine thousand teachers]]): the circle continues',
               'The effect is slow: children must grow up before output rises',
               'Good answers explain the link from human capital to productivity to LRAS'],
              ('C', 'Those who tell us to stop growing already have hospitals', 'Using the data in the extracts and your knowledge of economics, assess the view that the benefits of rapid economic growth are greater than its costs.'),
              ['Context: GDP per head up 152%, extreme poverty down from 46% to 11%, forest area down 42% (Extract A)',
               'Benefits: jobs and wages ([[B:three times what a family can earn from a small farm]]), less poverty, longer lives',
               'Tax revenue pays for schools and clinics ([[B:The government\'s tax revenue has grown sixfold]])',
               'Virtuous circle: human capital leads to further growth',
               'Costs: external costs of logging: floods, loss of species ([[C:no roots hold the water in the hills]]); pollution and illness ([[C:children with bad lungs]])',
               'Diagram: negative externality, MSC above MPC, overproduction',
               'Sustainability: growth uses up the resource that it depends on ([[C:no local wood by the middle of the century]])',
               'Inequality: land in few hands ([[C:belongs to six families]]); but the fall in extreme poverty shows that the poor have gained as well',
               'Clean up later? Income can pay for clean rivers, but some damage cannot be undone ([[C:cannot be bought back at any price]])',
               'The value of extra income is highest when people are poor, so the balance is different in Lumora and in a rich country',
               'Time: benefits come now, some costs fall on future generations; how much weight do they get?',
               'Policy can change the balance: timber permits, forest reserves, tax on pollution, investment of timber revenue in education and other industries',
               'Evaluation: so far the benefits seem greater for most people in Lumora, but the present pattern cannot last; the choice is about the kind of growth and not only its speed',
               'An overall assessment of whether the benefits are greater than the costs'],
              'Lumora is illustrative.')
