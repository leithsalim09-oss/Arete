# Topic grades

Every topic has one of four grades: **B, A, A\*, S**. There is no C, D or E anywhere in Areté (Leith, 26 December 2026). A topic
under B shows no letter, only how far it is towards B. Real school results keep whatever letter the school gave.

Code: `climb.js` (the rules, `A.climb`), `v4/climb.js` and `v4/climb.css` (the pages, `#/climb?t=<topic id>`), `grades.js`
(what grade a topic holds), `countdown.js` (exam countdown), `elo.js` (rating maths). Check: `node tools/checks/climb.cjs`.
All the numbers below sit together in `C.SET`, `C.pole` and `C.line` at the top of `climb.js`.

It replaced the 10, 20 and 40 mark buttons in the Mocks books. Those gave no way to finish a grade, and saved nothing between sittings.

## Rounds fill a bar

- Each grade has a bar. A **round** is about two questions at the grade being climbed, marked straight away and saved. Stop after any round.
- **The line is 25 points under pole:** 50% of a question's marks for B, A and A\* in Maths and Comp Sci, and 60% for S. In Economics
  (written answers) it is 40, 45, 50 and 60%. Each question is taken by itself. Marks above the line fill the bar, and marks under it drain
  it at half the speed. Exactly on the line, the bar stays where it is.
- 20 marks of perfect answers fill the bar (14 written marks in Economics, fewer in a topic with very few questions, never under 10).
  So a round of 13 marks moves it about 25% for 9/13 and 65% for full marks. No single question counts for more than 12 marks.
- A question seen in the last 14 days fills half as much. It drains the same.
- The line only moves the bar. Whether a round is good is still judged at pole (75% in Maths and Comp Sci), and so is the claim lap.
- **Changed 28 Dec 2026** (Leith: progress was too slow, 9/13 moved it 13%). The line was 15 points under pole and 24 marks filled the bar.
  Bars already part full stayed where they were.
- The result page says what each question did to the bar and about how many more rounds like it would fill it (`C.told`), for example
  "Q1 added 30%, Q2 took off 3%. About 3 more rounds like this." It gives no number after a round that didn't fill anything. Multiple
  choice says how many of your last ten were right instead.
- Questions go to sub-topics not tried yet first, then to the weakest.
- **A round under half marks is a bad one. Two in a row rest the grade for 3 days**, and Areté offers cards, videos and easier rounds.
  A good easier round brings it back a day sooner. Nothing is lost by resting.
- The grade can be claimed once the bar is full, every sub-topic has been tried and there were good rounds on two different days.
- Papers from Race sim and Mocks fill the bars too (`C.paper`). They never give a grade by themselves.

## Drills and easier rounds

- **Drills** on a topic's page (28 December 2026) is up to five short skill questions, of different kinds where it can, each marked straight away.
  It never moves the bar, rests a grade or counts as a good day. The button is hidden when a topic has no drills it can ask. It uses questions with
  `style: skill` (`C.drills`), which are never in a grade's pool.
- Drills are saved apart from a round (`state.climbs[id].drill`), so a round or claim lap left half way is still there. Like every answer, they
  count towards the rating underneath and as practice on the topic.
- An **easier round** takes drills first, none harder than the grade it is for, up to five or 6 marks. If there are too few, the questions of the
  grade below (or the easiest ones) fill it up.

## Economics: pick the question

MCQ, 9, 15 and 25 (`V.kindBtns`) sit under the main button on an Economics topic's page and at the end of its row in the Mocks book, where
"Go for B" was (Leith, 30 December 2026: after a lesson they want to go straight to a 9-marker). Each opens a paper of just that kind on the topic,
ten multiple choice or one question, at the grade being climbed. It fills the bar like any other paper. A round, claim or defence that is waiting
still shows in the row, before the four.

## Claiming the grade: a pole lap

- "Claim your grade" opens a lap of about 22 marks in Q1, Q2 and Q3, on the clock, against a tower with a fixed pole. Pole is 75% of the marks
  for B, A and A\*, and 85% for S. The clock is shown but only the marks decide.
