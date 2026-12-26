# Economics question bank (AQA 7136 built-in pack)

Built-in pack `packs-econ.js`, made by `python3 tools/econbank/gen.py` (standard library only, a second or two). Started
23 Dec 2026 when Leith asked for AQA Economics as a built-in pack, built the same way as the CS bank (`docs/cs-bank.md`).
One topic per pull request. Like every pack, these questions are invisible to the connector's `bank_summary` and
`arete_overview`.

In papers (Race sim, Test area drills and mocks) these questions are set on the AQA sheet (`aqa-sheet.js`, rules in
`docs/exam-sheet.md`): AQA numbering, [n marks], extracts lettered through the paper, and the multiple choice as Section A.

Separate from the February mock options in `econ-bank/` (whole 40-mark contexts and essay pairs, sent through the
connector). This pack is topic practice: Paper 3 multiple choice, Paper 1 Section A parts on their own extract, and
Section B essay pairs.

## Standard

- `docs/econ-replication.md` (how AQA asks), `docs/econ-spec.md` (what the spec allows, and the points no paper has
  tested), `docs/papers/econ/` (the real questions twinned) and `docs/econ-mock-sample.md` (the minimum standard).
- Level-marked parts use the grids in `econ-bank/lib.py`: one row worth the full marks that says to award one exact mark
  from the descriptors, then the descriptors and indicative content as 0-mark rows. No self-marking.
- Multiple choice: one mark, four options in AQA order (ascending for numbers, alphabetical for words). Every wrong
  option comes from a named wrong method (sign flipped, ratio upside down, new value as the base, one revenue rectangle
  only, the other side's share of a tax) or a neighbouring idea (PED for PES, luxury for necessity).
- **Keys spread evenly over A to D** in every topic (Leith, 23 Dec 2026). Each multiple choice question is written with a
  pool of wrong options, each from a named wrong method; `Bank.finalise` picks, for each question, the three that put the
  key on the least-used letter while the options stay in AQA order. `gen.py` asserts the letters differ by at most one.
- **A "Figure" is always a real chart** (Leith, 23 Dec 2026): any question whose text says Figure carries a drawn,
  black-on-white chart (`svg_chart` for data, `svg_plot` for diagrams). Tables stay as text tables. `gen.py` refuses to
  build if a Figure has no chart.
- **Charts are labelled like AQA's** (Leith, 23 Dec 2026): not every value. `svg_chart` labels the first and last value
  of each series, plus (`show=`) any value a calculation needs; the rest are read against the gridlines, and every 02
  scheme credits any reasonable reading. Labels sit off the line (under a dip, to the side on a slope).
- **Never point at a figure** (Leith, 23 Dec 2026): no "Figure 1 is shown below". The chart carries its own title, as on
  the paper. `gen.py` refuses to build if any question says "shown below". The data pairs that used to say it keep their ids.
- **Full 40-mark contexts** (Leith, 23 Dec 2026), two per topic, the choice a real Paper 1 gives (`tools/econbank/ctx.py`,
  `t_<topic>_ctx.py`): Extracts A, B and C together, then 01 (2), 02 (4), 03 (9) and 04 (25), following
  `docs/econ-mock-sample.md`. Extract A is two figures side by side under the heading "Extract A", drawn as one figure:
  the app draws a question's figure after its text (so Extract A sits under Extracts B and C, just above 01 and 02, which
  use it) and caps a figure's height at 340px, so side by side is the layout that stays readable. Extracts B and C are 15
  to 22 numbered lines each (`ctx.lines` asserts it), and the line references in 03 and 04 are worked out from the text.
- **Real facts are checked on the day** (review, 23 Dec 2026). A stimulus that states a current policy (a tax rate, a
  freeze, a cap) is checked against the official source when written, and the item's explanation says what was checked,
  on which date, and when to recheck. Example: the fuel duty essay said "frozen since 2011 and cut by 5p in 2022", which
  missed the Budget 2026 extension of the cut to 30 June 2027 (HMRC policy paper, 10 Dec 2026); now fixed.
- **Extracts and essay introductions read like AQA's** (`docs/econ-replication.md`; put right topic by topic from 24 Dec
  2026, after the difficulty pass had used invented places and people). An essay introduction is three or four sentences
  about a real market or country, with a real figure and two sides ("Some argue ... However ..."). A 9-mark extract is a
  short news report about a real market. No stories, no invented towns. The source line names who published the figures
  (`facts=` in `topic.py`), and the explanation says what was checked and when, and which statements are illustrative.
- **Every 25-mark scheme has an "Examples" row** of named, dated cases a candidate could use, a government failure
  point where a policy is judged, and a line that tests an absolute word ("always", "never", "best") in the question.
- A question whose introduction is rewritten but whose wording stays the same keeps its id (`old_by_question` in `gen.py`).
- **Ratings are judged one question at a time** (Leith, 23 Dec 2026), in `tools/econbank/ranks.py`, the only place a
  rating is set: each question has its own entry with its rating and the evidence for it, and `gen.py` refuses to build
  if a question has no entry. The evidence is the AQA reports: Paper 3 facility for the twinned multiple choice
  question, the share of full marks on Paper 1 two-mark calculations, Level 3 shares on 9-markers, and the highest and
  lowest essay means. Where no report covers the twin, the entry says so and the rating comes from the steps and traps.
  A* (1900 and up) is only for questions where the strongest candidates alone get near full marks: the real questions
  behind them had facility around 30% or lower with a prominent distractor (2022 P3 Q10, 2023 P3 Q22, 2025 P3 Q8, Q12,
  Q25), under 10% full marks (2024 P1 Q1), or the lowest essay mean of the paper (2025 P1 Q11; 2023 P3 B32). Essays are
  not A* for being essays: the economies of scale pair twins the highest-mean essay of 2024 and is rated A.
- **Sub-topics follow the spec bullets** (`ranks.SUBTOPIC`), so an S paper, which needs an A* question in every
  sub-topic, covers the spec and not a label for each question shape. Where no existing question was A* standard, a
  new one was written on a documented trap (`t_el_astar.py`, `t_pc_astar.py`).
- Ranks B, A and A* only (1550 to 2040). `source` names the real question; "(shape)" means the shape is borrowed for a
  spec point that question did not test. Extract A uses real figures with their source under each chart, apart from a few
  theory pairs and the River Arden context, which are labelled Areté illustrative. Each explanation says what was checked and
  when, what is from general knowledge and what is invented (usually the people quoted).

## How answers are checked

- **Every number is computed, never typed.** Elasticities, percentage changes, revenues, tax shares and the figures'
  equilibrium points are worked out with exact fractions in `core.py` and the topic modules, and written into stems,
  options and schemes from those values.
- **Rounding:** a stated answer is checked to sit well away from a .5 boundary (`safe` in `t_el_data.py`), so the
  rounded answer cannot be disputed; rounding is half-up, as mark schemes round.
- **Multiple choice:** the four options must be distinct after formatting; the key is found by position after sorting.
  For the PES figures, the classification is checked by both the original-value and the midpoint method and must agree
  and sit at least 0.2 from 1. For the revenue figures, both prices must sit on one side of the demand curve's midpoint.
  For the tax figures, who bears more is checked against PED and PES at the old equilibrium.
- **Quote line numbers** in 9-mark stems and in their indicative content are computed from the extract text
  (`lib.lines_of`), never typed.
- **In the app:** every item goes through Areté's own `A.buildQuestion` in a headless browser (none skipped, all on the
  right topic, marks add up) and through `A.mathHtml` (no stray fractions, powers or roots).
- Not machine-checkable: the economics in the descriptions and indicative content, written by hand from the real
  schemes and examiner reports.

## What is in it

### Elasticity (23 Dec 2026, 76 questions, 396 marks; B 38, A 32, A* 6)

Sub-topics: price elasticity of demand, PED and total revenue, income elasticity of demand, cross elasticity of demand,
price elasticity of supply, elasticity in use. A* questions: one in each, five of them written after the re-rank (PED from
index numbers, PED from a change in revenue, YED with real income, XED from market shares, producers' revenue after a
tax), plus the price fluctuation and buffer stock essay pair (2023 P3 B32).

