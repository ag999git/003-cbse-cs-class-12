"""Chapter 8 online: the pages of sections 8.6 to 8.9 (31 Dec 2026; online plan O8-2 to O8-6, O8-8).
Photographs of the cables: files photo-*.jpg in assets/images/ch08 with a line in PHOTOS; without all of them page 8.7 says so
and must not be published (tools/ch08_promises.py stops).
Run:  py -3.12 -X utf8 tools/ch08_pages_b.py [8.6 ...]   (from the repository folder)."""
import re
from collections import Counter

from ch08_common import BEYOND, IMG, MD, SCRIPT, fig, fold, head, make, ok, pick, table, write

NOJS = '<noscript>This part needs JavaScript. The rest of the page works without it.</noscript>'
FIGS = re.findall(r'!\[[^\]]*\]\(images/([^)]+)\)', MD)


def book(name, alt, more=''):
    """A figure of the book under its printed number"""
    return fig(name, alt, f'Figure 8.{FIGS.index(name) + 1} of the book, larger.{more}')


# ------------------------------------------------------------------ 8.6
def p6():
    t = head('Online for 8.6: two ways to send a message', '8.6', 'Send Alice\'s photo to Bob in both ways, then break a line. After that, do it once with four slips of paper.')
    t += f'''## See it: two ways to send a message {{#see-it}}

Alice and Bob are joined by four nodes, P, Q, R and S. The photo has four parts. Choose a way, and press **Next step** until the photo has arrived.

<div class="c11box" id="c08-net">
{NOJS}
</div>

**Try these three**

**1.** Choose *Packet switching* and go to the end. In which order do the packets reach Bob?

''' + fold('**2, 1, 3, 4.** Packet 1 had to wait at Q, and packet 2 passed it on the other route. Bob\'s phone puts them in order.')
    t += '**2.** Start again with *Packet switching*. After three steps press *Break the line Q–S*. What happens to the photo?\n\n' + fold('It arrives. The packets that wanted to use the line Q–S take the way over R.')
    t += '**3.** Choose *Circuit switching*. After four steps press *Break the line Q–S*. What is different?\n\n' + fold('The connection ends at once. A new path must be reserved first, and the parts that had not arrived must be sent again.')
    t += '**What to look for:** in circuit switching one path is kept, and it is kept even while nothing moves on it. In packet switching no line is kept for Alice, so other people can use the same lines in between.\n\n'
    t += book('c08-switching-v2.png', 'Circuit switching and packet switching side by side')
    t += '''## Do it: four slips of paper {#four-slips}

You need a sheet of paper, a pen and a friend.

1. Write a message of four words. Tear the paper into four slips, with **one word** on each.
2. On every slip write three more things: **to** (your friend's name), **from** (your name) and the **number** of the slip, "1 of 4" to "4 of 4". This is the **header**.
3. Mix the slips and give them to your friend one by one. Your friend puts them in order.
4. Do it once more, but keep one slip back. How does your friend know that something is missing, and which slip it is?

''' + fold('The numbers tell it. If 1, 2 and 4 of 4 are there, then number 3 is missing. Your friend can ask you for slip 3 only: you need not send the whole message again. Two devices do the same, if their protocol says so.', 'What you find out')
    t += '''**And without numbers?** Try it with the words *not*, *is*, *it*, *late*. Two different messages can be made: "it is not late" and "is it not late".

## Look further: follow a packet {#follow}

''' + book('c08-packet-v1.png', 'A packet with its two addresses, and the answer with the two changed over')
    t += 'The website of our Class XI book has a page on which you follow one packet and its answer: [Follow a packet](https://ag999git.github.io/002-cbse-cs-class-11/unit-3/017-ch17-digital-footprints-and-netiquette/see-it-follow-a-packet/). Watch the two addresses. The step in which a name becomes a number comes in Chapter 9.\n' + SCRIPT
    write('more-8-6-two-ways-to-send.md', t)


