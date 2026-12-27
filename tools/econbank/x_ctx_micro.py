"""Six more full 40-mark data questions for the Micro topics of the February mock (26 Dec 2026). Every market is real and
every figure was looked up; the people quoted are illustrative. Shapes: AQA Paper 1, Section A (2, 4, 9 and 25 marks)."""
from topic import *

def register(B):
    smoking(B); coffee(B); football(B); tipping(B); alcohol(B)

p2 = lambda v: '£%.2f' % v
one = lambda v: '%.1f' % v
whole = lambda v: '%d' % v

def smoking(B):
    T = Topic(B, 'Elasticity', 'cel')
    y = list(range(2015, 2025))
    f1 = chart('Average price of 20 king size cigarettes in the UK, 2015 to 2024 (£)', y, [('Price', [F(x, 100) for x in (888, 930, 954, 1023, 1077, 1111, 1152, 1261, 1425, 1585)])], '£', ymin=6, fmt_=p2, show=[(0, 4), (0, 9)], source='Source: ONS', half=True)
    f2 = chart('Adults who smoke in the UK, 2015 to 2024 (%)', y, [('Smokers', [F(x, 10) for x in (172, 158, 151, 147, 141, 140, 133, 129, 119, 106)])], '% of adults', kind='bar', ymin=0, fmt_=one, show=[(0, 0), (0, 4), (0, 9)], fig=2, source='Source: ONS, in ASH', half=True)
    T.context('Price elasticity of demand', (1870, '01 PED from two figures: two percentage changes and a sign; 03 inelastic demand and tax revenue (2019 P1 family); 04 is about equity: a regressive tax set against the health gains of the same group'), 'AQA 2019 P1 Q05–Q08 (shape)', 'The price of a cigarette', [f1, f2],
        ('The most taxed product in the shop', [
            "Few products are taxed as heavily as tobacco. The duty has gone up faster than prices in general in most years, and in 2024 a packet of 20 cost almost £16. For the Treasury it has been a reliable source of money. Most smokers began when they were young and find it very hard to stop, so many of them pay the higher price and cut back on something else. A small rise in price leaves sales nearly as high as before.",
            "Yet the receipts are no longer growing. Duty on tobacco brought in about £7.6 billion in 2025–26, less than it did ten years earlier. Some people have given up. Others have switched to vapes, which cost much less, or roll their own cigarettes. The government now taxes vapes as well. Since October 2026 there has been a duty of £2.20 on every 10 ml of vaping liquid, and the duty on cigarettes was raised on the same day so that smoking would not become the cheaper habit.",
            "There is another way to avoid the tax. HMRC thinks that about 14% of the duty that should be paid on tobacco is lost, mainly because packets are smuggled or sold illegally. That costs £1.3 billion a year. The share is lower than it was twenty years ago, when it was over 21%."]),
        ('Who gives up, and why?', [
            "Smoking is not spread evenly. In 2025 about 17% of people in routine and manual jobs smoked, compared with 6% of managers and professionals. A tax of the same amount on each packet therefore takes a much larger share of a low income. 'For a cleaner who cannot stop, this is a pay cut,' said one charity worker. Doctors reply that poorer smokers are more likely to give up when the price rises, and that they gain the most from better health.",
            "Price is not the only thing that has changed. Smoking in pubs and offices has been banned since 2007. Packets are plain and kept out of sight. Nicotine patches and advice are free on the NHS in many areas. Young people have grown up seeing fewer adults smoke. From 2027 it will be illegal to sell tobacco to anyone born on or after 1 January 2009.",
            "Economists find it hard to say how much of the fall in smoking is due to tax. Studies suggest that when the price goes up by 10%, sales fall by about 4% in rich countries, and by rather more after several years. Teenagers react more strongly than older smokers. 'Tax works, but it works slowly and it works best on those who have not yet started,' one of them concluded."]),
        'Assume that the percentage of adults who smoke measures the quantity of cigarettes demanded and that nothing else affected demand. Using the data in Extract A for 2019 and 2024, calculate the price elasticity of demand for cigarettes. Give your answer to two decimal places.',
        calc2('−0.53', 'price: (15.85 − 10.77) ÷ 10.77 = +47.2%; quantity: (10.6 − 14.1) ÷ 14.1 = −24.8%; −24.8 ÷ 47.2 = −0.53', '0.53 without the minus sign, or both percentage changes right with a slip in the division'),
        'Explain how the data in Extract A show that the price of cigarettes may not be the only cause of the fall in smoking.',
        ['A rise in price causes a movement along the demand curve, but other factors can shift it',
         'Figure 1: between 2015 and 2019 the price rose by about 21% (£8.88 to £10.77)',
         'Figure 2: over the same years the share who smoke fell from 17.2% to 14.1%, a fall of about 18%',
         'Between 2019 and 2024 the price rose much faster, by 47%, but the share fell by only about 25%',
         'So the fall is not in step with the price: the response looks much stronger in the first period, which suggests that something else was at work',
         'Good answers name a likely cause, such as vapes or changing attitudes, or point out that money prices ignore inflation'],
        ('B', 'A small rise in price leaves sales nearly as high as before', 'With the help of a diagram, explain why a rise in the tax on cigarettes is likely to increase tax revenue.'),
        ['Diagram: steep demand curve; the tax shifts supply up from S1 to S2; price rises by most of the tax and quantity falls a little; the area of tax revenue is shaded',
         'Demand is price inelastic: the fall in quantity is a smaller percentage than the rise in price',
         'Reasons: addiction ([[B:find it very hard to stop]]), few close substitutes for some smokers, habit',
         'Tax revenue is the tax per packet times the number sold, so a higher tax on nearly as many packets brings in more',
         'Consumers pay most of the tax when demand is inelastic, so producers have little reason to absorb it',
         'Limits: revenue has stopped growing as substitutes appear ([[B:switched to vapes]]) and as sales move to the illegal market ([[B:smuggled or sold illegally]])',
         'Good answers link the size of the revenue area to the value of PED and do not only say that demand is inelastic'],
        ('C', 'For a cleaner who cannot stop, this is a pay cut', 'Using the data in the extracts and your knowledge of economics, evaluate the view that high taxes on tobacco do more harm than good to people on low incomes.'),
        ['Definitions: indirect tax, regressive tax, demerit good, equity, price elasticity of demand',
         'Context: a packet rose from £10.77 to £15.85 in five years while the share who smoke fell from 14.1% to 10.6% (Extract A)',
         'For: the tax is regressive, as it takes [[C:a much larger share of a low income]], and smoking is more common in low-paid jobs ([[C:about 17% of people in routine and manual jobs]])',
         'Demand is inelastic, so most of those who pay cannot easily avoid it; they cut back on other things ([[B:cut back on something else]])',
         'Pushes some towards illegal tobacco ([[B:smuggled or sold illegally]]), which is unregulated',
         'Against: the poor may be more sensitive to price, so more of them stop ([[C:more likely to give up when the price rises]]), and those who stop have more money as well as better health',
         'If the good is a demerit good, buyers underestimate the harm; the tax helps them to act in their own long-run interest',
         'It keeps the young from starting ([[C:Teenagers react more strongly]]), so the gain grows with time',
         'External benefits: less illness in families and less strain on the NHS, which poorer people depend on more',
         'What happens to the revenue matters: £7.6 billion can pay for services and benefits that favour low incomes',
         'Harm can be reduced by help to stop ([[C:Nicotine patches and advice are free]]) and by cheaper substitutes; other policies such as age limits do not cost the smoker money',
         'Evaluation: the group gains on average over a lifetime but those who go on smoking lose, so equity depends on whether we look at smokers today or at everyone in the group, and on elasticity',
         "Examples: Australia, where very high duties went with a fall in smoking and a large illegal market; the UK's plain packets, which cost smokers nothing; the levy on sugary drinks from 2018, where makers changed the recipe and buyers did not have to pay",
         'An overall assessment of whether high taxes on tobacco harm or help people on low incomes'],
        'Checked 26 Dec 2026: cigarette prices from the ONS (series CZMP); smoking rates from the ONS, 2011 to 2025; duty receipts and the tobacco tax gap from HMRC; vaping duty from gov.uk. The figure of 4% for a 10% price rise is the usual estimate for rich countries. Quotations are illustrative.')

