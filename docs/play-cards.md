# Cards you play

Since December 2026 the decks are cards you play: you answer on the card, and Areté marks it.
How to write one: `docs/play-card-format.md`. Everything else about flashcards (queues, limits, sync, the ordinary cards
that still exist) is in `docs/flashcards.md`.

## Files

- `play/cards-*.js`: the cards, a few topics to a file. A file loads the first time one of its cards is played.
- `play/learn-<topic id>.js`: the Learn screens for one Comp Sci topic (below).
- `play-index.js`: made by `node tools/play/build.js`, never edited by hand. The name, topic, tier and old cards of every
  card, so the app knows them without loading the files. `LIVE` in `build.js` says which subjects are switched on.
- `play-cards.js`: puts the cards in the save, carries progress over, keeps the old cards, shows the card.
- `play/index.html`, `card.js`, `card.css`, `kinds.js`, `engines.js`, `engines2.js`, `tables.js`: the page the card is on. It is laid over the
  study screen as a frame, because its styles and the app's share names. It saves nothing itself.
- `card-grades.js`: the grade on every card (below).
- `play/rough.js`: the rough notes beside the card (below). It uses the app's own pen, `v4/pen.js` and `v4/big.js`.
- `play/test-card.js`: marks right and wrong answers to a card. `tools/play/check.js` runs it here, and the app runs it on a fix
  before using it.
- `card-fixes.js`: the comments on cards, the fixes ChatGPT sends back and the old versions. How it works: `docs/card-fixes.md`.

## What is in the save

- `state.cards` holds one entry per card with `type: "play"`, `id: "play-<card id>"`, `pid`, and the same scheduling
  fields as any card. `lv` is the step of the ladder it is on (J recognise it, Q recall it, K use it) and `seen` the
  cases already had.
- `state.cardsOld` holds the old cards the new ones replaced, with their progress. `#/cards/old` lists them and brings any
  back (`kept` marks one that was brought back). Nothing is deleted.
- `state.playGone`: cards deleted on purpose, so they are not made again. `state.cardNotes`: "Something wrong with this card?",
  with the answer and the mark. `state.cardFixes`: cards ChatGPT has fixed (`docs/card-fixes.md`).

`A.upgradeCards` does all of this each time a save is opened or arrives from the cloud, and gives the same result every
time. A new card takes the progress of the old cards named in its `replaces` (the weakest one that had been studied).

## Marking and dates

Full marks and quick is Easy, full marks is Good, half or more is Hard, less is Again. A new card is back in 9 days, 4 days
or 1 day; Again means it is learnt first (below). After that the usual intervals apply, except that Hard
halves the wait. Good or Easy moves a card up the ladder, Again moves it down. "I got this wrong" takes off a mark you should not
have had, and "I said this" adds one, before the answer is saved. Both change the date it comes back.

**Learning a card you don't know** (Leith, 28 Dec 2026: "its gonna show me the answer then imma do a lot of cards afterwards so imma forget that").
"I don't know this" shows the answer straight away and scores 0, the same as missing it. The card then comes back after about 3 other cards until it gets
full marks, once more after about 10, and only then waits for tomorrow. "Claude helped me" on a marked card keeps the marks on show but schedules it like a miss, at the same level, so it has to be done alone before it counts. One card is asked at most 4 times in a day, and a big
Maths question twice. The gaps are counted in cards (`PC.LEARN` in `play-cards.js`, `s.gap` in `flashcards.js`), so they are shorter only when the session is
nearly over. They are not zero on purpose: straight after reading the answer you would only be copying it. Check: `node tools/checks/learn-cards.cjs`.

- Today only goes over topics that are already revised, in every subject (Leith, 25 Dec 2026). A topic is off until it is ticked
  in Revise (`docs/revise.md`) or switched on with "I've revised this" on the Cards tab or the topic's page, new cards and reviews
  alike. `state.cardTopics[topicId] = {on, t}` holds the switches (latest one wins in a sync); a topic nobody has switched is off,
  except the ones in `START` in `play-cards.js` (Graphs of functions). Switching never changes progress. Topics switched on by
  hand come first among the new cards and take turns.
- Today holds due cards and new ones: Comp Sci 15 new a day, Economics 10, Maths 3. Those are the least: the number goes up by
  itself (`F.newNeed`, at most 40) when it would not get through every card on a coming exam a week before it.
- Comp Sci is learnt from its cards, so its new cards come in the order they are taught, basics first (`card-order.js`). Pressing a
  Comp Sci topic on Cards starts the day's set, not the whole topic: the same cards as "Play N cards" in Revise, or what "Add one to
  today" would give a topic that is not on today's list (`R.cardsFor` in `revise.js`). Once that is done, pressing it again gives the
  next share. "Play all" on the topic's page still deals every card (Leith, 27 Dec 2026).
