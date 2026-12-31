"""Chapter 8 online: the pages of sections 8.1 to 8.5 (31 Dec 2026; online plan O8-1, O8-4, O8-5, O8-8).
Every sum and every address is worked out here by program; the answer texts are compared with the results.
Run:  py -3.12 -X utf8 tools/ch08_pages_a.py [8.1 ...]   (from the repository folder)."""
import ipaddress
import re

from ch08_common import BEYOND, MD, SCRIPT, fig, head, item, make, ok, pick, table, write


# ------------------------------------------------------------------ 8.1
def p1():
    t = head('Online for 8.1: server or client, LAN or WAN?', '8.1', 'Ten short situations from daily life.')
    t += '''## Practice: ten situations {#practice}

In each situation, answer three questions:

- **Which device is the server?** It keeps something and answers requests.
- **Which device is the client?** It asks.
- **Is the network a LAN or a WAN?** One place, or places far apart?

'''
    S = [('Dave works in the office of the online store. His computer asks for the list of today\'s returns. The list is kept on the computer in the next room.',
          'the computer in the next room', 'Dave\'s computer', 'LAN', 'Both computers are in one office.'),
         ('Heidi takes money from a cash machine in Chennai. The machine asks the bank\'s computer in Mumbai whether there is enough money in her account.',
          'the bank\'s computer', 'the cash machine', 'WAN', 'The two are in different cities. A client need not look like a computer: what counts is that it **asks**.'),
         ('In a town library, a reader types the name of a book on the screen near the door. The list of all the books is on a computer behind the counter.',
          'the computer behind the counter', 'the computer near the door', 'LAN', 'Everything is in one building.'),
         ('Ivan\'s films are stored on the computer in his bedroom. He watches one of them on the television in the living room, over the Wi-Fi of the house.',
          'the computer in the bedroom', 'the television', 'LAN', 'One home is one place. That there is no cable changes nothing.'),
         ('Judy opens a weather page on her phone. The page comes from a computer in another country.',
          'the computer in the other country', 'Judy\'s phone', 'WAN', 'Her request goes over the Internet, the largest WAN.'),
         ('In a hospital, a doctor opens an X-ray picture on a tablet. The pictures are kept on one computer in the same building.',
          'the computer that keeps the pictures', 'the tablet', 'LAN', 'The doctor walks about with the tablet, but stays inside the building.'),
         ('At a railway station in Pune, the clerk\'s computer asks for the free seats of a train. The seats of all trains are kept on a computer in Delhi.',
          'the computer in Delhi', 'the clerk\'s computer', 'WAN', 'Pune and Delhi are far apart.'),
         ('A company has offices in Kochi and in Jaipur. Oscar, in Kochi, opens a price list that is kept on a computer in the Jaipur office.',
          'the computer in Jaipur', 'Oscar\'s computer', 'WAN', '**A trap:** both offices belong to one company. But the distance decides, not the owner.'),
         ('Grace and three friends play a game on four phones in one room, with no Internet. Grace\'s phone keeps the score, and the other phones ask it for the score.',
          'Grace\'s phone', 'the other three phones', 'LAN', 'One server can have many clients, and a phone can be a server too.'),
         ('The store\'s order computer in the office, which answers the other computers all day, now asks its maker\'s computer in another country for a new version of a program.',
          'the maker\'s computer', 'the store\'s order computer', 'WAN', '**A trap:** all day the order computer is a server. At this moment it asks, so now it is a client. Server and client are **jobs**, not kinds of machine.')]
    for i, (q, s, c, n, why) in enumerate(S, 1):
        t += item(i, q, f'**Server:** {s}. **Client:** {c}. **{n}.**\n\n{why}')
    ok(len(S) == 10 and sum(x[3] == 'LAN' for x in S) == 5)
    t += '**What to remember:** ask *who asks?* for the client, *who answers?* for the server, and *how far apart?* for LAN or WAN.\n'
    write('more-8-1-server-client-lan-wan.md', t)