Spec 4.1.3.2 (PED, YED, XED) and 4.1.3.4 (PES).

| Spec point | Questions | Real shapes |
| --- | --- | --- |
| Calculate PED, YED, XED, PES | 5 PED, 5 YED, 6 XED, 3 PES MCQs; 2-mark 01 parts on PED (2), YED, XED, PES | 2023 P3 MCQ 03 (XED calc); 2019, 2023 and 2024 P1 Q01 (2-mark calc, never yet on an elasticity) |
| Interpret values: signs, ranges, 0 and ∞, unitary | MCQs on normal/inferior/luxury, substitutes/complements, perfectly elastic and inelastic, unitary PED, a price taker's demand | Nov 2021 P3 MCQ 20, 2022 P3 MCQ 20 (shape) |
| PED and total revenue | 4 demand-curve figures, 3 percentage MCQs, linear demand midpoint, 01 revenue change, 02 firm vs market, bus fares and bumper harvest 9-markers | 2022 P3 MCQ 08, 2023 P3 MCQ 14, 2025 P1 Q03 |
| Factors affecting PED | MCQs (share of income, substitutes, time, short vs long run for petrol); 15-mark essay | 2022 P3 MCQ 14 (shape); 2023 P1 Q11 essay shape (no paper has set this) |
| Factors affecting YED and XED | MCQs (luxury vs necessity, falling YED as incomes rise, closeness of substitutes); YED and XED for firms in an essay | Nov 2021 P1 Q11 (XED essay), extended to YED |
| Calculate and interpret PES; its determinants | 3 two-range supply figures, spare capacity, perishability, housing 01/02, heat pump and housing 9-markers, 15-mark essay | 2025 P3 MCQ 13, 2022 P3 MCQ 14, 2024 P1 Q03 and Q07, 2023 P3 Q32 |
| Elasticity in use (tax and subsidy incidence, minimum prices, price discrimination, price volatility) | 3 tax figures and 3 tax MCQs, subsidies, the soft drinks levy 9-marker, minimum unit price and buffer stock essays | Nov 2021 P3 MCQ 18, 2019 P1 Q13–Q14 |

By type: 57 multiple choice (1 mark, keys A 15, B 14, C 14, D 14), 6 Extract A pairs (01 2 marks + 02 4 marks), 7 nine-mark parts with a numbered
Extract B, 4 essay pairs (15 + 25), and 2 full 40-mark contexts: capping bus fares (PED and revenue; 25 on whether a fare
cap is the best way to raise bus use, with XED and YED) and household energy (spending = price × quantity; 9 on a supply
shock against inelastic curves; 25 on whether high prices are the best way to cut energy use). The 2022 P3 MCQ 08 prices (£30 to £25) and the 2023 P3 MCQ 03 cashew numbers are
not reused.

### Production, costs and revenue (23 Dec 2026, 79 questions, 391 marks; B 47, A 22, A* 10)

Spec 4.1.4.1 to 4.1.4.8. Profit maximisation (MC = MR, 4.1.5.2) and market-structure diagrams are left to their own
topics: market structures are not in the February mock.

| Spec point | Questions | Real shapes |
| --- | --- | --- |
| 4.1.4.1 Productivity (never set in a micro setting) | 3 MCQs on % change in output per worker; 01 index of output per worker (car plant); 01 % change in productivity (workshop) | 2025 P3 MCQ 07, 2023 P1 Q01 (shape) |
| 4.1.4.2 Specialisation, division of labour, money (never set) | 3 MCQs; 02 advantage and disadvantage from data; 15 + 25 essay pair | 2023 P1 Q11–Q12 (shape) |
| 4.1.4.3 Short and long run; diminishing returns; returns to scale | 4 marginal-product tables, 4 returns-to-scale MCQs, short-run definition; bakery 01/02; fruit pickers 9-marker | 2023 P3 MCQ 13, 2025 P3 MCQ 07 |
| 4.1.4.4 Costs from a table (never set), cost curves, factor prices and choice of inputs | 8 cost-table MCQs (MC, ATC, AVC, AFC, lowest ATC); fixed vs variable; why MC rises; dearer labour; 3 short-run cost-curve figures (shut-down) | 2023 P3 MCQ 13 (shape), 2019 P1 Q11 |
| 4.1.4.5 Economies and diseconomies, MES, LRAC, industry structure | 2 LRAC figures, 3 MCQs; car plant and solar panel 01/02; bus merger, tech cluster and aircraft 9-markers; 15 + 25 essay pair | 2019 P1 Q07, Nov 2021 P1 Q13, 2024 P1 Q13 |
| 4.1.4.6 AR, MR, TR from data and curves | 3 MR and 3 TR-maximum demand schedules, 2 TR figures, price taker's AR = MR, MR below AR; theme park 9-marker | 2023 P3 MCQ 14, Nov 2021 P3 MCQ 16 |
| 4.1.4.7 Profit, normal and supernormal, role of profit | 3 economic-profit MCQs, 2 profit tables, 2 concept MCQs; coffee shops 01/02; 15 + 25 essay pair | 2025 P3 MCQ 08, Nov 2021 P1 Q01, 2018 P1 Q13–Q14 |
| 4.1.4.8 Invention, innovation, creative destruction | 3 MCQs; recorded music 01/02; robots 9-marker; 15 + 25 essay pair | Nov 2021 P3 MCQ 23, 2018 P1 Q07, Nov 2021 P1 Q09–Q10 |

By type: 61 multiple choice (keys A 15, B 15, C 16, D 15), 6 Extract A pairs, each with a drawn Figure 1, 6 nine-mark
parts, 4 essay pairs, and 2 full 40-mark contexts: craft breweries (index 01; economies of scale data; MES 9-marker;
25 on whether small brewers can survive) and the four-day week (percentage change of an index; productivity data; 9 on
unit labour cost, "how and to what extent"; 25 on the best way to raise productivity). A* questions: the three economic-profit questions (2025 P3 Q8, about 30%), the technological
change essay pair (2025 P1 Q11, the lowest 15-mark mean) and six written after the re-rank (output per hour, specialisation
by opportunity cost, returns to scale against economies of scale, marginal cost from averages, SRAC touching LRAC, marginal
revenue when the price is cut on every unit). Every value table is laid out so the app draws it as a table (a short row label and at least
three columns); `gen.py` checks this for every row.

### Price determination in a competitive market (23 Dec 2026, 56 questions, 303 marks; B 32, A 16, A* 8)

Spec 4.1.3.1, 4.1.3.3, 4.1.3.5 and 4.1.3.6. Elasticity sums stay in Elasticity.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Demand (4.1.3.1) | Movement or shift from a figure, complements and substitutes (3), inferior goods, diminishing marginal utility, market demand by adding across (2); copper (real price, derived demand); pet food 9-marker; housing essay pair. A*: price and quantity both rise; copper in real terms | 2023 P3 MCQ 01, 2024 P1 Q01 and Q03 |
| Supply (4.1.3.3) | Shift from a figure, why supply slopes up, supply as the MC curve (3), subsidy as a vertical shift, expectations. A*: industry supply from two kinds of firm | Nov 2021 P3 MCQ 27, 2023 P3 MCQ 13 |
| Market equilibrium (4.1.3.5) | Excess demand and supply from tables and figures, both curves shifting (4), order of adjustment, linear equations (3), assumptions; strawberries and bike hire pairs; eggs and air fryers 9-markers; gas essay pair; lithium context. A*: a capped price after a supply cut; why a shortage ends | Nov 2021 P3 MCQ 24, 2025 P3 MCQ 14, 2019 P1 Q01 to Q04, 2025 P1 Q03 |
| Related markets (4.1.3.6, never set alone) | Joint, composite, derived demand and joint supply; land for wheat or solar; cement and blocks pair; rapeseed 9-marker; used cars context. A*: pies and bread, beef and leather, the ethanol essay pair | 2025 P3 MCQ 09, 2023 P3 MCQ 19, Nov 2021 P1 Q11 |

