# Flashcards (the Cards page)

Areté's flashcards work like Anki. Open them from Home ("Cards today") or go to `#/cards`.
The code is in `flashcards.js` (scheduler, import, rendering, merge), `flashcards-ui.js` (study screen and Manage cards)
and `cards-decks.js` (the Cards tab, topic pages, deck grades, Redo). The plan behind the December 2026 redesign is
`plans/cards-redesign.md`.

Comp Sci Component 2 decks (exam cards with mark points, method cloze, essay plans) are written to the format in
`docs/cs-c2-cards.md`, as CSV files in `cards/cs/`.

The Comp Sci, Economics and Maths decks are now cards you play, which Areté marks: see `docs/play-cards.md`.

Maths decks (formulas and identities to memorise, nothing the formulae booklet prints) are described in
`docs/maths-cards.md` and built by `tools/maths_cards.py` into `cards/maths/`.

Economics decks (definitions, scheme cards for chains and essay plans, diagrams, one deck per topic) are described in
`docs/econ-cards.md` and built by `tools/econcards/build.py` into `cards/econ/`.

## Decks follow the specification (December 2026)

- **One deck per spec topic**: `Subject::Topic`, e.g. `Comp Sci::Data representation`, with optional sub-decks
  (`Comp Sci::Data representation::Floating point`). A card with a subject and topic always goes in that deck
  (`F.deckFor`), whatever deck name it came with. A topic that is not found goes to `Subject::Unsorted`.
