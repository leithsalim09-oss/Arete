"""Macro Section A contexts (Paper 2 style). Data is illustrative unless the source line says it is real."""
from lib import *
from micro_contexts import table
ITEMS = []

# ---------------------------------------------------------------- X2 UK public finances and employer NICs (fiscal)
yrs = ["2019/20", "2020/21", "2021/22", "2022/23", "2023/24", "2024/25"]
borrow = [2.5, 14.8, 5.0, 4.6, 4.8, 5.1]; debt = [85.0, 95.6, 94.0, 96.0, 96.7, 96.8]; interest = [41, 25, 70, 111, 105, 105]
t1 = table("Table 1: UK public sector net borrowing, net debt and debt interest, 2019/20 to 2024/25",
           ["Year", "Net borrowing (% of GDP)", "Net debt (% of GDP)", "Debt interest (£ billion)"],
           [[y, a, b, c] for y, a, b, c in zip(yrs, borrow, debt, interest)],
           "Source: Areté illustrative data, modelled on Office for Budget Responsibility figures")
f1 = table("Figure 1: Employer National Insurance contributions on employees' earnings",
           ["Tax year", "Rate on earnings above the threshold", "Secondary threshold (£ per year)"],
           [["2024/25", "13.8%", "9 100"], ["2025/26", "15.0%", "5 000"]],
           "Source: HM Revenue and Customs (real rates and thresholds)")