### The labour market (23 Dec 2026, 57 questions, 299 marks; B 32, A 14, A* 11)

Spec 4.1.6.1 to 4.1.6.7. No individual labour supply and no backward-bending curve. The February mock bank already has
care workers, youth wages, resident doctors, the gender pay gap essay and migration, so those are not repeated.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Demand for labour (4.1.6.1) | MRP and the hiring rule from a table (3), derived demand, shifts, elasticity, productivity figure; productivity and pay pair; translators 9-marker; AI and graduate jobs context. A*: price and wage change together | Nov 2021 P3 MCQ 01, 2023 P3 MCQ 26, 2018 P1 Q05 to Q08 |
| Supply of labour (4.1.6.2) | Shift from a figure, non-monetary factors, immobility (2), cost of living, elasticity, benefits; chefs 9-marker. A*: size of the labour force from two rates | Nov 2021 and 2022 P3 MCQ 27, 2022 P3 MCQ 30, 2025 P3 MCQ 21, 2023 P1 Q07 |
| Wages in a competitive market (4.1.6.3) | Adjustment, wage taker, relative wages, linear equations (2); lorry drivers pair; footballers and paramedics essay pair. A*: real weekly pay | 2023 P3 MCQ 25, 2024 P1 Q07 |
| Monopsony and trade unions (4.1.6.4, 4.1.6.5) | Monopsony figures (3), wage from a table through MCL (2), union wage, union power, membership calculation; warehouse 9-marker; train drivers context. A*: union in a monopsony, MCL tables, essay pair | 2022 P3 MCQ 28, 2023 P1 Q12, 2024 P1 Q05 to Q08 |
| The national minimum wage (4.1.6.6) | Excess supply figure, elasticity, floor below equilibrium, who pays, real rise; small hotels 9-marker. A*: earnings with an elasticity, minimum wage in a monopsony | Nov 2021 P3 MCQ 15, 2019 P1 Q14, 2024 P1 Q07 |
| Wage discrimination (4.1.6.7) | Best example, conditions, pay gap, prejudice and MRP, cost to the employer; pay and qualifications pair. A*: a pay gap with equal pay in every job, essay pair | 2025 P3 MCQ 22, Nov 2021 P1 Q05 to Q08 |

Facts to recheck: the National Living Wage (£12.71 from April 2026, £13.21 from April 2027), union membership (2025
statistics) and the ONS pay gap (2026 provisional).

### Market failure (23 Dec 2026, 62 questions, 309 marks; B 37, A 15, A* 10)

Spec 4.1.8.1 to 4.1.8.6. Policies are left to Government intervention. The February mock bank already has disposable vapes,
road charging, obesity and flood defences, so those are not repeated.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| The price mechanism (4.1.8.1) | The three functions from examples (3), the chain from demand to resources, advantages, paying blood donors. A*: a blood market where payment puts off volunteers, essay pair on the functions and on a market in organs | 2022 P1 Q09, 2019 P1 Q04 |
| Complete and partial market failure (4.1.8.2) | Definition, two cases to classify, what is not a market failure, over-production; training pair. A*: a monopoly that also pollutes, essay pair on which failure is most serious (clothing) | 2022 P1 Q11 |
| Public goods and common resources (4.1.8.3) | Definition, free riders, best example, quasi-public goods, excludable through technology, commons (2); fishing pair; groundwater 9-marker. A*: adding up benefits, too many boats, essay pair on technology and broadcasting | Nov 2021 P3 MCQ 08 and Q32, 2025 P1 Q09 |
| Externalities (4.1.8.4) | Name it from a figure (2), welfare loss area, optimum from a figure and from tables (2), linear cases (2), property rights, social cost; cement pair; flight path 9-marker; river pollution context. A*: size of the welfare loss, two externalities at once | Nov 2021 P3 MCQ 03, 2022 P3 MCQ 07, 2023 P3 MCQ 20, 2018 P1 Q09, 2023 P1 Q01 to Q04 |
| Merit and demerit goods (4.1.8.5) | Value judgement, over-consumption, figure, externality without a demerit good; slot games pair; swimming 9-marker; vaccination context. A*: poor information and an externality separated | 2020 P1 Q13, 2022 P1 Q10, 2024 P1 Q09 and Q10 |
| Information failure and other causes (4.1.8.6) | Asymmetric and imperfect information, guarantees, immobility, monopoly (figure and words); cosmetic dentistry 9-marker. A*: sellers withdraw in rounds | Nov 2021 P3 MCQ 11, 2024 P1 Q09, 2022 P3 MCQ 30 |

Facts to recheck: MMR uptake (2025 to 2026 figures), storm overflow spills (2025), and the BBC charter, which ends in
December 2027.

### Government intervention (23 Dec 2026, 59 questions, 306 marks; B 36, A 13, A* 10)

Spec 4.1.8.7 to 4.1.8.10. No detailed competition law. The February mock bank already has the soft drinks levy, resale
price caps, road charging and rent controls, so those are not repeated. Who pays a tax is covered in Elasticity.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Indirect taxes and subsidies (4.1.8.9) | Tax and subsidy figures, who gains, specific or ad valorem, inelastic demand, VAT on repairs, size of the ideal tax, free bus travel; electric car grants pair; heat pumps 9-marker. A*: tax when external cost rises, budget cost of a target | Nov 2021 P3 MCQ 09 and 18, 2025 P3 MCQ 06, 2023 P1 Q01 to Q04 |
| Price controls (4.1.8.9) | Maximum and minimum prices from figures (2), a control that does not bind, illegal markets, minimum unit price (MCQ and 9-marker), linear floor. A*: change in consumer surplus | 2025 P3 MCQ 14, 2024 P1 Q04 |
| Regulation, permits and state provision (4.1.8.9) | Fewer permits, who trades, bans, property rights, state provision (2), labels; permits pair and 9-marker; tobacco ban essay pair. A*: what trading saves | 2025 P3 MCQ 28, 2022 P3 MCQ 07, 2018 P1 Q10 |
| Competition policy (4.1.8.7) | Aim, triggers, mergers (2), cartel (2); funeral prices pair; broadband merger 9-marker. A*: merger with a cost saving, vets context | 2025 P3 MCQ 27, 2022 P1 Q05 to Q08 |
| Public ownership and privatisation (4.1.8.8) | Definitions (2), natural monopoly, private monopoly, regulatory capture, price cap; buses context. A*: profit under a price cap, natural monopoly essay pair | 2019 P1 Q05 to Q08, 2023 P1 Q14, 2024 P1 Q14, 2023 P3 MCQ 24 |
| Government failure (4.1.8.10) | Definition, causes from examples (3), administrative cost, fly-tipping (MCQ and pair). A*: a tax set too high, essay pair | 2022 P1 Q12 |

Facts to recheck: Scottish minimum unit price (65p), Boiler Upgrade Scheme grants, the tobacco sales ban (starts 1 January
2027), the £2 bus fare cap (2027), Ofwat's replacement and the vets remedies.

### Aggregate demand and supply (23 Dec 2026, 62 questions, 309 marks; B 33, A 19, A* 10)

