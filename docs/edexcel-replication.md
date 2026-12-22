# Replicating Edexcel 9MA0 questions 1:1

**For Pure, read `docs/pure-guide.md` (the golden guide, 17 Dec 2026) first: it overrides this file where they differ.**

This is the master guide for writing Areté Maths questions that are indistinguishable from real Edexcel A level
questions. It is built from every paper and test Leith has sent (list in `docs/sources.md`). The evidence, question by
question with answers, is in `docs/papers/`. `docs/exam-style.md` is the shorter overview; this file goes further.

**Every question-writing session reads, in order:** this file, the `docs/papers/` files for the topics it is writing,
`docs/mark-schemes.md` and `docs/question-format.md`. Each question must name the real question it is modelled on in
`source` (for example `"source":"2022 P1 Q8"`), and must pass the checklist at the end.

The aim is a twin: same structure, same wording, same mark split, same kind of numbers, same difficulty, different
function or context. Never reuse a real question's exact expression and numbers (the bank would just be the paper, and
the repo is public), but everything else should match.

---

## 1. What a real paper is made of

Sources: 2018, 2019, Nov 2020, Nov 2021, 2022, 2023, 2024, 2025 P1, 2018, 2019, Nov 2021, 2022, 2023, 2024, 2025 P2 (with
nine real mark schemes), 2026 P1 (topics only), six MadasMaths MP1 papers and six Madas topic books (content and
difficulty only), ten Pearson examiner reports (`docs/maths-examiner-reports.md`, including 2019 P1 mean marks), grade
boundaries 2018 to 2026 (`docs/maths-grade-boundaries.md`) and Leith's Oct, Nov and Dec 2026 school tests. The topic table
below was built from the first five papers; the five added on 17 Dec 2026 confirm it (circles, exponential models,
factor theorem, binomial approximations and proof appear again; modulus graphs and first principles of a polynomial
are more common than the table suggests).

- 14 to 16 questions, 100 marks, 2 hours. Part marks are 1 to 6; whole questions 3 to 13.
- Roughly 40 marks are B rank (Q1 to about Q8), 45 are A, and 10 to 15 are A* (the hardest one or two questions, and
  hard last parts). The 2026 paper split 41 / 48 / 11.
- The first four questions are 3 to 5 marks each and routine. The last two or three are long calculus questions
  (9 to 13 marks).
- 4 to 6 questions are in a context, 4 to 5 have a calculator ban, about 6 have a figure.

### Topics by how often they appear (out of the 5 full papers, plus 2026)

| Appears | Topic | Typical slot and size |
| --- | --- | --- |
| Every paper | Circles (1.3.1) | Early-middle, 5 to 9 marks: centre and radius (i)(ii) then a distance, a point inside or outside, or a discriminant range |
| Every paper | Exponential or log model (1.6.1, 1.6.5) | Middle, 7 to 10 marks: find constants from two facts or a log-linear line, interpret, predict, reliability |
| Every paper | Iteration or change of sign (1.9.0, 1.9.1) | Usually the last parts of a differentiation question |
| Every paper | Substitution (1.8.4) or parts (1.8.7), exact | 5 to 9 marks, often one part "Show that ∫ ... = given exact value", often near the end |
| 5 of 6 | Trig identity then hence solve (1.5.5, 1.5.6, 1.5.7) | 7 to 8 marks, calculator banned, degrees to 1 dp |
| 5 of 6 | Proof (1.1.0) | 4 to 5 marks: contradiction, exhaustion, "for all n", or "prove it does not meet again" |
| 5 of 6 | Modelling with a given form (1.2.10) | h² = at + b, h = A − Bt^1.5, quadratic path, two models compared |
| 4 of 6 | Transformations of one point (1.2.8) | Q1 to Q3, 4 marks, three maps |
| 4 of 6 | Sector optimisation (1.5.0 + 1.7.2) | 9 to 10 marks: show S = ar² + b/r, stationary r, prove minimum |
| 4 of 6 | Arithmetic or geometric series in context (1.4.3, 1.4.4) | Money or terms with k, a quadratic in n or k, reject a root |
| 4 of 6 | Vectors (1.10.x) | 3 to 6 marks: magnitudes, a shape's property, points on a line |
| 3 of 6 | Parametric (1.3.2, 1.7.4, 1.8.2) | Cartesian form, tangent, or area integral in t (A*) |
| 3 of 6 | Small angle approximations (1.5.1) | 3 marks, one line, the answer a fraction |
| 3 of 6 | Limit of a sum (1.8.3) | 3 marks, (a) as an integral (b) hence = ln k or integer k |
| 2 of 6 | Differential equations (1.8.6) | 8 to 12 marks, separate, initial condition, show a form, a limit or maximum |
| 2 of 6 | Implicit differentiation (1.7.4) | 10 to 12 marks, dy/dx then a geometric use (furthest point, normal) |
| 2 of 6 | Binomial expansion, rational n (1.4.6) | 6 to 10 marks: show an approximation, validity, approximate a surd |

