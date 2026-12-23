"""Individual economic decision making (spec 4.1.2.1 to 4.1.2.4).

Real shapes: Nov 2021 P3 MCQ 11 and 13, 2022 P3 MCQ 2 and 21, 2023 P3 MCQ 7, 2025 P3 MCQ 1, and the Paper 1 essays on rules of
thumb and behavioural policy (2019 Q09 and Q10), rational choice (Nov 2021 Q12) and information failure and nudges (2024 Q09 and
Q10). The equi-marginal principle is not required and is not used. The February mock bank already has the obesity context."""
from topic import *

RU, II, BI, NU = ('Rational choice and utility', 'Imperfect information', 'Behavioural economics', 'Choice architecture and nudges')
def line(pts, lab): return (pts, lab)

def register(B):
    T = Topic(B, 'Individual economic decision making', 'bd')

    # =============================== RATIONAL CHOICE ===============================
    T.mc(RU, (1550, 'assumption of rational choice'), 'Spec 4.1.2.1 (MCQ shape)', 'Traditional economic theory assumes that a rational consumer aims to', 'maximise utility', ['help other people', 'maximise total spending', 'minimise the time spent shopping', 'spend the same on every good'],
         'Utility is the satisfaction that a person gets from consuming goods and services. A rational consumer chooses what gives the most of it, given income and prices. Behavioural economists question whether real people do this.')
    T.mc(RU, (1580, 'diminishing marginal utility'), 'AQA 2022 P3 MCQ 21 (shape)', 'After a long walk Dana enjoys the first glass of water very much, the second a little less and the third hardly at all. What does this show?', 'Diminishing marginal utility', ['Diminishing returns to a factor', 'Falling total utility', 'Irrational behaviour', 'Price elastic demand'],
         'The extra satisfaction from each glass is smaller than from the one before. Total utility is still rising, since even the third glass adds a little. Diminishing returns are about production: extra workers with fixed capital.')
    f = sketch([([(8, 84), (80, 12)], 'MU', 6, 4)], 'Number of apples eaten in a week', 'Marginal utility', 'Marginal utility of apples: a falling straight line that crosses zero at 6 apples; at 3 apples it is positive and at 8 negative', guides=[(32, 60, '3', ''), (56, 36, '6', '0'), (72, 20, '8', '')], pts=[], notes=[])
    T.mc(RU, (1650, '2022 P3 Q21 twin'), 'AQA 2022 P3 MCQ 21', 'Figure 1 shows a person\'s marginal utility from apples. The dashed line marked 0 shows where marginal utility is zero.\n\nAt which quantity is the person\'s total utility from apples greatest?', '6', ['0', '3', '8'],
         'As long as marginal utility is positive, another apple adds to total utility. After the sixth it is negative, so more apples reduce the total. At 3 apples marginal utility is higher, but the total is still rising.', f)
    T.num(RU, (1630, 'marginal from total utility'), 'AQA 2022 P3 MCQ 21 (shape)', 'The table shows a person\'s total utility from films watched in a week.\n\n' + tab(['Films', '1', '2', '3', '4', '5'], ['Total utility', '20', '34', '43', '47', '46']) + '\n\nWhat is the marginal utility of the third film?', 9, [43, F(43, 3), 4, 14, 11], lambda v: num(v) if v == int(v) else fmt(v, 1),
          'Marginal utility is the change in total utility: 43 − 34 = 9. Dividing 43 by 3 gives the average. The fifth film has a marginal utility of −1: the person would have been happier without it.')
    T.mc(RU, (1680, 'separates total from marginal'), 'AQA 2022 P3 MCQ 21 (shape)', 'A person\'s marginal utility from a good is falling but still above zero. What is happening to total utility as more is consumed?', 'It is rising more and more slowly', ['It is falling', 'It is rising more and more quickly', 'It is at its maximum', 'It is constant'],
         'Each unit still adds something, so the total goes up, but by less each time. Total utility reaches its maximum when marginal utility is zero and falls only when it is negative. The same logic links marginal and total revenue.')
    T.num(RU, (1660, 'the margin: buy while the unit is worth more than its price'), 'Spec 4.1.2.1 (MCQ shape)', 'Lena values her first coffee of the day at £5.00, the second at £3.80, the third at £2.90 and the fourth at £1.60. A coffee costs £3.00.\n\nHow many coffees should she buy, if she is rational?', 2, [1, 3, 4, 0], lambda v: num(v),
          'She buys as long as the value of the next cup is at least its price. The second is worth £3.80, more than £3.00, but the third is worth only £2.90. The first three together are worth more than £9.00, but the decision has to be made one cup at a time: at the margin.')
    T.mc(RU, (1600, 'link from DMU to the demand curve'), 'Spec 4.1.2.1 (MCQ shape)', 'How does diminishing marginal utility help to explain the downward slope of a demand curve?', 'People will buy more units only if the price is lower', ['People buy less when their income falls', 'People buy more when a substitute becomes dearer', 'People get more utility from expensive goods', 'People value each extra unit more than the last'],
         'As each extra unit gives less satisfaction, a person is willing to pay less for it. So the price has to fall before more is bought. Changes in income or in the prices of other goods shift the curve.')
    T.mc(RU, (1610, 'incentives'), 'Spec 4.1.2.1 (MCQ shape)', 'After shops began to charge for plastic bags, the number used fell by over 90%. Which idea does this support?', 'People respond to incentives', ['Consumers ignore small changes in price', 'Demand for bags is perfectly inelastic', 'The marginal utility of a bag is zero', 'Taxes always raise large amounts of revenue'],
         'A small charge changed behaviour because there was an easy alternative: bringing a bag. Rational people compare benefits and costs, so a change in either alters what they do. Because so few bags are now bought, little money is raised.')
    T.mc(RU, (1720, 'sunk cost: rational choice looks only at future costs and benefits'), 'Spec 4.1.2.1 (MCQ shape)', 'Tom has paid £40 for a concert ticket that he cannot sell or return. On the night he is ill and would rather stay at home. What should he do, according to the theory of rational choice?', 'Stay at home, because the £40 is spent whatever he does', ['Go, because the marginal utility of the concert must be £40', 'Go, because otherwise the £40 is wasted', 'Go, because the ticket has an opportunity cost of £40', 'Stay at home only if the ticket cost less than £20'],
         'The £40 cannot be recovered, so it is the same in both cases and should not affect the choice. What matters is whether the evening at the concert is worth more than the evening at home. Many people would go "to get their money\'s worth", which is one reason to doubt that people are always rational.')
    T.mc(RU, (1640, 'rational does not mean selfish or well informed'), 'Nov 2021 P1 Q12 (MCQ shape)', 'Which behaviour would be hardest to explain if people were always rational?', 'Paying for a gym for a year and going twice', ['Buying a cheaper brand that tastes the same', 'Buying an umbrella on a wet day', 'Buying fewer strawberries when they are dear', 'Giving up a job for a better paid one'],
         'A rational person who expected to go only twice would have paid for two visits. People overestimate their own future willpower. The other examples are ordinary responses to prices, incomes and needs.')
    T.num(RU, (1910, 'membership or pay-as-you-go: compares total surplus under two tariffs by working at the margin in each, which no paper has set'), 'Spec 4.1.2.1 (MCQ shape)', 'A swimming pool charges £8 a visit. Members pay £20 a month and then £3 a visit. Ravi values his visits in a month at £12, £10, £8.50, £7, £5, £3.50 and £2, in that order.\n\nIf he is rational, how many visits will he make in a month?', 6, [3, 7, 5, 4, 2], lambda v: num(v),
          'Without membership he goes while a visit is worth more than £8: 3 visits, with a gain of 4 + 2 + 0.50 = £6.50. As a member he goes while a visit is worth more than £3: 6 visits worth £46, which cost 20 + 18 = £38, a gain of £8. So he joins and goes 6 times. The £20 affects whether he joins, but not how often he goes once he has paid.')

    # =============================== INFORMATION ===============================
    T.mc(II, (1580, 'Nov 2021 P3 Q11 twin'), 'Nov 2021 P3 MCQ 11', 'A builder tells a homeowner that the roof must be replaced. The homeowner has no way to judge whether this is true. This is an example of', 'asymmetric information', ['a free-rider problem', 'bounded self-control', 'moral hazard by the homeowner', 'perfect information'],
         'One side of the deal knows more than the other, and may use this to gain. The homeowner may pay for work that is not needed, or may distrust an honest builder and leave a real problem alone. A second opinion reduces the gap at a cost.')
    T.mc(II, (1610, 'distinguishes imperfect from asymmetric: 2024 P1 Q09 fault'), 'AQA 2024 P1 Q09 (MCQ shape)', 'Which situation is an example of imperfect information that is not asymmetric?', 'Neither a farmer nor a buyer knows how good next year\'s harvest will be', ['A bank does not know that a borrower has large debts', 'A dentist knows more about teeth than the patient', 'A seller hides a fault in a car', 'A worker knows how hard they work, but the employer does not'],
         'Information is asymmetric when one side knows more than the other. Here both sides are equally uncertain. Examiners in 2024 said that some answers did not separate the two kinds of information failure.')
    T.mc(II, (1640, 'effect of missing information on demand'), 'AQA 2024 P1 Q09 (MCQ shape)', 'Consumers do not know that a popular sweetener damages the kidneys. What is the most likely effect?', 'Demand is higher than it would be with full information', ['Demand is lower than it would be with full information', 'Demand is the same, because prices contain all information', 'Supply is lower than it would be with full information', 'The product will not be sold at all'],
         'People buy on the basis of the benefits that they believe they get. As they overestimate these, too much is consumed and resources are misallocated. Clear labels would shift demand to the left, if people read them and care.')
    T.mc(II, (1600, 'how markets reduce the problem'), 'Spec 4.1.2.2 (MCQ shape)', 'How can online reviews improve the working of a market?', 'They reduce the gap between what sellers and buyers know', ['They allow sellers to set any price', 'They make every product the same', 'They make sure that all reviews are honest', 'They remove the need to compare prices'],
         'A buyer can learn from the experience of others, so bad sellers lose custom and good ones are rewarded. Reviews can be false or paid for, so the problem is reduced and not removed.')
    T.mc(II, (1700, 'adverse selection told as a story: goes beyond Nov 2021 Q11'), 'Nov 2021 P3 MCQ 11 (shape)', 'Buyers of used bicycles cannot tell good ones from bad ones, so they offer an average price. What is likely to happen to the market?', 'Owners of good bicycles stop selling, and average quality falls', ['Owners of bad bicycles stop selling, and average quality rises', 'Buyers offer more, because some of the bicycles are good', 'Prices rise until only good bicycles are sold', 'The market clears with both kinds at their true value'],
         'The average price is too low for owners who know that their bicycle is good, so they keep it. Buyers then expect lower quality and offer less, which drives out more good ones. A guarantee or an inspection can stop this.')
    T.mc(II, (1660, 'too much information'), 'Spec 4.1.2.2 (MCQ shape)', 'A bank gives customers a 60-page leaflet about its accounts. Why may this not help them to make a rational choice?', 'They have limited time and ability to use the information', ['Information always lowers utility', 'The bank then has less information than its customers', 'The leaflet makes all accounts identical', 'The leaflet removes asymmetric information completely'],
         'Having information is not the same as being able to use it. People\'s attention is limited, which behavioural economists call bounded rationality. Short, clear facts in the same form for every bank are of more use.')
    T.mc(II, (1650, 'conflict of interest in advice'), 'Nov 2021 P3 MCQ 11 (shape)', 'Financial advisers used to be paid a commission by the firms whose products they sold. Why did the UK ban this?', 'Advisers had an incentive to recommend what paid them most', ['Advisers knew less than their customers', 'Commission made financial advice too cheap to provide', 'Commission removed asymmetric information', 'Customers were better informed than the firms'],
         'Customers go to an adviser because they know less, so they cannot tell good advice from bad. An adviser paid by the seller may use this. When the customer pays, the adviser\'s interest is closer to that of the customer, although fewer people may seek advice.')
    T.mc(II, (1730, 'guarantee as a signal: applies the idea to a seller\'s decision'), 'Nov 2021 P3 MCQ 11 (shape)', 'One seller of used cars offers a two-year guarantee. The other sellers do not. Why may buyers be willing to pay this seller more?', 'A guarantee would be too costly to offer on bad cars', ['A guarantee lowers the seller\'s costs', 'A guarantee makes information perfect for all cars', 'Buyers think that all cars have the same quality', 'The seller must have a monopoly'],
         'A seller who knew that the cars were bad would lose money on repairs. So offering the guarantee tells buyers something that they could not see. It works because it is cheaper for honest sellers than for dishonest ones.')
    T.num(II, (1690, 'expected value with unknown quality'), 'Nov 2021 P3 MCQ 11 (shape)', 'Of the used vans for sale in a town 60% are good and worth £5 000 to a buyer, and 40% are poor and worth £2 000. Buyers know this but cannot tell which is which.\n\nWhat is the most that a buyer will pay for a van on average?', 3800, [3500, 5000, 4200], lambda v: money(v, 0),
          '0.6 × 5 000 + 0.4 × 2 000 = 3 000 + 800 = £3 800. The simple average, £3 500, ignores that there are more good vans than poor ones. An owner who knows that a van is good may refuse to sell at £3 800, and then only the poor ones are left.')
    T.mc(II, (1620, 'policy for information failure'), 'AQA 2024 P1 Q09 (MCQ shape)', 'Which policy deals most directly with a market failure caused by a lack of information?', 'A rule that all fridges must show their yearly running cost', ['A maximum price for fridges', 'A quota on imported fridges', 'A subsidy to all makers of fridges', 'A tax on the profits of shops'],
         'Buyers see the price in the shop but not the cost of electricity over ten years. The label gives them what they need for a rational choice. The other policies change prices or quantities without telling buyers anything.')
    T.num(II, (1950, 'the loss of welfare when good sellers leave the market: two groups, two valuations and a participation test'), 'Nov 2021 P3 MCQ 11 (shape)', 'There are 60 good vans and 40 poor vans for sale. A good van is worth £5 000 to buyers and £4 200 to its owner. A poor van is worth £2 000 to buyers and £1 500 to its owner. Buyers cannot tell them apart and will pay at most the average value of the vans that are offered.\n\nHow much gain from trade is lost, compared with a market in which buyers can see the quality?', 48000, [68000, 20000, 0, 28000], lambda v: money(v, 0),
          'If all vans were offered, buyers would pay at most 0.6 × 5 000 + 0.4 × 2 000 = £3 800. This is less than £4 200, so owners of good vans do not sell. Only poor vans are traded: a gain of 40 × 500 = £20 000. With full information good vans would add 60 × 800 = £48 000. That gain is lost although every good van is worth more to buyers than to owners.')

    # =============================== BEHAVIOURAL ===============================
    T.mc(BI, (1570, 'bounded rationality'), 'AQA 2019 P1 Q09 (MCQ shape)', 'What does "bounded rationality" mean?', 'People\'s decisions are limited by time, information and ability to think', ['People are never rational', 'People always act in their own interest', 'People are rational only when prices are low', 'People can buy only what their income allows'],
         'People try to make good choices, but they cannot collect and compare everything. So they settle for a choice that is good enough. This differs from bounded self-control, when people know what is best for them but do not do it.')
    T.mc(BI, (1580, 'bounded self-control'), 'AQA 2019 P1 Q09 (MCQ shape)', 'Every January Kim decides to save £100 a month. Every February Kim spends the money. This is an example of', 'bounded self-control', ['altruism', 'anchoring', 'bounded rationality', 'social norms'],
         'Kim knows the best plan and still does not follow it, because spending now is tempting. More information would not help. An automatic transfer on payday, before the money can be spent, might.')
    T.mc(BI, (1590, 'anchoring recognised'), 'AQA 2019 P1 Q09 (MCQ shape)', 'A shop marks a coat "Was £180, now £90". It has never sold any at £180. Which bias is it trying to use?', 'Anchoring', ['Altruism', 'Availability', 'Bounded self-control', 'Social norms'],
         'The first number fixes an idea of what the coat is worth, so £90 seems cheap. A rational buyer would ask only whether the coat is worth £90. False "was" prices are against the law in the UK, because they mislead buyers.')
    T.mc(BI, (1610, 'availability'), 'AQA 2023 P3 MCQ 07 (shape)', 'After a plane crash that is shown on television for days, many people drive long distances instead of flying, although driving is more dangerous. Which bias explains this?', 'Availability', ['Anchoring', 'Framing', 'Restricted choice', 'Social norms'],
         'People judge how likely something is by how easily they can remember an example. A crash that everyone has seen comes to mind at once. Thousands of separate car accidents do not.')
    T.mc(BI, (1720, '2023 P3 Q7 twin: two influences to recognise in one case'), 'AQA 2023 P3 MCQ 07', 'A burglary in a street is widely talked about. Within a month most of the houses have alarms, although the police say that the risk has not changed. One owner says, "I was the only one without."\n\nWhich two influences are shown?', 'Availability and social norms', ['Anchoring and altruism', 'Anchoring and social norms', 'Availability and altruism', 'Bounded self-control and anchoring'],
         'The burglary is easy to remember, so the risk seems higher than it is: availability. The last owner copies the neighbours: a social norm. No number has been used as a starting point, and nobody is acting for the good of others.')
    T.mc(BI, (1600, 'rule of thumb'), 'AQA 2019 P1 Q09 (MCQ shape)', 'Which one of the following is a rule of thumb?', 'Always buying the second cheapest wine on the list', ['Comparing the price per litre of every wine', 'Drinking less because wine has become dearer', 'Paying a tax on wine', 'Tasting every wine before choosing'],
         'A rule of thumb is a simple short cut that saves time and effort. It often works well enough, but it can be used by sellers: some restaurants put the highest mark-up on the second cheapest bottle.')
    T.mc(BI, (1590, 'altruism recognised'), 'Spec 4.1.2.4 (MCQ shape)', 'A person gives blood without payment and tells nobody. Which idea explains this better than the theory that people care only about their own gain?', 'Altruism', ['Anchoring', 'Bounded rationality', 'Diminishing marginal utility', 'Free riding'],
         'Altruism is concern for the welfare of others. It explains gifts, volunteering and care for relatives. Some economists reply that the giver also gains satisfaction, so it can still be called utility.')
    T.mc(BI, (1660, 'fairness against self-interest'), 'Spec 4.1.2.3 (MCQ shape)', 'A shop doubles the price of snow shovels on the morning after a storm. Many customers never return, although other shops have no shovels. Which idea best explains their behaviour?', 'People care about fairness as well as price', ['Demand for shovels is perfectly elastic', 'People always choose the lowest price', 'People have perfect information', 'The marginal utility of a shovel is low after a storm'],
         'The customers punish the shop even at a cost to themselves. Standard theory sees the higher price as a normal response to higher demand. Firms that need loyal customers often avoid such rises for this reason.')
    T.num(BI, (1700, 'cost of a rule of thumb: compares unit prices'), 'AQA 2019 P1 Q09 (MCQ shape)', 'Coffee is sold in packs of 0.5 kg for £4.40, 1 kg for £8.20 and 2 kg for £17.00. A cafe needs 6 kg. Its owner follows the rule "the biggest pack is always the cheapest".\n\nHow much could the owner save by comparing the prices?', F(18, 10), [F(36, 10), F(6, 10), F(3, 10), F(88, 10)], lambda v: money(v, 2),
          'Three 2 kg packs cost £51.00. The 1 kg pack is the cheapest per kilo (£8.20, against £8.80 and £8.50), and six of them cost £49.20. The rule costs £1.80. It may still make sense if comparing prices takes more time than £1.80 is worth.')
    T.mc(BI, (1650, 'why sellers care about biases'), 'AQA 2019 P1 Q09 (MCQ shape)', 'A website shows the message "14 other people are looking at this hotel". Which influences is it using?', 'Social norms and fear of missing out', ['Altruism and fairness', 'Anchoring and altruism', 'Bounded self-control and mandated choice', 'The free-rider problem and altruism'],
         'The message suggests that others think the hotel is good, and that it may soon be full. People then decide quickly and compare fewer hotels. If the message is false, it is misleading information and not only a clever display.')
    T.num(BI, (1920, 'expected value in the ultimatum game: shows that a selfish offer must allow for others\' sense of fairness'), 'Spec 4.1.2.3 (MCQ shape)', 'In an experiment one person offers to share £10 with another. If the offer is refused, neither gets anything. The table shows how often each offer is accepted.\n\n' + tab(['Offer', '£1', '£2', '£3', '£4', '£5'], ['Accepted (%)', '20', '45', '80', '95', '100']) + '\n\nWhich offer gives the person who makes it the highest income on average?', 4, [1, 3, 5, 2], lambda v: '£' + num(v),
          'Multiply what is kept by the chance of acceptance: £1: 9 × 0.20 = 1.80; £2: 8 × 0.45 = 3.60; £3: 7 × 0.80 = 5.60; £4: 6 × 0.95 = 5.70; £5: 5 × 1 = 5.00. The best offer is £4. A purely rational receiver would accept £1, but many people refuse what they think is unfair, so even a selfish person gains by being generous.')

    # =============================== NUDGES ===============================
    T.mc(NU, (1570, '2022 P3 Q2 twin'), 'AQA 2022 P3 MCQ 02', 'Which one of the following is a nudge?', 'Painting footsteps that lead to the stairs and not to the lift', ['A ban on using lifts', 'A charge for using the lift', 'A fine for people who do not use the stairs', 'A tax on lifts'],
         'A nudge changes the way a choice is presented without forbidding anything or changing prices by much. People can still take the lift. Bans, charges, fines and taxes are traditional policies.')
    T.mc(NU, (1580, 'Nov 2021 P3 Q13 twin'), 'Nov 2021 P3 MCQ 13', 'All new customers of an energy firm receive green electricity unless they ask for another tariff. Most of them never ask. This shows the power of', 'default choice', ['altruism', 'anchoring', 'mandated choice', 'perfect information'],
         'Most people stay with whatever happens if they do nothing, because changing takes effort or they take the default as advice. Under mandated choice there would be no default: every customer would have to choose.')
    T.mc(NU, (1610, '2025 P3 Q1 twin'), 'AQA 2025 P3 MCQ 01', 'People who renew a driving licence must answer yes or no to the question "Do you want to be an organ donor?" before they can finish. This is an example of', 'mandated choice', ['a default choice', 'a regulation that forbids a choice', 'anchoring', 'restricted choice'],
         'They have to make a decision, but nobody tells them which. With a default they would be donors, or not, unless they said otherwise. Restricted choice means offering fewer options, for example three pension funds and not three hundred.')
    T.mc(NU, (1620, 'restricted choice'), 'Spec 4.1.2.4 (MCQ shape)', 'A school canteen cuts its menu from fifteen dishes to four, all of them healthy. This is an example of', 'restricted choice', ['a default choice', 'a social norm', 'framing', 'mandated choice'],
         'Fewer options make it easier to choose, and here also remove the worst ones. Critics say that this goes further than a nudge, because something has been taken away. Pupils can still buy sweets on the way to school.')
    T.mc(NU, (1580, 'framing recognised'), 'AQA 2019 P1 Q10 (MCQ shape)', 'More patients agree to an operation when told that 90% survive than when told that 10% die. This is an example of', 'framing', ['availability', 'mandated choice', 'restricted choice', 'altruism'],
         'The facts are the same, but the way they are presented changes the decision. A perfectly rational person would react in the same way to both. Whoever chooses the words has some influence, so there is no completely neutral way to put the question.')
    T.mc(NU, (1600, 'choice architecture'), 'AQA 2019 P1 Q10 (MCQ shape)', 'What is choice architecture?', 'The way in which options are arranged and presented to people', ['The cost of building new shops', 'The law on what firms may sell', 'The number of firms in a market', 'The order in which people earn and spend'],
         'Every form, menu and shelf has to be designed in some way, and the design affects what people choose. A nudge is a deliberate change in choice architecture. Supermarkets used it long before governments did.')
    T.num(NU, (1640, 'size of a default effect'), 'Nov 2021 P3 MCQ 13 (shape)', 'A country has 8 million workers. When they had to ask to join a pension scheme, 55% did so. Now they are members unless they ask to leave, and 88% are members.\n\nHow many more people are saving?', 2640000, [7040000, 4400000, 3300000, 960000, 3600000], lambda v: '%s million' % fmt(F(v, 1000000), 2),
          '88% − 55% = 33% of 8 million = 2.64 million. Nothing about the scheme changed except what happens to those who do nothing. The 0.96 million who left show that the choice is still free.')
    T.mc(NU, (1650, 'limits of nudges'), 'AQA 2024 P1 Q10 (MCQ shape)', 'In which case is a nudge least likely to change behaviour?', 'Persuading heavy smokers to give up', ['Getting office workers to print on both sides', 'Getting people to pay a parking fine on time', 'Getting people to turn up for a dentist\'s appointment', 'Getting shoppers to notice fruit near the till'],
         'Nudges work best when people do not care much or have simply forgotten. Addiction is strong, and smokers know the risks. Higher prices, bans on advertising or medical help are likely to do more, perhaps with a nudge as well.')
    T.mc(NU, (1660, 'criticism: who decides'), 'AQA 2024 P1 Q10 (MCQ shape)', 'Which one of the following is a criticism of government nudges and not of taxes?', 'People may be steered without knowing it', ['They may cost poorer people a larger share of income', 'They may encourage smuggling', 'They may raise the price that consumers pay', 'They may reduce the profits of firms that sell the product'],
         'A tax is passed by parliament and seen in the price. A default or the order of a list may never be noticed, so nobody questions it. Supporters answer that nudges can be published, and that people remain free to choose.')
    T.mc(NU, (1690, 'rational and biased consumers respond to different tools'), 'AQA 2019 P1 Q10 (MCQ shape)', 'If all consumers were fully rational and well informed, what effect would moving chocolate away from the tills have on sales?', 'Hardly any, because the price and the product are the same', ['A large fall, because chocolate would cost more', 'A large fall, because rational people dislike chocolate', 'A rise, because people would value it more', 'Sales would stop, because nobody would find it'],
         'A rational person buys chocolate if it is worth more than its price, wherever it stands. In fact sales do fall when it is moved, which is evidence that many purchases are made on impulse. Policies based only on the rational model would miss this.')
    T.num(NU, (1920, 'net benefit of two policies, one of which also pays people who would have acted anyway: cost, take-up and deadweight together'), 'AQA 2019 P1 Q10 (MCQ shape)', 'In a city of 100 000 people 40% are vaccinated each year. A reminder by text would cost £0.50 for each person in the city and raise this to 46%. A £10 voucher for everyone who is vaccinated would raise it to 55%. Each extra vaccination is worth £60 to society.\n\nWhich policy brings the larger net benefit, and by how much?', 40000, [440000, -410000, 540000], lambda v: ('The voucher, by £%s' if v > 0 else 'The text, by £%s') % num(abs(v)),
          'Text: 6 000 extra × £60 = £360 000, less £50 000: £310 000. Voucher: 15 000 extra × £60 = £900 000, less 55 000 × £10 = £550 000: £350 000. The voucher is better by £40 000. Counting vouchers only for the 15 000 extra people gives £440 000, but the 40 000 who would have come anyway are paid too. Per pound spent the text does far more.')

    # =============================== EXTRACT A PAIRS ===============================
    f = chart('Marginal utility of extra hours of streaming in one evening, average of 200 people', ['1', '2', '3', '4', '5', '6'], [('Marginal utility', [F(x) for x in (40, 31, 22, 12, 3, -5)])], 'Units of utility', kind='bar', ymin=-10, xlabel='Hour of the evening', fmt_=lambda v: ('−' if v < 0 else '') + '%d' % abs(v), show=[(0, i) for i in range(6)])
    T.pair(RU, (1740, '01 total from marginal utility: 2022 P3 Q21 the other way round; 02 a behaviour that breaks utility maximisation, to be seen from two sources'), 'AQA 2022 P3 MCQ 21 (Extract A shape)', 'Just one more episode',
           [table('Table 1: The same 200 people', ['Hours watched', 'Number of people', 'Said next day: "too much"'], [['4 or fewer', 58, 9], ['5', 21, 12], ['6 or more', 121, 113]])], f,
           'Using the data in Extract A (Figure 1), calculate the average total utility from six hours of streaming.',
           calc2('103 units', '40 + 31 + 22 + 12 + 3 − 5 = 103', 'the right method with one slip; 113 (adding the last 5 and not taking it away) earns 1 mark'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that many people did not maximise their utility.',
           ['Total utility is greatest where marginal utility falls to zero: people should stop before an hour that has negative marginal utility',
            'Figure 1: the fifth hour still adds 3 units, but the sixth takes away 5, so the best choice is five hours (108 units)',
            'Table 1: 121 of the 200 people (60.5%) watched for six hours or more',
            'So most went past the point of greatest utility',
            'The next day 113 of these 121 said that they had watched too much, which suggests bounded self-control and not a lack of information',
            'Good answers note that the figures are averages, so for some people the sixth hour may have been worth it'])
    f = chart('Average price of three-year-old used cars in one country, 2025 (£)', ['No check', 'Seller\'s word', 'Inspected', 'Guarantee'], [('Price', [F(x) for x in (8400, 8600, 10300, 11100)])], '£', kind='bar', ymin=0, fmt_=lambda v: num(v), show=[(0, i) for i in range(4)])
    T.pair(II, (1720, '01 % difference; 02 value of information from prices'), 'Nov 2021 P3 MCQ 11 (Extract A shape)', 'What the seller knows',
           [table('Table 1: Used cars sold in 2025', ['Type of sale', 'Fault within a year (%)', 'Days to sell'], [['No check', 34, 41], ['Inspected', 9, 17], ['Guarantee', 7, 14]])], f,
           'Using the data in Extract A (Figure 1), calculate by how many per cent the price of a car with a guarantee is higher than that of a car with no check. Give your answer to one decimal place.',
           calc2(chg(8400, 11100), '(11 100 − 8 400) ÷ 8 400 × 100 = %s%%' % fmt(pct(F(8400), F(11100)), 2, True), 'the right method with a slip in rounding, or no % sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that there is asymmetric information in the market for used cars.',
           ['Asymmetric information: sellers know more about the quality of a car than buyers do',
            'Table 1: 34% of unchecked cars had a fault within a year, against 9% of inspected ones, so there is something to hide',
            'Figure 1: buyers pay £10 300 for an inspected car but only £8 400 for one with no check: they lower their offer because they fear a fault',
            'The seller\'s word adds only £200, which shows that buyers do not trust it',
            'Inspected cars sell in 17 days and unchecked ones in 41, so the lack of information slows the market down',
            'Good answers explain that an inspection or a guarantee closes the gap in information, and note that better cars may be the ones that are sent for inspection'])
    f = chart('Average number of gym visits a month by members with a yearly contract, by month of membership', list(range(1, 13)), [('Expected when joining', [F(x, 10) for x in [95] * 12]), ('Actual', [F(x, 10) for x in (82, 61, 48, 41, 37, 35, 31, 28, 30, 29, 27, 26)])], 'Visits a month', ymin=0, xlabel='Month of membership', fmt_=lambda v: '%.1f' % v)
    T.pair(BI, (1910, '01 needs a cost per visit under two tariffs from a chart and a table; 02 separates bounded self-control from lack of information, which weak answers in 2019 did not'), 'AQA 2019 P1 Q09 (data shape)', 'The person I meant to be',
           [table('Table 1: Prices at the gym', ['Tariff', 'Price', 'Share of members (%)'], [['Contract', '£45.00 a month', 81], ['Pay as you go', '£9.00 a visit', 19]])], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate how much more an average member with a yearly contract paid in month 12 than if they had paid for each visit. Give your answer to the nearest penny.',
           calc2('£21.60', '2.6 visits × £9.00 = £23.40; £45.00 − £23.40 = £21.60', 'the right cost for each visit (£23.40), or the right method with one slip'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that many members did not behave rationally.',
           ['A rational consumer compares costs and benefits and chooses the cheapest way to get the same thing',
            'The contract is worth having only for more than £45 ÷ £9 = 5 visits a month',
            'Figure 1: members expected 9.5 visits, but went only 4.8 times in month 3 and 2.6 times in month 12',
            'So from the third month most would have paid less for each visit, yet 81% chose the contract',
            'They overestimated their own future behaviour: bounded self-control',
            'Good answers note that it may be partly rational: some may sign a contract to push themselves to go'])
    f = chart('Share of adults registered as organ donors in two regions, 2016 to 2025 (%)', list(range(2016, 2026)), [('Eastmoor (opt out from 2021)', [F(x) for x in (36, 37, 38, 38, 39, 78, 81, 82, 83, 83)]), ('Westmoor (opt in)', [F(x) for x in (35, 36, 38, 39, 40, 41, 42, 44, 45, 46)])], '% of adults', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 4), (1, 4), (0, 5)])
    T.pair(NU, (1710, '01 number from two shares; 02 the effect of a default with a comparison region'), 'Nov 2021 P3 MCQ 13 (Extract A shape)', 'If you do nothing',
           [table('Table 1: The two regions in 2025', ['Measure', 'Eastmoor', 'Westmoor'], [['Adults', '2.4 million', '2.6 million'], ['In favour (%)', 84, 83], ['Transplants', '41 per million', '34 per million']])], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate how many more people were registered as donors in Eastmoor than in Westmoor in 2025. Give your answer in thousands.',
           calc2('796 thousand', '0.83 × 2.4 million = 1 992 000; 0.46 × 2.6 million = 1 196 000; the difference is 796 000', 'one of the two numbers right, or the right method with one slip'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the default option affects people\'s decisions.',
           ['A default is what happens if a person does nothing. In Eastmoor people became donors from 2021 unless they opted out',
            'Figure 1: in Eastmoor registration jumped from 39% in 2020 to 78% in 2021',
            'In Westmoor, where people still had to opt in, it rose only from 40% to 41%',
            'Table 1: support for donation is almost the same in the two regions (84% and 83%), so attitudes do not explain the difference',
            'In Westmoor 83% support it but only 46% have registered: many never get round to it (bounded self-control, inertia)',
            'Good answers use the comparison and note that transplants differ much less (41 and 34), so registration is not the final aim'])

    # =============================== NINE-MARKERS ===============================
    T.nine(RU, (1700, 'utility to demand curve: spec 4.1.2.1, support for the demand curve only'), 'AQA 2022 P3 MCQ 21 (9-mark shape)', 'All you can eat',
           '''At six o'clock the buffet opens and Marek loads his plate with prawns. The second plate goes down more slowly. He looks at the third for some time. 'I have paid £25,' he says, 'so I am not stopping now.' He does not look happy.
           The restaurant next door sells prawns by the plate. The first costs £9, but a second is half price and a third costs only £3. Most people still leave after two.''',
           'a second is half price', 'With the help of a diagram, explain how diminishing marginal utility may affect the price that a consumer is willing to pay.',
           'downward-sloping marginal utility curve (or individual demand curve): the value of each extra plate falls from the first to the second to the third, so the price has to fall for more to be bought',
           ['Marginal utility is the extra satisfaction from one more unit; it falls as more is consumed in a given time ([[goes down more slowly]])',
            'A rational consumer buys another unit only if its value is at least equal to its price',
            'As each plate is worth less, the most that the consumer will pay for it falls: the demand curve slopes down (diagram)',
            'A seller who wants to sell more units to the same person has to lower the price ([[a third costs only £3]])',
            'Beyond some point marginal utility is zero or negative ([[He does not look happy]]), so nobody would pay for more',
            'At the buffet the price of an extra plate is zero, so a rational person stops where marginal utility is zero',
            'Marek goes on because he has already paid: this is not rational, as the £25 is spent in any case ([[so I am not stopping now]])',
            'Good answers separate total from marginal utility'])
    T.nine(II, (1760, '2024 P1 Q09: few linked information failure to a misallocation of resources'), 'AQA 2024 P1 Q09 (9-mark shape)', 'The miracle mattress',
           '''The mattress costs £2 400 and, according to its maker, cures back pain in thirty nights. Four hundred thousand have been sold. Doctors who tested it found that it works exactly as well as one that costs £200.
           'Customers love it,' says the company. 'They tell us so.' Nobody has told the customers about the doctors' report, which can be read in a journal that costs £900 a year.''',
           'it works exactly as well as one that costs £200', 'With the help of a diagram, explain how asymmetric information may lead to a misallocation of resources.',
           'demand based on the seller\'s claims (D1) is to the right of demand with full information (D2): price P1 and quantity Q1 are higher than P2 and Q2, so too much is produced',
           ['Asymmetric information: the seller knows more about the product than the buyer ([[Nobody has told the customers]])',
            'Consumers overestimate the benefit ([[cures back pain in thirty nights]]), so demand is higher than it would be with full information',
            'Diagram: D1 (actual) to the right of D2 (informed): quantity Q1 is above the best quantity Q2 and the price is higher',
            'Resources go to making mattresses that could have made something people value more: a misallocation',
            'Finding the information is costly ([[a journal that costs £900 a year]]), so few people do it',
            'Honest makers lose customers, so quality in the market may fall',
            'The gap can be reduced by tests that are published, rules on advertising, or a right to return goods',
            'Good answers explain the effect on resources and do not only say that consumers are cheated'])
    T.nine(NU, (1750, 'nudge drawn on a demand diagram and linked to external benefits'), 'AQA 2024 P1 Q10 (9-mark shape)', 'The letter from the water company',
           '''Three hundred thousand homes received the same water bill last spring, with one difference. Half of the bills carried an extra line: 'You used more water than most of your neighbours.' There was a drawing of a sad fish.
           Those homes used 5% less water in the next six months. Nothing about the price had changed. The company, which had been planning a new reservoir in a valley that walkers love, now thinks that it may not need one.''',
           'You used more water than most of your neighbours', 'With the help of a diagram, explain how a nudge may change the demand for a product.',
           'demand for water shifts left from D1 to D2 at an unchanged price: quantity falls from Q1 to Q2',
           ['A nudge changes how a choice is presented, without a ban and without a large change in price ([[Nothing about the price had changed]])',
            'Social norm: people compare themselves with others and do not like to stand out ([[more water than most of your neighbours]])',
            'It also gives information that households did not have',
            'Demand shifts left (diagram): less is bought at the same price. A tax would have moved consumers along the curve',
            'The effect is small for each home but large in total ([[used 5% less water]])',
            'There are benefits to others: a valley that need not be flooded ([[a new reservoir in a valley]])',
            'It is cheap, but the effect may fade once people are used to the message',
            'Good answers explain the behaviour behind the shift and use the diagram correctly'])

    # =============================== ESSAYS ===============================
    T.essay(RU, (1910, '15 is 2019 Q09; 25 follows Nov 2021 P1 Q12, where answers had to defend a model that they knew to be unrealistic'), 'Nov 2021 P1 Q12', ('09', '10'),
            'In 2017 Richard Thaler won the Nobel Prize for showing that people are, as he put it, human: they forget, copy each other and eat the whole bowl of nuts. He promised to spend the prize money as irrationally as possible. Yet supermarkets, airlines and governments still use models which assume that people buy less when the price goes up, and the models usually work.',
            'Explain why consumers may not always make rational decisions.',
            ['Rational consumer: maximises utility, with full information, comparing costs and benefits at the margin',
             'Imperfect or asymmetric information: the best choice cannot be seen',
             'Bounded rationality: limited time and ability to compare; rules of thumb',
             'Biases: anchoring (was/now prices), availability (recent events), framing',
             'Social norms: copying others; habit and default options',
             'Bounded self-control: smoking, saving too little, gym contracts',
             'Altruism and fairness: people care about others, so the model of pure self-interest is too narrow',
             'Sellers use these biases in advertising and layout',
             'Good answers explain each reason with an example and link it to demand'],
            'Assess the view that the assumption of rational behaviour is of little use in explaining how individuals make economic decisions.',
            ['What the assumption means: people respond to prices and incentives to get the most utility',
             'For the view: much evidence of biases, defaults and poor self-control',
             'Examples: pension saving changed greatly with a new default, although the costs and benefits were the same; impulse buying',
             'Policy based on the rational model alone may fail: information campaigns that change nothing',
             'Against: a model need not be realistic to predict well: demand curves slope down, people switch when prices change (plastic bags, fuel)',
             'On average, mistakes may cancel out; in markets with many buyers the mass responds to price',
             'For large or repeated decisions (a house, a weekly shop) people think harder and learn',
             'Incentives matter: taxes on tobacco and petrol reduce use',
             'Behavioural economics needs the rational model as a benchmark: a bias is a departure from it',
             'Biases are many, and it is not always clear which will apply; the theory may explain afterwards and not predict',
             'It depends on the decision: small, quick, emotional or rare decisions fit the behavioural view better',
             'Evaluation: the assumption is a useful first step for prices and incentives, but it is incomplete; the two approaches together explain more',
             'An overall assessment of whether the assumption is of little use'],
            'Richard Thaler won the prize in 2017; the remark about spending the money is widely reported.')
    T.essay(II, (1880, '15 is 2024 Q09, where the two kinds of information failure were often mixed up; 25 compares information with regulation in a current case'), 'AQA 2024 P1 Q09 (shape)', ('11', '12'),
            'Since July 2026 firms that offer "buy now, pay later" loans in the UK have had to check whether customers can afford to repay, and customers can take complaints to an ombudsman. Before then millions of shoppers used such loans, often without knowing that they were borrowing. Some economists welcomed the rules. Others said that clear information at the checkout would have been enough.',
            'Explain how imperfect information and asymmetric information may lead to market failure.',
            ['Market failure: resources are not allocated in the best way',
             'Imperfect information: buyers or sellers do not know all that they need, e.g. the long-term effects of a product or of a loan',
             'Consumers overestimate benefits: overconsumption; or underestimate them: underconsumption (diagram: informed and actual demand)',
             'Asymmetric information: one side knows more, e.g. seller of a used car, lender, builder',
             'It allows poor quality to be sold at the price of good quality; good sellers may leave the market',
             'The other way round: insurers and lenders know less about risk than their customers',
             'Merit and demerit goods are linked to information failure',
             'Buyers who do not trust the market may not buy at all',
             'Good answers treat each type in turn and link it to the allocation of resources'],
            'Evaluate the view that giving consumers better information is a better way to protect them than regulating what firms may sell.',
            ['Meaning: labels, warnings and clear prices against bans, minimum standards and checks (loans, food, medicines)',
             'For information: it goes to the cause of the failure; consumers stay free to choose what suits them',
             'It is cheap, does not raise costs for firms by much, keeps competition and innovation',
             'Regulation may remove useful products: careful users of "buy now, pay later" pay no interest and lose if they are refused',
             'Regulators may lack information or be influenced by firms; high compliance costs keep small firms out',
             'Against: people do not read or cannot use complex information (bounded rationality)',
             'They may know and still act against their interest (bounded self-control, addiction)',
             'Firms can present information in a way that hides the main point (framing)',
             'When mistakes are serious or cannot be undone (medicines, building safety, large debts), minimum standards are safer',
             'Harm to third parties is not solved by informing the buyer',
             'Information helps educated people most; those most at risk least',
             'Combination: simple standard labels, a check for large loans, a default that is safe',
             'Evaluation: information is best for frequent, small purchases with low risk; regulation is needed where the danger is large, hidden or falls on people who cannot judge it',
             'An overall assessment of whether information is the better way'],
            'Checked 23 Dec 2026: HM Treasury and FCA, rules on deferred payment credit in force from 15 July 2026.')
    T.essay(NU, (1890, '15 on tools of choice architecture; 25 is the 2024 Q10 comparison applied to saving, where few reached the top levels'), 'AQA 2019 P1 Q10 and 2024 P1 Q10', ('13', '14'),
            'In 2012 about 55% of the UK employees who are now covered by automatic enrolment were saving in a pension at work. Since then employers have had to enrol them, and those who do not want to save have had to opt out. In 2025 about 90% were saving. But many save only the minimum, and self-employed people, who are not covered, save far less.',
            'Explain how the way in which choices are presented can influence people\'s decisions.',
            ['Traditional theory: only prices, income and tastes matter, not presentation',
             'Choice architecture: every choice has a design',
             'Default choice: what happens if people do nothing; inertia (pensions from 55% to 90%)',
             'Framing: 90% survive or 10% die; monthly or yearly cost',
             'Restricted choice: fewer options make it easier to decide',
             'Mandated choice: people must decide, e.g. on organ donation',
             'Position and order: products at eye level or at the till',
             'Social norms: "most people pay on time"',
             'Why they work: bounded rationality and self-control, rules of thumb',
             'Good answers explain several methods with an example of each'],
            'Assess the view that nudges are the best way for a government to encourage people to save more for old age.',
            ['The problem: people underestimate future needs or put off saving; bounded self-control; poor information; cost to the state later',
             'For nudges: automatic enrolment raised saving from 55% to 90% of those covered at little cost to taxpayers',
             'Freedom is kept: people can opt out',
             'It works on the cause: inertia is turned to the saver\'s advantage',
             'Against: many stay at the minimum rate, so the default can hold down saving as well',
             'It does not reach the self-employed, and low earners may be saving when they should repay debts',
             'Some of the new saving may replace other saving',
             'Alternative 1: tax relief and employer contributions: strong incentive, but costly, and most of the gain goes to higher earners',
             'Alternative 2: compulsory saving: certain, but no freedom; harms those with low incomes or debts',
             'Alternative 3: higher state pension paid from taxes: reaches everyone, weakens the reason to save, costly with an ageing population',
             'Alternative 4: information and financial education: cheap, weak effect alone',
             'Macro: more saving lowers consumption now but may finance investment',
             'Evaluation: the default is very effective at getting people to start; how much they save depends on incentives and on income, so nudges work best with employer contributions and a decent state pension',
             'An overall assessment of whether nudges are the best way'],
            'Checked 23 Dec 2026: DWP, Workplace pension participation and savings trends, 2009 to 2025 (about 90% of eligible employees in 2025; about 55% in 2012).')

    # =============================== CONTEXTS ===============================
    y = list(range(2019, 2026))
    f1 = chart('Value of "pay in four" purchases and share of payments made late in Rovia, 2019 to 2025', y, [('Purchases ($ billion)', [F(x, 10) for x in (8, 21, 47, 76, 98, 121, 139)]), ('Late payments (%)', [F(x, 10) for x in (41, 52, 68, 87, 104, 112, 118)])], '$ billion or %', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 2), (1, 2)], half=True)
    f2 = chart('Average spending on one online order in Rovia, by age and method of payment, 2025 ($)', ['18 to 24', '25 to 44', '45 and over'], [('Paid at once', [F(x) for x in (46, 71, 83)]), ('Pay in four', [F(x) for x in (74, 98, 92)])], '$ an order', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, show=[(0, 1), (1, 1)], half=True)
    T.context(BI, (1900, '02 compares differences between groups; 04 asks how far adults should be protected from their own mistakes: judgement on bounded self-control that few 2024 answers reached'), 'AQA 2024 P1 Q09, Q10 (context shape)', 'Four easy payments', [f1, f2],
              ('Today\'s shoes, next month\'s money', ["The boots cost $160. Under the price, in larger letters, were the words 'or $40 today'. Ines, who is twenty and works in a bakery, does not remember seeing the larger number. She pressed the button. By the end of the month she had pressed it eleven times, in seven shops, and $610 was due from an account with $90 in it. She had not lost her job or fallen ill. She had simply never added it up.",
                                                     "Everything about the page had been designed with care. 'Pay in four' was already ticked. The button to pay the whole amount was grey and further down. A line at the top said that nine out of ten customers of Ines's age had chosen to spread the cost. No one mentioned that a missed payment costs $12, or that there would be nobody to stop her from doing the same in the shop next door.",
                                                     "The company that lends the money is paid by the shops and not by Ines. They give it 5% of every sale and are glad to do so, because people who split a payment put more in the basket. It calls its product a budgeting tool. Its own staff, according to a former manager, had another name for customers who paid late. They called them 'regulars', and a chart on the office wall showed how many there were each week."]),
              ('Grown-ups can count', ["The government of Rovia is thinking of treating these payments like any other loan. The lender would have to check what a customer earns and owes, show the full price in the same size of print and leave every box empty until the customer ticks it. A cap of three plans at a time has been suggested as well. A law could be ready by the summer.",
                                      "Shopkeepers are worried, and so are many customers. Nearly nine payments in ten are made on time, and those who pay on time are charged no interest at all, which cannot be said of a credit card or an overdraft. A nurse who bought a washing machine in four parts asks why she should fill in forms because somebody else bought too many shoes. If the checks are slow, she says, poor families will go back to lenders who knock on the door.",
                                      "An economist at the central bank is not sure that this is a question about information. She showed two hundred young people the full cost and the late fees in clear language. Most of them understood, and then a third signed up for more than they could afford. 'They were not badly informed,' she says. 'They were at home, tired, with a telephone in their hands. We designed the test for people who sit at a desk.'"]),
              'Using the data in Extract A (Figure 2), calculate by how many per cent the average order of a buyer aged 18 to 24 is higher with "pay in four" than when paid at once. Give your answer to one decimal place.',
              calc2(chg(46, 74), '(74 − 46) ÷ 46 × 100 = %s%%' % fmt(pct(F(46), F(74)), 2, True), 'the right method with a slip in rounding, or no % sign'),
              'Explain how the data in Extract A show that "pay in four" may lead people to spend more than they can afford.',
              ['Rational buyers would spend the same however the payment is divided, because the total price does not change',
               'Figure 2: every age group spends more with "pay in four": $98 against $71 for people aged 25 to 44',
               'The difference is greatest for the youngest: $74 against $46, or 61%, but only 11% for those aged 45 and over',
               'Figure 1: purchases rose from $0.8 billion to $13.9 billion between 2019 and 2025, and the share paid late from 4.1% to 11.8%',
               'A rising share of late payments suggests that more users have taken on more than they can repay',
               'Good answers note that people may choose this method because they are buying something dear, so it need not be the cause'],
              ('B', 'Everything about the page had been designed with care', 'With the help of a diagram, explain how the way in which a choice is presented may affect the demand for a product.'),
              ['Diagram: demand shifts right from D1 to D2, so quantity rises from Q1 to Q2 (and price from P1 to P2, or at an unchanged price)',
               'Choice architecture: options are always presented in some way, and the design affects decisions',
               'Default: the option was chosen in advance ([[B:already ticked]]), and many people do not change it',
               'Framing and anchoring: the small number is what the buyer sees ([[B:in larger letters]]), so the boots seem cheap',
               'Social norm: ([[B:nine out of ten customers of Ines\'s age]])',
               'Information is left out ([[B:a missed payment costs $12]]), so the cost is underestimated',
               'These effects depend on bounded rationality and self-control; a fully rational buyer would not be affected',
               'Good answers link two or three features of the page to the shift in demand'],
              ('C', 'They were not badly informed', 'Using the data in the extracts and your knowledge of economics, evaluate the view that adults should be left to make their own decisions about borrowing.'),
              ['Context: fast growth of "pay in four" and late payments of 11.8% in 2025 (Extract A); proposed law ([[C:like any other loan]])',
               'For: people know their own needs best; a rational person borrows when the benefit is greater than the cost',
               'Most users pay on time and pay no interest ([[C:Nearly nine payments in ten]]); it helps to spread the cost of large items ([[C:bought a washing machine]])',
               'Rules bring costs, delays and fewer choices; people may turn to worse lenders ([[C:lenders who knock on the door]])',
               'Moral hazard: if mistakes are always prevented, people learn less',
               'Against: asymmetric information: the full cost is hidden ([[B:No one mentioned]])',
               'Bounded self-control: even informed people borrow too much ([[C:a third signed up for more than they could afford]])',
               'Firms design the page to use biases ([[B:already ticked]]), so the choice is not neutral to begin with',
               'External costs: bad debts, stress and benefits fall on families and taxpayers',
               'Policies: better information; ban on ticked boxes (nudge); affordability checks; a cap on the number of plans (restricted choice)',
               'Government failure: checks may exclude poor but careful users ([[C:why she should fill in forms]])',
               'The case for protection is stronger for young people (61% higher spending) and for large sums',
               'Evaluation: leave small, clear loans to adults, but make the presentation neutral and require quick checks above a limit; freedom of choice means little if the page is designed to mislead',
               'An overall assessment of whether adults should be left to decide'],
              'Rovia is illustrative. The UK brought such loans under regulation on 15 July 2026.')

    f1 = chart('Electricity used by households in three groups in Tamsin Bay, before and after the trial (kWh a month)', ['Comparison', 'Letters', 'Higher price'], [('Before', [F(x) for x in (318, 321, 317)]), ('After', [F(x) for x in (316, 306, 279)])], 'kWh a month', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 1), (1, 1)], half=True)
    f2 = chart('Fall in use compared with the comparison group, by month of the trial (%)', ['1', '3', '6', '9', '12', '15', '18'], [('Letters', [F(x, 10) for x in (58, 61, 47, 38, 29, 22, 19)]), ('Higher price', [F(x, 10) for x in (74, 92, 108, 117, 119, 121, 124)])], '%', ymin=0, xlabel='Month', fmt_=lambda v: '%.1f' % v, fig=2, show=[(0, 1)], half=True)
    T.context(NU, (1910, '02 uses a comparison group and a time path; 04 compares a nudge with a price in detail: the weakness examiners named in 2024 Q10'), 'AQA 2024 P1 Q10 (context shape)', 'The smiling meter', [f1, f2],
              ('Better than the Hendersons', ["Every month nine thousand homes in Tamsin Bay receive a letter with a face on it. If a family has used less electricity than similar homes nearby, the face smiles. If it has used more, the face does not. Underneath are two tips, such as washing clothes at a lower temperature. The letter costs the power company forty cents to print and send.",
                                             "Grace Mbeki got a frowning face in March. 'I was furious,' she says. 'I am not worse than the Hendersons.' She now follows her children round the house and turns off lights. She had always known, more or less, that lights cost money. She had never known that other people used less of it than she did. Her April letter, which has a smile on it, is still on the door of the fridge.",
                                             "New customers of the company also find that something has changed. They are given electricity from wind and sun, which costs 3% more, unless they ask for the ordinary kind. Six in a hundred ask. When the same green electricity was sold to people who had to request it, four in a hundred did. Nobody has been forced to do anything, and nothing has been banned. All that has changed is what happens to people who throw the form away."]),
              ('The trouble with smiles', ["In another part of town nine thousand homes received no letters. They were charged a fifth more for every unit used above a basic amount. They complained loudly. They also bought better fridges, put insulation in the roof and, by the end of the trial, were using far less than anyone else. A price does not get tired, as one engineer put it, and people get used to a smile.",
                                         "But the higher price did not fall on everyone in the same way. A retired couple with a new heat pump hardly noticed it. A family of six in a badly built flat paid $31 a month more and had nobody to ask for a new boiler, since the flat belonged to someone else. The company sent the extra revenue back to customers as an equal payment to each home, which helped some and annoyed others.",
                                         "The minister for energy likes the letters. They are cheap, they are popular and no one has ever lost an election over a drawing of a face. Her scientific adviser is less keen. The country has promised to cut its use of electricity from coal by half in eight years. Letters, he reckons, might take care of a tenth of that. He also has a question about the green tariff. If people did not notice that they were paying 3% more, did they really choose it?"]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the electricity used by the group that paid a higher price. Give your answer to one decimal place.',
              calc2(chg(317, 279), '(279 − 317) ÷ 317 × 100 = %s%%' % fmt(pct(F(317), F(279)), 2, True), 'the right method with a slip in rounding or no minus sign'),
              'Explain how the data in Extract A show that the effect of the letters was smaller and lasted for less time than the effect of the higher price.',
              ['A nudge changes the way a choice is presented; a price changes the incentive to save',
               'Figure 1: homes with letters cut their use from 321 to 306 kWh (4.7%), and homes with the higher price from 317 to 279 kWh (12.0%)',
               'The comparison group hardly changed (318 to 316), so the falls were due to the policies',
               'Figure 2: the effect of the letters was greatest in month 3 (6.1%) and had fallen to 1.9% by month 18',
               'The effect of the price went on growing, from 7.4% to 12.4%, as people had time to buy better equipment',
               'Good answers use both figures: one for the size and the other for the time path'],
              ('B', 'which costs 3% more, unless they ask for the ordinary kind', 'With the help of a diagram, explain how a default option may increase the consumption of a good with external benefits.'),
              ['Diagram: positive externality in consumption: MSB above MPB; the default shifts MPB (demand) to the right, so quantity rises from Q1 towards the social optimum',
               'Green electricity reduces pollution, which benefits people who do not pay for it, so the market consumes too little',
               'A default is what people get if they do nothing',
               'Inertia, limited attention and the view that the default is recommended keep people where they are: only 6 in 100 ask to change ([[B:Six in a hundred ask]])',
               'With an opt-in only four in a hundred bought it ([[B:who had to request it]])',
               'Choice remains free ([[B:Nobody has been forced to do anything]])',
               'The price difference is small (3%); with a large one more people would leave',
               'Good answers link the behaviour to the diagram and to the external benefit'],
              ('C', 'A price does not get tired', 'Using the data in the extracts and your knowledge of economics, assess the view that nudges are a better way than higher prices to reduce the use of electricity.'),
              ['Context: negative externality from coal power; the use of electricity is above the social optimum (diagram)',
               'For nudges: cheap ([[B:forty cents to print and send]]), popular, no loss for poor families',
               'They work on real causes: lack of information ([[B:She had never known]]) and social norms',
               'Freedom of choice; defaults have large effects (94% stay with green power)',
               'Against nudges: small and fading: 6.1% in month 3 but 1.9% in month 18',
               'Too small for the target ([[C:a tenth of that]])',
               'Consent: do people choose if they do not notice? ([[C:did they really choose it]])',
               'For higher prices: bigger effect (12%) which grows as demand becomes more elastic in the long run; makes the polluter pay; raises revenue',
               'They reward lasting changes: insulation and better fridges',
               'Against prices: regressive; tenants cannot invest ([[C:the flat belonged to someone else]]); unpopular',
               'Paying the revenue back to each home can protect the poor ([[C:an equal payment to each home]])',
               'Demand is price inelastic in the short run',
               'Combination: letters make people notice the price; default green tariffs; rules on insulation for landlords',
               'Evaluation: nudges are a useful, cheap addition, but not better: for a cut of the size needed the price has to do most of the work, with payments to protect poor families',
               'An overall assessment of whether nudges are better than higher prices'],
              'Tamsin Bay is illustrative. Letters that compare energy use with that of neighbours have been tested in the USA and the UK, with typical savings of about 2%.')
