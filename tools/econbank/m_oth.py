"""Methodology, individual decisions, income and wealth, and measures of performance: more multiple choice (Leith, 26 Dec 2026). Twins of the AQA questions that had none, then new ones."""
from mcfig import *

def register(B):
    method(Topic(B, 'Economic methodology and the economic problem', 'mem'))
    decisions(Topic(B, 'Individual economic decision making', 'mid'))
    income(Topic(B, 'Income and wealth distribution', 'miw'))
    measures(Topic(B, 'Measures of economic performance', 'mme'))

PPF = smooth([(0, 90), (20, 87), (40, 78), (58, 63), (72, 44), (82, 22), (86, 0)])

def method(T):
    ME, RE, SC, PP = 'Economic methodology', 'Economic activity and resources', 'Scarcity, choice and opportunity cost', 'Production possibility diagrams'
    mc, nu = T.mc, T.num
    # ---- twins of past questions
    mc(ME, (1580, 'picks the value judgement'), 'AQA 2017 P3 MCQ 01', 'Which one of the following statements is a value judgement?',
       'The state pension should rise faster than wages', ['A higher state pension raises government spending', 'In 1948 fewer people lived to the age of 80 than today', 'The state pension will rise next year', 'The state pension is paid to people of all incomes'],
       'Whether the pension should rise faster depends on what people think is fair, so no data can prove it. The other statements can be checked against facts, now or later, even if they turn out to be false.')
    f = sketch([(PPF, 'PPF', -34, -30)], 'Services', 'Goods', 'A production possibility frontier with W inside it, X and Y on it and Z outside', pts=[(36, 40, 'W'), (40, 78, 'X'), (72, 44, 'Y'), (80, 74, 'Z')])
    mc(PP, (1590, 'efficient points on a frontier'), 'AQA 2018 P3 MCQ 03', 'Figure 1 shows an economy\'s production possibility frontier. At which points are all of its resources used efficiently?',
       'X and Y only', ['W only', 'W, X and Y', 'X, Y and Z', 'Z only'],
       'Any point on the frontier uses all resources in the best way. At W more of both could be made, so resources are idle or wasted. Z cannot be reached with present resources. The diagram does not say whether X or Y is better for society.', f)
    mc(ME, (1650, 'positive statement drawn from data'), 'AQA 2019 P3 MCQ 16', 'The table shows Gini coefficients.\n\n' + tab(['Country', 2015, 2025], ['P', '0.30', '0.36'], ['Q', '0.42', '0.38']) + '\n\nWhich one of the following is a positive statement supported by the table?',
       'Incomes became more unequal in P and less unequal in Q', ['Incomes in P are now shared more unfairly than in Q', 'P ought to follow the policies of Q', 'People in Q became better off', 'The gap between rich and poor in Q is still too large'],
       'A higher Gini coefficient means more inequality, so this can be checked with the data. "Unfairly", "ought to" and "too large" are value judgements. Whether people became better off can be tested too, but the table does not show the level of income.')
    mc(ME, (1600, 'economics as a social science'), 'AQA Nov 2020 P3 MCQ 01', 'Why is it harder to test a theory in economics than in chemistry?',
       'Economists usually cannot keep all other conditions constant', ['Economists do not use data', 'Economic theories cannot be written as models', 'Economic theories contain only value judgements', 'People always behave in the same way'],
       'A chemist can repeat an experiment in a laboratory. In an economy many things change at once, and people learn and react. So economists use the assumption "other things being equal", statistics and natural experiments.')
    mc(SC, (1550, 'scarcity leads to opportunity cost'), 'AQA 2024 P3 MCQ 01', 'Why does every economic choice have an opportunity cost?',
       'Resources are scarce, so using them for one thing means giving up another', ['Resources are free, so everybody wants more of them', 'Firms aim to make as much profit as possible', 'Governments have to raise taxes to pay for services', 'People do not know the prices of all goods'],
       'If there were enough of everything, nothing would have to be given up. Scarcity means that wants are greater than the resources to meet them. Opportunity cost is the value of the best alternative that is not chosen.')
    f = sketch([(PPF, 'PPF', -34, -30)], 'Consumer goods', 'Capital goods', 'A production possibility frontier with an arrow from A inside it to B on it', pts=[(34, 36, 'A'), (58, 63, 'B')])
    mc(PP, (1610, 'move from inside to the frontier'), 'AQA 2024 P3 MCQ 03', 'In Figure 1 an economy moves from A to B. What is the most likely explanation?',
       'Unemployed resources have been put to work', ['Its labour force has grown', 'It has given up capital goods to make consumer goods', 'New technology has shifted the frontier', 'Its resources have become scarcer'],
       'A lies inside the frontier, so resources were idle or badly used. At B the economy makes more of both kinds of goods, without any opportunity cost. More workers or better technology would move the frontier itself.', f)
    f = sketch([(PPF, 'PPF', -34, -30)], 'Cars', 'Bread', 'A production possibility frontier with K high on it, L low on it, M inside and N outside', pts=[(20, 87, 'K'), (72, 44, 'L'), (40, 44, 'M'), (84, 70, 'N')])
    mc(PP, (1640, 'reads what points on the boundary mean'), 'AQA Specimen P3 MCQ 29', 'Figure 1 shows a production possibility boundary. Which statement is correct?',
       'A move from K to L means that some bread is given up for more cars', ['A move from M to L must reduce the output of bread', 'M cannot be reached with present resources', 'N can be reached if all resources are used', 'The economy uses more resources at L than at K'],
       'K and L are both on the boundary, so all resources are used at each, and more cars cost some bread. M can be reached but wastes resources. M and L have the same output of bread, so the move would bring more cars for nothing. N needs growth.', f)
    f = sketch([([(0, 80), (30, 72), (50, 60), (70, 40), (90, 0)], 'PPF', -4, -42)], 'Consumer goods (units)', 'Capital goods (units)', 'A production possibility frontier through 30 consumer and 72 capital goods, 50 and 60, and 70 and 40', guides=[(30, 72, '30', '72'), (50, 60, '50', '60'), (70, 40, '70', '40')])
    nu(PP, (1690, 'opportunity cost read from a frontier'), 'AQA Nov 2021 P3 MCQ 06', 'Figure 1 shows an economy\'s production possibility frontier. It now makes 50 units of consumer goods and 60 of capital goods.\n\nWhat is the opportunity cost of making 20 more units of consumer goods?',
       20, [12, 40, 60, 70], lambda v: '%s units of capital goods' % num(v), 'With 70 units of consumer goods it can make only 40 units of capital goods, so it gives up 60 − 40 = 20. The first 20 units, from 30 to 50, cost only 12: the opportunity cost rises, because resources are not equally good at making both.', f)
    mc(SC, (1550, 'the basic economic problem'), 'AQA AS 2023 P1 MCQ 01', 'What is the basic economic problem?',
       'How to use scarce resources when wants are unlimited', ['How to give everybody the same income', 'How to keep prices from rising', 'How to make sure that all firms earn a profit', 'How to raise enough tax to pay for public services'],
       'Every society has to decide what to produce, how and for whom, because it cannot have everything. Equal incomes, stable prices and tax are particular aims or problems, and some societies do not share them.')
    mc(PP, (1690, 'why moving along the frontier takes time'), 'AQA AS 2023 P1 MCQ 19', 'An economy on its production possibility frontier wants to make fewer cars and more hospitals. Car workers cannot easily do other jobs. What happens in the short run?',
       'Output falls inside the frontier, because some workers are idle', ['Output moves along the frontier at once', 'Output moves outside the frontier', 'The frontier shifts outwards', 'The output of cars and hospitals both rise'],
       'The frontier shows what is possible when resources are used fully. If labour is immobile, car workers lose their jobs before hospitals can use them, so for a time total output is below what is possible. Training makes the move quicker.')
    mc(SC, (1560, 'three economic questions'), 'AQA AS 2022 P1 MCQ 01', 'A country decides to make more electric buses and fewer cars. Which basic economic question does this answer?',
       'What to produce', ['For whom to produce', 'How to produce', 'When to produce', 'Whether to produce'],
       'The decision is about which goods are made. How to produce would be about the method, such as robots or workers, and for whom about who receives the goods.')
    mc(ME, (1620, 'testing a hypothesis'), 'AQA AS 2022 P1 MCQ 08', 'An economist believes that higher pay makes nurses stay longer in their jobs. What should the economist do next to follow the scientific method?',
       'Collect evidence that could show the idea to be wrong', ['Accept the idea, because it sounds sensible', 'Ask only nurses who have stayed for a long time', 'Decide how much nurses deserve to be paid', 'Tell the government to raise nurses\' pay'],
       'An idea becomes a tested theory only if it is compared with data that could contradict it. Asking only those who stayed would give a biased sample. What nurses deserve is a value judgement.')
    mc(PP, (1620, 'move along the frontier and what it costs'), 'AQA AS 2023 P2 MCQ 09', 'An economy moves along its production possibility frontier towards more capital goods. Which one of the following is most likely?',
       'Living standards are lower now but can be higher later', ['Living standards are higher both now and later', 'The output of consumer goods does not change', 'Unemployed resources are put to work', 'The frontier shifts inwards'],
       'More capital goods means fewer consumer goods today. The new machines raise what can be produced in future, so the frontier moves outwards later. This is the choice between consumption and investment.')
    # ---- new
    mc(ME, (1590, 'positive but false statement'), 'AQA 2022 P3 MCQ 01 (shape)', 'Which description fits the statement "The unemployment rate in the UK is 50%"?',
       'It is a positive statement, and it is false', ['It is a normative statement, and it is false', 'It is a normative statement, because it is an opinion', 'It is not a positive statement, because it is false', 'It is a value judgement, because it is about unemployment'],
       'Positive does not mean true: it means that the statement can be tested. This one can be compared with the official figures and turns out to be wrong. A normative statement says what ought to be.')
    mc(ME, (1690, 'value judgements in policy choice'), 'AQA 2022 P3 MCQ 01 (shape)', 'Two economists agree that a policy will cut inflation by 1 percentage point and cost 100 000 jobs. One supports it and the other does not. What is the most likely reason?',
       'They give different weight to inflation and unemployment', ['They disagree about the facts', 'One of them has made a mistake in a calculation', 'One of them does not use economic models', 'They have used different data'],
       'They agree on the effects, so the disagreement is about values: how bad unemployment is compared with inflation. Better evidence would not settle it. This is why decisions are left to elected politicians.')
    mc(RE, (1550, 'classifies a factor'), 'AQA 2023 P3 MCQ 01 (shape)', 'Which one of the following is an example of capital as a factor of production?',
       'A tractor used on a farm', ['A field used to grow wheat', 'Money in a farmer\'s bank account', 'Shares in a food company', 'The skill of a farm worker'],
       'Capital means goods that are made in order to produce other goods. Money and shares are financial assets: they can pay for capital but do not produce anything themselves. A field is land, and a worker\'s skill belongs to labour (human capital).')
    mc(RE, (1580, 'reward to a factor'), 'AQA 2023 P3 MCQ 01 (shape)', 'The reward to the factor of production called enterprise is',
       'profit', ['dividends on shares', 'interest', 'rent', 'wages'],
       'Entrepreneurs combine the other factors and take the risk. Wages go to labour, rent to land and interest to capital. If the firm fails, the reward is a loss.')
    mc(RE, (1610, 'renewable against non-renewable use'), 'Spec 4.1.1.2 (MCQ shape)', 'When is a forest being used in a sustainable way?',
       'When trees are cut no faster than new ones grow', ['When all the wood is sold at home', 'When no trees are ever cut', 'When the price of wood does not change', 'When the wood is used to make capital goods'],
       'A forest is a renewable resource, but only if it has time to renew itself. Cutting faster reduces the stock, and one day there is nothing left. Leaving it alone is sustainable too, but it is not the only way.')
    nu(SC, (1650, 'opportunity cost with a sunk and an avoidable part'), 'AQA 2023 P3 MCQ 02 (shape)', 'Priya can work on Saturday for £90, help a neighbour for £60 or rest. She values her rest at £75. She has already paid £20 for a cinema ticket that cannot be returned.\n\nWhat is the opportunity cost of going to the cinema on Saturday?',
       90, [225, 110, 20, 75, 150], P0, 'Opportunity cost is the value of the best alternative that is given up: the £90 from working. Alternatives are not added together, as she could do only one of them. The £20 has been spent whatever she does.')
    mc(SC, (1660, 'free goods and economic goods'), 'AQA 2023 P3 MCQ 02 (shape)', 'A hospital gives patients their medicines without charge. In economics these medicines are',
       'an economic good, because scarce resources are used to make them', ['a free good, because patients pay nothing', 'a free good, because everybody has a right to them', 'a public good, because the state provides them', 'not a good, because they have no price'],
       'A free good has no opportunity cost, such as air in the open. Medicines use labour, materials and research that could have made something else. Somebody pays, here the taxpayer.')
    f = sketch([(PPF, 'PPF1', -58, -40), (smooth([(0, 90), (24, 87), (48, 78), (68, 63), (82, 44), (92, 22), (96, 0)]), 'PPF2', 4, -30)], 'Cars', 'Food', 'A production possibility frontier that swings outwards along the horizontal axis only')
    mc(PP, (1660, 'one-sided shift'), 'AQA 2025 P3 MCQ 02 (shape)', 'Figure 1 shows a change in an economy\'s production possibility frontier from PPF1 to PPF2. What could have caused it?',
       'Better technology for making cars', ['A rise in the demand for cars', 'Better technology for growing food', 'More workers who can do either job', 'Unemployed car workers finding jobs'],
       'The largest possible output of cars has gone up, and that of food has not. So the change helps only car making. More workers would move both ends out, and a change in demand or in unemployment would move the economy to another point.', f)

