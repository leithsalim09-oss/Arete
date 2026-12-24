"""Ratings and sub-topics for the Economics pack: one entry per question, each judged on its own (Leith, 23 Dec 2026).

Elasticity and Production, costs and revenue: this file is the only place a question's difficulty is set. gen.py
overwrites the first-guess number a topic module passes, and refuses to build if any question has no entry or an entry
matches no question. Topics written with topic.py carry each rating and its evidence beside the question instead.

Bands: B 1550-1690, A 1700-1890, A* 1900-2040. A* means only the strongest candidates get near full marks.
Evidence, from docs/econ-examiner-reports.md and docs/papers/econ/report-*.md:
- Paper 3 MCQ facility. 2022: Q8 (TR from a demand figure) and Q20 (price taker's AR and MR) were in the 65%+ group.
  2023 (mean just under 55%): Q3 (XED), Q9, Q13 (diminishing returns) and Q14 (TR max, MR = 0) were neither easy
  (80%+) nor demanding (under 35%). 2025 (mean just under 50%): Q7 (returns to scale) and Q13 (PES figure) were not
  among the eight at 30% or less; Q8 (economic profit) was about 30%, with over 60% choosing the accounting profit.
  Lowest of all: 2022 Q10 (19%, subtracting growth rates), 2025 Q12 (about 20%, absolute vs relative), 2025 Q25 (just
  over 5%, who keeps the tariff revenue), 2023 Q22 (31%, outputs compared instead of opportunity costs).
- Paper 1 two-mark calculations: about 55% full marks (Nov 2020); index number (2023 Q1) over half scored 0;
  wrong percentage base (2022 Q5) almost 40% scored 0; real terms (2024 Q1) under 10% full marks.
- Nine-markers: commonly 40% or more at Level 3 (2023); mean 6.68/9 (P2 Nov 2020 Q7). 2025 P1 Q7 (MES) harder than
  Q3 with fewer Level 3s; 2024 P1 Q7 ("how and to what extent") few showed the disequilibrium or answered "to what
  extent"; 2024 Q3 and 2025 Q3 (shifts against inelastic curves) the easier 9-markers of their papers.
- Essays: 15-mark means near 46%, 25-mark means 40-48% (P2 Nov 2020). Highest means: 2024 P1 Q13 (economies and
  diseconomies of scale); lowest: 2025 P1 Q11 (technological progress, productivity, efficiency and costs: far fewer
  Level 3s). 2023 P3 B32 (why the tea price fluctuates): only a small minority analysed why inelasticity makes price
  swings large. 2025 P1 Q4 (a maximum price is best): fewer Level 5s.
Where no report covers a question's twin, the rating says "no report" and is judged from the steps and traps."""

# old sub-topic label -> spec-level sub-topic (an S paper needs an A* in every sub-topic, so they follow the spec bullets)
SUBTOPIC = {
    'Elasticity': {
        'Price elasticity of demand: calculation': 'Price elasticity of demand', 'Determinants of PED': 'Price elasticity of demand',
        'Interpreting elasticity values': 'Price elasticity of demand', 'Short run and long run elasticity': 'Price elasticity of demand',
        'PED and price changes': 'Price elasticity of demand', 'Price elasticity of demand': 'Price elasticity of demand',
        'PED and total revenue': 'PED and total revenue', 'Unitary price elasticity of demand': 'PED and total revenue',
        'Elasticity along a linear demand curve': 'PED and total revenue',
        'Income elasticity of demand': 'Income elasticity of demand', 'Determinants of YED': 'Income elasticity of demand',
        'Cross elasticity of demand': 'Cross elasticity of demand', 'Determinants of XED': 'Cross elasticity of demand',
        'Cross and income elasticity of demand': 'Cross elasticity of demand',
        'Price elasticity of supply: calculation': 'Price elasticity of supply', 'Price elasticity of supply: figure': 'Price elasticity of supply',
        'Price elasticity of supply: determinants': 'Price elasticity of supply', 'Determinants of PES': 'Price elasticity of supply',
        'Perfectly inelastic supply': 'Price elasticity of supply',
        'Elasticity and the incidence of a tax': 'Elasticity in use', 'Elasticity and subsidies': 'Elasticity in use',
        'Elasticity and government': 'Elasticity in use', 'Elasticity and minimum prices': 'Elasticity in use',
        'Elasticity and price discrimination': 'Elasticity in use', 'Elasticity and price volatility': 'Elasticity in use',
        'Elasticity in use': 'Elasticity in use',
    },
    'Production, costs and revenue': {
        'Productivity': 'Productivity', 'Specialisation and the division of labour': 'Specialisation and the division of labour',
        'Diminishing marginal returns': 'Diminishing returns and returns to scale', 'Returns to scale': 'Diminishing returns and returns to scale',
        'Short run and long run': 'Diminishing returns and returns to scale',
        'Costs': 'Costs', 'Costs from a table': 'Costs',
        'Economies of scale': 'Economies of scale', 'Revenue': 'Revenue', 'Profit': 'Profit', 'Technological change': 'Technological change',
    },
}
SUBTOPIC_BY_TPL = {'pc_shut': 'Costs'}       # the shut-down figures read cost curves (4.1.4.4), not the short-run definition