nic25 = (30000 - 5000) * 0.15; nic24 = (30000 - 9100) * 0.138
assert nic25 == 3750 and round(nic24) == 2884
B = [
"In its October 2024 Budget, the government announced the largest tax rise for",
"decades. From April 2025, employers' National Insurance contributions rose from",
"13.8% to 15%, and the earnings threshold at which employers start paying fell from",
"£9 100 to £5 000 a year. The measures were expected to raise about £25 billion a",
"year by the end of the decade.",
"The Chancellor said that the rise was needed to repair the public finances and to",
"fund the NHS. Public sector net debt is close to 100% of GDP, the highest level since",
"the early 1960s. Higher interest rates have raised the cost of servicing that debt,",
"which now takes more than £100 billion a year, more than the government spends on",
"schools. An ageing population and pressure to spend more on defence will add to",
"spending in the years ahead.",
"The government also adopted new fiscal rules: day-to-day spending should be paid",
"for by tax revenue, and public sector net financial liabilities should be falling as",
"a share of GDP within five years.",
]
C = [
"Business groups reacted angrily to the rise in National Insurance. Retailers and",
"hospitality firms, which employ many part-time and low-paid workers, said that the",
"lower threshold hit them hardest. Surveys suggested that many firms planned to cut",
"jobs, reduce hiring or raise prices. The Office for Budget Responsibility expected",
"that, over time, most of the cost would be passed on to workers through lower pay",
"rises.",
"Some economists argue that the government should have cut spending instead, pointing",
"to rising spending on welfare and public sector pay. Others say that public services",
"are already stretched after years of tight budgets, and that cuts would weaken",
"growth and harm the poorest households. A third group argues that the only lasting",
"way to reduce borrowing is faster economic growth, which raises tax revenue without",
"raising tax rates.",
"'Raising taxes on jobs is the worst way to fix the public finances,' said one",
"business leader. 'The government should cut its spending instead.'",
]
q03 = "Retailers and hospitality firms, which employ many part-time and low-paid workers, said that the lower threshold hit them hardest."
q04 = "The government should cut its spending instead."
ITEMS.append(context(
 "econ-mock-feb27-A-macro-02", "macro", "Fiscal policy", "Taxation, borrowing and the public finances",
 "AQA 2019 P2 Q05–Q08 (Context 2: Scotland's income tax and UK public finances); 01 twins Q05 (tax payable using a threshold and rate); 02 twins Q06 (data show the public finances changing); 03 style: AQA Nov 2021 P2 Q03 (fiscal change and unemployment, diagram); 04 style: AQA 2024 P2 Q14 (best way to reduce a budget deficit)",
 "Context: The UK's public finances", t1 + "\n\n" + f1,
 [("Extract B: The Budget that raised taxes on jobs", B, ILLUS_X + ", 2025"),
  ("Extract C: Tax rises or spending cuts?", C, ILLUS_X + ", 2025")],
 [
  {"label": "01", "q": "Using the data in Extract A (Figure 1), calculate, to the nearest pound, the employer National Insurance contribution payable in the 2025/26 tax year on the earnings of an employee who is paid £30 000 a year.",
   "scheme": calc2("£3 750", "(30 000 − 5 000) x 0.15 = 3 750",
                   "the right answer without the £ sign; OR a correct method with a wrong answer (e.g. using the 2024/25 threshold or rate)") + [note("30 000 x 0.15 = £4 500 ignores the threshold: not a correct method, 0 marks")]},
  {"label": "02", "q": "Explain how the data in Extract A (Table 1) show that the UK's public finances were weaker in 2024/25 than in 2019/20.",
   "scheme": L4() + [
     note("Relevant: public finances measured by borrowing (the deficit), the stock of debt and the cost of servicing it"),
     note("Net debt rose from 85.0% to 96.8% of GDP, up 11.8 percentage points"),
     note("Net borrowing was 5.1% of GDP in 2024/25, double the 2.5% of 2019/20, and stayed above the pre-pandemic level in every year after 2019/20"),
     note("Debt interest rose from £41 billion to £105 billion, about 2.6 times, peaking at £111 billion in 2022/23"),
     note("Borrowing fell sharply from the 14.8% peak of 2020/21, so part of the weakness is the pandemic; good answers note improvement after 2020/21 but not back to 2019/20 levels"),
     note("Good answers may note that interest is in cash terms, not real or as a share of GDP")]},
  {"label": "03", "q": f"Extract C ({lines_of(C, q03)}) states that '{q03}'\n\nWith the help of a diagram, explain how an increase in employers' National Insurance contributions may reduce real output and employment.",
   "scheme": L9() + [
     note("Suggested diagram: AD/AS with SRAS shifting left (higher costs of production); price level rises and real output falls. AD shifting left (lower disposable income from lower pay rises, lower investment) is also credited; both shifts on one diagram is a strong answer"),
     note("Employer NICs are a non-wage labour cost: the cost of employing each worker rises, more so for low-paid and part-time workers because of the lower threshold"),
     note("Firms' costs of production rise, so SRAS shifts left: higher prices, lower real output"),
     note("Demand for labour falls (higher cost per worker; substitution of capital such as self-service tills); fewer hires, cut hours, possible redundancies"),
     note("If costs are passed to workers as lower pay rises, disposable income and consumption fall, AD shifts left; negative multiplier"),
     note("Lower profits reduce investment, reducing AD now and LRAS later"),
     note("Size depends on how much is passed on to prices, wages or profits, the state of the labour market, and what the government spends the revenue on (G rises, which offsets the fall in AD)")]},
  {"label": "04", "q": f"Extract C ({lines_of(C, q04)}) states that '{q04}'\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that reducing government spending is a better way than raising taxes to reduce a budget deficit.",
   "scheme": L25() + [
     note("Definitions: budget deficit (net borrowing), national debt, cyclical vs structural deficit; fiscal rules"),
     note("Context: borrowing 5.1% of GDP, debt 96.8% of GDP, debt interest £105 billion; NIC rise of about £25 billion a year; ageing population and defence pressures"),
     note("Case for spending cuts: no disincentive effects on work, enterprise or investment (unlike taxes on jobs, Extract C lines 1–6); may reduce crowding out; efficiency gains in the public sector; confidence of bond markets"),
     note("  o but cuts reduce AD (negative multiplier), may reduce growth and tax revenue, so the deficit falls less than planned; hit public services and the poorest (lines 8–10); cuts to investment reduce long-run growth (LRAS)"),
     note("Case for tax rises: raise revenue quickly; can be progressive (equity); taxes on wealth or externalities have fewer harmful effects"),
     note("  o but higher taxes on labour reduce employment and pay (Extract C lines 3–6), Laffer curve and avoidance, reduced competitiveness; lower AD"),
     note("Alternative: faster growth raises revenue without rate rises (lines 10–12) via supply-side policies; inflation and lower interest rates reduce the debt burden"),
     note("Composition matters: which taxes and which spending (current vs capital); fiscal multipliers differ (spending multipliers often larger than tax multipliers in the short run)"),
     note("Trade-off arguments: deficit reduction vs growth vs equity vs public services; time lags; the state of the economic cycle (austerity in a downturn is self-defeating)"),
     note("Evaluation: depends on the size of the multipliers, whether the deficit is cyclical or structural, the starting levels of taxes and spending, distribution, political priorities"),
     note("An overall assessment of whether spending cuts are a better way than tax rises to reduce a budget deficit")]},
 ],
 "National Insurance rates and thresholds in Figure 1 and the Budget facts in Extract B are real. Table 1 and the other extract text are illustrative, written for Areté."))

# ---------------------------------------------------------------- X3 US tariffs and the UK (international)
tyrs = [2017, 2019, 2021, 2023, 2024, 2025]; tar = [1.5, 2.9, 2.9, 2.4, 2.4, 17.0]
ratio = tar[-1] / tar[-2]; assert f"{ratio:.2f}" == "7.08"
exp = [("Cars", 8.0), ("Pharmaceutical products", 6.5), ("Other machinery and transport equipment", 13.5), ("Other goods", 30.0), ("Services", 125.0)]
tot = sum(v for _, v in exp); assert tot == 183.0
goods = tot - 125.0; assert f"{goods/tot*100:.1f}" == "31.7" and f"{125/tot*100:.1f}" == "68.3" and f"{8/tot*100:.1f}" == "4.4"
t1 = table("Table 1: Average effective tariff rate on goods imported into the USA, 2017 to 2025 (%)",
           ["Year", "Average effective tariff rate (%)"], [[y, t] for y, t in zip(tyrs, tar)],
           "Source: Areté illustrative data, modelled on Yale Budget Lab estimates (2025 is an estimate for the year)")
t2 = table("Table 2: UK exports to the USA, 2024 (£ billion)",
           ["Exports", "£ billion"], [[a, f"{b:.1f}"] for a, b in exp] + [["Total", f"{tot:.1f}"]],
           "Source: Areté illustrative data, modelled on ONS trade statistics")
