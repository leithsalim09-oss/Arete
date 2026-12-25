"""Networks: lowest cost routes from link speeds (Oct 2020 Q5, 2023 Q11), transfer times (2023 Q11(b)), cloud upload
times with a per-file overhead (Oct 2021 Q11), and the describe items (2019 Q4 network components, 2023 Q10 TCP/IP,
Oct 2020 Q6 serial/parallel and collisions, SAM Q6 duplex, Oct 2021 Q9 internet applications). Every cost, route and
time is computed here; routes are only used when the cheapest route is unique."""
import heapq, random, math
from fractions import Fraction as F
from core import svg_graph, svg_tables, pts, named

TOPIC = 'Networks'
CALC, PROT, HW, TX, APPS = 'Routing and transfer times', 'Protocols', 'Network hardware', 'Data transmission', 'Internet and applications'

SPEEDS = [1000, 500, 250, 200, 125, 100, 50, 40, 25, 20]  # Kbps; 1 Mbps / speed is a whole number
LAYOUTS = [
    {'A': (0, 50), 'B': (30, 5), 'C': (30, 95), 'D': (65, 50), 'E': (100, 5), 'F': (100, 95)},
    {'A': (0, 10), 'B': (40, 0), 'C': (0, 90), 'D': (45, 55), 'E': (100, 20), 'F': (80, 100), 'G': (100, 65)},
    {'P': (0, 50), 'Q': (25, 0), 'R': (25, 100), 'S': (55, 30), 'T': (55, 85), 'U': (85, 5), 'V': (100, 60), 'W': (80, 100)},
]
EDGES = [
    [('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'D'), ('B', 'E'), ('D', 'E'), ('D', 'F'), ('C', 'F'), ('E', 'F')],
    [('A', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'D'), ('B', 'E'), ('C', 'D'), ('C', 'F'), ('D', 'G'), ('E', 'G'), ('F', 'G'), ('D', 'F')],
    [('P', 'Q'), ('P', 'R'), ('Q', 'S'), ('R', 'S'), ('R', 'T'), ('S', 'U'), ('S', 'T'), ('U', 'V'), ('T', 'V'), ('T', 'W'), ('V', 'W'), ('Q', 'U')],
]

def cost(speed): return 1000 // speed

def paths(nodes, edges, w, s, t):
    """all cheapest paths from s to t"""
    adj = {n: [] for n in nodes}
    for (a, b), x in zip(edges, w): adj[a].append((b, x)); adj[b].append((a, x))
    best = {s: 0}; pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > best.get(u, 1e9): continue
        for v, x in adj[u]:
            if d + x < best.get(v, 1e9): best[v] = d + x; heapq.heappush(pq, (d + x, v))
    res = []
    def walk(u, path, d):
        if d > best[t]: return
        if u == t: res.append(path); return
        for v, x in adj[u]:
            if v not in path: walk(v, path + [v], d + x)
    walk(s, [s], 0)
    return best[t], res

def g_graph(rng, k):
    nodes, edges = LAYOUTS[k], EDGES[k]
    while True:
        sp = [rng.choice(SPEEDS) for _ in edges]
        w = [cost(x) for x in sp]
        names = list(nodes)
        pairs = []
        for _ in range(30):
            s, t = rng.sample(names, 2)
            c, ps = paths(nodes, edges, w, s, t)
            if len(ps) == 1 and len(ps[0]) >= 4 and (s, t) not in pairs and (t, s) not in pairs: pairs.append((s, t))
            if len(pairs) == 2: break
        if len(pairs) == 2: return nodes, edges, sp, w, pairs

def lab(x): return '%d Kbps' % x if x < 1000 else '1 Mbps'

def g_transfer(rng):
    kb = rng.choice([150, 180, 240, 300, 360, 420, 512, 640, 750, 900])
    kbps = rng.choice([100, 125, 160, 200, 250, 400, 500])
    b = kb * 1024; bits = b * 8; kbits = F(bits, 1000); sec = kbits / kbps
    q = 'Calculate, to the nearest second and showing all of your working, the time required to transfer a %d KB file over a link with a speed of %d Kbps. Assume 1 KB = 1024 bytes and 1 Kb = 1000 bits.' % (kb, kbps)
    rows = [['1', '%d x 1024 = %d bytes' % (kb, b)], ['1', '%d x 8 = %d bits' % (b, bits)], ['1', '%d / 1000 = %s Kb' % (bits, ('%.3f' % float(kbits)).rstrip('0').rstrip('.'))], ['1', '%s / %d = %.2f, so %d seconds' % (('%.3f' % float(kbits)).rstrip('0').rstrip('.'), kbps, float(sec), int(math.floor(float(sec) + 0.5)))]]
    return q, rows

def register(B):
    rng = random.Random(404)
    for i in range(12):
        k = i % 3
        nodes, edges, sp, w, pairs = g_graph(rng, k)
        fig = svg_graph(nodes, [(a, b, lab(x)) for (a, b), x in zip(edges, sp)])
        ex_i = next(j for j, x in enumerate(sp) if x not in (1000,) and 1000 // x > 1)
        (ea, eb), es = edges[ex_i], sp[ex_i]
        stem = ('The diagram in Figure 1 shows a network of nodes and the speed of each link. The cost of a link is calculated as 1 Mbps divided by the link speed, so the link between %s and %s, at %d Kbps, has a cost of 1000 / %d = %d. Routers choose the route with the lowest total cost.' % (ea, eb, es, es, 1000 // es))
        rows = []
        for s, t in pairs:
            c, ps = paths(nodes, edges, w, s, t)
            rows.append((s, t, c, ps[0]))
        if i % 2 == 0:
            tab_rows = [[s + ' to ' + t, '', ''] for s, t, c, p in rows]
            parts = [('a', 'Complete the table below to show the lowest cost and the route for each pair of nodes.\n| From / To | Lowest cost | Route |\n' + '\n'.join('| %s to %s | | |' % (s, t) for s, t, c, p in rows),
                      [r for s, t, c, p in rows for r in (['1', '%s to %s: cost %d' % (s, t, c)], ['1', 'route %s' % ', '.join(p)])]),
                     ('b', g_transfer(rng)[0], None)]
            qb, rb = g_transfer(rng)
            parts[1] = ('b', qb, rb)
            B.add(TOPIC, CALC, stem, parts=parts, source='2023 C2 Q11', style='exam', rating=1800, tpl='net_route_2023', diagram=fig,
                  explanation='Work out the cost of every link first, then compare the totals of the possible routes. Costs: ' + ', '.join('%s%s %d' % (a, b, c) for (a, b), c in zip(edges, w)) + '.')
        else:
            others = [(a, b, c) for ((a, b), c) in zip(edges, w)]
            s, t, c, p = rows[0]
            B.add(TOPIC, CALC, stem, parts=[
                ('a(i)', 'Calculate the cost of every other link in the network.', [['', 'One mark for each half of the links correct.'], ['1', ', '.join('%s%s %d' % (a, b, x) for a, b, x in others[:len(others) // 2])], ['1', ', '.join('%s%s %d' % (a, b, x) for a, b, x in others[len(others) // 2:])]]),
                ('a(ii)', 'State the lowest cost route from %s to %s.' % (s, t), [['1', '%s, total cost %d' % (' to '.join(p), c)]]),
                ('b', 'Explain the need for multiplexing in a network such as this.', [['1', 'many signals or messages are combined to share one link'], ['1', 'so expensive long distance links are used efficiently, carrying several messages at the same time']])],
                source='2020 C2 Q5', style='exam', rating=1760, tpl='net_route_2020', diagram=fig)
        s, t, c, p = rows[-1]
        B.add(TOPIC, CALC, stem + '\nState the lowest cost route from %s to %s and its total cost.' % (s, t), scheme=[['1', 'route %s' % ', '.join(p)], ['1', 'cost %d' % c]], style='skill', rating=1700, tpl='net_route_skill', diagram=fig)
    for i in range(10):
        q, rows = g_transfer(rng)
        B.add(TOPIC, CALC, q, scheme=rows, style='skill', rating=1720, tpl='net_transfer', explanation='Bytes use 1024; bits use 1000. Divide the number of Kb by the speed in Kbps to get seconds.')
    # Oct 2021 Q11: three cloud providers with an overhead per file
    for i in range(5):
        files = rng.choice([20000, 40000, 50000, 60000, 80000])
        tb = rng.choice([F(1), F(3, 2), F(2), F(5, 2)])
        bits = tb * 10 ** 12 * 8
        provs = []
        for name in ('P1', 'P2', 'P3'):
            up = rng.choice([100, 125, 150, 200, 250])
            ov = rng.choice([F(1), F(3, 2), F(2), F(5, 2), F(1, 2)])
            down = rng.choice([150, 200, 250, 300, 400])
            provs.append((name, up, ov, down))
        hrs = [(n, bits / (up * 10 ** 6) / 3600, files * ov / 3600) for n, up, ov, down in provs]
        fig = svg_tables([('Cloud storage providers', ['Provider', 'Upload speed (Mbps)', 'Overhead per file (s)', 'Download speed (Mbps)'], [[n, str(up), ('%.1f' % float(ov)), str(down)] for n, up, ov, down in provs])])
        rows = []
        for n, a, b in hrs:
            rows += [['1', '%s upload %s hours' % (n, '%.1f' % float(a))], ['1', '%s overhead %s hours, total %s hours' % (n, '%.1f' % float(b), '%.1f' % float(a + b))]]
        best = min(hrs, key=lambda h: h[1] + h[2])
        B.add(TOPIC, CALC, 'A design company wants to back up %d files, totalling %s TB, to cloud storage. Details of three providers are shown in Figure 1. Assume 1 TB = 1,000,000,000,000 bytes and 1 Mb = 1,000,000 bits.' % (files, ('%.1f' % float(tb)).rstrip('0').rstrip('.')),
              parts=[('a', 'Calculate the time, in hours, needed to upload all of the files to each provider, including the overhead for each file.', rows),
                     ('b', 'Recommend one provider, justifying your choice.', [['1', 'a choice consistent with (a), for example %s, which is quickest to upload' % best[0]], ['1', 'justified using another column, such as a faster download speed for restoring files day to day']])],
              source='2021 C2 Q11', style='exam', rating=1900, tpl='net_cloud', diagram=fig,
              explanation='Upload time = total bits / (Mbps x 1,000,000) seconds; overhead = number of files x seconds per file. Divide seconds by 3600 for hours. Total bits = %s x 10^12 x 8.' % ('%.1f' % float(tb)).rstrip('0').rstrip('.'))
    # describe items
    comp = [
        ('a switch', ['connects devices within a LAN', 'keeps a table of the MAC addresses of the devices on each port', 'reads the destination address of each frame and sends it only to that port, reducing traffic']),
        ('a router', ['forwards packets between different networks', 'reads the destination IP address of each packet', 'uses a routing table to choose the best route, for example the lowest cost']),
        ('a multiplexor', ['combines several signals onto one link and separates them at the other end', 'by time division (each signal takes a time slot) or frequency division', 'used where many terminals share one line, such as the internet backbone']),
        ('a wireless access point', ['lets wireless devices connect to a wired network', 'sends and receives radio signals using Wi-Fi standards', 'usually needs a password, with traffic encrypted using WPA2 or WPA3']),
        ('a network interface card', ['the hardware that connects a device to a network', 'has a unique MAC address', 'converts data into signals for the transmission medium and back']),
        ('a gateway', ['connects two networks that use different protocols', 'translates (converts) data between the protocols', 'for example between a LAN and the internet']),
        ('a bridge', ['joins two segments of a LAN', 'passes on only the frames meant for the other segment', 'so it reduces traffic on each segment']),
    ]
    sets = [(0, 3, 4), (1, 5, 6), (3, 2, 1), (4, 0, 5), (6, 1, 2), (5, 3, 0)]
    for a, b, c in sets:
        parts = [(chr(97 + j), 'Describe the function of %s.' % comp[x][0], pts(comp[x][1])) for j, x in enumerate((a, b, c))]
        B.add(TOPIC, HW, 'Describe the functions of the following components in a network.', parts=parts, source='2019 C2 Q4', style='exam', rating=1640, tpl='net_hw')
    for name, p in comp:
        B.add(TOPIC, HW, 'Describe the function of %s in a network.' % name, scheme=pts(p), style='skill', rating=1600, tpl='net_hw_skill')
    D = []
    def d(sub, q, rows=None, parts=None, src='', r=1640, style='exam'): D.append((sub, q, rows, parts, src, r, style))
    d(PROT, 'TCP/IP is a set of protocols used on the internet.', parts=[('a', 'State the main role of the IP and TCP layers.', [['1', 'IP: addressing and routing each packet to the right destination'], ['1', 'TCP: sets up the connection, puts packets back in order and checks for errors, asking for lost packets to be resent']]),
      ('b', 'Describe how TCP sets up a connection and makes sure data arrives correctly.', pts(['three-way handshake: the client sends SYN', 'the server replies SYN-ACK', 'the client replies ACK and the connection is open', 'data is split into numbered packets, which are reassembled in order at the destination', 'packets that are not acknowledged are resent'], 4))], src='2023 C2 Q10', r=1760)
    d(PROT, 'Explain the purpose of each of the following protocols: HTTP, FTP, SMTP and IMAP.', pts(['HTTP: requests and transfers web pages between a browser and a web server (HTTPS encrypts it)', 'FTP: transfers files between a client and a server, for example uploading a website', 'SMTP: sends email from a client to a mail server and between mail servers', 'IMAP: lets a client read email that stays on the server, so it is in sync on every device']), src='2023 C2 Q10', r=1620)
    d(PROT, 'Explain the purpose of DHCP when a laptop joins a network.', [['1', 'a DHCP server automatically gives the laptop an IP address'], ['1', 'and other settings such as the default gateway and DNS server, for a set lease time'], ['ALT 1', 'so addresses are not typed in by hand and two devices are never given the same address']], src='2023 C2 Q10', r=1640)
    d(PROT, 'Compare TCP and UDP, and give a suitable use of each.', pts(['TCP is connection based, using a handshake', 'TCP guarantees delivery and order by resending lost packets', 'UDP sends packets without setting up a connection or checking they arrive', 'so UDP is faster with less overhead', 'TCP use: web pages, email or file downloads, where every bit must arrive', 'UDP use: live video calls, streaming or online games, where speed matters more than a lost packet'], 4), src='2023 C2 Q10', r=1720)
    d(PROT, 'Explain what is meant by handshaking when two devices communicate.', [['1', 'an exchange of signals before data is sent'], ['1', 'to agree that both devices are ready and on the settings to use, such as speed and protocol']], src='2023 C2 Q10', r=1600, style='skill')
    d(PROT, 'Explain why standards and protocols are needed in networking.', pts(['so hardware and software from different manufacturers can work together', 'every device follows the same rules for addressing, format and error checking', 'so data sent by one device can be understood by another', 'for example Wi-Fi follows the IEEE 802.11 standards'], 3), src='2019 C2 Q4', r=1600)
    d(TX, 'Data can be sent using serial or parallel transmission.', parts=[('a', 'Describe parallel transmission and give an example of where it is used.', [['1', 'several bits (for example a byte) are sent at the same time on separate wires, so it is fast'], ['1', 'example: the buses on a motherboard']]),
      ('b', 'Describe serial transmission and give an example of where it is used.', [['1', 'bits are sent one after another on a single channel, which is reliable over long distances'], ['1', 'example: USB or network cables']]),
      ('c', 'Explain why parallel transmission is not used over long distances.', [['1', 'the bits on different wires arrive at slightly different times (skew)'], ['1', 'and crosstalk between the wires corrupts data, so it is only reliable over short distances']])], src='2020 C2 Q6', r=1640)
    d(TX, 'A small office network uses a bus topology.', parts=[('a', 'Explain how collisions can occur on a bus network, and how they are dealt with.', pts(['the bus carries data in both directions and is shared by every device', 'two devices may transmit at the same time and their signals collide', 'the collision is detected because the signal is corrupted', 'both devices stop and each waits a random time before trying again'])),
      ('b', 'Explain why collisions do not happen on a token ring network.', [['1', 'data travels in one direction only'], ['1', 'a device can only send when it holds the single token, so two devices never send at once']])], src='2020 C2 Q6', r=1700)
    d(TX, 'Describe simplex, half duplex and full duplex transmission, giving an example of each.', parts=[('a', 'simplex', [['1', 'data travels in one direction only, for example a computer sending to a printer or a TV broadcast']]), ('b', 'half duplex', [['1', 'data travels both ways but only one direction at a time, for example a walkie-talkie']]), ('c', 'full duplex', [['1', 'data travels both ways at the same time, for example a phone call']])], src='SAM C2 Q6', r=1560)
    d(TX, 'Compare circuit switching and packet switching.', pts(['circuit switching sets up a dedicated path for the whole communication', 'the path is reserved even when no data is sent, so the bandwidth can be wasted', 'packet switching splits data into packets that can take different routes', 'packets are reassembled in order at the destination using sequence numbers', 'packet switching shares links efficiently and can route around failures'], 4), src='2020 C2 Q6', r=1680)
    d(TX, 'Describe the contents of a data packet sent across the internet.', pts(['header: the source and destination IP addresses', 'header: the packet sequence number and the protocol', 'payload: the data being sent', 'trailer: an error check such as a checksum, and an end of packet marker'], 3), src='2023 C2 Q10', r=1620)
    d(TX, 'Explain one disadvantage of using a multiplexer.', [['1', 'if the shared link fails, every connection that uses it is lost'], ['1', 'and the equipment to combine and separate the signals adds cost and complexity']], src='2020 C2 Q5', r=1660, style='skill')
    d(TX, 'Explain the terms bandwidth and latency, and how each affects the transfer of a large file.', parts=[('a', 'bandwidth', [['1', 'the amount of data that can be sent per second (the bit rate)'], ['1', 'higher bandwidth means a large file transfers more quickly']]), ('b', 'latency', [['1', 'the delay before data starts to arrive'], ['1', 'it matters little for one large file, but a lot for many small messages or live calls']])], src='2021 C2 Q1', r=1640)
    d(APPS, 'An architects\' firm uses instant messaging, video conferencing and cloud file sharing to work with clients.\nDescribe the distinguishing characteristics of each.', parts=[
      ('a', 'instant messaging', pts(['text messages delivered in real time', 'both users are usually online at the same time', 'shows when people are online and can send files and images'], 3)),
      ('b', 'video conferencing', pts(['live audio and video between two or more sites', 'needs a camera, microphone and a fast connection', 'a codec compresses the video and audio', 'screens and documents can be shared'], 3)),
      ('c', 'cloud file sharing', pts(['files are stored on a remote server and reached over the internet', 'several people can open and edit the same file, with version history', 'access permissions control who can view or edit'], 3))], src='2021 C2 Q9', r=1620)
    d(APPS, 'Explain how the Domain Name System (DNS) is used when a user types a web address into a browser.', pts(['the browser asks a DNS server for the IP address of the domain name', 'if that server does not know it, the request is passed up the DNS hierarchy', 'the IP address is sent back to the browser', 'which then requests the page from the web server at that IP address'], 3), src='2023 C2 Q10', r=1680)
    d(APPS, 'Explain the difference between the internet and the World Wide Web.', [['1', 'the internet is the worldwide network of connected networks (the hardware and the links)'], ['1', 'the World Wide Web is a service that runs on the internet: web pages linked by hyperlinks, reached with HTTP']], src='2021 C2 Q1', r=1540, style='skill')
    d(APPS, 'Explain the difference between an IP address and a MAC address.', [['1', 'an IP address identifies a device on a network and can change, for example when it joins a new network'], ['1', 'a MAC address is fixed into the network card by the maker and identifies the hardware on the local network']], src='2021 C2 Q1', r=1580, style='skill')
    d(HW, 'A college wants staff and students to use their own laptops and phones on its network.\nDescribe the hardware needed for a wireless network and two problems the college should plan for.', parts=[
      ('a', 'Describe the hardware needed.', pts(['wireless access points around the site', 'wireless network interface cards in each device', 'a router or switch connecting the access points to the wired network and the internet'], 2)),
      ('b', 'Describe two problems the college should plan for.', named(['security: signals can be picked up outside the building, so WPA3 encryption and log-ins are needed', 'weak signals: walls block radio waves, so more access points are needed', 'shared bandwidth: many users connect at once, so the network slows down at busy times', 'malware: the college cannot control what is on a personal device, so infected ones must be kept off the main network'], 4,
        note='One mark for each problem and one for its expansion, up to a maximum of 4 marks.'))], src='2019 C2 Q4', r=1660)
    for i, (sub, q, rows, parts, src, r, style) in enumerate(D):
        B.add(TOPIC, sub, q, scheme=rows, parts=parts, source=src if style == 'exam' else '', style=style, rating=r, tpl='net_d%d' % i)
