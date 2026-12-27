# Test area (`#/test`)

One page for every exam that has topics. It reads `state.exams` through `A.focusExams()` (countdown.js), so any exam
with `topicIds` and a date in the future appears on the strip at the top.

- **Drills** uses the exam’s recommended order (when supplied), otherwise priority then readiness.
  Choose Syllabus order to follow the subject’s topic list. Search covers chapter names, codes, topics,
  bank subtopics and lesson names. The URL stores the filter and order.
- **Mock** builds a paper across the selected exam topics at the subject’s pace, with extra time
  applied. Results keep `shape: 'mock:<exam id>'`. Open the full mock via `#/test?exam=<id>&tab=mock`.
- Maths keeps the December assessment shapes under a closed panel in Drills. See `docs/dec-assessment-2026.md`.

`#/test?subject=maths&find=Parametric%20integration` opens a focused drill. Its 10, 20 and 40 mark
buttons filter 1.3.2 by the bank label “Area under parametric curves”. The shortcut appears alongside
1.8.2 under Integration. It shares 1.3.2’s grade and deck and has its own filtered drill history.
The exam topic list, grade calculation, question IDs and weighting stay unchanged.

`lessons.js` holds the public Bicen Maths and EconplusDal references. For a new link, verify
the destination and use a unique lesson title for search. Run `node tools/checks/lessons.cjs`.
Leave 1.8.3 unlinked until a matching Bicen lesson is verified. Computer Science has no video links.

## Mocks in the app (mocks.js)

`A.MOCKS` lists the mocks. `A.upgradeMocks` adds each once as a school test exam (so it is also a Grand
Prix on the Pit wall and gets sprints) with these extra fields: `ctg` key, `marks`, `paper`, `note`, `leftOff`, optional
`parts` (rows on the Mock tab), `target`, and `placeholder` (the date it was set at; the Test area said "placeholder"
only while the date still equals it, so changing the date in Telos clears it).

