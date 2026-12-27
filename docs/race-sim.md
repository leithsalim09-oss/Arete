# The Race sim simulator

`#/papers`: Race sim opens it straight away. You qualify for a place on the grid, sit the paper beside a live race, mark it and see where you finish. The papers without the race, DNF and past results are on `#/papers/list` ("Papers and results").

- **It is a normal paper.** `sim/index.html` runs in a frame (`v4/sim.js`) and uses the app's own `A`. `sim/app.js` picks the questions with `A.paperPlan`, starts the paper with `A.startPaper` as the race starts, and hands it in with `A.acts.pSubmit`. Ratings, grades, history and the copy in Space follow as for any paper. `p.sim` holds what only the simulator needs: the grid, the time on each question, flags and extra pages.
- **Layout.** Full page (the usual one), Split view or With the race, for the quali and the paper; the choice is kept (`racesim-view`). Full page is `v4/big.js`: zoom with two fingers, move with one, flick sideways to turn over. While a quali lap is being marked it shows the mark scheme beside the page. The side bar (`v4/side.js`) has what that exam allows, and ChatGPT.
- **Carrying on.** Answers, writing and marks are kept as you go, so a reload or Leave comes back to the same page (`V.paperHash`). The clock keeps running. DNF on Papers and results throws it away.
- **Qualifying is today's quali.** One done here uses the topic today's plan has for that subject, is rated and counts for the day like one on the Qualify page (`A.qualiKeep` in `ranked.js`). One done on the Qualify page sets the grid here. The grid is today's latest quali in the race's subject, or else today's latest in any subject (`A.qualiToday`). The questions of a race are kept for a day (`arete.simRaces2`).
- **The race is already running** when the paper opens: no grid and no lights.
- **The race.** One mark is one lap. The other 21 cars, their times and marks are made up in `sim/drivers.js` from the ratings in `roster.js`. Race points are for show and never join the championship.
- **Pages.** Covers and pages are `exam-covers.js` and `exam-pages.js`: the real ones once you are signed in (`docs/private-files.md`), Areté's own until then.
- **Essays.** `sim/essay.js` can have Claude mark an essay, but only on a page inside Claude. In the app you mark it against the scheme.
- **3D.** `sim/drive.js` draws the live drive. Without WebGL the still pictures stay and everything else works. It fades in once its pictures and shaders are ready, draws at 1500 pixels wide at the most, turns its sharpness down when the device can't keep up (kept in `racesim-sharp`), and rests while you write. How the pictures were made: `tools/race-sim-art/README.md`.
- **Check.** `node tools/checks/race-sim.cjs 1440x900 maths` (or `cs`, `econ`). `DRIVE=1` leaves the 3D on.
