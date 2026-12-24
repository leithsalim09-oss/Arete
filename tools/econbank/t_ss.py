"""Supply-side policies (spec 4.2.5.2).

Real shapes: Nov 2021 P3 MCQ 2, 2022 P3 MCQ 18, 2023 P3 MCQ 28, 2025 P3 MCQ 26, 2022 P2 Q12, 2024 P2 Q04 and Q07, 2025 P2 Q11 and
Nov 2021 P2 Q07. Examiners in four sittings reported students who could not tell free-market from interventionist policies.
The February mock bank already has the essay on raising productivity by free-market or interventionist policies."""
from topic import *

SI, FM, IV, NR, EF = ('Policies and improvements', 'Free-market policies', 'Interventionist policies', 'Unemployment and incentives to work', 'Effects on the economy')
XL, YL = 'Real national output', 'Price level'
p1 = lambda v: fmt(v, 1) + '%'
s1p = lambda v: fmt(v, 1, True) + '%'
def line(a, b, x0, x1): return [(x0, a + b * x0), (x1, a + b * x1)]
def ad(k, lab, **o): return (line(k, -1, max(8, k - 92), min(88, k - 8)), lab)
def lr(x, lab): return ([(x, 0), (x, 92)], lab, -12, -6)
y6 = [2020, 2021, 2022, 2023, 2024, 2025]

