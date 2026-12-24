"""Financial markets and monetary policy (spec 4.2.4.1 to 4.2.4.4). No credit multiplier, no liquidity or capital ratio
calculations, and no detail of what each regulator does beyond its main role.

Real shapes: Nov 2021 P3 MCQ 7, 14 and 26, 2022 P3 MCQ 10, 11, 25 and 26, 2023 P3 MCQ 6, 18 and 29, 2025 P3 MCQ 17 and 18, and
the Paper 2 items on QE (2023), South Korea's base rate (Nov 2021), banks (Nov 2021 Q13) and transmission (2019 Q11 and Q12)."""
from topic import *

MA, BO, BK, MP, RG = ('Money and financial markets', 'Bonds and shares', 'Commercial and investment banks', 'Monetary policy', 'Regulation and financial stability')
bn = lambda v: '£%s billion' % (num(v) if v == int(v) else fmt(v, 1))
p2 = lambda v: fmt(v, 2) + '%'
p1 = lambda v: fmt(v, 1) + '%'
BR = [F(75, 100), F(10, 100), F(25, 100), F(350, 100), F(525, 100), F(475, 100), F(375, 100)]
CPI = [F(13, 10), F(6, 10), F(54, 10), F(105, 10), F(4), F(25, 10), F(34, 10)]
UR = [F(37, 10), F(53, 10), F(42, 10), F(39, 10), F(39, 10), F(44, 10), F(52, 10)]
Y7 = list(range(2019, 2026))

