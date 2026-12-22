# Replicating Eduqas A level Computer Science Component 2 questions 1:1

The master guide for Areté Comp Sci questions that twin real Eduqas (WJEC) A level Computer Science **Component 2:
Computer Architecture, Data, Communication and Applications** (A500U20-1) questions. Leith's February 2027 mock is
this component (`docs/test-area.md`). Built from five papers **with their official mark schemes** (June 2017, 2019,
2022, 2023, 2024), then widened on 22 Dec 2026 with three more (June 2018, Oct 2020, Oct 2021, all with schemes), the
specimen paper (`sam-c2.md`) and eight examiner reports (`docs/cs-examiner-reports.md`, which also lists the June
2026 questions). Section 9 says what the new papers add; the tables in sections 1 to 7 still count the first five.
The evidence, question by question, is in `docs/papers/cs/c2-<year>.md`. Component 1 has its own
guide, `docs/cs-replication.md`.

**Every Component 2 question-writing session reads, in order:** this file, the `docs/papers/cs/c2-*.md` files for its
topics, `docs/mark-schemes.md` and `docs/question-format.md`. Each question names its twin in `source`, written
`"2023 C2 Q8"`, and must pass the checklist at the end. Twin rule as for Maths: same command word, structure, mark
split and kind of data; new context and numbers; never the real context and data (the repo is public). The built-in
bank made from this guide, and the five papers it keeps unseen for Leith's timed practice, are in `docs/cs-bank.md`.

---

## 1. What a real paper is made of

- 100 marks, 2 hours 45 minutes, 12 or 13 questions, all compulsory, answers in a separate booklet. No calculator is
  mentioned; every calculation is designed to be done by hand.
- Parts are 1 to 6 marks; whole questions 4 to 13. Order is mixed (not by difficulty) and the **last question is a
  banded essay** (8 to 11 marks).
- About 45 marks are applied (calculations, SQL, assembly, database design) and 55 are describe/explain.
- 2022 and 2023 thread one business or theme through several questions (a translation agency; leisure and tourism),
  and answers must be applied to it ("in context" marks).

### Items on every paper (5 of 5)

| Item | Marks | Shape |
| --- | --- | --- |
| Number representation block | 10 to 14 | hex to binary and add; two's complement add or prove; floating point to and from (12/4 or 10/6 or 8/4 bit formats); absolute and relative error; shifts |
| SQL | 10 every time | CREATE TABLE (4) + three or four queries (1 to 2 each) on two small tables printed in the paper |
| ER diagram + 3NF design | 7 to 8 | a paragraph scenario; ER diagram (3, one per one-to-many); table design with [P] and [F] (4 to 5) |
| Assembly program | 6 every time | an instruction set given in a table (it changes every year); the algorithm sometimes given in structured English |
| File organisation | 6 to 10 | master/transaction, sequential, indexed sequential, random access, fixed vs variable records, hashing and overflow |
| Operating systems | 6 to 9 | scheduling and process states, interrupts, kernel roles, memory partitioning, modes of operation, utilities |
| Networks | 4 to 9 | protocols (TCP/IP, FTP, UDP), handshaking, switch/router/multiplexor, standards, lowest cost route and transfer time |
| Banded essay | 8 to 11 | last question, an application or security theme |

### Rotating (out of 5)

| Appears | Topic | Examples |
| --- | --- | --- |
| 4 | Architecture | Von Neumann diagram and cache (2017); fetch-execute with registers to a hex address (2019); 32 to 64-bit multi-core (2022); PC and special registers (2024); Amdahl run times (2024) |
| 4 | Applications | weather forecasting (2017), robotics and expert systems (2019), search engines (2022), expert systems (2024) |
| 3 | Cryptography | symmetric vs asymmetric (2017, 2024); trace a Caesar cipher (2023); a MOD shift cipher by hand (2024) |
| 3 | Security | hotel security report (2019), BYOD and contingency planning (2022), biometrics (2024) |
| 2 | Input methods | voice input (2017), QR codes (2023) |
| 1 | Data types (2022), Big Data and predictive analytics (2023), hashing calculation (2023), distributed processing (2024), Unicode (2022) | |

