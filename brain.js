/* The Brain: plain Markdown notes joined by [[links]], with tags, search, backlinks and a graph.
   Notes live in A.state.notes as { id, title, body, created, updated }. Everything else is worked out from them. */
(function () {
  const A = window.A;
  const esc = A.esc;
  const notes = () => A.state.notes || (A.state.notes = []);
  const byId = (id) => notes().find((n) => n.id === id);
  const byTitle = (t) => { const k = String(t).trim().toLowerCase(); return notes().find((n) => (n.title || '').trim().toLowerCase() === k); };
  const ui = () => A.ui.brain || (A.ui.brain = { q: '', tag: '', pane: 'edit', confirm: null });

  /* ---------- reading links and tags out of a note ---------- */
  const stripCode = (s) => String(s || '').replace(/```[\s\S]*?```/g, ' ').replace(/`[^`\n]*`/g, ' ');
  const linksOf = (n) => {
    const out = [], re = /\[\[([^\]|\n]+)(?:\|[^\]\n]+)?\]\]/g; const body = stripCode(n.body); let m;
    while ((m = re.exec(body))) { const t = m[1].trim(); if (t && out.indexOf(t) < 0) out.push(t); }
    return out;
  };
  const tagsOf = (n) => {
    const out = [], re = /(^|[\s(])#([A-Za-z][\w/-]*)/g; const body = stripCode(n.body); let m;
    while ((m = re.exec(body))) { const t = m[2].toLowerCase(); if (out.indexOf(t) < 0) out.push(t); }
    return out;
  };
  const backlinksOf = (n) => { const k = (n.title || '').trim().toLowerCase(); return notes().filter((o) => o.id !== n.id && linksOf(o).some((t) => t.toLowerCase() === k)); };
  const allTags = () => { const c = {}; notes().forEach((n) => tagsOf(n).forEach((t) => { c[t] = (c[t] || 0) + 1; })); return Object.keys(c).sort().map((t) => [t, c[t]]); };
  A.brain = { notes, byId, byTitle, linksOf, tagsOf, backlinksOf, allTags };

  /* ---------- Markdown to safe HTML ----------
     Maths: $x^2 + 1$ anywhere is drawn by A.mathHtml, and in a note tagged #maths all plain text is (see docs/question-format.md). */
  let mathsNote = false;
  const mathOf = (s) => (A.mathHtml ? A.mathHtml(s) : esc(s));
  const inline = (raw) => {
    const tok = [];
    const keep = (html) => { tok.push(html); return '\u0001' + (tok.length - 1) + '\u0001'; };
    let t = String(raw);
    t = t.replace(/`([^`\n]+)`/g, (m, c) => keep('<code>' + esc(c) + '</code>'));
    t = t.replace(/\$(?!\s)([^$\n]*[^$\s])\$/g, (m, c) => keep('<span class="mth">' + mathOf(c) + '</span>'));
    t = t.replace(/\[\[([^\]|\n]+)(?:\|([^\]\n]+))?\]\]/g, (m, target, alias) => {
      const hit = byTitle(target), label = esc((alias || target).trim());
      return keep(hit ? '<a class="wl" href="#/brain/' + hit.id + '">' + label + '</a>' : '<a class="wl un" href="#/brain" data-act="bnMake" data-title="' + esc(target.trim()) + '" title="Not written yet. Tap to create it">' + label + '</a>');
    });
    t = t.replace(/\[([^\]\n]+)\]\((https?:\/\/[^\s)]+)\)/g, (m, label, url) => keep('<a href="' + esc(url) + '" target="_blank" rel="noopener noreferrer">' + esc(label) + '</a>'));
    t = t.replace(/(^|[\s(])#([A-Za-z][\w/-]*)/g, (m, pre, tag) => pre + keep('<a class="tg" href="#/brain" data-act="bnTag" data-tag="' + esc(tag.toLowerCase()) + '">#' + esc(tag) + '</a>'));
    t = mathsNote ? mathOf(t) : esc(t);
    t = t.replace(/\*\*([^*\n]+)\*\*/g, '<strong>$1</strong>').replace(/(^|[^*])\*([^*\n]+)\*(?!\*)/g, '$1<em>$2</em>').replace(/~~([^~\n]+)~~/g, '<s>$1</s>');
    return t.replace(/\u0001(\d+)\u0001/g, (m, i) => tok[+i]);
  };

  const md = (src) => {
    mathsNote = /(^|\s)#maths\b/i.test(stripCode(src));
    const lines = String(src || '').replace(/\r/g, '').split('\n');
    let html = '', i = 0, para = [];
    const flush = () => { if (para.length) { html += '<p>' + para.map(inline).join('<br>') + '</p>'; para = []; } };
    while (i < lines.length) {
      const line = lines[i];
      if (/^```/.test(line)) { flush(); const buf = []; i++; while (i < lines.length && !/^```/.test(lines[i])) buf.push(lines[i++]); i++; html += '<pre><code>' + esc(buf.join('\n')) + '</code></pre>'; continue; }
      if (!line.trim()) { flush(); i++; continue; }
      let m;
      if ((m = line.match(/^(#{1,4})\s+(.*)$/))) { flush(); html += '<h' + m[1].length + '>' + inline(m[2]) + '</h' + m[1].length + '>'; i++; continue; }
      if (/^\s*(---+|\*\*\*+)\s*$/.test(line)) { flush(); html += '<hr>'; i++; continue; }
      if (/^>\s?/.test(line)) { flush(); const buf = []; while (i < lines.length && /^>\s?/.test(lines[i])) buf.push(lines[i++].replace(/^>\s?/, '')); html += '<blockquote>' + buf.map(inline).join('<br>') + '</blockquote>'; continue; }
      if (/^\s*\|.*\|\s*$/.test(line) && i + 1 < lines.length && /^\s*\|?[\s:|-]+\|[\s:|-]*$/.test(lines[i + 1])) {
        flush(); const cells = (l) => l.trim().replace(/^\||\|$/g, '').split('|').map((c) => c.trim());
        const head = cells(line); i += 2; let rows = '';
        while (i < lines.length && /^\s*\|.*\|\s*$/.test(lines[i])) { rows += '<tr>' + cells(lines[i]).map((c) => '<td>' + inline(c) + '</td>').join('') + '</tr>'; i++; }
        html += '<div class="tbl"><table><thead><tr>' + head.map((c) => '<th>' + inline(c) + '</th>').join('') + '</tr></thead><tbody>' + rows + '</tbody></table></div>'; continue;
      }
      if (/^\s*([-*+]|\d+\.)\s+/.test(line)) {
        flush(); const stack = [];
        while (i < lines.length && /^\s*([-*+]|\d+\.)\s+/.test(lines[i])) {
          const mm = lines[i].match(/^(\s*)([-*+]|\d+\.)\s+(.*)$/), depth = Math.floor(mm[1].replace(/\t/g, '  ').length / 2), ord = /\d/.test(mm[2]), tag = ord ? 'ol' : 'ul';
          while (stack.length > depth + 1) html += '</li></' + stack.pop() + '>';
          if (stack.length === depth + 1) html += '</li>'; else { while (stack.length < depth + 1) { html += '<' + tag + '>'; stack.push(tag); } }
          let text = mm[3], box = '';
          const cb = text.match(/^\[([ xX])\]\s+(.*)$/);
          if (cb) { box = '<input type="checkbox" data-act="bnTick" data-line="' + i + '" ' + (cb[1] === ' ' ? '' : 'checked') + ' aria-label="Done">'; text = cb[2]; }
          html += '<li' + (cb ? ' class="task"' : '') + '>' + box + inline(text); i++;
        }
        while (stack.length) html += '</li></' + stack.pop() + '>';
        continue;
      }
      para.push(line); i++;
    }
    flush(); return html || '<p class="muted">Nothing here yet.</p>';
  };
  A.md = md;

  /* ---------- starter notes ---------- */
  const SEEDS = [
    ['How Areté works', '#guide #claude\n\n# How Areté works\nAreté is my personal A level revision app: Maths (Edexcel 9MA0), Computer Science (Eduqas) and Economics (AQA). It rates me like a chess player, one rating per topic, and turns revising into a race.\n\n## The parts\n- **Home:** my next move, the season banner and my streak.\n- **Qualifying:** timed questions against 22 simulated drivers. See [[How qualifying works]].\n- **Sessions:** I log real study time. Hours logged are the race in the championship.\n- **Drivers:** the championship (qualifying points plus study-time points), power rankings by subject and the teams.\n- **Brain:** these notes. Markdown, with #tags and [[links]].\n- **Claude:** where Claude and Areté meet. The connector lets Claude read my data and leave questions and notes.\n- **Lyceum and Paddock:** not built yet. Lyceum is the get-smarter track, Paddock the daily briefing and timetable.\n- **Settings:** extra time, penalties, exam dates, targets, cloud sync and the question bank.\n\n## Ratings\nEvery topic has an Elo style rating. Beating a question rated above me raises it a lot, beating an easy one barely moves it, and failing an easy one costs a lot. Questions have ratings too, and they drift as I answer them, so a badly labelled question corrects itself over time. Difficulty labels: easy 1200, standard 1500, hard 1800, exam 2000, stretch 2300.\n\n## The question bank\nEverything in Qualifying is served from the question bank. Questions arrive through the connector (add_questions) or by pasting JSON in Settings, then Question bank. The bank is how Claude feeds the app. Question types: mcq, exam (written, marked by me against a mark scheme), num, short, self and trace (computer science trace tables). Economics and Computer Science questions can carry diagrams or code.\n\n## The season\nSeason 1 started on Wednesday 9 December 2026 (reset that day). Rounds run Monday to Sunday. Race points go to the top ten by study hours in the round (25, 18, 15, 12, 10, 8, 6, 4, 2, 1). My best ranked qualifying weekend of the round scores 10 for pole down to 1 for P10. The rivals log hours day by day, so the board moves even on days I log nothing.\n\n## Claude and the connector\nClaude can: read my overview (arete_overview), count my bank by topic and difficulty (bank_summary), read my notes (read_notes), add questions (add_questions) and add notes (add_note). Items go to an inbox and appear in the app after its next sync. I can see what arrived under "Claude left in Areté" on the Claude page. Questions that fail the app\'s checks are skipped and listed there with a reason.\n\nSee [[How qualifying works]], [[Paper-writing guide]] and [[December assessment]].\n'],
    ['How qualifying works', '#guide #claude #qualifying\n\n# How qualifying works\nQualifying is timed question practice against 22 cars (me, my ghost "You, last month", and 20 simulated drivers). It is built on F1 qualifying. I want the questions to be A* level, because the real tests are.\n\n## Ranked weekends\nQualifying is Ranked only (Normal laps were removed in December 2026). For a full exam-style paper on one topic I use Topic papers.\n- **Ranked weekend:** three knockout segments against the field. Q1 is 22 cars and the slowest 6 go out (16 stay). Q2 is 16 cars and the slowest 6 go out (10 stay). Q3 is 10 cars for pole.\n\n## Questions per segment\n- **Exam format:** about 6 marks in Q1, 8 in Q2 and 10 in Q3. Quick weekend: 1 question per segment.\n- **Multiple choice:** 3 to 5 questions per segment.\n- **Difficulty ladder:** each segment picks the questions nearest a target rating. Q1 is about 1450 (easy to standard), Q2 about 1650 (standard to hard) and Q3 about 1850 (hard to exam). So the bank needs a real spread, and plenty of hard and exam questions, or Q3 is too easy.\n\n## How I am timed and ranked\n- Par is about 72 seconds per exam mark and 50 seconds per multiple choice question. The time limit is 2.5 times par, because qualifying is about speed. Hit the limit and it is a DNF.\n- Missing marks adds a penalty: 90 seconds per missed exam mark (adjustable, 60 to 120) and 60 seconds per wrong multiple choice answer. A missed mark must cost more than the time it takes to earn one, or skipping questions would win.\n- I have extra time in exams, so my clock is divided by my extra time factor before it is ranked.\n- Exam questions are marked by me against the mark scheme, ticked in front of the stewards, and the marks are final once submitted.\n- Rivals are simulated from their own ratings. Some are sober (fast), some bored, some hammered (blunders). Their form is rolled every weekend.\n\n## Live timing and second attempts\nAfter my lap, live timing shows the field finishing. Rivals set times and go again, so my position can change, for example from P14 to P16. In Q1 I get a second attempt if I am below the cut, and in Q3 if I am not on pole. The second attempt uses fresh questions at the same difficulty. My best time counts. A DNF on the first attempt also allows a second. There is no second attempt in Q2.\n\n## Cooldown and ratings\nQuestions I have seen are not served again for two weeks where the bank has enough others, so the bank needs depth: ideally 30 to 40 questions per topic, about a quarter easy or standard, a quarter standard or hard and half hard or exam. Every answered question counts towards my topic rating. Points: pole is 10 championship points, P2 is 9, down to 1 for P10.\n\n## What Claude should aim for\nWrite questions that fit these segments, are verified, are hard enough for an A*, and fill the gaps shown by bank_summary. See [[How Areté works]] and the [[Paper-writing guide]].\n'],
    ['Brain guide', '#guide\n\n# Brain guide\nThis is the home note. Notes are plain Markdown. Link one note to another with double brackets, like [[Paper-writing guide]], and tag with a hash, like #maths. The graph builds itself from the links.\n\n## Start here\n- [[Paper-writing guide]]: how Claude should write my practice questions\n- [[Maths topic map]]: every Edexcel topic ID\n- [[December assessment]]: what the next test covers\n- [[Mistakes log]]: marks I lost and why\n- [[Reference papers]]: real papers, split into questions\n'],
    ['Paper-writing guide', '#claude #guide #maths\n\n# Paper-writing guide\nHow Claude should write Edexcel A Level Maths (9MA0) practice questions for me. Read this before writing any.\n\n## Format\n- Exam wording: "Show that", "Hence", "Find the exact value of", "Solve, for 0 ≤ x < 360°".\n- State the accuracy, units, degrees or radians, intervals and constraints.\n- Give the marks for each part, and a mark scheme in Edexcel style: M1, dM1, A1, A1ft, B1, with notes (cao, cso, oe, awrt, isw).\n- Add alternative method rows where there is a common second method. Aim for about half AO1, a quarter AO2 and a quarter AO3.\n- Pace is about 1.2 minutes per mark. I get extra time in school tests.\n\n## Difficulty levels\n1. Easiest: 2 to 5 marks, one technique, fully structured.\n2. Standard: 5 to 8 marks, two linked parts.\n3. Hard: 8 to 12 marks, "hence" chains, some unstructured parts.\n4. Hardest: 10 to 15 marks, little scaffolding, unfamiliar presentation, synoptic. Harder through reasoning, never through off-spec content or ugly arithmetic.\n\nIf I do not say, build from levels 1 and 2 up to 3 and 4.\n\n## Stay on spec\n- Partial fractions: up to three terms, denominators at most a squared linear factor.\n- Implicit and parametric differentiation: first derivative only.\n- Integration: parts may repeat, no reduction formulae, one substitution only.\n- Binomial with rational n: state or ask about validity.\n- Statistics: normal and binomial tests only, no central limit theorem.\n- Mechanics: g = 9.8 unless told otherwise.\n\nCheck topics against the [[Maths topic map]].\n\n## Every answer is verified\n- Work out each answer independently with computer algebra or numbers. Never copy the mark scheme as the check.\n- Check every value in the mark scheme, not only the final answers.\n- Use two methods where possible, and count the solutions across the whole interval.\n- If a question cannot be verified, label it unverified.\n\n## Making it mine\n- Aim at the slips in my [[Mistakes log]].\n- Use two or three real questions from [[Reference papers]] as style samples.\n'],
    ['Maths topic map', '#maths #spec\n\n# Maths topic map\nEdexcel A Level Maths topic IDs. Ask for papers by ID.\n\n## Pure\n- 1.1.0 Methods of proof\n- 1.2.0 Indices, 1.2.1 Surds, 1.2.2 Quadratics, 1.2.3 Simultaneous equations, 1.2.4 Inequalities, 1.2.5 Polynomials\n- 1.2.6 Graphs of functions, 1.2.7 Composite and inverse functions, 1.2.8 Transformations, 1.2.9 Partial fractions, 1.2.10 Functions in modelling\n- 1.3.0 Straight lines, 1.3.1 Circles, 1.3.2 Parametric equations, 1.3.3 Parametric modelling\n- 1.4.0 Binomial expansion, 1.4.1 Sequences, 1.4.2 Sigma notation, 1.4.3 Arithmetic series, 1.4.4 Geometric series, 1.4.5 Sequences in modelling, 1.4.6 Binomial expansion, rational n (Year 2)\n- 1.5.0 Sine and cosine rules, area, radians, 1.5.1 Small angle approximations, 1.5.2 Trig graphs and exact values, 1.5.3 Reciprocal and inverse trig, 1.5.4 Identities, 1.5.5 Addition, double angle and harmonic form, 1.5.6 Solving trig equations, 1.5.7 Trig proofs, 1.5.8 Trig in context\n- 1.6.0 Exponential functions, 1.6.1 Exponential model, 1.6.2 Logarithms, 1.6.3 Laws of logs, 1.6.4 Exponential equations, 1.6.5 Log graphs, 1.6.6 Growth and decay\n- 1.7.0 First principles and second derivative, 1.7.1 Standard functions, 1.7.2 Applications, 1.7.3 Chain, product and quotient, 1.7.4 Implicit and parametric, 1.7.5 Constructing differential equations\n- 1.8.0 Fundamental theorem, 1.8.1 Standard integrals, 1.8.2 Definite integrals and areas, 1.8.3 Limit of a sum, 1.8.4 Integration by substitution, 1.8.7 Integration by parts, 1.8.5 Partial fractions in integration, 1.8.6 Differential equations\n- 1.9.0 Locating roots, 1.9.1 Iteration, 1.9.2 Newton-Raphson, 1.9.3 Trapezium rule, 1.9.4 Numerical methods in context\n- 1.10.0 Vectors in 2D and 3D, 1.10.1 Magnitude and direction, 1.10.2 Operations, 1.10.3 Position vectors, 1.10.4 Vector problem solving\n\n## Statistics\n- 2.1.0 Populations and sampling\n- 2.2.0 Single-variable diagrams, 2.2.1 Scatter and regression, 2.2.2 Central tendency and variation, 2.2.3 Outliers and cleaning\n- 2.3.0 Mutually exclusive and independent, 2.3.1 Conditional probability, 2.3.2 Modelling with probability\n- 2.4.0 Binomial, 2.4.1 Normal, 2.4.2 Selecting distributions\n- 2.5.0 Language of testing, 2.5.1 Binomial proportion test, 2.5.2 Normal mean test\n\n## Mechanics\n- 3.6.0 SI units\n- 3.7.0 Language of kinematics, 3.7.1 Kinematic graphs, 3.7.2 Constant acceleration, 3.7.3 Calculus in kinematics, 3.7.4 Projectiles\n- 3.8.0 Newton\'s first law, 3.8.1 Newton\'s second law, 3.8.2 Weight and gravity, 3.8.3 Third law and connected particles, 3.8.4 Resultant forces, 3.8.5 Friction\n- 3.9.0 Moments\n'],
    ['December assessment', '#test #maths\n\n# December assessment\n- **When:** my final Maths lesson in the week beginning 7 December.\n- **Length:** 50 minutes, 40 marks, graded A* to U. I have extra time.\n\n## Topics\n- Differentiation: chain, product and quotient rule (1.7.3)\n- Implicit differentiation (1.7.4)\n- Binomial expansions (1.4.0)\n- Sequences and series (1.4.1 to 1.4.4)\n- Integration by substitution (1.8.4)\n- The normal distribution (2.4.1). One short question, most classes have only just started it.\n\n## Plan\n- [ ] One short paper per topic\n- [ ] Two full 40 mark papers, timed\n- [ ] Fix every slip in the [[Mistakes log]]\n\nSee the [[Paper-writing guide]] and the [[Maths topic map]].\n'],
    ['Mistakes log', '#maths #mistakes\n\n# Mistakes log\nOne row for every mark I lose: the question, what went wrong and the fix. Claude reads this to aim new questions at my slips.\n\n| Date | Topic | What went wrong | Fix |\n|---|---|---|---|\n| | | | |\n\nRelated: [[December assessment]]\n'],
    ['Reference papers', '#reference\n\n# Reference papers\nReal papers split into single questions. Claude uses two or three of them as style samples when it writes new ones, so I keep each paper as its own note, named like [[Edexcel 2023 Paper 1]] or [[School November test]].\n\n## How to add one\n1. Upload the PDF or photos to Claude.\n2. Ask it to split the paper into the layout below, one question at a time.\n3. Paste the result into a new note and tag it #reference.\n\n## Layout for each question\n- **Source:** Edexcel 2023 Paper 1, Q7\n- **Topic ID:** 1.7.3\n- **Marks:** 5\n- **Question:** the wording\n- **Mark scheme:** M1, A1 and so on\n\nSee the [[Maths topic map]] for the topic IDs.\n']
  ];
  const FORMAT_NOTE = ['Question format', "#guide #claude #format\n\n# Question format\nHow to write questions for Areté so they import cleanly. Read this before every batch, with [[How qualifying works]] and the subject style guide.\n\n## Sending\nSend a JSON array to add_questions, 10 to 15 items at a time. Every item needs: \"type\", \"subject\" (maths, cs or econ), \"topic\" (the exact name from arete_overview), \"subtopic\" (a short, broad label that several questions share, never one named after a single question. For Maths use the broad names in docs/question-format.md, for example \"Chain rule\", \"Product rule\", \"Quotient rule\" or \"Mixed and proving\", copied exactly. A finer label can go in an optional \"detail\" field, for example \"detail\":\"Negative powers\"), \"q\" (the question), \"difficulty\" (easy, standard, hard, exam or stretch) and \"explanation\" (a short note shown after). Plain text only, no LaTeX: write x^2 for powers, D_1 for subscripts, sqrt(x) for roots.\n\n## Types\n- **mcq:** \"options\" (2 to 6 strings) and \"answer\" (the index of the correct option, starting at 0).\n- **exam:** a written question marked against a scheme. Give \"marks\" and \"scheme\" as rows [[\"M1\",\"method\"],[\"A1\",\"answer\"]]. For Economics use one row per mark, or per link in a chain: [[\"1\",\"Market failure identified\"],[\"1\",\"Subsidy lowers the cost of R&D\"],[\"1\",\"More R&D raises productivity\"],[\"1\",\"LRAS shifts right\"]]. For a question with parts use \"parts\":[{\"label\":\"a\",\"q\":\"...\",\"scheme\":[...]},{\"label\":\"b\",\"q\":\"...\",\"scheme\":[...]}] instead of \"scheme\". A short exam question can be 2 to 6 marks. Hard does not have to mean 15 or 25 marks.\n- **num:** \"answer\" is a number, with optional \"tolerance\". Areté marks it itself.\n- **short:** \"answer\" is a word or phrase, with alternatives separated by |, for example \"merge sort|mergesort\". Areté marks it itself.\n- **self:** written, with \"scheme\" as a list of mark point strings. I mark it myself.\n- **trace** (Computer Science trace tables): \"code\" as a list of lines, and \"trace\":{\"cols\":[\"i\",\"total\"],\"rows\":[[\"1\",\"1\"],[\"2\",\"3\"]],\"fill\":[1],\"print\":\"6\"}. \"fill\" lists the columns I must fill in. The other columns are shown.\n\n## Code\nFor any question that shows code or pseudocode add \"code\":[\"line 1\",\"line 2\"]. Indent with spaces inside the strings.\n\n## Diagrams\nAdd a \"diagram\" object and Areté draws it. There are three kinds.\n\n**axes** (Economics: supply and demand, AD/AS, LRAS). Coordinates run from 0 to 100 on both axes. Curves are straight lines through two points, so a vertical line is LRAS, for example pts [[60,0],[60,100]]. Example:\n\"diagram\":{\"type\":\"axes\",\"alt\":\"Demand shifting right\",\"xLabel\":\"Quantity\",\"yLabel\":\"Price\",\"curves\":[{\"id\":\"S\",\"label\":\"S\",\"pts\":[[8,12],[92,86]],\"color\":\"#7FD4B5\"},{\"id\":\"D1\",\"label\":\"D1\",\"pts\":[[8,86],[92,12]],\"color\":\"#E7EEF0\"},{\"id\":\"D2\",\"label\":\"D2\",\"pts\":[[26,90],[100,25]],\"color\":\"#B9ADFF\"}],\"shifts\":[{\"from\":\"D1\",\"to\":\"D2\"}],\"points\":[{\"label\":\"E1\",\"intersect\":[\"S\",\"D1\"],\"guides\":true,\"yTick\":\"P1\",\"xTick\":\"Q1\"},{\"label\":\"E2\",\"intersect\":[\"S\",\"D2\"],\"guides\":true,\"yTick\":\"P2\",\"xTick\":\"Q2\"}]}\nFields: \"curves\" ({id, label, pts, color, dashed:true for a dashed line}), \"shifts\" (an arrow from one curve to another), and \"points\" (where two curves intersect, with optional guide lines and axis labels via \"guides\", \"yTick\" and \"xTick\"). For AD/AS use curves AD, SRAS and a vertical LRAS, and a \"shifts\" entry for a shift.\n\n**svg** (anything curved, such as a PPF or cost curves, which axes cannot draw): \"diagram\":{\"type\":\"svg\",\"alt\":\"PPF shifting outwards\",\"svg\":\"<svg viewBox='0 0 380 290'>...</svg>\"}. Draw on a dark background with light strokes (#E7EEF0 for lines, #8DA3AB for the axes, #F0A89F for highlights). No scripts.\n\n**logic** (Computer Science circuits): gates AND, OR and NOT, for example\n\"diagram\":{\"type\":\"logic\",\"alt\":\"AND, NOT and OR gates\",\"inputs\":[{\"id\":\"A\",\"y\":40},{\"id\":\"B\",\"y\":80},{\"id\":\"C\",\"y\":150}],\"gates\":[{\"id\":\"g1\",\"type\":\"AND\",\"x\":120,\"y\":40,\"from\":[\"A\",\"B\"]},{\"id\":\"g2\",\"type\":\"NOT\",\"x\":120,\"y\":130,\"from\":[\"C\"]},{\"id\":\"g3\",\"type\":\"OR\",\"x\":250,\"y\":85,\"from\":[\"g1\",\"g2\"]}],\"output\":{\"from\":\"g3\",\"label\":\"Q\"}}\n\n## Difficulty\neasy is 1200, standard 1500, hard 1800, exam 2000 and stretch 2300. Label by the reasoning needed, not the topic. Aim for a spread in every topic: about a quarter easy or standard, a quarter standard or hard and half hard or exam.\n\n## Rules\n- Work out every answer yourself before sending, and check mark schemes and diagrams.\n- Use topic names exactly as arete_overview gives them.\n- Write original questions in the style of the real papers, not copies.\n- If Areté skips an item, the reason is shown on the Claude page. Fix it and resend.\n"];
  const RETRY_SECTION = "\n\n## Retry and repeats\n- A question I score under 70% on is flagged as missed. A missed question rests for a few laps and at least a day, then Ranked weekends push it near the front.\n- Repeat after: how long before a question I got right can return. It is a setting per subject (2 weeks for Maths and Computer Science, 1 day for Economics by default).\n- A question I saw in the last two weeks counts for 40% towards my topic rating, because I may remember it. Ranked weekends also bring missed questions back into the pool, at that lower weight, but do not prioritise them.\n- Short hard chains (4 to 6 marks, one chain, marked link by link) are good for Economics drilling. Ask for plenty of them on one topic.\n";
  SEEDS.push(FORMAT_NOTE);

  /* ---------- the page ---------- */
  const snippet = (n) => {
    const l = String(n.body || '').split('\n').map((x) => x.trim()).filter((x) => x && !/^#{1,6}\s/.test(x) && !/^(#[\w/-]+\s*)+$/.test(x) && !/^\|?[\s:|-]+$/.test(x))[0] || '';
    return l.replace(/^([-*+>]|\d+\.)\s+/, '').replace(/[*_`\[\]|]/g, '').slice(0, 80);
  };
  const matches = (n) => {
    const u = ui(), q = u.q.trim().toLowerCase();
    if (u.tag && tagsOf(n).indexOf(u.tag) < 0) return false;
    return !q || (n.title || '').toLowerCase().indexOf(q) >= 0 || (n.body || '').toLowerCase().indexOf(q) >= 0;
  };
  const listHtml = (curId) => {
    const rows = notes().filter(matches).sort((a, b) => b.updated - a.updated);
    if (!rows.length) return '<p class="note" style="padding:6px 4px">' + (notes().length ? 'No notes match.' : 'No notes yet.') + '</p>';
    return rows.map((n) => '<a class="bn-item' + (n.id === curId ? ' on' : '') + '" href="#/brain/' + n.id + '" data-id="' + n.id + '"><b>' + esc(n.title || 'Untitled') + '</b><span>' + esc(snippet(n)) + '</span></a>').join('');
  };
  const BAR = [['bold', 'B', 'Bold'], ['italic', 'I', 'Italic'], ['h', 'H', 'Heading'], ['ul', '•', 'Bullet list'], ['task', '☐', 'Checklist'], ['link', '[[ ]]', 'Link to a note'], ['tag', '#', 'Tag'], ['code', '</>', 'Code'], ['quote', '❝', 'Quote']];

  const sideHtml = (curId) => {
    const tags = allTags(), u = ui();
    return '<aside class="bn-side"><div class="bn-sh"><input id="bn-q" type="search" placeholder="Search notes" aria-label="Search notes" value="' + esc(u.q) + '"><button class="btn sm" data-act="bnNew">New</button></div>' +
      (tags.length ? '<div class="bn-tags">' + tags.map((t) => '<button class="chip' + (u.tag === t[0] ? ' on' : '') + '" data-act="bnTag" data-tag="' + esc(t[0]) + '">#' + esc(t[0]) + ' <small>' + t[1] + '</small></button>').join('') + '</div>' : '') +
      '<div class="bn-list" id="bn-list">' + listHtml(curId) + '</div>' +
      '<div class="bn-foot"><a class="btn ghost sm" href="#/brain/graph' + (curId ? '/' + curId : '') + '">Graph</a><label class="btn ghost sm" style="cursor:pointer">Import .md<input type="file" accept=".md,.txt,text/markdown,text/plain" multiple data-act="bnImport" style="display:none"></label>' +
      '<button class="btn ghost sm" data-act="bnSeed">' + (notes().length ? 'Add missing starter notes' : 'Add starter notes') + '</button></div></aside>';
  };

  const metaHtml = (n) => {
    const out = linksOf(n), back = backlinksOf(n), tags = tagsOf(n);
    return '<div class="bn-meta"><div><span class="label">Linked from</span>' + (back.length ? '<div class="bn-chips">' + back.map((b) => '<a class="chip" href="#/brain/' + b.id + '">' + esc(b.title) + '</a>').join('') + '</div>' : '<p class="note">Nothing links here yet.</p>') + '</div>' +
      '<div><span class="label">Links to</span>' + (out.length ? '<div class="bn-chips">' + out.map((t) => { const h = byTitle(t); return h ? '<a class="chip" href="#/brain/' + h.id + '">' + esc(h.title) + '</a>' : '<button class="chip un" data-act="bnMake" data-title="' + esc(t) + '" title="Not written yet">' + esc(t) + '</button>'; }).join('') + '</div>' : '<p class="note">No links yet. Type [[ to link a note.</p>') + '</div>' +
      '<div><span class="label">Tags</span>' + (tags.length ? '<div class="bn-chips">' + tags.map((t) => '<button class="chip" data-act="bnTag" data-tag="' + esc(t) + '">#' + esc(t) + '</button>').join('') + '</div>' : '<p class="note">None. Type #maths anywhere.</p>') + '</div></div>';
  };

  const editorHtml = (n) => {
    const u = ui(), confirming = u.confirm === n.id;
    return '<article class="bn-main"><div class="panel bn-ed" data-id="' + n.id + '"><div class="bn-top"><a class="btn ghost sm bn-back" href="#/brain">All notes</a>' +
      '<input id="bn-title" class="bn-title" value="' + esc(n.title) + '" aria-label="Note title" maxlength="120" placeholder="Untitled">' +
      '<div class="bn-act"><a class="btn ghost sm" href="#/brain/graph/' + n.id + '">Graph</a><button class="btn ghost sm" data-act="bnExport">Export</button><button class="btn ghost sm" data-act="bnDel" style="color:var(--down)">' + (confirming ? 'Tap again to delete' : 'Delete') + '</button></div></div>' +
      '<div class="bn-seg" role="group" aria-label="View"><button class="' + (u.pane === 'edit' ? 'on' : '') + '" data-act="bnPane" data-p="edit">Write</button><button class="' + (u.pane === 'view' ? 'on' : '') + '" data-act="bnPane" data-p="view">Preview</button></div>' +
      '<div class="bn-panes ' + (u.pane === 'view' ? 'show-view' : 'show-edit') + '"><div class="bn-edit"><div class="bn-bar" role="toolbar" aria-label="Formatting">' + BAR.map((b) => '<button type="button" data-act="bnFmt" data-k="' + b[0] + '" aria-label="' + b[2] + '">' + b[1] + '</button>').join('') + '</div>' +
      '<textarea id="bn-body" spellcheck="true" aria-label="Note" placeholder="Write in Markdown. Use [[ to link a note and #tags anywhere.">' + esc(n.body) + '</textarea><div id="bn-sug" class="bn-sug" hidden></div></div>' +
      '<div class="bn-prev md" id="bn-prev">' + md(n.body) + '</div></div>' + '<div id="bn-meta">' + metaHtml(n) + '</div>' +
      '<p class="note" style="margin:0">Edited ' + new Date(n.updated).toLocaleString('en-GB', { day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' }) + '. Saved on this device and synced when you are signed in.</p></div></article>';
  };

  /* ---------- the graph ---------- */
  const layout = (nodes, edges, W, H) => {
    const n = nodes.length; if (!n) return;
    const deg = nodes.map(() => 0); edges.forEach((e) => { deg[e[0]]++; deg[e[1]]++; });
    const act = nodes.filter((d, i) => deg[i] > 0), orph = nodes.filter((d, i) => deg[i] === 0);
    act.forEach((d, i) => { const a = (2 * Math.PI * i) / act.length; d.x = W / 2 + Math.cos(a) * W * 0.25; d.y = H / 2 + Math.sin(a) * H * 0.25; d.vx = 0; d.vy = 0; });
    const k = Math.sqrt((W * H) / Math.max(act.length, 1)) * 0.5;
    for (let it = 0; it < 320; it++) {
      const cool = 1 - it / 320;
      for (let i = 0; i < act.length; i++) for (let j = i + 1; j < act.length; j++) {
        const dx = act[i].x - act[j].x, dy = act[i].y - act[j].y, d2 = dx * dx + dy * dy + 0.5, f = (k * k) / d2;
        act[i].vx += dx * f * 0.05; act[i].vy += dy * f * 0.05; act[j].vx -= dx * f * 0.05; act[j].vy -= dy * f * 0.05;
      }
      edges.forEach((e) => { const a = nodes[e[0]], b = nodes[e[1]], dx = b.x - a.x, dy = b.y - a.y, d = Math.sqrt(dx * dx + dy * dy) + 0.01, f = (d - k) * 0.002 * d; a.vx += (dx / d) * f; a.vy += (dy / d) * f; b.vx -= (dx / d) * f; b.vy -= (dy / d) * f; });
      act.forEach((d) => { d.vx += (W / 2 - d.x) * 0.01; d.vy += (H / 2 - d.y) * 0.01; d.x += Math.max(-12, Math.min(12, d.vx)) * cool; d.y += Math.max(-12, Math.min(12, d.vy)) * cool; d.vx *= 0.6; d.vy *= 0.6; });
    }
    // fit the linked notes into the middle of the frame, keeping their proportions
    let radius = 0;
    if (act.length) {
      const xs = act.map((d) => d.x), ys = act.map((d) => d.y), x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs), y0 = Math.min.apply(null, ys), y1 = Math.max.apply(null, ys);
      const room = orph.length ? 0.68 : 0.9, sc = Math.min(x1 > x0 ? (W * room - 120) / (x1 - x0) : 1, y1 > y0 ? (H * room - 80) / (y1 - y0) : 1, 2.2), cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
      act.forEach((d) => { d.x = W / 2 + (d.x - cx) * sc; d.y = H / 2 + (d.y - cy) * sc; radius = Math.max(radius, Math.hypot(d.x - W / 2, d.y - H / 2)); });
    }
    // notes with no links wait on a ring around the cluster
    const R = act.length ? Math.min(radius + 80, Math.min(W, H) * 0.46) : Math.min(W, H) * 0.3;
    orph.forEach((d, i) => { const a = -Math.PI / 4 + (2 * Math.PI * i) / Math.max(orph.length, 1); d.x = Math.max(70, Math.min(W - 70, W / 2 + Math.cos(a) * R * 1.45)); d.y = Math.max(40, Math.min(H - 40, H / 2 + Math.sin(a) * R)); });
  };
  const graphPage = (focusId) => {
    const list = notes(), W = 900, H = 580, nodes = list.map((n) => ({ id: n.id, title: n.title || 'Untitled', deg: 0 })), idx = {}; nodes.forEach((d, i) => { idx[d.id] = i; });
    const edges = [], seen = {};
    list.forEach((n, i) => linksOf(n).forEach((t) => { const h = byTitle(t); if (h && h.id !== n.id) { const j = idx[h.id], key = Math.min(i, j) + '-' + Math.max(i, j); if (!seen[key]) { seen[key] = 1; edges.push([i, j]); nodes[i].deg++; nodes[j].deg++; } } }));
    layout(nodes, edges, W, H);
    const few = nodes.length <= 30;
    const svg = '<svg id="bn-graph" viewBox="0 0 ' + W + ' ' + H + '" role="img" aria-label="Graph of your notes and the links between them">' +
      '<g class="ge">' + edges.map((e) => '<line data-a="' + nodes[e[0]].id + '" data-b="' + nodes[e[1]].id + '" x1="' + nodes[e[0]].x.toFixed(1) + '" y1="' + nodes[e[0]].y.toFixed(1) + '" x2="' + nodes[e[1]].x.toFixed(1) + '" y2="' + nodes[e[1]].y.toFixed(1) + '"/>').join('') + '</g>' +
      '<g class="gn">' + nodes.map((d) => '<a href="#/brain/' + d.id + '"><g class="node' + (d.id === focusId ? ' focus' : '') + '" data-n="' + d.id + '" transform="translate(' + d.x.toFixed(1) + ',' + d.y.toFixed(1) + ')"><circle class="hit" r="16"/><circle r="' + (4 + Math.min(d.deg, 8)) + '"/><text y="' + (18 + Math.min(d.deg, 8)) + '" text-anchor="middle" class="' + (few || d.id === focusId ? 'show' : '') + '">' + esc(d.title.length > 26 ? d.title.slice(0, 25) + '…' : d.title) + '</text><title>' + esc(d.title) + '</title></g></a>').join('') + '</g></svg>';
    return '<section><div class="label">The Brain</div><div style="display:flex;justify-content:space-between;align-items:flex-end;gap:14px;flex-wrap:wrap"><h1 class="h1" style="margin-top:6px">Graph</h1><div style="display:flex;gap:10px"><a class="btn ghost sm" href="#/brain' + (focusId ? '/' + focusId : '') + '">Back to notes</a></div></div></section>' +
      '<section class="panel bn-gp" style="padding:8px">' + (list.length ? svg : '<p class="note" style="padding:24px">No notes yet. Add some in the Brain and the links between them draw themselves here.</p>') + '</section>' +
      '<p class="note" style="margin:0">' + list.length + ' notes, ' + edges.length + ' links. Hover a note to light up what it connects to. Tap one to open it.</p>';
  };

  /* ---------- exam knowledge from the repo ----------
     brain-knowledge.json (built by tools/brain-knowledge/build.mjs from docs/) holds the replication guides and paper
     breakdowns as notes. Each new version adds missing notes and refreshes the ones it wrote before, unless they were
     edited here since. A note with the same title written by hand is only replaced if it is an older copy of the same
     repo file. With sync on it waits for this session's first sync, so two devices never add the notes twice. */
  const sum = (s) => { let h = 5381; s = String(s || ''); for (let i = 0; i < s.length; i++) h = ((h << 5) + h + s.charCodeAt(i)) | 0; return (h >>> 0).toString(36); };
  let knowBusy = false;
  A.brainKnowledge = async () => {
    if (knowBusy || (A.sync && A.sync.signedIn && A.sync.signedIn() && !A.sync.syncedThisRun)) return;
    knowBusy = true;
    try {
      const r = await fetch('brain-knowledge.json', { cache: 'no-cache' }); if (!r.ok) return;
      const pack = await r.json(); if (!pack || !Array.isArray(pack.notes) || pack.v === A.state.brainKnowV) return;
      const sums = A.state.brainKnowSums = A.state.brainKnowSums || {}, now = Date.now();
      let added = 0, refreshed = 0;
      pack.notes.forEach((k) => {
        const n = byTitle(k.title), head = (k.body.match(/^# .+$/m) || [''])[0];
        if (!n) { create(k.title, k.body, true); added++; } // 200 saves in a row would freeze the page
        else if (n.body !== k.body && (sums[k.title] === sum(n.body) || (!sums[k.title] && head && n.body.indexOf(head) >= 0))) { n.body = k.body; n.updated = now; refreshed++; }
        else if (n.body !== k.body) return; // edited by hand: leave it alone
        sums[k.title] = sum(k.body);
      });
      A.state.brainKnowV = pack.v; A.save();
      if (added || refreshed) A.toast('Brain: ' + [added ? added + ' knowledge notes added' : '', refreshed ? refreshed + ' updated' : ''].filter(Boolean).join(', '));
    } catch (e) { /* offline or no file: try again next time */ } finally { knowBusy = false; }
  };

  A.prepareNotes = () => {
      setTimeout(A.brainKnowledge, 0);
      // an empty Brain gets the starter notes back once, and older Brains get the newer notes added once
      if (!notes().length && !A.state.brainSeeded) { SEEDS.forEach((x) => create(x[0], x[1])); A.state.brainSeeded = true; A.state.brainSeedV = 3; A.save(); }
      if ((A.state.brainSeedV || 0) < 3) {
        SEEDS.slice(0, 2).concat([FORMAT_NOTE]).forEach((x) => { if (!byTitle(x[0])) create(x[0], x[1]); });
        A.state.brainSeedV = 3; A.save();
      }
      const hq0 = byTitle('How qualifying works'); if (hq0 && hq0.body.indexOf('Ranked keeps the normal cooldown.') >= 0) { hq0.body = hq0.body.replace('Ranked keeps the normal cooldown.', 'Ranked weekends also bring missed questions back into the pool, at that lower weight, but do not prioritise them.'); hq0.updated = Date.now(); A.save(); }
      const hq = byTitle('How qualifying works'); if (hq && hq.body.indexOf('## Retry and repeats') < 0) { hq.body = hq.body.replace(/\s+$/, '') + RETRY_SECTION; hq.updated = Date.now(); A.save(); }
      // Dec 2026: Normal laps were removed, so an older copy of this note gets its mode list and Retry missed line rewritten once
      const hq2 = byTitle('How qualifying works');
      if (hq2 && (hq2.body.indexOf('**Normal lap:**') >= 0 || hq2.body.indexOf('Retry missed option') >= 0)) {
        hq2.body = hq2.body.replace(/## Two modes\n- \*\*Normal lap:\*\*[^\n]*\n/, '## Ranked weekends\nQualifying is Ranked only (Normal laps were removed in December 2026). For a full exam-style paper on one topic I use Topic papers.\n')
          .replace(/- \*\*Normal lap:\*\*[^\n]*\n/, '').replace('Missed questions can come back straight away, and Mixed laps push them forward. The Qualifying page has a Retry missed option that serves only those, until I get them right.', 'A missed question rests for a few laps and at least a day, then Ranked weekends push it near the front.');
        hq2.updated = Date.now(); A.save();
      }
  };

  A.routes.brain = {
    render(q, args) {
      A.prepareNotes();
      const a0 = args[0];
      if (a0 === 'graph') return graphPage(args[1]);
      const cur = a0 ? byId(a0) : null, id = cur ? cur.id : '';
      return '<section><div class="label">The Brain</div><h1 class="h1" style="margin-top:6px">Brain</h1></section><section class="bn' + (cur ? ' open' : '') + '">' + sideHtml(id) +
        (cur ? editorHtml(cur) : '<article class="bn-main bn-empty' + (notes().length ? '' : ' first') + '"><div class="panel"><h2 class="label">' + (notes().length ? 'Pick a note' : 'Your second brain') + '</h2><p class="soft" style="font-size:16px;line-height:1.6">' + (notes().length ? 'Choose a note on the left, or start a new one.' : 'Notes are plain Markdown. Link them with double brackets, tag them with a hash, and the graph draws itself. Add the starter notes to see how it fits together.') + '</p><div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn" data-act="bnNew">New note</button><button class="btn ghost" data-act="bnSeed">Add starter notes</button></div></div></article>') + '</section>';
    },
    mount(q, args) {
      if (args[0] === 'graph') return;
      if (q.focus === 'title') { const t = document.getElementById('bn-title'); if (t) { t.focus(); t.select(); } }
    }
  };

  /* ---------- editing ---------- */
  let saveT = null;
  const touch = (n) => { n.updated = Date.now(); clearTimeout(saveT); saveT = setTimeout(() => A.save(), 250); };
  const curNote = () => { const el = document.querySelector('.bn-ed'); return el ? byId(el.dataset.id) : null; };
  const uniqueTitle = (base, skipId) => { let t = base || 'Untitled', k = 2; while (notes().some((n) => n.id !== skipId && (n.title || '').toLowerCase() === t.toLowerCase())) t = (base || 'Untitled') + ' ' + k++; return t; };
  const refresh = (n) => {
    const prev = document.getElementById('bn-prev'), meta = document.getElementById('bn-meta');
    if (prev) prev.innerHTML = md(n.body); if (meta) meta.innerHTML = metaHtml(n);
    const item = document.querySelector('.bn-item[data-id="' + n.id + '"]');
    if (item) { item.firstChild.textContent = n.title || 'Untitled'; item.lastChild.textContent = snippet(n); }
  };
  const suggest = (ta) => {
    const box = document.getElementById('bn-sug'); if (!box) return;
    const before = ta.value.slice(0, ta.selectionStart), m = before.match(/\[\[([^\]\n]*)$/);
    if (!m) { box.hidden = true; return; }
    const q = m[1].toLowerCase(), cur = curNote(), hits = notes().filter((n) => (!cur || n.id !== cur.id) && (n.title || '').toLowerCase().indexOf(q) >= 0).slice(0, 6);
    if (!hits.length) { box.hidden = true; return; }
    box.innerHTML = hits.map((n) => '<button type="button" data-act="bnPick" data-t="' + esc(n.title) + '">' + esc(n.title) + '</button>').join(''); box.hidden = false;
  };
  const onBody = (ta) => { const n = curNote(); if (!n) return; n.body = ta.value; touch(n); refresh(n); suggest(ta); };

  document.addEventListener('input', (e) => {
    const t = e.target;
    if (t.id === 'bn-body') onBody(t);
    else if (t.id === 'bn-title') { const n = curNote(); if (n) { n.title = t.value; touch(n); refresh(n); } }
    else if (t.id === 'bn-q') { ui().q = t.value; const l = document.getElementById('bn-list'); const c = curNote(); if (l) l.innerHTML = listHtml(c ? c.id : ''); }
  });
  document.addEventListener('focusin', (e) => { if (e.target.id === 'bn-title') { const n = curNote(); if (n) ui().before = n.title; } });
  document.addEventListener('focusout', (e) => {
    if (e.target.id !== 'bn-title') return;
    const n = curNote(); if (!n) return; const old = ui().before; let next = (n.title || '').trim() || 'Untitled'; next = uniqueTitle(next, n.id);
    if (next !== n.title) { n.title = next; e.target.value = next; }
    if (old && old.toLowerCase() !== next.toLowerCase()) {
      const re = new RegExp('\\[\\[\\s*' + old.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\s*(\\||\\]\\])', 'gi');
      notes().forEach((o) => { if (o.id !== n.id) o.body = o.body.replace(re, (m, tail) => '[[' + next + tail); });
    }
    touch(n); refresh(n);
  });
  // keep the cursor in the text box when a toolbar or suggestion button is pressed
  document.addEventListener('mousedown', (e) => { if (e.target.closest('.bn-bar button, .bn-sug button')) e.preventDefault(); });
  document.addEventListener('keydown', (e) => {
    const ta = e.target; if (!ta || ta.id !== 'bn-body') return;
    if (e.key === 'Escape') { const b = document.getElementById('bn-sug'); if (b) b.hidden = true; return; }
    if (e.key !== 'Enter' || e.shiftKey || e.isComposing) return;
    const v = ta.value, pos = ta.selectionStart, ls = v.lastIndexOf('\n', pos - 1) + 1, line = v.slice(ls, pos), m = line.match(/^(\s*)([-*+]|\d+\.)\s(\[[ xX]\]\s)?(.*)$/);
    if (!m || ta.selectionStart !== ta.selectionEnd) return;
    e.preventDefault();
    if (!m[4].trim()) { ta.setRangeText('', ls, pos, 'end'); } else {
      const mark = /\d/.test(m[2]) ? (parseInt(m[2], 10) + 1) + '.' : m[2];
      ta.setRangeText('\n' + m[1] + mark + ' ' + (m[3] ? '[ ] ' : ''), pos, pos, 'end');
    }
    onBody(ta);
  });

  const fmt = (k) => {
    const ta = document.getElementById('bn-body'); if (!ta) return;
    const v = ta.value, s = ta.selectionStart, e = ta.selectionEnd, sel = v.slice(s, e);
    const wrap = (a, b, ph) => { const txt = sel || ph; ta.setRangeText(a + txt + b, s, e, 'end'); if (!sel) { ta.selectionStart = s + a.length; ta.selectionEnd = s + a.length + ph.length; } };
    const prefix = (p) => { const ls = v.lastIndexOf('\n', s - 1) + 1, le = (v.indexOf('\n', e) < 0 ? v.length : v.indexOf('\n', e)), block = v.slice(ls, le).split('\n'); const all = block.every((l) => l.startsWith(p)); ta.setRangeText(block.map((l) => (all ? l.slice(p.length) : p + l)).join('\n'), ls, le, 'end'); };
    if (k === 'bold') wrap('**', '**', 'bold'); else if (k === 'italic') wrap('*', '*', 'italic'); else if (k === 'code') wrap('`', '`', 'code');
    else if (k === 'link') { ta.setRangeText('[[' + sel + ']]', s, e, 'end'); ta.selectionStart = ta.selectionEnd = s + 2 + sel.length; }
    else if (k === 'tag') ta.setRangeText('#', s, e, 'end');
    else if (k === 'h') prefix('## '); else if (k === 'ul') prefix('- '); else if (k === 'task') prefix('- [ ] '); else if (k === 'quote') prefix('> ');
    ta.focus(); onBody(ta);
  };

  const create = (title, body, wait) => { const n = { id: A.uid(), title: uniqueTitle(title || 'Untitled'), body: body || '', created: Date.now(), updated: Date.now() }; notes().push(n); if (!wait) A.save(); return n; }; // wait: whoever adds many notes saves once at the end
  const download = (name, text) => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type: 'text/markdown' })); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 1500); };

  A.acts.bnNew = () => { const n = create('Untitled', ''); location.hash = '#/brain/' + n.id + '?focus=title'; };
  A.acts.bnMake = (el) => { const t = el.dataset.title; const hit = byTitle(t); const n = hit || create(t, ''); location.hash = '#/brain/' + n.id; };
  A.brain.create = create;
  A.acts.bnTag = (el) => { const u = ui(); u.tag = u.tag === el.dataset.tag ? '' : el.dataset.tag; if (!/^#\/brain/.test(location.hash) || /^#\/brain\/graph/.test(location.hash)) location.hash = '#/brain'; else A.render(); };
  A.acts.bnPane = (el) => { ui().pane = el.dataset.p; const w = document.querySelector('.bn-panes'); if (w) { w.className = 'bn-panes show-' + (el.dataset.p === 'view' ? 'view' : 'edit'); } document.querySelectorAll('.bn-seg button').forEach((b) => b.classList.toggle('on', b.dataset.p === el.dataset.p)); };
  A.acts.bnFmt = (el) => fmt(el.dataset.k);
  A.acts.bnPick = (el) => {
    const ta = document.getElementById('bn-body'); if (!ta) return; const before = ta.value.slice(0, ta.selectionStart), m = before.match(/\[\[([^\]\n]*)$/); if (!m) return;
    const start = ta.selectionStart - m[0].length; ta.setRangeText('[[' + el.dataset.t + ']]', start, ta.selectionStart, 'end'); ta.focus(); onBody(ta);
  };
  A.acts.bnTick = (el) => {
    const n = curNote(); if (!n) return; const lines = n.body.split('\n'), i = +el.dataset.line; if (lines[i] == null) return;
    lines[i] = lines[i].replace(/\[([ xX])\]/, (m, c) => (c === ' ' ? '[x]' : '[ ]')); n.body = lines.join('\n'); touch(n);
    const ta = document.getElementById('bn-body'); if (ta) ta.value = n.body; refresh(n);
  };
  A.acts.bnDel = (el) => {
    const n = curNote(); if (!n) return; const u = ui();
    if (u.confirm !== n.id) { u.confirm = n.id; el.textContent = 'Tap again to delete'; setTimeout(() => { if (u.confirm === n.id) { u.confirm = null; if (el.isConnected) el.textContent = 'Delete'; } }, 4000); return; }
    A.state.notes = notes().filter((o) => o.id !== n.id); u.confirm = null; A.save(); location.hash = '#/brain'; A.render(); A.toast('Note deleted');
  };
  A.acts.bnExport = () => { const n = curNote(); if (n) download((n.title || 'note').replace(/[\\/:*?"<>|]+/g, '-') + '.md', n.body); };
  A.acts.bnSeed = () => { let added = 0; SEEDS.forEach((s) => { if (!byTitle(s[0])) { create(s[0], s[1]); added++; } }); A.render(); A.toast(added ? added + ' starter notes added' : 'Starter notes are already there'); };
  A.acts.bnImport = (el) => {
    const files = Array.prototype.slice.call(el.files || []); if (!files.length) return; let done = 0, last = null;
    files.forEach((f) => { const r = new FileReader(); r.onload = () => {
      const body = String(r.result || ''), h = body.match(/^#\s+(.+)$/m); last = create((f.name.replace(/\.(md|txt|markdown)$/i, '') || (h && h[1]) || 'Imported'), body);
      if (++done === files.length) { el.value = ''; A.render(); A.toast(done + (done === 1 ? ' note imported' : ' notes imported')); }
    }; r.readAsText(f); });
  };

  // hover on the graph lights up a note and what it connects to
  document.addEventListener('mouseover', (e) => {
    const g = document.getElementById('bn-graph'); if (!g) return; const node = e.target.closest ? e.target.closest('[data-n]') : null;
    g.querySelectorAll('.hl,.dim').forEach((x) => x.classList.remove('hl', 'dim'));
    if (!node || !g.contains(node)) return; const id = node.dataset.n, near = { [id]: 1 };
    g.querySelectorAll('line').forEach((l) => { if (l.dataset.a === id || l.dataset.b === id) { l.classList.add('hl'); near[l.dataset.a] = 1; near[l.dataset.b] = 1; } else l.classList.add('dim'); });
    g.querySelectorAll('[data-n]').forEach((x) => x.classList.add(near[x.dataset.n] ? 'hl' : 'dim'));
  });
})();