def decisions(T):
    RU, II, BE, CA = 'Rational choice and utility', 'Imperfect information', 'Behavioural economics', 'Choice architecture and nudges'
    mc, nu = T.mc, T.num
    # ---- twins of past questions
    mc(RU, (1570, 'law of diminishing marginal utility'), 'AQA 2017 P3 MCQ 03', 'The law of diminishing marginal utility says that as a person consumes more of a good,',
       'each extra unit adds less satisfaction than the one before', ['each extra unit costs less than the one before', 'the person\'s income falls', 'total satisfaction falls with each unit', 'total satisfaction does not change'],
       'Total utility usually still rises, only by less and less. It falls only when marginal utility becomes negative. The price of the good is a different matter.')
    mc(BE, (1590, 'behavioural against traditional theory'), 'AQA 2018 P3 MCQ 10', 'Which observation supports behavioural economics more than traditional theory?',
       'People buy more soup when a sign says "limit of 12 for each customer"', ['People buy fewer flights when fares rise', 'People buy more ice cream when it is hot', 'People change to a cheaper shop when they learn of it', 'People with higher incomes buy larger cars'],
       'The sign does not change the price, the soup or anybody\'s income, so a rational buyer would ignore it. But the number 12 works as an anchor. The other reactions fit a person who tries to get the most utility.')
    mc(RU, (1720, 'total and marginal utility when the price changes'), 'AQA 2018 P3 MCQ 16', 'A rational consumer buys more tea after its price has fallen. Other things being equal, what happens to total and marginal utility from tea?',
       'Total utility rises and marginal utility falls', ['Total and marginal utility both fall', 'Total and marginal utility both rise', 'Total utility falls and marginal utility rises', 'Total utility does not change and marginal utility falls'],
       'More cups give more satisfaction in total, but the last cup adds less than the last one did before. The consumer buys until the last cup is worth just its new, lower price. Value for money and marginal utility move together.')
    mc(RU, (1580, 'example of DMU'), 'AQA 2019 P3 MCQ 07', 'Which one of the following shows diminishing marginal utility?',
       'A child enjoys the second ride at a fair less than the first', ['A child enjoys the fair more than the zoo', 'A child goes on fewer rides because the price has risen', 'A child has to wait longer for the second ride', 'A child spends all of its money at the fair'],
       'The satisfaction from one more ride is smaller than from the one before. Preferring the fair to the zoo compares two different goods, and buying less at a higher price is the law of demand, which diminishing marginal utility helps to explain.')
    mc(RU, (1600, 'condition for the highest total utility'), 'AQA Nov 2020 P3 MCQ 12', 'At a buffet with a fixed price, a rational guest eats until',
       'the marginal utility of another plate is zero', ['the average utility of a plate is highest', 'the marginal utility of a plate is highest', 'the total utility of the meal is zero', 'the value of the food is equal to the price paid'],
       'Another plate costs nothing more, so it is worth eating as long as it adds any satisfaction. When marginal utility reaches zero, total utility is at its highest. The price has been paid already and should not affect the decision.')
    mc(BE, (1580, 'identifies anchoring'), 'AQA Nov 2020 P3 MCQ 30', 'An estate agent first shows buyers a very expensive house, so that the next one seems cheap. Which bias does the agent rely on?',
       'Anchoring', ['Altruism', 'Availability bias', 'Bounded self-control', 'Social norms'],
       'People judge the second price against the first figure they have seen, although it tells them nothing about the value of the second house. Availability bias is about events that come to mind easily.')
    f = svg_plot(xmax=6, ymax=30, xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 5, 10, 15, 20, 25, 30], lines=[([(0, 0), (1, 10), (2, 18), (3, 23), (4, 25), (5, 25), (6, 22)], 'TU', (-10, 18), False)], marks_=[(1, 10, ''), (2, 18, ''), (3, 23, ''), (4, 25, ''), (5, 25, ''), (6, 22, '')], notes=[(.62, 10.6, '10'), (1.62, 18.8, '18'), (2.65, 24, '23'), (3.9, 26, '25'), (4.9, 26, '25'), (5.78, 23.4, '22')], xlabel='Number of bananas', ylabel='Total utility', alt='Total utility from 0 to 6 bananas: 0, 10, 18, 23, 25, 25, 22')
    mc(RU, (1620, 'marginal utility from a total utility figure'), 'AQA 2024 P3 MCQ 08', 'Figure 1 shows a person\'s total utility (TU) from eating bananas in a day. Which statement is correct?',
       'The marginal utility of the fifth banana is zero', ['The marginal utility of the fifth banana is 25', 'The marginal utility of the third banana is 23', 'The marginal utility of the sixth banana is 22', 'Marginal utility rises up to the fourth banana'],
       'Marginal utility is the change in total utility: 10, 8, 5, 2, 0 and −3. It falls from the start, although total utility goes on rising up to the fourth banana. The sixth makes the person worse off.', f)
    nu(RU, (1580, 'marginal utility from a table'), 'AQA Specimen P3 MCQ 03', 'The table shows a person\'s total utility from cups of tea.\n\n' + tab(['Cups', 1, 2, 3, 4, 5], ['Total', 20, 36, 48, 56, 60]) + '\n\nWhat is the marginal utility of the fourth cup?',
       8, [56, 14, 12, 4, 48], TH, 'The fourth cup raises total utility from 48 to 56, so it adds 8. Dividing 56 by 4 gives average utility, 14.')
    mc(BE, (1590, 'what each approach assumes'), 'AQA Specimen P3 MCQ 20', 'Unlike traditional theory, behavioural economists assume that',
       'people use rules of thumb and are swayed by the way choices are presented', ['people always choose what gives them the most utility', 'people always have full information', 'people never respond to prices', 'people have unlimited wants'],
       'Behavioural economists do not claim that prices do not matter. They add insights from psychology: limits to thinking and self-control, habits, and concern for others and for what others do.')
    # ---- new
    nu(RU, (1690, 'where to stop, from marginal utility in money'), 'AQA 2022 P3 MCQ 02 (shape)', 'A person values the first slice of cake at £4.00, and each further slice at £0.80 less than the one before. A slice costs £2.00.\n\nHow many slices does a rational person buy?',
       3, [2, 4, 5, 1], TH, 'The slices are worth £4.00, £3.20, £2.40 and £1.60. The third is worth more than its price and the fourth less, so the person stops at three. Consumer surplus is 2.00 + 1.20 + 0.40 = £3.60.')
    mc(RU, (1590, 'thinking at the margin'), 'AQA 2022 P3 MCQ 02 (shape)', 'Which decision is an example of thinking at the margin?',
       'Deciding whether to study for one more hour', ['Choosing a job for life', 'Deciding whether to eat at all', 'Doing the same as last year', 'Adding up all the money spent this year'],
       'A marginal decision compares the benefit of a little more with its cost. Most everyday choices are like this. Traditional theory assumes that people go on until marginal benefit equals marginal cost.')
    mc(II, (1580, 'example of asymmetric information'), 'AQA 2023 P3 MCQ 10 (shape)', 'In which situation does the buyer know more than the seller?',
       'A person who drives badly buys car insurance', ['A person buys a used laptop from a stranger', 'A patient buys treatment that a dentist recommends', 'A person buys fruit at a market', 'A tourist buys a ring from a jeweller'],
       'The driver knows about their own driving, and the insurer has to guess. In the others the seller knows more (laptop, dentist, jeweller) or both can see the quality (fruit).')
    mc(II, (1660, 'policy matched to information gap'), 'AQA 2023 P3 MCQ 10 (shape)', 'Many people choose energy tariffs that are not the cheapest for them, because comparing them takes hours. Which measure deals most directly with this?',
       'A rule that all tariffs are shown as a yearly cost for a typical home', ['A lower tax on energy', 'A rule that each firm offers more tariffs', 'More advertising by energy firms', 'A higher tax on the profits of energy firms'],
       'The information exists but is too hard to use. One simple figure lets people compare quickly. More tariffs would make the choice harder still, and taxes do not help anyone to find the best offer.')
    mc(II, (1720, 'signalling'), 'AQA 2023 P3 MCQ 10 (shape)', 'Employers pay more to graduates even for jobs that have nothing to do with their degree. Which explanation is based on asymmetric information?',
       'The degree shows employers that the person is able and works hard', ['Graduates have a stronger trade union', 'Graduates learn skills that the job needs', 'Fewer people want to do jobs for graduates', 'Graduates pay a higher rate of tax'],
       'Employers cannot see how able an applicant is, so they use the degree as a signal. If this is the whole story, university raises the person\'s wage but not their productivity. Skills that the job needs would be human capital, a different explanation.')
    mc(BE, (1590, 'identifies availability bias'), 'AQA 2025 P3 MCQ 04 (shape)', 'After seeing news of a lottery winner, many more people buy tickets. The chance of winning has not changed. Which bias explains this?',
       'Availability bias', ['Altruism', 'Anchoring', 'Default choice', 'The sunk cost fallacy'],
       'People judge how likely something is by how easily an example comes to mind. Winners are in the news and the millions of losers are not. An anchor would be a number that pulls people\'s estimates towards it.')
    mc(BE, (1640, 'bounded self-control'), 'AQA 2025 P3 MCQ 04 (shape)', 'A shopper leaves the bank card at home in order not to spend too much. What does this suggest?',
       'The shopper knows that their self-control is limited', ['The shopper has full information about prices', 'The shopper is maximising utility at every moment', 'The shopper is influenced by a social norm', 'The shopper does not understand opportunity cost'],
       'A fully rational person would simply not buy too much. This shopper expects to give in to temptation and so removes the choice in advance: bounded self-control. Savings plans that lock money away work in the same way.')
    mc(BE, (1690, 'fairness against self-interest'), 'AQA 2025 P3 MCQ 04 (shape)', 'In a survey most people say that they would refuse a pay rise of 2% if colleagues in the same job got 6%. Why is this hard to explain with traditional theory?',
       'A person who cares only about their own income would accept any rise', ['A rise of 2% is always worth less than nothing', 'Traditional theory says that wages never rise', 'The people do not know what their colleagues earn', 'Marginal utility rises with income'],
       'Traditional theory assumes that people act in their own interest, so more is better. In fact many care about fairness and are ready to give something up for it. Employers know this and avoid cutting or raising pay unequally.')
    mc(CA, (1580, 'default choice'), 'AQA 2024 P3 MCQ 02 (shape)', 'A printer at a university prints on both sides unless a student changes the setting. This is an example of',
       'a default choice', ['a ban', 'a financial incentive', 'a mandated choice', 'a restricted choice'],
       'Nothing is forbidden, and printing on one side is only a click away, but most people stay with the setting they find. In a mandated choice they would have to pick one of the two before printing.')
    mc(CA, (1610, 'names framing from a label'), 'AQA 2024 P3 MCQ 02 (shape)', 'A pack of mince is labelled "80% lean" and not "20% fat". What does the seller rely on?',
       'Framing', ['Altruism', 'Asymmetric information', 'Bounded self-control', 'Diminishing marginal utility'],
       'Both labels give the same facts, so a rational buyer would treat them alike. But people respond to the way in which information is put. It is not asymmetric information, as nothing is hidden.')
    mc(CA, (1700, 'nudge against tax in effect'), 'AQA 2023 P3 MCQ 05 (shape)', 'Why might a government prefer a nudge to a tax as a way to reduce the use of plastic cups?',
       'It leaves people free to choose and costs little', ['It is certain to have a larger effect', 'It raises more revenue', 'It makes producers pay the external cost', 'It works only on people who are fully rational'],
       'Nudges are cheap and popular but often have small effects. A tax changes the price, brings in revenue and makes people count the external cost, but it takes more from those with low incomes. Governments often use both.')
    nu(CA, (1660, 'evaluates a trial with a control group'), 'AQA 2023 P3 MCQ 05 (shape)', 'A council sends a letter to 5 000 households to encourage recycling. In this group the share that recycles rises from 40% to 52%. Among similar households without a letter it rises from 40% to 45%.\n\nHow many more households recycle because of the letter?',
       350, [600, 250, 2600, 850, 2250], TH, 'Without the letter the share would probably have risen by 5 points as well. So the letter explains 12 − 5 = 7 points, and 7% of 5 000 is 350. Counting everything that changed would give 600. This is why trials need a group for comparison.')

