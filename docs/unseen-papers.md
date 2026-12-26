# Unseen papers

Whole mock papers kept for one sitting each. Page: `#/unseen`, linked from each Mocks book and from search.

**No spoilers.** The files in `goodbye/` hold questions and answers. Nobody shows or describes them to Leith, in chat, the Brain, a commit or a pull request, and the page never says what a paper is about.

- `goodbye/<id>.json`: one paper. Questions use the bank's format (docs/data-format.md) with fixed ids `goodbye-<id>-qNN`. `sections` with `choose: 1` means one question of the section is answered.
- `unseen.js`: the list of papers (name, length, cover), and opening one. The file is fetched when the paper starts and after a reload. The questions are never added to `A.state.questions`; `A.paperQById` finds them.
- `v4/unseen.js`: the page.
- Sitting, timing, marking, ratings and grades are papers.js and v4/race.js, as for a mock. The paper has shape `unseen:<id>` and a `title`, which is shown wherever a paper's topics would be.
- Results count towards ratings, like Mocks. A paper that has been handed in shows its result and cannot be started again. A DNF counts for nothing and the paper can be started again.
- Look: Edexcel sheet for Maths, AQA for Economics, Eduqas for Computer Science (docs/exam-sheet.md).
- Economics: pick the context and the essay you are answering. Only those are marked, and the numbers stay as printed. In Paper 3 the stem starts `Investigation: title`, which gives the 50 mark question its own heading.
- An answer marked by level (one row worth 2, 4, 9, 15 or 25) takes a typed mark, in every paper. A row like this is a plain number code in the scheme.

To add a paper: put the file in `goodbye/`, add it to `LIST` in unseen.js and to `FILES` in sw.js, raise the sw version, then sit it, mark it and print it.


When they come up: Today offers one on days off by itself, in the run-up to the exam it is for (`U.next` and `U.today` in `unseen.js`, rules in `docs/revise.md`). They can still be started from their own page at any time.