## 2. Archetypes by topic: what to copy

Each line is a real structure. Pick one, change the function and numbers, keep the rest.

**Algebra and functions**
- Factor theorem: f(x) = (product) − constant, given a factor, find k (3). Or the root itself is the unknown a:
  show a(…) = 0, hence a, hence solve f(x) = c exactly (2 + 4). 2022 Q2, 2023 Q2.
- Cubic factorised, prove only one root by the discriminant of the quadratic factor (3 + 2). 2025 Q4.
- Two curves meet; verify one rational x; show the rest satisfy a cubic; solve exactly by algebra, surd answer
  (2 + 2 + 4 or 2 + 5). 2022 Q11, 2025 Q12.
- Sketch from bullet facts (cubic or quartic with a repeated root at a turning point): f'(x) sign in set notation;
  equation in factorised form; range of k for y = k or y = f(x) + k crossing n times (1 to 2 + 3 + 2). 2022 Q6, 2025 Q7.
- Functions: range, inverse with domain, composite value, then a short equation f(...) = g(a) with one root rejected
  (1 + 3 + 2 + 2). 2023 Q7.
- Transformations of one point (−2, −5), (3, −2), (6, −4): three maps, the last combining a stretch, |f| or f⁻¹ and a
  shift (1 + 1 + 2 or (i)(ii)(iii) for 4).

**Coordinate geometry**
- Circle: x² + y² + ax + by = c with integer centre and radius 5 or 13, or completed-square form with r a surd like
  2√6. Then: furthest point from O (OC + r), origin inside or outside, a tangent line, a line meeting it twice
  (discriminant gives a surd range, 6 marks), two circles meeting (|r1 − r2| < d < r1 + r2, in set notation).
- Tangent and normal to a circle: show the radius line has a given equation, find the circle, then the parallel tangent
  by symmetry (3 + 4 + 3). 2018 Q6.
- Parametric: Cartesian form via a double-angle identity, sketch, domain restriction because −1 ≤ sin t ≤ 1, then a
  line family meeting the arc twice (2 + 3 + 5). Tangent by parametric differentiation shown equal to a given line
  (5), then a modelling read-off (1). 2018 Q14, 2024 Q10.

**Sequences and series**
- Arithmetic money context: amounts £10, £9.20, £8.40 or £400, £390, …; show a value at month 12; show
  n² − bn + c = 0; solve; hence state n, rejecting the larger root with a reason (1 + 2 + 2 or 2 + 1 + 1).
- Arithmetic with k: 6k, 10, 2k, find k, sum of 50 terms (2 + 3).
- Geometric with k: three linear-in-k terms, show a quadratic in k, choose k so it converges with a reason, S∞
  (2 + 5).
- Recurrence u_(n+1) = ku_n + c, u_1 given, u_3 given: show a quadratic in k, choose the positive k, a short sigma sum
  (2 + 3).
- Proof of S_n (3) as part (i) of a series question.

**Binomial**
- Two brackets with fractional powers multiplied ((1 + 4x)^(1/2)(1 − x)^(−1/2)) to show a given quadratic
  approximation (6); why a given x is not valid (1); a different x that turns the left side into √6/2-type surd,
  answer as a fraction (3). 2018 Q11.
- School-test version: (a + bx)^(1/3) with the first two terms given, find a and b (Dec test; see
  `docs/dec-assessment-2026.md`).

**Trigonometry**
- Small angle: one fraction, answer a plain fraction (3).
- Sector: perimeter is k times the arc, area given, exact r (4). Stage or toy made of a sector plus triangles or a
  rectangle: show a length or angle, then an area to the nearest m² (2 + 2 + 6). Optimisation version below.
- Identity then equation, calculator banned: (a) given a sin(x ± α) = b cos(x ± β) show tan x = surd, or show a
  combination ≡ k cos x, or prove a reciprocal-function identity with the exclusion stated; (b) hence solve a
  version with 2θ or θ + 30°, in degrees to 1 dp, sometimes "where appropriate" for an exact 90° (3 to 5 + 4).
