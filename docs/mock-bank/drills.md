# Easy Pure drills (28 Dec 2026)

Leith, 28 Dec 2026: every Pure question was exam style and none was rated under 1560, so there was nothing easy to start
a topic on. A drill is one method and nothing else.

- **Questions:** 321, built by `tools/bankgen/t_drill1.py` into their own pack, `packs-maths-drills.js` (pack `maths-drills`).
- **Shape:** 1 to 3 marks, no parts, `style: "skill"`, no `source`, rated 1100 to 1499, so always under B. Every `tpl`
  starts `dr_`. At least 4 kinds on a topic and 8 questions of each kind.
- **Where they show up:** easier rounds, and rounds made of skill questions. Papers, claim laps and the grade bars take exam
  style only, so a drill never reaches them. `A.qualiFits` (`quali2.js`) keeps this pack out of Qualifying too, or Q1 and Q2
  would become 1 to 3-mark drills on a weak topic.
- **Checks:** each answer is worked out in the template and again a second way before the question is kept. Then
  `node tools/checks/maths-drills.cjs` reads the printed question alone and works it out by numbers (areas by adding
  strips, turning points by searching, gradients by small steps).
- **Status:** the first four topics. The other Pure topics wait until Leith has seen these.

| Topic | Kinds | Questions |
|---|---|---|
| 1.3.0 Straight lines | 11: gradient, crossing the axes, triangle with the axes, midpoint, other end from the midpoint, length, perpendicular gradient, equation, parallel line, perpendicular line, reading a model | 91 |
| 1.2.2 Quadratics | 9: factorising, formula, completing the square (two kinds), turning point, discriminant, equal roots, a hidden quadratic, a time from a height | 78 |
| 1.2.10 Functions in modelling | 9: when it reaches 0, a and b from two points, inverse proportion, starting value, greatest value, finding k, an arch, percentage error, an area formula | 72 |
| 1.7.2 Applications | 10: gradient, tangent, normal, turning point, stationary points of a cubic, maximum or minimum, increasing at a point, increasing over a range, greatest value, least value | 80 |

New drills go in a new module, `t_drill2.py`, at the end of the `maths-drills` list in `gen.py`, so these keep their ids.
