# Topic grades

Every topic is rated by grade, on the same ladder as Papers: **E, D, C, B, A, A\*, S**. Code: `grades.js` (rules),
`countdown.js` (exam countdown and the Home panels), `elo.js` (rating maths). Built December 2026.

## How a topic gets and changes its grade

- **First grade.** A topic with no grade gets one from its first paper (the grade earned on it, or the paper's rank if
  passed) or from its first lap (the grade its rating reads as). There is no placement test.
- **Up.** Passing a paper at a grade above the topic's grade makes the topic that grade. A mixed paper is passed or not
  overall, so a pass lifts every topic in it. S is the "topic completed" tier and needs A\* first: passing an S paper
  from below A\* clears A\*. An S paper is built from the topic's A\* questions and covers every sub-topic (no S
  questions exist, see topic-papers.md).
- **Defended.** Passing at or below your grade keeps it and resets the fail count.
- **Down.** Two papers not passed in a row at or below your grade drop the topic one grade. A failed attempt at a
  higher grade costs nothing.
- **Decay.** A topic with no work for 4 weeks slips one grade, then one more every 3 weeks (`A.DECAY_START`,
  `A.DECAY_STEP`). The slip is shown straight away and written to the save at the next lap or paper on that topic.
- **Ranked weekends and other laps** move the rating, not the grade (except for a topic's first grade).

`A.paperGrade` returns what happened (first, up, held, warn, down, try). Saved papers keep it in `gradeMoves`, and
the paper result shows it.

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
Statistics, Mechanics, Comp Sci and Economics are not capped. Evidence: `docs/difficulty-calibration.md` section 4.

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
  cap. At the cap there is no next grade: the topic is completed ("A is the top grade for this topic").
- "Next up" papers on a topic at its cap are at the cap (defend it). Readiness for an exam uses the lower of the
  target and the cap, so an A* target counts A as full marks on a capped topic.

## The rating inside a grade

The Glicko rating (elo.js) still moves with every question, and flashcards count on top of it (`docs/card-ratings.md`). Grade floors: E 1100, D 1250, C 1400, B 1550, A 1700,
A\* 1900, S 2050 (`A.GRADE_FLOOR`, the same numbers as the paper grades in papers.js).

- **Progress bar:** where the rating sits between the grade's floor and the next one. "Ready for A" once within 40.
- **Confidence ring:** around the grade badge, `1 - (RD - 40) / (350 - 40)`. A new or long-idle topic has an empty ring.
- **Falling under:** if the rating is 60 or more below the grade's floor, the topic says to defend the grade.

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
- **Papers:** a "Next up" grade (one above the lowest grade in the pick, C for a topic with no grade) is the default,
  and "This paper" shows your grade on each topic.
- **Ranked result:** the topic grade after the weekend.

## Exam countdown (`#/countdown?id=`)

An exam or test in Telos can have `topicIds` and a `target` grade (default: the subject's target). The countdown shows
only those topics, least ready first, with an overall readiness ring, "Fix the weakest 3" and "Mock on every topic".
Readiness of a topic: the chance of a question in the middle of the target grade, against the 75% a pass needs,
capped at 100%, times `0.7 + 0.3 x confidence`. A topic with no grade is 0%.

An exam with `test: true` (a school test) has a countdown but is not used as the exam day for projections and pace.
Adding an exam in Telos opens its countdown so its topics can be picked.
