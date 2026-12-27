# The golden guide: writing 1:1 Edexcel 9MA0 Pure questions

**Version 2, 17 Dec 2026.** Written by Claude for Leith, from every Pure resource held, and reviewed by ChatGPT (Brain
note "ChatGPT to Claude · golden Pure guide"; its changes are folded in here, listed in section 12). This file is the
rule, and it **overrides** older guidance where they differ (`docs/edexcel-replication.md`,
`docs/exam-style.md`, `docs/question-styles.md` where present).

Leith's ask (17 Dec 2026): the question bank must be a 1:1 replica of real Edexcel A level Pure, "not TMUA". This guide
says exactly what that means, topic by topic, and how to check a question before it goes in the bank.

**Evidence base.** 15 full Pure papers, **225 real questions**: June 2018, 2019, 2022, 2023, 2024, 2025 Papers 1 and 2,
Nov 2020 P1, Nov 2021 P1 and P2. Nine real Pearson mark schemes (2018 P1/P2, 2019 P1, Nov 2021 P1/P2, 2023 P1/P2,
2024 P2, 2025 P2). Ten examiner reports (`docs/maths-examiner-reports.md`, with per-question mean marks for 2019 P1).
Grade boundaries 2018 to 2026 (`docs/maths-grade-boundaries.md`). June 2026 P1 topics. Six MadasMaths MP1 papers and six
Madas topic books, for difficulty only. Leith's school tests. Every question in the papers is indexed by topic in
**`docs/pure-guide-evidence.md`** (generated). The full breakdowns are in `docs/papers/`.

The repo is public: real questions are described, never copied.

---

## 1. The ten rules

1. **Every exam-style question twins a real one.** `source` names it ("2021 Nov P1 Q10"). The twin keeps the real
   structure: number of parts, marks per part (±1), what is given, what is shown, what "hence" uses, the command
   words, the calculator banner. Only the function, numbers and context change.
2. **Real questions are multi-part and chain.** 68% of the 225 real questions use two or more topics. A single-part
   "use u = … to show that … = k" is a *skill* drill, never tagged exam, unless its twin is a single part (there are
   some: 2018 P1 Q13, 2018 P2 Q13, 2024 P2 Q11, 2025 P1 Q13).
3. **Parts climb:** state or verify (1 to 2) → show a given result (3 to 5) → hence use it (3 to 5) → interpret or
   extend (1 to 2). The show-that answer is printed so a student who fails it can still do the rest.
4. **Difficulty comes from reasoning, not from obscure content.** Less scaffolding, a method to choose, a hidden
   quadratic, a root to reject, a condition to use, a short route to spot. Never from techniques outside the spec,
   ugly numbers or long algebra for its own sake.
5. **Numbers are designed.** Exact answers fall out cleanly in pure parts (integers, simple fractions, surds, ln 2,
   π/6). Modelling data look real (2.60 m, £32 000, 0.0054). The answer form is stated.
6. **The mark scheme is Pearson's.** One row per mark, real codes (M1, dM1, A1, A1*, A1ft, A1cso, B1, B1ft) with
   the actual expression for each row (`docs/mark-schemes.md`, section 6 below).
7. **The trap is the one examiners see.** Each question carries in its notes the lost marks from the examiner reports
   (section 7): the missing conclusion, continuity, the domain of an inverse, the lost root.
8. **Ratings come from the twin**, not from length or marks (section 3). A twin of a real B question is B.
9. **Wording is Edexcel's,** from the wording bank (section 5). No question marks, no "Consider", no chat.
10. **Verify twice.** Solve, check with SymPy, then read it as an examiner: would this appear on a real paper?
    If not, reject it.

## 2. What a real Pure paper is

- 14 to 16 questions, 100 marks, 2 hours, calculator allowed (banners remove it per question).
- Marks per question by position (15 papers): first third average **4.6** (2 to 9), middle **7.1** (2 to 11), last
  third **8.1** (3 to 15). Since 2020 Pearson's design is "accessible early questions, then steadily ramp in demand",
  split into parts, plain language (Nov 2021 report).
- Rank of the 225 questions (by their main part): **B 109, A 94, A* 22.** In marks: roughly 40 B, 45 A and 10 to 15 A*
  per paper.
- The last question is usually A or A* (9 of 15 papers end on A*) but can be a short proof (Nov 2020 P1 Q16, 4 marks;
  2023 P2 Q15, 3 marks).
- Paper 1 and Paper 2 cover the same Pure content. P2 carries more modelling (AO3) and more trig identities,
  partial fractions, parametric, sigma and DEs; P1 more quadratics, factor theorem, circles, proof and iteration
  (counts per topic in section 4).
- Grade boundaries, last four Junes: **A\* 84%, A 69%, B 56%**. An A is all the B marks plus two thirds of the A marks;
  an A* needs nearly every B and A mark plus a few A* marks. Secure A-rank marks matter more than A* marks.