def coffee(B):
    T = Topic(B, 'Price determination in a competitive market', 'cpd')
    y = list(range(2017, 2026))
    s = 'Source: IMF'
    f1 = chart('World price of arabica coffee, 2017 to 2025 (US cents per pound)', y, [('Arabica', [F(x) for x in (151, 133, 131, 151, 205, 255, 206, 255, 383)])], 'US cents per pound', ymin=0, fmt_=whole, show=[(0, 3), (0, 6), (0, 8)], source=s, half=True)
    f2 = chart('World price of robusta coffee, 2017 to 2025 (US cents per pound)', y, [('Robusta', [F(x) for x in (101, 85, 74, 69, 90, 104, 119, 201, 220)])], 'US cents per pound', ymin=0, fmt_=whole, show=[(0, 3), (0, 6), (0, 8)], fig=2, source=s, half=True)
    T.context('Related markets', (1890, '01 a gap between two prices in two years and then a ratio; 03 the lag between price and supply, which needs the short and long run kept apart; 04 weighs harm to two groups, which stops a one-sided answer'), 'AQA 2023 P3 Q32 with 2019 P1 Q01–Q04', 'The price of coffee', [f1, f2],
        ('Why your coffee costs more', [
            "In February 2025 a pound of arabica beans cost $4.40 on the world market, the highest price ever recorded. Brazil, which grows more coffee than any other country, had been through a long drought. Hot, dry weather had also cut the harvest in Vietnam, the largest producer of robusta. Growers could not simply plant more. A new coffee tree takes three or four years to give its first real crop, and beans that are already stored soon run out.",
            "Drinkers, meanwhile, hardly changed their habits. Coffee is a small part of most budgets and many people would not start the day without it. Some makers of instant coffee and cheaper blends used less arabica and more robusta, a stronger and more bitter bean, and its price rose too. 'When one goes up, buyers run to the other,' said a trader in London.",
            "Then politics added to the problem. In the summer of 2025 the United States put a high tariff on goods from Brazil, and shiploads of beans were sent elsewhere or held back. When coffee was taken off the list in November, prices began to fall. By the autumn of 2026 there was talk of a record Brazilian crop and of too many beans. Those who had planted trees when the price was high now feared that they would sell their first harvest when it was low."]),
        ('Winners and losers', [
            "Most of the world's coffee is grown on small family farms. For many of them it is the only product that brings in cash. A high price sounds like good news, but a farmer who has lost half the crop to drought has little to sell. Many had also agreed a price months earlier and gained nothing when the market rose. After a few bad years some families cut down their trees, and it then takes years to return.",
            "In rich countries the picture is different. The beans are only a small part of the price of a cup bought in a café. Rent, wages, milk and energy cost far more. The price of a cup therefore rises much less than the price of beans, but it seldom comes down again. In supermarkets, where beans are most of the cost, a jar or packet went up by much more, and poorer households noticed it.",
            "Large firms can protect themselves. They hold stocks, buy in several countries and fix prices in advance. Small roasters cannot, and some of them closed. Governments have tried to help growers. For almost thirty years, until 1989, coffee countries agreed to limit exports in order to keep the price steady. The agreement collapsed when members could not agree on their shares. Today some buyers pay a guaranteed minimum price under fair trade schemes, but these cover only a small part of what is sold."]),
        'Using the data in Extract A, calculate how many times larger the gap between the price of arabica and the price of robusta was in 2025 than in 2020. Give your answer to one decimal place.',
        calc2('2.0 times', '2020: 151 − 69 = 82 cents; 2025: 383 − 220 = 163 cents; 163 ÷ 82 = 1.99, which is 2.0 times', 'both gaps right (82 and 163 cents) with no ratio or a slip, or an answer of 99% larger'),
        'Explain how the data in Extract A show that arabica and robusta coffee are likely to be substitutes.',
        ['When the price of one substitute rises, demand for the other increases, which pulls its price up too',
         'Figure 1: arabica rose from 206 to 383 cents between 2023 and 2025, by about 86%',
         'Figure 2: robusta rose from 119 to 220 cents over the same years, by about 85%, almost the same',
         'Both prices were also low from 2018 to 2020 and rose together from 2020 to 2022',
         'They do not always move together: from 2022 to 2023 arabica fell while robusta went on rising, so they are not perfect substitutes',
         'Good answers note that a shared cause, such as bad weather or higher costs, could also explain the pattern'],
        ('B', 'their first harvest when it was low', 'With the help of a diagram, explain why a high price of coffee today may lead to a low price several years later.'),
        ['Diagram: supply shifts right from S1 to S2 against a steep demand curve: price falls from P1 to P2 and quantity rises. A diagram with an inelastic short-run and an elastic long-run supply curve is also credited',
         'The high price is a signal of scarcity and gives growers an incentive to plant more, as higher profit is expected',
         'In the short run supply is inelastic, so nothing changes at first ([[B:takes three or four years]])',
         'When the new trees bear fruit, more is supplied at every price; better weather may add to it ([[B:a record Brazilian crop]])',
         'Many growers act on the same signal at the same time, without knowing what the others are doing, so too much is planted',
         'Demand is inelastic, because coffee is a habit and a small part of spending ([[B:many people would not start the day without it]]), so price has to fall a long way to clear the market',
         'The low price then leads some to cut down trees ([[C:cut down their trees]]), and the cycle may start again',
         'Good answers separate the short run from the long run and explain the size of the fall with elasticity'],
        ('C', 'A high price sounds like good news', 'Using the data in the extracts and your knowledge of economics, assess the view that large changes in the price of coffee do more harm to those who produce it than to those who consume it.'),
        ['Definitions: price determination, price elasticity of demand and supply, producer and consumer surplus, volatility',
         'Context: arabica nearly tripled between 2019 and 2025 and robusta did the same (Extract A)',
         'Producers: revenue is price times quantity, so a farm with a poor harvest may lose even at a high price ([[C:has little to sell]])',
         'Unstable income: hard to plan, borrow or invest; dependence on one crop ([[C:the only product that brings in cash]])',
         'The lag in supply: planting in response to high prices leads to low ones later ([[B:sell their first harvest when it was low]])',
         'But growers whose crop was not damaged gain a great deal from inelastic demand, and high prices pay for new trees',
         'Consumers: lower real income and consumer surplus, above all for poorer households ([[C:poorer households noticed it]])',
         'But coffee is a small part of spending, beans are a small part of a cup ([[C:only a small part of the price of a cup]]) and there are substitutes such as tea',
         'Prices are slow to come down ([[C:it seldom comes down again]]), which may show the market power of large sellers',
         'Firms between the two: small roasters suffer, large ones are protected ([[C:fix prices in advance]])',
         'Can the harm be reduced? Contracts, saving in good years, other crops, minimum prices; export limits failed ([[C:The agreement collapsed]])',
         'Evaluation: the loss is a small part of a consumer\'s income but may be most of a grower\'s, so the harm depends on income and choice as well as on the size of the price change; not all producers are the same',
         'Examples: cocoa, where the record prices of 2024 came with very poor harvests in Ghana and Ivory Coast; the low coffee prices of about 2001, which drove many growers in Central America off the land; olive oil after the droughts in Spain',
         'An overall assessment of whether producers or consumers suffer more from large changes in price'],
        'Checked 26 Dec 2026: annual average prices from the IMF (FRED series PCOFFOTMUSDA and PCOFFROBUSDA), rounded; record price, tariffs and falling prices from press reports of 2026. The International Coffee Agreement limited exports for most of the years from 1962 to 1989. Quotations are illustrative.')