- **Economics:** Q1 is ten multiple choice, Q2 a 9-marker, Q3 a 15 or 25-marker. Pole is 65, 70, 75 and 85%, because an essay with 70% of its
  marks is already an A\* answer. Each part is marked as it finishes.
- Pole gives the grade and opens the next bar. A miss keeps the grade held and leaves the bar at 70 at most, and the lap can be tried again
  another day on new questions.

## Economics multiple choice

Leith: "economics also needs strong mcq performance". Good essays can't cover for weak multiple choice, or the other way round.

| Grade | Right out of the last ten, and in Q1 of the claim lap |
|---|---|
| B | 6 |
| A | 7 |
| A\* | 8 |
| S | 9 |

These four numbers are an estimate by Claude, not AQA's. The national average on Paper 3 multiple choice is 50 to 62%
(`docs/econ-examiner-reports.md`), so B is about the average and A\* is well above it. AQA sets no grade boundary for multiple choice alone.
The Economics bar is the average of two halves, multiple choice and written, and both have to be full.

## Losing a grade

- After 28 days with no work on a topic its grade has to be **defended**: one short lap at the grade held. Until then the topic says "Defend".
- Pole keeps it. A miss gives one more try another day. A second miss drops the topic one grade, with the bar of the lost grade half full.
- The rules live in `C.settle`, `C.lose` and `C.finish`.

## Which grades a topic has

`C.rungs(id)` works the ladder out from the question bank each time it changes, so new questions open new grades by themselves. A grade needs 8
questions (or 5 of two different kinds) and 15 marks. A thin grade joins the one above it. S is the hardest half of the topic's A\* questions, because
no real paper goes higher. Below that, the caps in the next section apply.

## A subject's grade

`C.subject(id)`: the grades of its topics weighted by the marks each carries in the real papers. It shows in the Mocks books and on Topics.

## Old grades

`C.migrate` ran once (`state.grade4`). B, A, A\* and S were kept, with their history. C, D and E became "working towards B" with the
bar already part full, by rating.

## Top grade per topic (17 Dec 2026)

Leith: "if a topic doesn't need A* or S then just remove those levels". `A.topicCap(id)` in `grades.js` gives each
topic's top grade. 42 Maths pure topics whose real Edexcel questions never go above A stop at **A** (`A.TOPIC_CAP`):
indices, surds, quadratics, simultaneous equations, inequalities, polynomials, graphs, functions, transformations,
partial fractions, modelling functions, straight lines, circles, binomial (both), sequences, sigma, arithmetic series,
sequences in modelling, sectors, small angles, trig graphs, reciprocal and inverse trig, identities, exponentials and
logs (except growth and decay), standard derivatives, integration basics, standard integrals, limit of a sum, locating
roots, Newton-Raphson, trapezium rule, numerical methods in context, vectors 1.10.0 to 1.10.3. The other 21 pure
topics keep A* and S (proof, parametric, geometric series, harmonic form, trig equations, proofs and models, growth
and decay, first principles and second derivative, applications, chain/product/quotient, implicit and parametric,
forming DEs, areas, integration by substitution, integration by parts (1.8.7, split from 1.8.4 on 22 Dec 2026), partial fractions in integration, DEs, iteration, vector problem solving).
**Changed 26 Dec 2026** (`docs/mock-bank/grade-fill.md`). Indices, surds, straight lines, exponential functions, logarithms,
limit of a sum, and vectors in two and three dimensions now stop at **B**: no real question mainly on them has gone above
B. Circles (1.3.1) and functions (1.2.6) are no longer capped, because real papers have had A* parts there. Parametric
modelling (1.3.3) stops at A. The live list is `A.TOPIC_CAP` in `grades.js`.
Statistics and Mechanics topics are capped from the real Paper 3s (26 Dec 2026, `docs/paper3-guide.md`): 2.1.0, 2.5.0, 3.6.0, 3.7.0, 3.8.0
and 3.8.2 stop at B; 2.3.1, 2.3.2, 2.4.1, 3.7.3, 3.7.4, 3.8.3, 3.8.5 and 3.9.0 go all the way; the rest stop at A. Economics is not capped. In Comp Sci only Boolean logic is, at A (26 Dec 2026, `docs/cs-bank.md`). Evidence: `docs/difficulty-calibration.md` section 4.

