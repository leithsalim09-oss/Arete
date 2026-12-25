# What to revise today

Leith, 25 Dec 2026: "today should be purely going over topics i have already revised", and "arete should tell me which topic i need to revise each day per subject, separate from the today ... based on upcoming tests or mocks also grades and ratings". Several topics in a day are fine when they are small or time is short.

- **Cards in Today** only come from topics that are revised. Every topic starts off, in every subject, except Graphs of functions (modulus). See `docs/play-cards.md`.
- **Revise** (a tile on Home and `#/revise`) lists the topics to revise today. When one is ticked as finished, its cards join Today.

The planner and the day's list are in `revise.js`, the tile and page in `v4/revise.js`. Check with `node tools/checks/revise.cjs`.

## Which topics

- Only topics that are not revised yet and are on a coming exam or test. The soonest exam comes first. A final with no topics picked means the whole subject. A school test with no topics picked cannot be planned for, so the page asks for them.
- Inside an exam: a started topic first, then the most marks to gain, which is what the topic is worth times how far its grade is from the top. Worth is marks per paper for Maths, how often a topic is set for Economics, and the Component 2 weights agreed with ChatGPT for Comp Sci.
- A revised topic comes back after 14 days if your questions on it put it under 50% ready.

## How much in a day

- Each topic has a rough size in minutes. Maths: 15, plus 8 for each mark it is worth in a paper, plus 2 a card. Economics: 40 plus 3 a card. Comp Sci: 15 plus 2.5 for each card not met yet. A topic you are already good at is up to 60% smaller. These are estimates, in `input` in `revise.js`.
- The minutes left are spread over the days left, so that every topic is done 28 days before the mock in Comp Sci (cards need a month of reviews), 14 in Economics and 10 in Maths, and 4 before a school test. A weekend or holiday day holds twice a school day. If you fall behind, each day gets heavier, up to everything that is left the day before.
- Small topics share a day. A big one is cut into parts of 30 minutes or more. Every subject with topics left has at least one a day. On the day of a subject's test there is nothing new.

## Using it

- The list is made once a day (from 4am) and stays put, unless an exam's date or topics change.
- Tick a topic when it is done. If it was only a part, the rest comes first next time. "All of it is done" finishes it early. Ticking again takes it back.
- Comp Sci is learnt from its cards, so its button deals today's share: the ones due again in that topic, then new ones. When every card in the topic has been met it counts as revised without a tick.
- "Not today" swaps a topic for the next one. "Add one to today" adds the next one.

## Saved data

`state.revise = { day, sig, picks: [{ id, sid, m, all, rest, why, exam, again }], ticked: { topicId: 'on' | 'part' }, worked: { topicId: minutes }, off: { topicId: day }, over: [topicId] }`. Whether a topic is revised is `state.cardTopics[topicId]`, the same switch as "I've revised this" on the Cards pages.
