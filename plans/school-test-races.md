# School tests as championship races (plan)

Status: partly built. Sprints (PR 44) and Grand Prix results (races.js, 15 Dec 2026: mark entry on #/race, rivals from their own ratings, 50 to 2 points) are in; booked Qualifying, topic-grade moves from test marks and the predicted-mark ghost are not. Written 8 December 2026, updated the same day with Leith's first answers (see "Decided" below). From Leith's idea:
"the races are my school tests. Once it's done my mark is added as well as the other drivers... the system could book me other tests coming up to actual ones, sort of like sprints."

## The idea in one paragraph

Today the championship is mostly study hours: each weekly round ranks the hours you log in Sessions and gives 25, 18, 15 and so on. That makes the championship about time on the clock, and a forgotten session can win a round on its own. The new shape: **your real school tests are the Grand Prix races.** When a test is done you enter your mark, the 20 rivals get marks too, and the finishing order is decided by marks. Before each real test, the app **books sprint races**: timed mock papers from Papers on the same topics, which the rivals also "sit". Sessions still score, but as practice, a small slice of the points. There is one long season, from now until the day before the first A level exam.

## Decided (Leith, 8 December 2026)

- **Grade boundaries:** the school gives them, but Leith can't always check them. Boundaries are optional, with a fallback (section 2).
- **One season to the exams:** the season runs from 30 November 2026 to Sunday 9 May 2027, the day before the first exam on 10 May. No 4-week seasons.
- **No F3 or F2:** no divisions, no promotion or relegation. One grid all season (section 7 says what keeps it tense instead).
- **Real test marks move topic grades:** the mark you enter counts as evidence for the test's topics (section 1, step 8). Read from "real test mark should", which was cut off. Real tests also stay the biggest points in the championship.
- **3 sprints per test** (section 4).
- **Normal papers score no championship points.** A paper you sit for practice (a "race sim"), rather than a booked sprint, still counts fully for topic grades and topic and subject ratings, but adds nothing to the table. Only booked sprints and real tests score from papers.
- **Qualifying keeps scoring points, and the app schedules it.** Picking what to revise is the hard part, so the app books a Qualifying session most days and chooses the topic for you (section 4b).
- **Qualifying and Papers live inside each subject's tab** (the pit wall dial design), as practice for the next sprint or test, not as top-level tabs (section 6b).

## 1. A school-test race, end to end

1. **Add the test.** On the countdown page (or Settings, or by telling Claude through the connector) you enter: subject, name, date and start time, total marks, time allowed, the topics it covers, and the grade boundaries if your school gives them. The December assessment would be: Maths, 10 December, 40 marks, 50 minutes, topics as already set by PR 31, boundaries A* to U.
2. **The app books sprints** before it (section 4) and puts everything in a **race calendar** on Home and on the Drivers page: "Sprint, Sat 5 Dec. Sprint, Tue 8 Dec. Grand Prix, Thu 10 Dec."
3. **Race week.** Home shows "Race week: December assessment, Thursday" with the readiness ring from PR 31 and a predicted mark and grade for you ("Predicted 29/40, B. Predicted finish P8").
4. **Lights out.** At the test's start time the rivals' marks are generated and sealed (section 2). They are fixed before you enter anything, so the result is never bent around your mark.
5. **Awaiting results.** Marks often come back days later, so after the test the race shows as "Awaiting your mark", like a result under review by the stewards. Home keeps a small "Enter your mark" button. If nothing is entered after 14 days it asks once more, then the race is scored as a DNS (no points) until you enter it. A late mark still counts: the standings are recalculated.
6. **Enter your mark.** One number out of the total. Optional extras: marks per question or per topic, and the grade the school gave you.
7. **The result.** A full screen classification, revealed bottom up like a timing tower: every driver's mark, percent and grade, your row lit up, the points each finisher scores, and the championship move ("P6 to P3"). Then: your predicted mark against your real one, and which topics cost you marks if you entered them.
8. **Afterwards.** The test becomes a page under the round (like a Ranked weekend result), and the race stays in the season history.
9. **It moves your topic grades.** The real mark is the best evidence the app gets, so it counts like a paper on the test's topics, weighted more than a practice paper. With marks per question or per topic, each topic moves on its own result. With only a total, every topic of the test moves a little, by the same share. A grade can go up from a real test the same way it does from a paper (pass at the next grade's level), and down only by the usual two-fails rule, so one bad day doesn't wipe a grade.

Ties: two drivers on the same mark are split by a photo finish, which is a seeded coin flip shown as such, so nobody pretends to know who was "faster".

