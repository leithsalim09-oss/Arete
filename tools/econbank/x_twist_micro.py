"""Twists on familiar questions, micro topics of the February mock (25 Dec 2026, after the ninth review).

Each one starts from something AQA often asks and changes one thing, so that the usual routine alone is not enough. Nothing
goes beyond the 7136 specification (docs/econ-spec.md): no equi-marginal rule, no Gini calculation, no capital ratios.
Every number is an example unless `real` or the explanation names a source."""
from topic import *

PC1 = lambda v: fmt(v, 1, True) + '%'
PC2 = lambda v: fmt(v, 2, True) + '%'
P0 = lambda v: money(v, 0)
P2 = lambda v: money(v, 2)
TH = lambda v: num(v)

def register(B):
    demand_supply(Topic(B, 'Price determination in a competitive market', 'twp'))
    elasticity(Topic(B, 'Elasticity', 'twe'))
    labour(Topic(B, 'The labour market', 'twl'))
    failure(Topic(B, 'Market failure', 'twf'))
    government(Topic(B, 'Government intervention', 'twg'))

def demand_supply(T):
    T.num('Related markets', (1840, 'joint supply with a sum: the other product has to make up the lost revenue'), 'Spec 4.1.3.6 (joint supply, twist)',
          'A farmer sells each sheep for its meat and its wool. Each one gives 20 kg of meat and 4 kg of wool, and costs £112 to raise. The price of meat falls from £5.00 to £4.50 a kilogram.\n\nWhat price of wool, per kilogram, would now just cover the cost of a sheep?',
          '5.5', ['3', '3.5', '10', '22', '28'], P2,
          'Meat now brings in 20 × 4.50 = £90, so the wool has to bring in 112 − 90 = £22. There are 4 kg of it: 22 ÷ 4 = £5.50. Before the fall £3.00 was enough. In joint supply the price of one product affects how much of the other is worth producing, so cheaper meat can lead to dearer wool.')
    T.num('Market equilibrium', (1750, 'equilibrium from two disequilibrium points: excess demand and supply change along a straight line'), 'Spec 4.1.3.5 (linear curves, twist)',
          'The demand and supply curves for a product are straight lines. At a price of £5 there is excess demand of 60 units a week. At a price of £8 there is excess supply of 30 units a week.\n\nWhat is the equilibrium price?',
          '7', ['6', '6.5', '7.5', '9', '5.5'], P2,
          'Between £5 and £8 the gap between demand and supply changes by 60 + 30 = 90 units, which is 30 for each £1. From £5 an excess demand of 60 needs a rise of 60 ÷ 30 = £2, so the equilibrium price is £7. The point halfway between the two prices would be right only if the two gaps were the same size.')
    T.num('Demand', (1730, 'read a straight line between two points, then a shift that is proportional'), 'Spec 4.1.3.1 (table shape, twist)',
          'The demand for a bus journey is a straight line: 50 passengers an hour at a fare of £6 and 30 at a fare of £10. Then the population of the area rises by 20%, and the new residents have the same tastes and incomes as the old ones.\n\nHow many passengers an hour will there be at a fare of £8?',
          48, [40, 44, 50, 60, 36], TH,
          'At £8, halfway between the two fares, there were 40 passengers. With 20% more people of the same kind, 20% more is demanded at every price: 40 × 1.2 = 48. So the curve does not shift by the same number of passengers at each price: the shift is larger where more was bought.')
    T.num('Supply', (1790, 'a higher cost per unit shifts supply vertically; the quantity then has to be worked out'), 'Spec 4.1.3.3 (algebra, twist)',
          'The supply of a product is Q = 10P − 40, where P is the price in pounds and Q is thousands of units a week. The cost of producing each unit then rises by £3.\n\nHow many units a week will be supplied at a price of £12?',
          50000, [80000, 77000, 110000, 90000, 40000], TH,
          'Firms need £3 more for each unit, so the supply curve shifts up by £3. At a price of £12 they are left with what £9 brought them before: Q = 10 × 9 − 40 = 50, that is 50 000 units. Taking 3 from Q would treat the cost as if it were a number of units.')
    T.mc('Related markets', (1720, 'a chain through three markets: composite demand, a cost of production and a substitute'), 'Spec 4.1.3.6 (chain, twist)',
         'Maize is used to make fuel and to feed cattle. A government orders oil companies to put more maize fuel into petrol. What is the most likely effect on the markets for beef and for lamb from sheep that eat only grass?',
         'The supply of beef falls and the demand for lamb rises', ['The supply of beef falls and the demand for lamb falls', 'The demand for beef falls and the supply of lamb rises', 'The supply of beef rises and the demand for lamb falls', 'The demand for beef rises and the supply of lamb falls'],
         'Maize is in composite demand. More of it goes into fuel, so its price rises and cattle cost more to feed. The supply of beef falls and its price rises. Lamb is a substitute, so its demand rises although nothing has changed on the sheep farm.')
    T.mc('Demand', (1760, 'the same price twice with different quantities: tells a movement from a shift'), 'Spec 4.1.3.1 (movement or shift, twist)',
         'A cafe sells 100 cakes a week at £4. It cuts the price to £3 and sells 130. It then puts the price back to £4 and sells 115. All of these points are on its demand curves.\n\nWhat must have happened?',
         'Demand has increased between the first week and the last', ['Demand is price inelastic at a price of £4', 'The supply of cakes has increased', 'There was only a movement along one demand curve', 'Demand has decreased between the first week and the last'],
         'One demand curve gives one quantity at each price. At £4 the cafe sold 100 at first and 115 later, so the curve must have shifted to the right. Some new customers may have tried the cakes when they were cheap and come back. A change in price alone would have taken sales back to 100.')
    T.mc('Demand', (1660, 'expected prices as a cause of a shift; the change comes before the tax does'), 'Spec 4.1.3.1 (expectations)',
         'A government announces that a new tax on large cars will start in three months. What is the most likely effect on the market for large cars during these three months?',
         'Demand rises, so the price rises', ['Demand falls, so the price falls', 'Nothing changes until the tax starts', 'Supply falls, because of the tax', 'Supply rises, so the price falls'],
         'People who had planned to buy a large car next year now buy it early, in order to avoid the tax. Demand shifts to the right before the tax exists. After it starts, demand is likely to be weak for a time, as many buyers have already bought.')
    T.num('Market equilibrium', (1920, 'two groups of buyers with different cut-off prices: the total demand has a kink that must be noticed'), 'Spec 4.1.3.5 (algebra, twist)',
          'Restaurants demand Q = 60 − P crates of crab a day. Households demand Q = 20 − P, where P is the price in pounds. Each group buys nothing if its answer would be below zero. The boats supply Q = P + 10 crates.\n\nWhat is the equilibrium price?',
          25, ['23.33', '20', '30', '35', '17.5'], P2,
          'At any price above £20 households buy nothing. With restaurants alone, 60 − P = P + 10 gives P = £25, which is above £20, so it fits. Adding both groups first gives 80 − 2P = P + 10 and a price of more than £20, at which households would be demanding a negative quantity. So always check that the answer makes sense for each group.')

