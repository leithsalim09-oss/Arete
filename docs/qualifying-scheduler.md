# Qualifying scheduler (step one: the function)

Status: the function (`qscheduler.js`, `A.qplan`, also `module.exports` in node) feeds one **advice-only card on Home** (`qtoday.js`, below). No booking and no points yet. The plan and the reasons behind each rule are in `plans/qualifying-scheduler.md`; the replay tool is `tools/qplan/replay.js`. Written December 2026.

Qualifying is a pure test on topics. It adds to topic ratings, scores championship points, and never changes the rest of the day (cards for Econ and CS, papers for Maths).

## What it does

`A.qplan.plan(input)` returns what Qualifying to do next today: up to the day's remaining sessions, each with a subject, topic, length (about 20 minutes: one question in each of Q1, Q2 and Q3), a plain-language reason, and a need score. It is meant to be called again after every session, so the plan adapts. `A.qplan.afterSession(sched, score, now, expected)` returns the topic's new due date after a session, and `A.qplan.judge(score, expected)` says whether a session was good, ok or poor.

## How many sessions

| Day | Sessions | Most, when behind |
| --- | --- | --- |
| School day (Mon to Fri by default) | 3 | 5 |
| Weekend day or school holiday (`HOLIDAYS` in `revise.js`) | 5 | 7 |
| Light day | 1 | 1 |
| Off | 0 | 0 |

**Behind** (`pace`) is measured against A* in every subject, whatever target is set, because Leith said three A*s is a must (25 December 2026). Each topic on a coming test needs up to 3 sessions, less as its readiness for A* rises, spread over the days left. If that comes to more than a normal day, the day grows to fit, up to the most above. Topics with no grade count as furthest away and get up to half of the day, and a subject further from A* ranks higher. Revise has its own meaning of behind: topics not yet covered.

Always one question in each Q is Leith's rule (25 December 2026). The Standard size is gone; `size` is always `quick`, and old sessions keep the size they were saved with.

The caller can pass `dayMode` to override (a holiday counts as `weekend`). Nothing here fills time: Qualifying is an extra on top of cards and papers.

## The need score of a topic (0 to about 1)

A weighted mix of five parts, each 0 to 1 (`CFG.W`):

| Part | Weight | Meaning |
| --- | --- | --- |
| Exam pressure | 0.35 | Not ready for its soonest exam or test, times `1 / (1 + days / 14)`, so it whispers months out and dominates in the last weeks |
| Overdue | 0.25 | Days past its due date, against its gap |
| Weak | 0.20 | Rating below an A* (1900), blended with how recent sessions went against what the rating predicted |
| About to slip | 0.10 | Rises in the last 7 days before the grade has to be defended, 1 if it already does |
| Not sure yet | 0.10 | Low confidence. A topic with no grade is 1 |

Multipliers: a topic not due yet is held back (less so with an exam near), played yesterday halves it, a pinned topic is 1.5 times.

## Due dates (spaced repetition for topics)

After each session (`afterSession`): **good** moves the gap up 4, 7, 14, 28 days; **ok** gives 2 days; **poor** brings it back in 1 day, then 2, 4 and 7 days as it keeps going badly. After 3 poor sessions in a row the plan lists the topic under `lessons` ("worth a lesson with Claude, or a Fix-these paper").

## Judging a session: against the expected score

A Ranked weekend is built from B, A and A* questions, so even a strong student scores about 55%. A flat 75% and 50% line would call half of all sessions poor (the replay showed this). So the caller works out the **expected score** from the topic rating and the questions' ratings. Good is 10 points above expected or 75%. Poor is 15 points below, but never above 50% or below 20%. With no expected score, 60% is used.

## Rules that stop bad advice

- **Never** a topic already done today (a session or a paper), a snoozed topic, or any topic of a subject with a paper booked today or its test today.
- **Thin bank:** a topic needs at least 3 ready (not resting) questions. Topics that wanted a session but had too few questions come back as `wantedButThin`, so it is clear where the bank needs filling.
- **Small bank spacing:** under 9 questions in all, at least 14 days between sessions. Under 20, at least 7.
- **At most 2 sessions a week on one topic**, unless its exam is within 14 days.
- **Measuring unmeasured topics:** a reserved slot (day slot 2, and 4 on a weekend) goes to a topic with no grade, exam topics first, then the highest need, then spec order. Without the reservation graded topics always win and most of the syllabus is never tested. 1 a school day, 2 a weekend day, or as many as fit when nothing graded is left to offer.
- **Cards first:** with `cardsDone: false`, at most one, marked after cards.
- **Two poor sessions in a row:** one easy one on a strong topic (not played in 2 days), then stop.
- **Day before an exam or test:** one light one on a strong topic. Test day: nothing for that subject.
- **Subject balance:** each session given to a subject multiplies its other topics by 0.8. The last slot goes to a subject with nothing for 3 days if it has something worth testing. No three in a row on one subject.
- **Every pick has a reason**, built from its two biggest parts. Exam pressure is only given as a reason within 60 days.

