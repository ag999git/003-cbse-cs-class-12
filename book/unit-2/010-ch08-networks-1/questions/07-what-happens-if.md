# Chapter 8: Computer networks 1: what happens if…? (10)

*Chapter 8 · Questions (online). Two marks each. Say what happens **and** why. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium) and the section of the book. None repeats a question printed in the book.*

**Q1.** What happens if the server of the store's office is switched off, and everything else works? *(E&nbsp;·&nbsp;8.1)*

??? success "Answer"

    Nobody can open the list of orders, because the server keeps it. The network is still there: the clients can send files to each other and use a printer that is joined to the switch.

**Q2.** What happens if you divide without changing bytes to bits? The file has 60 MB, and the line 40 Mbps. *(M&nbsp;·&nbsp;8.4)*

??? success "Answer"

    You get 60 ÷ 40 = 1.5 seconds, which is **eight times too short**. The right way: 60 × 8 = 480 megabits, and 480 ÷ 40 = **12 seconds**.

**Q3.** What happens if a file is twice as large, and the line is twice as fast? *(M&nbsp;·&nbsp;8.4)*

??? success "Answer"

    The time stays **the same**. Try it: 10 MB at 20 Mbps is 80 ÷ 20 = 4 seconds; 20 MB at 40 Mbps is 160 ÷ 40 = 4 seconds.

**Q4.** What happens if two computers of one network are given the same IP address? *(M&nbsp;·&nbsp;8.5)*

??? success "Answer"

    The network cannot know which of the two is meant. Data may reach the wrong computer or none, and at least one of the two has trouble with its connection. Each must get an address of its own.

**Q5.** What happens if a message is cut into five packets, and only 1, 2, 4 and 5 arrive? *(M&nbsp;·&nbsp;8.6)*

??? success "Answer"

    The receiver sees from the numbers that packet **3** is missing. It can be sent again. Only this one packet travels a second time, not the whole message.

**Q6.** What happens if Alice and Bob say nothing for a minute during a call? Answer for both switching techniques. *(M&nbsp;·&nbsp;8.6)*

??? success "Answer"

    **Circuit switching:** the line stays reserved and empty; nobody else can use it. **Packet switching:** no line is kept for them, so the packets of other people use it.

**Q7.** What happens if a UTP cable is laid right beside the electric cables of a big machine? *(M&nbsp;·&nbsp;8.7)*

??? success "Answer"

    The machine disturbs the signal: there is **interference**, and data may arrive with mistakes. An STP cable is better, because it has a metal shield. An optical fibre is the best: light is not disturbed.

**Q8.** What happens if a tall building is built exactly between two microwave dishes? *(E&nbsp;·&nbsp;8.8)*

??? success "Answer"

    The connection stops: microwaves need a **line of sight**. The dishes must be put higher, or a dish between them must pass the signal on. A cable is another way.

**Q9.** What happens if the RJ45 plug comes out of Carol's computer? The office has a switch. *(E&nbsp;·&nbsp;8.9)*

??? success "Answer"

    Only Carol is cut off. The others have their own cables to the switch and go on working.

**Q10.** What happens if Carol sends a file to Frank and, at the same moment, Dave sends one to Grace? Answer for a hub and for a switch. *(M&nbsp;·&nbsp;8.9)*

??? success "Answer"

    **Hub:** each file goes to all, so the signals **collide** and must be sent again. **Switch:** each file goes only to its own socket, so both arrive at the same time without a collision.
