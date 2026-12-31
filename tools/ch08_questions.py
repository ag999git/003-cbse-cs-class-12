"""Chapter 8 online: 60 new questions by type (31 Dec 2026; online plan section 5, O8-7). The answer is folded below each question.
Every number in an answer is worked out here; no question repeats one of the book or of the section pages.
Run:  py -3.12 -X utf8 tools/ch08_questions.py   (from the repository folder)."""
import difflib
import re

from ch08_common import D, MD, checks, fold, ok, table, write

(D / 'questions').mkdir(exist_ok=True)
GAP = r'\_' * 8
# question, answer, why, difficulty, section
MCQ = [
    ('What is true of **every** server? (a) It is the largest computer of the network. (b) It answers the requests of other computers. (c) It is connected to the Internet. (d) It has no screen.', '(b)', '"server" is the name of a job, not of a size. A small computer in an office without Internet can be a server.', 'E', '8.1'),
    ('Which of these is **not** a node? (a) a printer on the office network (b) a switch (c) the cable between the two (d) a phone on the Wi-Fi', '(c)', 'the cable is a **link**. A node is a device that sends, receives or passes on data.', 'M', '8.1'),
    ('Which came first? (a) NSFNET (b) the World Wide Web (c) TCP/IP as the standard of ARPANET (d) the first message on ARPANET', '(d)', 'the first message was sent in 1969. TCP/IP became the standard in 1982, NSFNET came in 1986 and the World Wide Web in 1990.', 'M', '8.2'),
    ('Frank watches a film on a website. In the words of data communication, the film is the (a) sender (b) message (c) medium (d) protocol', '(b)', 'the message is the data that is sent. The sender is the computer that keeps the film.', 'E', '8.3'),
    ('Which rate is the highest? (a) 0.005 Gbps (b) 4000 kbps (c) 3 Mbps (d) 2,000,000 bps', '(a)', 'change all four to Mbps: 5, 4, 3 and 2.', 'M', '8.4'),
    ('A file of 50 MB is sent at 80 Mbps. How long does it take? (a) 0.625 seconds (b) 4 seconds (c) 5 seconds (d) 40 seconds', '(c)', '50 × 8 = 400 megabits, and 400 ÷ 80 = 5. If you got 0.625, you forgot to change bytes to bits.', 'M', '8.4'),
    ('How long is an IPv6 address? (a) 32 bits (b) 48 bits (c) 64 bits (d) 128 bits', '(d)', '32 bits is IPv4, and 48 bits is a MAC address.', 'E', '8.5'),
    ('Which of these can be a MAC address? (a) `198.51.100.23` (b) `06:7B:20:C1:9D` (c) `06:7B:20:C1:9D:3F` (d) `06:7B:20:C1:9D:3G`', '(c)', 'a MAC address has 12 hexadecimal digits. (a) is an IP address, (b) has only 10 digits, and G in (d) is not a hexadecimal digit.', 'M', '8.5'),
    ('What does the header of a packet **not** tell? (a) the number of the packet (b) the address of the receiver (c) the address of the sender (d) which other people are using the same line', '(d)', 'the header has two addresses and the number of the packet.', 'E', '8.6'),
    ('In which technique is a line kept for two people even while they send nothing? (a) packet switching (b) circuit switching (c) both (d) neither', '(b)', 'the path is reserved until the two finish. This is why circuit switching is wasteful.', 'E', '8.6'),
    ('Which sentence about a coaxial cable is true? (a) It carries light. (b) It costs less than a twisted pair. (c) Its mesh protects the core from interference. (d) It is the fastest of the three cables.', '(c)', '(a) and (d) are true of optical fibre, and a twisted pair is the cheapest.', 'E', '8.7'),
    ('Which has the lowest frequency? (a) infrared (b) microwaves (c) all three are the same (d) radio waves', '(d)', 'in the order of rising frequency: radio waves, microwaves, infrared.', 'E', '8.8'),
    ('Which device sends and receives the Wi-Fi signals for a whole floor, and joins them to the wired network? (a) access point (b) repeater (c) hub (d) RJ45', '(a)', 'the access point makes the wireless LAN. At home it is usually inside the same box as the router.', 'E', '8.8'),
    ('Which two both have a MAC address? (a) Ethernet card and Wi-Fi card (b) RJ45 and Ethernet card (c) RJ45 and Wi-Fi card (d) twisted pair and RJ45', '(a)', 'both are network cards, and each gets a number from its maker. RJ45 is only a plug.', 'M', '8.9'),
]
FILL = [
    (f'A phone, a printer and a switch on the same network have one name in common: each is a {GAP} of the network.', 'node', 'a node is any device that can send, receive or pass on data.', 'E', '8.1'),
    (f'The company that sells you your Internet connection is called an {GAP} (three letters).', 'ISP', 'Internet service provider.', 'E', '8.1'),
    (f'The lowest frequency of a signal is 12 MHz and the highest is 30 MHz. Its bandwidth is {GAP} MHz.', '18', '30 − 12 = 18.', 'E', '8.4'),
    (f'The part of a packet that has the two addresses and the number is called the {GAP}.', 'header', 'the devices on the way read the address, and the receiver reads the number.', 'E', '8.6'),
    (f'Waves that go out in all directions are called {GAP}.', 'omnidirectional', '*omni* means *all*. Waves that go in one direction are **uni**directional.', 'M', '8.8'),
    (f'At the sender\'s end a modem {GAP} the signal; at the receiver\'s end it demodulates it.', 'modulates', 'it changes digital to analog, so that the signal can travel on the telephone line.', 'M', '8.9'),
]
TF = [
    ('The line from an office to the Internet is broken. The computers of the office can still send files to each other.', 'True', 'the office is a LAN, and a LAN does not need the Internet.', 'E', '8.1'),
    ('For some years ARPANET and NSFNET were at work at the same time.', 'True', 'NSFNET began in 1986, and ARPANET was closed in 1990.', 'M', '8.2'),
    ('A line of 8 Mbps can carry one megabyte in one second.', 'True', '8 megabits are 1 megabyte, because one byte is 8 bits.', 'M', '8.4'),
    ('Two devices on the same network may have the same IP address.', 'False', 'the address must find one device and no other.', 'E', '8.5'),
    ('A wireless network has no medium.', 'False', 'its medium is the waves that carry the signal, for example radio waves.', 'E', '8.8'),
    ('A repeater can join two networks that follow different protocols.', 'False', 'that is the work of a **gateway**. A repeater only makes the signal strong again.', 'E', '8.9'),
]
AR = [
    ('The electric motor of a lift does not disturb the data in an optical fibre.', 'An optical fibre carries light, not electric signals.', '(a)', 'electric machines disturb electric signals; light is not changed by them.', 'E', '8.7'),
    ('In packet switching the packets may arrive in the wrong order.', 'Every packet has its own number.', '(b)', 'both are true. But the order changes because the packets take **different routes**. The number is there to repair the order.', 'M', '8.6'),
    ('Microwave antennas often stand on towers.', 'Microwaves go out in all directions.', '(c)', 'they go in **one** direction and need a line of sight. That is why the antennas stand high.', 'E', '8.8'),
    ('A line of 100 Mbps brings a file of 100 MB in one second.', 'One byte is 8 bits.', '(d)', '100 MB are 800 megabits, so the file needs 800 ÷ 100 = 8 seconds.', 'M', '8.4'),
    ('To reach a computer in another network, a packet needs a router.', 'A router reads the IP address and sends the packet towards that address.', '(a)', 'a switch uses MAC addresses, and these help only inside one network.', 'M', '8.9'),
    ('An Ethernet card has a MAC address.', 'The RJ45 plug fits into the socket of an Ethernet card.', '(b)', 'both are true. But the card has its address because the **maker** gives one to every network card, not because of the plug.', 'M', '8.9'),
]
NAME = [
    ('One line is kept for a call from beginning to end. Nobody else can use it, even in the pauses.', 'Circuit switching', 'the line is reserved for the two.', 'E', '8.6'),
    ('At night all the pieces of a film take the same route, because it is free. In the evening they take several routes.', 'Packet switching', 'nothing is reserved; each packet goes where the way is free at that moment. The same route is allowed, but it is not a must.', 'M', '8.6'),
    ('It must not be bent sharply, and special tools are needed to join two pieces of it.', 'Optical fibre cable', 'its core is a thin thread of glass.', 'M', '8.7'),
    ('Two copper wires are twisted round each other, and a metal shield lies round them. Write the full name.', 'Shielded twisted pair (STP)', 'without the metal shield it is UTP, unshielded twisted pair.', 'M', '8.7'),
    ('Two dishes on the roofs of two high buildings must face each other exactly.', 'Microwaves', 'they go in one direction and need a line of sight.', 'E', '8.8'),
    ('It has a table with the MAC address of the computer at each socket.', 'Switch', 'with this table it can send the data to one socket only. A hub has no table.', 'E', '8.9'),
    ('It sends the same signal on, only stronger. It does not choose a route, and it does not change analog to digital.', 'Repeater', 'choosing the route is the work of a router; analog and digital are the work of a modem.', 'E', '8.9'),
    ('Everything that Alice\'s home sends to the outside world passes this point, and so does every answer.', 'Gateway', 'it is the door of a network. In most homes the router does this work too, but the word for "entry and exit point" is *gateway*.', 'M', '8.9'),
]
DEFINE = [
    ('Define: (a) node (b) link. Give one example of each.', '(a) A **node** is any device on a network that can send, receive or pass on data, for example a printer. (b) A **link** is the connection between two nodes, for example a network cable.', '½ for each definition and ½ for each example.', 'E', '8.1'),
    ('Give two differences between a LAN and a WAN.', '(1) A LAN stays inside one place, such as a home or an office; a WAN joins places far apart, such as cities or countries. (2) A LAN usually belongs to one owner; a WAN uses lines and devices of many owners. *Examples:* the network of a school lab; the Internet.', '1 for each difference. Write **both** halves of each.', 'E', '8.1'),
    ('What is the difference between a client and a server? Give one example with both.', 'A **client** asks for something; a **server** keeps something and answers the requests. *Example:* Judy\'s phone asks for a page of a website (client), and the computer that keeps the website sends it (server).', '1 for the difference, 1 for the example.', 'E', '8.1'),
    ('Define: (a) message (b) communication medium.', '(a) The **message** is the data that is sent, such as text, a picture, sound or a video. (b) The **communication medium** is the path on which the message travels, such as a cable or radio waves.', '1 for each definition.', 'E', '8.3'),
    ('Define data transfer rate and give its unit. How does the bandwidth of a medium influence it?', 'The **data transfer rate** is the number of bits sent in one second. Its unit is bits per second (bps). A higher bandwidth allows a higher data transfer rate.', '1 for the definition, ½ for the unit, ½ for the influence.', 'M', '8.4'),
    ('Give two differences between IPv4 and IPv6.', '(1) An IPv4 address has 32 bits; an IPv6 address has 128 bits. (2) IPv4 is written as four decimal numbers with dots; IPv6 is written as eight groups of hexadecimal digits with colons.', '1 for each difference. *Also accepted:* IPv6 has far more addresses.', 'E', '8.5'),
    ('Define: (a) switching (b) packet.', '(a) **Switching** is finding a path through the nodes of a large network, from the sender to the receiver. (b) A **packet** is a small piece of a message, with the addresses of the sender and the receiver and its own number.', '1 for each definition.', 'E', '8.6'),
    ('Give two differences between a twisted pair cable and a coaxial cable.', '(1) A twisted pair has two copper wires twisted round each other; a coaxial cable has one copper core inside a copper mesh. (2) A twisted pair is cheaper; a coaxial cable is better protected from interference and carries the signal further.', '1 for each difference. *Also accepted:* the use, LANs and telephones or cable television.', 'M', '8.7'),
    ('Give two differences between radio waves and infrared waves.', '(1) Radio waves go in all directions; infrared goes from point to point. (2) Radio waves can go far, and at low frequencies they pass through walls; infrared stays inside a room. *Examples:* FM radio; a television remote.', '1 for each difference.', 'E', '8.8'),
    ('Give two differences between a switch and a router.', '(1) A switch joins the computers of **one** network; a router joins **different** networks. (2) A switch uses the MAC address; a router uses the IP address.', '1 for each difference.', 'M', '8.9'),
]
WHATIF = [
    ('… the server of the store\'s office is switched off, and everything else works?', 'Nobody can open the list of orders, because the server keeps it. The network is still there: the clients can send files to each other and use a printer that is joined to the switch.', 'E', '8.1'),
    ('… you divide without changing bytes to bits? The file has 60 MB, and the line 40 Mbps.', 'You get 60 ÷ 40 = 1.5 seconds, which is **eight times too short**. The right way: 60 × 8 = 480 megabits, and 480 ÷ 40 = **12 seconds**.', 'M', '8.4'),
    ('… a file is twice as large, and the line is twice as fast?', 'The time stays **the same**. Try it: 10 MB at 20 Mbps is 80 ÷ 20 = 4 seconds; 20 MB at 40 Mbps is 160 ÷ 40 = 4 seconds.', 'M', '8.4'),
    ('… two computers of one network are given the same IP address?', 'The network cannot know which of the two is meant. Data may reach the wrong computer or none, and at least one of the two has trouble with its connection. Each must get an address of its own.', 'M', '8.5'),
    ('… a message is cut into five packets, and only 1, 2, 4 and 5 arrive?', 'The receiver sees from the numbers that packet **3** is missing. It can be sent again. Only this one packet travels a second time, not the whole message.', 'M', '8.6'),
    ('… Alice and Bob say nothing for a minute during a call? Answer for both switching techniques.', '**Circuit switching:** the line stays reserved and empty; nobody else can use it. **Packet switching:** no line is kept for them, so the packets of other people use it.', 'M', '8.6'),
    ('… a UTP cable is laid right beside the electric cables of a big machine?', 'The machine disturbs the signal: there is **interference**, and data may arrive with mistakes. An STP cable is better, because it has a metal shield. An optical fibre is the best: light is not disturbed.', 'M', '8.7'),
    ('… a tall building is built exactly between two microwave dishes?', 'The connection stops: microwaves need a **line of sight**. The dishes must be put higher, or a dish between them must pass the signal on. A cable is another way.', 'E', '8.8'),
    ('… the RJ45 plug comes out of Carol\'s computer? The office has a switch.', 'Only Carol is cut off. The others have their own cables to the switch and go on working.', 'E', '8.9'),
    ('… Carol sends a file to Frank and, at the same moment, Dave sends one to Grace? Answer for a hub and for a switch.', '**Hub:** each file goes to all, so the signals **collide** and must be sent again. **Switch:** each file goes only to its own socket, so both arrive at the same time without a collision.', 'M', '8.9'),
]
LETTERS = '(a) Both A and R are true, and R explains A. (b) Both are true, but R does not explain A. (c) A is true, R is false. (d) A is false, R is true.'
ALL = []