## A weak test tomorrow

`input.focus` (from `A.revise.focus()`): when `whole`, only the test's topics are offered, up to the usual number of sessions, and the "one light session" rule for the day before a test is off. It stays on for a test whose topics are strong. In the week before, `share` weights each subject. See `docs/revise.md`.

## Revised topics first

Since 26 December 2026 each topic carries `tier`: 0 revised before today, 1 revised today, 2 not revised yet. The plan uses up tier 0 before 1 and 1 before 2, so Qualifying is a test of what has been revised, and the first test of a topic ticked in Revise comes soon after it. While a mock or school test is within 60 days only its topics count as on an exam. A booked sprint whose test has no topics picked no longer blocks its subject.

## Input

```
plan({
  now,                      // ms
  dayMode,                  // optional: 'school' | 'weekend' | 'light' | 'off'
  topics: [{ id, subjectId, name, grade, slipped, slipIn, r, conf, last, scores, deltas, sched, sessions7,
             bank, ready, order, examDays, examName, readiness, snoozeUntil, pinned }],
  exams: [{ subjectId, name, date }],
  sessionsToday: [{ topicId, subjectId, score, expected, poor, size, probe }],
  papersToday: [{ subjectId, topicIds }],
  cardsDone,                // false when today's cards target is not done
  subjectLast, subjectsOff
})
```

`grade`, `slipIn`, `conf` and `readiness` come from `grades.js` (`A.topicGrade`, `A.readiness`). `ready` is the number of exam format questions not resting. `deltas` is score minus expected for recent sessions. `sched` is `{ gapIdx, missN, due, gap }` from `afterSession`.

## Replaying it

`node tools/qplan/replay.js --days 21 --seed 1 --md out.md` simulates days from a snapshot of the live data, with a hidden skill per topic, and prints each day's plan and a summary. `node tools/qplan/replay.js --rules` checks the rules above and exits non-zero if any fails. The snapshot in the file is Leith's data as the Claude connector reported it on 2026-12-11; cards and papers are assumed done / none.

## The Home card: Today's Qualifying (advice only)

`qtoday.js` sits between the Home hero and the weakest-topics panel. It builds the scheduler input from the app's data and shows the plan:

- **Reads automatically:** cards due today (`A.fc.counts`; if any are due the plan drops to one and the card says how many more appear after the cards), sprints booked for today and papers sat today (`A.sprint`, `state.papers`), Ranked weekends done today and their history (`state.matches` with `source: 'ranked'`, which gives each topic's due date by replaying `afterSession`, so nothing extra is stored), grades and readiness (`grades.js`), exams that list topics (`A.focusExams`), question counts and resting questions (`A.qPool`, `A.qx.notReady`).
- **Each suggestion:** topic, subject and time, the reason, a **Start** button (`qtStart` in `quali2.js`, the only way to start Qualifying) and **Smart? Yes / No**. The answer is saved in `state.qfeedback` (see `docs/data-format.md`); tapping the same answer again clears it.
- **Also shown:** topics that wanted a session but have too few questions, topics worth a lesson with Claude (3 poor sessions in a row), and the day's notes from the planner.
- Nothing is booked, no points are scored, and the plan is recomputed on every Home render. The list changes as sessions are done.

Mock and test topics are only used once the exam in Telos lists its topics (`topicIds`). Without them exam pressure is zero.

## Not built yet

Booking, points, swap and snooze buttons, day chips (light day, off), promotion runs (3 papers in a row for A, A* and S) and reading the Smart? answers back into the weights. See the plan, sections 9 to 11.

### Session limits and small banks

A topic with no grade gets the same three-question session as any other, and it can be the one session offered before today's cards are done. It waits when the day's slots for ungraded topics are used and graded topics are left, and when the session is an easy one, which is always on a graded topic. Today's results are sorted by time across subjects. New Ranked results store the chosen size and fractional score for scheduling. Old results use the original question count and rounded score. Ratings use the existing calculation.

Ranked reserves a question for each remaining segment when filling an exam by marks. Rested questions are considered first. The tie-break is drawn once per question per segment. Run the scheduler checks with “node tools/checks/study.cjs”.