B = [
"In April 2025, the US government announced the biggest increase in American tariffs",
"for almost a century. A 10% 'baseline' tariff was placed on most goods imported",
"from the UK, with much higher rates on steel, aluminium and cars, while many other",
"countries faced far higher rates. The President argued that decades of free trade",
"had cost American factory jobs and that tariffs would bring manufacturing home.",
"The USA is the UK's largest single trading partner. In May 2025, the two countries",
"agreed a deal under which up to 100 000 UK-built cars a year could enter the USA at",
"a 10% tariff rather than 25%. Even so, car makers and other manufacturers warned",
"that higher costs for American buyers would reduce orders, and some cut production",
"and shifts. The Bank of England said that the uncertainty caused by the tariffs",
"could lead firms to delay investment.",
]
C = [
"Most economists were critical of the US tariffs. A tariff raises the price that",
"domestic consumers and firms pay for imports, and protected industries may become",
"less efficient over time. Other countries may retaliate with tariffs of their own,",
"hurting exporters, and global supply chains that cross many borders become more",
"costly.",
"Supporters of the tariffs argue that some industries are strategically important",
"and that relying on imports from rivals is risky. Some also argue that tariffs",
"protect jobs in regions that have suffered from foreign competition, and that the",
"revenue can be used to cut other taxes.",
"For the UK, a few economists see a possible upside: goods that can no longer be sold",
"profitably in the USA may be diverted to Europe and the UK at lower prices. But the",
"head of one trade body was clear: 'Tariffs are a tax on your own consumers. In the",
"long run, protectionism makes every country poorer.'",
]
q03 = "some cut production and shifts"
q04 = "In the long run, protectionism makes every country poorer."
ITEMS.append(context(
 "econ-mock-feb27-A-macro-03", "macro", "The international economy", "Tariffs, trade and protectionism",
 "AQA 2024 P2 Q01–Q08 (Context 2 shape and Q08 on deglobalisation); 01 twins AQA 2024 P2 Q01 (ratio to two decimal places); 03 twins AQA Nov 2021 P2 Q03 (diagram, fall in a component of AD and unemployment); 04 style: AQA 2022 P2 Q14 ('international trade always benefits nations')",
 "Context: US tariffs and the UK economy", t1 + "\n\n" + t2,
 [("Extract B: Tariffs return", B, ILLUS_X + ", 2025"),
  ("Extract C: Who pays for tariffs?", C, ILLUS_X + ", 2025")],
 [
  {"label": "01", "q": "Using the data in Extract A (Table 1), calculate the ratio of the average effective US tariff rate in 2025 to the rate in 2024. Give your answer to two decimal places.",
   "scheme": calc2("7.08 : 1 (or 7.08 times)", "17.0 / 2.4 = 7.0833...",
                   "the right answer with wrong rounding (7.1 : 1 or 7.083 : 1); OR the answer written as a percentage (708.33%) or as a percentage change (608.33%) with a correct method; OR a correct method with a wrong answer")},
  {"label": "02", "q": "Explain how the data in Extract A (Table 1 and Table 2) show that the effect of higher US tariffs on UK exports to the USA may be limited.",
   "scheme": L4() + [
     note("Relevant: tariffs are taxes on imported goods, not services"),
     note("Services were £125.0 billion of the £183.0 billion of UK exports to the USA, about 68.3%, and are not subject to these tariffs"),
     note("Goods were only £58.0 billion (about 31.7%); cars, the sector facing the highest rates, were £8.0 billion, about 4.4% of exports to the USA"),
     note("But the average effective tariff rose from 2.4% to 17.0%, about 7.08 times, the highest in the data, so goods exporters face a large rise in costs"),
     note("Good answers note limits: the US average rate is not the rate on UK goods (UK faced a 10% baseline and a car quota), and indirect effects (supply chains, confidence, lower US growth) are not shown")]},
  {"label": "03", "q": f"Extract B ({lines_of(B, q03)}) states that some UK manufacturers '{q03}'.\n\nWith the help of a diagram, explain how higher US tariffs on UK goods may reduce real GDP and employment in the UK.",
   "scheme": L9() + [
     note("Suggested diagram: AD/AS with AD shifting left (AD1 to AD2); real GDP falls from Y1 to Y2 (and the price level falls or rises less). Other diagrams consistent with the explanation are credited"),
     note("Tariff raises the price of UK goods in the USA; with price elastic demand, the quantity of UK exports demanded falls"),
     note("Exports (X) are a component of AD (C + I + G + X − M), so net exports and AD fall"),
     note("Negative multiplier: lost export income reduces spending by workers and firms, so GDP falls by more than the initial fall in exports"),
     note("Uncertainty reduces business investment (Extract B lines 10–11), a further fall in AD"),
     note("Demand for labour is derived: lower output means fewer jobs, cuts in hours and shifts (cyclical or demand-deficient unemployment)"),
     note("Size depends on PED for UK exports, the share of exports going to the USA, the car quota deal, and trade diversion to other markets")]},
  {"label": "04", "q": f"Extract C ({lines_of(C, q04)}) quotes a trade body as saying that '{q04}'\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that protectionism makes every country poorer in the long run.",
   "scheme": L25() + [
     note("Definitions: protectionism (tariffs, quotas, subsidies, non-tariff barriers); comparative advantage; long run"),
     note("Context: US tariff up from 2.4% to 17.0%; UK exports to the USA £183 billion, mostly services; car quota deal"),
     note("Case for the view: protection prevents specialisation according to comparative advantage, so world output and consumption fall; higher prices for consumers and firms using imported inputs (tariff diagram with deadweight losses); retaliation and trade wars; protected industries lose the incentive to be efficient and innovate; supply chains more costly"),
     note("  o the country imposing tariffs also loses: higher prices, lower real incomes, less competition, retaliation against its exporters"),
     note("Case against: infant industry argument (temporary protection lets new industries grow); strategic and security reasons (defence, energy, semiconductors); protecting against dumping; terms of trade gains for a large country; tariff revenue"),
     note("  o some countries may gain: trade diversion (cheaper goods diverted to the UK, Extract C lines 10–11), firms relocating production into the protected market"),
     note("Distribution: even if total gains from trade are positive, some groups and regions lose (manufacturing jobs), so protection can raise welfare for them"),
     note("Long run vs short run: adjustment costs of free trade; but protection's efficiency losses grow over time"),
     note("Trade-off arguments: growth vs employment in particular industries vs security; time lags"),
     note("Evaluation: depends on the type and size of the protection, whether others retaliate, the country's size, the industries protected, and whether protection is temporary"),
     note("An overall assessment of whether protectionism makes every country poorer in the long run, challenging 'every'")]},
 ],
 "The April 2025 tariffs (10% baseline on UK goods) and the May 2025 car quota of 100 000 at 10% are real. Table data and the other extract text are illustrative, written for Areté."))

