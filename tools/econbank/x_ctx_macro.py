"""Seven more full 40-mark data questions for the Macro topics of the February mock (26 Dec 2026). Every country, bank and
figure is real and was looked up; the people quoted are illustrative. Shapes: AQA Paper 2, Section A (2, 4, 9 and 25 marks)."""
from topic import *

def register(B):
    china(B); svb(B); france(B); trainees(B); bangladesh(B); america(B); greece(B)

one = lambda v: ('−' if v < 0 else '') + '%.1f' % abs(v)
two = lambda v: '%.2f' % v
whole = lambda v: '%d' % v
T10 = lambda *x: [F(v, 10) for v in x]

def china(B):
    T = Topic(B, 'Aggregate demand and supply', 'cad')
    s = 'Source: National Bureau of Statistics of China'
    f1 = chart('Investment in property in China, 2021 to 2025 (% change on the year before)', list(range(2021, 2026)), [('Change', T10(44, -100, -96, -106, -172))], '% change', kind='bar', ymin=-20, fmt_=one, show=[(0, i) for i in range(5)], source=s, half=True)
    f2 = chart('Growth of real GDP in China, 2019 to 2025 (% a year)', list(range(2019, 2026)), [('Growth', T10(61, 23, 86, 31, 54, 50, 50))], '% a year', ymin=0, fmt_=one, show=[(0, i) for i in range(7)], fig=2, source=s, half=True)
    T.context('Components of aggregate demand', (1920, '01 four falls compounded on an index, where adding them is the trap; 03 a fall in investment with the multiplier and the wealth effect; 04 which component of AD should lead a recovery, which no paper has asked'), 'AQA 2024 P2 Q01–Q04 (shape)', "China's empty towers", [f1, f2],
        ('When the building stopped', [
            "For twenty years China built homes faster than any country in history. Families put their savings into flats, often before the foundations had been laid, because prices always seemed to go up. At its peak, building, selling and furnishing homes made up about a quarter of the economy. Steel works, cement makers, estate agents and kitchen fitters all depended on it.",
            "In 2020 the government grew worried about the debts of the builders and limited how much they could borrow. Within two years some of the largest had run out of money. Half-finished towers stood empty, and people who had paid for a flat refused to go on paying the bank. Buyers stayed away and prices fell. Investment in property has dropped every year since 2022, and in the first eleven months of 2026 it was 22% lower than a year before.",
            "The effects spread. Most of the wealth of a typical Chinese family is in its home. 'We feel poorer, so we wait,' said a teacher in Wuhan, who had put off buying a car. Local governments, which used to sell land to builders, lost a large part of their income and cut the pay of some staff. Consumer prices did not rise at all in 2025. When people expect that goods will be no dearer next year, there is little reason to hurry."]),
        ('Selling to the world instead', [
            "Even so, the economy grew by 5% in 2025, exactly the government's target. Part of the answer is exports. Factories sent cars, batteries, machines and solar panels all over the world, and the surplus on trade in goods reached $1.19 trillion, the largest that any country has ever had. Net exports provided 1.6 percentage points of the 5% growth. Consumption provided 2.6 points, and investment only 0.8.",
            "Not everyone is pleased. The United States has put high tariffs on Chinese goods, and Europe and Brazil have taxed its electric cars. Their governments say that cheap imports are destroying jobs. A country as large as China cannot sell more and more abroad for ever, said one economist in Beijing. 'Sooner or later the rest of the world will refuse to buy.'",
            "Many advisers want households to spend more. They save about a third of their income, far more than families in Europe, partly because pensions and health care are limited and they fear a large bill. Better public services might persuade them to save less. The government has paid people to swap old cars and washing machines for new ones, and sales jumped for a time. It has also spent more on railways and power lines. Critics reply that China already has more railways than it can use, and that the money would do more good in the pockets of its people."]),
        'Investment in property in China had an index value of 100 in 2021. Using the data in Extract A (Figure 1), calculate the index of investment in property in 2025. Give your answer to one decimal place.',
        calc2('60.2', '100 × 0.900 × 0.904 × 0.894 × 0.828 = 60.2 (no units, as it is an index)', 'the right method with one slip, or 60.2%; 52.6 (adding the four falls) scores 0'),
        "Explain how the data in Extract A show that other parts of aggregate demand must have supported China's economy after 2021.",
        ['AD = C + I + G + (X − M): a fall in one component can be offset by a rise in others',
         'Figure 1: property investment, a part of I, fell by about 10% a year from 2022 to 2024 and by 17.2% in 2025',
         'Figure 2: real GDP still grew by 3.1% in 2022 and by 5.0% to 5.4% a year from 2023 to 2025',
         'With such a large fall and nothing to replace it, AD and growth would have been much lower',
         'So consumption, other investment, government spending or net exports must have risen',
         'Good answers note that growth was weaker than the 6.1% of 2019, or that growth may also reflect a rise in aggregate supply'],
        ('B', 'We feel poorer, so we wait', 'With the help of a diagram, explain how a fall in house prices may affect real output and the price level.'),
        ['Diagram: AD shifts left from AD1 to AD2 along SRAS (or a Keynesian AS curve): lower real output and a lower price level',
         'Negative wealth effect: homes are the main asset ([[B:Most of the wealth of a typical Chinese family]]), so families feel less secure and consume less',
         'Less confidence and lower expected prices lead people to delay spending ([[B:there is little reason to hurry]])',
         'Investment falls, as building homes is less profitable ([[B:Half-finished towers stood empty]])',
         'Negative multiplier: lower incomes for suppliers such as [[B:Steel works, cement makers]] reduce their workers\' spending',
         'Local government spending may fall too ([[B:lost a large part of their income]])',
         'The size depends on spare capacity, on the MPC and on what else happens to AD; prices did not rise at all in 2025, which fits weak demand',
         'Good answers follow the chain from house prices to consumption and then to output'],
        ('C', 'Sooner or later the rest of the world will refuse to buy', 'Using the data in the extracts and your knowledge of economics, assess the view that an economy that has suffered a large fall in investment should rely on higher exports to recover.'),
        ['Definitions: aggregate demand and its components, net exports, multiplier, accelerator',
         'Context: property investment fell by about 40% in four years while growth stayed at 5% (Extract A); net exports gave [[C:1.6 percentage points of the 5% growth]]',
         'For: higher X shifts AD right and offsets the fall in I, with a multiplier effect on jobs and incomes',
         'Exporters face competition, so efficiency and scale improve and LRAS may shift right',
         'It does not add to government debt, and it earns foreign currency',
         'Against: depends on demand abroad and on the exchange rate; tariffs in response ([[C:put high tariffs on Chinese goods]])',
         'Not all countries can have a surplus at once; small countries can rely on exports more easily than large ones',
         'Workers may gain little if exports are kept cheap by low wages; living standards depend on consumption',
         'Alternative, consumption: the largest component; needs lower saving ([[C:save about a third of their income]]), through better public services, transfers or lower interest rates; temporary schemes may only bring spending forward',
         'Alternative, government spending: quick and direct, but adds to debt and may be wasted ([[C:more railways than it can use]])',
         'Investment may recover on its own once the empty homes are sold, or move to other industries',
         'Evaluation: exports can buy time, but a lasting recovery of a large economy needs demand at home; it depends on size, the state of the world economy, spare capacity and how trade partners respond',
         'Examples: Germany and Japan, which relied on exports for decades and grew slowly when world demand was weak; Ireland and Spain after 2010, where exports led the recovery from a property crash; the USA after 2009, which relied more on spending at home',
         'An overall assessment of whether such an economy should rely on exports'],
        'Checked 26 Dec 2026: property investment, GDP, contributions to growth and consumer prices from the National Bureau of Statistics of China (figures for 2025 and January to November 2026); trade surplus from press reports. The share of about a quarter is the usual estimate for the peak years. Quotations are illustrative.')

