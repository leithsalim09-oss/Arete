# Saved data: topics and upgrades

Areté saves everything in one object (`localStorage` key `ascent.v1`, synced to Supabase as `ascent_data.data`). When that object no longer fits in localStorage (Safari on iPad allows about 5 MB, and the Brain's exam knowledge notes alone take over 2 MB), it moves to IndexedDB (database `arete-state`, store `kv`, key `ascent.v1`), the localStorage copy is removed and `ascent.v1.where` is set to `idb`. It stays there from then on. `A.boot` in store.js picks the right place on start.
Each subject in `subjects` carries its own `topics` list, so changing the defaults in `data.js` only affects new
installs. Existing saves are changed by upgrade steps in `store.js` (`A.upgrade`), which run on load, on restoring
a backup and on pulling data from the cloud. Every upgrade must be safe to run more than once.

## Topic ids

A topic is `{ id, name, group, custom? }`. Ratings (`ratings[id]`), questions, cards, matches, qualifying laps,
study sessions and ranked weekends all point at a topic by `topicId`. Ids are made from the name (`e-` + slug)
unless `data.js` gives one explicitly as `['Name', 'id']`, which keeps an old id after a rename.
Topic names are what the Claude connector and pasted question JSON use, so they must stay unique within a subject.

## Topic papers

`papers` is a list of finished topic papers: `{ id, ts, subjectId, topicId, sub, source, marks, got, time, limit,
matchId, qres: [{ id, q, subtopic, got, marks }] }` (times in ms). Questions that have been in a paper carry `paperAt`.
Saves from before December 2026 have no `papers` key, and the code reads it as empty. See `docs/topic-papers.md`.

## Built-in question packs

The easy Pure drills are a pack of their own, `packs-maths-drills.js` (`docs/mock-bank/drills.md`).

The Maths bank also has about 4,300 built-in questions in `packs-maths-pure.js`, `packs-maths-stats.js` and
`packs-maths-mech.js`, made by `tools/bankgen/gen.py` (Python with sympy and scipy: each template picks random
numbers and the answers and mark schemes are computed, never typed). Every pack item is a normal question item
(`docs/question-format.md`) with a stable `id` (a hash of its question text, never its mark scheme, and gen.py keeps
the id already in the pack file for the same text, so improving a scheme keeps progress; see `docs/mark-schemes.md`), `tpl` (the template function it came from,
kept on the question so papers can avoid two of the same template, see `docs/topic-papers.md`), `band` (the
template's difficulty label) and a numeric `difficulty`: the template's starting rating from
`tools/bankgen/ratings.py`, calibrated on the grade scale (D 1250 to S 2050; Leith's school class tests are about
B to A), plus a fixed +-40 nudge from the id so the ratings spread out. A new template needs an entry there, or
gen.py prints "no rating for" and falls back to its label. Newer modules (`t_dec.py`, `t_dec_stats.py`, added for the
December 2026 assessment topics) keep each template's rating next to it with `@rated(...)`, collected in the
module's `RATE` and merged by gen.py. New modules are appended to the end of their pack's list in gen.py so the
older modules keep their seeds and question ids. Run `python3 tools/bankgen/gen.py` from the
repo root to rebuild the files after changing a template, then bump the service worker version.

Pack questions are never saved in full. On load (`A.load`, `A.upgrade`) `A.mergePacks` builds each item once with
`A.buildQuestion` and adds it to `questions` in memory with id `pk_<id>` and `pack: <name>`. A pack question whose
text matches a saved question is skipped. Before saving, syncing or exporting, `A.persistable` takes pack questions
out again and keeps only what changed: `packState[id]` holds the fields that differ from the built question
(attempts, rating, style switch, `paperAt` and so on), and `packDel[id]` marks pack questions deleted in the Bank
page so they do not come back. Saves with no `packState` or `packDel` read them as empty. The connector can't
see pack questions, so each upload also carries `packCounts` (`A.packCounts` in bank.js): how many each topic has, by band, type and style.
`arete_overview` and `bank_summary` add them to the saved ones, and say so when a save has no counts yet. The unseen `econ-mock` pack is not counted.

## Upgrades

### 26 Dec 2026: four grades and climbs
`state.climbs[topicId]` holds the bars, rests, claim and defend laps of a topic (the shape is at the top of `climb.js`), and `state.grade4` marks the
one-time move from E to S grades to B, A, A* and S. `ratings[id].g` is now one of those four or empty. Rounds and laps are also saved in `state.papers`
with shape `round`, `claim` or `defend`. When two devices meet, the newest `t` of each topic wins. Rules: `docs/topic-grades.md`.

### Dec 2026: topic grades and the December assessment
`ratings[id]` gained `g` (topic grade, E to S), `gSrc` (paper, lap, rating or decay), `gAt`, `fails` (papers not
passed in a row at or below the grade) and `gHist` ([time, grade, reason], last 30). `A.play` and `A.cardPlay` now keep
every field on a topic instead of rebuilding it. Once (`gradeSeed1`), every started topic gets a grade: the highest
paper rank it passed (S counts as A*), otherwise the grade its rating reads as. Once (`decTest1`, only before 11 Dec
2026), the December assessment (10 Dec 2026, Maths, `test: true`) is added to `exams` with its topics, or its topics
are added to one already on that date. Exams can carry `topicIds`, `target` and `test`. Saved papers gained
`gradeMoves`, and each `qres` row a `d` (its share of the rating move). Rules: docs/topic-grades.md.

### Dec 2026: Year 2 binomial expansion is its own topic

Year 2 binomial (any rational n: negative and fractional powers, the |x| validity condition, partial fractions then
expanding) used to share 1.4.0 with Year 1, so a 1.4.0 lap was mostly Year 1. `splitBinomial` in `store.js` adds
`1.4.6 Binomial expansion, rational n` (id `m-1-4-6-binomial-expansion-rational-n`) after the other 1.4 topics. Its
rating starts fresh. Once (flag `binSplit1`), 1.4.0 questions filed under "Fractional and negative powers", or whose
text matches `A.isYear2Binomial` (a negative or fractional power, a root or reciprocal of a bracket in x, a validity
condition, partial fractions), move to 1.4.6, and so do matching 1.4.0 cards. Once (flag `binSeed1`), the built-in
Year 2 questions in `seeds.js` (`A.SEEDS.binomial2`, 7 Skill and 5 Exam style) are added, skipping any whose text is
already in the bank. 1.4.0 keeps its id, name and rating and is Year 1 only. A question imported to 1.4.0 that reads
as Year 2 is filed under 1.4.6 instead.

### Dec 2026: Skill or Exam style

Every question now has `style`, `"skill"` or `"exam"`. Once (flag `styleTag1`), questions and shelved questions
without one get a style from `A.guessStyle`. Rules and the Qualifying mix: `docs/question-styles.md`.

### Dec 2026: Fiscal policy and Supply-side policies split

Economics had one topic, "Fiscal and supply-side policies" (`e-fiscal-and-supply-side-policies`). It is now two:

- **Fiscal policy** keeps the old id, so its rating, history, laps and sessions carry on unchanged.
- **Supply-side policies** (`e-supply-side-policies`) is added straight after it. It starts with a copy of the old
  rating. Questions and cards on the old topic move to it when their text mentions supply-side policy
  (supply side, LRAS, privatisation, deregulation) and does not also mention fiscal policy (fiscal, budget,
  taxation, government spending, deficit, national debt, multiplier). Anything mixed stays on Fiscal policy and
  can be moved by hand.

Questions or cards still sent with the old topic name land on Supply-side policies (the importer matches the
new name inside the old one). Use one of the two new names.

### Dec 2026: Integration by substitution and Integration by parts split

Maths had one topic, "1.8.4 Substitution and parts" (`m-1-8-4-substitution-and-parts`). Leith asked on 22 Dec 2026
for it to be two (`splitIntegration` in store.js):

- **1.8.4 Integration by substitution** keeps the old id, so its rating, grade, history, papers, laps and the Test
  area shapes (trig substitution, other substitutions) carry on unchanged.
- **1.8.7 Integration by parts** (`m-1-8-7-integration-by-parts`) is added straight after it. It starts with a copy
  of the old rating and grade (also in `ratingsBackup`), because that history was earned on both methods.
- Once (flag `intSplit1`), saved 1.8.4 questions (shelved ones too) and cards that use parts move to 1.8.7
  (`A.usesParts`: the sub-topic or detail says parts, or the text says "by parts", tabular, uv minus, dv/dx = ...;
  the mark scheme is not read, because substitution schemes often list a parts alternative). **A question that
  uses both methods goes to 1.8.7**, since parts is nearly always the final, harder step. Any exam that listed
  1.8.4 gets 1.8.7 next to it; the Maths mock entry is refreshed (mocks.js flag `ctg8`).
- Pack questions name their topic in the generator (`tools/bankgen/t_mock184.py`, `t_mockB.py`): 75 on 1.8.4 and
  39 on 1.8.7. The Nov 2021 P1 Q11 twins (trapezium rule then parts) are on 1.8.7.
- Sub-topics: 1.8.4 has Integration by substitution and Mixed with other topics (partial fractions, binomial,
  stationary points); 1.8.7 has Integration by parts and Mixed with other topics (substitution first, trapezium rule).
- Items still sent with the old name, or to "1.8.4" without naming substitution, are read on import: parts goes to
  1.8.7, the rest to 1.8.4 (`A.splitIntTopic`). Use the new names.

### Dec 2026: broad Maths sub-topics

Maths questions now use a few broad sub-topics per topic (see `docs/question-format.md`). On every load the
upgrade maps any other sub-topic onto them with `A.broadSubtopic`: keywords in the sub-topic first, then in the
question text, else the topic's fallback (usually its "Mixed" heading). A sub-topic that names more than one
group, such as "Product and chain rule", goes to the Mixed heading. Topics without a list are left alone.

### Dec 2026: long Normal distribution questions shelved

The December assessment has one short Normal distribution question, so Normal distribution (2.4.1) questions worth
more than 6 marks were taken out of the bank. This runs once per save (flag `shelfNormal2412`). The questions move
to `shelvedQuestions`, which nothing serves, so they can be moved back into `questions` later. Long questions added
after the upgrade stay in the bank.

### Dec 2026: Normal laps removed

Qualifying is Ranked only. Nothing saved is deleted: old Normal laps (`mode: "topic"`) and card sprints
(`mode: "cards"`) stay in `qualis`, and an old lap's result page still opens. The only upgrade (`dropOldLap` in
`store.js`) clears `activeQ`, a stopwatch lap from the oldest Qualifying page that was left running, since it can no
longer be finished. Old links to `#/quali/run` and `#/quali/lap` go to the Qualifying page. `#/quali?topic=<id>` no longer picks a topic: since the Qualifying entry change, `#/quali` opens only after the Start button on a recommended session (it sets `A.ui.qGate`) and otherwise goes Home. Old text: it opened
it on that topic.

## Qualifying suggestions: `qfeedback`

`state.qfeedback` is a list of Leith's "Smart? Yes / No" answers on the Home "Today's Qualifying" card (advice only, December 2026),
kept for tuning the scheduler. One entry per topic per day (a second tap changes it, tapping the same answer again removes it):
`{ id, ts, day ('YYYY-MM-DD'), topicId, subjectId, size ('standard'|'quick'), need, why (the reason shown), slot (position in the day's list),
kind ('school'|'weekend'|...), answer ('yes'|'no') }`. The last 600 are kept. It is part of the saved state, so it syncs and exports with the rest.
