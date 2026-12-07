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
| `(1 + 2x)^(-1/2)`, `x^(3/2)` | fractional powers | Prefer brackets. Without them, `^-1/2` and proper fractions like `^1/2` or `^2/3` still read as powers, but `x^3/2` reads as x³ over 2, as in an integral. A slash inside a power stays flat. |
| `1/2`, `3x^2/2`, `a/(1 - r)`, `(x - mu)/sigma`, `x/(x^2 + 1)` | stacked fractions | Each side of the slash is one number, one term like `3x^2`, a function of one term (`sin x`, `cos 2x`, `sin^2 x`, `ln(x)`, `sqrt(x)`) or one pair of brackets (which are dropped when stacked). A space either side of the slash is fine: `ln(sin x / (1 + cos x))` and `1/sin x` both stack. `f(x)/g(x)`, years (`2008/09`), `m/s` and capital pairs like `I/O` or `AD/AS` stay as written. |
| `dy/dx`, `d^2y/dx^2`, `d/dx`, `du/dx` | stacked derivatives | |
| `D_1`, `x_(n+1)`, `S_n`, `u_n+1`, `S_inf` | D₁, xₙ₊₁, Sₙ, uₙ₊₁, S∞ | Subscripts. A single letter after `_` is a subscript, and `u_n+1` with no spaces is u sub n+1. |
| `C(7,3)`, `7C3`, `nCr`, `(7 choose 3)` | a stacked binomial in brackets | Arguments must be a number or one letter. |
| `1 - 2x`, `2x-3`, `(n-1)d`, `-280`, `(-2)^3`, `x^-1` | real minus signs (−) | A hyphen inside a word (supply-side, x-axis, alpha-beta) and year ranges (2008-09) stay as hyphens. |
| `3 x 4`, `3 x (x^3 term)`, `3 * 4` | 3 × 4 | The letter x is a times sign only with a space either side and a number, bracket or single letter before it. `2x` is always the variable. |
| `sqrt(x)` | √(x) | |
| `<=`, `>=`, `!=`, `+/-`, `->` | ≤ ≥ ≠ ± → | |
| `pi`, `theta`, `alpha`, `beta`, `mu`, `sigma`, `lambda`, `rho`, `phi`, `Phi`, `delta`, `Delta` | π θ α β μ σ λ ρ φ Φ δ Δ | Whole words only. "sigma notation" stays a word. |

## Where maths is drawn

Question text, parts, options, mark scheme lines, explanations and answers in Qualifying, Ranked, the question bank
list and the results table. Maths flashcards. In Brain notes, anything between dollar signs (`$x^2 + 1$`) is drawn as
maths, and in a note tagged `#maths` all the plain text is (code in backticks is left alone).

## Marks

Do not write "(4 marks)", "(4)" or "[4]" at the end of a question or part. The app adds up the mark scheme and shows the
marks in a badge. Text like that is removed on import, and hidden when older questions are shown (a bare "(4)" only after a full stop or question mark, so `f(6)` is safe).

## Mark scheme lines

Each line is `["M1", "text"]`. Keep the text short and in the same plain maths as the question, for example
`["M1", "C(7,3)(-2)^3"]`, `["A1", "-280"]`, `["M1", "3 x (x^3 term) + 1 x (x^2 term)"]`.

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
| 1.8.4 Substitution and parts | Integration by substitution, Integration by parts, Mixed and choosing a method |
| 2.4.1 Normal distribution | Finding probabilities, Inverse normal, Finding the mean or standard deviation, Approximations and modelling |

For a Maths topic not in the table, pick two to five broad headings in the same style and reuse them across
batches, then add the topic to `A.SUBTOPICS` and this table.
