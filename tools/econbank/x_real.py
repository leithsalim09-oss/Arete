"""Question types from real AQA papers that the bank did not have (28 Dec 2026): four essay pairs, and the Paper 3 Section B
investigation (10, 15 and 25 marks), which every Paper 3 held has and the bank had none of. The settings and the wording are new.
Real figures were looked up on 28 December 2026 and each set names its source."""
from topic import *
import ctx as _ctx

def register(B):
    essays(B); steel(B); housing(B)

def essays(B):
    T = Topic(B, 'Production, costs and revenue', 'rlp')
    T.essay('Profit', (1870, 'the mirror of the usual question on large profits; needs market structure, objectives and the cycle, not only management'), 'AQA 2018 P1 Q13–Q14', ('13', '14'),
            """Many well-known British companies earn little or no profit. Deliveroo, which brings takeaway food to millions of homes, was founded in 2013 and did not report a full year of profit until 2024. Supermarkets usually keep only two to four pence of every pound that their customers spend. Other firms with far fewer customers keep twenty or thirty pence.""",
            'Explain why firms in some industries earn supernormal profits in the long run while firms in other industries earn only normal profits.',
            ['Definitions: normal profit (the return just enough to keep a firm in its industry, a part of cost) and supernormal profit (total revenue above total cost)',
             'Short run: supernormal profit is possible in every market structure; it acts as a signal and an incentive',
             'Perfect and monopolistic competition: low barriers, so new firms enter, supply rises or each firm loses demand, and price falls until AR = AC',
             'Diagram: entry in a perfectly competitive market shifts supply right, price falls from P1 to P2 and the supernormal profit disappears',
             'Monopoly and oligopoly: barriers keep others out, so AR stays above AC in the long run',
             'Types of barrier: patents, economies of scale, brands and advertising, control of a resource, legal limits, sunk costs',
             'The price elasticity of demand: few close substitutes make a high price possible',
             'Costs: firms with lower average cost than their rivals can earn supernormal profit at the market price',
             'Examples: drugs under patent and leading software firms; hairdressers, cafes and small farms',
             'Good answers explain the process that removes profit, and why barriers stop it'],
            'Evaluate the view that a firm that makes low profits must be badly managed.',
            ['Definitions: low profit, efficiency (productive, dynamic, X-efficiency), good management judged against the aims of the firm',
             'For the view: poor managers let costs rise (X-inefficiency), so average cost is above the lowest possible level and profit falls',
             'Poor decisions on price, products or investment lose customers; rivals in the same market earn more',
             'Diagram: AC above the lowest attainable AC at the same output, with a smaller area of supernormal profit',
             'Against: the market structure may be the reason. In a competitive market even an excellent firm earns only normal profit, and it must be efficient to survive',
             'The firm may choose low profit now: low prices to gain market share, or heavy spending on research and new markets. This can be good management',
             'Other objectives: satisficing, sales or growth, social enterprises, mutual firms owned by their customers',
             'Outside causes: a recession, dearer inputs, a new tax, a regulator that caps prices, a strong currency',
             'High profit does not prove good management either: a monopoly may be X-inefficient and still very profitable',
             'How to judge: compare with rivals in the same industry, over several years, and look at costs, productivity and quality as well as profit',
             'Evaluation: low profit for many years when rivals do well is evidence of poor management; one bad year, or low margins in the whole industry, is not. The word "must" is too strong',
             'Examples: supermarkets with margins of two to four per cent and very low costs; Amazon, which made little profit for years while it grew; Woolworths, which closed in Britain in 2009 after years of weak results',
             'An overall assessment of how far low profit shows bad management'],
            'Real: Deliveroo reported its first full year of profit for 2024. The supermarket margins are a general range.')
    T = Topic(B, 'Market structures', 'rlm')
    T.essay("Firms' objectives", (1900, 'conduct and performance must be separated, and the limits on managers weighed; the examiners reported answers that only defined the principal-agent problem'), 'Nov 2021 P1 Q13–Q14', ('13', '14'),
            """When a founder runs a small bakery, the person who takes the decisions also keeps the profit. A large public company is different. Its shares are held by pension funds and thousands of savers, most of whom never visit it, while hired managers take the decisions. In 2018 the chief executive of the housebuilder Persimmon left after an outcry over a bonus of about £75 million.""",
            'Explain how a firm that grows may benefit from economies of scale but may later suffer from diseconomies of scale.',
            ['Definitions: economies of scale (long-run average cost falls as output rises) and diseconomies of scale (it rises)',
             'Internal economies: technical (larger machines, specialised labour), purchasing in bulk, managerial, financial (cheaper loans), marketing, risk-bearing',
             'External economies: a skilled local workforce, suppliers and transport that serve the whole industry',
             'Diagram: the LRAC curve falls to the minimum efficient scale and later rises',
             'Diseconomies: communication through many layers of management, slow decisions, coordination between sites',
             'Workers in very large firms may feel less motivated; managers far from the owners may let costs drift up (X-inefficiency)',
             'External diseconomies: the growth of the industry pushes up local wages, rents and congestion',
             'Many industries have an L-shaped LRAC, so diseconomies may not appear',
             'Good answers link each cause to average cost, not to total cost'],
            'Discuss how the separation of ownership from control may affect both the behaviour and the performance of large companies.',
            ['Definitions: the divorce of ownership from control; behaviour (conduct: pricing, investment, advertising, mergers); performance (profit, efficiency, innovation, consumer welfare)',
             'The principal-agent problem: managers know more than shareholders (asymmetric information) and may follow their own aims',
             'Behaviour: managers may aim for growth or sales (MR = 0, or AR = AC), because pay and status depend on size; they may satisfice',
             'Diagram: profit-maximising output Q1 where MC = MR and the larger sales-maximising output Q2 at a lower price',
             'Mergers and expensive head offices may serve managers more than owners; projects with quick results may be chosen before research',
             'Performance, negative: lower profit and dividends, X-inefficiency, too little innovation, less money for investment',
             'Performance, positive: professional managers may be more skilled than owners; sales growth means lower prices and more output for consumers; economies of scale',
             'Limits on managers: share options and bonuses, votes at annual meetings, large pension funds, the threat of a takeover, competition in the product market',
             'These limits can fail: bonuses may reward short-term share prices, and small shareholders have little reason to act',
             'Not all large firms are separated: some founders still own large shares; family and state firms have other problems',
             'Evaluation: the effect depends on how strong competition is and how pay is designed; where both work well, conduct is close to profit maximisation',
             'Examples: Persimmon in 2018; the banks before the 2008 crisis; Tesla and Meta, where a founder has kept a large holding',
             'An overall assessment of how much the separation affects behaviour and performance'],
            'Real: Jeff Fairburn, chief executive of Persimmon, left in 2018 after the row over his bonus of about £75 million.')
    T = Topic(B, 'Economic growth', 'rlg')
    T.essay('Shocks and instability', (1860, 'an open "policies" essay: a comparison of several policies by cause of instability, where weak answers describe one policy after another'), 'Nov 2021 P2 Q13–Q14', ('13', '14'),
            """The British economy does not grow at a steady rate. Real GDP fell sharply in the financial crisis of 2008 and 2009. In 2020, during the pandemic, it fell by about a tenth, the largest fall for three hundred years. In between, the economy grew in most years, sometimes so fast that prices rose quickly. Every government has promised to put an end to boom and bust.""",
            'Explain why fluctuations in aggregate demand may cause an economy to move between booms and recessions.',
            ['Definitions: the economic cycle, boom, recession (two quarters of falling real GDP), output gap',
             'Aggregate demand = C + I + G + (X − M); a change in any component moves the economy away from its trend',
             'Diagram: AD shifts left with an upward-sloping SRAS: real output and the price level fall; or shifts right: a positive output gap',
             'The multiplier: a first change in spending leads to a larger change in national income',
             'The accelerator: investment depends on the change in output, so it moves much more than output does',
             'Confidence and herding: firms and households spend less when they expect a slump, which helps to cause it',
             'Credit: banks lend freely in a boom when asset prices are high and cut lending in a slump',
             'External causes: a recession in trading partners, exchange rates, commodity prices',
             'Good answers show how one change grows through the multiplier and accelerator, and why growth later turns'],
            'Assess the policies that could be used to reduce the size of the economic cycle in the UK.',
            ['Definitions: cyclical instability; demand management; automatic stabilisers and discretionary policy',
             'Why it matters: unemployment and lost output in slumps, inflation in booms, uncertainty that lowers investment',
             'Fiscal policy: automatic stabilisers (tax receipts and benefits) work without a decision; discretionary spending, such as the furlough scheme of 2020, can be large',
             'Problems of fiscal policy: time lags, a high national debt, crowding out, and the pull of elections',
             'Monetary policy: Bank Rate and asset purchases by an independent Bank of England; can be changed every few weeks',
             'Problems of monetary policy: an effect that takes up to two years, little room when rates are close to zero, weak effect when confidence is low, and a conflict when inflation comes from the supply side',
             'Diagram: AD moved back towards the full employment level of output; compare with a supply shock, where AD policy can steady output or prices but not both',
             'Financial regulation: capital and liquidity rules and the Financial Policy Committee may stop credit booms, the cause of the deepest recessions',
             'Supply-side policies: flexible labour markets and a wide mix of industries and energy sources help an economy to recover from a shock, but slowly',
             'Risk of making it worse: forecasts are uncertain, so action that comes late can add to the next boom',
             'Evaluation: the best policy depends on the cause. A fall in demand calls for monetary and fiscal policy together; a banking crisis is best prevented by regulation; a supply shock cannot be removed by demand policy',
             'Examples: Bank Rate cut to 0.5% in 2009 and 0.1% in 2020; the furlough scheme; the rise in Bank Rate to 5.25% by August 2023',
             'An overall assessment of which policies, alone or together, would do most to reduce instability'],
            'Real and widely known: the fall in UK GDP in 2020 of about 10%, the furlough scheme, and the Bank Rate figures.')
    T = Topic(B, 'The international economy', 'rlx')
    T.essay('Exchange rate systems', (1890, 'two separate effects, on the cost of living and on living standards, and "sustained" must be used; the reports say candidates treat them as one'), 'Nov 2021 P2 Q09–Q10', ('09', '10'),
            """In January 2025 one pound could be exchanged for about $1.22. By that summer it bought about $1.37. British families who flew to Florida found that their money went further, and firms that buy parts in dollars paid less. A Scottish exporter of salmon to the United States took a different view. Some economists believe that a currency can rise for years when investors trust a country's future.""",
            'Explain why the value of a currency in a floating exchange rate system may rise.',
            ['Definition: a floating exchange rate is set by the demand for and supply of the currency',
             'Diagram: demand for pounds shifts right, or supply shifts left, and the exchange rate rises from E1 to E2',
             'Higher interest rates than elsewhere: hot money flows in, so demand for pounds rises',
             'A rise in exports, or a fall in the demand for imports: more pounds demanded, or fewer supplied',
             'Foreign direct investment and purchases of shares and property by people from abroad',
             'Speculation: if a rise is expected, people buy now, and this brings the rise about',
             'Relative inflation: lower inflation than in other countries makes exports more competitive',
             'Confidence in the government and the economy, or a loss of confidence in another currency such as the dollar',
             'Good answers link each cause to the demand for or the supply of the currency'],
            'Evaluate the effects of a sustained rise in the value of the pound on the cost of living and on the standard of living in the UK.',
            ['Definitions: the cost of living (the prices that households pay) and the standard of living (real income, jobs, public services, leisure and quality of life)',
             'Cost of living: imports cost less in pounds, both finished goods such as clothes and food and inputs such as oil, so inflation is lower',
             'Diagram: SRAS shifts right as imported inputs become cheaper, and AD shifts left as net exports fall: the price level falls and the effect on output is uncertain',
             'Holidays abroad are cheaper; lower inflation may let the Bank of England cut interest rates, so mortgages cost less',
             'The gain depends on whether firms pass on lower costs; in markets with little competition they may keep the difference',
             'Standard of living, positive: real incomes rise if wages keep pace; firms are pushed to become more efficient',
             'Standard of living, negative: exports are dearer abroad and imports take sales from UK firms, so output and jobs fall in manufacturing, farming and tourism',
             'The size depends on the price elasticities of demand for exports and imports (the Marshall-Lerner condition) and on time (the J-curve)',
             'The burden is uneven: regions that depend on exporting lose, while people with secure jobs who buy many imports gain',
             'Sustained matters: a short rise may be absorbed by profit margins, but a long one leads firms to close or move, and the lost skills may not return',
             'The cause matters: a rise that comes from higher productivity goes with better living standards; one caused by speculation or high interest rates does not',
             'Evaluation: the cost of living probably falls, but the effect on the standard of living depends on the cause, the size and how fast workers can move to other jobs',
             'Examples: the strong pound of 1979 to 1981, when manufacturing output and jobs fell sharply; the fall of the pound after the 2016 referendum, which raised import prices',
             'An overall assessment that deals with both the cost of living and the standard of living'],
            'Real, to the nearest cent or two: the pound was about $1.22 at its low in January 2025 and about $1.37 at the start of July 2025.')

