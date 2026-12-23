from kit import *

TOPIC = 'Fiscal policy'
SLUG = 'fiscal-policy'
T = 'fiscal'

_ad_right = axes('Higher growth: AD shifts right from AD1 to AD2, real GDP rises from Y1 to Y2',
                 'Real GDP', 'Price level',
                 [line('SRAS', 'SRAS', *S1, C_S), line('AD1', 'AD1', *D1), line('AD2', 'AD2', *D_RIGHT, C_NEW)],
                 [eq('E1', 'SRAS', 'AD1', 'P1', 'Y1'), eq('E2', 'SRAS', 'AD2', 'P2', 'Y2')], [('AD1', 'AD2')])

CARDS = [
    B('Define fiscal policy.', 'The use of government spending, taxation and the budget balance to influence the economy.', 'econ', 'def', T),
    B('What is the difference between a budget deficit and the national debt?', 'A budget deficit is when government spending exceeds tax revenue in one year. The national debt is the total stock of government borrowing built up over time.', 'econ', 'def', T, 'deficit'),
    B('What is the difference between a cyclical and a structural budget deficit?', 'A cyclical deficit is caused by the economic cycle and disappears when the economy recovers. A structural deficit remains even when the economy is at its trend level of output.', 'econ', 'def', T, 'deficit'),
    B('Define automatic stabilisers.', 'Tax revenue and welfare spending that change with the economic cycle without any government decision: in a recession tax revenue falls and benefit spending rises, supporting AD.', 'econ', 'def', T),
    B('Define a progressive tax.', 'A tax where the average rate of tax rises as income rises. Example: UK income tax.', 'econ', 'def', T, 'taxes'),
    B('Define a regressive tax.', 'A tax where the average rate of tax falls as income rises, so it takes a larger share of a poor person\'s income. Example: VAT.', 'econ', 'def', T, 'taxes'),
    B('Define a proportional tax.', 'A tax where the average rate of tax stays the same at every level of income.', 'econ', 'def', T, 'taxes'),
    B('What is the difference between a direct and an indirect tax?', 'A direct tax is a tax on income or wealth, such as income tax. An indirect tax is a tax on spending, such as VAT.', 'econ', 'def', T, 'taxes'),
    S('Name four principles of a good tax.', ['Equitable: based on ability to pay', 'Certain: the taxpayer knows how much and when to pay',
                                               'Convenient to pay', 'Economical: cheap to collect compared with the revenue it raises'], 'econ', 'recall', T, 'taxes'),
    B('What does the Office for Budget Responsibility do?', 'Set up in 2010, it independently forecasts the economy and the public finances and judges whether the government is on course to meet its fiscal rules.', 'econ', 'def', T),
    S('Why does faster economic growth reduce the budget deficit?', ['Income tax, corporation tax and VAT receipts rise', 'Fewer people claim unemployment benefits', 'So the cyclical deficit shrinks'], 'econ', 'diagram', T, dia=_ad_right),
    B('Evaluation: why may growth not remove a budget deficit?', 'Growth cuts only the cyclical deficit. A structural deficit stays until the government changes spending and taxes.', 'econ', 'eval', T),
    B('When does the national debt as a percentage of GDP rise?', 'When the debt grows faster than nominal GDP.', 'econ', 'def', T),
    S('Name four causes of a rise in the national debt as a percentage of GDP.', ['A recession', 'Crisis spending such as the furlough scheme from 2020', 'Higher interest rates raising debt interest payments', 'An ageing population raising pension and health spending'], 'econ', 'recall', T),
    S('Name four consequences of a large national debt.',
      ['High debt interest payments have an opportunity cost: less spending on public services',
       'Crowding out: government borrowing raises interest rates and cuts private investment',
       'Future generations face higher taxes to repay it',
       'Markets may lose confidence, raising bond yields'], 'econ', 'recall', T, 'deficit'),
    B('Define crowding out.', 'When higher government borrowing raises interest rates, so private sector investment and consumption fall.', 'econ', 'def', T),
    B('Evaluation: why may raising tax rates fail to raise revenue?', 'Higher rates cut the incentive to work and invest, so revenue can fall: the Laffer curve.', 'econ', 'eval', T),
    B('Evaluation: why may a tax rise cut the budget deficit by less than expected?', 'It cuts AD and growth, so receipts from other taxes fall.', 'econ', 'eval', T),
    B('Evaluation: why does a cyclical deficit not need tax rises?', 'Growth will cut it through automatic stabilisers.', 'econ', 'eval', T),
    B('Evaluation: what is the drawback of raising VAT to cut a deficit?', 'VAT is regressive and raises inflation.', 'econ', 'eval', T),
]
