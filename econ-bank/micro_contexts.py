"""Micro Section A contexts (Paper 1 style). Data is illustrative unless the source line says it is real."""
from lib import *

def table(title, head, rows, source):
    w = [max(len(str(r[i])) for r in [head] + rows) for i in range(len(head))]
    fmt = lambda r: " | ".join(str(c).ljust(w[i]) for i, c in enumerate(r)).rstrip()
    return "\n".join([title, "", fmt(head)] + [fmt(r) for r in rows] + ["", source])

ITEMS = []

# ---------------------------------------------------------------- M2 disposable vapes (market failure)
years = [2021, 2022, 2023, 2024]
adult = [7.1, 8.3, 9.1, 9.7]; youth = [4.0, 7.0, 7.6, 7.2]; binned = [1.3, 2.6, 5.0, 8.2]
vape_p = [5.50, 4.99, 4.50, 3.99]; cig_p = [12.00, 12.70, 14.20, 15.50]
idx = round(binned[-1] / 3.6 * 100, 2); assert f"{binned[-1]/3.6*100:.2f}" == "227.78"
vape_chg = (vape_p[-1] / vape_p[0] - 1) * 100; cig_chg = (cig_p[-1] / cig_p[0] - 1) * 100
assert f"{vape_chg:.1f}" == "-27.5" and f"{cig_chg:.1f}" == "29.2"
t1 = table("Table 1: Vaping in Great Britain and disposable vapes thrown away in the UK, 2021 to 2024",
           ["Year", "Adults (18+) who vape (%)", "11 to 17 year olds who vape (%)", "Disposable vapes thrown away per week (millions)"],
           [[y, a, b, c] for y, a, b, c in zip(years, adult, youth, binned)],
           "Source: Areté illustrative data, modelled on ASH and Material Focus surveys")
f1 = table("Figure 1: Average retail price of a disposable vape and of a pack of 20 cigarettes in the UK, 2021 to 2024 (£)",
           ["Year", "Disposable vape", "Pack of 20 cigarettes"],
           [[y, f"{a:.2f}", f"{b:.2f}"] for y, a, b in zip(years, vape_p, cig_p)],
           "Source: Areté illustrative data")
