{
// ---------- Mechanics ----------
const arrow = (x1, y1, x2, y2, t, tx, ty) => {
  const a = Math.atan2(y2 - y1, x2 - x1), h = (s) => `${(x2 - 9 * Math.cos(a + s)).toFixed(1)} ${(y2 - 9 * Math.sin(a + s)).toFixed(1)}`;
  return `<path d="M${x1} ${y1}L${x2} ${y2}M${h(0.45)}L${x2} ${y2}L${h(-0.45)}" stroke="#8a1f22" stroke-width="2" fill="none"/><text x="${tx}" y="${ty}">${t}</text>`;
};
const figure = (box, label, body) => `<svg viewBox="${box}" role="img" aria-label="${label}" style="display:block;width:100%;max-width:330px;margin:0 0 12px"><g fill="currentColor" font-size="14" font-family="serif">${body}</g></svg>`;
const slopeFig = figure('0 0 310 190', 'A block on a slope at angle theta',
  '<path d="M20 170H290L290 40Z" fill="none" stroke="currentColor" stroke-width="1.6"/><g transform="rotate(-25.7 165 100)"><rect x="143" y="70" width="44" height="30" fill="none" stroke="currentColor" stroke-width="1.6"/></g>' +
  '<path d="M72 170A52 52 0 0 0 67 147.500" fill="none" stroke="currentColor"/><text x="80" y="164" font-style="italic">θ</text>' + arrow(158, 87, 158, 150, 'mg', 164, 148));
const ladderFig = figure('0 0 310 270', 'A ladder leaning on a wall, with seven lettered arrows',
  '<path d="M20 230H250V20" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M110 230L250 60" stroke="currentColor" stroke-width="4" opacity=".55"/>' +
  arrow(110, 230, 110, 170, 'A', 94, 180) + arrow(110, 236, 165, 236, 'B', 170, 252) + arrow(180, 145, 180, 205, 'C', 186, 204) + arrow(250, 60, 192, 60, 'D', 186, 50) + arrow(110, 236, 55, 236, 'E', 42, 252) + arrow(256, 60, 256, 14, 'F', 264, 22) + arrow(256, 64, 256, 112, 'G', 264, 112));

CARDS.push(
{id: 'ma-units', name: 'Units in Mechanics', subj: 'maths', topic: 'Quantities and units', spec: 'Mech 6', tier: 4, start: 'Q',
  why: 'Everything goes into metres, seconds and kilograms before it goes into a formula.',
  Q: {cases: [
      {q: 'Change 72 km/h into m/s.', a: 20, n: [{v: 259.2, note: 'Divide by 3.6. A speed in m/s is a smaller number.'}, {v: 1.2, note: 'That is km per minute.'}], m: '$72 \\times 1000 \\div 3600$'},
      {q: 'Change 15 m/s into km/h.', a: 54, n: [{v: 4.17, note: 'Multiply by 3.6. A speed in km/h is a bigger number.'}], m: '$15 \\times 3600 \\div 1000$'},
      {q: 'A 400 g ball accelerates at 5 m/s². Find the resultant force in newtons.', a: 2, n: [{v: 2000, note: 'Change grams into kilograms.'}], m: '$0.4 \\times 5$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: 'What is 1 newton in base units?', o: ['$\\text{kg m s}^{-2}$', '$\\text{kg m s}^{-1}$', '$\\text{kg m}^2\\text{ s}^{-2}$', '$\\text{kg s}^{-2}$'], y: 'Force is mass times acceleration.'},
      {q: 'What is the unit of a moment?', o: ['$\\text{N m}$', '$\\text{N m}^{-1}$', '$\\text{N}$', '$\\text{N s}$'], y: 'Force times distance.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-displacement', name: 'Distance against displacement', subj: 'maths', topic: 'Kinematics', spec: 'Mech 7', tier: 3, start: 'Q',
  why: 'Displacement can cancel out and distance cannot. If the question says distance, look for a time when $v = 0$.',
  Q: {cases: [
      {q: 'A particle moves 8 m to the right and then 11 m to the left.', a: 19, b: -3, n: [{v: 3, note: 'It ends up on the left, so it is negative.'}, {v: 19, note: 'That is the distance. The displacement can cancel.'}], m: 'Distance: $8 + 11$. Displacement: $8 - 11$.'},
      {q: 'A particle moves 20 m to the right and then 6 m to the left.', a: 26, b: 14, n: [{v: 26, note: 'That is the distance. The displacement can cancel.'}], m: 'Distance: $20 + 6$. Displacement: $20 - 6$.'}],
    parts: [{kind: 'num', prompt: '{q} Right is positive.', label: 'Distance', unit: 'm', answer: '{a}', tol: 0}, {kind: 'num', label: 'Displacement', unit: 'm', answer: '{b}', tol: 0, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '$v = 3t^2 - 12t$ for $0 \\le t \\le 6$. How do you find the total distance?', o: ['Integrate from 0 to 4 and from 4 to 6, then add the sizes', 'Integrate from 0 to 6 in one go and then take the size', 'Integrate from 0 to 6 and then double your answer', 'Put $t = 6$ into $v$ and then multiply it by 6'], y: '$v = 0$ at $t = 4$, so it turns round there. One integral gives the displacement, which here is 0.'},
      {q: '$v = 2t + 5$ for $0 \\le t \\le 6$. How do you find the total distance?', o: ['Integrate from 0 to 6 in one go', 'Split the integral at $t = 2.5$', 'Differentiate and put in $t = 6$', 'Put $t = 6$ into $v$ and multiply by 6'], y: '$v$ is never 0 in this time, so it never turns round.'},
      {q: 'A particle goes once round a circle of radius 5 m in 10 s. What is its average velocity?', o: ['$0$ m/s', '$\\pi$ m/s', '$1$ m/s', '$0.5$ m/s'], y: 'It ends where it started, so its displacement is 0. Its average speed is $\\pi$ m/s.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-motiongraphs', name: 'Gradient and area on motion graphs', subj: 'maths', topic: 'Kinematics', spec: 'Mech 7', tier: 3, start: 'Q',
  why: 'The gradient differentiates and the area integrates, so it is the same chain of $s$, $v$, $a$ each time.',
  Q: [{kind: 'sort', prompt: 'What does each one give you?', bins: ['Displacement', 'Velocity', 'Acceleration', 'Nothing useful'], show: 5, items: [
      {text: 'Gradient of a displacement–time graph', bin: 1, why: '$\\frac{ds}{dt} = v$'}, {text: 'Gradient of a velocity–time graph', bin: 2, why: '$\\frac{dv}{dt} = a$'}, {text: 'Area under a velocity–time graph', bin: 0, why: '$\\int v\\,dt = s$'}, {text: 'Area under an acceleration–time graph', bin: 1, why: '$\\int a\\,dt$ is the change in velocity.'}, {text: 'Area under a displacement–time graph', bin: 3, why: 'It has units of metre seconds, and there is no use for it.'}]}],
  K: {cases: [
      {q: 'On a velocity–time graph, the line crosses the $t$-axis. What happens to the particle?', o: ['It changes direction', 'It returns to the start', 'It stops accelerating', 'It is at its greatest speed'], y: '$v$ goes from positive to negative. It is back at the start only when the areas cancel.'},
      {q: 'On a velocity–time graph, the line is flat at $v = 6$. What is the particle doing?', o: ['Moving at a constant velocity', 'Staying still, 6 m from the start', 'Accelerating at a constant rate', 'Slowing down until it stops'], y: 'Zero gradient means zero acceleration, not zero velocity.'},
      {q: 'On a displacement–time graph, the line is flat at $s = 6$. What is the particle doing?', o: ['Staying still', 'Moving at a constant velocity', 'Accelerating at a constant rate', 'Going back to where it started'], y: 'Zero gradient on this graph means zero velocity.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-suvatorcalc', name: 'Constant acceleration formulas or calculus', subj: 'maths', topic: 'Kinematics', spec: 'Mech 7', tier: 3, start: 'Q',
  why: 'Using the constant acceleration formulas when $a$ depends on $t$ scores 0, and it was in the 2021 and 2022 reports.',
  Q: {cases: [
      {q: '$v = 3t^2 - 4t$. Find the displacement when $t = 5$.', o: 1, y: '$a = 6t - 4$, which changes with $t$. Integrate $v$.'}, {q: 'A car brakes uniformly from 24 m/s to rest in 60 m.', o: 0, y: 'Uniformly means constant acceleration.'}, {q: 'A stone is thrown up at 14 m/s and moves freely under gravity.', o: 0, y: 'The acceleration is $g$ all the way.'}, {q: '$a = 6 - 2t$, and the particle starts from rest. Find $v$ when $t = 4$.', o: 1, y: '$a$ has a $t$ in it. Integrate it.'}, {q: '$\\mathbf v = (4 + 2t)\\mathbf i + (3 - 5t)\\mathbf j$. Find the acceleration.', o: 2, y: '$\\mathbf a = 2\\mathbf i - 5\\mathbf j$, which is constant. Differentiating is just as quick.'}],
    parts: [{kind: 'pick', fixed: true, prompt: '{q} Which method is allowed?', options: ['Constant acceleration formulas', 'Calculus only', 'Either'], answer: '{o}', why: '{y}'}]},
  K: {cases: [
      {q: 's = t^3 - 6t^2', w: 'the acceleration is zero', s: ['Differentiate twice, then set it equal to 0', 'Differentiate once, then set it equal to 0', 'Integrate twice, then set it equal to 0', 'Put $s = 0$ and then solve it to find $t$'], y: '$a = \\frac{d^2s}{dt^2} = 6t - 12$, so $t = 2$.'},
      {q: 'v = t^2 - 8t + 7', w: 'the velocity is least', s: ['Differentiate once, then set it equal to 0', 'Set $v = 0$ and take the smaller value of $t$', 'Integrate once, then set it equal to 0', 'Differentiate twice, then set it equal to 0'], y: 'The least $v$ is where $\\frac{dv}{dt} = a = 0$, at $t = 4$.'},
      {q: 'v = 12 - 3t^2', w: 'the displacement is greatest', s: ['Set $v = 0$ and then solve it to find $t$', 'Differentiate $v$ and set it equal to 0', 'Integrate $v$ and set it equal to 0', 'Put $t = 0$ and work out the value of $v$'], y: '$\\frac{ds}{dt} = v$, so the turning point of $s$ is where $v = 0$, at $t = 2$.'}],
    parts: [{kind: 'pick', prompt: '${q}$ for $t \\ge 0$. How do you find when {w}?', options: '{s}', answer: 0, why: '{y}'}]}
},
{id: 'ma-velocitywords', name: 'Direction words for a velocity vector', subj: 'maths', topic: 'Kinematics', spec: 'Mech 7', tier: 3, start: 'Q',
  why: 'In 2022 people used the position when the question was about the direction of motion. Direction always comes from the velocity.',
  Q: {cases: [
      {q: 'moving parallel to $\\mathbf i$', o: ['$q = 0$', '$p = 0$', '$p = q$', '$p = 0$ and $q = 0$'], y: 'No $\\mathbf j$ part is left. $p$ must not be 0 as well.'},
      {q: 'at rest', o: ['$p = 0$ and $q = 0$', '$p = 0$ or $q = 0$', '$p = q$', '$p + q = 0$'], y: 'Both must be 0 at the same time.'},
      {q: 'moving north-east', o: ['$p = q$, both positive', '$p = q$, any sign', '$p = -q$', '$p = 0$ and $q > 0$'], y: 'Equal but negative would be south-west.'},
      {q: 'moving due south', o: ['$p = 0$ and $q < 0$', '$p < 0$ and $q = 0$', '$p = 0$ and $q > 0$', '$p = 0$ and $q = 0$'], y: 'No east part, and the north part is negative.'},
      {q: 'moving parallel to $2\\mathbf i - 3\\mathbf j$', o: ['$\\dfrac pq = \\dfrac{2}{-3}$', '$p = 2$ and $q = -3$', '$\\dfrac pq = \\dfrac{-3}{2}$', '$2p = 3q$'], y: 'Parallel only fixes the ratio. $p = 2$ and $q = -3$ is just one of the answers, and setting them equal lost marks in 2022.'}],
    parts: [{kind: 'pick', prompt: '$\\mathbf v = p\\mathbf i + q\\mathbf j$, where $\\mathbf i$ is east and $\\mathbf j$ is north. The particle is {q}. What does that tell you?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {v: '(t^2 - 9)\\mathbf i + (t + 1)\\mathbf j', q: 'parallel to $\\mathbf j$', a: 3, n: [{v: 9, note: 'Square root it.'}], m: '$t^2 - 9 = 0$'},
      {v: '(3t - 2)\\mathbf i + (t + 8)\\mathbf j', q: 'north-east', a: 5, n: [{v: 0.6667, note: 'That is moving parallel to $\\mathbf j$.'}], m: '$3t - 2 = t + 8$, and both parts are 13, which is positive.'},
      {v: '(2t + 1)\\mathbf i + (t - 4)\\mathbf j', q: 'parallel to $3\\mathbf i - \\mathbf j$', a: 2.2, n: [{v: 1, note: 'That makes the $\\mathbf i$ part equal to 3. Only the ratio has to match.'}, {v: 3, note: 'That makes the $\\mathbf j$ part equal to $-1$. Only the ratio has to match.'}], m: '$2t + 1 = -3(t - 4)$, so $5t = 11$.'}],
    parts: [{kind: 'num', prompt: '$\\mathbf v = {v}$ for $t \\ge 0$. When is the particle moving {q}?', label: '$t =$', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-speedvector', name: 'Speed from a velocity vector', subj: 'maths', topic: 'Kinematics', spec: 'Mech 7', tier: 3, start: 'Q',
  why: 'Speed is a size, so the answer is one number. Leaving it as a vector loses the last mark.',
  Q: {cases: [
      {q: '(6\\mathbf i - 8\\mathbf j)', a: 10, n: [{v: -2, note: 'Use Pythagoras. Do not add the parts.'}, {v: 5.29, note: 'Square the $-8$ and it is positive.'}], m: '$\\sqrt{6^2 + 8^2}$'}, {q: '(-5\\mathbf i + 12\\mathbf j)', a: 13, n: [{v: 7, note: 'Use Pythagoras. Do not add the parts.'}, {v: 10.9, note: 'Square the $-5$ and it is positive.'}], m: '$\\sqrt{5^2 + 12^2}$'}],
    parts: [{kind: 'num', prompt: 'A particle has velocity ${q}$ m/s. Find its speed.', label: '', unit: 'm/s', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '\\mathbf r = (t^2 + 1)\\mathbf i + (3t)\\mathbf j', w: 'speed', t: 2, u: 'm/s', a: 5, n: [{v: 7.81, note: 'That is the distance from $O$. Differentiate first.'}], m: '$\\mathbf v = 2t\\mathbf i + 3\\mathbf j = 4\\mathbf i + 3\\mathbf j$'},
      {q: '\\mathbf v = (t^3)\\mathbf i + (5t)\\mathbf j', w: 'magnitude of the acceleration', t: 2, u: 'm/s²', a: 13, n: [{v: 12.8, note: 'That is the speed. Differentiate first.'}], m: '$\\mathbf a = 3t^2\\mathbf i + 5\\mathbf j = 12\\mathbf i + 5\\mathbf j$'},
      {q: '\\mathbf r = (4t)\\mathbf i + (t^2 - 7t)\\mathbf j', w: 'speed', t: 2, u: 'm/s', a: 5, n: [{v: 12.8, note: 'That is the distance from $O$. Differentiate first.'}], m: '$\\mathbf v = 4\\mathbf i + (2t - 7)\\mathbf j = 4\\mathbf i - 3\\mathbf j$'}],
    parts: [{kind: 'num', prompt: '${q}$. Find the {w} when $t = {t}$.', label: '', unit: '{u}', answer: '{a}', tol: 0.01, near: '{n}', model: '{m}'}]}
},
{id: 'ma-highest', name: 'At the highest point', subj: 'maths', topic: 'Projectiles', spec: 'Mech 7', tier: 3, start: 'Q',
  why: 'Only the vertical part of the velocity is 0 there. The ball is still moving.',
  Q: [{kind: 'multi', prompt: 'A ball is thrown at an angle to the horizontal. Tap everything that is true at its highest point.', need: 3, options: ['The vertical velocity is 0', 'The horizontal velocity is the same as at the start', 'The acceleration is $g$ downwards', 'The speed is 0', 'The acceleration is 0', 'The horizontal velocity is 0'], answers: [0, 1, 2], why: 'Gravity never switches off, and nothing acts sideways.'}],
  K: {cases: [
      {q: 'A ball is thrown at 20 m/s at 60° above the horizontal. Find its speed at the highest point.', a: 10, u: 'm/s', n: [{v: 0, note: 'Only the vertical part is 0.'}, {v: 17.3, note: 'That is the vertical part at the start.'}], m: '$20\\cos 60°$'},
      {q: 'A ball is thrown with velocity $(7\\mathbf i + 24\\mathbf j)$ m/s, with $\\mathbf j$ upwards. Find its least speed in the air.', a: 7, u: 'm/s', n: [{v: 0, note: 'It is always moving sideways.'}, {v: 25, note: 'That is the starting speed.'}], m: 'The least speed is at the top, where only $7\\mathbf i$ is left.'},
      {q: 'A ball is thrown over level ground and takes 1.4 s to reach its highest point. How long until it lands at the same level?', a: 2.8, u: 's', n: [{v: 1.4, note: 'That is only the way up.'}], m: 'The way down takes as long as the way up.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', unit: '{u}', answer: '{a}', tol: 0.01, near: '{n}', model: '{m}'}]}
},
{id: 'ma-projassume', name: 'Assumptions for a projectile', subj: 'maths', topic: 'Projectiles', spec: 'Mech 7', tier: 3, start: 'Q',
  why: 'State a limitation of the model is an easy mark that people lose by adding a wrong one. An extra wrong answer cancels a right one.',
  Q: [{kind: 'type', prompt: 'A golf ball is modelled as a particle moving freely under gravity. State two things this ignores.', need: 2, points: [
      {text: 'Air resistance', ways: [[['air resistance', 'drag', 'resistance']]]},
      {text: 'The spin of the ball', ways: [[['spin*', 'rotat*']]]},
      {text: 'The size of the ball', ways: [[['size', 'dimension*', 'shape', 'radius', 'diameter']]]},
      {text: 'The effect of wind', ways: [[['wind']]]}], model: 'It ignores air resistance and the spin of the ball.'}],
  K: {cases: [
      {q: 'Which is a valid limitation of the usual projectile model?', o: ['It does not include air resistance', 'It does not include the mass of the ball', 'It does not include the weight of the ball', 'It does not include the horizontal force'], y: 'The mass cancels, so it changes nothing without air resistance. The weight is already there, as $g$.'},
      {q: 'The model says a ball was thrown at $U$ m/s to go 40 m. With air resistance, it needs speed $V$ to go 40 m at the same angle. How do they compare?', o: ['$V > U$', '$V < U$', '$V = U$', 'You cannot tell'], y: 'Air resistance slows it down, so it has to start faster to get as far.'},
      {q: 'How could the model be improved, apart from air resistance?', o: ['Use a more accurate value of $g$', 'Use a more accurate mass for the ball', 'Use a heavier ball for the throw', 'Use metres in place of centimetres'], y: 'This scored in the 2021 and 2022 papers. So did including the spin or the size of the ball.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-modelwords', name: 'What the modelling words let you say', subj: 'maths', topic: 'Forces and Newton’s laws', spec: 'Mech 8', tier: 3, start: 'Q',
  why: '“How have you used the fact that the string is inextensible?” is a mark. Say what it does in the equations.',
  Q: [{kind: 'sort', prompt: 'What does each word let you say?', bins: ['Same tension', 'Same acceleration', 'No friction', 'Weight at one point'], show: 6, items: [
      {text: 'The string is inextensible', bin: 1, why: 'It cannot stretch, so both ends move together.'}, {text: 'The string is light', bin: 0, why: 'With no mass, the tension is the same all along it.'}, {text: 'The pulley is smooth', bin: 0, why: 'The tension is the same on both sides of it.'}, {text: 'The surface is smooth', bin: 2, why: 'There is no friction along it.'}, {text: 'The rod is uniform', bin: 3, why: 'Its weight acts at the middle.'}, {text: 'The box is a particle', bin: 3, why: 'All its forces act at one point, so it cannot turn.'}]}],
  K: {cases: [
      {q: 'A plank is modelled as a rod. What does that let you assume?', o: ['It does not bend and has no thickness', 'It has no weight, so you can leave it out', 'Its weight acts at the middle of its length', 'It has no friction with its supports'], y: 'Rod means one straight line that stays rigid. Light and uniform are separate words.'},
      {q: 'A string passes over a pulley that is not smooth. What changes?', o: ['The tension is different on each side', 'The acceleration is different on each side', 'The string begins to stretch as it moves', 'The weight of each particle is different'], y: 'Friction at the pulley takes some of the pull. The accelerations still match, because the string does not stretch.'},
      {q: 'A string is not light. What changes?', o: ['The tension is not the same all the way along', 'The string stretches, so accelerations differ', 'The pulley can no longer be a smooth one', 'The string goes slack when it starts to move'], y: 'Each piece of the string has weight to be moved as well.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-missingforce', name: 'Find the missing force', subj: 'maths', topic: 'Forces and Newton’s laws', spec: 'Mech 8', tier: 3, start: 'Q',
  why: 'A missing force makes the whole equation wrong. A made-up one, or $T = mg$ when it is accelerating, does the same.',
  Q: {cases: [
      {l: ['A 5 kg box is pulled along rough ground by a horizontal force of 40 N', 'R = 5g', 'F = μR', '40 = 5a'], w: 3, f: 'Friction is missing: $40 - F = 5a$.'},
      {l: ['A 3 kg ball hangs from a string and accelerates upwards at 2 m/s²', 'The forces are the tension T and the weight 3g', 'It is hanging, so T = 3g', 'T = 29.4 N'], w: 2, f: 'It is accelerating, so $T - 3g = 3 \\times 2$ and $T = 35.4$ N.'},
      {l: ['A 4 kg box is pulled along rough ground by a rope at 30° above the ground, with tension 20 N', 'Horizontal: 20 cos 30° − F = 4a', 'Vertical: R = 4g', 'F = μR'], w: 2, f: 'The rope pulls up as well: $R + 20\\sin 30° = 4g$.'},
      {l: ['A ball of mass m has been thrown and is moving upwards', 'The forces are the throwing force up and the weight mg down', 'Resultant force = ma', 'Find a'], w: 1, f: 'Once it leaves the hand there is no throwing force. The only force is $mg$ down, so $a = g$ downwards.'}],
    parts: [{kind: 'spot', prompt: 'Tap the line with the mistake.', lines: '{l}', wrong: '{w}', fix: '{f}'}]}
},
{id: 'ma-slope', name: 'Sine or cosine on a slope', subj: 'maths', topic: 'Forces and Newton’s laws', spec: 'Mech 8', tier: 3, start: 'Q',
  why: 'Swap these and every later line is wrong. Check it with $\\theta = 0$: on flat ground nothing pulls you along.',
  Q: {cases: [
      {q: 'down the slope', o: ['$mg\\sin\\theta$', '$mg\\cos\\theta$', '$mg\\tan\\theta$', '$mg$'], y: 'When $\\theta = 0$ this has to be 0, and $\\sin 0 = 0$.'},
      {q: 'at right angles to the slope', o: ['$mg\\cos\\theta$', '$mg\\sin\\theta$', '$mg\\tan\\theta$', '$mg$'], y: 'When $\\theta = 0$ this has to be all of $mg$, and $\\cos 0 = 1$.'}],
    parts: [{kind: 'pick', prompt: slopeFig + 'What is the part of the weight that acts {q}?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'A block is released from rest on a smooth slope at angle $\\theta$. What is its acceleration?', o: ['$g\\sin\\theta$', '$g\\cos\\theta$', '$mg\\sin\\theta$', '$g$'], y: '$mg\\sin\\theta = ma$, and the mass cancels.'},
      {q: 'A block is on a slope at angle $\\theta$, and a force $P$ pushes it horizontally into the slope. What is the normal reaction?', o: ['$mg\\cos\\theta + P\\sin\\theta$', '$mg\\cos\\theta$', '$mg\\cos\\theta + P\\cos\\theta$', '$mg\\cos\\theta - P\\sin\\theta$'], y: 'The push has a part into the slope as well, so $R$ is bigger.'},
      {q: 'A block slides down a rough slope at angle $\\theta$. Which equation is right?', o: ['$mg\\sin\\theta - \\mu mg\\cos\\theta = ma$', '$mg\\cos\\theta - \\mu mg\\sin\\theta = ma$', '$mg\\sin\\theta + \\mu mg\\cos\\theta = ma$', '$mg\\sin\\theta - \\mu mg = ma$'], y: '$R = mg\\cos\\theta$, and friction acts up the slope because it is sliding down.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-gaccuracy', name: 'Accuracy when g is 9.8', subj: 'maths', topic: 'Forces and Newton’s laws', spec: 'Mech 8', tier: 3, start: 'Q',
  why: '9.8 has 2 significant figures, so your answer cannot be better than 3. It costs one mark, once a question, every year.',
  Q: [{kind: 'multi', prompt: 'You used $g = 9.8$ and your calculator shows 14.2857. Tap every answer that gets the accuracy mark.', need: 2, options: ['14', '14.3', '14.29', '$\\dfrac{100}{7}$', '14.286'], answers: [0, 1], why: 'With 9.8 in it, only 2 or 3 significant figures are allowed. An exact fraction claims too much as well.'}],
  K: {cases: [
      {q: 'You used $g = 9.8$ and got $\\sqrt{39.2}$. What do you write?', o: ['6.3 or 6.26', '$\\sqrt{39.2}$', '6.261', '6'], y: '2 or 3 significant figures.'},
      {q: 'The question says to use $g = 10$, and you get 12.5. What do you write?', o: ['13 or 12.5', '12.50', '12.500', '10 only'], y: 'When you use a value of $g$, 2 significant figures is always fair. 12.5 is fine too, but adding noughts claims too much.'},
      {q: 'You get $a = \\frac{2g}{7}$ and the question asks for it in terms of $g$. What do you write?', o: ['$\\dfrac{2g}{7}$', '2.8', '2.80', '$0.286g$'], y: 'No 9.8 has gone in, so leave it exact.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-onebody', name: 'One body or two', subj: 'maths', topic: 'Connected particles', spec: 'Mech 8', tier: 3, start: 'Q',
  why: 'Treat them as one to get $a$, because the tension cancels. Then look at one of them alone to get the tension.',
  Q: {cases: [
      {q: 'A car tows a trailer along a straight road. You want the acceleration.', o: ['Car and trailer as one body', 'The car on its own', 'The trailer on its own', 'The tow bar on its own'], y: 'The tension is inside the system, so it cancels.'},
      {q: 'A car tows a trailer along a straight road. You know the acceleration and want the tension in the tow bar.', o: ['The trailer on its own', 'Car and trailer as one body', 'The tow bar on its own', 'Neither of them'], y: 'The trailer has fewer forces on it than the car, so it is quicker.'},
      {q: 'Two particles hang over a smooth pulley. You want the acceleration.', o: ['One equation for each particle', 'Both as one body, with force $3g + 5g$', 'The heavier particle on its own', 'The pulley on its own'], y: 'They move in different directions, so write one each and add them to lose $T$.'}],
    parts: [{kind: 'pick', prompt: '{q} What do you apply $F = ma$ to first?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'A 1200 kg car tows a 400 kg trailer. The driving force is 4000 N, and the resistances are 500 N on the car and 300 N on the trailer.', a: 2, b: 1100, n: [{v: 800, note: 'Add the 300 N resistance: $T - 300 = 400 \\times 2$.'}, {v: 500, note: 'The tension pulls the trailer forwards: $T - 300 = 400 \\times 2$.'}], m: '$4000 - 800 = 1600a$, then $T - 300 = 400 \\times 2$.'},
      {q: 'A 1000 kg car tows a 600 kg trailer. The driving force is 3000 N, and the resistances are 400 N on the car and 200 N on the trailer.', a: 1.5, b: 1100, n: [{v: 900, note: 'Add the 200 N resistance: $T - 200 = 600 \\times 1.5$.'}], m: '$3000 - 600 = 1600a$, then $T - 200 = 600 \\times 1.5$.'}],
    parts: [{kind: 'num', prompt: '{q} Find the acceleration and the tension in the tow bar.', label: 'Acceleration', unit: 'm/s²', answer: '{a}', tol: 0.001}, {kind: 'num', label: 'Tension', unit: 'N', answer: '{b}', tol: 0.5, near: '{n}', model: '{m}'}]}
},
{id: 'ma-slack', name: 'After the string goes slack', subj: 'maths', topic: 'Connected particles', spec: 'Mech 8', tier: 3, start: 'Q',
  why: 'The motion splits in two. The speed carries over from the first part and the acceleration does not.',
  Q: {cases: [
      {q: 'Two particles hang over a smooth pulley. The heavier one hits the ground and stays there. What does the lighter one do next?', o: ['Keeps going up, with acceleration $g$ downwards', 'Stops straight away, because the string is slack', 'Keeps going up, with the same acceleration as before', 'Falls at once, with acceleration $g$ downwards'], y: 'The tension is 0, so only its weight acts. It still has the speed it had.'},
      {q: 'A particle on a smooth table is joined over a pulley to one that hangs. The hanging one lands. What does the one on the table do next?', o: ['Moves at a constant speed until it reaches the pulley', 'Stops straight away, because the string is slack', 'Keeps accelerating at the same rate as it did before', 'Slows down with acceleration $g$ until it stops'], y: 'No tension and no friction, so there is no resultant force.'},
      {q: 'A particle on a rough table is joined over a pulley to one that hangs. The hanging one lands. What does the one on the table do next?', o: ['Slows down, with acceleration $\\mu g$ backwards', 'Slows down, with acceleration $g$ backwards', 'Moves at a constant speed to the pulley', 'Stops straight away, as the string is slack'], y: 'Friction is the only force along the table: $-\\mu mg = ma$.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'The heavier particle lands when both are moving at 2.8 m/s. How much further does the lighter one rise? Use $g = 9.8$.', u: 'm', a: 0.4, n: [{v: 0.8, note: 'It is $v^2 = u^2 + 2as$, so divide by $2g$.'}], m: '$0 = 2.8^2 - 2 \\times 9.8 \\times s$'},
      {q: 'The heavier particle lands when both are moving at 4.9 m/s and stays there. How long until the string is tight again? Use $g = 9.8$.', u: 's', a: 1, n: [{v: 0.5, note: 'That is only the way up. It has to come back down as well.'}], m: '0.5 s up and 0.5 s back down.'}],
    parts: [{kind: 'num', prompt: 'Two particles hang over a smooth pulley. {q}', label: '', unit: '{u}', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-friction', name: 'When friction is μR', subj: 'maths', topic: 'Friction', spec: 'Mech 8', tier: 3, start: 'Q',
  why: 'In 2021 and 2022 people used $\\mu R$ for something that was not about to slip. That is only the most it can be.',
  Q: {cases: [
      {q: 'is sliding along rough ground', o: 0, y: 'Moving, so friction is at its greatest.'}, {q: 'is on the point of slipping', o: 0, y: 'Limiting, so friction is at its greatest.'}, {q: 'is at rest on rough ground, and is not about to move', o: 1, y: 'Friction is only as big as it needs to be to keep it still.'}, {q: 'is in limiting equilibrium on a rough slope', o: 0, y: 'Limiting is the word that means about to slip.'}, {q: 'is resting on a rough slope, and nothing says it is about to slip', o: 1, y: 'Find $F$ by resolving. All you know is $F \\le \\mu R$.'}],
    parts: [{kind: 'pick', fixed: true, prompt: 'A box {q}. What do you know about the friction, $F$?', options: ['$F = \\mu R$', '$F \\le \\mu R$ only'], answer: '{o}', why: '{y}'}]},
  K: {cases: [
      {p: 10, a: 10, n: [{v: 19.6, note: 'That is the most it could be. The box is not moving, so it only matches the push.'}], m: 'The most it can be is $0.4 \\times 5 \\times 9.8 = 19.6$. The push is smaller, so the box stays still and $F = 10$.'},
      {p: 15, a: 15, n: [{v: 19.6, note: 'That is the most it could be. The box is not moving, so it only matches the push.'}], m: 'The most it can be is $0.4 \\times 5 \\times 9.8 = 19.6$. The push is smaller, so the box stays still and $F = 15$.'},
      {p: 25, a: 19.6, n: [{v: 25, note: 'Friction cannot be that big here. Find $\\mu R$.'}], m: 'The most it can be is $0.4 \\times 5 \\times 9.8 = 19.6$. The push is bigger, so the box slides and $F = 19.6$.'}],
    parts: [{kind: 'num', prompt: 'A 5 kg box is at rest on rough ground with $\\mu = 0.4$. It is then pushed with a horizontal force of {p} N. Find the friction. Use $g = 9.8$.', label: '$F =$', unit: 'N', answer: '{a}', tol: 0.05, near: '{n}', model: '{m}'}]}
},
{id: 'ma-frictionway', name: 'Which way friction acts', subj: 'maths', topic: 'Friction', spec: 'Mech 8', tier: 3, start: 'Q',
  why: 'Against the way it slides, or the way it would slide if there were no friction. The wrong way changes a sign in every equation after it.',
  Q: {cases: [
      {q: 'A block has been pushed and is sliding up a rough slope.', o: ['Down the slope', 'Up the slope', 'There is none', 'Straight down'], y: 'It is moving up, so friction acts down.'},
      {q: 'The same block stops, and then slides back down.', o: ['Up the slope', 'Down the slope', 'There is none', 'Straight up'], y: 'It is moving down now, so friction has turned round.'},
      {q: 'A block is held by a force up the slope that is only just enough to stop it slipping down.', o: ['Up the slope', 'Down the slope', 'There is none', 'Straight up'], y: 'It is about to slide down, so friction helps hold it.'},
      {q: 'A force up the slope is as big as it can be without the block moving.', o: ['Down the slope', 'Up the slope', 'There is none', 'Straight down'], y: 'It is about to slide up, so friction acts down.'}],
    parts: [{kind: 'pick', prompt: '{q} Which way does friction act on it?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'The foot of a ladder is on rough ground, and its top is against a smooth wall. Which way does friction act on the foot?', o: ['Towards the wall', 'Away from the wall', 'Up the ladder', 'There is none'], y: 'The foot would slide away from the wall. It also has to balance the push from the wall, which is the only other horizontal force.'},
      {q: 'A box is on the back of a lorry that is speeding up, and it does not slip. Which way does friction act on the box?', o: ['Forwards', 'Backwards', 'Downwards', 'There is none'], y: 'The box speeds up as well, and friction is the only force that can push it forwards.'},
      {q: 'A block slides up a rough slope and stops for a moment. When does it stay there?', o: ['If $mg\\sin\\theta \\le \\mu mg\\cos\\theta$', 'If $mg\\sin\\theta \\ge \\mu mg\\cos\\theta$', 'If $mg\\cos\\theta \\le \\mu mg\\sin\\theta$', 'Always, because the slope is rough'], y: 'Friction can only hold it if $\\mu R$ is at least as big as the pull down the slope. That is $\\mu \\ge \\tan\\theta$.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-tilt', name: 'When a rod is about to tilt', subj: 'maths', topic: 'Moments', spec: 'Mech 9', tier: 3, start: 'Q',
  why: 'This one fact finishes most rod questions: the support it is leaving has a reaction of 0.',
  Q: {cases: [
      {q: 'A rod rests on supports at $C$ and $D$. It is about to tilt about $D$.', o: ['The reaction at $C$ is 0', 'The reaction at $D$ is 0', 'The reactions at $C$ and $D$ are equal', 'The weight of the rod is 0'], y: 'It is lifting off $C$ and turning about $D$.'},
      {q: 'A rod hangs from two vertical ropes at $P$ and $Q$. It is about to tilt about $P$.', o: ['The tension at $Q$ is 0', 'The tension at $P$ is 0', 'The tensions at $P$ and $Q$ are equal', 'The tension at $P$ is the rod’s weight only'], y: 'The rope at $Q$ is about to go slack.'}],
    parts: [{kind: 'pick', prompt: '{q} What does that tell you?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'A uniform rod $AB$ of mass 12 kg is 6 m long. It rests on supports at $A$ and at $D$, where $DB = 1$ m. A mass of $M$ kg is hung from $B$, and the rod is about to tilt.', a: 24, n: [{v: 12, note: 'Take moments about $D$. The middle of the rod is 2 m from it.'}, {v: 6, note: 'The middle is 2 m from $D$ and $B$ is 1 m, so the mass is bigger.'}], m: 'The reaction at $A$ is 0. About $D$: $12g \\times 2 = Mg \\times 1$.'},
      {q: 'A uniform rod $AB$ of mass 20 kg is 8 m long. It rests on supports at $C$ and at $B$, where $AC = 2$ m. A mass of $M$ kg is hung from $A$, and the rod is about to tilt.', a: 20, n: [{v: 40, note: 'Take moments about $C$. The middle is 2 m from it, and not 4 m.'}], m: 'The reaction at $B$ is 0. About $C$: $Mg \\times 2 = 20g \\times 2$.'}],
    parts: [{kind: 'num', prompt: '{q} Find $M$.', label: '$M =$', answer: '{a}', tol: 0.01, near: '{n}', model: '{m}'}]}
},
{id: 'ma-momentpoint', name: 'The best point for moments', subj: 'maths', topic: 'Moments', spec: 'Mech 9', tier: 3, start: 'Q',
  why: 'Any point works. The best one has the most forces you do not know going through it, so they drop out.',
  Q: {cases: [
      {q: 'A ladder has its foot $A$ on rough ground and its top $B$ against a smooth wall. You want the reaction at the wall.', o: ['$A$', '$B$', 'The middle', 'Where the wall meets the ground'], y: 'The friction and the reaction from the ground both go through $A$.'},
      {q: 'A rod rests on supports at $C$ and $D$. You want the reaction at $D$.', o: ['$C$', '$D$', 'The middle of the rod', 'The left end'], y: 'The reaction at $C$ goes through $C$, so it drops out.'},
      {q: 'A rod is hinged to a wall at $A$ and held level by a string at $B$. You want the tension.', o: ['$A$', '$B$', 'The middle of the rod', 'Where the string meets the wall'], y: 'You do not know the size or the direction of the force at the hinge, and both drop out at $A$.'}],
    parts: [{kind: 'pick', prompt: '{q} Which point do you take moments about?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'Moments about the foot of a ladder of length $2a$ and weight $W$, at angle $\\theta$ to the ground. What is the moment of the weight?', o: ['$Wa\\cos\\theta$', '$Wa\\sin\\theta$', '$2Wa\\cos\\theta$', '$Wa$'], y: 'You want the distance across to the line of the weight, which is $a\\cos\\theta$.'},
      {q: 'The same ladder leans on a smooth wall with reaction $S$. What is the moment of $S$ about the foot?', o: ['$2aS\\sin\\theta$', '$2aS\\cos\\theta$', '$aS\\sin\\theta$', '$2aS$'], y: '$S$ is horizontal, so you want the height of the top, which is $2a\\sin\\theta$.'},
      {q: 'A level rod $AB$ has length 3 m. A string at $B$ has tension $T$ at 40° to the rod. What is the moment of $T$ about $A$?', o: ['$3T\\sin 40°$', '$3T\\cos 40°$', '$3T$', '$3T\\tan 40°$'], y: 'Only the part of $T$ at right angles to the rod turns it.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-ladder', name: 'The forces on a ladder', subj: 'maths', topic: 'Moments', spec: 'Mech 9', tier: 3, start: 'Q',
  why: 'Get the diagram right and the rest is three equations. An extra force or one pointing the wrong way spoils all of them.',
  Q: [{kind: 'multi', prompt: ladderFig + 'The ground is rough and the wall is smooth. Tap every arrow that is a force on the ladder.', need: 4, fixed: true, options: ['A', 'B', 'C', 'D', 'E', 'F', 'G'], answers: [0, 1, 2, 3], why: 'A is the reaction from the ground, B is friction, C is the weight and D is the reaction from the wall. A smooth wall gives no friction, so there is no F or G.'}],
  K: {cases: [
      {q: 'The wall is now rough as well, and the ladder is about to slip down. Which arrow do you add?', o: ['F', 'G', 'E', 'None'], y: 'The top would slide down, so friction from the wall acts up.'},
      {q: 'The ground is rough and the wall is smooth. Which two arrows must be the same size?', o: ['B and D', 'A and D', 'B and C', 'C and D'], y: 'They are the only horizontal forces, and the ladder is at rest.'},
      {q: 'The ground is rough and the wall is smooth. A person then stands on the ladder. Which of these stays true?', o: ['A is the two weights added together', 'A is the weight of the ladder on its own', 'D is the weight of the person on their own', 'B is the two weights added together'], y: 'A is the only force upwards. B still equals D, and both get bigger.'}],
    parts: [{kind: 'pick', prompt: ladderFig + '{q}', options: '{o}', answer: 0, why: '{y}'}]}
}
);

}
