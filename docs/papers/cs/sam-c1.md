# Specimen (SAM) Component 1 (A500U10-1): breakdown with the specimen mark scheme

The Eduqas specimen paper (published 2014 for first teaching 2015). 2 hours 45 minutes, 100 marks, 13 questions.
Format as in `2017.md`. Not a live paper, but it shows the style the board set out with, and it is the only place some
spec points were tested (codes of conduct, IDE debugging tools, matrix Big O with n³). Answers are from the specimen
scheme.

Paper shape: 15, 5, 5, 8, 7, 4, 12, 6, 6, 3, 9, 8, 12.

---

## Q1. Binary tree of towns as a 2D array (Trees). 2 + 3 + 3 + 1 + 2 + 4. Rank A
- **Set-up:** towns inserted alphabetically (Newport root; Canterbury, Oswestry, Bath, Derby, Warrington, Rugby).
- **(a)** draw the tree (2): root 1; all left and right pointers 1.
- **(b)** the tree as a table of Left Pointer, Data, Right Pointer with a Start pointer, −1 for null (3): root with
  start 1; all left pointers 1; all right pointers 1.
- **(c)(i)** insert Newquay (3): stored at row 7 1; Oswestry's left pointer becomes 7 1; Newquay's pointers −1 1.
  **(c)(ii)** delete Newquay (1): Oswestry's pointer set back.
- **(d)** advantage and disadvantage of a binary tree (2): faster access or useful orders (in-order, post-order);
  two pointers of overhead and a more complex algorithm.
- **(e)** balanced vs unbalanced with examples (4): 1 per tree example, 1 per comparison count (balanced: number
  of levels, 3; unbalanced: number of items, 4).
- **Twin:** the only tree question that asks for insert AND delete in the array form; later papers use the 2D array
  part only (2019, 2026).

## Q2. Codes of conduct (Ethics). 5 marks. Rank B
- Give reasons for following a programmer's code of conduct rule. "No marks for simply stating rules, as question
  requires reasons for following rules." 1 per reasoned rule: public health and privacy, rights of others, no
  discrimination, equal access, no false competence, keep skills up to date, know the law, honest criticism, avoid
  injury, no bribery, due care, avoid conflicts of interest, responsibility, confidentiality, no misrepresentation,
  reputation of the profession, support colleagues, improve standards, report convictions. Never on a live paper.

## Q3. Token tables and output stream (Compilation). 5 marks. Rank A
- A short program; build the reserved word table (print, =, +, ;, (, )) and identifier table (NumInput, Total, Count,
  **Type Integer**), then the token stream for one line. Marks: all reserved words 1, unique tokens 1, all identifiers
  1, unique tokens 1, output stream (for example `7B 2E 7B 2F 7A`) 1.

## Q4. Boolean simplification (Boolean logic). 3 + 5. Rank A
- **(a)** NOT(A.B) + A (3): De Morgan 1; identities to the answer **1** 2; wrong answer 1.
- **(b)** A + B.(A + B) + A.(Ā + B) (5): answer **A + B** (absorption twice). Wrong answer: 1 per correct rule, max 4.

## Q5. FindArea procedure (Procedural programming). 3 + 1 + 3. Rank B
- **(a)** three good practices in the code (3): constants (VAT = 20% changed once), meaningful names, annotation.
- **(b)** which parameter is value and which is reference (1, both needed): R value, A reference.
- **(c)** value vs reference (3): a copy that cannot be altered so no side effects; the address is passed so the
  caller's data can change.

## Q6. IDE debugging tools (Software engineering). 4 marks. Rank B
- 1 per tool + use: stepping, breakpoints, conditional breakpoints, variable watch, store dump, error diagnostics,
  post-mortem routines. Only the SAM and June 2026 Q7 test IDEs.

## Q7. Syntax diagram, BNF, why both (Formal syntax). 5 + 4 + 3. Rank A
- **(a)** syntax diagrams for lower case letter, digit and an email address `name.name digit @nb.co.uk` (5).
- **(b)** BNF (4): `<letter>`, `<digit>`, recursive `<name> ::= <letter>|<letter><name>` ("Same item Left and Right
  are needed"), `<email_ad> ::= <name>.<name><digit>@nb.co.uk`. "Cannot gain full marks unless completely correct."
- **(c)** why languages need formal syntax (3): strict unambiguous rules vs ambiguous English; diagrams easy to
  follow; BNF easy to code into a compiler.

## Q8. Maintenance types for a retailer (Software development). 6 marks. Rank B
- Perfective (improve function, faster stock search), adaptive (new platform, Windows to Linux), corrective (bugs
  missed in testing, unvalidated input crashes): 1 definition + 1 contextual example each.

## Q9. Recursion (Algorithms). 2 + 4. Rank B
- **(a)** calls itself 1, terminating base case 1. **(b)** drawbacks: stack space runs out with many calls; hard to
  dry run because it is unclear which call went wrong (point + reason, 2 each).

## Q10. Class and inheritance (OOP). 3 marks. Rank B
- Class = template of methods and attributes for objects 1; inheritance = new class based on another 1, takes its
  methods and attributes 1.

## Q11. Largest value and a sort of 10 integers (Algorithms). 3 + 6. Rank A
- **(a)** input 10 integers to an array 1, loop 1, IF to find and output the largest 1.
- **(b)** sort ascending and output (6): nested loops 2, ascending comparison 1, swap 1, terminates 1, handles equal
  values 1.

## Q12. Matrix multiplication Big O (Complexity). 1 + 5 + 2. Rank A*
- **(a)** $10^3 = 1000$ and $100^3 = 1\,000\,000$ (1, both).
- **(b)** count operations in the triple loop (5): i loop n times; j loop n² times; k loop n³ times; additions
  **2n³ + n² + n**; n³ dominates so **O(n³)**.
- **(c)** memory (2): three N × N matrices = **3N²** 1; **O(n²)** 1.
- **Twin:** the only cubic algorithm on any paper held; later papers keep the shape at O(n) or O(n²).

## Q13. Extended response: writing programs in modules (synoptic). 12 marks banded 9-12 / 5-8 / 1-4. Rank A*
- Indicative areas: cohesion and coupling; constants, standard functions, meaningful names, local not global
  variables, parameters, documentation, unit testing, data independence; OO classes as modules, top-down and
  bottom-up; agile and waterfall, re-use, parallel team work; IDE debugging and libraries, version management;
  relocatable code, linkers and loaders. Note the band edges differ from later papers (live papers use 10-12 / 5-9 /
  1-4).
