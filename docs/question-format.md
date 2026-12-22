# Writing maths in questions and mark schemes

Questions, parts, options and mark scheme lines are stored as plain text. `A.mathHtml` in `diagrams.js` turns
that text into clean maths when it is shown. Write the plain form below, never LaTeX or HTML. For how a Maths exam question should be worded and split into
parts, see `docs/exam-style.md`. Every question also says whether it is a Skill drill or Exam style, see
`docs/question-styles.md`.

| Write | Shows as | Notes |
| --- | --- | --- |
| `x^2`, `x^-1`, `x^1.5`, `x^n` | x², x⁻¹, x¹·⁵, xⁿ | A full stop straight after a power ends the sentence. `x^3.` shows x³ then a full stop. Without brackets a power is one number or one letter, so `3x^2y` is 3x²y and `x^2y^3` is x²y³. |
| `e^2x`, `e^-3x` | e²ˣ, e⁻³ˣ | After a lone `e` the power takes a number and a letter, because that is how exponentials are usually written. Brackets, `e^(2x)`, are still clearest. |
| `x^(n+1)` or `x^{n+1}` | xⁿ⁺¹ | Brackets for anything longer than one number or word. |
| `ln( sin x )` | ln(sin x) | Spaces just inside brackets are dropped. |
| `(1 + 2x)^(-1/2)`, `x^(3/2)` | fractional powers | Prefer brackets. Without them, `^-1/2` and proper fractions in lowest terms like `^1/2`, `^2/3` or `^3/4` still read as powers, but `x^3/2` and `x^2/4` read as x³ over 2 and x² over 4, as in an integral or `ln(x^2/4)`. A slash inside a power stays flat. |
| `1/2`, `3x^2/2`, `a/(1 - r)`, `(x - mu)/sigma`, `x/(x^2 + 1)`, `1/(sqrt(x)(1 + sqrt(x)))`, `n(n + 1)(2n + 1)/6`, `dx/sqrt(x)` | stacked fractions | Each side of the slash is one number, one term like `3x^2`, a function of one term (`sin x`, `cos 2x`, `sin^2 x`, `ln(x)`, `sqrt(x)`), a differential like `dx`, or brackets, which may hold more brackets (up to five deep) and may have a number or letter in front and a power after: `2(x + 1)`, `n(n + 1)(2n + 1)`, `((2x - 3)(x + 2)^2)`. One outer pair of brackets is dropped when stacked, so always bracket a whole numerator or denominator: `1/(2 sqrt(x))`, not `1/2 sqrt(x)`. A space either side of the slash is fine: `ln(sin x / (1 + cos x))` and `1/sin x` both stack. `f(x)/g(x)` stacks too. Years (`2008/09`), `m/s` and capital pairs like `I/O` or `AD/AS` stay as written. Brackets around a stacked fraction, `ln(3/2)` or `[x^3/3 - 2x]`, grow to its height. A fraction is never split across lines. |
| `dy/dx`, `d^2y/dx^2`, `d/dx`, `du/dx` | stacked derivatives | |
| `D_1`, `x_(n+1)`, `S_n`, `u_n+1`, `S_inf` | D₁, xₙ₊₁, Sₙ, uₙ₊₁, S∞ | Subscripts. A single letter after `_` is a subscript, and `u_n+1` with no spaces is u sub n+1. |
| `C(7,3)`, `7C3`, `nCr`, `(7 choose 3)` | a stacked binomial in brackets | Arguments must be a number or one letter. |
| `1 - 2x`, `2x-3`, `(n-1)d`, `-280`, `(-2)^3`, `x^-1` | real minus signs (−) | A hyphen inside a word (supply-side, x-axis, alpha-beta) and year ranges (2008-09) stay as hyphens. |
| `3 x 4`, `3 x (x^3 term)`, `3 * 4` | 3 × 4 | The letter x is a times sign only with a space either side and a number, bracket or single letter before it. `2x` is always the variable. |
| `sqrt(x)`, `sqrt(x^2 + 1)`, `√(x)`, `√3` | a root with a bar over everything inside | The brackets become the bar, so write `sqrt(1 - x^2)`, not `sqrt 1 - x^2`. Roots can sit inside fractions and fractions inside roots. |
| `the integral from 1 to 4 of 1/(sqrt(x)(1 + sqrt(x))) dx`, `int_0^1 x e^(2x) dx`, `int_0^(pi/2) sin x dx` | ∫ with the limits beside it | "the integral from a to b of" becomes the sign itself, so the sentence reads "show that ∫…dx = …". Each limit is one word with no spaces (`-1`, `pi/2`, `e^2`) or `ln` and a word (`ln 2`). `\int` or `∫` alone is an indefinite integral. "Find the integral of …" without limits stays as words. |
| `[x^3/3 - 2x] from 0 to 3`, `[2 ln(1 + u)] from 1 to 2` | the bracket with the limits on its right | |
| `the sum from r = 1 to 20 of (3r - 1)`, `sum_(r=1)^n r^2` | Σ with the limits above and below | |
| `log_2 8`, `log_a x` | log₂ 8, logₐ x | |
| `<=`, `>=`, `!=`, `+/-`, `->` | ≤ ≥ ≠ ± → | |
| `pi`, `theta`, `alpha`, `beta`, `mu`, `sigma`, `lambda`, `rho`, `phi`, `Phi`, `delta`, `Delta` | π θ α β μ σ λ ρ φ Φ δ Δ | Whole runs of letters only, with a number in front allowed: `2theta` and `2pi` work, `thetas` does not. "sigma notation" stays a word. |