# ---------------------------------------------------------------- the investigation
def investigation(B, topic, sub, rate, src, tpl, *, title, scenario, texts, figs, q31, s31, q32, s32, choice, s33, facts, real):
    """Section B of Paper 3 as AQA sets it: a scenario, Extracts A to D, then 31 (10), 32 (15) and 33 (25). Extract B is the data, drawn
    under the text extracts, as Extract A is in a context (ctx.py). texts: {letter: (heading, [paragraphs])} for A, C and D."""
    ls = {x: _ctx.lines([' '.join(p.split()) for p in t[1]]) for x, t in texts.items()}
    at = lambda t: cite(t, lambda x, p: 'Extract %s %s' % (x, lib.lines_of(ls[x], p)), r'\[\[([ACD]):(.+?)\]\]')
    fig = svg_extract(figs, heading='Extract B')
    body = ['Investigation: ' + title, '', scenario, '', 'Study Extracts A, B, C and D and then answer all of the questions which follow.']
    for x in 'ACD':
        body += ['', 'Extract %s: %s' % (x, texts[x][0]), '', lib.numbered(ls[x]), '', xs(' '.join(texts[x][1]), facts)]
    q31 = 'To what extent, if at all, do the data %s? You must use the data in Extract B to support your assessment.' % q31
    q33 = 'After considering Extract D, and the original evidence in Extracts A, B and C, would you recommend that %s? Justify your recommendation.' % choice
    cap = 'No more than 13 marks if there is no evaluation, either during the answer or in the recommendation'
    assert len(src) <= 40 and q32.startswith('Explain')
    q = '\n'.join(body)
    B.exam(topic, sub, q, source=src, rating=rate[0], tpl=tpl, detail='Section B · investigation (31 to 33)', diagram=fig,
           parts=[('31', q31, lib.L10() + [note(at(x)) for x in s31]), ('32', q32, lib.L15() + [note(at(x)) for x in s32]), ('33', q33, lib.L25() + [note(cap)] + [note(at(x)) for x in s33])],
           explanation='Leith writes the answers by hand; Claude or Codex marks each one with one exact mark from the level descriptors (no ticking rows). '
                       'The 0-mark rows are AQA-style indicative content. Extract B is the drawn figure under the other extracts. ' + real)
    Topic(B, topic, tpl)._rate(q, rate)

