# Economics flashcards: how they are written and which decks exist

Written 23 Dec 2026, when Leith asked this project to make the Econ flashcards while Claude B finishes the Econ
question bank. Reworked the same evening after Leith's feedback ("why am i getting a 9 marker with a diagram"):
387 notes (422 cards once cloze and reversed cards are split) in 19 decks, one deck per Areté Economics topic, sent
straight into Areté with `add_cards` (deck `Economics::<topic>`, subject `econ`, the exact topic name).

**The cards Leith plays are in `play/`** (`docs/play-cards.md`). On 25 Dec 2026 Leith asked for lots of them to be plain
definitions. They are in `play/cards-econ-definitions.js` (the 166 terms in the February mock topics) and
`play/cards-econ-definitions-rest.js` (the 41 for after it), with ids starting `ec-word-`. Each is one term: type the
definition, or pick the term from its definition after a miss. They come before the other new cards in their topic. When
one is changed, run `node tools/checks/econ-definitions.cjs`: it marks about 1,600 right and wrong answers, so a minimum
price cannot pass as a maximum price. Add answers for the new wording to `tools/checks/econ-definitions.txt`. If a mark is
for an example, a sign or a condition, the question asks for it, and the model answer has no example that earns nothing.

## The card rule

**A card is something Leith can answer from memory in a few seconds.** Full exam questions (9, 15 and 25-markers,
"With the help of a diagram, explain…", essay plans) do NOT go on cards: they belong in the question bank and papers.
Their content is broken into short cards instead:

- a definition, a fact or a dated UK example
- one short chain of reasoning ("Why does a monopsony pay a lower wage?")
- one evaluation point, fronted `Evaluation: …`
- one formula or method (cloze), or a short calculation with its working
- what shifts and which way on a diagram, with the diagram on the back
- a short list to recall, at most six items, each a few words

And, as before (Leith, 15 Dec 2026), a card holds exactly what earns full marks, nothing more:

- No brackets for asides, no "or" alternatives, no "e.g." or "i.e.", no "etc", no optional extras.
  Brackets are allowed only inside maths (`A ÷ (A + B)`). No `[n marks]` labels.
- Where several answers would score, one is chosen and carded.
- `build.py` lints every deck for these and prints `!!` lines to fix.

**Keep Leith's progress.** He studies these on more than one device. To change a card, send the same front again (it
updates in place) or send the new card with `"replaces": "<old front>"`. Only delete a card when there is nothing to
replace it with. Note: `replaces` keeps the old card's type and diagram, so only use it when the new card has the same
type (scheme for scheme) and the same diagram.

## Card types

| Type | Used for | Example |
| --- | --- | --- |
| `basic` | Definitions, one fact, one chain, one evaluation point, a UK example | "Define relative poverty." |
| `reversed` | Pairs worth learning both ways (term and definition) | Elasticity terms |
| `cloze` | Formulas and methods | "Gini = {{c1::A ÷ (A + B)}}" |
| `scheme` | Short lists, a three-step chain, a diagram shift: one point per line | "What does a subsidy do to supply, price and quantity?" |

- **Diagrams** are on 29 cards, on the back. Straight-line diagrams use the `axes` format (docs/flashcards.md); curved
  ones (PPF, LRAC, Phillips, Laffer, Lorenz) are inline `svg`. They are drawn in light colours, so the cream V4 card
  face shows them on a dark panel (`.flip .fc-dg svg` in v4/v4.css). Every diagram was rendered and checked.
- Tags: `econ`, a kind (`def`, `recall`, `chain`, `calc`, `method`, `diagram`, `eval`, `example`), the deck short name
  and a sub-topic.

## Decks

February mock topics (spec 3.1.3, 3.1.6, 3.1.8, 3.2.2 to 3.2.6) come first.

| Deck | Notes | Cards | Diagrams | File |
| --- | --- | --- | --- | --- |
| Price determination in a competitive market | 17 | 17 | 2 | price-determination.json |
| Elasticity | 22 | 31 | 1 | elasticity.json |
| The labour market | 26 | 27 | 4 | labour-market.json |
| Market failure | 25 | 28 | 3 | market-failure.json |
| Government intervention | 32 | 32 | 4 | government-intervention.json |
| Measures of economic performance | 13 | 16 | 0 | measures-of-performance.json |
| Aggregate demand and supply | 24 | 29 | 3 | ad-as.json |
| Economic growth | 14 | 14 | 1 | economic-growth.json |
| Macroeconomic objectives and policy | 21 | 23 | 1 | macro-objectives.json |
| Financial markets and monetary policy | 25 | 27 | 0 | financial-markets-monetary-policy.json |
| Fiscal policy | 20 | 20 | 1 | fiscal-policy.json |
| Supply-side policies | 13 | 13 | 1 | supply-side-policies.json |
| The international economy | 28 | 31 | 2 | international-economy.json |
| **Mock total** | **280** | **308** | | |
| Economic methodology and the economic problem | 10 | 10 | 1 | methodology.json |
| Individual economic decision making | 17 | 17 | 0 | individual-decision-making.json |
| Production, costs and revenue | 24 | 28 | 1 | production-costs-revenue.json |
| Perfect competition and monopoly | 17 | 18 | 1 | perfect-competition-monopoly.json |
| Market structures | 23 | 23 | 1 | market-structures.json |
| Income and wealth distribution | 16 | 18 | 2 | income-wealth-distribution.json |
| **Total** | **387** | **422** | **29** | |

## Pace

About 10 new Econ cards a day (agreed with ChatGPT alongside 15 new CS cards a day). From 24 Dec the mock decks take
about 31 days (to about 23 Jan), and the rest of the spec is first seen by about 3 Feb, before the 9 Feb mock.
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
