/* Fixed reference data: ranks, difficulty bands, tyres, grades, default subjects and topics.
   The topic lists are a starting point. Check them against your own spec and edit them in the app. */
(function () {
  const A = window.A;

  A.RANKS = [
    { min: 0, name: 'Beginner', car: 'Kart' },
    { min: 1000, name: 'Club Player', car: 'Formula 4' },
    { min: 1400, name: 'Candidate Master', car: 'Formula 3' },
    { min: 1800, name: 'Master', car: 'Formula 2' },
    { min: 2100, name: 'International Master', car: 'Formula 1' },
    { min: 2400, name: 'Grandmaster', car: 'Champion' },
    { min: 2700, name: 'Magnus', car: 'Legend' }
  ];

  // How hard a question is, as a rating. Pick the band that matches what you were doing.
  A.BANDS = [
    { id: 'easy', name: 'Easy', opp: 1200, hint: 'Recall, definitions, warm-up' },
    { id: 'standard', name: 'Standard', opp: 1500, hint: 'Typical textbook questions' },
    { id: 'hard', name: 'Hard', opp: 1800, hint: 'Late past-paper questions' },
    { id: 'exam', name: 'Exam top-end', opp: 2000, hint: 'Hardest exam questions' },
    { id: 'stretch', name: 'Stretch', opp: 2300, hint: 'Beyond the spec, competition style' }
  ];

  A.TYRES = [
    { id: 'soft', name: 'Soft', minutes: 25, laps: 6, color: '#E5322D' },
    { id: 'medium', name: 'Medium', minutes: 45, laps: 12, color: '#E8B800' },
    { id: 'hard', name: 'Hard', minutes: 90, laps: 20, color: '#F4F4F6' }
  ];

  // minimum rating for each grade
  A.GRADES = [['A*', 1900], ['A', 1700], ['B', 1550], ['C', 1400], ['D', 1250], ['E', 1100]];
  A.GRADE_ORDER = ['A*', 'A', 'B', 'C', 'D', 'E'];
  A.FP = [25, 18, 15, 12, 10, 8, 6, 4, 2, 1];

  A.SUBJECT_COLORS = { maths: '#5B9BFF', cs: '#FF5A5F', econ: '#FFB020' };

  const slug = (s) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

  function mk(prefix, groups) {
    const out = [];
    // a topic is a name, or [name, id] to keep an older id that saved data already points at
    groups.forEach((g) => g[1].forEach((n) => {
      const name = Array.isArray(n) ? n[0] : n, id = Array.isArray(n) ? n[1] : prefix + '-' + slug(n);
      out.push({ id, name, group: g[0] });
    }));
    return out;
  }

  // Bicen Maths, Y13 Pure, chapters 8, 9.7 and 11.8a. The bank puts parametric areas in 1.3.2.
  // Lesson IDs cross-checked with Westie’s Workshop A2 Pure sections 8E, 9G, 9H and 11H.
  const parametric = 'PLiZhe6CF4X6agDlmiCVVczUC5Qgwm6lfr';
  A.mathsLessons = [
    { topic: 'm-1-3-2-parametric-equations', title: 'Parametric equations', list: parametric },
    { topic: 'm-1-3-2-parametric-equations', title: 'Parametric integration', sub: 'Area under parametric curves', video: 'lW55do5piCs', list: parametric },
    { topic: 'm-1-3-3-parametric-modelling', title: 'Parametric modelling', video: 'AlgSF10MtiM', list: parametric },
    { topic: 'm-1-7-4-implicit-and-parametric', title: 'Parametric differentiation', video: 'A2F1WLg8vrU', list: parametric },
    { topic: 'm-1-7-4-implicit-and-parametric', title: 'Implicit differentiation', video: '14DIiu3QA6o' }
  ];

  const maths = mk('m', [
    ['Proof', ['1.1.0 Methods of proof']],
    ['Algebra and functions', ['1.2.0 Indices', '1.2.1 Surds', '1.2.2 Quadratics', '1.2.3 Simultaneous equations', '1.2.4 Inequalities', '1.2.5 Polynomials', '1.2.6 Graphs of functions', '1.2.7 Composite and inverse functions', '1.2.8 Transformations', '1.2.9 Partial fractions', '1.2.10 Functions in modelling']],
    ['Coordinate geometry', ['1.3.0 Straight lines', '1.3.1 Circles', '1.3.2 Parametric equations', '1.3.3 Parametric modelling']],
    ['Sequences and series', ['1.4.0 Binomial expansion', '1.4.1 Sequences', '1.4.2 Sigma notation', '1.4.3 Arithmetic series', '1.4.4 Geometric series', '1.4.5 Sequences in modelling', '1.4.6 Binomial expansion, rational n']],
    ['Trigonometry', ['1.5.0 Sine and cosine rules, radians', '1.5.1 Small-angle approximations', '1.5.2 Trig graphs and exact values', '1.5.3 Reciprocal and inverse trig', '1.5.4 Identities', '1.5.5 Addition, double angle, harmonic form', '1.5.6 Solving trig equations', '1.5.7 Trig proofs', '1.5.8 Trig in context']],
    ['Exponentials and logarithms', ['1.6.0 Exponential functions', '1.6.1 Exponential model', '1.6.2 Logarithms', '1.6.3 Laws of logs', '1.6.4 Exponential equations', '1.6.5 Log graphs', '1.6.6 Growth and decay']],
    ['Differentiation', ['1.7.0 First principles, second derivative', '1.7.1 Standard functions', '1.7.2 Applications', '1.7.3 Chain, product, quotient', '1.7.4 Implicit and parametric', '1.7.5 Constructing differential equations']],
    ['Integration', ['1.8.0 Fundamental theorem', '1.8.1 Standard integrals', '1.8.2 Definite integrals and areas', '1.8.3 Limit of a sum', '1.8.4 Substitution and parts', '1.8.5 Partial fractions in integration', '1.8.6 Differential equations']],
    ['Numerical methods', ['1.9.0 Locating roots', '1.9.1 Iteration', '1.9.2 Newton-Raphson', '1.9.3 Trapezium rule', '1.9.4 Numerical methods in context']],
    ['Vectors', ['1.10.0 Vectors in 2D and 3D', '1.10.1 Magnitude and direction', '1.10.2 Vector operations', '1.10.3 Position vectors', '1.10.4 Vector problem solving']],
    ['Statistics', ['2.1.0 Populations and sampling', '2.2.0 Single-variable diagrams', '2.2.1 Scatter and regression', '2.2.2 Central tendency and variation', '2.2.3 Outliers and cleaning', '2.3.0 Mutually exclusive and independent', '2.3.1 Conditional probability', '2.3.2 Modelling with probability', '2.4.0 Binomial distribution', '2.4.1 Normal distribution', '2.4.2 Selecting distributions', '2.5.0 Language of hypothesis testing', '2.5.1 Binomial hypothesis test', '2.5.2 Normal hypothesis test']],
    ['Mechanics', ['3.6.0 SI units', '3.7.0 Language of kinematics', '3.7.1 Kinematic graphs', '3.7.2 Constant acceleration', '3.7.3 Calculus in kinematics', '3.7.4 Projectiles', '3.8.0 Newton\'s first law', '3.8.1 Newton\'s second law', '3.8.2 Weight and gravity', '3.8.3 Connected particles', '3.8.4 Resultant forces', '3.8.5 Friction', '3.9.0 Moments']]
  ]);

  const cs = mk('c', [
    ['Programming', ['Programming fundamentals', 'Procedural programming', 'Object-oriented programming', 'Recursion', 'Testing and debugging']],
    ['Algorithms', ['Algorithms', 'Searching algorithms', 'Sorting algorithms', 'Graph and path algorithms', 'Complexity and Big O']],
    ['Data structures', ['Data structures', 'Stacks and queues', 'Linked lists', 'Trees', 'Hash tables']],
    ['Systems', ['Computer architecture', 'Operating systems', 'Software development', 'Databases and SQL']],
    ['Data and logic', ['Data representation', 'Boolean logic', 'Networks', 'Cyber security', 'Legal and ethical issues']]
  ]);

  const econ = mk('e', [
    ['Microeconomics', ['Economic methodology and the economic problem', 'Individual economic decision making', 'Price determination in a competitive market', 'Elasticity', 'Production, costs and revenue', 'Perfect competition and monopoly', 'Market structures', 'The labour market', 'Income and wealth distribution', 'Market failure', 'Government intervention']],
    ['Macroeconomics', ['Measures of economic performance', 'Aggregate demand and supply', 'Economic growth', 'Macroeconomic objectives and policy', 'Financial markets and monetary policy', ['Fiscal policy', 'e-fiscal-and-supply-side-policies'], 'Supply-side policies', 'The international economy']]
  ]);

  A.defaultSubjects = () => [
    { id: 'maths', name: 'Maths', board: 'Edexcel', color: '#5B9BFF', examDate: '', target: 'A', topics: maths },
    { id: 'cs', name: 'Comp Sci', board: 'Eduqas', color: '#FF5A5F', examDate: '', target: 'A', topics: cs },
    { id: 'econ', name: 'Economics', board: 'AQA', color: '#FFB020', examDate: '', target: 'B', topics: econ }
  ];
})();
