# Edexcel 9MA0 examiner reports: where marks are lost

Six Pearson "Principal Examiner Feedback" reports, sent by Leith on 17 Dec 2026 (originals in this thread's uploads):
Paper 1 June 2022, 2023, 2025; Paper 2 June 2023 and June 2025 (modified version); Paper 3 Statistics (9MA0/31)
June 2023. They say, question by question, what students lost marks on. Use them two ways: to **teach** (warn Leith
before he loses the same marks) and to **write questions and schemes** (the traps below are the ones examiners see).
The repo is public, so this is a summary in our own words; the reports are not copied.

Which paper each report matches:
- June 2022 P1, June 2023 P1, June 2025 P1, June 2023 P2: we hold these papers; the question numbers below match
  `docs/papers/2022-p1.md`, `2023-p1.md`, `2025-p1.md`, `2023-p2.md`.
- June 2025 P2 **modified version**: a different paper from the standard June 2025 P2 in `docs/papers/2025-p2.md`
  (its questions do not match). We do not hold the modified paper, so its notes describe the questions from the
  report alone.
- June 2023 Paper 3 Section A (Statistics, 9MA0/31): we do not hold this paper.

## 1. Lessons that repeat across the reports (teach these first)

1. **Write the conclusion in the question's own words.** The most common lost mark in every report: "so the curves
   intersect", "so OABC is a trapezium", "so the only real root is −4", "hence the triangle is isosceles and
   right-angled", "so k = ..." in a show-that. A correct calculation without the sentence loses the last mark.
2. **Give the complete model.** When asked for a model or equation, write V = ..., h = ... in full. Finding the
   constants and stopping loses the A1 (2022 P1 Q5, 2023 P1 Q11, 2023 P2 Q4, 2025 P1 Q6 and Q11).
3. **Show-that answers must follow line by line,** with "= 0" kept and every step shown; fudging to the printed answer
   is spotted (2023 P1 Q2, 2023 P2 Q3 and Q5).
4. **Calculator banners mean algebra.** Answers from equation solvers or numeric integration score 0 there (2022 P1
   Q14, 2023 P2 Q13, 2025 P1 Q12 and Q14). Factorise a cubic to a quadratic before using the calculator.
5. **Accuracy and form:** 3 sf unless told; exact means surds or logs; keep 3 dp angles to 3 dp; set notation uses ∪
   not ∩ and braces (2022 P1 Q6, 2023 P2 Q12, 2025 P1 Q7).
6. **Units and context** in modelling: "265 000 bees", "£1500", "seconds", "metres" (2022 P1 Q8 and Q10, 2025 P1 Q6,
   Q9, Q11).
7. **Reject roots with a reason tied to the question** (a positive, x in the third quadrant, n = 16 gives negative
   saving), not "because it is negative".
8. **Don't divide by a variable expression** (cos θ, sin x, x): it loses solutions (2023 P1 Q2, 2025 P1 Q14).
9. **Use given results.** Later parts can always be done from a printed answer; many students skip them (2022 P1 Q16,
   2023 P2 Q2, 2025 P1 Q16).
10. **Proof:** say "assume", use different letters for different integers, cover every case, end with a conclusion
    for all n.

## 2. Topics the reports flag as hard (difficulty calibration)

- Hardest overall: parametric area integration (2022 P1 Q16, mean 1.9/9), connected rates (2023 P2 Q11, many
  blanks), last-question iteration with a change of sign interval (2023 P1 Q15e), trig substitution areas (2025 P1
  Q16), geometric series with trig terms (2025 P2 mod Q13), proof (2022 P1 Q7, mean 1.6/5).
- Surprisingly hard for where they sat: vectors rhombus area (2022 P1 Q9, mean 1.9/6), inverse function of a point
  (2025 P1 Q1b), quartic from a sketch (2025 P1 Q7), cubic sketch to equation (2022 P1 Q6, mean 2.1/6), logs in
  terms of a and b (2023 P1 Q6c).
- Easier than they look: differentiation from first principles of sin or cos (2023 P1 Q12 "much greater
  confidence", 2025 P2 mod Q11 "very well answered"), integration by parts with ln (40% full marks, 2022 P1 Q12),
  sector optimisation (2022 P1 Q15, 25% full marks), trapezium rule (2023 P1 Q5, 2025 P2 mod Q5).
- These feed the rating proposals in `docs/difficulty-calibration.md`.

## 3. June 2022 Paper 1 (`docs/papers/2022-p1.md`)

First full-cohort paper after the accessibility changes: Q1 to Q5 short and familiar (34 to 69% full marks), more
restarts, bullet points, one sentence per line.

- **Q1 transformations of a point (3/4 mean):** (b) modulus applied to both coordinates; (c) order of a stretch and a
  translation mixed up.
- **Q2 factor theorem (2.5/3):** f(2) instead of f(−2); 10k for (10 + k); −6(10 + k) expanded wrongly; long division
  rarely finished.
- **Q3 circle (3.5/5):** centre from square-rooting instead of halving; furthest point: doubling the radius instead of
  distance to centre plus radius. Students who drew a diagram did best.
- **Q4 limit of a sum (1.9/3):** many skipped (a); missing limits or dx; integrating 2/x to ln 2x; leaving 2 ln 3 not
  ln 9.
- **Q5 tree model (4.8/6):** using a rounded a to find b; not writing the model; "poor model because not exact".
- **Q6 cubic (2.1/6, one in eight full):** f'(x) < 0 given as a range of f'; set notation with ∩; y = x(x − 6)² without
  the stretch factor; long general-cubic methods for 3 marks.
- **Q7 proof (1.6/5):** no "assume", same letter for both odd numbers; (ii) inequality reversed without saying why.
- **Q8 car speed (4.1/8):** answer 10 instead of 25; making t the subject in (b) beyond most; units missing in (c).
- **Q9 rhombus vectors (1.9/6):** no conclusion "all sides equal"; area as side × side; decimals instead of √517.
- **Q10 bee populations (3.8/8):** 265 not 265 000; dN/dt notation; (c) logs of each term instead of a quadratic in
  e^(0.05t) (the key A-grade skill).
- **Q11 curves meet (4.3/7):** verification with no conclusion; calculator cubic solving; decimal instead of exact.
- **Q12 parts with ln (2.8/5):** 30% scored 0 (no method); x⁴/4 × 1/x integrated wrongly; limits slips.
- **Q13 arithmetic series (3.8/7):** sum proof badly written (wrong last term, commas); d = +0.8; weak reason for n = 10.
- **Q14 compound angle then hence (4.0/8):** sign errors with negative B; not spotting x = 2θ + 60°; one solution only;
  calculator answers scored 0.
- **Q15 sector toy (5.6/10):** sphere volume used; 1680/r differentiated to ln r; solving d²S/dr² = 0.
- **Q16 parametric area (1.9/9):** converting to Cartesian; not reaching cos 4t; limits left as x values or degrees;
  integrating sin²t cos t by parts instead of reverse chain rule.

## 4. June 2023 Paper 1 (`docs/papers/2023-p1.md`)

15 questions, largest part 6 marks. Q12 (first principles) and Q8 (radians) were high scoring; Q15 the hardest.

- **Q1 integrate a product with a root:** tried parts or substitution instead of expanding; lost + c; factor dropped.
- **Q2 factor theorem in a:** "= 0" missing until the end; not rejecting a = 0 and −2 with a reason; dividing by x
  and losing x = 0; decimals instead of exact.
- **Q3 vectors:** missing square root; not concluding a = 5 (integer); 20 + a² slipped to 20 + a.
- **Q4 small angle root:** choosing the wrong root; x small read as x = 0; normal instead of tangent; c not found.
- **Q5 trapezium backwards:** h = 1/6 (ordinates) instead of 1/5 (strips); expanding brackets early.
- **Q6 logs in a and b:** using indices instead of log laws; (c) leaving log₂ 8 instead of 3; writing log(8 + 64/x)
  as a sum.
- **Q7 functions:** range written with x; missing the inverse's domain (the third mark); (d) not rejecting −2√6.
- **Q8 radians stage:** "show" not shown (divide arc by angle); degrees used; 12 instead of 15.7.
- **Q9 geometric series in k:** −40 term in the printed quadratic not checked; reason for k = 20 vague ("it is an
  integer"); (b)(ii) a and r not shown.
- **Q10 circle in k:** centre (3k, −k); r² not square-rooted; quadratic not in coefficient form (2k − 4)x; "and" for
  two regions.
- **Q11 log-linear model:** V = 3 instead of log V = 3; t log ab; leaving log V = 3 − 0.021t; 2 years instead of 24
  months.
- **Q12 first principles sin x:** strong; lost marks for splitting terms wrongly, keeping lim notation in the answer,
  tiny fraction lines.
- **Q13 two models of a ride:** not seeing H max = a at t = 20; (c) not seeing cos(...) = 1 at the max; (d) vague
  limitations.
- **Q14 (n + 1)³ − n³ odd:** (2k)³ = 2k³; one case only; no overall conclusion.
- **Q15 quotient rule then iteration:** chain rule missed in the denominator; (e) substituting into the iteration
  formula instead of a function = 0, no "continuous".

## 5. June 2023 Paper 2 (`docs/papers/2023-p2.md`)

General: answers not in the form asked (line equations, exact R and 3 dp α), "= 0" missing, models not written out.

- **Q1 concavity:** f''(x) > 0 for convex, < 0 for concave was not known; many set f'(x) = 0.
- **Q2 recurrence:** n confused with uₙ; (−1)ⁿ signs; degrees; summing as an AP; not using the printed u₂.
- **Q3 log equation:** the "2" not written as log₂ 4; "= 0" dropped; rejecting the negative root with "a log can't be
  negative" (needs "log of a negative is undefined").
- **Q4 cooling:** rate of cooling 7.5 needs dH/dt = −7.5 (sign); difference methods between t = 0 and 1.
- **Q5 turning point:** skipping the step that shows k = 12; using y = 0 instead of −10 for c; answer as c not (0, −28).
- **Q6 vectors lap:** adding position vectors; no "parallel" conclusion; one lap not two; 7 instead of 7.00.
- **Q7 implicit:** constant differentiated; product rule on 2xy; tangent instead of normal; form not as asked.
- **Q8 R form and a series:** tan α = 4 upside down; not linking the series to the R form; giving the minimum.
- **Q9 parametric to Cartesian:** factorising x = (t − 2)(t + 8) then "x = t − 2"; substituting t = 0 not t = 2.
- **Q10 partial fractions with k then ln:** sign errors at x = −4; modulus ignored, ln(−5) treated as 0; missing
  brackets on coefficients; exact k beyond most.
- **Q11 connected rates (many blanks):** the inverse-proportion rate dV/dt = k/√h and the chain rule; "use the model"
  means solve the DE, not fit the given form.
- **Q12 modulus models:** 5 = 3t gives t = 3/5; set notation for the final answer.
- **Q13 binomial then integral:** not taking 3⁻² out; 4 sf missing; calculator integral scored 0; limits not changed
  with a substitution.
- **Q14 trig to a quadratic, solve in a big range:** expanding and undoing; including the excluded 450°.
- **Q15 contradiction, obtuse x:** expanding (sin x − cos x)² wrongly; the contradiction (sin 2x < 0 for obtuse x) was
  reached only by the very best.

## 6. June 2025 Paper 1 (`docs/papers/2025-p1.md`)

Ramp in demand from Q6(c) to Q8. Repeated advice: conclusions matching the question; a limitation of the model is not
a limitation on a value.

- **Q1 point under maps:** inverse = reflect in y = x (swap coordinates) was rarely known; modulus not applied.
- **Q2 circle, origin inside?:** "no" without a reason; comparing 5 ≠ 4.
- **Q3 AP in k:** d = +5 for a decreasing sequence; (50 − 1) − 5 for (50 − 1)(−5).
- **Q4 factor and only one root:** discriminant −7 found but "so −4 is the only real root" missing.
- **Q5 limit of a sum:** missing dx; limits 0; 2√x coefficient errors.
- **Q6 bird height model:** power on B instead of t; no "metres"; (c) limitation as a value not a model statement.
- **Q7 quartic from a sketch:** strict vs inclusive inequality; ∩; additive instead of multiplicative constant;
  repeated roots not used.
- **Q8 proof by exhaustion in a box:** copying the shown cases instead of adding 5k + 3, 5k + 4; no conclusion.
- **Q9 racing car:** product rule not used; dividing by t; units in (c).
- **Q10 triangle vectors:** subtracting instead of adding; "isosceles" without saying two sides are equal.
- **Q11 car value with a floor:** model not written; dV/dt = −k(V − 1500) shown only with clear substitution.
- **Q12 line meets curve:** no conclusion; calculator for the quadratic factor; both roots kept.
- **Q13 substitution, unstructured:** choosing u = 2x + 1 then not splitting; LATE picks the wrong u for parts.
- **Q14 identity then hence:** sign errors in cos(x + 30°); dividing by cos θ loses 90°.
- **Q15 sector stage optimisation:** rectangle omitted from the area; messy algebra; weak second derivative test.
- **Q16 trig substitution area:** dx not converted; sin² + cos² = 1 not used; limits in degrees; ∫cosec²u = −cot u
  not known.

## 7. June 2025 Paper 2, modified version (paper not held)

16 questions. Notes describe the questions from the report.

- **Q1 modulus vertex and equation:** keeping a second root that the diagram rules out.
- **Q2 exponential sketch, index law:** wrong asymptote; multiplying indices instead of adding.
- **Q3 sigma with k:** setting the third term to the sum.
- **Q4 sign change, derivative of 2^x, N-R:** "continuous" missing; d/dx 2^x = 2^x ln 2 not known, which broke later parts.
- **Q5 trapezium then reuse:** h from the wrong count; (b)(ii) redoing the rule instead of adding a rectangle.
- **Q6 binomial (a + bx)⁻²:** taking out the factor was the key; validity range less well done.
- **Q7 functions:** g decreasing needs the quotient numerator reduced to a constant; range of a composite rarely found.
- **Q8 area by rectangle minus curve:** wrong lower limit (0 instead of the intercept).
- **Q9 proof (parity) and counter example:** an algebraic attempt where a counter example was enough.
- **Q10 (4x − k)e^(−x):** product rule errors; "only other turning point" needs algebra; excluding p = 0.
- **Q11 first principles cos θ:** very well answered; working in x instead of θ lost the last mark.
- **Q12 3D vectors:** adding instead of subtracting; reciprocal scale factor; vector not turned into coordinates.
- **Q13 geometric series with double angles (hard):** stuck after double angle formulae; proving S∞ exists means
  showing |r| < 1; S∞ − S₁₀.
- **Q14 A cos(bt) model (hard):** b rarely found, so the integral could not be done.
- **Q15 partial fractions DE:** (6 − x) turned to (x − 6) with sign errors; + c missing; the rearrangement to the given
  form.
- **Q16 parametric:** sign of t from the graph; the harmonic form route rarely seen.

## 8. June 2023 Paper 3 Section A, Statistics (paper not held)

- **Q1 Venn and independence:** P(C) misread; conditional probability with the wrong denominator.
- **Q2 binomial and test:** conditions not in context ("probability constant", "random"); P(X = 9) instead of
  P(X ≤ 9); conclusion "proportion" not "number".
- **Q3 large data set:** "tr" (trace) means between 0 and 0.05, replace with 0, don't remove; May to October only, so
  not representative of a year (not "sample too small").
- **Q4 normal mean test:** model must use the H₀ mean; p-value part rarely right.
- **Q5 conditional distribution (hardest):** P(S | X = x) = k/x then the conditional formula; reading 30% as k = 30.
- **Q6 histogram and a model curve:** frequency density to a probability (divide by the total); area under the curve
  = 90; limitation: patients over 40 hours.

## 9. Using this when writing Areté questions

- Put the examiners' traps into the scheme notes and the "trap" line of a question (for example: "A1 needs the
  conclusion so the only real root is −4").
- When a report says a part was rarely answered, that part is A or A* whatever its marks; when it says "well
  answered", keep it at B.
- Missing reports worth asking for: any 9MA0 Paper 2 report for a standard paper (2022, 2024, 2025), Paper 1 2018,
  2019, 2024, and the Paper 3 Mechanics (9MA0/32) reports.