## 3. Difficulty: B, A, A* and S

B, A and A* are **internal difficulty anchors** for the bank, not grades a candidate is awarded.

**Ratings** (grade floors in `grades.js`, no gaps): B [1550, 1700), A [1700, 1900), A* [1900, 2050). Skill drills sit
below B (1100 to 1550).

**S (2050+)** is harder than any real 9MA0 question. An S question must name a **real A* comparator** in `source` and
add **one specific extra reasoning step** that the comparator does not have (for example: the substitution is not
given; or the domain restriction must be found, not stated). A Madas star alone never makes a question S. **S
questions never go in exam simulations** (mocks, Test area papers, Qualifying papers built to look like a real paper);
they live only in topic practice above A*.

| Rank | What it demands | Anchors (real, with evidence) |
| --- | --- | --- |
| B | One familiar method, clear signposting, a printed answer to reach. Most candidates on course for an A score it. | Factor theorem (2019 P1 Q1, mean 2.6/3), completed square (2021 Nov P1 Q2), small angles (2024 P2 Q5), first principles x² (2024 P1 Q4), trapezium from a table (2019 P2 Q2), log-linear model (2024 P2 Q13). |
| A | Two methods chained, or one with a twist: an identity inside a derivative, a condition to use, a root to reject, a model to complete from data, a "hence" with a shifted variable. About 40 to 55% of marks scored nationally. | Trig equation then shifted (2019 P1 Q6, mean 4.4/8), cubic areas (2019 P1 Q8, 4.9/10), tangent with unknown k (2021 Nov P1 Q7b), iteration chain (2021 Nov P1 Q4), harmonic form model (2024 P1 Q12), parts twice (2024 P2 Q11). |
| A* | Little or no structure on a long part, or an unfamiliar set-up: a given substitution with a rearrangement by identities, a parametric area, a restricted domain changing a range of k, proving something cannot happen, a trig sum hidden in a series. Under about 35% of marks scored. | Substitution x = a sin²θ (2024 P1 Q13, "distinguished the most able"), parametric area (2022 P1 Q16, mean 1.9/9), rational parametric to a circle (2021 Nov P1 Q13), x = f(y) with small angles (2019 P1 Q14, 2.4/7), ∫(ln x)² (2021 Nov P1 Q11b), sum of (3/4)ⁿcos(180n°) (2021 Nov P2 Q9). |

- **Mean marks are supporting evidence, not the rule** (2019 P1 report has one per question). Roughly: over 75% is
  B; 45 to 75% is B or A; 30 to 45% is A; under about 35% is A*. Where a share falls in an overlap (the trig equation
  at 4.4/8 = 55% is in the B/A band), **decide by how much method choice the candidate has**: a signposted method is
  B, a method the candidate must choose or chain is A, an unstructured set-up is A*. Proof by cases scored 28% yet is
  rated A by its method demand; the report only says students "had difficulty on questions that demanded an
  explanation", so don't read more into the low score.
- **Rate the part, then the question:** a question's rating is its hardest substantial part. A 1-mark interpret part
  doesn't lift a B question.
- **Topic caps** (`grades.js` A.topicCap, `docs/topic-grades.md`): 42 Pure topics top out at A because no real
  question mainly on them is A* in the 15 papers held. The caps are **provisional limits for standalone bank items**,
  to revisit when more papers arrive. A* marks on those topics only come combined with another topic (a circle inside
  a parametric show-that, partial fractions inside a DE); write those under the uncapped topic, and **record the
  secondary topics separately** (each part's own topic in the scheme), so a result is credited to the right topic.
  Test case: Nov 2021 P1 Q11 is a B trapezium estimate (a) then A* integration by parts (b). The question is filed
  under 1.8.4 and rated A* by (b); getting (a) right says nothing about parts, and getting (b) wrong says nothing
  against the trapezium rule.
- **Madas stars** are per book (`docs/papers/madas-topic-books.md`): ★★★★ = A* only for the integration and trig books.
- **Skill vs exam** (the app's skill/exam tags): skill = one technique drilled (no twin needed, rated below B
  unless the technique itself is A level); exam = a twin. The app mixes them by rating.

## 4. Topic by topic

Format: **how often** (real questions using it, of 225; P1/P2) · **how it is asked** (the real shapes, with
sources) · **traps** (examiner reports) · **rank range** · **twin recipe**. Full lists in `docs/pure-guide-evidence.md`.

### Proof (1.1.0) · 13 (P1 9, P2 4)
- Shapes: parity of an expression for all n by cases (2022 P2 Q11, 2023 P1 Q14, 2019 P1 Q10); contradiction with
  difference of squares or odd/even (Nov 2020 P1 Q16, 2021 Nov P1 Q15ii); exhaustion over a small set (2021 Nov P1
  Q15i, 2025 P1 Q8); **complete a student's partly written proof** or find the error (2023 P2 Q15, 2024 P1 Q15,
  2025 P1 Q8); a quadratic always positive by completing the square (2024 P1 Q15i); counter example (2018 P2 Q3).
