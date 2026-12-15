# Comp Sci Component 2 flashcards: the format

How Areté's flashcards for Eduqas Component 2 (A500U20-1, Leith's February 2027 mock) are written. Agreed with Leith
on 15 December 2026. The decks are CSV files in `cards/cs/`, one per app topic, imported into Areté (see the end).
Read this file and `docs/cs-c2-replication.md` before writing more Component 2 cards.

## What Leith chose

- **Exam cards are the base.** Each card is an exam-style question with its mark scheme: a `scheme` card, the
  question on the front and the mark points to tick. Some twin real Eduqas questions (tagged `twin-2023-c2-q11`), but
  most are new 1:1 Eduqas-style questions written for spec points that the past papers never asked: the exam can test
  anything on the spec, so learning only past questions is not enough. Spec list: `docs/cs-c2-replication.md`
  section 7.
- **Method cards** (`cloze`) for what is worked out rather than recalled: fetch-execute steps, the transfer time and
  lowest cost route steps, Amdahl run times, later floating point, SQL and assembly.
- **Essay plan cards** (`scheme`) for the 8 to 11 mark banded essays: one card per theme listing the points to
  recall, plus one card on what the top band needs.
- **No bare fact cards** (Leith: "defo not B"). Facts live inside exam cards.

## Rules for an exam card

1. Front: the question worded like Eduqas (command word, stem, context where the real paper has one) and the marks in
   brackets, e.g. `Describe the process of handshaking between two devices. [4]`. Mark-splitting rules the scheme
   would state ("1 for naming, 1 for the role", "up to 4 on either side") go in italics under the question.
2. **One mark point per mark**, so the points you tick add up to your mark. Where the scheme accepts alternatives,
   put them in brackets inside the point ("(or: Accumulator, ...)").
3. Mark points use the real schemes' wording (from `docs/papers/cs/c2-*.md`) and keep their "NOT" rules.
4. Calculations are checked by script, one point per working step, like the real scheme.
5. Questions run from 1 to 9 marks; anything bigger is split into parts (e.g. switch, router and multiplexor are three
   3 mark cards).
6. Tags: `cs c2`, the kind (`exam`, `method`, `essay`), the sub-topic (`registers`, `protocols`...) and the twin if
   there is one.

Grading: tick every point you got. Areté suggests Good when all are ticked, Hard for some, Again for none.

## Decks so far

| File | App topic | Notes | Cards | Covers |
| --- | --- | --- | --- | --- |
| `cards/cs/computer-architecture.csv` | Computer architecture | 29 | 39 | registers, fetch-execute, buses, Von Neumann and Harvard, cache, RAM/ROM, CPU performance, 32 vs 64-bit and multi-core, parallel processing and Amdahl, GPUs, voice input, QR codes, secondary storage, fragmentation |
| `cards/cs/networks.csv` | Networks | 31 | 38 | TCP/IP, FTP, SMTP, IMAP, DHCP, HTTP(S), the TCP/IP layers, handshaking, TCP vs UDP, standards, switch, router, multiplexor, wireless, IP vs MAC, LAN vs WAN, DNS, serial and parallel, duplex modes, circuit and packet switching, packets, collisions, routing, transfer rate, lowest cost route, transfer time |

Not yet written: assembly programs (to be taught first), Data representation, Databases and SQL (with file
organisation as tags, as there is no app topic), Operating systems (with applications such as expert systems), Hash
tables and Cyber security.

## Importing a deck

Cards tab, **Manage cards**, **Import from Anki or a CSV**: choose the CSV, pick subject **Comp Sci** and the topic
named in the table, then import. Picking the topic puts every card in that topic's deck so it counts toward the deck
grade. Re-importing an updated file updates cards with the same front and keeps their progress. (The connector has no
`add_cards` yet, so decks come as files.)
