"""Production, costs and revenue: Paper 1 Section A 9-mark parts (with a short numbered extract) and Section B essay pairs.

9-mark shapes: AQA 2019 P1 Q07 ("With the help of a diagram, explain why ... may affect long-run average costs"),
2024 P1 Q03 and 2025 P1 Q03 (a diagram-led "explain why/how"). Essay shapes: Nov 2021 P1 Q13 and 2024 P1 Q13 (economies
and diseconomies of scale), 2018 P1 Q13-Q14 (profit), and, for the spec points no paper has set as an essay
(4.1.4.2 specialisation, the division of labour and money; 4.1.4.8 creative destruction), the 15-mark "Explain ..."
and 25-mark "Assess/Evaluate the view ..." shape of 2023 P1 Q11-Q12. Quote line numbers are computed from the extract.
Market structures (4.1.5) are not in the February mock, so no item here asks for a market-structure diagram."""
from t_el_long import lib, note, SRC, EXPL9, cite
import re
from fractions import Fraction as F

T = 'Production, costs and revenue'

def nine(B, sub, rating, src, title, lines, phrase, cmd, diagram, points, note_=''):
    ref = lib.lines_of(lines, phrase)
    q = title + '\n\nStudy Extract B and then answer the question which follows.\n\nExtract B\n\n' + lib.numbered(lines) + '\n\n' + SRC
    stem = "Extract B (%s) states that '%s'.\n\n%s" % (ref, phrase, cmd)
    at = lambda t: cite(t, lambda p: lib.lines_of(lines, p))  # [[phrase]] -> its computed line numbers
    B.exam(T, sub, q, parts=[('03', stem, lib.L9() + [note('Suggested diagram: ' + at(diagram))] + [note(at(p)) for p in points])],
           source=src, rating=rating, explanation=EXPL9 + note_, tpl='pc_nine', detail='Section A · 9-mark')

def essay(B, sub, rating, src, labels, stim, p15, p25, note_):
    B.exam(T, sub, stim, parts=[(labels[0], p15[0], lib.L15() + [note(x) for x in p15[1]]),
                                (labels[1], p25[0], lib.L25(data=False) + [note(x) for x in p25[1]])],
           source=src, rating=rating, explanation=lib.ESS_EXPL + note_, tpl='pc_essay', detail='Section B · essay pair')

