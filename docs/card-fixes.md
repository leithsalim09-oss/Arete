# How to fix a card in Areté

Leith plays flashcards in Areté. When a card is wrong, or gives a mark it should not, Leith presses "Something wrong with this card?" and writes a comment. Those cards go on a list. When Leith says **"fix my cards"**, fix every card on it.

## What to do

1. Read the list: the Brain note `Cards to fix`, or the tool `cards_to_fix` if you have it. For each card it gives Leith's comment, what the card asked, what Leith answered, the mark Areté gave, and the whole card as JSON.
2. Work out what is really wrong. A comment such as "it said it was right" nearly always means a `ways` list that is too easy to match. Check the fact itself against the exam board's mark scheme too.
3. Change as little as possible, then send it.
4. Tell Leith in a line or two what you changed on each card. If a comment is not about a mistake, or the card is right, say so and why. Do not change a card just to agree.

Areté checks each fix the next time it is open. If the fix passes, it is on the card straight away, Leith keeps their progress, and the old version is kept so they can go back to it. If it fails, the card stays as it was, and `Cards to fix` says why at the top. Read that note again after Areté has synced, and send a corrected fix for anything there.

## How to send a fix

- If you have the tool `fix_card`, use it, once for each card.
- If not, use `add_note` with the title `Card fix for Areté: <card id>` and only this JSON as the body. Areté picks that note up, so it does not stay in the Brain.

```json
{
  "card": {
    "id": "cs-hash-purpose",
    "why": "Two marks: it is a mathematical function, and the output has a fixed length.",
    "Q": [ {
      "kind": "type",
      "prompt": "State what is meant by a hashing algorithm. [2]",
      "points": [
        { "text": "A mathematical function applied to data", "ways": [ [ ["mathematical", "mathematic*", "calculation"], ["function", "formula", "algorithm", "operation"] ] ] },
        { "text": "It gives a value of fixed length", "ways": [ [ ["length", "size", "digits", "bits"], ["fixed", "same", "set", "constant"] ] ] }
      ],
      "model": "A mathematical function applied to a piece of data. It gives a value of fixed length."
    } ]
  },
  "changed": "It now needs fixed length, not just fixed.",
  "tests": [
    { "level": "Q", "answer": "mathmatical formula that calculates fixed values", "marks": 1 },
    { "level": "Q", "answer": "a mathematical function that gives an output of fixed length", "marks": 2 }
  ]
}
```

- `id` is copied exactly from the list. Never change it: Leith's progress hangs on it.
- Send only the parts that change: `why`, `start`, `ctx`, `steps`, `code`, `J`, `Q`, `K`. Each one you send **replaces the whole of the old one**, so copy it from the list, change what is wrong, and send all of it, every case included. Parts you leave out stay as they are. The name, subject and topic cannot be changed.
- If the same mistake is in more than one level, fix them all.
- `changed` is one short plain line for Leith.
- `tests` are typed answers with the mark each should get. Always send two: Leith's own answer with the mark it should have had, and a different full marks answer in a student's words. Areté marks them with your fix and refuses it if a mark is not what you said. `level` is J, Q or K. If the level has `cases`, add `"case": 0` for the first one. Only levels with a typed answer can be tested.
- Inside JSON, every backslash in maths is doubled: `"$\\frac{1}{2}$"`.

## How typed answers are marked

- `points` are the marks. `text` is what Leith sees. `ways` is a list of ways to earn that mark.
- A way is a list of groups, and **every group must be matched**. A group is a list of words or phrases that count as the same thing, and one of them is enough. So `[["fixed", "same"], ["length", "size"]]` is one way, and it needs "fixed" or "same" **and** "length" or "size". That makes `ways` three lists deep, even with one way and one group: `"ways": [[["RAM"]]]`.
- A phrase such as `"fixed length"` must appear in that order, close together. Two groups can be matched in any order.
- `"rais*"` matches any ending. Small spelling slips are allowed already, so do not add misspellings.
- One loose word must never earn a mark. If the mark is for two ideas, use two groups. One group is enough only when one word is the whole answer, such as naming a protocol.
- If the point has a direction, need it: "interest rates" is not "interest rates fall".
- Copying out the question must earn nothing.
- `not` holds phrases that turn it wrong: `"not": ["do not reject"]`.
- Do not make it too strict. Think of three ways a student would really say it, and check that each one scores.

## The card rules

- No brackets, "or", "e.g." or optional extras in anything that has to be learnt. Each card is exactly what full marks needs.
- At most 4 marks to type.
- Word it like the real paper: Eduqas for Computer Science, AQA for Economics, Edexcel for Maths.
- Wrong options are real mistakes, about as long as the right one.

Every kind of question and every field is in the Brain note [[Card format: cards you play]].

## What Areté refuses

A fix is not used when the model answer does not get full marks, a wrong answer gets any, copying the question earns a mark, a test gets a different mark, a field or kind does not exist, the JSON is broken, or there is HTML that loads or runs something. Images, links, scripts and styles are not allowed. Simple tags such as `<b>` and `<br>` are fine.

## For whoever works on the app

- `card-fixes.js` writes the list, takes the fixes and shows both in Manage cards. `PLAY.tryFix` in `play/card.js` checks a fix with `play/test-card.js`, the same checks `tools/play/check.js` runs.
- `state.cardNotes` holds the comments, `state.cardFixes` the fixes that are in use, each with the version before it in `was`, `state.cardFixBad` why one failed, and `state.cardFixIn` those still to be read.
- A fix lies over the card in `play/cards-*.js` and remembers which wording it was made from (`base`). When that card is changed in the repo, the repo's version is used again. To change a Comp Sci card without undoing a fix Leith already has, put the hash of the old wording in the card's `was: ['…']`: a fix made from any wording listed there stays in use. The hash is `sum` in `play/card.js` of `JSON.stringify` of the card without `was`. `tools/checks/learn-stage.cjs` checks it. When you put fixes into the repo, copy the fixed card across.
- `node tools/checks/card-fixes.cjs` plays the whole loop, from comment to connector to fixed card.