def football(B):
    T = Topic(B, 'The labour market', 'clm')
    s = 'Source: Deloitte'
    f1 = chart('Revenue of Premier League clubs by source, 2024–25 (£ billion)', ['Broadcast', 'Commercial', 'Matchday'], [('Revenue', [F(34, 10), F(24, 10), F(1)])], '£ billion', kind='bar', ymin=0, fmt_=one, show=[(0, i) for i in range(3)], source=s, half=True)
    f2 = chart("Revenue of clubs in the Women's Super League, 2021–22 to 2024–25 (£ million)", ['2021–22', '2022–23', '2023–24', '2024–25'], [('Revenue', [F(x) for x in (32, 48, 65, 90)])], '£ million', kind='bar', ymin=0, fmt_=whole, show=[(0, i) for i in range(4)], fig=2, source=s, half=True)
    T.context('Demand for labour', (1880, '01 a total in billions divided by a figure in millions; 03 MRP shift (2018 P1 Q7 family); 04 productivity against discrimination and institutions as causes of one pay gap, which many answers on discrimination never compare'), 'AQA 2018 P1 Q05–Q08 (shape)', 'Two leagues, two pay packets', [f1, f2],
        ('The money in the game', [
            "Premier League clubs earned £6.8 billion in 2024–25. Half of it came from television companies, which pay for the right to show the matches in almost every country in the world. The clubs spent £4.4 billion of this, 65p in every pound, on wages. A star forward can earn more in a week than a nurse does in several years, and people often ask how this can be fair.",
            "Club owners have a simple answer. A player who scores 25 goals helps to win a place in European competitions, sells shirts in Lagos and Seoul and persuades sponsors to pay more. Very few people alive can do it. If one club does not pay the wage, another will. 'He is the cheapest thing we ever bought,' said one director of a player on £300 000 a week.",
            "The Women's Super League is far smaller, but it is growing fast. The final of the European Championship in 2025, which England won, was watched by millions in the UK. The first transfer of a woman for £1 million took place in the same summer. Sponsors who cannot afford the men's game have found that the women's game reaches young families. Clubs have moved some matches to their main stadiums, and wages have gone up as the best teams compete for the same few players."]),
        ('What is a player worth?', [
            "Some think that the market explains it all. Firms pay workers according to what they add to revenue, they say, and women's football brings in much less. When crowds and television deals grow, pay will follow. Many clubs still make a loss on their women's team and pay for it with money from the men's side. By that measure the players are paid more than the market would give them.",
            "Others tell a longer story. In 1920 a women's match in Liverpool drew a crowd of more than 50,000. A year later the Football Association banned women from the grounds of its clubs, and the ban lasted for half a century. The men's game used those years to build its fame, its stadiums and its links with television. 'You cannot lock a business in the cupboard for fifty years and then complain that it is small,' said a former England player.",
            "The answer matters, because it points to different policies. If low revenue is the cause, clubs need better marketing and a good time slot on television. If the cause is unfair treatment, rules may be needed. In the United States the national teams of men and women agreed in 2022 to share prize money equally. Several countries now pay both teams the same match fee. Most players, though, earn their living from a club and not from their country, and no law tells a club that its two teams must be paid alike."]),
        "Using the data in Extract A, calculate how many times larger the total revenue of Premier League clubs was than the total revenue of clubs in the Women's Super League in 2024–25. Give your answer to one decimal place.",
        calc2('75.6 times', '3.4 + 2.4 + 1.0 = £6.8 billion, which is £6 800 million; 6 800 ÷ 90 = 75.6', 'the right total (£6.8 billion) with a slip in the units or the division, such as 0.1 or 7.6'),
        "Explain how the data in Extract A show that the wages of players in the Women's Super League are likely to be rising.",
        ['The demand for labour is a derived demand: it depends on the demand for the product, here football matches',
         'Figure 2: revenue rose every year, from £32 million in 2021–22 to £90 million in 2024–25, almost three times as much',
         'More revenue from each match raises the marginal revenue product of a player, so clubs are willing to pay more',
         'Growth was fast in each of the three years: 50%, 35% and 38%',
         'Figure 1 shows how large the income from television and sponsors can become, so clubs may pay now in the hope of future growth',
         'Good answers note that the figures show revenue and not wages, and that clubs might use the money for other things'],
        ('B', 'wages have gone up as the best teams compete for the same few players', "With the help of a diagram, explain how the growth of women's football may affect the wages of its best players."),
        ['Diagram: MRP (demand for labour) shifts right from D1 to D2 against a steep supply curve: a large rise in the wage from W1 to W2 and a small rise in employment',
         'MRP is marginal physical product times marginal revenue: the players are as good as before, but each win is now worth more',
         'Causes: [[B:watched by millions]], sponsors ([[B:reaches young families]]) and larger stadiums',
         'Supply of players with this talent is very inelastic ([[B:Very few people alive can do it]]), so nearly all of the effect is on the wage and not on numbers',
         'Competition between clubs bids the wage up to the new MRP; with one buyer it could stay below it',
         'In the long run more girls play and train, so supply becomes more elastic and the rise may slow',
         'Ordinary players gain less, because clubs can replace them more easily',
         'Good answers explain why the curve shifts and use elasticity of supply to explain the size of the rise'],
        ('C', 'Firms pay workers according to what they add to revenue', 'Using the data in the extracts and your knowledge of economics, evaluate the view that differences in wages are mainly the result of differences in the marginal revenue product of workers.'),
        ['Definitions: wage differential, marginal revenue product, derived demand, wage discrimination',
         "Context: Premier League clubs earned £6.8 billion against £90 million in the Women's Super League, and spent £4.4 billion on wages (Extract A, [[B:65p in every pound, on wages]])",
         'For: in a competitive labour market firms hire until the wage equals MRP; a star adds a great deal to revenue ([[B:sells shirts in Lagos and Seoul]])',
         'Differences in the demand for the product explain differences between jobs that need the same effort; this fits the growth of pay in the women\'s game',
         'Supply matters as well: scarce talent, long training, unpleasant or dangerous work; a high MRP with elastic supply does not give a high wage (nurses compared with stars)',
         'Many teachers and nurses have an MRP that cannot be measured, because the service is not sold',
         'Against: discrimination, past or present, lowers demand for some groups; the ban held down revenue itself ([[C:lasted for half a century]]), so a low MRP can be the result of unfair treatment',
         'Bargaining power: monopsony pays below MRP and trade unions raise the wage; agents and transfer rules do the same in football',
         'Institutions and custom: minimum wages, national pay scales, equal match fees ([[C:pay both teams the same match fee]])',
         'Some pay is above MRP: clubs cover losses ([[C:still make a loss on their women\'s team]]) or owners want prestige and not profit',
         'Immobility and poor information keep differences alive that a perfect market would remove',
         'Evaluation: MRP explains a lot where output is sold and easy to measure, but less in public services or where one buyer is strong; MRP is itself shaped by history, so it describes a gap without showing that it is fair',
         'Examples: tennis, where the four main tournaments pay men and women equal prize money; the equal pay claims of shop workers against Next and Asda; UK doctors and train drivers, whose pay is set by national bargaining',
         'An overall assessment of whether differences in MRP are the main cause of differences in wages'],
        "Checked 26 Dec 2026: revenue and wages from Deloitte's Annual Review of Football Finance (2024 and 2026 editions and Women's Super League pages), rounded. The crowd of 1920, the ban of 1921 to 1971, the US agreement of 2022 and the transfer of 2025 are general knowledge. Quotations and the £300 000 wage are illustrative.")

