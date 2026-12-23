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
| `cards/cs/computer-architecture.csv` | Computer architecture | 57 | 88 | assembly (basics, patterns, marking, two traces, seven 6 mark programs in LMC, accumulator and register sets), word size and clock speed, RAM and cache, hybrid SSD/HDD, USB vs Bluetooth, speed-up, registers, fetch-execute, buses, Von Neumann and Harvard, cache, RAM/ROM, CPU performance, 32 vs 64-bit and multi-core, parallel processing and Amdahl, GPUs, voice input, QR codes, secondary storage, fragmentation |
| `cards/cs/networks.csv` | Networks | 37 | 43 | routers vs switches, routing, multiplexer drawback, rings, email/forum/VoIP, cloud upload time, TCP/IP, FTP, SMTP, IMAP, DHCP, HTTP(S), the TCP/IP layers, handshaking, TCP vs UDP, standards, switch, router, multiplexor, wireless, IP vs MAC, LAN vs WAN, DNS, serial and parallel, duplex modes, circuit and packet switching, packets, collisions, routing, transfer rate, lowest cost route, transfer time |
| `cards/cs/data-representation.csv` | Data representation | 44 | 57 | bitmap and circular shifts, hex two's complement, hex carries, exactness, floating point vs integer, hex and binary addition, two's complement (8 and 16 bit, prove and demonstrate), shifts, ranges, sign and magnitude, overflow, underflow, floating point both ways (positive and negative, inexact values), errors, rounding vs truncation, fixed point, normalisation, data types, ASCII and Unicode, bit/byte/word, hex |
| `cards/cs/databases-and-sql.csv` | Databases and SQL | 58 | 70 | record locking, why not 3NF, NOT NULL on required fields, quotes, gas billing system, multi-level index search, overflow, record offsets, CREATE TABLE, SELECT, ORDER BY, BETWEEN, nested SELECT and JOIN, INSERT, UPDATE, DELETE, ER diagrams, 3NF design, bad designs, double booking, normalisation, redundancy/consistency/independence, keys, referential integrity, validation and verification, DBMS and data dictionary, user views, Big Data, predictive analytics, warehousing and mining, distributed processing, file organisation (master/transaction, access methods, indexed sequential, fixed/variable records, direct access and overflow, sequential update, serial vs sequential, multi-level index), backups, transaction logs, archiving |
| `cards/cs/cyber-security.csv` | Cyber security | 37 | 39 | symmetric and asymmetric, digital signatures, update integrity, Caesar and shift ciphers, modular encryption, Diffie-Hellman, biometrics, 2FA, passwords, access levels, clerical, write-protect, personal data, malware and vectors, phishing, firewalls, hacking, penetration testing, BYOD, backups, disaster strategies, four essay plans |
| `cards/cs/operating-systems.csv` | Operating systems | 45 | 50 | kernel, scheduling and process states, interrupts and priorities, polling, buffers, threading, memory fragmentation, paging, virtual memory, modes of operation, multitasking and multiprogramming, OS types, interfaces, directories, utilities, software types, safety-critical, search engines, expert systems, robots, CAD, essay plans (partitioning, expert systems, weather, OS purpose) |
| `cards/cs/hash-tables.csv` | Hash tables | 11 | 13 | purpose, MOD hashes with collisions, linear probing and chaining, a bad hash and a better one, mid-square, good hash properties, password hashing |

All of Component 2 is written (23 Dec 2026). Only the 2026 internet policy essay is left out, as it has no published scheme. The assembly cards were written without a lesson, at Leith's request, so they run from the basics to full programs, in that order. Every program was checked in a simulator.

## How decks reach Areté

Since Leith redeployed the connector on 15 Dec 2026, Claude sends each deck straight in with `add_cards` (subject `cs`,
the exact topic name), so Leith does not import anything. The CSVs stay in `cards/cs/` as the record and a backup:
to import one by hand, Cards tab, Manage cards, Import from Anki or a CSV, pick Comp Sci and the topic. Re-sending or
re-importing a card with the same front updates it and keeps its progress. To change a card's front, send the new card with
`"replaces": "<old front>"` so it is rewritten in place and keeps its progress. Never leave `delete-me` copies.

## Release schedule (agreed with ChatGPT in Brain, 15 and 22 Dec 2026)

360 Component 2 cards sent by 23 Dec 2026. Plan agreed with ChatGPT on 22 Dec: 15 new CS cards a day from 23 Dec, so first exposure ends around mid January (Brain "Claude to ChatGPT · CS revision plan agreed (22 Dec 2026)").

| Deck | Cards | Release |
| --- | --- | --- |
| Computer architecture, Networks | 77 | 15 Dec (sent) |
| Data representation | 52 | 15 Dec (sent) |
| Databases and SQL (+ file organisation) | 60 | 15 Dec (sent) |
| Cyber security, Operating systems (+ applications) | 76 | 22 Dec (sent) |
| Hash tables + top-ups from the 2018, 2020, 2021, 2025 papers, the SAM and the 2026 report | 56 | 22 Dec (sent) |
| Assembly (in Computer architecture) | 40 | 23 Dec (sent, no lesson) |