# ------------------------------------------------------------------ 8.7
# Free photographs from Wikimedia Commons (31 Dec 2026), made smaller, without the data stored in the files; never marked as ours.
# The page of the coaxial photograph was spoiled by a stranger in October 2026; the licence is the one it has had since 2007.
COMMONS = 'https://commons.wikimedia.org/wiki/File:'
PHOTOS = [('photo-twisted-pair.jpg', 'A twisted pair cable, opened. The four pairs are orange, green, blue and brown; at the end the wires have been untwisted, ready for the plug',
           f'Photograph: Johan Braeken, [Wikimedia Commons]({COMMONS}Utp_diy02_untwist.jpg), licence [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/); cut at the edges and made smaller.'),
          ('photo-rj45.jpg', 'The RJ45 plug of this cable, before the cable is put in. Count the metal pins: there are eight',
           f'Photograph: Mike1024, [Wikimedia Commons]({COMMONS}Uncrimped_rj-45_connector_close-up.jpg), public domain.'),
          ('photo-coaxial.jpg', 'A coaxial cable, cut open. From the inside: the core (here made of several thin wires), the white insulation, the metal foil and mesh, the black cover',
           f'Photograph: FDominec, [Wikimedia Commons]({COMMONS}Coaxial_cable_cut.jpg), licence [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/); made smaller, under the same licence.'),
          ('photo-optical-fibre.jpg', 'Many optical fibres in one bundle, without their covers. The light goes in at one end and comes out only at the tips',
           f'Photograph: Bquast, [Wikimedia Commons]({COMMONS}Fiber_Optical_Cable.jpg), CC0 (free for every use).')]


def p7():
    t = head('Online for 8.7: the cables in colour', '8.7', 'The three cables as they really look, inside and out.')
    t += '## The cables in colour {#cables}\n\n' + fig('c08-col-cables.png', 'The three cables cut open, each with its plug', 'The three cables, cut open, and their plugs. The colours are typical; the cover can have any colour.')
    t += table(['Cable', 'How do you know it?', 'Where can you see one?'],
               [['**Twisted pair**', 'a thin, soft cable with a transparent plug; inside, eight thin wires in four pairs', 'between a computer and the box for the Internet'],
                ['**Coaxial**', 'a round, stiff cable with a metal plug; one thick wire in the middle', 'behind a television with cable or a dish'],
                ['**Optical fibre**', 'a very thin cable, often yellow, with a small square plug; no metal wire for the data', 'at the box for the Internet, where fibre comes into the house']])
    ok(all((IMG / f).exists() for f, *_ in PHOTOS))
    t += '## Real photographs {#photographs}\n\n'
    for f, what, credit in PHOTOS:
        t += f'![{what}](../../assets/images/ch08/{f}){{ width="520" }}\n\n*{what}.* {credit}\n\n'
    if not PHOTOS:
        t += '*(The photographs are still to come.)*\n\n'
    t += '''!!! warning "Look, but do not cut"

    Never cut a cable that is in use, and never open one that goes to the electricity supply. Do not look into the end of an optical fibre: its light can hurt your eyes, even if you see nothing.

## Two questions with the pictures {#questions}

**1.** A plug has eight thin gold lines. Which cable is it on, and what is the plug called?

''' + fold('Twisted pair; the plug is the **RJ45**. Eight wires, eight pins.')
    t += '**2.** What do the copper mesh of the coaxial cable and the cladding of the fibre have in common, and what is different?\n\n' + fold('Both lie round the core and help the signal to arrive in good condition. The **mesh** keeps disturbance from outside away from the electric signal. The **cladding** keeps the light inside the core.')
    write('more-8-7-cables-in-colour.md', t)


