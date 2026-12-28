# Comp Sci question bank (Eduqas Component 2 first)

Built-in pack `packs-cs.js`, made by `python3 tools/csbank/gen.py` (standard library only, about a minute). Started
22 Dec 2026 when Leith asked for dedicated CS exam questions like the Maths bank. Component 2 comes first because his
mock on 11 Feb 2027 is Component 2; Component 1 follows.

## What "twin" means here (Leith, 22 Dec 2026)

Twins are **not** about having a copy of every question ever set. The aim is that **the whole spec is covered**,
written in the Eduqas style 1:1: the same command words, structure, part marks and mark scheme style as the real
papers. Real papers change slightly from year to year, so each question copies a real *shape* with a new context and
new numbers, and spec points never examined borrow the nearest real shape. `source` names the shape copied.

## Papers kept unseen

The revision plan agreed on 22 Dec has Leith sit these Component 2 papers cold: **2017** (9 Jan), **2018** (16 Jan),
**2022** (23 Jan), **2024** (30 Jan) and **June 2025** (6 Feb). The bank never copies their questions or data. Twins
name the other papers (2019, Oct 2020, Oct 2021, 2023, SAM) where the same shape exists, and every numeric value used on
any real paper is excluded from the generators (`REAL` in `t_datarep.py`).

Component 1 has no agreed timed-paper plan yet, so only **June 2025 C1** (the newest) is held back. Component 1 twins
name 2017 to 2024 shapes but always with new contexts and data.

## How answers are checked

- **SQL**: every scenario's two tables are loaded into SQLite, every model answer is run on them, and the rows it
  returns are written into the explanation ("On the sample data this outputs ..."). CREATE TABLE and INSERT answers
  are run too. A sub query's JOIN alternative must return the same rows. An ambiguous column found this way
  (`VolunteerID` in a join) was fixed in the scenario.
- **Number representation**: every bit pattern, exponent, value and error is computed with exact fractions;
  floating point answers are decoded back and compared.
- **Hashing**: totals, MOD results and squares are computed; MOD questions are searched until the two keys collide,
  as on 2023 Q6.
- **Describe and explain items** are written by hand from the real schemes' wording.

## Mark schemes

One `"1"` row per mark point, like Eduqas. Where the real scheme says "award one mark for each of the following, up
to a maximum of N", a 0 mark note row says so, the first N points are `"1"` and the rest are `"ALT 1"`. The app shows
`ALT 1` rows as 1 mark rows but leaves them out of the total, and caps each part at its own total (`A.earned` in
`quali2.js`), so any N ticks give full marks. Model answers, accepted alternatives and "do not accept" notes are 0
mark rows. Sub-part labels like `b(i)` are stored as `b) (i` so the app prints "(b) (i)".

## Display

Comp Sci text is shown as plain text (`A.questionMath` in `question-math.js` skips maths typesetting for `cs`), so
`SELECT *` keeps its star and `12-bit` its hyphen. Tables (SQL data, character codes) are black-on-white SVG
figures made by `core.svg_tables`.

## What is in it (22 Dec 2026)

### Component 2 (887 questions)

