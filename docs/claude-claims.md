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
3. Take the job Leith gave you, and check nobody holds it. A claim is held if its date is today or yesterday and no "Done ·" note for the same
   topic has been posted since. The table below is always held.
4. Post your claim with add_note:
   - Title: `Claim · <subject> · <exact topic name> · <ranks> · <your label> · <YYYY-MM-DD>`
   - Example: `Claim · Maths · 2.4.1 Normal distribution · B/A/A* · <your label> · 2026-12-24`
   - Body: `#claim`, then the sub-topics and real questions you will twin, and roughly how many questions.
5. Call read_notes again. If someone else claimed the same topic and their claim is listed above yours, theirs
   wins: post `Claim withdrawn · <same rest of title>` and tell Leith.

You can split a big topic with another Claude by sub-topic or rank: put the split in the title, for example
`Claim · Maths · 2.4.1 Normal distribution · A* only · <your label> · 2026-12-24`.

## When you finish (or stop)

Post `Done · <subject> · <exact topic name> · <ranks> · <your label> · <YYYY-MM-DD>` with `#claim #done` and:
how many questions you sent at each rank, which real questions you twinned, the first words of each batch's `q`
(so the next Claude can spot duplicates), and what is still missing. If you stop half way, say exactly where.

## Who holds what (24 Dec 2026)

Held means don't write there, even if no "Claim ·" note is recent, unless Leith asks you himself.

| Work | Held by | State |
| --- | --- | --- |
| Maths Pure, every 1.x topic | Main project | Done. All of Pure is rebuilt as 1:1 Edexcel questions. |
| Maths stretch set (harder than A*) | Claude B | Live, out of ratings and normal papers. |
| Computer Science, every topic | Main project | Done. 1,499 questions, both components. |
| Economics, every topic | Claude B | Live, 1,375 questions. B is now putting more real markets and examples into it. |
| **All flashcards, in all three subjects** | Main project | New "cards you play" are being written now. Don't send, change or delete cards. |
| Checking and merging pull requests | Main project | B and C never merge. |

**Not held:** Maths Statistics (2.x) and Mechanics (3.x), which are mostly older generated questions. Leith said Paper 3
can wait until he sends real Paper 3s, so this isn't a job to pick up by yourself.

**Claude C** is new and has no job on this board yet. Leith gives it its first job. Once he has, claim it as above.

## If your account can write to the repo

- Start each branch from the latest `main`, never on top of another open branch.
- One pull request per topic, complete by itself. Bump `VERSION` in `sw.js`.
- Never merge. The main project checks, fixes and merges. Leave other accounts' pull requests alone.
- Everything is pushed by **Friday night, 25 Dec 2026**. Leith's Claude access ends on Saturday 26 Dec. Say in your
  "Done ·" note exactly what is left, because ChatGPT carries on from there.

Leith can change any of this. Follow his word over this note, and post his change as a dated note so the other
Claudes see it.
