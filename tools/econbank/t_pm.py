"""Perfect competition and monopoly (spec 4.1.5.3, 4.1.5.6, 4.1.5.7 and 4.1.5.11).

Real shapes: 2022 P3 MCQ 9 (98.7% right), 19 and 20 (both over 65%), 2023 P3 MCQ 8, 2025 P3 MCQ 19 and 20, and the Paper 1 essays on
perfect competition and efficiency (Nov 2021 Q09), surplus as an industry concentrates (2024 Q11, the lowest 15-mark mean) and
price discrimination (Nov 2020 Q14, 2024 Q12). The February mock bank already has the ticket pricing context."""
from topic import *
from firm import Firm, draw

PC, MP, PD, CS = ('Perfect competition', 'Monopoly', 'Price discrimination', 'Consumer and producer surplus')

def mono(alt, letters=True, **o):
    """D: P = 88 - 0.8Q, MC = AC = 32: competitive (70, 32), monopoly (35, 60)"""
    ar = [([(0, 60), (35, 60), (0, 88)], 'A', 5, 67, '#ddd'), ([(0, 32), (35, 32), (35, 60), (0, 60)], 'B', 17, 46, '#eee'), ([(35, 32), (70, 32), (35, 60)], 'C', 46, 41, '#ccc')] if letters else []
    return sketch([([(0, 88), (90, 16)], 'D = AR'), ([(0, 88), (54, 1.6)], 'MR', 5, -4), ([(0, 32), (90, 32)], 'MC = AC')], 'Quantity', 'Price and cost', alt,
                  guides=[(35, 60, 'Q₁', 'P₁'), (70, 32, 'Q₂', 'P₂')], areas=ar, **o)

