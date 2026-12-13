# Working on Areté

Areté is a personal A-level revision app (Maths, Computer Science, Economics). Study and recall come first. The racing theme supports the revision workflow. It is plain HTML and JS with no build step or tests.

Read [DECISIONS.md](DECISIONS.md) for agreed constraints. Check the current branch and compare these notes with the code before making changes.

## Working together

- One agent per task, on its own branch or worktree. Never push to another agent's branch.
- Check open pull requests before touching shared files (`index.html`, `styles.css`, `sw.js`, `app.js`). If another open PR touches the same file, say so in your PR and keep your change small.
- Bump `VERSION` in `sw.js` on every change that touches a file. If several PRs are open, the last one to merge sets the final number: rebase onto `main` and bump past the current value. Never merge a PR whose version is not above `main`.
- A PR description records the task, files touched, checks run, untested cases, data impact and rollback, and open risks. That is the handoff.
- The agent that authored a PR merges it once checks are done and its work is verified. Do not ask Leith for merge approval. The other agent's review is a second pair of eyes and does not block unless it finds a real problem.
- New format details (data shapes, question or note formats, scheme rules) go in `docs/`, not only in chat.
- Keep credentials, live data, backups and token-bearing connector URLs out of the repository and prompts. Test on a disposable profile with sample data.

## Writing maths

- In chat and teaching explanations, write maths in LaTeX (`$...$` and `$$...$$`), never plain symbols like x^2 or sqrt.
- Question text, parts, options and mark schemes stored in the bank or imported as JSON are plain text, never LaTeX or HTML. Follow docs/question-format.md. `A.mathHtml` renders them.

## App changes

- Check docs/data-format.md and the current storage and sync code before changing persistence. Preserve IDs, links, saved progress, existing data and offline use.
- For visible changes, check phone and desktop sizes. Review service worker asset caching when adding files.
- The Brain prototype uses generated sample data. Keep it separate from personal notes. Preserve the editor and note links when adding graph views.

## Questions

- See docs/question-format.md, question-styles.md, exam-style.md and mark-schemes.md. Check subject and topic IDs against the current app.
- Built-in Maths packs come from tools/bankgen. Run `python3 tools/bankgen/gen.py` in a full checkout with the previous packs present, then inspect the diff and check unchanged questions keep their IDs.
- Imported questions go through the connector (`supabase/functions/arete-mcp`) into `ascent_inbox`. Changes to connector text need a redeploy. Test JSON on a disposable save with `A.parseQuestions` and compare added, skipped and error counts with the submitted count. Check duplicates, mark totals, style, answer keys and explanations. When reviewing, solve independently before checking the supplied answers.
- Review drafts outside the live inbox. Name one owner to import each approved batch to avoid double submission.
