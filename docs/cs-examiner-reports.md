# Eduqas CS examiner reports: teaching guide (Components 1 and 2)

Built 22 Dec 2026 from eight Eduqas A level Computer Science examiner reports: Summer 2017, 2018, 2019, Autumn 2020
(general comments only), Summer 2022, 2023, 2024 and 2026. Originals in project files `resources/cs/examiner-reports/`.
Use this when teaching Leith, marking his answers, or setting the difficulty of a twin. The question breakdowns are in
`docs/papers/cs/`; the paper guides are `docs/cs-replication.md` (C1) and `docs/cs-c2-replication.md` (C2).

"Facility" = mean mark as a percentage of the marks. Reports from 2022 on give means. Below 35% = a question most of
the cohort could not do (A* territory); above 75% = a banker (B).

---

## 1. What every report says (both components)

1. **Calculations, programming and SQL score high; descriptions score low.** Every C2 report since 2018: descriptive
   answers are "correct in general terms but lacked sufficient detail". Full marks need technical terms, the
   mechanism (HOW, not just WHAT), and an example tied to the scenario.
2. **Use the scenario.** Lost marks again and again for generic answers: abstraction/decomposition not put in context
   (2022 C1 Q9), distributed processing example named but not used (2024 C2 Q7, 21%), expert system with no example
   organisation (2024 C2 Q12), weather forecasting drifting to climate change and earthquakes (2017 C2 Q12).
3. **Match length to marks.** 2023: long hashing essays for a few marks; compiler types described when only stages
   were asked. One creditworthy point per mark.
4. **Specific beats vague.** "Printer out of paper" or "file not found", never "hardware error" (2018, 2019 C2).
5. **Read the limits in the question.** 2018 C1 Q14 asked for the stages BETWEEN investigation and acceptance testing:
   writing about those two stages scored nothing.
6. **Essays:** band 3 needs a balanced, sustained argument, technical terms, real examples, and synoptic links to
   other spec areas (2017 C1 Q13: few related it to their own programming). Lists of points cap at band 2.
7. **Diagrams earn credit** (master file updates, multi-level indexes, fetch-execute buses).

## 2. Component 1: topic by topic

### Boolean algebra and truth tables (every paper; facility 52 to 82%)
- One misapplied identity early gives a wrong answer and caps the marks (2019, 2022, 2023, 2024, 2026). Check each line.
- Know negation beyond double negation (2022). Name the law used on each line, as the 2024 scheme does.
- Truth tables: include all 8 rows for 3 variables (2017); 2026 had an XOR expression (82%).
- **Marking:** right answer = full marks by any route; wrong answer = 1 per correct identity applied, capped
  (max 3 or 4). De Morgan is often a named mark.

### Big O (every paper; 42 to 54% in 2022/2023, graph parts 86%)
- 2022: lower than expected "given the consistent format". The marks are for the COUNT, not the O().
- Count instructions outside AND inside the loop (2024: few did); include variable declarations in the total (2023).
- Real totals: $n^2 + 2(n-1)$ (2017), $6n^2 + 2n$ (Oct 2021), $4n + 10$ (2023), $3n + 4$ (2024), $2n^3 + n^2 + n$ (SAM).
- Graph: label both axes, title or state the complexity, correct shape; polynomial is not exponential (2019).
- Memory: one array means O(1). 2019 was "the final year that O(n) will be condoned". Give the reason for the second
  mark (2024). Don't confuse memory with time (2026).

### BNF and syntax diagrams (every paper; 53 to 56%)
- Build recursion for strings, with a Null option where the string can be empty (2017). Hex digits are 0-9 and A-F
  only, not every capital letter (2022). The final rule is where marks go (2024 search criteria).
- Syntax diagram notation is weak (2023): use boxes for non-terminals, rounded terminals, arrows, a loop arrow for
  repetition, and the skip arrow for optional parts (2017).
- Not regular expressions (2026). Incorrect notation = answer not correct.