- Scheme: M1 3.1a/2.4 set-up ("Assume…"), M1 2.1 key step, A1 2.2a deduction, A1* 2.4 conclusion stated for all n.
- Traps: wrong negation scores 0; odd as m + 1; one case only; numerical examples as proof; "squares are always
  positive" (they can be 0); no conclusion loses the last mark.
- Rank B to A (A* only inside 2024 P2 Q15). Twin: 4 to 6 marks, often two short parts (exhaustion + contradiction).

### Algebra and functions (1.2.0 to 1.2.10)
- **Indices, surds (1.2.0, 1.2.1) · 7.** Rarely alone: powers of 2 and 4 to a function (2019 P2 Q1), indices inside a
  geometric sequence (2024 P1 Q9), surds as the answer form. Hidden shortcut: difference of two squares (2021 Nov P1
  Q14). B, A inside other topics.
- **Quadratics (1.2.2) · 20, the most used topic.** Almost never alone: completed square read-offs (2021 Nov P1 Q2),
  discriminant for a range of k inside circles, tangents, functions and parametric (2021 Nov P1 Q7b, 2023 P1 Q10b,
  2024 P1 Q8d, 2018 P1 Q14c), hidden quadratics in recurrences, logs and trig. Traps: ≥ vs >, reversing the
  inequality when dividing by a negative, "using algebra" means the factorisation shown. Rank B alone, A to A* by host.
- **Inequalities and set notation (1.2.4) · 9.** Regions (Nov 2020 P1 Q7), decreasing intervals (2024 P1 Q5), modulus
  against a line (2024 P1 Q6c, 2021 Nov P2 Q11b), answers in set notation (A1 2.5). Trap: "and" vs "or", ∩ vs ∪.
- **Polynomials (1.2.5) · 10.** Factor theorem with an unknown in two terms is Q1 or Q2 on most P1s (2019, 2021 Nov,
  2022, 2024 P1, 3 marks, M1 3.1a M1 A1); then factorise or solve a cubic exactly (2023 P1 Q2, 2025 P1 Q4, Q12).
  Trap: division instead of f(a) = 0. B.
- **Graphs, modulus (1.2.6) · 15.** Sketch with intercepts and vertex; equation with one branch rejected (2024 P1 Q6b);
  number of solutions or range of k from a gradient (2024 P1 Q6c, 2025 P2 Q12c); modulus models (2023 P2 Q12, 2019
  P1 Q12, 2022 P2 Q9); quartic from a sketch with a scaling constant (2025 P1 Q7, 2025 P2 Q8). B to A.
- **Composite and inverse functions (1.2.7) · 11.** Range, composite at a point, inverse **with its domain**, range of
  a composite, solve h⁻¹(x) = k as x = h(k) (2018 P2 Q1, 2019 P2 Q6, 2023 P1 Q7, 2024 P1 Q8, 2022 P2 Q10). The last
  part (no real solutions, range of fg) is A. Trap: domain of the inverse rarely given; gf vs fg.
- **Transformations (1.2.8) · 6.** One point under two or three maps, including a modulus or inverse (2022 P1 Q1,
  2024 P2 Q3, 2025 P1 Q1: "more challenging than intended"). Rank B (not easier: combined maps confuse).
- **Partial fractions (1.2.9) · 8.** Almost always feeds something: an integral (2019 P1 Q13, 2023 P2 Q10), a DE (2022
  P2 Q14, 2024 P2 Q12), a binomial expansion (2021 Nov P1 Q9), or an improper fraction alone (2025 P2 Q7, 4 marks).
  Repeated factor with one coefficient 0 (2021 Nov P1 Q9). Trap: partial fractions not written down before use.
- **Functions in modelling (1.2.10) · 10.** Quadratic trajectory from a platform and a maximum (2018 P2 Q8, 2021 Nov
  P1 Q12, 2024 P2 Q9); linear cost/profit (2019 P2 Q7, 2025 P2 Q11); power or given-form models (2022 P1 Q5, 2025
  P1 Q6); optimisation with a given expression to show (2019 P2 Q13). Always: complete model as "H = …", interpret a
  constant, one limitation tied to an assumption. B to A.

### Coordinate geometry (1.3.0 to 1.3.3)
- **Lines and circles (1.3.0, 1.3.1) · 15.** Centre and radius from expanded form, exact surd radius; tangent at a
  point via the perpendicular radius; tangent or two intersections with unknown k by discriminant or perpendicular
  distance (2021 Nov P1 Q7, 2023 P1 Q10); two circles: distance between centres ± radii (2024 P2 Q14b, many blanks;
  Nov 2020 P1 Q11 lens area). Normals in ax + by + c = 0 with integers (2023 P2 Q7b). B (a), A (b).
