# Flashcards (the Cards page)

Areté's flashcards work like Anki. Open them from Home ("Cards due") or go to `#/cards`.
The code is in `flashcards.js` (scheduler, import, rendering) and `flashcards-ui.js` (pages).

## How studying works

- **Decks.** Every card is in a deck. `::` makes subdecks, e.g. `Economics::Supply side`. Tapping a deck studies it and its subdecks.
- **Three queues**, shown as three numbers like Anki: **new** (blue), **learning** (red), **to review** (green).
- **Daily limits** per deck you study: 20 new cards and 200 reviews a day by default. Days roll over at 4am, like Anki.
- **Order.** Learning cards that are due come first. Reviews and new cards are then mixed, with new cards spread evenly through the reviews. When nothing else is left, a learning card due in the next 20 minutes is shown early (Anki's "learn ahead limit").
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
- After pulling this change, redeploy the function (paste `index.ts` again in Supabase and Deploy) so Claude sees `add_cards`.

## Stored data (inside the synced app state)

- `cards[]`: `{ id, nid, deck, type: basic|reverse|cloze|scheme, cloze, front, back, points[], tags[], html, diagram, diagramSide, subjectId, topicId, queue: new|learn|relearn|review|suspended, due (ms; reviews are due from 4am that day), ivl (days), ease (2.5 = 250%), step, reps, lapses, pos, created }`
- `revlog[]`: one entry per answer `{ c: card id, t, g: 0-3, q: queue before, ivl, last, ms }`, kept for 60 days (at most 4000).
- `media{}`: image file name (lower case) to a data URL.
- `cardPrefs`: deck options, or null for Anki's defaults.

Older Areté cards (from before this format) are converted the first time the Cards page loads: cards you had reviewed go to the review queue, untouched ones become new, and the deck is the subject's name.

## Not identical to Anki yet

- One options preset for all decks; limits apply to the deck you click, not to parents and children separately.
- No `.apkg` import or export, no custom note types or card templates, no FSRS.
- New and review cards are interleaved in a simple even spread; sibling burying is not done.
- No image occlusion, audio, or typed-answer cards.
- Stats are a short summary (studied today, 30 day retention, 7 day forecast), not Anki's full graphs.