# ---------------------------------------------------------------- X4 the yen (exchange rates)
yy = [2020, 2021, 2022, 2023, 2024]; jpy = [106.8, 109.8, 131.5, 140.5, 151.4]
chg = (1 / jpy[-1] - 1 / jpy[1]) / (1 / jpy[1]) * 100; assert f"{chg:.1f}" == "-27.5", chg
assert f"{(jpy[-1]/jpy[1]-1)*100:.1f}" == "37.9"
cpi = [0.0, -0.2, 2.5, 3.2, 2.7]; rate = [-0.1, -0.1, -0.1, -0.1, 0.25]; ca = [2.9, 3.9, 2.1, 3.6, 4.8]
f1 = table("Figure 1: Japanese yen per US dollar, annual average, 2020 to 2024",
           ["Year", "Yen per US$"], [[y, f"{v:.1f}"] for y, v in zip(yy, jpy)],
           "Source: Areté illustrative data, modelled on Bank of Japan exchange rates")
t1 = table("Table 1: Japan, selected economic indicators, 2020 to 2024",
           ["Year", "CPI inflation (%)", "Bank of Japan policy rate, end of year (%)", "Current account balance (% of GDP)"],
           [[y, a, b, c] for y, a, b, c in zip(yy, cpi, rate, ca)],
           "Source: Areté illustrative data, modelled on Bank of Japan and IMF figures")
