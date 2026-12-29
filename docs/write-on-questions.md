# Writing on the question

Leith, 28 Dec 2026: "make me able to write on any questions".

- **What it does.** The pen writes on the question itself, as on a real paper: underline a word, label a diagram, cross out an answer. Pen, Rubber,
  Undo and Finger work the same as in the writing space. A mouse writes too. A tap with the pen still presses a button.
- **Where.** Papers and mocks, Qualifying, topic rounds and drills, the Race sim, lessons, cards and the maths stretch set. Whiteboard lessons and
  Space already had it. On a card, Rubber, Undo line and Clear writing appear once there is writing, and it goes with the card.
- **Somewhere to work.** Multiple choice in a topic round now has lines under it, and so does every stretch question. Multiple choice in a paper has
  none, because the exam boards print none.
- **It stays on its word.** The same question is set wider or narrower in each view, so a line is kept beside the word or picture it was written on
  (`v4/over.js` says how). It is there again when you mark, in Copy page and in Space, where the question goes over as a picture.
- **Where it is kept.** With the page's other writing, under `over` in the same book (`v4/pen.js`), on this device.
- **Memory.** A question with nothing written on it takes no canvas, so a long paper costs no more than before.
- **Check.** `node tools/checks/write-on.cjs`
