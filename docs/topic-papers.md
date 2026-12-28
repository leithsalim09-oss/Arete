# Topic papers

The Papers page (`#/papers`, code in `papers.js`) builds an exam-style paper from the question bank, on one topic,
several topics, or whole chapters, at a chosen grade, and marks it the same way Qualifying does. There is no separate question store: anything added to the bank (pasted JSON,
the Claude connector's `add_questions`, or by hand) can appear in a paper.

## Which questions are used

- Written exam questions only: type `exam` (with `scheme` or `parts`) and `self`. Multiple choice, number and short
  answers stay in Qualifying, and so do `trace` questions, because they need typed answers.
- Only Exam style questions (`style: "exam"`, see `docs/question-styles.md`). Skill drills stay in Qualifying.
- Picked by the tags already on each question: `subjectId`, `topicId`, `subtopic` (optional filter) and `source`
  (optional filter, only shown when some questions on the topic have one).
- Questions that are resting after Qualifying (got right recently, or missed and still waiting) go last, and so does
  anything that was in a paper in the last 30 days (`paperAt`), the most recent last. `paperAt` is set when a paper is
  started (and again when it is marked), so a paper that is started and thrown away still counts as seen.
  Sub-topics take turns so the paper covers the whole topic.
- A question sat in a paper in the last 14 days (`RECENT_DAYS`) is a last resort: every question not sat recently
  goes in first, even one a bit under the grade. When the grade window is thin (for example 1.8.4 at B has only one or
  two questions rated near B), the rest of the paper comes from the nearest fresh questions, taken in 100-point bands
  of distance with a shuffled order inside each band, so drills rotate through the bank instead of repeating.
  If the fresh questions left are all too long for the last few marks, one already in is swapped for a longer fresh one
  of about the same difficulty (`swapUp`), and a paper within 3 marks of its length is left alone. A question just sat
  only comes back when the paper would otherwise be shorter than that.
- Question families: built-in pack questions carry `tpl`, the template they were made from (`tools/bankgen`). Two of
  one template are the same question with other numbers, so `A.paperFamily` groups them (pack + tpl; any other
  question is its own family). A paper takes one question per family first, at most 2 per family in all
  (`FAM_MAX`), and a family that was in a recent paper waits like the question itself. If the families run out
  the paper is shorter than asked, and the page says so and how many kinds of question the pick has.
- The paper is filled up to the chosen length (25, 50, 75, 100 or a custom 5 to 200 marks), going over by at most 2 marks.
- The finished paper runs from the lowest rated question to the highest, like a real paper.

## Picking topics

Topics are listed by chapter (the topic `group` in data.js). Tap topics to add or take them out, or tap "Whole chapter".
The number on each topic is its paper marks in the bank. With several topics, topics take turns (and sub-topics take
turns inside each topic), so the paper mixes them like a real paper, then it is sorted easiest to hardest. Sub-topic
and source filters only show when one topic is picked. The last pick (subject, topics, grade, length) is kept in
`localStorage` under `arete.paperPick`.

## Grade (the paper's rank)

Grades: Any, My level, B, A, A* and S (C and D went on 26 Dec 2026). Each letter is a rating R on the `A.GRADES` scale (B 1550,
 A 1700, A* 1900) and the paper is built as a ladder from question ratings (`A.qRating`):

| Part of the paper | Share of marks | Question ratings |
| --- | --- | --- |
| Openers | 20% | R - 125 up to R |
| Core | 55% | R up to R + 90 |
| Differentiators | 25% | R + 90 up to where the next grade starts (1700, 1900, 2250) |

**No paper asks a question above its grade** (Leith, 27 Dec 2026, after an A question on a topic he was not yet a B in). Before that
the core started at R - 40 and the last quarter ran to R + 175, so a quarter of a B paper was meant to come from the edge of A, and a thin
topic was filled with whatever was nearest, often A. Now easier questions fill a gap, and if there are none the paper is shorter.

**"Next up" gives every topic its own grade**: the one it is climbing to. With several topics in a paper, one working towards B
gets B questions while one at B gets A questions. The paper's rank is the average of those grades by marks (`A.nextRank`). It is
the usual setting everywhere: Race sim (its own offers and "Build your own race"), Papers and results, the whole mock, the
Economics practice buttons on a topic, today's paper and sprints. A letter picked by hand sets the whole paper at that letter. The Economics
mock is the exception: its 40-mark contexts are whole real-style ones and none is a B. Qualifying is not a paper: it still asks one question each at B, A and A\*.

Check: `node tools/checks/paper-grades.cjs`.

S is the "topic completed" paper (Leith, 8 Dec 2026): top-end real exam questions on every sub-topic, never harder than
the exam. Since 17 Dec the bank has no S questions (A\* is the top question rank), so since 22 Dec an S paper is built
from A\* questions (`sFill` in `A.paperPlan`):

- Only questions rated 1900 to 2249: A\* and up, with beyond-spec stretch (2250+) left out.
- Every sub-topic of every topic in the pick gets one question first: the named list for the topic (`A.SUBTOPICS`)
  plus any other sub-topic its questions name. A one sub-topic pick covers just that one.
- Inside a sub-topic the hardest go first: the top 50-point rating band, rotating inside it, questions sat in the last
  14 days last.
- A sub-topic with no A\* question gives its hardest question instead, once, and the page names it. A sub-topic with no
  exam questions at all is named too.
- The paper keeps to the length asked. If there are more sub-topics than fit (some Economics topics have twenty), the ones
  sat longest ago go first, the page says how many are in, and the rest lead the next S paper. A sub-topic
  with nothing fresh waits, and other sub-topics' unsat A\* questions fill the space (27 Dec 2026).
- Then the sub-topics take turns adding A\* questions up to the length asked. It never pads with easier questions: if the
  bank is short of A\* marks the paper is shorter and the page says so.
- Topics capped at A (`A.topicCap`) have no S. In a mixed pick only the uncapped topics must be covered.
- Pass mark 85%. A pass fills the topics' bars but does not give S: that takes a claim lap (topic-grades.md).

Check: `node tools/checks/papers-s.cjs`.

"My level" sets each topic at the grade its current rating reads as. "Any" ignores ratings (the old behaviour) and
the paper's rank is the grade of its average question.

If the bank is short at a grade, the nearest easier questions fill the rest, and the page says how many marks are
really at that grade and how many are easier. The page also says how many kinds of question (families, not
number swaps) the bank has at that grade on the pick.

How well papers at different grades differ depends on the bank having different kinds of question at each grade. A
paper can only be as varied as the bank: in December 2026 most Maths topics had 3 or 4 Exam style templates, so
papers at neighbouring grades on one topic still overlap. More templates per grade fixes that (see
`tools/bankgen/ratings.py` for how a template's rating is set).

## Pass and the grade you earn

A paper fills the bars of its topics. It never gives or takes a grade: that is what claim and defend laps are for, see
docs/topic-grades.md. "Next up" is the grade each topic is climbing to.

A paper at B to A* is passed at 75% of the marks, S at 85%. A mixed paper is passed or not on the whole paper. The
grade earned is the paper's rank at the pass mark, one grade lower for each 15% below it (so 62% on an A paper is a
B). Below B it shows no letter, only the score. The result page and every row in "Your papers" show the paper's rank, the grade earned and
Passed or Not passed. Saved papers carry `topicIds`, `grade`, `rank`, `earned`, `passed`, `onGrade` and `matchIds`.

The 40-mark Economics paper Race sim offers is one whole data context when there is a fresh one at the grade. No context is
rated B, so at B (or when they have all been sat) it is a mixed paper instead, without multiple choice if the next exam has none (`V.drill`).

The paper you start is the one the page was showing (`A.paperShow`), so the marks and the topic split match.

## When a topic has too few questions

The page says how many written questions and marks the pick has. If that is less than the chosen length, the paper is
every question there is (so a topic with 3 questions worth 14 marks gives a 14 mark paper), and the page offers a
prompt for 10 more exam questions on that topic and sub-topic. With no written questions at all, the start button is
off and only the prompt is offered.

## Timing

Time allowed is the paper's marks at the real exam's pace, plus the extra time set in Settings:

| Subject | Pace | From |
| --- | --- | --- |
| Maths | 1.2 min a mark | Edexcel, 100 marks in 2 hours |
| Economics | 1.5 min a mark | AQA, 80 marks in 2 hours |
| Comp Sci | 1.65 min a mark | Eduqas, 100 marks in 2 hours 45 |

The clock counts down and keeps going past zero (shown in red as time over). A paper in progress is saved in
`localStorage` under `arete.paper`, so a reload or closing the tab does not lose it.

**DNF.** (Leith's name for throwing a paper away.) A paper that is not handed in can be thrown away from the bar at the top while you sit it or mark it
(on a phone, the end of the paper), and on its card on the Race sim page (`A.acts.v4drop`, `v4/race.js`). It asks first. The paper and its writing go for good,
and nothing is marked or rated. Its questions still rest for 14 days, so the next paper is a different one. Mocks go back to Mocks. A sprint stays booked while it is open.
Papers you have already marked cannot be thrown away, because their marks have moved your ratings. The check is
`node tools/checks/throw-away.cjs`.

## Marking and scoring

After "Finished" the mark scheme is shown question by question, with the same tick rows as Qualifying (`A.qSchemeRows`,
`A.earned`). On submit:

- Each question counts as a game against its rating (`A.play` on its own topic), so every topic in the paper has its
  rating moved by its own questions. One match per topic is saved.
- `A.markQuestion` updates each question's rating, last seen time and missed flag, so dropped questions rest and then
  come back in Qualifying. `A.lapDone` counts the paper as a lap on that topic.
- A match with `source: "paper"` is added to `matches`, and the paper is saved in `papers`.

## Writing questions that suit papers

A real paper's questions are mostly multi-part and worth 4 to 10 marks. For Maths, follow `docs/exam-style.md` (how real Edexcel questions are worded and built, from five real papers) and send `exam` questions with
`parts`, an Edexcel style scheme (M1, A1, B1, dM1, ft) and a broad `subtopic` from `docs/question-format.md`. Put where a
question is modelled on, such as `"source":"2022 P1 Q4"`, in `source` (40 characters at most) so papers can be filtered
by it.

## Checking that the bank can keep up

`node tools/checks/paper-supply.cjs [marks] [subject]` asks the real picker for 8 papers in a row on every topic at every
grade and lists the topics that cannot give 3 clean ones (full length, nothing seen before, at least 65% of the marks at the
grade). It fails if a paper runs long or repeats itself. Run it after changing `papers.js` or filling a bank.
