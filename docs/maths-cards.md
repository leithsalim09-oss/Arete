# Maths flashcards: formulas and identities to memorise

Written 23 Dec 2026 when Leith asked for Maths flashcards. 199 cards in 51 decks, one deck per Pure topic, sent straight
into Areté with `add_cards` (deck `Maths::<topic>`, subject `maths`, the exact topic name). Built by
`tools/maths_cards.py`, which also writes the CSV copies in `cards/maths/` and `cards/maths/add-cards-payload.json`.

## What goes on a Maths card

- **Only what has to be memorised.** Leith's rule for Maths: cards are formulas and identities, kept small. The
  questions in the bank do the practice.
- **Source of truth: Edexcel's own lists**, not memory.
  - In: the 9MA0 specification (issue 4) Appendix 1, "Formulae that students are expected to know … will not appear in
    the booklet", plus standard results the papers assume but the booklet does not print (exact values, double angle
    rearrangements, cos²A and sin²A in terms of cos 2A, circle facts, asymptotes, discriminant conditions, convex and
    concave, transformations, vector results, common integrals).
  - Out: everything printed in *Mathematical Formulae and Statistical Tables* (Issue 1, July 2017), section 2 A Level
    Mathematics, Pure: surface area of a sphere and cone, the arithmetic and geometric sums and S∞, both binomial
    expansions and nCr, change of base and e^(x ln a) = a^x, the addition formulae and sum-to-product formulae, small
    angle approximations, first principles, the derivatives of tan, sec, cot and cosec, the quotient rule, the integrals
    of sec², tan, cot, cosec and sec, integration by parts, the trapezium rule and Newton-Raphson. Leith gets those in
    the exam, so they are not carded.
- **The card rule (15 Dec):** exactly what earns the marks, no brackets for asides, no "or" alternatives. Brackets inside
  the maths are fine. Where several forms are accepted, one is chosen (tan π/6 = 1/sqrt(3); sin π/4 = sqrt(2)/2).
- **Maths is written in the plain question format** (`docs/question-format.md`); the card face draws it with
  `A.mathHtml`. Every card was rendered in the app before sending (fractions, roots, integrals, vec(AB)).
  Write a top-heavy fraction with brackets: `(2tan A)/(1 - tan^2 A)`, `∫ (f'(x))/(f(x)) dx`.
- One `basic` card per fact. Tags: `maths formula`, plus `feb-mock` for the February 2027 mock topics (Pure 1.2 to
  1.10 except 1.7.5 and 1.8.6) or `later` for the rest.

## Topics with no deck

1.1.0 proof, 1.2.10, 1.3.2, 1.3.3, 1.4.0, 1.4.5, 1.5.1, 1.5.7, 1.5.8, 1.6.6, 1.9.4 and 1.10.0 have nothing to memorise
beyond other decks or the booklet. Statistics and Mechanics wait until there are real Paper 3s.

## Changing a card

Edit `tools/maths_cards.py`, run it, and send the changed card with `add_cards`. To change a front without losing
progress, send the new card with `"replaces": "<old front>"`.

## Decks

| Topic | Cards |
| --- | --- |
| 1.2.0 Indices | 7 |
| 1.2.1 Surds | 4 |
| 1.2.2 Quadratics | 8 |
| 1.2.3 Simultaneous equations | 3 |
| 1.2.4 Inequalities | 7 |
| 1.2.5 Polynomials | 2 |
| 1.2.6 Graphs of functions | 8 |
| 1.2.7 Composite and inverse functions | 5 |
| 1.2.8 Transformations | 6 |
| 1.2.9 Partial fractions | 3 |
| 1.3.0 Straight lines | 6 |
| 1.3.1 Circles | 4 |
| 1.4.1 Sequences | 3 |
| 1.4.2 Sigma notation | 1 |
| 1.4.3 Arithmetic series | 2 |
| 1.4.4 Geometric series | 2 |
| 1.4.6 Binomial expansion, rational n | 2 |
| 1.5.0 Sine and cosine rules, radians | 9 |
| 1.5.2 Trig graphs and exact values | 8 |
| 1.5.3 Reciprocal and inverse trig | 6 |
| 1.5.4 Identities | 4 |
| 1.5.5 Addition, double angle, harmonic form | 10 |
| 1.5.6 Solving trig equations | 4 |
| 1.6.0 Exponential functions | 1 |
| 1.6.1 Exponential model | 2 |
| 1.6.2 Logarithms | 7 |
| 1.6.3 Laws of logs | 4 |
| 1.6.4 Exponential equations | 1 |
| 1.6.5 Log graphs | 4 |
| 1.7.0 First principles, second derivative | 3 |
| 1.7.1 Standard functions | 6 |
| 1.7.2 Applications | 6 |
| 1.7.3 Chain, product, quotient | 4 |
| 1.7.4 Implicit and parametric | 3 |
| 1.7.5 Constructing differential equations | 2 |
| 1.8.0 Fundamental theorem | 1 |
| 1.8.1 Standard integrals | 10 |
| 1.8.2 Definite integrals and areas | 4 |
| 1.8.3 Limit of a sum | 1 |
| 1.8.4 Integration by substitution | 3 |
| 1.8.7 Integration by parts | 3 |
| 1.8.5 Partial fractions in integration | 2 |
| 1.8.6 Differential equations | 1 |
| 1.9.0 Locating roots | 3 |
| 1.9.1 Iteration | 1 |
| 1.9.2 Newton-Raphson | 1 |
| 1.9.3 Trapezium rule | 3 |
| 1.10.1 Magnitude and direction | 3 |
| 1.10.2 Vector operations | 2 |
| 1.10.3 Position vectors | 2 |
| 1.10.4 Vector problem solving | 2 |
