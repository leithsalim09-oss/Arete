/* Built-in questions that an upgrade in store.js adds to the bank once. Same shape as the import format
   (docs/question-format.md). Every answer here was worked out and checked by hand and by computer.
   binomial2: Year 2 binomial expansion (any rational n), topic 1.4.6, added by splitBinomial (Dec 2026). */
(function () {
  const A = window.A;
  const T = '1.4.6 Binomial expansion, rational n';
  const SHOW = 'In this question you must show all stages of your working.\nSolutions relying entirely on calculator technology are not acceptable.\n\n';
  A.SEEDS = A.SEEDS || {};
  A.SEEDS.binomial2 = [
    // ---------- Skill: short drills on one method ----------
    { type: 'mcq', subject: 'maths', topic: T, subtopic: 'Expanding with rational n', style: 'skill', difficulty: 'easy',
      q: 'Which of these are the first two terms of the binomial expansion of (1 - x)^(-1/2)?',
      options: ['1 + x/2', '1 - x/2', '1 - x', '1 + 2x'], answer: 0,
      explanation: '(1 + u)^n = 1 + nu + ... with n = -1/2 and u = -x gives 1 + (-1/2)(-x) = 1 + x/2.' },
    { type: 'mcq', subject: 'maths', topic: T, subtopic: 'Validity', style: 'skill', difficulty: 'standard',
      q: 'For which values of x is the binomial expansion of (2 - 5x)^-3 valid?',
      options: ['|x| < 2/5', '|x| < 5/2', '|x| < 2', '|x| < 1/5'], answer: 0,
      explanation: '(2 - 5x)^-3 = 2^-3 (1 - 5x/2)^-3, which is valid when |5x/2| < 1, so |x| < 2/5.' },
    { type: 'num', subject: 'maths', topic: T, subtopic: 'Expanding with rational n', style: 'skill', difficulty: 'standard',
      q: 'Find the coefficient of x^2 in the binomial expansion of (1 + 3x)^(-1/3).', answer: 2, tolerance: 0.001,
      explanation: 'The x^2 term is (-1/3)(-4/3)/2! x (3x)^2 = (2/9) x 9x^2 = 2x^2.' },
    { type: 'exam', subject: 'maths', topic: T, subtopic: 'Expanding with rational n', style: 'skill', difficulty: 'standard',
      q: 'Find the first four terms, in ascending powers of x, of the binomial expansion of (1 - 3x)^-2, simplifying each term.',
      scheme: [['M1', 'Correct structure: 1 + (-2)(-3x) + (-2)(-3)/2! (-3x)^2 + (-2)(-3)(-4)/3! (-3x)^3'], ['A1', '1 + 6x'], ['A1', '+ 27x^2'], ['A1', '+ 108x^3']],
      explanation: 'With n = -2 and u = -3x: 1 + 6x + 27x^2 + 108x^3. Watch the signs: (-4)/6 x (-27) = +18 x 6 = 108.' },
    { type: 'exam', subject: 'maths', topic: T, subtopic: 'Expanding with rational n', style: 'skill', difficulty: 'standard',
      q: 'Find the first three terms, in ascending powers of x, of the binomial expansion of (4 + x)^(1/2), simplifying each term.',
      scheme: [['B1', 'Takes out 4^(1/2) = 2, writing 2(1 + x/4)^(1/2)'], ['M1', 'Expands (1 + x/4)^(1/2) with the correct structure, 1 + (1/2)(x/4) + (1/2)(-1/2)/2! (x/4)^2'], ['A1', '2 + x/4'], ['A1', '- x^2/64']],
      explanation: '(4 + x)^(1/2) = 2(1 + x/4)^(1/2) = 2(1 + x/8 - x^2/128) = 2 + x/4 - x^2/64. A common slip is forgetting to multiply every term by 2.' },
    { type: 'exam', subject: 'maths', topic: T, subtopic: 'Expanding with rational n', style: 'skill', difficulty: 'hard',
      q: 'Find the coefficient of x^3 in the binomial expansion of 1/(3 + x), giving your answer as a fraction.',
      scheme: [['B1', 'Writes 1/(3 + x) as (1/3)(1 + x/3)^-1'], ['M1', 'x^3 term of (1 + x/3)^-1 is (-1)(-2)(-3)/3! (x/3)^3 = -x^3/27'], ['A1', '-1/81']],
      explanation: '1/(3 + x) = (1/3)(1 - x/3 + x^2/9 - x^3/27 + ...), so the x^3 coefficient is (1/3)(-1/27) = -1/81.' },
    { type: 'exam', subject: 'maths', topic: T, subtopic: 'Approximations', style: 'skill', difficulty: 'standard',
      q: 'Use the binomial expansion of (1 - x)^(1/3), up to and including the term in x^2, with a suitable value of x, to find an approximation to the cube root of 0.97. Give your answer to 4 decimal places.',
      scheme: [['M1', '(1 - x)^(1/3) = 1 - x/3 - x^2/9'], ['M1', 'Uses x = 0.03'], ['A1', '0.9899']],
      explanation: '(1 - x)^(1/3) = 1 + (1/3)(-x) + (1/3)(-2/3)/2 x^2 = 1 - x/3 - x^2/9. With x = 0.03: 1 - 0.01 - 0.0001 = 0.9899. The true value is 0.98990 to 5 d.p.' },

    // ---------- Exam style: written like a real 9MA0 paper ----------
    { type: 'exam', subject: 'maths', topic: T, subtopic: 'Expanding with rational n', style: 'exam', difficulty: 'exam',
      q: 'f(x) = (2 - 3x)^-2, |x| < 2/3',
      parts: [
        { label: 'a', q: 'Find the first four terms, in ascending powers of x, of the binomial expansion of f(x). Give each coefficient as a simplified fraction.',
          scheme: [['B1', 'Takes out 2^-2 = 1/4, writing (1/4)(1 - 3x/2)^-2'], ['M1', 'Correct structure for (1 - 3x/2)^-2, for example (-2)(-3)/2! (-3x/2)^2'], ['A1', '1/4 + 3x/4'], ['A1', '+ 27x^2/16'], ['A1', '+ 27x^3/8']] },
        { label: 'b', q: 'g(x) = (1 + kx)/(2 - 3x)^2 where k is a constant.\nGiven that the coefficient of x^2 in the binomial expansion of g(x) is 3, find the value of k.',
          scheme: [['M1', 'Sets 27/16 + k x 3/4 = 3'], ['A1', 'k = 7/4']] }],
      explanation: '(2 - 3x)^-2 = (1/4)(1 + 3x + 27x^2/4 + 27x^3/2) = 1/4 + 3x/4 + 27x^2/16 + 27x^3/8. In (b), the x^2 term of (1 + kx)f(x) comes from 1 x 27x^2/16 and kx x 3x/4, so 27/16 + 3k/4 = 3, 3k/4 = 21/16 and k = 7/4.' },
    { type: 'exam', subject: 'maths', topic: T, subtopic: 'With partial fractions', style: 'exam', difficulty: 'exam',
      q: SHOW + 'f(x) = (4 - 5x)/((1 + x)(2 - x))',
      parts: [
        { label: 'a', q: 'Express f(x) in partial fractions.',
          scheme: [['M1', 'Writes 4 - 5x = A(2 - x) + B(1 + x) and substitutes or compares coefficients'], ['A1', 'A = 3'], ['A1', 'B = -2, so f(x) = 3/(1 + x) - 2/(2 - x)']] },
        { label: 'b', q: 'Hence find the series expansion of f(x), in ascending powers of x, up to and including the term in x^2. Give each coefficient as a simplified fraction.',
          scheme: [['M1', '3(1 + x)^-1 = 3 - 3x + 3x^2'], ['M1', 'Writes 2/(2 - x) as (1 - x/2)^-1 and expands: 1 + x/2 + x^2/4'], ['A1', '2 - 7x/2'], ['A1', '+ 11x^2/4']] },
        { label: 'c', q: 'State, with a reason, whether your expansion is valid when x = 3/2',
          scheme: [['B1', 'Not valid. The expansion of (1 + x)^-1 needs |x| < 1, and 3/2 > 1']] }],
      explanation: 'x = -1 gives 9 = 3A so A = 3, and x = 2 gives -6 = 3B so B = -2. Then 3(1 - x + x^2) - (1 + x/2 + x^2/4) = 2 - 7x/2 + 11x^2/4. The whole expansion is valid only where both parts are, |x| < 1, so x = 3/2 is not allowed.' },
    { type: 'exam', subject: 'maths', topic: T, subtopic: 'Approximations', style: 'exam', difficulty: 'exam',
      q: 'g(x) = sqrt(1 - 8x), |x| < 1/8',
      parts: [
        { label: 'a', q: 'Find the binomial expansion of g(x), in ascending powers of x, up to and including the term in x^2. Give each term in its simplest form.',
          scheme: [['M1', 'Correct structure: 1 + (1/2)(-8x) + (1/2)(-1/2)/2! (-8x)^2'], ['A1', '1 - 4x'], ['A1', '- 8x^2']] },
        { label: 'b', q: 'Show that, when x = 1/100, g(x) = sqrt(23)/5',
          scheme: [['B1', 'sqrt(1 - 8/100) = sqrt(92/100) = 2sqrt(23)/10 = sqrt(23)/5']] },
        { label: 'c', q: 'Hence, using your answer to part (a), find an approximate value for sqrt(23), giving your answer to 3 decimal places.',
          scheme: [['M1', 'Substitutes x = 1/100 into the expansion: 1 - 0.04 - 0.0008 = 0.9592'], ['A1', 'sqrt(23) ≈ 5 x 0.9592 = 4.796']] },
        { label: 'd', q: 'Explain why x = 1/4 should not be used in the expansion to find an approximate value for sqrt(-1)',
          scheme: [['B1', 'The expansion is only valid for |x| < 1/8, and 1/4 > 1/8']] }],
      explanation: '(1 - 8x)^(1/2) = 1 - 4x - 8x^2. At x = 1/100 the expansion gives 0.9592, so sqrt(23)/5 ≈ 0.9592 and sqrt(23) ≈ 4.796 (the true value is 4.79583).' },
    { type: 'exam', subject: 'maths', topic: T, subtopic: 'Finding unknowns', style: 'exam', difficulty: 'hard',
      q: 'f(x) = (1 + ax)^n where a and n are constants, n is not a positive integer and |ax| < 1\nThe binomial expansion of f(x), in ascending powers of x, up to and including the term in x^2 is\n1 - 6x + 27x^2',
      parts: [
        { label: 'a', q: 'Find the value of n and the value of a.',
          scheme: [['M1', 'Writes na = -6 and n(n - 1)a^2/2 = 27'], ['M1', 'Eliminates a, for example (n - 1)/n = 54/36'], ['A1', 'n = -2'], ['A1', 'a = 3']] },
        { label: 'b', q: 'Find the coefficient of x^3 in the expansion.',
          scheme: [['M1', '(-2)(-3)(-4)/3! x 3^3'], ['A1', '-108']] },
        { label: 'c', q: 'State the range of values of x for which the expansion is valid.',
          scheme: [['B1ft', '|x| < 1/3']] }],
      explanation: 'na = -6 squares to n^2a^2 = 36, and n(n - 1)a^2 = 54. Dividing, (n - 1)/n = 3/2, so 2n - 2 = 3n and n = -2, then a = 3. f(x) = (1 + 3x)^-2, whose x^3 term is (-2)(-3)(-4)/6 x 27x^3 = -108x^3. Valid when |3x| < 1.' },
    { type: 'exam', subject: 'maths', topic: T, subtopic: 'Expanding with rational n', style: 'exam', difficulty: 'hard',
      q: 'h(x) = (3 + x)/sqrt(1 + 2x)',
      parts: [
        { label: 'a', q: 'Find the binomial expansion of (1 + 2x)^(-1/2), in ascending powers of x, up to and including the term in x^2. Give each coefficient in its simplest form.',
          scheme: [['M1', 'Correct structure: 1 + (-1/2)(2x) + (-1/2)(-3/2)/2! (2x)^2'], ['A1', '1 - x'], ['A1', '+ 3x^2/2']] },
        { label: 'b', q: 'Hence find the expansion of h(x), in ascending powers of x, up to and including the term in x^2',
          scheme: [['M1', 'Multiplies (3 + x)(1 - x + 3x^2/2) and collects terms up to x^2'], ['A1', '3 - 2x + 7x^2/2']] },
        { label: 'c', q: 'State the range of values of x for which the expansion of h(x) is valid.',
          scheme: [['B1', '|x| < 1/2']] }],
      explanation: '(1 + 2x)^(-1/2) = 1 - x + 3x^2/2. Then (3 + x)(1 - x + 3x^2/2) = 3 - 3x + 9x^2/2 + x - x^2 = 3 - 2x + 7x^2/2. Valid when |2x| < 1.' }
  ];
})();