### Writing algorithms (every paper; 42 to 76%)
- Learn every spec algorithm in pseudocode AND flowchart: writing a bubble sort when insertion sort was asked scored
  1-2 of 9 (2019). Insertion sort 2023 was 42%. Quicksort 2017: few used temp, initialised pointers or recursed.
- Marks go to: declarations with types, initialising, loops with terminating conditions, correct comparisons, swaps
  with temp, increments, outputs. Check order (descending vs ascending, 2022).
- Guard division by zero when averaging (2024: very few did). Cover every requirement in the stem (2026: quotient
  and remainder, counting correct answers).
- The examiners say: learn the algorithms printed in past mark schemes.

### Data structures (generally strong, 84% stack/queue 2026)
- Queue: describe pointer operations, not "FIFO" or a shopping queue (2019). Stack algorithms: define the pointer,
  increment/decrement it, output a message when empty or full (2018). Front pointer increments on dequeue (2019).
- Linked lists: draw data + pointer in each node; 2023 lost marks for missing pointers.
- Hash tables: say key/value pair and give an example (2022, 35%); accessing a value needs the TABLE NAME and key,
  `scores["Third"]` (2024).
- Trees: building and deleting a leaf are bankers (90%+); the 2D array with numeric left/right pointers is weak
  (2019, 2026 at 44%). Traversal order errors in pre-order (2017).

### Compilation, translation and errors
- Stages: lexical (tokens, comments and spaces removed, symbol table), syntax (parse against the grammar), semantic
  (declared, types, arguments). Semantic is the weak one (2024).
- Token tables need the **data type** column for identifiers (2017, 2018 commonest error).
- Errors: give a definition AND an example (2019, 2024). Logical errors are not translation errors (2017 report),
  although the 2024 scheme lists them; in twins, ask for syntax errors.

### Scope, lifetime, parameters (2019, 2022 at 33%)
- Lifetime: the variable exists until the subroutine ends. Scope: say it cannot be accessed outside the named
  subroutine. Answer lifetime when lifetime is asked.
- Procedures vs functions: modern languages make no distinction (2019 report).

### Knowledge items that score low
- Version management 26% (2022): roll back, branching, merging, stop overwriting, tools like Git; version numbers
  like V1.1 score nothing.
- Legislation 33% (2022): DPA 2018, Computer Misuse Act 1990, Investigatory Powers Act 2016, Freedom of Information
  Act (2024, weak); explain the IMPACT on data and privacy. Copyright Act and GDPR were not creditworthy in 2022.
- Documentation 35% (2023): name many components of user and maintenance documentation (lists in the 2023 scheme).
- Natural language syntax vs natural language interfaces (2022): accents and dialects belong to interfaces.
- High vs low level languages 39% and real-time use 37% (2026): tie abstraction and translation overhead to timing.
- Procedural vs OOP 37% (2026): compare, using encapsulation, classes, objects, abstraction.
- IDE vs text editor 53%, auto-completion 46% (2026).
- Verification vs validation: technical definitions, not "checking the data is correct" (2019).

### C1 essays (12 marks, 29 to 44%)
- 2022 professional behaviour 29%: generic social change without the computing industry. 2023 employment and
  society 44%. 2024 waterfall/agile: band 3 judged every changeover method against each methodology. 2026 backup and
  recovery 32% (hardest item): full, differential and incremental backups AND recovery processes, not just why back
  up.

## 3. Component 2: topic by topic

### Data representation (the bankers: 73 to 95%)
- Most accessible block every year (2023 73%, 2026 83%). Losses: replacement bits when shifting a NEGATIVE two's
  complement number (2023: arithmetic right shift copies the sign bit), normalisation (2024), relative error and the
  accuracy discussion (2017, 2024), hex addition carries (2026: 7F + 8B = 10A), underflow example (2022).
- Use two's complement, not sign and magnitude, when asked (2019).
- Shifts: say logical left shift (zeros in), cyclic shift (bits wrap round), arithmetic shift (2018).

