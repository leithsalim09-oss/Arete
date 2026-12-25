# What to revise today

Leith, 25 Dec 2026: "today should be purely going over topics i have already revised", and "arete should tell me which topic i need to revise each day per subject, separate from the today ... based on upcoming tests or mocks also grades and ratings". Several topics in a day are fine when they are small or time is short.

- **Cards in Today** only come from topics that are revised. Every topic starts off, in every subject, except Graphs of functions (modulus). See `docs/play-cards.md`.
- **Revise** (a tile on Home and `#/revise`) lists the topics to revise today. When one is ticked as finished, its cards join Today.

The planner and the day's list are in `revise.js`, the tile and page in `v4/revise.js`. Check with `node tools/checks/revise.cjs`.

## Which topics

- Only topics that are not revised yet and are on a coming exam or test. The soonest exam comes first. A final with no topics picked means the whole subject.
- **Mock topics only** (Leith chose this, 25 Dec 2026): while a subject has a mock or test with topics in the next 60 days, topics that are on none of them stay off the list until it is over. When all of its topics are revised, the list goes back over them: the ones that are due (see below), or the weakest, not sooner than 3 days after the last time.
- A school test with no topics picked cannot be planned for, so the page asks for them.
- Inside an exam: a started topic first, then the exam's bands if it has them (the Maths mock: the main pure topics, then the 2026 Paper 1, then the rest, which is the order Leith asked for), then the most marks to gain, which is what the topic is worth times how far its grade is from the top. Worth is marks per paper for Maths, how often a topic is set for Economics, and the Component 2 weights agreed with ChatGPT for Comp Sci.

## Bigger topics come back

Leith, 25 Dec 2026: "arete should know that some topics are bigger than others and may need to come back up in future days".

- How often depends on the topic's rough size: from 40 minutes it comes back once after it is revised, from 50 twice, from 110 three times. Smaller topics stay done.
- The first time is 4 days after it was revised, then 9 days after that, then 14. Each is a short look, 20 to 40 minutes.
- They come on top of the new topics and never push one past its date: one on a school day and two on a weekend or holiday day, across the three subjects, and one more when some have waited 5 days. A subject whose mock topics are all revised gets one of its own each day. One that does not fit waits for the next day.
- It is skipped when your questions on the topic already put it at 80% ready. After its looks, or if it is small, a topic you have done questions on still comes back until they say 80%: every 14 days, or every 7 if they put it under 50%.
- The sizes, gaps and limits are `BIG`, `BACK_AFTER`, `BACK_READY` and `backs` in `revise.js`.

## How much in a day

- Each topic has a rough size in minutes. Maths: 15, plus 8 for each mark it is worth in a paper, plus 2 a card. Economics: 40 plus 3 a card. Comp Sci: 15 plus 2.5 for each card not met yet. A topic you are already good at is up to 60% smaller. These are estimates, in `input` in `revise.js`.
- The minutes left are spread over the days left, so that every topic is done 28 days before the mock in Comp Sci (cards need a month of reviews), 14 in Economics and 10 in Maths, and 4 before a school test. A weekend or holiday day holds twice a school day. If you fall behind, see below.
- Small topics share a day. A big one is cut into parts of 30 minutes or more. Every subject with topics left has at least one a day. On the day of a subject's test there is nothing new.

## Falling behind

Leith, 25 Dec 2026: "if im behind the system needs to be rigourous 3 a stars isnt a want or need its a must".

- The first time an exam within 60 days is planned for, its plan is kept (`state.revise.plan`): how much there was to revise, spread evenly to the date it should be done. Behind means more left than that plan would have this morning, by over a school day's work. Missed days are never dropped or quietly spread out again. The plan starts again only if the exam's date or topics change.
- A subject that is behind does its normal pace and a share of what was missed, so it is back on plan after about a week's work. The page and the Home tile say so.
- A day stays one you can finish: about 2 hours on a school day and 4 on a full one, across the three subjects, which leaves room for cards and Qualifying. That rises to 3 and 6 hours only when the topics would not fit before the exams otherwise. Topics are not cut into tiny pieces, so a day can run a little over. If even that is not enough, the page says so, the soonest exam gets its share first, and the topics worth most come first.
- `A.revise.behind()` gives the subjects that are behind, for other pages: `[{ sid, m (minutes), days (school days' worth), e (the exam) }]`. The numbers are `CATCH`, `DAY` and `SOON` in `revise.js`.

## Using it

- The list is made once a day (from 4am) and stays put, unless an exam's date or topics change.
- Tick a topic when it is done. If it was only a part, the rest comes first next time. "All of it is done" finishes it early. Ticking again takes it back.
- Comp Sci is learnt from its cards, so its button deals today's share: the ones due again in that topic, then new ones. When every card in the topic has been met it counts as revised without a tick.
- "Not today" swaps a topic for the next one. "Add one to today" adds the next one.

## Saved data

`state.revise = { day, sig, picks: [{ id, sid, m, all, rest, why, exam, again }], ticked: { topicId: 'on' | 'part' }, worked: { topicId: minutes }, off: { topicId: day }, over: [topicId], back: { topicId: times it has come back }, plan: { examId: { k, from, days, left } } }`. A pick that is a topic coming back has `again: 1` and `was`, when it was last revised. Whether a topic is revised is `state.cardTopics[topicId]`, the same switch as "I've revised this" on the Cards pages.