# ------------------------------------------------------------------ 8.8
def p8():
    t = head('Online for 8.8: which medium?', '8.8', 'Put a hill between two dishes, then choose the right medium ten times.')
    t += f'''## See it: a hill between two dishes {{#hill}}

A sender and a receiver are far apart. Choose the waves, and choose what lies between.

<div class="c11box" id="c08-hill">
{NOJS}
</div>

**What to look for:** only one of the six choices fails, microwaves with a hill in the way. That is why microwave towers stand on hills and high buildings. The tower on the hill does the work of a repeater: it makes the signal strong again and sends it on. *(The picture is not drawn to scale.)*

''' + book('c08-waves-v1.png', 'Radio waves, microwaves and infrared, in the order of their frequency')
    T, C, O, R, M, I = MEDIA = ['Twisted pair', 'Coaxial', 'Optical fibre', 'Radio waves', 'Microwaves', 'Infrared']
    t += '## Which medium? {#practice}\n\nChoose **one** of the six media. First ask: can a cable be used? Then look for the words that decide.\n\n'
    Q = [('An office wants to join the 20 computers of one floor to a switch. The cable must be cheap and easy to lay.', T, '"Cheap", and one floor: no cable is longer than 100 metres.'),
         ('A cable brings two hundred television channels from the cable company into the house.', C, 'Cable television is the usual work of a coaxial cable.'),
         ('A bank has two offices, 40 km apart. It wants the highest speed, and a cable can be laid.', O, 'Highest speed and many kilometres: only optical fibre gives both.'),
         ('A station sends songs to every house in the city, also to people who listen in their rooms.', R, 'All directions and through walls: radio waves.'),
         ('A station on the ground sends a cricket match to a satellite.', M, 'Up to the satellite the way is free: a line of sight. This is the work of microwaves.'),
         ('You switch on the air conditioner of your room with a small remote control. The one next door must not start too.', I, 'A short distance, and the waves must stay in the room: infrared.'),
         ('Two offices stand on two hills and can see each other. Between them is a wide river, and no cable can be laid. Much data must be sent.', M, 'No cable, far apart, a line of sight, much data: microwaves.'),
         ('On a large campus a cable of 3 km is needed, with no device on the way to strengthen the signal.', O, 'Copper cable is good for about 100 metres. A fibre carries its light for many kilometres.'),
         ('Judy\'s earphones are joined to her phone by Bluetooth.', R, '**A trap:** Bluetooth is not in the list. It is a technology, and it uses short-range **radio waves**.'),
         ('Forest guards talk to each other while they walk. There are trees between them, and nobody knows where the others are.', R, 'They cannot point at each other, and there is no line of sight. Radio waves go in all directions.')]
    ok(len(Q) == 10 and Counter(q[1] for q in Q) == {T: 1, C: 1, O: 2, R: 3, M: 2, I: 1})
    for i, (q, a, why) in enumerate(Q, 1):
        t += pick(i, q, MEDIA, a, why)
    t += '**The words that decide:** *cheap, LAN* → twisted pair · *cable television* → coaxial · *highest speed, kilometres* → optical fibre · *all directions* → radio waves · *satellite, line of sight* → microwaves · *one room* → infrared.\n\n'
    t += '## Beyond the syllabus: mobile networks from 1G to 5G {#beyond}\n\n' + BEYOND.format('The NCERT textbook describes the five generations. They are not in the syllabus.')
    t += 'The **G** means *generation*. In every generation the phone is joined to a tower by radio waves. What changes is how much can be sent.\n\n'
    t += table(['Generation', 'Began about', 'What was new'],
               [['**1G**', '1982', 'voice calls only, with analog signals'],
                ['**2G**', '1991', 'voice in digital form: clearer and more secure; short messages (SMS)'],
                ['**3G**', '2001', 'voice and data: the Internet on the phone'],
                ['**4G**', '2009', 'much faster than 3G: films and video calls'],
                ['**5G**', '2019', 'rates in Gbps; many devices at once, such as cars and machines']])
    t += 'The years for 1G to 3G are those of NCERT. NCERT gives no year for 4G, and it says that 5G is still being developed. By now 5G is in use, in India since October 2022.\n\n</div>\n' + SCRIPT
    write('more-8-8-which-medium.md', t)