| Topic | Questions | Exam style | Skill | What |
| --- | --- | --- | --- | --- |
| Databases and SQL | 318 | 77 | 241 | 16 two-table SQL scenarios: 24 ten-mark SQL blocks (shapes of Oct 2021 Q4, Oct 2020 Q4, 2023 Q7, 2019 Q9, SAM Q3) and 192 one-clause drills; 16 ER + 3NF scenarios (Oct 2021 Q2, 2019 Q10, 2023 Q3, SAM Q10 shapes) and 4 flat tables to normalise (Oct 2020 Q2); database concepts, Big Data and analytics, record locking and double booking, and file organisation (fixed/variable records, master and transaction files, sequential update, sequential vs indexed sequential, random access, multi-level index, reorganisation, backups, generations, logs, archiving) |
| Data representation | 157 | 49 | 108 | 16 thirteen-mark number blocks (2023 Q8, Oct 2021 Q10), the inexact value with absolute and relative errors (2019 Q2), 12/8 conversions (Oct 2020 Q7), SAM Q1 blocks; drills for hex addition, two's complement, arithmetic shifts, overflow, floating point both ways (12/4, 10/6, 12/8, 16/4, 8/4 incl. negative exponents), normalising, sign and magnitude, conversions; theory (hex, FP vs integer, bit split, exactness, overflow and underflow, truncation vs rounding, ASCII and Unicode, data types) |
| Hash tables | 66 | 54 | 12 | second set in `t_hash2.py` (24 multi-part and banded questions: tables built by probing, a second step and chaining, deletion, re-hashing, overflow blocks, folding, weighted codes, choosing a modulus, comparing algorithms, salts, duplicate files, checksums, pseudo-code to trace, correct and write); first set: MOD of character code totals with a collision (2023 Q6), a MOD 1000 hash that ignores the varying digits (Oct 2020 Q10), mid-square vs last two digits (SAM Q4), collisions, good hash functions, password and file hashes |
| Networks | 93 | 60 | 33 | second set in `t_net2.py` (23 multi-part and banded questions: a failed link and the new route, a routing table, packet overheads, compression, streaming and VoIP sums, multiplexing, TCP after a lost packet, the four layers, DNS, switches and routers, bus to star, switching, peer-to-peer, intranets); first set: routing graphs with link speeds (cost = 1000 / speed, cheapest path; 2023 Q11, Oct 2020 Q5), transfer time drills, cloud upload (Oct 2021 Q11), network components (2019 Q4), protocols and layers, circuit vs packet switching, transmission modes, network uses |
| Operating systems | 86 | 54 | 32 | second set in `t_os2.py` (27 multi-part and banded questions: round robin and interrupt timelines worked out by code, states, starvation, threads, virtual memory, partition sums, modes, spooling, interfaces, safety-critical systems); first set: interrupts and priorities, scheduling, memory management (paging, segmentation, virtual memory), utilities, translators, user interfaces, banded essays (2023 Q12, Oct 2020 Q13); includes applications (expert systems, simulation, data logging) because the app has no applications topic |
| Cyber security | 79 | 62 | 17 | second set in `t_sec2.py` (25 multi-part and banded questions: choosing the right key, Diffie-Hellman and what an attacker sees, HTTPS, breaking a Caesar cipher, Vernam, transposition, key counts, signatures, malware from its behaviour, DDoS, SQL injection run on SQLite, firewall rules, PIN times, backups, rollback, clerical procedures); first set: RSA with small numbers (Oct 2020 Q11), Diffie-Hellman key exchange (2026 Q9), Caesar cipher drills and a Caesar function trace with code (2023 Q9), XOR (Vernam) drills, threats and protection, banded essays (2019 Q13, Oct 2021 Q12, SAM Q11) |
| Computer architecture | 89 | 75 | 14 | second set in `t_arch2.py` (22 multi-part and banded questions: six programs to write, one to trace and one to correct, all run on `asm.py`; fetch-execute with the buses, register contents, cache read times, bus widths, choosing a processor, Amdahl worked backwards, communication costs, dependencies, RFID, storage and embedded memory); first set: 6 mark assembly programs in four instruction sets (2020 Q3 accumulator with immediate values, 2019 Q5 memory addresses, Oct 2021 Q3 LMC style, 2026 Q4 registers, 2023 Q4 loops), every model program run on a small simulator (`tools/csbank/asm.py`) with tests; trace drills; fetch-execute (2019 Q1), XOR trace (SAM Q2), Amdahl (Oct 2020 Q8), speed-up tables (Oct 2021 Q7), parallel statements (SAM Q5), buses, memory and storage |


### Component 1 (added 22 Dec 2026, 733 questions)

