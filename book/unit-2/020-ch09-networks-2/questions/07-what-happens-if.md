# Chapter 9: Computer networks 2: what happens if…? (8)

*Chapter 9 · Questions (online). Two marks each. Say what happens **and** why. Write your answer first, then open ours. In brackets: the difficulty (E easy, M medium) and the section of the book. None repeats a question printed in the book.*

**Q1.** What happens if a company that has all its computers in one building opens a second office in another country and joins the two? *(E&nbsp;·&nbsp;9.1)*

??? success "Answer"

    The network between the two offices is a **WAN**, because they are far apart. Inside each building there is still a **LAN**: the WAN joins the two LANs.

**Q2.** What happens if in a star with ten computers, the cables of three computers break? *(E&nbsp;·&nbsp;9.2)*

??? success "Answer"

    Three computers are cut off. The other **seven** go on working, because each has its own cable to the switch.

**Q3.** What happens if in a star the switch is replaced by a hub? *(M&nbsp;·&nbsp;9.2)*

??? success "Answer"

    The shape is the same: it is **still a star**. But the hub sends all data to all the computers. So there is more traffic, and data can collide.

**Q4.** What happens if in a tree with three groups, the switch of one group fails? *(M&nbsp;·&nbsp;9.2)*

??? success "Answer"

    Only the computers of **this group** are cut off. The other two groups go on working and still reach each other over the backbone.

**Q5.** What happens if Bob's mail server is switched off for an hour, and his laptop is on? *(M&nbsp;·&nbsp;9.3)*

??? success "Answer"

    For this hour he gets no new e-mails, because his laptop fetches them from this server. The mail server of the sender keeps the e-mail and tries again later. When Bob's server is on again, the e-mail arrives.

**Q6.** What happens if a website that takes card payments uses HTTP in the place of HTTPS? *(E&nbsp;·&nbsp;9.3)*

??? success "Answer"

    The data is **not encrypted**. Somebody who listens on the way could read the card number. So never type such data on a page whose address begins with `http://`.

**Q7.** What happens if the web server of the store is switched off, but the DNS server works? *(M&nbsp;·&nbsp;9.4)*

??? success "Answer"

    The browser gets the IP address from the DNS server. Then it sends its request to the web server, and **no answer comes**. The page does not open, and the browser shows an error message.

**Q8.** What happens if in a case study, the block with the most computers stands at one end of the campus, and a star from there has two lines of 120 m and 140 m? *(M&nbsp;·&nbsp;9.5)*

??? success "Answer"

    The layout is still correct. Both lines are longer than 100 m, so a copper cable needs a **repeater on each** of them. With optical fibre no repeater is needed.