### SQL (54 to 77%)
- Single quotes around text values only; no quotes on numbers, Booleans or field names (2019, 2023, 2024).
- CREATE TABLE must declare the PRIMARY KEY (2018, 2019).
- Read which field the condition is on: 2026 Q7(b) lost marks by not linking "People portraits" to the theme field.
- Sub queries are the expected method; JOIN is accepted but "not in the specification" (2019). Appendix D note 4 of
  the spec lists the commands. The AO3 16 marks are split between assembly and SQL (2026: 40/60).

### Database design, ER and 3NF (48 to 49%)
- Many-to-many needs N:N or a link entity (2017 pupils and subjects). Crow's feet for one-to-many.
- Name the fields that break 3NF (2018). Write designs as `TABLE (field, field)` text with keys underlined or marked
  and a key given; state the foreign key convention (2018, 2019, 2022).
- Data independence was unfamiliar (2023). Measures to prevent double booking scored 16.7%, the hardest item of
  2024: record locking, provisional holds with a time limit, unique constraints.

### Assembly (70 to 77% since 2023; was weak in 2017)
- Use loops and jumps, not repeated commands (2017). A register holds one value.
- Read operand direction: MOV A,B copies A to B; ADD A,B leaves the result in A (2018). Use a table of variables to
  registers.
- Test for non-zero, not just positive (2019: a wrong code can go negative). Use only the commands and addresses
  given. Include DAT lines (2022). Initialise registers and place the termination test correctly (2026 rogue value).

### Architecture and OS
- Fetch-execute: include the buses; MAR to the address bus, MDR to the data bus (2019). Register roles 64% (2024).
- Cache: RAM cache holds instructions in use (loops), not web pages (disk cache) (2017).
- Virtual memory 24% (2026): pages moved between RAM and a swap file on secondary storage, managed by the OS.
- CPU scheduling 27% (2023): priorities, maximising CPU use; starvation and ageing as the disadvantage.
- Memory partitioning 30% (2023): MAIN memory; fixed, variable, dynamic; not disk management.
- High-level scheduling: running, runnable, blocked; polling = OS checks process status (2019).
- Interrupts are mostly normal events (key press, transfer complete), not only errors (2019).
- Buffers exist because devices run at different speeds (2018).
- Kernel roles beyond "interface between hardware and software" (2022).

### Files and hashing (28 to 51%)
- File access methods are sequential, indexed sequential, random, NOT folder hierarchies or permissions (2018, 2022).
- Indexed sequential: records sorted within blocks, multi-level index, overflow; not re-sorting the whole file.
- Random access 29% (2024): hash to address, collisions, overflow, link it to access time.
- Reorganising: a new, larger file with a revised hash, all records re-hashed (2017).
- Fixed length records: start = record length × record number. Variable length only when sizes vary widely (reviews,
  long descriptions), not names (2019).
- Hash suitability is a known weak spot (Autumn 2020).

### Networks (the weakest C2 area)
- TCP/IP 27%, the lowest of 2023: explain why protocols matter and the three-way handshake in detail.
- Switch = LAN with MAC addresses; router = between networks with IP addresses and routing tables by lowest cost
  (2019); 2026 routers vs switches 42%.
- Multiplexer 31%, disadvantage 23% (2026): several signals share one channel (TDM, FDM); disadvantages beyond
  "delays".
- SMTP sends (client to server, server to server); IMAP retrieves copies to the client (2018). DHCP allocates and
  releases IP addresses. TCP for file transfer (error checking), UDP for streaming.
- Transfer time: convert bytes to bits (2023: very few did).

### Security and encryption (29 to 35%)
- Symmetric = single key, asymmetric = public and private keys; compare them (2017, 2024 reasons 17%).
- Diffie-Hellman 2026: calculations fine (69%), but the purpose (agree a shared secret over an insecure channel
  using public and private values) was weak (35%).
- Caesar cipher algorithms: describe the alphabet wrap-round (2023).
- Security essays: management and staff procedures score higher than a list of passwords and firewalls (2019 hotel).