The full Component 2 spec list (from the 2017 scheme's mapping grid) is in section 7, so twins can reach topics not
yet examined.

## 2. Archetypes: what to copy

**Number block.** Copy the 2017 Q6 / 2023 Q8 four-part template:
- "Convert the hexadecimal numbers 9₁₆ and C₁₆ into two 8 bit binary numbers. Using binary addition, calculate ...
  You must show all of your working." [3 to 4] (single hex digits, small sum).
- A two's complement step [3 to 4]: add a negative ("using two's complementation"), "prove that 127 − 126 = 1",
  "demonstrate that 18 is the result of ...", 16-bit −152, or an arithmetic shift right table (copy the sign bit).
- "In a certain computer system, real numbers are stored in floating point form using 16 bits as shown." A two-cell
  table (Mantissa: "12 bits in two's complement form. The binary point in the mantissa is immediately after the left
  bit." / Exponent: "4 bits in two's complement form"). "Clearly showing your working, convert 45.75₁₀ into this
  format." [3]: binary, normalise, final bits.
- "In a different computer system ... an 8-bit signed mantissa and a 4-bit signed exponent. Clearly showing your
  working, calculate the decimal value of 0.1001011 0101₂" [3]: exponent, move the point, value.
- Errors: "Calculate the absolute and relative errors" [2 to 5]. Absolute = original − stored; relative = absolute ÷
  original (as a % to 2 dp). Values used: x.25, x.75, x.625, x.6 (not exact).
- Numbers that work: positives under 256 with .25/.5/.75/.625 endings; exponents 3 to 8.

**SQL (10).** Table described as `Name (field1, field2, ...)` then "Write an SQL command that will create this table
using appropriate data types and sizes." [4]. Then both tables printed with 3 to 5 rows, and short asks: a list of
fields with ORDER BY [2], a WHERE with a date range or BETWEEN [2], a nested SELECT or JOIN across the two tables [2
to 3], INSERT a row described in sentences [1 to 2], UPDATE one value [1 to 2]. Scheme style: CREATE TABLE marks are
construct / PRIMARY KEY / NOT NULL / numeric(x,2); query marks are per clause; JOIN is "accepted but not expected"
when the model is a nested SELECT.

**ER + 3NF (7 to 8).** Four or five plain sentences ("A customer may make many bookings ... A booking is for a single
boat only."). "Produce an entity relationship diagram" [3]: three one-to-many links. "Design a database structure in
third normal form" [4 to 5]: tables written `BOOKING (BookingID [P], Date, BoatID [F], CustomerID [F])`; marks for the
primary keys (one mark for all four) and one per foreign key. 2024 adds a broken one-table design to criticise first
(non-atomic name, two values in one cell, no key) and "Suggest measures ... to prevent double bookings" [3].

**Assembly (6).** A context (star grid, door lock, pass mark, thermostat, game levels with a rogue value); a table of
8 to 11 commands. Sets seen: LDA/STA/ADD/DEC/JGT/JGE/OUT/CLR (2017); IN/OUT/ADD/SUB/JGZ/JZE/JMP (2019);
INP/OUT/STA/LDA/SUB/BRP/BRA/DAT/HLT (2022, 2023, LMC style); register form LOD/MOV/ADD/INC/DEC/JGE/JLZ/JMP/IN/OUT
(2024). "Using [only] the [given algorithm and] assembly language commands ..., write a program to ...". Scheme: six
1-mark features (input, the key arithmetic, a labelled loop, correct branch on the condition, each output, DAT or
initialisation), any working solution accepted.

**Describe items (2 to 9).** "Describe the functions of the following components in a network:" with bullets (3
each); "Describe three ..." (1 name + 1 description each); "Describe a disadvantage ... and explain how this may be
overcome" (2 + 2); "Identify two ..." (1 each). Many give one item in the stem and ask for others ("A QR code can be
used to input a URL ... Describe two other uses"). Context marks: "Describe the benefits for APT of ...".

**Calculations from networks and parallelism.** Lowest-cost route table [4] (cost = 1 Mbps ÷ link speed) and a
transfer time [4] (KB × 1024 × 8 ÷ 1000 ÷ Kbps, to the nearest second). Amdahl [2]: T × (serial + parallel ÷ p).
Hashing [4]: `K = T MOD 99` with a supplied character code table; both keys collide on purpose.

**Banded essay (8 to 11).** "Discuss ...", "Explain ...", or a role-play ("You work as a computer security
consultant ... Write a brief report, advising the manager ..."). 2022 added the synoptic sentence ("You should draw
on your knowledge, skills and understanding from a number of areas across your computer science course when
answering this question."). Themes: weather forecasting, hotel security, contingency planning, memory partitioning,
expert systems.

## 3. Wording bank (copy exactly)

- "You must show all of your working." / "Clearly showing your working, convert ... into this format." / "Your final
  answer should be normalised."
- "Copy the table below into your answer booklet. Complete the table to ..."
- "Write an SQL command that will create this table using appropriate data types and sizes." / "... where all the
  data is required." / "Write an SQL command to output the X and Y of all ... in ascending order of Z."
- "Draw an entity-relationship diagram in third-normal form to illustrate the scenario described above." / "Design a
  database structure in third normal form for the ... system." / "Produce a design for the database, clearly
  indicating the fields which link the tables."
- "Using only the assembly language commands shown above, write a program to ..."
- "Describe the main features of the following modes of operation and identify applications that would be suitable
  for each one."
- "Explain, giving an example, ..." / "Describe, using an example, ..." / "Discuss the advantages and disadvantages
  of ..." / "Compare ..."
- Subscripts on every base: 45.75₁₀, 9₁₆, 0101₂. Hex memory addresses like 02A0, 02B6, 1A to 2F.

## 4. How the real mark schemes mark

- Points-based questions: "Award one mark for each of the following, up to a maximum of N marks", "Indicative
  content", "Allow similar responses", "Any other credible ...". Often split as 1 identify + 1 describe/expand per
  item, or 1 example within the total.
- Exclusions are written in: "NOT cost" (when the stem already says free), "NOT losing jobs", "advantages and
  disadvantages can't be the reverse of each other", "not given if stated in (a)", "only award if at least 2 correct
  values".
- "Accept but not expect" for alternative answers (JOIN, a 5 table design, a link table).
- Calculations: one mark per stage (convert each number, the operation, the final bits), so working is required.
- Each row is tagged with an assessment objective (AO1 knowledge, AO2 application, AO3 programs/SQL/assembly).
- Banded questions: indicative content then three bands (top 7 to 11, middle 4 to 6 or 4 to 7, bottom 1 to 3, and 0).
  Top band needs "a sustained line of reasoning which is coherent, relevant, and logically structured", "clear
  knowledge" of the indicative content, minimal repetition, a balanced and justified response, knowledge drawn from
  across the course, and confident technical terms. 2017 and 2019 tie bands to counts of points (eight to ten points
  for the top). Markers decide the band first, then the mark within it ("best fit").
- Positive marking: credit what is written; never subdivide points-based marks.
- Real schemes contain typos (2019 Q2, 2023 Q11, 2024 Q2); the answers in `docs/papers/cs/c2-*.md` are re-checked.

## 5. Difficulty and ranks

Same B/A/A* scale and rating floors as Maths (`grades.js`: B 1550, A 1700, A* 1900, S 2050).
- **B (1550 to 1690):** describe/explain/identify items, single-step conversions, SELECT with ORDER BY, INSERT.
- **A (1700 to 1890):** two's complement and floating point conversions, errors, shifts, nested SELECT or JOIN,
  CREATE TABLE, ER and 3NF design, network cost and transfer time, hashing, ciphers, Amdahl, fetch-execute to a named
  address, applied context questions.
- **A\* (1900 to 2040):** the 6 mark assembly program, the four-stage floating point chains where a value cannot be
  stored exactly (139.6), and the banded essay.
- Roughly 50 B, 30 A and 20 A* marks per paper.

## 6. App topics

Component 2 maps to the Comp Sci topics Computer architecture, Data representation, Databases and SQL, Networks,
Operating systems, Cyber security and Hash tables. Two exam areas have no app topic yet: **file organisation** (put
under Databases and SQL, or Hash tables for hashing) and **applications** (expert systems, robotics, weather, search
engines, distributed processing; put under Operating systems or Software development until a topic exists).

## 7. Component 2 spec areas (from the 2017 scheme's grid)

Hardware and communication (architecture incl. Von Neumann and contemporary, memory and caching, parallel processing
and run times, fetch-execute, assembly programming, input/output incl. voice systems, secondary storage,
fragmentation). Networking (standards, protocols HTTP/FTP/SMTP/TCP-IP/IMAP/DHCP/UDP/wireless, handshaking, portable
devices, wireless hardware). Data transmission (serial and parallel, simplex/half/full duplex, multiplexing and
switching, packet contents, collisions, routing, data transfer rates, lowest cost routes, the Internet). Data
representation (bit/byte/word, binary and hex, character sets, primitive types and storage, binary arithmetic, two's
complement and sign and magnitude, floating point, integer vs floating, truncation and rounding, logical and
arithmetic shifts, overflow and underflow). Organisation of data (files, records, fields, fixed and variable length,
master and transaction, sequential/indexed sequential/direct, serial vs sequential, sequential update algorithms,
hashing and comparing hashes, multi-level indexes, overflow and reorganisation, backup, generations, transaction
logs, archiving). Databases (consistency, redundancy, independence, relational and other DBs, normalisation to 3NF,
ER modelling, keys and indexes, user views, validation and verification, SQL, DBMS and data dictionary, Big Data,
predictive analytics, warehousing, mining, distributed systems). Operating system (kernel, interface, directories and
attributes, utilities, batch/real time control/real time transaction, system types, HCI, interrupts and priorities,
partitioning, buffers and double buffering, scheduling, process states, time-slicing, polling, threading). Software
types (open source, bespoke, off the shelf, safety-critical, weather, CAD, robotics, graphics and animation, control
and automation, expert systems, search engines, internet effects). Security (online update integrity, personal data
dangers, clerical procedures, access levels, passwords, write-protect, cryptography and comparing methods, biometrics,
disaster and contingency planning, malicious and accidental damage, malware and vectors, black and white hat hacking,
penetration testing).

The full spec (`resources/cs/spec/eduqas-cs-spec.pdf`) matches this grid. Never examined on any of the eight live
papers held, so worth twins built from the archetypes: overflow as its own question, multi-level index diagrams,
sequential file update algorithms written out, threading, safety-critical systems (SAM only, and Leith's school
homework), malware vectors, black and white hat hacking and penetration testing (SAM essay only), sign and magnitude
(SAM only), duplex modes (SAM only). Now examined since the first five: serial vs parallel transmission and bus/ring
collisions (Oct 2020), double buffering and memory partitions (Oct 2021), CAD and animation (Oct 2021).

## 8. Checklist before sending a question

1. `source` names the twin ("2023 C2 Q8"); the topic is an exact app topic name (section 6).
2. Command word, stem and part marks match the twin (within 1 mark per part).
3. Calculations designed to be done by hand, every stage worked and checked by script; the scheme gives one mark per
   stage with the actual bits or values.
4. SQL and assembly schemes list the 1-mark clauses or features and accept any working solution.
5. Describe items list indicative points, with any "NOT" exclusions the twin had.
6. A banded essay includes indicative content and the three bands.
7. Rating set from the twin's rank (section 5).

## 9. What June 2018, Oct 2020, Oct 2021, the specimen and June 2026 add (22 Dec 2026)

- **Shapes stay the same.** Every one of the eight live papers has a number representation block, SQL, an ER + 3NF
  design, a 6 to 8 mark assembly program, file organisation, OS, networks and a closing banded or long item. The
  2026 report confirms assembly and SQL share the 16 AO3 marks (2026: 6 assembly + 10 SQL).
- **SQL:** 2018 opens the paper with it (2 + 3 + 3, CREATE from example rows with a Boolean); Oct 2020 has five 2 mark
  parts incl. INSERT; Oct 2021 a 4 mark CREATE (NOT NULL, Numeric(x,2)) + ORDER BY + BETWEEN dates; SAM has UPDATE
  and a two-table WHERE join. Sub queries are the expected method; JOIN accepted, not required.
- **Assembly:** 8 marks once (2018 Fibonacci with four registers, MOV/ADD register to register); Oct 2020 tank
  warning light (accumulator, JPOS); Oct 2021 LMC-style with DAT constants and a range check, then a 2 mark "what
  changes for ≥ 50"; 2026 total and count until a negative rogue value with registers R, T, S.
- **Number representation:** 16/8-bit FP (2018), 12/8 (Oct 2020), 8/4 and 12/4 plus hex two's complement (Oct
  2021), 10/6 and 8/4 (2026), bitmap shifts with a circular shift (2018), hex addition with a carry (2026).
- **Calculations new to the bank:** routing costs from link speeds (1 Mbps ÷ speed) then the cheapest route (Oct
  2020); Amdahl from first principles (2018, Oct 2020) and a speed-up table to complete (Oct 2021); cloud upload time
  = transfer + per-file overhead (Oct 2021); RSA-style $m^e \bmod n$ (Oct 2020); Diffie-Hellman K1 and K2 (2026);
  MOD 1000 hash critique (Oct 2020); mid-square hash (SAM).
- **Topics first seen:** hybrid SSD/HDD, RAM and cache sizes, USB vs Bluetooth, IMAP/SMTP/DHCP, TCP vs UDP, mainframe
  interrupts and spooling (2018); concurrent stock updates and record locking, serial vs parallel, bus vs ring
  collisions, multiplexing, master/transaction billing, Big Data, OS purpose essay (Oct 2020); multitasking vs
  multiprogramming, fixed/variable/dynamic partitions, double buffering, CAD, animation, email/forum/VoIP, cyber
  attack essay (Oct 2021); virtual memory, volatile memory, routers vs switches, multiplexer disadvantage, key
  exchange, internet policy essay (2026).
- **Essays:** 9 marks banded 7-9 / 4-6 / 1-3 (Oct 2020 OS purpose, Oct 2021 cyber attacks); 10 marks (2026 internet
  policy); 13 marks 10-13 / 5-9 / 1-4 in the SAM (two areas, "six or seven points in both").
- **Examiner evidence for ranks:** the weakest C2 items are networks (TCP/IP 27%, multiplexers 23 to 31%), virtual
  memory 24%, CPU scheduling 27%, double booking measures 17%, random access files 29%: rank A or A*. Number
  representation 73 to 95% and assembly 70 to 77%: rank B to A. Full list in `docs/cs-examiner-reports.md`.
- **Scheme slips to avoid copying:** SAM Q7(a)(i) prints 01111000 for a 2-place shift of 00001111 (should be
  00111100); Oct 2021 Q4(b)(ii) uses a February to April date range for "April"; Oct 2021 Q4(b)(iii) uses `=` where
  the sub query can return several rows (`IN` is safer).

## 10. June 2025 (added 22 Dec 2026)

`docs/papers/cs/c2-2025.md`. Same fixed items (number block 22 marks over Q2, Q3 and Q5; SQL 10; ER + 3NF 8 with four
tables; assembly 10 = a 4 mark register/shift trace + a 6 mark counted loop; file organisation 8 as a worked
three-level index; networks 10; essay 10 banded 8-10 / 5-7 / 1-4). New: word size vs clock speed, truncation vs
rounding errors on a binary fraction, SEO content areas, data types' storage, archiving software, data warehouse, a
security and integrity "report" essay. SQL keeps sub queries and adds NOT NULL only on the required team members.
Grade boundaries (whole qualification) are in `docs/cs-grade-boundaries.md`.
