# Smart Qualifying scheduler (plan)

Status: plan only, no code, no PR. Written 11 December 2026 for Leith, revised the same day with his answers on time, on where Qualifying sits and on what it is for (sections 1 and 4). It extends decision PR 35 in the school test races plan (one booked Qualifying a day, topic order, one swap a day) into a scheduler that can book several sessions a day and adapts as the day goes.

Leith's ask: the app decides when to do Qualifying for each subject and topic, Qualifying adds to the topic rating, several sessions a day, adaptive, and the advice must be smart, because bad advice is worse than none.

## 1. The idea in one paragraph

Qualifying is a **pure test on topics**. It is not where Leith learns. After a paper he takes the questions he got wrong to Claude and learns them. After Qualifying he does not, so Qualifying has a different job: it is the app's **measuring tool and the championship**. It keeps topic ratings honest, shows which topics have gone cold, and scores points. Cards (Econ and CS) and Maths papers remain the biggest part of the day, and the scheduler never touches them. It looks at what the day already holds, offers a small number of short Qualifying sessions on the topics where a measurement is most useful, each with a one-sentence reason, and re-plans after every session. Leith can ignore, swap, snooze or pick his own at any time. Before it books anything it runs in advice-only mode for about a week.

## 2. What the planner knows, and the one new idea

It already has, per topic: grade (E to S), rating, confidence (RD), days until it slips a grade, readiness for each upcoming test or exam, which questions are resting after a wrong answer, how many questions are in the bank, and the last scores per sub-topic.

The one new idea is a **due date for each topic**, like Anki has for cards. After a Qualifying session on a topic:

- 75% or more of the marks: the next visit is due after the gap grows (1, 3, 7, 14, 28 days, roughly doubling).
- 50 to 74%: the gap stays where it was.
- Under 50%: it comes back sooner, in 1 to 2 days, and never on the same day (the wrong questions are still resting anyway).

Nothing is due until it has been played once, so unplayed topics are handled separately (section 6).

## 3. The need score

For each topic with enough questions, the need is a weighted mix, all tunable in one place:

| Part | Weight | What it measures |
| --- | --- | --- |
| Exam pressure | 35% | How far the topic is below its readiness target for an upcoming test or exam, times how close that date is. Far away it is a whisper, within two weeks it dominates. |
| Overdue | 25% | How late the topic is against its due date (section 2). |
| Weakness | 20% | Low grade compared with the subject's target, lowest rated first. |
| About to slip | 10% | Rises sharply in the last 7 days before the grade would drop from lack of work. |
| Not sure yet | 10% | Low confidence (RD high). The app needs a result to know anything. |

Then multipliers that can only reduce it: already done today (cut hard), done yesterday, thin bank (below), snoozed by Leith, and the subject already has its share today.

A topic is never recommended when its bank is too thin: fewer than about 1.5 sessions' worth of ready questions (the resting rules from PR 14 apply). The card says "Needs questions" and the planner skips it, so Leith never gets a session of repeats or an error.

## 4. How much Qualifying, and where it sits in the day

**What Leith told us (11 December):** a school day is about 4 hours of revision, a weekend day about 8. Cards are the biggest part for Econ and CS, Maths papers the biggest for Maths. Qualifying is a pure test (no learning from misses afterwards), and it affects the championship.

**Rule 1: Qualifying never displaces or changes anything else.** The day's cards target and any booked paper or sprint come first and are never shortened, moved or renamed. Qualifying uses its own slots.