def tipping(B):
    T = Topic(B, 'Market failure', 'cmf')
    s = 'Source: Defra'
    f1 = chart('Fly-tipping incidents dealt with by councils in England, 2019–20 to 2024–25 (millions)', ['19–20', '20–21', '21–22', '22–23', '23–24', '24–25'], [('Incidents', [F(x, 100) for x in (98, 113, 109, 108, 115, 126)])], 'millions', ymin=0, fmt_=lambda v: '%.2f' % v, show=[(0, i) for i in range(6)], source=s, half=True)
    f2 = chart('Fixed penalty notices issued for fly-tipping in England, 2021–22 to 2024–25 (thousands)', ['21–22', '22–23', '23–24', '24–25'], [('Notices', [F(x) for x in (91, 73, 63, 69)])], 'thousands', kind='bar', ymin=0, fmt_=whole, show=[(0, i) for i in range(4)], fig=2, source=s, half=True)
    T.context('Externalities', (1880, '01 two rates and then a percentage change; 03 a negative consumption externality, less often drawn than the production one; 04 rules and fines against prices, with the side effect of a tax built into the case'), 'AQA 2023 P1 Q01–Q04 (shape)', 'Somebody else\'s rubbish', [f1, f2],
        ('A sofa in the lane', [
            "Every day in England thousands of sofas, fridges, tyres and bags of rubbish are left where they should not be. Councils dealt with 1.26 million cases of fly-tipping in 2024–25, the highest number for years. More than six in ten involved household waste. Roads and pavements were the most common places, followed by footpaths. The worst cases, which need a lorry to clear them, cost councils £19 million in one year. That money cannot be spent on libraries or on mending roads.",
            "The person who dumps a sofa saves a trip and perhaps a fee. The cost falls on others. Rats and broken glass make parks and lanes unsafe, streams are polluted and shops in dirty streets lose customers. On private land the owner has to pay. Two in three farmers are thought to have been affected, and many of these cases never appear in the figures.",
            "Not everyone who causes the problem knows it. A family may pay a man with a van £60 to take away an old bed and never ask where it is going. He has no licence, and the bed ends up in a wood. 'People think the job is done when the van drives off,' said one council officer. By law households must check that the person who takes their waste is allowed to do so, but few have heard of the rule."]),
        ('Fines, fees or free tips?', [
            "Honest firms pay to get rid of waste. The charge includes a tax on each tonne that is buried in the ground, which has risen many times since 1996. It has worked in one way: far less waste is buried than before. But it has also made it more profitable to dump waste. Some councils now charge for collecting large items, and others have closed recycling centres or made people book a visit.",
            "Few of those who dump waste are caught. When a case does reach court, the average fine is about £540, which may be less than the cost of getting rid of a few loads legally. Councils say that they do not have enough staff to collect evidence. The government wants tougher action. Under a new law, courts will be able to put penalty points on the driving licences of offenders, and councils are being urged to seize and crush their vans.",
            "Some economists would rather change the price. If it cost nothing to hand in an old fridge, they argue, nobody would leave one in a lane. Makers of furniture and electrical goods could be made to pay for collection, so that the cost was included in the price from the start. 'You will never have an officer behind every hedge,' said one. Others reply that free collection means that careful households pay for wasteful ones, and that gangs who dump waste by the lorry load will not be stopped by a free tip."]),
        'Using the data in Extract A, calculate the percentage change between 2021–22 and 2024–25 in the number of fixed penalty notices issued per 1 000 incidents of fly-tipping. Give your answer to one decimal place.',
        calc2('−34.4%', '2021–22: 91 000 ÷ 1 090 = 83.5 per 1 000; 2024–25: 69 000 ÷ 1 260 = 54.8 per 1 000; (54.8 − 83.5) ÷ 83.5 = −34.4%', 'both rates right with a slip in the percentage, or the size right without showing that it is a fall; −24.2% (the change in notices alone) scores 0'),
        'Explain how the data in Extract A show that weak enforcement may have led to more fly-tipping.',
        ['People weigh the gain from dumping waste against the expected cost, which depends on the chance of being caught',
         'Figure 2: penalty notices fell from 91 000 in 2021–22 to 63 000 in 2023–24',
         'Figure 1: incidents rose from 1.08 million in 2022–23 to 1.26 million in 2024–25, by about 17%',
         'So fewer penalties came before and with more dumping, which fits the claim',
         'It does not prove it: incidents were already high in 2020–21, and they rose again in 2024–25 although notices went up from 63 000 to 69 000',
         'Good answers suggest another cause, such as higher charges or better reporting'],
        ('B', 'The cost falls on others', 'With the help of a diagram, explain why there may be too much waste in a free market.'),
        ['Diagram: negative consumption externality: MSB below MPB, with MPC = MSC; the free market is at Q1 where MPB = MPC, the social optimum Q* is lower, and the welfare loss is shaded. A production externality diagram is also credited if it is explained',
         'Those who buy and throw things away think only of their private benefits and costs',
         'External costs: [[B:Rats and broken glass]], polluted streams, lost trade and the cost to councils and farmers',
         'So social benefit is below private benefit, and between Q* and Q1 each unit adds more to social cost than to social benefit',
         'The price of goods does not include the cost of getting rid of them, so too many are bought and thrown away',
         'Information failure adds to it ([[B:never ask where it is going]])',
         'Good answers use the diagram to show the loss of welfare and tie it to this case'],
        ('C', 'You will never have an officer behind every hedge', 'Using the data in the extracts and your knowledge of economics, assess the view that tougher laws and penalties are the best way for a government to deal with waste.'),
        ['Definitions: regulation, negative externality, market failure, government failure',
         'Context: incidents are up from 0.98 million to 1.26 million in five years while penalty notices are down from 91 000 to 69 000 in three (Extract A)',
         'For: raises the expected cost of dumping, which is now small ([[C:the average fine is about £540]])',
         'A clear rule is suited to acts that are always harmful, where the best quantity is close to zero',
         'Penalties make the polluter pay; those who follow the law are not charged more',
         'Against: enforcement is costly and the chance of being caught is low ([[C:do not have enough staff]]); a high penalty that is never used changes little',
         'Rules on dumping do not reduce the amount of waste that is produced',
         'Taxes: internalise the external cost and led to less burial ([[C:far less waste is buried]]), but had an unintended effect ([[C:more profitable to dump waste]]): government failure',
         'Free collection, a subsidy: removes the reason to dump, but costs money and weakens the incentive to waste less ([[C:careful households pay for wasteful ones]])',
         'Making producers pay: includes the cost in the price and encourages goods that last, but raises prices for consumers',
         'Information: many households do not know the rule ([[B:few have heard of the rule]]); cheap, but gangs know what they are doing',
         'Evaluation: different offenders need different policies: easy disposal and information for households, real penalties for gangs; tax on burial works only if the law is enforced',
         "Examples: the UK's landfill tax since 1996; deposit schemes for bottles in Norway, where most are returned; South Korea, which charges households for the bags in which they throw away rubbish",
         'An overall assessment of whether tougher laws and penalties are the best way to deal with waste'],
        'Checked 26 Dec 2026: incidents, penalty notices, fines and clearance costs from Defra, 2021–22 to 2024–25, and earlier years from Defra releases; farmers from the NFU; penalty points from gov.uk, April 2026. Quotations are illustrative.')

