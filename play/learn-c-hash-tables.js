// Learn screens for Hash tables: what a card shows the first time it is met, before any question. Nothing here is marked.
Object.assign(LEARN, {
'cs-c1-key-value': {
  lines: ['Some lists are for looking things up. You know one half, and you want the other half back.', 'The half you know is the <b>key</b>. The half you get back is the <b>value</b>. A hash table keeps the two together and can jump right to them.'],
  eg: 'A cloakroom. You hand over ticket 58 and get your coat. The ticket is the key and the coat is the value.',
  ask: {q: 'In a hash table of pets and their ages, you look up Rex. What do you get back?', options: ['His age', 'His owner', 'Every pet’s name'], why: 'You put in the name and the age comes out.'}},
'cs-c1-hash-update': {
  lines: ['In code, you point at one entry in a hash table with the table’s name, then the key in square brackets.', 'Put an equals sign after it to give that entry something new. If the key is not there yet, this adds it.'],
  eg: '<pre>pets["Rex"] = 6\nOUTPUT pets["Rex"]     shows 6</pre>',
  ask: {q: 'Next, this runs: <b>pets["Rex"] = 7</b>. How many entries does Rex have?', options: ['One', 'Two', 'Seven'], why: 'The new number takes the place of the old one.'}},
'cs-hash-purpose': {
  lines: ['<b>Hashing</b> means putting something through a set sum that chews it up and hands back a short code.', 'Feed in the same thing and you get the same code. That makes the code handy as a label, or as a place to keep something.'],
  eg: 'Hash “cat” and you might get 4F9A. Hash a whole film and you might get 81C2.',
  ask: {q: 'You hash “cat” again next year. What do you get?', options: ['4F9A', '81C2', 'A brand new code'], why: 'Same thing in, same code out.'}},
'cs-hash-ascii': {
  lines: ['A computer stores each letter as a number, called its <b>ASCII</b> code. So a word can be added up.', '<b>MOD</b> means what is left over after dividing. It brings a big total down to a small position in the table.'],
  eg: 'The key HI, with 10 positions. H is 72 and I is 73.<pre>72 + 73 = 145\n145 MOD 10 = 5     store HI at 5</pre>',
  ask: {q: 'What is 17 MOD 5?', options: ['2', '3', '12'], why: '5 goes into 17 three times. That makes 15, with 2 left.'}},
'cs-hash-collision': {
  lines: ['Many keys, few places. Sooner or later two of them are sent to one spot. That is a <b>collision</b>.', 'It is normal, and nothing is lost. The table only needs a rule for where the late one goes.'],
  eg: 'You have a seat number at the cinema, but somebody is sitting there. You both still want to see the film.',
  ask: {q: 'What should never happen when two keys clash?', options: ['One wipes out the other', 'Both are kept', 'A rule decides'], why: 'Both records matter, so both have to stay.'}},
'cs-hash-search': {
  lines: ['To find a key again, do just what was done to store it. Go to its home first.', 'If a stranger is living there, your key may have been moved along. So walk on until you meet it, or until you can be sure it never came.'],
  eg: 'Your parking space was taken, so you used the first gap after it. Later, you look in your own space, then walk along the row.',
  ask: {q: 'Where do you start looking?', options: ['The key’s own home', 'The top of the table', 'The last key added'], why: 'Most keys are still at home, so that is the quickest place to try.'}},
'cs-hash-bad': {
  lines: ['A hash should scatter keys all over the table. If every key has a part in common, a poor choice of sum keeps that part and throws the useful part away.', 'To test one, work out two or three keys and see what looks alike.'],
  eg: 'Position = key MOD 10.<pre>key 120 → 0\nkey 340 → 0\nkey 770 → 0</pre>',
  ask: {q: 'Where will key 910 go?', options: ['0', '9', '1'], why: 'It leaves nothing over either. They are all piling up.'}},
'cs-hash-better': {
  lines: ['If a hash lumps keys together, look at the keys themselves. Which part is the same in all of them?', 'That part is dead weight. Leave it out, and do your sum on the part that differs.'],
  eg: 'Sorting a class into groups by school name is hopeless, as it is one school. Sorting by surname works.',
  ask: {q: 'Every car in a car park is a Ford. What would help you find yours?', options: ['Its number plate', 'Its make', 'Its number of wheels'], why: 'Use what is different.'}},
'cs-mid-square': {
  lines: ['One way to hash is to <b>square</b> the key, which means times it by itself, then keep the two digits in the centre.', 'Write the square with six digits first, with zeros in front if it is short. Otherwise you cannot tell where the centre is.'],
  eg: 'The key 215.<pre>215 × 215 = 46225\nsix digits  04 62 25\nhash           62</pre>',
  ask: {q: 'Why did a 0 go on the front of 46225?', options: ['It only had five digits', 'It ended in 5', 'It was an odd number'], why: 'One zero makes it six.'}},
'cs-last-digits': {
  lines: ['When you multiply, the last digit of the answer comes from the last digits you started with. The front of the number has no say in it.', 'So the tail of a square carries very little news about the key.'],
  eg: '<pre> 4 × 4  = 16\n14 × 14 = 196\n24 × 24 = 576</pre>All three end in 6.',
  ask: {q: 'What will 34 × 34 end in?', options: ['6', '4', '8'], why: 'It ends in 4 like the others, so its square ends in 6 too.'}},
'cs-good-hash': {
  lines: ['Some hashes are better than others. Ask what you want from the table: to put things away and get them back with no waiting and no fuss.', 'Anything that makes keys pile up, or wastes time, makes a hash worse.'],
  eg: 'A post room with 26 pigeonholes, sorted by first letter. The S box is stuffed and the X box is bare.',
  ask: {q: 'Why is first letter a weak choice there?', options: ['Some letters are much more common', 'There are only 26 letters', 'Letters cannot be sorted'], why: 'Lots of names start with S and hardly any with X.'}},
});
