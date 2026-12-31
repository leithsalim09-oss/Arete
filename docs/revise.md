# What to revise today

Leith, 25 Dec 2026: "today should be purely going over topics i have already revised", and "arete should tell me which topic i need to revise each day per subject, separate from the today ... based on upcoming tests or mocks also grades and ratings". Several topics in a day are fine when they are small or time is short.

- **Cards in Today** only come from topics that are revised. Every topic starts off, in every subject, except Graphs of functions (modulus). See `docs/play-cards.md`.
- **Revise** (a tile on Home and `#/revise`) lists the topics to revise today. When one is ticked as finished, its cards join Today.

The planner and the day's list are in `revise.js`, the tile and page in `v4/revise.js`. Check with `node tools/checks/revise.cjs`.

## Which topics

- Only topics that are not revised yet and are on a coming exam or test. The soonest exam comes first. A final with no topics picked means the whole subject.
- **Mock topics only** (Leith chose this, 25 Dec 2026): while a subject has a mock or test with topics in the next 60 days, topics that are on none of them stay off the list until it is over. When all of its topics are revised, the list goes back over them: the ones that are due (see below), or the weakest, not sooner than 3 days after the last time (see below).
- A school test with no topics picked cannot be planned for, so the page asks for them.
- Inside an exam: a started topic first, then the exam's bands if it has them (the Maths mock: the main pure topics, then the 2026 Paper 1, then the rest, which is the order Leith asked for), then the most marks to gain, which is what the topic is worth times how far its grade is from the top. Worth is marks per paper for Maths, how often a topic is set for Economics, and the Component 2 weights agreed with ChatGPT for Comp Sci.

## The whole year, without anyone running it

Leith, 26 Dec 2026: "make sure that it doesnt need you to run it aswell and its the ultimate system for an a star". Claude stops on 26 December, so everything up to the last exam (16 June 2027) is decided by the code.

- **The real exams** are in `finals.js`: all eight papers with their dates and topics, added once to the save (`finals27`), keeping any date already there. Before this there was only each subject's first paper, with no topics, and Revise, Qualifying, papers and card dates lost their target after the February mocks. To move an exam, change its date in Telos.
- **Mock topics only** holds while a mock or school test is near. Before the real exams every paper counts, so Paper 3 is not left until Paper 1 is over.
- **When everything on a subject's next exam is revised**, it still gets its time each day: about 40 minutes a subject on a school day and twice that on a full one (`FREE`). Half is shared by how far each subject is from an A*, half by how near its exam is. It goes on what is due, then on `weakest`: distance from an A*, times how long it has been left, times what it is worth. In the last 7 days (`LAST`) only what is on that exam comes back.
- **Days off** (`HOLIDAYS`): Newham's half term, Easter and May Day, then every day from 8 May. The button at the top of the Revise page changes today ("Day off today", "I have school today"), kept in `state.revise.days`.
- **Whole unseen papers** (`U.next` in `unseen.js`): one takes the paper's place in the today bar on a day off, from 28 days before a February mock and 56 before a summer exam, once half its topics are revised. The second paper for a summer exam waits for its last 28 days. Never on the day of an exam or the day before one. Revise is about half as long that day.
- **The short paper in Today** takes turns between the subjects: the one that has waited longest, sooner when its exam is close, on a revised topic (`paperToday` in `v4/today.js`).
- **Check**: `node tools/checks/season.cjs` plays every day to the last exam and fails if a subject is left with nothing, a topic or card on an exam was never met, or a day has no paper. Give it two dates to see what happens when those days are missed. Run it after any change to Revise, Today, Qualifying, exams or cards.

## A close test with weak topics takes over

Leith, 26 Dec 2026: "if i have a maths test the next day and all my topics on it are low it shouldnt be telling me to revise econ or comp sci", and "everything is adaptive once i put the topics on".