# ------------------------------------------------------------------ 8.2
def p2():
    t = head('Online for 8.2: the story of the Internet', '8.2', 'The events of the book once more, with the people behind them.')
    t += '## The story of the Internet {#story}\n\n' + BEYOND.format('For the exam, the three names and their order are enough: ARPANET, NSFNET, the Internet. This page is for reading.')
    t += fig('c08-col-first-message.png', 'The first message from UCLA to SRI: L and O arrived, then the computer crashed', 'The first message, 29 October 1969.')
    t += '''**1969: two letters.** It is evening in Los Angeles. Charley Kline, a student at UCLA, wants to log in to a computer about 500 km away, at the Stanford Research Institute (SRI). There Bill Duvall is watching the other end. Kline types **L**, and it arrives. He types **O**, and it arrives. At the **G** the computer at SRI crashes. About an hour later they try again, and it works. The work at UCLA is led by Professor Leonard Kleinrock.

**1971: the sign @.** Ray Tomlinson has a program that leaves messages for people who use the same computer. He changes it, so that a message can also go to another computer on the network. The address must now say *who* and *on which computer*, and he needs a sign between the two. He takes **@**, which means "at". His first test message he forgot himself.

**1974: rules for all networks.** Vint Cerf and Bob Kahn describe how networks of different kinds can be joined, if all of them follow the same rules. These rules grow into **TCP/IP**.

**1 January 1983: the change.** Every computer on ARPANET must now follow TCP/IP. From this day networks can be joined to each other easily. Many people call it the birthday of the Internet.

**1986: the universities.** NSFNET begins in the USA. In the same year, ERNET, the network of India's research and education centres, begins too.

**1989 to 1993: the Web.** Tim Berners-Lee works at CERN, a research centre near Geneva. He wants the people there to find each other's papers easily, and he proposes a system of linked pages. At the end of 1990 the first website is ready. In 1993 CERN gives the Web to everybody, free of charge.

**15 August 1995: India.** On Independence Day the Internet opens to the public in India. At first people can use it in Mumbai, Delhi, Kolkata and Chennai, over the telephone line and with a modem.

</div>

## The same events on one line {#timeline}

''' + fig('c08-timeline-v1.png', 'From ARPANET to the Internet, 1969 to today', 'Figure 8.1 of the book, larger.')
    ok('Figure' in MD and re.findall(r'!\[[^\]]*\]\(images/([^)]+)\)', MD).index('c08-timeline-v1.png') == 0)
    t += '''**1982 or 1983?** Both are right. TCP/IP became the standard in 1982, and the whole network changed over to it on 1 January 1983.

!!! note "Ray or Roy?"

    The NCERT textbook writes *Roy* Tomlinson. His name was **Ray** Tomlinson.
'''
    write('more-8-2-story-of-the-internet.md', t)


