# Replicating Eduqas A level Computer Science Component 1 questions 1:1

This is the master guide for writing Areté Comp Sci questions that are indistinguishable from real Eduqas (WJEC) A level
Computer Science **Component 1: Programming and System Development** (A500U10-1) questions. It is built from every
Component 1 paper Leith has sent (list in `docs/sources.md`). The evidence, question by question, is in
`docs/papers/cs/`.

**Every Comp Sci question-writing session reads, in order:** this file, the `docs/papers/cs/` files for the topics it
is writing, `docs/mark-schemes.md` and `docs/question-format.md`. Each question names the real question it twins in
`source`, written `"2023 C1 Q5"` (year, component, question), and must pass the checklist at the end.

The aim is a twin: same command word, same structure, same mark split, same kind of context or code, same difficulty,
different context, data or algorithm. Never reuse a real question's exact context and data (the repo is public), but
everything else should match.

Since 22 Dec 2026 it also draws on June 2025 (`papers/cs/2025.md`, paper and scheme), the real Component 1 mark
schemes for every paper (June 2017 to June 2024) (each paper file ends with a **Real mark scheme** section), the specimen paper (`papers/cs/sam-c1.md`), the
specification, and eight examiner reports (`docs/cs-examiner-reports.md`, which gives facility figures and the June
2026 question list). Read the examiner guide before teaching or marking.

**Component 2 has its own guide:** `docs/cs-c2-replication.md` (built from eight papers with their real mark
schemes). Leith's February 2027 mock is Component 2 (`docs/test-area.md`), so use that guide for mock practice.

---

## 1. What a real paper is made of

Eight papers: June 2017, 2018, 2019, October 2020, October 2021, June 2022, 2023, 2024.

- 100 marks, 2 hours 45 minutes, written in a separate answer booklet, no calculator mentioned, no choice
  ("Answer **all** questions."). 12 questions from 2020 on (13 in 2017, 14 in 2018 and 2019).
- Parts are 1 to 9 marks; whole questions 4 to 15. Most questions are 4 to 11 marks in two or three parts.
- Order is **mixed, not by difficulty**: recall items, Boolean, Big O, BNF and essays are interleaved. The written
  algorithm (7 to 9) sits around Q8 to Q10 and the **last question is always the synoptic extended response**
  (10 to 15 marks, 12 since 2020).
- Every paper contains the same six fixed items (below), worth about 55 marks together. The other 45 or so marks are
  short describe/explain questions rotating through the rest of the spec.
- About half the marks are prose answers (describe, explain, discuss). Diagrams students draw: trees, linked lists,
  truth tables, syntax diagrams, Big O graphs, networks.

### The six fixed items (every paper)

| Item | Marks | Every paper | Detail |
| --- | --- | --- | --- |
| Boolean simplification | 8 to 10 | 8 of 8 | Since 2019 always "Clearly showing each step, simplify the following Boolean expressions using Boolean algebra, identities and De Morgan's Law." (a) and (b), 5 + 5 (2023: 6 + 4) |
| Truth table proof | 4 to 8 | 7 of 8 (not 2022) | "Draw a truth table to prove [or disprove] the following Boolean rules:" one or two laws |
| Big O on a given algorithm | 7 to 11 | 8 of 8 | Since 2019: (a) evaluate + Big O time [5], graph [3 to 4], memory [2] |
| BNF definition | 4 to 9 | 8 of 8 | A real-world code or syntax in bullets with an example; 5 to 8 marks; twice with a syntax diagram |
| Write an algorithm in pseudo-code | 7 to 9 | 8 of 8 | A named sort or search on myArray (6 of 8), or a calculation with selection, loop and array |
| Synoptic extended response | 10 to 15 | 8 of 8 | Last question, "Discuss" or "Explain", ends with the synoptic sentence |

### Rotating topics (out of 8 papers)