## 2. How rival marks are made, and kept believable

The rivals already have a rating per subject (roster.js `driverRating`: talent times focus), consistency, and moods (Rick). Those carry over. For a school test the app does not have the questions, so it uses the grade ladder instead of question ratings:

1. **Form on the day.** Each driver's subject rating, plus their usual weekend noise (bigger for low consistency, as in `rollWeekend`), plus a small fixed strength or weakness per topic (seeded, so Ramanujan is always oddly good at series and the same driver is always shaky on the same topic), plus the field's improvement and the driver's form curve for that month (section 7). Rick rolls his mood as he does now.
2. **Rating to grade to mark.** That rating is read on the same ladder as topic grades (E 1100, D 1250, C 1400, B 1550, A 1700, A* 1900). A driver sitting 40% of the way from the B floor to the A floor scores 40% of the way from the B boundary to the A boundary of **this test**. That is the key idea: if the test was hard and the A boundary is 26/40, everyone's marks are lower, exactly like a real hard paper.
3. **Exam noise.** A spread of a few marks on top (wider for inconsistent drivers), rounded to whole marks, kept between 2 and the total. Full marks only happens rarely, for the very top drivers.
4. **Sealed.** Marks are generated from the test's id at its start time and stored. They never change afterwards.
5. **You, last month.** Your ghost teammate sits it too: its mark is the prediction the app would have made for you 28 days before the test. Beating it means you really improved.

Checks to keep it believable, run when building: across many simulated tests the field's median in Maths should sit around a B in December and rise towards an A by May (section 7), the spread from first to last should look like a real class (about 15 to 25 percentage points in the middle of the pack), no driver should win more than about a third of races, and visiting drivers (Adam Smith in Maths) should rarely beat specialists.

**Boundaries are optional.** When adding a test the boundaries box can stay empty, and the app falls back in this order:

1. **Your grade, if you know it.** If you enter the grade the school gave you but not the boundaries, the default boundaries are shifted just enough that your mark lands in that grade. That keeps the rivals' grades consistent with yours.
2. **Past tests.** If earlier school tests in the same subject had boundaries, the app uses their average percentages.
3. **Defaults:** A* 80%, A 70%, B 60%, C 50%, D 40%, E 30%.

The result says which one it used ("Boundaries estimated"). You can add the real boundaries any time later, and the race and its points are recalculated.