R23 = '2023 P3 Q3 twin: neither easy nor demanding (mean 55%)'
# (tpl, text the question contains, rating, reason)
RANKS = [
    # ================= Elasticity: multiple choice =================
    ('el_xed', 'instant coffee', 1620, R23 + '; both changes rise, substitutes'),
    ('el_xed', 'butter', 1620, R23 + '; both changes rise, substitutes'),
    ('el_xed', 'off-peak train', 1630, R23 + '; substitutes, small changes'),
    ('el_xed', 'ink cartridge', 1650, R23 + '; complements: a negative value to keep'),
    ('el_xed', 'games console', 1660, R23 + '; a price fall and a negative value: two signs to handle'),
    ('el_xed', 'litre of petrol', 1650, R23 + '; complements: a negative value to keep'),
    ('el_ped', 'cinema raises', 1590, R23 + '; one-step PED from two percentage changes'),
    ('el_ped', 'bus company raises', 1600, R23 + '; one-step PED'),
    ('el_ped', 'avocados', 1620, R23 + '; price cut: two negatives'),
    ('el_ped', 'gym raises', 1600, R23 + '; one-step PED'),
    ('el_ped', 'matinee', 1620, R23 + '; price cut: two negatives'),
    ('el_yed', '£31 500', 1650, R23 + '; value plus classification, two judgements'),
    ('el_yed', '£32 400', 1680, R23 + '; negative YED: inferior good'),
    ('el_yed', '£30 800', 1650, R23 + '; value plus classification'),
    ('el_yed', '£33 600', 1660, R23 + '; value plus classification (luxury)'),
    ('el_yed', '£28 600', 1680, R23 + '; negative YED: inferior good'),
    ('el_pes', 'strawberries', 1610, R23 + '; one-step PES'),
    ('el_pes', 'e-scooter', 1610, R23 + '; one-step PES'),
    ('el_pes', 'new homes', 1630, R23 + '; large numbers, one-step PES'),
    ('el_tr_pct', 'train company', 1740, 'no report; exact compounding (1.1 × 0.96) needed, not a single step'),
    ('el_tr_pct', 'chocolate maker', 1740, 'no report; exact compounding with elastic demand'),
    ('el_tr_pct', 'museum', 1760, 'no report; a price cut that lowers revenue although more people come'),
    ('el_tr_fig', 'theme park', 1600, '2022 P3 Q8 twin: 65%+ facility'),
    ('el_tr_fig', 'compost', 1600, '2022 P3 Q8 twin: 65%+ facility'),
    ('el_tr_fig', 'phone contract', 1620, '2022 P3 Q8 twin, 65%+; a price rise, rectangles the other way round'),
    ('el_tr_fig', 'parking space', 1610, '2022 P3 Q8 twin: 65%+ facility'),
    ('el_pes_fig', 'cardboard boxes', 1700, '2025 P3 Q13 twin: above 30%, below 80%; unit-elastic slip offered'),
    ('el_pes_fig', 'hotel rooms', 1710, '2025 P3 Q13 twin: two ranges read from the figure'),
    ('el_pes_fig', 'vaccine', 1740, '2025 P3 Q13 twin; the steep section is elastic: slope misleads'),
    ('el_tax_fig', 'soft drinks', 1740, 'no report (Nov 2021); shares read from a figure'),
    ('el_tax_fig', 'cigarettes', 1740, 'no report; shares read from a figure'),
    ('el_tax_fig', 'restaurant meals', 1760, 'no report; producers bear most, against the usual expectation'),
    ('el_concept', 'greater than +1 in the UK', 1600, 'definition-level: luxury'),
    ('el_concept', 'falls as a country becomes richer', 1740, 'no report; reasoning about why YED changes, not a definition'),
    ('el_concept', 'highest positive cross elasticity', 1620, 'definition-level: close substitutes'),
    ('el_concept', 'The demand for a good is perfectly price inelastic', 1550, 'definition'),
    ('el_concept', 'small firm in a perfectly competitive', 1620, '2022 P3 Q20 shape: 65%+ facility'),
    ('el_concept', '−1 at every price', 1700, 'Nov 2021 P3 Q20 twin (no report); revenue and cost effects combined'),
    ('el_concept', 'Demand for bicycles rises suddenly', 1580, '2022 P3 Q14 twin: not in the hardest group'),
    ('el_concept', 'Valentine', 1610, 'determinant of PES, one step'),
    ('el_concept', 'more price inelastic', 1570, 'determinant of PED, definition-level'),
    ('el_concept', 'Petrol prices rise sharply and stay high', 1650, 'short and long run PED'),
    ('el_concept', 'consumers pay the largest share', 1700, 'incidence rule recalled and applied'),
    ('el_concept', 'as much tax revenue as possible', 1640, 'inelastic demand for tax revenue'),
    ('el_concept', 'midpoint of the curve', 1730, 'links PED = −1, MR = 0 and TR at a maximum'),
    ('el_concept', '−0.6', 1590, 'sign of XED, one step'),
    ('el_concept', 'During a recession', 1600, 'inferior good in a recession, one step'),
    ('el_concept', 'business travellers', 1660, 'PED in price discrimination'),
    ('el_concept', 'fluctuate more than the', 1680, 'two elasticities and supply shocks combined'),
    ('el_concept', 'subsidy of a fixed amount', 1790, 'no report; subsidy incidence is the tax rule turned round, often reversed'),
    ('el_concept', '60 000 seats', 1560, 'perfectly inelastic supply, one step'),
    ('el_concept', 'price paid by consumers rises from £1.00', 1740, 'incidence worked out from prices, then the elasticity inferred'),
    ('el_astar_index', 'index of bus fares', 1910, '2022 P3 Q10 trap: index points read as % (19% facility, over 55% chose the trap)'),
    ('el_astar_tr', 'total revenue from tickets falls', 1930, 'dividing growth factors as in a real-terms calculation (2024 P1 Q1 under 10%; 2022 P3 Q10 19%)'),
    ('el_astar_real', 'general price level', 1950, '2024 P1 Q1 trap: nominal instead of real income (under 10% full marks)'),
    ('el_astar_share', 'two bakeries', 1900, '2025 P3 Q12 trap: percentage points read as per cent (about 20%)'),
    ('el_astar_tax', 'total revenue that producers keep', 1950, '2025 P3 Q25 trap: who keeps the tax (just over 5%)'),
    # ================= Elasticity: written =================
    ('el_data', 'Flying for work and for fun', 1690, '01 PED turned into a change in quantity and then revenue; 02 two values to compare'),
    ('el_data', 'The gas bill', 1700, '01 two-step PED across two sources, with an index as the price; 02 one claim'),
    ('el_data', 'Where people fly as they get richer', 1700, '01 YED turned into a number of passengers: two steps and units; 02 one claim'),
    ('el_data', 'What else is in the basket', 1740, '01 % change in price, then XED, then a quantity; 02 two relationships to show'),
    ('el_data', 'Housing supply', 1720, '01 two-step PES; 02 one claim'),
    ('el_data', 'A tax that brings in less', 1800, '01 a real-terms change with a base that is not 100 (2024 P1 Q1: under 10% full marks); 02 a paradox to explain'),
    ('el_nine', 'Concert tickets', 1700, '2024 P1 Q3 shape: the easier 9-marker, most diagrams right'),
    ('el_nine', 'olive oil', 1710, '2025 P1 Q3 twin: easier than that paper\'s Q7'),
    ('el_nine', 'soft drinks levy', 1780, 'no report; incidence areas on a tax diagram, linked to PED'),
    ('el_nine', 'Housing near a new campus', 1840, '2024 P1 Q7 twin ("how and to what extent"): few showed the disequilibrium or answered "to what extent"'),
    ('el_nine', 'Bus fares', 1720, 'PED and revenue with a diagram, one idea'),
    ('el_nine', 'Heat pump grants', 1860, '2024 P1 Q7 shape ("how and to what extent") with subsidy incidence and PES'),
    ('el_nine', 'bumper harvest', 1760, 'counter-intuitive revenue fall: supply shift against inelastic demand'),
    ('el_essay', 'minimum price for each unit of alcohol', 1860, 'no report (2019); 15 needs both elasticities with diagrams; 25 like 2025 P1 Q4 (fewer Level 5s)'),
    ('el_essay', 'breakfast cereals', 1840, 'no report (Nov 2021); 15 accessible; 25 "always" with costs and rivals'),
    ('el_essay', 'fuel duty', 1800, '15 a list of determinants (like 2025 P1 Q9, highest 15 mean); 25 an accessible policy'),
    ('el_essay', 'cocoa, coffee, wheat', 1930, '2023 P3 B32 twin: only a small minority analysed why inelasticity makes prices swing; 25 on buffer stocks'),
    ('el_ctx', 'Capping bus fares', 1820, '40-mark context, 2024 P1 Q01-Q04 shape: one-step % change, inelastic-demand 9-marker (2024 Q3, the easier 9-marker), 25 "is the best way" with PED, XED and YED to weigh; 25-mark means 40-48%'),
    ('el_ctx', 'Household energy', 1840, '40-mark context: 01 is two steps with a pence-to-pounds conversion (2-mark full marks about 55% or lower); 9 on inelastic curves (2025 Q3); 25 "only reliable way" needs short vs long run and equity'),
    # ================= Production, costs and revenue: multiple choice =================
    ('pc_dmr', 'car wash', 1620, '2023 P3 Q13 twin: neither easy nor demanding'),
    ('pc_dmr', 'bakery', 1630, '2023 P3 Q13 twin; total output flat at the end'),
    ('pc_dmr', 'fruit farm', 1640, '2023 P3 Q13 twin; total output falls at the end'),
    ('pc_dmr', 'call centre', 1640, '2023 P3 Q13 twin; total output falls at the end'),
    ('pc_cost', 'garden chairs at different levels of output (chairs per day).\n\nOutput', None, None),   # filled in below by question
    ('pc_prod', 'furniture factory', 1680, 'two divisions then a % change (above the one-step 2-mark level)'),
    ('pc_prod', 'software firm', 1680, 'two divisions then a % change'),
    ('pc_prod', 'dairy farm', 1700, 'two divisions then a % change, with fewer workers'),
    ('pc_rts', 'chemical plant', 1620, '2025 P3 Q7 twin: not among the hardest'),
    ('pc_rts', 'A dairy increases', 1630, '2025 P3 Q7 twin; constant returns'),
    ('pc_rts', 'consultancy', 1650, '2025 P3 Q7 twin; decreasing returns'),
    ('pc_rts', 'semiconductor', 1620, '2025 P3 Q7 twin'),
    ('pc_mr', 'private tutor', 1640, '2023 P3 Q14 shape: TR then a difference'),
    ('pc_mr', 'wedding photographer', 1640, '2023 P3 Q14 shape'),
    ('pc_mr', 'boat-tour', 1640, '2023 P3 Q14 shape'),
    ('pc_trmax', 'private tutor', 1650, '2023 P3 Q14 twin: not among the hardest'),
    ('pc_trmax', 'wedding photographer', 1650, '2023 P3 Q14 twin'),
    ('pc_trmax', 'boat-tour', 1650, '2023 P3 Q14 twin'),
    ('pc_ar', 'wheat', 1600, '2022 P3 Q20 shape: 65%+ facility'),
    ('pc_ar', 'copper', 1600, '2022 P3 Q20 shape: 65%+ facility'),
    ('pc_ecoprof', 'café', 1900, '2025 P3 Q8 twin: about 30%, over 60% chose the accounting profit'),
    ('pc_ecoprof', 'plumbing', 1900, '2025 P3 Q8 twin: the opportunity cost is a rent forgone'),
    ('pc_ecoprof', 'small hotel', 1910, '2025 P3 Q8 twin: the opportunity cost is on an owned building, the least visible'),
    ('pc_maxprof', 'toy maker', 1720, 'no report; profit for every output from TR − TC'),
    ('pc_maxprof', 'jam maker', 1720, 'no report; profit for every output from TR − TC'),
    ('pc_lrac', 'cement works', 1660, 'reading MES from an LRAC figure'),
    ('pc_lrac', 'car plant', 1660, 'reading MES from an LRAC figure'),
    ('pc_shut', 'market price is £20', 1840, 'no report (2019 P1 Q11 idea); loss-making but should carry on: "shut down below ATC" is the natural slip'),
    ('pc_shut', 'market price is £8', 1760, 'below minimum AVC: must pick AVC, not ATC, as the reason'),
    ('pc_shut', 'market price is £40', 1680, 'above ATC: supernormal profit, the easiest of the three'),
    ('pc_trfig', '10 thousand units', 1620, '2023 P3 Q14 twin: MR = 0 at the top of TR'),
    ('pc_trfig', '12 thousand units', 1620, '2023 P3 Q14 twin'),
    ('pc_concept', 'best example of the division of labour', 1560, 'definition'),
    ('pc_concept', 'make money necessary', 1640, 'a link (specialisation, exchange, money) rather than a definition'),
    ('pc_concept', 'disadvantage of the division of labour', 1570, 'definition-level'),
    ('pc_concept', 'short run is best defined', 1550, 'definition'),
    ('pc_concept', 'fixed cost for a firm', 1550, 'definition'),
    ('pc_concept', 'marginal cost curve eventually rises', 1660, 'short-run cause vs long-run distractors'),
    ('pc_concept', 'wages of a firm', 1720, 'factor prices and choice of inputs (spec 4.1.4.4, never set)'),
    ('pc_concept', 'external economy of scale', 1600, 'definition-level'),
    ('pc_concept', 'diseconomies of scale in a very large firm', 1620, 'one step; diminishing returns offered as the slip'),
    ('pc_concept', 'minimum efficient scale of production is large', 1700, 'MES and market structure (2025 P1 Q7: some did not understand MES)'),
    ('pc_concept', 'innovation rather than invention', 1600, 'definition-level'),
    ('pc_concept', 'introduces robots', 1580, 'Nov 2021 P3 Q23 twin, definition-level'),
    ('pc_concept', 'DVDs', 1560, 'definition'),
    ('pc_concept', 'Normal profit is best defined', 1580, 'definition'),
    ('pc_concept', 'no barriers to entry', 1620, 'one step: entry competes profit away'),
    ('pc_concept', 'lowering its price on every unit', 1650, 'MR below AR, one link'),
    ('pc_astar_hour', 'output per hour worked', 1920, 'dividing growth factors (2024 P1 Q1 under 10%; 2022 P3 Q10 19%); output per worker is the trap'),
    ('pc_astar_spec', 'worker X can make', 1900, '2023 P3 Q22 trap: outputs compared instead of opportunity costs (31%)'),
    ('pc_astar_rts', 'buys in bulk', 1910, 'returns to scale against economies of scale; the visible concept is the trap, as in 2025 P3 Q8 and Q12'),
    ('pc_astar_avg', 'fixed costs are £120', 1900, 'working back from averages to totals; the given averages are the traps'),
    ('pc_astar_env', 'SRAC1', 1920, 'tangency is not SRAC\'s minimum; the picture invites the wrong reading (2025 P3 Q12 and Q25 pattern)'),
    ('pc_astar_mr', '401', 1900, 'the loss on earlier units is left out, as the cost of capital was in 2025 P3 Q8 (about 30%)'),
    # ================= Production, costs and revenue: written =================
    ('pc_ctx', 'Craft breweries', 1830, '40-mark context, 2025 P1 Q05-Q08 shape: index 01 (2023 P1 Q1: over half scored 0); 9 twins the MES 9-marker (2025 Q7, fewer Level 3s); 25 weighs cost against price premium'),
    ('pc_ctx', 'The four-day week', 1870, '40-mark context: 01 % change of an index (2022 P1 Q5: almost 40% used the wrong base); 9 "how and to what extent" (2024 Q7: few answered it) needs unit labour cost; 25 on productivity, close to 2025 Q11 (lowest 15 mean)'),
    ('pc_data', 'Fewer farms, more cows', 1800, '01 an index of a share: two divisions and an index (2023 P1 Q1: over half scored 0)'),
    ('pc_data', 'A bakery', 1650, '01 one division; 02 reading marginal products'),
    ('pc_data', 'Four firms and a million cattle', 1800, '01 "lower than" with a tempting base (2022 P1 Q5: almost 40% used the wrong base); 02 MES (2025 P1 Q7)'),
    ('pc_data', 'The rise and fall of a pub chain', 1660, '01 one multiplication; 02 the signalling role of profit'),
    ('pc_data', 'Recorded music', 1740, '01 a share of a total (2025 report: read what the variable is); 02 creative destruction'),
    ('pc_data', 'The division of labour in a workshop', 1720, '01 two divisions then a % change; 02 both sides'),
    ('pc_nine', 'bus company merger', 1740, 'LRAC movement with economies and diseconomies'),
    ('pc_nine', 'Seasonal fruit pickers', 1790, 'links marginal product to marginal cost: a two-curve chain'),
    ('pc_nine', 'Robots in warehouses', 1780, 'costs must be specific (2025 P1 Q11: "costs" left vague cost a level)'),
    ('pc_nine', 'technology cluster', 1790, 'a shift of LRAC, not a movement along it'),
    ('pc_nine', 'Theme park prices', 1820, 'AR, MR and TR curves connected, with the context numbers'),
    ('pc_nine', 'Aircraft makers', 1880, '2025 P1 Q7 twin: harder than Q3, fewer Level 3s, some did not understand MES'),
    ('pc_essay', 'Large supermarket chains', 1800, '15 twins 2024 P1 Q13 (highest mean, most Level 3s); 25 a standard "always" judgement'),
    ('pc_essay', 'profits of some large food producers', 1870, 'no report (2018); 25 separates market power from efficiency, close to 2025 P1 Q12 (lowest 25 mean)'),
    ('pc_essay', 'pin factory', 1780, 'never set; accessible content, 25 a standard "always" judgement'),
    ('pc_essay', 'filed for bankruptcy protection', 1930, '15 close to 2025 P1 Q11 (lowest 15 mean, far fewer Level 3s); 25 a whole-economy judgement'),
]

