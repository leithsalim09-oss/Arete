/* The exact videos for each topic: public links, never save data. No whole playlists (Leith: "how do i know which one").
   Titles, IDs and lengths read from the Bicen Maths and EconplusDal channels on YouTube, 25 Dec 2026.
   A row is [title, video, minutes, 1 if it is one to start with, bank category]. A bare string is a heading for the rows below it.
   Maths 1.8.3, limit of a sum, has none: Bicen Maths has no video on it. */
(function () {
  const A = window.A;
  const byCode = new Map(A.defaultSubjects().find(s => s.id === 'maths').topics.map(t => [t.name.split(' ')[0], t.id]));
  // One bank category, also discoverable under Integration. Keep the original question IDs and ratings.
  A.parametricArea = { topic: byCode.get('1.3.2'), title: 'Parametric integration', sub: 'Area under parametric curves' };
  const maths = {
    '1.1.0': [
      ['Proof by deduction', 'liojZ2wedyI', 15, 1],
      ['Proof by exhaustion', 'j9X9u0BwYd8', 11, 1],
      ['Proof by exhaustion, harder example', 'CbpMRO9tbPY', 8],
      ['Disproof by counter example', 'VbmegBnClAc', 5, 1],
      ['Proof by contradiction', 'uNArov8brVQ', 17, 1],
      ['Contradiction with rational and irrational numbers', 'OIE4ldG_vqc', 16],
      ['Infinitely many primes', 'ExzvufPOwDs', 5]
    ],
    '1.2.0': [
      ['Index laws', 'iMIGYz9YD8M', 9, 1],
      ['Fractional and negative indices', 'o-uBjrBpMnU', 19]
    ],
    '1.2.1': [
      ['Surds', '-c4BqayKIxY', 9, 1],
      ['Rationalising the denominator', 'pjOjwo2n-Vw', 21]
    ],
    '1.2.2': [
      ['Solving quadratics', 'gYFLXnbboNM', 18, 1],
      ['Hidden quadratics', 'Q-YMS5ibSvc', 14],
      ['Completing the square', '5GSoMAVQ7cM', 11],
      ['The discriminant', 'unnOd-YRKhg', 9],
      ['Discriminant problems', 'Az2KFO386pE', 6],
      ['Sketching quadratics', 'fFQqWxVIXcc', 20]
    ],
    '1.2.3': [
      ['Simultaneous equations', 'e8x-HJMTZW8', 16, 1],
      ['Simultaneous equations and the discriminant', 'SeA856Q53yg', 16]
    ],
    '1.2.4': [
      ['Linear inequalities', 'w1nAb7F6I6g', 6],
      ['Quadratic inequalities', 'T5gJwawlWqI', 12, 1],
      ['Set notation', 'UrUMU6qiem4', 9],
      ['Inequalities with division by x', 'xU4gEHuKL6c', 4],
      ['Inequalities and regions on graphs', 'YEKcQ9epORg', 7]
    ],
    '1.2.5': [
      ['Long division', 'Q6Q3I5z1EKo', 15],
      ['Algebraic division', 'sgiJo-NdTkw', 12],
      ['Factor theorem', '9_Byxo3Ivgg', 13, 1],
      ['Finding unknown coefficients', 'iuFPKlrqx10', 13],
      ['Simplifying algebraic fractions', '6A7PUA4UAPM', 17]
    ],
    '1.2.6': [
      ['Sketching polynomials', 'Ou5lHk9dsPQ', 16, 1],
      ['Sketching cubics', '3iEqmpWC2Ho', 35],
      ['Sketching quartics', '_4udjq2KKLQ', 15],
      ['Reciprocal graphs', 'IHinfFk-6Jo', 20],
      ['The modulus function', '8XbWXjYWaJ8', 24],
      ['Modulus graphs', 'bBv0xUeVfB0', 4, 1],
      ['Solving modulus problems', '8fOUTL-aKKs', 21]
    ],
    '1.2.7': [
      ['What a function is', 'EH2PzkZ_Vvw', 18],
      ['Domain and range', 'n_FRybmo5pM', 18],
      ['Composite functions', 'qV9Ls9DFlmQ', 20, 1],
      ['Inverse functions', 'TS6rY_8fBis', 34, 1]
    ],
    '1.2.8': [
      ['Translations', '8D2BeVhTChU', 21],
      ['Stretches', 'y7-mpPQwdCc', 33],
      ['Reflections', 'V_F7yiRNr1Q', 14],
      ['Graph transformations', 'vOjvgkcxpoA', 7, 1],
      ['Combining transformations', '7-wFBKG6f1w', 27]
    ],
    '1.2.9': [
      ['Partial fractions', '_daeMthfQVg', 21, 1],
      ['Repeated factor in the denominator', 'PmY4MKI6Ruk', 15]
    ],
    '1.2.10': [
      ['Quadratic models', '_MGogrpz-aw', 7, 1],
      ['Quadratic modelling exam questions', 'IWw5byc1GtA', 11]
    ],
    '1.3.0': [
      ['Straight lines', 'kJBUJQXw6J4', 33, 1],
      ['Finding the equation of a line', 's_bzuiWC2RI', 19],
      ['Parallel and perpendicular lines', 'jO9NV5RRmlQ', 22],
      ['Distances and areas', 'KtL4LZ6hoIo', 34],
      ['Linear modelling', 'KuWAC8SJdnE', 34]
    ],
    '1.3.1': [
      ['Equation of a circle', '8CIS0N9pBN4', 12, 1],
      ['Completing the square for circles', '61QxQQDBNxc', 8],
      ['Where lines meet circles', 'FcOnrBQJE3g', 23],
      ['Tangents and radii', 'EAs_c9E2Mx0', 19],
      ['Chords and perpendicular bisectors', 'HmNBGCY8fTI', 15],
      ['Triangle in a semicircle', 'gfTspPBgFv4', 10]
    ],
    '1.3.2': [
      ['Parametric equations', 'BwnkPIzH55g', 22, 1],
      ['Trig parametrics to Cartesian', 'PEG8pZYu7dg', 21],
      ['Sketching parametric curves', 'B7OciYqGmvQ', 5],
      ['Points of intersection', 'odT7tCmvYkc', 24],
      [A.parametricArea.title, 'lW55do5piCs', 15, 1, A.parametricArea.sub]
    ],
    '1.3.3': [
      ['Parametric modelling', 'AlgSF10MtiM', 15, 1],
      ['Parametric modelling with trig', 'clrHP_gkrxA', 26]
    ],
    '1.4.0': [
      ['Binomial expansion', '5NWWKRuANMk', 10, 1],
      ['Finding a single term', 'WNcTLiJDliE', 6],
      ['Estimating powers', '2cFUQIdZpM4', 9],
      ['Binomial expansion exam questions', 'eyKWGmFYS0E', 17]
    ],
    '1.4.1': [
      ['Recurrence relations', 'ipbrzJwCN4g', 22, 1],
      ['Increasing, decreasing and periodic', '8TJr8qXLOvE', 5]
    ],
    '1.4.2': [
      ['Sigma notation', 'An_TyVC_WoU', 32, 1],
      ['Sigma and recurrence exam questions', 'IvT3V9yB0Y8', 7]
    ],
    '1.4.3': [
      ['Arithmetic sequences', 'aGz2V-uXn90', 24],
      ['Arithmetic series', 'rE2oQ32STDU', 21, 1]
    ],
    '1.4.4': [
      ['Geometric sequences', 'lM1WTTbjaA4', 23],
      ['Geometric series', 'iFxOYeio06w', 15, 1],
      ['Sum to infinity', 'gQW6JuEId78', 19]
    ],
    '1.4.5': [
      ['Modelling with sequences', 'ra9D_KvtZgI', 36, 1]
    ],
    '1.4.6': [
      ['Binomial expansion with rational powers', 'gBSCE8w2aC0', 45, 1],
      ['Expanding (a + b) to a rational power', 'dD5D3EUSwiQ', 29],
      ['Binomial expansion with partial fractions', 'KT7EoQ01FcY', 16]
    ],
    '1.5.0': [
      ['Cosine rule', 'PJJReQUkfOQ', 25],
      ['Sine rule', 'norRarv5Ao8', 10],
      ['Sine rule, the ambiguous case', 'DSl6ZhJM7Gg', 13],
      ['Sine and cosine rules', 'a0FPAagrU4s', 14, 1],
      ['Area of a triangle', 'msfm4LgHjZc', 7],
      ['Radians', 'NyLFNJhi6G0', 10, 1],
      ['Arc length', 'p3doZ87PG9w', 18],
      ['Sector and segment areas', 'NBf8j_Pdeuw', 24]
    ],
    '1.5.1': [
      ['Small angle approximations', 'mWAZTRm5yew', 18, 1]
    ],
    '1.5.2': [
      ['Trig graphs', 'x9TdHhhFAtg', 23, 1],
      ['Transforming trig graphs', 'tE7oTObUv-k', 25],
      ['Exact trig values', 'O6m4alSvOyc', 10, 1]
    ],
    '1.5.3': [
      ['Reciprocal trig functions', 'QnPYdChKlmY', 12, 1],
      ['Graphs of sec, cosec and cot', 'gzfJci05tvc', 7],
      ['Inverse trig graphs', 'icSEPZxWdik', 2, 1]
    ],
    '1.5.4': [
      ['Pythagorean identity', 'CGcNPtihiCA', 10, 1],
      ['Proving identities, part 1', 'F0WHfaRqSoQ', 9],
      ['Proving identities, part 2', 'zgL5UthmQfA', 10],
      ['Identities with sec, cosec and cot', '8L4AieGeb4I', 37]
    ],
    '1.5.5': [
      ['Addition formulae', 'R_8xC1W-DCQ', 21, 1],
      ['Double angle', 'anpz_zD8Dsw', 11, 1],
      ['Harmonic form', 'Fa0pb4xywPo', 28, 1],
      ['Maximum and minimum from harmonic form', 'E5cAbzdSMNs', 7]
    ],
    '1.5.6': [
      ['Solving trig equations', 'QhYaIrxM098', 17, 1],
      ['Harder equations with linear arguments', 'rVn_tNVlhwo', 25],
      ['Quadratics in sin, cos and tan', 'Crmt4Q97sDg', 27],
      ['Solving in radians', '2H3MsDNSTWg', 31],
      ['Equations with sec, cosec and cot', 'RjQRQvWAnsk', 13],
      ['Equations using double angle', '64tW6fxEOKg', 15],
      ['Equations using harmonic form', 'PhieiE1cmXw', 8]
    ],
    '1.5.7': [
      ['Proving trig identities', 'pHD1XML9vn8', 11, 1],
      ['Proofs using double angle', '2yMM3Q559ns', 13],
      ['Proofs with reciprocal trig', 'do1o204gB_Q', 22]
    ],
    '1.5.8': [
      ['Trig modelling', 'XG6Lso1du38', 17, 1]
    ],
    '1.6.0': [
      ['Exponential functions', 'lKl67oxtuhE', 7, 1],
      ['Sketching exponential graphs', '6So3IOaDrh4', 19],
      ['The number e', 'qqLVaUIdGAg', 9]
    ],
    '1.6.1': [
      ['Exponential modelling', 'ehGfMY0V2IU', 13, 1]
    ],
    '1.6.2': [
      ['Logarithms', 'o3bCxOSzEC0', 19, 1],
      ['Graphs of logarithms', 'vx5r64GjG1A', 5]
    ],
    '1.6.3': [
      ['Proving the laws of logs', '4oRHOsWR-JI', 11],
      ['Laws of logs', '-P-RjU37qng', 12, 1],
      ['Simplifying ln expressions', 'ThWB-z6bheo', 15],
      ['Solving equations with logs', 'w2b99d9sFBw', 11]
    ],
    '1.6.4': [
      ['Exponential equations', 'pzlWDeHQzEo', 18, 1],
      ['Quadratic exponential equations', '2R3-mRdeJKs', 12],
      ['More on ln', 'SBrbge_kWm8', 14]
    ],
    '1.6.5': [
      ['Log graphs and non-linear data', 'C7AAtX3kBlc', 7, 1],
      ['Log graphs, the theory', 'zaiWQR4zVaw', 7],
      ['Log graphs, worked examples', 'R7K7i88x1lw', 33]
    ],
    '1.6.6': [
      ['Growth and decay models', 'QgTjPVEfqCw', 21, 1],
      ['Growth and decay models, part 2', 'yepQ32CBx2M', 16],
      ['Coming up with your own model', 'XJjtJ8AmGRs', 16]
    ],
    '1.7.0': [
      ['First principles', 'JvThxP47e_U', 12, 1],
      ['First principles for sin x', '53cj-YVARFo', 12],
      ['Second derivatives', 'xgAiZwc5lp0', 10, 1],
      ['Concave, convex and inflection', 'zsqUbl8XISo', 10]
    ],
    '1.7.1': [
      ['Differentiating powers of x', 'VDH93FmzogA', 9],
      ['Differentiating sine and cosine', 'B9zi17X5OUY', 15, 1],
      ['Differentiating exponentials and logs', 'aChIW7I0qrE', 8, 1],
      ['Differentiating tan, sec, cot and cosec', 'zY5al0e4sN0', 20]
    ],
    '1.7.2': [
      ['Tangents and normals', 'cvQldby4e0Q', 14],
      ['Increasing and decreasing functions', 'GJpjX3b_pvU', 10],
      ['Maxima and minima', 'K2PXLsL9sp4', 11],
      ['Types of stationary point', 'F9rZ3Hl7-zY', 16],
      ['Optimisation', '-WOcOj0OcME', 8, 1],
      ['Optimisation, part 2', 'EhWQK5EhCpY', 24],
      ['Connected rates of change', '7VNln7-Zmp8', 15, 1],
      ['Connected rates of change, part 2', 'GZksdf6YH2E', 7]
    ],
    '1.7.3': [
      ['Chain rule', 'VgV23HsA8Og', 18, 1],
      ['Chain rule practice', 'dtqBWlzRylM', 12],
      ['Product rule', '6xYGJWM0WBY', 18, 1],
      ['Quotient rule', 'o3zp371Qydo', 16, 1]
    ],
    '1.7.4': [
      ['Parametric differentiation', 'A2F1WLg8vrU', 7, 1],
      ['Parametric differentiation exam question', 'ILExau4ioZc', 5],
      ['Implicit differentiation', '14DIiu3QA6o', 12, 1],
      ['Implicit with the product rule', 'JPDP9pkUY44', 3],
      ['Implicit differentiation problems', 'AUa0AC5vB8M', 15]
    ],
    '1.7.5': [
      ['Forming differential equations', '75kVAry3dH0', 30, 1],
      ['Forming differential equations, another example', '1isSCDzP7nc', 8]
    ],
    '1.8.0': [
      ['Introduction to integration', '3kSgGBHMdjo', 17, 1],
      ['Integration notation', 'bs8hSzerIeQ', 12],
      ['Finding the constant of integration', '9Xo6r1TeoOw', 14]
    ],
    '1.8.1': [
      ['Standard integrals', '4Nl5SDTtvpY', 19, 1],
      ['Integrating f(ax + b)', 'wCeBeGUrHaU', 18],
      ['Integrating with trig identities', '9DV-THaD6gU', 24],
      ['Reverse chain rule', 'z2NXiLu1Amg', 17]
    ],
    '1.8.2': [
      ['Definite integrals', 'ZIVHguFx2yo', 18, 1],
      ['Area under a curve', 'YGH2mqHs2ow', 21],
      ['Areas below the axis', 'rPDrl0V0eJE', 21],
      ['Area between curves', 'XgGZAbU1Mr4', 22, 1],
      ['Tricky area questions', 'oEqoGnaBmr4', 15],
      ['Finding areas, Year 2', 'WFQy_OC5jZ0', 16]
    ],
    '1.8.4': [
      ['Integration by substitution', 'uakEgrddu-c', 11, 1],
      ['Substitution, part 2: implicit differentiation', 'fZ8-g1m43XE', 9],
      ['Substitution, part 3: trig and limits', '9sGe-WuJ7qY', 19],
      ['Substitution, part 4: a difficult question', 'XFMnVDqKkDE', 12],
      ['Substitution, part 5: exam questions', 'ytkqjMnedzg', 9],
      ['Which technique should I use?', '-13v172YSCY', 18]
    ],
    '1.8.7': [
      ['Integration by parts', '_1Vf-6kCfCo', 21, 1],
      ['By parts, twice', 'YgI6BbJhZu0', 10],
      ['By parts with ln x and limits', 'ue-MfN1Sc8k', 7],
      ['The D.I. method, a faster way', 'UjiJ7AtmxKY', 25]
    ],
    '1.8.5': [
      ['Integration by partial fractions', 'YaxNwLuQvis', 18, 1],
      ['Algebraic division, then partial fractions', 'PriLXnitW1U', 15]
    ],
    '1.8.6': [
      ['Differential equations', 'Tc2mCzlPpQc', 24, 1],
      ['Differential equations, exam practice', '07PjefDob_0']
    ],
    '1.9.0': [
      ['Locating roots', 'd0xf-g7a2_c', 20, 1]
    ],
    '1.9.1': [
      ['Iteration', 'k9pjAnl_rFs', 30, 1],
      ['Iteration exam questions', 'ZbqBirx5S6Q', 13]
    ],
    '1.9.2': [
      ['Newton-Raphson', 'ZgsPur2kG6k', 17, 1]
    ],
    '1.9.3': [
      ['Trapezium rule', '4lSuPwccd8Y', 22, 1]
    ],
    '1.9.4': [
      ['Newton-Raphson in modelling', 'eK-eCVs4I_4', 17, 1]
    ],
    '1.10.0': [
      ['Vectors in 2D', 'E2H0W3eXpkg', 22],
      ['Vectors in 3D', 'H1vcSAO42wY', 32, 1]
    ],
    '1.10.1': [
      ['Magnitude and unit vectors', 'vgg6jKwDpXQ', 20, 1],
      ['Angles with the axes', 'ox5KkJVjc5s', 18]
    ],
    '1.10.2': [
      ['Vector operations and parallel vectors', 'VfR2ssAflzQ', 22, 1]
    ],
    '1.10.3': [
      ['Position vectors', 'B2tqxz2BkZQ', 20, 1]
    ],
    '1.10.4': [
      ['Vector geometry', '305Biocew_Y', 27, 1],
      ['Comparing coefficients', 'Nv5WzU7zvh4', 22],
      ['Problems in 3D', 'pFD4cojznmM', 13],
      ['Vectors in mechanics', 'cfHDUx_L5FE', 12]
    ],
    '2.1.0': [
      ['Populations and samples', 'cFqLQ9965So', 8, 1],
      ['Random sampling', 'oZNsts7d634', 25, 1],
      ['Non-random sampling', 'LOWxtLhLj5A', 8, 1],
      ['Which sampling method?', 'SuXoKpVbm4Q', 6],
      ['The large data set', 'hVjseRsfUvM', 18]
    ],
    '2.2.0': [
      ['Box plots', '_BwJOeoVb7w', 19, 1],
      ['Cumulative frequency', 'vrohS8fGcVw', 9],
      ['Histograms', 'vs4sr2lCwus', 13, 1],
      ['Width and height of histogram bars', 'ZpyeVcKWu88', 10]
    ],
    '2.2.1': [
      ['Correlation', 'yvwtNh4AOEo', 14, 1],
      ['Regression lines', 'vQ43q_iIdBY', 6, 1],
      ['Interpreting a and b', 'HQ8nGRTU8uc', 7],
      ['Interpolation and extrapolation', 'TOSsR-8NqYQ', 4],
      ['Exponential models and coding with logs', 'IQReD18zzE0', 23],
      ['Calculating the PMCC', 'g78sBzVgq4s', 15]
    ],
    '2.2.2': [
      ['Mean from a table', 'ENcPDq6vEjc', 12, 1],
      ['Combined mean', 'Rqwo_b6gn7k', 4],
      ['Median by linear interpolation', 'fmBcB7LNh9E', 11],
      ['Variance and standard deviation', 'RtFDVm8PsxQ', 24, 1],
      ['Coding, worked examples', 'Bg9uBdXDfIU', 16, 1],
      ['Coding, the theory', '9c2q5FXkE7g', 12]
    ],
    '2.2.3': [
      ['Interquartile range', 'L82gDU_x8eg', 17],
      ['Outliers and box plots', '_BwJOeoVb7w', 19, 1],
      ['Box plots, part 2', 'Ota-Qzc54po', 11]
    ],
    '2.3.0': [
      ['Venn diagrams', 'K7-t0A8ap6M', 16],
      ['Mutually exclusive and independent events', 'BSKv5rRCv1I', 8, 1],
      ['Mutually exclusive and independent, worked examples', 'tuhqTKk7XSk', 14]
    ],
    '2.3.1': [
      ['Conditional probability', '06CJAvpOEyI', 23, 1],
      ['Sets and Venn diagrams', '-capMQSUEwo', 35],
      ['Using the probability formulae', '-cxkrN8n0qE', 25],
      ['Tree diagrams', '2Ft6fhvP6cw', 13, 1],
      ['Conditional probability exam questions', 'atl3FP32W1E', 17]
    ],
    '2.3.2': [
      ['Discrete distributions', 'JsL1cowjxTE', 21, 1],
      ['Discrete distributions, harder problems', 'J7ACYIcpbiM', 26]
    ],
    '2.4.0': [
      ['Repeated trials', '1v8zptK0CoA', 23],
      ['Binomial distribution', '8AY2ufFuYvA', 23, 1],
      ['Cumulative binomial probabilities', '5mEO3lO8Dns', 26, 1],
      ['Binomial within binomial', 'pnuc3sUP3o4', 9]
    ],
    '2.4.1': [
      ['Normal distribution', 'RKMBTgFrT_A', 24, 1],
      ['Finding normal probabilities', 'jB6IR86ynr0', 10],
      ['Inverse normal', 'hdhHxMdVbDQ', 21],
      ['Finding a missing mean or standard deviation', 'hiRH9ASVQpA', 19],
      ['Approximating a binomial', 'cgQxW6_cU34', 25]
    ],
    '2.4.2': [
      ['Binomial or normal? An exam question', 'R0yQ0afUsKM', 11, 1],
      ['Normal combined with binomial', 'Oisld38RDm0', 6]
    ],
    '2.5.0': [
      ['Introduction to hypothesis testing', '_U6x8TnbbWk', 19, 1],
      ['Null and alternative hypotheses', 'AiD9MuF1dkA', 13, 1],
      ['Critical values and critical regions', 'Nm7ZrFnkwZ8', 17],
      ['Testing correlation', 'YaJgYR4nQqM', 22]
    ],
    '2.5.1': [
      ['One-tailed binomial tests', 'EOgpWUJVg5A', 15, 1],
      ['Two-tailed binomial tests', 'Jd0NFGNgXx8', 17, 1],
      ['Two-tailed critical regions', 'nc4q-OF--Uo', 16]
    ],
    '2.5.2': [
      ['Testing a normal mean', 'pPVNU-1Cto4', 31, 1],
      ['Critical regions for the mean', 'H-x1BXZFyls', 22]
    ],
    '3.6.0': [
      ['Modelling, assumptions and units', 'EoBMMVW96ag', 20, 1]
    ],
    '3.7.0': [
      ['Scalars and vectors in motion', 'EDhZyRo2dVA', 8, 1],
      ['Modelling motion with vectors', 'J_OfGLxWD84', 10]
    ],
    '3.7.1': [
      ['Displacement and velocity time graphs', 'qjazCsnLpqU', 41, 1],
      ['A tricky velocity time graph', 'uiTiqH0BEb8', 10],
      ['Velocity time graph exam question', 'BKGT5cOiZCs', 8]
    ],
    '3.7.2': [
      ['SUVAT, part 1', 'TAJDierW87g', 23, 1],
      ['SUVAT, part 2', 'jQqkxgBb0zA', 38, 1],
      ['SUVAT with simultaneous equations', 'kW4-Gnz7eT8', 17],
      ['Vertical motion under gravity', 'cYrmYMaewRc', 31, 1],
      ['Vertical motion with simultaneous equations', 'O_8EhIPgDEk', 10]
    ],
    '3.7.3': [
      ['Differentiating in kinematics', 'EV6BGpFQY3Q', 31, 1],
      ['Integrating in kinematics', 'Ot93kS8xQvY', 19, 1],
      ['Greatest and least values', 'cXFxRCJKjbY', 19],
      ['Differentiating vectors', 'jCO5ytrjq8E', 15],
      ['Integrating vectors', 'qzqAxfTfDU0', 14]
    ],
    '3.7.4': [
      ['Projected horizontally', 'k0kdtWArGnA', 20, 1],
      ['Projected at an angle', 'AKhJiULUt1M', 27, 1],
      ['Speed at a given point', 'FYpmwbDbvzY', 27],
      ['General projectile formulae', 'IusADK8Bl30', 27],
      ['Projectiles recap', '1MdNSXzR0cM', 25]
    ],
    '3.8.0': [
      ['Simple equilibrium', '5T6wsUdbk04', 3, 1],
      ['Equilibrium with angled forces', 'srNpA7VeA8Q', 29],
      ['Equilibrium problems', 'U8xIGRwF4RM', 21]
    ],
    '3.8.1': [
      ['F = ma', 'U9hX2j85g5s', 24, 1],
      ['F = ma, harder questions', 'PKSFpyez250', 18],
      ['F = ma with vectors', '0Dvnpa6JdRU', 14],
      ['Lifts', 'MCw8awa032Q', 10, 1]
    ],
    '3.8.2': [
      ['Force, mass and acceleration', 'U9hX2j85g5s', 24, 1],
      ['Falling under gravity', 'cYrmYMaewRc', 31]
    ],
    '3.8.3': [
      ['Towing: tension and thrust', 'ihOyUVvQ5nk', 34, 1],
      ['Vertical connected particles', 'j6h73AkpbpM', 8],
      ['Pulleys', 'LRKwMQbfXCk', 24, 1],
      ['Pulleys: what happens next', 'odJnm7oKo3w', 41],
      ['Pulley on a table', 'ZZX3h6Fy87E', 22],
      ['Connected particles with friction', '5k_VMLzvRWs', 30]
    ],
    '3.8.4': [
      ['Resultant forces', '_5al_NNGXyg', 19, 1],
      ['Forces as vectors', 'qpwN5z3MmIw', 16],
      ['Resolving with acceleration', 'HCa3ZtcuU7I', 10],
      ['Slopes', 'ijF4ACnBnto', 15, 1],
      ['Slopes, part 2', 'qlSYpJchdxM', 16]
    ],
    '3.8.5': [
      ['Friction', '1PnuKOmfIIs', 25, 1],
      ['Friction, worded questions', '9CaQSo-kblU', 10],
      ['Statics with friction', 'notchRJNOCA', 24],
      ['Will the particle move?', '5mrFktiwgiw', 7],
      ['Dynamics with friction', 'bhiEAXvob4U', 8]
    ],
    '3.9.0': [
      ['Moments', 'EIjPVFLjqhk', 29, 1],
      ['Rods in equilibrium', 'ip7J18hVN0o', 17, 1],
      ['Hanging beams', 'Cw4gERsTxSQ', 15],
      ['Non-uniform rods', 'ThnO3O8kDO8', 5],
      ['On the point of tilting', 'mJlGPX97Ebg', 7],
      ['Ladders', 'nKoLmiZ3pS0', 24, 1],
      ['Hinges', 'N-SyAAQkM90', 27],
      ['Moments recap', 'Nb0J2MleIEM', 31]
    ]
  };
  const economics = {
    'economic-methodology-and-the-economic-problem': [
      'The economic problem',
      ['The Economic Problem (Scarcity & Choice)', 'W9IjktFC9Tg', 5, 1],
      ['Economic Systems - Market, Command and Mixed Economies', 'ntvD6nwKORs', 11],
      'Production possibility diagrams',
      ['Production Possibility Curves - PPCs / PPFs', 'IzccVWouIxM', 15, 1],
      'Positive and normative statements',
      ['Positive, Normative Statements and Economic Methodology', 'eG-6_Il9daA', 6, 1]
    ],
    'individual-economic-decision-making': [
      'Utility',
      ['Utility Theory - Total, Marginal and Average Utility', 'sJxMHtki9To', 10, 1],
      'Imperfect information',
      ['Imperfect Information and Decision Making', 'oWbjHEq8P9E', 6],
      'Behavioural economics',
      ['Behavioural Economics', '4_h0kT4DrYE', 5],
      ['Behavioural Economics & Biases (Anchoring, Norms, Loss Aversion, Herding...)', 'm4Mg0d9-t2E', 10, 1],
      'Nudges and choice architecture',
      ['Behavioural Economics and Government Policy (Nudge Policies)', 'KlhvmKKctqs', 12, 1]
    ],
    'price-determination-in-a-competitive-market': [
      'Demand and supply',
      ['Demand and the Demand Curve', 'aH_XC6EAzXE', 11, 1],
      ['Supply and the Supply Curve', 'qMX3CJDt22o', 11, 1],
      'Equilibrium',
      ['Market Equilibrium & Disequilibrium', 'BZqxagFuuHg', 9, 1],
      ['Microeconomic Equilibrium Shifts', 'tm1R2Bns8c4', 3],
      ['Consumer and Producer Surplus', 'r1Xq9FcxDB8', 9],
      'Related markets',
      ['Interrelated Markets (Complements, Substitutes, Derived & Composite Demand, Joint Supply)', 'R5sdemSwBNc', 9, 1]
    ],
    'elasticity': [
      'Price elasticity of demand',
      ['Price Elasticity of Demand - PED', 'nOlOf_KEnrw', 8, 1],
      ['PED and Total Revenue', 'GNpF29Z-qko', 4, 1],
      ['Elasticity Along The Demand Curve', '7gyg4Lt2OzM', 9],
      'Income and cross elasticity',
      ['Income Elasticity of Demand (YED)', '8eMn4h4JpqI', 8, 1],
      ['Cross Elasticity of Demand (XED)', '5cW7xdanyd0', 7, 1],
      'Price elasticity of supply',
      ['Price Elasticity of Supply (PES)', 'ICjglEvPL44', 7, 1],
      'Using elasticity',
      ['Elasticity - Business Use and Limitations', 'pyuOcDjul8s', 9]
    ],
    'production-costs-and-revenue': [
      'Specialisation',
      ['Specialisation and the Division of Labour', 'X7gs1918s80', 8],
      'Returns and short run costs',
      ['Law of Diminishing Returns', 'DR33cpMXzI0', 9, 1],
      ['Fixed and Variable Costs (AFC, TFC, AVC)', 'TcIj94BzSF8', 8],
      ['Marginal and Average Cost Curves (MC & AC)', 'NCHQCLiZp-4', 5, 1],
      ['Total Cost Curves - TC, TVC, TFC', 'fGD1w5f0C5c', 4],
      ['Shifting Cost Curves - AC and MC for Fixed and Variable Costs', '-HWddhcYAms', 9],
      'Long run costs and economies of scale',
      ['Long Run Costs and Returns to Scale (LRAC)', '7gFUpOL16xc', 8],
      ['Economies and Diseconomies of Scale', 'fXSL39eKksA', 10, 1],
      'Revenue and profit',
      ['Revenue - MR, AR & TR', 'IH3F7lCWteQ', 10, 1],
      ['Shifting Revenue Curves - AR & MR', 'bxwjWJ4KCZI', 4],
      ['Profit - Normal, Supernormal (Abnormal) and Subnormal', '9ASX-_oAmiA', 6, 1],
      'Technological change',
      ['Technological Change - Invention, Innovation, Efficiency, Barriers to Entry', 'd9XQo1ej5xs', 10]
    ],
    'perfect-competition-and-monopoly': [
      'Perfect competition',
      ['Perfect Competition', '2BqFpSN4IsE', 13, 1],
      ['Competitive Markets - Pros, Cons and Evaluation (Essay Plan)', 'Ybw4Y71CXoM', 7],
      'Monopoly',
      ['Monopoly', 'UXC51iTDEJI', 8, 1],
      ['Barriers to Entry and Exit (Sources of Monopoly Power)', 'w1H8XG1C3-U', 5],
      ['Monopoly Deadweight Welfare Loss - A* Content', 'HhJprcSMKCA', 5, 1],
      ['Monopoly - Pros, Cons and Evaluation (Essay Plan)', 'GgsDqQ2IU4Y', 8],
      ['Natural Monopoly', 'jmtUbKeDiuE', 9],
      'Price discrimination',
      ['Price Discrimination - First, Second and Third Degree', 'bNyqPR4ch70', 11, 1]
    ],
    'market-structures': [
      'What firms aim for',
      ['Objectives of Firms - Profit Max, Rev Max, Sales Max, Satisficing', 'AZr_038EMsU', 13, 1],
      'Efficiency',
      ['Business Efficiency - Allocative, Productive, Dynamic and X Efficiency', '6y5qhOwOEkc', 7, 1],
      ['Efficiency - Detailed Analysis to get A*s & 7s', 'fz13um-i3oU', 8],
      'Monopolistic competition',
      ['Monopolistic Competition', 'DHgSBazfTEk', 12, 1],
      'Oligopoly',
      ['Concentration Ratios', 'VjzydEmq-OA', 3],
      ['Oligopoly - Kinked Demand Curve', 'Ec19ljjvlCI', 11, 1],
      ['Oligopoly - Game Theory', 'Z_S0VA4jKes', 8],
      ['Oligopoly Conclusions - Collude or Compete?', 'zTacZJ98mUk', 7],
      'Contestable markets',
      ['Contestable Markets', 'UxTbiVOW9bU', 10, 1]
    ],
    'the-labour-market': [
      'Demand for labour',
      ['Demand for Labour - Marginal Revenue Product (MRP)', 'uNSvpfBrVDo', 9, 1],
      ['Labour Demand Curve (Market and Firm)', 'oLnLefhtYls', 5],
      ['Labour Demand Curve Shifts', 'rf08yms5c7s', 3],
      ['Elasticity of Labour Demand', '_dxoco_5uzE', 3],
      'Supply of labour',
      ['Labour Supply Curve (Market and Firm)', 'Cpa5KLuRQqg', 7],
      ['Shifts of the Labour Supply Curve', 'mzi2zgwSqmA', 6],
      ['Elasticity of the Labour Supply Curve', 'WjMkqtmJsYc', 5],
      'How wages are set',
      ['Characteristics of a Perfectly Competitive Labour Market', '2EnesNNauuY', 3],
      ['Wage Determination in a Perfectly Competitive Labour Market', 'Xy_fLczbIOY', 7, 1],
      ['Wage Differentials and Labour Market Imperfections', 'g3CracDK7NQ', 9],
      'Monopsony',
      ['Monopsony - Labour Market Impact', 'Apng99ArphY', 7, 1],
      'Trade unions',
      ['Trade Unions - Labour Market Impact', 'WJTwE2jrllY', 13],
      ['Trade Unions In A Monopsony Labour Market', '9m80D5h43Yo', 9, 1],
      'Minimum wage',
      ['National Minimum Wage - Arguments For and Against With Evaluation', 'U2DcQfJyQP0', 10, 1],
      'Wage discrimination',
      ['Wage Differentials - Why Do Men Earn More Than Women?', '0fzDKStEg5Y', 7],
      ['Wage Differentials - Why Do Certain Ethnic Groups Earn More Than Others?', 'oquWyPYAJLk', 4]
    ],
    'income-and-wealth-distribution': [
      'Income and wealth',
      ['Distribution of Income and Wealth with Reasons for Income & Wealth Inequality', 'cBNbU-6RhkM', 6, 1],
      ['Lorenz Curve and Gini Coefficient - Measures of Income Inequality', 'ns9f2FOc26M', 8, 1],
      ['Income Inequality & Poverty Consequences - Pros and Cons', 'PYfowQwuC3M', 9],
      ['Wealth Inequality Consequences - Pros and Cons', '-UfX2hy8xVU', 9],
      'Poverty',
      ['Poverty - Types and Causes', '__pjfn1gf1g', 7, 1],
      'Policies',
      ['Policies to Redistribute Income and Wealth with Evaluation', 'm_Jwn2H801I', 12, 1],
      ['Universal Basic Income (UBI) - Policy to Reduce Inequality', 'WamoGvbo9lo', 9],
      ['Wealth Taxation - Pros, Cons and Evaluation', '4KmGcH4yT5o', 8]
    ],
    'market-failure': [
      'The price mechanism',
      ['Price Mechanism - The 4 Functions (Signalling, Incentivising, Rationing & Allocating)', '952XMJ03lCs', 7],
      ['The Free Market and Market Forces - Pros and Cons', 'hPGyxvUW6as', 9],
      ['What is Allocative Efficiency?', 'L1u1mnQ1aE0', 11],
      'What market failure is',
      ['Types of Market Failure', '2HU2ZLRGyOM', 5, 1],
      'Public goods',
      ['Public Goods', 'fQy9mVR3I1o', 7, 1],
      ['Common Access Resources - Tragedy of the Commons', 'iBQ0-DzeoIM', 4],
      'Externalities',
      ['Negative Externalities in Production & Consumption', '2bI_EX3U5xc', 8, 1],
      ['Positive Externalities in Consumption and Production', 'mcQvtKDiTho', 8, 1],
      'Merit goods and information',
      ['Merit and De-Merit Goods - Imperfect Information', 'wiHjVeX3DKc', 7, 1],
      ['Imperfect Information - Information Failure and Asymmetric Information', 'kLHCCdSsT4g', 7]
    ],
    'government-intervention': [
      'Taxes and subsidies',
      ['Indirect Tax - Full Market Impact', 'Q6bf-7fhvI8', 10],
      ['Indirect Tax and Market Failure', '6D_qvKjiye4', 9, 1],
      ['Subsidy - Full Market Impact', '41p5WFd-y5A', 8],
      ['Subsidy and Market Failure', 'KTsXGkK7Lkg', 8, 1],
      'Price controls',
      ['Maximum Price (Price Ceiling) - Full Market Impact', 'EQnhi6P-nng', 7],
      ['Minimum Price (Price Floor) - Full Market Impact', 'pswcCfqqmuM', 9],
      ['Price Controls (Minimum/Maximum Prices) and Market Failure', 'ix03LGUQC7s', 8, 1],
      'Other ways to step in',
      ['Regulation and Market Failure', '5Ht0Nb0sjZU', 7],
      ['Tradable Pollution Permits (Cap and Trade) for Market Failure', 'D21dOHBAGT8', 9],
      ['State Provision to Solve Market Failure (Direct Provision)', 'HHSNincXdkE', 8],
      ['Information Provision for Market Failure', 'loYQpOdztuk', 5],
      ['Property Rights and Market Failure', 'iAkc-S0nNuM', 5],
      'Competition policy',
      ['Competition Policy - Aims, Types of Intervention and Regulatory Bodies', 'VMt9MdOwxnk', 5],
      ['Competition Policy - Monopoly Regulation', 'xMApZi370_w', 14, 1],
      'Privatisation and public ownership',
      ['Privatisation', '9jvz6sSWzQA', 7],
      ['Deregulation', 'cnBu3Zigwxo', 8],
      ['Nationalisation', 'B1cSqP0ziLM', 13],
      'Government failure',
      ['Government Failure', 'WN8LEjGIkrA', 7, 1]
    ],
    'measures-of-economic-performance': [
      'GDP and living standards',
      ['Measures of Economic Growth & Living Standards - GDP, GDP/Capita, GNI, Green GDP', 'aq6bIUXotDo', 14, 1],
      ['Purchasing Power Parity (PPP) Exchange Rates', 'jOKO8k4KzCA', 8],
      'Index numbers and inflation',
      ['Index Numbers', '2WOB5AnCZt4', 6, 1],
      ['The CPI Inflation Measure - Constructing and Calculating a CPI Index', '9VVlc1QDnE0', 12, 1],
      'Unemployment',
      ['How is Unemployment Measured? - Labour Force Survey (LFS)', 'ErOa47rsDcE', 8, 1]
    ],
    'aggregate-demand-and-supply': [
      'Circular flow',
      ['Circular Flow of Income & Measures of GDP', '2BINy9AzHhQ', 8, 1],
      'Aggregate demand',
      ['Aggregate Demand - Shifts and the Downward Slope', 'CdbRkYyZZU8', 6, 1],
      ['Consumer Spending and Aggregate Demand', 'ts_GXGRLEcM', 7],
      ['Savings and Aggregate Demand - Determinants of Savings', 'VKPHzM4YYBw', 5],
      ['Investment and Aggregate Demand', 'TqzoMxGzjnU', 6],
      ['Government Spending and Aggregate Demand', 'bs2vhTNBaLc', 5],
      ['Net Exports and Aggregate Demand', 'BvPiX2WX9CM', 8],
      'Aggregate supply',
      ['Aggregate Supply - SRAS & LRAS (Classical and Keynes)', 'BtgMwqHcRMc', 14, 1],
      ['Keynesian Aggregate Supply/Aggregate Demand (AS/AD)', 'Wo-65ebDJ9U', 7],
      'Equilibrium and shifts',
      ['Macroeconomic Equilibrium', 'SunVMj-c_ak', 4],
      ['Macroeconomic Equilibrium Shifts - AD, SRAS, LRAS', 'sSjg1tUBgbQ', 6, 1],
      ['AS/AD Shifts & Macro Indicators - Exam Technique', 'Qvl1z-AzyLU', 7],
      'The multiplier',
      ['Multiplier Effect and Accelerator', '25KlFCoDW34', 10, 1]
    ],
    'economic-growth': [
      'Causes of growth',
      ['Causes of Economic Growth (Short Run and Long Run)', '5vDHdxjtSTU', 8, 1],
      'The economic cycle and output gaps',
      ['The Economic Cycle (Business Cycle) - Stages, Characteristics and Causes', 'CBvM3YqsJYs', 9, 1],
      ['Output Gaps', 'Dp-TEzdmfrg', 9, 1],
      'Costs and benefits',
      ['Costs and Benefits of Economic Growth for Living Standards (With Evaluation)', 'j20SzgOqAIc', 7, 1]
    ],
    'macroeconomic-objectives-and-policy': [
      'The objectives',
      ['Macro Objectives of Government (Growth Unemployment, Inflation, Trade - TIGERS)', 'OPV1BOs1ISI', 5, 1],
      ['Macro Policy Tradeoffs with Evaluation', 'igczvZOfuqs', 10, 1],
      'Unemployment',
      ['Types and Causes of Unemployment (Cyclical, Structural, Frictional and more)', 'DWLv6JHa7YE', 12, 1],
      ['The Natural Rate of Unemployment', 'VlsxoAkxdw0', 9],
      ['Costs and Benefits of Unemployment', 'GyLxUlqxP6U', 9],
      ['Policies to Reduce Unemployment (Cyclical, Structural and Frictional) - With Evaluation', '0QKb_b2WGdU', 9],
      'Inflation and deflation',
      ['Causes of Inflation - Demand Pull and Cost Push Inflation', 'q8LwZkid740', 4, 1],
      ['Costs and Benefits of Inflation', 'wAvyRqmCE8g', 13],
      ['Deflation - Causes and Consequences (Deflation can be Deadly!)', 'PX9XdZGsFXs', 9],
      ['Quantity Theory of Money - Fisher Equation', 'pArvddxqPUM', 8],
      ['Policies to Reduce Inflation (Demand Pull, Cost Push) - With Evaluation', 'UvRlKWfTR4o', 10],
      'Phillips curves',
      ['Short Run Phillips Curve', 'VasoRAY1fGw', 13, 1],
      ['Long Run Phillips Curve', '7K62Pfg27rg', 7]
    ],
    'financial-markets-and-monetary-policy': [
      'Money and financial markets',
      ['Types of Financial Markets - Money Market, Capital Market, Currency Markets', 'xQs6Ug4MGls', 5, 1],
      ['Money and the Money Supply - M0 & M4', 'UHgnwmhtVzU', 8],
      ['Bonds and Bond Yields', '_OwppAqFPIw', 11, 1],
      'Banks',
      ['Commercial and Investment Banks', 'myzhSwkXPkg', 6],
      ['Commercial Bank\'s Balance Sheet - Assets, Liabilities and Capital', 'HQu7fFau1j4', 7],
      ['Credit Creation and the Money Multiplier - How do Commercial Banks Make Money?', 'S-kGdfeGCD0', 5, 1],
      ['Objectives of a Commercial Bank - Profit, Liquidity, Security', 'YgDMRwzvRhg', 7],
      'Central bank and monetary policy',
      ['Role of the Central Bank', 'K6VxrO_c69Q', 10],
      ['Monetary Policy - Interest Rates, Money Supply & Exchange Rate', 'uBaTPugw3M4', 9, 1],
      ['Monetary Policy - Problems and Evaluation', 'leHUzW04iZ0', 8],
      ['Money Market Interest Rates - How Do Central Banks Set Interest Rates?', 'HxThJqADl54', 7],
      ['Quantitative Easing', '5o_A3RN95WA', 11],
      'Regulation',
      ['Bank Failure - Liquidity Crisis (Bank Run) & Insolvency', 'AHF8mxKf48Y', 7],
      ['Regulators of Financial Markets - FPC, PRA & FCA', 'bGo5OOTnmvw', 8],
      ['Types of Financial Market Regulation', '5wLrEPR8n6A', 8, 1],
      ['Problems With Financial Market Regulation (Evaluation)', 'GENt1bJgfas', 10]
    ],
    'fiscal-and-supply-side-policies': [
      'Spending and tax',
      ['Government Spending and Taxation - Types and Reasons', 'Ilw2xFBD4yU', 6],
      ['Progressive, Proportional and Regressive Tax Systems', 'SZ2LDUCbETE', 10, 1],
      'Fiscal policy',
      ['Fiscal Policy - Government Spending and Taxation', 'NEcfy0HpewQ', 8, 1],
      ['Fiscal Policy - Problems and Evaluation', 'vTE0MjiIVe0', 12],
      ['Automatic Stabilisers of Fiscal Policy', 'NAJm2VBQ-JI', 4],
      ['Crowding Out Effect (Fiscal Policy Evaluation)', 'SL6txpCqdcM', 4],
      'Deficits and debt',
      ['Rising Budget Deficits and National Debt - Pros, Cons and Evaluation', '9JwgvxduhBA', 11, 1],
      ['Contractionary Fiscal Policy (Deficit & Debt Reduction) Pros, Cons & Eval', 'a-I86jelPiQ', 11]
    ],
    'supply-side-policies': [
      ['Supply Side Policies (Interventionist and Market Based) - With Evaluation', 'PvfdPfEd-gk', 11, 1],
      ['Policies to Increase Growth & Living Standards - With Evaluation', 'y944DbL0vMA', 6],
      ['Laffer Curve', 'XuZg93Bm4_Y', 6]
    ],
    'the-international-economy': [
      'Globalisation',
      ['Globalisation', 'TLmXIFIYZ64', 14, 1],
      'Trade',
      ['Comparative Advantage - Why Does Trade Take Place?', 'qh60Kt13AWc', 10, 1],
      ['Patterns of Trade and Limits of Comparative Advantage', 'loe0BLrlgPA', 5],
      ['Free Trade - Benefits and Costs', 'glEoWRMI18s', 9],
      'Protectionism',
      ['Types of Protectionism', 'QO1fRsyhu44', 3],
      ['Tariff Diagram', 'Ga9leaYV9OU', 8, 1],
      ['Reasons for Protectionism with Evaluation', 'i7dcouBfofU', 12],
      ['Economic Integration and Trading Blocs', 'SCjSDvNDuWc', 9],
      ['World Trade Organisation (WTO) - Aims and Roles', 'tGokOHrHH5I', 5],
      'Balance of payments',
      ['Balance of Payments (Current Account, Financial Account and Capital Account)', 'MIKt6ewrj5U', 13, 1],
      ['Current Account Deficit - Causes', 'vIZAvIGy6uk', 7],
      ['Current Account Deficit - Consequences (Pros and Cons) with Evaluation', 'ubk4FTHf52c', 12],
      ['Current Account Deficit Reduction (Expenditure Reducing and Expenditure Switching Policies)', 'Q9WZoNs5qGY', 15],
      'Exchange rates',
      ['Floating Exchange Rate - Where Do Exchange Rates Come From?', 'lIdD9UTJDkY', 5],
      ['Exchange Rate Changes - Appreciations and Depreciations of a Floating Exchange Rate', 'c7YC2PKab7M', 10],
      ['Fixed vs Floating Exchange Rates. Which is Better?', '1Tfa6xMNt6o', 13, 1],
      ['Marshall Lerner Condition and J Curve Effect', '51vsB2c_m9s', 9],
      ['Monetary Union - Advantages and Disadvantages of Joining the Eurozone', '2uCbgctS3j4', 8],
      'Development',
      ['Economic Growth vs Development', 'NVApqkV1Llg', 9, 1],
      ['Measures of Development - Human Development Index (HDI) - Composite Indicators', '6_1c9s-KGJo', 8],
      ['Institutional Factors and Development - Education, Healthcare and Infrastructure', 'fKC9gxLujWI', 7],
      ['Political Stability, Corruption and Development', 'SiUMzqfxLRU', 6],
      ['Market Based Policies and Development', '7cCnD0VzY7E', 8],
      ['Interventionist Policies and Development (Role of Government)', 'XkE35iRtFvI', 8],
      ['Foreign Aid and Development', 'SyFV65I6y9E', 7]
    ]
  };
  const read = (subject, teacher, book, idOf) => Object.entries(book).flatMap(([key, rows]) => {
    let part = '';
    return rows.flatMap((r) => {
      if (typeof r === 'string') { part = r; return []; }
      const [title, video, mins, start, sub] = r;
      return [{ subject, topic: idOf(key), teacher, title, video, mins: mins || 0, start: !!start, sub, part }];
    });
  });
  A.lessons = read('maths', 'Bicen Maths', maths, (k) => byCode.get(k)).concat(read('econ', 'EconplusDal', economics, (k) => 'e-' + k));
})();
