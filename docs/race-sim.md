# The Race sim simulator

`#/papers/sim`, opened from the top of the Race sim page. You qualify for a place on the grid, sit the paper beside a live race, mark it and see where you finish.

- **It is a normal paper.** `sim/index.html` runs in a frame (`v4/sim.js`) and uses the app's own `A`. `sim/app.js` picks the questions with `A.paperPlan`, starts the paper with `A.startPaper` as the lights go out, and hands it in with `A.acts.pSubmit`. Ratings, grades, history and the copy in Space follow as for any paper. `p.sim` holds what only the simulator needs: the grid, the time on each question, flags and extra pages.
- **Carrying on.** Answers, writing and marks are kept as you go, so a reload or Leave comes back to the same page (`V.paperHash`). The clock keeps running. DNF on the Race sim page throws it away.
- **Qualifying** sets the grid only: three questions, not rated, not used again for a fortnight. The questions and grid of a race are kept for a day (`arete.simRaces`).
- **The race.** One mark is one lap. The other 21 cars, their times and marks are made up in `sim/drivers.js` from the ratings in `roster.js`. Race points are for show and never join the championship.
- **Pages.** Covers and pages are `exam-covers.js` and `exam-pages.js`: the real ones once you are signed in (`docs/private-files.md`), Areté's own until then.
- **Essays.** `sim/essay.js` can have Claude mark an essay, but only on a page inside Claude. In the app you mark it against the scheme.
- **3D.** `sim/drive.js` draws the live drive. Without WebGL the still pictures stay and everything else works. How the pictures were made: `tools/race-sim-art/README.md`.
- **Check.** `node tools/checks/race-sim.cjs 1440x900 maths` (or `cs`, `econ`). `DRIVE=1` leaves the 3D on.