def income(T):
    IW, LG, PO, RD = 'Income, wealth and equity', 'Lorenz curve and Gini coefficient', 'Poverty', 'Redistribution policies'
    mc, nu = T.mc, T.num
    # ---- twins of past questions
    mc(LG, (1580, 'extreme values of the Gini coefficient'), 'AQA 2017 P3 MCQ 11', 'The Gini coefficient for wealth in a country moves close to 1. This means that',
       'almost all wealth is owned by very few people', ['almost all people own the same amount', 'almost all wealth is owned by the government', 'the country is one of the richest in the world', 'the Lorenz curve is close to the line of equality'],
       'The coefficient runs from 0 (all equal) to 1 (one person has everything). It says nothing about how rich the country is. A Lorenz curve close to the line of equality would give a value close to 0.')
    mc(PO, (1610, 'policy with an immediate effect'), 'AQA 2018 P3 MCQ 22', 'Which policy would reduce poverty most quickly?',
       'A higher benefit for families with low incomes', ['A lower rate of corporation tax', 'Better nursery education', 'More apprenticeships for school leavers', 'New roads to regions with few jobs'],
       'Benefits raise the income of poor families as soon as they are paid. The others may do more in the long run, by raising earnings and creating jobs, but take years. Benefits can weaken the incentive to work, which is the usual argument against relying on them alone.')
    mc(RD, (1640, 'change that narrows inequality'), 'AQA 2019 P3 MCQ 14', 'Other things being equal, which change would make incomes after tax and benefits more equal?',
       'Income tax thresholds for low earners go up, paid for by a higher top rate', ['A tax of the same sum on every adult replaces income tax', 'House prices rise faster than wages', 'State benefits rise more slowly than wages', 'VAT is raised and income tax is cut by the same amount'],
       'Low earners pay less and high earners more. A tax of the same sum for all and VAT both take a larger share of low incomes. When benefits lag behind wages, those who live on them fall behind.')
    mc(IW, (1690, 'equality against equity in a table'), 'AQA Nov 2020 P3 MCQ 05', 'The table shows the share of income received by the poorest and the richest tenth in two countries.\n\n' + tab(['Country', 'Poorest', 'Richest'], ['A', '4%', '20%'], ['B', '2%', '32%']) + '\n\nWhich one of the following can be concluded from the table?',
       'Income is shared more equally in A than in B', ['Income is shared more equitably in A than in B', 'The poorest tenth in A have a higher income than in B', 'B has a higher average income than A', 'There is no poverty in A'],
       'The richest tenth get 5 times as much as the poorest in A and 16 times as much in B. This is about equality. Equity is about fairness and needs a value judgement. Shares do not tell us how large incomes are: 2% of a very large total may be more than 4% of a small one.')
    mc(RD, (1690, 'inequality at stages of tax and benefits'), 'AQA 2024 P3 MCQ 05', 'The table shows how many times larger the income of the richest fifth of households is than that of the poorest fifth.\n\n' + tab(['Income', 'Ratio', 'Change'], ['Earned', '12', ''], ['+ benefits', '6', '-6'], ['- direct tax', '5', '-1'], ['- indirect tax', '6', '+1']) + '\n\nWhich one of the following is correct?',
       'Benefits reduce inequality more than direct taxes do', ['Direct taxes reduce inequality more than benefits do', 'Indirect taxes make incomes more equal', 'The richest fifth receive more in benefits than they pay in tax', 'Taxes and benefits together make incomes more unequal'],
       'Cash benefits halve the ratio, from 12 to 6. Direct taxes are progressive and lower it by 1. Indirect taxes are regressive and raise it again. In total it falls from 12 to 6.')
    mc(LG, (1650, 'Gini and the Lorenz curve'), 'AQA Specimen P3 MCQ 07', 'A country\'s Gini coefficient for income falls. What has happened to its Lorenz curve?',
       'It has moved closer to the line of equality', ['It has become longer', 'It has moved further from the line of equality', 'It has moved above the line of equality', 'It has not changed, but average income has risen'],
       'The coefficient is the area between the line of equality and the curve, divided by the whole area under the line. If it falls, this area is smaller, so incomes are more equal. The curve can never lie above the line.')
    nu(IW, (1650, 'mean and median of incomes'), 'AQA AS 2023 P1 MCQ 06', 'Seven households have these yearly incomes, in thousand pounds: 14, 18, 22, 26, 30, 40 and 95.\n\nBy how much is the mean above the median?',
       9, [35, 26, 4, 13, 0], lambda v: 'It is not above the median' if v == 0 else '£%s 000' % num(v), 'The mean is 245 ÷ 7 = £35 000 and the median, the middle value, £26 000. The difference is £9 000. One very high income pulls up the mean and not the median, so the median is a better guide to a typical household.')
    # ---- new
    mc(IW, (1560, 'flow against stock'), 'AQA 2022 P3 MCQ 11 (shape)', 'Which one of the following is part of a household\'s income?',
       'Rent received from a flat that it owns', ['The value of a flat that it owns', 'The balance of its savings account', 'Its shares in a bank', 'A painting that it has inherited'],
       'Income is a flow over a period; wealth is a stock at a point in time. The flat, the savings, the shares and the painting are wealth. Wealth can bring income, such as rent, interest or dividends, and this is one reason why inequality lasts.')
    mc(IW, (1660, 'causes of wealth inequality'), 'AQA 2022 P3 MCQ 11 (shape)', 'House prices rise by 60% while wages rise by 20%. How is this most likely to affect inequality?',
       'Wealth becomes more unequal between owners and tenants', ['Income becomes more equal, as tenants earn more', 'Wealth becomes more equal, as houses are owned by many', 'Wealth is not affected, as houses are not wealth', 'Wealth becomes more unequal between men and women only'],
       'Owners gain wealth without doing anything, and tenants find it harder to buy. The gap is passed on to the next generation by inheritance. Compared with shares, houses are owned by many people, but a third or more of households own none.')
    mc(IW, (1590, 'horizontal and vertical equity'), 'Spec 4.1.7.3 (MCQ shape)', 'A government believes that people who earn more should pay a larger share of their income in tax. This belief is about',
       'vertical equity', ['allocative efficiency', 'horizontal equity', 'productive efficiency', 'the free-rider problem'],
       'Vertical equity means treating people in different positions differently, in a way that is seen as fair. Horizontal equity means treating people in the same position in the same way. Both rest on value judgements.')
    nu(LG, (1610, 'reads a share from Lorenz data'), 'AQA 2023 P3 MCQ 03 (shape)', 'The table gives points on a country\'s Lorenz curve (cumulative %).\n\n' + tab(['Households', 20, 40, 60, 80, 100], ['Income', 6, 18, 35, 58, 100]) + '\n\nHow many times as much income does the richest fifth receive as the poorest fifth?',
       7, [16.7, 9.7, 1.7, 3.8, 6], lambda v: '%s times' % num(v), 'The richest fifth receive 100 − 58 = 42% and the poorest 6%, so the ratio is 42 ÷ 6 = 7. The figures are cumulative, so 100 and 58 are not themselves the shares of a fifth.')
    mc(LG, (1740, 'same Gini, different curves'), 'AQA 2023 P3 MCQ 03 (shape)', 'Two countries have the same Gini coefficient, but their Lorenz curves cross. What does this show?',
       'Inequality differs in kind: one may have poorer poor and the other richer rich', ['Average income must be the same in both countries', 'Incomes must be shared in exactly the same way', 'One of the coefficients must be wrong', 'The country with the higher curve at the left has more poverty'],
       'The coefficient sums up the whole curve in one number. The same area can come from different shapes. For policy it matters whether the gap is mainly at the bottom or at the top, so other measures are needed too.')
    mc(PO, (1650, 'relative poverty when all incomes grow'), 'AQA 2023 P3 MCQ 27 (shape)', 'In a year of fast growth the incomes of the poorest rise by 2% in real terms, and the median rises by 6%. What happens to poverty?',
       'Absolute poverty falls and relative poverty may rise', ['Absolute and relative poverty both fall', 'Absolute poverty rises and relative poverty falls', 'Absolute and relative poverty both rise', 'Neither changes, as all incomes have grown'],
       'The poorest can buy more than before, so fewer lack basic needs. But the relative poverty line is a share of the median and has risen faster than their incomes. Which measure matters more is a value judgement.')
    mc(PO, (1640, 'cause of poverty in a table of causes'), 'AQA 2023 P3 MCQ 27 (shape)', 'Why may parents of young children be at greater risk of poverty?',
       'Childcare costs money or keeps a parent from working', ['Children are counted as income', 'Families with children pay no tax', 'Parents are always less productive at work', 'The poverty line is lower for larger families'],
       'A family with children has higher needs and often less time for paid work. That is why the poverty line is adjusted for the size of the household, and why child benefits and free childcare are used against poverty.')
    mc(PO, (1690, 'poverty trap'), 'AQA 2023 P3 MCQ 27 (shape)', 'What is meant by the poverty trap?',
       'People gain little from earning more, because benefits are withdrawn and tax begins', ['People are poor because they have borrowed too much', 'People cannot move, because house prices are too high', 'People lose their jobs when the minimum wage rises', 'People with high incomes pay tax at the highest rate'],
       'If each extra £1 brings only 30p after tax and lost benefits, there is little reason to work more. Withdrawing benefits more slowly softens the trap, but more people then receive them, which costs more.')
    mc(RD, (1650, 'universal against means-tested benefits'), 'AQA 2025 P3 MCQ 13 (shape)', 'What is an advantage of a benefit that is paid to every family with children, and not only to poor ones?',
       'Nobody who needs it misses out, and earning more does not reduce it', ['It costs the government less', 'It gives the largest payments to the poorest families', 'It reduces inequality more for each pound spent', 'It has no opportunity cost'],
       'Some poor families do not claim means-tested benefits, because of long forms or shame, and such benefits create a poverty trap. A universal benefit avoids both, but much of the money goes to families that do not need it.')
    mc(RD, (1690, 'pre-distribution against redistribution'), 'AQA 2025 P3 MCQ 13 (shape)', 'Which policy aims to make incomes more equal before taxes and benefits?',
       'Free training for workers with low skills', ['A higher top rate of income tax', 'A higher state pension', 'Lower VAT on food', 'Payments for heating to poor households'],
       'Training raises what low-skilled workers can earn, so the market itself produces a more equal result. The others change incomes, or what people can buy, after the market has shared them out.')

