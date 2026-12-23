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
    return sketch([(S, 'Domestic supply'), (D, 'Domestic demand'), ([(0, 30), (92, 30)], 'World price'), ([(0, 45), (92, 45)], 'With tariff')], 'Quantity (millions)', 'Price ($)',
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
         'Containers cut the cost and time of sea transport, which made it worth producing far from customers. The other four are results. Other causes are cheaper communications, lower trade barriers and the opening up of China, India and eastern Europe.')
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
         'Switching policies persuade people at home and abroad to buy the country\'s goods in place of others: tariffs, quotas, devaluation, better competitiveness. Reducing policies cut total spending, and so spending on imports. The other four reduce demand. The two groups were often muddled in 2022.')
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
    T.mc(XR, (1700, 'currency union: one interest rate, listed as untested'), 'Nov 2020 P2 Q10 (MCQ shape)', 'A small member of a currency union is in recession, while the other members are growing fast with rising inflation. What problem does it face?', 'Interest rates for the whole union may be raised', ['Its currency will fall against those of the other members', 'Its exporters will have to change money at every border', 'It must leave the union until it has recovered', 'It will have to print more of the common currency'],
         'There is one interest rate, set for the union as a whole, and a small member has little influence on it. Nor can it devalue against its partners. It must rely on fiscal policy, on lower wages or on workers moving to other countries. In Nov 2020 the 25-mark essay on this had the lowest average of all.')
    T.mc(XR, (1620, 'benefit of a common currency'), 'Nov 2020 P2 Q10 (MCQ shape)', 'Which one of the following is a benefit to a firm when its country joins a currency union?', 'No exchange rate risk when it sells to other members', ['Lower corporation tax in every member state', 'No competition from firms in other member states', 'No need to follow the rules of the union', 'Protection from changes in world demand'],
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
         'Market-based strategies rely on trade, competition and private investment: lower trade barriers, privatisation, fewer controls, a floating currency. The other four are interventionist. Many successful countries, such as South Korea, used a mixture. Weak answers in 2025 could not tell the two apart.')
    T.mc(DV, (1670, 'aid: a benefit with a condition; aid or trade is untested'), 'Spec 4.2.6.5 (MCQ shape)', 'Free food is sent to a poor country every year, including years when harvests are good. What harm might this do?', 'It lowers prices, so local farmers grow less', ['It increases the country\'s imports of machines', 'It lowers the price of land in the country that gives it', 'It makes the country\'s exports too cheap', 'It raises food prices for families in cities'],
         'In a famine food aid saves lives. If it goes on when it is not needed, it adds to supply and pushes the price down, so farmers earn less and have less reason to plant. The country becomes more dependent. Money, or food bought locally, may do less harm.')
    T.mc(DV, (1630, 'microfinance'), 'Spec 4.2.6.5 (MCQ shape)', 'What is the main aim of microfinance?', 'To give small loans to people whom banks will not serve', ['To help large firms to borrow abroad', 'To lend to governments that cannot repay their debts', 'To make sure that inflation stays low', 'To pay for large projects such as dams'],
         'Someone with no property or bank record can borrow a small sum to buy a sewing machine or stock for a stall. It may raise incomes and give women in particular more control. Interest rates can be high, and small loans alone seldom change a whole economy.')
    T.num(DV, (1690, 'doubling through growth per head: population matters'), 'AQA 2024 P2 Q05 (MCQ shape)', 'A country\'s real GDP grows by 45% in ten years. Its population grows by 32% in the same period.\n\nTo one decimal place, what is the change in real GDP per head?', (F(145, 132) - 1) * 100, [13, F(-90, 10), F(45, 32) * 10, 77, F(45)], s1p,
          '1.45 ÷ 1.32 = 1.0985, a rise of 9.8% in ten years, or less than 1% a year. Subtracting gives 13.0%, which is too high. Fast population growth is one reason why countries with rapid growth in total output may still develop slowly.')
    T.num(DV, (1920, 'aid received net of debt service and falling terms of trade: three flows in different units, a synthesis beyond any data item set'), 'AQA 2024 P2 Q05 (MCQ shape)', 'In a year a poor country receives $900 million in aid and pays $520 million in interest on its foreign debts. It exports 400 000 tonnes of coffee, and the price falls from $4 000 to $3 100 a tonne. The amount exported does not change.\n\nWhat is the combined effect of aid, interest and the fall in price on the money it receives from abroad, compared with a year with none of the three?', 20, [380, 740, -340, 540, -140], lambda v: ('A gain of $%s million' if v > 0 else 'A loss of $%s million') % num(abs(v)),
          'Aid adds $900 million and interest takes away $520 million. The fall in price costs 400 000 × $900 = $360 million. In total: 900 − 520 − 360 = +$20 million. Almost all of the aid is cancelled by debt and by lower prices, which is why some argue that fair trade and debt relief would help more than aid.')

    # =============================== EXTRACT A PAIRS ===============================
    UKT = 'Source: House of Commons Library, 2026'

    f = chart('UK trade balances in 2025 (£ billion)', ['Goods', 'Services', 'With the EU', 'With others'], [('Balance', [F(-213), F(195), F(-96), F(57)])], '£ billion', kind='bar', ymin=-250, fmt_=lambda v: ('−' if v < 0 else '') + '%d' % abs(v), show=[(0, i) for i in range(4)], source=UKT)
    T.pair(BP, (1720, '01 a ratio in the form asked (2024 P2 Q1: many failed on form); 02 real UK data on competitiveness by sector'), 'AQA 2024 P2 Q01–Q02 (shape)', 'A nation of service sellers',
           [table('Table 1: UK exports, imports and current account (£ billion)', ['Year', 'Exports', 'Imports', 'Current account'], [['2024', '876.7', '893.9', '−80.7'], ['2025', '910.3', '928.5', '−70.5']], source=UKT)], f,
           'The current account deficit in 2025 was 2.3% of GDP. Using the data in Extract A (Table 1), calculate the value of UK GDP in 2025. Give your answer to the nearest £ billion.',
           calc2('£3 065 billion', '70.5 ÷ 0.023 = £3 065.2 billion', 'the right method with a slip in rounding, or no units'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the UK may have a comparative advantage in services and not in goods.',
           ['A country has a comparative advantage in what it can produce at a lower opportunity cost than others, and tends to export it',
            'Figure 1: the UK had a surplus of £195 billion in services and a deficit of £213 billion in goods',
            'So other countries buy far more services from the UK than it buys from them, for example in finance, law and education',
            'The UK relies on others for goods such as cars, clothes and electronics',
            'Table 1: total exports were £910.3 billion, so the surplus in services pays for most of the deficit in goods',
            'Good answers note that balances also reflect the exchange rate, incomes and trade barriers, not only comparative advantage'],
           'Real data: House of Commons Library briefing SN02815 (December 2026), excluding precious metals except for the EU split, checked 23 Dec 2026. The balances by partner and by type do not add to the same total for that reason.')
    f = chart('Value of two currencies in US dollars, 2020 to 2025 (index, 2020 = 100)', y6, [('Currency A (floating)', [F(x) for x in (100, 94, 81, 78, 84, 80)]), ('Currency B (managed)', [F(x) for x in (100, 101, 99, 102, 103, 104)])], 'Index (2020 = 100)', ymin=70, fmt_=lambda v: '%d' % v, show=[(0, 2)])
    T.pair(XR, (1900, '01 a % change between two years that are not the base, with a sign; 02 the 2025 P2 Q2 task, where data were quoted but not linked to managing the rate'), 'AQA 2025 P2 Q01–Q02', 'Steady as she goes',
           [table('Table 1: The same two countries, average 2020 to 2025', ['Country', 'Growth (%)', 'Inflation (%)', 'FDI (% of GDP)'], [['A', '1.6', '6.8', '1.9'], ['B', '3.1', '2.6', '5.4']])], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the value of Currency A against the US dollar between 2022 and 2025. Give your answer to one decimal place.',
           calc2(chg(81, 80), '(80 − 81) ÷ 81 × 100 = %s%%' % fmt(pct(F(81), F(80)), 2, True), 'the right method with a slip in rounding, or without a minus sign or the word depreciation; −1.0% (a fall of one point) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that Country B may have gained from managing its exchange rate.',
           ['With a managed rate the central bank buys and sells currency to limit changes in its value',
            'Figure 1: Currency B stayed between 99 and 104, while Currency A fell from 100 to 78 by 2023',
            'Table 1: inflation averaged 2.6% in B and 6.8% in A: a falling currency makes imports dearer',
            'Foreign direct investment was 5.4% of GDP in B and 1.9% in A: firms prefer to invest where the value of their profits is predictable',
            'Higher investment helps to explain faster growth in B (3.1% against 1.6%)',
            'Good answers link each figure to stability and note that other differences between the countries may matter'])
    f = chart('Real GDP per head and years of schooling in one country, 2005 to 2025 (index, 2005 = 100)', [2005, 2010, 2015, 2020, 2025], [('Real GDP per head', [F(x) for x in (100, 131, 158, 171, 204)]), ('Years of schooling', [F(x) for x in (100, 104, 107, 109, 111)])], 'Index (2005 = 100)', ymin=80, fmt_=lambda v: '%d' % v)
    T.pair(DV, (1730, '01 a value from an index; 02 growth without development, a distinction weaker answers missed in 2025 P2 Q14'), 'AQA 2024 P2 Q05–Q06', 'Twice as rich',
           [table('Table 1: The same country', ['Year', 'Life expectancy', 'Clean water (%)', 'Share of richest 10% (%)'], [['2005', '61.4', 58, 34], ['2025', '63.0', 63, 47]])], f,
           'Real GDP per head was $1 850 in 2005. Using the data in Extract A (Figure 1), calculate real GDP per head in 2025. Give your answer to the nearest dollar.',
           calc2('$3 774', '1 850 × 204 ÷ 100 = $3 774', 'the right method with one slip, or no $ sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that economic growth may not have led to much economic development.',
           ['Development means a broad improvement in people\'s lives, including health and education, and not only higher output',
            'Figure 1: real GDP per head more than doubled in twenty years, but years of schooling rose by only 11%',
            'Table 1: life expectancy rose by just 1.6 years, from 61.4 to 63.0',
            'Clean water still reaches only 63% of people, five percentage points more than in 2005',
            'The share of income of the richest tenth rose from 34% to 47%, so much of the growth went to a few',
            'Good answers explain why these indicators matter, and note that each has improved a little'])
    f = chart('World exports of goods and world GDP, 2000 to 2025 (index, 2000 = 100)', [2000, 2005, 2010, 2015, 2020, 2025], [('Exports', [F(x) for x in (100, 133, 158, 183, 190, 214)]), ('GDP', [F(x) for x in (100, 119, 141, 164, 179, 209)])], 'Index (2000 = 100)', ymin=80, fmt_=lambda v: '%d' % v, show=[(0, 2), (1, 2)])
    T.pair(GL, (1910, '01 two percentage changes off a non-base year and the gap between them: 2025 P2 Q5; 02 must see that growth in trade slowed relative to GDP, a second-order reading'), 'AQA 2025 P2 Q05–Q06', 'Has globalisation peaked?',
           [table('Table 1: Illustrative world indicators', ['Year', 'New trade barriers', 'FDI (% of GDP)', 'Internet users (%)'], [['2010', 640, '2.4', 29], ['2025', 3200, '1.4', 74]])], f,
           'Using the data in Extract A (Figure 1), calculate the difference between the percentage growth of world exports and of world GDP from 2010 to 2025. Give your answer to one decimal place.',
           calc2('12.8 percentage points', 'exports: 214 ÷ 158 = +35.44%; GDP: 209 ÷ 141 = +48.23%; GDP grew faster by 12.78 percentage points (12.8% also allowed)', 'one of the two growth rates right'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that globalisation may have slowed down since 2010.',
           ['Globalisation means that economies become more closely linked through trade, investment and information',
            'Figure 1: from 2000 to 2010 exports grew faster than GDP (58% against 41%), but from 2010 to 2025 more slowly (35% against 48%)',
            'So trade became a smaller share of world output',
            'Table 1: new trade barriers rose from 640 to 3 200 a year, five times as many',
            'FDI fell from 2.4% to 1.4% of world GDP, so firms are investing less across borders',
            'Good answers note that internet users rose from 29% to 74%: flows of information and services may still be growing, so "slowed down" depends on the measure'])
    assert round(float(F(214, 158) * 100 - 100), 2) == 35.44 and round(float(F(209, 141) * 100 - 100), 2) == 48.23

    # =============================== NINE-MARKERS ===============================
    T.nine(TR, (1770, 'tariff diagram: Nov 2020 mean 6.68 of 9; the areas are where marks are lost (2025 P3 Q25, 5%)'), 'AQA 2022 P2 Q07', 'The price of a pair of shoes',
           '''Four thousand people make shoes in the towns along the river, and for ten years they have watched imports take their customers. This spring the government put a tax of 25% on every pair that comes into the country.
           The factories have taken on another six hundred workers. In the capital the owner of a chain of shoe shops has put up a sign: 'New prices. Please ask the minister why.' ''',
           'the government put a tax of 25% on every pair', 'With the help of a diagram, explain the likely effects of a tariff on producers, consumers and the government.',
           'tariff diagram: world supply shifts up from Pw to Pw + tariff; domestic output rises from Q1 to Q2, demand falls from Q4 to Q3, and imports shrink from Q4 − Q1 to Q3 − Q2',
           ['A tariff is a tax on imports; it raises the price from the world price to the world price plus the tariff (diagram)',
            'Consumers pay more and buy less, so consumer surplus falls ([[New prices]])',
            'Domestic producers sell more at a higher price; producer surplus and employment rise ([[another six hundred workers]])',
            'Imports fall from both sides: less demand and more home supply',
            'The government gains revenue: the tariff multiplied by the remaining imports. Foreign sellers still receive the world price',
            'Net welfare loss: two triangles, one from less efficient production at home and one from lost consumption',
            'Good answers use the labels on the diagram to show each effect'])
    T.nine(XR, (1780, 'both AD and SRAS from a depreciation: 2024 P2 Q3'), 'AQA 2024 P2 Q03', 'A cheaper currency',
           '''In six months the country's currency lost a fifth of its value. The hotels on the coast are full of foreign visitors, and a maker of garden furniture has had to open a second factory to meet orders from abroad.
           The bakery across the road has put up its prices twice. It buys its flour from Canada and its gas from Norway, and both are paid for in dollars.''',
           "the country's currency lost a fifth of its value", "With the help of a diagram, explain how a fall in a country's exchange rate may affect its rate of inflation.",
           'AD shifts right from AD1 to AD2 and SRAS shifts left from SRAS1 to SRAS2: the price level rises from P1 to P2 (one shift explained well is enough for a good mark)',
           ['A depreciation makes exports cheaper abroad and imports dearer at home',
            'Cost-push: imported materials and energy cost more, so SRAS shifts left ([[its flour from Canada and its gas from Norway]])',
            'Finished imports in the shops also cost more, which raises the price index directly',
            'Demand-pull: exports and tourism rise and imports fall, so net exports and AD rise ([[a second factory to meet orders from abroad]])',
            'If the economy is near capacity, the rise in AD adds more to prices',
            'Workers may ask for higher pay to keep up, which adds a second round',
            'Good answers link the price of the currency to costs and to demand separately, and then to the diagram'])
    T.nine(GL, (1740, 'FDI to employment: 2025 P2 Q7, with hot money the documented confusion'), 'AQA 2025 P2 Q07', 'The factory from across the sea',
           '''Three years ago the industrial estate at Sousse held a closed textile mill and a great many cats. Today a German company makes electric cables there and employs 3 200 people, most of them women in their first paid job.
           A second firm has arrived to make the plastic covers. Two bus companies run shifts for the workers, and the technical college has doubled its places.''',
           'a German company makes electric cables there', "With the help of a diagram, explain how foreign direct investment may increase a country's employment and output.",
           'AD shifts right (investment and exports) and LRAS shifts right: real output rises from Y1 to Y2; or the demand for labour shifts right',
           ['FDI is investment that gives a foreign firm lasting control of a business abroad, such as building a factory. It is not short-term money seeking higher interest',
            'AD: investment spending on the plant, then exports of cables, so real output rises (diagram)',
            'Demand for labour is derived from the demand for the product ([[employs 3 200 people]])',
            'Multiplier: suppliers and services grow ([[make the plastic covers]]), ([[Two bus companies]])',
            'LRAS: more capital, new technology and better skills ([[the technical college has doubled its places]])',
            'More women in paid work raises the size of the labour force',
            'Good answers explain both the first jobs and those created elsewhere'])
    T.nine(BP, (1750, 'expenditure-reducing policy, muddled with switching in 2022 P2 Q9'), 'AQA 2022 P2 Q09 (9-mark shape)', 'Fewer cars at the docks',
           '''The deficit on the current account had reached 7% of national income, and the reserves were running low. The government raised VAT from 18% to 24% and froze the pay of everyone who works for the state.
           By the autumn the car park at the port, which in March had held nine thousand imported cars, was half empty. So were the restaurants.''',
           'The government raised VAT from 18% to 24%', 'With the help of a diagram, explain how expenditure-reducing policies may improve the current account of the balance of payments.',
           'AD shifts left from AD1 to AD2: real income falls from Y1 to Y2, so spending on imports falls; lower inflation also helps competitiveness',
           ['Expenditure-reducing policies cut total spending in the economy: higher taxes, lower government spending, higher interest rates',
            'Higher VAT and frozen pay reduce real disposable income, so consumption falls ([[froze the pay of everyone who works for the state]])',
            'AD shifts left (diagram) and incomes fall',
            'Part of the lost spending was on imports, so imports fall ([[was half empty]]) and the deficit narrows',
            'Lower inflation may make exports more competitive, and firms with weak sales at home may try harder to export',
            'The cost: home producers lose too ([[So were the restaurants]]), so output and jobs fall',
            'Good answers separate this from expenditure switching, such as tariffs or devaluation'])
    T.nine(DV, (1760, 'aid or investment to LRAS with a developing country setting'), 'AQA 2022 P2 Q03 (shape)', 'Twelve kilometres for water',
           '''Until last year the girls of the village walked twelve kilometres a day to fetch water. None of them went to school after the age of ten. A charity from Ireland has paid for a well, and the village has paid for the pump.
           There are now forty girls in the secondary school. Fewer children are ill, their mothers have time to grow vegetables for the market, and a trader comes twice a week with a truck.''',
           'There are now forty girls in the secondary school', "With the help of a diagram, explain how better health and education may raise a developing country's rate of economic growth.",
           'PPF shifts outwards, or LRAS shifts right from LRAS1 to LRAS2, showing higher potential output',
           ['Health and education add to human capital: the skills and strength of the labour force',
            'More schooling raises output per worker later and lets people learn new methods',
            'Better health means more days worked and a longer working life ([[Fewer children are ill]])',
            'Time is set free for paid work ([[time to grow vegetables for the market]]), so the quantity of labour rises',
            'Diagram: potential output rises (PPF outwards or LRAS right)',
            'Educated girls tend to have fewer children later, so income per head rises faster',
            'New income brings trade and services to the village ([[a trader comes twice a week]])',
            'Good answers explain the link to productive potential and do not only describe a better life'])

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
             'Examples: electronics in Viet Nam and Malaysia with rising skills; mining areas with little local benefit',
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
             'An overall assessment of whether protectionism never improves the performance of a country'],
            'Checked 23 Dec 2026: the October 2026 Budget scrapped tariffs on more than 100 goods (Which?).')
    T.essay(BP, (1930, '15 on the parts of the balance of payments (2023 P3 Q21: 32%); 25 on surpluses and global imbalances: untested, and most prepared answers are about deficits'), 'Spec 4.2.6.3 (essay shape)', ('13', '14'),
            'In 2025 the United Kingdom had a current account deficit of £70.5 billion, 2.3% of its GDP. Germany and China sold far more to the world than they bought. Newspapers usually describe a surplus as good news and a deficit as bad news. Many economists think that this is too simple, and that some of the world\'s problems come from countries that save too much and spend too little.',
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
             'Effects on others: one country\'s surplus is another\'s deficit; global imbalances led to large debts before 2008 and to protectionism since',
             'It depends on the cause (high productivity or weak spending), on what is done with the savings and on the age of the population',
             'Norway: oil income saved in a fund for later generations: a sensible surplus',
             'Evaluation: a moderate surplus from strong exports is helpful; a very large, permanent one usually points to too little spending at home',
             'An overall assessment of whether a large and lasting surplus is good for an economy'],
            'UK figures: House of Commons Library, December 2026 (2025 current account −£70.5 billion, 2.3% of GDP), checked 23 Dec 2026.')

    # =============================== CONTEXTS ===============================
    y8 = list(range(2018, 2026))
    f1 = chart('Interest rate and inflation in Carinia, a euro area member, 2018 to 2025 (%)', y8, [('ECB interest rate', [F(x, 10) for x in (0, 0, 0, 0, 25, 45, 32, 22)]), ('Inflation in Carinia', [F(x, 10) for x in (24, 29, 11, 63, 141, 92, 47, 38)])], '%', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(1, 4), (0, 5)], half=True)
    f2 = chart('Exports of goods from Carinia to other euro members, 2018 to 2025 (€ billion)', y8, [('Exports', [F(x, 10) for x in (124, 131, 126, 149, 178, 186, 191, 203)])], '€ billion', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, fig=2, half=True)
    T.context(XR, (1940, '04 is the currency union essay with the lowest mean of any 25 (9.52, Nov 2020), here with extracts; 01 a mean and a difference'), 'Nov 2020 P2 Q10 with 2025 P2 Q01–Q04', 'One coin for twenty countries', [f1, f2],
              ('Why Carinia joined', ["When Carinia gave up its own currency for the euro, the finance minister drank a glass of plum brandy on television and said that the country had 'moved from the garden into the house'. Two thirds of its exports already went to euro countries. Every one of those sales had carried a risk. A furniture maker who agreed a price in March could find in June, when the money arrived, that a movement in the exchange rate had taken all the profit.",
                                    "Changing money had also cost firms and tourists about half a per cent of national income a year. With the euro those costs disappeared. Prices could be compared across borders, so shops found it harder to charge more than those in the next country. Interest rates on government debt fell by two percentage points before the first euro coin was used, because lenders no longer feared that the currency would collapse.",
                                    "Foreign firms took notice. A Dutch company that had been choosing between Carinia and a neighbour with its own currency built its new plant in Carinia. 'We do not have to guess what our wages will cost next year,' its director explained."]),
              ('The house has only one thermostat', ["Trouble came in 2022. Energy prices jumped everywhere, but Carinia, which heats its homes with imported gas, was hit harder than most. Inflation there reached 14%, while in France it was about 6%. A central bank of its own would have raised interest rates early and fast. The European Central Bank has to look at the average of twenty countries, and Carinia makes up less than one per cent of it.",
                                                   "Wages in Carinia rose by a third in three years. In the old days its currency would have fallen, and its goods would have become cheap again. Inside the euro that way out is closed. If its furniture costs too much in Germany, the only cure is for pay to rise more slowly than elsewhere for many years, or for each worker to produce more. Greece took that road after 2010, and a quarter of its workers lost their jobs.",
                                                   "Nor can the government simply spend its way through a slump. Members are expected to keep their deficits below 3% of GDP. There is no large common budget that sends money to countries in difficulty, as Washington does for Texas or Ohio. Still, few in Carinia want to go back. 'Every house has a cold room,' the former minister said. 'It is still warmer than the garden.'"]),
              'Using the data in Extract A (Figure 2), calculate the percentage change in the value of exports to other euro members between 2018 and 2025. Give your answer to one decimal place.',
              calc2(chg(124, 203), '(20.3 − 12.4) ÷ 12.4 × 100 = %s%%' % fmt(pct(F(124), F(203)), 2, True), 'the right method with a slip in rounding, or no % sign'),
              'Explain how the data in Extract A show that the ECB\'s interest rate may not have suited Carinia\'s economy.',
              ['In a currency union one central bank sets one interest rate for all members',
               'Figure 1: inflation in Carinia reached 14.1% in 2022, when the interest rate was only 2.5%',
               'So the real interest rate was about −11.6%, which encourages borrowing and spending when demand should be held back',
               'In 2021 inflation was already 6.3% while the rate was still zero',
               'The rate reached 4.5% in 2023, still far below Carinia\'s inflation of 9.2%',
               'Good answers note that much of the inflation came from energy prices, which a higher rate would not have stopped, and that exports kept growing'],
              ('B', 'lenders no longer feared that the currency would collapse', 'With the help of a diagram, explain how joining a currency union may increase investment in a country.'),
              ['Diagram: AD shifts right as investment rises, and LRAS shifts right later: real output rises from Y1 to Y2; or a fall in the interest rate along an investment schedule',
               'Exchange rate risk disappears for trade inside the union, so future profits are easier to predict ([[B:guess what our wages will cost next year]])',
               'Lower interest rates make more projects worthwhile ([[B:fell by two percentage points]])',
               'Lower transaction costs and easier access to a large market raise expected sales',
               'Foreign direct investment is attracted from inside and outside the union ([[B:built its new plant in Carinia]])',
               'More capital raises productivity and long-run growth',
               'Good answers explain why certainty matters to a firm that invests for ten or twenty years'],
              ('C', 'It is still warmer than the garden', 'Using the data in the extracts and your knowledge of economics, assess the view that the benefits to a small country of joining a currency union are greater than the costs.'),
              ['Definitions: currency union, single interest rate, monetary policy independence',
               'Benefits: no exchange rate risk or cost of changing money ([[B:half a per cent of national income a year]]); more trade: exports to members up by over 60% (Extract A)',
               'Price transparency and competition; lower borrowing costs; FDI ([[B:built its new plant in Carinia]])',
               'Protection from speculation against a small currency; credibility on inflation',
               'Costs: one interest rate for all ([[C:the average of twenty countries]]): real rates were strongly negative when inflation was 14%',
               'No devaluation: lost competitiveness can be regained only through low pay growth or productivity ([[C:that way out is closed]])',
               'High unemployment during adjustment ([[C:a quarter of its workers lost their jobs]])',
               'Limits on fiscal policy and no large common budget ([[C:below 3% of GDP]])',
               'Optimal currency area: benefits are larger if trade is high, cycles are similar, and labour and wages are flexible',
               'Small and open: Carinia sells two thirds of its exports to members and its own currency would have moved with theirs anyway, so it gives up less',
               'Alternatives: a fixed rate gives some certainty but can be attacked; Poland and the Czech Republic have grown well outside the euro',
               'Time: benefits are steady and small, costs come in crises and are large',
               'Evaluation: likely to be worth it for small, open economies with flexible labour markets and sound public finances; much less for large or very different economies',
               'An overall assessment of whether the benefits to a small country are greater than the costs'],
              'Carinia is illustrative. The euro area had 20 members until Bulgaria became the 21st on 1 January 2026. The Greek unemployment rate passed 27% in 2013.')

    f1 = chart('Money received from abroad by Zambara, 2015 to 2025 (US$ billion)', [2015, 2017, 2019, 2021, 2023, 2025], [('Aid', [F(x, 10) for x in (31, 32, 30, 33, 28, 17)]), ('Exports', [F(x, 10) for x in (24, 27, 33, 38, 49, 64)])], 'US$ billion', ymin=0, fmt_=lambda v: '%.1f' % v, half=True)
    f2 = chart('Children who finish primary school in Zambara, 2015 to 2025 (%)', [2015, 2017, 2019, 2021, 2023, 2025], [('Finish primary school', [F(x) for x in (52, 57, 63, 66, 70, 69)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, show=[(0, 4)], half=True)
    T.context(DV, (1910, '04 aid against trade: untested in the spec map, and 2025 P2 Q14 showed that few keep to development and not growth'), 'AQA 2022 P2 Q01–Q04 with 2025 P2 Q14', 'When the aid stops', [f1, f2],
              ('Roses and clinics', ["In the highlands of Zambara women in white coats cut roses before dawn. By the next evening the flowers are in shops in Amsterdam. Fifteen years ago the hills grew maize that fed only the families who planted it. An airport with a cold store, a road and a tax holiday for investors changed that. Flowers, coffee and clothes now bring in far more foreign currency than aid does, and 200 000 people work in jobs that did not exist in 2010.",
                                    "Aid built other things. Donors paid for most of the country's clinics and for the medicines in them, and deaths of young children have halved since 2005. They paid teachers' wages until the government could take over part of the cost. None of this shows up quickly in the figures for growth. But healthy children who can read will be the farmers, nurses and engineers of 2040.",
                                    "Neither story is simple. The rose farms use a third of the water in the valley, and most of the profit goes to owners abroad. Some of the aid went on conferences and on consultants from the countries that gave it. One hospital, opened by a foreign president, has never had a doctor."]),
              ('The cheque that did not come', ["In 2025 the world's largest donor closed its aid agency, and several European countries, among them the United Kingdom, announced deep cuts of their own. In Zambara the money for medicines ran out in four months. The health minister had to choose between clinics and schools. 'We always knew that a gift can be taken back,' he said. 'We did not expect it to happen on a Monday.'",
                                                "Some economists in the country see an opportunity. Aid, they argue, let governments put off the hard work of collecting taxes and fighting corruption, because the bill for health was paid by somebody else. A country that lives by trade must keep its roads open and its courts honest, or the buyers go away. South Korea and Viet Nam did not become rich through aid, but by selling things.",
                                                "Others point out that trade is not a level field. Rich countries let in raw coffee without a tariff but charge one on roasted coffee, so the factories stay in Europe. The price of roses and coffee is set far away and can fall by half in a year. A child who has malaria today, they say, cannot wait for the export boom to reach her village."]),
              'Using the data in Extract A (Figure 1), calculate the ratio of exports to aid in Zambara in 2025. Give your answer to two decimal places.',
              calc2('3.76 to 1', '6.4 ÷ 1.7 = 3.765, so 3.76 to 1 (accept 3.77 to 1)', 'the right method with a slip in rounding, or 3.8; aid to exports (0.27) scores 0'),
              'Explain how the data in Extract A show that the fall in aid may have harmed economic development in Zambara.',
              ['Development includes education and health as well as income',
               'Figure 1: aid fell from $3.3 billion in 2021 to $1.7 billion in 2025, a fall of almost half',
               'Figure 2: the share of children who finish primary school rose from 52% in 2015 to 70% in 2023 and then slipped to 69%',
               'Aid had helped to pay for schools and teachers, so progress stopped when it was cut',
               'Education raises productivity later, so the effect on growth will be delayed',
               'Good answers note that the fall in schooling is small so far, and that exports rose from $4.9 billion to $6.4 billion after 2023, which may give the government other income'],
              ('B', 'An airport with a cold store, a road and a tax holiday for investors changed that', "With the help of a diagram, explain how growth in exports may increase a developing country's national income."),
              ['Diagram: AD shifts right from AD1 to AD2 as X rises: real output rises from Y1 to Y2; LRAS may also shift right',
               'Exports are an injection into the circular flow and part of AD',
               'New jobs for workers who produced little before ([[B:200 000 people work in jobs]]), so there is little pressure on prices',
               'Multiplier: wages are spent in local markets',
               'Foreign currency pays for imports of machines and fuel, which raise capacity',
               'Infrastructure built for exports helps other firms ([[B:a cold store, a road]])',
               'Specialisation and learning from foreign buyers raise productivity',
               'Leakages reduce the effect: profits go abroad and inputs are imported ([[B:owners abroad]])',
               'Good answers separate national income from GDP when profits leave the country'],
              ('C', 'by selling things', 'Using the data in the extracts and your knowledge of economics, evaluate the view that trade is more effective than aid in promoting economic development.'),
              ['Definitions: development (income, health, education, freedom) and growth; types of aid (emergency, project, tied; grants and loans)',
               'Context: exports are now almost four times aid; school completion rose while aid was high and stalled when it fell (Extract A)',
               'For trade: jobs and income that last, foreign currency, technology; no dependence on donors ([[C:a gift can be taken back]])',
               'Trade gives governments a reason to build institutions and infrastructure ([[C:its courts honest]])',
               'Evidence: South Korea and Viet Nam grew through exports',
               'Limits of trade: prices of primary products are volatile ([[C:can fall by half in a year]]); tariffs rise with processing ([[C:charge one on roasted coffee]])',
               'Environmental cost and profits leaving the country ([[B:a third of the water in the valley]])',
               'For aid: pays for merit and public goods that markets do not supply: vaccines, schools ([[B:deaths of young children have halved]])',
               'Emergency aid saves lives when trade cannot',
               'Limits of aid: corruption, tied aid, waste ([[B:has never had a doctor]]), dependence, weaker tax systems',
               'They work together: healthy, educated workers and roads are needed before exports can grow (aid for trade)',
               'Other factors: property rights, debt relief, good government, geography',
               'Growth from trade becomes development only if incomes are spread and taxes pay for services',
               'Evaluation: aid matters most for the poorest countries and for health; trade is the stronger long-run engine. The best aid helps a country to trade',
               'An overall assessment of whether trade is more effective than aid in promoting economic development'],
              'Zambara is illustrative. Real background: the US Agency for International Development was closed in July 2025, and in February 2025 the UK announced a cut in aid from 0.5% to 0.3% of national income by 2027.')