| Appears | Topic (app topic) | Typical shape |
| --- | --- | --- |
| 8 of 8 | Software development: lifecycle, feasibility, testing, maintenance, documentation, tools, methodologies | 4 to 8 mark describe, often "two other types" with one given |
| 5 of 8 | Binary trees (Trees) | Build from 7 to 8 keys "in this order", add one, list a traversal (3 + 1 + 2); or 2D array form, delete; or describe traversals with uses |
| 5 of 8 | Compilation (Software development) | Compiler vs interpreter, token tables for a 3 to 4 line fragment, lexical/syntax/semantic analysis, optimisation |
| 4 of 8 | Legislation and ethics (Legal and ethical issues) | 8 marks, or the extended response: DPA/GDPR, CMA, FOI, RIPA, employment, professional behaviour |
| 4 of 8 | Stacks and queues | Describe (2 to 5), array diagram with pointers, short add/remove algorithms (2 + 2) |
| 3 of 8 | Linked lists | Drawn list: describe, add, delete; or "why better than an array for inserting" |
| 3 of 8 | Hash tables | Explain operation, collisions, a named key/value table to update |
| 3 of 8 | Masking and XOR (Data representation) | 3 marks: a given byte, design a mask / XOR worked both ways |
| 3 of 8 | Procedures, parameters, lifetime, scope (Procedural programming) | Small maths function in board pseudocode; identify, by value vs reference, lifetime of one variable, scope of another |
| 3 of 8 | Translation vs execution errors (Testing and debugging) | 4 to 6 marks with examples |
| 2 of 8 | OOP, natural language ambiguity, self-documenting code, high vs low level, paradigms | 4 to 10 mark describe/explain |
| 1 of 8 | Shortest path (2018), dry-run test data (2020), DIV and MOD (2022), decomposition and abstraction (2022), compression (2023), backups (2021), validation and verification (2019), DFDs (2024) | |

Year by year topic map: each `docs/papers/cs/<year>.md` opens with its paper shape.

## 2. Archetypes: what to copy

**Boolean simplification (5 + 5).** Two expressions in 2 to 4 variables that collapse to something short: a single
variable (A), a constant (0 or 1), or two terms (A.B̄ + C, X.Y + Y.Z). The route needs at least three of: De Morgan on
a bar over a sum or product, complement (A.Ā = 0, A + Ā = 1), absorption (A + A.B = A, A.(A + B) = A), idempotent,
identity with 0 and 1, double negation. Real tricks: stacked double and triple bars (2022), padding with 1.C and 0.X
(2024), P.NOT(P) in disguise giving 0 (2023), a term that kills everything with + 1 (2019, 2020). Answers verified:
2019 (a) 1, (b) A; 2020 (a) 1, (b) A; 2021 (a) B.C, (b) A.B̄ + C; 2022 (a) B̄.(A + C), (b) A + B̄ + C̄; 2023 (a) 0,
(b) A.B; 2024 (a) A, (b) X.Y + Y.Z.

**Truth table proof.** Two-input rule for 2 to 4 marks (4 rows), three-input rule for 6 (8 rows) with every
intermediate column. Laws used: distributive (both forms), absorption, De Morgan, XOR as a sum of products, NAND/NOR
in words. 2023 says "prove or disprove", so a false rule is fair game.

**Big O on a given algorithm (5 + 4 + 2).** A 10 to 25 line algorithm in board pseudocode, often line numbered, with a
named purpose in the stem ("This algorithm searches for ...", "sorts integers into descending order"). Wording, copy
exactly:
- "(a) Evaluate the efficiency of the [search] algorithm and, using Big O notation, determine the growth rate for the
  time performance." [5]
- "(b) Determine the growth rate of memory space during a single run of the algorithm." [2]
- "(c) Identify the type of time complexity and draw a graph of the algorithm above to illustrate the order of time
  performance. Graph paper is not required." [4]
Answers so far: O(n²) for nested loops (2017, 2019, 2020, 2021, 2022), O(n) for one pass (2023, 2024, with O(1) best
case in 2024); memory always O(1) extra. A twin should keep this split; a strong answer counts iterations, names the
class (constant, linear, polynomial/quadratic, logarithmic, exponential), says what doubling n does, and draws a
labelled graph. 2018 instead gave graphs to identify (O(1), O(log N)) and asked to draw O(N).