B = [
"For decades, Japan struggled with very low inflation and, at times, falling prices.",
"To fight this, the Bank of Japan kept interest rates at or below zero and bought",
"huge quantities of government bonds. When inflation rose sharply in the USA and",
"Europe after 2021, other central banks raised interest rates quickly, but the Bank",
"of Japan did not.",
"With US interest rates above 5% and Japanese rates close to zero, investors borrowed",
"in yen and moved their money into higher-yielding dollar assets. The yen fell to its",
"weakest level against the dollar for almost 40 years, passing 160 yen per dollar in",
"mid-2024. Japan's Ministry of Finance spent large amounts of its foreign currency",
"reserves buying yen to slow the fall. The Bank of Japan ended negative interest",
"rates in March 2024 and raised rates again in July 2024 and January 2025.",
]
C = [
"A weak yen has been good news for Japan's big exporters, such as car makers, which",
"reported record profits, and for tourism: the number of foreign visitors reached a",
"record in 2024 as Japan became cheaper for overseas travellers. The current account",
"surplus also widened.",
"For households, the picture has been less rosy. Japan imports most of its energy",
"and much of its food, so the weak yen pushed up prices in shops. Wages rose, but for",
"long periods more slowly than prices, so real wages fell. Smaller firms that rely on",
"imported materials have seen their costs rise sharply.",
"Some economists argue that the Bank of Japan should raise interest rates faster to",
"support the yen; others warn that higher rates would increase the cost of servicing",
"Japan's very large government debt and could end the recovery. One Japanese",
"economist summed up the debate: 'A weaker yen has done more harm than good to",
"Japan's economy.'",
]
q03 = "investors borrowed in yen and moved their money into higher-yielding dollar assets"
q04 = "A weaker yen has done more harm than good to Japan's economy."
ITEMS.append(context(
 "econ-mock-feb27-A-macro-04", "macro", "The international economy", "Exchange rates",
 "AQA 2025 P2 Q01–Q04 (Context 1: Norway's krone and Singapore); 01 twins Q01 (percentage change in the value of a currency); 03 twins Q03 ('With the help of a suitable diagram'); 04 twins AQA 2019 P2 Q10 (whether a depreciation improves macroeconomic performance)",
 "Context: The falling yen", f1 + "\n\n" + t1,
 [("Extract B: Why the yen fell", B, ILLUS_X + ", 2025"),
  ("Extract C: Winners and losers from a weak yen", C, ILLUS_X + ", 2025")],
 [
  {"label": "01", "q": "Using the data in Extract A (Figure 1), calculate the percentage change in the value of the yen against the US dollar between 2021 and 2024. Give your answer to one decimal place.",
   "scheme": calc2("−27.5% (a fall of 27.5%)", "value of 1 yen in US$: 1/109.8 = 0.009107 and 1/151.4 = 0.006605; (0.006605 − 0.009107) / 0.009107 x 100 = −27.48 (equivalently 109.8 / 151.4 − 1)",
                   "the right answer with wrong rounding (−27.48% or −27%); OR 27.5% stated without making clear it is a fall; OR a correct method with a wrong answer") + [note("+37.9% is the rise in yen per dollar (the dollar's appreciation), not the change in the yen's value: 0 marks")]},
  {"label": "02", "q": "Explain how the data in Extract A show that the fall in the value of the yen may have contributed to higher inflation in Japan.",
   "scheme": L4() + [
     note("Relevant: a depreciation raises the yen price of imports (energy, food, raw materials), causing imported cost-push inflation, and boosts demand for exports"),
     note("Yen per dollar rose from 109.8 (2021) to 131.5 (2022), 140.5 (2023) and 151.4 (2024), a fall in the yen's value of about 27.5%"),
     note("CPI inflation rose from −0.2% (2021) to 2.5% (2022) and 3.2% (2023), the highest in the data, as the yen fell fastest"),
     note("Interest rates stayed at −0.1% until 2024, so monetary policy was not tightened to offset the effect"),
     note("Current account surplus widened from 2.1% (2022) to 4.8% of GDP (2024), consistent with export demand rising"),
     note("Good answers note limits: inflation fell to 2.7% in 2024 while the yen kept falling; global energy prices also rose after 2021; correlation is not causation")]},
  {"label": "03", "q": f"Extract B ({lines_of(B, q03)}) states that '{q03}'.\n\nWith the help of a suitable diagram, explain how a large gap between interest rates in the USA and Japan can cause the yen to depreciate.",
   "scheme": L9() + [
     note("Suggested diagram: foreign exchange market for yen (price of yen in US$ on the vertical axis, quantity of yen on the horizontal); supply of yen shifts right and/or demand for yen shifts left; exchange rate falls from ER1 to ER2"),
     note("Floating exchange rate set by demand for and supply of the currency"),
     note("Higher US interest rates mean a higher return on dollar assets than on yen assets; hot money flows out of Japan"),
     note("To buy dollar assets, investors sell yen (supply of yen rises); fewer investors buy yen assets (demand for yen falls)"),
     note("Carry trade: borrowing cheaply in yen to invest in dollars adds to yen selling"),
     note("Expectations and speculation: expectations of further falls cause more selling, making the depreciation larger"),
     note("Size limited by intervention (Ministry of Finance buying yen with reserves) and by the Bank of Japan's rate rises")]},
  {"label": "04", "q": f"Extract C ({lines_of(C, q04)}) quotes one economist as saying that '{q04}'\n\nUsing the data in the extracts and your knowledge of economics, assess the view that a depreciation of a country's currency is likely to improve its macroeconomic performance.",
   "scheme": L25() + [
     note("Definitions: depreciation (fall in a floating exchange rate); macroeconomic performance (growth, unemployment, inflation, balance of payments)"),
     note("Context: yen down about 27.5% (2021 to 2024); inflation up to 3.2%; current account surplus 4.8% of GDP; record profits and tourism; real wages fell"),
     note("Benefits: exports cheaper, imports dearer, so net exports and AD rise (growth, jobs); current account improves (Marshall–Lerner condition, J-curve); helps escape deflation (Japan's long-run problem); exporters' profits and investment; tourism"),
     note("Costs: imported inflation (energy and food), cost-push, SRAS left; falling real wages and living standards (Extract C lines 5–8); squeezes import-dependent firms; may reduce the incentive to improve productivity; capital flight and loss of confidence if very rapid"),
     note("Depends on PED for exports and imports (Marshall–Lerner), the import content of exports, spare capacity, the starting point (deflation vs high inflation), and whether competitors also depreciate"),
     note("Policy responses: interest rate rises to support the currency vs higher debt-servicing costs (Extract C lines 9–11); intervention using reserves (temporary, costly)"),
     note("Short run vs long run: J-curve; competitiveness gains eroded if inflation raises domestic costs"),
     note("Trade-off arguments: growth and the current account vs inflation and real wages"),
     note("Evaluation: in Japan's case, escaping deflation may count as a gain; for a high-inflation economy a depreciation would be damaging; overall effect depends on elasticities, spare capacity and how big and fast the fall is"),
     note("An overall assessment of whether a depreciation is likely to improve macroeconomic performance")]},
 ],
 "The yen passing 160 per dollar in mid-2024, Japan's intervention and the Bank of Japan's 2024–25 rate rises are real. Table data are illustrative, rounded, written for Areté."))

