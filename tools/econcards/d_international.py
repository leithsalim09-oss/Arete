from kit import *

TOPIC = 'The international economy'
SLUG = 'international-economy'
T = 'international'

_tariff = axes('Tariff: the domestic price rises from the world price Pw to Pw + t; domestic supply rises from Q1 to Q2, demand falls from Q4 to Q3, imports fall from Q1 to Q4 to Q2 to Q3',
               'Quantity', 'Price',
               [line('S', 'S', *S1, C_S), line('D', 'D', *D1), line('Pw', 'Pw', (0, 24), (88, 24), C_D, True),
                line('Pt', 'Pw + t', (0, 40), (82, 40), C_X, True)],
               [eq('', 'Pw', 'S', None, 'Q1'), eq('', 'Pt', 'S', None, 'Q2'), eq('', 'Pt', 'D', None, 'Q3'), eq('', 'Pw', 'D', None, 'Q4')])
_dep = axes('A depreciation shifts AD right from AD1 to AD2 as net exports rise, and SRAS left from SRAS1 to SRAS2 as imported inputs cost more, so the price level rises from P1 to P2',
            'Real GDP', 'Price level',
            [line('S1', 'SRAS1', *S1, C_S), line('S2', 'SRAS2', *S_LEFT, C_NEW), line('AD1', 'AD1', *D1), line('AD2', 'AD2', *D_RIGHT, C_NEW)],
            [eq('E1', 'S1', 'AD1', 'P1', 'Y1'), eq('E2', 'S2', 'AD2', 'P2')], [('AD1', 'AD2'), ('S1', 'S2')])