def page(name, title, note, items):
    write(f'questions/{name}.md', f'# Chapter 8: Computer networks 1: {title} ({len(items)})\n\n*Chapter 8 · Questions (online). {note} Write your answer first, then open ours. In brackets: '
          'the difficulty (E easy, M medium) and the section of the book. None repeats a question printed in the book.*\n\n' + ''.join(items))
    ALL.append((name, title, len(items)))


def one(items, end='. *Why:* '):
    return [f'**Q{i}.** {q} *({d}&nbsp;·&nbsp;{s})*\n\n' + fold(f'**{a}**{end}{w}') for i, (q, a, w, d, s) in enumerate(items, 1)]


def facts():
    """the numbers in the answers"""
    ok([0.005 * 1000, 4000 / 1000, 3, 2_000_000 / 10**6] == [5, 4, 3, 2])
    ok(50 * 8 / 80 == 5 and 50 / 80 == 0.625 and 30 - 12 == 18 and 100 * 8 / 100 == 8)
    ok(60 / 40 == 1.5 and 60 * 8 / 40 == 12 and 12 / 1.5 == 8 and 10 * 8 / 20 == 20 * 8 / 40 == 4)
    mac = lambda s: bool(re.fullmatch(r'[0-9A-F]{2}(:[0-9A-F]{2}){5}', s))
    ok([mac(x) for x in re.findall(r'`([^`]+)`', MCQ[7][0])] == [False, False, True, False])
    for y, w in ((1969, 'ARPANET, 1969'), (1982, 'in 1982'), (1986, 'NSFNET, 1986'), (1990, 'closed in 1990'), (1990, 'In 1990 Tim Berners-Lee')):
        ok(w in MD, w)