Spec 4.2.2.1 to 4.2.2.6. No national accounts construction, no accelerator calculations, and the multiplier only from the
MPC. The February mock bank already has the saving ratio essay.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| National income and the circular flow (4.2.2.1) | Real from nominal (2), value added, injections, equilibrium from a table, direction of change, full employment income; money and real income pair. A*: value added with trade | 2022 P3 MCQ 23, 2023 P3 MCQ 05 |
| Components of aggregate demand (4.2.2.3) | AD from data, what counts as G, shift or movement, wealth, investment (2), exchange rate, saving ratio, precautionary saving; investment pair and essay pair; house prices 9-marker. A*: weighted growth of AD | Nov 2021 P2 Q11 and Q12, 2023 P2 Q07 |
| The multiplier and accelerator (4.2.2.3, 4.2.2.4) | Multiplier forwards (2) and backwards, why the MPC matters, rounds, accelerator; MPC pair; film studio 9-marker. A*: slower growth, tax cut or spending, a missed target, data centres context | 2019 P2 Q03, 2023 P3 MCQ 10, 2025 P3 MCQ 10, Nov 2021 P3 MCQ 19 |
| Short-run aggregate supply (4.2.2.5) | Causes (list and figure), effects, productivity, taxes on costs or profits, slope; energy pair; labour costs 9-marker; energy shock context. A*: unit labour costs | 2023 P2 Q11, 2024 P2 Q03 and Q07 |
| Long-run aggregate supply (4.2.2.6) | Causes, vertical curve, LRAS left figure, Keynesian AS (figure and words), banks, temporary shock; shrinking workforce 9-marker. A*: potential output from three rates, essay pair on the two curves | Nov 2021 P2 Q07, Nov 2021 P3 MCQ 12, 2022 P3 MCQ 12 |
| Macroeconomic equilibrium and shocks (4.2.2.2) | Long-run adjustment, two shifts (figure and words), world slowdown, tax cut, positive supply shock. A*: rise in output with sloping SRAS, essay pair on shocks | Nov 2021 P3 MCQ 30, 2025 P3 MCQ 04, Nov 2020 P2 Q11 |

Facts to recheck: Bank Rate and the MPC vote (17 December 2026), CPI inflation, the Ofgem price cap, ONS investment growth, UK growth in Q3 2026 (0.6% after revision).

### Measures of economic performance (23 Dec 2026, 57 questions, 296 marks; B 32, A 17, A* 8)

Spec 4.2.1.2 to 4.2.1.4. Uses of index numbers and the CPI, with no technical detail of how the CPI or RPI is built.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Economic indicators (4.2.1.2) | Real GDP, unemployment rate, survey or claimant count, output per hour, growth or level (words and figure), which indicator, current account; jobs pair; productivity 9-marker. A*: new unemployment rate, essay pair on indicators, population growth context | 2022 P3 MCQ 23, Nov 2021 P3 MCQ 17, 2023 P3 MCQ 04, 2024 P2 Q01 to Q04 |
| Index numbers (4.2.1.3) | Index from values and back, % change off the base, new base year, weights, two indices, real wage index. A*: weights backwards | 2022 P3 MCQ 04, Nov 2021 P2 Q05, 2022 P2 Q01 |
| Measuring inflation (4.2.1.2, 4.2.1.3) | From the CPI, disinflation or deflation (2), weights, average family, CPI and RPI, basket, base effect, two households. A*: real pay over two years, real pay pair, essay pair on measuring inflation | 2025 P2 Q12, 2025 P3 MCQ 16, 2024 P1 Q01 |
| National income and living standards (4.2.1.4) | Distribution, unpaid work, regrettable spending, HDI (2, real data), leisure, income sent abroad, informal economy; real HDI pair, essay pair; Lorenz 9-marker. A*: real GDP per head from three rates, HDI context | 2025 P3 MCQ 12, 2019 P2 Q01 to Q04, 2025 P2 Q13 |
| Comparing countries (4.2.1.4) | Why PPP, PPP rate, income at PPP, currency falls, size or income per head, combined average; two countries pair; exchange rate 9-marker. A*: real income ratio | 2022 P3 MCQ 05, 2025 P3 MCQ 30, 2025 P2 Q05 |

Facts to recheck: UNDP Human Development Report 2026 table, ONS CPI for November 2026 (3.6%, housing 5.3%, food 1.5%), GDP growth to Q3 2026 (1.8%).

### Financial markets and monetary policy (23 Dec 2026, 60 questions, 307 marks; B 34, A 17, A* 9)

Spec 4.2.4.1 to 4.2.4.4. No credit multiplier, no liquidity or capital ratio calculations, regulators by role only. The
February mock bank already has the essay on the Bank of England's role and QE.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Money and financial markets (4.2.4.1) | Functions, characteristics, liquidity, narrow and broad money, money and capital markets (2), MV = PQ (2), role of markets; essay pair on finance for firms. A*: MV = PQ with three changes, money growth pair | 2022 P3 MCQ 10, Nov 2021 P2 Q13 |
| Bonds and shares (4.2.4.1) | Yield, price from yield, inverse link, debt or equity (2), risk, who loses, return; safe haven 9-marker. A*: price fall from two yields, bond pair, essay pair on yields | 2022 P3 MCQ 25, 2025 P3 MCQ 17, Nov 2021 P2 Q01 to Q04 |
| Commercial and investment banks (4.2.4.2) | Which bank does what, liabilities, liquid assets, profit against liquidity, credit creation (2), spread, maturity mismatch; small loans pair; credit 9-marker. A*: net interest income | Nov 2021 P3 MCQ 07, 2022 P3 MCQ 26, 2025 P3 MCQ 18, 2023 P2 Q07 |
| Monetary policy (4.2.4.3) | MPC, transmission (3), QE, forward guidance, Funding for Lending, real rate, forecasts; real UK pair; loan 9-marker; real UK Bank Rate context. A*: real Bank Rate figure, essay pair on tools and the 2% target | 2023 P3 MCQ 06 and 18, Nov 2021 P3 MCQ 14, 2019 P2 Q11, 2023 P2 Q05 to Q08 |
| Regulation and financial stability (4.2.4.4) | Moral hazard, systemic risk, bank run, regulators, capital, costs of rules, crisis to jobs, deposit insurance; externality 9-marker. A*: bond losses and a run, bank failure context | 2023 P3 MCQ 29, 2022 P3 MCQ 11, 2019 P2 Q12 |

Facts to recheck: Bank Rate and the MPC vote (17 December 2026), CPI (ONS D7G7) and unemployment (ONS MGSX) series, ten-year
gilt yield (about 5%), OBR debt interest, mortgage refinancing figures (Financial Stability Report, November 2026).

`core.svg_chart` now stands bars on zero, so negative values hang below it, and keeps low labels off the axis.

### Fiscal policy (23 Dec 2026, 56 questions, 295 marks; B 33, A 15, A* 8)

Spec 4.2.5.1. The February mock bank already has the UK public finances context and the essay on cyclical deficits and the
fiscal rules, so the essays here are on a wealth tax, fiscal against monetary policy, and growth against cuts and tax rises as a way to close a deficit.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Taxes and government spending | Direct tax, transfers, capital spending, principles of taxation (2), purpose, UK spending figure, corporation tax on profits. A*: poverty trap, essay pair on principles and a wealth tax | 2025 P3 MCQ 06, 2023 P2 Q04, 2025 P2 Q10 |
| Progressive, proportional and regressive taxes | Average rates (3), bands, VAT, fiscal drag, a package; real English income tax pair; flat tax 9-marker. A*: average rate over three real bands, tax system context | 2022 P3 MCQ 17, 2019 P2 Q05 to Q08 |
| Budget balance and national debt | Stock and flow, debt from balances, debt ratio, recession, OBR, foreign debt, opportunity cost, surplus; UK finances pair; recession 9-marker. A*: largest deficit for a steady ratio, essay pair, borrow and build context | 2023 P3 MCQ 17 and 30, 2025 P2 Q09, Nov 2021 P2 Q01 to Q04, 2024 P2 Q14 |
| Cyclical and structural deficits | Definition, split, stabilisers, booms, right policy, causes, measurement, figure. A*: adjustment needed, recovery pair | 2024 P2 Q14, 2019 P2 Q07 |
| Effects of fiscal policy | AD left figure, stance, supply side, crowding out, multiplier, low earners, growth, Laffer; crowding in pair; railway 9-marker; essay pair. A*: equal rise in tax and spending | 2022 P3 MCQ 06, 2024 P2 Q07, 2023 P3 MCQ 10 |

Facts to recheck: income tax bands (gov.uk, 2026–27; thresholds frozen until 2031), OBR October 2026 figures for receipts,
spending, borrowing, debt and debt interest. `uk_tax()` in `t_fp.py` works out the tax from the bands.

### Supply-side policies (23 Dec 2026, 57 questions, 296 marks; B 34, A 15, A* 8)

