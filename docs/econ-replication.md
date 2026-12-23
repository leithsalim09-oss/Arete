# Replicating AQA A level Economics (7136) questions 1:1

This is the master guide for writing Areté Economics questions that are indistinguishable from real AQA questions. It
is built from every Economics paper and mark scheme Leith has sent (17 question papers, 15 mark schemes, the 4 Paper 3
Inserts and the AQA 7136 specification; list in `docs/sources.md`). The evidence, question by question with mark scheme answers, is in `docs/papers/econ/`.

**Every Economics question-writing session reads, in order:** this file, then `docs/econ-spec.md` (the whole spec
mapped to Areté topics, what is never required, and the spec points no real paper has tested yet), then the
`docs/papers/econ/` files for the paper and topics it is writing for. Each question names the real question it twins in `source` (for example
`"source":"AQA 2023 P1 Q07"`) and must pass the checklist in section 10.

**Examiner reports (15 Dec 2026):** what real candidates got wrong and what the top levels did, from 14 AQA
Reports on the Examination, is in `docs/econ-examiner-reports.md` (teaching guide, misconceptions by topic, question
type table, traps to build into papers) and `docs/papers/econ/report-*.md` (question by question). Read it before
teaching a topic, marking Leith's answers, or designing traps and MCQ distractors.

The aim is a twin: same command words, same structure, same marks, same mark scheme shape, same kind of data, same
difficulty, a different market, country or number. Never copy a real extract or its numbers (the repo is public, and
the bank would just be the paper).

---

## 1. The three papers

| Paper | Title | Content | Format | Marks | Time |
| --- | --- | --- | --- | --- | --- |
| 1 (7136/1) | Markets and Market Failure | Micro only | A: one data response of two (choose Context 1 or 2), 40 marks. B: one essay of three, 40 marks | 80 | 2 h |
| 2 (7136/2) | National and International Economy | Macro only | Same as Paper 1 | 80 | 2 h |
| 3 (7136/3) | Economic Principles and Issues | Micro and macro | A: 30 multiple choice, 1 mark each, 30 marks. B: one compulsory investigation, 50 marks | 80 | 2 h |

Each paper is a third of the A level. Calculator allowed in all three. The front page of Papers 1 and 2 advises
**1 hour on Section A, 1 hour on Section B**. Paper 3's investigation uses a separate Insert of extracts.

## 2. The question types (every one we have seen)

### Paper 1 and 2, Section A: a data response context (40 marks)

Each context has a **title** (from 2025 the title is printed beside "Context 1"), and three extracts:

- **Extract A (or D):** data only, nearly always two items side by side, "Figure 1: ..." and "Figure 2: ..." or a
  Table and a Figure, each with a "Source:" line (ONS, OECD, World Bank, IFS, IMF, Federal Reserve, a firm or think
  tank). Data covers 4 to 20 years and ends 1 to 2 years before the exam.
- **Extracts B and C (or E and F):** news-style text, 15 to 22 lines each, line numbers in the margin (every 5th line),
  "Source: News reports, 2023". B explains the issue with figures; C (or F) gives the policy debate, ending on a
  quotable claim.

Then four questions, always in this order and size:

| Part | Marks | Stem template (real wording) | What earns marks |
| --- | --- | --- | --- |
| 01 / 05 | 2 | "Using the data in Extract A (Figure 1), calculate ... Give your answer to one/two decimal place(s)." | Correct answer to the stated accuracy with correct units = 2; right answer with wrong rounding or wrong/missing units, or right method with wrong answer = 1 |
| 02 / 06 | 4 | "Explain how the data in Extract A (Figure 2) show that ..." | Levels 1 to 4 on two things: quoting evidence that shows the claim, and explaining **how** it shows it (see section 4) |
| 03 / 07 | 9 | "Extract B (lines 3–4) states that ‘...’. With the help of a diagram, explain [how/why] ..." ("analyse" in 2022; "explain how and to what extent" in 2024; "a suitable diagram" in P2 2022 and 2025) | 3 levels (1–3, 4–6, 7–9); a relevant, accurate, used diagram is needed for the top of Level 3 |
| 04 / 08 | 25 | "Extract C (lines 14–16) states that ‘...’. Using the data in the extracts and your knowledge of economics, [evaluate / assess the view that / discuss the view that / evaluate policies that could be used to / discuss the advantages and disadvantages of policies ...]" | 5 levels (see section 4). Evaluation throughout and a final conclusion for Level 5 |