SHARE = [48, 46, 43, 44, 39, 41, 38, 37, 39, 39, 49, 41, 40, 39, 30]
SOLD = [9.9, 10.4, 9.7, 9.6, 10.7, 10.5, 10.9, 11.0, 10.8, 10.1, 8.6, 9.7, 8.7, 8.1, 9.3]

# every other year is labelled: fifteen labels run into each other under a small figure
YEARS = ["'%02d" % (y - 2000) if y % 2 == 0 else '' for y in range(2010, 2025)]

def steel(B):
    uk = [s * v / 100 for s, v in zip(SHARE, SOLD)]
    assert ['%.1f' % uk[i] for i in (0, 10, 14)] == ['4.8', '4.2', '2.8']
    src = 'Source: The UK Steel Strategy, 2026'
    f1 = chart('Share of steel used in the UK that was made in the UK, 2010 to 2024 (%)', YEARS, [('Share', SHARE)], '%', ymin=0, half=True, source=src, show=[(0, 10)])
    f2 = chart('Total steel used in the UK, 2010 to 2024 (million tonnes)', YEARS, [('Steel used', SOLD)], 'Million tonnes', ymin=0, fig=2, half=True, source=src, fmt_=lambda v: '%.1f' % v, show=[(0, 7), (0, 10)])
    f3 = chart('Average electricity price paid by steelmakers, 2024/25 (£ per MWh)', ['UK', 'Germany', 'France'], [('Price', [66, 50, 42])], '£ per MWh', kind='bar', ymin=0, fig=3, half=True, source='Source: UK Steel, in House of Commons Library, 2025', show=[(0, 1)])
    investigation(B, 'The international economy', 'Trade and protectionism', (1900, 'three questions on one industry, with a judgement on incomplete data and a recommendation; the 25 needs trade theory, government failure and the extracts together'),
        'AQA 2022 P3 Q31–Q33', 'rlx_inv', title='The UK steel industry',
        scenario='You are an economist who has been asked to investigate the UK steel industry. As part of this investigation, you are to provide answers to three questions.',
        facts='the UK government, the House of Commons Library and the OECD',
        texts={'A': ('An old industry in a crowded market', [
                   "Steel is in almost everything that a modern economy makes or uses: railway lines, cars, wind turbines, washing machines and the frames of tall buildings. In 1971 the industry gave work to about 320 000 people in Britain. By 2022 the number who made basic iron and steel had fallen to 23 000. The jobs that are left are well paid. Steelmakers earn about a third more than the typical worker in the places where they live, which are often towns with few other large employers.",
                   "The world market is dominated by China, which made 54% of all steel in 2023, against 13% in 1995. The UK made 0.3%. Much of the world's steel is bought and sold by weight, and one firm's steel bars are very much like another's. A steelworks costs billions of pounds to build, and it must run day and night to keep its average cost down.",
                   "There is far more steelmaking capacity in the world than anyone needs. The OECD expects the surplus to reach 721 million tonnes by 2027. When demand at home is weak, producers sell the extra steel abroad for whatever it will fetch. A buyer in Birmingham or Leeds may then be offered foreign steel at less than it costs to make at home."]),
               'C': ('What it takes to compete', [
                   "Making steel needs a great deal of energy, which accounts for between 20% and 40% of the cost. British steelmakers have complained for years that they pay more for electricity than their rivals in France and Germany. The government has begun to refund part of these bills.",
                   "The way in which steel is made is changing too. A blast furnace turns iron ore and coal into new steel. An electric arc furnace melts scrap. It needs fewer workers and produces much less carbon dioxide. Britain has plenty of scrap: it collects about 10 million tonnes a year and sells most of it to other countries. Some buyers, such as carmakers, say that steel from scrap is not yet good enough for every use.",
                   "Price is not everything. Builders want steel that arrives on time. Makers of jet engines pay high prices for special steels that few firms can produce. But a stronger pound, a tariff in an important market or a slump in building work can wipe out a year's profit, and a firm that has lost money for several years finds it hard to pay for new equipment. In 2025 the United States placed a tax of 25% on steel from Britain and 50% on steel from most other countries."]),
               'D': ('Should the government step in?', [
                   "From July 2026 the UK allows much less foreign steel to enter without a tax. Any steel above the new limits pays a tariff of 50%. The government has also promised up to £2.5 billion to modernise the industry, including £500 million towards an electric furnace at Port Talbot. Ministers want British firms to supply between 40% and 50% of the steel that the country uses.",
                   "Supporters say that no large economy can rely on others for a material that it needs for defence, railways and energy. They argue that foreign steel is cheap only because foreign governments pay for part of it, and that the closure of a steelworks can damage a town for a generation.",
                   "Others point to the bill. Far more people work in firms that use steel than in firms that make it, and dearer steel makes British cars, machines and new homes more expensive. Other countries may answer with tariffs of their own. 'If we protect every industry that struggles, we shall be a museum,' said one manufacturer. 'If we protect none, we may find that we cannot build a ship,' replied a union leader. Neither side expects the industry to be as large as it once was."])},
        figs=[f1, f2, f3],
        q31='in Extract B suggest that the UK steel industry has become less competitive since 2010',
        s31=['Competitiveness: the ability to sell against foreign rivals at home and abroad, on price and on quality',
             'Figure 1: the UK share of the home market fell from 48% in 2010 to 30% in 2024, a fall of 18 percentage points, which suggests that buyers have turned to imports',
             'Figures 1 and 2 together: UK firms supplied about 4.8 million tonnes in 2010 (48% of 9.9) and about 2.8 million tonnes in 2024 (30% of 9.3), a fall of about 40%, while the total used fell by only 6%. So weak demand is not the main reason',
             'Figure 3: in 2024/25 UK steelmakers paid £66 per MWh, 32% more than in Germany and 57% more than in France, which is one possible cause',
             'Against: the share was fairly steady, between 37% and 41%, in most years from 2014 to 2023, and it reached 49% in 2020. Most of the fall came at the start of the period and in 2024',
             'One year may mislead: 2020 was unusual because total use fell to 8.6 million tonnes in the pandemic, and 2024 may reflect the closure of furnaces while they are replaced',
             'Limits of the data: nothing on exports, prices, profits, quality or productivity; Figure 3 covers one year and one input; the UK share says nothing about unfair subsidies abroad',
             'Judgement: the data give good support for a loss of competitiveness in the home market, above all in 2024, but they do not prove the cause'],
        q32='Explain the factors that may determine how well a country\'s steelmakers can compete with producers in other countries.',
        s32=['Costs of production: energy is 20% to 40% of cost ([[C:between 20% and 40% of the cost]]); wages, raw materials, transport and taxes',
             'Productivity: output per worker depends on capital, skills and technology, such as electric arc furnaces ([[C:needs fewer workers]])',
             'Economies of scale: very high fixed costs, so average cost falls as output rises ([[A:must run day and night]]). Diagram: LRAC falling to a large minimum efficient scale',
             'The product is mostly homogeneous ([[A:very much like another\'s]]), so demand for one firm\'s ordinary steel is very price elastic and small differences in cost matter',
             'Non-price factors: quality, special steels and delivery on time ([[C:special steels that few firms can produce]]) allow higher prices',
             'The exchange rate: a stronger pound makes exports dearer and imports cheaper',
             'Government policy at home: help with energy bills, carbon taxes, training and support for research',
             'Government policy abroad: tariffs on UK steel ([[C:a tax of 25%]]) and subsidies that lead to dumping',
             'World capacity: a surplus of 721 million tonnes keeps prices low ([[A:the surplus to reach 721 million tonnes]])',
             'Comparative advantage: the UK has a large supply of scrap, but dear energy',
             'Explanation is wanted, not evaluation. Two or three factors that are fully developed can reach the top level'],
        choice='the UK government should use tariffs and subsidies to protect the UK steel industry',
        s33=['Definitions: tariff, quota, subsidy, protectionism, comparative advantage',
             'For: jobs in towns with few other employers ([[D:damage a town for a generation]]); structural unemployment, a negative regional multiplier and the cost of benefits',
             'For: security of supply for defence, rail and energy ([[D:needs for defence, railways and energy]]); a market does not price this risk, so it can be seen as an external benefit',
             'For: steel sold below cost because of foreign subsidies is unfair competition, and once a works has closed it is very hard to reopen',
             'For: subsidies for electric furnaces cut carbon emissions, a negative externality',
             'Against: tariff diagram: price rises from the world price to the world price plus the tariff, domestic output rises, imports fall, consumer surplus falls and there are two areas of welfare loss',
             'Against: firms that use steel face higher costs ([[D:Far more people work in firms that use steel]]), so they may lose sales and jobs',
             'Against: retaliation ([[D:tariffs of their own]]); firms that are protected have less reason to become efficient; firms may lobby for help that never ends (government failure)',
             'Against: opportunity cost of £2.5 billion in a year of high public debt',
             'Tariffs and subsidies are different: a subsidy keeps the price low for users but costs the taxpayer; a tariff raises revenue but raises prices',
             'Extract B: the UK share fell to 30% in 2024, so a target of 40% to 50% is a large change; if dear electricity is a cause, lower energy costs may do more than a tariff',
             'Alternatives: cheaper energy for heavy industry, public contracts that favour UK steel, retraining and new investment in steel towns, action through the World Trade Organization against dumping',
             'Evaluation: how long the support lasts, whether it is tied to investment, how elastic the demand of steel users is, and how likely retaliation is',
             'Examples: the US tariffs on steel in 2002 and 2018, where studies found that jobs lost in firms that use steel outweighed those gained in steelmaking; support for car makers in 2009',
             'A clear recommendation that is supported by the extracts, and an overall assessment. Partial recommendations, such as subsidies for electric furnaces with no lasting tariff, are as good as yes or no'],
        real='Real, looked up on 28 Dec 2026: Figures 1 and 2, the new trade limits, the £2.5 billion and the 721 million tonnes come from the UK Steel Strategy (gov.uk, 2026); jobs, world shares and Figure 3 from House of Commons Library briefing 7317 (2025). The two people quoted are invented.')

