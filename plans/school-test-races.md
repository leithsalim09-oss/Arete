# School tests as championship races (plan)

Status: plan only, nothing built yet. Written 8 December 2026 from Leith's idea:
"the races are my school tests. Once it's done my mark is added as well as the other drivers... the system could book me other tests coming up to actual ones, sort of like sprints."

## The idea in one paragraph

Today the championship is mostly study hours: each weekly round ranks the hours you log in Sessions and gives 25, 18, 15 and so on. That makes the championship about time on the clock, and a forgotten session can win a round on its own. The new shape: **your real school tests are the Grand Prix races.** When a test is done you enter your mark, the 20 rivals get marks too, and the finishing order is decided by marks. Before each real test, the app **books sprint races**: timed mock papers from Papers on the same topics, which the rivals also "sit". Sessions still score, but as practice, a small slice of the points. Seasons are 4 weeks, and promotion and relegation between divisions give the season stakes.

## 1. A school-test race, end to end

1. **Add the test.** On the countdown page (or Settings, or by telling Claude through the connector) you enter: subject, name, date and start time, total marks, time allowed, the topics it covers, and the grade boundaries if your school gives them. The December assessment would be: Maths, 10 December, 40 marks, 50 minutes, topics as already set by PR 31, boundaries A* to U.
2. **The app books sprints** before it (section 4) and puts everything in a **race calendar** on Home and on the Drivers page: "Sprint, Sat 5 Dec. Sprint, Tue 8 Dec. Grand Prix, Thu 10 Dec."
3. **Race week.** Home shows "Race week: December assessment, Thursday" with the readiness ring from PR 31 and a predicted mark and grade for you ("Predicted 29/40, B. Predicted finish P8").
4. **Lights out.** At the test's start time the rivals' marks are generated and sealed (section 2). They are fixed before you enter anything, so the result is never bent around your mark.
5. **Awaiting results.** Marks often come back days later, so after the test the race shows as "Awaiting your mark", like a result under review by the stewards. Home keeps a small "Enter your mark" button. If nothing is entered after 14 days it asks once more, then the race is scored as a DNS (no points) until you enter it. A late mark still counts: the standings are recalculated.
6. **Enter your mark.** One number out of the total. Optional extras: marks per question or per topic, and the grade the school gave you.
7. **The result.** A full screen classification, revealed bottom up like a timing tower: every driver's mark, percent and grade, your row lit up, the points each finisher scores, and the championship move ("P6 to P3"). Then: your predicted mark against your real one, and which topics cost you marks if you entered them.
8. **Afterwards.** The test becomes a page under the round (like a Ranked weekend result), and the race stays in the season history.

Ties: two drivers on the same mark are split by a photo finish, which is a seeded coin flip shown as such, so nobody pretends to know who was "faster".

## 2. How rival marks are made, and kept believable

The rivals already have a rating per subject (roster.js `driverRating`: talent times focus), consistency, and moods (Rick). Those carry over. For a school test the app does not have the questions, so it uses the grade ladder instead of question ratings:

1. **Form on the day.** Each driver's subject rating, plus their usual weekend noise (bigger for low consistency, as in `rollWeekend`), plus a small fixed strength or weakness per topic (seeded, so Ramanujan is always oddly good at series and the same driver is always shaky on the same topic), plus the division offset (section 7). Rick rolls his mood as he does now.
2. **Rating to grade to mark.** That rating is read on the same ladder as topic grades (E 1100, D 1250, C 1400, B 1550, A 1700, A* 1900). A driver sitting 40% of the way from the B floor to the A floor scores 40% of the way from the B boundary to the A boundary of **this test**. That is the key idea: if the test was hard and the A boundary is 26/40, everyone's marks are lower, exactly like a real hard paper.
3. **Exam noise.** A spread of a few marks on top (wider for inconsistent drivers), rounded to whole marks, kept between 2 and the total. Full marks only happens rarely, for the very top drivers.
4. **Sealed.** Marks are generated from the test's id at its start time and stored. They never change afterwards.
5. **You, last month.** Your ghost teammate sits it too: its mark is the prediction the app would have made for you 28 days before the test. Beating it means you really improved.

