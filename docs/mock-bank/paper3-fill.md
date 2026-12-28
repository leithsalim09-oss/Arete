# Paper 3 questions: Statistics and Mechanics (from 26 December 2026)

Every kind here twins a real 9MA0/31 or 9MA0/32 question from 2018 to 2025 and names it in `source`. A few cover a spec point
that has not been examined yet, in the wording of the nearest real question, and `source` then starts with "Spec".
Guide: `docs/paper3-guide.md`. The real questions: `docs/papers/paper3-statistics.md` and `docs/papers/paper3-mechanics.md`.

Generator: `tools/bankgen/p3kit.py` (probabilities, PMCC critical values, wording of tests, figures) and the modules below, in the
`fillkit.py` pattern. Answers are worked out with SymPy and SciPy, and a question is refused if a test is too close to call or an
answer sits on a rounding boundary. The rating is fixed by the kind, and the small nudge never carries it over a grade line.

## Statistics 1: distributions and tests (`t_p3s1.py`, `ps_`)

| Topic | Kinds |
|---|---|
| 2.4.1 Normal | B: percentile and a conditional; show σ then a proportion; two variables and independence. A: μ and σ from two percentages; conditional between two values; expected profit; interpercentile range. A*: parts that have already lasted; a model cut off at a value; k from a middle probability, then an approximation; setting a machine |
| 2.5.2 Mean tests | B: one-tailed; finishing a started test. A: two-tailed with a p-value; critical region and a wrong decision; after a change; smallest sample |
| 2.4.0 Binomial | B: two proportions; binomial of a binomial. A: accepting batches; model against data; two rival models; smallest n |
| 2.4.2 Choosing | B: a normal approximation; is it binomial. A: three variables in one question; normal then count; n and p from the mean and variance |
| 2.5.1 Binomial tests | B: one-tailed; one-tailed critical region. A: two-tailed critical region; two-tailed test and p-value; probability of the right decision |
| 2.5.0 Language | B: correlation test; reading a p-value, sample and population; finding errors |

## Statistics 2: probability (`t_p3s2.py`, `ps_cond_`, `ps_event_`, `ps_disc_`)

| Topic | What the kinds cover |
|---|---|
| 2.3.1 Conditional | trees worked forwards and backwards, a test for a disease, Venn diagrams with two or three events, two-way tables, greatest and least values, a spinner with P(S given x) = k/x |
| 2.3.0 Events | independence, mutually exclusive events, an equation in x, three events, limits on P(A and B) |
| 2.3.2 Modelling | uniform and linear models, k/x models, log probabilities, a series with n, first success, a fair game, two unknowns, refining an independence model |

## Statistics 3: data and sampling (`t_p3s3.py`)

| Topic | Kinds |
|---|---|
| 2.2.0 Diagrams | B: read a histogram; compare box plots; estimates from a table. A: bar sizes; a curve over a histogram; new values in a box plot; sd and a normal model |
| 2.2.1 Regression | B: interpret a line; scatter diagram and a claim; coding with a log. A: log-log with a test; a curved relationship; a line from coded data |
| 2.2.2 Mean and sd | B: from sums; from coded data; combining means. A: which group is more likely; two coded groups; adding two values; combining standard deviations |
| 2.2.3 Outliers | B: by standard deviation; by quartiles; tr and missing data; a clear slip. A: complete a box plot; correct Σx and Σx²; rainfall with missing data |
| 2.1.0 Sampling | B: systematic; stratified; census; opportunity and quota; large data set |

Every set of figures here is invented and is described as a sample. It is never presented as the real large data set.

## Mechanics 1: the topics that reach A* (`t_p3m1.py` and `t_p3m2.py`, `mx_`)

| Topic | Kinds |
|---|---|
| 3.7.4 Projectiles | B: thrown horizontally; from level ground; in i and j. A: height of a cliff; speed on landing with g = 10; U² from range and height; equation of the path; show U at 45°. A*: two angles through a point; two stones that collide; tan α from a height and a point; time below a speed. S: the range formula |
| 3.9.0 Moments | B: two supports; tilting; ropes and a non-uniform beam. A: ladder; hinge and string; how far someone can walk. A*: particle moved up a ladder; rod and wall in letters; string at right angles; block at x. S: rod on a peg; ramp on a drum; range of a push |
| 3.8.5 Friction | B: pulled along; limiting friction; dragged then released; down a slope. A: about to slide; pull or push; held then released. A*: slope then floor; least and greatest force. S: up and back in letters; best angle to pull |
| 3.8.3 Connected | B: towing; hanging; table. A: braking; hits the floor; up a slope; force on the pulley. A*: string goes slack. S: two slopes; range of masses |
| 3.7.3 Calculus | B: speed, acceleration, position; directions; on a line. A: total distance; two positions; bearing; at right angles to a line; two particles. A*: √t; least speed. S: two stages; an exponential |

Figures come from `p3kit.py`: `flight`, `ladder`, `rod_peg`, `wall_rod`, `beam`, `slope`, `floor_block`, `vt`.

## Mechanics 2: the topics that stop at A or B (`t_p3m3.py`, `mx_`)

| Topic | Kinds |
|---|---|
| 3.7.2 Constant acceleration | B: from rest then braking; past a signpost; thrown up from a height; force, velocity, bearing and position in i and j; time from one component. A: root of a quadratic with a condition; direction by ratio; a second acceleration until north east; three points; one vehicle catching another; falling past two points |
| 3.7.1 Graphs | B: a sprint; displacement-time; three stages. A: two runners; overtaking; a velocity that changes sign |
| 3.8.1 Second law | B: engine on, then off; person in a lift; vector forces; raising a load. A: direction with λ and μ; three-stage lift; a given magnitude; stopped by sand or water |
| 3.8.4 Resultants | B: smooth slope; bearing of a resultant; two ropes. A: up a hill; two strings; an unknown angle; held by a horizontal force |
| 3.8.0 First law | B: constant speed; vectors in equilibrium; load on the ground; constant velocity in vectors; an angled pull |
| 3.8.2 Weight | B: another planet; parachute; up and down with resistance; two values of g |
| 3.7.0 Language | B: there and back; velocity from two positions; the words in a model; average speed |
| 3.6.0 Units | B: mixed units; units of a constant; checking an equation; converting a density |

## The held questions

75 questions written on 25 December, before any real Paper 3 was held, were checked against the real papers and brought in:
35 Statistics ones (`t_twist_stats.py`, `tws_`) and 40 Mechanics ones (`t_twist_mech.py`, `twm_`), with their sources and
sub-topics corrected.

## More A* kinds (27 Dec 2026)

65 questions, 13 kinds, for the Paper 3 topics that reach S and had only three or four A* kinds:

| Module | Topics and kinds |
|---|---|
| `t_p3s5.py` (`pu_`) | 2.3.1 a counter moved between bags, independence proved then used; 2.3.2 the largest of several scores, a position after four moves, first to win two games; 2.4.1 two machines, a standard deviation that is a fraction of the mean |
| `t_p3m5.py` (`mz_`) | 3.7.3 velocity with a sine, two particles that meet; 3.8.3 a tow bar that breaks on a hill, three particles; 3.8.5 least and greatest force, rough and smooth slopes compared |

`t_p3s6.py` (`ps_`, 27 Dec 2026) adds B kinds to 2.1.0, 2.2.1, 2.3.0, 2.4.0, 2.5.1 and 2.5.2: see batch 8 in `grade-fill.md`.