June 2025 C1 is kept unseen for a timed paper, like the C2 unseen papers: nothing twins it. Listings are Eduqas board
pseudocode (`docs/cs-replication.md` section 4) and every one is run by `tools/csbank/pseudo.py` (it turns board
pseudocode into Python) on test data before it goes into a question or a scheme.

| Topic | Questions | What |
| --- | --- | --- |
| Boolean logic | 113 | 38 simplifications with every step named and checked by truth table (2019 Q3, Oct 2020 Q2, Oct 2021 Q4, 2022 Q2, 2023 Q2, 2024 Q5 shapes, as 5 + 5 style pairs and single drills); truth table proofs, true and false rules (Oct 2020 Q4, 2023 Q4); gate expressions for all inputs (2017 Q7); complete the table (2018 Q1) |
| Complexity and Big O | 87 | 9 algorithm types (linear, queue and binary search, one-pass stats, bubble and flagged sorts, duplicate pairs, n by n grid, triple loop) in several contexts with the 5 + 2 + 4 split; graphs to identify (2018); growth rate theory |
| Programming fundamentals | 81 | 22 BNF codes (5 to 8 rules, each model BNF parsed against valid and invalid examples) with syntax diagram parts and "which are valid" drills; DIV and MOD with a MOD algorithm (2022 Q6); language levels, natural language ambiguity, self-documenting code, paradigms; 2 essays |
| Sorting / Searching algorithms | 43 / 17 | write bubble, insertion, quicksort and merge sort (integer and string, ascending and descending) and binary and linear search, each model run on test arrays; pass-by-pass sort traces and binary search traces |
| Algorithms | 15 | calculations with a loop, selection and accumulators (2018, 2024 Q8), rogue values and input validation |
| Trees | 53 | build, add, traverse (2017 Q11, 2018 Q11), 2D array form and delete (2019 Q13), traversal drills on drawn trees |
| Stacks and queues, Linked lists | 22, 16 | describe plus push/pop and dequeue algorithms (run), queue in an array, computed operation traces, linked list add and delete (Oct 2021 Q1) |
| Graph and path algorithms | 14 | adjacency matrix, draw the network, shortest path and cost (2018 Q6, Dijkstra checked, unique cheapest route) |
| Procedural programming, Recursion, OOP | 12, 56, 73 | lifetime, scope and parameters on a small maths function (2019 Q5, 2022 Q4); 14 recursive functions with traces, call lists and stack depth taken from runs, iterative rewrites (run); 18 class contexts: class definitions, inheritance and polymorphism, terms |
| Testing and debugging | 25 | dry run test data with ranges found by running the algorithm (Oct 2020 Q11), trace tables recorded by running, error types, testing types |
| Software development | 30 | token tables (2018 Q13), compilation stages, maintenance, feasibility, Agile and Waterfall, evaluation, tools, version control, decomposition, changeover, 12 mark essays |
| Legal and ethical issues | 50 | 16 "which law applies" scenarios (CMA, DPA, FOI, CDPA, IPA/RIPA) single and paired, legislation, rights, codes of conduct, social, cultural and environmental change, AI, facial recognition and driverless car ethics, 12 mark essays (bands 10-12 / 5-9 / 1-4) |
| Data representation | 25 | masking and XOR worked examples (2017 Q7, 2019 Q7), compression and run-length encoding (2023 Q9) |

Ratings use the Component 2 scale in `docs/cs-c2-replication.md` section 5 (B 1550 to 1690, A 1700 to 1890, A* 1900+).

## The second Component 2 set (24 and 25 December 2026)

Leith asked for more exam-style questions on the five mock topics that are mostly describe and explain. Each topic has
its own module, `tools/csbank/t_<topic>2.py`, which `gen.py` finds by name, and shares the helpers in `more.py`. Almost
every question is multi-part in a real context. Schemes add "do not accept" notes where the examiner reports say marks
are lost, and banded essays print the three bands above the indicative content. Every question carries a `why` in the
code: the evidence for its rank. The build fails without one.

