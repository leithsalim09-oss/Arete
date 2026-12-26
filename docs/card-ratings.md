# How flashcards count towards ratings

Leith, 25 December 2026: cards should affect the topic rating and the subject rating. Code: `card-ratings.js`.
Check: `node tools/checks/card-ratings.cjs` (real app, Playwright, about 15 seconds).

## The rules

- A card answered right moves the topic and the subject up. A miss moves them down. At `CEIL` or above, right answers add nothing.
- Cards you have not played count for nothing, so a new deck, a topic that is switched off or after-the-mock cards never drag a rating.
- Questions count for more. On a topic you are sure of from questions, cards have 35% of their full weight. With no questions done they have all of it.
- Cards alone stop at 1750, inside grade A. A\* comes from questions.
- A topic with no questions gets a rating from 3 cards played, a subject from 5.
- Cards left past their date fade, and so does what they add.
- "Play the whole topic" on cards that are not due yet does not count, the same as for their dates.

## How it is worked out

The cards' part is worked out from the state of the deck each time. It is not added up card by card, so hundreds of cards cannot
make it drift, undo takes an answer back, and two devices agree.

    shown = q + w x ( max(0, 1750 - q) x sqrt(known / N) - 150 x missed / N )

- `q` is the rating from questions (`state.ratings[id].r`), or 1200 with none. Cards never write to it.
- `known` adds up how well each played card is known, 0 to 1: `log(1 + days) / log(61)`, where days is the longest gap reached
  since its last miss (4 days 0.39, 21 days 0.75, 60 days 1). It falls once the card is overdue.
- `missed` is how many cards were missed the last time they were played.
- `N` is all the cards in the topic (at least 8), played or not. That is what makes every right answer count upwards.
- `w` goes from 1 (no questions done) to 0.35 as the question rating gets surer (RD 350 to 40).

A subject uses the same sum: `q` is the average question rating of its topics with questions done, `N` is every card in the subject, and
`w` is the average over its topics. So a subject known only from cards reads as how much of its deck you know.

`A.topicNow(id)` gives `r` (with cards), `q` (questions only), `cards` (played) and `rated`. Topic grades, readiness, papers,
Qualifying, the Season page and the Brain memory all read it. The grade letter comes only from claim laps (`docs/topic-grades.md`).

## Two places that use questions only

- **Rivals** (`A.subjectForm`, in `ranked.js` and `sprints.js`): cards say how much of a subject you have covered, not how hard a question
  you can do, so a subject with only cards still gets rivals at the usual 1500.
- **Overall**: a subject with only cards joins the average when it has its first questions, so playing its first cards does not pull the
  overall rating down.

## In the save

`state.ratings[id].mix` is the rating shown and `cardN` the cards played. They are there for the Claude connector, which cannot work
them out (it reads them once `arete-mcp` is redeployed). A topic with only cards has `n: 0`.

Before this, each card added or took 4 points on `r`. `A.upgradeCardRates` took those points off once (`cardRates1`), back to what the last
question or paper had left, and only where the cards played since explain the gap. The old values are in `state.cardRatesBackup`.