- R-form: R cos(x − α) to 0.1°, use it to solve with 2θ in 0 to 360°, maximum or minimum and where (3 + 3 + 3).
- Trig model in degrees: D = 5 + 2 sin(30t)°, find a value, then a time to the nearest minute with graphical methods
  banned (1 + 4). Two models of the same ride, quadratic vs cosine, find constants, which is better (3 + 1 + 2 + 1).
- First principles for sin x or cos x with the two limits given as bullets (5).

**Exponentials and logs**
- V = Ap^t from two dated values: p to 4 dp, show A ≈ value; interpret A and p; first year above a threshold
  (4 + 2 + 4).
- log V against t straight line through two points or with gradient and intercept: a and b, interpret, predict,
  reliability (2 + 3 + 2 or 4 + 2 + 2 + 1).
- V = c + Ae^(−kt) with a floor: exact A and k to 3 sf; show the rate is −k(V − c); a limitation (4 + 3 + 1), banned
  calculator.
- Two models equal at time T: a hidden quadratic in e^(kt) (4).
- Laws of logs in terms of a = log_2 x and b = log_2(x + 8): three parts, the last needs factorising inside (1 + 2 + 3).

**Differentiation**
- Polynomial with a √x term: first and second derivatives, verify a stationary point, its nature (3 + 2 + 2).
- Quotient rule with trig: show dy/dθ = A/(1 + sin 2θ), A rational (5).
- Speed model v = (a − bt) × (ln or e^(kt)): find T, show the maximum satisfies t = g(t), iterate t_3 and to
  convergence (1 to 2 + 4 + 3). Repeated 2022 and 2025.
- Product-chain with a root denominator: show f'(x) has a given form with A, B; hence turning points satisfy x = g(x);
  staircase; iterate; prove a root to 3 dp with a stated interval (5 + 2 + 1 + 3 + 2). 2023 Q15, the A* model.
- Sector optimisation: fixed area or volume gives h or θ; show S = ar² + b/r "making your method clear"; algebraic
  differentiation for r; prove minimum by further differentiation (4 + 3 to 4 + 2).
- Implicit: show dy/dx = given fraction; furthest west/east from denominator 0 or north/south from numerator 0; explain
  in words (4 + 5 + 1). Or find dy/dx, show the normal at P, prove the normal does not meet C again by the
  discriminant (5 + 2 + 5).
- f'(x) = g'(x) at α: show an equation in α, iterate to 4 dp (2 + 2 + 3).

**Integration**
- Integrate a fractional power times a bracket, each term in simplest form (4).
- Limit of a sum to an integral; hence ln k or integer k (1 + 2), limits chosen to make the answer exact (2.1 to 6.3;
  1.44 to 2.89).
- Show ∫ x^n ln x from 1 to e^k = ae^m + b, a and b rational (5), banned calculator.
- Show a definite integral equals a given exact value with no method given (5 to 7): x√(x + 2), x/(2x + 1)³.
- Substitution given, show the integral becomes a stated integral in u with constants to find, then hence evaluate
  (4 to 5 + 3 to 4). Trig substitution x = 2 sin u turning into k cosec² u. School version: u = 2x + 1.
- Area by parts twice in the form A + Be^(−3) (5).
- Parametric area: show the area is a given integral in t with a limit to find (5), hence the exact area (4).
- Integrals with a parameter k: show independent of k, show inversely proportional to k (4 + 3).

**Differential equations**
- dH/dt = H × trig/constant, given H at t = 0: show H = given form; maximum; time of the second maximum (5 + 1 + 2).
- Partial fractions then a logistic DE: time in minutes to reach a value; show V = A/(B + e^(−kt)); upper limit with
  a reason (2 + 5 + 3 + 2).

**From the Paper 2s (2023, 2025)**
- Periodic recurrence with a trig and (−1)^n term: show u_2, find u_3 and u_4, "Given that the sequence is periodic
  with order 4", u_5 and a sigma sum (3 + 3).
- Log equation to a quadratic, then "Hence state which of the roots is not a solution, giving a reason" (3 + 2).
- Modulus-function models with "Use the equations of the models to answer parts (a), (b), (c) and (d)": initial
  difference, suggest a time with a reason, N_A > N_B in set notation, a limitation (2 + 2 + 5 + 1).
- Binomial expansion of (3 + x)^(−2), then estimate an integral with it to 4 sf, then the exact value as a ln b + c
  (4 + 4 + 5, 13 marks, A*).
