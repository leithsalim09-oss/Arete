/* The parts of a topic, so a big one can be half revised: "Demand for labour" done, "Monopsony and trade unions" not yet.
   Leith, 25 Dec 2026: "im revising labour markets but obviously i cant do the whole of it ... if it comes up in cards or quali
   i will just get it wrong". Rules: docs/revise.md, "Half a topic".
   A part is a sub-topic of the question bank (q.subtopic), so a question knows its part. ECON says which part each Economics
   card is on. A card listed under two parts needs both. A card listed nowhere waits until the whole topic is revised.
   The parts done are kept with the topic's switch: state.cardTopics[topicId] = { on: 0, t, parts: [names] }. */
(function () {
  const A = window.A, P = (A.parts = {});
  const ECON = (P.ECON = {
    'e-economic-methodology-and-the-economic-problem': {
      'Economic methodology': 'ec-positive-normative ec-social-science',
      'Economic activity and resources': 'ec-factors',
      'Scarcity, choice and opportunity cost': 'ec-scarcity ec-opportunity-cost',
      'Production possibility diagrams': 'ec-ppf ec-ppf-efficiency'
    },
    'e-individual-economic-decision-making': {
      'Rational choice and utility': 'ec-rational-consumer ec-diminishing-mu',
      'Imperfect information': '',
      'Behavioural economics': 'ec-bounded-rationality ec-bounded-self-control ec-biases ec-altruism-fairness ec-thumb-ped ec-self-control-demerit',
      'Choice architecture and nudges': 'ec-choice-architecture ec-def-nudge ec-choice-types ec-nudge-uk'
    },
    'e-price-determination-in-a-competitive-market': {
      Demand: 'ec-effective-demand ec-move-or-shift ec-sort-shifts',
      Supply: 'ec-why-supply-slopes ec-supply-is-mc ec-move-or-shift ec-sort-shifts',
      'Market equilibrium': 'ec-excess ec-equilibrium ec-both-rise ec-ds-assumptions ec-supply-falls',
      'Related markets': 'ec-joint-demand ec-competitive-demand ec-composite-demand ec-derived-demand ec-joint-supply ec-linked-market'
    },
    'e-elasticity': {
      'Price elasticity of demand': 'ec-def-ped ec-ped-calc ec-ped-factors ec-sort-elasticities ec-pct-mistake',
      'PED and total revenue': 'ec-ped-calc ec-ped-revenue',
      'Income elasticity of demand': 'ec-def-yed ec-yed-calc ec-sort-elasticities',
      'Cross elasticity of demand': 'ec-def-xed ec-xed ec-xed-firms ec-xed-regulators ec-sort-elasticities',
      'Price elasticity of supply': 'ec-def-pes ec-pes-factors ec-demand-rises-inelastic ec-sort-elasticities',
      'Elasticity in use': 'ec-inelastic-minimum ec-surplus-largest ec-elastic-compare'
    },
    'e-production-costs-and-revenue': {
      Productivity: 'ec-def-productivity ec-productivity-calc',
      'Specialisation and the division of labour': 'ec-division-labour ec-specialisation-money',
      'Diminishing returns and returns to scale': 'ec-short-long-run ec-diminishing-returns ec-returns-to-scale ec-diseconomies-vs-returns',
      Costs: 'ec-cost-calc ec-cost-curves',
      'Economies of scale': 'ec-economies-scale ec-external-economies ec-diseconomies ec-diseconomies-vs-returns ec-lrac ec-mes-market',
      Revenue: 'ec-ar-is-demand ec-revenue-curves',
      Profit: 'ec-normal-supernormal ec-role-of-profit',
      'Technological change': 'ec-invention-innovation ec-creative-destruction'
    },
    'e-perfect-competition-and-monopoly': {
      'Perfect competition': 'ec-perfect-assumptions ec-price-taker ec-perfect-comp ec-efficiency-conditions ec-pc-allocative',
      Monopoly: 'ec-def-monopoly ec-monopoly-sources ec-monopoly-diagram ec-monopoly-benefits ec-monopoly-costs ec-natural-monopoly ec-monopoly-surplus',
      'Price discrimination': 'ec-def-price-disc ec-price-disc-conditions ec-price-disc-effects ec-price-disc-diagram',
      'Consumer and producer surplus': 'ec-def-surplus ec-surplus-diagram ec-monopoly-surplus'
    },
    'e-market-structures': {
      'Firms\' objectives': 'ec-profit-max ec-firm-objectives ec-satisficing ec-ownership-control',
      Efficiency: 'ec-static-dynamic',
      'Monopolistic competition': 'ec-monopolistic-features ec-monopolistic-long-run',
      Oligopoly: 'ec-oligopoly-features ec-concentration-ratio ec-collusive-noncollusive ec-cartel ec-kinked-demand ec-eval-kinked ec-price-leadership ec-nonprice-competition',
      'Contestability and competition': 'ec-market-spectrum ec-contestable ec-sunk-costs ec-hit-and-run ec-contestable-profit'
    },
    'e-the-labour-market': {
      'Demand for labour': 'ec-labour-derived ec-mrp-formula ec-def-mrp ec-mrp-slope ec-sort-labour ec-labour-elasticity ec-eval-labour-demand ec-labour-demand',
      'Supply of labour': 'ec-sort-labour ec-long-training',
      'Wages in a competitive market': 'ec-labour-demand ec-eval-labour-demand ec-labour-supply-rises ec-labour-shortage',
      'Monopsony and trade unions': 'ec-def-monopsony ec-monopsony ec-union-competitive ec-union-power ec-union-example ec-floor-monopsony',
      'The national minimum wage': 'ec-floor-monopsony ec-nlw-rate ec-nmw-benefits ec-nmw-costs ec-minwage-elasticity ec-low-pay-commission ec-minwage',
      'Wage discrimination': 'ec-def-wage-disc ec-wage-disc-diagram'
    },
    'e-income-and-wealth-distribution': {
      'Income, wealth and equity': 'ec-income-wealth ec-equality-equity ec-inequality-causes ec-skilled-pay ec-wealth-income ec-wealth-mobility',
      'Lorenz curve and Gini coefficient': 'ec-lorenz ec-gini ec-eval-gini',
      Poverty: 'ec-absolute-poverty ec-relative-poverty',
      'Redistribution policies': 'ec-poverty-policies ec-inequality-benefits ec-inequality-costs ec-eval-wealth-tax'
    },
    'e-market-failure': {
      'The price mechanism': 'ec-price-functions ec-should-price-decide',
      'Complete and partial market failure': 'ec-def-market-failure ec-complete-partial ec-no-market-clean-air',
      'Public goods and common resources': 'ec-public-good ec-free-rider ec-quasi-public ec-tech-excludable ec-tragedy-commons ec-sort-goods',
      Externalities: 'ec-def-externality ec-externality ec-neg-consumption ec-pos-production ec-pos-consumption',
      'Merit and demerit goods': 'ec-def-merit ec-def-demerit ec-merit-judgement ec-sort-goods',
      'Information failure and other causes': 'ec-other-causes ec-immobility ec-def-asymmetric ec-information-failure ec-food-information ec-imperfect-asymmetric'
    },
    'e-government-intervention': {
      'Indirect taxes and subsidies': 'ec-tax ec-specific-advalorem ec-tax-optimum ec-eval-tax-inelastic ec-sugar-levy ec-eval-tax-information ec-sugar-alternatives ec-tax-welfare ec-subsidy-cost ec-subsidy-optimum ec-eval-subsidy',
      'Price controls': 'ec-max-price ec-max-price-example ec-min-price ec-min-price-example ec-depends-max-price ec-rent-control-example',
      'Regulation, permits and state provision': 'ec-weak-regulation ec-depends-regulation ec-regulation-worked ec-permits-chain ec-depends-permits ec-depends-state ec-depends-nudges ec-road-pricing-example ec-property-rights',
      'Competition policy': 'ec-cma-role ec-cma-example',
      'Public ownership and privatisation': 'ec-def-privatisation ec-def-deregulation ec-privatisation-example ec-public-ownership-example ec-privatisation-efficiency ec-eval-privatisation ec-def-capture',
      'Government failure': 'ec-def-government-failure ec-gov-failure-causes ec-hs2-example ec-def-capture'
    },
    'e-measures-of-economic-performance': {
      'Economic indicators': 'ec-unemployment-measures ec-pct-change-macro ec-percentage-points',
      'Measuring inflation': 'ec-cpi-built ec-cpi-rpi ec-real-change',
      'Index numbers': 'ec-index-number',
      'National income and living standards': 'ec-real-gdp ec-gdp-per-capita ec-gdp-limits',
      'Comparing countries': 'ec-ppp'
    },
    'e-aggregate-demand-and-supply': {
      'National income and the circular flow': 'ec-injections',
      'Components of aggregate demand': 'ec-ad-formula ec-investment-factors ec-ad-slope ec-ad-rises ec-mortgage-effect ec-saving-investment ec-bankrate',
      'The multiplier and accelerator': 'ec-accelerator ec-def-multiplier ec-multiplier-calc ec-multiplier-size ec-multiplier-accelerator ec-multiplier-diagram',
      'Short-run aggregate supply': 'ec-sras-falls ec-sras-rises ec-shifts',
      'Long-run aggregate supply': 'ec-lras-rises ec-eval-training ec-shifts',
      'Macroeconomic equilibrium and shocks': 'ec-spare-capacity ec-shocks ec-pound ec-shifts'
    },
    'e-economic-growth': {
      'Causes of economic growth': 'ec-def-growth ec-sr-lr-growth ec-lr-growth-causes',
      'The economic cycle': 'ec-def-recession ec-cycle-indicators',
      'Output gaps': 'ec-output-gaps',
      'Costs, benefits and sustainability': 'ec-growth-benefits ec-growth-costs ec-sustainable-growth',
      'Shocks and instability': 'ec-ad-falls ec-instability-causes'
    },
    'e-macroeconomic-objectives-and-policy': {
      'Objectives and conflicts': 'ec-objectives ec-objective-conflicts',
      'Types and causes of unemployment': 'ec-un-cyclical ec-un-structural ec-un-real-wage ec-un-types ec-def-nru ec-nru-factors ec-lower-nru',
      'Causes of inflation': 'ec-inflation-words ec-demand-cost ec-fisher ec-cost-push-example',
      'Consequences of inflation and deflation': 'ec-inflation-words ec-inflation-costs ec-deflation-costs ec-real-wages',
      'The Phillips curve': 'ec-srpc ec-lrpc'
    },
    'e-financial-markets-and-monetary-policy': {
      'Money and financial markets': 'ec-money-functions ec-narrow-broad ec-three-markets',
      'Bonds and shares': 'ec-debt-equity ec-bond-yield',
      'Commercial and investment banks': 'ec-bank-roles ec-banks-create-money ec-liquidity-profit',
      'Monetary policy': 'ec-boe-functions ec-mpc-target ec-bank-rate-consumption ec-eval-bank-rate-lag ec-mpc-looks-at ec-def-qe ec-qe-chain ec-qe-uk ec-forward-guidance ec-funding-lending',
      'Regulation and financial stability': 'ec-regulators ec-why-banks-fail ec-moral-hazard ec-systemic-risk'
    },
    'e-fiscal-and-supply-side-policies': {
      'Taxes and government spending': 'ec-direct-indirect ec-good-tax ec-eval-vat',
      'Progressive, proportional and regressive taxes': 'ec-progressive-tax ec-eval-vat',
      'Effects of fiscal policy': 'ec-def-fiscal ec-crowding-out ec-eval-tax-rise',
      'Budget balance and national debt': 'ec-deficit-debt ec-debt-ratio ec-debt-causes ec-debt-effects ec-three-deficits ec-obr',
      'Cyclical and structural deficits': 'ec-cyclical-structural ec-auto-stabilisers ec-growth-budget'
    },
    'e-supply-side-policies': {
      'Policies and improvements': 'ec-ssp-ssi ec-ssp-types',
      'Free-market policies': 'ec-ssp-types ec-eg-corporation-tax ec-eg-full-expensing',
      'Interventionist policies': 'ec-ssp-types ec-eg-hs2 ec-underinvest-training',
      'Unemployment and incentives to work': 'ec-laffer ec-eg-income-tax',
      'Effects on the economy': 'ec-ssp-inflation ec-training-inflation ec-ssp-eval ec-ad-then-lras'
    },
    'e-the-international-economy': {
      Globalisation: 'ec-def-globalisation ec-globalisation-causes ec-globalisation-ldc ec-globalisation-dc ec-mnc',
      'Trade and protectionism': 'ec-absolute-comparative ec-comparative-calc ec-trade-benefits ec-trade-costs ec-tariff ec-other-protection ec-eg-protection ec-trade-blocs ec-wto',
      'The balance of payments': 'ec-current-account-parts ec-fdi-portfolio ec-switching-reducing ec-ca-deficit-matters',
      'Exchange rate systems': 'ec-pound-market ec-marshall-lerner ec-j-curve ec-eval-depreciation-inflation ec-stop-currency-rising ec-currency-union ec-fixed-floating',
      'Economic growth and development': 'ec-growth-development ec-hdi ec-development-barriers ec-aid-trade'
    }
  });
  // a question filed under one part that cannot be done without another: these words mean it needs that part as well
  const ALSO = { 'e-the-labour-market': [[/monopson|trade union|(one|single) (large |big )?employer|only (large )?employer|power to set wages/i, 'Monopsony and trade unions'], [/minimum wage/i, 'The national minimum wage']] };
  const CARD = {}; // card id: the parts it needs
  Object.values(ECON).forEach((t) => Object.keys(t).forEach((n) => t[n].split(' ').filter(Boolean).forEach((pid) => (CARD[pid] = CARD[pid] || []).push(n))));
  P.cardParts = (pid) => CARD[pid] || [];

  const LEAST = 3; // fewer questions than this is not worth a part of its own: it waits for the whole topic
  let memo = { n: -1, by: {} };
  // the parts of a topic, in the order to learn them, or none when it is small (done in one go) or does not split
  P.of = (id) => {
    if (ECON[id]) return Object.keys(ECON[id]);
    const t = A.topic(id), n = A.state.questions.length; if (!t) return [];
    if (memo.n !== n) memo = { n, by: {} };
    if (!memo.by[id]) { const l = A.revise.size(id) < A.revise.CFG.BIG[0] ? [] : A.subtopicsOf(t.subject.id, id).filter((x) => x[1] >= LEAST).map((x) => x[0]); memo.by[id] = l.length > 1 ? l : []; }
    return memo.by[id];
  };
  const isOn = (id) => { const t = A.topic(id); return !!t && A.playCards.topicOn(t.subject.id, id); };
  // the parts that are done: all of them once the topic is revised
  P.done = (id) => { if (isOn(id)) return P.of(id).slice(); const e = (A.state.cardTopics || {})[id], d = (e && e.parts) || [], all = d.length ? P.of(id) : []; return all.filter((n) => d.includes(n)); };
  P.partly = (id) => !isOn(id) && P.done(id).length > 0;
  // how much of it is left, 0 to 1
  P.left = (id) => { const n = P.of(id).length; return n ? 1 - P.done(id).length / n : 1; };
  // started in Revise without saying which parts, so nothing can be tested fairly yet
  P.unsaid = (id) => { const w = ((A.state.revise || {}).worked || {})[id]; return w > 0 && !isOn(id) && P.of(id).length > 0 && !P.done(id).length; };
  // can this question be asked? Always, unless its topic is half done and it is on a part that is not
  P.ok = (q) => {
    if (!P.partly(q.topicId)) return true;
    const d = P.done(q.topicId); if (!d.includes(q.subtopic || '')) return false;
    const also = ALSO[q.topicId]; if (!also) return true;
    const text = [q.q].concat((q.parts || []).map((p) => p.q)).join(' ');
    return also.every(([re, n]) => d.includes(n) || !re.test(text));
  };
  // can this card come up, when its topic is half done?
  P.card = (c) => { if (!c.topicId || !P.partly(c.topicId)) return false; const need = P.cardParts(c.pid), d = P.done(c.topicId); return need.length > 0 && need.every((n) => d.includes(n)); };
  // how many of the topic's cards are in Today now
  P.cards = (id) => A.fc.topicCards(id).filter(P.card).length;
  // say which parts are done. All of them is the same as revising the topic
  P.set = (id, names) => {
    const all = P.of(id), d = all.filter((n) => names.includes(n));
    if (d.length === all.length) A.playCards.setTopic(id, true);
    else (A.state.cardTopics = A.state.cardTopics || {})[id] = { on: 0, t: Date.now(), parts: d };
    return d.length;
  };
})();
