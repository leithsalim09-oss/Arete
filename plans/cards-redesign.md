# Plan: cards Leith actually does (December 2026)

Status: plan only, nothing built. Mock-up: "Areté cards redesign" artifact (https://claude.ai/artifact/Q9LtVEcuDUnKoYUqaVgXoL).

Cards are Leith's main revision for Comp Sci and a big part of Economics, but they are not getting done. The scheduler (Anki SM-2, see `docs/flashcards.md`) stays exactly as it is. What changes is what a card session is for, how much there is to do, and what it earns.

## Why cards feel pointless now (from the code)

1. **The Cards page is an Anki control panel.** One number ("N to study today"), then decks, import, images, twelve options and a browser. Nothing says why today's cards matter or when you are done.
2. **Cards count for nothing.** A card only nudges a topic's rating if it has a topic AND that topic is already rated. Imported decks have no topic and every CS topic is unrated, so CS card work changes no grade, no readiness and no points.
3. **No finish line.** 20 new cards a day *per deck*, so several decks pile up. Home's "Cards due" ignores new cards. There is no "done for today".
4. **Not aimed at anything.** Order is deck by deck, not the next test or the weakest topic.
5. **Not in the championship.** Qualifying scores; cards score nothing and are invisible on the pit wall.

## The redesign

1. **A daily card target per subject** (CS and Econ; Maths only gets cards made from missed questions). Each day's set is: cards about to be forgotten first, then new cards from the next test's topics, then the weakest-memory topics. It is capped so it takes about 5 to 8 minutes per subject. When it is cleared the subject says "Done for today"; more is optional.
2. **Home leads with "Today's cards"**: one bar per subject, one button for the next subject, and a one-tap **5 minute sprint** (20 cards, next test first). This replaces the Card sprint button.
3. **A "why" screen before each session**: "9 fading, 6 new from Networks (weakest), 3 from missed questions". Stop any time and what you did still counts.
4. **Every card belongs to a topic.** Decks become `Subject::Topic`. A one-time screen matches existing decks to topics, guessing from the names.
5. **Topic memory.** The share of a topic's cards you would likely recall today (from each card's interval and last review). It shows on topic tiles, the pit wall and the end screen. For CS and Econ it is half of a topic's readiness until the topic has questions; the question rating stays separate. The small +4 / -4 rating nudge goes.
6. **Missed questions become cards.** A question got wrong in Qualifying or a paper becomes a card with its worked answer, in that topic, tagged `missed`, and joins the next day's queue.
7. **Points and streak.** +2 practice points per subject cleared per day (small, like other practice in `plans/school-test-races.md`), and a cards streak for days with every target cleared. Extra cards after the target earn nothing more.
8. **The pit wall** (subject tab, dial design) gets a "cards today" ring, weakest-memory tiles and a Today's cards button.
9. **The Cards page** becomes subject tabs with each topic's memory bar and due count. Add, import, browse, images, options and reset move under "Manage cards".

## Build order

1. Topic link for every card, the daily target, Home's Today's cards, the why screen and the done screen.
2. Topic memory feeding readiness, and the pit wall ring.
3. Missed questions to cards, practice points and the streak.

## Questions only Leith can answer

1. How many cards a day is realistic for CS and for Econ? (The mock uses 18 and 20, about 12 minutes in total.)
2. Where do your CS and Econ cards come from: your own Anki decks, cards Claude writes, or both? Are they already in Areté?
3. Should Claude also make cards for you from Brain notes and the question bank, or only from questions you got wrong?