B = [
"Disposable vapes have become one of the fastest-growing consumer products in the UK.",
"Sold in bright colours and sweet flavours such as 'blue razz' and 'gummy bear', they",
"cost less than a cinema ticket and are easy to buy from corner shops. Each one",
"contains a small lithium battery, plastic and nicotine, but most are used for a few",
"days and then thrown away with general waste rather than recycled.",
"Councils report that batteries crushed in bin lorries and recycling centres have",
"started hundreds of fires. The lithium inside the vapes thrown away in a single year",
"could make the batteries for thousands of electric cars. Doctors also warn that",
"nicotine is highly addictive and that the long-term health effects of vaping are not",
"yet known. Many teenagers say they did not realise how much nicotine their vape",
"contained, and some started vaping without ever having smoked.",
"In June 2025, the sale of disposable vapes was banned in England, Scotland and Wales.",
"Supporters said the ban would cut waste and make vaping less attractive to children.",
"Critics pointed out that many users simply switched to cheap refillable vapes, and",
"that trading standards officers were already struggling to stop illegal sales.",
]
C = [
"Vapes contain no tobacco, and public health experts agree that vaping is far less",
"harmful than smoking. Around one in ten adults in Great Britain now vapes, and many",
"of them are former smokers who used vapes to quit. Each smoker who quits saves the",
"NHS money and reduces the harm that second-hand smoke causes to others. Some",
"economists therefore warn that making vapes too expensive or hard to buy could push",
"people back to cigarettes.",
"From October 2026, a new duty will add £2.20 to the price of every 10ml of vaping",
"liquid, and the Tobacco and Vapes Bill will allow ministers to restrict flavours,",
"packaging and displays in shops. The government argues that the money raised can",
"fund enforcement and stop-smoking services.",
"However, the duty will be collected only on legal products. Trading standards",
"officers estimate that a large share of vapes sold to under-18s are already illegal",
"imports that break limits on nicotine strength. 'Banning products never works,' said",
"one retail economist. 'A tax that makes vapers pay the full cost of the harm they",
"cause would be far more effective, because it changes behaviour while keeping",
"vaping legal and regulated.'",
]
q03 = "the long-term health effects of vaping are not yet known"
q04 = "A tax that makes vapers pay the full cost of the harm they cause would be far more effective"
ITEMS.append(context(
 "econ-mock-feb27-A-micro-02", "micro", "Market failure", "Externalities and information failure",
 "AQA 2023 P1 Q01–Q04 (Context 1: electric cars and battery production); 01 twins Q01 (index against a given base-year value); 04 style: AQA 2018 P1 Q10 (regulation vs taxation)",
 "Context: Disposable vapes", t1 + "\n\n" + f1,
 [("Extract B: Disposable vapes, a cheap thrill with hidden costs", B, ILLUS_X + ", 2025"),
  ("Extract C: Ban or tax?", C, ILLUS_X + ", 2025")],
 [
  {"label": "01", "q": "Using the data in Extract A (Table 1), calculate the index of the number of disposable vapes thrown away per week in 2024 if, in the base year, 3.6 million disposable vapes were thrown away per week. Give your answer to two decimal places.",
   "scheme": calc2("227.78 (an index has no units)", "8.2 / 3.6 x 100 = 227.777...",
                   "the right answer with wrong rounding (227.8 or 228); OR the right answer written with units (227.78% or 227.78 million); OR a correct method (8.2 / 3.6 x 100) with a wrong answer")},
  {"label": "02", "q": "Explain how the data in Extract A (Table 1 and Figure 1) show that disposable vapes may have become more attractive to young people between 2021 and 2024.",
   "scheme": L4() + [
     note("Relevant: attractiveness shown by price relative to substitutes and by take-up among 11 to 17 year olds"),
     note("Disposable vape price fell every year, from £5.50 to £3.99, about 27.5%, while a pack of 20 cigarettes rose from £12.00 to £15.50, about 29.2%: vapes became much cheaper relative to their closest substitute"),
     note("Share of 11 to 17 year olds who vape rose from 4.0% to 7.6% in 2023 (almost doubling) before dipping slightly to 7.2% in 2024"),
     note("Disposable vapes thrown away per week rose from 1.3 million to 8.2 million, more than six times, suggesting rapidly rising use of disposables"),
     note("Youth vaping grew faster in proportion than adult vaping (4.0 to 7.2 is +80%; 7.1 to 9.7 is about +37%)"),
     note("Good answers may note: the data does not show who bought the disposables, the youth rate fell slightly in 2024, and correlation is not proof that price caused the rise")]},
  {"label": "03", "q": f"Extract B ({lines_of(B, q03)}) states that '{q03}'.\n\nWith the help of a diagram, explain why a free market is likely to lead to the over-consumption of disposable vapes.",
   "scheme": L9() + [
     note("Suggested diagram: negative consumption externality, MPB above MSB, market output Q1 where MPB = MPC = MSC, social optimum Q* where MSB = MSC, welfare loss triangle between Q* and Q1. A demerit good diagram (perceived vs actual benefit) is equally credited"),
     note("Market failure: misallocation of resources; consumers decide on private costs and benefits only"),
     note("External costs: battery fires in bin lorries and recycling centres, lost lithium (lines 6–8), litter; costs to councils and taxpayers not paid by the vaper"),
     note("Demerit good and information failure: users under-estimate the private harm (addiction, unknown long-term effects, nicotine content not understood, lines 8–11), so perceived benefit exceeds actual benefit"),
     note("Present bias and addiction (behavioural): young people discount future health costs"),
     note("Cheap price and marketing to young people (lines 1–3) raise demand further"),
     note("So the quantity consumed exceeds the socially optimal quantity; welfare loss")]},
  {"label": "04", "q": f"Extract C ({lines_of(C, q04)}) states that '{q04}'.\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that a tax is a better way than a ban to reduce the harm caused by vaping.",
   "scheme": L25() + [
     note("Definitions: indirect (specific) tax; ban as regulation; internalising an externality; demerit good"),
     note("Context: disposables thrown away per week rose 1.3 to 8.2 million; youth vaping 4.0% to 7.2%; vape prices fell 27.5% while cigarettes rose 29.2%; disposables banned June 2025; duty of £2.20 per 10ml from October 2026"),
     note("Case for a tax: internalises the external cost (supply shifts left by the tax, output moves towards Q*); 'polluter pays'; keeps a legal regulated product for adults quitting smoking; revenue for enforcement and stop-smoking services (Extract C lines 9–10)"),
     note("  o the size of the effect depends on PED: young people's demand may be more price elastic (low incomes), adults' addicted demand inelastic, so a tax raises revenue but cuts consumption little"),
     note("  o hard to set the tax equal to the marginal external cost (information problem); regressive"),
     note("Case for a ban: a ban removes disposables entirely, so the waste and fire costs from that product end; simple signal; appropriate when external costs are high and substitutes exist"),
     note("  o but users switch to refillables (Extract B line 14), so harm from nicotine continues; illegal market grows with no quality control or tax revenue (Extract C lines 11–13); enforcement cost"),
     note("Vaping also has a positive side: it is a substitute for smoking, so too high a tax or a wide ban can raise smoking (Extract C lines 1–6), a government failure"),
     note("Other policies: regulation of flavours, packaging, displays and nicotine strength; age checks and fines; deposit-return or producer responsibility for batteries; information campaigns and nudges"),
     note("Market failure arguments: negative externalities, demerit good, information failure, addiction"),
     note("Government failure arguments: unintended consequences (black market, switching to cigarettes), enforcement costs, information to set the right tax, regressive effects"),
     note("Evaluation: depends on which harm is targeted (waste vs health vs youth uptake), PED of different groups, enforcement, availability of substitutes; a combination (ban disposables, tax and regulate refillables) may be best"),
     note("An overall assessment of whether a tax is better than a ban to reduce the harm caused by vaping")]},
 ],
 "Data in Extracts A to C is illustrative, written for Areté. The June 2025 ban on disposable vapes, the £2.20 per 10ml duty from October 2026 and the Tobacco and Vapes Bill are real."))