Spec 4.2.5.2. The February mock bank already has the essay on productivity by free-market or interventionist policies.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Policies and improvements | Policy or improvement, LRAS figure, supply or demand side, micro and macro, two sources of growth, lags, slump, temporary subsidy. A*: ten years of faster growth | Nov 2021 P3 MCQ 02, 2023 P3 MCQ 28, 2025 P2 Q11 |
| Free-market policies | Which group, deregulation, privatisation (2), income effect, hiring rules, return after tax, tax allowance; bus 9-marker. A*: tax cut evidence, railway pair, Norland context | 2022 P2 Q12, 2024 P2 Q01 to Q04, 2025 P2 Q05 |
| Interventionist policies | Which group, training, R&D, picking winners, R&D share, regions, health, tax credit; real R&D pair; wheat 9-marker. A*: deadweight, battery context | Nov 2021 P2 Q07, 2025 P3 Q33 |
| Unemployment and incentives to work | Retraining, natural rate, gain from work, mobility, information, benefits, childcare, participation; vacancies pair; training 9-marker. A*: taper reform, essay pair | 2022 P3 MCQ 18, 2024 P2 Q11 |
| Effects on the economy | Trade (2), inflation, inequality, full capacity, unit costs, conflicts, environment; profits tax pair; essay pair. A*: demand or capacity | 2023 P3 MCQ 28, 2025 P3 MCQ 26, 2024 P2 Q07 |

Also an essay pair on privatisation (free-market). Facts to recheck: OECD R&D shares for 2023, train operators in public
ownership, ONS unemployment and inactivity.

### The international economy (23 Dec 2026, 70 questions, 325 marks; B 42, A 18, A* 10)

Spec 4.2.6.1 to 4.2.6.5, the widest section in the spec. The February mock bank already has the US tariffs and falling yen
contexts and the essays on the current account deficit and on comparative advantage and trade with the EU.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Globalisation (4.2.6.1) | Definition, causes, supply chains, spillovers, transfer pricing, losers, reshoring, openness, migration; FDI 9-marker; essay pair on causes and multinationals. A*: value added in a phone, peak globalisation pair | 2023 P2 Q09, 2024 P2 Q08, 2025 P2 Q05 to Q07 |
| Trade and protectionism (4.2.6.2) | Comparative advantage, terms of trade, specialisation, tariff figure, quota, export subsidy, customs union, Single Market, trade diversion, WTO, infant industry, steel; tariff 9-marker; essay pair. A*: tariff and foreign receipts | 2023 P3 MCQ 22, 2025 P3 MCQ 24 and 25, 2022 P3 MCQ 13, 2022 P2 Q07 |
| The balance of payments (4.2.6.3) | Placing items (2), UK balance, FDI or portfolio, switching and reducing, J-curve, growth, financing, imbalances; real UK pair; VAT 9-marker. A*: depreciation and the balance, essay pair on surpluses | 2023 P3 MCQ 21, Nov 2021 P3 MCQ 29, 2022 P2 Q09 |
| Exchange rate systems (4.2.6.4) | Demand figure, real change in the pound, export prices, defending a rate, inflation, floating, currency union (2), managed rate, import content; depreciation 9-marker. A*: real competitiveness, currency pair, euro context | 2019 P2 Q09 and Q10, 2023 P3 MCQ 23, 2025 P2 Q01 to Q04, Nov 2020 P2 Q10 |
| Economic growth and development (4.2.6.5) | Growth or development, features, primary products, property rights, corruption, human capital, strategies, aid, microfinance, population; schooling pair; well 9-marker. A*: aid, debt and coffee, aid or trade context | 2022 P2 Q01 to Q04, 2025 P2 Q14 |

Facts to recheck: UK trade and current account (ONS Pink Book 2026; ONS Q3 2026), the pound against the dollar,
euro membership (21 since January 2026), aid cuts.

### Macroeconomic objectives and policy (23 Dec 2026, 57 questions, 296 marks; B 35, A 14, A* 8)

Spec 4.2.1.1 and 4.2.3.2 to 4.2.3.4.

| Sub-topic | Questions | Real shapes |
|---|---|---|
| Objectives and conflicts | 9 MCQ, 1 essay pair | Nov 2021 P3 Q4, 2022 P2 Q5 and Q8, 2023 P2 Q12 |
| Types and causes of unemployment | 9 MCQ, 1 data pair, 1 nine-marker, 1 essay pair, 1 context | 2025 P3 Q5, 2024 P2 Q11 and Q12, 2023 P2 Q7 |
| Causes of inflation | 9 MCQ, 1 data pair, 1 nine-marker, 1 essay pair | 2019 P2 Q13, 2022 P3 Q10 (19%), 2023 P3 Q12 |
| Consequences of inflation and deflation | 9 MCQ, 1 data pair, 1 context | 2025 P3 Q29, 2019 P2 Q14, 2025 P2 Q12 |
| The Phillips curve | 9 MCQ, 1 data pair, 1 nine-marker | 2023 P3 Q16 (32%), 2022 P2 Q6 |

Untested points covered: real wage unemployment, voluntary and involuntary unemployment, disinflation against deflation, world commodity prices, how other economies affect UK inflation. Claimant count against the Labour Force Survey is in Measures of economic performance.

Facts to check again each year: the energy price cap and the Bank's inflation forecast in the essay on inflation from abroad.

### Economic growth (23 Dec 2026, 57 questions, 296 marks; B 33, A 16, A* 8)

Spec 4.2.3.1. The February mock bank already has the essay on output gaps and on growth against the environment.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Causes of economic growth | 9 MCQ, 1 data pair, 1 nine-marker | 2023 P2 Q13, 2022 P2 Q13 |
| The economic cycle | 9 MCQ, 1 data pair, 1 essay pair | 2025 P3 Q11 (just over 25%), 2022 P3 Q22 (39%), 2024 P2 Q9 |
| Output gaps | 9 MCQ, 1 data pair, 1 nine-marker | Nov 2021 P3 Q22 and Q25, 2023 P3 Q11, 2022 P2 Q11 |
| Costs, benefits and sustainability | 9 MCQ, 1 data pair, 1 essay pair, 1 context | 2023 P2 Q14 |
| Shocks and instability | 9 MCQ, 1 nine-marker, 1 essay pair, 1 context | 2024 P2 Q9; debt, bubbles, animal spirits and herding are untested |

Facts to check again each year: UK household income per head (ONS), the 2020 fall in GDP after revisions, and the line on AI investment.

### Economic methodology and the economic problem (23 Dec 2026, 52 questions, 291 marks; B 31, A 14, A* 7)

Spec 4.1.1.1 to 4.1.1.5. AQA has never set a whole context or essay on this section, so those borrow neighbouring shapes.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Economic methodology | 10 MCQ, 1 data pair, 1 essay pair, 1 context | 2022 P3 Q1, 2025 P3 Q3 |
| Economic activity and resources | 9 MCQ, 1 data pair, 1 nine-marker | 2023 P3 Q2 (28%); what, how and for whom are untested |
| Scarcity, choice and opportunity cost | 10 MCQ, 1 data pair, 1 essay pair, 1 context | 2025 P3 Q8 (about 30%), 2023 P3 Q22 (31%) |
| Production possibility diagrams | 11 MCQ, 1 data pair, 2 nine-markers, 1 essay pair | Nov 2021 P3 Q6, 2022 P3 Q3, 2025 P3 Q2 |

Facts to check again each year: UK defence spending plans (IFS, June 2026).

### Individual economic decision making (23 Dec 2026, 56 questions, 295 marks; B 35, A 13, A* 8)

Spec 4.1.2.1 to 4.1.2.4. The equi-marginal principle is not required, so nothing uses it. The February mock bank has the obesity context.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Rational choice and utility | 11 MCQ, 1 data pair, 1 nine-marker, 1 essay pair | 2022 P3 Q21, Nov 2021 P1 Q12 |
| Imperfect information | 11 MCQ, 1 data pair, 1 nine-marker, 1 essay pair | Nov 2021 P3 Q11, 2024 P1 Q9 |
| Behavioural economics | 11 MCQ, 1 data pair, 1 context | 2019 P1 Q9, 2023 P3 Q7 |
| Choice architecture and nudges | 11 MCQ, 1 data pair, 1 nine-marker, 1 essay pair, 1 context | 2025 P3 Q1, Nov 2021 P3 Q13, 2022 P3 Q2, 2024 P1 Q10 |

