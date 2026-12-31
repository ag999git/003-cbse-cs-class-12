"""Chapter 9 online: 60 new questions by type (31 Dec 2026; online plan section 5, O9-8). The answer is folded below each question.
Every number in an answer is worked out here; no question repeats one of the book or of the section pages.
Run:  py -3.12 -X utf8 tools/ch09_questions.py   (from the repository folder)."""
import difflib
import re

from ch09_common import D, MD, checks, fold, ok, table, write

(D / 'questions').mkdir(exist_ok=True)
GAP = r'\_' * 8
# question, answer, why, difficulty, section
MCQ = [
    ('Which list goes from the smallest area to the largest? (a) LAN, PAN, MAN, WAN (b) PAN, LAN, MAN, WAN (c) PAN, MAN, LAN, WAN (d) WAN, MAN, LAN, PAN', '(b)', 'one person, one building or campus, one city, the world.', 'E', '9.1'),
    ('What decides whether a network is a LAN or a WAN? (a) the cable or the waves (b) the number of computers (c) the area it covers (d) the protocol', '(c)', 'a LAN with 500 computers is still a LAN, and a WAN may join only two.', 'E', '9.1'),
    ('Which network is usually the fastest? (a) LAN (b) MAN (c) WAN (d) all are the same', '(a)', 'the distances are short. That is why a LAN can work at up to 1000 Mbps.', 'E', '9.1'),
    ('The whole network stops when one cable is cut. Which topology is it? (a) star (b) tree (c) star or tree (d) bus', '(d)', 'the main cable of a bus is shared by all. In a star one cable belongs to one computer; in a tree each group still works by itself.', 'E', '9.2'),
    ('Eight computers are joined as a star with one switch. How many cables run from the computers to the switch? (a) 1 (b) 4 (c) 8 (d) 28', '(c)', 'every computer has its own cable.', 'E', '9.2'),
    ('A tree topology is made of (a) several stars on one main cable (b) two buses without a switch (c) computers in a circle (d) one switch for all the computers', '(a)', 'each group is a star, and the backbone joins the groups. (d) describes a star.', 'E', '9.2'),
    ('In which topology can the messages of two computers collide on the main cable? (a) star with a switch (b) bus (c) both (d) neither', '(b)', 'in a bus all the computers use one cable. If two send at the same moment, their data collides.', 'M', '9.2'),
    ('Which two protocols work together to bring an e-mail from the writer to the reader? (a) HTTP and FTP (b) PPP and VoIP (c) TELNET and HTTPS (d) SMTP and POP3', '(d)', 'SMTP sends it as far as the mail server of the reader; POP3 fetches it from there.', 'E', '9.3'),
    ('Which pair is **not** correct? (a) FTP: files (b) VoIP: calls (c) PPP: web pages (d) TELNET: a far-away computer', '(c)', 'PPP sets up a direct connection between two devices. Web pages belong to HTTP and HTTPS.', 'E', '9.3'),
    ('What does HTTPS have that HTTP has not? (a) It can show pictures. (b) The data is encrypted on the way. (c) It needs no web server. (d) It is only for e-mail.', '(b)', 'the S stands for *Secure*.', 'E', '9.3'),
    ('Which of these is a complete URL? (a) `www.example.com` (b) `alice@example.com` (c) `192.0.2.10` (d) `https://www.example.com/bags/red.html`', '(d)', 'it has a protocol, a domain name and a path. (a) is a domain name, (b) an e-mail address, (c) an IP address.', 'M', '9.4'),
    ('Which program turns the HTML of a page into what you see on the screen? (a) the web browser (b) the web server (c) the DNS server (d) the mail server', '(a)', 'the web server only sends the page. Showing it is the job of the browser.', 'E', '9.4'),
    ('Which of these does **not** use the World Wide Web? (a) reading a news page (b) watching a film on a website (c) a VoIP call from one phone to another (d) clicking on a link in a browser', '(c)', 'the call uses the Internet, but no web page.', 'M', '9.4'),
    ('In your drawing of a campus the lines are 45 m, 90 m and 105 m long, all in copper cable. How many repeaters are needed? (a) none (b) one (c) two (d) three', '(b)', 'only the line of 105 m is longer than 100 m.', 'E', '9.5'),
]
FILL = [
    (f'The usual wireless link in a PAN is {GAP}.', 'Bluetooth', 'it reaches about 10 metres.', 'E', '9.1'),
    (f'LAN is the short form of {GAP}.', 'Local Area Network', 'a network in one building or on one campus.', 'E', '9.1'),
    (f'In a tree topology, the {GAP} joins the groups with each other.', 'backbone (main cable)', 'if it breaks, the groups are cut off from each other.', 'E', '9.2'),
    (f'SMTP is the short form of {GAP}.', 'Simple Mail Transfer Protocol', 'it sends e-mails. Often forgotten: the word *Transfer*.', 'M', '9.3'),
    (f'In TCP/IP, the part {GAP} puts the packets in the right order.', 'TCP', 'the part IP finds the way to the right address.', 'M', '9.3'),
    (f'In an HTML file, `</p>` marks the {GAP} of a paragraph.', 'end', 'the slash stands in the closing tag. `<p>` begins the paragraph.', 'E', '9.4'),
    (f'In the URL `http://www.example.in/maps/goa.html` the path is {GAP}.', '`/maps/goa.html`', 'it is everything after the domain name `www.example.in`.', 'E', '9.4'),
    (f'In a case study, the server is placed in the block with the {GAP} number of computers.', 'maximum (largest)', 'most of the requests then stay inside this block.', 'E', '9.5'),
]
TF = [
    ('A LAN can cover several buildings.', 'True', 'if they stand on one campus, up to about 1 km apart.', 'E', '9.1'),
    ('Every network without cables is a PAN.', 'False', 'the **area** decides. The Wi-Fi of a whole office is a LAN.', 'M', '9.1'),
    ('In a star it is easy to find a broken cable.', 'True', 'only one computer has lost its connection, so the fault is on its cable.', 'E', '9.2'),
    ('An e-mail can be sent to Bob only while his computer is switched on.', 'False', 'the e-mail goes to his **mail server** and waits there until his computer asks for it.', 'E', '9.3'),
    ('Two pages of one website can have the same domain name but not the same URL.', 'True', 'the URL is the address of one page. The path makes the difference.', 'M', '9.4'),
    ('In an XML file, `<City>` and `<city>` are two different tags.', 'True', 'XML is case sensitive. In HTML, `<P>` and `<p>` are the same.', 'M', '9.4'),
]
AR = [
    ('A bus needs less cable than a star with the same computers.', 'In a star every computer has its own cable to the central device.', '(a)', 'the many single cables of the star are the reason. In a bus one main cable passes all the computers.', 'E', '9.2'),
    ('The Wi-Fi network of a small office is a WAN.', 'Wi-Fi uses radio waves in the place of a cable.', '(d)', 'the network covers one office, so it is a **LAN**. R is true, but the waves do not decide the type.', 'E', '9.1'),
    ('TELNET should not be used to send a password over the Internet.', 'TELNET does not encrypt the data.', '(a)', 'everybody who listens on the way could read the password.', 'M', '9.3'),
    ('A web server is a client of the web browser.', 'A web browser sends requests to a web server.', '(d)', 'it is the other way round: the browser asks, so the **browser** is the client.', 'E', '9.4'),
    ('XML is used to exchange data between programs.', 'HTML is not case sensitive.', '(b)', 'both are true. But XML is used for data because everybody can make tags that **name** the data, not because of HTML.', 'M', '9.4'),
    ('In a case study a star from the server is a safe layout.', 'A star always needs the least cable.', '(c)', 'it is safe because one broken cable cuts off only one block. Another layout is often shorter.', 'M', '9.5'),
]
NAME = [
    ('A new computer needs only one more cable, from itself to the switch. Nobody else notices anything.', 'Star topology', 'every computer has its own cable to the central device.', 'E', '9.2'),
    ('The four shops of a bakery stand in four parts of Jaipur, up to 15 km apart. One network joins them.', 'MAN', 'several places in one city.', 'E', '9.1'),
    ('Ivan types an address that begins with `ftp://`. He gets a list of files and copies one to his computer.', 'FTP (File Transfer Protocol)', 'its one job is to copy files.', 'E', '9.3'),
    ('Every floor of an office tower has its own switch. All these switches are joined to one thick cable that runs from the ground to the roof.', 'Tree topology', 'stars on a backbone. If the question names only one floor, it is a star.', 'M', '9.2'),
    ('It numbers the packets, and it notices when one of them is missing.', 'TCP (Transmission Control Protocol)', 'it checks that all the packets have come. IP only takes them to the address.', 'M', '9.3'),
    ('Judy counts her pulse with a band on her arm. Her phone, in her pocket, shows the numbers.', 'PAN', 'two devices of one person, less than 10 metres apart.', 'E', '9.1'),
    ('At six in the evening Heidi opens her mail program. It asks the mail server and brings twelve e-mails to her computer.', 'POP3 (Post Office Protocol 3)', 'e-mails are **fetched**, so it is not SMTP.', 'E', '9.3'),
    ('Two branches of a firm, in Delhi and in Singapore, work with the same list of orders.', 'WAN', 'the network joins two countries.', 'E', '9.1'),
]
DEFINE = [
    ('Define: (a) PAN (b) MAN. Give one example of each.', '(a) A **PAN** (personal area network) joins the devices of one person, within about 10 metres, for example a phone and wireless earphones. (b) A **MAN** (metropolitan area network) covers a city, for example the cable television network of a city.', '½ for each definition and ½ for each example.', 'E', '9.1'),
    ('Give two differences between a LAN and a MAN.', '(1) A LAN covers one building or campus, up to about 1 km; a MAN covers a city, up to 30 to 40 km. (2) A LAN is faster than a MAN.', '1 for each difference. Write **both** halves of each.', 'E', '9.1'),
    ('Give two differences between a bus and a star topology.', '(1) In a bus all the computers share one main cable; in a star every computer has its own cable to a switch. (2) If the main cable of a bus breaks, the whole network stops; if one cable of a star breaks, only one computer is cut off. *Also possible:* a bus needs less cable and is cheaper.', '1 for each difference.', 'E', '9.2'),
    ('Write one advantage and one disadvantage of a bus topology.', '*Advantage:* it needs little cable, so it is cheap. *Disadvantage:* if the main cable breaks, the whole network stops.', '1 for each. *Also accepted:* easy to install; faults are hard to find.', 'E', '9.2'),
    ('What is the difference between SMTP and POP3? Write both full forms.', '**SMTP** (Simple Mail Transfer Protocol) **sends** e-mails to a mail server and from one mail server to the next. **POP3** (Post Office Protocol 3) **fetches** them from the mail server to the computer of the reader.', '1 for the difference, ½ for each full form.', 'E', '9.3'),
    ('What is TELNET used for? Why is it hardly used over the Internet today?', 'With **TELNET** a user logs in to a far-away computer and works on it. It does not encrypt anything, not even the password, so others could read it on the way.', '1 for the use, 1 for the reason.', 'M', '9.3'),
    ('Define: (a) URL (b) domain name. Underline the domain name in `https://www.example.org/plants/rose.html`.', '(a) A **URL** is the unique address of a page or file on the web. (b) A **domain name** is the name of a website. It is one part of the URL. Here it is <u>www.example.org</u>.', '½ for each definition, 1 for the right part.', 'E', '9.4'),
    ('What is the difference between a website and a web page?', 'A **web page** is one document of the web, written in HTML. A **website** is a group of web pages that belong together, under one domain name. *Example:* a store has one website, with a page for every product.', '1 for each half. The example is not needed, but it helps.', 'E', '9.4'),
    ('"In XML you make your own tags." Explain this with an example. Is the same possible in HTML?', 'XML has no fixed list of tags. The writer of the file invents tags that name the data, for example `<colour>blue</colour>`. In HTML it is not possible: its tags are fixed, and every browser knows what they mean.', '1 for the meaning with an example, 1 for HTML.', 'M', '9.4'),
    ('What is meant by the *cable layout* of a campus? What makes a layout efficient?', 'A **cable layout** is a drawing that shows which blocks are joined by a cable. It is efficient if all the blocks are joined without a cable that is not needed, for example as a star from the server or with the shortest cable.', '1 for the meaning, 1 for the second part.', 'M', '9.5'),
]
WHATIF = [
    ('… a company that has all its computers in one building opens a second office in another country and joins the two?', 'The network between the two offices is a **WAN**, because they are far apart. Inside each building there is still a **LAN**: the WAN joins the two LANs.', 'E', '9.1'),
    ('… in a star with ten computers, the cables of three computers break?', 'Three computers are cut off. The other **seven** go on working, because each has its own cable to the switch.', 'E', '9.2'),
    ('… in a star the switch is replaced by a hub?', 'The shape is the same: it is **still a star**. But the hub sends all data to all the computers. So there is more traffic, and data can collide.', 'M', '9.2'),
    ('… in a tree with three groups, the switch of one group fails?', 'Only the computers of **this group** are cut off. The other two groups go on working and still reach each other over the backbone.', 'M', '9.2'),
    ('… Bob\'s mail server is switched off for an hour, and his laptop is on?', 'For this hour he gets no new e-mails, because his laptop fetches them from this server. The mail server of the sender keeps the e-mail and tries again later. When Bob\'s server is on again, the e-mail arrives.', 'M', '9.3'),
    ('… a website that takes card payments uses HTTP in the place of HTTPS?', 'The data is **not encrypted**. Somebody who listens on the way could read the card number. So never type such data on a page whose address begins with `http://`.', 'E', '9.3'),
    ('… the web server of the store is switched off, but the DNS server works?', 'The browser gets the IP address from the DNS server. Then it sends its request to the web server, and **no answer comes**. The page does not open, and the browser shows an error message.', 'M', '9.4'),
    ('… in a case study, the block with the most computers stands at one end of the campus, and a star from there has two lines of 120 m and 140 m?', 'The layout is still correct. Both lines are longer than 100 m, so a copper cable needs a **repeater on each** of them. With optical fibre no repeater is needed.', 'M', '9.5'),
]
LETTERS = '(a) Both A and R are true, and R explains A. (b) Both are true, but R does not explain A. (c) A is true, R is false. (d) A is false, R is true.'
ALL = []