The 9 and 25 always quote a line range from a different extract. In 2018 P1 Q08 the 25-marker quoted **two** extracts.

### Paper 1 and 2, Section B: essays (40 marks)

Three essays, answer one. Each has a **3 to 4 line stimulus** with a real statistic and a tension ("Some argue ...
However ..."), then:

| Part | Marks | Command words seen | Mark scheme |
| --- | --- | --- | --- |
| 09 / 11 / 13 | 15 | "Explain ..." (how, why, the determinants of, the main causes of, the factors which determine, the difference between, the role of, possible reasons why). Sometimes "using examples" | 3 levels: 1–5, 6–10, 11–15. No evaluation needed |
| 10 / 12 / 14 | 25 | "Evaluate the view that ...", "Assess the view that ...", "Discuss the view that ...", "Assess whether ...", "Evaluate how ...", "Evaluate whether ...", "To what extent do you agree that ...? Justify your answer.", "Using examples to illustrate your answer, assess ..." | Same 5-level grid as Section A |

The 15-marker builds the theory the 25-marker evaluates (for example, explain monopolistic competition's
inefficiency, then assess competition policy). Absolute words ("always", "best", "must", "rarely") appear in about
half the 25-mark stems and the mark scheme always rewards challenging them.

### Paper 3, Section A: 30 multiple choice (1 mark each)

- Stem is one to four sentences; "Which one of the following ..." is the dominant form. Options A to D, alphabetical by
  first word for text options, ascending for numbers.
- About half micro, half macro. Per paper: 7 to 9 calculations and 9 to 12 that read a figure or table.
- See section 6 for the archetypes and how the distractors are built.

### Paper 3, Section B: the investigation (50 marks)

A scenario ("You are an economist working for an organisation that ... You have been asked to review ... As part of
this investigation, you are to provide answers to three questions."), Extracts A to C (data and text) for Q31 and Q32,
and a news report Extract D (E in Nov 2021) for Q33.

**The Insert** (all four held: Nov 2021, 2022, 2023, 2025) is a separate booklet: a cover with the investigation title,
"Questions 31 to 33" and a bullet list of every extract title, a blank page, then the extracts, "END OF EXTRACTS".
Text extracts have line numbers on the right (1, then every 5th line) and end "Source: News reports, [month] [year
before the exam]". The pattern in all four:

- **Extract A:** 7 to 16 lines of text setting the scene (size of the industry or country, structure, recent trend),
  sometimes with a small table.
- **Extract B (the Q31 data):** mostly data: two to five figures (tables far more than charts; 2022 had two bar charts
  and a table), often with a 3 to 5-line text intro. Each figure has a numbered title with units and years, a "Source:"
  line (ONS, World Bank, UNDP, SMMT, BEIS, Statista, a data site "accessed [month year]") and notes defining units or
  odd values. Data compares 3 or more countries or firms, or runs 4 to 9 years. In Nov 2021 the data extract was C.
- **Extract C (supports Q32):** about 18 to 26 lines of text (standard print) giving the causes or mechanism Q32 asks to explain (tea price
  elasticities and shocks; aircraft demand drivers; trade factors for cars).
- **Extract D, the "news report" for Q33:** about 17 to 25 lines in standard print (2025's gigafactory extract is the longest), built two-sided (the case for the policy, then its costs
  or risks), often ending on a question or an unresolved debate.

The Q32 extract nearly lists the scheme's relevant issues (Nov 2021 Extract D lines up with the Q32 scheme point by
point), so a twin's Extract C must contain every mechanism its scheme rewards.

