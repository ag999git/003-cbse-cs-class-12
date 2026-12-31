"""Chapter 9 online: the pages of sections 9.1 to 9.3 (31 Dec 2026; online plan O9-1 to O9-4).
Run:  py -3.12 -X utf8 tools/ch09_pages_a.py [9.1 ...]   (from the repository folder)."""
import re
from collections import Counter

from ch09_common import MD, PICKS, SCRIPT, fig, fold, head, item, make, ok, pick, table, write

NOJS = '<noscript>This part needs JavaScript. The rest of the page works without it.</noscript>'


# ------------------------------------------------------------------ 9.1
def p1():
    t = head('Online for 9.1: PAN, LAN, MAN or WAN?', '9.1', 'Ten new situations. The distance decides.')
    t += '## The four types in colour {#types}\n\n' + fig('c09-col-types.png', 'PAN, LAN, MAN and WAN, each larger than the one before', 'Each network can be a part of the next larger one.')
    t += '## Practice: ten situations {#practice}\n\nFirst ask: **how far apart are the devices?** Then choose. Words such as *Wi-Fi*, *cable* and *company* do not decide anything.\n\n'
    O = ['PAN', 'LAN', 'MAN', 'WAN']
    Q = [('Grace\'s watch sends the number of her steps to her phone.', 'PAN', 'Two devices of one person, close together.'),
         ('A hospital has four buildings on one campus. The farthest two are 400 m apart, and all their computers are joined.', 'LAN', 'One campus, less than 1 km. A LAN may cover several buildings.'),
         ('A travel company has offices in Delhi, Chennai and Dubai. Their computers are joined.', 'WAN', 'Different cities, and even different countries.'),
         ('Cameras at 60 crossings in every part of a city send their pictures to one control room. The farthest camera is 25 km away.', 'MAN', 'Many places in **one city**, 25 km apart: too far for a LAN.'),
         ('A café gives Wi-Fi to its guests, at the counter and in the garden.', 'LAN', '**A trap:** the network has no cables, but it covers one small place. The W in WAN means *wide*, not *wireless*.'),
         ('Judy joins her camera to her laptop with a USB cable and copies the pictures.', 'PAN', '**A trap:** a PAN may have a cable. Both devices belong to one person and lie on one table.'),
         ('A ship in the middle of the ocean gets its weather maps from an office in Goa, by satellite.', 'WAN', 'Hundreds of kilometres: only a WAN reaches so far.'),
         ('The electricity company has two offices in the same city, 12 km apart, and joins their networks.', 'MAN', '12 km is too far for a LAN, and both offices are in one city.'),
         ('Ivan, in Pune, sends a file to Oscar, in Nagpur. Each of them sits in an office with its own LAN. Which type of network joins the two offices?', 'WAN', '**A trap:** each office is a LAN, but the question asks for the network **between** them. The two cities are far apart.'),
         ('Forty computers on three floors of one building are joined by optical fibre.', 'LAN', '**A trap:** optical fibre can reach many kilometres, but here it stays in one building. The medium does not decide.')]
    ok(len(Q) == 10 and Counter(q[1] for q in Q) == dict(PAN=2, LAN=3, MAN=2, WAN=3))
    for i, (q, a, why) in enumerate(Q, 1):
        ok(q not in MD)
        t += pick(i, q, O, a, why)
    t += '**What to remember:** one person → PAN · one building or campus → LAN · one city → MAN · farther than that → WAN.\n' + PICKS
    write('more-9-1-pan-lan-man-wan.md', t)