def elasticity(T):
    PED, YED, XED, TR, USE, PES = 'Price elasticity of demand', 'Income elasticity of demand', 'Cross elasticity of demand', 'PED and total revenue', 'Elasticity in use', 'Price elasticity of supply'
    T.num(USE, (1800, 'three elasticities used together, each with its own sign'), 'Spec 4.1.3.2 (three elasticities, twist)',
          'For a brand of pizza the price elasticity of demand is −0.7, the income elasticity is +1.2 and the cross elasticity with a rival brand is +0.5. In one year its price rises by 10%, incomes rise by 5% and the rival raises its price by 4%.\n\nBy approximately how much does the quantity demanded change, if the three effects are added?',
          1, [-15, -1, 3, 15, 11], lambda v: fmt(v, 0, True) + '%',
          'Its own price: −0.7 × 10 = −7%. Income: 1.2 × 5 = +6%. The rival: 0.5 × 4 = +2%. Together: −7 + 6 + 2 = +1%. Sales rise a little although the price went up by 10%, so sales figures alone would give a false idea of the price elasticity of demand.')
    T.num(USE, (1810, 'works back from a target: the price change that offsets a fall in incomes'), 'Spec 4.1.3.2 (two elasticities, twist)',
          'In a recession incomes fall by 4%. A hotel has an income elasticity of demand of +1.5 and a price elasticity of demand of −2. Its manager wants to sell the same number of rooms as before.\n\nBy approximately how much must the manager change the price?',
          -3, [-12, -6, -4, 3, -8], lambda v: fmt(v, 0, True) + '%',
          'Lower incomes reduce demand by 1.5 × 4 = 6%. The price has to win back 6%: with an elasticity of −2 a cut of 6 ÷ 2 = 3% is enough. The hotel then sells as many rooms as before but earns less, because each room is cheaper.')
    T.num(TR, (1820, 'best price from the two ends of a straight demand curve'), 'AQA 2023 P3 MCQ 14 (twist)',
          'The demand curve for a museum is a straight line. Nobody would come at an entry price of £50, and 500 people a day would come if entry were free. The cost of an extra visitor is zero.\n\nWhat is the highest total revenue that the museum can earn in a day?',
          6250, [12500, 25000, 6000, 5250, 3125], P0,
          'Revenue on a straight demand curve is highest at its midpoint, where the price elasticity of demand is −1. That is a price of £25 with 250 visitors: 25 × 250 = £6 250. Above £25 demand is elastic and below it inelastic, so any move from the midpoint loses revenue.')
    T.num(PED, (1860, 'a weighted average of two groups of buyers'), 'Spec 4.1.3.2 (two groups, twist)',
          'Of a train company\'s passengers 60% are commuters, whose price elasticity of demand is −0.2. The other 40% travel for leisure, and their price elasticity of demand is −1.5. All fares rise by 10%.\n\nWhat is the percentage change in the total number of passengers?',
          '-7.2', ['-8.5', '-17', '-13', '-1.7', '-9.8'], PC1,
          'Commuters: −0.2 × 10 = −2%, and they are 60% of the total: −1.2. Leisure passengers: −1.5 × 10 = −15% of 40%: −6.0. Together: −7.2%. The two groups are not the same size, so a simple average of the two elasticities would be wrong. The company would do better to raise only the fares of commuters.')
    T.num(USE, (1930, 'three steps: the tax is only part of the price, then a quantity effect, then revenue'), 'Spec 4.1.8.9 (indirect tax, twist)',
          'A specific tax of £5 is part of the £10 price of a product. The government raises the tax by 10%, and the whole rise is passed on to consumers. The price elasticity of demand is −0.4.\n\nBy how much does the government\'s revenue from the tax change?',
          '7.8', ['5.6', '4.5', '10', '2.9', '12.2'], PC1,
          'The tax rises to £5.50 and the price to £10.50, a rise of only 5%. The quantity falls by 0.4 × 5 = 2%. Revenue is 1.10 × 0.98 = 1.078 of its old level: +7.8%. The usual mistake is to let the price rise by 10%, although the tax is only half of the price.')
    T.mc(PED, (1670, 'one firm against the whole market: the number of substitutes'), 'Spec 4.1.3.2 (firm and market, twist)',
         'If one petrol station in a town raises its price by 5%, it loses 40% of its sales. If all the stations raise their prices by 5%, each loses 1%. What explains the difference?',
         'Other stations are close substitutes, but petrol itself has few', ['Petrol is an inferior good', 'Petrol is a smaller share of income when all prices rise', 'Supply is more elastic for one station than for the market', 'The market demand curve slopes upwards'],
         'A driver can easily go to the next station, so demand for the petrol of one station is very price elastic: −8. There is hardly any substitute for petrol as such in the short run, so market demand is very inelastic: −0.2. Always ask whose demand an elasticity describes: that of a firm or that of a market.')
    T.num(YED, (1920, 'has to turn a share of income into spending before the elasticity can be found'), 'Spec 4.1.3.2 (YED from shares, twist)',
          'Average income in a country rises by 10%, and prices do not change. The share of income that is spent on food falls from 20% to 19%.\n\nWhat is the income elasticity of demand for food?',
          '0.45', ['-0.5', '-0.1', '0.95', '1.05', '0.55'], lambda v: fmt(v, 2, True),
          'Let income be £100 at first, with £20 spent on food. Afterwards income is £110 and food takes 19% of it: £20.90. Spending, and so quantity, has risen by 0.90 ÷ 20 = 4.5%, and 4.5 ÷ 10 = +0.45. A falling share does not make food an inferior good. It is a necessity: people buy more, but by a smaller percentage than their incomes grow.')
    T.num(PES, (1780, 'a straight supply curve used to forecast; then an elasticity from the original point'), 'AQA 2025 P3 MCQ 13 (PES, twist)',
          'The supply curve of a product is a straight line. When the price rises from £20 to £24, the quantity supplied rises from 500 to 560 units a day.\n\nWhat price would be needed for 650 units a day?',
          30, [26, 32, 36, 28, 40], P0,
          'Each extra 60 units needs a price that is £4 higher, or £1 for 15 units. From 500 to 650 is 150 units: 150 ÷ 15 = £10, so the price must be £30. Price elasticity of supply at the start is 12% ÷ 20% = +0.6, inelastic, which is why the price has to rise by 50% to bring 30% more.')

