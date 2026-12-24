"""Market structures (spec 4.1.5.1, 4.1.5.2, 4.1.5.4, 4.1.5.5 and 4.1.5.8 to 4.1.5.10). Perfect competition, monopoly, price
discrimination and surplus are in t_pm.py.

Real shapes: Nov 2021 P3 MCQ 21, 2022 P3 MCQ 24, 2023 P3 MCQ 9 and 15, 2025 P3 MCQ 15, supermarket context 2022 P1 Q05 to Q08, and the
Paper 1 essays on monopolistic competition (2023 Q09), contestability (2023 Q13), oligopoly (2025 Q10) and objectives (2025
Q12). The February mock bank already has the ticket pricing context."""
from topic import *
from firm import Firm, draw

OB, MO, OL, CT, EF = ("Firms' objectives", 'Monopolistic competition', 'Oligopoly', 'Contestability and competition', 'Efficiency')
p1 = lambda v: fmt(v, 1) + '%'

def kink(mcs, guides, alt):
    """AR kinked at (46, 56): slope -0.3 above and -1.2 below; MR gap from 42.2 to 0.8"""
    up, dn = (lambda q: 69.8 - 0.3 * q), (lambda q: 111.2 - 1.2 * q)
    ls = [([(0, up(0)), (46, 56), (84, dn(84))], 'AR'), ([(0, 69.8), (46, 69.8 - 0.6 * 46)], '', 0, 0), ([(46, 42.2), (46, 0.8)], 'MR', 5, -4, True)]
    for h, lab in mcs: ls.append(([(12, h - 10), (46, h), (80, h + 16)], lab))
    return sketch(ls, 'Output', 'Price, costs, revenue', alt, guides=guides)

def full():
    """a firm with four different special outputs: W lowest AC, X profit maximum, Y price = MC, Z revenue maximum"""
    f = Firm(24, 0.0062, 36, 90, 0.608); x = f.best(); lo, hi = 36, 90
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f.mc(mid) < f.ar(mid) else (lo, mid)
    z = f.a / (2 * f.b)
    alt = 'Cost and revenue diagram of a firm: AC is lowest at output W, MC cuts MR at X, MC cuts AR at Y, MR is zero at Z'
    return (f, alt), [(36, 24, 'W', None), (x, f.mr(x), 'X', None), (lo, f.ar(lo), 'Y', None), (z, f.ar(z), 'Z', None)]

