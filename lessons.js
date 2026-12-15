/* Public lesson references, never save data. Bicen Maths IDs checked against
   https://www.westiesworkshop.com/course-support/ (AS/A2 Pure and A2 Statistics).
   EconplusDal playlist IDs from https://www.econplusdal.com/videos . */
(function () {
  const A = window.A;
  const byCode = new Map(A.defaultSubjects().find(s => s.id === 'maths').topics.map(t => [t.name.split(' ')[0], t.id]));
  const parametric = 'PLiZhe6CF4X6agDlmiCVVczUC5Qgwm6lfr';
  // One bank category, also discoverable under Integration. Keep the original question IDs and ratings.
  A.parametricArea = { topic: byCode.get('1.3.2'), title: 'Parametric integration', sub: 'Area under parametric curves' };
  const maths = [
    ['1.3.2', 'Parametric equations', '', parametric],
    ['1.3.2', A.parametricArea.title, 'lW55do5piCs', parametric, A.parametricArea.sub],
    ['1.3.3', 'Parametric modelling', 'AlgSF10MtiM', parametric],
    ['1.7.4', 'Parametric differentiation', 'A2F1WLg8vrU', parametric],
    ['1.7.4', 'Implicit differentiation', '14DIiu3QA6o'],
    ['1.2.0', 'Index laws', 'iMIGYz9YD8M'],
    ['1.2.1', 'Surds', '-c4BqayKIxY'],
    ['1.2.2', 'Solving quadratics', 'gYFLXnbboNM'],
    ['1.2.3', 'Simultaneous equations', 'e8x-HJMTZW8'],
    ['1.2.4', 'Quadratic inequalities', 'T5gJwawlWqI'],
    ['1.2.5', 'Factor theorem', '9_Byxo3Ivgg'],
    ['1.2.6', 'Sketching polynomials', 'Ou5lHk9dsPQ'],
    ['1.2.6', 'Modulus graphs', 'bBv0xUeVfB0'],
    ['1.2.7', 'Composite functions', 'qV9Ls9DFlmQ'],
    ['1.2.7', 'Inverse functions', 'TS6rY_8fBis'],
    ['1.2.8', 'Graph transformations', 'vOjvgkcxpoA'],
    ['1.2.9', 'Partial fractions', '_daeMthfQVg'],
    ['1.2.10', 'Quadratic models', '_MGogrpz-aw'],
    ['1.3.0', 'Straight lines', 'kJBUJQXw6J4'],
    ['1.3.1', 'Equation of a circle', '8CIS0N9pBN4'],
    ['1.4.0', 'Binomial expansion', '5NWWKRuANMk'],
    ['1.4.1', 'Recurrence relations', 'ipbrzJwCN4g'],
    ['1.4.2', 'Sigma notation', 'An_TyVC_WoU'],
    ['1.4.3', 'Arithmetic series', 'rE2oQ32STDU'],
    ['1.4.4', 'Geometric series', 'iFxOYeio06w'],
    ['1.4.5', 'Modelling with sequences', 'ra9D_KvtZgI'],
    ['1.4.6', 'Binomial expansion with rational powers', 'gBSCE8w2aC0'],
    ['1.5.0', 'Sine and cosine rules', 'a0FPAagrU4s'],
    ['1.5.0', 'Radians', 'NyLFNJhi6G0'],
    ['1.5.1', 'Small angle approximations', 'mWAZTRm5yew'],
    ['1.5.2', 'Trig graphs', 'x9TdHhhFAtg'],
    ['1.5.2', 'Exact trig values', 'O6m4alSvOyc'],
    ['1.5.3', 'Reciprocal trig functions', 'QnPYdChKlmY'],
    ['1.5.3', 'Inverse trig graphs', 'icSEPZxWdik'],
    ['1.5.4', 'Pythagorean identity', 'CGcNPtihiCA'],
    ['1.5.5', 'Addition formulae', 'R_8xC1W-DCQ'],
    ['1.5.5', 'Double angle', 'anpz_zD8Dsw'],
    ['1.5.5', 'Harmonic form', 'Fa0pb4xywPo'],
    ['1.5.6', 'Solving trig equations', 'QhYaIrxM098'],
    ['1.5.7', 'Proving trig identities', 'pHD1XML9vn8'],
    ['1.5.8', 'Trig modelling', 'XG6Lso1du38'],
    ['1.6.0', 'Exponential functions', 'lKl67oxtuhE'],
    ['1.6.1', 'Exponential modelling', 'ehGfMY0V2IU'],
    ['1.6.2', 'Logarithms', 'o3bCxOSzEC0'],
    ['1.6.3', 'Laws of logs', '-P-RjU37qng'],
    ['1.6.4', 'Exponential equations', 'pzlWDeHQzEo'],
    ['1.6.5', 'Log graphs and non-linear data', 'C7AAtX3kBlc'],
    ['1.6.6', 'Growth and decay models', 'QgTjPVEfqCw'],
    ['1.7.0', 'First principles', 'JvThxP47e_U'],
    ['1.7.0', 'Second derivatives', 'xgAiZwc5lp0'],
    ['1.7.1', 'Differentiating sine and cosine', 'B9zi17X5OUY'],
    ['1.7.1', 'Differentiating exponentials and logs', 'aChIW7I0qrE'],
    ['1.7.2', 'Optimisation', '-WOcOj0OcME'],
    ['1.7.2', 'Connected rates of change', '7VNln7-Zmp8'],
    ['1.7.3', 'Chain rule', 'VgV23HsA8Og'],
    ['1.7.3', 'Product rule', '6xYGJWM0WBY'],
    ['1.7.3', 'Quotient rule', 'o3zp371Qydo'],
    ['1.8.0', 'Introduction to integration', '3kSgGBHMdjo'],
    ['1.8.1', 'Standard integrals', '4Nl5SDTtvpY'],
    ['1.8.2', 'Definite integrals', 'ZIVHguFx2yo'],
    ['1.8.2', 'Area between curves', 'XgGZAbU1Mr4'],
    ['1.8.4', 'Integration by substitution', 'uakEgrddu-c'],
    ['1.8.4', 'Integration by parts', '_1Vf-6kCfCo'],
    ['1.8.5', 'Integration by partial fractions', 'YaxNwLuQvis'],
    ['1.9.0', 'Locating roots', 'd0xf-g7a2_c'],
    ['1.9.1', 'Iteration', 'k9pjAnl_rFs'],
    ['1.9.2', 'Newton-Raphson', 'ZgsPur2kG6k'],
    ['1.9.3', 'Trapezium rule', '4lSuPwccd8Y'],
    ['1.9.4', 'Newton-Raphson in modelling', 'eK-eCVs4I_4'],
    ['1.10.0', 'Vectors in 3D', 'H1vcSAO42wY'],
    ['1.10.1', 'Magnitude and unit vectors', 'vgg6jKwDpXQ'],
    ['1.10.2', 'Vector operations and parallel vectors', 'VfR2ssAflzQ'],
    ['1.10.3', 'Position vectors', 'B2tqxz2BkZQ'],
    ['1.10.4', 'Vector geometry', '305Biocew_Y'],
    ['2.4.1', 'Normal distribution', 'RKMBTgFrT_A']
  ];
  const macro = 'PLWeicFreBUYDlaLppnRTZpwgBASflf4lU';
  const economics = [
    ['elasticity', 'Elasticity foundations · demand and supply diagrams', 'PLWeicFreBUYCuNX9eIFvxSXfvqmQZ56GV'],
    ['the-labour-market', 'Labour market foundations · demand and supply diagrams', 'PLWeicFreBUYCuNX9eIFvxSXfvqmQZ56GV'],
    ['price-determination-in-a-competitive-market', 'Demand and supply diagrams', 'PLWeicFreBUYCuNX9eIFvxSXfvqmQZ56GV'],
    ['perfect-competition-and-monopoly', 'Market structure diagrams', 'PLWeicFreBUYAkFuVvehYzvo6oZnRCcHUc'],
    ['market-structures', 'Market structures · diagrams', 'PLWeicFreBUYAkFuVvehYzvo6oZnRCcHUc'],
    ['market-failure', 'Market failure diagrams', 'PLWeicFreBUYBRcEEeVbCYFxKqrYEBT4WK'],
    ['government-intervention', 'Price controls and intervention diagrams', 'PLWeicFreBUYCuNX9eIFvxSXfvqmQZ56GV'],
    ['aggregate-demand-and-supply', 'AD and AS diagrams', 'PLWeicFreBUYAFmz0NbEJkb1Lk6T6lY_a3'],
    ['measures-of-economic-performance', 'Inflation and unemployment diagrams', 'PLWeicFreBUYBrW52KNuBPAAq4YuTHqQQo'],
    ['economic-growth', 'Growth diagrams', 'PLWeicFreBUYBrW52KNuBPAAq4YuTHqQQo'],
    ['macroeconomic-objectives-and-policy', 'Year 1 macroeconomics playlist', macro],
    ['financial-markets-and-monetary-policy', 'Financial markets', 'PLWeicFreBUYCU4IjUPrKMzP5XIt-5idCu'],
    ['fiscal-and-supply-side-policies', 'Fiscal policy', macro, 'NEcfy0HpewQ'],
    ['supply-side-policies', 'Supply side · Year 1 macro playlist', macro],
    ['the-international-economy', 'International trade diagrams', 'PLWeicFreBUYDtdp2JwDmZIYH3ROWG5wDM']
  ];
  A.lessons = maths.map(([code, title, video, list, sub]) => ({
    subject: 'maths', topic: byCode.get(code), teacher: 'Bicen Maths', title, video, list, sub
  })).concat(economics.map(([key, title, list, video]) => ({
    subject: 'econ', topic: 'e-' + key, teacher: 'EconplusDal', title, list, video
  })));
})();
