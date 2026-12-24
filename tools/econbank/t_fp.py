"""Fiscal policy (spec 4.2.5.1).

Real shapes: Nov 2021 P3 MCQ 10, 2022 P3 MCQ 6 and 17, 2023 P3 MCQ 17 and 30, 2025 P3 MCQ 4 and 6, and the Paper 2 items on
Scottish income tax (2019 Context 2), Greece's debt (Nov 2021 Context 1), Ireland's surplus (2023), the deficit (2024 Q14) and
the national debt (2025 Q9 and Q10). The February mock bank already has the essay on cyclical and structural deficits and the
fiscal rules, so the essays here stay off it."""
from topic import *

TX, PR, BD, CS, FE = ('Taxes and government spending', 'Progressive, proportional and regressive taxes', 'Budget balance and national debt', 'Cyclical and structural deficits', 'Effects of fiscal policy')
bn = lambda v: ('−' if v < 0 else '') + '£%s billion' % (num(abs(v)) if v == int(v) else fmt(abs(v), 1))
p1 = lambda v: fmt(v, 1) + '%'
gbp = lambda v: '£' + num(v)
XL, YL = 'Real national output', 'Price level'
def line(a, b, x0, x1): return [(x0, a + b * x0), (x1, a + b * x1)]
def ad(k, lab, **o): return (line(k, -1, max(8, k - 92), min(88, k - 8)), lab)
def sr(k, lab): return (line(k, 1, max(8, 8 - k), min(90, 92 - k)), lab)
def lr(x, lab): return ([(x, 0), (x, 92)], lab, -12, -6)
OB = 'Source: OBR forecast, October 2026'
def uk_tax(y):
    """income tax on earnings in England, 2026-27: allowance 12 570 (tapered over 100 000), 20% to 50 270, 40% to 125 140, 45%"""
    pa = max(0, 12570 - max(0, y - 100000) / F(2)); t = 0
    band = [(37700, F(20, 100)), (125140 - 37700, F(40, 100)), (10 ** 12, F(45, 100))]
    left = max(0, y - pa)
    for w, r_ in band:
        t += min(left, w) * r_; left = max(0, left - w)
    return F(t)
assert uk_tax(20000) == 1486 and uk_tax(60000) == 11432 and uk_tax(100000) == 27432 and uk_tax(150000) == 53703

