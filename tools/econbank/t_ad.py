"""Aggregate demand and supply (spec 4.2.2). No national accounts construction, no accelerator calculations, and the
multiplier only from the MPC.

Real shapes: Nov 2021 P3 MCQ 12, 14, 19 and 30, 2022 P3 MCQ 6, 12 and 15, 2023 P3 MCQ 5 and 10, 2025 P3 MCQ 4 and 10, and the
Paper 2 items on injections (2019), R&D and consumption (Nov 2021), FDI (2022), credit and SRAS (2023), productivity, the
multiplier and the accelerator (2024). The February mock bank already has the saving ratio essay."""
from topic import *

NI, AD, MU, SR, LR, EQ = ('National income and the circular flow', 'Components of aggregate demand', 'The multiplier and accelerator', 'Short-run aggregate supply', 'Long-run aggregate supply', 'Macroeconomic equilibrium and shocks')
bn = lambda v: ('−' if v < 0 else '') + '£%s billion' % (num(abs(v)) if v == int(v) else fmt(abs(v), 1 if v * 10 == int(v * 10) else 2))
XL, YL = 'Real national output', 'Price level'
def line(a, b, x0, x1): return [(x0, a + b * x0), (x1, a + b * x1)]
def ad(k, lab, **o): return (line(k, -1, max(8, k - 92), min(88, k - 8)), lab)
def sr(k, lab): return (line(k, 1, max(8, 8 - k), min(90, 92 - k)), lab)
def lr(x, lab): return ([(x, 0), (x, 92)], lab, -12, -6)
def keynes(): return [(4, 24), (40, 24)] + curve(lambda x: 24 + ((x - 40) / 32) ** 3 * 34, 40, 72, 20) + [(72, 92)]
def asad(lines, guides, alt, pts=()): return sketch(lines, XL, YL, alt, guides=guides, pts=pts)