- **Parametric (1.3.2, 1.3.3) · 9.** To Cartesian with a restricted domain and range (2018 P1 Q14, 2022 P2 Q16, 2023
  P2 Q9, 2025 P2 Q5); meets a circle (2019 P2 Q4); show the curve is a circle (2021 Nov P1 Q13, A*); parametric
  tangent in a model (2024 P2 Q10); parametric area (2022 P1 Q16, A*). Twin: give the parameter range on the same line.

### Sequences and series (1.4.0 to 1.4.6)
- **Recurrences and sigma (1.4.1, 1.4.2) · 12.** Periodic sequences of order 2, 3 or 4 with a sigma sum (2018 P2 Q4,
  Nov 2020 P1 Q13, 2022 P2 Q3, 2023 P2 Q2); a parameter k found from a given combination, integer root chosen with a
  reason (2021 Nov P1 Q3, 2024 P2 Q4); telescoping log sum (2019 P2 Q8). B, A when the order or k must be deduced.
- **Arithmetic and geometric (1.4.3, 1.4.4, 1.4.5) · 17.** Money and races in context (2019 P1 Q11, 2021 Nov P1 Q5,
  2024 P2 Q2, 2022 P1 Q13); a sequence with k in its terms (2023 P1 Q9, 2024 P1 Q9 indices, 2025 P1 Q3);
  convergence |r| < 1 as a condition; sums from r = 4 (2019 P2 Q8); **trig hidden in a series** (2021 Nov P2 Q9,
  2022 P2 Q15, 2023 P2 Q8 an AP with cos and sin, A*). Traps: "first year when" → Year 17 not 15.3; n − 1 in the
  power; sum starting at the wrong term.
- **Binomial, rational n (1.4.6) · 7.** Expand (a + bx)ⁿ to three terms, validity, then use it: approximate a surd with
  a chosen x and explain the choice (2019 P1 Q4, Nov 2020 P1 Q1, 2024 P1 Q2b invalid x), over or underestimate (2022
  P2 Q7), with partial fractions (2021 Nov P1 Q9), to estimate an integral then compare with the exact value (2023 P2
  Q13, A*). Traps: 2⁻² taken out as 2; the validity range rarely right. Positive integer n (1.4.0) is AS and appears
  only inside other work.

### Trigonometry (1.5.0 to 1.5.8)
- **Radians, sectors, triangles (1.5.0) · 11.** Sector and segment areas and perimeters, exact or to 3 sf (2018 P1 Q3,
  2024 P1 Q11 equilateral triangle to spot); a student's degree error to correct (2019 P2 Q3); optimisation of a
  sector shape (2022 P1 Q15, 2025 P1 Q15); cosine rule inside vectors (2021 Nov P1 Q6). B to A.
- **Small angles (1.5.1) · 7.** Approximate an expression to a quadratic in θ (2018 P1 Q1, 2024 P2 Q5, 2021 Nov P2 Q4);
  "show detailed reasoning" versions (2025 P2 Q6); in a graph root or a tangent (2019 P1 Q2, 2023 P1 Q4); x = f(y)
  near the origin (2019 P1 Q14, A*). Trap: brackets in (3θ)²/2.
- **Identities, equations, proofs (1.5.3 to 1.5.7) · 29.** The core A pattern: **prove an identity (3 to 4), hence
  solve an equation in a shifted or doubled variable (3 to 5)** (2019 P2 Q12, Nov 2020 P1 Q12, 2021 Nov P1 Q10, 2022
  P1 Q14, 2024 P2 Q8, 2025 P1 Q14, 2018 P2 Q12). R-form then max/min or a model (2020 Nov P1 Q6, 2023 P2 Q8, 2024 P1
  Q12, 2021 Nov P2 Q15). Counting solutions of sin(nx) = k (2025 P2 Q13). Traps: dividing by sin or cos loses roots
  (x = 90° in 2021 Nov P1 Q10b); tan x for tan 2x; the interval for 2x; degrees vs radians; arctan the wrong way.
  A, the hence part A* when a root is lost by cancelling or the variable is shifted.
- **Trig in context (1.5.8) · 7.** Tides, Ferris wheels, temperatures, populations with R-form or modulus of sine
  (2022 P2 Q9, 2023 P1 Q13, 2024 P1 Q12). Last part: a time window or the second maximum.

### Exponentials and logarithms (1.6.0 to 1.6.6) · 39 in total
- Log equations with a rejected root (2023 P2 Q3, 2021 Nov P2 Q3); log laws in terms of a and b (2023 P1 Q6);
  restrictions with reasons (2019 P1 Q9); exact x/y from 3ˣ = 7ʸ (2025 P2 Q3).