| Q | Marks | Stem template | Mark scheme |
| --- | --- | --- | --- |
| 31 | 10 | "To what extent, if at all, do the data suggest that ...? You must use the data in Extract B to support your assessment." | 3 levels: 1–3, 4–7, 8–10. Level 3 needs at least three well-developed issues, effective data use, some limits of the data and a supported final judgement |
| 32 | 15 | "Explain [possible reasons for / factors that / why] ..." | Same 15-mark grid as essays |
| 33 | 25 | "After considering Extract D, and the original evidence in Extracts A, B and C, would you recommend that ...? Justify your recommendation." (or "which policies, if any, would you recommend ...") | 25-mark grid. **An answer with no evaluation or supported recommendation is capped at 13** |

## 3. Assessment objectives

The level descriptors are written in the four AOs: AO1 knowledge and understanding (terminology, concepts), AO2
application (to the context and the data), AO3 analysis (logical chains of reasoning), AO4 evaluation (supported
judgements). How they fall by question type, as the grids show:

- **2-mark calculation:** application of quantitative skills only.
- **4-mark data:** application (quote the data) plus a short analysis (explain how it shows the claim).
- **9-mark and 15-mark:** knowledge, application and analysis. No evaluation required (2024 P1 Q07's "to what extent"
  is the only one that asks for a little).
- **10-mark (P3 Q31):** application to data plus evaluation (limits and a judgement).
- **25-mark:** all four; evaluation decides Levels 4 and 5.
- At least a fifth of the marks across the A level test quantitative skills (the 2-markers, MCQ calculations, data use
  in the 4, 10 and 25-markers).

The specification's weightings (A level, approximate % of the whole qualification): AO1 20–23, AO2 26–29, AO3 26–29,
AO4 22–25. Per paper, Papers 1 and 2 are AO1 5–8, AO2 7–10, AO3 9–11, AO4 7–10; Paper 3 is AO1 7–10, AO2 9–12, AO3
6–9, AO4 5–8. Quantitative skills are at least 20% of A level marks. Details and the full content map:
`docs/econ-spec.md`.

## 4. How the mark schemes work

Every mark scheme uses the same grids; only the "Relevant issues" or "Areas for discussion" list changes.

**2-mark calculations.** 2 for the right answer to the asked accuracy with the right units (Nov 2021 P1: the $ or £
sign is required for 2). 1 for: right answer, wrong
rounding; right answer, wrong units (an index written as %, a % difference written without "percentage points" or
%); right method, wrong answer. Tolerances are given for chart readings (±2 pp, ±50 GWh, ±100 000). When a percentage
change and a percentage-point difference could both be meant, the scheme allows both.

**4-mark data questions.**

| Mark | Descriptor |
| --- | --- |
| 4 | Includes evidence that shows the claim AND clearly explains how the data is evidence of it |
| 3 | Includes evidence that shows the claim AND an explanation of how |
| 2 | Some evidence AND a limited explanation |
| 1 | Evidence that does not clearly show the claim, OR no explanation |

The "Relevant issues" list always starts with the meaning of the key term, then 4 to 8 data points quoted with both
endpoints and a change ("from 31% to 27%", "+76.3%"), comparisons across countries or groups, and one line on why the
data shows the claim. Good answers use two or three pieces of data, compare, and link to theory. The list may read
the data both ways (Nov 2021 P1 Q06: larger negative gaps **and** smaller positive gaps for older workers both show
the claim).

**9-mark.** Level 3 (7–9): well organised, develops one or more key issues, sound knowledge, good application or data
use, clear chain of reasoning, a relevant diagram, accurate and used at the top of the level. Level 2 (4–6):
reasonable, may be confused in places, may include a diagram. Level 1 (1–3): brief, very limited application, diagram
unused or inaccurate. The scheme names a **"Suggested diagram"** and says other diagrams consistent with the
explanation are credited. P2 2022 Q03 warns that an AD shift alone does not explain why FDI raises exports. Nov 2021 P1 Q07 expects a labour
**demand** diagram (lower perceived MRP of workers with foreign qualifications) and credits a supply-shift diagram only
if the answer explains why supply differs.

