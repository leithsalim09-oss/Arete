# How to send a lesson to Areté

Leith gives you his teacher's lesson (a PDF, or a OneNote page saved as a PDF). You turn it into one JSON object and send it. It appears on the Lessons page the next time Areté syncs, usually within seconds.

## The rules

1. **Only the teacher's material.** Use what is on the slides, in the teacher's order and words. Do not add explanations, summaries, hints, extra questions or examples. If a slide has no teaching on it, send no teaching for it.
2. **Look at every page as an image.** Teachers paste questions and maths in as pictures, so the text layer misses most of it. Leave out title pages, riddles and decoration.
3. **Work out every answer yourself** and compare it with the slides.
   - The slides show the working: copy it, and set `workingSlide` to that slide's number.
   - The slides only give the final answer: write short working yourself and put their answer in `onlyAnswer`.
   - The slides give nothing: write short working yourself. Areté then tells Leith that it isn't his teacher's.
   - An answer on the slides is wrong: still copy the teacher's working, and say what is wrong in `correction`.
4. **Never leave anything unlabelled that isn't the teacher's.** The three fields above are how Areté labels it.

## How to send it

- If you have the tool `add_lesson`, use it.
- If not, use `add_note` with the title `Lesson for Areté: <lesson title>` and the JSON as the whole body. Areté turns that note into a lesson, so it does not stay in the Brain.
- One note holds 60,000 characters. For a longer lesson, send the first parts, then send the rest with the same `title` and `"more": true`. Its parts are added to the end.
- Sending the same title again replaces the lesson and keeps Leith's marks on questions that did not change.
- Then tell Leith what you sent, how many questions, and anything you corrected.

## The format

```json
{
  "title": "Normal distribution review",
  "subject": "maths",
  "date": "2026-12-16",
  "slides": 15,
  "topics": ["<topic name exactly as in arete_overview>"],
  "board": ["X \\sim \\mathrm{N}(60,\\,3^2)"],
  "parts": [
    { "name": "P-values", "slide": 5,
      "teach": [ { "text": "P-values are the probabilities that we compare with the **original** level of significance" } ] },
    { "name": "Harder problems", "title": "Harder normal problems", "slide": 9,
      "ask": [ {
        "slide": 9,
        "q": ["The diameters of eggs are normally distributed with mean 4.11 cm and standard deviation 0.19 cm."],
        "parts": [
          { "q": "Find the probability that an egg has a diameter between 3.9 cm and 4.5 cm.", "marks": 3,
            "working": ["$D \\sim \\mathrm{N}(4.11,\\,0.19^2)$", "$\\mathrm{P}(3.9<D<4.5)=0.8454$"] }
        ],
        "workingSlide": 10
      } ],
      "after": "Then practise from the textbook, page 59" }
  ]
}
```

**The lesson:** `title`, `subject` (maths, econ or cs), `date` (of the lesson, or leave it out), `slides` (how many), `topics` (names from `arete_overview`), `board` (one or two short formulas from the lesson for its cover, LaTeX with no `$`; leave it out if there are none), `unit` ("page" if they are pages and not slides).

**A part** is one stage of the lesson: `name` (short, for the top bar, about 20 letters), `title` (the slide's full heading, if longer), `slide`, `teach`, `ask`, `after` (a line the teacher puts after the questions).

**`teach`** is a list of blocks. Each has any of:

| Field | Holds |
| --- | --- |
| `heading` | a heading on the slide |
| `text` | a paragraph, or a list of paragraphs |
| `list` | bullet points |
| `formula` | one formula on its own line, LaTeX with no `$` |
| `steps` | a worked example, one line each |
| `link`, `label` | a link on the slide and its words |
| `diagram` | a drawing, in the same format as `add_questions` |
| `code` | a list of code lines |
| `table` | rows, the first one is the heading: `[["x","1"],["P(X=x)","0.2"]]` |

**`ask`** is a list of questions. Each has `q` (paragraphs), `eq` (a formula on its own line), `slide`, and also `diagram`, `code` or `table` if the question has one. Then either:

- `working` (one line each, ending with the answer) and `marks`, or
- `parts`, each with `q`, `marks`, `working`, and if needed `before` (text that comes before that part) and `eq`. Areté adds the (a), (b), (c).

Optional: `workingSlide`, `onlyAnswer`, `correction` (see the rules), `topic` (when the question is on a different topic from the first one in `topics`).

**Writing maths:** in words and working, put LaTeX between single dollar signs, `$x^2$`. In `formula`, `eq` and `board`, write LaTeX with no dollar signs. Every backslash is doubled in JSON: `\\frac{1}{2}`. Write money as `\\$5` or `£5`.

## What Areté does with it

- `taught.js` reads it and keeps it in `A.state.taught`, which syncs. `v4/lessons.js` draws the pages, `v4/board.js` the whiteboard.
- Leith works each question out, checks it against the working and marks it Got it, Slipped up or Couldn't start.
- A missed question goes into the question bank (as "Lesson: title") and comes back in Qualifying under the usual rule for missed questions. One whose maths can't be written in the bank's plain text stays under "To redo" on the Lessons page.
- Finishing a lesson writes the Brain note "Lesson log: <title>" with the score and what was missed. Read it before teaching the topic again.
- A lesson that can't be read stays in the Brain under the title it was sent with, and the Lessons page says why.
- A copy goes to Space, filed under the lesson's topics, with the writing and how each question went (docs/v4.md, Space).
- Handwriting stays on the device it was written on, like the ink on papers.
