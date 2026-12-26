"""Aggregate demand and supply, financial markets and monetary policy: more multiple choice (Leith, 26 Dec 2026). Twins of the AQA questions that had none, then new ones."""
from mcfig import *

def register(B):
    adsr(Topic(B, 'Aggregate demand and supply', 'mad'))
    finance(Topic(B, 'Financial markets and monetary policy', 'mfm'))

def adsr(T):
    CF, CO, MU, SR, LR, EQ = 'National income and the circular flow', 'Components of aggregate demand', 'The multiplier and accelerator', 'Short-run aggregate supply', 'Long-run aggregate supply', 'Macroeconomic equilibrium and shocks'
    mc, nu = T.mc, T.num
    AS1, AS2, LS1, LS2 = 'SRAS1', 'SRAS2', 'LRAS1', 'LRAS2'
    # ---- twins of past questions
    nu(MU, (1650, 'multiplier from a component of demand'), 'AQA 2017 P3 MCQ 16', 'An economy has spare capacity and a marginal propensity to consume of 0.75. Its exports rise by £8 billion.\n\nBy how much does national income rise in total?',
       32, [6, 8, 10.7, 24, 14], BN, 'The multiplier is 1 ÷ (1 − 0.75) = 4, and 4 × 8 = £32 billion. Of this, £8 billion is the first rise and £24 billion comes from the later rounds of spending.')
    f = adas('Long-run aggregate supply shifts right from LRAS1 to LRAS2 while AD does not change', lras=(42, 62), eq=((42, 58), (62, 38)))
    mc(LR, (1600, 'cause of an LRAS shift'), 'AQA 2017 P3 MCQ 18', 'Figure 1 shows a change in an economy. Which one of the following is most likely to have caused it?',
       'Better management has raised output per hour', ['A cut in the state pension', 'A fall in the price level', 'A rise in the exchange rate', 'Households have borrowed more'],
       'The long-run aggregate supply curve has shifted right, so the economy can produce more. Higher productivity does this. A lower price level is a result here and not a cause, and more borrowing by households would shift aggregate demand.', f)
    mc(SR, (1580, 'cause of a rightward SRAS shift'), 'AQA 2017 P3 MCQ 28', 'Which one of the following is most likely to shift the short-run aggregate supply curve to the right?',
       'A fall in the price of electricity for firms', ['A cut in the rate of income tax', 'A rise in the prices that firms can charge', 'A rise in the national minimum wage', 'A rise in VAT on business services'],
       'Lower costs let firms supply more at each price level. A higher price level causes a movement along the curve. A higher minimum wage or tax raises costs and shifts the curve left. Income tax affects demand first.')
    mc(CO, (1690, 'capital deepening'), 'AQA 2018 P3 MCQ 04', 'Capital deepening takes place when',
       'the amount of capital for each worker rises', ['firms replace machines that have worn out', 'investment falls to the level of depreciation', 'the number of workers rises faster than the amount of capital', 'capital and labour rise by the same percentage'],
       'More capital for each worker raises labour productivity. If capital and labour grow at the same rate, there is only capital widening. Replacing worn-out machines keeps the stock of capital where it was.')
    f = adas('Aggregate demand shifts left from AD1 to AD2 along an upward-sloping SRAS curve', ad=(14, -14), sras=(0,), eq=((57, 57), (43, 43)))
    mc(CO, (1610, 'cause of a fall in AD'), 'AQA 2018 P3 MCQ 12', 'Which one of the following is most likely to have caused the change in Figure 1?',
       'A fall in the confidence of firms about future sales', ['A fall in the rate of saving by households', 'A rise in the price of imported raw materials', 'A rise in spending by foreign tourists', 'A rise in unemployment benefits'],
       'Aggregate demand has shifted left. Firms that expect weak sales invest less. Less saving, more tourism and higher benefits would raise demand, and dearer raw materials would shift SRAS.', f)
    nu(CF, (1700, 'missing value from injections = withdrawals'), 'AQA 2018 P3 MCQ 13', 'An economy is in equilibrium. The table shows some of its yearly flows (£ billion).\n\n' + tab(['Flow', 'I', 'G', 'X', 'M', 'S'], ['£ billion', 150, 280, 210, 240, 130]) + '\n\nWhat is the value of taxation?',
       270, [250, 370, 330, 400, 510], BN, 'In equilibrium injections equal withdrawals: I + G + X = S + T + M. So 150 + 280 + 210 = 640 = 130 + T + 240, and T = £270 billion. Taxation need not equal government spending, and imports need not equal exports.')
    f = adas('AD shifts right and LRAS shifts right; the price level falls', ad=(-8, 8), lras=(34, 64), eq=((34, 58), (64, 44)))
    mc(EQ, (1680, 'pair of causes from a figure with two shifts'), 'AQA 2018 P3 MCQ 18', 'Figure 1 shows an economy that moves from one long-run equilibrium to another. Which pair of events could have caused this?',
       'More exports and more skilled immigration', ['Fewer exports and more skilled immigration', 'More exports and a shorter working week', 'Lower government spending and new technology', 'Higher taxes on incomes and a smaller population'],
       'Both curves have shifted right. Exports raise aggregate demand, and skilled immigrants raise capacity. As capacity grew by more than demand, the price level is lower.', f)
    f = adas('Short-run aggregate supply shifts left from SRAS1 to SRAS2 with AD unchanged', sras=(-14, 14), eq=((57, 43), (43, 57)))
    mc(SR, (1620, 'cause of an SRAS shift on a figure'), 'AQA 2019 P3 MCQ 04', 'Figure 1 shows a change in an economy. What could have caused it?',
       'Wages have risen faster than productivity', ['Consumers have become more optimistic', 'Firms have received a subsidy for energy', 'Productivity has risen faster than wages', 'The central bank has cut its interest rate'],
       'The SRAS curve has shifted left, so costs for each unit have risen. Wages that rise faster than output per worker do this. More optimism and lower interest rates shift aggregate demand to the right.', f)
    nu(MU, (1700, 'percentage change of the propensity to consume, then the multiplier'), 'AQA 2019 P3 MCQ 25', 'The marginal propensity to consume is 0.6. It then rises by 25%.\n\nWhat is the new value of the multiplier?',
       4, [2.5, 6.67, 1.33, 3.13, 2], N2, '25% of 0.6 is 0.15, so the new value is 0.75, and the multiplier is 1 ÷ 0.25 = 4. It was 2.5 before: a rise of 60%. Adding 25 percentage points would give 0.85 and a multiplier of 6.67.')
    mc(EQ, (1650, 'rise in demand with no spare capacity'), 'AQA Nov 2020 P3 MCQ 04', 'An economy is producing on its vertical long-run aggregate supply curve. Aggregate demand rises, and nothing else changes. In the long run',
       'the price level rises, and unemployment does not change', ['the price level and unemployment both fall', 'the price level does not change, and unemployment falls', 'the price level rises, and unemployment falls for good', 'neither the price level nor unemployment changes'],
       'Output can go above normal capacity for a while. Then wages and other costs rise, SRAS shifts left, and output and unemployment go back to where they were, at a higher price level.')
    mc(MU, (1640, 'multiplier works in both directions'), 'AQA Nov 2020 P3 MCQ 06', 'The multiplier in a country is 2. Which statement is correct?',
       'A fall of £3 billion in investment lowers national income by £6 billion', ['A fall of £6 billion in investment lowers national income by £3 billion', 'A rise of £3 billion in national income raises investment by £6 billion', 'A rise of £3 billion in saving raises national income by £6 billion', 'National income is always twice as large as investment'],
       'The multiplier is the change in national income divided by the first change in spending that caused it. It applies to falls as well as rises, and to changes and not to totals. More saving is a withdrawal, which lowers income.')
    f = sketch([(dem(-14), 'AD1'), (dem(18), 'AD2'), ([(40, 0), (40, 95)], LS1, -14, -5), ([(60, 0), (60, 95)], LS2, -14, -5)], 'Real GDP', 'Price level', 'AD shifts right from AD1 to AD2 and LRAS shifts right from LRAS1 to LRAS2; the price level rises', guides=[(40, 46, 'Y1', 'P1'), (60, 58, 'Y2', 'P2')])
    mc(EQ, (1690, 'compares sizes of two shifts'), 'AQA Nov 2020 P3 MCQ 26', 'Figure 1 shows how an economy changed over ten years. Which one of the following is the best description?',
       'It grew, and demand rose by more than capacity', ['It grew, and capacity rose by more than demand', 'It grew, although capacity did not change', 'It shrank, as the price level rose', 'It had deflation, as LRAS shifted right'],
       'Real GDP rose from Y1 to Y2, so there was long-run growth. The price level also rose, from P1 to P2, which shows that aggregate demand grew by more than the economy\'s capacity.', f)
    mc(CF, (1590, 'injection'), 'AQA 2024 P3 MCQ 07', 'Which list contains only injections into the circular flow of income?',
       'Exports, government spending and investment', ['Exports, imports and investment', 'Government spending, saving and taxation', 'Imports, saving and taxation', 'Investment, saving and government spending'],
       'Injections add spending that does not come from households\' current income: I, G and X. Saving, taxes and imports take money out of the flow.')
    f = sketch([(dem(), 'AD'), (sup(-18), AS2), (sup(10), AS1, -20, -8), ([(45, 0), (45, 95)], LS1, -24, -5), ([(59, 0), (59, 95)], LS2, -10, -5)], 'Real GDP', 'Price level', 'SRAS and LRAS both shift right with AD unchanged', guides=[(45, 55, 'Y1', 'P1'), (59, 41, 'Y2', 'P2')])
    mc(LR, (1660, 'cause of joint supply shifts'), 'AQA 2024 P3 MCQ 23', 'Figure 1 shows a change in an economy. Which one of the following is the most likely cause?',
       'New machines that lower costs and raise capacity', ['A lower exchange rate', 'A rise in consumption', 'A temporary fall in the price of oil', 'Higher spending by the government on benefits'],
       'Both the short-run and the long-run supply curve have shifted right. New machines lower the cost of each unit and raise what can be produced. A temporary fall in the price of oil would shift only SRAS.', f)
    mc(EQ, (1720, 'tax cut and cost rise together'), 'AQA Specimen P3 MCQ 08', 'The price of imported gas rises sharply. At the same time income tax is cut. What is certain to happen, if nothing else changes?',
       'The price level rises', ['Real GDP falls', 'Real GDP rises', 'The price level does not change', 'Unemployment falls'],
       'Dearer gas shifts SRAS left, and the tax cut shifts AD right. Both raise the price level. Their effects on real GDP work against each other, so it depends on which shift is larger.')
    mc(SR, (1580, 'cause of a leftward SRAS shift'), 'AQA Specimen P3 MCQ 09', 'Which event would be most likely to shift the short-run aggregate supply curve to the left?',
       'A new tax on the energy used by firms', ['A cut in Bank Rate', 'A fall in consumer confidence', 'A fall in the price of wheat', 'A rise in the price level'],
       'The tax raises firms\' costs, so they supply less at each price level. Lower confidence and Bank Rate affect demand, and cheaper wheat lowers costs.')
    nu(MU, (1690, 'injection needed for a given rise in income'), 'AQA Specimen P3 MCQ 19', 'National income has to rise by £60 billion to reach full employment. The marginal propensity to consume is 0.75, and prices are constant.\n\nWhat rise in investment would be enough?',
       15, [45, 60, 240, 80, 20], BN, 'The multiplier is 1 ÷ 0.25 = 4, and 60 ÷ 4 = £15 billion. The rest of the rise comes from the extra consumption that the investment sets off.')
    f = sketch([(dem(), 'AD'), (sup(-16), AS1), (sup(16), AS2, -20, -8), ([(42, 0), (42, 95)], LS2, -34, -5), ([(58, 0), (58, 95)], LS1, -4, -5)], 'Real GDP', 'Price level', 'SRAS and LRAS both shift left with AD unchanged', guides=[(58, 42, 'Y1', 'P1'), (42, 58, 'Y2', 'P2')])
    mc(EQ, (1700, 'lasting supply shock'), 'AQA 2022 P3 MCQ 12', 'Figure 1 shows the effects of an event on an economy. Which event is most likely to have caused them?',
       'An earthquake that destroys ports and factories', ['A strike by train drivers that lasts a week', 'A fall in the confidence of consumers', 'A large rise in Bank Rate', 'The discovery of a new gas field'],
       'Both supply curves have shifted left, so the economy can now produce less. Lost ports and factories cannot be used until they are rebuilt. A short strike would affect only SRAS, and weaker confidence would shift AD.', f)
    mc(LR, (1690, 'how technology affects both supply curves'), 'AQA 2022 P3 MCQ 15', 'Robots become cheaper, and firms in most industries begin to use them. What is the most likely effect on aggregate supply?',
       'SRAS and LRAS both shift to the right', ['SRAS and LRAS both shift to the left', 'SRAS shifts to the right, and LRAS does not change', 'There is a movement along SRAS, and LRAS does not change', 'LRAS shifts to the left, as fewer workers are needed'],
       'Robots lower the cost of each unit (SRAS) and raise the output that is possible with the same workers (LRAS). Some workers lose their jobs at first, but the capacity of the economy has not become smaller.')
    mc(CF, (1570, 'injection of income'), 'AQA AS 2023 P2 MCQ 01', 'A French family spends its holiday in Cornwall. For the UK this spending is',
       'an injection, because it is an export of services', ['a withdrawal, because the family is foreign', 'a withdrawal, because it is an import of services', 'an injection, because it is investment', 'neither, because no goods leave the country'],
       'Money from abroad enters the UK\'s circular flow. Tourism by foreigners is an export of services although nothing crosses the border. When a UK family goes to France it is an import and so a withdrawal.')
    mc(EQ, (1640, 'both curves shift right'), 'AQA AS 2023 P2 MCQ 04', 'Short-run aggregate supply and aggregate demand both shift to the right. What is certain?',
       'Real GDP rises', ['Real GDP and the price level both rise', 'The price level falls', 'The price level rises', 'Real GDP does not change'],
       'Both shifts raise output. More demand raises the price level and more supply lowers it, so the price level can move either way.')
    nu(CF, (1610, 'expenditure method'), 'AQA AS 2023 P2 MCQ 06', 'The table shows an economy in a year (£ billion).\n\n' + tab(['Item', 'C', 'I', 'G', 'X', 'M', 'Benefits'], ['£ billion', 900, 210, 300, 250, 280, 120]) + '\n\nBenefits are payments such as pensions and are not part of G. What is GDP?',
       1380, [1500, 1940, 1660, 1410, 1440], lambda v: BN(v), 'C + I + G + (X − M) = 900 + 210 + 300 + 250 − 280 = £1 380 billion. Benefits are transfer payments. They are not spending on output, and they appear in C when people spend them.')
    mc(SR, (1650, 'productivity against wages'), 'AQA AS 2023 P2 MCQ 19', 'Output per worker rises by 4% and wages by 2%. Nothing else changes. What is the most likely effect?',
       'Costs for each unit fall, so SRAS shifts right', ['Costs for each unit fall, so SRAS shifts left', 'Costs for each unit rise, so SRAS shifts left', 'Costs for each unit rise, so SRAS shifts right', 'Costs for each unit do not change'],
       'Each worker costs 2% more but makes 4% more, so labour cost for each unit falls by about 2%. Firms are willing to supply more at every price level.')
    f = sketch([(dem(-12), 'AD2'), (dem(12), 'AD1'), (sup(-12), AS1), (sup(12), AS2, -20, -8)], 'Real GDP', 'Price level', 'AD shifts left from AD1 to AD2 and SRAS shifts left from SRAS1 to SRAS2', guides=[(62, 50, 'Y1', 'P1, P2'), (38, 50, 'Y2', None)])
    mc(EQ, (1680, 'pair of events from two leftward shifts'), 'AQA AS 2022 P2 MCQ 02', 'Figure 1 shows a change in an economy from AD1 and SRAS1 to AD2 and SRAS2. Which pair of events could have caused it?',
       'Lower exports and higher energy prices', ['Higher exports and higher energy prices', 'Higher investment and lower wages', 'Lower exports and lower energy prices', 'Lower income tax and a lower minimum wage'],
       'Both curves have shifted left. Fewer exports reduce aggregate demand, and dearer energy raises costs. Here the two effects on the price level cancel, but both lower real GDP.', f)
    mc(MU, (1620, 'accelerator'), 'AQA AS 2022 P2 MCQ 10', 'Which statement describes the accelerator?',
       'A faster rise in national income leads firms to invest more', ['A rise in investment leads to a larger rise in national income', 'A rise in investment leads to lower interest rates', 'A rise in national income leads households to save more', 'A rise in the price level leads firms to produce more'],
       'Firms need more machines when output is growing, so net investment depends on the change in income. A rise in investment that leads to a larger rise in income is the multiplier. The two can work together and make the economic cycle stronger.')
    mc(EQ, (1590, 'short-lived shock to supply'), 'AQA AS 2022 P2 MCQ 13', 'A hurricane destroys crops, but does no other damage. What is the most likely short-run effect on the country?',
       'A higher price level and lower real GDP', ['A higher price level and higher real GDP', 'A lower price level and higher real GDP', 'A lower price level and lower real GDP', 'No change, as crops are a primary product'],
       'Food becomes scarcer and dearer, and costs rise for firms that use it, so SRAS shifts left. Next year\'s harvest can be normal again, so LRAS is hardly affected.')
    nu(MU, (1680, 'multiplier for a withdrawal through imports'), 'AQA AS 2022 P2 MCQ 15', 'The multiplier is 2.5. Exports rise by £10 billion, and households switch £4 billion of spending from home-made goods to imports.\n\nWhat is the total effect on national income?',
       15, [6, 25, 35, 10, 21], BN, 'The net change in spending on home output is 10 − 4 = £6 billion, and 6 × 2.5 = £15 billion. The switch to imports takes demand away from home firms, so it sets off the multiplier in the other direction.')
    mc(CF, (1600, 'effect of injections above withdrawals'), 'AQA AS 2018 P2 MCQ 02', 'Planned injections are greater than planned withdrawals. What will happen to national income?',
       'It will rise until withdrawals have grown to equal injections', ['It will fall until injections have fallen to equal withdrawals', 'It will not change, as the two are always equal', 'It will rise without limit', 'It will rise until exports are equal to imports'],
       'More money enters the flow than leaves it, so firms sell more and produce more. As income rises, saving, taxes and imports rise too, until the flow is in balance again.')
    mc(MU, (1640, 'accelerator applied'), 'AQA AS 2018 P2 MCQ 06', 'Demand for bicycles rises by 10%, and orders for machines that make bicycles rise by 60%. What explains this?',
       'The accelerator', ['The marginal propensity to import', 'The multiplier', 'The paradox of thrift', 'The wealth effect'],
       'Most orders for machines usually replace worn-out ones. When output has to grow, firms need extra machines on top, so orders rise by a much larger percentage than sales.')
    mc(CO, (1560, 'definition of saving'), 'AQA AS 2018 P2 MCQ 08', 'In economics, saving is',
       'the part of disposable income that is not spent on consumption', ['spending by firms on new capital', 'the money that a household has in the bank', 'the part of income that is paid in tax', 'the purchase of shares by a company'],
       'Saving is a flow out of income over a period. The money already in the bank is a stock: savings, or wealth. Spending by firms on capital is investment.')
    f = sketch([(dem(-14), 'AD1'), (dem(14), 'AD2'), (sup(), 'SRAS'), ([(50, 0), (50, 95)], 'LRAS', -14, -5)], 'Real GDP', 'Price level', 'AD1 crosses SRAS left of LRAS and AD2 crosses SRAS right of LRAS', guides=[(43, 43, 'Y1', 'P1'), (57, 57, 'Y2', 'P2')])
    mc(EQ, (1690, 'reads output gaps before and after a shift'), 'AQA AS 2018 P2 MCQ 10', 'Figure 1 shows a rise in aggregate demand. How does the output gap change?',
       'From negative to positive', ['From positive to negative', 'From negative to no gap', 'It is positive before and after', 'It is negative before and after'],
       'At Y1 output is below normal capacity (LRAS): a negative gap. At Y2 it is above: a positive gap. This cannot last, because costs rise and SRAS shifts left until output is back at LRAS.', f)
    mc(CO, (1610, 'effect of an appreciation on demand'), 'AQA AS 2018 P2 MCQ 15', 'A country\'s currency rises by 10%. What is the most likely direct effect on its aggregate demand and short-run aggregate supply?',
       'AD falls and SRAS rises', ['AD and SRAS both fall', 'AD and SRAS both rise', 'AD rises and SRAS falls', 'AD falls and SRAS does not change'],
       'Exports become dearer abroad and imports cheaper at home, so net exports fall. Imported materials and fuel cost less, so firms\' costs fall and SRAS shifts right. Both effects lower the price level.')
    mc(SR, (1580, 'effect of cheaper oil'), 'AQA AS 2018 P2 MCQ 19', 'The world price of oil halves. What is the most likely effect on a country that imports all of its oil?',
       'Higher real GDP and lower inflation', ['Higher real GDP and higher inflation', 'Lower real GDP and higher inflation', 'Lower real GDP and lower inflation', 'No change in either'],
       'Costs of transport and production fall, so SRAS shifts right. Households also spend less on fuel and have more left for other goods. A country that exports oil would lose income.')
    # ---- new
    mc(CF, (1650, 'three measures of national income'), 'AQA 2022 P3 MCQ 13 (shape)', 'Why should national output, national income and national expenditure be equal?',
       'What is produced is bought by someone and pays income to those who made it', ['All income is spent on consumption', 'The government makes sure that its budget balances', 'Exports are always equal to imports', 'All the figures are measured by the same method'],
       'They are three ways to measure one flow. Goods that are not sold count as investment in stocks, so the identity holds. Published figures differ because the data are incomplete.')
    mc(CO, (1580, 'effect of interest rates on components'), 'AQA 2022 P3 MCQ 14 (shape)', 'Why does lower interest usually raise consumption?',
       'Loans are cheaper, and saving brings a smaller reward', ['Firms pay lower wages when interest falls', 'Households have to repay their loans sooner', 'Saving brings a larger reward', 'The price level falls when interest falls'],
       'Households buy more on credit, and those with variable mortgages have more left to spend. Savers lose income, which works the other way, but borrowers tend to spend more of each extra pound.')
    nu(CO, (1700, 'marginal and average propensities'), 'AQA 2022 P3 MCQ 14 (shape)', 'A household\'s disposable income rises from £30 000 to £34 000. Its consumption rises from £28 500 to £31 300.\n\nWhat is its marginal propensity to save?',
       0.3, [0.7, 0.05, 0.08, 0.92, 0.25], N2, 'Income rises by £4 000 and consumption by £2 800, so saving rises by £1 200. 1 200 ÷ 4 000 = 0.30. The average propensity to save, 2 700 ÷ 34 000, is only 0.08.')
    mc(CO, (1690, 'investment and expectations'), 'AQA 2022 P3 MCQ 14 (shape)', 'Interest rates fall to almost zero, but business investment hardly rises. What is the most likely reason?',
       'Firms expect weak demand and have unused capacity', ['Firms can borrow more cheaply than before', 'Investment is a withdrawal from the circular flow', 'Lower interest rates raise the cost of machines', 'Savers put more money into banks'],
       'Cheap loans are no reason to buy machines that would stand idle. Expected sales often matter more for investment than interest rates do. This limits monetary policy in a deep recession.')
    nu(MU, (1610, 'multiplier from a table of rounds'), 'AQA 2023 P3 MCQ 23 (shape)', 'The government spends an extra £100 million. This leads to extra spending of £80 million in the next round, £64 million in the third, and so on.\n\nWhat is the total rise in national income?',
       500, [244, 400, 180, 125, 800], MN, 'Each round is 0.8 times the one before, so the marginal propensity to consume is 0.8 and the multiplier 1 ÷ 0.2 = 5. The total is £500 million. The first three rounds add up to only £244 million.')
    mc(MU, (1720, 'what makes the multiplier smaller in practice'), 'AQA 2023 P3 MCQ 23 (shape)', 'Which one of the following would make the multiplier in a country smaller?',
       'Households spend a larger share of extra income on imports', ['Households save a smaller share of extra income', 'Tax rates on income are lowered', 'The economy has more spare capacity', 'The marginal propensity to consume home goods rises'],
       'Spending on imports leaves the circular flow, so less is passed on to home firms in each round. This is why small open economies have small multipliers. The other changes would keep more of the spending in the flow.')
    mc(LR, (1590, 'LRAS and the PPF'), 'AQA 2024 P3 MCQ 21 (shape)', 'A shift of the long-run aggregate supply curve to the right shows the same thing as',
       'an outward shift of the production possibility frontier', ['a movement along the production possibility frontier', 'a move from inside the frontier to a point on it', 'an inward shift of the production possibility frontier', 'a rise in aggregate demand'],
       'Both show that the economy can produce more. A move from inside the frontier onto it means that idle resources are used: output rises, but capacity does not.')
    mc(LR, (1660, 'institutions as a determinant'), 'AQA 2024 P3 MCQ 21 (shape)', 'Which change would shift a country\'s long-run aggregate supply curve to the left?',
       'Young, skilled workers move abroad for good', ['A fall in government spending on pensions', 'A higher rate of VAT', 'A recession in its main trading partner', 'A rise in the savings ratio'],
       'Fewer skilled workers means less capacity. The others affect aggregate demand or, in the case of VAT, short-run supply. A higher savings ratio may even help capacity later, if the savings pay for investment.')
    mc(EQ, (1870, 'self-correction and its assumption'), 'AQA 2022 P3 MCQ 12 (shape)', 'An economy has a negative output gap. A free-market economist says that it will return to normal capacity without help. Which change does this depend on?',
       'Wages and other costs fall, so SRAS shifts to the right', ['The government raises its spending, so AD shifts to the right', 'Wages rise, so SRAS shifts to the left', 'Workers leave the country, so LRAS shifts to the left', 'The central bank cuts interest rates, so AD shifts to the right'],
       'With high unemployment workers accept lower wages, costs fall, firms supply more at each price level, and output rises to normal capacity. Keynesians reply that wages hardly fall, so the gap could last for years. The two policies would be help, not self-correction.')