CARDS = [
    B('Define globalisation.', 'The growing integration and interdependence of the world\'s economies through trade, capital flows, migration and the spread of technology.', 'econ', 'def', T, 'globalisation'),
    S('Name five causes of globalisation.', ['Lower transport costs from containerisation', 'Better communication through the internet', 'Trade liberalisation through the WTO', 'Freer movement of capital', 'Growth of emerging economies such as China'], 'econ', 'recall', T, 'globalisation'),
    B('When did China join the WTO?', '2001.', 'econ', 'example', T, 'globalisation'),
    B('Define absolute advantage.', 'When a country can produce more of a good than another country with the same resources.', 'econ', 'def', T, 'trade'),
    B('Define comparative advantage.', 'When a country can produce a good at a lower opportunity cost than another country.', 'econ', 'def', T, 'trade'),
    S('With one worker, country A makes 10 units of cloth or 5 units of wine. Country B makes 6 units of cloth or 4 units of wine. Which country has a comparative advantage in wine?',
      ['Opportunity cost of 1 wine: A gives up 2 cloth, B gives up 1.5 cloth',
       'B has the comparative advantage in wine because its opportunity cost is lower',
       'A has the comparative advantage in cloth, at 0.5 wine against 0.67 for B'], 'econ', 'calc', T, 'trade'),
    S('Name four benefits of international trade.', ['Specialisation by comparative advantage raises world output', 'Economies of scale from bigger markets', 'More competition lowers prices', 'More choice for consumers'], 'econ', 'recall', T, 'trade'),
    S('Name three costs of international trade.', ['Structural unemployment in industries that lose to imports', 'Dependence on other countries for key goods', 'Environmental damage from transport'], 'econ', 'recall', T, 'trade'),
    S('What does a tariff do to the domestic price, domestic output and imports?', ['The price rises from Pw to Pw + t', 'Domestic output rises from Q1 to Q2 and demand falls from Q4 to Q3', 'Imports fall from Q1Q4 to Q2Q3'], 'econ', 'diagram', T, 'protection', dia=_tariff),
    S('Who gains and who loses from a tariff?', ['Domestic producers gain', 'The government gains tariff revenue', 'Consumers lose consumer surplus', 'There is a deadweight loss'], 'econ', 'recall', T, 'protection'),
    S('Name four protectionist measures other than tariffs.', ['Quotas', 'Export subsidies', 'Non-tariff barriers such as strict product standards', 'Currency manipulation'],
      'econ', 'recall', T, 'protectionism'),
    B('Example of recent protectionism.', 'In April 2025 the United States put a 10% baseline tariff on imports from most countries, with higher rates on many trading partners.', 'econ', 'example', T, 'protectionism'),
    B('What is the difference between a free trade area, a customs union, a single market and a currency union?', 'A free trade area removes tariffs between members. A customs union also sets a common external tariff. A single market also allows free movement of goods, services, capital and labour. A currency union also shares one currency and one monetary policy.', 'econ', 'def', T, 'integration'),
    B('What does the World Trade Organization do?', 'It sets the rules of world trade, runs negotiations to cut trade barriers and settles trade disputes between members.', 'econ', 'def', T, 'integration'),
    S('Name the four parts of the current account of the balance of payments.', ['Trade in goods', 'Trade in services', 'Primary income: investment income and wages earned abroad', 'Secondary income: transfers such as foreign aid'],
      'econ', 'recall', T, 'bop'),
    B('What do the capital account and the financial account record?', 'The capital account records small transfers of capital, such as debt forgiveness. The financial account records flows of investment: FDI, portfolio investment and changes in reserves.', 'econ', 'def', T, 'bop'),
    B('What is the difference between FDI and portfolio investment?', 'FDI is investment that gives lasting control of a business abroad, such as building a factory. Portfolio investment is buying shares or bonds without control.', 'econ', 'def', T, 'bop'),
    B('What is the difference between expenditure-switching and expenditure-reducing policies?', 'Expenditure-switching policies make consumers switch from imports to domestic goods, through a depreciation of the currency and tariffs. Expenditure-reducing policies cut total spending, including on imports, through higher taxes and higher interest rates.', 'econ', 'def', T, 'bop'),
    S('Name five factors that cause a floating currency to depreciate.',
      ['A fall in domestic interest rates, causing hot money outflows', 'A fall in demand for the country\'s exports',
       'Higher inflation than in other countries', 'Lower confidence in the economy', 'Speculation that the currency will fall'], 'econ', 'recall', T, 'exchange-rates'),
    Z('A depreciation improves the current account only if the {{c1::Marshall–Lerner condition}} holds: the sum of the price elasticities of demand for exports and imports is {{c2::greater than 1}}.', 'econ', 'method', T, 'exchange-rates'),
    B('Explain the J-curve.', 'After a depreciation the current account first worsens, because demand for exports and imports is price inelastic in the short run, then improves as demand becomes more elastic over time.', 'econ', 'def', T, 'exchange-rates'),
    S('How can a depreciation of the pound cause inflation?', ['Imported raw materials cost more, so SRAS shifts left: cost-push', 'Net exports rise, so AD shifts right: demand-pull', 'The price level rises from P1 to P2'], 'econ', 'diagram', T, 'exchange', dia=_dep),
    B('Evaluation: when does a depreciation cause more inflation?', 'When demand for imports is price inelastic.', 'econ', 'eval', T, 'exchange'),
    B('How can a central bank stop its currency rising?', 'It can cut interest rates to cause hot money outflows. It can also sell its own currency on the foreign exchange market and buy foreign currency.', 'econ', 'def', T, 'exchange-rates'),
    S('Name three costs of joining a currency union.', ['Loss of independent monetary policy, so interest rates cannot be set for the country\'s own needs',
                                                        'Loss of the exchange rate as a way to restore competitiveness', 'One interest rate may not suit every member\'s position in the cycle'],
      'econ', 'recall', T, 'integration'),
    B('What is the difference between economic growth and economic development?', 'Growth is a rise in real GDP. Development is a broader rise in living standards and welfare, including health, education and freedom from poverty.', 'econ', 'def', T, 'development'),
    Z('The Human Development Index combines {{c1::life expectancy at birth}}, {{c2::mean and expected years of schooling}} and {{c3::GNI per capita at PPP}}.', 'econ', 'method', T, 'development'),
    S('Name five barriers to economic development.', ['Corruption', 'Weak institutions and property rights', 'Poor infrastructure', 'Low levels of human capital', 'Dependence on primary commodities'],
      'econ', 'recall', T, 'development'),
]
