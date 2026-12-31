// Learn screens for Cyber security: what a card shows the first time it is met, before any question. Nothing here is marked.
Object.assign(LEARN, {
/* ---------- threats ---------- */
'cs-data-dangers': {
  lines: ['<b>Personal data</b> is anything about a living person who can be picked out. Shops, schools and apps hold a lot of it on you.', 'Think like the person who took it. What could you do with each piece? Then think what that does to its owner.'],
  eg: 'Your date of birth, first school and pet’s name. Harmless? They are also the answers to your security questions.',
  ask: {q: 'Why might a thief want a list of who is on holiday this week?', options: ['Those homes are empty', 'To send them a postcard', 'To book the same hotel'], why: 'A dull fact can be worth a lot to the wrong person.'}},
'cs-malicious': {
  lines: ['Data gets damaged in two ways: somebody meant it, or nobody did. <b>Malicious</b> means on purpose, to do harm.', 'It matters because the cures differ. You keep out the first sort of person. The second sort you forgive, and make it easy to undo.'],
  eg: 'Someone kicks over your sandcastle, or the sea washes it away.',
  ask: {q: 'You trip and spill your tea on a friend’s essay. Which is it?', options: ['Accidental', 'Malicious', 'Both of them'], why: 'You did it, but you did not mean to.'}},
'cs-attack-kinds': {
  lines: ['Attackers have a few favourite tricks. Each one goes for a different weak spot.', 'Some wear a system down, some slip orders into it, some just keep trying the handle, and some go for the person at the desk instead.'],
  eg: 'A shop: a mob blocks the door, a thief tries a hundred keys, and a con man says he is from head office.',
  ask: {q: 'Which of those three needs no tools at all?', options: ['The con man', 'The thief with keys', 'Neither of those'], why: 'All he needs is somebody who believes him.'}},
'cs-malware-types': {
  lines: ['<b>Malware</b> is any software made to do harm. The types are named by how they get about or what they are after.', 'For each, ask two things. Does it need a person to help it along? And does it hide what it is?'],
  eg: 'A cold you catch by sharing a cup, a rumour that runs round school on its own, and a gift with something nasty in it.',
  ask: {q: 'An old army climbed into a wooden horse and left it as a present. How did it get into the city?', options: ['The people took it in', 'It broke the gate', 'It flew over the wall'], why: 'They thought it was something nice. One type of malware is named after that horse.'}},
'cs-malware-entry': {
  lines: ['<b>Malware</b>, software made to do harm, can’t just appear. It has to come in through a door, and most of the time somebody opens it.', 'List the ways anything at all gets onto a computer. Every one of them is a way in.'],
  eg: 'Mud in a house. It came in on shoes, on the dog, or through a window that was left open.',
  ask: {q: 'A computer has no network and nothing is ever plugged into it. How likely is malware?', options: ['Very unlikely', 'Very likely', 'Certain'], why: 'All the doors are shut.'}},
'cs-malware-protect': {
  lines: ['No single thing keeps out all <b>malware</b>, which is software made to do harm. So people use layers.', 'Go through them in order: stop it at the edge, spot it if it gets in, give people good habits, and be ready for the day it all fails.'],
  eg: 'A castle has a moat, a wall, guards, and a tunnel out at the back.',
  ask: {q: 'The moat is deep, but someone inside lowers the bridge for a stranger. What was the weak spot?', options: ['A person', 'The moat', 'The wall'], why: 'So part of any plan has to be about people.'}},
'cs-phishing': {
  lines: ['It is hard to break into a bank. It is easier to ask you for the key. That is <b>phishing</b>.', 'It works by dressing up as someone you know, and then rushing you so that you don’t stop to think.'],
  eg: 'A man in a hi-vis jacket knocks. “Water board, love, can I come in? It’s urgent.”',
  ask: {q: 'What should you do about the man in the jacket?', options: ['Ring the water board yourself', 'Let him in, as it is urgent', 'Believe the jacket'], why: 'Use a number that you found, and not one that he gives you.'}},
'cs-hats': {
  lines: ['<b>Hacking</b> means getting into a computer system. The same skills can be used for good or bad.', 'In old cowboy films, the hero wore a white hat and the villain wore a black one. The names come from there.'],
  eg: 'Two people pick the same lock on the same night. One will be paid by the owner, and one will be chased by the police.',
  ask: {q: 'What would you look at to tell those two apart?', options: ['Whether the owner knew', 'How quickly they did it', 'Which tools they used'], why: 'From the outside, they look just the same.'}},
'cs-pen-test': {
  lines: ['How do you know your locks are any good? One way is to wait for a burglar. A better one is to hire somebody to have a go.', 'That is <b>penetration testing</b>. Say who does it, what they are looking for, and what comes of it.'],
  eg: 'A football team plays a practice game on Wednesday, so that Saturday goes better.',
  ask: {q: 'The practice game goes badly. Is that a waste of time?', options: ['No, now they know what to work on', 'Yes, they should not have played', 'Yes, as they lost the game'], why: 'Better on Wednesday than on Saturday.'}},
/* ---------- keeping people out ---------- */
'cs-access-levels': {
  lines: ['Not everyone who works somewhere should be able to open everything. An <b>access level</b> says what a user may see and what they may do.', 'So there are two questions for each person. What do they need to look at? And do they need to alter it?'],
  eg: 'Hotel keys. A guest’s opens one door, a cleaner’s opens a floor, and the manager’s opens them all.',
  ask: {q: 'A guest’s key is lost. Why is that not a disaster?', options: ['It opens so little', 'It is easy to find', 'It can’t open any door'], why: 'The less a key opens, the less harm it can do.'}},
'cs-password-rules': {
  lines: ['Left alone, people choose “password” and use it for everything. So a system has to insist.', 'There are two sides to this. Make it hard to guess, and make guessing hard. Good rules have a number in them, so a computer can check them.'],
  eg: '“Be sensible” is no rule for a computer. “Four or more” is.',
  ask: {q: 'Which of these could a computer check?', options: ['It has no spaces in it', 'It is a clever one', 'You will remember it'], why: 'It can look for a space. It can’t judge clever.'}},
'cs-two-factor': {
  lines: ['There are three ways to prove who you are: something you know, something you have, or something you are.', '<b>Two-factor authentication</b> asks for two of those three, and they must not be the same sort.'],
  eg: 'A safe that needs a number and a key. Hearing the number through the wall won’t get you in.',
  ask: {q: 'A safe asks for your birthday and your door number. Is that good enough?', options: ['No, you just know them', 'Yes, one is a date', 'Yes, if you say them fast'], why: 'Whoever overhears one could overhear the other.'}},
'cs-firewall': {
  lines: ['Data comes and goes from a network in small parcels called <b>packets</b>. Most are fine, and some are up to no good.', 'A <b>firewall</b> looks at them as they pass. To describe one, say where it is, what it looks at, and what it does about it.'],
  eg: 'The customs desk at an airport. Bags are looked at, and some don’t get through.',
  ask: {q: 'Someone was born inside the country. Does the customs desk ever check them?', options: ['Not unless they cross', 'Yes, every day', 'Yes, at birth'], why: 'It only sees what goes through. The same is true of a firewall.'}},
'cs-write-protect': {
  lines: ['There are two things you can do with a file: look at it, or change it. Computers treat them separately, as <b>read</b> and <b>write</b>.', 'So you can be given one without the other. That is all <b>write protection</b> is.'],
  eg: 'A museum puts a book in a glass case, open at a page.',
  ask: {q: 'What can’t you do to the book in the case?', options: ['Scribble in it', 'Look at it', 'Learn from it'], why: 'The glass takes away one of the two and leaves the other.'}},
'cs-clerical': {
  lines: ['The best software in the world won’t help if someone leaves a file on a bus. <b>Clerical procedures</b> are habits that staff follow every day.', 'Walk through an office and look at the paper, the desks, the phone and the front door.'],
  eg: 'A café wipes its tables, washes its hands and checks its fridge. Nobody had to buy anything.',
  ask: {q: 'Which of these is a habit, and not a piece of software?', options: ['Tidying your desk at night', 'A virus scanner', 'A firewall'], why: 'A person does it. Those are the ones people forget to write about.'}},
'cs-byod-risks': {
  lines: ['Many firms let staff work on their own phones and laptops. It is cheap, and people like it.', 'But the firm doesn’t own them and can’t see them. Follow one phone through a weekend: where does it go, who holds it and what does it join?'],
  eg: 'You lend your house key to a friend. It is as safe as your friend’s pocket.',
  ask: {q: 'Who decides which games are on your own phone?', options: ['You do', 'Your boss does', 'The phone shop does'], why: 'So your boss can’t know what else came with them.'}},
'cs-byod-measures': {
  lines: ['If staff use their own phones, the firm can’t remove every risk, but it can shrink each one.', 'Don’t write a list at random. Think of a risk first, then say what would make it hurt less.'],
  eg: 'Going out in the rain. Wet head: hat. Wet feet: boots. You don’t wear two hats.',
  ask: {q: 'The risk is that you forget your umbrella on the bus. What would help?', options: ['Your name on the handle', 'A bigger umbrella', 'Thicker boots'], why: 'It answers that risk. The others answer a different one.'}},
'cs-plan-hotel': {
  lines: ['This is the long question on keeping one business safe. It wants two things for each point: what to do, and why.', 'Most people list software. The ones who did well also wrote about people, doors and paper.'],
  eg: '“Shut the gate” gets half way there. “Shut the gate, or the dog gets out” is a full point.',
  ask: {q: 'What does the word “because” do for a point?', options: ['It brings in the reason', 'It makes it longer', 'It makes it polite'], why: 'The question asks why each step matters.'}},
'cs-plan-attacks': {
  lines: ['This is the long question on <b>cyber attacks</b>. It has three parts, and people forget one of them.', 'What it does to one person. What it does to a whole country. And what we can do to stop it.'],
  eg: 'A flood. My sofa is ruined. The town has no water. Next time, we build a wall.',
  ask: {q: 'Six points on your own sofa and none on the town. What happens to the mark?', options: ['It is held down', 'It is full marks', 'It is doubled'], why: 'A part that is missing can’t be made up for by the rest.'}},
/* ---------- cryptography ---------- */
'cs-crypto-why': {
  lines: ['Anything sent over a network passes through machines that you don’t own. You can’t stop people looking.', '<b>Encryption</b> doesn’t hide the message. It scrambles it, using a secret called a <b>key</b>. Think what that does and what it doesn’t.'],
  eg: '<pre>meet at noon   →   phhw dw qrrq</pre>',
  ask: {q: 'You shout a secret across a room in a language only your friend knows. Who hears it?', options: ['Everyone', 'Only your friend', 'Nobody'], why: 'They all hear it. That isn’t the same as getting it.'}},
'cs-sym-asym': {
  lines: ['A <b>key</b> is the secret that scrambles a message, and unscrambles it again. There are two ways to do it.', '<b>Symmetric</b> means the same on both sides. <b>Asymmetric</b> means not the same. Those words tell you most of it.'],
  eg: 'A diary with a little lock. Or a postbox: anyone can drop a letter in, but only the postman can open it.',
  ask: {q: 'Which would you use to let strangers send you secret notes?', options: ['The postbox', 'The diary', 'Neither would work'], why: 'You don’t have to give them anything secret of yours.'}},
'cs-sym-steps': {
  lines: ['Two words you need: <b>plaintext</b> is the message before it is scrambled, and <b>ciphertext</b> is what it looks like after.', 'Tell the story from one end to the other. Who has what, before anything is sent? What happens to the message, and then what undoes it?'],
  eg: '<pre>HELLO  →  KHOOR  →  HELLO</pre>',
  ask: {q: 'In HELLO → KHOOR, which one would a spy on the wire see?', options: ['KHOOR', 'HELLO', 'Both of them'], why: 'Only the scrambled one ever leaves the room.'}},
'cs-enc-proscons': {
  lines: ['Neither kind of <b>encryption</b> is best. Each has one big strength and one big weakness, and they are swapped over.', 'So you only need to ask two things of a situation. How much is there to scramble? And has anybody else got to unscramble it?'],
  eg: 'A bike lock is cheap and quick. A bank vault is neither. You wouldn’t use the vault for a bike.',
  ask: {q: 'You lock your bike and unlock it yourself later. Who else needs a way in?', options: ['Nobody', 'The shop', 'Everyone'], why: 'The easy case is when it is only you.'}},
'cs-sym-why': {
  lines: ['Here you are told a story and asked why <b>symmetric</b> encryption, the sort with one key, is the right choice.', 'Look in the story for two clues: the size of the job, and how long it can take.'],
  eg: 'Moving house, you hire a van. You could carry it all by hand, and you’d be at it until June.',
  ask: {q: 'For one letter, would you hire the van?', options: ['No, it makes no odds', 'Yes, always', 'Yes, if it is heavy'], why: 'The choice only matters when the job is a big one.'}},
'cs-asym-steps': {
  lines: ['In <b>asymmetric</b> encryption everybody has two keys that go together. What one does, only the other can undo.', 'One is handed out to anyone who asks. The other never leaves home. Before you write, decide who must be able to read it at the end.'],
  eg: 'I send out hundreds of open padlocks. You snap one shut on a box and post it to me.',
  ask: {q: 'You have snapped my padlock shut. Can you open the box again?', options: ['No', 'Yes', 'Only on the same day'], why: 'Not even you, who closed it. Think who can.'}},
'cs-digital-signature': {
  lines: ['A message says it is from your bank. How can you tell? A <b>digital signature</b> settles it.', 'It needs a <b>hash</b>, which is a short code worked out from the whole message. Change one letter, and the code comes out quite different.'],
  eg: '<pre>pay £10   →   7f3a\npay £90   →   c218</pre>',
  ask: {q: 'You work out the code for a message and get 7f3a. It should be c218. What do you think?', options: ['Something has been altered', 'All is well', 'The code is too short'], why: 'The same message always gives the same code.'}},
'cs-update-check': {
  lines: ['Your phone is about to let a new program run everything. It had better be sure who wrote it.', 'This is the <b>digital signature</b> idea again, with a company at the other end. Ask which of its two keys the company can use that no fake could.'],
  eg: 'A wax seal on a letter from the king. Anyone can look at the seal. Only he has the ring that makes it.',
  ask: {q: 'Everyone in the land knows what the seal looks like. Does that help a forger?', options: ['No, they don’t have the ring', 'Yes, they can make one easily', 'Yes, it is no longer a secret'], why: 'Being able to check it isn’t being able to make it.'}},
'cs-cipher-code': {
  lines: ['The exam shows you some code and asks what it is for. Say the big idea, not each line.', 'Letters are stored as numbers, so a program can do sums on them. Ask what happens to one letter in the middle, and then to one near the end.'],
  eg: '<pre>A  B  C  ...  Y  Z\n65 66 67      89 90</pre>',
  ask: {q: 'Take 65 and go up by 1. Which letter is that?', options: ['B', 'A', '66'], why: '66 is the number for B.'}},
'cs-caesar': {
  lines: ['Julius Caesar wrote to his generals by moving every letter along the alphabet. That is a <b>Caesar cipher</b>, and how far you move is the <b>shift</b>.', 'Write the alphabet out before you start. Near the end you run out of letters, so go round.'],
  eg: '<pre>shift 1\nC A T\nD B U</pre>',
  ask: {q: 'You get the word DBU and know the shift was 1. What do you do?', options: ['Go back one letter each time', 'Go on one letter each time', 'Read it from right to left'], why: 'You undo whatever was done.'}},
'cs-mod-encrypt': {
  lines: ['Real encryption turns letters into numbers and does sums on them. You only need two buttons: powers and <b>MOD</b>.', 'MOD means the remainder after dividing. Do the power first, then take the remainder. Undoing it is the same, with a different power.'],
  eg: '<pre>2³ MOD 5\n8 MOD 5\n3</pre>',
  ask: {q: '14 sweets are shared by 4 people. How many are left over?', options: ['2', '3', '3.5'], why: '4 × 3 = 12, and 14 − 12 = 2. That is 14 MOD 4.'}},
'cs-dh-process': {
  lines: ['Two people want to use one secret key, but have only a phone line that somebody is listening to. It sounds impossible.', '<b>Diffie-Hellman</b> does it. The trick is a sum that is easy one way and hopeless to undo.'],
  eg: 'Mixing paint. We both start with yellow. I add my secret colour and you add yours, then we swap pots and each add our own again.',
  ask: {q: 'You are given a pot of mixed paint. Can you take the colours apart?', options: ['No', 'Yes, with a spoon', 'Yes, if you wait'], why: 'Easy to mix, hopeless to unmix. That is what beats the listener.'}},
'cs-dh-calc': {
  lines: ['This is <b>Diffie-Hellman</b> with real numbers. You need powers and <b>MOD</b>, the remainder after dividing.', 'Two numbers are public, and each person has one of their own. Work out what each one sends. Then each uses what came to them, and never what they sent.'],
  eg: '<pre>public 3 and 7, my own number 2\nI send 3² MOD 7 = 9 MOD 7 = 2</pre>',
  ask: {q: 'My friend sends me 6. My own number is 2. Which do I raise to a power?', options: ['The 6', 'The 2', 'Neither one'], why: 'Start from what came to you, and put your own number on top.'}},
'cs-xor-encrypt': {
  lines: ['<b>XOR</b> compares two bits. It says 1 if they are different and 0 if they are the same.', 'Put a message over a key and do it column by column. What makes it so handy is what happens if you do it all again.'],
  eg: '<pre>message  1 0 1 1\nkey      1 1 0 1\nresult   0 1 1 0</pre>',
  ask: {q: 'You turn a coat inside out. You do the same thing again. What do you have?', options: ['The coat as it was', 'Two coats', 'A torn coat'], why: 'Some things undo themselves if you do them twice.'}},
'cs-cipher-strength': {
  lines: ['How good is a lock? Ask how long it would take a patient thief to try every key there is.', 'Then ask if there is a short cut. Some ciphers leave clues in the message itself, so nobody needs to try them all.'],
  eg: 'A bike lock with one dial has 10 settings. With two dials it has 100, and with three it has 1000.',
  ask: {q: 'One dial is added to a lock that has 1000 settings. How many now?', options: ['10,000', '1010', '2000'], why: 'It didn’t go up by ten. It was multiplied by ten.'}},
'cs-password-hash': {
  lines: ['If a website kept a list of passwords, one thief could have everyone’s. So it keeps something else.', 'A <b>hash</b> is a code worked out from the password. It is easy to make, and there is no way back from it.'],
  eg: '<pre>sunshine   →   a94f1\na94f1      →   ?</pre>',
  ask: {q: 'You burn a letter and have the ashes. Can you read it again?', options: ['No', 'Yes', 'If you are quick'], why: 'One way only. So how can the site still tell if you are right? That comes next.'}},
/* ---------- biometrics ---------- */
'cs-biometrics': {
  lines: ['A password is something you know. A card is something you carry. <b>Biometrics</b> uses you.', '“Bio” is to do with life and “metric” is to do with measuring. Hold on to both halves, as the exam wants both.'],
  eg: 'Your nan knows it is you on the phone before you say your name.',
  ask: {q: 'Which of these could you leave on a bus?', options: ['A key', 'Your walk', 'Your ear'], why: 'The other two go wherever you do.'}},
'cs-biometric-steps': {
  lines: ['A door that knows your face must have met you before. So this story has two visits in it.', 'On the first, the system finds out what you look like. On every other, it has to make up its mind. Tell it in that order.'],
  eg: 'You show a new neighbour a photo of your cat. Next week, they see a cat on the wall and have a think.',
  ask: {q: 'The cat on the wall is a bit wet and facing the other way. Is it still yours?', options: ['It could be', 'No, the photo was different', 'No, cats are never wet'], why: 'You would not mind that. A computer must be told not to.'}},
'cs-biometric-compare': {
  lines: ['A password or a fingerprint? Don’t say which is best. Put them side by side and ask the same thing of both.', 'Can it be lost? What if someone else gets hold of it? Does it always work?'],
  eg: 'A coat and your skin. One you can leave behind or replace. The other you can’t, for better or worse.',
  ask: {q: 'Which one is easier to lend to a friend?', options: ['The coat', 'Your skin', 'They are the same'], why: 'That can be handy, and it can be a problem.'}},
'cs-biometric-problems': {
  lines: ['To use somebody’s face or finger, a system has three jobs: get it, keep it, and work with it.', 'Each has its own trouble. The words are <b>capturing</b>, <b>storing</b> and <b>processing</b>.'],
  eg: 'A family photo album: getting everyone to sit still, finding a place for it, and later working out who that baby is.',
  ask: {q: 'Everybody blinked in the photo. Which job went wrong?', options: ['Getting it', 'Keeping it', 'Working with it'], why: 'It was spoilt before it ever reached the album.'}},
'cs-biometric-objections': {
  lines: ['Some people don’t like machines that know their body. An <b>objection</b> is a reason to be against something.', '“It’s creepy” earns nothing. Say what could happen, and why that would be bad for the person it happens to.'],
  eg: 'A diary that locks. I don’t mind having one. I mind if someone else has the key.',
  ask: {q: '“I don’t like it.” What does that need, to be worth a mark?', options: ['A reason', 'A louder voice', 'A longer word'], why: 'And the reason has to be about somebody.'}},
/* ---------- when it all goes wrong ---------- */
'cs-backup-plan': {
  lines: ['A <b>backup</b> is a second copy, kept for the day the first one goes. Everyone means to do it.', 'A good one answers four questions. How often? Where? How many? And does it really work?'],
  eg: 'A spare key. Under the mat is handy, until a flood takes the mat as well.',
  ask: {q: 'You have a spare key, but you have never tried it. What might you find?', options: ['It doesn’t fit', 'It is too shiny', 'It opens next door’s car'], why: 'And you will find out on the worst possible day.'}},
'cs-dr-options': {
  lines: ['The office has burnt down. The data is safe elsewhere, but you have no computers to put it on. Where do you go?', 'There are three plans, and they differ in who owns the spare place and how fast you can be going again.'],
  eg: 'Your oven breaks on Christmas Day. You could have a second one on already, use your mum’s, or pay a restaurant.',
  ask: {q: 'Which of those has dinner on time, but costs the most all year round?', options: ['A second oven', 'Your mum’s oven', 'The restaurant'], why: 'You pay for it every day, and need it once.'}},
'cs-contingency': {
  lines: ['<b>Contingency</b> means something bad that might happen. A <b>contingency plan</b> is written on a calm day, for people who will read it on a terrible one.', 'So it can’t just say “stay calm”. It has to tell them what, where and who.'],
  eg: 'The card in front of your seat on a plane.',
  ask: {q: 'When is the best time to look for the exits?', options: ['Before you take off', 'When you see smoke', 'After you land'], why: 'You think better when nothing is on fire.'}}
});
