from kit import *

TOPIC = 'Financial markets and monetary policy'
SLUG = 'financial-markets-monetary-policy'
T = 'monetary'

CARDS = [
    S('Name the four functions of money.', ['Medium of exchange', 'Store of value', 'Unit of account', 'Standard of deferred payment'], 'econ', 'recall', T, 'money'),
    B('What is the difference between narrow money and broad money?', 'Narrow money is notes, coins and bank balances that can be spent at once. Broad money is narrow money plus less liquid deposits such as savings accounts.', 'econ', 'def', T, 'money'),
    B('Define the money market, the capital market and the foreign exchange market.', 'The money market lends and borrows for the short term, under a year. The capital market raises long-term finance through shares and bonds. The foreign exchange market trades currencies.', 'econ', 'def', T, 'markets'),
    B('What is the difference between debt finance and equity finance?', 'Debt is borrowing, through loans and bonds, that must be repaid with interest. Equity is selling shares, which gives the buyer part ownership and a share of profits.', 'econ', 'def', T, 'markets'),
    Z('Bond yield = {{c1::annual coupon}} ÷ {{c2::market price of the bond}} × 100. When a bond\'s price rises, its yield {{c3::falls}}.', 'econ', 'method', T, 'bonds'),
    S('A bond with a face value of £100 pays a coupon of £5 a year. Its market price falls to £80. Calculate its yield.',
      ['Yield = 5 ÷ 80 × 100', '6.25%'], 'econ', 'calc', T, 'bonds'),
    S('Name three roles of commercial banks.', ['Accept deposits', 'Lend to households and firms', 'Run the payments system'], 'econ', 'recall', T, 'banks'),
    B('How do commercial banks create money?', 'A new loan creates a new deposit, so bank lending adds to the money supply.', 'econ', 'chain', T, 'banks'),
    B('Which three aims must a commercial bank balance?', 'Liquidity, profitability and security.', 'econ', 'def', T, 'banks'),
    S('Explain the conflict between liquidity and profitability for a commercial bank.',
      ['Liquid assets such as cash earn little', 'Loans earn the most but are the least liquid', 'So more lending raises profit but raises the risk of running out of cash'], 'econ', 'recall', T, 'banks'),
    S('Name five functions of the Bank of England.',
      ['Setting monetary policy', 'Banker to the government', 'Banker to the commercial banks', 'Lender of last resort', 'Regulating banks to keep the financial system stable'],
      'econ', 'recall', T, 'central-bank'),
    B('Who sets Bank Rate in the UK and what is its target?', 'The Monetary Policy Committee of the Bank of England, nine members, sets Bank Rate to meet the government\'s target of 2% CPI inflation.', 'econ', 'def', T, 'central-bank'),
    S('How does a rise in Bank Rate reduce consumption?', ['Borrowing is dearer and saving more rewarding', 'Higher mortgage payments cut disposable income', 'Falling house prices cut household wealth'], 'econ', 'chain', T, 'transmission'),
    B('How does a rise in Bank Rate affect investment?', 'Investment falls because projects cost more to finance.', 'econ', 'chain', T, 'transmission'),
    S('How does a rise in Bank Rate work through the exchange rate?', ['Hot money flows in, so the pound appreciates', 'Exports become dearer and imports cheaper, so net exports fall', 'Cheaper imports also cut cost-push inflation'], 'econ', 'chain', T, 'transmission'),
    B('Evaluation: how long does a change in Bank Rate take to have its full effect on inflation?', 'Up to about two years: a time lag.', 'econ', 'eval', T, 'transmission'),
    B('Define quantitative easing.', 'The central bank creates new money to buy assets, mainly government bonds, from financial institutions, to raise the money supply and lower long-term interest rates.', 'econ', 'def', T, 'qe'),
    S('Explain how quantitative easing can raise aggregate demand.',
      ['The Bank of England creates money to buy bonds', 'Bond prices rise, so yields and long-term interest rates fall', 'Asset prices and wealth rise', 'Consumption and investment rise, so AD shifts right'], 'econ', 'recall', T, 'qe'),
    B('UK example of quantitative easing.', 'The Bank of England began QE in March 2009 and had bought £895bn of assets by the end of 2021. It cut Bank Rate to 0.1% in March 2020.', 'econ', 'example', T, 'qe'),
    B('Define forward guidance.', 'When the central bank tells markets how it expects to set interest rates in future, to shape expectations and borrowing decisions now.', 'econ', 'def', T, 'central-bank'),
    B('What was the Funding for Lending Scheme?', 'A Bank of England scheme from 2012 that gave banks cheap funding if they increased lending to households and firms.', 'econ', 'def', T, 'central-bank'),
    S('Name the three UK financial regulators and what each does.',
      ['Prudential Regulation Authority: keeps each bank and insurer safe', 'Financial Policy Committee: watches for risks to the whole financial system', 'Financial Conduct Authority: protects consumers and keeps markets fair'], 'econ', 'recall', T, 'regulation'),
    B('Why can banks fail?', 'Banks borrow short and lend long: deposits can be withdrawn at once but loans are tied up for years. If many depositors withdraw at once, the bank runs out of liquidity. If many loans go bad, it runs out of capital.', 'econ', 'def', T, 'regulation'),
    B('Define moral hazard in the banking system.', 'When banks take bigger risks because they expect the state to rescue them if they fail.', 'econ', 'def', T, 'regulation'),
    B('Define systemic risk.', 'The risk that the failure of one bank spreads to others and the whole financial system, cutting lending in the real economy.', 'econ', 'def', T, 'regulation'),
]