def svb(B):
    T = Topic(B, 'Financial markets and monetary policy', 'cfm')
    f1 = chart('Yield on 10-year US government bonds, 2018 to 2023 (yearly average, %)', list(range(2018, 2024)), [('Yield', [F(x, 100) for x in (291, 214, 89, 145, 295, 396)])], '%', ymin=0, fmt_=two, show=[(0, i) for i in range(6)], source='Source: Federal Reserve', half=True)
    f2 = chart('Deposits at Silicon Valley Bank ($ billion)', ['Mar 2020', 'Mar 2021', 'Dec 2022'], [('Deposits', [F(62), F(124), F(1755, 10)])], '$ billion', kind='bar', ymin=0, fmt_=lambda v: '%g' % v, show=[(0, i) for i in range(3)], fig=2, source='Source: bank reports', half=True)
    T.context('Bonds and shares', (1950, '01 a bond price from a coupon and a new yield, the relationship most often got backwards; 03 the same idea on a diagram; 04 deposit protection and moral hazard, untested as a 25 in any paper held'), 'AQA 2019 P2 Q12 (context shape)', 'The bank that failed in two days', [f1, f2],
        ('Safe bonds, big losses', [
            "Silicon Valley Bank was the favourite bank of young technology firms in California. When money poured into the industry in 2020 and 2021, these firms put it in the bank, and deposits doubled in a year. The bank could not lend it all. It bought American government bonds and similar assets that would be repaid many years later. These were thought to be among the safest investments in the world. By the end of 2022 they made up more than half of all that it owned.",
            "Nobody doubted that the government would pay. The danger was a different one. In 2022 the central bank began to raise interest rates faster than at any time for forty years in order to bring down inflation. New bonds paid far more than the old ones that the bank had bought. Anyone who wanted to sell an old bond had to accept a lower price. On paper the bank had lost more than $15 billion.",
            "A bank that never has to sell can wait until its bonds are repaid. But technology firms were now short of cash and began to take their deposits out. On 8 March 2023 the bank said that it had sold $21 billion of assets at a loss of $1.8 billion. Its customers knew each other and talked online. The next day they withdrew over $40 billion. They had asked for another $100 billion by the morning after, when the bank was closed."]),
        ('Who should be protected?', [
            "In the United States the state insures each customer's deposits in a bank up to $250,000. At Silicon Valley Bank about 86% of the money was above this limit, since it belonged to firms that kept the wages of all their workers in one account. By the rules they might have lost part of it. Two days later the government announced that every depositor would get everything back.",
            "Ministers feared that customers of other banks would run as well. A small firm that cannot pay its staff on Friday may be closed by Monday, whether or not its business is sound. The shareholders of the bank lost their money and its managers lost their jobs. The cost, about $20 billion, was met by a charge on other banks. In Britain the bank's local branch was sold to HSBC for £1 over a weekend, and no customer or taxpayer paid anything.",
            "Critics saw a dangerous message. If all deposits are safe, why should a rich firm ask how a bank uses its money? Banks that take risks can then offer higher interest and attract more customers. 'They keep the profit when it goes well, and send us the bill when it does not,' said one member of Congress. Supervisors were blamed too. They had found 31 problems at the bank but were slow to act. Better rules on how much a bank must hold in cash might have made the rescue unnecessary."]),
        'A government bond that has no date for repayment pays interest of $14.50 a year and had a price of $1 000 in 2021. Using the data in Extract A (Figure 1) for 2022, calculate the price of the bond in 2022. Give your answer to the nearest dollar.',
        calc2('$492', 'price = yearly interest ÷ yield = 14.50 ÷ 0.0295 = $491.53, which is $492', 'the right method with a slip or no units (492); $2 034 (the price moved the wrong way) scores 0'),
        'Explain how the data in Extract A show that Silicon Valley Bank was at risk when interest rates went up.',
        ['The price of a bond moves in the opposite direction to its yield, so bonds bought at a low yield lose value when yields rise',
         'Figure 2: deposits doubled from $62 billion to $124 billion in the year to March 2021 and reached $175.5 billion by the end of 2022',
         'Figure 1: this money arrived when yields were very low: 0.89% in 2020 and 1.45% in 2021',
         'Yields then rose to 2.95% in 2022 and 3.96% in 2023, so the bonds bought in 2020 and 2021 were worth much less',
         'Deposits can be taken out at any time, so the bank might have to sell the bonds at a loss',
         'Good answers join the two figures by the dates and do not only describe each of them'],
        ('B', 'Anyone who wanted to sell an old bond had to accept a lower price', 'With the help of a diagram, explain why a rise in interest rates leads to a fall in the price of existing bonds.'),
        ['Diagram: the market for existing bonds, price against quantity, with demand shifting left from D1 to D2 (supply may shift right as holders sell): price falls from P1 to P2. A diagram of the inverse relationship of price and yield is also credited',
         'A bond pays a fixed amount each year (the coupon), whatever happens to interest rates',
         'When rates rise, new bonds and savings accounts pay more ([[B:New bonds paid far more than the old ones]])',
         'So fewer people want the old bond at its old price, and holders try to sell',
         'The price falls until its yield (coupon ÷ price) is about the same as that of new bonds',
         'Example: a bond that pays $14.50 on $1 000 yields 1.45%; to yield 2.95% its price must fall to about $492 if it is never repaid',
         'The fall is larger for bonds that are repaid many years later ([[B:repaid many years later]]), and there is no loss for those who can wait until repayment ([[B:can wait until its bonds are repaid]])',
         'Good answers explain why the yield must match, not only that price and yield are inversely related'],
        ('C', 'every depositor would get everything back', 'Using the data in the extracts and your knowledge of economics, evaluate the view that governments should always protect all of the money that people and firms have deposited in a bank that fails.'),
        ['Definitions: commercial bank, deposit, liquidity, systemic risk, moral hazard, lender of last resort',
         'Context: deposits nearly tripled in less than three years as yields rose from 0.89% to 2.95% (Extract A); [[C:about 86% of the money was above this limit]]',
         'For: prevents runs from spreading; a bank run can break a bank that is solvent, because loans and bonds cannot be sold at once',
         'Systemic risk: failure of banks cuts credit, investment and consumption, so AD falls (as in 2008)',
         'Protects firms that did nothing wrong and their workers ([[C:may be closed by Monday]])',
         'Ordinary customers cannot judge the risks of a bank: asymmetric information',
         'Against: moral hazard for banks, which take more risk, and for large depositors, who stop asking questions ([[C:why should a rich firm ask how a bank uses its money]])',
         'Cost: paid by other banks, and so in the end by their customers, or by taxpayers; opportunity cost',
         'Equity: most of the money above the limit belongs to firms and the wealthy',
         'Middle ways: a limit such as $250 000, or £120 000 in the UK; a quick sale to another bank ([[C:sold to HSBC for £1]]); losses for shareholders and managers but not for customers',
         'Prevention: liquidity and capital ratios, stress tests and prompt supervision ([[C:slow to act]])',
         'Evaluation: a promise to cover all deposits in every case would remove the incentive to be careful; in a panic it may still be right to go beyond the limit; much depends on size, on the risk of contagion and on the quality of the rules',
         'Examples: the queues at Northern Rock in 2007, after which the UK raised its limit; Iceland in 2008, which protected savers at home but not those abroad; Cyprus in 2013, where large depositors lost part of their money',
         'An overall assessment of whether all deposits should always be protected'],
        "Checked 26 Dec 2026: bond yields from the Federal Reserve (yearly averages); losses, withdrawals and supervision from the Federal Reserve's review of April 2023; deposits, the insured limit and the cost of the rescue from published accounts. The UK limit has been £120 000 since December 2025. Quotations are illustrative.")