def labour(T):
    DE, SU, WA, MO, MW, WD = 'Demand for labour', 'Supply of labour', 'Wages in a competitive market', 'Monopsony and trade unions', 'The national minimum wage', 'Wage discrimination'
    T.num(DE, (1920, 'MRP when the firm must cut its price to sell more: MP × price no longer works'), 'Spec 4.1.6.1 (MRP, twist)',
          'A small firm has to lower its price to sell more. The table shows its output and the price at which it can sell all of it.\n\n' + tab(['Workers', '1', '2', '3', '4', '5'], ['Output a day', 10, 18, 24, 28, 30], ['Price (£)', 20, 19, 18, 17, 16])
          + '\n\nThe wage is £60 a day. How many workers should it employ to maximise its profit?',
          3, [2, 4, 5, 1], TH,
          'Total revenue is £200, £342, £432, £476 and £480, so the extra revenue from each worker is £200, £142, £90, £44 and £4. The third adds more than £60 and the fourth adds less. If the price had stayed at £20, the fourth worker would have added 4 × 20 = £80. But to sell the extra units the firm has to cut the price of all of them.')
    T.num(DE, (1930, 'derived demand made exact: share of labour in cost, then the elasticity of the product'), 'Spec 4.1.6.1 (elasticity, twist)',
          'Wages are 40% of the total cost of a hotel group. They rise by 10%, and the group raises its prices by enough to cover the cost. The price elasticity of demand for its rooms is −1.5. The number of workers needed for each room does not change.\n\nBy approximately how much does employment change?',
          -6, [-15, -4, -10, -9, -2], lambda v: fmt(v, 0, True) + '%',
          'Wages are 40% of cost, so costs and prices rise by 0.4 × 10 = 4%. The number of rooms sold falls by 1.5 × 4 = 6%, and employment with it. The demand for labour is a derived demand. It is more wage elastic when wages are a large part of cost and when the demand for the product is price elastic.')
    T.num(WA, (1910, 'two markets linked by free movement of workers: one wage must clear both'), 'Spec 4.1.6.3 (algebra, twist)',
          'In a city 60 thousand workers can work either in shops or in warehouses, and they simply go where the wage is higher. Demand for labour is L = 50 − W in shops and L = 70 − W in warehouses, where W is the hourly wage (£) and L is thousands of workers.\n\nHow many work in shops in equilibrium?',
          20000, [30000, 25000, 40000, 35000, 10000], TH,
          'Workers move until the wage is the same in both. Total demand is 120 − 2W, and it must equal 60: W = £30. Shops then employ 50 − 30 = 20 thousand and warehouses 40 thousand. If the 60 thousand were shared equally, shops would pay £20 and warehouses £40, so workers would move to the warehouses.')
    T.num(SU, (1790, 'compares two jobs by what is left for all the time given up, travel included'), 'Spec 4.1.6.2 (net advantages, twist)',
          'Ana can work 35 hours a week near her home for £15.00 an hour. A second job offers £17.50 an hour for the same hours, but the journey takes 10 hours a week and costs £40.\n\nCounting the journey as working time, how much does the second job bring in for each hour?',
          '12.72', ['13.61', '16.36', '12.17', '17.50', '14.72'], P2,
          'The second job pays 35 × 17.50 = £612.50, less £40 for travel: £572.50. That is spread over 35 + 10 = 45 hours: £12.72 an hour, less than the £15.00 near her home. So a higher wage does not always attract workers from another area. This is one cause of geographical immobility.')
    T.mc(MW, (1840, 'the standard monopsony result pushed one step further: how high can the wage floor go'), 'Spec 4.1.6.6 (monopsony, twist)',
         'In a labour market with one large employer, a national minimum wage at the competitive level raises employment. The government then goes on raising the minimum wage well above this level. What happens to employment?',
         'It falls, and may in the end be lower than before there was any minimum', ['It goes on rising, because the employer is a monopsonist', 'It stays the same, because the minimum wage fixes the supply of labour', 'It falls at once to the level before there was any minimum, and stays there', 'It rises, because more workers want the jobs'],
         'Up to the competitive wage a minimum makes it worth hiring more, because the employer no longer has to raise the pay of everyone to attract one more. Above it the employer moves back up its demand (MRP) curve and hires fewer. So monopsony is an argument for a minimum wage of the right size and not for any minimum wage.')
    T.mc(DE, (1680, 'technology that widens a market raises marginal revenue product'), 'Spec 4.1.6.3 (superstars, twist)',
         'A hundred years ago a star singer could be heard only by the people in one hall. Today millions pay to stream the same song. How does marginal productivity theory explain why star singers now earn far more?',
         'The same work now brings in much more revenue', ['Singers now need longer training', 'Star singers now work many more hours', 'The supply of singers has fallen', 'Singers have a stronger trade union'],
         'Demand for labour depends on marginal revenue product: what an extra worker adds to output, multiplied by what that output sells for. One song now has millions of buyers, so its marginal revenue product is far higher. The supply of singers with this talent is very inelastic, so most of the gain goes into their pay.')
    T.mc(WA, (1690, 'why paying more than the market wage can lower cost per unit'), 'Spec 4.1.6.3 (wages above market)',
         'Every shop in a town can find staff at £13 an hour. One shop chooses to pay £15. Which is the best reason why this may raise its profit?',
         'Staff stay longer and work better, so the labour cost of each sale falls', ['It has to employ fewer people by law', 'The demand curve for its labour shifts to the left', 'The minimum wage no longer applies to the shop', 'The supply of labour to other shops rises'],
         'Pay per hour is not the same as cost per sale. If better paid staff stay, the shop saves on hiring and training, and it can choose the best applicants. If output per hour rises by more than the 15% in pay, unit labour costs fall. This is one reason why real wages are often above the level at which supply equals demand.')
    T.num(MO, (1850, 'percentage changes combined: demand growth, wage response, then the wage bill'), 'Spec 4.1.6.5 (union, twist)',
          'A trade union wins a pay rise of 5%. The wage elasticity of demand for its members\' labour is −0.6. In the same year higher sales would have raised employment by 4% at the old wage.\n\nUsing the sum of the two effects on employment, what is the percentage change in the total wage bill?',
          '6.05', ['1.85', '9.20', '2.00', '12.35', '5.95'], PC2,
          'The pay rise alone cuts employment by 0.6 × 5 = 3%, while higher sales add 4%, so employment rises by 1%. The wage bill is 1.05 × 1.01 = 1.0605 of its old level: +6.05%. No jobs seem to be lost, but there would have been more without the pay rise. A study that only compared before and after would miss this.')
    T.nine(WD, (1880, 'discrimination diagram applied to evidence from a trial; both the wage and the cost to the employer are needed'), 'Spec 4.1.6.7 (9-mark shape)', 'The same CV, another name',
           """Researchers at the University of Oxford sent applications for nearly 3,200 real jobs in Britain. The people were invented, and their skills and experience were the same. Only their names and family backgrounds differed. Applicants from ethnic minorities had to send 60% more applications than white British ones to get a positive answer. Some employers may simply have preferred people like themselves. Others may have guessed that a foreign name meant weaker English, although the letters showed that it did not. Employers who turn good applicants away have fewer people to choose from, and laws against discrimination are hard to enforce when nobody can see why a letter was not answered.""",
           'had to send 60% more applications', 'With the help of a diagram, explain how discrimination by employers may affect the wage and employment of a group of workers.',
           'labour market for the group that is discriminated against: demand D1 (true MRP) and D2 to its left (demand with discrimination); the wage falls from W1 to W2 and employment from Q1 to Q2',
           ['Wage discrimination and discrimination in hiring: workers who are equally productive are treated differently',
            'The demand for labour depends on marginal revenue product. Here the applicants had the same skills ([[their skills and experience were the same]]), so their true MRP was the same',
            'Employers act as if it were lower, because of prejudice ([[preferred people like themselves]]) or poor information ([[a foreign name meant weaker English]])',
            'So demand for these workers is to the left of where it should be: D2 and not D1 (diagram)',
            'Lower demand means a lower wage and fewer jobs for the group; some take work below their skills, or leave the labour force',
            'In other jobs the supply of these workers rises, which lowers the wage there too',
            'The workers who are preferred may gain from less competition',
            'Employers pay as well: they choose from fewer people ([[have fewer people to choose from]]), so their costs are higher or their output is lower. This is a misallocation of resources',
            'In a very competitive market firms without prejudice should gain and win customers; in practice the effect can last, above all where information is poor or employers have monopsony power',
            'Good answers explain why demand differs although productivity does not'],
           real='Checked 25 Dec 2026: Centre for Social Investigation, Nuffield College, Oxford (2019): applications for nearly 3,200 jobs; 60% more were needed by applicants from ethnic minorities.',
           facts='Nuffield College, Oxford, 2019', own=True)