**Rule 2: the amount comes from what a measurement needs, not from a share of the clock.** The first draft capped it at a quarter of the day. That is the wrong way round for a test. What matters is that every topic gets measured often enough to be trusted and kept warm before May. Rough sums (to be checked against Leith's real topic count, which I guess is around 70 across the three subjects): to measure every topic about every 2 to 3 weeks the app needs about 4 to 5 sessions a day on average. A topic also needs about two sessions before its rating is trustworthy, which is why more is better early on. But a test teaches nothing if it is rushed or if it eats the cards and papers that do the real learning, so there is a firm ceiling.

**Recommended amount:**

| Day | Sessions | Mix | About | Share of the day |
| --- | --- | --- | --- | --- |
| School day (about 4 h) | **3** (hard cap 4) | 1 or 2 Standard and the rest Quick | 60 to 75 min | about a third at most, since cards and papers keep their time |
| Weekend day (about 8 h) | **5** (hard cap 6) | 2 or 3 Standard and the rest Quick | about 2 hours | about a quarter |
| Light day or exam-week day before | 1 Quick | | 10 min | |

That is about 25 sessions a week, enough to cycle through every topic roughly every 3 weeks, quicker for the topics a test is about. These numbers are my judgement. We start in advice-only week at this amount and Leith can say "too much" or "too little" with one button, so it self-corrects.

**Why not more.** Beyond about 3 on a school day, a session on a fresh topic is tired measurement, so the rating stops being honest, and the extra time is better spent on cards or a paper. **Why not fewer.** One a day measures about 25 topics a month and most topics would go stale between visits.

**Coordinating with cards and papers:**
- If today's cards target is not done, Qualifying shows as "after your cards" and drops to at most one Quick.
- If a sprint or paper is booked for today, that subject gets no Qualifying slot (the paper covers its topics). Other subjects still can.
- A topic a paper just covered is treated as done for the day, because a test straight after a paper on the same topic measures memory of the paper, not knowledge.
- Qualifying is best done **cold**, before revising the topic that day. The planner puts Qualifying sessions first in the day's list for topics Leith has not touched today, and spaces sessions at least an hour apart.
- Time is counted from what the app already tracks (cards, paper time). If it cannot tell, it asks once with the day chips: Off, Light (1 Quick), Normal, "I have loads".
- Econ and CS Qualifying doubles as a check that the cards are sticking.

**It re-plans after every session:**
- A good session (75% or more): the topic is pushed out and the next slot recalculated.
- A poor session (under 50%): the topic does not come back today. It returns in a day or two, with its wrong questions resting. One retry later the same day is allowed only in the last two weeks before a test about it, at least 3 hours later and on fresh questions.
- Two poor sessions in a row: the next slot becomes a Quick on a strong topic, or "stop here", because rushed tests give bad ratings.
- A session that ran far over time is flagged as a speed problem, not a knowledge problem.
- Missed slots never pile up. Anything skipped simply has a higher need tomorrow.

**Subjects:** slots are shared by total need per subject, with a floor (no subject goes more than 3 days without a slot unless set to off) and never more than 2 slots in a row on one subject. Maths Qualifying leans to topics papers have not covered lately.

## 4b. Wrong answers in Qualifying

Qualifying stays fast and nothing is taught inside it. Leith does not learn from Qualifying misses the way he does from papers, so the app has to make the misses useful on its own:
- The existing resting rule (PR 14) keeps the question away for a number of laps and days.
- The miss sets the topic's next due date (section 2) and lowers its rating honestly.
- **Qualifying finds the weak topics for the papers and the Claude lessons.** A topic Qualifying keeps scoring under 50% on is offered as the next paper's topic ("Fix these") and, optionally, as "worth a lesson with Claude". That closes the loop without making Leith learn inside Qualifying.
- An optional 3-minute review after a session (skip with one tap) and a miss-to-card are available, but not pushed.

## 5. Exam dates and mocks, including the mid-year ones

The planner reads every test and exam in Telos that has a topic list and a date, which includes the mocks on 10 and 11 May (placeholders for now) and the exams already entered. Its phases:

| Time to the test | What changes |
| --- | --- |
| More than 6 weeks | Mostly due dates and slipping topics. Light exam pressure. |
| 2 to 6 weeks | Test topics get most of that subject's slots. Other subjects keep their floor. |
| Last 7 days | The test's topics only, least ready first, plus the sprint the app booked. |
| Day before | One Quick, on topics Leith is strongest at. No new hard stuff. |
| Test day | Nothing for that subject. |
| 1 to 3 days after | Topics where marks were lost (if Leith enters per-topic marks) jump to the top. The December substitution slip is exactly this case. |

If a test has **no topics picked**, the planner cannot be smart about it. It says so ("Pick the topics for the May mock to get better advice") and treats it as a gentle subject-level nudge only.

## 6. Cold start and ungraded topics

- **Ungraded topic:** the first session is always a Standard one, never a Quick, because a 3-question sample sets a first grade on too little evidence. The grade is labelled provisional until two sessions are in. A provisional topic is not called "weak" in a reason sentence, only "not measured yet".
- **Probe limit:** at most one "measure this" session a day, so a pile of 40 unplayed topics does not swallow the plan. Exam topics are probed first.
- **First two weeks:** the planner leans on simple rules (exam topics, then slipping topics, then longest unplayed) and shows a small "still learning you" note, because due dates have no history yet.
- **Question ratings are not perfectly trustworthy.** The 11 December check found overrated and inverted templates, and five Dec test topics showing unrated in the connector. So the planner leans more on actual scores (percent of marks on recent sessions) than on the rating number alone, and should not ship before those two issues are fixed or at least known.

## 7. Choosing the topic, sub-topic and difficulty

Slot by slot: pick the subject (section 4), then the highest-need topic in it that passes the guards. Inside the topic, lean to the weakest sub-topic using the existing sub-topic bars, and to unseen questions. Sessions mix Skill and Exam style by the topic rating as now.

For difficulty, the first version keeps the existing weekend (about B, A and A* questions). A second version adds an aim: "Defend" (a little easier) when the topic has slipped or just failed, "Standard" normally, "Push" when it reads ready for the next grade.

## 8. How results move ratings and grades

- **Rating:** every Qualifying session moves the topic rating as it already does. Quick sessions carry less weight than Standard ones because they hold fewer questions.
- **Idle clock:** every session resets the slip clock, so Qualifying defends grades from decay.
- **Grade:** Qualifying does not move a grade up or down on its own (Leith agreed 11 December: to raise a grade it should be as realistic as possible). When Qualifying makes a topic read ready (rating within 40 of the next grade and two decent sessions), the planner books a **promotion run**: papers at the next grade. Section 8b says how the run works.

## 8b. Promotion runs: three papers in a row

Leith's idea (11 December): to raise a topic's grade, one lucky paper is not realistic enough. Pass **three promotion papers in a row** instead. Today one pass at the next grade lifts it (docs/topic-grades.md).

**Feasibility check against the bank (done 11 December on the built-in Maths packs in the repo, 4,157 questions; Leith's own added questions are not counted, and the connector's bank summary only shows those).** Each Maths topic has about 40 questions, but they come from only 2 to 17 "kinds" (templates with different numbers), and a paper takes at most 2 of a kind and lets recently seen kinds wait. Three genuinely different 25-mark papers (about 5 questions each) at one grade need at least about 5 kinds and 15 questions inside that grade's difficulty window. Topics that pass that test:

| Grade of the paper | Topics (of 89 Maths topics) that can make 3 different papers |
| --- | --- |
| B | 8 |
| A | 7 |
| A* | 3 |
| S | 0 today (only 8 built-in questions rate 2050 or more) |

Ten or more kinds, which would make three papers feel properly different, is true for almost no topic. The topics that do pass are the ones already built up for the December test: 1.4.0 Binomial, 1.4.4 Geometric series, 1.4.6 Binomial with rational n, 1.7.3 Chain, product, quotient, 1.7.4 Implicit and parametric, 1.8.4 Substitution and parts and 2.4.1 Normal distribution, plus a few others. **Economics and Computer Science have no written exam questions in the bank beyond Fiscal policy (5) and Supply-side policies (26), so three promotion papers are impossible there today.** A hard "three in a row" rule everywhere would freeze about 80 topics at their current grade.

**Rule (applies to Maths and any subject with enough questions). Leith decided 3 in a row for A, A* and S. The first step up, to B, stays at one pass (see 8c: C and D are no longer steps):**

| Move up to | Passes needed | Why |
| --- | --- | --- |
| B (the first step, from below B) | 1 pass | The entry level. D and C papers go away (section 8c), so there is one early step and it should feel quick |
| A, A* and S | **3 in a row** (S at 85%). **Decided by Leith, 11 December.** | The top grades are where a single paper, with only about 5 questions, misleads most |

**What counts as "in a row":** three passes at the target grade with no fail in between, on at least 3 different days (so not three in one evening) and within 21 days. Each paper must share no question and at most one kind of question with the previous run paper if the bank allows. The app books the second and third paper for you about 2 to 4 days after the previous one. A real school test does not count as one of the three: it adapts ratings separately (Leith, 11 December). A mixed paper counts for each topic in it with at least 40% of its marks.

**Fail mid-streak:** the streak goes back to 0 for that grade. Nothing is lost: the topic keeps its grade, because a failed paper above your grade already costs nothing (the existing rule). The app shows "1 of 3, one fail" and suggests a normal paper or a lesson with Claude before trying again.

**Decay and the old rule:** the slip clock keeps running, but each run paper counts as work, so a streak in progress also defends the grade. If the grade drops from decay or two fails at or below your grade, the target grade changes and the streak resets. The run expires after 21 days without finishing. The old one-pass rule stays for the step up to B and for anything in the fallback below. The two-fails-in-a-row drop rule is unchanged.

**Fallback when the bank is too thin:** the run asks for as many different papers as the bank can make (at most 3), and the topic page says "Limited by questions: 2 papers available". The grade is not blocked forever, and each thin topic shows up on a to-do list "add more kinds of question at A" for the question-writing threads.

**Cost to flag:** a run is about 1.5 hours of papers per grade step per topic. So the app only books promotion runs for topics that matter now (a test or exam topic), not for all 89 at once.

## 8c. Do we still need C (and D, E)? Leith's point, and a recommendation

Leith (11 December): "in a real paper no questions will be a C rank". So should C go?

**What the bank looks like today.** Of the 4,157 exam style built-in Maths questions, 2,404 (58%) are rated below B: 1,326 sit in C (1400 to 1549), 675 in D and 403 in E. Only 126 are A* and 8 are S. That is mostly because pack ratings come from a template's base rating and were never calibrated against real papers (see the 11 December rating check). So Leith may well be right that real exam questions are never C, which would mean the bank's ratings, not the ladder, are what is off. Deleting the C label would not change those 1,326 questions, it would just hide them.

**Where C, D and E are used today:**
- Paper grades (S, A*, A, B, C, D) and the Test area ranks.
- The topic grade ladder (E to S), grade rings, decay steps and readiness.
- The deck grades for cards (E to S), which are the main revision for Econ and CS.
- The "My level" and "Any" paper toggles.

**Options:**

| Option | What changes | Risk |
| --- | --- | --- |
| 1. Keep everything | Nothing. C, D, E stay as labels. | Papers at C and D that no real exam resembles stay on the menu. |
| 2. Remove C and D as paper grades and question labels only (recommended) | Papers become B, A, A*, S. Questions rated under B show as "Below B" with their number kept. Topic and deck grades keep E to S, because cards use E, D and C to show early progress, and Econ and CS are mostly cards. | Small. Needs the label changes and docs/ranks.md updated. |
| 3. Remove C, D and E everywhere | Topic ladder becomes Below B, B, A, A*, S. Decks too. | Cards lose their early steps. 58% of the bank has to be re-rated or hidden. |

**Recommendation: option 2.**
- **Papers:** the menu is B, A, A*, S, plus "My level" and "Any". A B paper still opens at about 1425 so its easy opening questions are there, as they are today. "My level" on a topic below B makes a paper at the topic's own rating and labels it "Below B". Passing it does not promote.
- **Questions:** anything under 1550 is labelled "Below B". The rating underneath stays, because the maths needs it. These questions keep serving Qualifying and "My level" papers.
- **Topic grades:** unchanged on screen (E to S). Below B the grade is read from the rating (the progress bar to B) and the first real step is passing a B paper, which lifts the topic to B. The old D and C paper steps disappear, so the first promotion is one pass at B, then three in a row for A, A* and S.
- **Decay:** unchanged. A topic still slips a grade at a time on the ladder, down to E, so cards keep their steps.
- **Bank (parked by Leith for now):** a later rating pass could recalibrate pack ratings so exam style questions sit where real exam questions do. If the bank is lifted toward B, the below-B group shrinks on its own.
- **Test area:** its rank list loses D and C, keeps "Any".

**Effects on the scheduler:** weakness now ranks "Below B" topics by rating instead of by grade letter, and promotion runs start only at B. Everything else in the plan stays.

## 9. Points

Qualifying affects the championship. PR 35 said one booked session a day scores; with several a day it needs a new rule. Proposal: **every recommended session scores, up to the day's recommended count** (3 on a school day, 5 on a weekend day, fewer on Light days). Sessions beyond that, and sessions on topics Leith picked himself, count for ratings and grades only. That way the points reward following a plan that is built to be good for him, and grinding cannot win the season. Point sizes stay as set in the races plan (positions 10 to 1 today, 5 to 1 proposed there); Quick sessions could score half. Open question 5.

## 10. Overrides

- **One tap to start**, one tap to swap. Swaps are unlimited (the old one a day made sense with one slot). Each swap asks one optional reason: "Already did it", "Not feeling this one", "Too tired", "No time". The planner learns: snooze that topic for 3 days, or make the next ones Quick, or shrink today.
- **Day modes:** Off, Light, Normal, Loads.
- **Pin a topic** as a focus for a week.
- **Pick myself** opens the current Qualifying page untouched.
- **Always show why**, with a "Why this?" that lists the numbers behind it.
- The plan is advice. Nothing is locked, and the day's plan is frozen once a session has started so it does not shuffle under his thumb.

## 11. How we avoid shipping a dumb planner

1. **Pure function first.** The scheduler is written as a plain function (data in, list out) with a written rules doc.
2. **Replay on Leith's real data.** Run it over a snapshot of his save for 3 simulated weeks and read the output together. If it ever recommends something silly (the same topic three days running, a topic with 4 questions, Econ for 9 days straight), we fix the rule before any screen exists.
3. **Advice-only week.** It shows "Suggested today" on Home with reasons and a "Smart? Yes / No" button. Nothing is booked, nothing scores. The No answers tell us what to fix.
4. **Then booking and points,** then learning from swaps, then difficulty aims, then the connector (`arete_overview` showing today's plan so Claude can talk about it).

## 12. A worked example (illustrative, not real data)

Tuesday, school day, about 4 hours of revision. Cards target half done, a Maths paper booked for the evening, Maths test in 20 days.

1. Cards come first: "After your cards" shown until they are done.
2. Economics, Fiscal policy, Standard (30 min), cold, before any cards on it today. "Slips from B to C in 4 days without work, and this checks the cards are sticking."
3. Computer Science, Recursion, Standard. "Not measured yet, so the app cannot tell where you stand."
4. Economics or CS, a Quick (10 min) on the most overdue topic, an hour later.
Maths gets no slot today because the paper covers it. About 70 minutes, 3 sessions, all score. "That is today's Qualifying."

## 13. Decisions and what is still open

**Decided by Leith (11 December):**
- School day about 4 hours, weekend about 8. Qualifying is a pure test, affects the championship, and never changes the cards or papers part of the day. Amount accepted: 3 sessions on a school day, 5 on a weekend day.
- Promotions to A, A* and S need 3 papers in a row.
- Cards keep E, D and C. Papers drop them, so paper grades are B, A, A* and S (section 8c, option 2).
- A real school test adapts ratings separately. It does **not** count as one of the three promotion papers.
- The app counts cards and papers automatically ("yes defo"), so no daily question about how much is planned.
- The optional "worth a lesson with Claude" hint on topics Qualifying keeps missing is in.
- Test topics: the mock topics are already known (Maths mid-year is Pure Paper 1 minus differential equations, proof and one more; CS Paper 2; Econ mock topics are in the Brain). Leith enters each school test's topics when they are revealed. Until then a test with no topics only gives gentle subject-level advice.
- The question bank is not a concern for now: no extra question kinds and no recalibration before the scheduler is built. The scheduler still has to cope with thin topics (fallback in 8b).

- Step up to B is one pass, and it must be a full-length paper (full marks available, not a half one). Leith's wording was "make sure to pass its full marks"; I read it as full length and asked him to confirm.
- Thin-topic fallback accepted, on the basis that the bank will be filled, so topics should rarely need it.

**Still open:**
1. **Full length or 100%?** Does "pass its full marks" mean a full-length B paper (my reading), or scoring every mark on it?
2. **Points:** every recommended session scores up to the day's amount (3 or 5), and Quick sessions score half. Agree?
3. **Go:** it is plan only until you say go. Then step one is the scheduler as a plain function, replayed on your real data before any screen exists. The mock topics can be loaded from what Leith already told us (Maths and CS exactly, Econ from the Brain).
