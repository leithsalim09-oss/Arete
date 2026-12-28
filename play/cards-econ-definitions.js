// Economics cards: plain definitions for the February mock topics. One term a card: type the definition, or pick the term if it was missed.
// Format: docs/play-card-format.md
CARDS.push(
{
  id: "ec-word-supply",
  name: "Supply",
  subj: "econ",
  topic: "Price determination in a competitive market",
  start: "Q",
  why: "Demand is willing and able to buy. This is the mirror image.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The quantity of a good that firms are willing and able to sell at each price over a period of time.",options: ["Supply","Effective demand","Total output","Stock"],answer: 0,why: "Demand is willing and able to buy. This is the mirror image."}],
  Q: [{kind: "type",prompt: "Define supply. [2]",points: [{text: "Firms are willing and able to sell",ways: [[["willing","able","prepared"],["sell","produce","offer","provide","sold"]]],not: ["consumer* willing","consumer* able","consumer* want","people willing","able buy","willing buy","able pay","willing pay"]},{text: "At each price",ways: [[["price*"]]]}],model: "The quantity of a good that firms are willing and able to sell at each price over a period of time."}]
},
{
  id: "ec-word-market",
  name: "Market",
  subj: "econ",
  topic: "Price determination in a competitive market",
  start: "Q",
  why: "It does not have to be a place. Online counts too.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Any arrangement that brings buyers and sellers together to trade a good.",options: ["Market","Industry","Firm","Economy"],answer: 0,why: "It does not have to be a place. Online counts too."}],
  Q: [{kind: "type",prompt: "Define a market. [2]",points: [{text: "Buyers and sellers come together",ways: [[["buyer*","consumer*"],["seller*","producer*","firm*"]]]},{text: "To trade",ways: [[["trade*","exchang*","buy","sell","transaction*"]]]}],model: "Any arrangement that brings buyers and sellers together to trade a good."}]
},
{
  id: "ec-word-competitive-market",
  name: "Competitive market",
  subj: "econ",
  topic: "Price determination in a competitive market",
  start: "Q",
  why: "The demand and supply model assumes one, so say it in a word when you use the model.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A market with many buyers and sellers, where no single one can set the price.",options: ["Competitive market","Monopoly","Monopsony","Oligopoly"],answer: 0,why: "The demand and supply model assumes one, so say it in a word when you use the model."}],
  Q: [{kind: "type",prompt: "Define a competitive market. [2]",points: [{text: "Many buyers and sellers",ways: [[["many","lots","large number","numerous"],["buyer*","seller*","firm*","producer*","consumer*"]]],not: ["no buyers","no sellers","few firms","few sellers"]},{text: "No single one can set the price",ways: [[["price taker*","take the price","accept the price","given the price"]],[["no","cannot","can't","cant","not","none","unable","too small","nobody","no one","neither"],["set*","control*","influenc*","affect*","power","decid*","determin*","chang*","fix*"],["price*"]]]}],model: "A market with many buyers and sellers, where no single one can set the price."}]
},
{
  id: "ec-word-ceteris-paribus",
  name: "Ceteris paribus",
  subj: "econ",
  topic: "Price determination in a competitive market",
  start: "Q",
  why: "Every demand and supply curve is drawn on this assumption.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>All other things stay the same.",options: ["Ceteris paribus","Normative","Equilibrium","Opportunity cost"],answer: 0,why: "Every demand and supply curve is drawn on this assumption."}],
  Q: [{kind: "type",prompt: "Define ceteris paribus. [1]",points: [{text: "All other things stay the same",ways: [[["other","else"],["same","constant","equal","unchanged","not chang*","fixed"]]]}],model: "All other things stay the same."}]
},
{
  id: "ec-word-disequilibrium",
  name: "Disequilibrium",
  subj: "econ",
  topic: "Price determination in a competitive market",
  start: "Q",
  why: "It is the reason a price is about to move.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When quantity demanded does not equal quantity supplied at the current price, so the price tends to change.",options: ["Disequilibrium","Market equilibrium","Joint supply","Effective demand"],answer: 0,why: "It is the reason a price is about to move."}],
  Q: [{kind: "type",prompt: "Define market disequilibrium. [2]",points: [{text: "Quantity demanded does not equal quantity supplied",ways: [[["demand*"],["not equal","unequal","doesn't equal","different","greater","less","more","exceed*","not the same","doesnt equal"],["suppl*"]],[["excess","shortage","surplus"]]]},{text: "So the price tends to change",ways: [[["price*"],["chang*","move*","ris*","fall*","adjust*","pressure"]]]}],model: "When quantity demanded does not equal quantity supplied at the current price, so the price tends to change."}]
},
{
  id: "ec-word-elastic",
  name: "Price elastic demand",
  subj: "econ",
  topic: "Elasticity",
  start: "Q",
  why: "Say percentage. A big change in units is not the same thing.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When a change in price leads to a larger percentage change in quantity demanded, so PED is greater than 1, ignoring the minus sign.",options: ["Price elastic demand","Price inelastic demand","Unitary elastic demand","Inferior good"],answer: 0,why: "Say percentage. A big change in units is not the same thing."}],
  Q: [{kind: "type",prompt: "Define price elastic demand, and give the size of its PED. [2]",points: [{text: "A larger percentage change in quantity demanded",ways: [[["larg*","bigger","greater","more","highly"],["demanded","quantity","percent*","proportion*"]],[["very","highly","more"],["respons*","sensitiv*"]]],not: ["not very","not respons*","less respons*"]},{text: "PED is greater than 1",ways: [[["greater 1","greater one","more 1","more one","above 1","above one","bigger 1","bigger one","larger 1","larger one","over 1","over one","higher 1","higher one","> 1","> one"]],[[">1"]]],not: ["less 1","less one","below 1","below one","under 1","under one","smaller 1","smaller one","< 1","< one"]}],model: "When a change in price leads to a larger percentage change in quantity demanded, so PED is greater than 1, ignoring the minus sign."}]
},
{
  id: "ec-word-inelastic",
  name: "Price inelastic demand",
  subj: "econ",
  topic: "Elasticity",
  start: "Q",
  why: "Inelastic does not mean demand never changes. It changes by less.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When a change in price leads to a smaller percentage change in quantity demanded, so PED is between 0 and 1, ignoring the minus sign.",options: ["Price inelastic demand","Price elastic demand","Perfectly elastic demand","Normal good"],answer: 0,why: "Inelastic does not mean demand never changes. It changes by less."}],
  Q: [{kind: "type",prompt: "Define price inelastic demand, and give the size of its PED. [2]",points: [{text: "A smaller percentage change in quantity demanded",ways: [[["small*","less","lower","little","not very"],["demanded","quantity","percent*","proportion*","respons*"]]]},{text: "PED is between 0 and 1",ways: [[["between"],["0","zero"],["1","one"]],[["less 1","less one","below 1","below one","under 1","under one","smaller 1","smaller one","lower 1","lower one"]]],not: ["greater 1","greater one","more 1","more one","above 1","above one","over 1","over one","> 1","> one"]}],model: "When a change in price leads to a smaller percentage change in quantity demanded, so PED is between 0 and 1, ignoring the minus sign."}]
},
{
  id: "ec-word-unitary",
  name: "Unitary elastic demand",
  subj: "econ",
  topic: "Elasticity",
  start: "Q",
  why: "This is where total revenue is at its highest.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When a change in price leads to an equal percentage change in quantity demanded, so total revenue stays the same.",options: ["Unitary elastic demand","Perfectly inelastic demand","Price elastic demand","Cross elasticity of demand"],answer: 0,why: "This is where total revenue is at its highest."}],
  Q: [{kind: "type",prompt: "Define unitary elastic demand, and say what happens to total revenue when the price changes. [2]",points: [{text: "An equal percentage change in quantity demanded",ways: [[["equal*","same","exactly","identical"],["percent*","proportion*","amount"]]]},{text: "Total revenue stays the same",ways: [[["revenue same","revenue constant","revenue unchanged","revenue not change","revenue doesn't change","revenue does not change","revenue unaffected","revenue maxim*","same revenue","constant revenue","maxim* revenue","no effect revenue","no change revenue"]]]}],model: "When a change in price leads to an equal percentage change in quantity demanded, so total revenue stays the same."}]
},
{
  id: "ec-word-perfectly-elastic",
  name: "Perfectly elastic demand",
  subj: "econ",
  topic: "Elasticity",
  start: "Q",
  why: "It is the demand curve of one firm in perfect competition.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When any rise in price makes quantity demanded fall to zero. The demand curve is horizontal.",options: ["Perfectly elastic demand","Perfectly inelastic demand","Unitary elastic demand","Price inelastic demand"],answer: 0,why: "It is the demand curve of one firm in perfect competition."}],
  Q: [{kind: "type",prompt: "Define perfectly elastic demand, and describe its demand curve. [2]",points: [{text: "Any rise in price cuts quantity demanded to zero",ways: [[["zero","0","nothing*","no one","nobody","none","infinit*","all"]]]},{text: "The demand curve is horizontal",ways: [[["horizontal","flat","straight across"]]]}],model: "When any rise in price makes quantity demanded fall to zero. The demand curve is horizontal."}]
},
{
  id: "ec-word-perfectly-inelastic",
  name: "Perfectly inelastic demand",
  subj: "econ",
  topic: "Elasticity",
  start: "Q",
  why: "The curve stands straight up. Students often draw it flat.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When a change in price has no effect on quantity demanded. The demand curve is vertical.",options: ["Perfectly inelastic demand","Perfectly elastic demand","Unitary elastic demand","Joint demand"],answer: 0,why: "The curve stands straight up. Students often draw it flat."}],
  Q: [{kind: "type",prompt: "Define perfectly inelastic demand, and describe its demand curve. [2]",points: [{text: "Price has no effect on quantity demanded",ways: [[["no effect","no change","not change","doesn't change","does not change","same","unchanged","constant","not affect*","ped zero","ped 0","elasticity zero","elasticity 0","equal zero","equal 0","equals zero","equals 0"]]],not: ["fall* zero","fall* 0","fall* nothing","drop* zero","drop* 0","drop* nothing"]},{text: "The demand curve is vertical",ways: [[["vertical","upright","straight up"]]]}],model: "When a change in price has no effect on quantity demanded. The demand curve is vertical."}]
},
{
  id: "ec-word-normal-good",
  name: "Normal good",
  subj: "econ",
  topic: "Elasticity",
  start: "Q",
  why: "It is about income, never about price.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A good for which demand rises when income rises, so YED is positive.",options: ["Normal good","Inferior good","Merit good","Public good"],answer: 0,why: "It is about income, never about price."}],
  Q: [{kind: "type",prompt: "Define a normal good, and give the sign of its YED. [2]",points: [{text: "Demand rises when income rises",ways: [[["rise*","rising","increas*","higher","grow*","up","more","bigger","larger","expand*"],["rise*","rising","increas*","higher","grow*","up","more","bigger","larger","expand*"],["income*"]],[["rise*","rising","increas*","higher","grow*","up","more","bigger","larger","expand*"],["richer","wealthier","better off"]],[["fall*","fell","decreas*","lower*","drop*","declin*","down","less","reduc*","smaller","fewer"],["fall*","fell","decreas*","lower*","drop*","declin*","down","less","reduc*","smaller","fewer"],["income*"]],[["fall*","fell","decreas*","lower*","drop*","declin*","down","less","reduc*","smaller","fewer"],["poorer"]],[["rise* with","increas* with","grow* with"],["income*"]],[["together","same direction"],["income*"]]]},{text: "YED is positive",ways: [[["positive","above 0","above zero","greater than 0","greater than zero","more than 0"]]]}],model: "A good for which demand rises when income rises, so YED is positive."}]
},
{
  id: "ec-word-inferior-good",
  name: "Inferior good",
  subj: "econ",
  topic: "Elasticity",
  start: "Q",
  why: "It does not mean poor quality. It means people buy less as they get richer.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A good for which demand falls when income rises, so YED is negative.",options: ["Inferior good","Normal good","Demerit good","Complementary good"],answer: 0,why: "It does not mean poor quality. It means people buy less as they get richer."}],
  Q: [{kind: "type",prompt: "Define an inferior good, and give the sign of its YED. [2]",points: [{text: "Demand falls when income rises",ways: [[["rise*","rising","increas*","higher","grow*","up","more","bigger","larger","expand*"],["fall*","fell","decreas*","lower*","drop*","declin*","down","less","reduc*","smaller","fewer"],["income*"]],[["fall*","fell","decreas*","lower*","drop*","declin*","down","less","reduc*","smaller","fewer"],["richer","wealthier","better off"]],[["rise*","rising","increas*","higher","grow*","up","more","bigger","larger","expand*"],["poorer"]]]},{text: "YED is negative",ways: [[["negative","below 0","below zero","less than 0","less than zero"]]]}],model: "A good for which demand falls when income rises, so YED is negative."}]
},
{
  id: "ec-word-total-revenue",
  name: "Total revenue",
  subj: "econ",
  topic: "Elasticity",
  start: "Q",
  why: "Revenue is not profit. Costs have not come off yet.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The money a firm receives from its sales, which is price multiplied by quantity sold.",options: ["Total revenue","Profit","Marginal revenue","Average revenue"],answer: 0,why: "Revenue is not profit. Costs have not come off yet."}],
  Q: [{kind: "type",prompt: "Define total revenue. [2]",points: [{text: "The money a firm receives from sales",ways: [[["money","income","receiv*","earn*","amount"],["sales","sell*","sold","firm","business"]]]},{text: "Price multiplied by quantity",ways: [[["price"],["quantity","sold","sales","output","q"]],[["p"],["q"]]]}],model: "The money a firm receives from its sales, which is price multiplied by quantity sold."}]
},
{
  id: "ec-word-labour-demand",
  name: "Demand for labour",
  subj: "econ",
  topic: "The labour market",
  start: "Q",
  why: "Firms are the buyers here. Workers are the sellers.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The number of workers firms are willing and able to employ at each wage rate.",options: ["Demand for labour","Supply of labour","Derived demand","Labour productivity"],answer: 0,why: "Firms are the buyers here. Workers are the sellers."}],
  Q: [{kind: "type",prompt: "Define the demand for labour. [2]",points: [{text: "The number of workers firms want to employ",ways: [[["firm*","employer*","business*","compan*"],["employ","hire*","willing","able","want*","take on"]]],not: ["willing work","able work","want work"]},{text: "At each wage rate",ways: [[["wage*","pay"]]]}],model: "The number of workers firms are willing and able to employ at each wage rate."}]
},
{
  id: "ec-word-labour-supply",
  name: "Supply of labour",
  subj: "econ",
  topic: "The labour market",
  start: "Q",
  why: "People supply labour. Firms demand it. Mixing them up ruins a diagram.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The number of workers willing and able to work in an occupation at each wage rate.",options: ["Supply of labour","Demand for labour","Working population","Marginal revenue product"],answer: 0,why: "People supply labour. Firms demand it. Mixing them up ruins a diagram."}],
  Q: [{kind: "type",prompt: "Define the supply of labour. [2]",points: [{text: "The number of workers willing and able to work",ways: [[["worker*","people","individual*","number","hours"],["willing","able","prepared","offer*"]]],not: ["firm* willing","firm* want*","employer* willing","employer* want*"]},{text: "At each wage rate",ways: [[["wage*","pay"]]]}],model: "The number of workers willing and able to work in an occupation at each wage rate."}]
},
{
  id: "ec-word-mpp",
  name: "Marginal physical product",
  subj: "econ",
  topic: "The labour market",
  start: "Q",
  why: "Output, not money. Multiply it by marginal revenue and you get MRP.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The extra output produced by employing one more worker.",options: ["Marginal physical product","Marginal revenue product","Marginal cost of labour","Total product"],answer: 0,why: "Output, not money. Multiply it by marginal revenue and you get MRP."}],
  Q: [{kind: "type",prompt: "Define the marginal physical product of labour. [2]",points: [{text: "The extra output",ways: [[["extra","additional","added","change","increas*","more"],["output","produc*","units","goods"]]]},{text: "From one more worker",ways: [[["one","another","extra","additional","1"],["worker*","person","employee*","labour"]]]}],model: "The extra output produced by employing one more worker."}]
},
{
  id: "ec-word-mcl",
  name: "Marginal cost of labour",
  subj: "econ",
  topic: "The labour market",
  start: "Q",
  why: "For a monopsonist it is above the wage, which is why MCL and ACL are two curves.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The extra cost to a firm of employing one more worker.",options: ["Marginal cost of labour","Marginal revenue product","Average cost of labour","Minimum wage"],answer: 0,why: "For a monopsonist it is above the wage, which is why MCL and ACL are two curves."}],
  Q: [{kind: "type",prompt: "Define the marginal cost of labour. [2]",points: [{text: "The extra cost",ways: [[["extra","additional","added","change","increas*"],["cost*","wage*","pay"]]]},{text: "Of one more worker",ways: [[["one","another","1","extra","additional"],["worker*","person","employee*"]]]}],model: "The extra cost to a firm of employing one more worker."}]
},
{
  id: "ec-word-trade-union",
  name: "Trade union",
  subj: "econ",
  topic: "The labour market",
  start: "Q",
  why: "Name what it does, not just what it is.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>An organisation of workers that aims to protect and improve its members’ pay and working conditions.",options: ["Trade union","Cartel","Monopsony","Regulator"],answer: 0,why: "Name what it does, not just what it is."}],
  Q: [{kind: "type",prompt: "Define a trade union. [2]",points: [{text: "An organisation of workers",re: ["(organi[sz]ation|group|association|body|join|represent|people|together).*(work|employees|members|labour|staff)","(work|employees|members|staff).*(organi[sz]|group|join|together|represent|associat)"]},{text: "To improve pay and working conditions",ways: [[["pay","wage*","condition*","rights","interests","bargain*","negotiat*"]]]}],model: "An organisation of workers that aims to protect and improve its members’ pay and working conditions."}]
},
{
  id: "ec-word-collective-bargaining",
  name: "Collective bargaining",
  subj: "econ",
  topic: "The labour market",
  start: "Q",
  why: "It is how a union uses its power, so it belongs in any union answer.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Negotiation over pay and working conditions between a trade union, acting for its members, and the employer.",options: ["Collective bargaining","Wage discrimination","Industrial action","Regulatory capture"],answer: 0,why: "It is how a union uses its power, so it belongs in any union answer."}],
  Q: [{kind: "type",prompt: "Define collective bargaining. [2]",points: [{text: "Between a union and an employer",ways: [[["union*","together","behalf","group"],["employer*","firm*","management","compan*"]]]},{text: "Over pay and working conditions",ways: [[["pay","wage*","condition*","hours"]]]}],model: "Negotiation over pay and working conditions between a trade union, acting for its members, and the employer."}]
},
{
  id: "ec-word-minimum-wage",
  name: "National minimum wage",
  subj: "econ",
  topic: "The labour market",
  start: "Q",
  why: "It only matters when it is set above the equilibrium wage.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A legal wage floor. Employers are not allowed to pay less than it.",options: ["National minimum wage","Equilibrium wage","Real wage","Maximum price"],answer: 0,why: "It only matters when it is set above the equilibrium wage."}],
  Q: [{kind: "type",prompt: "Define the national minimum wage. [2]",points: [{text: "Set by law",ways: [[["legal*","law","illegal","government","statut*","allowed"]]]},{text: "Employers cannot pay below it",ways: [[["lowest","least","floor","below","less","under"]]],not: ["most firm*","highest","above"]}],model: "A legal wage floor. Employers are not allowed to pay less than it."}]
},
{
  id: "ec-word-wage-differential",
  name: "Wage differential",
  subj: "econ",
  topic: "The labour market",
  start: "Q",
  why: "Explain one with MRP and with the elasticity of labour supply.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A difference in the wages paid to different groups of workers.",options: ["Wage differential","Real wage","Collective bargaining","Minimum wage"],answer: 0,why: "Explain one with MRP and with the elasticity of labour supply."}],
  Q: [{kind: "type",prompt: "Define a wage differential. [2]",points: [{text: "A difference in wages",ways: [[["difference","different","differ","gap","unequal","higher","more"],["wage*","pay","paid","earn*"]]],not: ["same job","same work","discriminat*"]},{text: "Between groups of workers",ways: [[["worker*","group*","job*","occupation*","people","industr*","region*","sector*"]]]}],model: "A difference in the wages paid to different groups of workers."}]
},
{
  id: "ec-word-ed-labour",
  name: "Elasticity of demand for labour",
  subj: "econ",
  topic: "The labour market",
  start: "Q",
  why: "It decides how many jobs are lost when a wage floor rises.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The responsiveness of the quantity of labour demanded to a change in the wage rate.",options: ["Wage elasticity of demand for labour","Wage elasticity of supply of labour","Marginal revenue product of labour","Price elasticity of supply"],answer: 0,why: "It decides how many jobs are lost when a wage floor rises."}],
  Q: [{kind: "type",prompt: "Define the wage elasticity of demand for labour. [2]",points: [{text: "The responsiveness of the quantity of labour demanded",ways: [[["respons*","sensitiv*","react*","how much","how far","respond*","percent*"],["demand*","hire*","employ","employed","employment"]]],not: ["responsive wages are","responsiveness wages to","sensitive wages are","sensitivity wages to","how much wage*"]},{text: "To a change in the wage rate",ways: [[["chang*","rise*","fall*","increas*"],["wage*","pay"]]]}],model: "The responsiveness of the quantity of labour demanded to a change in the wage rate."}]
},
{
  id: "ec-word-es-labour",
  name: "Elasticity of supply of labour",
  subj: "econ",
  topic: "The labour market",
  start: "Q",
  why: "Long training makes it low, which is why surgeons are paid so much.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The responsiveness of the quantity of labour supplied to a change in the wage rate.",options: ["Wage elasticity of supply of labour","Wage elasticity of demand for labour","Income elasticity of demand","Marginal physical product of labour"],answer: 0,why: "Long training makes it low, which is why surgeons are paid so much."}],
  Q: [{kind: "type",prompt: "Define the wage elasticity of supply of labour. [2]",points: [{text: "The responsiveness of the quantity of labour supplied",ways: [[["respons*","sensitiv*","react*","how much","how far","respond*","percent*"],["suppl*","offer*","willing","want*"]]],not: ["responsive wages are","responsiveness wages to","sensitive wages are","sensitivity wages to","how much wage*"]},{text: "To a change in the wage rate",ways: [[["chang*","rise*","fall*","increas*"],["wage*","pay"]]]}],model: "The responsiveness of the quantity of labour supplied to a change in the wage rate."}]
},
{
  id: "ec-word-non-monetary",
  name: "Non-monetary benefits",
  subj: "econ",
  topic: "The labour market",
  start: "Q",
  why: "They shift labour supply. The wage only moves you along it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The advantages of a job other than pay, such as long holidays and job satisfaction.",options: ["Non-monetary benefits","Wage differentials","Welfare benefits","External benefits"],answer: 0,why: "They shift labour supply. The wage only moves you along it."}],
  Q: [{kind: "type",prompt: "Define the non-monetary benefits of a job, with an example. [2]",points: [{text: "Advantages other than pay",ways: [[["not","other","apart","besides","without","except","nonpay","nonfinancial","aside","rather","aren't","isn't"],["pay","wage*","money","income","salary","financial"]]]},{text: "A correct example",ways: [[["holiday*","satisfaction","condition*","flexib*","hours","security","status","location","enjoy*","training","promotion","car","home"]]]}],model: "The advantages of a job other than pay, such as long holidays and job satisfaction."}]
},
{
  id: "ec-word-price-mechanism",
  name: "The price mechanism",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "Name it before you use signalling, rationing and incentives.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The way changes in price, caused by demand and supply, allocate scarce resources in a market.",options: ["The price mechanism","Government intervention","State provision","Collective bargaining"],answer: 0,why: "Name it before you use signalling, rationing and incentives."}],
  Q: [{kind: "type",prompt: "Define the price mechanism. [2]",points: [{text: "Prices change through demand and supply",ways: [[["demand","market forces"],["supply","market forces","forces","chang*"]]]},{text: "This allocates resources",ways: [[["allocat*","distribut*","ration*","decid*","determin*"],["resource*","good*","scarce","produc*"]]]}],model: "The way changes in price, caused by demand and supply, allocate scarce resources in a market."}]
},
{
  id: "ec-word-private-good",
  name: "Private good",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "Rival and excludable. A public good is the opposite on both.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A good that is rival and excludable, so one person’s use leaves less for others and non-payers can be kept out.",options: ["Private good","Public good","Quasi-public good","Merit good"],answer: 0,why: "Rival and excludable. A public good is the opposite on both."}],
  Q: [{kind: "type",prompt: "Define a private good. [2]",points: [{text: "It is rival",ways: [[["rival*","leaves less","less for others","less available","used up"]]],not: ["non rival*","not rival*","nonrival*","isn't rival*"]},{text: "It is excludable",ways: [[["excludable","exclud*","prevent*","stop*","kept out","have to pay","must pay"]]],not: ["non excludable","not excludable","nonexcludable","isn't excludable","cannot stop","cannot exclude","can't stop","can't exclude","cannot be stopped","cannot be excluded"]}],model: "A good that is rival and excludable, so one person’s use leaves less for others and non-payers can be kept out."}]
},
{
  id: "ec-word-missing-market",
  name: "Missing market",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "It is complete market failure. Do not use it for a good that is only underprovided.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When there is demand for a good but the free market does not supply it at all.",options: ["Missing market","Partial market failure","Contestable market","Excess supply"],answer: 0,why: "It is complete market failure. Do not use it for a good that is only underprovided."}],
  Q: [{kind: "type",prompt: "Define a missing market. [2]",points: [{text: "The free market does not supply it at all",ways: [[["no","not","none","never","zero","isn't","doesn't","fail*"],["suppl*","provid*","produc*","market"]]]},{text: "People still want it",ways: [[["demand*","want*","need*","benefit*","desire*","complete"]]]}],model: "When there is demand for a good but the free market does not supply it at all."}]
},
{
  id: "ec-word-private-cost",
  name: "Private cost",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "Only the people making the decision pay it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A cost paid by the producer or consumer who takes part in the transaction.",options: ["Private cost","External cost","Social cost","Opportunity cost"],answer: 0,why: "Only the people making the decision pay it."}],
  Q: [{kind: "type",prompt: "Define a private cost. [1]",points: [{text: "Paid by the producer or consumer who takes part",ways: [[["producer*","consumer*","firm*","individual*","buyer*","seller*","person","themselves","decision maker*"]]],not: ["third party","third parties","not involved","society"]}],model: "A cost paid by the producer or consumer who takes part in the transaction."}]
},
{
  id: "ec-word-external-cost",
  name: "External cost",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "Always say who the third party is.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A cost to a third party who is not involved in the transaction.",options: ["External cost","Private cost","External benefit","Sunk cost"],answer: 0,why: "Always say who the third party is."}],
  Q: [{kind: "type",prompt: "Define an external cost. [2]",points: [{text: "A cost to a third party",ways: [[["third party","third parties","3rd party","others","bystander*","society","other people","spillover","people not involved","people outside","someone not involved","anyone not involved","not involved","aren't involved","arent involved"],["cost*","harm*","damage*","negative*","bad","hurt*","suffer*","pay*","pollut*","effect*","affect*","impact*"]]],not: ["benefit*","gain*"]},{text: "Not involved in the transaction",ways: [[["not","outside","uninvolved","without","nothing*","isn't","aren't"],["involved","transaction","part","market","buy*","do with","consum*","produc*","compensat*"]]]}],model: "A cost to a third party who is not involved in the transaction."}]
},
{
  id: "ec-word-social-cost",
  name: "Social cost",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "Social is not the same as external. It includes the private cost.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The full cost to society: private cost plus external cost.",options: ["Social cost","External cost","Private cost","Welfare loss"],answer: 0,why: "Social is not the same as external. It includes the private cost."}],
  Q: [{kind: "type",prompt: "Define social cost. [2]",points: [{text: "Private cost",ways: [[["private"]]],not: ["benefit*","minus","without","subtract*","not includ*"]},{text: "Plus external cost",ways: [[["external*","third party","third parties"]]],not: ["benefit*","minus","without","subtract*","not includ*"]}],model: "The full cost to society: private cost plus external cost."}]
},
{
  id: "ec-word-external-benefit",
  name: "External benefit",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "It is why education and vaccines are underconsumed.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A benefit to a third party who is not involved in the transaction.",options: ["External benefit","Private benefit","External cost","Consumer surplus"],answer: 0,why: "It is why education and vaccines are underconsumed."}],
  Q: [{kind: "type",prompt: "Define an external benefit. [2]",points: [{text: "A benefit to a third party",ways: [[["third party","third parties","3rd party","others","bystander*","society","other people","spillover","people not involved","people outside","someone not involved","anyone not involved","not involved","aren't involved","arent involved"],["benefit*","gain*","positive*","good","help*","effect*","affect*","impact*","advantage*"]]],not: ["cost*","harm*"]},{text: "Not involved in the transaction",ways: [[["not","outside","uninvolved","without","nothing*","isn't","aren't"],["involved","transaction","part","market","buy*","do with","consum*","produc*","pay*"]]]}],model: "A benefit to a third party who is not involved in the transaction."}]
},
{
  id: "ec-word-social-benefit",
  name: "Social benefit",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "MSB is the curve that sets the social optimum, along with MSC.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The full benefit to society: private benefit plus external benefit.",options: ["Social benefit","External benefit","Private benefit","Welfare gain"],answer: 0,why: "MSB is the curve that sets the social optimum, along with MSC."}],
  Q: [{kind: "type",prompt: "Define social benefit. [2]",points: [{text: "Private benefit",ways: [[["private"]]],not: ["cost*","minus","without","subtract*","not includ*"]},{text: "Plus external benefit",ways: [[["external*","third party","third parties"]]],not: ["cost*","minus","without","subtract*","not includ*"]}],model: "The full benefit to society: private benefit plus external benefit."}]
},
{
  id: "ec-word-social-optimum",
  name: "Social optimum",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "Mark it on every externality diagram. Without it there is no welfare loss to show.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The output where marginal social benefit equals marginal social cost, so economic welfare is maximised.",options: ["Social optimum","Market equilibrium","Productive efficiency","Full capacity output"],answer: 0,why: "Mark it on every externality diagram. Without it there is no welfare loss to show."}],
  Q: [{kind: "type",prompt: "Define the socially optimal level of output. [2]",points: [{text: "Marginal social benefit equals marginal social cost",ways: [[["msb"],["msc"]],[["social benefit*"],["social cost*"]]],not: ["than msb","than msc","than marginal","msb exceed*","msc exceed*","above msb","above msc","below msb","below msc","msb above","msc above"]},{text: "Economic welfare is maximised",ways: [[["welfare","maximis*","maximiz*","highest","best","efficient*","no loss"]]]}],model: "The output where marginal social benefit equals marginal social cost, so economic welfare is maximised."}]
},
{
  id: "ec-word-welfare-loss",
  name: "Welfare loss",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "Shade it and name it. It points towards the social optimum.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The loss of economic welfare to society when output is not at the social optimum.",options: ["Welfare loss","External cost","Accounting loss","Budget deficit"],answer: 0,why: "Shade it and name it. It points towards the social optimum."}],
  Q: [{kind: "type",prompt: "Define a deadweight welfare loss. [2]",points: [{text: "Lost welfare that nobody gains",ways: [[["lost","loss","lower","less","reduc*","fall*","lose*","losing"],["society","social","economic","nobody","no one","consumer*","producer*","surplus","total","overall"]],[["welfare lost","lost welfare","loss welfare"]]]},{text: "Because output is not at the social optimum",ways: [[["optim*","msb","msc","efficien*","inefficien*","misallocat*","overprod*","underprod*","overconsum*","underconsum*","too much","too little","allocat*"]]]}],model: "The loss of economic welfare to society when output is not at the social optimum."}]
},
{
  id: "ec-word-property-rights",
  name: "Property rights",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "When nobody has them, nobody protects the resource.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The legal right to own a resource and decide how it is used.",options: ["Property rights","Pollution permits","State ownership","Regulation"],answer: 0,why: "When nobody has them, nobody protects the resource."}],
  Q: [{kind: "type",prompt: "Define property rights. [2]",points: [{text: "The legal right to own a resource",ways: [[["own","owns","owner*","owning","ownership","legal right","legal rights","legal control","belong*","possess*"]]]},{text: "To decide how it is used",ways: [[["decid*","control*","use*","using","sell*","charge*","exclude*","stop*"]]]}],model: "The legal right to own a resource and decide how it is used."}]
},
{
  id: "ec-word-factor-immobility",
  name: "Factor immobility",
  subj: "econ",
  topic: "Market failure",
  start: "Q",
  why: "It is a cause of market failure in its own right, not just a labour market problem.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When factors of production cannot move easily from one use to another, so resources are misallocated.",options: ["Factor immobility","Factor substitution","Free riding","Diminishing returns"],answer: 0,why: "It is a cause of market failure in its own right, not just a labour market problem."}],
  Q: [{kind: "type",prompt: "Define factor immobility. [2]",points: [{text: "Factors cannot move easily between uses",ways: [[["not","cannot","can't","cant","difficult*","hard*","unable","lack*","struggle*"],["move*","moving","switch*","transfer*","chang*","mobil*"]]],not: ["not want","don't want"]},{text: "A correct factor, or the misallocation it causes",ways: [[["labour","worker*","capital","land","resource*","misallocat*","production","job*"]]]}],model: "When factors of production cannot move easily from one use to another, so resources are misallocated."}]
},
{
  id: "ec-word-subsidy",
  name: "Subsidy",
  subj: "econ",
  topic: "Government intervention",
  start: "Q",
  why: "It goes to producers, so it is supply that shifts.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A payment from the government to producers that lowers their costs and encourages output.",options: ["Subsidy","Indirect tax","Transfer payment","Maximum price"],answer: 0,why: "It goes to producers, so it is supply that shifts."}],
  Q: [{kind: "type",prompt: "Define a subsidy. [2]",points: [{text: "A payment from the government to producers",ways: [[["payment*","pays","pay","paid","money","grant*","fund*","financial"],["government*","state"]]],not: ["tax on","paid to government","pay to government","firms pay*","pension*"]},{text: "To lower costs and encourage output",ways: [[["cost*","cheaper","encourag*","incentiv*","boost*","lower*","increas*","more"]]]}],model: "A payment from the government to producers that lowers their costs and encourages output."}]
},
{
  id: "ec-word-maximum-price",
  name: "Maximum price, defined",
  subj: "econ",
  topic: "Government intervention",
  start: "Q",
  why: "It has to go below equilibrium to do anything. Students often draw it above.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A legal price ceiling, set below equilibrium, that sellers cannot charge above.",options: ["Maximum price","Minimum price","Specific tax","Subsidy"],answer: 0,why: "It has to go below equilibrium to do anything. Students often draw it above."}],
  Q: [{kind: "type",prompt: "Define a maximum price, and say where it is set. [2]",points: [{text: "A legal limit that sellers cannot charge above",ways: [[["ceiling","cap","highest","upper","exceed*","not above","cannot above","can't above","illegal above","charge above","charge more","no more than","no higher than","not higher","not more","go above","go over","rise above","limit how high","how high","cannot go higher"]]]},{text: "Set below equilibrium to have an effect",ways: [[["below equilibrium","below market price","below free market","under equilibrium","under market price","under free market","lower equilibrium","lower market price","lower free market","less equilibrium","less market price","less free market"]]]}],model: "A legal price ceiling, set below equilibrium, that sellers cannot charge above."}]
},
{
  id: "ec-word-minimum-price",
  name: "Minimum price, defined",
  subj: "econ",
  topic: "Government intervention",
  start: "Q",
  why: "It has to go above equilibrium to do anything. Students often draw it below.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A legal price floor, set above equilibrium, that sellers cannot charge below.",options: ["Minimum price","Maximum price","Ad valorem tax","Equilibrium price"],answer: 0,why: "It has to go above equilibrium to do anything. Students often draw it below."}],
  Q: [{kind: "type",prompt: "Define a minimum price, and say where it is set. [2]",points: [{text: "A legal limit that sellers cannot charge below",ways: [[["floor","lowest","lower limit","not below","cannot below","can't below","illegal below","charge below","charge less","no less than","no lower than","not lower","not less","go below","go under","fall below","limit how low","how low","cannot go lower"]]]},{text: "Set above equilibrium to have an effect",ways: [[["above equilibrium","above market price","above free market","over equilibrium","over market price","over free market","higher equilibrium","higher market price","higher free market","greater equilibrium","greater market price","greater free market","more equilibrium","more market price","more free market"]]]}],model: "A legal price floor, set above equilibrium, that sellers cannot charge below."}]
},
{
  id: "ec-word-permit",
  name: "Pollution permit",
  subj: "econ",
  topic: "Government intervention",
  start: "Q",
  why: "The word tradable is what makes it cheaper than a plain limit.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A licence that lets a firm emit a set amount of pollution and can be bought and sold.",options: ["Pollution permit","Green tax","Subsidy","Property right"],answer: 0,why: "The word tradable is what makes it cheaper than a plain limit."}],
  Q: [{kind: "type",prompt: "Define a tradable pollution permit. [2]",points: [{text: "Lets a firm pollute up to a set amount",ways: [[["set","certain","limit*","fixed","cap*","amount","quota","specific","allow*","right"],["pollut*","emit*","emission*","carbon"]]]},{text: "It can be bought and sold",ways: [[["sell*","sold","buy","bought","trade between","traded","market","exchang*"]]]}],model: "A licence that lets a firm emit a set amount of pollution and can be bought and sold."}]
},
{
  id: "ec-word-regulation",
  name: "Regulation",
  subj: "econ",
  topic: "Government intervention",
  start: "Q",
  why: "Say how it is enforced, because that is where it fails.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Rules set by the government or its agencies to control how firms and consumers behave, backed by penalties.",options: ["Regulation","Deregulation","Privatisation","Nudge"],answer: 0,why: "Say how it is enforced, because that is where it fails."}],
  Q: [{kind: "type",prompt: "Define regulation. [2]",points: [{text: "Rules set by the government",ways: [[["rule*","law*","legal*","legislat*","ban*","restrict*","standard*"]]],not: ["remov*","deregulat*","reduc* rule*","fewer rule*","abolish*","scrap*"]},{text: "To control behaviour, backed by penalties",ways: [[["control*","behav*","fine*","penalt*","enforc*","stop*","prevent*","limit*","punish*","protect*","must","have to","obey*","comply*","follow*"]]]}],model: "Rules set by the government or its agencies to control how firms and consumers behave, backed by penalties."}]
},
{
  id: "ec-word-state-provision",
  name: "State provision",
  subj: "econ",
  topic: "Government intervention",
  start: "Q",
  why: "Free at the point of use still has an opportunity cost.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When the government supplies a good directly, paid for from taxation.",options: ["State provision","Subsidy","Privatisation","Free market provision"],answer: 0,why: "Free at the point of use still has an opportunity cost."}],
  Q: [{kind: "type",prompt: "Define state provision, and say how it is paid for. [2]",points: [{text: "The government supplies the good",ways: [[["suppl*","provid*","produc*","given","gives","run*","offer*"],["government","public sector","directly","good*","service*"]]]},{text: "Paid for from taxation",ways: [[["tax*","free","public money","public funds","government spending","public spending"]]]}],model: "When the government supplies a good directly, paid for from taxation."}]
},
{
  id: "ec-word-competition-policy",
  name: "Competition policy",
  subj: "econ",
  topic: "Government intervention",
  start: "Q",
  why: "Name the CMA when you use it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Government action to promote competition and stop firms abusing market power, to protect consumers.",options: ["Competition policy","Trade policy","Fiscal policy","Industrial policy"],answer: 0,why: "Name the CMA when you use it."}],
  Q: [{kind: "type",prompt: "Define competition policy. [2]",points: [{text: "Promotes competition",ways: [[["promot*","encourag*","increas*","more","protect*","ensur*","maintain*"],["compet*","rival*","consumer*"]]]},{text: "Stops firms abusing market power",ways: [[["abus*","merger*","cartel*","monopol*","market power","collu*","exploit*","price fixing","dominan*"]]]}],model: "Government action to promote competition and stop firms abusing market power, to protect consumers."}]
},
{
  id: "ec-word-unintended",
  name: "Unintended consequences",
  subj: "econ",
  topic: "Government intervention",
  start: "Q",
  why: "Name one and you have an evaluation point.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>An effect of a policy that the government did not plan for.",options: ["Unintended consequences","External cost","Regulatory capture","Moral hazard"],answer: 0,why: "Name one and you have an evaluation point."}],
  Q: [{kind: "type",prompt: "Define an unintended consequence of government intervention. [2]",points: [{text: "The government did not plan for it",re: ["(\\bnot|n['’]t|didnt|wasnt|isnt|never|no one|nobody)\\b.{0,25}(plan|expect|mean|foresee|predict|want|aim|anticipat|intend)","un(expect|plan|fores|predict|want|anticip)","side.?effect"]},{text: "It results from a policy",ways: [[["effect*","result*","outcome*","caus*","happen*","policy","side"]]]}],model: "An effect of a policy that the government did not plan for."}]
},
{
  id: "ec-word-merger",
  name: "Merger",
  subj: "econ",
  topic: "Government intervention",
  start: "Q",
  why: "Bigger can mean lower costs as well as less competition.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When two or more firms join together to become one firm.",options: ["Merger","Cartel","Nationalisation","Joint supply"],answer: 0,why: "Bigger can mean lower costs as well as less competition."}],
  Q: [{kind: "type",prompt: "Define a merger. [2]",points: [{text: "Two or more firms",ways: [[["two","more","firm*","companies","businesses"]]],not: ["split*"]},{text: "Become one",ways: [[["single","join*","combin*","together","unit*","integrat*","one firm","one company","one business","become one","into one"]]],not: ["split*","fix*"]}],model: "When two or more firms join together to become one firm."}]
},
{
  id: "ec-word-illegal-market",
  name: "Illegal market",
  subj: "econ",
  topic: "Government intervention",
  start: "Q",
  why: "A price ceiling creates one because some buyers still pay more.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A market where goods are traded outside the law, often because of a maximum price, a high tax or a ban.",options: ["Illegal market","Missing market","Contestable market","Competitive market"],answer: 0,why: "A price ceiling creates one because some buyers still pay more."}],
  Q: [{kind: "type",prompt: "Define an illegal market, and give one cause. [2]",points: [{text: "Goods are traded outside the law",ways: [[["against law","outside law","break* law","not legal","not allowed","unlawful*","unofficial*","secret*","hidden","evad*","black market","banned goods","sold illegal*","sell* illegal*","traded illegal*","trad* illegal*","bought illegal*","buy* illegal*","illegal goods","illegal trad*"]]]},{text: "Often caused by a maximum price, a tax or a ban",ways: [[["maximum price","price ceiling","tax*","ban","bans","shortage*","price control*","ceiling","regulat*"]]]}],model: "A market where goods are traded outside the law, often because of a maximum price, a high tax or a ban."}]
},
{
  id: "ec-word-gdp",
  name: "GDP",
  subj: "econ",
  topic: "Measures of economic performance",
  start: "Q",
  why: "Total output inside the country, whoever owns the firm.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The total value of all goods and services produced in a country in a year.",options: ["GDP","Current account","Price level","National debt"],answer: 0,why: "Total output inside the country, whoever owns the firm."}],
  Q: [{kind: "type",prompt: "Define gross domestic product. [2]",points: [{text: "The value of all goods and services produced",ways: [[["value","total","all","amount"],["good*","service*","output","everything"]]],not: ["other countries","imported"]},{text: "In a country in a year",ways: [[["year","period","time","annual*","quarter","12 months"],["country","economy","nation*","uk","domestically"]]]}],model: "The total value of all goods and services produced in a country in a year."}]
},
{
  id: "ec-word-nominal-gdp",
  name: "Nominal GDP",
  subj: "econ",
  topic: "Measures of economic performance",
  start: "Q",
  why: "It can rise just because prices did.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The value of output measured at current prices, so it has not been adjusted for inflation.",options: ["Nominal GDP","Real GDP","GDP per head","Potential output"],answer: 0,why: "It can rise just because prices did."}],
  Q: [{kind: "type",prompt: "Define nominal GDP. [2]",points: [{text: "Not adjusted for inflation",ways: [[["not adjust*","not tak*","not account*","not been","without","before","ignor*","hasn't","includ*","not remov*","no adjust*","isn't"],["inflation","price*","adjust*"]],[["current price*"]]],not: ["constant price*","with inflation removed","not current"]},{text: "The value of output",ways: [[["output","good*","service*","produced","value"]]]}],model: "The value of output measured at current prices, so it has not been adjusted for inflation."}]
},
{
  id: "ec-word-ad",
  name: "Aggregate demand",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Total planned spending, not demand for one good.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The total planned spending on an economy’s goods and services at each price level.",options: ["Aggregate demand","Aggregate supply","National income","Consumption"],answer: 0,why: "Total planned spending, not demand for one good."}],
  Q: [{kind: "type",prompt: "Define aggregate demand. [2]",points: [{text: "Total planned spending on goods and services",ways: [[["total","all","sum","overall","c i g","planned"],["spend*","spent","expenditure","good*","services","consumption"]],[["c + i + g","c i g","c+i+g*","total demand","all demand","demand all","overall demand"]],[["consumption"],["investment"],["government"],["exports"]]],not: ["firms willing","firms produc*","total output","total supply"]},{text: "At each price level",ways: [[["price level*","given price","any price","time","period"]]]}],model: "The total planned spending on an economy’s goods and services at each price level."}]
},
{
  id: "ec-word-as",
  name: "Aggregate supply",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "The whole economy, not one market.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The total output that firms in an economy are willing and able to produce at each price level.",options: ["Aggregate supply","Aggregate demand","Productivity","Real GDP"],answer: 0,why: "The whole economy, not one market."}],
  Q: [{kind: "type",prompt: "Define aggregate supply. [2]",points: [{text: "The total output firms are willing to produce",ways: [[["total","all","overall","sum"],["output","produc*","make","firm*"]],[["total supply","overall supply","supply all","total amount supplied"]]],not: ["spending","expenditure","demand"]},{text: "At each price level",ways: [[["price level*","given price","any price","time","period"]]]}],model: "The total output that firms in an economy are willing and able to produce at each price level."}]
},
{
  id: "ec-word-sras",
  name: "Short-run aggregate supply",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Costs shift it. That is the quickest way to tell it from LRAS.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Total planned output at each price level when factor prices are fixed.",options: ["Short-run aggregate supply","Long-run aggregate supply","Aggregate demand","Trend growth"],answer: 0,why: "Costs shift it. That is the quickest way to tell it from LRAS."}],
  Q: [{kind: "type",prompt: "Define short-run aggregate supply. [2]",points: [{text: "Total output at each price level",ways: [[["output","produc*","goods","amount"],["total","all","economy","firms","price level","overall"]]],not: ["spending","expenditure"]},{text: "When factor prices are fixed",ways: [[["wage*","cost*","factor price*","factor*","input*","resource price*"],["fixed","constant","same","unchanged","not chang*","given","don't change"]]]}],model: "Total planned output at each price level when factor prices are fixed."}]
},
{
  id: "ec-word-lras",
  name: "Long-run aggregate supply",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Only the quantity and quality of the factors shift it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The economy’s normal capacity level of output when all factors are fully employed. It does not depend on the price level.",options: ["Long-run aggregate supply","Short-run aggregate supply","Aggregate demand","Actual output"],answer: 0,why: "Only the quantity and quality of the factors shift it."}],
  Q: [{kind: "type",prompt: "Define long-run aggregate supply. [2]",points: [{text: "Output when all factors are fully employed",ways: [[["full*","normal","maximum","potential","capacity","all"]]]},{text: "It does not depend on the price level",ways: [[["vertical","price*"],["not","doesn't","independent","no","any"]],[["vertical","independent"]]]}],model: "The economy’s normal capacity level of output when all factors are fully employed. It does not depend on the price level."}]
},
{
  id: "ec-word-consumption",
  name: "Consumption",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "The biggest part of AD, at roughly 60% in the UK.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Spending by households on goods and services.",options: ["Consumption","Investment","Government spending","Saving"],answer: 0,why: "The biggest part of AD, at roughly 60% in the UK."}],
  Q: [{kind: "type",prompt: "Define consumption. [2]",points: [{text: "Spending by households",ways: [[["household*","consumer*","people","individual*","families"]]],not: ["government","by firms","by businesses"]},{text: "On goods and services",ways: [[["spend*","spent","expenditure","purchas*","buy*"]]],not: ["not spend*","not spent","don't spend*","unspent"]}],model: "Spending by households on goods and services."}]
},
{
  id: "ec-word-investment",
  name: "Investment",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Buying shares is saving. Firms buying machines is investment.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Spending by firms on capital goods, such as machinery and factories.",options: ["Investment","Saving","Consumption","Portfolio investment"],answer: 0,why: "Buying shares is saving. Firms buying machines is investment."}],
  Q: [{kind: "type",prompt: "Define investment. [2]",points: [{text: "Spending by firms",ways: [[["firm*","business*","compan*","producer*"]]]},{text: "On capital goods",ways: [[["capital","machin*","equipment","factor*","building*","technology","plant"]]]}],model: "Spending by firms on capital goods, such as machinery and factories."}]
},
{
  id: "ec-word-saving",
  name: "Saving",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "It is a withdrawal, so it takes spending out of the circular flow.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The part of disposable income that households do not spend.",options: ["Saving","Investment","Consumption","Transfer payment"],answer: 0,why: "It is a withdrawal, so it takes spending out of the circular flow."}],
  Q: [{kind: "type",prompt: "Define saving. [2]",points: [{text: "The part of income",ways: [[["income","disposable","earn*","money","wage*"]]]},{text: "That is not spent",ways: [[["not","unspent","isn't","don't","left","without","rather","instead","set aside","put aside"],["spen*","consum*","over","future"]],[["unspent","left over","set aside","put aside"]]]}],model: "The part of disposable income that households do not spend."}]
},
{
  id: "ec-word-disposable-income",
  name: "Disposable income",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Income tax changes hit consumption through this.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The income households have left after direct taxes are taken off and benefits are added.",options: ["Disposable income","National income","Real income","Primary income"],answer: 0,why: "Income tax changes hit consumption through this."}],
  Q: [{kind: "type",prompt: "Define disposable income. [2]",points: [{text: "Income after direct taxes",ways: [[["after","minus","less","taken","remov*","subtract*","deduct*","left","net"],["tax*"]]],not: ["before tax*"]},{text: "With benefits added",ways: [[["benefit*","transfer*","welfare","save","spend*"]]],not: ["before","benefit* taken","benefit* deducted","minus benefit*","without benefit*"]}],model: "The income households have left after direct taxes are taken off and benefits are added."}]
},
{
  id: "ec-word-net-exports",
  name: "Net exports",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "It is the X − M in AD.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The value of exports minus the value of imports.",options: ["Net exports","Gross exports","Terms of trade","Foreign direct investment"],answer: 0,why: "It is the X − M in AD."}],
  Q: [{kind: "type",prompt: "Define net exports. [1]",points: [{text: "Exports minus imports",re: ["(export\\w*|\\bx) *(minus|less|subtract|take away|-|–|−).{0,20}(import|\\bm\\b)","difference between.*(export.*import|import.*export)","export\\w* (exceed|over|above|greater|more|than|are more|are greater).*import","(more|much).*export.* than .*import","(subtract|tak|deduct|minus)\\w* (away )?(the )?(value of )?(total )?imports from"]}],model: "The value of exports minus the value of imports."}]
},
{
  id: "ec-word-circular-flow",
  name: "Circular flow of income",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Income, output and spending are three views of one flow.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The flow of income, spending and output between households and firms in an economy.",options: ["Circular flow of income","Economic cycle","Balance of payments","Credit creation"],answer: 0,why: "Income, output and spending are three views of one flow."}],
  Q: [{kind: "type",prompt: "Define the circular flow of income. [2]",points: [{text: "Between households and firms",ways: [[["household*","consumer*"],["firm*","business*","producer*"]]]},{text: "Income and spending flow round",ways: [[["spend*","spent","money","wage*","output","expenditure","good*","factor*"]]]}],model: "The flow of income, spending and output between households and firms in an economy."}]
},
{
  id: "ec-word-injection",
  name: "Injection",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Learn the three: investment, government spending and exports.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Spending that enters the circular flow from outside it: investment, government spending and exports.",options: ["Injection","Withdrawal","Multiplier","Transfer"],answer: 0,why: "Learn the three: investment, government spending and exports."}],
  Q: [{kind: "type",prompt: "Define an injection, with two examples. [2]",points: [{text: "Spending that enters the circular flow",ways: [[["enter*","add*","into","put","new","extra","increas*","comes"],["spend*","money","flow*","income"]]]},{text: "Two correct examples",ways: [[["investment","i"],["government","exports","g"]],[["government","g"],["exports","x"]]]}],model: "Spending that enters the circular flow from outside it: investment, government spending and exports."}]
},
{
  id: "ec-word-withdrawal",
  name: "Withdrawal",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Learn the three: saving, taxation and imports. They are also called leakages.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Income that leaves the circular flow: saving, taxation and imports.",options: ["Withdrawal","Injection","Investment","Accelerator"],answer: 0,why: "Learn the three: saving, taxation and imports. They are also called leakages."}],
  Q: [{kind: "type",prompt: "Define a withdrawal, with two examples. [2]",points: [{text: "Income that leaves the circular flow",ways: [[["leav*","leak*","out","taken","remov*","lost","not passed"],["income","money","spend*","flow*"]]]},{text: "Two correct examples",ways: [[["sav*","s"],["tax*","import*"]],[["tax*"],["import*"]]]}],model: "Income that leaves the circular flow: saving, taxation and imports."}]
},
{
  id: "ec-word-mpc",
  name: "Marginal propensity to consume",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "The multiplier is 1 ÷ (1 − MPC), so this is the number you need.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The proportion of an increase in income that is spent on consumption.",options: ["Marginal propensity to consume","Marginal propensity to save","Average propensity to consume","Accelerator coefficient"],answer: 0,why: "The multiplier is 1 ÷ (1 − MPC), so this is the number you need."}],
  Q: [{kind: "type",prompt: "Define the marginal propensity to consume. [2]",points: [{text: "The proportion of extra income",ways: [[["extra","additional","increas*","chang*","rise*","more","next","another","each"],["income","pound","earn*"]]]},{text: "That is spent",ways: [[["spent","spend*","consumption","is consumed","are consumed","gets consumed","goes consumption"]]],not: ["saved"]}],model: "The proportion of an increase in income that is spent on consumption."}]
},
{
  id: "ec-word-national-income",
  name: "National income",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Output, income and expenditure all measure the same total.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The total income earned by the factors of production in an economy over a period of time.",options: ["National income","Disposable income","National debt","Primary income"],answer: 0,why: "Output, income and expenditure all measure the same total."}],
  Q: [{kind: "type",prompt: "Define national income. [2]",points: [{text: "Total income in the economy",ways: [[["total","all","sum","value","overall"],["income*","earn*","output","good*","wage*"]]]},{text: "Over a period of time",ways: [[["year","time","period","annual*"]]]}],model: "The total income earned by the factors of production in an economy over a period of time."}]
},
{
  id: "ec-word-macro-equilibrium",
  name: "Macroeconomic equilibrium",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Equilibrium is not the same as full employment.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The level of real GDP and the price level where aggregate demand equals aggregate supply.",options: ["Macroeconomic equilibrium","Full employment","Market equilibrium","Balance of trade"],answer: 0,why: "Equilibrium is not the same as full employment."}],
  Q: [{kind: "type",prompt: "Define macroeconomic equilibrium. [1]",points: [{text: "Aggregate demand equals aggregate supply",ways: [[["ad","aggregate demand","total demand"],["equal*","meet*","cross*","same","intersect*"],["as","sras","aggregate supply","total supply","lras"]],[["ad as","ad sras","ad lras"]],[["injections"],["equal*"],["withdrawals","leakages"]]]}],model: "The level of real GDP and the price level where aggregate demand equals aggregate supply."}]
},
{
  id: "ec-word-price-level",
  name: "Price level",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Label the AD/AS axis with this, never with “price”.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The average of the prices of all goods and services in an economy.",options: ["Price level","Inflation rate","Market price","Real value"],answer: 0,why: "Label the AD/AS axis with this, never with “price”."}],
  Q: [{kind: "type",prompt: "Define the general price level. [2]",points: [{text: "The average of prices",ways: [[["average","overall","mean","weighted"]]],not: ["income*","wage*","rate","one good"]},{text: "Of all goods and services in the economy",ways: [[["all","economy","good*","service*","basket"]]]}],model: "The average of the prices of all goods and services in an economy."}]
},
{
  id: "ec-word-spare-capacity",
  name: "Spare capacity",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "It decides whether higher AD raises output, prices, or both.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When an economy has unused resources so it could produce more.",options: ["Spare capacity","Full employment output","Positive output gap","Diseconomies of scale"],answer: 0,why: "It decides whether higher AD raises output, prices, or both."}],
  Q: [{kind: "type",prompt: "Define spare capacity. [2]",points: [{text: "Resources are unused",ways: [[["unused","unemploy*","idle","not used","not being used","underus*","underutili*","not fully","spare resources","available"]]]},{text: "The economy could produce more",ways: [[["more","increas*","below","under","expand*","less than","rise*","higher","grow*"],["produc*","output","potential","gdp","make","growth"]],[["below capacity","under capacity","below full","under full","less than capacity","less than full","could grow","can grow","could expand","can expand"]]]}],model: "When an economy has unused resources so it could produce more."}]
},
{
  id: "ec-word-wealth-effect",
  name: "Wealth effect",
  subj: "econ",
  topic: "Aggregate demand and supply",
  start: "Q",
  why: "Link it to house prices and Bank Rate.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When a rise in the value of people’s assets makes them spend more.",options: ["Wealth effect","Multiplier effect","Income effect","Accelerator effect"],answer: 0,why: "Link it to house prices and Bank Rate."}],
  Q: [{kind: "type",prompt: "Define the wealth effect. [2]",points: [{text: "The value of assets rises",ways: [[["house*","asset*","share*","propert*","value"],["ris*","increas*","up","higher","chang*","more","grow*"]]],not: ["house* fall*","house* decreas*","house* drop*","price* fall*","price* decreas*","price* drop*","asset* fall*","asset* decreas*","asset* drop*","value* fall*","value* decreas*","value* drop*","wealth fall*","wealth decreas*","wealth drop*"]},{text: "People spend more",ways: [[["spend*","consum*","spent"],["more","increas*","rise*","rising","higher","up","encourag*","confiden*","extra"]]],not: ["spend* less","less spend*","consum* less","consum* fall*","spend* fall*"]}],model: "When a rise in the value of people’s assets makes them spend more."}]
},
{
  id: "ec-word-short-run-growth",
  name: "Short-run growth",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "AD causes it, and it needs spare capacity.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>An increase in real GDP from using spare capacity, usually caused by a rise in aggregate demand.",options: ["Short-run growth","Long-run economic growth","Economic development","Trend growth"],answer: 0,why: "AD causes it, and it needs spare capacity."}],
  Q: [{kind: "type",prompt: "Define short-run economic growth. [2]",points: [{text: "Real GDP rises",ways: [[["gdp","output"],["ris*","increas*","up","higher","more","grow*"]]],not: ["fall*","lras"]},{text: "By using spare capacity",ways: [[["spare","unused","idle","existing","ad","aggregate demand","demand"]]]}],model: "An increase in real GDP from using spare capacity, usually caused by a rise in aggregate demand."}]
},
{
  id: "ec-word-long-run-growth",
  name: "Long-run growth",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "Say productive potential, then shift LRAS.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>An increase in the productive potential of the economy, shown by LRAS shifting right.",options: ["Long-run growth","Short-run economic growth","Sustainable growth","Economic recovery"],answer: 0,why: "Say productive potential, then shift LRAS."}],
  Q: [{kind: "type",prompt: "Define long-run economic growth. [2]",points: [{text: "Productive potential rises",ways: [[["potential","capacity","ability to produce","lras","ppf","aggregate supply","maximum output"]]],not: ["spare","unused","fall*"]},{text: "It rises, so LRAS shifts right",ways: [[["ris*","increas*","right","outward*","expand*","higher","more","growth capacity","growth potential","growth productive"]]],not: ["spare","unused"]}],model: "An increase in the productive potential of the economy, shown by LRAS shifting right."}]
},
{
  id: "ec-word-economic-cycle",
  name: "Economic cycle",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "The four phases are boom, slowdown, recession and recovery.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The regular rises and falls in real GDP growth around its long-run trend.",options: ["Economic cycle","Circular flow of income","Trend rate of growth","Phillips curve"],answer: 0,why: "The four phases are boom, slowdown, recession and recovery."}],
  Q: [{kind: "type",prompt: "Define the economic cycle. [2]",points: [{text: "Rises and falls in real GDP",ways: [[["fluctuat*","ups","up","ris*","boom*","variation*","chang*","swing*","increas*"],["down*","fall*","recession*","gdp","output","growth","bust*","slump*"]]]},{text: "Around the long-run trend",ways: [[["trend*","average","long*","time"]]]}],model: "The regular rises and falls in real GDP growth around its long-run trend."}]
},
{
  id: "ec-word-positive-gap",
  name: "Positive output gap",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "It means inflation is likely to speed up.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When actual output is above the economy’s potential output.",options: ["Positive output gap","Negative output gap","Trade surplus","Spare capacity"],answer: 0,why: "It means inflation is likely to speed up."}],
  Q: [{kind: "type",prompt: "Define a positive output gap. [1]",points: [{text: "Actual output is above potential output",re: ["(actual|real|current|gdp|output|economy|produc).*(above|greater|exceed|higher|more|beyond|over|bigger|larger).*(pot\\w*|trend|capacity|normal|full employment|lras|maximum)","(pot\\w*|trend|capacity|normal|full employment|lras|maximum).*(below|less|lower|under|smaller|beneath).*(actual|real|current)"]}],model: "When actual output is above the economy’s potential output."}]
},
{
  id: "ec-word-negative-gap",
  name: "Negative output gap",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "It means spare capacity and unemployment.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When actual output is below the economy’s potential output.",options: ["Negative output gap","Positive output gap","Budget deficit","Trade deficit"],answer: 0,why: "It means spare capacity and unemployment."}],
  Q: [{kind: "type",prompt: "Define a negative output gap. [1]",points: [{text: "Actual output is below potential output",re: ["(actual|real|current|gdp|output|economy|produc).*(below|less|lower|under|smaller|beneath).*(pot\\w*|trend|capacity|normal|full employment|lras|maximum)","(pot\\w*|trend|capacity|normal|full employment|lras|maximum).*(above|greater|exceed|higher|more|beyond|over|bigger|larger).*(actual|real|current)"]}],model: "When actual output is below the economy’s potential output."}]
},
{
  id: "ec-word-potential-output",
  name: "Potential output",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "Actual output can sit above it for a while, which is a positive output gap.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The output an economy can sustain when all its factors of production are fully employed.",options: ["Potential output","Actual output","Nominal GDP","Labour productivity"],answer: 0,why: "Actual output can sit above it for a while, which is a positive output gap."}],
  Q: [{kind: "type",prompt: "Define potential output. [2]",points: [{text: "All factors are fully employed",ways: [[["full*","all","normal"],["employ*","use*","using","capacity","resource*","factor*"]]]},{text: "The output the economy can produce",ways: [[["can","could","able","maximum","sustain*","highest","most","possible"]]]}],model: "The output an economy can sustain when all its factors of production are fully employed."}]
},
{
  id: "ec-word-trend-growth",
  name: "Trend growth",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "It is how fast LRAS moves, about 2.5% a year in the UK before 2008.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The average rate at which an economy’s productive potential grows over the long run.",options: ["Trend growth","Actual growth","Nominal growth","Recovery"],answer: 0,why: "It is how fast LRAS moves, about 2.5% a year in the UK before 2008."}],
  Q: [{kind: "type",prompt: "Define the trend rate of growth. [2]",points: [{text: "The average rate of growth",ways: [[["average","sustain*","mean","typical","normal"]]],not: ["price*","inflation"]},{text: "Over the long run",ways: [[["long*","time","years","period","potential","capacity"]]]}],model: "The average rate at which an economy’s productive potential grows over the long run."}]
},
{
  id: "ec-word-boom",
  name: "Boom",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "Expect a positive output gap and demand-pull inflation.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The phase of the economic cycle when real GDP grows fast, often above its trend rate.",options: ["Boom","Recession","Slowdown","Deflation"],answer: 0,why: "Expect a positive output gap and demand-pull inflation."}],
  Q: [{kind: "type",prompt: "Define a boom. [2]",points: [{text: "Real GDP grows fast",ways: [[["fast*","high*","rapid*","strong*","quick*","above","peak*","rising"],["gdp","growth","output","econom*","trend","grow*"]]]},{text: "It is a phase of the economic cycle",ways: [[["cycle","phase","trend","stage","low unemployment","full capacity","capacity","positive output gap"]]]}],model: "The phase of the economic cycle when real GDP grows fast, often above its trend rate."}]
},
{
  id: "ec-word-asset-bubble",
  name: "Asset price bubble",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "The 2008 crisis followed one in housing.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When the price of an asset rises far above its true value and then crashes.",options: ["Asset price bubble","Cost-push inflation","Boom","Currency appreciation"],answer: 0,why: "The 2008 crisis followed one in housing."}],
  Q: [{kind: "type",prompt: "Define an asset price bubble, and say how it usually ends. [2]",points: [{text: "The price rises far above its true value",ways: [[["above","over*","beyond","more","exceed*","higher","unsustainabl*","far"],["value","worth","real","true","price*","fundamental*"]]]},{text: "The price then crashes",ways: [[["crash*","burst*","collaps*","fall*","drop*","pop*","plummet*"]]]}],model: "When the price of an asset rises far above its true value and then crashes."}]
},
{
  id: "ec-word-animal-spirits",
  name: "Animal spirits",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "Keynes used it to explain why investment swings so much.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The confidence and emotion of business people and consumers, which drive their spending and investment decisions.",options: ["Animal spirits","Herding","Rational behaviour","Bounded self-control"],answer: 0,why: "Keynes used it to explain why investment swings so much."}],
  Q: [{kind: "type",prompt: "Define animal spirits. [2]",points: [{text: "Confidence and emotion",ways: [[["confiden*","emotion*","mood*","optimis*","pessimis*","feeling*","instinct*","sentiment","gut"]]]},{text: "Drive decisions to spend and invest",ways: [[["spend*","invest*","decision*","economic","behav*","consumer*","business*"]]]}],model: "The confidence and emotion of business people and consumers, which drive their spending and investment decisions."}]
},
{
  id: "ec-word-herding",
  name: "Herding",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "It turns a small rise in price into a bubble.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When people copy the decisions of others instead of making their own judgement.",options: ["Herding","Animal spirits","Speculation","Anchoring"],answer: 0,why: "It turns a small rise in price into a bubble."}],
  Q: [{kind: "type",prompt: "Define herding. [2]",points: [{text: "People copy others",ways: [[["copy*","follow*","same as","imitat*","crowd","mimic*"],["other*","people","everyone","crowd","group","majority","each"]]],not: ["instead cop*","rather cop*","without cop*","not cop*","instead follow*","not follow*"]},{text: "Instead of using their own judgement",ways: [[["instead","own","without","rather","independent*"]]]}],model: "When people copy the decisions of others instead of making their own judgement."}]
},
{
  id: "ec-word-speculation",
  name: "Speculation",
  subj: "econ",
  topic: "Economic growth",
  start: "Q",
  why: "Money moves on what people expect, not on what is true today.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Buying an asset in the hope of selling it later at a higher price to make a profit.",options: ["Speculation","Investment","Hedging","Arbitrage"],answer: 0,why: "Money moves on what people expect, not on what is true today."}],
  Q: [{kind: "type",prompt: "Define speculation. [2]",points: [{text: "Buying an asset",ways: [[["buy*","bought","purchas*","trad*","invest*","sell*"]]]},{text: "Hoping to profit from a change in price",ways: [[["profit*","gain*","higher price","price"],["rise*","rising","chang*","hope","hoping","expect*","later","future","go"]],[["profit*"]],[["sell*"],["more","higher","later","profit*"]]]}],model: "Buying an asset in the hope of selling it later at a higher price to make a profit."}]
},
{
  id: "ec-word-inflation",
  name: "Inflation",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "It is the general price level, not the price of one good.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A sustained rise in the general price level.",options: ["Inflation","Deflation","Disinflation","Real wage growth"],answer: 0,why: "It is the general price level, not the price of one good."}],
  Q: [{kind: "type",prompt: "Define inflation. [2]",points: [{text: "A sustained rise",ways: [[["ris*","rise","increas*","up","grow*","higher"]]],not: ["fall*","slow*","decreas*","deflation"]},{text: "In the general price level",ways: [[["price level*","general","average","overall","cost of living","prices"]]],not: ["one good","single good","one product","one item"]}],model: "A sustained rise in the general price level."}]
},
{
  id: "ec-word-deflation",
  name: "Deflation",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "The inflation rate is negative. That is not the same as a falling inflation rate.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A sustained fall in the general price level.",options: ["Deflation","Disinflation","Depreciation","Recession"],answer: 0,why: "The inflation rate is negative. That is not the same as a falling inflation rate."}],
  Q: [{kind: "type",prompt: "Define deflation. [2]",points: [{text: "A fall",ways: [[["fall*","decreas*","drop*","declin*","negative","reduc*","down","lower*"]]],not: ["rate falls","rate of inflation","still ris*","slow*","more slowly"]},{text: "In the general price level",ways: [[["price level*","general","average","overall","prices"]]],not: ["one good","single good","one product","one item"]}],model: "A sustained fall in the general price level."}]
},
{
  id: "ec-word-disinflation",
  name: "Disinflation",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "Prices are still going up. That is the whole point of the term.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A fall in the rate of inflation, so prices still rise but more slowly.",options: ["Disinflation","Deflation","Stagflation","Hyperinflation"],answer: 0,why: "Prices are still going up. That is the whole point of the term."}],
  Q: [{kind: "type",prompt: "Define disinflation. [2]",points: [{text: "The rate of inflation falls",ways: [[["fall*","decreas*","slow*","lower*","drop*","declin*","reduc*","less"],["rate","inflation","slow*","ris*","increas*"]]]},{text: "Prices still rise",ways: [[["still","but","continu*"],["ris*","increas*","up","positive","grow*"]],[["ris* slow*","increas* slow*","slow* ris*","slow* increas*"]]]}],model: "A fall in the rate of inflation, so prices still rise but more slowly."}]
},
{
  id: "ec-word-demand-pull",
  name: "Demand-pull inflation",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "Higher interest rates work on this kind.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A rise in the general price level caused by aggregate demand growing faster than aggregate supply.",options: ["Demand-pull inflation","Cost-push inflation","Disinflation","Hyperinflation"],answer: 0,why: "Higher interest rates work on this kind."}],
  Q: [{kind: "type",prompt: "Define demand-pull inflation. [2]",points: [{text: "Aggregate demand grows",ways: [[["ad","aggregate demand","total demand","spending","excess demand"],["rise*","rising","increas*","grow*","faster","shift*","excess","exceed*","high*","more","too much","outstrip*"]],[["too much demand","high* demand","more demand","excess* demand","demand exceed*","demand outstrip*","demand rise*","demand increas*","demand grow*"]]]},{text: "Faster than the economy can supply",ways: [[["supply","capacity","output","produc*","sras","lras"],["faster","exceed*","excess","more","outstrip*","than","greater","beyond","cannot","can't","not","full","keep up"]],[["than as","exceed* as","outstrip* as","excess demand","few* goods"]]]}],model: "A rise in the general price level caused by aggregate demand growing faster than aggregate supply."}]
},
{
  id: "ec-word-cost-push",
  name: "Cost-push inflation",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "Higher interest rates do not cure the cause, which is a good evaluation point.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A rise in the general price level caused by higher costs of production.",options: ["Cost-push inflation","Demand-pull inflation","Deflation","Asset price inflation"],answer: 0,why: "Higher interest rates do not cure the cause, which is a good evaluation point."}],
  Q: [{kind: "type",prompt: "Define cost-push inflation. [2]",points: [{text: "Costs rise",ways: [[["ris*","increas*","higher","up","grow*","more","expensive","dearer"],["cost*","wage*","material*","energy","oil","input*","import*","production"]]],not: ["cost* fall*","cost* decreas*","lower cost*","falling cost*","wage* fall*"]},{text: "These are costs of production",ways: [[["production","wage*","raw material*","energy","oil","import*","sras","input*","factor*","cost* firm*","firm* cost*","cost* business*","business* cost*"]]]}],model: "A rise in the general price level caused by higher costs of production."}]
},
{
  id: "ec-word-stagflation",
  name: "Stagflation",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "A supply shock causes it, and policy cannot fix both halves at once.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When an economy has high inflation together with low growth and high unemployment.",options: ["Stagflation","Demand-pull inflation","Disinflation","Economic boom"],answer: 0,why: "A supply shock causes it, and policy cannot fix both halves at once."}],
  Q: [{kind: "type",prompt: "Define stagflation. [2]",points: [{text: "High inflation",re: ["^(?!.*\\b(low|lower|falling|no) inflation).*(inflation|rising price|price\\w* (are |is )?(ris|increas|going up)|higher price)"]},{text: "Low growth and high unemployment",re: ["^(?!.*\\b(low|lower|falling) unemployment).*(unemploy|(low|slow|no|weak|negative|falling|little)\\b.{0,12}(growth|output|gdp)|stagnan|stagnat|recession|shrink)"]}],model: "When an economy has high inflation together with low growth and high unemployment."}]
},
{
  id: "ec-word-unemployment",
  name: "Unemployment",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "Not working is not enough. The person must want a job and be looking.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>People of working age without a job who are willing and able to work and are looking for a job.",options: ["Unemployment","Economic inactivity","Underemployment","Labour immobility"],answer: 0,why: "Not working is not enough. The person must want a job and be looking."}],
  Q: [{kind: "type",prompt: "Define unemployment. [2]",points: [{text: "Without a job",ways: [[["without","no","not","out of","don't have","jobless","lack","can't find","cannot find","unable find"],["job*","work*","employ*"]]]},{text: "Willing and able to work, and looking",ways: [[["willing","able","seeking","looking","search*","actively","want*"]]],not: ["not want","not looking","not seeking","not willing","not actively","don't want","aren't looking","isn't looking"]}],model: "People of working age without a job who are willing and able to work and are looking for a job."}]
},
{
  id: "ec-word-frictional",
  name: "Frictional unemployment",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "Some of it always exists, even in a boom.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Short-term unemployment of workers who are moving between jobs.",options: ["Frictional unemployment","Structural unemployment","Cyclical unemployment","Seasonal unemployment"],answer: 0,why: "Some of it always exists, even in a boom."}],
  Q: [{kind: "type",prompt: "Define frictional unemployment. [2]",points: [{text: "Workers moving between jobs",ways: [[["between","moving","switch*","chang*","search*","looking","next","new"]]]},{text: "It is short term",ways: [[["short*","temporar*","brief","weeks","while"]]]}],model: "Short-term unemployment of workers who are moving between jobs."}]
},
{
  id: "ec-word-seasonal",
  name: "Seasonal unemployment",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "Statistics are adjusted for it, so month to month changes can be compared.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Unemployment caused by regular changes in demand at certain times of the year, such as in tourism.",options: ["Seasonal unemployment","Frictional unemployment","Structural unemployment","Real wage unemployment"],answer: 0,why: "Statistics are adjusted for it, so month to month changes can be compared."}],
  Q: [{kind: "type",prompt: "Define seasonal unemployment, and name an industry it affects. [2]",points: [{text: "Demand changes at certain times of the year",ways: [[["time*","month*","part*","period*"],["year","demand"]],[["summer","winter","christmas","spring","autumn"]]]},{text: "A correct industry",ways: [[["touris*","ski*","farm*","agricultur*","fruit","hotel*","retail","santa","holiday*","ice cream","harvest*","lifeguard*","resort*","construction","shop*"]]]}],model: "Unemployment caused by regular changes in demand at certain times of the year, such as in tourism."}]
},
{
  id: "ec-word-voluntary",
  name: "Voluntary unemployment",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "Compare it with involuntary: the difference is the going wage.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When people choose not to accept a job at the going wage rate.",options: ["Voluntary unemployment","Involuntary unemployment","Real wage unemployment","Cyclical unemployment"],answer: 0,why: "Compare it with involuntary: the difference is the going wage."}],
  Q: [{kind: "type",prompt: "Define voluntary unemployment. [2]",points: [{text: "People choose not to take a job",ways: [[["choos*","chose","choice","refus*","reject*","not willing","turn* down","decid*","not accept*","don't want","do not want","not to take"]]],not: ["cannot find","can't find","unable"]},{text: "At the going wage rate",ways: [[["wage*","pay","salary"]]]}],model: "When people choose not to accept a job at the going wage rate."}]
},
{
  id: "ec-word-involuntary",
  name: "Involuntary unemployment",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "Cyclical unemployment is the main kind.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When people are willing to work at the going wage rate but cannot find a job.",options: ["Involuntary unemployment","Voluntary unemployment","Frictional unemployment","Economic inactivity"],answer: 0,why: "Cyclical unemployment is the main kind."}],
  Q: [{kind: "type",prompt: "Define involuntary unemployment. [2]",points: [{text: "Willing to work at the going wage",ways: [[["willing","want*"],["work*","job*","wage*"]]],not: ["not willing","not want","don't want"]},{text: "They cannot find a job",ways: [[["cannot","can't","cant","unable","not","no","aren't","lack*","without"],["find","get","enough","available","jobs"]]],not: ["choos*","choose","refus*","reject*"]}],model: "When people are willing to work at the going wage rate but cannot find a job."}]
},
{
  id: "ec-word-phillips",
  name: "Short-run Phillips curve",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "It is the clearest way to show two objectives in conflict.",
  J: [{kind: "pick",prompt: "Which of these does the short-run Phillips curve show?",options: ["An inverse relationship between inflation and unemployment","A direct relationship between growth and inflation","A direct relationship between tax rates and tax revenue","An inverse relationship between bond prices and yields"],answer: 0,why: "It is the clearest way to show two objectives in conflict."}],
  Q: [{kind: "type",prompt: "Define the relationship shown by the short-run Phillips curve. [2]",points: [{text: "Inverse relationship",ways: [[["inverse*","tradeoff","trade off","opposite","negative relationship","negative correlation"]],[["fall*","lower*","decreas*","low","drop*"],["rise*","rising","increas*","high*","up"]],[["goes down","go down","down"],["up","goes up","rise*","increas*"]]],not: ["positive","direct relationship"]},{text: "Between inflation and unemployment",ways: [[["inflation","wage*","price*"],["unemploy*"]]]}],model: "An inverse relationship between inflation and unemployment."}]
},
{
  id: "ec-word-price-stability",
  name: "Price stability",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "Stable does not mean zero. The UK target is 2%.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When the general price level rises slowly and steadily, at the UK target of 2% CPI inflation a year.",options: ["Price stability","Deflation","Full employment","Fixed exchange rate"],answer: 0,why: "Stable does not mean zero. The UK target is 2%."}],
  Q: [{kind: "type",prompt: "Define price stability, and give the UK target. [2]",points: [{text: "Inflation is low and steady",ways: [[["low*","slow*","stead*","stable","constant","little","small","not chang*","predictab*","near","close"]]],not: ["high inflation","inflation high","above"]},{text: "The UK target is 2% a year",ways: [[["two","2 percent","2 per cent","2 target","2 year","2 cpi","2 inflation","is 2","of 2","at 2","around 2","about 2","near 2"]]]}],model: "When the general price level rises slowly and steadily, at the UK target of 2% CPI inflation a year."}]
},
{
  id: "ec-word-real-wage",
  name: "Real wage",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "It can fall while your pay packet grows.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A wage adjusted for inflation, which shows how many goods and services it can buy.",options: ["Real wage","Nominal wage","Minimum wage","Gross wage"],answer: 0,why: "It can fall while your pay packet grows."}],
  Q: [{kind: "type",prompt: "Define the real wage. [2]",points: [{text: "Adjusted for inflation",ways: [[["inflation","price*","adjust*","cost of living"]]],not: ["not adjust*","before adjust*","before inflation","without adjust*","not tak*","not account*"]},{text: "Shows what the wage can buy",ways: [[["buy*","purchas*","good*","worth","afford*","after","adjust*","minus","remov*","account"]]]}],model: "A wage adjusted for inflation, which shows how many goods and services it can buy."}]
},
{
  id: "ec-word-inflation-expectations",
  name: "Inflation expectations",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "If people expect inflation, they help to cause it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>What people and firms think inflation will be in the future, which affects the wages they ask for and the prices they set.",options: ["Inflation expectations","Inflation target","Inflation rate","Consumer confidence"],answer: 0,why: "If people expect inflation, they help to cause it."}],
  Q: [{kind: "type",prompt: "Define inflation expectations, and say what they affect. [2]",points: [{text: "What people think inflation will be in future",ways: [[["think*","believ*","predict*","future","forecast*","will be","anticipat*","going to"]]]},{text: "It affects wage claims and prices",ways: [[["wage*","pay claim*","pay rise*","higher pay","more pay","spend*","set* price*","rais* price*","affect* price*","influenc* price*","push* price*"]]]}],model: "What people and firms think inflation will be in the future, which affects the wages they ask for and the prices they set."}]
},
{
  id: "ec-word-wage-price-spiral",
  name: "Wage-price spiral",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "It shows how one shock can keep inflation going.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When higher prices make workers demand higher wages, which raise firms’ costs and push prices up again.",options: ["Wage-price spiral","Wage discrimination","Accelerator effect","J-curve effect"],answer: 0,why: "It shows how one shock can keep inflation going."}],
  Q: [{kind: "type",prompt: "Define a wage-price spiral. [2]",points: [{text: "Higher prices lead to higher wages",ways: [[["higher","rise*","rising","increas*","more","demand*","ask*","claim*","want*"],["wage*","pay","paid","salar*"]]],not: ["paid less","wages fall*","lower wages","higher than prices"]},{text: "Higher wages raise costs and prices again",ways: [[["cost*","price*"],["again","rise*","rising","rais*","increas*","higher","up","push*","pass*","further","back"]],[["again","repeat*","cycle","loop"]]]}],model: "When higher prices make workers demand higher wages, which raise firms’ costs and push prices up again."}]
},
{
  id: "ec-word-velocity",
  name: "Velocity of circulation",
  subj: "econ",
  topic: "Macroeconomic objectives and policy",
  start: "Q",
  why: "It is V in MV = PQ, and monetarists assume it is constant.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The average number of times a unit of money is spent in a period of time.",options: ["Velocity of circulation","Money supply","Rate of inflation","Money multiplier"],answer: 0,why: "It is V in MV = PQ, and monetarists assume it is constant."}],
  Q: [{kind: "type",prompt: "Define the velocity of circulation. [2]",points: [{text: "The number of times money is spent",ways: [[["times","often","speed","rate","frequen*","fast","quick*"],["money","spent","pound*","used","changes hands","note*"]]],not: ["total amount","amount of money"]},{text: "In a period of time",ways: [[["period","year","time","given"]]]}],model: "The average number of times a unit of money is spent in a period of time."}]
},
{
  id: "ec-word-money",
  name: "Money",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "Anything can be money if people trust it enough to accept it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Anything that is widely accepted as a means of payment for goods and services.",options: ["Money","Wealth","Income","Credit"],answer: 0,why: "Anything can be money if people trust it enough to accept it."}],
  Q: [{kind: "type",prompt: "Define money. [2]",points: [{text: "Widely accepted",ways: [[["accept*","recognis*","trust*","agreed"]]]},{text: "As a means of payment",ways: [[["pay*","exchange","buy*","purchas*","transaction*","trade*"]]]}],model: "Anything that is widely accepted as a means of payment for goods and services."}]
},
{
  id: "ec-word-money-market",
  name: "Money market",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "Short term is the word that earns the mark.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The market for short-term borrowing and lending, usually for less than a year.",options: ["Money market","Capital market","Foreign exchange market","Labour market"],answer: 0,why: "Short term is the word that earns the mark."}],
  Q: [{kind: "type",prompt: "Define the money market. [2]",points: [{text: "For borrowing and lending",ways: [[["borrow*","lend*","loan*","finance","debt*","funds"]]]},{text: "For the short term",ways: [[["short*","year","overnight","12 months"]]],not: ["long*"]}],model: "The market for short-term borrowing and lending, usually for less than a year."}]
},
{
  id: "ec-word-capital-market",
  name: "Capital market",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "Shares and bonds both belong here.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The market where firms and governments raise medium-term and long-term finance by issuing shares and bonds.",options: ["Capital market","Money market","Foreign exchange market","Goods market"],answer: 0,why: "Shares and bonds both belong here."}],
  Q: [{kind: "type",prompt: "Define the capital market. [2]",points: [{text: "For long-term finance",ways: [[["long*","medium*"]]]},{text: "Through shares and bonds",ways: [[["share*","bond*","equit*","stock*"]]]}],model: "The market where firms and governments raise medium-term and long-term finance by issuing shares and bonds."}]
},
{
  id: "ec-word-forex",
  name: "Foreign exchange market",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "It is where the exchange rate is set.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The market where currencies are bought and sold.",options: ["Foreign exchange market","Money market","Stock market","Capital market"],answer: 0,why: "It is where the exchange rate is set."}],
  Q: [{kind: "type",prompt: "Define the foreign exchange market. [1]",points: [{text: "Currencies are bought and sold",ways: [[["currenc*","pound*","dollar*"],["buy*","bought","sold","sell*","trade*","exchanged","swap*","convert*"]]]}],model: "The market where currencies are bought and sold."}]
},
{
  id: "ec-word-bond",
  name: "Bond",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "Buying one makes you a lender. Buying a share makes you an owner.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A loan to a government or a firm that pays fixed interest and is repaid on a set date.",options: ["Bond","Share","Bank deposit","Mortgage"],answer: 0,why: "Buying one makes you a lender. Buying a share makes you an owner."}],
  Q: [{kind: "type",prompt: "Define a bond. [2]",points: [{text: "A loan to a government or a firm",ways: [[["loan*","debt","borrow*","lend*","iou","lent"]]]},{text: "Pays fixed interest and is repaid on a set date",ways: [[["interest","coupon","repaid","repay*","maturity","paid back","pays back"]]]}],model: "A loan to a government or a firm that pays fixed interest and is repaid on a set date."}]
},
{
  id: "ec-word-share",
  name: "Share",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "The dividend can be cut to nothing, unlike the coupon on a bond.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A part ownership of a company, which can pay its holder a dividend from profit.",options: ["Share","Bond","Loan","Treasury bill"],answer: 0,why: "The dividend can be cut to nothing, unlike the coupon on a bond."}],
  Q: [{kind: "type",prompt: "Define a share, and say what its holder can receive. [2]",points: [{text: "Part ownership of a company",ways: [[["part","stake","equity","ownership","owner*","piece","portion","own some","own percent*"]]],not: ["loan*","lend*"]},{text: "Can pay a dividend from profit",ways: [[["dividend*","profit*","vote*"]]]}],model: "A part ownership of a company, which can pay its holder a dividend from profit."}]
},
{
  id: "ec-word-coupon",
  name: "Coupon",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "It never changes, which is why the yield does.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The fixed amount of interest a bond pays each year.",options: ["Coupon","Yield","Maturity","Dividend"],answer: 0,why: "It never changes, which is why the yield does."}],
  Q: [{kind: "type",prompt: "Define the coupon on a bond. [2]",points: [{text: "A fixed amount of interest",ways: [[["interest","fixed payment","fixed amount","set amount","fixed return","fixed sum","guaranteed payment"]]],not: ["that changes","which changes","yield"]},{text: "Paid each year",ways: [[["year*","annual*","regular*","every","per"]]]}],model: "The fixed amount of interest a bond pays each year."}]
},
{
  id: "ec-word-yield",
  name: "Yield on a bond",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "When the bond’s price rises, this falls.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The annual coupon as a percentage of the bond’s current market price.",options: ["Yield on a bond","Coupon","Face value","Capital gain"],answer: 0,why: "When the bond’s price rises, this falls."}],
  Q: [{kind: "type",prompt: "Define the yield on a bond. [2]",points: [{text: "The coupon",ways: [[["coupon","interest","return","payment*"]]],not: ["percent* coupon","percent* interest","divid* coupon","divid* interest","proportion coupon","proportion interest"]},{text: "As a percentage of the market price",ways: [[["percent*","divid*","proportion","over","per cent","%"],["price","value","cost"]]]}],model: "The annual coupon as a percentage of the bond’s current market price."}]
},
{
  id: "ec-word-maturity",
  name: "Maturity date",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "The nearer it is, the closer the price gets to the face value.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The date when the borrower repays the face value of the bond.",options: ["Maturity date","Issue date","Yield","Coupon"],answer: 0,why: "The nearer it is, the closer the price gets to the face value."}],
  Q: [{kind: "type",prompt: "Define the maturity date of a bond. [1]",points: [{text: "When the borrower repays the bond",ways: [[["repaid","repay*","paid back","pays back","pay back","returned","end*","expire*","redeem*","value back","money back","loan back"]]]}],model: "The date when the borrower repays the face value of the bond."}]
},
{
  id: "ec-word-commercial-bank",
  name: "Commercial bank",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "This is the high street kind. An investment bank does not take your savings.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A bank that takes deposits from households and firms and lends to them.",options: ["Commercial bank","Investment bank","Central bank","Hedge fund"],answer: 0,why: "This is the high street kind. An investment bank does not take your savings."}],
  Q: [{kind: "type",prompt: "Define a commercial bank. [2]",points: [{text: "Takes deposits",ways: [[["deposit*","saving*","store*","current account*","save","savers"]]],not: ["not take*","not accept*"]},{text: "Makes loans",ways: [[["loan*","lend*","mortgage*","borrow*","overdraft*","credit"]]]}],model: "A bank that takes deposits from households and firms and lends to them."}]
},
{
  id: "ec-word-investment-bank",
  name: "Investment bank",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "Its risks can threaten ordinary savers if one bank does both jobs.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A bank that helps firms raise finance, advises on mergers and trades in financial markets.",options: ["Investment bank","Commercial bank","Central bank","Credit union"],answer: 0,why: "Its risks can threaten ordinary savers if one bank does both jobs."}],
  Q: [{kind: "type",prompt: "Define an investment bank. [2]",points: [{text: "Helps firms raise finance",ways: [[["rais*","issu*","sell*","help*","arrang*"],["financ*","share*","bond*","capital","funds","firm*"]]]},{text: "Advises on mergers and trades assets",ways: [[["advi*","merger*","takeover*","trad*","speculat*"]]]}],model: "A bank that helps firms raise finance, advises on mergers and trades in financial markets."}]
},
{
  id: "ec-word-central-bank",
  name: "Central bank",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "Name the UK one: the Bank of England.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The bank that carries out a country’s monetary policy, issues its currency and acts as banker to the banks and the government.",options: ["Central bank","Commercial bank","Investment bank","Treasury"],answer: 0,why: "Name the UK one: the Bank of England."}],
  Q: [{kind: "type",prompt: "Define a central bank, with two of its jobs. [2]",points: [{text: "Carries out monetary policy",ways: [[["monetary policy","bank rate","base rate","money supply","set* interest*","set* inflation","control* interest*","control* inflation","chang* interest*","chang* inflation","decid* interest*","decid* inflation"]]]},{text: "One other function",ways: [[["issu*","note*","currency","banker*","lender of last resort","last resort","government*","stability","regulat*"]]]}],model: "The bank that carries out a country’s monetary policy, issues its currency and acts as banker to the banks and the government."}]
},
{
  id: "ec-word-monetary-policy",
  name: "Monetary policy",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "Interest rates and money. Tax and spending are fiscal.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The use of interest rates, the money supply and the exchange rate to influence the economy.",options: ["Monetary policy","Fiscal policy","Supply-side policy","Trade policy"],answer: 0,why: "Interest rates and money. Tax and spending are fiscal."}],
  Q: [{kind: "type",prompt: "Define monetary policy. [2]",points: [{text: "Uses interest rates and the money supply",ways: [[["interest*","bank rate","money supply","quantitative easing","qe","exchange rate*"]]]},{text: "To influence the economy",ways: [[["influenc*","econom*","ad","aggregate demand","inflation","control*","achiev*","objective*","target*","manag*"]]]}],model: "The use of interest rates, the money supply and the exchange rate to influence the economy."}]
},
{
  id: "ec-word-bank-rate",
  name: "Bank Rate",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "Other interest rates usually follow it, but they do not have to.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The interest rate the Bank of England pays on the reserves commercial banks hold with it. It influences all other interest rates.",options: ["Bank Rate","Exchange rate","Bond yield","Inflation rate"],answer: 0,why: "Other interest rates usually follow it, but they do not have to."}],
  Q: [{kind: "type",prompt: "Define Bank Rate, and say what it affects. [2]",points: [{text: "An interest rate set by the Bank of England",ways: [[["interest*","base rate","rate set","rate at","rate that","rate paid","rate charged","rate banks","sets it"],["bank of england","mpc","central bank","monetary policy committee","boe"]]]},{text: "It influences other interest rates",ways: [[["other","commercial","reserve*","mortgage*","borrow*","lend*","loan*","saving*","spending"]]]}],model: "The interest rate the Bank of England pays on the reserves commercial banks hold with it. It influences all other interest rates."}]
},
{
  id: "ec-word-money-supply",
  name: "Money supply",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "Most of it is bank deposits, not notes and coins.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The total amount of money in an economy, including cash and bank deposits.",options: ["Money supply","Money market","National income","Government borrowing"],answer: 0,why: "Most of it is bank deposits, not notes and coins."}],
  Q: [{kind: "type",prompt: "Define the money supply, and say what it includes. [2]",points: [{text: "The total amount of money in an economy",ways: [[["total","amount","stock","quantity","all","how much"],["money","cash","note*","coin*"]]]},{text: "Cash and bank deposits",ways: [[["cash","note*","coin*"],["deposit*","bank account*","account*"]]]}],model: "The total amount of money in an economy, including cash and bank deposits."}]
},
{
  id: "ec-word-liquidity",
  name: "Liquidity",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "Cash is the most liquid asset. A house is not.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>How quickly an asset can be turned into cash without losing value.",options: ["Liquidity","Profitability","Solvency","Security"],answer: 0,why: "Cash is the most liquid asset. A house is not."}],
  Q: [{kind: "type",prompt: "Define liquidity. [2]",points: [{text: "How easily an asset turns into cash",ways: [[["turn*","convert*","chang*","sold","sell","into","exchang*","access*","become*","spent"],["cash","money"]]]},{text: "Quickly, without losing value",ways: [[["quick*","eas*","fast","speed","soon","without losing","without loss","without lowering","not lose","not losing","no loss"]]]}],model: "How quickly an asset can be turned into cash without losing value."}]
},
{
  id: "ec-word-capital-ratio",
  name: "Capital ratio",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "More capital means a bigger cushion when loans go bad.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A bank’s own capital as a percentage of its loans and other assets.",options: ["Capital ratio","Liquidity ratio","Bank Rate","Debt to GDP ratio"],answer: 0,why: "More capital means a bigger cushion when loans go bad."}],
  Q: [{kind: "type",prompt: "Define a bank’s capital ratio. [2]",points: [{text: "The bank’s capital",ways: [[["own*","shareholder*","equity","reserves","funds","retained","capital percent*","capital compared","capital divid*","capital relative","capital proportion","capital assets","capital loans","capital against"]]]},{text: "Compared with its loans and other assets",ways: [[["loan*","asset*","lend*","lent"]]]}],model: "A bank’s own capital as a percentage of its loans and other assets."}]
},
{
  id: "ec-word-liquidity-ratio",
  name: "Liquidity ratio",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "It protects against a run on the bank, not against bad loans.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A bank’s cash and other liquid assets compared with the money it may have to pay out.",options: ["Liquidity ratio","Capital ratio","Bond yield","Profit margin"],answer: 0,why: "It protects against a run on the bank, not against bad loans."}],
  Q: [{kind: "type",prompt: "Define a bank’s liquidity ratio. [2]",points: [{text: "Cash and liquid assets",ways: [[["cash","liquid assets","reserves","easily sold"]]]},{text: "Compared with what it may have to pay out",ways: [[["deposit*","pay*","withdraw*","liabilit*","outflow*","total assets"]]]}],model: "A bank’s cash and other liquid assets compared with the money it may have to pay out."}]
},
{
  id: "ec-word-last-resort",
  name: "Lender of last resort",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "It stops one bank’s cash problem becoming a crisis.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When the central bank lends to banks that are short of cash and cannot borrow from anyone else.",options: ["Lender of last resort","Forward guidance","Commercial lending","Capital market"],answer: 0,why: "It stops one bank’s cash problem becoming a crisis."}],
  Q: [{kind: "type",prompt: "Define a lender of last resort. [2]",points: [{text: "The central bank lends to banks",ways: [[["central bank","bank of england","boe"],["lend*","lent","loan*","giv*","provid*","fund*","help*","support*","bail*","borrow*"]]]},{text: "When they cannot borrow elsewhere",ways: [[["cannot","can't","cant","short*","no one","nobody","run out","emergenc*","crisis","unable","liquidity","else*","fail*"]]]}],model: "When the central bank lends to banks that are short of cash and cannot borrow from anyone else."}]
},
{
  id: "ec-word-transmission",
  name: "Transmission mechanism",
  subj: "econ",
  topic: "Financial markets and monetary policy",
  start: "Q",
  why: "It is the chain examiners want when Bank Rate changes.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The way a change in Bank Rate works through the economy to affect aggregate demand and inflation.",options: ["Transmission mechanism","Price mechanism","Multiplier process","Circular flow"],answer: 0,why: "It is the chain examiners want when Bank Rate changes."}],
  Q: [{kind: "type",prompt: "Define the monetary policy transmission mechanism. [2]",points: [{text: "A change in Bank Rate",ways: [[["bank rate","interest rate*","base rate","rates"]]]},{text: "Affects aggregate demand and inflation",ways: [[["ad","aggregate demand","inflation","spend*","demand","consum*","invest*","econom*"]]]}],model: "The way a change in Bank Rate works through the economy to affect aggregate demand and inflation."}]
},
{
  id: "ec-word-progressive",
  name: "Progressive tax",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "Average rate, not amount. Richer people pay more under every type.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A tax where the average rate paid rises as income rises.",options: ["Progressive tax","Regressive tax","Proportional tax","Ad valorem tax"],answer: 0,why: "Average rate, not amount. Richer people pay more under every type."}],
  Q: [{kind: "type",prompt: "Define a progressive tax. [2]",points: [{text: "A rising share of income",ways: [[["rate","percent*","proportion*","share","pay* more","pay* higher","pay* larger","pay* bigger","tax* more","taxed higher","higher tax*","more tax*","larger tax*","bigger tax*","tax increas*","tax rise*"]]],not: ["falls","smaller","same","falls income","falls percent*","smaller income","smaller percent*","same income","same percent*","poor* higher","poor* larger","poor* bigger","poor* more","poor* greater","low* income* higher","low* income* larger","low* income* bigger","low* income* more","low* income* greater","low* earner* higher","low* earner* larger","low* earner* bigger","low* earner* more","low* earner* greater","higher for poor*","higher from poor*","larger for poor*","larger from poor*","bigger for poor*","bigger from poor*","more for poor*","more from poor*","greater for poor*","greater from poor*"]},{text: "As income rises",ways: [[["income*","earn*","richer"],["rise*","rising","increas*","higher","more","grow*","up","richer"]],[["rich*","wealthy","high* income*","high* earner*"]]]}],model: "A tax where the average rate paid rises as income rises."}]
},
{
  id: "ec-word-regressive",
  name: "Regressive tax",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "The rate on the good is the same for everyone. The share of income is not.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A tax where the average rate paid falls as income rises, so it takes a larger share of a poor person’s income.",options: ["Regressive tax","Progressive tax","Proportional tax","Direct tax"],answer: 0,why: "The rate on the good is the same for everyone. The share of income is not."}],
  Q: [{kind: "type",prompt: "Define a regressive tax. [2]",points: [{text: "A falling share of income as income rises",ways: [[["fall*","lower*","less","smaller","decreas*","declin*"],["income*","earn*","richer"]],[["larg*","bigger","more","higher","greater"],["poor*","low* income*"]]],not: ["poor* smaller","poor* less","poor* lower","low* income* smaller","low* income* less","low* income* lower","low* earner* smaller","low* earner* less","low* earner* lower","higher from rich*","higher for rich*","larger from rich*","larger for rich*","bigger from rich*","bigger for rich*","more from rich*","more for rich*","greater from rich*","greater for rich*","smaller from poor*","smaller for poor*","less from poor*","less for poor*","lower from poor*","lower for poor*"]},{text: "A share of income, not an amount",ways: [[["rate","percent*","proportion*","share"]]]}],model: "A tax where the average rate paid falls as income rises, so it takes a larger share of a poor person’s income."}]
},
{
  id: "ec-word-proportional",
  name: "Proportional tax",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "It is also called a flat tax.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A tax where the average rate paid stays the same at every level of income.",options: ["Proportional tax","Progressive tax","Regressive tax","Specific tax"],answer: 0,why: "It is also called a flat tax."}],
  Q: [{kind: "type",prompt: "Define a proportional tax. [2]",points: [{text: "The rate stays the same",ways: [[["same","constant","flat","fixed","equal","unchanged"],["percent*","proportion","rate","share","tax rate"]],[["flat"]]],not: ["same amount","fixed amount","set amount","same money"]},{text: "At every level of income",ways: [[["income*","earn*","everyone"]]]}],model: "A tax where the average rate paid stays the same at every level of income."}]
},
{
  id: "ec-word-direct-tax",
  name: "Direct tax",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "The person taxed cannot pass it on.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A tax on income or wealth, paid straight to the government, such as income tax.",options: ["Direct tax","Indirect tax","Regressive tax","Tariff"],answer: 0,why: "The person taxed cannot pass it on."}],
  Q: [{kind: "type",prompt: "Define a direct tax, with an example. [2]",points: [{text: "A tax on income or wealth",ways: [[["income","wealth","profit*","earn*","wage*"]]]},{text: "A correct example",ways: [[["income tax","corporation tax","national insurance","inheritance tax","capital gains","council tax"]]]}],model: "A tax on income or wealth, paid straight to the government, such as income tax."}]
},
{
  id: "ec-word-indirect-tax",
  name: "Indirect tax",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "The firm pays it but can pass some on in a higher price.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A tax on spending, collected from the seller, such as VAT.",options: ["Indirect tax","Direct tax","Progressive tax","Subsidy"],answer: 0,why: "The firm pays it but can pass some on in a higher price."}],
  Q: [{kind: "type",prompt: "Define an indirect tax, with an example. [2]",points: [{text: "A tax on spending",ways: [[["spend*","good*","service*","expenditure","consum*","sale*","product*"]]]},{text: "A correct example",ways: [[["vat","value added","duty","duties","excise","sugar","levy","tariff*"]]]}],model: "A tax on spending, collected from the seller, such as VAT."}]
},
{
  id: "ec-word-budget-deficit",
  name: "Budget deficit",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "It is for one year. The national debt is the running total.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When government spending is greater than tax revenue in a year.",options: ["Budget deficit","National debt","Budget surplus","Trade deficit"],answer: 0,why: "It is for one year. The national debt is the running total."}],
  Q: [{kind: "type",prompt: "Define a budget deficit. [1]",points: [{text: "Government spending is greater than tax revenue",ways: [[["spend* greater","spend* more","spend* exceed*","spend* higher","spend* above","spend* bigger","spend* larger","spend* over","spent greater","spent more","spent exceed*","spent higher","spent above","spent bigger","spent larger","spent over","expenditure greater","expenditure more","expenditure exceed*","expenditure higher","expenditure above","expenditure bigger","expenditure larger","expenditure over","outgoing* greater","outgoing* more","outgoing* exceed*","outgoing* higher","outgoing* above","outgoing* bigger","outgoing* larger","outgoing* over","tax* less","tax* lower","tax* below","tax* smaller","tax* under","revenue less","revenue lower","revenue below","revenue smaller","revenue under","income less","income lower","income below","income smaller","income under","receipts less","receipts lower","receipts below","receipts smaller","receipts under","more spend*","more spent"]],[["g greater t","g more t","g exceed* t","g higher t","g above t","g bigger t","g larger t","g over t","g > t","t less g","t lower g","t below g","t smaller g","t under g","t < g"]]],not: ["tax* greater","tax* more","tax* exceed*","tax* higher","tax* above","tax* bigger","tax* larger","tax* over","revenue greater","revenue more","revenue exceed*","revenue higher","revenue above","revenue bigger","revenue larger","revenue over","income greater","income more","income exceed*","income higher","income above","income bigger","income larger","income over","receipts greater","receipts more","receipts exceed*","receipts higher","receipts above","receipts bigger","receipts larger","receipts over","spend* less","spend* lower","spend* below","spend* smaller","spend* under","spent less","spent lower","spent below","spent smaller","spent under","expenditure less","expenditure lower","expenditure below","expenditure smaller","expenditure under","outgoing* less","outgoing* lower","outgoing* below","outgoing* smaller","outgoing* under"]}],model: "When government spending is greater than tax revenue in a year."}]
},
{
  id: "ec-word-budget-surplus",
  name: "Budget surplus",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "It cuts the national debt. It does not wipe it out.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When tax revenue is greater than government spending in a year.",options: ["Budget surplus","Budget deficit","Trade surplus","Consumer surplus"],answer: 0,why: "It cuts the national debt. It does not wipe it out."}],
  Q: [{kind: "type",prompt: "Define a budget surplus. [1]",points: [{text: "Tax revenue is greater than government spending",ways: [[["tax* greater","tax* more","tax* exceed*","tax* higher","tax* above","tax* bigger","tax* larger","tax* over","revenue greater","revenue more","revenue exceed*","revenue higher","revenue above","revenue bigger","revenue larger","revenue over","income greater","income more","income exceed*","income higher","income above","income bigger","income larger","income over","receipts greater","receipts more","receipts exceed*","receipts higher","receipts above","receipts bigger","receipts larger","receipts over","spend* less","spend* lower","spend* below","spend* smaller","spend* under","spent less","spent lower","spent below","spent smaller","spent under","expenditure less","expenditure lower","expenditure below","expenditure smaller","expenditure under","outgoing* less","outgoing* lower","outgoing* below","outgoing* smaller","outgoing* under","collect* more","receiv* more","earn* more","more tax*","more revenue"]],[["t greater g","t more g","t exceed* g","t higher g","t above g","t bigger g","t larger g","t over g","t > g","g less t","g lower t","g below t","g smaller t","g under t","g < t"]]],not: ["spend* greater","spend* more","spend* exceed*","spend* higher","spend* above","spend* bigger","spend* larger","spend* over","spent greater","spent more","spent exceed*","spent higher","spent above","spent bigger","spent larger","spent over","expenditure greater","expenditure more","expenditure exceed*","expenditure higher","expenditure above","expenditure bigger","expenditure larger","expenditure over","outgoing* greater","outgoing* more","outgoing* exceed*","outgoing* higher","outgoing* above","outgoing* bigger","outgoing* larger","outgoing* over","tax* less","tax* lower","tax* below","tax* smaller","tax* under","revenue less","revenue lower","revenue below","revenue smaller","revenue under","income less","income lower","income below","income smaller","income under","receipts less","receipts lower","receipts below","receipts smaller","receipts under"]}],model: "When tax revenue is greater than government spending in a year."}]
},
{
  id: "ec-word-national-debt",
  name: "National debt",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "A stock, not a flow. It can rise while the deficit is falling.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The total amount the government owes, built up from past borrowing.",options: ["National debt","Budget deficit","Current account deficit","Household debt"],answer: 0,why: "A stock, not a flow. It can rise while the deficit is falling."}],
  Q: [{kind: "type",prompt: "Define the national debt. [2]",points: [{text: "The total amount the government owes",ways: [[["total","all","stock","amount","sum","accumulat*","cumulat*"],["owe*","borrow*","deficit*","debts"]]],not: ["household*","one year","owed to government","people owe"]},{text: "Built up over time",ways: [[["past","time","years","accumulat*","built","build*","cumulat*","previous"]]]}],model: "The total amount the government owes, built up from past borrowing."}]
},
{
  id: "ec-word-current-spending",
  name: "Current government spending",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "It keeps services running today. It adds nothing to future capacity by itself.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Government spending on the day-to-day running of public services, such as nurses’ wages.",options: ["Current government spending","Capital government spending","Transfer payments","Private investment"],answer: 0,why: "It keeps services running today. It adds nothing to future capacity by itself."}],
  Q: [{kind: "type",prompt: "Define current government spending, with an example. [2]",points: [{text: "On day-to-day running of services",ways: [[["day*","daily","everyday","running","regular*","short*","recurring","ongoing"]]]},{text: "A correct example",ways: [[["wage*","salar*","pay","medicine*","drug*","nurse*","teacher*","electricity","supplies"]]]}],model: "Government spending on the day-to-day running of public services, such as nurses’ wages."}]
},
{
  id: "ec-word-capital-spending",
  name: "Capital government spending",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "This is the kind that can shift LRAS.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Government spending on long-lasting assets, such as roads and hospitals.",options: ["Capital government spending","Current government spending","Transfer payments","Interest payments"],answer: 0,why: "This is the kind that can shift LRAS."}],
  Q: [{kind: "type",prompt: "Define capital government spending, with an example. [2]",points: [{text: "On long-lasting assets",ways: [[["long*","asset*","infrastructure","invest*","future","last*","building*"]]],not: ["day*","daily","pay","wage*","salar*","running"]},{text: "A correct example",ways: [[["road*","hospital*","school*","rail*","hs2","bridge*","building*","infrastructure","equipment"]]]}],model: "Government spending on long-lasting assets, such as roads and hospitals."}]
},
{
  id: "ec-word-transfer",
  name: "Transfer payment",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "It is not counted in the G of AD, because nothing is produced in return.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Money the government gives to people with no good or service in return, such as the state pension.",options: ["Transfer payment","Subsidy","Current spending","Public sector wages"],answer: 0,why: "It is not counted in the G of AD, because nothing is produced in return."}],
  Q: [{kind: "type",prompt: "Define a transfer payment, with an example. [2]",points: [{text: "Paid with nothing in return",ways: [[["nothing*","no","without","not"],["return","exchange","produc*","work*","good*","service*"]]]},{text: "A correct example",ways: [[["pension*","benefit*","universal credit","welfare","jobseeker*","child"]]]}],model: "Money the government gives to people with no good or service in return, such as the state pension."}]
},
{
  id: "ec-word-expansionary",
  name: "Expansionary fiscal policy",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "Use it with spare capacity, or it mostly raises prices.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Raising government spending or cutting taxes to increase aggregate demand.",options: ["Expansionary fiscal policy","Contractionary fiscal policy","Quantitative easing","Supply-side policy"],answer: 0,why: "Use it with spare capacity, or it mostly raises prices."}],
  Q: [{kind: "type",prompt: "Define expansionary fiscal policy. [2]",points: [{text: "More spending or lower taxes",ways: [[["rais* spend*","rais* expenditure","increas* spend*","increas* expenditure","higher spend*","higher expenditure","more spend*","more expenditure","spend* more","spend* up","reduc* tax*","cut* tax*","lower* tax*","decreas* tax*","slow* tax*","less tax*","fall* tax*","spend* rise*","tax* fall*"]]]},{text: "To increase aggregate demand",ways: [[["increas* ad","increas* demand","increas* growth","increas* econom*","increas* output","increas* spending","rais* ad","rais* demand","rais* growth","rais* econom*","rais* output","rais* spending","boost* ad","boost* demand","boost* growth","boost* econom*","boost* output","boost* spending","stimulat* ad","stimulat* demand","stimulat* growth","stimulat* econom*","stimulat* output","stimulat* spending","higher ad","higher demand","higher growth","higher econom*","higher output","higher spending","grow* ad","grow* demand","grow* growth","grow* econom*","grow* output","grow* spending","more ad","more demand","more growth","more econom*","more output","more spending","ad ris*","ad increas*","ad up","ad right","demand ris*","demand increas*","demand up","demand right"]]]}],model: "Raising government spending or cutting taxes to increase aggregate demand."}]
},
{
  id: "ec-word-contractionary",
  name: "Contractionary fiscal policy",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "It is also called austerity when the aim is a smaller deficit.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Cutting government spending or raising taxes to reduce aggregate demand.",options: ["Contractionary fiscal policy","Expansionary fiscal policy","Forward guidance","Crowding out"],answer: 0,why: "It is also called austerity when the aim is a smaller deficit."}],
  Q: [{kind: "type",prompt: "Define contractionary fiscal policy. [2]",points: [{text: "Less spending or higher taxes",ways: [[["reduc* spend*","reduc* expenditure","cut* spend*","cut* expenditure","lower* spend*","lower* expenditure","decreas* spend*","decreas* expenditure","slow* spend*","slow* expenditure","less spend*","less expenditure","fall* spend*","fall* expenditure","spend* less","spend* down","increas* tax*","rais* tax*","higher tax*","more tax*","spend* cut*","tax* rise*","tax* increas*"]]]},{text: "To reduce aggregate demand",ways: [[["reduc* ad","reduc* demand","reduc* growth","reduc* econom*","reduc* inflation","reduc* deficit","reduc* borrow*","cut* ad","cut* demand","cut* growth","cut* econom*","cut* inflation","cut* deficit","cut* borrow*","lower* ad","lower* demand","lower* growth","lower* econom*","lower* inflation","lower* deficit","lower* borrow*","decreas* ad","decreas* demand","decreas* growth","decreas* econom*","decreas* inflation","decreas* deficit","decreas* borrow*","slow* ad","slow* demand","slow* growth","slow* econom*","slow* inflation","slow* deficit","slow* borrow*","less ad","less demand","less growth","less econom*","less inflation","less deficit","less borrow*","fall* ad","fall* demand","fall* growth","fall* econom*","fall* inflation","fall* deficit","fall* borrow*","ad fall*","ad decreas*","ad down","ad left","demand fall*","demand decreas*","demand down","demand left"]]]}],model: "Cutting government spending or raising taxes to reduce aggregate demand."}]
},
{
  id: "ec-word-discretionary",
  name: "Discretionary fiscal policy",
  subj: "econ",
  topic: "Fiscal policy",
  start: "Q",
  why: "Automatic stabilisers are the opposite: nobody has to decide anything.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Deliberate changes to government spending and taxation, rather than automatic ones.",options: ["Discretionary fiscal policy","Automatic stabilisers","Monetary policy","Balanced budget"],answer: 0,why: "Automatic stabilisers are the opposite: nobody has to decide anything."}],
  Q: [{kind: "type",prompt: "Define discretionary fiscal policy. [2]",points: [{text: "Deliberate changes",ways: [[["deliberate*","decid*","decision*","chosen","choos*","choice","purpose*","intention*","active*","not automatic","planned"]]],not: ["without decision*","no decision*"]},{text: "To government spending and taxation",ways: [[["spend*","tax*","expenditure"]]]}],model: "Deliberate changes to government spending and taxation, rather than automatic ones."}]
},
{
  id: "ec-word-supply-side-policy",
  name: "Supply-side policy",
  subj: "econ",
  topic: "Supply-side policies",
  start: "Q",
  why: "Say productive potential, then draw LRAS moving right.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Government action to raise the productive potential of the economy, shifting LRAS to the right.",options: ["Supply-side policy","Demand-side policy","Supply-side improvement","Expansionary fiscal policy"],answer: 0,why: "Say productive potential, then draw LRAS moving right."}],
  Q: [{kind: "type",prompt: "Define supply-side policy. [2]",points: [{text: "Action by the government",ways: [[["government*","state","measure*","polic* aim*","tax*","training","education"]]]},{text: "To raise productive potential",ways: [[["productiv*","potential","capacity","lras","aggregate supply","long run"],["ris*","rais*","increas*","right","improv*","boost*","higher","grow*"]]]}],model: "Government action to raise the productive potential of the economy, shifting LRAS to the right."}]
},
{
  id: "ec-word-free-market-ssp",
  name: "Free-market supply-side policy",
  subj: "econ",
  topic: "Supply-side policies",
  start: "Q",
  why: "Often faster and cheaper, but it can widen inequality.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A policy that raises productive potential by freeing up markets and improving incentives, such as tax cuts and deregulation.",options: ["Free-market supply-side policy","Interventionist supply-side policy","Expansionary monetary policy","Protectionist policy"],answer: 0,why: "Often faster and cheaper, but it can widen inequality."}],
  Q: [{kind: "type",prompt: "Define free-market supply-side policy, with an example. [2]",points: [{text: "Frees up markets and improves incentives",ways: [[["incentiv*","less government","competit*","reduc* government","private","remov*","free up","freeing","frees","less intervention","barrier*"]]],not: ["more government","government spend* more","spend* more"]},{text: "A correct example",ways: [[["tax*","deregulat*","privatis*","privatiz*","union*","benefit*","labour market reform*","trade barriers"]]]}],model: "A policy that raises productive potential by freeing up markets and improving incentives, such as tax cuts and deregulation."}]
},
{
  id: "ec-word-interventionist-ssp",
  name: "Interventionist supply-side policy",
  subj: "econ",
  topic: "Supply-side policies",
  start: "Q",
  why: "It tackles market failure, but it costs money and takes years.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A policy where the government spends or acts directly to raise productive potential, such as education and training.",options: ["Interventionist supply-side policy","Free-market supply-side policy","Contractionary fiscal policy","Deregulation"],answer: 0,why: "It tackles market failure, but it costs money and takes years."}],
  Q: [{kind: "type",prompt: "Define interventionist supply-side policy, with an example. [2]",points: [{text: "The government spends or acts directly",ways: [[["government*","state","spend*","spending","direct*","public"]]],not: ["deregulat*","privatis*","privatiz*","less government","cut* tax*"]},{text: "A correct example",ways: [[["education","training","infrastructure","research","r d","industrial","subsid*","school*","road*","health*"]]]}],model: "A policy where the government spends or acts directly to raise productive potential, such as education and training."}]
},
{
  id: "ec-word-human-capital",
  name: "Human capital",
  subj: "econ",
  topic: "Supply-side policies",
  start: "Q",
  why: "Education raises it, so it links straight to productivity and LRAS.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The skills, knowledge and experience of workers, which make them more productive.",options: ["Human capital","Physical capital","Financial capital","Labour supply"],answer: 0,why: "Education raises it, so it links straight to productivity and LRAS."}],
  Q: [{kind: "type",prompt: "Define human capital. [2]",points: [{text: "Skills, knowledge and experience",ways: [[["skill*","knowledge","education","experience","training","abilit*","qualification*","talent*"]]]},{text: "Of workers, making them productive",ways: [[["worker*","labour","productiv*","workforce","people","employee*","individual*"]]]}],model: "The skills, knowledge and experience of workers, which make them more productive."}]
},
{
  id: "ec-word-labour-flexibility",
  name: "Labour market flexibility",
  subj: "econ",
  topic: "Supply-side policies",
  start: "Q",
  why: "Good for firms and jobs. Less good for job security.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>How easily wages, hours and workers can adjust when market conditions change.",options: ["Labour market flexibility","Labour productivity","Collective bargaining","Occupational immobility"],answer: 0,why: "Good for firms and jobs. Less good for job security."}],
  Q: [{kind: "type",prompt: "Define labour market flexibility. [2]",points: [{text: "Wages, hours and workers can adjust",ways: [[["wage*","hour*","worker*","hire*","fire*","contract*","number*","skill*"]]]},{text: "When conditions change",ways: [[["chang*","adjust*","adapt*","respond*","respons*","eas*","quick*","move*"]]],not: ["cannot chang*","can't chang*","not chang*","not adjust*","cannot adjust*","hard","difficult*"]}],model: "How easily wages, hours and workers can adjust when market conditions change."}]
},
{
  id: "ec-word-infrastructure",
  name: "Infrastructure",
  subj: "econ",
  topic: "Supply-side policies",
  start: "Q",
  why: "Improving it cuts costs for every firm, so LRAS shifts right.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The basic systems an economy needs to work, such as roads, railways, power and broadband.",options: ["Infrastructure","Human capital","Working capital","Industry"],answer: 0,why: "Improving it cuts costs for every firm, so LRAS shifts right."}],
  Q: [{kind: "type",prompt: "Define infrastructure, with an example. [2]",points: [{text: "Basic systems an economy needs",ways: [[["basic","system*","facilit*","structure*","physical","network*","need*","support*","essential","underl*"]]]},{text: "A correct example",ways: [[["road*","rail*","power","electric*","broadband","internet","port*","airport*","water","transport","school*","hospital*","energy","bridge*"]]]}],model: "The basic systems an economy needs to work, such as roads, railways, power and broadband."}]
},
{
  id: "ec-word-industrial-policy",
  name: "Industrial policy",
  subj: "econ",
  topic: "Supply-side policies",
  start: "Q",
  why: "The evaluation is that governments can pick the wrong industries.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Government support for chosen industries, to help them grow and compete.",options: ["Industrial policy","Competition policy","Free trade policy","Monetary policy"],answer: 0,why: "The evaluation is that governments can pick the wrong industries."}],
  Q: [{kind: "type",prompt: "Define industrial policy. [2]",points: [{text: "Government support",ways: [[["support*","help*","subsid*","fund*","invest*","protect*","promot*","grant*"]]]},{text: "For chosen industries",ways: [[["chosen","certain","specific","particular","key","strategic","select*","some","new","important","sector*"],["industr*","sector*","firm*","business*","compan*"]]]}],model: "Government support for chosen industries, to help them grow and compete."}]
},
{
  id: "ec-word-trickle-down",
  name: "Trickle-down effect",
  subj: "econ",
  topic: "Supply-side policies",
  start: "Q",
  why: "Use it to argue for tax cuts, then question whether it happens.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The idea that tax cuts for the rich lead to more spending and investment, which creates jobs and income for everyone.",options: ["Trickle-down effect","Multiplier effect","Wealth effect","Crowding out"],answer: 0,why: "Use it to argue for tax cuts, then question whether it happens."}],
  Q: [{kind: "type",prompt: "Define the trickle-down effect. [2]",points: [{text: "The rich gain first",ways: [[["rich*","wealth*","high* earner*","high income*","top","firm*"]]],not: ["taken rich","taxing rich","take rich"]},{text: "Everyone then benefits",ways: [[["everyone","poor*","job*","all","low* income*","rest","society","others","employ*","workers"]]],not: ["poorer","given poor"]}],model: "The idea that tax cuts for the rich lead to more spending and investment, which creates jobs and income for everyone."}]
},
{
  id: "ec-word-exchange-rate",
  name: "Exchange rate",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "It is a price, so demand and supply set it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The price of one currency in terms of another.",options: ["Exchange rate","Interest rate","Terms of trade","Balance of trade"],answer: 0,why: "It is a price, so demand and supply set it."}],
  Q: [{kind: "type",prompt: "Define an exchange rate. [2]",points: [{text: "The price of a currency",ways: [[["price","value","worth","how much","cost","amount"]]]},{text: "In terms of another currency",ways: [[["another","other","against","terms","foreign","dollar*","euro*"],["currenc*","pound*","dollar*","euro*","yen"]]]}],model: "The price of one currency in terms of another."}]
},
{
  id: "ec-word-appreciation",
  name: "Appreciation",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "SPICED: strong pound, imports cheaper, exports dearer.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A rise in the value of a currency caused by market forces under a floating exchange rate.",options: ["Appreciation","Depreciation","Revaluation","Inflation"],answer: 0,why: "SPICED: strong pound, imports cheaper, exports dearer."}],
  Q: [{kind: "type",prompt: "Define an appreciation of a currency. [2]",points: [{text: "The currency rises in value",ways: [[["ris*","increas*","up","higher","strong*","grow*","gain*","more"]]],not: ["goes down","go down","weak*","value fall*","currency fall*","pound fall*","fall* value","decreas* value","value decreas*","lower value"]},{text: "Through market forces",ways: [[["market*","float*","demand","supply","against","another","other","relative","exchange rate"]]],not: ["government","fixed","deliberate*"]}],model: "A rise in the value of a currency caused by market forces under a floating exchange rate."}]
},
{
  id: "ec-word-depreciation",
  name: "Depreciation",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "WPIDEC: weak pound, imports dearer, exports cheaper.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A fall in the value of a currency caused by market forces under a floating exchange rate.",options: ["Depreciation","Appreciation","Devaluation","Deflation"],answer: 0,why: "WPIDEC: weak pound, imports dearer, exports cheaper."}],
  Q: [{kind: "type",prompt: "Define a depreciation of a currency. [2]",points: [{text: "The currency falls in value",ways: [[["fall*","decreas*","down","lower*","weak*","drop*","los*","less","declin*"]]],not: ["stronger","goes up","go up","value rise*","currency rise*","pound rise*","rise* value","increas* value","value increas*","higher value"]},{text: "Through market forces",ways: [[["market*","float*","demand","supply","against","another","other","relative","exchange rate"]]],not: ["government","fixed","deliberate*"]}],model: "A fall in the value of a currency caused by market forces under a floating exchange rate."}]
},
{
  id: "ec-word-devaluation",
  name: "Devaluation",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Only a fixed currency can be devalued. A floating one depreciates.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When a government or central bank deliberately lowers the value of a fixed exchange rate.",options: ["Devaluation","Depreciation","Revaluation","Deflation"],answer: 0,why: "Only a fixed currency can be devalued. A floating one depreciates."}],
  Q: [{kind: "type",prompt: "Define a devaluation of a currency. [2]",points: [{text: "The value is lowered",ways: [[["fall*","decreas*","down","lower*","weak*","drop*","reduc*","cut*"]]]},{text: "On purpose, under a fixed exchange rate",ways: [[["fixed","government*","central bank","deliberate*","official*","purpose","authorit*","peg*"]]]}],model: "When a government or central bank deliberately lowers the value of a fixed exchange rate."}]
},
{
  id: "ec-word-revaluation",
  name: "Revaluation",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "It is the fixed rate version of an appreciation.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When a government or central bank deliberately raises the value of a fixed exchange rate.",options: ["Revaluation","Appreciation","Devaluation","Speculation"],answer: 0,why: "It is the fixed rate version of an appreciation."}],
  Q: [{kind: "type",prompt: "Define a revaluation of a currency. [2]",points: [{text: "The value is raised",ways: [[["ris*","rais*","increas*","up","higher","strong*"]]]},{text: "On purpose, under a fixed exchange rate",ways: [[["fixed","government*","central bank","deliberate*","official*","purpose","authorit*","peg*"]]]}],model: "When a government or central bank deliberately raises the value of a fixed exchange rate."}]
},
{
  id: "ec-word-floating",
  name: "Floating exchange rate",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "It can correct a current account deficit by itself.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>An exchange rate set by demand for and supply of the currency, with no government target.",options: ["Floating exchange rate","Fixed exchange rate","Single currency","Managed trade"],answer: 0,why: "It can correct a current account deficit by itself."}],
  Q: [{kind: "type",prompt: "Define a floating exchange rate. [2]",points: [{text: "Set by demand and supply",ways: [[["demand","market forces","market"],["supply","market forces","forces","set*","determin*"]]],not: ["government sets","not matter"]},{text: "No government target",ways: [[["no","not","without","free*","market forces","isn't"],["government*","intervention","interfer*","target*","central bank","forces","floats","move"]]]}],model: "An exchange rate set by demand for and supply of the currency, with no government target."}]
},
{
  id: "ec-word-fixed",
  name: "Fixed exchange rate",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "The cost is that interest rates must defend it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>An exchange rate held at a set value by the government or central bank, which buys and sells the currency to keep it there.",options: ["Fixed exchange rate","Floating exchange rate","Common external tariff","Currency appreciation"],answer: 0,why: "The cost is that interest rates must defend it."}],
  Q: [{kind: "type",prompt: "Define a fixed exchange rate. [2]",points: [{text: "Held at a set value",ways: [[["held","peg*","kept","constant","same","specific","certain","tied","maintain*","not chang*","set value","set level","set at","set by government","set by central bank","set by authorit*","controlled by government","decided by government","one level","same level","keep*"]]],not: ["not intervene","not set","market forces"]},{text: "By the government or central bank",ways: [[["government*","central bank","authorit*","bank of","reserve*","buy*"]]]}],model: "An exchange rate held at a set value by the government or central bank, which buys and sells the currency to keep it there."}]
},
{
  id: "ec-word-tariff-def",
  name: "Tariff, defined",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Consumers pay more, home firms gain and the government gets revenue.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A tax on imports, which raises their price and protects domestic producers.",options: ["Tariff","Quota","Export subsidy","Embargo"],answer: 0,why: "Consumers pay more, home firms gain and the government gets revenue."}],
  Q: [{kind: "type",prompt: "Define a tariff. [2]",points: [{text: "A tax",ways: [[["tax*","duty","charge*","levy"]]]},{text: "On imports",ways: [[["import*","foreign goods","goods from abroad","goods coming","from other countries"]]]}],model: "A tax on imports, which raises their price and protects domestic producers."}]
},
{
  id: "ec-word-quota",
  name: "Quota",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Unlike a tariff, it earns the government nothing.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A limit on the quantity of a good that can be imported.",options: ["Quota","Tariff","Export subsidy","Trade bloc"],answer: 0,why: "Unlike a tariff, it earns the government nothing."}],
  Q: [{kind: "type",prompt: "Define a quota. [2]",points: [{text: "A limit on quantity",ways: [[["limit*","maximum","restrict*","cap*","quantity","amount","number"]]],not: ["tax*"]},{text: "On imports",ways: [[["import*","foreign","abroad","from other countries","enter*","coming in","come in"]]]}],model: "A limit on the quantity of a good that can be imported."}]
},
{
  id: "ec-word-export-subsidy",
  name: "Export subsidy",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "It helps exporters but the taxpayer pays for it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A government payment to domestic firms that sell abroad, so they can charge lower prices there.",options: ["Export subsidy","Import quota","Tariff","Income subsidy"],answer: 0,why: "It helps exporters but the taxpayer pays for it."}],
  Q: [{kind: "type",prompt: "Define an export subsidy. [2]",points: [{text: "A government payment to firms",ways: [[["payment*","paid","pays","pay","grant*","fund*","financial","money","gives","given"],["government*","state"]]],not: ["tax*","paid to government","firms to import","limit*"]},{text: "So they can sell abroad more cheaply",ways: [[["abroad","overseas","foreign","cheap*","lower","competit*","other countries","international*"]]]}],model: "A government payment to domestic firms that sell abroad, so they can charge lower prices there."}]
},
{
  id: "ec-word-protectionism",
  name: "Protectionism",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Follow it with the risk of retaliation.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Government policies that restrict imports to protect domestic industries from foreign competition.",options: ["Protectionism","Free trade","Globalisation","Privatisation"],answer: 0,why: "Follow it with the risk of retaliation."}],
  Q: [{kind: "type",prompt: "Define protectionism. [2]",points: [{text: "Restricts imports",ways: [[["restrict*","limit*","reduc*","tariff*","quota*","barrier*","block*","less","stop*"]]],not: ["remov*","without tariff*","reduc* tariff*","lower* tariff*","cut* tariff*","reduc* barrier*"]},{text: "To shield domestic industries from foreign competition",ways: [[["domestic","home","local","foreign compet*","own industr*","national","infant"]]]}],model: "Government policies that restrict imports to protect domestic industries from foreign competition."}]
},
{
  id: "ec-word-free-trade",
  name: "Free trade",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Comparative advantage is the case for it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>International trade without barriers.",options: ["Free trade","Protectionism","Fair competition","Foreign aid"],answer: 0,why: "Comparative advantage is the case for it."}],
  Q: [{kind: "type",prompt: "Define free trade. [2]",points: [{text: "Between countries",ways: [[["countr*","international*","import*","abroad","nation*","border*","global*"]]]},{text: "Without barriers",ways: [[["without","no","remov*","absen*","zero","lack"],["barrier*","tariff*","quota*","restrict*","protection*"]]]}],model: "International trade without barriers."}]
},
{
  id: "ec-word-free-trade-area",
  name: "Free trade area",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Each member still sets its own tariffs on everyone else.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A group of countries with no tariffs or quotas between them, where each sets its own tariffs on non-members.",options: ["Free trade area","Customs union","Single market","Currency union"],answer: 0,why: "Each member still sets its own tariffs on everyone else."}],
  Q: [{kind: "type",prompt: "Define a free trade area. [2]",points: [{text: "No tariffs between members",ways: [[["no","without","remov*","abolish*","zero","scrap*","eliminat*"],["tariff*","barrier*","quota*","restrict*"]]]},{text: "Each sets its own tariffs on non-members",ways: [[["own","nonmember*","outside*","individual*","different","different"],["tariff*","polic*","rate*","countr*"]]]}],model: "A group of countries with no tariffs or quotas between them, where each sets its own tariffs on non-members."}]
},
{
  id: "ec-word-customs-union",
  name: "Customs union",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "The common external tariff is what makes it different from a free trade area.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A group of countries with free trade between them and a common external tariff on imports from non-members.",options: ["Customs union","Free trade area","Currency union","World Trade Organization"],answer: 0,why: "The common external tariff is what makes it different from a free trade area."}],
  Q: [{kind: "type",prompt: "Define a customs union. [2]",points: [{text: "Free trade between members",ways: [[["free trade","no tariff*","without tariff*","no barrier*","no trade barrier*","remov*","tariff free"]]]},{text: "A common external tariff",ways: [[["common","same","shared","share","single","one"],["tariff*","external","barrier*","outside*","nonmember*"]]]}],model: "A group of countries with free trade between them and a common external tariff on imports from non-members."}]
},
{
  id: "ec-word-single-market",
  name: "Single market",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Four freedoms: goods, services, capital and people.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A group of countries with free movement of goods, services, capital and labour between them.",options: ["Single market","Free trade area","Customs union","Oligopoly"],answer: 0,why: "Four freedoms: goods, services, capital and people."}],
  Q: [{kind: "type",prompt: "Define a single market. [2]",points: [{text: "Free movement between members",ways: [[["free*","move*","barrier*"]]]},{text: "Of goods, services, capital and labour",ways: [[["labour","people","workers","capital","services"]]]}],model: "A group of countries with free movement of goods, services, capital and labour between them."}]
},
{
  id: "ec-word-currency-union-def",
  name: "Currency union",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Members lose control of their own interest rates.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A group of countries that share one currency and one monetary policy.",options: ["Currency union","Customs union","Free trade area","Fixed exchange rate"],answer: 0,why: "Members lose control of their own interest rates."}],
  Q: [{kind: "type",prompt: "Define a currency union. [2]",points: [{text: "Countries share one currency",ways: [[["share*","same","one","single","common","euro*"],["currency","euro*"]]]},{text: "And one monetary policy",ways: [[["monetary policy","interest rate*","central bank","ecb","eurozone","euro"]]]}],model: "A group of countries that share one currency and one monetary policy."}]
},
{
  id: "ec-word-balance-of-payments",
  name: "Balance of payments",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "The current account is only one part of it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A record of all the money flowing between one country and the rest of the world over a period of time.",options: ["Balance of payments","Government budget","National debt","Terms of trade"],answer: 0,why: "The current account is only one part of it."}],
  Q: [{kind: "type",prompt: "Define the balance of payments. [2]",points: [{text: "A record of money flows",ways: [[["record*","all","statement","summary","every","total"]]]},{text: "Between one country and the rest of the world",ways: [[["world","countr*","other","abroad","international","foreign"]]],not: ["government spending","government's spending"]}],model: "A record of all the money flowing between one country and the rest of the world over a period of time."}]
},
{
  id: "ec-word-current-account",
  name: "Current account",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Four parts: goods, services, primary income and secondary income.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The part of the balance of payments that records trade in goods and services, primary income and secondary income.",options: ["Current account","Financial account","Capital account","Government budget"],answer: 0,why: "Four parts: goods, services, primary income and secondary income."}],
  Q: [{kind: "type",prompt: "Define the current account. [2]",points: [{text: "Trade in goods and services",ways: [[["trade","export*","import*"]]]},{text: "Primary and secondary income",ways: [[["primary","secondary","transfer*","investment income","income flow*","net income","and income","plus income","services income"]]]}],model: "The part of the balance of payments that records trade in goods and services, primary income and secondary income."}]
},
{
  id: "ec-word-ca-deficit",
  name: "Current account deficit",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "It has nothing to do with the government’s budget.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>When more money flows out of a country than flows in from trade in goods and services, primary income and secondary income.",options: ["Current account deficit","Budget deficit","Current account surplus","National debt"],answer: 0,why: "It has nothing to do with the government’s budget."}],
  Q: [{kind: "type",prompt: "Define a current account deficit. [2]",points: [{text: "More flows out than flows in",ways: [[["more","greater","exceed*","higher","bigger","larger"],["out","import*","leav*"]]],not: ["more export*","export* greater","export* more","export* exceed*","more in than","more coming in","more money in"]},{text: "From trade and income",ways: [[["trade","import*","export*","good*","income*","services"]]]}],model: "When more money flows out of a country than flows in from trade in goods and services, primary income and secondary income."}]
},
{
  id: "ec-word-primary-income",
  name: "Primary income",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "It is earned. Secondary income is given.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Income that flows between countries from work and investments, such as profit, interest and dividends.",options: ["Primary income","Secondary income","Trade in services","Portfolio investment"],answer: 0,why: "It is earned. Secondary income is given."}],
  Q: [{kind: "type",prompt: "Define primary income in the current account, with an example. [2]",points: [{text: "Income from work and investments abroad",ways: [[["invest*","wage*","earn*","asset*","work*"],["abroad","overseas","foreign*","countr*","international*"]]]},{text: "A correct example",ways: [[["profit*","interest","dividend*","wage*"]]]}],model: "Income that flows between countries from work and investments, such as profit, interest and dividends."}]
},
{
  id: "ec-word-secondary-income",
  name: "Secondary income",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Nothing is received in return. That is the test.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Transfers of money between countries with nothing received in return, such as foreign aid.",options: ["Secondary income","Primary income","Trade in goods","Foreign direct investment"],answer: 0,why: "Nothing is received in return. That is the test."}],
  Q: [{kind: "type",prompt: "Define secondary income in the current account, with an example. [2]",points: [{text: "Transfers with nothing in return",ways: [[["transfer*","nothing*","gift*","sent","send*","in return"]]],not: ["profit*","dividend*","invest*"]},{text: "A correct example",ways: [[["aid","remittance*","sent home","sending money","send money","gift*","charit*","family","eu"]]]}],model: "Transfers of money between countries with nothing received in return, such as foreign aid."}]
},
{
  id: "ec-word-switching",
  name: "Expenditure-switching policy",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Tariffs and a weaker currency both do it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A policy that makes consumers buy domestic goods instead of imports, such as a tariff.",options: ["Expenditure-switching policy","Expenditure-reducing policy","Expansionary fiscal policy","Free trade policy"],answer: 0,why: "Tariffs and a weaker currency both do it."}],
  Q: [{kind: "type",prompt: "Define an expenditure-switching policy, with an example. [2]",points: [{text: "Moves buyers from imports to domestic goods",ways: [[["import*","foreign"],["domestic","home*","exports","local","own","british","uk"]]],not: ["instead domestic","rather domestic","instead home","rather home","than domestic","than home"]},{text: "A correct example",ways: [[["tariff*","quota*","depreciat*","devalu*","protection*","exchange rate","currency","supply side"]]]}],model: "A policy that makes consumers buy domestic goods instead of imports, such as a tariff."}]
},
{
  id: "ec-word-reducing",
  name: "Expenditure-reducing policy",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "It fixes the deficit but costs jobs and growth.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A policy that cuts total spending in the economy, and so spending on imports, such as higher income tax.",options: ["Expenditure-reducing policy","Expenditure-switching policy","Quantitative easing","Import quota"],answer: 0,why: "It fixes the deficit but costs jobs and growth."}],
  Q: [{kind: "type",prompt: "Define an expenditure-reducing policy, with an example. [2]",points: [{text: "Cuts total spending, including on imports",ways: [[["spend*","demand","ad","import*","consum*"],["cut*","reduc*","lower*","less","fall*","decreas*"]]],not: ["increas* demand","increas* spending","increas* ad","boost* demand","boost* spending","boost* ad","higher demand","higher spending","higher ad"]},{text: "A correct example",ways: [[["tax*","interest rate*","bank rate","government spending","contractionary","deflationary","austerity","fiscal","monetary"]]]}],model: "A policy that cuts total spending in the economy, and so spending on imports, such as higher income tax."}]
},
{
  id: "ec-word-infant-industry",
  name: "Infant industry",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "It is the best argument for a tariff, as long as the tariff ends.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>A new industry that is too small to compete with established foreign firms because it has not yet gained economies of scale.",options: ["Infant industry","Declining industry","Natural monopoly","Multinational company"],answer: 0,why: "It is the best argument for a tariff, as long as the tariff ends."}],
  Q: [{kind: "type",prompt: "Define an infant industry. [2]",points: [{text: "A new industry",ways: [[["new*","young","start*","developing","emerging","early","recent*","just"]]]},{text: "Too small to compete with foreign firms",ways: [[["compet*","economies of scale","foreign","protect*","established"]]]}],model: "A new industry that is too small to compete with established foreign firms because it has not yet gained economies of scale."}]
},
{
  id: "ec-word-dumping",
  name: "Dumping",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Countries are allowed to put a tariff on goods sold this way.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Selling goods abroad at a price below their cost of production.",options: ["Dumping","Comparative advantage","Import substitution","Price leadership"],answer: 0,why: "Countries are allowed to put a tariff on goods sold this way."}],
  Q: [{kind: "type",prompt: "Define dumping. [2]",points: [{text: "Selling goods abroad",ways: [[["abroad","foreign","overseas","export*","another country","other countr*","other market*","international*"]]],not: ["buy*","import*"]},{text: "Below the cost of production",ways: [[["below","less","under","lower","cheap*"],["cost*","domestic","home"]]]}],model: "Selling goods abroad at a price below their cost of production."}]
},
{
  id: "ec-word-hot-money",
  name: "Hot money",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "It is the link from Bank Rate to the exchange rate.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>Money that moves quickly between countries in search of the highest short-term return.",options: ["Hot money","Foreign direct investment","Foreign aid","Broad money"],answer: 0,why: "It is the link from Bank Rate to the exchange rate."}],
  Q: [{kind: "type",prompt: "Define hot money. [2]",points: [{text: "Moves between countries",ways: [[["mov*","flow*","invest*","shift*","transfer*"],["countr*","abroad","border*","international*","world","currenc*","around","quick*"]]],not: ["long term","long run","factories"]},{text: "In search of the highest return",ways: [[["interest*","return*","profit*","yield*"]]]}],model: "Money that moves quickly between countries in search of the highest short-term return."}]
},
{
  id: "ec-word-competitiveness",
  name: "International competitiveness",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Price is only half of it. Quality sells exports too.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>How well a country’s firms can sell their goods in world markets, on price and on quality.",options: ["International competitiveness","Comparative advantage","Economic integration","Trade creation"],answer: 0,why: "Price is only half of it. Quality sells exports too."}],
  Q: [{kind: "type",prompt: "Define international competitiveness, and say what it depends on. [2]",points: [{text: "How well firms sell in world markets",ways: [[["sell","sold","sales","export*","compete","competing","attract*"],["world","abroad","foreign","other countr*","global*","overseas","exports"]]]},{text: "On price and quality",ways: [[["price*","quality","cost*","cheap*","productiv*"]]]}],model: "How well a country’s firms can sell their goods in world markets, on price and on quality."}]
},
{
  id: "ec-word-development",
  name: "Economic development",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "Growth can happen without it.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>An improvement in people’s living standards and welfare, including income, health and education.",options: ["Economic development","Economic growth","Globalisation","Productivity growth"],answer: 0,why: "Growth can happen without it."}],
  Q: [{kind: "type",prompt: "Define economic development, and name one thing it includes. [2]",points: [{text: "Living standards improve",ways: [[["living standard*","standard* of living","welfare","quality of life","wellbeing","life","lives"]]],not: ["fall*","decreas*","worse*","declin*"]},{text: "Includes health and education",ways: [[["health*","education","freedom","life expectancy","literacy","poverty","income*"]]]}],model: "An improvement in people’s living standards and welfare, including income, health and education."}]
},
{
  id: "ec-word-aid",
  name: "Foreign aid",
  subj: "econ",
  topic: "The international economy",
  start: "Q",
  why: "It counts as secondary income in the current account.",
  J: [{kind: "pick",prompt: "Which term does this define?<br>The transfer of money, goods or services to a poorer country, as a gift or a cheap loan.",options: ["Foreign aid","Foreign direct investment","Hot money","Primary income"],answer: 0,why: "It counts as secondary income in the current account."}],
  Q: [{kind: "type",prompt: "Define foreign aid. [2]",points: [{text: "Help given to another country",ways: [[["transfer*","help*","giv*","assist*","support*","gift*","loan*","grant*","donat*"]]]},{text: "To a poorer country",ways: [[["poor*","developing","less developed","need*","low income*"],["countr*","nation*","econom*","world","abroad"]],[["ldc*"]]]}],model: "The transfer of money, goods or services to a poorer country, as a gift or a cheap loan."}]
}
);
