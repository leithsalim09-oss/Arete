# Qualifying: which questions a lap serves

Normal laps and Ranked weekends pick from the question bank for the chosen topic, sub-topic and format. Each question is either ready or resting.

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

  A lap means a finished Normal lap or Ranked weekend on that topic. Once the rest is over, the question is pushed near the front of the next lap, even if the normal "Repeat after" time has not passed, so it does come back. Getting it right resets the count, and from then on it rests like any right answer.

## When the bank is thin

If there are not enough ready questions to fill the lap, resting ones fill the gaps: right answers first, longest rested first, and wrong answers that are still resting last. So a wrong answer only comes back early when there is nothing else to serve.

## Retry missed

The **Retry missed** option on the Qualifying page serves only questions you got wrong. It is your choice, so resting ones are allowed, but ready ones still come first.

## Saved fields

On each question: `lastSeen` (time answered), `lastScore`, `miss` (true when under 70%), `missN` (misses in a row) and `lap` (the topic's lap count when it was last answered). The lap count per topic is `state.lapN`. Questions saved before these fields existed rest by days only. The rules live in `bank.js` (`A.missDue`, `A.MISS_LAPS`, `A.MISS_DAYS`) and `quali2.js` (`fresh`, `notReady`).
