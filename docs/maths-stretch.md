# Maths stretch set

Pure questions **harder than a normal Edexcel A\***, using only what is on the 9MA0 specification. Leith asked for them on
23 Dec 2026, "in their own separate file, so they never affect my ratings or show up in normal papers".

## Where it is

- `maths-stretch.js`: the questions and mark schemes. The one file, made by the build below.
- `stretch.html`: the page that shows them on the exam sheet, one topic at a time, with a mark scheme under each question
  and a Print button. In the app, a Maths topic on the Topics wheel has a **Stretch** link when any question uses that topic. It
  opens `stretch.html#1.8.4`: the questions that use the topic, those mainly about it first.
- `stretch-topics.js`: how many questions use each topic, numbers only, so the wheel knows where to show the link.
- `tools/stretch/`: one module per topic, `lib.py` (the format and the checks) and `build.py`.

## Why it cannot touch ratings or papers

Papers, Qualifying, the bank and topic grades only see questions in `A.SEEDS.packs` or saved in the app's state
(`store.js`). `maths-stretch.js` sets `window.ARETE_STRETCH` instead, `index.html` does not load it, and `stretch.html` loads
no state. All it saves is your writing, on this device (`docs/write-on-questions.md`). Keep it that way: never add `maths-stretch.js` to `index.html` or `A.SEEDS` (`sw.js` only keeps a copy for offline), and never
use these questions to calibrate difficulty.

## The level

The rank is **S** on every question: above the A\* band (1900 to 2040), which the bank itself never goes past. The guide is
the 2025 Brampton Manor mock (`docs/brampton-mocks.md`), whose two S questions are a standard topic with an unusual twist
and a long chain. No Brampton question, set-up or set of numbers is reused. What makes these hard:

- two or three topics in one question, where the join is not pointed out
- letters instead of numbers, so a result has to be proved in general
- "find" where Edexcel would give the form, and few stepping stones
- a last part that needs the earlier result read in a new way

**The Pure golden guide applies here too** (`docs/pure-guide.md`, section 3): a question harder than A\* has to build on a real
9MA0 question and add a reasoning step that the real one does not have. No puzzles, no olympiad or TMUA tricks, no equations in
arcsin, and no part that repeats a real question. `tools/stretch/notes.py` names the real question for each one and the mark that
examiners see lost most often, and the build stops if either is missing or the real question is not in `docs/papers/`.

Each mark scheme ends with that real question, what makes this one harder, and where marks are lost. `topics` lists the Areté codes it uses, main one first.
A question is typically 11 to 15 marks. Schemes follow `docs/mark-schemes.md`.

## Solved twice

1. The mark scheme is worked by hand, line by line.
2. `check` in the topic module gets the same answers another way: numerical integration, root finding, brute force over
   integers, or simulating the model. `build.py` runs every check first and writes nothing if one disagrees.

**Checked on 23 Dec 2026** by a second Claude: all 78 questions worked again from the question alone, every answer matched
in SymPy, and the wording compared with the Brampton papers (only stock exam phrases are shared). Seven questions that were
no harder than a real A\* got a harder last part (two regions, against the current, when does it have a solution, ships, two
models, nearest point, fishing). Schemes no longer use the sum or product of roots, which is Further Maths.

**Checked again on 24 Dec 2026** against the live Brain notes. Eleven questions were replaced because they were puzzles or not in
the style of a 9MA0 paper (functional equations, a^b = b^a, nested cube roots, inverse tangent sums, whole-number tangents, runs of
integers, snooker reflections, integral equations). A proof that repeated June 2026 P1 Q15 was rewritten. Two integration by
substitution questions were added. Every dM1 now names the mark it depends on.
The new questions were then worked again by a second Claude and checked in SymPy. Three got a harder part (a factor for every k, a line
through a fixed point, two sums that are equal), one loose ratio was reworded, and three were matched to a closer real question. For
topics never examined on their own, such as the Year 1 binomial expansion, the page names the closest real question there is.

