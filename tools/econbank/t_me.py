"""Economic methodology and the economic problem (spec 4.1.1.1 to 4.1.1.5).

Real shapes: Nov 2021 P3 MCQ 6, 2022 P3 MCQ 1 and 3, 2023 P3 MCQ 2 (28% right), 2025 P3 MCQ 2, 3 and 8 (about 30% right).
Paper 1 has never set a whole context or essay on this section, so those borrow the shape of neighbouring topics. What, how
and for whom to produce (4.1.1.2) has never been tested at all."""
import math
from topic import *

ME, AR, SC, PP = ('Economic methodology', 'Economic activity and resources', 'Scarcity, choice and opportunity cost', 'Production possibility diagrams')
XL, YL = 'Consumer goods', 'Capital goods'
def ppb(a, b, lab, **o):
    """quarter ellipse from (0, b) to (a, 0)"""
    return ([(a * math.sin(t * math.pi / 60), b * math.cos(t * math.pi / 60)) for t in range(0, 31)], lab, 4, -8)
def on(a, b, x): return b * math.sqrt(1 - (x / a) ** 2)
def ppd(lines, alt, guides=(), pts=(), xl=XL, yl=YL): return sketch(lines, xl, yl, alt, guides=list(guides), pts=list(pts))

def register(B):
    T = Topic(B, 'Economic methodology and the economic problem', 'me')

    # =============================== METHODOLOGY ===============================
    T.mc(ME, (1560, 'normative recognised by "should": the easiest form of 2022 P3 Q1'), 'AQA 2022 P3 MCQ 01 (shape)', 'Which one of the following is a normative statement?', 'The government should spend more on nursery schools', ['Nursery schools employ fewer people than hospitals do', 'Spending on nursery schools has doubled in ten years', 'Nursery places are cheaper in France than in the UK', 'If nursery places were free, more parents would work'],
         'A normative statement contains a value judgement about what ought to happen, so evidence alone cannot settle it. The others can be tested against facts, and so can a prediction such as "if fees rise, fewer parents will work".')
    T.mc(ME, (1660, '2022 P3 Q1 twin: positive does not mean true'), 'AQA 2022 P3 MCQ 01', '"The UK produces more steel than China." This statement is', 'positive, although it is false', ['normative, because it is false', 'normative, because it compares two countries', 'positive, because it is true', 'neither positive nor normative, because it is false'],
         'A positive statement is one that can be tested with evidence. This one can be, and the test shows that it is wrong. Many students think that a positive statement must be true, but true and false positive statements both exist.')
    T.mc(ME, (1650, '2025 P3 Q3 twin'), 'AQA 2025 P3 MCQ 03', 'An economist thinks that higher bus fares cause people to drive more. What should be done next, according to the scientific method?', 'Collect data to see whether driving rises when fares go up', ['Ask the government to lower bus fares', 'Look only for cities where the idea is true', 'Publish the idea as an economic law', 'Decide whether it is right for people to drive'],
         'The idea is a hypothesis. It has to be tested by comparing what it predicts with evidence. If the evidence does not fit, the hypothesis is changed or dropped. Looking only for examples that agree is not a test.')
    T.mc(ME, (1600, 'social against natural science'), 'Spec 4.1.1.1 (MCQ shape)', 'Why is it often harder to test a theory in economics than in chemistry?', 'Economists can rarely repeat an event with everything else unchanged', ['Economic theories do not make predictions', 'Economists do not use data', 'Economists do not use mathematics', 'People always behave in the same way'],
         'A chemist can repeat an experiment and change one thing at a time. An economy has millions of people, whose behaviour changes, and many things happen at once. Economists use statistics, surveys and some experiments to deal with this.')
    T.mc(ME, (1580, 'ceteris paribus'), 'Spec 4.1.1.1 (MCQ shape)', 'A model says that a rise in price reduces the quantity demanded, ceteris paribus. What does "ceteris paribus" mean?', 'Other things stay the same', ['All consumers are rational', 'In the long run', 'On average', 'Without help from the government'],
         'The model looks at the effect of price alone, while income, tastes and other prices do not change. If sales rise after a price rise, the model may still be right: something else, such as income, may have changed.')
    T.mc(ME, (1640, 'value judgements behind disagreement'), 'Spec 4.1.1.1 (MCQ shape)', 'Two economists agree that a tax on second homes would raise £2 billion and reduce building by 1%. One supports the tax and the other opposes it. What best explains this?', 'They give different weight to fairness and to output', ['One of them has made an arithmetical mistake', 'One of them does not understand opportunity cost', 'They are using different data', 'They disagree about the effects of the tax'],
         'They agree on the positive question of what the tax would do. They differ on the normative question of whether the gain is worth the loss. More evidence would not end this argument, because it depends on value judgements.')
    T.mc(ME, (1650, 'moral and political judgements in policy'), 'Nov 2021 P3 Q33 (MCQ shape)', 'A government\'s advisers show that ending free school meals would save money and have little effect on exam results. Ministers keep the meals. Which is the best explanation?', 'They made a moral judgement that no child should go hungry', ['Economic evidence is always wrong', 'Ministers may not use evidence from advisers', 'The advisers made a normative statement', 'The meals have no opportunity cost'],
         'Evidence can show the effects of a choice, but the best option also depends on moral and political judgements about what matters. The meals do have an opportunity cost: what the money could have paid for instead.')
    T.mc(ME, (1670, 'what evidence would refute a hypothesis'), 'AQA 2025 P3 MCQ 03 (shape)', 'A hypothesis states that a higher minimum wage always reduces employment. Which evidence would show that it is false?', 'One reliable study in which the wage rose and employment did not fall because of it', ['A poll in which most workers support a minimum wage', 'A study in which employment fell after the wage rose', 'An economist who says that low pay is unfair', 'The fact that many countries have no minimum wage'],
         'The word "always" means that a single sound counter-example is enough. Evidence that fits the hypothesis does not prove it, since the next case may be different. Opinions about fairness are normative and do not test it.')
    T.num(ME, (1740, 'sorts four statements at once, two of them traps: a false fact and a prediction'), 'AQA 2022 P3 MCQ 01 (shape)', 'Here are four statements.\n\n1. Rent controls reduce the number of homes to let.\n2. Rents in London are too high.\n3. All homes in the UK are owned by the state.\n4. A tax on empty homes would be the fairest way to help tenants.\n\nHow many of these statements are positive?', 2, [0, 1, 3, 4], lambda v: num(v),
          'Statements 1 and 3 are positive, because evidence can show whether they are right. Statement 3 is false, but it is still positive. "Too high" and "fairest" are value judgements, so 2 and 4 are normative. Words such as "too" can hide an opinion in what looks like a fact.')
    T.num(ME, (1910, 'uses one group as the control for another: a natural experiment, which no paper has set in numbers'), 'AQA 2025 P3 MCQ 03 (shape)', 'Region A raised its minimum wage. Region B, which is very similar, did not. Employment in cafes was 200 000 in A and 150 000 in B before the change, and 206 000 in A and 159 000 in B a year later.\n\nWhat is the best estimate of the effect of the minimum wage on employment in A?', -6000, [6000, -3000, 3000, -47000], lambda v: ('A fall of %s' if v < 0 else 'A rise of %s') % num(abs(v)),
          'Region B shows what would have happened without the change: growth of 9 ÷ 150 = 6%. At 6% A would have reached 212 000. It reached 206 000, so the policy seems to have cost 6 000 jobs, although employment rose. Comparing the two rises (6 000 and 9 000) gives 3 000, but the regions are not the same size.')

    # =============================== ACTIVITY AND RESOURCES ===============================
    T.mc(AR, (1550, 'purpose of economic activity: untested spec point 4.1.1.2'), 'Spec 4.1.1.2 (MCQ shape)', 'What is the central purpose of economic activity?', 'To produce goods and services that satisfy needs and wants', ['To give every person a job', 'To give firms the highest possible profit', 'To raise as much tax as possible', 'To use up all of a country\'s resources'],
         'People work, invest and trade in order to have food, homes, health care and entertainment. Jobs, profits and taxes are means to that end. Producing goods that nobody wants would give people work without making them better off.')
    T.mc(AR, (1580, 'capital as a factor of production'), 'Spec 4.1.1.3 (MCQ shape)', 'Which one of the following is capital, as economists use the word for a factor of production?', 'A baker\'s oven', ['A baker\'s bank loan', 'A baker\'s skill', 'Shares in a bakery', 'Wheat growing in a field'],
         'Capital means goods that have been made and are used to make other goods and services. Money and shares are ways to finance capital. Skill belongs to labour, and what nature provides is land.')
    T.mc(AR, (1600, 'enterprise'), 'Spec 4.1.1.3 (MCQ shape)', 'Which activity is an example of enterprise as a factor of production?', 'Risking savings to open the first ice rink in a town', ['Driving a delivery van for a weekly wage', 'Lending money to a bank at a fixed rate', 'Letting a field to a farmer', 'Repairing machines in a factory'],
         'An entrepreneur brings the other factors together, decides what to produce and carries the risk. The reward is profit. The other people receive wages, interest or rent, and are paid what was agreed even if the business does badly.')
    T.mc(AR, (1620, 'what, how, for whom: how'), 'Spec 4.1.1.2 (MCQ shape)', 'A country has decided to build a railway. It now has to choose between using thousands of workers with shovels or a few large machines. Which basic economic question is it answering?', 'How to produce', ['For whom to produce', 'What to produce', 'When to consume', 'Whether resources are scarce'],
         'Every economy has to decide what to produce, how to produce it and who will receive it. The choice between labour and machines is about the method. It should depend on how scarce, and so how expensive, each factor is.')
    T.mc(AR, (1640, 'for whom in a market economy'), 'Spec 4.1.1.2 (MCQ shape)', 'In a pure market economy, what decides for whom goods are produced?', 'How much income and wealth people have to spend', ['How much each person needs', 'The order in which people ask', 'The votes of the citizens', 'The wishes of the workers who make them'],
         'Goods go to those who are willing and able to pay. Income depends on the factors that a person owns and on what they are worth to firms. Someone in great need but without money would receive nothing, which is one argument for governments to act.')
    T.mc(AR, (1760, '2023 P3 Q2 twin: 28% right, 65% chose the option about non-renewable resources'), 'AQA 2023 P3 MCQ 02', 'Why do economists say that the natural environment has an opportunity cost when it is used?', 'It is scarce, so using it in one way means giving up another', ['All natural resources are non-renewable', 'Governments charge for all use of the environment', 'It is not a factor of production', 'It was created without using labour'],
         'A valley can be a reservoir, a wood or a road, but not all three. In 2023 about two thirds of students chose the answer that said natural resources cannot be renewed. Forests, fish and wind can be. Even they are scarce, and it is scarcity that creates opportunity cost.')
    T.mc(AR, (1610, 'renewable resource'), 'AQA 2023 P3 MCQ 02 (shape)', 'Which one of the following is a renewable resource that can still run out if it is badly managed?', 'Fish in the sea', ['Coal', 'Copper', 'Crude oil', 'Sunlight'],
         'Fish stocks renew themselves if enough are left to breed, but too much fishing can destroy them. Coal, copper and oil exist in fixed amounts. Sunlight cannot be used up, however much of it people use today.')
    T.num(AR, (1650, 'reward to enterprise as what is left'), 'AQA 2025 P3 MCQ 08 (shape)', 'In one year a firm sells goods worth £500 000. It pays £90 000 for materials, £240 000 in wages, £60 000 in rent and £40 000 in interest.\n\nWhat is left as the reward to enterprise?', 70000, [110000, 160000, 170000, 410000], lambda v: money(v, 0),
          '500 000 − 90 000 − 240 000 − 60 000 − 40 000 = £70 000. Wages are the reward to labour, rent to land and interest to capital. Profit goes to the entrepreneur, who gets what remains and may get nothing at all.')
    T.num(AR, (1920, 'choice of technique when a factor price changes: six costs to work out and two choices to compare; untested "how to produce"'), 'Spec 4.1.1.2 (MCQ shape)', 'A firm can make a batch of goods in three ways.\n\n' + tab(['Method', 'Workers', 'Machines'], ['P', '10', '2'], ['Q', '6', '5'], ['R', '3', '9']) + '\n\nA machine costs £300. The wage rises from £200 to £450 for each worker. The firm always uses the cheapest method.\n\nBy how much does the cost of a batch rise?', 1450, [2500, 1500, 1600, 750], lambda v: money(v, 0),
          'At £200 the costs are P £2 600, Q £2 700 and R £3 300, so the firm uses P. At £450 they are P £5 100, Q £4 200 and R £4 050, so it uses R. The cost rises by 4 050 − 2 600 = £1 450. If it had kept method P, the rise would have been £2 500. When one factor becomes dearer, firms use less of it.')

    # =============================== SCARCITY ===============================
    T.mc(SC, (1550, 'the fundamental economic problem'), 'Spec 4.1.1.4 (MCQ shape)', 'What is the fundamental economic problem?', 'Resources are limited but wants are unlimited', ['Governments spend more than they collect in taxes', 'Prices tend to rise over time', 'Some people are richer than others', 'There are not enough jobs for everyone'],
         'Because resources are scarce, every society has to choose which wants to satisfy. Unemployment, inflation and inequality are economic problems too, but scarcity would remain even if all of them were solved.')
    T.mc(SC, (1570, 'opportunity cost: definition in use'), 'Spec 4.1.1.4 (MCQ shape)', 'A council has land that could be used for a park, a school or a car park. It prefers the park, then the school, then the car park. What is the opportunity cost of building the park?', 'The school', ['The car park', 'The money spent on the park', 'The school and the car park', 'The wages of the park keepers'],
         'Opportunity cost is the next best alternative that is given up. Only one of the other uses could have taken place, so the cost is the school alone and not both. It is measured by what is lost and not by the money spent.')
    T.num(SC, (1640, 'next best of several uses, not the total'), 'AQA 2025 P3 MCQ 08 (shape)', 'Mei has one free evening. She could earn £45 in a cafe, earn £60 teaching the piano, or sell old clothes for £35. She decides to stay at home and read.\n\nWhat is the opportunity cost of her evening of reading?', 60, [35, 45, 0, 140], lambda v: money(v, 0),
          'She could have done only one of the three, and the best of them would have earned her £60. Adding them up (£140) counts evenings that she does not have. Reading costs no money, but it is not free.')
    T.mc(SC, (1650, 'free to the user is not free to society'), 'AQA 2023 P3 MCQ 02 (shape)', 'A city gives a free concert in its main square. Which statement is correct?', 'The concert has an opportunity cost, because it uses scarce resources', ['The concert has no opportunity cost, because nobody pays', 'The concert has no opportunity cost, because the square is public', 'The concert is a free good, because the price is zero', 'The opportunity cost falls only on people who do not attend'],
         'Musicians, electricity and police time could have been used for something else, and taxpayers pay for them. A free good, such as air on a windy hill, has no opportunity cost because using it takes nothing away from any other use.')
    T.mc(SC, (1610, 'scarcity against shortage'), 'Spec 4.1.1.4 (MCQ shape)', 'Which statement about scarcity is correct?', 'Rich countries face scarcity as well as poor ones', ['A good is scarce only if shops have run out of it', 'Scarcity ends when a country is rich enough', 'Scarcity exists only when a price is held below equilibrium', 'Scarcity exists only for non-renewable resources'],
         'Scarcity means that there are not enough resources to satisfy all wants. This is true everywhere, even if shops are full. A shortage is something different: demand is greater than supply at the current price, and a higher price can remove it.')
    T.num(SC, (1690, 'full cost of a choice: fees and lost earnings, leaving out costs that would be paid anyway'), 'AQA 2025 P3 MCQ 08 (shape)', 'Sam is thinking of taking a three-year degree. Fees are £9 500 a year. Food and rent would cost £11 000 a year whether Sam studies or works. In a job Sam would earn £22 000 a year after tax.\n\nIgnoring any gain from the degree, what does it cost Sam in total?', 94500, [28500, 127500, 66000, 61500], lambda v: money(v, 0),
          'Each year Sam pays £9 500 and gives up £22 000: £31 500 a year and £94 500 over three years. Food and rent are the same in both cases, so they are not a cost of the degree. Forgetting the lost earnings is the usual mistake.')
    T.num(SC, (1770, '2025 P3 Q8 twin: about 30% right, over 60% left out the opportunity cost of capital'), 'AQA 2025 P3 MCQ 08', 'Rosa invests £150 000 of her own money in a shop. In a year the shop\'s revenue is £420 000 and its bills come to £355 000. She could have earned 12% on her money in another business with the same risk.\n\nWhat is the shop\'s economic profit?', 47000, [65000, 18000, 83000, -85000], lambda v: ('−' if v < 0 else '') + '£' + num(abs(v)),
          'Revenue less bills is £65 000. The opportunity cost of her capital is 12% of £150 000 = £18 000. Economic profit is 65 000 − 18 000 = £47 000. In 2025 only about 30% took off the cost of capital. Over 60% stopped at the first subtraction.')
    T.num(SC, (1710, 'opportunity cost as a ratio, turned round: 2023 P3 Q22 idea (31% right)'), 'AQA 2023 P3 MCQ 22 (shape)', 'With all its resources a country can make either 40 ships or 1 000 tractors a year. It can also make any mixture of the two at a constant rate of exchange.\n\nWhat is the opportunity cost of one tractor?', F(4, 100), [25, F(4, 10), 40, F(25, 1000)], lambda v: '%s ships' % (num(v) if v == int(v) else ('%.3f' % float(v)).rstrip('0')),
          '1 000 tractors cost 40 ships, so one tractor costs 40 ÷ 1 000 = 0.04 of a ship. One ship costs 25 tractors, which is the answer to the opposite question. Examiners say that students should always work out the ratio in the direction that is asked.')
    T.mc(SC, (1630, 'opportunity cost in public spending'), 'Spec 4.1.1.4 (MCQ shape)', 'A government says that a new hospital will cost nothing, because the builders would otherwise be unemployed. When would this be close to the truth?', 'When the builders and materials have no other use', ['When the hospital is paid for by borrowing', 'When the hospital is paid for by income tax', 'When the patients do not have to pay', 'When the prices of materials are rising'],
         'Opportunity cost is what the resources could have produced instead. If they would have been idle, little is given up. Borrowing or taxes only change who pays and when. In a full economy the builders would have been taken from other work.')
    T.num(SC, (1910, 'choice changes when two prices move; the cost is measured against the new next best use, not the old one'), 'AQA 2025 P3 MCQ 08 (shape)', 'A farmer has 30 hectares of land. Each year a hectare earns £900 under wheat, £700 under barley and £500 under trees. Then the price of wheat falls, which cuts its return by 10%, and the government pays a subsidy of £350 a year for each hectare of trees.\n\nWhat does the farmer gain in a year from planting trees rather than using the land in its next best way?', 1200, [10500, 4500, -1500, 25500], lambda v: ('−' if v < 0 else '') + '£' + num(abs(v)),
          'After the changes a hectare earns £810 under wheat, £700 under barley and 500 + 350 = £850 under trees. The next best use is wheat, so the gain is £40 a hectare: 30 × 40 = £1 200. The subsidy itself is £10 500, but most of it only makes up for what the land could have earned in another way.')

    # =============================== PPDs ===============================
    y1, y2 = on(84, 88, 30), on(84, 88, 60)
    f = ppd([ppb(84, 88, '')], 'Production possibility boundary with consumer goods on the horizontal axis and capital goods on the vertical axis; point X at C1, K1 and point Y at C2, K2, further right and lower', [(30, y1, 'C₁', 'K₁'), (60, y2, 'C₂', 'K₂')], [(30, y1, 'X', 8, -4), (60, y2, 'Y', 8, -4)])
    T.mc(PP, (1650, 'Nov 2021 P3 Q6 and 2025 P3 Q2 twin: the cost is a distance on the other axis'), 'AQA 2025 P3 MCQ 02', 'Figure 1 shows the production possibility boundary of an economy, which moves from X to Y.\n\nWhat is the opportunity cost of the extra consumer goods?', 'K₁ − K₂ of capital goods', ['C₂ − C₁ of consumer goods', 'K₁ of capital goods', 'K₂ of capital goods', 'C₂ of consumer goods'],
         'To make more consumer goods the economy gives up some capital goods: output of these falls from K₁ to K₂. The distance from C₁ to C₂ is the gain and not the cost. The economy still makes K₂ of capital goods, so the whole of K₁ has not been lost.', f)
    yb = on(84, 88, 50)
    f = ppd([ppb(84, 88, '')], 'Production possibility boundary with point A inside it, point B on it and point C outside it', [], [(34, 36, 'A', 8, -4), (50, yb, 'B', 8, -4), (74, 72, 'C', 8, -4)])
    T.mc(PP, (1570, 'point inside the boundary'), 'AQA 2025 P3 MCQ 02 (shape)', 'Figure 1 shows a production possibility boundary and three points.\n\nWhat does point A show?', 'Some resources are unemployed or badly used', ['The economy cannot produce this combination', 'The economy has no scarce resources', 'The economy has run out of capital goods', 'The economy is productively efficient'],
         'At A the economy could make more of both goods without giving anything up, so there is no opportunity cost of moving towards the boundary. This is the position in a recession. B is productively efficient, and C cannot be reached with present resources.', f)
    T.mc(PP, (1600, 'how a point outside could be reached'), 'AQA 2025 P3 MCQ 02 (shape)', 'Figure 1 shows a production possibility boundary and three points.\n\nWhich change could allow the economy to produce at point C in the future?', 'Investment in better technology', ['A cut in unemployment', 'A move of workers from one industry to the other', 'A rise in consumer spending', 'A rise in the price level'],
         'C lies beyond the boundary, so it needs more or better resources: long-run growth that shifts the boundary outwards. Putting unemployed people to work moves the economy only as far as the boundary, for example from A to B.', f)
    x1, x2 = 22, 66
    f = ppd([ppb(84, 88, '')], 'Production possibility boundary, bowed outwards, with point P where it is flat and point Q where it is steep', [], [(x1, on(84, 88, x1), 'P', 8, -5), (x2, on(84, 88, x2), 'Q', 8, -4)])
    T.mc(PP, (1690, '2022 P3 Q3 twin (over 65% right): slope as opportunity cost'), 'AQA 2022 P3 MCQ 03', 'Figure 1 shows a production possibility boundary.\n\nWhich statement is correct?', 'One more consumer good costs more capital goods at Q than at P', ['One more consumer good costs more capital goods at P than at Q', 'One more consumer good costs the same at P and at Q', 'The economy is more productively efficient at P than at Q', 'There is no opportunity cost at P'],
         'The boundary is steeper at Q, so each extra consumer good means giving up more capital goods. This happens because the resources that are moved last are the least suited to making consumer goods. Both points are on the boundary, so both are productively efficient.', f)
    T.mc(PP, (1620, 'shift outwards'), 'Spec 4.1.1.5 (MCQ shape)', 'Which change would shift a country\'s production possibility boundary inwards?', 'Young workers emigrate in large numbers', ['A fall in exports', 'A recession that closes shops for a year', 'A rise in the school leaving age that later raises skills', 'A switch from making cars to making buses'],
         'The boundary depends on the quantity and quality of resources, and labour is one of them. A recession or weaker exports leave resources unused, which is a point inside the boundary. Switching between goods is a movement along it.')
    T.mc(PP, (1650, 'shift of one intercept only'), 'Spec 4.1.1.5 (MCQ shape)', 'A new seed doubles the harvest from each hectare of wheat. It has no effect on other industries. What happens to a boundary that shows wheat on one axis and steel on the other?', 'It moves out on the wheat axis and stays put on the steel axis', ['It moves out by the same amount on both axes', 'It moves out on the steel axis only', 'It does not move, but the economy moves along it', 'It moves inwards on the steel axis'],
         'If all resources make steel, the seed makes no difference, so that end does not move. The more wheat is grown, the bigger the gain. The country can still have more of both goods, because it needs less land and labour for the same amount of wheat.')
    T.mc(PP, (1720, 'productive against allocative efficiency on the boundary: the spec sentence that students find hardest'), 'Spec 4.1.1.5 (MCQ shape)', 'An economy uses all its resources in the best way to make 90% tanks and 10% food. Its people are hungry and do not want tanks. How would an economist describe this?', 'Productively efficient but not allocatively efficient', ['Allocatively efficient but not productively efficient', 'Both productively and allocatively efficient', 'Neither productively nor allocatively efficient', 'Dynamically efficient, because tanks last a long time'],
         'The economy is on its boundary: it cannot make more of one good without less of the other. But the mixture is not the one that people want, so resources are misallocated. Every point on the boundary is productively efficient, but not every point is allocatively efficient.')
    T.mc(PP, (1630, 'present against future'), 'Spec 4.1.1.5 (MCQ shape)', 'Two countries have the same production possibility boundary for consumer goods and capital goods. Country A chooses to make many more capital goods than Country B. What is the most likely result after ten years?', 'A\'s boundary will be further out than B\'s', ['A will have had higher consumption in every year', 'A will have more unemployed resources than B', 'B\'s boundary will be further out than A\'s', 'The two boundaries will still be the same'],
         'Capital goods raise future capacity. A gives up some consumption now in return for being able to produce more of everything later. B enjoys a higher standard of living at first and may fall behind.')
    t = tab(['Point', 'A', 'B', 'C', 'D', 'E'], ['Food (tonnes)', '0', '100', '200', '300', '400'], ['Cloth (rolls)', '150', '140', '120', '85', '30'])
    T.num(PP, (1700, 'opportunity cost from a table: rising cost worked out per tonne'), 'Nov 2021 P3 MCQ 06 (shape)', 'The table shows combinations on a country\'s production possibility boundary.\n\n' + t + '\n\nWhat is the opportunity cost of each extra tonne of food when the country moves from C to D?', F(35, 100), [35, F(65, 300), F(286, 100), F(20, 100)], lambda v: '%s rolls of cloth' % (num(v) if v == int(v) else ('%.2f' % float(v))),
          'Food rises by 100 tonnes and cloth falls from 120 to 85, by 35 rolls. Each tonne costs 35 ÷ 100 = 0.35 rolls. From A to B it cost only 0.10, and from D to E it costs 0.55, so the boundary is bowed outwards.')
    T.num(PP, (1680, 'unemployed resources: how much more could be made at no cost'), 'Nov 2021 P3 MCQ 06 (shape)', 'The table shows combinations on a country\'s production possibility boundary.\n\n' + t + '\n\nThe country now makes 200 tonnes of food and 90 rolls of cloth. How many more rolls of cloth could it make without reducing its output of food?', 30, [0, 60, 50, 120], lambda v: num(v),
          'With 200 tonnes of food the country could make 120 rolls (point C). It makes 90, so it is inside its boundary, and 30 more are possible at no opportunity cost. After that, more cloth means less food.')
    T.num(PP, (1960, 'builds the best allocation from two groups with different opportunity costs: comparative advantage inside one country, harder than any table AQA has set'), 'AQA 2023 P3 MCQ 22 (shape)', 'A country has two groups of workers. Each of the 60 workers in the first group can make either 4 tonnes of food or 2 rolls of cloth a year. Each of the 40 workers in the second group can make either 3 tonnes of food or 3 rolls of cloth.\n\nThe country wants 150 rolls of cloth. What is the most food that it can also make?', 180, [90, 135, 210, 240], lambda v: '%s tonnes' % num(v),
          'A roll of cloth costs 2 tonnes of food in the first group and 1 tonne in the second, so the second group should make cloth first: 40 × 3 = 120 rolls. The other 30 rolls need 15 workers from the first group. The remaining 45 make 45 × 4 = 180 tonnes. If the first group made the cloth first, only 90 tonnes of food would be left.')

    # =============================== EXTRACT A PAIRS ===============================
    f = chart('Average number of workers in a fast-food restaurant before and after New Jersey raised its minimum wage on 1 April 1992', ['New Jersey (wage raised)', 'Pennsylvania (no change)'], [('Early 1992', [F(2044, 100), F(2333, 100)]), ('Late 1992', [F(2103, 100), F(2117, 100)])], 'Full-time equivalent workers', kind='bar', ymin=0, fmt_=lambda v: '%.2f' % v, show=[(0, 0), (0, 1), (1, 0), (1, 1)], source='Source: Card and Krueger, American Economic Review, 1994')
    T.pair(ME, (1760, '01 % change between two averages, in the right state; 02 uses one region as the test of a hypothesis: spec 4.1.1.1, never set with data'), 'Spec 4.1.1.1 (Extract A shape)', 'A test on two regions',
           [table('Table 1: The same restaurants (US$)', ['Measure', 'New Jersey before', 'New Jersey after', 'Penn. before', 'Penn. after'], [['Legal minimum', '4.25', '5.05', '4.25', '4.25'], ['Starting wage', '4.61', '5.08', '4.63', '4.62'], ['Full meal', '3.35', '3.41', '3.04', '3.03']], source='Source: Card and Krueger, 1994. Wages are for an hour')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in employment in the average restaurant in Pennsylvania between early and late 1992. Give your answer to one decimal place.',
           calc2(chg(2333, 2117), '(21.17 − 23.33) ÷ 23.33 × 100 = %s%%' % fmt(pct(F(2333), F(2117)), 2, True), 'the right method with a slip in rounding or no minus sign; −2.16 (workers) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that a higher minimum wage may not have reduced employment in New Jersey.',
           ['The usual hypothesis is that a higher minimum wage reduces employment. It predicts that employment should fall in New Jersey compared with a place where the minimum wage did not change',
            'Table 1: the legal minimum rose from $4.25 to $5.05 in New Jersey only. Starting wages there rose by about 10% and did not change in Pennsylvania, so Pennsylvania shows what might have happened without the change',
            'Figure 1: employment rose slightly in New Jersey (20.44 to 21.03) and fell in Pennsylvania (23.33 to 21.17)',
            'So the evidence does not support the hypothesis in this case. It does not prove that it is always false',
            'Economists cannot run a laboratory experiment with a whole economy, so they look for two places that are alike except for one thing',
            'Good answers question the test: other things may have differed between the states, and employment may take longer than a few months to react. Later studies of the same case reached different results'],
           'Real data, checked 24 Dec 2026: D. Card and A. Krueger, Minimum wages and employment, American Economic Review, 1994.')
    f = chart('Water taken from rivers and wells in Uzbekistan, and the amount that nature renews each year (billion cubic metres)', ['1975', '1985', '1990', '1994'], [('Water taken', [F(455, 10), F(628, 10), F(625, 10), F(581, 10)]), ('Water renewed', [F(504, 10)] * 4)], 'Billion cubic metres a year', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(4)] + [(1, 0)], source='Source: UN Food and Agriculture Organization (FAO)')
    T.pair(AR, (1720, '01 % change; 02 the environment as a scarce resource: the idea behind 2023 P3 Q2 (28% right)'), 'AQA 2023 P3 MCQ 02 (Extract A shape)', 'Where the river used to be',
           [table('Table 1: Who used the water in Uzbekistan in 1994', ['Use', 'Billion cubic metres', 'Share (%)'], [['Farming', '54.4', 94], ['Homes', '2.6', 4], ['Industry', '1.1', 2]], source='Source: FAO. Cotton was grown on 1.7 million hectares of the irrigated land')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the amount of water taken in Uzbekistan between 1975 and 1985. Give your answer to one decimal place.',
           calc2(chg(455, 628), '(62.8 − 45.5) ÷ 45.5 × 100 = %s%%' % fmt(pct(F(455), F(628)), 2, True), 'the right method with a slip in rounding, or no % sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that using water in Uzbekistan has an opportunity cost.',
           ['Opportunity cost is the next best alternative given up when a scarce resource is used',
            'Figure 1: from 1985 the country took about 58 to 63 billion cubic metres a year, but nature renewed only about 50 billion, so water was scarce',
            'In 1975 it took less than was renewed (45.5 billion), so more use for one purpose need not have reduced another',
            'Table 1: farming, much of it cotton, took 94% of the water. Homes took 4% and industry 2%',
            'So water used on fields could not be used in homes or industry, or left to flow on. The rivers of the region once fed the Aral Sea, which has largely dried up',
            'Good answers explain that even a renewable resource is scarce when more is wanted than nature renews. Some water used on fields runs back and is used again, which is how more than 100% can be taken'],
           'Real data, checked 24 Dec 2026: FAO, Aquastat country profile for Uzbekistan (1997).')
    f = chart('Interest paid on the debt of the UK central government (£ billion, prices of each year)', [2010, 2015, 2019, 2020, 2021, 2022, 2023, 2024, 2025], [('Debt interest', [F(x, 10) for x in (469, 445, 487, 419, 623, 1077, 861, 818, 976)])], '£ billion', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(9)], source='Source: Office for National Statistics')
    T.pair(SC, (1700, '01 % change; 02 opportunity cost in a budget'), 'Spec 4.1.1.4 (Extract A shape)', 'The bill that comes first',
           [table('Table 1: Public spending on education in the UK', ['Year', '£ billion (2025–26 prices)', 'Share of national income (%)'], [['2010–11', 136, '5.6'], ['2024–25', 122, '4.1']], source='Source: Institute for Fiscal Studies')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in spending on debt interest between 2010 and 2025. Give your answer to one decimal place.',
           calc2(chg(469, 976), '(97.6 − 46.9) ÷ 46.9 × 100 = %s%%' % fmt(pct(F(469), F(976)), 2, True), 'the right method with a slip in rounding, or no % sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that spending on debt interest may have an opportunity cost.',
           ['Opportunity cost: money spent on one thing cannot be spent on the next best alternative',
            'The government has to pay the interest on what it has borrowed, so this bill comes before its other choices',
            'Figure 1: debt interest was £46.9 billion in 2010 and £97.6 billion in 2025, about £51 billion more, with a peak of £107.7 billion in 2022',
            'Table 1: over almost the same years spending on education fell by £14 billion in real terms, from 5.6% to 4.1% of national income',
            'So some of the money that went to lenders could have paid for schools and colleges',
            'Good answers are careful: the figure is not corrected for inflation and the table is, other spending such as health also rose, and the government could have raised taxes or borrowed more instead'],
           'Real data, checked 24 Dec 2026: ONS series NMFX (calendar years); IFS, Annual report on education spending (the 2010–11 level is the published 2024–25 level plus the published fall of £14 billion).')
    f = chart('Capital goods as a share of output and growth of potential output in five countries, 2010 to 2025 (%)', ['P', 'Q', 'R', 'S', 'T'], [('Capital goods (% of output)', [F(x) for x in (14, 18, 22, 29, 35)]), ('Growth of capacity (% a year)', [F(x, 10) for x in (8, 17, 21, 38, 44)])], '%', kind='bar', ymin=0, fmt_=lambda v: ('%.1f' % v) if v < 10 else '%d' % v, show=[(0, i) for i in range(5)] + [(1, i) for i in range(5)])
    T.pair(PP, (1900, '01 cost per unit between two points on a boundary and in the right direction (2023 P3 Q22: 31%); 02 links the mix of output to a shift of the boundary'), 'Nov 2021 P3 MCQ 06 (Extract A shape)', 'Jam today or jam tomorrow',
           [table('Table 1: Points on the production possibility boundary of Country Q', ['Point', 'Consumer goods (million)', 'Capital goods (thousand)'], [['F', 60, 48], ['G', 75, 39], ['H', 85, 27]])], f,
           'Using the data in Extract A (Table 1), calculate the opportunity cost, in consumer goods, of each thousand extra capital goods when Country Q moves from H to G. Give your answer to two decimal places.',
           calc2('0.83 million', 'consumer goods fall by 85 − 75 = 10 million and capital goods rise by 39 − 27 = 12 thousand: 10 ÷ 12 = 0.833 million', 'the right method with a slip in rounding or no unit; 1.20 (the wrong way round) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that there is a trade-off between consumption now and consumption in the future.',
           ['A trade-off means having more of one thing only by having less of another, as along a production possibility boundary',
            'Table 1: moving from H to F raises capital goods from 27 to 48 thousand but cuts consumer goods from 85 to 60 million',
            'Figure 1: countries that make more capital goods have faster growth of capacity: 4.4% a year in T (35%) against 0.8% in P (14%)',
            'Faster growth of capacity shifts the boundary outwards, so more consumer goods can be made later',
            'So giving up consumption now makes higher consumption possible in the future',
            'Good answers use both sources and note that other things, such as skills, also affect growth'])

    # =============================== NINE-MARKERS ===============================
    T.nine(PP, (1690, 'PPD with a movement along it: the most common diagram in the topic, but never set for 9 marks'), 'Spec 4.1.1.5 (9-mark shape)', 'Engineers for submarines',
           """The UK is building new nuclear submarines at Barrow-in-Furness, a town of fewer than 70,000 people. The company that builds them employs about 15,000 people there and is still hiring. Unemployment in the town is low. Some people worry that workers will leave schools, care homes and hotels for the shipyard, where the pay is better. The government has found extra money for the submarines, but money alone does not train an engineer. Take a local builder whose best welders and electricians have gone to the shipyard. Some of the firm's own projects have had to wait.""",
           'money alone does not train an engineer', 'With the help of a diagram, explain why producing more of one good may have an opportunity cost.',
           'PPB with submarines and other goods on the axes: a movement along the boundary from X to Y, more submarines and fewer other goods, with the fall in other goods marked as the opportunity cost',
           ['Resources are scarce, and opportunity cost is the next best alternative given up',
            'A PPB shows the most that an economy can make with its present resources and technology',
            'The area is close to its boundary, because few resources are idle ([[Unemployment in the town is low]])',
            'To build submarines, skilled workers must be taken from other uses ([[will leave schools, care homes and hotels for the shipyard]])',
            'Diagram: movement along the boundary; the fall in the other goods is the opportunity cost ([[Some of the firm\'s own projects have had to wait]])',
            'Money is not the limit: spending more cannot create engineers at once',
            'The cost rises as more is built, since the workers moved are less and less suitable (bowed-out boundary)',
            'If there were unemployed resources (a point inside), more submarines could be built at little cost; training shifts the boundary outwards later'],
           real='Checked 24 Dec 2026: about 15,000 people work at the shipyard (evidence to a committee of Parliament); the population of about 67,000 and the worry about workers leaving lower-paid jobs are from Fortune, May 2025. Unemployment in the town is from general knowledge. The local builder is an example.',
           facts='evidence to Parliament and press reports (the builder is an example)')
    T.nine(AR, (1760, 'the environment as a scarce factor of production: 28% right in 2023 as an MCQ'), 'AQA 2023 P3 MCQ 02 (9-mark shape)', 'What is a peat bog worth?',
           """Peat bogs cover about 12% of the UK. They store more carbon than all the country's forests, hold back rainwater that would otherwise flood towns downstream, and are home to rare birds. For centuries most people saw them as waste land. Many were drained for grazing or dug up for garden compost, because nobody had to pay for the damage. The government now spends money on blocking the drains again, and water companies help to pay, since cleaning water from damaged bogs is expensive.""",
           'nobody had to pay for the damage', 'With the help of a diagram, explain why the natural environment can be seen as a scarce resource.',
           'PPB with environmental services on one axis and other goods (such as farm products and compost) on the other: more of the other goods means a movement along the boundary with fewer environmental services',
           ['Land includes all natural resources and is a factor of production, with labour, capital and enterprise',
            'Bogs provide services that people want: storing carbon, flood protection, wildlife ([[hold back rainwater]])',
            'They are limited and have more than one use, so they are scarce ([[drained for grazing or dug up for garden compost]])',
            'So using them for compost has an opportunity cost, though it has no price',
            'Diagram: more compost and grazing, fewer environmental services',
            'The cost becomes visible when the service is lost ([[cleaning water from damaged bogs is expensive]])',
            'Because there is no price, markets may use too much of the land for other things',
            'Scarce does not mean non-renewable: a bog can go on giving its services for ever if it is looked after, but peat takes thousands of years to form'],
           real='Checked 24 Dec 2026: ONS natural capital accounts for peatlands: about 12% of the land, more than 3 billion tonnes of carbon, and only 22% in a near-natural state or rewetted. That bogs hold more carbon than the forests of the UK, and the part played by water companies, are from general knowledge.',
           facts='the UK Office for National Statistics and Natural England')
    T.nine(PP, (1780, 'inside the boundary and a shift of it in one answer: students often confuse the two'), 'AQA 2025 P3 MCQ 02 (9-mark shape)', 'An earthquake and a strike in France and Japan',
           """In March 2011 an earthquake and a tsunami in the north-east of Japan destroyed ports, factories, railways and more than 100,000 buildings. Rebuilding took about ten years. In the winter of 1995 a strike stopped most trains, buses and post in France for about three weeks. Factories and shops lost sales because goods and workers did not arrive, but nothing was destroyed. When the strike ended, the trains ran again within days, and firms soon made up much of the output that they had lost.""",
           'nothing was destroyed', 'With the help of a diagram, explain the difference between a fall in output and a fall in productive capacity.',
           'PPB that shifts inwards after the earthquake (from PPB1 to PPB2); and a second diagram or point inside an unchanged PPB during the strike, with a move back to the boundary when it ends',
           ['The PPB shows the maximum output with given resources and technology',
            'The earthquake destroyed capital ([[destroyed ports, factories, railways]]), so capacity fell: the boundary shifts inwards',
            'The strike left resources unused ([[goods and workers did not arrive]]): output fell to a point inside the boundary, but the boundary did not move',
            'After the strike output recovers quickly by using the same resources again ([[within days]])',
            'After the earthquake capital has to be built again, which takes time and uses resources ([[about ten years]])',
            'A recession caused by low demand is like the strike: it leaves idle resources and needs no new capacity',
            'A long period of idle resources can also damage capacity, as skills are lost',
            'Good answers show both changes on the diagram and explain why the recoveries differ'],
           real='Checked 24 Dec 2026: 121,996 buildings were completely destroyed (Reconstruction Agency of Japan). The strike of 1995 lasted three weeks, took 0.2 percentage points off growth in the last quarter, and the loss was soon made up (The Conversation). The time taken to rebuild and to restart the trains is approximate.',
           facts='The Conversation and the Reconstruction Agency of Japan')

    # =============================== ESSAYS ===============================
    T.essay(SC, (1880, '15 on what, how and for whom (never tested); 25 compares markets with governments as ways of answering the three questions'), 'Spec 4.1.1.2 and 4.1.1.4 (essay shape)', ('09', '10'),
            'London is supplied with food for about nine million people every day, although nobody is in charge of it. In the Soviet Union, where officials planned what every farm and factory should make, shoppers often queued for hours. Yet in London nearly 13,000 people were seen sleeping on the streets in 2025/26, while more than 47,000 homes had stood empty for a long time. Some conclude that markets are the best way to run an economy. Others say that they fail those who have no money.',
            'Explain why every economy has to answer the questions of what, how and for whom to produce.',
            ['The economic problem: limited resources and unlimited wants, so choices must be made; opportunity cost',
             'Factors of production: land, labour, capital and enterprise, with other uses',
             'What to produce: which goods and how much; a PPB shows the possible combinations (diagram)',
             'How to produce: the mix of labour, machines and land; efficiency means using the fewest scarce resources',
             'For whom: how output is shared between people; by income, need or equality',
             'Purpose of economic activity: to satisfy needs and wants',
             'The answers differ: prices and profit in markets, decisions by the state in planned economies, a mixture in most countries',
             'Good answers link each question to scarcity and give an example of each'],
            'Assess the view that markets are the best way to decide what, how and for whom goods are produced.',
            ['How markets answer: prices signal, ration and give incentives (diagram)',
                  "What: consumers' spending guides firms, without a central plan, as with the bread supply of a large city",
                  'How: competition makes firms use the cheapest method, saving scarce resources',
                  'Planned economies lacked information and incentives: shortages and poor quality',
                  'Limits, what: public goods, externalities and merit goods are under- or overproduced (diagram)',
                  'Limits, how: the cheapest method may pollute or treat workers badly; monopoly weakens the pressure on costs',
                  'Limits, for whom: goods go to those with money and not to those in need: homeless people beside empty homes',
                  'Government can correct: tax, subsidy, provision, redistribution',
                  'Government failure: poor information, special interests, waste',
                  'It depends on the good: bread is different from vaccines or defence',
                  'Fairness is a value judgement, which economics alone cannot settle',
                  'Evaluation: markets are usually best for what and how in ordinary goods; for whom, and goods with large market failures, need government: a mixed economy',
                  'Examples: the shortages in the Soviet Union; North and South Korea since 1953; food banks in the UK beside full supermarkets; vaccines in 2021, bought by governments and made by private firms; Venezuela, where price controls emptied the shops',
                  'An overall assessment of whether markets are the best way'],
            'Checked 24 Dec 2026: 12,938 people were seen sleeping rough in London in 2025/26 (CHAIN); 47,287 homes were long-term empty in 2025 (London Assembly). The queues of the Soviet Union are from general knowledge.')
    T.essay(PP, (1870, '15 needs four uses of one diagram; 25 applies opportunity cost to defence, with a judgement on a real trade-off'), 'Spec 4.1.1.5 (essay shape)', ('11', '12'),
            'The UK plans to spend about 2.7% of its national income on defence by 2029–30, up from 2.2% in 2023–24. With its NATO allies it has promised 3.5% by 2035. The Institute for Fiscal Studies said in June 2026 that this would need about £25 billion a year more than the government\'s plans provide. Part of the present increase is being paid for by cuts to the capital budgets of other departments.',
            'Explain how production possibility diagrams can be used to show different features of an economy.',
            ['Define: the maximum combinations of two types of goods with given resources and technology (diagram)',
             'Scarcity: points outside cannot be reached',
             'Opportunity cost and trade-offs: a movement along the boundary',
             'Increasing opportunity cost: the bowed-out shape, as resources are not equally good at everything',
             'Unemployed resources: a point inside; recovery moves the economy to the boundary',
             'Long-run growth: a shift outwards from investment, technology or a larger workforce',
             'Efficiency: every point on the boundary is productively efficient, but only the mix that people want is allocatively efficient',
             'Consumer against capital goods: present against future',
             'Good answers use a labelled diagram for each feature and explain it'],
            'Evaluate the view that the UK should spend more on defence, even if it means spending less on other public services.',
            ['Opportunity cost: at a given level of tax and borrowing, more for defence means less for health, schools or transport (PPB)',
                  'Size: about £25 billion a year more by 2035 to reach 3.5% of GDP',
                  'For: defence is a public good, non-excludable and non-rival, so the market will not provide it; government must',
                  'Security protects trade, energy supplies and property: other economic activity depends on it',
                  'Alliances: other members may object to a free rider',
                  'Benefits at home: jobs, engineering skills, technology with civilian uses',
                  'Against: health and education raise productivity; cutting investment lowers growth, and so future tax revenue for everything, defence included',
                  'Waste: large defence projects are often late and over budget; few suppliers, so little competition',
                  'Imports: buying equipment abroad brings few jobs',
                  'Is the trade-off fixed? Higher taxes, more borrowing or faster growth can pay for more of both, each with costs of its own',
                  'Marginal thinking: what does the last billion buy in defence and in health?',
                  'Uncertainty: the value of defence depends on risks that nobody can measure; moral and political judgements',
                  'Evaluation: a case for some increase if the threat has grown, but the way it is paid for matters: cutting public investment has the highest long-run cost',
                  'Examples: the Ajax armoured vehicle, years late and with serious faults; Poland, which spends more than 4% of its GDP on defence; the "peace dividend" after 1990, when lower defence spending left room for health; Germany\'s change of its debt rule in 2025 to allow more defence spending',
                  'An overall assessment of whether the UK should spend more even at the cost of other services'],
            'Checked 23 Dec 2026: Institute for Fiscal Studies, Initial response to the Defence Investment Plan (30 June 2026).')
    T.essay(ME, (1930, '15 on method has never been set; 25 asks for a judgement about judgements, which only the strongest can keep economic and concrete'), 'Spec 4.1.1.1 (essay shape)', ('13', '14'),
            'In 2021 the Nobel Prize in economics went to three economists who had shown how events in ordinary life can be used like experiments. One of them had compared fast-food restaurants on two sides of a state border after a rise in the minimum wage on one side only. His results surprised many people, and economists still argue about how high the minimum wage should be.',
            'Explain how economists use the scientific method and why it is harder to use it in economics than in the natural sciences.',
            ['Scientific method: observe, form a hypothesis, make a prediction, test it with evidence, change or reject it',
             'Models: simplify, use ceteris paribus',
             'Positive statements can be tested; normative statements cannot',
             'Difficulties: controlled experiments are rare; many things change at once',
             'People learn and react to policy, and do not always behave rationally, unlike atoms',
             'Data are incomplete, late and revised',
             'Results from one place or time may not hold in another',
             'Ways round this: statistics, natural experiments (two sides of a border), field trials, laboratory experiments on behaviour',
             'The researcher\'s own values may affect which questions are asked',
             'Good answers use an economic example to explain the method and the difficulties'],
            'Assess the view that economic policy should be based only on evidence and not on value judgements.',
            ['Distinguish positive (what is, what will happen) from normative (what ought to be)',
                  'For: evidence shows which policies work; stops waste and wishful thinking; e.g. trials of training schemes, minimum wage studies',
                  'Independent bodies (Low Pay Commission, central bank, OBR) reduce the pull of short-term politics',
                  'Against: evidence tells us the effects, not which effects matter more. A minimum wage may raise pay for many and cost some their jobs',
                  'Choosing an objective is itself a value judgement: equality or growth, present or future, jobs or inflation',
                  'Efficiency is a value too; so is counting each pound the same whoever receives it',
                  'Moral limits: some policies would be rejected even if efficient (e.g. selling votes)',
                  'Evidence is often uncertain or disputed; waiting for certainty is also a decision (climate change, a pandemic)',
                  "Economists' own values may shape the evidence",
                  'In a democracy voters should decide on aims, and experts can advise on means',
                  'Danger of the opposite: policies built on values alone ignore opportunity cost and unintended effects',
                  'Evaluation: evidence is necessary but not sufficient; policy is best when values are stated openly and evidence is used to choose the means',
                  'Government failure: ministers may use only the evidence that suits them, or ignore it',
                  "Examples: the Low Pay Commission and the UK minimum wage (since 1999); trials of free school meals; the two-child limit on benefits (2017 to 2026), where people agreed on many of the figures and not on the policy; Mexico's Progresa scheme, tested in some villages before others",
                  'An overall assessment of whether policy should be based only on evidence'],
            'The 2021 prize went to David Card, Joshua Angrist and Guido Imbens. The study is by Card and Krueger (1994), New Jersey and Pennsylvania.')

    # =============================== CONTEXTS ===============================
    f1 = chart('Average number of days worked in Finland\'s basic income trial', ['2017', 'Nov 2017–Oct 2018'], [('Paid the basic income', [F(496, 10), F(78)]), ('Comparison group', [F(493, 10), F(72)])], 'Days', kind='bar', ymin=0, fmt_=lambda v: '%g' % v, show=[(0, 0), (1, 0)], half=True, source='Kela (Finnish social insurance institution)')
    f2 = chart('Answers to a survey at the end of the trial (% of those who replied)', ['Good health', 'High stress', 'Confident'], [('Paid the basic income', [F(56), F(17), F(58)]), ('Comparison group', [F(46), F(25), F(46)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, half=True, show=[(0, 1), (1, 1)], source='Kela. Confident: confident about their own future')
    T.context(ME, (1920, '02 needs the comparison group, not the simple change; 04 weighs evidence against value judgements in a case: untested, and close to the investigation in Paper 3'), 'Nov 2021 P3 Q31 to Q33 (context shape)', 'Finland\'s basic income trial', [f1, f2],
              ('An experiment on people', ["In January 2017 the government of Finland began to pay 2,000 unemployed people €560 a month. They had been chosen at random and could not refuse. Unlike ordinary unemployment benefit, the money was paid without conditions. Those who found a job kept all of it. Other unemployed people went on receiving the usual benefits and served as a comparison group. If the first group worked more, or less, than the second, the difference could be put down to the payment.",
                                         "Doctors test new medicines in much the same way, but an economy is not a laboratory. At the start of 2018 the government brought in new rules for people on ordinary benefits, who now had to show that they were looking for work or lose part of their money. Fewer of those in the trial were affected. So in the second year two things were different between the groups, and not only one.",
                                         "There were other difficulties. Everyone knew that the payments would stop after two years, and people may act differently if they expect money for life. Wellbeing was measured by a telephone survey, which only 23% of those who were called agreed to answer. Nobody had asked the same questions before the trial began. All those in the trial had been unemployed, so it could not show how people with jobs would behave."]),
              ('What did it prove?', ["The final results were published in 2020. People who had received the basic income worked about six days more in the second year than those who had not. Supporters pointed out that it had not made people lazy, as many had predicted. Those who were paid it also said that they felt healthier, less stressed and more confident about the future. Critics replied that six days was a very small effect for a scheme that was meant to get people back to work.",
                                       "Paying every adult in the country would be a different matter. The Organisation for Economic Co-operation and Development (OECD) estimated in 2018 that a basic income for all would need a rise in income tax of nearly 30%, and that poverty might even go up, because some people would lose benefits that were worth more. A trial with 2,000 people could not show how taxpayers would react to that, or what would happen to wages and prices.",
                                       "The trial did not end the argument. Economists largely agree on what was measured. They disagree about how much weight to give to less stress compared with a few more days of work, and about whether it is fair to pay people who could work but choose not to. No trial can settle such questions. In Wales young people leaving care were later paid £1,600 a month in a trial of their own, and the debate there has followed similar lines."]),
              'Using the data in Extract A (Figure 1), calculate by what percentage the average number of days worked was higher among those paid the basic income than in the comparison group between November 2017 and October 2018. Give your answer to one decimal place.',
              calc2(chg(72, 78), '(78 − 72) ÷ 72 × 100 = %s%%' % fmt(pct(F(72), F(78)), 2, True), 'the right method with a slip in rounding or no % sign; 7.7% (dividing by 78) scores 1; 6 (days) scores 0'),
              'Explain how the data in Extract A show that the basic income may have improved wellbeing without reducing work.',
              ['To test the effect of a policy, those who received it must be compared with a similar group who did not',
               'Figure 1: in 2017 both groups worked about the same number of days (49.6 and 49.3)',
               'In the second period those with the basic income worked 78 days and the others 72, so work did not fall and may have risen',
               'Figure 2: 56% of those with the basic income reported good health against 46%, and 17% high stress against 25%',
               'They were also more confident about their future: 58% against 46%',
               'Good answers use the comparison group and not only the change over time; the best note a limit, such as the low number of replies'],
              ('B', 'an economy is not a laboratory', 'With the help of a diagram, explain why it may be difficult to find the effect of one change in an economy from what is observed.'),
              ['Diagram: any suitable model in which two things change at once, e.g. a labour market where supply shifts right because of the payment and again because of the new rules: employment rises from Q1 to Q2, and only part of it is due to the payment',
               'Theory looks at one change, ceteris paribus: other things stay the same',
               'In a real economy other things change at the same time ([[B:new rules for people on ordinary benefits]])',
               'Expectations matter: a temporary payment has other effects than a permanent one ([[B:the payments would stop after two years]])',
               'A random choice of people makes the groups similar and removes changes that affect both, but not those that affect only one',
               'Some effects are measured badly ([[B:only 23% of those who were called]]) and those who answer may differ from those who do not',
               'The results may not hold for other people ([[B:All those in the trial had been unemployed]])',
               'Good answers use the diagram to show that one result can have more than one cause'],
              ('C', 'No trial can settle such questions', 'Using the data in the extracts and your knowledge of economics, evaluate the view that a government should decide whether to pay every adult a basic income on the evidence of trials alone.'),
              ['Context: €560 a month for 2,000 unemployed people in Finland; 78 days of work against 72; less stress (Extract A)',
               'For using the evidence: people were chosen at random and compared with a similar group, so it is better than guesses; it shows benefits and costs that theory alone could not measure',
               'Theory predicts a lower supply of labour, as income no longer depends on work; the trial did not find this ([[C:it had not made people lazy]])',
               'Limits of the evidence: rules that changed ([[B:new rules for people on ordinary benefits]]), a known end date, few replies',
               'A small trial cannot show the effects of a national scheme: higher taxes to pay for it, higher wages and prices ([[C:a rise in income tax of nearly 30%]])',
               'So the most important cost, the opportunity cost, was not part of the trial',
               'Benefits outside GDP: health, confidence, time for care and training ([[C:healthier, less stressed]])',
               'Value judgements: fairness to those who work ([[C:people who could work but choose not to]]) against freedom and security for everyone',
               'Positive questions can be answered by evidence; the weight given to each result cannot',
               'Government failure: a government may stop a trial or choose what to measure for political reasons',
               'Alternatives with a lower cost: payments only to poor households, or benefits that fall more slowly as people earn; a trial of one scheme does not test the others',
               'Examples: Finland (2017–18); the payments by GiveDirectly in Kenya; Alaska, which shares oil income with all residents; care leavers in Wales (from 2022); Universal Credit, tested by few trials before it was extended to the whole UK',
               'Evaluation: trials are useful and should inform the decision, but cost at national scale and judgements about fairness have to be added; so not on the evidence of trials alone',
               'An overall assessment of whether evidence from trials alone should decide'],
              'Checked 24 Dec 2026: the payment, the numbers of people, the 78 days, the difference of six days and the share who answered the survey are from the University of Helsinki and the Finnish Ministry of Social Affairs and Health; the comparison group\'s 72 days is worked out from these. The first year showed no difference between the groups. The Welsh trial (£1,600 a month before tax, from 2022) is from the Welsh Government. The OECD found that replacing benefits by a flat payment would raise poverty in Finland (Reuters, May 2017). The days for 2017, the survey answers and the OECD estimate of income tax are from general knowledge, rounded.',
              facts='Kela, the Finnish Ministry of Social Affairs and Health and the OECD')

    f1 = chart('Solar power capacity in the UK, 2010 to 2026 (gigawatts)', ['2010', '2015', '2020', '2026'], [('Solar capacity', [F(1, 10), F(96, 10), F(137, 10), F(22)])], 'GW', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 1)], half=True, source='Department for Energy Security and Net Zero. 2026: March')
    f2 = chart('Typical yearly rent for a hectare of land in England (£)', ['Hill grazing', 'Dairy', 'Solar farm'], [('Rent', [F(93), F(285), F(2000)])], '£ a hectare', kind='bar', ymin=0, fmt_=lambda v: num(v), fig=2, show=[(0, 1)], half=True, source='Defra, 2024/25; Farmers Weekly (solar, rounded)')
    T.context(SC, (1880, '03 PPD; 04 is a choice between market and state for one scarce resource, with the for-whom question that has never been tested'), 'AQA 2023 P1 Q01 to Q04 (context shape)', 'Food or power from the land?', [f1, f2],
              ('The new crop', ["About 70% of the land in the UK is used to produce food. It has to compete with other uses. Homes, roads, woodland and nature reserves all need space, and so do solar farms, which have spread quickly since 2010. An energy company may offer a farmer several times as much rent for a field as a neighbour who wants to graze sheep on it. The payments usually last for 40 years and do not depend on the weather or the price of wheat.",
                                 "Land differs in quality. Thin soils on hillsides grow little except grass, so covering them with panels costs little food. Deep, flat soils in the east of England give some of the best wheat harvests in the world. The first projects can choose the poorest fields, but large solar farms need flat ground close to a power line. The countryside charity CPRE found in 2025 that about six in ten of the largest solar farms in England had been built on productive farmland. If more and more power has to come from such fields, each new solar farm costs more food than the one before.",
                                 "The amounts involved are still small. Solar panels on the ground cover only about 0.1% of the UK, far less than golf courses. Even if government targets for 2030 were met entirely on farmland, they would need less than 1% of it."]),
              ('Who should decide?', ["Farmers say that they are only responding to prices. Many earn little from farming, and rent from a solar farm can keep the rest of the business alive. If food became scarce, its price would go up, and landowners would have a reason to grow more of it. Supporters of solar power add that it is one of the cheapest ways to cut carbon emissions, and that sheep can often graze between the panels.",
                                       "Others think that the market leaves too much out. The UK produces about 65% of the food it needs, down from about 80% in the 1980s. A report in 2025 warned that up to 23% of farmland could be lost to other uses by 2050. After the war in Ukraine and several poor harvests, they argue, a country should not depend so much on imports. People in villages also object that they lose a view, while the landowner gets the rent.",
                                       "Large projects already need permission. Planning rules in England tell developers to use poorer land where they can, and the government has worked on a plan that would show which land is best for food, homes, nature and power. Critics doubt that officials can know this better than the people who own the land. A plan might protect good soil. It might also slow down the building of the homes and the clean power that the country needs."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in solar power capacity in the UK between 2015 and 2026. Give your answer to one decimal place.',
              calc2(chg(F(96), F(220)), '(22.0 − 9.6) ÷ 9.6 × 100 = %s%%' % fmt(pct(F(96), F(220)), 2, True), 'the right method with a slip in rounding or no % sign; 229.2 (the ratio, without subtracting 100) scores 1'),
              'Explain how the data in Extract A show that the opportunity cost of using land for grazing may be high.',
              ['Opportunity cost is the value of the next best alternative given up',
               'Figure 2: a hectare of hill grazing is rented for about £93 a year, but a solar farm may pay about £2,000, more than 20 times as much',
               'So an owner who keeps land for grazing may give up about £1,900 a hectare each year',
               'For dairy land the rent is £285, so the gap is smaller but still large',
               'Figure 1: solar capacity more than doubled between 2015 and 2026, so demand for land for solar power has grown',
               'Good answers note a limit: the alternative exists only where land is flat enough and close to a power line, so for many hill farms the opportunity cost is much lower'],
              ('B', 'each new solar farm costs more food than the one before', 'With the help of a diagram, explain why the opportunity cost of producing more of a good may rise as more of it is produced.'),
              ['Diagram: PPB bowed outwards with food and solar power on the axes; equal increases in solar power lead to larger and larger falls in food',
               'Resources are limited, so more of one good means less of the other ([[B:It has to compete with other uses]])',
               'Resources are not equally suitable for all uses ([[B:Land differs in quality]])',
               'At first the land moved to solar is poor for food ([[B:costs little food]]), so little food is lost',
               'Later good land has to be used ([[B:the best wheat harvests in the world]]), so much more food is lost for the same amount of power',
               'So the boundary becomes steeper, and its slope is the opportunity cost',
               'If all land were equally good for both, the boundary would be a straight line',
               'Good answers mark the growing losses on the diagram'],
              ('C', 'the market leaves too much out', 'Using the data in the extracts and your knowledge of economics, evaluate the view that the use of scarce farmland should be left to the market.'),
              ['Context: solar capacity up by 129% since 2015; about £2,000 a hectare for solar against £93 for hill grazing (Extract A)',
               'For the market: prices signal what people want and give owners an incentive to respond ([[C:only responding to prices]])',
               'Resources move to uses with a higher value; incomes of farmers rise; no costly plan is needed',
               'If food becomes scarce its price rises, and land moves back ([[C:would have a reason to grow more of it]]) (supply and demand diagram)',
               'Against: externalities and risk. The price of land does not include food security ([[C:should not depend so much on imports]]) or the view that villages lose',
               'Some changes are hard to undo: houses and roads more than solar panels, which can be removed',
               'Positive externality of solar: lower carbon emissions, so the market may even build too little ([[C:one of the cheapest ways to cut carbon emissions]])',
               'For whom: land goes to those who can pay; the rent goes to landowners ([[C:the landowner gets the rent]])',
               'Scale: solar covers only about 0.1% of the UK, so fears about food may be exaggerated ([[B:far less than golf courses]])',
               'Government failure: officials lack information, plans fix uses in place, delays raise costs ([[C:Critics doubt that officials can know this better]])',
               'Trade: importing food uses comparative advantage, but makes the country depend on others in a crisis',
               'Examples: the green belt around London, which protects land and raises house prices; the Common Agricultural Policy, which paid for food that nobody wanted; the Netherlands, with strict zoning and the second largest food exports in the world by value; payments to farmers in England for nature since 2021',
               'Evaluation: let the market decide for poor land; limited rules for the best soil, homes and nature, because these effects are not reflected in the price',
               'An overall assessment of whether the use of farmland should be left to the market'],
              'Checked 24 Dec 2026: rents for farmland are from Defra (England, 2024/25, all types of agreement); the rent for solar is rounded from Farmers Weekly, whose figures of £600 to £1,000 an acre date from 2015; the land under solar panels is from Full Fact and the figures on food from Savills. The report that up to 23% of farmland could be lost by 2050 was published by Science for Sustainable Agriculture in September 2025. Solar capacity for 2010 to 2020 and the other facts are from general knowledge, rounded; 22 GW in March 2026 was reported by pv magazine.',
              facts='Defra, Savills, Full Fact and CPRE')
