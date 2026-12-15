# Economics mock bank (AQA 7136, February 2027 mock)

- `mock-feb27.md`: readable copy of every option, with mark schemes. Start here to review.
- `mock-feb27.json`: the exact items sent to Areté's bank through the connector (Areté exam format, one item per 40-mark option, stable `id`).
- `build.py`: rebuilds both from the modules below. Run `python3 econ-bank/build.py`.
- `lib.py`: level grids (one exact mark per level-marked part), line-number lookup for extract quotes, checks.
- `micro_contexts.py`, `macro_contexts.py`: Section A contexts (2 + 4 + 9 + 25). Every calculation is asserted.
- `micro_essays.py`, `macro_essays.py`: Section B essay pairs (15 + 25).
- The first micro context and first macro essay are the reviewed pilot (revision 2) in `docs/econ-mock-sample.json`.

Rules: `docs/econ-replication.md` and the Brain note "Economics pilot review · 265fedc · corrections before scaling".
Each option twins a named AQA question in `source`; extract data is illustrative unless its source line says it is real.
The app matches incoming questions on the full `q` text: changing an option's `q` and resending creates a second copy.