def register(B):
    T = Topic(B, 'Aggregate demand and supply', 'ad')

    # =============================== NATIONAL INCOME ===============================
    for i, (g, p, r_) in enumerate([(8, 5, 1720), (6, 9, 1740)]):
        v = (F(100 + g, 100 + p) - 1) * 100
        T.num(NI, (r_, 'real from nominal by dividing: 2022 P3 Q23 idea with a % answer, where subtraction gives a listed wrong option'), 'AQA 2022 P3 MCQ 23 (shape)', 'In one year a country\'s nominal GDP rises by %d%% and its price level rises by %d%%.\n\nTo two decimal places, what is the percentage change in real GDP?' % (g, p), v, [g - p, g + p, -v, (F(100 + p, 100 + g) - 1) * 100 * 2], lambda x: fmt(x, 2, True) + '%',
              'Real GDP = nominal GDP ÷ price level: %s ÷ %s = %s, a change of %s%%. Subtracting (%s%%) is only close when the changes are small. %s' % (fmt(F(100 + g, 100), 2), fmt(F(100 + p, 100), 2), fmt(F(100 + g, 100 + p), 4), fmt(v, 2, True), fmt(g - p, 0, True), 'Output has risen, but by less than its money value.' if v > 0 else 'Spending has risen in money terms, but the volume of goods and services has fallen.'))
    T.num(NI, (1690, 'value added: only final goods count; idea not a construction of national accounts'), 'Spec 4.2.2.1 (MCQ shape)', 'A farmer sells wheat to a miller for £20 000. The miller sells flour to a baker for £45 000. The baker sells bread to households for £80 000. No other goods are bought.\n\nHow much do these activities add to national income?', 80000, [145000, 60000, 35000, 125000], lambda v: money(v, 0),
          'National output counts the value added at each stage: £20 000 + £25 000 + £35 000 = £80 000. This equals spending on the final product, and the incomes earned by the farmer, miller and baker. Adding all the sales (£145 000) would count the wheat three times.')
    T.mc(NI, (1560, 'injections against withdrawals: definition'), 'AQA 2023 P3 MCQ 05 (shape)', 'Which one of the following is an injection into the circular flow of income?', 'Spending on exports by foreign residents', ['Income tax paid by households', 'Saving by households', 'Spending on imports by firms', 'The profit that firms keep in the bank'],
         'Injections are spending on domestic output that does not come from households\' current income: investment, government spending and exports. Saving, taxation and spending on imports are withdrawals, which take income out of the flow.')
    f = 'The table shows some of the flows in an economy that is in equilibrium (£ billion).\n\n%s\n\nWhat is spending on imports?' % tab(['Flow', 'I', 'G', 'X', 'S', 'T'], ['£ billion', 180, 420, 310, 150, 440])
    T.num(NI, (1680, '2023 P3 Q5 twin in a table'), 'AQA 2023 P3 MCQ 05', f, 320, [310, 280, 590, 380], bn,
          'In equilibrium injections equal withdrawals: 180 + 420 + 310 = 910, so saving + taxation + imports = 910. Imports = 910 − 150 − 440 = £320 billion. Exports need not equal imports, and saving need not equal investment, as long as the totals match.')
    T.mc(NI, (1600, 'direction of change out of equilibrium'), 'AQA 2023 P3 MCQ 05 (shape)', 'In an economy planned withdrawals are greater than planned injections. What is the most likely result?', 'National income falls until the two are equal',
         ['National income rises until the two are equal', 'National income stays the same and prices rise', 'The government must run a budget surplus', 'The economy reaches full employment income'],
         'More is leaving the circular flow than entering it, so spending on domestic output is less than output. Firms cut production, income falls, and as it does people save, pay in tax and import less, until withdrawals equal injections again.')
    T.mc(NI, (1590, 'full employment income'), 'Spec 4.2.2.1 (MCQ shape)', 'Full employment income is the level of national income at which', 'the economy is producing at its normal capacity',
         ['every adult has a full-time job', 'injections are greater than withdrawals', 'prices are not rising', 'the government\'s budget is balanced'],
         'It is what the economy can produce when its resources are fully used at a normal rate. Some people will still be between jobs. Equilibrium income can be below it, leaving a negative output gap.')
    T.num(NI, (1930, 'value added with imports and exports: three routes to a wrong total'), 'Spec 4.2.2.1 (MCQ shape)', 'A UK firm imports steel for £30 million and makes car parts, which it sells to a UK car maker for £70 million. The car maker buys nothing else and sells its cars for £150 million, of which £40 million go abroad.\n\nWhat do these activities add to UK GDP?', 120, [150, 110, 80, 220], lambda v: '£%s million' % num(v),
          'Value added in the UK: £40 million by the parts firm (70 − 30) and £80 million by the car maker (150 − 70), a total of £120 million. By spending: £110 million of consumption + £40 million of exports − £30 million of imports = £120 million. The steel was produced abroad, so its value has to be taken off.')

    # =============================== COMPONENTS ===============================
    T.num(AD, (1600, 'AD = C + I + G + (X − M) from data with a trade deficit'), 'AQA 2022 P3 MCQ 04 (shape)', 'The table shows spending in an economy in one year (£ billion).\n\n%s\n\nWhat is aggregate demand?' % tab(['Item', 'C', 'I', 'G', 'X', 'M'], ['£ billion', 1450, 390, 510, 640, 700]), 2290, [2410, 3690, 2350, 2990], bn,
          'AD = C + I + G + (X − M) = 1 450 + 390 + 510 + (640 − 700) = £2 290 billion. Imports are taken away, because that spending is on other countries\' output.')
    T.mc(AD, (1650, 'transfer payments are not G: a common confusion'), 'Spec 4.2.2.3 (MCQ shape)', 'Which one of the following is a direct part of aggregate demand?', 'Spending by a council on a new library', ['A rise in the state pension', 'Interest paid on the national debt', 'Shares bought by a pension fund', 'Money saved by a household'],
         'Building a library is government spending on goods and services. A pension or interest payment only passes money to someone else: it adds to demand if and when that person spends it. Buying shares changes who owns a firm; it is not investment in new capital.')
    T.mc(AD, (1590, 'shift against movement'), 'AQA 2022 P3 MCQ 06 (shape)', 'Which one of the following would cause a movement along an aggregate demand curve and not a shift of the curve?', 'A change in the price level', ['A change in business confidence', 'A change in income tax', 'A change in interest rates set by the central bank', 'A change in the exchange rate'],
         'The AD curve shows total planned spending at each price level, so a change in the price level moves the economy along it. Anything else that alters planned spending shifts the whole curve.')
    T.mc(AD, (1580, 'wealth effect on consumption, Nov 2021 P2 Q11 idea'), 'Nov 2021 P2 Q11 (MCQ shape)', 'House prices fall sharply. Other things being equal, the most likely effect on consumption is', 'a fall, because households feel less wealthy',
         ['a fall, because the interest rate must rise', 'a rise, because homes are cheaper to buy', 'a rise, because households save less', 'no change, because a house is not income'],
         'A home is most families\' largest asset. When its value drops they feel poorer, have less to borrow against, and tend to spend less and save more: the wealth effect. It affects spending even though current income is the same.')
    T.mc(AD, (1590, 'saving against investment (spec 4.2.2.3)'), 'Spec 4.2.2.3 (MCQ shape)', 'In economics, which one of the following is an example of investment?', 'A bakery buys a new oven',
         ['A baker buys government bonds', 'A baker puts money into a savings account', 'A customer buys a year\'s supply of bread', 'A shareholder sells a stake in the bakery'],
         'Investment is spending on new capital goods, which will be used to produce other goods. Putting money into a bank, bonds or shares is saving or moving savings around. It may provide the funds for investment, but it is not investment itself.')
    T.mc(AD, (1610, 'determinants of investment: one step'), 'AQA 2023 P2 Q07 (MCQ shape)', 'Which one of the following is most likely to lead firms to invest more?', 'A rise in expected sales',
         ['A fall in the price of their shares', 'A rise in corporation tax', 'A rise in spare capacity', 'A rise in the real rate of interest'],
         'Firms invest when they expect to sell the extra output at a profit. Unused machines remove the need for new ones. Higher real interest rates raise the cost of borrowing, higher corporation tax lowers the profit left after tax, and a lower share price makes it harder to raise funds.')
    T.mc(AD, (1620, 'net exports and the exchange rate'), 'AQA 2025 P2 Q03 (MCQ shape)', 'The pound rises in value against the euro and the dollar. What is the most likely effect on the UK\'s aggregate demand?', 'It falls, because exports become dearer and imports cheaper',
         ['It falls, because imports become dearer', 'It rises, because exports become cheaper', 'It rises, because firms\' costs fall', 'It stays the same, because prices in the UK do not change'],
         'A stronger pound means that foreigners pay more for UK goods, and UK buyers pay less for foreign goods. Net exports fall, so AD shifts left. Cheaper imported materials do cut costs, but that affects aggregate supply.')
    T.num(AD, (1630, 'saving ratio: one % calculation on the right base'), 'Nov 2021 P3 MCQ 17 (shape)', 'Households have disposable income of £1 600 billion and spend £1 460 billion on goods and services.\n\nWhat is the household saving ratio?', F(140, 16), [F(14000, 1460), F(146000, 1600), 14, F(1600, 146)], lambda v: fmt(v, 2) + '%',
          'Saving = £1 600 billion − £1 460 billion = £140 billion. The saving ratio is saving as a percentage of disposable income: 140 ÷ 1 600 × 100 = 8.75%. Dividing by consumption (9.59%) uses the wrong base.')
    T.mc(AD, (1600, 'precautionary saving'), 'Nov 2021 P2 Q12 (MCQ shape)', 'Unemployment is forecast to rise. Many people who still have jobs start to save more. The most likely reason is that they', 'want a reserve in case they lose their income',
         ['expect interest rates to be negative', 'expect prices to rise quickly', 'have a higher marginal propensity to consume', 'receive more in wages'],
         'This is precautionary saving. If everybody does it, consumption and AD fall, and the feared rise in unemployment is more likely to happen. Expecting fast price rises would be a reason to spend sooner.')
    sh = [F(60), F(18), F(22)]; gr = [F(1), F(-5), F(2)]
    con = sum(a * b / 100 for a, b in zip(sh, gr))
    T.num(AD, (1950, 'contribution of each component: weights times growth rates, one of them negative; close to 2022 P3 Q4 but on AD and with a sign'), 'AQA 2022 P3 MCQ 04 (shape)', 'In an economy with balanced trade, the table shows each component\'s share of aggregate demand and its growth over a year. Net exports remain zero.\n\n%s\n\nWhat was the growth of aggregate demand?' % tab(['Component', 'C', 'I', 'G'], ['Share (%)', 60, 18, 22], ['Growth (%)', 1, '−5', 2]),
          con, [F(-2, 3), -2, F(194, 100), F(104, 100)], lambda v: fmt(v, 2, True) + '%',
          'Weight each growth rate by its share: 0.60 × 1 + 0.18 × (−5) + 0.22 × 2 = 0.60 − 0.90 + 0.44 = +0.14%. Investment is less than a fifth of AD, but it is so unstable that its fall almost wiped out the growth in the rest. The simple average (−0.67%) ignores the shares.')

    # =============================== MULTIPLIER ===============================
    for i, (mpc, inj, what, r_) in enumerate([(F(3, 4), 12, 'the government spends an extra £12 billion on railways', 1660), (F(3, 5), 8, 'firms spend an extra £8 billion on new factories', 1670)]):
        k = 1 / (1 - mpc)
        T.num(MU, (r_, '2023 P3 Q10 the direct way round: multiplier from the MPC then a product'), 'AQA 2023 P3 MCQ 10', 'The marginal propensity to consume is %s. In an economy with spare capacity %s.\n\nWhat is the total rise in national income?' % (fmt(mpc, 2).rstrip('0'), what),
              k * inj, [mpc * inj, inj, k * inj - inj, inj / mpc], bn, 'Multiplier = 1 ÷ (1 − MPC) = 1 ÷ %s = %s. National income rises by %s × £%d billion = £%s billion. The first £%d billion is part of this total; the rest is extra consumption in later rounds.' % (fmt(1 - mpc, 2).rstrip('0'), fmt(k, 1).replace('.0', ''), fmt(k, 1).replace('.0', ''), inj, num(k * inj), inj))
    T.num(MU, (1720, '2023 P3 Q10 twin: works back from the multiplier to the MPC'), 'AQA 2023 P3 MCQ 10', 'Exports fall by £6 billion. As a result, national income falls by £15 billion.\n\nWhat is the marginal propensity to consume?', F(3, 5), [F(2, 5), F(5, 2), F(2, 3), F(9, 10)], lambda v: fmt(v, 2) if v * 10 != int(v * 10) else fmt(v, 1),
          'Multiplier = 15 ÷ 6 = 2.5. Since 2.5 = 1 ÷ (1 − MPC), 1 − MPC = 0.4 and the MPC is 0.6. The multiplier works in both directions: a fall in an injection cuts income by more than the first fall.')
    T.mc(MU, (1640, 'why the MPC sets the size, spec wording; 2024 P2 Q13 report says few knew'), 'AQA 2024 P2 Q13 (MCQ shape)', 'Why does a higher marginal propensity to consume make the multiplier larger?', 'More of each rise in income is passed on as spending',
         ['Firms need to invest less when consumption is high', 'Households save more, so banks can lend more', 'The first injection is larger', 'The price level rises by less'],
         'Each round of spending is someone else\'s income. If people spend 80p of each extra pound, the next round is 80p; if they spend 50p it is only 50p. The less that leaks into saving, tax and imports, the longer the chain goes on. The size of the first injection is a separate matter.')
    T.mc(MU, (1690, '2025 P3 Q10 twin: about a quarter right in 2025, but here the definition is asked directly'), 'AQA 2025 P3 MCQ 10', 'According to the accelerator, the level of net investment by firms depends mainly on', 'the rate of change of national income',
         ['the level of national income', 'the rate of change of interest rates', 'the size of the marginal propensity to consume', 'the total amount of saving'],
         'Firms add to their capital when demand is growing and existing machines cannot meet it. If income is high but not growing, they need only replace worn-out machines. The MPC sets the size of the multiplier, which is a different idea.')
    T.mc(MU, (1900, 'accelerator with slower but positive growth: Nov 2021 P3 Q19 idea; the 2025 item had about 25% right'), 'Nov 2021 P3 MCQ 19', 'National income grows by 4% in one year and by 2% in the next. According to the accelerator, what is the most likely effect in the second year?', 'Net investment falls, although national income is rising',
         ['Net investment falls, because national income is falling', 'Net investment rises, because national income is rising', 'Net investment rises, because the multiplier is larger', 'Net investment stays the same, because growth is still positive'],
         'Investment depends on how fast income grows. With growth of 2% firms need to add less new capacity than when it was 4%, so net investment is lower, even though output is at a record level. This is why investment swings more than the rest of the economy.')
    T.num(MU, (1700, 'rounds of the multiplier added up'), 'AQA 2019 P2 Q03 (MCQ shape)', 'A city spends £20 million on a new tram line. Each time income rises, 80% of the rise is spent on local goods and services.\n\nHow much has local income risen by after the first three rounds of spending, counting the £20 million as the first round?', F(488, 10), [100, 60, F(288, 10), 36], lambda v: '£%s million' % fmt(v, 0 if v == int(v) else 1),
          'Round 1: £20 million. Round 2: 0.8 × 20 = £16 million. Round 3: 0.8 × 16 = £12.8 million. Total: £48.8 million. If the process continued to the end the total would be £100 million, so about half of the effect comes in the first three rounds.')
    T.num(MU, (1960, 'a tax cut enters only through its first round of spending: both multiplied totals are needed'), 'AQA 2024 P2 Q13 (MCQ shape)', 'The marginal propensity to consume is 0.8 and the economy has spare capacity. A government is choosing between spending an extra £10 billion on hospitals and cutting income tax by £10 billion.\n\nBy how much more would hospital spending raise national income?', 10, [0, 40, 2, 50], bn,
          'Multiplier = 1 ÷ 0.2 = 5. Hospital spending is all an injection: £10 billion × 5 = £50 billion. Of a £10 billion tax cut households spend only 80%, so the first round is £8 billion: £8 billion × 5 = £40 billion. The difference is £10 billion, because part of the tax cut is saved at the start.')
    T.num(MU, (1930, 'two multipliers, each used backwards from a target'), 'AQA 2023 P3 MCQ 10 (shape)', 'A government wants to raise national income by £30 billion. It had expected a marginal propensity to consume of 0.75, but worried households now spend only 60p of each extra £1 of income.\n\nHow much larger must the injection be than first planned?', F(9, 2), [F(15, 2), 12, F(3, 2), F(45, 1)], bn,
          'Planned multiplier: 1 ÷ 0.25 = 4, so an injection of 30 ÷ 4 = £7.5 billion. New multiplier: 1 ÷ 0.4 = 2.5, so 30 ÷ 2.5 = £12 billion. The extra is £4.5 billion. When confidence is low a given injection does less, just when it is needed most.')

    # =============================== SRAS ===============================
    T.mc(SR, (1570, 'factor list'), 'AQA 2023 P2 Q11 (MCQ shape)', 'Which one of the following is most likely to shift the short-run aggregate supply curve to the left?', 'A rise in the price of imported gas',
         ['A fall in VAT', 'A fall in the money wage rate', 'A rise in labour productivity', 'A rise in the price level'],
         'Dearer gas raises costs for almost every firm, so at each price level they are willing to supply less. Lower wages or higher productivity cut the cost of a unit of output, and a change in the price level is a movement along the curve.')
    f = asad([ad(100, 'AD'), sr(-8, 'SRAS1'), sr(14, 'SRAS2')], [(54, 46, 'Y1', 'P1'), (43, 57, 'Y2', 'P2')], 'AD with SRAS shifting left from SRAS1 to SRAS2')
    T.mc(SR, (1620, 'reads the shift, then a cause; 2023 P2 Q11 report: SRAS and LRAS often confused'), 'AQA 2023 P2 Q11 (MCQ shape)', 'Figure 1 shows a change in an economy.\n\nWhich one of the following is most likely to have caused it?', 'A sharp fall in the exchange rate raises import costs',
         ['A cut in Bank Rate raises borrowing', 'A cut in income tax raises household spending', 'A fall in business confidence cuts investment', 'A fall in the world price of oil'],
         'SRAS has shifted left: output is lower and the price level higher. A weaker currency makes imported materials and energy dearer, which raises firms\' costs. Cheaper oil would shift SRAS right, and the others change AD.', f)
    T.mc(SR, (1610, 'consequences of SRAS left'), 'AQA 2023 P2 Q11 (MCQ shape)', 'What are the most likely effects of a leftward shift of the short-run aggregate supply curve?', 'Higher prices and higher unemployment',
         ['Higher prices and lower unemployment', 'Lower prices and higher unemployment', 'Lower prices and lower unemployment', 'No change in prices and higher unemployment'],
         'Costs push prices up, and at higher prices less is demanded, so output falls and firms need fewer workers. Rising prices together with falling output is sometimes called stagflation. A fall in AD, by contrast, raises unemployment but lowers inflation.')
    T.mc(SR, (1600, 'productivity and SRAS'), 'AQA 2024 P2 Q03 (MCQ shape)', 'Other things being equal, if wages and labour productivity both rise by 5%, firms\' labour cost for each unit of output will', 'stay the same', ['fall by 5%', 'rise by 5%', 'rise by 10%', 'rise by 25%'],
         'Workers cost 5% more but each makes 5% more, so the labour cost of a unit is unchanged and SRAS does not shift. Pay rises are inflationary when they are faster than the growth of productivity.')
    T.mc(SR, (1740, 'tax on costs against tax on profits: the 2024 P2 Q7 and 2023 P2 Q4 error'), 'AQA 2024 P2 Q07 (MCQ shape)', 'Which one of the following tax changes would most directly shift the short-run aggregate supply curve to the left?', 'A rise in employers\' National Insurance contributions',
         ['A rise in corporation tax', 'A rise in council tax', 'A rise in inheritance tax', 'A rise in the basic rate of income tax'],
         'Employers pay this for each worker, so it adds to the cost of producing every unit. Corporation tax is a tax on profit, paid after costs have been taken off: it affects investment more than current costs. The others mainly reduce household spending or wealth.')
    T.mc(SR, (1630, 'movement along SRAS explained'), 'Spec 4.2.2.5 (MCQ shape)', 'Why does the short-run aggregate supply curve slope upwards?', 'Prices rise before money wages do, so output is more profitable',
         ['Higher prices attract more workers from other countries', 'Higher prices reduce the amount that consumers demand', 'More capital is installed as the price level rises', 'The government spends more when prices are higher'],
         'In the short run money wages and other costs are assumed to be fixed. If the price level rises, each unit earns more profit and firms produce more. Once wages catch up the curve shifts, which is why it is a short-run relationship.')
    wg, pd_ = F(6), F(2); ulc = (F(106, 102) - 1) * 100
    T.num(SR, (1910, 'unit labour costs from two growth rates by dividing: dividing indices had 19% right in 2022 P3 Q10'), 'AQA 2022 P3 MCQ 10 (shape)', 'Over a year hourly wages rise by 6% and output per hour rises by 2%.\n\nTo one decimal place, by how much does the labour cost of each unit of output change?', ulc, [4, 8, 3, F(812, 100)], lambda v: fmt(v, 1, True) + '%',
          'Unit labour cost = hourly wage ÷ output per hour: 1.06 ÷ 1.02 = 1.0392, a rise of 3.9%. Subtracting gives 4.0%, which is close but not exact. Because pay grew faster than productivity, costs rise and SRAS shifts left.')

    # =============================== LRAS ===============================
    T.mc(LR, (1570, 'factor list'), 'Nov 2021 P2 Q07 (MCQ shape)', 'Which one of the following is most likely to shift the long-run aggregate supply curve to the right?', 'More investment in research and development',
         ['A cut in the rate of VAT', 'A fall in the exchange rate', 'A rise in consumer confidence', 'A rise in the price level'],
         'LRAS shows what the economy can produce when its resources are used at normal capacity. New methods and products raise productivity, so it can produce more. Lower VAT, a weaker currency and confidence change demand or short-run costs, not capacity.')
    T.mc(LR, (1610, 'meaning of vertical LRAS'), 'Spec 4.2.2.6 (MCQ shape)', 'The long-run aggregate supply curve is drawn as a vertical line. This shows that in the long run', 'the price level has no effect on potential output',
         ['output can never increase', 'prices do not change', 'the economy always has spare capacity', 'wages are fixed'],
         'In the long run wages and other prices adjust, so a higher price level does not make production more profitable. Output depends on the quantity and quality of resources. The line can shift right as these grow.')
    f = asad([ad(100, 'AD'), (([(58, 0), (58, 92)], 'LRAS1', -14, -6)), (([(42, 0), (42, 92)], 'LRAS2', -26, -6))], [(58, 42, 'Y1', 'P1'), (42, 58, 'Y2', 'P2')], 'AD with LRAS shifting left from LRAS1 to LRAS2')
    T.mc(LR, (1690, 'Nov 2021 P3 Q12 twin: only one option changes capacity downwards'), 'Nov 2021 P3 MCQ 12', 'Figure 1 shows a change in an economy.\n\nWhich one of the following is most likely to have caused the shift from LRAS1 to LRAS2?', 'Many skilled workers emigrate',
         ['Banks lend more to firms that want to invest', 'Consumers become less confident', 'The central bank raises interest rates for a month', 'The government raises spending on benefits'],
         'The capacity of the economy has fallen. Losing skilled workers cuts the quantity and quality of labour. More bank lending for investment would add to capital and shift LRAS right. Confidence, benefits and a brief change in interest rates affect demand.', f)
    f = asad([(keynes(), 'AS', -8, -6), (line(52, -1, 8, 44), 'AD1'), (line(64, -1, 8, 56), 'AD2')], [(28, 24, 'Y1', None), (40, 24, 'Y2', 'P1')], 'A Keynesian aggregate supply curve, flat then rising then vertical, with AD shifting right along the flat part')
    T.mc(LR, (1660, 'Keynesian AS, flagged in the spec map as due'), 'Spec 4.2.2.6 (MCQ shape)', 'Figure 1 shows a Keynesian aggregate supply curve. Aggregate demand rises from AD1 to AD2.\n\nWhy does the price level not change?', 'There is so much spare capacity that firms can produce more at the same cost',
         ['Firms have reached their maximum output', 'The government has fixed prices by law', 'Productivity has risen at the same rate as demand', 'Workers have accepted lower wages'],
         'On the flat part of the curve there are many unemployed workers and idle machines, so output can rise without bottlenecks pushing up costs. As the economy gets closer to full capacity the curve rises, and in the vertical part extra demand raises only prices.', f)
    T.mc(LR, (1680, 'policy meaning of the two AS views'), 'Spec 4.2.2.6 (MCQ shape)', 'An economy is in a deep recession. Which statement would be supported by a Keynesian aggregate supply curve but not by a vertical long-run aggregate supply curve?', 'Output can stay below full employment for a long time unless demand rises',
         ['A rise in aggregate demand can only cause inflation', 'Better education raises potential output', 'The economy will return to full employment by itself', 'The price level does not affect potential output'],
         'With a vertical LRAS curve falling wages bring the economy back to normal capacity. Keynesians argue that wages and prices are slow to fall, so the economy can be stuck on the flat part of AS with high unemployment. Then higher AD raises output and not prices.')
    T.mc(LR, (1620, 'institutions (spec 4.2.2.6)'), 'Nov 2021 P3 MCQ 12 (shape)', 'How can a stable banking system raise an economy\'s long-run aggregate supply?', 'It lends savings to firms that want to buy capital goods',
         ['It lets the government spend more than it receives in tax', 'It makes sure that the exchange rate does not change', 'It prevents households from saving', 'It stops the price level from rising'],
         'Banks gather small savings and turn them into loans for machines, buildings and new firms. More and better capital raises capacity. If the system fails, investment dries up and LRAS grows more slowly, or falls as capital wears out.')
    T.mc(LR, (1700, 'temporary against permanent supply change'), 'AQA 2022 P3 MCQ 12 (shape)', 'Unusually bad weather closes ports and roads across a country for two weeks. No lasting damage is done. This is best shown as', 'a temporary shift of SRAS to the left, with no change in LRAS',
         ['a movement along SRAS, with no shift in either curve', 'a permanent shift of LRAS to the left', 'a shift of AD to the right, with no change in LRAS', 'a shift of both SRAS and LRAS to the left'],
         'Production and transport are more costly for a short time, so SRAS shifts left and then returns. The number of workers, machines and roads is the same as before, so normal capacity has not changed. An earthquake that destroyed factories would shift both.')
    tot = (F(995, 1000) * F(99, 100) * F(1021, 1000) - 1) * 100
    T.num(LR, (1940, 'three growth rates combined to find potential output, two of them negative'), 'AQA 2023 P3 MCQ 11 (shape)', 'Over a year the number of workers in a country falls by 0.5%, the average hours each works fall by 1.0%, and output per hour worked rises by 2.1%.\n\nTo one decimal place, what is the change in the country\'s potential output?', tot, [F(36, 10), F(21, 10), F(-15, 10), F(2, 10)], lambda v: fmt(v, 1, True) + '%',
          'Output = workers × hours × output per hour: 0.995 × 0.990 × 1.021 = %s, a rise of %s%%. Higher productivity slightly more than makes up for less labour. In an ageing country growth depends almost entirely on productivity.' % (fmt(1 + tot / 100, 4), fmt(tot, 1)))

    # =============================== EQUILIBRIUM ===============================
    f = asad([ad(94, 'AD1'), ad(114, 'AD2'), sr(-6, 'SRAS'), lr(50, 'LRAS')], [(50, 44, 'Y1', 'P1'), (60, 54, 'Y2', 'P2')], 'AD shifting right with SRAS and a vertical LRAS')
    T.mc(EQ, (1710, 'short-run gain then long-run adjustment, needs two steps'), 'Nov 2021 P3 MCQ 30 (shape)', 'Figure 1 shows a rise in aggregate demand from AD1 to AD2 in an economy at normal capacity.\n\nWhat will happen in the long run, if there are no other changes?', 'Output returns to Y1 at a price level above P2',
         ['Output returns to Y1 at a price level of P1', 'Output rises above Y2 at a price level of P2', 'Output stays at Y2 at a price level below P2', 'Output stays at Y2 at a price level of P2'],
         'At Y2 the economy is working above normal capacity. Workers are scarce and wages rise, so SRAS shifts left until output is back at Y1. The new equilibrium is on LRAS and AD2, where the price level is higher than P2. Only a rise in LRAS could keep output higher.', f)
    f = asad([ad(94, 'AD1'), ad(108, 'AD2'), sr(6, 'SRAS1'), sr(-12, 'SRAS2')], [(44, 50, 'Y1', None), (60, 48, 'Y2', None)], 'AD shifting right and SRAS shifting right', pts=[(44, 50, 'E1', -22, 4), (60, 48, 'E2', 9, 4)])
    T.mc(EQ, (1680, 'Nov 2021 P3 Q30 twin: each wrong pair has one shift wrong'), 'Nov 2021 P3 MCQ 30', 'Figure 1 shows an economy that moves from E1 to E2.\n\nWhich pair of changes is most likely to have caused this?', 'Lower energy prices and a rise in consumer confidence',
         ['Higher energy prices and a rise in consumer confidence', 'Higher wages and a cut in income tax', 'Lower energy prices and a rise in Bank Rate', 'Lower wages and a cut in government spending'],
         'Both curves have moved right. Cheaper energy cuts firms\' costs (SRAS right) and more confident consumers spend more (AD right). In each other pair at least one change would move a curve to the left.', f)
    T.mc(EQ, (1600, 'global demand shock'), 'AQA 2022 P3 MCQ 12 (shape)', 'The economies of the UK\'s main trading partners go into recession. What is the most likely direct effect on the UK?', 'Aggregate demand falls as exports fall',
         ['Aggregate demand rises as imports become cheaper', 'Long-run aggregate supply rises as competition falls', 'Short-run aggregate supply falls as costs rise', 'Short-run aggregate supply falls as exports fall'],
         'Foreign buyers have less income and buy fewer UK goods and services. Exports are a part of AD, so this is a negative demand shock. It is often wrongly described as a rise in UK firms\' costs: weak world demand tends to make raw materials cheaper.')
    T.mc(EQ, (1700, '2025 P3 Q4 twin: permanent cut in an indirect tax'), 'AQA 2025 P3 MCQ 04', 'A government permanently cuts a tax on fuel used by firms and by households. What is the most likely effect on AD and SRAS?', 'AD shifts right and SRAS shifts right',
         ['AD shifts left and SRAS shifts right', 'AD shifts right and SRAS shifts left', 'AD does not shift and SRAS shifts left', 'AD shifts left and SRAS shifts left'],
         'Households have more left to spend on other things, so consumption rises. Firms\' costs are lower, so they supply more at each price level. Output rises. What happens to the price level depends on which shift is bigger.')
    T.mc(EQ, (1720, 'which result is certain when both curves shift'), 'Nov 2021 P3 MCQ 30 (shape)', 'Aggregate demand rises and, at the same time, short-run aggregate supply falls. Which result is certain?', 'The price level rises',
         ['Output falls', 'Output rises', 'The price level falls', 'Unemployment falls'],
         'Higher AD raises both prices and output; lower SRAS raises prices and cuts output. Both push the price level up, so that is certain. Output may rise or fall, depending on which shift is larger, and so may unemployment.')
    T.mc(EQ, (1590, 'positive supply shock'), 'AQA 2022 P3 MCQ 15 (shape)', 'A new technology quickly cuts the cost of generating electricity. What is the most likely effect on an economy?', 'Higher output and a lower price level', ['Higher output and a higher price level', 'Lower output and a higher price level', 'Lower output and a lower price level', 'The same output and a higher price level'],
         'Almost every firm uses electricity, so costs fall and SRAS shifts right along AD: a positive supply shock. If the change is lasting, capacity rises too and LRAS shifts right. In practice "a lower price level" usually means that prices rise by less than they would have.')
    T.num(EQ, (1960, 'the rise in output is less than the shift in AD: solving two equations twice, as in linear price questions but on a macro model'), 'AQA 2023 P3 MCQ 10 (shape)', 'In an economy aggregate demand is Y = 1 000 − 2P and short-run aggregate supply is Y = 400 + 4P, where Y is real output (£ billion) and P is the price level (index).\n\nInjections shift aggregate demand to the right by £60 billion at every price level. By how much does real output rise?', 40, [60, 10, 20, 840], bn,
          'At first 1 000 − 2P = 400 + 4P gives P = 100 and Y = 800. Afterwards 1 060 − 2P = 400 + 4P gives P = 110 and Y = 840. Output rises by £40 billion, not £60 billion: with SRAS sloping upwards part of the extra demand goes into higher prices. The full £60 billion would come only with a flat supply curve.')

    # =============================== EXTRACT A PAIRS ===============================
    y6 = [2020, 2021, 2022, 2023, 2024, 2025]
    Yn = [2019, 2020, 2021, 2022, 2023, 2024, 2025]
    ng, rg = [F(x) for x in (2263, 2132, 2333, 2591, 2766, 2905, 3048)], [F(x) for x in (2263, 2036, 2209, 2320, 2331, 2357, 2385)]
    f = chart('Nominal and real GDP of the UK, 2019 to 2025 (£ billion)', Yn, [('Nominal GDP', ng), ('Real GDP (2019 prices)', rg)], '£ billion', ymin=1800, fmt_=num, source='Source: ONS')
    T.pair(NI, (1740, '01 price index from nominal and real GDP: an unfamiliar use of a known idea (index questions: over half scored 0 on 2023 P1 Q1)'), 'AQA 2022 P2 Q01–Q02 (shape)', 'Money and real income',
           [table('Table 1: The UK, 2019 to 2025', ['Year'] + Yn, [['People (m)', '66.6', '66.7', '67.0', '67.6', '68.5', '69.3', '69.5'], ['Jobless (%)', '3.8', '4.6', '4.6', '3.8', '4.1', '4.3', '4.9']], source='Source: ONS; World Bank')], f,
           'Using the data in Extract A (Figure 1), calculate the price level in 2025 as an index number, with 2019 as the base year. Give your answer to one decimal place.',
           calc2('127.8', '3 048 ÷ 2 385 × 100 = %s' % fmt(F(3048, 2385) * 100, 2), 'the right method with a slip in rounding, or an added % sign; 27.8 (the change in prices) also earns 1 mark'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that rising nominal GDP may give a misleading picture of living standards.',
           ['Nominal GDP is measured at current prices, so it rises with inflation as well as with output; real GDP removes the effect of prices',
            'Nominal GDP rose from £2 263 billion to £3 048 billion (%s), but real GDP only from £2 263 billion to £2 385 billion (%s)' % (chg(ng[0], ng[-1]), chg(rg[0], rg[-1])),
            'In 2023 nominal GDP rose by £175 billion while real GDP rose by only £11 billion: people paid much more for hardly any more output',
            'Table 1: population rose from 66.6 to 69.5 million (%s), so real GDP per head rose by only about 1%% in six years: from about £34 000 to £34 300' % chg(666, 695),
            'So the average person was hardly better off in terms of goods and services',
            'Good answers explain why living standards depend on real income per head, and may add that averages hide distribution'],
           'Real data, checked 24 Dec 2026: ONS series YBHA (nominal GDP), ABMI (real GDP, moved here from 2024 prices to 2019 prices) and MGSX (unemployment); World Bank (population).')
    Yg = [2021, 2022, 2023, 2024, 2025]
    f = chart('Growth of business investment and of real GDP in the UK, 2021 to 2025 (%)', Yg, [('Business investment', [F(x, 10) for x in (60, 63, 3, 12, 36)]), ('Real GDP', [F(x, 10) for x in (85, 50, 4, 11, 12)])], '% change on previous year', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 1), (0, 2), (0, 3)], source='Source: ONS')
    T.pair(AD, (1710, '01 growth applied to a level (one step, but growth not level is plotted: a documented confusion); 02 confidence and rates from data'), 'AQA 2024 P2 Q05–Q06 (shape)', 'When firms stop investing',
           [table('Table 1: Bank Rate in the UK at the end of each year (%)', ['Year'] + Yg, [['Bank Rate', '0.25', '3.50', '5.25', '4.75', '3.75']], source='Source: Bank of England')], f,
           'Business investment was £305.5 billion in 2023. Using the data in Extract A (Figure 1), calculate business investment in 2024. Give your answer to one decimal place.',
           calc2('£309.2 billion', '£305.5 billion × 1.012 = £309.17 billion', 'the right method with a slip in rounding or units; £306.7 billion (adding 1.2 billion and not 1.2%) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that interest rates and the growth of demand may affect business investment.',
           ['Investment is spending on new capital. It depends on the cost of borrowing and on the sales that firms expect',
            'Table 1: Bank Rate rose from 0.25% at the end of 2021 to 5.25% at the end of 2023, making loans dearer; fewer projects are worthwhile',
            'Figure 1: growth of business investment fell from 6.3% in 2022 to 0.3% in 2023',
            'GDP growth also fell, from 5.0% to 0.4%, so firms expected weaker sales and had less need of new capital (the accelerator)',
            'As Bank Rate was cut to 4.75% and then 3.75%, investment growth recovered to 1.2% and 3.6%, although GDP grew by only about 1% a year',
            'Good answers explain why each cause affects investment, and note that it is hard to separate the two because higher interest rates also slow the growth of demand'],
           'Real data, checked 24 Dec 2026: ONS series NPEL (business investment, chained volume) and ABMI (real GDP); Bank of England Bank Rate history.')
    Yd = {2021: 1524871, 2022: 1613102, 2023: 1747166, 2024: 1867259, 2025: 1945314}; Cn = {2021: 1331408, 2022: 1555418, 2023: 1655276, 2024: 1708930, 2025: 1786378}
    gbn = lambda x: F(round(F(x, 1000)))
    dY, dC = [[gbn(d[y] - d[y - 1]) for y in (2022, 2023, 2024, 2025)] for d in (Yd, Cn)]
    assert gbn(Yd[2025]) - gbn(Yd[2023]) == dY[2] + dY[3] == 198 and gbn(Cn[2025]) - gbn(Cn[2023]) == dC[2] + dC[3] == 131
    f = chart('Disposable income and consumption of UK households (£ billion, current prices)', list(Yd), [('Disposable income', [gbn(v) for v in Yd.values()]), ('Consumption', [gbn(v) for v in Cn.values()])], '£ billion', ymin=1200, fmt_=lambda v: '1 %03d' % (v - 1000) if v < 2000 else '%d' % v, show=[(s, i) for s in (0, 1) for i in (0, 2, 4)], source='Source: Office for National Statistics')
    T.pair(MU, (1770, '01 MPC from changes and then the multiplier: two ideas for 2 marks; average instead of marginal is the trap'), 'AQA 2019 P2 Q01–Q03 (shape)', 'Spending the next pound',
           [table('Table 1: UK households, change on the year before (£ billion, current prices)', ['Year', '2022', '2023', '2024', '2025'], [['Income', *['%d' % v for v in dY]], ['Consumption', *['%d' % v for v in dC]]], source='Source: Office for National Statistics. Income is disposable income')], f,
           'Using the data in Extract A (Figure 1), calculate the size of the multiplier, using the marginal propensity to consume between 2023 and 2025. Give your answer to the nearest whole number.',
           calc2('3', 'MPC = (1 786 − 1 655) ÷ (1 945 − 1 747) = 131 ÷ 198 = 0.66; multiplier = 1 ÷ (1 − 0.66) = %s' % fmt(1 / (1 - F(131, 198)), 2), 'the correct MPC (0.66) without the multiplier; OR a correct method with one slip. Using consumption ÷ income in one year (0.95 or 0.92) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the size of the multiplier in the UK may be difficult to predict.',
           ['The multiplier: an injection raises national income by more than the injection itself. Its size depends on the marginal propensity to consume (MPC), the share of extra income that is spent',
            'Table 1: in 2024 income rose by £120 billion but consumption by only £54 billion, so about 45p of each extra £1 was spent',
            'In 2025 income rose by £78 billion and consumption by £77 billion, so almost all of it was spent',
            'In 2022 consumption rose by £224 billion, far more than the £88 billion rise in income, as people spent again after the lockdowns: the change in spending was not caused by income alone',
            'So an estimate of the multiplier from one year could be far too low or too high for the next',
            'Good answers add that taxes and imports are also withdrawals, so the true multiplier is smaller than 1 ÷ (1 − MPC) suggests'],
           'Real data, checked 24 Dec 2026: Office for National Statistics, series QWND (gross disposable income, including charities) and ABJQ (household consumption).')
    Yg = [2021, 2022, 2023, 2024, 2025]
    f = chart('World price of natural gas in Europe, 2021 to 2025 (index, 2021 = 100)', Yg, [('Natural gas', [100, 250, 81, 68, 74])], 'Index (2021 = 100)', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(5)], source='Source: World Bank')
    T.pair(SR, (1680, '01 a one-step % change from an index that is not at its base (points are the trap)'), 'AQA 2023 P1 Q01–Q02 (shape)', 'When energy costs jump',
           [table('Table 1: The UK economy, 2021 to 2025 (%)', ['Year'] + Yg, [['Inflation', '2.6', '9.1', '7.3', '2.5', '3.4'], ['GDP growth', '8.5', '5.0', '0.4', '1.1', '1.2']], source='Source: ONS. GDP growth in 2021 was high because the economy was recovering from the pandemic')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the price of natural gas between 2022 and 2025. Give your answer to one decimal place.',
           calc2(chg(250, 74), '(74 − 250) ÷ 250 × 100 = %s%%' % fmt(pct(250, 74), 2), 'the right method with a slip in rounding, or no minus sign and no word such as "fall"; 176 (index points) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the UK may have suffered a supply-side shock in 2022.',
           ['A supply-side shock is a sudden change in costs or in the ability to produce; here it shifts SRAS to the left',
            'Figure 1: the price of gas rose from 100 to 250 in a year, two and a half times as high. Gas heats buildings and is used to make electricity and many goods, so costs rose across the economy',
            'Table 1: inflation rose from 2.6% in 2021 to 9.1% in 2022, and growth fell from 5.0% in 2022 to 0.4% in 2023',
            'Higher inflation together with weaker output is what a leftward shift of SRAS gives. A demand shock would move the two in the same direction',
            'After gas fell back (81 in 2023, 68 in 2024), inflation fell to 2.5%, with a delay because energy contracts and pay take time to adjust',
            'Good answers use the direction of both inflation and growth to tell a supply shock from a demand shock, and may note that growth in 2021 and 2022 was also affected by the recovery from the pandemic'],
           'Real data, checked 24 Dec 2026: World Bank Pink Sheets (natural gas, Europe, yearly average); ONS series D7G7 (inflation) and ABMI (GDP growth).')

    # =============================== NINE-MARKERS ===============================
    T.nine(AD, (1720, 'AD left through the wealth effect; one clear shift, 2023 P2 Q7 type'), 'AQA 2023 P2 Q07 (shape)', "China's property slump",
           """House prices in China had risen for most of twenty years when the market turned in 2021. By early 2026 the average price had fallen by about 22%, and in some cities by far more. In the first five months of 2026 investment in property was 16% lower than a year earlier, and builders started work on 23% fewer new homes. Homes make up most of the wealth of Chinese families. People who feel poorer have put off buying cars, furniture and holidays. Banks have become more careful about lending to builders. The government has cut interest rates and is buying some empty flats.""",
           'By early 2026 the average price had fallen by about 22%', 'With the help of a diagram, explain how a fall in house prices may reduce real national output.',
           'AD shifts left from AD1 to AD2 along SRAS; real output falls from Y1 to Y2 and the price level from P1 to P2',
           ['Wealth effect: people whose homes are worth less feel poorer and save more, so consumption falls ([[People who feel poorer]])',
            'Homes are used as security for loans, so borrowing and spending fall as well',
            'Investment falls because building is less profitable ([[builders started work on 23% fewer new homes]])',
            'Tighter lending by banks makes both effects stronger ([[more careful about lending]])',
            'Consumption and investment are components of AD, so AD shifts left. Output falls, or grows more slowly, and the price level is lower',
            'The multiplier makes the fall larger: builders and furniture makers lose income and spend less',
            'The effect depends on how many people own homes, how much they have borrowed, and whether policy responds ([[cut interest rates]])',
            'Good answers follow one or two chains to AD and then use the diagram'],
           real='Checked 24 Dec 2026: prices from the Bank for International Settlements; property investment −16.2% and new starts −22.6% in January to May 2026 from the National Bureau of Statistics, both reported by Asia Times, July 2026.',
           facts="the BIS and China's statistics office")
    T.nine(MU, (1800, '2019 P2 Q3 twin; the 2024 report says many draw the shift but cannot say how the multiplier works'), 'AQA 2019 P2 Q03', 'Film studios in Sunderland',
           """A film studio is to be built on the site of an old shipyard in Sunderland, in the north-east of England. Public money of £38.5 million is paying for the first phase, which is due to open at the end of 2027. When the plan was approved, its backers said that the whole project would cost £450 million and create thousands of jobs in the region. Building workers will be hired first. Later the studio will need carpenters, electricians, drivers and caterers, and film crews will use local hotels and restaurants. The local university is planning courses in film production. Supporters expect the region's income to rise by far more than the cost of the studio.""",
           "Supporters expect the region's income to rise by far more than the cost of the studio", 'With the help of a diagram, explain how an increase in investment may cause a larger increase in national income.',
           'AD shifts right from AD1 to AD2 because of the investment, and on to AD3 through the multiplier; real output rises from Y1 to Y3',
           ['Investment is an injection. It raises AD directly: AD1 to AD2',
            'The money becomes wages and profits. [[Building workers]], then [[carpenters, electricians, drivers and caterers]], spend part of it',
            'That spending is income for others, such as [[local hotels and restaurants]], who spend part of it in turn: the multiplier',
            'Each round is smaller, because some is saved, taxed or spent on imports. So the total is larger than the first amount but limited',
            'The higher the marginal propensity to consume, the larger the multiplier: k = 1 ÷ (1 − MPC)',
            'In a region much of the spending leaks to the rest of the country, so the local multiplier is smaller than the national one',
            'New capacity and skills shift LRAS right as well ([[courses in film production]])',
            'The final effect depends on spare capacity: if workers are already busy, prices and wages rise more than output',
            'Good answers explain the process of the multiplier and show both shifts of AD'],
           real='Checked 24 Dec 2026: University of Sunderland, 10 March 2026 (phase 1: £38.5 million, opening planned for the end of 2027). The £450 million for the whole project is the figure given when it was approved in 2024.',
           facts='the North East Combined Authority, 2026')
    T.nine(SR, (1750, 'SRAS left from labour costs; 2023 P2 Q11 report: some could not explain why the curve shifts'), 'AQA 2023 P2 Q11 (9-mark shape)', 'Dearer staff',
           """In April 2025 the main rate of National Insurance paid by employers in the UK rose from 13.8% to 15%, and firms began to pay it on lower wages than before. In the same month the adult minimum wage went up by 6.7% to £12.21 an hour. The two changes were hardest on firms that employ many low-paid staff, such as cafés, supermarkets and care homes. Many of them said that they would raise prices, cut hours or hire fewer people. Output for each worker in the UK had hardly grown for several years, so there was little to set against the higher cost.""",
           'Many of them said that they would raise prices, cut hours or hire fewer people', 'With the help of a diagram, explain how higher labour costs may affect the price level and real output in an economy.',
           'SRAS shifts left from SRAS1 to SRAS2 along AD; the price level rises from P1 to P2 and real output falls from Y1 to Y2',
           ['Labour is the largest cost for most firms, and in services especially ([[cafés, supermarkets and care homes]])',
            'Higher minimum wages and employer taxes raise costs per unit unless productivity rises too ([[had hardly grown]])',
            'Costs rise across the economy, so SRAS shifts left: at each price level firms are willing to produce less',
            'The price level rises (cost-push inflation) and real output falls along AD ([[raise prices]]; [[cut hours]])',
            'Some firms accept lower profit in the short run, or replace staff with machines',
            'There is a second effect: workers on the minimum wage have more to spend, so AD may rise a little; this adds to inflation but limits the fall in output',
            'Good answers link the higher cost for one firm to the SRAS of the whole economy'],
           real='Employer National Insurance: 15% from 6 April 2025, on earnings above £5,000 a year instead of £9,100. Adult minimum wage: £12.21 from April 2025.',
           facts='HM Revenue and Customs, 2025')
    T.nine(LR, (1770, 'LRAS falls: the reverse of the usual question (Nov 2021 P3 Q12)'), 'Nov 2021 P2 Q07 (shape)', 'Japan runs short of workers',
           """Japan's census of 2025 counted about 123 million people, 2.5% fewer than five years earlier and the largest fall since counting began in 1920. Only 705,809 babies were born that year. The number of people of working age has been falling since the 1990s. Bus companies have cut routes because they cannot find drivers, and small firms have closed although they had orders. More older people and more women now work, and factories use many robots. The government has slowly allowed in more foreign workers, but the subject is disputed. A baby born today will not start work for almost twenty years.""",
           'The number of people of working age has been falling since the 1990s', "With the help of a diagram, explain how a fall in the size of the working population may affect an economy's long-run aggregate supply.",
           'LRAS shifts left from LRAS1 to LRAS2; with AD unchanged real output falls from Y1 to Y2 and the price level rises',
           ['LRAS depends on the quantity and quality of factors of production and on technology; labour is one of the main factors',
            'Fewer people of working age means less can be produced at full capacity: LRAS shifts left, or shifts right more slowly',
            'Real output falls and the price level is higher, other things equal ([[closed although they had orders]])',
            'Policies take time: more births help only after two decades ([[will not start work for almost twenty years]])',
            'Longer working lives and [[more foreign workers]] raise the labour force more quickly',
            'Capital can replace labour and raise productivity ([[factories use many robots]]), so total output need not fall',
            'Output per head matters more for living standards than total output, but there are also more retired people for each worker',
            'Good answers separate the size of the labour force from its productivity'],
           real='Checked 24 Dec 2026: preliminary results of the 2025 census, 29 May 2026 (Arab News and AFP).',
           facts='the Japanese census, 2025')

    # =============================== ESSAYS ===============================
    T.essay(AD, (1860, '15 on determinants of investment, a component not yet set alone; 25 "most important" needs C, G and X weighed'), 'Nov 2021 P2 Q11–Q12 (shape)', ('09', '10'),
            'Business investment makes up about a tenth of UK spending, a smaller share than in most similar economies. In the summer of 2026 it was 5.5% higher than a year earlier, mainly because of new buildings. Household consumption is about six times as large, but it changes far less from year to year.',
            'Explain the factors that influence the level of investment in an economy.',
            ['Investment: spending on new capital goods by firms (and by government), including stocks and new buildings. Distinguish it from saving',
             'Interest rates: the cost of borrowing, and the return given up on own funds. A project is worthwhile if the expected return is above the interest rate',
             'Expected demand and confidence ("animal spirits"): firms invest for future sales, which are uncertain',
             'The accelerator: net investment depends on the rate of change of national income',
             'Profits: firms use retained profits, and corporation tax or tax relief on new equipment changes what is left',
             'Availability of credit and the health of banks',
             'Technology: new methods make old capital out of date (AI and data centres)',
             'Government policy: stability, planning rules, public investment that makes private investment more profitable',
             'Good answers explain three or four factors in depth with links to AD'],
            'Assess the view that investment is the most important component of aggregate demand.',
            ['"Important" could mean the largest, the most unstable, or the most useful for long-run growth',
                  'Size: consumption is about 60% of AD, government spending over a fifth; business investment about a tenth. A 1% change in consumption matters far more than a 1% change in investment',
                  'Volatility: investment falls most in recessions and rises most in recoveries, so it explains much of the economic cycle',
                  'Both demand and supply: investment raises AD now and LRAS later. Consumption and most transfers do not add to capacity',
                  'More capacity allows growth without inflation, raises productivity, real wages and export competitiveness (AD/AS diagram with both curves moving)',
                  'But quality matters: empty office blocks add to AD and little to capacity',
                  'Consumption drives investment through the accelerator: firms do not invest without customers',
                  'Government spending on education, health and infrastructure can also raise LRAS, and can be used to stabilise AD when private spending falls',
                  'Exports: for a small open economy or one with a trade deficit, growth led by exports may matter most',
                  'Depends on the time scale: consumption matters most for output this year; investment for living standards in ten years',
                  'Depends on the economy: a country with a very high investment rate and weak consumption, such as China, may need the opposite',
                  'Examples: fast growth in China was led by investment of about 40% of GDP; UK investment has been among the lowest in the G7 for many years; in 2020 it was consumption, usually the steady part, that fell furthest',
                  'An overall assessment of whether investment is the most important component of AD'],
            'Checked 24 Dec 2026 (ONS revised figures, 22 December 2026, July to September 2026): business investment up 2.4% on the quarter and 5.5% on the year; first estimate: household consumption up 1.8% on the year.')
    T.essay(LR, (1930, '15 contrasts the two AS curves, flagged as due and never set; 25 "always" needs both AS views and time periods'), 'Spec 4.2.2.6 (essay shape)', ('11', '12'),
            'In the depression of the 1930s a quarter of American workers had no job, and prices fell, yet output did not recover by itself for years. In the 1970s many governments raised spending and found that they got inflation with little extra output. Economists still disagree about what these events show about aggregate supply.',
            'Explain the difference between the Keynesian aggregate supply curve and the vertical long-run aggregate supply curve.',
            ['Aggregate supply: total planned output at each price level. Both diagrams are needed',
             'Vertical LRAS: output is at normal capacity whatever the price level. It is set by the quantity and quality of factors, technology and institutions',
             'Why vertical: wages and prices adjust fully. If demand falls, wages fall until the economy is back at capacity',
             'Keynesian AS: horizontal when there is large spare capacity, then rising as bottlenecks appear, then vertical at full employment',
             'Why: money wages are slow to fall (contracts, unions, minimum wages, morale), so an economy can settle well below full employment',
             'A rise in AD: on the vertical curve raises only the price level; on the Keynesian curve it depends on where the economy starts',
             'Both agree that capacity is limited and that better supply-side conditions shift the curve right',
             'Good answers use the 1930s and 1970s to illustrate the two cases'],
            'Assess the view that an increase in aggregate demand will always lead to an increase in real national output.',
            ['Draw on both supply curves and on short run against long run',
                  'For: with spare capacity (negative output gap) higher AD raises output and jobs with little inflation (flat Keynesian AS); the multiplier makes the effect larger',
                  'SRAS slopes upwards, so even near capacity output rises for a while',
                  'Against: at full employment, more AD causes demand-pull inflation; as wages catch up SRAS shifts left and output returns to normal capacity',
                  'Leakage: extra demand may go into imports, worsening the current account and not raising domestic output',
                  'If AD rises through borrowing, interest rates may rise and crowd out private investment',
                  'Which component rises matters: investment adds to capacity, so AD and LRAS both rise and the gain can last',
                  'Hysteresis: in a long recession workers lose skills, so raising AD may protect LRAS too',
                  'Expectations: if people expect inflation, wages adjust at once and even the short-run gain is small',
                  'Measuring the output gap is hard, so policy makers may raise AD at the wrong time (time lags)',
                  'Evaluation: "always" is wrong. The effect depends on spare capacity, on what is bought and on the time period; in a deep recession it is likely, in a boom it is not',
                  'Examples: the USA spent heavily in 2020 and 2021 and saw both a fast recovery and inflation of 9.1% in June 2022; in Britain the "Barber boom" of 1972 and 1973 ended in high inflation; US output rose fast after 1933 when there was much unused capacity',
                  'An overall assessment of whether an increase in AD always leads to an increase in real national output'],
            'Unemployment in the United States reached about 25% in 1933. Both episodes are standard textbook examples.')
    T.essay(EQ, (1880, '15 on shocks from both sides (Nov 2020 P2 Q11: supply side much weaker); 25 a policy choice where every option has a cost'), 'Nov 2020 P2 Q11–Q12 (shape)', ('13', '14'),
            'Since 2020 the UK economy has been hit by a pandemic, by two sharp rises in the price of energy, and by new barriers to world trade. Some of these shocks cut spending, some raised costs and some did both. In December 2026 the Bank of England was split five votes to four on whether to raise interest rates because of the latest rise in energy prices.',
            'Explain how demand-side shocks and supply-side shocks can each affect output and the price level.',
            ['A shock is a sudden, unexpected event that shifts AD or AS',
             'Negative demand shock: a collapse of confidence, a banking crisis or a recession abroad cuts C, I or X. AD shifts left: output and the price level both fall (or inflation slows)',
             'Negative supply shock: dearer energy, war or disease raises costs or cuts capacity. SRAS (and perhaps LRAS) shifts left: output falls and prices rise',
             'Two diagrams, each used: the direction of prices tells the two apart',
             'Positive shocks too: a housing boom (AD right); a new technology or cheaper oil (SRAS right)',
             'The multiplier makes a demand shock larger; second-round effects on wages prolong a supply shock',
             'Some shocks do both: the pandemic closed workplaces and cut spending',
             'Good answers give an example of each and explain the chain to output and prices'],
            'Evaluate the policies that could be used to deal with the effects of a large rise in world energy prices.',
            ['The problem: SRAS left, so inflation and unemployment both rise. A single tool that changes AD cannot fix both (diagram)',
                  'Monetary policy, higher Bank Rate: lowers inflation and stops expectations rising, but cuts output further, and cannot produce more gas. Acts with a lag of up to two years',
                  'Leaving rates alone: reasonable if the shock is temporary, risky if firms and workers come to expect higher inflation',
                  'Fiscal policy: caps on bills or grants protect households and jobs, but cost a great deal, add to borrowing, may raise AD and inflation, and weaken the incentive to use less energy',
                  'Targeted help for poor households costs less and keeps the price signal',
                  'Cutting fuel duty or VAT lowers prices at once (SRAS right) but costs revenue and helps large users most',
                  'Supply-side policies: insulation, renewables, nuclear power, storage; they reduce future shocks but take years',
                  'Exchange rate: a stronger pound makes imported energy cheaper but hurts exporters',
                  'Price controls on energy: shortages and losses for suppliers unless the government pays the difference',
                  'Judge by speed, cost, fairness and effect on each objective; policies may conflict (fiscal support against higher rates)',
                  'Evaluation: depends on how long the shock lasts, on the public finances and on expectations. A mix of targeted support now and investment in supply is likely to do better than one policy alone',
                  'Examples: the UK Energy Price Guarantee of 2022; France capped the rise in electricity prices through its state-owned supplier; the Bank of England raised its rate from 0.1% to 5.25% between December 2021 and August 2023; Spain and Portugal limited the price of gas used to make electricity',
                  'Government failure: help for all households costs more than help for those who need it, weakens the incentive to save energy and is hard to withdraw',
                  'An overall assessment of the policies that could be used to deal with a large rise in world energy prices'],
            'Checked 23 Dec 2026: on 17 December 2026 the MPC voted 5 to 4 to hold Bank Rate at 4%, with four members wanting 4.25%. CPI inflation was 3.6% in November. Ofgem\'s price cap for January to March 2027 rises by about 26%.')

    # =============================== CONTEXTS ===============================
    y = list(range(2017, 2027))
    en, cpi_ = [F(x, 10) for x in (159, 375, 129, 109, 119, 169)], [F(x, 10) for x in (26, 91, 73, 25, 34)]
    f1 = chart('Price of natural gas in Europe, 2021 to 2026 (US$ per million British thermal units)', ['2021', '2022', '2023', '2024', '2025', '2026*'], [('Gas price', en)], 'US$ per million BTU', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(6)], half=True, source='Source: International Monetary Fund. * January to September')
    f2 = chart('Inflation and growth of real GDP in the UK, 2021 to 2025 (%)', y[4:9], [('Inflation', cpi_), ('GDP growth', [F(x, 10) for x in (85, 50, 4, 11, 12)])], '% change on previous year', kind='bar', fmt_=lambda v: '%.1f' % v, fig=2, half=True, ymin=0, show=[(s, i) for s in (0, 1) for i in range(5)], source='Source: Office for National Statistics')
    c01 = safe(pct(en[4], en[5]), 1)
    T.context(SR, (1870, '01 a one-step % change; 03 SRAS left explained (2023 P2 Q11: SRAS and LRAS confused); 04 a policy dilemma that needs both sides of AD/AS'), 'AQA 2023 P2 Q05–Q08 (shape)', 'The second energy shock', [f1, f2],
              ('Bills go up again', ["For the second time in five years, European firms and families are paying far more for energy. When conflict disrupted supplies from the Gulf in 2026, the price of oil and gas jumped. A glass maker says that gas is now a third of its costs. A bakery has moved its baking to the night, when electricity is cheaper, and has raised the price of a loaf by 12%.",
                                    "Energy is used to make almost everything. When its price rises, so does the cost of fertiliser, and then of food; the cost of diesel, and then of every delivery. Firms that cannot pass on the cost make less profit, cut hours or close. Economists call this a supply-side shock. It raises prices and cuts output at the same time, which makes it harder to deal with than an ordinary slump.",
                                    "Countries that import most of their energy have been hit twice. More of their income goes abroad to pay for it, so their own people have less to spend at home. In the last shock wages rose as workers tried to catch up with prices, and inflation stayed high for a year after energy itself had become cheaper. Central banks are determined that this should not happen again."]),
              ('What can a central bank do about gas?', ["At its meeting in December 2026 the Bank of England's Monetary Policy Committee was as divided as it could be. Five members voted to hold Bank Rate at 4%, and four to raise it. Inflation was 3.6%, against a target of 2%, and household energy bills were about to rise by a quarter.",
                                                      "Those who wanted to wait pointed out that energy prices had already begun to fall, and that there was little sign yet of other prices following. Higher interest rates cannot open a pipeline. They work by making people spend less, which is painful when families are already poorer. Those who wanted to act said that people who have lived through one burst of inflation are quicker to expect another. Waiting, they feared, would mean larger rises later.",
                                                      "Others look to the government. It could pay part of everyone's bills, as it did in 2022, but that cost tens of billions of pounds, and public debt is already close to the size of the whole economy. It could help only the poorest. Or it could spend the money on insulation, wind farms and nuclear power, which would do nothing for bills this winter. 'We keep buying umbrellas in the rain,' said one energy economist. 'Nobody mends the roof.'"]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the price of natural gas between 2025 and January to September 2026. Give your answer to one decimal place.',
              calc2(fmt(c01, 1, True) + '%', '(16.9 − 11.9) ÷ 11.9 × 100 = %s%%' % fmt(pct(en[4], en[5]), 3), 'the right method with a slip in rounding; OR the change divided by the 2026 price (29.6%). The change in dollars ($5.0) on its own scores 0'),
              'Explain how the data in Extract A show that changes in energy prices may affect inflation and economic growth.',
              ['Energy is an input for nearly all firms, so its price affects costs, prices and output',
               'Figure 1: the price of gas rose from $15.9 in 2021 to $37.5 in 2022, more than twice as high. Figure 2: inflation jumped from 2.6% to 9.1% in the same year and growth slowed from 8.5% to 5.0%',
               'In 2023 growth was only 0.4%, as the higher costs worked their way through the economy',
               'With gas cheaper in 2023 and 2024 (down to $10.9), inflation dropped to 2.5% in 2024 and growth picked up to 1.1%',
               'In 2025 gas became a little dearer again and inflation rose to 3.4%',
               'Good answers point out that inflation was still 7.3% in 2023 although the price of gas had fallen by two thirds, so contracts, other prices and wages also played a part; and that growth in 2021 and 2022 was raised by the recovery from the pandemic'],
              ('B', 'It raises prices and cuts output at the same time', 'With the help of a diagram, explain how a rise in the price of energy may lead to higher inflation and lower output.'),
              ['Diagram: SRAS shifts left (SRAS1 to SRAS2) along AD; the price level rises from P1 to P2 and real output falls from Y1 to Y2',
               'Energy is a cost of production for almost every firm ([[B:used to make almost everything]])',
               'At each price level firms supply less, or need a higher price to supply the same amount',
               'Costs spread along supply chains: [[B:the cost of diesel, and then of every delivery]]. This is cost-push inflation',
               'Output falls as firms [[B:cut hours or close]] and as consumers buy less at higher prices',
               'For an energy importer AD may also fall, because more income goes abroad ([[B:have less to spend at home]]), which cuts output further',
               'Second-round effects: workers ask for higher wages, SRAS shifts left again',
               'Common error: shifting LRAS, or treating the change as a fall in demand'],
              ('C', 'Higher interest rates cannot open a pipeline', 'Using the data in the extracts and your knowledge of economics, evaluate the view that raising interest rates is the wrong response to inflation caused by higher energy prices.'),
              ['Definitions: cost-push and demand-pull inflation, Bank Rate, inflation target, expectations',
                  'Context: gas up by about 42% in 2026 (Extract A); inflation of 3.6% against a target of 2% ([[C:against a target of 2%]])',
                  'For the view: the cause is on the supply side. Higher rates shift AD left (diagram): inflation falls, but output and jobs fall further',
                  'Rates act with a lag of 18 months to two years, by which time energy prices may have fallen ([[C:energy prices had already begun to fall]])',
                  'Families are already poorer, because more of their income goes on imported energy; higher mortgage payments add to this',
                  'Against: if people expect inflation to last they ask for higher wages and firms raise prices, so a temporary shock becomes lasting ([[C:quicker to expect another]]). Last time inflation outlived the shock ([[B:stayed high for a year]])',
                  'Raising rates shows that the target is taken seriously; acting early may avoid larger rises later',
                  'Higher rates may raise the exchange rate, which makes imported energy cheaper',
                  "Alternatives: help with bills ([[C:pay part of everyone's bills]]): protects demand, but costly when debt is high, and it may keep inflation up; targeted support is cheaper",
                  'Supply-side investment ([[C:insulation, wind farms and nuclear power]]): deals with the cause but too slow for this shock',
                  'The answer depends on spare capacity, on how long prices stay high and on whether wages follow',
                  'Evaluation: a small rise, or a readiness to act, may be right where expectations are at risk; large rises to fight an imported and temporary price change are likely to do more harm than good',
                  'Examples: the European Central Bank raised rates in 2011 because of dear oil and had to reverse this within months; in 2021 many central banks waited, and inflation in the UK reached 11.1% in October 2022',
                  'An overall assessment of whether raising interest rates is the wrong response to energy-led inflation'],
              'Real, checked 24 Dec 2026: the price of gas in Europe (International Monetary Fund, through the FRED database; 2026 is the mean of the first three quarters, 13.6, 15.5 and 21.4); inflation (series D7G7) and GDP growth (series ABMI) from the Office for National Statistics. Checked 23 Dec 2026: the MPC voted 5 to 4 on 17 December 2026 to hold Bank Rate at 4%; CPI inflation 3.6% in November; Ofgem\'s price cap rises by about 26% for January to March 2027; the OBR (October 2026) expects public sector net debt to peak at around 97% of GDP.')

    di = [F(x, 10) for x in (97, 237, 543, 1052)]
    f1 = chart('Spending on building data centres in the USA in October of each year (US$ billion, yearly rate)', [2021, 2023, 2025, 2026], [('Spending', di)], 'US$ billion', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(4)], half=True, source='Source: US Census Bureau')
    pr2 = [F(x, 10) for x in (1112, 1096, 1129, 1164, 1195, 1223)]
    f2 = chart('Output per hour worked in US businesses, July to September of each year (index, 2017 = 100)', y[4:], [('Output per hour', pr2)], 'Index (2017 = 100)', fmt_=lambda v: '%.1f' % v, fig=2, half=True, ymin=100, source='Source: US Bureau of Labor Statistics')
    T.context(MU, (1910, '01 multiplier from the MPC applied to a change read from a figure: two steps; 03 short and long-run effects on one diagram (2024 P2 Q7); 04 judging an investment boom'), 'AQA 2024 P2 Q01–Q04 (shape)', 'The data centre boom', [f1, f2],
              ('Concrete, cables and cooling', ["From the road it looks like a very large warehouse with no windows. Inside are tens of thousands of computers that train and run artificial intelligence. Building one can cost over a billion dollars. For two years it keeps thousands of electricians, engineers and builders in work, and fills every guest house for miles around. Cafes near one large site have taken on extra staff, and a local van dealer had its best year since it opened.",
                                               "Spending of this kind has become one of the fastest-growing parts of the economy. The companies behind it borrow some of the money and use their own profits for the rest. They are not building because of the profits they make today. They are betting that demand for artificial intelligence will go on growing, and that whoever builds first will win. When one firm announces a new site its rivals soon follow.",
                                               "Suppliers of cable, steel and cooling equipment are investing too, because their order books are full. Once it is open, though, a data centre needs only about a hundred staff. Most of the computers inside it are imported. And unless a country can produce more electricity, every new centre competes for power with factories and homes."]),
              ('Boom or bubble?', ["Supporters say that this is what an industrial revolution looks like. Railways, electricity and the internet all needed huge investment before anyone knew exactly how they would be used. If artificial intelligence lets a lawyer, a nurse or an engineer do more in an hour, the whole economy will be able to produce more, and to pay higher wages without inflation. Output per hour has begun to rise faster after many weak years.",
                                "Doubters remember how those stories went. In the 1840s British investors lost fortunes in railway companies whose lines were never built. In 2001 the collapse of internet firms tipped several countries into recession. The rails and the cables were useful in the end, but not to the people who had paid for them. If the sums do not add up, orders for new centres could stop almost overnight, and builders, suppliers and their workers would feel it first.",
                                "There is a quieter worry as well. Electricians who wire data centres are not wiring hospitals or homes. Many states offer tax breaks to firms that build there, and compete with each other to win the next site. 'We should ask what else we could have built,' said one economist. 'A country can invest a great deal and still invest in the wrong things.'"]),
              'Assume that the marginal propensity to consume in the USA is 0.5. Using the data in Extract A (Figure 1), calculate the total rise in national income that results from the increase in spending on building data centres between 2023 and 2026, if there is spare capacity.',
              calc2('$163 billion', 'rise in spending = 105.2 − 23.7 = $81.5 billion; multiplier = 1 ÷ (1 − 0.5) = 2; 81.5 × 2 = $163 billion', 'the correct multiplier (2) or the correct rise in spending ($81.5 billion) with one slip after that; using the 2026 level ($210.4 billion) with the right multiplier'),
              'Explain how the data in Extract A show that investment in data centres may have helped to raise labour productivity in the USA.',
              ['Labour productivity is output per hour worked. Investment gives workers more and better capital, so each hour can produce more',
               'Figure 1: the yearly rate of spending rose from $9.7 billion in October 2021 to $105.2 billion in October 2026, more than ten times as much',
               'Figure 2: output per hour rose from 109.6 in 2022 to 122.3 in 2026, a rise of about 12% in four years',
               'Both rose over the same years, which fits the view that the new computers help people to do more in an hour',
               'Output per hour fell between 2021 and 2022, when spending on data centres was still small',
               'Good answers note that a data centre takes about two years to build, so spending in 2026 cannot explain the gains before it, and that skills, other investment and the recovery from the pandemic also affect productivity'],
              ('B', 'Suppliers of cable, steel and cooling equipment are investing too', 'With the help of a diagram, explain how a rise in investment may increase real national output in the short run and in the long run.'),
              ['Diagram: AD shifts right in the short run (Y1 to Y2) and LRAS shifts right in the long run (to Y3), with a smaller rise in the price level. One diagram with both shifts, or two diagrams',
               'Short run: investment is a component of AD. Spending on building creates income ([[B:electricians, engineers and builders in work]])',
               'Multiplier: that income is spent again ([[B:fills every guest house]])',
               'Accelerator: growing orders lead suppliers to add capacity of their own ([[B:their order books are full]])',
               'Long run: a larger and better capital stock raises productivity and normal capacity, so LRAS shifts right',
               'Leakage: imported computers raise other countries\' output ([[B:Most of the computers inside it are imported]])',
               'If there is little spare capacity, or too little electricity, the short-run effect is partly inflation',
               'Good answers explain both time periods and do not run the two together'],
              ('C', 'A country can invest a great deal and still invest in the wrong things', 'Using the data in the extracts and your knowledge of economics, assess the view that governments should encourage an investment boom because more investment always benefits an economy.'),
              ['Definitions: investment, multiplier, accelerator, LRAS, asset price bubble',
                  'Context: spending on building data centres in the USA rose to more than ten times its 2021 level, while output per hour rose by about a tenth (Extract A)',
                  'For: AD, jobs and tax revenue rise now; capacity and productivity rise later, so output can grow without inflation (diagram with AD and LRAS)',
                  'New technology can spread to every industry ([[C:do more in an hour]]); external benefits mean that firms alone may invest too little',
                  'Encouragement can direct investment to poorer regions and bring forward electricity supply',
                  'Against: booms built on expectations can collapse; the negative multiplier and accelerator then work in reverse ([[C:stop almost overnight]]). Herding: [[B:its rivals soon follow]]',
                  'Opportunity cost: scarce electricians, power and land ([[C:not wiring hospitals or homes]]). Near full capacity more investment crowds out other uses and raises prices',
                  'Few permanent jobs ([[B:only about a hundred staff]]), and much spending leaks into imports',
                  'Environmental costs from electricity and water use',
                  'Government failure: poor information in picking winners; subsidies for projects that would have gone ahead anyway; lobbying by large firms',
                  '"Always" is too strong: value depends on the return to society. Even past bubbles left useful networks, but at a high cost',
                  'Better policies: general support such as skills, planning, power supply and stable rules, and bank regulation to limit risky lending',
                  'Evaluation: depends on spare capacity, on whether productivity gains appear and on who carries the risk',
                  "Examples: the railway boom of the 1840s and the internet boom of the 1990s ended in crashes but left useful networks behind; China's property boom left many flats empty; Ireland attracted data centres, which now use more than a fifth of its electricity",
                  'An overall assessment of whether governments should encourage an investment boom because more investment always benefits an economy'],
              'Real, checked 24 Dec 2026: spending on building data centres (US Census Bureau, seasonally adjusted yearly rates for October, as reported by Anadolu Agency; buildings only, not the computers inside) and output per hour in the nonfarm business sector (US Bureau of Labor Statistics, revised on 8 December 2026, through the FRED database). The marginal propensity to consume of 0.5 is an assumption, and the people quoted are invented. Checked 23 Dec 2026: the Bank of England says that UK growth in the third quarter of 2026 (0.6% after the ONS revision of 22 December) was partly due to AI-related investment.')
