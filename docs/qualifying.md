# Qualifying: which questions a lap serves

Which topic to do and when (the scheduler function, not wired to any screen yet): `docs/qualifying-scheduler.md`.

Qualifying is Ranked weekends only. Normal laps (and their Retry missed and Quali cards options) were removed in
December 2026, because Topic papers are the exam-like practice and Ranked is the race. Old Normal laps stay saved in
`state.qualis` and their result pages still open, but no new ones start. Card sprints are on the Cards page.

## Any subject, as many as suits the day, one question in each Q

Leith's rules, 25 December 2026:

- **Every subject has Qualifying.** The page before Q1 has a row for each subject with the best topic to do in it (`V.qualiPicks` in `v4/today.js`, which asks the scheduler for one subject at a time and always finds one, even on a day with a paper or a test in that subject). A topic's page in Topics starts one on that topic.
- **Areté decides how many a day** (`V.qualiDay` in `v4/today.js`): the ones done plus the ones the scheduler still wants, 3 on a school day and 5 on a weekend day or in the holidays when he is on course, up to 5 and 7 when he is behind A* (`pace` in `qscheduler.js`), fewer after two rough ones or the day before an exam. It thinks again after each one. Nothing stops an extra one. The day starts at 4am, like the cards, and one where no lap was finished does not count.
- **Always one question in Q1, one in Q2 and one in Q3**, about B, A and A* level. A second lap in Q1 or Q3 is one fresh question. There is no longer a longer Standard size.
- **Economics uses its 6 and 9-mark questions** (`A.qualiFits` in `quali2.js`), so a lap stays about as long as in the other subjects. Its 15 and 25-markers and 40-mark contexts are for papers. A part marked by level has a box to type the mark in, as papers do.
- **The first quali of the day counts for the day's grade.** The others move topic ratings and can score championship points, where the best one of the round counts, as before.

A Ranked weekend picks from the question bank for the chosen topic, sub-topic and format (Exam questions or Multiple
choice). Each question is either ready or resting.

Questions in a Ranked lap, and on the stewards' marking screen, are drawn exactly like a Topic paper question:
a question number, the stem, parts (a), (b) with their marks in brackets on the right, and "(Total for Question n is
m marks)". Both use one function, `A.paperQ` in papers.js (Ranked reaches it through `A.qBody` in quali2.js), so a
layout change to papers changes Ranked too.

Which style of question a lap serves, Skill or Exam style, depends on the topic rating. See `docs/question-styles.md`.

## Ready or resting

- **Never answered:** ready.
- **Got it right last time:** rests for the subject's "Repeat after" setting (Settings, Qualifying). The default is 2 weeks, and 1 day for Economics.
- **Got it wrong last time** (under 70% of the marks): rests for a number of laps on that topic **and** a number of days, whichever ends later. Miss it again and the rest grows:

| Misses in a row | Laps on that topic it skips | And at least |
| --- | --- | --- |
| 1 | 2 | 1 day |
| 2 | 3 | 3 days |
| 3 or more | 4 | 7 days |

  A lap means a finished Ranked weekend or Topic paper on that topic (old Normal laps counted too). Once the rest is over, the question is pushed near the front of the next lap, even if the normal "Repeat after" time has not passed, so it does come back. Getting it right resets the count, and from then on it rests like any right answer.

## Race sim

Qualifying in the Race sim is the same thing: it is kept and rated here, and any quali done today sets the grid there (`docs/race-sim.md`).

## When the bank is thin

If there are not enough ready questions to fill the lap, resting ones fill the gaps: right answers first, longest rested first, and wrong answers that are still resting last. So a wrong answer only comes back early when there is nothing else to serve.

## Saved fields

On each question: `lastSeen` (time answered), `lastScore`, `miss` (true when under 70%), `missN` (misses in a row) and `lap` (the topic's lap count when it was last answered). The lap count per topic is `state.lapN`. Questions saved before these fields existed rest by days only. The rules live in `bank.js` (`A.missDue`, `A.MISS_LAPS`, `A.MISS_DAYS`) and `quali2.js` (`fresh`, `notReady`, used by `A.rankedPlan`).

## Split view

On a lap, **Split view** (in the top bar beside Leave, and beside Add more lines) puts the question on the left and the writing space on the right, and hides the live race (timing tower, track map, projected position). The clock still runs. The question stays in place while you scroll down the writing. On a one-question session the End sector button moves into the bar under the writing. **Show the race** turns it off. The choice is remembered on the device (`localStorage` key `arete-qsplit`). Code: `v4/quali.js` (`A.acts.v4qsplit`), styles at the end of `v4/v4.css`.

Papers and Mocks (`#/papers/sit`, `v4/race.js`) have the same switch in the timer bar: **Split view** puts each question (with its extracts, tables and figures for an Economics context) on the left and its writing space on the right; the question column stays in view and scrolls on its own while you write. **One column** turns it off. Qualifying, Race sim and Mocks share the one setting (`V.splitOn` / `V.setSplit` in `v4/core.js`). The marking page is unchanged.