# ------------------------------------------------------------------ 8.9
def p9():
    t = head('Online for 8.9: which device?', '8.9', 'See how a switch learns, look at the nine devices in colour, and choose the right one fifteen times.')
    t += f'''## See it: how a switch learns {{#switch}}

A new switch knows nobody. How does it find out who is at which socket? It looks at the **sender** of everything that comes in. Press **Send**: the names for the first four files are already chosen. Then choose them yourself.

<div class="c11box" id="c08-switch">
{NOJS}
</div>

**Three questions**

**1.** Why does the very first file go to all the others?

''' + fold('The table does not have Frank yet. The switch does not guess: it sends the file to all, and only Frank\'s computer keeps it.')
    t += '**2.** Start again and send three files from Carol to Frank, without an answer from Frank. Does the switch learn where Frank is?\n\n' + fold('No. The switch learns only from **senders**. Frank has sent nothing, so every file still goes to all.')
    t += '**3.** What would a hub do in the same place?\n\n' + fold('It would send every file to all the others, today and always. A hub has no table and learns nothing.')
    t += '''!!! note "For the exam"

    One sentence is enough: *a switch sends the data only to the device it is meant for; a hub sends it to all*. The first file, when the table is empty, is the exception, and the papers do not ask for it.

## The devices in colour {#devices}

''' + fig('c08-col-devices.png', 'The nine network devices with their sockets', 'The nine devices, with the numbers of the table in section 8.9. A real one can have another shape or colour.')
    t += '''**Two pairs that are easily mixed up**

- **Hub and switch look alike.** Both are boxes with a row of sockets, and only the name on the box tells them apart. The difference is inside: the switch has a table.
- **Router and modem are often in one box.** Look at the sockets: one for the line outside, and several for the computers inside.

**The gateway is drawn as a door** because it is a job, not a special box. In most homes and offices the router does it.

## Which device? {#practice}

Underline the **job** in each question, as in the book. Then choose.

'''
    E, J, W, H, S, P, R, G, M = 'Ethernet card', 'RJ45', 'Wi-Fi card', 'Hub', 'Switch', 'Repeater', 'Router', 'Gateway', 'Modem'
    Q = [('Twelve computers in one room must be joined. A file must reach only the computer it is sent to.', [H, S, P, M], S, '"Only the computer it is sent to" is the switch. A hub would send it to all eleven others.'),
         ('A copper cable between two buildings is 150 m long, and the signal can no longer be read at the far end.', [M, G, P, S], P, 'A weak signal on a long cable: a repeater makes it strong again.'),
         ('Oscar\'s old computer has no socket for a network cable. What must be put into it for a **wired** LAN?', [W, E, M, R], E, 'The Ethernet card has the socket. A Wi-Fi card is for a network **without** a cable.'),
         ('The small transparent part at the end of a network cable is broken and must be replaced.', [J, E, P, H], J, 'It is the plug on the cable. The Ethernet card is the part in the computer into which it goes.'),
         ('A computer stands in a room without a network cable. It must join the wireless network of the house.', [E, J, S, W], W, 'No cable: the Wi-Fi card uses radio waves.'),
         ('A village health centre gets the Internet over its old telephone line.', [P, M, S, H], M, 'A telephone line carries analog signals, and the computer needs digital ones.'),
         ('All the computers of a travel office must use one Internet connection.', [R, S, P, H], R, 'The Internet is another network. A switch joins the computers inside, but it does not lead out.'),
         ('The network of a hospital must exchange data with the network of a laboratory, which follows other protocols.', [H, P, G, S], G, '"Other protocols" gives it away: a gateway translates.'),
         ('This box reads no address at all. Whatever comes in goes out at every other socket.', [S, R, G, H], H, 'No address, and to all: the hub.'),
         ('Three lines lead to the same city. This device reads the IP address on each packet and decides which line to use.', [R, M, P, E], R, 'IP address and choice of the way: the router.'),
         ('A bank wants to check all data that comes in or goes out, so all of it must pass one point.', [H, G, P, J], G, 'One point for everything in and out: the gateway, the door of the network.'),
         ('The signal on the line rises and falls smoothly. The computer needs only 0s and 1s.', [P, G, M, S], M, 'Analog to digital: the modem demodulates.'),
         ('Whenever Carol sends a file to Frank, Dave\'s cable is busy too. By which device should the hub be replaced?', [P, S, M, W], S, 'With a switch the file takes only Frank\'s cable, and Dave\'s stays free.'),
         ('A phone has a MAC address. In which part of the phone is it?', [W, E, M, R], W, 'Every network card has a MAC address. A phone has no Ethernet card, so it is the Wi-Fi card.'),
         ('In Judy\'s home **one box** gives the Wi-Fi. Which of the devices inside it finds the way to other networks?', [M, S, W, R], R, '**A trap:** the box holds several devices. The question names the job, finding the way, and this is the job of the router.')]
    ok(len(Q) == 15 and Counter(q[2] for q in Q) == {S: 2, P: 1, E: 1, J: 1, W: 2, M: 2, R: 3, G: 2, H: 1})
    ok(max(Counter(q[1].index(q[2]) for q in Q).values()) <= 5)
    for i, (q, o, a, why) in enumerate(Q, 1):
        ok(len(set(o)) == 4 and q not in MD)
        t += pick(i, q, o, a, why)
    t += 'Mixed up two of them? Look at the chart of the book once more.\n\n' + book('c08-which-device-v1.png', 'Five questions that lead to the right device') + SCRIPT
    write('more-8-9-which-device.md', t)


make({'8.6': p6, '8.7': p7, '8.8': p8, '8.9': p9})
