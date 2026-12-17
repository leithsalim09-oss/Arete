# MadasMaths topic books: shapes by star and what each star means on our scale

Six "exam questions" topic books by T. Madas, sent by Leith on 17 Dec 2026 (originals in project files: the two big
books at the top level, the four smaller ones in this thread's uploads). They are for **calibration**: to make Areté's
question writing sharper and to check the difficulty scale. They are not a source of questions to copy, and the repo
is public, so nothing below copies a question.

Leith's rules (17 Dec 2026): Madas 4 star = our A* and S; ignore 5 star; keep real Edexcel past-paper style as the
model, because Madas formatting is different. This file tests the first rule against the real papers and the Pearson
examiner reports. Short answer: it holds for the two "structured exam questions" books (integration, trigonometry),
it is roughly right for exponentials and logs, and it is too generous for binomial series, transformations and the
differentiation drill book. Use the per-book table in section 2.

## 1. The books

Counts are questions per star rating (+ is a half star). Five-star questions are listed only for completeness.

| Book | Qs | ★★ | ★★+ | ★★★ | ★★★+ | ★★★★ | ★★★★+ | ★★★★★ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Integration, structured exam questions, part I | 333 | 13 | 13 | 22 | 43 | 70 | 55 | 117 |
| Trigonometry exam questions | 470 | 2 | 6 | 24 | 65 | 127 | 99 | 147 |
| Exponentials and logarithms | 128 | 7 | 4 | 10 | 23 | 37 | 22 | 25 |
| Transformations of graphs | 94 | 15 | 3 | 11 | 21 | 20 | 13 | 11 |
| Binomial series expansions (rational n) | 92 | 1 | 8 | 20 | 16 | 17 | 12 | 18 |
| Differentiation practice II (drill) | 15 | 2 | 0 | 4 | 3 | 5 | 0 | 1 |

Integration part I covers techniques only (standard integrals, substitution, parts, partial fractions, identities,
trapezium tables). Areas, volumes and differential equations are in part II, which we do not have. By technique:
substitution is about half of the book (149 questions), then parts, partial fractions, trig identities.

## 2. Star to Areté rank, per book

Ratings are the app's scale (B 1550, A 1700, A* 1900, S 2050). "Edexcel evidence" is the real question of the same
shape and its rank in `docs/papers/`.

| Book | ★★ / ★★+ | ★★★ | ★★★+ | ★★★★ | ★★★★+ | Edexcel evidence |
| --- | --- | --- | --- | --- | --- | --- |
| Integration | B low (1500 to 1600) | B (1580 to 1680) | A (1700 to 1850) | **A* (1880 to 1990)** | **S (2050 to 2150)** | 2024 P1 Q13 (x = a sin²θ, A*), Nov 2020 P1 Q10 (x = u² + 1 then partial fractions, A*), 2018 P1 Q13, 2025 P1 Q16 |
| Trigonometry | B (1550 to 1650) | B/A (1650 to 1750) | A (1700 to 1850) | **A to A* (1800 to 1950)** | **A* to S (1950 to 2100)** | 2018 P2 Q12 (identity then hence, A/A*), Nov 2020 P1 Q12, 2019 P1 Q6, 2025 P1 Q14 |
| Exponentials, logs | B (1500 to 1600) | B (1550 to 1650) | A (1650 to 1800) | A (1750 to 1900) | A* (1900 to 2000) | 2022 P1 Q10 (quadratic in e^(0.05t), A), 2018 P1 Q12, 2019 P1 Q7 and Q9 |
| Transformations | C (1300 to 1450) | B (1450 to 1550) | B (1550 to 1650) | B/A (1600 to 1750) | A (1700 to 1850) | 2022 P1 Q1, 2025 P1 Q1, 2019 P1 Q5(c): always B, Q1 to Q5 |
| Binomial series | B low (1450 to 1550) | B (1550 to 1650) | B/A (1600 to 1700) | A (1700 to 1850) | A* (1850 to 1950), most not Edexcel shaped | 2019 P1 Q4, Nov 2020 P1 Q1, 2022 P2 Q7, 2024 P1 Q2 (all B), 2018 P1 Q11 (the hardest seen, A) |
| Differentiation II | C (1300 to 1400) | C/B (1400 to 1500) | B (1500 to 1600) | B skill (1550 to 1650) | none | 2019 P1 Q3, 2024 P1 Q5: quotient to a form is B |

Why the books differ: a Madas star rates a question **within its own topic**. Four stars in the binomial book means
"hard for a binomial question", and no real 9MA0 binomial question has gone above A. Four stars in the differentiation
drill book is a long product or chain rule, a skill item. The integration and trig books are written as exam
questions with several linked parts, so their stars line up with the paper-wide scale.

## 3. Question shapes by star

### Integration (part I)
- ★★ to ★★+: one technique with the method named ("By using the substitution u = ..., find", "Use integration by parts
  to find"), or partial fractions with the form given then a definite integral to a single log.
- ★★★: the same with exact limits; improper fraction split given as A + B/(x − 1); trapezium table with values to fill.
- ★★★+: substitution with a root (u² = e^x − 1); parts with ln; partial fractions with a repeated or quadratic factor;
  "show that" to an answer like p ln 2 + q ln 3; a product identity to prove then integrate (sin³x).
- ★★★★ (A*): two techniques chained: partial fractions in u after a substitution, a trig substitution x = sin θ or
  x = tan θ to an exact answer, completing the square first, a double angle identity inside a substitution, parts after
  a substitution. Typically a show-that to a given exact form. This is the 2024 P1 Q13 and Nov 2020 P1 Q10 level.
- ★★★★+ (S): the substitution is not given or is unusual (u = x + π/4, u = 1 + x²e^(−3x)), the integrand must be
  reshaped with identities first, or a result is verified two ways. Harder than any real 9MA0 integral.

### Trigonometry
- ★★ to ★★★: prove a one-line identity; solve with a reciprocal function; R form with max and the x where it occurs.
- ★★★+: identity then "hence solve" with a multiple angle; exact compound angle values from given ratios; small angle
  simplification to a number.
- ★★★★ (A to A*): identity with sec, cosec and double angles then hence solve in radians in terms of π; a quadratic in a
  trig function after a double angle; a product-to-sum identity proved then used; the solution set must handle
  excluded values.
- ★★★★+: identities with tan(x ± 60°) products, sin 3x expansions used for a maximum, multiple-step equations in
  [0, 4π). Many are S. **Inverse trig equations** (arcsin plus arccos, arctan sums) appear a lot at ★★★+ and above; they
  are not a 9MA0 exam shape, so do not twin them.

### Exponentials and logarithms
- ★★: solve e^(ax+b) = c; a model N = Ae^(−kt) from two facts; a cooling model.
- ★★★: logs with exact answers; log equation needing a quadratic; models with a constant plus an exponential.
- ★★★+: hidden quadratics (e^x − e^(−x) = 3, ln x = 2/ln x + 1); simultaneous equations in e^x and e^y.
- ★★★★ (A): a cubic in e^x with integer factors; a model with three conditions; two exponential curves meeting at an
  exact point; log of a linear function through two points.
- ★★★★+ (A*): stationary point of a sum of exponentials, models where the form must be chosen, equations mixing
  logs to different bases.

### Transformations of graphs
- ★★ to ★★★: sketch y = f(x + a), af(x), f(ax) from a figure with labelled points; describe two transformations.
- ★★★★: three transformations in order, finding the new equation, transformations of exponential and root curves,
  and an asymptote that moves.
- ★★★★+: reverse questions (which transformations map back), order-of-operations traps, translations equivalent to
  stretches for exponentials. Real Edexcel stays at one point mapped three ways (B).

### Binomial series (rational n)
- ★★ to ★★★: expand (1 + x)^n to x³; partial fractions then expand; validity range.
- ★★★+ to ★★★★ (A): coefficients give a and n; approximate a surd with a cleverly chosen x; expansions of products and
  quotients of two brackets; "show that if x is small f(x) ≈ ...".
- ★★★★+: two unknowns from the x² and x³ coefficients, expansions with a parameter forced to cancel, solving an equation
  with a quadratic approximation. Mostly beyond 9MA0 binomial.

### Differentiation practice II (drill)
- Differentiate three expressions (chain, product, quotient, ln, e^x, trig powers) or "show clearly that" a derivative
  equals a given factorised form. The stars rise with algebra load, not with exam demand.

## 4. Madas style versus Edexcel style (do not copy the Madas form)

- Madas: "Show clearly that", "Prove the validity of the trigonometric identity", "Determine", "with detailed
  workings", "The figure above shows", "a) b)" labels, a block of three unrelated expressions in one question, old
  module codes beside the answers. Edexcel: "Show that", "Prove that", "Hence", "(a) (b)", "Figure 1 shows", one
  set-up per question, given facts in bullets, a calculator banner where algebra is required.
- Madas gives the answer under every question; Edexcel gives answers only inside show-that parts.
- Madas parts are often 6 to 9 marks of unstructured work. Edexcel breaks the same mathematics into a show-that worth
  3 to 5 and a hence worth 3 to 5 (see `docs/edexcel-replication.md` section 5).
- To use a Madas idea: keep the mathematics, rewrite it as an Edexcel twin (name the real twin in `source`), and rate it
  from the table in section 2.

## 5. What this means for question writing

- A* and S integration and trig questions: use the ★★★★ and ★★★★+ shapes above. These are where the bank is thinnest.
- Binomial, transformations and log questions: Edexcel never asks above A, so an Areté "A*" there must come from a
  combination (binomial plus partial fractions plus an approximation) and be rated by the combined demand, not by a
  Madas star.
- The rating checks this calibration led to are in `docs/difficulty-calibration.md`.
