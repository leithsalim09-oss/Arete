# Economics mock bank (AQA 7136, February 2027 mock)

- `mock-feb27.md`: readable copy of every option, with mark schemes. Start here to review.
- `mock-feb27.json`: the exact items sent to Areté's bank through the connector (Areté exam format, one item per 40-mark option, stable `id`).
- `build.py`: rebuilds both, and the app's built-in copy `packs-econ-mock.js` (pack `econ-mock`), from the modules below. Run `python3 econ-bank/build.py`.
- `lib.py`: level grids (one exact mark per level-marked part), line-number lookup for extract quotes, checks.
- `micro_contexts.py`, `macro_contexts.py`: Section A contexts (2 + 4 + 9 + 25). Every calculation is asserted.
- `micro_essays.py`, `macro_essays.py`: Section B essay pairs (15 + 25).
- The first micro context and first macro essay are the reviewed pilot (revision 2) in `docs/econ-mock-sample.json`.

Rules: `docs/econ-replication.md` and the Brain note "Economics pilot review · 265fedc · corrections before scaling".
Each option twins a named AQA question in `source`; extract data is illustrative unless its source line says it is real.
The app matches incoming questions on the full `q` text: changing an option's `q` and resending creates a second copy.

Since 23 Dec 2026 the bank is built into the app (`packs-econ-mock.js`), because only the first three Section A contexts
arrived through the connector on 15 Dec. A saved copy with the same `q` text keeps its place and attempts (store.js
`mergePacks` skips the pack copy), so nothing is doubled. The Economics mock (`pairs` in mocks.js) sits one context and one
essay pair, one micro and one macro, the ones not sat for longest first (test.js `pairPlan`). Do not resend these through the
connector.
