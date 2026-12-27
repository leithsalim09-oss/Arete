# Mark schemes

Every exam question in Areté carries a mark scheme written like an Edexcel (Pearson) one. You mark yourself against
it, so a row has to tell you exactly what earns the mark. A row like "attempts product rule" or "correct answer" is not
enough: it must show the expression or value, with this question's numbers.

The format of a row (`["M1", "text"]`) and the maths spelling are in `docs/question-format.md`. This file is about what
goes in the text.

## One row per mark

| Code | Meaning | What the text must show |
|---|---|---|
| `M1` | Method mark | The method named and set up with the numbers: `u = x, dv/dx = cos 4x, so du/dx = 1, v = (1/4) sin 4x` |
| `dM1` | Method mark that depends on the M mark before it | The next method step with the numbers: `[(x^3/3) ln x - x^3/9] from 1 to e = (e^3/3 - e^3/9) - (0 - 1/9)` |
| `A1` | Accuracy mark, needs the M mark before it | The exact result after the method: `(x/4) sin 4x - ∫(1/4) sin 4x dx` |
| `B1` | Independent mark | The fact itself: `|x| < 1/4`, `du/dx = 2, so dx = du/2` |
| `""` | 0 marks: a note or an accepted alternative | `["", "ALT: x = (u - 1)/2 used directly is fine"]` |

`M2`, `A2`, `B2` count 2 marks. One row is one mark point: never write "M1A1" in one row, write two rows.

## What each mark looks like

- **Method (M).** Name the method and show it applied, with the substitution or values put in:
  `dy/dx = 3(2x + 1)^2 x 2` (chain rule), `1 + (-1/2)(4x) + ((-1/2)(-3/2)/(2!))(4x)^2` (binomial),
  `2y dy/dx` from differentiating `y^2` (implicit), `P(X > 62) = P(Z > (62 - 58)/5)` (normal).
- **Accuracy (A).** The simplified result that the method gives: `dy/dx = 2x ln x + x`, `1 - 2x + 6x^2`.
- **"Two of" rows.** For a long expansion, the first A1 can be `two of 1, -2x, 6x^2 correct`, listing the terms.
- **Final answer.** The last A1 gives the answer in the form the question asks for, followed by one of:
  - `cao`: correct answer only, no other form accepted.
  - `oe`: or equivalent, any equivalent form is fine.
  - `awrt`: anything which rounds to, for decimal answers (`awrt 0.0020%`).
  - `cso`: correct solution only, for a "show that": every step correct, the given answer reached.
- **Show that.** List the steps that must be seen (setting up, substituting, simplifying) as M and A rows, and end
  with `..., cso`. A proof's last row says what the full argument needs (`complete proof, no errors, conclusion stated`).
- **Statistics and mechanics reasons.** The actual statement, in context: `0.0571 > 0.05 so insufficient evidence to
  reject H0: no evidence the mean time has increased`, not "correct conclusion".

## Example

Integration by parts, 4 marks:

```json
[["M1", "u = x, dv/dx = cos 4x, so du/dx = 1, v = (1/4) sin 4x"],
 ["A1", "(x/4) sin 4x - ∫(1/4) sin 4x dx"],
 ["dM1", "[(x/4) sin 4x + (1/16) cos 4x] from 0 to pi/8"],
 ["A1", "pi/32 - 1/16 cao"]]
```

## Where schemes come from

- **Built-in packs** (`packs-maths-*.js`) are made by `tools/bankgen/gen.py`. Each template builds its rows from the
  numbers it picked, so every value in a scheme is computed (sympy), never typed. `bin_line(n, cx, k)` in
  `tools/bankgen/core.py` writes out a binomial series for an M1 row. A pack question's id is a hash of its question
  text only, so a scheme change keeps the id and your progress on it; gen.py also reuses the id already in the pack
  file for the same text.
- **Questions Claude adds** through the Areté connector (`add_questions`) must follow this file; the tool's description
  repeats the rules. `read_questions` reads back the questions saved in a topic with their schemes. Sending a question
  again with exactly the same `"q"` text replaces its scheme, parts, marks and answer and keeps its id, rating and
  history (`A.inbox.mergeQuestions` in `inbox.js`). The connector change needs a redeploy of
  `supabase/functions/arete-mcp` before it works.
- **Questions you paste** from the Bank page prompt: the prompt asks for the same style.

## How it looks

`mark-schemes.js` (`A.schemeSheet`, called by `A.qSchemeRows` in `quali2.js`; `.mst` in `sheet.css`) lays the rows out as the
subject's own board prints them, wherever you mark yourself. Taken from the June 2023 9MA0/01 and 7136/1 schemes and the June 2019
Eduqas Component 2 scheme.

- **Maths:** Question, Scheme and Marks, the part's total in brackets, "(n marks)", then rows worth nothing under Notes.
- **Economics:** the number boxes, the level table built from the `Level 3 (7–9 marks): ...` and `4 marks: ...` rows, "Relevant issues include", "MAXIMUM FOR QUESTION".
- **Computer Science:** Q, Answer, Mark and Total, with no lines between the points of a part.
- The real tables also have assessment objective columns. The questions do not say which objective a mark is for, so they are left out.
- Tick boxes and the typed mark are the only additions. A row's `data-i` is its place in `A.qRows`, so scoring is unchanged.