**15-mark.** Level 3 (11–15): well organised, develops a **selection** of key issues, sound knowledge with few errors,
good application, well-focused analysis. Level 2 (6–10): relevant but some weaknesses, analysis not fully developed.
Level 1 (1–5): one or more issues identified, limited. Diagrams "taken into account". P3 2023 Q32 notes Level 3
should explain why price rises **and** falls: answer both directions when the question says "changes" or
"fluctuations".

**25-mark (all papers).**

| Level | Marks | Key words |
| --- | --- | --- |
| 5 | 21–25 | Sound, focused analysis and **well-supported evaluation throughout and in a final conclusion**; good data use |
| 4 | 16–20 | Sound, focused analysis and **some** supported evaluation |
| 3 | 11–15 | Some reasonable analysis but **generally unsupported** evaluation, judgements not well supported |
| 2 | 6–10 | Fairly weak, limited knowledge and analysis, weak unsupported evaluation |
| 1 | 1–5 | Very weak |

The "Areas for discussion" list follows a fixed recipe: definitions; the context and how the issue arose; the
benefits (as "o" sub-bullets); the costs; alternatives; real examples (UK and named cases: CMA rulings, Asda–Sainsbury's,
rail franchises, Brexit, the pandemic); **"market failure arguments"** and **"government failure arguments"** (Paper 1),
or trade-offs between objectives and time lags (Paper 2); and **"an overall assessment of ..."** restating the stem.

**10-mark (P3 Q31).** Level 3 (8–10): at least three relevant, well-developed issues; effective use of the data; some
appreciation of the data's limitations; a supported final judgement. Level 2 (4–7): at least two issues, satisfactory
data use, may note limits, judgement likely at the top. Level 1 (1–3): brief, poor data use, no limits, unsupported
judgement. The scheme states the conclusion good answers are "likely" to reach, but credits any well-supported one.

## 5. Topic frequency

### Paper 1 (micro), 6 papers: 2018, 2019, Nov 2021, 2022, 2023, 2024

| Topic (Areté name) | Times | Where |
| --- | --- | --- |
| The labour market | Every paper | Contexts on unions, automation, in-work poverty, ethnic pay gap, gig economy; essays on labour supply, monopsony and unions |
| Market structures / Perfect competition and monopoly | Every paper | Banking contestability, supermarkets oligopoly, pharma monopoly, monopolistic competition, price discrimination, contestability |
| Market failure (externalities, information) | Every paper | Cars and air pollution, batteries, sand, food information, complete vs partial |
| Government intervention and failure | Every paper | Competition policy, regulation vs property rights vs tax, rent controls, free internet, government failure |
| Privatisation / public ownership | 3 papers | Rail (2019), privatisation (2023), energy (2024) |
| Income and wealth distribution | 3 papers | Lorenz/Gini (2018), pre-tax inequality (2022), in-work poverty (2023) |
| Individual economic decision making (behavioural) | 3 papers | Rules of thumb (2019), rationality (Nov 2021), nudges for food (2024) |
| Production, costs, revenue; economies of scale | 3 papers | Profit's role (2018), shut-down (2019), economies of scale (Nov 2021, 2024) |
| Price determination, elasticity | 4 papers | Sand, student rents, minimum prices and PED/PES, XED, price mechanism |

### Paper 2 (macro), 6 papers: 2019, Nov 2021, 2022, 2023, 2024, 2025

| Topic | Where |
| --- | --- |
| Fiscal policy, budget deficit and national debt | Every paper: Scotland tax 2019, Greece debt Nov 2021, budget surplus 2023, deficit 2024 essay, national debt 2025 essay |
| International economy (exchange rates, trade, FDI, globalisation) | Every paper: depreciation, FX intervention, floating vs fixed, FDI in Africa, globalisation, deglobalisation, krone, BRICS+ |
| Inflation and macro objectives, trade-offs | Every paper: Phillips curve, low inflation as main objective, conflicts, inflation vs deflation |
| Economic growth, living standards, development | 5 papers: growth vs living standards, productivity, LEDC development, HDI |
| Financial markets and monetary policy | 4 papers: transmission mechanism, QE, credit, commercial banks, regulation, money supply |
| Supply-side policies | 4 papers: interventionist vs free market, productivity, inflation |
| Aggregate demand (multiplier, accelerator, consumption, saving) | 4 papers |

