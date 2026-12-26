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

## The held questions

75 questions written on 25 December, before any real Paper 3 was held, were checked against the real papers and brought in:
35 Statistics ones (`t_twist_stats.py`, `tws_`) now, with their sources and sub-topics corrected.