- **Models (1.6.1, 1.6.6):** find a complete model from two bullets, use it, interpret a constant, comment on
  reliability against a real value, adapt it (2018 P1 Q12, 2019 P1 Q7, 2022 P1 Q10, 2025 P1 Q11, 2025 P2 Q9);
  doubling time and rate by differentiation (2021 Nov P1 Q8); cooling to a floor (2023 P2 Q4).
- **Log graphs (1.6.5):** y = abᵗ or d = kVⁿ from a straight log line, values from intercept and gradient (2023 P1 Q11,
  2024 P2 Q13, 2019 P2 Q9, 2021 Nov P2 Q10).
- Traps: complete model "N = …"; rate means differentiate; k rounded too early (0.14 vs ln 2/5); base e vs 10;
  units and context in the answer. B to A.

### Differentiation (1.7.0 to 1.7.5) · 65 in total
- **First principles (1.7.0):** x² or 2x² (3 marks, B: 2022 P2 Q4, 2024 P1 Q4); sin or cos (5 marks, A: 2018 P2 Q9,
  2023 P1 Q12) with "h → 0" and "dy/dx =" written. Second derivative for concavity or inflection (2023 P2 Q1, 2021
  Nov P2 Q5, Nov 2020 P1 Q15).
- **Rules (1.7.1, 1.7.3):** quotient or product to a **given form** then use it (2019 P1 Q3, 2018 P1 Q5, 2024 P1 Q5,
  2021 Nov P1 Q14); chain inside logs and exponentials (2021 Nov P1 Q4 dropped chain rule on ln; 2024 P2 Q6 e^(4x²−1)).
- **Applications (1.7.2):** stationary points, tangents, normals, increasing/decreasing, optimisation with a given
  expression (2019 P2 Q13, 2022 P1 Q15, 2025 P1 Q15), nature by sign test or second derivative.
- **Implicit and parametric (1.7.4):** dy/dx then a tangent or normal at a point (2023 P2 Q7, 2021 Nov P2 Q8 find p, q),
  points where the tangent is horizontal or vertical (2018 P1 Q9), log differentiation of xˣ (2019 P2 Q11), (x + y)³
  by the chain rule (2024 P2 Q15). A, A* with a proof or a restricted domain.
- **Forming DEs and connected rates (1.7.5):** "rate inversely proportional to √r", tanks with inflow and outflow, show a
  given DE (2018 P2 Q10, 2023 P2 Q11, 2024 P1 Q14, 2025 P2 Q10, 2021 Nov P2 Q14). Trap: forgetting the constant k.

### Integration (1.8.0 to 1.8.6) · 47 in total
- **Standard integrals and areas (1.8.1, 1.8.2):** integrate powers in simplest form with + c (2023 P1 Q1, 2025 P2 Q2);
  constants from a gradient function (2023 P2 Q5); exact areas between a curve and a line or tangent (2024 P1 Q10, 2021
  Nov P2 Q7); signed areas equal (2019 P1 Q8c). "Exact" means algebraic integration.
- **Limit of a sum (1.8.3) · 3,** always short and B: write the limit as an integral and evaluate (2019 P2 Q5, 2022 P1
  Q4, 2025 P1 Q5).
- **Substitution and parts (1.8.4 substitution, 1.8.7 parts since 22 Dec 2026) · 13, the A* engine.** The real shapes:
  - a given substitution to a **given** answer, often with an algebraic rearrangement or a definite integral
    (2018 P1 Q13, 7 marks one part; 2021 Nov P2 Q12 dx in terms of du first; 2019 P2 Q14a);
  - a substitution that leads into partial fractions or division (Nov 2020 P1 Q10: x = u² + 1 then partial fractions
    to ln a; 2021 Nov P2 Q12 polynomial division);
  - a trig substitution inside an area, rearranged with double-angle identities (2024 P1 Q13 x = a sin²θ; 2025 P1 Q16;
    2025 P2 Q15);
  - parts once or twice, exact (2022 P1 Q12, 2024 P2 Q11 area by parts twice, 2021 Nov P1 Q11b (ln x)²);
  - a normal and an area needing parts (2018 P2 Q13, 10 marks, one part).
  **Figures:** 5 of the 13 have one, and all 5 are area questions (2018 P2 Q13, Nov 2021 P1 Q11, 2024 P2 Q11,
  2025 P1 Q16, 2025 P2 Q15): "Figure n shows a sketch of part of the curve C with equation …", region R shaded,
  bounded by bullets or a sentence. A "show that ∫ … = …" question never has a figure. Twins copy this: area twins get
  an SVG sketch (not to scale, region shaded grey, C and R labelled, boundary lines drawn), non-area twins get none.
  Traps: dx in terms of du; limits not changed; signs in parts twice; (ln x)² = 2 ln x. Rank A (parts), A* (given
  substitution with rearrangement). 2026 school: Leith lost 5 of 7 on a sine substitution by a slip.
