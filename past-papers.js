/* Real past papers you log (#/past, drawn by v4/past.js): how each paper is set out, the marks you gave yourself, and where Areté is
   too easy or too hard against them. Rules and how to add a paper: docs/past-papers.md.
   Only marks and topics are kept here, never a question's wording. A paper's topics are never shown before it has been marked and compared. */
(function () {
  const A = window.A, P = (A.past = {});

  /* ---------- the papers ----------
     id: [subject, paper, sitting, day on its cover, questions]. Questions are split by |, and each is its parts' marks by topic: "1.7.0:3,1.7.2:2+2"
     is (a) 3 marks on 1.7.0, (b) and (c) 2 marks each on 1.7.2. "-" is a part on no topic Areté has. Economics splits by / instead: see econ() below */
  const M = {
    '2018-1': ['June 2018', 'Wednesday 6 June 2018', '1.5.1:3|1.7.0:3,1.7.2:2+2|1.5.0:4|1.9.0:2,1.9.1:2|1.7.3:5|1.3.1:3+4+3|1.8.2:4+3|1.5.8:1+4|1.7.4:4+5+1|1.8.6:5+1+2|1.4.6:6+1+3|1.6.1:4+2+4|1.8.4:7|1.3.2:2+3,1.2.2:5'],
    '2018-2': ['June 2018', 'Wednesday 13 June 2018', '1.2.7:2+1+3|1.10.3:2,1.10.1:3|1.1.0:2,1.2.6:3|1.4.2:4,1.4.1:3|1.9.2:3+2+1|1.2.5:3+2,1.5.6:1|1.5.3:4,1.5.6:5|1.2.10:3+3+1|1.7.0:5|1.8.6:5+2+1|1.2.9:4,1.7.2:3|1.5.7:3,1.5.6:6|1.8.7:10|1.6.6:1,1.7.3:4,1.6.6:4+1'],
    '2019-1': ['June 2019', 'Wednesday 5 June 2019', '1.2.5:3|1.9.0:2,1.5.1:3|1.7.3:4,1.7.2:1|1.4.6:4+1+1|1.2.2:3+3,1.2.8:4|1.5.5:6,1.5.6:2|1.6.1:4+2+1|1.8.2:4+4+2|1.6.3:3+2|1.1.0:4+2|1.4.4:2+1+4|1.7.3:4,1.2.6:2,1.5.8:3+1|1.2.6:3,1.8.5:8|1.7.4:2,1.5.1:2,1.7.4:3'],
    '2019-2': ['June 2019', 'Wednesday 12 June 2019', '1.2.0:3|1.9.3:3+1|1.5.0:1+2|1.3.2:6|1.8.3:3|1.2.7:2+4+1+3|1.2.10:1+3+1+2|1.4.4:3,1.4.2:3|1.6.5:3+3+3|1.10.4:2+2+2|1.7.4:5,1.9.0:2,1.9.1:2+2|1.5.7:4,1.5.6:3|1.7.2:4+4+2|1.8.4:6,1.8.6:2+7'],
    '2020-1': ['October 2020', 'Wednesday 7 October 2020', '1.4.6:3+2|1.6.4:3|1.10.2:2,1.10.4:2|1.2.7:2+3|1.4.5:3+3|1.5.5:3,1.5.8:1+3|1.2.4:5|1.6.1:2|1.7.3:3,1.7.2:3,1.2.7:3|1.8.4:4,1.8.5:6|1.3.1:4,1.5.0:4|1.5.7:3,1.5.6:5|1.4.1:3+1,1.4.2:3|1.7.5:3,1.8.6:5+2|1.7.4:4,1.7.0:3|1.1.0:4'],
    '2020-2': ['October 2020', 'Wednesday 14 October 2020', '1.9.3:3+1+1|1.10.3:3|1.6.3:3+2|1.4.0:3|1.6.4:4|1.2.9:3,1.8.2:4|1.7.3:4,1.7.2:3,1.9.1:3|1.8.1:6|1.6.1:4+2|1.5.7:4,1.5.6:4|1.2.6:2+2+3|1.3.2:3+3+5|1.2.7:1,1.7.3:3,1.2.4:2|1.3.1:3+4|1.4.4:4+4|1.1.0:4'],
    '2021-1': ['October 2021', 'Wednesday 6 October 2021', '1.2.5:3|1.2.2:2+2|1.4.1:3+2+1|1.7.3:4,1.9.1:3,1.9.0:2|1.4.5:1+3+2|1.10.2:2,1.5.0:3|1.3.1:4+5|1.6.6:4+2,1.6.4:3|1.2.9:4,1.4.6:7|1.5.7:4,1.5.6:4|1.9.3:3,1.8.7:5|1.2.10:5+3+1|1.3.2:3|1.7.3:4|1.1.0:2+4'],
    '2021-2': ['October 2021', 'Wednesday 13 October 2021', '1.4.3:2+2|1.2.7:1+2+2|1.6.3:3|1.5.1:3|1.7.0:3,1.7.2:4|1.5.0:1+2+2|1.7.2:4+1,1.8.2:4|1.7.4:4+5|1.4.4:3|1.6.5:2+3+1|1.2.6:4,1.2.4:4,1.2.8:2|1.8.4:3+4|1.7.4:3+3|1.7.5:4,1.8.6:6+2|1.5.5:3,1.5.8:3+4+1'],
    '2022-1': ['June 2022', 'June 2022', '1.2.8:1+1+2|1.2.5:3|1.3.1:3+2|1.8.3:1+2|1.2.10:4+2|1.2.6:1,1.2.4:2,1.2.6:3|1.1.0:3+2|1.7.3:1+4,1.9.1:3|1.10.1:2,1.10.4:4|1.6.1:1+3+4|1.2.5:2+5|1.8.7:5|1.4.3:3+2+1+1|1.5.5:4,1.5.6:4|1.7.2:4+4+2|1.3.2:5,1.8.2:4'],
    '2022-2': ['June 2022', 'June 2022', '1.2.6:4|1.6.0:2,1.6.4:2|1.4.1:2,1.4.2:2|1.7.0:3|1.9.3:3,1.6.3:3|1.7.1:4,1.9.0:1,1.9.2:2|1.4.6:4+1|1.8.2:6|1.5.8:4+1|1.2.7:2+2+1+3|1.1.0:4|1.7.3:3,1.2.2:3|1.10.4:3+3|1.2.9:3,1.8.6:5+2|1.4.4:3,1.5.6:2,1.4.4:5|1.7.4:5,1.3.2:2,1.2.2:5'],
    '2023-1': ['June 2023', 'Tuesday 6 June 2023', '1.8.1:4|1.2.5:2+4|1.10.1:1+2|1.5.1:3,1.3.0:2|1.9.3:3+3|1.6.3:1+2+3|1.2.7:1+3+2+2|1.5.0:2+2+6|1.4.4:2+5|1.3.1:3+6|1.6.5:2+3+2|1.7.0:5|1.2.10:3+1,1.5.8:2+1|1.1.0:4|1.7.3:5,1.9.0:2,1.9.1:1+3+2'],
    '2023-2': ['June 2023', 'Tuesday 13 June 2023', '1.7.0:2,1.7.2:2|1.4.1:3,1.4.2:3|1.6.3:3+2|1.6.6:1+3|1.7.2:2,1.8.1:3|1.10.3:2,1.10.4:4|1.7.4:4,1.3.0:3|1.5.5:3+3|1.3.2:3,1.7.4:4|1.2.9:3,1.8.5:4|1.7.5:3,1.8.6:5+2|1.2.10:2+2,1.2.6:5,1.2.10:1|1.4.6:4+4,1.8.4:5|1.5.4:3,1.5.6:4|1.1.0:3'],
    '2024-1': ['June 2024', 'Tuesday 4 June 2024', '1.2.5:3|1.4.6:3+1|1.9.0:2,1.7.1:2,1.9.2:2|1.7.0:3|1.7.3:3,1.7.2:3|1.2.6:2+2+2|1.8.6:3+3+2|1.2.7:2+3+3,1.2.2:3|1.4.4:3+3|1.7.2:1+3,1.8.2:5|1.5.0:4|1.5.5:3,1.5.8:2+2+4|1.8.4:4+4|1.7.5:1,1.8.6:5+2+1|1.2.2:2,1.1.0:4'],
    '2024-2': ['June 2024', 'Tuesday 11 June 2024', '1.7.0:3,1.7.2:2|1.4.3:1+2+2|1.2.8:4|1.4.1:2,1.4.2:3|1.5.1:3|1.7.3:2,1.7.1:2,1.9.1:3|1.10.3:1,1.10.4:4|1.5.3:3,1.5.6:4|1.2.10:4+1+2|1.7.4:5,1.3.3:1|1.8.7:5|1.2.9:2,1.8.6:5+3+2|1.6.5:4+2+2+1|1.3.1:3+5|1.7.4:5,1.3.0:2,1.2.2:5'],
    '2025-1': ['June 2025', 'Wednesday 4 June 2025', '1.2.8:1+1+2|1.3.1:3+2|1.4.3:2+3|1.2.5:3+2|1.8.3:1+2|1.2.10:4+1+2|1.2.6:2,1.2.4:3,1.2.8:2|1.1.0:1+4|1.6.4:2,1.7.3:4,1.9.1:3|1.10.2:2,1.10.4:4|1.6.1:4+3+1|1.2.5:2+2+4|1.8.4:5|1.5.5:3,1.5.6:4|1.5.0:4,1.7.2:3+2|1.8.4:4,1.8.2:3'],
    '2025-2': ['June 2025', 'Thursday 12 June 2025', '1.2.5:3|1.8.1:4|1.6.4:2|1.5.0:2+3|1.3.2:2+2+3|1.5.1:2+2+2|1.2.9:4|1.7.2:4+1,1.2.6:4|1.6.1:2+3+2+1|1.7.5:2,1.8.6:5+2|1.2.10:3+3+2+1+2|1.2.6:2+2+4|1.5.2:1,1.5.6:2|1.10.4:3+5|1.7.3:5,1.8.4:5+3']
  };
  const CS = { PF: 'Programming fundamentals', PP: 'Procedural programming', OO: 'Object-oriented programming', RE: 'Recursion', TD: 'Testing and debugging', AL: 'Algorithms', SE: 'Searching algorithms', SO: 'Sorting algorithms', GR: 'Graph and path algorithms', BO: 'Complexity and Big O', DS: 'Data structures', SQ: 'Stacks and queues', LL: 'Linked lists', TR: 'Trees', HT: 'Hash tables', CA: 'Computer architecture', OS: 'Operating systems', SD: 'Software development', DB: 'Databases and SQL', DR: 'Data representation', BL: 'Boolean logic', NW: 'Networks', CY: 'Cyber security', LE: 'Legal and ethical issues' };
  const C = {
    '2017-1': ['June 2017', 'Friday, 16 June 2017', 'HT:1+2+2|OO:4+2|SD:3+2+4+5|BL:4+4|SD:4+2|PP:2+2,DR:4|BL:4,DR:3|PF:3+4|SO:9|BO:5+2|TR:3+1+2|PF:3+4|PF:10'],
    '2017-2': ['June 2017', 'Thursday, 22 June 2017', 'DB:4+2+2+2|CA:6|CA:3+4|CA:6|NW:4+4|DR:3+4+3+3|DB:4+3|OS:4,DB:6|DB:3+6|CY:6|DR:3+5|OS:10'],
    '2018-1': ['June 2018', 'Monday, 11 June 2018', 'BL:4|SD:2+4+2|SD:4+2|BL:1+1+1+5|PP:4|GR:2+3+2|SQ:5+2+2|PF:5|PF:2+2|AL:9|TR:3+1+2|BO:1+1+3+2+3|SD:4+1|SD:15'],
    '2018-2': ['June 2018', 'Friday, 15 June 2018', 'DB:2+3+3|DR:2+2|DB:2+4+5|OS:6|NW:2+3+3+3|CA:1+3|CA:8|DR:2+3+2+2|OS:2+2+1|DB:6+4|CA:6+6+4|OS:2+6'],
    '2019-1': ['June 2019', 'Monday, 3 June 2019', 'PF:4+2|BO:5+3+2|BL:5+5|TD:6|PP:4+4+2+2|BL:6|DR:3|PF:5|SO:7|TD:2+2|TD:4|SQ:2+3+2|TR:3+3+1|LE:13'],
    '2019-2': ['June 2019', 'Tuesday, 11 June 2019', 'CA:2+3|DR:3+3+3+1|OS:6|NW:9|CA:6|OS:2+2+2|OS:7|DB:4+2|DB:2+3+3+2|DB:3+5|OS:7|OS:5+4|CY:11'],
    '2020-1': ['October 2020', 'Wednesday, 7 October 2020', 'RE:4+2|BL:5+5|PF:8|BL:2+6|BO:5+2+4|PF:5|TR:2+3,DS:4|SD:8|OO:4+4+2|SE:9|TD:4|SD:12'],
    '2020-2': ['October 2020', 'Tuesday, 13 October 2020', 'OS:4+3|DB:4+4|CA:6|DB:2+2+2+2+2|NW:2+1+2|NW:2+2+4+2|DR:4+2|CA:2+2|DB:8|HT:1+3+2|CY:8+2+2|DB:9|OS:9'],
    '2021-1': ['October 2021', 'Wednesday, 6 October 2021', 'LL:4+2+2|SD:8|BO:5+2+4|BL:5+5|CY:8|PF:6|TR:3+3+3|SD:2+2+2+2|DR:3|SO:9|BL:4+4|PF:12'],
    '2021-2': ['October 2021', 'Tuesday, 12 October 2021', 'OS:4|DB:3+4+2|CA:6+4+2|DB:4+2+2+2|OS:4+4|DB:6|CA:2+4|OS:2+4|NW:9|DR:4+3+3+3|NW:6+2|CY:9'],
    '2022-1': ['June 2022', 'Monday, 13 June 2022', 'HT:4,DS:2+2|BL:5+5|BO:5+4+2|PP:2+2|LE:8|PF:2+2+2+2+2|PF:6|SD:8|SD:6|SO:9|PF:8|LE:12'],
    '2022-2': ['June 2022', 'Friday, 24 June 2022', 'DR:4|DR:3+2+2+3+3|DB:6|DB:4+3+4|DB:4+2+2+2|OS:4+6|CA:6|NW:6|OS:6,DR:4|NW:3,CY:6|CA:6|CY:9'],
    '2023-1': ['June 2023', 'Monday, 12 June 2023', 'AL:2+2|BL:6+4|SD:4+4|BL:4+4|BO:5+2+4|PF:5+4|LL:2+3,SQ:4|LE:8|DR:6|SO:9|SD:6|LE:12'],
    '2023-2': ['June 2023', 'Monday, 19 June 2023', 'CA:3+4|DB:4+2|DB:6+3+4|CA:6|OS:4+4|HT:2+4+2|DB:4+1+1+2+2|DR:4+3+3+3|CY:3+3|NW:2+4|NW:4+4|OS:9'],
    '2024-1': ['June 2024', 'Monday, 10 June 2024', 'LL:4,HT:4+2+2|BL:6|LE:4+4|PF:8|BL:5+5|TD:3+3|BO:5+4+2|AL:9|SD:2+2+2|SD:4|PF:4+4|SD:12'],
    '2024-2': ['June 2024', 'Tuesday, 18 June 2024', 'CA:2+6|DR:3+2+2+3|NW:4|DB:2+3+4+3|DB:1+1+2+2+4|CY:4+3+3|OS:6|DB:4+6|CA:6|CY:4+4+4|CA:2+2|OS:8'],
    '2025-1': ['June 2025', 'Wednesday, 11 June 2025', 'TR:3+1+1+1+4|PF:6|SO:1+6|BL:5+4|BL:5+4|GR:2+3+2|SQ:3+1|BO:5+2|SD:6+6|SE:5+2|LE:2+8|SD:12'],
    '2025-2': ['June 2025', 'Wednesday, 18 June 2025', 'CA:6+4|DR:4+2+2+4|DR:3+3|CA:4+6|DR:2+2|NW:6|DB:4+4,DR:4,NW:2|DB:2+3+2+3|DB:3+5|NW:4|DB:2+4|CY:10']
  };
  const EC = { ME: 'Economic methodology and the economic problem', ID: 'Individual economic decision making', PD: 'Price determination in a competitive market', EL: 'Elasticity', PC: 'Production, costs and revenue', PM: 'Perfect competition and monopoly', MS: 'Market structures', LM: 'The labour market', IW: 'Income and wealth distribution', MF: 'Market failure', GI: 'Government intervention', EP: 'Measures of economic performance', AD: 'Aggregate demand and supply', EG: 'Economic growth', OB: 'Macroeconomic objectives and policy', MP: 'Financial markets and monetary policy', FP: 'Fiscal policy', SS: 'Supply-side policies', IE: 'The international economy' };
  // Papers 1 and 2: Context 1 / Context 2 (2, 4, 9 and 25 marks), then three essays (15 and 25). Paper 3: thirty 1-mark questions / 10, 15 and 25 marks
  const E = {
    '2018-1': ['June 2018', 'Tuesday 5 June 2018', 'MS MS MS GI/LM LM LM LM/MF GI/IW IW/PC PC'],
    '2019-1': ['June 2019', 'Monday 20 May 2019', 'PD PD PD GI/PD PD PC GI/ID ID/PC MS/EL LM'],
    '2019-2': ['June 2019', 'Thursday 23 May 2019', 'EP EP AD EG/FP FP FP FP/IE IE/MP MP/OB OB'],
    '2021-1': ['November 2021', 'November 2021', 'MS MS MS MS/LM LM LM LM/PM PM/EL ID/PC MS'],
    '2021-2': ['November 2021', 'November 2021', 'FP FP AD FP/OB MP SS IE/IE IE/AD AD/MP OB'],
    '2021-3': ['November 2021', 'November 2021', 'LM SS MF OB EP ME MP MF GI FP MF AD ID MP LM PM EP GI AD PC MS EG PC PD EG MP LM EP IE AD/MF MF GI'],
    '2022-1': ['June 2022', 'June 2022', 'LM LM LM LM/MS MS MS MS/PD GI/MF GI/IW IW'],
    '2022-2': ['June 2022', 'June 2022', 'EP IE IE IE/OB OB AD OB/IE IE/EG SS/IE IE'],
    '2022-3': ['June 2022', 'June 2022', 'ME ID ME EP EP FP MF EL MS MP MP AD IE EL AD IW FP SS MS PM ID EG EP MS MP MP LM LM EP LM/MS PD GI'],
    '2023-1': ['June 2023', 'Thursday 18 May 2023', 'PD PD MF GI/LM IW LM IW/MS GI/LM LM/MS GI'],
    '2023-2': ['June 2023', 'Monday 22 May 2023', 'FP EP FP FP/MP MP AD MP/IE IE/AD OB/EG EG'],
    '2023-3': ['June 2023', 'Monday 5 June 2023', 'PD ME EL EP AD MP ID PM MS AD EG MP PC PC MS OB FP MP PD MF IE IE IE GI LM LM IW SS MP FP/EP PD FP'],
    '2024-1': ['June 2024', 'Wednesday 15 May 2024', 'PD PD PD GI/LM LM LM LM/MF GI/MS MS/PC GI'],
    '2024-2': ['June 2024', 'Monday 20 May 2024', 'EP EP AD SS/EP EP EG IE/EG MP/OB OB/AD FP'],
    '2025-2': ['June 2025', 'Monday 19 May 2025', 'IE IE IE IE/EP EP AD IE/FP FP/SS OB/EP EG'],
    '2025-3': ['June 2025', 'Thursday 5 June 2025', 'ID ME ME AD OB GI PC PC PD AD EG EP EL PD MS OB MP MP PM MS LM LM IW IE IE SS GI MF OB EP/PC IE GI']
  };

  const NAME = { maths: ['Pure Mathematics 1', 'Pure Mathematics 2'], cs: ['Programming and System Development', 'Computer Architecture, Data, Communication and Applications'], econ: ['Markets and Market Failure', 'National and International Economy', 'Economic Principles and Issues'] };
  const REF = { maths: (n) => '9MA0/0' + n, cs: (n) => `A500U${n}0-1`, econ: (n) => '7136/' + n };
  const parts = (s, name) => s.split('|').map((q) => q.split(',').flatMap((x) => { const [t, m] = x.split(':'); return m.split('+').map((n) => ({ of: +n, t: name(t) })); }));
  const econ = (s, no) => {
    const g = s.split('/').map((x) => x.split(' ').map((t) => EC[t]));
    return no === 3 ? [...g[0].map((t) => [{ of: 1, t }]), ...g[1].map((t, i) => [{ of: [10, 15, 25][i], t }])] : g.flatMap((l, i) => l.map((t, j) => [{ of: i < 2 ? [2, 4, 9, 25][j] : [15, 25][j], t }]));
  };
  const make = (sid, L, qs) => Object.keys(L).map((k) => { const no = +k.slice(-1), [when, day, s] = L[k]; return { id: `${sid}-${k}`, sid, no, ref: REF[sid](no), name: NAME[sid][no - 1], title: `${when}, ${sid === 'cs' ? 'Component' : 'Paper'} ${no}`, day, of: sid === 'econ' ? 80 : 100, mins: sid === 'cs' ? 165 : 120, pick: sid === 'econ' && no < 3, qs: qs(s, no) }; });
  P.LIST = [...make('maths', M, (s) => parts(s, (c) => c)), ...make('cs', C, (s) => parts(s, (c) => CS[c])), ...make('econ', E, econ)];
  // where the "Total Marks" box is on each front cover, down the page in hundredths of its height
  const BOX = { 2018: 40, 2019: 40.1, 2020: 40.1, 2021: 43.1, 2022: 40.5, 2023: 43.6, 2024: 43.6, 2025: 43.6 };
  P.boxAt = (x) => BOX[x.id.slice(6, 10)];
  P.SUBJECTS = ['maths', 'cs', 'econ'];
  P.get = (id) => P.LIST.find((x) => x.id === id);
  P.of = (sid) => P.LIST.filter((x) => x.sid === sid).reverse(); // newest first
  // the topic a part is on: Maths is kept by its number (1.7.2), the others by name
  P.topicOf = (x, t) => { const s = A.subject(x.sid), l = s ? s.topics : []; return (x.sid === 'maths' ? l.find((z) => z.name.startsWith(t + ' ')) : l.find((z) => z.name === t)) || null; };

  /* ---------- your marks: A.state.past, one record for each paper ----------
     { id, at (when you compared it), day (the day you sat it), m: [[mark or null for each part] for each question], c, e (the context and essay you chose) } */
  P.rec = (id) => (A.state.past || []).find((z) => z.id === id) || null;
  // a paper opened for the first time isn't kept until it has a mark in it
  P.open = (id) => { const x = P.get(id); return x && (P.rec(id) || { id, at: 0, day: A.dayKey(), m: x.qs.map((q) => q.map(() => null)), c: 0, e: 0 }); };
  P.keep = (z) => { if (!P.rec(z.id)) A.state.past = (A.state.past || []).concat(z); A.save(); };
  P.drop = (id) => { A.state.past = (A.state.past || []).filter((z) => z.id !== id); };
  // the questions you had to answer, by place in the paper
  P.asked = (x, z) => (x.pick ? [0, 1, 2, 3].map((i) => i + 4 * z.c).concat(8 + 2 * z.e, 9 + 2 * z.e) : x.qs.map((_, i) => i));
  P.total = (x, z) => P.asked(x, z).reduce((a, i) => a + z.m[i].reduce((b, v) => b + (v || 0), 0), 0);
  P.gap = (x, z) => { for (const i of P.asked(x, z)) { const j = z.m[i].findIndex((v) => v == null); if (j >= 0) return [i, j]; } return null; };

  /* ---------- the comparison ---------- */
  P.DAYS = 56; P.GAP = 15; P.REAL = 5; P.OURS = 10; // eight weeks, 15 points, and the fewest marks on each side worth judging by
  // your marks by topic on exam style questions in the eight weeks up to the day you sat the paper. A question no longer in the bank
  // can't say its style, so it is left out, and so are drills
  P.ours = (day) => {
    const end = A.fromKey(day) + A.DAY / 2, from = end - P.DAYS * A.DAY, by = {}, bank = new Map(A.state.questions.map((q) => [q.id, q]));
    (A.state.papers || []).forEach((z) => {
      if (z.drill || z.ts < from || z.ts >= end) return;
      (z.qres || []).forEach((r) => { const q = bank.get(r.id), t = r.topicId || z.topicId; if (!q || !r.marks || A.styleOf(q) !== 'exam') return; const o = by[t] = by[t] || { got: 0, of: 0 }; o.got += r.got; o.of += r.marks; });
    });
    return by;
  };
  const verdict = (r) => (r.of < P.REAL || r.ourOf < P.OURS ? 'few' : r.ours - r.real >= P.GAP ? 'easy' : r.real - r.ours >= P.GAP ? 'hard' : 'ok');
  // one row for each topic on the paper, in the order they come up
  P.compare = (id) => {
    const x = P.get(id), z = P.rec(id), by = new Map(); if (!x || !z) return []; const mine = P.ours(z.day);
    P.asked(x, z).forEach((i) => x.qs[i].forEach((p, j) => {
      const t = P.topicOf(x, p.t); if (!t) return;
      const r = by.get(t.id) || { tid: t.id, name: t.name.replace(/^[\d.]+ /, ''), qs: [], got: 0, of: 0 };
      if (!r.qs.includes(i + 1)) r.qs.push(i + 1); r.got += z.m[i][j] || 0; r.of += p.of; by.set(t.id, r);
    }));
    return [...by.values()].map((r) => { const o = mine[r.tid] || { got: 0, of: 0 }; r.ourGot = o.got; r.ourOf = o.of; r.real = Math.round(100 * r.got / r.of); r.ours = o.of ? Math.round(100 * o.got / o.of) : null; r.k = verdict(r); return r; });
  };
  P.done = () => (A.state.past || []).filter((z) => z.at && P.get(z.id));
  // how many of your compared papers say the same about a topic: { 'topic id|easy': 2 }
  P.times = () => { const n = {}; P.done().forEach((z) => P.compare(z.id).forEach((r) => { const k = r.tid + '|' + r.k; n[k] = (n[k] || 0) + 1; })); return n; };

  /* ---------- what to fix: a Brain note, which Claude can also read through the connector. Gives back its words to copy ---------- */
  P.NOTE = 'Past papers against Areté';
  P.note = () => {
    const seen = {}; P.done().forEach((z) => { const x = P.get(z.id); P.compare(z.id).forEach((r) => { if (r.k !== 'easy' && r.k !== 'hard') return; const k = r.tid + r.k, s = seen[k] = seen[k] || { r, x, l: [] }; s.l.push(`${x.title}: real ${r.got}/${r.of} (${r.real}%), Areté ${r.ourGot}/${r.ourOf} (${r.ours}%)`); }); });
    const line = (s) => `- **${A.subject(s.x.sid).name}, ${s.r.name}** (${s.l.length > 1 ? 'firm, ' + s.l.length + ' papers' : 'a hint, one paper'})\n${s.l.map((t) => '  - ' + t).join('\n')}`;
    const list = (k) => Object.values(seen).filter((s) => s.r.k === k).sort((a, b) => b.l.length - a.l.length).map(line).join('\n') || 'None.';
    const body = `#claude #bank\n\nMarks on real past papers against exam style marks in Areté on the same topic, from the ${P.DAYS / 7} weeks before each paper. A gap of ${P.GAP} points or more counts. One paper is a hint, two make it firm.\n\n## Areté is too easy\n${list('easy')}\n\n## Areté is too hard\n${list('hard')}\n\n## What to do\nFor the firm ones, compare the topic's exam style questions with the real ones and change those that don't match. Leave the hints until a second paper agrees.`;
    const n = A.brain.byTitle(P.NOTE); if (n) { n.body = body; n.updated = Date.now(); A.save(); } else A.brain.create(P.NOTE, body);
    return body.replace(/^#claude #bank\n\n/, '');
  };
})();
