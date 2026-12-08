# Plan: cards Leith actually does (December 2026)

Status: build step 1 done (8 December 2026); steps 2 to 5 not built yet. Mock-up: "Areté cards redesign" artifact (https://claude.ai/artifact/Q9LtVEcuDUnKoYUqaVgXoL).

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
4. **Every card belongs to a topic, and decks are laid out like the spec.** See "Deck structure and deck grades" below. (The old cards are reset, so no matching screen is needed.)
5. **Topic memory.** The share of a topic's cards you would likely recall today (from each card's interval and last review). It shows on topic tiles, the pit wall and the end screen. For CS and Econ it is half of a topic's readiness until the topic has questions; the question rating stays separate. The small +4 / -4 rating nudge goes.
6. **Learn, then stamp: Claude's lessons make cards.** Cards come only from Claude's lessons and from wrong answers, never automatically from Brain notes or the question bank (Leith, 2026-12-08). In a teaching chat (for example "give me a brief summary of data representation"), when Leith says "make the Areté cards", Claude sends the cards for what it just taught with the connector's `add_cards`, always with `subject` and the exact `topic`, tagged `taught`. They appear in Areté as a "Fresh from your lesson" batch at the front of the next session. The kinds of card:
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

## Deck structure and deck grades

The most important part for Leith: decks arranged nicely, and every deck rated, with every deck at **S (fully memorised)** by the exams.

### Structure