- R cos(θ − α) used on an arithmetic series whose terms are trig: maximum of S_9 and where (3 + 3).
- Improper fraction to Ax + B + C/(x + 1) + D/(x − 3) as one 4-mark part.
- sin(nx) = k has 6 solutions in [0, 2π): deduce n; count solutions of sin²(nx) = k² on a longer interval (1 + 2).
- Vectors: trapezium with an unknown k, then a ratio BX : XD where two lines meet (3 + 5, "show detailed reasoning").
- Linear demand to a quadratic profit model, range of prices for a profit, maximising price, evaluate with data
  (3 + 3 + 2 + 1 + 2).
- Tank with inflow and outflow: show the DE, solve to V = P − Qe^(−kt), will it ever be full (2 + 5 + 2).
- Complete a student's proof by contradiction (3), as the last question.
- New banner: "In this question you must show detailed reasoning."

**Numerical methods**
- Change of sign between two integers or at α ± 0.0005, with the function stated and a conclusion.
- Iteration convergence from a graph (cobweb or staircase), "determine whether or not ... justifying your answer".
- Trapezium rule in reverse: an unknown in the table, the estimate given, simultaneous equations (3 + 3).
- Small angle approximation of cos inside a derivative to estimate a stationary point to 3 dp.

**Vectors**
- Two edge vectors: show a rhombus (equal magnitudes), exact area via the cosine rule (2 + 4). Third side, then right
  angled and isosceles by Pythagoras (2 + 4). Point on a line with |AP| = 2|BP|, two answers (1 + 4). Smallest
  integer a with |OB| > |OA| (1 + 2).

**Proof**
- Contradiction: both odd gives pq odd. Inequality: expand, cancel, divide by a negative.
- For all n: (n + 1)³ − n³ odd. Exhaustion: square of any integer is 5n or 5n ± 1, with a student's boxed attempt to
  correct and complete (1 + 4).
- Algebra proof inside a bigger question: only one real root, the normal does not meet again.

## 3. Wording bank (copy exactly)

**Openers:** "A curve C has equation", "The curve C has equation", "The circle C has equation", "f(x) = … where k is a
constant", "Relative to a fixed origin O", "A sequence u_1, u_2, u_3, … is defined by", "Figure 1 shows a sketch of",
"Given that θ is small and is measured in radians", "The value, £V, of …, is modelled by the equation",
"A scientist is studying …", "In a random sample of 40 …".

**Domains on the same line:** `x > 0`, `x ∈ ℝ`, `x ∈ ℝ, x ≠ 3`, `0 ≤ t < 24`, `−π/4 < θ < 3π/4`, `n ∈ ℕ`,
`x > ln ∛2`, `h ≥ 0, 0 ≤ t ≤ T`.

**Conditions:** "Given that" then bullets (each fact its own line starting with "•"). Data in a model: "the height of
the tree was 2.60 m, exactly 2 years after being planted".

**Information between parts:** a sentence of its own before the next letter: "The line with equation y = 2x + k,
k ≠ 1 is also a tangent to C.", "The curve and line also intersect at the point Q shown in Figure 3.", "Using the
iteration formula … with t_1 = 7".

**Lead-ins:** "Using part (a),", "According to the model,", "Using the model,", "With reference to the model,",
"In the context of the model,", "Using algebraic differentiation,", "Hence, using algebraic integration,",
"Using a suitable interval and a suitable function that should be stated".

**Commands:** Find, Show that, Hence, Hence or otherwise, Verify that, Determine (giving a reason) whether or not,
Prove, Prove by contradiction, Prove, by further differentiation, State, Write down, Express … in partial fractions /
as an integral / in the form, Sketch, Explain briefly, Give a reason, Interpret, Evaluate the model, Comment on the
reliability, State a limitation, Identify and correct, Calculate, Estimate, Use your answer to part (a) to.

**Answer forms:** "giving your answer in the form y = mx + c, where m and c are constants to be found", "where A is a
rational constant to be found", "where a and b are rational constants to be found", "where A and B are rational
numbers to be found", "Find the exact value", "writing your answer as a fully simplified surd", "Give your answer in
simplest form", "writing each term in simplest form", "giving your answer to 3 significant figures / to 3 decimal
places / to 4 decimal places / to one decimal place / to the nearest minute / to the nearest square metre", "writing
your answer in set notation", "You may leave your answer in factorised form", "giving the exact value of a and giving
the value of b to 3 significant figures", "Give each answer, in degrees, to one decimal place", "where appropriate".