- **The day before**: when at least a quarter of a test's topics (by worth) are under 80% ready, the whole day is for it, 2 to 3 hours on a school day and twice that on a full one, with every weak topic getting a turn. Only a test with too few topics to fill the day leaves room for something else.
- **The week before** it takes more each day: enough to get through its weak topics in the days left, and at least its weak part of 20% a week before up to 70% two days before. It never takes more than 40% a week before up to 90% two days before, so the others keep something.
- **When its topics are strong** nothing changes and the other subjects stay.
- **Exams a day apart** (mocks on 9, 10 and 11 February): each has the day before it, and in the days before that they share, with none counting on another one's last day.
- **Qualifying** the day before is only on the test's topics, as many as a normal day, and a booked paper or a small bank does not hold it up. Before that, subjects are picked by their part of the day. **The paper**, whole unseen papers too, is in that subject. A sprint for another subject waits.
- **Cards** (Claude's choice): the day before, other subjects' cards wait until tomorrow, unless they have an exam within 3 days too. Their own decks still open.
- **Afterwards**: what other exams would have had that day is kept in `plan[exam].put`. It is caught up like missed work, but it is not called being behind. The same goes for a day too full for every subject's share.
- **It re-plans the same day** when a test is added or moved, or its topics or target change, even one topic swapped for another. What is already ticked stays. New grades change tomorrow's list, and Qualifying after every session.
- A test with no topics picked cannot take over anything.

The rule is `takeover` in `revise.js`. `R.focus()` is today's, `R.only()` the subjects the paper may be in and `R.rests(sid)` whether a subject's cards wait. Check with `node tools/checks/takeover.cjs`.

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
- **New cards are not missed days.** The plan keeps how big each topic was when it was made (`size`). Cards added later make a topic bigger, and that work goes into the days at the same firm pace, but the page says "You're not behind. New cards add about ..." instead. Leith, 26 Dec 2026, after 166 new Economics definition cards showed as 8 h 10 behind: the extra time stays ("i need the 3 a stars"), so do not make the days lighter to fix the wording. Missed days are measured at the sizes in the plan, so they still count in full. A plan from 25 Dec 2026 or before has no sizes and gets the ones without the `ec-word-` cards.
- A day stays one you can finish: about 2 hours on a school day and 4 on a full one, across the three subjects, which leaves room for cards and Qualifying. That rises to 3 and 6 hours only when the topics would not fit before the exams otherwise. Topics are not cut into tiny pieces, so a day can run a little over. If even that is not enough, the page says so, the soonest exam gets its share first, and the topics worth most come first.
- `A.revise.behind()` gives the subjects with more to do than their plan, for other pages: `[{ sid, m (minutes), missed (the part from missed days), added (the part from new cards), days (school days' worth missed), e (the exam) }]`. Only `missed` is being behind. The numbers are `CATCH`, `DAY` and `SOON` in `revise.js`.

## Half a topic

Leith, 25 Dec 2026: "im revising labour markets but obviously i cant do the whole of it", so recall on it, in cards or a quali, would only ask what has not been covered.

- A big topic (40 minutes or more) has parts. "Only done part of it?" on its row in Revise, and on its page in Topics, shows them. Tap the ones that are done. Tapping again takes one back, and a topic ticked whole by mistake can have a part taken off.
- A part is a sub-topic of the question bank, so Qualifying, the paper in Today and the practice papers on the topic's page ask only about the parts that are done. An S paper is the whole topic, so it is not cut down, and Today does not set one. Papers and mocks on several topics are not cut down either.
- Today deals only the cards on those parts. Which part an Economics card is on is `ECON` in `parts.js`. A card under two parts waits for both. **A new Economics card needs a line there**, or it waits for the whole topic. Maths cards have no parts, so they wait for the whole topic. Comp Sci is learnt from its cards, so its parts only change the questions.
- A Maths card can need another topic as well as its own: the area under a parametric curve needs parametric equations. Leith, 27 Dec 2026: "i did definite areas yeah how tf is this under that topic". `NEEDS` in `parts.js` lists those cards, and each one stays out of Today and out of "Play the whole topic" until every topic it needs is revised, whether it is new or due. Its progress is kept, and the topic's page says what it waits for. Qualifying does the same with the few parametric questions filed under areas and circles. **A new Maths card that uses another topic's method needs a line there.**
- Nothing is lost: the topic is not revised until every part is. It comes first in its subject the next day, sized by the parts that are left, and it still counts towards being behind. A tick on a half done topic is only today's share. The last part, or "All of it is done", finishes it.
- If a part of a topic was ticked off for the day but no part was named, Qualifying and today's paper leave the topic out until one is.
- A topic that has not been started is still offered in Qualifying, as before.
- Check: `node tools/checks/parts.cjs`.

## Using it

- The list is made once a day (from 4am) and stays put, unless an exam's date or topics change.
- Tick a topic when it is done. If it was only a part, the rest comes first next time. "All of it is done" finishes it early. Ticking again takes it back.
- Comp Sci is learnt from its cards, so its button deals today's share: the ones due again in that topic, then new ones. When every card in the topic has been met it counts as revised without a tick.
- Leith, 26 Dec 2026: "if i havent done a topic i was supposed to make sure the system knows and updates". A topic that was due and not done comes first in its subject every day until it is done (`over`): left unticked, or put off with "Not today" (`skip`). Its row says so. The day changes at 4am. One you added yourself (`added`) was never due, so it goes back to its normal place.
- "Not today" swaps a topic for the next one. Claude can do the same when Leith asks (31 Dec 2026), with a chosen topic in its place, and can put one off until a day up to 21 days ahead and before its exam (`R.change`, kept in `later`). It comes first on that day, and it still counts towards being behind. "Add one to today" adds the next one.

## Saved data

`state.revise = { day, sig, picks: [{ id, sid, m, all, rest, why, exam, again, added }], ticked: { topicId: 'on' | 'part' }, worked: { topicId: minutes }, off: { topicId: day }, skip: { topicId: 1 }, later: { topicId: day it comes back }, over: [topicId], days: { day: 1 or 2, set by hand }, back: { topicId: times it has come back }, plan: { examId: { k, from, days, left, size: { topicId: minutes }, put: { day: minutes put off } } }, focus: { day, whole, close, exam, ids, share, only } }`. A pick that is a topic coming back has `again: 1` and `was`, when it was last revised. Whether a topic is revised is `state.cardTopics[topicId]`, the same switch as "I've revised this" on the Cards pages. A half revised topic is `{ on: 0, t, parts: [names] }` there, so an older copy of the app reads it as not revised.
