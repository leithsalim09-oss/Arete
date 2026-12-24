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
    f = chart('Average spending on repairs by buyers of used cars aged 8 to 15 years in the United States, by type of seller (US$)', ['Friend or relative', 'Dealer', 'Newspaper advert'], [('Repair spending', [F(8000, 100), F(15271, 100), F(26513, 100)])], 'US$', kind='bar', ymin=0, fmt_=lambda v: '%.0f' % v, show=[(0, i) for i in range(3)], source='Source: US Federal Trade Commission, 1986. The dealers are those that sell only used cars')
    T.pair(II, (1720, '01 % difference; 02 a gap in information seen from what happens after the sale'), 'Nov 2021 P3 MCQ 11 (Extract A shape)', 'What the seller knows',
           [table('Table 1: The same used cars', ['Seller', 'Cars that needed repairs (%)', 'Condition (1 to 10)'], [['Friend', 37, '6.6'], ['Dealer', 47, '6.3'], ['Newspaper', 62, '5.5']], source='Source: US Federal Trade Commission, 1986. Condition is the score given by buyers')], f,
           'Using the data in Extract A (Figure 1), calculate by how many per cent the spending on repairs was higher for a car bought through a newspaper advert than for one bought from a friend or relative. Give your answer to the nearest whole number.',
           calc2('+%s%%' % num(round(float(safe(pct(F(80), F(265)), 0)))), '(265 − 80) ÷ 80 × 100 = %s%%' % fmt(pct(F(80), F(265)), 2, True), 'the right method with a slip in rounding, or no % sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that there may be asymmetric information in the market for used cars.',
           ['Asymmetric information: the seller knows more about the faults of a car than the buyer does',
            'Table 1: 62% of cars bought through a newspaper advert needed repairs, against 37% of those bought from a friend or relative',
            'Figure 1: repairs after buying from a stranger cost about $265, more than three times as much as after buying from a friend ($80)',
            'A friend has a reason to tell the truth about faults. A stranger who will never meet the buyer again can stay silent',
            'If buyers cannot tell good cars from bad ones, they offer less for all of them, and owners of good cars may prefer to sell to people they know',
            'Good answers note that the evidence is not proof: cars sold through adverts may be of a different type or price, and the buyers may have known that they were worse'],
           'Real data, checked 24 Dec 2026: J. Lacko, Product quality and information in the used car market, US Federal Trade Commission, 1986 (cars aged 8 to 15 years). The study found no clear difference for newer cars.')
    f = chart('Average number of gym visits a month by people with a monthly contract at three gyms in the United States, by month of membership', list(range(1, 7)), [('Visits', [F(x, 100) for x in (345, 546, 489, 457, 442, 432)])], 'Visits a month', ymin=0, xlabel='Month of membership', fmt_=lambda v: '%.2f' % v, show=[(0, i) for i in range(6)], source='Source: DellaVigna and Malmendier, American Economic Review, 2006')
    T.pair(BI, (1910, '01 needs a cost per visit under two tariffs from a chart and a table; 02 separates bounded self-control from lack of information, which weak answers in 2019 did not'), 'AQA 2019 P1 Q09 (data shape)', 'The person I meant to be',
           [table('Table 1: Prices at the same gyms (US$)', ['Tariff', 'Average price', 'How it is paid'], [['Contract', '75.26', 'Each month'], ['Ten-visit pass', '10.00', 'For each visit'], ['Single visit', '12.00', 'For each visit']], source='Source: DellaVigna and Malmendier, 2006. Asked in a survey, members expected to make 9.5 visits a month')], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate how much more an average member with a contract paid in month 6 than if they had used a ten-visit pass. Give your answer to the nearest cent.',
           calc2('$32.06', '4.32 visits × $10.00 = $43.20; $75.26 − $43.20 = $32.06', 'the right cost with the pass ($43.20), or the right method with one slip; OR single visits (4.32 × $12.00 = $51.84, a difference of $23.42)'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that many members did not behave rationally.',
           ['A rational consumer compares costs and benefits and chooses the cheapest way to get the same thing',
            'The contract is worth having only for more than $75.26 ÷ $10 = about 7.5 visits a month',
            'Figure 1: the average was never above 5.46 visits, and was 4.32 in month 6, so the average visit cost about $17 instead of $10',
            'Table 1: the prices were known, so this is not a lack of information about price',
            'Members expected 9.5 visits. They were too hopeful about their own future behaviour: bounded self-control',
            'Good answers note that the figures are averages, so the contract did pay for some, and that it may be partly rational: some may sign a contract to push themselves to go'],
           'Real data, checked 24 Dec 2026: S. DellaVigna and U. Malmendier, Paying not to go to the gym, American Economic Review, 2006.')
    f = chart('Employees in Great Britain who saved in a workplace pension, before and after firms had to enrol them (% of those eligible)', ['Private sector', 'Private, aged 22–29', 'Public sector'], [('2012', [F(42), F(24), F(88)]), ('2021', [F(86), F(85), F(93)])], '% of eligible employees', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(3)] + [(1, i) for i in range(3)], source='Source: Department for Work and Pensions')
    T.pair(NU, (1710, '01 a number from a share, worked backwards; 02 the effect of a default with a comparison group'), 'Nov 2021 P3 MCQ 13 (Extract A shape)', 'If you do nothing',
           [table('Table 1: Employees who saved in a workplace pension in 2021', ['Sector', 'Savers (million)', 'Share of those eligible (%)'], [['Private', '14.4', 86], ['Public', '5.6', 93]], source='Source: Department for Work and Pensions. From October 2012 firms had to enrol eligible employees, who could then opt out')], f,
           'Using the data in Extract A (Table 1), calculate how many eligible employees in the private sector did not save in a workplace pension in 2021. Give your answer in millions to one decimal place.',
           calc2('2.3 million', '14.4 ÷ 0.86 = 16.74 million eligible; 16.74 − 14.4 = 2.34 million', 'the number eligible right (16.7 million), or the right method with one slip; 14% of 14.4 million (2.0) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the default option affects people\'s decisions.',
           ['A default is what happens if a person does nothing. Before October 2012 most private employees had to choose to join a pension; afterwards they were in unless they opted out',
            'Figure 1: the share who saved in the private sector rose from 42% in 2012 to 86% in 2021',
            'In the public sector, where most were already members, it rose only from 88% to 93%, so a general change in attitudes does not explain the jump',
            'The change was greatest among young employees, from 24% to 85%. They are often the least likely to act, because retirement is far away (inertia, bounded self-control)',
            'Everyone was still free to leave, so this is a nudge and not a ban or an order',
            'Good answers note that employers must also pay in, which makes staying worthwhile, so the default may not be the only cause'],
           'Real data, checked 24 Dec 2026: DWP, Workplace pension participation and savings trends 2009 to 2021 (the 2012 rates are the published 2021 rates less the published rises).')

    # =============================== NINE-MARKERS ===============================
    T.nine(RU, (1700, 'utility to demand curve: spec 4.1.2.1, support for the demand curve only'), 'AQA 2022 P3 MCQ 21 (9-mark shape)', 'Second one half price',
           """Pizza chains and supermarkets often sell a second item at a lower price than the first. Take a restaurant where the first pizza costs £9, a second is half price and a third costs only £3. Even at these prices few customers order three. In restaurants where people pay once and eat as much as they like, an extra plate costs nothing, yet most guests stop after two or three plates. Some go on longer because they want to get their money's worth.""",
           'a second is half price', 'With the help of a diagram, explain how diminishing marginal utility may affect the price that a consumer is willing to pay.',
           'downward-sloping marginal utility curve (or individual demand curve): the value of each extra pizza falls from the first to the second to the third, so the price has to fall for more to be bought',
           ['Marginal utility is the extra satisfaction from one more unit; it falls as more is consumed in a given time',
            'A rational consumer buys another unit only if its value is at least equal to its price',
            'As each pizza is worth less, the most that the consumer will pay for it falls: the demand curve slopes down (diagram)',
            'A seller who wants to sell more units to the same person has to lower the price ([[a third costs only £3]])',
            'Beyond some point marginal utility is zero or negative, so nobody would pay for more ([[few customers order three]])',
            'Where an extra plate is free, a rational person stops where marginal utility is zero ([[an extra plate costs nothing]])',
            'Those who go on because they have already paid ([[to get their money\'s worth]]) are not rational, as the money is spent in any case',
            'Good answers separate total from marginal utility'],
           real="The prices are an example.")
    T.nine(II, (1760, '2024 P1 Q09: few linked information failure to a misallocation of resources'), 'AQA 2024 P1 Q09 (9-mark shape)', 'Paying more for the same medicine',
           """In the UK a packet of 16 ibuprofen tablets costs 35p to 50p under a supermarket's own name, and about four or five times as much under a well-known brand. Both contain the same amount of the same medicine. In 2016 an Australian court fined the maker of Nurofen because it had sold several packets for different kinds of pain, such as back pain, at a higher price, although the tablets inside were identical. The company had known this. Most of its customers had not. Pharmacists, studies show, usually buy the cheap version for themselves.""",
           'the tablets inside were identical', 'With the help of a diagram, explain how asymmetric information may lead to a misallocation of resources.',
           "demand based on the seller's claims (D1) is to the right of demand with full information (D2): price P1 and quantity Q1 are higher than P2 and Q2, so too much is produced",
           ['Asymmetric information: the seller knows more about the product than the buyer ([[Most of its customers had not]])',
            'Consumers overestimate the benefit ([[for different kinds of pain]]), so demand is higher than it would be with full information',
            'Diagram: D1 (actual) to the right of D2 (informed): quantity Q1 is above the best quantity Q2 and the price is higher',
            'Resources such as advertising and shelf space go to brands and could have made something people value more: a misallocation',
            'Those with full information choose differently ([[usually buy the cheap version for themselves]])',
            'Honest or cheaper makers lose customers',
            'The gap can be reduced by clear labels, rules on advertising and advice from pharmacists',
            'Good answers explain the effect on resources and do not only say that consumers are cheated'],
           real='Checked 24 Dec 2026: prices on Trolley.co.uk (Tesco 35p, Sainsbury\'s 50p, Nurofen £1.90). The fine was raised to A$6 million in December 2016 (Australian Competition and Consumer Commission). In the USA pharmacists choose the shop\'s own brand of headache tablets 91% of the time (Bronnenberg and others, NBER).',
           facts='the Australian Competition and Consumer Commission and shop prices')
    T.nine(NU, (1750, 'nudge drawn on a demand diagram and linked to external benefits'), 'AQA 2024 P1 Q10 (9-mark shape)', 'More water than your neighbours',
           """Water companies in the south of England expect to run short of water in dry years and are planning new reservoirs. Some have tried a cheaper method. They sent households letters that compared their use with that of similar homes nearby, with a line such as 'You used more water than most of your neighbours.' Prices did not change. In a trial with about 3,500 homes, average use fell by nearly 2% for as long as the letters came. Those who already used little cut back most, and the heaviest users hardly changed. When the letters stopped, the effect was gone within ten months. A new reservoir costs billions of pounds and floods a valley or farmland.""",
           'You used more water than most of your neighbours', 'With the help of a diagram, explain how a nudge may change the demand for a product.',
           'demand for water shifts left from D1 to D2 at an unchanged price: quantity falls from Q1 to Q2',
           ['A nudge changes how a choice is presented, without a ban and without a large change in price ([[Prices did not change]])',
            'Social norm: people compare themselves with others and do not like to stand out ([[that of similar homes nearby]])',
            'It also gives information that households did not have',
            'Demand shifts left (diagram): less is bought at the same price. A tax would have moved consumers along the curve',
            'The effect is small for each home but large in total ([[fell by nearly 2%]])',
            'There are benefits to others: a valley that need not be flooded ([[floods a valley or farmland]])',
            'It is cheap, but the effect may fade ([[the effect was gone within ten months]]), and it missed those who used most',
            'Good answers explain the behaviour behind the shift and use the diagram correctly'],
           real='Checked 24 Dec 2026: a trial with 3,461 homes in the UK found a fall of 1.8% over 29 months, which did not last after the letters ended (LSE Research Online). The plans for reservoirs and their cost are from general knowledge.',
           facts='a published trial of such letters')

    # =============================== ESSAYS ===============================
    T.essay(RU, (1910, '15 is 2019 Q09; 25 follows Nov 2021 P1 Q12, where answers had to defend a model that they knew to be unrealistic'), 'Nov 2021 P1 Q12', ('09', '10'),
            'In 2017 Richard Thaler won the Nobel Prize in economics for showing that people often do not decide as the traditional theory assumes. They put off saving, copy each other and are led by the way in which a choice is presented. Some economists conclude that the assumption of rational behaviour should be given up. However, supermarkets, airlines and governments still use models which assume that people buy less when the price goes up, and these models usually predict well.',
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
                  'Examples: the plastic bag charge of 5p (2015), where a tiny price changed habits; pensions in the UK since 2012, where a default changed them; taxes on tobacco, which cut smoking; taxi drivers who stop once they have reached a target for the day',
                  'An overall assessment of whether the assumption is of little use'],
            'Richard Thaler won the prize in 2017.')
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
                  'Examples: the FCA rules on "buy now, pay later" (July 2026); the cap on payday loans (2015); traffic-light labels on food; calorie labels on menus (2022); the rules on cladding after the fire at Grenfell Tower (2017)',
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
                  "It works on the cause: inertia is turned to the saver's advantage",
                  'Against: many stay at the minimum rate, so the default can hold down saving as well',
                  'It does not reach the self-employed, and low earners may be saving when they should repay debts',
                  'Some of the new saving may replace other saving',
                  'Alternative 1: tax relief and employer contributions: strong incentive, but costly, and most of the gain goes to higher earners',
                  'Alternative 2: compulsory saving: certain, but no freedom; harms those with low incomes or debts',
                  'Alternative 3: higher state pension paid from taxes: reaches everyone, weakens the reason to save, costly with an ageing population',
                  'Alternative 4: information and financial education: cheap, weak effect alone',
                  'Macro: more saving lowers consumption now but may finance investment',
                  'Evaluation: the default is very effective at getting people to start; how much they save depends on incentives and on income, so nudges work best with employer contributions and a decent state pension',
                  'Government failure: a default set too low by the state becomes the rate at which most people save',
                  'Examples: automatic enrolment in the UK (2012); KiwiSaver in New Zealand (2007); Australia, where employers must pay 12% of earnings into a pension; the Lifetime ISA (2017), with a 25% bonus but few users among the poor',
                  'An overall assessment of whether nudges are the best way'],
            'Checked 23 Dec 2026: DWP, Workplace pension participation and savings trends, 2009 to 2025 (about 90% of eligible employees in 2025; about 55% in 2012).')

    # =============================== CONTEXTS ===============================
    f1 = chart('Value of "buy now, pay later" purchases in the UK, 2017 to 2024 (£ billion)', ['2017', '2020', '2024'], [('Purchases', [F(6, 100), F(27, 10), F(138, 10)])], '£ billion', kind='bar', ymin=0, fmt_=lambda v: '%.2f' % v if v < 1 else '%.1f' % v, show=[(0, 1)], half=True, source='Financial Conduct Authority')
    f2 = chart('UK adults with little ability to cope with a financial shock, 2023 (%)', ['Non-users', 'Users', 'Frequent users'], [('Low financial resilience', [F(22), F(37), F(50)])], '% of each group', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, show=[(0, 1)], half=True, source='Financial Conduct Authority. Users of "buy now, pay later"')
    T.context(BI, (1900, '02 compares differences between groups; 04 asks how far adults should be protected from their own mistakes: judgement on bounded self-control that few 2024 answers reached'), 'AQA 2024 P1 Q09, Q10 (context shape)', 'Buy now, pay later', [f1, f2],
              ('Three easy payments', ["Online shoppers in the UK are often offered a choice at the checkout. They can pay the whole price now or split it into three or four payments. 'Buy now, pay later' charges no interest, and it takes only a few seconds to sign up. In 2024 about one adult in five had used it in the past year. People aged 25 to 34 use it most, and those over 65 hardly at all.",
                                       "The way in which the offer is made matters. A coat for £120 is shown as 'three payments of £40'. On some websites the button for paying later is larger and brighter than the button for paying in full. People who have never thought of the purchase as a loan may not ask how they will repay it. Users who miss a payment may be charged a fee: 11% said in 2022 that this had happened to them.",
                                       "The lenders earn most of their money from the shops and not from the shoppers. Shops pay a few per cent of each sale because customers who can spread the cost tend to buy more and are less likely to leave without paying. Lenders say that their product helps people to manage their budgets. In a survey by the Financial Conduct Authority (FCA) 46% of users said that they chose it because it was free of interest, and 40% because they could not have paid for the goods in one go."]),
              ('Should borrowers be protected?', ["Since 15 July 2026 these loans have been regulated in the UK. Lenders have to give clear information about payments and about what happens if one is missed. They have to check that a customer can afford to repay. Customers can take complaints to an ombudsman, as they can with a credit card or a bank loan. The FCA says that 11 million people use such loans and that they need the same protection as other borrowers.",
                                                  "Many users never have a problem. The typical amount owed is small, about £150, far less than the usual debt on a credit card, and it costs nothing if it is repaid on time. Some economists fear that checks will slow down or refuse careful customers. People on low incomes who are turned away may then use an overdraft or a more expensive lender instead.",
                                                  "Supporters of the rules reply that information alone is not enough. Many people know that they ought not to borrow and still do so late at night, when a sale is about to end. Charities that advise people in debt say that they often meet clients with several of these loans at once, taken out with different lenders who knew nothing of each other. Others ask where this should stop, since adults are free to spend their own money badly in many other ways."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the value of "buy now, pay later" purchases in the UK between 2020 and 2024. Give your answer to one decimal place.',
              calc2(chg(F(27), F(138)), '(13.8 − 2.7) ÷ 2.7 × 100 = %s%%' % fmt(pct(F(27), F(138)), 2, True), 'the right method with a slip in rounding, or no % sign; 511.1 (the ratio, without subtracting 100) scores 1'),
              'Explain how the data in Extract A show that some people may use "buy now, pay later" to spend more than they can afford.',
              ['Rational buyers would spend the same however the payment is divided, because the total price does not change',
               'Figure 2: 37% of users had little ability to cope with a financial shock, against 22% of people who did not use these loans',
               'Among frequent users the share was 50%, more than twice as high as among non-users',
               'So the people who borrow most often are those who may find it hardest to repay',
               'Figure 1: purchases rose from £2.7 billion in 2020 to £13.8 billion in 2024, so more people may be at risk',
               'Good answers note that the data do not show the direction of cause: people with little money may choose these loans because they are short of money, and the loans need not have made them so'],
              ('B', 'The way in which the offer is made matters', 'With the help of a diagram, explain how the way in which a choice is presented may affect the demand for a product.'),
              ['Diagram: demand shifts right from D1 to D2, so quantity rises from Q1 to Q2 (and price from P1 to P2, or at an unchanged price)',
               'Choice architecture: options are always presented in some way, and the design affects decisions',
               "Framing and anchoring: the small number is what the buyer sees ([[B:three payments of £40]]), so the coat seems cheap",
               'Position and prominence: many people take the option that is easiest to see ([[B:larger and brighter]])',
               'It takes only seconds, so there is little time to think: bounded rationality and self-control',
               'The cost is not noticed ([[B:never thought of the purchase as a loan]]), so it is underestimated',
               'These effects depend on bounded rationality and self-control; a fully rational buyer would not be affected',
               'Good answers link two or three features of the offer to the shift in demand'],
              ('C', 'adults are free to spend their own money badly', 'Using the data in the extracts and your knowledge of economics, evaluate the view that adults should be left to make their own decisions about borrowing.'),
              ['Context: purchases up from £2.7 billion to £13.8 billion in four years; half of frequent users have low financial resilience (Extract A); new rules since July 2026',
               'For: people know their own needs best; a rational person borrows when the benefit is greater than the cost',
               'Most users owe little and pay no interest ([[C:it costs nothing if it is repaid on time]]); it helps to spread the cost of large items',
               'Rules bring costs, delays and fewer choices; people may turn to worse lenders ([[C:a more expensive lender]])',
               'Moral hazard: if mistakes are always prevented, people learn less',
               'Against: imperfect information: some do not see that it is a loan ([[B:may not ask how they will repay it]])',
               'Bounded self-control: even informed people borrow too much ([[C:late at night, when a sale is about to end]])',
               'Firms design the page to use biases, so the choice is not neutral to begin with ([[B:larger and brighter]])',
               'External costs: bad debts, stress and benefits fall on families and taxpayers',
               'Policies: better information; rules on the design of the page (nudge); affordability checks; shared data on loans ([[C:who knew nothing of each other]]); a cap on charges',
               'Government failure: checks may exclude poor but careful users, and rules came years after the market had grown',
               'Examples: the cap on payday loans (2015), after which most payday lenders left the UK market; automatic pension enrolment; the limits on online slot machines (2025); credit cards, regulated for decades',
               'Evaluation: leave small, clear loans to adults, but make the presentation neutral and require quick checks above a limit; freedom of choice means little if the page is designed to mislead',
               'An overall assessment of whether adults should be left to decide'],
              'Checked 24 Dec 2026: the value of purchases in 2017 and 2024, the number of users, the rules of July 2026, the fees, the amounts owed, the reasons and the figures for financial resilience are from the FCA (research note on deferred payment credit and later press releases); £13.8 billion is the FCA figure as reported by Business Expert. The £2.7 billion for 2020 is from the Woolard Review (FCA, February 2021). The way in which offers are designed is from general knowledge. The coat is an example.',
              facts='the Financial Conduct Authority')

    f1 = chart('Fall in electricity use after letters comparing homes with their neighbours, USA (%)', ['Lowest tenth', 'Average', 'Highest tenth'], [('Fall in use', [F(3, 10), F(2), F(63, 10)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 1)], half=True, source='Allcott, 2011. Tenths: by earlier use of electricity')
    f2 = chart('Homes that chose green electricity in a German trial (%)', ['If they had to ask for it', 'If it was the default'], [('Chose green electricity', [F(72, 10), F(691, 10)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, fig=2, half=True, source='Ebeling and Lotz, 2015')
    T.context(NU, (1910, '02 reads two trials for what makes a nudge work; 04 compares a nudge with a price in detail: the weakness examiners named in 2024 Q10'), 'AQA 2024 P1 Q10 (context shape)', 'Nudging households to save energy', [f1, f2],
              ('Your neighbours use less', ["In 2008 a company called Opower began to send letters to thousands of American homes on behalf of their electricity suppliers. Each letter showed how much electricity the household had used, compared with similar homes nearby. Those who had used less than most got a smiling face. All were given a few simple tips. The economist Hunt Allcott studied letters sent to about 600,000 homes. On average they cut their use by 2%. To get the same result by raising the price, he estimated, would have needed a rise of 11% to 20% for a short time.",
                                            "Letters are cheap to print and nobody has to do anything. People save energy because they do not want to do worse than others, or because they had never known how much they were using. The idea has been copied in many countries, including the UK.",
                                            "Another kind of nudge changes what happens to people who do nothing. In a trial in Germany some customers who signed up online were given electricity from wind and sun, which cost slightly more, unless they cleared a box. Others were given the ordinary kind unless they ticked one. All were free to choose. The box made far more difference than any advertising campaign could have done, and most of those who kept green power said that they knew what they had bought."]),
              ('Is a nudge enough?', ["Critics say that such results are too small for the size of the problem. The UK has promised to bring its emissions down to net zero by 2050, and a cut of 2% in the electricity used by homes goes only a short way. The effect of a letter also tends to fade between one letter and the next, while people who face a higher price for years buy better appliances, insulate their homes and change their heating.",
                                       "Europe saw this in 2022, when the price of gas and electricity soared after Russia's invasion of Ukraine. Households in the UK cut their use of gas by more than a tenth. But the higher price did not fall on everyone in the same way. Families in large, badly insulated flats paid far more and could not ask for a new boiler, since the flat belonged to a landlord. The government spent tens of billions of pounds on holding bills down.",
                                       "Politicians like nudges because they are cheap and because hardly anybody complains about a letter. Some economists worry that this is the main attraction, and that small nudges take the place of taxes and rules that would do more. Others ask whether people who did not notice the box really made a choice. Supporters answer that every form must have some starting position, and that it may as well be the one that does the least harm."]),
              'Using the data in Extract A (Figure 2), calculate the ratio of the share of homes with green electricity when it was the default to the share when they had to ask for it. Give your answer to two decimal places.',
              calc2('9.60 to 1', '69.1 ÷ 7.2 = 9.597', 'the right method with a slip in rounding, or 9.6; 0.10 (the wrong way round) scores 0'),
              'Explain how the data in Extract A show that the effect of a nudge may depend on how it is designed and on whom it reaches.',
              ['A nudge changes how a choice is presented, without a ban or a large change in price',
               'Figure 1: homes that had used the most electricity cut their use by 6.3%, but those that had used the least by only 0.3%, so the same letter had a very different effect',
               'High users have more to save and are told that they do worse than their neighbours; low users are told that they are already doing well',
               'Figure 2: with green electricity as the default 69.1% had it, against 7.2% when they had to ask, a difference of about 62 percentage points',
               'So a default, which needs no action, had a far larger effect than a letter, which asks people to do something',
               'Good answers note that the two trials measure different things in different countries (use of electricity and choice of tariff), so they cannot be compared directly'],
              ('B', 'unless they cleared a box', 'With the help of a diagram, explain how a default option may increase the consumption of a good with external benefits.'),
              ['Diagram: positive externality in consumption: MSB above MPB; the default shifts MPB (demand) to the right, so quantity rises from Q1 towards the social optimum',
               'Green electricity reduces pollution, which benefits people who do not pay for it, so the market consumes too little',
               'A default is what people get if they do nothing',
               'Inertia, limited attention and the view that the default is recommended keep people where they are: 69.1% against 7.2% (Extract A)',
               'Choice remains free ([[B:All were free to choose]])',
               'The price difference is small ([[B:which cost slightly more]]); with a large one more people would leave',
               'Good answers link the behaviour to the diagram and to the external benefit'],
              ('C', 'small nudges take the place of taxes and rules', 'Using the data in the extracts and your knowledge of economics, assess the view that nudges are a better way than higher prices to reduce the use of electricity.'),
              ['Context: negative externality from power stations that burn gas or coal; the use of electricity is above the social optimum (diagram)',
               'For nudges: cheap ([[B:Letters are cheap to print]]), popular ([[C:hardly anybody complains about a letter]]), no loss for poor families',
               'They work on real causes: lack of information ([[B:had never known how much they were using]]) and social norms',
               'Freedom of choice; defaults have large effects (69.1% took green power)',
               'Against nudges: small, 2% on average (Extract A), and they tend to fade ([[C:tends to fade between one letter and the next]])',
               'Too small for the target ([[C:goes only a short way]])',
               'Consent: do people choose if they do not notice? ([[C:who did not notice the box]])',
               'For higher prices: a bigger effect ([[C:by more than a tenth]]), which grows as demand becomes more elastic in the long run; makes the polluter pay; a tax raises revenue',
               'They reward lasting changes: insulation and better appliances',
               'Against prices: regressive; tenants cannot invest ([[C:the flat belonged to a landlord]]); unpopular',
               'Government failure: holding bills down for everyone weakens the incentive to save ([[C:tens of billions of pounds]])',
               'Paying the revenue back to each home can protect the poor',
               'Demand is price inelastic in the short run: a rise of 11% to 20% for a short time does no more than a letter',
               "Examples: Opower; Germany's payment in 2022, based on past use, which kept the full price for each extra unit; smart meters in the UK; Sweden's carbon tax (1991); the EU rule on energy labels for appliances",
               'Evaluation: nudges are a useful, cheap addition, but not better: for a cut of the size needed the price has to do most of the work, with payments to protect poor families',
               'An overall assessment of whether nudges are better than higher prices'],
              'Checked 24 Dec 2026: the averages, the 6.3% and 0.3%, and the price rise of 11% to 20% are from the abstract of Hunt Allcott, "Social Norms and Energy Conservation" (Journal of Public Economics, 2011). Also Felix Ebeling and Sebastian Lotz in Nature Climate Change (2015); its abstract, checked on the same day, reports a rise of nearly ten times. Other figures are from general knowledge, rounded.',
              facts='Allcott, 2011, and Ebeling and Lotz, 2015')
