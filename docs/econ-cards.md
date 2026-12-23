# Economics flashcards: how they are written and which decks exist

Written 23 Dec 2026, when Leith asked this project to make the Econ flashcards while Claude B finishes the Econ
question bank. 319 notes (354 cards once cloze and reversed cards are split) in 19 decks, one deck per Areté Economics
topic, sent straight into Areté with `add_cards` (deck `Economics::<topic>`, subject `econ`, the exact topic name).
There were no Econ cards before this. This replaces the old "Econ cards only after a lesson" rule for these decks.

## The card rule

A card holds exactly what earns full marks, nothing more (Leith, 15 Dec 2026):

- No brackets for asides, no "or" alternatives, no "e.g." or "i.e.", no "etc", no optional extras.
  Brackets are allowed only inside maths (`A ÷ (A + B)`) and in the `[n marks]` label.
  "or" is allowed only where it is part of a definition, never as a choice of answers.
- Where several answers would score, one is chosen and carded.
- `build.py` lints every deck for these and refuses nothing silently: it prints `!!` lines to fix.

## Card types

| Type | Used for | Example |
| --- | --- | --- |
| `basic` | Definitions, one fact, a UK example | "Define relative poverty." |
| `reversed` | Pairs worth learning both ways (term and definition) | Elasticity terms |
| `cloze` | Formulas and methods | "Gini = {{c1::A ÷ (A + B)}}" |
| `scheme` | Lists, analysis chains, 9, 15 and 25-mark plans: one point per line | "Explain the role of profit in a market economy. [15 marks]" |

- **Exam cards** use the real AQA wording when they twin a past question, tagged `twin-YYYY-pN-qNN`
  (Nov 2021 is `twin-2021-nov-p1-qNN`). 35 cards twin real questions. Other exam cards are written in the same shape.
- **Essay plans** (15 and 25 marks) list the analysis chain, then `Evaluation:` lines and a `Judgement:` line, because
  micro essays are Leith's weak spot (KA2 micro essay 18/25) and the examiner reports say evaluation is where marks go.
- **Diagrams** are on 30 cards, only where the diagram earns marks. Straight-line diagrams use the `axes` format
  (docs/flashcards.md); curved ones (PPF, LRAC, Phillips, Laffer, Lorenz) are inline `svg` with light strokes for the
  dark card face. Every diagram was rendered with Playwright and checked before sending.
- Tags: `econ`, a kind (`def`, `recall`, `calc`, `method`, `diagram`, `exam`, `essay`, `eval`, `example`), the deck
  short name and a sub-topic.

## Decks

February mock topics (spec 3.1.3, 3.1.6, 3.1.8, 3.2.2 to 3.2.6) come first.

| Deck | Notes | Cards | Diagrams | File |
| --- | --- | --- | --- | --- |
| Price determination in a competitive market | 16 | 16 | 2 | price-determination.json |
| Elasticity | 18 | 27 | 1 | elasticity.json |
| The labour market | 21 | 22 | 4 | labour-market.json |
| Market failure | 20 | 23 | 3 | market-failure.json |
| Government intervention | 23 | 23 | 4 | government-intervention.json |
| Measures of economic performance | 13 | 16 | 0 | measures-of-performance.json |
| Aggregate demand and supply | 17 | 22 | 3 | ad-as.json |
| Economic growth | 12 | 12 | 1 | economic-growth.json |
| Macroeconomic objectives and policy | 18 | 20 | 1 | macro-objectives.json |
| Financial markets and monetary policy | 20 | 22 | 0 | financial-markets-monetary-policy.json |
| Fiscal policy | 15 | 15 | 1 | fiscal-policy.json |
| Supply-side policies | 12 | 12 | 1 | supply-side-policies.json |
| The international economy | 24 | 27 | 2 | international-economy.json |
| **Mock total** | **229** | **257** | | |
| Economic methodology and the economic problem | 8 | 8 | 1 | methodology.json |
| Individual economic decision making | 16 | 16 | 0 | individual-decision-making.json |
| Production, costs and revenue | 21 | 25 | 1 | production-costs-revenue.json |
| Perfect competition and monopoly | 15 | 16 | 1 | perfect-competition-monopoly.json |
| Market structures | 19 | 19 | 1 | market-structures.json |
| Income and wealth distribution | 11 | 13 | 2 | income-wealth-distribution.json |
| **Total** | **319** | **354** | **30** | |

## Pace

About 10 new Econ cards a day (agreed with ChatGPT alongside 15 new CS cards a day). From 24 Dec the mock decks take
about 26 days (to about 18 Jan), and the rest of the spec is first seen by about 28 Jan, well before the 9 Feb mock.
Study the mock decks first.

## Facts

Figures were checked on 23 Dec 2026. Anything that moves (Bank Rate, CPI) is never stated as "current" on a card; cards
give dated events instead (CPI 11.1% in Oct 2022, Bank Rate 0.1% in Mar 2020). The National Living Wage card says
£12.71 from April 2026. Check dated figures again before adding new ones.

## How to change or add cards

1. Edit the deck module `tools/econcards/d_<deck>.py` (helpers in `kit.py`: `B` basic, `S` scheme, `Z` cloze,
   `axes`, `line`, `eq`, `at`).
2. Run `python3 tools/econcards/build.py`. It writes `cards/econ/<slug>.json`, lints the rule above and checks for
   duplicate fronts.
3. Send the deck's JSON items with the connector's `add_cards`. A card whose front already exists is updated and keeps
   its progress. To change a front, send the new card with `"replaces": "<old front>"`; to remove one, `"delete": true`.
   Never send a second copy to delete later.
