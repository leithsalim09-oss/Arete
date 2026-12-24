"""The international economy (spec 4.2.6.1 to 4.2.6.5).

Real shapes: Nov 2021 P3 MCQ 29, 2022 P3 MCQ 13 and 29, 2023 P3 MCQ 21, 22 and 23, 2025 P3 MCQ 24 and 25, and the Paper 2 items on
exchange rates (2019 Q09, Nov 2021 Q09, 2024 Q03, 2025 Q01 to Q04), tariffs (2022 Q07), trade (2022 Q13 and Q14),
globalisation (2023 Q09, 2024 Q08) and development (2022 Q01 to Q04, 2025 Q14). The February mock bank already has the US tariffs
and falling yen contexts and the essays on the current account deficit and on comparative advantage and trade with the EU."""
from topic import *

GL, TR, BP, XR, DV = ('Globalisation', 'Trade and protectionism', 'The balance of payments', 'Exchange rate systems', 'Economic growth and development')
bn = lambda v: ('−' if v < 0 else '') + '£%s billion' % (num(abs(v)) if v == int(v) else fmt(abs(v), 1))
p1 = lambda v: fmt(v, 1) + '%'
s1p = lambda v: fmt(v, 1, True) + '%'
usd = lambda v: '$%s million' % num(v)
y6 = [2020, 2021, 2022, 2023, 2024, 2025]

def tariff():
    S, D = [(0, 10), (80, 90)], [(8, 92), (92, 8)]
    return sketch([(S, 'S (home)'), (D, 'D (home)'), ([(0, 30), (92, 30)], 'World price'), ([(0, 45), (92, 45)], 'With tariff')], 'Quantity (millions)', 'Price ($)',
                  'Tariff diagram: domestic supply and demand, a world price of $30 and a price with the tariff of $45. At $30 home firms supply 20 million and demand is 70 million; at $45 they supply 35 million and demand is 55 million',
                  guides=[(20, 30, '20', '30'), (35, 45, '35', '45'), (55, 45, '55', ''), (70, 30, '70', '')], w=520)

def fx(up):
    d1, d2 = ([(10, 80), (80, 10)], 'D₁'), ([(28, 90), (92, 26)], 'D₂')
    return sketch([([(10, 10), (86, 86)], 'S'), d1, d2], 'Quantity of pounds', 'Price of the pound in dollars', 'Market for pounds: demand shifts right from D1 to D2 along S and the exchange rate rises',
                  guides=[(45, 45, 'Q₁', 'P₁'), (59, 59, 'Q₂', 'P₂')])

