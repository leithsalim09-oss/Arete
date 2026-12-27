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
      'Economic methodology': 'ec-positive-normative ec-social-science ec-word-positive ec-word-normative',
      'Economic activity and resources': 'ec-factors ec-word-enterprise ec-word-capital-factor',
      'Scarcity, choice and opportunity cost': 'ec-scarcity ec-opportunity-cost ec-word-trade-off',
      'Production possibility diagrams': 'ec-ppf ec-ppf-efficiency'
    },
    'e-individual-economic-decision-making': {
      'Rational choice and utility': 'ec-rational-consumer ec-diminishing-mu ec-word-utility ec-word-marginal-utility',
      'Imperfect information': '',
      'Behavioural economics': 'ec-bounded-rationality ec-bounded-self-control ec-biases ec-altruism-fairness ec-thumb-ped ec-self-control-demerit ec-word-rule-of-thumb ec-word-anchoring-def ec-word-availability ec-word-social-norm ec-word-altruism',
      'Choice architecture and nudges': 'ec-choice-architecture ec-def-nudge ec-choice-types ec-nudge-uk ec-word-framing ec-word-default ec-word-restricted ec-word-mandated'
    },
    'e-price-determination-in-a-competitive-market': {
      Demand: 'ec-effective-demand ec-move-or-shift ec-sort-shifts ec-word-ceteris-paribus',
      Supply: 'ec-why-supply-slopes ec-supply-is-mc ec-move-or-shift ec-sort-shifts ec-word-supply',
      'Market equilibrium': 'ec-excess ec-equilibrium ec-both-rise ec-ds-assumptions ec-supply-falls ec-word-market ec-word-competitive-market ec-word-disequilibrium',
      'Related markets': 'ec-joint-demand ec-competitive-demand ec-composite-demand ec-derived-demand ec-joint-supply ec-linked-market'
    },
    'e-elasticity': {
      'Price elasticity of demand': 'ec-def-ped ec-ped-calc ec-ped-factors ec-sort-elasticities ec-pct-mistake ec-word-elastic ec-word-inelastic ec-word-unitary ec-word-perfectly-elastic ec-word-perfectly-inelastic',
      'PED and total revenue': 'ec-ped-calc ec-ped-revenue ec-word-total-revenue',
      'Income elasticity of demand': 'ec-def-yed ec-yed-calc ec-sort-elasticities ec-word-normal-good ec-word-inferior-good',
      'Cross elasticity of demand': 'ec-def-xed ec-xed ec-xed-firms ec-xed-regulators ec-sort-elasticities',
      'Price elasticity of supply': 'ec-def-pes ec-pes-factors ec-demand-rises-inelastic ec-sort-elasticities',
      'Elasticity in use': 'ec-inelastic-minimum ec-surplus-largest ec-elastic-compare'
    },
    'e-production-costs-and-revenue': {
      Productivity: 'ec-def-productivity ec-productivity-calc',
      'Specialisation and the division of labour': 'ec-division-labour ec-specialisation-money ec-word-specialisation',
      'Diminishing returns and returns to scale': 'ec-short-long-run ec-diminishing-returns ec-returns-to-scale ec-diseconomies-vs-returns',
      Costs: 'ec-cost-calc ec-cost-curves ec-word-fixed-cost ec-word-variable-cost ec-word-marginal-cost ec-word-average-cost',
      'Economies of scale': 'ec-economies-scale ec-external-economies ec-diseconomies ec-diseconomies-vs-returns ec-lrac ec-mes-market ec-word-economies-of-scale ec-word-diseconomies-def ec-word-mes',
      Revenue: 'ec-ar-is-demand ec-revenue-curves ec-word-marginal-revenue',
      Profit: 'ec-normal-supernormal ec-role-of-profit',
      'Technological change': 'ec-invention-innovation ec-creative-destruction'
    },
    'e-perfect-competition-and-monopoly': {
      'Perfect competition': 'ec-perfect-assumptions ec-price-taker ec-perfect-comp ec-efficiency-conditions ec-pc-allocative ec-word-productive-efficiency ec-word-allocative-efficiency ec-word-perfect-competition',
      Monopoly: 'ec-def-monopoly ec-monopoly-sources ec-monopoly-diagram ec-monopoly-benefits ec-monopoly-costs ec-natural-monopoly ec-monopoly-surplus ec-word-price-maker',
      'Price discrimination': 'ec-def-price-disc ec-price-disc-conditions ec-price-disc-effects ec-price-disc-diagram',
      'Consumer and producer surplus': 'ec-def-surplus ec-surplus-diagram ec-monopoly-surplus'
    },
    'e-market-structures': {
      'Firms\' objectives': 'ec-profit-max ec-firm-objectives ec-satisficing ec-ownership-control ec-word-principal-agent',
      Efficiency: 'ec-static-dynamic',
      'Monopolistic competition': 'ec-monopolistic-features ec-monopolistic-long-run ec-word-monopolistic-competition ec-word-differentiation',
      Oligopoly: 'ec-oligopoly-features ec-concentration-ratio ec-collusive-noncollusive ec-cartel ec-kinked-demand ec-eval-kinked ec-price-leadership ec-nonprice-competition ec-word-oligopoly ec-word-collusion ec-word-price-war',
      'Contestability and competition': 'ec-market-spectrum ec-contestable ec-sunk-costs ec-hit-and-run ec-contestable-profit ec-word-barrier'
    },
    'e-the-labour-market': {
      'Demand for labour': 'ec-labour-derived ec-mrp-formula ec-def-mrp ec-mrp-slope ec-sort-labour ec-labour-elasticity ec-eval-labour-demand ec-labour-demand ec-word-labour-demand ec-word-mpp ec-word-ed-labour',
      'Supply of labour': 'ec-sort-labour ec-long-training ec-word-labour-supply ec-word-es-labour ec-word-non-monetary',
      'Wages in a competitive market': 'ec-labour-demand ec-eval-labour-demand ec-labour-supply-rises ec-labour-shortage ec-word-wage-differential',
      'Monopsony and trade unions': 'ec-def-monopsony ec-monopsony ec-union-competitive ec-union-power ec-union-example ec-floor-monopsony ec-word-mcl ec-word-trade-union ec-word-collective-bargaining',
      'The national minimum wage': 'ec-floor-monopsony ec-nlw-rate ec-nmw-benefits ec-nmw-costs ec-minwage-elasticity ec-low-pay-commission ec-minwage ec-word-minimum-wage',
      'Wage discrimination': 'ec-def-wage-disc ec-wage-disc-diagram'
    },
    'e-income-and-wealth-distribution': {
      'Income, wealth and equity': 'ec-income-wealth ec-equality-equity ec-inequality-causes ec-skilled-pay ec-wealth-income ec-wealth-mobility ec-word-income ec-word-wealth ec-word-equity',
      'Lorenz curve and Gini coefficient': 'ec-lorenz ec-gini ec-eval-gini',
      Poverty: 'ec-absolute-poverty ec-relative-poverty ec-word-poverty-trap',
      'Redistribution policies': 'ec-poverty-policies ec-inequality-benefits ec-inequality-costs ec-eval-wealth-tax ec-word-means-tested'
    },
    'e-market-failure': {
      'The price mechanism': 'ec-price-functions ec-should-price-decide ec-word-price-mechanism',
      'Complete and partial market failure': 'ec-def-market-failure ec-complete-partial ec-no-market-clean-air ec-word-missing-market',
      'Public goods and common resources': 'ec-public-good ec-free-rider ec-quasi-public ec-tech-excludable ec-tragedy-commons ec-sort-goods ec-word-private-good',
      Externalities: 'ec-def-externality ec-externality ec-neg-consumption ec-pos-production ec-pos-consumption ec-word-private-cost ec-word-external-cost ec-word-social-cost ec-word-external-benefit ec-word-social-benefit ec-word-social-optimum ec-word-welfare-loss ec-word-property-rights',
      'Merit and demerit goods': 'ec-def-merit ec-def-demerit ec-merit-judgement ec-sort-goods',
      'Information failure and other causes': 'ec-other-causes ec-immobility ec-def-asymmetric ec-information-failure ec-food-information ec-imperfect-asymmetric ec-word-factor-immobility'
    },
    'e-government-intervention': {
      'Indirect taxes and subsidies': 'ec-tax ec-specific-advalorem ec-tax-optimum ec-eval-tax-inelastic ec-sugar-levy ec-eval-tax-information ec-sugar-alternatives ec-tax-welfare ec-subsidy-cost ec-subsidy-optimum ec-eval-subsidy ec-word-subsidy',
      'Price controls': 'ec-max-price ec-max-price-example ec-min-price ec-min-price-example ec-depends-max-price ec-rent-control-example ec-word-maximum-price ec-word-minimum-price ec-word-illegal-market',
      'Regulation, permits and state provision': 'ec-weak-regulation ec-depends-regulation ec-regulation-worked ec-permits-chain ec-depends-permits ec-depends-state ec-depends-nudges ec-road-pricing-example ec-property-rights ec-word-permit ec-word-regulation ec-word-state-provision',
      'Competition policy': 'ec-cma-role ec-cma-example ec-word-competition-policy ec-word-merger',
      'Public ownership and privatisation': 'ec-def-privatisation ec-def-deregulation ec-privatisation-example ec-public-ownership-example ec-privatisation-efficiency ec-eval-privatisation ec-def-capture',
      'Government failure': 'ec-def-government-failure ec-gov-failure-causes ec-hs2-example ec-def-capture ec-word-unintended'
    },
    'e-measures-of-economic-performance': {
      'Economic indicators': 'ec-unemployment-measures ec-pct-change-macro ec-percentage-points',
      'Measuring inflation': 'ec-cpi-built ec-cpi-rpi ec-real-change',
      'Index numbers': 'ec-index-number',
      'National income and living standards': 'ec-real-gdp ec-gdp-per-capita ec-gdp-limits ec-word-gdp ec-word-nominal-gdp',
      'Comparing countries': 'ec-ppp'
    },
    'e-aggregate-demand-and-supply': {
      'National income and the circular flow': 'ec-injections ec-word-circular-flow ec-word-injection ec-word-withdrawal ec-word-national-income',
      'Components of aggregate demand': 'ec-ad-formula ec-investment-factors ec-ad-slope ec-ad-rises ec-mortgage-effect ec-saving-investment ec-bankrate ec-word-ad ec-word-consumption ec-word-investment ec-word-saving ec-word-disposable-income ec-word-net-exports ec-word-wealth-effect',
      'The multiplier and accelerator': 'ec-accelerator ec-def-multiplier ec-multiplier-calc ec-multiplier-size ec-multiplier-accelerator ec-multiplier-diagram ec-word-mpc',
      'Short-run aggregate supply': 'ec-sras-falls ec-sras-rises ec-shifts ec-word-as ec-word-sras',
      'Long-run aggregate supply': 'ec-lras-rises ec-eval-training ec-shifts ec-word-as ec-word-lras',
      'Macroeconomic equilibrium and shocks': 'ec-spare-capacity ec-shocks ec-pound ec-shifts ec-word-macro-equilibrium ec-word-price-level ec-word-spare-capacity'
    },
    'e-economic-growth': {
      'Causes of economic growth': 'ec-def-growth ec-sr-lr-growth ec-lr-growth-causes ec-word-short-run-growth ec-word-long-run-growth',
      'The economic cycle': 'ec-def-recession ec-cycle-indicators ec-word-economic-cycle ec-word-boom',
      'Output gaps': 'ec-output-gaps ec-word-positive-gap ec-word-negative-gap ec-word-potential-output ec-word-trend-growth',
      'Costs, benefits and sustainability': 'ec-growth-benefits ec-growth-costs ec-sustainable-growth',
      'Shocks and instability': 'ec-ad-falls ec-instability-causes ec-word-asset-bubble ec-word-animal-spirits ec-word-herding ec-word-speculation'
    },
    'e-macroeconomic-objectives-and-policy': {
      'Objectives and conflicts': 'ec-objectives ec-objective-conflicts ec-word-price-stability',
      'Types and causes of unemployment': 'ec-un-cyclical ec-un-structural ec-un-real-wage ec-un-types ec-def-nru ec-nru-factors ec-lower-nru ec-word-unemployment ec-word-frictional ec-word-seasonal ec-word-voluntary ec-word-involuntary',
      'Causes of inflation': 'ec-inflation-words ec-demand-cost ec-fisher ec-cost-push-example ec-word-inflation ec-word-deflation ec-word-disinflation ec-word-demand-pull ec-word-cost-push ec-word-velocity ec-word-wage-price-spiral ec-word-inflation-expectations',
      'Consequences of inflation and deflation': 'ec-inflation-words ec-inflation-costs ec-deflation-costs ec-real-wages ec-word-real-wage ec-word-deflation',
      'The Phillips curve': 'ec-srpc ec-lrpc ec-word-phillips ec-word-stagflation'
    },
    'e-financial-markets-and-monetary-policy': {
      'Money and financial markets': 'ec-money-functions ec-narrow-broad ec-three-markets ec-word-money ec-word-money-market ec-word-capital-market ec-word-forex ec-word-money-supply',
      'Bonds and shares': 'ec-debt-equity ec-bond-yield ec-word-bond ec-word-share ec-word-coupon ec-word-yield ec-word-maturity',
      'Commercial and investment banks': 'ec-bank-roles ec-banks-create-money ec-liquidity-profit ec-word-commercial-bank ec-word-investment-bank ec-word-liquidity',
      'Monetary policy': 'ec-boe-functions ec-mpc-target ec-bank-rate-consumption ec-eval-bank-rate-lag ec-mpc-looks-at ec-def-qe ec-qe-chain ec-qe-uk ec-forward-guidance ec-funding-lending ec-word-central-bank ec-word-monetary-policy ec-word-bank-rate ec-word-transmission',
      'Regulation and financial stability': 'ec-regulators ec-why-banks-fail ec-moral-hazard ec-systemic-risk ec-word-capital-ratio ec-word-liquidity-ratio ec-word-last-resort'
    },
    'e-fiscal-and-supply-side-policies': {
      'Taxes and government spending': 'ec-direct-indirect ec-good-tax ec-eval-vat ec-word-direct-tax ec-word-indirect-tax ec-word-current-spending ec-word-capital-spending ec-word-transfer',
      'Progressive, proportional and regressive taxes': 'ec-progressive-tax ec-eval-vat ec-word-progressive ec-word-regressive ec-word-proportional',
      'Effects of fiscal policy': 'ec-def-fiscal ec-crowding-out ec-eval-tax-rise ec-word-expansionary ec-word-contractionary ec-word-discretionary',
      'Budget balance and national debt': 'ec-deficit-debt ec-debt-ratio ec-debt-causes ec-debt-effects ec-three-deficits ec-obr ec-word-budget-deficit ec-word-budget-surplus ec-word-national-debt',
      'Cyclical and structural deficits': 'ec-cyclical-structural ec-auto-stabilisers ec-growth-budget'
    },
    'e-supply-side-policies': {
      'Policies and improvements': 'ec-ssp-ssi ec-ssp-types ec-word-supply-side-policy',
      'Free-market policies': 'ec-ssp-types ec-eg-corporation-tax ec-eg-full-expensing ec-word-free-market-ssp ec-word-labour-flexibility ec-word-trickle-down',
      'Interventionist policies': 'ec-ssp-types ec-eg-hs2 ec-underinvest-training ec-word-interventionist-ssp ec-word-human-capital ec-word-infrastructure ec-word-industrial-policy',
      'Unemployment and incentives to work': 'ec-laffer ec-eg-income-tax',
      'Effects on the economy': 'ec-ssp-inflation ec-training-inflation ec-ssp-eval ec-ad-then-lras'
    },
    'e-the-international-economy': {
      Globalisation: 'ec-def-globalisation ec-globalisation-causes ec-globalisation-ldc ec-globalisation-dc ec-mnc',
      'Trade and protectionism': 'ec-absolute-comparative ec-comparative-calc ec-trade-benefits ec-trade-costs ec-tariff ec-other-protection ec-eg-protection ec-trade-blocs ec-wto ec-word-tariff-def ec-word-quota ec-word-export-subsidy ec-word-protectionism ec-word-free-trade ec-word-free-trade-area ec-word-customs-union ec-word-single-market ec-word-infant-industry ec-word-dumping',
      'The balance of payments': 'ec-current-account-parts ec-fdi-portfolio ec-switching-reducing ec-ca-deficit-matters ec-word-balance-of-payments ec-word-current-account ec-word-ca-deficit ec-word-primary-income ec-word-secondary-income ec-word-switching ec-word-reducing ec-word-competitiveness',
      'Exchange rate systems': 'ec-pound-market ec-marshall-lerner ec-j-curve ec-eval-depreciation-inflation ec-stop-currency-rising ec-currency-union ec-fixed-floating ec-word-exchange-rate ec-word-appreciation ec-word-depreciation ec-word-devaluation ec-word-revaluation ec-word-floating ec-word-fixed ec-word-currency-union-def ec-word-hot-money',
      'Economic growth and development': 'ec-growth-development ec-hdi ec-development-barriers ec-aid-trade ec-word-development ec-word-aid'
    }
  });
  // a question filed under one part that cannot be done without another: these words mean it needs that part as well
  const ALSO = { 'e-the-labour-market': [[/monopson|trade union|(one|single) (large |big )?employer|only (large )?employer|power to set wages/i, 'Monopsony and trade unions'], [/minimum wage/i, 'The national minimum wage']] };
  const CARD = {}; // card id: the parts it needs
  Object.values(ECON).forEach((t) => Object.keys(t).forEach((n) => t[n].split(' ').filter(Boolean).forEach((pid) => (CARD[pid] = CARD[pid] || []).push(n))));
  P.cardParts = (pid) => CARD[pid] || [];

  // Maths cards that also use another topic. A card waits until every topic here is revised as well as its own (Leith, 27 Dec
  // 2026: a card on parametric areas came up when only definite integrals were done). Name a topic when the card cannot be
  // answered without its method, not when it only turns up in a number or a graph. A new card like that needs a line here.
  const NEEDS = (P.NEEDS = {
    'ma-flip': '1.6.4', 'ma-big-fractions': '1.4.6 1.8.5', 'ma-vertical': '1.3.2', 'ma-paramarea': '1.8.2', 'ma-big-parametric': '1.7.4 1.8.2 1.8.4 1.8.5',
    'ma-big-series': '1.4.1 1.4.2', 'ma-roundup': '1.6.4', 'ma-big-geometric': '1.6.4',
    'ma-nosol': '1.5.3', 'ma-angledouble': '1.8.1', 'ma-divide': '1.5.5', 'ma-radmode': '1.8.1', 'ma-big-trig': '1.5.5',
    'ma-propmodel': '1.7.1', 'ma-ratesign': '1.7.1', 'ma-big-model': '1.6.4 1.7.1',
    'ma-dcos': '1.7.3', 'ma-normal': '1.7.1', 'ma-big-stationary': '1.7.1 1.7.3', 'ma-big-optimise': '1.5.0', 'ma-flipdx': '1.5.4',
    'ma-intln': '1.8.4', 'ma-rewrite': '1.5.4 1.5.5', 'ma-big-area': '1.7.2', 'ma-limitsum': '1.8.2', 'ma-big-substitution': '1.5.5', 'ma-whichu': '1.8.4',
    'ma-big-numerical': '1.7.1 1.7.3 1.9.0 1.9.2', 'ma-nrfail': '1.7.1 1.7.3', 'ma-trapezium': '1.7.0', 'ma-big-trapezium': '1.6.3 1.7.0',
    'ma-normapprox': '2.4.0', 'ma-continuity': '2.4.0', 'ma-hypotheses': '2.5.2', 'ma-conclusion': '2.5.2', 'ma-testfault': '2.5.2', 'ma-samplemean': '2.4.1 2.5.2',
    'ma-displacement': '3.7.3', 'ma-suvatorcalc': '3.7.3', 'ma-speedvector': '3.7.3', 'ma-missingforce': '3.8.5', 'ma-slack': '3.8.5', 'ma-ladder': '3.8.5'
  });
  const topicAt = (code) => { const s = A.subject('maths'); return s && s.topics.find((t) => t.name.split(' ')[0] === code); };
  // the other topics this card is still waiting for
  P.short = (c) => (NEEDS[c.pid] ? NEEDS[c.pid].split(' ').map(topicAt).filter((t) => t && !isOn(t.id)) : []);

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
  // can this question be asked? Always, unless its topic is half done and it is on a part that is not, or it needs parametric
  // equations and they are not revised
  // A few parametric questions are filed under areas and circles: on a revised topic they wait for parametric equations too
  const PARAM = '1.3.2', isParam = (q) => /^m-1-/.test(q.topicId || '') && !/^m-1-(3-[23]|7-4)-/.test(q.topicId) && /parametric equations/i.test([q.q].concat((q.parts || []).map((p) => p.q)).join(' '));
  P.ok = (q) => {
    if (isOn(q.topicId) && isParam(q)) { const t = topicAt(PARAM); if (t && !isOn(t.id)) return false; }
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
