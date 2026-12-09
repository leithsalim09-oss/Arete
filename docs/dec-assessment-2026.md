# December assessment, Thu 10 Dec 2026: question structures (VERY IMPORTANT)

**Priority: very important.** This is Leith's school Maths assessment (40 marks, 50 minutes, graded A* to U). Anything
written for the Dec 10 topics should match these shapes first.

**Status: rough recall, not confirmed.** Leith remembers these shapes from what they were told about the paper. Treat
them as likely, not certain, and update this file as Leith refines them.

## Known question shapes

| Order | Topic (Areté) | What Leith recalls |
|---|---|---|
| Q1 | 1.7.3 Chain, product, quotient | A product rule question that is a stationary point question: differentiate with the product rule, set dy/dx = 0, find the stationary point or points (the x value or the coordinates). Probably with e^x or ln x. (Leith, 9 Dec evening.) |
| ? | 1.8.4 Substitution and parts | Integration by substitution worth 7 marks, using a trig substitution like `x = 2cos u` (possibly `2sin u`). You find the derivative (`dx/du`) and carry on from there, probably changing the limits and integrating a trig expression. |
| ? | 1.4.6 Binomial expansion, rational n | An expansion of something like `(ax + b)^(1/3)`. Part of the expansion is given and you find the constants `a` and `b`. |
| ? | 1.4.4 Geometric series | The sequences and series question is on geometric series. A friend said it was easy, so B rank practice is the priority. |

## Other topics on the assessment (from earlier notes)

- 1.7.4 Implicit and parametric: implicit differentiation.
- 2.4.1 Normal distribution: one short question. A friend said it asks you to find an upper and a lower limit (inverse normal, often symmetric about the mean). Easy, so B rank. Questions for this carry `detail` "Upper and lower limits".

## Still unknown

- The order of every question after Q1, and the marks on each except the 7-mark integral.
- Whether the substitution is `2cos u` or `2sin u`, and whether it is a definite integral.
- Which binomial power (`1/3` or another fraction) and what part of the expansion is given.
- What the geometric series question asks (sum to infinity, convergence, a context, finding n).

## The Test area (Pit wall, `#/test`)

Built in `test.js` and linked from the Pit wall until 10 Dec 2026. Each shape above is a card with a pool of bank
questions picked by topic, sub-topic and wording (`SHAPES` in `test.js`; change a `match` there if a shape needs
different questions). A card starts a drill of 10, 20 or 40 marks through `A.startPaper`, so it is marked, rated and
graded like any race sim, and the finished paper keeps `shape` so the card can show the last five scores. "Start the
mock" builds one block per shape in paper order (about 40 marks). Drills use both Skill and Exam style questions.
New questions for these shapes should use the sub-topic names in `docs/question-format.md` and put the shape's
wording in the question (for the trig substitution card, a line like `x = 2 sin u`) so the card finds them.

The rank picker on the page sets the grade of every drill and the mock (default A). Cards: product rule needs the word
stationary, turning point, maximum or minimum in the question to count as the stationary point shape; the binomial
card needs `(a + bx)^(1/3)` or `(ax + b)^(1/3)` and "first two terms" in the question text; the normal limits card
needs `detail` "Upper and lower limits".