# ---------------------------------------------------------------- X5 economic inactivity (supply side)
yi = [2019, 2020, 2021, 2022, 2023, 2024]; sick = [2.1, 2.2, 2.3, 2.5, 2.7, 2.8]
emp = [76.1, 75.6, 75.0, 75.6, 75.7, 75.0]; vac = [810, 610, 1050, 1290, 1000, 850]
pci = (sick[-1] - sick[0]) / sick[0] * 100; assert f"{pci:.1f}" == "33.3"
t1 = table("Table 1: UK labour market, 2019 to 2024",
           ["Year", "Economically inactive because of long-term sickness (millions)", "Employment rate, aged 16 to 64 (%)", "Job vacancies (thousands)"],
           [[y, a, b, c] for y, a, b, c in zip(yi, sick, emp, vac)],
           "Source: Areté illustrative data, modelled on ONS Labour Force Survey and Vacancy Survey")
B = [
"The number of working-age people in the UK who are not working or looking for",
"work because of long-term sickness has risen to around 2.8 million, the highest on",
"record. Mental health problems, especially among young people, and musculoskeletal",
"conditions are among the most common reasons given. Long NHS waiting lists mean",
"that many people wait months for treatment that could help them return to work.",
"The rise matters for the whole economy. Fewer people in work means lower output,",
"lower tax revenue and higher spending on benefits. During 2022, when job vacancies",
"reached a record high, many employers said that they could not find the workers",
"they needed, pushing up wages and adding to inflation. The Office for Budget",
"Responsibility has warned that inactivity is one reason why the UK's potential",
"growth rate is lower than before the pandemic.",
]
C = [
"In 2024, the government launched a plan to 'get Britain working', combining",
"employment support in local job centres with more help for people with health",
"conditions and new guarantees of training or work for young people. It has also",
"proposed tighter rules for some sickness and disability benefits, arguing that the",
"benefit system discourages people from trying to work.",
"Critics say that cutting benefits will push vulnerable people into poverty without",
"fixing the health problems that keep them out of work, and that the real priority",
"should be reducing NHS waiting lists. Others argue that inactivity is a symptom of",
"weak demand for labour in some regions, and that it will not fall until there are",
"more good jobs available.",
"Despite the debate, many economists agree with one think tank's view: 'Getting",
"people back into work is the most effective supply-side policy the UK could",
"pursue.'",
]
q03 = "inactivity is one reason why the UK's potential growth rate is lower than before the pandemic"
q04 = "Getting people back into work is the most effective supply-side policy the UK could pursue."
ITEMS.append(context(
 "econ-mock-feb27-A-macro-05", "macro", "Supply-side policies", "Labour supply, inactivity and potential output",
 "AQA 2024 P2 Q01–Q04 (Context 1: UK productivity and living standards); 01 style: AQA 2024 P2 Q05 (percentage change to one decimal place); 03 twins AQA Nov 2021 P2 Q07 (diagram, long-run growth); 04 twins 2024 P2 Q04 ('should make ... a priority')",
 "Context: Economic inactivity in the UK", t1,
 [("Extract B: Britain's missing workers", B, ILLUS_X + ", 2025"),
  ("Extract C: How to get Britain working", C, ILLUS_X + ", 2025")],
 [
  {"label": "01", "q": "Using the data in Extract A (Table 1), calculate the percentage change in the number of people who were economically inactive because of long-term sickness between 2019 and 2024. Give your answer to one decimal place.",
   "scheme": calc2("33.3% (an increase)", "(2.8 − 2.1) / 2.1 x 100 = 33.33...",
                   "the right answer with wrong rounding (33% or 33.33%); OR the right answer without the % sign; OR a correct method with a wrong answer. 0.7 million on its own scores 0")},
  {"label": "02", "q": "Explain how the data in Extract A show that rising economic inactivity may have contributed to shortages of labour in the UK.",
   "scheme": L4() + [
     note("Relevant: inactive people are outside the labour force, so the supply of labour is smaller; vacancies measure unfilled demand"),
     note("Inactivity due to long-term sickness rose every year, from 2.1 to 2.8 million (+0.7 million, 33.3%)"),
     note("Vacancies rose from 610 000 (2020) to a peak of 1 290 000 in 2022, well above the 810 000 of 2019, as inactivity was rising"),
     note("The employment rate in 2024 (75.0%) was below 2019 (76.1%) despite vacancies above their 2019 level (850 000 vs 810 000)"),
     note("Good answers note limits: vacancies fell after 2022 while inactivity kept rising, so demand (the economic cycle) also matters; the data do not show which jobs or regions have shortages")]},
  {"label": "03", "q": f"Extract B ({lines_of(B, q03)}) states that '{q03}'.\n\nWith the help of a diagram, explain how a fall in economic inactivity could increase the UK's potential output.",
   "scheme": L9() + [
     note("Suggested diagram: LRAS shifts right (LRAS1 to LRAS2), or a PPF shifting outward; potential output rises from Yf1 to Yf2; with given AD the price level falls"),
     note("Potential output depends on the quantity and quality of factors of production, including the size of the labour force"),
     note("Fewer inactive people means more people in the labour force: the supply of labour rises"),
     note("More workers raise productive capacity; long-run growth (trend growth) rises"),
     note("Returning workers gain skills and experience (human capital); tighter labour market eases, reducing wage pressure and inflation"),
     note("Also raises tax revenue and cuts benefit spending, giving room for investment"),
     note("Extent depends on the skills and health of returning workers (productivity may be lower) and whether jobs exist for them")]},
  {"label": "04", "q": f"Extract C ({lines_of(C, q04)}) quotes one think tank as saying that '{q04}'\n\nUsing the data in the extracts and your knowledge of economics, assess the view that the government should make reducing economic inactivity a priority in order to improve the UK's macroeconomic performance.",
   "scheme": L25() + [
     note("Definitions: economic inactivity vs unemployment; supply-side policies (free market and interventionist); macroeconomic objectives"),
     note("Context: inactivity from long-term sickness 2.1 to 2.8 million; vacancies peaked at 1.29 million in 2022; employment rate 75.0%"),
     note("Case for priority: raises labour supply, LRAS and potential growth; non-inflationary growth (eases labour shortages); public finances (more tax, less benefit spending); living standards and reduced poverty for those returning; positive externalities of work on health"),
     note("Policies: employment support and job guarantees; health spending to cut waiting lists; childcare; benefit reform to strengthen work incentives; flexible working; training"),
     note("Limits: causes are mainly health-related, so benefit cuts may raise poverty without raising employment (Extract C lines 6–8); time lags; cost to government; returning workers may have lower productivity"),
     note("Demand-side argument: inactivity partly reflects weak demand for labour in some regions (lines 8–10), so supply-side measures alone may not work"),
     note("Other priorities: productivity growth (investment, skills, infrastructure) may matter more for living standards; inflation control; deficit reduction"),
     note("Trade-off arguments: benefit reform vs equity; spending on health vs deficit; time lags of supply-side policies"),
     note("Evaluation: depends on the causes of inactivity, the design and cost of policies, the time period and how 'macroeconomic performance' is judged"),
     note("An overall assessment of whether reducing inactivity should be a priority")]},
 ],
 "The record of about 2.8 million inactive because of long-term sickness and the 2022 vacancy peak are real (ONS). Table data are rounded and illustrative, written for Areté."))