def failure(T):
    PM, PG, EX, MD, IF = 'The price mechanism', 'Public goods and common resources', 'Externalities', 'Merit and demerit goods', 'Information failure and other causes'
    T.num(EX, (1930, 'two externalities of opposite sign in one market; both curves move'), 'AQA 2023 P3 MCQ 20 (algebra, twist)',
          'For a product, marginal private benefit is 90 − Q and marginal private cost is 10 + Q, where Q is thousands of units a week and values are in £. Making each unit does £12 of harm to others, and using each unit brings £8 of benefit to others.\n\nHow does the free market output compare with the socially optimal output?',
          2000, [6000, 10000, -4000, -10000, 0], lambda v: 'It is the same' if v == 0 else 'It is too %s by %s units' % ('high' if v > 0 else 'low', num(abs(v))),
          'Free market: 90 − Q = 10 + Q, so Q = 40. Marginal social benefit is 98 − Q and marginal social cost is 22 + Q, so the optimum is Q = 38. The market makes 2 000 units too many. The two effects partly cancel out, and only the difference of £4 is left to correct. A tax of £12 would cut output too far.')
    T.mc(PG, (1840, 'free riding as a choice between private and group gain, with numbers'), 'AQA Nov 2021 P3 MCQ 08 (twist)',
         'Four neighbours can each pay £12 towards a shared garden. Every £12 paid brings benefits worth £6 to each of the four. Each of them cares only about their own gain.\n\nWhat will they do, and what would be best for all four together?',
         'Nobody pays, although all would be better off if everyone paid', ['Everyone pays, and this is best for all four', 'Everyone pays, although it would be better if nobody did', 'Nobody pays, and this is best for all four', 'One pays, and the others then have a reason to pay'],
         'Paying costs a person £12 and brings that person only £6, so nobody pays, whatever the others do. But each payment brings 4 × 6 = £24 to the group for £12. If all paid, each would get £24 for £12. This is the free-rider problem: benefits that cannot be kept from others are left out of a private decision.')
    T.num(EX, (1810, 'turns a delay to many people into an external cost in money'), 'Spec 4.1.8.4 (road congestion, twist)',
          'A road is already busy with 600 cars. One more car makes the journey of each of the others 3 seconds longer. The time of each driver is worth £12 an hour.\n\nWhat is the external cost of the extra car?',
          6, ['0.01', '1', '12', '36', '0.10'], P2,
          'The delay is 600 × 3 = 1 800 seconds, or half an hour in total: 0.5 × 12 = £6. Each driver loses only 1p, so nobody complains about one car. The new driver counts only the time that they lose themselves and not the £6, so too many cars use the road. A charge of £6 at busy times would make them count it.')
    T.mc(EX, (1940, 'bargaining over property rights: compares who pays with what is done'), 'Spec 4.1.8.4 (property rights, twist)',
         'A factory that works at night earns an extra £90 000 a year, but the noise costs the people next door £60 000 a year. Soundproof walls would end the noise for £25 000 a year. The two sides can make an agreement easily and at no cost.\n\nWhat difference does it make whether the law gives the right to decide to the factory or to the neighbours?',
         'It decides who pays for the walls, which are built in both cases', ['It decides whether the walls are built', 'It decides whether the factory works at night', 'It makes no difference to anybody', 'The noise stops only if the neighbours have the right'],
         'If the neighbours have a right to quiet, the factory pays £25 000 for the walls to keep £90 000. If the factory has a right to make noise, the neighbours gain by paying £25 000 for walls to avoid £60 000 of harm. The result is the same, but the cost falls on different people. With thousands of neighbours an agreement would be hard to reach, so rules or taxes may be needed.')
    T.mc(EX, (1680, 'a familiar good with an external cost in consumption that is easy to miss'), 'AQA Nov 2021 P3 MCQ 03 (twist)',
         'When people take antibiotics that they do not need, bacteria become resistant and the drugs stop working for others. How is this shown on a diagram of the market for antibiotics?',
         'Marginal social benefit is below marginal private benefit', ['Marginal private benefit is below marginal social benefit', 'Marginal private cost is above marginal social cost', 'Marginal social benefit is equal to marginal private benefit', 'The supply curve is vertical'],
         'The harm to others comes from taking the drug and not from making it. So it is a negative externality in consumption: society gains less from an extra packet than the patient expects. Too many are used. A medicine can be a good thing for the patient who needs it and still be over-consumed.')
    T.mc(EX, (1660, 'an external cost that moves abroad and does not disappear'), 'Spec 4.1.8.4 (global externality)',
         'A country closes its steel works because of a new tax on carbon emissions, and imports steel from a country where it is made with coal. What is the most likely effect on the climate externality?',
         'It may not fall, because the emissions now take place abroad', ['It disappears, because the country no longer makes steel', 'It falls by exactly the amount of the tax', 'It falls, because imported steel has no external cost', 'It becomes a positive externality'],
         'The climate is affected in the same way wherever the coal is burnt. A tax in one country can move production, and with it the emissions, to another. This is called carbon leakage. A charge on the carbon in imports, or an agreement between countries, tries to prevent it.')
    T.mc(PM, (1700, 'rationing by price against rationing by waiting; who gets the good changes'), 'Spec 4.1.8.1 (new areas, twist)',
         'A town has too few places in its swimming classes and shares them out by queueing. It decides to charge a price that just fills the classes. Who is most likely to lose?',
         'People with plenty of time but little money', ['People with plenty of money but little time', 'People who value the classes most and can pay', 'People who had already decided not to queue', 'Taxpayers who do not swim'],
         'A queue rations a good too: the cost is paid in time and not in money. It favours those whose time is cheap, such as some pensioners. A price favours those who can pay. The same number of people swim in both cases, but not the same people, and time spent in a queue helps nobody while a price brings in revenue.')
    T.num(MD, (1870, 'only part of consumers misjudge the benefit; the total has to be built from two groups'), 'Spec 4.1.8.5 (information, twist)',
          'A sweet drink costs £2. There are 1 000 buyers who know its effects and would each buy 3 a week at this price. Another 1 000 do not know them and buy 7 a week. If they knew, they would buy 3 as well. An information campaign reaches 40% of those who do not know.\n\nHow many drinks a week are still over-consumed after the campaign?',
          2400, [1600, 4000, 4200, 5800, 8400], TH,
          'Each badly informed buyer drinks 7 − 3 = 4 too many. The campaign misses 60% of them: 600 × 4 = 2 400. The 1 000 informed buyers are not over-consuming, although they still buy the drink. Over-consumption caused by poor information is the difference from what people would choose if they knew, and not the whole amount consumed.')
    T.nine(EX, (1720, 'the external cost is time lost by other users; the diagram is standard'), 'AQA 2023 P1 Q03 (9-mark shape, twist)', 'Nine dollars to drive into Manhattan',
           """For most of the day the traffic in the south of Manhattan used to move at little more than walking pace. Each driver knew how long the journey would take, but not that every extra car made it longer for all the others. In January 2025 New York began to charge most car drivers $9 to enter the area at busy times. In the first year 27 million fewer vehicles came in, a fall of 11%. More than half a billion dollars was left after costs to improve trains and buses. Many business owners had feared that customers would stay away. Some people who drive to work from places without a railway say that they had no choice but to pay.""",
           'every extra car made it longer for all the others', 'With the help of a diagram, explain why too many cars may use a busy road if there is no charge.',
           'market for car journeys at busy times: MSC above MPC; the free market output Q1 (MPC = MPB) is greater than the social optimum Q2 (MSC = MSB); the area of welfare loss is marked',
           ['A negative externality is a cost that falls on others and not on the person who causes it',
            'The driver counts fuel and their own time (private cost), but not the delay to other drivers ([[not that every extra car made it longer for all the others]])',
            'There are other external costs as well: pollution, noise and accidents',
            'So marginal social cost is above marginal private cost (diagram)',
            'Drivers go on using the road until MPC = MPB, at Q1. The social optimum is at Q2, so too many journeys are made: a misallocation of resources',
            'Welfare loss: for the journeys between Q2 and Q1 the cost to society is greater than the benefit',
            'A busy road is rival, because one more car leaves less room for others, but without a charge nobody is kept out: a common resource that is overused',
            'A charge makes the driver pay for the external cost and moves the quantity towards Q2 ([[a fall of 11%]])',
            'Good answers explain exactly who bears the external cost, and note that the best amount of traffic is not zero'],
           real='Checked 25 Dec 2026: MTA (New York), January 2026: 27 million fewer vehicles, 11% less traffic and over $550 million of net revenue in the first year. The charge is $9 for most cars at peak times. Speeds before the charge and the views of businesses and drivers are from general knowledge.',
           facts='the Metropolitan Transportation Authority, New York', own=True)

