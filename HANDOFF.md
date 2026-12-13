# Areté handoff

## Starting point

The collaboration setup was prepared against main at `36e813e`. It adds project guidance only. The app, generated question packs and cloud data are unchanged.

The neural graph runs as a separate sample prototype. Its source is in the owner's Areté handoff archive under `brain-reference/`. The archive is separate from this repository. The reference uses generated links and a small demo host. Do not load that host into the real app.

## Next work

| Task | Suggested owner | Review | Starting files |
| --- | --- | --- | --- |
| Integrate the optional neural map | Codex | Claude Code | brain.js, index.html, styles.css, sw.js |
| Pilot substitution questions | Claude Code | Codex | docs/exam-style.md, docs/mark-schemes.md, bank.js |

Neither task has been merged by this setup. Check current branches before starting. Keep branch-specific updates in the relevant pull request to avoid competing edits to this file.

## Handoff template

- Task and owner
- Branch, base commit and reviewed commit
- Changed files and behaviour
- Tests run, results and untested cases
- Data impact and rollback plan
- Open questions and next owner