Facts to check again each year: pension saving under automatic enrolment (DWP), rules on "buy now, pay later" (in force since 15 July 2026).

### Market structures (23 Dec 2026, 58 questions, 297 marks; B 34, A 17, A* 7)

Spec 4.1.5.1, 4.1.5.2, 4.1.5.4, 4.1.5.5 and 4.1.5.8 to 4.1.5.10. The cost and revenue curves come from `firm.py`, so MC always cuts AC at its minimum.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Firms' objectives | 9 MCQ, 1 data pair, 1 essay pair | 2023 P3 Q14 and Q15, 2025 P3 Q15, 2025 P1 Q12 |
| Monopolistic competition | 9 MCQ, 1 nine-marker | 2022 P3 Q24, 2023 P1 Q9 |
| Oligopoly | 9 MCQ, 1 data pair, 1 nine-marker, 1 essay pair, 1 context | 2022 P1 Q5 to Q8, 2025 P1 Q10; concentration ratio sums, cartels, price leadership and pay-off tables are untested |
| Contestability and competition | 10 MCQ, 1 data pair, 1 nine-marker, 1 context | 2023 P1 Q13, 2023 P3 Q9; hit and run and sunk costs as a diagram are untested |
| Efficiency | 9 MCQ, 1 data pair, 1 essay pair | 2023 P1 Q9 and Q10, 2025 P3 Q19 and Q27 |

Facts to check again each year: the UK mobile phone merger and its conditions.

### Perfect competition and monopoly (23 Dec 2026, 56 questions, 295 marks; B 32, A 17, A* 7)

Spec 4.1.5.3, 4.1.5.6, 4.1.5.7 and 4.1.5.11. The February mock bank has the ticket pricing context. Natural monopoly and public ownership as an essay is in Government intervention.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Perfect competition | 11 MCQ, 1 data pair, 1 nine-marker, 1 essay pair, 1 context | Nov 2021 P1 Q9, 2023 P3 Q8, 2022 P3 Q20, 2025 P3 Q19 |
| Monopoly | 11 MCQ, 1 data pair, 1 nine-marker, 1 essay pair, 1 context | Nov 2021 P1 Q3 and Q10, 2022 P3 Q19 |
| Price discrimination | 11 MCQ, 1 data pair, 1 nine-marker, 1 essay pair | 2024 P1 Q12, 2022 P3 Q9, 2025 P3 Q20 |
| Consumer and producer surplus | 11 MCQ, 1 data pair | 2024 P1 Q11 (lowest 15-mark mean), Nov 2021 P3 Q9 |

Facts to check again each year: Google's strategic market status in the UK (CMA, October 2025).

### Income and wealth distribution (23 Dec 2026, 58 questions, 297 marks; B 32, A 19, A* 7)

Spec 4.1.7.1 to 4.1.7.3. No question asks for a Gini coefficient to be worked out: the spec rules it out. The last topic of the 19.

| Sub-topic | Questions | Real shapes |
| --- | --- | --- |
| Income, wealth and equity | 12 MCQ, 1 data pair, 1 nine-marker, 1 essay pair, 1 context | 2018 P1 Q12, 2022 P1 Q13; wealth and equity were untested |
| Lorenz curve and Gini coefficient | 12 MCQ, 1 data pair, 1 nine-marker | 2018 P1 Q11, 2023 P3 Q27 and Q31 |
| Poverty | 11 MCQ, 1 data pair, 1 nine-marker, 1 essay pair | 2022 P3 Q16, 2025 P3 Q23, 2023 P1 Q05 to Q08 |
| Redistribution policies | 11 MCQ, 1 data pair, 1 essay pair, 1 context | Nov 2020 P1 Q12, 2022 P1 Q14, 2022 P3 Q17 |

Facts to check again each year: ONS effects of taxes and benefits (year to March 2025), ONS household wealth (April 2020 to
March 2022, accreditation suspended June 2025), DWP poverty rates (year to March 2025), two-child limit (ended April 2026).

## 9, 15 and 25-mark questions at every rank

Topic practice gives one 9, 15 or 25-mark question at the rank that was picked. The pairs and contexts above are nearly all rated A, and a part of one takes the rating of the whole. So each topic also has questions that stand alone (`tools/econbank/x_<topic>.py`), each with a rating of its own and the paper or report behind it in `rate`.

What each rank means here:
- **B (1550 to 1690):** one idea with one clear diagram or list, and a familiar case. In the reports this kind gets the best marks (2023 P1 Q13, 2025 P1 Q9, 2023 P1 Q4).
- **A (1700 to 1890):** the usual question of a paper.
- **A\* (1900 to 2040):** two markets, two effects that pull against each other, a condition that decides the answer, or a claim with "always" or "never" in it. The reports show that these separate the strongest (2022 P1 Q9, 2025 P1 Q11, Nov 2020 P2 Q14).

The questions are new, not old ones with a new label. The 15 and 25-mark ones begin with "Essay", so the sheet sets them as Section B. They have 15 or 25 marks and not 40, so the mock never picks them.

The drill keeps to the rank: a 9, 15 or 25 comes from the grade picked (`A.paperPlan` in papers.js) until every one at that grade has been sat in the last 14 days, and only then from the nearest.

| Topic | B: 9, 15, 25 | A: 9, 15, 25 | A\*: 9, 15, 25 |
|---|---|---|---|
| Price determination in a competitive market | 5, 5, 5 | 7, 4, 6 | 4, 5, 5 |
| The labour market | 5, 5, 5 | 8, 3, 5 | 4, 6, 6 |
| Market failure | 5, 5, 5 | 8, 4, 6 | 4, 6, 6 |
| Government intervention | 5, 5, 5 | 7, 3, 4 | 4, 6, 7 |
| Aggregate demand and supply | 5, 5, 5 | 7, 4, 4 | 4, 5, 7 |
| Measures of economic performance | 5, 5, 5 | 5, 4, 4 | 4, 5, 6 |
| Financial markets and monetary policy | 5, 5, 5 | 7, 6, 4 | 4, 5, 7 |
| Fiscal policy | 5, 5, 5 | 6, 4, 5 | 4, 5, 7 |
| Supply-side policies | 5, 5, 5 | 6, 4, 5 | 4, 5, 7 |
| The international economy | 5, 5, 5 | 8, 7, 3 | 4, 5, 9 |
| Elasticity | 5, 5, 5 | 10, 5, 7 | 4, 5, 5 |
| Production, costs and revenue | 5, 5, 5 | 8, 5, 6 | 4, 5, 5 |
| Macroeconomic objectives and policy | 5, 5, 5 | 6, 4, 4 | 4, 5, 8 |
| Economic growth | 5, 5, 5 | 6, 4, 4 | 4, 5, 8 |
| Economic methodology and the economic problem | 6, 5, 5 | 5, 4, 4 | 3, 5, 6 |
| Individual economic decision making | 5, 5, 5 | 5, 4, 3 | 4, 5, 7 |
| Market structures | 5, 5, 5 | 5, 6, 5 | 4, 3, 5 |
| Perfect competition and monopoly | 5, 5, 5 | 5, 4, 4 | 4, 5, 6 |
| Income and wealth distribution | 5, 5, 5 | 5, 4, 4 | 4, 5, 6 |
<!-- ranks -->

Every spec point in docs/econ-spec.md has at least one question. The five that had multiple choice only until 24 Dec 2026 now have a written question or a written part each: the UK regulators by name (PRA, FPC, FCA; 4.2.4.4), narrow and broad money (4.2.4.1), expenditure-switching policies by name (4.2.6.3), the World Trade Organization (4.2.6.2) and microfinance (4.2.6.5).

## Review log