**26 Dec 2026 (grade fill, `docs/mock-bank/grade-fill.md`).** Three changes, each from the 17 real papers held:

- **Top grade B:** indices, surds, straight lines, exponential functions, logarithms, limit of a sum and vectors 1.10.0. No
  real question mainly on one of these has been above B. Their A marks come inside other topics.
- **Top grade A:** parametric modelling (1.3.3). Its one real question (2024 P2 Q10) is A.
- **Top grade S again:** circles (1.3.1). 2023 P1 Q10(b) and Nov 2021 P1 Q13 are real A* questions on circles.

A question's grade also no longer depends on its small random nudge: the kind sets the grade (`ratings.py`), and a twin
of a question whose main part is A* is rated A* (`docs/pure-guide.md` section 3).

Pack ratings were recalibrated on the same day (`docs/difficulty-calibration.md` sections 2 and 5): 9 templates
lowered (e.g. first principles trig 1950 to 1720, logistic DE 2050 to 1900) and 4 raised (transformations, first
principles polynomial, Newton-Raphson).

- A capped topic's grade, its first grade and a paper pass never go above the cap; a saved grade above it reads as the
  cap. At the cap there is no next grade: the topic is completed.
- Readiness for an exam uses the lower of the
  target and the cap, so an A* target counts A as full marks on a capped topic.

## The rating underneath

The Glicko rating (elo.js) still moves with every question, and flashcards count on top of it (`docs/card-ratings.md`). It no longer gives or
takes a grade. It chooses what to revise and feeds readiness, Qualifying and Drivers. `A.topicLevel` turns a topic into a number from 0 to 5 for those sums
(3 is B, 4 is A, 5 is A\*). Question difficulty still uses the wider scale in `A.GRADE_FLOOR`: B 1550, A 1700, A\* 1900, S 2050.

### Weighting by difficulty and marks

Each question is a game against its own rating, so a hard question right moves the rating far more than an easy one,
and dropping marks on an easy question costs more than on a hard one. Each question also counts by its marks:
`A.markW(marks) = sqrt(marks / 4)`, from 0.6 (1 mark) to 1.8 (13+ marks). Papers and exam-format Ranked laps use it.
`A.glicko` returns each question's share of the move (`parts`), and the paper result shows it next to every question.

## Where it shows

- **Topics:** grade ring, progress bar, slip or rust note. Tap a topic for its sub-topic bars (the last score on every
  question done in each sub-topic, by marks, and how many of its questions you have tried), a one-line next step,
  and a button for the next paper ("Defend" too when it has slipped).
- **Home:** the next exam or test with topics (within 60 days) with a readiness ring and its least ready topics, and
  the weakest 3 topics per subject (lowest grade, then lowest rating, only topics with paper questions), each with
  "Fix these", which opens Papers on those topics at "Next up".
- **Papers:** a "Next up" grade (each topic at the grade it is climbing to, B for a topic with no grade) is the default,
  and "This paper" shows your grade on each topic.
- **Ranked result:** the topic grade after the weekend.

## Where it shows

- **Mocks:** each topic in a book has its grade, its bar and one button that says what to do next.
- **Topics:** the tile's colour is the grade; a topic's page has the ladder, the bar and what is still needed.
- **Papers:** "Next up" asks each topic at the grade it is climbing to, never above it (topic-papers.md).

## Exam countdown (`#/countdown?id=`)

An exam or test in Telos can have `topicIds` and a `target` grade (default: the subject's target). The countdown shows
only those topics, least ready first, with an overall readiness ring, "Fix the weakest 3" and "Mock on every topic".
Readiness of a topic: the chance of a question in the middle of the target grade, against the 75% a pass needs,
capped at 100%, times `0.7 + 0.3 x confidence`. A topic with no grade is 0%.

An exam with `test: true` (a school test) has a countdown but is not used as the exam day for projections and pace.
Adding an exam in Telos opens its countdown so its topics can be picked.
