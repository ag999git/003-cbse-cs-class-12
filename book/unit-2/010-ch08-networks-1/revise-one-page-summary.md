# Chapter 8: Computer networks 1: one-page summary

*Chapter 8 · Practise and revise. The whole chapter on one page, in the book's own words. Read it the evening before the paper.*

## Learn these by heart: ten points

- **Protocol**: the set of rules for communication.
- **Bandwidth**: Hz. **Data transfer rate**: bps.
- **IPv4**: four numbers, each from 0 to 255.
- **MAC address**: from the maker, in every NIC.
- **Circuit**: reserved path. **Packet**: cut into pieces, any route.
- **Optical fibre**: light; fastest; far offices.
- **Radio**: all directions. **Microwave**: one direction, line of sight. **Infrared**: one room.
- **Hub**: to all. **Switch**: to one.
- **Repeater**: a weak signal, more than 100 m.
- **Router**: chooses the route. **Gateway**: entry and exit. **Modem**: digital and analog.

**Five expansions:** ARPANET (Advanced Research Projects Agency Network), NIC (network interface card), RJ45 (Registered Jack 45), MAC (Media Access Control), modem (modulator–demodulator).

## The journey in seven stops

![The journey of the photo from Alice to Bob in seven stops](../../assets/images/ch08/c08-journey-v1.png){ width="680" }

*Figure 8.14 of the book.*

| No. | What happens | Words to use | Section |
|:-:|---|---|:-:|
| 1 | The phone cuts the photo into packets and writes Bob's address and Alice's own on each | sender, message, packet, IP address | 8.3, 8.5, 8.6 |
| 2 | The packets go through the air | Wi-Fi card, radio waves | 8.8, 8.9 |
| 3 | The box at home sends them out, in signals that suit the line | router, gateway, modem | 8.9 |
| 4 | The packets cross the Internet, perhaps by different routes | packet switching, optical fibre, WAN | 8.1, 8.6, 8.7 |
| 5 | Bob's box takes them in and passes them on inside his home | modem, router, LAN | 8.1, 8.9 |
| 6 | They go through the air again | radio waves, access point | 8.8 |
| 7 | Bob's phone puts the packets in order, and the photo is there | receiver, protocol | 8.3, 8.6 |

## The nine devices

| No. | Device | What it does | Words to look for in the question |
|:-:|---|---|---|
| 1 | **Ethernet card** (NIC) | connects a computer to a network cable | "essential for a wired LAN"; "has a MAC address" |
| 2 | **RJ45** | the plug on the network cable | "connector"; "eight pins" |
| 3 | **Wi-Fi card** | connects a device to a network without a cable | "wireless"; "inside the laptop" |
| 4 | **Hub** | joins computers; sends to all | "sends data to all devices" |
| 5 | **Switch** | joins computers; sends to the one meant | "sends to the specific device"; "connect the computers in each block" |
| 6 | **Repeater** | makes a weak signal strong again | "regenerates"; "weak signal"; "more than 100 m" |
| 7 | **Router** | joins networks; chooses the route by IP address | "forwards packets"; "Internet to all the computers" |
| 8 | **Gateway** | the door of a network; joins networks with different protocols | "entry and exit point"; "different protocols" |
| 9 | **Modem** | digital to analog, and back | "converts signals"; "telephone line" |

## The two switching techniques

| | Circuit switching | Packet switching |
|---|---|---|
| Path | one path, reserved before the start | no reserved path; packets may take different routes |
| The message | sent whole, along that path | cut into packets |
| Order at the receiver | the same order | packets may come in any order and are put back by number |
| Use of the lines | empty when nobody speaks | shared by many people |
| If a line fails | the connection ends | packets take another route |
| Example | the old telephone network | the Internet |

## The six media

| | Twisted pair | Coaxial | Optical fibre |
|---|---|---|---|
| Carries | electric signals | electric signals | light |
| Made of | two twisted copper wires | copper core and copper mesh | glass core and cladding |
| Data transfer rate | lowest of the three | higher | highest |
| Distance | about 100 m | longer | many kilometres |
| Interference | most (STP less than UTP) | less | almost none |
| Cost | lowest | more | highest |
| Used for | LANs, telephones | cable television | far offices, main lines of the Internet |

| | Radio waves | Microwaves | Infrared |
|---|---|---|---|
| Frequency | 3 kHz to 1 GHz | 1 GHz to 300 GHz | 300 GHz to 400 THz |
| Direction | all directions | one direction | from point to point |
| Line of sight | **not needed** | needed | needed |
| Walls and hills | low frequencies pass through | blocked | blocked |
| Distance | long | long | short, inside a room |
| Used for | FM and AM radio, television | satellites, far offices | television remote |

## Do not mix them up

| Pair | The first | The second |
|---|---|---|
| Bandwidth, data transfer rate | range of frequencies, in Hz | bits in one second, in bps |
| IP address, MAC address | from the network; can change | from the maker; stays the same |
| Source IP, destination IP | where the packet comes from | where the packet must go |
| Circuit, packet switching | one path, reserved | packets, any free route |
| Radio waves, microwaves | all directions; pass through walls | one direction; line of sight |
| Hub, switch | sends to all | sends to the one meant |
| Repeater, modem | makes a weak signal strong | changes digital to analog, and back |
| Router, gateway | chooses the route | the door; joins different protocols |

## Every section in one line

| Section | In one line |
| --- | --- |
| 8.1 Networks and why we need them | a network is two or more connected devices that share data and resources; a LAN is in one place, a WAN joins far places; a server answers and a client asks. |
| 8.2 The evolution of networks | ARPANET (1969) joined research centres, NSFNET (1986) joined universities, and TCP/IP let all such networks join into one, the Internet. |
| 8.3 Data communication | a **sender** sends a **message** to a **receiver** on a **medium**, and both follow the same **protocol**. |
| 8.4 Measuring capacity | bandwidth is a range of frequencies, in hertz; the data transfer rate is the number of bits in a second, in bps. |
| 8.5 The IP address | an IP address has four numbers from 0 to 255 and comes from the network; a MAC address comes from the maker and stays with the card. |
| 8.6 Switching | circuit switching reserves one path before the start; packet switching cuts the message into packets that find their own way. |
| 8.7 Wired media | twisted pair is cheap and serves a LAN; coaxial is better protected; optical fibre carries light, and is the fastest and the longest. |
| 8.8 Wireless media | radio waves go in all directions and need no line of sight; microwaves go far in one direction; infrared stays inside a room. |
| 8.9 Network devices | the card and its plug join a computer to the network; a hub sends to all and a switch to one; a repeater strengthens the signal; a router finds the way, a gateway is the door, and a modem changes the signal. |