# ------------------------------------------------------------------ 8.3
def p3():
    t = head('Online for 8.3: the five components', '8.3', 'Name them in eight situations. After that, for those who want more: three ways of using a line.')
    t += '## Practice: name the five components {#practice}\n\nWrite the **sender**, the **receiver**, the **message**, the **medium** and the **protocol** for each situation. For the protocol, one example of a rule is enough: the names of protocols come in Chapter 9.\n\n'
    t += fig('c08-parts-v2.png', 'The five components on the journey of Alice\'s photo', 'Figure 8.2 of the book, larger.')
    S = [('Bob sends a voice message from his phone to Alice\'s phone. Both are on the same Wi-Fi.', 'Bob\'s phone', 'Alice\'s phone', 'the voice message', 'radio waves (Wi-Fi)', 'how the sound is cut into pieces and numbered', ''),
         ('Oscar presses "volume up" on the remote control of his television.', 'the remote control', 'the television', '"make it louder"', 'infrared waves', 'which signal means "louder" and which means "next channel"', 'A message can be very short.'),
         ('A camera at the door of the warehouse sends its pictures through a cable to the guard\'s computer.', 'the camera', 'the guard\'s computer', 'the pictures', 'the cable', 'how many pictures come in a second, and where each one begins', ''),
         ('Judy types the letter K on a wireless keyboard, and it appears on her laptop.', 'the keyboard', 'the laptop', 'the letter K', 'radio waves', 'which number stands for the letter K', ''),
         ('A satellite sends a picture of the clouds to a dish on the ground.', 'the satellite', 'the dish (the station on the ground)', 'the picture of the clouds', 'microwaves', 'at which frequency the satellite sends', 'You will read about microwaves in section 8.8.'),
         ('Frank\'s computer sends a file to Grace\'s computer. The cables of both go into a switch.', 'Frank\'s computer', 'Grace\'s computer', 'the file', 'the two cables', 'how the address of the receiver is written on the data', '**A trap:** the switch is not the medium and not the receiver. It is a node that passes the data on.'),
         ('Heidi\'s computer in Delhi sends an e-mail to a friend\'s computer in Japan. On most of the way it travels as light under the sea.', 'Heidi\'s computer', 'the friend\'s computer', 'the e-mail', 'optical fibre cables, and other cables on land', 'how an e-mail address is written', 'One message can use more than one medium.'),
         ('Ivan sends a photo to his printer over Wi-Fi. The printer answers: "No paper."', 'the printer', 'Ivan\'s computer', '"No paper"', 'radio waves (Wi-Fi)', 'which number stands for "no paper"', '**Did you write Ivan\'s computer as the sender?** That is right for the **photo**. For the **answer**, the two change places. First ask which message is meant.')]
    for i, (q, s, r, m, med, p, why) in enumerate(S, 1):
        if i == 8:
            q += ' Name the components **for the answer**.'
        t += item(i, q, table(['Component', 'Here'], [['Sender', s], ['Receiver', r], ['Message', m], ['Medium', med], ['Protocol', 'the common rules; for example, ' + p]]) + why)
    ok(len(S) == 8)
    ok(re.findall(r'!\[[^\]]*\]\(images/([^)]+)\)', MD)[1] == 'c08-parts-v2.png')
    t += '## Beyond the syllabus: simplex, half duplex and full duplex {#beyond}\n\n' + BEYOND.format('The NCERT textbook describes these three ways of using a line. They are not in the syllabus.')
    t += fig('c08-col-duplex.png', 'Simplex goes one way, half duplex both ways in turn, full duplex both ways at once', 'Three ways of using a line.')
    t += table(['Way', 'Direction', 'Example', 'Like a road'],
               [['**Simplex**', 'one direction only', 'a keyboard sends letters to the computer; a remote control sends to the television', 'a one-way street'],
                ['**Half duplex**', 'both directions, but one at a time', 'a walkie-talkie: press the button to speak, let it go to listen', 'a narrow bridge: the cars of one side wait'],
                ['**Full duplex**', 'both directions at the same time', 'a telephone call: both can speak at once', 'a road with two lanes']])
    t += '**Now you can explain a sentence of section 8.7.** In an optical fibre, light usually goes in one direction. For both directions at the same time, two fibres are used, one for each.\n\n</div>\n'
    ok(re.search(r'usually two fibres', MD))
    write('more-8-3-five-components.md', t)


# ------------------------------------------------------------------ 8.4
def n(x):
    return f'{x:,.10g}' if x < 1e10 else f'{x:,.0f}'


