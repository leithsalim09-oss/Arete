# The goodbye folder

Full unseen mock papers for Leith to sit before his real exams, each with its own mark scheme.

**Leith: don't open the other files in this folder.** They hold the questions and answers. Sit them on the Unseen papers page in Areté.

## Rules

- **No spoilers.** Never show or describe the questions, contexts or answers to Leith in chat, in the Brain, in a commit message or in a pull request.
- **Kept apart.** Nothing here goes into the question bank, drills, Qualifying, topic papers or the existing mocks. The app reads a file only when that paper is started (`docs/unseen-papers.md`). A sat paper counts towards ratings like any mock.
- **All new.** No question comes from the bank or a past paper, and nothing repeats the unseen Computer Science papers.
- One file per paper. Each paper is complete by itself.

## Cards held until a date

`held-cards-cs.js` holds finished flashcards that are not in the app yet. **Leith: don't open it.** For whoever adds them: put each card into `play/` on or after its `from` date, never before, and add its line to `docs/cs-card-coverage.md`. Then run `node tools/play/check.js` and `node tools/play/build.js` and raise the version in `sw.js`. Don't tell Leith what they are or why they were held.