def register(B):
    T = Topic(B, 'Fiscal policy', 'fp')

    # =============================== TAXES AND SPENDING ===============================
    T.mc(TX, (1560, 'direct and indirect told apart'), 'Spec 4.2.5.1 (MCQ shape)', 'Which one of the following is a direct tax?', 'Corporation tax', ['Air passenger duty', 'Fuel duty', 'Tobacco duty', 'Value added tax'],
         'A direct tax is paid by the person or firm on whose income, profit or wealth it is charged. Corporation tax is charged on company profits. The others are taxes on spending: a seller pays them to the government and may pass them on in the price.')
    T.mc(TX, (1580, 'types of spending: transfers are not payment for output'), 'Spec 4.2.5.1 (MCQ shape)', 'Which one of the following is a transfer payment?', 'The state pension', ['Interest paid on a loan to build a road', 'The cost of a new hospital', 'The pay of soldiers', 'The purchase of school books'],
         'A transfer moves money from taxpayers to others without any good or service being produced in return. It is not counted in G in aggregate demand, although it raises consumption when it is spent. The pay of soldiers and the school books are current spending on services, and the hospital is capital spending.')
    T.mc(TX, (1590, 'capital against current spending'), 'Spec 4.2.5.1 (MCQ shape)', 'Which one of the following is capital spending by the government?', 'Building a new railway line', ['Paying unemployment benefits', 'Paying the salaries of train drivers', 'Paying for electricity in schools', 'Repairing potholes that appear each winter'],
         'Capital spending adds to the stock of assets, such as roads, schools and equipment, and may raise the economy\'s capacity. Current spending pays for running services from day to day. Benefits are transfer payments.')
    T.mc(TX, (1640, 'principles of taxation, listed as untested'), 'Spec 4.2.5.1 (MCQ shape)', 'A tax raises £50 million a year but costs £40 million a year to collect. Which principle of a good tax does it fail?', 'Economy', ['Certainty', 'Convenience', 'Equity', 'Flexibility'],
         'A tax should be cheap to collect compared with what it raises. Certainty means that people know what they must pay, convenience that it is easy to pay, equity that it is fair, and flexibility that it can be changed when conditions change.')
    T.mc(TX, (1660, 'principles again, by example: horizontal equity'), 'Spec 4.2.5.1 (MCQ shape)', 'Two people have the same income and the same needs. One pays twice as much tax as the other because their income comes from work and not from rent. This breaks the principle that a tax should be', 'fair between people in the same position', ['cheap to collect', 'easy to understand', 'progressive', 'related to the benefits received'],
         'Treating equals equally is called horizontal equity. Vertical equity is about how people with different incomes are treated, which is where progressive taxes come in. The tax may be clear and cheap to collect and still be unfair.')
    T.mc(TX, (1600, 'reasons for taxes other than revenue'), 'AQA 2025 P3 MCQ 06 (shape)', 'A government raises the duty on cigarettes by a large amount and expects total revenue from it to fall. What is the most likely reason for the policy?', 'To change what people buy', ['To increase aggregate demand', 'To make the tax system more progressive', 'To pay for lower income tax', 'To reduce the cost of collecting taxes'],
         'Taxes are used to alter the pattern of economic activity as well as to raise money. This one is meant to correct a market failure by discouraging a demerit good. It cannot pay for other tax cuts if revenue falls, and it takes a larger share of income from poor smokers.')
    f = chart('Selected items of UK government spending, 2026–27 (£ billion)', ['Health', 'Pensioners', 'Debt interest', 'Education', 'Defence'], [('Spending', [F(x) for x in (212, 170, 124, 95, 42)])], '£ billion', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(5)], source=OB)
    T.num(TX, (1650, 'a share of a total and a real figure; adding up first'), 'AQA 2023 P2 Q01 (MCQ shape)', 'Figure 1 shows some of the main items of UK government spending. Total spending is £1 449 billion.\n\nWhat percentage of total spending goes on health and education together?', F(307, 1449) * 100, [F(307, 643) * 100, F(212, 1449) * 100, F(307, 1142) * 100, F(95, 1449) * 100], p1,
          '212 + 95 = £307 billion, and 307 ÷ 1 449 × 100 = 21.2%. Dividing by the total of the five bars (£643 billion) gives 47.7%, but the figure shows only some of the items. Debt interest costs more than education.', f)
    T.mc(TX, (1690, 'incidence of a corporation tax; it is on profits: a repeated error (2023 P2 Q4)'), 'AQA 2023 P2 Q04 (MCQ shape)', 'Corporation tax rises from 20% to 25%. Which one of the following firms will pay no more tax as a direct result?', 'A large firm that made a loss this year', ['A large exporter that made a small profit', 'A profitable firm with only a few customers', 'A profitable firm with very high sales', 'A profitable foreign firm with a factory in the UK'],
         'Corporation tax is charged on profits and not on sales, size or number of workers. A firm that makes a loss has nothing to tax. Examiners reported that many answers treated it as a cost of production like wages, which it is not.')
    T.num(TX, (1920, 'marginal tax and lost benefits combined: poverty trap, a calculation not seen in any paper'), 'AQA 2019 P2 Q05 (MCQ shape)', 'A worker earns an extra £2 000 a year. Income tax is 20% and national insurance 8% of the extra earnings. A benefit is also cut by 55p for every £1 of extra income after tax.\n\nHow much of the £2 000 does the worker keep?', 648, [340, 1440, 900, 792, 560], gbp,
          'Tax and national insurance take 28%: £560, leaving £1 440. The benefit falls by 0.55 × 1 440 = £792, so the worker keeps £648. The effective marginal rate is 67.6%, higher than the top rate of income tax. Adding the three rates (83%) would leave £340, but the benefit is cut on income after tax.')

    # =============================== PROGRESSIVITY ===============================
    T.mc(PR, (1690, '2022 P3 Q17 twin: 40% right, over half thought that paying more money makes a tax progressive'), 'AQA 2022 P3 MCQ 17', 'The table shows the tax paid by three people.\n\n' + tab(['Person', 'P', 'Q', 'R'], ['Income (£)', '20 000', '40 000', '80 000'], ['Tax (£)', '3 000', '5 600', '10 400']) + '\n\nThe tax is', 'regressive, because the average rate of tax falls as income rises',
         ['progressive, because those with more income pay more tax', 'progressive, because the marginal rate of tax is constant', 'proportional, because tax rises whenever income rises', 'regressive, because the tax raises too little money'],
         'Average rates: 3 000 ÷ 20 000 = 15%, 5 600 ÷ 40 000 = 14%, 10 400 ÷ 80 000 = 13%. The rich pay more pounds but a smaller share of income, so the tax is regressive. In 2022 only 40% got the real question right, mostly because they looked at the pounds.')
    T.num(PR, (1640, 'income tax with an allowance: 2019 P2 Q5'), 'AQA 2019 P2 Q05', 'In a country the first £10 000 of income is free of tax. The rate is 20% on the next £30 000 and 40% on anything above that.\n\nHow much tax is paid on an income of £55 000?', 12000, [22000, 18000, 9000, 14000, 16000], gbp,
          'Nothing on £10 000, 20% of £30 000 = £6 000, and 40% of the remaining £15 000 = £6 000: a total of £12 000. Only the part of the income above £40 000 is taxed at 40%. Taking 40% of the whole income gives £22 000.')
    T.num(PR, (1700, 'average rate from bands'), 'AQA 2022 P3 MCQ 17 (shape)', 'The first £12 000 of income is free of tax, and the rest is taxed at 25%.\n\nWhat is the average rate of tax on an income of £30 000?', 15, [25, F(125, 10), 10, F(45, 1), F(40, 1)], p1,
          'Tax = 25% × (30 000 − 12 000) = £4 500, and 4 500 ÷ 30 000 × 100 = 15.0%. The marginal rate is 25%. Because of the tax-free amount the average rate rises with income, so a single rate with an allowance is progressive.')
    T.mc(PR, (1650, 'why VAT is usually called regressive'), 'AQA 2025 P2 Q10 (MCQ shape)', 'Why is VAT at a single rate usually regressive when measured against income?', 'Poorer households spend a larger share of their income',
         ['Poorer households pay a higher rate of VAT', 'Poorer households pay more VAT in pounds', 'Richer households can claim the tax back', 'The tax is collected by firms and not by the government'],
         'A rich household saves part of its income, and saving does not bear VAT. So VAT takes a smaller share of its income, although it pays more pounds. Zero rates on food and children\'s clothes make the tax less regressive.')
    T.mc(PR, (1590, 'proportional tax defined through numbers'), 'AQA 2022 P3 MCQ 17 (shape)', 'A country taxes all income at 15%, with no tax-free amount. This tax is', 'proportional, because everyone pays the same share of income',
         ['progressive, because those with more income pay more', 'progressive, because 15% is a low rate', 'regressive, because the poor find it harder to pay', 'regressive, because the rate does not rise with income'],
         'A tax is proportional when the average rate is the same at every income. It may be harder for a poor person to spare 15%, but the word regressive has an exact meaning: the share of income taken falls as income rises.')
    T.mc(PR, (1660, 'fiscal drag: frozen thresholds and inflation'), 'AQA 2019 P2 Q08 (MCQ shape)', 'Income tax thresholds in the UK are frozen until 2031 while wages rise with prices. What happens?', 'More people pay the higher rate, and average tax rates rise',
         ['Average tax rates fall, because incomes are higher', 'Fewer people pay the higher rate, and revenue falls', 'Real tax payments stay the same for everyone', 'The rate of tax in each band goes up'],
         'As money incomes rise, a larger part of each person\'s income is taxed, and at higher rates, although their real income is no higher. This is called fiscal drag. The rates have not changed, which makes the increase in tax less noticeable.')
    T.mc(PR, (1700, 'which package makes the system more progressive'), 'AQA 2025 P2 Q10 (MCQ shape)', 'A government wants the tax system to be more progressive without changing total revenue. Which change would do this?', 'A higher tax-free allowance and a higher top rate of income tax',
         ['A higher rate of VAT and a lower basic rate of income tax', 'A higher tax on petrol and a lower top rate of income tax', 'A single rate of income tax with no allowance', 'Lower inheritance tax and a higher duty on tobacco'],
         'A larger allowance helps low earners most as a share of their income, and the higher top rate takes more from those with the most. The other changes move the burden towards spending taxes or away from high incomes and wealth.')
    inc = [20000, 40000, 60000, 100000, 150000]
    T.num(PR, (1910, 'average rate across three bands from real UK bands: 2019 P2 Q5 with two more steps and the average, not the marginal, rate asked for'), 'AQA 2019 P2 Q05 (shape)', 'In England in 2026–27 income tax is 0% on the first £12 570 of earnings, 20% on earnings from there up to £50 270, and 40% on earnings from there up to £125 140.\n\nWhat is the average rate of income tax on earnings of £80 000?', uk_tax(80000) / 80000 * 100, [F(40, 1), F(80000 - 12570) * F(20, 100) / 800, F(80000 - 12570) * F(40, 100) / 800, F(20, 1), F(30, 1)], p1,
          'Tax = 20% × 37 700 + 40% × 29 730 = £7 540 + £11 892 = £19 432. The average rate is 19 432 ÷ 80 000 × 100 = 24.3%. The marginal rate is 40%, but it applies only to the last £29 730. The mean of the two rates, 30%, ignores how much income is in each band.')

    # =============================== BUDGET BALANCE AND DEBT ===============================
    T.mc(BD, (1600, 'debt against deficit: confused in every report'), 'AQA 2025 P2 Q09 (MCQ shape)', 'A government\'s budget deficit falls from £100 billion to £60 billion. What happens to the national debt, other things being equal?', 'It rises, but by less than in the previous year',
         ['It falls by £40 billion', 'It falls by £60 billion', 'It rises, and by more than in the previous year', 'It stays the same'],
         'The deficit is a flow: what is borrowed in a year. The national debt is a stock: the total still owed. As long as there is a deficit, the debt goes on rising. It falls only when there is a surplus.')
    bal = [F(x) for x in (-40, -95, -60, 15, 20)]
    f = chart('Budget balance of one country, 2021 to 2025 (£ billion)', [2021, 2022, 2023, 2024, 2025], [('Balance', bal)], '£ billion', kind='bar', ymin=-125, fmt_=lambda v: ('−' if v < 0 else '') + '%d' % abs(v), show=[(0, i) for i in range(5)])
    T.num(BD, (1680, '2023 P3 Q30 twin'), 'AQA 2023 P3 MCQ 30', 'Figure 1 shows a government\'s budget balance over five years.\n\nBy how much did its national debt change over the five years, other things being equal?', 160, [230, 195, -160, 35, -20], lambda v: ('A rise of £%s billion' if v > 0 else 'A fall of £%s billion') % num(abs(v)),
          'Deficits add to the debt: 40 + 95 + 60 = £195 billion. Surpluses reduce it: 15 + 20 = £35 billion. The change is 195 − 35 = £160 billion. Adding all the numbers without their signs gives £230 billion.', f)
    T.num(BD, (1720, 'debt ratio with growth in the denominator: the point that separated answers in 2025 P2 Q9'), 'AQA 2025 P2 Q09 (MCQ shape)', 'A country\'s national debt is £900 billion and its GDP is £1 000 billion. In a year it borrows another £36 billion and nominal GDP grows by 6%.\n\nTo one decimal place, what is its debt as a percentage of GDP at the end of the year?', F(936, 1060) * 100, [F(936, 10), F(900, 1060) * 100, 96, F(954, 10), F(873, 10)], p1,
          'Debt is now 936 and GDP 1 060: 936 ÷ 1 060 × 100 = 88.3%. The debt has gone up by £36 billion, but the ratio has fallen from 90%, because GDP grew faster (6%) than the debt (4%). A government with a deficit can still have a falling debt ratio.')
    T.mc(BD, (1650, 'why the ratio rises in a recession with no change in policy'), 'AQA 2025 P2 Q09 (MCQ shape)', 'Why does the national debt as a percentage of GDP usually rise in a recession, even if the government changes nothing?', 'Tax revenue and GDP both fall while spending on benefits rises',
         ['Interest rates rise as people save less', 'Households borrow more to pay their bills', 'The government must repay its debt more quickly', 'The trade deficit is added to the national debt'],
         'Lower incomes and spending cut tax receipts and more people claim benefits, so the government borrows more. The ratio is also divided by a smaller GDP. Household debt and the trade deficit are separate things and are not part of the national debt.')
    T.mc(BD, (1610, 'the OBR: 31% right in 2023'), 'AQA 2023 P3 MCQ 17', 'What is a main role of the Office for Budget Responsibility?', 'To judge whether the government is likely to meet its own fiscal targets',
         ['To decide how much tax the government should raise', 'To lend money to the government', 'To set the fiscal targets for the government', 'To set the interest rate paid on government debt'],
         'The OBR is independent. It publishes forecasts for the economy and the public finances and reports on whether the targets are likely to be met. The government sets the targets, and the taxes and spending. In 2023 fewer than a third of students knew this.')
    T.mc(BD, (1670, 'who holds the debt: internal or external'), 'AQA 2023 P3 Q33 (MCQ shape)', 'Two countries have debts of 100% of GDP. Country X owes the money to its own residents in its own currency. Country Y owes it to foreigners in US dollars. Why is Country Y at greater risk?', 'If its currency falls, its debt costs more to repay',
         ['Foreign lenders never lend to a government again', 'Its government can print dollars to repay the debt', 'Its interest payments remain inside the country', 'Its national debt is part of its trade deficit'],
         'It has to earn or buy dollars. A fall in its currency raises the size of the debt in its own money, as happened to Sri Lanka before 2022. Interest paid to its own residents would stay in the economy, but interest paid abroad leaves it.')
    T.mc(BD, (1640, 'debt interest and opportunity cost'), 'Nov 2021 P2 Q04 (MCQ shape)', 'In 2026–27 the UK government is expected to spend about £124 billion on debt interest and £95 billion on education. This shows that a large national debt', 'has an opportunity cost',
         ['has no effect on taxpayers', 'is always caused by spending on education', 'must be repaid within a year', 'will always lead to default'],
         'Money used to pay lenders cannot be used for schools, hospitals or tax cuts. How heavy the burden is depends on the interest rate, on what the borrowing was used for and on how fast the economy grows.')
    T.mc(BD, (1690, 'surplus effects'), 'AQA 2023 P2 Q03 (MCQ shape)', 'A government moves from a budget deficit to a budget surplus by raising taxes. Which result is most likely in the short run?', 'Aggregate demand grows more slowly',
         ['Exports become cheaper because taxes are higher', 'The national debt rises more quickly', 'The rate of interest on government bonds rises', 'Unemployment falls because the budget balances'],
         'Higher taxes take spending power out of the economy, so consumption or investment falls. A surplus lets the government pay back some of its debt, and lower borrowing tends to reduce, not raise, the yield on its bonds. The budget balance is not the same as the balance of trade.')
    T.num(BD, (1950, 'debt dynamics: the largest deficit that keeps the ratio steady; 2025 P2 Q9 reasoning put into numbers and turned round'), 'AQA 2025 P2 Q09 (MCQ shape)', 'A country\'s national debt is £2 400 billion, which is 80% of its GDP. Nominal GDP is expected to grow by 5% next year.\n\nWhat is the largest budget deficit it can have next year without a rise in its debt as a percentage of GDP?', 120, [0, 150, 96, 480, 600], lambda v: '£%s billion' % num(v),
          'For the ratio to stay at 80% the debt can grow as fast as GDP: 5% of £2 400 billion = £120 billion. Check: GDP goes from £3 000 billion to £3 150 billion, and 2 520 ÷ 3 150 = 80%. A balanced budget is not needed. If GDP stopped growing, any deficit at all would push the ratio up.')

    # =============================== CYCLICAL AND STRUCTURAL ===============================
    T.mc(CS, (1640, 'definition, applied; a top-band idea in 2024 P2 Q14'), 'AQA 2024 P2 Q14 (MCQ shape)', 'An economy is producing at its normal capacity and its government still has a budget deficit. This deficit is', 'structural', ['a current account deficit', 'cyclical', 'part of the national debt'],
         'A cyclical deficit is the part caused by a weak economy, and it disappears as output returns to normal. What remains when there is no output gap is structural. Growth will not remove it: the government would have to change its taxes or spending.')
    T.num(CS, (1680, 'splitting a deficit into two parts'), 'AQA 2024 P2 Q14 (MCQ shape)', 'A country in recession has a budget deficit of £90 billion. The recession has reduced tax revenue by £35 billion and raised spending on benefits by £15 billion.\n\nWhat is its structural deficit?', 40, [50, 55, 75, 140, 70], bn,
          'The cyclical part is what the recession has caused: 35 + 15 = £50 billion. The rest, 90 − 50 = £40 billion, would remain when the economy recovered. Both the lost taxes and the extra benefits have to be taken out.')
    T.mc(CS, (1600, 'automatic stabilisers'), 'AQA 2019 P2 Q07 (MCQ shape)', 'Which one of the following is an automatic stabiliser?', 'A rise in spending on unemployment benefits in a recession',
         ['A cut in VAT announced in a recession', 'A new programme of road building', 'A rise in Bank Rate when inflation is high', 'An increase in the minimum wage each April'],
         'Automatic stabilisers work without any new decision. In a recession tax payments fall and benefits rise, so incomes and spending fall by less. In a boom the opposite happens. The VAT cut and the road programme are discretionary: someone has to decide on them.')
    T.mc(CS, (1660, 'using the output gap to interpret a deficit'), 'AQA 2022 P2 Q11 (MCQ shape)', 'A country has a balanced budget during a strong boom, with output well above its normal capacity. What does this suggest?', 'It probably has a structural deficit',
         ['It has a cyclical deficit', 'It has a structural surplus', 'Its national debt must be falling fast', 'Its taxes are too high'],
         'In a boom tax receipts are unusually high and benefit spending is low. If the budget is only balanced in such good conditions, there would be a deficit at normal output. This is why looking at the budget balance alone can mislead a government in good times.')
    T.mc(CS, (1690, 'right policy for the type of deficit'), 'AQA 2024 P2 Q14 (MCQ shape)', 'Almost all of a country\'s budget deficit is cyclical. What is the best reason for its government not to raise taxes at once?', 'Higher taxes would weaken demand, and recovery will reduce the deficit anyway',
         ['A cyclical deficit does not add to the national debt', 'Higher taxes would turn it into a trade deficit', 'The deficit was caused by taxes that were too high', 'The structural deficit would become larger at once'],
         'Raising taxes in a slump reduces spending further and may lower output so much that tax receipts hardly rise. As the economy recovers, the deficit shrinks by itself. The borrowing does add to the debt, but the debt can be dealt with later.')
    T.mc(CS, (1650, 'what makes a structural deficit grow'), 'AQA 2024 P2 Q14 (MCQ shape)', 'Which one of the following is most likely to increase a country\'s structural budget deficit?', 'A permanent cut in income tax without any cut in spending',
         ['A fall in world trade that lasts for six months', 'A mild winter that lowers energy use', 'A short recession followed by a full recovery', 'A temporary rise in unemployment'],
         'Structural means that it would be there even with the economy at normal capacity. A permanent tax cut reduces revenue in every year. The other changes are temporary, and their effects on taxes and benefits will pass.')
    T.mc(CS, (1720, 'uncertainty: why the split is hard to measure'), 'AQA 2024 P2 Q14 (MCQ shape)', 'Why do economists often disagree about the size of a country\'s structural deficit?', 'Nobody can observe normal capacity output directly',
         ['Governments do not publish their total borrowing', 'The cyclical deficit is always larger than the structural one', 'The national debt changes every day', 'Structural deficits exist only in recessions'],
         'To remove the effect of the cycle one has to know how large the output gap is, and that depends on an estimate of potential output. Total borrowing is known. If potential output is overestimated, the structural deficit will look too small and taxes may be cut by mistake.')
    y6 = [2020, 2021, 2022, 2023, 2024, 2025]
    f = chart('Budget deficit and output gap of one country, 2020 to 2025 (% of GDP)', y6, [('Budget deficit', [F(x, 10) for x in (62, 51, 40, 34, 33, 34)]), ('Output gap', [F(x, 10) for x in (-40, -27, -12, -2, 1, 2)])], '% of GDP', ymin=-6, fmt_=lambda v: ('−' if v < 0 else '') + '%.1f' % abs(v), show=[(0, 3), (1, 3)])
    T.mc(CS, (1760, 'reads the type of deficit from two lines: one of the weakest themes (2022 P2 Q11, 2024 P2 Q14)'), 'AQA 2024 P2 Q14 (MCQ shape)', 'Figure 1 shows a country\'s budget deficit and its output gap. The government has not changed its tax rates or its spending plans.\n\nWhat do the data suggest about the deficit?', 'By 2025 it was almost entirely structural',
         ['By 2025 it was almost entirely cyclical', 'In 2020 it was entirely structural', 'It fell after 2020 because taxes were raised', 'It will disappear if the economy grows for one more year'],
         'In 2020 output was 4% below normal and much of the deficit came from the slump. By 2023 the gap had closed, but a deficit of about 3.4% remained, and it hardly changed after that. Recovery had done all it could. The rest needs higher taxes or lower spending.', f)
    T.num(CS, (1930, 'cyclically adjusted balance from a rule of thumb and an output gap, then a policy change: three steps, beyond any paper'), 'AQA 2024 P2 Q14 (MCQ shape)', 'A country\'s budget deficit is 5.0% of GDP, and its output is 4% below normal capacity. Each 1% of negative output gap adds 0.5% of GDP to the deficit. The government wants a surplus of 1.0% of GDP when output is back to normal.\n\nBy how much must it raise taxes or cut spending, as a percentage of GDP?', 4, [3, 2, 6, 1, 8], p1,
          'The cyclical part is 4 × 0.5 = 2.0% of GDP, so the structural deficit is 5.0 − 2.0 = 3.0%. To move from a deficit of 3.0% to a surplus of 1.0% takes 4.0% of GDP. Starting from the whole deficit gives 6.0%, which would mean cutting more than is needed, because recovery will do part of the work.')

    # =============================== EFFECTS OF FISCAL POLICY ===============================
    f = sketch([sr(6, 'SRAS'), ad(110, 'AD₁'), ad(86, 'AD₂')], XL, YL, 'AD/AS diagram: AD shifts left from AD1 to AD2 along SRAS', guides=[(52, 58, 'Y₁', 'P₁'), (40, 46, 'Y₂', 'P₂')], pts=[(52, 58, 'E₁', 8, 4), (40, 46, 'E₂', 8, 4)])
    T.mc(FE, (1590, '2022 P3 Q6 twin'), 'AQA 2022 P3 MCQ 06', 'Figure 1 shows a change in an economy from E₁ to E₂.\n\nWhich fiscal policy could cause this change?', 'An increase in income tax', ['A cut in VAT', 'A rise in Bank Rate', 'An increase in spending on hospitals', 'An increase in the state pension'],
         'Higher income tax leaves households with less to spend, so consumption falls and AD shifts left. A rise in Bank Rate would shift AD the same way, but it is monetary policy. The other changes add to demand.', f)
    T.mc(FE, (1610, 'expansionary fiscal policy'), 'AQA 2022 P3 MCQ 06 (shape)', 'Which combination is the clearest example of expansionary fiscal policy?', 'Lower taxes and higher government spending', ['Higher interest rates and lower taxes', 'Higher taxes and lower government spending', 'Lower interest rates and higher taxes', 'Lower interest rates and quantitative easing'],
         'Fiscal policy is the use of taxes, spending and the budget balance. It is expansionary when it adds to aggregate demand, which means a larger deficit or a smaller surplus. Interest rates and quantitative easing are monetary policy.')
    T.mc(FE, (1690, 'supply-side effect of fiscal policy'), 'AQA 2024 P2 Q07 (MCQ shape)', 'Which fiscal measure is most likely to raise both aggregate demand now and long-run aggregate supply later?', 'More spending on railways and training', ['A cut in the training budget', 'A higher state pension', 'A one-off payment to every household', 'A rise in the rate of corporation tax'],
         'Building work and trainers\' pay add to demand at once. Better transport and skills raise productivity, so LRAS shifts right later. Higher pensions and one-off payments add to demand but do little for capacity.')
    T.mc(FE, (1650, 'crowding out'), 'Nov 2021 P2 Q04 (MCQ shape)', 'What is meant by saying that government borrowing may crowd out private investment?', 'It raises interest rates, so firms borrow less', ['It makes firms move their factories abroad to avoid tax', 'It makes households spend more on imports', 'It uses up all the money that the central bank can create', 'It lowers interest rates, so firms have less reason to save'],
         'If the government borrows more when savings are scarce, interest rates may rise and some private projects no longer pay. The effect is strongest near full employment. In a slump there are idle savings and workers, and public spending may encourage private investment instead.')
    T.num(FE, (1690, 'multiplier times change in G, from the MPC only'), 'AQA 2023 P3 MCQ 10 (shape)', 'A government spends an extra £6 billion on building schools. The marginal propensity to consume is 0.6.\n\nWhat is the total rise in national income, if the price level does not change?', 15, [10, F(36, 10), 36, F(96, 10), 24], bn,
          'Multiplier = 1 ÷ (1 − 0.6) = 2.5, so national income rises by 6 × 2.5 = £15 billion. If prices rise or the economy is near capacity the final effect will be smaller. £9.6 billion stops after the second round of spending.')
    T.mc(FE, (1660, 'which tax cut raises consumption most'), 'AQA 2025 P2 Q10 (MCQ shape)', 'A government wants to raise consumption as much as possible for each £1 billion that it gives up in tax. Whose taxes should it cut?', 'Those of people on low incomes', ['Those of banks that are short of capital', 'Those of exporting firms', 'Those of people on high incomes', 'Those of people who own large estates'],
         'People on low incomes usually have a high marginal propensity to consume, because many of their needs are not yet met. The rich are more likely to save a tax cut. This also makes the first-round effect, and the multiplier effect, larger.')
    T.mc(FE, (1640, 'budget effect of growth, 2019 and 2023 P2'), 'AQA 2019 P2 Q07 (MCQ shape)', 'Why does faster economic growth usually improve a government\'s budget balance?', 'Tax receipts rise and spending on benefits falls',
         ['Exports rise, and export earnings go to the government', 'Interest rates fall, so people save more', 'The government needs to spend less on defence', 'The national debt is cancelled as incomes rise'],
         'Higher incomes, spending and profits bring in more income tax, VAT and corporation tax, and fewer people need support. Examiners reported that many answers mentioned only income tax, or confused the budget with the balance of trade.')
    T.mc(FE, (1710, 'Laffer reasoning needs care: when can a cut raise revenue?'), 'AQA 2019 P2 Q08 (MCQ shape)', 'A cut in the top rate of income tax from 70% to 60% increases tax revenue. What must be true?', 'Taxable income rose by more than one sixth', ['Taxable income rose by exactly 10%', 'Taxable income stayed the same', 'The number of taxpayers doubled', 'The rate of inflation fell'],
         'Revenue = rate × taxable income. For revenue to stay the same income must rise to 70 ÷ 60 = 1.167 times its old level, so a larger rise than one sixth is needed. This may happen at very high rates, because people work more or stop avoiding tax. At low rates it is unlikely.')
    T.num(FE, (1940, 'net effect of a balanced change in G and T through the MPC: needs first-round reasoning for tax and full for spending'), 'AQA 2023 P3 MCQ 10 (shape)', 'A government raises income tax by £10 billion and spends all of it on public services. The marginal propensity to consume is 0.8, and there are no imports or taxes on extra income.\n\nWhat happens to national income, if the price level does not change?', 10, [0, 50, -40, 2, 90], lambda v: 'It does not change' if v == 0 else ('It rises by £%s billion' if v > 0 else 'It falls by £%s billion') % num(abs(v)),
          'Multiplier = 1 ÷ (1 − 0.8) = 5. The extra spending adds 10 × 5 = £50 billion. The tax cuts consumption at first by only 0.8 × 10 = £8 billion, because £2 billion would have been saved: 8 × 5 = £40 billion. The net effect is +£10 billion. So a change that leaves the budget balance alone still raises demand.')

    # =============================== EXTRACT A PAIRS ===============================
    av = [uk_tax(x) / x * 100 for x in inc]
    lab = ['£20 000', '£40 000', '£60 000', '£100 000', '£150 000']
    MOCK = 'Source: Areté, from gov.uk rates'
    f = chart('Average rate of income tax on yearly earnings in England, 2026–27 (%)', lab, [('Average rate', av)], '% of earnings', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(5)], source=MOCK)
    T.pair(PR, (1750, '01 tax by bands, as 2019 P2 Q5, with a second band; 02 progressive (2022 P3 Q17: 40% right) shown from data'), 'AQA 2019 P2 Q05–Q06', 'Who pays income tax?',
           [table('Table 1: Income tax on earnings in England, 2026–27', ['Band', 'Earnings', 'Rate (%)'], [['Tax free', 'Up to £12 570', 0], ['Basic', '£12 571 to £50 270', 20], ['Higher', '£50 271 to £125 140', 40], ['Additional', 'Over £125 140', 45]], source='Source: gov.uk')], f,
           'Using the data in Extract A (Table 1), calculate the income tax paid in a year by someone who earns £62 000. Give your answer to the nearest pound.',
           calc2(gbp(uk_tax(62000)), '20% × (50 270 − 12 570) = £7 540; 40% × (62 000 − 50 270) = £4 692; total £12 232', 'one of the two parts right, or the right method with a slip'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that income tax in England is progressive.',
           ['A tax is progressive if the percentage of income taken rises as income rises',
            'Table 1: the marginal rate rises in steps from 0% to 20%, 40% and 45%',
            'Figure 1: the average rate rises from 7.4% on £20 000 to 19.1% on £60 000 and 35.8% on £150 000',
            'Someone on £150 000 earns 7.5 times as much as someone on £20 000 but pays about 36 times as much tax (£53 703 against £1 486)',
            'It is the rising percentage, not the larger number of pounds, that makes the tax progressive',
            'Good answers note that other taxes, such as VAT, may be regressive, so this does not describe the whole tax system'],
           'Rates and thresholds checked on gov.uk on 23 Dec 2026. The personal allowance is reduced for incomes above £100 000, which is included in Figure 1.')
    f = chart('Selected items of UK government spending, 2026–27 (£ billion)', ['Health', 'Pensioners', 'Debt interest', 'Education', 'Defence'], [('Spending', [F(x) for x in (212, 170, 124, 95, 42)])], '£ billion', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(5)], source=OB)
    T.pair(BD, (1710, '01 a borrowing figure as a share of spending; 02 real UK data on pressure on the public finances (2019 P2 Q6 turned round)'), 'AQA 2019 P2 Q06', 'Living beyond its means?',
           [table('Table 1: UK public finances (£ billion)', ['Item', '2026–27', '2031–32'], [['Borrowing', 133, 68], ['Debt interest', 124, 160], ['Net debt (%)', '95.5', '95.6']], source=OB + '. Net debt is a % of GDP')], f,
           'In 2026–27 total government spending is forecast to be £1 449 billion. Using the data in Extract A (Table 1), calculate the percentage of this spending that is paid for by borrowing. Give your answer to one decimal place.',
           calc2(p1(safe(F(133, 1449) * 100, 1)), '133 ÷ 1 449 × 100 = %s%%' % fmt(F(133, 1449) * 100, 2), 'the right method with a slip in rounding, or no % sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the UK government may find it hard to increase spending on public services.',
           ['Spending has to be paid for by taxes or by borrowing, and borrowing adds to the national debt',
            'Table 1: borrowing is £133 billion in 2026–27, so the government already spends far more than it receives',
            'Debt is about 95.5% of GDP and is not expected to be any lower in 2031–32',
            'Debt interest is £124 billion, more than education (£95 billion) and almost three times defence (£42 billion); by 2031–32 it is expected to be £160 billion',
            'Figure 1: health and pensioners take £382 billion, and an ageing population pushes both up',
            'Good answers explain opportunity cost, or note that borrowing is expected to halve, which may leave more room later'],
           'OBR, Economic and fiscal outlook and Brief guide, October 2026, checked 23 Dec 2026.')
    Yu = [1992, 1994, 1996, 1998, 2000]
    f = chart('Federal government revenue and spending in the United States, 1992 to 2000 (% of GDP)', Yu, [('Spending', [F(x, 10) for x in (212, 201, 193, 182, 175)]), ('Revenue', [F(x, 10) for x in (167, 173, 180, 190, 198)])], '% of GDP', ymin=14, fmt_=lambda v: '%.1f' % v, source='Source: US Office of Management and Budget; Federal Reserve Bank of St Louis')
    T.pair(CS, (1910, '01 a change in a balance that crosses from deficit to surplus: sign errors are the documented fault; 02 needs cyclical reasoning, a top-band idea in 2024 P2 Q14'), 'AQA 2023 P2 Q03 and 2024 P2 Q14 (shape)', 'The deficit that mended itself',
           [table('Table 1: The United States, 1991 to 2000', ['Year', '1991', '1992', '1994', '1996', '1998', '2000'], [['Growth (%)', '−0.1', '3.5', '4.0', '3.8', '4.5', '4.1'], ['Jobless (%)', '6.8', '7.5', '6.1', '5.4', '4.5', '4.0']], source='Source: World Bank; US Bureau of Labor Statistics')], f,
           'The GDP of the United States was $6 520 billion in 1992 and $10 251 billion in 2000. Using the data in Extract A (Figure 1), calculate the change in the government\'s budget balance between 1992 and 2000. Give your answer in $ billion to one decimal place.',
           calc2('an improvement of $529.2 billion', '1992: (16.7 − 21.2)% × 6 520 = −$293.40 billion; 2000: (19.8 − 17.5)% × 10 251 = +$235.77 billion; 235.77 − (−293.40) = $529.17 billion', 'one of the two balances right; OR $57.6 billion (the signs were not used)'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that much of the budget deficit in 1992 may have been cyclical.',
           ['A cyclical deficit is caused by a downturn and disappears as the economy recovers',
            'Table 1: real GDP fell slightly in 1991, and unemployment reached 7.5% in 1992',
            'Figure 1: in 1992 spending was 21.2% of GDP and revenue only 16.7%, as the automatic stabilisers would predict after a recession',
            'As growth continued, unemployment fell every two years, to 4.0% in 2000, and a deficit of 4.5% of GDP became a surplus of 2.3%',
            'Benefits fell and tax receipts rose as people found work and earned more',
            'Good answers note that a surplus of 2.3% is more than a recovery alone would bring, so changes in policy, such as higher taxes and slower growth of spending, probably explain part of it'],
           'Real data, checked 24 Dec 2026: OMB through FRED (federal outlays and receipts, financial years); World Bank (GDP and growth); Bureau of Labor Statistics (unemployment).')
    Yv = [2013, 2016, 2019, 2022, 2025]
    f = chart('Government investment and business investment in the UK, 2013 to 2025 (£ billion, 2024 prices)', Yv, [('Government', [F(x) for x in (59, 66, 74, 85, 99)]), ('Business', [F(x) for x in (233, 293, 298, 305, 320)])], '£ billion', ymin=0, fmt_=lambda v: '%d' % v, source='Source: ONS')
    T.pair(FE, (1720, '01 a ratio of two changes; 02 crowding in, the reverse of what students are taught to expect'), 'Nov 2021 P2 Q02 (shape)', 'Crowded out or crowded in?',
           [table('Table 1: The UK', ['Year', '2013', '2019', '2025'], [['Bank Rate (%)', '0.50', '0.75', '3.75'], ['Jobless (%)', '7.6', '3.8', '4.9']], source='Source: Bank of England (end of year); ONS')], f,
           'Using the data in Extract A (Figure 1), calculate how much business investment rose for each extra £1 of government investment between 2013 and 2025. Give your answer to two decimal places.',
           calc2('£2.18', '(320 − 233) ÷ (99 − 59) = 87 ÷ 40 = 2.175', 'both changes right (£87 billion and £40 billion) with a slip in the division, or no £ sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that government investment may have encouraged private investment and not replaced it.',
           ['Crowding out means that government borrowing raises interest rates and leaves less for private firms',
            'Figure 1: government investment rose from £59 billion to £99 billion while business investment rose too, from £233 billion to £320 billion',
            'Both rose in every period shown, which is the opposite of crowding out',
            'Table 1: from 2013 to 2019 Bank Rate hardly changed (0.50% to 0.75%), so borrowing did not become much dearer',
            'Unemployment was 7.6% in 2013, so there were spare workers for both to use',
            'Better roads, railways and hospitals lower firms\' costs and bring them orders, which makes new projects worthwhile',
            'Good answers note that after 2019, when Bank Rate rose to 3.75% and unemployment was lower, business investment grew much more slowly (£298 billion to £320 billion), so some crowding out is possible, and that both may have risen because of the recovery'],
           'Real data, checked 24 Dec 2026: ONS series DLWF (general government) and NPEL (business investment), chained volumes, and MGSX (unemployment); Bank of England Bank Rate history.')

    # =============================== NINE-MARKERS ===============================
    T.nine(FE, (1720, '2024 P2 Q7 twin with public spending: AD first and LRAS later'), 'AQA 2024 P2 Q07', 'A railway to Birmingham',
           """More than 33,000 jobs depend on the building of HS2, the new railway between London and Birmingham. Early in 2026 more than 12,500 people were working on it in the West Midlands. Hotels, cafés and builders' merchants along the route have been busy for years. Investors have bought land near the new station in Birmingham, where thousands of homes and offices are planned. When the line opens, a journey that now takes about an hour and twenty minutes will take about fifty. That will not be soon. The government now expects the first trains between 2036 and 2039, and a cost of up to £102.7 billion.""",
           'a journey that now takes about an hour and twenty minutes will take about fifty', 'With the help of a diagram, explain how government spending on infrastructure may affect real output in the short run and in the long run.',
           'AD shifts right from AD1 to AD2 and then LRAS shifts right from LRAS1 to LRAS2: real output rises from Y1 to Y2 and on to Y3',
           ['Government investment is part of G, so AD rises as soon as work begins ([[More than 33,000 jobs depend on the building of HS2]])',
            "Multiplier: wages are spent locally and become other people's incomes ([[have been busy for years]])",
            'Short run: output and employment rise along SRAS, and the price level may rise as well (diagram)',
            'Long run: faster journeys, and more room for goods trains on the old line, raise productivity ([[will take about fifty]])',
            'New firms invest, so the capital stock grows ([[bought land near the new station]]) and LRAS shifts right',
            'With more capacity, output can rise with less upward pressure on prices',
            'The two effects are years apart ([[between 2036 and 2039]])',
            'Good answers use one diagram for both stages and separate demand from supply'],
           real='Checked 24 Dec 2026: government statements on HS2, May and December 2026, and Greater Birmingham Chambers, January 2026. Journey times are approximate. Hotels, cafés and merchants are described in general terms.',
           facts='the Department for Transport and the Greater Birmingham Chambers of Commerce, 2026')
    T.nine(BD, (1740, '2019 P2 Q7 and 2023 P2 Q3 in reverse: a downturn and the budget; both sides of the budget are needed'), 'AQA 2023 P2 Q03', "Spain's sudden deficit",
           """In 2007 the Spanish government received more than it spent, and its finance ministry was proud of a surplus of almost 2% of GDP. Two years later it had a deficit of about 11%. The building boom had ended. Sales of homes, cars and furniture collapsed, and with them the taxes that they had brought in. The unemployment rate rose from 8% to 18%, and millions of people claimed benefits. The government did spend extra money on public works. But most of the change came without any decision at all, because incomes had fallen so fast.""",
           'most of the change came without any decision at all', "With the help of a diagram, explain why a recession is likely to increase a government's budget deficit.",
           'AD shifts left from AD1 to AD2: real output falls from Y1 to Y2, so tax receipts fall and benefit spending rises',
           ['Budget deficit: government spending is greater than revenue in a year',
            'Diagram: AD falls, so real output, incomes and employment fall ([[The building boom had ended]])',
            'Less income tax and social insurance as jobs and hours are lost ([[from 8% to 18%]])',
            'Less VAT and property tax as spending falls ([[Sales of homes, cars and furniture collapsed]]) and less corporation tax as profits fall',
            'More spending on unemployment and other benefits ([[millions of people claimed benefits]])',
            'These are automatic stabilisers: no decision is needed',
            'This part of the deficit is cyclical and should shrink when output recovers; taxes on a housing boom may not come back',
            'Good answers cover both revenue and spending and do not confuse the deficit with the national debt'],
           real='Checked 24 Dec 2026: a surplus of 1.9% of GDP in 2007 and a deficit of 11.2% in 2009, with revenue down from 41.5% to 35.3% of GDP, are from the Bank of Spain. Unemployment of about 8% and 18% is from general knowledge.',
           facts='the Bank of Spain')
    T.nine(PR, (1780, 'a Lorenz curve used for a tax change; many know the curve, few link the tax to disposable income'), 'AQA 2025 P2 Q10 (9-mark shape)', 'One rate for all Hungarians',
           """Until 2010 income tax in Hungary was progressive, and high earners paid about twice the rate of low earners. In 2011 the government replaced it with a single rate of 16% on every forint that anyone earned. It also reduced a tax credit for people on low pay. Economists at the country's central bank worked out who had gained. In the poorest fifth of the population, almost three times as many people lost as gained. In the richest fifth, a million people gained, and their household income rose by an average of 12%. The government argued that a simple tax would bring more work and less cheating.""",
           'almost three times as many people lost as gained', 'With the help of a diagram, explain how a change from a progressive income tax to a proportional income tax may affect the distribution of income.',
           'Lorenz curve for income after tax: it moves further from the line of equality, from L1 to L2',
           ['Progressive tax: the average rate rises with income ([[high earners paid about twice the rate]]). Proportional tax: the same share of every income',
            'Low earners lose the benefit of the lowest rate and of tax credits ([[reduced a tax credit for people on low pay]])',
            'High earners gain most because the top rate has gone ([[an average of 12%]])',
            'Lorenz curve: the share of income after tax received by the poorest falls, so the curve bows further out',
            'If total revenue falls there may be less for benefits and services, which adds to the effect',
            'Possible effect the other way: a lower top rate may reduce avoidance or bring more work and jobs ([[more work and less cheating]])',
            'Good answers say that the change is in income after tax, and use the diagram to show it'],
           real='Checked 24 Dec 2026: P. Benczúr and others, a study published by the central bank of Hungary: poorest fifth 1.46 million worse off and 0.54 million better off; richest fifth 1.02 million better off by 12.4% on average; tax changes only, before any change in work. The rates in 2010 were 17% and 32%.',
           facts='Magyar Nemzeti Bank')

    # =============================== ESSAYS ===============================
    T.essay(TX, (1910, '15 on the principles of taxation, never set; 25 on a wealth tax: no ready-made answer, equity against revenue, with evidence'), 'AQA 2025 P2 Q10 (shape)', ('09', '10'),
            "In 1776 Adam Smith wrote that a tax should be fair, certain, convenient to pay and cheap to collect. The UK raises about £1.3 trillion a year. Income tax and national insurance bring in £580 billion of it and VAT £186 billion. Taxes on wealth, such as inheritance tax, bring in much less, although the wealth of British households is several times as large as their yearly income. Some campaigners would like a yearly tax of 2% on fortunes of more than £10 million.",
            'Explain the principles that economists use to judge whether a tax is a good one.',
            ['Purpose of taxes: revenue, redistribution, correcting market failure, managing demand',
             'Equity: horizontal (equals treated equally) and vertical (ability to pay): progressive, proportional and regressive taxes',
             'Economy: cheap to collect compared with the revenue. PAYE is cheap; a tax with many exceptions is not',
             'Certainty and convenience: people know what they owe and can pay easily, as VAT is paid with each purchase',
             'Efficiency: it should not discourage useful activity or change choices more than intended; taxes on goods with inelastic demand cause less change',
             'Flexibility: easy to alter as conditions change',
             'Principles conflict: a tax that is simple may be unfair (a poll tax), and a fair one may be complicated',
             'Good answers apply each principle to a real tax and do not only list them'],
            'Evaluate the view that the UK should introduce a yearly tax on large fortunes.',
            ['Definitions: wealth (a stock) and income (a flow); progressive tax. Context: high borrowing and debt; most revenue comes from income and spending',
                  'For: wealth is much more unequally distributed than income; those with fortunes have a greater ability to pay',
                  'Gains in wealth are often untaxed until sold, so a yearly tax treats income from work and from property more equally',
                  'Reduces inequality of opportunity passed on between generations; may push owners to use idle assets',
                  'Revenue could pay for services or a cut in taxes on work, without hitting consumption much, as the MPC of the rich is low',
                  'Against: valuing houses, private companies and art every year is costly and disputed (economy, certainty)',
                  'Owners may be rich in assets but short of cash, such as farms and family firms',
                  'Mobility: some would leave or move assets abroad, taking other tax payments with them; several European countries have given up such taxes',
                  'It may discourage saving and investment, reducing LRAS',
                  'A small number of taxpayers makes revenue uncertain',
                  'Alternatives: reform council tax, tax capital gains like income, close reliefs in inheritance tax. These use taxes that already exist',
                  'Evaluation: strong on equity, weaker on economy and certainty. Its success depends on few exemptions and on cooperation between countries',
                  'Examples: Norway and Switzerland, which tax wealth every year; France, which dropped its wealth tax in 2018 and kept one on property; twelve rich countries had such a tax in 1990 and only about four or five have one now',
                  'An overall assessment of whether the UK should introduce a yearly tax on large fortunes'],
            'Revenue figures: OBR, October 2026 (checked 23 Dec 2026). Smith\'s principles are from The Wealth of Nations, Book V.')
    T.essay(FE, (1870, '15 is familiar AD analysis with AS added; 25 compares two policies and needs the state of the economy and of the public finances'), 'Nov 2021 P2 Q14 (shape)', ('11', '12'),
            'When output collapsed in 2020 the UK government paid most of the wages of nearly nine million people for a time. Its deficit reached £311 billion, the highest ever in peacetime. The Bank of England cut Bank Rate to 0.1%. The economy recovered faster than after 2008, but the national debt was left close to 100% of GDP, and Bank Rate is now 4%.',
            'Explain how fiscal policy can affect both aggregate demand and aggregate supply.',
            ['Define fiscal policy: government spending, taxation and the budget balance',
             'AD: G is a component; taxes and benefits alter disposable income and consumption; corporation tax alters investment (AD/AS diagram)',
             'Multiplier: the final change in income is larger than the first; depends on the MPC',
             'Automatic stabilisers and discretionary changes',
             'SRAS: indirect taxes, employers\' national insurance and business rates change firms\' costs',
             'LRAS: spending on education, health and infrastructure raises productivity; tax rates affect incentives to work and invest',
             'Time: demand effects come first, supply effects may take years',
             'Pattern of activity: taxes and subsidies move resources between industries',
             'Good answers use diagrams for both and give an example of a measure that does each'],
            'Evaluate the view that fiscal policy is more effective than monetary policy in getting an economy out of a recession.',
            ['Definitions: recession, fiscal and monetary policy',
                  'For fiscal: works directly on demand; the multiplier is large when there are spare resources; can be aimed at regions and groups with a high MPC',
                  'Furlough in 2020 kept workers attached to firms, limiting structural unemployment',
                  'When interest rates are near zero monetary policy has little room; low confidence means cheap credit is not used (liquidity trap)',
                  'Investment spending in a slump may also raise LRAS',
                  'For monetary: quick to change; independent, so free of politics; no direct addition to the national debt; reaches all borrowers and lowers the exchange rate',
                  'With Bank Rate at 4% there is now room to cut, unlike in 2009 or 2020',
                  'Limits of fiscal: lags in planning projects; higher debt interest; markets may demand higher yields; crowding out; hard to reverse',
                  'With debt near 100% of GDP the UK has less room than in 2008',
                  'Cause: if the recession comes from a supply shock, both kinds of demand policy may add to inflation',
                  'They work together: low rates make fiscal stimulus cheaper',
                  'Evaluation: depends on the level of interest rates, on the public finances and on the cause; in a deep slump with rates near zero fiscal policy is stronger, in a mild one monetary policy is safer',
                  'Examples: UK furlough scheme (2020), which paid wages for up to nine million jobs; cut in VAT from 17.5% to 15% (2009); QE after 2009; Japan, where rates near zero for twenty years brought little growth',
                  'An overall assessment of whether fiscal policy is more effective than monetary policy in a recession'],
            'Checked 23 Dec 2026: the OBR gives the 2020–21 deficit as £311 billion; Bank Rate is 4%. 8.9 million jobs were furloughed at the peak in May 2020 (HMRC).')
    T.essay(BD, (1880, '15 on consequences of deficits; 25 growth against cuts and taxes: 2024 P2 Q14 family, where the cyclical or structural distinction decides the answer'), 'AQA 2024 P2 Q13–Q14 (shape)', ('13', '14'),
            'The UK government expects to borrow £133 billion in 2026–27, which is 4.2% of GDP. Its debt is forecast to go on rising as a share of GDP until 2028–29, and interest costs more than £100 billion a year. Unemployment is not very high, so little of the deficit will disappear by itself. Some politicians want to cut spending and others would raise taxes. However, many argue that neither would be needed if the economy grew faster.',
            'Explain the possible consequences of a government having a large budget deficit for many years.',
            ['Define a budget deficit and link it to the national debt: each deficit adds to the stock of debt',
             'Debt interest rises: opportunity cost for services, or higher taxes later',
             'Yields may rise if lenders fear default or inflation, raising the cost of new borrowing and of private loans (crowding out)',
             'AD is higher than it would be: more output and jobs if there is spare capacity, inflation if there is not (diagram)',
             'Current account: some of the extra spending goes on imports',
             'If the money pays for investment, LRAS may rise and tax receipts with it; if it pays for current spending, future taxpayers receive less in return',
             'Less room to respond to the next shock',
             'Debt ratio may still fall if nominal GDP grows faster than the debt',
             'Good answers separate the short run from the long run'],
            'Assess the view that faster economic growth is the best way for this government to reduce its budget deficit.',
            ['Context: borrowing of 4.2% of GDP, much of it structural, as unemployment is 4.7% and not at the level of a deep recession: there is little spare capacity for a quick recovery to use',
                  'For growth: higher incomes, profits and spending raise tax revenue without higher rates, and fewer people claim benefits',
                  'It avoids the lost output and jobs that cuts or tax rises can cause, and GDP rises, so the deficit and the debt are smaller as a share of it',
                  'Against: near capacity, raising AD mainly raises prices (AD/AS diagram with a vertical LRAS), and interest rates may rise, which adds to debt interest',
                  'So the growth has to come from the supply side: LRAS shifts right through skills, infrastructure and investment',
                  'Supply-side policies take years, and lenders want action soon; many also cost money first, so the deficit may rise before it falls',
                  'Growth cannot be ordered: forecasts are often wrong, and a plan that relies on them may not be believed, so yields may rise',
                  'A structural deficit remains when output is at capacity, unless capacity itself grows faster than spending; public sector pay and pensions tend to rise with incomes',
                  'Alternative, spending cuts: quick and certain in cash terms, but cuts to investment or education lower future growth',
                  'Alternative, higher taxes: can be progressive or aimed at pollution, but may weaken incentives to work and invest',
                  'The policies interact: a sharp squeeze may slow growth and bring back part of the deficit, while a credible plan may lower yields and help investment',
                  'Evaluation: growth is the least painful way in the long run, but too slow and uncertain to rely on alone here; a gradual plan that protects public investment gives growth time to work',
                  'Examples: the UK after 1945, when growth and inflation cut the debt from about 250% to 50% of GDP in thirty years; the UK between 2010 and 2019, when spending cuts did most of the work; the USA in the late 1990s, where fast growth turned a deficit into a surplus',
                  'An overall assessment of whether faster growth is the best way for this government to reduce its deficit'],
            'Checked 24 Dec 2026: borrowing, debt and interest from the OBR, October 2026; unemployment from the ONS. Compare the UK after 2010, when most of the reduction in the deficit was planned to come from spending.')

    # =============================== CONTEXTS ===============================
    f1 = chart('Average rate of income tax on yearly earnings in England, 2026–27 (%)', ['£20k', '£40k', '£60k', '£100k', '£150k'], [('Average rate', av)], '% of earnings', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(5)], source=MOCK, half=True)
    f2 = chart('Selected UK receipts (IT + NI is income tax and national insurance) and spending, 2026–27 (£ billion)', ['IT + NI', 'VAT', 'Health', 'Pensions', 'Interest'], [('£ billion', [F(x) for x in (580, 186, 212, 170, 124)])], '£ billion', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(5)], fig=2, source=OB, half=True)
    T.context(PR, (1880, '02 needs average, not marginal, rates (2022 P3 Q17, 40%); 04 is 2019 P2 Q8 widened to the whole tax system, where 2025 answers on direct and indirect taxes needed supply-side effects and equity'), 'AQA 2019 P2 Q05–Q08', 'Who should pay?', [f1, f2],
              ('The tax rise that nobody announced', ["The rates of income tax have hardly changed for years, and ministers like to say so. Yet the share of income that goes in tax is on its way to the highest level since records began. The reason is that the thresholds have been frozen until 2031. As wages rise, each pound of the increase is taxed, and every year hundreds of thousands of people find that part of their pay is taxed at 40% for the first time.",
                                                   "Nurses, teachers and police officers who would once have been a long way below the higher rate now pay it. Economists call this fiscal drag. It raises a great deal of money, and it does so quietly. 'It is a tax rise for people who do not read the small print,' said one. Income tax and national insurance together bring in more than three times as much as VAT.",
                                                   "Those at the very top pay a large part of the total. The highest-paid one per cent of taxpayers provide more than a quarter of all income tax. Their pay, however, is easier to move than a nurse's. A film director or a trader can work in Dubai or Milan, take income as profits or put it off until next year. Each time a top rate goes up, some of the expected money fails to arrive."]),
              ('Fair, simple or good for growth?', ["Income tax is only part of the picture. A family on a low wage pays VAT on most of what it buys, duty on petrol and a council tax that is based on what its home was worth in 1991. When all taxes are added together, the poorest fifth of households pay a share of their income that is close to that paid by the richest fifth.",
                                                  "Those who want a more progressive system would raise the top rates, tax gains on property and shares in the same way as wages, and replace council tax with a tax on the present value of homes. The money, they say, could pay for hospitals or let low earners keep more. People with little money spend what they are given, so shops and small firms would gain as well.",
                                                  "Opponents answer that Britain needs growth before it needs more tax. Higher rates on those who save, invest and start companies would leave everyone poorer in the end, and they point to doctors who refuse extra shifts because so much of the pay would be taken. The real test of a tax system, they argue, is not how much it takes from the rich but how much it does for the poor, and that depends mainly on how the money is spent."]),
              'Using the data in Extract A (Figure 1), calculate how many pounds of income tax are paid by a person who earns £60 000 a year. Give your answer to the nearest £100.',
              calc2('£11 500', '19.1% × 60 000 = £11 460, which is £11 500 to the nearest £100', 'the right method with the answer not rounded (£11 460), or one slip'),
              'Explain how the data in Extract A show that the UK government may find it hard to cut taxes on income.',
              ['Income tax and national insurance are the largest source of revenue, so any cut has to be replaced or paid for by lower spending or more borrowing',
               'Figure 2: they bring in £580 billion, against £186 billion from VAT',
               'That is more than health, pensions and debt interest together (212 + 170 + 124 = £506 billion)',
               'These items are hard to cut: an ageing population raises the first two and debt interest has to be paid',
               'Figure 1: average rates are low for many earners (7.4% on £20 000), so cutting taxes there costs a lot in total but gives each person little',
               'Good answers link the size of the revenue to the size of the commitments'],
              ('B', 'As wages rise, each pound of the increase is taxed', 'With the help of a diagram, explain how frozen income tax thresholds may affect aggregate demand.'),
              ['Diagram: AD shifts left (or grows more slowly), from AD1 to AD2, with lower real output and a lower price level',
               'Frozen thresholds: more of each person\'s income is taxed and some of it at a higher rate ([[B:taxed at 40% for the first time]]). Average tax rates rise (fiscal drag)',
               'Real disposable income is lower than it would be, so consumption is lower',
               'Those with middle incomes have a fairly high MPC, so most of the lost income would have been spent',
               'Negative multiplier effect on other people\'s incomes',
               'It works as an automatic stabiliser: in a boom with fast wage growth it takes more out of the economy',
               'If the government spends the extra revenue, the fall in C may be more than balanced by a rise in G',
               'Good answers explain the step from thresholds to disposable income'],
              ('C', 'Britain needs growth before it needs more tax', 'Using the data in the extracts and your knowledge of economics, assess the view that the UK tax system should be made more progressive.'),
              ['Definitions: progressive, proportional and regressive taxes; the system means all taxes together',
                  'Context: income tax is already progressive, from 7.4% on £20 000 to 35.8% on £150 000 (Extract A), but indirect taxes and council tax offset much of it ([[C:close to that paid by the richest fifth]])',
                  'For: ability to pay; reduces inequality (Lorenz curve); marginal pound is worth more to the poor',
                  'Raises AD, because low earners have a higher MPC ([[C:spend what they are given]])',
                  'Revenue for services: pressure from health, pensions and £124 billion of debt interest',
                  'Against: incentives to work and invest ([[C:doctors who refuse extra shifts]]); lower LRAS',
                  'Mobility and avoidance ([[B:work in Dubai or Milan]]): Laffer curve; revenue already depends on a few people ([[B:more than a quarter of all income tax]])',
                  'How elastic is taxable income? At 45% the revenue-maximising rate is disputed',
                  'The method matters: taxing property and gains is harder to avoid than raising the top rate on pay',
                  'Spending side: benefits and services do more to reduce inequality than taxes ([[C:how the money is spent]])',
                  'Principles of taxation: equity against economy, certainty and efficiency',
                  'Evaluation: a case for making the whole system fairer by reforming property taxes and reliefs is stronger than the case for much higher top rates on income',
                  "Examples: the UK's 50p top rate (2010 to 2013), which raised much less than its supporters had hoped; Hungary's flat tax of 2011, after which the Gini coefficient was estimated to rise from 0.26 to 0.30; Denmark, with high taxes, high employment and low inequality",
                  'An overall assessment of whether the UK tax system should be made more progressive'],
              'Checked 23 Dec 2026: income tax rates and thresholds (gov.uk); thresholds frozen until 2031 (Budget, October 2026); receipts and spending from the OBR, October 2026. Quotations are illustrative.')

    y6 = ['2019–20', '2020–21', '2021–22', '2022–23', '2023–24', '2024–25']
    # debt: financial years to June, as published in the Star (Kenya), 20 Feb 2026; growth: IMF (FRED series KENNGDPRPCPPPT), calendar years
    dd, gg = [F(x, 10) for x in (636, 684, 667, 720, 655, 687)], [F(x, 10) for x in (57, 51, -3, 76, 49, 57, 47)]
    f1 = chart('Public debt of Kenya, financial years 2019–20 to 2024–25 (% of GDP)', y6, [('Debt', dd)], '% of GDP', ymin=50, fmt_=lambda v: '%.1f' % v, show=[(0, 0), (0, 3), (0, 4)], half=True, source='Source: Treasury of Kenya, reported in the Star, 2026')
    f2 = chart('Growth of real GDP in Kenya, 2018 to 2024 (% a year)', list(range(2018, 2025)), [('Growth', gg)], '% a year', kind='bar', ymin=-1, fmt_=lambda v: ('−' if v < 0 else '') + '%.1f' % abs(v), fig=2, show=[(0, 2), (0, 3)], half=True, source='Source: International Monetary Fund')
    T.context(BD, (1910, '01 a rise in debt in money terms, needing the ratio applied to two GDPs; 04 borrowing to invest: Nov 2021 P2 Q4 with the reason for borrowing made the issue'), 'Nov 2021 P2 Q01–Q04 (shape)', 'Kenya: borrow and build', [f1, f2],
              ('Rails, roads and power lines', ["Kenya has built a great deal in a short time. In 2013 only 37% of its people had electricity at home. Ten years later 79% had it. A new railway between the port of Mombasa and the capital, Nairobi, opened in 2017. Passengers now make the journey in about five hours, half the time that the bus takes, and containers can go inland without spending days on a crowded road. Supporters say that no private company would have paid for any of this.",
                                       "Most of the money was borrowed. The railway cost about $3.6 billion, and a state bank in China lent 90% of it. When the economy stopped growing in 2020, the government went on borrowing and building. Real GDP bounced back in the next year, and it has grown by about 5% a year since. Farmers and small workshops along the new power lines can now use pumps, fridges and welding machines.",
                                       "Not everything has gone well. The railway cost about a third more per kilometre than a similar line in Tanzania, which is electric. Several officials were arrested in 2018 over payments for land. The track stopped at Naivasha, far from the border that it was meant to reach, because there was no more money. The line earned about $165 million last year. Kenya spends around $1 billion a year on repaying its Chinese loans."]),
              ('The bill arrives', ["Interest now takes about a third of all the money that Kenya's government raises. That leaves less for schools and hospitals. About half of the debt is owed to foreign lenders, much of it in dollars, so each fall in the currency makes it larger. In 2014 the government could borrow dollars at under 7%. When that loan had to be repaid ten years later, the new one cost about 10%.",
                                     "In June 2024 the government tried to raise taxes to pay its debts. Huge protests followed, in which dozens of people died, and the plan was withdrawn. Ministers have since looked for other ways to build. The railway is being extended towards Uganda without new loans from Chinese banks. The state is borrowing against future taxes on cargo, and Chinese transport firms are taking a share of the project and of the risk.",
                                     "Some economists still think that borrowing was right. A road or a power line that raises output will raise tax revenue for decades, they say, and later generations will use it too. Others reply that this is true of good projects only. Rich countries can borrow in their own currency, and a debt of 70% of GDP does not trouble them. A poorer country can lose the trust of lenders quickly. The World Bank has said that better control of projects would have saved Kenya hundreds of millions of dollars."]),
              "Kenya's nominal GDP was about 10.7 trillion shillings in 2020 and 16.2 trillion shillings in 2024. Using these figures and the data in Extract A (Figure 1) for 2019–20 and 2023–24, calculate the increase in Kenya's public debt. Give your answer in trillion shillings to one decimal place.",
              calc2('3.8 trillion shillings', '2019–20: 63.6% × 10.7 = 6.81 trillion; 2023–24: 65.5% × 16.2 = 10.61 trillion; 10.61 − 6.81 = 3.80 trillion shillings', 'one of the two amounts right, or no units; 1.9% (the change in the ratio) scores 0'),
              'Explain how the data in Extract A show that extra government borrowing may have helped the economy of Kenya to recover.',
              ['Borrowing lets the government spend more than it raises in tax, which adds to AD',
               'Figure 1: debt rose from 63.6% of GDP in 2019–20 to 72.0% in 2022–23, so borrowing was large',
               'Figure 2: real GDP fell by 0.3% in 2020 and then grew by 7.6% in 2021',
               'Growth of 4.9% and 5.7% in the next two years was close to the rate before 2020 (5.7% and 5.1%)',
               'This fits extra spending raising demand at first and investment raising capacity later',
               'Good answers note that part of the recovery would have happened anyway when the pandemic eased, and that the ratio also depends on the growth of nominal GDP: it fell to 65.5% in 2023–24 although the debt in shillings was still rising'],
              ('B', 'Ten years later 79% had it', "With the help of a diagram, explain how better infrastructure may increase a country's long-run aggregate supply."),
              ['Diagram: LRAS shifts right from LRAS1 to LRAS2: potential output rises from Y1 to Y2 and the price level is lower than it would have been. A PPF is also credited',
               'Infrastructure is part of the capital stock used by every firm: ports, railways and power',
               'Lower costs and less waiting: the same workers and goods can move more ([[B:without spending days on a crowded road]])',
               'Electricity lets firms use machines and work longer hours ([[B:pumps, fridges and welding machines]])',
               'Better links attract foreign direct investment, which adds capital and technology',
               'Workers can reach more jobs, so skills are better matched ([[B:half the time that the bus takes]])',
               'Only useful projects have this effect ([[B:stopped at Naivasha]])',
               'Good answers separate the effect on capacity from the effect on demand while building'],
              ('C', 'A road or a power line that raises output will raise tax revenue for decades', 'Using the data in the extracts and your knowledge of economics, evaluate the view that governments should borrow to pay for investment in infrastructure.'),
              ['Definitions: budget deficit, national debt, capital and current spending, infrastructure',
               'Context: debt rose from 63.6% to 68.7% of GDP in five years while growth recovered to about 5% (Extract A)',
               'For: AD rises in a slump, with multiplier effects; idle resources mean little crowding out',
               'LRAS rises, so incomes and tax receipts rise ([[C:raise tax revenue for decades]])',
               'Fairness between generations: those who will use the assets help to pay for them ([[C:later generations will use it too]])',
               'Public goods and externalities: private firms would supply too little ([[B:no private company would have paid]])',
               'Against: interest has an opportunity cost ([[C:less for schools and hospitals]]) and rates may rise when loans are renewed ([[C:the new one cost about 10%]])',
               'Exchange rate risk when debt is in dollars ([[C:each fall in the currency makes it larger]])',
               'Government failure: poor choice of projects, higher costs, corruption ([[B:officials were arrested]]); the line earns far less than its loans cost ([[B:about $165 million last year]])',
               'What counts as investment? A rule can be abused; independent checks reduce the risk ([[C:better control of projects]])',
               'Alternatives: taxes ([[C:Huge protests followed]]), private finance ([[C:taking a share of the project and of the risk]]), charges for users; each has problems of equity or monopoly',
               'Depends on the return on the project compared with the interest rate, the state of the economy, the currency of the debt and the quality of government',
               'Comparison with rich countries: a debt of 70% is low for the UK but may be high for a country that borrows abroad',
               'Examples: electricity in Kenya, a clear success, against its railway; HS2 in the UK, whose cost has risen to as much as £102.7 billion; Germany, which borrowed too little for its railways and loosened its rule in 2025',
               'Evaluation: borrowing is justified for well-chosen projects whose return is above the cost of finance, more so in a slump; not for all spending with the name of investment',
               'An overall assessment of whether governments should borrow to pay for infrastructure'],
              'Real, checked 24 Dec 2026. Debt: the Star (Kenya), February 2026 (reports from the Treasury of Kenya differ by a point or so in some years, for example 67.8% in June 2025). Growth: IMF. Electricity: International Energy Agency. Railway: World Bank and Transparency International as reported by Citizen Digital, and AFP, March 2026. The bond of 2024 (yield 10.375%) and the one it replaced (6.875%): Reuters report on CNBC Africa. The protests of 2024: Economics Observatory. Nominal GDP (rounded) is from general knowledge.',
              facts='the Star (Kenya) and the IMF')