def register(B):
    T = Topic(B, 'Supply-side policies', 'ss')

    # =============================== POLICIES AND IMPROVEMENTS ===============================
    T.mc(SI, (1610, 'policy against improvement, a distinction in the spec that has not been set as an MCQ'), 'Spec 4.2.5.2 (MCQ shape)', 'Which one of the following is a supply-side improvement but not a supply-side policy?', 'A firm invents a faster way to pack its goods', ['A government builds new technical colleges', 'A government cuts the rate of corporation tax', 'A government pays for research at universities', 'A government removes rules on opening hours'],
         'A policy is something the government does. An improvement is any change that raises productive potential, and most improvements come from private firms and workers: better methods, new products, training on the job. Policies try to encourage them.')
    f = sketch([lr(42, 'LRAS₁'), lr(62, 'LRAS₂'), ad(96, 'AD')], XL, YL, 'AD/LRAS diagram: LRAS shifts right from LRAS1 to LRAS2 along AD', guides=[(42, 54, 'Y₁', 'P₁'), (62, 34, 'Y₂', 'P₂')], pts=[(42, 54, 'E₁', 8, -4), (62, 34, 'E₂', 8, -4)])
    T.mc(SI, (1600, '2023 P3 Q28 set-up: what shifts LRAS right'), 'AQA 2023 P3 MCQ 28 (shape)', 'Figure 1 shows a change in an economy from E₁ to E₂.\n\nWhat is the most likely cause?', 'Workers\' skills have improved', ['Exports have fallen', 'Interest rates have been cut', 'The government has raised the state pension', 'The price of imported oil has risen for a month'],
         'LRAS has moved right, so the economy can produce more at full capacity. Better skills raise output per worker. Lower interest rates and higher pensions change demand, and a brief rise in the price of oil would affect short-run costs.', f)
    T.mc(SI, (1580, 'supply-side against demand-side policy'), 'AQA 2022 P3 MCQ 18 (shape)', 'Which one of the following is a supply-side policy?', 'Grants for firms that train apprentices', ['A cut in Bank Rate to encourage borrowing', 'A one-off cash payment to all households', 'A rise in VAT to reduce a budget deficit', 'A sale of foreign currency to raise the exchange rate'],
         'Supply-side policies aim to raise the economy\'s productive potential by improving the quantity, quality or use of factors of production. The others are aimed at demand, the public finances or the exchange rate.')
    T.mc(SI, (1650, 'Nov 2021 P3 Q2 twin: micro and macro effects'), 'Nov 2021 P3 MCQ 02', 'A government ends the rules that allowed only 50 firms to run taxis in its capital. Which statement about this policy is correct?', 'It affects one market and may also raise productivity in the economy as a whole',
         ['It affects aggregate demand but has no effect on costs', 'It affects one market, so it is not a supply-side policy', 'It is a fiscal policy because the government decided on it', 'It is interventionist because it changes a market'],
         'Supply-side policies often work in one market and have macroeconomic effects through costs, competition and mobility. Cheaper and quicker taxis help other firms. Removing rules leaves more to market forces, so the policy is a free-market one.')
    T.num(SI, (1660, 'output from two sources of change, by multiplying'), 'AQA 2023 P3 MCQ 28 (shape)', 'After a reform a country has 5% more workers, and output per worker is 4% higher.\n\nTo one decimal place, by how much does its potential output rise?', F(92, 10), [9, 1, 20, F(96, 10), 5], p1,
          '1.05 × 1.04 = 1.092, a rise of 9.2%. The first is a change in the quantity of labour and the second a change in its productivity. Adding the two gives 9.0%, which leaves out the extra output of the new workers.')
    T.mc(SI, (1640, 'time lags'), 'AQA 2024 P2 Q04 (MCQ shape)', 'Why do governments that face an election within a year often prefer a tax cut to better primary schools as a way of raising growth?', 'The schools will not affect output until the pupils start work',
         ['Better schools reduce aggregate demand at once', 'Better schools are not a supply-side policy', 'Education has no effect on productivity', 'Tax cuts have no effect on the budget balance'],
         'A pupil who starts primary school now will join the labour force more than ten years later. A tax cut may raise spending within months. Many supply-side policies have long time lags, so they are easily put off, even when their benefits are large.')
    T.mc(SI, (1670, 'why a supply-side policy may fail in a slump'), 'AQA 2022 P2 Q12 (MCQ shape)', 'An economy has high unemployment because aggregate demand is very low. Its government spends heavily on retraining. Why may unemployment stay high for now?', 'Firms will not hire even skilled workers unless they can sell more',
         ['Retraining lowers the productivity of workers', 'Retraining reduces the government\'s spending', 'Skilled workers always prefer to be unemployed', 'The natural rate of unemployment will rise'],
         'With a large negative output gap the shortage is of customers and not of skills. Raising LRAS makes the gap larger until demand recovers. Supply-side and demand-side policies are often needed together.')
    T.mc(SI, (1700, 'which measure is on both sides: government spending as supply-side policy'), 'AQA 2025 P2 Q11 (MCQ shape)', 'A student says: "Lowering firms\' energy bills for a year by paying part of them is a supply-side policy, because it cuts costs." Why might an economist disagree?', 'It lowers costs for a time but does not raise productive potential',
         ['It affects firms and not households', 'It is paid for by the government and not by firms', 'It raises costs in the long run', 'Only free-market measures are supply-side policies'],
         'Supply-side policies are meant to raise what the economy can produce. A temporary subsidy moves SRAS and leaves LRAS where it was. The 2025 report noted many answers that used general "cut firms\' costs" measures. Many supply-side policies are paid for by the government.')
    g1 = F(102, 100) ** 10
    T.num(SI, (1920, 'compounding two growth paths over ten years and comparing them: harder than any growth item set'), 'AQA 2025 P2 Q05 (MCQ shape)', 'A country\'s potential output is £2 000 billion and grows by 1.5% a year. Reforms would raise its growth to 2.0% a year.\n\nTo the nearest billion, how much higher would potential output be after ten years with the reforms than without them?', (g1 - F(1015, 1000) ** 10) * 2000, [100, 10, 438, 321], lambda v: '£%s billion' % fmt(v, 0),
          'With reforms: 2 000 × 1.020¹⁰ = £2 438 billion. Without: 2 000 × 1.015¹⁰ = £2 321 billion. The difference is £117 billion. Multiplying 0.5% by ten years gives £100 billion, which leaves out growth on growth. A small change in the growth rate matters a great deal over a long time.')

    # =============================== FREE-MARKET ===============================
    T.mc(FM, (1690, 'telling the two groups apart: the most repeated fault in the reports'), 'AQA 2022 P2 Q12 (MCQ shape)', 'Which one of the following is a free-market supply-side policy?', 'Selling a state-owned postal service to private owners', ['Grants for research into new medicines', 'More places at state technical colleges', 'State investment in a new airport', 'Subsidies for firms that move to poor regions'],
         'Free-market policies reduce the role of the state so that prices, profit and competition do more: privatisation, deregulation, lower taxes and more flexible labour markets. The others use public money to correct what markets do badly, so they are interventionist.')
    T.mc(FM, (1620, 'deregulation defined and applied'), 'Spec 4.2.5.2 (MCQ shape)', 'How is deregulation most likely to increase an economy\'s productive potential?', 'New firms can enter markets, so there is more pressure to be efficient',
         ['Fewer inspectors means that unemployment rises', 'Firms can agree on prices with their rivals', 'Government spending on enforcement rises', 'Prices rise, which gives firms more revenue'],
         'Rules can act as barriers to entry. When they are removed, more competition pushes firms to cut waste and try new methods. The risk is that some rules protected workers, customers or the environment.')
    T.mc(FM, (1630, 'privatisation and incentives'), 'Spec 4.2.5.2 (MCQ shape)', 'Supporters of privatisation argue that a private owner will run a firm more efficiently than the state because the private owner', 'keeps the profit from lower costs',
         ['can borrow at a lower rate of interest than the government', 'does not need to attract customers', 'is always a monopolist', 'must follow the wishes of voters'],
         'The profit motive rewards those who cut waste. A state firm\'s losses are met by taxpayers, so the pressure is weaker. If the privatised firm faces no competition, it may raise profit by raising prices instead. Governments can usually borrow more cheaply than firms.')
    T.mc(FM, (1660, 'income tax cuts: substitution or income effect'), 'AQA 2019 P2 Q08 (MCQ shape)', 'Income tax is cut to encourage people to work longer hours. Why might some people choose to work less?', 'They can earn the same income as before in fewer hours',
         ['Each extra hour of work now brings in less', 'Leisure now costs them less than before', 'Lower taxes always raise the price level', 'The government will spend less on services'],
         'Two effects pull in different directions. An hour of leisure now costs more in lost pay, which encourages work. But people are better off and can afford more leisure. Which effect is stronger differs between people, so the size of the supply-side gain is uncertain.')
    T.mc(FM, (1650, 'labour market reform and its cost'), 'Spec 4.2.5.2 (MCQ shape)', 'A government makes it easier for firms to dismiss workers. Which argument supports the view that this may raise employment?', 'Firms will be more willing to take on workers when demand is uncertain',
         ['Firms will spend more on training their workers', 'Trade unions will have more power over pay', 'Workers will feel more secure and spend more', 'Workers will stay longer with the same firm'],
         'If it is costly to dismiss staff, firms are cautious about hiring. Easier rules lower that risk. The drawback is that workers feel less secure, and firms may train them less because they do not expect them to stay.')
    T.num(FM, (1690, 'return on an investment after tax: how a tax cut changes which projects pay'), 'AQA 2024 P2 Q07 (MCQ shape)', 'A machine costs £400 000 and is expected to bring in a profit of £40 000 a year before tax. Corporation tax is cut from 25% to 15%.\n\nBy how much does the yearly return after tax rise, as a percentage of the cost?', 1, [10, F(85, 10), F(75, 10), F(4, 10), F(6, 10)], lambda v: fmt(v, 1) + ' percentage points',
          'After tax at 25% the profit is £30 000: a return of 7.5%. At 15% it is £34 000: 8.5%. The rise is 1.0 percentage point. If the firm\'s finance costs 8%, the machine now pays. If it has no customers for the output, the tax cut will make no difference.')
    T.mc(FM, (1700, 'tax rate cut or allowance: which gives a stronger incentive per pound of revenue'), 'AQA 2025 P3 MCQ 26 (shape)', 'A government can afford to give up £2 billion in tax. It wants the largest possible rise in new investment. Which change is likely to work best?', 'Letting firms take the cost of new machines off their taxable profit at once',
         ['A cut in the tax on dividends paid from past profits', 'A cut in the tax on the sale of existing houses', 'A cut in VAT on restaurant meals', 'A lower corporation tax rate on all profits, old and new'],
         'An allowance for new machines goes only to firms that invest. A lower rate also rewards profits from investments made years ago, which cannot be increased now, so much of the money has no effect on new projects. The others change demand or the price of existing assets.')
    T.mc(FM, (1670, 'privatised monopoly problem'), 'Spec 4.2.5.2 (MCQ shape)', 'A government sells its water company to private owners. Why might efficiency not improve?', 'Customers cannot switch to another supplier',
         ['Private firms are not allowed to make a profit', 'Private owners have no reason to cut costs', 'The government must keep half of the shares', 'Water has a high price elasticity of demand'],
         'A water company is a natural monopoly. Without competition the owners can raise prices, let service get worse or pay out profits that should have gone on new pipes. This is why privatised utilities have regulators. The gain comes from competition and not only from ownership.')
    T.mc(FM, (1910, 'second-order effects of a benefit cut on the tax base, labour supply and AD; needs a judgement on which claim the data support, a common failing in 25s'), 'AQA 2022 P2 Q12 (MCQ shape)', 'A country cut its top rate of income tax from 60% to 40%. Over the next three years the reported income of the highest earners rose by 30%, total hours worked did not change, and tax revenue from this group fell. Which conclusion do the facts best support?', 'People reported more income but did not work more',
         ['The cut paid for itself through higher revenue', 'The cut raised potential output by 30%', 'The highest earners left the country after the cut', 'The tax rate had been above the one that raises most revenue'],
         'Reported income can rise because less is hidden or moved abroad. With no change in hours there is little sign of a larger labour supply. For revenue to be the same, income would have had to rise by 50% (60 ÷ 40 = 1.5), so with a rise of 30% revenue fell: 60% was not above the revenue-maximising rate.')

    # =============================== INTERVENTIONIST ===============================
    T.mc(IV, (1590, 'the other half of the distinction'), 'AQA 2022 P2 Q12 (MCQ shape)', 'Which one of the following is an interventionist supply-side policy?', 'Building faster railways with public money', ['Cutting the top rate of income tax', 'Reducing the legal power of trade unions', 'Removing limits on who may open a pharmacy', 'Selling the national airline to private investors'],
         'Interventionist policies use the state to provide or pay for what markets supply too little of, such as infrastructure, education and research. The others give more freedom to firms and workers and rely on incentives and competition.')
    T.mc(IV, (1650, 'market failure behind training'), 'AQA 2024 P2 Q04 (MCQ shape)', 'Why might firms spend less on training than is best for the economy?', 'Trained workers may leave to work for rival firms',
         ['Training always lowers a firm\'s output', 'Training is a public good', 'Trained workers are paid less than untrained ones', 'Workers do not value training'],
         'The firm pays, but some of the benefit goes to other employers, so training has positive externalities. Each firm would rather take workers trained by others. This is a case for subsidies or for a levy on all firms, as with the UK\'s apprenticeship levy.')
    T.mc(IV, (1660, 'R&D spillovers and patents'), 'Nov 2021 P2 Q07 (MCQ shape)', 'Many governments pay part of the cost of firms\' research. What is the best economic reason?', 'Other firms and society gain from the knowledge that is created',
         ['Firms do not care about their profits', 'Research has no opportunity cost', 'Research is certain to lead to new products', 'The government can then sell the products abroad'],
         'New ideas spread, so the social benefit of research is greater than the private benefit to the firm that pays for it. Without help firms would do too little. Patents are another answer, but they give the inventor a monopoly for a time.')
    T.mc(IV, (1640, 'government failure in industrial policy'), 'Spec 4.2.5.2 (MCQ shape)', 'A government gives £500 million to a maker of electric vans, which goes out of business two years later. Critics say that governments should not "pick winners". What do they mean?', 'Governments are not good at judging which firms will succeed',
         ['Firms that succeed should pay more tax', 'Governments should help only firms that make losses', 'Only firms with many voters as workers should be helped', 'Subsidies should be given to consumers and not to firms'],
         'Private investors risk their own money and have reason to study a firm carefully. Officials risk taxpayers\' money and may be influenced by lobbying or by votes. Supporters reply that private lenders avoid long-term and risky projects that would benefit everyone.')
    RD = [('Korea', '4.96'), ('USA', '3.45'), ('Germany', '3.13'), ('UK', '2.68'), ('France', '2.18'), ('Italy', '1.37')]
    SRC = 'Source: OECD, in UK Innovation Report 2026'
    T.num(IV, (1670, 'real data: money needed to reach a target share of GDP'), 'AQA 2023 P2 Q01 (MCQ shape)', 'In 2023 spending on research and development was 2.68% of GDP in the UK and 3.45% in the USA. UK GDP was about £2 700 billion.\n\nHow much more would the UK have had to spend in that year to match the share in the USA?', F(77, 100) * 27, [F(345, 100) * 27, F(268, 100) * 27, F(77, 1000) * 27], lambda v: '£%s billion' % fmt(v, 1),
          'The gap is 3.45 − 2.68 = 0.77 percentage points, and 0.77% of £2 700 billion is £20.8 billion. This is spending by firms, universities and the government together. The total needed, £93.2 billion, includes what was already being spent.')
    T.mc(IV, (1620, 'regional policy'), 'Spec 4.2.5.2 (MCQ shape)', 'A government gives grants to firms that open factories in a region where a coal mine has closed. What supply-side benefit might this bring?', 'It makes use of workers who would otherwise be unemployed',
         ['It increases the occupational mobility of miners at once', 'It makes the government\'s budget balance at once', 'It reduces the need for roads in the region', 'It removes the need for firms to compete'],
         'Workers who have lost jobs in one place often cannot move because of housing and family. Taking jobs to them raises the use of labour and lowers the natural rate of unemployment. The danger is that firms leave when the grants end, or would have come anyway.')
    T.mc(IV, (1650, 'health as a supply-side matter: inactivity'), 'AQA 2024 P2 Q04 (MCQ shape)', 'Why might shorter hospital waiting lists count as a supply-side improvement?', 'Fewer people will be unable to work because of illness',
         ['Doctors will have more leisure time', 'Hospitals will employ fewer nurses', 'More people will retire early', 'Spending on health will be lower'],
         'Better health raises both the number of people able to work and their output per hour. Long-term sickness has been a main reason for economic inactivity in the UK. The same spending also adds to aggregate demand, so its first effect is on both sides of the economy.')
    T.mc(IV, (1720, 'subsidy against tax credit under uncertainty: which policy avoids picking winners'), 'AQA 2025 P2 Q11 (MCQ shape)', 'A government wants to raise private research without having to choose which firms to support. Which policy fits this aim best?', 'A tax credit for every firm that spends money on research',
         ['A grant to the largest firm in each industry', 'A new state-owned research company', 'A loan to a firm that is close to a discovery', 'A tariff on imports of high-technology goods'],
         'With a tax credit any firm can claim, and the firms themselves decide what is worth studying. The drawback is that some of the money goes to research that would have been done anyway. The other policies need officials to choose a firm or an industry.')
    T.num(IV, (1930, 'net benefit with deadweight: only part of the output is caused by the policy; an evaluation point turned into a calculation'), 'AQA 2022 P2 Q12 (MCQ shape)', 'A government spends £600 million on grants to firms that take on apprentices. The firms take on 80 000. Research shows that 50 000 of them would have been taken on without the grants.\n\nWhat was the cost to the government of each extra apprentice?', 20000, [7500, 12000, 4615, 60000], lambda v: '£' + num(v),
          'Only 80 000 − 50 000 = 30 000 are the result of the policy: £600 million ÷ 30 000 = £20 000 each. Dividing by all 80 000 gives £7 500, which makes the policy look much cheaper than it was. Money paid for what would have happened anyway is called deadweight.')

    # =============================== UNEMPLOYMENT AND INCENTIVES ===============================
    T.mc(NR, (1660, '2022 P3 Q18 twin'), 'AQA 2022 P3 MCQ 18', 'Which policy is most likely to lower the natural rate of unemployment?', 'Courses in computing for former steel workers', ['A cut in Bank Rate during a recession', 'A cut in VAT to raise consumer spending', 'A higher tax on imported steel for one year', 'A rise in unemployment benefits'],
         'The natural rate is made up mainly of structural and frictional unemployment. Retraining deals with the mismatch between the skills people have and the jobs on offer. Lower interest rates and VAT cuts raise demand and reduce cyclical unemployment, which is not part of the natural rate.')
    T.mc(NR, (1690, 'NRU is never cyclical: 2024 P2 Q11 error'), 'AQA 2024 P2 Q11 (MCQ shape)', 'An economy is at its natural rate of unemployment of 5%. Its government raises aggregate demand to bring unemployment down to 3% and keep it there. What is the likely result in the long run?', 'Higher inflation, with unemployment back near 5%',
         ['Higher inflation, with unemployment at 3%', 'Lower inflation, with unemployment at 3%', 'Lower inflation, with unemployment back near 5%', 'No change in inflation, with unemployment at 3%'],
         'With no spare workers firms bid up wages and prices. Once workers expect the higher inflation, their real wages are no lower for firms than before and unemployment goes back to its natural rate. To lower that rate for good the government needs supply-side policies.')
    T.num(NR, (1700, 'replacement ratio: the gain from work after loss of benefits'), 'Spec 4.2.5.2 (MCQ shape)', 'An unemployed person receives £160 a week in benefits. A job is available at £340 a week. Tax and travel would take £70 of this, and all the benefits would be lost.\n\nHow much better off each week would the person be in work?', 110, [180, 270, 340, 20, 50], lambda v: '£%d' % v,
          'Income in work is 340 − 70 = £270. That is £270 − £160 = £110 a week more than on benefits, or less than £3 an hour for a 40-hour week. Policies to "make work pay" raise this gap by taxing low pay less, by cutting benefits or by letting people keep part of them when they start work.')
    T.mc(NR, (1620, 'geographical immobility'), 'AQA 2022 P3 MCQ 18 (shape)', 'Vacancies in the south of a country cannot be filled, while many people are unemployed in the north. Which policy deals most directly with this problem?', 'Building more homes that workers can afford in the south',
         ['Cutting the minimum wage in the south', 'Raising income tax in the north', 'Raising interest rates in the whole country', 'Training workers in the south'],
         'Workers cannot take the jobs because they cannot afford to live near them: they are geographically immobile. More homes lower rents. Moving firms to the north, or better transport, would also help. Training solves a shortage of skills, which is a different problem.')
    T.mc(NR, (1640, 'better information cuts frictional unemployment'), 'AQA 2024 P2 Q11 (MCQ shape)', 'A new website matches job seekers with vacancies within hours. Which type of unemployment is it most likely to reduce?', 'Frictional', ['Cyclical', 'Real wage', 'Structural'],
         'Frictional unemployment is the time spent between jobs. Better information shortens the search. It does not give people new skills (structural), raise demand (cyclical) or change pay (real wage).')
    T.mc(NR, (1670, 'benefit cut: aim and risk'), 'AQA 2022 P2 Q12 (MCQ shape)', 'A government limits unemployment benefits to six months. Which outcome would show that the policy has worked as a supply-side policy?', 'More people move into jobs, and vacancies are filled faster',
         ['Fewer people claim benefits, and more are economically inactive', 'Government spending falls, and employment does not change', 'Household spending falls, and firms cut prices', 'More people become self-employed with no customers'],
         'The aim is a larger effective supply of labour. If people only stop claiming and also stop looking for work, public spending falls but the economy produces no more. The number of claimants alone does not show whether the policy has worked.')
    T.mc(NR, (1650, 'childcare and participation'), 'Spec 4.2.5.2 (MCQ shape)', 'How could free childcare raise an economy\'s productive potential?', 'More parents would be able to join the labour force',
         ['Childcare workers would leave the labour force', 'Families would have more children to look after', 'It would reduce the government\'s spending', 'It would reduce the number of vacancies in nurseries'],
         'Parents who could not earn enough to cover the cost of childcare can now work, or work longer hours, so the quantity of labour rises. It costs the government money. If the staff and nursery places are not there, waiting lists will grow instead.')
    T.mc(NR, (1730, 'uses participation and unemployment together; unemployment may rise at first when reform works'), 'AQA 2024 P2 Q11 (MCQ shape)', 'A reform persuades 200 000 people who had not been looking for work to look for a job. In its first year the unemployment rate goes up. What is the best interpretation?', 'The labour force has grown faster than employment so far',
         ['Aggregate demand must have fallen', 'The natural rate of unemployment cannot fall in future', 'The reform has reduced the supply of labour', 'The reform has raised the number of people who are inactive'],
         'People who start to look for work move from inactive to unemployed until they find a job. The supply of labour has increased, which is what the reform was for. A better test is the employment rate over several years.')
    T.num(NR, (1940, 'marginal gain from extra hours when tax and a benefit taper apply, before and after a reform: 2019 P2 Q5 with several more steps'), 'AQA 2019 P2 Q05 (MCQ shape)', 'A worker is paid £13 an hour and pays 28% of extra earnings in tax and national insurance. For each extra £1 of earnings after tax, benefits fall by 60p. A reform cuts this taper to 45p.\n\nBy how much does the reform raise what the worker keeps from one more hour of work?', F(13) * F(72, 100) * F(15, 100), [F(195, 100), F(374, 100), F(515, 100), F(94, 100), F(105, 100)], lambda v: money(v, 2),
          'After tax an extra hour brings in 13 × 0.72 = £9.36. Before the reform the worker keeps 40% of it, £3.74. After it, 55%, £5.15. The gain is £1.40 an hour. The worker still faces an effective tax rate of about 60%, so the incentive to work more is better but weak.')

    # =============================== EFFECTS ===============================
    T.mc(EF, (1650, '2023 P3 Q28 twin'), 'AQA 2023 P3 MCQ 28', 'Successful supply-side policies shift a country\'s LRAS curve to the right. Which effect is most likely if aggregate demand does not change?', 'A better balance of trade as its goods become more competitive',
         ['A fall in potential output', 'A rise in cyclical unemployment to a permanently high level', 'A rise in the natural rate of unemployment', 'A rise in the price level'],
         'With more capacity and lower unit costs, prices rise more slowly than in other countries. Exports become more competitive and home goods replace some imports. The natural rate of unemployment should fall and potential output rises.')
    T.mc(EF, (1690, '2025 P3 Q26 twin with the reasoning reversed'), 'AQA 2025 P3 MCQ 26', 'Tax breaks help manufacturers to buy new machines. Why might the balance of trade get worse at first?', 'Many of the machines are imported',
         ['Exports rise as soon as the tax is cut', 'Manufacturers pay less corporation tax', 'New machines raise costs per unit', 'The exchange rate always falls when investment rises'],
         'Buying foreign machines adds to imports now. Later, lower unit costs should raise exports and replace some imports, so the balance improves. Whether a policy works may depend on how long you wait before judging it.')
    T.mc(EF, (1610, 'why supply-side growth need not cause inflation'), 'AQA 2025 P2 Q11 (MCQ shape)', 'Why can supply-side policies allow an economy to grow faster without higher inflation?', 'Capacity rises, so extra demand can be met without shortages',
         ['Demand falls as output rises', 'Higher productivity raises costs per unit', 'The central bank must cut interest rates', 'The money supply becomes smaller'],
         'Demand-pull inflation comes from demand that runs ahead of capacity. If capacity grows, demand can grow too. Better productivity also holds down unit costs, so cost-push pressure is weaker. This is why such policies are said to reduce conflicts between objectives.')
    T.mc(EF, (1660, 'income distribution as a cost of free-market reform'), 'AQA 2022 P2 Q12 (MCQ shape)', 'Lower taxes on high incomes, weaker unions and lower benefits raise a country\'s growth rate. Which objective is most likely to suffer?', 'A more equal distribution of income',
         ['A higher rate of employment', 'A stronger balance of trade', 'A stable price level', 'Greater competitiveness'],
         'The rewards go first to high earners and owners, while people on benefits or low pay may lose. Supporters argue that everyone gains later from growth and jobs. The choice depends on value judgements as well as on evidence.')
    T.mc(EF, (1640, 'AD effect of interventionist policy'), 'AQA 2024 P2 Q07 (MCQ shape)', 'A government pays for a ten-year programme of road building in an economy that is already at full capacity. What problem is most likely in the first few years?', 'Demand-pull inflation, because demand rises before capacity does',
         ['Deflation, because roads lower transport costs', 'Higher cyclical unemployment', 'Lower interest rates, as the government borrows more', 'Lower wages for construction workers'],
         'Spending on the roads is part of aggregate demand now, but the roads add to capacity only when they are finished. With no spare workers, wages and prices are bid up. The same programme in a slump would cause little inflation.')
    T.num(EF, (1680, 'unit cost from wage and productivity growth'), 'AQA 2023 P3 MCQ 28 (shape)', 'In one year wages in a country rise by 6% and output per worker rises by 6%. In a rival country wages rise by 2% and output per worker does not change.\n\nWhat happens to unit labour costs in each country?', 0, [6, 12, -6], lambda v: {0: 'No change in the first; a rise of 2% in the second', -6: 'A fall of 6% in the first; a rise of 2% in the second'}.get(v) or 'A rise of %s%% in the first; a rise of 2%% in the second' % num(v),
          'Unit labour cost = wage per worker ÷ output per worker. In the first country 1.06 ÷ 1.06 = 1, so there is no change, although workers are paid 6% more. In the rival the cost of labour in each unit rises by 2%. Productivity growth lets a country raise real wages and stay competitive.')
    T.mc(EF, (1700, 'conflict among objectives in the short run'), 'AQA 2023 P2 Q12 (MCQ shape)', 'Which one of the following is the best example of a supply-side policy that eases a conflict between objectives?', 'Training that lets firms fill vacancies without raising pay sharply',
         ['Higher interest rates that lower inflation and output', 'Higher public sector pay that raises spending', 'Import controls that protect jobs and raise prices', 'Tax rises that cut the deficit and raise unemployment'],
         'Low unemployment usually brings faster wage growth. With more skilled workers, employment can rise with less pressure on pay, so unemployment and inflation can both be low. In the other examples one objective improves and another suffers.')
    T.mc(EF, (1650, 'environment as a cost of deregulation'), 'AQA 2022 P2 Q12 (MCQ shape)', 'A government scraps limits on pollution from factories to lower their costs. Measured GDP rises. Why may economic welfare still fall?', 'External costs rise and are not taken off GDP',
         ['Firms\' private costs rise', 'GDP includes the harm caused by pollution', 'Productivity cannot rise when costs fall', 'The factories will employ fewer workers'],
         'The limits made firms take account of harm to others. Without them the market produces too much pollution. Not every rule holds the economy back: some correct a market failure, so deregulation has to be judged case by case.')
    T.mc(EF, (1920, 'judging a policy with data that point in different directions and a demand change at the same time: attribution, the step missing from most Level 4 evaluation'), 'AQA 2024 P2 Q04 (MCQ shape)', 'After a government cut business taxes, real GDP grew by 4% in a year. Over the same year output per hour did not change, unemployment fell from 9% to 6%, and inflation rose from 1% to 3%. What do the data suggest?', 'Growth came mainly from higher demand and not from higher capacity',
         ['Growth came mainly from a rightward shift in LRAS', 'Growth was the result of higher productivity', 'The natural rate of unemployment fell by three percentage points', 'The tax cut reduced aggregate demand'],
         'A supply-side success should show in higher output per hour and little pressure on prices. Here productivity is flat, spare workers were taken on and inflation rose, which is what a move along SRAS from a rise in AD looks like. Tax cuts can act on demand first. Any effect on capacity would come later.')

    # =============================== EXTRACT A PAIRS ===============================
    f = chart('Spending on research and development, 2023 (% of GDP)', [a for a, _ in RD], [('R&D', [F(b) for _, b in RD])], '% of GDP', kind='bar', ymin=0, fmt_=lambda v: '%.2f' % v, show=[(0, i) for i in range(6)], source=SRC)
    T.pair(IV, (1720, '01 a share turned into money: the base is the trap; 02 a supply-side argument from real data'), 'Nov 2021 P2 Q05 and Q07', 'The price of new ideas',
           [table('Table 1: Growth of real income per head, 2005 to 2025 (%)', ['Country', 'Korea', 'USA', 'Germany', 'UK', 'France', 'Italy'], [['Growth', 67, 30, 26, 12, 14, 3]], source='Source: UNDP, Human Development Report 2026')], f,
           'The GDP of Germany was about €4 200 billion in 2023. Using the data in Extract A (Figure 1), calculate how much more Germany spent on research and development than it would have done at the UK\'s share of GDP. Give your answer in € billion to one decimal place.',
           calc2('€18.9 billion', '3.13 − 2.68 = 0.45 percentage points; 0.45% × 4 200 = €18.9 billion', 'the right gap (0.45 percentage points) with a slip after it, or no € sign or units'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the UK may need policies to raise spending on research and development.',
           ['R&D leads to new products and methods, which raise productivity and shift LRAS right',
            'Figure 1: the UK spends 2.68% of GDP, less than Germany (3.13%), the USA (3.45%) and Korea (4.96%)',
            'Table 1: all three of these countries grew faster than the UK (67%, 30% and 26%, against 12%)',
            'Italy spends least (1.37%) and grew least (3%), which fits the idea that R&D helps growth',
            'Markets supply too little R&D because rivals gain from the ideas, which is a reason for tax credits or grants',
            'Good answers note that France spends less than the UK and grew slightly faster, and that Korea was catching up from a lower income, so R&D is only one cause of growth'],
           'Real data: R&D shares are OECD figures for 2023 in the UK Innovation Report 2026 (University of Cambridge), checked 23 Dec 2026; income is gross national income per head at PPP (UNDP), checked 24 Dec 2026. The GDP of Germany is rounded.')
    f = chart('Unemployment and inflation in the UK, 2013 to 2019 (%)', list(range(2013, 2020)), [('Unemployment', [F(x, 10) for x in (76, 62, 54, 49, 44, 41, 38)]), ('Inflation (CPI)', [F(x, 10) for x in (26, 15, 0, 7, 27, 25, 18)])], '%', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 0), (1, 0), (0, 6), (1, 6)], source='Source: Office for National Statistics')
    T.pair(NR, (1740, '01 a fall in percentage terms, unit and sign (2025 P2 Q1); 02 reads unemployment and inflation together, which few could do in 2024 P2 Q11'), 'AQA 2024 P2 Q11 (data shape)', 'More jobs, no more inflation',
           [table('Table 1: People in the UK unemployed for more than 12 months (thousands)', ['Year', '2013', '2015', '2017', '2019'], [['Number', 890, 543, 379, 322]], source='Source: Office for National Statistics')], f,
           'Using the data in Extract A (Table 1), calculate the percentage change in the number of long-term unemployed people between 2013 and 2019. Give your answer to one decimal place.',
           calc2(chg(890, 322), '(322 − 890) ÷ 890 × 100 = %s%%' % fmt(pct(F(890), F(322)), 2, True), 'the right method with a slip in rounding or no minus sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the natural rate of unemployment in the UK may have fallen between 2013 and 2019.',
           ['The natural rate is the rate at which inflation is stable. It consists mainly of structural and frictional unemployment, when workers do not match the jobs that exist',
            'Figure 1: unemployment halved, from 7.6% to 3.8%',
            'If unemployment had fallen below the natural rate, pay and prices should have risen faster and faster. But inflation was 1.8% in 2019, lower than the 2.6% of 2013',
            'So the economy could run with less unemployment than before without more inflation, which suggests a lower natural rate',
            'Table 1: long-term unemployment, which often means out-of-date skills, fell by almost two-thirds, so structural unemployment probably fell',
            'Good answers note that inflation also depends on other things, such as the falling price of oil around 2015, and that the natural rate cannot be seen directly'],
           'Real data, checked 24 Dec 2026: Office for National Statistics, series MGSX (unemployment rate), D7G7 (CPI) and YBWH (unemployed for over 12 months).')
    f = chart('Rail passenger journeys in Great Britain and UK real GDP, 1990 to 2019 (index, 1990 = 100)', [1990, 1994, 1999, 2004, 2009, 2014, 2019], [('Rail journeys', [F(x) for x in (100, 91, 115, 129, 156, 204, 215)]), ('Real GDP', [F(x) for x in (100, 105, 122, 141, 145, 161, 179)])], 'Index (1990 = 100)', ymin=60, fmt_=lambda v: '%d' % v, show=[(0, 1), (1, 1)], source='Source: Office of Rail and Road; ONS. Rail years begin in April of the year shown')
    T.pair(FM, (1910, '01 a difference between two percentage changes measured off the base year, in percentage points: 2025 P2 Q5 with a non-base start; 02 asks for one side of a mixed record'), 'AQA 2025 P2 Q05–Q06 (shape)', 'On the right track?',
           [table('Table 1: Rail passenger journeys in Great Britain (millions)', ['Year', '1988/89', '1994/95', '2001/02', '2010/11', '2019/20'], [['Journeys', '822', '735', '964', '1 351', '1 739']], source='Source: Office of Rail and Road. Private companies began to run passenger trains in 1996 and ran all of them by 1997')], f,
           'Using the data in Extract A (Figure 1), calculate the difference between the percentage growth of rail journeys and of real GDP from 1994 to 2019. Give your answer to one decimal place.',
           calc2('65.8 percentage points', 'journeys: 215 ÷ 91 = +136.26%; GDP: 179 ÷ 105 = +70.48%; difference = 65.79 percentage points', 'one of the two growth rates right; OR the difference in index points, which scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that privatisation may have improved the performance of the railway.',
           ['Privatisation gives owners a profit motive to win customers and cut costs, because they keep the gains',
            'Table 1: before privatisation the number of journeys was falling, from 822 million in 1988/89 to 735 million in 1994/95',
            'After private companies took over it rose to 964 million by 2001/02 and 1 739 million by 2019/20, more than twice as many',
            'Figure 1: from 1994 journeys grew much faster than real GDP, so higher incomes alone cannot explain the rise',
            'More passengers on the same network suggest better use of tracks and trains, and firms that try harder to fill seats',
            'Good answers note that other causes are possible (busier roads, dearer fuel, more jobs in London), that the railway still received public money, and that journeys say nothing about fares or punctuality'],
           'Real data, checked 24 Dec 2026: Office of Rail and Road, table 1220 (passenger journeys); ONS series ABMI (real GDP).')
    f = chart('Main rate of corporation tax and business investment in the UK, 2010 to 2017', [2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017], [('Tax rate (%)', [F(x) for x in (28, 26, 24, 23, 21, 20, 20, 19)]), ('Investment (% of GDP)', [F(x, 10) for x in (86, 88, 93, 96, 99, 106, 112, 109)])], '%', ymin=0, fmt_=lambda v: ('%.1f' % v).replace('.0', '') if v >= 19 else '%.1f' % v, source='Source: HM Revenue and Customs; ONS')
    T.pair(EF, (1730, '01 share of GDP to money in two years; 02 link from tax to investment to growth'), 'AQA 2024 P2 Q07 (data shape)', 'A lower rate, a higher crane count',
           [table('Table 1: The UK economy (GDP in 2024 prices)', ['Year', 'Real GDP (£bn)', 'Unemployment (%)'], [['2010', '2 323', '7.9'], ['2017', '2 707', '4.4']], source='Source: ONS')], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate the increase in business investment between 2010 and 2017. Give your answer in £ billion to one decimal place.',
           calc2('£95.3 billion', '2010: 8.6% × 2 323 = £199.8 billion; 2017: 10.9% × 2 707 = £295.1 billion; 295.06 − 199.78 = £95.3 billion', 'one of the two values right, or no units'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the cuts in corporation tax may have strengthened the supply side of the UK economy.',
           ['A lower tax on profits raises the return after tax, so more investment projects are worthwhile and firms keep more profit to pay for them',
            'Figure 1: the rate was cut from 28% to 19%, and business investment rose from 8.6% to 10.9% of GDP',
            'More capital raises productivity and shifts LRAS right',
            'Table 1: real GDP grew by 16.5% in the seven years and unemployment fell from 7.9% to 4.4%',
            'Investment rose in most years as the rate came down, which fits a link between the two',
            'Good answers note that 2010 was just after a deep recession, so investment and GDP would have recovered in any case, and that very low interest rates also helped'],
           'Real data, checked 24 Dec 2026: HMRC Company Taxation Manual (main rate, financial years from 1 April); ONS series NPEL (business investment), ABMI (real GDP) and MGSX (unemployment).')

    # =============================== NINE-MARKERS ===============================
    T.nine(IV, (1710, 'Nov 2021 P2 Q7 twin: LRAS from R&D'), 'Nov 2021 P2 Q07', 'Thirty years before the vaccine',
           """The vaccines against Covid-19 that Moderna and Pfizer sold in 2020 seemed to appear within months. In fact scientists had worked on the method behind them for more than thirty years. For most of that time few companies were interested, because nobody knew if it would work. The American government paid for much of the research: about $337 million before the pandemic. The two firms have since sold vaccines worth more than $100 billion. Other companies are now testing the same method against cancer and flu, and new laboratories have opened around universities in the USA and Germany.""",
           'The American government paid for much of the research', "With the help of a diagram, explain how government support for research may increase a country's long-run economic growth.",
           'LRAS shifts right from LRAS1 to LRAS2 and real output rises from Y1 to Y2 (or a PPF shifts outwards)',
           ['Research creates new products and methods, so more can be made from the same factors of production',
            'Productivity rises and potential output increases: LRAS shifts right (diagram); a healthier labour force works more as well',
            'Market failure: the results help others who did not pay, and the risk is high, so firms do too little ([[few companies were interested]])',
            'Spillovers: other firms use the idea in new ways ([[against cancer and flu]])',
            'New industries attract investment and skilled jobs, adding to capital and labour ([[new laboratories have opened]])',
            'Lower costs and new products improve competitiveness, so exports may rise as well',
            'Good answers explain why the state has a part to play and how the discovery becomes growth'],
           real='Checked 24 Dec 2026: CIDRAP, University of Minnesota, on a study in the BMJ of US public spending from 1985 to 2022.',
           facts='the BMJ, 2023')
    T.nine(NR, (1730, 'labour market or AD/AS diagram; NRU analysis was weak in 2024 P2 Q11'), 'AQA 2024 P2 Q11 (9-mark shape)', 'After the blast furnaces',
           """The last blast furnace in Port Talbot was shut down in September 2024. The steelworks in South Wales had been losing more than £1 million a day, and about 2,500 jobs were to go. Many of the men had worked there since they left school. There was work in the region for electricians, nurses and lorry drivers, but most of it needed certificates which they did not have. The UK government and the company set aside £100 million to help. Part of it pays for free courses, so that a steelworker can train as an electrician or a wind turbine engineer.""",
           'most of it needed certificates which they did not have', 'With the help of a diagram, explain how training schemes can reduce the natural rate of unemployment.',
           'labour market: the effective supply of labour (ASL) moves right towards the total labour force (LF), narrowing the gap that is the natural rate; or LRAS shifts right',
           ['The natural rate is the unemployment that remains when the labour market is in balance: mostly structural and frictional',
            "Structural: the industry has shrunk and the workers' skills do not match the vacancies ([[work in the region for electricians, nurses and lorry drivers]])",
            'Training gives them skills that are in demand, so occupational mobility rises ([[train as an electrician or a wind turbine engineer]])',
            'Help with travel or housing would make them more mobile geographically as well',
            'Diagram: more of the labour force is able and willing to work at each real wage, so the gap between ASL and LF narrows',
            'Vacancies are filled, so output rises and employers do not have to raise pay to compete for scarce skills',
            'Good answers do not describe a rise in AD, which would reduce cyclical unemployment'],
           real='Checked 24 Dec 2026: losses of more than £1 million a day and the fund (£80 million from the UK government, £20 million from the company) are from gov.uk; the closing date and the 2,500 jobs are from ITV News. The other jobs in the region are from general knowledge.',
           facts='Tata Steel and the UK government, 2024')
    T.nine(FM, (1770, 'supply shift from deregulation in one market linked to the whole economy: 2021 P3 Q2 idea, needing both levels'), 'Nov 2021 P3 MCQ 02 (9-mark shape)', 'Buses against the railway',
           """Until 2013 a law from the 1930s protected the German railway from competition by coaches between cities. When it was abolished, dozens of firms started new routes, many with fares of less than half the price of a train ticket. The number of passengers rose from 8.2 million in 2013 to 23.2 million two years later. The railway answered with more cheap tickets. Students and pensioners could visit relatives more often, and small towns that had lost their railway station were linked to the big cities again. After a few years most of the new firms had been bought by one company, Flixbus.""",
           'dozens of firms started new routes', "With the help of a diagram, explain how deregulation of a market may improve an economy's performance.",
           'market for travel: supply shifts right from S1 to S2, the price falls from P1 to P2 and quantity rises; or LRAS shifts right in the whole economy',
           ['Deregulation removes rules that limit competition: here a legal barrier to entry ([[protected the German railway from competition]])',
            'New firms enter, so supply rises and the price falls (diagram) ([[less than half the price of a train ticket]])',
            'The old firm has to become more efficient: lower x-inefficiency ([[more cheap tickets]])',
            'Transport is a cost for other firms and their workers, so costs fall and markets grow',
            'Workers can travel further to jobs, so labour is more mobile ([[linked to the big cities again]])',
            'For the whole economy productivity and LRAS rise, and inflation is lower',
            'The gain may not last if one firm takes over the market ([[bought by one company]])',
            'Good answers link the change in one market to macroeconomic performance'],
           real='Checked 24 Dec 2026: Destatis, 7 October 2016 (passengers); the market was opened on 1 January 2013. The fares are approximate.',
           facts='Destatis, 2016')

    # =============================== ESSAYS ===============================
    T.essay(FM, (1880, '15 explains two related policies; 25 judges privatisation with evidence on both sides, where answers in four sittings mixed up free-market and interventionist'), 'AQA 2022 P2 Q12 (shape)', ('09', '10'),
            'In the 1980s and 1990s British governments sold the telephone company, the gas and electricity industries, the water companies in England and Wales and the railways. Many other countries did the same. Since 2025 most passenger train operators have been returning to public ownership as their contracts end, and polls show that many people would like the water companies to follow. In telephones, where dozens of firms now compete, hardly anyone wants to go back.',
            'Explain how privatisation and deregulation may improve the supply side of an economy.',
            ['Define both: transfer of ownership from the state to the private sector; removal of rules that restrict competition',
             'Privatisation: profit motive and shareholders reward lower costs; managers are free from political control; access to private finance for investment',
             'Deregulation: lower barriers to entry, more firms, lower prices, less x-inefficiency (supply and demand diagram)',
             'Dynamic efficiency: rivals develop new products, as in telecoms',
             'Effects on other industries: energy, transport and communications are costs for every firm, so LRAS rises (diagram)',
             'Competitiveness: lower costs improve exports',
             'The two work best together: selling a monopoly without opening the market may change little',
             'Good answers explain the mechanism, from ownership or entry to incentives to productivity'],
            'Evaluate the view that privatisation has been good for the UK economy.',
            ['Criteria: productivity, prices, quality, investment, public finances, equity',
                  'For: telecoms and airlines became much more productive as competition and technology arrived',
                  'Taxpayers no longer cover the losses of these firms; receipts from sales lowered borrowing at the time',
                  'Private finance paid for investment that governments had put off',
                  'Against: natural monopolies such as water have no competition; high debts and dividends with leaks and sewage spills suggest weak incentives',
                  'Regulators have less information than firms (asymmetric information, regulatory capture)',
                  'Railways: passenger numbers rose strongly, but subsidies remained high and responsibilities were split',
                  'The state lost future profits; some firms were sold too cheaply',
                  'Distribution: many jobs were lost in some regions; many small shareholders sold quickly',
                  'Hard to say what would have happened otherwise: technology improved everywhere, including in countries with state firms',
                  'Alternatives: regulated private monopoly, not-for-profit firms, public ownership with targets',
                  'Evaluation: good where competition was possible (telecoms, airlines), much less clear in natural monopolies. Competition and regulation matter more than ownership',
                  'Examples: British Telecom (1984), where calls became much cheaper once rivals could enter; Thames Water, with debts of well over £15 billion and record fines for pollution; British Airways; the railways, where most operators are returning to public ownership',
                  'An overall assessment of whether privatisation has been good for the UK economy'],
            'Checked 24 Dec 2026: South Western Railway services passed into public ownership on 25 May 2025 (gov.uk). The other background facts are from general knowledge.')
    T.essay(NR, (1910, '15 on the NRU, weakly answered in 2024 P2 Q11; 25 on incentives against skills, the free-market or interventionist distinction that students miss'), 'AQA 2024 P2 Q11 (shape)', ('11', '12'),
            'At the end of 2026 unemployment in the UK was 4.7%, and about one in five people aged 16 to 64 was neither in work nor looking for it. Employers in construction, care and engineering still said that they could not find workers. Some politicians believe that benefits are too generous and that work does not pay. Others say that people need health care, skills and a bus that runs on time.',
            'Explain how supply-side policies can reduce unemployment.',
            ['Types that supply-side policies can reduce: structural, frictional and real wage unemployment, that is the natural rate',
             'Skills: education, apprenticeships and retraining raise occupational mobility',
             'Mobility: housing and transport let people reach jobs',
             'Information: job centres and websites shorten the search',
             'Incentives: lower tax on low pay, or changes to benefits, widen the gap between income in and out of work',
             'Firms: lower employment taxes and easier hiring rules raise the demand for labour',
             'Regional policy takes jobs to workers',
             'Diagram: LRAS shifts right, or the gap between the labour force and effective supply narrows',
             'Good answers match each policy to a type of unemployment and do not use demand-side policies'],
            'Assess the view that lower benefits and lower income tax are the best way to get more people into work.',
            ['Context: unemployment is 4.7%, but inactivity of about 21% is the larger group; vacancies need particular skills',
                  'For: a larger gap between income in and out of work raises the incentive to take a job and shortens the search',
                  'Lower income tax raises the reward for extra hours and may bring second earners and older workers back',
                  'Lower benefit spending improves the public finances',
                  'Against: many people who are inactive are ill, caring or studying; lower benefits do not make them able to work',
                  'Vacancies need qualifications that the unemployed may not have: a skills problem, not an incentive problem',
                  "Poverty rises, which can harm health and children's later productivity; high tapers may matter more than the level of benefits",
                  'Income effect: tax cuts may lead some to work less; most of the gain goes to those already in work, at a high cost in revenue',
                  'If aggregate demand is weak, more job seekers will only compete for the same jobs',
                  'Alternatives: health care, childcare, training, transport: slower and costly but aimed at the causes',
                  'Evidence is mixed: strict conditions move some people into work, often into low-paid and short jobs',
                  'Evaluation: incentives help those who are close to working; for the larger inactive group interventionist policies are likely to do more',
                  'Examples: the Universal Credit taper, cut from 63% to 55% in 2021; 30 free hours of child care for working parents in England; Denmark, which combines generous benefits with strict duties to train and look for work and has high employment; about 2.8 million people in the UK who are out of work because of long-term illness',
                  'An overall assessment of whether lower benefits and lower income tax are the best way to get more people into work'],
            'Checked 23 Dec 2026: unemployment 4.7% and inactivity 20.9% (ONS, August to October 2026).')
    T.essay(EF, (1860, '15 supply-side and inflation or trade as in 2025 P2 Q11; 25 "no conflict" claim: the word "only" has to be answered'), 'AQA 2025 P2 Q11 (shape)', ('13', '14'),
            'At the end of 2026 the UK had inflation of 3.6%, unemployment of 4.7% and a deficit on the current account, and output per hour had hardly grown since the pandemic. Policies that raise demand would help jobs but push up prices and imports. Some economists say that supply-side policies are the exception, because they can improve all four at once. However, others point out that they take years and cost a great deal.',
            'Explain how supply-side policies may improve the current account of the balance of payments.',
            ['Current account: trade in goods and services, primary and secondary income',
             'Price competitiveness: higher productivity lowers unit costs, so export prices rise more slowly than those of rivals; effect depends on elasticities',
             'Non-price competitiveness: R&D, design and skills improve quality and reliability',
             'Import substitution: home firms win back customers',
             'Capacity: firms can meet export orders without shortages when home demand is high',
             'Specific policies: training, infrastructure such as ports, tax credits for research and investment, more competition',
             'LRAS diagram: output rises and the price level falls relative to other countries',
             'Foreign direct investment may bring export industries',
             'Good answers use two or three specific policies and follow each through to exports or imports'],
            'Evaluate the view that supply-side policies are the only way for a government to achieve all its macroeconomic objectives at once.',
            ['Objectives: growth, low unemployment, stable inflation, balance of payments; also fair distribution, the environment and balanced public finances',
                  'For: shifts LRAS right (diagram): output and employment rise while price pressure falls, and competitiveness improves',
                  'Demand-side policies face trade-offs: the short-run Phillips curve, and growth that sucks in imports',
                  'Supply-side policy improves the trade-off and lowers the natural rate of unemployment',
                  'Against: without enough demand new capacity is not used; demand policy is needed in a slump',
                  'Time lags: education and infrastructure take ten years or more; costs come first',
                  'Conflicts of their own: lower taxes and spending on infrastructure widen the budget deficit; deregulation may harm the environment; lower benefits raise inequality',
                  'Interventionist policies raise AD first, so they may add to inflation when the economy is at capacity',
                  'Success is uncertain: government failure, deadweight',
                  'External shocks such as energy prices can upset every objective whatever the policy',
                  'Other policies help: a credible central bank can keep inflation expectations low; exchange rates can correct trade',
                  'Evaluation: the best way to ease conflicts in the long run, but not the only policy needed and never enough alone',
                  'Examples: the late 1990s in the USA, when computers raised productivity and growth came with low inflation; South Korea, whose schools and ports took decades to pay off; the UK in 2020, when only a rise in government spending could protect jobs in time',
                  '"Only" is the weak point: a fall in the world price of oil improves several aims at once without any policy',
                  'An overall assessment of whether supply-side policies are the only way to achieve all the objectives at once'],
            'No live figures are used.')

    # =============================== CONTEXTS ===============================
    # Conference Board, Total Economy Database, October 2026 (levels in 2024 international dollars); gross fixed capital formation: World Bank figures as listed by Wikipedia
    ctry = ['UK', 'France', 'Germany', 'USA']
    lv = [F(x, 10) for x in (816, 896, 961, 1020)]
    f1 = chart('Output per hour worked, 2024 (US$, adjusted for differences in prices)', ctry, [('Output per hour', lv)], 'US$ per hour', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 0), (0, 1), (0, 2), (0, 3)], half=True, source='Source: Conference Board, October 2026')
    f2 = chart('Investment in buildings, machines and other capital, 2022 (% of GDP)', ctry, [('Investment', [F(x, 10) for x in (183, 252, 221, 213)])], '% of GDP', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, fig=2, show=[(0, 0), (0, 1), (0, 2), (0, 3)], half=True, source='Source: World Bank')
    av = (lv[1] + lv[2]) / 2
    T.context(FM, (1880, '01 an average and then a percentage (2025 P2 Q5 type); 04 the free-market programme judged against alternatives, the comparison that weak answers in 2022 P2 Q12 could not make'), 'AQA 2024 P2 Q01–Q04 (shape)', 'Cutting the red tape in the UK', [f1, f2],
              ('Why do British workers produce less?', ["Before the financial crisis of 2008 output per hour in the UK was growing by about 2% a year, as fast as in the United States. Since then it has crept up by about half of one per cent. A German worker now produces in four days almost as much as a British worker does in five. Most economists point first to investment. The UK invests a smaller share of its income than any other large rich economy, so many people work with old machines, old software and crowded railways.",
                                                 "Building anything takes a long time. The planning documents for the Lower Thames Crossing, a new road tunnel east of London, ran to more than 350,000 pages, and hundreds of millions of pounds had been spent before any digging began. Firms that want to put up a laboratory or a warehouse can wait years for permission and then for a connection to the electricity grid. Each of the rules was made for a reason, such as protecting wildlife or neighbours. Together they are a heavy cost.",
                                                 "France and Germany went another way. Taxes are higher there. German firms train far more apprentices, and France has built a network of fast trains and cheap nuclear power. Neither country has found a perfect answer: French productivity has hardly grown since 2019, and German industry is struggling with dear energy. But their workers still produce more in an hour than British workers do."]),
              ('Less tax and fewer rules?', ["Some politicians and business leaders want a bold programme of lower taxes and fewer rules. The tax on company profits rose from 19% to 25% in 2023, and they would like to bring it down again. They would also give small firms freedom from many employment laws, let builders start without asking so many offices, and sell more state property. Government does not create wealth, they argue. It should get out of the way of people who do.",
                                               "The government has already begun with planning. The Office for Budget Responsibility estimated in 2025 that new rules for building homes would make the economy about 0.2% larger by 2029–30, and more after that, at almost no cost to the taxpayer. Tax cuts are another matter. In September 2022 a government announced large ones without saying how it would pay for them. Interest rates on its debt jumped, mortgages became dearer within days, and most of the cuts were withdrawn.",
                                               "Trade unions fear a race to the bottom. If it is easier to dismiss workers, they say, firms will have even less reason to train them or to buy machines. Others think that tax is not the main problem. Companies in Germany pay more of it and invest more too. Since 2023 British firms have been allowed to deduct the whole cost of new machines from their taxable profits at once, but many still hold back, because they do not know what the rules will be in five years' time."]),
              'Using the data in Extract A (Figure 1), calculate by how much, in per cent, output per hour in the UK would have to rise to reach the average of France and Germany. Give your answer to one decimal place.',
              calc2(fmt((av - lv[0]) / lv[0] * 100, 1) + '%', 'average: (89.6 + 96.1) ÷ 2 = 92.85; (92.85 − 81.6) ÷ 81.6 × 100 = %s%%' % fmt((av - lv[0]) / lv[0] * 100, 2), 'the average right, or the right method with one slip; 12.1% (divided by 92.85) is one slip'),
              'Explain how the data in Extract A show that low investment may have held back productivity in the UK.',
              ['Productivity is output per hour; workers with more and better capital produce more',
               'Figure 1: output per hour in the UK was $81.6 in 2024, the lowest of the four, against $89.6 in France, $96.1 in Germany and $102.0 in the USA',
               'Figure 2: the UK invested 18.3% of its GDP in 2022, also the lowest, against 25.2% in France',
               'So the country with the least investment has the lowest productivity',
               'New machines often bring new technology, so low investment also slows the spread of ideas',
               'Good answers note that the match is not perfect: the USA invests less than France but produces much more per hour, so skills, management and competition matter too, and one year of data cannot prove a cause'],
              ('B', 'Firms that want to put up a laboratory or a warehouse can wait years for permission', "With the help of a diagram, explain how reducing regulation may increase a country's productive potential."),
              ['Diagram: LRAS shifts right from LRAS1 to LRAS2 (or a PPF shifts outwards), raising potential output from Y1 to Y2',
               'Rules cost time and money, so some projects are never started; fewer rules lower the cost of investment ([[B:hundreds of millions of pounds had been spent before any digging began]])',
               'More investment adds to the capital stock and raises output per hour ([[B:old machines, old software and crowded railways]])',
               'Rules can protect existing firms: removing them lets new ones in, and competition raises efficiency',
               'More homes near good jobs make labour more mobile',
               'Quicker connections to power let new factories and data centres open sooner ([[B:a connection to the electricity grid]])',
               'Some rules prevent external costs, so removing them may lower welfare even if output rises ([[B:protecting wildlife or neighbours]])',
               'Good answers explain the link from a rule to costs or entry and then to capacity'],
              ('C', 'It should get out of the way of people who do', "Using the data in the extracts and your knowledge of economics, evaluate the view that tax cuts and deregulation are the best way to improve the UK's economic performance."),
              ['Definitions: free-market and interventionist supply-side policies, productivity, LRAS',
               'Context: output per hour in the UK would have to rise by about 14% to match the average of France and Germany, and investment is the lowest of the four (Extract A)',
               'For tax cuts: higher return on investment, incentives to work, attraction of foreign firms ([[C:from 19% to 25% in 2023]])',
               'For deregulation: lower costs, faster building, more competition; costs the government little ([[C:about 0.2% larger by 2029–30]])',
               'Privatisation may raise efficiency if there is competition, but the UK has little left to sell',
               'Against: large unfunded tax cuts widen the deficit; higher interest rates may cancel the gain ([[C:Interest rates on its debt jumped]])',
               'Easier dismissal may lower training and investment further ([[C:even less reason to train them]])',
               'Some rules correct market failures, such as pollution or unsafe work ([[B:made for a reason]])',
               'Inequality: most gains from a lower top rate or lower tax on profits go to the rich',
               'Alternative: interventionist policies, such as training and infrastructure ([[B:train far more apprentices]]), though they take years and need higher taxes ([[B:Taxes are higher there]])',
               'Uncertainty about future policy may be a larger barrier than the tax rate ([[C:what the rules will be in five years\' time]])',
               'Government failure: rules are changed with each government, and new ones may be badly designed too',
               'Examples: the UK\'s tax cuts of September 2022, withdrawn within weeks; Kansas after 2012; Ireland, with low tax on profits and strong growth; the opening of Germany\'s coach market in 2013',
               'Evaluation: simpler planning and more competition are cheap and well aimed; large unfunded tax cuts are risky. A mixture with training and infrastructure is more likely to work',
               'An overall assessment of whether tax cuts and deregulation are the best way to improve the UK\'s performance'],
              'Real, checked 24 Dec 2026. Output per hour: the Conference Board, October 2026. Investment: World Bank data for 2022. Planning reform: Office for Budget Responsibility, March 2025. Productivity growth: Resolution Foundation. The Lower Thames Crossing: Kent Online. The rates of corporation tax and the events of September 2022 are from general knowledge.',
              facts='the Conference Board and the World Bank')

    f1 = chart('How much lower the price of a battery pack for electric cars was in China, 2022 and 2025 (%)', ['Than in Europe', 'Than in North America'], [('2022', [F(25), F(20)]), ('2025', [F(35), F(30)])], '% lower', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 0), (1, 0), (0, 1), (1, 1)], half=True, source='Source: International Energy Agency, 2026')
    f2 = chart('Average price of a battery pack, 2026 (US$ per kilowatt-hour of storage)', ['China', 'India', 'Europe', 'North America'], [('Price', [F(x) for x in (88, 121, 130, 145)])], 'US$ per kWh', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, half=True, show=[(0, i) for i in range(4)], source='Source: BloombergNEF, December 2026')
    T.context(IV, (1920, '03 R&D or scale to LRAS; 04 industrial policy: the 2025 P3 investigation theme, where 25s needed budget, comparative advantage and government failure weighed together'), 'AQA 2025 P3 Q33 with 2024 P2 Q04', 'The battery race', [f1, f2],
              ('How to win an industry', ["Twenty years ago most of the world's best batteries came from Japan and Korea. China's government decided that it wanted the industry. It gave cheap land and loans to dozens of firms, paid part of the price of every electric car, and allowed foreign car makers to sell in China only if they used local batteries. Many of the firms failed. The ones that lived grew very large.",
                                         "Size brought lower costs. A plant that doubles its output learns to waste less material, buys more cheaply and can afford its own scientists. Suppliers of chemicals and machines moved in next door, and engineers who left one firm took what they knew to the next. Between 2010 and 2025 the average price of a battery fell in every year but one, which helped car buyers everywhere, including in countries that make no batteries at all. More than four fifths of the world's battery-making capacity is now in China.",
                                         "It is not clear how much the policy cost. One estimate puts it at more than $200 billion. Some of the factories were never needed, and many of them now work at well below capacity. Nor is it certain that the money was the cause. China would have had a large market, cheap electricity and many engineers without it."]),
              ('Should Europe follow?', ["European governments have woken up late. In June 2026 the European Union opened a fund of €1.5 billion that lends to new battery makers without charging interest, and some governments want to add larger grants and a tariff on batteries from China. Supporters say that without such help Europe will depend on one country for a product that it needs in every car, and later in every house. An industry that has to compete from the first day with firms ten times its size will never start.",
                                       "The first attempts have not been happy ones. A Swedish company that had raised more than $10 billion from governments, banks and car makers went bankrupt in 2025, before it had learned to produce in large numbers. Critics say that ministers like to be photographed with new factories, and are slow to stop paying for old ones. If buying cheap Chinese batteries lets Europe build cheaper cars, a tariff may destroy more jobs than it saves.",
                                       "There is a third way, according to a group of economists in Brussels. They would leave the making of today's batteries to others and spend the money on research, on training engineers and on a grid that lets any firm build a plant quickly. 'We do not know what the next battery will be made of,' they write. 'We do know that somebody clever will have to invent it.'"]),
              'Using the data in Extract A (Figure 2), calculate how much higher the average price of a battery pack was in Europe than in China in 2026, as a percentage of the price in China. Give your answer to the nearest whole number.',
              calc2('48%', '(130 − 88) ÷ 88 × 100 = 47.7%', 'the right method with a slip in rounding; OR the gap divided by the price in Europe (32%); OR 148% (the price in Europe as a percentage of the price in China). The gap of $42 on its own scores 0'),
              'Explain how the data in Extract A show that support from the Chinese government may have helped its battery industry to become more competitive.',
              ['An industry is more competitive when it can sell at a lower price or a better quality than its rivals and so gains market share',
               'Figure 1: a battery pack was 25% cheaper in China than in Europe in 2022, and 35% cheaper by 2025',
               'The gap with North America also grew, from 20% to 30%, so China gained on both rivals',
               'Figure 2: in 2026 a pack cost $88 in China, against $130 in Europe and $145 in North America, which fits economies of scale in very large plants',
               'Support for land, loans and buyers let Chinese firms grow large enough to reach low costs',
               'Good answers note that the figures show prices and not the cause: cheap electricity, a large home market and spare capacity could also explain low prices in China'],
              ('B', 'Size brought lower costs', 'With the help of a diagram, explain how government support for a new industry may lead to lower prices for consumers.'),
              ['Diagram: LRAC falling as output rises from Q1 to Q2, with average cost falling from C1 to C2; or supply shifting right and the price falling; or LRAS shifting right',
               'Support (grants, loans, a guaranteed market) lets firms expand sooner than they could with their own funds ([[B:cheap land and loans]])',
               'Internal economies of scale: purchasing, technical and managerial ([[B:buys more cheaply]])',
               'External economies: suppliers and skilled workers gather in one place ([[B:moved in next door]])',
               'Learning by doing and R&D lower costs further',
               'Competition between many firms passes the lower costs on in lower prices ([[B:dozens of firms]])',
               'Good answers link the support to scale and then to price, and use the diagram for one step of the argument'],
              ('C', 'European governments have woken up late', 'Using the data in the extracts and your knowledge of economics, assess the view that governments should give financial support to new industries such as battery making.'),
              ['Definitions: industrial policy, interventionist supply-side policy, infant industry, comparative advantage',
                  "For: infant industry argument, because new firms cannot match the costs of large rivals at first ([[C:firms ten times its size]]); a pack costs 48% more in Europe than in China (Extract A)",
                  'Positive externalities: knowledge spreads to other firms ([[B:took what they knew to the next]]), and cleaner transport',
                  'Security of supply: dependence on one country is risky ([[C:depend on one country]])',
                  'Jobs, multiplier and exports in regions with old car plants',
                  'Against: the opportunity cost of grants and loans when public debt is high; a small fund ([[C:€1.5 billion]]) may be too little to close the gap',
                  'Government failure: picking losers and not stopping ([[C:slow to stop paying for old ones]]); the Swedish example',
                  'Tariffs raise costs for car makers and invite retaliation ([[C:a tariff may destroy more jobs than it saves]])',
                  'Comparative advantage: buying cheaply from China leaves resources for what Europe does better; prices have fallen in almost every year since 2010',
                  'Waste: idle plants in China ([[B:well below capacity]]); success may be due to other advantages',
                  'Alternative: support for research, skills and infrastructure that any firm can use ([[C:somebody clever will have to invent it]])',
                  'Design matters: time limits, targets, competition between firms for the money',
                  'Evaluation: support is justified where there are clear spillovers or security reasons and a plan to end it; copying a mature industry late is the weakest case',
                  "Examples: Northvolt in Sweden, bankrupt in March 2025; Airbus, which became a success after long public support; Taiwan's chip maker TSMC, founded in 1987 with state money; Concorde, which never paid for itself",
                  'An overall assessment of whether governments should give financial support to new industries such as battery making'],
              'Real, checked 24 Dec 2026: the price gaps in 2022 and 2025 and China\'s share of world capacity (over 80%) from the International Energy Agency, Global EV Outlook 2026; pack prices in 2026 from BloombergNEF\'s yearly survey, which also says that 2022 and 2026 are the only years since 2010 in which the average price rose; the EU\'s Battery Booster (€1.5 billion of interest-free loans, opened in June 2026) from electrive. The Swedish company is Northvolt, which filed for bankruptcy in Sweden in March 2025. The estimate of more than $200 billion is from general knowledge, and the economists quoted are invented.')