def register(B):
    # ---------------- 9-markers ----------------
    L = ["Two regional bus companies have agreed to merge. Between them they run 900",
         "buses, and the new firm plans to buy fuel, tyres and new vehicles centrally,",
         "close one of the two head offices and run a single ticketing system.",
         "Critics say the merged firm will be too big to manage well. 'Drivers will be a",
         "long way from the people who make decisions,' said a union official. The firms",
         "reply that the merger will lower the cost of each journey and so protect routes."]
    nine(B, 'Economies of scale', 1700, 'AQA 2019 P1 Q07', 'A bus company merger', L,
         "the merger will lower the cost of each journey",
         'With the help of a diagram, explain how merging two bus companies may affect their long-run average costs.',
         'a U-shaped (or L-shaped) LRAC; each firm at Q1 on the falling part; the merged firm at Q2 with lower long-run average cost (AC1 to AC2). A point beyond the minimum, where diseconomies raise LRAC, is also credited',
         ['Long-run average cost falls as output rises when a firm gains internal economies of scale',
          'Purchasing (bulk-buying) economies: [[buy fuel, tyres and new vehicles centrally]]',
          'Managerial and administrative economies: [[close one of the two head offices]]; one ticketing system spreads fixed costs over more journeys ([[run a single ticketing system]])',
          'Financial economies: a bigger firm may borrow more cheaply to buy buses',
          'Diseconomies: communication and motivation problems in a large firm ([[Drivers will be a long way from the people who make decisions]]) could push LRAC up, so the merged firm may move past the minimum efficient scale',
          'Level 3 answers use the diagram to show the move along the LRAC curve and say which effect is likely to dominate'])

    L = ["Fruit farms in Kent hire extra pickers each summer. One grower with 40 hectares",
         "of strawberries explained that the first few pickers add a great deal to the",
         "harvest, but later ones add less. 'There are only so many rows, and only so many",
         "trays and trolleys,' she said. 'Past a point, pickers get in each other's way.'",
         "With the wage fixed by the hour, each extra punnet picked late in the season costs",
         "the farm more than the last."]
    nine(B, 'Diminishing marginal returns', 1680, 'AQA 2025 P1 Q03 (shape)', 'Seasonal fruit pickers', L,
         "each extra punnet picked late in the season costs the farm more than the last",
         'With the help of a diagram, explain why a farm\'s short-run marginal cost of picking fruit rises as it hires more pickers.',
         'short-run cost curves: MC falling then rising, cutting AVC and ATC at their minimum points; output on the horizontal axis. A diagram of marginal product rising then falling, linked to MC, is also credited',
         ['Short run: at least one factor is fixed (land, [[only so many trays and trolleys]]); labour is the variable factor',
          'Diminishing marginal returns: each extra picker adds less to output ([[later ones add less]]; [[pickers get in each other\'s way]])',
          'MC = wage ÷ marginal product: with the wage fixed ([[With the wage fixed by the hour]]), a falling marginal product means a rising marginal cost',
          'Early on, marginal product may rise (specialisation, teamwork), so MC first falls: the U shape',
          'MC cuts AVC and ATC at their lowest points; once MC is above them, average costs rise too',
          'Level 3 answers explain the link between marginal product and marginal cost and use the diagram, not just describe it'])

    L = ["Online retailers have spent heavily on automated warehouses, where robots bring",
         "shelves to staff instead of staff walking the aisles. One firm says each worker",
         "now packs three times as many orders an hour, and that its cost per parcel has",
         "fallen by a quarter. The robots were first designed in a university laboratory",
         "more than a decade before any retailer used them."]
    nine(B, 'Technological change', 1740, 'AQA 2018 P1 Q07 (shape)', 'Robots in warehouses', L,
         "its cost per parcel has fallen by a quarter",
         'With the help of a diagram, explain how technological change, such as the use of robots in warehouses, can lower a firm\'s costs of production.',
         'the whole average cost curve (short-run ATC or LRAC) shifts down from AC1 to AC2; at a given output Q1 average cost falls from C1 to C2. A second diagram showing the firm\'s supply curve shifting right is credited',
         ['Distinguish invention (the robots were designed in a laboratory, [[first designed in a university laboratory]]) from innovation (their commercial use by retailers)',
          'Process innovation raises labour productivity ([[each worker now packs three times as many orders an hour]]), so the labour cost of each order falls',
          'Lower average variable cost and marginal cost; the cost curves shift down, not a move along them',
          'Large fixed costs of the robots: average fixed cost falls only at high output, so the gain is largest for big firms (a link to economies of scale)',
          'Factor prices matter: robots are worth adopting when they are cheap relative to wages; a change in the choice of inputs (more capital, less labour)',
          'Level 3 answers distinguish a shift of the cost curve from a movement along it and use the diagram to show the fall in cost per parcel'])

    L = ["Cambridge has more than 5 000 technology firms within a few miles of each other.",
         "Firms there say they can find specialist engineers quickly, that suppliers of",
         "lab equipment have set up nearby, and that ideas spread fast between firms.",
         "A new start-up said: 'We could never have built this so cheaply anywhere else.'",
         "Others complain that office rents and house prices have risen so far that it is",
         "becoming hard to recruit junior staff."]
    nine(B, 'Economies of scale', 1780, 'AQA Nov 2021 P1 Q13 (shape)', 'A technology cluster', L,
         "We could never have built this so cheaply anywhere else",
         'With the help of a diagram, explain how the growth of an industry in one area can lower the costs of each firm in it.',
         'external economies of scale: the firm\'s whole LRAC curve shifts down (LRAC1 to LRAC2), so at every output average cost is lower. External diseconomies shifting LRAC up may also be shown',
         ['External economies arise from the growth of the industry, not of the firm: a firm of any size gains',
          'A pool of skilled labour ([[find specialist engineers quickly]]) cuts recruitment and training costs',
          'Specialist suppliers nearby ([[suppliers of lab equipment have set up nearby]]) lower input and transport costs',
          'Knowledge spillovers ([[ideas spread fast between firms]]) lower research costs',
          'External diseconomies: congestion and higher land and labour costs ([[office rents and house prices have risen]]) shift LRAC back up',
          'Level 3 answers show a shift of the whole curve (not a movement along it) and contrast it with internal economies'])

    p0, p1, p2, v1, v2 = 60, 45, 30, F(3, 2), F(9, 5)     # visitors relative to the start
    assert p1 * v1 > p0 and p2 * v2 < p1 * v1 and v2 > v1      # TR rose after the first cut, fell after the second
    L = ["A theme park cut the price of a day ticket from £60 to £45 and visitor numbers",
         "rose by a half. Encouraged, it cut the price again, to £30, but takings fell",
         "even though more people came. 'Each extra visitor brought in less than the",
         "money we lost on all the visitors who would have paid the higher price,' the",
         "finance director said."]
    nine(B, 'Revenue', 1760, 'AQA 2023 P3 MCQ 14 (9-mark shape)', 'Theme park prices', L,
         "Each extra visitor brought in less than the money we lost on all the visitors who would have paid the higher price",
         'With the help of a diagram, explain why cutting its price can raise a firm\'s total revenue at first but reduce it if the price is cut further.',
         'AR (demand) curve sloping down with MR below it, twice as steep, cutting the quantity axis at half the output where AR does; TR curve below rising to a maximum where MR = 0 and then falling',
         ['AR is the demand curve: average revenue = price',
          'To sell more the firm must cut the price on every unit, so MR is below AR ([[brought in less than the money we lost]])',
          'While MR is positive, a price cut raises TR (the first cut: [[visitor numbers rose by a half]], so TR rose from £60 × V to £45 × 1.5V = £67.50 × V)',
          'Where MR = 0, TR is at its maximum (PED = −1); beyond it MR is negative and TR falls ([[takings fell even though more people came]])',
          'The link to PED: demand is price elastic above the midpoint of a straight-line AR curve and price inelastic below it',
          'Level 3 answers connect the three curves and use the context figures'])

    L = ["Only two firms in the world make large passenger jets. Designing a new model can",
         "cost more than £10 billion, and a factory must make hundreds of aircraft a year",
         "before its cost per plane stops falling. Would-be rivals from other countries have",
         "struggled to win orders: 'At low volumes, our planes simply cost more to build,'",
         "admitted one."]
    nine(B, 'Economies of scale', 1820, 'AQA 2019 P1 Q07 (shape)', 'Aircraft makers', L,
         "At low volumes, our planes simply cost more to build",
         'With the help of a diagram, explain why the size of the minimum efficient scale of production can explain why there are only a few firms in an industry.',
         'an LRAC curve falling to a large minimum efficient scale (MES) and flat or L-shaped after it, with total market demand marked as only a small multiple of the MES; an entrant at Q1 faces cost C1 above the incumbents\' C2',
         ['Minimum efficient scale: the lowest output at which LRAC reaches its minimum',
          'Huge fixed costs ([[Designing a new model can cost more than £10 billion]]) spread over more output: technical and research economies',
          'MES is large ([[a factory must make hundreds of aircraft a year]]) relative to world demand, so only a few firms fit',
          'A small entrant has a cost disadvantage ([[At low volumes, our planes simply cost more to build]]): a barrier to entry',
          'Number of firms ≈ market demand at the minimum-cost price ÷ MES',
          'Level 3 answers use the diagram to show the entrant\'s cost gap and the link between MES and market size'])

    # ---------------- essay pairs ----------------
    essay(B, 'Economies of scale', 1860, 'AQA 2024 P1 Q13–Q14 (shape)', ('13', '14'),
          'Large supermarket chains say that their size lets them buy more cheaply and use their stores and lorries '
          'more fully. Yet some of the largest firms in the world have broken themselves up, arguing that they had become '
          'too big to manage.',
          ('Explain why a firm\'s long-run average cost may first fall and then rise as it increases its scale of production.',
           ['Definitions: long run (all factors variable); LRAC; economies of scale (LRAC falls as output rises)',
            'Internal economies: technical (indivisibilities, larger machines, the law of increased dimensions), purchasing, managerial, financial, marketing, risk-bearing',
            'Link to returns to scale: increasing returns to scale mean LRAC falls (with constant factor prices)',
            'Minimum efficient scale; constant returns: a flat section; the L-shaped LRAC if diseconomies do not appear',
            'Diseconomies: communication, coordination, control, motivation (X-inefficiency), so LRAC rises',
            'External economies and diseconomies shift the whole curve rather than move along it',
            'Level 3: a selection developed with a correctly drawn LRAC, linked to the question; no evaluation needed']),
          ('Assess the view that firms should always try to grow as large as possible in order to lower their average costs.',
           ['For: economies of scale lower unit costs, allow lower prices and higher profit, help firms compete internationally and fund research',
                  'Against: diseconomies of scale beyond the MES; costs may be flat over a wide range (L-shaped LRAC), so further growth brings no gain',
                  'Market size limits growth: if demand is small, a firm cannot sell the output needed',
                  'Other objectives and risks: growth by merger may destroy value; the divorce of ownership from control means managers may chase size for its own sake',
                  'Some industries suit small firms: personal services, niche or fast-changing products where flexibility matters more than cost',
                  'Growth may attract regulation, and large firms can lose touch with customers',
                  'Examples: Amazon and Aldi, whose size lowers costs; the merger of Daimler and Chrysler (1998), undone in 2007; General Electric, which split into three firms by 2024; Royal Bank of Scotland, which grew by takeovers and had to be rescued in 2008; independent cafes and hairdressers that stay small',
                  'An overall assessment of the view, testing "always": it depends on the industry, the MES relative to the market and how the firm grows']),
          'Twins the economies of scale essays of Nov 2021 P1 Q13 and 2024 P1 Q13, with a 25-mark judgement on growth in the shape of 2023 P1 Q12.')

    essay(B, 'Profit', 1880, 'AQA 2018 P1 Q13–Q14', ('13', '14'),
          'When food prices rose sharply in 2022 and 2023, the profits of some large food producers rose too. Some commentators said this showed they '
          'were exploiting shoppers; others said high profits simply showed the firms were well run.',
          ('Explain the difference between normal and supernormal profit, and the role of profit in a market economy.',
           ['Profit = total revenue − total cost; economists include opportunity cost in cost',
            'Normal profit: the minimum needed to keep the firm in the industry in the long run (the opportunity cost of the owners\' capital and enterprise); supernormal profit is anything above it',
            'Signalling: high profit shows where consumers want more output; losses show where resources should leave',
            'Incentive: profit rewards risk-taking and enterprise and encourages firms to cut costs and innovate',
            'Rationing and allocation: resources move into profitable markets and out of loss-making ones',
            'Source of finance: retained profit funds investment; it is also a tax base for government',
            'Level 3: a selection developed and linked to the market economy; no evaluation needed']),
          ('Assess the view that a firm making large profits must be efficiently managed.',
           ['For: high profit may reflect low costs (productive efficiency), good products and dynamic efficiency from investment',
                  'Against: profit may come from market power and barriers to entry rather than efficiency; X-inefficiency can survive where competition is weak',
                  "Profit can be high for reasons outside the managers' control: rising demand, a shortage, a weak pound, a one-off gain",
                  'Accounting choices and tax planning can change reported profit',
                  'Short-term profit may come at the cost of long-term investment (short-termism) or of quality',
                  'Conversely, a well-run firm can make low profits in a recession or a very competitive market',
                  'Examples: Toyota, known for low costs and few faults; Shell and BP in 2022, whose profits rose with the price of oil; Thames Water, a monopoly that paid dividends while its debts and leaks grew; Carillion, which reported profits until shortly before it collapsed in 2018',
                  'An overall assessment of the view, testing "must": weigh efficiency against market power and luck']),
          'Twins the 2018 P1 essay pair (the role of profit, then a judgement on what profit shows about management), turned the other way round.')

    essay(B, 'Specialisation and the division of labour', 1830, 'AQA 2023 P1 Q11–Q12 (shape)', ('11', '12'),
          'In 1776 Adam Smith described a pin factory where ten workers, each doing one or two steps, made far more pins '
          'than they could have made working alone. Today, car assembly lines and online warehouses rely on the same idea, '
          'though some firms now move workers between tasks to keep them motivated.',
          ('Explain how specialisation and the division of labour can raise productivity, and why specialisation makes money necessary in an economy.',
           ['Definitions: specialisation (people, firms, regions or countries concentrating on a narrow range of tasks or products); the division of labour (splitting production into separate tasks)',
            'Productivity gains: practice and skill, no time lost switching tasks, use of specialist capital, matching workers to tasks they are best at',
            'Labour productivity = output per worker; lower average cost per unit',
            'Specialists produce a surplus of one thing and must exchange it for everything else',
            'Barter needs a double coincidence of wants; money as a medium of exchange removes it, and also acts as a unit of account and a store of value',
            'So specialisation and money depend on each other: without money, the gains from specialisation would be limited',
            'Level 3: both parts of the question developed and linked; no evaluation needed']),
          ('Evaluate the view that the benefits of the division of labour always outweigh its costs.',
           ['Benefits: higher productivity, lower costs and prices, higher wages where productivity gains are shared, more output for the economy',
                  'Costs to workers: repetition, boredom, low motivation and absence, narrow skills and vulnerability to structural unemployment when technology changes',
                  'Costs to firms: interdependence (one stage stopping halts the line), quality problems if workers lose sight of the whole product',
                  'Limits: the extent of the market (Smith): small markets cannot support much specialisation',
                  'Responses: job rotation, team working, automation of the most repetitive tasks',
                  'Depends on: the type of product and task, the scale of production, how gains are shared, the time period',
                  "Examples: Ford's Model T line (1913), which cut the time to build a car from about 12 hours to 1½ but made so many workers leave that Ford doubled their pay in 1914; Volvo's Kalmar factory (1974), which used teams instead of a line; Amazon warehouses; the shortage of computer chips in 2021, when one missing part stopped car factories",
                  'An overall assessment of whether the benefits "always" outweigh the costs']),
          'Spec 4.1.4.2 has never been set as an essay; this pair uses the 15 + 25 shape of 2023 P1 Q11–Q12.')

    essay(B, 'Technological change', 1900, 'AQA Nov 2021 P1 Q10 (shape)', ('09', '10'),
          'The digital camera was invented in 1975 by an engineer at Kodak, a firm that sold photographic film. Kodak kept '
          'its focus on film, and filed for bankruptcy protection in 2012 as digital cameras and then smartphones took over. Meanwhile app developers, cloud storage firms and online '
          'printing services grew into large industries.',
          ('Explain the difference between invention and innovation, and how technological change can affect the costs of firms and the structure of markets.',
           ['Invention: a new idea, product or process; innovation: turning it into something sold or used commercially',
            'Process innovation: new methods raise productivity and lower average costs, shifting cost curves down',
            'Product innovation: new goods create new markets and change demand for existing ones',
            'Market structure: technology can lower barriers to entry (online selling, cloud services) or raise them (huge fixed costs, network effects, patents)',
            'Creative destruction: new firms and products replace old ones',
            'Level 3: both parts developed and linked with examples; no evaluation needed']),
          ('Assess the view that creative destruction does more good than harm to an economy.',
           ['Good: higher productivity and living standards, new products and choice, lower prices, dynamic efficiency, resources moved to more valued uses',
                  'Harm: job losses and structural unemployment in declining industries and regions; lost skills; firm closures; inequality between winners and losers',
                  'New dominant firms can gain market power (network effects), so the competition that drove the change may fade',
                  'Time: harms are concentrated and short-run, gains spread out and long-run',
                  'Policy can reduce the harm: retraining, regional policy, a welfare safety net, competition policy',
                  'Government failure: support for declining firms may slow the change and waste money; help for workers often comes too late',
                  'Examples: Kodak and the smartphone; Blockbuster and Netflix; Woolworths (closed 2009) and online shops; coal towns in South Wales and County Durham, where new jobs were slow to come',
                  'An overall assessment of whether the good outweighs the harm, weighing who gains and who loses and over what period']),
          'Spec 4.1.4.8 (creative destruction) has never been set as an essay pair; the shape follows Nov 2021 P1 Q09–Q10.')