def register(B):
    T = Topic(B, 'Perfect competition and monopoly', 'pm')

    # =============================== PERFECT COMPETITION ===============================
    T.mc(PC, (1560, 'assumptions of the model'), 'Nov 2021 P1 Q09 (MCQ shape)', 'Which one of the following is an assumption of the model of perfect competition?', 'All firms sell an identical product', ['Each firm spends heavily on advertising', 'Firms can block the entry of others', 'Firms know more than their customers', 'The largest firm sets the price'],
         'The model has many buyers and sellers, identical products, perfect information and free entry and exit. As the products are the same, there is no point in advertising, and nobody would pay more than the market price.')
    T.mc(PC, (1580, 'price taker'), 'Nov 2021 P1 Q09 (MCQ shape)', 'Why is a firm in perfect competition a price taker?', 'It is too small to affect the market price', ['It has a government licence', 'It has a unique product', 'It is the only seller', 'Its customers cannot compare prices'],
         'The firm sells a tiny share of an identical product. If it asked more, buyers would go elsewhere at once. It has no reason to ask less, since it can sell all that it wants at the market price.')
    T.mc(PC, (1620, 'the firm\'s demand curve'), 'AQA 2022 P3 MCQ 20 (shape)', 'What does the demand curve facing one firm in perfect competition look like?', 'A horizontal line at the market price', ['A curve with a kink at the market price', 'A downward-sloping line, like market demand', 'A vertical line at the firm\'s output', 'An upward-sloping line above average cost'],
         'The firm can sell any quantity at the market price and nothing above it, so demand is perfectly elastic. Each unit brings in the same amount, so price, average revenue and marginal revenue are all equal. The demand curve of the whole market still slopes down.')
    T.mc(PC, (1650, '2022 P3 Q20 twin: over 65% right'), 'AQA 2022 P3 MCQ 20', 'The market demand for wheat falls. What happens to the average revenue and marginal revenue of one wheat farm in perfect competition?', 'Both fall', ['Average revenue falls and marginal revenue does not change', 'Both stay the same', 'Marginal revenue falls and average revenue does not change', 'Marginal revenue rises and average revenue falls'],
         'A fall in demand lowers the market price. For a price taker the price is both average and marginal revenue, so the horizontal line moves down. The farm will then produce less, where its marginal cost equals the lower price.')
    fs = Firm(34, 0.016, 48, 58, 0.0); q = fs.best(); C = fs.ac(q)
    f = draw(fs, 'Cost and revenue diagram of a firm in perfect competition: a horizontal price line above the lowest point of AC; MC cuts it at output Q, where average cost is C', guides=[(q, 58, 'Q', 'P'), (q, C, 'Q', 'C')], curves=('AC', 'MC', 'AR'), arlab='AR = MR')
    T.mc(PC, (1660, 'short-run profit to long-run entry on a diagram'), 'AQA 2023 P3 MCQ 08 (shape)', 'Figure 1 shows a firm in perfect competition in the short run.\n\nWhat will happen in the long run?', 'Firms enter and the market price falls', ['Firms enter and the market price rises', 'Firms leave and the market price falls', 'Firms leave and the market price rises', 'Nothing, because the firm maximises its profit'],
         'At output Q the price is above average cost C, so the firm makes supernormal profit. Entry is free, so new firms come in, market supply shifts right and the price falls until it equals the lowest average cost. Then profit is normal.', f)
    fl = Firm(46, 0.016, 48, 37, 0.0); q = fl.best()
    f = draw(fl, 'Cost and revenue diagram of a firm in perfect competition: a horizontal price line below the lowest point of AC; MC cuts it at output Q', guides=[(q, 37, 'Q', 'P')], curves=('AC', 'MC', 'AR'), arlab='AR = MR')
    T.mc(PC, (1670, '2023 P3 Q8 twin'), 'AQA 2023 P3 MCQ 08', 'Figure 1 shows a firm in perfect competition in the short run.\n\nWhich describes what will happen to the industry?', 'Firms will leave, and the market price will rise', ['Firms will enter, and the market price will fall', 'Firms will leave, and the market price will fall', 'The number of firms will not change, and costs will rise', 'The remaining firms will agree to raise the price'],
         'The price is below average cost at every output, so firms make losses. In the long run some leave, market supply shifts left and the price rises until the firms that remain earn normal profit. With many firms no agreement on price is possible.', f)
    T.mc(PC, (1760, '2025 P3 Q19 twin: two kinds of efficiency before and after entry'), 'AQA 2025 P3 MCQ 19', 'Firms in a perfectly competitive market make supernormal profit in the short run. New firms then enter until profit is normal. There are no externalities. Which statement about the firms is correct?', 'They are allocatively efficient in both periods, but productively efficient only in the long run', ['They are allocatively and productively efficient in both periods', 'They are allocatively efficient only in the long run, but productively efficient in both periods', 'They are neither allocatively nor productively efficient in the short run', 'They are productively efficient in the short run but not in the long run'],
         'A price taker always produces where price equals marginal cost, so allocative efficiency holds in both periods. In the short run with a high price it produces beyond the lowest point of average cost. Entry pushes the price down to that lowest point.')
    t = tab(['Boxes a day', '1', '2', '3', '4', '5'], ['Marg. cost (£)', '9', '7', '10', '14', '19'])
    T.num(PC, (1690, 'profit-maximising output and the profit itself from marginal costs'), 'AQA 2025 P3 MCQ 08 (shape)', 'A small farm in perfect competition can sell each box of herbs for £14. Its fixed costs are £8 a day. The table shows its marginal costs.\n\n' + t + '\n\nWhat is the highest profit that it can make in a day?', 8, [16, 3, 56, 14], lambda v: money(v, 0),
          'It produces as long as marginal cost is not above £14: 4 boxes (the fourth adds nothing to profit, so 3 is just as good). Revenue is £56 and variable cost 9 + 7 + 10 + 14 = £40. After fixed costs of £8 the profit is £8. Forgetting the fixed costs gives £16, and making 5 boxes gives £3.')
    T.mc(PC, (1640, 'yardstick use of the model'), 'Spec 4.1.5.3 (MCQ shape)', 'Very few real markets are perfectly competitive. Why do economists still use the model?', 'It is a standard against which real markets can be compared', ['It explains why firms advertise', 'It is the only model in which firms maximise profit', 'It proves that governments should never intervene', 'It shows how firms with market power behave'],
         'The model shows the conditions under which markets are efficient. Comparing a real market with it shows where and why the result differs, for example because of barriers or poor information. The model leaves out variety, scale and new ideas, so the standard should be used with care.')
    T.mc(PC, (1670, 'dynamic weakness of the model'), 'Nov 2021 P1 Q10 (MCQ shape)', 'Why might there be little innovation in perfect competition?', 'New ideas can be copied at once, so they bring no lasting profit', ['Consumers do not know that new products exist', 'Firms are prevented by law from using new methods', 'Firms make large supernormal profits in the long run', 'The government owns all new ideas'],
         'Perfect information means that rivals can use a better method the next day. A firm that paid for the research would have higher costs than those that copied it. Patents deal with this by giving a temporary monopoly.')
    T.num(PC, (1920, 'number of firms from the long-run zero-profit condition, before and after a change in demand'), 'AQA 2023 P3 MCQ 08 (shape)', 'In a perfectly competitive industry the lowest average cost of each firm is £20, at an output of 100 units a day. Market demand is Q = 50 000 − 1 500P, where P is the price in pounds. Then demand becomes 25% greater at every price.\n\nHow many more firms will there be in the long run?', 50, [200, 250, 25, 63], lambda v: num(v),
          'In the long run the price must equal the lowest average cost, £20, both before and after. Demand is at first 50 000 − 30 000 = 20 000 units, which needs 200 firms. It rises to 25 000 units, which needs 250. So 50 more enter. The price rises for a time, and this is what attracts them, but it comes back to £20.')

    # =============================== MONOPOLY ===============================
    T.mc(MP, (1570, 'pure monopoly and monopoly power'), 'AQA 2022 P3 MCQ 09 (shape)', 'A pure monopoly is a market in which', 'there is only one firm', ['all firms charge the same price', 'one firm has at least 25% of sales', 'one firm makes supernormal profit', 'two firms share all the sales'],
         'In the UK a firm with 25% or more of a market may be investigated as a monopoly, and many firms have some monopoly power. A pure monopoly has the whole market. Whether it makes supernormal profit depends on its costs and on demand.')
    T.mc(MP, (1580, 'source of monopoly power'), 'AQA 2018 P1 Q03 (MCQ shape)', 'Which one of the following is most likely to give a firm monopoly power?', 'It owns the only source of a mineral', ['Customers can easily change to another firm', 'It has the same costs as other firms', 'It sells a product with many close substitutes', 'New firms can enter at low cost'],
         'Control of a vital resource keeps others out. Patents, high sunk costs, large economies of scale and strong brands do the same. Close substitutes and easy entry take power away from a firm.')
    fm = Firm(34, 0.012, 58, 88, 0.62); q = fm.best(); P, C = fm.ar(q), fm.ac(q)
    f = draw(fm, 'Cost and revenue diagram of a monopoly: MC cuts MR at output Q; price P on AR and average cost C at that output', guides=[(q, P, 'Q', 'P'), (q, C, 'Q', 'C')])
    T.mc(MP, (1700, 'reading profit on a monopoly diagram: AC and not MC sets the lower edge'), 'Nov 2021 P3 MCQ 21 (shape)', 'Figure 1 shows a monopoly that maximises its profit.\n\nWhich area shows its supernormal profit?', 'The rectangle between P and C, up to output Q', ['The rectangle below C, up to output Q', 'The rectangle below P, up to output Q', 'The triangle between AR and MR, up to output Q', 'The triangle between P and AR, up to output Q'],
         'Profit on each unit is price less average cost, P − C, and there are Q units. The rectangle below P is total revenue, and the one below C is total cost. The triangle above P is consumer surplus.', f)
    T.mc(MP, (1650, 'price or quantity but not both'), 'Spec 4.1.5.6 (MCQ shape)', 'Which statement about a monopoly is correct?', 'It can set its price, but demand then decides how much it sells', ['It can choose any price and any quantity that it likes', 'It always charges the highest price that anyone would pay', 'It faces a horizontal demand curve', 'It will make a profit whatever its costs'],
         'The monopoly faces the market demand curve, which slopes down. A higher price means fewer sales. If demand is weak or costs are high, even a monopoly may make a loss.')
    T.mc(MP, (1770, 'elasticity at the monopoly output: MR = MC > 0 implies elastic demand'), 'AQA 2023 P3 MCQ 14 (shape)', 'Why does a monopoly that maximises profit never produce where demand is price inelastic?', 'A higher price would then raise revenue and cut costs', ['A lower price would then raise both revenue and profit', 'Demand for the product of a monopoly is always perfectly elastic', 'Marginal cost would be negative at that output', 'The government would not allow it'],
         'If demand is inelastic, a higher price raises revenue. It also means that fewer units are made, so total cost falls and profit must rise. So the firm goes on raising the price until demand has become elastic. Put another way, MR is negative where demand is inelastic, and it cannot equal a positive MC.')
    T.mc(MP, (1610, 'natural monopoly'), 'AQA 2025 P1 context 2 (MCQ shape)', 'Why is it often cheaper for one firm than for two to supply electricity cables to a city?', 'Most of the cost is fixed, so average cost falls as more homes are supplied', ['Average cost rises quickly as more homes are supplied', 'Electricity is a public good', 'The firm can charge a different price in each street', 'Two firms would have to agree on a price'],
         'Two sets of cables would double the fixed cost without supplying any more electricity. This is a natural monopoly. Competition among the firms that sell the electricity is still possible if they all use the same cables.')
    T.mc(MP, (1640, 'patents as a deliberate monopoly'), 'Nov 2021 P1 Q10 (MCQ shape)', 'A patent gives a drug company a monopoly for a number of years. What is the main argument for this?', 'Without it, there would be too little reason to pay for research', ['It allows other firms to copy the drug at once', 'It makes certain that the drug is cheap', 'It makes the market perfectly competitive', 'It removes the risk that research fails'],
         'Finding a drug may cost billions, while making a copy costs little. If rivals could copy it at once, the price would fall to the cost of production, and the research would never be paid for. Patients pay more for some years in return for drugs that might not exist otherwise.')
    t = tab(['Price (£)', '10', '9', '8', '7', '6', '5'], ['Quantity', '1', '2', '3', '4', '5', '6'])
    T.num(MP, (1700, 'monopoly output from a demand table: MR has to be built'), 'AQA 2023 P3 MCQ 14 (shape)', 'The table shows the demand for a monopolist\'s product. Each unit costs £3 to make, and there are no fixed costs.\n\n' + t + '\n\nWhich price gives the highest profit?', 7, [10, 8, 6, 5], lambda v: money(v, 0),
          'Profits are 7 × 1 = £7, 6 × 2 = £12, 5 × 3 = £15, 4 × 4 = £16, 3 × 5 = £15 and 2 × 6 = £12. The best price is £7. Total revenue is £10, £18, £24, £28, £30 and £30, so the fourth unit adds £4, more than its cost of £3, and the fifth adds only £2.')
    T.mc(MP, (1690, 'economies of scale against market power'), 'AQA 2022 P3 MCQ 19 (shape)', 'In which case could consumers pay a lower price in a monopoly than in perfect competition?', 'The monopoly has much lower costs because of economies of scale', ['The monopoly faces no threat from new firms', 'The monopoly has the same costs as small firms would have', 'The monopoly makes large supernormal profits', 'The product has no close substitutes'],
         'With the same costs a monopoly restricts output and charges more. But if one large firm can produce each unit for much less than many small ones, its profit-maximising price may be below their lowest average cost. Whether this is so depends on the size of the saving.')
    T.mc(MP, (1770, 'a lump-sum tax is a fixed cost and does not change MC = MR: a trap for students who move every curve'), 'Nov 2021 P3 MCQ 21 (shape)', 'A profit-maximising monopoly makes £50 million of supernormal profit a year. The government makes it pay a fixed licence fee of £20 million a year. What happens to its price and output?', 'Neither changes', ['The price does not change and output falls', 'The price falls and output rises', 'The price rises and output falls', 'The price rises and output does not change'],
         'The fee is the same whatever the firm produces, so marginal cost and marginal revenue do not change. The best output and price are the same as before, and only profit is lower. A tax on each unit would have raised marginal cost, and with it the price.')
    T.num(MP, (1950, 'pass-through of a cost rise by a monopolist: MR has twice the slope of demand, so only half is passed on'), 'Nov 2021 P3 MCQ 21 (shape)', 'The demand for a monopolist\'s product is P = 100 − 2Q, so its marginal revenue is 100 − 4Q. Marginal cost is constant at £20 and then rises to £30.\n\nBy how much does the profit-maximising price rise?', 5, [10, F(5, 2), 0, 15], lambda v: money(v, 0) if v == int(v) else money(v, 2),
          'At first 100 − 4Q = 20, so Q = 20 and P = 100 − 40 = £60. Then 100 − 4Q = 30, so Q = 17.5 and P = 100 − 35 = £65. The price rises by £5, only half of the rise in cost. In perfect competition with constant costs all of it would have been passed on.')

    # =============================== PRICE DISCRIMINATION ===============================
    T.mc(PD, (1560, '2022 P3 Q9 twin: 98.7% right'), 'AQA 2022 P3 MCQ 09', 'A cinema charges students less than other adults for the same film at the same time. This is an example of', 'price discrimination', ['a price war', 'collusion', 'limit pricing', 'price leadership'],
         'Price discrimination means charging different customers different prices for the same product, when the difference does not come from costs. A seat costs the cinema the same whoever sits in it. This was the easiest question on the 2022 paper.')
    T.mc(PD, (1610, 'conditions'), 'AQA 2024 P1 Q12 (MCQ shape)', 'Which condition is necessary for price discrimination?', 'Customers who pay less cannot sell to those who pay more', ['All customers have the same elasticity of demand', 'The firm has many rivals selling the same product', 'The firm must be the only one in the market', 'The product costs more to supply to some customers'],
         'If resale were easy, those with the low price would sell to the others, and the high price could not last. The firm also needs some power over price and groups with different elasticities. It does not have to be a pure monopoly: cinemas and airlines have rivals.')
    T.mc(PD, (1650, 'cost differences are not discrimination'), 'AQA 2022 P3 MCQ 09 (shape)', 'Which one of the following is not price discrimination?', 'A firm charges more to deliver to an island because the ferry is dear', ['A museum charges tourists more than residents', 'A railway sells the same seat for less to pensioners', 'A software firm charges schools less than banks for the same program', 'An airline charges more to people who book at the last moment'],
         'The higher price for the island reflects a higher cost of supply. In the other cases the cost is the same, or nearly so, and the price depends on what each group is willing to pay.')
    T.mc(PD, (1640, 'which group pays more'), 'AQA 2025 P3 MCQ 20 (shape)', 'A railway charges more to people who travel to work at 8 am than to people who travel at 11 am. Why does this raise its profit?', 'The early travellers have less elastic demand', ['The early travellers have more elastic demand', 'The early travellers have more substitutes', 'The later travellers cost more to carry', 'The later travellers have no other way to spend their time'],
         'People who have to be at work have little choice, so a higher price loses few of them. Those who travel for pleasure may stay at home, so a lower price attracts many. Peak trains may also cost more to run, and that part of the difference is not discrimination.')
    T.mc(PD, (1740, '2025 P3 Q20 twin: winners and losers in surplus'), 'AQA 2025 P3 MCQ 20', 'A coach firm that charged everyone £12 now charges £16 at peak times and £8 at other times. What is the most likely effect on consumer surplus?', 'It falls for peak travellers and rises for off-peak travellers', ['It falls for both groups', 'It rises for both groups', 'It rises for peak travellers and falls for off-peak travellers', 'It does not change for either group'],
         'Peak travellers pay £4 more, and some give up the journey. Off-peak travellers pay £4 less, and people who would not have paid £12 now travel. The firm\'s profit rises. Whether consumers as a whole gain depends on the size of the two groups and on their elasticities.')
    T.mc(PD, (1650, 'a benefit that weak answers missed in Nov 2020'), 'Nov 2020 P1 Q14 (MCQ shape)', 'How may price discrimination benefit some consumers?', 'People with low incomes can buy what they could not afford at a single price', ['All customers pay a price equal to marginal cost', 'Firms lose their supernormal profits', 'Nobody pays more than under a single price', 'Those with inelastic demand pay less'],
         'A lower price for students or pensioners brings in people who would have gone without. The extra revenue may also keep a service running, such as a village bus. Those with inelastic demand usually pay more. The 2020 report said that weak answers did not know the benefits.')
    T.mc(PD, (1680, 'loyalty penalty'), 'AQA 2024 P1 Q12 (MCQ shape)', 'An insurance firm offers low prices to new customers and raises them each year for those who stay. Which customers pay the most?', 'Those who do not compare prices', ['Those who change firm every year', 'Those who have the most accidents', 'Those who use price comparison websites', 'Those with the most elastic demand'],
         'Customers who never look elsewhere have inelastic demand, so the firm can raise the price without losing them. They are often older or less able to use the internet. The UK banned this practice in home and car insurance in 2022.')
    T.mc(PD, (1700, 'perfect price discrimination: surplus goes to the seller but output rises'), 'Spec 4.1.5.7 (MCQ shape)', 'Using data on its customers, a firm manages to charge each of them the most that they would pay. Compared with a single monopoly price, what happens?', 'Output rises, and consumer surplus falls to zero', ['Output falls, and consumer surplus falls to zero', 'Output falls, and consumer surplus rises', 'Output does not change, and producer surplus falls', 'Output rises, and consumer surplus rises'],
         'The firm sells to everyone who will pay at least the marginal cost, since a lower price for one customer no longer lowers the price for the others. So the deadweight loss disappears. But the whole gain goes to the firm: more efficient, and perhaps less fair.')
    T.num(PD, (1690, 'gain from two prices over the best single price'), 'AQA 2024 P1 Q12 (MCQ shape)', 'A museum can sell 300 tickets a day to adults, who will pay up to £12 each, and 200 to students, who will pay up to £7. Each visitor costs the museum £2.\n\nHow much more profit can it make each day with two prices than with the best single price?', 1000, [1500, 4000, 500, 1400], lambda v: money(v, 0),
          'Single price of £12: 300 × 10 = £3 000. Single price of £7: 500 × 5 = £2 500. So the best single price is £12, and students stay away. With two prices profit is 3 000 + 200 × 5 = £4 000, which is £1 000 more. Here adults lose nothing and students gain entry.')
    T.mc(PD, (1620, 'why resale matters by type of product'), 'AQA 2024 P1 Q12 (MCQ shape)', 'For which product is price discrimination between children and adults easiest?', 'Haircuts', ['Bananas', 'Bottled water', 'Headphones', 'Stamps'],
         'A haircut cannot be sold on: the person who pays is the person who receives it. A child could buy cheap bananas, water or stamps for a parent. This is why services such as travel, cinemas and health care use such prices more than shops do.')
    T.num(PD, (1950, 'three groups with a limit on capacity: the best single price must be found by trial, and the cheapest group is only partly served'), 'AQA 2024 P1 Q12 (MCQ shape)', 'A boat has 150 seats. Each passenger costs £4. Each day 60 tourists would pay up to £30, 80 local people up to £18 and 90 students up to £10.\n\nHow much more profit can the owner make each day with a different price for each group than with the best single price?', 780, [1180, 1400, 1260, 2740], lambda v: money(v, 0),
          'With three prices the owner fills the boat from the top: 60 × 26 + 80 × 14 + 10 × 6 = 1 560 + 1 120 + 60 = £2 740. Single prices: £30 gives 60 × 26 = £1 560; £18 gives 140 × 14 = £1 960; £10 gives 150 × 6 = £900. The best is £1 960, so the gain is £780. Selling to all 90 students is impossible, as only 10 seats are left.')

    # =============================== SURPLUS ===============================
    T.mc(CS, (1560, 'consumer surplus: definition'), 'AQA 2024 P1 Q11 (MCQ shape)', 'Consumer surplus is the difference between', 'what consumers are willing to pay and what they pay', ['quantity supplied and quantity demanded', 'the income of consumers and their spending', 'the price and the marginal cost of a good', 'the price now and the price last year'],
         'Someone who would have paid £10 for a book and gets it for £6 has a surplus of £4. On a diagram it is the area below the demand curve and above the price. An excess of quantity supplied is a surplus of another kind.')
    T.num(CS, (1600, 'consumer surplus from individual values'), 'AQA 2024 P1 Q11 (MCQ shape)', 'Five people would pay at most £20, £16, £13, £9 and £5 for a ticket. The price is £11.\n\nWhat is the total consumer surplus?', 16, [8, 49, 63, 18, 27], lambda v: money(v, 0),
          'Three people buy a ticket. Their surpluses are 9 + 5 + 2 = £16. The other two value it at less than £11 and do not buy, so they neither gain nor lose. The £49 is what the three would have paid in all.')
    T.mc(CS, (1590, 'producer surplus'), 'AQA 2024 P1 Q11 (MCQ shape)', 'On a supply and demand diagram, where is producer surplus?', 'Above the supply curve and below the price', ['Above the demand curve and below the price', 'Below the demand curve and above the price', 'Below the supply curve and above the quantity axis', 'To the right of the equilibrium quantity'],
         'It is the difference between what producers receive and the least that they would have accepted. The area below the demand curve and above the price is consumer surplus. In 2024 many students could not explain either of them.')
    f = mono('Monopoly diagram with constant MC = AC: competitive price P2 and quantity Q2, monopoly price P1 and quantity Q1; areas A (above P1), B (rectangle between P1 and P2 up to Q1) and C (triangle between Q1 and Q2)')
    T.mc(CS, (1690, '2022 P3 Q19 twin'), 'AQA 2022 P3 MCQ 19', 'Figure 1 shows an industry that is competitive at first, with price P₂. It then becomes a monopoly that charges P₁.\n\nWhich area is the deadweight loss?', 'C', ['A', 'B', 'B + C'],
         'Units between Q₁ and Q₂ are worth more to consumers than they cost to make, but the monopoly does not produce them. Their surplus, area C, goes to nobody. Area B is not lost: it moves from consumers to the firm.', f)
    T.mc(CS, (1750, '2024 P1 Q11: transfer against loss, the point that gave the lowest 15-mark mean'), 'AQA 2024 P1 Q11 (MCQ shape)', 'Figure 1 shows an industry that is competitive at first, with price P₂. It then becomes a monopoly that charges P₁.\n\nWhat happens to consumer surplus?', 'It falls by B + C, and B becomes profit for the firm', ['It falls by A, and A becomes profit for the firm', 'It falls by B, and C becomes profit for the firm', 'It falls by B + C, and all of this becomes profit for the firm', 'It rises by A, because fewer units are sold'],
         'At P₂ consumer surplus is A + B + C. At P₁ only A is left. B is the higher price paid on the Q₁ units that are still sold, so it is a transfer to the firm. C disappears, because those units are no longer made.', f)
    T.num(CS, (1660, 'area of a triangle'), 'AQA 2024 P1 Q11 (MCQ shape)', 'Demand for a product is a straight line. Nobody would buy at £50 or more, and 200 units are sold at a price of £30.\n\nWhat is consumer surplus?', 2000, [4000, 6000, 10000, 5000, 1000], lambda v: money(v, 0),
          'It is the triangle between the demand curve and the price: ½ × 200 × (50 − 30) = £2 000. Forgetting the half gives £4 000, and 200 × 30 = £6 000 is what consumers spend.')
    T.mc(CS, (1620, 'effect of a price fall on surplus'), 'Nov 2021 P3 MCQ 09 (shape)', 'New firms enter a market and the price falls. Why does consumer surplus rise?', 'Existing buyers pay less, and new buyers come in', ['Existing buyers are willing to pay more than before', 'Producers give their profits to consumers', 'The demand curve shifts to the left', 'The supply curve becomes vertical'],
         'There are two gains. People who bought before keep the difference in price, and people who thought the old price too high now buy as well. What anyone is willing to pay has not changed.')
    T.mc(CS, (1660, 'welfare neutral transfer and value judgement'), 'AQA 2024 P1 Q11 (MCQ shape)', 'A monopoly raises its price, and £3 million moves from consumers to the owners of the firm. Why do economists say that this part is not a deadweight loss?', 'The owners gain what the consumers lose', ['Consumers do not notice the change', 'Output does not affect welfare', 'The money is paid in tax to the government', 'The owners always deserve the money'],
         'Total surplus does not change when money only changes hands. The loss comes from the sales that no longer take place. Whether the transfer is fair is another question: it is a value judgement, and it depends on who the owners and the customers are.')
    T.mc(CS, (1650, 'who gains when an industry becomes more concentrated'), 'AQA 2024 P1 Q11 (MCQ shape)', 'A market changes from perfect competition to a few large firms with the same costs. What is the most likely effect on surplus?', 'Consumer surplus falls and producer surplus rises', ['Both consumer and producer surplus fall', 'Both consumer and producer surplus rise', 'Consumer surplus rises and producer surplus falls', 'Neither changes, because costs are the same'],
         'Firms with market power restrict output and charge more. Consumers lose more than producers gain, so total welfare is lower. If the large firms had lower costs, the result could be different.')
    T.mc(CS, (1670, 'a tax or subsidy and surplus: free bus idea of Nov 2021 P3 Q9'), 'Nov 2021 P3 MCQ 09 (shape)', 'A city makes its museums free. Before this the price was £5. What happens to the surplus of someone who would have paid £3 for a visit?', 'It rises from zero to £3', ['It does not change', 'It rises from £2 to £5', 'It rises from zero to £5', 'It rises from £3 to £5'],
         'At £5 this person did not go, so their surplus was zero. Now they go, and get something that is worth £3 to them for nothing. Someone who would have paid £9 gains the whole £5. The cost to taxpayers has to be set against these gains.')
    T.num(CS, (1960, 'total welfare under two structures with different costs: two triangles, a rectangle and a comparison; the examiners\' weakest area made numerical'), 'AQA 2024 P1 Q11 (MCQ shape)', 'Demand for a product is P = 80 − Q (£, thousand units). In perfect competition its marginal cost is constant at £20. A merger creates a monopoly with economies of scale, whose marginal cost is £16 and whose marginal revenue is 80 − 2Q.\n\nHow does the merger change the sum of consumer and producer surplus?', -264, [-450, -512, 264, -1288, 0], lambda v: 'It does not change' if v == 0 else ('It falls by £%s 000' if v < 0 else 'It rises by £%s 000') % num(abs(v)),
          'Competition: P = 20 and Q = 60, so consumer surplus is ½ × 60 × 60 = 1 800, and there is no producer surplus. Monopoly: 80 − 2Q = 16, so Q = 32 and P = 48. Consumer surplus is ½ × 32 × 32 = 512 and producer surplus 32 × 32 = 1 024, in total 1 536. The change is −264, or £264 000. The lower cost makes the loss smaller than the 450 that a monopoly with the old cost would cause, but does not remove it.')

    # =============================== EXTRACT A PAIRS ===============================
    y = list(range(2018, 2026))
    f = chart('Market price of blueberries and average cost of a typical farm in one country, 2018 to 2025 (£ a kilo)', y, [('Market price', [F(x, 100) for x in (680, 710, 640, 590, 530, 500, 490, 495)]), ('Average cost', [F(x, 100) for x in (510, 512, 508, 506, 502, 498, 494, 492)])], '£ a kilo', ymin=4, fmt_=lambda v: '%.2f' % v, show=[(0, 1)])
    T.pair(PC, (1720, '01 % change; 02 entry competing away profit, from three series'), 'AQA 2023 P3 MCQ 08 (Extract A shape)', 'The blue gold rush',
           [table('Table 1: Blueberry farms in the same country', ['Year', 'Farms', 'Output (tonnes)', 'Largest farm (% of sales)'], [['2018', 140, 2100, '2.1'], ['2025', 390, 7300, '1.4']])], f,
           'Using the data in Extract A (Figure 1), calculate the percentage change in the market price between 2018 and 2025. Give your answer to one decimal place.',
           calc2(chg(F(680), F(495)), '(4.95 − 6.80) ÷ 6.80 × 100 = %s%%' % fmt(pct(F(680), F(495)), 2, True), 'the right method with a slip in rounding or no minus sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the market for blueberries behaved like a perfectly competitive market.',
           ['In perfect competition many small price takers sell the same product, and entry is free, so supernormal profit disappears in the long run',
            'Figure 1: in 2018 the price was £6.80 and average cost £5.10, a supernormal profit of £1.70 a kilo',
            'Table 1: the number of farms rose from 140 to 390 and output from 2 100 to 7 300 tonnes, so profit attracted entry',
            'Greater supply pushed the price down to £4.95 in 2025, almost equal to average cost (£4.92): normal profit',
            'No farm sold more than 2.1% of the total, so none could affect the price',
            'Good answers follow the chain from profit to entry to price, and note that real farms may differ in quality or information'])
    f = chart('Price of a medicine, 2017 to 2025 (£ a pack)', list(range(2017, 2026)), [('Price (£ a pack)', [F(x) for x in (94, 96, 98, 99, 41, 24, 17, 15, 14)])], '£ a pack', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, 3), (0, 5)])
    T.pair(MP, (1740, '01 total revenue in two years and a change: units; 02 effect of the end of a monopoly from price, quantity and entry'), 'Nov 2021 P1 Q03 (Extract A shape)', 'The day the patent ran out',
           [table('Table 1: The same medicine', ['Year', 'Firms', 'Packs sold (million)', 'Cost to make a pack', 'Research (£m)'], [['2020', 1, '3.3', '£6', 88], ['2025', 7, '7.1', '£6', 31]])], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate the change in total spending on the medicine between 2020 and 2025. Give your answer in £ million to one decimal place.',
           calc2('−£227.3 million', '2020: 99 × 3.3 = £326.7 million; 2025: 14 × 7.1 = £99.4 million; 99.4 − 326.7 = −227.3', 'one of the two totals right, or the right method with a slip or no unit'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the firm had monopoly power before the patent ended.',
           ['Monopoly power is the ability to charge a price above the competitive level because rivals are kept out',
            'Table 1: in 2020 there was only one firm. The patent stopped others from making the medicine',
            'Figure 1: the price was £99, while a pack cost £6 to make, so it was more than 16 times the cost',
            'After the patent ended the price fell to £24 by 2022 and to £14 by 2025, with seven firms',
            'Table 1: quantity more than doubled, from 3.3 to 7.1 million packs, so output had been held back',
            'Good answers note that the cost of research has to be covered as well, and that spending on it fell from £88 million to £31 million'])
    f = chart('Average price paid for the same hotel room by type of customer, 2025 (£ a night)', ['Business', 'Family', 'Student', 'Last minute'], [('Price', [F(x) for x in (164, 112, 78, 59)])], '£ a night', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(4)])
    T.pair(PD, (1720, '01 weighted mean price; 02 discrimination needs elasticity and equal cost, both in the data'), 'AQA 2024 P1 Q12 (data shape)', 'Room 214',
           [table('Table 1: The same hotel in 2025', ['Customer', 'Nights sold', 'Price elasticity of demand', 'Cost of a night to the hotel'], [['Business', 9000, '−1.2', '£31'], ['Family', 6000, '−1.4', '£31'], ['Student', 2000, '−1.7', '£31'], ['Last minute', 3000, '−2.1', '£31']])], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate the average price of a night for all customers. Give your answer to the nearest penny.',
           calc2(money(F(9000 * 164 + 6000 * 112 + 2000 * 78 + 3000 * 59, 20000), 2), '(9 000 × 164 + 6 000 × 112 + 2 000 × 78 + 3 000 × 59) ÷ 20 000 = 2 481 000 ÷ 20 000', 'the right method with one slip; £103.25 (the simple mean of the four prices) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the hotel practises price discrimination.',
           ['Price discrimination: different prices for the same product that are not due to differences in cost',
            'Figure 1: the same room costs a business customer £164 and a last-minute customer £59',
            'Table 1: a night costs the hotel £31 whoever stays, so costs do not explain the difference',
            'The price is highest where demand is least elastic (business −1.2) and lowest where it is most elastic (last minute −2.1)',
            'This raises profit: business customers stay although the price is high, and low prices fill rooms that would be empty',
            'Good answers link price with elasticity across several groups and note that a room cannot easily be resold'])
    f = chart('Monthly price of a gym and number of gym customers in one town, 2022 to 2025', ['2022', '2023', '2024', '2025'], [('Price (£)', [F(x) for x in (48, 50, 34, 30)]), ('Customers (hundred)', [F(x) for x in (21, 20, 28, 30)])], '£ or hundred', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(4)] + [(1, i) for i in range(4)])
    T.pair(CS, (1920, '01 the gain in consumer surplus as a trapezium: a rectangle and a triangle, the area that examiners say few can explain; 02 surplus and its two parts from data'), 'AQA 2024 P1 Q11 (data shape)', 'The second treadmill',
           [table('Table 1: Gyms in the same town', ['Year', 'Gyms', 'Cost of serving one customer a month', 'Profit of the first gym (£000 a month)'], [['2023', 1, '£22', 56], ['2025', 2, '£22', 11]])], f,
           'Using the data in Extract A (Figure 1), calculate the increase in monthly consumer surplus between 2023 and 2025. Assume that demand is a straight line that did not shift.',
           calc2('£50 000', 'gain of the 2 000 old customers: 2 000 × (50 − 30) = £40 000; gain of the 1 000 new customers: ½ × 1 000 × 20 = £10 000', 'one of the two parts right'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the entry of a second gym increased consumer surplus.',
           ['Consumer surplus is the difference between what consumers are willing to pay and what they pay',
            'Table 1: there was one gym in 2023 and two in 2025, so the first lost its monopoly',
            'Figure 1: the price fell from £50 to £30 a month, so each existing customer keeps £20 more',
            'The number of customers rose from 2 000 to 3 000: people who valued a gym at between £30 and £50 now gain too',
            'Part of the gain came from the first gym, whose profit fell from £56 000 to £11 000 a month: a transfer from producer to consumer',
            'Good answers separate the gain of old customers from that of new ones, and may note that the price is now closer to the cost of £22'])

    # =============================== NINE-MARKERS ===============================
    T.nine(PC, (1720, 'short run to long run in perfect competition: two linked diagrams'), 'Nov 2021 P1 Q09 (9-mark shape)', 'Everybody grows mushrooms',
           '''When a famous doctor told the nation to eat mushrooms, the price doubled in a week. Growers could not believe their luck. 'I paid off my house,' says one.
           Mushrooms need a dark room, some straw and six weeks. Within a year there were four hundred new growers, in cellars, old tunnels and a disused school. Shops buy from whoever is there, since one box is much like another. The price is now what it was before the doctor spoke, and the man with the house has gone back to mending cars.''',
           'Within a year there were four hundred new growers', 'With the help of a diagram, explain why supernormal profit does not last in perfect competition.',
           'market diagram (demand shifts right, then supply shifts right) beside the firm: price P1 above AC in the short run, then P2 at the lowest point of AC with normal profit',
           ['Perfect competition: many firms, the same product ([[one box is much like another]]), free entry, price takers',
            'Higher demand raises the market price ([[the price doubled in a week]]), so AR = MR rises for each firm',
            'Price is now above average cost: supernormal profit ([[I paid off my house]])',
            'Low barriers ([[a dark room, some straw and six weeks]]) and full information let new firms in',
            'Market supply shifts right, and the price falls (diagram)',
            'Entry stops when price equals the lowest average cost: normal profit ([[The price is now what it was before]])',
            'Some leave if the price falls too far ([[gone back to mending cars]])',
            'Good answers link the market diagram with that of the firm'])
    T.nine(MP, (1750, 'monopoly against competition with surplus areas: 2024 P1 Q11 in 9-mark form'), 'AQA 2024 P1 Q11 (9-mark shape)', 'One bridge, one ferry, one owner',
           '''Until last year the bridge at Calmouth and the ferry beside it belonged to different companies, and each did what it could to take cars from the other. A crossing cost £3. In March the owner of the bridge bought the ferry.
           It now costs £5.50 to cross by either. Nine thousand fewer cars go over the river each week, and a baker on the far side has closed his shop. The company says that its costs have not changed.''',
           'It now costs £5.50 to cross by either', 'With the help of a diagram, explain how a monopoly may reduce economic welfare.',
           'monopoly diagram: price rises from P2 (competitive) to P1 where MC = MR; quantity falls from Q2 to Q1; the transfer to the firm and the deadweight loss triangle are marked',
           ['A monopoly faces the market demand curve and maximises profit where MC = MR',
            'Price is higher ([[It now costs £5.50]]) and quantity lower ([[Nine thousand fewer cars]]) than with competition',
            'Consumer surplus falls: part is transferred to the firm as profit, part is lost',
            'The deadweight loss: crossings that people value at more than their cost no longer take place (diagram)',
            'Costs have not changed ([[its costs have not changed]]), so there is no gain from economies of scale to set against it',
            'Price is above marginal cost: allocative inefficiency',
            'Others are affected as well ([[a baker on the far side]])',
            'Good answers label the areas and explain what each one means'])
    T.nine(PD, (1780, 'price discrimination with a diagram, which the spec expects'), 'AQA 2024 P1 Q12 (9-mark shape)', 'Two prices for one mountain',
           '''The cable car to the top of Mount Isel costs visitors €48. People who live in the valley show a card and pay €9. The staff look closely at the photographs.
           'Tourists come once in their lives,' says the manager. 'They are not going to turn round at the bottom. My neighbours can walk up, or stay at home.' The company makes a profit in August that keeps the cabins running, half empty, all through November.''',
           'People who live in the valley show a card and pay €9', 'With the help of a diagram, explain how a firm may increase its profit by price discrimination.',
           'two demand diagrams with the same MC: a higher price where demand is inelastic (tourists) and a lower price where it is elastic (residents), each at MC = MR',
           ['Price discrimination: different prices for the same product that are not based on cost',
            'Conditions: power over price (only one cable car), groups that can be told apart ([[show a card]]), no resale ([[look closely at the photographs]])',
            'Tourists have inelastic demand ([[not going to turn round at the bottom]]): a high price loses few of them',
            'Residents have elastic demand, as they have substitutes ([[can walk up, or stay at home]]): a low price brings in many more',
            'In each market the firm produces where MC = MR (diagram), so prices differ',
            'A single price would either lose the residents or earn less from the tourists; total profit is higher with two',
            'Consumer surplus of tourists becomes profit',
            'The extra revenue may keep the service open ([[half empty, all through November]])'])

    # =============================== ESSAYS ===============================
    T.essay(PC, (1920, '15 is Nov 2021 Q09; 25 asks for a critical view of the model itself, which the spec requires and which few answers go beyond listing assumptions to give'), 'Nov 2021 P1 Q09–Q10 (shape)', ('09', '10'),
            'On a foreign exchange market thousands of banks trade the same currencies, every price can be seen at once, and a dollar is a dollar whoever sells it. It is about as close to perfect competition as the real world comes. Most of the things that people buy, from trainers to telephones, are sold in markets that look quite different.',
            'Explain how perfect competition should lead to outcomes that are both productively and allocatively efficient.',
            ['Assumptions: many buyers and sellers, identical products, perfect information, free entry and exit, no externalities',
             'Firms are price takers: AR = MR = P (diagram)',
             'Profit maximisation at MC = MR, so P = MC: allocative efficiency in the short and long run',
             'Supernormal profit attracts entry; supply shifts right and price falls',
             'Losses lead to exit',
             'Long run: price = lowest average cost: productive efficiency and normal profit (diagram)',
             'Firms with higher costs are driven out',
             'Consumers get the largest quantity at the lowest price that covers costs',
             'Good answers define both kinds of efficiency and show them on the diagram'],
            'Assess the view that the model of perfect competition is of little use to economists and governments.',
            ['What a model is for: to explain, to predict and to give a standard',
             'For the view: the assumptions are rarely met: products differ, information is poor, there are barriers and economies of scale',
             'It leaves out what matters in many markets: advertising, brands, strategy, innovation',
             'It may mislead: small firms are not always better; monopoly profit may pay for research; many firms may mean high costs',
             'It ignores externalities and how income is shared',
             'Against: some markets come close (currencies, wheat, online auctions), and its predictions hold: prices follow costs, profits attract entry',
             'A yardstick: deadweight loss of monopoly is measured against it (diagram)',
             'It guides policy: lower barriers, more information, action against cartels',
             'It shows what conditions a market needs to be efficient, and so where to look when it is not',
             'Other models are better for other questions: contestable markets for the threat of entry, oligopoly for strategy',
             'A theory may be useful although its assumptions are unrealistic, if it predicts well',
             'Evaluation: of little use as a description of most markets, but valuable as a standard and as a first step; dangerous if it is taken as a target in markets with large economies of scale',
             'An overall assessment of whether the model is of little use'],
            'The foreign exchange market is a common textbook example. Large banks do have some power in it.')
    T.essay(MP, (1880, '15 on sources of monopoly power; 25 on breaking up large firms, with a current UK case'), 'Nov 2021 P1 Q10 (shape)', ('11', '12'),
            'More than nine out of ten internet searches in the UK go through one company, Google. In October 2025 the UK\'s competition authority decided that the company had "strategic market status", which allows the authority to set rules for how it behaves. Searching costs users nothing. Advertisers, who pay for it, have few other places to go. Some people think that such companies should be broken up.',
            'Explain the main sources of monopoly power.',
            ['Monopoly power: ability to set price above the competitive level; depends on barriers to entry and on substitutes',
             'Economies of scale and natural monopoly: a new small firm has higher costs (diagram)',
             'Legal barriers: patents, licences, copyright',
             'Control of a scarce resource or of a network',
             'Network effects and data: each user makes the service better for others',
             'Brands and advertising: high sunk costs for entrants',
             'Mergers and takeovers of rivals',
             'Behaviour: limit pricing, exclusive contracts',
             'Good answers explain how each one keeps others out and use a diagram'],
            'Evaluate the view that governments should break up firms with strong monopoly power.',
            ['The case against monopoly: higher price, lower output, deadweight loss (diagram); less choice; less pressure to cut costs or improve quality',
             'For breaking up: goes to the cause and not the symptoms; competition returns; no need for constant supervision',
             'It ends power over linked markets, such as advertising and phones, and political influence',
             'Against: economies of scale and network effects may be lost: average cost rises, services become worse',
             'If the market tends to monopoly, one of the parts will soon dominate again',
             'Dynamic efficiency: supernormal profit pays for research; fear of being broken up may discourage success',
             'Break-ups are slow, costly and fought in court; technology may have changed by the end',
             'For a global company one country may not be able to do it',
             'Alternatives: rules on conduct (UK strategic market status), access to data and networks, blocking of mergers, price caps, fines',
             'Leave it alone: creative destruction has removed dominant firms before',
             'A free service: harm shows in quality, privacy and the price of advertising and not in the price to users',
             'Evaluation: break up only where the parts can stand alone and lighter rules have failed; for natural monopolies and networks regulation of access is better',
             'An overall assessment of whether firms with strong monopoly power should be broken up'],
            'Checked 23 Dec 2026: the CMA confirmed Google\'s strategic market status in general search in October 2025 (over 90% of UK searches) and has set its first conduct requirements since.')
    T.essay(PD, (1890, '15 on conditions; 25 moves the 2024 Q12 question to personal prices, where students have to apply theory to a case that they have not met'), 'AQA 2024 P1 Q12 (shape)', ('13', '14'),
            'Shops and airlines know a good deal about their customers: where they live, what they looked at yesterday and which telephone they use. In principle a computer could work out the most that each person would pay and show that price only to them. Surveys find that most people think this unfair, although few object to cheap tickets for students.',
            'Explain the conditions that are necessary for a firm to practise price discrimination successfully.',
            ['Define: different prices for the same product, not explained by costs',
             'Power over price: a price taker cannot do it; needs barriers or a differentiated product',
             'Different price elasticities of demand between groups (diagram with two markets)',
             'Ability to separate customers: age, time, place, data; at a cost below the gain',
             'No resale (arbitrage): services, tickets with names',
             'Higher price where demand is inelastic, lower where it is elastic; MC = MR in each',
             'Forms: each customer (data), quantity discounts, groups',
             'Examples: trains, cinemas, medicines in rich and poor countries',
             'Good answers explain why each condition is needed and what happens without it'],
            'Assess the view that governments should ban firms from charging personal prices based on customers\' data.',
            ['Personal prices come close to perfect price discrimination: consumer surplus may move to the firm (diagram)',
             'For a ban: loss of consumer surplus; higher supernormal profit',
             'Unfair: people who are in a hurry, ill or not good at comparing prices pay more',
             'Information: customers cannot tell what others pay, so they cannot compare; trust in markets falls',
             'Privacy: use of data without real consent',
             'Against: output may rise and the deadweight loss fall, as people with low incomes are offered lower prices',
             'Competition: if several firms do it, they may cut prices to win each other\'s customers',
             'A ban may mean one higher price for all, so poorer customers lose their discounts',
             'Hard to define and enforce: are student prices, coupons and loyalty cards allowed?',
             'Alternatives: a duty to tell customers that a price is personal; ban the use of sensitive data such as health; easier comparison; strong competition policy',
             'It depends on market power: in competitive markets the danger is small',
             'Evaluation: a full ban goes too far, since some discrimination helps poorer people; openness and limits on data in markets with little competition deal with the real harm',
             'An overall assessment of whether personal prices should be banned'],
            'The case in the stimulus is general. No figure is quoted.')

    # =============================== CONTEXTS ===============================
    f1 = chart('A heart medicine in Ostrava Bay: price and cost of production, 2015 to 2025 ($ a month)', list(range(2015, 2026)), [('Price', [F(x) for x in (310, 325, 345, 360, 390, 420, 455, 470, 495, 520, 540)]), ('Cost of production', [F(x) for x in (42, 41, 39, 36, 34, 32, 30, 29, 28, 27, 26)])], '$ a month', ymin=0, fmt_=lambda v: '%d' % v, half=True)
    f2 = chart('The company that makes the medicine: use of each $100 of sales, 2015 and 2025 ($)', ['Making it', 'Research', 'Marketing', 'Profit'], [('2015', [F(x) for x in (14, 31, 22, 33)]), ('2025', [F(x) for x in (5, 19, 29, 47)])], '$ of each $100', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, fig=2, show=[(0, 1), (0, 2), (1, 1), (1, 2)], half=True)
    T.context(MP, (1910, '02 has to use two figures against the firm\'s own argument; 04 is static loss against dynamic gain with real alternatives: the comparison that the 2023 P1 Q10 report found vague'), 'Nov 2021 P1 Q10 (context shape)', 'The price of a heartbeat', [f1, f2],
              ('Six hundred failures', ["The small white tablet has kept Edda Karlsen alive for nine years. It is made in a factory outside the city for less than a dollar a day, and it costs her insurance company eighteen, a price that is printed on every box. There is no other medicine that does the same thing. Nobody else may make it before 2031, because the company that discovered it has a patent.",
                                       "The company does not apologise. The tablet that worked, says its director of research, was number six hundred and eleven. The six hundred and ten before it cost money too, and some of them had seemed very promising for ten years. 'You are not paying for the tablet in your hand,' he says. 'You are paying for all the others that we had to throw away, and for the next one.'",
                                       "Without a patent, he adds, a rival could read the formula on the packet and sell a copy within weeks. It would never have had to look for anything. No firm would then spend two billion dollars on a search that others could take for nothing. Before patents for medicines were introduced in Ostrava Bay, in 1974, not one new drug had been discovered in the country. Since then there have been thirty-four, and eleven of them are now used all over the world."]),
              ('Twenty years is a long time', ["Dr Amira Haddad, who treats heart patients at the public hospital, has heard the speech before. She agrees with the first half. What she cannot understand is why the price has gone up every year since the research was finished. 'The six hundred failures have been paid for several times over,' she says. Last year the company spent more on advertising to doctors than on its laboratories.",
                                              "One in seven of her patients takes the tablet every second day to make it last. She knows what the result will be, because she sees them again in the emergency room. When the patent on a similar drug ended in a neighbouring country, five firms began to make it and the price fell by 90% in three years. Sales doubled.",
                                              "The health ministry has three ideas. It could set a maximum price for medicines that have no rival. It could shorten patents from twenty years to twelve. Or it could offer a large prize for every important discovery, pay it at once and let anybody make the drug at cost. Each would lower the price of the tablet. What none of its advisers can say is which discoveries, in fifteen years' time, would then be missing."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in the price of the medicine between 2015 and 2025. Give your answer to one decimal place.',
              calc2(chg(310, 540), '(540 − 310) ÷ 310 × 100 = %s%%' % fmt(pct(F(310), F(540)), 2, True), 'the right method with a slip in rounding, or no % sign'),
              'Explain how the data in Extract A show that the higher price of the medicine cannot be explained by the costs of making it or of research.',
              ['In a competitive market a price would follow costs. A firm with monopoly power can raise the price above them',
               'Figure 1: the price rose from $310 to $540, while the cost of production fell from $42 to $26',
               'So the gap between price and production cost went from $268 to $514',
               'Figure 2: research fell from $31 to $19 of each $100 of sales, while profit rose from $33 to $47 and marketing from $22 to $29',
               'By 2025 the firm spent more on marketing than on research',
               'Good answers note that the share for research may fall while the amount rises, as sales are larger: 19% of a higher total may still be more money'],
              ('B', 'Nobody else may make it before 2031', 'With the help of a diagram, explain how a patent may allow a firm to make supernormal profit in the long run.'),
              ['Diagram: monopoly with MC = MR at Q, price P above average cost C; the profit area is shaded',
               'A patent is a legal barrier to entry ([[B:Nobody else may make it before 2031]])',
               'In a competitive market supernormal profit attracts new firms and the price falls; here they are kept out',
               'There is no close substitute ([[B:There is no other medicine]]), so demand is inelastic and the price can be far above cost',
               'Price $18 a day against a cost of less than a dollar ([[B:for less than a dollar a day]])',
               'The profit lasts as long as the patent does; when it ends, entry pushes the price down',
               'Research is a fixed cost that has to be covered from this gap ([[B:You are paying for all the others]])',
               'Good answers explain why entry does not remove the profit'],
              ('C', 'which discoveries, in fifteen years\' time, would then be missing', 'Using the data in the extracts and your knowledge of economics, evaluate the view that the high profits of a monopoly are a price worth paying for innovation.'),
              ['Context: price up 74% in ten years while production cost fell; profit $47 of each $100 of sales (Extract A)',
               'For: dynamic efficiency: without a patent others could copy at once ([[B:sell a copy within weeks]]), so nobody would pay for the search',
               'Profit is the reward for risk: most projects fail ([[B:The six hundred and ten before it]])',
               'After the patent ends, the drug is cheap for ever ([[C:the price fell by 90% in three years]])',
               'Evidence: no discoveries before patents ([[B:not one new drug]])',
               'Against: static loss: price far above marginal cost, deadweight loss (diagram); here it is measured in health ([[C:every second day to make it last]])',
               'The profit is larger than needed: research takes 19% of sales, less than marketing ([[C:more on advertising to doctors]])',
               'Not all innovation needs patents: universities, public money, being first',
               'Unfairness: those who are ill pay for research that benefits all in the future',
               'Alternatives: maximum price: helps now, may cut research; shorter patents: less profit and less time; prize: separates research from the price, but the state must judge the value and pay from taxes ([[C:a large prize]])',
               'Price discrimination between rich and poor countries or patients could reduce the loss',
               'In other industries, with short product lives or low research costs, the case for monopoly profit is much weaker',
               'Evaluation: some profit above the competitive level is needed for risky research, but not without limit: a cap on yearly increases or a shorter patent for drugs that have already paid for themselves would keep most of the incentive',
               'An overall assessment of whether monopoly profits are worth paying for innovation'],
              'Ostrava Bay and the medicine are illustrative.')

    f1 = chart('Dairy farms and average cost of a litre of milk by size of farm in Tellmark, 2025 (cents)', ['50 cows', '150 cows', '400 cows', '1 000 cows'], [('Average cost', [F(x) for x in (46, 38, 31, 27)])], 'Cents a litre', kind='bar', ymin=0, fmt_=lambda v: '%d' % v, show=[(0, i) for i in range(4)], half=True)
    f2 = chart('Farm price of milk in Tellmark, 2016 to 2025 (cents a litre)', list(range(2016, 2026)), [('Farm price', [F(x) for x in (44, 45, 43, 41, 40, 39, 42, 37, 35, 34)])], 'Cents a litre', ymin=0, fmt_=lambda v: '%d' % v, fig=2, show=[(0, 6)], half=True)
    T.context(PC, (1880, '02 needs a cost curve set against a price line; 04 sets the textbook ideal against economies of scale and buyer power'), 'Nov 2021 P1 Q09 with 2022 P1 Q08 (shape)', 'Eight thousand farms and a glass of milk', [f1, f2],
              ('Nobody asks Mr Lund', ["Every other morning a lorry stops at Peder Lund's gate and takes away three thousand litres of milk. It goes into the same tank as his neighbour's. Nobody asks him what he would like to be paid. The price is on a website at eight o'clock, and it is the same for the eight thousand farms in Tellmark. If he poured his milk into the river, nobody but the fish would notice.",
                                       "In textbooks this is how a good market works. No farm can charge more than the others. When the price was high, ten years ago, hundreds of people bought cows. When it fell, those with the highest costs gave up, and their land went to somebody who could do the job for less. Shoppers pay less for a litre of milk today than their parents did, after allowing for inflation.",
                                       "Mr Lund has a hundred and fifty cows and gets up at half past four. He has not made a profit since 2022. He would like to buy a machine that milks the cows by itself, but the bank wants to know what he will earn in three years' time, and he cannot tell them. A better kind of feed that he tried out was being used by the whole valley within a month. 'Good for the valley,' he says."]),
              ('Would bigger be better?', ["An investment company wants to build forty farms with four thousand cows each. They would supply half of Tellmark's milk at a cost that no family farm could match. The company has its own laboratory, which is working on a way to cut the gas that cows produce. It promises milk that is cheaper and greener, and jobs with a pension.",
                                         "Shoppers' groups are divided. A lower cost is not the same as a lower price, one of them warns. With eight thousand sellers nobody has to trust anyone. With three or four, it takes only one good lunch to put two cents on every litre. And if the family farms have gone by then, they will not come back, because cowsheds are expensive and people who can deliver a calf at midnight are not easy to find.",
                                         "There is another side to the market that the textbooks leave out. All the milk in Tellmark is bought by two dairies. Farmers believe that they get so little not because there are too many farms but because there are too few buyers. Some of them have formed a cooperative with nine hundred members to sell their milk together. The competition authority is looking into whether this is a fair answer to the dairies or simply a cartel in rubber boots."]),
              'Using the data in Extract A (Figure 2), calculate the percentage change in the farm price of milk between 2022 and 2025. Give your answer to one decimal place.',
              calc2(chg(42, 34), '(34 − 42) ÷ 42 × 100 = %s%%' % fmt(pct(F(42), F(34)), 2, True), 'the right method with a slip in rounding or no minus sign'),
              'Explain how the data in Extract A show that many small dairy farms are likely to leave the industry.',
              ['In perfect competition firms leave in the long run if the price is below their average cost',
               'Figure 2: the farm price fell from 44 cents in 2016 to 34 cents in 2025',
               'Figure 1: a farm with 50 cows has an average cost of 46 cents, so it loses 12 cents on each litre',
               'A farm with 150 cows (38 cents) also makes a loss, of 4 cents a litre, although in 2022 it made a profit when the price was 42 cents',
               'Farms with 400 cows (31 cents) or 1 000 (27 cents) still make a profit, because of economies of scale',
               'Good answers compare price with cost for each size, and note that some may stay for a time if the price covers variable costs'],
              ('B', 'it is the same for the eight thousand farms', 'With the help of a diagram, explain why a firm in perfect competition has no power over the price of its product.'),
              ['Diagram: market supply and demand set the price P; beside it the firm\'s horizontal demand curve AR = MR = P',
               'There are many sellers, and each has a tiny share ([[B:nobody but the fish would notice]])',
               'The product is identical ([[B:into the same tank as his neighbour\'s]]), so buyers do not care who supplies it',
               'Information is good: everyone knows the price ([[B:on a website at eight o\'clock]])',
               'If the farm asked for more, it would sell nothing; there is no reason to accept less',
               'So demand for one farm\'s milk is perfectly elastic, although market demand slopes down',
               'The farm can choose only its output, where MC = P',
               'Good answers link the market to the firm in the diagram'],
              ('C', 'A lower cost is not the same as a lower price', 'Using the data in the extracts and your knowledge of economics, evaluate the view that consumers gain more from an industry with many small firms than from one with a few large firms.'),
              ['Context: 8 000 farms, price down 23% since 2016; average cost of 46 cents with 50 cows and 27 cents with 1 000 (Extract A)',
               'For many small firms: price takers, price = MC, normal profit in the long run (diagram): allocative efficiency',
               'High-cost producers leave, and prices follow costs ([[B:somebody who could do the job for less]])',
               'No collusion is possible ([[C:nobody has to trust anyone]])',
               'Against: economies of scale: large farms produce for much less, so even with some market power the price may be lower',
               'Dynamic efficiency: profits and laboratories pay for research ([[C:its own laboratory]]), while small farms cannot invest or keep the gain ([[B:being used by the whole valley within a month]])',
               'Risk: a lower cost need not mean a lower price ([[C:put two cents on every litre]]); re-entry is hard ([[C:they will not come back]])',
               'Diagram: monopoly or oligopoly price against competitive price, with and without lower costs',
               'External costs and benefits: pollution from very large farms, greener methods, village life',
               'Power of buyers: two dairies may keep the saving, so the shop price may not fall ([[C:two dairies]])',
               'In between: farms with 400 cows have most of the saving, and there could still be hundreds of them',
               'It depends on contestability, on imports and on competition policy',
               'Evaluation: where economies of scale are large, consumers may gain more from fewer, larger firms, as long as there are enough of them and rules against collusion; an industry of very small farms is not the best that is possible',
               'An overall assessment of whether consumers gain more from many small firms'],
              'Tellmark is illustrative.')
