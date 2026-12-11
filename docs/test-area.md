# Test area (`#/test`)

One page for every exam that has topics. It reads `state.exams` through `A.focusExams()` (countdown.js), so any exam
with `topicIds` and a date in the future appears on the strip at the top. Pick an exam, then:

- **Drills**: one card per topic of the exam, least ready first (readiness from grades.js, at the exam's target).
  Each card shows the topic grade ring, questions in the bank, questions near the picked rank, cards due, the last
  drills, and Quick 10 / 20 / 40 mark papers (`shape: 'drill'`). Topics beyond the first six are compact rows.
  Maths also keeps the December assessment shapes under a closed panel (`SHAPES` in test.js, docs/dec-assessment-2026.md).
- **Mock**: one paper over every topic of the exam, `marks` long, timed at the
  subject's pace (papers.js `A.PAPER_PACE`) with extra time applied. Results keep `shape: 'mock:<exam id>'`.

Both are normal papers, so they are marked, rated and graded like any Race sim. Rank picker is shared
(`localStorage arete.testRank`). Deep link: `#/test?exam=<id>&tab=mock`. The tab is called "Mock". Home has a "Mocks" strip at the top, under the season banner, with the days until Mon 8 Feb 2027 (start of mock week) that opens the Test area; the Pit wall is only the race calendar, and the top nav tab "Race Simulator" (`#/papers`) is the normal papers page. The subject strip lists the subjects evenly (subject order), and every topic is a card in importance order.

## Mocks in the app (mocks.js)

`A.MOCKS` lists the mocks. `A.upgradeMocks` adds each once as a school test exam (so it is also a Grand
Prix on the Pit wall and gets sprints) with these extra fields: `ctg` key, `marks`, `paper`, `note`, `leftOff`, optional
`parts` (rows on the Mock tab), `target`, and `placeholder` (the date it was set at; the Test area said "placeholder"
only while the date still equals it, so changing the date in Telos clears it).

| Key | Exam | Date | Marks | Topics |
|---|---|---|---|---|
| `econ-feb` | Economics mock | Tue 9 Feb 2027 (all mocks are 8 to 12 Feb) | 80, 2 h, target A* | Price determination; Perfect competition and monopoly; Market structures; Market failure; Government intervention; AD and AS; Measures of economic performance; Economic growth; Macro objectives and policy; Financial markets and monetary policy; Fiscal policy; Supply-side policies; The international economy |
| `maths-mid` | Maths mock | Wed 10 Feb 2027 (a day picked in the week) | 100, 2 h | Pure Paper 1: every pure topic (1.2 to 1.10) except 1.7.5, 1.8.6 and proof, 58 topics, ordered by importance. One more topic is still to be left out |
| `cs-mock` | Computer Science mock | Thu 11 Feb 2027 (a day picked in the week) | 100, 2 h 45 | Eduqas Component 2, matched from the spec: Computer architecture, Networks, Data representation, Databases and SQL, Operating systems, Hash tables, Cyber security (see below) |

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
papers of 12 across 12 pure papers, 2018 to 2026). The exam's `order` is: the priority tier first, then everything else, each in that
importance order. The priority tier (`priorityIds`) is the topics from another school's mid-year mock (Brain note, Oct 2020 Pure
Paper 1) plus every topic on the June 2026 Paper 1 (Brain note "Edexcel 2026 Paper 1: topics and difficulty"). The mock
gives the priority tier 60% of its marks. `stats` holds the quiet marks-per-paper line shown under each topic. Where the note
only gives a band, the band is shown.

The Economics list follows the Brain note "February mid-year mock" (AQA 4.1.3, 4.1.5, 4.1.8, 4.2.2 to 4.2.6); the app's
Economics topics do not carry spec numbers, so the mapping to app topics is a judgement (4.1.5 is two topics, 4.1.8 two,
4.2.3 three).

## Adding or changing one

- Easiest: set the real date in Telos, and change the topics on the Countdown page. No code.
- New built-in entry: add it to `A.MOCKS`, change `FLAG` in mocks.js (`ctg8`), bump sw.js. An existing exam of the same `ctg` gets its words refreshed; entries with `fix: true` also get their topics and order (a date you changed is kept).

## Ratings reset (2026-12-11)

Leith asked for every topic rating to be reset because they did not trust the ratings or the promotion system. A one-time
upgrade in store.js (`resetRatings1`, flag `ratingsReset1`) moves `state.ratings` (topic ratings, uncertainty, topic grades,
promotion history) to `state.ratingsBackup = { at, ratings }` and starts every topic unrated. Not touched: cards (a topic's
deck can still give it a grade), questions, papers, qualifying results, championship points. To restore, copy
`ratingsBackup.ratings` back to `ratings`.
