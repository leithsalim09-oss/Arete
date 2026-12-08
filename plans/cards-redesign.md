# Plan: cards Leith actually does (December 2026)

Status: plan only, nothing built. Mock-up: "Areté cards redesign" artifact (https://claude.ai/artifact/Q9LtVEcuDUnKoYUqaVgXoL).

Cards are Leith's main revision for Comp Sci and a big part of Economics, but they are not getting done. The scheduler (Anki SM-2, see `docs/flashcards.md`) stays exactly as it is. What changes is what a card session is for, how much there is to do, and what it earns.

## How Leith uses cards (Leith, 2026-12-08)

- **Economics: learn, then stamp.** Claude teaches a topic in a chat, then cards "stamp" it so it is not forgotten. Definitions are a big part.
- **Comp Sci: cards are the revision.** Mostly exam-style questions with the answer to memorise. Things that need teaching first (assembly language, for example) Claude teaches, then they become cards.
- There will be a lot of cards, and Leith is not sure what daily number is realistic, so the target has to adapt. It is well over 20 minutes a day: cards are almost all of CS revision and a lot of Econ.
- **Maths cards** are things like identities and standard results (trig identities, log laws, standard derivatives and integrals).
- Leith wants to **pick a topic, see its cards, and redo a topic or deck on demand**, and the Anki-style study screen has to work reliably.
- Old cards in Areté get **reset** (cleared) and Leith starts fresh. Cards from a lesson are added **straight away**, no preview.

## Why cards feel pointless now (from the code)

1. **The Cards page is an Anki control panel.** One number ("N to study today"), then decks, import, images, twelve options and a browser. Nothing says why today's cards matter or when you are done.
2. **Cards count for nothing.** A card only nudges a topic's rating if it has a topic AND that topic is already rated. Imported decks have no topic and every CS topic is unrated, so CS card work changes no grade, no readiness and no points.
3. **No finish line.** 20 new cards a day *per deck*, so several decks pile up. Home's "Cards due" ignores new cards. There is no "done for today".
4. **Not aimed at anything.** Order is deck by deck, not the next test or the weakest topic.
5. **Not in the championship.** Qualifying scores; cards score nothing and are invisible on the pit wall.

## The redesign

1. **A daily target with no cap on what is due.** Every due review is always in the day's target; nothing due is ever held back. New cards are what adapts. The target is shown in cards with a time estimate from how fast Leith actually answers (the review log stores time per card), not as a limit. Each day's set, in order:
   1. **Fresh from a lesson**: cards Claude made after teaching a topic in the last 2 days, so they are stamped while still fresh.
   2. **Fading**: reviews that are due.
   3. **New**: new cards from the next test's topics, then the weakest-memory topics.

   New cards adapt: when reviews are already heavy (say over an hour), fewer new cards are added so the pile cannot run away; when Leith clears the day several days running, more new cards come in; after missed days, the first day back is reviews and fresh lesson cards only. Lesson cards are never held back. When the target is cleared the subject says "Done for today"; more is always allowed. Split between subjects follows the nearest test, and Maths gets a small daily slice of identities and missed questions.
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
10. **The Cards tab, built for CS.** Subject tabs (CS first), then every topic with its card count, due, new and memory bar. Tap a topic to open it:
    - the topic's cards listed (front, status like New, Due, Learning, or next due date), searchable, each editable;
    - **Study due** (the normal Anki queue for just this topic);
    - **Redo this topic**: every card in the topic now, in a random order, whatever its schedule (like Anki's custom study). Answers here do not push cards further away, but anything marked Again comes back tomorrow;
    - **Redo the ones I got wrong**: cards in the topic marked Again or Hard in the last 7 days;
    - **Add a card** to this topic.
    The same Study and Redo buttons work on a whole subject or any deck. Add, import, images, options and reset move under "Manage cards".
11. **Fix the study screen first** (see below), so rating cards like Anki works every time.

## The study screen today: what goes wrong (from reading the code)

The Anki scheduler itself (intervals, ease, learning steps) matches Anki. The problems are around it:

1. **The session only lives in memory.** Reloading, the phone closing the tab in the background, or leaving the page ends it with "Nothing to study", and you have to start again. Answers already given are saved. Fix: keep the session in storage and resume it.
2. **The numbers don't add up.** Each deck shows its own 20 new a day, but "Study all decks" allows only 20 new in total, so the counts on the page and in the session disagree. Fix: one daily plan per subject (section 1), and the session shows the same numbers as the page.
3. **No way to redo a deck or topic.** When a deck is done it is locked until cards are due again. Fix: Redo this topic (section 10).
4. **Card sprint ignores the deck** and always takes all decks, and Home's "Cards due" leaves out new cards.
5. **Two devices can lose reviews.** Sync saves the whole app at once. If cards are studied on the phone and the laptop before they sync, Areté asks which copy to keep and the other device's reviews are lost. Fix: merge cards and review history card by card (newest answer wins) instead of all or nothing.
6. **Cards without a topic show no topic** on the study screen, and change nothing anywhere else (see "Why cards feel pointless").

Build step 1 starts by testing the study screen in a real browser on a phone-sized screen, and adds each problem found to this list.

## The reset (not done yet)

Leith wants to clear the old cards and start fresh. The existing **Delete all cards** (Cards, Reset all cards) does exactly this. It deletes:

- every card in every deck (`cards`);
- all card review history, so retention and the forecast restart (`revlog`);
- all card images (`media`).

It keeps your deck options, all questions, ratings, grades, Qualifying, papers, sessions and Brain notes. The +4 / -4 nudges old cards already gave topic ratings stay. If you are signed in, your other devices are emptied too at their next sync. It cannot be undone.

## How a lesson turns into cards (simply)

1. In a Claude chat with the Areté connector switched on, Claude teaches you a topic.
2. At the end, without asking, Claude sends that topic's cards to Areté using the connector's `add_cards` (the "How to make cards" rules in section 6).
3. They wait in Areté's inbox in the cloud. Next time Areté is open and signed in, it pulls them in, into `Subject::Topic`, marked "Fresh from your lesson", and puts them first in your next cards session.
4. Claude ends the chat with one line: how many cards it added and to which topic.

Today the live connector does not have `add_cards` yet (it offers notes and questions only), so this needs the connector redeployed in Supabase once, after build step 2.

## Build order

1. Fix the study screen (resume, matching counts), every card tied to a topic, the topic page with Study due, Redo and the card list, and the reset when Leith confirms.
2. The adaptive daily target, Home's Today's cards, the why screen and the done screen.
3. Learn then stamp: `add_cards` rules in the connector, the "How to make cards" Brain note and the "Fresh from your lesson" batch (needs a redeploy of the connector in Supabase).
4. Topic memory feeding readiness, and the pit wall ring.
5. Card-by-card sync merge, missed questions to cards, practice points and the streak.

## Questions only Leith can answer

Answered 2026-12-08: how cards are used; well over 20 minutes a day; reset the old cards; lesson cards go in straight away; Maths cards are identities.

1. **Reset:** OK to delete every card, all card review history and card images as listed under "The reset"? (You can also do it yourself now: Cards, Reset all cards, Delete all cards.)
2. Do you study cards on more than one device (phone and laptop)? If yes, the sync fix moves up to build step 1.
3. Should Claude also make cards from Brain notes and the question bank, or only from lessons and questions you got wrong?