# the eight cost-table questions, rated by what is asked (MC and AFC are one step; ATC and AVC need the right total; lowest ATC needs all six)
COST = [('chairs per day).\n\nOutput', 'marginal cost', 1600, 'MC: one subtraction'),
        ('chairs per day).\n\nOutput', 'average total cost when 5', 1640, 'ATC: total ÷ output'),
        ('hundred litres', 'average variable cost', 1660, 'AVC: fixed cost must be taken off first'),
        ('hundred litres', 'lowest', 1690, 'lowest ATC: six divisions'),
        ('thousand leaflets', 'marginal cost', 1600, 'MC: one subtraction'),
        ('thousand leaflets', 'average fixed cost', 1620, 'AFC: fixed cost read from output 0'),
        ('repairs per day', 'average total cost when 4', 1640, 'ATC: total ÷ output'),
        ('repairs per day', 'lowest', 1690, 'lowest ATC: six divisions')]
RANKS = [r for r in RANKS if r[0] != 'pc_cost'] + [('pc_cost', (a, b), r, w) for a, b, r, w in COST]

def _match(it, needle):
    text = it['q'] + (''.join(it['options']) if it['tpl'] == 'pc_trfig' else '')   # the two TR figures share a stem
    return all(n in text for n in needle) if isinstance(needle, tuple) else needle in text