## Font

Question text, parts and mark scheme lines use STIX Two Text, a book serif made for maths, so `1` and `l` (as in `ln`)
never look alike. The display serif stays for headings only.

Maths questions and mark schemes use local KaTeX as they come into view. Keep using the same plain text
in imports and generators. The app derives the notation from the existing formatter and falls back to it
if typesetting fails. Generated markup stays in memory and never enters a save or export.

## Checking a change

Load `index.html` from disk in Playwright, set `#app` to the Ranked marking card markup (or call `A.qBody` and
`A.qSchemeRows`), and screenshot a batch of real expressions at desktop and phone widths before and after. Check the
integral, root, partial fraction, sum and vector cases, not only the one that was reported.

## Where maths is drawn

Question text, parts, options, mark scheme lines, explanations and answers in Qualifying, Ranked, the question bank
list and the results table. Maths flashcards. In Brain notes, anything between dollar signs (`$x^2 + 1$`) is drawn as
maths, and in a note tagged `#maths` all the plain text is (code in backticks is left alone).

## Marks

Do not write "(4 marks)", "(4)" or "[4]" at the end of a question or part. The app adds up the mark scheme and shows the
marks in a badge. Text like that is removed on import, and hidden when older questions are shown (a bare "(4)" only after a full stop or question mark, so `f(6)` is safe).

## Mark scheme lines

Each line is `["M1", "text"]`. Keep the text short and in the same plain maths as the question, for example
`["M1", "C(7,3)(-2)^3"]`, `["A1", "-280"]`, `["M1", "x^2 terms: 3 x 84 + 1 x (-280)"]`. Every row must show the actual
expression or value with the question's numbers, never just a description like "attempts product rule": the full rules
and an example are in `docs/mark-schemes.md`.

## Sub-topics

A sub-topic is a broad heading that several questions share, so picking it in Qualifying gives a useful set. Never
name a sub-topic after a single question ("Chain rule on sin(ln x)", "Product rule warm-up"). Put that detail in the
question, not the sub-topic.

For these Maths topics use exactly one of the names below, copied exactly. A finer label goes in an optional
`"detail"` field, for example `"subtopic":"Chain rule","detail":"Negative powers"`, and is shown next to the sub-topic.

Anything else is mapped onto the names by keyword when it is imported (the list lives in `A.SUBTOPICS` in `store.js`).
The app looks at the sub-topic first, then the explanation (which usually names the rule), then the question text,
then the mark scheme rows, and only then uses the topic's fallback. On a topic with a Mixed sub-topic (like 1.7.3) the
rules named in the explanation, text and mark scheme are added up, so a question whose scheme has a "Product rule" row
and a "Chain rule" row is Mixed and proving. Words in the mark scheme like "combine" do not make a question Mixed. For 1.7.3 the fallback is Chain rule, because a question that names no rule
is almost always a chain rule one. A question lands in "Mixed and proving" only when it says mixed, proof or derive,
or names more than one rule. A detailed sub-topic that was mapped is kept as the question's `detail`.

| Topic | Sub-topics |
| --- | --- |
| 1.4.0 Binomial expansion | Expansions and coefficients, Finding unknowns, Approximations (Year 1 only: n a positive whole number) |
| 1.4.6 Binomial expansion, rational n | Expanding with rational n, Validity, Approximations, Finding unknowns, With partial fractions (Year 2: negative and fractional n) |
| 1.4.1 Sequences | nth term, Recurrence relations, Increasing, decreasing and periodic |
| 1.4.2 Sigma notation | Evaluating sums, Writing in sigma notation, Sigma with AP and GP |
| 1.4.3 Arithmetic series | nth term, Sum of terms, Problems in context, Proving the sum formula |
| 1.4.4 Geometric series | nth term, Sum of terms, Sum to infinity, Problems in context, Proving the sum formula |
| 1.7.3 Chain, product, quotient | Chain rule, Product rule, Quotient rule, Mixed and proving |
| 1.7.4 Implicit and parametric | Implicit differentiation, Parametric differentiation, Mixed |
| 1.8.4 Integration by substitution | Integration by substitution, Mixed with other topics |
| 1.8.7 Integration by parts | Integration by parts, Mixed with other topics (a question that uses both substitution and parts goes here) |
| 1.9.3 Trapezium rule | Using the rule, Over and underestimates, Working backwards (2023 P1 Q5 style), Exact value and error, In context |
| 2.4.1 Normal distribution | Finding probabilities, Inverse normal, Finding the mean or standard deviation, Approximations and modelling |

For a Maths topic not in the table, pick two to five broad headings in the same style and reuse them across
batches, then add the topic to `A.SUBTOPICS` and this table.