**BNF.** Stem: "A [organisation] uses a unique [code] for each [thing]. The [code] comprises ..." then bullets, one per
part, then "Example: ..." then "Produce a Backus-Naur Form (BNF) definition for the [code]." Marks 5 to 8. What earns
the marks: recursion for "one or more" or "any length", a fixed count written out, restricted sets (A to H, S/V/C),
numeric ranges (00 to 99, 0 to 100, 1900 to 2200, −180.0 to 180.0), literal separators. Contexts: email address,
product code, loyalty card, image filename, variable identifier, ticket code, EAN-13 barcode, search syntax. A syntax
diagram on the same code is 3 to 4 marks.

**Write an algorithm.** "Write a [quicksort / insertion sort / bubble sort / binary search] algorithm in pseudo-code
that will [sort / search] the contents of a one-dimensional [string / integer] array (myArray) [into ascending /
descending order]." [7 to 9]. Seen: quicksort twice, insertion sort twice, bubble sort, binary search. Not yet seen:
merge sort, linear search; the twin set should include them. The other form (2018, 2024) is a calculation: a banded
table, or count/sum/mean of values meeting a condition, needing a loop, selection, accumulators and output.

**Binary tree (3 + 1 + 2).** "A [business]'s stock control system stores details of [items] in a binary tree
structure. The tree structure uses [names / IDs] as key values." (a) "Draw a representation of the binary tree using
the following key values in this order:" 7 or 8 keys, chosen so the tree is unbalanced. (b) "Add [key] to the binary
tree." (c) "List the key values sorted in the order that a [pre / in / post]-order traversal of the tree would
produce."

**Short structure items.** Describe a stack [5] or queue [2]; write add/remove [2 + 2] with the empty/full check; draw
a queue in an array with front and rear pointers [3]; redraw a linked list after an add and a delete [2 + 2]; redraw a
hash table after an add and a delete [2]; "Other than an array, select and justify an appropriate data structure"
[4] (answers: linked list, stack for undo).

**Board pseudocode programs for lifetime/scope.** A small maths function (Pythagoras, trapezium area, straight line,
circle) in the board style with a main procedure; ask "Identify a variable and a parameter", "Describe the lifetime of
variable X", "Describe the scope of variable Y", "Explain the use of variables and constants", "Explain the use of
sequence / selection".

**Describe and explain items (2 to 8).** Usually with "Giving an example" or "Giving suitable examples" in front.
Often the stem names one item and asks for others ("Corrective maintenance involves ... Describe ... two other types").

**Extended response (12).** One "Discuss" or "Explain" sentence joining two areas (approaches and changeover; paradigms
and compilers; legislation and data protection measures; professional behaviour and social change; employment), then
"You should draw on your knowledge, skills and understanding from a number of areas across your Computer Science
course when answering this question."

## 3. Wording bank (copy exactly)

- Cover facts: "Answer **all** questions." "The number of marks is given in brackets at the end of each question or
  part-question; you are advised to divide your time accordingly." Marks shown as **[4]** at the right.
- Command words seen: Describe, Explain, Identify, State, Define, Compare, Evaluate, Determine, Draw, Redraw, List,
  Produce, Construct, Write, Complete, Simplify, Discuss, Select and justify. Bold for numbers of items: "**one**",
  "**two**", "**four**".
- "Giving an example, describe ..." / "Explain, giving a suitable example, ..." / "Using examples describe ..."
- "Below is an algorithm." / "This is an algorithm which ..." / "Below is a segment of code from a high level
  language." / "You can assume the array has already been populated with data."
- "Clearly showing each step, simplify the following Boolean expressions using Boolean algebra, identities and De
  Morgan's Law."
- "Draw a truth table to prove the following Boolean rules:"
- "Graph paper is not required."
- "Include [these two numbers / this integer] in a worked example to [explain / demonstrate] how ..."
- "Produce a Backus-Naur Form (BNF) definition for the ..."
- "Write a ... algorithm in pseudo-code that will ... the contents of a one-dimensional ... array (myArray) ..."
- "Construct a reserved word table and an identifier table that could be used to translate this segment of code into
  a stream of Hex tokens."
