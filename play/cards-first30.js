// Ten Computer Science cards. The format is described in card-format.md.
CARDS.push(
{
  id: 'cs-sql-sub', replaces: ["select dogname from walk where walkerid = {{c1::(select walkerid from walker where surname = 'shah')}};"], name: 'SQL sub query', subj: 'cs', topic: 'Databases and SQL', start: 'Q',
  why: 'Asked on Component 2 most years: output fields from one table, chosen by something in the other. A join gets full marks too.',
  Q: {cases: 'sub', parts: [
    {kind: 'sql', db: '{ctx}', prompt: '{ask}', model: '{model}', points: [{text: '{p1}', re: '{r1}'}, {text: '{p2}', re: '{r2}'}]}]},
  K: {cases: [
      {"p0":{"kind":"sql","db":"music","prompt":"Write an SQL command to output the LessonDate and Fee of all lessons taken by piano pupils of grade 3 or above. [3]","model":"SELECT LessonDate, Fee FROM LESSON\nWHERE PupilID IN\n  (SELECT PupilID FROM PUPIL\n   WHERE Instrument = 'Piano' AND Grade >= 3)","points":[{"text":"SELECT LessonDate, Fee FROM LESSON","re":"select\\s+((\\w+\\.)?LessonDate\\s*,\\s*(\\w+\\.)?Fee|(\\w+\\.)?Fee\\s*,\\s*(\\w+\\.)?LessonDate)\\s+from\\s+LESSON\\b"},{"text":"WHERE PupilID IN (SELECT PupilID FROM PUPIL","re":"(where|and|or|not)\\s+(\\w+\\.)?PupilID\\s+IN\\s*\\(\\s*select\\s+(\\w+\\.)?PupilID\\s+from\\s+PUPIL\\b|(\\w+\\.)?PupilID\\s*=\\s*(\\w+\\.)?PupilID\\b"},{"text":"WHERE Instrument = 'Piano' AND Grade >= 3","re":"(where|and)\\s+\\(?\\s*((\\w+\\.)?Instrument\\s*=\\s*['\"]Piano['\"]\\s+and\\s+(\\w+\\.)?Grade\\s*>=\\s*3(\\.0+)?(?![\\d.])|(\\w+\\.)?Grade\\s*>=\\s*3(\\.0+)?(?![\\d.])\\s+and\\s+(\\w+\\.)?Instrument\\s*=\\s*['\"]Piano['\"])"}]}},
      {"p0":{"kind":"sql","db":"vets","prompt":"Write an SQL command to output the ApptDate and Charge of all appointments for dogs born before 2020. [3]","model":"SELECT ApptDate, Charge FROM APPOINTMENT\nWHERE AnimalID IN\n  (SELECT AnimalID FROM ANIMAL\n   WHERE Species = 'Dog' AND YearOfBirth < 2020)","points":[{"text":"SELECT ApptDate, Charge FROM APPOINTMENT","re":"select\\s+((\\w+\\.)?ApptDate\\s*,\\s*(\\w+\\.)?Charge|(\\w+\\.)?Charge\\s*,\\s*(\\w+\\.)?ApptDate)\\s+from\\s+APPOINTMENT\\b"},{"text":"WHERE AnimalID IN (SELECT AnimalID FROM ANIMAL","re":"(where|and|or|not)\\s+(\\w+\\.)?AnimalID\\s+IN\\s*\\(\\s*select\\s+(\\w+\\.)?AnimalID\\s+from\\s+ANIMAL\\b|(\\w+\\.)?AnimalID\\s*=\\s*(\\w+\\.)?AnimalID\\b"},{"text":"WHERE Species = 'Dog' AND YearOfBirth < 2020","re":"(where|and)\\s+\\(?\\s*((\\w+\\.)?Species\\s*=\\s*['\"]Dog['\"]\\s+and\\s+(\\w+\\.)?YearOfBirth\\s*<\\s*2020(\\.0+)?(?![\\d.])|(\\w+\\.)?YearOfBirth\\s*<\\s*2020(\\.0+)?(?![\\d.])\\s+and\\s+(\\w+\\.)?Species\\s*=\\s*['\"]Dog['\"])"}]}},
      {"p0":{"kind":"sql","db":"bikes","prompt":"Write an SQL command to output the StartDate and Days of all hires of electric bikes with a frame size above 17. [3]","model":"SELECT StartDate, Days FROM HIRE\nWHERE BikeID IN\n  (SELECT BikeID FROM BIKE\n   WHERE BikeType = 'Electric' AND FrameSize > 17)","points":[{"text":"SELECT StartDate, Days FROM HIRE","re":"select\\s+((\\w+\\.)?StartDate\\s*,\\s*(\\w+\\.)?Days|(\\w+\\.)?Days\\s*,\\s*(\\w+\\.)?StartDate)\\s+from\\s+HIRE\\b"},{"text":"WHERE BikeID IN (SELECT BikeID FROM BIKE","re":"(where|and|or|not)\\s+(\\w+\\.)?BikeID\\s+IN\\s*\\(\\s*select\\s+(\\w+\\.)?BikeID\\s+from\\s+BIKE\\b|(\\w+\\.)?BikeID\\s*=\\s*(\\w+\\.)?BikeID\\b"},{"text":"WHERE BikeType = 'Electric' AND FrameSize > 17","re":"(where|and)\\s+\\(?\\s*((\\w+\\.)?BikeType\\s*=\\s*['\"]Electric['\"]\\s+and\\s+(\\w+\\.)?FrameSize\\s*>\\s*17(\\.0+)?(?![\\d.])|(\\w+\\.)?FrameSize\\s*>\\s*17(\\.0+)?(?![\\d.])\\s+and\\s+(\\w+\\.)?BikeType\\s*=\\s*['\"]Electric['\"])"}]}},
      {"p0":{"kind":"sql","db":"cinema","prompt":"Write an SQL command to output the ScreenDate and TicketPrice of all screenings of English language films that last no more than 104 minutes. [3]","model":"SELECT ScreenDate, TicketPrice FROM SCREENING\nWHERE FilmID IN\n  (SELECT FilmID FROM FILM\n   WHERE Language = 'English' AND RunningTime <= 104)","points":[{"text":"SELECT ScreenDate, TicketPrice FROM SCREENING","re":"select\\s+((\\w+\\.)?ScreenDate\\s*,\\s*(\\w+\\.)?TicketPrice|(\\w+\\.)?TicketPrice\\s*,\\s*(\\w+\\.)?ScreenDate)\\s+from\\s+SCREENING\\b"},{"text":"WHERE FilmID IN (SELECT FilmID FROM FILM","re":"(where|and|or|not)\\s+(\\w+\\.)?FilmID\\s+IN\\s*\\(\\s*select\\s+(\\w+\\.)?FilmID\\s+from\\s+FILM\\b|(\\w+\\.)?FilmID\\s*=\\s*(\\w+\\.)?FilmID\\b"},{"text":"WHERE Language = 'English' AND RunningTime <= 104","re":"(where|and)\\s+\\(?\\s*((\\w+\\.)?Language\\s*=\\s*['\"]English['\"]\\s+and\\s+(\\w+\\.)?RunningTime\\s*<=\\s*104(\\.0+)?(?![\\d.])|(\\w+\\.)?RunningTime\\s*<=\\s*104(\\.0+)?(?![\\d.])\\s+and\\s+(\\w+\\.)?Language\\s*=\\s*['\"]English['\"])"}]}},
      {"p0":{"kind":"sql","db":"venue","prompt":"Write an SQL command to output the GigDate and TicketsSold of all gigs by headliners whose fee is less than £4000. [3]","model":"SELECT GigDate, TicketsSold FROM GIG\nWHERE ActID IN\n  (SELECT ActID FROM ACT\n   WHERE Headliner = TRUE AND Fee < 4000)","points":[{"text":"SELECT GigDate, TicketsSold FROM GIG","re":"select\\s+((\\w+\\.)?GigDate\\s*,\\s*(\\w+\\.)?TicketsSold|(\\w+\\.)?TicketsSold\\s*,\\s*(\\w+\\.)?GigDate)\\s+from\\s+GIG\\b"},{"text":"WHERE ActID IN (SELECT ActID FROM ACT","re":"(where|and|or|not)\\s+(\\w+\\.)?ActID\\s+IN\\s*\\(\\s*select\\s+(\\w+\\.)?ActID\\s+from\\s+ACT\\b|(\\w+\\.)?ActID\\s*=\\s*(\\w+\\.)?ActID\\b"},{"text":"WHERE Headliner = TRUE AND Fee < 4000","re":"(where|and)\\s+\\(?\\s*((\\w+\\.)?Headliner\\s*=\\s*TRUE\\s+and\\s+(\\w+\\.)?Fee\\s*<\\s*4000(\\.0+)?(?![\\d.])|(\\w+\\.)?Fee\\s*<\\s*4000(\\.0+)?(?![\\d.])\\s+and\\s+(\\w+\\.)?Headliner\\s*=\\s*TRUE)"}]}},
      {"p0":{"kind":"sql","db":"studio","prompt":"Write an SQL command to output the SessionDate and Hours of all sessions by bands with 4 or more members, leaving out rock bands. [3]","model":"SELECT SessionDate, Hours FROM RECSESSION\nWHERE BandID IN\n  (SELECT BandID FROM BAND\n   WHERE Members >= 4 AND Genre <> 'Rock')","points":[{"text":"SELECT SessionDate, Hours FROM RECSESSION","re":"select\\s+((\\w+\\.)?SessionDate\\s*,\\s*(\\w+\\.)?Hours|(\\w+\\.)?Hours\\s*,\\s*(\\w+\\.)?SessionDate)\\s+from\\s+RECSESSION\\b"},{"text":"WHERE BandID IN (SELECT BandID FROM BAND","re":"(where|and|or|not)\\s+(\\w+\\.)?BandID\\s+IN\\s*\\(\\s*select\\s+(\\w+\\.)?BandID\\s+from\\s+BAND\\b|(\\w+\\.)?BandID\\s*=\\s*(\\w+\\.)?BandID\\b"},{"text":"WHERE Members >= 4 AND Genre <> 'Rock'","re":"(where|and)\\s+\\(?\\s*((\\w+\\.)?Members\\s*>=\\s*4(\\.0+)?(?![\\d.])\\s+and\\s+(\\w+\\.)?Genre\\s*(<>|!=)\\s*['\"]Rock['\"]|(\\w+\\.)?Genre\\s*(<>|!=)\\s*['\"]Rock['\"]\\s+and\\s+(\\w+\\.)?Members\\s*>=\\s*4(\\.0+)?(?![\\d.]))"}]}}],
    parts: ['{p0}']}
},
{
  id: 'cs-sql-create', replaces: ["create table walk (walkno int {{c1::not null primary key}}, walkdate {{c2::date}}, fee {{c3::numeric(5,2)}}, walkerid {{c4::char(2)}});"], name: 'SQL CREATE TABLE', subj: 'cs', topic: 'Databases and SQL', start: 'Q',
  why: 'A 3 or 4 mark part on most Component 2 papers. The marks go to the structure, the primary key, NOT NULL and sensible types.',
  J: [{kind: 'sort', prompt: 'Choose the data type for each field.', show: 6, bins: ['VARCHAR', 'INTEGER', 'NUMERIC(6,2)', 'DATE', 'BOOLEAN'],
    items: [
      {text: 'PhoneNumber, 07700900123', bin: 0, why: 'You never calculate with it, and a number would lose the leading 0.'},
      {text: 'Postcode, SA1 4PE', bin: 0}, {text: 'Surname, Pritchard', bin: 0},
      {text: 'HourlyRate, 36.50', bin: 2, why: 'Money needs two decimal places.'}, {text: 'TicketPrice, 8.75', bin: 2, why: 'Money needs two decimal places.'},
      {text: 'SeatCount, 240', bin: 1}, {text: 'YearGroup, 12', bin: 1},
      {text: 'DateOfBirth, 14/03/2009', bin: 3}, {text: 'HireDate, 02/11/2026', bin: 3},
      {text: 'DBSChecked, TRUE', bin: 4}, {text: 'Paid, FALSE', bin: 4}]}],
  Q: {cases: 'create', parts: [
    {kind: 'sql', prompt: '{intro} {ask}', model: '{model}',
      points: [{text: '{p1}', chk: 'fields', re: '{r1}'}, {text: '{p2}', chk: 'pk', re: '{r2}'}, {text: '{p3}', chk: '{c3}', re: '{r3}'}, {text: '{p4}', chk: '{c4}', re: '{r4}'}]}]},
  K: {cases: [
      {"p0":{"kind":"sql","prompt":"A music school runs concerts and wants a table called PERFORMANCE to store which pupil plays in which concert. A pupil plays only once in a concert, but can be in many concerts. An example record is:<br><small>ConcertID: C12<br>PupilID: 1043<br>PieceTitle: The Swan<br>TicketMoney: 48.50</small>Write an SQL command that will create the table using appropriate data types and sizes. [4]","model":"CREATE TABLE PERFORMANCE (\n  ConcertID CHAR(3) NOT NULL,\n  PupilID INT NOT NULL,\n  PieceTitle VARCHAR(40),\n  TicketMoney NUMERIC(6,2),\n  PRIMARY KEY (ConcertID, PupilID)\n)","points":[{"text":"CREATE TABLE PERFORMANCE with every field and a suitable data type","chk":"fields","re":"create\\s+table\\s+PERFORMANCE\\s*\\("},{"text":"PRIMARY KEY (ConcertID, PupilID)","chk":"pk","re":"primary\\s+key\\s*\\(\\s*(ConcertID\\s*,\\s*PupilID|PupilID\\s*,\\s*ConcertID)\\s*\\)"},{"text":"ConcertID and PupilID are NOT NULL","chk":"notnull:ConcertID+PupilID","re":"(?=[\\s\\S]*\\bConcertID\\s+\\w+\\s*(\\([^)]*\\))?[^,]*not\\s+null)(?=[\\s\\S]*\\bPupilID\\s+\\w+\\s*(\\([^)]*\\))?[^,]*not\\s+null)[\\s\\S]"},{"text":"TicketMoney is NUMERIC with 2 decimal places","chk":"money:TicketMoney:2","re":"TicketMoney\\s+(numeric|decimal)\\s*\\(\\s*\\d+\\s*,\\s*2\\s*\\)"}]}},
      {"p0":{"kind":"sql","prompt":"A cinema wants a table called SHIFT to store when its ushers work. An usher works no more than one shift on any date. An example record is:<br><small>UsherID: 14<br>ShiftDate: 02/10/2027<br>Hours: 6<br>Pay: 68.64</small>Write an SQL command that will create the table using appropriate data types and sizes. [4]","model":"CREATE TABLE SHIFT (\n  UsherID INT NOT NULL,\n  ShiftDate DATE NOT NULL,\n  Hours INT,\n  Pay NUMERIC(6,2),\n  PRIMARY KEY (UsherID, ShiftDate)\n)","points":[{"text":"CREATE TABLE SHIFT with every field and a suitable data type","chk":"fields","re":"create\\s+table\\s+SHIFT\\s*\\("},{"text":"PRIMARY KEY (UsherID, ShiftDate)","chk":"pk","re":"primary\\s+key\\s*\\(\\s*(UsherID\\s*,\\s*ShiftDate|ShiftDate\\s*,\\s*UsherID)\\s*\\)"},{"text":"UsherID and ShiftDate are NOT NULL","chk":"notnull:UsherID+ShiftDate","re":"(?=[\\s\\S]*\\bUsherID\\s+\\w+\\s*(\\([^)]*\\))?[^,]*not\\s+null)(?=[\\s\\S]*\\bShiftDate\\s+\\w+\\s*(\\([^)]*\\))?[^,]*not\\s+null)[\\s\\S]"},{"text":"Pay is NUMERIC with 2 decimal places","chk":"money:Pay:2","re":"Pay\\s+(numeric|decimal)\\s*\\(\\s*\\d+\\s*,\\s*2\\s*\\)"}]}},
      {"p0":{"kind":"sql","prompt":"A garden centre wants a table called ORDERLINE because one order can now contain several different plants. Each plant is listed once in an order. An example record is:<br><small>OrderNo: 22106<br>PlantCode: P0311<br>Quantity: 10<br>LinePrice: 45.00</small>Write an SQL command that will create the table using appropriate data types and sizes. [4]","model":"CREATE TABLE ORDERLINE (\n  OrderNo INT NOT NULL,\n  PlantCode CHAR(5) NOT NULL,\n  Quantity INT,\n  LinePrice NUMERIC(6,2),\n  PRIMARY KEY (OrderNo, PlantCode)\n)","points":[{"text":"CREATE TABLE ORDERLINE with every field and a suitable data type","chk":"fields","re":"create\\s+table\\s+ORDERLINE\\s*\\("},{"text":"PRIMARY KEY (OrderNo, PlantCode)","chk":"pk","re":"primary\\s+key\\s*\\(\\s*(OrderNo\\s*,\\s*PlantCode|PlantCode\\s*,\\s*OrderNo)\\s*\\)"},{"text":"OrderNo and PlantCode are NOT NULL","chk":"notnull:OrderNo+PlantCode","re":"(?=[\\s\\S]*\\bOrderNo\\s+\\w+\\s*(\\([^)]*\\))?[^,]*not\\s+null)(?=[\\s\\S]*\\bPlantCode\\s+\\w+\\s*(\\([^)]*\\))?[^,]*not\\s+null)[\\s\\S]"},{"text":"LinePrice is NUMERIC with 2 decimal places","chk":"money:LinePrice:2","re":"LinePrice\\s+(numeric|decimal)\\s*\\(\\s*\\d+\\s*,\\s*2\\s*\\)"}]}}],
    parts: ['{p0}']}
},
{
  id: 'cs-fetch', replaces: ["fetch: the address in the {{c1::pc}} is copied to the {{c2::mar}}. the instruction comes back on the {{c3::data bus}} into the {{c4::mdr}}, then is copied to the {{c5::cir}}. the pc is {{c6::incremented}}.", "a cpu has a pc, cir, mar, mdr and general purpose registers r, s and t, connected to ram by a data bus and an address bus. explain how the control unit will fetch the next program instruction. [2]"], name: 'The fetch stage', subj: 'cs', topic: 'Computer architecture', start: 'Q',
  why: 'The fetch-execute cycle and its registers come up on Component 2 as description questions worth 2 to 6 marks.',
  J: [{kind: 'order', prompt: 'Put the fetch stage in order.', steps: ['The address in the PC is copied to the MAR', 'The address is sent to memory on the address bus', 'The instruction comes back on the data bus into the MDR', 'The instruction is copied from the MDR to the CIR', 'The control unit decodes the instruction in the CIR']}],
  Q: [{kind: 'type', prompt: 'Describe the fetch stage of the fetch-execute cycle, naming the registers used. [4]', points: [
      {text: 'The address in the PC is copied to the MAR', ways: [[['pc', 'program counter'], ['mar', 'memory address register']]]},
      {text: 'The instruction at that address is copied from memory to the MDR', ways: [[['mdr', 'mbr', 'memory data register', 'memory buffer register'], ['instruction*', 'content*', 'data', 'memory']]]},
      {text: 'The MDR is copied to the CIR', ways: [[['cir', 'current instruction register', 'ir']]]},
      {text: 'The PC is incremented', ways: [[['increment*', 'increase*', 'plus one', 'plus 1', 'add 1', 'adds 1', 'added', '+1', 'next instruction']]]}],
      model: 'The address in the PC is copied to the MAR.\nThe instruction at that address is copied from memory to the MDR.\nThe instruction is copied from the MDR to the CIR.\nThe PC is incremented to point to the next instruction.'}],
  K: {cases: [
      {pc: '40', ins: 'LDA 12', op: '12', v: '75', n: '41'}, {pc: '118', ins: 'ADD 30', op: '30', v: '6', n: '119'},
      {pc: '7', ins: 'STA 22', op: '22', v: '91', n: '8'}, {pc: '63', ins: 'SUB 80', op: '80', v: '15', n: '64'}],
    parts: [{kind: 'gaps', prompt: 'The program counter holds {pc}. Memory location {pc} holds the instruction {ins}, and location {op} holds {v}. State what each register holds at the end of the <b>fetch</b> stage.<br>MAR [[0]] &nbsp; MDR [[1]]<br>CIR [[2]] &nbsp; PC [[3]]',
      gaps: [['{pc}'], ['{ins}'], ['{ins}'], ['{n}']], exact: true}]}
},
{
  id: 'cs-interrupt', replaces: ["at the end of each fetch-execute cycle the processor {{c1::checks for interrupts}}. if one has a higher priority than the current task, the register contents are {{c2::saved on the stack}}, the pc is loaded with the address of the {{c3::interrupt service routine}}, and when it finishes the registers are {{c4::restored from the stack}}."], name: 'How an interrupt is handled', subj: 'cs', topic: 'Operating systems', start: 'J',
  why: 'A 7 mark question in 2019. Marks for the signal, suspending and resuming the program, examples and priorities.',
  J: [{kind: 'order', prompt: 'An interrupt has a higher priority than the running program. Put what happens in order.', steps: ['The processor finishes its current fetch-execute cycle and finds the interrupt', 'The contents of the registers are stored on the stack', 'The address of the interrupt service routine is loaded into the PC', 'The interrupt service routine runs', 'The registers are restored from the stack', 'The original program carries on from where it stopped']}],
  Q: [{kind: 'type', prompt: 'Describe how a processor deals with an interrupt. [4]', points: [
      {text: 'The interrupt’s priority is compared with the current program', ways: [[['priorit*']]]},
      {text: 'The register contents are stored on the stack', ways: [[['stack'], ['register*', 'content*', 'store*', 'save*', 'push*', 'pc']], [['register*'], ['save*', 'store*', 'push*']]]},
      {text: 'The interrupt service routine runs', ways: [[['isr', 'service routine', 'interrupt routine', 'handler']]]},
      {text: 'The registers are restored and the program resumes', ways: [[['resum*', 'restor*', 'continu*', 'carries on', 'carry on', 'pop*', 'returns']]]}],
      model: 'The priority of the interrupt is compared with the current program.\nIf it is higher, the register contents are stored on the stack.\nThe interrupt service routine runs.\nThe registers are restored from the stack and the program resumes.'}],
  K: [{kind: 'sort', prompt: 'Is each one a hardware interrupt, a software interrupt or not an interrupt at all?', show: 6, bins: ['Hardware interrupt', 'Software interrupt', 'Not an interrupt'], items: [
      {text: 'A printer runs out of paper', bin: 0}, {text: 'A key is pressed', bin: 0}, {text: 'A power failure is detected', bin: 0}, {text: 'The reset button is pressed', bin: 0},
      {text: 'A program divides by zero', bin: 1, why: 'The running program causes it.'}, {text: 'A calculation overflows', bin: 1, why: 'The running program causes it.'}, {text: 'A program asks the operating system to open a file', bin: 1, why: 'A program asking for the operating system is a software interrupt.'},
      {text: 'The PC is incremented', bin: 2, why: 'This happens in every fetch.'}, {text: 'A program jumps to a label', bin: 2, why: 'This is an ordinary branch inside the program.'}, {text: 'An operand is loaded into the accumulator', bin: 2, why: 'This is part of normal execution.'}]}]
},
{
  id: 'cs-asm-write', replaces: ["assembly program marks go for features: the {{c1::input}}, the key {{c2::arithmetic}}, a {{c3::labelled loop}}, the correct {{c4::branch on the condition}}, each {{c5::output}}, and the {{c6::dat lines that set up the values}}. any working program gets the marks.", "examiner tips: use {{c1::a loop with a jump}}, never repeated commands. use only {{c2::the commands given in the question}}. test for zero as well as positive, because a wrong value {{c3::can go negative}}."], name: 'Write an assembly program', subj: 'cs', topic: 'Computer architecture', start: 'Q',
  why: 'Worth 4 to 8 marks on nearly every Component 2 paper: turn a short algorithm into instructions. The instruction set is always printed for you.',
  Q: {cases: [
      {"p0":{"kind":"asm","prompt":"Write an assembly program for this algorithm. [5]","algorithm":["Input first","Input second","If first is greater than or equal to second","    Output first","Else","    Output second"],"tests":[{"in":[5,3],"out":[5]},{"in":[3,5],"out":[5]},{"in":[4,4],"out":[4]}],"model":"       INP\n       STA first\n       INP\n       STA second\n       LDA first\n       SUB second\n       BRP yes\n       LDA second\n       OUT\n       HLT\nyes    LDA first\n       OUT\n       HLT\nfirst  DAT\nsecond DAT","points":[{"text":"Inputs and stores both numbers","re":"\\binp\\b[\\s\\S]*\\bsta\\b[\\s\\S]*\\binp\\b"},{"text":"Subtracts one from the other","re":"\\bsub\\s+[a-z]\\w*"},{"text":"Branches on the result","re":"\\bbr[pz]\\s+\\w+"},{"text":"Loads and outputs the right number each time","re":"\\blda\\s+\\w+[\\s\\S]*\\bout\\b"},{"text":"Stops, and sets up the locations with DAT","re":"\\bhlt\\b[\\s\\S]*\\bdat\\b"}]}},
      {"p0":{"kind":"asm","prompt":"Write an assembly program for this algorithm. [5]","algorithm":["Input cost","Input paid","If paid is less than cost","    Output 0","Else","    Output paid - cost"],"tests":[{"in":[7,20],"out":[13]},{"in":[20,7],"out":[0]},{"in":[5,5],"out":[0]}],"model":"      INP\n      STA cost\n      INP\n      SUB cost\n      BRP ok\n      LDA zero\nok    OUT\n      HLT\ncost  DAT\nzero  DAT 0","points":[{"text":"Inputs and stores cost","re":"\\binp\\b[\\s\\S]*\\bsta\\b"},{"text":"Subtracts cost from paid","re":"\\bsub\\s+[a-z]\\w*"},{"text":"Branches on the result","re":"\\bbr[pz]\\s+\\w+"},{"text":"Outputs once each time","re":"\\bout\\b"},{"text":"Stops, and sets up the locations with DAT","re":"\\bhlt\\b[\\s\\S]*\\bdat\\b"}]}},
      {"p0":{"kind":"asm","prompt":"Write an assembly program for this algorithm. [4]","algorithm":["Input a","Input b","Input c","Output a + b + c"],"tests":[{"in":[1,2,3],"out":[6]},{"in":[10,0,5],"out":[15]}],"model":"      INP\n      STA total\n      INP\n      ADD total\n      STA total\n      INP\n      ADD total\n      OUT\n      HLT\ntotal DAT","points":[{"text":"Inputs all three numbers","re":"\\binp\\b[\\s\\S]*\\binp\\b[\\s\\S]*\\binp\\b"},{"text":"Stores before each new input","re":"\\bsta\\s+\\w+"},{"text":"Adds them together and outputs the result","re":"\\badd\\s+[a-z]\\w*[\\s\\S]*\\bout\\b"},{"text":"Stops, and sets up the locations with DAT","re":"\\bhlt\\b[\\s\\S]*\\bdat\\b"}]}}],
    parts: ['{p0}']},
  K: {cases: [
      {ask: 'A keypad opens a door. The correct code, 7314, is stored at the location code. Write an assembly program for this algorithm. [6]', alg: ['Repeat', '    Input a number', '    Subtract the stored code', 'Until the result is zero', 'Output 1'],
       tests: [{in: [1000, 7314], out: [1]}, {in: [7314], out: [1]}, {in: [9999, 7313, 7314], out: [1]}],
       model: 'loop  INP\n      SUB code\n      BRZ open\n      BRA loop\nopen  LDA one\n      OUT\n      HLT\ncode  DAT 7314\none   DAT 1',
       pts: [{text: 'Inputs a number', re: '\\binp\\b'}, {text: 'Subtracts the stored code', re: '\\bsub\\s+[a-z]\\w*'}, {text: 'Leaves the loop when the result is zero', re: '\\bbrz\\s+\\w+'}, {text: 'Branches back to repeat', re: '\\bbra\\s+\\w+'}, {text: 'Outputs 1', re: '\\bout\\b'}, {text: 'The code is held with DAT, and the program stops', re: '\\bhlt\\b[\\s\\S]*\\bdat\\s+7314'}]},
      {ask: 'A form accepts only numbers of 50 or more. Write an assembly program for this algorithm. [6]', alg: ['Repeat', '    Input a number and store it', '    Subtract 50', 'Until the result is zero or positive', 'Output the original number'],
       tests: [{in: [12, 49, 50], out: [50]}, {in: [83], out: [83]}, {in: [0, 200], out: [200]}],
       model: 'loop  INP\n      STA num\n      SUB limit\n      BRP ok\n      BRA loop\nok    LDA num\n      OUT\n      HLT\nlimit DAT 50\nnum   DAT',
       pts: [{text: 'Inputs a number and stores it', re: '\\binp\\b[\\s\\S]*\\bsta\\s+\\w+'}, {text: 'Subtracts the limit held with DAT', re: '\\bsub\\s+[a-z]\\w*[\\s\\S]*\\bdat\\s+50'}, {text: 'Leaves the loop when zero or positive', re: '\\bbrp\\s+\\w+'}, {text: 'Branches back to repeat', re: '\\bbra\\s+\\w+'}, {text: 'Loads the original number again', re: '\\blda\\s+\\w+'}, {text: 'Outputs it and stops', re: '\\bout\\b[\\s\\S]*\\bhlt\\b'}]},
      {ask: 'A timer counts down from a number the user enters, which is 1 or more. Write an assembly program for this algorithm. [6]', alg: ['Input n', 'Repeat', '    Output n', '    Subtract 1 from n', 'Until n is zero'],
       tests: [{in: [3], out: [3, 2, 1]}, {in: [1], out: [1]}, {in: [5], out: [5, 4, 3, 2, 1]}],
       model: '      INP\nloop  OUT\n      SUB one\n      BRZ end\n      BRA loop\nend   HLT\none   DAT 1',
       pts: [{text: 'Inputs n before the loop', re: '^\\s*(\\w+\\s+)?inp\\b'}, {text: 'Outputs inside the loop', re: '\\bout\\b'}, {text: 'Subtracts 1, held with DAT', re: '\\bsub\\s+[a-z]\\w*[\\s\\S]*\\bdat\\s+1\\b'}, {text: 'Leaves the loop at zero', re: '\\bbr[zp]\\s+\\w+'}, {text: 'Branches back to repeat', re: '\\bbr[azp]\\s+\\w+'}, {text: 'Stops', re: '\\bhlt\\b'}]},
      {ask: 'A lift adds up the mass of each person who gets in and sounds an alarm when the total goes over 600. Write an assembly program for this algorithm. [6]', alg: ['total = 0', 'Repeat', '    Input a mass', '    Add it to total', 'Until total is greater than 600', 'Output 1'],
       tests: [{in: [300, 200, 101], out: [1]}, {in: [600, 1], out: [1]}, {in: [650], out: [1]}],
       model: 'loop  INP\n      ADD total\n      STA total\n      LDA limit\n      SUB total\n      BRP loop\n      LDA one\n      OUT\n      HLT\nlimit DAT 600\none   DAT 1\ntotal DAT 0',
       pts: [{text: 'Inputs a mass inside the loop', re: '\\binp\\b'}, {text: 'Adds it to total', re: '\\badd\\s+[a-z]\\w*'}, {text: 'Stores the new total', re: '\\bsta\\s+[a-z]\\w*'}, {text: 'Compares by subtracting', re: '\\bsub\\s+[a-z]\\w*'}, {text: 'Branches to repeat or stop', re: '\\bbrp\\s+\\w+'}, {text: 'Outputs 1 and stops', re: '\\bout\\b[\\s\\S]*\\bhlt\\b'}]}],
    parts: [{kind: 'asm', prompt: '{ask}', algorithm: '{alg}', tests: '{tests}', model: '{model}', points: '{pts}'}]}
},
{
  id: 'cs-asm-trace', name: 'Trace an assembly program', subj: 'cs', topic: 'Computer architecture', start: 'Q',
  why: 'Tracing is the skill under every assembly question, and it lets you check a program you have written.',
  Q: {cases: [{a: '6', b: '3', t: [['6'], ['12'], ['18'], ['18']]}, {a: '7', b: '3', t: [['7'], ['14'], ['21'], ['21']]}, {a: '15', b: '3', t: [['15'], ['30'], ['45'], ['45']]}, {a: '12', b: '3', t: [['12'], ['24'], ['36'], ['36']]}],
    parts: [{kind: 'gaps', isa: true, exact: true, prompt: 'The inputs are {a} then {b}. Trace the program.<pre>      INP\n      STA x\n      INP\n      STA n\nloop  LDA total\n      ADD x\n      STA total\n      LDA n\n      SUB one\n      STA n\n      BRZ end\n      BRA loop\nend   LDA total\n      OUT\n      HLT\ntotal DAT 0\none   DAT 1\nx     DAT\nn     DAT</pre>total after each pass: [[0]] [[1]] [[2]]<br>Output: [[3]]', gaps: '{t}'}]},
  K: {cases: [
      {in: '17 then 5', ans: 2, purp: 1, near: [{v: 3, note: 'That is how many times 5 goes in. The program outputs what is left.'}, {v: -3, note: 'The loop stops before num goes negative.'}], code: '      INP\n      STA num\n      INP\n      STA d\nloop  LDA num\n      SUB d\n      BRP again\n      LDA num\n      OUT\n      HLT\nagain STA num\n      BRA loop\nnum   DAT\nd     DAT', why: 'It keeps taking the second number away until it no longer fits, so what is left is the remainder.'},
      {in: '17 then 5', ans: 3, purp: 2, near: [{v: 2, note: 'That is the remainder. The program outputs the counter.'}, {v: 4, note: 'One too many: the counter only goes up when the subtraction still fits.'}], code: '      INP\n      STA num\n      INP\n      STA d\nloop  LDA num\n      SUB d\n      BRP again\n      LDA c\n      OUT\n      HLT\nagain STA num\n      LDA c\n      ADD one\n      STA c\n      BRA loop\nnum   DAT\nd     DAT\nc     DAT 0\none   DAT 1', why: 'The counter goes up each time the second number can be taken away, so it is how many whole times it fits.'},
      {in: '9 then 23', ans: 14, purp: 0, near: [{v: -14, note: 'When the first result is negative the program subtracts the other way round.'}], code: '      INP\n      STA a\n      INP\n      STA b\n      LDA a\n      SUB b\n      BRP done\n      LDA b\n      SUB a\ndone  OUT\n      HLT\na     DAT\nb     DAT', why: 'If the first subtraction is negative it subtracts the other way round, so the answer is always the positive difference.'},
      {in: '8 then 4', ans: 32, purp: 3, near: [{v: 24, note: 'One pass short: it stops only once n reaches zero.'}, {v: 12, note: 'x is added once for every pass, not once overall.'}], code: '      INP\n      STA x\n      INP\n      STA n\nloop  LDA total\n      ADD x\n      STA total\n      LDA n\n      SUB one\n      STA n\n      BRZ end\n      BRA loop\nend   LDA total\n      OUT\n      HLT\ntotal DAT 0\none   DAT 1\nx     DAT\nn     DAT', why: 'It adds the first number once for each count of the second, which is multiplication.'}],
    parts: [{kind: 'num', isa: true, prompt: 'State the output of this program when the inputs are {in}.<pre>{code}</pre>', label: 'Output', answer: '{ans}', tol: 0, near: '{near}'},
      {kind: 'pick', prompt: 'State the purpose of the program.', options: ['Outputs the positive difference between the two numbers', 'Outputs the remainder when the first is divided by the second', 'Outputs how many whole times the second goes into the first', 'Outputs the product of the two numbers'], answer: '{purp}', why: '{why}'}]}
},
{
  id: 'cs-records', replaces: ["compare fixed length and variable length records. [4]"], name: 'Fixed and variable length records', subj: 'cs', topic: 'Databases and SQL', start: 'Q',
  why: 'A 4 mark and a 2 mark part in 2019. Why fixed length is faster, and when variable length is worth it.',
  J: [{kind: 'sort', prompt: 'Which kind of record does each statement describe?', show: 6, bins: ['Fixed length', 'Variable length'], items: [
      {text: 'The position of a record can be calculated from its number', bin: 0}, {text: 'A binary search is possible', bin: 0}, {text: 'A record can be updated in place', bin: 0}, {text: 'Short data is padded, so space is wasted', bin: 0},
      {text: 'The file has to be searched from the start', bin: 1}, {text: 'A longer value means the file must be rewritten', bin: 1}, {text: 'No space is wasted on padding', bin: 1}, {text: 'An end marker or a length has to be stored with each record', bin: 1}]}],
  Q: [{kind: 'compare', prompt: 'Compare fixed length and variable length records. [6]', cols: ['Fixed length', 'Variable length'], rows: [
      {label: 'Storage space', cells: [{text: 'Space is wasted on padding', ways: [[['wast*', 'padding', 'padded', 'pad', 'empty', 'blank', 'more', 'unused']]]}, {text: 'No space is wasted', ways: [[['no', 'not', 'less', 'saves', 'save', 'only', 'none', 'without', 'efficient', 'little']]]}]},
      {label: 'Finding a record', cells: [{text: 'The position can be calculated, so it is fast', ways: [[['calculat*', 'work out', 'worked out', 'direct*', 'binary', 'multipl*', 'fast*', 'quick*', 'jump*']]]}, {text: 'A linear search from the start is needed', ways: [[['linear', 'start', 'slow*', 'each', 'every', 'sequential*', 'one by one', 'read through', 'go through', 'going through', 'look through', 'all']]]}]},
      {label: 'Updating a record', cells: [{text: 'It can be updated in place', ways: [[['in place', 'same place', 'same space', 'overwrit*', 'fits', 'easy', 'easily', 'directly', 'fast*', 'quick*']]]}, {text: 'The file has to be rewritten', ways: [[['rewrit*', 'rebuil*', 'rebuilt', 'whole file', 'move*', 'shift*', 'new file', 'recreat*', 'copied']]]}]}]}]
},
{
  id: 'cs-transfer', replaces: ["calculate, to the nearest second and showing all of your working, the time needed to transfer a 300 kb file over a 250 kbps link. [4]", "transfer time: kb × {{c1::1024}} = bytes; × {{c2::8}} = bits; ÷ {{c3::1000}} = kilobits; ÷ {{c4::the link speed in kbps}} = seconds, then round as asked."], name: 'File transfer time', subj: 'cs', topic: 'Networks', start: 'Q',
  why: 'A 4 mark calculation in 2023. Bytes to kilobytes uses 1024, bits to kilobits uses 1000.',
  J: [{kind: 'order', prompt: 'A file is given in KB and the speed in Kbps. Put the working in order.', steps: ['Multiply by 1024 to get bytes', 'Multiply by 8 to get bits', 'Divide by 1000 to get kilobits', 'Divide by the speed in Kbps to get seconds']}],
  Q: {cases: [{s: 640, r: 190, ans: 28, w: '640 × 1024 = 655 360 bytes\n655 360 × 8 = 5 242 880 bits\n5 242 880 ÷ 1000 = 5242.88 kilobits\n5242.88 ÷ 190 = 27.59, so 28 s', n: [{v: 27, note: 'Either you used 1000 for bytes, or you rounded down. 27.59 rounds to 28.'}, {v: 3, note: 'You missed the × 8 from bytes to bits.'}]},
      {s: 880, r: 250, ans: 29, w: '880 × 1024 = 901 120 bytes\n901 120 × 8 = 7 208 960 bits\n7 208 960 ÷ 1000 = 7208.96 kilobits\n7208.96 ÷ 250 = 28.84, so 29 s', n: [{v: 28, note: 'Either you used 1000 for bytes, or you rounded down. 28.84 rounds to 29.'}, {v: 4, note: 'You missed the × 8 from bytes to bits.'}]},
      {s: 520, r: 160, ans: 27, w: '520 × 1024 = 532 480 bytes\n532 480 × 8 = 4 259 840 bits\n4 259 840 ÷ 1000 = 4259.84 kilobits\n4259.84 ÷ 160 = 26.62, so 27 s', n: [{v: 26, note: 'Either you used 1000 for bytes, or you rounded down. 26.62 rounds to 27.'}, {v: 3, note: 'You missed the × 8 from bytes to bits.'}]},
      {s: 960, r: 320, ans: 25, w: '960 × 1024 = 983 040 bytes\n983 040 × 8 = 7 864 320 bits\n7 864 320 ÷ 1000 = 7864.32 kilobits\n7864.32 ÷ 320 = 24.58, so 25 s', n: [{v: 24, note: 'Either you used 1000 for bytes, or you rounded down. 24.58 rounds to 25.'}, {v: 3, note: 'You missed the × 8 from bytes to bits.'}]}],
    parts: [{kind: 'num', prompt: 'Calculate, to the nearest second, the time required to transfer a {s} KB file over a {r} Kbps link. [4]', label: 'Time =', unit: 's', answer: '{ans}', tol: 0, near: '{n}', model: '{w}'}]},
  K: {cases: [{s: 45, r: 20, ans: 19, w: '45 × 1024 × 1024 = 47 185 920 bytes\n× 8 = 377 487 360 bits\n÷ 1000 ÷ 1000 = 377.49 megabits\n377.49 ÷ 20 = 18.87, so 19 s', n: [{v: 18, note: '18.87 rounds to 19, or you used 1000 for bytes.'}, {v: 2, note: 'You missed the × 8 from bytes to bits.'}]},
      {s: 120, r: 36, ans: 28, w: '120 × 1024 × 1024 = 125 829 120 bytes\n× 8 = 1 006 632 960 bits\n÷ 1000 ÷ 1000 = 1006.63 megabits\n1006.63 ÷ 36 = 27.96, so 28 s', n: [{v: 27, note: 'You used 1000 for bytes, or rounded down. 27.96 rounds to 28.'}, {v: 3, note: 'You missed the × 8 from bytes to bits.'}]},
      {s: 260, r: 50, ans: 44, w: '260 × 1024 × 1024 = 272 629 760 bytes\n× 8 = 2 181 038 080 bits\n÷ 1000 ÷ 1000 = 2181.04 megabits\n2181.04 ÷ 50 = 43.62, so 44 s', n: [{v: 42, note: 'You used 1000 for bytes. Bytes go up in 1024s.'}, {v: 5, note: 'You missed the × 8 from bytes to bits.'}]}],
    parts: [{kind: 'num', prompt: 'A user uploads a {s} MB video over a {r} Mbps link. Calculate the time taken to the nearest second. [5]', label: 'Time =', unit: 's', answer: '{ans}', tol: 0, near: '{n}', model: '{w}'}]}
},
{
  id: 'cs-starve', replaces: ["describe a disadvantage of priority scheduling and explain how it may be overcome. [4]"], name: 'Starvation and ageing', subj: 'cs', topic: 'Operating systems', start: 'Q',
  why: 'A 4 mark part in 2023: the problem with priority scheduling, and how to overcome it.',
  Q: [{kind: 'type', prompt: 'Describe a disadvantage of priority scheduling and how it can be overcome. [4]', points: [
      {text: 'Starvation: low priority processes may never run', ways: [[['starv*']], [['low*'], ['never', 'not', 'wait*', 'forever', 'indefinite*']]]},
      {text: 'Because higher priority processes keep arriving', ways: [[['high*'], ['arriv*', 'keep*', 'come*', 'coming', 'first', 'new', 'enter*', 'added', 'constant*', 'continu*', 'join*', 'always']]]},
      {text: 'Ageing overcomes it', ways: [[['ageing', 'aging', 'ages', 'aged']]]},
      {text: 'A process’s priority increases the longer it waits', ways: [[['priority', 'it'], ['increas*', 'rais*', 'rises', 'rise', 'higher', 'goes up', 'grow*'], ['wait*', 'time', 'longer', 'gradual*', 'queue*']], [['increas*', 'rais*', 'higher'], ['priority'], ['wait*', 'time', 'longer', 'gradual*', 'queue*']]]}],
      model: 'Low priority processes may never run, which is starvation.\nThis happens when higher priority processes keep arriving.\nAgeing overcomes it.\nA process’s priority increases the longer it waits, so it eventually runs.'}],
  K: {cases: [
      {rows: '<tr><td>A</td><td>5</td><td>10</td></tr><tr><td>B</td><td>2</td><td>60</td></tr><tr><td>C</td><td>6</td><td>0</td></tr><tr><td>D</td><td>3</td><td>20</td></tr>', step: 10, i: 1, why: 'A 5 + 1 = 6, B 2 + 6 = 8, C 6 + 0 = 6, D 3 + 2 = 5. B started lowest but has waited longest.'},
      {rows: '<tr><td>A</td><td>1</td><td>80</td></tr><tr><td>B</td><td>4</td><td>40</td></tr><tr><td>C</td><td>7</td><td>20</td></tr><tr><td>D</td><td>3</td><td>60</td></tr>', step: 20, i: 2, why: 'A 1 + 4 = 5, B 4 + 2 = 6, C 7 + 1 = 8, D 3 + 3 = 6. Ageing helps, but C is still highest for now.'},
      {rows: '<tr><td>A</td><td>6</td><td>15</td></tr><tr><td>B</td><td>8</td><td>0</td></tr><tr><td>C</td><td>2</td><td>25</td></tr><tr><td>D</td><td>4</td><td>30</td></tr>', step: 5, i: 3, why: 'A 6 + 3 = 9, B 8 + 0 = 8, C 2 + 5 = 7, D 4 + 6 = 10.'},
      {rows: '<tr><td>A</td><td>3</td><td>90</td></tr><tr><td>B</td><td>5</td><td>30</td></tr><tr><td>C</td><td>1</td><td>105</td></tr><tr><td>D</td><td>6</td><td>30</td></tr>', step: 15, i: 0, why: 'A 3 + 6 = 9, B 5 + 2 = 7, C 1 + 7 = 8, D 6 + 2 = 8.'}],
    parts: [{kind: 'pick', prompt: 'A scheduler uses priorities, where a higher number runs first. Ageing adds 1 to the priority for every {step} ms a process has waited.<div class="tbl" style="margin-top:12px"><div><table><tr><th>Process</th><th>Starting priority</th><th>Waited (ms)</th></tr>{rows}</table></div></div>Which process runs next?', options: ['A', 'B', 'C', 'D'], fixed: true, answer: '{i}', why: '{why}'}]}
},
{
  id: 'cs-3nf', replaces: ["a delivery firm stores order (orderid, orderdate, customerid, customername). the same customer's name appears in many orders.explain why this table is not in third normal form. [2]"], name: 'What breaks third normal form', subj: 'cs', topic: 'Databases and SQL', start: 'K',
  why: 'Component 2 gives you a table and asks why it is not in 3NF, or asks you to normalise it. Finding the field is the first step.',
  J: [{kind: 'order', prompt: 'Put the rules for normalising in order.', steps: ['Remove repeating groups so every field is atomic', 'Remove fields that depend on only part of the key', 'Remove fields that depend on a field that is not the key']}],
  K: {cases: [
      {t: 'REPAIR', cols: ['RepairID', 'RepairDate', 'Cost', 'MechanicID', 'MechanicName'], rows: [['R401', '06/01/2027', '85.00', 'M12', 'Asha Rees'], ['R402', '06/01/2027', '40.00', 'M07', 'Tom Vale'], ['R403', '08/01/2027', '120.00', 'M12', 'Asha Rees']], a: [4], f: ['mechanicname', 'mechanic name', 'name'], d: ['mechanicid', 'mechanic id', 'mechanicsid'], F: 'MechanicName', D: 'MechanicID'},
      {t: 'ENROLMENT', cols: ['EnrolID', 'StudentName', 'CourseCode', 'CourseTitle', 'StartDate'], rows: [['E118', 'Hana Begum', 'CS2', 'Databases', '11/01/2027'], ['E119', 'Leo Barnes', 'EC1', 'Markets', '12/01/2027'], ['E120', 'Mia Frost', 'CS2', 'Databases', '18/01/2027']], a: [3], f: ['coursetitle', 'course title', 'title'], d: ['coursecode', 'course code', 'code'], F: 'CourseTitle', D: 'CourseCode'},
      {t: 'DELIVERY', cols: ['DeliveryNo', 'VanReg', 'VanCapacity', 'Weight', 'Postcode'], rows: [['5501', 'CX23 LMP', '900', '312', 'LL57 2AB'], ['5502', 'CX71 RRT', '1200', '640', 'LL55 1SH'], ['5503', 'CX23 LMP', '900', '87', 'LL57 4TT']], a: [2], f: ['vancapacity', 'van capacity', 'capacity'], d: ['vanreg', 'van reg', 'registration', 'reg'], F: 'VanCapacity', D: 'VanReg'},
      {t: 'GIGBOOKING', cols: ['BookingRef', 'GigDate', 'VenueID', 'Fee', 'VenueTown'], rows: [['G90', '02/02/2027', 'V3', '450.00', 'Bangor'], ['G91', '03/02/2027', 'V8', '600.00', 'Cardiff'], ['G92', '09/02/2027', 'V3', '500.00', 'Bangor']], a: [4], f: ['venuetown', 'venue town', 'town'], d: ['venueid', 'venue id'], F: 'VenueTown', D: 'VenueID'}],
    parts: [{kind: 'fields', prompt: 'This table is not in third normal form. Tap the field that has to move to a new table.', table: '{t}', key: [0], cols: '{cols}', rows: '{rows}', answers: '{a}', why: 'It is repeated every time the same {D} appears.'},
      {kind: 'type', after: true, prompt: 'Explain why the table is not in third normal form. [2]', points: [
        {text: '{F} depends on {D}', ways: [['{f}', ['depend*', 'determin*', 'rel*', 'belong*'], '{d}'], ['{d}', ['depend*', 'determin*', 'rel*', 'belong*'], '{f}'], ['{f}', '{d}', ['depend*', 'determin*']]]},
        {text: '{D} is not the primary key', ways: [[['not', "isn't", 'isnt', 'non', 'rather', 'instead'], ['key', 'primary', 'primary key']]]}],
        model: '{F} depends on {D}, which is not the primary key.'}]}
}
);
// Ten Economics cards. Diagram units run from 0 to 100 on both axes; places on a diagram are written as data (see card-format.md).
CARDS.push(
{
  id: 'ec-supply-falls', replaces: ["what happens to price and quantity when supply falls?", "why does a fall in the supply of coffee raise its price a lot?"], name: 'Supply falls, demand inelastic', subj: 'econ', topic: 'Price determination in a competitive market', start: 'Q',
  why: 'The diagram behind most Paper 1 price questions. Explaining the shortage at the old price is what turns a labelled drawing into analysis.',
  Q: {cases: [
      {ev: 'Frost destroys part of the world coffee harvest.', x: 'Quantity of coffee', g: 'coffee'}, {ev: 'A strike closes several of the world’s largest copper mines.', x: 'Quantity of copper', g: 'copper'},
      {ev: 'Drought cuts the olive harvest in Spain and Italy.', x: 'Quantity of olive oil', g: 'olive oil'}, {ev: 'A pipeline failure cuts the supply of natural gas to Europe.', x: 'Quantity of gas', g: 'gas'}],
    ctx: '{ev} Demand is price inelastic.',
    parts: [{kind: 'draw', x: '{x}', y: 'Price', curves: [{id: 'S', line: [[10, 10], [90, 90]]}, {id: 'D', line: [[38, 96], [62, 8]]}],
      places: {E1: {meet: ['S', 'D']}, E2: {meet: ['S2', 'D']}}, show: [{at: 'E1', price: 'P1', quantity: 'Q1'}],
      steps: [
        {do: 'shift', ask: 'Show the change.', curve: 'S', dir: -1, say: 'Supply shifts left, from S1 to S2.'},
        {do: 'gap', ask: 'Tap the disequilibrium at the old price, P1.', between: ['S2', 'D'], at: 'E1', label: 'shortage', say: 'At P1 quantity demanded is still Q1 but quantity supplied has fallen, so there is <b>excess demand</b>.'},
        {do: 'point', ask: 'Tap the new equilibrium.', at: 'E2', price: 'P2', quantity: 'Q2', say: 'Price rises to P2 and quantity falls to Q2. Price moves by more than quantity.'}]},
      {kind: 'type', after: true, prompt: 'Explain how the market moves from P1 to P2, and why the price rises by so much. [3]', points: [
        {text: 'Excess demand at P1 pushes the price up', ways: [[['excess demand', 'shortage*', 'demand exceeds', 'demand is greater', 'exceeds supply']]]},
        {text: 'As price rises, quantity demanded contracts and quantity supplied extends', ways: [[['contract*', 'extend*', 'extension', 'incentiv*', 'signal*', 'ration*', 'buy less', 'less is demanded', 'demanded falls', 'demanded decreases']]]},
        {text: 'Demand is inelastic, so consumers cut back only a little', ways: [[['inelastic*', 'unresponsive', 'necessit*', 'few substitutes', 'no substitutes', 'close substitutes', 'not responsive', 'less responsive'], ['little', 'barely', 'hardly', 'small*', 'slightly', 'not much', 'still buy', 'keep buying', 'large rise', 'large price', 'big rise', 'big price', 'proportion*', 'less than']]]}],
        model: 'At P1 there is excess demand, so the price is bid up. As it rises, quantity demanded contracts and quantity supplied extends until the shortage is gone at P2. Demand is inelastic, so consumers cut back only a little and it takes a large price rise to clear the shortage.'}]},
  K: {cases: [
      {q: 'The supply of coffee falls and demand is price <b>inelastic</b>. What happens to producers’ total revenue?', o: ['It rises', 'It falls', 'It stays the same'], a: 0, why: 'Price rises by a bigger percentage than quantity falls, so price × quantity goes up.'},
      {q: 'Supply of one brand of cereal falls and demand is price <b>elastic</b>. What happens to its total revenue?', o: ['It rises', 'It falls', 'It stays the same'], a: 1, why: 'Quantity falls by a bigger percentage than price rises, so price × quantity goes down.'},
      {q: 'A record harvest increases the supply of wheat and demand is price <b>inelastic</b>. What happens to farmers’ total revenue?', o: ['It rises', 'It falls', 'It stays the same'], a: 1, why: 'Price falls by a bigger percentage than quantity rises, so farmers earn less in a good year.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: '{a}', why: '{why}'}]}
},
{
  id: 'ec-labour-demand', replaces: ["how does new technology raise wages in some industries?"], name: 'Demand for labour rises', subj: 'econ', topic: 'The labour market', start: 'Q',
  why: 'The labour market is the most common Paper 1 nine-marker. Say MRP, not just demand.',
  Q: {cases: [
      {ev: 'An ageing population raises demand for social care.', x: 'Quantity of care workers', o: ['Demand for the final product has risen, so MRP is higher', 'Workers have become more productive', 'More people want to be care workers', 'The wage has risen'], a: 0, w: 'The demand for labour is derived from the demand for what it produces.'},
      {ev: 'New software lets each architect finish more designs in a week.', x: 'Quantity of architects', o: ['Marginal physical product has risen, so MRP is higher', 'The price of designs has risen', 'More people have trained as architects', 'The wage has risen'], a: 0, w: 'Each extra architect adds more output, so more revenue.'},
      {ev: 'The government starts a large house building programme.', x: 'Quantity of bricklayers', o: ['Demand for the final product has risen, so MRP is higher', 'Workers have become more productive', 'More people have trained as bricklayers', 'The wage has risen'], a: 0, w: 'The demand for labour is derived from the demand for what it produces.'}],
    ctx: '{ev}',
    parts: [{kind: 'draw', x: '{x}', y: 'Wage', curves: [{id: 'S', line: [[10, 10], [80, 92]]}, {id: 'MRP', line: [[8, 88], [78, 10]]}],
      places: {E1: {meet: ['S', 'MRP']}, E2: {meet: ['S', 'MRP2']}}, show: [{at: 'E1', price: 'W1', quantity: 'L1'}],
      steps: [
        {do: 'shift', ask: 'Show the change.', curve: 'MRP', dir: 1, say: 'Demand for labour is the MRP curve. It shifts right.'},
        {do: 'choose', ask: 'Why did it shift?', options: '{o}', answer: '{a}', say: '{w} MRP = MPP × MR.'},
        {do: 'gap', ask: 'Tap the disequilibrium at the old wage, W1.', between: ['S', 'MRP2'], at: 'E1', label: 'shortage', say: 'At W1 firms want more workers than are willing to work, so there is a <b>shortage of labour</b>.'},
        {do: 'point', ask: 'Tap the new equilibrium.', at: 'E2', price: 'W2', quantity: 'L2', say: 'Firms bid the wage up to W2, and employment rises to L2.'}]}]},
  K: {cases: [
      {q: 'The wage of surgeons rises far more than their employment. What best explains this?', o: ['Supply of surgeons is wage inelastic because training is long', 'Supply of surgeons is wage elastic because the pay is high', 'Demand for surgeons is wage elastic because patients can wait', 'Surgeons’ MRP has fallen because the NHS is short of money'], a: 0, why: 'With inelastic supply, a rise in demand goes mostly into the wage.'},
      {q: 'Demand for warehouse workers rises and employment rises a lot, but the wage hardly changes. What best explains this?', o: ['Supply of warehouse workers is wage elastic because few skills are needed', 'Supply of warehouse workers is wage inelastic because shifts are long', 'Demand for warehouse workers has fallen because of robots', 'Warehouse workers have a strong trade union that limits hiring'], a: 0, why: 'With elastic supply, many people move into the job for a small rise in the wage.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: '{a}', why: '{why}'}]}
},
{
  id: 'ec-monopsony', name: 'Monopsony in the labour market', subj: 'econ', topic: 'The labour market', start: 'Q',
  why: 'The slip that costs marks here is the wage: it comes from the supply curve, not from where MCL meets MRP.',
  Q: [{kind: 'draw', x: 'Quantity of labour', y: 'Wage', prompt: 'One employer dominates the labour market in a town.', curves: [{id: 'S', label: 'S = ACL', line: [[4, 12.4], [84, 60.4]]}, {id: 'MCL', line: [[4, 14.8], [68, 91.6]]}, {id: 'MRP', line: [[6, 85.2], [92, 16.4]]}],
      places: {M: {meet: ['MCL', 'MRP']}, W: {on: 'S', under: 'M'}, C: {meet: ['S', 'MRP']}},
      steps: [
        {do: 'point', ask: 'Tap where the monopsonist decides how many workers to hire.', at: 'M', quantity: 'L1', say: 'It hires up to <b>MCL = MRP</b>, which gives L1.'},
        {do: 'point', ask: 'Tap the point that shows the wage it pays.', at: 'W', price: 'W1', quantity: 'L1', say: 'It only has to pay what L1 workers will accept, so the wage is read from the <b>supply curve</b> at W1.'},
        {do: 'point', ask: 'Tap the competitive equilibrium.', at: 'C', price: 'Wc', quantity: 'Lc', say: 'Competition would give Wc and Lc, where S = MRP. A monopsony pays less and employs fewer.'},
        {do: 'choose', ask: 'Why is MCL above ACL?', options: ['Hiring one more worker means raising the wage of every worker', 'Each worker is less productive than the last', 'The firm has to pay for training', 'Workers are paid more than their MRP'], answer: 0, say: 'To attract one more worker it must raise the wage for all of them.'}]}],
  K: {cases: [
      {q: 'A minimum wage is set at Wc in this monopsony. What happens to employment?', o: ['It rises from L1 to Lc', 'It falls below L1', 'It stays at L1', 'It rises above Lc'], a: 0, why: 'The wage no longer rises when one more worker is hired, so MCL is flat at Wc and the firm hires until Wc = MRP.'},
      {q: 'In which market is monopsony power strongest?', o: ['Teachers, where the state is the main employer', 'Bar staff in a large city', 'Self-employed plumbers', 'Delivery drivers with many rival apps'], a: 0, why: 'A monopsonist is the main buyer of that type of labour, so workers have few other employers.'},
      {q: 'A trade union forms in a monopsony and negotiates a wage between W1 and Wc. What is the likely effect?', o: ['The wage and employment both rise', 'The wage rises and employment falls', 'The wage and employment both fall', 'Only the wage of new workers rises'], a: 0, why: 'A negotiated wage stops the employer lowering pay by hiring fewer, so it hires more as well as paying more.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: '{a}', why: '{why}'}]}
},
{
  id: 'ec-externality', replaces: ["msc = {{c1::mpc}} + {{c2::marginal external cost}}", "why does a polluting firm overproduce in a free market?"], name: 'Negative production externality', subj: 'econ', topic: 'Market failure', start: 'Q',
  why: 'Needed for almost any market failure essay. The triangle only earns the mark if it points at the social optimum.',
  J: [{kind: 'sort', prompt: 'Which type of externality is each one?', show: 6, bins: ['Negative production', 'Negative consumption', 'Positive production', 'Positive consumption'], items: [
      {text: 'A factory’s waste kills fish that others catch', bin: 0}, {text: 'A quarry’s lorries damage local roads and air', bin: 0}, {text: 'A steelworks releases carbon dioxide', bin: 0},
      {text: 'Passive smoking', bin: 1}, {text: 'Loud music keeps neighbours awake', bin: 1}, {text: 'Heavy drinking adds to the NHS’s workload', bin: 1},
      {text: 'A farmer’s bees pollinate nearby orchards', bin: 2}, {text: 'Research by one firm is used by others', bin: 2},
      {text: 'A flu vaccination protects the people you meet', bin: 3}, {text: 'An educated workforce raises productivity for everyone', bin: 3, why: 'The benefit comes from people consuming education.'}]}],
  Q: {cases: [{ev: 'Steel production releases carbon dioxide that harms people outside the market.', x: 'Quantity of steel'}, {ev: 'Intensive farming pollutes rivers used by other people.', x: 'Quantity of farm output'}, {ev: 'Cement works create dust and noise for the people who live nearby.', x: 'Quantity of cement'}],
    ctx: '{ev}',
    parts: [{kind: 'draw', x: '{x}', y: 'Costs and benefits', curves: [{id: 'S', label: 'MPC', line: [[8, 12], [84, 88]]}, {id: 'D', label: 'MPB = MSB', line: [[10, 90], [84, 16]], moves: false}],
      places: {E1: {meet: ['S', 'D']}, E2: {meet: ['MSC', 'D']}, T: {on: 'MSC', under: 'E1'}}, show: [{at: 'E1', price: 'P1', quantity: 'Q1'}],
      steps: [
        {do: 'shift', ask: 'Pull out the MSC curve.', curve: 'S', dir: -1, as: 'MSC', keep: true, say: 'MSC is <b>above</b> MPC. The gap is the marginal external cost.'},
        {do: 'point', ask: 'Tap the social optimum.', at: 'E2', price: 'P*', quantity: 'Q*', say: 'The social optimum is where MSC = MSB, at Q*. The free market produces Q1, so there is overproduction.'},
        {do: 'area', ask: 'Tap the area of welfare loss.', corners: ['E2', 'E1', 'T'], label: 'welfare loss', say: 'Between Q* and Q1 each unit costs society more than it is worth, so the triangle points at the optimum.'}]}]},
  K: [{kind: 'type', prompt: 'Explain why the free market overproduces a good with a negative production externality. [3]', points: [
      {text: 'Producers only consider their private costs', ways: [[['private cost*', 'own cost*', 'mpc', 'self interest', 'their own', 'ignore*', 'not consider', 'not take into account', "don't consider", "don't take"]]]},
      {text: 'So external costs fall on third parties', ways: [[['third part*', 'external cost*', 'others', 'society', 'bystander*']]]},
      {text: 'MSC is greater than MSB at the free market quantity, so resources are misallocated', ways: [[['msc', 'marginal social cost', 'social cost*'], ['msb', 'mpc', 'greater', 'above', 'exceed*', 'higher', 'more than', '>']], [['misallocat*', 'welfare loss', 'deadweight']]]}],
      model: 'Producers only consider their private costs, so they produce where MPC = MPB. The external costs fall on third parties. At that quantity MSC is greater than MSB, so too much is produced and resources are misallocated.'}]
},
{
  id: 'ec-tax', replaces: ["what does an indirect tax do to supply, price and quantity?"], name: 'Indirect tax and who pays', subj: 'econ', topic: 'Government intervention', start: 'Q',
  why: 'Taxes come up in market failure and in elasticity questions. The burden depends on elasticity, which is where the evaluation is.',
  Q: {cases: [
      {ev: 'The government puts a specific tax on cigarettes. Demand is price inelastic.', x: 'Quantity of cigarettes', d: [[32, 92], [70, 6]], a: 0, w: 'Demand is <b>inelastic</b>, so consumers pay most of it.'},
      {ev: 'The government raises the specific tax on petrol. Demand is price inelastic.', x: 'Quantity of petrol', d: [[32, 92], [70, 6]], a: 0, w: 'Demand is <b>inelastic</b>, so consumers pay most of it.'},
      {ev: 'The government puts a specific tax on one type of soft drink that has many close substitutes. Demand is price elastic.', x: 'Quantity of soft drink', d: [[6, 64], [94, 36]], a: 1, w: 'Demand is <b>elastic</b>, so producers cannot pass much of it on.'}],
    ctx: '{ev}',
    parts: [{kind: 'draw', x: '{x}', y: 'Price', curves: [{id: 'S', line: [[4, 4], [92, 92]]}, {id: 'D', line: '{d}'}],
      places: {E1: {meet: ['S', 'D']}, E2: {meet: ['ST', 'D']}, B: {on: 'S', under: 'E2'}, X: {x: 'E2', y: 'E1'}}, show: [{at: 'E1', price: 'P1', quantity: 'Q1'}],
      steps: [
        {do: 'shift', ask: 'Show the tax.', curve: 'S', dir: -1, by: 26, as: 'ST', asLabel: 'S + tax', keep: true, say: 'The tax raises costs, so supply shifts left. The vertical gap is the tax per unit.'},
        {do: 'point', ask: 'Tap the new equilibrium.', at: 'E2', price: 'P2', quantity: 'Q2', say: 'Price rises to P2 and quantity falls to Q2. Price rises by less than the tax.'},
        {do: 'area', ask: 'Tap the part of the tax paid by <b>consumers</b>.', corners: [{yaxis: 'E1'}, {yaxis: 'E2'}, 'E2', 'X'], label: 'C', say: 'Consumers pay the rise from P1 to P2 on each of the Q2 units.'},
        {do: 'area', ask: 'Tap the part paid by <b>producers</b>.', corners: [{yaxis: 'B'}, {yaxis: 'E1'}, 'X', 'B'], label: 'P', say: 'Producers receive less than P1 after the tax. That drop, on Q2 units, is their share.'},
        {do: 'choose', ask: 'Who pays more of this tax?', options: ['Consumers', 'Producers'], answer: '{a}', say: '{w}'}]}]},
  K: {cases: [
      {q: 'A tax is meant to cut consumption of a good with very inelastic demand. What is the strongest criticism?', o: ['Quantity falls only a little, so it mostly raises revenue', 'Quantity falls so much that it raises no revenue', 'Producers pay nearly all of it, so prices do not change', 'It makes demand elastic, so firms leave the market'], a: 0, why: 'Inelastic demand means a small fall in quantity and a large tax take.'},
      {q: 'An indirect tax takes a larger share of income from people on low incomes. What is this called?', o: ['A regressive tax', 'A progressive tax', 'A proportional tax', 'A direct tax'], a: 0, why: 'Regressive means the share of income paid falls as income rises.'},
      {q: 'Why is it hard to set a tax that exactly corrects a negative externality?', o: ['The external cost is hard to measure', 'Taxes cannot be put on producers', 'Demand is always inelastic', 'The free market already produces at the optimum'], a: 0, why: 'The right tax equals the marginal external cost at the optimum, and that is hard to value in money.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: '{a}', why: '{why}'}]}
},
{
  id: 'ec-pound', replaces: ["how can a depreciation of the pound cause inflation?"], name: 'The pound falls', subj: 'econ', topic: 'Aggregate demand and supply', start: 'Q',
  why: 'A strong AD/AS chain for Paper 2 because it moves both curves. Inflation is certain, growth is not.',
  Q: [{kind: 'draw', x: 'Real GDP', y: 'Price level', prompt: 'The pound depreciates by 10%.', curves: [{id: 'AD', line: [[8, 88], [78, 14]]}, {id: 'SRAS', line: [[14, 12], [88, 88]]}],
      places: {E1: {meet: ['AD', 'SRAS']}, E2: {meet: ['AD2', 'SRAS']}, E3: {meet: ['AD2', 'SRAS2']}}, show: [{at: 'E1', price: 'P1', quantity: 'Y1'}],
      steps: [
        {do: 'shift', ask: 'Show the effect on demand first.', curve: 'AD', dir: 1, by: 18, say: 'Exports are cheaper abroad and imports are dearer, so net exports rise and AD shifts right.'},
        {do: 'shift', ask: 'Now show the effect on firms’ costs.', curve: 'SRAS', dir: -1, by: 14, say: 'Imported raw materials and energy cost more, so SRAS shifts left.'},
        {do: 'point', ask: 'Tap the new equilibrium.', at: 'E3', price: 'P2', quantity: 'Y2', say: 'Both shifts push the price level up, to P2.'},
        {do: 'choose', ask: 'Which effect can you not be sure of?', options: ['The change in real GDP', 'The change in the price level', 'The direction AD shifts', 'The direction SRAS shifts'], answer: 0, say: 'AD pulls real GDP up and SRAS pulls it down, so it depends on which shift is bigger.'}]}],
  K: {cases: [
      {q: 'The pound falls but the current account gets worse at first. What best explains this?', o: ['Demand for exports and imports is price inelastic in the short run', 'Exports have become dearer for buyers in other countries', 'Imports have become cheaper for UK consumers', 'Demand for exports is price elastic in the short run'], a: 0, why: 'Contracts and habits take time to change, so spending on dearer imports rises first. This is the J curve.'},
      {q: 'The pound falls. Which UK firm is most likely to lose out?', o: ['A bakery that imports wheat and sells only in the UK', 'A whisky maker that exports most of its output', 'A hotel popular with tourists from abroad', 'A UK farm that competes with imported lamb'], a: 0, why: 'Its costs rise but none of its customers are abroad.'},
      {q: 'Which condition must hold for a fall in the pound to improve the current account?', o: ['PED for exports plus PED for imports is more than 1', 'PED for exports plus PED for imports is less than 1', 'YED for imports is negative', 'Exports are greater than imports'], a: 0, why: 'This is the Marshall-Lerner condition, ignoring the minus signs.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: '{a}', why: '{why}'}]}
},
{
  id: 'ec-shifts', replaces: ["name five determinants of consumption.", "name four causes of a leftward shift of sras.", "name six determinants of lras."], name: 'AD, SRAS or LRAS', subj: 'econ', topic: 'Aggregate demand and supply', start: 'Q',
  why: 'Every Paper 2 answer starts by moving the right curve. Getting it wrong loses the whole chain.',
  Q: [{kind: 'sort', prompt: 'Which curve shifts first, and which way?', show: 8, bins: ['AD right', 'AD left', 'SRAS right', 'SRAS left', 'LRAS right', 'LRAS left'], items: [
      {text: 'Income tax is cut', bin: 0}, {text: 'Consumer confidence rises', bin: 0}, {text: 'Bank Rate is cut', bin: 0}, {text: 'The government spends more on public services', bin: 0, why: 'Day-to-day spending is G.'},
      {text: 'House prices fall sharply', bin: 1, why: 'A negative wealth effect cuts consumption.'}, {text: 'Incomes in the EU fall', bin: 1, why: 'UK exports fall.'}, {text: 'Benefits are cut', bin: 1},
      {text: 'World oil prices fall', bin: 2}, {text: 'VAT is cut', bin: 2, why: 'Indirect taxes are a cost to firms, so AQA treats this as SRAS.'},
      {text: 'Employers’ National Insurance rises', bin: 3}, {text: 'World gas prices rise', bin: 3}, {text: 'Wages rise faster than productivity', bin: 3},
      {text: 'A new generation of workers is better educated', bin: 4}, {text: 'More people join the workforce through migration', bin: 4}, {text: 'New technology raises productivity', bin: 4},
      {text: 'Many workers retire early', bin: 5}, {text: 'A war destroys factories and roads', bin: 5}]}]
},
{
  id: 'ec-xed', replaces: ["xed of good a for good b = {{c1::% change in quantity demanded of a}} ÷ {{c2::% change in the price of b}}"], name: 'Cross elasticity of demand', subj: 'econ', topic: 'Elasticity', start: 'Q',
  why: 'Tested in multiple choice and in short calculations. The sign tells you the relationship and the size tells you how close it is.',
  Q: {cases: [
      {q: 'The price of tea rises from £2.50 to £3.00. Weekly sales of coffee rise from 4000 to 4400.', ans: 0.5, near: [{v: 2, note: 'Upside down: the change in quantity goes on top.'}, {v: -0.5, note: 'Both went up, so it is positive.'}], w: '%ΔQ of coffee = 400 ÷ 4000 = +10%\n%ΔP of tea = 0.50 ÷ 2.50 = +20%\nXED = 10 ÷ 20 = +0.5', r: 0, y: 'The sign is positive: when tea gets dearer, people switch to coffee.'},
      {q: 'The price of games consoles falls from £400 to £360. Monthly sales of games rise from 5000 to 6250.', ans: -2.5, near: [{v: 2.5, note: 'One fell and one rose, so it is negative.'}, {v: -0.4, note: 'Upside down: the change in quantity goes on top.'}], w: '%ΔQ of games = 1250 ÷ 5000 = +25%\n%ΔP of consoles = −40 ÷ 400 = −10%\nXED = 25 ÷ −10 = −2.5', r: 1, y: 'The sign is negative: cheaper consoles mean more games are sold with them.'},
      {q: 'The price of train tickets rises from £20 to £23. Daily coach journeys rise from 800 to 896.', ans: 0.8, near: [{v: 1.25, note: 'Upside down: the change in quantity goes on top.'}, {v: -0.8, note: 'Both went up, so it is positive.'}], w: '%ΔQ of coach journeys = 96 ÷ 800 = +12%\n%ΔP of train tickets = 3 ÷ 20 = +15%\nXED = 12 ÷ 15 = +0.8', r: 0, y: 'The sign is positive: some people switch from trains to coaches.'}],
    parts: [{kind: 'num', prompt: '{q} Calculate the cross elasticity of demand.', label: 'XED =', answer: '{ans}', tol: 0.004, near: '{near}', model: '{w}'},
      {kind: 'pick', prompt: 'What does this tell you about the two goods?', options: ['They are substitutes', 'They are complements', 'They are unrelated', 'One is an inferior good'], answer: '{r}', why: '{y}'}]},
  K: {cases: [
      {q: 'The XED of butter with respect to the price of margarine is +0.6. Weekly butter sales are 2000 tubs. The price of margarine rises by 15%.', ans: 2180, near: [{v: 180, note: 'That is the change. Add it to 2000.'}, {v: 1820, note: 'The XED is positive, so butter sales rise.'}, {v: 2300, note: 'Multiply 15% by the XED first.'}], w: '%ΔQ = 0.6 × 15 = +9%\n2000 × 1.09 = 2180'},
      {q: 'The XED of printer ink with respect to the price of printers is −1.2. Monthly ink sales are 500 packs. The price of printers falls by 10%.', ans: 560, near: [{v: 440, note: 'Printers got cheaper, so ink sales rise.'}, {v: 60, note: 'That is the change. Add it to 500.'}], w: '%ΔQ = −1.2 × −10 = +12%\n500 × 1.12 = 560'},
      {q: 'The XED of car hire with respect to the price of flights is −0.5. Daily car hires are 1200. The price of flights rises by 20%.', ans: 1080, near: [{v: 1320, note: 'The XED is negative and the price rose, so car hires fall.'}, {v: 120, note: 'That is the change. Take it from 1200.'}], w: '%ΔQ = −0.5 × 20 = −10%\n1200 × 0.90 = 1080'}],
    parts: [{kind: 'num', prompt: '{q} Calculate the new quantity sold.', label: 'New quantity =', answer: '{ans}', tol: 0.5, near: '{near}', model: '{w}'}]}
},
{
  id: 'ec-minwage', name: 'Will a minimum wage cost jobs?', subj: 'econ', topic: 'The labour market', start: 'Q',
  why: 'Evaluation marks come from saying what the answer depends on, then using it on the market in the question.',
  Q: [{kind: 'type', prompt: 'The national minimum wage rises. State three things that decide how many jobs are lost.', need: 3, points: [
      {text: 'The wage elasticity of demand for labour', ways: [[['elastic*', 'inelastic*', 'elasticity']]]},
      {text: 'How far it is set above the market wage', ways: [[['above', 'level', 'how high', 'how much', 'size', 'how far', 'how large', 'how big'], ['equilibrium', 'market', 'current', 'set', 'rise*', 'increase*', 'wage']]]},
      {text: 'Whether employers have monopsony power', ways: [[['monopson*']]]},
      {text: 'Whether productivity rises', ways: [[['productiv*', 'motivat*', 'mrp', 'efficien*']]]},
      {text: 'Whether firms can pass the cost on in higher prices', ways: [[['pass*', 'higher prices', 'raise prices', 'consumers', 'profit*', 'ped']]]},
      {text: 'How easily workers can be replaced by machines', ways: [[['capital', 'machine*', 'automat*', 'replac*', 'substitut*']]]}],
      model: 'The wage elasticity of demand for labour, how far the minimum is set above the market wage, and whether employers have monopsony power.'}],
  K: {cases: [
      {q: 'Care homes cannot easily replace care workers with machines, and most of their costs are fixed by safe staffing rules. A minimum wage rises. What is most likely?', o: ['Few jobs are lost, because demand for labour is wage inelastic', 'Many jobs are lost, because demand for labour is wage elastic', 'Employment rises, because supply is wage elastic', 'Wages fall, because there is excess supply'], a: 0, why: 'Workers who are hard to replace have inelastic demand, so employment falls little.'},
      {q: 'Supermarkets can swap checkout staff for self-service tills. A minimum wage rises well above the market wage. What is most likely?', o: ['Many jobs are lost, because demand for labour is wage elastic', 'Few jobs are lost, because demand for labour is wage inelastic', 'No jobs are lost, because the minimum wage is below equilibrium', 'Employment rises, because MRP falls'], a: 0, why: 'Easy replacement by capital makes demand elastic, so employment falls more.'},
      {q: 'In one town a single food factory employs most low paid workers and pays them less than their MRP. A minimum wage rises a little above what it pays. What is most likely?', o: ['Employment rises, because the factory is a monopsonist', 'Many jobs are lost, because demand is wage elastic', 'Employment falls, because supply shifts left', 'Nothing changes, because the wage is set by MRP'], a: 0, why: 'A monopsonist holds pay down by hiring fewer. A wage floor removes that reason, so it can hire more.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: '{a}', why: '{why}'}]}
},
{
  id: 'ec-bankrate', replaces: ["how does a rise in bank rate work through the exchange rate?"], name: 'Bank Rate, the pound and AD', subj: 'econ', topic: 'Aggregate demand and supply', start: 'J',
  why: 'The exchange rate route is easy to leave out of a monetary policy answer, and it adds a second chain.',
  J: {cases: [
      {ev: 'The Bank of England raises Bank Rate.', s: ['UK interest rates are higher than abroad', 'Hot money flows into UK banks', 'Demand for pounds rises and the pound appreciates', 'Exports become dearer and imports cheaper', 'Net exports fall', 'AD shifts left']},
      {ev: 'The Bank of England cuts Bank Rate.', s: ['UK interest rates are lower than abroad', 'Hot money flows out of UK banks', 'Supply of pounds rises and the pound depreciates', 'Exports become cheaper and imports dearer', 'Net exports rise', 'AD shifts right']}],
    parts: [{kind: 'order', prompt: '{ev} Put the exchange rate chain in order.', steps: '{s}'}]},
  Q: [{kind: 'type', prompt: 'Explain how a rise in Bank Rate reduces AD through the exchange rate. [4]', points: [
      {text: 'Hot money flows into the UK', ways: [[['hot money', 'inflow*', 'flows into', 'flow into', 'saver*', 'investors', 'foreign money', 'capital flow*']]]},
      {text: 'Demand for the pound rises, so it appreciates', ways: [[['appreciat*', 'pound rises', 'stronger', 'strengthen*', 'pound increases', 'pound goes up']]]},
      {text: 'Exports become dearer and imports cheaper', ways: [[['export*'], ['expensive', 'dearer', 'price*', 'less competitive', 'uncompetitive', 'cost more']], [['import*'], ['cheap*']]]},
      {text: 'Net exports fall, so AD shifts left', ways: [[['net export*', 'x - m', 'x-m', 'trade balance', 'exports fall', 'exports decrease', 'fewer exports', 'less exports'], ['fall*', 'decreas*', 'left', 'less', 'fewer', 'lower', 'reduc*', 'worsen*']], [['ad'], ['left', 'inward*', 'falls']]]}],
      model: 'Higher UK interest rates attract hot money. Demand for the pound rises, so it appreciates. Exports become dearer abroad and imports cheaper. Net exports fall, so AD shifts left.'}],
  K: {cases: [
      {q: 'Bank Rate rises, but the pound does not appreciate. What best explains this?', o: ['Other central banks raised their rates by the same amount', 'Hot money flowed into UK banks to earn more interest', 'UK exports became dearer for buyers abroad', 'Demand for pounds rose faster than the supply of pounds'], a: 0, why: 'Hot money follows the gap between UK rates and rates abroad, and the gap did not change.'},
      {q: 'The pound appreciates. How does this reduce <b>cost-push</b> inflation?', o: ['Imported raw materials cost less, so SRAS shifts right', 'Net exports fall, so AD shifts left', 'Consumers save more, so AD shifts left', 'Exports become cheaper, so SRAS shifts left'], a: 0, why: 'Cheaper imported inputs cut firms’ costs. The fall in net exports works on demand-pull inflation.'}],
    parts: [{kind: 'pick', prompt: '{q}', options: '{o}', answer: '{a}', why: '{why}'}]}
}
);
// Ten Maths cards: the facts and traps a question depends on, not the working.
CARDS.push(
{
  id: 'ma-greatest', name: 'Greatest and least of a trig model', subj: 'maths', topic: 'Harmonic form and trig models', start: 'Q',
  why: 'The last part of most harmonic form questions. It is one mark and one fact: sine and cosine only go from −1 to 1.',
  J: [{kind: 'pick', prompt: '$H = 8 - 3\\sin(0.5t)$. What makes $H$ as large as possible?', options: ['$\\sin(0.5t) = -1$', '$\\sin(0.5t) = 1$', '$\\sin(0.5t) = 0$', '$t = 0$'], answer: 0, why: 'You are taking 3 lots of sine away, so you want sine at its lowest, which is $-1$.'}],
  Q: {cases: [
      {q: 'greatest value of $8 - 3\\sin(0.5t)$', a: 11, n: [{v: 5, note: 'That is the least value. Sine is $-1$ for the greatest.'}, {v: 8, note: 'Sine can be $-1$, not just 0.'}]},
      {q: 'least value of $6 - 4\\cos 2t$', a: 2, n: [{v: 10, note: 'That is the greatest value.'}]},
      {q: 'greatest value of $12 - 5\\cos(3t + 0.4)$', a: 17, n: [{v: 7, note: 'That is the least value. Cosine is $-1$ for the greatest.'}]},
      {q: 'least value of $9 + 2\\sin(t - 1.2)$', a: 7, n: [{v: 11, note: 'That is the greatest value.'}, {v: 9, note: 'Sine can be $-1$, not just 0.'}]}],
    parts: [{kind: 'num', prompt: 'State the {q}.', label: '', answer: '{a}', tol: 0.001, near: '{n}'}]},
  K: {cases: [
      {q: 'greatest value of $\\dfrac{20}{7 - 3\\sin\\theta}$', a: 5, n: [{v: 2, note: 'That is the least value. For the greatest you want the smallest denominator.'}], m: 'The fraction is greatest when the denominator is smallest: $7 - 3 = 4$, and $20 \\div 4 = 5$.'},
      {q: 'least value of $\\dfrac{18}{4 + 2\\cos\\theta}$', a: 3, n: [{v: 9, note: 'That is the greatest value. For the least you want the largest denominator.'}], m: 'The fraction is least when the denominator is largest: $4 + 2 = 6$, and $18 \\div 6 = 3$.'},
      {q: 'greatest value of $(5\\sin\\theta - 2)^2$', a: 49, n: [{v: 9, note: 'Try the other end: $5(-1) - 2 = -7$, and squaring makes it 49.'}], m: '$5\\sin\\theta - 2$ goes from $-7$ to $3$. Squared, the greatest is $(-7)^2 = 49$.'},
      {q: 'least value of $(3\\cos\\theta + 1)^2$', a: 0, n: [{v: 4, note: 'The bracket goes from $-2$ to 4, so it passes through 0.'}, {v: 16, note: 'That is the greatest value.'}], m: '$3\\cos\\theta + 1$ goes from $-2$ to $4$, so it can equal $0$. A square is never less than 0.'}],
    parts: [{kind: 'num', prompt: 'State the {q}.', label: '', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]}
},
{
  id: 'ma-cos2a', replaces: ["cos 2a in cos only"], name: 'The three forms of cos 2A', subj: 'maths', topic: 'Double angle formulae', start: 'J',
  why: 'Not in the booklet as three forms. Choosing the form that leaves one trig function is usually the first mark.',
  J: [{kind: 'multi', prompt: 'Tap the three expressions equal to $\\cos 2A$.', need: 3, options: ['$\\cos^2 A - \\sin^2 A$', '$2\\cos^2 A - 1$', '$1 - 2\\sin^2 A$', '$2\\cos A$', '$2\\sin^2 A - 1$', '$1 - 2\\cos^2 A$'], answers: [0, 1, 2]}],
  Q: {cases: [
      {q: '$\\cos 2x + 3\\sin x = 2$', o: ['$1 - 2\\sin^2 x$', '$2\\cos^2 x - 1$', '$\\cos^2 x - \\sin^2 x$', '$2\\cos x$'], y: 'The other term is $\\sin x$, so use the form with only sine and get a quadratic in $\\sin x$.'},
      {q: '$\\cos 2x = 5\\cos x + 2$', o: ['$2\\cos^2 x - 1$', '$1 - 2\\sin^2 x$', '$\\cos^2 x - \\sin^2 x$', '$2\\cos x$'], y: 'The other term is $\\cos x$, so use the form with only cosine and get a quadratic in $\\cos x$.'},
      {q: '$\\dfrac{\\cos 2x}{\\cos x + \\sin x} = \\dfrac12$', o: ['$\\cos^2 x - \\sin^2 x$', '$2\\cos^2 x - 1$', '$1 - 2\\sin^2 x$', '$2\\cos x$'], y: 'This form factorises as a difference of two squares, and $\\cos x + \\sin x$ cancels.'}],
    parts: [{kind: 'pick', prompt: 'You need to solve {q}. What do you replace $\\cos 2x$ with?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '$\\cos A = \\frac35$', a: -0.28, t: '−7/25', n: [{v: 1.2, note: 'That is $2\\cos A$. Cosine can never be more than 1.'}, {v: 0.28, note: 'Check the sign: $2 \\times \\frac{9}{25} - 1$ is negative.'}], m: '$2\\left(\\frac35\\right)^2 - 1 = \\frac{18}{25} - 1 = -\\frac{7}{25}$'},
      {q: '$\\sin A = \\frac14$', a: 0.875, t: '7/8', n: [{v: 0.5, note: 'That is $2\\sin A$. Use $1 - 2\\sin^2 A$.'}, {v: -0.875, note: 'With sine it is $1 - 2\\sin^2 A$, the other way round.'}], m: '$1 - 2\\left(\\frac14\\right)^2 = 1 - \\frac18 = \\frac78$'},
      {q: '$\\sin A = \\frac45$', a: -0.28, t: '−7/25', n: [{v: 0.28, note: 'With sine it is $1 - 2\\sin^2 A$, the other way round.'}, {v: 1.6, note: 'That is $2\\sin A$. Use $1 - 2\\sin^2 A$.'}], m: '$1 - 2\\left(\\frac45\\right)^2 = 1 - \\frac{32}{25} = -\\frac{7}{25}$'}],
    parts: [{kind: 'num', prompt: 'Given that {q}, find the exact value of $\\cos 2A$. A fraction or a decimal is fine.', label: '$\\cos 2A =$', answer: '{a}', answerText: '{t}', tol: 0.0005, near: '{n}', model: '{m}'}]}
},
{
  id: 'ma-modulus', replaces: ["solve |f(x)| = g(x)"], name: 'Checking modulus solutions', subj: 'maths', topic: 'The modulus function', start: 'Q',
  why: 'Modulus equations give one false solution on purpose, and keeping it loses the last mark.',
  J: [{kind: 'pick', prompt: 'You solve $|2x - 3| = 5x - 10$ using both branches and get two values of $x$. What must you do next?', options: ['Put each value back in the original equation and reject any that fail', 'Give both values as the answer', 'Keep only the positive value', 'Keep only the value from the positive branch'], answer: 0, why: 'Each branch is only true for some $x$. A value from the wrong side does not satisfy the original equation.'}],
  Q: {cases: [
      {q: '$30 - 6x = 5|x - 2| + 4$', o: ['$x = \\frac{36}{11}$', '$x = 16$'], a: [0], n: 1, y: 'At $x = 16$ the left side is $-66$, but the right side can never be less than 4.'},
      {q: '$|2x - 3| = 5x - 10$', o: ['$x = \\frac73$', '$x = \\frac{13}{7}$'], a: [0], n: 1, y: 'At $x = \\frac{13}{7}$ the right side is $-\\frac57$, and a modulus is never negative.'},
      {q: '$|x - 4| = 2x + 1$', o: ['$x = 1$', '$x = -5$'], a: [0], n: 1, y: 'At $x = -5$ the right side is $-9$, and a modulus is never negative.'},
      {q: '$|2x - 5| = x + 1$', o: ['$x = 6$', '$x = \\frac43$'], a: [0, 1], n: 2, y: 'Both work this time: $7 = 7$ and $\\frac73 = \\frac73$. You still have to check.'}],
    parts: [{kind: 'multi', prompt: 'Solving {q} gives the two values below. Tap every value that is a solution.', options: '{o}', answers: '{a}', need: '{n}', why: '{y}'}]},
  K: {cases: [
      {q: '$|2x - 6| + 5 = k$', o: ['$k < 5$', '$k < 0$', '$k < 3$', '$k > 5$'], y: 'The least value of the left side is 5, at the vertex. Below that there is nothing to meet.'},
      {q: '$12 - 3|x + 1| = k$', o: ['$k > 12$', '$k < 12$', '$k > 0$', '$k < -1$'], y: 'The graph is upside down with its vertex at $(-1, 12)$, so it never goes above 12.'},
      {q: '$4|x - 7| - 2 = k$', o: ['$k < -2$', '$k < 0$', '$k > -2$', '$k < 7$'], y: 'The vertex is at $(7, -2)$, so the left side is never below $-2$.'}],
    parts: [{kind: 'pick', prompt: 'For which values of $k$ does {q} have no solutions?', options: '{o}', answer: 0, why: '{y}'}]}
},
{
  id: 'ma-substitution', replaces: ["definite integral by substitution: what changes with u"], name: 'What changes in a substitution', subj: 'maths', topic: 'Integration by substitution', start: 'Q',
  why: 'Forgetting the limits or the $dx$ loses marks even when the integration is right.',
  Q: [{kind: 'type', prompt: 'You use a substitution $u = g(x)$ on a definite integral. State the three things you must change.', points: [
      {text: 'The limits, from x values to u values', ways: [[['limit*', 'bound*']]]},
      {text: 'dx, replaced using du/dx', ways: [[['dx', 'du', 'du dx']]]},
      {text: 'Every x in the integrand, written in terms of u', ways: [[["x's", 'xs', 'every x', 'all x', 'all the x', 'x terms', 'terms of u', 'into u', 'inside']], [['integrand', 'function', 'expression'], ['every', 'all', 'rest', 'whole', 'replace*', 'rewrit*', 'convert*']]]}],
      model: 'The limits, $dx$, and every $x$ in the integrand.'}],
  K: {cases: [
      {q: '$\\displaystyle\\int_0^4 \\dfrac{x}{\\sqrt{2x+1}}\\,dx$ with $u = 2x + 1$', lo: 1, hi: 9, d: ['$\\frac12\\,du$', '$2\\,du$', '$du$', '$\\frac{1}{x}\\,du$'], y: '$\\frac{du}{dx} = 2$, so $dx = \\frac12\\,du$. At $x = 0$, $u = 1$ and at $x = 4$, $u = 9$.'},
      {q: '$\\displaystyle\\int_1^3 x(x^2 + 1)^4\\,dx$ with $u = x^2 + 1$', lo: 2, hi: 10, d: ['$\\frac{1}{2x}\\,du$', '$2x\\,du$', '$\\frac12\\,du$', '$du$'], y: '$\\frac{du}{dx} = 2x$, so $dx = \\frac{1}{2x}\\,du$ and the $x$ cancels. At $x = 1$, $u = 2$ and at $x = 3$, $u = 10$.'},
      {q: '$\\displaystyle\\int_4^{25} \\dfrac{1}{x + \\sqrt x}\\,dx$ with $u = \\sqrt x$', lo: 2, hi: 5, d: ['$2u\\,du$', '$\\frac{1}{2u}\\,du$', '$u^2\\,du$', '$2\\,du$'], y: '$x = u^2$, so $dx = 2u\\,du$. At $x = 4$, $u = 2$ and at $x = 25$, $u = 5$.'}],
    parts: [{kind: 'num', prompt: 'You find {q}.', label: 'New lower limit', answer: '{lo}', tol: 0}, {kind: 'num', label: 'New upper limit', answer: '{hi}', tol: 0}, {kind: 'pick', prompt: 'What replaces $dx$?', options: '{d}', answer: 0, why: '{y}'}]}
},
{
  id: 'ma-trapezium', replaces: ["trapezium rule on a convex curve"], name: 'Trapezium rule: strips and over or under', subj: 'maths', topic: 'The trapezium rule', start: 'Q',
  why: 'The formula is in the booklet. The width and the over or underestimate explanation are not.',
  Q: {cases: [
      {q: '7 ordinates from $x = 1$ to $x = 4$', a: 0.5, n: [{v: 0.4286, note: '7 ordinates make 6 strips, not 7.'}, {v: 0.43, note: '7 ordinates make 6 strips, not 7.'}], m: '7 ordinates make 6 strips, and $(4 - 1) \\div 6 = 0.5$.'},
      {q: '5 ordinates from $x = 2$ to $x = 4$', a: 0.5, n: [{v: 0.4, note: '5 ordinates make 4 strips, not 5.'}], m: '5 ordinates make 4 strips, and $(4 - 2) \\div 4 = 0.5$.'},
      {q: '6 strips from $x = 0$ to $x = 1.5$', a: 0.25, n: [{v: 0.3, note: 'It says 6 strips, so divide by 6.'}], m: 'It says strips this time, so $1.5 \\div 6 = 0.25$.'},
      {q: '4 values of $y$ in a table from $x = 1$ to $x = 2.2$', a: 0.4, n: [{v: 0.3, note: '4 values of $y$ make 3 strips, not 4.'}], m: '4 values of $y$ make 3 strips, and $1.2 \\div 3 = 0.4$.'}],
    parts: [{kind: 'num', prompt: 'The trapezium rule is used with {q}. State the strip width $h$.', label: '$h =$', answer: '{a}', tol: 0.001, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '$\\dfrac{d^2y}{dx^2} > 0$ for $1 \\le x \\le 4$', o: ['Overestimate, because the curve is convex so the trapezia lie above it', 'Underestimate, because the curve is convex so the trapezia lie below it', 'Overestimate, because the curve is increasing', 'Underestimate, because the curve is increasing'], y: 'Convex bends upwards, so each straight top sits above the curve. Increasing or decreasing makes no difference.'},
      {q: '$\\dfrac{d^2y}{dx^2} < 0$ for $0 \\le x \\le 2$', o: ['Underestimate, because the curve is concave so the trapezia lie below it', 'Overestimate, because the curve is concave so the trapezia lie above it', 'Underestimate, because the curve is decreasing', 'Overestimate, because the curve is increasing'], y: 'Concave bends downwards, so each straight top sits below the curve.'},
      {q: '$y = \\ln x$ for $1 \\le x \\le 5$', o: ['Underestimate, because the curve is concave so the trapezia lie below it', 'Overestimate, because the curve is convex so the trapezia lie above it', 'Overestimate, because the curve is increasing', 'Underestimate, because $\\ln x$ is positive'], y: '$\\frac{d^2y}{dx^2} = -\\frac{1}{x^2}$, which is negative, so the curve is concave.'}],
    parts: [{kind: 'pick', prompt: 'A curve has {q}. Is the trapezium rule estimate too big or too small, and why?', options: '{o}', answer: 0, why: '{y}'}]}
},
{
  id: 'ma-second', replaces: ["sin x = k with principal value α: the second solution in 0 <= x < 2π", "cos x = k with principal value α: the second solution in 0 <= x < 2π"], name: 'The second trig solution', subj: 'maths', topic: 'Solving trig equations', start: 'Q',
  why: 'Your calculator gives one answer. Finding the other one is a separate mark every time.',
  J: [{kind: 'tiles', prompt: 'Your calculator gives $\\theta$. Where is the other solution between $0$ and $360^\\circ$, if $\\theta$ is acute?', slots: ['$\\sin$', '$\\cos$', '$\\tan$'], tiles: ['$180^\\circ - \\theta$', '$360^\\circ - \\theta$', '$180^\\circ + \\theta$', '$90^\\circ - \\theta$'], answer: [0, 1, 2]}],
  Q: {cases: [
      {q: '$\\sin x = 0.3$', p: '17.5', a: 162.5, n: [{v: 342.5, note: 'That is the cosine rule. For sine use $180 - x$.'}, {v: 197.5, note: 'That is the tangent rule. For sine use $180 - x$.'}], m: '$180 - 17.5 = 162.5$'},
      {q: '$\\cos x = -0.4$', p: '113.6', a: 246.4, n: [{v: 66.4, note: 'That is the sine rule. For cosine use $360 - x$.'}, {v: 293.6, note: 'That is the tangent rule. For cosine use $360 - x$.'}], m: '$360 - 113.6 = 246.4$'},
      {q: '$\\tan x = 2.5$', p: '68.2', a: 248.2, n: [{v: 111.8, note: 'That is the sine rule. Tangent repeats every $180^\\circ$, so add 180.'}, {v: 291.8, note: 'That is the cosine rule. Tangent repeats every $180^\\circ$, so add 180.'}], m: '$180 + 68.2 = 248.2$'}],
    parts: [{kind: 'num', prompt: 'A calculator gives $x = {p}^\\circ$ for {q}. Find the other solution for $0 \\le x \\lt 360^\\circ$.', label: '$x =$', unit: '°', answer: '{a}', tol: 0.05, near: '{n}', model: '{m}'}]},
  K: {cases: [
      {q: '$\\sin x = -0.6$', p: '-36.9', a: 216.9, b: 323.1, m: '$180 - (-36.9) = 216.9$ and $360 + (-36.9) = 323.1$'},
      {q: '$\\tan x = -2$', p: '-63.4', a: 116.6, b: 296.6, m: '$-63.4 + 180 = 116.6$, then add 180 again to get $296.6$'},
      {q: '$\\sin x = -0.25$', p: '-14.5', a: 194.5, b: 345.5, m: '$180 - (-14.5) = 194.5$ and $360 + (-14.5) = 345.5$'}],
    parts: [{kind: 'num', prompt: 'A calculator gives $x = {p}^\\circ$ for {q}, which is out of range. Find both solutions for $0 \\le x \\lt 360^\\circ$.', label: 'Smaller', unit: '°', answer: '{a}', tol: 0.05}, {kind: 'num', label: 'Larger', unit: '°', answer: '{b}', tol: 0.05, model: '{m}'}]}
},
{
  id: 'ma-inverse', replaces: ["domain of f^-1"], name: 'An inverse needs its domain', subj: 'maths', topic: 'Composite and inverse functions', start: 'J',
  why: 'When a question says find $f^{-1}$ and there is a mark left over, it is for the domain.',
  J: [{kind: 'pick', prompt: 'You have found $f^{-1}(x)$ and the question says “state its domain”. Where does the domain of $f^{-1}$ come from?', options: ['The range of $f$', 'The domain of $f$', 'All real numbers', 'The range of $f^{-1}$'], answer: 0, why: 'The inverse takes the outputs of $f$ as its inputs.'}],
  K: {cases: [
      {q: '$f(x) = (x - 3)^2 + 2,\\ x \\ge 3$', o: ['$x \\ge 2$', '$x \\ge 3$', '$x \\in \\mathbb{R}$', '$x \\ge 0$'], y: 'The least value of $f$ is 2, at $x = 3$, so the range is $f(x) \\ge 2$.'},
      {q: '$f(x) = e^{2x} - 5,\\ x \\in \\mathbb{R}$', o: ['$x > -5$', '$x > 0$', '$x \\in \\mathbb{R}$', '$x \\ge -5$'], y: '$e^{2x}$ is always more than 0 and never equals it, so $f(x) > -5$.'},
      {q: '$f(x) = 4 - \\sqrt{x},\\ x \\ge 0$', o: ['$x \\le 4$', '$x \\ge 0$', '$x \\ge 4$', '$x \\in \\mathbb{R}$'], y: '$\\sqrt x$ is at least 0 and is taken away, so $f(x) \\le 4$.'},
      {q: '$f(x) = \\dfrac{3x + 1}{x - 2},\\ x > 2$', o: ['$x > 3$', '$x > 2$', '$x \\ne 3$', '$x > 0$'], y: '$f(x) = 3 + \\frac{7}{x - 2}$, and the fraction is always positive when $x > 2$, so $f(x) > 3$.'}],
    parts: [{kind: 'pick', prompt: '{q}. State the domain of $f^{-1}$.', options: '{o}', answer: 0, why: '{y}'}]}
},
{
  id: 'ma-root', replaces: ["f is continuous on [a, b] and f(a), f(b) have opposite signs"], name: 'Showing a root lies in an interval', subj: 'maths', topic: 'Locating roots', start: 'Q',
  why: 'A 2 mark question on most papers. Leaving out the word continuous loses the second mark.',
  Q: {cases: [{a: '1.4', b: '1.5', u: '−0.23', v: '0.11'}, {a: '2.1', b: '2.2', u: '0.37', v: '−0.08'}, {a: '0.6', b: '0.7', u: '−0.052', v: '0.194'}],
    parts: [{kind: 'type', prompt: '$f({a}) = {u}$ and $f({b}) = {v}$. Complete the argument that $f(x) = 0$ has a root between ${a}$ and ${b}$.', points: [
      {text: 'There is a change of sign', ways: [[['change of sign', 'sign change', 'changes sign', 'change in sign', 'signs change', 'opposite signs', 'different signs']], [['negative'], ['positive']], [['positive'], ['negative']]]},
      {text: 'f(x) is continuous on the interval', ways: [[['continuous', 'continuity']]]},
      {text: 'So there is a root in the interval', ways: [[['so', 'therefore', 'hence', 'thus', 'must', 'there is', 'lies', 'exists', 'at least one'], ['root', 'solution']]]}],
      model: 'There is a change of sign and $f(x)$ is continuous on the interval, so there is a root between ${a}$ and ${b}$.'}]},
  K: {cases: [
      {q: '$f(x) = \\dfrac{1}{x - 2}$, with $f(1.5) = -2$ and $f(2.5) = 2$', o: ['$f$ is not continuous at $x = 2$', 'There is no change of sign in the interval', 'The interval is too wide to use', 'There are two roots in the interval'], y: 'There is an asymptote at $x = 2$, so the curve jumps from negative to positive without crossing the axis.'},
      {q: '$f(x) = \\tan x$ in radians, with $f(1.5) = 14.1$ and $f(1.6) = -34.2$', o: ['$f$ is not continuous at $x = \\frac{\\pi}{2}$', 'There is no change of sign in the interval', '$\\tan x$ has no roots for any value of $x$', 'The two values are too far apart'], y: '$\\frac{\\pi}{2} \\approx 1.571$ is an asymptote inside the interval.'},
      {q: '$f(x) = (x - 1)(x - 2)$, with $f(0) = 2$ and $f(3) = 2$. A student says there is no root between 0 and 3', o: ['Two roots in the interval leave the sign the same at both ends', '$f$ is not continuous between 0 and 3, so it cannot be used', 'The student is right, because the signs are the same', 'The interval has to start at a root for the method to work'], y: 'The curve crosses the axis twice, at 1 and 2. No change of sign does not prove there is no root.'}],
    parts: [{kind: 'pick', prompt: '{q}. Why does the change of sign method fail here?', options: '{o}', answer: 0, why: '{y}'}]}
},
{
  id: 'ma-rewrite', replaces: ["∫ tan^2 x dx"], name: 'Rewrite it before you integrate', subj: 'maths', topic: 'Integrating trig functions', start: 'Q',
  why: 'The first mark is for the identity. These cannot be integrated until you change them.',
  Q: {cases: [
      {q: '\\cos^3 x', o: ['$\\cos x\\,(1 - \\sin^2 x)$', '$\\frac12(1 + \\cos 2x)$', '$\\frac{\\cos^4 x}{4}$', '$1 - \\sin^3 x$'], y: 'Odd power: split one off and turn the rest into sine. The $\\cos x$ is then the derivative of $\\sin x$.'},
      {q: '\\sin^2 x', o: ['$\\frac12(1 - \\cos 2x)$', '$\\frac12(1 + \\cos 2x)$', '$1 - \\cos^2 x$', '$\\frac{\\sin^3 x}{3}$'], y: 'Even power: use $\\cos 2x$. $1 - \\cos^2 x$ is true, but you still have a square to integrate.'},
      {q: '\\tan^2 x', o: ['$\\sec^2 x - 1$', '$\\sec^2 x + 1$', '$\\frac{\\tan^3 x}{3}$', '$1 - \\sec^2 x$'], y: '$\\sec^2 x$ integrates straight to $\\tan x$.'},
      {q: '\\sin^3 x', o: ['$\\sin x\\,(1 - \\cos^2 x)$', '$\\frac12(1 - \\cos 2x)$', '$1 - \\cos^3 x$', '$\\frac{\\sin^4 x}{4}$'], y: 'Odd power: split one off and turn the rest into cosine.'}],
    parts: [{kind: 'pick', prompt: 'You need $\\displaystyle\\int {q}\\,dx$. What do you write first?', options: '{o}', answer: 0, why: '{y}'}]},
  K: {cases: [
      {q: '\\cos^2 3x', o: ['$\\frac12(1 + \\cos 6x)$', '$\\frac12(1 + \\cos 3x)$', '$\\frac12(1 - \\cos 6x)$', '$\\frac12(1 + \\cos 2x)$'], y: 'The angle doubles, so $3x$ becomes $6x$.'},
      {q: '\\sin 2x \\cos 2x', o: ['$\\frac12 \\sin 4x$', '$\\sin 4x$', '$2\\sin 4x$', '$\\frac12\\cos 4x$'], y: '$\\sin 2A = 2\\sin A\\cos A$ with $A = 2x$.'},
      {q: '(1 + \\cos x)^2', o: ['$\\frac32 + 2\\cos x + \\frac12\\cos 2x$', '$1 + \\cos^2 x$', '$\\frac{(1 + \\cos x)^3}{3}$', '$1 + 2\\cos x + \\frac12\\cos 2x$'], y: 'Expand, then use $\\cos^2 x = \\frac12(1 + \\cos 2x)$. The extra $\\frac12$ joins the 1.'}],
    parts: [{kind: 'pick', prompt: 'You need $\\displaystyle\\int {q}\\,dx$. Which form can you integrate directly?', options: '{o}', answer: 0, why: '{y}'}]}
},
{
  id: 'ma-range', replaces: ["to solve sin 2x = k for 0 <= x < 2π, first solve for 2x in"], name: 'Changing the range for 2x', subj: 'maths', topic: 'Solving trig equations', start: 'Q',
  why: 'Change the range before you list the solutions, or you will miss half of them.',
  Q: {cases: [
      {q: '$\\sin 2x = 0.4$ for $0 \\le x \\le 360^\\circ$', t: '2x', a: ['0'], b: ['720']},
      {q: '$\\cos 3x = 0.7$ for $0 \\le x \\le 180^\\circ$', t: '3x', a: ['0'], b: ['540']},
      {q: '$\\tan(2x - 40^\\circ) = 1.5$ for $0 \\le x \\le 180^\\circ$', t: '2x - 40^\\circ', a: ['-40'], b: ['320']},
      {q: '$\\sin(x + 30^\\circ) = 0.2$ for $0 \\le x \\le 360^\\circ$', t: 'x + 30^\\circ', a: ['30'], b: ['390']}],
    parts: [{kind: 'gaps', exact: true, prompt: 'You are solving {q}. Write the range you need for ${t}$.<br><br>[[0]] $\\;\\le\\; {t} \\;\\le\\;$ [[1]]', gaps: ['{a}', '{b}']}]},
  K: {cases: [
      {q: '$\\sin 2x = 0.4$ for $0 \\le x \\lt 360^\\circ$', a: 4, y: '$2x$ covers two full turns, with two solutions in each.', n: [{v: 2, note: 'Those are for one turn. $2x$ goes up to $720^\\circ$.'}]},
      {q: '$\\cos 3x = 0.7$ for $0 \\le x \\lt 360^\\circ$', a: 6, y: '$3x$ covers three full turns, with two solutions in each.', n: [{v: 2, note: 'Those are for one turn. $3x$ goes up to $1080^\\circ$.'}]},
      {q: '$\\tan 2x = 1.5$ for $0 \\le x \\lt 360^\\circ$', a: 4, y: '$2x$ covers $720^\\circ$ and tangent has one solution every $180^\\circ$.', n: [{v: 2, note: 'Those are for one turn. $2x$ goes up to $720^\\circ$.'}]},
      {q: '$\\sin^2 x = 0.25$ for $0 \\le x \\lt 360^\\circ$', a: 4, y: '$\\sin x = 0.5$ or $\\sin x = -0.5$, with two solutions each.', n: [{v: 2, note: 'You need the negative square root as well.'}]}],
    parts: [{kind: 'num', prompt: 'How many solutions does {q} have?', label: 'Solutions:', answer: '{a}', tol: 0, near: '{n}', model: '{y}'}]}
}
);
