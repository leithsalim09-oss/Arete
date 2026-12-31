// Learn screens for Data representation: what a card shows the first time it is met, before any question. Nothing here is marked.
Object.assign(LEARN, {
/* ---------- whole numbers ---------- */
'cs-bit-byte-word': {
  lines: ['Everything in a computer is made of tiny switches that are off or on, written 0 or 1. We group them to make them useful.', 'You need three sizes of group: <b>bit</b>, <b>byte</b> and <b>word</b>. The third is the odd one out, because it depends on the computer.'],
  eg: 'Letter, line, page. A letter and a line are much the same in any book. How much fits on a page depends on the book.',
  ask: {q: 'A light is off or on. How many different things can one light say?', options: ['2', '1', '10'], why: 'Off is one message and on is the other.'}},
'cs-convert': {
  lines: ['We count in tens, which is <b>denary</b>. Computers count in twos, which is <b>binary</b>. <b>Hexadecimal</b> counts in sixteens, using A to F for ten to fifteen.', 'In each one, every column is worth more than the one to its right: 10 times, 2 times, or 16 times.'],
  eg: '<pre>binary   8 4 2 1\n         1 1 0 1  =  8 + 4 + 1  =  13  =  D</pre>',
  ask: {q: 'You have one £8 token, one £2 token and one £1 token. How much is that?', options: ['£11', '£821', '£12'], why: '8 + 2 + 1. Reading binary is only adding up tokens.'}},
'cs-why-hex': {
  lines: ['Long rows of 0s and 1s all look the same. People lose their place.', '<b>Hexadecimal</b> is a second way to write the same value, for people to use. The computer never sees it.'],
  eg: 'Web colours are written this way. #FF0000 is red.',
  ask: {q: 'Why is a phone number written 07700 900123 and not in one long run?', options: ['Our eyes manage small groups', 'Phones need the gap', 'It costs less to ring'], why: 'The gap is there for people, not for the phone.'}},
'cs-bin-add': {
  lines: ['Adding in binary is just like adding on paper: start on the right and carry to the left. You only ever meet four sums.', 'Show the carries in a row of their own. The exam gives a mark for them.'],
  eg: '<pre>  0101    5\n+ 0110    6\n  1000    carries\n= 1011    11</pre>',
  ask: {q: 'On paper, 7 + 5 in the units column. What do you do?', options: ['Write 2 and carry 1', 'Write 12 in one column', 'Write 1 and carry 2'], why: 'The column can only hold one digit, so the rest moves left.'}},
'cs-hex-add': {
  lines: ['In hexadecimal a column can hold up to fifteen, written F. You only carry when you reach sixteen.', 'So work out the sum in your head as normal. If it is 16 or more, take away 16, write what is left, and carry 1.'],
  eg: '<pre>  7\n+ B     7 + 11 = 18\n= 12    18 is one 16 and 2 over</pre>',
  ask: {q: 'Eggs come in boxes of 16. You have 21 eggs. How do you pack them?', options: ['1 box and 5 left over', '2 boxes and 1 left over', '1 box and 11 left over'], why: '21 − 16 = 5.'}},
'cs-int-range': {
  lines: ['Each extra bit doubles the number of patterns you can make. With n bits there are 2<sup>n</sup>.', '<b>Unsigned</b> means no negatives, so all of them count up from 0. In <b>two’s complement</b>, half of them are used for negatives.'],
  eg: '<pre>4 bits           16 patterns\nunsigned          0 to 15\ntwo’s complement  −8 to 7</pre>',
  ask: {q: 'A lift has 10 buttons. The lowest floor is 0. What is the highest?', options: ['9', '10', '11'], why: 'Zero uses up one of the buttons.'}},
'cs-sign-magnitude': {
  lines: ['Computers have no minus sign, only bits. So a bit has to do that job.', 'In <b>sign and magnitude</b> the first bit is the sign, and <b>magnitude</b> means the size of the number, written as normal.'],
  eg: '<pre>0 0000101   +5\n1 0000101   −5</pre>',
  ask: {q: 'A bank statement prints red for money you owe and black for money you have. £20 is in red. What is the size of the amount?', options: ['£20', '−£20', '£0'], why: 'The colour is the sign. The size is the same either way.'}},
'cs-twos-how': {
  lines: ['<b>Two’s complement</b> is the way real computers store negatives. There is a fixed recipe for turning a number into its negative.', 'The recipe also works backwards: do it again and you are back where you started.'],
  eg: '<pre>00000011    3\n11111100    switched\n11111101    −3</pre>',
  ask: {q: 'A light switch is on. You flip it, then flip it again. Now what?', options: ['It is on', 'It is off', 'It is broken'], why: 'Doing the same swap twice undoes it.'}},
'cs-neg-16': {
  lines: ['This is the same recipe for a negative number as before, in a wider box of 16 bits.', 'The one trap is the empty space on the left. Fill it before you start, and not after.'],
  eg: '<pre>12 in 8 bits    00001100\n12 in 16 bits   00000000 00001100</pre>',
  ask: {q: 'A form has 6 boxes for a number, and yours is 42. How do you fill all six?', options: ['000042', '420000', '424242'], why: 'Zeros on the left do not change the value.'}},
'cs-sign-vs-twos': {
  lines: ['There are two ways to write a negative number in bits. In one, the first bit is only a minus sign. In the other, the first bit is worth a big negative amount.', 'Computers use the second. Try adding 1 and −1 in each and you will see why.'],
  eg: '<pre>                  0001 + 1001\nsign and magnitude   1010, which is −2\n                  0001 + 1111\ntwo’s complement     0000, with a carry</pre>',
  ask: {q: 'What should 1 + (−1) come to?', options: ['0', '−2', '2'], why: 'One of the two systems gets that wrong.'}},
'cs-twos-add': {
  lines: ['Once a negative number is in <b>two’s complement</b>, you add it like any other. There are no new rules.', 'You may get an extra 1 that falls off the left end. Ignore it.'],
  eg: '<pre>  00000111    7\n+ 11111101   −3\n= 00000100    4, and a 1 fell off</pre>',
  ask: {q: 'You have £54 and a bill for £29. Which sum gives what is left?', options: ['54 + (−29)', '54 + 29', '−54 + (−29)'], why: 'Taking away is the same as adding a negative.'}},
'cs-twos-subtract': {
  lines: ['A processor has a circuit that adds. It does not need another one to subtract.', 'It turns the second number into its negative and then adds. You do the same on paper.'],
  eg: '10 − 3 is the same as 10 + (−3).',
  ask: {q: 'Which of these is the same as 8 − 6?', options: ['8 + (−6)', '−8 + 6', '6 − 8'], why: 'Keep the first number and turn the second one round.'}},
'cs-overflow': {
  lines: ['A <b>register</b> is a small store with a fixed number of bits. If a sum needs more, there is nowhere to put them.', 'That is <b>overflow</b>. The computer may carry on without telling you.'],
  eg: 'An old car’s mileage counter has five wheels. After 99999 miles it reads 00000.',
  ask: {q: 'You pour 2 litres into a 1 litre jug. How much is in the jug?', options: ['1 litre', '2 litres', 'None'], why: 'The jug can’t hold it, and the rest is on the floor.'}},
/* ---------- shifts ---------- */
'cs-left-shift': {
  lines: ['A <b>shift</b> slides all the bits along by one or more places. Gaps are filled with 0s.', 'In denary, sliding 37 one place left gives 370, ten times as big. In binary each column is worth twice the one on its right.'],
  eg: '<pre>0101    5\n1010    10</pre>',
  ask: {q: 'In denary, you slide 6 two places left. What do you get?', options: ['600', '60', '66'], why: 'Ten times, and then ten times again.'}},
'cs-arith-right': {
  lines: ['Sliding bits to the right makes a number smaller. With a negative number, take care: the bit at the front says it is negative.', 'So an <b>arithmetic shift</b> fills the gap with a copy of that front bit.'],
  eg: '<pre>1010    −6\n1101    −3</pre>',
  ask: {q: 'You owe £40 and pay off half. What is your balance?', options: ['−£20', '£20', '−£80'], why: 'Half of a debt is still a debt.'}},
'cs-logical-arith': {
  lines: ['When bits slide right, a gap opens on the left. What goes in it depends on what the bits mean.', 'If they are only a pattern, use a <b>logical</b> shift. If they are a signed number, use an <b>arithmetic</b> shift.'],
  eg: '<pre>start        1001\nlogical      0100\narithmetic   1100</pre>',
  ask: {q: 'A row of lamps shows a pattern, and you slide it along. Which lamp comes on at the empty end?', options: ['None, it stays dark', 'A copy of the first lamp', 'All of them'], why: 'It is only a pattern, so nothing has to be kept.'}},
'cs-bitmap-shift': {
  lines: ['A small black and white picture can be stored as rows of bits, 1 for ink and 0 for blank. This is a <b>bitmap</b>.', 'Sliding the bits slides the picture. A <b>circular shift</b> takes what falls off one end and puts it back on at the other.'],
  eg: '<pre>start           1000 0110\ncircular left   0000 1101</pre>',
  ask: {q: 'On a sushi conveyor belt, a plate leaves on the right. Where do you see it next?', options: ['Coming in from the left', 'Nowhere', 'In the middle'], why: 'It goes round, and nothing is lost.'}},
'cs-shift-code': {
  lines: ['Programs often use shifts to multiply or divide by 2, 4, 8 and so on, as they are very quick.', '<b>&lt;&lt;</b> points left and <b>&gt;&gt;</b> points right. The number after it says how many places. Replace each one with a sum, then trace as normal.'],
  eg: '<pre>3 &lt;&lt; 2   is 3 × 4 = 12\n12 &gt;&gt; 1  is 12 ÷ 2 = 6</pre>',
  ask: {q: 'You share 11 sweets between 2 people, with no cutting. How many does each one get?', options: ['5', '5.5', '6'], why: 'The odd one is left over. Shifting right drops it in the same way.'}},
/* ---------- numbers with a point ---------- */
'cs-fixed-point': {
  lines: ['Binary can have a point as well. After it, the columns are worth a half, a quarter, an eighth, and so on.', 'In <b>fixed point</b>, everyone agrees where the point goes, so it never needs to be stored.'],
  eg: '<pre>4 2 1 . 0.5 0.25\n1 0 1 .  1   1     =  5.75</pre>',
  ask: {q: 'Half a pizza and a quarter of a pizza. How much is that?', options: ['0.75 of a pizza', '0.6 of a pizza', '0.24 of a pizza'], why: '0.5 + 0.25 = 0.75.'}},
'cs-fp-decode': {
  lines: ['<b>Floating point</b> stores a number in two parts. The <b>mantissa</b> holds the digits, and the <b>exponent</b> says how far to move the point.', 'If the exponent is positive, move the point right.'],
  eg: '<pre>0.1100000  0010\nexponent 2, so move two places\n011.00000  =  3</pre>',
  ask: {q: 'In 4.2 × 10<sup>3</sup>, what does the small 3 tell you?', options: ['How far the point moves', 'How many digits there are', 'What to add on'], why: '4.2 becomes 4200. Floating point is the same idea in binary.'}},
'cs-fp-decode-neg': {
  lines: ['If the mantissa starts with 1, the number is negative. That first 1 is worth −1, and the bits after the point are added to it.', 'Then use the exponent as before: each step doubles the value.'],
  eg: '<pre>1.1000000  0001\n−1 + 0.5 = −0.5\ndoubled once = −1</pre>',
  ask: {q: 'You owe £1 and find 25p. What do you have?', options: ['−£0.75', '£1.25', '−£1.25'], why: 'A debt of one, with a bit added back.'}},
'cs-fp-encode': {
  lines: ['Now go the other way, from an everyday number to floating point.', 'Write it in binary, then slide the point until it sits just before the first 1. Count your steps, because the <b>exponent</b> has to undo them.'],
  eg: '<pre>5 = 101\n0.101 after 3 steps\nexponent 3 = 0011</pre>',
  ask: {q: 'You write 6300 as 0.63 × 10<sup>?</sup>. What is the missing number?', options: ['4', '3', '2'], why: 'The point moved past four digits.'}},
'cs-fp-encode-neg': {
  lines: ['To store a negative number, pretend it is positive to begin with. Do all of the work.', 'Then turn only the <b>mantissa</b> into its negative. The exponent just says where the point goes, so it stays as it was.'],
  eg: '<pre>+3   0.1100000   exponent 2\n−3   1.0100000   exponent 2</pre>',
  ask: {q: '5000 is 5 × 10<sup>3</sup>. How do you write −5000?', options: ['−5 × 10<sup>3</sup>', '5 × 10<sup>−3</sup>', '−5 × 10<sup>−3</sup>'], why: 'A minus power would make it tiny, not negative.'}},
'cs-is-normalised': {
  lines: ['A floating point number is <b>normalised</b> when its first digit that means anything sits right after the point.', 'You can check at a glance: look at the first two bits of the mantissa. If they are the same, it isn’t normalised.'],
  eg: '<pre>0.1…   yes\n1.0…   yes\n0.0…   no\n1.1…   no</pre>',
  ask: {q: 'Which of these pairs is made of two different things?', options: ['Salt and pepper', 'Salt and salt', 'Pepper and pepper'], why: 'That is the whole test: the first two must differ.'}},
'cs-why-normalise': {
  lines: ['The same number can be written with the point in different places. <b>Normalising</b> means agreeing on just one place.', 'The mantissa has a fixed number of bits. If some are spent on 0s at the front, there are fewer for the rest.'],
  eg: '<pre>4 boxes:   0 0 3 7      only two useful digits\n4 boxes:   3 7 1 5      all four useful</pre>',
  ask: {q: 'You have 5 boxes to write a long number in. What would be silly?', options: ['Starting with 000', 'Starting with its first digit', 'Using all the boxes'], why: 'Those boxes could have held digits that matter.'}},
'cs-mantissa-exponent': {
  lines: ['A floating point number has a fixed number of bits to share between its two parts. Give one part more and the other gets less.', 'The <b>mantissa</b> is the digits. The <b>exponent</b> is how far the point can travel.'],
  eg: 'You have ten characters to describe a distance. “3.14159265” or “3 × 10^99”: lots of digits, or lots of reach.',
  ask: {q: 'You split £10 between lunch and the bus. Lunch gets more. What happens to the bus money?', options: ['It goes down', 'It goes up', 'It stays the same'], why: 'The total is fixed, so there is always a trade.'}},
'cs-fixed-float': {
  lines: ['Two ways to store numbers with a point. In <b>fixed point</b> it never moves. In <b>floating point</b> an exponent moves it.', 'Compare them on two things: how big and small the numbers can get, and how far apart neighbouring values are.'],
  eg: 'A 30 cm ruler has marks every millimetre. A road map covers a country, but you can’t measure a coin with it.',
  ask: {q: 'You are measuring a screw. Which do you pick up?', options: ['The ruler', 'The road map', 'A globe'], why: 'It covers less, but you know how good it is.'}},
'cs-int-float': {
  lines: ['An <b>integer</b> is a whole number. <b>Floating point</b> is for numbers that need a point, or that are enormous.', 'Neither is always best. Think about what each one can hold, and what it might get slightly wrong.'],
  eg: 'Your age in years is an integer. Your height in metres isn’t.',
  ask: {q: 'You count the chairs in a hall. Could the answer be 41.5?', options: ['No', 'Yes', 'Only in a big hall'], why: 'Counting gives whole numbers.'}},
'cs-float-tradeoff': {
  lines: ['When a question asks for one good side and one bad side, give two clear sentences.', 'For <b>floating point</b>, ask yourself: what can I store now that I couldn’t before? And what have I given up?'],
  eg: '“A van carries much more than a bike. But it uses fuel and is hard to park.”',
  ask: {q: 'Which sentence gives a bad side of a big umbrella?', options: ['It is awkward to carry', 'It keeps you dry', 'It is an umbrella'], why: 'Say what it costs you, not just what it is.'}},
'cs-not-exact': {
  lines: ['Try writing a third as a decimal: 0.3333… You run out of paper. Binary has the same trouble, but with different numbers.', 'After a binary point you only have a half, a quarter, an eighth and so on to build with.'],
  eg: 'In money, you can make 75p from a 50 and a 20 and a 5. You can’t make 7½p.',
  ask: {q: 'You have weights of 8 g, 4 g, 2 g and 1 g. Which of these can’t you make?', options: ['5.3 g', '5 g', '12 g'], why: 'None of your weights gives you the .3.'}},
'cs-nearest-stored': {
  lines: ['If a number won’t fit, the computer stores the nearest one that does. The gap between them is the <b>absolute error</b>.', 'Is 1 cm a big mistake? It is on a coin, but not on a road. The <b>relative error</b> compares the gap with the size of the real number.'],
  eg: '<pre>real 20, stored 19\nabsolute error   1\nrelative error   1 ÷ 20 = 5%</pre>',
  ask: {q: 'You guess a £100 coat costs £90, and a £12 cap costs £2. Which guess is worse, for its size?', options: ['The cap', 'The coat', 'They are equal'], why: 'Both are £10 out, but £10 is most of the cap.'}},
'cs-trunc-vs-round': {
  lines: ['Sometimes a number has too many digits to store and has to be made shorter. There are two ways.', '<b>Truncating</b> is the lazy one. <b>Rounding</b> takes a moment to think first. The binary rule is simpler than the denary one, because a digit can only be 0 or 1.'],
  eg: '<pre>4.79 with one decimal place\ntruncated   4.7\nrounded     4.8</pre>',
  ask: {q: 'You turned 17 eleven months ago. Asked your age, you say 17. What have you done?', options: ['Truncated it', 'Rounded it', 'Doubled it'], why: 'You are closer to 18, but you dropped the months.'}},
'cs-trunc-round': {
  lines: ['Here you shorten a number both ways and work out how far off each one is.', 'The <b>absolute error</b> is the size of the gap, never negative. Whichever has the smaller gap is better for that number.'],
  eg: '<pre>real 0.75, shortened to 0.5\nerror = 0.75 − 0.5 = 0.25</pre>',
  ask: {q: 'A bus is due at 3.00. One comes at 2.58 and one at 3.05. Which is closer to the time?', options: ['The one at 2.58', 'The one at 3.05', 'Both the same'], why: '2 minutes against 5. Early or late doesn’t matter, only the gap.'}},
'cs-underflow': {
  lines: ['You know what happens when a number gets too big. There is trouble at the other end as well.', 'A number can be so tiny that there is no pattern for it. That is <b>underflow</b>. It isn’t about negative numbers.'],
  eg: 'Bathroom scales show whole kilograms. Put a feather on them.',
  ask: {q: 'On those scales, what do you read for the feather?', options: ['Nothing at all', 'Its true weight', 'An enormous weight'], why: 'The feather is real, but the scales can’t show it.'}},
/* ---------- text and types ---------- */
'cs-charset-what': {
  lines: ['A computer can’t store the letter A. It can only store numbers. So people drew up a list saying which number stands for which letter.', 'That list is called a <b>character set</b>. A <b>character</b> is anything you can type, even a space.'],
  eg: '<pre>H   i   !\n72  105 33</pre>',
  ask: {q: 'Two spies use a code where 1 means A, 2 means B. One loses the list. What can they still do?', options: ['Read none of the messages', 'Read all of the messages', 'Read only the short ones'], why: 'Numbers mean nothing until you both have the same list.'}},
'cs-unicode': {
  lines: ['The first list of letters for computers was <b>ASCII</b>. It was made in America, in the 1960s, for English.', '<b>Unicode</b> came later and has room for far more. The cost is that each character can take up more space.'],
  eg: '<pre>A    U+0041\nЖ    U+0416\n€    U+20AC</pre>',
  ask: {q: 'A typewriter made in London has no key for ñ. Why?', options: ['It was made for English', 'It is broken', 'ñ is too wide'], why: 'You only get what the maker thought of.'}},
'cs-text-storage': {
  lines: ['Text takes up space, and you can work out how much. Count the characters, then multiply by how much each one takes.', 'Anything you can type counts, even if you can’t see it.'],
  eg: '<pre>“a cat”   5 characters\nat 2 bytes each = 10 bytes</pre>',
  ask: {q: 'A sign maker charges £3 for each letter. What does EXIT cost?', options: ['£12', '£3', '£7'], why: '4 × 3 = 12.'}},
'cs-types-storage': {
  lines: ['Before you store something, you tell the computer what kind of thing it is. That is its <b>data type</b>.', 'There are five to know: <b>integer</b>, <b>real</b>, <b>Boolean</b>, <b>character</b> and <b>string</b>. The type decides how much room it gets.'],
  eg: 'A string is a row of characters, like beads on a thread: “Leeds”.',
  ask: {q: 'You pack an egg, a book and a coat. Why not use the same box for each?', options: ['They need different amounts of room', 'They are different colours', 'Boxes are cheap'], why: 'It is the same with data: the kind of thing decides the space.'}},
'cs-type-choice': {
  lines: ['To pick a <b>data type</b>, don’t ask what the data looks like. Ask what you will do with it.', 'If you would never add it up, it isn’t really a number, even if it is made of digits.'],
  eg: 'A house number: nobody adds house numbers together, and some are 14A.',
  ask: {q: 'Would it ever make sense to double your bus route number?', options: ['No, it is just a name', 'Yes, to get there sooner', 'Only for even numbers'], why: 'It has digits, but it isn’t an amount of anything.'}},
});