# ---------------------------------------------------------------- M3 cocoa (price determination and elasticity)
yrs = [2019, 2020, 2021, 2022, 2023, 2024]
price = [2340, 2370, 2430, 2390, 3280, 7800]
seasons = ["2019/20", "2020/21", "2021/22", "2022/23", "2023/24"]
prod = [4.8, 5.2, 4.9, 5.0, 4.4]; grind = [4.6, 4.9, 5.0, 4.9, 4.8]
pc = (price[-1] - price[3]) / price[3] * 100; assert f"{pc:.1f}" == "226.4", pc
f1 = table("Figure 1: World price of cocoa beans, annual average, 2019 to 2024 (US$ per tonne)",
           ["Year", "Price (US$ per tonne)"], [[y, f"{p:,}"] for y, p in zip(yrs, price)],
           "Source: Areté illustrative data, modelled on International Cocoa Organization prices")
t1 = table("Table 1: World production and grindings of cocoa beans, 2019/20 to 2023/24 (million tonnes)",
           ["Season", "Production", "Grindings (beans processed)"], [[s, a, b] for s, a, b in zip(seasons, prod, grind)],
           "Source: Areté illustrative data, modelled on International Cocoa Organization estimates")
B = [
"Around 60% of the world's cocoa is grown in just two West African countries, Côte",
"d'Ivoire and Ghana, mostly on small family farms of a few hectares. In the 2023/24",
"season, unusually heavy rain followed by drought, together with the spread of a",
"virus that kills cocoa trees, led to the worst harvest for years.",
"Many of the trees are old and yield less each year, but farmers earn so little that",
"few can afford to replace them. In both countries, a state marketing board sets the",
"price that farmers receive at the start of each season. When world prices soared,",
"farmers were still paid the lower official price, so they had little reason to plant",
"more and some smuggled beans across the border to sell at higher prices.",
"Even when farmers do decide to expand, supply cannot respond quickly: cocoa trees",
"take three to five years to produce their first pods. Meanwhile, the stocks of beans",
"held by traders and chocolate makers fell to their lowest level for decades.",
]
C = [
"Chocolate makers have responded to record cocoa prices in different ways. Some have",
"raised prices, others have made bars smaller, and some have cut the cocoa content of",
"their products, replacing it with other fats and fillings. Sales volumes of chocolate",
"in some markets have fallen, but by much less than prices have risen.",
"Higher prices are already encouraging new planting in Latin America, especially in",
"Ecuador and Brazil, where large plantations use high-yield trees. Some traders",
"expect prices to fall back as new supply arrives and as buyers use less cocoa.",
"Not everyone wants to wait. Campaigners argue that West African farmers, many of",
"whom live in poverty, need guaranteed minimum prices and help to replant, and some",
"economists have called for international buffer stocks to smooth out the large",
"swings in prices. Others say government intervention caused part of the problem in",
"the first place. 'High prices are the cure for high prices,' said one commodity",
"analyst. 'If governments leave it to the market, the cocoa shortage will sort",
"itself out.'",
]
q03 = "cocoa trees take three to five years to produce their first pods"
q04 = "If governments leave it to the market, the cocoa shortage will sort itself out."
ITEMS.append(context(
 "econ-mock-feb27-A-micro-03", "micro", "Price determination in a competitive market", "Supply shocks, elasticity and price volatility",
 "AQA 2019 P1 Q01–Q04 (Context 1: the market for sand); 01 twins Q01 (percentage change in price); 03 twins AQA 2024 P1 Q03 (elasticity and price change, with a diagram); 04 twins 2019 P1 Q04 (market forces vs government intervention)",
 "Context: The cocoa market", f1 + "\n\n" + t1,
 [("Extract B: Why the world ran short of cocoa", B, ILLUS_X + ", 2025"),
  ("Extract C: Will the market fix the cocoa shortage?", C, ILLUS_X + ", 2025")],
 [
  {"label": "01", "q": "Using the data in Extract A (Figure 1), calculate the percentage change in the world price of cocoa beans between 2022 and 2024. Give your answer to one decimal place.",
   "scheme": calc2("226.4% (an increase)", "(7 800 − 2 390) / 2 390 x 100 = 226.36...",
                   "the right answer with wrong rounding (226.36% or 226%); OR the right answer without the % sign; OR a correct method with a wrong answer")},
  {"label": "02", "q": "Explain how the data in Extract A (Figure 1 and Table 1) show that a fall in supply was the main cause of the rise in the price of cocoa beans.",
   "scheme": L4() + [
     note("Relevant: price rises when demand exceeds supply; production is a measure of supply, grindings a measure of demand"),
     note("Production fell from 5.0 to 4.4 million tonnes between 2022/23 and 2023/24, a fall of 0.6 million tonnes (12%), the lowest in the data"),
     note("Grindings (demand) barely changed: 4.9 to 4.8 million tonnes, so demand did not rise"),
     note("Production went from a surplus of 0.1 million tonnes over grindings in 2022/23 to a deficit of 0.4 million tonnes in 2023/24, and the price rose from US$2 390 (2022) to US$3 280 (2023) and US$7 800 (2024)"),
     note("Earlier, when production was at or above grindings (e.g. 2019/20 to 2020/21 surpluses of 0.2 and 0.3), the price was stable at around US$2 340 to US$2 430"),
     note("Good answers may note: seasons and calendar years do not line up exactly, and stocks (not shown) and expectations also affect price")]},
  {"label": "03", "q": f"Extract B ({lines_of(B, q03)}) states that '{q03}'.\n\nWith the help of a diagram, explain why a poor harvest can cause a large rise in the world price of cocoa.",
   "scheme": L9() + [
     note("Suggested diagram: supply shifts left (S1 to S2) against a steep (price inelastic) demand curve; price rises from P1 to P2 by much more than quantity falls (Q1 to Q2). A comparison with a flatter demand curve showing a smaller price rise is credited"),
     note("Poor harvest (weather, disease, old trees, lines 2–5) shifts supply left: at each price less is available"),
     note("Excess demand at the old price; price rises to ration the smaller supply"),
     note("Demand is price inelastic: few close substitutes for cocoa in chocolate, cocoa a small share of the final price of a bar, habit; so a large price rise is needed to cut quantity demanded"),
     note("Supply is price inelastic in the short run: trees take three to five years to bear pods, so other farmers cannot quickly increase output in response to the higher price"),
     note("Low stocks (lines 11–12) mean stored beans cannot cushion the shortage"),
     note("Fixed farm-gate prices (lines 6–9) mean the price signal does not reach growers, weakening the supply response further")]},
  {"label": "04", "q": f"Extract C ({lines_of(C, q04)}) states that '{q04}'\n\nUsing the data in the extracts and your knowledge of economics, assess the view that the shortage of cocoa is a problem best solved by market forces, rather than through government intervention.",
   "scheme": L25() + [
     note("Definitions: market forces and the price mechanism (signalling, rationing, incentive functions); government intervention (buffer stocks, minimum prices, subsidies, state marketing boards)"),
     note("Context: price up 226.4% between 2022 and 2024; production down 12% in 2023/24; supply concentrated in two countries"),
     note("Case for market forces: high price rations scarce beans; signals and incentivises new planting in Ecuador and Brazil (Extract C lines 5–7); buyers economise (smaller bars, less cocoa content, lines 1–3); in the long run supply becomes more elastic and price falls"),
     note("  o government intervention caused part of the problem: fixed farm-gate prices blocked the price signal and encouraged smuggling (Extract B lines 6–9), a government failure"),
     note("Case for intervention: supply is inelastic in the short run, so the market takes years to adjust and prices are volatile; volatility harms poor farmers (incomes, investment) and consumers"),
     note("  o buffer stocks could smooth prices: buy and store in surplus years, sell in shortage years (diagram with a price band); but costly, needs accurate forecasting of the long-run average price, risk of collapse if the floor is set too high"),
     note("  o minimum prices for farmers: higher incomes and investment, but possible excess supply if set above equilibrium"),
     note("  o help to replant and fight disease: tackles the cause; positive externalities of R&D; time lags"),
     note("Inequality: market forces may solve the shortage by moving production away from poor West African farmers; equity vs efficiency"),
     note("Market failure arguments: imperfect information, poor access to credit, short-termism of very poor farmers, environmental costs of new plantations (deforestation)"),
     note("Government failure arguments: marketing boards' fixed prices, cost and information problems of buffer stocks, corruption and smuggling"),
     note("Evaluation: depends on the time period, elasticities, whether the cause is weather (temporary) or disease and ageing trees (structural), the objective (stable prices vs efficient allocation vs farmers' incomes)"),
     note("An overall assessment of whether the shortage is best solved by market forces rather than government intervention")]},
 ],
 "Data in Extracts A to C is illustrative, written for Areté, modelled on real 2023 to 2025 events in the cocoa market."))