def register(B):
    T = Topic(B, 'Market structures', 'ms')

    # =============================== OBJECTIVES ===============================
    T.mc(OB, (1570, 'profit-maximising rule'), 'AQA 2025 P1 Q12 (MCQ shape)', 'A firm wants to make as much profit as possible. It should produce the output at which', 'marginal cost equals marginal revenue', ['average cost is lowest', 'average revenue is highest', 'marginal revenue is zero', 'total revenue is highest'],
         'As long as an extra unit adds more to revenue than to cost, producing it raises profit. Profit is greatest where the two are equal and marginal cost is rising. Total revenue is highest where marginal revenue is zero, which is a larger output.')
    T.mc(OB, (1640, '2023 P3 Q15 and 2025 P3 Q15 twin'), 'AQA 2025 P3 MCQ 15', 'In many large companies the shareholders own the firm but managers run it. Why may this lead to profit that is lower than it could be?', 'Managers may follow aims of their own, such as a larger firm', ['Managers always know less than shareholders about the firm', 'Managers are not allowed to own shares', 'Shareholders decide the price of every product', 'Shareholders do not want dividends'],
         'This is the divorce of ownership from control. Managers may care about status, growth or an easy life, and shareholders cannot see everything that they do. The managers have more information about the firm, not less.')
    T.mc(OB, (1600, 'satisficing'), 'AQA 2023 P3 MCQ 15 (shape)', 'The managers of a firm aim for a profit that is large enough to keep shareholders quiet, and then use the rest of their effort on other things. This is called', 'satisficing', ['price leadership', 'productive efficiency', 'profit maximisation', 'vertical integration'],
         'Satisficing means reaching a level that is good enough and not the best possible. It may happen when owners cannot easily judge what the firm could have earned, or when managers have to satisfy several groups at once.')
    T.mc(OB, (1630, 'solution to the principal-agent problem'), 'AQA 2025 P1 Q12 (MCQ shape)', 'Which change would do most to make managers act in the interests of shareholders?', 'Paying part of their salary in shares that they must keep', ['Allowing them to choose the members of the board', 'Giving shareholders less information', 'Paying the same salary whatever the profit', 'Spreading the shares among more small owners'],
         'If managers own shares, higher profit makes them richer too, so their interests are closer to those of the owners. With thousands of small shareholders nobody has much reason to watch the managers, which makes the problem worse.')
    t = tab(['Output', '1', '2', '3', '4', '5'], ['Revenue (£)', '50', '90', '120', '140', '150'], ['Total cost (£)', '40', '65', '85', '108', '135'])
    T.num(OB, (1640, 'profit-maximising output from totals'), 'AQA 2025 P3 MCQ 08 (shape)', 'The table shows a firm\'s total revenue and total cost.\n\n' + t + '\n\nWhich output should it produce to maximise profit?', 3, [1, 2, 4, 5], lambda v: num(v),
          'Profits are £10, £25, £35, £32 and £15, so the best output is 3. The fourth unit adds £20 to revenue but £23 to cost. Revenue is highest at 5, but the extra units cost more than they bring in.')
    four = full()
    f = draw(*four[0], mr_at=(54, 14), guides=four[1])
    T.mc(OB, (1720, 'revenue-maximising output among four close ones: 2023 P3 Q14 idea in a full diagram'), 'AQA 2023 P3 MCQ 14 (shape)', 'Figure 1 shows a firm\'s costs and revenue.\n\nAt which output is the firm\'s total revenue greatest?', 'Z', ['W', 'X', 'Y'],
         'Total revenue stops growing where marginal revenue is zero: output Z, where MR meets the horizontal axis. Average cost is lowest at W. Profit is greatest at X, where MC = MR, and price equals marginal cost at Y.', f)
    T.mc(OB, (1610, 'survival and other objectives'), 'AQA 2019 P1 Q12 (MCQ shape)', 'A new firm sells its product for less than average cost for its first two years. Which objective best explains this?', 'Gaining market share', ['Maximising short-run profit', 'Minimising output', 'Paying high dividends', 'Satisficing'],
         'Low prices attract customers who may stay later, and large sales may lead to economies of scale. The firm gives up profit now in the hope of more in the future. So the objective may still be long-run profit, with market share as the way to reach it.')
    T.mc(OB, (1580, 'spectrum of market structures'), 'Spec 4.1.5.1 (MCQ shape)', 'Which list puts the market structures in order, from the most competitive to the least?', 'Perfect competition, monopolistic competition, oligopoly, monopoly', ['Monopolistic competition, perfect competition, monopoly, oligopoly', 'Oligopoly, monopolistic competition, perfect competition, monopoly', 'Perfect competition, monopoly, monopolistic competition, oligopoly', 'Perfect competition, oligopoly, monopolistic competition, monopoly'],
         'The number of firms falls and barriers to entry rise along the list. In the first many firms sell an identical product. In the second many sell products that differ a little. In the third a few large firms dominate, and in the last there is one.')
    t = tab(['Output', '100', '200', '300', '400', '500'], ['Price (£)', '20', '18', '16', '14', '12'], ['Total cost (£)', '1 500', '2 500', '3 300', '4 200', '5 300'])
    T.num(OB, (1910, 'constrained objective: two maximum rules in one table, the output is neither the profit nor the revenue maximum'), 'AQA 2019 P1 Q12 (MCQ shape)', 'The table shows the price and total cost of a firm at different outputs.\n\n' + t + '\n\nThe managers want the highest possible revenue, but the shareholders will replace them if profit is less than £1 000. Which output will the managers choose?', 400, [200, 300, 500], lambda v: num(v),
          'Revenue: £2 000, £3 600, £4 800, £5 600 and £6 000. Profit: £500, £1 100, £1 500, £1 400 and £700. The highest revenue is at 500, but profit there is too low. The best that the managers can do is 400. Profit is greatest at 300. Freedom from the shareholders costs them £100 and brings customers a lower price.')

    # =============================== MONOPOLISTIC COMPETITION ===============================
    T.mc(MO, (1570, 'characteristics'), 'AQA 2023 P1 Q09 (MCQ shape)', 'Which market is closest to monopolistic competition?', 'Hairdressers in a large city', ['Mains water in one region', 'The makers of large passenger aircraft', 'The world market for copper', 'Two supermarkets in a small town'],
         'There are many hairdressers, each a little different in style and place, and it is easy to open or close one. Copper is the same whoever sells it, so that is closer to perfect competition. A few aircraft makers are an oligopoly, and mains water is a natural monopoly.')
    fs = Firm(36, 0.015, 60, 86, 0.6); q = fs.best(); P = fs.ar(q); C = fs.ac(q)
    f = draw(fs, 'Cost and revenue diagram: MC cuts MR at output Q; price P on AR is above average cost C', guides=[(q, P, 'Q', 'P'), (q, C, 'Q', 'C')])
    T.mc(MO, (1690, '2022 P3 Q24 twin: over 65% right'), 'AQA 2022 P3 MCQ 24', 'Figure 1 shows a firm in monopolistic competition in the short run.\n\nWhat is likely to happen in the long run?', 'New firms enter and AR shifts to the left', ['Existing firms leave and AR shifts to the right', 'New firms enter and AC shifts to the right', 'New firms enter and AR shifts to the right', 'Nothing, because barriers to entry are high'],
         'Price P is above average cost C, so the firm makes supernormal profit. Entry is easy, and new firms take some of its customers. Its AR curve moves left and becomes more elastic until only normal profit is left.', f)
    T.mc(MO, (1630, 'why long-run profit is normal'), 'AQA 2023 P1 Q09 (MCQ shape)', 'Why do firms in monopolistic competition earn only normal profit in the long run?', 'There are low barriers to entry', ['The government limits their prices', 'Their demand curves are perfectly elastic', 'Their products are identical', 'They produce at the lowest average cost'],
         'Supernormal profit attracts new firms until it has gone. The demand curve still slopes down, since each product is a little different, so firms do not end up at the lowest point of the average cost curve.')
    fl = Firm(36, 0.015, 60).tangent(40)
    f = draw(fl, 'Cost and revenue diagram in long-run equilibrium: AR touches AC at output Q1, to the left of the lowest point of AC at Q2', mr_at=(54, 10), guides=[(40, fl.ar(40), 'Q₁', 'P'), (60, 36, 'Q₂', None)])
    T.mc(MO, (1760, '2023 P1 Q09 in one item: both kinds of efficiency on the tangency diagram'), 'AQA 2023 P1 Q09 (MCQ shape)', 'Figure 1 shows a firm in monopolistic competition that produces Q₁ in the long run.\n\nWhich statement about the firm is correct?', 'It is neither productively nor allocatively efficient', ['It is allocatively but not productively efficient', 'It is both productively and allocatively efficient', 'It is productively but not allocatively efficient', 'It makes supernormal profit because P is above MC'],
         'Average cost is lowest at Q₂, so at Q₁ the firm is not productively efficient. Price is above marginal cost at Q₁, so it is not allocatively efficient either. Its profit is normal, because P equals average cost. In 2023 inaccurate diagrams were the main reason for weak answers.', f)
    T.mc(MO, (1580, 'non-price competition'), 'Spec 4.1.5.4 (MCQ shape)', 'Which one of the following is an example of non-price competition?', 'A cafe stays open later than its rivals', ['A cafe cuts the price of coffee', 'A cafe gives a free drink with every tenth coffee', 'A cafe offers students 10% off', 'A cafe raises its prices less than its rivals do'],
         'Opening hours, quality, design and advertising attract customers without a lower price. A discount and a free tenth cup are both ways to charge less for each cup.')
    T.mc(MO, (1660, 'entry changes elasticity as well as position'), 'AQA 2023 P1 Q09 (MCQ shape)', 'More pizza restaurants open in a town. How is the demand curve of an existing pizza restaurant likely to change?', 'It shifts to the left and becomes more elastic', ['It shifts to the left and becomes less elastic', 'It shifts to the right and becomes less elastic', 'It shifts to the right and becomes more elastic', 'It does not shift, but becomes vertical'],
         'Customers are shared among more restaurants, so each sells less at any price. There are also more close substitutes, so a rise in price loses more customers. Strong brands and loyal customers make the change smaller.')
    T.mc(MO, (1600, 'difference from perfect competition'), 'Spec 4.1.5.4 (MCQ shape)', 'What is the main difference between monopolistic competition and perfect competition?', 'Products are differentiated in monopolistic competition', ['Entry is blocked in monopolistic competition', 'Firms are larger in perfect competition', 'Firms maximise profit only in perfect competition', 'There is only one firm in monopolistic competition'],
         'In both there are many firms and easy entry. But a firm with a product that is slightly different can raise its price without losing every customer, so it has some price-making power. In perfect competition a firm is a price taker.')
    T.mc(MO, (1670, 'benefit to set against inefficiency'), 'AQA 2023 P1 Q09 (MCQ shape)', 'Firms in monopolistic competition do not produce at the lowest average cost. What do consumers get in return?', 'A greater variety of products', ['Lower prices than in perfect competition', 'Prices equal to marginal cost', 'Products that never change', 'Supernormal profit in the long run'],
         'If all cafes were the same and fewer in number, each could be busier and cheaper to run. But people like to choose among different places and tastes. The extra cost can be seen as the price of variety, so the outcome need not be bad for welfare.')
    T.num(MO, (1920, 'long-run number of firms from the normal profit condition: fixed cost, contribution and market share together, in no paper'), 'AQA 2023 P1 Q09 (MCQ shape)', 'People in a town spend £1.8 million a year in cafes, and the cafes share this equally. Each has fixed costs of £90 000 a year, including normal profit, and its variable costs are 40% of its revenue. There are 8 cafes, and entry is free.\n\nHow many more cafes will open before profit is normal?', 4, [12, 2, 20, 7], lambda v: num(v),
          'After variable costs a cafe keeps 60% of its revenue. To cover £90 000 it needs revenue of 90 000 ÷ 0.6 = £150 000. The town can support 1 800 000 ÷ 150 000 = 12 cafes, so 4 more will open. Dividing by £90 000 gives 20, because it leaves out variable costs.')

    # =============================== OLIGOPOLY ===============================
    T.mc(OL, (1570, 'interdependence'), 'AQA 2022 P1 Q07 (MCQ shape)', 'What does it mean to say that firms in an oligopoly are interdependent?', 'Each must think about how its rivals will react', ['Each buys its materials from the others', 'Each has the same costs as the others', 'They are owned by the same people', 'They have all agreed on one price'],
         'With only a few large firms, a price cut by one takes many customers from the others, so they are likely to respond. A small firm in perfect competition can ignore its rivals, and a pure monopoly has none.')
    T.num(OL, (1650, 'concentration ratio: spec says calculate, and no paper has asked for it'), 'Spec 4.1.5.5 (MCQ shape)', 'The table shows the yearly sales of the firms in a market.\n\n' + tab(['Firm', 'P', 'Q', 'R', 'S', 'Others'], ['Sales (£m)', '240', '180', '90', '60', '180']) + '\n\nWhat is the three-firm concentration ratio?', 68, [80, 76, 51, 85, 24], lambda v: num(v) + '%',
          'Total sales are 240 + 180 + 90 + 60 + 180 = £750 million. The three largest firms sell 240 + 180 + 90 = £510 million: 510 ÷ 750 × 100 = 68%. "Others" are many small firms, so they are part of the total but are not counted as one of the three.')
    T.mc(OL, (1650, 'collusion against cooperation'), 'Spec 4.1.5.5 (MCQ shape)', 'Which one of the following is cooperation between firms that is likely to benefit consumers?', 'Phone makers agree to use the same type of charger', ['Airlines agree to keep fares above a certain level', 'Builders agree in advance who will win a contract', 'Dairies agree to supply different regions', 'Oil producers agree to reduce output'],
         'A common charger saves money and waste, and the firms still compete on price and quality. The other agreements all reduce competition in order to raise prices. They are collusion and are usually against the law.')
    f = kink([(20, 'MC₁'), (34, 'MC₂')], [(46, 56, 'Q', 'P')], 'Kinked demand curve: AR has a kink at output Q and price P; MR has a vertical gap at Q; MC1 and the higher MC2 both pass through the gap')
    T.mc(OL, (1730, 'use of the kink and not only its shape: the 2022 P1 Q07 fault'), 'AQA 2022 P1 Q07 (MCQ shape)', 'Figure 1 shows a firm in an oligopoly. Its marginal cost rises from MC₁ to MC₂.\n\nWhat happens to its price and output, according to this model?', 'Neither changes', ['The price falls and output rises', 'The price rises and output does not change', 'The price rises and output falls'],
         'Both marginal cost curves pass through the gap in MR, so MC = MR at the same output Q and the price stays at P. This is one explanation for prices that do not move often. It does not say how the price came to be P in the first place.', f)
    T.mc(OL, (1670, 'assumptions behind the kink'), 'AQA 2022 P1 Q07 (MCQ shape)', 'What does the kinked demand curve assume about a firm\'s rivals?', 'They match a price cut but ignore a price rise', ['They ignore both price cuts and price rises', 'They ignore a price cut but match a price rise', 'They leave the market if the price is cut', 'They match both price cuts and price rises'],
         'If the firm raises its price alone, it loses many customers: demand is elastic above the kink. If it cuts its price, all follow, and it gains few: demand is inelastic below the kink. So it does not pay to move in either direction.')
    T.mc(OL, (1600, 'price leadership'), 'Spec 4.1.5.5 (MCQ shape)', 'Whenever the largest bank changes its mortgage rate, the others make the same change within days, without any agreement. This is an example of', 'price leadership', ['a cartel', 'a price war', 'limit pricing', 'price discrimination'],
         'The smaller firms follow the leader because they expect it to know the market, or because they fear a price war. No agreement is made, so it is hard to prove that competition law has been broken. A cartel is a formal agreement.')
    T.mc(OL, (1660, 'instability of cartels'), 'Spec 4.1.5.5 (MCQ shape)', 'Why do cartels often break down?', 'Each member can gain by secretly selling more than agreed', ['Consumers refuse to buy from a cartel', 'Members always make losses', 'The agreed price is below marginal cost', 'The cartel raises the output of the industry'],
         'The agreed price is well above marginal cost, so each extra unit sold brings a good profit. If one firm cheats it gains. If all cheat, output rises and the price falls. Cartels last longer if there are few members, prices can be seen by all and cheats are punished.')
    T.mc(OL, (1760, 'pay-off table: interdependence with a dominant choice, untested shape'), 'Spec 4.1.5.5 (MCQ shape)', 'Two firms, X and Y, each choose a high or a low price at the same time. The table shows the profits (X, Y) in £ million.\n\n' + tab(['Choice', 'Y high', 'Y low'], ['X high', '9, 9', '2, 12'], ['X low', '12, 2', '5, 5']) + '\n\nThey cannot make an agreement. What is the most likely result?', 'Both choose a low price and earn £5 million', ['Both choose a high price and earn £9 million', 'X chooses high and Y chooses low', 'X chooses low and Y chooses high'],
         'Whatever Y does, X earns more with a low price: 12 rather than 9, or 5 rather than 2. The same is true for Y. So both choose low, although both would be better off with high prices. This shows why firms are tempted to collude, and why an agreement is hard to keep.')
    T.num(OL, (1910, 'gain from cheating against punishment over time: the pay-off matrix carried into later years, beyond anything AQA has set'), 'Spec 4.1.5.5 (MCQ shape)', 'Each member of a cartel makes £10 million a year. A firm that cheats makes £18 million in the first year. The others then start a price war, and it makes £4 million in every later year.\n\nWhat is the smallest number of years over which keeping to the agreement is more profitable than cheating?', 3, [2, 4, 5, 1], lambda v: '%s years' % num(v) if v != 1 else '1 year',
          'After two years the honest firm has £20 million and the cheat £22 million. After three years they have £30 million and £26 million. So a firm that looks three years ahead keeps its word. Firms that fear for their survival look less far ahead, and cartels often fail in a recession.')

    # =============================== CONTESTABILITY ===============================
    T.mc(CT, (1590, 'definition of a contestable market'), 'AQA 2023 P1 Q13 (MCQ shape)', 'A perfectly contestable market is one in which', 'firms can enter and leave without loss', ['all firms sell at the same price', 'no firm makes any profit', 'one firm has over 25% of sales', 'there are many small firms'],
         'What matters is freedom to enter and leave, and not how many firms there are at the moment. A market with one firm can be contestable if others could come in tomorrow at no disadvantage.')
    T.mc(CT, (1620, 'sunk cost'), 'Spec 4.1.5.9 (MCQ shape)', 'Which one of the following is a sunk cost for a new airline?', 'A television campaign to make its name known', ['Aircraft leased by the month', 'Aircraft that can be sold to other airlines', 'An office with a rent deposit that is paid back', 'Fuel that is bought but not yet used'],
         'A sunk cost cannot be recovered if the firm leaves. Money spent on advertising has gone. The aircraft, the deposit and the fuel can be returned or sold. High sunk costs make entry risky, so the market is less contestable.')
    T.mc(CT, (1650, 'hit and run'), 'Spec 4.1.5.9 (MCQ shape)', 'What is hit-and-run competition?', 'A firm enters to take supernormal profit and leaves when it has gone', ['A firm cuts its price below cost to drive out rivals', 'A firm leaves the market because of a supply shock', 'A large firm buys a small rival and then closes it', 'Two firms agree to enter different markets'],
         'It is possible only if there are no large sunk costs. The threat alone may keep prices down, because the firms in the market know that high profits would bring others in at once.')
    T.mc(CT, (1690, 'limit pricing'), 'AQA 2023 P1 Q13 (MCQ shape)', 'A monopolist sets a price below the one that would maximise its profit now, because it fears that new firms will enter. This is called', 'limit pricing', ['a price war', 'price discrimination', 'price leadership', 'revenue maximisation'],
         'A high price would bring high profit for a short time and then rivals. By charging less it makes entry unattractive and keeps its customers. So consumers may gain from competition that never actually arrives.')
    T.mc(CT, (1620, '2023 P3 Q9 twin'), 'AQA 2023 P3 MCQ 09', 'A firm that had led the camera market for a century closed within ten years after telephones with good cameras appeared. This is an example of', 'creative destruction', ['a sunk cost', 'diseconomies of scale', 'price leadership', 'static efficiency'],
         'New products and methods destroy old ones and the firms that depend on them. High profits attract innovators, so even a dominant position may not last. This kind of competition is about new products and not only about price.')
    T.mc(CT, (1710, 'performance depends on the threat of entry and not on concentration'), 'AQA 2023 P1 Q13 (MCQ shape)', 'Only one firm runs a coach service between two cities, but any coach company could start one next week using coaches that it already has. How is the firm likely to behave?', 'It charges a price close to average cost', ['It charges the price that a monopolist would charge', 'It cuts its price below average variable cost', 'It reduces the number of services to raise the price', 'It spends heavily on barriers that rivals cannot see'],
         'The market is highly concentrated but also contestable, since coaches can be moved to another route at little cost. If the firm charged a monopoly price, another would enter at once. A high concentration ratio does not always mean a lack of competition.')
    T.mc(CT, (1640, 'policy that raises contestability'), 'AQA 2023 P1 Q13 (MCQ shape)', 'Which change would make the market for home broadband more contestable?', 'New firms may use the existing cables for a fair fee', ['All firms must sign customers up for five years', 'Each firm has to lay cables of its own', 'New firms must pay for a costly licence', 'The largest firm may buy its rivals'],
         'Laying cables is a huge sunk cost. If a new firm can rent space on them, it can enter with little to lose. Long contracts and expensive licences keep new firms out.')
    T.mc(CT, (1600, 'non-price benefits of competition'), 'Spec 4.1.5.8 (MCQ shape)', 'Which one of the following is a long-run benefit of competition and not a short-run one?', 'New products are developed', ['Firms cut prices to match a rival', 'Shops put on special offers', 'Shops stay open an hour longer', 'Staff are more polite to customers'],
         'Research and new equipment take years to give results. In the long run competition works through better products and lower costs, and not only through lower prices. Rivalry in price and service can begin the next day.')
    T.num(CT, (1700, 'hit-and-run profit with a sunk cost worked out as purchase less resale'), 'Spec 4.1.5.9 (MCQ shape)', 'A firm could enter a market for one year. It would earn revenue of £2.4 million and pay running costs of £1.7 million. It would have to buy equipment for £1.5 million, which it could sell for £1.1 million at the end.\n\nWhat profit would it make?', 300000, [700000, -800000, -400000, 1800000], lambda v: ('A loss of ' if v < 0 else '') + money(abs(v), 0),
          'Revenue less running costs is £0.7 million. The sunk cost is only what cannot be recovered: 1.5 − 1.1 = £0.4 million. Profit is £0.3 million, so entry pays. If the equipment could not be sold, the firm would lose £0.8 million and stay out.')
    T.num(CT, (1920, 'limit price from the entrant\'s cost and its expectation of the price after entry: two steps and a subtle direction'), 'AQA 2023 P1 Q13 (MCQ shape)', 'A new firm could sell 20 000 units a year. Its fixed costs would be £180 000 a year and its average variable cost £11. It expects that the market price will fall by £3 as soon as it enters.\n\nWhat is the highest price that the existing firm can charge now without making entry worth while?', 23, [20, 17, 14, 11], lambda v: money(v, 0),
          'The new firm\'s average cost is 180 000 ÷ 20 000 + 11 = £20. It will enter only if the price after entry is above £20, so the present price must be above 20 + 3 = £23. The existing firm can charge up to £23. The more the price is expected to fall, the higher the price that is safe.')

    # =============================== EFFICIENCY ===============================
    T.mc(EF, (1570, 'productive efficiency'), 'AQA 2023 P1 Q09 (MCQ shape)', 'A firm is productively efficient when it produces', 'at the lowest point of its average total cost curve', ['an output at which price equals marginal cost', 'as much as its machines can make', 'the output that gives the highest profit', 'the output that gives the highest revenue'],
         'At this output it uses the fewest resources for each unit. That says nothing about whether people want so many units, which is allocative efficiency (price equals marginal cost).')
    T.mc(EF, (1590, 'allocative efficiency'), 'AQA 2023 P1 Q09 (MCQ shape)', 'In a market without externalities the price of a good is £12, and the marginal cost of making it is £7. What does this show?', 'Too little of the good is produced', ['The firm is allocatively efficient', 'The firm is making a loss', 'The firm is productively efficient', 'Too much of the good is produced'],
         'Someone values another unit at £12, and the resources to make it are worth only £7, so society would gain if more were made. Allocative efficiency is reached when price has fallen to marginal cost. Market power is the usual reason for such a gap.')
    T.mc(EF, (1600, 'dynamic efficiency'), 'Spec 4.1.5.10 (MCQ shape)', 'Which one of the following is most closely linked to dynamic efficiency?', 'Spending on research that lowers costs over ten years', ['Producing where price equals marginal cost', 'Producing at the lowest average cost with present machines', 'Selling all units before the end of the day', 'Setting the same price as every other firm'],
         'Static efficiency is about making the best use of today\'s resources and technology. Dynamic efficiency is about improving products and methods over time through research, investment and new skills.')
    f = draw(*four[0], mr_at=(54, 14), guides=four[1])
    T.mc(EF, (1740, 'allocatively efficient output in a full diagram: the reader must go to AR and not to MR'), 'AQA 2025 P3 MCQ 19 (shape)', 'Figure 1 shows a firm\'s costs and revenue.\n\nAt which output is the firm allocatively efficient?', 'Y', ['W', 'X', 'Z'],
         'Allocative efficiency needs price to equal marginal cost, and price is read from AR. MC meets AR at Y. At X marginal cost equals marginal revenue, which maximises profit. W is productively efficient, and at Z revenue is at its maximum.', f)
    t = tab(['Output', '10', '20', '30', '40', '50'], ['Total cost (£)', '400', '620', '810', '1 040', '1 400'])
    T.num(EF, (1650, 'productively efficient output from total cost'), 'AQA 2025 P3 MCQ 19 (shape)', 'The table shows a firm\'s total cost.\n\n' + t + '\n\nAt which output is the firm productively efficient?', 40, [10, 20, 30, 50], lambda v: num(v),
          'Average costs are £40, £31, £27, £26 and £28, so the lowest is at 40 units. Total cost is lowest at 10, but each unit then costs the most. The smallest rise in total cost (£190) is from 20 to 30, which is about marginal cost.')
    T.mc(EF, (1660, 'static against dynamic trade-off'), 'AQA 2023 P1 Q10 (MCQ shape)', 'Why may a firm with market power be more dynamically efficient than one in perfect competition?', 'It has supernormal profit to spend on research', ['It always produces at the lowest average cost', 'It cannot keep the gains from new ideas', 'It must charge a price equal to marginal cost', 'It never has to think about other firms'],
         'In perfect competition firms make only normal profit in the long run, and rivals can copy a new idea at once. A firm with market power has the money and can keep the gains. It may also grow lazy, so the threat of competition still matters.')
    T.mc(EF, (1680, 'efficiency claims need a cost comparison'), 'AQA 2023 P1 Q10 (MCQ shape)', 'Two firms with average costs of £9 merge, and the average cost of the new firm is £6. It raises the price from £10 to £11. What happened to efficiency?', 'Productive efficiency improved, but allocative efficiency got worse', ['Both productive and allocative efficiency got worse', 'Both productive and allocative efficiency improved', 'Productive efficiency got worse, but allocative efficiency improved', 'Neither changed, because the firm is larger'],
         'Each unit uses fewer resources than before: £6 and not £9. But the price has moved further above cost, so fewer people buy a good that is now cheaper to make. Competition authorities have to weigh one effect against the other.')
    T.mc(EF, (1650, '2025 P3 Q27 idea: evidence of poor performance'), 'AQA 2025 P3 MCQ 27 (shape)', 'Which evidence would best suggest that a market is not working well for consumers?', 'Profits have been far above normal for ten years', ['Firms often change their products', 'Prices have fallen in line with costs', 'Several small firms have entered', 'Two firms with the highest costs have closed'],
         'Lasting supernormal profit suggests that something keeps other firms out. In a competitive market it would attract entry and disappear. Closing the least efficient firms and changing products are what one expects when competition works. High profit for a short time may be a reward for a good idea.')
    T.num(EF, (1950, 'static loss against dynamic gain with compounding: the year in which the cheaper monopoly overtakes'), 'AQA 2023 P1 Q10 (MCQ shape)', 'In a competitive industry price equals average cost, which stays at £50. If one firm took over the industry, it would charge 25% more than its average cost, but its research would lower that cost by 3% every year, starting from £50 now.\n\nAfter how many full years would the monopoly\'s price first be below £50?', 8, [7, 9, 5, 25], lambda v: '%s years' % num(v),
          'The monopoly\'s price starts at 1.25 × 50 = £62.50 and falls by 3% a year. It is below £50 when 0.97 to the power n is less than 0.80. 0.97⁷ = 0.808 and 0.97⁸ = 0.784, so it takes 8 years. Until then consumers pay more, and afterwards less. Dividing 25 by 3 gives 8.3 and suggests 9, because it mixes a rise from one base with a fall from another.')

    # =============================== EXTRACT A PAIRS ===============================
    f = chart('Median pay of the chief executives of the 100 largest companies on the London Stock Exchange (£ million)', ['2020', '2021', '2022', '2023', '2025–26'], [('Pay', [F(x, 100) for x in (246, 341, 410, 419, 506)])], '£ million', kind='bar', ymin=0, fmt_=lambda v: '%.2f' % v, show=[(0, i) for i in range(5)], source='Source: High Pay Centre')
    T.pair(OB, (1720, '01 % change from a table; 02 divorce of ownership from control read from data'), 'AQA 2025 P1 Q12 (data shape)', 'Whose company is it?',
           [table('Table 1: Who owns the shares of companies listed in the UK', ['Owner', '2022 (%)', '2024 (%)'], [['Overseas', '57.7', '58.8'], ['UK individuals', '10.8', '11.6'], ['UK banks', '3.4', '3.6']], source='Source: Office for National Statistics. The rest belongs mainly to UK funds and insurers')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the median pay of a chief executive between 2020 and 2025–26. Give your answer to one decimal place.',
           calc2(chg(246, 506), '(5.06 − 2.46) ÷ 2.46 × 100 = %s%%' % fmt(pct(F(246), F(506)), 2, True), 'the right method with a slip in rounding, or no % sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the divorce of ownership from control may benefit the managers of large companies.',
           ['Divorce of ownership from control: shareholders own a company, but managers run it from day to day and may have other aims (the principal–agent problem)',
            'Table 1: 58.8% of shares were held overseas in 2024 and 11.6% by individuals in the UK, so ownership is spread among many people, often far away',
            'Each owner holds a small part, so few find it worth the time to check what managers do, and it is hard for them to act together',
            'Figure 1: median pay of chief executives more than doubled, from £2.46 million in 2020 to £5.06 million in 2025–26. Pay is a cost to the owners',
            'So managers may be able to gain at the owners\' expense, through pay or through growth that raises pay',
            'Good answers note other explanations: 2020 was unusually low because of the pandemic, and most of the pay is bonuses that depend on results, which are meant to bring the aims of managers and owners together'],
           'Real data, checked 24 Dec 2026: High Pay Centre, yearly reports on FTSE 100 pay; ONS, Ownership of UK quoted shares 2024.')
    f = chart('Shares of the grocery market in Great Britain (%)', ['Tesco', 'Asda', 'Sainsbury\'s'], [('2010', [F(306, 10), F(169, 10), F(166, 10)]), ('December 2025', [F(287, 10), F(114, 10), F(163, 10)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(3)] + [(1, i) for i in range(3)], source='Source: Kantar and Worldpanel. These were the three largest in both years')
    T.pair(OL, (1700, '01 the change in a concentration ratio: calculation never set; 02 evidence of more competition (2022 P1 Q06)'), 'AQA 2022 P1 Q05–Q06', 'Two newcomers from Germany',
           [table('Table 1: Shares of the grocery market in Great Britain (%)', ['Firm', 'November 2015', 'December 2025'], [['Aldi', '5.6', '10.1'], ['Lidl', '4.4', '7.8'], ['Co-op', '6.3', '5.1']], source='Source: Kantar and Worldpanel')], f,
           'Using the data in Extract A (Figure 1), calculate the change in the three-firm concentration ratio between 2010 and December 2025. Give your answer in percentage points.',
           calc2('−7.7 percentage points', '2010: 30.6 + 16.9 + 16.6 = 64.1; 2025: 28.7 + 11.4 + 16.3 = 56.4; 56.4 − 64.1 = −7.7', 'one of the two ratios right, or the right method with a slip or no minus sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the market may have become more competitive.',
           ['A concentration ratio is the share of the market held by the largest firms. A lower one means that they face more competition from the rest',
            'Figure 1: the three largest had 64.1% in 2010 and 56.4% in 2025. Asda lost most, from 16.9% to 11.4%',
            'Table 1: Aldi and Lidl together grew from 10.0% to 17.9% in ten years',
            'They compete mainly on price, so the larger firms have had to answer with lower prices or lose customers',
            'It shows that a newcomer can win a large share although the old firms have well-known names and the best sites',
            'Good answers note the limits: three firms still have more than half of the market, so it is an oligopoly, and shares alone do not show how firms behave'],
           'Real data, checked 24 Dec 2026: Kantar and Worldpanel by Numerator (2015 and 2025); yearly shares for 2010 as collected by Economics Help.')
    f = chart('Number of larger firms that sell electricity in the UK', ['1989', '2004', '2010', '2018', '2022', '2025'], [('Suppliers', [F(x) for x in (16, 21, 13, 38, 32, 36)])], 'Number of suppliers', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(6)], source='Source: Department for Energy Security and Net Zero')
    T.pair(CT, (1740, '01 % change; 02 contestability inferred from entry and exit, more subtle than a count of firms'), 'AQA 2023 P1 Q13 (data shape)', 'Room for newcomers',
           [table('Table 1: Shares of UK electricity sales (%)', ['Firms', '2010', '2025'], [['Six largest', '91', '67'], ['Small firms', '2.7', '20.8']], source='Source: Department for Energy Security and Net Zero. Small firms are those outside the nine largest')], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the number of suppliers between 2010 and 2018. Give your answer to one decimal place.',
           calc2(chg(13, 38), '(38 − 13) ÷ 13 × 100 = %s%%' % fmt(pct(F(13), F(38)), 2, True), 'the right method with a slip in rounding, or no % sign; 25 (firms) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the market for electricity became more contestable after 2010.',
           ['A contestable market is one that firms can enter and leave without great loss, so that high prices attract entry',
            'Figure 1: the number of larger suppliers rose from 13 in 2010 to 38 in 2018, so barriers to entry cannot have been high',
            'A new supplier does not need power stations or wires: it can buy electricity and pay to use the network, so its sunk costs are low',
            'Table 1: small firms raised their share from 2.7% to 20.8%, and the six largest fell from 91% to 67%, so entrants really won customers',
            'Some firms also left between 2018 and 2022, when the number fell to 32. Easy exit is part of contestability too',
            'Good answers explain that the threat of entry matters as well as the number of firms, and note that many small suppliers failed when gas prices jumped in 2021, which may make later entry less likely'],
           'Real data, checked 24 Dec 2026: DESNZ, Competition in UK electricity markets 2025.')
    f = chart('Shares of the world market for making computer chips to order, 2025 (%)', ['TSMC', 'Samsung', 'SMIC', 'UMC', 'Others'], [('Share', [F(699, 10), F(72, 10), F(53, 10), F(44, 10), F(132, 10)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(5)], source='Source: TrendForce. TSMC is based in Taiwan')
    T.pair(EF, (1910, '01 the change in the ratio of price to cost, which has to be built from two profit margins; 02 dynamic against allocative efficiency from mixed evidence'), 'AQA 2023 P1 Q10 (data shape)', 'The firm that makes everyone\'s chips',
           [table('Table 1: TSMC', ['Measure', '2024', '2025'], [['Revenue', 'NT$2 894bn', 'NT$3 809bn'], ['Research', 'NT$204bn', 'NT$246bn'], ['Gross margin', '56.1%', '59.9%'], ['Newest chips', '69% of sales', '74% of sales']], source='Source: TSMC. Gross margin is revenue less the cost of production, as % of revenue. NT$ = Taiwan dollars')], f,
           'Using the data in Extract A (Table 1), calculate the percentage change between 2024 and 2025 in the ratio of revenue to the cost of production. Give your answer to one decimal place.',
           calc2('+%s%%' % fmt(safe((F(439, 401) - 1) * 100, 1), 1), 'cost of production is 43.9%% of revenue in 2024 and 40.1%% in 2025; the ratios are 100 ÷ 43.9 = 2.278 and 100 ÷ 40.1 = 2.494, a rise of %s%%' % fmt((F(439, 401) - 1) * 100, 2), 'both costs right (43.9% and 40.1%), or the right method with one slip; 59.9 − 56.1 = 3.8 scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that a firm with great market power may be dynamically efficient.',
           ['Dynamic efficiency: products and methods improve over time through research and investment',
            'Figure 1: TSMC had 69.9% of the market in 2025, almost ten times the share of the next firm, so it has great market power',
            'Table 1: it spent NT$246 billion on research in 2025, 21% more than a year earlier and about 6% of its revenue',
            'High profit pays for this: 59.9% of revenue was left after the cost of production. A firm that earns only normal profit could not afford it',
            'The newest kinds of chip rose from 69% to 74% of sales in a year, so the research led to better products',
            'Good answers note the other side: revenue rose further above cost, a sign that customers pay far more than the cost of production, so allocative efficiency may be low'],
           'Real data, checked 24 Dec 2026: TSMC, business report for 2025 (annual general meeting, June 2026); TrendForce, March 2026.')

    # =============================== NINE-MARKERS ===============================
    T.nine(MO, (1720, 'long-run tangency diagram: 2023 P1 Q09, where nearly 40% reached Level 3'), 'AQA 2023 P1 Q09 (9-mark shape)', 'Coffee on every corner',
           """The UK has more than 12,000 branded coffee shops, far more than fifteen years ago, and thousands of independent ones. Take the owner of a cafe who opened when there was only one other in the street. In her first year people queued at the door, and she earned far more than in her old office job. There are eleven cafes now. One roasts its own beans, one sells only vegan cakes and one welcomes dogs. Her tables are half empty in the afternoon. She still pays herself a wage, but it is no more than she could get in an office.""",
           'There are eleven cafes now', 'With the help of a diagram, explain why firms in monopolistic competition may earn only normal profit in the long run.',
           'long-run equilibrium: AR touches AC at Q1 (to the left of the lowest point of AC), where MC = MR and price equals average cost',
           ['Monopolistic competition: many firms, products that differ a little ([[One roasts its own beans]]), low barriers to entry',
            'In the short run a firm may make supernormal profit: price above average cost ([[people queued at the door]])',
            'The profit attracts new firms, as nothing stops them',
            "Customers are shared, so each firm's AR and MR shift left and become more elastic",
            'Entry goes on until AR touches AC: price = average cost, normal profit (diagram)',
            'Normal profit just covers the opportunity cost ([[no more than she could get in an office]])',
            'The firm does not produce at the lowest average cost: spare capacity ([[half empty in the afternoon]])',
            'If too many enter, losses drive some out and AR shifts back'],
           real='Checked 24 Dec 2026: 12,313 branded outlets (World Coffee Portal, February 2026). The growth over fifteen years and the number of independent shops are from general knowledge. The owner and her street are an example.',
           facts='World Coffee Portal (the cafe is an example)')
    T.nine(OL, (1810, '2022 P1 Q07: many could draw the kink but not use it, and few explained interdependence'), 'AQA 2022 P1 Q07', 'Petrol prices across the road',
           """The UK competition authority found in 2023 that drivers were paying more for petrol because supermarkets had become less eager to compete on price. Petrol is much the same everywhere, and prices are shown on large signs. Take two stations on opposite sides of a road, both charging 141.9p a litre. When one raises its price by two pence, most of its customers cross the road. When it cuts its price by three pence, the other does the same within an hour, and neither sells much more than usual. After a while both leave their prices alone.""",
           'the other does the same within an hour', 'With the help of a diagram, explain why prices in an oligopoly may not change often.',
           'kinked demand curve: AR elastic above P and inelastic below it, with a kink at Q and a vertical gap in MR through which MC passes',
           ['Oligopoly: a few firms that are interdependent: each has to allow for the reaction of the other',
            'If one firm raises its price, the others do not follow, so it loses many customers: demand is elastic above the present price ([[most of its customers cross the road]])',
            'If it cuts its price, the others follow, so it gains few: demand is inelastic below the price ([[neither sells much more than usual]])',
            'Total revenue falls in both cases, so it is best to leave the price alone',
            'Diagram: kink at P and gap in MR. If MC moves within the gap, price and output do not change',
            'Firms then compete in other ways: loyalty cards, shops, quality',
            'The model does not explain how the price was set, and prices do change when costs change for all firms together',
            'Good answers explain the reactions of rivals and use the diagram, and do not only draw it'],
           real='Checked 24 Dec 2026: the Competition and Markets Authority reported in July 2023 that drivers paid about 6p a litre more at supermarkets in 2022 because competition had weakened. The two stations are an example.',
           facts='the Competition and Markets Authority, 2023 (the two stations are an example)')
    T.nine(CT, (1780, 'hit-and-run and sunk costs as a diagram question: listed in the spec notes as never set'), 'AQA 2018 P1 Q03 (9-mark shape)', 'One airline on the route',
           """On many routes between smaller European cities only one airline flies. That does not always mean that fares are high. Take an airline that is alone on a route and charges £38 on average. Its own figures show that a fare of £60 would bring the highest profit in the short run. But Ryanair, easyJet and Wizz Air have hundreds of aircraft that they can move from one route to another in a few weeks. A rival could fly the route for one summer and leave again in the autumn with little loss. So the airline keeps its fare where it is.""",
           'move from one route to another in a few weeks', 'With the help of a diagram, explain how the threat of entry may affect the price that a monopoly charges.',
           'monopoly diagram with two prices: the profit-maximising price Pm (MC = MR) and a lower limit price PL at or near average cost, where output is larger',
           ['Contestable market: low barriers to entry and exit; sunk costs are small because aircraft can be used elsewhere',
            'A profit-maximising monopoly would produce where MC = MR and charge Pm ([[a fare of £60]]), making supernormal profit',
            'The profit would attract a rival that could enter for a short time and leave ([[leave again in the autumn with little loss]]): hit and run',
            'So the firm sets a lower price, close to average cost ([[charges £38 on average]]): limit pricing',
            'Diagram: output is larger and profit smaller than at Pm',
            'Consumers gain although there is still one firm',
            'If entry needed large sunk costs, or if airport slots were not available, the threat would be empty and the price could be higher',
            'Good answers show both prices on the diagram and explain why the lower one is chosen'],
           real='The route and its fares are an example.')

    # =============================== ESSAYS ===============================
    T.essay(OB, (1880, '15 on the principal-agent problem; 25 follows 2025 P1 Q12, which had the lowest mean of the 25s, but asks what firms should do'), 'AQA 2025 P1 Q11–Q12 (shape)', ('09', '10'),
            'In 2022 the founder of the outdoor clothing company Patagonia gave the firm away. Its profits now go to a trust that works to protect the environment. Most large companies have thousands of shareholders, many of them pension funds, who expect a return on their money. In 1970 the economist Milton Friedman argued that the only social responsibility of a business is to increase its profits within the rules of the game.',
            'Explain why the managers of a large company may not maximise its profit.',
            ['Profit maximisation: MC = MR (diagram); usual assumption',
             'Divorce of ownership from control: many small shareholders, managers run the firm',
             'Asymmetric information: owners cannot see what profit was possible',
             'Managers\' own aims: pay, status, security; often linked to size, so growth or sales revenue (MR = 0)',
             'Satisficing: enough profit to keep owners content; many groups to please',
             'They may not know MC and MR exactly',
             'Other objectives: survival, market share, quality, social aims set by the owners themselves',
             'Short-run profit may be given up for long-run profit',
             'Limits: takeovers, share options, bonuses and competition push managers back towards profit',
             'Good answers explain the cause and at least one other objective, with a diagram'],
            'Evaluate the view that firms should aim only to maximise profit.',
            ['Meaning: should they, not do they: a normative question; better for whom?',
                  'For: profit is a signal that a firm makes what people value at a cost below that value; losses waste resources',
                  'It gives an incentive to cut costs and innovate; pays for investment; supports pensions and tax revenue',
                  'One clear aim makes it easier to judge managers; many aims let them do as they like',
                  'Democratic governments, and not managers, should deal with social problems',
                  'Against: externalities: a firm may gain by polluting; the price does not show all costs (diagram)',
                  'Market power: maximum profit means a higher price and lower output than in a competitive market (diagram)',
                  'Short-term profit may harm workers, customers and the firm itself in the long run',
                  'Social aims may attract staff and customers, so they may even raise profit',
                  "Owners may choose other aims for their own firm, as Patagonia's did",
                  'It depends on competition, regulation and the time horizon: where rules are good, seeking profit serves society better',
                  'Evaluation: long-run profit within strong rules on competition and the environment is a good guide for most firms; where markets fail, profit alone is a poor one',
                  'Examples: Patagonia (2022); Volkswagen, which cheated in emissions tests until 2015 and paid over €30 billion in fines and costs; Unilever, whose shareholders complained in 2022 that it cared more about purpose than about sales; the John Lewis Partnership, owned by its staff; drug companies and the Covid vaccines',
                  'An overall assessment of whether firms should aim only at profit'],
            'Patagonia\'s ownership was transferred in September 2022. Friedman\'s article appeared in the New York Times Magazine in 1970.')
    T.essay(OL, (1890, '15 on collusion and competition in an oligopoly; 25 weighs entry against regulation. The 2025 P1 Q10 report warns against leaning on the kinked curve'), 'AQA 2025 P1 Q10 (shape)', ('11', '12'),
            'In May 2025 two of the four companies that ran mobile phone networks in the UK completed a merger. The competition authority had at first feared higher bills. It allowed the deal after the companies promised to spend £11 billion on the network over ten years and to keep some cheap tariffs for a time. There are now three networks, although dozens of smaller brands rent space on them.',
            'Explain why firms in an oligopoly sometimes compete strongly and sometimes work together.',
            ['Oligopoly: a few large firms, high concentration ratio, barriers, interdependence',
             'Reasons to collude: joint profits are highest if they act like a monopoly (diagram); less uncertainty',
             'Forms: cartels, secret price agreements, price leadership without agreement',
             'Reasons to compete: each can gain by cutting its price; cheating (pay-off matrix)',
             'Price wars: when demand falls or a new firm enters',
             'Kinked demand curve: stable prices, so competition in quality and advertising',
             'Collusion is easier with few firms, similar costs, stable demand and prices that all can see',
             'Law: fines and rewards for the first to confess make it riskier',
             'Cooperation can be legal and useful: common standards',
             'Good answers use interdependence to explain both kinds of behaviour'],
            'Assess the view that consumers in an oligopoly are protected better by the entry of new firms than by regulation.',
            ['What consumers need: low prices, quality, choice and new products',
                  'For entry: more competition lowers prices (diagram), forces cost cuts and brings new ideas; no regulator has to know the right price',
                  'Even the threat of entry limits prices (contestability)',
                  'Examples: discount supermarkets; low-cost airlines',
                  'Limits: barriers such as networks, economies of scale and brands; entry may never come or may take many years',
                  'With large economies of scale more firms mean higher average costs',
                  'Large firms may buy or drive out new ones',
                  'For regulation: merger control, price caps, fines for collusion act where entry is impossible',
                  'Conditions can be set, e.g. investment and cheap tariffs in the 2025 mobile merger',
                  'Limits: poor information, regulatory capture, cost, promises that are hard to enforce; caps may reduce investment',
                  'The two work together: regulation can open a market, e.g. rules that let small brands rent space on a network, or make it easy to switch',
                  'Evaluation: where entry is realistic it protects consumers better and for longer; in network industries regulation that makes entry possible is needed first',
                  'Government failure: a regulator may set a cap at the wrong level: more than 25 UK energy suppliers failed in 2021 and 2022 when costs rose above the cap',
                  "Examples: Aldi and Lidl in groceries; Ryanair and easyJet; Monzo and Starling in banking; the energy price cap (since 2019); the fine for the truck cartel (2016); Sainsbury's and Asda, whose merger was blocked in 2019",
                  'An overall assessment of whether entry protects consumers better than regulation'],
            'Checked 23 Dec 2026: Vodafone and Three completed their UK merger on 31 May 2025; the CMA cleared it in December 2024 with commitments on network investment (£11 billion) and on tariffs.')
    T.essay(EF, (1870, '15 is close to 2025 P1 Q11 (lowest 15 mean, weak definitions); 25 weighs variety against efficiency'), 'AQA 2023 P1 Q09 and 2025 P1 Q11 (shape)', ('13', '14'),
            'There are tens of thousands of hairdressers, barbers and beauty salons in the UK. Most of them are small, and many have empty chairs for a large part of the day. Fewer and larger salons that were always busy could probably cut hair at a lower average cost. Some economists therefore see waste in such markets. However, customers seem to value the choice, and many people mind when small shops on their high street close.',
            'Explain the difference between productive, allocative and dynamic efficiency.',
            ['Productive: lowest average cost, given present technology (diagram: lowest point of AC)',
             'Allocative: price = MC; resources go to what people value most (diagram)',
             'Static efficiency covers both at a point in time',
             'Dynamic: improvements in products and costs over time (LRAC shifts down); research, investment, skills',
             'A firm can have one without another: a monopoly may be dynamically but not allocatively efficient',
             'Perfect competition: productive and allocative efficiency in the long run, but little research',
             'Monopolistic competition: neither productive nor allocative efficiency in the long run',
             'With externalities price = MC is not enough for allocative efficiency',
             'Good answers define each precisely, use a diagram and give an example'],
            'Assess the view that monopolistic competition is a waste of resources.',
            ['Model: many firms, differentiated products, easy entry; long-run tangency (diagram)',
                  'For the view: price above MC, so output is too low: allocatively inefficient',
                  'Average cost above the minimum: excess capacity, e.g. empty chairs',
                  'Money spent on advertising and packaging that only moves customers between firms',
                  'Small firms miss economies of scale; normal profit leaves little for research',
                  'Against: variety has value: people are different and choose among styles, places and times',
                  'So the comparison with identical products is unfair: the higher cost buys something',
                  'Prices are kept close to cost by entry; no supernormal profit in the long run',
                  'The markup is small if demand is elastic, so the loss is small as well',
                  'Low barriers bring new ideas and give people the chance to start a business',
                  'Advertising can inform',
                  'Compare with real alternatives: oligopoly with lower costs but more market power',
                  'Evaluation: inefficient against the model of perfect competition, but not a waste if consumers value variety; the case is weaker where differences are only in the packaging',
                  'Examples: hairdressers and cafes; the growth of craft bakeries and independent coffee shops; chains such as Greggs, which have replaced many small bakers at lower prices; restaurants, where new kinds of food often start in small firms',
                  'An overall assessment of whether it is a waste of resources'],
            'Checked 24 Dec 2026: there are about 63,800 hair and beauty businesses in the UK, and more than 80% have fewer than five workers (National Hair and Beauty Federation, 2024). The empty chairs and the other examples are from general knowledge.')

    # =============================== CONTEXTS ===============================
    f1 = chart('Market shares of mobile phone networks in Austria before and after the merger (% of customers)', ['A1', 'T-Mobile', 'Orange', 'Three'], [('End of 2012', [F(397, 10), F(307, 10), F(171, 10), F(126, 10)]), ('Start of 2013', [F(455, 10), F(304, 10), F(0), F(241, 10)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(i, j) for i in range(2) for j in range(4)], half=True, source='RTR (Austrian telecoms regulator)')
    f2 = chart('Estimated rise in prices for existing customers caused by the merger, 2013 to 2014 (%)', ['All', 'Prepaid', 'Contract'], [('Lower estimate', [F(14), F(20), F(13)]), ('Higher estimate', [F(20), F(30), F(17)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, show=[(0, 1), (1, 1)], half=True, source='BWB (Austrian competition authority), 2016')
    T.context(OL, (1910, '02 needs shares and prices joined; 04 weighs price against investment in a merger: 2025 P1 Q10 answers asserted effects without evidence'), 'AQA 2022 P1 Q05–Q08 (shape)', 'When four networks became three', [f1, f2],
              ('Four become three', ["At the start of 2013 the mobile phone company Three took over its larger rival Orange in Austria. The number of networks fell from four to three. Before the merger Austria had some of the cheapest mobile phone calls in Europe, and small companies such as Three had won customers with low prices. The European Commission allowed the deal on condition that Three rented space on its network to new brands.",
                                     "Prices did not change at once. In the following two years, however, all three networks raised them, often within a short time of each other. No agreement was ever shown to exist, and none may have been needed. With only three firms each can easily watch the others. A firm that cuts its price can expect the other two to follow, and a firm that raises it can hope that they will do the same.",
                                     "In 2016 the Austrian competition authority compared prices with those in similar countries where there had been no merger. It estimated that existing customers were paying 14% to 20% more than they would have done. Customers with prepaid cards, many of whom make only a few calls, were hit hardest. The telecoms regulator found that new customers with smartphones were paying even more."]),
              ('Faster, dearer, better?', ["The companies defended the merger. A network costs much the same to build whether it has two million customers or four, they said, so a small operator has high average costs and little money to invest. With more customers Three could spend more on fast 4G connections. Networks also had to pay about €2 billion for new radio frequencies in 2013, and some of the rise in prices may reflect this.",
                                           "From 2015 new brands without a network of their own came in. The cable company UPC rented space from Three, and the supermarket chain Hofer began to sell cards that use the network of T-Mobile. Prices fell again, and many customers moved. Supporters of the merger say that this shows that the conditions worked. Critics reply that customers had paid too much for two years, and that brands which depend on renting space from a rival may not keep prices low for ever.",
                                           "Regulators elsewhere have studied the case. The European Commission stopped a merger of Three and O2 in the UK in 2016. In 2024, however, the UK authority allowed Vodafone and Three to join, after they had promised to invest £11 billion and to keep some cheap tariffs for a time. It argued that better networks would be worth having. Whether bills in the UK will follow the path of those in Austria will only be known in a few years."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the market share of Three between the end of 2012 and the start of 2013. Give your answer to one decimal place.',
              calc2(chg(F(126), F(241)), '(24.1 − 12.6) ÷ 12.6 × 100 = %s%%' % fmt(pct(F(126), F(241)), 2, True), 'the right method with a slip in rounding, or no % sign; 11.5 (percentage points) scores 0'),
              'Explain how the data in Extract A show that the merger may have made consumers in Austria worse off.',
              ['A merger that reduces the number of firms may give those that remain more power over price',
               'Figure 1: Orange (17.1%) disappeared and Three grew from 12.6% to 24.1%, so three firms now shared the whole market',
               'Figure 2: the merger is estimated to have raised prices for existing customers by 14% to 20%',
               'Customers with prepaid cards paid 20% to 30% more, those with contracts 13% to 17%, so those who use the phone least may have lost most',
               'With less competition consumers have fewer alternatives, and consumer surplus falls',
               'Good answers note a limit: these are estimates, and the data say nothing about the quality or speed of the network'],
              ('B', 'With only three firms each can easily watch the others', 'With the help of a diagram, explain how interdependence may affect prices in an oligopoly.'),
              ['Diagram: kinked demand curve with a stable price P and a gap in MR; or a pay-off table; or a move from the competitive price to a joint profit-maximising price',
               "Interdependence: the result of each firm's decision depends on what the others do",
               'A price cut is matched, so it brings few customers ([[B:can expect the other two to follow]])',
               'So firms avoid price cuts and compete in other ways, such as speed or advertising',
               'Price leadership: one firm moves first and the others follow without agreement ([[B:within a short time of each other]])',
               'With fewer firms it is easier to watch the others and to follow',
               'A small firm that does not play along ([[B:had won customers with low prices]]) keeps prices down for all, so losing it matters',
               'Good answers link the reactions of rivals to the level or the stability of the price'],
              ('C', 'better networks would be worth having', 'Using the data in the extracts and your knowledge of economics, evaluate the view that a merger between large firms in an oligopoly is always against the interests of consumers.'),
              ['Context: from four networks to three; prices for existing customers up by an estimated 14% to 20% (Extract A)',
               'For the view: higher concentration, less competition, higher price and lower output (diagram); easier price leadership ([[B:within a short time of each other]])',
               'Loss of a rival that kept prices low ([[B:won customers with low prices]])',
               'Benefits may stay with shareholders',
               'Against: economies of scale: a network has high fixed costs ([[C:costs much the same to build]]); lower average cost may be passed on',
               'Dynamic efficiency: more money to invest in fast connections ([[C:could spend more on fast 4G connections]])',
               'Other causes: payments for radio frequencies ([[C:may reflect this]]), so not all of the rise may be due to the merger',
               'Consumers differ: users of data may gain from speed, those who only make calls lose ([[B:were hit hardest]])',
               'Conditions can protect consumers: new brands on the network brought prices down ([[C:Prices fell again]]), though only after two years',
               'Government failure: the authorities let the merger go ahead and could not undo it later; promises are hard to enforce',
               'A merger may save a failing firm that would have closed in any case',
               "Examples: Vodafone and Three in the UK (2025); Sainsbury's and Asda, blocked in 2019; easyJet and Go (2002), after which fares stayed low because Ryanair and others remained",
               'Evaluation: in Austria the evidence suggests that many consumers lost for some years, but "always" is too strong: it depends on economies of scale, on entry and on the conditions set',
               "An overall assessment of whether such mergers are always against consumers' interests"],
              'Checked 24 Dec 2026: market shares are from the Austrian regulator RTR; the estimated price rises, the entry of new brands in 2015 and the fall in prices are from the Austrian competition authority BWB (March 2016); the UK merger of 2025 was checked on 23 Dec 2026. Part of the rise in the share of A1 came from Yesss!, a brand that it bought from Orange. The €2.014 billion paid for frequencies is from RTR, October 2013. The role of Hofer is from general knowledge.',
              facts='the Austrian regulator RTR and competition authority BWB, 2016')

    f1 = chart('Passengers on long-distance coaches within Germany (million a year)', ['2012', '2013', '2017'], [('Passengers', [F(30, 10), F(82, 10), F(228, 10)])], 'Million', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, 1)], half=True, source='KIT and ZEW, from official statistics')
    f2 = chart('Average price by the number of coach firms on the route, November 2014 (euro cents per km)', ['One', 'Two', 'Three'], [('Coach', [F(59, 10), F(55, 10), F(49, 10)])], 'Cents per km', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, fig=2, show=[(0, 1)], half=True, source='ZEW, 2015')
    T.context(CT, (1880, '02 is the puzzle that a single firm charges little more than three; 04 compares actual with potential competition: 2023 P1 Q13 raised to a judgement'), 'AQA 2023 P1 Q13 (context shape)', 'Long-distance coaches in Germany', [f1, f2],
              ('Open road', ["Until the end of 2012 a law from the 1930s protected the German railway from competition by coaches. Then the market was opened. Any firm with safe vehicles and trained drivers could now run coaches between cities. In August 2014 there were 244 routes, against 113 a year earlier. New firms such as MeinFernbus and FlixBus competed with companies backed by the post office and by the British group National Express.",
                             "Entering the market did not cost much. FlixBus owns hardly any coaches. It sells the tickets, plans the routes and paints the vehicles green, while local coach companies provide the buses and the drivers. A coach that is not needed on one route can be used on another, or for school trips. The first firms offered seats from Berlin to Hamburg for less than €10.",
                             "Few of them made money at such prices. National Express gave up in October 2014 after about two years. MeinFernbus and FlixBus merged in January 2015, and the new firm took over the German business of Megabus and the coaches of the post office in 2016. It has carried more than 95% of passengers since about 2017. Its rivals had left the market almost as quickly as they had come."]),
              ('One firm, or many?', ["At first sight the result is a monopoly. Yet coach travel is still cheap. In 2015 a coach ticket cost about 5 to 7 cents per kilometre, about half as much as the special offers of the railway. The railway, which lost passengers to the coaches, answered with more cheap tickets and with free internet on its trains. Travellers can also share a car or fly.",
                                      "Nor is the coach market closed. The French company BlaBlaCar began to run coaches in Germany in 2019. If FlixBus raised its fares a great deal, others could hire coaches and drivers within weeks. Some economists therefore call the market contestable: what keeps prices down is not the number of firms but the fear of new ones.",
                                      "Others are not so sure. A new firm needs to be known, and most travellers look for tickets on the website or app of FlixBus. It has a dense network, so passengers can change from one of its coaches to another, and in many towns the best stops are already in use. Researchers found that prices were lowest on routes where three firms competed. The number of passengers has not fully recovered since the pandemic, which makes the market less attractive to newcomers."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the number of passengers on long-distance coaches between 2013 and 2017. Give your answer to one decimal place.',
              calc2(chg(F(82), F(228)), '(22.8 − 8.2) ÷ 8.2 × 100 = %s%%' % fmt(pct(F(82), F(228)), 2, True), 'the right method with a slip in rounding or no % sign; 278.0 (the ratio, without subtracting 100) scores 1'),
              'Explain how the data in Extract A show that a market with one firm may still be competitive.',
              ['In a contestable market the threat of entry may keep the price low even if there are few firms',
               'Figure 2: on routes with only one coach firm the price was 5.9 cents per kilometre, only 1.0 cent (about 20%) more than on routes with three',
               'A monopolist without any threat would be expected to charge much more',
               'Figure 1: passengers rose from 8.2 million in 2013 to 22.8 million in 2017, while the number of firms fell (Extract B), so output was not held back as in the monopoly model',
               'So the price does not depend mainly on the number of firms: others can enter, and trains and cars are substitutes',
               'Good answers note a limit: the price was still lowest where three firms competed, so actual rivals do matter'],
              ('B', 'Entering the market did not cost much', 'With the help of a diagram, explain how low sunk costs may affect the profit made by the firms in a market.'),
              ['Diagram: a firm with supernormal profit (AR above AC at the output where MC = MR); entry shifts its AR to the left until it touches AC: normal profit. A diagram with a limit price near AC is also credited',
               'Sunk costs are costs that cannot be recovered on leaving, such as advertising or special equipment',
               'Here they were low: coaches belonged to partners and can be used elsewhere ([[B:can be used on another, or for school trips]])',
               'So entry is not risky: a firm can come in when profits are high and leave when they have gone ([[B:almost as quickly as they had come]]): hit and run',
               'Entry takes customers and pushes down the price ([[B:for less than €10]])',
               'Supernormal profit cannot last; even the threat is enough to keep it low',
               'With high sunk costs new firms would hesitate, and the profit could remain; advertising and an app are sunk costs even here',
               'Good answers link sunk costs to the risk of entry and then to profit'],
              ('C', 'not the number of firms but the fear of new ones', 'Using the data in the extracts and your knowledge of economics, assess the view that the threat of new competitors matters more for consumers than the number of firms in a market.'),
              ['Context: one firm with over 95% of passengers, but passengers almost trebled between 2013 and 2017 and prices on routes with one firm were only about 20% higher than with three (Extract A)',
               'For the view: contestability: high prices would bring entry, so the firm limits its price ([[C:could hire coaches and drivers within weeks]])',
               'Before 2013 the law kept rivals out; since then one large firm has behaved differently because others can enter',
               'One large firm may have lower costs and a better network ([[C:change from one of its coaches to another]]), so many firms could be worse',
               'Substitutes: trains, cars and flights limit the price as well ([[C:about half as much as the special offers]]), so the market may be wider than coaches',
               'Against: prices were lowest where three firms competed ([[C:prices were lowest on routes]])',
               'It was actual rivals who brought the low fares of 2013 and 2014 ([[B:for less than €10]])',
               'A threat has to be believable: brand, app, network and stops are barriers ([[C:the best stops are already in use]]), and earlier entrants lost money, which may put off others',
               'In markets with high sunk costs, such as railways or phone networks, the threat is weak and the number of firms matters more',
               'Policy: not a licence, but open access to stops and stations, so that the market stays contestable; government failure: the old law protected the railway and not travellers',
               'Examples: Ryanair and easyJet, which can move aircraft between routes; Google, where users could switch in a second and few do; mobile phone networks, with high sunk costs; UK coaches after 1980, where National Express kept most of the market after it was opened',
               'Evaluation: the threat matters more where entry is quick and cheap, as here; it has to be protected, or the number of firms becomes the only defence',
               'An overall assessment of whether the threat matters more than the number of firms'],
              'Checked 24 Dec 2026: passengers, the share of more than 95% and prices in 2015 are from a paper of the Karlsruhe Institute of Technology (KIT); number of routes, prices by number of firms, entries and exits are from a ZEW discussion paper of 2015; the share was about 97% in 2024 (Statista). The takeovers of 2015 and 2016 are from Wikipedia. Other facts are from general knowledge, rounded.',
              facts='KIT and ZEW research papers')