def housing(B):
    net = [132.0, 223.5, 130.6, 195.5, 248.6, 234.5, 221.4, 203.7]
    yrs = ['2000/01', '2007/08', '2012/13', '2015/16', '2019/20', '2021/22', '2023/24', '2025/26']
    f1 = chart('Net additional homes in England, selected years (thousands)', [y[2:] for y in yrs], [('Homes', net)], 'Thousands', kind='bar', ymin=0, half=True, fmt_=lambda v: '%.0f' % v, show=[(0, 4)], source='Source: Ministry of Housing, Communities and Local Government')
    f2 = chart('Median house price divided by median full-time earnings, England', [2002, 2021, 2024, 2025], [('Ratio', [5.1, 9.1, 7.8, 7.6])], 'Ratio', kind='bar', ymin=0, fig=2, half=True, fmt_=lambda v: '%.1f' % v, show=[(0, 1)], source='Source: Office for National Statistics')
    f3 = chart('Homes in England by type of tenure (% of all homes)', [2001, 2005, 2015, 2025], [('Private rented', [10.1, 12.4, 20.3, 19.5]), ('Social rented', [20.0, 18.1, 17.1, 16.3])], '%', ymin=0, fig=3, half=True, fmt_=lambda v: '%.1f' % v, source='Source: Ministry of Housing, Communities and Local Government')
    investigation(B, 'Government intervention', 'Regulation, permits and state provision', (1880, 'data that point in different directions, a supply and demand explanation, and a recommendation with a large opportunity cost'),
        'AQA 2025 P3 Q31–Q33', 'rlg_inv', title='Housing in England',
        scenario='You are an economist who has been asked to investigate the market for housing in England. As part of this investigation, you are to provide answers to three questions.',
        facts='the UK government, the Office for National Statistics and Shelter',
        texts={'A': ('A home of your own', [
                   "In 2002 the median home in England was sold for £106 000. In 2025 the figure was £300 000. Pay rose as well, but much more slowly. Two people on typical wages who could once have bought a small house in their twenties now often rent until they are nearly forty. Some never buy at all.",
                   "The picture is not the same everywhere. In London the median home costs 10.6 times median yearly pay. In the North East the figure is 5.0. People who already own a home, and above all those who bought it long ago, have gained a great deal of wealth. Their children may be helped with a deposit. Other people's children are not.",
                   "At the other end of the market, about 1.3 million households are waiting for a council or housing association home. In early 2025 nearly 131 000 households were living in temporary accommodation, some of them in a single hotel room. This is paid for by councils, many of which are short of money. A teacher in one coastal town says that she can tell which of her pupils have moved again, because they arrive without their books."]),
               'C': ('Why are homes so expensive?', [
                   "There is no single answer. The population has grown, and more people live alone. For more than ten years after 2009 interest rates were close to zero, so buyers could afford to borrow more. When rates rose in 2022 and 2023, mortgages became much dearer and the rise in prices came to a halt. They have not fallen by much, because few owners are willing to sell for less than they paid.",
                   "New homes cannot appear overnight. Land with permission to build is scarce, and most of the land around large cities is protected. A builder may wait years for a decision. There are too few bricklayers and electricians. Large builders are also said to release homes slowly, since selling hundreds in one place at once would force them to accept lower prices.",
                   "Tax plays a part. A family that sells its main home at a profit pays no tax on the gain. Some people keep a home that is too large for them, because moving means paying stamp duty. Others buy homes as an investment. In a few seaside villages, more than a third of the houses are dark all winter. A nurse who works nearby may have to drive for an hour, because nothing in the village is within reach of a nurse's pay."]),
               'D': ('Should the state build again?', [
                   "In 1967 councils in England completed about 154 500 homes. Whole new towns were being laid out at the time, and families left crowded streets for houses with gardens. Today councils build very few. Only about 12 200 homes for social rent were added in 2024/25. The charity Shelter wants 90 000 a year for ten years. At the present rate it would take more than a century to house everyone on the waiting list.",
                   "Supporters point out that the government already pays for housing. It does so through benefits that go to private landlords and through hotel bills. A home that is built once can be rented out for sixty years. Building also creates jobs, and children who stay in one place do better at school.",
                   "Critics ask where the money, the land and the workers would come from. If builders are already busy, council homes may simply replace private ones. Some estates of the 1960s were built so badly that they were pulled down after thirty years. Low rents that last for life may also discourage people from moving to a new job. 'Give planning permission to those who want to build, and help with the rent to those who cannot pay it,' says one economist. 'The state does not need to own the bricks.'"])},
        figs=[f1, f2, f3],
        q31='in Extract B suggest that the housing problem in England has become worse since the early 2000s',
        s31=['What "worse" may mean: homes that are less affordable, too few new homes, or less choice for people on low incomes',
             'Figure 2: the ratio of prices to earnings rose from 5.1 in 2002 to 9.1 in 2021, so a home cost far more years of pay; in 2025 it was still 7.6, about 49% higher than in 2002',
             'Figure 3: the share of social rented homes fell from 20.0% in 2001 to 16.3% in 2025, while private renting almost doubled from 10.1% to 19.5%, so more households have less secure and often dearer homes',
             'Figure 1: new supply fell from about 224 000 in 2007/08 to 131 000 in 2012/13, and it has fallen again since 2019/20',
             'Against: affordability has improved since 2021 (9.1 to 7.6), and private renting was slightly lower in 2025 than in 2015',
             'Against: supply in 2025/26 (about 204 000) was higher than in 2000/01 (about 132 000), and it reached a peak of 249 000 in 2019/20',
             'Limits of the data: a median for all England hides large differences between regions; Figure 1 shows only selected years; there is nothing on rents, interest rates, the number of households or the quality of homes. A lower ratio does not help if mortgage rates are higher',
             'Judgement: in most respects the problem is worse than in the early 2000s, above all for people who need to rent, but it has eased for buyers since 2021'],
        q32='Explain the factors that may have caused the price of housing in England to rise faster than earnings.',
        s32=['Diagram: demand shifts right along an inelastic supply curve, so price rises a lot and quantity only a little',
             'Demand: more households ([[C:more people live alone]]) and a growing population',
             'Demand: low interest rates cut the monthly cost of a mortgage ([[C:interest rates were close to zero]]), and housing has a positive income elasticity of demand',
             'Demand: homes bought as an investment and as second homes ([[C:buy homes as an investment]]); tax rules that favour owning',
             'Expectations: people buy sooner when they expect prices to rise, which pushes prices up (speculation)',
             'Supply is price inelastic: planning rules, protected land and a shortage of skilled workers ([[C:too few bricklayers and electricians]])',
             'Market power: large builders may sell homes slowly to keep prices up ([[C:release homes slowly]])',
             'Homes already built are most of the supply; owners who do not want to move keep them off the market ([[C:paying stamp duty]])',
             'Fewer council homes push more people into the private market, and landlords compete with first-time buyers',
             'Earnings grew slowly because productivity growth was weak after 2008',
             'Explanation is wanted, not evaluation. Each factor should be linked to demand, supply or elasticity and then to price'],
        choice='the government should pay for a large programme of new council homes',
        s33=['Definitions: council (social) housing, merit good, market failure, government failure, opportunity cost',
             'For: the market does not provide decent homes for people on low incomes; good housing has external benefits for health, education and work ([[D:do better at school]])',
             'For: 1.3 million households are waiting ([[A:waiting for a council or housing association home]]) and the social share of homes has fallen from 20.0% to 16.3% (Figure 3)',
             'For: it may save money later on hotels and benefits ([[D:through hotel bills]]); the homes are an asset that earns rent',
             'Diagram: supply of housing shifts right, so price and rent fall and quantity rises; or AD shifts right through government spending and the multiplier, with a later rise in LRAS as workers can move',
             'Against: a high cost when public debt is already close to the size of the economy; opportunity cost in health or education',
             'Against: with few spare workers and little land, council homes may crowd out private ones ([[D:council homes may simply replace private ones]]), so total supply rises by less',
             'Against: government failure: poor information about where homes are needed, and badly built estates ([[D:pulled down after thirty years]])',
             'Against: rents below the market price create excess demand and waiting lists, and may reduce the geographical mobility of labour',
             'Alternatives: planning reform, a tax on empty land or second homes, training for building workers, higher housing benefit, subsidies to housing associations',
             'Evaluation: planning reform costs little but helps low-income families slowly, since builders sell at market prices; housing benefit works at once but may raise rents when supply is inelastic',
             'The effect depends on the size of the programme, where the homes are built, spare capacity in building and the quality of planning. Need is greatest where the ratio is highest, such as London (10.6)',
             'Examples: councils in the 1950s and 1960s; Vienna, where a large share of homes are owned or supported by the city; the right to buy since 1980, which cut the number of council homes',
             'A clear recommendation that is supported by the extracts, and an overall assessment. A mixed recommendation, such as council homes in the areas of greatest need together with planning reform, is as good as yes or no'],
        real='Real, looked up on 28 Dec 2026: net additional dwellings 2025 to 2026 and dwelling stock estimates 2025 (gov.uk); house prices, earnings and ratios (ONS; the 2002 ratio is worked out from £106,000 and £20,739); the waiting list, temporary accommodation and social rent figures as published by Shelter in June 2026. The people quoted are invented.')