def register(B):
    T = Topic(B, 'The international economy', 'ie')

    # =============================== GLOBALISATION ===============================
    T.mc(GL, (1570, 'definition; trade alone is the documented narrow answer'), 'AQA 2023 P2 Q09 (MCQ shape)', 'Which one of the following best describes globalisation?', 'The growing links between economies through trade, capital, labour and ideas',
         ['The growth of trade between countries in the same region', 'The movement of all production to low-wage countries', 'The replacement of national governments by world bodies', 'The use of one currency in many countries'],
         'Globalisation is wider than trade. It includes flows of investment, workers, technology and information, and firms that produce in many countries. Examiners reported in 2023 that weak answers dealt with trade only.')
    T.mc(GL, (1610, 'cause against feature: an error named in the 2023 report'), 'AQA 2023 P2 Q09 (MCQ shape)', 'Which one of the following is a cause of globalisation and not an effect of it?', 'Lower costs of moving goods in containers', ['Greater choice of goods in shops', 'More competition for home producers', 'The closing of factories in high-wage countries', 'World brands sold in many countries'],
         'Containers cut the cost and time of sea transport, which made it worth producing far from customers. The others are results. Other causes are cheaper communications, lower trade barriers and the opening up of China, India and eastern Europe.')
    T.mc(GL, (1640, 'why multinationals split production'), 'AQA 2024 P2 Q08 (MCQ shape)', 'A company designs its phones in California, buys chips from Taiwan and puts the phones together in Viet Nam. What is the main economic reason?', 'Each stage is done where it costs least for the quality needed',
         ['Every country must make part of each phone by law', 'It avoids all transport costs', 'It makes sure that all the workers are paid the same', 'Phones made in one country cannot be exported'],
         'Global supply chains let firms use the advantages of different places: skilled designers, specialised plants, low-cost labour. Transport costs are higher, but have fallen enough to make this worthwhile. The risk is that a break at any one link stops the whole chain.')
    T.mc(GL, (1650, 'gain to a host country'), 'AQA 2024 P2 Q08 (MCQ shape)', 'A foreign car company builds a factory in a developing country. Which effect is most likely to raise the country\'s long-run growth?', 'Local suppliers learn new methods of production',
         ['Local firms cannot compete and close down', 'Profits are sent to the owners abroad', 'The factory imports all its parts', 'Workers leave other firms where they produced more'],
         'Technology and skills that spread to local firms raise productivity across the economy. The others limit the benefit: profits leave the country, home firms are pushed out, and a plant that imports everything has few links with the rest of the economy.')
    T.mc(GL, (1660, 'transfer pricing in plain words'), 'AQA 2024 P2 Q08 (MCQ shape)', 'A multinational\'s branch in a poor country pays another branch, in a country with very low taxes, a high price for using the company\'s name. The effect is to', 'move profit to the country where tax is low',
         ['increase tax revenue in the poor country', 'lower the price of the product in the poor country', 'raise the wages paid in the poor country', 'reduce the multinational\'s total profit before tax'],
         'The payment is a cost in the poor country, so taxable profit there is lower. It is income in the low-tax country. Total profit before tax is unchanged, but the company pays less tax. Governments of poor countries often lack the staff to challenge it.')
    T.mc(GL, (1620, 'losers in richer countries'), 'AQA 2023 P2 Q10 (MCQ shape)', 'Which group in a high-income country is most likely to lose from globalisation?', 'Low-skilled workers in industries that compete with imports',
         ['Consumers of clothes and electrical goods', 'Owners of firms that export services', 'Shareholders of multinational companies', 'Workers with rare skills in export industries'],
         'When low-cost countries enter the market, demand for low-skilled workers in the richer country falls, and with it their pay and jobs. The gains, in lower prices and higher profits, are spread widely, while the losses fall on certain people and towns.')
    T.mc(GL, (1650, 'slowdown in globalisation'), 'AQA 2024 P2 Q08 (MCQ shape)', 'Firms are bringing some production back from distant countries to neighbouring ones that are politically friendly. What is the most likely cost to consumers?', 'Higher prices, because goods are no longer made where costs are lowest',
         ['Higher prices, because transport takes longer', 'Less reliable supplies in times of war', 'Lower quality, because friendly countries have weaker rules', 'Lower prices, because firms hold smaller stocks'],
         'Security of supply has a price: production moves away from the cheapest place. Supplies should become more reliable and journeys shorter. Whether the extra cost is worth paying depends on how likely and how harmful a break in supply would be.')
    T.num(GL, (1660, 'openness: trade as a share of GDP'), 'AQA 2022 P2 Q01 (MCQ shape)', 'A country has a GDP of £800 billion. It exports goods and services worth £260 billion and imports goods and services worth £300 billion.\n\nWhat is the value of its trade (exports plus imports) as a percentage of GDP?', 70, [F(325, 10), F(375, 10), 5, F(1429, 10)], p1,
          '(260 + 300) ÷ 800 × 100 = 70.0%. This is a common measure of how open an economy is. It can be above 100% in small countries such as Singapore, where many imports are processed and exported again. The trade deficit is 5.0% of GDP.')
    T.mc(GL, (1690, 'migration effects'), 'AQA 2023 P2 Q10 (MCQ shape)', 'Many young engineers leave a developing country to work in richer ones. Which one of the following would be a benefit to the country that they leave?', 'Money that they send home to their families',
         ['A fall in the average age of the population', 'A larger supply of skilled labour', 'Lower costs of training per engineer who stays', 'More tax paid by high earners'],
         'Remittances raise incomes and consumption and add to secondary income in the current account. The costs are a loss of human capital, paid for by the home country, and less tax revenue. This is often called a brain drain.')
    T.num(GL, (1920, 'value added in a supply chain set against the gross export figure: turns the idea of a trade balance over'), 'AQA 2024 P2 Q08 (MCQ shape)', 'Viet Nam exports a phone to the USA for $400. It contains parts imported from the USA worth $60, from Korea worth $150 and from China worth $110. All prices are per phone.\n\nHow much of the $400 is income earned in Viet Nam?', 80, [340, 400, 140, 290, 320], lambda v: '$%s' % num(v),
          'Value added in Viet Nam is the price less the cost of the imported parts: 400 − (60 + 150 + 110) = $80. Trade figures show a $400 export to the USA. Most of the income goes to other countries, and $60 of it to the USA itself. Trade balances between two countries can therefore mislead when supply chains are global.')

    # =============================== TRADE ===============================
    T.mc(TR, (1700, '2023 P3 Q22 twin: 31% right, most compared outputs and not opportunity costs'), 'AQA 2023 P3 MCQ 22', 'The table shows what each country can produce with all its resources if it makes only one of the goods.\n\n' + tab(['Country', 'Wheat (tonnes)', 'Cloth (rolls)'], ['X', 120, 60], ['Y', 40, 40]) + '\n\nWhich statement is correct?', 'X has a comparative advantage in wheat and Y in cloth',
         ['X has a comparative advantage in both goods', 'X has a comparative advantage in cloth and Y in wheat', 'Y has a comparative advantage in both goods', 'Y has an absolute advantage in cloth'],
         'In X a roll of cloth costs 120 ÷ 60 = 2 tonnes of wheat. In Y it costs 40 ÷ 40 = 1 tonne. So Y has the lower opportunity cost in cloth, although X can make more of both. In 2023 only 31% got the real question right, mostly because they compared outputs.')
    T.mc(TR, (1690, 'terms of trade: which rate suits both'), 'AQA 2023 P3 MCQ 22 (shape)', 'In Country A one car has an opportunity cost of 6 tonnes of rice. In Country B it has an opportunity cost of 10 tonnes. At which rate of exchange would both countries gain from trade?', '1 car for 8 tonnes of rice',
         ['1 car for 4 tonnes of rice', '1 car for 6 tonnes of rice', '1 car for 12 tonnes of rice', '1 car for 16 tonnes of rice'],
         'A will sell a car only for more than the 6 tonnes it gives up. B will pay less than 10 tonnes, which is what a car costs it to make at home. Any rate between 6 and 10 lets both gain, so 8 works. At 6 A gains nothing.')
    T.num(TR, (1720, 'total gain from specialisation; needs both countries before and after'), 'AQA 2023 P3 MCQ 22 (shape)', 'With all its resources Country P can make 100 machines or 200 tonnes of food, and Country Q can make 40 machines or 160 tonnes of food. At first each uses half its resources on each good. Then each specialises completely in the good in which it has a comparative advantage.\n\nBy how much does total output of machines change?', 30, [100, 70, 40, 60, 20], lambda v: 'It rises by %s' % num(v),
          'A machine costs P 2 tonnes of food and Q 4 tonnes, so P should make machines. Before: 50 + 20 = 70 machines. After: 100. That is a rise of 30. Food goes from 100 + 80 = 180 to 160 tonnes. In practice P would keep some resources in food so that there is more of both goods.')
    f = tariff()
    T.num(TR, (1700, 'tariff diagram: imports after the tariff'), 'AQA 2022 P2 Q07 (MCQ shape)', 'Figure 1 shows a country\'s market for shoes before and after a tariff of $15 a pair.\n\nHow does the tariff change the number of pairs imported?', 30, [15, 50, 20, 35, 55], lambda v: 'A fall of %s million' % num(v),
          'At the world price of $30 imports are 70 − 20 = 50 million. With the tariff the price is $45 and imports are 55 − 35 = 20 million. The fall is 30 million: buyers buy 15 million fewer and home firms sell 15 million more.', f)
    T.num(TR, (1950, '2025 P3 Q25 twin: just over 5% right; almost half added the tariff revenue to what foreigners receive'), 'AQA 2025 P3 MCQ 25', 'Figure 1 shows a country\'s market for shoes before and after a tariff of $15 a pair. The world price does not change.\n\nBy how much does the tariff reduce the amount paid to foreign producers?', 900, [600, 450, 1500, 300, 225], usd,
          'Before: 50 million pairs × $30 = $1 500 million. After: 20 million × $30 = $600 million, because foreign sellers still receive only the world price. The fall is $900 million. The $15 on each pair (20 × 15 = $300 million) goes to the importing country\'s government. Using $45 for the second amount gives a fall of $600 million, the mistake that nearly half of students made in 2025.', f)
    T.mc(TR, (1650, 'quota or tariff, listed as untested'), 'Spec 4.2.6.2 (MCQ shape)', 'A quota and a tariff reduce imports of steel by the same amount. What is the main difference in their effects?', 'The government receives revenue only from the tariff',
         ['Home producers gain only from the tariff', 'Only the quota raises the price of steel', 'Only the tariff lowers the amount bought', 'The quota has no effect on consumers'],
         'Both make steel scarcer, so the price rises, home producers sell more and consumers lose. With a tariff the government collects the extra money on each tonne. With a quota it goes to whoever has the right to import, often foreign firms, unless the government sells the licences.')
    T.mc(TR, (1660, 'export subsidy, listed as untested'), 'Spec 4.2.6.2 (MCQ shape)', 'A country pays its sugar producers a subsidy for each tonne they export. What is the most likely effect at home and abroad?', 'Home consumers pay more, and foreign producers are harmed',
         ['Home consumers pay less, and foreign producers gain', 'Home consumers pay less, and foreign producers are harmed', 'Home consumers pay more, and foreign producers gain', 'There is no effect at home, and foreign consumers pay more'],
         'Producers would rather export and collect the subsidy, so less is sold at home and the home price rises. More sugar reaches the world market, which lowers the price there and hurts producers elsewhere, often in poorer countries. Taxpayers bear the cost.')
    T.mc(TR, (1640, 'customs union defined against a free trade area'), 'Spec 4.2.6.2 (MCQ shape)', 'What does a customs union have that a free trade area does not?', 'A common external tariff', ['A common currency', 'A common rate of income tax', 'No tariffs between members', 'Trade in services between members'],
         'Both remove tariffs between members. In a customs union all members also charge the same tariffs on goods from outside, so goods can move freely once they have entered. A member cannot make its own trade deals, which was one of the arguments for the UK leaving the EU\'s customs union.')
    T.mc(TR, (1660, 'Single Market, listed as untested'), 'Spec 4.2.6.2 (MCQ shape)', 'The Single European Market goes further than a customs union because it also', 'removes barriers to the movement of services, capital and labour', ['makes all members use the euro', 'pays for all public spending in member states', 'sets one minimum wage for all members', 'sets the interest rate for all members'],
         'The four freedoms are goods, services, capital and people. Common rules mean that a product approved in one country can be sold in all. Some members do not use the euro, and wages, most taxes and most spending are decided by each country.')
    T.mc(TR, (1700, 'trade creation and diversion'), 'AQA 2022 P2 Q14 (MCQ shape)', 'A country joins a customs union. It used to buy lamb from the world\'s cheapest producer, outside the union. Now it buys from a dearer producer inside. This is an example of', 'trade diversion',
         ['comparative advantage', 'dumping', 'trade creation'],
         'The union\'s external tariff makes the cheaper outside lamb more expensive than the lamb from a member. Trade has been diverted to a producer with higher costs, so resources are used less well. Trade creation is when a member\'s cheaper goods replace high-cost production at home.')
    T.mc(TR, (1590, '2022 P3 Q13 twin'), 'AQA 2022 P3 MCQ 13', 'What is a main role of the World Trade Organization?', 'To settle disputes between countries about trade rules', ['To lend to countries that cannot pay for imports', 'To pay for roads and schools in poor countries', 'To set the exchange rates of its members', 'To set the prices of goods in world trade'],
         'The WTO oversees the rules that its members have agreed, holds talks on lowering barriers and hears disputes. Loans to countries in difficulty come from the IMF, and money for development projects from the World Bank.')
    T.mc(TR, (1670, 'infant industry and its limit'), 'AQA 2022 P2 Q08 (MCQ shape)', 'A government puts a tariff on imported solar panels until its own new industry is large enough to compete. Which outcome would show that this argument for protection has failed?', 'The tariff is still needed after twenty years',
         ['Average costs fall as the industry grows', 'The industry begins to export', 'The price of panels rises in the first year', 'Workers in the industry become more skilled'],
         'The infant industry argument is for temporary protection while firms gain economies of scale and experience. A higher price at first is expected. If the industry never grows up, consumers go on paying for its inefficiency, and the firms have reason to lobby for the tariff to stay.')
    T.mc(TR, (1650, 'retaliation and the use of imported inputs'), 'AQA 2022 P2 Q07 (MCQ shape)', 'A tariff on imported steel saves 3 000 jobs in steel making. Why might total employment in the country still fall?', 'Firms that use steel have higher costs and sell less',
         ['Foreign steel producers will lower their prices', 'Steel makers will employ fewer workers', 'The government receives revenue from the tariff', 'The price of steel will fall for home buyers'],
         'Many more people work in industries that use steel, such as cars and building, than in making it. Their costs rise and they lose sales at home and abroad. Other countries may also retaliate against the country\'s exports.')

    # =============================== BALANCE OF PAYMENTS ===============================
    T.mc(BP, (1700, '2023 P3 Q21 twin: 32% right'), 'AQA 2023 P3 MCQ 21', 'A British shareholder receives a dividend from an American company. In which part of the UK\'s balance of payments is it recorded?', 'As a credit in primary income', ['As a credit in secondary income', 'As a credit in the financial account', 'As a debit in primary income', 'As a debit in trade in services'],
         'Primary income is income from investments and work abroad: dividends, interest, profits and wages. Buying the shares in the first place was recorded in the financial account. Secondary income is for transfers such as foreign aid and gifts. In 2023 only about a third of students could place such items.')
    T.mc(BP, (1690, '2023 P3 Q21: the financial account distractor'), 'AQA 2023 P3 MCQ 21 (shape)', 'A British company builds a factory in India. In which part of the UK\'s balance of payments is the cost of the factory recorded?', 'The financial account', ['Primary income', 'Secondary income', 'Trade in goods', 'The capital account'],
         'Direct investment and purchases of shares, bonds and bank deposits belong to the financial account. When profits from the factory come back to the UK later, they are primary income in the current account. The capital account is small and covers items such as transfers of land rights and debts that are cancelled.')
    T.num(BP, (1650, 'the current account from its four parts, real UK figures'), 'AQA 2023 P3 MCQ 21 (shape)', 'In the third quarter of 2026 the UK had a deficit in trade in goods of £66.9 billion, a surplus in trade in services of £52.9 billion, a surplus in primary income of £3.1 billion and a deficit in secondary income of £3.2 billion.\n\nWhat was the balance on the current account?', F(-141, 10), [F(-14), F(-109, 10), F(-1199, 10), F(-77, 10), F(141, 10)], lambda v: ('−' if v < 0 else '+') + '£%s billion' % fmt(abs(v), 1),
          '−66.9 + 52.9 + 3.1 − 3.2 = −£14.1 billion. The deficit in goods is mostly offset by services, in which the UK has a comparative advantage. −£14.0 billion is the balance of trade in goods and services alone. (The ONS total was −£14.2 billion, because of rounding.)')
    T.mc(BP, (1680, 'FDI or portfolio; FDI is not hot money (2025 P2 Q7)'), 'AQA 2025 P2 Q07 (MCQ shape)', 'Which one of the following is foreign direct investment and not portfolio investment?', 'A Japanese company buys 60% of a British engineering firm to run it', ['A Canadian pension fund buys UK government bonds', 'A French bank moves money to London for a month to earn more interest', 'A Swiss investor buys 1% of the shares in a British bank', 'An American buys shares in ten British companies'],
         'Direct investment gives lasting control of a business: building a plant, or buying enough of a firm to run it. Portfolio investment is buying financial assets for their return. Money moved for a short time to gain interest is hot money, which some students called FDI in 2025.')
    T.mc(BP, (1650, 'expenditure switching: Nov 2021 P3 Q29'), 'Nov 2021 P3 MCQ 29', 'Which one of the following is an expenditure-switching policy to reduce a current account deficit?', 'A tariff on imported cars', ['A cut in government spending', 'A rise in Bank Rate to reduce consumption', 'A rise in income tax', 'A rise in the rate of VAT'],
         'Switching policies persuade people at home and abroad to buy the country\'s goods in place of others: tariffs, quotas, devaluation, better competitiveness. Reducing policies cut total spending, and so spending on imports. The others reduce demand. The two groups were often muddled in 2022.')
    T.mc(BP, (1670, 'cost of expenditure reduction'), 'AQA 2022 P2 Q09 (MCQ shape)', 'A government reduces its current account deficit by raising taxes sharply. Which objective is most likely to suffer?', 'Low unemployment', ['A balanced government budget', 'A lower national debt', 'Low inflation', 'Less pressure on natural resources'],
         'Higher taxes cut consumption, so people buy fewer imports. They also buy fewer home-produced goods, so output and jobs fall. The budget improves and inflation is likely to be lower. A deficit can always be reduced by a recession, which is not a reason to want one.')
    T.mc(BP, (1720, 'J-curve reasoning through elasticities'), 'AQA 2019 P2 Q10 (MCQ shape)', 'The pound falls by 10%. For the first few months the UK\'s deficit in trade gets larger. Which one of the following best explains this?', 'Quantities take time to change, while import prices rise at once',
         ['Export prices in pounds fall at once', 'Imports become cheaper, so more are bought at once', 'The demand for imports is very price elastic', 'UK firms cut their output of exports at once'],
         'Contracts and habits last for months, so demand is inelastic at first: the same goods now cost more in pounds. As buyers find other suppliers, import volumes fall and export volumes rise, and the balance improves. The path over time is known as the J-curve.')
    T.mc(BP, (1650, 'surplus and strong growth: what drives the balance'), 'AQA 2022 P2 Q13 (MCQ shape)', 'Which one of the following is most likely to increase a country\'s current account deficit?', 'Faster growth at home than in its trading partners', ['A fall in the exchange rate over several years', 'A rise in productivity in export industries', 'A rise in tourism from abroad', 'Higher income from investments abroad'],
         'As incomes rise people buy more, including more imports, while sales to slow-growing partners do not keep up. So a larger deficit is sometimes a sign of a strong economy. The other changes add to receipts from abroad or make home goods more competitive.')
    T.mc(BP, (1690, 'link between deficit and financial account'), 'Spec 4.2.6.3 (MCQ shape)', 'A country has had a current account deficit for thirty years. How is this possible?', 'Foreigners have lent to it and bought its assets', ['Its exports have been larger than its imports', 'It has been able to refuse to pay for its imports', 'Its government has had a budget surplus', 'Its imports have been paid for by the WTO'],
         'A deficit on the current account must be matched by a net inflow on the capital and financial accounts. The UK has paid for its deficit by selling companies, property and bonds to foreigners. This can last as long as investors are willing, but it means that more income is paid abroad later.')
    T.mc(BP, (1720, 'global imbalances, untested in the spec map'), 'Spec 4.2.6.3 (MCQ shape)', 'China and Germany have had very large current account surpluses for many years. Why can these cause problems for other countries?', 'Low spending in surplus countries means less demand for other countries\' exports',
         ['Surplus countries must raise the prices of their exports', 'Surplus countries borrow too much from the rest of the world', 'The surpluses reduce the supply of savings in the world', 'The world as a whole then has a deficit'],
         'One country\'s surplus is another\'s deficit, since the world as a whole must balance. Where saving is high and consumption low, countries sell more than they buy, so other countries have deficits and rising debts to them. Those with deficits may respond with tariffs.')
    T.num(BP, (1930, 'devaluation with two elasticities and a price effect: value of trade in home currency after quantities change, three steps beyond any paper'), 'AQA 2019 P2 Q10 (MCQ shape)', 'A country exports goods worth £100 billion and imports goods worth £120 billion. Its currency falls, so that imports cost 10% more in pounds, while the price of its exports in pounds does not change. The volume of exports rises by 6% and the volume of imports falls by 5%.\n\nWhat is the new trade balance?', F(-194, 10), [F(-20), F(-8), F(-26), F(-114, 10), F(194, 10)], lambda v: ('−' if v < 0 else '+') + '£%s billion' % fmt(abs(v), 1),
          'Exports: 100 × 1.06 = £106.0 billion. Imports: 120 × 0.95 × 1.10 = £125.4 billion. The balance is 106.0 − 125.4 = −£19.4 billion, only a little better than −£20 billion. The value of imports has gone up, because their volume fell by less than their price rose. Leaving out the higher price gives −£8.0 billion.')

    # =============================== EXCHANGE RATES ===============================
    f = fx(True)
    T.mc(XR, (1610, 'demand for the currency: basic'), 'AQA 2019 P2 Q09 (MCQ shape)', 'Figure 1 shows the market for pounds.\n\nWhat could cause the change shown?', 'Higher interest rates in the UK than in other countries', ['Fewer foreign tourists visiting the UK', 'More imports bought by UK residents', 'UK firms building factories abroad', 'Lower demand for UK exports'],
         'Higher UK interest rates attract money from abroad, and investors must buy pounds to put it into UK banks and bonds. Demand shifts right and the pound rises. More imports and investment abroad raise the supply of pounds. Fewer tourists or exports lower the demand.', f)
    T.num(XR, (1690, '2023 P3 Q23 skill: cross rate movements'), 'AQA 2023 P3 MCQ 23', 'At the start of January 2026 £1 bought $1.35. On 22 December 2026 it bought $1.28.\n\nTo one decimal place, what was the percentage change in the value of the pound against the dollar?', pct(F(135), F(128)), [F(-55, 10), F(55, 10), F(-7), F(52, 10), F(-37, 10)], s1p,
          '(1.28 − 1.35) ÷ 1.35 × 100 = −5.2%: the pound depreciated. The change is measured from the starting value. Examiners in 2025 said that the minus sign, or the word depreciation, was needed for full marks.')
    T.num(XR, (1660, 'price of an export after a change in the rate'), 'AQA 2019 P2 Q10 (MCQ shape)', 'A British firm sells a machine for £50 000. The exchange rate changes from £1 = $1.30 to £1 = $1.20.\n\nIf the price in pounds stays the same, how does the price to American buyers change?', -5000, [5000, -10000, -3205, 10000], lambda v: ('It falls by $%s' if v < 0 else 'It rises by $%s') % num(abs(v)),
          'Before: 50 000 × 1.30 = $65 000. After: 50 000 × 1.20 = $60 000. A fall in the pound makes British exports $5 000 cheaper in dollars. The firm could keep the dollar price the same and take a higher profit in pounds instead.')
    T.mc(XR, (1650, 'defending a fixed rate'), 'Nov 2021 P2 Q09 (MCQ shape)', 'A country fixes its currency against the dollar. Investors begin to sell the currency in large amounts. How can the central bank keep the rate fixed?', 'Sell dollars from its reserves and buy its own currency', ['Buy dollars and sell its own currency', 'Cut its interest rate to encourage growth', 'Create more of its own currency to buy bonds'],
         'It has to replace the missing demand. It uses its dollars to buy its own currency, and it may also raise interest rates to persuade investors to stay. Reserves are limited, so if investors expect the bank to run out, they sell even faster.')
    T.mc(XR, (1640, 'appreciation and inflation: 2025 P2 Q3'), 'AQA 2025 P2 Q03 (MCQ shape)', 'How is an appreciation of a country\'s currency most likely to reduce its inflation?', 'Imported goods and materials cost less in its own currency', ['Exports become cheaper for foreign buyers', 'Home firms face less competition from imports', 'Interest rates rise because the currency has risen', 'Net exports rise, so aggregate demand rises'],
         'Cheaper materials move SRAS to the right, and cheaper finished imports lower the price index directly. Exports become dearer abroad and imports cheaper at home, so net exports and AD fall as well. Both effects slow the rise in prices.')
    T.mc(XR, (1660, 'advantage of floating: independent monetary policy'), 'AQA 2022 P2 Q10 (MCQ shape)', 'What is the main advantage to a country of letting its exchange rate float?', 'It can set its interest rate to suit its own economy', ['Firms can be certain about the price of imports', 'It never has a current account deficit', 'Its currency cannot be bought by speculators', 'Its inflation rate must equal that of its partners'],
         'With a fixed rate, interest rates have to be used to hold the currency at its level, whatever is happening to jobs and growth. A floating rate is free to move, so it can take some of the shock when exports fall. The price is less certainty for firms that trade.')
    T.mc(XR, (1700, 'currency union: one interest rate, listed as untested'), 'Nov 2020 P2 Q14 (MCQ shape)', 'A small member of a currency union is in recession, while the other members are growing fast with rising inflation. What problem does it face?', 'Interest rates for the whole union may be raised', ['Its currency will fall against those of the other members', 'Its exporters will have to change money at every border', 'It must leave the union until it has recovered', 'It will have to print more of the common currency'],
         'There is one interest rate, set for the union as a whole, and a small member has little influence on it. Nor can it devalue against its partners. It must rely on fiscal policy, on lower wages or on workers moving to other countries. In Nov 2020 the 25-mark essay on this had the lowest average of all.')
    T.mc(XR, (1620, 'benefit of a common currency'), 'Nov 2020 P2 Q14 (MCQ shape)', 'Which one of the following is a benefit to a firm when its country joins a currency union?', 'No exchange rate risk when it sells to other members', ['Lower corporation tax in every member state', 'No competition from firms in other member states', 'No need to follow the rules of the union', 'Protection from changes in world demand'],
         'Prices, costs and debts within the union are all in one currency, so there is nothing to change and no risk that a movement in the rate will wipe out the profit. It is also easier for customers to compare prices, which means more competition, not less.')
    T.mc(XR, (1680, 'managed float'), 'AQA 2025 P2 Q04 (MCQ shape)', 'What is meant by a managed exchange rate?', 'The rate is set by the market, but the central bank sometimes intervenes', ['The government fixes the rate and never changes it', 'The rate is set by agreement at the WTO', 'The rate is set by the market, with no intervention at all', 'Two or more countries share one currency'],
         'A managed float lies between free floating and a fixed rate. The central bank may buy or sell currency to slow a sharp movement or to keep the rate within a range, as Singapore does. It gives more stability than floating and more freedom than fixing.')
    T.mc(XR, (1730, 'competitive devaluation: why it may not work, linked to import content'), 'AQA 2019 P2 Q10 (MCQ shape)', 'A country\'s currency falls by 20%, but its exports of cars hardly change. Which one of the following best explains this?', 'Most of the parts in its cars are imported', ['Foreign demand for its cars is very price elastic', 'Its car makers have a lot of spare capacity', 'Its car makers cut their prices in foreign currency by 20%', 'Its rivals\' currencies rose by 20%'],
         'The parts cost more in the home currency, so the makers\' costs rise and they cannot cut prices abroad by much. Elastic demand, spare capacity and lower foreign prices would all help exports to grow. Global supply chains make a cheaper currency less useful than it was.')

    T.num(XR, (1940, 'real change in competitiveness: exchange rate combined with inflation in both countries, by multiplying; no paper has asked for it'), 'AQA 2023 P3 MCQ 23 (shape)', 'Over five years the peso falls from $0.50 to $0.40. In the same period prices rise by 30% in Country M, which uses the peso, and by 10% in the USA. A product from Country M and an American product each cost $10 at the start, and their prices rise in line with inflation in their own countries.\n\nWhat is the price in dollars of the product from Country M compared with the American one at the end?', F(-6, 10), [F(-3), F(3, 10), F(2), F(-8, 10), F(16, 10)], lambda v: ('$%s lower' if v < 0 else '$%s higher') % fmt(abs(v), 2),
          'The product from Country M cost 10 ÷ 0.50 = 20 pesos and now costs 20 × 1.30 = 26 pesos, or 26 × 0.40 = $10.40. The American one costs $11.00. The difference is $0.60. The peso has fallen by 20%, but higher inflation in Country M has used up most of the gain in competitiveness.')

    # =============================== DEVELOPMENT ===============================
    T.mc(DV, (1590, 'growth is not development: 2025 P2 Q14'), 'AQA 2025 P2 Q14 (MCQ shape)', 'A country\'s real GDP per head doubles because oil is found. Which other change would best show that economic development has also taken place?', 'More children complete secondary school', ['Exports of oil rise', 'The exchange rate rises', 'The government\'s budget is in surplus', 'The population grows faster'],
         'Growth is a rise in output. Development is a wider improvement in people\'s lives: health, education, freedom and choice. Oil income may pay for schools, or it may go to a few. In 2025 weaker answers wrote about growth when the question was on development.')
    T.mc(DV, (1610, 'features of less developed economies'), 'AQA 2022 P2 Q04 (MCQ shape)', 'Which one of the following is a typical feature of a less developed economy?', 'A large share of workers in farming', ['A high level of capital per worker', 'A high tax revenue as a share of GDP', 'A low rate of population growth', 'Exports of many different manufactured goods'],
         'Many people work on small farms with little capital, so output per worker is low. Such countries often depend on a few primary products, have fast-growing populations, weak infrastructure and a small tax base. There are large differences between them.')
    T.mc(DV, (1650, 'dependence on primary products'), 'AQA 2022 P2 Q08 (MCQ shape)', 'A country earns 90% of its export income from copper. Why may this hold back its development?', 'Its income rises and falls with the world price', ['Copper can be sold only to other poor countries', 'Copper mines cannot be owned by foreign firms', 'It must charge the same price as other producers of cars', 'World demand for copper never changes'],
         'Supply and demand for primary products are inelastic in the short run, so prices swing widely. Planning is hard for the government and firms when income may halve in a year. The mining sector can also draw workers and capital away from manufacturing.')
    T.mc(DV, (1660, 'property rights, listed as untested'), 'Spec 4.2.6.5 (MCQ shape)', 'In many poor countries farmers have no legal document to show that they own their land. How does this slow development?', 'They cannot use the land as security for a loan', ['They are not allowed to sell what they grow', 'They have to pay more tax on the land', 'They must work for the government', 'They will invest too much in the land'],
         'A bank will lend if it can take the land when the loan is not repaid. Without proof of ownership farmers cannot borrow to buy tools or wells. They also have less reason to improve land that may be taken from them. Clear property rights cost little but need honest institutions.')
    T.mc(DV, (1640, 'corruption, listed as untested'), 'Spec 4.2.6.5 (MCQ shape)', 'How is corruption most likely to slow a country\'s development?', 'Projects are given to firms that pay officials, not to the best ones', ['Aid from abroad always stops', 'Firms pay lower costs to start a business', 'Taxes are collected more fully', 'The government spends more on teachers'],
         'Money meant for schools and roads is lost, and what is built costs more and is worse. Honest firms are put off investing because they cannot be sure of being treated fairly. Tax is avoided by those who can pay for it.')
    T.mc(DV, (1680, 'human capital vs physical capital in development strategy'), 'AQA 2024 P2 Q08 (MCQ shape)', 'A country borrows to build ten modern hospitals, but five stay closed for years. What is the most likely reason?', 'There are too few trained doctors and nurses', ['Hospitals are a demerit good', 'The hospitals were paid for by borrowing', 'The population is too healthy', 'There is excess demand for health workers abroad only'],
         'Physical capital is of little use without human capital to work with it. Training a doctor takes much longer than putting up a building. This is one reason why aid projects sometimes disappoint, and why spending on education is part of most development plans.')
    T.mc(DV, (1660, 'market-based strategy; the two groups are confused in 2025 P2 Q14'), 'AQA 2025 P2 Q14 (MCQ shape)', 'Which one of the following is a market-based strategy for development?', 'Lowering tariffs and opening the economy to foreign firms', ['Building state-owned steel works', 'Fixing low prices for basic foods', 'Giving subsidies to new manufacturers', 'Protecting new industries with import quotas'],
         'Market-based strategies rely on trade, competition and private investment: lower trade barriers, privatisation, fewer controls, a floating currency. The others are interventionist. Many successful countries, such as South Korea, used a mixture. Weak answers in 2025 could not tell the two apart.')
    T.mc(DV, (1670, 'aid: a benefit with a condition; aid or trade is untested'), 'Spec 4.2.6.5 (MCQ shape)', 'Free food is sent to a poor country every year, including years when harvests are good. What harm might this do?', 'It lowers prices, so local farmers grow less', ['It increases the country\'s imports of machines', 'It lowers the price of land in the country that gives it', 'It makes the country\'s exports too cheap', 'It raises food prices for families in cities'],
         'In a famine food aid saves lives. If it goes on when it is not needed, it adds to supply and pushes the price down, so farmers earn less and have less reason to plant. The country becomes more dependent. Money, or food bought locally, may do less harm.')
    T.mc(DV, (1630, 'microfinance'), 'Spec 4.2.6.5 (MCQ shape)', 'What is the main aim of microfinance?', 'To give small loans to people whom banks will not serve', ['To help large firms to borrow abroad', 'To lend to governments that cannot repay their debts', 'To make sure that inflation stays low', 'To pay for large projects such as dams'],
         'Someone with no property or bank record can borrow a small sum to buy a sewing machine or stock for a stall. It may raise incomes and give women in particular more control. Interest rates can be high, and small loans alone seldom change a whole economy.')
    T.num(DV, (1690, 'doubling through growth per head: population matters'), 'AQA 2024 P2 Q05 (MCQ shape)', 'A country\'s real GDP grows by 45% in ten years. Its population grows by 32% in the same period.\n\nTo one decimal place, what is the change in real GDP per head?', (F(145, 132) - 1) * 100, [13, F(-90, 10), F(45, 32) * 10, 77, F(45)], s1p,
          '1.45 ÷ 1.32 = 1.0985, a rise of 9.8% in ten years, or less than 1% a year. Subtracting gives 13.0%, which is too high. Fast population growth is one reason why countries with rapid growth in total output may still develop slowly.')
    T.num(DV, (1920, 'aid received net of debt service and falling terms of trade: three flows in different units, a synthesis beyond any data item set'), 'AQA 2024 P2 Q05 (MCQ shape)', 'In a year a poor country receives $900 million in aid and pays $520 million in interest on its foreign debts. It exports 400 000 tonnes of coffee, and the price falls from $4 000 to $3 100 a tonne. The amount exported does not change.\n\nWhat is the combined effect of aid, interest and the fall in price on the money it receives from abroad, compared with a year with none of the three?', 20, [380, 740, -340, 540, -140], lambda v: ('A gain of $%s million' if v > 0 else 'A loss of $%s million') % num(abs(v)),
          'Aid adds $900 million and interest takes away $520 million. The fall in price costs 400 000 × $900 = $360 million. In total: 900 − 520 − 360 = +$20 million. Almost all of the aid is cancelled by debt and by lower prices, which is why some argue that fair trade and debt relief would help more than aid.')

    # =============================== EXTRACT A PAIRS ===============================
    UKT = 'Source: ONS, Pink Book 2026'

    f = chart('UK trade balances in 2025 (£ billion)', ['Goods', 'Services'], [('Balance', [F(-234), F(195)])], '£ billion', kind='bar', ymin=-250, fmt_=lambda v: ('−' if v < 0 else '') + '%d' % abs(v), show=[(0, i) for i in range(2)], source=UKT)
    T.pair(BP, (1720, '01 a ratio in the form asked (2024 P2 Q1: many failed on form); 02 real UK data on competitiveness by sector'), 'AQA 2024 P2 Q01–Q02 (shape)', 'A nation of service sellers',
           [table('Table 1: UK exports, imports and current account (£ billion)', ['Year', 'Exports', 'Imports', 'Current account'], [['2024', '882.3', '903.5', '−84.3'], ['2025', '913.2', '952.7', '−91.6']], source=UKT)], f,
           'The current account deficit in 2025 was 3.0% of GDP. Using the data in Extract A (Table 1), calculate the value of UK GDP in 2025. Give your answer to the nearest £ billion.',
           calc2('£3 053 billion', '91.6 ÷ 0.030 = £3 053.3 billion', 'the right method with a slip in rounding, or no units'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the UK may have a comparative advantage in services and not in goods.',
           ['A country has a comparative advantage in what it can produce at a lower opportunity cost than others, and tends to export it',
            'Figure 1: the UK had a surplus of £195 billion in services and a deficit of £234 billion in goods',
            'So other countries buy far more services from the UK than it buys from them, for example in finance, law and education',
            'The UK relies on others for goods such as cars, clothes and electronics',
            'Table 1: total exports were £913.2 billion, so the surplus in services pays for most of the deficit in goods',
            'Good answers note that balances also reflect the exchange rate, incomes and trade barriers, not only comparative advantage'],
           'Real data: ONS, United Kingdom Balance of Payments, The Pink Book: 2026 (30 October 2026), including precious metals, checked 23 Dec 2026. Later releases revise these figures a little.')
    f = chart('Value of the Danish and Norwegian krone in euros, 2019 to 2025 (index, 2019 = 100)', [2019, 2020, 2021, 2022, 2023, 2024, 2025], [('Norway (floating)', [F(x, 10) for x in (1000, 916, 969, 973, 862, 846, 839)]), ('Denmark (fixed to the euro)', [F(x, 10) for x in (1000, 1000, 1003, 1001, 1002, 1001, 999)])], 'Index (2019 = 100)', ymin=70, fmt_=lambda v: '%.1f' % v, show=[(0, 3)], source='Source: US Federal Reserve')
    T.pair(XR, (1900, '01 a % change between two years that are not the base, with a sign; 02 the 2025 P2 Q2 task, where data were quoted but not linked to managing the rate'), 'AQA 2025 P2 Q01–Q02', 'Steady as she goes',
           [table('Table 1: Denmark and Norway', ['Country', 'Consumer prices, 2025 (2019 = 100)', 'Inflation, 2023 (%)'], [['Denmark', '117.5', '3.3'], ['Norway', '124.3', '5.5']], source='Source: World Bank. Denmark\'s central bank changes its interest rate and buys or sells kroner to keep the krone close to 7.46 to the euro')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the value of the Norwegian krone against the euro between 2022 and 2025. Give your answer to one decimal place.',
           calc2(chg(F(973), F(839)), '(83.9 − 97.3) ÷ 97.3 × 100 = %s%%' % fmt(pct(F(973), F(839)), 2, True), 'the right method with a slip in rounding, or without a minus sign or the word depreciation; −13.4% (a fall of 13.4 points) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that Denmark may have gained from managing its exchange rate.',
           ['With a managed rate the central bank uses interest rates and buys and sells currency to limit changes in its value',
            'Figure 1: the Danish krone stayed between 99.9 and 100.3, while the Norwegian krone lost about 16% of its value by 2025',
            'A falling currency makes imports dearer. Table 1: prices rose by 17.5% in Denmark and by 24.3% in Norway from 2019 to 2025',
            'In 2023, when the Norwegian krone fell from 97.3 to 86.2, inflation was 5.5% in Norway against 3.3% in Denmark',
            'A steady rate also lets firms plan: exporters and foreign investors know what sales in euros will be worth',
            'Good answers link each figure to stability, and note that Norway kept control of its own interest rate and that other differences, such as Norway\'s oil, also matter'],
           'Real data, checked 24 Dec 2026: Federal Reserve yearly average exchange rates (each krone against the dollar, turned into euros); World Bank consumer price index.')
    UNH = 'Source: UNDP, Human Development Report 2026'
    f = chart('Real income per head and average years of schooling in Guyana, 2019 to 2025 (index, 2019 = 100)', [2019, 2020, 2021, 2022, 2023, 2024, 2025], [('Real income per head', [100, 144, 171, 277, 368, 525, 597]), ('Years of schooling', [100, 101, 102, 103, 103, 103, 103])], 'Index (2019 = 100)', ymin=0, fmt_=lambda v: '%d' % v, source=UNH)
    T.pair(DV, (1730, '01 a value from an index; 02 growth without development, a distinction weaker answers missed in 2025 P2 Q14'), 'AQA 2024 P2 Q05–Q06', 'Six times as rich',
           [table('Table 1: Human development in Guyana', ['Year', 'Life expectancy (years)', 'Expected schooling (years)', 'HDI'], [['2019', '69.1', '12.9', '0.700'], ['2025', '70.4', '11.8', '0.778']], source=UNH + '. Guyana began to export oil at the end of 2019. Expected schooling: years a child starting school can expect')], f,
           'Real income per head in Guyana was $10 734 in 2019. Using the data in Extract A (Figure 1), calculate real income per head in 2025. Give your answer to the nearest dollar.',
           calc2('$64 082', '10 734 × 597 ÷ 100 = $64 082', 'the right method with one slip, or no $ sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that economic growth may not have led to much economic development in Guyana.',
           ['Development means a broad improvement in people\'s lives, including health and education, and not only higher output',
            'Figure 1: real income per head rose to almost six times its 2019 level in six years, but average years of schooling by only 3%',
            'Table 1: life expectancy rose by just 1.3 years, from 69.1 to 70.4',
            'The schooling a child can expect fell from 12.9 to 11.8 years',
            'The HDI did rise, from 0.700 to 0.778, but income is one of its three parts, so much of the rise simply reflects oil',
            'Good answers explain why health and schooling matter, and may add that they take years to respond, or that much oil income goes to foreign firms or the state'],
           'Real data, checked 24 Dec 2026: UNDP Human Development Report 2026 (income per head is gross national income at PPP, 2021 prices).')
    f = chart('World exports of goods and services (% of world GDP)', [1993, 1998, 2003, 2008, 2013, 2018, 2023], [('Exports', [F(x, 10) for x in (189, 218, 239, 307, 300, 289, 291)])], '% of world GDP', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 0), (0, 3), (0, 6)], source='Source: World Bank')
    T.pair(GL, (1910, '01 two percentage changes off different bases and the gap between them: 2025 P2 Q5; 02 must see that trade stopped growing relative to GDP, a second-order reading'), 'AQA 2025 P2 Q05–Q06', 'Has globalisation peaked?',
           [table('Table 1: Exports and money sent home by people working abroad', ['Year', 'China: exports (% of GDP)', 'USA: exports (% of GDP)', 'Money sent home (% of world GDP)'], [['2008', '32.1', '12.4', '0.65'], ['2023', '19.4', '11.1', '0.77']], source='Source: World Bank')], f,
           'Using the data in Extract A (Figure 1), calculate the difference between the percentage change in exports as a share of world GDP from 1993 to 2008 and the percentage change from 2008 to 2023. Give your answer to one decimal place.',
           calc2(fmt(safe((F(307, 189) - F(291, 307)) * 100, 1), 1) + ' percentage points', '1993 to 2008: 30.7 ÷ 18.9 = +%s%%; 2008 to 2023: 29.1 ÷ 30.7 = −%s%%; the difference is %s percentage points' % (fmt((F(307, 189) - 1) * 100, 2), fmt((1 - F(291, 307)) * 100, 2), fmt((F(307, 189) - F(291, 307)) * 100, 2)), 'one of the two percentage changes right'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that globalisation may have slowed down since 2008.',
           ['Globalisation means that economies become more closely linked through trade, investment, migration and information',
            'Figure 1: exports rose from 18.9% to 30.7% of world GDP between 1993 and 2008, faster than output',
            'They then stopped rising and were 29.1% in 2023, so trade has grown slightly more slowly than output for fifteen years',
            'Table 1: in China exports fell from 32.1% to 19.4% of GDP, as more of its output is sold at home. In the USA they fell from 12.4% to 11.1%',
            'Possible causes are tariffs, higher transport costs and firms moving supply chains closer to home',
            'Good answers note that money sent home by migrants rose from 0.65% to 0.77% of world GDP: some links are still growing, so "slowed down" depends on the measure'],
           'Real data, checked 24 Dec 2026: World Bank, World Development Indicators (exports of goods and services, and remittances received, as % of GDP).')
    assert round(float(F(214, 158) * 100 - 100), 2) == 35.44 and round(float(F(209, 141) * 100 - 100), 2) == 48.23

    # =============================== NINE-MARKERS ===============================
    T.nine(TR, (1770, 'tariff diagram: Nov 2020 mean 6.68 of 9; the areas are where marks are lost (2025 P3 Q25, 5%)'), 'AQA 2022 P2 Q07', 'The washing machine tariff',
           """In January 2018 the United States put a tariff of 20% to 50% on imported washing machines. American makers had complained for years about cheap machines from South Korea. Within months the price of a new washing machine had gone up by about 12%, or almost $90. Tumble dryers, which are usually bought together with them, went up as well. Two Korean firms opened factories in the United States, and an American one took on more staff. Researchers put the total at about 1,800 new jobs. They also worked out that shoppers were paying about $1.5 billion a year more, far more than the government collected in tax.""",
           'the price of a new washing machine had gone up by about 12%', 'With the help of a diagram, explain the likely effects of a tariff on producers, consumers and the government.',
           'tariff diagram: world supply shifts up from Pw to Pw + tariff; domestic output rises from Q1 to Q2, demand falls from Q4 to Q3, and imports shrink from Q4 − Q1 to Q3 − Q2',
           ['A tariff is a tax on imports; it raises the price from the world price to the world price plus the tariff (diagram)',
            'Consumers pay more and buy less, so consumer surplus falls ([[$1.5 billion a year more]])',
            'Domestic producers sell more at a higher price; producer surplus and employment rise ([[1,800 new jobs]])',
            'Imports fall from both sides: less demand and more home supply',
            'The government gains revenue: the tariff multiplied by the remaining imports',
            'Net welfare loss: two triangles, one from less efficient production at home and one from lost consumption',
            'The cost for each job is very high: 1.5 billion ÷ 1,800 is over $800,000',
            'Good answers use the labels on the diagram to show each effect'],
           real='Checked 24 Dec 2026: A. Flaaen, A. Hortaçsu and F. Tintelnot, "The Production Relocation and Price Effects of US Trade Policy: The Case of Washing Machines".',
           facts='the American Economic Review, 2020')
    T.nine(XR, (1780, 'both AD and SRAS from a depreciation: 2024 P2 Q3'), 'AQA 2024 P2 Q03', 'The weak yen',
           """Between 2021 and 2024 the Japanese yen lost more than a quarter of its value against the US dollar. Foreign visitors suddenly found Japan cheap, and a record 37 million of them came in 2024. Car makers reported their best profits ever. But Japan buys almost all of its oil and gas and most of the wheat for its bread from abroad, and much of it is paid for in dollars. Electricity, bread and coffee became dearer. In 2023 consumer prices rose by more than 3%, the fastest for more than thirty years. In the spring of 2024 the large firms agreed to the biggest pay rises since 1991.""",
           'the Japanese yen lost more than a quarter of its value against the US dollar', "With the help of a diagram, explain how a fall in a country's exchange rate may affect its rate of inflation.",
           'AD shifts right from AD1 to AD2 and SRAS shifts left from SRAS1 to SRAS2: the price level rises from P1 to P2 (one shift explained well is enough for a good mark)',
           ['A depreciation makes exports cheaper abroad and imports dearer at home',
            'Cost-push: imported materials and energy cost more, so SRAS shifts left ([[almost all of its oil and gas]])',
            'Finished imports in the shops also cost more, which raises the price index directly',
            'Demand-pull: exports and tourism rise, so net exports and AD rise ([[a record 37 million of them]])',
            'If the economy is near capacity, the rise in AD adds more to prices',
            'Workers may ask for higher pay to keep up, which adds a second round ([[the biggest pay rises since 1991]])',
            'World prices of energy rose in 2022 as well, so the currency was not the only cause',
            'Good answers link the price of the currency to costs and to demand separately, and then to the diagram'],
           real='Checked 24 Dec 2026: 109.8 yen to the dollar in 2021 and 151.5 in 2024 (yearly averages) and the rise in prices, World Bank data; 36.8 million visitors in 2024, Japan National Tourism Organization as reported by Al Jazeera; Japan grows about 15% of its wheat (Japan Times). The profits of the car makers, the source of its energy and the pay rises of 2024 are from general knowledge.',
           facts='the World Bank and the Japan National Tourism Organization')
    T.nine(GL, (1740, 'FDI to employment: 2025 P2 Q7, with hot money the documented confusion'), 'AQA 2025 P2 Q07', 'Phones from Viet Nam',
           """Samsung, the South Korean electronics company, opened its first phone factory in Viet Nam in 2009, in a province north of Hanoi where most people grew rice. It has since built several more. Around half of the Samsung phones sold in the world are now made there, and the company employs tens of thousands of people in the country. Many suppliers have followed it: in 2014 only 25 of them were Vietnamese firms, and by 2025 there were 257. New roads, shops and flats have been built around the plants. In 2022 the company opened a research centre in Hanoi that had cost $220 million. Its products make up more than a tenth of all Viet Nam's exports.""",
           'Many suppliers have followed it', "With the help of a diagram, explain how foreign direct investment may increase a country's employment and output.",
           'AD shifts right (investment and exports) and LRAS shifts right: real output rises from Y1 to Y2; or the demand for labour shifts right',
           ['FDI is investment that gives a foreign firm lasting control of a business abroad, such as building a factory. It is not short-term money seeking higher interest',
            "AD: investment spending on the plants, then exports of phones, so real output rises (diagram) ([[more than a tenth of all Viet Nam's exports]])",
            'Demand for labour is derived from the demand for the product ([[tens of thousands of people]])',
            'Multiplier: suppliers and services grow ([[New roads, shops and flats]])',
            'LRAS: more capital, new technology and better skills ([[a research centre in Hanoi]])',
            'Workers move from farming, where they produce little, to work that produces more ([[most people grew rice]])',
            'Good answers explain both the first jobs and those created elsewhere'],
           real='Checked 24 Dec 2026 (Seasia): the share of phones made in Viet Nam (45% to 50%), the factory of 2009, the research centre, the suppliers and exports of $57 billion out of $475 billion in 2025. The number of workers is from general knowledge, rounded.',
           facts='press reports on Samsung, 2025 and 2026')
    T.nine(BP, (1750, 'expenditure-reducing policy, muddled with switching in 2022 P2 Q9'), 'AQA 2022 P2 Q09 (9-mark shape)', 'Greece stops importing',
           """Greece had a deficit on its current account of about 15% of GDP in 2008. Two years later nobody would lend to its government, and the country had to accept a rescue with hard conditions. VAT went up from 19% to 23% within a few months. The pay of everyone who worked for the state was cut, and so were pensions. By 2012 Greeks were buying about 80% fewer new cars than before the crisis, almost all of which would have come from abroad. In 2013 the current account was close to balance. But thousands of shops and restaurants had closed, and more than a quarter of workers had no job.""",
           'VAT went up from 19% to 23% within a few months', 'With the help of a diagram, explain how expenditure-reducing policies may improve the current account of the balance of payments.',
           'AD shifts left from AD1 to AD2: real income falls from Y1 to Y2, so spending on imports falls; lower inflation also helps competitiveness',
           ['Expenditure-reducing policies cut total spending in the economy: higher taxes, lower government spending, higher interest rates',
            'Higher VAT and lower pay reduce real disposable income, so consumption falls ([[The pay of everyone who worked for the state was cut]])',
            'AD shifts left (diagram) and incomes fall',
            'Part of the lost spending was on imports, so imports fall ([[about 80% fewer new cars]]) and the deficit narrows',
            'Lower inflation or lower wages may make exports more competitive, and firms with weak sales at home may try harder to export',
            'The cost: home producers lose too ([[thousands of shops and restaurants had closed]]), so output and jobs fall',
            'Good answers separate this from expenditure switching, such as tariffs or devaluation, which Greece could not use inside the euro and the EU'],
           real='Checked 24 Dec 2026: the current account was −14.9% of GDP in 2008 and +0.7% in 2013 (Bank of Greece figures in a paper by Eurobank, 2014). VAT, the fall in car sales (about 280,000 in 2007, under 60,000 in 2012) and unemployment of about 27% are from general knowledge, rounded.',
           facts='the Bank of Greece and press reports')
    T.nine(DV, (1760, 'aid or investment to LRAS with a developing country setting'), 'AQA 2022 P2 Q03 (shape)', 'What Bangladesh did for its girls',
           """Bangladesh was one of the poorest countries in the world when it became independent in 1971. From 1994 its government paid a small sum to every girl in the countryside who stayed at secondary school and did not marry before she was eighteen. The number of girls in these schools soon passed the number of boys. Clean water and vaccines, many of them paid for by charities, saved the lives of small children. People now live for about 75 years, against about 56 in 1990. Millions of young women work in clothing factories, which earn more than four fifths of the money from exports.""",
           'The number of girls in these schools soon passed the number of boys', "With the help of a diagram, explain how better health and education may raise a developing country's rate of economic growth.",
           'PPF shifts outwards, or LRAS shifts right from LRAS1 to LRAS2, showing higher potential output',
           ['Health and education add to human capital: the skills and strength of the labour force',
            'More schooling raises output per worker later and lets people learn new methods',
            'Better health means more days worked and a longer working life ([[about 75 years]])',
            'More women in paid work raises the quantity of labour ([[Millions of young women work in clothing factories]])',
            'Diagram: potential output rises (PPF outwards or LRAS right)',
            'Educated girls tend to marry later and to have fewer children ([[did not marry before she was eighteen]]), so income per head rises faster',
            'A better-educated labour force attracts investment and earns foreign currency through exports',
            'Good answers explain the link to productive potential and do not only describe a better life'],
           real='Checked 24 Dec 2026: the payments to girls from 1994 and their conditions are from the World Bank; life expectancy (55.8 years in 1990, 74.9 in 2024) is from the United Nations Development Programme; clothing was 84% of exports in 2022/23 (Economics Observatory). Clean water, vaccines and the numbers of girls and boys at school are from general knowledge.',
           facts='the World Bank')

    # =============================== ESSAYS ===============================
    T.essay(GL, (1880, '15 on causes, where features were given instead in 2023; 25 on multinationals in poorer countries needs both sides and a judgement by type of country'), 'AQA 2023 P2 Q09 and 2024 P2 Q08', ('09', '10'),
            'In 1980 a phone call from London to Delhi cost more than a day\'s pay for most people, and China exported less than Belgium. Today the call is free, and the largest companies in the world make their products in dozens of countries. Some developing countries compete to attract them with tax holidays and free land. Others complain that the profits leave as fast as the ships.',
            'Explain the main causes of globalisation.',
            ['Define globalisation: closer links between economies through trade, capital, labour, technology and information',
             'Transport: containers, larger ships and cheap air freight cut the cost of distance',
             'Communications: the internet lets firms manage supply chains and sell services across the world',
             'Trade liberalisation: tariffs cut through GATT and the WTO; trade blocs such as the Single Market',
             'Freer movement of capital: fewer controls, so firms and investors can move money',
             'Political change: the opening of China, India and eastern Europe added over a billion workers to the world economy',
             'Multinationals looking for lower costs, new markets and economies of scale',
             'Good answers explain how each cause led to closer links, and do not describe effects or features of globalisation'],
            'Evaluate the view that multinational companies benefit the developing countries in which they invest.',
            ['Definitions: multinational company, FDI, development (wider than growth)',
                  'For: jobs and training, often at better pay than local firms; investment raises AD and LRAS (diagram)',
                  'Technology and management methods spread to local suppliers',
                  'Exports and foreign currency; tax revenue for schools and health',
                  'Competition makes local firms more efficient',
                  'Against: profits sent home, so GNI rises by less than GDP; transfer pricing and tax holidays reduce revenue',
                  'Local firms may be pushed out; monopoly power in product and labour markets',
                  'Low pay and weak safety or environmental rules; a race to the bottom between countries',
                  'Factories may import most parts and leave when costs rise elsewhere',
                  'Extraction of oil or minerals employs few people and can support corrupt governments',
                  'What it depends on: the industry, the strength of institutions, the terms agreed, links with local firms, the skills of the workforce',
                  'Examples: Samsung in Viet Nam, with about 90,000 workers, many suppliers and a research centre; Shell in southern Nigeria, with oil spills and little local benefit; Ireland, once much poorer than the UK, which used foreign firms and good schools to catch up',
                  'Evaluation: likely to help where the government can tax, regulate and educate; the company alone does not bring development',
                  'An overall assessment of whether multinational companies benefit the developing countries in which they invest'],
            'General knowledge examples; no live figures are used.')
    T.essay(TR, (1890, '15 on quotas, export subsidies and customs unions: untested spec points; 25 protectionism with a word ("never") to challenge'), 'AQA 2022 P2 Q14 (shape)', ('11', '12'),
            'For fifty years after 1945 governments cut tariffs, and world trade grew faster than output almost every year. In the 2020s the direction changed. The United States raised its tariffs to the highest level since the 1930s, the European Union put duties on Chinese electric cars, and many countries now pay their own firms to make chips, steel and batteries. The UK, outside the EU customs union since 2021, scrapped its tariffs on more than a hundred goods in 2026.',
            'Explain how countries can restrict or influence international trade by means other than tariffs.',
            ['Quotas: a limit on the quantity of imports; price rises, home output rises, and the extra revenue goes to those with licences (diagram)',
             'Export subsidies: help home firms sell abroad below cost; lower world prices and may raise home prices',
             'Subsidies to home producers: lower costs and so replace imports',
             'Non-tariff barriers: rules on safety, labels and health, and slow customs checks',
             'Government buying from home firms only',
             'Exchange rate policy: holding the currency down makes exports cheaper',
             'Customs unions and the Single Market: free trade inside with a common barrier outside; trade creation and trade diversion',
             'Embargoes and export controls for political reasons',
             'Good answers explain the effect on price, home output and imports, and do not spend time on tariffs'],
            'Assess the view that protectionism never improves the economic performance of a country.',
            ['Definitions: protectionism, comparative advantage, economic performance (growth, jobs, inflation, trade balance)',
                  'For the view: tariffs raise prices and cause a welfare loss (diagram); consumers lose more than producers gain',
                  'Less competition means less efficiency and innovation; firms spend effort on lobbying',
                  'Dearer inputs harm other industries and exports; retaliation reduces world trade',
                  'Specialisation by comparative advantage raises world output; examples of fast growth through exports',
                  'Against: infant industries may need time to reach economies of scale; South Korea and Taiwan protected some industries while they exported',
                  'Dumping at prices below cost can destroy an industry that would be competitive in fair conditions',
                  'Strategic goods: energy, medicines and chips; the cost of dependence was seen in recent crises',
                  'Sudden loss of an industry causes structural unemployment in one region; protection may buy time to adjust',
                  'Tariffs can raise revenue in poor countries with few other taxes',
                  'Large countries may push down the world price of what they import',
                  'Conditions: temporary, well targeted, no retaliation: rarely all met in practice',
                  'Evaluation: usually harmful, especially when broad and lasting, but "never" is too strong; other policies such as training or subsidies often reach the same aim at a lower cost',
                  'Examples: US tariffs on washing machines in 2018, which cost shoppers over $800,000 for each job; South Korea, which protected its young industries but made them export; the tariffs of the 1930s, after which world trade collapsed',
                  'An overall assessment of whether protectionism never improves the performance of a country'],
            'Checked 23 Dec 2026: the October 2026 Budget scrapped tariffs on more than 100 goods (Which?).')
    T.essay(BP, (1930, '15 on the parts of the balance of payments (2023 P3 Q21: 32%); 25 on surpluses and global imbalances: untested, and most prepared answers are about deficits'), 'Spec 4.2.6.3 (essay shape)', ('13', '14'),
            'In 2025 the United Kingdom had a current account deficit of £91.6 billion, 3.0% of its GDP. Germany and China sold far more to the world than they bought. Newspapers usually describe a surplus as good news and a deficit as bad news. Many economists think that this is too simple, and that some of the world\'s problems come from countries that save too much and spend too little.',
            'Explain the main components of the balance of payments and how they are linked.',
            ['Balance of payments: a record of all transactions between residents and the rest of the world',
             'Current account: trade in goods, trade in services, primary income (profits, interest, dividends, wages) and secondary income (transfers such as aid)',
             'Capital account: small items, such as transfers of ownership of land rights and patents',
             'Financial account: direct investment, portfolio investment, other flows such as bank deposits, and changes in reserves',
             'They must balance: a current account deficit is matched by a net inflow on the other accounts',
             'Link over time: selling assets to foreigners pays for a deficit now but leads to outflows of primary income later',
             'UK example: deficit in goods, surplus in services, financed by inflows of investment',
             'Good answers place examples in the right account: buying shares is financial, the dividend is primary income'],
            'Evaluate the view that a large and lasting current account surplus is good for an economy.',
            ['Definitions: current account surplus; "lasting" and "large". Context: Germany and China',
                  'For: export demand raises AD, output and jobs; a sign of competitiveness',
                  'The country builds up assets abroad, which bring in future income, useful for an ageing population',
                  'Large reserves protect the currency; no dependence on foreign lenders',
                  'Against: people consume less than they produce; living standards today are lower than they could be',
                  'A surplus may show weak home demand or low investment, not strength: German infrastructure was neglected for years',
                  'Dependence on foreign demand: a world recession or tariffs hit hard',
                  'A floating currency will tend to rise, which hurts exporters; holding it down means buying foreign assets and may cause inflation',
                  'Dutch disease where the surplus comes from oil or gas',
                  "Effects on others: one country's surplus is another's deficit; global imbalances led to large debts before 2008 and to protectionism since",
                  'It depends on the cause (high productivity or weak spending), on what is done with the savings and on the age of the population',
                  'Norway: oil income saved in a fund for later generations: a sensible surplus',
                  'Evaluation: a moderate surplus from strong exports is helpful; a very large, permanent one usually points to too little spending at home',
                  'Examples: Germany, with surpluses of about 6% to 8% of GDP for years but worn-out railways and bridges; Norway, which saves its oil income for the future; Japan, whose surpluses did not prevent thirty years of slow growth; China, whose surplus has led to tariffs in the USA and the EU',
                  'An overall assessment of whether a large and lasting surplus is good for an economy'],
            'UK figures: ONS, Pink Book 2026 (2025 current account −£91.6 billion, 3.0% of GDP), checked 23 Dec 2026.')

    # =============================== CONTEXTS ===============================
    y8 = list(range(2018, 2026))
    f1 = chart('ECB interest rate (end of year) and inflation in Lithuania, 2018 to 2025 (%)', y8, [('ECB interest rate', [F(x, 100) for x in (0, 0, 0, 0, 250, 450, 315, 215)]), ('Inflation in Lithuania', [F(x, 10) for x in (27, 23, 12, 47, 197, 91, 7, 38)])], '%', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 4), (1, 2), (1, 4)], half=True, source='World Bank; European Central Bank')
    f2 = chart('Inflation in 2022 in six euro area members (%)', ['France', 'Germany', 'Spain', 'Latvia', 'Estonia', 'Lithuania'], [('Inflation', [F(x, 10) for x in (52, 69, 84, 173, 194, 197)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, fig=2, half=True, source='World Bank')
    T.context(XR, (1940, '04 is the currency union essay with the lowest mean of any 25 (9.52, Nov 2020), here with extracts; 01 needs a real rate for two years and then the change'), 'Nov 2020 P2 Q14 with 2025 P2 Q01–Q04', 'Lithuania in the euro', [f1, f2],
              ('Why Lithuania joined', ["Lithuania, a country of fewer than three million people, gave up its own currency, the litas, and joined the euro in January 2015. The change was smaller than it looked. The litas had been fixed to the euro since 2002, so the country already followed the European Central Bank (ECB) without having any say in its decisions. Supporters of membership argued that a full member would keep the advantages of a fixed rate and gain a seat at the table.",
                                    "Most of Lithuania's exports go to other European countries, and many are priced in euros. Membership ended the cost of changing money and the fear that the fixed rate might one day be abandoned. Prices became easier to compare with those in Latvia, Estonia and Germany. Because lenders no longer had to worry about a devaluation, the government and firms could borrow more cheaply, and foreign manufacturers could plan a new factory without having to guess the exchange rate.",
                                    "Many households had feared that shops would use the change to raise prices. Ten years later average prices were about 50% higher than in 2015, but average pay had grown faster, and what a typical wage could buy had risen by around 70%. Economists disagree about how much of this was due to the euro. Poland, which kept its own currency, also grew quickly."]),
              ('One interest rate for all', ["The costs of membership became clear in 2022. Russia's invasion of Ukraine pushed up the prices of gas, electricity and food across Europe, but the Baltic states, which are small, open and used a lot of imported energy, were hit hardest. Inflation in Lithuania was almost four times the rate in France. A central bank in Vilnius might have raised interest rates earlier and faster. The ECB sets one rate for the average of the whole euro area, and Lithuania makes up less than 1% of its output.",
                                             "Critics of the euro add that a member cannot let its currency fall when its costs have risen faster than those of its competitors. It has to wait until pay grows more slowly than elsewhere, or until each worker produces more. Greece shows how painful this can be. After its debt crisis the country could not devalue, and more than a quarter of its workers were unemployed in 2013.",
                                             "Governments also have less freedom to spend in a slump, since members are expected to keep budget deficits below 3% of GDP, and the euro area has no large common budget that moves money to regions in trouble, as the United States does. Even so, countries are still joining. Bulgaria became the twenty-first member in January 2026. Sweden, Poland and the Czech Republic have stayed out, and there is little sign that their voters want to change their minds."]),
              'Using the data in Extract A (Figure 1), calculate the change in the real interest rate in Lithuania between 2020 and 2022. Give your answer in percentage points to one decimal place.',
              calc2('−16.0 percentage points (a fall of 16.0)', '2020: 0 − 1.2 = −1.2%; 2022: 2.5 − 19.7 = −17.2%; −17.2 − (−1.2) = −16.0 percentage points', 'one of the two real interest rates correct (−1.2% or −17.2%), or the right method with a slip'),
              'Explain how the data in Extract A show that the ECB\'s interest rate may not have suited Lithuania\'s economy.',
              ['In a currency union one central bank sets one interest rate for all members',
               'Figure 1: inflation in Lithuania reached 19.7% in 2022, when the ECB rate was only 2.5%',
               'So the real interest rate was about −17%, which encourages borrowing and spending when demand should be held back',
               'In 2021 inflation was already 4.7% while the rate was still zero',
               'Figure 2: inflation was far lower in the large members, 6.9% in Germany and 5.2% in France, and the ECB sets its rate for the average',
               'Good answers note that much of the inflation came from energy and food prices, which a higher rate would not have stopped, or that inflation was back to 0.7% by 2024'],
              ('B', 'without having to guess the exchange rate', 'With the help of a diagram, explain how joining a currency union may increase investment in a country.'),
              ['Diagram: AD shifts right as investment rises, and LRAS shifts right later: real output rises from Y1 to Y2; or a fall in the interest rate along an investment schedule',
               'Exchange rate risk disappears for trade inside the union, so future profits are easier to predict ([[B:the fear that the fixed rate might one day be abandoned]])',
               'Lower interest rates make more projects worthwhile ([[B:could borrow more cheaply]])',
               'Lower transaction costs and easier access to a large market raise expected sales ([[B:ended the cost of changing money]])',
               'Foreign direct investment is attracted from inside and outside the union ([[B:foreign manufacturers could plan a new factory]])',
               'More capital raises productivity and long-run growth',
               'Good answers explain why certainty matters to a firm that invests for ten or twenty years'],
              ('C', 'countries are still joining', 'Using the data in the extracts and your knowledge of economics, assess the view that the benefits to a small country of joining a currency union are greater than the costs.'),
              ['Definitions: currency union, single interest rate, monetary policy independence',
               'Benefits: no exchange rate risk or cost of changing money ([[B:ended the cost of changing money]]); more trade with other members',
               'Price transparency and competition; lower borrowing costs; FDI ([[B:could borrow more cheaply]])',
               'Protection from speculation against a small currency; credibility on inflation; a vote at the central bank ([[B:a seat at the table]])',
               'Costs: one interest rate for all ([[C:the average of the whole euro area]]): the real rate in Lithuania was about −17% in 2022 (Extract A)',
               'No devaluation: lost competitiveness can be regained only through low pay growth or productivity ([[C:cannot let its currency fall]])',
               'High unemployment during adjustment ([[C:more than a quarter of its workers were unemployed]])',
               'Limits on fiscal policy and no large common budget ([[C:below 3% of GDP]])',
               'Optimal currency area: benefits are larger if trade is high, cycles are similar, and labour and wages are flexible',
               'Lithuania had fixed its currency to the euro since 2002, so it gave up very little ([[B:without having any say in its decisions]]); a country with a floating rate gives up more',
               'What would have happened without the euro? Poland also grew quickly ([[B:which kept its own currency]]), so the gains may have other causes',
               'Time: benefits are steady and small, costs come in crises and are large',
               'Examples: Lithuania (2015) and Croatia (2023), small and open; Greece after 2010; Poland, Sweden and the Czech Republic outside the euro; Denmark, which keeps its krone but fixes it to the euro',
               'Evaluation: likely to be worth it for small, open economies with flexible labour markets and sound public finances; much less for large or very different economies',
               'An overall assessment of whether the benefits to a small country are greater than the costs'],
              'Checked 24 Dec 2026: inflation is the World Bank series for Lithuania; the interest rate is the ECB main refinancing rate at the end of each year; the rise in prices and in what wages can buy since 2015 is as reported by Lithuania\'s public broadcaster, LRT. Inflation in France is World Bank data; the litas peg of 2002 and the fall in borrowing costs are from LRT. The Greek unemployment figure is from general knowledge, rounded. Bulgaria joined on 1 January 2026.',
              facts='World Bank, European Central Bank and LRT')

    f1 = chart('Exports of goods from Ethiopia, 2021/22 to 2025/26 (US$ billion)', ['2021/22', '2022/23', '2023/24', '2024/25', '2025/26'], [('Exports', [F(x, 10) for x in (41, 36, 38, 83, 112)])], 'US$ billion', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, half=True, show=[(0, 2)], source='National Bank of Ethiopia, as reported in the press')
    f2 = chart('People in Ethiopia living on less than $3 a day (% of the population)', ['2016', '2025'], [('Extreme poverty', [F(33), F(42)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, half=True, source='World Bank')
    T.context(DV, (1910, '04 aid against trade: untested in the spec map, and 2025 P2 Q14 showed that few keep to development and not growth'), 'AQA 2022 P2 Q01–Q04 with 2025 P2 Q14', 'Trade and aid in Ethiopia', [f1, f2],
              ('An export boom', ["Ethiopia, with a population of about 130 million, is one of the largest and poorest countries in Africa. For years it earned very little from the rest of the world. That has changed quickly. In July 2024 the government stopped fixing the value of its currency, the birr, which within two months had lost about half of its value against the dollar. Exporters who had smuggled gold and coffee out of the country now had a reason to sell through official channels, and world prices of both products were high.",
                                 "In 2024/25 gold made up about 40% of exports of goods and coffee about 30%. Cut flowers, a trade that hardly existed in Ethiopia before 2000, made up another 7%. Flower farms near the capital supply the auctions in the Netherlands and employ tens of thousands of people, most of them women. A new airport, better roads and tax holidays helped to attract the foreign firms that own many of the farms.",
                                 "The boom has limits. Gold and coffee leave the country with little processing, and their prices are set abroad. A weaker birr has also made imported fuel, fertiliser and medicines dearer for people who export nothing. The World Bank reports that extreme poverty has risen since 2016, after a civil war in the north of the country, droughts and high inflation."]),
              ('Aid is cut', ["The United States gave Ethiopia about $1.3 billion in aid in 2024, more than any other country did. Much of it paid for food, medicines and health workers. In July 2025 the American aid agency, USAID, was closed. A new agreement signed that December was worth $1.6 billion, but over five years and mainly for health, and more than a quarter of the money is to come from Ethiopia itself. Other donors are cutting too. The UK plans to reduce its aid from 0.5% to 0.3% of national income by 2027, and aid from rich countries as a whole fell in 2025 by more than in any year on record.",
                             "Some economists see an opportunity. They argue that aid lets governments put off collecting taxes and fighting corruption, and that money which depends on voters in another country can disappear overnight. South Korea and Viet Nam, they say, did not become rich through aid, but by selling manufactured goods to the rest of the world.",
                             "Others reply that aid and trade do different jobs. Around 15 million Ethiopians depend on food aid, and a gold mine does not vaccinate children or train teachers unless the government can tax it. Rich countries often let in raw materials without a tariff but charge one on processed goods, which makes it harder for poor countries to move into more valuable work. Aid that pays for roads, power and schools may also be what makes later exports possible."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the value of Ethiopia\'s exports of goods between 2023/24 and 2025/26. Give your answer to one decimal place.',
              calc2(chg(38, 112), '(11.2 − 3.8) ÷ 3.8 × 100 = %s%%' % fmt(pct(F(38), F(112)), 2, True), 'the right method with a slip in rounding, or no % sign; 294.7 (the ratio, without subtracting 100) scores 1'),
              'Explain how the data in Extract A show that growth in exports may not have led to economic development in Ethiopia.',
              ['Development means a lasting improvement in living standards, including income, health and education',
               'Figure 1: exports of goods rose from $4.1 billion in 2021/22 to $11.2 billion in 2025/26',
               'Figure 2: the share of people living on less than $3 a day rose from 33% in 2016 to 42% in 2025',
               'So the income from exports has not reached many of the poorest: it may have gone to mine owners, foreign firms or the government',
               'More export income is not the same as a higher standard of living if it is not widely shared',
               'Good answers note a limit of the data: almost all of the rise in exports came after 2023/24, so any effect on poverty may still be to come, and poverty would perhaps have been higher without it'],
              ('B', 'helped to attract the foreign firms', "With the help of a diagram, explain how growth in exports may increase a developing country's national income."),
              ['Diagram: AD shifts right from AD1 to AD2 as X rises: real output rises from Y1 to Y2; LRAS may also shift right',
               'Exports are an injection into the circular flow and part of AD',
               'New jobs for workers who produced little before ([[B:employ tens of thousands of people]]), so there is little pressure on prices',
               'Multiplier: wages are spent in local markets',
               'Foreign currency pays for imports of machines and fuel, which raise capacity',
               'Infrastructure built for exports helps other firms ([[B:A new airport, better roads]])',
               'Specialisation and learning from foreign buyers raise productivity',
               'Leakages reduce the effect: profits go abroad and inputs are imported ([[B:foreign firms that own many of the farms]])',
               'Good answers separate national income from GDP when profits leave the country'],
              ('C', 'by selling manufactured goods', 'Using the data in the extracts and your knowledge of economics, evaluate the view that trade is more effective than aid in promoting economic development.'),
              ['Definitions: development (income, health, education, freedom) and growth; types of aid (emergency, project, tied; grants and loans)',
               'Context: Ethiopia\'s exports of goods almost trebled in two years, to $11.2 billion, but extreme poverty was higher in 2025 than in 2016 (Extract A)',
               'For trade: jobs and income that last, foreign currency, technology; no dependence on donors ([[C:can disappear overnight]])',
               'Trade gives governments a reason to build institutions and infrastructure, and profits and wages that can be taxed',
               'Limits of trade: gold and coffee are primary products with volatile prices ([[B:their prices are set abroad]]); tariffs rise with processing ([[C:charge one on processed goods]])',
               'Gains may go to foreign owners and a few regions ([[B:foreign firms that own many of the farms]]); water use and pollution from farms and mines',
               'For aid: pays for merit and public goods that markets do not supply ([[C:does not vaccinate children or train teachers]])',
               'Emergency aid saves lives when trade cannot ([[C:15 million Ethiopians depend on food aid]])',
               'Limits of aid: corruption, tied aid, waste, dependence, weaker tax systems ([[C:put off collecting taxes]])',
               'Government failure: both depend on the state. Export taxes and aid money can each be wasted or spent on war',
               'They work together: healthy, educated workers and roads are needed before exports can grow ([[C:what makes later exports possible]])',
               'Other factors: property rights, debt relief, peace, good government, geography',
               'Examples: South Korea and Viet Nam (manufactured exports; South Korea also received large American aid in the 1950s); Botswana (diamonds, spent on schools and roads); Nigeria (oil exports with little fall in poverty); vaccines paid for by Gavi since 2000',
               'Evaluation: aid matters most for the poorest countries and for health; trade is the stronger long-run engine if incomes are spread and taxed. The best aid helps a country to trade',
               'An overall assessment of whether trade is more effective than aid in promoting economic development'],
              'Checked 24 Dec 2026: exports of goods, their make-up, American aid in 2024 and the December 2025 agreement are as reported in the press; poverty is the World Bank\'s estimate (October 2026: 41.8% in 2024/25, falling to about 39% in 2025/26); the OECD reported that aid from its member countries fell by 23% in real terms in 2025. The population is from the World Bank; the birr fell from about 55 to about 112 to the dollar between July and September 2024 (Asharq Al-Awsat). The flower industry is from general knowledge.',
              facts='the National Bank of Ethiopia, the World Bank, the OECD and press reports')