- The last look at a card before an exam is spread over days 2 to 9 before it, not all on one day (`F.examCap`).
- After days away, a pile of over 90 reviews in a subject is dealt over about three days, longest overdue first, unless its exam
  is within two weeks (`F.catchUp`).
- Big question cards (ids `ma-big-`, in the two `play/cards-maths-questions` files) take a few minutes each, so at most one of the new Maths cards
  a day is one of them (`PC.spread`).
- Cards with `tier: 3` (after the mock) stay out of Today until the last February mock is over (`PC.mocksOver`). They are on the
  Cards tab behind "After the mock". Switching on a topic that has only such cards brings it in early.
- "Play the whole topic" on a topic page goes through every card in it. Cards that are new or due count; the others keep
  their dates, and one you miss comes back once at the end and again tomorrow.

## A grade on every card

Leith, 31 December 2026: "each card having a rating is good tho like b mdr", and A\* should be "full marks consistently" over time "not seeing the card".
Every card in every subject has its own grade, on its topic's page (`#/cards/topic`) and in one line when it is marked. Code: `card-grades.js`.

- **B**: full marks.
- **A**: full marks on the hardest question the card has.
- **A\***: full marks on that question again, after at least 7 days without seeing the card (`G.APART`).
- Half marks take it down one. A miss takes the grade off, and it starts again.
- Right answers straight after being shown the answer, or when a card is played early, never raise a grade. Playing early counts as seeing the card.
- No letter: "New" if it has never been answered, "Not yet" if it has. There is no C, D or E.

It is kept on the card as `gr: {s, t}` (grade 0 to 3, and when the card was last seen), so undo, reset and sync treat it like its dates. A card played
before this has its grade worked out from the review log, on the low side where the log cannot say which question was asked.

Nothing else reads it. Dates, the deck grade and the topic and subject ratings work as before. All A\* means the content is known, so never word it
as "ready for the exam".

The topic's page lists the cards to play today first, the same ones its Play button deals. Check: `node tools/checks/card-grades.cjs`.

## Learn

The first time a Comp Sci card is met, a Learn screen comes before its first question: the idea in 2 or 3 lines, one example or
picture, and one easy question. "I know this already" skips it. After "I don't know this", or a mark of Again, "Learn it again"
opens it from the marked side and goes back there.

- It is shown when the card has no `reps`, so never on a card that has been answered. `met` in the study session stops it coming
  twice in one sitting. Nothing about it is kept on the card, and ratings, grades, due dates and progress do not move.
- A Card sprint's clock stops while it is up, and the card's own timer starts when the card is dealt.
- `build.js` lists the topics that have one in `PLAY` as `learn`. If the file cannot be fetched, the card is played without it.
- A new card starts at `start`. A card studied before cards had levels starts at Q, so giving a card a J does not send it back.
- Checks: `tools/checks/learn-stage.cjs` (the app), `tools/play/check.js` (the wording) and `tools/checks/cs-marking.cjs` (typed answers
  in other words, loose ones and copied questions).


## Copying a card

Once a card is marked, "Turn it over" goes back to the question with your answer still on it, and "See the marks" (or Enter) turns it again. It is
marked once and nothing on the question side can be changed. "Copy card" is on both sides. It copies words to paste into Claude: a request to be taught
the card, the question, your answer, the marking, the full marks answer and anything typed in Rough notes (`lesson` in `play/card.js`). Diagrams go as
the data they are drawn from. `node tools/checks/teach-card.cjs` checks it on every kind of card.

## Rough notes

"Rough notes" in the top bar opens a sheet beside the card (under it on a narrow screen) to type or write on (Leith, 28 Dec 2026: "build a rough notes
button i can use during cards"). It starts on Type on a laptop and on Pen on an iPad. Nothing on it is marked or saved. "Copy page" copies the sheet with its question as a picture (`docs/copy-page.md`). It stays open from card to
card, and each card gets a clean sheet, so a card that comes back a few cards later does not show its old working. Undo brings the last card's sheet
back, "Clear" can be put back, and closing the cards throws every sheet away. Check: `node tools/checks/rough-notes.cjs`.

## Adding or changing cards

A Maths card that cannot be answered without another topic's method needs a line in `NEEDS` in `parts.js`, so it waits for that topic too (`docs/revise.md`, "Half a topic").

1. Edit or add a `play/cards-*.js` file. Keep a card's `id` for ever: its progress hangs on it.
2. `node tools/play/check.js` (needs Playwright) marks a right and a wrong answer to every case of every card.
   `node tools/play/check-sql.js` marks about 20 right and wrong answers to every SQL question.
3. `node tools/play/build.js`. An old card with no new version is set aside, unless it is listed in `tools/play/waiting.json`.
4. An Economics card also needs its part in `parts.js` (`docs/revise.md`, "Half a topic"). `node tools/checks/parts.cjs` lists any without one.
5. New file: add it to `FILES` in `sw.js`. Always bump `VERSION`.