- "Select appropriate test data to dry run the algorithm which will produce each output message."

## 4. Board pseudocode and notation

Copy this style in every code stem. It is not a real language.

- Header `Algorithm Name`; declarations `i is integer`, `a is real` (2017 to 2022) or `declare i as integer`,
  `declare found as Boolean`, `declare myArray[n] as float[]`, `declare myArray[] as integer[]`, a constant
  `declare PI = 3.14159`.
- Assignment `set x = x + 1` (older papers plain `x = ...`). `input x`; `output "text" , x` or `"text" + x`.
- `for i = 0 to n - 1` ... `next i`; `while (cond)` ... `end while` (also `endwhile`); `repeat` ... `until cond`;
  `do` ... `while (cond)`.
- `if (cond) then` ... `elseif` ... `else` ... `end if`.
- Subroutines: `declare function name(x,y)` / local declarations / `startfunction` ... `return v` ... `endfunction`;
  `declare subprocedure MainProg` ... `startproc`/`startprog` ... `endproc`/`endprog`; `start call MainProg end`.
- Built-ins: `len(myArray)`, `MOD`, `DIV`, `SQRT`, `TRUE`/`FALSE`, `<>`, `AND`, `OR`. Arrays zero-indexed with `[ ]`
  (2017 used `X(j)`); two-dimensional `myArray[i,j]`. Comments `{like this}`.
- Line numbers on the left in 2021, 2022 Q6 and 2024. Code is boxed and monospaced.
- Boolean notation: `.` is AND, `+` is OR, an overbar is NOT (in Areté text write NOT( ) or Ā since bars do not
  render), `1` and `0` constants. Truth-table proofs may use words: AND, OR, NOT, NAND, NOR, XOR.
- Real papers have small slips (an undeclared or uninitialised variable, "search" for a sort). Do **not** copy slips
  into twins.

## 5. Difficulty and ranks

Same B/A/A* scale and rating floors as Maths (`grades.js`: B 1550, A 1700, A* 1900, S 2050).

- **B (1550 to 1690):** recall and describe items, identities, 2-input truth tables, tree build and traversal, add or
  remove on a drawn structure, lifetime and scope, define/identify.
- **A (1700 to 1890):** apply a technique to new data or code: Boolean simplification, 3-input truth tables with
  intermediate columns, Big O on a given algorithm, BNF, masking/XOR worked examples, token tables, dry-run test data,
  shortest path, decomposition applied to a context.
- **A\* (1900 to 2040):** write a full algorithm (7 to 9), the 8 mark BNF with combinable operators (2024), and the
  synoptic extended response (10 to 15).
- Roughly 45 to 50 marks B, 25 to 35 A and 20 to 30 A* per paper (2024: 50 / 21 / 29).

## 6. Mark schemes (real for every C1 paper held: 2017 to 2025, plus the specimen)

Read the "Real mark scheme" section at the end of each `papers/cs/<year>.md` (2017 to 2024; `2025.md` is built from
its scheme) and `sam-c1.md`. The
conventions they share:
- **Describe/explain/identify:** "Award 1 mark for each correct answer up to a maximum of N"; examples credited only
  where asked; where an example is asked, "Example must match the error" (2017).
- **Boolean simplification:** "Correct answer can be established using different steps / laws / rules / identities /
  dual relations." Right answer = full marks by any route. Wrong answer = 1 per correct identity applied, capped (max
  1 in 2023, max 3 or 4 in 2021 and 2024). De Morgan can be its own mark ("Candidate must use De Morgan's law", 2017;
  "1 mark for correct use of De Morgan's", 2024). The 2024 model names the law on every line.
- **Truth tables:** 1 per correct derived column, plus 1 for all input combinations (2017, 2021, 2023). Prove or
  disprove items say which rule holds.
