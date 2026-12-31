# Online for 8.9: which device?

*Chapter 8 · section 8.9. See how a switch learns, look at the nine devices in colour, and choose the right one fifteen times.*

## See it: how a switch learns {#switch}

A new switch knows nobody. How does it find out who is at which socket? It looks at the **sender** of everything that comes in. Press **Send**: the names for the first four files are already chosen. Then choose them yourself.

<div class="c11box" id="c08-switch">
<noscript>This part needs JavaScript. The rest of the page works without it.</noscript>
</div>

**Three questions**

**1.** Why does the very first file go to all the others?

??? success "Answer"

    The table does not have Frank yet. The switch does not guess: it sends the file to all, and only Frank's computer keeps it.

**2.** Start again and send three files from Carol to Frank, without an answer from Frank. Does the switch learn where Frank is?

??? success "Answer"

    No. The switch learns only from **senders**. Frank has sent nothing, so every file still goes to all.

**3.** What would a hub do in the same place?

??? success "Answer"

    It would send every file to all the others, today and always. A hub has no table and learns nothing.

!!! note "For the exam"

    One sentence is enough: *a switch sends the data only to the device it is meant for; a hub sends it to all*. The first file, when the table is empty, is the exception, and the papers do not ask for it.

## The devices in colour {#devices}

![The nine network devices with their sockets](../../assets/images/ch08/c08-col-devices.png){ width="680" }

*The nine devices, with the numbers of the table in section 8.9. A real one can have another shape or colour.*

**Two pairs that are easily mixed up**

- **Hub and switch look alike.** Both are boxes with a row of sockets, and only the name on the box tells them apart. The difference is inside: the switch has a table.
- **Router and modem are often in one box.** Look at the sockets: one for the line outside, and several for the computers inside.

**The gateway is drawn as a door** because it is a job, not a special box. In most homes and offices the router does it.

## Which device? {#practice}

Underline the **job** in each question, as in the book. Then choose.

**1.** Twelve computers in one room must be joined. A file must reach only the computer it is sent to.

<p class="c08pick" data-options="Hub|Switch|Repeater|Modem" data-answer="Switch"></p>

??? success "Answer"

    **Switch.** "Only the computer it is sent to" is the switch. A hub would send it to all eleven others.

**2.** A copper cable between two buildings is 150 m long, and the signal can no longer be read at the far end.

<p class="c08pick" data-options="Modem|Gateway|Repeater|Switch" data-answer="Repeater"></p>

??? success "Answer"

    **Repeater.** A weak signal on a long cable: a repeater makes it strong again.

**3.** Oscar's old computer has no socket for a network cable. What must be put into it for a **wired** LAN?

<p class="c08pick" data-options="Wi-Fi card|Ethernet card|Modem|Router" data-answer="Ethernet card"></p>

??? success "Answer"

    **Ethernet card.** The Ethernet card has the socket. A Wi-Fi card is for a network **without** a cable.

**4.** The small transparent part at the end of a network cable is broken and must be replaced.

<p class="c08pick" data-options="RJ45|Ethernet card|Repeater|Hub" data-answer="RJ45"></p>

??? success "Answer"

    **RJ45.** It is the plug on the cable. The Ethernet card is the part in the computer into which it goes.

**5.** A computer stands in a room without a network cable. It must join the wireless network of the house.

<p class="c08pick" data-options="Ethernet card|RJ45|Switch|Wi-Fi card" data-answer="Wi-Fi card"></p>

??? success "Answer"

    **Wi-Fi card.** No cable: the Wi-Fi card uses radio waves.

**6.** A village health centre gets the Internet over its old telephone line.

<p class="c08pick" data-options="Repeater|Modem|Switch|Hub" data-answer="Modem"></p>

??? success "Answer"

    **Modem.** A telephone line carries analog signals, and the computer needs digital ones.

**7.** All the computers of a travel office must use one Internet connection.

<p class="c08pick" data-options="Router|Switch|Repeater|Hub" data-answer="Router"></p>

??? success "Answer"

    **Router.** The Internet is another network. A switch joins the computers inside, but it does not lead out.

**8.** The network of a hospital must exchange data with the network of a laboratory, which follows other protocols.

<p class="c08pick" data-options="Hub|Repeater|Gateway|Switch" data-answer="Gateway"></p>

??? success "Answer"

    **Gateway.** "Other protocols" gives it away: a gateway translates.

**9.** This box reads no address at all. Whatever comes in goes out at every other socket.

<p class="c08pick" data-options="Switch|Router|Gateway|Hub" data-answer="Hub"></p>

??? success "Answer"

    **Hub.** No address, and to all: the hub.

**10.** Three lines lead to the same city. This device reads the IP address on each packet and decides which line to use.

<p class="c08pick" data-options="Router|Modem|Repeater|Ethernet card" data-answer="Router"></p>

??? success "Answer"

    **Router.** IP address and choice of the way: the router.

**11.** A bank wants to check all data that comes in or goes out, so all of it must pass one point.

<p class="c08pick" data-options="Hub|Gateway|Repeater|RJ45" data-answer="Gateway"></p>

??? success "Answer"

    **Gateway.** One point for everything in and out: the gateway, the door of the network.

**12.** The signal on the line rises and falls smoothly. The computer needs only 0s and 1s.

<p class="c08pick" data-options="Repeater|Gateway|Modem|Switch" data-answer="Modem"></p>

??? success "Answer"

    **Modem.** Analog to digital: the modem demodulates.

**13.** Whenever Carol sends a file to Frank, Dave's cable is busy too. By which device should the hub be replaced?

<p class="c08pick" data-options="Repeater|Switch|Modem|Wi-Fi card" data-answer="Switch"></p>

??? success "Answer"

    **Switch.** With a switch the file takes only Frank's cable, and Dave's stays free.

**14.** A phone has a MAC address. In which part of the phone is it?

<p class="c08pick" data-options="Wi-Fi card|Ethernet card|Modem|Router" data-answer="Wi-Fi card"></p>

??? success "Answer"

    **Wi-Fi card.** Every network card has a MAC address. A phone has no Ethernet card, so it is the Wi-Fi card.

**15.** In Judy's home **one box** gives the Wi-Fi. Which of the devices inside it finds the way to other networks?

<p class="c08pick" data-options="Modem|Switch|Wi-Fi card|Router" data-answer="Router"></p>

??? success "Answer"

    **Router.** **A trap:** the box holds several devices. The question names the job, finding the way, and this is the job of the router.

Mixed up two of them? Look at the chart of the book once more.

![Five questions that lead to the right device](../../assets/images/ch08/c08-which-device-v1.png){ width="680" }

*Figure 8.12 of the book, larger.*


<script src="../../../assets/javascripts/ch08-net.js"></script>