- **The Cards tab** (`#/cards`): subject tabs (Comp Sci, Economics, Maths), then every topic in spec order, even with
  no cards (Maths lists only topics that have cards: Maths cards are just formulas and identities), each with its deck grade, a memorised bar and its new / learning / due numbers. The subject shows how many
  decks are at S, the date every deck should be at S (the day before the subject's first exam in Telos) and the date
  to have learned every card by (30 days before that), with the new cards a day that needs.
- **Topic page** (`#/cards/topic?id=`): the deck grade and what the next grade needs, **Study due**, **Redo this
  topic**, **Redo the ones I got wrong** (Again or Hard in the last 7 days), the topic's cards grouped by sub-deck
  (tap one to edit), and an Add a card form.
- **Manage cards** (`#/cards/manage`): add, import, images, deck options, browse, deck delete and reset.
- **Redo** goes through the chosen cards now, in random order. It does not change their schedule; a card answered
  Again comes back at the end of the redo and, if it is a review card, is due again tomorrow. Its answers are logged
  with `q: "cram"`, so they do not count toward daily limits or recall.

### Deck grade, E to S (`F.deckGrade`)

Memorised = a review card with an interval of 21 days or more. Recall = share of review answers that were not Again,
over the last 60 days (needs 5 reviews to count). Suspended cards are left out. Sub-decks count toward their topic.

| Grade | What it takes |
| --- | --- |
| E | Has cards, fewer than a quarter seen |
| D | A quarter seen |
| C | Every card seen, half at 3 days or more |
| B | 80% at 7 days or more |
| A | 80% memorised, recall 85%+ |
| A\* | 90% memorised, recall 90%+ |
| S | Every card memorised, none learning, no leeches, recall 90%+ |

It is worked out live, so it drops when cards are forgotten or new cards are added.

### Decks and topic ratings

A topic's deck (5 cards or more) feeds its rating (`A.cardMemory`, used by `A.topicGrade`). The deck grade becomes a rating
(the grade's floor plus up to 60 for progress). A topic with no rating yet takes its grade from the deck, with low
confidence. A rated topic's rating moves 35% of the way towards the deck's, so a well memorised deck lifts readiness and a
leaky one drags it. Papers still decide the grade ladder once a topic has one.

### Daily limits

The new and review limits apply to each subject (top-level deck) and to the deck you study, so a topic never offers
more than its subject has left today, and "Study all" is the sum of the subjects.

### How Today picks cards (23 Dec 2026)

Leith asked for Today's algorithm to be checked ("make sure today algorithm is good"). The Anki scheduler is kept as it
is. Four things were added on top (`flashcards.js`, checks in `tools/checks/study.cjs`):

- **New cards a day per subject** (`cardPrefs.newBy`, `F.newLimit`): Comp Sci 15, Economics 10, Maths 3 by default, the
  paces agreed with ChatGPT. Before this one number (`newPerDay`, set to 100 on Leith's device) applied to every
  subject, so Today could offer 300 new cards. Change them in Manage cards, Deck options. `newPerDay` is now only for
  decks that are not a subject's.
- **Exam order for new cards** (`F.newOrder`): the topics of the soonest exam that has them come first, then cards
  tagged `feb-mock`, then the order they were added in (spec order, deck by deck). So the Comp Sci test topics come
  before the rest of Component 2, and the mock decks before the rest of Economics and Maths.
- **Siblings wait for tomorrow** (`F.buried`): once a reversed card's one side (or one cloze number) is studied today, or
  while it is still learning, its other new or review cards are left for the next day, like Anki's "bury siblings".
  A redo does not bury.
- **No review jumps over its exam** (`F.examCap`): a review interval that would pass the card's next exam (the soonest
  exam with the card's topic) lands 2 days before it instead, so every card is seen once more just before the exam.
  Hard, Good and Easy can then show the same interval. When the exam is 2 days away or less the normal interval is
  used, and normal Anki spacing carries on after the exam.

### Sessions survive a reload

The study session is kept in `localStorage` (`arete-card-session`) after every answer, so a reload, the phone closing
the tab, or an app update carries on where you were. The cross ends the session. A kept session from an earlier day is
dropped.

### Syncing on more than one device

Every card carries `mod` (last change). Deleted card ids are kept in `cardDel` for 60 days. When the cloud copy and
this device have both changed, cards are merged card by card (`A.mergeCards`: newest change wins, deleted stays
deleted, review history and images are joined) whichever copy you keep for everything else.
Every edit, suspend, reset, undo and delete changes `mod` or writes a `cardDel` entry, so none of them is lost or brought back by a merge. The same card added on two devices (same deck, type and front) is kept once, the studied copy winning. A conflict while a study session is open waits until the session ends instead of asking mid-session.
A card's progress is merged on its own (since 23 Dec 2026). Every answer, undo, suspend and reset also writes `sched`
(when the schedule last changed). In a merge the wording, deck and tags come from the newest `mod`, but `queue, ivl,
ease, step, due, reps, lapses, _was, sched` come from the copy with the newest `sched` (older cards without it: more
`reps`). So Claude resending or rewording a card on one device never undoes a review made on another before they synced.

### When progress is saved

- Every answer is saved on the device at once (localStorage, or IndexedDB once the save outgrows it, PR 205). A failed
  IndexedDB write is tried again rather than dropped, and an app update waits for the write to finish before it reloads.
- The open study session (place in the deck, undo history) is kept in localStorage `arete-card-session` after every
  answer and flip, so a reload, the app closing or an update carries on. It is per device and per day (4am rollover).
- The cloud copy is uploaded 2 seconds after a change, and straight away when you leave the app (switch away, lock the
  screen, close the tab), so the next device has it.

### The December 2026 reset

Leith asked to clear the old cards. On first load after the update, every card, the card review history and card images
are deleted once (`cardsResetAt`), and any card made before that moment is dropped if another device sends it back.

## How studying works

- **Decks.** Every card is in a deck. `::` makes subdecks, e.g. `Economics::Supply side`. Tapping a deck studies it and its subdecks.
- **Three queues**, shown as three numbers like Anki: **new** (blue), **learning** (red), **to review** (green).
- **Daily limits** per subject and per deck you study: new cards a day set per subject (Comp Sci 15, Economics 10, Maths 3) and 200 reviews a day by default. Days roll over at 4am, like Anki.
- **Order.** Learning cards that are due come first. Reviews and new cards are then mixed, with new cards spread evenly through the reviews. New cards come in exam order (see How Today picks cards). When nothing else is left, a learning card due in the next 20 minutes is shown early (Anki's "learn ahead limit").
- **Buttons.** Again, Hard, Good, Easy, with the next interval written above each one. Keys: Space shows the answer (and then means Good), 1 to 4 grade, Z undoes the last answer.
- **Scheduler.** Anki's SM-2 scheduler with Anki's default options:
  - Learning steps `1m 10m`. New card: Again 1m, Hard 6m, Good 10m, Easy 4d. Good on the last step graduates to 1 day.
  - Review: Hard = interval x 1.2, Good = (interval + half the days late) x ease, Easy = (interval + days late) x ease x 1.3. Ease starts at 250%, Hard takes 15%, Again takes 20% (never below 130%), Easy adds 15%.
  - Lapse (Again on a review): relearning step `10m`, then back to review at 1 day.
  - Intervals get Anki's small random fuzz so cards added together spread out.
  - **Leeches:** after 8 lapses a card is tagged `leech` (Anki's "tag only" action).
- **Deck options** (bottom of the Cards page) change all of the above. One preset covers every deck.
- **Suspend**, **Edit**, **Reset to new** and **Delete** are on each card in Browse.
- **Delete** next to each deck on the Cards page removes that deck and its subdecks in one go: the cards, their review history and any images no other card uses. **Reset all cards** (open the **Cards** tab in the top menu; the button is at the top of the page, next to Card sprint, and under the deck list) opens a page with two choices: **Make every card new** keeps your cards, decks and images but clears all progress and review history; **Delete all cards** wipes every deck, its history and images (type DELETE in the box). To re-import a deck from scratch, delete it first, then import.
- **Card sprint** (Cards page, the Card sprint button): clear up to 20 cards from all decks against the clock: due cards first, then today's new cards (they count toward the daily new limit). Every answer is scheduled exactly like a normal review. (It used to be a Qualifying format, "Quali cards", with a deck picker, until Normal laps were removed in December 2026.)
- **Ratings.** A card linked to a topic nudges that topic's rating a little (about +4 / -4), only if the topic already has a rating. Imported cards are linked only if you pick a subject and topic in the import form (re-importing with a topic picked links existing cards too).

## Card types

| Type | What you write | Cards made |
| --- | --- | --- |
| `basic` | front, back | 1 |
| `reversed` | front, back | 2: front to back, and back to front |
| `cloze` | text with `{{c1::answer}}` or `{{c1::answer::hint}}` in the front; back is extra info | one per cloze number (c1, c2...) |
| `scheme` | front, and mark points (one per line) | 1. You tick the points you got; Areté suggests a grade |

## Importing (CSV or Anki text export)

On the Cards page, **Import from Anki or a CSV**: choose the `.csv` / `.txt` file **and its images together**, or paste lines.

- Columns: `front, back, tags` (tags separated by spaces). Comma, semicolon or tab separated; quoted fields with `""` for a quote work.
- An optional header row names the columns: `Front`, `Back`, `Tags`, `Deck`, `Type` (`Basic`, `Basic (and reversed card)`, `Cloze`, `Scheme`), `Extra`.
- Anki's "Notes in plain text" headers are understood: `#separator:tab`, `#html:true`, `#tags column:3`, `#deck column:4`, `#notetype column:5`, `#deck:Name`, `#tags:a b`.
- A front containing `{{c1::...}}` becomes a cloze card automatically.
- The deck comes from the file, else the Deck box, else the file name (`supply-side-anki.csv` becomes `Supply side`).
- **Re-importing updates.** A row whose front matches a card already in that deck updates the back and tags and keeps the card's progress, like Anki's "update existing notes".
- Fields can hold simple HTML: `b i u em strong br div p span sub sup ul ol li table hr code pre img`. Anything else (scripts, styles, attributes) is stripped.
- `.apkg` files are not supported. In Anki use File, Export, "Notes in Plain Text" instead.

Example:

```csv
Front,Back,Tags
Define privatisation,The transfer of a firm from the public sector to the private sector.,econ supply-side
What does the Laffer curve show?,"Tax revenue against the tax rate<br><img src=""laffer.png"">",econ laffer
Supply-side policies shift {{c1::LRAS}} to the {{c2::right}},,econ
```

## Images

- A card shows an image with `<img src="laffer.png">`. The name is matched (ignoring folders and case) against images you added, either in the import or under **Images** on the Cards page.
- Missing images show a yellow "Missing image" box, and the Images panel lists them. Add the file later and the card shows it.
- Images are shrunk to 900 px and stored inside the synced save, with a 2.5 MB cap in total, so they follow you between devices.
- `https://` image links and `data:image/...` URLs also work.
- **Diagrams.** A card can carry an Areté `diagram` (the same `axes`, `logic` or `svg` format as questions, see the "Question format" Brain note or `bank.js`), shown on the back by default or the front with `diagramSide: "front"`.

## Adding cards through the Claude connector

The connector (`supabase/functions/arete-mcp`) has an `add_cards` tool. Claude sends:

```json
{"cards": [
  {"deck": "Economics::Supply side", "subject": "econ", "topic": "Supply-side policies", "type": "basic",
   "front": "Define deregulation", "back": "Removing rules that restrict competition.", "tags": ["econ"]},
  {"deck": "Economics::Supply side", "subject": "econ", "type": "cloze",
   "front": "Supply-side policies shift {{c1::LRAS}} to the {{c2::right}}"},
  {"deck": "Economics::Supply side", "subject": "econ", "type": "scheme",
   "front": "Evaluate cutting income tax (4 marks)", "points": ["Laffer curve: revenue may rise", "Incentive to work", "Time lags", "Inequality"]},
  {"deck": "Economics::Supply side", "type": "basic", "front": "Sketch LRAS shifting right",
   "back": "Output rises, price level falls", "diagram": {"type": "axes", "...": "..."}, "diagramSide": "back"}
]}
```

- Up to 100 cards a call. `subject` and `topic` are optional; with them a card nudges that topic's rating.
- The cards land in the inbox and appear on the next sync, listed under "Claude left in Areté" on the Claude page.
- The same "same front, same deck updates instead of duplicating" rule applies.
- **Changing a front without losing progress:** send the new card with `"replaces": "<old front>"`. The card with the old front in that deck is rewritten in place and keeps its schedule (cloze: numbers still present keep theirs, dropped numbers are deleted, new numbers start new). No leftover card.
- **Deleting a card:** send its deck, subject, topic, type and front with `"delete": true`.
- Cards tagged `delete-me` (old copies from before `replaces` existed) show a "Delete them" button at the top of the Cards tab.
- After pulling this change, redeploy the function (paste `index.ts` again in Supabase and Deploy) so Claude sees `add_cards`.

## Stored data (inside the synced app state)

- `cards[]`: `{ id, nid, deck, mod, sched, type: basic|reverse|cloze|scheme, cloze, front, back, points[], tags[], html, diagram, diagramSide, subjectId, topicId, queue: new|learn|relearn|review|suspended, due (ms; reviews are due from 4am that day), ivl (days), ease (2.5 = 250%), step, reps, lapses, pos, created }`
- `revlog[]`: one entry per answer `{ c: card id, t, g: 0-3, q: queue before, ivl, last, ms }`, kept for 60 days (at most 4000).
- `media{}`: image file name (lower case) to a data URL.
- `cardPrefs`: deck options, or null for Anki's defaults.
- `cardDel{}`: deleted card id to the time it was deleted (60 days). `cardsResetAt`: when the December 2026 reset ran.

Older Areté cards (from before this format) are converted the first time the Cards page loads: cards you had reviewed go to the review queue, untouched ones become new, and the deck is the subject's name.

## Not identical to Anki yet

- One options preset for all decks; limits apply to the deck you click, not to parents and children separately.
- No `.apkg` import or export, no custom note types or card templates, no FSRS.
- New and review cards are interleaved in a simple even spread; sibling burying is not done.
- No image occlusion, audio, or typed-answer cards.
- Stats are a short summary (studied today, 30 day retention, 7 day forecast), not Anki's full graphs.

### Study availability

Cards today includes later learning steps. The Study all button and Home Qualifying advice use the steps available now, including the configured learn-ahead window. The day rolls over at 04:00 local time even when clocks change. Random review interval variation stays within separate Hard, Good and Easy ranges, subject to the configured minimum and maximum. Existing due dates are unchanged.