def page(name, title, note, items):
    write(f'questions/{name}.md', f'# Chapter 9: Computer networks 2: {title} ({len(items)})\n\n*Chapter 9 · Questions (online). {note} Write your answer first, then open ours. In brackets: '
          'the difficulty (E easy, M medium) and the section of the book. None repeats a question printed in the book.*\n\n' + ''.join(items))
    ALL.append((name, title, len(items)))


def one(items, end='. *Why:* '):
    return [f'**Q{i}.** {q} *({d}&nbsp;·&nbsp;{s})*\n\n' + fold(f'**{a}**{end}{w}') for i, (q, a, w, d, s) in enumerate(items, 1)]


def facts():
    """what the answers say must stand in the book"""
    for x in ('10 Mbps to 1000 Mbps', 'about 10 metres', '30 to 40 km', 'up to about 1 km', '**case sensitive**', 'their data would collide', 'TELNET does not encrypt anything', 'it checks that all have come',
              'the full forms of HTML and XML got no mark', 'more than 100 m'):
        ok(x in MD.replace('\u00a0', ' '), x)
    ok(sum(x > 100 for x in (45, 90, 105)) == 1 and 10 - 3 == 7)
    ok(all(re.search(rf'\*\*{a}\*\* \| {re.escape(b)}', MD) for a, b in (('SMTP', 'Simple Mail Transfer Protocol'), ('POP3', 'Post Office Protocol 3'), ('FTP', 'File Transfer Protocol'))))


