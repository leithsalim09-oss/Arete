# Working on Areté

Areté is a personal A-level revision app. Study and recall come first. The racing theme supports the revision workflow.

## Work together

Start with [HANDOFF.md](HANDOFF.md) for current work, [ROADMAP.md](ROADMAP.md) for priorities and [DECISIONS.md](DECISIONS.md) for agreed constraints. Confirm the current branch and compare these notes with the code before making changes.


- Read the current task and inspect the latest code. Coordinate ownership of shared files before parallel edits.
- For a handoff, record the branch and commit, change summary, files touched, checks run, unresolved risks and next owner in the pull request.
- Keep credentials, live data, backups and token-bearing connector URLs out of the repository and prompts. Use a disposable profile and sample data for testing.

## App changes

- Check docs/data-format.md and the current storage and sync code before changing persistence. Preserve IDs, links, saved progress, existing data and offline use.
- For visible changes, check phone and desktop sizes. Review service worker asset caching when adding files.
- The Brain prototype uses generated sample data. Keep it separate from personal notes. Preserve the editor and note links when adding graph views.

## Questions

- Check bank.js, docs/question-format.md, docs/question-styles.md, docs/exam-style.md and docs/mark-schemes.md as appropriate. Check subject and topic IDs against the current app.
- Work on built-in Maths packs in tools/bankgen. Regenerate with python3 tools/bankgen/gen.py in a full checkout with the previous packs present. Inspect the generated diff and verify that unchanged questions keep IDs.
- For imported questions, test the JSON on a disposable save using A.parseQuestions. Check error, added and skipped. Compare the accepted count with the submitted count. Check exact and near duplicates, marking totals, style, answer keys and explanations. For a review, solve independently before checking the supplied answers.
- Review drafts outside the live inbox. Record who imports the approved batch to prevent double submission.