# ------------------------------------------------------------------ 9.2
def p2():
    t = head('Online for 9.2: break a cable', '9.2', 'Break any part of a bus, a star or a tree, and see who is cut off.')
    t += f'''## Break a cable {{#break-a-cable}}

Choose a shape. Then click on a cable or a switch: it breaks. Click on it again to repair it. You can break more than one part.

<div class="c11box" id="c09-break">
{NOJS}
</div>

**What to look for:** which **one** part stops the whole network? In a bus it is the main cable, and in a star it is the switch.

## Try these four {{#try}}

Say what will happen **before** you click.

'''
    A = [('**Bus.** Break the cable of Dave\'s computer. Repair it. Now break the main cable. What is the difference?',
          'Dave\'s cable is used by Dave only, so only he is cut off. The main cable is used by everybody, so the whole network stops.'),
         ('**Star.** How many cables must you break until nobody can reach anybody? And how many switches?',
          '**Four cables:** then only one computer is still joined to the switch, and it has nobody to talk to. **One switch** is enough. That is why the switch is the weak point of a star.'),
         ('**Tree.** Break the main cable. Can Carol still send a file to Dave? And to Grace?',
          'To Dave: yes, through switch 1. To Grace: no, because the way to her goes over the main cable.'),
         ('**Tree.** Repair everything. Then break switch 2. Who is cut off? How is this different from a broken switch in a star?',
          'Grace, Heidi and Ivan are cut off. Carol, Dave and Frank go on working. In a star there is only one switch, so everybody stops.')]
    for i, (q, a) in enumerate(A, 1):
        t += item(i, q, a)
    t += '## The three shapes in colour {#colour}\n\n' + fig('c09-col-topologies.png', 'Bus, star and tree; the cross marks the part whose failure does the most harm', 'Figure 9.2 of the book, in colour. The cross marks the part whose failure does the most harm.')
    t += table(['Topology', 'The weak point', 'What still works when it breaks?'],
               [['**Bus**', 'the main cable', 'nothing'], ['**Star**', 'the switch', 'nothing'], ['**Tree**', 'the main cable (backbone)', 'each group by itself']])
    t += '''!!! note "For the exam: a broken main cable in a tree"

    The answer to one CBSE sample paper says that a break of the backbone "can bring down the entire network". Write both: *the groups are cut off from each other, so the network as a whole is broken; inside each group the switch still works.*
'''
    write('more-9-2-break-a-cable.md', t + SCRIPT)


# ------------------------------------------------------------------ 9.3
P = ['HTTP', 'HTTPS', 'FTP', 'SMTP', 'POP3', 'TCP/IP', 'PPP', 'VoIP', 'TELNET']
JOBS = [('Carol presses *Send*, and her e-mail goes to her mail server.', 'SMTP', 'an e-mail is sent', 'SMTP sends an e-mail. It does not fetch it.'),
        ('Dave pays for his train ticket on a website. Nobody must be able to read his card number on the way.', 'HTTPS', 'a website, and nobody must be able to read the data', 'The S stands for *Secure*: the data is encrypted.'),
        ('Judy talks to her sister in Canada over the Internet, without a telephone line.', 'VoIP', 'talking over the Internet', 'The voice travels in packets, like any other data.'),
        ('A film studio copies 40 large video files to a computer in another city.', 'FTP', 'files are copied from computer to computer', 'Copying files is the one job of FTP.'),
        ('Heidi comes home and switches on her laptop. It collects the five e-mails that are waiting on the mail server.', 'POP3', 'e-mails are collected from the mail server', 'Think of **P**OP3: **p**ick up.'),
        ('Ivan sits in Jaipur. He logs in to a computer in Kochi, types commands and works on it as if he sat there.', 'TELNET', 'he logs in to a far-away computer and works on it', 'You type here, and the command runs there.'),
        ('A line joins exactly two routers. A protocol sets up the direct connection between them.', 'PPP', 'a direct connection between two devices', 'The name says it: *Point-to-Point*.'),
        ('The browser asks a web server for a page about birds. The page is not encrypted.', 'HTTP', 'a web page, not encrypted', 'With encryption it would be HTTPS.'),
        ('A long message is cut into packets, and at the other end they are put in the right order.', 'TCP/IP', 'packets in the right order', 'This is the part of TCP. IP finds the way.'),
        ('A web designer has finished a website on her computer. She uploads all its files to the web server.', 'FTP', 'files are uploaded to another computer', '**A trap:** the word *web server* is there, but no page is opened. Files are copied.'),
        ('Two mail servers are in different countries. The first one passes an e-mail on to the second one.', 'SMTP', 'an e-mail is passed on, not fetched', 'From server to server the e-mail is still being sent.'),
        ('Grace looks at her bank account in the browser. The page comes to her in a secret code.', 'HTTPS', 'a page in the browser, in a secret code', 'A page in a secret code means encrypted, and encrypted means HTTPS.'),
        ('Six managers in six cities hold a meeting over the Internet and hear each other.', 'VoIP', 'they hear each other over the Internet', 'A meeting over the Internet is a call with more than two people.'),
        ('Every device gets an address, and each packet finds its way to the right one.', 'TCP/IP', 'addresses for the packets', 'This is the part of IP, the *Internet Protocol*.'),
        ('A home computer is joined to its ISP by a telephone line and a modem. Which protocol sets up this connection?', 'PPP', 'a line between two devices: the computer and the ISP', 'One line, two ends: point to point.'),
        ('Frank clicks on a link. A request goes to the web server, and the page comes back as plain text that others could read on the way.', 'HTTP', 'a link, a page, and others could read it', 'Request and response, without a secret code.'),
        ('An e-mail program asks the mail server: "Is there anything new for Alice?" The new e-mails come to her computer.', 'POP3', 'the program asks the mail server for e-mails', 'The one who **asks** for e-mails uses POP3.'),
        ('A technician in the office starts a program on a computer in the warehouse, 300 km away. She types only text commands, and even her password is not encrypted.', 'TELNET', 'a far-away computer, text commands, no encryption', 'Because nothing is encrypted, TELNET is hardly used today.'),
        ('A photographer gives a name and a password and then downloads 80 pictures, file by file, from the computer of a newspaper.', 'FTP', 'many files are copied, after a name and a password', '*Upload* or *download*: both directions are FTP.'),
        ('Oscar fills in a form with his address and his date of birth on a website. The data must stay secret.', 'HTTPS', 'a website, and the data must stay secret', 'A form with personal data should only be filled in on a page with `https`.')]