def apply(items, rated):
    """set every question's sub-topic and rating; every question must match exactly one entry and every entry one question.
    rated: topics written with topic.py give each question's rating and evidence beside the question itself"""
    used = [0] * len(RANKS)
    by_topic = {}
    for it in items:
        own = rated.get((it['topic'], it['q']))
        if own:
            assert len(own) == 1, ('two questions share a stem', it['q'][:80])
            it['difficulty'] = own[0][0]
            by_topic.setdefault(it['topic'], {}).setdefault(it['subtopic'], []).append(own[0][0])
            continue
        it['subtopic'] = SUBTOPIC_BY_TPL.get(it['tpl'], SUBTOPIC[it['topic']][it['subtopic']])
        hits = [k for k, (tpl, needle, _, _) in enumerate(RANKS) if tpl == it['tpl'] and _match(it, needle)]
        assert len(hits) == 1, ('rank entry', it['tpl'], it['q'][:80], hits)
        k = hits[0]; used[k] += 1
        r = RANKS[k][2]
        assert 1550 <= r <= 2040 and not 1690 < r < 1700 and not 1890 < r < 1900, r
        it['difficulty'] = r
        by_topic.setdefault(it['topic'], {}).setdefault(it['subtopic'], []).append(r)
    for topic, subs in by_topic.items():
        for sub, rs in subs.items(): assert max(rs) >= 1900, ('no A* question in this sub-topic', topic, sub)
    present = {it['tpl'] for it in items}      # a branch may carry only some topics' modules
    assert all(u == 1 for k, u in enumerate(used) if RANKS[k][0] in present), [RANKS[k][:2] for k, u in enumerate(used) if u != 1 and RANKS[k][0] in present]
    assert all(RANKS[k][0] in present for k in range(len(RANKS)) if RANKS[k][0].split('_')[0] in {t.split('_')[0] for t in present}), 'an entry for a question that no longer exists'