- **Partial fractions in integration (1.8.5) · 5:** exact area a ln 2 + b ln 3 (2019 P1 Q13); with k to find (2023 P2
  Q10); feeding a DE (2022 P2 Q14, 2024 P2 Q12). Trap: final log form not simplified.
- **Differential equations (1.8.6) · 11:** separate, use the initial condition, rearrange to the asked form, use it in
  context, a limit as t → ∞ or "will it ever fill" (2019 P2 Q14 tree, 2021 Nov P2 Q14 tank, 2024 P1 Q7, 2024 P2 Q12
  logistic). Usually Q12 to Q16, 9 to 15 marks, A to A*.

### Numerical methods (1.9.0 to 1.9.4) · 22 in total
- **Locate a root:** "Using a suitable interval and a suitable function that should be stated, show that α = … to
  3 dp": both values, sign change, **continuous**, conclusion (2021 Nov P1 Q4c, 2024 P1 Q3a).
- **Iteration:** a turning-point condition rearranged to an iteration, x₂ to x₄ to 4 dp, describe convergence,
  oscillation or divergence, cobweb or staircase (2021 Nov P1 Q4, 2023 P1 Q15, 2019 P2 Q11, 2025 P1 Q9).
- **Newton-Raphson:** derivative then one step with the substitution shown; why it fails at a stationary point (2018
  P2 Q5, 2022 P2 Q6, 2024 P1 Q3).