def france(B):
    T = Topic(B, 'Fiscal policy', 'cfp')
    y = list(range(2019, 2026)); s = 'Source: INSEE'
    f1 = chart('Government spending and revenue in France, 2019 to 2025 (% of GDP)', y, [('Spending', T10(553, 617, 595, 584, 568, 570, 573)), ('Revenue', T10(530, 528, 529, 537, 514, 512, 522))], '% of GDP', ymin=48, fmt_=one, show=[(0, 0), (0, 1), (0, 6), (1, 0), (1, 1), (1, 6)], source=s, half=True)
    f2 = chart('Government debt in France, 2019 to 2025 (% of GDP)', y, [('Debt', T10(982, 1149, 1128, 1114, 1095, 1126, 1157))], '% of GDP', kind='bar', ymin=80, fmt_=one, show=[(0, i) for i in range(7)], fig=2, source=s, half=True)
    T.context('Taxes and government spending', (1920, '01 two gaps read from two lines and then the change between them; 03 spending cuts with a multiplier and the limits of the effect; 04 the size of the state itself, a question the spec allows and no paper held has asked'), 'AQA 2023 P2 Q01–Q04 (shape)', 'France: the price of a large state', [f1, f2],
        ('Fifty-four billion euros', [
            "No large rich country has a bigger government than France. For every €100 that the economy produces, the state, local councils and social security spend about €57. Schools, hospitals, trains and childcare are paid for mainly from taxes. Many French people are proud of this system and many visitors envy it. But for fifty years the government has not once raised as much as it has spent.",
            "The bill is growing. Interest on the debt was expected to cost the central government about €65 billion in 2026 and €74 billion in 2027. It is becoming harder to find the money, because the economy has stopped growing. Real GDP fell at the beginning of 2026, did not change in the spring and fell slightly again in the summer. In October one of the agencies that judge how safe a country's debt is warned that it might soon lower its opinion of France.",
            "The finance minister wants to find €54 billion in savings and extra revenue in the budget for 2027. Most departments have been told that their spending must rise by less than inflation. Help for the unemployed is to be cut, and so are some tax breaks. Spending on defence, by contrast, will rise by more than €6 billion. Unions have called strikes. 'They are taking money out of an economy that is already ill,' said one of their leaders."]),
        ('Too much or too little?', [
            "Those who want a smaller state say that high taxes hold the country back. A French employer pays large social charges on top of each worker's wage, which makes it expensive to hire. Young graduates move to London, Zurich or New York. They add that when the state does so much, it does some of it badly. No private firm could lose money for fifty years, one banker remarked. If spending were lower, taxes could be cut and firms would invest more.",
            "Supporters of the French model see it differently. A worker in France produces about as much in an hour as a worker in Germany and more than one in Britain. Good roads, fast trains and healthy, educated people are part of the reason. Income after tax is shared more equally than in the UK or the United States. If the state stopped paying for health care, people would still need it, and would have to buy it from a private company. In the United States they pay far more.",
            "Other countries do not settle the argument. Denmark and Sweden have high taxes and are among the richest places in the world. Singapore and Switzerland have low ones and are rich as well. 'The question is not how much the state spends but what it gets for the money,' said an adviser to the government in Paris."]),
        'Using the data in Extract A (Figure 1), calculate the percentage change in the size of the budget deficit, measured as a share of GDP, between 2020 and 2025. Give your answer to one decimal place.',
        calc2('−42.7%', '2020: 61.7 − 52.8 = 8.9% of GDP; 2025: 57.3 − 52.2 = 5.1% of GDP; (5.1 − 8.9) ÷ 8.9 = −42.7%', 'both deficits right with a slip, or 42.7% with no sign that it is a fall; −3.8 percentage points scores 1'),
        "Explain how the data in Extract A show that the rise in France's debt was not only the result of the pandemic of 2020.",
        ['Debt rises when the government runs a deficit, and as a share of GDP it rises when debt grows faster than nominal GDP',
         'Figure 2: the ratio jumped from 98.2% to 114.9% in 2020 and then fell to 109.5% in 2023, so the first effect was partly reversed',
         'It then rose again to 115.7% in 2025, above the level of 2020, although the pandemic was long over',
         'Figure 1: spending was still 57.3% of GDP in 2025, 2 points higher than in 2019, while revenue was 0.8 points lower',
         'There was also a deficit in 2019 (55.3% against 53.0%), before the pandemic: this points to a structural deficit',
         'Good answers separate the temporary rise in spending in 2020 from the gap that remained'],
        ('B', 'taking money out of an economy that is already ill', 'With the help of a diagram, explain how a cut in government spending may affect real output in a weak economy.'),
        ['Diagram: AD shifts left from AD1 to AD2 on the flat part of the AS curve (or along SRAS): real output falls from Y1 to Y2 with a small fall in the price level',
         'Government spending is a component of AD; cuts in transfers such as help for the unemployed work through consumption',
         'Negative multiplier: those who lose income spend less, so the final fall is larger than the first',
         'In a weak economy there is spare capacity, so nearly all of the effect is on output and jobs and little on prices ([[B:the economy has stopped growing]])',
         'The multiplier is larger when cuts fall on people with a high MPC',
         'Lower output reduces tax revenue and raises spending on benefits, so the deficit falls by less than planned',
         'Limits: lower borrowing may reduce interest rates ([[B:how safe a country\'s debt is]]) and support private investment; interest rates in the euro area cannot fall for France alone',
         'Good answers explain why the weak economy matters and do not only show a shift of AD'],
        ('C', 'high taxes hold the country back', 'Using the data in the extracts and your knowledge of economics, assess the view that a high level of government spending and taxation is bad for the performance of an economy.'),
        ['Definitions: government spending (current, capital and transfers), tax burden, macroeconomic performance (growth, employment, inflation, balance of payments), crowding out',
         'Context: France spends 57.3% of GDP and raises 52.2%; debt is 115.7% of GDP (Extract A)',
         'For: high taxes on work and profit weaken incentives to work, hire and invest ([[C:makes it expensive to hire]]); LRAS grows more slowly',
         'Skilled people leave ([[C:Young graduates move]]), and high rates may raise little extra (Laffer curve)',
         'Crowding out of resources and of finance; public services face little competition and may be X-inefficient ([[C:it does some of it badly]])',
         'If it leads to debt, interest has an opportunity cost ([[B:€74 billion in 2027]])',
         'Against: spending on education, health and transport raises productivity ([[C:about as much in an hour as a worker in Germany]]) and corrects market failure',
         'Automatic stabilisers are larger, so recessions are less deep',
         'Less inequality, which may support demand and social peace; if the state does not pay, households must ([[C:would have to buy it from a private company]])',
         'What matters: how money is spent, how taxes are designed, and whether spending is covered by revenue ([[C:what it gets for the money]])',
         'Evidence is mixed: [[C:Denmark and Sweden have high taxes]] and [[C:Singapore and Switzerland have low ones]]',
         'Evaluation: a persistent deficit and badly designed taxes are a stronger explanation of weak performance than the size of the state itself; there may still be a point beyond which more spending brings little',
         'Examples: Denmark, with high taxes, high employment and a budget surplus; Sweden, which cut spending after its crisis in the 1990s and grew well; Singapore, with low taxes but a large role for the state in housing and saving',
         'An overall assessment of whether a high level of spending and taxation is bad for economic performance'],
        'Checked 26 Dec 2026: spending, revenue and debt from INSEE; interest and spending plans from the government\'s plan of July 2026 (Reuters); GDP and the warning from Fitch from Euronews, October 2026. Comparisons of hourly output are the usual finding of the OECD. Quotations are illustrative.')

