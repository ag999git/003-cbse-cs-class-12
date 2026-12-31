# Chapter 9: Computer networks 2: one-page summary

*Chapter 9 · Practise and revise. The whole chapter on one page, in the book's own words. Read it the evening before the paper.*

## Learn these by heart: ten points

- **PAN** 10 m, **LAN** 1 km, **MAN** a city, **WAN** the world.
- **Bus**: one backbone, little cable. **Star**: a switch in the centre. **Tree**: stars on a backbone.
- **HTTP**: web pages. **HTTPS**: the same, encrypted.
- **FTP**: files. **PPP**: two devices, direct connection.
- **SMTP**: sends mail. **POP3**: fetches it.
- **VoIP**: calls. **TELNET**: a far-away computer.
- **TCP**: packets in order. **IP**: addresses.
- **URL**: the whole address. **Domain name**: one part.
- **HTML**: displays, fixed tags. **XML**: transports, own tags.
- **Web hosting**: puts a website on the Internet.

## The nine protocols

| Protocol | Full form | Its job |
|---|---|---|
| **HTTP** | HyperText Transfer Protocol | brings web pages to the browser |
| **HTTPS** | HyperText Transfer Protocol Secure | the same, but encrypted |
| **FTP** | File Transfer Protocol | copies files between computers |
| **SMTP** | Simple Mail Transfer Protocol | sends e-mails |
| **POP3** | Post Office Protocol 3 | fetches e-mails from the mail server |
| **TCP/IP** | Transmission Control Protocol / Internet Protocol | packets in order / addresses |
| **PPP** | Point-to-Point Protocol | direct connection between two devices |
| **VoIP** | Voice over Internet Protocol | calls over the Internet |
| **TELNET** | *books differ; learn its job* | works on a far-away computer |

| The question says | Write | The question says | Write |
|---|:-:|---|:-:|
| web page, browser, hypertext | **HTTP** | phone call, online meeting, voice | **VoIP** |
| secure, encrypted, online payment | **HTTPS** | remote login, work on a far-away computer | **TELNET** |
| transfer, upload or download files | **FTP** | direct connection between two devices | **PPP** |
| send an e-mail | **SMTP** | break into packets, put in order | **TCP** |
| retrieve an e-mail, download from the mail server | **POP3** | address of every device | **IP** |

## The case study on one card

| Step | Look at | Write |
|:-:|---|---|
| 1 | the table of computers | the block with the most computers, **because** it has the most |
| 2 | that block | **draw** a star from it, with the distances on the lines |
| 3 | the lines you have drawn | a switch in every block; a repeater on each line above 100 m |
| 4 | the far office | optical fibre; without a wire, microwaves |
| 5 | the last part | VoIP for calls, TELNET for a far-away computer; LAN on the campus, WAN outside |

## The four types and the three topologies

| | PAN | LAN | MAN | WAN |
|---|---|---|---|---|
| **Area** | one person | building or campus | city | country or world |
| **Reach** | about 10 m | up to about 1 km | 30 to 40 km | no limit |
| **Speed** | low | the highest | lower than a LAN | usually the lowest |
| **Example** | phone and earphones | the store's office | cable television | the Internet |

| Topology | Advantages | Disadvantages | What still works? |
|---|---|---|---|
| **Bus** | little cable, so it is cheap; easy to install; easy to extend in a small network | the whole network stops if the main cable breaks; faults are hard to find; slow when many computers send, because of collisions | main cable broken: nothing |
| **Star** | easy to add a computer; one broken cable cuts off only one computer; faults are easy to find | the whole network stops if the switch or hub fails; needs more cable than a bus | one cable broken: all the others; switch failed: nothing |
| **Tree** | easy to add a new group; suits large networks; one switch fails, and only its group is cut off | if the backbone breaks, the groups are cut off from each other; expensive: much cable and many devices | backbone broken: each group by itself |

## HTML and XML

| HTML | XML |
|---|---|
| **displays** data in a web page | **stores and transports** data |
| the tags are fixed (predefined) | you make your own tags |
| **not** case sensitive: `<P>` and `<p>` are the same | **case sensitive**: `<Price>` and `<price>` are different |

## Do not mix them up

| Pair | The first | The second |
|---|---|---|
| LAN, WAN | one building or campus | far places: a country, the world |
| Bus, star | one main cable for all | one cable for each, to a switch |
| HTTP, HTTPS | not encrypted | encrypted |
| HTTP, FTP | opens web pages | copies files |
| SMTP, POP3 | sends e-mail | fetches e-mail |
| Internet, WWW | the network | the web pages on it |
| Web browser, web server | asks for pages and shows them | stores pages and sends them |
| HTML, XML | displays data; fixed tags | transports data; own tags |

## The chapter in one picture

![The network of the brand in six places](../../assets/images/ch09/c09-whole-v2.png){ width="680" }

*Figure 9.15 of the book.*

| No. | The place | Words to use | Section |
|:-:|---|---|:-:|
| 1 | Alice's phone and her earphones | PAN, Bluetooth, about 10 m | 9.1 |
| 2 | the computers of the office | LAN, star, switch; router to the Internet | 9.1, 9.2 |
| 3 | the DNS server | domain name in, IP address out | 9.4 |
| 4 | the web server | URL, HTTP or HTTPS, HTML page, web hosting | 9.3, 9.4 |
| 5 | the mail server | SMTP sends, POP3 fetches | 9.3 |
| 6 | the factory in another city | WAN, optical fibre, VoIP, TELNET | 9.1, 9.3, 9.5 |

## Every section in one line

| Section | In one line |
| --- | --- |
| 9.1 Types of network | PAN for one person, LAN for a building or campus, MAN for a city, WAN for a country or the world. |
| 9.2 Network topologies | bus: one main cable, cheap, stops when it breaks; star: a switch in the centre, easy to extend, stops when the switch fails; tree: stars on a backbone. |
| 9.3 Network protocols | HTTP and HTTPS for pages, FTP for files, SMTP sends mail, POP3 fetches it, TCP/IP moves the packets, PPP joins two devices, VoIP is for calls, TELNET is for a far-away computer. |
| 9.4 Web services | the web is the pages, the Internet is the network; a browser asks and a web server answers; a URL is the full address and the domain name is one part of it; HTML shows data, XML carries it. |
| 9.5 The case study, worked | server where the most computers are, a star drawn from there, a switch in every block, a repeater on each drawn line above 100 m, and optical fibre to the far office. |