# ---------------------------------------------------------------- M4 youth minimum wage (labour market)
yrs = [2021, 2022, 2023, 2024, 2025]
nlw = [8.91, 9.50, 10.42, 11.44, 12.21]; yr18 = [6.56, 6.83, 7.49, 8.60, 10.00]
u1824 = [12.5, 9.8, 10.3, 11.6, 12.4]; uall = [4.8, 3.8, 4.0, 4.3, 4.7]
r = yr18[-1] / nlw[-1] * 100; assert f"{r:.1f}" == "81.9", r
r0 = yr18[0] / nlw[0] * 100; assert f"{r0:.1f}" == "73.6"
assert f"{(yr18[-1]/yr18[0]-1)*100:.1f}" == "52.4" and f"{(nlw[-1]/nlw[0]-1)*100:.1f}" == "37.0"
t1 = table("Table 1: Statutory minimum hourly wage rates in the UK, April 2021 to April 2025 (£)",
           ["April", "National Living Wage*", "18 to 20 year old rate"],
           [[y, f"{a:.2f}", f"{b:.2f}"] for y, a, b in zip(yrs, nlw, yr18)],
           "*Age 23 and over from 2021 to 2023; age 21 and over from 2024.\nSource: GOV.UK (real rates)")
f1 = table("Figure 1: Unemployment rate, people aged 18 to 24 and all people aged 16 and over, UK, 2021 to 2025 (%)",
           ["Year", "Aged 18 to 24", "All aged 16 and over"],
           [[y, a, b] for y, a, b in zip(yrs, u1824, uall)],
           "Source: Areté illustrative data, modelled on ONS Labour Force Survey")