Checked and merged on 25 December 2026: 121 questions. A pipelining question was left out because neither the spec nor
any paper, mark scheme or examiner report held names it. Rank rule applied to the set: banded essays and full assembly programs are
A*; a longer run of routine arithmetic (routing tables, probing, Amdahl with a cost added) stays at A.

## Still to do (order agreed in "Make CS Paper 2 flashcards")

Both components are covered (1,744 questions). The thin topics were topped up in `t_thin.py`. The connector's `bank_summary` and `arete_overview` count pack questions too (`packCounts`, `docs/data-format.md`).

## Second check and rewording (25 Dec 2026)

- `python3 tools/csbank/check.py` reads the built pack the way the app does and works the answers out again from the
  printed text and figures: SQL on SQLite, assembly, binary and floating point, hashing, lowest cost routes, transfer
  times, ciphers and Amdahl. Run it after every `gen.py`; it must say 0 problems.
- Rewording a question: edit the module, run `python3 tools/csbank/reword.py`, then `gen.py`. The first writes
  `kept_ids.json`, so the reworded question keeps its old id and the progress made on it.
- "Describe three ..." schemes use `named()` in `core.py`, which gives the name and the description a row each.

Added the same day, for Component 2 (each has a `why`):

- `t_datarep2.py` (46): negative numbers in floating point both ways, normalising a negative mantissa, adding in
  hexadecimal, signed overflow, multiplying with shifts and adds, the three kinds of shift, comparing formats, and
  programs that go wrong because of how numbers are stored.
- `t_sql2.py` (13): the commands in the specification's Note 4 that no question used before (OR, <>, GROUP BY,
  parentheses), three tables, NOT IN, queries to correct or read, second normal form and anomalies.
- `t_files2.py` (6): file organisation and shared data as calculations (record position, reads for each kind of
  search, recovery from a transaction log, the lost update).

Component 1 (same day):

- `check_c1.py`, called by `check.py`, works the Component 1 answers out again from the printed question: Boolean steps
  and tables, BNF, trees, stacks and queues, linked lists, routes, sort and search traces, trace tables, recursion,
  token streams, model algorithms, and Big O by counting the lines that run as n doubles. Prose points cannot be
  checked by script: they were read.
- `t_c1prog2.py` (32): arrays of up to three dimensions, records, choosing a structure, stacks at work, new algorithms to
  write, faulty ones to dry run and mend, Boolean logic from a context, growth rates with numbers, compression measures.
  Every listing and model answer is run by `pseudo.py` when the pack is built.
- `t_c1theory2.py` (27): lines of the specification with little or nothing in the bank before (standardisation, visual
  and mark-up languages, real-time systems, design review, spoken input, backups with sizes, symbol tables,
  optimisation, errors by stage), each in a context, and the topics with the lowest marks in the June 2026 report.
- Before adding to either component, compare the draft with the `goodbye/` papers and the papers kept unseen, and never
  repeat them.

## Filling every grade (26 Dec 2026)

Leith asked for plenty of different questions at every grade a topic really reaches. New modules, each question with a
`why` and compared with the unseen and `goodbye/` papers:

- `t_feb_top2.py` (41): the February topics that were light on A* (databases, hashing, security, operating systems,
  networks). Update and rehash algorithms, page swapping, priority timelines, partitions, double buffering, a man in the
  middle of Diffie-Hellman, signing then encrypting, packets and acknowledgements.
- `t_c1_structs2.py` (57): linked lists in arrays, arrays and records, procedures and parameters, graphs and shortest paths.
- `t_c1_algos2.py` (66): algorithms, searching, sorting, stacks and queues, testing.
- `t_c1_theory2.py` (48): trees, recursion, Big O and objects, in kinds the bank did not have.
- `t_feb_more2.py` (60): second February round, aimed at the items with the lowest facility (TCP handshake, multiplexing,
  scheduling, virtual memory, distributed data, precedence in SQL conditions, reading a log).