- **Big O time (5):** 1 for each loop count (or the instructions outside the loop), 1 for the operation total
  ($n^2 + 2(n-1)$, $6n^2 + 2n$, $4n + 10$, $3n + 4$), 1 for "dominated by", 1 for the O(). "Calculations might
  include assignment operations but these will not affect overall time so ignore" (2017, SAM).
- **Big O graph (4):** complexity named, time axis, size axis, gradient or shape.
- **Big O memory (2):** "only uses one data structure, a one-dimensional array... constant O(1)" (2021 on); 2017
  accepted O(N) or O(1); SAM matrices 3N² → O(n²).
- **BNF:** 1 per correct rule; "Answer not correct if BNF notation used incorrectly"; 2024 adds "All notation correct
  Award 1 mark"; recursion rules must repeat the same item left and right (SAM). Syntax diagrams: 1 per correct
  element (boxes, terminals, loop arrow), "must have arrow" for repetition (2023).
- **Written algorithms (9):** 1 per feature, "One mark for each of the following up to a maximum of 9", with a
  full indicative solution in board pseudocode. Features: declare (with types), initialise, loop with terminating
  condition, comparison, move pointers / increment, swap via temp, recursion calls, guard (count > 0 before
  dividing), output. "Alternative solutions acceptable if correct."
- **Token tables (5):** all reserved words 1, unique hex tokens 1, all identifiers 1, data type column 1, unique
  tokens 1; SAM adds an output stream mark.
- **June 2025 adds:** a trace table marked 1 per row; banded 6 mark describe items (5-6 / 3-4 / 1-2); an 8 mark
  discussion banded 7-8 / 4-6 / 1-3; a binary search Big O to O(log n) with $\log_2 n + 4$ and $2\log_2 n$ marks; a
  12 mark recall essay (compilation stages) with four bands 10-12 / 6-9 / 3-5 / 1-2.
- **Extended response (12):** indicative content then bands **10-12 / 5-9 / 1-4** (2023, 2024; 2017's 10 mark
  essay used 8-10 / 4-7 / 1-3; SAM 9-12 / 5-8 / 1-4). Band 3 = sustained reasoning, balanced, justified with
  examples, synoptic, technical terms.

All nine live C1 schemes are now held (2018, 2019, Oct 2020 and 2022 added 24 Dec 2026). Extra conventions from
those four: essays 15 marks banded 11-15 / 6-10 / 1-5 (2018), 13 marks 10-13 / 5-9 / 1-4 (2019), 12 marks 9-12 / 5-8
/ 1-4 (2022); BNF "Must include _ / - / » for full marks" whenever the code has a separator; stack and queue
algorithms get 1 for adjusting the pointer and 1 for the full/empty message; scope and lifetime are 2 + 2 tied to the
named subroutines; Big O totals $2n^2 + n$ (2019), $n^2 + 5$ (Oct 2020), $n + 2n^2$ (2022).

### Spec points never examined on the eight live C1 papers

From the specification and the specimen: three-dimensional arrays and records as a question, 
compression ratio calculations, standardisation of languages, codes of conduct (SAM, and 2 marks in June 2025), IDE tools (SAM and June
2026 only), event-driven, visual and mark-up paradigms in depth, pilot changeover named in a scheme, counts and rogue
values in an algorithm, symbol table construction, code generation and optimisation in detail (2018 only), matrix or
cubic Big O (SAM only). Twin these from the nearest archetype. The spec's SQL list and diagram conventions (DFD, ER,
flowchart symbols; extended BNF must not be used) are in Appendix D of `resources/cs/spec/eduqas-cs-spec.pdf`.

## 7. Checklist before sending a question

1. `source` names the real question it twins ("2022 C1 Q7"). Topic uses the exact app topic name from `data.js`.
2. Command word and stem match the twin; wording bank phrases are copied exactly.
3. Part count and marks match the twin (within 1 mark per part); marks in the scheme add up.
4. Code stems use the board pseudocode in section 4, with no slips.
5. Boolean answers checked by truth table or sympy; tree traversals and path costs worked out by script or twice by
   hand.
6. BNF and algorithm schemes list each creditworthy rule or feature, not "correct BNF".
7. Rating set from the twin's rank (section 5).
