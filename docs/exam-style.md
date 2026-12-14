# Writing Maths questions in real Edexcel style

How a real Edexcel A level Maths (9MA0) pure paper reads, taken from five real papers: Paper 1 from June 2018, 2022,
2023 and 2025, and Paper 2 from June 2024. Use it for every Maths `exam` question, alongside `docs/question-format.md`
(how to write the maths) and `docs/topic-papers.md` (how papers are built). Question by question notes on the five
papers are in `docs/exam-style-papers.md`. They describe style only. Never copy a real question's wording or numbers.

**Read `docs/edexcel-replication.md` first.** It is the full guide to writing 1:1 twins of real questions, built from
every paper and school test Leith has sent, with each question broken down in `docs/papers/` (structure, mark split,
answer, rank, how to twin it). `docs/sources.md` lists every resource and what is still missing.

## The shape of a paper

- 14 to 16 questions, 100 marks, 2 hours. Every paper allows a calculator.
- A question is worth 3 to 13 marks, about 6.5 on average. Most are 4 to 9.
- About one question in five is a single part, worth 3 to 7 marks (a factor theorem `find k`, a definite integral
  `show that ... = ...`, a short proof, a small angle approximation).
- The rest have 2 to 4 lettered parts (a), (b), (c), (d). Two or three is normal. Five parts happens about once a paper.
- Parts are worth 1 to 6 marks, nearly always 1 to 5. A part over 6 marks is rare.
- Roman sub-parts (i), (ii) sit inside a letter and share its marks, for example "(a) Find (i) the coordinates of the
  centre of C, (ii) the radius of C" for 3 marks.
- Difficulty climbs through the paper: Q1 to Q4 are short and routine, the middle is mixed, and the last two or three
  questions are the long calculus ones (parametric or substitution area, implicit differentiation with a proof,
  differential equations), 9 to 13 marks.

## What a mark buys

| Marks on a part | What it asks for |
| --- | --- |
| 1 | State, write down, give a reason, interpret a constant, a limitation, one transformed point, write a limit as an integral |
| 2 | Verify a value, a short show that, one step from an earlier part, a set of values read off a sketch, evaluate a model |
| 3 | A standard find (centre and radius, f inverse, a tangent), a short proof, an iteration (x2 then the root) |
| 4 to 5 | The main show that of a question, solving a trig equation in an interval, a full integration, finding a complete model |
| 6 | A long find, such as a range of k from a discriminant, or an area built from several shapes |

## How a question is introduced

A question sets the scene in plain statements first and asks only in the parts.

- Name the object: "A curve C has equation ...", "The circle C has equation ...", "f(x) = ... where k is a constant",
  "Relative to a fixed origin O", "A sequence u_1, u_2, u_3, ... is defined by ...".
- Give the domain on the same line: `x ∈ ℝ`, `x > 0`, `0 <= t < 24`, `x ∈ ℝ, x != 3`.
- Give conditions as "Given that" and a short bullet list (written as separate lines starting with "•").
- Refer to a diagram as "Figure 1 shows a sketch of ...". About a third of questions have one.
- New information can arrive between parts, as its own sentence before the next part: "The line with equation
  y = 2x + k, k != 1 is also a tangent to C." then "(c) Find the value of the constant k."
- A part can begin with the lead in, then the command, split across the line: "Using part (a), (b) find ...",
  "According to the model, (a) find ...", "Using algebraic differentiation, (b) find ...".
- Never "Consider ...", never a question mark, never a chatty sentence. A sentence that ends in maths has no full stop
  ("Given that (x + 2) is a factor of f(x), find the value of k." is fine; "Show that 3 < alpha < 4" has none).

## Command words

| Words | Meaning on a real paper |
| --- | --- |
| Find, Calculate, Determine | Work it out. Determine is also used for yes or no checks with a reason ("Determine, giving a reason, whether or not the origin lies inside C"). |
| Show that ... | The answer is given. Used for a key result that a later part needs, so a student who cannot do it can still go on. Very common: 2 to 4 per paper are the hinge of a question. |
| Hence | Must use the previous part. "Hence or otherwise" allows another method. |
| Given that ... | Introduces a fact for the next part. |
| Verify that | Substitute and check, usually 2 marks. |
| Prove, Prove by contradiction, Prove by further differentiation | A full argument with a conclusion. |
| State, Write down | 1 mark, no working needed. |
| Express ... in the form ..., in partial fractions, as an integral | Rewrite into a named form. |
| Sketch | With key points or asymptotes labelled. |
| Explain, Give a reason, Interpret, Comment on the reliability, Evaluate the model, State a limitation | 1 or 2 marks of words, usually in modelling questions. |
| Identify and correct an error | A worked attempt is shown in a box; the student spots the slip. |

## Saying what form the answer takes

Real questions almost always say how to give the answer. Use the same phrases:

- "giving your answer in the form y = mx + c, where m and c are constants to be found"
- "where A is a rational constant to be found", "where a, b and k are constants to be found"
- "Find the exact value of ...", "Give your answer in simplest form", "as a fully simplified surd"
- "giving your answer to 3 significant figures", "to 3 decimal places", "to one decimal place", "to the nearest minute"
- "writing your answer in set notation"
- "Solve, for 0 <= theta < 180°, ... giving your answers to one decimal place"
- "You may leave your answer in factorised form."

## Calculator habits

Every paper allows a calculator, so questions stop it where the algebra is the point. Put this first line, word for
word, in 2 to 4 questions per 100 marks, usually exact integrals, trig identities and equations, proving a root and
exact log or exponential answers:

> In this question you must show all stages of your working.
> Solutions relying entirely on calculator technology are not acceptable.

Smaller versions inside a part: "Using algebra and showing all stages of working, find ...", "Using algebraic
differentiation", "Hence, using algebraic integration, find the exact area", "(Solutions based entirely on graphical or
numerical methods are not acceptable.)". Numbers in modelling questions are calculator friendly (2.60 m, £32 000,
gradient 0.0054); pure algebra questions have clean numbers so exact answers come out.

## Modelling questions

Three to five questions a paper are in a context (a tree's height, a car's value, a roller coaster, a harbour's depth,
bees and wasps, a plant cell). They follow the same pattern:

1. Describe the model with its variables and units: "The value, £V, of a car t years after ... is modelled by
   V = Ap^t where A and p are constants".
2. Give data as "Given that • ... • ...", then "find a complete equation for the model" (3 or 4 marks).
3. "According to the model," or "Using the model," find a value (1 or 2 marks).
4. "Interpret the value of the constant A", "State a limitation", "Comment on the reliability", "Evaluate the model,
   giving reasons" (1 or 2 marks each).

## Topics that are combined

Single-topic drill questions are rare. These pairings came up again and again:

- Differentiation with numerical methods: find a stationary point, show it satisfies x = g(x), then iterate.
- Sector and arc length with optimisation: show that a perimeter or surface area is `2r + k/r`, find r with algebraic
  differentiation, prove it is a minimum with the second derivative.
- Trig identity then equation: (a) show that an expression equals a simpler one, (b) hence solve a related equation in an interval.
- Parametric equations with integration: show the area is a given integral in t, then evaluate it exactly.
- Substitution with area under a curve, given the substitution.
- Partial fractions with a differential equation in context, then a limit of the model.
- Logs with exponential models and log-linear graphs (log V against t is a straight line).
- Circles with the discriminant: a line meets a circle at two points, find the range of k.
- Curve sketches with inequalities in set notation, and transformations of one point.
- Arithmetic series in context giving a quadratic in n, then "Hence state the number of weeks, giving a reason".
- Vectors with geometry: show a shape is a rhombus, or a triangle is right-angled and isosceles.
- Implicit differentiation with a normal, then prove the normal does not meet the curve again.
- Binomial approximation, why a value of x is not valid, then use it to approximate a surd.

## Turning this into Areté JSON

- One real question is one Areté `exam` question with `parts`, a total of 4 to 10 marks for most of them. Put the
  set-up text in `q` and each part in `parts[].q`. New information between parts goes at the start of the next part's
  `q`, as it would sit on the paper.
- Single-part questions use `scheme` instead of `parts`.
- Do not write the marks in the text. The app shows them.
- Write the calculator line at the start of `q` when it applies.
- Give `source` as the real question it twins, such as `"source":"2022 P1 Q15"`. Every exam style question needs
  one (see `docs/edexcel-replication.md`, section 8).
- Most questions in a batch should be multi-part and at least one should combine two topics. A batch of near-identical
  one-line drills ("Find the coefficient of x^3 in (2 - 3x)^7", then the same for x^4 in (2 - 3x)^8) is what not to send.

### Example: the same skill, drill style and exam style

Drill style (avoid):

> Consider the expansion of (1 - 2x)^7. (a) Find the coefficient of x^3. (b) Hence find the coefficient of x^3 in the
> expansion of (3 + x)(1 - 2x)^7.

Exam style (marks shown in brackets as on the paper; in Areté JSON they come from the scheme instead):

> f(x) = (1 + kx)^8 where k is a positive constant
>
> Given that, in the binomial expansion of f(x), the coefficient of x^2 is 7 times the coefficient of x,
>
> (a) show that k = 2 (2)
>
> (b) Hence find the first 4 terms, in ascending powers of x, of the binomial expansion of f(x), giving each term in
> simplest form. (2)
>
> (c) Use your expansion, with a suitable value of x which should be stated, to find an approximation to 1.02^8
> Give your answer to 4 decimal places. (2)

Answers: 28k^2 = 7 x 8k so k = 2; 1 + 16x + 112x^2 + 448x^3; x = 0.01 gives 1.1716. The shape is what matters: a
given answer, a Hence, an application and a stated accuracy.