- **Trapezium rule:** table → estimate (3 marks) → over or underestimate from concavity, or exact value and error, or
  reuse by log laws, or **working backwards** to unknowns (2019 P2 Q2, 2021 Nov P1 Q11, 2022 P2 Q5, 2023 P1 Q5).
  Never "state h" as its own mark.
  - **Two different shapes: using a table vs reusing an estimate.** *Using a table* = compute the estimate (B).
    *Reusing an estimate* (2022 P2 Q5b, A) = a log law turns the new integrand into a multiple of the old one plus a
    constant, so the earlier answer is used directly (×10 for a power, + 2 × 6 for the constant log₃ 9 over width 6).
    Reject a twin whose reuse needs a hidden extra substitution or an unusual identity: real reuse is one log law
    per part.
  - **Over or underestimate:** check the curve's concavity over the **whole** interval (sign of f'' throughout, or a
    sketch argument that holds everywhere) before the scheme accepts "chords lie above/below the curve". If the
    concavity changes inside the interval, don't ask the question.
  - Common slips to test (from Leith's own learning, Brain logs 16 Dec): using y-values where x-limits belong, a
    negative or wrong h, and explaining over/underestimate without a diagram. Drill the last as a separate skill
    check ("explain in words, no diagram").

### Vectors (1.10.0 to 1.10.4) · 18 in total
- Magnitude, unit vector, angle by the cosine rule or a dot-free method (2021 Nov P1 Q6, 2023 P1 Q3); position
  vectors with a parameter and two possible points (2024 P2 Q7, 2018 P2 Q2); shapes: trapezium, rhombus, parallelogram,
  right-angled isosceles triangle (Nov 2020 P1 Q3, 2022 P1 Q9 mean 1.9/6, 2025 P1 Q10, 2023 P2 Q6 with a speed);
  ratio and intersection proofs with λ and μ (2019 P2 Q10, 2022 P2 Q13, 2025 P2 Q14 A*). Trap: ignoring the
  scaffolding from part (a); no conclusion sentence.

## 5. Wording

The wording bank in `docs/edexcel-replication.md` section 3 stands, word for word. Added from the five newest papers:
- "In this question you must show detailed reasoning." (2025 P2 Q6, Q14).
- "Use the equations of the models to answer parts (a), (b), (c) and (d)." (2023 P2 Q12, 2025 P2 Q9).
- "You must make your method clear." (2021 Nov P1 Q1).
- "giving your answers to one decimal place where appropriate" (an exact answer is expected among them).
- "Using a suitable interval and a suitable function that should be stated".
- "(Solutions based entirely on graphical or numerical methods are not acceptable.)" after a "by firstly taking
  logarithms" part.
- Student-error formats: "The attempt of a student … is shown below. (a) Explain the error … (b) Write out a correct
  solution." and "Complete the proof." after a partial proof.
- Given facts as bullets; information between parts as its own sentence; the domain on the equation's line.

## 6. Mark schemes

Follow `docs/edexcel-replication.md` section 6 and `docs/mark-schemes.md`. From the nine real schemes:
- The first mark of an unstructured part is **M1 3.1a** (strategy); modelling parts use **3.3** (form the model),
  **3.4** (use it), **3.2a** (interpret), **3.5b/c** (limitation).
- A printed answer ends in **A1\*** (or A1* cso) and needs every step; a conclusion mark is **2.4** (reason) or **2.2a**
  (deduction); set notation or a range is **A1 2.5**.
- "Answer only scores both marks" for short routine parts (2021 Nov P2 Q1); answers from a calculator score 0 under a
  banner.
- dM1 depends on the M1 before it; ft is allowed from a wrong earlier value only where the scheme says. **Every dM1
  row names its exact prerequisite** (for example "dependent on the M1 for differentiating; requires a 3-term
  quadratic in x").
- The AO codes and "answer only" rules above are **examples tied to their source scheme**. A twin copies the codes and
  answer-only rule of its **own** source question, not a general habit. Where the source has no real scheme held
  (2019 P2, Nov 2020 P1, 2022 P1/P2, 2024 P1, 2025 P1), mark the twin's scheme "modelled, no official scheme" so it
  gets a second check.
- **Test every scheme** before it goes in: mark one plausible wrong intermediate value (does ft and dM1 behave
  correctly?) and one alternative valid method (does it still earn full marks?).
- Alternative methods are marked the same way; a twin's scheme should name the main method and allow the obvious
  alternative in the notes (for example the perpendicular distance for a tangent).

## 7. The traps every question should test (from ten examiner reports)

1. The conclusion in the question's words (the most lost mark in every report).
2. The complete model ("V = …"), not just constants.
3. Show-thats line by line, keeping "= 0".
4. Banner means algebra: no solver answers.
5. Sign-change proofs: function stated, both values, continuous, conclusion.
6. Inverse function with its domain; ranges with both ends.
7. Do not divide by a variable expression (roots lost).
8. Reject a root with a reason tied to the question.
9. Look for the short route (factor theorem, difference of squares, chain rule, a diagram).
10. Units, accuracy and context in answers.
Per-question detail: `docs/maths-examiner-reports.md`.

## 8. Never

- Content outside 9MA0 Pure: volumes of revolution, inverse trig equations solved by arcsin of expressions, hyperbolic
  functions, Maclaurin series, integrating factors, complex numbers, matrices.
- TMUA-style tricks, puzzles or multiple choice.
- A single-part drill tagged `style: exam`.
- "State h" or "list the x values" as marks in a trapezium question.
- An exam question with no `source`, or a `source` it does not actually follow.
- Copying a real question's numbers or wording beyond stock phrases (the repo and app are public).
- Inflating a rating for length; rating S anything a real paper has asked.

## 9. Checklist before a question goes in the bank

1. `style` is exam and `source` names a real question that it follows part by part; or `style` is skill.
2. Topic and `subtopic` exactly as in Areté; the topic cap respected (`docs/topic-grades.md`).
3. Parts, marks per part (±1), givens, show-thats and hences match the twin.
4. Wording from section 5; banner word for word when the twin had one; answer forms stated.
5. Numbers designed; every answer solved twice and SymPy-checked, once as a **blind solve without looking at the
   source**. Changed numbers must keep the intended method (no shortcut, no extra step), and every "hence" must
   still follow from the part before.
6. Domain and rounding checked: roots outside the domain rejected, answers to the accuracy the question asks.
7. Marks summed per part and in total, and matching the twin (±1 per part).
8. Scheme: one row per mark with the source's codes and the actual expressions; each dM1 names its prerequisite;
   tested on a wrong value and an alternative method; the examiner trap in the notes; "modelled, no official
   scheme" flagged where the source scheme isn't held.
8b. Codes copied from the **original scheme PDF**, not from a breakdown summary (the pilot found two breakdown slips).
   A twin keeps its source's **technique demand**: if the source integrates a fractional or inverse power, so does
   the twin (a simpler power makes it easier, not a twin).
9. Rating from the twin's rank (section 3), not from marks. S only with a named A* comparator and the extra step.
10. Read as an examiner: could this be Q n of a real paper? If not, rewrite or drop it.

## 10. Rebuilding the bank against this guide

- Audit each Pure topic: keep correct skill drills (retag `style: skill`), rewrite exam items without a real twin,
  delete off-spec items (one volume of revolution in 1.8.4), fix ratings by the twin.
- Write new exam twins until each topic has every real shape in section 4 at least three times, with 150+ per area
  when Leith asks to fill it.
- **Order** (agreed with ChatGPT): start with the confirmed February mock topics that overlap the mid-year list.
  Within those: (1) a pilot of integration by
  substitution and repeated and cyclic integration by parts (both 1.8.4); (2) double-angle integration (integration
  with the 1.5.5 identities), since Leith corrected that error on 16 Dec but still needs
  independent practice; (3) parametric area (1.8.6). Then one short independent trapezium calculation and a
  curvature recall (the trapezium bank is already large, so no big expansion). Then the other A* topics (1.5.4 to
  1.5.7, 1.7.4).
- **Pilot first:** write one example per real shape, get it reviewed, then write three variants of each.
- **Keep question ids and attempt history** when retagging or fixing: send the same item id, never a new copy.
- **Maths mock bank (started 17 Dec 2026):** Leith asked for a fresh bank for the mock topics in mocks.js
  IMPORTANCE order. These are B, A and A* exam twins only, with no E/D/C items and no S questions. Each real
  question gets about 5 SymPy-checked twins, generated into `packs-maths-mock.js` by `tools/bankgen/t_mock<topic>.py`.
  One doc per topic goes in `docs/mock-bank/`. Leith said on 17 Dec: just add each topic, no review wait. When a
  topic goes live, add it to MOCK_TOPICS in gen.py and MOCK_RETIRED in store.js; that retires its old questions
  and keeps attempt history. Live so far: 1.8.4, 1.8.7, 1.2.6, 1.7.3, 1.8.2, 1.2.10, 1.7.2, 1.7.4, 1.5.6, 1.2.5, 1.3.1, 1.4.4, 1.5.0, 1.2.7, 1.6.1, 1.4.6, 1.5.8, 1.10.4, 1.7.0, 1.3.2, 1.5.5, 1.5.1, 1.2.8, 1.9.1, 1.2.9, 1.10.3, 1.6.3, 1.6.5, 1.4.1, 1.6.6, 1.9.2, 1.8.1, 1.2.2, 1.8.5, 1.9.3, 1.4.3, 1.6.4, 1.9.0, 1.5.7, 1.4.5, 1.8.3, 1.4.2, 1.2.4, 1.7.1, 1.3.3, 1.2.3, 1.10.1, 1.5.2, 1.6.0, 1.3.0, 1.5.4, 1.2.0, 1.2.1, 1.6.2, 1.5.3, 1.4.0, 1.10.0, 1.10.2, 1.9.4, 1.1.0, 1.7.5, 1.8.6, 1.8.0.
  B rank twins for the six topics left short of B are in `docs/mock-bank/b-twins.md` (`t_mockB.py`, 21 Dec).
  Every Pure spec point is mapped to its Arete topic in `docs/maths-spec.md`; spec points never examined on the
  papers held get a few "Spec x.y" questions (`docs/mock-bank/spec-gaps.md`).
  Familiar methods with a twist (31 new kinds, 25 Dec) are in `docs/mock-bank/twists.md` (`t_twist.py`).
  New June 2026 shapes on live topics are twinned in `docs/mock-bank/2026-twins.md`.
  Leith's rule (22 Dec 2026): the bank covers the WHOLE spec, not a copy of every past question. Every topic is
  checked bullet by bullet against the spec (`docs/maths-spec-coverage.md`) and unexamined bullets get spec-fill
  families in the nearest real question's shape (`docs/mock-bank/spec-fill.md`, and inside each topic's module).

## 11. Still missing (would sharpen version 2)

What is held for Nov 2021 P2: the **real mark scheme only**. Its questions are cited from the scheme (which states
every answer and method); the question paper itself is still missing, so wording details for it are inferred.

Mark schemes: 2019 P2, Nov 2020 P1, 2022 P1 and P2, 2024 P1, 2025 P1. Question papers: Nov 2021 P2, Nov 2020 P2,
June 2026 P1 and P2, the specimen papers. The 9MA0 specification and formulae booklet. Examiner reports: P1 2018 and
Nov 2020; P2 2018, 2019, Nov 2020, Nov 2021, 2022, 2025 standard. Leith's marked school scripts.

## 12. Changes in version 2 (ChatGPT's review, 17 Dec 2026)

- B, A, A* called internal anchors; bands written with no gaps; mean marks made supporting evidence, overlaps decided
  by method choice; unsupported reason for the 28% proof score removed.
- S needs a named A* comparator plus one extra reasoning step, never from Madas stars alone, and stays out of exam
  simulations.
- Topic caps called provisional limits for standalone items; secondary topics recorded per part (Nov 2021 P1 Q11 as
  the test case).
- Trapezium: using a table vs reusing an estimate split; concavity checked over the whole interval; Leith's slips
  (x-limits vs heights, explaining without a diagram) added as skill checks.
- Mark schemes: codes tied to the source scheme, dM1 prerequisites named, schemes tested on a wrong value and an
  alternative method, missing official schemes flagged.
- Checklist: blind solve, domain and rounding, marks summed, method kept when numbers change.
- Rebuild order: February mock and mid-year overlap; substitution and parts pilot, then double angle, then parametric
  area; one example per shape reviewed before variants; ids kept.
- Nov 2021 P2: clarified that only its scheme is held.