- **One deck per spec topic**, named exactly like the topic: `Comp Sci::Data representation`, `Economics::Elasticity`, and for Maths only the topics that have formulas or identities to memorise (Leith: there shouldn't be many). Maths lists only decks that have cards; CS and Econ list every topic.
- **Optional sub-decks** for parts of a topic, picked by Claude in the lesson: `Comp Sci::Data representation::Floating point`. A topic's grade counts its sub-decks.
- **Spec order, not A to Z.** Decks are listed in the order of the specification, and **every topic is listed even with no cards yet** ("No cards yet. Ask Claude to teach this."), so the Cards tab shows how much of the course is covered.
- Cards from wrong answers go into the same topic deck, tagged `missed`, not a separate deck.
- Claude cannot invent decks: `add_cards` needs an exact subject and topic, so everything lands in the right place.

### Deck grade (same E to S ladder as topics and papers)

A card counts as **memorised** when its interval is 21 days or more (Anki's "mature") and it is not in learning or relearning. A deck's grade comes from its cards (sub-decks included) and the deck's recall over the last 30 days:

| Grade | What it takes |
| --- | --- |
| E | The deck has cards, fewer than a quarter seen |
| D | At least a quarter of the cards seen |
| C | Every card seen, half at 3 days or more |
| B | 80% of cards at 7 days or more |
| A | 80% memorised (21 days+), 30-day recall 85% or more |
| A\* | 90% memorised, 30-day recall 90% or more |
| **S** | **Every card memorised**, none in learning, no leeches, 30-day recall 90% or more |

The grade is worked out live, so it moves both ways: forgetting a card or adding new cards to a deck drops it until those cards are memorised again. An empty deck has no grade.

### Progress toward S and the exam line

- Each deck shows its grade badge and a bar: memorised cards out of all cards, with the next grade's requirement ("12 more cards to 21 days for A").
- **Target line.** Each subject tab shows the date every deck should be at S, the day before that subject's first exam (Econ 9 May, Maths 25 May, CS 6 June 2027, from the exams in Telos), and a count like "7 of 19 decks at S".
- **Last day to learn new cards.** A new card needs about 4 to 5 good reviews over roughly 4 weeks to reach 21 days. So the subject tab also shows "Learn every Econ card by about 9 April to have them all at S by 9 May". A deck whose unseen cards are past that line is flagged.
- **On track or behind.** Per subject: new cards still to learn, days left before the last-learn day, and the new cards per day that needs. The daily target (section 1) uses that number as its minimum for new cards.

### Readiness

- For CS and Econ, a topic's **readiness** uses its deck: the share of its cards memorised, times the deck's 30-day recall. If the topic also has paper questions, readiness is the average of the deck and the questions.
- The topic tile shows the deck grade next to the paper grade (where there is one). Topic memory (section 5) is the same number as the deck's progress, so there is one idea, not two.

## The study screen today: what goes wrong (from reading the code)

The Anki scheduler itself (intervals, ease, learning steps) matches Anki. The problems are around it:

1. **The session only lives in memory.** Reloading, the phone closing the tab in the background, or leaving the page ends it with "Nothing to study", and you have to start again. Answers already given are saved. Fix: keep the session in storage and resume it.
2. **The numbers don't add up.** Each deck shows its own 20 new a day, but "Study all decks" allows only 20 new in total, so the counts on the page and in the session disagree. Fix: one daily plan per subject (section 1), and the session shows the same numbers as the page.
3. **No way to redo a deck or topic.** When a deck is done it is locked until cards are due again. Fix: Redo this topic (section 10).
4. **Card sprint ignores the deck** and always takes all decks, and Home's "Cards due" leaves out new cards.
5. **Two devices can lose reviews.** Sync saves the whole app at once. If cards are studied on the phone and the laptop before they sync, Areté asks which copy to keep and the other device's reviews are lost. Fix: merge cards and review history card by card (newest answer wins) instead of all or nothing.
6. **Cards without a topic show no topic** on the study screen, and change nothing anywhere else (see "Why cards feel pointless").

Build step 1 starts by testing the study screen in a real browser on a phone-sized screen, and adds each problem found to this list.

## The reset (confirmed by Leith 2026-12-08, not done yet)

Leith confirmed clearing the old cards and starting fresh, done as part of build step 1. The existing **Delete all cards** (Cards, Reset all cards) does exactly this. It deletes:

- every card in every deck (`cards`);
- all card review history, so retention and the forecast restart (`revlog`);
- all card images (`media`).

It keeps your deck options, all questions, ratings, grades, Qualifying, papers, sessions and Brain notes. The +4 / -4 nudges old cards already gave topic ratings stay. If you are signed in, your other devices are emptied too at their next sync. It cannot be undone.

## How a lesson turns into cards (simply)

1. In a Claude chat with the Areté connector switched on, you ask Claude to teach a topic ("give me a brief summary of data representation").
2. When you say "make the Areté cards", Claude sends that topic's cards to Areté straight away, no preview, using the connector's `add_cards` (the "How to make cards" rules in section 6), into that topic's deck.
3. They wait in Areté's inbox in the cloud. Next time Areté is open and signed in, it pulls them in, into `Subject::Topic`, marked "Fresh from your lesson", and puts them first in your next cards session.
4. Claude ends the chat with one line: how many cards it added and to which topic.

Today the live connector does not have `add_cards` yet (it offers notes and questions only), so this needs the connector redeployed in Supabase once, after build step 2.

## Build order

1. The reset, the study screen fixes (resume, matching counts), the card-by-card sync merge (Leith studies on more than one device), the deck structure (every spec topic as a deck, spec order), deck grades with progress bars, and the topic page with Study due, Redo and the card list.
2. The adaptive daily target, Home's Today's cards, the why screen and the done screen.
3. Learn then stamp: `add_cards` rules in the connector, the "How to make cards" Brain note and the "Fresh from your lesson" batch (needs a redeploy of the connector in Supabase).
4. Deck grades feeding readiness, the S-by-exam target line and last-learn date on the subject tab, and the pit wall ring.
5. Missed questions to cards, practice points and the streak.

## Questions only Leith can answer

All answered on 2026-12-08: how cards are used; well over 20 minutes a day; reset the old cards (confirmed); lesson cards go in straight away when Leith says "make the Areté cards"; cards only from lessons and wrong answers, never from Brain notes or the question bank; Maths cards are identities; more than one device; every deck at S by the exams.

Nothing is open. Next: build step 1 when Leith says go.