Checks to keep it believable, run when building: across many simulated tests the field's median should sit at the division's level (section 7), the spread from first to last should look like a real class (about 15 to 25 percentage points in the middle of the pack), no driver should win more than about a third of races, and visiting drivers (Adam Smith in Maths) should rarely beat specialists.

**If boundaries are unknown**, the app uses defaults (A* 80%, A 70%, B 60%, C 50%, D 40%, E 30%) and says so on the result. You can add the real boundaries later and the result is recalculated.

**Sprints are easier:** a sprint is a real paper from the bank, so rivals are marked question by question with the existing `carLap` maths (their rating against each question's rating), exactly as in Ranked weekends.

## 3. Points per finishing position

| Event | Points | Why |
| --- | --- | --- |
| Grand Prix (real school test) | 50, 36, 30, 24, 20, 16, 12, 8, 4, 2 for P1 to P10 | F1 points doubled, so a real test is the biggest day of the season |
| Sprint (booked mock paper) | 8, 7, 6, 5, 4, 3, 2, 1 for P1 to P8 | The real F1 sprint scale. Three sprints together are worth about half a Grand Prix |
| Qualifying (best Ranked weekend of the round) | 5, 4, 3, 2, 1 for P1 to P5 | Halved from today's 10 to 1, so daily practice counts without beating a race |
| Practice (study hours of the round) | 5, 4, 3, 2, 1 for P1 to P5, at least 2 hours to score | Sessions still count, but they cannot win a season |
| Beat your prediction | +3 | Rewards real improvement, not just being good already |

The whole grid (22 cars) scores the same way in every event, so the table stays fair.

**What a 4-week season looks like with one school test**, for a driver who wins everything: Grand Prix 50, three sprints 24, four Qualifying rounds 20, four Practice rounds 20. Races (Grand Prix plus sprints) are about 65% of the points, so "mainly races" holds, and sessions are about 17%.

**Points up front** (already decided): the season total, your position and the gap to the car ahead sit at the top of Home, and every race ends with a full screen "+36 pts" moment before the detail.

## 4. Booking sprints before a real test

When a test is added, the app books sprints counting back from the test date:

| Time to the test | Sprints booked |
| --- | --- |
| 3 weeks or more | 3: about 14 days, 7 days and 3 days before |
| 1 to 3 weeks | 2: halfway there, and 3 days before |
| Under a week | 1: two days before, or tomorrow |

- **What a sprint is:** a Papers paper on the test's topics, at the test's grade target (A unless you set another), **half the test's length** (20 marks in 25 minutes for the December test). The last sprint before the test is a **dress rehearsal** at full length (40 marks, 50 minutes), so you have sat the real format once.
- **Topic mix:** every topic of the test appears, weighted towards the least ready ones (PR 31 readiness), so the sprints double as the "fix these" work.
- **Rules:** one sitting, timed, mark scheme only at the end, same as Papers today. A sprint also counts as a normal paper, so it can move your topic grades.
- **Each sprint has a day.** You can sit it on its day or the day after. After that it is a DNS: no points for you, and the rivals still score. You can move a sprint once, as long as it stays before the test.
- **Extra sprints:** a "Book a sprint" button adds one more before a test, up to one a day.
- **The bank:** sprints need enough questions on the test's topics at the right grades. PR 28 to 30 filled the December topics, so this is fine for Maths. Economics and Computer Science tests would need the bank filled first.

## 5. Sessions as a smaller part of the points

Sessions become **Practice**, the F1 name for the running before qualifying. The weekly hours table on the Drivers page stays (it is fun to watch the rivals log hours through the day), but it now scores only 5 to 1 for the top five, and only with at least 2 hours in the round. Rival hours are simulated as now.

## 6. Forgotten 30-hour sessions

This is a bug today and should be fixed first, on its own, before any race work:

- A session ends on its own at its planned length plus 30 minutes.
- If the app is closed or in the background for more than 20 minutes during a session, the session pauses there. On your return it asks: "Were you studying until 14:20?" with the choice to keep that time, keep the full time, or discard.
- A hard cap of 4 hours per session, and no more than 10 hours a day count towards Practice.
- **Old sessions:** a one-time cleanup trims any saved session over 4 hours down to its planned length and marks it as trimmed, so it can be undone. Season 1's hours table is recalculated from the trimmed times.

## 7. Seasons, divisions, promotion and relegation

- **4-week seasons** of weekly rounds (Monday to Sunday), as agreed in the papers plan. Season 1 started on 30 November with weekly rounds and no end; it closes at the end of its 4th round (Sunday 27 December), and Season 2 starts on Monday 28 December with the new points.
- **A Grand Prix falls in the round its test date is in.** A season with two school tests has two Grand Prix. A test whose mark arrives after the season ends still scores in the season it was sat; the final table is recalculated.
- **A season with no school test:** the app books a **season finale**, a full length timed mock paper on the last Saturday, scored as a Grand Prix at normal F1 points (25 to 1, not doubled). This keeps every season decided by a race. (Open question 3.)
- **Three divisions: F3, F2, F1.** Top 3 at the end of a season move up, bottom 3 move down. Each division has its own field strength, so the races stay close:

| Division | Field's median level | Who you meet |
| --- | --- | --- |
| F3 | about a C | A new grid (open question 5) |
| F2 | about a B | A new grid |
| F1 | about an A | Today's grid: Gauss, Euler, Newton, Rick and the rest |

- **Your starting division** comes from your current subject ratings at the start of Season 2: the division whose median is closest to your level, so the first season is winnable but not easy.
- **The constructors' table** (teams) carries on within a division.

## 8. Data needed

All of this stays in the browser state and syncs through the existing `ascent_data` row, like the rest of Arete.

| Where | New fields |
| --- | --- |
| A test (`state.exams`, `test: true`) | `time` (start), `marks` (total), `minutes`, `boundaries` ({ 'A*': 32, A: 28, ... } or empty for defaults), `result` ({ mark, enteredAt, grade, perTopic, perQuestion }), `field` (the sealed rival marks), `sprints` (list of sprint ids) |
| A sprint (`state.sprints`, new) | id, testId, date, deadline, marks, minutes, topicIds, `paperId` once sat, status (booked, done, DNS, moved) |
| Seasons (`state.seasons`, new) | number, start date, division, final position, points, promoted or relegated |
| Points ledger (`state.points`, new) | one line per points award for you: ts, season, round, kind (gp, sprint, quali, practice, beat), points, link to the race. Rival points stay computed from seeds, as now |
| Sessions (`state.studies`) | `end` reason (manual, planned, idle, cap) and `trimmed` (the original length, for undo) |
| Divisions (roster.js) | a roster and field offset per division |
| Connector (arete-mcp) | `arete_overview` lists upcoming races and sprints; a new tool `add_test_result` so you can tell Claude "I got 32 out of 40" |

## 9. Suggested build order

Each step is its own PR, small enough to check in the app before the next one:

1. Auto-end sessions and trim the old ones (bug fix).
2. Test details (marks, time, boundaries), the race calendar, entering a mark, sealed rival marks and the Grand Prix result screen.
3. Booked sprints from Papers, with DNS and moving.
4. New points table, points up front on Home, 4-week seasons starting Season 2.
5. Divisions with promotion and relegation, and the new F3 and F2 grids.

**The December assessment (10 December):** it comes before any of this is built. Keep your mark, and if you can the marks per question and the grade boundaries. Once step 2 ships, entering it makes it the first Grand Prix, with the rivals' marks generated as if they were sealed on the day.

## Open questions for Leith

1. Does your school give you the grade boundaries for each test, and your mark per question, or only a total and a grade?
2. Roughly how many school tests do you get a term, in which subjects? Can you list the next ones with dates?
3. In a season with no school test, should the app book a mock "season finale" race, or should that season be decided by sprints, Qualifying and Practice only?
4. Should normal Papers (not booked sprints) still score championship points, or only count for topic grades?
5. Who should drive in F3 and F2? A new grid of characters you pick, or the current drivers in lower divisions with weaker form?
6. Should a real test mark move your topic grades and ratings, or stay separate as a race result?
7. Are three sprints before a test, the last one full length, the right amount, or too many with schoolwork?