### Paper 3 (MCQ topics over 4 keyed papers: Nov 2021, 2022, 2023, 2025)

Every paper has: an elasticity calculation, a PPF or opportunity cost item, a behavioural item (nudge, bias, default
or mandated choice), a perfect competition / monopoly diagram item, a labour market item, an index-number or real-GDP
calculation, a financial-markets item (bank balance sheet, bond yield, liquidity and capital ratios, money supply),
an international item (comparative advantage, exchange rates, balance of payments, tariff), an aggregate demand or
supply diagram, and an output gap or economic cycle item.

## 6. Multiple choice archetypes (Paper 3) and distractor design

| Archetype | Example | How the wrong options are made |
| --- | --- | --- |
| Definition/identification | "Regulatory capture describes a situation in which" | Three true-sounding statements about neighbouring concepts |
| Concept applied to a vignette | Flood insurance bought after a rare flood: which biases? | Pairs of real biases, only one pair fitting both features |
| Elasticity calc | XED from a two-row table | Sign flipped (−12.5), ratio inverted (0.08) |
| Index/real values | Weighted price index; real GDP = nominal/price index × 100 | Unweighted mean, sum of changes, nominal multiplied instead of divided |
| Multiplier/MPC | £2bn G gives £5bn Y | k itself (2.5), MPS (0.4) |
| Output gap | Trend growth vs actual growth over two years | Treating growth rates additively |
| Profit with opportunity cost | Accounting profit minus forgone return | Accounting profit, forgone return, return on the wrong base |
| Mean of ratios | Mean GDP per capita of four countries | Total GDP over total population |
| Bank balance sheet / bond yield | Liquid assets from a balance sheet; coupon/market price | Including loans or investments; dividing by issue price |
| Diagram reading | MSB = MSC output; deadweight-loss areas; Lorenz shift; Phillips curve movement | Adjacent areas, private optimum, wrong direction |
| "Which combination" table | Imports, prices, vacancies in a boom | One element wrong in each other row |

## 7. Contexts: what AQA chooses

- **Paper 1:** a current UK market with a policy debate (banking competition, automation, sand scarcity, rail
  privatisation, pharma patents, ethnic pay gap, gig economy, supermarkets, EVs and batteries, in-work poverty,
  student housing, trade unions and strikes).
- **Paper 2:** one UK macro issue and one international case (Costa Rica, UK deficit, Greece debt, South Korea, Africa
  FDI, Argentina inflation, Ireland corporation tax, UK QE, UK productivity, Vietnam, Norway's krone and Singapore,
  BRICS+).
- **Paper 3 investigation:** an industry or country (aircraft manufacturing, Sri Lanka, UK automotive and
  gigafactories, climate change policy) where Q31 judges performance from data, Q32 explains a mechanism, Q33 asks for
  a policy recommendation.
- Data years end 1 to 2 years before the exam; text quotes named experts and organisations (OBR, CMA, TUC, IMF).

## 8. What separates the levels (from the descriptors)

- **Top of 9 and 15:** a correct, labelled diagram that the text refers to; chains of reasoning with each link named
  ("costs rise, so SRAS shifts left, so ..."); terms defined; the extract's context used, not generic theory.
- **25 at Level 5:** balanced analysis, judgement after each point (depends on elasticity, time period, size, the
  government's aim), data from the extracts quoted, and a conclusion that answers the exact stem (including words like
  "always" or "best") rather than summarising.
- **10-marker at Level 3:** three developed data points, comparison, at least one limitation, a clear verdict.
- **P3 Q33:** a recommendation is compulsory; no recommendation or evaluation means at most 13.
- What examiners actually reward and penalise at each level, with real failure rates: `docs/econ-examiner-reports.md`
  sections 1 and 2.

## 9. Writing Areté Economics questions from this guide

