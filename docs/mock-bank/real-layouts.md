# Question types taken from real papers (28 Dec 2026)

Leith asked for new types, not more number swaps, and only types that could come up in the exam. Each one below follows a real
question the bank had no version of. Settings and numbers are new. Statistics and Mechanics were left alone.

Before adding a type, search the packs by content as well as by `source`: several real questions sit under a shared `tpl`
(for example `sdev_essay` and `mk128_point`), so the source list alone makes them look missing.

## Pure: `tools/bankgen/t_real1.py` (20 types, 131 questions)

Sixteen come from the two Edexcel 9MA0 specimen papers.

| Topic | Type | Real question |
|---|---|---|
| 1.2.0 Indices | `rl_index_function` (7) | 2019 P2 Q1 |
| 1.10.1 Magnitude and direction | `rl_smallest_integer` (7) | 2023 P1 Q3 |
| 1.10.2 Vector operations | `rl_vector_triangle_cos` (7) | 2021 Nov P1 Q6 |
| 1.10.3 Position vectors | `rl_parallelogram_extend` (6) | Specimen P1 Q4 |
| 1.9.3 Trapezium rule | `rl_rectangle_bounds` (7) | Spec 9.4 (limits that an area must lie between) |
| 1.9.3 Trapezium rule | `rl_trapezium_reuse` (6) | Specimen P1 Q1 |
| 1.5.1 Small-angle approximations | `rl_small_angle_degrees` (6) | Specimen P2 Q2 |
| 1.7.0 First principles, second derivative | `rl_first_principles_point` (6) | Specimen P1 Q9 |
| 1.4.1 Sequences | `rl_periodic_two_sums` (6) | Specimen P1 Q3 |
| 1.6.4 Exponential equations | `rl_log_no_roots` (6) | Specimen P1 Q5 |
| 1.8.0 Fundamental theorem | `rl_curve_from_gradient` (7) | Specimen P1 Q11 |
| 1.4.5 Sequences in modelling | `rl_gp_two_rates` (6) | Specimen P1 Q8 |
| 1.3.2 Parametric equations | `rl_param_compound` (5) | Specimen P1 Q14 |
| 1.5.0 Sine and cosine rules, radians | `rl_reflex_sector` (8) | Specimen P2 Q1 |
| 1.4.3 Arithmetic series | `rl_ap_square_sum` (7) | Specimen P2 Q11 |
| 1.7.4 Implicit and parametric | `rl_implicit_trig_points` (7) | Specimen P2 Q12 |
| 1.7.5 Constructing differential equations | `rl_bowl_two_flows` (6) | Specimen P2 Q8 |
| 1.1.0 Methods of proof | `rl_claim_always_sometimes` (6) | Specimen P2 Q14 |
| 1.4.6 Binomial expansion, rational n | `rl_binomial_root_fraction` (10) | Specimen P1 Q2 |
| 1.5.8 Trig in context | `rl_harmonic_next_day` (5) | Specimen P1 Q13 |

## Comp Sci: `tools/csbank/t_c1_real2.py` (26 questions)

The truth table for a given expression (`bool_complete`) was a drill; the real paper sets it, so it is now exam style.

| Topic | Type | Real question |
|---|---|---|
| Complexity and Big O | `rlbigo_1` (1) | 2018 C1 Q12 |
| Complexity and Big O | `rlbigo_2` (1) | 2018 C1 Q12 |
| Complexity and Big O | `rlbigo_3` (1) | 2018 C1 Q12 |
| Complexity and Big O | `rlcubic_1` (1) | SAM C1 Q12 |
| Complexity and Big O | `rlcubic_2` (1) | SAM C1 Q12 |
| Programming fundamentals | `rlfund_1` (1) | 2017 C1 Q12 |
| Programming fundamentals | `rlfund_2` (1) | 2020 C1 Q3 |
| Programming fundamentals | `rlfund_3` (1) | SAM C1 Q5 |
| Programming fundamentals | `rlfund_4` (1) | SAM C1 Q7 |
| Programming fundamentals | `rlfund_5` (1) | SAM C1 Q7 |
| Procedural programming | `rlproc_1` (1) | 2018 C1 Q5 |
| Software development | `rltools_1` (1) | 2021 C1 Q8 |
| Software development | `rltools_2` (1) | 2021 C1 Q8 |
| Trees | `rlwalk_1` (1) | 2021 C1 Q7 |
| Trees | `rlwalk_2` (1) | 2021 C1 Q7 |
| Trees | `rlwalk_3` (1) | 2021 C1 Q7 |
| Data representation | `rlsign_1` (1) | 2021 C1 Q9 |
| Data representation | `rlsign_2` (1) | 2021 C1 Q9 |
| Data representation | `rlsign_3` (1) | 2021 C1 Q9 |
| Data representation | `rlsign_4` (1) | 2021 C1 Q9 |
| Networks | `rlapps_1` (1) | 2021 C2 Q9 |
| Networks | `rlapps_2` (1) | 2021 C2 Q9 |
| Computer architecture | `rlpar_1` (1) | SAM C2 Q5 |
| Computer architecture | `rlpar_2` (1) | SAM C2 Q5 |
| Software development | `rlmod_1` (1) | SAM C1 Q13 |
| Legal and ethical issues | `rlcode_1` (1) | SAM C1 Q2 |

## Economics: `tools/econbank/x_real.py`

- **Four essay pairs** (15 and 25 marks): low profits and bad management (2018 P1 Q14), ownership and control (Nov 2021 P1 Q14),
  policies to reduce the size of the cycle (Nov 2021 P2 Q14), a sustained rise in the pound (Nov 2021 P2 Q10).
- **Two Paper 3 Section B investigations** (10, 15 and 25 marks): the UK steel industry, and housing in England. Every Paper 3
  held has one and the bank had none. `investigation()` in the same file builds one: Extracts A, C and D as numbered lines, Extract B
  as drawn figures. The 10-mark grid is `L10()` in `econ-bank/lib.py`. Figures are real and the source is on each question.

## Taken out or relabelled (same day)

- **Pure**, `tools/bankgen/fixes.py`: six types that could not come up are left out (31 questions), nine questions that had a real
  paper's own numbers are left out (the rest of each family stays), `fd_sim_cubes` is a Skill drill, and "layout of ..." is gone from
  spec labels because it often named a question on another topic.
- **Comp Sci**, `tools/csbank/labels.py`: seven puzzles are left out. A label is kept only if the real question exists, is not in a
  paper kept unseen and is on the same topic, judged from the headings in `docs/papers/cs/`. The other 539 say "Eduqas style".
- **Economics**, `relabel` in `tools/econbank/gen.py`: 375 multiple choice questions named a written question from Paper 1 or 2.
  They now say "AQA style, Paper 3 Section A". Seven written ones that named another topic are corrected too.

## Parts and shapes

- **Comp Sci**, `tools/csbank/merge.py`: neighbouring 1-mark parts are joined into parts that ask for two or three things, or into one
  numbered list. 284 questions changed. Every mark and every id stays. In exam style questions, parts worth 1 mark fall from 26% to 12%
  and the mean part goes from 2.6 to 2.9 marks. The real papers have 6% and 3.9, so new questions should have bigger parts.
- **Pure**, `tools/bankgen/fixes.py`: five more types with no real counterpart are Skill drills, and four fair types that named a
  question of a different shape now name the spec point. `mk151_detailed` no longer uses the real part (a).