def p3():
    t = head('Online for 9.3: which protocol?', '9.3', 'Watch three messages travel, then find the right protocol for twenty jobs.')
    t += f'''## Visualise: three messages at the same time {{#three-messages}}

Carol is busy. She calls Frank, sends an e-mail to Bob and opens a page of the store's website, all at the same time. Press **Next** and follow the three.

<div class="c11box" id="c09-three">
{NOJS}
</div>

**What to look for:** each job has its own protocol. The e-mail needs **two**: SMTP as long as it is being sent, and POP3 when Bob fetches it. Below them all, IP takes the packets of all three to the right address.

## The way of an e-mail in colour {{#email}}

''' + fig('c09-col-email.png', 'The way of an e-mail from Alice to Bob: SMTP sends it, POP3 fetches it', 'Figure 9.5 of the book, in colour: blue for sending, green for fetching.')
    ok(re.findall(r'!\[[^\]]*\]\(images/([^)]+)\)', MD).index('c09-email-v2.png') == 4 and re.findall(r'!\[[^\]]*\]\(images/([^)]+)\)', MD).index('c09-topologies-v2.png') == 1)
    n = Counter(j[1] for j in JOBS)
    ok(len(JOBS) == 20 and set(n) == set(P) and set(n.values()) == {2, 3} and all(a[1] != b[1] for a, b in zip(JOBS, JOBS[1:])), n)
    t += f'## Practice: match twenty jobs {{#practice}}\n\nWhat is the **job**? Look for the words that tell you. Then choose one of the nine protocols.\n\n<div class="c11box" id="c09-jobs" data-options="{"|".join(P)}" markdown="1">\n\n'
    for i, (q, a, clue, why) in enumerate(JOBS, 1):
        ok(q not in MD and '"' not in clue)
        t += f'<div class="c09job" data-answer="{a}" data-clue="{clue}" markdown="1">\n\n**{i}.** {q}\n\n' + fold(f'**{a}.** {why}') + '</div>\n\n'
    t += '</div>\n\n## Why is the word "download" not enough? {#download}\n\n*Download* only means: something comes from another computer to yours. **What** comes decides the protocol.\n\n'
    t += table(['The question says', 'What comes?', 'Protocol'], [['"A web page is downloaded to the browser."', 'a web page', 'HTTP or HTTPS'], ['"Files are downloaded from another computer."', 'files', 'FTP'],
                                                              ['"E-mails are downloaded from the mail server."', 'e-mails', 'POP3']])
    t += 'So do not stop at *download*. Read on until you know what is downloaded.\n\n'
    t += '## The laptop is asleep {#asleep}\n\nAt 9 in the morning Alice sends an e-mail to Bob. His laptop is switched off until 6 in the evening.\n\n'
    for i, (q, a) in enumerate([('Does Alice get an error, because Bob\'s laptop is off?', 'No. Her e-mail does not go to the laptop. It goes to Bob\'s **mail server**, which is always on.'),
                                ('Where is the e-mail at noon?', 'On Bob\'s mail server. It waits there.'),
                                ('Which protocol brought it there, and which one brings it to the laptop in the evening?', '**SMTP** brought it there. **POP3** brings it to the laptop, when the laptop asks for it.'),
                                ('Alice switches off her own computer at 10 in the morning. Does Bob still get the e-mail?', 'Yes. At 10 it was already on Bob\'s mail server. Alice\'s computer is no longer needed.')], 1):
        t += item(i, q, a)
    write('more-9-3-which-protocol.md', t + SCRIPT)


if __name__ == '__main__':
    make({'9.1': p1, '9.2': p2, '9.3': p3})
