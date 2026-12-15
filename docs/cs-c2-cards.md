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

**The most important rule (Leith, 15 Dec 2026): a card holds exactly what earns full marks, no less and no more.**
No brackets, no "or" alternatives, no "e.g." asides, no "any 3 of", no NOT notes and no extra explanation on the back.
Every point on a card is something to memorise. Where the real scheme accepts several answers, the card picks the ones
to learn, as many as the marks need, and lists only those. An example that earns a mark is written as its own point
("Example: a walkie-talkie"). Cloze cards have no back text. Brackets are only allowed where they are part of the
answer itself: SQL, maths and table notation such as `LESSON (LessonID [P], StudentID [F])`.

1. Front: the question worded like Eduqas (command word, stem, context where the real paper has one) and the marks in
   brackets, e.g. `Describe the process of handshaking between two devices. [4]`. Mark-splitting rules the scheme
   would state ("1 for naming, 1 for the role", "up to 4 on either side") go in italics under the question.
2. **One mark point per mark**, so the points you tick add up to your mark.
3. Mark points use the real schemes' wording (from `docs/papers/cs/c2-*.md`), choosing answers the scheme credits.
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
| `cards/cs/networks.csv` | Networks | 31 | 37 | TCP/IP, FTP, SMTP, IMAP, DHCP, HTTP(S), the TCP/IP layers, handshaking, TCP vs UDP, standards, switch, router, multiplexor, wireless, IP vs MAC, LAN vs WAN, DNS, serial and parallel, duplex modes, circuit and packet switching, packets, collisions, routing, transfer rate, lowest cost route, transfer time |
| `cards/cs/data-representation.csv` | Data representation | 39 | 52 | hex and binary addition, two's complement (8 and 16 bit, prove and demonstrate), shifts, ranges, sign and magnitude, overflow, underflow, floating point both ways (positive and negative, inexact values), errors, rounding vs truncation, fixed point, normalisation, data types, ASCII and Unicode, bit/byte/word, hex |
| `cards/cs/databases-and-sql.csv` | Databases and SQL | 49 | 60 | CREATE TABLE, SELECT, ORDER BY, BETWEEN, nested SELECT and JOIN, INSERT, UPDATE, DELETE, ER diagrams, 3NF design, bad designs, double booking, normalisation, redundancy/consistency/independence, keys, referential integrity, validation and verification, DBMS and data dictionary, user views, Big Data, predictive analytics, warehousing and mining, distributed processing, file organisation (master/transaction, access methods, indexed sequential, fixed/variable records, direct access and overflow, sequential update, serial vs sequential, multi-level index), backups, transaction logs, archiving |

Not yet written: assembly programs (to be taught first), Operating systems (with applications such as expert systems), Hash
tables and Cyber security.

## How decks reach Areté

Since Leith redeployed the connector on 15 Dec 2026, Claude sends each deck straight in with `add_cards` (subject `cs`,
the exact topic name), so Leith does not import anything. The CSVs stay in `cards/cs/` as the record and a backup:
to import one by hand, Cards tab, Manage cards, Import from Anki or a CSV, pick Comp Sci and the topic. Re-sending or
re-importing a card with the same front updates it and keeps its progress. To change a card's front, send the new card with
`"replaces": "<old front>"` so it is rewritten in place and keeps its progress. Never leave `delete-me` copies.

## Release schedule (agreed with ChatGPT in Brain, 15 Dec 2026)

About 277 Component 2 cards in all. Pace: 15 new CS cards a day (up to 5 Econ) until first exposure is done, around
3 Jan, a month before the 11 Feb mock.

| Deck | Cards | Release |
| --- | --- | --- |
| Computer architecture, Networks | 77 | 15 Dec (sent) |
| Data representation | 52 | 15 Dec (sent) |
| Databases and SQL (+ file organisation) | 60 | 15 Dec (sent) |
| Operating systems (+ applications) | about 40 | 21 Dec |
| Cyber security, Hash tables | about 45 | 23 Dec |
| Assembly (in Computer architecture) | about 20 | 28 Dec, after a lesson |
