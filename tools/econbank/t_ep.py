"""Measures of economic performance (spec 4.2.1.2 to 4.2.1.4). No technical detail of how the CPI or RPI is built.

Real shapes: Nov 2021 P3 MCQ 5, 17 and 28, 2022 P3 MCQ 4, 5, 23 and 29, 2023 P3 MCQ 4, 2025 P3 MCQ 12 and 30, and the Paper 2
items on living standards (2019, 2024), index numbers (Nov 2021, 2022), Ireland (2023) and comparing countries (2025)."""
from topic import *

IN, IX, PR, LV, PP = ('Economic indicators', 'Index numbers', 'Measuring inflation', 'National income and living standards', 'Comparing countries')
usd = lambda v: '$' + num(v)
UN = 'Source: UNDP, Human Development Report 2026'
p1 = lambda v: fmt(v, 1, True) + '%'
HD = [('Norway', 111360, '83.6', '18.5', '0.973'), ('Qatar', 114816, '82.7', '13.3', '0.898'), ('USA', 76815, '79.6', '15.8', '0.940'), ('UK', 52860, '81.6', '17.7', '0.948'), ('Costa Rica', 25561, '81.2', '15.6', '0.838'), ('Viet Nam', 15151, '74.9', '14.6', '0.769')]

def register(B):
    T = Topic(B, 'Measures of economic performance', 'ep')

    # =============================== INDICATORS ===============================
    T.num(IN, (1650, '2022 P3 Q23 twin: deflate a nominal value'), 'AQA 2022 P3 MCQ 23', 'A country\'s nominal GDP is £2 860 billion. Its price index is 104, with the base year = 100.\n\nWhat is its real GDP, measured at base-year prices?', 2750, [2756, 2746, 2964, 2974, 2640, 2600], lambda v: '£%s billion' % num(v),
          'Real GDP = nominal GDP ÷ price index × 100 = 2 860 ÷ 1.04 = £2 750 billion. Taking 4% off (£2 746 billion) or taking 104 off (£2 756 billion) is not the same as dividing by 1.04.')
    T.num(IN, (1690, 'Nov 2021 P3 Q17 twin: the rate uses the economically active'), 'Nov 2021 P3 MCQ 17', 'The table shows the population aged 16 and over in a country (millions).\n\n%s\n\nWhat is the unemployment rate?' % tab(['Group', 'Employed', 'Unemployed', 'Inactive'], ['Millions', '33.0', '1.6', '19.4']), F(160, 1) / F(346, 10) , [F(160) / 33, F(160) / 54, F(160) / F(524, 10), F(160) / 21], lambda v: fmt(v, 1) + '%',
          'The rate is the unemployed as a percentage of the economically active, those in work or looking for it: 1.6 ÷ (33.0 + 1.6) × 100 = 4.6%. Dividing by the employed gives 4.8%, and by the whole adult population 3.0%.')
    T.mc(IN, (1660, 'claimant count against the survey measure'), 'Spec 4.2.1.2 (MCQ shape)', 'Which one of the following people would be counted as unemployed by the Labour Force Survey but not by the claimant count?', 'A student who is looking for a job but cannot claim benefits',
         ['A parent who has stopped looking for a job', 'A person who works two hours a week and wants more', 'A retired person who does not want a job', 'A worker on sick leave from a full-time job'],
         'The Labour Force Survey counts anyone without a job who has looked for one recently and could start soon. The claimant count includes only people claiming benefits because they are unemployed. The parent and the retired person are economically inactive, and the person with two hours of work a week counts as employed.')
    T.num(IN, (1620, 'productivity as output per hour from three numbers'), 'AQA 2024 P2 Q01 (MCQ shape)', 'A firm employs 50 workers for 36 hours a week each. Together they make output worth £81 000 a week.\n\nWhat is their labour productivity per hour?', 45, [1620, 2250, F(225, 10), 36, F(3240, 100)], lambda v: money(v, 0 if v == int(v) else 2),
          'Hours worked: 50 × 36 = 1 800 a week. Productivity = £81 000 ÷ 1 800 = £45 an hour. £1 620 is output per worker each week, which could rise simply because people work longer.')
    T.mc(IN, (1600, 'level against growth rate: a documented confusion (2024 P1 Q6, 2022 P2 Q2)'), 'AQA 2022 P2 Q02 (MCQ shape)', 'A country\'s growth of real GDP was 3% last year and 1% this year. This means that', 'output rose this year, but more slowly than last year',
         ['output fell by 2% this year', 'output is lower than it was two years ago', 'prices rose more slowly this year than last year', 'the country is in a recession'],
         'The growth rate is the change in output. While it is positive, output is still rising. Output falls only when growth is negative, and a recession is usually taken to mean two quarters in a row of falling real GDP.')
    f = chart('Growth of real GDP in one country, 2020 to 2025 (%)', [2020, 2021, 2022, 2023, 2024, 2025], [('Growth', [F(x, 10) for x in (24, 31, 12, -8, -3, 6)])], '% change on previous year', ymin=-2, fmt_=lambda v: ('−' if v < 0 else '') + '%.1f' % abs(v), show=[(0, i) for i in range(6)])
    T.mc(IN, (1740, 'reads a level from a growth figure: the documented level and growth confusion, with a trap at the peak'), 'AQA 2025 P3 MCQ 11 (shape)', 'Figure 1 shows the growth of real GDP in a country.\n\nIn which year was real GDP at its highest?', '2022', ['2020', '2021', '2024', '2025'],
         'Real GDP rose in every year up to 2022, because growth was positive. It then fell for two years, by 0.8% and 0.3%, and in 2025 rose by only 0.6%, which does not make up the loss. 2021 had the fastest growth, but output went on rising after it.', f)
    T.mc(IN, (1580, 'which indicator for average living standards'), 'AQA 2023 P3 MCQ 04 (shape)', 'Which indicator gives the best guide to the change in the average person\'s material living standards over ten years?', 'Real GDP per head',
         ['Nominal GDP', 'Nominal GDP per head', 'Real GDP', 'The rate of inflation'],
         'It takes out the effects of rising prices (real) and of a growing population (per head). Real GDP can rise just because there are more people, and any nominal measure rises with inflation.')
    T.mc(IN, (1650, 'employment and unemployment rising together'), 'Spec 4.2.1.2 (MCQ shape)', 'In one year both the number of people in work and the unemployment rate rose. Which one of the following could explain this?', 'People who had been inactive began to look for work',
         ['Many of the unemployed stopped looking for work', 'More young people stayed in full-time education', 'The number of vacancies was greater than the number unemployed', 'Workers retired earlier than before'],
         'If many people join the labour force, some find jobs and some do not, so employment and unemployment can both rise. When the unemployed give up looking, or workers retire, the labour force shrinks.')
    T.mc(IN, (1570, 'what a current account deficit tells you, an indicator in the spec list'), 'Spec 4.2.1.2 (MCQ shape)', 'Which indicator would show that a country is spending more on imports and other payments abroad than it earns from the rest of the world?', 'A deficit on the current account',
         ['A deficit on the government\'s budget', 'A fall in labour productivity', 'A negative rate of inflation', 'A rise in the national debt'],
         'The current account records trade in goods and services together with income and transfers across borders. The budget deficit and the national debt are about the government\'s own spending and borrowing.')
    act, un = F(34), F(5, 100)
    u0 = act * un; u1 = u0 + F(5, 10) - F(3, 10); r1 = u1 / (act + F(5, 10)) * 100
    T.num(IN, (1930, 'the labour force and the number unemployed both change: the rate has to be rebuilt; Nov 2021 P3 Q17 with two more steps'), 'Nov 2021 P3 MCQ 17 (shape)', 'A country has 34.0 million economically active people, and 5.0% of them are unemployed. During the year 0.5 million people who had been inactive join the labour force, and 0.3 million of them find jobs. Nothing else changes.\n\nWhat is the new unemployment rate?', r1,
          [F(56, 10), F(65, 10), F(41, 10), F(49, 10)], lambda v: fmt(v, 1) + '%',
          'Unemployed at first: 5.0% × 34.0 = 1.7 million. The other 0.2 million who join do not find work, so 1.9 million are unemployed. The labour force is 34.5 million: 1.9 ÷ 34.5 × 100 = 5.5%. Forgetting that the labour force has grown gives 5.6%. The rate has risen although 0.3 million more people are in work.')

    # =============================== INDEX NUMBERS ===============================
    T.num(IX, (1580, 'index from values, base year first; 2023 P1 Q1 had over half at 0, but options help'), 'AQA 2023 P1 Q01 (MCQ shape)', 'Spending on streaming services was £640 million in 2020 and £736 million in 2025.\n\nIf 2020 = 100, what is the index number for 2025?', 115, [15, F(8696, 100), 196, 736, 96], lambda v: fmt(v, 0 if v == int(v) else 1),
          'Index = value ÷ base-year value × 100 = 736 ÷ 640 × 100 = 115. An index number has no units. It shows a rise of 15% since 2020. Dividing the wrong way round gives 87.0.')
    T.num(IX, (1660, '% change between two years that are not the base: points are the trap'), 'Nov 2021 P2 Q05 (MCQ shape)', 'An index of house prices was 120 in 2022 and 138 in 2025 (2015 = 100).\n\nBy what percentage did house prices rise between 2022 and 2025?', 15, [18, 38, 13, 20, 12, 3], lambda v: fmt(v, 0) + '%',
          '(138 − 120) ÷ 120 × 100 = 15%. The index rose by 18 points, but a point is only the same as 1% when the starting value is 100. Prices were 38% above their 2015 level by 2025.')
    T.num(IX, (1740, 'moving the base year: not seen as an MCQ, needs the idea of proportion'), 'AQA 2022 P2 Q01 (MCQ shape)', 'An index of wages is 100 in 2015, 125 in 2020 and 140 in 2025. A statistician changes the base year to 2020 = 100.\n\nWhat is the new index number for 2015?', 80, [75, 100, F(714, 10), 125], lambda v: fmt(v, 0 if v == int(v) else 1),
          'Divide every value by the 2020 value and multiply by 100: 100 ÷ 125 × 100 = 80. (2025 becomes 112.) Taking off 25 gives 75, which would show a different percentage change. Changing the base does not alter how fast wages rose.')
    T.num(IX, (1680, '2022 P3 Q4 twin: weights'), 'AQA 2022 P3 MCQ 04', 'The table shows a price index with three groups of goods. Every price was 100 in the base year.\n\n%s\n\nWhat is the overall price index this year?' % tab(['Group', 'Food', 'Housing', 'Other'], ['Weight (%)', 20, 30, 50], ['Price', 110, 106, 102]), F(1048, 10), [106, F(1072, 10), 118, 103], lambda v: fmt(v, 1),
          '0.20 × 110 + 0.30 × 106 + 0.50 × 102 = 22.0 + 31.8 + 51.0 = 104.8, so prices have risen by 4.8% on average. The simple mean, 106.0, treats food as if it mattered as much as everything else together.')
    T.mc(IX, (1640, 'reading two indices: growth not level'), 'AQA 2022 P2 Q01 (MCQ shape)', 'Indices of real GDP (2015 = 100) stand at 130 in Country A and 112 in Country B. Which statement must be true?', 'Real GDP has grown faster in A than in B since 2015',
         ['Real GDP is higher in A than in B', 'Real GDP per head is higher in A than in B', 'Prices have risen more in A than in B', 'The two countries had the same real GDP in 2015'],
         'Setting both to 100 makes it easy to compare changes. It hides the size of each economy: B could be ten times as large as A. The index of real GDP already has the effect of prices taken out.')
    T.num(IX, (1590, 'from an index back to a value'), 'AQA 2023 P1 Q01 (MCQ shape)', 'A country exported goods worth £250 billion in the base year. The index of the value of its exports is now 124.\n\nWhat is the value of its exports now?', 310, [374, 274, 202, 124], lambda v: '£%s billion' % num(v),
          '£250 billion × 124 ÷ 100 = £310 billion. An index of 124 means 24% more than in the base year, not £124 billion or £24 billion more.')
    T.num(IX, (1720, 'real wage from two indices by dividing'), 'AQA 2024 P1 Q01 (MCQ shape)', 'With 2015 = 100, the index of average wages is now 132 and the index of consumer prices is 120.\n\nWhat is the index of real wages?', 110, [112, F(9091, 100), 152, 126], lambda v: fmt(v, 0 if v == int(v) else 1),
          'Real wage index = wage index ÷ price index × 100 = 132 ÷ 120 × 100 = 110. Wages will buy 10% more than in 2015. Taking 120 from 132 gives 12 points, which is why 112 is tempting, but it is the ratio that matters.')
    T.num(IX, (1950, 'weights used backwards to find a missing price change: an unfamiliar rearrangement of 2022 P3 Q4'), 'AQA 2022 P3 MCQ 04 (shape)', 'In a price index food has a weight of 15%, energy 5% and all other goods and services 80%. Over a year food prices rise by 8%, energy prices fall by 10%, and the overall index rises by 3.1%.\n\nBy how much do the prices of all other goods and services rise?', 3, [F(24, 10), F(51, 10), F(31, 10), F(175, 100)], lambda v: fmt(v, 1) + '%',
          'Contributions: food 0.15 × 8 = +1.2; energy 0.05 × (−10) = −0.5. The other goods must contribute 3.1 − 1.2 + 0.5 = 2.4 percentage points. With a weight of 0.80 that is a rise of 2.4 ÷ 0.80 = 3.0%. Stopping at 2.4 gives their contribution, not the change in their prices.')

    # =============================== INFLATION ===============================
    T.num(PR, (1610, 'inflation from two CPI values'), 'Nov 2021 P2 Q05 (MCQ shape)', 'A country\'s consumer price index was 128.4 in June last year and 132.9 in June this year.\n\nTo one decimal place, what was the annual rate of inflation?', pct(F(1284), F(1329)), [F(45, 10), F(329, 10), F(284, 10), F(34, 10)], lambda v: fmt(v, 1) + '%',
          '(132.9 − 128.4) ÷ 128.4 × 100 = 3.5%. The index rose by 4.5 points, but points are not percentages unless the starting value is 100. The 32.9% is the rise since the base year.')
    T.mc(PR, (1590, 'falling inflation is not falling prices: 2025 P2 Q12 error'), 'AQA 2025 P2 Q12 (MCQ shape)', 'Inflation falls from 6% to 2%. This means that', 'prices are still rising, but more slowly',
         ['prices have fallen by 4%', 'prices have returned to their old level', 'the cost of living has fallen', 'the value of money is rising'],
         'Inflation is the rate at which the price level rises. At 2% a basket that cost £100 now costs £102: still more, only not by as much as before. Falling inflation is called disinflation. Prices fall only when the rate is negative, which is deflation.')
    T.mc(PR, (1600, 'purpose of weights'), 'AQA 2022 P3 MCQ 04 (shape)', 'Why are the goods and services in a consumer price index given weights?', 'Households spend much more on some items than on others',
         ['Some items are sold by the kilogram and others are not', 'Some items are imported and others are made at home', 'The prices of some items rise faster than others', 'The prices of some items are harder to collect'],
         'A 10% rise in rent hurts more than a 10% rise in the price of salt, because rent takes a large part of spending. Weights are based on the share of spending on each group, so big items count for more.')
    T.mc(PR, (1620, 'the average family idea (spec 4.2.1.3)'), 'Spec 4.2.1.3 (MCQ shape)', 'Heating and food prices rise sharply, while the prices of electronic goods and air travel fall. The CPI rises by 3%. For a poor pensioner the cost of living has probably risen by', 'more than 3%, because more of their spending is on heating and food',
         ['less than 3%, because their income is low', 'less than 3%, because they buy few electronic goods', 'more than 3%, because the state pension is paid monthly', 'exactly 3%, because the CPI covers all households'],
         'The CPI uses the spending pattern of an average household. Anyone whose spending is different faces a different rate of inflation. Poorer and older households spend a larger share on food and energy.')
    T.mc(PR, (1640, 'CPI and RPI told apart, not yet set'), 'Spec 4.2.1.2 (MCQ shape)', 'Which one of the following is a difference between the RPI and the CPI?', 'The RPI includes mortgage interest payments',
         ['Only the CPI is based on a basket of goods and services', 'Only the RPI uses weights', 'The Bank of England\'s inflation target is set in terms of the RPI', 'The CPI measures the prices paid by firms'],
         'Both follow the price of a weighted basket. The RPI includes mortgage interest and council tax, and is worked out in a way that usually gives a higher figure. The government\'s 2% target uses the CPI, but some rail fares, student loans and bonds have been linked to the RPI.')
    T.mc(PR, (1610, 'why the basket changes each year'), 'Spec 4.2.1.3 (MCQ shape)', 'In 2026 the Office for National Statistics added alcohol-free beer and dashboard cameras to its basket of goods and took out other items. Why is the basket changed each year?', 'To keep it in line with what households buy',
         ['To keep the rate of inflation close to 2%', 'To leave out goods whose prices are rising fast', 'To make sure that every good on sale is included', 'To take account of the growth of population'],
         'Tastes and technology change. A basket from 1990 would say little about the cost of living now. The basket is a sample of about 760 items, not every good, and items are chosen by what people spend and not by how their prices are moving.')
    T.mc(PR, (1690, 'which year had deflation: from index numbers'), 'AQA 2025 P3 MCQ 16 (shape)', 'The table shows a country\'s consumer price index at the end of each year.\n\n%s\n\nIn which year was there deflation?' % tab(['Year', 2021, 2022, 2023, 2024, 2025], ['Index', '102.0', '106.1', '108.2', '107.6', '108.9']), '2024',
         ['2022', '2023', '2025', 'None of the years shown'],
         'Deflation is a fall in the price level. The index falls only in 2024, from 108.2 to 107.6. In 2023 inflation slowed from 4.0% to 2.0%, which is disinflation: prices were still rising. In 2025 prices rose again.')
    T.mc(PR, (1750, 'base effect: the 12-month rate moves because an old change drops out; about a quarter right on the 2025 P3 Q16 CPI table'), 'AQA 2025 P3 MCQ 16 (shape)', 'In January last year energy prices doubled in one month and have not changed since. What will happen to the annual rate of inflation this January, if other prices rise at a steady rate?', 'It will fall, because the jump is no longer within the last twelve months',
         ['It will fall, because energy prices have fallen', 'It will rise, because energy prices are still high', 'It will rise, because the jump is counted a second time', 'It will stay the same, because energy prices have not changed'],
         'The annual rate compares prices with those of a year earlier. Until now that comparison included the jump. This January both months have the higher energy price, so energy adds nothing. The price level is as high as before; only its rate of increase has slowed.')
    T.num(PR, (1760, 'two weighted averages and the gap between them, in percentage points'), 'AQA 2022 P3 MCQ 04 (shape)', 'Over a year food prices rise by 9%%, energy prices by 20%% and all other prices by 2%%. The table shows how two households divide their spending.\n\n%s\n\nHow much higher is inflation for the low-income household?' % tab(['Share (%)', 'Food', 'Energy', 'Other'], ['Average', 10, 5, 85], ['Low income', 18, 10, 72]), F(146, 100), [F(506, 100), F(36, 10), 0, F(67, 10)], lambda v: fmt(v, 2) + ' percentage points',
          'Average household: 0.10 × 9 + 0.05 × 20 + 0.85 × 2 = 3.60%. Low-income household: 0.18 × 9 + 0.10 × 20 + 0.72 × 2 = 5.06%. The gap is 1.46 percentage points. The same price changes hit households differently, because their weights differ.')
    rw = (F(109, 100) / (F(106, 100) * F(104, 100)) - 1) * 100
    T.num(PR, (1940, 'inflation compounds over two years and then deflates pay: 2024 P1 Q1 (under 10% full marks) with one more step'), 'AQA 2024 P1 Q01 (MCQ shape)', 'Inflation is 6% in one year and 4% in the next. Over the same two years a nurse\'s pay rises by 9% in total.\n\nTo one decimal place, what is the change in the nurse\'s real pay?', rw, [-1, 9 - 6, F(-9, 10), F(48, 10)], p1,
          'Prices rise by 1.06 × 1.04 = 1.1024, that is 10.24%%. Real pay = 1.09 ÷ 1.1024 = %s, a change of %s%%. Adding the two rates (10%%) and dividing gives −0.9%%, because it leaves out the second year\'s inflation on the first year\'s rise.' % (fmt(1 + rw / 100, 4), fmt(rw, 1, True)))

    # =============================== LIVING STANDARDS ===============================
    T.mc(LV, (1600, 'distribution: mean income can rise while most people gain nothing'), 'AQA 2025 P2 Q13 (MCQ shape)', 'A country\'s real GDP per head rises by 10%. Most of its people say that they are no better off. Which one of the following would best explain this?', 'Most of the extra income went to a small rich group',
         ['The population fell while output stayed the same', 'The price level rose by 10%', 'The value of the currency rose', 'Unpaid work was not counted'],
         'Real GDP per head is a mean, so it can be pulled up by a few very high incomes while the median hardly moves. The effect of prices has already been removed from a real measure.')
    T.mc(LV, (1580, 'unpaid work is not in GDP'), 'AQA 2025 P2 Q13 (MCQ shape)', 'A man who has looked after his own children at home takes a job and pays a nursery to care for them. What is the effect on GDP?', 'GDP rises by more than the total amount of work done',
         ['GDP does not change, because the children are still cared for', 'GDP falls, because fewer parents are at home', 'GDP rises only by the pay from his new job', 'GDP rises only by the nursery\'s fee'],
         'Both his new output and the nursery\'s fee are paid for, so both count. Before, the child care was done but not paid for, so it was left out. GDP can therefore rise as countries develop and families buy what they used to do for themselves.')
    T.mc(LV, (1590, 'regrettable spending'), 'AQA 2023 P2 Q14 (MCQ shape)', 'After an oil spill a country spends £2 billion on cleaning its beaches. Why does this show a weakness of GDP as a measure of living standards?', 'GDP rises, although people are no better off than before the spill',
         ['GDP falls, although the beaches are clean again', 'GDP rises, because the spill increases exports of oil', 'GDP stays the same, although jobs are created', 'GDP stays the same, because cleaning is not a final service'],
         'The clean-up is paid work, so it adds to GDP. The damage itself is not taken off. GDP counts what is spent and not whether it makes life better: longer commutes, repairs after storms and more crime prevention all add to it.')
    T.mc(LV, (1610, 'the components of HDI'), 'AQA 2022 P3 MCQ 29 (shape)', 'The Human Development Index combines measures of', 'health, education and income', ['health, housing and employment', 'income, inequality and the environment', 'education, inflation and life expectancy', 'income, population and trade'],
         'The HDI uses life expectancy at birth, years of schooling (expected and actual) and gross national income per head at purchasing power parity. It leaves out inequality, the environment and political freedom, which is a reason to use it with other measures.')
    t = tab(['Country', 'HDI', 'Life exp.', 'School', 'Income ($)'], *[[a, e, c, d, num(b_)] for a, b_, c, d, e in (HD[0], HD[1], HD[3])])
    T.mc(LV, (1750, '2025 P3 Q12 twin (about 20% right) with the reasoning turned round and real data'), 'AQA 2025 P3 MCQ 12', 'The table shows the Human Development Index (HDI), life expectancy (years), expected years of schooling, and income per head at purchasing power parity.\n\n%s\n\nWhich one of the following best explains why Qatar\'s HDI is lower than Norway\'s?' % t, 'Its people can expect fewer years of schooling',
         ['Its income per head is lower', 'Its life expectancy is lower than the UK\'s', 'Its population is smaller', 'The HDI leaves out income from oil and gas'],
         'Qatar has the highest income in the table and a life expectancy close to Norway\'s and above the UK\'s. The large gap is in schooling: 13.3 years against 18.5. A high income does not make sure of high human development. (UNDP, Human Development Report 2026.)')
    T.mc(LV, (1640, 'leisure and hours'), 'AQA 2025 P2 Q13 (MCQ shape)', 'Two countries have the same real GDP per head at purchasing power parity. In Country A people work 1 400 hours a year on average and in Country B 1 900. Which conclusion is most likely to be correct?', 'Living standards may be higher in A, because people have more leisure',
         ['Living standards must be equal, because incomes are equal', 'Living standards may be higher in B, because more is produced', 'Output per hour is higher in B', 'Unemployment is higher in A'],
         'Leisure is worth something to people but is not in GDP. Country A produces the same income in fewer hours, so its output per hour is higher too. Fewer hours may come from long holidays and part-time work, not from unemployment.')
    T.mc(LV, (1730, 'GDP against income that stays in the country: seen in the 2023 P2 Ireland mark scheme'), 'AQA 2023 P2 Q04 (MCQ shape)', 'Many foreign companies make large profits in a small country and send most of them to their owners abroad. Why may GDP per head exaggerate the living standards of its people?', 'GDP counts output made in the country, even when the income goes abroad',
         ['GDP counts only the output of firms owned by its own people', 'GDP counts the profits twice, once at home and once abroad', 'GDP leaves out the wages paid by foreign companies', 'GDP leaves out exports to other countries'],
         'GDP measures what is produced inside a country\'s borders. National income measures what its residents receive. When profits leave, the second is much smaller, as in Ireland, so income per head is a better guide.')
    T.mc(LV, (1620, 'informal economy'), 'AQA 2025 P2 Q13 (MCQ shape)', 'In some developing countries many families grow their own food and are paid in cash that is never recorded. As a result official GDP figures are likely to', 'understate living standards',
         ['overstate living standards', 'overstate the rate of inflation', 'understate the size of the population', 'show living standards accurately, if they are at PPP'],
         'Food that a family grows and eats has value but no price, and unrecorded work is missed. Real output is higher than the figures say. Using purchasing power parity corrects for price differences between countries, not for missing output.')
    rg = (F(106, 100) / F(1032, 1000) / F(1011, 1000) - 1) * 100
    T.num(LV, (1960, 'nominal growth, inflation and population growth together: three rates with two divisions; 2024 P1 Q1 had under 10% full marks with two'), 'AQA 2024 P1 Q01 (MCQ shape)', 'In one year a country\'s nominal GDP rises by 6.0%, its price level by 3.2% and its population by 1.1%.\n\nTo two decimal places, what is the change in real GDP per head?', rg, [F(17, 10), F(271, 100), F(28, 10), F(-17, 10), F(103, 10)], lambda v: fmt(v, 2, True) + '%',
          'Real GDP = 1.060 ÷ 1.032 = %s. Per head: ÷ 1.011 = %s, a rise of %s%%. Taking the two rates away from 6.0%% gives 1.70%%, which is only an approximation, and stopping after prices gives the growth of real GDP, not of real GDP per head.' % (fmt(F(1060, 1032), 4), fmt(1 + rg / 100, 4), fmt(rg, 2)))

    # =============================== COMPARING COUNTRIES ===============================
    T.mc(PP, (1650, '2022 P3 Q5 twin'), 'AQA 2022 P3 MCQ 05', 'Why are purchasing power parity (PPP) exchange rates used to compare living standards in different countries?', 'They allow for differences in the cost of living',
         ['They allow for differences in population', 'They change less often than fixed exchange rates', 'They remove the effect of unequal incomes', 'They show the rate at which banks exchange currencies'],
         'A dollar buys more in India than in Norway, mostly because services are cheaper where wages are low. PPP rates convert incomes by what they will buy. Population is dealt with by using income per head, and inequality needs a separate measure.')
    T.num(PP, (1720, 'builds a PPP rate from a basket'), 'AQA 2022 P3 MCQ 05 (shape)', 'The same basket of goods costs £400 in the UK and $600 in the United States. The market exchange rate is £1 = $1.25.\n\nWhat is the PPP exchange rate?', F(3, 2), [F(5, 4), F(2, 3), F(6, 5), F(15, 8)], lambda v: '£1 = $%s' % fmt(v, 2),
          'At PPP the exchange rate makes the basket cost the same in both countries: $600 ÷ £400 = $1.50 to the pound. At the market rate of $1.25 a pound buys less in America than at home, so comparing incomes at the market rate would understate British living standards.')
    T.num(PP, (1730, 'income per head at PPP: which of two rates and which way to divide'), 'AQA 2022 P3 MCQ 05 (shape)', 'In a country average income is 300 000 pesos a year. The market exchange rate is 15 pesos to the US dollar, but goods that cost $1 in the United States cost 10 pesos there.\n\nWhat is average income at purchasing power parity?', 30000, [20000, 45000, 3000000, 200000], usd,
          'PPP uses what money will buy: 10 pesos buy as much as $1, so 300 000 ÷ 10 = $30 000. The market rate gives $20 000, which makes people look poorer than they are, because many local goods and services are cheap.')
    T.mc(PP, (1600, 'size of economy against income per head'), 'AQA 2023 P2 Q02 (MCQ shape)', 'India\'s GDP is larger than the UK\'s when measured at purchasing power parity, yet average living standards in India are much lower. The main reason is that', 'India\'s output is shared between far more people',
         ['India has a higher rate of inflation', 'India\'s GDP does not include services', 'PPP rates make India look poorer than it is', 'the UK has a larger national debt'],
         'GDP measures the size of an economy. India has about 1.4 billion people, so its output per head is a small part of the UK\'s. Living standards should be compared with real income per head at PPP.')
    T.mc(PP, (1690, 'a currency movement changes the dollar figure and nothing else'), 'AQA 2022 P3 MCQ 05 (shape)', 'Over a year Japan\'s output and prices do not change, but the yen falls by 10% against the dollar. A newspaper reports that Japan\'s GDP in dollars has fallen by 10%. What has happened to living standards in Japan?', 'Little has changed, although imported goods cost more',
         ['They have fallen by 10%, because GDP has fallen', 'They have fallen by 10%, because prices have risen by 10%', 'They have risen, because exports are more expensive', 'They have risen, because the yen buys more dollars'],
         'Market exchange rates move for many reasons, such as interest rates, which have nothing to do with what people can buy at home. Only the imported part of spending becomes dearer. This is why comparisons at market rates can mislead and PPP is preferred.')
    T.num(PP, (1670, '2025 P3 Q30 turned round: total over total is asked for, and the mean of the four figures is the trap'), 'AQA 2025 P3 MCQ 30', 'The table shows four countries.\n\n%s\n\nWhat is GDP per head for the four countries taken together?' % tab(['Country', 'P', 'Q', 'R', 'S'], ['GDP ($bn)', 800, 300, 450, 250], ['People (m)', 20, 10, 25, 35]), 20000, [23786, 40000, 18000, 24000], usd,
          'Total GDP is $1 800 billion and total population 90 million: $1 800 billion ÷ 90 million = $20 000. The mean of the four countries\' figures ($40 000, $30 000, $18 000 and $7 143) is $23 786. It gives each country the same weight, whatever its population.')
    T.mc(PP, (1610, 'rounding out a comparison: which extra indicator'), 'AQA 2019 P2 Q02 (MCQ shape)', 'Two countries have the same income per head at purchasing power parity. Which extra piece of information would be most useful for comparing the living standards of a typical person in each?', 'How income is distributed',
         ['The number of people in each', 'The size of each country\'s national debt', 'The value of each country\'s exports', 'The market exchange rate'],
         'Average income says little about a typical person if a few people receive most of it. Population is already taken into account by "per head", and price levels by PPP. Health, education and the environment would also help.')
    nA, nB = F(48000), F(12000)
    T.num(PP, (1920, 'ratio at the market rate changed into a ratio at PPP: needs the direction of the price difference'), 'AQA 2025 P2 Q05 (MCQ shape)', 'At market exchange rates average income is $48 000 in Country A and $12 000 in Country B. The price level in A is the same as in the United States. In B prices are 40% of the United States level.\n\nHow many times as high as in B is the average person\'s real income in A?', F(8, 5), [4, 10, F(24, 10), F(28, 10)], lambda v: fmt(v, 1) + ' times',
          'In B $12 000 buys what $12 000 ÷ 0.40 = $30 000 would buy in the United States. So the real ratio is 48 000 ÷ 30 000 = 1.6. At market rates A looks four times as rich. Multiplying by 0.40 and not dividing gives 10 times, which would mean that low prices make people poorer.')

    # =============================== EXTRACT A PAIRS ===============================
    f = chart('Income per head at purchasing power parity, selected countries (US$ thousand, 2021 prices)', [c[0] for c in HD], [('Income per head', [F(c[1], 1000) for c in HD])], 'US$ thousand', kind='bar', fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(6)], source=UN)
    T.pair(LV, (1690, '01 a percentage difference on the right base (2022 P1 Q5: almost 40% zero); 02 real data, "explain" not list (2024 P2 Q2)'), 'AQA 2019 P2 Q01–Q02', 'Richer, but better off?',
           [table('Table 1: Human development in the same countries', ['Country', 'HDI', 'Life expectancy (years)', 'Expected schooling (years)'], [[c[0], c[4], c[2], c[3]] for c in HD], source=UN)], f,
           'Using the data in Extract A (Figure 1), calculate by what percentage income per head is higher in the USA than in the UK. Give your answer to one decimal place.',
           calc2('45.2%', '(76.8 − 52.9) ÷ 52.9 × 100 = %s%% using the values shown' % fmt(F(239, 529) * 100, 2) + ' (accept 45.3%, from the unrounded figures)', 'the right method with a slip in rounding; OR the USA as the base (31.1% or 31.2%)'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that a higher income per head does not always mean higher living standards.',
           ['Living standards depend on health, education, security and leisure as well as on income; the HDI combines three of these',
            'The USA has a higher income per head than the UK ($76 800 against $52 900) but a lower life expectancy (79.6 against 81.6 years) and fewer expected years of schooling (15.8 against 17.7)',
            'So the UK has a slightly higher HDI (0.948 against 0.940)',
            'Qatar has the highest income shown but an HDI below that of Norway, the UK and the USA, mainly because of schooling (13.3 years)',
            'Costa Rica has a third of the USA\'s income and a longer life expectancy (81.2 years)',
            'Good answers explain why life expectancy or schooling matters for living standards, and do not just list numbers'])
    Yp = [2021, 2022, 2023, 2024, 2025]
    f = chart('Average weekly pay and consumer prices in the UK, 2021 to 2025 (index, 2021 = 100)', Yp, [('Average pay', [F(x, 10) for x in (1000, 1062, 1136, 1197, 1255)]), ('Consumer prices', [F(x, 10) for x in (1000, 1091, 1171, 1200, 1241)])], 'Index (2021 = 100)', ymin=95, fmt_=lambda v: '%.1f' % v, show=[(0, 1), (1, 1), (0, 2), (1, 2)], source='Source: ONS')
    T.pair(PR, (1900, '01 real change from two indices: the most failed calculation in any report (2024 P1 Q1, under 10% full marks), between years that are not the base'), 'AQA 2024 P1 Q01–Q02 (shape)', 'The pay squeeze',
           [table('Table 1: Inflation in the UK, 2021 to 2025 (%)', ['Year'] + Yp, [['Food prices', '0.3', '10.9', '14.5', '2.7', '4.2'], ['All prices', '2.6', '9.1', '7.3', '2.5', '3.4']], source='Source: ONS (consumer prices index; food includes soft drinks)')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in average real pay in the UK between 2022 and 2025. Give your answer to one decimal place.',
           calc2(p1(pct(F(1062, 1091), F(1255, 1241))), '2022: 106.2 ÷ 109.1 = %s; 2025: 125.5 ÷ 124.1 = %s; change = %s%%' % (fmt(F(1062, 1091), 4), fmt(F(1255, 1241), 4), fmt(pct(F(1062, 1091), F(1255, 1241)), 2, True)), 'the right method with a slip in rounding; OR the growth of pay minus the growth of prices (18.2 − 13.7 = 4.5), an approximation. The growth of money pay alone (18.2%) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that inflation may have reduced the living standards of low-paid workers in 2022 and 2023.',
           ['Real pay is what money pay will buy. It falls when prices rise faster than pay',
            'Figure 1: by 2023 prices had risen by 17.1% since 2021 but average pay by only 13.6%, so real pay was about 3% lower',
            'Table 1: food prices rose by 10.9% in 2022 and 14.5% in 2023, faster than prices in general (9.1% and 7.3%)',
            'Low-paid workers spend a larger share of income on food, so their own cost of living rose by more than the average',
            'By 2025 average pay (125.5) had overtaken prices (124.1), so the squeeze was temporary for the average worker',
            'Good answers note that the figure shows average pay: the pay of the low-paid may have moved differently, for example because of the minimum wage'],
           'Real data, checked 24 Dec 2026: ONS series KAB9 (average weekly earnings, total pay), D7G7 (all items) and D7G8 (food and non-alcoholic drinks).')
    f = chart('People in work and people unemployed in the United States, 2022 to 2024 (index, 2022 = 100)', [2022, 2023, 2024], [('In work', [F(1000, 10), F(1017, 10), F(1019, 10)]), ('Unemployed', [F(1000, 10), F(1014, 10), F(1128, 10)])], 'Index (2022 = 100)', ymin=90, fmt_=lambda v: '%.1f' % v, source='Source: US Bureau of Labor Statistics')
    T.pair(IN, (1720, '01 a rate on the right base (Nov 2021 P3 Q17); 02 a surprising claim to support'), 'AQA 2023 P2 Q01–Q02 (shape)', 'More jobs, more jobless',
           [table('Table 1: The United States, 2022 and 2024', ['Year', 'In work (m)', 'Unemployed (m)', 'Real GDP (2022 = 100)'], [['2022', '158.3', '6.00', '100.0'], ['2024', '161.3', '6.76', '105.8']], source='Source: US Bureau of Labor Statistics; World Bank')], f,
           'Using the data in Extract A (Table 1), calculate the unemployment rate in the United States in 2024. Give your answer to one decimal place.',
           calc2('4.0%', '6.76 ÷ (161.3 + 6.76) × 100 = %s%%' % fmt(F(676, 16806) * 100, 3), 'the right method with a slip in rounding, or no % sign; dividing by those in work (4.2%) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that a rise in unemployment does not always mean that the economy is performing badly.',
           ['The unemployed are people without a job who are looking for one. The number depends on how many people join the labour force as well as on how many lose jobs',
            'Figure 1: the number unemployed rose by 12.8% from 2022 to 2024',
            'But over the same years the number in work rose from 158.3 to 161.3 million, an increase of 3 million, which is far more than the 0.76 million rise in unemployment',
            'So the labour force (in work plus unemployed) grew by almost 4 million: more people wanted to work than before',
            'Table 1: real GDP grew by 5.8% in the two years, a sign of a healthy economy',
            'Good answers note that the unemployment rate did rise, from about 3.7% to 4.0%, and that the data say nothing about pay or hours'],
           'Real data, checked 24 Dec 2026: Bureau of Labor Statistics, Current Population Survey, yearly averages; real GDP worked out from World Bank GDP and GDP deflator figures.')
    Yc = [2019, 2021, 2023, 2025]; UNW = 'Source: UNDP, Human Development Report 2026; World Bank (population)'
    f = chart('Total real national income in Canada and Italy, 2019 to 2025 (index, 2019 = 100)', Yc, [('Canada', [F(x, 10) for x in (1000, 1037, 1080, 1114)]), ('Italy', [F(x, 10) for x in (1000, 992, 1030, 1050)])], 'Index (2019 = 100)', ymin=90, fmt_=lambda v: '%.1f' % v, source=UNW)
    T.pair(PP, (1730, '01 turns an index into a value and then a per-head figure: two methods for 2 marks'), 'AQA 2019 P2 Q01–Q02 (shape)', 'Which economy did better?',
           [table('Table 1: Canada and Italy', ['Country', 'Real income, 2019 ($bn)', 'Population, 2019 (m)', 'Population, 2025 (m)'], [['Canada', '2 082', '37.62', '41.65'], ['Italy', '3 002', '59.73', '58.92']], source=UNW + '. Real income: gross national income at purchasing power parity, 2021 prices')], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate real income per head in Canada in 2025. Give your answer to the nearest dollar.',
           calc2('$55 687', 'real income = $2 082bn × 1.114 = $2 319.3bn; $2 319.3bn ÷ 41.65m = $55 687', 'the correct total ($2 319 billion) with a slip in the division or units; OR 2019 income divided by the 2025 population ($49 988)'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that average living standards may have risen faster in Italy than in Canada.',
           ['Average living standards depend on real income per head, not on the size of the economy',
            'Figure 1: total real income rose faster in Canada (11.4%) than in Italy (5.0%)',
            'Table 1: Canada\'s population rose from 37.62 to 41.65 million (10.7%), almost as fast as its income, so income per head hardly changed (about $55 300 to $55 700)',
            'Italy\'s population fell by 1.4%, so its real income per head rose by about 6% (from about $50 300 to $53 500)',
            'So the economy that grew more slowly gave its people the larger gain on average',
            'Good answers explain why population matters, and add that Canada\'s income per head was still higher and that averages say nothing about distribution'],
           'Real data, checked 24 Dec 2026: UNDP Human Development Report 2026 (gross national income per head at PPP, 2021 prices) multiplied by World Bank population figures.')
    assert abs(F(963, 1) / F(242, 10) * 1000 - 39793) < 2

    # =============================== NINE-MARKERS ===============================
    T.nine(IN, (1720, 'productivity to LRAS: Nov 2020 P2 Q3 twin, usually understood; the fault was describing the diagram'), 'Nov 2020 P2 Q03', "Britain's slow decade",
           """Output per hour in the UK grew by about 2.2% a year in the ten years before the financial crisis of 2008. In the ten years after it, the average was only 0.5%, and since the pandemic it has been lower still. If the earlier rate had continued, pay could have been much higher today. Some firms show what is possible. Car makers, supermarkets and online banks have used machines and software to produce more with the same number of people. Many smaller firms have not followed them. Economists have blamed low investment, weak training and slow planning decisions.""",
           'produce more with the same number of people', "With the help of a diagram, explain how a rise in labour productivity can increase a country's real GDP.",
           'LRAS shifts right from LRAS1 to LRAS2 (SRAS too): real output rises from Y1 to Y2 and the price level falls or rises more slowly',
           ['Labour productivity is output per worker or per hour worked',
            'The same number of workers can produce more, so normal capacity rises: LRAS shifts right',
            'Causes: better capital, better methods and training ([[machines and software]])',
            'Costs per unit fall if output per hour rises faster than pay, so SRAS shifts right as well and prices rise more slowly',
            'Lower costs make exports more competitive and [[pay could have been much higher]], which raises consumption, so AD rises too and the new capacity is used',
            'Real GDP per head rises, because output has grown without more workers',
            'The slowdown since 2008 shows the reverse: LRAS has shifted right more slowly ([[only 0.5%]])',
            'Good answers explain the process and do not only describe the lines on the diagram'],
           real='Checked 24 Dec 2026: Resolution Foundation, Trend setters, October 2025.',
           facts='the Resolution Foundation, 2025')
    T.nine(LV, (1790, 'a Lorenz curve in a living standards question: diagram from another topic, so choosing it is the challenge'), 'AQA 2024 P2 Q02 (9-mark shape)', "Who gained from India's growth?",
           """India has been one of the fastest-growing large economies in the world, and its real income per head has more than doubled in twenty years. Office towers and shopping centres have changed the face of its largest cities. But the gains have not been shared equally. According to the World Inequality Report 2026, the richest tenth of Indians receive about 58% of national income, while the poorer half of the population receives about 15%. Almost half of all workers are still in farming, where pay is low. The government points out that extreme poverty has fallen sharply and that millions of homes have new toilets, electricity and bank accounts.""",
           'the gains have not been shared equally', 'With the help of a diagram, explain why a rise in real national income per head may not raise the living standards of most people.',
           'Lorenz curve: the curve moves further from the line of equality (L1 to L2) as the richest receive a larger share. A PPF or an AD/AS diagram used to support a relevant point is also credited',
           ['Real national income per head is a mean: total real income divided by population',
            'If most of the increase goes to a few people the mean rises while the typical (median) income rises much less',
            'Lorenz curve: the poorer half receives about 15% of income and the poorer 90% about 42%, so the curve lies far from the line of equality ([[the richest tenth of Indians receive about 58%]])',
            'If inequality has risen, the curve has moved further out',
            'Income is only part of living standards: health, schools, hours of work, pollution and crowding may get worse with growth',
            'Growth can still help the poor through taxes and public services, or through jobs ([[extreme poverty has fallen sharply]]), so the link depends on policy',
            'Good answers explain the difference between a mean and a typical person'],
           real='Checked 24 Dec 2026: income shares from the World Inequality Report 2026, December 2025, as reported in the Indian press. The World Bank and the authors of that report measure inequality in India differently.',
           facts='the World Inequality Report 2026')
    T.nine(PP, (1810, 'exchange rate diagram used to explain why market rates mislead: PPP was a weak point in 2025 P2 Q13'), 'AQA 2025 P2 Q13 (9-mark shape)', 'Japan drops to fourth',
           """Japan lost its place as the third largest economy in the world in 2023 and fell to fourth, behind Germany. Its national output was worth about $4.2 trillion, less than in 2022. Yet Japan's economy had not shrunk. It grew by 1.9% that year, while Germany's became smaller. What had changed was the currency. Interest rates in the United States had risen sharply, but in Japan they had stayed close to zero, so investors sold yen and bought dollars. A bowl of noodles in Tokyo cost much the same in yen as before. A holiday in Hawaii cost far more.""",
           "Yet Japan's economy had not shrunk", 'With the help of a diagram, explain why changes in market exchange rates may give a misleading picture of living standards.',
           'market for the currency: supply of yen shifts right (or demand shifts left), and the exchange rate falls from P1 to P2, with no change in domestic output',
           ['To compare countries, incomes have to be put into one currency. Market exchange rates are the simplest way',
            'Diagram: investors sell yen to buy dollars, so the supply of yen rises and the rate falls ([[investors sold yen and bought dollars]])',
            'National income in dollars falls at once, although output and incomes in yen have grown ([[It grew by 1.9%]])',
            'Market rates reflect interest rates, speculation and traded goods, not the price of everything people buy',
            'Services such as meals and haircuts are not traded, so their prices differ widely between countries ([[much the same in yen]])',
            'PPP rates compare what incomes will buy, so they would show little change',
            'There is some effect: imports and foreign travel cost more ([[A holiday in Hawaii cost far more]]), so living standards may fall a little',
            'Good answers separate the change in the measure from the change in what people can buy'],
           real='Checked 24 Dec 2026: Euronews, 15 February 2024: Japan about $4.2 trillion and Germany about $4.5 trillion in 2023; growth of 1.9% in Japan and −0.3% in Germany (first estimates).',
           facts='Euronews, February 2024')

    # =============================== ESSAYS ===============================
    T.essay(LV, (1850, '15 on comparing over time (2025 P2 Q13 asked about countries); 25 "best single indicator" is a judgement most can start and few finish'), 'AQA 2025 P2 Q13–Q14 (shape)', ('09', '10'),
            'Real GDP in the UK was 1.8% higher in July to September 2026 than a year before, but real household income per head did not grow at all in those three months. In the same months surveys found that many people felt worse off. Iceland, Norway and other Nordic countries came top of the United Nations\' Human Development Index for 2026, although several countries have higher incomes. Economists have been arguing about how to measure living standards for as long as they have measured GDP.',
            'Explain why national income data may give a misleading picture of changes in living standards over time.',
            ['Define living standards: the well-being of people, material and otherwise. National income: the value of output or incomes in a year',
             'Inflation: nominal figures exaggerate the change, so real values are needed, and a price index is itself imperfect',
             'Population: total GDP may rise only because there are more people, so per head is needed',
             'Distribution: the mean can rise while most incomes do not',
             'Quality and new products: phones, medicines and cars improve in ways that prices do not fully show, so gains may be understated',
             'Unpaid work and the informal economy: moving child care or cooking into the market raises GDP and not output',
             'Leisure and hours: people work far fewer hours than a century ago',
             'Externalities: pollution and congestion are not taken off, and repairing damage is added',
             'What is produced: more defence spending or investment raises GDP but not consumption now',
             'Good answers explain in which direction each point distorts the picture'],
            'Assess the view that real GDP per head is the best single indicator of living standards.',
            ['Criteria for a good indicator: accurate, up to date, comparable, linked to what people care about',
                  'For: material goods matter; it is measured in every country every quarter; it is strongly linked with health, schooling and life expectancy, especially at low incomes',
                  'It pays for public services: higher income makes other things possible',
                  'Against: a mean hides distribution (Lorenz curve), so median income may be better for a typical person',
                  'It leaves out leisure, unpaid work, the environment and safety',
                  'At high incomes the link weakens: the USA has a higher income per head than the UK but a lower life expectancy; Costa Rica lives longer with a third of the income',
                  'HDI: broader (health and education), simple and comparable; but its weights are arbitrary, it changes slowly, and it also ignores inequality and the environment',
                  'Surveys of life satisfaction measure well-being directly but are subjective and hard to compare between cultures',
                  'Household disposable income and consumption are closer to what families experience than GDP, especially where profits go abroad',
                  'For comparing countries it must be at PPP',
                  'Evaluation: probably the best single number for changes in output and material living standards in one country over a few years; less good for rich countries and for quality of life. A small set of indicators is better than any one',
                  "Examples: Ireland's GDP per head is among the highest in the world because foreign companies book profits there, but its people's consumption is close to the EU average; Costa Rica and the USA; Qatar has a higher income per head than Norway but a lower Human Development Index (0.898 against 0.973)",
                  'An overall assessment of whether real GDP per head is the best single indicator of living standards'],
            'Checked 23 Dec 2026: ONS figures as revised on 22 December, GDP up 1.8% on a year earlier in July to September 2026, with no growth in real household disposable income per head in the quarter. UNDP, Human Development Report 2026: Iceland 0.975, Norway 0.973, UK 0.948, USA 0.940.')
    T.essay(PR, (1930, '15 and 25 on measuring inflation: never set as an essay (spec 4.2.1.3), and it must avoid the usual causes and policies of inflation'), 'Spec 4.2.1.3 (essay shape)', ('11', '12'),
            'Every month price collectors and shop scanners record the prices of around 760 goods and services. The result is a single number, which decides how much benefits and many pensions rise, guides the Bank of England and is argued over in every pay dispute. In November 2026 that number was 3.6%. The cost of housing, which includes rent and energy, had risen by 5.3%, and food by 1.5%.',
            'Explain how a consumer price index is used to measure inflation, and why the result may not be accurate for every household.',
            ['Inflation: a sustained rise in the general price level. It is measured by the percentage change in a price index over twelve months',
             'A basket of goods and services that represents average spending is chosen; prices are collected each month',
             'Each group is given a weight by its share of household spending, so that big items count for more',
             'The weighted average is shown as an index number with a base of 100; worked example',
             'Average family: households differ. The poor spend more on food and energy; renters face rents; drivers face petrol prices',
             'Worked example: two sets of weights with the same price changes give two rates',
             'The basket is updated each year, but new products and better quality are hard to allow for',
             'People also switch to cheaper brands and shops, so their cost of living may rise by less than the index',
             'Good answers explain weights clearly and use the data in the stimulus'],
            'Assess the view that a single measure of inflation, such as the CPI, is a poor basis for economic policy.',
            ['Uses of the CPI: the 2% target, uprating benefits, pensions and tax thresholds, wage bargaining, turning nominal into real values',
                  'For the view: it hides differences between households. If benefits rise with the CPI while food and energy prices rise faster, the poorest lose',
                  'It can be moved by a few volatile prices. A central bank that reacts to energy prices may raise interest rates when there is no excess demand, so core inflation (without energy and food) is also watched',
                  'It leaves out some costs, such as house purchase; CPIH and RPI include more housing costs and give different answers',
                  'Asset prices are not included: a housing bubble may grow while the CPI looks calm',
                  'Against: policy needs one clear target. It makes the Bank accountable, and anchors expectations',
                  'The CPI is comparable between countries, published monthly and hard for politicians to alter',
                  'Having many measures would let each side pick the one that suits it; the RPI, with known faults, survives partly for that reason',
                  'Monetary policy cannot give different interest rates to different households: distribution is better handled by taxes and benefits',
                  'In practice policy makers look at a range: core and services inflation, wages, expectations',
                  'Evaluation: good as a target, less good as a guide to who is suffering. A better answer may be to publish more detail beside it than to replace it',
                  'Examples: in October 2022 UK CPI inflation was 11.1%, but the ONS found a higher rate for low-income households, who spend more on energy and food; the ONS also publishes CPIH and Household Costs Indices; the 2% target has guided the Bank of England since 2003',
                  'An overall assessment of whether a single measure of inflation is a poor basis for economic policy'],
            'Checked 23 Dec 2026: CPI inflation was 3.6% in November 2026, with housing and household services up 5.3% and food up 1.5%. The CPI, CPIH and RPI baskets together have 760 items in 2026.')
    T.essay(IN, (1880, '15 a survey of indicators with a use for each; 25 "most important" on productivity, linked to 2024 P2 Q4, where many could not link it to living standards'), 'AQA 2024 P2 Q01–Q04 (essay shape)', ('13', '14'),
            '"Productivity isn\'t everything," wrote the American economist Paul Krugman, "but in the long run it is almost everything." A finance minister who is asked how the economy is doing will usually talk about something else: growth last quarter, inflation last month, the number of people in work, or the trade figures.',
            'Explain how the main indicators of economic performance can be used to judge how well an economy is doing.',
            ['Performance is judged against the objectives: growth, low and stable inflation, low unemployment, a satisfactory current account',
             'Real GDP and its growth: output after inflation; per head for average living standards. Watch level against growth',
             'Inflation (CPI): compared with the 2% target; falling inflation does not mean falling prices',
             'Unemployment: Labour Force Survey rate and claimant count; employment and inactivity rates complete the picture',
             'Productivity: output per hour, a guide to future wages and competitiveness',
             'Current account: a large deficit may show weak competitiveness, or strong demand for imports',
             'Compare over time, with other countries and with the average for the cycle, since one quarter says little',
             'Indicators can move in different directions: low unemployment with weak productivity',
             'Good answers explain what each indicator shows and one limit of it'],
            'Evaluate the view that labour productivity is the most important indicator of an economy\'s performance.',
            ['Productivity: output per hour or per worker. Growth of output = growth of hours + growth of productivity',
                  'For: in the long run real wages can only rise with productivity; more output per hour allows higher pay, more public services or more leisure',
                  'It raises LRAS (diagram), so growth can continue without inflation, and it makes exports competitive',
                  'Hours cannot rise for ever, especially with an ageing population',
                  'Against: it says nothing about who is in work. A country can have high productivity because its least productive people are unemployed',
                  'It does not show how gains are shared: profits may take most of them, and median pay may lag',
                  'It is hard to measure in services and the public sector, and figures are often revised',
                  'In the short run other indicators matter more: in a slump, unemployment; in an energy crisis, inflation',
                  'High inflation or a financial crisis can damage investment and so productivity later: indicators are linked',
                  'Living standards also depend on leisure, health and the environment, which productivity ignores',
                  'Evaluation: the most important for long-run living standards but a poor guide to this year\'s problems. "Most important" depends on time scale and on the objective that matters most at the time',
                  'Examples: French workers produce more per hour than British workers but unemployment is higher in France; UK output per hour grew by 0.5% a year in the decade after 2008, and real wages hardly rose; in 2020 output per hour rose in many countries only because low-paid workers were sent home',
                  'An overall assessment of whether labour productivity is the most important indicator of performance'],
            'The Krugman quotation is from The Age of Diminished Expectations (1990); part of it also appears in AQA\'s 2024 Paper 2.')

    # =============================== CONTEXTS ===============================
    f1 = chart('Income per head at purchasing power parity (US$ thousand, 2021 prices)', [c[0] for c in HD], [('Income', [F(c[1], 1000) for c in HD])], 'US$ thousand', kind='bar', fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(6)], source=UN, half=True)
    f2 = chart('Life expectancy at birth (years)', [c[0] for c in HD], [('Life expectancy', [F(c[2]) for c in HD])], 'Years', kind='bar', fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(6)], fig=2, source=UN, half=True)
    T.context(LV, (1880, '01 a ratio to write as a ratio (2024 P2 Q1: most did not); 03 LRAS through health and education; 04 priorities for living standards (2019 P2 Q4) with real data'), 'AQA 2019 P2 Q01–Q04 (shape)', 'The richest country in the world?', [f1, f2],
              ('Which list are you reading?', ["Which is the richest country in the world? By the size of its economy it is the United States or China. By income per head, once differences in prices are taken into account, tiny states full of oil or banks come first. Qatar, with its gas, has an average income more than twice that of the UK. Yet when the United Nations ranks countries by human development it puts Iceland and Norway at the top, and Qatar well below them.",
                                             "The Human Development Index combines income with life expectancy and years of schooling. It was designed in 1990 because its authors were tired of hearing that a country with a growing economy must be doing well. Income still matters: nearly all the countries at the bottom of the list are poor. Extra income saves lives where people lack clean water, vaccines and schools.",
                                             "Higher up, the link is weaker. Costa Rica closed its army in 1949 and spent the money on clinics and teachers. Its people have a third of the average American's income, but can expect to live longer. In Viet Nam an average income of about $15 000 goes with more years of schooling than in much richer Qatar. A healthy and educated population, its government argues, is not only the result of growth but also its cause."]),
              ('What should governments aim for?', ["Economists who defend growth say that the critics have it the wrong way round. Without growth there is nothing to share. Countries that grew fast in the last forty years, from South Korea to China, lifted hundreds of millions of people out of extreme poverty, and then built hospitals and universities with the tax that growth brought in. Countries that did not grow could do neither, however good their intentions.",
                                                 "Others point to what growth can hide. In several rich countries most of the gains of recent decades have gone to people who were already well off. Air pollution, long journeys to work and insecure jobs do not appear in national income at all. New Zealand has published a well-being budget, which judges spending by its effect on mental health and child poverty, and Bhutan has long claimed to measure happiness.",
                                                 "The difficulty is that everyone agrees on what income means, but not on what makes a good life. An index that adds up health, income and schooling has to decide how much each is worth. 'If you let politicians choose the measure,' warned one economist, 'they will choose one that makes them look good. Growth is at least hard to fake for long.'"]),
              'Using the data in Extract A (Figure 1), calculate the ratio of income per head in Norway to income per head in Viet Nam. Give your answer to two decimal places.',
              calc2('7.33 to 1', '111.4 ÷ 15.2 = 7.329 (accept 7.35 to 1, from the unrounded figures)', 'the right method with a slip in rounding; dividing the wrong way round (0.14) scores 0'),
              'Explain how the data in Extract A show that countries with lower incomes can still achieve high life expectancy.',
              ['Life expectancy is an indicator of health, which is an important part of living standards',
               'Figure 1: Costa Rica\'s income per head is $25 600, about a third of the USA\'s $76 800',
               'Figure 2: yet its life expectancy is 81.2 years against 79.6 in the USA, and close to the UK\'s 81.6',
               'Qatar and Norway have similar incomes above $110 000 and life expectancies of 82.7 and 83.6: only a few years more than Costa Rica',
               'So beyond a certain level extra income adds little, and how money is spent (clinics, vaccines, diet) may matter more',
               'Good answers note that Viet Nam, the poorest shown, also has the lowest life expectancy (74.9), so income still matters'],
              ('B', 'is not only the result of growth but also its cause', 'With the help of a diagram, explain how a healthier and better educated population may lead to economic growth.'),
              ['Diagram: LRAS shifts right (LRAS1 to LRAS2): real output rises from Y1 to Y2. A PPF shifting outwards is also credited',
               'Education and health add to human capital, the skills and ability of the labour force',
               'Productivity rises: workers learn faster, use new technology and make fewer mistakes, so more is produced per hour',
               'Quantity of labour: healthier people work for more years and miss fewer days ([[B:clinics and teachers]])',
               'Skilled workers attract investment, including from foreign firms, which adds to capital',
               'AD rises too, as teachers and nurses are paid and as incomes grow',
               'There is a long time lag: a child who starts school today will not work for more than ten years',
               'Good answers explain the chain from schooling or health to capacity and do not just assert it'],
              ('C', 'Without growth there is nothing to share', 'Using the data in the extracts and your knowledge of economics, evaluate the view that economic growth should be the main aim of governments that want to raise living standards.'),
              ['Definitions: economic growth (rise in real GDP), living standards (material and non-material), human development',
                  'Context: income and life expectancy are linked but not closely among richer countries (Extract A)',
                  'For: growth raises incomes and jobs, and gives tax revenue for health and education ([[C:built hospitals and universities]]); poverty falls fastest in fast-growing countries',
                  'It is most important for poor countries, where a small rise in income pays for clean water and vaccines ([[B:saves lives]])',
                  'Against: gains may go to a few ([[C:people who were already well off]]), so distribution policy matters (Lorenz curve)',
                  'Costs of growth: pollution, congestion, long hours, use of resources that cannot be replaced; negative externalities not counted in GDP',
                  'Same income, different results: Costa Rica and the USA show that spending choices matter',
                  'Two-way link: health and education raise growth, so aiming at them directly may bring both',
                  'Other aims: stable prices and employment, environment, security. Conflicts with growth in the short run',
                  'Measuring: growth is clear and hard to fake ([[C:hard to fake for long]]); well-being is subjective, and governments could choose flattering measures',
                  'Depends on the level of income, on inequality and on the type of growth (sustainable or not)',
                  'Evaluation: growth is necessary for poor countries and not enough by itself; for rich countries its quality and distribution matter more than its speed',
                  'Examples: China and Viet Nam cut extreme poverty through fast growth; Costa Rica has long lives on a modest income; New Zealand based its 2019 budget on well-being',
                  'An overall assessment of whether economic growth should be the main aim of governments that want to raise living standards'],
              'Figures are real: UNDP, Human Development Report 2026, statistical annex (checked 23 Dec 2026). HDI values: Norway 0.973, Qatar 0.898, USA 0.940, UK 0.948, Costa Rica 0.838, Viet Nam 0.769. The quotations are illustrative.')

    y = list(range(2016, 2026))
    # Canada: real GDP, millions of chained dollars (IMF, FRED series NGDPRXDCCAA); population on 1 July (Statistics Canada)
    gdp_m = (2077609.8, 2140641.0, 2199358.0, 2241331.3, 2128407.8, 2255059.3, 2360943.8, 2407494.5, 2457012.8, 2504348.3)
    pop_m = (36110803, 36545075, 37072620, 37618495, 38028638, 38239864, 38945628, 40022704, 41162593, 41608982)
    ix = lambda xs: [F(round(1000 * x / xs[0]), 10) for x in xs]
    gdp_, pop_ = ix(gdp_m), ix(pop_m)
    assert (gdp_[0], gdp_[6], gdp_[-1], pop_[6], pop_[-1]) == (100, F(1136, 10), F(1205, 10), F(1079, 10), F(1152, 10)), (gdp_, pop_)
    f1 = chart('Real GDP and population of Canada, 2016 to 2025 (index, 2016 = 100)', y, [('Real GDP', gdp_), ('Population', pop_)], 'Index (2016 = 100)', ymin=95, fmt_=lambda v: '%.1f' % v, show=[(0, 6), (1, 6)], half=True, source='Source: IMF; Statistics Canada')
    y2 = list(range(2015, 2025))
    hr = [F(x, 10) for x in (968, 973, 988, 995, 1000, 1091, 1041, 1029, 1004, 1005)]
    f2 = chart('Output per hour worked in Canadian industries that sell mainly at home, 2015 to 2024 (index, 2019 = 100)', y2, [('Output per hour', hr)], 'Index (2019 = 100)', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, fig=2, half=True, source='Source: Statistics Canada, 2026')
    c01 = safe((gdp_[-1] / pop_[-1] - 1) * 100, 1)
    T.context(IN, (1920, '01 per-head growth from two indices by dividing: the skill of 2024 P1 Q1 (under 10% full marks); 04 growth of the total against growth per person'), 'AQA 2024 P2 Q01–Q04 (shape)', 'Canada: bigger, but not much richer', [f1, f2],
              ('The per-person recession', ["Canada has often had one of the fastest-growing economies in the G7. But it has also had one of the fastest-growing populations. Between 2022 and 2024 the number of people rose by about 2.5% a year, almost three million in all, as the government let in more students and workers from abroad. Real GDP went on growing, while real GDP per head fell in both 2023 and 2024. Economists began to talk about a 'per-person recession', in which the economy grows and the average person does not.",
                                          "New arrivals are not to blame for everything. They fill jobs in hospitals, farms and building sites, and most are of working age, so many of them pay more in tax than they cost in schools and pensions. But homes, roads and clinics were not built as fast as the population grew, and rents rose sharply. In 2024 the government decided to cut the number of new arrivals, and in 2025 the population hardly grew.",
                                          "The deeper problem is older than the arrivals. Output per hour in much of the economy has hardly changed since 2019. Business investment for each worker is far lower than in the United States. Some economists argue that when firms can easily hire more people, they have less reason to buy new machines. In 2024 a senior official at the Bank of Canada called weak productivity an emergency."]),
              ('How should success be measured?', ["Some economists want governments to stop talking about total growth and to publish output per person first in every report. Households do not feel the size of the economy, they say. They feel their own wages, their rent and how long they wait to see a doctor. A country could double its population and its GDP and leave every citizen exactly where they were.",
                                                "Others reply that size matters too. A larger economy can support a larger national debt, pay for defence and attract firms that want many customers. Tax revenue depends on total income, and an ageing country needs workers to pay for pensions. Growth per person, they add, is no better at showing who gains. If a few very highly paid people arrive, the average rises and no one else notices.",
                                                "Almost everyone agrees on what would help: higher productivity. There is less agreement on how to get it. Business leaders ask for tax relief on new equipment and fewer barriers to trade between Canada's provinces. Unions ask for training. Others would like planning rules that let homes and railways be built more quickly. All of these take years, which is longer than most ministers stay in their jobs."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in real GDP per head in Canada between 2016 and 2025. Give your answer to one decimal place.',
              calc2(p1(c01), '120.5 ÷ 115.2 = %s, a change of %s%%' % (fmt(gdp_[-1] / pop_[-1], 4), fmt((gdp_[-1] / pop_[-1] - 1) * 100, 2, True)), 'the right method with a slip in rounding; OR 120.5 − 115.2 = 5.3 (an approximation). 20.5% (total real GDP) scores 0'),
              "Explain how the data in Extract A show that Canada's recent economic growth may have come mainly from having more people.",
              ['Output can grow because more hours are worked or because each hour produces more',
               'Figure 1: real GDP rose by 20.5% between 2016 and 2025 and population by 15.2%, so most of the growth goes with the rise in population',
               'Since 2022 population has risen faster (107.9 to 115.2, about 6.8%) than real GDP (113.6 to 120.5, about 6.1%)',
               'Figure 2: output per hour in industries that sell mainly at home was 100 in 2019 and 100.5 in 2024',
               'So little of the recent growth can have come from higher productivity',
               'Good answers note that population is not the same as the number of workers or hours worked, that Figure 2 covers only part of the economy, and that 2020 was unusual, so the conclusion is likely and not certain'],
              ('B', 'when firms can easily hire more people, they have less reason to buy new machines', "With the help of a diagram, explain how low investment may hold back a country's long-run economic growth."),
              ['Diagram: LRAS shifts right only slightly (or not at all) with low investment, compared with a larger shift with high investment; real output Y1, Y2, Y3. A PPF with a smaller outward shift is also credited',
               'Investment adds to and improves the capital stock. Workers with better equipment produce more per hour',
               'If investment only replaces worn-out machines, capacity does not grow',
               'If workers are easy to find, it may be cheaper to hire more of them than to invest ([[B:easily hire more people]])',
               'Output per hour is flat, so real wages and competitiveness do not rise ([[B:has hardly changed since 2019]])',
               'New technology often arrives with new machines, so low investment slows innovation as well',
               'Public investment matters too: homes and roads that are too few hold back firms ([[B:homes, roads and clinics]])',
               'Good answers link investment to capacity and not only to aggregate demand'],
              ('C', 'Households do not feel the size of the economy', 'Using the data in the extracts and your knowledge of economics, evaluate the view that governments should judge their success by growth in real GDP per head and not by growth in total real GDP.'),
              ['Definitions: real GDP, real GDP per head, living standards, productivity',
               'Context: total real GDP in Canada up by 20.5% in nine years, but by under 5% per head (Extract A), and per head it fell in 2023 and 2024 ([[B:fell in both 2023 and 2024]])',
               'For per head: closer to the income of an average person; total growth can come from more people alone ([[C:double its population and its GDP]])',
               'It draws attention to productivity, which decides real wages in the long run',
               'Against: total GDP matters for tax revenue, for the burden of the national debt and for defence ([[C:support a larger national debt]])',
               'An ageing country may need more workers even if output per head does not rise, to pay for pensions and care',
               'Per head is still a mean ([[C:the average rises and no one else notices]]): median income, inequality and employment are needed as well',
               'Neither measure includes leisure, health, the environment or waiting times ([[C:how long they wait to see a doctor]])',
               'Arrivals of working age can raise output per head later, if homes and capital keep up; the short-run figure may mislead',
               'Government failure: judging by one number changes behaviour, for example by discouraging people with low earnings from moving to the country',
               'Governments control neither closely: world shocks move both, and policies for productivity take many years',
               'Examples: Japan\'s total GDP has grown slowly for thirty years, but per head it has done better, because its population is falling; UK real GDP per head grew by only 0.1% in 2024 and 0.9% in 2025',
               'Evaluation: per head is the better guide to living standards, and total GDP to the resources of the state. A government should publish both, with measures of distribution and services',
               'An overall assessment of whether governments should judge success by growth in real GDP per head and not total real GDP'],
              'Real, checked 24 Dec 2026. Real GDP: International Monetary Fund. Population on 1 July: Statistics Canada. Output per hour in business industries that do not depend on demand from the USA: Statistics Canada, May 2026. Population growth of about 2.5% a year in 2022 to 2024: C.D. Howe Institute, June 2026. The Bank of Canada official is Carolyn Rogers, March 2024.',
              facts='Statistics Canada and the IMF, 2026')
