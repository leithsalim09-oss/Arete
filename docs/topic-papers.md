# Topic papers

The Papers page (`#/papers`, code in `papers.js`) builds an exam-style paper on one topic from the question bank and
marks it the same way Qualifying does. There is no separate question store: anything added to the bank (pasted JSON,
the Claude connector's `add_questions`, or by hand) can appear in a paper.

## Which questions are used

- Written exam questions only: type `exam` (with `scheme` or `parts`) and `self`. Multiple choice, number and short
  answers stay in Qualifying, and so do `trace` questions, because they need typed answers.
- Only Exam style questions (`style: "exam"`, see `docs/question-styles.md`). Skill drills stay in Qualifying.
- Picked by the tags already on each question: `subjectId`, `topicId`, `subtopic` (optional filter) and `source`
  (optional filter, only shown when some questions on the topic have one).
- Questions that are resting after Qualifying (got right recently, or missed and still waiting) go last, and so does
  anything that was in a paper recently (`paperAt`). Sub-topics take turns so the paper covers the whole topic.
- The paper is filled up to the chosen length (25, 50, 75 or 100 marks), going over by at most 2 marks.
- The finished paper runs from the lowest rated question to the highest, like a real paper.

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

## Marking and scoring

After "Finished" the mark scheme is shown question by question, with the same tick rows as Qualifying (`A.qSchemeRows`,
`A.earned`). On submit:

- Each question counts as a game against its rating (`A.play` on the topic), so the topic rating moves.
- `A.markQuestion` updates each question's rating, last seen time and missed flag, so dropped questions rest and then
  come back in Qualifying. `A.lapDone` counts the paper as a lap on that topic.
- A match with `source: "paper"` is added to `matches`, and the paper is saved in `papers`.

## Writing questions that suit papers

A real paper's questions are mostly multi-part and worth 4 to 10 marks. For Maths, follow `docs/exam-style.md` (how real Edexcel questions are worded and built, from five real papers) and send `exam` questions with
`parts`, an Edexcel style scheme (M1, A1, B1, dM1, ft) and a broad `subtopic` from `docs/question-format.md`. Put where a
question is modelled on, such as `"source":"2022 P1 Q4"`, in `source` (40 characters at most) so papers can be filtered
by it.