def trainees(B):
    T = Topic(B, 'Supply-side policies', 'css')
    s = 'Source: Department for Education'
    f1 = chart('Apprenticeships started in England by level (thousands)', ['Basic', 'Advanced', 'Higher'], [('2019–20', T10(992, 1409, 825)), ('2024–25', T10(658, 1472, 1407))], 'thousands', kind='bar', ymin=0, fmt_=one, show=[(k, i) for k in (0, 1) for i in range(3)], source=s, half=True)
    f2 = chart('Apprenticeships started in England by age (thousands)', ['Under 19', '19 to 24', '25 and over'], [('2019–20', T10(763, 953, 1510)), ('2024–25', T10(750, 972, 1813))], 'thousands', kind='bar', ymin=0, fmt_=one, show=[(k, i) for k in (0, 1) for i in range(3)], fig=2, source=s, half=True)
    T.context('Interventionist policies', (1900, '01 two totals and two shares before the subtraction; 03 training and LRAS; 04 training by the state against other ways to raise productivity, the comparison weak answers in 2022 P2 Q12 left out'), 'AQA 2024 P2 Q01–Q04 (shape)', 'Learning on the job', [f1, f2],
        ('A tax to pay for training', [
            "British firms spend less on training than firms in most of Europe. It is easy to see why. A company that trains an electrician for three years may lose her to a rival the day after she qualifies. The rival gains a skilled worker and pays nothing for it. If every firm thinks in this way, nobody trains and all of them complain that there are no skilled workers.",
            "Since 2017 large employers in the UK have paid a levy of 0.5% of their wage bill. In England they can claim the money back if they spend it on apprentices. An apprentice has a job, earns a wage and spends part of the week learning. The number of people who started an apprenticeship fell sharply after the change and was about 353,000 in 2024–25. Before the levy it had been around half a million a year.",
            "What the money buys has changed as well. Firms found that the easiest way to use it was to train people who already worked for them. Managers in their forties took courses that were worth a master's degree. 'We were paying the tax in any case, so we sent the finance team,' said one director. Meanwhile there were fewer places at the lowest level, which was often the way into work for a sixteen-year-old who had not done well at school."]),
        ('Will it make Britain more productive?', [
            "The government has changed the rules. Since January 2026 it has paid for the highest courses only for people under 22. From August firms have had twelve months and not two years to use their money, and they have had to pay a larger share of the cost for apprentices aged 25 and over once it runs out. Ministers want the places to go to the young. Some employers warn that they will simply train fewer people.",
            "Skilled workers can do more in an hour, use new machines and solve problems without waiting for a manager. Studies find that people who finish an apprenticeship earn more for many years afterwards, which suggests that they are worth more to their employers. But about four in ten who start do not finish, and training takes time to show results. A bricklayer who begins this year will not be fully skilled until 2029.",
            "Others doubt that training is the main problem. Workers in Britain have less equipment to work with than those in France or Germany, because firms have invested less for decades. A trained engineer with an old machine is still slow, they say. Slow trains, high energy bills and planning rules that stop new factories hold productivity down too. 'You can teach a man to drive a digger, but first somebody has to buy the digger,' said the owner of a building firm in Leeds."]),
        'Using the data in Extract A (Figure 2), calculate by how many percentage points the share of all new apprenticeships started by people aged under 19 changed between 2019–20 and 2024–25. Give your answer to one decimal place.',
        calc2('−2.4 percentage points', '2019–20: 76.3 ÷ (76.3 + 95.3 + 151.0) = 23.7%; 2024–25: 75.0 ÷ (75.0 + 97.2 + 181.3) = 21.2%; 21.22 − 23.65 = −2.4 (−2.5 from rounded shares is accepted)', 'both shares right with no subtraction, or 2.4 with no sign that it is a fall'),
        'Explain how the data in Extract A show that apprenticeships may now do less to help young people into their first job.',
        ['A first job usually needs a low level of entry, and those looking for one are mostly under 19 or a little older',
         'Figure 1: basic apprenticeships fell from 99.2 thousand to 65.8 thousand, by about a third',
         'Higher apprenticeships rose from 82.5 thousand to 140.7 thousand, by about 71%; these suit people who already have qualifications',
         'Figure 2: starts by those aged 25 and over rose by 20%, from 151.0 to 181.3 thousand, while starts by the under-19s fell slightly',
         'So the growth has gone to older workers and higher levels, not to those entering the labour market',
         'Good answers note that the number of under-19s who started hardly fell (76.3 to 75.0 thousand), so the claim should not be exaggerated'],
        ('C', 'Skilled workers can do more in an hour', 'With the help of a diagram, explain how better training may affect real output and the price level in the long run.'),
        ['Diagram: LRAS shifts right from LRAS1 to LRAS2: higher real output and a lower price level than otherwise. A PPF that moves outwards is also credited',
         'Training raises human capital, so output per hour is higher and the same workforce can produce more',
         'It lets firms use better machines ([[C:use new machines]]), so investment may rise as well',
         'Lower unit labour costs also shift SRAS right and make exports more competitive',
         'It reduces structural unemployment, because skills match the jobs on offer: more people are employed and capacity rises',
         'Time lag: costs come first, and the effect on LRAS comes later ([[C:not be fully skilled until 2029]])',
         'Limits: those who do not finish add little ([[C:four in ten who start do not finish]])',
         'Good answers explain the step from skill to productivity to potential output, and separate it from a rise in AD'],
        ('C', 'first somebody has to buy the digger', 'Using the data in the extracts and your knowledge of economics, evaluate the view that government support for training is the most effective way to raise productivity in the UK.'),
        ['Definitions: labour productivity, supply-side policy (interventionist and free-market), human capital',
         'Context: basic starts fell by a third while higher ones rose by 71%, and most growth was among those aged 25 and over (Extract A)',
         'For: market failure in training: the free-rider problem ([[B:The rival gains a skilled worker and pays nothing for it]]) means too little is provided',
         'Skills raise output per hour, wages ([[C:earn more for many years afterwards]]) and tax revenue, and reduce structural unemployment',
         'More equal opportunity, if places go to those with few qualifications',
         'Against: government failure: firms use the money for training that they would have paid for anyway ([[B:we sent the finance team]])',
         'Numbers fell after the levy came in ([[B:Before the levy it had been around half a million]]); a levy is a tax on jobs',
         'Time lags and people who drop out',
         'Alternative, capital investment: tax allowances, infrastructure, cheaper energy; workers need equipment ([[C:less equipment to work with]])',
         'Alternatives: research and development, planning reform, competition and trade, better management, health',
         'Policies work together: skills and machines are complements, so each raises the return on the other',
         'Evaluation: training deals with a real market failure but the design matters; the binding problem in the UK may be low investment, so training alone is unlikely to be the most effective; results differ in the short and long run and between industries',
         'Examples: Germany, Austria and Switzerland, where a large part of the young train in firms that share the cost; the subsidies to train workers in Singapore; Ireland, where foreign investment brought both machines and skills',
         'An overall assessment of whether support for training is the most effective way to raise productivity'],
        'Checked 26 Dec 2026: starts by age and level from the Department for Education; totals before and after the levy from the House of Commons Library; changes to the levy from gov.uk (rules of January and August 2026). About 60% of those who leave an apprenticeship have finished it. Quotations are illustrative.')

