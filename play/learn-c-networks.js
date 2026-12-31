// Learn screens for Networks: what a card shows the first time it is met, before any question. Nothing here is marked.
Object.assign(LEARN, {
/* ---------- how bits travel ---------- */
'cs-serial-parallel': {
  lines: ['To send a byte, you can push its 8 bits down one wire in a queue. That is <b>serial</b>.', 'Or you can give each bit a wire of its own and let all 8 go together. That is <b>parallel</b>.', 'If wires are long, bits that set off together may not land together. That problem is called <b>skew</b>.'],
  eg: 'Eight runners start in eight lanes. After 5 metres they are level. After 5 miles they are not.',
  ask: {q: 'Eight friends must cross a narrow bridge that fits one person. How do they cross?', options: ['In single file', 'Side by side', 'In two rows of four'], why: 'A narrow bridge is like a single wire.'}},
'cs-duplex': {
  lines: ['A link can carry data one way, or both ways. A link that only ever goes one way is <b>simplex</b>.', 'If it goes both ways, ask one more question: can both ends talk over each other, or must they swap? <b>Full duplex</b> is the first and <b>half duplex</b> is the second.'],
  eg: 'A one way street, a wide road with two lanes, and a narrow bridge with traffic lights at each end.',
  ask: {q: 'On the narrow bridge with traffic lights, what do the lights stop?', options: ['Cars meeting in the middle', 'Cars crossing at all', 'Cars going too slowly'], why: 'Cars do go both ways over it, just never together.'}},
'cs-duplex-choose': {
  lines: ['Two quick questions sort out any link. Does anything ever come back? If not, it is <b>simplex</b>.', 'If it does, can both ends send at the same moment? Yes means <b>full duplex</b>. No means <b>half duplex</b>.'],
  eg: 'A baby monitor with one microphone and one speaker only sends from the baby’s room. It is simplex.',
  ask: {q: 'You shout into a cave through a long pipe, then put your ear to it to hear your friend. Can you do both at once?', options: ['No, it is one or the other', 'Yes, always', 'Only at night'], why: 'You have one pipe and must swap over.'}},
/* ---------- sharing a link ---------- */
'cs-switching': {
  lines: ['There are two ways to get data across a big network. In <b>circuit switching</b>, a route is booked first and kept for you until you finish.', 'In <b>packet switching</b>, the data is chopped into small <b>packets</b> and each one finds its own way.'],
  eg: 'Booking a whole railway line for your trip, or giving each person in your group a ticket and letting them choose their own trains.',
  ask: {q: 'You book a tennis court for an hour, then sit and chat. What happens to the court?', options: ['It stands empty', 'Somebody else plays on it', 'It is closed for good'], why: 'It is yours for the hour, whether or not you play.'}},
'cs-packet': {
  lines: ['Data is cut into pieces to be sent. Each piece is wrapped with some extra notes, and the whole thing is called a <b>packet</b>.', 'The notes are there because each piece travels alone. Anyone who handles it must know what to do with it.'],
  eg: 'You post a jigsaw in 50 envelopes. Think about what you would write on each one so that it can be delivered and the jigsaw rebuilt.',
  ask: {q: 'You post a book to a friend, one chapter in each envelope. What would go wrong with blank envelopes?', options: ['The post office could not deliver them', 'The chapters would get longer', 'The friend would get two books'], why: 'Something outside the letter has to say what to do with it.'}},
'cs-multiplexer': {
  lines: ['Laying cable is expensive, so we like to make one cable do a lot of work.', 'A <b>multiplexer</b> is a box that lets lots of devices use one cable. A box at the far end, a <b>demultiplexer</b>, undoes what it did.'],
  eg: 'Five streams of cars merge onto one motorway, then leave by five different exits.',
  ask: {q: 'Ten letters for ten houses go in one van. What has to be done when the van reaches the street?', options: ['Sort them to the right houses', 'Glue them together', 'Send nine of them back'], why: 'Whatever was put together has to be taken apart.'}},
'cs-mux-why': {
  lines: ['Most lines are quiet most of the time. A phone line to one house is used for minutes a day.', '<b>Multiplexing</b> means letting a group share a line, so that somebody nearly always has a use for it.'],
  eg: 'A bus replaces 50 cars. One road, one engine, 50 people.',
  ask: {q: 'Eight neighbours each want to cut the grass once a week. What is the sensible plan?', options: ['Own one mower between them', 'Buy eight mowers', 'Cut the grass by hand'], why: 'Eight mowers would sit in eight sheds doing nothing.'}},
'cs-tdm-fdm': {
  lines: ['There are two ways to share a line. <b>Time division</b> shares out the clock. <b>Frequency division</b> shares out the frequencies.', 'A <b>frequency</b> is how fast a signal wobbles. Signals that wobble at different speeds can be told apart, just like high and low notes.'],
  eg: 'Two people read you a story. They could swap after every sentence, or one could squeak while the other growls.',
  ask: {q: 'You hear a flute and a drum playing together. Why can you still tell which is which?', options: ['One is high and one is low', 'One starts an hour later', 'One is in another room'], why: 'Different pitches can share the same air.'}},
'cs-mux-drawback': {
  lines: ['Sharing one thing saves money, but it puts all your eggs in one basket.', 'When a question asks for a drawback, say what goes wrong, and then who is hurt by it. “It causes delays” is only half an answer.'],
  eg: '“There is one lift in the building. If it sticks, people on every floor have to use the stairs.” What goes wrong, then who it hurts.',
  ask: {q: 'A village has one bridge out. Which is the fuller answer about the danger?', options: ['If it floods, nobody can leave', 'It is an old and dangerous bridge', 'It might cause some problems'], why: 'It says what happens and what that means for people.'}},
/* ---------- kit ---------- */
'cs-router-switch': {
  lines: ['A <b>switch</b> is the box in the cupboard that all the computers in one building plug into. A <b>router</b> stands at the door and deals with the world outside.', 'They read different labels. A <b>MAC address</b> names a piece of hardware. An <b>IP address</b> says where on the internet something is.'],
  eg: 'In a school, a note to a classmate goes by hand. A letter to another school goes to the office first.',
  ask: {q: 'A parcel for a person in your own office arrives at the post room. What does the post room need to know?', options: ['Which desk is theirs', 'Which country they live in', 'Which road leads to the city'], why: 'It is already in the right building. Only the last step is left.'}},
'cs-kit-roles': {
  lines: ['If a question says “describe the function” of a box for 3 marks, it wants three things: what it joins, what it reads, and what it then does.', 'Use those three as a checklist for a <b>switch</b> or a <b>router</b>.'],
  eg: 'For a ticket gate: it stands between the street and the platform, it reads your ticket, and it opens if the ticket is valid.',
  ask: {q: 'Which answer about a letter box would get the most marks?', options: ['It holds post until a van collects it', 'It is a red box found in the street', 'It is a box that is used for letters'], why: 'It says what comes in and what happens next.'}},
'cs-wireless-kit': {
  lines: ['To talk by radio, both ends need a radio. A phone or laptop has one inside, called a <b>wireless network interface</b>.', 'The building needs one too, joined to its cables. That is an <b>access point</b>.', 'Something else then has to lead out to the internet.'],
  eg: 'Walkie-talkies are no use in a shop with one handset. Somebody must hold the other.',
  ask: {q: 'You walk away from the building and the Wi-Fi fades. What is getting weaker?', options: ['The radio signal', 'The electricity in the wall', 'The screen'], why: 'Radio spreads out and weakens with distance.'}},
'cs-wireless-secure': {
  lines: ['Radio goes through walls. Anyone in the street can pick it up, so there are two worries: strangers listening, and strangers getting on.', '<b>Encryption</b> means scrambling data with a secret key. <b>Filtering</b> means checking a list at the door.'],
  eg: 'Two friends in a crowded room talk in a private code. Others hear every word and learn nothing.',
  ask: {q: 'A club checks names at the door, but its windows are open. What can a person outside still do?', options: ['Hear the music', 'Dance inside', 'Use the bar'], why: 'The door stops one thing and leaves another.'}},
'cs-usb-bluetooth': {
  lines: ['<b>USB</b> and <b>Bluetooth</b> both join a gadget to a computer over a short distance. One plugs in and the other uses radio.', 'To compare them, take one feature at a time and say something about each side.'],
  eg: 'For a kettle and a pan: a kettle plugs into the wall, a pan sits on a hob. Then take the next feature.',
  ask: {q: 'Which sentence is a real comparison?', options: ['A bike has two wheels and a car has four', 'A bike is good', 'A car has a radio and a bike is blue'], why: 'It says something about both, on the same feature.'}},
'cs-wireless-choice': {
  lines: ['Every kind of radio link gives up something. Going further, or carrying more, uses more battery.', 'From short to long: <b>NFC</b> is a tap, <b>Bluetooth</b> is a room, <b>Wi-Fi</b> is a building, and <b>4G</b> is a whole country.'],
  eg: 'Unlocking an office door by holding a badge against it is NFC.',
  ask: {q: 'You want to tell your brother, on the next seat, a secret. What suits best?', options: ['A whisper', 'A megaphone', 'A newspaper advert'], why: 'Pick the reach that fits the job, and no more.'}},
'cs-portable-uses': {
  lines: ['A <b>portable device</b> is one you carry, such as a phone, tablet or handheld scanner.', 'Some jobs are done away from a desk but still need news from the office. For each job, say who it is and what goes back and forth.'],
  eg: 'A football referee with a radio headset is told what the video showed, without leaving the pitch.',
  ask: {q: 'A lifeguard on a long beach has a radio. What is it for?', options: ['Calling for help', 'Keeping warm', 'Counting waves'], why: 'They are far from base and need to reach it quickly.'}},
/* ---------- collisions ---------- */
'cs-csma': {
  lines: ['On an old network, every computer hangs off one long cable. A signal from one is heard by all.', 'If two signals are on the cable together they are both spoilt. That is a <b>collision</b>. The rule for dealing with it is called <b>CSMA/CD</b>.'],
  eg: 'On a phone call with a delay, you both speak, both hear a mess, both stop, and then one of you tries again.',
  ask: {q: 'Two people meet in a doorway and both step left, then both step right. What would sort it out?', options: ['One of them pauses for longer', 'Both keep stepping', 'Both walk faster'], why: 'As long as they behave the same, they keep blocking each other.'}},
'cs-ring': {
  lines: ['In a <b>ring</b> network, each computer is joined to the next, and the last joins back to the first.', 'A small message called a <b>token</b> goes round and round. It is like the talking stick in a class discussion.'],
  eg: 'The stick reaches you. You speak, or you pass it on.',
  ask: {q: 'In a relay race, how do you know which member of a team is running?', options: ['They have the baton', 'They are the tallest', 'They shout'], why: 'One baton means one runner at a time.'}},
'cs-wireless-protocol': {
  lines: ['Wi-Fi devices share the air, so two can spoil each other’s signals. A device that is shouting can’t hear anyone else, so it would never know.', 'So Wi-Fi tries to stop the clash before it starts. The rule is called <b>CSMA/CA</b>.'],
  eg: 'Before crossing a road you look first. You don’t step out and see if you get hit.',
  ask: {q: 'You post a letter and hear nothing for a month. What do you not know?', options: ['Whether it arrived', 'What you wrote', 'Who you sent it to'], why: 'Silence could mean it was lost. A reply would settle it.'}},
/* ---------- addresses and routes ---------- */
'cs-ip-mac': {
  lines: ['Every device has two addresses. A <b>MAC address</b> is like a car’s chassis number. An <b>IP address</b> is like the parking space it is in today.', 'One tells you which device it is. The other tells you where to find it.'],
  eg: '<pre>MAC   3C:52:82:4F:A1:07\nIP    192.168.1.24</pre>',
  ask: {q: 'You move house. Which of these stays with you?', options: ['Your fingerprint', 'Your postcode', 'Your street'], why: 'One belongs to you, and the others belong to the place.'}},
'cs-routing-table': {
  lines: ['No router knows the whole way across the internet. Each one only knows which neighbour to try for each place.', 'It keeps that in a <b>routing table</b>: a list of places, neighbours and costs. One step from router to router is a <b>hop</b>.'],
  eg: 'At each crossroads you read the signpost for your town. You don’t need a map of the country.',
  ask: {q: 'A signpost says York is 9 miles by the left road and 14 by the right. You want York. Which way?', options: ['Left', 'Right', 'Back the way you came'], why: 'Find the lines for your town, then compare the numbers.'}},
'cs-link-costs': {
  lines: ['Routers give each link a <b>cost</b>. It isn’t money. It is a score, and a slow link gets a high one.', 'The exam gives you the rule: divide 1 Mbps by the speed of the link. First make the units match: 1 Mbps is 1000 Kbps.'],
  eg: '<pre>link speed   200 Kbps\ncost         1000 ÷ 200 = 5</pre>',
  ask: {q: 'You share £10 between more and more friends. What happens to each share?', options: ['It gets smaller', 'It gets bigger', 'It stays the same'], why: 'When you divide by a bigger number, the answer is smaller.'}},
'cs-cost-route': {
  lines: ['A network map shows places joined by links, and each link has a cost. The cost of a <b>route</b> is its links added up.', 'The way with the fewest links isn’t always the cheapest. Try them all.'],
  eg: '<pre>K to L costs 9\nK to M costs 2, M to L costs 3\nK, M, L costs 5, so it wins</pre>',
  ask: {q: 'A direct train costs £30. Two trains with a change cost £8 and £7. How much do you save by changing?', options: ['£15', '£23', 'Nothing'], why: '8 + 7 = 15, and 30 − 15 = 15.'}},
'cs-route-factors': {
  lines: ['A sat nav doesn’t only look at the map. It thinks about traffic, tolls and roads that are often shut.', 'Routers score their links in much the same way. Think of a road trip and turn each worry into a network word.'],
  eg: 'A traffic jam on the road becomes <b>congestion</b>: too much data for the link.',
  ask: {q: 'A sat nav sends you round by the hills. What is the likeliest reason?', options: ['There are roadworks', 'Your car is blue', 'It likes the view'], why: 'The best way today may not be the best way tomorrow.'}},
/* ---------- times ---------- */
'cs-transfer': {
  lines: ['Files are measured in <b>bytes</b>, with a big B. Speeds are measured in <b>bits</b> per second, with a small b. There are 8 bits in a byte.', 'Before you divide, turn the file into the same unit as the speed.'],
  eg: '<pre>5 bytes at 20 bits a second\n5 × 8 = 40 bits\n40 ÷ 20 = 2 seconds</pre>',
  ask: {q: 'A tank holds 3 boxes of bottles, 8 bottles to a box. A tap fills 4 bottles a minute. How long does it take?', options: ['6 minutes', '12 minutes', '24 minutes'], why: '3 × 8 = 24 bottles, and 24 ÷ 4 = 6.'}},
'cs-real-rate': {
  lines: ['The speed on the advert is the most a line can carry, on a perfect day. It is called the <b>bandwidth</b>.', 'What you really get is less. Some of the space is taken up by things that aren’t your file, and some of it by things that aren’t yours.'],
  eg: 'A lorry can carry 10 tonnes, but some of that weight is wooden crates.',
  ask: {q: 'A road is built for 100 cars a minute. Why do you still crawl along at 5 pm?', options: ['Everyone is on it', 'The road has shrunk', 'Your car is lighter'], why: 'The road is the same. The crowd isn’t.'}},
'cs-cloud-upload': {
  lines: ['When you send lots of files, each one needs a little setting up: a name, a check, a reply. That fixed time is an <b>overhead</b>.', 'So there are two times to find. One depends on how much data there is. The other depends on how many files there are.'],
  eg: '<pre>30 parcels, 2 minutes to label each   60 minutes\ndriving them there                    45 minutes\ntotal                                105 minutes</pre>',
  ask: {q: 'Which takes longer: posting one 100 page letter, or posting 100 letters of one page?', options: ['100 letters, as each needs a stamp', 'One letter, as it is heavier', 'They are the same'], why: 'The pages are equal. The stamps are not.'}},
'cs-provider-justify': {
  lines: ['Some questions end with “choose one and justify it”. There may be no single right answer.', 'A mark goes to a figure you compare, and a mark to why that figure matters to <i>these</i> people.'],
  eg: '“I’d pick the smaller car. It is 40 cm shorter, and the street outside their house is very narrow.”',
  ask: {q: 'Someone who cycles to work picks a coat. Which is the best reason?', options: ['It is waterproof, and they ride in rain', 'It is a lovely coat and looks very smart', 'It was on the top shelf in the shop'], why: 'One fact about the coat, tied to one fact about them.'}},
/* ---------- the internet ---------- */
'cs-lan-wan': {
  lines: ['Networks come in two sizes. LAN stands for <b>local area network</b>, and WAN for <b>wide area network</b>.', 'Size is only the start. Ask who pays for the cables. You can lay one across your own corridor, but not across the sea.'],
  eg: 'You own the path in your garden. You don’t own the motorway, but you can pay to use it.',
  ask: {q: 'A shop puts a cable from the till to the back office. Whose permission does it need?', options: ['Nobody else’s', 'The phone company’s', 'The government’s'], why: 'It is all inside its own walls.'}},
'cs-dns': {
  lines: ['People remember names. Computers find each other by number, and that number is an <b>IP address</b>.', 'So something has to turn one into the other. That is <b>DNS</b>, the domain name system. A <b>domain name</b> is the readable part, such as example.com.'],
  eg: 'You tap “Mum” in your phone. It dials 07700 900123.',
  ask: {q: 'You lose your phone book. Can you still ring your friend?', options: ['Yes, by knowing the number', 'No, never again', 'Only at the weekend'], why: 'The book was only there to help you.'}},
'cs-page-journey': {
  lines: ['Opening a web page takes less than a second, but a lot happens. You have a separate card for each part. This one joins them up.', 'Tell it in order: find the server, connect to it, ask, and then follow the page home.'],
  eg: 'Ordering by phone: look up the number, say hello, order, and then the parcels come by road.',
  ask: {q: 'When you order by phone, what must come before you say what you want?', options: ['Someone picks up', 'The van sets off', 'You open the box'], why: 'There is no use asking until somebody is listening.'}},
'cs-backbone': {
  lines: ['The internet isn’t in the sky. It is made of real things that somebody dug, laid or bolted down.', 'The big, fast lines that join whole countries are called the <b>backbone</b>, and everything else branches from them.'],
  eg: 'Your street joins a main road, which joins a motorway, which goes to the port.',
  ask: {q: 'A digger cuts something in the road and a whole town goes offline. What did it hit?', options: ['A line that the town depends on', 'One person’s phone charger', 'A satellite dish'], why: 'The internet is made of real things, and they can be broken.'}},
/* ---------- protocols ---------- */
'cs-protocol-what': {
  lines: ['Two people can only talk if they share a language and some manners: who starts, how to say “pardon?”, how to finish.', 'Computers need that spelled out exactly. Each such agreement is called a <b>protocol</b>.'],
  eg: 'On the phone in Britain you say “hello” when you pick up. Without it, the caller doesn’t know you are there.',
  ask: {q: 'One football team plays football and the other plays rugby. What is the problem?', options: ['They are not playing the same game', 'The pitch is too green', 'One team has a better coach'], why: 'Both could be excellent and it still would not work.'}},
'cs-standards': {
  lines: ['A <b>standard</b> is a rule that a whole industry has agreed to keep. Any maker can build to it.', 'It is why a plug from any shop fits the socket in your wall.'],
  eg: 'Any brand of AA battery fits any torch that takes AA batteries.',
  ask: {q: 'Your phone needs a charger that only one shop sells. What can that shop do?', options: ['Ask any price', 'Give it away', 'Make your phone faster'], why: 'You have nowhere else to go.'}},
'cs-tcpip-use': {
  lines: ['The internet joins billions of machines that were never designed to go together. What they share is one language, <b>TCP/IP</b>.', 'It covers how data is cut up, labelled and passed along.'],
  eg: 'Pilots and control towers all over the world speak English on the radio, whatever they speak at home.',
  ask: {q: 'A French pilot lands in Japan. Why can the tower and the pilot understand each other?', options: ['They share one language', 'They grew up together', 'The plane translates it'], why: 'It works between any two people who have learnt it.'}},
'cs-tcp-ip-roles': {
  lines: ['TCP/IP is really two protocols with two jobs. Think of sending a big parcel in many small boxes.', '<b>IP</b> is the delivery service: it only cares about getting each box to the door. <b>TCP</b> is the careful sender, who makes sure you end up with everything.'],
  eg: 'The postman doesn’t know that your ten boxes belong together. You and the sender do.',
  ask: {q: 'You ring the sender to say box 6 never came. In this story, which part are you playing?', options: ['The careful sender’s side', 'The postman', 'The box'], why: 'Checking for gaps is not the postman’s job.'}},
'cs-handshake': {
  lines: ['Before TCP sends anything, both computers check that the other can hear them. This is the <b>handshake</b>.', 'It takes three short messages. SYN is short for <b>synchronise</b>, and ACK for <b>acknowledge</b>, which means “I got it”.'],
  eg: '“Can you hear me?” “Yes, can you hear me?” “Yes.”',
  ask: {q: 'In that little chat, why does the last “Yes” matter?', options: ['It shows they were heard', 'It is the polite thing to say', 'It brings the call to an end'], why: 'Without it, one of them would still be guessing.'}},
'cs-tcp-udp': {
  lines: ['Sending data has two styles. <b>TCP</b> is careful and a bit slow. <b>UDP</b> just sends, and never looks back.', 'Neither is better. Ask what hurts more: a gap, or a wait.'],
  eg: 'Sending a signed contract, you want proof that it got there. Shouting “Duck!”, you don’t wait for a reply.',
  ask: {q: 'You are singing along to a song on the radio and it crackles for a moment. What do you do?', options: ['Keep singing', 'Start the song from the top', 'Ring the radio station'], why: 'A tiny gap is easier to bear than stopping.'}},
'cs-tcp-file': {
  lines: ['This card tells the whole story of TCP, from the first hello to the finished file.', 'Follow one file: what happens before it leaves, what is done to it, how gaps are noticed, and what happens at the far end.'],
  eg: 'You post a 20 page letter one page at a time. Your friend texts you as each page lands.',
  ask: {q: 'Your friend’s texts cover every page but page 9. What do you do?', options: ['Post another copy of page 9', 'Post the whole letter again', 'Nothing'], why: 'You know exactly which one is missing.'}},
'cs-tcpip-layers': {
  lines: ['TCP/IP is split into four <b>layers</b>, stacked like floors. Data starts at the top with your app and goes down to the wire. At the other end it climbs back up.', 'Each floor does one job and hands over to the next.'],
  eg: 'You write a letter, someone puts it in an envelope, someone adds a stamp, and someone drives the van.',
  ask: {q: 'In that story, what does the van driver need to know about your letter?', options: ['Nothing about what it says', 'How it ends', 'Whether you spelled things right'], why: 'Each person does their own bit and ignores the rest.'}},
'cs-why-layers': {
  lines: ['Network software could be one huge program. Instead it is cut into <b>layers</b>, each with one job and a fixed way of passing work on.', 'As long as the hand over stays the same, nobody minds how a layer does its job.'],
  eg: 'You can put a new engine in a car and still use the same steering wheel.',
  ask: {q: 'A restaurant hires a new chef. What do the waiters have to learn?', options: ['Nothing new', 'How to cook', 'How to build an oven'], why: 'Plates still come through the same hatch.'}},
'cs-dhcp': {
  lines: ['A device can’t use a network without an <b>IP address</b>, and no two may have the same one. Typing them in by hand would be slow and full of mistakes.', '<b>DHCP</b> hands them out automatically.'],
  eg: 'At a swimming pool you get a locker key at the desk, and hand it back when you leave.',
  ask: {q: 'Why doesn’t the pool give you a locker key to keep for ever?', options: ['It would soon run out', 'Keys go rusty', 'Lockers are heavy'], why: 'Other people need it once you have gone.'}},
'cs-http-https': {
  lines: ['A <b>browser</b> is the program you view websites in. It talks to web servers using <b>HTTP</b>.', 'Plain HTTP is like a postcard: everyone who handles it can see what is on it. <b>HTTPS</b> puts it in a locked box.'],
  eg: 'Look for the padlock beside the address of your bank.',
  ask: {q: 'What would you not write on a postcard?', options: ['Your bank PIN', 'That it is sunny', 'Your friend’s name'], why: 'You don’t know who will see it on the way.'}},
'cs-ftp': {
  lines: ['Some protocols are made for one job. <b>FTP</b> is for moving whole files, often big ones, often lots of them.', 'If a question asks why it suits a job, say what it moves, from where to where, and why you can trust it.'],
  eg: 'You hire a removal van to move house. You don’t post the sofa.',
  ask: {q: 'You move 400 boxes to a new office. What do you want at the end?', options: ['All 400, undamaged', 'Any 390 of them', 'One very big box'], why: 'With files too, nearly all of it isn’t good enough.'}},
'cs-smtp-imap': {
  lines: ['An email doesn’t go straight to a phone. It waits on a <b>mail server</b>, a computer that is always on, like a post office.', 'Getting it there and looking at it later are two separate jobs, so there are two protocols: <b>SMTP</b> and <b>IMAP</b>.'],
  eg: 'You drop a letter at the post office. Your friend calls in later to see what has come.',
  ask: {q: 'You email a friend whose phone is off. Where is the email now?', options: ['Waiting for them', 'Inside their phone', 'Lost for good'], why: 'It waits on a computer that is never switched off.'}},
'cs-name-protocol': {
  lines: ['The short names look alike, but each has its job in its letters. The P on the end is always <b>protocol</b>.', 'Read the other letters: F is for file, M is for mail or message, H is for hypertext, which means pages with links.'],
  eg: 'Voice over IP is VoIP: speech, carried by the internet protocol.',
  ask: {q: 'A protocol has an M in its short name. What does it probably deal with?', options: ['Messages', 'Music', 'Money'], why: 'It works for both of the email ones.'}},
});