### Parallel processing (50%)
- Work Amdahl from first principles; formula users got answers from seconds to days (2018).
- Say the serial (linear) fraction is the real limit, not the processor count (2024).
- Weather forecasting: fast because a forecast after the weather is useless; split by geographical area per time
  step (2017, 2018).

### Applications
- Expert systems: knowledge base, inference engine, user interface; explains reasoning; probabilities; learns. Not
  any specialist software (2018). Disadvantages: no creativity, cannot adapt (2024).
- Robotics is not ordinary automation; job losses are an ADVANTAGE to the employer (2019).
- Batch processing: transaction file sorted and merged with the master file (2018, 2019, Autumn 2020 weak).
- Real time transaction: provisional booking held for a time then released (2019).
- QR codes: data capacity and resilience, not only phone convenience (2023). Unstructured data sources (2023).
- Disasters essay: backups plus lost components, software replacement and restore plans (2022).
- Internet policy essay 2026 (41%): acceptable use, security, monitoring, each explained, balanced.

## 4. Facility table (questions with a published mean)

| Paper | Hardest (facility) | Easiest (facility) |
|---|---|---|
| 2022 C1 | Version management 26%, professional behaviour essay 29%, abstraction 29% | BNF 56%, Boolean 52% |
| 2023 C1 | Documentation 35%, insertion sort 42%, essay 44% | Truth tables 81%, Boolean 67% |
| 2023 C2 | TCP/IP 27%, CPU scheduling 27%, partitioning 30% | Number representation 73%, assembly 72% |
| 2024 C2 | Double booking measures 17%, distributed processing 21%, random access files 29% | Assembly 70%, registers 64% |
| 2026 C1 | Backup essay 32%, procedural vs OOP 37%, HLL real-time 37% | Tree build 93%, tree delete 90%, graph 86% |
| 2026 C2 | Virtual memory 24%, multiplexer disadvantage 23%, Diffie-Hellman process 35% | 44 + 84 in binary 95%, two's complement 90% |

Rank guide for twins: below 35% → A*, 35 to 60% → A, above 60% → B.

## 5. June 2026 papers (from the report; the papers themselves are not held)

- **C1:** Q1 stack and queue (4); Q2 high vs low level languages (6) and in real-time systems (4); Q3 truth table (5)
  and XOR expressions; Q4 procedural vs OOP (8); Q5 two Boolean simplifications; Q6 algorithm: maths quiz with random
  numbers, quotient and remainder, validation, count correct (9); Q7 IDE vs text editor, auto-completion; Q8 BNF for a
  citation; Q9 binary tree build (3), 2D array (pointers), delete a leaf; Q10 selection sort Big O, graph, space; Q11
  bit mask; Q12 essay backup and recovery (12).
- **C2:** Q1 magnetic vs solid state (4), two volatile memories (2), virtual memory (6); Q2 44 + 84 in 8-bit binary
  (4), right shift by two (2), −44 + 84 in two's complement (2), 7F + 8B in hex (2); Q3 61.875 into a 10-bit mantissa
  and 6-bit exponent (3) and 0.1101011 0101 to denary (3); Q4 assembly with registers R, T, S: total and count until a
  negative rogue value (6); Q5 routers vs switches (4), multiplexer function (3) and disadvantage (2); Q7 SQL on
  EXHIBITION (room flags Y/N) and ARTIST: filter (2), names for a theme by sub query (3), INSERT (2), CREATE ARTWORK
  (3); Q9 Diffie-Hellman key exchange X = 12, Y = 30, a = 3, b = 2: K1 and K2 (2) and the process (4); Q12 internet
  policy essay (10).
- Worked answers (checked by script): 44 + 84 = 10000000 (128); right shift 2 = 00100000 (32, divides by 4);
  −44 = 11010100, −44 + 84 = 00101000 (40); 7F + 8B = 10A; 61.875 = 111101.111 → mantissa 0111101111, exponent
  000110; 0.1101011 × 2⁵ = 11010.11 = 26.75; DH: A = 12³ mod 30 = 18, B = 12² mod 30 = 24, K1 = 24³ mod 30 = 24,
  K2 = 18² mod 30 = 24.