B = [
"Every April, the minimum wage rises on the advice of the Low Pay Commission, an",
"independent body made up of employers, trade unionists and economists. Until",
"recently, workers aged 18 to 20 were paid a much lower rate than older workers, on",
"the grounds that they were less experienced and at greater risk of unemployment.",
"The government now plans to remove the separate rate, so that every adult worker",
"receives the National Living Wage. In April 2025, the 18 to 20 year old rate rose by",
"16.3%, the largest increase since the minimum wage was introduced in 1999.",
"Employers in hospitality and retail, which employ more young people than any other",
"sectors, say that the timing could hardly be worse. In the same month, employers'",
"National Insurance contributions also rose, and many firms report that they have",
"cut hours, frozen hiring or replaced staff with self-service tills and apps.",
"Nearly one million young people in the UK are not in education, employment or",
"training, and economists worry that a spell of unemployment early in a career can",
"reduce a person's earnings for many years afterwards.",
]
C = [
"Supporters of equal pay for young adults point out that an 18-year-old pays the same",
"rent and food bills as a 30-year-old. When the National Living Wage was introduced in",
"2016, many economists predicted large job losses, but research has found little",
"evidence that this happened. One explanation is that many employers of low-paid",
"workers have monopsony power, so a higher minimum wage can raise both pay and",
"employment. Higher pay may also reduce staff turnover and raise productivity.",
"Others are less optimistic. Young workers are often the first to be replaced when",
"labour costs rise, because they have the least experience and the fewest skills.",
"Employers already pay no National Insurance on most of the earnings of workers",
"under 21, but that has not stopped youth unemployment from rising. Instead of higher",
"wage floors, some economists argue for more apprenticeships, better careers advice",
"and a guaranteed job or training place for every young person who is out of work.",
"'Paying an 18-year-old the same as a 30-year-old will price the least experienced",
"out of work,' warned one business group.",
]
assert f"{(10.00/8.60-1)*100:.1f}" == "16.3"
q03 = "cut hours, frozen hiring or replaced staff with self-service tills and apps"
q04 = "Paying an 18-year-old the same as a 30-year-old will price the least experienced out of work"
ITEMS.append(context(
 "econ-mock-feb27-A-micro-04", "micro", "The labour market", "Minimum wages and youth employment",
 "AQA 2023 P1 Q05–Q08 (Context 2: in-work poverty); 01 twins AQA 2018 P1 Q05 (one value as a percentage of another); 03 twins 2023 P1 Q07 (diagram, labour market); 04 style: AQA 2019 P1 Q14 (national minimum wage)",
 "Context: Minimum wages for young workers", t1 + "\n\n" + f1,
 [("Extract B: Young workers get the biggest pay rise in the minimum wage's history", B, ILLUS_X + ", 2025"),
  ("Extract C: Fair pay or fewer jobs?", C, ILLUS_X + ", 2025")],
 [
  {"label": "01", "q": "Using the data in Extract A (Table 1), calculate the minimum wage rate for 18 to 20 year olds in April 2025 as a percentage of the National Living Wage. Give your answer to one decimal place.",
   "scheme": calc2("81.9%", "10.00 / 12.21 x 100 = 81.90...",
                   "the right answer with wrong rounding (81.90% or 82%); OR the right answer without the % sign; OR a correct method with a wrong answer")},
  {"label": "02", "q": "Explain how the data in Extract A show that rises in the minimum wage for young workers may have reduced their chances of finding a job.",
   "scheme": L4() + [
     note("Relevant: a minimum wage above the market-clearing wage reduces the quantity of labour demanded; unemployment rate as the measure"),
     note("The 18 to 20 rate rose from £6.56 to £10.00 (about 52.4%), faster than the National Living Wage (£8.91 to £12.21, about 37.0%); it rose from 73.6% to 81.9% of the NLW"),
     note("From 2022, unemployment of 18 to 24 year olds rose every year, from 9.8% to 12.4% (+2.6 percentage points), while the overall rate rose by less, 3.8% to 4.7% (+0.9 pp)"),
     note("The gap between youth and overall unemployment widened from 6.0 pp (2022) to 7.7 pp (2025)"),
     note("The biggest youth wage rises (2024 and 2025) coincide with the highest youth unemployment since 2021"),
     note("Good answers may note limits: 2021 youth unemployment was high (12.5%) with lower wages, showing other causes such as the pandemic and the economic cycle; the age bands differ (18 to 20 rate vs 18 to 24 unemployment); correlation is not causation")]},
  {"label": "03", "q": f"Extract B ({lines_of(B, q03)}) states that some employers have '{q03}'.\n\nWith the help of a diagram, explain how a minimum wage set above the equilibrium wage may lead to unemployment among young workers.",
   "scheme": L9() + [
     note("Suggested diagram: competitive labour market for young workers, wage on the vertical axis, quantity of labour on the horizontal; minimum wage Wmin above equilibrium W*; quantity demanded falls to Ld, quantity supplied rises to Ls; unemployment = Ls − Ld"),
     note("Demand for labour is derived demand and depends on MRP; at a higher wage, fewer young workers' MRP covers their wage"),
     note("Firms substitute capital for labour (self-service tills and apps, line 11) and older, more experienced workers for younger ones"),
     note("Higher wage attracts more young people into the labour market (extension of supply), adding to the excess supply"),
     note("Size of the unemployment depends on the wage elasticity of demand: more elastic where labour is a large share of costs (hospitality, retail), substitutes exist and product demand is price elastic"),
     note("Added labour costs from National Insurance rises (lines 9–10) shift labour demand left, worsening the effect")]},
  {"label": "04", "q": f"Extract C ({lines_of(C, q04)}) states that '{q04}.'\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that the minimum wage for 18 to 20 year olds should be raised to the same level as the National Living Wage.",
   "scheme": L25() + [
     note("Definitions: National Living Wage; youth rate; minimum wage as a price floor in the labour market"),
     note("Context: youth rate £10.00 vs NLW £12.21 in 2025 (81.9%); 18 to 24 unemployment 12.4% and rising; nearly one million NEETs; hospitality and retail most exposed"),
     note("Case for: equity, same living costs (Extract C lines 1–2); reduces in-work poverty; monopsony employers: a floor between the monopsony wage and the competitive wage raises both W and L (diagram); efficiency wages, lower turnover, higher productivity (line 6)"),
     note("  o evidence that the NLW since 2016 caused little job loss (lines 2–4); higher incomes raise demand via spending"),
     note("Case against: in a competitive market a floor above equilibrium causes unemployment, especially among the least skilled (lines 7–8); scarring effects of early unemployment (Extract B lines 12–14)"),
     note("  o firms substitute capital (tills, apps) and older workers; cut hours; higher prices for consumers; firms' costs also rising from NICs"),
     note("  o young people's MRP is lower (less experience); the rate already rose 52.4% since 2021 against rising youth unemployment"),
     note("Alternatives: apprenticeships and training to raise MRP; youth job guarantee; employment subsidies; keep a youth rate but narrow it gradually; in-work benefits"),
     note("Market failure arguments: monopsony power, information failure, positive externalities of early work experience, inequality"),
     note("Government failure arguments: setting the right level is hard; unintended job losses and reduced hours; regional differences in wages (London vs elsewhere)"),
     note("Evaluation: depends on how far above equilibrium the new rate is, the degree of monopsony power, the wage elasticity of demand by sector and region, the state of the economy, and the time period"),
     note("An overall assessment of whether the 18 to 20 rate should be raised to the NLW")]},
 ],
 "Minimum wage rates in Table 1 are real (GOV.UK). Unemployment figures and the extracts are illustrative, written for Areté."))