def register(B):
    T = Topic(B, 'Financial markets and monetary policy', 'fm')

    # =============================== MONEY AND MARKETS ===============================
    T.mc(MA, (1570, 'functions of money, basic recall'), 'Spec 4.2.4.1 (MCQ shape)', 'A shopkeeper puts a price of £4 on every loaf, so that customers can compare it with other shops. Which function of money does this show?', 'A measure of value',
         ['A medium of exchange', 'A method of deferred payment', 'A source of credit', 'A store of value'],
         'Prices in pounds let people compare the value of different things: money as a measure of value, or unit of account. It is a medium of exchange when the loaf is paid for, a store of value when it is saved, and a standard of deferred payment when a debt is agreed.')
    T.mc(MA, (1600, 'which characteristic fails, in an unfamiliar case'), 'Spec 4.2.4.1 (MCQ shape)', 'Islanders use rare shells as money. A storm washes millions of the same shells onto the beach, and prices in shells rise rapidly. Which characteristic of good money have the shells lost?', 'Limited in supply',
         ['Divisible', 'Durable', 'Easy to carry', 'Easy to recognise'],
         'Money keeps its value only if it is scarce. When anyone can pick it up from the beach, more of it chases the same goods and prices rise. The shells are still as hard, small and familiar as they were.')
    T.mc(MA, (1590, 'liquidity ordering: near to 2025 P3 Q18, below 30%, but only one idea'), '2022 P3 MCQ 26 (shape)', 'Which list puts assets in order from the most liquid to the least liquid?', 'Cash, savings account, shares, house',
         ['Cash, house, shares, savings account', 'House, shares, savings account, cash', 'Savings account, cash, house, shares', 'Shares, cash, savings account, house'],
         'Liquidity is how quickly and cheaply an asset can be turned into cash without losing value. Savings can be withdrawn in minutes or days, shares sold in a day but at an uncertain price, and a house takes months.')
    T.mc(MA, (1640, 'narrow and broad money, an untested distinction'), 'Spec 4.2.4.1 (MCQ shape)', 'Which one of the following is included in broad money but not in narrow money?', 'A savings account that needs 60 days\' notice',
         ['A £20 note in a purse', 'Coins in a shop\'s till', 'Money in a current account', 'Shares in a listed company'],
         'Narrow money is notes, coins and balances that can be spent at once. Broad money adds deposits that are less liquid, such as savings accounts with notice. Shares are financial assets but are not money, because they cannot be used to pay.')
    T.mc(MA, (1650, 'capital and money markets told apart, listed as untested in the spec map'), 'Spec 4.2.4.1 (MCQ shape)', 'A company needs £300 million for a factory that will take twenty years to pay for itself. In which market is it most likely to raise the money?', 'The capital market',
         ['The foreign exchange market', 'The labour market', 'The market for raw materials', 'The money market'],
         'The capital market provides medium-term and long-term finance through shares and bonds. The money market is for short-term loans, often for days or weeks. Borrowing for a month to build a factory would mean finding a new lender every month.')
    T.mc(MA, (1660, 'the money market from the user\'s side'), 'Spec 4.2.4.1 (MCQ shape)', 'A bank finds at the end of the day that it has £40 million less cash than it needs, and borrows it from another bank until tomorrow. This takes place in the', 'money market',
         ['bond market', 'capital market', 'foreign exchange market', 'stock market'],
         'The money market is where banks, firms and governments lend and borrow for short periods. It lets banks deal with daily gaps between payments in and out. The interest rate charged stays close to Bank Rate.')
    T.num(MA, (1690, '2022 P3 Q10 twin (19% right): MV = PQ with numbers in place of indices, so a step easier'), 'AQA 2022 P3 MCQ 10 (shape)', 'In an economy the money supply is £500 billion, and each pound is spent four times a year on average. Real output is 800 billion units a year.\n\nUsing MV = PQ, what is the average price level?', F(5, 2), [F(16, 10), F(64, 10), F(4, 10), 4, F(5, 8)], lambda v: '£%s' % fmt(v, 2),
          'MV = 500 × 4 = £2 000 billion, which is total spending. P = MV ÷ Q = 2 000 ÷ 800 = £2.50. If the money supply grew while V and Q stayed the same, the price level would rise in proportion.')
    pr = (F(108, 100) * F(98, 100) / F(102, 100) - 1) * 100
    T.num(MA, (1960, '2022 P3 Q10, 19% right, made one step harder: three changes, and dividing at the end'), 'AQA 2022 P3 MCQ 10', 'Over a year the money supply (M) rises by 8%, its velocity of circulation (V) falls by 2% and real output (Q) rises by 2%.\n\nUsing MV = PQ, by how much does the price level change? Give your answer to one decimal place.', pr, [4, 8, F(58, 10), F(79, 10), F(12)], p1,
          'As indices M = 108, V = 98 and Q = 102. P = (1.08 × 0.98) ÷ 1.02 = 1.0584 ÷ 1.02 = %s, a rise of %s%%. Adding and subtracting the percentages gives 4.0%%, a rough estimate. 5.8%% is the rise in total spending, before taking out the growth of output.' % (fmt(1 + pr / 100, 4), fmt(pr, 1)))
    T.mc(MA, (1720, 'why the money supply may grow without inflation: uses V, a common gap'), 'AQA 2022 P3 MCQ 10 (shape)', 'After the financial crisis the central bank of a country created a large amount of new money, but its rate of inflation hardly changed. Which one of the following best explains this?', 'Banks and households held the money and did not spend it',
         ['Real output fell while spending rose', 'The central bank also cut its interest rate', 'The money was created electronically and not printed', 'The velocity of circulation rose'],
         'In MV = PQ a rise in M raises prices only if it is spent. If banks and households hold on to it, V falls and total spending hardly changes. A rise in V, or a fall in output, would push prices up. Electronic money can be spent like any other.')
    T.mc(MA, (1610, 'role of financial markets'), 'AQA Nov 2021 P2 Q13 (MCQ shape)', 'Which one of the following is a main role of financial markets in an economy?', 'Moving funds from savers to those who want to borrow or invest',
         ['Deciding how much the government spends', 'Making sure that all firms can make a profit', 'Printing banknotes when firms are short of cash', 'Setting the prices of consumer goods'],
         'Some people have more income than they want to spend and others have good uses for it. Banks, bond markets and stock markets bring them together. They also let people pay, insure against risk and exchange currencies.')

    # =============================== BONDS AND SHARES ===============================
    T.num(BO, (1640, '2022 P3 Q25 twin'), 'AQA 2022 P3 MCQ 25', 'A government bond with no maturity date pays its owner £30 a year. It can be bought today for £750.\n\nWhat is its yield?', 4, [F(25, 1), 3, F(3, 10), F(75, 10), F(41, 10)], p1,
          'Yield = annual payment ÷ market price × 100 = 30 ÷ 750 × 100 = 4.0%. What the government was first paid for the bond does not matter to someone who buys it now.')
    T.num(BO, (1720, 'yield turned round to find a price after a change in market rates'), 'AQA 2022 P3 MCQ 25 (shape)', 'A bond with no maturity date was issued for £1 000 and pays £40 a year. Interest rates on similar bonds rise to 5%.\n\nWhat is the bond likely to sell for now?', 800, [1000, 1250, 960, 990, 950], lambda v: '£' + num(v),
          'Buyers will want the same 5% as they can get elsewhere, so 40 ÷ price = 0.05 and price = 40 ÷ 0.05 = £800. The payment is fixed, so the price has to do the adjusting. At £1 000 the bond would yield only 4%, and no one would buy it.')
    T.mc(BO, (1610, 'inverse relationship; confusion was reported'), 'AQA 2025 P3 MCQ 17 (shape)', 'The price of an existing government bond rises. What happens to its yield?', 'It falls, because the fixed payment is a smaller share of the price',
         ['It falls, because the government lowers the payment', 'It rises, because the bond is worth more', 'It rises, because the payment goes up with the price', 'It stays the same, because the payment is fixed'],
         'The coupon is fixed when the bond is issued. If someone pays more for the same yearly payment, they earn a lower percentage on their money. Bond prices and yields always move in opposite directions.')
    T.mc(BO, (1600, 'debt against equity, listed as untested in the spec map'), 'Spec 4.2.4.1 (MCQ shape)', 'A company raises money by selling new shares and not by issuing bonds. One result is that', 'the present owners will own a smaller part of the company',
         ['the company must pay the shareholders a fixed sum each year', 'the company must repay the shareholders on a fixed date', 'the company\'s yearly interest payments will rise', 'the shareholders will be paid before the bondholders if the company fails'],
         'Shares are equity: each new shareholder owns part of the company, with votes and a claim on future profits. Bonds are debt: interest must be paid and the loan repaid on a set date. If the company fails, lenders are paid first.')
    T.mc(BO, (1650, 'why a risky firm might prefer equity'), 'Spec 4.2.4.1 (MCQ shape)', 'Why might a new company with uncertain profits choose to raise money by selling shares and not by borrowing?', 'It need not pay dividends in years when it makes a loss',
         ['Dividends are always lower than interest payments', 'It keeps complete control of the company', 'Its shares must be bought back when profits recover', 'Shareholders cannot lose their money'],
         'Interest has to be paid whatever happens, so debt is dangerous for a firm whose income may dry up. Dividends can be cut or missed. In return shareholders share control, take the risk of losing their money and hope for a high return.')
    T.mc(BO, (1680, 'yield differences show risk: Nov 2021 P2 Q2'), 'Nov 2021 P2 Q02 (MCQ shape)', 'Ten-year government bonds yield 3% in Country X and 9% in Country Y. Both borrow in the same currency. What is the most likely reason for the difference?', 'Investors think that Country Y is more likely not to repay',
         ['Country X has a larger national debt', 'Country Y\'s bonds sell for higher prices', 'Country Y\'s central bank has bought more bonds', 'Investors expect higher growth in Country Y'],
         'With the same currency, inflation and exchange rate risks are similar, so the gap mostly pays for the risk of default. In 2012 Greek bonds yielded over 22% and British ones under 2%. High yields mean low prices, and buying by a central bank lowers yields.')
    T.mc(BO, (1660, 'who gains and loses when rates rise'), 'AQA 2025 P3 MCQ 17 (shape)', 'Interest rates rise sharply and are expected to stay high. Which one of the following groups is certain to be worse off as a direct result?', 'Investors who must sell long-term bonds that they already own',
         ['Investors who are about to buy new bonds', 'Pensioners with savings in bank accounts', 'Investors who hold their bonds until they mature', 'Savers with cash but no debts'],
         'New bonds now pay more, so old ones with lower payments can only be sold at a lower price. An investor who waits until maturity still gets back the full face value. New buyers and savers gain from the higher rates.')
    T.num(BO, (1730, 'total return on a bond: income plus a change in price'), 'AQA 2022 P3 MCQ 25 (shape)', 'An investor buys a bond for £900, receives one payment of £36 and then sells the bond for £882.\n\nWhat is the return over the year, as a percentage of the amount invested?', 2, [4, 6, -2, F(41, 10), F(20, 1)], p1,
          'Income of £36 less a fall in price of £18 gives a gain of £18, and 18 ÷ 900 × 100 = 2.0%. The yield when it was bought was 4.0%, but the fall in price took away half of that. Bonds are safe only for those who can wait until they mature.')
    T.num(BO, (1940, 'yield to a rounding: a perpetual priced at one yield then re-priced, loss as a percentage; two uses of 2022 P3 Q25 in reverse'), 'AQA 2022 P3 MCQ 25 (shape)', 'A bond with no maturity date pays £45 a year, and its yield is 3.6%. Fears about the government\'s debts then push its yield up to 5.0%.\n\nBy what percentage does the price of the bond fall?', 28, [F(14, 10), F(389, 10), 14, F(72, 1), F(39, 10)], p1,
          'Price at first: 45 ÷ 0.036 = £1 250. Price now: 45 ÷ 0.050 = £900. The fall is £350, and 350 ÷ 1 250 × 100 = 28.0%. The rise in the yield is 38.9%, or 1.4 percentage points, and neither is the change in the price. Long-dated bonds can lose a great deal of value when yields rise.')

    # =============================== BANKS ===============================
    T.mc(BK, (1570, 'functions of a commercial bank'), 'AQA Nov 2021 P2 Q13 (MCQ shape)', 'Which one of the following is mainly the work of an investment bank and not of a commercial bank?', 'Helping a company to sell its shares for the first time',
         ['Accepting deposits from households', 'Giving mortgages to house buyers', 'Providing current accounts for small firms', 'Transferring money to pay a customer\'s bills'],
         'Investment banks help firms to raise money on the capital market, advise on mergers and trade in shares, bonds and currencies. Commercial banks take deposits, lend and run the payments system. Some large banks do both.')
    T.mc(BK, (1650, 'Nov 2021 P3 Q7 twin: assets or liabilities'), 'Nov 2021 P3 MCQ 07', 'Which one of the following is a liability of a commercial bank?', 'Money that customers hold in current accounts',
         ['A mortgage given to a customer', 'Cash in its branches', 'Government bonds that it owns', 'Its balance at the central bank'],
         'A liability is something the bank owes. Customers can ask for their deposits back at any time, so deposits are liabilities. A mortgage is money owed to the bank, so it is an asset, as are cash, bonds and balances at the central bank.')
    T.num(BK, (1690, '2022 P3 Q26 twin: 18% right; here the choice of liquid assets is made in simpler numbers'), 'AQA 2022 P3 MCQ 26', 'The table shows a commercial bank\'s assets (£ billion).\n\n' + tab(['Asset', 'Cash', 'Central bank', 'Short bonds', 'Mortgages', 'Buildings'], ['£ billion', 6, 34, 25, 280, 5]) + '\n\n"Central bank" is the balance held at the central bank, and "Short bonds" are government bonds that mature within a month. What is the value of the bank\'s liquid assets?', 65, [6, 40, 70, 350, 59], bn,
          'Liquid assets are cash and anything that can be turned into cash quickly without loss: 6 + 34 + 25 = £65 billion. Mortgages will be repaid over many years, and buildings take a long time to sell.')
    T.mc(BK, (1700, '2025 P3 Q18 twin, less than 30% right'), 'AQA 2025 P3 MCQ 18', 'A commercial bank moves £10 billion from its balance at the central bank into long-term business loans. What is the most likely result?', 'More profit but less liquidity',
         ['Less profit and less liquidity', 'Less profit but more security', 'More profit and more liquidity', 'More security and more liquidity'],
         'Loans to firms earn a higher rate of interest than a balance at the central bank, so profits should rise. But the money cannot be called back quickly, and some of the loans may never be repaid, so liquidity and security fall. This conflict is at the centre of banking.')
    T.mc(BK, (1650, 'credit creation in words, no multiplier'), 'Spec 4.2.4.2 (MCQ shape)', 'A bank lends £20 000 to a customer who wants to buy a car. How does this affect the money supply?', 'It rises, because the loan creates a new deposit',
         ['It does not change, because the bank lends other people\'s deposits', 'It falls, because the customer now has a debt', 'It rises only if the central bank prints more notes', 'It rises only when the loan has been repaid'],
         'The bank adds £20 000 to the customer\'s account. That deposit is money and can be spent at once, while nobody else\'s deposit has gone down. When the loan is repaid the money disappears again. Most money in a modern economy is created this way.')
    T.mc(BK, (1680, 'limits to credit creation'), 'Spec 4.2.4.2 (MCQ shape)', 'Which one of the following is most likely to reduce the amount of credit that commercial banks create?', 'Fewer customers whom the banks trust to repay',
         ['A cut in Bank Rate', 'A fall in the amount of capital that banks must hold', 'A rise in house prices', 'More confidence among firms'],
         'Banks can create deposits only by making loans, so they need borrowers who want to borrow and who seem able to repay. In a recession both are scarce. The other changes make lending more attractive, safer or easier.')
    T.mc(BK, (1620, 'how a bank makes its profit'), 'AQA Nov 2021 P2 Q13 (MCQ shape)', 'A commercial bank makes most of its profit by', 'charging more interest on loans than it pays on deposits',
         ['buying shares in the firms to which it lends', 'charging customers to pay in cash', 'keeping a large balance at the central bank', 'receiving a grant from the government'],
         'The gap between the two rates is called the spread. It pays for branches, staff and loans that go wrong. This is why a bank would like to lend as much as it can, and why it is tempted to hold too little in liquid form.')
    T.mc(BK, (1740, 'maturity mismatch: knowledge of balance sheets put to use'), 'Nov 2021 P3 MCQ 07 (shape)', 'A small bank lends for 25 years at fixed rates and is financed by deposits that can be withdrawn at any time. Bank Rate rises by three percentage points. Why might its profits fall?', 'It must pay savers more, but its income from old loans stays the same',
         ['Borrowers with fixed rates will repay their loans early', 'Its deposits lose value when interest rates rise', 'Savers will accept lower rates to keep their money safe', 'The central bank will charge it more for its old loans'],
         'If the bank does not raise its savings rates, savers will move to one that does. Its loans were agreed at the old, low rates. Borrowers with cheap fixed loans will hold on to them for as long as they can. Lending long and borrowing short is profitable but risky.')
    T.num(BK, (1930, 'interest margin on two sides of a balance sheet, before and after a rate change; the 2022 P3 Q26 data skill (18%) with a calculation added'), 'AQA 2022 P3 MCQ 26 (shape)', 'A bank has £200 billion of loans, half at a fixed rate of 3% and half at a rate that moves with Bank Rate and is now 5%. It pays 2% on £180 billion of deposits. Bank Rate rises by 1 percentage point. The bank passes all of it on to depositors.\n\nBy how much does its yearly net interest income change?', F(-8, 10), [F(2, 10), 1, F(-18, 10), F(-28, 10), F(36, 10)], lambda v: ('+' if v > 0 else '−') + '£%s billion' % fmt(abs(v), 1),
          'Only half the loans pay more: £100 billion × 1% = +£1.0 billion. All the deposits cost more: £180 billion × 1% = £1.8 billion. The change is 1.0 − 1.8 = −£0.8 billion, from £4.4 billion to £3.6 billion. Assuming that every loan pays more gives +£0.2 billion.')

    # =============================== MONETARY POLICY ===============================
    T.mc(MP, (1560, 'the MPC and its target'), 'AQA 2023 P3 MCQ 06 (shape)', 'Who sets Bank Rate in the UK, and who sets the target for inflation?', 'The Monetary Policy Committee sets Bank Rate; the government sets the target',
         ['The government sets both', 'The government sets Bank Rate; the Monetary Policy Committee sets the target', 'The Monetary Policy Committee sets both', 'The Office for Budget Responsibility sets both'],
         'The government sets a target of 2% for the CPI. The Bank of England\'s Monetary Policy Committee has been free to decide since 1997 how to meet it. The OBR makes forecasts for the public finances.')
    T.mc(MP, (1590, 'links from Bank Rate to demand'), 'Nov 2021 P3 MCQ 14 (shape)', 'A rise in Bank Rate is likely to reduce aggregate demand because it', 'raises the cost of borrowing for households and firms',
         ['lowers the exchange rate and makes imports dearer', 'lowers the reward for saving', 'raises the income of people with mortgages', 'raises the price of shares and houses'],
         'Dearer loans discourage spending on cars, homes and machines, and people with variable mortgages have less left to spend. Saving becomes more attractive, asset prices tend to fall, and the exchange rate tends to rise.')
    T.mc(MP, (1650, 'rates to the exchange rate to net exports: several linked steps'), 'AQA 2023 P3 MCQ 18 (shape)', 'The Bank of England raises Bank Rate while other central banks leave theirs unchanged. Through the exchange rate this is likely to lower inflation because', 'the pound rises, so imports cost less',
         ['the pound falls, so exports cost less', 'the pound falls, so imports cost more', 'the pound rises, so exports are more competitive', 'the pound rises, so tourists spend more in the UK'],
         'Higher rates attract money from abroad. Investors must buy pounds, so the pound rises. Imported goods and materials become cheaper, which lowers cost-push inflation, and dearer exports reduce aggregate demand as well.')
    T.mc(MP, (1660, 'how QE is meant to work'), 'AQA 2023 P2 Q08 (MCQ shape)', 'Quantitative easing is intended to raise spending mainly because the central bank\'s purchases of bonds', 'raise bond prices and lower long-term interest rates',
         ['give the government money that it need not repay', 'lower bond prices and raise their yields', 'pay new money straight to every household', 'raise Bank Rate and attract money from abroad'],
         'The central bank creates money electronically and buys bonds from banks and pension funds. Bond prices rise and yields fall, so other long-term borrowing is cheaper. The sellers have cash to lend or to buy shares, which raises wealth. The bonds still have to be repaid.')
    T.mc(MP, (1610, 'forward guidance, listed as untested'), 'Spec 4.2.4.3 (MCQ shape)', 'A central bank announces that it does not expect to raise its interest rate for at least two years. What is this policy called, and what is its aim?', 'Forward guidance, to encourage firms and households to borrow now',
         ['Forward guidance, to stop banks taking too many risks', 'Funding for Lending, to lower the government\'s debt', 'Quantitative easing, to increase the supply of notes and coins', 'Quantitative tightening, to reduce inflation'],
         'Spending decisions depend on where interest rates are expected to go as well as where they are today. A firm is more likely to take a five-year loan if it believes that rates will stay low. It works only if people trust the central bank.')
    T.mc(MP, (1680, 'Funding for Lending, listed as untested'), 'Spec 4.2.4.3 (MCQ shape)', 'Under a scheme used in the UK from 2012, commercial banks could borrow cheaply from the Bank of England if they increased their lending to households and firms. The scheme was meant to deal with the problem that', 'banks were not passing on low interest rates in the form of more loans',
         ['banks were lending too much to risky borrowers', 'inflation was well below zero', 'the exchange rate had risen too far', 'the government could not sell its bonds'],
         'After the financial crisis Bank Rate was 0.5%, but nervous banks lent little and charged high margins. The Funding for Lending Scheme gave them a reason to lend more. It shows that a low Bank Rate alone may not raise borrowing.')
    T.num(MP, (1650, 'real interest rate: approximate, one subtraction with a sign'), 'Nov 2021 P3 MCQ 14 (shape)', 'A savings account pays 3.5% interest a year and inflation is 5.0%.\n\nWhat is the approximate real rate of interest?', F(-15, 10), [F(15, 10), F(85, 10), F(35, 10), F(-5), F(7, 10)], lambda v: fmt(v, 1, True) + '%',
          'Real rate = nominal rate − inflation = 3.5 − 5.0 = −1.5%. Money in the account grows, but it buys less at the end of the year than at the start. A negative real rate rewards borrowing and not saving.')
    T.mc(MP, (1700, 'transmission limits: pass-through of fixed mortgages'), 'AQA 2019 P2 Q11 (MCQ shape)', 'In 1990 most British mortgages had variable rates. Now most are fixed for two or five years. How does this affect monetary policy?', 'Changes in Bank Rate take longer to affect consumption',
         ['Changes in Bank Rate have a larger effect on consumption at once', 'The Bank of England can no longer change Bank Rate', 'The exchange rate no longer responds to Bank Rate', 'Fixed rates mean that saving no longer depends on Bank Rate'],
         'With a fixed rate the monthly payment changes only when the deal ends, so a rise in Bank Rate reaches households over several years. About 7 million British borrowers were due to change deals between mid-2026 and the end of 2029.')
    T.mc(MP, (1770, 'MPC judgement: which data argue for a cut; needs all four signals weighed'), 'AQA Nov 2021 P2 Q06 (MCQ shape)', 'Inflation in a country is 2.4% and its target is 2%. Which set of forecasts gives the central bank the strongest reason to cut its interest rate now?', 'Wage growth is slowing and output is below its potential',
         ['The exchange rate is falling and import prices are rising', 'Unemployment is falling and vacancies are rising', 'Wage growth is rising and output is above its potential', 'House prices are rising and consumer confidence is high'],
         'Interest rates take up to two years to have their full effect, so central banks set them according to where inflation is heading. Slower wage growth and spare capacity point to lower inflation later. The other sets all suggest that inflation will rise.')
    f = chart('Bank Rate and CPI inflation in the UK, end of each year', Y7, [('Bank Rate', BR), ('CPI inflation', CPI)], '%', ymin=0, fmt_=lambda v: fmt(v, 2) if v * 10 != int(v * 10) else fmt(v, 1), show=[(0, 3), (1, 3), (0, 4), (1, 4)], source='Source: Bank of England; ONS')
    T.mc(MP, (1910, 'nominal against real policy rate from a real figure: which year policy was loosest in real terms, against the look of the line'), 'Nov 2021 P3 MCQ 14 (shape)', 'Figure 1 shows Bank Rate and the rate of CPI inflation at the end of each year.\n\nWhich statement is supported by the data?', 'The real Bank Rate was lower at the end of 2022 than at the end of 2020',
         ['Savers earning Bank Rate gained in real terms in 2022', 'The price level fell in 2023', 'The real Bank Rate was highest in the year when inflation was highest', 'The real Bank Rate was positive in every year from 2022'],
         'Real rate = Bank Rate − inflation. At the end of 2022 it was about 3.5 − 10.5 = −7.0%; at the end of 2020 about 0.1 − 0.6 = −0.5%. So although Bank Rate had gone up a long way, borrowing was cheaper in real terms. In 2023 inflation slowed but prices still rose.', f)

    # =============================== REGULATION ===============================
    T.mc(RG, (1620, '2023 P3 Q29 twin'), 'AQA 2023 P3 MCQ 29', 'A bank makes very risky loans because its managers believe that the government would never let it fail. This is an example of', 'moral hazard',
         ['a liquidity trap', 'forward guidance', 'public goods', 'the wealth effect'],
         'Moral hazard occurs when people take more risk because someone else will bear the cost if things go wrong. The bank keeps the profits in good years, and taxpayers pay in bad ones.')
    T.mc(RG, (1690, '2022 P3 Q11 twin, 34% right'), 'AQA 2022 P3 MCQ 11', 'What is meant by systemic risk in the financial system?', 'The danger that the failure of one bank leads to the failure of others',
         ['The danger that a bank\'s computer systems will fail', 'The danger that one borrower will not repay a loan', 'The danger that share prices will fall on any one day', 'The danger that the exchange rate will change'],
         'Banks lend to one another and hold similar assets. If one fails, others lose money, confidence disappears and customers rush to withdraw. The whole system may stop working, which is why it matters more than the failure of an ordinary firm.')
    T.mc(RG, (1650, 'liquidity problem or insolvency: a bank run'), 'Spec 4.2.4.4 (MCQ shape)', 'A bank\'s assets are worth more than its debts. A false rumour spreads and half its customers ask for their money on the same day. Why might the bank still fail?', 'Most of its assets are loans that cannot be turned into cash quickly',
         ['Its customers do not have to repay their loans', 'Its deposits are assets and not liabilities', 'It is not allowed to use its cash for withdrawals', 'It would have to sell new shares to its customers'],
         'Banks borrow short and lend long. A sound bank keeps only a small part of its assets in cash, because no one expects every customer to come at once. The central bank can prevent this by lending to it, as the lender of last resort.')
    T.mc(RG, (1640, 'who does what among the UK regulators: role only'), 'Spec 4.2.4.4 (MCQ shape)', 'Which UK body is mainly responsible for looking at risks to the whole financial system, such as a rapid rise in lending on houses?', 'The Financial Policy Committee',
         ['The Competition and Markets Authority', 'The Financial Conduct Authority', 'The Monetary Policy Committee', 'The Office for Budget Responsibility'],
         'The Financial Policy Committee of the Bank of England watches the system as a whole. The Prudential Regulation Authority supervises individual banks and insurers, and the Financial Conduct Authority protects consumers and keeps markets honest. The Monetary Policy Committee sets Bank Rate.')
    T.mc(RG, (1660, 'capital requirement: why it adds safety; about 30% on 2025 P3 Q18'), 'AQA 2025 P3 MCQ 18 (shape)', 'Why does a regulator make banks finance part of their lending with their owners\' capital?', 'So that losses on bad loans fall on the owners and not on depositors',
         ['So that banks can pay higher interest to savers', 'So that banks have enough cash for daily withdrawals', 'So that banks can lend more than they did before', 'So that shareholders receive a higher dividend'],
         'Capital absorbs losses. If a bank has £8 of capital for each £100 of loans, it can lose £8 before depositors are at risk. Having cash for withdrawals is a matter of liquidity, a different rule. More capital usually means less lending and lower returns for the owners.')
    T.mc(RG, (1680, 'side effects of tighter rules'), 'AQA 2019 P2 Q12 (MCQ shape)', 'Which one of the following is most likely to be a cost to the economy of much tighter rules on banks?', 'Small firms find it harder to borrow',
         ['Bank failures become more common', 'Deposits become less safe', 'Moral hazard increases', 'The government has to rescue more banks'],
         'If banks must hold more capital and more liquid assets, less is left to lend, and they avoid the riskiest borrowers first. Small and new firms suffer most, which may reduce investment and growth. The other results are what the rules are meant to prevent.')
    T.mc(RG, (1670, 'from financial crisis to the real economy'), 'AQA 2023 P2 Q07 (MCQ shape)', 'How is a banking crisis most likely to cause higher unemployment in other industries at first?', 'Less credit lowers consumption and investment',
         ['Banks raise the wages of their own workers', 'Higher interest on deposits raises consumption', 'Interest rates fall as the central bank acts', 'The labour force grows as savers lose money'],
         'When banks stop lending, families cannot buy homes and cars and firms cannot invest. Aggregate demand falls, and with it the demand for labour. The 2023 report said that many students treated this as a supply-side change: its first effect is on demand.')
    T.mc(RG, (1750, 'deposit insurance has two sides: stops runs but adds moral hazard'), 'AQA 2023 P3 MCQ 29 (shape)', 'A government promises to repay all bank deposits, however large, if a bank fails. What are the likely effects?', 'Fewer bank runs but more risk-taking by banks',
         ['Fewer bank runs and less risk-taking by banks', 'More bank runs and less risk-taking by banks', 'More bank runs and more risk-taking by banks', 'No change in bank runs but higher interest on deposits'],
         'Savers have no reason to rush to withdraw. But they also have no reason to ask whether the bank is safe, so a reckless bank can attract deposits as easily as a careful one. This is why the protection usually has an upper limit and comes with rules on capital and liquidity.')
    T.mc(RG, (1920, 'a chain from bond prices to a bank run, built on the fall of a real bank; joins two of the lowest-scoring ideas (liquidity, 2022 Q26 at 18%, and bond prices)'), 'AQA 2022 P3 MCQ 11 (shape)', 'In 2023 an American bank had invested most of its deposits in long-term government bonds, which were certain to be repaid. It failed within two days. Which explanation is most likely?', 'Interest rates had risen, so it could raise cash only by selling the bonds at a loss',
         ['Interest rates had fallen, so the bonds paid it less each year', 'The government failed to make the payments on the bonds', 'The bank had too much capital and too few deposits', 'The bonds matured too early, leaving the bank with too much cash'],
         'A bond may be safe if it is held until it matures, but its price falls when interest rates rise. As customers withdrew their money the bank had to sell bonds for less than it had paid. News of the loss made everyone else rush to withdraw. A shortage of liquidity became a shortage of capital.')

    # =============================== EXTRACT A PAIRS ===============================
    y6 = [2020, 2021, 2022, 2023, 2024, 2025]
    y6 = [2020, 2021, 2022, 2023, 2024, 2025]
    g = [F(x, 100) for x in (37, 79, 245, 407, 414, 458)]
    f = chart('Yield on ten-year UK government bonds (average for the year, %)', y6, [('Yield', g)], '%', ymin=0, fmt_=lambda v: '%.2f' % v, show=[(0, i) for i in range(6)], source='Source: OECD')
    T.pair(BO, (1910, '01 turns a yield into a price twice and finds the change: the method of 2022 P3 Q25 backwards, which few would see unprompted; 02 needs the inverse relation'), 'Nov 2021 P2 Q01–Q02 (shape)', 'When a safe asset loses money',
           [table('Table 1: Bank Rate at the end of each year (%)', ['Year'] + y6, [['Bank Rate', '0.10', '0.25', '3.50', '5.25', '4.75', '3.75']], source='Source: Bank of England')], f,
           'A bond with no maturity date pays £50 a year. Using the data in Extract A (Figure 1), calculate the percentage change in its price between 2021 and 2025 if its yield was the same as that of ten-year bonds. Give your answer to one decimal place.',
           calc2(chg(1 / g[1], 1 / g[5]), '2021: 50 ÷ 0.0079 = £%s; 2025: 50 ÷ 0.0458 = £%s; the change is %s%% of the 2021 price' % (fmt(50 / g[1] * 100, 2), fmt(50 / g[5] * 100, 2), fmt((g[1] / g[5] - 1) * 100, 2)), 'one correct price; OR the right method with no minus sign or "fall"'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that changes in Bank Rate may affect the price of government bonds, but are not the only cause.',
           ['The price of a bond and its yield move in opposite directions, because the yearly payment on an existing bond is fixed',
            'Table 1: Bank Rate rose from 0.10% at the end of 2020 to 5.25% at the end of 2023. New bonds and savings accounts then paid more, so people would buy old bonds only at a lower price',
            'Figure 1: over the same years the yield on ten-year bonds rose from 0.37% to 4.07%, which means that their price fell',
            'But Bank Rate was cut from 5.25% to 3.75% by the end of 2025 while the yield went on rising to 4.58%, so bond prices kept falling',
            'Something else was therefore at work, such as expected inflation, more government borrowing or sales of bonds by the Bank of England',
            'Good answers explain that a ten-year yield depends on what people expect Bank Rate to be over ten years, not only on its level today'],
           'Real data, checked 24 Dec 2026: ten-year gilt yields (OECD series), Bank Rate history (Bank of England).')
    f = chart('Average interest rate on new bank loans to UK firms, December of each year (%)', [2020, 2023, 2025], [('Small and medium-sized firms', [F(x, 100) for x in (232, 746, 614)]), ('All firms', [F(x, 100) for x in (186, 678, 564)])], '%', kind='bar', ymin=0, fmt_=lambda v: '%.2f' % v if v % 1 else '%d' % v, show=[(s, i) for s in (0, 1) for i in range(3)], source='Source: Bank of England')
    T.pair(BK, (1720, '01 a difference in percentage points, a unit error in 2022 P2 reports; 02 weighs evidence on lending'), 'AQA 2023 P2 Q05–Q06 (shape)', 'What a small firm pays to borrow',
           [table('Table 1: Bank Rate and bank lending to small and medium-sized firms in the UK, December of each year (%)', ['Year', 'Bank Rate', 'Growth of lending'], [['2020', '0.10', '25.6'], ['2023', '5.25', '−5.0'], ['2025', '3.75', '2.2']], source='Source: Bank of England. Growth of lending: change in the total owed over the past year')], f,
           'Using the data in Extract A (Table 1 and Figure 1), calculate how much the gap between the interest rate on loans to small and medium-sized firms and Bank Rate changed between 2023 and 2025. Give your answer in percentage points.',
           calc2('+0.18 percentage points', '2023: 7.46 − 5.25 = 2.21; 2025: 6.14 − 3.75 = 2.39; 2.39 − 2.21 = 0.18 percentage points (wider)', 'both gaps right but no final answer; OR 0.18 given as %'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that commercial banks may see lending to small and medium-sized firms as risky.',
           ['Banks balance profit against security: a loan that is not repaid is a loss, so they charge more when the risk is higher',
            'Figure 1: smaller firms paid more than the average firm in every year shown, for example 7.46% against 6.78% in December 2023',
            'The rate they paid was more than two percentage points above Bank Rate each time. This gap must cover the bank\'s costs, its profit and the risk of default',
            'Between 2023 and 2025 Bank Rate was cut by 1.50 points but the rate for smaller firms fell by only 1.32, so banks kept a wider gap',
            'Table 1: lending fell by 5.0% in 2023, which may show that banks were less willing to lend when interest rates were high and defaults more likely',
            'Good answers note that lending may also have fallen because firms wanted to borrow less, and that the 25.6% growth in 2020 came from government-backed loans in the pandemic, which carried little risk for banks'],
           'Real data, checked 24 Dec 2026: Bank of England, Money and Credit, December 2020, December 2023 and December 2025. That government-backed loans played a large part in 2020 is not on that page and is from general knowledge.')
    m, pz = [F(x, 10) for x in (245, 124, -10, -24, 34, 40)], [F(x, 10) for x in (12, 47, 80, 41, 29, 26)]
    neg1 = lambda v: ('−' if v < 0 else '') + '%.1f' % abs(v)
    f = chart('Growth of broad money and inflation in the United States, 2020 to 2025 (% a year)', y6, [('Broad money', m), ('Inflation', pz)], '% a year', ymin=-5, fmt_=neg1, show=[(0, 1), (1, 1), (1, 2), (0, 3)], source='Source: US Federal Reserve; Bureau of Labor Statistics')
    T.pair(MA, (1920, '01 compounding growth rates over two years, with the documented failure to use a new base; 02 needs the lag between money and prices and its limits'), 'AQA 2022 P2 Q05–Q06 (shape)', 'Does money cause inflation?',
           [table('Table 1: The United States (% change on previous year)', ['Year', 'Real GDP', 'Broad money', 'World oil price'], [['2020', '−2.1', '24.5', '−35'], ['2021', '6.2', '12.4', '69'], ['2022', '2.5', '−1.0', '42'], ['2023', '2.9', '−2.4', '−18'], ['2024', '2.8', '3.4', '−2'], ['2025', '2.2', '4.0', '−14']], source='Source: US Federal Reserve; World Bank; Energy Information Administration. Broad money (M2) is measured in December of each year')], f,
           'Using the data in Extract A (Table 1), calculate the percentage increase in broad money over the two years 2020 and 2021 together. Give your answer to one decimal place.',
           calc2('39.9%', '1.245 × 1.124 = %s, a rise of %s%%' % (fmt(F(1245 * 1124, 10 ** 6), 4), fmt((F(1245 * 1124, 10 ** 6) - 1) * 100, 2)), 'the right method with a slip in rounding; adding the two rates (36.9%) scores 0'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that fast growth of the money supply may cause inflation.',
           ['If money grows faster than real output, more money chases each good and prices rise (MV = PQ with V steady)',
            'In 2020 broad money grew by 24.5% while real GDP fell by 2.1%, and in 2021 it grew by another 12.4%',
            'Figure 1: inflation rose from 1.2% in 2020 to 4.7% in 2021 and a peak of 8.0% in 2022, about two years after the peak in money growth',
            'When the money supply fell slightly in 2022 and 2023, inflation dropped to 4.1% and then 2.9%',
            'A time lag is what the theory predicts, because spending takes time to change',
            'Good answers note that the price of oil rose by 69% in 2021 and 42% in 2022, so some of the inflation was cost-push: two things moving together do not prove a cause'],
           'Real data, checked 24 Dec 2026: Federal Reserve M2 through FRED (December on December); Bureau of Labor Statistics (consumer prices, yearly average); World Bank (real GDP, worked out from GDP and its deflator); EIA (Brent crude, yearly average).')
    f = chart('Unemployment in the UK, October to December each year (%)', Y7, [('Unemployment', UR)], '% of labour force', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(7)], source='Source: ONS')
    T.pair(MP, (1730, '01 a mean, as Nov 2021 P2 Q1; 02 real UK data, supporting a statement about policy with two sources'), 'Nov 2021 P2 Q01 and Q06', 'Time to cut?',
           [table('Table 1: Bank Rate and CPI inflation in the UK, end of year (%)', ['Year'] + Y7, [['Bank Rate', '0.75', '0.10', '0.25', '3.50', '5.25', '4.75', '3.75'], ['Inflation', '1.3', '0.6', '5.4', '10.5', '4.0', '2.5', '3.4']], source='Source: Bank of England; ONS')], f,
           'Using the data in Extract A (Table 1), calculate the mean end-of-year rate of CPI inflation from 2021 to 2025. Give your answer to one decimal place.',
           calc2(p1(safe(sum(CPI[2:]) / 5, 1)), '(5.4 + 10.5 + 4.0 + 2.5 + 3.4) ÷ 5 = 25.8 ÷ 5 = %s%%' % fmt(sum(CPI[2:]) / 5, 2), 'the right method with one slip, or no % sign'),
           'Explain how the data in Extract A (Table 1 and Figure 1) show that the Monetary Policy Committee may have had good reasons to cut Bank Rate in 2024 and 2025.',
           ['The MPC sets Bank Rate to bring CPI inflation back to 2% and also considers output and employment',
            'Table 1: inflation fell from 10.5% at the end of 2022 to 4.0% in 2023 and 2.5% in 2024, close to the target, so high rates were less needed',
            'Figure 1: unemployment rose from 3.9% in 2023 to 4.4% in 2024 and 5.2% in 2025, a sign of spare capacity and weaker wage pressure',
            'Lower rates cut the cost of borrowing, raising consumption and investment and protecting jobs',
            'Rates act with a lag of up to two years, so the MPC acts on forecasts',
            'Good answers note that inflation was back up to 3.4% at the end of 2025, which explains why the cuts were gradual'], 'Real data, checked 23 Dec 2026: ONS series D7G7 and MGSX, Bank of England Bank Rate history.')

    # =============================== NINE-MARKERS ===============================
    T.nine(BO, (1810, 'a supply and demand diagram for bonds, linked to yields: a new use of a basic diagram, and the inverse link was poorly known'), 'AQA 2023 P2 Q07 (9-mark shape)', 'A flight to safety',
           """Three American banks failed in March 2023, and investors all over the world became nervous. Many sold shares, above all in banks, and looked for somewhere safe to put the money. They bought bonds of the US government. On the Wednesday the yield on two-year bonds had been about 5%. By the following Monday it was close to 4%, the fastest fall since 1987. The banks' troubles were bad news for almost everyone, but for a few weeks they made it cheaper for the government to borrow.""",
           'they made it cheaper for the government to borrow', 'With the help of a diagram, explain how a rise in demand for government bonds affects the cost of government borrowing.',
           'market for existing government bonds: demand shifts right from D1 to D2 along a fixed or steep supply curve, and the price rises from P1 to P2',
           ['A bond is a loan to the government that pays a fixed sum each year until it matures',
            'Demand rises because investors want a safe asset ([[looked for somewhere safe to put the money]])',
            'The number of existing bonds is fixed in the short run, so the price rises (diagram)',
            'Yield = annual payment ÷ price, so when the price rises the yield falls ([[close to 4%]]); a worked example helps',
            'New bonds have to match the yield on existing ones, so the government can sell them with a lower coupon',
            'Debt interest on new borrowing falls, which leaves more to spend on other things; interest on old bonds does not change',
            'Good answers explain why a higher price means a lower yield and do not just state it'],
           real='Checked 24 Dec 2026: the two-year yield fell by about one percentage point in three trading days to 13 March 2023, to 4.06%, the largest fall over three days since October 1987 (Dow Jones report on Nasdaq.com).',
           facts='press reports, March 2023')
    T.nine(MP, (1740, 'interest rates to investment and AD: the standard transmission chain, Nov 2020 and 2019 versions'), 'AQA 2019 P2 Q11 (9-mark shape)', 'The end of cheap mortgages',
           """In December 2021 the Bank of England's interest rate was 0.1%. Twenty months and fourteen rises later it was 5.25%. Families whose cheap mortgages ran out had to find a new one at 5% or 6%, and many paid hundreds of pounds a month more. They ate out less and put off buying cars and kitchens. Firms postponed new buildings, because loans cost so much more. Inflation, which had been 11.1% in October 2022, was back at 2% by May 2024. Cheaper gas was a large part of the reason, but the Bank believed that weaker spending had helped as well.""",
           'the Bank believed that weaker spending had helped as well', 'With the help of a diagram, explain how higher interest rates may lead to lower inflation.',
           'AD shifts left from AD1 to AD2 along an upward-sloping SRAS curve: the price level falls (or rises more slowly) from P1 to P2 and real output from Y1 to Y2',
           ['The central bank raises its rate, and commercial banks raise the rates on their loans ([[a new one at 5% or 6%]])',
            'Consumption falls: mortgage payments leave less to spend and saving is more rewarding ([[They ate out less]])',
            'Investment falls: projects must now earn more to cover the cost of finance ([[Firms postponed new buildings]])',
            'The exchange rate may rise, so net exports fall and imports are cheaper',
            'AD shifts left (diagram): less pressure on capacity, so firms raise prices more slowly',
            'A negative multiplier effect makes the fall in spending larger',
            'Lower inflation expectations lead to smaller wage claims',
            'Part of the fall in inflation came from supply, not from interest rates ([[Cheaper gas]])',
            'Good answers say that the price level usually rises more slowly and does not fall, and use the diagram to show it'],
           real='Bank Rate: 0.1% until 16 December 2021 and 5.25% from 3 August 2023. CPI inflation: 11.1% in October 2022 and 2.0% in May 2024.',
           facts='the Bank of England and the ONS')
    T.nine(BK, (1760, '2023 P2 Q7 twin seen from the supply of credit; most wrote about AS and lost marks'), 'AQA 2023 P2 Q07', 'The year the mortgages stopped',
           """Before 2008 some British banks would lend a buyer the whole price of a house. Within a year most wanted a deposit of at least 10%, and often 25%. Many firms found that their overdrafts were cut as well. By the end of 2008 the number of mortgages agreed for buying homes had fallen by almost two thirds in a year, to about 27,000 a month. House builders stopped work on half-finished estates. Woolworths, which had sold toys, sweets and paint since 1909, closed its last shops in January 2009. Unemployment rose from about 5% to 8% in less than two years.""",
           'the number of mortgages agreed for buying homes had fallen by almost two thirds in a year', "With the help of a diagram, explain how a fall in bank lending may affect a country's output and employment.",
           'AD shifts left from AD1 to AD2: real output falls from Y1 to Y2, with a negative output gap on an AD/AS diagram',
           ['Banks create credit; when they become cautious there is less to borrow at any rate of interest ([[a deposit of at least 10%]])',
            'Consumption falls: fewer purchases on credit and fewer house moves, which also bring spending on furniture and services ([[toys, sweets and paint]])',
            'Investment falls: new homes and machines are not financed ([[half-finished estates]])',
            'AD shifts left (diagram), so real output falls and the price level falls or rises more slowly',
            'The demand for labour is derived from the demand for output, so unemployment rises ([[from about 5% to 8%]])',
            'Negative multiplier: those laid off spend less. Falling house prices also cut wealth and confidence',
            'If the fall in investment lasts, LRAS grows more slowly',
            'Good answers put the first effect on demand and not on supply'],
           real='Checked 24 Dec 2026: mortgage approvals for house purchase were about 75,000 a month at the end of 2007 and 27,000 in November 2008 (Bank of England figures reported by Building). The deposits, Woolworths and unemployment are from general knowledge, rounded.',
           facts='the Bank of England and the ONS')
    T.nine(RG, (1800, 'MSC and MPC externality diagram applied to bank risk: an unusual transfer from micro'), 'AQA 2019 P2 Q12 (9-mark shape)', 'Three banks and a small island',
           """In 2003 the banks of Iceland were small and sold mostly to Icelanders. Five years later the three largest had lent about ten times as much as the whole country produced in a year. Much of the money was borrowed abroad, and much of it was lent to a small group of investors. For a time profits and bonuses were enormous. In October 2008 all three banks failed within a week. The currency lost much of its value, so food and fuel became much dearer. Thousands of people lost their jobs, and the government needed a loan of $2.1 billion from the International Monetary Fund.""",
           'For a time profits and bonuses were enormous', 'With the help of a diagram, explain how risky lending by banks may lead to market failure.',
           'negative externality in production: MSC lies above MPC; the market quantity of risky lending Q1 is greater than the social optimum Q2, with an area of welfare loss. An AD/AS diagram showing the effect of a crisis is also credited',
           ['Banks decide how much to lend by comparing their own private costs and benefits ([[profits and bonuses]])',
            'If loans go wrong, others are hurt: workers, firms without credit, shoppers and taxpayers ([[food and fuel became much dearer]]). These are external costs',
            'Diagram: MSC above MPC, so the free market gives too much risky lending (Q1 greater than Q2) and a welfare loss',
            'Systemic risk: banks are linked by loans and by confidence, so one failure spreads ([[all three banks failed within a week]])',
            'Moral hazard: if banks expect to be rescued they take still more risk',
            'Asymmetric information: depositors and lenders abroad cannot see how risky the loans are ([[a small group of investors]])',
            'Good answers name the external cost and explain who bears it, using the diagram'],
           real='Checked 24 Dec 2026: the banks (Glitnir, Landsbanki and Kaupthing), assets of about ten times GDP, the three failures of 7 to 9 October 2008 and the loan are from the International Monetary Fund and Wikipedia. The banks\' business in 2003 is from general knowledge.',
           facts='press and government reports on Iceland')

    # =============================== ESSAYS ===============================
    T.essay(BO, (1920, '15 on bond prices and yields, the idea most often got backwards; 25 is a chain from yields to the whole economy, close to Nov 2021 Context 2 (Greece)'), 'Nov 2021 P2 Q01–Q04 (essay shape)', ('09', '10'),
            'In December 2026 the UK government had to pay about 5% a year to borrow for ten years. In 2020 it could borrow for the same period at well under 1%. Pension funds and foreign investors, who own much of the debt, have seen the price of bonds that they bought then fall sharply. The Office for Budget Responsibility expects interest on the national debt to rise from £109 billion in 2025–26 to £160 billion in 2031–32.',
            'Explain why the market price of existing government bonds falls when interest rates rise.',
            ['Define a bond: a loan to the government, with a fixed annual payment (coupon), a face value and a maturity date',
             'Yield: for a bond without a maturity date, annual payment ÷ market price × 100',
             'Worked example: £20 a year on a £1 000 bond is 2%. If new bonds pay 5%, a buyer will pay £400 for the old one if it never matures',
             'Supply and demand: investors sell old bonds to buy new ones that pay more; demand falls and the price falls until yields are equal',
             'Maturity: a bond due next year hardly changes in price because it will soon be repaid at face value; long bonds fall most',
             'Expectations: prices move when investors expect a change in Bank Rate, before it happens',
             'Inflation and risk: higher expected inflation or fear of default also lowers what buyers will pay',
             'Good answers explain the mechanism in steps and use a number or a diagram'],
            'Evaluate the consequences for the UK economy of a rise in the yield on government bonds.',
            ['Definitions: yield, national debt, budget deficit. Context: about 5% in December 2026 against under 1% in 2020',
                  'Public finances: higher interest on new and refinanced debt; opportunity cost in services or higher taxes; harder to meet fiscal rules',
                  'Mortgages and business loans: fixed rates follow gilt yields, so C and I fall; AD shifts left (diagram)',
                  'Crowding out: less private investment, lower LRAS in the long run',
                  'Pension funds: existing bonds lose value, but the cost of providing future pensions falls too, and new savers earn more',
                  'Exchange rate: higher yields may attract foreign money and raise the pound, lowering import prices; but not if yields rise because of fears about default',
                  'Banks: losses on the bonds they hold may reduce lending or threaten weak ones',
                  'Lower inflation if AD falls, which may help the MPC',
                  'Why have yields risen? Because of strong growth, because of inflation or because of lost confidence: the consequences are different',
                  'The average maturity of UK debt is long, so the effect on interest payments builds slowly; much depends on index-linked debt and inflation',
                  'Comparison: 5% was normal before 2008; what matters is the real yield and how it compares with growth',
                  'Evaluation: damaging for the public finances and investment if it lasts, less so if it reflects a healthy economy',
                  'Examples: in September 2022 yields jumped after a budget of large tax cuts and the Bank of England had to buy bonds; Greece had to pay over 10% to borrow after 2010 and lost access to the markets; Japan has had debt of more than 200% of GDP at very low yields',
                  'An overall assessment of the consequences for the UK economy'],
            'Checked 23 Dec 2026: the ten-year gilt yield was about 5.03% on 21 December 2026. Debt interest figures: OBR, October 2026.')
    T.essay(MA, (1850, '15 on the role of financial markets with debt and equity (untested); 25 on whether a large financial sector helps, a topic with wide choice of evidence'), 'AQA Nov 2021 P2 Q13 (shape)', ('11', '12'),
            'Banks, insurers and other financial firms produce about 8% of the output of the UK and sell far more to the rest of the world than they buy from it. They also pay a good deal of tax. However, in 2008 the banks had to be rescued with public money. And when the British chip designer Arm sold its shares to the public in 2023, it chose New York and not London. Some argue that a large financial sector serves itself better than it serves the rest of the economy.',
            'Explain how financial markets help firms to raise money.',
            ['Financial markets bring together those with funds and those who need them: money market, capital market, foreign exchange market',
             'Bank loans: useful for small and medium sums; interest must be paid; security may be asked for',
             'Bonds (debt): larger, established firms borrow from many investors for years at a fixed rate',
             'Shares (equity): investors become part-owners; no fixed payment, but control and future profits are shared',
             'Primary market: new shares and bonds raise money for the firm. Secondary market: trading in existing ones gives investors liquidity, so they are willing to buy in the first place',
             'Money market: short-term loans cover gaps between paying suppliers and being paid',
             'Investment banks advise, set the price and find buyers',
             'Prices carry information: a risky firm must offer a higher return',
             'Good answers compare debt and equity and explain why the choice depends on size, risk and time'],
            'Evaluate the view that a large financial sector is always good for an economy.',
            ['Definitions: financial sector (banks, insurance, markets), growth, stability',
                  'For: funds go to the most productive uses, raising investment and LRAS; risk is shared; payments are cheap',
                  'Jobs, tax revenue and exports: financial services give the UK a large surplus in trade in services',
                  'Households can smooth spending over life: mortgages, pensions, insurance',
                  'Against: instability. Systemic risk and moral hazard; the 2007–08 crisis caused a deep recession and large rescues',
                  'Much lending is for existing houses and not for new capital, so it raises asset prices and inequality more than capacity',
                  'It may draw the most able workers and capital from other industries and concentrate income in one region',
                  'A strong pound caused by financial exports may hurt manufacturers',
                  'Small firms may still lack finance: size does not guarantee that money goes where it is needed',
                  'Regulation changes the balance: capital and liquidity rules, separation of ordinary banking from investment banking',
                  'Benefits may rise and then fall as the sector grows, relative to the rest of the economy',
                  'Evaluation: finance is essential, but "always" is too strong. What it finances and how well it is regulated matter more than how large it is',
                  'Examples: Iceland, whose banks grew to about ten times GDP and failed in October 2008; Ireland, where rescuing the banks cost €64 billion; Switzerland and Singapore, where a large financial sector goes with very high incomes; UK exports of financial services',
                  'An overall assessment of whether a large financial sector is always good for an economy'],
            'Checked 24 Dec 2026: finance and insurance made up 8% of UK output in 2025, with a trade surplus in financial services of £84 billion (House of Commons Library). Arm listed in New York in September 2023.')
    T.essay(MP, (1880, '15 on unconventional tools never set as a question (forward guidance, Funding for Lending); 25 on the target itself, needing trade-offs between objectives'), 'AQA 2022 P2 Q08 (essay shape)', ('13', '14'),
            'In 1997 the Chancellor gave the Bank of England the power to set interest rates. Since the end of 2003 its target has been CPI inflation of 2%. After the financial crisis, with Bank Rate at 0.5%, the Bank turned to other tools: it bought bonds, offered banks cheap funds if they lent more, and told the public how long it expected rates to stay low. At the end of 2026 inflation was 3.6%, and it had been above 2% for most of the previous five years.',
            'Explain how a central bank can try to increase aggregate demand when its interest rate is already close to zero.',
            ['Why the usual tool fails: rates cannot go far below zero, because people would hold cash; real rates may still be too high',
             'Quantitative easing: creates money to buy bonds; prices rise, yields fall; long-term borrowing is cheaper; wealth and confidence rise; the exchange rate may fall',
             'Forward guidance: a promise about future rates lowers long-term rates and encourages borrowing now, if it is believed',
             'Funding for Lending: cheap funds for banks that lend more, aimed at the supply of credit',
             'Weaker rules on capital in a slump release funds for lending',
             'Effects on AD: C, I and net exports (AD/AS diagram)',
             'Limits: low confidence means that cheap credit is not used (liquidity trap); banks hold on to the money',
             'Good answers explain the steps from each tool to spending and do not only describe the tool'],
            "Assess the view that the Bank of England should no longer be asked to aim for inflation of 2%.",
            ['Definitions: inflation target, CPI, central bank independence. Context: above target for most of the last five years',
                  'For change, a higher target (3% or 4%): more room to cut rates in a slump; eases the change in relative prices and real wages; less output lost in getting inflation down',
                  'For change, a dual target (inflation and employment, as in the USA): supply shocks raise inflation and unemployment together, and a single target may make a slump worse',
                  'For change, targeting nominal GDP growth: lets inflation rise for a time when output is hit',
                  'Against: a clear target anchors expectations. Moving it when it is missed would destroy trust, and wage claims would rise',
                  'High inflation hurts those on fixed incomes, savers and the poor, creates uncertainty and harms competitiveness',
                  'The present target is already flexible: the MPC may return to 2% slowly to avoid harm to output, and must write a letter to explain a miss of more than one point',
                  'Recent misses came from energy and supply shocks, which a new target would not have prevented',
                  'International comparison: most rich countries use about 2%; a higher target would lead to a falling pound',
                  'In the long run monetary policy sets inflation, not output: employment needs supply-side policies',
                  'Evaluation: the cost of changing the target is high now, when it is being missed; a review at a calm time would be more credible',
                  'Examples: New Zealand began the first inflation target in 1990 and has kept it; the US central bank changed to an average of 2% in 2020 and dropped this in 2025; UK inflation was 11.1% in October 2022 and is 3.6% now; Japan needed about ten years of very low rates to get near 2%',
                  'An overall assessment of whether the Bank should still aim for 2%'],
            'Checked 23 Dec 2026: CPI inflation 3.6% in November 2026; Bank Rate 4%. The target of 2% CPI inflation was set in December 2003.')

    # =============================== CONTEXTS ===============================
    f1 = chart('Bank Rate and CPI inflation in the UK, end of each year (%)', Y7, [('Bank Rate', BR), ('CPI inflation', CPI)], '%', ymin=0, fmt_=lambda v: fmt(v, 2) if v * 10 != int(v * 10) else fmt(v, 1), show=[(0, 0), (0, 4), (1, 3), (1, 6), (0, 6)], source='Source: Bank of England; ONS', half=True)
    f2 = chart('UK unemployment, October to December each year (%)', Y7, [('Unemployment', UR)], '% of labour force', kind='bar', ymin=0, fmt_=lambda v: '%.1f' % v, show=[(0, i) for i in range(7)], fig=2, source='Source: ONS', half=True)
    T.context(MP, (1890, '01 a % change from a small base (large answers are doubted); 03 exchange rate or AD; 04 effectiveness of Bank Rate with real data: a familiar debate at top-band depth'), 'AQA 2023 P2 Q05–Q08 (shape)', 'Seven million mortgages', [f1, f2],
              ('How a decision in London reaches a kitchen in Leeds', ["Eight times a year the nine members of the Bank of England's Monetary Policy Committee meet to decide Bank Rate. It is the rate paid to commercial banks on money that they keep at the Bank, and other interest rates tend to follow it. When it went up from 0.1% to 5.25% in less than two years, savings accounts that had paid almost nothing began to offer 4% or 5%, and new mortgages cost twice as much as before.",
                                                                "The effect on families was slower than in the past. In 1990 most people had mortgages with variable rates, and a rise was felt within weeks. Now most have deals that are fixed for two or five years. The Bank estimates that about seven million borrowers will reach the end of a deal between June 2026 and the end of 2029, and that most of them will pay more. The average rise is around £100 a month. For some 430 000 households it is £500 or more.",
                                                                "About a third of households rent, and a third own their homes with no mortgage at all. Many of the second group are over 65, have savings, and are better off when rates rise. For the committee this is a problem. The burden of controlling spending falls mostly on one group: younger families who have bought a home in the last few years."]),
              ('Is one tool enough?', ["In December 2026 the committee was split. Inflation was 3.6%, well above the target of 2%. Four members wanted to raise Bank Rate to 4.25%, arguing that workers and firms were getting used to higher inflation. Five voted to leave it at 4%. Energy prices had begun to fall, they pointed out, and there was little sign that dearer gas was leading to higher pay.",
                                      "Defenders of the system say that it has worked. Between the end of 2022 and the end of 2024 inflation fell from 10.5% to 2.5% without the deep recession that many had expected. Because the committee is independent, people believe that it will act, and so do not ask for wage rises that would keep inflation going. No government could change taxes eight times a year.",
                                      "Critics doubt that the committee deserves the credit. World energy prices fell in 2023, and inflation dropped in countries with very different policies. A higher Bank Rate cannot produce more gas or build more houses, they say, but it can stop firms from investing in either. Some would like the government to do more: with taxes on those who gain when rates rise, limits on energy bills, or training for jobs where there are too few workers. Others warn that these are slow, expensive and easy for politicians to misuse."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in Bank Rate between the end of 2019 and the end of 2023. Give your answer to the nearest whole number.',
              calc2('600%', '(5.25 − 0.75) ÷ 0.75 × 100 = 600%', 'the right method with a slip; OR 4.5 percentage points. 700% (5.25 ÷ 0.75 × 100) scores 1'),
              'Explain how the data in Extract A show that raising Bank Rate may have had both benefits and costs for the UK economy.',
              ['Higher interest rates reduce AD, which should lower inflation but may also raise unemployment',
               'Figure 1: Bank Rate rose from 0.25% at the end of 2021 to 5.25% at the end of 2023',
               'Benefit: inflation fell from 10.5% at the end of 2022 to 4.0% in 2023 and 2.5% in 2024, close to the 2% target',
               'Cost: Figure 2 shows unemployment rising from 3.9% in 2022 and 2023 to 4.4% in 2024 and 5.2% in 2025',
               'The delay fits a lag of one to two years between a change in Bank Rate and its full effect',
               'Good answers note that other causes, such as energy prices, also affected both'],
              ('B', 'The burden of controlling spending falls mostly on one group', 'With the help of a diagram, explain how a rise in Bank Rate affects aggregate demand.'),
              ['Diagram: AD shifts left from AD1 to AD2: lower real output and a lower price level (or slower inflation)',
               'Commercial banks raise their own rates: loans and new mortgages cost more ([[B:new mortgages cost twice as much]])',
               'Consumption: borrowers have less to spend and saving is more attractive. Savers have more income, so the effects partly cancel ([[B:better off when rates rise]])',
               'Those with mortgages usually spend a larger share of any change in income than older savers, so the net effect is negative',
               'Investment falls as fewer projects cover the cost of borrowing',
               'The pound may rise, so exports fall and imports rise',
               'Lower house and share prices reduce wealth and confidence',
               'The size and speed depend on fixed deals ([[B:fixed for two or five years]])',
               'Good answers link each part to C, I or X − M and to the diagram'],
              ('C', 'Defenders of the system say that it has worked', 'Using the data in the extracts and your knowledge of economics, assess the view that changes in Bank Rate are the most effective way to control inflation in the UK.'),
              ['Definitions: Bank Rate, inflation, target of 2%, demand-pull and cost-push inflation',
                  'How it works: AD falls (diagram), the pound rises, expectations are held down',
                  'For: inflation fell from 10.5% to 2.5% in two years (Extract A) and unemployment stayed well below earlier recessions',
                  'Independent, quick to change and clear to the public ([[C:No government could change taxes eight times a year]])',
                  'Against: much of the inflation was cost-push. Bank Rate cannot create gas or homes ([[C:cannot produce more gas]]); world prices fell anyway',
                  'Costs: unemployment rose to 5.2% by the end of 2025; less investment may lower LRAS and so raise inflation later',
                  'Unfair and slow: the burden falls on borrowers ([[B:younger families who have bought a home]]) and fixed deals delay it',
                  'Fiscal policy: higher taxes or lower spending also cut AD, can be aimed at those who gain, but are slow and unpopular',
                  'Supply-side policies: training, energy and housing raise LRAS and treat the cause; they take years',
                  'Direct action on energy bills lowers measured inflation at once but is costly and hides the price signal',
                  'Quantitative tightening works beside Bank Rate and with uncertain effects',
                  'It depends on the cause: the best tool for demand-pull inflation and expectations, a weak one for supply shocks',
                  'Evaluation: Bank Rate is the best single tool for keeping inflation low over time, but other policies are needed when supply is the problem',
                  'Examples: Bank Rate at 5.25% in 2023 to 2024 while inflation fell from 11.1% to 2%, helped by cheaper gas; the energy price guarantee of 2022, which lowered measured inflation at once; Turkey, where cutting rates in 2021 was followed by inflation above 80%',
                  'An overall assessment of whether changes in Bank Rate are the most effective way to control inflation in the UK'],
              'Real data and events, checked 23 Dec 2026: Bank of England Bank Rate history and December 2026 minutes (5 to 4 vote, 4%); ONS CPI and unemployment; refinancing figures from the Bank\'s Financial Stability Report, November 2026, as reported.')

    y8 = list(range(2003, 2012))
    # BIS (FRED series CRDQIEBPABIS), 1 October of each year; OECD (FRED series NAEXKP01IEA657S)
    ln = [F(x) for x in (124, 162, 211, 267, 311, 311, 286, 223, 199)]
    f1 = chart('Bank loans to households and firms in Ireland, 2003 to 2011 (€ billion, fourth quarter)', y8, [('Loans', ln)], '€ billion', ymin=100, fmt_=lambda v: '%d' % v, show=[(0, 0), (0, 4), (0, 7), (0, 8)], half=True, source='Source: Bank for International Settlements')
    gr = [F(x, 10) for x in (30, 67, 57, 50, 53, -45, -51, 17, 16)]
    f2 = chart('Growth of real GDP in Ireland, 2003 to 2011 (% a year)', y8, [('Growth', gr)], '% a year', kind='bar', ymin=-6, fmt_=lambda v: ('−' if v < 0 else '') + '%.1f' % abs(v), fig=2, show=[(0, 4), (0, 5), (0, 6), (0, 7)], half=True, source='Source: OECD')
    ch = safe((ln[7] - ln[4]) / ln[4] * 100, 1)
    T.context(RG, (1910, '03 credit crunch as AD (2023 P2 Q7: most answered with AS); 04 bank regulation essay of 2019 P2 Q12 with extracts, which few bank answers finished well'), 'AQA 2019 P2 Q12 with 2023 P2 Q07', "Ireland's banks: boom, crash and new rules", [f1, f2],
              ('Too much property', ["House prices in Ireland almost trebled between 1997 and 2005. Banks competed to lend to buyers and builders, because a customer who could not repay could always sell at a profit. By March 2008 more than 60% of their loans to the private sector were for property, and loans to developers were still growing by 24% a year. Savers' deposits were not enough to pay for all this. The six largest banks borrowed the rest abroad: about €100 billion by 2007, against less than €16 billion four years earlier.",
                                     "Property prices began to fall in 2007. When the American bank Lehman Brothers failed in September 2008, foreign lenders stopped renewing their loans. Anglo Irish Bank, which had lent mainly to developers, was close to running out of cash. The government promised to stand behind about €440 billion of the banks' debts, more than twice the country's yearly income. Anglo had to be taken over by the state a few months later, and rescuing it cost about €34 billion.",
                                     "The damage did not stop at the banks. Nobody knew how large their losses would be, and for several years they lent as little as they could, to sound firms as well as to weak ones. Unemployment rose from about 5% to 16%. The government needed a loan of €67.5 billion from the European Union and the International Monetary Fund, and it had to cut spending and raise taxes in the middle of a recession. Most of those who lost their jobs had never had anything to do with property."]),
              ('Can rules stop it from happening again?', ["Rules for banks have become much stricter since then. They must finance more of their loans with their owners' capital, so that losses fall on shareholders first, and they must keep enough cash and assets that are easy to sell to survive a month of heavy withdrawals. In the UK ordinary banking has to be kept apart from investment banking. In Ireland the central bank limits the size of mortgages compared with income, to stop the next boom before it starts.",
                                          "Banks have always complained that such rules leave them less to lend to small firms and first-time buyers. In December 2025 the Bank of England's Financial Policy Committee lowered the capital that it thinks UK banks need, from about 14% to 13% of their risk-weighted assets. It expects this to leave more room for lending. Critics fear that rules are being loosened just as memories of the crisis fade. They also warn that much risky lending has moved to private funds, which are watched far less closely than banks.",
                                          "Others think that good supervision matters more than long lists of rules. The Irish banks met the official minimum for capital until 2008. When Silicon Valley Bank collapsed in California in March 2023, its supervisors had found 31 problems that had not been put right. Some economists would let badly run banks fail and protect only small savers, so that lenders look more carefully. Others want central banks to act sooner, by raising interest rates when lending grows too fast. The next crisis, they add, may come from somewhere else."]),
              'Using the data in Extract A (Figure 1), calculate the percentage change in bank loans in Ireland between 2007 and 2010. Give your answer to one decimal place.',
              calc2(fmt(ch, 1, True) + '%', '(223 − 311) ÷ 311 × 100 = %s%%' % fmt((ln[7] - ln[4]) / ln[4] * 100, 2, True), 'the right method with a slip in rounding, or no minus sign; OR €88 billion stated as a fall. 39.5% (divided by 223) scores 0'),
              'Explain how the data in Extract A show that problems in the banking system may have harmed the economy as a whole.',
              ['Lending pays for spending on homes, buildings and equipment, so changes in credit affect AD and output',
               'Figure 1: loans rose two and a half times, from €124 billion in 2003 to €311 billion in 2007, and then fell to €199 billion by 2011',
               'Figure 2: real GDP grew by 5% to 7% a year from 2004 to 2007, while lending was growing fast',
               'Loans stopped growing in 2008, and real GDP fell by 4.5% in that year and by 5.1% in 2009',
               'Growth returned in 2010 but was weak (1.7% and 1.6%) while loans were still falling',
               'Good answers note that cause may run both ways (a recession lowers the demand for loans), that the whole world was in recession in 2009, and that some loans left the banks in 2010 because a state agency bought them'],
              ('B', 'they lent as little as they could', 'With the help of a diagram, explain how the failure of one bank may lead to higher unemployment in the whole economy.'),
              ['Diagram: AD shifts left from AD1 to AD2; real output falls from Y1 to Y2 below normal capacity output',
               'Systemic risk: banks lend to each other and hold similar assets, so losses and fear spread ([[B:Nobody knew how large their losses would be]])',
               'Banks hold on to cash to protect their own liquidity, so credit falls for everyone ([[B:sound firms as well as to weak ones]])',
               'Consumption and investment fall, so AD falls',
               'The demand for labour is derived from the demand for output: unemployment is cyclical ([[B:from about 5% to 16%]])',
               'Negative multiplier and falling house prices and confidence deepen the slump; here higher taxes and spending cuts did so too',
               'If firms close and skills are lost LRAS may fall later (hysteresis)',
               'Good answers explain why the trouble spreads from one bank and why the first effect is on demand'],
              ('C', 'good supervision matters more than long lists of rules', 'Using the data in the extracts and your knowledge of economics, evaluate the view that strict regulation of banks is the best way to prevent financial crises.'),
              ['Definitions: financial crisis, systemic risk, moral hazard, capital and liquidity',
               'Why banks need rules: external costs of failure ([[B:had never had anything to do with property]]), asymmetric information, moral hazard if they expect a rescue',
               "Capital rules: owners bear losses, so banks can survive bad loans ([[C:losses fall on shareholders first]])",
               'Liquidity rules: enough cash to live through a run ([[C:survive a month of heavy withdrawals]])',
               'Keeping ordinary banking separate protects deposits and payments; limits on mortgages act on the boom itself ([[C:stop the next boom before it starts]])',
               'Costs: less lending, slower growth, less competition as small banks cannot afford the rules ([[C:leave them less to lend]]). The claim comes from the banks, so treat it with care',
               'Unintended effects: risk moves to private funds outside the rules ([[C:watched far less closely than banks]])',
               'Government failure: inspectors know less than bankers and may be captured; faults are found but not put right ([[C:31 problems that had not been put right]]); rules may be loosened when memories fade',
               'Alternatives: let banks fail but protect small savers (reduces moral hazard, risks panic); lender of last resort; monetary policy that leans against bubbles. Ireland could not set its own interest rate in the euro area, which makes rules on lending more important there',
               'Compare costs: real GDP fell by 4.5% and then 5.1% (Extract A), so rules that cut lending a little may still pay for themselves',
               'The Irish banks met the minimum for capital, so it matters what the rules are and who checks them, not only how strict they are',
               'Examples: Ireland (2008), Northern Rock (2007), Silicon Valley Bank (2023); Canada, whose closely supervised banks needed no rescue in 2008',
               'Evaluation: strong capital and liquidity rules are necessary, but the best protection combines them with watching the whole system and a believable way for banks to fail',
               'An overall assessment of whether strict regulation of banks is the best way to prevent financial crises'],
              'Real, checked 24 Dec 2026. Loans: Bank for International Settlements (credit to the private non-financial sector by domestic banks). Real GDP: OECD. Ireland: P. Honohan (2023), the Irish Times (2008) and RTÉ (2025). Capital benchmark: Bank of England, November 2026. Silicon Valley Bank: Federal Reserve, April 2023.',
              facts='the Bank for International Settlements and the OECD')