def bangladesh(B):
    T = Topic(B, 'The international economy', 'cie')
    f1 = chart('Exports of clothing from Bangladesh by market, 2025–26 ($ billion)', ['EU', 'USA', 'UK', 'Canada', 'Other'], [('Exports', [F(x, 100) for x in (1906, 774, 439, 134, 616)])], '$ billion', kind='bar', ymin=0, fmt_=two, show=[(0, i) for i in range(5)], source='Source: Export Promotion Bureau, Bangladesh', half=True)
    f2 = chart('Real GDP per head in Bangladesh, 1990 to 2025 (US dollars at 2010 prices)', [1990, 2000, 2010, 2020, 2025], [('GDP per head', [F(x) for x in (473, 621, 944, 1605, 1985)])], 'US dollars', ymin=0, fmt_=lambda v: num(round(v)), show=[(0, i) for i in range(5)], fig=2, source='Source: World Bank', half=True)
    T.context('Economic growth and development', (1930, '01 a share from five values with the total to be found; 03 a tariff diagram used from the exporter\'s side; 04 specialisation as a road to development: 2025 P2 Q14 showed that few keep to development and not growth'), 'AQA 2022 P2 Q01–Q04 with 2025 P2 Q14', 'Bangladesh: a country in one shirt', [f1, f2],
        ('From famine to fashion', [
            "In 1974 a famine in Bangladesh killed hundreds of thousands of people. Few expected much of the new country. Today there is a good chance that your T-shirt was made there. Very few countries sell more clothes to the rest of the world. Clothing brings in more than 80% of the money that Bangladesh earns from exports of goods, and about four million people work in the factories.",
            "It began with cheap labour. Sewing needs little capital, and a worker can learn it in weeks. Many of the first workers were young women from villages who had never earned a wage. With money of their own they married later, had fewer children and sent their daughters to school. The country had few other advantages, but it had one more: rich countries let its goods in without a tariff, because it was on the United Nations list of the least developed countries.",
            "The industry has a dark side. In 2013 a building called Rana Plaza fell down and killed more than 1,100 people who had been ordered to go back to work. Buildings are safer now. Wages are still very low. The legal minimum for a garment worker has been 12,500 taka a month, about $100, since the end of 2023, while prices have risen by over 8% a year. In the autumn of 2026 workers on strike closed hundreds of factories."]),
        ('What comes after shirts?', [
            "Success brings its own problems. Bangladesh was due to leave the list of the poorest countries in November 2026. A few weeks before the date, the United Nations agreed to put it off for three years. Without special treatment, clothes from Bangladesh would in time face a tariff of around 12% in Europe, its largest market. India and Viet Nam have agreed trade deals with the EU and would not have to pay it.",
            "Economists have long warned about relying on one product. Orders fell in 2020 when shops in Europe closed, and they fell again in 2025–26. About $4 of every $10 earned from clothes is spent on imported cotton, cloth and buttons. Machines that can sew may one day bring some of the work back to rich countries. 'We are a very good tailor,' said a professor in Dhaka, 'but no country became rich by sewing.'",
            "Others point to history. Britain, Japan and South Korea all started with textiles and moved on to other things. The skills, roads, ports and banks that serve one industry can help the next. Bangladesh already makes most of its own medicines and has begun to export shoes and ships. What it needs, they say, is reliable electricity, better schools and less corruption. Foreign firms invest very little there. With those in place, nobody would need to choose the next industry, because business owners would find it for themselves."]),
        "Using the data in Extract A (Figure 1), calculate the percentage of Bangladesh's exports of clothing that went to the EU and the UK together in 2025–26. Give your answer to one decimal place.",
        calc2('60.6%', '19.06 + 4.39 = 23.45; total = 19.06 + 7.74 + 4.39 + 1.34 + 6.16 = 38.69; 23.45 ÷ 38.69 = 60.6%', 'the total and the sum right with a slip in the division, or 60.6 without units; 49.3% (the EU alone) scores 0'),
        'Explain how the data in Extract A show that Bangladesh may be both successful and at risk.',
        ['Success is shown by rising average income; risk comes from depending on a few markets for one product',
         'Figure 2: real GDP per head rose from $473 in 1990 to $1 985 in 2025, more than four times as much',
         'Growth got faster: a rise of $148 in the 1990s, but $661 between 2010 and 2020',
         'Figure 1: almost half of clothing exports (49%) go to the EU and a fifth to the USA, so a tariff or a recession there would be a large shock',
         'The figures are only for clothes, and an average does not show how income is shared',
         'Good answers use one figure for success and the other for risk, and explain why depending on one market matters'],
        ('C', 'face a tariff of around 12% in Europe', 'With the help of a diagram, explain how a tariff on clothes from Bangladesh would affect producers and consumers in the EU.'),
        ['Diagram: domestic demand and supply with a world price Pw and Pw + tariff: imports shrink from Q1–Q4 to Q2–Q3; tariff revenue and the two triangles of welfare loss are shown',
         'The tariff raises the price of imported clothes, so consumers in the EU pay more and buy less: consumer surplus falls',
         'Producers in the EU sell more at a higher price: producer surplus rises',
         'The government collects revenue equal to the tariff times the quantity of imports',
         'The loss of consumers is larger than the gains of producers and government: a net welfare loss',
         'If other suppliers pay no tariff ([[C:would not have to pay it]]), buyers switch to them: trade is diverted, the price rises by less and EU producers gain little',
         'Bangladesh loses orders and may have to accept a lower price before tax to stay in the market',
         'Good answers use the areas on the diagram and notice that the tariff falls on one supplier only'],
        ('C', 'no country became rich by sewing', 'Using the data in the extracts and your knowledge of economics, evaluate the view that specialising in a single industry is a good way for a less developed country to achieve economic development.'),
        ['Definitions: economic development (income, health, education, choice), growth, specialisation, comparative advantage, primary and manufactured goods',
         'Context: real GDP per head is more than four times its level of 1990 (Extract A) and clothing earns [[B:more than 80%]] of exports of goods',
         'For: comparative advantage in work that needs much labour and little capital ([[B:a worker can learn it in weeks]]); economies of scale; clusters of suppliers',
         'Export earnings pay for imports of machines and medicines; jobs move people out of farming, where productivity is low (Lewis model)',
         'Development as well as growth: women\'s incomes, smaller families and schooling ([[B:sent their daughters to school]])',
         'A first step to other industries ([[C:all started with textiles and moved on]])',
         'Against: exposed to shocks ([[C:Orders fell in 2020]]), to changes in tariffs and to new technology',
         'Low value added ([[C:imported cotton, cloth and buttons]]) and many poor competitors keep wages down ([[B:Wages are still very low]]); growth can go with unsafe work ([[B:Rana Plaza]])',
         'A single industry with political power may block reforms and take land, power and credit from others',
         'Clothing is better than a single primary product, since prices are steadier and skills are learnt',
         'Alternatives: diversification, education, infrastructure, foreign investment, good institutions ([[C:reliable electricity, better schools and less corruption]])',
         'Evaluation: specialisation can start development, but it does not complete it; it depends on what is done with the income, on access to markets and on whether skills can be used elsewhere',
         'Examples: South Korea, which moved from textiles to ships and electronics; Viet Nam, from clothes to phones; Zambia, where dependence on copper has brought booms and slumps',
         'An overall assessment of whether specialising in one industry is a good way to achieve development'],
        'Checked 26 Dec 2026: exports by market from the Export Promotion Bureau of Bangladesh (The Business Standard, July 2026); GDP per head from the World Bank (FRED series NYGDPPCAPKDBGD); the delay to November 2029 from Prothom Alo and the East Asia Forum, which notes that duty-free entry to the EU will last to the end of 2032; wages and strikes from Al Jazeera, November 2026. The agreement between the EU and India had been concluded but may not yet be fully in force. Quotations are illustrative.')

