"""Income and wealth distribution (spec 4.1.7.1 to 4.1.7.3). The spec rules out working out a Gini coefficient, so every question
here only reads or interprets one.

Real shapes: 2018 P1 Q11 and Q12, Nov 2020 P1 Q12, 2022 P1 Q13 and Q14, in-work poverty 2023 P1 Q05 to Q08, 2022 P3 MCQ 16 and 17,
2023 P3 MCQ 27 and 2025 P3 MCQ 23. Wealth, and equality against equity, have not been set on their own yet."""
from topic import *

DI, LG, PV, RD = ('Income, wealth and equity', 'Lorenz curve and Gini coefficient', 'Poverty', 'Redistribution policies')
AX = ('Cumulative share of households (%)', 'Cumulative share of income (%)')

def lorenz(curves, alt, guides=(), areas=(), eq=True):
    """curves: (function on 0..100, label, x of the label, y of the label)"""
    ls = [([(0, 0), (100, 100)], '')] + [(curve(f, 0, 100), '') for f, *_ in curves]
    return sketch(ls, *AX, alt, guides=[(100, 100, '100', '100')] + list(guides), areas=areas,
                  notes=([(33, 53, 'Line of equality')] if eq else []) + [(x, y, lab) for _, lab, x, y in curves if lab])

pw = lambda g: (lambda p: 100 * (p / 100) ** g)