To change a question: edit its module, run `python3 tools/stretch/build.py` (needs `mpmath`), open `stretch.html`.

## Topics

One pull request per topic of the 9MA0 specification, February mock topics first, in the order the mock weights them
(`mocks.js`). Proof and differential equations are left off that mock, so they come last.

| Topic | Questions | Marks | Areté topics used |
|---|---|---|---|
| Integration | 12 | 154 | 1.2.2, 1.2.5, 1.2.7, 1.2.9, 1.3.1, 1.3.2, 1.4.2, 1.4.4, 1.5.4, 1.5.5, 1.5.6, 1.5.7, 1.6.3, 1.6.4, 1.7.2, 1.7.3, 1.7.4, 1.8.0, 1.8.1, 1.8.2, 1.8.3, 1.8.4, 1.8.5, 1.8.7 |
| Differentiation | 9 | 116 | 1.2.2, 1.2.4, 1.2.5, 1.2.6, 1.2.10, 1.3.0, 1.3.1, 1.3.2, 1.4.4, 1.5.0, 1.5.3, 1.5.4, 1.5.5, 1.6.3, 1.7.0, 1.7.1, 1.7.2, 1.7.3, 1.7.4, 1.8.1, 1.8.2 |
| Algebra and functions | 10 | 131 | 1.2.0, 1.2.1, 1.2.2, 1.2.3, 1.2.4, 1.2.5, 1.2.6, 1.2.7, 1.2.8, 1.2.9, 1.2.10, 1.4.1, 1.4.2, 1.5.5, 1.5.6, 1.6.0, 1.6.4, 1.7.2, 1.7.3, 1.8.2, 1.8.5 |
| Trigonometry | 9 | 111 | 1.2.1, 1.2.2, 1.2.4, 1.2.5, 1.2.10, 1.3.1, 1.4.2, 1.4.3, 1.4.6, 1.5.0, 1.5.1, 1.5.3, 1.5.4, 1.5.5, 1.5.6, 1.5.7, 1.5.8 |
| Sequences and series | 8 | 97 | 1.1.0, 1.2.4, 1.2.5, 1.2.10, 1.4.0, 1.4.1, 1.4.2, 1.4.3, 1.4.4, 1.4.5, 1.4.6, 1.5.2, 1.6.4 |
| Coordinate geometry | 7 | 91 | 1.1.0, 1.2.2, 1.2.3, 1.2.4, 1.3.0, 1.3.1, 1.3.2, 1.3.3, 1.5.0, 1.5.5, 1.5.6, 1.7.2, 1.7.4, 1.8.2 |
| Exponentials and logarithms | 6 | 73 | 1.1.0, 1.2.2, 1.2.4, 1.2.7, 1.2.10, 1.3.0, 1.4.4, 1.6.0, 1.6.1, 1.6.2, 1.6.3, 1.6.4, 1.6.5, 1.6.6, 1.7.2, 1.8.2, 1.8.7 |
| Vectors | 5 | 61 | 1.1.0, 1.2.2, 1.2.3, 1.3.0, 1.5.0, 1.10.0, 1.10.1, 1.10.2, 1.10.3, 1.10.4 |
| Numerical methods | 5 | 61 | 1.2.1, 1.2.2, 1.2.4, 1.4.1, 1.4.2, 1.5.0, 1.5.1, 1.5.6, 1.6.4, 1.7.3, 1.8.2, 1.9.0, 1.9.1, 1.9.2, 1.9.3, 1.9.4 |
| Proof | 4 | 51 | 1.1.0, 1.2.1, 1.2.2, 1.2.4, 1.2.5, 1.4.3 |
| Differential equations | 5 | 63 | 1.1.0, 1.2.2, 1.2.8, 1.2.9, 1.2.10, 1.3.0, 1.6.1, 1.7.2, 1.7.3, 1.7.4, 1.7.5, 1.8.0, 1.8.6, 1.8.7 |
