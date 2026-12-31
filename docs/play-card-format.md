# Card standard and data format

Settled in December 2026 with the first 30 cards.

The cards are in `play/`. The first 30 are in `cards-first30.js`: use them as examples.

- `node tools/play/check.js cards-cs-data.js` checks a file. Give it several files, or card ids. It must say "All good".
- `node tools/play/build.js` then adds the cards to the app (`docs/play-cards.md`).
- Look at every new diagram, because the checker cannot see a label sitting on a line.
- Any file called `cards-<something>.js` in that folder is loaded.

## A good card

1. The exam rewards it. Say where in `why`.
2. One clear answer.
3. At most 4 marks to type. Steps and comparison tables go up to 6, essay plans and long lists up to 8 with `plan: true`.
4. Worded like the real paper. SQL says "Write an SQL command to output…".
5. You cannot get it right by remembering the card. Numbers, tables, code and markets change each time (`cases`).
6. No brackets, "or", or "e.g." asides in anything that has to be learnt.
7. The way it plays is what the exam makes you do with the fact.
8. Wrong options are real mistakes, about as long as the right one.
9. Econ cards are quick recall and diagrams, never a 9, 15 or 25 marker.
10. Maths cards are short real questions, worked out on paper, with the answer typed in (Leith, 27 Dec 2026: "they might aswell
    just ask me to do the question instead"). Never "what would you do first?". Write new ones like `play/cards-maths-questions-2.js`,
    and add each answer to `tools/checks/maths-questions.cjs`. A question uses only its own topic, or the card gets a line in
    `NEEDS` in `parts.js`. Every card for the February mock is like this. The Statistics, Mechanics and other `tier: 3` ones are still the older kind.
11. If a card would give away an unseen paper, change the question and keep the fact.

## Shape

```js
CARDS.push({
  id: 'ec-xed',              // never changes: progress hangs on it
  name: 'Cross elasticity of demand',
  subj: 'econ',              // cs, econ or maths
  topic: 'Elasticity',
  start: 'Q',                // level a new card starts at
  why: 'Where the exam uses it.',
  J: [part, part],           // recognise it
  Q: {cases: [{…}, {…}], ctx: '…', parts: [part]},   // recall it, with fresh cases
  K: {cases: [{…}], parts: [part]}                    // use it on something new
});
```

A level is a list of parts, or `{cases, parts}`. Leave out a level that would add nothing. In `parts` and `ctx`, `{name}` is filled from the case. A string that is only `'{name}'` takes the raw value, so it can be a list or a number. Aim for at least 3 cases. Maths goes between `$` signs, with `\\` for each backslash.

Any part can have `prompt`, `after: true` (stays hidden until the parts before it are done, so it can't give them away), `db: 'music'` (shows two SQL tables from `tables.js`) `isa: true` (shows the instruction set; `'reg'` or `'io'` for the other two) and `plot` (shows a graph).

A whole part can be a case: with `cases: [{a: part}]` and `parts: ['{a}']`, each case can be a different question.

A case can have its own tip: `why` next to its other values, as in `{a: part, why: '…'}`. It is shown instead of the card's `why`, so use it when the card's tip does not fit that case.

## Ways to play

| kind | Use it when the exam asks you to | Needs |
|---|---|---|
| pick | choose between confusable things | `options`, `answer`, `why`, `fixed` to keep the order. `plots: [plot, …]` in place of `options` for graphs |
| multi | find all that are true | `options`, `answers`, `need`, `why` |
| type | state, define, describe, explain | `points: [{text, ways}]`, `model`, `need` for any n of them, `plan: true` for up to 8 |
| gaps | complete steps or code | `prompt` with `[[0]]`, `gaps: [[accepted…]]`, `show`, `exact` for no spelling slack |
| num | calculate | `label`, `answer`, `tol`, `unit`, `near: [{v, note}]`, `model`, `answerText` |
| order | give a process or chain | `steps` in the right order |
| tiles | build a short formula | `slots`, `tiles`, `answer` |
| sort | classify quickly | `bins`, `items: [{text, bin, why}]`, `show` |
| compare | compare two things | `cols`, `rows: [{label, cells: [{text, ways}, {text, ways}]}]` |
| fields | find what is wrong with a table | `table`, `key`, `cols`, `rows`, `answers`, `why` |
| sql | write a whole command | `db`, `model`, `points: [{text, re}]`. It is really run, on shown and hidden data, so any correct command has full marks. Works for SELECT, INSERT, UPDATE, DELETE and CREATE TABLE. A CREATE TABLE has no `db`, and each point has `chk` as well as `re`: `'fields'` (or `'fields:open'` when the question shows no example ID, so an ID can be a number or text), `'pk'`, `'notnull'`, `'optional'`, `'notnull:Field+Field'`, `'text:Field'` or `'money:Field:3'` for 3 digits before the point |
| asm | write a program | `algorithm`, `tests: [{in, out}]`, `model`, `points`. It is really run. `set: 'reg'` for R, S and T, `set: 'io'` for IN, OUT n, SUB n, JPOS, `only: ['IN', …]` to show fewer instructions, `forever: true` if it must keep asking for input. For a few lines of a program, `before` and `after` hold the hidden lines round them |
| algo | write a whole algorithm | `tests`, `model`, `points: [{text, re}]`, up to 9. It is really run. A test is `{vars: {myArray: [3, 1], n: 2}, in: [typed values], then: {name: value}}`, and can have `nums` for the numbers output in order, `only: true` for no others, and `says` or `never` for a pattern in the output, and `show` for what to print. `must` is a pattern the answer needs whatever it outputs, such as a call to itself in a recursive one, or the comparison that makes it a bubble sort and not some other sort |
| bool | simplify a Boolean expression | `from: 'NOT(A+B).B'`, `answer: '0'`, `marks`, `model: ['$= …$']`. Every line typed is checked against `from` |
| trace | complete a table | `cols`, `rows`. A cell that is a list is a blank: `['20']`, `['LDA 20', '110']`. `per: 'row'` for a mark a row, `why` |
| label | label or complete a diagram | below |
| tree | build a binary tree | `start` holds the root, `add: [30, 70, …]`, `why`. 12 values at most |
| spot | find the wrong line | `lines`, `wrong`, `fix` |
| draw | draw and read a diagram | below |

CREATE TABLE uses `type` with `code: true` and `re` on each point. A point with `line: true` has to be found on one line, which stops the parts of a list of arrows mixing.

**Marking typed answers.** `ways` is a list of ways to earn the point. Each way is a list of groups, and one phrase from every group must appear. `'rais*'` matches any ending. Small spelling slips are allowed. Write the synonyms a student would really use. "I said this" covers the rest. Copying out the question must earn nothing. One loose word must not earn a mark either, unless that word is the whole answer: "fixed" is not "fixed length". With `re`, ask for two ideas in one sentence: `(?=[^.]*(?:cost|expens))[^.]*(?:fast|cache)`. If a point has a direction, the marking must need it: "interest rates" alone is not "interest rates fall". `not: ['do not reject']` on a point stops a phrase that makes it wrong.

**near** holds the wrong answers people really get, with a note saying what went wrong.

## Diagrams

Both axes run from 0 to 100.

```js
{kind: 'draw', x: 'Quantity', y: 'Price',
 curves: [{id: 'S', line: [[10, 10], [90, 90]]}, {id: 'D', line: [[38, 96], [62, 8]], moves: false}],
 places: {E1: {meet: ['S', 'D']}, E2: {meet: ['S2', 'D']}},
 show: [{at: 'E1', price: 'P1', quantity: 'Q1'}],
 steps: [
  {do: 'shift', ask: 'Show the change.', curve: 'S', dir: -1, say: '…'},
  {do: 'gap', ask: '…', between: ['S2', 'D'], at: 'E1', label: 'shortage', say: '…'},
  {do: 'point', ask: '…', at: 'E2', price: 'P2', quantity: 'Q2', say: '…'},
  {do: 'area', ask: '…', corners: ['E2', 'E1', 'T'], label: 'welfare loss', say: '…'},
  {do: 'choose', ask: '…', options: ['…'], answer: 0, say: '…'}]}
```

- A shifted curve is called `S2` unless `as` names it. `asLabel` sets its label, `by` how far it moves, and `keep: true` leaves the first curve solid, as for MSC or S + tax.
- Places: `{meet: [a, b]}`, `{on: 'S', under: 'E2'}` (same quantity), `{on: 'S', level: 'E1'}` (same price), `{yaxis: 'E1'}`, `{xaxis: 'E1'}`, `{x: 'E2', y: 'E1'}`.
- A wrong step loses its mark and is then drawn correctly, so later steps are judged on a right diagram. `say` is the examiner's sentence for that step and is shown either way.
- Steep demand for inelastic, flat for elastic. An area thinner than 5 units is too small to tap.

### Curves

- `via: [[x, y], …]` is a smooth curve through the points, `pts: […]` joins them with straight lines, `flat: 30` or `flat: 'E1'` is a horizontal line, `upright: 82` a vertical one. `from` and `to` cut a curve short.
- `{id: 'MC', cost: 'MC'}`, `'ATC'`, `'AVC'` and `'AFC'` come from one cost function, so MC cuts ATC and AVC at their lowest points. ATC is lowest at about (52, 42), AVC at (40, 26). Change them with `costs: {F, a, b, c}` on the part. `costs: {tangent: 'AR'}` makes ATC just touch AR at the profit maximising output.
- `{id: 'MR', mr: 'AR'}` and `{id: 'TR', tr: 'AR'}` are worked out from a straight AR.
- `dash: true`, `labelAt: [x, y]`, `label: ''` for no name. List AR before anything that uses it.
- If a bent curve is crossed twice, a place takes the crossing furthest right, unless it has `near: [x, y]`.
- More places: `{low: 'ATC'}`, `{high: 'TR'}`, or just `[40, 60]`.

### More steps

- `{do: 'curve', curve: 'MR'}`: tap that curve. Its name is hidden until then.
- `{do: 'level', as: 'Pmax', y: 28, side: 'below', of: 'E1'}`: put in a horizontal line on the right side of a place. It is a curve called Pmax afterwards.
- `shift` with `axis: 'y'` moves up (`dir: 1`) or down. `through: 'E2'` moves it exactly far enough to pass through a place. After a shift, S2 can shift again to S3.
- `gap` with `under: 'E2'` in place of `at` is a vertical gap, such as a tax.
- An `area` corner can follow a curve: `{along: 'MC', from: 'E', to: 'M'}`. Labels of one or two letters are printed on the area.
- Any step can have `add: [curves]`, `fade: ['AR']` and `show: [{at, price, quantity, label}]`, which happen once it is done.

### Two diagrams side by side

`panels: [{title, x, y}, {title, x, y}]` in place of `x` and `y`, then `panel: 1` on the curves, `show` and steps of the right one. Names are shared, so `{on: 'MC', level: 'E1'}` reads the market price across to the firm.

```js
{kind: 'draw', panels: [{title: 'The market', x: 'Quantity', y: 'Price'}, {title: 'One firm', x: 'Output', y: 'Costs and revenue'}],
 curves: [{id: 'S', line: [[8, 40], [62, 94]]}, {id: 'D', line: [[10, 92], [90, 12]]},
  {id: 'MC', cost: 'MC', panel: 1}, {id: 'ATC', cost: 'ATC', panel: 1}, {id: 'AR', label: 'AR = MR', flat: 'E1', panel: 1}],
 places: {E1: {meet: ['S', 'D']}, F1: {on: 'MC', level: 'E1'}, L: {low: 'ATC'}, E2: {on: 'D', level: 'L'}}, …}
```

## Labelled diagrams

```js
{kind: 'label', w: 104, h: 60,
 boxes: [{id: 's', at: [16, 12], w: 26, h: 12, text: 'STUDENT'}, {id: 'l', at: [52, 12], w: 26, h: 12, slot: 'LESSON'}],
 links: [{from: 's', to: 'l', ends: ['one', 'many'], endsSlot: true, say: 'One student books many lessons.'}],
 extra: ['TEACHER']}
```

- `at` is the middle of the box. About 100 wide fits the card. `text` is given, `slot` is a gap with that answer, `extra` holds wrong labels.
- Boxes can be `round`, `plain` (text only) or `frame: true` (a dashed outline round others, listed first).
- Links take `arrow: 'to'` or `'both'`, `text`, `slot`, `dash`, and `via: [[x, y]]` for corners. `ends` draws one or many; `endsSlot: true` makes the student choose, for a mark a link. Leave at least 10 between linked boxes.
- `reuse: true` lets a label be used more than once. Slots with the same `g` can be filled in any order.

## Graphs

`plot: {x: [-5, 5], y: [-4, 4], curves: ['x^2-3', {f: '1/x', dash: true, from: 0.2, to: 4}], points: [[0, -3, 'A']], lines: [{x: 2, label: 'x = 2'}], xticks: [[3.1416, 'π']], yticks, grid: true, xname, yname}`. Functions: sin cos tan sec cosec cot asin acos atan exp ln sqrt abs, and pi and e. A point's label moves with two more numbers: `[0, -3, 'A', -8, 10]`. `shade: {f, from, to}` shades under a curve.

## Learn screens

`play/learn-<topic id>.js` holds one for each card of a Comp Sci topic, by card id. Add the file to `sw.js`, then run `build.js`.

```js
'cs-mar': {
  lines: ['two or three short lines', 'with <b>new words</b> explained the first time they are used'],
  eg: 'one worked example',        // or pic: {w, h, boxes, links}, a drawing as in a `label` part. hot: true colours a box
  ask: {q: 'One easy question?', options: ['The right one first', 'Wrong', 'Wrong', 'Wrong'], why: 'One line.'}}
```

- Explain the idea. Do not reword the mark scheme.
- The easy question must not answer the card. `check.js` refuses one that earns a mark on it, or has the same answer as a pick.
- 72 words of lines at most, so the screen fits an iPad on its side without scrolling.

## Splitting the work

New SQL tables go in the CS files with `Object.assign(TABLES, {…})`.

When a card replaces an old one, put the old front in `replaces`, and its progress carries over. `tier` 3 means after the February mocks.

Tiles are shuffled each time and marked by their text. In a `spot`, a line shows as code if the card says `code: true`, or it is indented, has `::=` or starts with `SELECT `; other lines render maths. `multi` keeps its order with `fixed: true`.

## Big question cards

Long Maths questions have ids starting `ma-big-`. They were find the slip and plan it cards until Leith asked for real questions, and now each part has a box to type in.

`steps: true` on the card, with `after: true` on every part but the first, shows one part at a time. The button says "Next part", each `pick` is marked before the next part opens, and earlier parts can't be changed. So a later prompt may give away an earlier answer, but a `why` must not give away a later one.