def p4():
    t = head('Online for 8.4: capacity and time', '8.4', 'Change the file or the line and see the time. Then do twelve sums, each with its steps.')
    t += '''## How long will it take? {#time}

Choose the size of a file and the speed of a line. The two steps are those of the worked example in the book.

<div class="c11box" id="c08-time">
<noscript>This part needs JavaScript. The sums below work without it.</noscript>
</div>

**What to look for**

- **Twice the speed, half the time.** Twice the file, twice the time.
- **The step that is often forgotten is the first one.** The file is measured in **bytes**, the line in **bits**. Without "× 8" your answer is eight times too small.
- In real life it takes a little longer: other people use the same line, and the packets carry addresses too.

## Practice: twelve sums {#practice}

This book uses 1000: 1 kbps = 1000 bps. Where NCERT's 1024 gives another answer, both are shown.

### Units

'''
    k = 1000
    S = []

    def add(q, a, value, printed):
        ok(printed in a, (printed, a))
        ok(abs(float(printed.split()[0].replace(',', '')) - value) < 1e-9 * max(1, value), (printed, value))
        S.append((q, a))
    ok(8 * 1024 * 1024 == 8388608 and round(2500 / 1024, 2) == 2.44 and 3 * 1024 == 3072)
    add('How many bits per second are 8 Mbps?', '8 × 1000 × 1000 = **8,000,000 bps**.\n\nWith 1024: 8 × 1024 × 1024 = 8,388,608 bps.', 8 * k * k, '8,000,000 bps')
    add('Write 2500 kbps in Mbps.', 'From a small unit to a larger one, divide: 2500 ÷ 1000 = **2.5 Mbps**.\n\nWith 1024: 2500 ÷ 1024 = 2.44 Mbps.', 2500 / k, '2.5 Mbps')
    add('An office changes from a line of 300 Mbps to one of 3 Gbps. How many times as fast is the new line?', 'First the same unit: 3 Gbps = 3 × 1000 = 3000 Mbps. Then 3000 ÷ 300 = **10 times**.\n\nWith 1024: 3072 ÷ 300 = about 10.2 times.', 3 * k / 300, '10 times')
    add('A line carries all frequencies from 500 Hz to 4500 Hz. What is its bandwidth?', 'Highest − lowest = 4500 − 500 = **4000 Hz**, or 4 kHz.', 4500 - 500, '4000 Hz')
    add('FM radio uses the frequencies from 88 MHz to 108 MHz. How wide is this range?', '108 − 88 = **20 MHz**.', 108 - 88, '20 MHz')
    add('A signal contains frequencies from 900 kHz to 2.4 MHz. What is its bandwidth?', '**The units differ.** First the same unit: 2.4 MHz = 2400 kHz. Then 2400 − 900 = **1500 kHz**, or 1.5 MHz.', 2.4 * k - 900, '1500 kHz')
    add('A channel has a bandwidth of 6 MHz. Its lowest frequency is 54 MHz. What is its highest?', 'Bandwidth = highest − lowest, so highest = lowest + bandwidth = 54 + 6 = **60 MHz**.', 54 + 6, '60 MHz')
    add('A program of 25 MB is loaded over a line of 50 Mbps. How long does it take?', '**Step 1.** 25 × 8 = 200 megabits.\n\n**Step 2.** 200 ÷ 50 = **4 seconds**.', 25 * 8 / 50, '4 seconds')
    add('How long does a film of 1.5 GB take on a line of 100 Mbps?', '**Step 1.** 1.5 GB = 1500 MB, and 1500 × 8 = 12,000 megabits.\n\n**Step 2.** 12,000 ÷ 100 = **120 seconds**, which is 2 minutes.', 1.5 * k * 8 / 100, '120 seconds')
    add('A file of 90 MB arrives in 12 seconds. What is the data transfer rate?', '**Step 1.** 90 × 8 = 720 megabits.\n\n**Step 2.** 720 ÷ 12 = **60 Mbps**.', 90 * 8 / 12, '60 Mbps')
    add('A line of 40 Mbps is used for half a minute. How many megabytes arrive?', '**Step 1.** Half a minute is 30 seconds: 40 × 30 = 1200 megabits.\n\n**Step 2.** This time from bits to bytes, so divide by 8: 1200 ÷ 8 = **150 MB**.', 40 * 30 / 8, '150 MB')
    add('A report of 24 pages is sent in 8 seconds. A page has 2500 characters, and a character is 8 bits. Find the data transfer rate in kbps.', '**Step 1.** All the bits: 24 × 2500 × 8 = 480,000 bits.\n\n**Step 2.** 480,000 ÷ 8 seconds = 60,000 bps = **60 kbps**.', 24 * 2500 * 8 / 8 / k, '60 kbps')
    for i, (q, a) in enumerate(S, 1):
        t += {4: '### Bandwidth\n\n', 8: '### Time and rate\n\n'}.get(i, '') + item(i, q, a)
    ok(len(S) == 12)
    t += '**Three habits that save marks:** write the units in every line; bring both numbers to the same unit first; change bytes to bits before you divide.\n' + SCRIPT
    write('more-8-4-capacity-and-time.md', t)