- **2-mark:** one formula from section 2 with fresh data; state the accuracy; mark scheme: `["2","Correct answer
  with units"]` split as `["1","Correct method ..."],["1","Correct answer ..."]`, with the actual numbers.
- **4-mark:** scheme rows name the actual data points to quote (endpoints and change) and the link sentence.
- **9, 15, 25 and 10-mark:** Areté stores mark-point rows, so write the scheme as the level grid summarised in one
  row per level plus the indicative content as rows (definitions, chain of reasoning, diagram, evaluation points,
  conclusion), using the real AQA wording above.
- **MCQ:** one correct option and three distractors built from wrong methods or neighbouring concepts (section 6).
- Diagrams: only Economics can carry a drawn diagram in Areté (see `docs/chatgpt-readme.md`).
- `source`: name the twin, for example `"AQA 2022 P2 Q03"` or `"AQA 2025 P3 MCQ 30"`.
- **Whole-spec coverage** (Leith, 22 Dec 2026: cover the whole spec in true exam-board style, not a twin of every past
  question): `docs/econ-spec.md` section 4 lists the spec points no real paper has tested. For those, write in the
  shape of a real question on a neighbouring point and say so in `source`, for example
  `"AQA style, spec 4.1.4.2, shape of 2023 P1 Q09"`. Never set what the spec says is not required (Gini
  calculation, multiplier from withdrawals, credit multiplier, accelerator or ratio calculations).
- Leith said to hold off writing new questions for now (14 Dec 2026): this guide is ready for when he says go.
- 15 Dec 2026: Leith asked for a small sample for the February 2027 mock, to be checked by ChatGPT before the rest is
  written: `docs/econ-mock-sample.md` (readable) and `docs/econ-mock-sample.json` (the exact items sent through the
  connector). It also shows how a whole context is stored: the extracts in `q`, parts 01 to 04, and for each
  level-marked part one row worth the full marks ("award ONE exact mark from the descriptors"), then the level
  descriptors and indicative content as 0-mark `""` rows. No cumulative ticks and no self-marking: Leith writes by
  hand and Claude or Codex marks. Give every item a stable `id`. Revision 2 follows Codex's review (Brain note
  "Economics pilot review · 265fedc · corrections before scaling"), which is the standard for the whole bank.
- A selectable mock needs two same-side contexts and three opposite-side essay pairs.
- 15 Dec 2026: Leith approved revision 2 as the minimum standard and said go. The full bank is built by
  `econ-bank/build.py` into `econ-bank/mock-feb27.json` (what is sent through the connector) and
  `econ-bank/mock-feb27.md` (readable). Write new options in the `econ-bank/*.py` modules with the helpers in
  `econ-bank/lib.py`: quote line numbers are computed from the extract text and every calculation is asserted.

## 10. Checklist for every Economics question

1. It twins a named real question (`source`), on the same paper and section.
2. The stem uses the real command words and template for its mark size (section 2), including the extract quote with
   line numbers for 9 and 25-markers.
3. Data looks like AQA data: sourced, recent, two items, numbers that give clean answers to the stated accuracy.
4. Marks match the type: 2, 4, 9, 25 (Section A); 15, 25 (essays); 1 (MCQ); 10, 15, 25 (investigation).
5. The mark scheme uses the matching grid (section 4) and lists the indicative content in AQA order, ending with
   market/government failure (or trade-offs) and "an overall assessment".
6. A calculation's answer is checked twice and the units are right (pp vs %, index has none).
7. MCQ distractors each come from a specific wrong method or a neighbouring idea.
8. No real extract text or exact figures copied.

## 11. Gaps (ask Leith)

See `docs/sources.md`. Still missing (23 Dec 2026): the June 2019 Paper 2 question paper; mark schemes for June 2019
Paper 1 and June 2024 Paper 2; the standard-print June 2025 Paper 3 Insert (we hold only the large-print one, whose
line numbers differ); the June 2023 Insert's Figure 6 (removed for copyright). Everything else now held: all four
Paper 3 Inserts, the June 2022 Paper 1 question paper, the November 2021 Paper 1 and Paper 3 mark schemes and the
specification (`docs/econ-spec.md`).