def finance(T):
    MM, BS, BK, MP, RG = 'Money and financial markets', 'Bonds and shares', 'Commercial and investment banks', 'Monetary policy', 'Regulation and financial stability'
    mc, nu = T.mc, T.num
    # ---- twins of past questions
    mc(BK, (1690, 'loan on a balance sheet'), 'AQA 2017 P3 MCQ 20', 'A commercial bank grants a loan of £10 000 to a customer and adds the money to the customer\'s current account. How does the bank\'s balance sheet change?',
       'Assets and liabilities both rise by £10 000', ['Assets fall and liabilities rise by £10 000', 'Assets rise by £10 000 and liabilities do not change', 'Assets do not change and liabilities rise by £10 000', 'Assets and liabilities both fall by £10 000'],
       'The loan is an asset, because the customer owes the bank £10 000. The deposit is a liability, because the bank owes it to the customer. New money has been created. The two sides of the balance sheet remain equal.')
    nu(BS, (1650, 'price of a bond from coupon and yield'), 'AQA 2017 P3 MCQ 21', 'A bond with no maturity date pays £24 a year. Its yield is 3%.\n\nWhat is its market price?',
       800, [72, 720, 7200, 125, 824], P0, 'Yield = coupon ÷ price, so price = 24 ÷ 0.03 = £800. If the yield rose to 4%, the price would fall to £600: price and yield move in opposite directions.')
    mc(MM, (1580, 'money market against capital market'), 'AQA 2017 P3 MCQ 22', 'What is the main difference between the money market and the capital market?',
       'The money market is for short-term finance and the capital market for long-term finance', ['The money market is for cash and the capital market for machines', 'The money market is for governments and the capital market for firms', 'The money market is for households and the capital market for banks', 'The money market is for pounds and the capital market for foreign currencies'],
       'Loans in the money market last from one night up to about a year. Shares and bonds that raise money for many years are sold in the capital market. Governments and firms use both. Currencies are traded in the foreign exchange market.')
    mc(MP, (1690, 'directions of the variables under QE'), 'AQA 2018 P3 MCQ 07', 'Which row shows the effects that a central bank expects when it buys large amounts of government bonds?\n\n' + tab(['Row', 'Bond price', 'Bond yield', 'Spending'], ['1', 'rises', 'rises', 'rises'], ['2', 'rises', 'falls', 'rises'], ['3', 'falls', 'rises', 'falls'], ['4', 'falls', 'falls', 'rises']),
       'Row 2', ['Row 1', 'Row 3', 'Row 4'],
       'Buying raises the demand for bonds, so their price goes up and the yield goes down. Those who sold the bonds have money to lend or invest, and borrowing becomes cheaper, so spending should rise. Price and yield never move in the same direction.')
    mc(RG, (1610, 'systemic risk'), 'AQA 2018 P3 MCQ 17', 'Why is the failure of a large bank a greater risk to the economy than that of a large shoe shop?',
       'Other banks have lent to it and may fail as well', ['Banks employ more people than shops', 'Banks sell their services abroad', 'A bank\'s customers are always richer', 'A shop\'s customers cannot buy shoes elsewhere'],
       'Banks lend to each other, and people may lose trust in all of them at once. If credit dries up, firms in every industry suffer. This is systemic risk. When a shoe shop closes, its rivals gain customers.')
    f = adas('AD shifts left from AD1 to AD2 along SRAS', ad=(12, -12), sras=(0,), eq=((56, 56), (44, 44)))
    mc(MP, (1590, 'interest rates and AD'), 'AQA 2018 P3 MCQ 25', 'Which change in monetary policy could have caused the shift from AD1 to AD2 in Figure 1?',
       'A rise in Bank Rate', ['A cut in Bank Rate', 'A rise in income tax', 'More purchases of bonds by the central bank', 'A promise to keep interest rates low for years'],
       'Aggregate demand has fallen. A higher Bank Rate makes loans dearer, raises the reward for saving and pushes the exchange rate up. The other monetary changes would raise demand. Income tax belongs to fiscal policy.', f)
    nu(MM, (1660, 'quantity equation with constant velocity'), 'AQA 2019 P3 MCQ 09', 'The velocity of circulation is constant. In a year the money supply grows by 7% and real output by 3%.\n\nUsing MV = PQ, what is the approximate rate of inflation?',
       4, [10, 7, 3, 2.3, 21], PC1, 'If V does not change, the growth of P is about the growth of M minus the growth of Q: 7 − 3 = 4%. The exact figure is 1.07 ÷ 1.03 = 3.9%. Money that grows only as fast as output causes no inflation in this theory.')
    mc(BS, (1670, 'gearing explained and compared'), 'AQA 2019 P3 MCQ 20', 'Gearing is the share of a company\'s long-term finance that comes from borrowing. Which action would raise a company\'s gearing?',
       'Selling bonds to pay for a new factory', ['Selling new shares to repay a loan', 'Using profit to repay a loan', 'Paying for a new factory with money from new shares', 'Keeping its profit in place of paying dividends'],
       'Bonds are borrowing, so debt becomes a larger share of the total. A highly geared company has to pay interest in bad years as well, so it is riskier. New shares and profit that is kept raise the owners\' share and lower gearing.')
    mc(MP, (1690, 'why inflation may stay low after QE'), 'AQA 2019 P3 MCQ 21', 'A central bank has bought many bonds, but inflation is still below target. Which event would be most likely to bring inflation up to the target?',
       'Banks start to lend more of their extra money', ['Households repay more of their debts', 'The exchange rate rises', 'The velocity of circulation falls', 'The government cuts its spending'],
       'New money raises prices only if it is spent. When banks lend it, spending goes up and aggregate demand rises. Repaying debts, public spending cuts and slower circulation of money mean less demand, and a higher exchange rate makes imports cheaper.')
    mc(RG, (1680, 'purpose of capital and liquidity ratios'), 'AQA 2019 P3 MCQ 23', 'Regulators set a minimum liquidity ratio for banks. What is it meant to make sure of?',
       'That a bank can pay customers who want their money back', ['That a bank\'s owners bear its losses', 'That a bank makes a profit each year', 'That a bank lends only to customers with a job', 'That a bank keeps its interest rates low'],
       'Liquidity means having enough cash, or assets that can be turned into cash quickly. The rule that owners\' money must be there to absorb losses is the capital ratio. A bank can fail for lack of either.')
    mc(BS, (1700, 'market interest rates and existing bonds'), 'AQA Nov 2020 P3 MCQ 09', 'Market interest rates fall. What happens to a government bond that was sold last year?',
       'Its price rises and its yield falls', ['Its price and its yield both fall', 'Its price and its yield both rise', 'Its price falls and its yield rises', 'Its price does not change, as its coupon is fixed'],
       'The bond pays more than new bonds do, so investors want it, and its price goes up. The coupon stays the same, so as a share of the higher price the yield is lower. Buying goes on until the yield is in line with the market.')
    mc(RG, (1700, 'financial stability effect of low rates'), 'AQA Nov 2020 P3 MCQ 10', 'Why might a very low Bank Rate for many years be a danger to financial stability?',
       'Households and firms take on more debt, and house prices rise far above incomes', ['Banks make more profit from each loan', 'Fewer people want to borrow money', 'Savers keep more money in banks', 'The government pays more interest on its debt'],
       'Cheap credit encourages borrowing and the search for higher returns in riskier assets. When rates go up, some borrowers cannot pay. That is why the Financial Policy Committee can limit risky lending while Bank Rate is set for inflation.')
    mc(MM, (1690, 'reads money growth and inflation data'), 'AQA Nov 2020 P3 MCQ 13', 'The table shows yearly money growth and inflation in a country.\n\n' + tab(['Year', 1, 2, 3, 4, 5], ['Money %', 4, 12, 11, 5, 4], ['Inflation %', 2, 2, 5, 8, 4]) + '\n\nWhich statement do the data best support?',
       'Inflation may follow money growth after one or two years', ['Inflation always equals money growth in the same year', 'Money growth has nothing to do with inflation', 'Higher inflation causes faster money growth a year later', 'The price level fell in year 5'],
       'Money growth jumps in years 2 and 3, and inflation in years 3 and 4. This fits the idea that money affects prices with a delay, but five years prove little, and something else could have caused both. In year 5 inflation is lower but prices still rise.')
    mc(RG, (1620, 'moral hazard'), 'AQA Nov 2020 P3 MCQ 24', 'Which one of the following is an example of moral hazard in banking?',
       'Bankers take larger risks because taxpayers will pay if things go wrong', ['Bankers charge higher interest to customers with poor credit records', 'Depositors move their money to a bank that is safer', 'Regulators make banks hold more capital', 'Savers do not know how risky a bank\'s loans are'],
       'Moral hazard means taking more risk because someone else bears the cost. Not knowing the risk is asymmetric information. Charging more for risky loans is a normal reaction to risk.')
    mc(MM, (1690, 'store of value when prices fall'), 'AQA 2024 P3 MCQ 15', 'Prices in a country fall every year. Which function does money perform better than when prices rise?',
       'Store of value', ['Creator of credit', 'Medium of exchange', 'Standard of deferred payment for borrowers', 'Unit of account'],
       'Cash buys more each year, so it holds its value well, even without interest. That is also the danger: people put off spending. For borrowers it is bad news, as they repay in money that is worth more.')
    mc(BK, (1650, 'conflict between liquidity and profit'), 'AQA 2024 P3 MCQ 24', 'Why does a commercial bank not keep all of its assets in cash?',
       'Cash earns no interest, so the bank would make no profit', ['Cash is a liability of the bank', 'Cash is the least liquid asset', 'Customers never ask for cash', 'The law bans banks from holding cash'],
       'A bank has to balance three aims. Cash is liquid and safe but earns nothing. Long-term loans earn the most but cannot be turned into cash quickly, and some may not be repaid.')
    mc(MM, (1570, 'ranks assets'), 'AQA Specimen P3 MCQ 11', 'Which one of these assets is the least liquid?',
       'A factory', ['A bank note', 'A government bond', 'A share in a large company', 'Money in a current account'],
       'An asset is liquid if it can be turned into cash quickly without losing value. Selling a factory can take years, and the price is uncertain. Bonds and shares of large companies can be sold within seconds.')
    nu(MM, (1700, 'velocity from a table'), 'AQA Specimen P3 MCQ 23', 'The table shows an economy in two years.\n\n' + tab(['Year', 'M (£bn)', 'P (index)', 'Q (£bn)'], [1, 500, '1.00', '2 000'], [2, 600, '1.08', '2 000']) + '\n\nM is the money supply, P the price level and Q real output. How did the velocity of circulation change?',
       -10, [8, 20, -12, 0, -11.1], lambda v: 'It did not change' if v == 0 else ('It rose by ' if v > 0 else 'It fell by ') + fmt(abs(F(v)), 1) + '%', 'V = PQ ÷ M. Year 1: 2 000 ÷ 500 = 4. Year 2: 1.08 × 2 000 ÷ 600 = 3.6. That is a fall of 10%. As money was spent less often, prices rose by 8% and not by 20%.')
    nu(BS, (1690, 'price change when the yield changes'), 'AQA Specimen P3 MCQ 25', 'A bond with no maturity date pays £50 a year and costs £1 000. The yield on similar bonds rises to 8%.\n\nBy how much is the price of the bond likely to fall?',
       375, [30, 80, 625, 300, 400], P0, 'The new price gives a yield of 8%: 50 ÷ 0.08 = £625. So the price falls by £375. £625 is the new price and not the fall.')
    mc(MM, (1640, 'instrument of the money market'), 'AQA Nov 2021 P3 MCQ 14', 'A government needs money for three months, until its tax revenue comes in. What is it most likely to sell?',
       'Treasury bills', ['Corporate bonds', 'Ordinary shares', 'Thirty-year bonds', 'Reserves of gold'],
       'Treasury bills are short-term loans, often for three months, sold in the money market. Long-term bonds belong to the capital market and would cost interest for thirty years.')
    mc(MM, (1690, 'who uses which market'), 'AQA Nov 2021 P3 MCQ 26', 'Which one of the following takes place in the money market?',
       'A bank lends £50 million to another bank for one night', ['A company sells shares to the public for the first time', 'A family takes out a mortgage for 25 years', 'A tourist changes pounds into euros', 'A water company sells bonds that will be repaid in 2050'],
       'The money market is for short-term lending. New shares and long bonds belong to the capital market, and euros to the foreign exchange market.')
    mc(BK, (1640, 'link from lending to the money supply'), 'AQA 2023 P3 MCQ 06', 'Customers repay more loans to their banks than the banks grant in new loans. What happens to the money supply?',
       'It falls, because repaid loans reduce deposits', ['It falls, because the central bank destroys bank notes', 'It does not change, as only the central bank creates money', 'It rises, because banks now have more cash', 'It rises, because banks make more profit'],
       'A loan creates a deposit, and repaying it takes the money out of the customer\'s account again. Most money is bank deposits, so when lending shrinks, broad money shrinks too.')
    mc(MM, (1760, 'assumptions of the quantity theory'), 'AQA 2023 P3 MCQ 12', 'Monetarists use MV = PQ to argue that faster money growth leads only to inflation in the long run. Which two things do they take to be unaffected by the money supply?',
       'V and Q', ['M and P', 'M and V', 'P and Q', 'P and V'],
       'If the velocity of circulation (V) is stable and output (Q) depends on capacity and not on money, a rise in M must show up in P. Critics point out that V fell sharply after 2008 while money was being created.')
    mc(MP, (1680, 'QE and the money supply'), 'AQA 2023 P3 MCQ 18', 'A central bank buys bonds from a pension fund with newly created money. Which one of the following happens first?',
       'The pension fund has more money in its bank account', ['The government\'s tax revenue rises', 'The price of bonds falls', 'The rate of inflation rises', 'The central bank has fewer assets'],
       'The purchase adds to deposits, so the money supply rises at once. The fund then looks for other assets, their prices rise and yields fall, borrowing gets cheaper, and only later may spending and inflation rise.')
    mc(MM, (1680, 'broad money that is not narrow money'), 'AQA 2025 P3 MCQ 17', 'Which one of the following is part of broad money but not of narrow money?',
       'A deposit that can be taken out only after one year', ['A £10 note in a wallet', 'Coins in the till of a shop', 'Shares in a commercial bank', 'Money in a current account that can be spent today'],
       'Narrow money is cash and money that can be used at once. Broad money also includes savings that take time to reach. Shares are not money at all, because their price changes from day to day.')
    mc(MP, (1580, 'effect of lower Bank Rate'), 'AQA AS 2022 P2 MCQ 09', 'Which one of the following is a likely effect of a cut in Bank Rate?',
       'Firms borrow more to buy machines', ['Households save a larger part of their income', 'Mortgage payments rise', 'The pound rises in value', 'The demand for houses falls'],
       'Cheaper loans make more projects worthwhile. Saving pays less, variable mortgages cost less, demand for houses rises, and the pound tends to fall as investors look for higher interest abroad.')
    mc(MP, (1580, 'aim of UK monetary policy'), 'AQA AS 2022 P2 MCQ 12', 'What is the main target of the Bank of England\'s Monetary Policy Committee?',
       'A rate of consumer price inflation of 2%', ['A rate of unemployment of 4%', 'A budget deficit below 3% of GDP', 'A fixed exchange rate against the euro', 'A rate of growth of 2.5% a year'],
       'The government sets the target and the committee sets Bank Rate to meet it. It also supports growth and jobs, but only as long as inflation is on target. The budget is up to the government.')
    mc(MP, (1650, 'time lag and forecasts'), 'AQA AS 2022 P2 MCQ 20', 'Inflation is 3.5%, but the central bank does not raise its interest rate. Which reason would best explain this?',
       'It expects inflation to fall to the target by itself within two years', ['It wants inflation to stay above the target', 'A higher interest rate would raise inflation at once', 'Interest rates affect prices within a few days', 'The government needs higher tax revenue'],
       'A change in the interest rate takes up to two years to have its full effect on prices. So the bank looks at the forecast and not at today\'s figure. If a rise in energy prices will soon drop out of the yearly rate, acting now could push inflation below target.')
    mc(MP, (1570, 'who sets policy'), 'AQA AS 2018 P2 MCQ 01', 'Which one of the following is an instrument of monetary policy?',
       'The purchase of bonds by the central bank', ['The budget deficit', 'The rate of corporation tax', 'The state pension', 'A tariff on imports'],
       'Monetary policy works through interest rates, the supply of money and credit, and the exchange rate. Taxes, benefits and the budget are part of fiscal policy, and tariffs of trade policy.')
    mc(MP, (1640, 'transmission through the exchange rate'), 'AQA AS 2018 P2 MCQ 14', 'A central bank raises its interest rate. How is this likely to affect inflation through the exchange rate?',
       'The currency rises, so imports are cheaper and inflation falls', ['The currency falls, so imports are dearer and inflation rises', 'The currency falls, so exports rise and inflation falls', 'The currency rises, so exports are cheaper and inflation rises', 'The currency does not change, as only trade affects it'],
       'Higher interest attracts money from abroad, which raises demand for the currency. Imported goods and materials cost less. Exports become dearer for foreigners, so aggregate demand is lower as well.')
    mc(MP, (1690, 'policy for weak growth with low inflation'), 'AQA AS 2018 P2 MCQ 18', 'An economy has a negative output gap and inflation of 0.5%, against a target of 2%. Which monetary policy fits best?',
       'A lower interest rate and more purchases of bonds', ['A higher interest rate and more purchases of bonds', 'A higher interest rate and sales of bonds', 'A lower interest rate and higher capital ratios for banks', 'Lower taxes and higher spending'],
       'Both measures raise aggregate demand, which helps output and lifts inflation towards the target. Higher capital ratios would limit lending, and taxes and spending belong to fiscal policy.')
    # ---- new
    nu(BS, (1700, 'total return of a share'), 'AQA 2024 P3 MCQ 13 (shape)', 'An investor buys a share for £8.00, receives a dividend of £0.40 and sells it a year later for £7.80.\n\nWhat return, as a percentage of the price paid, did the investor make?',
       2.5, [5, -2.5, 7.5, 2.6, -7.5], SP1, 'Income of 40p less a fall in price of 20p is 20p, and 0.20 ÷ 8.00 = 2.5%. The dividend yield of 5% leaves out the loss on the price.')
    mc(BS, (1590, 'shares against bonds'), 'AQA 2024 P3 MCQ 13 (shape)', 'Which one of the following is true of a share but not of a bond?',
       'Its holder is a part-owner of the company', ['It can be sold to another investor', 'It pays a fixed sum of interest each year', 'It is repaid on a fixed date', 'Its price can change from day to day'],
       'Shareholders own the company and may get dividends that depend on profit. Bondholders lend to it and get fixed interest and their money back on a set date. Both can be traded, at prices that change.')
    mc(BS, (1740, 'why bond prices react to expected inflation'), 'AQA 2025 P3 MCQ 18 (shape)', 'Investors come to expect higher inflation over the next ten years. What is the most likely effect on ten-year government bonds?',
       'Their prices fall and their yields rise', ['Their prices rise and their yields fall', 'Their coupons rise and their prices do not change', 'Their prices and their yields both rise', 'There is no effect, as the coupon is fixed'],
       'The fixed payments will buy less, so investors want a higher return and pay less for the bonds. The government then has to offer more interest when it sells new ones. The coupon on existing bonds cannot change.')
    mc(BK, (1580, 'function of a commercial bank'), 'AQA 2022 P3 MCQ 22 (shape)', 'Which one of the following is a main function of a commercial bank?',
       'Taking deposits and making loans', ['Advising firms on mergers', 'Printing bank notes for the country', 'Setting Bank Rate', 'Trading shares for large investors'],
       'Commercial banks serve households and firms: accounts, payments, saving and loans. Advice on mergers and trading are investment banking. In England bank notes and Bank Rate are the task of the central bank.')
    mc(BK, (1690, 'confidence and maturity'), 'AQA 2022 P3 MCQ 22 (shape)', 'A bank has granted mortgages for 30 years with money that customers can take out at any time. How does it normally manage this?',
       'It keeps some liquid assets, as few customers want their money on the same day', ['It asks home owners to repay early when customers want cash', 'It holds all the deposits in cash', 'It stops customers from taking out more than they paid in that day', 'It sells its mortgages each evening and buys them back each morning'],
       'Banks borrow short and lend long. This works because on a normal day money comes in as well as out. If trust is lost, everybody comes at once, and even a sound bank can run out of cash: then the central bank can act as lender of last resort.')
    mc(BK, (1720, 'separating retail and investment banking'), 'Spec 4.2.4.2 (MCQ shape)', 'UK rules ring-fence the everyday business of large banks, keeping it apart from their investment banking. What is the main aim?',
       'To protect depositors from losses made in trading', ['To raise the profits of investment banks', 'To make mortgages dearer', 'To stop investment banks from paying tax abroad', 'To let the government set interest rates on loans'],
       'If trading goes badly, the part that holds deposits and handles payments should be able to go on. The risk that taxpayers have to rescue the whole group becomes smaller. The rules raise banks\' costs, which is the usual argument against them.')
    nu(MP, (1650, 'real interest rate comparison'), 'AQA 2023 P3 MCQ 28 (shape)', 'Last year Bank Rate was 1.0% and inflation 2.5%. This year Bank Rate is 4.0% and inflation 7.0%.\n\nHow has the approximate real interest rate changed?',
       -1.5, [3, 1.5, 4.5, -3, -4.5], lambda v: ('A rise of ' if v > 0 else 'A fall of ') + fmt(abs(F(v)), 1) + ' percentage points', 'Last year: 1.0 − 2.5 = −1.5%. This year: 4.0 − 7.0 = −3.0%. The real rate is 1.5 points lower, although Bank Rate went up. Policy may be looser than it looks.')
    mc(MP, (1700, 'who gains and loses'), 'AQA 2023 P3 MCQ 28 (shape)', 'Critics say that quantitative easing made wealth less equal. Which effect is this view based on?',
       'It raised the prices of shares and houses, which richer people own', ['It raised the interest that richer people get on savings', 'It lowered the wages of low-paid workers directly', 'It raised income tax for people on low incomes', 'It lowered the prices of government bonds'],
       'Buying bonds pushed up the prices of other assets as well, and most assets belong to better-off and older people. Supporters answer that without it unemployment would have been higher, which hurts poorer people most.')
    mc(RG, (1580, 'roles of UK regulators'), 'AQA 2025 P3 MCQ 19 (shape)', 'Which body protects consumers in the UK from being treated unfairly by financial firms?',
       'The Financial Conduct Authority', ['The Competition and Markets Authority', 'The Financial Policy Committee', 'The Monetary Policy Committee', 'The Office for Budget Responsibility'],
       'The FCA looks at how firms treat customers and markets. The Financial Policy Committee looks at the system as a whole, and the Prudential Regulation Authority at whether single banks and insurers are safe. The Monetary Policy Committee sets Bank Rate.')
    mc(RG, (1650, 'capital as a cushion'), 'AQA 2025 P3 MCQ 19 (shape)', 'A bank has assets of £100 billion and owes £94 billion. Loans worth £8 billion will never be repaid. What follows?',
       'The bank is insolvent, because it owes more than it owns', ['The bank is safe, because it still has £92 billion of assets', 'The bank is safe, because its capital was £6 billion', 'The bank is short of cash, but not insolvent', 'The bank\'s liabilities fall to £86 billion'],
       'Its owners\' capital was 100 − 94 = £6 billion. The loss of £8 billion uses all of it up, and £2 billion is missing. With capital of £10 billion the owners would have borne the whole loss. This is why regulators set minimum capital.')
    mc(RG, (1690, 'lender of last resort'), 'AQA 2025 P3 MCQ 19 (shape)', 'A central bank lends to a sound bank that has run out of cash. What is the main reason for doing this?',
       'To stop a loss of trust from spreading to other banks', ['To help the bank to pay higher dividends', 'To lower the rate of inflation', 'To finance the government\'s deficit', 'To give the bank an advantage over its rivals'],
       'The bank\'s assets are worth more than its debts but cannot be sold quickly. An emergency loan gives it time. The central bank usually charges interest and asks for security, so that banks do not rely on it: otherwise there is moral hazard.')
