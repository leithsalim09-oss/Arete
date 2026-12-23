# Economics question bank (AQA 7136 built-in pack)

Built-in pack `packs-econ.js`, made by `python3 tools/econbank/gen.py` (standard library only, a second or two). Started
23 Dec 2026 when Leith asked for AQA Economics as a built-in pack, built the same way as the CS bank (`docs/cs-bank.md`).
One topic per pull request. Like every pack, these questions are invisible to the connector's `bank_summary` and
`arete_overview`.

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
  black-on-white chart (`svg_chart` for data, `svg_plot` for diagrams), with every value labelled so the question can be
  answered from it. Tables stay as text tables. `gen.py` refuses to build if a Figure has no chart.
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
  new one was written on a documented trap (`t_el_astar.py`).
- Ranks B, A and A* only (1550 to 2040). `source` names the real question; "(shape)" means the shape is borrowed for a
  spec point that question did not test. Every extract and data set is labelled Areté illustrative; real facts in essay
  stimuli are named and dated in the item's explanation.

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

### Elasticity (23 Dec 2026, 74 questions, 316 marks; B 38, A 30, A* 6)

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
Extract B, 4 essay pairs (15 + 25). The 2022 P3 MCQ 08 prices (£30 to £25) and the 2023 P3 MCQ 03 cashew numbers are
not reused.

## Adding a topic

Write `tools/econbank/t_<topic>.py` with a `register(B)` function, add it to `MODULES` in `gen.py`, give every question an entry in `ranks.py` with its evidence (and make sure each
sub-topic has a question that really is A*), run it, bump
`VERSION` in `sw.js`, and add the topic above with its spec coverage. Keep ids stable: `gen.py` keeps the id an older
pack gave the same question text.
