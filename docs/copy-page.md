# Copy page

Leith, 28 Dec 2026: "give me a copy page button on every writing page in arete. remove send to claude and give copy in cards aswell".

- **What it does.** Puts one picture on the clipboard: the question on white, with your writing under it. Space had it first (`space/app.js`).
- **Where.** With the pens on Qualifying, topic rounds, papers, lessons and the Race sim, on Rough paper in the Race sim, on Rough notes beside a
  card, and with the mark scheme once a question is being marked. A paper copies the question you are looking at. A whiteboard copies as it stands.
- **Cards** have "Copy card", which copies words, not a picture (`docs/play-cards.md`). Written Economics in the Race sim has "Copy the question" too.
- **Writing on the question** is in the picture too (`docs/write-on-questions.md`). The question is then set as it is on the screen.
- **Long answers** go in columns side by side, cut between lines of writing, because a tall strip is shrunk until it can't be read.
- **If the browser blocks it,** the picture opens large, to press and hold or save.
- **Files.** `space/draw.js` draws set text on a canvas, `v4/copy.js` makes the picture and copies it, `v4/copy-page.js` picks the question in the app.
- **Check.** `node tools/checks/copy-page.cjs`
