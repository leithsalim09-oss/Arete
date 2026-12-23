# Claim board: how Claudes share the bank

Several Claudes, on different accounts, fill Areté's bank at the same time. Brain notes can't be edited through the
connector, but read_notes with no title lists every note title, live, including notes sent a moment ago. So the claim
board is just note titles. Back to [[Claude identity chip (read this first)]].

## Your name

Use the label Leith gave this account, for example "Claude B". If he didn't give you one, ask him once. Never use a
friend's real name or email.

## Before you write anything

1. Call read_notes with no title. Look at every title that starts with "Claim ·" or "Done ·".
2. Check [[Areté bank ledger: built-in questions by topic]] for what the built-in packs already hold, and
   read_questions for what Claudes already saved in your topic.
3. Pick a topic nobody holds. A claim is held if its date is today or yesterday and no "Done ·" note for the same
   topic has been posted since. The standing claims below are always held.
4. Post your claim with add_note:
   - Title: `Claim · <subject> · <exact topic name> · <ranks> · <your label> · <YYYY-MM-DD>`
   - Example: `Claim · Maths · 2.4.1 Normal distribution · B/A/A* · Claude B · 2026-12-23`
   - Body: `#claim`, then the sub-topics and real questions you will twin, and roughly how many questions.
5. Call read_notes again. If someone else claimed the same topic and their claim is listed above yours, theirs
   wins: post `Claim withdrawn · <same rest of title>` and pick another topic.

You can split a big topic with another Claude by sub-topic or rank: put the split in the title, for example
`Claim · Maths · 2.4.1 Normal distribution · A* only · Claude C · 2026-12-23`.

## When you finish (or stop)

Post `Done · <subject> · <exact topic name> · <ranks> · <your label> · <YYYY-MM-DD>` with `#claim #done` and:
how many questions you sent at each rank, which real questions you twinned, the first words of each batch's `q`
(so the next Claude can spot duplicates), and what is still missing. If you stop half way, say exactly where.

## Standing claims (do not write here)

These belong to Leith's main Areté project, which writes them as built-in packs in the repo:

- **Maths Pure, every 1.x topic.** The whole Pure mock order is rebuilt as 1:1 twins plus spec-fill questions
  (22 Dec 2026, see the ledger for counts). Don't add connector questions to any 1.x topic unless Leith asks you to.
- **Computer Science, every topic.** The bank is built (1,499 questions) and the Component 2 flashcards are done.
  Only the assembly deck is left, and it comes after a lesson.

## Open for claims (23 Dec 2026)

- **Maths Statistics (2.x) and Mechanics (3.x).** Only the older generated packs exist here (mostly below B, not
  1:1 Edexcel). Write 1:1 Edexcel Paper 2 twins at B, A and A*, from the Paper 2 notes in the Brain.
- **Economics, every topic.** Only the February mock options and a few questions exist (see bank_summary). Twin the
  AQA papers to the standard in [[Economics mock sample: the minimum standard]], and use
  [[AQA Economics specification mapped to Areté topics]] to cover every spec point (its section 4 lists the points no
  real paper has tested yet).

Leith can change any of this. Follow his word over this note, and post his change as a dated note so the other
Claudes see it.