- **26 Dec 2026, essay bank (Leith: "plenty and i mean plenty"):** a second set of 9, 15 and 25-mark questions, 18 for each topic
  (`x_more_<topic>.py`, written with `more.py`): five 9-markers (3 B, 2 A\*), seven 15-markers (3 B, 2 A, 2 A\*) and six 25-markers
  (3 B, 1 A, 2 A\*). They bring in the command words that the bank hardly used: "Evaluate policies", "To what extent do you agree
  ... Justify your answer" and "Discuss the view".
  - *Different questions, not reworded ones:* each last line was compared by script with every other question of the bank, the
    mock options and the unseen papers.
  - *Facts:* each explanation starts with "Checked 26 Dec 2026" and the source, or says that a figure is general knowledge
    and was not looked up.
- **25 Dec 2026, twists (Leith asked for new questions, "like ones u think [the board] may ask or a twist"):** 107 new questions in the
  13 topics with most to gain, 7 to 9 each (`x_twist_micro.py`, `x_twist_macro.py`): 100 multiple choice (18 B, 67 A, 15 A\*), two
  9-markers and five 25-markers. Each starts from something AQA often asks and changes one thing. The bank is now 1,487
  questions and 9,981 marks; no old question or id changed. The counts under "What is in it" are those of 23 December.
  - *Checked:* 63 of the numeric answers worked out again by a separate script, the other three by hand; every question,
    option and explanation read once more; all 1,487 run through the app.
  - *Ids:* `finalise()` now holds every question already in the pack to the options it has, so a topic can grow without
    changing the ids of the old ones. While drafting, restore `packs-econ.js` from git before each new build.
  - *Before writing essays,* compare the last line of each with the unseen papers (by script where possible); some drafts were left out
    for this reason.
  - *Recheck when new figures come out:* UK net migration (77,000, year to June 2026), long-term sick (2.70 million), OBR receipts
    for 2026–27, the 65p minimum unit price in Scotland, the New York charge ($9), the higher-rate threshold and £100,000 rule.
- **25 Dec 2026, ninth review, second part:** the other seven topics read in full as text. No faults found, so all 19 topics and the 27
  mock options have been read.
- **25 Dec 2026, ninth review (Leith asked for every question to be checked):** first part: the 12 topics in the February mock
  and the 27 mock options read in full as text (question, options, key, scheme, extract, explanation; figures by their labels).
  No wrong key and no wrong sum found.
  - *Put right:* explanations that talked about an option the question does not print (the watch-for of 23 December, 15 more);
    line references given twice ("line 3, line 3"); a wrong count in the Labour Force Survey explanation; growth of UK real GDP since
    1990 (almost 90%, not about 80%); the share of US maize used for ethanol (over a third); the soft drinks levy, which covers
    milk-based drinks from January 2028.
  - *Watch for:* an edit to an explanation can change which wrong options are printed, and so the id. Compare ids after every build.
- **24 Dec 2026, eighth review (real data in the last short questions and the contexts, and the fact checks; PRs 315, 316 and
  318 to 347):** every changed extract, table, scheme and source note read, the calculations redone and the newest figures looked up.
  - *Put right:* a one-mark answer that was the same as the full-mark one (Japan's price level: both came to -2.2%); the official
    study of the bus fare cap also says that benefits reach about £1 for each £1 once wellbeing is counted; the number of barber
    shops that opened in 2023 was not on the page named as its source; the US trade deficit in 1990 (goods only, not all trade).
  - *Watch for:* when a partial-credit line gives a wrong answer, round it and check that it differs from the right one.
  - *Recheck before use:* provisional 2026 pay figures (ONS), US data centre spending, battery prices and the bus fare cap.
- **24 Dec 2026, seventh review (the other 11 topics, PRs 289 and 291 to 300, and real data in the short questions, PRs 301 to
  309, 311 and 313):** every new extract, introduction, data table and scheme read; calculations redone; the main figures checked
  against their publishers. No rating was changed by the review.
  - *Facts put right:* extreme poverty in Ethiopia (42% in 2025 in the World Bank's October 2026 estimate, not 45%) and who pays for its
    December 2025 health agreement; the fall in aid in 2025 (23%, not "a fifth"); children in temporary accommodation in England
    (178,690 in June 2026, not "more than 130,000"); CPRE's finding on solar farms (59% of the largest farms, not two thirds of the
    land); the gap between UK output per hour and that of France and Germany; the source of Ireland's lending figures (BIS).
  - *Recheck before use:* the UK growth rate at the end of 2026 (ONS revises it), Ethiopia's poverty estimates, the tobacco sales
    ban (from 1 January 2027), and figures marked as general knowledge.
- **24 Dec 2026, sixth review (real markets and examples: financial markets, fiscal policy; PRs 285 and 287):** every new
  extract, introduction and scheme read, and the main figures checked against their publishers.
  - *Facts put right:* cash payments in the UK (8% in 2025, UK Finance, not "one in seven"); finance as a share of UK
    output (8%, House of Commons Library, not 9%); Argentina's GDP in 2024 (revised to -1.3%, not -1.8%); HS2 jobs (more
    than 33,000, December 2026 report to Parliament).
  - *Leftovers:* two source notes still said that the company or country was illustrative although both are now the UK.
  - *Recheck before use:* the December 2026 interest rate vote and Bank Rate, Denmark's food tax (due 2028), HS2's cost
    and dates, and Kenya's debt (the Treasury's own series differs by about a point in some years).
- **24 Dec 2026, real markets and examples (the other 13 topics; PRs 285, 287, 289 and 291 on):** the invented places and
  people of the difficulty pass and of the older contexts are gone from the 9, 15 and 25-mark questions and the contexts of these topics. Contexts,
  9-mark extracts and essay introductions now rest on real cases (Austria's mobile merger, FlixBus, Humira, dairy farms in
  the USA, house prices and child poverty in the UK). What was checked and when, what is from general knowledge and which
  numbers are only an example is in each explanation. `gen.py` now refuses a 25-mark scheme without an "Examples" row and an
  overall assessment. No rating was changed. A rewritten extract or context is a new question with a new id; essays keep theirs.
  - *Watch for:* a scheme line that still speaks of the old introduction (two were found and put right at the end), and
    figures marked as general knowledge, which nobody has yet checked at the source. The two-part Extract A questions (2 and 4 marks) got real
    data later the same day (PRs 301 on), and the full 40-mark contexts got it on 24 Dec
    (PRs 338 on). Production, costs and revenue followed in PR 323.

- **24 Dec 2026, fifth review (real markets and examples: price determination, labour market, market failure, government
  intervention, aggregate demand and supply, measures of performance; PRs 277 and 279 to 283):** every new extract,
  introduction and scheme read, and the main figures checked against their publishers.
  - *Facts put right:* FTSE 100 chief executives' pay (now £5.1 million, 130 to 1, High Pay Centre, July 2026); landfill
    tax in 1999 (£10 a tonne, not £8); business investment (revised on 22 Dec 2026 from 3.0% to 5.5% on the year);
    battery prices (they rose again in 2026); the ticket resale bill (in Parliament since 15 Dec 2026).
  - *Leftovers:* seven scheme lines still talked about the old invented stimulus (vans, miners, two factories on a lake).
    When an introduction is rewritten, read the whole scheme and the diagram note against the new text.
  - *Recheck before use:* Thames Water (court hearing January 2027), the Resale of Tickets Bill, and the UK carbon border
    charge (starts 1 January 2027).
- **23 Dec 2026, fourth review (the 230 standalone 9, 15 and 25-mark questions):** every question, extract and scheme
  read, and the calculations worked again. No wrong economics or arithmetic found, and no rank changed: the B ones are one
  idea with one diagram, and the A* ones need two markets, two opposing effects or a condition. Fixed in the app: a drill
  set at A* used to give an A* question only about a third of the time, and now every drill gives the rank picked.
