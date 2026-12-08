# Plan: cards Leith actually does (December 2026)

Status: plan only, nothing built. Mock-up: "Areté cards redesign" artifact (https://claude.ai/artifact/Q9LtVEcuDUnKoYUqaVgXoL).

Cards are Leith's main revision for Comp Sci and a big part of Economics, but they are not getting done. The scheduler (Anki SM-2, see `docs/flashcards.md`) stays exactly as it is. What changes is what a card session is for, how much there is to do, and what it earns.

## How Leith uses cards (Leith, 2026-12-08)

- **Economics: learn, then stamp.** Claude teaches a topic in a chat, then cards "stamp" it so it is not forgotten. Definitions are a big part.
- **Comp Sci: cards are the revision.** Mostly exam-style questions with the answer to memorise. Things that need teaching first (assembly language, for example) Claude teaches, then they become cards.
- There will be a lot of cards, and Leith is not sure what daily number is realistic, so the target has to adapt.

## Why cards feel pointless now (from the code)

1. **The Cards page is an Anki control panel.** One number ("N to study today"), then decks, import, images, twelve options and a browser. Nothing says why today's cards matter or when you are done.
2. **Cards count for nothing.** A card only nudges a topic's rating if it has a topic AND that topic is already rated. Imported decks have no topic and every CS topic is unrated, so CS card work changes no grade, no readiness and no points.
3. **No finish line.** 20 new cards a day *per deck*, so several decks pile up. Home's "Cards due" ignores new cards. There is no "done for today".
4. **Not aimed at anything.** Order is deck by deck, not the next test or the weakest topic.
5. **Not in the championship.** Qualifying scores; cards score nothing and are invisible on the pit wall.

## The redesign

1. **A daily target that adapts, set in minutes, not cards.** Leith picks a daily card time (say 20 minutes); Areté turns it into a card count from how fast Leith actually answers (the review log already stores time per card). It is split between CS and Econ, with more going to the subject whose test is nearest. Maths only gets cards made from missed questions. Each day's set, in order:
   1. **Fresh from a lesson**: cards Claude made after teaching a topic in the last 2 days, so they are stamped while still fresh.
   2. **Fading**: reviews that are due. These always come before new cards.
   3. **New**: new cards from the next test's topics, then the weakest-memory topics.

   New cards adapt to how things are going. When reviews already fill the day, few or no new cards are added, so the pile cannot grow out of control. When Leith clears the target several days running, the new-card share grows a little. When Leith misses days, the first day back is reviews only. When the target is cleared the subject says "Done for today"; more is optional.
2. **Home leads with "Today's cards"**: one bar per subject, one button for the next subject, and a one-tap **5 minute sprint** (20 cards, next test first). This replaces the Card sprint button.
3. **A "why" screen before each session**: "5 fresh from Tuesday's lesson, 9 fading, 6 new from Networks (weakest)". Stop any time and what you did still counts.
4. **Every card belongs to a topic.** Decks become `Subject::Topic`. A one-time screen matches existing decks to topics, guessing from the names.
5. **Topic memory.** The share of a topic's cards you would likely recall today (from each card's interval and last review). It shows on topic tiles, the pit wall and the end screen. For CS and Econ it is half of a topic's readiness until the topic has questions; the question rating stays separate. The small +4 / -4 rating nudge goes.
6. **Learn, then stamp: Claude's lessons make cards.** At the end of a teaching chat (Econ topics, CS topics like assembly language), Claude sends the cards for what it just taught with the connector's `add_cards`, always with `subject` and the exact `topic`, tagged `taught`. They appear in Areté as a "Fresh from your lesson" batch at the front of the next session. The kinds of card:
   - **Econ definitions**: basic cards, term on the front, the exact exam-board definition on the back. Key terms also get a reversed card (definition to term).
   - **Econ chains and evaluation**: mark-scheme cards ("Explain how a cut in interest rates affects AD", one point per chain link).
   - **CS exam-style answers**: mark-scheme cards with the question as asked in an exam and the mark points to tick, so recall is checked the way the exam marks it. Short facts stay basic cards; code and assembly answers use cloze.

   To make this happen every time, the connector's `add_cards` description and a "How to make cards" Brain note will tell Claude these rules: topic required, one idea per card, board wording for definitions, mark points for anything worth 2 marks or more, about 10 to 25 cards per lesson.
7. **Missed questions become cards.** A question got wrong in Qualifying or a paper becomes a card with its worked answer, in that topic, tagged `missed`, and joins the next day's queue.
8. **Points and streak.** +2 practice points per subject cleared per day (small, like other practice in `plans/school-test-races.md`), and a cards streak for days with every target cleared. Extra cards after the target earn nothing more.
9. **The pit wall** (subject tab, dial design) gets a "cards today" ring, weakest-memory tiles and a Today's cards button.
10. **The Cards page** becomes subject tabs with each topic's memory bar and due count. Add, import, browse, images, options and reset move under "Manage cards".

## Build order

1. Topic link for every card, the adaptive daily target, Home's Today's cards, the why screen and the done screen.
2. Learn then stamp: `add_cards` rules in the connector, the "How to make cards" Brain note and the "Fresh from your lesson" batch (needs a redeploy of the connector in Supabase).
3. Topic memory feeding readiness, and the pit wall ring.
4. Missed questions to cards, practice points and the streak.

## Questions only Leith can answer

Answered 2026-12-08: how cards are used (above). The daily number adapts, so it is no longer a question.

1. Roughly how many minutes a day could you give cards on a normal school day? (The plan starts at 20 and adapts.)
2. Are your existing CS and Econ cards already in Areté, or still in Anki? If in Anki, they can be imported and matched to topics.
3. At the end of a lesson, should Claude add the cards straight away, or show them to you first?
4. Should Claude also make cards from Brain notes and the question bank, or only from lessons and questions you got wrong?
