# Skill or Exam style

Every question in the bank has a `style`:

- **`skill`**: a drill on one method, like a class test. Short (1 to 4 marks, one or two parts), straight to the
  method, no long scene setting. Multiple choice, number and short answers are nearly always Skill.
- **`exam`**: written like a real exam paper question. For Maths that means a real Edexcel 9MA0 paper, as described
  in `docs/exam-style.md`. A question modelled on a real paper also carries `source`, for example `"2022 P1 Q4 style"`.

Send `"style":"skill"` or `"style":"exam"` on every question. The Claude connector's `add_questions` refuses a
question without one. A pasted question without one gets a guess (below). The bank page (Settings, Question bank)
shows each question's style and has a button to switch it.

## Where each style is used

| Where | What it serves |
| --- | --- |
| Qualifying (Ranked weekends only) | Picked by difficulty, but leaning towards the style the topic rating calls for (below). |
| Topic papers | Exam style only. Skill drills never go in a paper. |
| Drills, on a topic's page | Skill only, five at a time. They never move the grade bar (`docs/topic-grades.md`). |
| Easier rounds, while a grade rests | Skill first, then the easier Exam style questions. |
| Easy Pure drills (`docs/mock-bank/drills.md`) | Drills on the topic page and easier rounds only. They stay out of Qualifying as well. |

## The mix

The share that should be Exam style comes from the topic rating (`A.examShare` in `bank.js`):

| Topic rating | Grade | Exam style |
| --- | --- | --- |
| 1250 or less (new topics start at 1200) | D or below | 10% |
| 1400 | C | about 26% |
| 1550 | B | about 42% |
| 1700 | A | about 58% |
| 1900 or more | A* | 80% |

It rises in a straight line between 1250 and 1900. In a Ranked weekend (`A.rankedPlan` in `quali2.js`) a question of
the other style sorts as if it were up to 300 rating points further from the segment's target, so the lean is strong
but difficulty still matters. If the topic has too few of one style, the other fills in. The Qualifying page shows the
topic's rating, its share and how many Skill and Exam style questions the pick has. (Normal laps, removed in December
2026, used to turn the share into an exact count of questions per lap with `A.styleMix`.)
Tune it with `A.EXAM_MIX` in `bank.js`. The connector copies the same numbers (`examShare` in
`supabase/functions/arete-mcp/index.ts`) to show Claude each topic's mix in `arete_overview`.

## Questions saved before styles existed

A one-time upgrade in `store.js` (`tagStyles`, flag `styleTag1`) gave every saved question without a style one from
`A.guessStyle`:

- It has a `source`: Exam style.
- Multiple choice, number, short answer and trace tables: Skill.
- Economics or Computer Science written questions (`exam` or `self`): Exam style, as they follow the board's questions.
- Maths: Exam style only if it is an `exam` question in 2 or more parts, worth 5 marks or more, with no question
  mark at the end of the stem. Everything else is Skill.

A question that later arrives without a style gets the same guess.
