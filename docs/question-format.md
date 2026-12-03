# Writing maths in questions and mark schemes

Questions, parts, options and mark scheme lines are stored as plain text. `A.mathHtml` in `diagrams.js` turns
that text into clean maths when it is shown. Write the plain form below, never LaTeX or HTML.

| Write | Shows as | Notes |
| --- | --- | --- |
| `x^2`, `x^-1`, `x^1.5` | x², x⁻¹, x¹·⁵ | A full stop straight after a power ends the sentence. `x^3.` shows x³ then a full stop. |
| `x^(n+1)` or `x^{n+1}` | xⁿ⁺¹ | Brackets for anything longer than one number or word. |
| `D_1`, `x_(n+1)` | D₁, xₙ₊₁ | Subscripts. |
| `C(7,3)`, `7C3`, `nCr`, `(7 choose 3)` | a stacked binomial in brackets | Arguments must be a number or one letter. |
| `1 - 2x`, `-280`, `(-2)^3`, `x^-1` | real minus signs (−) | A hyphen inside a word (supply-side, x-axis) and year ranges (2008-09) stay as hyphens. |
| `3 x 4`, `3 x (x^3 term)`, `3 * 4` | 3 × 4 | The letter x is a times sign only with a space either side and a number, bracket or single letter before it. `2x` is always the variable. |
| `sqrt(x)` | √(x) | |
| `<=`, `>=`, `!=`, `+/-`, `->` | ≤ ≥ ≠ ± → | |
| `pi`, `theta`, `alpha` | π θ α | Whole words only. |

## Marks

Do not write "(4 marks)" or "[4]" at the end of a question or part. The app adds up the mark scheme and shows the
marks in a badge. Text like that is removed on import, and hidden when older questions are shown.

## Mark scheme lines

Each line is `["M1", "text"]`. Keep the text short and in the same plain maths as the question, for example
`["M1", "C(7,3)(-2)^3"]`, `["A1", "-280"]`, `["M1", "3 x (x^3 term) + 1 x (x^2 term)"]`.