def measures(T):
    EI, IX, IF, NI, CC = 'Economic indicators', 'Index numbers', 'Measuring inflation', 'National income and living standards', 'Comparing countries'
    mc, nu = T.mc, T.num
    # ---- twins of past questions
    nu(IX, (1690, 'changes the base year'), 'AQA 2017 P3 MCQ 14', 'The table shows an index of real GDP.\n\n' + tab(['Year', 2010, 2015, 2020, 2025], ['Index', 100, 112, 125, 140]) + '\n\nIf the base year is changed to 2020, what is the index for 2025?',
       112, [115, 140, 125, 89.3, 120], N1, '140 ÷ 125 × 100 = 112. Real GDP grew by 12% between 2020 and 2025, whichever year is the base. The difference of 15 index points is not a percentage, because the index for 2020 was 125.')
    mc(EI, (1660, 'reads several indicators at once'), 'AQA 2017 P3 MCQ 15', 'The table shows an economy.\n\n' + tab(['Year', 1, 2], ['Growth %', '2.4', '1.1'], ['CPI rise %', '3.0', '1.8'], ['Trade £bn', '-20', '-12']) + '\n\nWhich one of the following is correct?',
       'In year 2 output, prices and the trade balance all rose', ['In year 2 output and prices both fell', 'In year 2 output rose, prices fell and the trade balance worsened', 'In year 2 the country had a trade surplus', 'In year 2 nominal GDP must have fallen'],
       'Growth of 1.1% is still a rise in output, and inflation of 1.8% a rise in prices, only slower ones than in year 1. A trade balance of −12 is higher than −20: the deficit became smaller, but it is still a deficit.')
    mc(EI, (1590, 'how the ILO measure is found'), 'AQA 2017 P3 MCQ 17', 'How is the main measure of unemployment in the UK (the ILO measure) worked out?',
       'From a survey that asks people whether they are looking for work', ['From tax records of people who have no income', 'From the number of people who claim benefits', 'From the number of vacancies that firms report', 'From the population of working age less the number in work'],
       'The Labour Force Survey counts people without a job who have looked for one in the past four weeks and can start within two. The claimant count uses benefits and misses many. People who do not look for work are inactive and not unemployed.')
    mc(CC, (1620, 'interprets an HDI value'), 'AQA 2017 P3 MCQ 26', 'A country has a Human Development Index of 0.93. What does this suggest?',
       'Its people have high incomes, long lives and many years of schooling', ['93% of its people can read', 'Its income is shared almost equally', 'Its economy grew by 93% in a generation', 'Its people have 93% of the income of the richest country'],
       'The index runs from 0 to 1 and combines health, education and income per head. A value above 0.8 counts as very high. It says nothing about how income is shared: that would be the Gini coefficient.')
    mc(IF, (1650, 'inflation from CPI values'), 'AQA 2017 P3 MCQ 27', 'The table shows a consumer price index.\n\n' + tab(['Year', 1, 2, 3, 4], ['CPI', 100, 105, 109, 109]) + '\n\nWhich one of the following is correct?',
       'Prices rose by 9% in total from year 1 to year 4', ['Inflation was the same in years 2 and 3', 'Prices fell in year 4', 'Inflation was 9% in year 3', 'Prices were highest in year 2'],
       'From 100 to 109 is a rise of 9%. Inflation was 5.0% in year 2, 4 ÷ 105 = 3.8% in year 3 and zero in year 4. Zero inflation means that prices stay where they are, and not that they fall.')
    mc(NI, (1690, 'what nominal GDP per head cannot show'), 'AQA 2019 P3 MCQ 24', 'A country\'s nominal GDP per head rose by 4% in a year. Which further information is needed to find out whether the average person could buy more?',
       'The rate of inflation', ['The exchange rate', 'The growth of the population', 'The rate of unemployment', 'The size of the budget deficit'],
       'If prices rose by 4% or more, real GDP per head did not rise. Population growth is already taken into account, because the figure is per head. The exchange rate matters for comparisons with other countries.')
    nu(IX, (1650, 'value from an index'), 'AQA 2019 P3 MCQ 30', 'A country\'s exports were worth £80 billion in the base year. The index of exports is now 135.\n\nHow much are exports worth now?',
       108, [115, 135, 59.3, 28, 215], BN, 'An index of 135 means 35% more than in the base year: 80 × 1.35 = £108 billion. The rise is £28 billion. Adding 35 to 80 treats index points as pounds.')
    nu(EI, (1650, 'nominal growth from real growth and inflation'), 'AQA Nov 2020 P3 MCQ 03', 'The table shows a country.\n\n' + tab(['Year', 1, 2, 3], ['Real GDP %', '2.0', '-1.0', '3.0'], ['Inflation %', '3.0', '4.0', '1.5']) + '\n\nThe first row shows the growth of real GDP. In which year did nominal GDP grow fastest, and by about how much?',
       1, [2, 3, 0], lambda v: {1: 'Year 1, by about 5.0%', 2: 'Year 2, by about 4.0%', 3: 'Year 3, by about 3.0%', 0: 'Year 1, by about 1.0%'}[int(v)], 'Nominal growth is roughly real growth plus inflation: 5.0% in year 1, 3.0% in year 2 and 4.5% in year 3. In year 2 nominal GDP rose although output fell.')
    nu(IF, (1690, 'weighted price index'), 'AQA Nov 2020 P3 MCQ 22', 'The table shows how a price index is made up.\n\n' + tab(['Group', 'Weight', 'Price rise'], ['Food', '20%', '10%'], ['Housing', '30%', '6%'], ['Other', '50%', '2%']) + '\n\nWhat is the rate of inflation?',
       4.8, [6, 18, 3.8, 5.2, 9], PC1, '0.2 × 10 + 0.3 × 6 + 0.5 × 2 = 2.0 + 1.8 + 1.0 = 4.8%. The simple average of the three rises, 6%, would give food the same importance as everything in the largest group.')
    nu(IX, (1690, 'growth between years from an index'), 'AQA 2024 P3 MCQ 27', 'The table shows an index of real GDP.\n\n' + tab(['Year', 1, 2, 3, 4], ['Index', 100, 110, 121, 130]) + '\n\nIn which year did the economy grow at the lowest percentage rate?',
       4, [2, 3, 0], lambda v: 'Years 2 and 3 were equally low' if v == 0 else 'Year %d' % int(v), 'Year 2: 10%. Year 3: 11 ÷ 110 = 10%. Year 4: 9 ÷ 121 = 7.4%. Years 2 and 3 have the same rate, although the index rose by 10 points in one and by 11 in the other.')
    mc(IF, (1590, 'finds disinflation'), 'AQA 2024 P3 MCQ 28', 'The table shows inflation in four countries.\n\n' + tab(['Country', 'Year 1', 'Year 2'], ['A', '2%', '4%'], ['B', '6%', '3%'], ['C', '1%', '-1%'], ['D', '3%', '3%']) + '\n\nWhich country had disinflation, but no deflation, in year 2?',
       'B', ['A', 'C', 'D'],
       'Disinflation is a fall in the rate of inflation while prices still rise: from 6% to 3% in B. In C prices fell by 1%, which is deflation. In D inflation did not change and in A it rose.')
    mc(NI, (1690, 'real GDP per head from indices'), 'AQA Specimen P3 MCQ 27', 'The table shows index numbers for a country.\n\n' + tab(['Year', 1, 2], ['Nominal GDP', 100, 121], ['Prices', 100, 110], ['Population', 100, 110]) + '\n\nWhat happened to real GDP per head?',
       'It did not change', ['It fell by 10%', 'It rose by 1%', 'It rose by 10%', 'It rose by 21%'],
       'Real GDP: 121 ÷ 110 × 100 = 110, a rise of 10%. The population also grew by 10%, so real GDP per head is 110 ÷ 110 = 100, as before. All of the growth was needed for prices and for more people.')
    mc(CC, (1690, 'income rank against HDI rank'), 'AQA Nov 2021 P3 MCQ 05', 'The table shows two countries.\n\n' + tab(['Country', 'GDP per head', 'HDI'], ['P', '$52 000', '0.82'], ['Q', '$31 000', '0.88']) + '\n\nWhich one of the following is the best explanation?',
       'People in Q live longer or have more years of schooling', ['Income is shared more equally in P', 'P has a larger population than Q', 'People in Q work longer hours', 'Prices are higher in Q than in P'],
       'The index includes income, where P is ahead. So Q must do better in health or education or both. Inequality, hours of work and the size of the population are not parts of the basic index.')
    nu(IX, (1690, 'raises a payment in line with an index'), 'AQA Nov 2021 P3 MCQ 28', 'A pension of £180 a week is raised in line with a price index. The index goes from 120 to 126.\n\nWhat is the new pension?',
       189, [186, 226.8, 190.8, 171.4, 183], P0, 'The index rises by 6 ÷ 120 = 5%, and 180 × 1.05 = £189. Adding the 6 points as pounds gives £186, and raising the pension by 6% gives £190.80.')
    mc(CC, (1610, 'reason for a rising HDI'), 'AQA 2022 P3 MCQ 29', 'A country\'s Human Development Index rises, although its real income per head does not change. What could explain this?',
       'Children stay at school for longer', ['Fewer people are in relative poverty', 'Inflation has fallen', 'More people are in work', 'The air has become cleaner'],
       'The index is made up of life expectancy, years of schooling and income per head. With income unchanged, health or education must have improved. The other changes may be good for people, but they are not in the index themselves.')
    mc(NI, (1590, 'why nominal income misleads'), 'AQA 2023 P3 MCQ 04', 'Average pay in a country doubled in twenty years. Why might workers still not be better off?',
       'Prices may have doubled as well', ['Output may have doubled as well', 'The number of workers may have fallen', 'Pay may have risen in every industry', 'The exchange rate may have stayed the same'],
       'Doubled pay is a nominal figure. If prices doubled too, real pay is what it was. To compare living standards over time, incomes have to be adjusted for inflation.')
    mc(EI, (1690, 'quarterly pattern in two series'), 'AQA 2025 P3 MCQ 16', 'The table shows a price index and the unemployment rate in four quarters.\n\n' + tab(['Quarter', 1, 2, 3, 4], ['Prices', '100.0', '102.0', '103.0', '103.5'], ['Jobless %', '4.0', '4.4', '4.9', '5.3']) + '\n\nWhich statement is supported by the table?',
       'Prices rose more slowly each quarter as unemployment rose', ['Prices fell as unemployment rose', 'Prices rose faster as unemployment rose', 'Inflation and unemployment rose together', 'Unemployment rose because prices rose'],
       'Prices rose by 2.0%, 1.0% and 0.5%, so inflation slowed while unemployment went up. This fits the short-run Phillips curve. The index itself never fell, and two series that move together do not prove that one causes the other.')
    mc(IF, (1560, 'what the CPI measures'), 'AQA AS 2023 P2 MCQ 03', 'The consumer price index measures changes in',
       'the average price of the goods and services that households typically buy', ['the average price of all goods made in the country', 'the cost of living of every single household', 'the prices of raw materials used by firms', 'the total amount that households spend'],
       'It follows a basket of goods and services, weighted by how much households spend on each. A household that buys other things has a different rate of inflation. It includes imports that consumers buy but not machines bought by firms.')
    nu(EI, (1650, 'real GDP from nominal GDP and a price index'), 'AQA AS 2023 P2 MCQ 12', 'The table shows a country (year 1 is the base year for prices).\n\n' + tab(['Year', 1, 2], ['GDP (£bn)', 400, 441], ['Price index', 100, 105]) + '\n\nBy how much did real GDP grow?',
       5, [10.25, 5.25, 41, 10, -5], lambda v: SP1(v) if float(v) != 10.25 else '+10.3%', 'Real GDP in year 2 is 441 ÷ 1.05 = £420 billion. From 400 to 420 is a rise of 5%. Nominal GDP grew by 10.3%, about half of it because of higher prices.')
    mc(EI, (1570, 'chooses an indicator'), 'AQA AS 2022 P2 MCQ 03', 'Which indicator would best show whether a country is meeting the objective of price stability?',
       'The yearly change in the consumer price index', ['The average level of wages', 'The balance on the current account', 'The level of Bank Rate', 'The yearly change in real GDP'],
       'Price stability means low and steady inflation, in the UK 2% a year measured by the CPI. Bank Rate is an instrument that is used to reach it.')
    nu(IX, (1590, 'percentage change between two index numbers'), 'AQA AS 2022 P2 MCQ 07', 'An index of productivity rises from 96 to 108.\n\nBy how much has productivity risen?',
       12.5, [12, 8, 11.1, 4, 108], PC1, '12 ÷ 96 = 12.5%. The rise is 12 index points, which would be 12% only if the index had started at 100.')
    mc(NI, (1620, 'GDP leaves things out'), 'AQA AS 2022 P2 MCQ 08', 'Real GDP per head rises, but surveys show that people feel worse off. Which change could explain this?',
       'People work longer hours and breathe dirtier air', ['Prices have fallen', 'More goods can be bought with an hour\'s work', 'The population has fallen', 'Unpaid work at home is now counted in GDP'],
       'GDP counts what is produced and not the leisure given up or the damage done. It also hides how income is shared. The other changes would not make people worse off, or would only change the figures.')
    f = svg_plot(xmax=6, ymax=6, xticks=[1, 2, 3, 4, 5], yticks=[0, 1, 2, 3, 4, 5, 6], lines=[([(1, 2), (2, 5), (3, 3), (4, 1), (5, 2)], 'Inflation', (4, -6), False)], marks_=[(1, 2, ''), (2, 5, ''), (3, 3, ''), (4, 1, ''), (5, 2, '')], xlabel='Year', ylabel='Inflation (%)', alt='Inflation in five years: 2%, 5%, 3%, 1%, 2%')
    mc(IF, (1600, 'reads a graph of the rate and not the level'), 'AQA AS 2018 P2 MCQ 17', 'Figure 1 shows the rate of inflation in a country. In which year was the price level highest?',
       'Year 5', ['Year 1', 'Year 2', 'Year 4'],
       'Inflation was above zero in every year, so prices went on rising all the time and were highest at the end. In year 2 they rose fastest, and in year 4 slowest. The curve shows the rate of change and not the level.', f)
    # ---- new
    nu(IF, (1700, 'real pay from two indices'), 'AQA 2023 P3 MCQ 04 (shape)', 'A teacher\'s pay rises from £32 000 to £36 000 in three years. Over the same time the consumer price index rises from 120 to 138.\n\nTo one decimal place, how has the teacher\'s real pay changed?',
       -2.2, [12.5, -2.5, -5.5, 15, 2.2], SP1, 'Pay rose by a factor of 36 ÷ 32 = 1.125 and prices by 138 ÷ 120 = 1.15. Real pay changed by 1.125 ÷ 1.15 = 0.978, a fall of 2.2%. Taking one percentage from the other gives −2.5%, which is only an approximation.')
    mc(CC, (1650, 'PPP in comparisons'), 'AQA 2024 P3 MCQ 28 (shape)', 'Haircuts and rents are much cheaper in India than in the UK. If incomes are compared at market exchange rates, living standards in India will seem',
       'lower than they really are', ['equal to those in the UK', 'higher than they really are', 'the same as at purchasing power parity', 'to change with the size of the population'],
       'A pound changed into rupees buys more in India than at home. Market rates miss this, because services such as haircuts are not traded. At purchasing power parity Indian incomes are worth about three to four times as much.')
