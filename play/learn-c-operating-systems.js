// Learn screens for Operating systems: what a card shows the first time it is met, before any question. Nothing here is marked.
Object.assign(LEARN, {
/* ---------- what the kernel manages ---------- */
'cs-kernel-process': {
  lines: ['The <b>operating system</b> is the software that runs the computer itself. Its core is called the <b>kernel</b>.', 'A <b>process</b> is a program that is running. Dozens run at once, but there are only a few processors, so somebody has to be in charge of them.'],
  eg: 'One teacher, thirty students, all wanting help. The kernel is the teacher’s plan for who to see and when.',
  ask: {q: 'You open the same game twice. How many processes is that?', options: ['2', '1', '0'], why: 'One program on the disk, but two copies of it running.'}},
'cs-kernel-memory': {
  lines: ['Every running program needs some <b>main memory</b> (RAM), and there is only so much.', 'The <b>kernel</b>, the core of the operating system, is the landlord. It hands out rooms, and it makes sure nobody walks into someone else’s.'],
  eg: '<pre>RAM\n| kernel | browser | game | free |</pre>',
  ask: {q: 'In a hotel, why does your key open only one door?', options: ['So guests stay out of other rooms', 'So the keys are cheaper to make', 'So the hotel looks full'], why: 'Programs need the same kind of lock.'}},
'cs-kernel-device': {
  lines: ['Printers, keyboards and disks are all built differently. The <b>kernel</b>, the core of the operating system, can’t know every model.', 'So the maker of each device supplies a small program that translates. The device can also call out when it needs something.'],
  eg: 'You speak English and the plumber speaks Polish. A translator sits between you, and the plumber can still shout when there is a leak.',
  ask: {q: 'You swap your printer for one from another maker. What has to change?', options: ['The translator', 'The language you speak', 'Every document you own'], why: 'Your programs stay the same. Only the go-between is new.'}},
'cs-kernel-store': {
  lines: ['<b>Backing store</b> means the disk or SSD, where things stay when the power is off.', 'A disk is millions of small numbered <b>blocks</b>. Something has to remember what is in each one. That is the job of the <b>kernel</b>, the core of the operating system.'],
  eg: '<pre>block   1     2     3     4\nholds   essay essay -     photo</pre>',
  ask: {q: 'A library has no catalogue, only shelves. What is the problem?', options: ['Nobody can find a book', 'The books fall apart', 'There are too few books'], why: 'A disk needs its catalogue too.'}},
'cs-plan-os': {
  lines: ['Without an <b>operating system</b>, a computer is metal that does nothing. It stands between you, your programs and the hardware.', 'For the long question, walk through a normal day: switch on, log in, open something, save it, print it. Each step is a job it did for you.'],
  eg: 'A theatre manager. The audience never sees them, but doors open, lights work and actors get their turn.',
  ask: {q: 'Which of these can a computer do without?', options: ['A spreadsheet', 'An operating system', 'A processor'], why: 'A spreadsheet is something you choose to add.'}},
/* ---------- modes ---------- */
'cs-modes': {
  lines: ['A <b>mode of operation</b> is when, and how, a system deals with its data. There are three.', '<b>Batch</b> saves the work up. <b>Real time transaction</b> deals with each request as it comes. <b>Real time control</b> watches the world and keeps adjusting it.'],
  eg: 'Doing a week’s washing on Sunday. Serving people at a counter. Steering a bike.',
  ask: {q: 'You put your letters by the door and post them all on Friday. Which is that like?', options: ['Batch', 'Real time transaction', 'Real time control'], why: 'They were saved up and done in one go.'}},
'cs-modes-choose': {
  lines: ['To pick a <b>mode of operation</b>, ask what would happen if the work were done tomorrow.', 'Nothing? Save it up. Somebody would be sold the wrong thing? Do each one now. Something would crash or boil over? It has to be watched every moment.'],
  eg: 'School reports can wait for the end of term. A shop till cannot wait. A plane’s autopilot really cannot.',
  ask: {q: 'Which of these could safely wait until tonight?', options: ['Adding up last month’s sales', 'Steering a rocket', 'Selling the last seat'], why: 'Last month is not going to change.'}},
'cs-modes-describe': {
  lines: ['To describe a <b>mode of operation</b>, tell the story of one piece of data: where it comes from, when it is dealt with, and what changes.', 'A <b>master file</b> is the main, lasting set of records. A <b>transaction file</b> is the pile of changes waiting to be made to it.'],
  eg: '<pre>transaction file    master file\nAnn  +5 hours  →    Ann  40 → 45 hours</pre>',
  ask: {q: 'Your phone contacts are like which file?', options: ['A master file', 'A transaction file', 'Neither of them'], why: 'It is the lasting list. A new number to add would be a transaction.'}},
'cs-stock-control': {
  lines: ['A shop has to know what is on its shelves. If its computer hears about each sale the moment it happens, that is <b>real time transaction processing</b>.', 'The numbers live in a <b>master file</b>, one record for each product. Think about what can make a number go up, and what can make it go down.'],
  eg: '<pre>product     in stock   order more at\nred scarf      12            5</pre>',
  ask: {q: 'You have 12 scarves and sell 3. How many are left?', options: ['9', '15', '12'], why: 'The computer does this small sum all day long.'}},
/* ---------- types ---------- */
'cs-embedded-os': {
  lines: ['Some computers are hidden inside other things: a washing machine, a car, a toaster. <b>Embedded</b> means built in.', 'They still need an operating system, but a tiny one. You never see it, never install it and never close it.'],
  eg: 'A lift. It has no desktop and no files, but something inside decides which floor is next.',
  ask: {q: 'Why does a kettle’s computer not need a web browser?', options: ['It never goes on the web', 'It is too hot to run one', 'Browsers are too expensive'], why: 'Anything the machine will never use is left out.'}},
'cs-multitasking': {
  lines: ['One processor can only do one thing at a time. So how can five programs be open? It keeps changing what it works on.', 'Three words sound alike. <b>Multitasking</b> is about one person’s open programs, <b>multiprogramming</b> about never wasting the processor, and <b>multi-user</b> about more than one person.'],
  eg: 'Cooking: you stir the soup, turn to the toast, then go back to the soup. Nothing burns, but you only have two hands.',
  ask: {q: 'You switch from a game to your messages and back. Which word is that?', options: ['Multitasking', 'Multi-user', 'Multimedia'], why: 'One person, with more than one thing open.'}},
'cs-multiprog-how': {
  lines: ['A disk or printer is thousands of times slower than a processor. A program that asks for one has nothing to do for ages.', '<b>Multiprogramming</b> fills those gaps with work from somebody else. For that to work, the other program must already be ready to go.'],
  eg: '<pre>A  ███░░░░░███░░░\nB  ░░░█████░░░███\n   █ running   ░ not running</pre>',
  ask: {q: 'Pasta takes ten minutes to boil. What does a good cook do?', options: ['Make the sauce', 'Watch the pot', 'Go home'], why: 'The gap is used for the next job.'}},
'cs-os-type': {
  lines: ['Operating systems are built for different lives. Some serve one person, some a whole building, some a machine with no person at all.', 'To tell them apart, ask who is using it, and what happens if it is a second late.'],
  eg: 'A family car, a bus and an ambulance all have four wheels. What they are for makes them different.',
  ask: {q: 'For which of these does one second late matter most?', options: ['A car’s brakes', 'A music app', 'A dishwasher'], why: 'At 70 mph a car covers about 30 metres in that second.'}},
/* ---------- the user's side ---------- */
'cs-interfaces': {
  lines: ['A <b>user interface</b> is the part where you and the computer meet. It is how you tell it things and how it answers.', 'In a <b>command line</b> you write what you want. In a <b>graphical</b> one, a <b>GUI</b>, you point at it. Each is best for somebody.'],
  eg: '<pre>&gt; delete old.txt\n\nor drag old.txt into the bin</pre>',
  ask: {q: 'You are in a café abroad and can’t speak the language. Which menu is easier?', options: ['One with pictures', 'One with only words', 'One that is read out'], why: 'You can point. That is the idea of a GUI.'}},
'cs-interface-choice': {
  lines: ['There is no best way to talk to a computer, only a best one for that person in that place.', 'Look at the person in the question. What do they know already? What are their hands and eyes doing? How often will they do this?'],
  eg: 'A cash machine has a few big buttons. Nobody took lessons in it, and people use it in the rain with a bag in one hand.',
  ask: {q: 'You are washing up and want the next song. What would be handy?', options: ['Telling it out loud', 'Typing its name', 'Moving a mouse'], why: 'Your hands are wet, so use something else.'}},
'cs-directories': {
  lines: ['A disk can hold a million files. To find any of them again, the operating system lets you put them in folders, also called <b>directories</b>.', 'A folder can go inside another folder. The very top one, which everything else is in, is the <b>root</b>.'],
  eg: '<pre>C:\\\n├ School\n│  └ essay.docx\n└ Games</pre>',
  ask: {q: 'An address says: UK, London, Baker Street, 221B. How is it ordered?', options: ['Biggest place first', 'Smallest place first', 'In alphabetical order'], why: 'The way to a file is written like this too.'}},
'cs-utilities': {
  lines: ['A <b>utility</b> is a small program that looks after the computer, not your own work. Think of it as the toolbox under the sink.', 'Each tool fixes one kind of trouble. So first work out what the trouble is: too big, lost, infected, slow or changed?'],
  eg: 'You wouldn’t call a plumber about a broken window. The problem picks the person.',
  ask: {q: 'Which of these is most like a utility?', options: ['A vacuum cleaner', 'A sofa', 'A television'], why: 'It keeps the house in order. The others are what the house is for.'}},
'cs-utility-describe': {
  lines: ['A <b>utility program</b> looks after the computer. You will be asked what one does, and naming it is only the start.', 'Say what the program does to the files or the disk, and then what you gain by it.'],
  eg: 'A dishwasher sprays hot water at the plates (what it does), so they are clean for dinner (what you gain).',
  ask: {q: '“It mows the lawn” tells you what a mower does. What is missing?', options: ['What you gain', 'Its name', 'Its price'], why: 'Such as: so the garden is fit to use.'}},
'cs-buffer': {
  lines: ['Computer parts work at wildly different speeds. When a quick one has something for a slow one, one of them would have to stop and stand about.', 'A <b>buffer</b> goes between them, like the tray between a kitchen and the waiters.'],
  eg: 'The cook puts plates on the counter and goes back to the stove. The waiters collect them when they can.',
  ask: {q: 'The counter in the kitchen is full of plates. What must the cook do?', options: ['Stop for a while', 'Cook faster', 'Go home'], why: 'It can only hold so much. It is the same in a computer.'}},
'cs-double-buffer': {
  lines: ['A <b>buffer</b> is a small holding place for data on its way somewhere. With only one, there is a snag: you can’t pour into a jug while you are pouring out of it.', '<b>Double buffering</b> is having a second jug.'],
  eg: 'A water stall with two jugs. One is at the tap and the other is at the table.',
  ask: {q: 'The jug at the table runs dry. What is the quickest thing to do?', options: ['Bring over the other jug', 'Fill it at the tap', 'Close the stall'], why: 'It should be full by now, and the first one can go to the tap.'}},
'cs-spooling': {
  lines: ['One printer, a whole office, everyone pressing Print at once. If pages went straight to it, they would come out mixed up.', '<b>Spooling</b> parks each job somewhere roomy until its turn comes.'],
  eg: 'A dry cleaner’s. You leave your coat with a ticket and walk away. You don’t stand there while it is cleaned.',
  ask: {q: 'You leave your coat at the cleaner’s. What can you do now?', options: ['Get on with your day', 'Stand at the counter', 'Clean it yourself'], why: 'That is the point of leaving it.'}},
'cs-open-source': {
  lines: ['Programmers write <b>source code</b>, which people can read. Most companies keep theirs secret and only sell you the finished program.', '<b>Open source</b> means the code is published for all to use. “It costs nothing” is often ruled out by the question, so think about what else that gives you.'],
  eg: 'A restaurant sells you a cake. A friend gives you the recipe.',
  ask: {q: 'You have the recipe and don’t like nuts. What can you do?', options: ['Leave out the nuts', 'Send the cake back', 'Nothing at all'], why: 'With only the cake, you would be stuck picking them out.'}},
'cs-bespoke': {
  lines: ['A business can have a program made only for it, called <b>bespoke</b>. Or it can buy one that thousands of others use, called <b>off the shelf</b>.', 'What is good about one is what is bad about the other, so you only have half as much to learn.'],
  eg: 'A suit made by a tailor, or a suit from a rail in a shop.',
  ask: {q: 'You need a suit for tomorrow. Where do you go?', options: ['A shop', 'A tailor', 'A fabric maker'], why: 'The tailor will need weeks.'}},
/* ---------- interrupts ---------- */
'cs-interrupt-why': {
  lines: ['A processor is busy with a program. Meanwhile a key is pressed. How does it find out?', 'The keyboard sends it an <b>interrupt</b>. Think what the processor would have to do all day if there were no such thing.'],
  eg: 'An oven with a timer that beeps, and an oven without one.',
  ask: {q: 'Your oven has no timer. How do you keep the cake from burning?', options: ['Keep going back to look', 'Wait for the smell', 'Turn it off at once'], why: 'Tiring, and it stops you doing anything else.'}},
'cs-interrupt-types': {
  lines: ['An <b>interrupt</b> is a call for the processor to stop and look. The question is who is calling.', 'If it is a physical thing, such as a device or a clock, it is a <b>hardware interrupt</b>. If a running program caused it, it is a <b>software interrupt</b>.'],
  eg: 'In a lesson, the fire bell rings, or a student puts a hand up because their sum has gone wrong.',
  ask: {q: 'A plug is pulled out of its socket. Which kind of cause is that?', options: ['Hardware', 'Software', 'Neither'], why: 'It is a physical thing.'}},
'cs-interrupt': {
  lines: ['An <b>interrupt</b> asks the processor to stop and deal with something. But it was halfway through a program, and it has to be able to get back to it.', 'It is holding numbers in its <b>registers</b>, which are tiny stores inside it. The next job will need those same stores.'],
  eg: 'You are halfway through a sum when the phone goes. You jot down where you have got to, take the call, then look at your note.',
  ask: {q: 'You take the call without writing anything down. What happens to your sum?', options: ['You lose your place', 'It finishes itself', 'It gets easier'], why: 'So the note comes first, and the call second.'}},
'cs-interrupt-priority': {
  lines: ['Several <b>interrupts</b>, or calls for the processor, can come at the same moment. It can only answer one at a time.', 'So each has a <b>priority</b>, a number for how much it matters. Ask what would go wrong if this one were left for a second.'],
  eg: 'At a hospital, a cut finger sits in the waiting room when an ambulance pulls up.',
  ask: {q: 'The doorbell rings just as a pan catches fire. Which first?', options: ['The pan', 'The doorbell', 'Whichever is nearer'], why: 'The visitor can stand there for a minute. The fire will not.'}},
'cs-interrupt-nested': {
  lines: ['An <b>interrupt</b> can itself be interrupted. It all comes down to one comparison: is the new one more important than what I am doing right now?', 'If yes, break off. If not, it joins the queue. Then work back down until you are at the job you began with.'],
  eg: '<pre>homework 1, phone 3, smoke alarm 9\n\nup    homework → phone → alarm\nback  alarm → phone → homework</pre>',
  ask: {q: 'You are putting out a fire and the phone rings. What do you do about the phone?', options: ['Leave it until later', 'Answer it at once', 'Unplug it for good'], why: 'It matters less than the fire.'}},
'cs-polling': {
  lines: ['There are two ways to find out if a device needs something. You can keep going round asking, which is <b>polling</b>. Or it can call you, which is an <b>interrupt</b>.', 'Asking is simple, but most of the time the answer is no.'],
  eg: '“Are we there yet? Are we there yet?” Or: “I will tell you when we get there.”',
  ask: {q: '“Are we there yet?” is asked 50 times on a trip. How many were any use?', options: ['1', '50', '25'], why: 'The other 49 were for nothing.'}},
/* ---------- scheduling ---------- */
'cs-cpu-scheduling': {
  lines: ['Many programs want the processor and only one can have it. <b>Scheduling</b> is sharing it out, and the part that does so is the <b>scheduler</b>.', 'Two things to say in the exam: what it is trying to achieve, and then how it goes about it.'],
  eg: 'A park with one tennis court and ten pairs of players. Somebody with a clipboard keeps it full all day.',
  ask: {q: 'The next pair on the list has gone to find a ball. What should the person with the clipboard do?', options: ['Send on another pair', 'Leave the court empty', 'Cancel the day'], why: 'An empty court helps nobody.'}},
'cs-process-states': {
  lines: ['A <b>process</b> is a running program, but it is not really running every moment. At any time it is in one of three <b>states</b>.', 'It has the processor, or it wants the processor, or it could not use the processor even if you gave it one.'],
  eg: 'At the hairdresser’s: in the chair, in the queue, or gone to the cash machine.',
  ask: {q: 'You are next in line, but the chair is taken. Which are you?', options: ['In the queue', 'In the chair', 'At the cash machine'], why: 'You are all set. You only need the chair.'}},
'cs-name-state': {
  lines: ['Each process is <b>running</b>, <b>ready</b> or <b>blocked</b>. To name its state, ask one question: if the processor were free right now, could it use it?', 'If yes, it is ready. If not, because something it needs has not come, it is blocked.'],
  eg: 'A builder standing about with bricks, and a builder standing about with none. They look the same, but only one could start.',
  ask: {q: 'The builder with no bricks gets a delivery. What can they do now?', options: ['Start when there is room', 'Go home for the day', 'Wait for more bricks'], why: 'Nothing is holding them back except their turn.'}},
'cs-time-slice-poll': {
  lines: ['<b>Time slicing</b> stops one program from hogging the processor. <b>Polling</b> finds out whether a slow device is done.', 'Together they answer two questions: whose turn is over, and who has got what they needed?'],
  eg: 'A teacher gives each group five minutes. Every so often, they look over at the group that went to fetch scissors.',
  ask: {q: 'The scissors group is back with its scissors. What should happen?', options: ['It goes back in line', 'It is sent out again', 'It goes home'], why: 'It can use a turn again.'}},
'cs-round-robin': {
  lines: ['The fairest way to share: a short go each, then let the next one in. This is <b>round robin</b>.', 'If you have not finished by the end of your go, you are not thrown out. When you work through one, cross off the time as you use it up.'],
  eg: '<pre>go = 10 ms\nA needs 15    A 10, then 5 left\nB needs 10    B 10, done</pre>',
  ask: {q: 'You need 25 ms and have had one go of 10 ms. How much do you still need?', options: ['15 ms', '25 ms', '10 ms'], why: '25 − 10 = 15.'}},
'cs-sjf': {
  lines: ['Another way to choose who goes next is to pick the quickest one. This is <b>shortest job first</b>.', 'It gets lots of people out of the door fast. To do it, the computer must guess how long each will take, and it is not kind to everyone.'],
  eg: 'You let someone with one carton of milk go in front of your full trolley.',
  ask: {q: 'After the milk, ten more people arrive with one thing each. You let them all in. How do you feel?', options: ['Fed up', 'Delighted', 'The same'], why: 'Your trolley has not moved.'}},
'cs-mlfq': {
  lines: ['Some programs want the processor for a blink, such as a word processor. Others will take all they can get. The computer can’t tell which is which at the start.', 'So it watches how each one behaves, and sorts them as it goes. Learning from behaviour is the <b>feedback</b>.'],
  eg: 'A swimming pool with fast, medium and slow lanes. The lifeguard moves you once they have seen you swim.',
  ask: {q: 'Nobody knows how fast a new swimmer is. How does the lifeguard find out?', options: ['By watching', 'By guessing', 'By asking the pool'], why: 'One length tells them enough.'}},
'cs-starve': {
  lines: ['With <b>priority scheduling</b>, the processor always goes to whoever matters most. It sounds sensible.', 'But look at it from the bottom of the list. Then think what small change would be fair to them, without throwing the idea away.'],
  eg: 'A boss who always opens the most important email first. Yours, about a lost umbrella, is from last March.',
  ask: {q: 'Will the boss get to your umbrella email if ten important ones come every day?', options: ['Probably not', 'Yes, by tonight', 'Yes, it is next'], why: 'There is always something bigger on top.'}},
'cs-high-level-sched': {
  lines: ['On a big computer, hundreds of jobs may be handed in at once. They can’t all fit in memory.', 'So there are two choices to make. Which jobs come in off the street? And of those inside, whose turn is it right now? The first is the <b>high-level</b> choice.'],
  eg: 'A nightclub. The bouncer at the door makes one choice, and the barman makes another.',
  ask: {q: 'Which of the two makes more choices in a night?', options: ['The barman', 'The bouncer', 'Neither of them'], why: 'You come in once, but you go to the bar again and again.'}},
'cs-threading': {
  lines: ['A <b>process</b> is a running program. Sometimes it has two things to do at once, such as play a video and load the next bit.', 'It can split itself into <b>threads</b>. Each does its own job, but they are still one program, living in the same house.'],
  eg: 'One kitchen with one fridge. One person chops and another fries.',
  ask: {q: 'Both cooks need the last egg from that fridge. What could go wrong?', options: ['They both count on it', 'The egg doubles', 'The fridge splits in two'], why: 'Sharing is quick, but it needs some care.'}},
/* ---------- memory ---------- */
'cs-partition-need': {
  lines: ['Main memory is one long row of numbered boxes. If several programs are in it, you need walls between them. Each walled space is a <b>partition</b>.', 'Now you must choose: put the walls up before anyone arrives, or build them round each guest?'],
  eg: 'A car park with painted bays, or a field where each car takes the room it needs.',
  ask: {q: 'A motorbike parks in a painted car bay. What happens to the rest of the bay?', options: ['Nobody else can use it', 'It becomes a new bay', 'It is sold to a van'], why: 'The lines were painted before anyone knew who was coming.'}},
'cs-partitions': {
  lines: ['A <b>partition</b> is a walled space in main memory for one program.', 'With <b>fixed</b> ones, the walls are already up. With <b>dynamic</b> ones, a space is made to measure. Both end up wasting room, but not in the same place.'],
  eg: '<pre>fixed     [A . . .][B B B .]\ndynamic   [A][. .][B B B][. .]\n           dots are wasted</pre>',
  ask: {q: 'You pour a small tin of paint into a big tin. Where is the empty space?', options: ['In the big tin', 'Between the tins', 'There is none'], why: 'It is shut in with the paint.'}},
'cs-mem-fragmentation': {
  lines: ['<b>Fragmentation</b> means memory that is free but no use to anyone. There are two sorts, and only the place is different.', 'Take the words at face value. <b>Internal</b> is about inside. <b>External</b> is about outside. The question is: inside what?'],
  eg: 'A half empty lunchbox. Or a shelf of full lunchboxes with small spaces along it.',
  ask: {q: 'Your suitcase is half empty. Can another passenger use that half?', options: ['No, the case is yours', 'Yes, it is empty', 'Yes, if they ask the pilot'], why: 'It is wasted until you give up the case.'}},
'cs-paging-seg': {
  lines: ['A program doesn’t have to sit in memory in one piece. It can be cut up and the pieces put wherever there is room.', 'So where do you cut? <b>Paging</b> cuts with a ruler. <b>Segmentation</b> cuts where the program has natural joins.'],
  eg: 'A loaf cut into slices, or an orange pulled into its pieces.',
  ask: {q: 'You are told that each piece holds 4 KB. A program is 9 KB. Do two pieces hold it all?', options: ['No', 'Yes', 'Only if it is paused'], why: 'Two hold 8 KB, and there is still a bit over.'}},
'cs-virtual-memory': {
  lines: ['You can open more programs than your <b>RAM</b> (main memory) has room for, and nothing breaks. <b>Virtual memory</b> is the trick.', 'The operating system uses another place that is far bigger, but far slower. A <b>page</b> is one small piece of a program.'],
  eg: 'A small desk and a big cupboard. Only the books you are using are on the desk.',
  ask: {q: 'The desk is full and you need a book from the cupboard. What do you do first?', options: ['Put away one you aren’t reading', 'Buy a second desk', 'Pile it on the floor'], why: 'Then there is room. Walking to the cupboard is the slow part.'}},
'cs-plan-partition': {
  lines: ['This is the long question on splitting up <b>main memory</b>. It is not about disks. People who wrote about disks got nothing.', 'Give it three parts: why bother, what the ways are, and what each way costs you. Each way has its own kind of waste.'],
  eg: 'Splitting a house into flats. Why? How? And what goes wrong?',
  ask: {q: 'Which of these belongs in an answer about main memory?', options: ['Programs that are running', 'Tracks and sectors', 'Defragmenting a drive'], why: 'The other two are about disks.'}},
/* ---------- control, robots and safety ---------- */
'cs-control-loop': {
  lines: ['A <b>control system</b> keeps something as it should be with nobody watching. It goes round in a circle: look, think, act, and look again.', 'A <b>sensor</b> does the looking. An <b>actuator</b> is any part that moves or switches something. Computers think in digital, but the world is not digital.'],
  eg: 'You in the shower. You feel it, decide it is too hot, turn the tap, and feel it again.',
  ask: {q: 'Which part of you is the sensor in that shower?', options: ['Your skin', 'Your brain', 'Your hand on the tap'], why: 'It does the feeling. The hand does the acting.'}},
'cs-robots': {
  lines: ['A <b>robot</b> is a machine that moves and can be programmed to do different jobs. Factories use them for work that is dull, hot, heavy or fiddly.', 'Read who the question asks about. The person who buys the thing and the firm that makes it do not care about the same points.'],
  eg: 'A car factory. An arm joins the metal, another sprays the colour, and they do it the same way every time.',
  ask: {q: 'You own a chair. Do you care how much its factory paid for a new arm?', options: ['No, only about the chair', 'Yes, it comes out of my pay', 'Yes, I have to work the arm'], why: 'That is the firm’s worry.'}},
'cs-automation': {
  lines: ['<b>Automation</b> means a machine does a job that a person used to do.', 'It is never all good or all bad. For each side, ask who feels it: the firm, its workers, or its customers.'],
  eg: 'Self checkouts. The shop likes them, some shoppers do, and the person who worked the till may not.',
  ask: {q: 'A machine does the washing up. Which of these is a cost?', options: ['Paying for the machine', 'Having a free evening', 'Never dropping a plate'], why: 'The other two are gains.'}},
'cs-plan-automated': {
  lines: ['Some plants are run by computers, with hardly a person in sight. The long question on this wants two things.', 'First, is it a good way to run the place? Second, what if someone wants to do it harm? Give each half the same space.'],
  eg: 'A water works. It runs smoothly while everyone sleeps. Now picture a stranger at the controls.',
  ask: {q: 'You have eight points to make about two halves. How do you split them?', options: ['4 and 4', '7 and 1', '8 and 0'], why: 'One half on its own can’t get the top marks.'}},
'cs-safety-critical': {
  lines: ['Most software is allowed to go wrong now and then. You swear at it and start again.', 'For some systems, that would be a disaster. These are <b>safety critical</b>. They cost far more to make, because of what is done to be sure of them.'],
  eg: 'A film that freezes, and a lift that falls.',
  ask: {q: 'Which would you want checked more carefully?', options: ['A parachute', 'A picnic rug', 'An umbrella'], why: 'You only find out once.'}},
'cs-safety-measures': {
  lines: ['If a computer could hurt someone, one safeguard is never enough. You need several, so that when one lets you down another catches you.', 'Go through a bad day in order: how could we have seen it coming, what happens as it breaks, and who steps in?'],
  eg: 'A car has seat belts and bumpers and a horn. Nobody says one of them will do.',
  ask: {q: 'You are walking a tightrope. What would make you feel best?', options: ['A net and a harness', 'A net only', 'Nice shoes'], why: 'Two layers are better than one.'}},
'cs-fail-safe': {
  lines: ['Everything breaks one day. The question is what it does next.', 'There are three good answers. It can come to rest, it can limp on, or it can carry on as if nothing had happened. Each has its own name.'],
  eg: 'A dead man’s handle stops the train. A car with a flat tyre crawls home. A chair with six legs loses one, and you don’t even notice.',
  ask: {q: 'An escalator breaks, but you can still walk up it. What has it done?', options: ['Limped on', 'Carried on as normal', 'Fallen apart'], why: 'It still gets you up, only not as well.'}},
/* ---------- expert systems ---------- */
'cs-expert-parts': {
  lines: ['An <b>expert system</b> is a program that gives advice the way a specialist would, on one narrow subject.', 'It needs three things: something it knows, something to think with, and something to talk to you with.'],
  eg: 'A detective with a file of facts, a sharp mind and a good way with people. Lose any one and the case isn’t solved.',
  ask: {q: 'You have every medical book, but can’t work anything out from them. What do you lack?', options: ['The thinking part', 'The knowing part', 'The talking part'], why: 'Facts on their own don’t reach an answer.'}},
'cs-expert-use': {
  lines: ['Using an <b>expert system</b>, a program that gives specialist advice, is like a chat. It doesn’t want your whole life story at the start.', 'Tell the chat in order: what it does first, how it picks what comes after, and what you have at the end.'],
  eg: 'The game where you think of an animal and a friend has to guess it. “Can it fly?” “No.” “Has it got four legs?”',
  ask: {q: 'In that game, you said it can’t fly. What would be a silly thing to say next?', options: ['“Is it an eagle?”', '“Does it swim?”', '“Is it big?”'], why: 'Each step should use what came before.'}},
'cs-expert-limits': {
  lines: ['An <b>expert system</b> is a program that gives specialist advice. It is good at some things and hopeless at others.', 'Compare it with a real person in that job. What does a machine never do? And what would a person spot that a list of rules would miss?'],
  eg: 'A map app knows every road there is, but will send you down one that flooded this morning.',
  ask: {q: 'Why did the app send you to the flood?', options: ['Nobody had told it', 'It wanted to', 'It can’t read a map'], why: 'It only has what was put into it.'}},
'cs-expert-effects': {
  lines: ['An <b>expert system</b> is a program that gives specialist advice. When one arrives at work, some people win and some worry.', 'Look at it from both sides of the desk: the person who wants help, and the person whose job it is to give it.'],
  eg: 'Travel agents. You can now plan a trip by yourself at home. The agent on the high street has fewer people coming in.',
  ask: {q: 'You use a map app for years. What happens to your sense of direction?', options: ['It gets weaker', 'It gets stronger', 'It is deleted'], why: 'What you don’t use, you lose.'}},
/* ---------- big uses ---------- */
'cs-cad': {
  lines: ['<b>CAD</b> stands for computer aided design. It is drawing for people who make real things: chairs, bridges, engines.', 'Think of what you can do with an essay on a computer that you can’t with one on paper. The same is true of a drawing, and more besides.'],
  eg: 'A kitchen planner on a website. You drop in a cooker, turn the room round, and decide that you hate it.',
  ask: {q: 'You wrote an essay by hand and left out a sentence near the top. What now?', options: ['Write it all out again', 'Press undo', 'Click and type it in'], why: 'On a computer it would take five seconds.'}},
'cs-animation-uses': {
  lines: ['<b>Animation</b> is moving pictures made by a computer. You know it from films and games, but the exam asks where else it is used.', 'Think of things that are too small, too dangerous, too far off or not yet made. Those are the times when a moving picture helps.'],
  eg: 'A video on a plane shows you how to put on the life vest.',
  ask: {q: 'Why is the life vest shown as a moving picture and not as a page of words?', options: ['It is easier to follow', 'It is more exciting', 'It weighs less'], why: 'Seeing something done beats reading about it.'}},
'cs-supercomputer': {
  lines: ['A <b>supercomputer</b> is thousands of processors working on one problem together. They cost millions, so you need a very good reason.', 'The reason has two halves: how big the sum is, and what happens if it takes too long.'],
  eg: 'One person can count every grain in a bag of rice. But dinner is tonight.',
  ask: {q: 'You ask twenty friends to help with the rice. What makes that work?', options: ['The job can be shared out', 'They all like rice', 'Rice is very light'], why: 'Each can count a handful at the same time.'}},
'cs-weather': {
  lines: ['Nobody can see tomorrow, but we know how air behaves. A <b>model</b> is a set of sums that act like the real thing.', 'Tell it how things are now, and let it play forward. That is all a forecast is.'],
  eg: 'You see a ball thrown and know where it will land. Your brain ran a tiny model.',
  ask: {q: 'You are told how fast the ball is going, but the figure is wrong. What about your guess?', options: ['It will be wrong too', 'It will still be right', 'The ball will slow down'], why: 'So the start has to be known as well as it can be.'}},
/* ---------- the internet ---------- */
'cs-search-engine': {
  lines: ['A <b>search engine</b> doesn’t go and look round the web when you ask. There are billions of pages and you would be there for years.', 'It did the looking earlier. A program called a <b>crawler</b> went round, and what it found was put in a list called an <b>index</b>.'],
  eg: 'The back of a textbook: “volcano, page 41”. You don’t read the whole book.',
  ask: {q: 'Who gained from the hours spent making the list at the back?', options: ['Everyone who looks things up', 'Only the person who made it', 'Nobody, it is just extra pages'], why: 'The slow part is done once.'}},
'cs-email': {
  lines: ['You use <b>email</b> without thinking. The exam wants you to say what makes it different from a phone call or a chat.', 'Put yourself at work. What does it let you do that ringing someone up does not?'],
  eg: 'A colleague in Tokyo is in bed when you are at your desk.',
  ask: {q: 'You want to tell 200 people that the office is shut tomorrow. Which would be worst?', options: ['Ringing each of them', 'Sending an email', 'Putting up a notice'], why: 'It would take you until tomorrow.'}},
'cs-forum': {
  lines: ['A <b>forum</b> is a website where people talk by leaving messages. Unlike an email, it isn’t addressed to anyone.', 'Think about what you see when you open one, who may join in, and what is left there years later.'],
  eg: 'A noticeboard in a village hall, where people pin their replies under your note.',
  ask: {q: 'You pin up “How do I fix a tap?” Who might help?', options: ['Whoever walks past', 'Only your friends', 'Only the caretaker'], why: 'That is what makes it better than asking one person.'}},
'cs-voip': {
  lines: ['<b>VoIP</b> stands for voice over internet protocol. It means a phone call that does not use the phone network.', 'So how do you push a voice down a wire that was made for computers? Think what has to be done to the sound first, and how anything travels on the internet.'],
  eg: 'Ringing someone from a game while you both play.',
  ask: {q: 'You are on hotel wifi in Spain and ring home with an app. Which network carries it?', options: ['The hotel’s wifi', 'The Spanish phone network', 'Your phone company at home'], why: 'So the phone company has nothing to charge for.'}},
'cs-intranet': {
  lines: ['An <b>intranet</b> looks just like the web. It has pages, links and a browser.', 'What is different is the door. Ask who may come in, and then what you would dare to put there.'],
  eg: 'A shop window, and the noticeboard in the staff room behind it.',
  ask: {q: 'Where would a café pin up who is working on Saturday?', options: ['In the staff room', 'In the window', 'On the menu'], why: 'The people walking by have no use for it.'}},
'cs-online-shop': {
  lines: ['When something moves online, a whole town feels it, and not all in the same way.', 'Take one person at a time. Someone with a phone and no car. Someone who worked in the shop. Someone who is 85.'],
  eg: 'Music shops. You can now hear any song in a moment. When did you last see a music shop?',
  ask: {q: 'Which is a stronger thing to write?', options: ['“It helps a carer who can’t go out”', '“It is good for everybody”', '“It is bad”'], why: 'It names a person and says how.'}},
'cs-plan-internet': {
  lines: ['This is a long question on what the internet has done to people and their work. It is easy to waffle.', 'Name real people. A <b>professional</b> is someone in a trained job, such as a nurse or a lawyer. For each one, say what has changed in their day.'],
  eg: 'A vet on an island can now show an X-ray to a specialist 300 miles away.',
  ask: {q: 'What should the last line of an essay that says “discuss” do?', options: ['Give your own verdict', 'Bring in a new fact', 'Repeat the question'], why: 'You have shown both sides, so now you can decide.'}},
'cs-plan-policy': {
  lines: ['A <b>policy</b> is a set of rules that staff agree to. Here it is about what they may do online at work.', 'A list of rules is only half of it. After each one, ask “why?” and write that down as well.'],
  eg: '“No running by the pool” is a rule. “Because the floor is wet” is what makes people keep to it.',
  ask: {q: 'Which is better?', options: ['“No glass, as people are barefoot”', '“No glass anywhere near the pool”', '“Glass is important”'], why: 'It gives the rule and the reason.'}}
});
