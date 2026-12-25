"""Networks, second set: applied, multi-part questions and banded essays for the February 2027 Component 2 mock.
Shapes come from 2019, Oct 2020, Oct 2021, 2023, June 2026 (examiner report) and the specimen. Networks are the weakest
Component 2 area in the reports (TCP/IP 27%, multiplexers 23 to 31%, routers and switches 42%), so most marks here are
for explaining how. Every route, routing table, packet count, rate and time is computed below."""
from fractions import Fraction as F
from core import svg_graph, svg_tables
from more import S, Set, essay, SYN
from t_net import paths, cost, lab

CALC, PROT, HW, TX, APPS = 'Routing and transfer times', 'Protocols', 'Network hardware', 'Data transmission', 'Internet and applications'
n_ = lambda v: format(v, ',') if isinstance(v, int) else ('%g' % float(v))

def register(B):
    A = Set(B, 'Networks', 'net2').add

    # ---------------- routing ----------------
    nodes = {'A': (0, 45), 'B': (32, 0), 'C': (30, 95), 'D': (62, 45), 'E': (100, 5), 'F': (100, 90)}
    links = {('A', 'B'): 250, ('A', 'C'): 100, ('B', 'D'): 500, ('B', 'E'): 50, ('C', 'D'): 200, ('D', 'E'): 125, ('D', 'F'): 100, ('C', 'F'): 40, ('E', 'F'): 1000}
    def best(ls, s, t):
        es = list(ls); c, ps = paths(nodes, es, [cost(ls[e]) for e in es], s, t)
        assert len(ps) == 1, (s, t, ps)
        return c, ps[0]
    c1, p1 = best(links, 'A', 'F')
    down = {k: v for k, v in links.items() if k != ('B', 'D')}
    c2, p2 = best(down, 'A', 'F')
    assert (c1, p1) == (15, list('ABDEF')) and (c2, p2) == (24, list('ACDEF')), (c1, p1, c2, p2)
    fig = svg_graph(nodes, [(a, b, lab(v)) for (a, b), v in links.items()])
    stem = 'Figure 1 shows six routers, A to F, and the speed of each link. The cost of a link is calculated as 1 Mbps divided by the link speed. For example, the link from A to B, at 250 Kbps, has a cost of 4.'
    A(CALC, 1840, '2020 C2 Q5', 'the lowest cost route of 2020 and 2023, done twice because a link fails, with the reason routers can recover',
      stem,
      ('a', 'State the lowest cost route from A to F and its cost.', S(2, 'route %s' % ', '.join(p1), 'cost %s = %d' % (' + '.join(str(cost(links.get((x, y)) or links[(y, x)])) for x, y in zip(p1, p1[1:])), c1))),
      ('b', 'The link between B and D fails. State the new lowest cost route from A to F and its cost.', S(2, 'route %s' % ', '.join(p2), 'cost %s = %d' % (' + '.join(str(cost(links.get((x, y)) or links[(y, x)])) for x, y in zip(p2, p2[1:])), c2))),
      ('c', 'Explain how the routers are able to send packets by the new route without a person changing any settings.', S(3, 'routers regularly exchange information about their links with neighbouring routers', 'when a link fails, the routers next to it detect that it no longer responds and tell the others',
        'each router recalculates its lowest cost routes and updates its routing table', 'packets that arrive afterwards are forwarded using the new table')),
      ('d', 'The route A, C, F passes through fewer routers. Explain why it is not chosen.', S(1, 'its total cost is %d + %d = %d, because its links are slow: the routers compare cost and not the number of links' % (cost(100), cost(40), cost(100) + cost(40)))),
      diagram=fig, expl='Costs: %s.' % ', '.join('%s%s %d' % (a, b, cost(v)) for (a, b), v in links.items()))
    rt = {t: best(links, 'A', t) for t in 'BCDEF'}
    A(CALC, 1860, '2023 C2 Q11', 'the 2023 cost table turned into the routing table a router really holds: five routes and the first step of each',
      stem + '\nA router\'s routing table holds, for every destination, the lowest cost and the next router on the lowest cost route.',
      ('a', 'Produce the routing table for router A, showing the lowest cost and the next router for each of the destinations B, C, D, E and F.', S(5, *['%s: cost %d, next router %s' % (t, rt[t][0], rt[t][1][1]) for t in 'BCDEF'])),
      ('b', 'Explain why the table stores only the next router and not the whole route.', S(2, 'each router on the way uses its own table to choose the next step', 'so the tables are smaller, and if a later part of the network changes the packet can still be sent a different way')),
      ('c', 'State which field in the header of a packet the router uses to search its table.', S(1, 'the destination IP address', '!Do not accept "the IP address" alone, or "the MAC address".')),
      diagram=fig)

    # ---------------- transfer calculations ----------------
    size, pay, head, mbps = 7300000, 1460, 40, 20
    pk = size // pay; assert pk * pay == size
    bits = pk * (pay + head) * 8; sec = F(bits, mbps * 10 ** 6)
    assert (pk, bits, sec) == (5000, 60000000, 3)
    A(CALC, 1910, '2021 C2 Q11', 'an overhead calculation as in 2021, but the learner has to build the total from packets; converting bytes to bits lost marks in 2023',
      'A file of 7.3 MB is sent across a network in packets. Each packet carries 1,460 bytes of the file and a header of 40 bytes. The network has a speed of 20 Mbps. Assume that 1 MB = 1,000,000 bytes and 1 Mb = 1,000,000 bits.',
      ('a', 'Calculate the time taken to send the file. You must show all of your working.', S(4, '%s / %s = %s packets' % (n_(size), n_(pay), n_(pk)), '%s x (1,460 + 40) = %s bytes' % (n_(pk), n_(pk * 1500)), '%s x 8 = %s bits' % (n_(pk * 1500), n_(bits)), '%s / 20,000,000 = %d seconds' % (n_(bits), sec))),
      ('b', 'Give two items of data held in the header, explaining why each is needed.', S(4, 'destination IP address', 'so routers can forward the packet towards the right computer', 'source IP address', 'so the receiver can reply or ask for a packet again', 'sequence number', 'so the packets can be put back in order',
        'checksum', 'so an error in transmission can be detected', '#One mark for each item and one for its explanation, up to a maximum of 4 marks.')),
      ('c', 'The network manager suggests using packets that carry only 100 bytes of the file. Explain one disadvantage of this.', S(2, 'far more packets would be needed, each with its own 40 byte header', 'so a larger proportion of what is sent is not part of the file and the transfer takes longer')))
    ph, mb, sp = 250, 4, 40
    t1 = F(ph * mb * 8, sp); t2 = t1 * F(2, 5)
    assert (t1, t2) == (200, 80)
    A(CALC, 1780, '2023 C2 Q11', 'the four stage transfer calculation of 2023 with a second stage and a real limit to explain',
      'A photographer uploads 250 photographs, each of 4 MB, to a client over a connection with an upload speed of 40 Mbps. Assume that 1 MB = 1,000,000 bytes and 1 Mb = 1,000,000 bits.',
      ('a', 'Calculate the time needed to upload the photographs. You must show all of your working.', S(4, '250 x 4 = 1,000 MB', '1,000 x 1,000,000 x 8 = 8,000,000,000 bits', '8,000,000,000 / 1,000,000 = 8,000 Mb', '8,000 / 40 = 200 seconds')),
      ('b', 'Compression reduces the size of each photograph by 60%. Calculate the new upload time.', S(2, '40% of the data remains: 0.4 x 8,000 = 3,200 Mb', '3,200 / 40 = 80 seconds', '!120 seconds (60% of the time) scores 0 or 1: the size is reduced by 60%, not to 60%.')),
      ('c', 'Explain two reasons why the upload may take longer than the time calculated.', S(2, 'the connection is shared with other users, so the full 40 Mbps may not be available', 'each packet also carries a header, so more data is sent than the photographs alone', 'packets that are lost or corrupted have to be sent again')))
    rate, conn, dur = 6, 4, 600
    wait = F(rate * dur, conn) - dur
    assert wait == 300
    A(CALC, 1920, '2021 C2 Q11', 'no formula is given: the learner must see that the download has to finish as the film ends',
      'A 10 minute video has a bit rate of 6 Mbps. It is streamed to a hotel room where the connection has a speed of 4 Mbps.',
      ('a', 'Calculate the size of the video in megabits.', S(1, '6 x 10 x 60 = 3,600 Mb')),
      ('b', 'Explain why the video will stop and start if it is played as soon as the first data arrives.', S(2, 'the video uses 6 Mb of data every second but only 4 Mb arrives', 'so the buffer empties, and playing has to pause until more data has arrived')),
      ('c', 'Calculate the shortest time the player should wait before starting, so that the video plays without a pause. You must show your working.', S(3, 'time to download the whole video: 3,600 / 4 = 900 seconds', 'time to play the video: 600 seconds', '900 - 600 = 300 seconds (5 minutes)')),
      ('d', 'Describe how a streaming service avoids making its users wait.', S(2, 'it stores each video at several bit rates', 'and sends a lower quality version, for example below 4 Mbps, when the connection is slow')))
    A(CALC, 1800, '2021 C2 Q9', 'VoIP was a description in 2021; here a capacity check leads to a choice of protocol',
      'A call centre is replacing its telephones with voice over internet protocol (VoIP). Each call needs 100 Kbps in each direction. The centre has a full duplex internet connection with a speed of 10 Mbps in each direction.',
      ('a', 'Calculate the percentage of the connection used when 90 calls are in progress.', S(2, '90 x 100 = 9,000 Kbps = 9 Mbps in each direction', '9 / 10 x 100 = 90%')),
      ('b', 'Explain what is likely to happen to the calls if staff also download large files at this time.', S(2, 'the connection becomes congested, so voice packets are delayed or lost', 'and there are gaps or a delay in the speech')),
      ('c', 'Explain why VoIP uses UDP and does not ask for lost packets to be sent again.', S(3, 'UDP does not set up a connection or wait for acknowledgements, so there is less delay', 'a packet sent again would arrive too late to be played', 'and losing a few thousandths of a second of speech is hardly noticed')),
      ('d', 'Describe the role of the codec in a VoIP call.', S(2, 'it converts the analogue sound to digital data for sending, and back to sound at the other end', 'it compresses the data so that less bandwidth is needed')))

    # ---------------- multiplexing ----------------
    A(TX, 1930, '2026 C2 Q5', 'multiplexers scored 31% in 2026 and their disadvantages 23%; both are asked here with a calculation as the way in',
      'A bank has 24 terminals in a branch. Each one sends and receives data at up to 9.6 Kbps. A multiplexer allows all of them to share one line to the bank\'s main computer.',
      ('a', 'Calculate the speed of line needed if all 24 terminals are to work at full speed at the same time.', S(1, '24 x 9.6 = 230.4 Kbps')),
      ('b', 'Explain how time division multiplexing allows the terminals to share the line.', S(3, 'the time on the line is divided into short slots', 'each terminal is given a slot in turn and uses the whole bandwidth of the line during its slot', 'a demultiplexer at the other end uses the order of the slots to separate the data from each terminal',
        '!Do not accept "all the signals are sent at the same time".')),
      ('c', 'On average, only 6 of the terminals are sending data. Explain how the system could be changed to use a slower line.', S(2, 'give slots only to the terminals that have data to send, with a label to show which terminal each slot belongs to', 'so the line needs only about 6 x 9.6 = 57.6 Kbps on average')),
      ('d', 'Describe two disadvantages of using a multiplexer in this branch.', S(4, 'if the line or multiplexer fails', 'none of the 24 terminals can be used', 'at busy times the terminals have to wait for a slot', 'so their response is slower', 'multiplexing equipment is needed at both ends', 'which adds to the cost and must be kept synchronised',
        '#One mark for each disadvantage and one for its explanation, up to a maximum of 4 marks.', '!Do not accept "delays" without a cause.')))
    A(TX, 1860, '2026 C2 Q5', 'the two kinds of multiplexing set against each other; multiplexing scored 31%',
      'Two methods of multiplexing are time division and frequency division.',
      ('a', 'Compare time division multiplexing and frequency division multiplexing.', S(4, 'time division gives each signal the whole bandwidth for a short time, whereas frequency division gives each signal part of the bandwidth all of the time', 'in time division only one signal is on the channel at any moment, whereas in frequency division all of the signals are sent at once on different frequencies',
        'time division needs the sender and receiver to be synchronised, whereas frequency division needs gaps (guard bands) between the frequencies to prevent interference', 'time division is usually used for digital signals, whereas frequency division suits analogue signals such as radio',
        '!Each mark needs a statement about both methods.')),
      ('b', 'State which method is used when several radio stations broadcast to the same area, giving a reason.', S(2, 'frequency division', 'because all of the stations broadcast continuously, and a radio is tuned to the frequency of one of them')),
      ('c', 'Explain why multiplexing is important on a cable under the sea between two continents.', S(2, 'laying a cable is very expensive', 'so one cable must carry thousands of signals at once rather than one cable being laid for each')))

    # ---------------- protocols ----------------
    A(PROT, 1920, '2023 C2 Q10', 'TCP/IP was the lowest scoring question of 2023 at 27%; the marks are for the sequence of events after a loss',
      'A computer uses TCP to send a document to a server. The document is divided into six packets, numbered 1 to 6. The server receives the packets in the order 1, 2, 5, 3, 6. Packet 4 does not arrive.',
      ('a', 'Describe how the connection between the computer and the server is set up before the packets are sent.', S(3, 'the computer sends a SYN message to ask for a connection', 'the server replies with a SYN-ACK message to show that it is ready', 'the computer sends an ACK message and the connection is open', '!The messages must be in the correct order.')),
      ('b', 'Explain why the packets may arrive in a different order from the order in which they were sent.', S(2, 'each packet is routed separately and may take a different route', 'some routes are longer or more congested than others')),
      ('c', 'Explain how TCP makes sure that the server ends up with the complete document.', S(4, 'the server uses the sequence numbers to put the packets in order', 'and finds that packet 4 is missing', 'no acknowledgement is received for packet 4, so after a set time the computer sends it again', 'when it arrives it is put in its place and acknowledged, and the document is complete',
        'the checksum in each packet is used to reject any that have been corrupted')),
      expl='Keep the two jobs apart: IP gets each packet to the right address, TCP makes sure that everything arrives, in order and without errors.')
    A(PROT, 1940, '2023 C2 Q10', 'the four layers used in order on one message; naming them is worth little (TCP/IP 27% in 2023)',
      'A user sends an email with a large attachment. The TCP/IP protocol stack has four layers: application, transport, internet (network) and link.',
      ('a', 'Describe what each of the four layers does as the email is sent.', S(8, 'application: the email program uses a protocol for this type of data', 'SMTP, to pass the message to the mail server', 'transport: TCP sets up a connection and splits the message into numbered segments', 'and checks that every one is received, sending again any that are lost',
        'internet: adds the source and destination IP addresses to make packets', 'so that routers can forward each one towards the server', 'link: adds the MAC address of the next device on the local network', 'and converts the data into signals for the cable or Wi-Fi',
        '#Two marks for each layer.')),
      ('b', 'Explain one advantage of dividing the protocols into layers.', S(2, 'each layer does its own job and communicates only with the layers next to it', 'so one layer can be changed, for example from cable to Wi-Fi, without changing the others')))
    A(PROT, 1660, '2023 C2 Q10', 'a protocol to match to each task with a reason; the names are recall and the tasks give strong clues',
      'An estate agent carries out these tasks:\n1. sending an email to a buyer\n2. reading the same emails on a phone and on an office computer\n3. entering card details on a supplier\'s website\n4. copying a new set of web pages to the company\'s web server\n5. connecting a visitor\'s laptop to the office network.',
      ('a', 'For each task, name the most suitable protocol.', S(5, 'task 1: SMTP', 'task 2: IMAP', 'task 3: HTTPS', 'task 4: FTP (accept SFTP)', 'task 5: DHCP')),
      ('b', 'Explain why the protocol you chose for task 2 is more suitable than one that moves the emails to the first device that reads them.', S(2, 'the emails stay on the mail server', 'so every device shows the same messages and folders')),
      ('c', 'Explain why HTTP would not be suitable for task 3.', S(1, 'HTTP does not encrypt the data, so card details could be read if they were intercepted')))
    A(PROT, 1760, '2023 C2 Q10', 'two contrasting uses that must each be justified from what TCP or UDP does',
      'A wind farm has 60 turbines. Each turbine sends its speed and temperature to a control room once every second. From time to time, new control software is sent to every turbine.',
      ('a', 'State whether TCP or UDP is more suitable for sending the readings, and justify your answer.', S(3, 'UDP', 'a new reading is sent every second, so a lost one hardly matters and is not worth sending again', 'there is no connection to set up and no acknowledgement, which reduces the traffic from 60 turbines')),
      ('b', 'State whether TCP or UDP is more suitable for sending the control software, and justify your answer.', S(3, 'TCP', 'every byte of the program must be correct, and TCP detects lost or damaged packets and sends them again', 'it also puts the packets in the correct order', '!Do not accept "TCP is safer" or "TCP is more secure".')))
    A(PROT, 1840, '2023 C2 Q10', 'the full sequence behind a web address; protocol sequences are the weakest network answers in the reports',
      'A user types www.example.com into a web browser and presses Enter.',
      ('a', 'Describe the steps that take place before the web page is displayed.', S(6, 'the browser asks a DNS server for the IP address that matches the domain name', 'if the DNS server does not hold it, it asks other DNS servers', 'the IP address is returned to the browser', 'a TCP connection is set up with the web server at that address',
        'the browser sends an HTTP request for the page', 'the request and the reply travel as packets, which routers forward using their IP addresses', 'the server sends back the HTML, and the browser asks for the images and other files it needs', 'the browser interprets the HTML and displays the page')),
      ('b', 'The user opens the page again an hour later and it appears much more quickly. Explain why.', S(2, 'the IP address and copies of the page\'s files were stored (cached) on the user\'s computer', 'so there is no need for another DNS request or to download every file again')),
      ('c', 'Explain why DNS is used, rather than users typing in IP addresses.', S(2, 'names are easier for people to remember than numbers', 'and a website can move to a server with a different IP address without its users needing to know')))

    # ---------------- hardware ----------------
    A(HW, 1820, '2026 C2 Q5', 'routers and switches scored 42% in 2026; the two journeys force the difference between MAC and IP addresses',
      'A laptop in an office is connected to a switch. A printer is connected to the same switch. The switch is connected to a router, which is connected to the internet.',
      ('a', 'The laptop sends a document to the printer. Explain how the switch makes sure that the document reaches the printer.', S(3, 'the switch reads the destination MAC address of each frame', 'it looks up the address in its table of MAC addresses and ports', 'and sends the frame only to the port that the printer is connected to')),
      ('b', 'The laptop then requests a page from a web server in another country. Explain the part played by the router.', S(4, 'the destination IP address is not on the local network, so the data is sent to the router', 'the router reads the destination IP address in the packet', 'it uses its routing table to choose the best next router, for example the one with the lowest cost', 'and forwards the packet to that router, and the process is repeated until it reaches the server\'s network')),
      ('c', 'State one difference between the addresses used by a switch and by a router.', S(1, 'a switch uses MAC addresses, which identify hardware on the local network, but a router uses IP addresses, which identify a device across networks')),
      expl='Switch: inside one network, MAC address, port. Router: between networks, IP address, route.')
    A(HW, 1780, '2020 C2 Q6', 'the 2020 collision answer used to explain an improvement, so the cause has to be understood',
      'A small company\'s 30 computers share a single cable in a bus network. As the company has grown, the network has become very slow. A technician replaces the bus with a star network, in which every computer has its own full duplex cable to a central switch.',
      ('a', 'Explain why the bus network became slower as more computers were added.', S(3, 'only one computer can transmit on the cable at a time', 'with more computers, two are more likely to transmit at once, causing a collision', 'after a collision both must wait for a random time and send again, so less useful data is carried')),
      ('b', 'Explain why collisions do not occur in the new network.', S(2, 'each cable is used only by one computer and the switch', 'and full duplex allows data to travel in both directions at the same time')),
      ('c', 'Compare the effect of one broken cable in each network.', S(2, 'bus: a break in the shared cable can stop the whole network', 'star: only the computer on that cable is cut off')),
      ('d', 'State one disadvantage of the star network.', S(1, 'if the switch fails the whole network fails', 'more cable is needed, so it costs more to install')))
    A(HW, 1700, '2019 C2 Q4', 'wired and wireless matched to two groups of users with reasons on both sides',
      'A warehouse is installing a new network. Robots that move around the building need to be told which shelf to go to next. The office has 15 desktop computers that work with very large design files.',
      ('a', 'Explain why a wireless connection is suitable for the robots.', S(2, 'they move around, so cables would be impractical', 'the messages are short, so a high speed is not needed')),
      ('b', 'Explain why a wired connection is suitable for the office computers.', S(3, 'cables give a higher and more constant speed for the large files', 'there is less interference, so fewer errors', 'the computers do not move, so there is no benefit from wireless', 'data in a cable is harder to intercept')),
      ('c', 'Metal shelving causes robots to lose the signal in some parts of the building. Describe how the network could be improved.', S(2, 'install more wireless access points in the areas with a weak signal', 'on different channels, so that they do not interfere with each other, with the robots changing to the strongest signal as they move')),
      ('d', 'State one measure that should be taken to secure the wireless network.', S(1, 'encrypt the traffic using WPA2 or WPA3 with a strong password', 'allow only registered devices to connect')))

    # ---------------- transmission ----------------
    A(TX, 1620, 'SAM C2 Q6', 'the specimen definitions turned into three situations to classify, with easy marks for the mode',
      'Data can be transmitted using simplex, half duplex or full duplex.',
      ('a', 'For each of the following, state the mode of transmission that is used, giving a reason:\n- a weather satellite sending pictures to a dish that cannot reply\n- two security guards using walkie-talkies\n- a video call between two students.', S(6, 'weather satellite: simplex', 'because data travels in one direction only', 'walkie-talkies: half duplex',
        'because data travels in both directions but only one person can transmit at a time', 'video call: full duplex', 'because sound and pictures travel in both directions at the same time')),
      ('b', 'Explain one advantage of full duplex over half duplex when two computers exchange large files with each other.', S(2, 'both can send at the same time without waiting for the other to finish', 'so the exchange takes less time and no signal is needed to change direction')))
    A(TX, 1800, '2020 C2 Q6', 'a choice between two kinds of switching for a real event; each reason must go with the right one',
      'A television company needs to send live pictures of a football match from the ground to its studio. It can rent a dedicated line, using circuit switching, for the length of the match, or it can send the pictures over the internet, using packet switching.',
      ('a', 'Explain two advantages of using the dedicated line.', S(4, 'the whole bandwidth is reserved for the company', 'so other users cannot slow it down', 'all of the data follows the same path', 'so it arrives in order with a constant, small delay', '#One mark for each advantage and one for its explanation.')),
      ('b', 'Explain two advantages of using the internet.', S(4, 'the company does not pay for a reserved line', 'because the links are shared with other users', 'if a link fails, packets can take a different route', 'so the pictures are not cut off completely', 'an internet connection is available at most grounds', 'so there is no need to arrange a special line for each match', '#One mark for each advantage and one for its explanation, up to a maximum of 4 marks.')),
      ('c', 'Describe one way of reducing the effect of packets that arrive late when the internet is used.', S(1, 'hold a few seconds of pictures in a buffer before they are shown')))

    A(HW, 1640, '2019 C2 Q4', 'three familiar technologies to match to a need; the marks are for a suitable reason each time',
      'A smartwatch can use Bluetooth, Wi-Fi and a mobile phone network (4G or 5G).',
      ('a', 'State which connection is most suitable for each of the following, giving a reason:\n- sending the wearer\'s heart rate to a phone in a pocket\n- downloading a 2 GB software update at home\n- making an emergency call during a run, without a phone.', S(6,
        'heart rate: Bluetooth', 'because it uses very little power and only a short range is needed', 'software update: Wi-Fi', 'because it has a high speed and does not use the mobile data allowance', 'emergency call: mobile network', 'because it covers a wide area and works away from home')),
      ('b', 'Explain why the watch does not keep all three connections switched on all of the time.', S(2, 'each radio uses power, even when little data is sent', 'and a watch has a small battery, so it would need charging more often')))

    # ---------------- internet and applications ----------------
    A(APPS, 1740, '2021 C2 Q9', 'two network models compared for one service, which needs consequences and not definitions',
      'A games company needs to send a 60 GB update to two million players on the same day. It can use a client-server system, or a peer-to-peer system in which players\' computers pass parts of the update to each other.',
      ('a', 'Explain the difference between the two systems in the way the update reaches a player.', S(2, 'client-server: every player downloads the whole update from the company\'s servers', 'peer-to-peer: a player downloads parts of the update from other players\' computers and passes on the parts already received')),
      ('b', 'Explain one advantage of each system for the company.', S(4, 'client-server: the company controls the files and can see who has downloaded them', 'so it can be sure that every player receives a genuine and up to date copy', 'peer-to-peer: the players provide most of the bandwidth', 'so the company needs fewer servers, and more players means more sources')),
      ('c', 'Explain how a player\'s computer could check that a part received from another player has not been changed.', S(2, 'calculate a hash of the part', 'and compare it with the hash published by the company, asking for the part again if they are different')))
    A(APPS, 1660, '2021 C2 Q9', 'intranet and VPN explained for one company, close to the 3 marks each of 2021',
      'A chain of veterinary practices has an intranet that holds its procedures, staff rotas and drug lists.',
      ('a', 'Explain the difference between an intranet and the internet.', S(2, 'an intranet is private and can be used only by people who belong to the organisation', 'the internet is a public worldwide network of networks', '!Do not accept "an intranet is a small internet".')),
      ('b', 'Describe two advantages of putting the procedures on an intranet rather than sending printed copies to each practice.', S(2, 'one copy is updated, so every practice always sees the current version', 'staff can search for what they need', 'there are no printing or postage costs')),
      ('c', 'Explain how a vet working at a farm can use the intranet safely over a public Wi-Fi network.', S(3, 'the vet connects through a virtual private network (VPN)', 'which encrypts all of the data between the laptop and the company\'s network', 'the vet must log in, so only authorised staff can connect')))

    # ---------------- banded essays ----------------
    A(TX, 1980, '2023 C2 Q12', 'one argument that needs routing, protocols and hardware together, from the area where candidates score least',
      'A hospital sends a high quality scan, stored in a very large file, to a specialist on another continent.\nDiscuss how network hardware and protocols work together so that the file arrives quickly, completely and securely.' + SYN,
      scheme=essay(9, 'The best answers follow the file from sender to receiver and deal with speed, completeness and security in turn.',
        'the file is compressed without loss, so there is less to send and no detail is lost', 'the file is divided into packets, each with addresses and a sequence number', 'a switch passes the frames to the hospital\'s router using MAC addresses', 'routers forward the packets using IP addresses and routing tables',
        'the route with the lowest cost is chosen, and packets can go around a failed or busy link', 'TCP sets up a connection by a three way handshake', 'lost or corrupted packets are found from acknowledgements and checksums and sent again', 'the packets are put back in order using the sequence numbers',
        'multiplexing lets the undersea cable carry this file with many other signals', 'the data is encrypted, because it passes through equipment owned by others', 'digital certificates or signatures show that the sender and receiver are genuine', 'the speed is limited by the slowest link, and latency over a long distance slows the acknowledgements',
        'UDP would have less delay but would not be suitable, because a missing part of a scan could affect a diagnosis'))
    A(HW, 1960, '2019 C2 Q13', 'the consultant report of 2019 applied to a network; components scored 31 to 42% when asked alone',
      'A new sixth form college will have 1,200 students, 100 staff and buildings on two sites that are 3 km apart. Students will use the college\'s desktop computers and tablets, and staff need access to confidential records from both sites.\nWrite a report recommending the network hardware and the measures needed to give a fast, reliable and secure service. Justify your recommendations.' + SYN,
      scheme=essay(11, 'The best answers justify each item from the needs of this college and consider speed, reliability and security.',
        'switches connect the desktop computers in each building, sending frames only where they are needed', 'cables to the desktop computers and between switches for high speed', 'wireless access points in every area for the tablets, enough for a full classroom', 'a router at each site to connect to the other site and to the internet',
        'the two sites joined by a rented fibre line or a VPN over the internet, to form a wide area network', 'a VPN is cheaper, but its speed is less certain than that of a dedicated line', 'servers for files, log in and printing, with duplicates so that one failure does not stop work', 'DHCP to give the many mobile devices their addresses automatically',
        'staff and student traffic kept on separate networks, so confidential records cannot be reached from student devices', 'a firewall between the college and the internet', 'encryption of wireless traffic and of data sent between the sites', 'usernames, passwords and access levels for every user', 'backups of the records held at the other site',
        'more than one link between the main switches, so a broken cable does not cut off a building'))