**Sprints are easier:** a sprint is a real paper from the bank, so rivals are marked question by question with the existing `carLap` maths (their rating against each question's rating), exactly as in Ranked weekends.

## 3. Points per finishing position

| Event | Points | Why |
| --- | --- | --- |
| Grand Prix (real school test) | 50, 36, 30, 24, 20, 16, 12, 8, 4, 2 for P1 to P10 | F1 points doubled, so a real test is the biggest day of the season |
| Sprint (booked mock paper) | 8, 7, 6, 5, 4, 3, 2, 1 for P1 to P8 | The real F1 sprint scale. Three sprints together are worth about half a Grand Prix |
| Qualifying (best booked Ranked weekend of the round) | 5, 4, 3, 2, 1 for P1 to P5 | Halved from today's 10 to 1, so daily practice counts without beating a race |
| Booked Qualifying sat | +1 each, at most 3 a round | Rewards turning up to the sessions the app booked |
| Practice (study hours of the round) | 5, 4, 3, 2, 1 for P1 to P5, at least 2 hours to score | Sessions still count, but they cannot win a season |
| Beat your prediction | +3 | Rewards real improvement, not just being good already |
| Normal papers (race sims) | 0 | Decided: they count for topic and subject ratings and grades only |

The whole grid (22 cars) scores the same way in every event, so the table stays fair.

**What the season looks like**, for a driver who wins everything, assuming about six school tests between now and May (open question 1): six Grand Prix 300, eighteen sprints 144, 23 Qualifying rounds 184 (115 for positions, 69 for turning up), 23 Practice rounds 115. Races (Grand Prix plus sprints) are about 60% of the points, so "mainly races" holds, Qualifying about 25% and sessions about 15%. A real test is always the biggest single day.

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

Three sprints per test is decided. With less than three weeks to go, the table above still books fewer, because there isn't room for three.

## 4b. Booked Qualifying: the app picks the topic

Leith finds it hard to choose what to revise, so the app does it. Qualifying stays a Ranked weekend as now; the change is that the app books them.

- **How often:** one booked Qualifying a day by default (you can set the days in Settings, say weekdays only). On a sprint or test day the sprint or test takes that day's slot instead.
- **Which subject:** the subject with the nearest race gets most slots: in the two weeks before a test, about 2 in 3 of the bookings are for that subject. The rest rotate through the other subjects, so none goes cold.
- **Which topic, in this order:**
  1. A topic of the next sprint or test that is least ready (PR 31 readiness).
  2. A topic about to slip a grade from not being touched (the 28-day decay), so a grade gets defended before it drops.
  3. The weakest topic in the subject (lowest grade, then lowest rating).
  4. A topic not played for longest.
  The same topic is not booked two days in a row unless it is the only one left for a race.
- **Where it shows:** at the top of Home ("Today: Qualifying. Maths, 1.8.4 Substitution and parts. Why: the December test, 42% ready") and in the subject's pit wall, with one tap to start. The reason is always shown, so you know why that topic.
- **Swap once:** if you really don't want that topic today, one swap a day gives you the next topic on the list. Still booked, still scores.
- **Missed:** no penalty beyond the points you didn't get. The topic goes back in the queue for the next day.
- **Unbooked Qualifying:** you can still start a Ranked weekend on any topic. It counts for ratings and grades, but only booked ones score championship points, the same rule as papers against sprints.
- **Booked papers too:** the same picker chooses the topics for each sprint, and the "Fix these" paper on Home.

## 5. Sessions as a smaller part of the points

Sessions become **Practice**, the F1 name for the running before qualifying. The weekly hours table on the Drivers page stays (it is fun to watch the rivals log hours through the day), but it now scores only 5 to 1 for the top five, and only with at least 2 hours in the round. Rival hours are simulated as now.

## 6. Forgotten 30-hour sessions

This is a bug today and should be fixed first, on its own, before any race work:

- A session ends on its own at its planned length plus 30 minutes.
- If the app is closed or in the background for more than 20 minutes during a session, the session pauses there. On your return it asks: "Were you studying until 14:20?" with the choice to keep that time, keep the full time, or discard.
- A hard cap of 4 hours per session, and no more than 10 hours a day count towards Practice.
- **Old sessions:** a one-time cleanup trims any saved session over 4 hours down to its planned length and marks it as trimmed, so it can be undone. Season 1's hours table is recalculated from the trimmed times.

## 6b. Qualifying and Papers move into the subject tabs

Decided: Qualifying and Papers stop being top-level tabs. They live inside each subject, in the pit wall dial design from the subject tab mock-ups: turn the dial to Maths and you see the next race, the countdown and readiness, the weakest 3 topics, and under them the practice tools.

- **The subject's race strip:** the upcoming sprints and Grand Prix for that subject, in date order, with the next one highlighted.
- **Practice for the next race:** Qualifying (Ranked weekends) and Papers open with the next race's topics already picked, labelled "Practice for Sprint 2, Tue 8 Dec". You can still change the topics.
- **Sprints are sat from here too:** a booked sprint shows as a big "Sit Sprint 2" button on its day.
- Old links (`#/quali`, `#/papers`) keep working and open inside the subject, so nothing breaks.

This ties into the subject tabs build in its own thread. That build should leave room for the race strip.

## 7. One season to the exams, and what keeps it tense

The season runs from 30 November 2026 (when Season 1 started) to Sunday 9 May 2027, the day before the first exam. That is 23 weekly rounds. There are no divisions: one grid, the current 20 rivals plus you and your past self. When the new points ship, the whole season so far is recalculated with them (and with trimmed sessions), so the table is fair from round 1.

A 23-week season can go flat: by March the order can feel settled. What keeps it alive:

- **Rivals revise too.** The whole field gets a little stronger every month towards May, like a real class. Standing still means falling back, and the rivals' marks in a spring test are higher than in December.
- **Form arcs.** Each rival has a seeded form curve over the season: some start slow and peak in spring (Newton, Light), some fade (Rick). The power rankings show who is on the rise, so the order changes even when you don't.
- **Your nearest rival.** Home always shows the car just ahead and the gap ("9 pts behind Euler. Sprint on Saturday is worth 8"), and the car just behind.
- **Still in it.** From March the table shows the points still available, and who can still win the title, so a late push stays possible.
- **The final Grand Prix.** The last school test before the exams (likely your mocks) scores 1.5 times Grand Prix points, so the title can be decided at the end.
- **Monthly trophies.** A small "Driver of the month" for whoever scored most that calendar month, so a bad start doesn't kill a whole season.
- **Next season.** After the exams the season closes with a final classification. A new season can start for Year 13 with the same rules.

## 8. Data needed

All of this stays in the browser state and syncs through the existing `ascent_data` row, like the rest of Arete.

| Where | New fields |
| --- | --- |
| A test (`state.exams`, `test: true`) | `time` (start), `marks` (total), `minutes`, `boundaries` ({ 'A*': 32, A: 28, ... } or empty for defaults), `result` ({ mark, enteredAt, grade, perTopic, perQuestion }), `field` (the sealed rival marks), `sprints` (list of sprint ids) |
| Booked Qualifying (`state.bookings`, new) | id, date, subjectId, topicId, reason, swapped, rankedId once sat, status (booked, done, missed) |
| Settings (`state.prefs`) | `qualiDays` (which days get a booked Qualifying) |
| A sprint (`state.sprints`, new) | id, testId, date, deadline, marks, minutes, topicIds, `paperId` once sat, status (booked, done, DNS, moved) |
| Season (`state.season`, new) | start (30 Nov 2026), end (9 May 2027), final position once closed |
| Points ledger (`state.points`, new) | one line per points award for you: ts, season, round, kind (gp, sprint, quali, practice, beat), points, link to the race. Rival points stay computed from seeds, as now |
| Sessions (`state.studies`) | `end` reason (manual, planned, idle, cap) and `trimmed` (the original length, for undo) |
| Rivals (roster.js) | a seeded form curve per driver, and the field's monthly improvement |
| Connector (arete-mcp) | `arete_overview` lists upcoming races and sprints; a new tool `add_test_result` so you can tell Claude "I got 32 out of 40" |

## Built so far

- **Race calendar** (`#/calendar`, calendar.js): the season as a month grid (each week labelled as its round, R1 to R23) and as one lap of a circuit, from 30 Nov 2026 to the flag on Sun 9 May 2027. School tests (Telos, "A school test") show as Grands Prix, exam papers as exams, and the days you have done show Qualifying results, papers and race sim time. The circuit marks the 23 rounds, every Grand Prix, your car on today, and the championship top five. On a phone the month becomes a list of days. Booked Qualifying is not built yet.

- **Pit wall** (8 Dec 2026, Leith's ask): the nav is now Home, Pit wall, Cards, Drivers, Lyceum, Brain, Telos. Claude, Paddock and Sessions are gone from the nav (their pages still open by link). The Pit wall (`#/pitwall`, the calendar page) has a Race sim button (Papers), a Qualifying button and the next sprint.
- **Sprints** (sprints.js, `state.sprints`): booked automatically when a school test first appears: 21+ days to go, three sprints 14, 7 and 3 days before; 7 to 20 days, two (halfway and 3 days before); under 7 days, one, two days before or tomorrow (today if the test is tomorrow). The last sprint is the 40-mark dress rehearsal, earlier ones 20 marks. Sit it on its day or the day after, before the test, otherwise DNS and the rivals score without you. Rivals sit the same questions, marked from a field matched to your own rating (their order and form kept). Top eight score 8 to 1. A moved test rebooks its unsat sprints; a deleted test drops them.
- **Championship** = Qualifying (10 to 1, unchanged) + sprints + Grand Prix (school test results, column shown, entering marks not built yet). Study hours no longer score anything.
- **Race sim time**: a normal paper is a race sim. It scores no points, moves ratings and grades, and its time (capped at twice the allowance) is the only study time the app counts (Home, Telos, the calendar). Old Sessions no longer count.

## 9. Suggested build order

Each step is its own PR, small enough to check in the app before the next one:

1. Auto-end sessions and trim the old ones (bug fix).
2. Test details (marks, time, optional boundaries with fallback), entering a mark, sealed rival marks, the Grand Prix result screen, and the real mark moving topic grades.
3. Booked sprints from Papers (3 per test), with DNS and moving, and booked Qualifying with the topic picker.
4. The new points table, points up front on Home, the season to 9 May, and recalculating the season so far.
5. Practice inside the subject tabs: race strip, Qualifying and Papers preset for the next race (after or together with the subject tabs build).
6. Keeping it tense: rival form arcs, field improvement, nearest rival, title maths, monthly trophy, the final Grand Prix bonus.

**The December assessment (10 December):** it comes before any of this is built. Keep your mark, and if you can the marks per question and the grade boundaries. Once step 2 ships, entering it makes it the first Grand Prix, with the rivals' marks generated as if they were sealed on the day.

## Still open for Leith

1. Roughly how many school tests do you get between now and May, in which subjects? Can you list the next ones with dates, and when your mocks are?
2. If there's a long gap with no school test (say 4 weeks or more), should the app book a mock Grand Prix to fill it, or should those weeks be only Qualifying and Practice?
3. Your message said "real test mark should" and was cut off. I read it as "should move my topic grades". Is that right?