# ---------------------------------------------------------------- M5 resident doctors (monopsony and unions)
yd = [2015, 2018, 2021, 2022, 2023, 2024]
pay = [41000, 42500, 44800, 45700, 48600, 52300]; cpi = [100.0, 105.9, 111.6, 121.7, 130.5, 133.9]
real24 = pay[-1] / cpi[-1] * 100; assert round(real24) == 39059, real24
real23 = pay[4] / cpi[4] * 100; assert round(real23) == 37241
assert f"{(pay[4]/pay[0]-1)*100:.1f}" == "18.5" and f"{(real23/pay[0]-1)*100:.1f}" == "-9.2"
t1 = table("Table 1: Average basic pay of resident doctors in England (£ per year, nominal) and the consumer prices index (CPI, 2015 = 100), 2015 to 2024",
           ["Year", "Average basic pay (£)", "CPI (2015 = 100)"], [[y, f"{p:,}".replace(",", " "), f"{c:.1f}"] for y, p, c in zip(yd, pay, cpi)],
           "Source: pay, Areté illustrative data; CPI, ONS (real annual averages, rounded)")
f1 = table("Figure 1: Days of strike action by resident doctors in England, 2023 to 2025",
           ["Year", "Strike days"], [[2023, 30], [2024, 16], [2025, 5]],
           "Source: Areté illustrative data")
