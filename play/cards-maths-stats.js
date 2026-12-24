{
// ---------- Statistics ----------
// whole-sentence patterns, for answers where one "not" or a swapped name turns a right answer into a wrong one
const NO = "(\\bnot\\b|n't|\\bno\\b|insufficient|\\blittle\\b)";
const IS = `^(?!.*${NO})(?=.*(evidence|suggest))`, ISNT = `^(?=.*${NO})(?=.*(evidence|suggest))`;
const NEEDS = `^(?!.*${NO}).*(need|requir|yes|must)`, RANDOM = `^(?!.*(${NO}|non-?)).*random`;
// `win` has the smaller value: "win is lower", "lower for win", "lose is higher" or "higher for lose"
const lessFor = (win, lose, low, high) => [`${win}[^.]*?${low}`, `${low}[^.]{0,40}\\b(for|in|at|on|with) ${win}`, `${lose}[^.]*?${high}`, `${high}[^.]{0,40}\\b(for|in|at|on|with) ${lose}`];
const both = (need, list) => list.map(r => `^(?=.*${need}).*(${r})`);
const STEADY = '((more )?(?<!less )(consistent|predictable|reliable)|less (varied|variable|spread))', SHAKY = '(less (consistent|predictable|reliable)|(more |greater )(varied|variable|spread|variation))';
CARDS.push(
{id: 'ma-samplename', name: 'Naming the sampling method', subj: 'maths', topic: 'Sampling', spec: 'Stats 1', tier: 3, start: 'Q',
  why: 'Asked by name, and then for one advantage or disadvantage. In 2021 people thought quota sampling needs a sampling frame.',
  Q: {cases: [
      {q: 'Every member is numbered, and 30 numbers are picked by a random number generator.', o: ['Simple random', 'Systematic', 'Stratified', 'Quota'], y: 'Every possible sample of 30 is equally likely.'},
      {q: 'A list is used. The first person is picked at random from the first 12, then every 12th person after that.', o: ['Systematic', 'Simple random', 'Stratified', 'Opportunity'], y: 'A random start, then fixed gaps.'},
      {q: 'A school picks students at random from each year, in proportion to the size of the year.', o: ['Stratified', 'Quota', 'Systematic', 'Simple random'], y: 'Groups in proportion, and picked at random inside each group.'},
      {q: 'An interviewer stops shoppers until they have spoken to 20 men and 20 women.', o: ['Quota', 'Stratified', 'Opportunity', 'Systematic'], y: 'There are groups to fill, but the people are not picked at random.'},
      {q: 'A student asks the first 25 people who walk into the canteen.', o: ['Opportunity', 'Quota', 'Systematic', 'Simple random'], y: 'Whoever is there at the time, with no groups to fill.'}],
    parts: [{kind: 'pick', prompt: '{q} Which method is this?', options: '{o}', answer: 0, why: '{y}'}]},
  K: [{kind: 'multi', prompt: 'Which of these methods need a sampling frame? Tap every one.', need: 3, options: ['Simple random', 'Systematic', 'Stratified', 'Quota', 'Opportunity'], answers: [0, 1, 2], why: 'A sampling frame is a list of everyone. You need it to pick at random, and quota and opportunity do not pick at random.'}]
},
{id: 'ma-stratsteps', name: 'Taking a stratified sample', subj: 'maths', topic: 'Sampling', spec: 'Stats 1', tier: 3, start: 'Q',
  why: 'Describe how to take the sample is worth 3 marks, and the random part inside each group is the one people leave out.',
  Q: [{kind: 'order', prompt: 'Put the steps for a stratified sample in order.', steps: ['Split the population into groups', 'Work out how many to take from each group, in proportion to its size', 'Number the members of each group', 'Use random numbers to pick that many from each group']}],
  K: {cases: [
      {q: 'A school has 600 students, and 90 of them are in Year 12. A stratified sample of 40 is taken.', w: 'Year 12', a: 6, n: [{v: 15, note: 'That is the percentage. Take 15% of 40.'}], m: '$\\frac{90}{600} \\times 40$'},
      {q: 'A club has 48 juniors and 112 seniors. A stratified sample of 20 is taken.', w: 'the juniors', a: 6, n: [{v: 8.57, note: 'The total is $48 + 112$, not 112.'}, {v: 14, note: 'That is the seniors.'}], m: '$\\frac{48}{160} \\times 20$'},
      {q: 'A firm has 250 staff, and 80 of them work nights. A stratified sample of 25 is taken.', w: 'the night staff', a: 8, n: [{v: 32, note: 'That is the percentage. Take 32% of 25.'}], m: '$\\frac{80}{250} \\times 25$'}],
    parts: [{kind: 'num', prompt: '{q} How many are taken from {w}?', label: '', answer: '{a}', tol: 0.01, near: '{n}', model: '{m}'}]}
},
{id: 'ma-syssteps', name: 'Taking a systematic sample', subj: 'maths', topic: 'Sampling', spec: 'Stats 1', tier: 3, start: 'Q',
  why: 'The random start is a mark. Always starting at the first person is not random.',
  Q: [{kind: 'order', prompt: 'You want a systematic sample of 40 from 600 people. Put the steps in order.', steps: ['Number the people from 1 to 600', 'Work out the gap, $600 \\div 40 = 15$', 'Pick a random starting number from 1 to 15', 'Take every 15th person after that']}],
  K: {cases: [
      {q: 'A systematic sample of 25 is taken from 300 people.', a: 12, w: 'gap', n: [{v: 25, note: 'That is the sample size.'}], m: '$300 \\div 25$'},
      {q: 'A systematic sample of 50 is taken from 400 people. The start is random.', a: 8, w: 'largest number the first person can have', n: [{v: 50, note: 'That is the sample size. The start is somewhere in the first gap.'}, {v: 400, note: 'The start is somewhere in the first gap.'}], m: 'The gap is $400 \\div 50 = 8$, so the start is from 1 to 8.'},
      {q: 'A systematic sample of 20 is taken from 180 people, starting with person 4.', a: 13, w: 'number of the second person picked', n: [{v: 24, note: 'The gap is $180 \\div 20$, not 20.'}, {v: 9, note: 'That is the gap. Add it to 4.'}], m: 'The gap is $180 \\div 20 = 9$, and $4 + 9 = 13$.'}],
    parts: [{kind: 'num', prompt: '{q} What is the {w}?', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-quotastrat', name: 'Quota against stratified', subj: 'maths', topic: 'Sampling', spec: 'Stats 1', tier: 3, start: 'J',
  why: 'Both use groups, so they get mixed up. The difference is how people are chosen inside a group.',
  J: [{kind: 'sort', prompt: 'Is it true of quota sampling or stratified sampling?', bins: ['Quota', 'Stratified'], show: 5, items: [
      {text: 'People in each group are picked at random', bin: 1, why: 'Random inside each group is the point of it.'},
      {text: 'An interviewer chooses who to ask', bin: 0, why: 'This is where the bias comes from.'},
      {text: 'You need a list of the whole population', bin: 1, why: 'You cannot pick at random without a sampling frame.'},
      {text: 'It works when there is no sampling frame', bin: 0, why: 'You only need to fill the groups.'},
      {text: 'People who refuse are just replaced by someone else', bin: 0, why: 'The interviewer moves on until the group is full.'},
      {text: 'Numbers from each group must be in proportion', bin: 1, why: 'So that the sample looks like the population.'}]}],
  Q: [{kind: 'compare', prompt: 'Compare the two methods.', cols: ['Quota', 'Stratified'], rows: [
      {label: 'How people are chosen in each group', cells: [{text: 'By the interviewer', ways: [[['interviewer', 'not random*', 'non random*', 'whoever', 'opportunity', 'convenience', 'non-random*']]]}, {text: 'At random', re: [RANDOM]}]},
      {label: 'Sampling frame', cells: [{text: 'Not needed', ways: [[['not', 'no', "doesn't", "isn't", 'without', 'none']]]}, {text: 'Needed', re: [NEEDS]}]}]}]
},
{id: 'ma-census', name: 'Census against sample', subj: 'maths', topic: 'Sampling', spec: 'Stats 1', tier: 3, start: 'Q',
  why: 'Give one reason for using a sample is a mark. Testing to destruction is the reason that shows up in context.',
  Q: [{kind: 'compare', prompt: 'Compare a census with a sample.', cols: ['Census', 'Sample'], rows: [
      {label: 'Who is asked', cells: [{text: 'Every member of the population', ways: [[['every*', 'all', 'whole', 'entire']]]}, {text: 'Part of the population', ways: [[['part', 'some', 'subset', 'selection', 'few', 'fraction', 'portion', 'section']]]}]},
      {label: 'Advantage', cells: [{text: 'Completely accurate', ways: [[['accura*', 'exact', 'true', 'precise', 'no bias', 'reliable', 'representative']]]}, {text: 'Quicker and cheaper', ways: [[['quick*', 'cheap*', 'fast*', 'less time', 'easier', 'less data', 'less expensive']]]}]}]}],
  K: {cases: [
      {q: 'A factory wants to know how long its light bulbs last.', o: ['Testing uses the bulbs up, so a census would leave none to sell', 'A sample would give the exact mean life of every bulb', 'A census would be biased, because all the bulbs are the same', 'A sample does not need the bulbs to be tested at all'], y: 'Testing to destruction is the standard reason.'},
      {q: 'A council wants the views of the 90 000 people who live in a town.', o: ['A census would take too long and cost too much', 'A census would leave some of the people out', 'A sample is certain to match the whole town', 'A sample removes the need for a questionnaire'], y: 'A sample can still get it wrong. It is used because it is practical.'}],
    parts: [{kind: 'pick', prompt: '{q} Why use a sample and not a census?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-ldsplaces', name: 'Places and dates in the large data set', subj: 'maths', topic: 'The large data set', spec: 'Stats 2', tier: 3, start: 'Q',
  why: 'In 2022 people put Leuchars in the south. In 2023 the mark was for knowing it only covers May to October.',
  Q: [{kind: 'sort', prompt: 'Where are these weather stations?', bins: ['UK', 'Overseas'], show: 8, items: [
      {text: 'Camborne', bin: 0, why: 'Cornwall, the furthest south-west.'}, {text: 'Heathrow', bin: 0, why: 'London, and inland.'}, {text: 'Hurn', bin: 0, why: 'On the south coast, near Bournemouth.'}, {text: 'Leeming', bin: 0, why: 'North Yorkshire, and inland.'}, {text: 'Leuchars', bin: 0, why: 'On the east coast of Scotland, the furthest north.'},
      {text: 'Beijing', bin: 1, why: 'China, in the northern hemisphere.'}, {text: 'Jacksonville', bin: 1, why: 'Florida, in the northern hemisphere.'}, {text: 'Perth', bin: 1, why: 'Australia. May to October is its winter.'}]}],
  K: {cases: [
      {q: 'Which UK station is furthest north?', o: ['Leuchars', 'Leeming', 'Hurn', 'Camborne'], y: 'It is in Scotland. From north to south: Leuchars, Leeming, Heathrow, Hurn, Camborne.'},
      {q: 'A student uses the data to describe the weather for a whole year. Why is that wrong?', o: ['It only covers May to October', 'It only covers the UK stations', 'It only covers one of the years', 'It only covers the first of each month'], y: 'There is nothing from November to April. Saying the sample is too small did not score.'},
      {q: 'Which years does the data cover?', o: ['1987 and 2015', '1987 to 2015', '1978 and 2015', '2005 and 2015'], y: 'Two separate years, not everything in between.'},
      {q: 'The mean temperature at Perth falls from May to July but at Heathrow it rises. Why?', o: ['Perth is in the southern hemisphere', 'Perth is on the coast and Heathrow is not', 'Perth uses different units of temperature', 'Perth has more rainfall than Heathrow'], y: 'May to October is winter and spring there.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-ldsunits', name: 'Units in the large data set', subj: 'maths', topic: 'The large data set', spec: 'Stats 2', tier: 3, start: 'Q',
  why: 'Nobody gives you these in the exam. Cloud cover in eighths and windspeed in knots are the two that get asked.',
  Q: [{kind: 'sort', prompt: 'What is each one measured in?', bins: ['mm', 'knots', 'oktas', 'hPa'], show: 5, items: [
      {text: 'Daily total rainfall', bin: 0, why: 'Millimetres, and tr means a trace.'}, {text: 'Daily mean windspeed', bin: 1, why: 'Knots. It is also given in words from the Beaufort scale.'}, {text: 'Daily maximum gust', bin: 1, why: 'Knots, the same as windspeed.'}, {text: 'Daily mean cloud cover', bin: 2, why: 'Eighths of the sky covered, so 0 to 8.'}, {text: 'Daily mean pressure', bin: 3, why: 'Hectopascals, and usually around 1010.'}]}],
  K: {cases: [
      {q: 'A student records a daily mean cloud cover of 9 oktas. Why must this be wrong?', o: ['Oktas are eighths of the sky, so 8 is the most', 'Oktas are tenths of the sky, so 9 is too cloudy', 'Cloud cover is a percentage in the data set', 'Cloud cover is only recorded as a word'], y: 'Fully covered is 8 oktas.'},
      {q: 'What does “tr” mean in the rainfall column?', o: ['Between 0 and 0.05 mm of rain', 'No rainfall at all that day', 'The reading was not taken', 'More than 0.05 mm of rain'], y: 'Trace: there was some, but less than 0.05 mm.'},
      {q: 'The cardinal wind direction is W. What does that mean?', o: ['The wind is blowing from the west', 'The wind is blowing towards the west', 'The wind is blowing on a bearing of 270°', 'The wind is weak on that day'], y: 'Wind is named after where it comes from. People had this backwards in 2021.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-trace', name: 'Trace values and missing values', subj: 'maths', topic: 'The large data set', spec: 'Stats 2', tier: 3, start: 'Q',
  why: 'In 2023 the answer was to replace tr with 0 and not remove it. A missing value is the opposite.',
  Q: {cases: [
      {q: 'some of the rainfall values are “tr”', o: ['Replace each one with 0', 'Leave those days out', 'Replace each one with 0.05', 'Replace each one with 1'], y: 'It is a real reading of nearly nothing, so the day still counts.'},
      {q: 'some of the windspeed values are “n/a”', o: ['Leave those days out', 'Replace each one with 0', 'Replace each one with the mean', 'Replace each one with 0.05'], y: 'There is no reading, so putting 0 in would drag the mean down.'}],
    parts: [{kind: 'pick', prompt: 'You need the mean, and {q}. What do you do?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '0, tr, 1.2, 2.4', a: 0.9, n: [{v: 1.2, note: 'The tr day still counts, so divide by 4.'}, {v: 1.8, note: 'The dry day and the tr day both count.'}], m: '$(0 + 0 + 1.2 + 2.4) \\div 4$'},
      {q: 'tr, tr, 0.6, n/a, 3.0', a: 0.9, n: [{v: 0.72, note: 'The n/a day has no reading, so divide by 4.'}, {v: 1.8, note: 'The tr days still count, so divide by 4.'}], m: '$(0 + 0 + 0.6 + 3.0) \\div 4$, leaving out n/a.'},
      {q: '5.4, n/a, tr, 0.6', a: 2, n: [{v: 1.5, note: 'The n/a day has no reading, so divide by 3.'}, {v: 3, note: 'The tr day still counts, so divide by 3.'}], m: '$(5.4 + 0 + 0.6) \\div 3$, leaving out n/a.'}],
    parts: [{kind: 'num', prompt: 'Daily total rainfall in mm: {q}. Estimate the mean.', label: 'Mean', unit: 'mm', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-histogram', name: 'Area on a histogram', subj: 'maths', topic: 'Histograms', spec: 'Stats 2', tier: 3, start: 'Q',
  why: 'The bar’s area gives the frequency, not its height. The drawn width and height version catches people every time.',
  Q: {cases: [
      {q: 'The class $10 \\le x < 25$ has frequency 30. Find its frequency density.', a: 2, n: [{v: 30, note: 'Divide by the class width.'}, {v: 0.5, note: 'Upside down: frequency divided by width.'}], m: '$30 \\div 15$'},
      {q: 'The class $40 \\le x < 60$ has frequency density 1.6. Find its frequency.', a: 32, n: [{v: 0.08, note: 'Multiply by the class width.'}, {v: 1.6, note: 'Multiply by the class width.'}], m: '$1.6 \\times 20$'},
      {q: 'The class $0 \\le x < 8$ has frequency 12. Find its frequency density.', a: 1.5, n: [{v: 0.6667, note: 'Upside down: frequency divided by width.'}], m: '$12 \\div 8$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {p: '5 with frequency 20 is drawn 2 cm wide and 8 cm high', q: '10 with frequency 15', a: 4, b: 3, n: [{v: 6, note: 'The bar is twice as wide, so it is half as high.'}, {v: 7.5, note: 'Work with area: 16 cm² stands for 20.'}], m: '16 cm² stands for 20, so 15 needs 12 cm². The width doubles to 4 cm, and $12 \\div 4 = 3$.'},
      {p: '4 with frequency 24 is drawn 1 cm wide and 6 cm high', q: '12 with frequency 36', a: 3, b: 3, n: [{v: 9, note: 'The bar is three times as wide, so divide the area by 3.'}], m: '6 cm² stands for 24, so 36 needs 9 cm². The width is 3 cm, and $9 \\div 3 = 3$.'},
      {p: '10 with frequency 30 is drawn 2 cm wide and 9 cm high', q: '5 with frequency 20', a: 1, b: 12, n: [{v: 6, note: 'The bar is half as wide, so it is higher.'}], m: '18 cm² stands for 30, so 20 needs 12 cm². The width is 1 cm, so the height is 12 cm.'}],
    parts: [{kind: 'num', prompt: 'On a histogram, a class of width {p}. Another class has width {q}. How is it drawn?', label: 'Width', unit: 'cm', answer: '{a}', tol: 0}, {kind: 'num', label: 'Height', unit: 'cm', answer: '{b}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-extrapolate', name: 'Is the prediction reliable?', subj: 'maths', topic: 'Regression and correlation', spec: 'Stats 2', tier: 3, start: 'Q',
  why: 'One mark, and one word usually earns it: extrapolation. The other trap is using the line backwards.',
  Q: {cases: [
      {q: 'A regression line of $y$ on $x$ uses data with $x$ from 10 to 40. It is used to predict $y$ when $x = 65$.', o: ['Not reliable, because it is extrapolation', 'Reliable, because the line can be extended', 'Not reliable, because $y$ should predict $x$', 'Reliable, because $x$ is more than 40'], y: '65 is outside the data, and the pattern may not carry on.'},
      {q: 'A regression line of $y$ on $x$ uses data with $x$ from 10 to 40, and the correlation is strong. It is used to predict $y$ when $x = 25$.', o: ['Reliable, because 25 is within the range of the data', 'Not reliable, because it is extrapolation', 'Not reliable, because 25 is not in the data', 'Reliable, because strong correlation means $x$ causes $y$'], y: 'This is interpolation. The value does not have to be one of the points.'},
      {q: 'A regression line of $y$ on $x$ is used to predict $x$ when $y = 12$, which is inside the data.', o: ['Not reliable, because the line should only predict $y$ from $x$', 'Reliable, because 12 is within the range of the data', 'Not reliable, because it is extrapolation', 'Reliable, because the line works in both directions'], y: 'The line of $y$ on $x$ is built to give $y$. The other direction needs a different line.'}],
    parts: [{kind: 'pick', prompt: '{q} Comment on the reliability.', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'Ice cream sales and sunburn cases have a strong positive correlation. A student says ice cream causes sunburn.', o: ['Correlation does not mean causation, and hot weather could cause both', 'The correlation is not strong enough to say that one causes the other', 'The student is right, because the correlation is strong and positive', 'The student is wrong, because the correlation should be negative'], y: 'Name a third thing if you can. It makes the comment about the context.'},
      {q: 'The product moment correlation coefficient between $x$ and $y$ is 0.04.', o: ['There is almost no linear correlation, but there could be a curve', 'There is no link of any kind between the variables $x$ and $y$', 'There is a weak negative linear correlation between $x$ and $y$', 'There is a 4% chance that the two variables are linked'], y: 'It only measures how close the points are to a straight line.'}],
    parts: [{kind: 'pick', prompt: '{q} Which comment is right?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-gradcontext', name: 'What the gradient means in context', subj: 'maths', topic: 'Regression and correlation', spec: 'Stats 2', tier: 3, start: 'Q',
  why: 'Interpret the gradient needs the number, both variables and the units. Saying “positive correlation” scores 0.',
  Q: {cases: [
      {q: 'The cost £$C$ of a taxi ride of $d$ km has regression line $C = 3.2 + 1.8d$.', p: [{text: 'Each extra km', ways: [[['each', 'every', 'per', 'extra', 'additional', 'one', '1'], ['km', 'kilometre*', 'kilometer*']]]}, {text: 'adds £1.80 to the cost', ways: [[['1.8', '18', '1.80', '180'], ['cost*', 'price', 'pay', 'more', 'increase*', 'add*']]]}], m: 'For each extra km, the cost goes up by £1.80.'},
      {q: 'The mass $m$ kg of a puppy at age $w$ weeks has regression line $m = 0.9 + 0.35w$.', p: [{text: 'Each extra week', re: ['\\b(each|every|per|one|1|a)( (extra|additional|more|single))? week\\b']}, {text: 'adds 0.35 kg to the mass', ways: [[['0.35', '035', '035kg', '0.35kg', '350', '350g'], ['kg', 'mass', 'weight', 'heavier', 'gain*', 'increase*', 'grow*', 'g']]]}], m: 'For each extra week, the mass goes up by 0.35 kg.'}],
    parts: [{kind: 'type', prompt: '{q} Interpret the gradient.', points: '{p}', model: '{m}'}]},
  K: {cases: [
      {q: 'The battery left $B$% after $t$ hours has regression line $B = 96 - 7.5t$.', w: 'the 96', o: ['The battery was at about 96% at the start', 'The battery loses 96% of its charge each hour', 'The battery lasts for 96 hours in total', 'The battery is full when $t = 96$ hours'], y: 'It is the value when $t = 0$.'},
      {q: 'The battery left $B$% after $t$ hours has regression line $B = 96 - 7.5t$.', w: 'the 7.5', o: ['The battery loses 7.5% of full charge each hour', 'The battery gains 7.5% of full charge each hour', 'The battery starts with 7.5% of its charge', 'The battery runs out completely after 7.5 hours'], y: 'The gradient is $-7.5$, so $B$ falls by 7.5 for each extra hour.'},
      {q: 'The height $h$ cm of a child aged $a$ from 5 to 12 years has regression line $h = 80 + 6a$.', w: 'the 80', o: ['It has no useful meaning, because $a = 0$ is outside the data', 'It is the height of a child when they are 5 years old', 'It is how much taller a child gets with every year', 'It is the greatest height that the model can predict'], y: '$a = 0$ is a newborn, and the data starts at 5. That is extrapolation.'}],
    parts: [{kind: 'pick', prompt: '{q} What does {w} tell you?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-coding', name: 'What coding does to the mean and spread', subj: 'maths', topic: 'Mean and standard deviation', spec: 'Stats 2', tier: 3, start: 'Q',
  why: 'Adding a number moves everything and spreads nothing. In 2021 people forgot to undo the coding with 1010.',
  Q: {cases: [
      {q: 'y = x + 50', p: 'x', r: 'y', c: 8, d: 3, a: 58, b: 3, n: [{v: 53, note: 'Adding a number does nothing to the spread.'}], m: 'The mean moves by 50. The spread does not change.'},
      {q: 'y = 4x', p: 'x', r: 'y', c: 10, d: 2, a: 40, b: 8, n: [{v: 2, note: 'Multiplying does change the spread.'}, {v: 32, note: 'The standard deviation is multiplied by 4. The variance is multiplied by 16.'}], m: 'Both are multiplied by 4.'},
      {q: 'y = 3x - 7', p: 'x', r: 'y', c: 20, d: 5, a: 53, b: 15, n: [{v: 8, note: 'Taking 7 away does nothing to the spread.'}, {v: 5, note: 'Multiplying by 3 does change the spread.'}], m: 'Mean: $3 \\times 20 - 7$. Standard deviation: $3 \\times 5$.'}],
    parts: [{kind: 'num', prompt: '${p}$ has mean {c} and standard deviation {d}, and ${q}$. Find the mean and standard deviation of ${r}$.', label: 'Mean', answer: '{a}', tol: 0}, {kind: 'num', label: 'Standard deviation', answer: '{b}', tol: 0, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: 'y = \\dfrac{x - 10}{5}', c: '3', d: '0.8', a: 25, b: 4, n: [{v: 14, note: 'Adding 10 back does nothing to the spread.'}, {v: 0.16, note: 'You are going back to $x$, so multiply by 5.'}], m: '$x = 5y + 10$. Mean: $15 + 10$. Standard deviation: $5 \\times 0.8$.'},
      {q: 'y = x - 1010', c: '6.4', d: '2.1', a: 1016.4, b: 2.1, n: [{v: 1012.1, note: 'Adding 1010 back does nothing to the spread.'}], m: '$x = y + 1010$, so only the mean changes.'},
      {q: 'y = \\dfrac{x}{100}', c: '1.7', d: '0.3', a: 170, b: 30, n: [{v: 0.003, note: 'You are going back to $x$, so multiply by 100.'}, {v: 0.3, note: 'Multiplying does change the spread.'}], m: '$x = 100y$, so both are multiplied by 100.'}],
    parts: [{kind: 'num', prompt: 'Data is coded with ${q}$. $y$ has mean {c} and standard deviation {d}. Find the mean and standard deviation of $x$.', label: 'Mean', answer: '{a}', tol: 0.001}, {kind: 'num', label: 'Standard deviation', answer: '{b}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-comparedata', name: 'Comparing two data sets', subj: 'maths', topic: 'Mean and standard deviation', spec: 'Stats 2', tier: 3, start: 'Q',
  why: 'Two marks: one for an average and one for a spread. Both have to say what it means in the context.',
  Q: {cases: [
      {q: 'Bus A has a median delay of 6 minutes and an interquartile range of 9 minutes. Bus B has a median delay of 4 minutes and an interquartile range of 2 minutes.', p: [{text: 'Bus B has a lower median, so it is less late on average', re: both('(median|average)', lessFor('(\\bbus )?\\bb\\b', '\\bbus a\\b', '(lower|less late|smaller|shorter|quicker)', '(higher|greater|larger|longer|more late)'))}, {text: 'Bus B has a smaller interquartile range, so its delays are more consistent', re: lessFor('(\\bbus )?\\bb\\b', '\\bbus a\\b', STEADY, SHAKY)}], m: 'Bus B has a lower median, so it is less late on average. Bus B has a smaller interquartile range, so its delays are more consistent.'},
      {q: 'In June, Town A had a mean temperature of 19.2 °C with standard deviation 1.4 °C. Town B had a mean of 16.5 °C with standard deviation 3.8 °C.', p: [{text: 'Town A has a higher mean, so it was warmer on average', re: both('(mean|average)', lessFor('\\btown a\\b', '(\\btown )?\\bb\\b', '(higher|warmer|hotter|greater|larger)', '(lower|colder|cooler|smaller)(?! (standard|spread|sd))'))}, {text: 'Town A has a smaller standard deviation, so its temperatures were more consistent', re: lessFor('\\btown a\\b', '(\\btown )?\\bb\\b', STEADY, SHAKY)}], m: 'Town A has a higher mean, so it was warmer on average. Town A has a smaller standard deviation, so its temperatures were more consistent.'}],
    parts: [{kind: 'type', prompt: '{q} Make two comparisons.', points: '{p}', model: '{m}'}]},
  K: {cases: [
      {q: 'One of the data sets has two extreme outliers.', o: ['Median and interquartile range', 'Mean and standard deviation', 'Mean and interquartile range', 'Median and standard deviation'], y: 'Outliers pull the mean and the standard deviation. They hardly move the median or the quartiles.'},
      {q: 'Both data sets are roughly symmetrical, with no outliers.', o: ['Mean and standard deviation', 'Mean and interquartile range', 'Median and range', 'Mode and range'], y: 'They use every value, and there is nothing to distort them. Keep the pairs together.'}],
    parts: [{kind: 'pick', prompt: '{q} Which average and spread should you compare?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-independent', name: 'Testing for independence', subj: 'maths', topic: 'Probability', spec: 'Stats 3', tier: 3, start: 'Q',
  why: 'Show both numbers and then say what they mean. The 2021 report wanted labelled probabilities and a clear test.',
  Q: {cases: [
      {a: '0.4', b: '0.5', i: '0.2', o: 0, y: '$0.4 \\times 0.5 = 0.2$, which is $P(A \\cap B)$.'}, {a: '0.6', b: '0.3', i: '0.2', o: 1, y: '$0.6 \\times 0.3 = 0.18$, which is not 0.2.'}, {a: '0.25', b: '0.8', i: '0.2', o: 0, y: '$0.25 \\times 0.8 = 0.2$, which is $P(A \\cap B)$.'}, {a: '0.5', b: '0.2', i: '0', o: 1, y: '$0.5 \\times 0.2 = 0.1$, which is not 0. They are mutually exclusive, which is different.'}],
    parts: [{kind: 'pick', fixed: true, prompt: '$P(A) = {a}$, $P(B) = {b}$ and $P(A \\cap B) = {i}$. Are $A$ and $B$ independent?', options: ['Yes, because $P(A) \\times P(B) = P(A \\cap B)$', 'No, because $P(A) \\times P(B) \\ne P(A \\cap B)$'], answer: '{o}', why: '{y}'}]},
  K: {cases: [
      {q: '$A$ and $B$ are independent, with $P(A) = 0.4$ and $P(B) = 0.5$. Find $P(A \\cup B)$.', a: 0.7, n: [{v: 0.9, note: 'Take away the overlap, which is $0.4 \\times 0.5$.'}, {v: 0.2, note: 'That is $P(A \\cap B)$.'}], m: '$0.4 + 0.5 - 0.2$'},
      {q: '$A$ and $B$ are independent, with $P(A) = 0.3$ and $P(A \\cap B) = 0.12$. Find $P(B)$.', a: 0.4, n: [{v: 0.036, note: 'Divide, do not multiply.'}], m: '$0.12 \\div 0.3$'},
      {q: '$A$ and $B$ are independent, with $P(A) = 0.35$. Find $P(A$ given $B)$.', a: 0.35, n: [{v: 0.65, note: 'That is the probability that $A$ does not happen.'}], m: 'Knowing $B$ happened changes nothing, so it is still $P(A)$.'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-mutex', name: 'Independent or mutually exclusive', subj: 'maths', topic: 'Probability', spec: 'Stats 3', tier: 3, start: 'Q',
  why: 'They sound alike and are nearly opposites. If two events cannot happen together, one happening tells you a lot about the other.',
  Q: {cases: [
      {q: '$P(A \\cap B) = 0$', o: ['Mutually exclusive', 'Independent', 'Both', 'Neither']}, {q: '$P(A \\cap B) = P(A) \\times P(B)$', o: ['Independent', 'Mutually exclusive', 'Both', 'Neither']}, {q: '$P(A \\cup B) = P(A) + P(B)$', o: ['Mutually exclusive', 'Independent', 'Both', 'Neither']}, {q: '$P(A \\mid B) = P(A)$', o: ['Independent', 'Mutually exclusive', 'Both', 'Neither']}],
    parts: [{kind: 'pick', prompt: '$A$ and $B$ both have probabilities between 0 and 1, and {q}. What are they?', options: '{o}', answer: 0, why: 'Mutually exclusive: no overlap, so you just add. Independent: multiply to get the overlap, and “given $B$” makes no difference.'}]},
  K: {cases: [
      {q: '$A$ and $B$ are mutually exclusive, with $P(A) = 0.3$ and $P(B) = 0.45$. Find $P(A \\cup B)$.', a: 0.75, n: [{v: 0.615, note: 'That is for independent events. Here there is no overlap.'}], m: '$0.3 + 0.45$'},
      {q: '$A$ and $B$ are mutually exclusive, with $P(A) = 0.3$ and $P(B) = 0.45$. Find $P(A$ given $B)$.', a: 0, n: [{v: 0.3, note: 'That is for independent events. If $B$ has happened, $A$ cannot.'}], m: 'If $B$ has happened, $A$ cannot have.'},
      {q: '$P(A) = 0.5$, $P(B) = 0.4$ and $P(A \\cup B) = 0.7$. Find $P(A \\cap B)$.', a: 0.2, n: [{v: 0, note: 'Only if they were mutually exclusive, and then $P(A \\cup B)$ would be 0.9.'}], m: '$0.5 + 0.4 - 0.7$'}],
    parts: [{kind: 'num', prompt: '{q}', label: '', answer: '{a}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{id: 'ma-given', name: 'Which way round a conditional goes', subj: 'maths', topic: 'Probability', spec: 'Stats 3', tier: 3, start: 'Q',
  why: 'What you are told goes after the line, and it is what you divide by. The wrong denominator was in the 2021, 2022 and 2023 reports.',
  Q: {cases: [
      {q: 'the probability that a student who plays sport is in Year 12', o: ['$P(Y \\mid S)$', '$P(S \\mid Y)$', '$P(Y \\cap S)$', '$P(Y \\cup S)$'], y: 'You already know they play sport.'},
      {q: 'the probability that a Year 12 student plays sport', o: ['$P(S \\mid Y)$', '$P(Y \\mid S)$', '$P(Y \\cap S)$', '$P(S)$'], y: 'You already know they are in Year 12.'},
      {q: 'the probability that a student is in Year 12 and plays sport', o: ['$P(Y \\cap S)$', '$P(Y \\mid S)$', '$P(S \\mid Y)$', '$P(Y \\cup S)$'], y: 'You are not told anything first, so nothing is given.'}],
    parts: [{kind: 'pick', prompt: '$Y$ is being in Year 12 and $S$ is playing sport. Which is {q}?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: 'plays sport is in Year 12', a: 0.4, t: '2/5', n: [{v: 0.6, note: 'You divided by the Year 12 total. It is given that they play sport.'}, {v: 0.2, note: 'You divided by everyone. It is given that they play sport.'}], m: '$30 \\div 75$'},
      {q: 'is in Year 12 plays sport', a: 0.6, t: '3/5', n: [{v: 0.4, note: 'You divided by the sport total. It is given that they are in Year 12.'}, {v: 0.2, note: 'You divided by everyone. It is given that they are in Year 12.'}], m: '$30 \\div 50$'},
      {q: 'does not play sport is in Year 13', a: 0.73333, t: '11/15', n: [{v: 0.55, note: 'You divided by the Year 13 total. It is given that they do not play sport.'}, {v: 0.367, note: 'You divided by everyone. It is given that they do not play sport.'}], m: '$55 \\div 75$'}],
    parts: [{kind: 'num', prompt: '$\\begin{array}{c|cc|c} & \\text{Sport} & \\text{No sport} & \\text{Total} \\\\ \\hline \\text{Year 12} & 30 & 20 & 50 \\\\ \\text{Year 13} & 45 & 55 & 100 \\\\ \\hline \\text{Total} & 75 & 75 & 150 \\end{array}$<br><br>Find the probability that a student who {q}.', label: '', answer: '{a}', answerText: '{t}', tol: 0.004, near: '{n}', model: '{m}'}]}
},
{id: 'ma-binconditions', name: 'Conditions for a binomial', subj: 'maths', topic: 'Binomial distribution', spec: 'Stats 4', tier: 3, start: 'Q',
  why: 'Asked in words, and “in context” matters: “constant probability” with no mention of the story lost marks in 2023.',
  Q: [{kind: 'type', prompt: 'State the four conditions for a binomial distribution to be a suitable model.', points: [
      {text: 'A fixed number of trials', ways: [[['fixed', 'set', 'constant', 'same', 'known', 'certain'], ['number of trials', 'number', 'trials', 'n']]]},
      {text: 'Two outcomes, success and failure', ways: [[['two', '2'], ['outcomes', 'outcome', 'results', 'possibilities']], [['success'], ['fail*']]]},
      {text: 'A constant probability of success', ways: [[['constant', 'fixed', 'same', 'equal'], ['probability', 'chance', 'p']]]},
      {text: 'The trials are independent', ways: [[['independent*']]]}],
      model: 'There is a fixed number of trials. Each has two outcomes, success and failure. There is a constant probability of success. The trials are independent.'}],
  K: {cases: [
      {q: '$X$ is the number of wet days in a week in October.', o: ['Whether it rains depends on the day before, so not independent', 'There are more than two kinds of weather, so not two outcomes', 'A week does not always have seven days, so no fixed number', 'Rain cannot be counted, so there is no number of successes'], y: 'Wet weather lasts for days at a time. This was the 2022 question.'},
      {q: '$X$ is the number of aces when 5 cards are dealt from one pack without putting any back.', o: ['The probability of an ace changes after each card', 'There are 13 kinds of card, so not two outcomes', 'The number of cards dealt is not a fixed number', 'Each card has the same chance of being an ace'], y: 'Without replacement the pack changes each time.'},
      {q: '$X$ is the number of times a die is rolled until the first six.', o: ['There is not a fixed number of rolls', 'The rolls of the die are not independent', 'The probability of a six changes each time', 'A die has six outcomes and not just two'], y: 'You do not know how many rolls there will be. Six or not six is two outcomes.'}],
    parts: [{kind: 'pick', prompt: '{q} Why is a binomial distribution not suitable?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-atleast', name: 'Turning words into a calculator form', subj: 'maths', topic: 'Binomial distribution', spec: 'Stats 4', tier: 3, start: 'Q',
  why: 'The calculator only gives $P(X \\le x)$. In 2021 “fewer than 3” was typed in as $P(X \\le 3)$.',
  Q: {cases: [
      {q: 'at least 7', o: ['$1 - P(X \\le 6)$', '$1 - P(X \\le 7)$', '$P(X \\le 7)$', '$1 - P(X \\le 8)$'], y: 'You want 7, 8, 9 and up, so take away everything up to 6.'},
      {q: 'more than 7', o: ['$1 - P(X \\le 7)$', '$1 - P(X \\le 6)$', '$P(X \\le 7)$', '$1 - P(X \\le 8)$'], y: 'You want 8, 9 and up, so take away everything up to 7.'},
      {q: 'fewer than 3', o: ['$P(X \\le 2)$', '$P(X \\le 3)$', '$1 - P(X \\le 2)$', '$1 - P(X \\le 3)$'], y: 'You want 0, 1 and 2. Three is not fewer than 3.'},
      {q: 'more than 3 but no more than 8', o: ['$P(X \\le 8) - P(X \\le 3)$', '$P(X \\le 8) - P(X \\le 2)$', '$P(X \\le 7) - P(X \\le 3)$', '$P(X \\le 8) - P(X \\le 4)$'], y: 'You want 4 to 8, so take away everything up to 3.'}],
    parts: [{kind: 'pick', prompt: '$X$ is a binomial random variable. How do you type in the probability that $X$ is {q}?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$X \\sim B(20, 0.3)$. Find $P(X \\ge 7)$.', a: 0.392, n: [{v: 0.2277, note: 'That is $P(X > 7)$. Take away up to 6.'}, {v: 0.228, note: 'That is $P(X > 7)$. Take away up to 6.'}, {v: 0.608, note: 'That is $P(X \\le 6)$. Take it from 1.'}], m: '$1 - P(X \\le 6) = 1 - 0.608$'},
      {q: '$X \\sim B(15, 0.4)$. Find $P(X < 5)$.', a: 0.217, n: [{v: 0.403, note: 'That is $P(X \\le 5)$. You want up to 4.'}], m: '$P(X \\le 4) = 0.217$'},
      {q: '$X \\sim B(20, 0.3)$. Find $P(3 < X \\le 8)$.', a: 0.780, n: [{v: 0.851, note: 'You left the 3 in. Take away up to 3.'}], m: '$P(X \\le 8) - P(X \\le 3) = 0.887 - 0.107$'}],
    parts: [{kind: 'num', prompt: '{q} Give your answer to 3 significant figures.', label: '', answer: '{a}', tol: 0.0011, near: '{n}', model: '{m}'}]}
},
{id: 'ma-norminflect', name: 'Points of inflection on a normal curve', subj: 'maths', topic: 'Normal distribution', spec: 'Stats 4', tier: 3, start: 'Q',
  why: 'A small fact that turns a sketch into a value of $\\sigma$. Remember the second number in $N(\\mu, \\sigma^2)$ is the variance.',
  Q: {cases: [
      {q: 'N(50, 16)', a: 46, b: 54, n: [{v: 34, note: '16 is the variance. Square root it.'}, {v: 42, note: 'It is one standard deviation, not two.'}]}, {q: 'N(120, 25)', a: 115, b: 125, n: [{v: 95, note: '25 is the variance. Square root it.'}]}, {q: 'N(8, 2^2)', a: 6, b: 10, n: [{v: 4, note: 'It is already squared, so $\\sigma = 2$.'}]}],
    parts: [{kind: 'num', prompt: '$X \\sim {q}$. State the values of $x$ at the points of inflection.', label: 'Smaller', answer: '{a}', tol: 0, near: '{n}'}, {kind: 'num', label: 'Larger', answer: '{b}', tol: 0}]},
  K: {cases: [
      {q: 'has points of inflection at 32 and 48', a: 40, b: 8, n: [{v: 16, note: 'The gap between them is two standard deviations.'}, {v: 64, note: 'That is the variance.'}], m: 'The mean is halfway, and each one is $\\sigma$ away from it.'},
      {q: 'has a maximum at 70 and a point of inflection at 76', a: 70, b: 6, n: [{v: 36, note: 'That is the variance.'}, {v: 3, note: 'The point of inflection is one standard deviation from the mean.'}], m: 'The maximum is at the mean, and the inflection is $\\sigma$ away from it.'}],
    parts: [{kind: 'num', prompt: 'A normal curve {q}. Find $\\mu$ and $\\sigma$.', label: '$\\mu =$', answer: '{a}', tol: 0}, {kind: 'num', label: '$\\sigma =$', answer: '{b}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-normapprox', name: 'When a normal can replace a binomial', subj: 'maths', topic: 'Normal distribution', spec: 'Stats 4', tier: 3, start: 'Q',
  why: 'State why the approximation is suitable is two conditions. In 2022 people used it when $p$ was tiny and got nothing.',
  Q: [{kind: 'type', prompt: 'State the two conditions for approximating $B(n, p)$ by a normal distribution.', points: [{text: 'n is large', ways: [[['n', 'number', 'trials', 'sample'], ['large', 'big', 'high']]]}, {text: 'p is close to 0.5', ways: [[['p', 'probability'], ['0.5', '05', '.5', 'half', '1/2', '12']]]}], model: '$n$ is large and p is close to 0.5'}],
  K: {cases: [
      {q: 'B(200, 0.45)', a: 90, b: 49.5, n: [{v: 7.04, note: 'That is the standard deviation. The variance is $np(1 - p)$.'}], m: '$200 \\times 0.45 = 90$ and $90 \\times 0.55 = 49.5$'},
      {q: 'B(100, 0.5)', a: 50, b: 25, n: [{v: 5, note: 'That is the standard deviation. The variance is $np(1 - p)$.'}], m: '$100 \\times 0.5 = 50$ and $50 \\times 0.5 = 25$'},
      {q: 'B(150, 0.4)', a: 60, b: 36, n: [{v: 6, note: 'That is the standard deviation. The variance is $np(1 - p)$.'}, {v: 24, note: 'Multiply by $1 - p = 0.6$.'}], m: '$150 \\times 0.4 = 60$ and $60 \\times 0.6 = 36$'}],
    parts: [{kind: 'num', prompt: '$X \\sim {q}$ is approximated by a normal distribution. State its mean and variance.', label: 'Mean', answer: '{a}', tol: 0}, {kind: 'num', label: 'Variance', answer: '{b}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{id: 'ma-continuity', name: 'Which way the half goes', subj: 'maths', topic: 'Normal distribution', spec: 'Stats 4', tier: 3, start: 'Q',
  why: 'A wrong or missing half was the main slip in 2022. Ask if the number itself counts, then move so that it is in or out.',
  Q: {cases: [
      {q: 'P(X \\ge 110)', a: 109.5, n: [{v: 110.5, note: '110 counts, so start just before it.'}, {v: 110, note: 'Going from whole numbers to a curve needs the half.'}], m: '110 is included, so start at 109.5.'},
      {q: 'P(X > 110)', a: 110.5, n: [{v: 109.5, note: '110 does not count, so start just after it.'}, {v: 110, note: 'Going from whole numbers to a curve needs the half.'}], m: '110 is not included, so start at 110.5.'},
      {q: 'P(X \\le 42)', a: 42.5, n: [{v: 41.5, note: '42 counts, so stop just after it.'}, {v: 42, note: 'Going from whole numbers to a curve needs the half.'}], m: '42 is included, so stop at 42.5.'},
      {q: 'P(X < 42)', a: 41.5, n: [{v: 42.5, note: '42 does not count, so stop just before it.'}, {v: 42, note: 'Going from whole numbers to a curve needs the half.'}], m: '42 is not included, so stop at 41.5.'}],
    parts: [{kind: 'num', prompt: '$X$ is binomial and you approximate it with a normal, $Y$. For ${q}$, which value of $Y$ do you use as the boundary?', label: '', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: 'P(50 < X \\le 70)', a: 50.5, b: 70.5, m: '50 is out and 70 is in.'}, {q: 'P(X = 60)', a: 59.5, b: 60.5, m: 'A single value becomes a strip one unit wide.'}, {q: 'P(35 \\le X < 48)', a: 34.5, b: 47.5, m: '35 is in and 48 is out.'}],
    parts: [{kind: 'num', prompt: '$X$ is binomial and you approximate it with a normal, $Y$. Which two values of $Y$ do you use for ${q}$?', label: 'Lower', answer: '{a}', tol: 0}, {kind: 'num', label: 'Upper', answer: '{b}', tol: 0, model: '{m}'}]}
},
{id: 'ma-hypotheses', name: 'Writing the hypotheses', subj: 'maths', topic: 'Hypothesis testing', spec: 'Stats 5', tier: 3, start: 'Q',
  why: 'The letters are $p$, $\\mu$ and $\\rho$, never $x$ or $r$. In 2021 people put the sample mean into $H_0$.',
  Q: {cases: [
      {q: 'A shop says 30% of customers use a voucher. The manager thinks it is fewer.', o: ['$H_0: p = 0.3,\\ H_1: p < 0.3$', '$H_0: p < 0.3,\\ H_1: p = 0.3$', '$H_0: \\mu = 0.3,\\ H_1: \\mu < 0.3$', '$H_0: x = 0.3,\\ H_1: x < 0.3$'], y: 'A proportion is $p$, and $H_0$ always has the equals sign.'},
      {q: 'The mean mass of a loaf was 800 g. A sample of 40 has mean 794 g, and a baker tests if the mean has changed.', o: ['$H_0: \\mu = 800,\\ H_1: \\mu \\ne 800$', '$H_0: \\mu = 794,\\ H_1: \\mu \\ne 794$', '$H_0: \\mu = 800,\\ H_1: \\mu < 800$', '$H_0: \\bar x = 800,\\ H_1: \\bar x \\ne 800$'], y: '“Changed” does not say which way, so it has two tails. The 794 is only evidence.'},
      {q: 'A student tests if there is a positive correlation between height and arm length.', o: ['$H_0: \\rho = 0,\\ H_1: \\rho > 0$', '$H_0: r = 0,\\ H_1: r > 0$', '$H_0: \\rho > 0,\\ H_1: \\rho = 0$', '$H_0: \\rho = 0,\\ H_1: \\rho \\ne 0$'], y: '$\\rho$ is for the whole population. $r$ is only for the sample.'}],
    parts: [{kind: 'pick', prompt: '{q} Which hypotheses are right?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-twotails', name: 'Halving the level for two tails', subj: 'maths', topic: 'Hypothesis testing', spec: 'Stats 5', tier: 3, start: 'Q',
  why: 'Compare with half the level at each end. Forgetting to halve it can turn the conclusion round.',
  Q: {cases: [
      {l: '5', h: 'H_1: p \\ne 0.4', v: '0.031', o: ['Do not reject $H_0$, because $0.031 > 0.025$', 'Reject $H_0$, because $0.031 < 0.05$', 'Reject $H_0$, because $0.031 > 0.025$', 'Do not reject $H_0$, because $0.031 < 0.05$'], y: 'Two tails, so compare with 2.5%.'},
      {l: '5', h: 'H_1: p < 0.4', v: '0.031', o: ['Reject $H_0$, because $0.031 < 0.05$', 'Do not reject $H_0$, because $0.031 > 0.025$', 'Reject $H_0$, because $0.031 > 0.025$', 'Do not reject $H_0$, because $0.031 < 0.05$'], y: 'One tail, so compare with the whole 5%.'},
      {l: '10', h: 'H_1: \\mu \\ne 62', v: '0.044', o: ['Reject $H_0$, because $0.044 < 0.05$', 'Do not reject $H_0$, because $0.044 < 0.1$', 'Do not reject $H_0$, because $0.044 > 0.025$', 'Reject $H_0$, because $0.044 > 0.025$'], y: 'Two tails, so compare with half of 10%, which is 5%.'}],
    parts: [{kind: 'pick', prompt: 'A test at the {l}% level has ${h}$. The probability of a result at least this extreme, in one tail, is {v}. What do you do?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$X \\sim B(20, 0.3)$, testing for an increase at the 5% level', w: 'X \\ge c', s: '$P(X \\ge 9) = 0.113$, $P(X \\ge 10) = 0.048$, $P(X \\ge 11) = 0.017$', a: 10, n: [{v: 9, note: '0.113 is more than 5%.'}, {v: 11, note: '10 is already under 5%, so it is in the region too.'}], m: '0.048 is the first one below 0.05.'},
      {q: '$X \\sim B(30, 0.5)$, testing for a change at the 5% level', w: 'X \\le c', s: '$P(X \\le 8) = 0.008$, $P(X \\le 9) = 0.021$, $P(X \\le 10) = 0.049$', a: 9, n: [{v: 10, note: 'It has two tails, so compare with 0.025.'}, {v: 8, note: '9 is also under 2.5%, so it is in the region too.'}], m: '0.021 is the last one below 0.025.'},
      {q: '$X \\sim B(25, 0.4)$, testing for a decrease at the 5% level', w: 'X \\le c', s: '$P(X \\le 4) = 0.009$, $P(X \\le 5) = 0.029$, $P(X \\le 6) = 0.074$', a: 5, n: [{v: 6, note: '0.074 is more than 5%.'}, {v: 4, note: 'It has one tail, so compare with 0.05 and not 0.025.'}], m: '0.029 is the last one below 0.05.'}],
    parts: [{kind: 'num', prompt: '{q}. {s}. The critical region has a part ${w}$. Find $c$.', label: '$c =$', answer: '{a}', tol: 0, near: '{n}', model: '{m}'}]}
},
{id: 'ma-conclusion', name: 'Wording the conclusion of a test', subj: 'maths', topic: 'Hypothesis testing', spec: 'Stats 5', tier: 3, start: 'Q',
  why: 'Two marks, and the same two sentences every time: what happens to $H_0$, then what that suggests in the context.',
  Q: {cases: [
      {q: 'A baker tests if the mean mass of loaves has decreased from 800 g, at the 5% level. The probability is 0.021.', o: 0, y: '0.021 is less than 0.05.', p: [{text: 'There is evidence that the mean mass of the loaves has decreased', re: [IS + '(?=.*(mass|loaf|loaves|weight)).*(decrease|less|lower|fallen|reduced|dropped|gone down)']}], m: 'There is evidence to suggest that the mean mass of the loaves has decreased.'},
      {q: 'A coach tests if the proportion of shots scored has increased from 0.6, at the 5% level. The probability is 0.13.', o: 1, y: '0.13 is more than 0.05.', p: [{text: 'There is not enough evidence that the proportion of shots scored has increased', re: [ISNT + '(?=.*(proportion|shots|scored|scoring)).*(increase|higher|gone up|more|improved|risen)']}], m: 'There is insufficient evidence to suggest that the proportion of shots scored has increased.'},
      {q: 'A student tests for a negative correlation between age and reaction time, at the 5% level. $r = -0.71$ and the critical value is $-0.52$.', o: 0, y: '$-0.71$ is further from 0 than $-0.52$.', p: [{text: 'There is evidence of a negative correlation between age and reaction time', re: [IS + '(?=.*negative)(?=.*correlation).*(age|reaction)']}], m: 'There is evidence to suggest a negative correlation between age and reaction time.'}],
    parts: [{kind: 'pick', fixed: true, prompt: '{q} What do you do?', options: ['Reject $H_0$', 'Do not reject $H_0$'], answer: '{o}', why: '{y}'}, {kind: 'type', prompt: 'Now write what that means in context.', points: '{p}', model: '{m}'}]}
},
{id: 'ma-critregion', name: 'What a critical region is', subj: 'maths', topic: 'Hypothesis testing', spec: 'Stats 5', tier: 3, start: 'Q',
  why: 'A definition that is asked word for word. In 2022 people wrote a probability when it wanted a set of values.',
  Q: [{kind: 'type', prompt: 'What is meant by the critical region of a test?', points: [{text: 'The values of the test statistic', ways: [[['value*', 'range', 'set', 'results'], ['test statistic', 'statistic', 'x', 'test']]]}, {text: 'for which you reject the null hypothesis', ways: [[['reject*'], ['null', 'h0', 'ho', 'hypothesis']]]}], model: 'The set of values of the test statistic for which you would reject the null hypothesis.'}],
  K: {cases: [
      {q: 'The critical region is $X \\ge 10$, and $P(X \\ge 10) = 0.048$ if $H_0$ is true. What is the actual significance level?', o: ['4.8%', '5%', '10%', '95.2%'], y: 'It is the probability of landing in the critical region when $H_0$ is true.'},
      {q: 'The critical region is $X \\le 9$ or $X \\ge 21$. If $H_0$ is true, each part has probability 0.0214. What is the actual significance level?', o: ['4.28%', '2.14%', '5%', '2.5%'], y: 'Add both tails.'},
      {q: 'The critical region is $X \\ge 10$. The sample gives $X = 9$. What do you do?', o: ['Do not reject $H_0$, because 9 is outside the region', 'Reject $H_0$, because 9 is close to the region', 'Reject $H_0$, because 9 is less than 10', 'Accept $H_1$, because 9 is outside the region'], y: 'Only values inside the critical region lead to rejecting.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-samplemean', name: 'The spread of a sample mean', subj: 'maths', topic: 'Hypothesis testing', spec: 'Stats 5', tier: 3, start: 'Q',
  why: 'Testing a mean uses the distribution of $\\bar X$, not of $X$. The mean stays the same and the spread shrinks by $\\sqrt n$.',
  Q: {cases: [
      {q: 'standard deviation 12. A sample of 36', a: 2, n: [{v: 12, note: 'That is for one value. The mean of 36 varies less.'}, {v: 0.33333, note: 'Divide by the square root of 36.'}], m: '$12 \\div \\sqrt{36}$'},
      {q: 'standard deviation 5. A sample of 100', a: 0.5, n: [{v: 5, note: 'That is for one value. The mean of 100 varies less.'}, {v: 0.05, note: 'Divide by the square root of 100.'}], m: '$5 \\div \\sqrt{100}$'},
      {q: 'variance 64. A sample of 16', a: 2, n: [{v: 16, note: 'Square root the variance first.'}, {v: 4, note: 'That is the variance of the mean. Square root it.'}, {v: 0.5, note: 'Divide by the square root of 16.'}], m: '$8 \\div \\sqrt{16}$'}],
    parts: [{kind: 'num', prompt: 'A population is normal with {q} is taken. Find the standard deviation of the sample mean.', label: '', answer: '{a}', tol: 0.0005, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: 'The mean was 164.6 with standard deviation 7.4. A sample of 50 has mean 166.5. Testing for an increase', o: ['$\\bar X \\sim N\\left(164.6, \\frac{7.4^2}{50}\\right)$', '$\\bar X \\sim N\\left(166.5, \\frac{7.4^2}{50}\\right)$', '$\\bar X \\sim N\\left(164.6, 7.4^2\\right)$', '$\\bar X \\sim N\\left(164.6, \\frac{7.4}{50}\\right)$'], y: 'You assume $H_0$ is true, so the mean is 164.6. These numbers are from the 2021 paper.'},
      {q: 'The mean was 20 with standard deviation 3. A sample of 9 has mean 18.2. Testing for a decrease', o: ['$\\bar X \\sim N(20, 1)$', '$\\bar X \\sim N(18.2, 1)$', '$\\bar X \\sim N(20, 9)$', '$\\bar X \\sim N(20, \\frac13)$'], y: 'The variance is $\\frac{3^2}{9} = 1$, and the mean comes from $H_0$.'}],
    parts: [{kind: 'pick', prompt: '{q}, which distribution do you use?', options: '{o}', answer: 0, why: '{y}'}]}
},
{id: 'ma-testfault', name: 'Find the fault in a conclusion', subj: 'maths', topic: 'Hypothesis testing', spec: 'Stats 5', tier: 3, start: 'Q',
  why: 'A test never proves anything. Criticise a student’s conclusion comes up as its own question.',
  Q: {cases: [
      {l: ['H₀: p = 0.2, H₁: p > 0.2, at the 5% level', 'P(X ≥ 9) = 0.047', '0.047 < 0.05, so reject H₀', 'This proves that the proportion has increased'], w: 3, f: 'It is only evidence. There is still a chance of a result like this when $H_0$ is true.'},
      {l: ['H₀: μ = 50, H₁: μ ≠ 50, at the 5% level', 'The probability in one tail is 0.034', '0.034 < 0.05, so reject H₀', 'There is evidence that the mean has changed'], w: 2, f: 'There are two tails, so compare with 0.025. $0.034 > 0.025$, so do not reject $H_0$.'},
      {l: ['A sample has mean 51.8. The old mean was 50', 'H₀: μ = 51.8, H₁: μ > 51.8', 'Assume H₀ is true and find the probability', 'Compare it with the significance level'], w: 1, f: 'The hypotheses use the old value: $H_0: \\mu = 50$ and $H_1: \\mu > 50$. The 51.8 is the evidence.'},
      {l: ['H₀: p = 0.5, H₁: p < 0.5, at the 5% level', 'x = 8, so find P(X = 8)', 'Compare it with 0.05', 'Write the conclusion in context'], w: 1, f: 'You need $P(X \\le 8)$, the probability of a result at least as extreme. This lost marks in 2023.'}],
    parts: [{kind: 'spot', prompt: 'Tap the line with the mistake.', lines: '{l}', wrong: '{w}', fix: '{f}'}]}
}
);

}