- **23 Dec 2026, difficulty pass (all 19 topics):** 230 written questions added at B, A and A\*, each with its own rating. The evidence for every A\* was checked a second time against the examiner reports after the third review below.
- **23 Dec 2026, third review (the other 17 topics, and the contexts of Elasticity and Production):** every question read
  with its key, scheme and figure; no wrong key found.
  - *Ranks:* 12 contexts and essay pairs went from A* to A (1880), because their only evidence was that the angle was
    never set or that weak answers avoided it. That is not evidence that strong candidates lose marks. Every sub-topic
    still has an A*. A 9-mark part used alone tops out at A (`partQuestions` in store.js): what makes a context A* is its 25.
  - *Facts:* UK trade and current account figures moved to the ONS Pink Book 2026 (the older deficit figure had been
    revised). Bank Rate, CPI, pay gap, National Living Wage and OBR figures checked. Not checked at source: MMR uptake,
    HBAI, ONS wealth, OECD R&D, the BBC charter, Scottish minimum unit price and the UK ETS link.
  - *Wording:* garbled scheme lines from the variant writer, explanations that named options not shown, and extracts
    dated before the events in them. Fixed in the generator where the cause was there.
  - *Overlap with the 27 mock options* (`packs-econ-mock.js`): no copies. One fiscal 25 asked the same thing as a mock
    context, so it is now about growth as a way to close a deficit.
  - *In the app:* the MCQ, 9, 15 and 25 buttons return only that kind in every topic. "Sit the whole mock" now draws from
    this bank as well as the mock pack: one four-part context and one two-part essay, one micro and one macro.
  - *Gap:* there was no B written question except one 9-marker (filled by the difficulty pass).
- **23 Dec 2026, second review (Elasticity re-rank and Production, costs and revenue):** ranks checked against the
  evidence in `ranks.py` and kept; every A* answer re-worked by hand and right. Fixed: four explanation slips (an option
  count of "four" where there were three, twice; a garbled returns-to-scale sentence; a repeated phrase in the real-income
  YED explanation), the MC-from-averages explanation now names the options actually offered, and two essay stimuli made
  exact (Kodak filed for bankruptcy protection in 2012; food producers' profits rose with food prices in 2022 to 2023,
  instead of an unsourced "record profits in 2024"). Watch for: explanations that name wrong options the question does
  not show, and stimulus facts that sound precise but have no source.

### Third contexts (26 Dec 2026)

`x_ctx_micro.py` and `x_ctx_macro.py` hold one more full 40-mark context for each of the 12 February mock topics, so those
topics have three each. Every figure is real and dated in the explanation. Before adding another, check the titles in
`packs-econ-mock.js` as well as the bank: social care, cocoa, vapes, Turkey and the UK's own budget are taken there.

### Multiple choice at A* (26 Dec 2026)

`x_mcq_astar.py` adds 75 questions over all 19 topics (4 or 5 for each February mock topic, 2 to 5 for the rest). The
bank had 668 multiple choice questions at B and 123 at A*, and a topic's A* grade is claimed partly on multiple choice.
Each one joins two ideas or changes the usual routine, stays inside the 7136 specification, and every wrong number is a
named slip. The answers were worked out a second time without looking at the keys, and each stem was compared with every
multiple choice question already in the bank and in the mock pack.

## Multiple choice batch, 26 Dec 2026

Leith asked for every past multiple choice question on every topic "as well as loads more". `tools/econbank/m_*.py` adds
566 multiple choice questions (1 072 before, 1 638 now); every topic has between 64 and 109. `python3 tools/econbank/coverage.py` lists
which real questions have a twin: all 300 from the ten Paper 3s (June 2017, 2018, 2019, Nov 2020, Nov 2021, June 2022,
2023, 2024, 2025, specimen) and all 100 from five AS papers (P1 2022, 2023; P2 2018, 2022, 2023).

- They are twins: same idea and shape, new context and numbers, the real question named in `source`. This repository is
  public, so AQA's own wording is never copied into it.
- 2017 to Nov 2020, 2024, the specimen and the AS papers were read from the web as machine-made summaries of the
  question papers. Those twins were worked out from scratch and were not compared with AQA's mark schemes.
- Not found: the other AS papers and June 2026 Paper 3. Papers before 2017 belong to the old specification.
- `mcfig.py` holds the shared diagrams. A repeated equilibrium value shares one label ("P1, P2").
- **Families** (`tpl`): a paper takes at most two questions of a family. `topic.py` used to give all of a topic's
  multiple choice one family, so a set had 4 to 9 questions in place of 10. Each call line now has its own family, and
  `papers.js` no longer stops one mark short for multiple choice sets.
- **Second check:** the 459 new questions that are not pure calculations were answered again without the key, then
  compared: all 459 matched. Three were reworded because another option could be argued for (or the period was unclear):
  the national debt "must be true" one, the "flat payment" one on inequality and the four-year CPI table. Claude wrote
  and re-answered them, so this is not an outside check.
- **Before merging, all 566 were answered again** by another Claude without seeing the key: every one matched. After the
  rewording below, all 566 were read a second time with their answers and explanations.
- **Reworded to AQA's style.** The first draft tested the right things in plainer words than AQA uses. Set beside the real
  Paper 3s (Nov 2021, June 2022, June 2023, June 2025), nearly every stem or option list was rewritten. Rules for new ones:
  - "Which one of the following ...", or a sentence that the options finish. "All other things being equal," when it matters.
  - A figure is introduced by what it shows: "Figure 1 shows the aggregate demand (AD) curve and two ... for an economy."
  - AQA's words: increase, reduction, domestic, per week, in the short run. No chatty names or story detail.
  - Four options built the same way and about as long as each other, each wrong one a real mistake (right cause and wrong
    direction, right method and wrong base). Give four or more wrong options, so that the keys can be spread over A to D.
  - The right option was the longest in 58% of the worded questions in the draft and clearly the longest in 26%. Now it is
    42% and 4%. The older questions are being given the same wording, topic by topic: see "Rewording" below.
- `aqa-sheet.js` prints "the table" in a multiple choice question as "Table 1", with that name in bold above the table.

## Adding a topic

From the third topic on, topics are written with `tools/econbank/topic.py`: one file `t_<topic>.py` holding everything
(multiple choice, Extract A pairs, nine-markers, essay pairs and the two contexts). Each question carries its rating and
the evidence for it in the call itself, `ranks.apply` refuses a question without one and refuses a sub-topic with no A*
question, and the sub-topics are the spec bullets. Then run `python3 tools/econbank/gen.py`, and
`node tools/econbank/check.cjs "<topic name>" <folder>`, which puts every question through the app's own code in a
headless browser and saves pictures of the topic's figures to look at. The older way, still used by the first two topics:

Write `tools/econbank/t_<topic>.py` with a `register(B)` function, and `t_<topic>_ctx.py` with two full 40-mark
contexts through `ctx.context` (check every real fact on the day and date it in the explanation), (multiple choice through `B.mcqv` with a pool of
wrong options, so the keys can be balanced), add it to `MODULES` in `gen.py`, give every question an entry in `ranks.py` with its evidence (and make sure each
sub-topic has a question that really is A*), run it, bump
`VERSION` in `sw.js`, and add the topic above with its spec coverage. Keep ids stable: `gen.py` keeps the id an older
pack gave the same question text.

## Rewording (26 Dec 2026)

The multiple choice written before 26 Dec 2026 had the right economics in plainer words than AQA uses, and the right
option was the longest one in more than half of them. `tools/econbank/reword.json` holds the new wording, one entry per
question id: `was` (the old question and options, still what the topic files write), then the new `q`, `options`, `answer`
and `explanation`. `gen.py` builds the bank from the old wording first, so ids, ratings, sub-topics and saved progress
stay as they were, and puts the new wording in last. It stops if a topic file no longer matches `was`.

- To change a question that has been reworded, edit its entry in `reword.json`, not the topic file.
- The rules are the ones in "Multiple choice batch, 26 Dec 2026". Four options of similar length, every wrong one a real
  mistake, and the explanation must not talk about an option that is no longer there.
- Letters stay evenly spread in each topic (`gen.py` checks). If you add an entry, choose the order of its options so that
  this still holds.
- Row labels in a table are 14 characters at most, or the row is not drawn as a table. Put the long name in the text.
- Done: the 12 topics for the February mock (Aggregate demand and supply, Economic growth, Elasticity, Financial markets,
  Fiscal policy, Government intervention, Macroeconomic objectives, Market failure, Price determination, Supply-side
  policies, The international economy, The labour market).
