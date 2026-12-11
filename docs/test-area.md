# Test area (`#/test`)

One page for every exam that has topics. It reads `state.exams` through `A.focusExams()` (countdown.js), so any exam
with `topicIds` and a date in the future appears on the strip at the top. Pick an exam, then:

- **Drills**: one card per topic of the exam, least ready first (readiness from grades.js, at the exam's target).
  Each card shows the topic grade ring, questions in the bank, questions near the picked rank, cards due, the last
  drills, and Quick 10 / 20 / 40 mark papers (`shape: 'drill'`). Topics beyond the first six are compact rows.
  Maths also keeps the December assessment shapes under a closed panel (`SHAPES` in test.js, docs/dec-assessment-2026.md).
- **Contingency** (Leith's name for a mock): one paper over every topic of the exam, `marks` long, timed at the
  subject's pace (papers.js `A.PAPER_PACE`) with extra time applied. Results keep `shape: 'mock:<exam id>'`.

Both are normal papers, so they are marked, rated and graded like any Race sim. Rank picker is shared
(`localStorage arete.testRank`). Deep link: `#/test?exam=<id>&tab=mock`.

## Contingencies in the app (contingencies.js)

`A.CONTINGENCIES` lists the mocks. `A.upgradeContingencies` adds each once as a school test exam (so it is also a Grand
Prix on the Pit wall and gets sprints) with these extra fields: `ctg` key, `marks`, `paper`, `note`, `leftOff`, optional
`parts` (rows on the Contingency tab), `target`, and `placeholder` (the date it was set at; the Test area says "placeholder"
only while the date still equals it, so changing the date in Telos clears it).

| Key | Exam | Date | Marks | Topics |
|---|---|---|---|---|
| `econ-feb` | Economics mock | Tue 9 Feb 2027 (all mocks are 8 to 12 Feb) | 80, 2 h, target A* | Price determination; Perfect competition and monopoly; Market structures; Market failure; Government intervention; AD and AS; Measures of economic performance; Economic growth; Macro objectives and policy; Financial markets and monetary policy; Fiscal policy; Supply-side policies; The international economy |
| `maths-mid` | Maths mock | Wed 10 Feb 2027 (placeholder day, mocks are 8 to 12 Feb) | 100, 2 h | Nearly all of Pure Paper 1 (chapters 1.2 to 1.10) without 1.7.5, 1.8.6 and proof; one more topic is still to be left out. `priorityIds` = the Brain note "Other school's mid-year mock topics" (1.4.0 to 1.4.4, 1.4.6, 1.2.6, 1.2.7, 1.2.2, 1.3.1, 1.6.0 to 1.6.6, 1.5.5, 1.5.6, 1.7.3, 1.7.4, 1.2.9, 1.8.5, 1.8.4): shown first, tagged PRIORITY, and given 60% of the contingency's marks |
| `cs-mock` | Computer Science mock | Thu 11 Feb 2027 (placeholder day) | 100, 2 h 45 | Guess for Paper 2: Computer architecture, Operating systems, Data representation, Boolean logic, Networks, Databases and SQL, Cyber security, Legal and ethical issues |

The Economics list follows the Brain note "February mid-year mock" (AQA 4.1.3, 4.1.5, 4.1.8, 4.2.2 to 4.2.6); the app's
Economics topics do not carry spec numbers, so the mapping to app topics is a judgement (4.1.5 is two topics, 4.1.8 two,
4.2.3 three).

## Adding or changing one

- Easiest: set the real date in Telos, and change the topics on the Countdown page. No code.
- New built-in entry: add it to `A.CONTINGENCIES`, change `FLAG` in contingencies.js (`ctg4`), bump sw.js. Entries with `fix: true` update an existing exam of the same `ctg` (a date you changed is kept); others are left alone.
