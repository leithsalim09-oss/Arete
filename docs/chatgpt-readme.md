# Areté: a briefing for ChatGPT

Paste this whole file into ChatGPT (or into a custom GPT's instructions) before asking it to help with Areté.
It says what the app is, how it works, and the exact formats it accepts, so ChatGPT does not have to guess.

---

## 1. What Areté is

Areté (Greek for "excellence") is my personal A level revision app. I built it for myself. I study three subjects:

| Subject | Id | Exam board |
| --- | --- | --- |
| Maths | `maths` | Edexcel (9MA0) |
| Computer Science | `cs` | Eduqas |
| Economics | `econ` | AQA |

The idea: every topic has a chess-style rating that moves when I answer questions, and the whole app is themed
like Formula 1. I race my past self and a grid of simulated rival drivers. Topics I stop revising go rusty.

It is a web app (plain HTML and JavaScript, no build step, no framework) that works offline and installs on a
phone. Data is saved in my browser and synced to my own Supabase database. Repo:
https://github.com/leithsalim09-oss/Arete

## 2. How the app works

- **Topics and ratings.** Each subject has a fixed list of topics (section 6). Every topic has a Glicko rating
  (a chess-style rating that also tracks how sure it is). Subject rating is the average of the topics I have started,
  and overall rating is the average of the subjects. Ratings map to a projected grade: A* 1900, A 1700, B 1550,
  C 1400, D 1250, E 1100. Topics left alone for 14 days slowly lose rating.
- **Ranks.** Beginner, Club Player (1000), Candidate Master (1400), Master (1800), International Master (2100),
  Grandmaster (2400), Magnus (2700). Each rank has an F1 car, from Kart up to Formula 1.
- **Question difficulty.** Every question has its own rating, set when it is added, and it adjusts as I answer it.
- **Ranks (B, A, A*).** Ratings read as ranks on A level letters: E from 1100, D 1250, C 1400, B 1550 to 1699,
  A 1700 to 1899, A* 1900 to 2049, and S from 2050 (the top tier above A*). Topics have a rank (grade) too, and topic
  papers and the Test area are set at a rank, for example a B or A paper. So when I ask for "B" or "A*" questions,
  I mean questions rated inside that range. Full scale: docs/ranks.md.
- **Sub-topics.** Each question has a broad sub-topic shared by several questions, so I can pick a sub-topic to
  practise in Qualifying.
- **Qualifying** is where ratings come from. I pick subject, topic, sub-topic and format (multiple choice or exam).
  It is Ranked weekends only (Normal laps were removed in December 2026):
  - **Ranked weekend:** three knockout segments, Q1, Q2 and Q3, against simulated drivers. Questions get harder each
    segment (around 1450, 1650 and 1850), so a topic needs a spread of difficulties for all three to have material.
    Par is 50 seconds per multiple choice question and 72 seconds per exam mark. A wrong multiple choice answer adds
    60 seconds; each exam mark I miss adds 90 seconds (adjustable).
  - **Card sprint** is on the Cards page: clear due flashcards against the clock.
- **Sessions:** pure focus time with a timer and an animated car. Sessions never change ratings.
- **Season:** Season 1 started Monday 30 November 2026. Each round is a week (Monday to Sunday). The study hours I
  log in Sessions are the race, ranked against 20 rival drivers in 10 teams plus my past-self ghost (22 cars), and
  score F1 points (25, 18, 15, 12, 10, 8, 6, 4, 2, 1). A ranked qualifying weekend scores pole points.
- **Driver standings:** me against past versions of me (last week, last month, day one, Peak You, and a Pace Car
  for my target grade).
- **Cards:** Anki-style flashcards with decks, new/learning/review queues, Again/Hard/Good/Easy on Anki's SM-2
  scheduler. Card types: basic, reversed, cloze, scheme (section 5).
- **Brain:** my notes, in Markdown, linked with `[[Note title]]` and tagged with `#tags`, with search, backlinks
  and a graph. Notes include things like "How Areté works", "Question format", "Paper-writing guide" and a
  "Mistakes log".
- **Telos:** a countdown page to my exams and results day.

## 3. How you (ChatGPT) help

You cannot reach the app directly. You help by writing text that I paste into it:

1. **Questions:** reply with a JSON array in the format in section 4. I paste it into
   Settings, Question bank, "Step 2. Bring the questions in". The app checks each item and tells me which ones it
   skipped and why.
2. **Flashcards:** reply with CSV in the format in section 5. I import it on the Cards page.
3. **Notes:** reply with a Markdown note (title plus body, using `[[links]]` and `#tags`). I paste it into the Brain.
4. **Advice and explanations:** explain topics, mark my answers against a mark scheme, plan revision. Aim at my
   weakest and most rusty topics if I tell you my ratings.

## 4. Question format (exact)

Reply with **only** a JSON array, starting with `[` and ending with `]`. No prose before or after, no code
comments, no trailing commas. Every item needs:

- `"subject"`: `"maths"`, `"cs"` or `"econ"`
- `"topic"`: a topic name copied exactly from section 6 (for Maths the number alone, like `"1.7.3"`, also works)
- `"subtopic"`: a broad heading (rules in section 4.3)
- `"type"`: one of the types below
- `"q"`: the question text
- `"difficulty"`: `"easy"` (1200), `"standard"` (1500), `"hard"` (1800), `"exam"` (2000) or `"stretch"` (2300), or a rating number such as `1620`, or a rank `"B"`, `"A"` or `"A*"` (stored as the middle of that rank: B 1625, A 1800, A* 1975)
- `"explanation"`: a short method note shown after I answer (optional but wanted)

### 4.1 Types

**Multiple choice** (`mcq`). 2 to 6 options. `answer` is the index of the correct option, starting at 0.

```json
{"type":"mcq","subject":"maths","topic":"1.8.4 Substitution and parts","subtopic":"Integration by parts","q":"Using integration by parts, the integral of x e^x dx is","options":["x e^x - e^x + c","x e^x + e^x + c","e^x + c","x^2 e^x / 2 + c"],"answer":0,"difficulty":"standard","explanation":"u = x, dv = e^x dx gives x e^x - integral of e^x dx."}
```

**Exam question** (`exam`), marked by me against the scheme. The scheme is a list of `["code","text"]` rows.

Maths: write the scheme the way Edexcel does, with M1, A1, B1, dM1 and ft.

```json
{"type":"exam","subject":"maths","topic":"1.8.4 Substitution and parts","subtopic":"Integration by parts","q":"Find the exact value of the integral from 1 to e of x^2 ln x dx.","scheme":[["M1","u = ln x, dv/dx = x^2"],["A1","(x^3/3) ln x - integral of x^2/3"],["M1","substitute the limits 1 and e"],["A1","(2e^3 + 1)/9"]],"difficulty":"hard","explanation":"Parts with u = ln x."}
```

A question with parts uses `"parts"` instead of `"scheme"`:

```json
{"type":"exam","subject":"maths","topic":"1.4.0 Binomial expansion","subtopic":"Expansions and coefficients","q":"f(x) = (1 - 2x)^7","parts":[{"label":"a","q":"Find the first three terms of the expansion of f(x) in ascending powers of x.","scheme":[["M1","C(7,1)(-2x) or C(7,2)(-2x)^2"],["A1","1 - 14x"],["A1","+ 84x^2"]]},{"label":"b","q":"Hence find the coefficient of x^2 in (3 + x)(1 - 2x)^7.","scheme":[["M1","3 x 84 + 1 x (-14)"],["A1","238"]]}],"difficulty":"exam","explanation":"Multiply out only the terms that give x^2."}
```

Economics and Computer Science: use `"1"` as the code for each mark point.

```json
{"type":"exam","subject":"econ","topic":"Supply-side policies","subtopic":"Evaluating supply-side policy","q":"Explain one reason why supply-side policies may take a long time to increase LRAS.","scheme":[["1","Identifies a policy, such as spending on education"],["1","Explains the time lag before workers are more skilled"],["1","Links higher productivity to an outward shift of LRAS"],["1","Develops the chain of reasoning in context"]],"difficulty":"hard","explanation":"Time lags are a key evaluation point."}
```

How marks are counted:
- The app adds up the marks from the scheme. Each code counts by its number (`M1` = 1, `A2` = 2, `B1` = 1).
  A row can hold several codes, like `["M1 A1","..."]`, which is 2 marks.
- A row coded `ALT` is an alternative method. It can be ticked but does not add to the total.
- Do **not** write "(4 marks)" or "[4]" in the question or part text. The app shows marks in a badge and
  strips that text on import. A `"marks"` field is optional and only used if the scheme adds up to nothing.

**Number answer** (`num`), marked by the app. `tolerance` is how far off is still correct (default 0.01).

```json
{"type":"num","subject":"maths","topic":"1.8.4 Substitution and parts","subtopic":"Integration by substitution","q":"Evaluate the integral from 0 to 1 of 2x e^(x^2) dx. Give your answer to 3 decimal places.","answer":1.718,"tolerance":0.001,"difficulty":"hard","explanation":"Substitute u = x^2: the integral is e - 1."}
```

**Short text answer** (`short`), marked by the app. Accepted alternatives are separated by `|`.

```json
{"type":"short","subject":"cs","topic":"Sorting algorithms","subtopic":"Merge sort","q":"Which sorting algorithm repeatedly splits the list in half and then merges the sorted halves?","answer":"merge sort|mergesort","difficulty":"easy","explanation":"Merge sort is divide and conquer, O(n log n)."}
```

**Trace table** (`trace`, Computer Science). `"code"` is a list of lines. `"fill"` lists the column numbers
(from 0) I must fill in; the other columns are shown. `"print"` is the final output, if any. Marks are one per
cell to fill, plus one for the output.

```json
{"type":"trace","subject":"cs","topic":"Programming fundamentals","subtopic":"Iteration","q":"Complete the trace table.","code":["total = 0","for i = 1 to 3","  total = total + i","next i","print(total)"],"trace":{"cols":["i","total"],"rows":[["1","1"],["2","3"],["3","6"]],"fill":[1],"print":"6"},"difficulty":"standard","explanation":"total adds 1, then 2, then 3."}
```

Any question can also carry `"code":["line 1","line 2"]` to show code or pseudocode.

There is also an older `self` type (`"scheme":["point 1","point 2"]`, one mark per point). Prefer `exam`.

### 4.2 Diagrams

Only Economics and Computer Science questions can have drawn diagrams. For Maths, describe any figure in words in `"q"`.

Economics, supply and demand style graphs. Coordinates run 0 to 100 on both axes. Curves are straight lines through
two points; a vertical line (like LRAS) uses two points with the same x.

```json
"diagram":{"type":"axes","alt":"Demand shifting right","xLabel":"Quantity","yLabel":"Price","curves":[{"id":"S","label":"S","pts":[[8,12],[92,86]],"color":"#7FD4B5"},{"id":"D1","label":"D1","pts":[[8,86],[92,12]],"color":"#E7EEF0"},{"id":"D2","label":"D2","pts":[[26,90],[100,25]],"color":"#B9ADFF"}],"shifts":[{"from":"D1","to":"D2"}],"points":[{"label":"E1","intersect":["S","D1"],"guides":true,"yTick":"P1","xTick":"Q1"},{"label":"E2","intersect":["S","D2"],"guides":true,"yTick":"P2","xTick":"Q2"}]}
```

Computer Science, logic circuits. Gate types are AND, OR, NOT.

```json
"diagram":{"type":"logic","alt":"AND, NOT and OR gates","inputs":[{"id":"A","y":40},{"id":"B","y":80},{"id":"C","y":150}],"gates":[{"id":"g1","type":"AND","x":120,"y":40,"from":["A","B"]},{"id":"g2","type":"NOT","x":120,"y":130,"from":["C"]},{"id":"g3","type":"OR","x":250,"y":85,"from":["g1","g2"]}],"output":{"from":"g3","label":"Q"}}
```

Only add a diagram when the question needs one.

### 4.3 Sub-topics

A sub-topic is a broad heading several questions share. Never name it after one question ("Chain rule on sin(ln x)").
For these Maths topics use exactly one of these names:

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

For any other topic, pick two to five broad headings in the same style and reuse them across batches.

**Copy the sub-topic name exactly** from the table. Do not invent finer ones such as "Negative fractional powers" or
"Logarithmic powers": the app cannot tell which broad heading they belong to. If you want a finer label, add it as
`"detail"`, for example `"subtopic":"Chain rule","detail":"Negative powers"`. It is shown next to the sub-topic.
Use "Mixed and proving" (or "Mixed") only for a question that really needs more than one rule, or a proof.

### 4.4 Writing maths

Questions, options and mark scheme lines are plain text that the app turns into proper maths. **Never use LaTeX
(`\frac`, `$...$`) or HTML.**

| Write | Shows as |
| --- | --- |
| `x^2`, `x^-1`, `x^1.5` | x², x⁻¹, x¹·⁵ (without brackets a power is one number or one letter, so `3x^2y` is 3x²y) |
| `e^2x` or `e^(2x)` | e²ˣ |
| `x^(n+1)` or `x^{n+1}` | xⁿ⁺¹ (brackets for anything longer than one number or word) |
| `D_1`, `x_(n+1)`, `S_n`, `S_inf` | D₁, xₙ₊₁, Sₙ, S∞ |
| `1/2`, `3x^2/2`, `a/(1 - r)`, `(x - mu)/sigma` | stacked fractions (no spaces round the slash; each side one term or one bracket) |
| `dy/dx`, `d^2y/dx^2` | stacked derivatives |
| `C(7,3)`, `7C3`, `(7 choose 3)` | a stacked binomial coefficient |
| `1 - 2x`, `-280`, `(-2)^3` | real minus signs |
| `3 x 4`, `3 * 4` | 3 × 4 (a spaced x between numbers, brackets or single letters is times; `2x` is always the variable) |
| `sqrt(x)` | √(x) |
| `<=`, `>=`, `!=`, `+/-`, `->` | ≤ ≥ ≠ ± → |
| `pi`, `theta`, `alpha`, `mu`, `sigma`, `lambda`, `Phi` | π θ α μ σ λ Φ |

Keep mark scheme lines short and in the same plain maths, like `["M1","C(7,3)(-2)^3"]`, `["A1","-280"]`.

### 4.5 Quality rules

- Work out every answer yourself before replying. Check every mark scheme total and every `mcq` answer index.
- Match the real exam board's style and command words, but write original questions. Do not copy past papers word for word.
- Give a spread of difficulty so Q1, Q2 and Q3 in Ranked all have questions. I am aiming for A* in Maths and
  Economics, so most questions should be hard or exam, with a few standard.
- Use topic names exactly as listed in section 6. A topic that does not match is skipped.

## 5. Flashcard format (CSV)

One card per line: `front, back, tags`. An optional header row can name the columns
`Front, Back, Tags, Deck, Type, Extra`. Type is `Basic`, `Basic (and reversed card)`, `Cloze` or `Scheme`.

- Decks use `::` for subdecks, like `Economics::Supply side`.
- Cloze: put `{{c1::answer}}` or `{{c1::answer::hint}}` in the front; one card is made per number (c1, c2...).
- Scheme cards: the front is the question and the back is the mark points, one per line.
- Simple HTML is allowed: `b i u em strong br sub sup ul ol li table code pre img`.
- Quote a field that contains a comma, and write a quote inside it as `""`.

```csv
Front,Back,Tags,Deck
Define privatisation,The transfer of a firm from the public sector to the private sector.,econ supply-side,Economics::Supply side
Supply-side policies shift {{c1::LRAS}} to the {{c2::right}},,econ,Economics::Supply side
What is the time complexity of binary search?,O(log n),cs searching,Comp Sci::Algorithms
```

Re-importing a card with the same front in the same deck updates it and keeps its progress.

## 6. Topic names (use exactly)

**Maths (Edexcel 9MA0)**
- Proof: 1.1.0 Methods of proof
- Algebra and functions: 1.2.0 Indices, 1.2.1 Surds, 1.2.2 Quadratics, 1.2.3 Simultaneous equations, 1.2.4 Inequalities, 1.2.5 Polynomials, 1.2.6 Graphs of functions, 1.2.7 Composite and inverse functions, 1.2.8 Transformations, 1.2.9 Partial fractions, 1.2.10 Functions in modelling
- Coordinate geometry: 1.3.0 Straight lines, 1.3.1 Circles, 1.3.2 Parametric equations, 1.3.3 Parametric modelling
- Sequences and series: 1.4.0 Binomial expansion, 1.4.1 Sequences, 1.4.2 Sigma notation, 1.4.3 Arithmetic series, 1.4.4 Geometric series, 1.4.5 Sequences in modelling, 1.4.6 Binomial expansion, rational n
- Trigonometry: 1.5.0 Sine and cosine rules, radians, 1.5.1 Small-angle approximations, 1.5.2 Trig graphs and exact values, 1.5.3 Reciprocal and inverse trig, 1.5.4 Identities, 1.5.5 Addition, double angle, harmonic form, 1.5.6 Solving trig equations, 1.5.7 Trig proofs, 1.5.8 Trig in context
- Exponentials and logarithms: 1.6.0 Exponential functions, 1.6.1 Exponential model, 1.6.2 Logarithms, 1.6.3 Laws of logs, 1.6.4 Exponential equations, 1.6.5 Log graphs, 1.6.6 Growth and decay
- Differentiation: 1.7.0 First principles, second derivative, 1.7.1 Standard functions, 1.7.2 Applications, 1.7.3 Chain, product, quotient, 1.7.4 Implicit and parametric, 1.7.5 Constructing differential equations
- Integration: 1.8.0 Fundamental theorem, 1.8.1 Standard integrals, 1.8.2 Definite integrals and areas, 1.8.3 Limit of a sum, 1.8.4 Substitution and parts, 1.8.5 Partial fractions in integration, 1.8.6 Differential equations
- Numerical methods: 1.9.0 Locating roots, 1.9.1 Iteration, 1.9.2 Newton-Raphson, 1.9.3 Trapezium rule, 1.9.4 Numerical methods in context
- Vectors: 1.10.0 Vectors in 2D and 3D, 1.10.1 Magnitude and direction, 1.10.2 Vector operations, 1.10.3 Position vectors, 1.10.4 Vector problem solving
- Statistics: 2.1.0 Populations and sampling, 2.2.0 Single-variable diagrams, 2.2.1 Scatter and regression, 2.2.2 Central tendency and variation, 2.2.3 Outliers and cleaning, 2.3.0 Mutually exclusive and independent, 2.3.1 Conditional probability, 2.3.2 Modelling with probability, 2.4.0 Binomial distribution, 2.4.1 Normal distribution, 2.4.2 Selecting distributions, 2.5.0 Language of hypothesis testing, 2.5.1 Binomial hypothesis test, 2.5.2 Normal hypothesis test
- Mechanics: 3.6.0 SI units, 3.7.0 Language of kinematics, 3.7.1 Kinematic graphs, 3.7.2 Constant acceleration, 3.7.3 Calculus in kinematics, 3.7.4 Projectiles, 3.8.0 Newton's first law, 3.8.1 Newton's second law, 3.8.2 Weight and gravity, 3.8.3 Connected particles, 3.8.4 Resultant forces, 3.8.5 Friction, 3.9.0 Moments

**Computer Science (Eduqas)**
- Programming: Programming fundamentals, Procedural programming, Object-oriented programming, Recursion, Testing and debugging
- Algorithms: Algorithms, Searching algorithms, Sorting algorithms, Graph and path algorithms, Complexity and Big O
- Data structures: Data structures, Stacks and queues, Linked lists, Trees, Hash tables
- Systems: Computer architecture, Operating systems, Software development, Databases and SQL
- Data and logic: Data representation, Boolean logic, Networks, Cyber security, Legal and ethical issues

**Economics (AQA)**
- Microeconomics: Economic methodology and the economic problem, Individual economic decision making, Price determination in a competitive market, Elasticity, Production, costs and revenue, Perfect competition and monopoly, Market structures, The labour market, Income and wealth distribution, Market failure, Government intervention
- Macroeconomics: Measures of economic performance, Aggregate demand and supply, Economic growth, Macroeconomic objectives and policy, Financial markets and monetary policy, Fiscal policy, Supply-side policies, The international economy

Fiscal policy and Supply-side policies are separate topics. Use one or the other, never "Fiscal and supply-side policies".

These are the default lists. I may have added or renamed topics in the app; if I give you a different list, use mine.

## 7. Do and don't

Do:
- Reply with pure JSON (for questions) or pure CSV (for cards) when I ask for them, so I can paste the reply straight in.
- Verify every answer and mark scheme before replying.
- Use plain-text maths (section 4.4) everywhere.
- Aim questions at my weakest, emptiest or most rusty topics when I tell you my ratings.

Don't:
- Don't use LaTeX, Markdown formatting or HTML inside question JSON.
- Don't put "(n marks)" in question text.
- Don't invent topic names or subjects. Don't use subjects other than `maths`, `cs` and `econ`.
- Don't name a sub-topic after a single question.
- Don't add comments or explanations around the JSON array.
- Don't copy exam board material word for word.
- Don't suggest changes to the app's code unless I ask: it is plain HTML and JavaScript with no build step, and
  any change to a file also needs `VERSION` in `sw.js` bumped.