**Calculator bans (word for word):**
- Full: "In this question you must show all stages of your working." / "Solutions relying entirely on calculator
  technology are not acceptable."
- Short (2022 Q12, 2025 Q13): "Solutions relying on calculator technology are not acceptable."
- In a part: "(Solutions relying on calculator technology are not acceptable.)", "(Solutions based entirely on
  graphical or numerical methods are not acceptable.)", "Using algebra and showing all stages of working,",
  "use algebra to find the exact solutions", "You should use algebra for your proof and make your reasoning clear."

**Figures:** "Figure 1 shows a sketch of …", "Figure 3 shows the plan view of a stage.", "Diagram NOT accurately
drawn", "Not to scale". In Areté a figure is described in words in `q` (or drawn with a diagram spec) and the text
still says "Figure 1 shows …".

**Never:** "Consider", a question mark, "Calculate the following", "the answer is", chatty context, marks in the text
(the app shows them), a full stop after a displayed equation.

## 4. Numbers

- Pure questions have clean numbers so exact answers fall out: integer centres, r² a non-square integer, k an integer
  or simple fraction, a root at x = 1/2 or 4, limits that make a substitution exact (u from 1 to 9; x = 1 to √3 gives
  π/6 to π/3; 1.44 to 2.89 are squares).
- Given answers are tidy but not trivial: 2/25, 1322/15, (32/15)(2 + √2), 3√3, ae⁸ + b.
- Modelling numbers look real: 2.60 m, £32 000 (space as thousands separator, no comma), 17.6 m, 0.0054, 6:30 am.
  Answers to 3 sf, 4 dp or the nearest minute, as the question states.
- Context answers have a twist that context decides: the second maximum, the end of a low-tide window, the smaller
  root of a quadratic in n, the year "during which", hours to minutes.
- Parameters come with a sign condition that is used later (k positive, a positive integer, x < 0, k ≠ 1).

## 5. How difficulty is built

**Inside a question** the parts climb: state or verify (1 to 2) → show a given result (3 to 5) → hence use it (3 to 5)
→ interpret or extend (1 to 2). The show-that gives the answer so a student who fails it can still do the rest.

**What makes a part A rather than B:** two techniques chained (identity inside a derivative; quotient then chain); an
unstated substitution or method; a hidden quadratic (e^(kt) and e^(−kt), a quadratic in cosec θ, in k or in n); a
root to reject using context or a condition; working backwards (trapezium rule, constants from data); a five or six
mark part with no structure.

**What makes it A\*:** 9 to 13 marks in one question with four or five parts; geometric meaning of dy/dx = 0 or ∞
(furthest west); a restricted domain changing a range of k; proving something does not happen; a parametric or trig
substitution area where the integrand must be rearranged with identities; a long DE with a form to show and a limit.

**By slot:** Q1 to Q4 B; Q5 to Q10 mostly B with A last parts; Q11 onwards A with the final one or two A*.

**For Areté ratings** (grade floors in `grades.js`: B 1550, A 1700, A* 1900, S 2050): rate a question from the real
one it copies. Twin of a real B question: 1550 to 1690. Twin of an A question: 1700 to 1890. Twin of an A* question:
1900 to 2040. S (2050 and up) is reserved for harder than any real 9MA0 question.

**MadasMaths stars** map to these ranks per book, not one rule for all (`docs/papers/madas-topic-books.md`). The
rating check of 17 Dec 2026 and the templates that look over or under rated are in `docs/difficulty-calibration.md`.
When an examiner report says a part was rarely answered, treat it as A or A*; when it says well answered, B.

## 6. Mark schemes (from the real Pearson schemes)

Real schemes now in hand: June 2023 P1, June 2023 P2, June 2024 P2, June 2025 P2 (their codes are in
`docs/papers/`). Still missing: 2018, 2022 and 2025 P1.

**Mark types.** M = method, "knowing a method and attempting to apply it". A = accuracy, only if the M before it was
earned. B = independent. dM = depends on the M before; ddM = depends on the two before. Marks are never split.
Codes seen: M1, dM1, ddM1, A1, A1*, A1cso, A1cao, A1ft, B1, B1*, B1ft, dB1.

**Abbreviations used in the notes:** cao (correct answer only), cso (correct solution only, no errors anywhere in the
part), A1* or B1* (the answer is printed on the paper, so it needs every step), ft (follow through from an earlier
wrong value), isw (ignore subsequent working), awrt (answers which round to), oe (or equivalent), bod (benefit of
doubt), SC (special case), condone (a slip that is allowed, such as a missing bracket that is recovered).