def america(B):
    T = Topic(B, 'Macroeconomic objectives and policy', 'cmo')
    y = list(range(2019, 2026)); s = 'Source: US Bureau of Labor Statistics'
    f1 = chart('Consumer price inflation in the USA, 2019 to 2025 (yearly average, %)', y, [('Inflation', T10(18, 12, 47, 80, 41, 29, 26))], '% a year', ymin=0, fmt_=one, show=[(0, i) for i in range(7)], source=s, half=True)
    f2 = chart('Unemployment in the USA, 2019 to 2025 (yearly average, %)', y, [('Unemployment', T10(37, 81, 54, 36, 36, 40, 43))], '% of the labour force', kind='bar', ymin=0, fmt_=one, show=[(0, i) for i in range(7)], fig=2, source=s, half=True)
    T.context('The Phillips curve', (1940, '01 three rates compounded into a rise in the price level; 03 a movement along the short-run Phillips curve; 04 whether the trade-off still exists, judged with seven years of data that support both sides'), 'AQA 2024 P2 Q11–Q12 with 2023 P2 Q07', 'The recession that never came', [f1, f2],
        ('A painless cure?', [
            "In the summer of 2022 prices in the United States were rising by 9% a year, the fastest for forty years. Petrol and food were dearer after Russia invaded Ukraine. Goods were stuck in ports. Families had also saved the large cheques that the government had sent them during the pandemic and were eager to spend. There were two vacancies for every person out of work, and firms offered higher pay to anyone who would take a job.",
            "The central bank, the Federal Reserve, raised its interest rate from almost zero to more than 5% in sixteen months. Many economists expected a recession. Mortgages, car loans and credit cards all cost more. One former finance minister said that unemployment would have to stay above 5% for five years. 'There is no painless way to do this,' an adviser to the central bank warned.",
            "Yet the recession never came. By 2024 inflation was below 3%, while unemployment was hardly higher than before. Workers who had been afraid to move changed to better jobs. Ports cleared and energy became cheaper. Women and immigrants joined the labour force in large numbers, which helped firms to fill their vacancies without paying ever higher wages."]),
        ('Was it luck?', [
            "Those who believe in the old rule say that it did apply. Vacancies fell by almost half, they point out, and it became much harder to find a first job. Unemployment did go up from its low point. The cost was smaller than in the past because people trusted the central bank. As they expected inflation to return to 2%, they did not ask for pay rises of 8%. In the 1970s nobody had such faith, and it took unemployment of over 10% to bring prices under control.",
            "Others think that the bank had little to do with it. Prices rose because supply was cut off and came down when supply came back. On this view higher interest rates did not cure inflation, and lower ones would not have made it worse. 'The fever would have passed without the medicine,' said a union economist.",
            "The story is not over. Another rise in energy prices pushed inflation up again in 2026. By October one official measure of it was close to 4%, almost twice the target, although unemployment was still low at a little over 4%. In December the central bank raised its interest rate again, to between 4% and 4.25%. It forecast that unemployment would hardly change. Critics replied that this was exactly what it had hoped for the last time, and that nobody should count on being lucky twice."]),
        'Using the data in Extract A (Figure 1), calculate the total percentage rise in the average level of consumer prices in the USA between 2020 and 2023. Give your answer to one decimal place.',
        calc2('17.7%', '1.047 × 1.080 × 1.041 = 1.177, a rise of 17.7%', 'the right method with one slip, or 17.7 without units; 16.8% (adding the three rates) scores 0'),
        'Explain how the data in Extract A show that inflation can fall without a large rise in unemployment.',
        ['A fall in inflation is usually expected to come with weaker demand and higher unemployment',
         'Figure 1: inflation fell from 8.0% in 2022 to 2.9% in 2024, by 5.1 percentage points, and to 2.6% in 2025',
         'Figure 2: unemployment was 3.6% in both 2022 and 2023 and only 4.0% in 2024',
         'So a fall in inflation of about five points came with a rise in unemployment of 0.4 points',
         'By 2025 unemployment had reached 4.3%, so there was some cost, but far less than the 8.1% of 2020',
         'Good answers use both series for the same years and may suggest a reason, such as better supply'],
        ('B', 'There is no painless way to do this', 'With the help of a diagram, explain why policies that reduce inflation may increase unemployment in the short run.'),
        ['Diagram: short-run Phillips curve with a movement from A to B: lower inflation and higher unemployment. AD shifting left along SRAS is also credited',
         'Higher interest rates reduce consumption and investment ([[B:Mortgages, car loans and credit cards all cost more]]), so AD grows more slowly',
         'Firms sell less and need fewer workers: cyclical unemployment rises, as labour is a derived demand',
         'With fewer vacancies workers have less power to ask for higher pay, so costs and prices rise more slowly',
         'At the start the labour market was very tight ([[B:two vacancies for every person out of work]]), so vacancies could fall first and jobs later',
         'If expected inflation falls, the short-run curve shifts down and the cost in jobs is smaller',
         'In the long run unemployment returns to its natural rate (vertical long-run curve)',
         'Good answers explain the chain from interest rates to jobs to wages and do not only describe the curve'],
        ('C', 'nobody should count on being lucky twice', 'Using the data in the extracts and your knowledge of economics, evaluate the view that governments no longer have to choose between low inflation and low unemployment.'),
        ['Definitions: inflation, unemployment, short-run and long-run Phillips curve, natural rate of unemployment (NRU), trade-off',
         'Context: inflation fell from 8.0% to 2.9% while unemployment rose only from 3.6% to 4.0%; but in 2020 to 2022 inflation rose as unemployment fell (Extract A)',
         'For: expectations: a trusted central bank can lower inflation at little cost ([[C:people trusted the central bank]])',
         'Supply: when AS shifts right both improve ([[B:joined the labour force in large numbers]]); cost-push inflation can pass by itself ([[C:came down when supply came back]])',
         'In the long run there is no trade-off: the curve is vertical at the NRU, so more demand brings only inflation',
         'Globalisation, weaker unions and online prices may have made the short-run curve flatter',
         'Against: from 2020 to 2022 demand cut unemployment from 8.1% to 3.6% and inflation rose: a movement along the curve',
         'There was a cost: [[C:Vacancies fell by almost half]] and unemployment rose to 4.3% by 2025',
         'Supply shocks make both worse, which gives a harder choice: fight inflation or protect jobs (2022 and 2026)',
         'Expectations can be lost ([[C:In the 1970s nobody had such faith]]), and then the cost is high',
         'Supply-side policies can improve both over time, but they are slow',
         'Evaluation: the conflict is smaller when expectations are anchored and shocks are on the supply side, but it has not gone; one country in a few years is weak evidence, with other causes at work',
         'Examples: the USA from 1979 to 1982, when inflation fell from over 13% and unemployment rose above 10%; the UK from 1997 to 2007, when both were low; Spain since 2013, where unemployment fell by more than half without much inflation until 2022',
         'An overall assessment of whether governments still face a choice between low inflation and low unemployment'],
        'Checked 26 Dec 2026: inflation from the US Bureau of Labor Statistics (CPI-U, yearly averages); unemployment from the BLS and the OECD; the rise in interest rates of December 2026, the inflation measure (PCE, 3.8% in October) and the forecasts from press reports of the decision. Quotations are illustrative.')