def register(B):
    T = Topic(B, 'Income and wealth distribution', 'iw')

    # =============================== INCOME, WEALTH AND EQUITY ===============================
    T.mc(DI, (1560, 'income against wealth'), 'AQA 2018 P1 Q12 (MCQ shape)', 'Which one of the following is part of a person\'s wealth and not of their income?', 'The value of the house that they own', ['Dividends from their shares', 'Rent that a tenant pays them', 'The interest on their savings', 'Their wage for the month'],
         'Wealth is a stock: what someone owns at one moment, less what they owe. Income is a flow over a period of time. A house or a share is wealth, and the rent or the dividend that it brings is income.')
    T.mc(DI, (1590, 'why wealth is more unequal'), 'AQA 2018 P1 Q12 (MCQ shape)', 'In most countries wealth is distributed more unequally than income. Which one of the following helps to explain this?', 'Wealth can be saved up and passed on to children', ['Everyone receives some income, so nobody has any wealth', 'Income is never taxed', 'Only people with high wages can own a house', 'Wealth is measured each month and income is not'],
         'People with high incomes save more, the savings earn a return, and families may pass on what they own. Over many years small gaps become large. Many households have an income but own very little, and some owe more than they own.')
    T.mc(DI, (1630, 'cause of pre-tax inequality: 2022 P1 Q13'), 'AQA 2022 P1 Q13 (MCQ shape)', 'Which change is most likely to make the distribution of pre-tax incomes more unequal?', 'New technology raises the demand for highly skilled workers only', ['More workers train for skilled jobs', 'The government raises income tax on the rich', 'The minimum wage rises faster than other wages', 'The rents and profits of the rich fall'],
         'Skilled workers already earn more, and higher demand raises their pay further. Training more people raises the supply of skilled labour and narrows the gap. Income tax changes what people keep, not their pre-tax income.')
    T.mc(DI, (1640, 'equality against equity: never set'), 'Spec 4.1.7.1 (MCQ shape)', 'A council gives every child in the town exactly the same amount for school transport. Children who live far from school say that this is unfair. Which statement is correct?', 'The payment is equal, but it may not be equitable', ['The payment is both unequal and inequitable', 'The payment is equitable, but it is not equal', 'The payment must be equitable because it is equal'],
         'Equality means that all get the same. Equity means fairness, and whether equal shares are fair depends on needs and on people\'s views. Here the children have different needs, so many would say that a fair payment would be unequal.')
    T.mc(DI, (1620, 'value judgement in equity'), 'Spec 4.1.7.1 (MCQ shape)', 'Which one of the following is a judgement about equity?', 'A nurse deserves to earn as much as a banker', ['Bankers earn four times as much as nurses', 'Higher pay for nurses would raise public spending', 'The gap between the two has grown since 2010', 'The number of nurses rises when their pay rises'],
         'Equity is about what is fair, so it needs a value judgement: people may disagree and no data can settle it. The others are positive statements about inequality or its effects, which could be tested.')
    T.mc(DI, (1650, 'benefit of some inequality'), 'Spec 4.1.7.1 (MCQ shape)', 'Which argument supports the view that some inequality of income is good for an economy?', 'Higher pay is a reason to train and to take risks', ['People with low incomes spend most of what they earn', 'Poor children often leave school with few skills', 'Rich people can influence the government', 'Very unequal societies may have more crime'],
         'If all incomes were the same, there would be little financial reason to study for years or to start a firm. The other statements are true or possible, but they are costs of inequality or have no link with incentives.')
    T.mc(DI, (1660, 'cost of inequality for growth'), 'Spec 4.1.7.1 (MCQ shape)', 'How may a very unequal distribution of income reduce economic growth in the long run?', 'Talented children from poor families cannot afford to stay in education', ['High pay attracts skilled workers from abroad', 'Rich households save more, which pays for investment', 'The hope of high profit leads people to start firms', 'Workers accept jobs in regions where wages are higher'],
         'The economy loses skills that it could have had, so labour productivity is lower than it need be. The other three are ways in which inequality might increase growth.')
    T.mc(DI, (1610, 'who gains from dearer houses'), 'AQA 2018 P1 Q12 (MCQ shape)', 'House prices and rents double in ten years, while wages do not change. Whose position becomes worse?', 'People who rent and want to buy', ['Landlords who own several flats', 'People who own their home without a loan', 'People who will inherit a house', 'People with a mortgage at a fixed rate'],
         'Owners become wealthier, including those with a mortgage, since the house is worth more and the loan is not. Tenants pay more each month and find it harder to save, while the price that they need to reach moves away.')
    T.mc(DI, (1720, 'link from wealth to income inequality: 2022 P1 Q13 report says few made it'), 'AQA 2022 P1 Q13 (MCQ shape)', 'The share of national income that is paid as profit, rent and interest rises, and the share paid as wages falls. What is the most likely effect on the distribution of household income?', 'It becomes more unequal, because most assets are owned by a few households', ['It becomes less unequal, because the poor receive most of the interest', 'It becomes less unequal, because wages are lower', 'It becomes more unequal, because the poor pay more income tax', 'It does not change, because total income is the same'],
         'Profit, rent and interest go to the people who own shares, property and savings. Ownership is very concentrated, so more income goes to those who were already well off. In 2022 few students saw that unequal wealth is a cause of unequal income.')
    T.num(DI, (1740, 'net wealth with a mortgage: the percentage gain is larger than the rise in the price'), 'AQA 2018 P1 Q12 (MCQ shape)', 'A couple own a house worth £300 000 with a mortgage of £200 000. They also have savings of £50 000. House prices rise by 10%.\n\nBy how much does their wealth rise?', 20, [10, F(60, 7), 30, 12], lambda v: ('%s%%' % fmt(v, 1)).replace('.0%', '%'),
          'Wealth is what they own less what they owe: 300 + 50 − 200 = £150 thousand. The house gains £30 000, and the loan does not change: 30 ÷ 150 × 100 = 20%. People who own houses with a loan gain more than the percentage rise in prices, but would lose more in a fall.')
    T.mc(DI, (1730, 'one year against a lifetime: listed in the 2018 P1 Q12 mark scheme'), 'AQA 2018 P1 Q12 (MCQ shape)', 'In two countries the distribution of income in any one year is the same. In X most people stay in the same income group all their lives. In Y most people are poor when young and well off later.\n\nWhich statement is correct?', 'Lifetime incomes are more equal in Y than in X', ['Lifetime incomes are equal in X and unequal in Y', 'Lifetime incomes must be the same in both', 'There is no inequality in Y in any year', 'X has more social mobility than Y'],
         'Data for one year mix people at different stages of life. In Y a student with a low income will have a high one later, so inequality over a lifetime is smaller. In X there is little mobility, and those who are poor stay poor.')
    a, b = F(60) * F(105, 100) ** 10, F(40) * F(102, 100) ** 10
    T.num(DI, (1920, 'compound growth of two groups and then a share: beyond any calculation set on wealth'), 'AQA 2018 P1 Q12 (MCQ shape)', 'The richest tenth of households in a country own 60% of all wealth. Their wealth grows by 5% a year and that of everyone else by 2% a year.\n\nWhat share of all wealth will the richest tenth own after ten years, to the nearest whole number?', a / (a + b) * 100, [61, 78, 90, 98], lambda v: fmt(v, 0) + '%',
          'If total wealth is 100, the richest tenth own 60 × 1.05¹⁰ = 97.7 after ten years, and the others 40 × 1.02¹⁰ = 48.8. The share is 97.7 ÷ 146.5 × 100 = 67%. Adding 3% a year to 60% is wrong, because the total grows as well. Higher returns on large fortunes make inequality grow by itself.')

    # =============================== LORENZ CURVE AND GINI ===============================
    T.mc(LG, (1570, 'what the curve shows'), 'AQA 2018 P1 Q11 (MCQ shape)', 'What does a Lorenz curve for income show?', 'The share of all income that goes to each share of households', ['How average income changes over time', 'How much tax is paid at each level of income', 'The number of households below the poverty line', 'The rise in income when output increases'],
         'Households are lined up from the poorest to the richest. The curve shows, for example, that the poorest 40% receive 18% of all income. It says nothing about how high average income is.')
    f = lorenz([(pw(2.36), 'Lorenz curve', 84, 40)], 'Lorenz curve: the poorest 60% of households receive 30% of income', guides=[(60, 30, '60', '30')])
    T.num(LG, (1650, 'share of the rich from one point: a subtraction on both axes'), 'AQA 2023 P3 MCQ 27 (shape)', 'Figure 1 shows a Lorenz curve.\n\nWhat share of income do the richest 40% of households receive?', 70, [30, 40, 60], lambda v: num(v) + '%',
          'The curve passes through the point (60, 30), so the poorest 60% receive 30% of all income. The rest, 100 − 30 = 70%, goes to the other 40% of households. Reading 30% gives the share of the poorest 60%.', f)
    T.mc(LG, (1600, 'the extreme of complete inequality'), 'AQA 2018 P1 Q11 (MCQ shape)', 'In an imaginary country one household has all the income and the others have none. The Gini coefficient is close to', '1', ['0', '0.5', '−1'],
         'The Gini coefficient lies between 0, where all have the same, and 1, where one household has everything. It is sometimes written as a percentage, from 0 to 100. A higher number always means more inequality.')
    f = lorenz([(pw(1.7), 'L₂', 60, 32), (pw(3.2), 'L₁', 80, 34)], 'Two Lorenz curves: L2 lies closer to the line of equality than L1')
    T.mc(LG, (1630, '2023 P3 Q27 twin'), 'AQA 2023 P3 MCQ 27', 'Figure 1 shows the Lorenz curve of a country, which moves from L₁ to L₂.\n\nWhat has happened?', 'Income has become more equal and the Gini coefficient has fallen', ['Income has become more equal and the Gini coefficient has risen', 'Income has become less equal and the Gini coefficient has fallen', 'Income has become less equal and the Gini coefficient has risen'],
         'L₂ is closer to the line of equality, so each share of the poorest households receives more of the total. The area between the curve and the line is smaller, and so is the Gini coefficient. In 2023 some students read the coefficient backwards.', f)
    T.mc(LG, (1640, 'what a rise in the Gini does and does not say'), 'AQA 2023 P3 Q31 (MCQ shape)', 'The Gini coefficient of a country rises from 0.31 to 0.38 in ten years. What can be concluded?', 'Income is shared less equally than it was', ['Average income has fallen', 'Income is shared more equally than it was', 'More people cannot afford food', 'The rich pay less tax than they did'],
         'A higher coefficient means more inequality and nothing else. All groups may have become better off, with the rich gaining most, or the poor may have lost. Data on average income and poverty are needed as well.')
    g = pw(2.2)
    f = lorenz([(g, '', 0, 0)], 'Lorenz diagram: area A lies between the line of equality and the curve, area B lies under the curve', eq=False,
               areas=[(curve(g, 0, 100) + [(0, 0)], 'A', 55, 41, '#ddd'), (curve(g, 0, 100) + [(100, 0)], 'B', 76, 22, '#f2f2f2')])
    T.mc(LG, (1660, 'areas behind the coefficient, named and not worked out'), 'AQA 2018 P1 Q11 (MCQ shape)', 'Figure 1 shows a Lorenz curve and two areas, A and B.\n\nHow is the Gini coefficient defined?', 'A ÷ (A + B)', ['A ÷ B', 'B ÷ (A + B)', 'B ÷ A'],
         'It compares the area between the curve and the line of equality with the whole triangle under the line. If the curve lies on the line, A is zero and so is the coefficient. You need to know what the coefficient means, but you will not be asked to work one out.', f)
    X, Y = (lambda p: 0.6 * p + 40 * (p / 100) ** 8), pw(2)
    f = lorenz([(X, 'X', 90, 60), (Y, 'Y', 38, 6)], 'Lorenz curves of countries X and Y that cross: X is closer to the line of equality on the left and further from it on the right')
    T.mc(LG, (1780, 'crossing curves: each end has to be read separately, and no paper has shown it'), 'AQA 2023 P3 MCQ 27 (shape)', 'Figure 1 shows the Lorenz curves of two countries, X and Y.\n\nWhich statement is correct?', 'The poorest fifth of households have a larger share of income in X', ['Average income is higher in X than in Y', 'Income is shared more equally in X at every point', 'The richest tenth of households have a larger share of income in Y'],
         'On the left X is closer to the line of equality, so its poor have a larger share. On the right X is further away and rises steeply at the end, so its richest tenth also have a larger share. The middle groups do better in Y. One number such as the Gini coefficient would hide this.', f)
    T.mc(LG, (1590, 'curve before and after tax'), 'AQA 2018 P1 Q11 (MCQ shape)', 'A country has progressive taxes and pays benefits to the poor. Compared with the Lorenz curve for income before taxes and benefits, the curve for income after them is', 'closer to the line of equality', ['a straight line along the horizontal axis', 'above the line of equality', 'further from the line of equality', 'in exactly the same place'],
         'Taxes take a larger share from high incomes and benefits add to low ones, so the poorer groups receive more of the total. The curve can never be above the line, since the poorest cannot have more than an equal share.')
    T.mc(LG, (1670, 'relative measure: equal percentage rise'), 'AQA 2023 P3 Q31 (MCQ shape)', 'Every household\'s income rises by 10%. What happens to the Lorenz curve?', 'It does not move', ['It becomes a straight line', 'It moves away from the line of equality', 'It moves towards the line of equality'],
         'Each group has the same share of a larger total, so the curve and the Gini coefficient do not change. The gap in pounds between rich and poor does grow by 10%, and some people would call that more inequality.')
    T.mc(LG, (1720, 'relative measure: equal amount, the reverse of the last trap'), 'AQA 2023 P3 Q31 (MCQ shape)', 'Every household in a country receives an extra £2 000 a year. What happens to the Gini coefficient for income?', 'It falls, because the poor gain a larger percentage', ['It does not change, because all gain the same amount', 'It rises, because the rich save more of the money', 'It rises, because total income is higher'],
         'The gain is 20% for a household on £10 000 but only 2% for one on £100 000. So the share of the poor in total income rises and the curve moves towards the line of equality, although the gap in pounds has not changed.')
    T.num(LG, (1760, 'from cumulative shares to the average income of one group: three steps'), 'AQA 2023 P3 MCQ 27 (shape)', 'The table gives points on the Lorenz curve of a country.\n\n' + tab(['Households', '20%', '40%', '60%', '80%', '90%'], ['Income', '6%', '17%', '33%', '56%', '72%']) + '\n\nAverage household income is £30 000. What is the average income of the richest tenth?', 84000, [216000, 66000, 24000, 108000], lambda v: money(v, 0),
          'The poorest 90% receive 72%, so the richest 10% receive 28% of all income. That is 2.8 times an equal share: 2.8 × 30 000 = £84 000. The figures are cumulative, so 72% is not the share of the top group.')
    T.num(LG, (1920, 'share and mean combined at two dates: inequality rises while the poor gain, which one number hides'), 'AQA 2023 P3 Q31 (MCQ shape)', 'In 2015 the poorest 40% of households had 20% of all income, and average household income was £24 000. In 2025 they had 16%, and average income was £33 000. Both averages are in 2025 prices.\n\nBy how much did the average real income of the poorest 40% change?', 10, [-20, F(75, 2), F(35, 2), -4], lambda v: ('%s%%' % fmt(v, 1, True)).replace('.0%', '%'),
          'In 2015 the group had 20 ÷ 40 = 0.5 of an average income: £12 000. In 2025 it had 16 ÷ 40 = 0.4 of it: 0.4 × 33 000 = £13 200. The change is 1 200 ÷ 12 000 × 100 = +10%. Its share fell by a fifth, so inequality rose, but its real income rose too. Whether it is better off depends on what you think matters.')

    # =============================== POVERTY ===============================
    T.mc(PV, (1570, '2022 P3 Q16 twin: over 65% right'), 'AQA 2022 P3 MCQ 16', 'A household is in relative poverty if its income is', 'well below the income of a typical household', ['below the average wage', 'lower than it was the year before', 'too low to buy enough food to live', 'too low to pay income tax'],
         'Relative poverty compares a household with others in the same country at the same time. The usual line in the UK is 60% of median income. Not having enough for food and shelter is absolute poverty.')
    T.mc(PV, (1580, 'absolute poverty'), 'AQA 2022 P3 MCQ 16 (shape)', 'Which statement describes absolute poverty?', 'A family cannot afford enough food, water and shelter', ['A family earns less than its neighbours', 'A family has 55% of median income', 'A family owns no shares or property', 'A family pays a higher rate of tax than others'],
         'Absolute poverty is measured against basic human needs, so the standard does not rise when others become richer. It is possible to be in relative poverty in a rich country and still have enough to eat.')
    T.num(PV, (1630, 'poverty line from the median and not the mean'), 'AQA 2022 P3 MCQ 16 (shape)', 'In a country the mean household income is £38 000 and the median is £30 000. The poverty line is 60% of median income.\n\nBelow which income is a household in relative poverty?', 18000, [22800, 12000, 15200, 30000], lambda v: money(v, 0),
          '60% of the median: 0.6 × 30 000 = £18 000. The mean is pulled up by a few very high incomes, which is why the median is used. 40% of the median (£12 000) is the distance to the line, and not the line itself.')
    T.mc(PV, (1740, 'one measure falls and the other does not: the idea that generic answers miss'), 'AQA 2025 P3 MCQ 23 (shape)', 'The real income of every household in a country doubles. What happens to the number of households in poverty?', 'Absolute poverty falls and relative poverty does not change', ['Absolute poverty does not change and relative poverty falls', 'Both absolute and relative poverty fall', 'Neither absolute nor relative poverty changes'],
         'Everyone can buy more, so fewer fall below a fixed standard. But the median has doubled too, and with it the line that depends on the median. The same households are still below it. Growth alone cannot remove relative poverty.')
    T.mc(PV, (1660, '2025 P3 Q23 twin: dearer necessities'), 'AQA 2025 P3 MCQ 23', 'The prices of food and energy rise much faster than other prices. Why is this likely to hurt poor households more than rich ones?', 'They spend a larger share of their income on necessities', ['Their demand for food is more price elastic', 'They have larger savings in the bank', 'They pay higher prices for the same goods by law', 'They pay more income tax'],
         'A family that spends half its income on food and heating loses more, in percentage terms, than one that spends a tenth. The average rate of inflation hides this. Poor families also have few savings and little else to cut.')
    T.mc(PV, (1760, 'relative poverty falling in a recession: against first instinct'), 'AQA 2023 P1 Q06 (MCQ shape)', 'In a deep recession wages fall, but benefits do not change. The number of people in relative poverty falls. What is the best explanation?', 'The median fell, so the poverty line fell', ['Absolute poverty always falls in a recession', 'More people found well-paid work', 'The poor became better off than before', 'The rich became poor'],
         'Many workers lost income, and so the middle of the distribution fell. People on benefits kept the same income but are now nearer to the middle, and some have risen above the new line. Nobody poor is better off. This is a weakness of the measure.')
    T.mc(PV, (1600, 'in-work poverty: 2023 P1 Q08'), 'AQA 2023 P1 Q08 (MCQ shape)', 'Which one of the following is a likely cause of in-work poverty?', 'Few hours of work a week at a low wage', ['A low state pension', 'A long period without a job', 'Retiring at the age of 55', 'Unemployment benefits that end after six months'],
         'In-work poverty means that at least one person in the household has a job, but its income is still below the line. Short hours, low hourly pay, high rents and children to support can all cause it. In 2023 many answers wrote about poverty in general.')
    T.mc(PV, (1640, 'long-run effect on the economy'), 'Spec 4.1.7.2 (MCQ shape)', 'A large number of children in a country grow up in poverty. What is a likely effect on the economy in the long run?', 'Lower labour productivity', ['A fall in public spending on health', 'A higher rate of saving', 'A larger supply of skilled labour', 'Less need for government spending on benefits'],
         'Children who are hungry, ill or often moved from home to home tend to learn less at school. As adults they earn and produce less. The government collects less tax and spends more on health and benefits.')
    T.num(PV, (1680, 'income after housing costs against a line'), 'AQA 2023 P1 Q06 (MCQ shape)', 'A family has £400 a week and pays £150 of it in rent. The median income after housing costs is £500 a week, and the poverty line is 60% of this.\n\nHow far is the family below the poverty line?', 50, [150, 250, 100, 200], lambda v: '£%s a week' % num(v),
          'The line is 0.6 × 500 = £300. After rent the family has 400 − 150 = £250, which is £50 below it. Before rent it would be above the line. UK data are given before and after housing costs, and poverty is usually higher after them because rents take a large share of low incomes.')
    T.mc(PV, (1670, 'fixed line against a moving one'), 'Spec 4.1.7.2 (MCQ shape)', 'A government keeps its poverty line at 60% of the median income of 2010 and raises it only for inflation. What does this line show best?', 'Whether the poor can buy more than they could in 2010', ['How far the poor are behind the median today', 'How many people cannot buy enough food', 'Whether income has become more equal'],
         'The line stands for a fixed amount of goods, so fewer people below it means that low incomes have risen in real terms. It does not follow the present median, so it says little about the gap between the poor and the rest.')
    T.num(PV, (1920, 'benefit and a moving poverty line in one table: the median has to be found again'), 'AQA 2022 P3 MCQ 16 (shape)', 'The table shows the yearly incomes of nine households. The poverty line is 60% of the median.\n\n' + tab(['Household', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I'], ['Income (£000)', 8, 11, 14, 17, 25, 28, 34, 45, 90]) + '\n\nThe government gives £3 000 each to A, B, C and D. In the same year the income of each of the others rises by 20%. How many households are then in relative poverty?', 3, [2, 4, 1], lambda v: num(v),
          'The median household is E, whose income rises from £25 000 to £30 000. So the line rises from £15 000 to £18 000. A to D now have £11 000, £14 000, £17 000 and £20 000, and three of them are below it. With the old line the answer would be 2. The benefit raised the living standards of the poor but did not reduce relative poverty.')

    # =============================== REDISTRIBUTION ===============================
    T.mc(RD, (1570, 'progressive tax'), 'AQA 2022 P3 MCQ 17 (shape)', 'A tax is progressive if people with higher incomes pay', 'a larger percentage of their income', ['a smaller percentage of their income', 'the same amount as everyone else', 'the same percentage of their income', 'the tax before everyone else does'],
         'What matters is the share of income and not the amount in pounds. Even with a regressive tax the rich may pay more pounds. Progressive taxes make income after tax more equal than income before it.')
    T.mc(RD, (1650, '2022 P3 Q17 twin: 40% right with a harder table'), 'AQA 2022 P3 MCQ 17', 'The table shows the amount of tax paid at three levels of income under four different taxes.\n\n' + tab(['Income', 'Tax W', 'Tax X', 'Tax Y', 'Tax Z'], ['£10 000', '£500', '£800', '£1 000', '£0'], ['£20 000', '£2 000', '£1 400', '£2 000', '£1 000'], ['£50 000', '£8 000', '£2 500', '£5 000', '£9 000']) + '\n\nWhich tax is regressive?', 'Tax X', ['Tax W', 'Tax Y', 'Tax Z'],
         'With X people pay 8%, 7% and 5% of their income, so the share falls as income rises. The rich still pay more in pounds, which is the usual trap. W and Z are progressive, and Y is proportional at 10%.')
    T.mc(RD, (1600, 'policy for wealth'), 'AQA 2018 P1 Q12 (MCQ shape)', 'Which policy would reduce inequality of wealth most directly?', 'A higher tax on large inheritances', ['A higher minimum wage', 'A higher rate of VAT', 'A lower tax on profits from selling shares', 'More unemployment benefit'],
         'Inherited wealth passes from one generation to the next. A tax on it takes from the largest fortunes. Minimum wages and benefits work on income, and poor families rarely have enough left to build up wealth.')
    T.mc(RD, (1610, 'case for means testing'), 'AQA 2023 P1 Q08 (MCQ shape)', 'What is the main argument for paying a benefit only to people with low incomes?', 'It costs less to give the same help to the poor', ['Everyone who needs it always claims it', 'It is cheaper to run than a payment to all', 'It never affects the incentive to work', 'It treats rich and poor in the same way'],
         'Money does not go to people who can manage without it. But forms have to be filled in and incomes checked, some people do not claim, and the benefit is lost as earnings rise. A universal benefit avoids these problems at a much higher cost.')
    T.num(RD, (1760, 'marginal rate with tax and then a taper on what is left: the order matters'), 'AQA 2023 P1 Q08 (MCQ shape)', 'Maya earns another £100 a week. She pays 28% of it in income tax and National Insurance. Her benefit is then cut by 55p for each £1 of what is left.\n\nHow much better off is she?', F(324, 10), [17, 72, F(396, 10)], lambda v: money(v, 2) if v.denominator != 1 else money(v, 0),
          'After tax she has £72. The benefit falls by 0.55 × 72 = £39.60, so she keeps 72 − 39.60 = £32.40. Taking 28% and 55% both from £100 gives £17, which is wrong because the cut depends on pay after tax. She loses about 68p of each extra pound, which may discourage longer hours.')
    T.mc(RD, (1650, 'benefits in kind'), 'AQA Nov 2020 P1 Q12 (MCQ shape)', 'How do free schools and health care make living standards more equal?', 'They are worth more to a poor family as a share of its income', ['Only poor families may use them', 'They are paid for by the poor', 'They raise the cash income of poor families', 'They reduce the pre-tax incomes of the rich'],
         'Schooling that costs £8 000 a year is a third of a low income but a small part of a high one. All may use it, and richer people pay most of the tax. In UK data such benefits in kind narrow the gap considerably, although they do not appear in cash income.')
    T.mc(RD, (1690, 'limit of a minimum wage: Nov 2020 P3 report'), 'AQA Nov 2020 P3 Q33 (MCQ shape)', 'Why may a higher minimum wage do little for many of the poorest households?', 'Nobody in the household has a job', ['It is paid only to people over 65', 'It raises the wages of high earners most', 'Their wages are already far above it', 'They would have to pay it to others'],
         'Pensioners, carers and people who are ill or unemployed gain nothing from higher wages. Some low-paid workers also live with someone who earns well. Benefits can be aimed at household income, and a wage cannot.')
    T.mc(RD, (1640, 'unintended consequence of high tax rates'), 'AQA Nov 2020 P1 Q12 (MCQ shape)', 'A government raises the top rate of income tax from 45% to 60%, and collects less money than before. What is the most likely explanation?', 'Some high earners worked less, left or avoided the tax', ['High earners pay a smaller share of tax by law', 'Income tax is a regressive tax', 'Low earners refused to pay their tax', 'The tax was not paid by anybody'],
         'If the tax base shrinks enough, a higher rate brings in less, as the Laffer curve suggests. Whether this happens depends on the rate at the start and on how easy it is to move or to change the form of income. At lower rates a rise usually brings in more.')
    T.mc(RD, (1610, 'moral and political views'), 'Spec 4.1.7.3 (MCQ shape)', 'Which statement is a moral argument against redistribution, and not an economic one?', 'People have a right to keep what they have earned', ['Benefits may reduce the number of hours worked', 'High taxes may lead skilled workers to emigrate', 'It costs money to run a benefit system', 'Lower profits may reduce investment'],
         'The right to keep one\'s earnings is a value judgement, and data cannot show it to be true or false. The others are claims about effects, which can be tested. Good answers separate the two and then use both.')
    T.mc(RD, (1710, 'horizontal equity between taxes and benefits; equity applied to a policy'), 'Spec 4.1.7.3 (MCQ shape)', 'Two families have the same income and the same needs. One receives a benefit and the other does not, because it lives in a different town. Why do economists criticise this?', 'People in the same position are not treated in the same way', ['The benefit goes to people who are too rich', 'The benefit is means-tested', 'The first family will pay less income tax', 'The two families have different needs'],
         'This is a question of equity. Most people think that it is fair to treat those in the same position alike, and also to give more to those who need more. Here only the first idea is broken, since needs and income are the same.')
    T.num(RD, (1910, 'who gains from a flat tax paid back equally: the answer is the mean, and the median is the trap'), 'AQA Nov 2020 P1 Q12 (MCQ shape)', 'A country has five equal groups of households with these average incomes.\n\n' + tab(['Group', '1', '2', '3', '4', '5'], ['Income (£000)', 10, 20, 30, 50, 90]) + '\n\nThe government taxes all income at 25% and pays the money back in equal amounts to every household. At which income does a household neither gain nor lose?', 40000, [30000, 10000, 25000, 50000], lambda v: money(v, 0),
          'Average income is 200 ÷ 5 = £40 thousand, so the average tax, and the payment to each household, is £10 000. A household pays exactly £10 000 in tax if its income is £40 000. Groups 1 to 3 gain, although group 3 is in the middle. A tax at one rate for all can redistribute if the money is shared equally.')

    # =============================== EXTRACT A PAIRS ===============================
    f = chart('Median wealth of households in Great Britain by group, April 2020 to March 2022 (£000)', ['Aged 16–24', 'Renters', 'All', 'Has mortgage', 'Aged 65–74', 'Owns outright'], [('Median wealth', [F(x, 10) for x in (152, 408, 2937, 4047, 5025, 6474)])], '£000', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(6)], source='Source: Office for National Statistics, Wealth and Assets Survey')
    T.pair(DI, (1710, '01 a ratio of two averages that have to be built from shares; 02 compares two distributions and ages'), 'AQA 2018 P1 Q12 (data shape)', 'Two ladders',
           [table('Table 1: Who owns the wealth of Great Britain (Gini coefficient for wealth 0.59, for income 0.36)', ['Group', 'Share of households (%)', 'Share of wealth (%)'], [['Richest 1%', 1, 10], ['Poorest half', 50, 10]], source='Source: Office for National Statistics, April 2020 to March 2022')], f,
           'Using the data in Extract A (Table 1), calculate how many times greater the average wealth of a household in the richest 1% is than that of a household in the poorest half.',
           calc2('50 times', '(10 ÷ 1) ÷ (10 ÷ 50) = 10 ÷ 0.2 = 50. OR the two groups own the same total, but one has 50 times as many households', 'share of wealth ÷ share of households right for one group (10 or 0.2)'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that wealth is distributed more unequally than income and that young people may find it hard to build up wealth.',
           ['Income is a flow and wealth is a stock of assets less debts',
            'Table 1: the Gini coefficient is 0.59 for wealth and 0.36 for income, so the Lorenz curve for wealth lies further from the line of equality',
            'The richest 1% own as much as the poorest half together (10% each)',
            'Figure 1: the median is £15,200 for households aged 16 to 24 and £502,500 for those aged 65 to 74, about 33 times as much',
            'Most wealth goes with owning a home: £647,400 for those who own outright and £40,800 for those who rent. People who start by renting pay for a home without coming to own it',
            'Good answers note that older people have had longer to save, so part of the gap is due to age and not to the chances of each generation'],
           'Real data, checked 24 Dec 2026: ONS, Household total wealth in Great Britain, April 2020 to March 2022 (the latest that has been published).')
    f = chart('Gini coefficient for income in Ireland before and after social transfers, 2012 to 2019 (%)', list(range(2012, 2020)), [('Before', [F(x, 10) for x in (461, 465, 455, 427, 417, 416, 393, 389)]), ('After', [F(x, 10) for x in (304, 307, 310, 297, 296, 306, 289, 283)])], 'Gini coefficient (%)', ymin=0, fmt_=lambda v: '%.1f' % v, source='Source: Eurostat. Social transfers are cash benefits other than pensions')
    T.pair(LG, (1710, '01 % change in a coefficient that is given; 02 reads before and after in two countries, where some read the Gini backwards (2023 P3)'), 'AQA 2023 P3 Q31 (data shape)', 'Before and after',
           [table('Table 1: Gini coefficient for income in the UK at each stage, year to March 2025 (%)', ['Stage', 'What is included', 'Gini (%)'], [['Original', 'Wages, profits, private pensions', '47.1'], ['Gross', '+ cash benefits', '36.9'], ['Disposable', '− direct taxes', '32.7']], source='Source: Office for National Statistics')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the Gini coefficient of Ireland in 2019 that results from social transfers. Give your answer to one decimal place.',
           calc2(chg(389, 283), '(28.3 − 38.9) ÷ 38.9 × 100 = %s%%' % fmt(pct(F(389), F(283)), 2, True), 'the right method with a slip in rounding or no minus sign; −10.6 percentage points scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that governments can have a large effect on the distribution of income.',
           ['A lower Gini coefficient means that income is shared more equally',
            'Figure 1: in Ireland it is lower after transfers in every year: 46.1% against 30.4% in 2012 and 38.9% against 28.3% in 2019',
            'Table 1: in the UK cash benefits take it from 47.1% to 36.9%, and direct taxes from 36.9% to 32.7%',
            'So benefits narrow the gap by more than direct taxes do in the UK',
            'The effect depends on need as well as on policy: the gap between the two lines was widest around 2013, when many people in Ireland were out of work and received benefits',
            'Good answers note that inequality before transfers also fell in Ireland, from 46.1% to 38.9%, so jobs and pay matter too. The two countries should not be compared directly, since pensions are treated differently'],
           'Real data, checked 24 Dec 2026: Eurostat, EU statistics on income and living conditions, as published by the Oireachtas in October 2022; ONS, Effects of taxes and benefits, financial year ending 2025.')
    f = chart('Children in poverty in the UK by two measures (% of all children, after housing costs)', ['2007–08', '2013–14', '2019–20'], [('Absolute', [F(x) for x in (31, 28, 25)]), ('Relative', [F(x) for x in (31, 27, 31)])], '% of children', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(3)] + [(1, i) for i in range(3)], source='Source: Institute for Fiscal Studies')
    T.pair(PV, (1730, '01 the poverty line has to be built from the median first; 02 both measures must be defined, the fault that the 2023 P1 Q6 report names'), 'AQA 2023 P1 Q05–Q06', 'Better off and further behind',
           [table('Table 1: All people in the UK (before housing costs, 2024–25 prices)', ['Year', 'Median income (£ a week)', 'Relative poverty (%)'], [['2023–24', 688, 15], ['2024–25', 719, 16]], source='Source: Department for Work and Pensions')], f,
           'The line for relative poverty is 60% of median income. Using the data in Extract A (Table 1), calculate the change in the poverty line between 2023–24 and 2024–25, in £ a week. Give your answer to the nearest penny.',
           calc2('+£18.60 a week', '0.6 × 719 − 0.6 × 688 = 431.40 − 412.80 = £18.60', 'one of the two lines right, or £31 (the change in the median); a slip in rounding or no unit'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that poverty may fall by one measure and rise by another.',
           ['Absolute poverty is measured against a line that is fixed in real terms; relative poverty against 60% of the present median',
            'Figure 1: between 2013–14 and 2019–20 absolute child poverty fell from 28% to 25%, while relative child poverty rose from 27% to 31%',
            'So some poor families had more to spend than before, but they fell further behind the typical household',
            'Table 1 shows how: median income rose by £31 a week in one year (4.5%), so the relative line rose too, and relative poverty went from 15% to 16%',
            'If the incomes of the poorest rise more slowly than the median, relative poverty rises although nobody need be worse off',
            'Good answers define both measures. They may note that relative poverty can also fall in a recession, when the median falls'],
           'Real data, checked 24 Dec 2026: IFS, Living standards, poverty and inequality in the UK 2022; DWP, Households below average income 2024–25 (the 2023–24 median is the published figure for 2024–25 less the published rise of £31).')
    f = chart('Average income of households in the UK before and after all taxes and benefits, year to March 2025 (£000)', ['Poorest fifth', 'Richest fifth'], [('Before', [F(105, 10), F(1218, 10)]), ('After', [F(27), F(90)])], '£000 a year', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 0), (0, 1), (1, 0), (1, 1)], source='Source: Office for National Statistics')
    T.pair(RD, (1900, '01 a change in a ratio, built from four values; 02 must hold a regressive part and a progressive whole together'), 'AQA 2022 P1 Q14 (data shape)', 'Give and take',
           [table('Table 1: Change in the Gini coefficient for income in the UK at each step, year to March 2025 (percentage points)', ['Step', 'Change', 'Gini after this step (%)'], [['No step yet', '–', '47.1'], ['Cash benefits', '−10.2', '36.9'], ['Direct taxes', '−4.2', '32.7'], ['Indirect tax', '+3.3', '36.0'], ['Free services', '−9.1', '26.9']], source='Source: Office for National Statistics. Free services are mainly schools and the NHS')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the ratio of the income of the richest fifth to that of the poorest fifth that results from taxes and benefits. Give your answer to one decimal place.',
           calc2(fmt(safe(((F(90) / 27) / (F(1218) / 105) - 1) * 100, 1), 1, True) + '%', '121.8 ÷ 10.5 = 11.6 before; 90.0 ÷ 27.0 = 3.33 after; (3.333 − 11.6) ÷ 11.6 × 100 = %s%%' % fmt(((F(90) / 27) / (F(1218) / 105) - 1) * 100, 2), 'both ratios right (11.6 and 3.33), or the right method with one slip'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the system reduces inequality although some taxes are regressive.',
           ['A tax is regressive if it takes a larger share of a low income than of a high one, and progressive if the reverse is true',
            'Table 1: indirect taxes raise the Gini coefficient by 3.3 points, from 32.7% to 36.0%. They make incomes less equal, so they are regressive',
            'Every other step lowers it, above all cash benefits (−10.2) and free services such as schools and the NHS (−9.1)',
            'Together the Gini falls from 47.1% to 26.9%',
            'Figure 1: the richest fifth go from £121,800 to £90,000 and the poorest from £10,500 to £27,000',
            'Good answers look at the whole system: it is spending more than taxes that narrows the gap here'],
           'Real data, checked 24 Dec 2026: ONS, Effects of taxes and benefits on UK household income, financial year ending 2025.')

    # =============================== NINE-MARKERS ===============================
    T.nine(DI, (1730, 'two labour markets in one answer; the 2022 P1 Q13 report found demand and supply factors confused'), 'AQA 2022 P1 Q13 (9-mark shape)', 'Who gains from artificial intelligence?',
           """The Swedish payment company Klarna said in 2024 that a computer program did the work of 700 people who had answered customers' questions. A year later it began to hire people again, because customers sometimes wanted to speak to a human being. Workers who can build or use such programs are in great demand. A study of job advertisements in many countries found in 2025 that jobs which asked for skills in artificial intelligence paid 56% more than similar jobs which did not. A year earlier the difference had been 25%. Universities have opened new courses, but it takes years to train an expert.""",
           'paid 56% more than similar jobs which did not', 'With the help of a diagram, explain how new technology may make the distribution of income more unequal.',
           'two labour markets: demand for skilled labour shifts right with inelastic supply, so the wage rises a lot; demand for routine office workers shifts left, so their wage and employment fall',
           ['The demand for labour depends on its marginal revenue product (derived demand)',
            'Technology raises the MRP of workers with the right skills: their demand curve shifts right ([[are in great demand]])',
            'Supply is inelastic because training takes years ([[it takes years to train an expert]]), so most of the effect is on the wage',
            'It replaces other workers: demand for them shifts left ([[did the work of 700 people]]) and their wage falls or stays low',
            'The gap widens (25% to 56% in a year), so the distribution of pre-tax income becomes more unequal',
            'Owners of the technology earn more profit, which goes mainly to households with wealth',
            'In the long run more people learn the skills, supply shifts right and the gap may narrow; some work comes back ([[began to hire people again]])',
            'Good answers show both markets, or one market with a clear link to the other, and keep demand and supply factors apart'],
           real='Checked 24 Dec 2026: Klarna is from Fortune, May 2025; the pay difference (56% in 2024, 25% in 2023) is from the PwC Global AI Jobs Barometer, June 2025.',
           facts='Klarna and PwC, 2024 and 2025')
    T.nine(LG, (1700, 'Lorenz diagram: 2018 P1 Q11 as a nine-marker'), 'AQA 2018 P1 Q11 (9-mark shape)', 'Brazil becomes less unequal',
           """Brazil has long been one of the most unequal countries in the world. In 2021 its Gini coefficient was 0.543. By 2025 it was 0.511. The richest tenth of the people still had 40% of all income, and the poorest tenth little more than 1%. Since 2023 the government has paid poor families more through Bolsa Família, a benefit for those who send their children to school. The minimum wage and employment have risen as well. From January 2026 people with low and middle incomes pay no income tax, and those with very high incomes pay more. Critics point to the government's rising debt, and note that the coefficient went up a little in 2025.""",
           'By 2025 it was 0.511', 'With the help of a diagram, explain how these changes would affect the Lorenz curve and the Gini coefficient.',
           'Lorenz diagram: line of equality, a curve for 2021 and one for 2025 that lies closer to the line; both axes labelled as cumulative percentages; the point (90, 60) lies on the curve of 2025',
           ['Axes: cumulative share of people, from the poorest, and cumulative share of income',
            'Line of equality: each share of people has the same share of income',
            'If the richest tenth have 40% ([[had 40% of all income]]), the other 90% have 60%: a point on the curve',
            'The benefit raises low incomes ([[paid poor families more]]), and the tax lowers high incomes after tax ([[those with very high incomes pay more]])',
            'So the curve for income after taxes and benefits moves towards the line of equality',
            'Gini = area between the line and the curve ÷ the whole triangle: the area is smaller, so the coefficient falls towards 0: here from 0.543 to 0.511',
            'More jobs and a higher minimum wage act before tax, so income from work becomes more equal as well',
            'It says nothing about average income, which could have risen or fallen',
            'Good answers label both axes fully and say that a lower coefficient means less inequality'],
           real='Checked 24 Dec 2026: Gini coefficients and income shares are from IBGE. It estimates that without social benefits the coefficient for 2025 would have been 7% higher.',
           facts='the Brazilian statistical office IBGE, December 2026')
    T.nine(PV, (1770, 'supply shock, inelastic demand and shares of spending have to be joined into a poverty argument'), 'AQA 2025 P3 MCQ 23 (9-mark shape)', 'Food prices in Nigeria',
           """In 2023 Nigeria ended its subsidy on petrol and let the value of its currency fall. Imported wheat and the transport of food became much more expensive. In the north farmers were also driven from their fields by violence. During 2024 food cost about 40% more than a year before. A typical family in Nigeria spends more than half of its income on food. In the UK the average is about 11%. Many Nigerian families gave up meat and eggs, but they still had to buy rice and bread. The government says that the reforms were necessary and has paid small sums of money to the poorest.""",
           'spends more than half of its income on food', 'With the help of a diagram, explain why a rise in the price of food may increase poverty.',
           'market for food: supply shifts left with inelastic demand, so the price rises a lot and quantity falls a little; spending on food (P × Q) rises',
           ['Higher costs and lost harvests shift supply left ([[transport of food became much more expensive]]), so the price rises (diagram)',
            'Demand for basic food is price inelastic ([[they still had to buy rice and bread]]), so quantity falls only a little and total spending rises',
            'Poor families spend a much larger share of income on food (over 50% against 11%), so their real income falls by more',
            'Example: if food prices rise by 40%, a family that spends 50% on food needs 20% more income to buy the same, and one that spends 11% needs about 4%',
            'Less is left for other needs ([[gave up meat and eggs]]): more people fall below an absolute standard',
            'If benefits and wages rise by less than prices, the poor fall behind',
            'Measured relative poverty may not show this, since it uses money incomes and one price index for all',
            'Some gain: farmers who sell food may be poor themselves',
            'Good answers link the diagram to real income and not only to the price'],
           real='Checked 24 Dec 2026: food prices in June 2024 were 40.87% higher than a year before (National Bureau of Statistics of Nigeria, reported by allAfrica); more than half of spending goes on food (US Department of Agriculture and Picodi, reported by BusinessDay). The UK share, the violence in the north and the meals that families gave up are from general knowledge.',
           facts='the National Bureau of Statistics of Nigeria')

    # =============================== ESSAYS ===============================
    T.essay(DI, (1910, '15 on wealth and not income, a gap in past papers; the 25 takes up 2018 P1 Q12 from the other side'), 'AQA 2018 P1 Q11–Q12 (shape)', ('09', '10'),
            'In Great Britain the wealthiest 1% of households own about a tenth of all household wealth, as much as the less wealthy half of the country put together. Half of all households had less than £293 700, including their pensions. Property makes up 40% of the total and private pensions 35%.',
            'Explain why wealth is usually distributed more unequally than income.',
            ['Definitions: wealth is a stock of assets less debts; income is a flow',
             'Lorenz curves: the one for wealth lies further from the line of equality (diagram)',
             'Saving: high earners save a larger share of their income',
             'Returns: assets earn rent, interest and dividends, which can be saved again: growth on growth',
             'Large fortunes may earn higher returns, as their owners can take risks and pay for advice',
             'Inheritance and gifts pass wealth from one generation to the next',
             'House prices: owners gain, tenants do not; region matters',
             'Age: people save during their working lives, so older households own more even if lifetime incomes are equal',
             'Taxes and benefits reduce income inequality, while wealth is taxed lightly in many countries',
             'Some households have more debts than assets, which cannot happen in the same way with income',
             'Good answers explain two or three causes in depth and link income to wealth'],
            'Assess the view that a more equal distribution of wealth would benefit the UK economy.',
            ['Meaning of benefit: growth, efficiency, stability, equity',
                  'For: more people could pay for training or start a firm; banks lend to those who have assets',
                  'More equal chances for children; more social mobility and better use of talent',
                  'People with little wealth spend most of a gain, so AD may be higher; savings make them less exposed to shocks',
                  'Less power for a few over politics and markets',
                  'Unequal wealth causes unequal income, through rent, interest and dividends',
                  'Against: the hope of building up wealth is an incentive to work, save and take risks',
                  'Saving by the rich pays for investment; they may move money abroad',
                  'It depends on how it is done; government failure: a wealth tax is costly to run, as assets must be valued and some owners have little cash; inheritance tax is easier but often avoided',
                  'Making it easier to build up wealth (homes, pensions, education) raises the bottom without taking from the top',
                  'Much inequality of wealth is due to age, so complete equality would be neither possible nor fair',
                  'Equity is a value judgement: wealth that was earned and wealth that was inherited may be seen differently',
                  'Evaluation: a somewhat more equal distribution, reached through wider ownership and taxes on inheritance, is likely to help; the gain falls and the cost rises the further it goes',
                  'Examples: the Right to Buy, which since 1980 has let almost two million council tenants in England buy their homes, often at half price; workplace pensions, which most employees have had since 2012; the Child Trust Fund for children born from 2002 to 2010; Norway and its wealth tax',
                  'An overall assessment of whether the economy would benefit'],
            'Checked 23 Dec 2026: ONS, Household total wealth in Great Britain, April 2020 to March 2022 (latest). The ONS suspended the survey\'s accreditation in June 2025 because of concerns about the quality of the data.')
    T.essay(PV, (1870, '15 on the two kinds of poverty; the 25 needs growth set against redistribution, and generic poverty answers were the fault in 2023'), 'AQA 2023 P1 Q08 (essay shape)', ('11', '12'),
            'In the year to March 2025 one person in five in the UK, and 27% of children, lived in a household with less than 60% of median income after housing costs. In the same year median income rose by 5% in real terms. In April 2026 the government removed the rule that had limited some benefits to the first two children in a family.',
            'Explain why absolute poverty may fall while relative poverty rises.',
            ['Absolute poverty: not enough for basic needs, or below a line fixed in real terms',
             'Relative poverty: income below a share of the present median, 60% in the UK',
             'Economic growth raises most incomes in real terms, so fewer are below a fixed line',
             'If middle incomes grow faster than low ones, the relative line rises faster than low incomes',
             'Numerical example with a median and one low income',
             'Causes of slower growth at the bottom: falling demand for unskilled labour; benefits tied to prices and not to wages; few hours of work',
             'Lorenz curve moves out while average income rises (diagram)',
             'The reverse in a recession: the median falls, relative poverty may fall and absolute poverty rise',
             'Housing costs: may rise faster for the poor',
             'Good answers define both and use a simple example'],
            'Evaluate the view that economic growth is the best way to reduce poverty in the UK.',
            ['Meaning of poverty: relative or absolute; the answer depends on it',
                  'For: growth creates jobs and raises wages, mainly by higher demand for labour (diagram)',
                  'It brings tax revenue that can pay for benefits and services without higher tax rates',
                  'In the long run it has done more for living standards than redistribution; countries that became rich did so by growing',
                  'Against: relative poverty does not fall if all incomes grow at the same rate',
                  'The gains may go to skilled workers, owners of assets or a few regions',
                  'Many poor households cannot work: age, illness, care; and many already work',
                  'Government failure: growth is slow in the UK and cannot be ordered by a government',
                  'Alternatives: cash benefits act at once and can be aimed at families, e.g. the end of the two-child limit in April 2026; but they cost money and may weaken incentives',
                  'Minimum wage; childcare; training; cheaper housing: some raise growth as well',
                  'The two depend on each other: growth pays for benefits, and healthy, well-taught children raise future growth',
                  'Evaluation: growth is necessary for lasting falls in absolute poverty but not sufficient for relative poverty; the kind of growth and the way that it is shared matter most',
                  'Examples: China, where growth since 1980 has lifted hundreds of millions of people out of absolute poverty; the UK in the 1980s, when incomes grew and relative poverty rose sharply; the end of the two-child limit (April 2026); the Scottish Child Payment since 2021',
                  'An overall assessment of whether growth is the best way'],
            'Checked 23 Dec 2026: DWP, Households below average income, year to March 2025 (published March 2026): 20% of individuals and 27% of children in relative low income after housing costs; median income up 5% in real terms. The two-child limit in Universal Credit ended in April 2026.')
    T.essay(RD, (1890, '15 on equality and equity, never set; the 25 is Nov 2020 P1 Q12, where answers were one-sided and ignored the costs of intervention'), 'AQA Nov 2020 P1 Q12 (shape)', ('13', '14'),
            'In the year to March 2025 the richest fifth of UK households had an average income of £121 800 before taxes and benefits, about 12 times that of the poorest fifth. After all taxes and benefits, including the value of schools and the NHS, the gap was about three to one. Some people think that this is still far too much. Others point out that the richest already pay a large part of all tax.',
            'Explain the difference between equality and equity in the distribution of income.',
            ['Equality: how evenly income is shared; can be measured (Lorenz curve, Gini) and is a positive idea',
             'Equity: whether the distribution is fair; a normative idea that needs a value judgement',
             'An equal distribution may be seen as unfair, e.g. the same pay for long and for short hours',
             'An unequal one may be seen as fair if it reflects effort, skill or risk',
             'Or as unfair if it comes from discrimination, inheritance or market power',
             'Different needs: a disabled person may need a higher income for the same standard of living',
             'Same treatment for people in the same position; different treatment for different positions',
             'Example: a flat charge is equal but takes a larger share from the poor',
             'Equality of opportunity against equality of outcome',
             'Good answers define both, use examples and explain why economists can measure one but not the other'],
            'Assess the view that the UK government should do more to redistribute income from rich to poor.',
            ['Starting point: taxes and benefits already cut the gap from about 12 to 1 to about 3 to 1',
                  'For: £1 is worth more to a poor family than to a rich one (diminishing marginal utility), so total welfare may rise',
                  'Less poverty means better health, education and productivity; less spending later',
                  'Pre-tax inequality is partly due to market failure: monopsony, discrimination, unequal schooling',
                  'Poor households spend more of extra income, so AD may rise',
                  'Against: higher taxes weaken incentives to work, save and invest; high earners may leave or avoid tax (Laffer curve)',
                  'Means-tested benefits create high marginal rates: a poverty trap',
                  'Opportunity cost and administration; government failure: money may not reach those in need',
                  'Moral views: a right to keep earnings, against a duty to help',
                  'How matters: more income tax at the top, taxes on wealth or land, higher benefits, services in kind: effects on incentives differ',
                  'Alternative: reduce pre-tax gaps through education, minimum wages and competition; slower but with less loss of incentive',
                  'Size of the effects is uncertain: evidence on how far people change their hours is mixed',
                  'Evaluation: there is a strong case for more help for children, where the return is high, and a weaker one for much higher rates at the top; the answer depends on values as well as on evidence, and this should be said',
                  'Examples: the end of the two-child limit (April 2026); the energy support of 2022 and 2023, much of which went to households that did not need it; Denmark, with high taxes and low inequality; Norway, where some of the rich left after a tax rise in 2022',
                  'An overall assessment of whether the government should do more'],
            'Checked 23 Dec 2026: ONS, Effects of taxes and benefits on UK household income, year ending March 2025: £121 800 and £10 500 before taxes and benefits; £90 000 and £27 000 after them, including benefits in kind.')

    # =============================== CONTEXTS ===============================
    f1 = chart('Median house price and median full-time earnings in England (index, 2002 = 100)', [2002, 2007, 2012, 2017, 2021, 2025], [('House prices', [F(x) for x in (100, 165, 171, 217, 269, 283)]), ('Earnings', [F(x) for x in (100, 118, 129, 140, 152, 189)])], 'Index (2002 = 100)', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 2), (0, 5), (1, 5)], half=True, source='calculated from ONS data')
    f2 = chart('Median household wealth in Great Britain by type of home, April 2020 to March 2022 (£ thousand)', ['Owned outright', 'With a mortgage', 'Rented'], [('Wealth', [F(6474, 10), F(4047, 10), F(408, 10)])], '£ thousand', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v if v % 1 else '%d' % v, fig=2, show=[(0, 0), (0, 1), (0, 2)], half=True, source='ONS')
    T.context(DI, (1920, '02 has to link two figures; 04 asks for the best policy on wealth, where answers slide back to income (2018 P1 Q12)'), 'AQA 2023 P1 Q05–Q08 (context shape)', 'Homes and wealth in Britain', [f1, f2],
              ('Owners and renters', ["In 2002 a typical home in England cost about five times the yearly pay of a typical full-time worker. In 2021 it cost nine times as much, and in 2025 between seven and eight. In London the figure is above ten. People who bought a home twenty years ago have become wealthier each year without doing anything for it. For those who rent, the deposit has grown faster than their savings.",
                                     "England builds fewer homes than it needs. The government has promised one and a half million in five years, but far fewer were finished in the first two. Land with permission to build is scarce, there are not enough bricklayers, and new homes are often opposed by people who already live nearby. Interest rates close to zero added to demand until 2021. Since then dearer mortgages have slowed the rise in prices.",
                                     "Family matters more and more. About half of first-time buyers have help from their parents, often tens of thousands of pounds. Two nurses on the same pay may therefore end up with very different wealth: one was given a deposit and owns a flat, the other pays rent to somebody else. Later the first can help children of her own, while the second may still be paying rent when she retires."]),
              ('Taxing what people own', ["Some economists and trade unions want a yearly tax of 1% or 2% on the largest fortunes, for example on wealth above £10 million. It would affect only about 30,000 people. They say that work is taxed more heavily than wealth, and that much of the wealth of the last twenty years came from rising prices and not from effort. The money could pay for homes or for schools.",
                                         "Others point to experience. In 1990 twelve rich countries had such a tax. Most have given it up, among them Germany and Sweden, because it was costly to run, brought in little and drove some rich people away. Norway, Spain and Switzerland have kept it. Somebody has to put a price on every painting, farm and family firm. An older person in a large house may own a great deal and have little money to pay with.",
                                         "There are other ways. Inheritance tax takes 40% of what is left above a limit, but only about one estate in twenty pays it, and there are many exceptions. Council tax in England still depends on what homes were worth in 1991. Or the government could make it easier to build. More homes would hold down prices and rents, although owners might not thank a minister for that."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the median house price in England between 2012 and 2025. Give your answer to one decimal place.',
              calc2(chg(171, 283), '(283 − 171) ÷ 171 × 100 = %s%%' % fmt(pct(F(171), F(283)), 2, True), 'the right method with a slip in rounding, or no % sign; 112 or 112% (index points) scores 0'),
              'Explain how the data in Extract A show that rising house prices may have made the distribution of wealth in Britain more unequal.',
              ['Wealth is the value of what people own less what they owe; a home is the largest asset of many households',
               'Figure 1: house prices rose by 183% between 2002 and 2025 but earnings by only 89%',
               'So those who already owned a home gained, and it became harder to buy one from earnings',
               'Figure 2: the typical household that owns its home outright had £647 400, about sixteen times as much as one that rents (£40 800)',
               'So a rise in house prices adds to the wealth of those who have more already and nothing to that of tenants',
               'Good answers link the two figures and note a limit: owners are older on average and have had longer to save, and Figure 2 is for one period only, so it shows no change over time'],
              ('B', 'England builds fewer homes than it needs', 'With the help of a diagram, explain how a rise in the demand for housing may increase inequality of wealth.'),
              ['Diagram: inelastic supply of housing; demand shifts right; the price rises a lot and quantity a little',
               'Reasons for higher demand: low interest rates ([[B:Interest rates close to zero]]), more households, higher incomes',
               'Supply is inelastic because land with permission is scarce and neighbours object ([[B:opposed by people who already live nearby]])',
               'Owners gain wealth without working ([[B:without doing anything for it]])',
               'Tenants pay higher rents, so they save less, and the deposit moves away from them ([[B:the deposit has grown faster than their savings]])',
               'So two people with the same income end up with very different wealth',
               'It is passed on: parents who own can help their children ([[B:have help from their parents]])',
               'Good answers link inelastic supply to the size of the rise in price and then to those who own and those who do not'],
              ('C', 'There are other ways', 'Using the data in the extracts and your knowledge of economics, evaluate the view that a tax on wealth is the best way to reduce inequality in the UK.'),
              ['Context: house prices rose twice as much as earnings; owners have sixteen times the wealth of tenants (Extract A)',
               'For a wealth tax: acts directly on the largest fortunes; touches few people ([[C:only about 30,000 people]])',
               'The money can pay for homes and schools: more equal opportunity, more mobility',
               'Much wealth is unearned: luck with parents or with house prices ([[C:not from effort]]), so a tax may be seen as fair',
               'Lorenz diagram: the curve for wealth moves towards the line of equality',
               'Against: costly to value assets each year ([[C:every painting, farm and family firm]])',
               'The rich may move or hide their wealth, so revenue may be small ([[C:drove some rich people away]])',
               'Some are rich in assets and poor in income ([[C:little money to pay with]])',
               'Less incentive to save and to build up a firm',
               'Inheritance tax: harder to escape by moving and aims at chances, but gifts before death and exceptions weaken it ([[C:only about one estate in twenty]])',
               'Reform of council tax: homes cannot move, and values from 1991 are out of date',
               'More homes: supply shifts right, prices and rents rise more slowly: deals with the cause of the gap between owners and tenants; opposed by owners and slow',
               'Income inequality needs other policies: benefits, education, wages',
               'Government failure: most countries that tried the tax have given it up',
               'Examples: Norway, where a number of rich people left for Switzerland after the tax rose in 2022; France, which replaced its wealth tax with one on property in 2018; Sweden (ended 2007); the end of the two-child limit in the UK (2026)',
               'Evaluation: with supply so inelastic, more homes together with a stricter inheritance tax or council tax are likely to do more, and with fewer side effects, than a yearly tax that people can leave',
               'An overall assessment of whether a wealth tax is the best way'],
              'Checked 24 Dec 2026: house prices and earnings are from the ONS (house price to residence-based earnings, 2025 edition), wealth by type of home from ONS, April 2020 to March 2022; the ONS suspended the accreditation of the wealth survey in June 2025. The number of countries with a wealth tax is from an OECD report of 2018. Tax Policy Associates estimated in July 2025 that about 32,000 people have wealth above £10 million. Other figures are from general knowledge, rounded.',
              facts='ONS and OECD')

    f1 = chart('Children in relative poverty in the UK by type of family, average of 2022/23 to 2024/25 (% of children in each group)', ['Lone parent', 'Couple', '3+ children', '1–2 children'], [('In poverty', [F(410, 10), F(239, 10), F(417, 10), F(212, 10)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(4)], half=True, source='DWP, after housing costs')
    f2 = chart('What happens to an extra £100 earned by a parent on Universal Credit (£)', ['Tax and NI', 'Lost benefit', 'Kept'], [('Pay below the tax threshold', [F(0), F(55), F(45)]), ('Pay above the tax threshold', [F(28), F(396, 10), F(324, 10)])], '£', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v if v % 1 else '%d' % v, fig=2, show=[(0, 1), (0, 2), (1, 0), (1, 1), (1, 2)], half=True, source='calculated from the rules for 2026/27')
    T.context(RD, (1880, '03 puts the poverty trap on a labour supply diagram; 04 keeps to children and compares cash with services, where 2023 P1 Q08 answers became generic'), 'AQA 2023 P1 Q05–Q08', 'Children in poverty in the UK', [f1, f2],
              ('Working and still poor', ["About four million children in the UK live in poverty. Work does not always protect them: 72% of these children have at least one parent with a job. Many of their parents work part-time for low pay, and rents have risen. More than six million households with low incomes receive Universal Credit, which tops up low pay and is cut as earnings rise.",
                                         "A parent can earn a few hundred pounds a month before anything is lost. After that, each extra pound of pay after tax reduces the benefit by 55 pence. If more hours mean another place at a nursery, the state pays back up to 85% of the cost and the parent has to find the rest. Some parents decide that a longer week is not worth it. Shops and care homes report that they find it hard to fill afternoon shifts.",
                                         "Before 2013 there were six different benefits, each with rules of its own, and some families kept less than 10 pence of an extra pound. Universal Credit was meant to end that. Yet a few sudden limits remain. A parent who earns a pound more than £100,000 loses most free childcare, and people who care for a sick relative lose the whole of their allowance if they earn slightly too much."]),
              ('Cash or services?', ["In April 2026 the government ended the rule that had limited some benefits to the first two children in a family. This costs about £3 billion a year. The government expects it to lift about 450,000 children out of poverty by the end of the decade. No other measure works as fast, say charities, and parents know better than a ministry whether a child needs shoes or a bed.",
                                     "Others would rather spend the money on services. Between 1999 and 2010 the government opened thousands of Sure Start centres for families with small children. Researchers have found that children who lived near one went to hospital less often as teenagers and did slightly better in their exams. Good childcare also lets parents work more. But such effects take fifteen years to appear, and nurseries are short of trained staff.",
                                     "A third group asks why the taxpayer should make up for low pay. The minimum wage for adults rose to £12.71 an hour in April 2026 and is to reach £13.21 in 2027. That helps parents with a job, although part of the rise is lost again through tax and lower benefits. Employers in shops and restaurants say that they will have to raise prices or offer fewer hours."]),
              'Using the data in Extract A (Figure 1), calculate by what percentage the poverty rate of children in families with three or more children is higher than that of children in families with one or two. Give your answer to one decimal place.',
              calc2(chg(F(212), F(417)), '(41.7 − 21.2) ÷ 21.2 × 100 = %s%%' % fmt(pct(F(212), F(417)), 2, True), 'the right method with a slip in rounding or no % sign; 20.5 (percentage points) scores 0'),
              'Explain how the data in Extract A show that some parents may gain little from working longer hours.',
              ['The gain from extra work is what is left after tax, lost benefits and costs such as childcare',
               'Figure 2: a parent below the tax threshold keeps £45 of an extra £100, and one above it only £32.40',
               'Lost benefit is the largest part in both cases (£55 and £39.60); tax and national insurance take £28 above the threshold',
               'So up to 67.6% of extra pay is lost, a higher rate than the 47% paid by the highest earners: a poverty trap',
               'Figure 1: 41.0% of children with a lone parent are poor, and these parents also have to pay for childcare out of what they keep',
               'Good answers link the two figures and note a limit: childcare is not in Figure 2, and parents may still gain later from experience'],
              ('B', 'Some parents decide that a longer week is not worth it', 'With the help of a diagram, explain how the loss of benefits as earnings rise may affect the market for part-time labour.'),
              ['Diagram: supply of labour lies further left than it would without the loss of benefits; the wage is higher and employment lower',
               'The decision to work depends on what people keep, and not on the wage before tax ([[B:reduces the benefit by 55 pence]])',
               'With high marginal rates, time with children is cheap in terms of money given up, so fewer hours are offered',
               'Childcare adds to the cost of a longer week ([[B:the parent has to find the rest]])',
               'Employers find fewer workers and may have to raise the wage ([[B:hard to fill afternoon shifts]]) (diagram)',
               'If a benefit ends completely at one amount, a rise in pay can leave a family worse off ([[B:lose the whole of their allowance]])',
               'The size depends on the elasticity of supply: parents of small children respond more',
               'Good answers explain the poverty trap and then carry it into the diagram'],
              ('C', 'No other measure works as fast', 'Using the data in the extracts and your knowledge of economics, evaluate the view that higher cash benefits are the best way to reduce child poverty.'),
              ['Context: poverty of 41.7% in families with three or more children against 21.2% in smaller ones; 72% of poor children have a working parent (Extracts A and B)',
               'For cash: quick, raises income directly, reaches families that cannot work; aimed at the group with the highest rate',
               'Parents know their needs, so cash gives more utility than goods ([[C:whether a child needs shoes or a bed]])',
               'Expected effect: [[C:about 450,000 children]] for £3 billion a year, that is about £6,700 for each child lifted out',
               'Against: opportunity cost ([[C:about £3 billion a year]]); does not deal with causes; may not all be spent on children',
               'If it is means-tested, it adds to the income that is lost when parents earn more (Figure 2); if it is paid to all, it also goes to rich families',
               'Services: benefit in kind; positive externalities and higher human capital in the long run ([[C:did slightly better in their exams]])',
               'They let parents work more, but are slow and limited by staff ([[C:short of trained staff]]), and they do not pay the rent',
               'Higher minimum wage: costs the taxpayer little, but does nothing for families without work, and jobs or prices may suffer ([[C:offer fewer hours]])',
               'A lower taper, so that families keep more of what they earn; it costs money and reaches better-paid families as well',
               'Government failure: complicated rules; many families do not claim what they could; forecasts of the effect may be wrong',
               'Examples: the Scottish Child Payment, a weekly payment since 2021 in the part of Britain with one of the lowest rates of child poverty; Sure Start (1999 to 2010); the US child tax credit of 2021, which cut child poverty sharply for one year until it ended',
               'Evaluation: cash is best for a quick fall, above all where nobody works; for lasting change childcare is needed, and its effect depends on staff. A mixture fits the data best',
               'An overall assessment of whether cash benefits are the best way'],
              'Checked 24 Dec 2026: poverty rates by type of family and the share of 72% are DWP figures as reported by the North East Child Poverty Commission; the minimum wage is from gov.uk. Figure 2 is calculated from a taper of 55%, income tax of 20% and national insurance of 8%. The cost (£3 billion) and the effect (450,000 children) of ending the two-child limit are government estimates (gov.uk and Nation.Cymru). The results on Sure Start are from the Institute for Fiscal Studies, May 2025: fewer hospital admissions at ages 11 to 15, although more at age one, and slightly better GCSE results. The number of households on Universal Credit is from general knowledge.',
              facts='DWP and gov.uk')
