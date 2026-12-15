# Economics mock: sample questions for checking

Revision 2, 15 December 2026. A small sample for the February 2027 AQA mock (80 marks, 2 hours: one 40-mark micro section and one 40-mark macro section, no multiple choice), corrected after Codex's review (Brain note "Economics pilot review · 265fedc · corrections before scaling"). Together the two items make one answered paper. They follow `docs/econ-replication.md`; `source` names the twin. The exact JSON is in `docs/econ-mock-sample.json`. Revision 2 is a draft for review and has NOT been sent to the bank yet.

## What changed since revision 1 (commit 265fedc)

| Review point | Fix |
| --- | --- |
| 01 should twin 2024 P1 Q05, a difference of two means | 01 now asks for the mean of the last two years minus the mean of the first two: 7.65 − 7.20 = **0.45 percentage points**, two decimal places, order stated |
| 03 treated slower supply growth as a guaranteed fall, and council fees as a hard wage ceiling | Scheme now says the visa closure slows supply growth (falls only if leavers aren't replaced) and that fee pressure limits the wage rise but is not a ceiling |
| 04 blurred councils and employers | Councils buy care services; providers employ care workers. Monopsony point rewritten for providers in local labour markets, with councils' buying power on fees as a separate point |
| 04 quote line numbers | Quote starts on line 16: now "lines 16–17" |
| 09 overclaimed | Adds lower debt servicing raising discretionary cash flow for borrowers (savers lose); net exports and inflation now "may", with conditions; one-off price level rise vs sustained inflation |
| Stimulus implied the MPC knew July CPI (3.8%) at the 7 August cut | Now: inflation "was 3.6% in June 2025 and then 3.8% in July" |
| 10 examples merged 2009 and 2020 | 2009: 0.5% and QE (plus the VAT cut); 2020: 0.1%, more QE, plus furlough |
| 10 missed that monetary policy affects public debt service | Added as an interaction point |
| 10 sources mislabelled | 10 now twins AQA 2025 P2 Q10 ("Assess the view that X is better than Y"), stem reworded to match; 2024 P2 Q14 and Nov 2021 P2 Q14 labelled style references only |
| Cumulative level ticks | Every level-marked part now gets one exact mark from the descriptors. No self-marking |
| Stable ids | `econ-mock-feb27-A-micro-01`, `econ-mock-feb27-B-macro-01` |

**Bank note:** revision 1 of both items is already in the bank. The inbox matches on the opening `q` text. The context's `q` is unchanged, so resending it updates it in place. The essay stimulus changed, so resending would add a second copy: the old essay item should be deleted from the bank first (Settings, Question bank).

**Not done yet (scaling):** a selectable mock needs two same-side contexts and three opposite-side essay pairs. That waits until this revision passes review.

**For the checker:** please judge each part against the real AQA question it twins (stem wording, marks, data, mark scheme). Extract data is illustrative and labelled as such, except the National Living Wage rates and the Bank Rate and CPI figures, which are real.

**How marks are stored:** each level-marked part (4, 9, 15, 25) has one row worth the full marks that says to award ONE exact mark from the level descriptors, which follow as 0-mark rows, then the AQA-style indicative content as 0-mark rows. No self-marking: Leith writes by hand and Claude or Codex marks.


---

## Section A context · micro: The labour market

- Twins: AQA 2024 P1 Q05–Q08 (Context 2: trade unions and public sector pay); 01 twins Q05 (difference between two means)
- Sub-topic: Labour shortages and wages
- Total: 40 marks


```text
Context 1: Staff shortages in adult social care

Study Extracts A, B and C and then answer all parts of Context 1 which follow.

Extract A

Table 1: Adult social care in England, vacancy rate and care workers recruited from overseas, 2019/20 to 2024/25

Year     | Vacancy rate (%) | Care workers recruited from overseas (thousands)
2019/20  |  7.6 |  16
2020/21  |  6.8 |  14
2021/22  | 10.7 |  20
2022/23  |  9.9 |  70
2023/24  |  8.3 | 105
2024/25  |  7.0 |  50

Source: Areté illustrative data, modelled on Skills for Care workforce reports

Figure 1: Median hourly pay of care workers compared with the National Living Wage and entry-level supermarket pay, April 2019 to April 2024 (£)

April | Care workers (independent sector) | National Living Wage | Entry-level supermarket workers
2019  | 8.50 | 8.21 | 8.90
2020  | 9.00 | 8.72 | 9.30
2021  | 9.30 | 8.91 | 9.60
2022  | 9.80 | 9.50 | 10.30
2023  | 10.60 | 10.42 | 11.10
2024  | 11.60 | 11.44 | 12.20

Source: National Living Wage, GOV.UK (real April rates); other series Areté illustrative data

Extract B: Care providers warn of staffing crisis as visa route closes

 1  Adult social care in England has around 1.6 million jobs, more than the NHS.
    Most care workers are employed by private firms and charities, but much of the
    money that pays them comes from local councils, which buy around half of all care
    places at fees they set themselves. Providers say that these fees leave little
 5  room to raise pay above the legal minimum.
    In 2022, the government made care workers eligible for the Health and Care visa,
    allowing providers to recruit from overseas. Over the next two years, tens of
    thousands of care workers arrived, mainly from India, Nigeria and Zimbabwe, and
    the vacancy rate fell. However, in July 2025 the government closed the overseas
10  care worker visa to new applicants, arguing that employers had relied on migration
    instead of improving pay and conditions.
    Care providers reacted angrily. 'Ending overseas recruitment will only push wages
    up if councils pay us more,' said the chief executive of one care home group.
    'Otherwise, beds will close and people will be left without care.' Around a
15  quarter of care workers leave their job each year, and many move to retail and
    hospitality, where the work is less demanding and the pay is often higher.

Source: Areté illustrative extract, modelled on news reports, 2025

Extract C: Would a sector minimum wage fix social care?

 1  Trade unions and many economists argue that the root cause of the staffing crisis
    is low pay. Under the government's plans, a Fair Pay Agreement would allow
    employers and unions to negotiate a minimum rate of pay for the whole care sector,
    which could be set above the National Living Wage. Supporters say that higher pay
 5  would attract workers from retail, cut staff turnover and reduce spending on
    agency staff, who can cost providers twice as much as directly employed workers.
    Others are not convinced. One care provider said that a higher wage floor, without
    extra funding, would force some smaller homes to close. Councils already spend
    most of their budgets on social care and say that they cannot pay higher fees
10  unless central government gives them more money. Some economists also argue that
    pay is only part of the problem: care work is physically and emotionally demanding,
    there is little career progression, and many workers are on zero-hours contracts.
    Other proposals include a recognised qualification and career ladder for care
    workers, greater use of technology such as remote monitoring, and reopening
15  overseas recruitment for a limited period. However, according to one union leader,
    'only a legally binding minimum wage for care workers, set well above the National
    Living Wage, will end the staffing crisis for good.'

Source: Areté illustrative extract, modelled on news reports, 2025
```


### 01 (2 marks)

Using the data in Extract A (Table 1), calculate the mean vacancy rate in adult social care for 2023/24 and 2024/25 and the mean vacancy rate for 2019/20 and 2020/21. Subtract the 2019/20 and 2020/21 mean from the 2023/24 and 2024/25 mean. Give your answer to two decimal places.

**Mark scheme**

- **[2]** Correct answer to two decimal places with units: 0.45 percentage points (0.45% also accepted). Working: (8.3 + 7.0)/2 = 7.65; (7.6 + 6.8)/2 = 7.20; 7.65 − 7.20 = 0.45
- Award 1 mark only for: the right answer without units (0.45); OR the right answer with wrong rounding (0.5 percentage points); OR a correct method (both means found and subtracted) with a wrong answer, given with units
- Reversed subtraction (the 2019/20 and 2020/21 mean minus the 2023/24 and 2024/25 mean, giving −0.45): 1 mark only. Twin of AQA 2024 P1 Q05 (difference between two means, percentage points)


### 02 (4 marks)

Explain how the data in Extract A (Figure 1) show that care work may have become less attractive than other low-paid jobs between 2019 and 2024.

**Mark scheme**

- **[4]** Award ONE exact mark from 0 to 4 using the descriptors below (no adding up of rows)
- 1 mark: evidence that does not clearly show the claim, OR evidence with no explanation
- 2 marks: some relevant evidence AND a limited explanation
- 3 marks: evidence that shows the claim AND an explanation of how
- 4 marks: evidence that shows the claim (endpoints and comparisons) AND a clear explanation of how the data is evidence of it
- Relevant: workers compare pay across jobs they could do, so relative pay affects the supply of labour to care
- Care pay above the NLW by 29p in 2019 (£8.50 vs £8.21) but only 16p in 2024 (£11.60 vs £11.44): the premium nearly halved
- Supermarket pay above care pay in every year; the gap widened from 40p (£8.90 vs £8.50) to 60p (£12.20 vs £11.60)
- Care pay rose about 36.5% (£8.50 to £11.60), less than the NLW (about 39.3%) and supermarket pay (about 37.1%)
- Care work is more demanding, so a lower wage than retail means the compensating differential has gone the wrong way
- Good answers may note the data only covers pay, not non-wage factors, and that all figures are nominal


### 03 (9 marks)

Extract B (lines 9–10) states that 'in July 2025 the government closed the overseas care worker visa to new applicants'.

With the help of a diagram, explain how and to what extent ending overseas recruitment is likely to affect the wage of care workers.

**Mark scheme**

- **[9]** Levels of response: award ONE exact mark from 0 to 9 using the level descriptors below (no adding up of rows)
- Level 1 (1–3 marks): brief or superficial; very limited knowledge and application; little or no chain of reasoning; diagram missing, inaccurate or not used
- Level 2 (4–6 marks): reasonable but may be confused in places; some relevant knowledge and application; analysis not fully developed; may include a relevant diagram
- Level 3 (7–9 marks): well organised; develops one or more key issues; sound knowledge with few errors; good application to the context; clear chain of reasoning; a relevant, accurate diagram that is used (needed for the top of the level)
- Suggested diagram: labour market for care workers, wage on the vertical axis, number employed on the horizontal; supply of labour shifts left relative to demand, S1 to S2 (or, with demand rising, supply grows more slowly than demand); at the old wage W1 there is excess demand (a shortage); if the wage can adjust it rises to W2, employment L2 is below what it would otherwise have been. Other diagrams consistent with the explanation are credited
- Wage set by the demand for and supply of labour; overseas recruits had increased supply (Table 1: 70 000 and 105 000 in 2022/23 and 2023/24)
- Closing the visa cuts the inflow of new recruits. This slows the growth of labour supply; it is not guaranteed to fall. Supply falls only if leavers (about a quarter a year, lines 14–15) are not replaced by domestic recruits; existing visa holders stay
- Demand for care workers is rising with an ageing population, so even slower supply growth widens the shortage at the current wage
- Shortage at the existing wage; providers compete for staff, bidding the wage up (signalling, rationing and incentive functions of the price mechanism)
- Higher wage attracts domestic workers from retail and hospitality (extension along supply) and reduces turnover
- Extent: elasticity of demand for care workers (derived demand for care, few substitutes, so fairly inelastic: wage rises a lot, employment falls little)
- Extent: elasticity of supply (if workers can easily move from retail, supply is elastic and the wage needs to rise less)
- Extent: council fees squeeze providers' ability to pay (lines 3–5, 12–13). This limits how far the wage rises but is not a hard ceiling: providers can charge self-funders more, accept lower margins, or switch spending from agency staff to pay. If wages are sticky, the shortage persists and some care places close
- Extent: the size of the effect depends on how many recruits the visa route was supplying (Table 1: 50 000 in 2024/25, down from 105 000) relative to the total workforce; most care pay sits near the NLW floor, so the market wage was already close to the legal minimum


### 04 (25 marks)

Extract C (lines 16–17) states that 'only a legally binding minimum wage for care workers, set well above the National Living Wage, will end the staffing crisis for good.'

Using the data in the extracts and your knowledge of economics, evaluate the view that a minimum wage for care workers, set above the National Living Wage, is the best way to reduce labour shortages in adult social care.

**Mark scheme**

- **[25]** Levels of response: award ONE exact mark from 0 to 25 using the level descriptors below (no adding up of rows)
- Level 1 (1–5 marks): very weak; little relevant knowledge; no real analysis or evaluation
- Level 2 (6–10 marks): fairly weak; limited knowledge and analysis; evaluation weak and unsupported
- Level 3 (11–15 marks): some reasonable analysis, but evaluation generally unsupported; judgements not well supported
- Level 4 (16–20 marks): sound, focused analysis with some supported evaluation; good use of data or examples
- Level 5 (21–25 marks): sound, focused analysis and well-supported evaluation throughout and in a final conclusion that answers the exact question; good use of the data in the extracts
- Definitions: labour shortage (excess demand for labour at the current wage); minimum wage (a legal price floor); sector minimum wage via a Fair Pay Agreement
- Context: care pay barely above the NLW (premium 29p to 16p) and below supermarket pay (gap 40p to 60p); vacancy rate peaked at 10.7%; overseas route closed (Extract B)
- Benefits: if the current wage is below the market-clearing wage, a floor near equilibrium removes the shortage (extension along supply); attracts workers from retail (Extract C lines 4–6)
- o lower turnover saves recruitment and training costs and agency spending (agency staff can cost twice as much)
- o monopsony argument: providers are the direct employers of care workers and, in local labour markets, a large provider may have monopsony power, paying below the competitive wage and employing fewer; a minimum wage set between the monopsony wage and the competitive wage can raise both W and L
- o councils are not the employers: they are the dominant buyers of care services, and their buying power holds down the fees providers receive, which is why providers say they cannot raise pay (Extract B lines 2–5)
- o efficiency wage: better paid staff more productive and better quality care
- Costs: unless councils pay higher fees for care services (or central government funds them), providers' costs rise faster than revenue; some smaller homes close, demand for care workers falls and fewer are employed (Extract C lines 7–10)
- o if set well above equilibrium in a competitive market, excess supply: fewer jobs, not fewer shortages of care
- o higher fees for self-funders; fiscal cost if central government pays; opportunity cost of public money
- Pay is only part of the problem: non-pecuniary factors (demanding work, zero-hours contracts, no career ladder) affect labour supply, so pay alone may not end shortages
- Alternatives: higher council funding (tackles the root cause of low fees); qualification and career ladder (raises supply and productivity in the long run); technology such as remote monitoring (reduces labour demand); limited reopening of overseas recruitment (shifts supply right quickly but political and dependency issues); banning or limiting zero-hours contracts
- Market failure arguments: social care as a merit good with positive externalities (frees NHS beds); information failure; inequality of low-paid, mainly female workforce
- Government failure arguments: setting the right level is hard (information); unintended consequences (closures); funding and political constraints; time lags of a Fair Pay Agreement
- Evaluation: depends on size of the rise relative to the market-clearing wage, elasticity of demand for care workers, who funds it, the degree of monopsony power, short run vs long run; best combined with funding and non-pay measures; 'only' and 'for good' are absolute claims to challenge
- An overall assessment of whether a care minimum wage is the best way to reduce labour shortages


_Note:_ Leith writes the answer by hand; Claude or Codex marks it. 01 is point-marked. 02, 03 and 04 get one exact mark each from the level descriptors (no ticking or adding rows). The 0-mark rows are AQA-style indicative content. Data in Extracts A to C is illustrative, written for Areté (only the National Living Wage rates are real).


---

## Section B essay pair · macro: Financial markets and monetary policy

- Twins: 09 twins AQA 2019 P2 Q11 (transmission mechanism); 10 twins AQA 2025 P2 Q10 ('Assess the view that X is better than Y'); style references only: AQA 2024 P2 Q14 (taxation and deficits), Nov 2021 P2 Q14 (cyclical instability)
- Sub-topic: Monetary policy and the transmission mechanism
- Total: 40 marks


```text
Essay 1

Between August 2024 and August 2025, the Bank of England's Monetary Policy Committee (MPC) cut Bank Rate five times, from 5.25% to 4%, although CPI inflation was 3.6% in June 2025 and then 3.8% in July, well above the 2% target. At the same time, the government's fiscal rules limited its ability to increase spending or cut taxes to support the economy. Some economists argue that monetary policy is now the main tool for managing the economy. Others argue that changes in interest rates take too long to work and that fiscal policy is more powerful.
```


### 09 (15 marks)

Explain how a cut in Bank Rate is likely to affect the level of aggregate demand and the rate of inflation in an economy.

**Mark scheme**

- **[15]** Levels of response: award ONE exact mark from 0 to 15 using the level descriptors below (no adding up of rows)
- Level 1 (1–5 marks): one or more relevant issues identified; very limited knowledge and analysis; little or no application
- Level 2 (6–10 marks): relevant answer with some weaknesses; reasonable knowledge; analysis not fully developed or partly confused
- Level 3 (11–15 marks): well organised; develops a selection of key issues; sound knowledge with few errors; good application; well-focused analysis with clear chains of reasoning; diagrams accurate and used
- Bank Rate set by the MPC to meet the 2% CPI inflation target; a cut is expansionary monetary policy
- Market rates: commercial banks cut lending and mortgage rates (tracker and new fixed deals); saving less rewarding
- Consumption: cheaper credit; lower debt-servicing costs on variable-rate and newly fixed mortgages and loans increase discretionary cash flow for those borrowers, so they can spend more; less incentive to save; consumer confidence. Savers lose interest income, so the net effect is smaller
- Investment: lower cost of borrowing, more projects profitable (expected return above interest rate); business confidence
- Asset prices and wealth effect: house and share prices rise, households feel wealthier and spend more
- Exchange rate: lower rates may reduce hot money inflows and the pound may depreciate (not certain: depends on other central banks and expectations); exports cheaper and imports dearer, so net exports may rise, depending on price elasticities and time lags; dearer imports add to costs
- AD shifts right (C + I + X − M rise); multiplier effect; diagram with AD1 to AD2 and a higher price level and real output
- Inflation: higher AD may add demand-pull pressure, more so the closer output is to full capacity (steeper part of the AS curve); with spare capacity, mostly real output rises. Any rise may be a one-off increase in the price level rather than sustained inflation; expectations and the credibility of the 2% target matter
- Time lags (up to 18 to 24 months); size depends on spare capacity, confidence, banks passing on the cut, fixed-rate mortgages
- Level 3 answers explain several channels with clear chains of reasoning and link them to both AD and inflation


### 10 (25 marks)

Assess the view that monetary policy is better than fiscal policy for managing the level of aggregate demand.

**Mark scheme**

- **[25]** Levels of response: award ONE exact mark from 0 to 25 using the level descriptors below (no adding up of rows)
- Level 1 (1–5 marks): very weak; little relevant knowledge; no real analysis or evaluation
- Level 2 (6–10 marks): fairly weak; limited knowledge and analysis; evaluation weak and unsupported
- Level 3 (11–15 marks): some reasonable analysis, but evaluation generally unsupported; judgements not well supported
- Level 4 (16–20 marks): sound, focused analysis with some supported evaluation; good use of data or examples
- Level 5 (21–25 marks): sound, focused analysis and well-supported evaluation throughout and in a final conclusion that answers the exact question; good use of relevant examples
- Definitions: monetary policy (Bank Rate, QE, by the independent MPC); fiscal policy (government spending, taxation, the budget balance); demand management
- Case for monetary policy: set by an independent central bank (credibility, anchors inflation expectations, no political cycle); can change quickly, meets eight times a year; reversible; affects the whole economy
- o a Bank Rate change needs no new tax or spending package, so it can be used when fiscal rules limit fiscal stimulus; it still affects the public finances indirectly, because debt interest changes as government borrowing reprices
- o fiscal policy has long decision and implementation lags (budgets, infrastructure); crowding out if government borrowing raises interest rates
- Case against: monetary policy's transmission takes 18 to 24 months; many fixed-rate mortgages delay the effect; banks may not pass on cuts
- o liquidity trap or zero lower bound (2009 to 2021): rates cannot fall much further, so QE or fiscal policy needed; low confidence means cheap credit is not used
- o blunt tool: same rate for all regions and sectors; hits borrowers and housing, side effects on asset prices and inequality; exchange rate effects
- o fiscal policy can be targeted (regions, low-income households with a high MPC), works directly through G, has a multiplier; automatic stabilisers work immediately
- o conflicts: the MPC cut rates while inflation was well above target (3.6% in June 2025), a trade-off between supporting growth and hitting the inflation target; supply shocks (energy prices) cannot be fixed by either demand-side tool
- o the two interact: as government borrowing reprices, a lower Bank Rate reduces the government's debt-servicing costs (and the interest paid on QE reserves), giving fiscal policy more room; a higher Bank Rate does the opposite
- Examples: 2009, Bank Rate cut to 0.5% and QE began, alongside a temporary VAT cut; 2020, Bank Rate cut to 0.1% and more QE, alongside fiscal support such as the furlough scheme; 2022 to 2023 rate rises to 5.25%; 2024 to 2025 cuts while fiscal rules limited fiscal policy
- Evaluation: depends on the cause and size of the shock, where interest rates start, the state of public finances, confidence, the time period; policies work best when coordinated, not as rivals
- Trade-off arguments: growth vs inflation; debt sustainability; time lags of both policies
- An overall assessment of whether monetary policy is better than fiscal policy for managing aggregate demand


_Note:_ Answer both parts (15 then 25). Leith writes by hand; Claude or Codex marks with one exact mark per part from the level descriptors. The 0-mark rows are indicative content. The Bank Rate and CPI figures in the stimulus are real (Bank of England, ONS).