**General rules in every scheme:** a formula should be quoted then used (the M is lost if values are wrong and the
formula was not quoted); for a 3-term quadratic the M is for factorising, the formula or completing the square with
the right values; differentiation M = one power reduced by 1, integration M = one power increased by 1; exact means
no decimals; answers with no working get 0 when a calculator would give them (2023 P1 Q4, banner questions).

**Assessment objectives (AO) on every mark:**

| AO | Meaning | Typical marks |
| --- | --- | --- |
| 1.1a / 1.1b | Select / carry out a routine procedure | Most M1 and A1 in standard parts |
| 1.2 | Recall a fact or formula | the B1 for sec² θ = 1 + tan² θ, a derivative of ln |
| 2.1 | Construct a rigorous argument | A1* at the end of a show-that, a dM for a key step |
| 2.2a / 2.2b | Make a deduction / an inference | B1 for "hence" answers, choosing a root |
| 2.3 | Assess the reasonableness or accuracy of a result | "α = −0.243 only", N = 36 not 45, final angles "only" |
| 2.4 | Explain a reason | a reason for rejecting a root, why a limit exists |
| 2.5 | Use correct notation | the last A1 for set notation or a range |
| 3.1a / 3.1b | Translate a problem into maths / a situation into a model | the first M of an unstructured part |
| 3.2a / 3.2b | Interpret / evaluate in context | "awrt 18.4 min", "close to £320 so suitable" |
| 3.3 | Complete a model | A1 for the full model equation |
| 3.4 | Use a model | M1 for substituting into the model |
| 3.5a / 3.5b | Evaluate / criticise a model, state a limitation | B1 "negative subscribers after t = 7" |

**Typical splits (real):**

| Part type | Real split |
| --- | --- |
| Show that, 2 marks | M1, A1* |
| Show that, 3 to 5 marks | M1 (set up), (B1 a key fact), dM1 (next step), A1* (cso) |
| Solve a trig equation, 4 marks | B1 or M1 (use identity), M1 (solve for the function), dM1 (angles in range), A1 (all and only) |
| Find a complete model, 3 to 4 marks | M1 3.1b or 3.3, dM1 3.1b, (ddM1), A1 3.3 |
| Interpret / limitation, 1 mark | B1 3.2a or 3.5b, in context |
| Range of k by discriminant, 6 marks | M1, A1, dM1, A1, ddM1 3.1a, A1 2.5 |
| Iteration, 3 marks | M1, A1 (x_2), A1 or dB1 (the root) |
| Exact integral, 5 marks | M1, A1, dM1, M1 (limits), A1 |
| Unstructured 13-mark question part (c) | an "overall problem-solving" M1 3.1a, then M1, A1, ddM1, A1 |
| Proof by contradiction or cases | M1 3.1a, A1 2.2a, (dM1 2.1), A1* 2.4 with the conclusion |

**Examiner traps.** The six Pearson reports (`docs/maths-examiner-reports.md`) list where students lose marks. Put
those traps into the scheme notes, especially the conclusion lines ("so the only real root is −4") and the complete
model equation, which are the most often lost marks.

When writing an Areté scheme, use these splits and give each row the actual expression, as `docs/mark-schemes.md` says.

## 7. School tests are different

Leith's school tests (`docs/papers/school-*.md`, `docs/dec-assessment-2026.md`) are 40 marks in 50 minutes with 6 to 8
questions. They borrow Edexcel wording but are shorter per question, mix in one Statistics or Mechanics question, and
are mostly B with one or two A questions. Write Test area practice for a school test in that shape, not as a full
Edexcel question.

## 8. Checklist before sending a question

1. `source` names the real question it twins (paper and number). If none fits, say "school test style" or write a
   new structure only for a reason.
2. Set-up in statements, domain on the same line, bullets for given facts, information between parts as a sentence.
3. Part count and marks match the twin (within 1 mark per part).
4. At least one "Show that" with the answer given, and a "Hence" that uses it, unless the twin has none.
5. The answer form is stated in every part that has a numerical or algebraic answer.
6. Calculator banner present when the twin had one, word for word.
7. Numbers designed: exact answers fall out cleanly in pure parts; realistic data in context parts.
8. Every answer worked out and checked (sympy or by hand twice), and the mark scheme lists the actual expressions.
9. Rating set from the twin's rank (section 5).
10. Reads like the paper: no "Consider", no question marks, no marks in the text.