B = [
"The NHS employs almost all of the resident doctors in England, the doctors who are",
"still training to become consultants or GPs. Becoming a doctor takes at least five",
"years at medical school followed by years of training on the job, so the number of",
"doctors cannot be increased quickly. Pay is set by the government after advice from",
"an independent pay review body.",
"In 2023, the British Medical Association (BMA), the doctors' trade union, began a",
"series of strikes, arguing that pay had fallen sharply in real terms since 2008. The",
"government agreed a rise of about 22% over two years in 2024, and a further 5.4% in",
"2025, but the BMA continued to campaign for 'full pay restoration'. Thousands of",
"doctors each year apply for the paperwork needed to work abroad, many of them in",
"Australia and New Zealand, where pay is higher.",
]
C = [
"Supporters of the doctors argue that the NHS has used its position as almost the",
"only employer of doctors to hold down their pay. Economic theory suggests that a",
"trade union facing a monopsony employer can raise both pay and the number of people",
"employed, by removing the employer's incentive to restrict hiring.",
"Others point to the cost. Each 1% rise in doctors' pay costs the NHS hundreds of",
"millions of pounds, money that could be spent on more staff or equipment. Strikes",
"have also led to well over a million hospital appointments and operations being",
"rescheduled, harming patients who are not part of the dispute.",
"Some health economists argue that pay is only part of the problem. They say that",
"the NHS should also create more specialty training places, improve rotas and working",
"conditions, and recruit more doctors from abroad. The BMA disagrees: 'The NHS has",
"used its power as almost the only employer of doctors to hold down their pay for too",
"long. Paying doctors properly is the only way to keep them in the NHS.'",
]
q03 = "the doctors' trade union, began a series of strikes"
q04 = "Paying doctors properly is the only way to keep them in the NHS."
ITEMS.append(context(
 "econ-mock-feb27-A-micro-05", "micro", "The labour market", "Monopsony and trade unions",
 "AQA 2024 P1 Q05–Q08 (Context 2: trade unions and public sector pay); 01 twins AQA 2024 P1 Q01 (calculation in real terms); 03 twins AQA 2022 P1 Q03 ('analyse how a trade union might achieve higher pay for its members'); 04 style: AQA 2023 P1 Q12 (monopsony and trade union power)",
 "Context: Resident doctors' pay", t1 + "\n\n" + f1,
 [("Extract B: Why resident doctors went on strike", B, ILLUS_X + ", 2025"),
  ("Extract C: Is higher pay the answer?", C, ILLUS_X + ", 2025")],
 [
  {"label": "01", "q": "Using the data in Extract A (Table 1), calculate the average basic pay of resident doctors in 2024 in real terms at 2015 prices. Give your answer to the nearest pound.",
   "scheme": calc2("£39 059", "52 300 / 133.9 x 100 = 39 058.999...",
                   "the right answer with wrong rounding (£39 058.99 or £39 000); OR the right answer without the £ sign; OR a correct method with a wrong answer") + [note("52 300 x 133.9 / 100 (multiplying by the index) is not a correct method: 0 marks")]},
  {"label": "02", "q": "Explain how the data in Extract A (Table 1) show that the pay of resident doctors fell in real terms between 2015 and 2023.",
   "scheme": L4() + [
     note("Relevant: real pay is nominal pay adjusted for inflation; it falls when prices rise faster than nominal pay"),
     note("Nominal pay rose from £41 000 to £48 600, about 18.5%"),
     note("CPI rose from 100.0 to 130.5, so prices rose 30.5%, faster than pay"),
     note("Real pay in 2023 at 2015 prices = 48 600 / 1.305 = about £37 241, about 9.2% below the £41 000 of 2015"),
     note("The biggest squeeze came in 2022 (pay +2.0%, from £44 800 to £45 700, while CPI rose about 9.1%, from 111.6 to 121.7)"),
     note("Good answers may note that real pay recovered partly in 2024 (about £39 059 at 2015 prices) and that basic pay excludes overtime and extra-hours payments")]},
  {"label": "03", "q": f"Extract B ({lines_of(B, q03)}) states that the British Medical Association, '{q03}'.\n\nWith the help of a diagram, analyse how a trade union might achieve higher pay for its members when the employer is a monopsony.",
   "scheme": L9() + [
     note("Suggested diagram: monopsony labour market with MCL above ACL (supply), MRP (demand); monopsony employs where MCL = MRP at Lm and pays Wm from the supply curve; union sets a wage Wu (between Wm and the MRP at the competitive level) making the MCL horizontal up to the supply curve; employment rises to Lu and wage rises"),
     note("Monopsony: a single or dominant buyer of labour; to hire more it must raise the wage for all, so the marginal cost of labour exceeds the wage"),
     note("Profit-maximising monopsonist restricts employment and pays below the competitive wage and below MRP"),
     note("Union collective bargaining fixes a wage floor: the employer can hire up to the supply curve at that wage, so the incentive to restrict hiring is removed; both W and L can rise (bilateral monopoly)"),
     note("Bargaining power from the threat or use of strikes (Extract B lines 6–7); costs to the employer of disruption"),
     note("Limits: if the union pushes the wage above the competitive level, employment falls; public sector budgets and the government's willingness to pay; inelastic supply of doctors in the short run")]},
  {"label": "04", "q": f"Extract C ({lines_of(C, q04)}) quotes the BMA as saying that '{q04}'\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that higher pay is the best way to solve the shortage of doctors in the NHS.",
   "scheme": L25() + [
     note("Definitions: labour shortage; monopsony; derived demand; real pay"),
     note("Context: real pay down about 9.2% between 2015 and 2023; strikes 2023 to 2025; about 22% over two years then 5.4%; doctors moving abroad"),
     note("Case for higher pay: raises the quantity of labour supplied (retention, fewer moving abroad, more applicants); monopsony theory: a higher wage can raise both pay and employment (Extract C lines 1–4); efficiency wages and morale; ends strikes and their costs (lines 6–8)"),
     note("Limits of pay: supply of doctors is inelastic in the short run because training takes years (Extract B lines 2–4), so pay mainly raises costs in the short run; opportunity cost (each 1% costs hundreds of millions, lines 5–6); budget constraint; other public sector workers may demand the same"),
     note("Non-pay factors: working conditions, rotas, training places and career progression affect supply (lines 9–11); compensating differentials; international recruitment (but ethical and dependency issues)"),
     note("Alternatives: more medical school and specialty training places (long-run supply), better conditions, productivity improvements, use of other staff (physician associates)"),
     note("Market failure arguments: monopsony power, information failure, positive externalities of health care"),
     note("Government failure arguments: pay review bodies ignored or delayed, short-term budgeting, poor workforce planning"),
     note("Evaluation: depends on the elasticity of supply of doctors (short run vs long run), how far pay is below the competitive level, NHS budget and priorities, whether pay and non-pay measures are combined"),
     note("An overall assessment of whether higher pay is the best way, challenging 'only' in the quote")]},
 ],
 "CPI values are real ONS annual averages (2015 = 100, rounded). The 2023 to 2025 strikes, the roughly 22% two-year deal and the 5.4% 2025 award are real. Pay levels, strike days and the other extract text are illustrative, written for Areté."))