def alcohol(B):
    T = Topic(B, 'Government intervention', 'cgi')
    f1 = chart('Average price of a unit of alcohol in shops, 2023 and 2024 (pence)', ['2023', '2024'], [('Scotland', [F(68), F(72)]), ('England and Wales', [F(65), F(67)])], 'pence per unit', kind='bar', ymin=0, fmt_=whole, show=[(0, 0), (0, 1), (1, 0), (1, 1)], source='Source: Public Health Scotland', half=True)
    f2 = chart('Deaths caused only by alcohol in Scotland, 2021 to 2025', list(range(2021, 2026)), [('Deaths', [F(x) for x in (1245, 1276, 1277, 1185, 1152)])], 'deaths', ymin=1000, fmt_=whole, show=[(0, i) for i in range(5)], fig=2, source='Source: National Records of Scotland', half=True)
    T.context('Price controls', (1890, '01 two percentage gaps and the change in percentage points; 03 a minimum price above equilibrium with the effect on sellers; 04 government failure with evidence on both sides, wider than the minimum price itself'), 'AQA 2019 P1 Q09–Q10 (context shape)', 'Scotland\'s minimum price', [f1, f2],
        ('Fifty pence, then sixty-five', [
            "In May 2018 Scotland became the first country to set a national minimum price for alcohol according to its strength. Nobody could sell a unit for less than 50p. The very cheap drinks changed most. A large bottle of strong cider that had cost less than £4 went up to more than £11. A good wine, a pint in a pub or a bottle of malt whisky cost the same as before, because their price was already far above the limit.",
            "Unlike a tax, the policy brings the government no money. When the price of a cheap bottle goes up, the shop that sells it keeps the difference, or shares it with the maker. The policy was planned for years and was held up by a long court case brought by the whisky industry. Rising prices then slowly made the limit less important. By 2024 a unit at 50p was worth much less than in 2018, so the parliament raised the minimum to 65p in September of that year.",
            "Public health experts judged that sales were about 3% lower than they would have been without the policy, and that deaths caused by alcohol were about 13% lower. The largest gains were among men and in the poorest areas. Sales have gone on falling. In 2025 they were 10.7 litres of pure alcohol for each adult who drinks, compared with 12.7 litres in 2017. Three quarters of it was bought in shops and not in pubs."]),
        ('Does it reach those who need help?', [
            "Critics point out that the number of deaths went up in the years after 2019. Supporters answer that the pandemic changed how people drank, that deaths rose in England as well, and that without the policy there would have been more. It is a comparison with something that nobody can see. Deaths have fallen in the last two years, but it is too early to say why.",
            "The policy was never likely to cure people who depend on alcohol. Studies found little sign that they drank less. Some spent less on food and heating to pay for the same amount of drink. Better treatment might have done more for them, but the number of people being treated had fallen. A person on a high income who drinks good wine every night, on the other hand, pays nothing extra at all.",
            "Shoppers can also avoid the rule. England has no minimum price, and those who live near the border can fill the car in Carlisle or Berwick. So far there is little evidence that many do so, but the gap in price has grown. 'Each time ministers interfere, they create a new problem for someone else to solve,' said the owner of a small shop. A doctor in Glasgow saw it differently. 'There are people walking about today who would be dead without this law. I would not call that a failure.'"]),
        'Using the data in Extract A (Figure 1), calculate by how many percentage points the gap between the price in Scotland and the price in England and Wales increased from 2023 to 2024. Measure each gap as a percentage of the price in England and Wales, and give your answer to one decimal place.',
        calc2('2.8 percentage points', '2023: (68 − 65) ÷ 65 = 4.6%; 2024: (72 − 67) ÷ 67 = 7.5%; 7.46 − 4.62 = 2.8 percentage points (2.9 from the rounded values is accepted)', 'both percentages right with no subtraction, or one slip; 2 pence scores 0'),
        'Explain how the data in Extract A show that a higher minimum price may have helped to reduce deaths caused by alcohol.',
        ['A minimum price above the market price raises the price of cheap alcohol, so less is demanded',
         'Figure 1: the average price in Scotland rose by 4p, or 5.9%, in 2024, against 2p, or 3.1%, in England and Wales',
         'Figure 2: deaths fell from 1 277 in 2023 to 1 152 in 2025, by almost 10%, after rising from 2021',
         'The fall came as the price rose, which fits the claim',
         'But the minimum went up only in September 2024, so most of the fall in 2024 cannot be due to it',
         'Good answers say what else is needed, such as deaths in England or the amount that people drank'],
        ('B', 'the shop that sells it keeps the difference', 'With the help of a diagram, explain how a minimum price may affect the revenue of firms that sell cheap alcohol.'),
        ['Diagram: demand and supply with a minimum price above equilibrium: price rises from P1 to Pmin and the quantity sold falls from Q1 to Q2; the areas of revenue before and after are compared',
         'The minimum price must be above the free-market price to have an effect; expensive drinks are not affected ([[B:already far above the limit]])',
         'Buyers purchase less at the higher price: a contraction of demand to Q2',
         'If demand is price inelastic, total revenue rises, because the higher price outweighs the smaller quantity',
         'The extra goes to sellers and not to the government ([[B:brings the government no money]]), unlike a tax',
         'For one cheap brand demand may be elastic, because its price is now close to that of better drinks, so its maker may lose sales',
         'There is excess supply at the minimum price, so makers cannot sell all that they would like to',
         'Good answers compare the two areas of revenue and use elasticity to say which is larger'],
        ('C', 'Each time ministers interfere, they create a new problem', 'Using the data in the extracts and your knowledge of economics, evaluate the view that government intervention in the market for alcohol leads to government failure.'),
        ['Definitions: market failure, demerit good, minimum price, government failure (intervention that leads to a net loss of welfare)',
         'Context: deaths rose to 1 277 in 2023 and then fell to 1 152 in 2025, while the price gap with England widened (Extract A)',
         'Why intervene: external costs for health care, police and families; information failure and addiction',
         'For the view: unintended effects on dependent drinkers ([[C:spent less on food and heating]])',
         'Regressive: the poor pay more and the rich with the same habit do not ([[C:pays nothing extra at all]])',
         'The gain goes to shops, where a tax would have paid for treatment ([[C:the number of people being treated had fallen]])',
         'Avoidance across the border ([[C:fill the car in Carlisle or Berwick]]), though the evidence is weak; delay and cost ([[B:held up by a long court case]])',
         'The right level is hard to know and is worn away by inflation ([[B:Rising prices then slowly made the limit less important]])',
         'Against the view: sales and deaths were lower than without the policy ([[B:deaths caused by alcohol were about 13% lower]]), and most of all in the poorest areas',
         'Problems are not the same as failure: the question is whether benefits are greater than costs, compared with no action',
         'Other forms of intervention: duty by strength, limits on opening hours and advertising, information, treatment',
         'Evaluation: evidence on what would have happened is uncertain ([[C:a comparison with something that nobody can see]]); a policy can have side effects and still raise welfare',
         'Examples: Prohibition in the USA from 1920 to 1933, which led to illegal bars and organised crime; Wales, which has had a minimum price since 2020; Finland, where a large cut in alcohol tax in 2004 was followed by more deaths',
         'An overall assessment of whether intervention in the market for alcohol leads to government failure'],
        'Checked 26 Dec 2026: prices per unit and sales from Public Health Scotland, reported by Alcohol Focus Scotland; deaths from National Records of Scotland; the estimates of 3% and 13.4% from the evaluation of the policy (gov.scot). Shops\' extra revenue follows from the design of the policy. Quotations are illustrative.')