| Key | Exam | Date | Marks | Topics |
|---|---|---|---|---|
| `econ-feb` | Economics mock | Tue 9 Feb 2027 (all mocks are 8 to 12 Feb; the school now says Econ is likely Thu 11 Feb, provisional) | 80, 2 h, target A*, no multiple choice (`noMcq`) | From the school's corrected guidance (Brain note "Economics mock · February 2027 · corrected school guidance"): spec 3.1.3 with elasticity, 3.1.6, 3.1.8, 3.2.2 to 3.2.6. In order: The labour market; Market failure; Government intervention; Fiscal policy; The international economy; Macro objectives and policy; Economic growth; Price determination; Elasticity; Financial markets and monetary policy; Supply-side policies; AD and AS. Market structures and perfect competition and monopoly (3.1.5) are out |
| `maths-mid` | Maths mock | Wed 10 Feb 2027 (a day picked in the week) | 100, 2 h | Pure only, everything the school has taught by the mock (Leith and the school's schemes of work, 25 Dec 2026): 57 topics. Not on it, as they are taught after: 1.7.5, 1.8.6, 1.9.0, 1.9.1, 1.9.2, 1.9.4 |
| `cs-mock` | Computer Science mock | Thu 11 Feb 2027 (a day picked in the week) | 100, 2 h 45 | Eduqas Component 2, matched from the spec: Computer architecture, Networks, Data representation, Databases and SQL, Operating systems, Hash tables, Cyber security (see below) |

### Economics: order and no multiple choice

The topics are ordered by how often each is set on real AQA Papers 1 and 2 (docs/econ-replication.md section 5): topics on
every paper first. The order is stored on the exam (`order`, from `ordered: true` in mocks.js). `noMcq` keeps multiple choice
out of "Sit the whole mock" (papers.js `A.paperPool` filter); topic drills still take it, for the finals' Paper 3.
`pairs` makes "Sit the whole mock" one 40-mark Section A context and one 40-mark Section B essay pair from the mock bank
(packs-econ-mock.js, econ-bank/README.md) and the Econ topic bank (packs-econ.js; four parts is a context, two parts an essay), one micro and one macro, least recently sat first (test.js `pairPlan`). If the bank
cannot make a pair it falls back to the normal mixed paper. Fixed on
23 Dec 2026 (flag `ctg9`): the entry had kept its first list (market structures in, elasticity and the labour market out),
because it was not marked `fix`.

### Computer Science: Component 2

From the Eduqas A level spec (A level Computer Science from 2015): Component 2 is "Computer Architecture, Data, Communication and
Applications", written, 2 h 45, 100 marks, 40%. Its sections map to app topics like this:

| Spec section | App topic | Confidence |
|---|---|---|
| Hardware and communication (architecture, fetch-execute, memory, I/O, protocols) | Computer architecture, Networks | high |
| Data transmission | Networks | high |
| Data representation and data types | Data representation | high |
| Databases and distributed systems | Databases and SQL | medium (SQL itself is not named in what was checked) |
| The operating system (incl. batch and real-time) | Operating systems | high |
| Data security and integrity processes | Cyber security | high |
| Organisation and structure of data (files, indexes, hashing) | Hash tables (hashing only) | medium: file organisation and indexing have no app topic |
| Types of software systems (open source, bespoke, safety-critical, expert systems) | none | no app topic; "Software development" is left off as it reads like Component 1 software engineering |

Component 1 (so not here): data structures, logical operations (Boolean algebra), algorithms and programs, principles of
programming, systems analysis, system design, software engineering, program construction, and economic, moral, legal and ethical issues.

### Maths order and priority

`IMPORTANCE` in mocks.js is the Brain note "Edexcel pure: topic importance ranking and S priorities" (marks per paper and
papers of 12 across 12 pure papers, 2018 to 2026). The exam's `order` is Leith's (25 Dec 2026):
the main pure topics (`MAIN`, about 3 marks a paper or more), then the topics on the June 2026 Paper 1 (`docs/papers/2026-p1.md`), then the rest, each in
that importance order. `bands` keeps which group a topic is in, and Revise follows it. The priority tier (`priorityIds`) is the first two groups. The mock
gives the priority tier 60% of its marks. `stats` holds the quiet marks-per-paper line shown under each topic. Where the note
only gives a band, the band is shown.

The Economics list follows the Brain note "February mid-year mock" (AQA 4.1.3, 4.1.5, 4.1.8, 4.2.2 to 4.2.6); the app's
Economics topics do not carry spec numbers, so the mapping to app topics is a judgement (4.1.5 is two topics, 4.1.8 two,
4.2.3 three).

## Adding or changing one

- Easiest: set the real date in Telos, and change the topics on the Countdown page. No code.
- New built-in entry: add it to `A.MOCKS`, change `FLAG` in mocks.js (now `ctg11`), bump sw.js. An existing exam of the same `ctg` gets its words refreshed; entries with `fix: true` also get their topics and order (a date you changed is kept).

## Ratings reset (2026-12-11)

Leith asked for every topic rating to be reset because they did not trust the ratings or the promotion system. A one-time
upgrade in store.js (`resetRatings1`, flag `ratingsReset1`) moves `state.ratings` (topic ratings, uncertainty, topic grades,
promotion history) to `state.ratingsBackup = { at, ratings }` and starts every topic unrated. Not touched: cards (a topic's
deck can still give it a grade), questions, papers, qualifying results, championship points. To restore, copy
`ratingsBackup.ratings` back to `ratings`.

### Economics practice by kind of question (23 Dec 2026)

Leith: "change it so its mcq 9 15 25". For Economics the topic buttons (Mocks book and the topic wheel) are kinds of
question, not paper lengths: **MCQ** gives a set of about 10 multiple choice questions, **9**, **15** and **25** each give
exactly one question of that size (`V.marksFor`, `V.drill` in v4, `kind` in `A.paperPool`). A kind with nothing in the bank
for that topic is shown but cannot be pressed. Before this a 15 could open a 40-mark context, because a short paper took the
shortest question left.

The 9, 15 and 25-mark parts of longer Economics questions (40-mark contexts and essay pairs) are also questions in their own
right, with the same extracts: store.js `partQuestions` builds them on every load (pack `econ-parts`, id
`pk_part_<question>_<part>`, `partOf`). Only a kind drill uses them. Qualifying, mixed papers, mocks and sub-topic stats never
see them, and only their progress is saved. A part takes its whole question's rating, except that a 9-marker is capped at A (1880). The difficulty buttons pick by rating:
MCQs run from B to A*, and every Economics topic has at least two standalone 9, 15 and 25-mark questions at B and at A* besides the
ones at A (docs/econ-bank.md). There are no C or S written questions, so those give the nearest the bank has. An S drill of one kind is a single question.
