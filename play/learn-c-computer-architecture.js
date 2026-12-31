/* The Learn screens for Computer architecture: shown the first time a card is met, before it asks anything. Not marked.
   lines: the idea, 2 or 3 short lines. eg: one worked example, or pic: a drawing (boxes and links as in a `label` part).
   ask: one easy question, the right option first. It must not give away the answer to the card.
   How to write one: docs/play-card-format.md, "Learn screens". Checked by tools/play/check.js. */
Object.assign(LEARN, {
/* ---------- inside the CPU ---------- */
'cs-vn-diagram': {
  lines: ['A computer has a <b>CPU</b>, the chip that does the work, and <b>main memory</b>, which holds programs and data while they are in use. Input and output devices connect it to you.',
    'Sets of wires called <b>buses</b> join these parts, so bits can travel between them.',
    'John von Neumann’s idea was to keep the program in the same memory as its data.'],
  pic: {w: 100, h: 34, boxes: [{id: 'c', at: [17, 17], w: 28, h: 14, text: 'CPU', hot: true}, {id: 'm', at: [80, 8], w: 34, h: 12, text: 'Program and data'}, {id: 'i', at: [80, 26], w: 34, h: 12, text: 'Keyboard, screen'}], links: [{from: 'c', to: 'm', arrow: 'both'}, {from: 'c', to: 'i', arrow: 'both'}]},
  ask: {q: 'The first computers were rewired by hand for each new job. What does keeping the program in memory change?', options: ['A new program can be loaded in seconds', 'The computer no longer needs any wires', 'The computer can only ever run one program', 'The program is kept safe when the power is off'], why: 'A program is just bits in memory, so it can be swapped for another one.'}},
'cs-cu': {
  lines: ['The <b>control unit</b> is the manager of the CPU. It does no sums itself.',
    'It works out what each instruction is asking for, which is called <b>decoding</b>. Then it tells the other parts what to do by sending <b>control signals</b>, which are pulses along wires.'],
  eg: 'An instruction says “add the number in location 20”. The control unit sees that it is an add, tells memory to send that number, then tells the calculator part to start.',
  ask: {q: 'In a restaurant kitchen, who is most like the control unit?', options: ['The head chef, who reads each order and tells the cooks what to do', 'The cook, who chops and mixes the food', 'The fridge, where the food is kept', 'The waiter, who carries plates to the table'], why: 'Reads it, works out what it means, and gets others to do it.'}},
'cs-alu': {
  lines: ['The <b>arithmetic logic unit</b>, or ALU, is the CPU’s calculator. Numbers go in and one result comes out.',
    '<b>Logic</b> means true or false work, such as “is this number bigger than that one?”'],
  eg: '7 + 5 gives 12. Is 7 bigger than 5? That gives true. The ALU does both.',
  ask: {q: 'Which of these needs the ALU?', options: ['Taking 10 off a player’s health in a game', 'Keeping a photo when the power is off', 'Carrying bits from memory to the CPU', 'Lighting up the pixels on a screen'], why: 'Working out a number is its job. The others are for storage, wires and the screen.'}},
'cs-pc': {
  lines: ['A <b>register</b> is a tiny store inside the CPU that holds one value. The CPU has a few, each with its own job.',
    'An <b>address</b> is the number of a place in memory. The <b>program counter</b>, or PC, holds the address of the instruction to do next, like a bookmark.',
    'It moves on by one each time an instruction is collected.'],
  eg: 'Instructions sit at 50, 51 and 52. The PC holds 50. The CPU collects that one and the PC becomes 51.',
  ask: {q: 'A program starts at address 20, with one instruction at each address and no jumps. What is in the PC once three have been collected?', options: ['23', '20', '22', '3'], why: 'It has collected 20, 21 and 22, so it has moved on to 23.'}},
'cs-mar': {
  lines: ['Memory is like a street of numbered houses. To use one, the CPU has to say which number it wants.',
    'The <b>memory address register</b>, or MAR, is where that number goes. It says where to look. It never holds what is found there.'],
  pic: {w: 100, h: 38, boxes: [{id: 'a', at: [18, 19], w: 26, h: 11, text: 'MAR: 64', hot: true}, {id: 'x', at: [78, 6], w: 38, h: 10, text: '63 holds 8'}, {id: 'y', at: [78, 19], w: 38, h: 10, text: '64 holds 19', hot: true}, {id: 'z', at: [78, 32], w: 38, h: 10, text: '65 holds 3'}], links: [{from: 'a', to: 'y', arrow: 'to'}]},
  ask: {q: 'Location 12 holds the number 99. The CPU wants the 99. What goes in the MAR?', options: ['12', '99', '13', '111'], why: '12 is where it is. 99 is what is there.'}},
'cs-mdr': {
  lines: ['The <b>memory data register</b>, or MDR, is the doorstep between the CPU and memory. Everything going in or out stops there.',
    'It works both ways, for things coming in and for things being sent out.'],
  pic: {w: 104, h: 30, boxes: [{id: 'c', at: [13, 15], w: 22, h: 14, text: 'Rest of the CPU'}, {id: 'd', at: [51, 15], w: 24, h: 12, text: 'MDR: 19', hot: true}, {id: 'm', at: [89, 15], w: 28, h: 14, text: 'Location 64 holds 19'}], links: [{from: 'c', to: 'd', arrow: 'both'}, {from: 'd', to: 'm', arrow: 'both'}]},
  ask: {q: 'Location 30 holds 7, and the CPU reads it. The MAR says where to look. Which pair is right?', options: ['MAR 30 and MDR 7', 'MAR 7 and MDR 30', 'MAR 30 and MDR 30', 'MAR 7 and MDR 7'], why: 'MAR is where, MDR is what.'}},
'cs-cir': {
  lines: ['When an instruction arrives in the CPU, it needs somewhere to sit while it is worked on. That is the <b>current instruction register</b>, or CIR.',
    'An instruction has two parts. The <b>opcode</b> says what to do, and the <b>operand</b> says what to do it to.'],
  eg: '<pre>STA 14</pre>STA is the opcode. It means store. 14 is the operand, the place to store in.',
  ask: {q: 'The instruction arrives in the MDR. Why is it not left there?', options: ['The MDR is needed again for the data', 'The MDR is outside the computer', 'The MDR can only hold small numbers', 'The MDR is wiped every second'], why: 'Everything to and from memory passes through the MDR, so it has to be free.'}},
'cs-accumulator': {
  lines: ['The <b>accumulator</b> is the register the ALU works in. Think of the display on a pocket calculator: one number, which changes as you go.',
    'So a long sum is done in steps. Put a number in, then add to it or take away from it.'],
  eg: '<pre>Put in 6       6\nAdd 4         10\nTake away 1    9</pre>',
  ask: {q: 'The accumulator holds 8, and 5 is added. What has happened to the 8?', options: ['It has been replaced by 13', 'It is still there, next to the 13', 'It has moved to the program counter', 'It has been saved on the disk'], why: 'There is only room for one number.'}},
'cs-buses': {
  lines: ['A <b>bus</b> is a set of wires joining the CPU to memory. There are three, because a trip to memory needs three things.',
    'Which place? That goes on the <b>address bus</b>. What is being moved? That goes on the <b>data bus</b>. Read or write? That goes on the <b>control bus</b>.'],
  pic: {w: 104, h: 42, boxes: [{id: 'c', at: [11, 21], w: 20, h: 40, text: 'CPU'}, {id: 'm', at: [93, 21], w: 20, h: 40, text: 'Main memory'}, {id: 'a', at: [52, 7], w: 40, h: 9, text: 'Address bus: 64', plain: true}, {id: 'k', at: [52, 21], w: 40, h: 9, text: 'Control bus: read', plain: true}, {id: 'd', at: [52, 35], w: 40, h: 9, text: 'Data bus: 19', plain: true}],
    links: [{from: [21, 11.5], to: [83, 11.5], arrow: 'to'}, {from: [21, 25.5], to: [83, 25.5], arrow: 'to'}, {from: [83, 39.5], to: [21, 39.5], arrow: 'to'}]},
  ask: {q: 'You post a parcel. Which part of it is like the address bus?', options: ['The house number on the label', 'The thing inside the box', 'The “deliver” or “collect” tick box', 'The person who sent it'], why: 'It says where. The thing in the box is the data, and the tick box is the control.'}},

/* ---------- the fetch-execute cycle ---------- */
'cs-fetch': {
  lines: ['The CPU does the same thing over and over: collect an instruction, work it out, do it. This is the <b>fetch-execute cycle</b>, and this card is the collecting part.',
    'The address leaves the PC and goes out through the MAR. The instruction comes in through the MDR and ends up in the CIR.',
    'The PC also moves on by one, ready for the next trip.'],
  pic: {w: 104, h: 34, boxes: [{id: 'p', at: [12, 7], w: 20, h: 11, text: 'PC'}, {id: 'a', at: [48, 7], w: 20, h: 11, text: 'MAR'}, {id: 'm', at: [90, 17], w: 24, h: 31, text: 'Main memory'}, {id: 'd', at: [48, 27], w: 20, h: 11, text: 'MDR'}, {id: 'i', at: [12, 27], w: 20, h: 11, text: 'CIR', hot: true}],
    links: [{from: 'p', to: 'a', arrow: 'to'}, {from: 'a', to: 'm', arrow: 'to'}, {from: 'm', to: 'd', arrow: 'to'}, {from: 'd', to: 'i', arrow: 'to'}]},
  ask: {q: 'What would go wrong if the PC never changed?', options: ['The same instruction would be collected every time', 'The instruction would be collected backwards', 'Memory would lose what it holds', 'The CPU would skip every other instruction'], why: 'The PC says where to look, so the CPU would keep going back to the same place.'}},
'cs-fetch-trace': {
  lines: ['A <b>trace table</b> shows what is in each register after every step. On each row, only one thing changes.',
    'Copying leaves the original where it was. If A is copied to B, they both hold it.'],
  eg: '<pre>              A    B\nAt the start  9\nCopy A to B   9    9\nAdd 1 to A   10    9</pre>',
  ask: {q: 'P holds 4 and Q holds 7. P is copied to Q. What do they hold now?', options: ['P holds 4, Q holds 4', 'P holds 7, Q holds 4', 'P holds nothing, Q holds 4', 'P holds 7, Q holds 7'], why: 'P keeps its 4. The 7 in Q has been written over.'}},
'cs-store-cycle': {
  lines: ['Once an instruction is in the CIR it has to be carried out, or <b>executed</b>. First the control unit works out what it says.',
    'To save a value, two things must be ready: where it is going, in the MAR, and what is going there, in the MDR.',
    'To bring a value in, only the “where” is ready at first. The value arrives in the MDR.'],
  eg: 'Save 19 at location 64. The MAR gets 64 and the MDR gets 19. Both go out on the buses, with a write signal.',
  ask: {q: 'The CPU is about to bring in a value from memory. What does it not have yet?', options: ['The value', 'The address of the value', 'The instruction', 'A way to reach memory'], why: 'It knows where the value is. The value itself is what it is going to get.'}},
'cs-branch-cycle': {
  lines: ['Programs do not always run straight down the page. A <b>branch</b> instruction sends the CPU to a different line.',
    'Some branches always happen. Others look at the number in the accumulator first, and only happen if it passes a test.',
    'If it fails the test, the CPU just goes on to the next line.'],
  eg: '“If the accumulator is zero, go to line 12.” The accumulator holds 3, so the CPU does not go to 12.',
  ask: {q: 'You are following directions. Which one works like a branch with a test?', options: ['If the road is closed, go back to step 2', 'Go back to step 2 and carry on', 'Turn left at the lights by the school', 'Drive for one mile'], why: 'It only sends you somewhere else if something is true.'}},
'cs-bottleneck': {
  lines: ['In a Von Neumann computer, a program and its data live in the same memory and travel along the same wires.',
    'The CPU is far quicker than memory, so it spends time waiting for its next delivery. That hold-up is the <b>Von Neumann bottleneck</b>.'],
  eg: 'A busy shop has one narrow door. The shelves are full and the staff are ready, but people still have to take turns to get in.',
  ask: {q: 'Why is “bottleneck” a good name for it?', options: ['Everything has to squeeze through one narrow place', 'It keeps things fresh until they are needed', 'It can be sealed to keep things safe', 'It gets hot when it is used a lot'], why: 'A wide bottle still pours slowly if its neck is thin.'}},
'cs-harvard': {
  lines: ['A Von Neumann computer has one memory for everything. The <b>Harvard</b> design has two: one for the program and one for the data.',
    'Each memory has its own wires, so the CPU can use both in the same moment. But spare room in one can’t be lent to the other.'],
  pic: {w: 104, h: 20, boxes: [{id: 'p', at: [15, 10], w: 28, h: 14, text: 'Program memory'}, {id: 'c', at: [52, 10], w: 20, h: 14, text: 'CPU', hot: true}, {id: 'd', at: [89, 10], w: 28, h: 14, text: 'Data memory'}], links: [{from: 'p', to: 'c', arrow: 'to'}, {from: 'c', to: 'd', arrow: 'both'}]},
  ask: {q: 'A café kitchen has one hatch for orders and another for food. Why is that like the Harvard design?', options: ['An order can go in while food comes out', 'It takes up less of the wall', 'Orders and food can swap hatches', 'Only one hatch has to be cleaned'], why: 'Two ways through, so neither waits for the other.'}},

/* ---------- memory ---------- */
'cs-ram-rom': {
  lines: ['<b>RAM</b> is like a desk. Whatever you are working on is there, and it is cleared when the power goes off.',
    '<b>ROM</b> is a small chip whose contents are fixed. It gives the computer something to follow in its first second.'],
  eg: 'Press the power button. The CPU follows the instructions in ROM. They load the operating system, such as Windows, into RAM.',
  ask: {q: 'Why can’t a computer start up with RAM alone?', options: ['RAM has nothing in it when you switch on', 'RAM is too slow to hold instructions', 'RAM is too small for a program', 'RAM only works with pictures'], why: 'The CPU would have no instructions to follow.'}},
'cs-volatile': {
  lines: ['Memory is <b>volatile</b> if it forgets everything when the power goes off.',
    'The quick memory a computer thinks with is like that. The storage it keeps your files on is not.'],
  eg: 'Writing on a steamed-up mirror is volatile. Writing in a notebook is not.',
  ask: {q: 'There is a power cut while you are working. What will still be there afterwards?', options: ['A photo you saved last week', 'The sentence you were typing', 'A sum the CPU was half way through', 'A game you had not saved'], why: 'The photo was in storage. The others were only in quick memory.'}},
'cs-address-bits': {
  lines: ['Every place in memory has a number, its address. The CPU sends that number along the address bus, one bit on each wire.',
    'One wire can say 0 or 1, so it reaches 2 places. Every extra wire doubles that, so n wires reach 2<sup>n</sup> places.',
    'With one byte in each place, 2<sup>10</sup> is 1 KB, 2<sup>20</sup> is 1 MB and 2<sup>30</sup> is 1 GB.'],
  eg: '11 wires reach 2<sup>11</sup> places. That is 2 × 2<sup>10</sup>, so 2 KB.',
  ask: {q: 'How many places can 4 wires reach?', options: ['16', '8', '4', '32'], why: '2 × 2 × 2 × 2 = 16.'}},
'cs-memory-levels': {
  lines: ['No kind of memory is perfect. The quick kinds cost a lot and the cheap kinds are slow.',
    'So a computer has several: a tiny amount right beside the ALU, more a bit further away, and a huge amount far away.'],
  eg: 'A pen in your hand, three in your pencil case, a box in the cupboard, a shop down the road.',
  ask: {q: 'As you move further away from the ALU, what happens to how much memory there is?', options: ['There is more of it', 'There is less of it', 'It stays the same'], why: 'Like the pens: one in your hand, thousands in the shop.'}},
'cs-cache': {
  lines: ['RAM is slow compared with the CPU. <b>Cache</b> is a small, very quick memory on the CPU chip. It keeps copies of things from RAM.',
    'The first time something is needed, it comes from RAM and a copy is kept. Next time, the copy is used.'],
  eg: 'You look up a friend’s number and write it on your hand. The first call is slow. The next three are quick.',
  ask: {q: 'When is the cache no help at all?', options: ['The first time something is needed', 'The second time it is needed', 'The tenth time it is needed'], why: 'There is no copy yet, so it has to come all the way from RAM.'}},
'cs-cache-size': {
  lines: ['When the CPU finds what it wants in the cache, that is a <b>hit</b>. When it doesn’t, that is a <b>miss</b>, and it has to go to RAM.',
    'A bigger cache has room for more copies, so there are more hits.'],
  eg: 'The CPU asks for 100 things. A small cache gives 80 hits, which leaves 20 trips to RAM. A bigger one gives 95 hits, which leaves 5.',
  ask: {q: 'The CPU asks for 200 things and 190 are hits. How many trips to RAM are there?', options: ['10', '190', '200', '95'], why: '200 − 190 = 10 misses.'}},

/* ---------- what makes a processor faster ---------- */
'cs-clock-speed': {
  lines: ['A <b>clock</b> inside the CPU ticks to keep every part in step. On each tick, the CPU does one small piece of work. A tick is also called a <b>cycle</b>.',
    '1 hertz, or Hz, is one tick a second. 1 gigahertz, or GHz, is a billion ticks a second.',
    'Most instructions need a few ticks.'],
  eg: 'A drummer on a rowing boat: one beat, one stroke. A quicker beat gives more strokes a minute.',
  ask: {q: 'What does the giga in gigahertz mean?', options: ['A billion', 'A million', 'A thousand', 'A hundred'], why: 'So 3.5 GHz is 3.5 billion hertz.'}},
'cs-wider-word': {
  lines: ['A CPU works on bits in chunks of a fixed size, called <b>words</b>. A 32-bit CPU takes 32 bits at a time and a 64-bit CPU takes 64.',
    'The address of a place in memory has to fit in a word too, so the word size limits how many places the CPU can name.'],
  eg: 'With two digits you can number 100 houses, 00 to 99. With four digits you can number 10 000.',
  ask: {q: 'An 8-bit word can hold 256 different values. How many can a 9-bit word hold?', options: ['512', '257', '264', '2304'], why: 'Each extra bit doubles it.'}},
'cs-cores': {
  lines: ['A <b>core</b> is a complete processor, with its own ALU and registers. Most CPU chips now have several cores.',
    'Dual core means two and quad core means four.'],
  eg: 'Two cooks can make two dishes in the time one cook makes one, as long as there are two dishes to make.',
  ask: {q: 'You run a small café. Which change is most like adding a core?', options: ['Taking on a second cook', 'Asking the cook to work faster', 'Buying a bigger fridge', 'Writing a longer menu'], why: 'You get a whole extra worker. The first one is no quicker.'}},
'cs-multicore-office': {
  lines: ['One core does one thing at any instant. It only looks as if it does several, because it swaps between them so quickly.',
    'With more cores, a long slow job can have a core to itself. One example is <b>rendering</b>, which is working out every finished picture of a film.'],
  eg: 'A shop has one till, and somebody with a full trolley holds everyone up. Open a second till and the others get through.',
  ask: {q: 'On a single core computer, a big job is running. Why might your typing appear late?', options: ['The core has to swap between the two', 'The keyboard gets less electricity', 'The screen can only show one program', 'Typing uses more memory than the job'], why: 'Your letters queue up behind the big job.'}},
'cs-parallel-lines': {
  lines: ['Work can only be shared between processors if the pieces do not need each other’s answers.',
    'If one line uses something another line works out, it <b>depends</b> on that line, so it has to wait.'],
  eg: 'Boil the kettle and butter the toast: you can do both at once. Boil the kettle and pour the tea: the second has to wait.',
  ask: {q: 'Which two jobs could two people do at the same time?', options: ['Wash the car and mow the lawn', 'Bake a cake and ice it', 'Write a letter and post it', 'Find the keys and unlock the door'], why: 'Neither job needs the other to be finished.'}},
'cs-cores-limit': {
  lines: ['Some of a program has to be done in order, one step after another. That part is <b>serial</b>. The part that can be shared out is <b>parallel</b>.',
    'Extra cores only shorten the parallel part, and they lose some time talking to each other.',
    'They also do nothing unless the programmer has split the work up for them.'],
  eg: 'Nine friends help you move house. Loading the van is much quicker. The drive takes just as long.',
  ask: {q: 'A school gets twice as many staff. What would still take just as long?', options: ['A two hour exam', 'Marking the exam papers', 'Serving lunch', 'Giving out the books'], why: 'More people can’t shorten it. The other jobs can be shared out.'}},
'cs-speedup': {
  lines: ['<b>Speed-up</b> is how many times quicker a job gets. If it took 12 minutes and now takes 3, the speed-up is 4.',
    'A formula called <b>Amdahl’s law</b> gives it. First find the new time as a fraction of the old one: the serial fraction, plus the parallel fraction shared between the processors.',
    'Then do 1 divided by that. Serial means it can’t be shared, and parallel means it can.'],
  eg: 'The new time is 0.05 of the old time. 1 ÷ 0.05 = 20, so it is 20 times quicker.',
  ask: {q: 'A job took 21 minutes and now takes 3. What is the speed-up?', options: ['7', '18', '3', '24'], why: '21 ÷ 3 = 7. It is how many times quicker, not how many minutes were saved.'}},
'cs-amdahl-time': {
  lines: ['To work out a run time, split the job in two. The <b>serial</b> part has to be done in order, so it can’t be shared. The <b>parallel</b> part can.',
    'Divide only the parallel part by the number of processors. Then add the serial part back on.'],
  eg: 'An 8 hour job is half serial. On 4 processors that is 4 hours serial, and 4 ÷ 4 = 1 hour for the rest. It takes 5 hours.',
  ask: {q: 'A 6 hour job has 1 hour that is serial. How many hours of work can be shared out?', options: ['5', '6', '1', '7'], why: 'Everything that is not serial: 6 − 1 = 5.'}},
'cs-gpu': {
  lines: ['A <b>graphics processing unit</b>, or GPU, is a processor made for pictures. A picture is a grid of tiny dots called <b>pixels</b>, each with its own colour.',
    'A CPU has a few clever cores. A GPU has a huge number of simple ones. That suits a job where the same small sum is done to every dot.'],
  eg: 'A full HD picture has 1920 × 1080 pixels, which is over 2 million. A game may draw 60 of these a second.',
  ask: {q: 'A long fence needs painting. Which is most like using a GPU?', options: ['A hundred people painting one panel each', 'One expert painter working very fast', 'One painter with a wider brush', 'Ten people giving one painter advice'], why: 'Lots of simple workers, each with their own small piece.'}},
'cs-modern-cpu-plan': {
  lines: ['An essay about processors needs several features. For each one, say how it helps and then what holds it back.',
    'You have met them on the cards before this one. This card is about remembering the whole set.'],
  eg: 'The same shape on a different topic. Electric cars are cheap to run, but they take a long time to charge.',
  ask: {q: 'Which sentence gives both sides?', options: ['A bigger battery goes further, but it is heavier', 'A bigger battery goes further on one charge', 'A bigger battery goes further and lasts longer', 'A bigger battery is heavy and expensive'], why: '“But” is the word that brings in the other side.'}},

/* ---------- assembly language ---------- */
'cs-asm-what': {
  lines: ['A CPU only understands <b>machine code</b>, which is instructions written in 1s and 0s.',
    '<b>Assembly language</b> is those same instructions written as short words, such as ADD. The short words are called <b>mnemonics</b>.',
    'A program called an <b>assembler</b> turns them into 1s and 0s for you.'],
  eg: '<pre>ADD 5       what you write\n0001 0101   what the CPU gets</pre>This pattern is made up. Each type of CPU has its own.',
  ask: {q: 'Why do people write ADD and not 0001?', options: ['It is easier to read and remember', 'It runs more quickly', 'It takes up less memory', 'It works out a different sum'], why: 'It is only for people. The CPU ends up with the same bits.'}},
'cs-asm-why': {
  lines: ['Most programs are written in a <b>high level language</b> such as Python. One line does a lot, and the details are hidden from you.',
    'Assembly hides nothing. You choose every step the processor takes, so nothing is wasted. The price is that it takes much longer to write.'],
  eg: 'Ordering a meal is easier than cooking it. Cooking lets you choose every ingredient.',
  ask: {q: 'Why is most software not written in assembly language?', options: ['It takes too long to write and check', 'It can only do adding up', 'It has to be typed in 1s and 0s', 'It only works without a screen'], why: 'A few lines of Python can be hundreds of lines of assembly.'}},
'cs-asm-ldasta': {
  lines: ['The <b>accumulator</b> is the one register these sums are done in. <b>LDA</b> loads, so memory to accumulator. <b>STA</b> stores, so accumulator to memory.',
    '<b>ADD</b> and <b>SUB</b> change the accumulator. The number in memory stays as it was.'],
  eg: '<pre>a holds 10, b holds 3\nLDA a     accumulator 10\nADD b     accumulator 13\nSTA b     b holds 13</pre>',
  ask: {q: 'The accumulator holds 6 and p holds 9. What do they hold after STA p?', options: ['Accumulator 6, p 6', 'Accumulator 9, p 9', 'Accumulator 0, p 6', 'Accumulator 9, p 6'], why: 'Storing copies the accumulator into p. The accumulator keeps its number.'}},
'cs-asm-dat': {
  lines: ['A program needs places to keep its numbers. <b>DAT</b> sets one up and gives it a name, called a <b>label</b>. A number after DAT is what it starts with.',
    '<b>HLT</b> is short for halt, and it stops the program. The DAT lines go underneath it.'],
  eg: '<pre>      LDA age\n      OUT\n      HLT\nage   DAT 17</pre>OUT shows what is in the accumulator, so this shows 17.',
  ask: {q: 'What does <code>tax DAT 20</code> do?', options: ['Sets up a place called tax, holding 20', 'Adds 20 to the number in tax', 'Sets up 20 places called tax', 'Jumps to tax 20 times'], why: 'The name comes first, then DAT, then what it starts with.'}},
'cs-asm-trace': {
  lines: ['To <b>trace</b> a program is to be the computer. Do one line at a time and write down every number that changes.',
    'Some lines jump. <b>BRA</b> always jumps to a label. <b>BRZ</b> jumps only if the accumulator is zero, and <b>BRP</b> only if it is zero or more.'],
  eg: '<pre>            accumulator   n\nLDA n            2        2\nSUB one          1        2\nSTA n            1        1</pre>n does not change until STA. The place called one holds 1.',
  ask: {q: 'k holds 5. The program runs LDA k and then ADD k. What is in k now?', options: ['5', '10', '0', '25'], why: 'The accumulator is 10, but nothing has been stored back in k.'}},
'cs-asm-write': {
  lines: ['An <b>algorithm</b> is a list of steps. Take it one line at a time and turn each line into instructions.',
    '<b>INP</b> takes a number in and <b>OUT</b> shows one. Both use the accumulator, so STA any number you will need again.',
    'Finish with HLT, then a DAT line for every name you used.'],
  eg: 'Input a number, then output it plus 5.<pre>      INP\n      ADD five\n      OUT\n      HLT\nfive  DAT 5</pre>',
  ask: {q: 'A program runs INP twice, with nothing in between. What happens to the first number?', options: ['It is lost, because the second one replaces it', 'It is added to the second one', 'It is saved in memory for you', 'It is shown on the screen'], why: 'The accumulator holds one number at a time.'}},
'cs-asm-branch': {
  lines: ['<b>BRA</b> always jumps to the label you name. The other two look at the accumulator first.',
    '<b>BRZ</b> jumps if it is zero. <b>BRP</b> jumps if it is positive, and it counts zero as positive.',
    'If there is no jump, the next line down runs.'],
  eg: '<pre>      INP\n      BRZ stop\n      OUT\nstop  HLT</pre>Type 4 and it shows 4. Type 0 and it jumps over OUT.',
  ask: {q: 'You type 9 into that program. What does it show?', options: ['9', '0', 'Nothing'], why: '9 is not zero, so there is no jump and OUT runs.'}},
'cs-asm-compare': {
  lines: ['There is no “is it bigger?” instruction. You take one number away from the other and look at what is left.',
    'If a − b is negative, a was smaller. If it is positive, a was bigger.'],
  eg: 'Is 12 at least 10? 12 − 10 = 2, which is not negative, so yes. Is 7? 7 − 10 = −3, so no.',
  ask: {q: 'x − y comes out as 0. What does that tell you?', options: ['x and y are the same', 'x is 0', 'y is 0', 'x is smaller than y'], why: 'Nothing is left over, so they were equal.'}},
'cs-asm-if': {
  lines: ['Assembly has no IF and ELSE. You do the test, then jump past the half you don’t want.',
    'Each half has to finish by stopping or jumping away. If not, the program carries on into the other half.'],
  eg: '<pre>      INP\n      BRZ nil\n      LDA two\n      OUT\n      HLT\nnil   LDA one\n      OUT\n      HLT</pre>Type 0 and it shows 1. Type anything else and it shows 2.',
  ask: {q: 'The first HLT in that program is left out, and you type 5. What does it show?', options: ['2 and then 1', '2 only', '1 only', 'Nothing'], why: 'With no HLT, it runs on into the lines at nil.'}},
'cs-asm-countloop': {
  lines: ['A <b>loop</b> repeats some lines. To repeat a set number of times, keep a <b>counter</b>, which is a number that goes down by one each time round.',
    'At the bottom, look at the counter. Either jump out, or jump back to the top.'],
  eg: 'The counter starts at 3. Work, 2 left. Work, 1 left. Work, 0 left, so stop. The work was done 3 times.',
  ask: {q: 'You are doing 5 press-ups by counting down. You have just done one. What do you say?', options: ['4', '5', '1', '6'], why: 'Do one, then take one off what is left.'}},
'cs-asm-rogueloop': {
  lines: ['Sometimes nobody knows how many numbers are coming. So the user types a special value to say “finished”, called a <b>rogue value</b>.',
    'It is a signal and not part of the data, so it has to be a value the data could never be.'],
  eg: 'Ages: 12, 15, 11, −1. Nobody is −1 years old, so the program knows to stop.',
  ask: {q: 'Outdoor temperatures in °C are being typed in. Which is the best rogue value?', options: ['999', '0', '−1', '20'], why: 'The other three are all real temperatures.'}},
'cs-asm-sequence': {
  lines: ['To output a pattern, keep two separate numbers: the one you show, and how many are left to show.',
    'Each time round, the first changes by the step of the pattern. The second goes down by one.'],
  eg: '<pre>Pattern 3, 6, 9\nshow 3    3 left, then 2\nshow 6    2 left, then 1\nshow 9    1 left, then 0</pre>',
  ask: {q: 'For the pattern 5, 10, 15, 20, what does “how many are left” start at?', options: ['4', '5', '20', '3'], why: 'There are four numbers to show.'}},
'cs-asm-validate': {
  lines: ['<b>Validation</b> is checking that an input makes sense before using it. If it doesn’t, ask again.',
    'You check by subtracting, and that changes the number in the accumulator. So keep a safe copy of what was typed.'],
  eg: 'You type 9 and the limit is 10. 9 − 10 leaves −1 in the accumulator. The 9 is only safe if it was stored first.',
  ask: {q: 'A program asks for the number of a month. Which input should it refuse?', options: ['13', '1', '12', '6'], why: 'There are only 12 months.'}},
'cs-asm-attempts': {
  lines: ['A loop can have more than one way out. Here there are two: the user gets it right, or they run out of goes.',
    'Each time round, look for a right answer first. If it is wrong, take one off the goes and see if any are left.'],
  eg: 'A phone PIN. Right on the second go, so the phone opens. Or wrong three times, so it locks.',
  ask: {q: 'A quiz gives you 3 goes at a question and you are right on the second. How many goes were never used?', options: ['1', '2', '3', '0'], why: 'It stops as soon as you are right.'}},
'cs-asm-readings': {
  lines: ['This joins two things you know: a loop that counts, and a decision inside it.',
    'The decision should skip only the optional part. The counting has to happen every time.'],
  eg: 'A scanner checks 3 bags and beeps for a heavy one. Light, no beep. Heavy, beep. Light, no beep. All 3 are counted.',
  ask: {q: '5 bags go through and 2 of them beep. How many times did the loop go round?', options: ['5', '2', '3', '7'], why: 'Once for each bag, whether it beeps or not.'}},
'cs-asm-mov': {
  lines: ['Some processors have no accumulator. They have several registers with letters for names, such as R, S and T, and you say which to use.',
    '<b>MOV</b> copies the first into the second. <b>ADD</b> adds the second to the first and leaves the answer in the first.'],
  eg: '<pre>            A    B\nstart       5    1\nADD A,B     6    1\nMOV A,B     6    6</pre>',
  ask: {q: 'X holds 3 and Y holds 8. What do they hold after MOV X,Y?', options: ['X 3, Y 3', 'X 8, Y 8', 'X 8, Y 3', 'X 0, Y 3'], why: 'MOV copies the first into the second, and the first keeps its value.'}},
'cs-asm-regtrace': {
  lines: ['<b>LOD R,3</b> puts the number 3 in register R. <b>INC</b> adds one to a register and <b>DEC</b> takes one away.',
    '<b>JGZ R,loop</b> jumps to the label loop if R is greater than zero.',
    'To <b>trace</b> a program, put the registers along the top and change one number on each line.'],
  eg: '<pre>            R    S\nLOD R,9     9\nDEC R       8\nMOV R,S     8    8</pre>MOV copies the first into the second.',
  ask: {q: 'What is in S after LOD S,4 then INC S then INC S?', options: ['6', '4', '5', '2'], why: '4, then 5, then 6.'}},
'cs-asm-reg-count': {
  lines: ['With several registers, the count and the value can sit side by side. Nothing has to be saved to memory and loaded back.',
    'First decide which register does which job.'],
  eg: 'This shows 3, 2, 1. One register is enough, because the count is also the value.<pre>       LOD R,3\nagain  OUT R\n       DEC R\n       JGZ R,again\n       HLT</pre>',
  ask: {q: 'Change LOD R,3 to LOD R,5. What does the program show now?', options: ['5, 4, 3, 2, 1', '5, 4, 3, 2, 1, 0', '1, 2, 3, 4, 5', '5'], why: 'JGZ jumps only while R is above zero, so 0 is never shown.'}},
'cs-asm-reg-loop': {
  lines: ['A <b>rogue value</b> is a special input that means “finished”. Here it is any negative number. <b>JLZ R,done</b> jumps to the label done if R is less than zero.',
    'A register may still hold a number from earlier. So set a total or a count to its starting value yourself.'],
  eg: 'S still holds 37 from earlier. You use it to count 4 people, and it says 41.',
  ask: {q: 'S still holds 6 from earlier. You count 3 cars in it. What does it say?', options: ['9', '3', '6', '0'], why: '6 + 3. Nobody set it back to 0.'}},
'cs-asm-change': {
  lines: ['One small edit can change what a program does. It is nearly always the number being compared, or the branch after it.',
    'To see what an edit does, try three numbers by hand: one on the edge, one below it and one above it.'],
  eg: 'A ride lets in anyone 120 cm or over. Try 119, 120 and 121. That gives out, in, in.',
  ask: {q: 'A shop gives a discount for 10 items or more. Which three amounts test it best?', options: ['9, 10 and 11', '1, 10 and 100', '10, 20 and 30', '0, 1 and 2'], why: 'Mistakes hide right at the edge.'}},

/* ---------- storage ---------- */
'cs-hdd-ssd': {
  lines: ['<b>Secondary storage</b> keeps your files when the power is off. The two main kinds are a magnetic hard disk, or HDD, and a solid state drive, or SSD.',
    'A hard disk has spinning plates called <b>platters</b>, and an arm with a <b>head</b> that moves to the right place. An SSD is all chips and nothing in it moves.'],
  eg: 'To play a song on a record, you move the arm and wait for it to come round. On a phone, you just tap it.',
  ask: {q: 'You can hear one of these whirring as it works. Which one?', options: ['The hard disk', 'The solid state drive', 'Both of them', 'Neither of them'], why: 'Something inside it is turning.'}},
'cs-flash-card': {
  lines: ['<b>Flash memory</b> keeps bits as tiny amounts of electric charge trapped in a chip. The charge stays there with no power.',
    'Memory cards, USB sticks and SSDs are all flash.',
    'Each write wears the chip a little, so it doesn’t last for ever.'],
  eg: 'A phone keeps its photos in flash. They are still there after the battery runs flat.',
  ask: {q: 'Which of these is not flash memory?', options: ['A DVD', 'A USB stick', 'The SSD in a laptop', 'The storage in a phone'], why: 'A DVD is read with a laser.'}},
'cs-optical': {
  lines: ['CDs, DVDs and Blu-rays are <b>optical</b>, which means they are read with light.',
    'The disc has a long track of tiny dents called <b>pits</b> and flat parts called <b>lands</b>. Light comes back differently from each, and that gives the 0s and 1s.'],
  eg: 'Shine a torch at a mirror and then at crumpled foil. You can tell which is which from the light.',
  ask: {q: 'Why might a scratched DVD stop playing?', options: ['Its surface can no longer be read properly', 'The scratch has drained its battery', 'The scratch has wiped its magnetism', 'It has become too heavy to spin'], why: 'A scratch gets in the way of the light.'}},
'cs-drive-choice': {
  lines: ['There is no best drive, only the best one for a job. Ask what the job needs most: speed, lots of space for little money, or toughness.',
    'A solid state drive, or SSD, wins on speed and toughness. A hard disk, or HDD, wins on cost for each gigabyte.'],
  eg: 'A delivery firm buys a van and not a sports car. The sports car is quicker, but what the firm needs is space.',
  ask: {q: '“It gets thrown in the back of a truck every day.” Which need is that?', options: ['Toughness', 'Speed', 'Lots of space', 'Low cost'], why: 'It has to survive knocks.'}},
'cs-defrag': {
  lines: ['When files are deleted they leave gaps on a disk. A new file may not fit in one gap, so it is cut into pieces. That is <b>fragmentation</b>.',
    'A <b>utility program</b> is a small tool that looks after the computer. A <b>defragmenter</b> is one that puts each file back in one piece.'],
  eg: 'Each letter is a piece of a file, and each dot is a gap.<pre>before   A A B . A C . B\nafter    A A A B B C . .</pre>',
  ask: {q: 'Before the tidy up, in how many separate places was file A?', options: ['2', '3', '1', '4'], why: 'Two pieces touching at the start, and one on its own.'}},

/* ---------- input and output ---------- */
'cs-qr': {
  lines: ['A <b>barcode</b> is a row of lines, read across in one direction. A <b>QR code</b> is a square grid, so it uses up and down as well.',
    'The big squares in its corners tell the scanner how the code is turned. It also holds spare data, so it can repair small mistakes.'],
  eg: 'A row of 10 boxes holds 10 letters. A square 10 boxes wide holds 100.',
  ask: {q: 'How does a barcode show its number?', options: ['In the widths of its lines and gaps', 'In the colours of its lines', 'In the heights of its lines', 'In a chip behind the label'], why: 'That is why it only needs to be read across.'}},
'cs-rfid': {
  lines: ['<b>RFID</b> stands for radio frequency identification. A tag has a tiny chip joined to a coil of wire, which is its aerial.',
    'It has no battery. The reader’s radio waves give the chip just enough power to answer.',
    '<b>NFC</b> is a kind that only works very close up. It is used for paying with a card.'],
  eg: 'You tap a travel card on a gate. The gate wakes the chip up, the chip says its number, and the gate opens.',
  ask: {q: 'What is the coil of wire in the tag?', options: ['Its aerial', 'Its battery', 'Its memory', 'Its lock'], why: 'It works like the aerial in a radio.'}},
'cs-touchscreen': {
  lines: ['A touch screen is two devices in one. It shows things, which is <b>output</b>, and it senses where you touch, which is <b>input</b>.',
    'Most phones have a <b>capacitive</b> screen. Skin carries electricity, so a finger changes the charge at that spot.'],
  eg: 'A phone’s keyboard appears when you need it and goes away when you don’t. Real keys can’t do that.',
  ask: {q: 'Which of these is output from a touch screen?', options: ['A picture of a button', 'A tap', 'A swipe', 'A pinch'], why: 'Output is what it shows you. The others are things you do to it.'}},
'cs-voice-kinds': {
  lines: ['Talking to a computer can be three different jobs. It can obey you, write down what you say, or check who you are.',
    'These are called <b>command and control</b>, <b>dictation</b> and <b>voice print</b>.'],
  eg: 'You say “call Sam”. The first one dials, the second types <i>call Sam</i>, and the third decides whether it is really you.',
  ask: {q: 'Two people say exactly the same words. Which job cares about the difference?', options: ['Voice print', 'Dictation', 'Command and control'], why: 'The words are the same. The voices are not.'}},
'cs-voice-command': {
  lines: ['Sound reaches a <b>microphone</b> as a wave. A <b>converter</b> measures the wave thousands of times a second and turns it into numbers.',
    'The system looks for the closest match on its own short list. It does not understand you. It only picks from that list.'],
  eg: 'The list is “lights on”, “lights off” and “play music”. You say “light on”. The closest is “lights on”.',
  ask: {q: 'The list is “go”, “stop” and “left”. You say “stock”. Which one does it pick?', options: ['stop', 'go', 'left'], why: 'It sounds the closest, even though you didn’t mean it.'}},
'cs-voice-proscons': {
  lines: ['<b>Voice input</b> is talking to a device in place of typing or tapping.',
    'To judge it, picture the person and the place. What are their hands doing? How loud is it? Who can hear?'],
  eg: 'Carrying shopping across a quiet car park, it is great. In a packed school corridor, it is hopeless.',
  ask: {q: '“It is cheap to buy” and “it does not cost much.” How many different points is that?', options: ['One, said twice', 'Two', 'None'], why: 'In the exam, saying a point again in other words gets nothing more.'}},
'cs-voice-suit': {
  lines: ['Voice input suits some jobs and ruins others. Ask four things: is it noisy, is it private, are the user’s hands busy, and does a mistake matter?',
    'One bad answer can be enough to rule it out.'],
  eg: 'Asking for a song at home: quiet, nothing private, and a mistake costs nothing. It is a good fit.',
  ask: {q: 'A gardener with muddy gloves wants to set a timer. Which question matters most?', options: ['Are the user’s hands busy?', 'Is it private?', 'Is it noisy?', 'Does a mistake matter?'], why: 'Muddy gloves rule out buttons and screens.'}},
'cs-device-pick': {
  lines: ['An <b>input device</b> puts data into a computer. To choose one, ask who is using it, where they are, and what the data looks like.',
    'Some read one thing very well. <b>Optical mark recognition</b> finds shaded boxes. <b>Optical character recognition</b> reads letters. <b>Magnetic ink character recognition</b> reads numbers in special ink.'],
  eg: 'A car park wants to know which cars go in. The data is letters on a number plate and nobody is at the gate, so it uses a camera with optical character recognition.',
  ask: {q: 'You want to turn a page of a printed book into text you can edit. Which one do you need?', options: ['Optical character recognition', 'Optical mark recognition', 'Magnetic ink character recognition'], why: 'Characters are letters, numbers and symbols.'}},
'cs-output-pick': {
  lines: ['An <b>output device</b> gives something to the user. It can be something to see, hear, touch or hold.',
    'To choose one, ask which sense the user has free, and whether they need to keep what comes out.'],
  eg: 'A smoke alarm makes a noise, because you might be asleep. A picture would be no use.',
  ask: {q: 'A phone in your pocket has to tell you about a message without making a sound. What should it use?', options: ['Vibration', 'A ringtone', 'A brighter screen', 'A printer'], why: 'You can’t see it and it must be silent, so that leaves touch.'}},

/* ---------- question types that had no card of their own ---------- */
'cs-status-register': {
  lines: ['Most registers hold one number. The <b>status register</b> is different: each of its bits is a separate yes or no, called a <b>flag</b>.',
    'After each sum, the ALU sets the flags. One says “was that zero?” Another says “was that negative?” Later instructions can look.'],
  eg: '<pre>            zero   negative\n6 − 2        0        0\n6 − 6        1        0\n6 − 9        0        1</pre>',
  ask: {q: 'What in a car is most like the status register?', options: ['The row of warning lights', 'The steering wheel', 'The fuel tank', 'The engine'], why: 'Each light is on or off and tells you one thing about how the car is doing.'}},
'cs-xor-trace': {
  lines: ['<b>XOR</b> compares two bits. It gives 1 if they are different, and 0 if they are the same.',
    'With a row of bits, do each column by itself. Nothing is carried over.'],
  eg: '<pre>0 1 0 1\n0 0 1 1\n-------\n0 1 1 0</pre>',
  ask: {q: 'A light on the stairs has a switch at the top and one at the bottom. It is on only when the switches are set differently. Both are now up. What is the light doing?', options: ['It is off', 'It is on', 'It is flashing'], why: 'The two are the same, so XOR gives 0.'}},
'cs-parallel-rewrite': {
  lines: ['Two lines can run at the same time if neither one uses a value that the other works out.',
    'To make a chain of lines <b>independent</b>, write each one using only values you had at the start.'],
  eg: '<pre>g = h + i\nk = g * 2     waits for g\nk = h * 2     does not wait</pre>',
  ask: {q: 'Sam makes the sandwiches. Which job can Ali do without waiting for Sam?', options: ['Pour the drinks', 'Cut the sandwiches in half', 'Wrap the sandwiches', 'Taste a sandwich'], why: 'The other three all need something Sam has not finished.'}},
'cs-speedup-discuss': {
  lines: ['A <b>speed-up</b> of 3 means three times as fast. To read a table of them, look down a column, then across a row.',
    'Down a column shows what more processors do. Across a row shows what changing the program does.',
    'Then say why, and use numbers from the table.'],
  eg: 'One wall takes 4 hours to paint and 1 hour to dry. More painters cut the 4. Nobody can cut the 1.',
  ask: {q: 'Tips in a jar go 10, 18, 19, 19 as more staff are added. What is the best comment?', options: ['It rises at first and then hardly changes', 'It doubles every time', 'It falls as staff are added', 'It rises by the same amount each time'], why: 'Say the shape, then quote a number that shows it.'}},
'cs-render-why': {
  lines: ['A film is a long run of still pictures called <b>frames</b>. In an animated film, a computer has to draw every one.',
    'Drawing a finished picture is called <b>rendering</b>. It has to work out how light falls on everything you can see.'],
  eg: 'One frame may take an hour. A 90 minute film would keep a single computer busy for years.',
  ask: {q: 'A class has to colour in 300 posters by tomorrow. What helps most?', options: ['Giving everybody a few posters each', 'Giving one person a better pen', 'Doing them in alphabetical order', 'Asking one person to start early'], why: 'Nobody has to wait for anybody else’s poster.'}},
'cs-parallel-develop': {
  lines: ['One cook follows a recipe from top to bottom. With four cooks, somebody has to plan who does what, and make sure two of them don’t salt the same soup.',
    'Programs are the same. The parts may finish in a different order each time, so a fault can come and go.'],
  eg: 'Two people edit the same shopping list on paper copies. Each adds one thing. Whichever copy is kept, one thing is missing.',
  ask: {q: 'Your tap drips, but never when the plumber is there. Why is it hard to mend?', options: ['The plumber can’t see it go wrong', 'The tap is too cold', 'The plumber has too many tools', 'Taps can only be mended once'], why: 'Faults that come and go are the hardest kind.'}},
'cs-why-secondary': {
  lines: ['RAM is the desk you work at. <b>Secondary storage</b> is the cupboard: hard disks, solid state drives and discs.',
    'You can’t work inside the cupboard, but it is roomy, and things are still there after you lock up and go home.'],
  eg: 'Open a photo and it is copied from the drive into RAM. Close it and the one on the drive is still there.',
  ask: {q: 'Your desk is cleared every night. Where should a half finished project go?', options: ['In the cupboard', 'On the desk', 'On somebody else’s desk'], why: 'Only the cupboard is left alone overnight.'}},
'cs-storage-justify': {
  lines: ['Some questions ask you to choose and then <b>justify</b>, which means give reasons for this job.',
    'Name one kind of storage. Then take two facts from the question and say how your choice deals with each.'],
  eg: '“I’d take a bike, because the path is too narrow for a car and there is nowhere to park.” One choice, two reasons from the situation.',
  ask: {q: 'You choose boots for a walk over wet, rocky ground. Which reason would get the mark?', options: ['They grip on wet rock', 'They are nice boots', 'They were in the shop', 'Everybody wears boots'], why: 'It uses a fact from the question. The others would fit any walk.'}},
'cs-qr-uses': {
  lines: ['A QR code just holds text. What happens next depends on how the text begins.',
    'If the phone sees it is a certain kind of thing, it offers to do the right job with it.'],
  eg: 'Text that starts https: makes the phone offer to open a web page.',
  ask: {q: 'A QR code has nothing in it but the words “Hello Sam”. What does the phone do?', options: ['Shows the words', 'Opens a website', 'Plays a sound', 'Says the code is broken'], why: 'It is plain text, so there is nothing to do but show it.'}},
});
