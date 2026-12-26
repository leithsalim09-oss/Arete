# Edexcel Paper 3 guide: writing Statistics and Mechanics questions

Built 26 Dec 2026 from every real Paper 3 (2018 to 2025), seven real mark schemes and eight sets of examiner reports.
Question by question: `docs/papers/paper3-statistics.md` and `paper3-mechanics.md`. Read this before writing any question
on a topic that starts with 2 or 3. It does for Paper 3 what `docs/pure-guide.md` does for Pure.

## The paper
- Since 2019 it is two booklets, 9MA0/31 Statistics and 9MA0/32 Mechanics, 50 marks each, sat together in 2 hours.
- Five or six questions in each, 3 to 15 marks, almost always getting harder. A question has 2 to 7 parts.
- Early parts are 1 to 3 marks and work on their own. A "show that" protects the next part.

## What comes up (marks out of 400 for each half, main topic of each question)
| Statistics | How often | Mechanics | How often |
|---|---|---|---|
| Normal distribution, usually with a mean test | every year, 6 to 15 marks | Projectiles | every year except 2025's short one, 8 to 15 |
| Binomial, often then a normal approximation or test | every year | Moments with friction (ladder, rod, plank) | every year, always the hardest question, 9 to 13 |
| Correlation test, regression line, logs | every year except 2023 | Vectors with calculus | every year, 6 to 14 |
| Venn diagram or tree with conditional probability | every year | Vectors with constant acceleration | every year but 2022 and 2024 |
| Mean, sd, outliers, large data set | every year | Friction on a floor or slope | every year but 2019 and 2021, where it is inside the pulley |
| A discrete distribution with an unknown constant | 2018, 2020, 2021, 2023, 2025, always hard | Connected particles | 2019 and 2021 |

## How high each topic goes (this sets `A.TOPIC_CAP` in `grades.js`)
- **Stops at B:** 2.1.0 sampling (always 1 or 2 marks of words), 2.5.0 the language of tests, 3.6.0 units, 3.7.0 the
  language of kinematics, 3.8.0 Newton's first law, 3.8.2 weight. No real question mainly on one of these has gone above B.
- **Stops at A:** 2.2.0, 2.2.1, 2.2.2, 2.2.3, 2.3.0, 2.4.0, 2.4.2, 2.5.1, 2.5.2, 3.7.1, 3.7.2, 3.8.1, 3.8.4.
- **Reaches A\* and S:** 2.3.1, 2.3.2 (discrete distributions with an unknown constant), 2.4.1, 3.7.3, 3.7.4, 3.8.3, 3.8.5, 3.9.0.

## Wording that gives a fake away
- "Stating your hypotheses clearly and using a 5% level of significance, test whether or not ..." (to 2020). From 2021 a
  bullet list: "You should / state your hypotheses clearly / use a 5% level of significance", sometimes "state the critical value used".
- "A random sample of 20 ... is taken", "Using this model", "Give a reason for your answer", "Suggest", "Comment on".
- Defining a variable: "The random variable X represents the number of ...". Bulleted facts for a normal: "a mean of 8 cm".
- "The critical region should have the probability in each tail stated, less than 0.025."
- Mechanics always says what is modelled: "The crate is modelled as a particle", "Using the model," then the parts.
- "is on the point of sliding", "in limiting equilibrium", "a line of greatest slope", "tan α = 3/4", never the angle itself.
- Vector questions open with "[In this question i and j are horizontal unit vectors ...]" and use "relative to a fixed origin O".
- Last part of a projectile or pulley: "State one limitation of the model", "State one further refinement".
- Masses and lengths in the harder questions are letters: M, m, 2a, kmg.
- g = 9.8 with answers to 2 or 3 significant figures. It is on the cover, not in the question, unless g = 10 is used.

## Mark schemes
**Statistics.** B1 both hypotheses with the right letter: ρ, p or μ, never r or words. M1 the right model, seen or implied
by a probability. A1 the probability (awrt 3 s.f.) or the critical value from the tables. A1 a conclusion **in context**
that uses the words of the claim. "Reject H0" alone never scores it, and a contradiction loses it. A correct answer with no
working usually gets full marks on calculator parts. z values to 4 decimal places (1.2816, 0.5244).
**Mechanics.** For each equation: M1 all the forces there and resolved, sign slips and sin/cos swaps forgiven, A1 correct.
Then M1 F = μR used, dM1 solving, A1. g left out, or a length left out of a moment, is a method error. Answers from g = 9.8
to 2 or 3 s.f. only; a fraction loses the A mark, but a multiple of g such as 2g/5 is fine. A1* for a printed answer needs
a line with the numbers in.

## Where students lose marks (examiner reports)
- "Fewer than 3" read as 3 or fewer; "at least 12" as 1 - P(X ≤ 12). Rounding to 2 s.f.
- No continuity correction in a normal approximation, or one the wrong way. It is never used on a normal variable.
- In a mean test, the sample mean put into H0 or used as the centre, or σ not divided by √n.
- Two-tailed tests compared with 0.05 instead of 0.025. The p-value of a two-tailed test is double the tail.
- A critical region given as a probability statement, or the zero end left out.
- P(A given B) upside down. For P(X > a given b < X < c), only the overlap goes on top.
- "The new values are close to the mean" is not enough for "why does the sd fall". Both are less than one sd from the mean.
- Interpreting needs context, numbers and units: "the height falls by about 1.28 m each second".
- Greatest height above the launch point given instead of above the ground.
- Setting a vector equal to the direction, not a multiple of it. Use the ratio of components.
- In a rod question, the reaction at a peg drawn vertical, or at a wall drawn at right angles to the rod.
- "Mass" is never a limitation of a particle model. Size, spin, wind, a rougher g are. One answer only: a wrong extra loses it.

## Large data set facts that get asked
May to October only, 1987 and 2015. UK: Camborne, Hurn, Heathrow, Leeming, Leuchars (south west to north east). Overseas:
Beijing, Jacksonville, Perth (southern hemisphere, so October is a warm month there). Overseas stations have only mean
temperature, rainfall, pressure and wind speed. Rainfall under 0.05 mm is "tr". Cloud in oktas (0 to 8), pressure in hPa,
wind in knots, humidity in % (over 95% means mist or fog), visibility in Dm, sunshine to 0.1 hours. Wind direction is
where the wind comes **from**. Bank questions never print figures as if they were the real data set: the data is described
as a sample, and only facts from this list are tested.

## Checklist
1. Named twin in `source`. Same number of parts and marks as the real one, new context, new numbers.
2. A probability that decides a test is not within 0.002 of the level.
3. Every number computed, and the main one checked a second way.
4. At least one part asks for words, as nearly every real question does.
5. Diagram drawn whenever the real one has it (every pulley, slope, rod and most projectiles).