def government(T):
    TX, PC, RG, CP, PO, GF = 'Indirect taxes and subsidies', 'Price controls', 'Regulation, permits and state provision', 'Competition policy', 'Public ownership and privatisation', 'Government failure'
    T.num(PC, (1920, 'finds the hidden price of a maximum price: the queue takes up the rest of the value'), 'Spec 4.1.8.9 (maximum price, twist)',
          'The government sets a maximum price of £10 for a concert ticket and tickets go to those who queue. With the number of tickets on sale, the last fan to get one values it at £34. Each fan could earn £12 an hour instead of queueing.\n\nHow long will the queue be, if it grows until it is just worth joining for the last fan?',
          2, ['2.8', '0.8', '1', '3.7', '1.5'], lambda v: fmt(v, 1) + ' hours',
          'The last fan gains 34 − 10 = £24 from a ticket, so they will give up £24 of time: 24 ÷ 12 = 2 hours. In all the ticket costs them £34, as much as it would without the price control. But the £24 is lost in the queue and does not go to the band. So a maximum price helps those with free time more than those with little money.')
    T.num(PC, (1720, 'a legal minimum per unit applied to four drinks: works out which are affected'), 'Spec 4.1.8.9 (minimum price, twist)',
          'In Scotland alcohol may not be sold for less than 65p for each unit of alcohol. The table shows four drinks in a shop before this rule applied to it.\n\n' + tab(['Drink', 'Cider', 'Wine', 'Whisky', 'Beer'], ['Units', '22.5', '9.8', '28', '8.8'], ['Price (£)', '6.00', '7.50', '20.00', '5.00'])
          + '\n\nHow many of the four prices have to rise?',
          2, [0, 1, 3, 4], TH,
          'The lowest legal prices are 22.5 × 0.65 = £14.63 for the cider, £6.37 for the wine, £18.20 for the whisky and £5.72 for the beer. So the cider and the beer have to go up. A minimum price per unit hits cheap, strong drinks, which heavy drinkers buy most. A tax would raise the price of all four. The 65p has applied in Scotland since September 2024.')
    T.num(TX, (1740, 'VAT is a percentage of the price without VAT, then only half of the cut is passed on'), 'Spec 4.1.8.9 (ad valorem tax, twist)',
          'A child\'s bicycle costs £360, including VAT at 20%. The government removes the VAT, and the shop passes half of the saving on to its customers.\n\nWhat is the new price?',
          330, [300, 288, 324, 340, 342], P0,
          'VAT is 20% of the price without VAT, so that price is 360 ÷ 1.2 = £300 and the tax is £60. Half of it is passed on: 360 − 30 = £330. Taking 20% off £360 gives the wrong amount of tax. How much of a tax cut reaches consumers depends on the price elasticities of demand and supply.')
    T.num(RG, (1860, 'permits given free, then a choice for each tonne: cut and sell, or pollute and buy'), 'Spec 4.1.8.9 (permits, twist)',
          'A firm emits 100 tonnes of a gas a year and is given permits for 70 tonnes free. Permits can be bought and sold for £40 a tonne. The firm can cut up to 50 tonnes at a cost of £25 a tonne. Any further cuts would cost £90 a tonne.\n\nIf it acts to maximise its profit, how much does the permit scheme cost it in a year?',
          450, [750, 1200, 1250, 2050, -800], P0,
          'Each tonne cut for £25 saves a permit worth £40, so the firm cuts all 50: 50 × 25 = £1 250. It then emits 50 tonnes and sells the 20 permits that it does not need for 20 × 40 = £800. The cost is 1 250 − 800 = £450. Stopping at 30 tonnes, just enough to obey the rule, would have cost £750. The permit price is a reason to do more.')
    T.num(CP, (1800, 'expected value: a fine works only if it is large compared with the chance of being caught'), 'Spec 4.1.8.7 (fines, twist)',
          'Firms in a cartel expect it to bring them £30 million of extra profit. They think that there is a 25% chance of being found out. If they are, they pay a fine but keep the profit.\n\nWhat is the smallest fine that would make the cartel not worth while on average?',
          120, [30, '7.5', '37.5', 40, 90], lambda v: '£%s million' % (fmt(v, 1) if F(v).denominator != 1 else num(v)),
          'On average they pay a quarter of the fine, so it must be at least 30 ÷ 0.25 = £120 million. A fine that is only as large as the gain takes away a quarter of it on average. This is why fines can be many times the profit from the agreement, and why authorities reward the first firm to confess: that raises the chance of being caught.')
    T.num(PO, (1870, 'a sale is judged by the income given up against the interest saved'), 'Spec 4.1.8.8 (privatisation, twist)',
          'A government sells a state-owned airport for £6 billion and uses the money to pay off debt on which it pays 4% interest. The airport had paid the government £300 million of its profit each year.\n\nHow does the sale change the government\'s budget balance in each later year?',
          -60, [240, 300, -300, 60, -240], lambda v: 'It is £%d million %s' % (abs(v), 'better' if v > 0 else 'worse'),
          'Interest saved: 4% of £6 billion = £240 million a year. Profit given up: £300 million a year. So the budget is £60 million a year worse. The £6 billion looks like a gain in the year of the sale, but an asset has gone as well. The case for a sale has to rest on efficiency, and a buyer who runs the airport better might have paid more for it.')
    T.mc(GF, (1660, 'an unintended consequence through a substitute that is not taxed'), 'Spec 4.1.8.10 (gov. failure, twist)',
         'A government taxes sugary drinks to improve health. Sales of the drinks fall by a third, but people do not become any healthier. Which of the following would best explain this?',
         'People switched to sweets, which are not taxed', ['Demand for the drinks was perfectly price inelastic', 'Producers put less sugar in the drinks', 'The revenue was spent on hospitals', 'The tax was too high to be passed on to consumers'],
         'The tax did change what people drank, so demand was not perfectly inelastic. But if sweets are close substitutes, the sugar comes from somewhere else. This is an unintended consequence, a common cause of government failure. A policy should be judged by its aim, which was better health and not lower sales.')
    T.num(TX, (1790, 'a deposit scheme: most is paid back, so income comes from bottles that are not returned'), 'Spec 4.1.8.9 (deposit scheme, twist)',
          'Buyers pay a deposit of 20p on each bottle and get it back when they return the bottle. In a year 500 million bottles are sold and 90% are returned. It costs the scheme 1.5p to handle each returned bottle, and it keeps the deposits on the others.\n\nWhat is left over after the handling costs?',
          '3.25', ['2.5', '10', '6.75', '83.25', '93.25'], lambda v: '£%s million' % fmt(v, 2),
          'Bottles not returned: 10% of 500 million = 50 million, so £10 million of deposits is kept. Handling: 450 million × £0.015 = £6.75 million. This leaves £3.25 million. The better the scheme works, the less money it keeps: if 95% came back, it would make a loss. A deposit is a tax on litter with a reward for not littering.')