def greece(B):
    T = Topic(B, 'Economic growth', 'ceg')
    f1 = chart('Real GDP of Greece in three quarters (€ billion at 2010 prices)', ['Spring 2007', 'Autumn 2013', 'Summer 2026'], [('Real GDP', T10(626, 455, 545))], '€ billion', kind='bar', ymin=0, fmt_=one, show=[(0, i) for i in range(3)], source='Source: Eurostat', half=True)
    f2 = chart('Unemployment in Greece, 2007 to 2025 (%)', list(range(2007, 2026, 2)), [('Unemployment', T10(84, 96, 179, 275, 249, 215, 173, 148, 111, 89))], '% of the labour force', ymin=0, fmt_=one, show=[(0, 0), (0, 3), (0, 9)], fig=2, source='Source: OECD', half=True)
    T.context('The economic cycle', (1920, '01 the growth still needed, where the fall from the peak (12.9%) is the tempting answer; 03 lost capacity after a slump, which most answers show as AD alone; 04 lasting damage from recessions, not asked in any paper held'), 'AQA 2024 P2 Q09 with 2023 P2 Q14 (shape)', 'Greece, twenty years on', [f1, f2],
        ('The long slump', [
            "Few rich countries have ever been through a slump like the one in Greece. It began when lenders lost faith in a government that had borrowed too much and had not told the truth about it. From 2010 other euro countries and the IMF lent it hundreds of billions of euros. In return the government had to cut wages and pensions, sell state firms and raise taxes. By the end of 2013 the economy was more than a quarter smaller than in 2007.",
            "The human cost was great. More than a quarter of workers had no job, and among the young it was more than half. Shops were boarded up and hospitals ran short of medicines. Hundreds of thousands of people left, and they were not a random group. Doctors went to Germany, engineers to the Gulf and scientists to America. 'We paid for their education, and someone else has the benefit,' said a retired head teacher in Patras.",
            "Firms that might have grown went bankrupt. Those that survived did not replace their machines, and for some years so little was invested that the country's stock of buildings and equipment became smaller. People who had been out of work for three or four years lost their skills and the habit of work, and employers did not want them. A recession that starts with too little spending can end by damaging the ability to produce."]),
        ('A better decade', [
            "Greece is now one of the faster-growing countries in the euro area. Real GDP has gone up by about 2% a year since 2023. Tourists arrive in record numbers, foreign firms are building data centres, and money from the EU is paying for railways and solar farms. The government raises more than it spends. Its debt, which was over 200% of GDP in 2020, was down to 147% five years later. Some of those who left have come home.",
            "Even so, the country has not made up the ground that it lost. Had output grown by just 1% a year since 2007, it would be about 20% larger than it was then, and not smaller. Wages buy less than they did before the crisis. Investment is still low by European standards, and the population is getting older and smaller. Many people of working age are not looking for a job at all.",
            "Some economists think that the slump had a useful side. Greece had lived beyond its means, they say, with a large public sector and many protected professions, and reforms that had been put off for thirty years were made in five. Tax is now paid online and new firms can be opened in a day. 'You do not repair the roof while the sun is shining,' said one former minister. Others reply that the same reforms could have been made without throwing a million people out of work."]),
        'Using the data in Extract A (Figure 1), calculate the percentage by which real GDP would have to grow after the summer of 2026 to return to its level of spring 2007. Give your answer to one decimal place.',
        calc2('14.9%', '(62.6 − 54.5) ÷ 54.5 = 14.9%', 'the right method with a slip, or 14.9 without units; 12.9% (the wrong base, 2007) scores 1'),
        'Explain how the data in Extract A show that the Greek economy has recovered only in part.',
        ['A full recovery would mean that output and unemployment are back to where they were before the slump, or on the path they were on',
         'Figure 1: real GDP fell from €62.6 billion in spring 2007 to €45.5 billion in autumn 2013, by about 27%',
         'It has since grown by about 20% to €54.5 billion, but this is still about 13% below the peak',
         'Figure 2: unemployment has fallen from 27.5% in 2013 to 8.9% in 2025, close to the 8.4% of 2007',
         'So the labour market looks almost normal while output does not',
         'Good answers suggest why the two differ, such as people who left the country or lower productivity'],
        ('B', 'end by damaging the ability to produce', "With the help of a diagram, explain how a long recession may reduce an economy's potential output."),
        ['Diagram: LRAS shifts left from LRAS1 to LRAS2 (or a PPF moves inwards) after AD has shifted left; potential output falls from Y1 to Y2',
         'Start: a fall in AD takes output below potential, a negative output gap',
         'Capital: firms do not replace machines ([[B:stock of buildings and equipment became smaller]]), so there is less capital per worker',
         'Labour: the skilled leave ([[B:Doctors went to Germany]]), so the size and quality of the workforce fall',
         'Hysteresis: people without a job for years lose skills ([[B:lost their skills and the habit of work]]); cyclical unemployment becomes structural',
         'Firms that close take knowledge and links to customers with them',
         'So when demand comes back, output cannot return to its old path, and inflation may appear sooner',
         'Good answers separate actual from potential output and explain how the first affects the second'],
        ('C', 'the country has not made up the ground that it lost', 'Using the data in the extracts and your knowledge of economics, assess the view that recessions do lasting damage to an economy.'),
        ['Definitions: recession, economic cycle, output gap, actual and potential output, hysteresis',
         'Context: output is still about 13% below its peak of 2007, while unemployment is close to its old level (Extract A)',
         'For: lower investment leaves a smaller and older capital stock ([[C:Investment is still low]])',
         'Hysteresis in the labour market; those who start work in a slump earn less for many years',
         'Emigration of the young and skilled, which also makes the population older',
         'Public debt rises as tax revenue falls, and this limits spending on education and infrastructure later',
         'Against: most recessions are short and followed by fast growth, as spare capacity is used again',
         'Weak firms close and resources move to better uses (creative destruction); pressure for reform ([[C:reforms that had been put off for thirty years]])',
         'A boom that could not last may explain the loss: output in 2007 was above what the economy could sustain ([[C:lived beyond its means]])',
         'The policy response matters: quick support for jobs and banks limits damage; cuts in a slump add to it; Greece could not devalue or set its own interest rate',
         'What would have happened without the slump cannot be known ([[C:Had output grown by just 1% a year]])',
         'Evaluation: length and depth decide: short slumps leave little trace, long ones with mass unemployment and a banking crisis leave a lot; good policy can prevent much of it',
         'Examples: Sweden, which grew well after its crisis of the early 1990s; the UK, where productivity has grown slowly since 2008; the pandemic recession of 2020, after which most rich countries recovered within about two years because jobs were protected',
         'An overall assessment of whether recessions do lasting damage'],
        'Checked 26 Dec 2026: real GDP by quarter from Eurostat (FRED series CLVMNACSCAB1GQEL, seasonally adjusted); unemployment from the OECD (yearly averages); debt from the IMF, 2026. Quotations are illustrative.')