# ---------------------------------------------------------------- X6 Turkey (inflation and monetary policy)
cpi22, cpi23 = 1128.45, 1859.38
inf = (cpi23 - cpi22) / cpi22 * 100; assert f"{inf:.2f}" == "64.77", inf
ty = [2021, 2022, 2023, 2024]; pr = [14.0, 9.0, 42.5, 47.5]; infl = [36.1, 64.3, 64.8, 44.4]; lira = [13.3, 18.7, 29.5, 35.4]
f1 = table("Figure 1: Turkey, consumer price index, December 2022 and December 2023",
           ["Month", "Consumer price index"], [["December 2022", f"{cpi22:.2f}"], ["December 2023", f"{cpi23:.2f}"]],
           "Source: Areté illustrative data, modelled on TurkStat")
t1 = table("Table 1: Turkey, policy interest rate, inflation and exchange rate, end of year, 2021 to 2024",
           ["Year", "Policy interest rate (%)", "CPI inflation, 12 months to December (%)", "Turkish lira per US$"],
           [[y, a, b, c] for y, a, b, c in zip(ty, pr, infl, lira)],
           "Source: Areté illustrative data, modelled on the Central Bank of the Republic of Türkiye")
B = [
"In 2021, Turkey's government took an unusual approach to rising inflation. Instead",
"of raising interest rates, the central bank cut them, arguing that lower borrowing",
"costs would boost investment and exports and that high interest rates themselves",
"caused inflation. The lira fell sharply, and because Turkey imports much of its",
"energy and many of the materials used by its factories, a weaker lira pushed up",
"prices across the economy. Inflation peaked at over 85% in late 2022.",
"Households rushed to buy dollars, gold and property to protect their savings. The",
"government raised the minimum wage several times to protect living standards, but",
"this added to firms' costs.",
"After elections in May 2023, a new economic team changed course. The policy rate",
"was raised in stages from 8.5% to 50% by March 2024, and inflation began to fall.",
]
C = [
"The return to conventional policy came at a cost. Higher interest rates have slowed",
"spending and investment, and economic growth has weakened. Some businesses that",
"borrowed heavily when rates were low now struggle to repay their loans.",
"Some economists argue that monetary policy alone cannot finish the job. Government",
"spending rose sharply after the earthquakes of February 2023, and wage rises",
"indexed to past inflation keep pushing costs up. They say that tighter fiscal",
"policy and reforms to make the economy more productive are needed too, along with",
"time for people to believe that inflation will stay low.",
"The central bank's governor was clear: 'Only high interest rates can bring inflation",
"under control.'",
]
q03 = "a weaker lira pushed up prices across the economy"
q04 = "Only high interest rates can bring inflation under control."
ITEMS.append(context(
 "econ-mock-feb27-A-macro-06", "macro", "Macroeconomic objectives and policy", "Inflation and interest rates",
 "AQA Nov 2021 P2 Q05–Q08 (Context 2: South Korea); 01 twins Q05 (inflation from two price index values, two decimal places); 02 twins Q06 (data and the base rate decision); 03 twins AQA 2024 P2 Q03 (depreciation may cause inflation, diagram); 04 style: AQA 2022 P2 Q08 (low inflation as the main objective)",
 "Context: Inflation in Turkey", f1 + "\n\n" + t1,
 [("Extract B: Turkey's experiment with low interest rates", B, ILLUS_X + ", 2025"),
  ("Extract C: Is monetary policy enough?", C, ILLUS_X + ", 2025")],
 [
  {"label": "01", "q": "Using the data in Extract A (Figure 1), calculate Turkey's rate of inflation for the year ended December 2023. Give your answer to two decimal places.",
   "scheme": calc2("64.77%", "(1 859.38 − 1 128.45) / 1 128.45 x 100 = 64.7729...",
                   "the right answer with wrong rounding (64.8% or 64.773%); OR the right answer without the % sign; OR a correct method with a wrong answer. 730.93 on its own scores 0")},
  {"label": "02", "q": "Explain how the data in Extract A (Table 1) show that cutting interest rates in 2021 and 2022 did not help Turkey to achieve price stability.",
   "scheme": L4() + [
     note("Relevant: price stability means low and stable inflation; lower interest rates raise AD and weaken the currency"),
     note("The policy rate was cut from 14.0% (end 2021) to 9.0% (end 2022) while inflation rose from 36.1% to 64.3%"),
     note("The lira fell from 13.3 to 18.7 per US$ (the lira lost about 29% of its value against the dollar) as rates were cut, raising import prices"),
     note("Inflation stayed very high in 2023 (64.8%) and only fell, to 44.4%, after the rate was raised to 42.5% and 47.5%"),
     note("Real interest rates were deeply negative (9% rate vs 64.3% inflation)"),
     note("Good answers note limits: end-year data only; time lags mean 2023 inflation partly reflects earlier policy; other causes (energy prices, minimum wage rises)")]},
  {"label": "03", "q": f"Extract B ({lines_of(B, q03)}) states that '{q03}'.\n\nWith the help of a diagram, explain how a large depreciation of a country's currency may cause inflation.",
   "scheme": L9() + [
     note("Suggested diagram: AD/AS with SRAS shifting left (higher import costs) and/or AD shifting right (net exports rise); price level rises from P1 to P2"),
     note("Depreciation raises the domestic price of imports (energy, raw materials, components)"),
     note("Firms' costs of production rise: cost-push inflation, SRAS shifts left"),
     note("Imported consumer goods are dearer, directly raising the CPI"),
     note("Exports become cheaper abroad and imports dearer at home, so net exports rise: AD shifts right, demand-pull inflation"),
     note("Expectations and wage-price spiral: workers demand higher wages (and minimum wage rises, Extract B lines 7–9), adding to costs"),
     note("Size depends on the import content of consumption and production, PED for imports and exports, spare capacity and how long the depreciation lasts")]},
  {"label": "04", "q": f"Extract C ({lines_of(C, q04)}) quotes the central bank governor as saying that '{q04}'\n\nUsing the data in the extracts and your knowledge of economics, evaluate the view that raising interest rates is the most effective way to reduce high inflation.",
   "scheme": L25() + [
     note("Definitions: monetary policy, the transmission mechanism, inflation (demand-pull, cost-push, expectations)"),
     note("Context: inflation 64.8% in 2023, falling to 44.4% after rates rose to 42.5% and 47.5%; cuts in 2021–22 coincided with rising inflation and a falling lira"),
     note("Case for interest rates: higher rates reduce borrowing, C and I, so AD falls (demand-pull); attract hot money, strengthening the currency and lowering import prices (cost-push); signal commitment and anchor expectations; data suggest Turkey's inflation fell after rates rose"),
     note("Limits: time lags (18 to 24 months); slower growth, higher unemployment, business failures (Extract C lines 1–3); weak if inflation is cost-push or supply-driven; debt-servicing costs rise for government and firms"),
     note("Other policies: tighter fiscal policy (cut spending, raise taxes; earthquake spending, lines 4–6); ending wage indexation; supply-side reforms to raise productivity; exchange-rate intervention; central bank independence and credible targets"),
     note("Expectations and credibility matter: after years of unorthodox policy, people need to believe inflation will fall (lines 7–8)"),
     note("Trade-off arguments: inflation vs growth and employment (short-run Phillips curve); distribution (borrowers vs savers)"),
     note("Evaluation: depends on the causes of inflation, how high it is, credibility of the central bank, fiscal stance, openness to trade; most effective as part of a coordinated package"),
     note("An overall assessment of whether raising interest rates is the most effective way, challenging 'only' and 'most'")]},
 ],
 "Turkey's policy rate path (cut to 8.5%–9% in 2022, raised to 50% by March 2024), the 85% peak and the February 2023 earthquakes are real. Index values and table data are illustrative, close to real, written for Areté."))