def different():
    plain = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`\\_]|\([a-dA-D]\).*|\[\d\]', '', s)).strip().lower()
    printed = [plain(x) for x in re.findall(r'^\*\*(?:Q?\d+\.)\*\* (.+)$', MD, re.M) + re.findall(r'^\(\d\) (.+)$', MD, re.M)
               + re.findall(r'^\*\*(?:Define|Differentiate|Name)\.\*\* (.+)$', MD, re.M) + re.findall(r'^\*\*([^*]+\?)\*\* \*\*Answer', MD, re.M)]
    practice = [plain(x) for p in D.glob('more-8-*.md') for x in re.findall(r'^\*\*\d+\.\*\* (.+)$', p.read_text(encoding='utf-8'), re.M)]
    ok(len(printed) >= 70 and len(practice) >= 75, (len(printed), len(practice)))
    mine = [x[0] for x in MCQ + FILL + TF + NAME + DEFINE + WHATIF] + [f'A: {a} R: {r}' for a, r, *_ in AR]
    ok(len(set(mine)) == 60)
    near = sorted(((difflib.SequenceMatcher(None, plain(a), b).ratio(), plain(a)[:110], b[:110]) for a in mine for b in printed + practice if len(b) > 25), reverse=True)[:12]
    for x in near:
        print(round(x[0], 2), '|', x[1], '|', x[2])
    ok(near[0][0] < 0.85, near[0])


if __name__ == '__main__':
    facts()
    page('01-mcq', 'multiple-choice questions', 'One mark each.', one(MCQ))
    page('02-fill-in', 'fill in the blanks', 'One mark each.', one(FILL))
    page('03-true-false', 'true or false', 'One mark each.', one(TF))
    page('04-assertion-reason', 'assertion and reason', 'One mark each. ' + LETTERS,
         [f'**Q{i}.** **A:** {a} **R:** {r} *({d}&nbsp;·&nbsp;{s})*\n\n' + fold(f'**{x}** *Why:* {w}') for i, (a, r, x, w, d, s) in enumerate(AR, 1)])
    page('05-name-it', 'name the device, the medium or the technique', 'One mark each. The question does not say which of the three is wanted: decide that first.', one(NAME))
    page('06-define-differentiate', 'define or differentiate', 'Two marks each.', [f'**Q{i}.** {q} *({d}&nbsp;·&nbsp;{s})*\n\n' + fold(f'{a}\n\n*Marks:* {w}') for i, (q, a, w, d, s) in enumerate(DEFINE, 1)])
    page('07-what-happens-if', 'what happens if…?', 'Two marks each. Say what happens **and** why.', [f'**Q{i}.** What happens if {q[2:]} *({d}&nbsp;·&nbsp;{s})*\n\n' + fold(a) for i, (q, a, d, s) in enumerate(WHATIF, 1)])
    total = sum(n for *_, n in ALL)
    ok([n for *_, n in ALL] == [14, 6, 6, 6, 8, 10, 10] and total == 60, ALL)
    for q, a, *_ in MCQ:
        ok(all(q.count(f'({x})') == 1 for x in 'abcd'), q)
    ok({a for _, a, *_ in MCQ} == {'(a)', '(b)', '(c)', '(d)'} == {x[2] for x in AR})
    different()
    write('questions/index.md', '# Chapter 8: Computer networks 1: questions\n\n*Chapter 8 · Questions (online). '
          f'{total} questions with answers, by type: "More are online, sorted by type", as the book says before its own questions. None repeats a question printed in the book.*\n\n'
          + table(['Page', 'Questions'], [[f'[{t[0].upper() + t[1:]}]({n}.md)', k] for n, t, k in ALL] + [['**All**', f'**{total}**']], 'lc')
          + 'All of them are new. The questions that are based on the CBSE papers stand in the book, each with its paper.\n\n'
          '**Short of time?** Begin with *Name the device, the medium or the technique*, and then do *Which device?* on the [page of section 8.9](../more-8-9-which-device.md): eight of the ten recent papers ask about the devices. '
          '*What happens if…?* shows you whether you have really understood the chapter.\n')
    print(total, 'questions;', checks[0], 'checks passed')
