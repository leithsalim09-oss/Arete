// Economics cards: plain definitions for the topics after the February mock. One term a card: type the definition, or pick the term if it was missed.
// Format: docs/play-card-format.md
CARDS.push(
{
  id: "ec-word-positive",
  name: "Positive statement",
  subj: "econ",
  topic: "Economic methodology and the economic problem",
  start: "Q",
  why: "It can be false and still be positive. What counts is that you can test it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A statement that can be tested against evidence to see if it is true.",options: ["Positive statement","Normative statement","Value judgement","Economic model"],answer: 0,why: "It can be false and still be positive. What counts is that you can test it."}],
  Q: [{kind: "type",prompt: "Define a positive statement. [2]",points: [{text: "It can be tested",ways: [[["test*","prov*","check*","verif*","true","false"]]],not: ["cannot","can't","cant","not be","based opinion"]},{text: "Against evidence",ways: [[["evidence","fact*","data","objective*","true","false"]]]}],model: "A statement that can be tested against evidence to see if it is true."}]
},
{
  id: "ec-word-normative",
  name: "Normative statement",
  subj: "econ",
  topic: "Economic methodology and the economic problem",
  start: "Q",
  why: "Look for should, ought, fair and too much.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A statement of opinion about what ought to be, which cannot be tested.",options: ["Normative statement","Positive statement","Testable hypothesis","Economic model"],answer: 0,why: "Look for should, ought, fair and too much."}],
  Q: [{kind: "type",prompt: "Define a normative statement. [2]",points: [{text: "An opinion about what ought to be",ways: [[["opinion*","ought","should","value judgement*","value judgment*","subjective","belief*","fair*"]]],not: ["factual statement","not an opinion","not opinion"]},{text: "It cannot be tested",ways: [[["cannot","can't","cant","not","impossible","unable","no"],["test*","prov*","verif*","evidence","fact*"]]]}],model: "A statement of opinion about what ought to be, which cannot be tested."}]
},
{
  id: "ec-word-enterprise",
  name: "Enterprise",
  subj: "econ",
  topic: "Economic methodology and the economic problem",
  start: "Q",
  why: "Its reward is profit, because it takes the risk.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Taking the risk of organising land, labour and capital to produce goods and services.",options: ["Enterprise","Labour","Capital","Land"],answer: 0,why: "Its reward is profit, because it takes the risk."}],
  Q: [{kind: "type",prompt: "Define enterprise as a factor of production. [2]",points: [{text: "Taking risk",ways: [[["risk*"]]]},{text: "Organising the other factors",ways: [[["organis*","organiz*","combin*","bring*","together","manag*","coordinat*"],["factor*","land","labour","capital","resource*","production","business*","worker*"]]]}],model: "Taking the risk of organising land, labour and capital to produce goods and services."}]
},
{
  id: "ec-word-capital-factor",
  name: "Capital",
  subj: "econ",
  topic: "Economic methodology and the economic problem",
  start: "Q",
  why: "Money is not capital in economics.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Man-made goods used to produce other goods and services.",options: ["Capital","Land","Enterprise","Labour"],answer: 0,why: "Money is not capital in economics."}],
  Q: [{kind: "type",prompt: "Define capital. [2]",points: [{text: "Man-made goods",ways: [[["manmade","man made","made","machin*","tool*","equipment","physical"]]]},{text: "Used to produce other goods",ways: [[["to produc*","used produc*","that produc*","help* produc*","for producing","in production","produc* goods","produc* other","produc* more","to make","used mak*","that make","help* make","for making","make goods","make other"]]]}],model: "Man-made goods used to produce other goods and services."}]
},
{
  id: "ec-word-trade-off",
  name: "Trade-off",
  subj: "econ",
  topic: "Economic methodology and the economic problem",
  start: "Q",
  why: "Opportunity cost is what you lose. This is the choice itself.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When having more of one thing means having less of another.",options: ["Trade-off","Free good","Economic growth","Equilibrium"],answer: 0,why: "Opportunity cost is what you lose. This is the choice itself."}],
  Q: [{kind: "type",prompt: "Define a trade-off. [2]",points: [{text: "More of one thing",ways: [[["more","gain*","choos*","increas*"]]]},{text: "Means less of another",ways: [[["less","giv*","lose","lost","sacrific*","fewer","forgo*"]]]}],model: "When having more of one thing means having less of another."}]
},
{
  id: "ec-word-utility",
  name: "Utility",
  subj: "econ",
  topic: "Individual economic decision making",
  start: "Q",
  why: "Rational consumers are assumed to maximise it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The satisfaction a consumer gets from consuming a good or service.",options: ["Utility","Revenue","Rationality","Demand"],answer: 0,why: "Rational consumers are assumed to maximise it."}],
  Q: [{kind: "type",prompt: "Define utility. [2]",points: [{text: "Satisfaction",ways: [[["satisf*","happiness","pleasure","benefit*","enjoy*","wellbeing"]]],not: ["extra","additional","one more unit","marginal"]},{text: "From consuming a good",ways: [[["consum*","good*","service*","using","buying"]]]}],model: "The satisfaction a consumer gets from consuming a good or service."}]
},
{
  id: "ec-word-marginal-utility",
  name: "Marginal utility",
  subj: "econ",
  topic: "Individual economic decision making",
  start: "Q",
  why: "Marginal always means one more.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The extra satisfaction from consuming one more unit of a good.",options: ["Marginal utility","Total utility","Marginal cost","Marginal revenue"],answer: 0,why: "Marginal always means one more."}],
  Q: [{kind: "type",prompt: "Define marginal utility. [2]",points: [{text: "The extra satisfaction",ways: [[["extra","additional","added","change","more"],["satisf*","happiness","pleasure","benefit*","enjoy*","utility"]]]},{text: "From one more unit",ways: [[["one","another","extra","additional","1","next"],["unit*","good*","item*","more"]]]}],model: "The extra satisfaction from consuming one more unit of a good."}]
},
{
  id: "ec-word-rule-of-thumb",
  name: "Rule of thumb",
  subj: "econ",
  topic: "Individual economic decision making",
  start: "Q",
  why: "It is also called a heuristic.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A simple mental shortcut used to make a decision quickly, instead of working out the best choice.",options: ["Rule of thumb","Social norm","Anchoring","Mandated choice"],answer: 0,why: "It is also called a heuristic."}],
  Q: [{kind: "type",prompt: "Define a rule of thumb. [2]",points: [{text: "A simple shortcut",ways: [[["shortcut*","short cut*","simple","heuristic*","easy","quick*","habit*"]]],not: ["government"]},{text: "Used to make decisions",ways: [[["decision*","decid*","choice*","choos*","chose"]]]}],model: "A simple mental shortcut used to make a decision quickly, instead of working out the best choice."}]
},
{
  id: "ec-word-anchoring-def",
  name: "Anchoring",
  subj: "econ",
  topic: "Individual economic decision making",
  start: "Q",
  why: "Shops do it with a crossed-out price.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When people rely too much on the first piece of information they see when making a decision.",options: ["Anchoring","Availability bias","Social norm","Framing"],answer: 0,why: "Shops do it with a crossed-out price."}],
  Q: [{kind: "type",prompt: "Define anchoring. [2]",points: [{text: "People rely too much on information",ways: [[["rely","relies","reliance","depend*","influenced","based","compare*","judge*","bias*","weight"]]]},{text: "It is the first they see",ways: [[["first","initial*"]]]}],model: "When people rely too much on the first piece of information they see when making a decision."}]
},
{
  id: "ec-word-availability",
  name: "Availability bias",
  subj: "econ",
  topic: "Individual economic decision making",
  start: "Q",
  why: "Vivid news stories cause it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When people judge how likely something is by how easily examples come to mind.",options: ["Availability bias","Anchoring","Rule of thumb","Asymmetric information"],answer: 0,why: "Vivid news stories cause it."}],
  Q: [{kind: "type",prompt: "Define availability bias. [2]",points: [{text: "Judging how likely something is",ways: [[["likel*","probab*","chance*","judg*","risk*","common"]]]},{text: "By how easily examples come to mind",ways: [[["mind","recall*","remember*","memor*","recent*","example*"]]]}],model: "When people judge how likely something is by how easily examples come to mind."}]
},
{
  id: "ec-word-social-norm",
  name: "Social norm",
  subj: "econ",
  topic: "Individual economic decision making",
  start: "Q",
  why: "Nudges use it by telling you what most people do.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A pattern of behaviour that a group sees as normal, so people tend to copy it.",options: ["Social norm","Rule of thumb","Default choice","Altruism"],answer: 0,why: "Nudges use it by telling you what most people do."}],
  Q: [{kind: "type",prompt: "Define a social norm. [2]",points: [{text: "Behaviour seen as normal in a group",ways: [[["normal","accept*","expected","usual","typical","majority","common","other people","others","everyone"]]]},{text: "People tend to copy it",ways: [[["copy*","follow*","conform*","influenc*","fit in","peer pressure","pressure","go along","expected to"]],[["accepted way","normal way","usual way","expected way"],["behav*","act"]]]}],model: "A pattern of behaviour that a group sees as normal, so people tend to copy it."}]
},
{
  id: "ec-word-altruism",
  name: "Altruism",
  subj: "econ",
  topic: "Individual economic decision making",
  start: "Q",
  why: "It breaks the assumption that people only maximise their own utility.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Acting to help other people even when there is no gain to yourself.",options: ["Altruism","Rationality","Bounded self-control","Free riding"],answer: 0,why: "It breaks the assumption that people only maximise their own utility."}],
  Q: [{kind: "type",prompt: "Define altruism. [2]",points: [{text: "Helping other people",ways: [[["other*","people","help*","someone"],["help*","benefit*","wellbeing","welfare","good","care*","caring","giv*"]],[["doing something","do something","act*","sacrific*"],["others","other people","someone else","somebody else"]],[["kind","generous*"],["others","other people","someone"]]],not: ["rather helping","instead helping","rather others","instead others"]},{text: "With no gain to yourself",ways: [[["no gain","no benefit","no reward","without","nothing*","selfless","unselfish*","cost","expense","worse","rather","not themselves"]]]}],model: "Acting to help other people even when there is no gain to yourself."}]
},
{
  id: "ec-word-framing",
  name: "Framing",
  subj: "econ",
  topic: "Individual economic decision making",
  start: "Q",
  why: "“90% fat free” sells better than “10% fat”.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The way information is presented, which affects the choice people make.",options: ["Framing","Anchoring","Mandated choice","Advertising"],answer: 0,why: "“90% fat free” sells better than “10% fat”."}],
  Q: [{kind: "type",prompt: "Define framing. [2]",points: [{text: "How information is presented",ways: [[["present*","shown","worded","wording","displayed","described","put"]]]},{text: "It affects the choice people make",ways: [[["affect*","influenc*","chang*","choice*","decision*","perceiv*","perception*"]]]}],model: "The way information is presented, which affects the choice people make."}]
},
{
  id: "ec-word-default",
  name: "Default choice",
  subj: "econ",
  topic: "Individual economic decision making",
  start: "Q",
  why: "People rarely change it, so it is the strongest nudge.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The option a person gets if they do nothing.",options: ["Default choice","Mandated choice","Restricted choice","Rational choice"],answer: 0,why: "People rarely change it, so it is the strongest nudge."}],
  Q: [{kind: "type",prompt: "Define a default choice. [2]",points: [{text: "What happens if you do nothing",ways: [[["nothing*","automatic*","unless","opt out","no action","not choose","don't choose","without","no decision","preselected"]]]},{text: "An option for a person",ways: [[["option*","select*","enrol*","pension*","get*","given","already","automatic*"]]]}],model: "The option a person gets if they do nothing."}]
},
{
  id: "ec-word-restricted",
  name: "Restricted choice",
  subj: "econ",
  topic: "Individual economic decision making",
  start: "Q",
  why: "Fewer options, but still a free choice.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When people are offered a limited number of options, which makes it easier to decide.",options: ["Restricted choice","Default choice","Mandated choice","Bounded rationality"],answer: 0,why: "Fewer options, but still a free choice."}],
  Q: [{kind: "type",prompt: "Define restricted choice. [2]",points: [{text: "A limited number of options",ways: [[["limited","limit*","few*","reduc*","less","narrow*","smaller","only"],["option*","choice*","choos*","select*","number"]]]},{text: "It makes deciding easier",ways: [[["eas*","simpl*","help*","quick*","better","overload","overwhelm*"]]]}],model: "When people are offered a limited number of options, which makes it easier to decide."}]
},
{
  id: "ec-word-mandated",
  name: "Mandated choice",
  subj: "econ",
  topic: "Individual economic decision making",
  start: "Q",
  why: "You must choose, but you can choose anything.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When people are required to make a decision.",options: ["Mandated choice","Default choice","Restricted choice","Nudge"],answer: 0,why: "You must choose, but you can choose anything."}],
  Q: [{kind: "type",prompt: "Define mandated choice. [1]",points: [{text: "People must make a decision",ways: [[["required","forc*","must","have to","made to","compulsory","obliged","law","legally"],["decision*","choos*","choice*","decid*","say*","state","answer"]]],not: ["do nothing","fewer","limited","not have to","not required","not forced","don't have to","don't required","don't forced"]}],model: "When people are required to make a decision."}]
},
{
  id: "ec-word-specialisation",
  name: "Specialisation",
  subj: "econ",
  topic: "Production, costs and revenue",
  start: "Q",
  why: "A country can do it too, which is where trade comes from.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When a worker, firm or country concentrates on producing one good or task.",options: ["Specialisation","Diversification","Economies of scale","Innovation"],answer: 0,why: "A country can do it too, which is where trade comes from."}],
  Q: [{kind: "type",prompt: "Define specialisation. [2]",points: [{text: "Concentrates on one good or task",ways: [[["concentrat*","focus*","single","only","specific","particular","narrow","one good","one task","one thing","one job","one product"]]]},{text: "A worker, firm or country",ways: [[["worker*","firm*","countr*","person","people","individual*","region*","produc*"]]]}],model: "When a worker, firm or country concentrates on producing one good or task."}]
},
{
  id: "ec-word-fixed-cost",
  name: "Fixed costs",
  subj: "econ",
  topic: "Production, costs and revenue",
  start: "Q",
  why: "Rent is the usual example. They exist only in the short run.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Costs that do not change with output.",options: ["Fixed costs","Variable costs","Marginal costs","Total costs"],answer: 0,why: "Rent is the usual example. They exist only in the short run."}],
  Q: [{kind: "type",prompt: "Define fixed costs. [1]",points: [{text: "They do not change with output",ways: [[["not","same","constant","don't","independent","regardless","stay*","no matter","doesn't","even if","even when"],["output","produc*","quantity","made","nothing"]]],not: ["not same","not constant","not fixed"]}],model: "Costs that do not change with output."}]
},
{
  id: "ec-word-variable-cost",
  name: "Variable costs",
  subj: "econ",
  topic: "Production, costs and revenue",
  start: "Q",
  why: "Raw materials are the usual example.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Costs that change as output changes.",options: ["Variable costs","Fixed costs","Average costs","Sunk costs"],answer: 0,why: "Raw materials are the usual example."}],
  Q: [{kind: "type",prompt: "Define variable costs. [1]",points: [{text: "They change with output",ways: [[["chang*","vary","varies","increas*","rise*","rising","depend*","go up","goes up"],["output","produc*","quantity","made"]]],not: ["not chang*","not vary","don't","doesn't","do not","same","constant"]}],model: "Costs that change as output changes."}]
},
{
  id: "ec-word-marginal-cost",
  name: "Marginal cost",
  subj: "econ",
  topic: "Production, costs and revenue",
  start: "Q",
  why: "A firm maximises profit where it equals marginal revenue.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The extra cost of producing one more unit of output.",options: ["Marginal cost","Average cost","Fixed cost","Marginal revenue"],answer: 0,why: "A firm maximises profit where it equals marginal revenue."}],
  Q: [{kind: "type",prompt: "Define marginal cost. [2]",points: [{text: "The extra cost",ways: [[["extra","additional","added","change","increas*"],["cost*"]]]},{text: "Of one more unit",ways: [[["one","another","1","extra","additional","next"],["unit*","output","good*","item*","more"]]]}],model: "The extra cost of producing one more unit of output."}]
},
{
  id: "ec-word-average-cost",
  name: "Average cost",
  subj: "econ",
  topic: "Production, costs and revenue",
  start: "Q",
  why: "Productive efficiency is at its lowest point.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Total cost divided by output, which is the cost per unit.",options: ["Average cost","Marginal cost","Average revenue","Variable cost"],answer: 0,why: "Productive efficiency is at its lowest point."}],
  Q: [{kind: "type",prompt: "Define average total cost. [1]",points: [{text: "Total cost divided by output",ways: [[["divid*","per","over","each"],["output","quantity","unit*","q"]],[["total cost* output","total cost* quantity","tc q"]]],not: ["revenue","one more","extra","additional"]}],model: "Total cost divided by output, which is the cost per unit."}]
},
{
  id: "ec-word-marginal-revenue",
  name: "Marginal revenue",
  subj: "econ",
  topic: "Production, costs and revenue",
  start: "Q",
  why: "Total revenue is highest where this is zero.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The extra revenue from selling one more unit of output.",options: ["Marginal revenue","Average revenue","Total revenue","Marginal cost"],answer: 0,why: "Total revenue is highest where this is zero."}],
  Q: [{kind: "type",prompt: "Define marginal revenue. [2]",points: [{text: "The extra revenue",ways: [[["extra","additional","added","change","increas*"],["money","income","total","sales","revenue","earn*"]],[["money","income","revenue"],["one more","one extra","another","an extra"]]]},{text: "From one more unit",ways: [[["one","another","1","extra","additional","next"],["unit*","output","good*","item*","more","sale"]]]}],model: "The extra revenue from selling one more unit of output."}]
},
{
  id: "ec-word-economies-of-scale",
  name: "Economies of scale",
  subj: "econ",
  topic: "Production, costs and revenue",
  start: "Q",
  why: "Say average cost. Total cost still goes up.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Falls in long-run average cost as a firm increases its output.",options: ["Economies of scale","Diseconomies of scale","Diminishing returns","Constant returns to scale"],answer: 0,why: "Say average cost. Total cost still goes up."}],
  Q: [{kind: "type",prompt: "Define economies of scale. [2]",points: [{text: "Average cost falls",ways: [[["average","unit","units","per"],["cost* fall*","cost* fell","cost* decreas*","cost* lower*","cost* drop*","cost* declin*","cost* down","cost* less","cost* reduc*","cost* smaller","cost* fewer","cost* cheaper","lrac fall*","lrac fell","lrac decreas*","lrac lower*","lrac drop*","lrac declin*","lrac down","lrac less","lrac reduc*","lrac smaller","lrac fewer","lrac cheaper","lratc fall*","lratc fell","lratc decreas*","lratc lower*","lratc drop*","lratc declin*","lratc down","lratc less","lratc reduc*","lratc smaller","lratc fewer","lratc cheaper","atc fall*","atc fell","atc decreas*","atc lower*","atc drop*","atc declin*","atc down","atc less","atc reduc*","atc smaller","atc fewer","atc cheaper","fall* cost*","fall* lrac","fall* lratc","fall* atc","fell cost*","fell lrac","fell lratc","fell atc","decreas* cost*","decreas* lrac","decreas* lratc","decreas* atc","lower* cost*","lower* lrac","lower* lratc","lower* atc","drop* cost*","drop* lrac","drop* lratc","drop* atc","declin* cost*","declin* lrac","declin* lratc","declin* atc","down cost*","down lrac","down lratc","down atc","less cost*","less lrac","less lratc","less atc","reduc* cost*","reduc* lrac","reduc* lratc","reduc* atc","smaller cost*","smaller lrac","smaller lratc","smaller atc","fewer cost*","fewer lrac","fewer lratc","fewer atc","cheaper cost*","cheaper lrac","cheaper lratc","cheaper atc"]],[["lrac fall*","lrac fell","lrac decreas*","lrac lower*","lrac drop*","lrac declin*","lrac down","lrac less","lrac reduc*","lrac smaller","lrac fewer","lratc fall*","lratc fell","lratc decreas*","lratc lower*","lratc drop*","lratc declin*","lratc down","lratc less","lratc reduc*","lratc smaller","lratc fewer","atc fall*","atc fell","atc decreas*","atc lower*","atc drop*","atc declin*","atc down","atc less","atc reduc*","atc smaller","atc fewer","fall* lrac","fall* lratc","fall* atc","fell lrac","fell lratc","fell atc","decreas* lrac","decreas* lratc","decreas* atc","lower* lrac","lower* lratc","lower* atc","drop* lrac","drop* lratc","drop* atc","declin* lrac","declin* lratc","declin* atc","down lrac","down lratc","down atc","less lrac","less lratc","less atc","reduc* lrac","reduc* lratc","reduc* atc","smaller lrac","smaller lratc","smaller atc","fewer lrac","fewer lratc","fewer atc"]]]},{text: "As output rises",ways: [[["output","size","produc*","scale of","quantity","firm*","business*","company"],["rise*","rising","increas*","grow*","expand*","more","larger","bigger","higher","up"]]]}],model: "Falls in long-run average cost as a firm increases its output."}]
},
{
  id: "ec-word-diseconomies-def",
  name: "Diseconomies of scale",
  subj: "econ",
  topic: "Production, costs and revenue",
  start: "Q",
  why: "Communication and control are the usual causes.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Rises in long-run average cost as a firm increases its output beyond a certain size.",options: ["Diseconomies of scale","Economies of scale","Diminishing returns","Fixed costs"],answer: 0,why: "Communication and control are the usual causes."}],
  Q: [{kind: "type",prompt: "Define diseconomies of scale. [2]",points: [{text: "Average cost rises",ways: [[["average","unit","units","per"],["cost* rise*","cost* rising","cost* increas*","cost* higher","cost* grow*","cost* up","cost* more","cost* bigger","cost* larger","cost* expand*","lrac rise*","lrac rising","lrac increas*","lrac higher","lrac grow*","lrac up","lrac more","lrac bigger","lrac larger","lrac expand*","lratc rise*","lratc rising","lratc increas*","lratc higher","lratc grow*","lratc up","lratc more","lratc bigger","lratc larger","lratc expand*","atc rise*","atc rising","atc increas*","atc higher","atc grow*","atc up","atc more","atc bigger","atc larger","atc expand*","rise* cost*","rise* lrac","rise* lratc","rise* atc","rising cost*","rising lrac","rising lratc","rising atc","increas* cost*","increas* lrac","increas* lratc","increas* atc","higher cost*","higher lrac","higher lratc","higher atc","grow* cost*","grow* lrac","grow* lratc","grow* atc","up cost*","up lrac","up lratc","up atc","more cost*","more lrac","more lratc","more atc","bigger cost*","bigger lrac","bigger lratc","bigger atc","larger cost*","larger lrac","larger lratc","larger atc","expand* cost*","expand* lrac","expand* lratc","expand* atc"]],[["lrac rise*","lrac rising","lrac increas*","lrac higher","lrac grow*","lrac up","lrac more","lrac bigger","lrac larger","lrac expand*","lratc rise*","lratc rising","lratc increas*","lratc higher","lratc grow*","lratc up","lratc more","lratc bigger","lratc larger","lratc expand*","atc rise*","atc rising","atc increas*","atc higher","atc grow*","atc up","atc more","atc bigger","atc larger","atc expand*","rise* lrac","rise* lratc","rise* atc","rising lrac","rising lratc","rising atc","increas* lrac","increas* lratc","increas* atc","higher lrac","higher lratc","higher atc","grow* lrac","grow* lratc","grow* atc","up lrac","up lratc","up atc","more lrac","more lratc","more atc","bigger lrac","bigger lratc","bigger atc","larger lrac","larger lratc","larger atc","expand* lrac","expand* lratc","expand* atc"]]],not: ["fall*","lower*","reduc*","decreas*"]},{text: "As the firm gets too large",ways: [[["output","size","firm","produc*"],["large*","big*","grow*","increas*","expand*","ris*","beyond","too"]]]}],model: "Rises in long-run average cost as a firm increases its output beyond a certain size."}]
},
{
  id: "ec-word-mes",
  name: "Minimum efficient scale",
  subj: "econ",
  topic: "Production, costs and revenue",
  start: "Q",
  why: "High MES against the size of the market means few firms.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The lowest level of output at which long-run average cost is at its minimum.",options: ["Minimum efficient scale","Profit maximising output","Full capacity output","Constant returns to scale"],answer: 0,why: "High MES against the size of the market means few firms."}],
  Q: [{kind: "type",prompt: "Define the minimum efficient scale. [2]",points: [{text: "The lowest level of output",ways: [[["lowest output","lowest level","lowest quantity","lowest size","lowest amount","lowest production","smallest output","smallest level","smallest quantity","smallest size","smallest amount","smallest production","first output","first level","first quantity","first size","first amount","first production","least output","least level","least quantity","least size","least amount","least production","minimum output","minimum level","minimum quantity","minimum size","minimum amount","minimum production"]]]},{text: "Where long-run average cost is at its minimum",ways: [[["average cost*","lrac","unit cost*","economies of scale","costs"]]]}],model: "The lowest level of output at which long-run average cost is at its minimum."}]
},
{
  id: "ec-word-productive-efficiency",
  name: "Productive efficiency",
  subj: "econ",
  topic: "Perfect competition and monopoly",
  start: "Q",
  why: "Lowest point of ATC, not just low costs.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When output is produced at the lowest possible average cost.",options: ["Productive efficiency","Allocative efficiency","Dynamic efficiency","Profit maximisation"],answer: 0,why: "Lowest point of ATC, not just low costs."}],
  Q: [{kind: "type",prompt: "Define productive efficiency. [1]",points: [{text: "At the lowest average cost",ways: [[["lowest","minimum","minimis*","least","cheapest"],["average","cost*","atc","unit"]]]}],model: "When output is produced at the lowest possible average cost."}]
},
{
  id: "ec-word-allocative-efficiency",
  name: "Allocative efficiency",
  subj: "econ",
  topic: "Perfect competition and monopoly",
  start: "Q",
  why: "P = MC is the condition to quote.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When resources go to producing what consumers want most, where price equals marginal cost.",options: ["Allocative efficiency","Productive efficiency","Dynamic efficiency","Economies of scale"],answer: 0,why: "P = MC is the condition to quote."}],
  Q: [{kind: "type",prompt: "Define allocative efficiency, and give the condition for it. [2]",points: [{text: "Producing what consumers want",ways: [[["consumer*","want*","prefer*","welfare","society","demand*"]]]},{text: "Price equals marginal cost",ways: [[["price","p","ar"],["marginal cost","mc"]]]}],model: "When resources go to producing what consumers want most, where price equals marginal cost."}]
},
{
  id: "ec-word-perfect-competition",
  name: "Perfect competition",
  subj: "econ",
  topic: "Perfect competition and monopoly",
  start: "Q",
  why: "It is a yardstick, so do not claim that many real markets fit it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A market with many small firms selling identical products, with no barriers to entry.",options: ["Perfect competition","Monopolistic competition","Oligopoly","Contestable market"],answer: 0,why: "It is a yardstick, so do not claim that many real markets fit it."}],
  Q: [{kind: "type",prompt: "Define perfect competition. [2]",points: [{text: "Many firms selling identical products",ways: [[["identical","homogen*","same product*","same good*","same"]]],not: ["differentiat*","slightly different"]},{text: "No barriers to entry",ways: [[["no","free*","low*","zero","without","easy","easily"],["barrier*","entry","enter"]],[["price taker*","perfect information","perfect knowledge"]]]}],model: "A market with many small firms selling identical products, with no barriers to entry."}]
},
{
  id: "ec-word-price-maker",
  name: "Price maker",
  subj: "econ",
  topic: "Perfect competition and monopoly",
  start: "Q",
  why: "It can pick the price or the quantity, but not both.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A firm with enough market power to set its own price.",options: ["Price maker","Price taker","Price leader","Price floor"],answer: 0,why: "It can pick the price or the quantity, but not both."}],
  Q: [{kind: "type",prompt: "Define a price maker. [1]",points: [{text: "It can set its own price",ways: [[["set*","control*","influenc*","choos*","decid*","power","rais*","determin*"],["price*","market","own"]]],not: ["cannot","can't","cant","has to accept","have to accept","must accept","takes price","take price","taking price","no power","no control","unable","no single","nobody","no one","no firm","not influence","not set","no influence","not control"]}],model: "A firm with enough market power to set its own price."}]
},
{
  id: "ec-word-oligopoly",
  name: "Oligopoly",
  subj: "econ",
  topic: "Market structures",
  start: "Q",
  why: "Interdependence is the feature that explains the rest.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A market dominated by a few large firms, whose decisions depend on each other.",options: ["Oligopoly","Monopoly","Monopolistic competition","Perfect competition"],answer: 0,why: "Interdependence is the feature that explains the rest."}],
  Q: [{kind: "type",prompt: "Define an oligopoly. [2]",points: [{text: "A few large firms",ways: [[["few","small number","handful","several","three","four","five"]]]},{text: "They dominate and are interdependent",ways: [[["dominat*","interdepend*","depend*","concentrat*","affect*","react*","market share","large share","big share","high share","most market","control* market"]]]}],model: "A market dominated by a few large firms, whose decisions depend on each other."}]
},
{
  id: "ec-word-monopolistic-competition",
  name: "Monopolistic competition",
  subj: "econ",
  topic: "Market structures",
  start: "Q",
  why: "The name sounds like monopoly, but think hairdressers.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A market with many firms selling slightly different products, with low barriers to entry.",options: ["Monopolistic competition","Oligopoly","Perfect competition","Natural monopoly"],answer: 0,why: "The name sounds like monopoly, but think hairdressers."}],
  Q: [{kind: "type",prompt: "Define monopolistic competition. [2]",points: [{text: "Many firms selling differentiated products",ways: [[["different*","differentiat*","similar","varied","not identical"]]],not: ["one firm","one seller"]},{text: "Low barriers to entry",ways: [[["no","free*","low*","few","weak","easy","easily"],["barrier*","entry","enter"]]]}],model: "A market with many firms selling slightly different products, with low barriers to entry."}]
},
{
  id: "ec-word-differentiation",
  name: "Product differentiation",
  subj: "econ",
  topic: "Market structures",
  start: "Q",
  why: "It makes demand less elastic, which gives the firm some power over price.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Making a product seem different from its rivals, through design, quality or branding.",options: ["Product differentiation","Price discrimination","Diversification","Innovation"],answer: 0,why: "It makes demand less elastic, which gives the firm some power over price."}],
  Q: [{kind: "type",prompt: "Define product differentiation. [2]",points: [{text: "Making a product seem different",ways: [[["stand* out","unique","distinct*","distinguish*","different","unlike","separate"]]]},{text: "Through design, quality or branding",ways: [[["design*","quality","brand*","advert*","feature*","packag*","service","rival*","compet*","other*"]]]}],model: "Making a product seem different from its rivals, through design, quality or branding."}]
},
{
  id: "ec-word-collusion",
  name: "Collusion",
  subj: "econ",
  topic: "Market structures",
  start: "Q",
  why: "It can be tacit, with nothing written down.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When firms agree to limit competition between them.",options: ["Collusion","Price war","Merger","Product differentiation"],answer: 0,why: "It can be tacit, with nothing written down."}],
  Q: [{kind: "type",prompt: "Define collusion. [2]",points: [{text: "Firms agree",ways: [[["agree*","cooperat*","co operat*","work together","together","secret*","arrang*"]]],not: ["become one","merge*","merging"]},{text: "To limit competition",ways: [[["price*","compet*","output","joint","profit*","market"]]],not: ["more compet*","compet* more","increas* compet*","become one"]}],model: "When firms agree to limit competition between them."}]
},
{
  id: "ec-word-barrier",
  name: "Barrier to entry",
  subj: "econ",
  topic: "Market structures",
  start: "Q",
  why: "Name one: patents, high start-up costs and brand loyalty are all good.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Anything that makes it hard for new firms to join a market.",options: ["Barrier to entry","Sunk cost","Economies of scale","Tariff"],answer: 0,why: "Name one: patents, high start-up costs and brand loyalty are all good."}],
  Q: [{kind: "type",prompt: "Define a barrier to entry. [2]",points: [{text: "Makes it hard for new firms",ways: [[["hard*","difficult*","stop*","prevent*","discourag*","deter*","obstacle*","block*"]]],not: ["leav*","exit*","makes easy","make easy","easier"]},{text: "To join the market",ways: [[["new","join*","start*","enter*","entry","get into","come into","set up"],["market","industry","firm*","business*","compan*","competitor*","entrant*"]]]}],model: "Anything that makes it hard for new firms to join a market."}]
},
{
  id: "ec-word-price-war",
  name: "Price war",
  subj: "econ",
  topic: "Market structures",
  start: "Q",
  why: "The kinked demand curve shows why firms try to avoid one.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When rival firms keep cutting their prices in response to each other.",options: ["Price war","Collusion","Price leadership","Price discrimination"],answer: 0,why: "The kinked demand curve shows why firms try to avoid one."}],
  Q: [{kind: "type",prompt: "Define a price war. [2]",points: [{text: "Firms keep cutting prices",ways: [[["cut*","lower*","reduc*","undercut*","decreas*","drop*"]]]},{text: "In response to each other",ways: [[["each other","rival*","compet*","response","respond*","react*","match*","one another","repeated*"]]]}],model: "When rival firms keep cutting their prices in response to each other."}]
},
{
  id: "ec-word-principal-agent",
  name: "Principal-agent problem",
  subj: "econ",
  topic: "Market structures",
  start: "Q",
  why: "Shareholders and managers are the example to use.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When someone acting for another person pursues their own interests instead.",options: ["Principal-agent problem","Moral hazard","Free rider problem","Regulatory capture"],answer: 0,why: "Shareholders and managers are the example to use."}],
  Q: [{kind: "type",prompt: "Define the principal-agent problem. [2]",points: [{text: "One person acts for another",ways: [[["manager*","agent*","behalf","acting for","acts for"],["shareholder*","owner*","another","behalf","principal*","someone"]]]},{text: "They follow their own interests",ways: [[["own","different","conflict*","instead","self*"],["interest*","aim*","goal*","objective*","benefit*"]]]}],model: "When someone acting for another person pursues their own interests instead."}]
},
{
  id: "ec-word-income",
  name: "Income",
  subj: "econ",
  topic: "Income and wealth distribution",
  start: "Q",
  why: "A flow, measured over time.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A flow of money received over a period of time, such as wages and rent.",options: ["Income","Wealth","Capital","Savings"],answer: 0,why: "A flow, measured over time."}],
  Q: [{kind: "type",prompt: "Define income, with an example. [2]",points: [{text: "A flow of money over time",ways: [[["flow*","time","period","month*","year*","week*","regular*"]]]},{text: "A correct example",ways: [[["wage*","salar*","rent","interest","profit*","dividend*","benefit*","pension*","earn*"]]]}],model: "A flow of money received over a period of time, such as wages and rent."}]
},
{
  id: "ec-word-wealth",
  name: "Wealth",
  subj: "econ",
  topic: "Income and wealth distribution",
  start: "Q",
  why: "A stock, measured at one moment. It is shared out far less equally than income.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A stock of assets owned at a point in time, such as property and shares.",options: ["Wealth","Income","Disposable income","Utility"],answer: 0,why: "A stock, measured at one moment. It is shared out far less equally than income."}],
  Q: [{kind: "type",prompt: "Define wealth, with an example. [2]",points: [{text: "A stock of assets",ways: [[["stock of","asset*","own*","stock"]]]},{text: "A correct example",ways: [[["propert*","house*","share*","saving*","pension*","land","jewel*","art"]]]}],model: "A stock of assets owned at a point in time, such as property and shares."}]
},
{
  id: "ec-word-equity",
  name: "Equity",
  subj: "econ",
  topic: "Income and wealth distribution",
  start: "Q",
  why: "Equal is a fact. Fair is a value judgement.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A distribution of income that is judged to be fair.",options: ["Equity","Equality","Efficiency","Progressivity"],answer: 0,why: "Equal is a fact. Fair is a value judgement."}],
  Q: [{kind: "type",prompt: "Define equity in the distribution of income. [1]",points: [{text: "Judged to be fair",ways: [[["fair*","just","justice"]]]}],model: "A distribution of income that is judged to be fair."}]
},
{
  id: "ec-word-means-tested",
  name: "Means-tested benefit",
  subj: "econ",
  topic: "Income and wealth distribution",
  start: "Q",
  why: "Well targeted, but it can create a poverty trap.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A benefit paid only to people whose income or wealth is below a set level.",options: ["Means-tested benefit","Universal benefit","State pension","Progressive tax"],answer: 0,why: "Well targeted, but it can create a poverty trap."}],
  Q: [{kind: "type",prompt: "Define a means-tested benefit. [2]",points: [{text: "It depends on income or wealth",ways: [[["income*","wealth","earn*","saving*","afford*"]]]},{text: "Only paid below a set level",ways: [[["below","low*","under","less","poor*","threshold","need*","certain"]]],not: ["high* income*","rich*"]}],model: "A benefit paid only to people whose income or wealth is below a set level."}]
},
{
  id: "ec-word-poverty-trap",
  name: "Poverty trap",
  subj: "econ",
  topic: "Income and wealth distribution",
  start: "Q",
  why: "It is the best evaluation point against means-tested benefits.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When someone on a low income gains little from earning more, because they lose benefits and pay more tax.",options: ["Poverty trap","Absolute poverty","Low pay","Unemployment"],answer: 0,why: "It is the best evaluation point against means-tested benefits."}],
  Q: [{kind: "type",prompt: "Define the poverty trap. [2]",points: [{text: "Little gain from earning more",ways: [[["earn*","work*","wage*","job*","income"],["little","no","not","worse","incentive*","disincentive*","discourag*","hardly","don't","doesn't","barely"]]]},{text: "Because they lose benefits and pay tax",ways: [[["tax*"]],[["benefit*"],["lose*","losing","lost","loss","withdraw*","taken","stop*","reduc*","cut*","fall*","less","fewer"]]]}],model: "When someone on a low income gains little from earning more, because they lose benefits and pay more tax."}]
}
);