- `t_c1_society2.py` (31): software development, legal and ethical issues, programming fundamentals, Boolean laws.
- `t_c1_more2.py` (77): second round for the Component 1 topics that were still thin at A and A*.
- `t_c1_first2.py` (37): exam-style questions at B for recursion, searching, sorting, objects, Big O, stacks and trees, whose
  easy questions had been short drills (the grade pages use exam-style questions only), and legal scenarios at A.
- `runs.py`: shared helpers. `out` runs a listing with `pseudo.py` and returns its output, so that every trace, model
  answer and "state the output" is asserted when the bank is built.

Total after this: 2,161 questions (417 new). The tables above are from 25 December. The app prints its own line numbers
beside `code`, so never put numbers in the listing.

### More questions for back-to-back papers (27 Dec 2026)

The paper picker was asked for eight 40 mark papers in a row on every topic at every grade
(`node tools/checks/paper-supply.cjs`). Most Component 1 topics ran out of questions at the grade after one or two papers,
so 301 were added, all exam style and every one a new kind:

- `t_race_b1_2.py`, `t_race_b2_2.py`, `t_race_b3_2.py`, `t_race_b4_2.py`: grade B, short questions in several parts.
- `t_race_a1_2.py`, `t_race_a2_2.py`: grades A and A* for the thirteen thinnest topics, with full algorithms and essays.
- `t_race_s1_2.py`, `t_race_s2_2.py`: grade A* only, so that several S papers in a row on one topic repeat nothing.

- `t_race_b5_2.py`: grade B again, 79 questions for 13 topics that ran short once papers stopped going above the grade being
  worked towards (now 2,606 questions in total).

`kit()` in `t_race_b1_2.py` is the shortest way to write one: marks and points in one string, split by `|`.
Total now: 2,527 questions. No wording was found in common with the unseen papers or with real papers (six words in a row,
beyond stock phrases).

### How high the real exam goes

Marks come from the examiner reports (`docs/cs-examiner-reports.md`): under 35% is A*, 35 to 60% is A, over 60% is B. A full
algorithm (7 to 9 marks) and a banded essay are A* on any topic.

| Topic | Hardest real evidence | Top grade |
| --- | --- | --- |
| Boolean logic | simplification 52 to 67%, truth tables 81 to 82% | **A** (`A.TOPIC_CAP_CS` in `grades.js`) |
| Trees | build and delete 90%+, pointer arrays 44%, algorithms on the arrays | A*, only through algorithms and recursion |
| Graph and path algorithms | route items 86%, no hard item yet | A*, only through written algorithms and essays. Our reading of the spec, not proved by a paper |
| Data representation | 73 to 95%, floating point limits and errors lower | A*, only on floating point |
| Networks | TCP/IP 27%, multiplexer 23 to 31% | A* |
| Operating systems | virtual memory 24%, scheduling 27%, partitions 30% | A* |
| Databases and files | double booking 17%, distributed 21%, random access 29% | A* |
| Cyber security | symmetric against asymmetric 17%, Diffie-Hellman process 35% | A* |
| Algorithms, searching, sorting, linked lists, stacks, data structures, testing | full algorithms 42 to 76% | A* for a full algorithm |
| Procedures and recursion | scope and lifetime 33% | A* |
| Objects, fundamentals, Big O | procedural against objects 37%, high-level in real time 37%, Big O 42 to 54% | A mostly, A* for essays and unseen kinds |
| Software development, legal | version management 26%, documentation 35%, legislation 33%, essays 29 to 44% | A* |

No Comp Sci paper sets an S. The S rung in the app is the hardest half of a topic's A* questions.

## Types taken from real papers (28 Dec 2026)

Listed with the real question each follows in `docs/mock-bank/real-layouts.md`.

## Adding more

Write a `t_<area>.py` module with a `register(B)` function, add it to `MODULES` in `gen.py`, run it, bump `VERSION`
in `sw.js`, and add the module to the table above. Keep ids stable: `gen.py` keeps the id an older pack gave the same
question text.