def different():
    plain = lambda s: re.sub(r'\s+', ' ', re.sub(r'[*`\\_]|\([a-dA-D]\).*|\[\d\]', '', s)).strip().lower()
    printed = [plain(x) for x in re.findall(r'^\*\*(?:Q?\d+\.)\*\* (.+)$', MD, re.M) + re.findall(r'^\(\d\) (.+)$', MD, re.M)
               + re.findall(r'^\*\*(?:Define|Differentiate|Name)\.\*\* (.+)$', MD, re.M) + re.findall(r'^\*\*([^*]+\?)\*\* \*\*Answer', MD, re.M)]
    practice = [plain(x) for p in D.glob('more-9-*.md') for x in re.findall(r'^\*\*\d+\.\*\* (.+)$', p.read_text(encoding='utf-8'), re.M)]
    ok(len(printed) >= 70 and len(practice) >= 53, (len(printed), len(practice)))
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
    page('05-name-it', 'name the protocol, the topology or the type of network', 'One mark each. The question does not say which of the three is wanted: decide that first.', one(NAME))
    page('06-define-differentiate', 'define or differentiate', 'Two marks each.', [f'**Q{i}.** {q} *({d}&nbsp;·&nbsp;{s})*\n\n' + fold(f'{a}\n\n*Marks:* {w}') for i, (q, a, w, d, s) in enumerate(DEFINE, 1)])
    page('07-what-happens-if', 'what happens if…?', 'Two marks each. Say what happens **and** why.', [f'**Q{i}.** What happens if {q[2:]} *({d}&nbsp;·&nbsp;{s})*\n\n' + fold(a) for i, (q, a, d, s) in enumerate(WHATIF, 1)])
    total = sum(n for *_, n in ALL)
    ok([n for *_, n in ALL] == [14, 8, 6, 6, 8, 10, 8] and total == 60, ALL)
    for q, a, *_ in MCQ:
        ok(all(q.count(f'({x})') == 1 for x in 'abcd'), q)
    ok({a for _, a, *_ in MCQ} == {'(a)', '(b)', '(c)', '(d)'} == {x[2] for x in AR})
    different()
    write('questions/index.md', '# Chapter 9: Computer networks 2: questions\n\n*Chapter 9 · Questions (online). '
          f'{total} questions with answers, by type: "More are online, sorted by type", as the book says before its own questions. None repeats a question printed in the book.*\n\n'
          + table(['Page', 'Questions'], [[f'[{t[0].upper() + t[1:]}]({n}.md)', k] for n, t, k in ALL] + [['**All**', f'**{total}**']], 'lc')
          + 'All of them are new. The questions that are based on the CBSE papers stand in the book, each with its paper; six more case studies are on the [page of section 9.5](../more-9-5-six-case-studies.md).\n\n'
          '**Short of time?** Begin with *Define or differentiate*, and then do the twenty jobs on the [page of section 9.3](../more-9-3-which-protocol.md). '
          '*What happens if…?* shows you whether you have really understood the chapter.\n')
    print(total, 'questions;', checks[0], 'checks passed')
