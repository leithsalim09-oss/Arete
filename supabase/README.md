# The Areté connector

This lets Claude (claude.ai) read your ratings and Brain, and leave questions and notes in Areté.
Claude never edits your app data directly. It drops items in an inbox table, and the app imports them after its next sync using the same checks as a normal paste.

You need the Supabase project you already use for cloud sync, and a Claude account that has custom connectors (Settings, Connectors).

## 1. Make the inbox table
Supabase dashboard, SQL Editor, New query. Paste the whole of `supabase/inbox.sql`, then Run.

## 2. Find your user id
Dashboard, Authentication, Users. Copy the User UID for your account (the one you sign in to Areté with).

## 3. Make up a secret
Any long random string, at least 32 characters. For example, in a terminal: `openssl rand -hex 24`.
Treat it like a password. It is the only thing that protects the connector, because the address contains it.

## 4. Deploy the function
Dashboard, Edge Functions, Deploy a new function, Via Editor. Name it `arete-mcp`.
Paste the whole of `supabase/functions/arete-mcp/index.ts`, then Deploy.
Open the function's settings and turn **Verify JWT** off (Claude cannot send a Supabase login; the secret in the address protects it instead).

## 5. Add the two secrets
Dashboard, Edge Functions, Secrets (or Project Settings, Edge Functions):
- `ARETE_USER_ID` = the User UID from step 2
- `ARETE_TOKEN` = the secret from step 3

## 6. Connect Claude
claude.ai, Settings, Connectors, Add custom connector.
- Name: Areté
- URL: `https://<your project ref>.supabase.co/functions/v1/arete-mcp/<your secret>`

## 7. Try it
Open Areté once so it has synced, then in a new Claude chat:
"Use Areté to look at my Maths topics and add 8 hard exam questions on my weakest one."
The questions show up in Areté, and on the Claude page under "Claude left in Areté", the next time the app syncs (open it, or switch back to it).

## Tools Claude gets
`arete_overview`, `bank_summary`, `read_notes`, `add_questions`, `add_cards` (Anki-style flashcards, see `docs/flashcards.md`), `add_note`, `cards_to_fix` and `fix_card` (`docs/card-fixes.md`).

After pulling a new version of `index.ts`, paste it into the function again and Deploy, or Claude will not see new tools such as `add_cards`.

## What Claude can change
- Questions, notes, lessons and flashcards, as before.
- `mark_revised`: tick a topic, or the parts of it that are done. `set_test_topics`: pick what is on a school test. Areté checks both and does them (`claude-actions.js`), so merge and open the app before deploying the function. The Claude page lists every change.
- `change_today`: put a topic on the Revise list off, for today or until a day, and add or swap in another (`R.change` in `revise.js`).
- `card_progress` only reads: what was answered today, what is due, and what is missed most.
- `change_app`: tick today's share, set a day off, add, move or remove a school test, change or delete a Brain note, and undo.
- `change_progress`: a topic's rating or grade, or its cards' progress. Leith allowed this on 31 December 2026 as long as Claude tells them first, so it needs their yes in `agreed`, says the old and new value, and can be undone. This replaces the limit of 28 December.
- Nothing can change marks or answers already given, or the real exams.

## Keeping it safe
- Anyone who has the address can read your Areté data and add questions to it. Do not share it or put it in the repo.
- To change the secret: set a new `ARETE_TOKEN`, then edit the connector's URL in Claude.
- To switch the connector off: delete the function, or change `ARETE_TOKEN` and do not update Claude.

## Space on every device
Run `supabase/space.sql` once in the SQL Editor. It makes the table Space keeps its pages in, readable only by you. Nothing needs deploying.
