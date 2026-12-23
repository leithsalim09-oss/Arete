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
    y6 = list(range(2020, 2026))
    f = chart('Employment in cafes and restaurants in two regions, 2020 to 2025 (index, 2020 = 100)', y6, [('Norland (wage raised in 2022)', [F(x) for x in (100, 103, 106, 106, 107, 108)]), ('Sudland (no change)', [F(x) for x in (100, 103, 106, 110, 113, 117)])], 'Index (2020 = 100)', ymin=95, fmt_=lambda v: '%d' % v, show=[(1, 2)])
    T.pair(ME, (1760, '01 % change between two indices; 02 uses one region as the test of a hypothesis: spec 4.1.1.1, never set with data'), 'Spec 4.1.1.1 (Extract A shape)', 'A test on two regions',
           [table('Table 1: The two regions in 2025', ['Measure', 'Norland', 'Sudland'], [['Minimum wage', '£12.80', '£10.10'], ['Unemployment', '4.9%', '4.8%'], ['5-year prices', '+24%', '+19%']])], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in employment in Sudland between 2022 and 2025. Give your answer to one decimal place.',
           calc2(chg(106, 117), '(117 − 106) ÷ 106 × 100 = %s%%' % fmt(pct(F(106), F(117)), 2, True), 'the right method with a slip in rounding, or no % sign; 11 (index points) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that a higher minimum wage may have reduced the growth of employment in Norland.',
           ['The hypothesis is that a higher minimum wage reduces the quantity of labour demanded. It has to be tested with evidence',
            'Figure 1: up to 2022 employment grew at the same rate in the two regions (100 to 106), so Sudland is a good comparison',
            'After the wage was raised in 2022 employment grew by 1.9% in Norland but by 10.4% in Sudland',
            'Table 1: the minimum wage was £12.80 in Norland and £10.10 in Sudland in 2025, about 27% higher',
            'So Norland has fewer such jobs than it would probably have had without the change',
            'Good answers note that other things may differ as well: prices rose faster in Norland, and overall unemployment is almost the same'])
    f = chart('Use of water in Ashmar and the amount that nature renews each year, 2005 to 2025 (billion litres)', list(range(2005, 2030, 5)), [('Water used', [F(x) for x in (310, 345, 402, 468, 531)]), ('Water renewed', [F(x) for x in (420, 415, 418, 410, 405)])], 'Billion litres a year', ymin=0, fmt_=lambda v: '%d' % v)
    T.pair(AR, (1720, '01 % change; 02 the environment as a scarce resource: the idea behind 2023 P3 Q2 (28% right)'), 'AQA 2023 P3 MCQ 02 (Extract A shape)', 'Where the river used to be',
           [table('Table 1: Water in Ashmar in 2025', ['Use', 'Share (%)', 'Output ($ per 1 000 litres)'], [['Cotton', 58, '0.4'], ['Industry', 23, '19.0'], ['Homes', 19, 'not sold']])], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the amount of water used between 2005 and 2025. Give your answer to one decimal place.',
           calc2(chg(310, 531), '(531 − 310) ÷ 310 × 100 = %s%%' % fmt(pct(F(310), F(531)), 2, True), 'the right method with a slip in rounding, or no % sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that using water in Ashmar has an opportunity cost.',
           ['Opportunity cost is the next best alternative given up when a scarce resource is used',
            'Figure 1: in 2025 the country used 531 billion litres, but nature renewed only 405 billion, so water is scarce and stocks are falling',
            'In 2005 less was used (310) than was renewed (420), so more use for one purpose did not reduce any other',
            'Table 1: cotton takes 58% of the water and earns only $0.40 for each 1 000 litres, while industry earns $19',
            'So water used for cotton could have produced far more in industry, or could have been left for the future',
            'Good answers explain that even a renewable resource is scarce when more is used than is renewed'])
    f = chart('Spending on debt interest and on schools in one country, 2015 to 2025 (£ billion, 2025 prices)', list(range(2015, 2027, 2)), [('Debt interest', [F(x) for x in (31, 34, 37, 52, 78, 91)]), ('Schools', [F(x) for x in (72, 73, 74, 73, 70, 68)])], '£ billion', ymin=0, fmt_=lambda v: '%d' % v)
    T.pair(SC, (1700, '01 % change; 02 opportunity cost in a budget'), 'Spec 4.1.1.4 (Extract A shape)', 'The bill that comes first',
           [table('Table 1: The same country', ['Year', 'Total public spending (£bn)', 'Pupils (million)', 'Class size'], [['2015', 640, '7.1', 24], ['2025', 655, '7.6', 28]])], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in spending on debt interest between 2015 and 2025. Give your answer to one decimal place.',
           calc2(chg(31, 91), '(91 − 31) ÷ 31 × 100 = %s%%' % fmt(pct(F(31), F(91)), 2, True), 'the right method with a slip in rounding, or no % sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that spending on debt interest may have an opportunity cost.',
           ['Opportunity cost: money spent on one thing cannot be spent on the next best alternative',
            'Table 1: total spending hardly changed (£640 billion to £655 billion), so a rise in one item has to be met by others',
            'Figure 1: debt interest rose by £60 billion, from £31 billion to £91 billion',
            'Over the same time spending on schools fell from £72 billion to £68 billion',
            'There were more pupils (7.6 million against 7.1 million), and classes grew from 24 to 28',
            'Good answers explain that total spending is limited, and note that schools may not be the only service that has lost'])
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
    T.nine(PP, (1690, 'PPD with a movement along it: the most common diagram in the topic, but never set for 9 marks'), 'Spec 4.1.1.5 (9-mark shape)', 'Ships or schools',
           '''The parliament of Vess voted last night to build twelve warships. Every shipyard, steelworks and engineering firm in the country is already busy, and there is almost no unemployment.
           'We are not short of money,' the prime minister told reporters. 'We can borrow as much as we like.' The education minister was less cheerful. Forty new schools had been planned. The engineers who were to build them have been sent to the coast.''',
           'there is almost no unemployment', 'With the help of a diagram, explain why producing more of one good may have an opportunity cost.',
           'PPB with warships and schools (or other goods) on the axes: a movement along the boundary from X to Y, more ships and fewer schools, with the fall in schools marked as the opportunity cost',
           ['Resources are scarce, and opportunity cost is the next best alternative given up',
            'A PPB shows the most that an economy can make with its present resources and technology',
            'The economy is on its boundary, because all resources are in use ([[almost no unemployment]])',
            'To build ships, engineers and steel must be taken from other uses ([[have been sent to the coast]])',
            'Diagram: movement along the boundary; the fall in the other good is the opportunity cost ([[Forty new schools]])',
            'Money is not the limit: borrowing cannot create engineers ([[We can borrow as much as we like]])',
            'The cost rises as more ships are built, since the resources moved are less and less suitable (bowed-out boundary)',
            'If there were unemployed resources (a point inside), more ships could be built at little cost'])
    T.nine(AR, (1760, 'the environment as a scarce factor of production: 28% right in 2023 as an MCQ'), 'AQA 2023 P3 MCQ 02 (9-mark shape)', 'The valley of the storks',
           '''For as long as anyone can remember the valley has cost nothing. Its marsh cleans the river, stores the winter floods and feeds nine thousand storks. No one has ever sent a bill.
           Next year a mining company will drain it. The mine will bring copper for electric cars and three hundred jobs. 'It is only a swamp,' said the company's manager. The town downstream is already asking who will pay for the wall that it will now need to keep the river out.''',
           'It is only a swamp', 'With the help of a diagram, explain why the natural environment can be seen as a scarce resource.',
           'PPB with environmental services on one axis and other goods (such as copper) on the other: more copper means a movement along the boundary with fewer environmental services',
           ['Land includes all natural resources and is a factor of production, with labour, capital and enterprise',
            'The marsh provides services that people want: clean water, flood protection, wildlife ([[stores the winter floods]])',
            'It is limited and has more than one use, so it is scarce: it cannot be a marsh and a mine ([[will drain it]])',
            'So using it for copper has an opportunity cost, though it has no price ([[No one has ever sent a bill]])',
            'Diagram: more copper, fewer environmental services',
            'The cost becomes visible when the service is lost ([[the wall that it will now need]])',
            'Because there is no price, markets may use too much of it',
            'Scarce does not mean non-renewable: a marsh can go on giving its services for ever if it is looked after'])
    T.nine(PP, (1780, 'inside the boundary and a shift of it in one answer: students often confuse the two'), 'AQA 2025 P3 MCQ 02 (9-mark shape)', 'After the earthquake, after the strike',
           '''Two bad years have left their mark on the island of Orro. In the first an earthquake destroyed its harbour, two power stations and eleven thousand homes. In the second a general strike lasted for ten weeks. Factories that had not been damaged stood silent.
           When the strike ended, production rose by a fifth in a single month. The harbour, engineers say, will take six years.''',
           'production rose by a fifth in a single month', 'With the help of a diagram, explain the difference between a fall in output and a fall in productive capacity.',
           'PPB that shifts inwards after the earthquake (from PPB1 to PPB2), with a point inside PPB2 during the strike and a move back to the boundary when it ends',
           ['The PPB shows the maximum output with given resources and technology',
            'The earthquake destroyed capital ([[its harbour, two power stations]]), so capacity fell: the boundary shifts inwards',
            'The strike left resources unused ([[stood silent]]): output fell to a point inside the boundary, but the boundary did not move',
            'After the strike output recovers quickly by using the same resources again ([[in a single month]])',
            'After the earthquake capital has to be built again, which takes time and uses resources ([[will take six years]])',
            'A demand-side recession is like the strike: it leaves idle resources and needs no new capacity',
            'A long period of idle resources can also damage capacity, as skills are lost',
            'Good answers show both changes on the diagram and explain why the recoveries differ'])

    # =============================== ESSAYS ===============================
    T.essay(SC, (1880, '15 on what, how and for whom (never tested); 25 compares markets with governments as ways of answering the three questions'), 'Spec 4.1.1.2 and 4.1.1.4 (essay shape)', ('09', '10'),
            'In 1989 a visitor from Moscow is said to have asked an official in London who was in charge of the supply of bread to the city. Nobody was, and yet there was bread in every shop. In the same city thousands of people were sleeping in the streets, although there were homes that stood empty.',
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
             'What: consumers\' spending guides firms, without a central plan, as with the bread supply of a large city',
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
             'An overall assessment of whether markets are the best way'],
            'The story of the visitor and the bread is well known and told in several versions, so the stimulus says "is said to have".')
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
             'Economists\' own values may shape the evidence',
             'In a democracy voters should decide on aims, and experts can advise on means',
             'Danger of the opposite: policies built on values alone ignore opportunity cost and unintended effects',
             'Evaluation: evidence is necessary but not sufficient; policy is best when values are stated openly and evidence is used to choose the means',
             'An overall assessment of whether policy should be based only on evidence'],
            'The 2021 prize went to David Card, Joshua Angrist and Guido Imbens. The study is by Card and Krueger (1994), New Jersey and Pennsylvania.')

    # =============================== CONTEXTS ===============================
    f1 = chart('Share of adults in work in the trial towns and in similar towns, 2020 to 2025 (%)', y6, [('Trial towns', [F(x, 10) for x in (684, 687, 672, 669, 671, 675)]), ('Similar towns', [F(x, 10) for x in (683, 688, 691, 694, 698, 703)])], '% of adults', ymin=65, fmt_=lambda v: '%.1f' % v, show=[(0, 1), (1, 1)], half=True)
    f2 = chart('Trial towns: results before and after the payment began (%)', ['Good health', 'In debt', 'In training'], [('2021', [F(x) for x in (61, 38, 7)]), ('2025', [F(x) for x in (70, 24, 13)])], '% of adults', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, show=[(0, 1), (1, 1)], half=True)
    T.context(ME, (1920, '02 needs the comparison group, not the simple change; 04 weighs evidence against value judgements in a case: untested, and close to the investigation in Paper 3'), 'Nov 2021 P3 Q31 to Q33 (context shape)', 'The town where money came by post', [f1, f2],
              ('An experiment on people', ["In January 2022 every adult in six small towns in Halvard began to receive £600 a month from the government. They did not have to be poor, or look for work, or do anything at all. In six other towns of the same size nothing changed. The idea was simple. If you want to know what a policy does, try it in some places and compare them with places where you did not.",
                                         "Doctors test medicines in this way, but towns are not test tubes. A paper mill closed in one of the trial towns in 2023, which had nothing to do with the payment. A few hundred people moved into the towns in order to get the money. Everyone knew that the trial would end after four years, and people who expect a payment to stop may not behave like people who expect it for life.",
                                         "The researchers also had to decide what to measure. Hours of paid work were easy to count. Nobody had planned to ask about sleep, or about how often parents read to their children, until families began to talk about them. 'What you choose to count,' says the professor who led the study, 'depends on what you think is important. That is not a scientific question.'"]),
              ('What does it prove?', ["Both sides claimed victory on the same morning. 'Fewer people work,' said the finance minister. 'Pay the whole country in this way and it would cost 14% of national income. We should have to raise income tax by a third or close half our hospitals.' She called the idea unaffordable and unfair to people who get up at six to clean offices.",
                                       "Supporters looked at the same tables. Most of those who had cut their hours were parents of small children, students and people caring for a sick relative. More adults were in training, fewer were in debt and visits to the doctor for anxiety had gone down by a fifth. If a mother stays at home with a new baby, they asked, is that a cost or a benefit? National income says that it is a cost.",
                                       "One newspaper complained that economists could not even agree on the results of their own experiment. That is not quite right. They agree on nearly all of the numbers. What they disagree about is how much a rested parent is worth compared with an hour in a warehouse, and whether it is right for the state to give money to people who could work but choose not to. No experiment will tell them that."]),
              'Using the data in Extract A (Figure 2), calculate the percentage change in the share of adults in debt between 2021 and 2025. Give your answer to one decimal place.',
              calc2(chg(38, 24), '(24 − 38) ÷ 38 × 100 = %s%%' % fmt(pct(F(38), F(24)), 2, True), 'the right method with a slip in rounding or no minus sign; −14 (percentage points) scores 0'),
              'Explain how the data in Extract A show that the payment may have reduced the share of adults in work.',
              ['To test the effect of a policy, the trial towns must be compared with what would have happened without it',
               'Figure 1: before the payment, in 2020 and 2021, the share in work was almost the same in both groups (68.7% and 68.8%)',
               'By 2025 it was 67.5% in the trial towns and 70.3% in the similar towns, a gap of 2.8 percentage points',
               'In the trial towns it fell by 1.2 points, but the effect is larger than this, because it rose by 1.5 points elsewhere',
               'Figure 2: part of the fall may be due to more people in training (7% to 13%)',
               'Good answers use the similar towns as the comparison and not only the change over time'],
              ('B', 'towns are not test tubes', 'With the help of a diagram, explain why it may be difficult to find the effect of one change in an economy from what is observed.'),
              ['Diagram: any suitable model in which two things change at once, e.g. a labour market where supply shifts left (the payment) and demand shifts left as well (the mill closes): employment falls from Q1 to Q2, and only part of it is due to the payment',
               'Theory looks at one change, ceteris paribus: other things stay the same',
               'In a real economy other things change at the same time ([[B:A paper mill closed]])',
               'People react to the experiment itself ([[B:moved into the towns in order to get the money]])',
               'Expectations matter: a temporary payment has other effects than a permanent one ([[B:the trial would end after four years]])',
               'A comparison group removes changes that affect both groups, but not those that affect only one town',
               'What is measured is a choice, so some effects are missed ([[B:Nobody had planned to ask about sleep]])',
               'Good answers use the diagram to show that one result can have more than one cause'],
              ('C', 'No experiment will tell them that', 'Using the data in the extracts and your knowledge of economics, evaluate the view that Halvard should decide whether to pay every adult £600 a month on the evidence of the trial alone.'),
              ['Context: £600 a month to all adults in six towns; share in work 2.8 points lower than in similar towns; debt down from 38% to 24% (Extract A)',
               'For using the evidence: it compares similar towns, so it is better than guesses; it shows benefits and costs that theory alone could not measure',
               'Theory predicts lower labour supply; the size matters and the trial shows that it is modest',
               'Limits of the evidence: other events ([[B:A paper mill closed]]), people who moved in, the known end date',
               'A small trial cannot show the effects of a national scheme: higher taxes to pay for it, higher wages and prices ([[C:it would cost 14% of national income]])',
               'So the most important cost, the opportunity cost, was not part of the trial ([[C:raise income tax by a third or close half our hospitals]])',
               'Benefits outside GDP: health, care, training ([[C:is that a cost or a benefit]])',
               'Value judgements: fairness to workers ([[C:people who get up at six]]) against freedom and security for everyone',
               'Positive questions can be answered by evidence; the weight given to each result cannot',
               'Alternatives with a lower cost: payments only to poor households, or child benefit; the trial did not test them',
               'Government should state its aims openly, and then use evidence to choose the means',
               'Evaluation: the trial is useful and should inform the decision, but cost at national scale and judgements about fairness have to be added; so not on the evidence alone',
               'An overall assessment of whether the trial alone should decide'],
              'Halvard is illustrative. Compare the basic income trial in Finland in 2017 and 2018.')

    f1 = chart('Use of farmland on the island of Merrin, 2010 to 2025 (thousand hectares)', ['2010', '2015', '2020', '2025'], [('Food', [F(x) for x in (86, 81, 70, 57)]), ('Solar panels and housing', [F(x) for x in (4, 9, 20, 33)])], 'Thousand hectares', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 2), (1, 2)], half=True)
    f2 = chart('Yearly income from one hectare of land on Merrin, 2010 and 2025 (£, 2025 prices)', ['Wheat', 'Sheep', 'Solar'], [('2010', [F(x) for x in (620, 240, 310)]), ('2025', [F(x) for x in (580, 190, 1350)])], '£ a hectare', kind='bar', ymin=0, fmt_=lambda v: num(v), fig=2, show=[(0, 1), (1, 1)], half=True)
    T.context(SC, (1880, '03 PPD; 04 is a choice between market and state for one scarce resource, with the for-whom question that has never been tested'), 'AQA 2023 P1 Q01 to Q04 (context shape)', 'Three things to do with a field', [f1, f2],
              ('The best view on the island', ["Owen Pugh has sold his sheep. For ninety years his family kept them on the hill above the bay, and in a good year they earned enough to mend the roof. Now the hill is covered in glass. The solar company pays him more in a month than the sheep earned in half a year, and he has not been out in the rain since March.",
                                              "Half his neighbours have done the same, and others have sold their land to builders. An island cannot be made any bigger. Each hectare of panels or houses is a hectare that no longer grows wheat or feeds animals. In 2010 Merrin grew most of its own food. Now a ship brings two thirds of it, and in January, when storms closed the port for nine days, the shelves in the shops were bare.",
                                              "The easy choices were made first. The first panels went up on thin, stony land where wheat had never done well, and hardly anyone noticed. The latest have been built on deep soil beside the river, which used to give the best harvests in the west. There are few poor fields left to use, so each new solar farm costs the island more bread than the one before. The miller in the harbour town has begun to buy his grain from Canada."]),
              ('Whose land is it?', ["The island's council meets on Thursday to decide whether to stop any more farmland from being used for something else. Its planners want a map with three colours: green for food, yellow for power and red for homes. No owner could change the colour of a field without permission. An island needs to eat, they say, and the price of land knows nothing about storms.",
                                       "Mr Pugh thinks that this is nonsense. Nobody ordered him to give up sheep. The price of electricity told him that people wanted power more than they wanted lamb. If food becomes scarce, its price will go up and somebody will plough a field again. The last time that the council planned something, he adds, it built a swimming pool with a view of the sewage works.",
                                       "His daughter Cerys sees it in another way. She teaches at the island's school and cannot find a home that she can pay for. What the market has decided, she says, is that land should go to people from the mainland who want cheap power and a cottage for August. 'It works very well if you own a hill,' she tells her father. Then again, she admits, the solar company's rent has paid for her university course."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the land used for food between 2010 and 2020. Give your answer to one decimal place.',
              calc2(chg(86, 70), '(70 − 86) ÷ 86 × 100 = %s%%' % fmt(pct(F(86), F(70)), 2, True), 'the right method with a slip in rounding or no minus sign; −16 (thousand hectares) scores 0'),
              'Explain how the data in Extract A show that the opportunity cost of keeping sheep on Merrin may have risen.',
              ['Opportunity cost is the value of the next best alternative given up',
               'Figure 2: in 2025 a hectare earned £1 350 a year with solar panels but only £190 with sheep',
               'In 2010 the best alternative was wheat (£620), or solar at £310, so a sheep farmer gave up much less than in 2025',
               'Not all land can grow wheat. On poor land the alternative was solar, and its income has risen more than four times',
               'Figure 1: land used for food fell from 86 000 to 57 000 hectares, and other uses rose from 4 000 to 33 000, as owners responded',
               'Good answers compare what sheep earn with what is given up in both years'],
              ('B', 'each new solar farm costs the island more bread than the one before', 'With the help of a diagram, explain why the opportunity cost of producing more of a good may rise as more of it is produced.'),
              ['Diagram: PPB bowed outwards with food and solar power on the axes; equal increases in solar power lead to larger and larger falls in food',
               'Resources are limited ([[B:An island cannot be made any bigger]]), so more of one good means less of the other',
               'Resources are not equally suitable for all uses',
               'At first the land moved to solar is poor for food ([[B:thin, stony land]]), so little food is lost',
               'Later good land has to be used ([[B:deep soil beside the river]]), so much more food is lost for the same amount of power',
               'So the boundary becomes steeper, and its slope is the opportunity cost',
               'If all land were equally good for both, the boundary would be a straight line',
               'Good answers mark the growing losses on the diagram'],
              ('C', 'What the market has decided', 'Using the data in the extracts and your knowledge of economics, evaluate the view that the use of scarce land on Merrin should be left to the market.'),
              ['Context: land for food down by a third since 2010; solar pays £1 350 a hectare against £190 for sheep (Extract A)',
               'For the market: prices signal what people want ([[C:people wanted power more than they wanted lamb]]) and give owners an incentive to respond',
               'Resources move to uses with a higher value; incomes on the island rise; no costly plan is needed',
               'If food becomes scarce its price rises, and land moves back (supply and demand diagram)',
               'Against: externalities and risk. The price of land does not include food security ([[B:the shelves in the shops were bare]])',
               'Some changes are hard to undo: houses and lost soil',
               'Positive externality of solar: lower carbon emissions, so the market may even build too little',
               'For whom: land goes to those who can pay; local people cannot find homes ([[C:cannot find a home that she can pay for]])',
               'Zoning: protects food and homes but fixes uses in place, needs information, lowers the income of owners',
               'Government failure ([[C:a swimming pool with a view of the sewage works]])',
               'Other tools: keep only the best soil for food, panels on roofs and with sheep below them, a tax on second homes, food stores for storms',
               'Trade: importing food uses comparative advantage, but the port is a weak point',
               'Evaluation: let the market decide for poor land; limited rules for the best soil and for homes, because lost soil and missing homes are not reflected in the price',
               'An overall assessment of whether land use should be left to the market'],
              'Merrin is illustrative.')