# ------------------------------------------------------------------ 8.5
def valid(a):
    parts = a.split('.')
    good = len(parts) == 4 and all(p.isdigit() and int(p) <= 255 for p in parts)
    try:
        ipaddress.IPv4Address(a)
        lib = True
    except ValueError:
        lib = False
    ok(good == lib, a)
    return good


def p5():
    t = head('Online for 8.5: valid or not?', '8.5', 'Twenty addresses. Decide, and see the reason.')
    t += '''## Valid or not? {#practice}

Is it a valid **IPv4** address? Ask the two questions of the book each time:

1. Are there exactly **four** numbers, with dots between them?
2. Is every number from **0 to 255**?

'''
    V, X = 'Valid', 'Not valid'
    A = [('192.168.10.4', V, 'Four numbers, all from 0 to 255.'),
         ('192.168.10.400', X, '400 is more than 255.'),
         ('10.0.0.1', V, 'Zeros are allowed: 0 is inside the range from 0 to 255.'),
         ('172.16.300.12', X, '300 is more than 255. Look at **every** number, not only at the first and the last.'),
         ('203.0.113', X, 'Only three numbers.'),
         ('255.255.255.0', V, '255 is the largest number that is allowed.'),
         ('256.255.254.253', X, '256 is one too many. Eight bits can count from 0 to 255.'),
         ('8.8.8.8.8', X, 'Five numbers.'),
         ('1.2.3.4', V, 'The numbers may be small.'),
         ('192,168,1,7', X, 'There are commas in the place of the dots.'),
         ('198.51.100.77', V, 'Four numbers, all from 0 to 255.'),
         ('172.16.-4.9', X, 'No number can be less than 0.'),
         ('100.200.250.255', V, 'Large numbers, but none above 255.'),
         ('192.168.1.A7', X, 'A letter has no place in an IPv4 address. Hexadecimal digits belong to IPv6 and to MAC addresses.'),
         ('19216815', X, 'One number without dots. It must have four parts.'),
         ('250.251.252.260', X, 'The last number, 260, is more than 255. The first three make you careless.'),
         ('9.99.199.249', V, 'Every number is below 256.'),
         ('4A:0B:12:9F:33:C7', X, 'This is a **MAC address**: 12 hexadecimal digits with colons.'),
         ('2001:0DB8:0000:0000:0000:0000:0000:0042', X, 'As an IPv4 address it is not valid. It is an **IPv6** address: 8 groups of hexadecimal digits.'),
         ('0.255.0.255', V, 'Both ends of the range, 0 and 255, are allowed.')]
    ok(len(A) == 20 and len({a for a, *_ in A}) == 20)
    for i, (a, r, why) in enumerate(A, 1):
        ok(valid(a) == (r == V), a)
        ok(f'{a}' not in re.findall(r'[\d.]+\d', MD), ('printed', a))
        t += pick(i, f'`{a}`', [V, X], r, why)
    ok(str(ipaddress.IPv6Address(A[18][0])) == '2001:db8::42' and re.fullmatch(r'([0-9A-F]{2}:){5}[0-9A-F]{2}', A[17][0]))
    t += '''## If you made a mistake {#mistakes}

- **You accepted 256, 260 or 300:** look once more at Figure 8.4 below. Eight bits cannot hold more than 255.
- **You refused 0 or 255:** both ends of the range are allowed.
- **You accepted three or five numbers:** count the dots. There must be **three**.

''' + fig('c08-octets-v1.png', 'The address 192.168.1.25 in four boxes of 8 bits', 'Figure 8.4 of the book, larger.') + SCRIPT
    ok(re.findall(r'!\[[^\]]*\]\(images/([^)]+)\)', MD)[3] == 'c08-octets-v1.png')
    write('more-8-5-valid-or-not.md', t)


make({'8.1': p1, '8.2': p2, '8.3': p3, '8.4': p4, '8.5': p5})
