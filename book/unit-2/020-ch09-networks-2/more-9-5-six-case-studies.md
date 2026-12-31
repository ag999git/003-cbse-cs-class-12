# Online for 9.5: six more case studies

*Chapter 9 · section 9.5. The other six of the ten recent papers, rewritten with new stories and new numbers.*

The four case studies at the end of the chapter are based on four of the ten recent papers. Here are the other six. Do each one **on paper**, with the drawing, in ten minutes. Then open the answers one by one and give yourself the marks.

**The five steps of the book:** the block with the most computers gets the server · draw a star from it · a switch in every block, a repeater on each drawn line above 100 m · optical fibre to the far office · the last part is a protocol or a type of network.

**Want to try your drawing first?** On the page [Draw your own layout](more-9-5a-draw-your-own-layout.md) you can draw the cables on the campuses of the book and see at once what happens.

## Practice: six case studies {#practice}

### The travel magazine {#case-1}

**1.** A travel magazine has its main office in Hyderabad. It opens a new division in Jaipur, 1400 km away, in three buildings: Newsroom, Photos and Archive. *(5 marks; based on CBSE 2024)*

| From | To | Distance |
| --- | --- | --- |
| Newsroom | Photos | 320 m |
| Photos | Archive | 400 m |
| Archive | Newsroom | 280 m |

| Building | Computers |
| --- | --- |
| Newsroom | 110 |
| Photos | 70 |
| Archive | 60 |
| Main office, Hyderabad | 240 |

(i) Suggest and draw a cable layout that joins the three buildings in Jaipur efficiently.

??? success "Answer (i)"

    ![The cable layout: a star from Newsroom](../../assets/images/ch09/c09-col-case-1.png){ width="620" }

    A star from the Newsroom, 320 + 280 = 600 m of cable. This is also the shortest layout.

    *Marks:* 1 for any correct drawing. Only the words "star topology", without a drawing, got **½**.

(ii) Which building in Jaipur should have the server? Justify your answer.

??? success "Answer (ii)"

    **Newsroom**, because it has the maximum number of computers in Jaipur (110).

    *Marks:* ½ for the building, ½ for the reason. Another building with a good reason was also accepted. **A trap:** the main office has 240 computers, but it is not in Jaipur.

(iii) Which fast and effective **wired** medium should join the main office and the division in Jaipur?

??? success "Answer (iii)"

    **Optical fibre cable.**

    *Marks:* 1. It is the only wired medium for so many kilometres.

(iv) Which device joins the computers inside each building?

??? success "Answer (iv)"

    **Switch.**

    *Marks:* 1. This scheme also accepted *hub* and *router*. Write *switch*: every paper that asks this accepts it.

(v) Much data is lost between the buildings in Jaipur. Which device should be installed to make the signal strong again?

??? success "Answer (v)"

    **Repeater**, on both lines of the drawing (320 m and 280 m).

    *Marks:* 1. The words *signal*, *weak* or *data loss between buildings* point to the repeater.

### The courier company {#case-2}

**2.** A courier company from Nagpur opens a new office in Bhopal, 350 km away. The office has three blocks: Bookings, Sorting and Vehicles. *(5 marks; based on CBSE 2024 (supplementary))*

| From | To | Distance |
| --- | --- | --- |
| Bookings | Sorting | 340 m |
| Sorting | Vehicles | 210 m |
| Vehicles | Bookings | 160 m |

| Block | Computers |
| --- | --- |
| Bookings | 75 |
| Sorting | 45 |
| Vehicles | 25 |

(i) Suggest the best block in Bhopal for the server. Justify your answer.

??? success "Answer (i)"

    **Bookings**, because it has the maximum number of computers (75).

    *Marks:* ½ for the block, ½ for the reason. Another block with a good reason was also accepted.

(ii) Suggest the best **wired** medium to join the blocks in Bhopal.

??? success "Answer (ii)"

    **Optical fibre cable.** The blocks are 160 m to 340 m apart, and a copper cable is good for about 100 m.

    *Marks:* 1.

(iii) Draw an ideal cable layout, block to block.

??? success "Answer (iii)"

    ![The cable layout: a star from Bookings](../../assets/images/ch09/c09-col-case-2.png){ width="620" }

    A star from Bookings, 340 + 160 = 500 m. The shortest layout goes Bookings – Vehicles – Sorting and needs only 160 + 210 = 370 m. Both are correct.

    *Marks:* 1 for any valid drawing.

(iv) The managers in Nagpur and Bhopal want to talk to each other in an online meeting. Which protocol is used?

??? success "Answer (iv)"

    **VoIP**, Voice over Internet Protocol.

    *Marks:* 1.

(v) Which type of network joins the offices in Nagpur and Bhopal?

??? success "Answer (v)"

    **WAN**, because the two cities are 350 km apart.

    *Marks:* 1.

### The bicycle company {#case-3}

**3.** A bicycle company with its head office in Chennai opens a branch in Madurai, 460 km away. The branch has four blocks: Office, Sales, Repairs and Parts. *(5 marks; based on CBSE 2025 (supplementary))*

| From | To | Distance |
| --- | --- | --- |
| Office | Sales | 60 m |
| Office | Repairs | 70 m |
| Office | Parts | 55 m |
| Sales | Repairs | 80 m |
| Sales | Parts | 100 m |
| Repairs | Parts | 50 m |

| Block | Computers |
| --- | --- |
| Office | 21 |
| Sales | 35 |
| Repairs | 24 |
| Parts | 12 |

(i) Suggest the best block in Madurai for the server. Justify your choice.

??? success "Answer (i)"

    **Sales**, because it has the maximum number of computers (35).

    *Marks:* 1 for a block with its reason. *Also accepted:* the Office, because it is closest to all the other blocks.

(ii) Which type of network (PAN, LAN, MAN or WAN) do the computers **inside one block** form?

??? success "Answer (ii)"

    **LAN**, because they are in one building.

    *Marks:* 1.

(iii) Draw the most effective cable layout for the four blocks.

??? success "Answer (iii)"

    ![The cable layout: a star from Sales](../../assets/images/ch09/c09-col-case-3.png){ width="620" }

    A star from Sales, 60 + 80 + 100 = 240 m. The shortest layout goes Sales – Office – Parts – Repairs and needs 60 + 55 + 50 = 165 m. Both are correct.

    *Marks:* 1 for any valid drawing.

(iv) Which device gives all the computers of the branch a connection to the Internet?

??? success "Answer (iv)"

    **Router.**

    *Marks:* 1. This scheme preferred *router*; *switch* and *hub* could still be accepted. Write *router*: it joins the network to other networks.

(v) (a) Which **wired** medium is best between the server in Madurai and the head office? **OR** (b) Does the branch need a repeater? Why, or why not?

??? success "Answer (v)"

    (a) **Optical fibre cable. OR** (b) **No**, because no line of the drawing is longer than 100 m. The longest, Sales – Parts, is exactly 100 m.

    *Marks:* 1. In (b) the scheme also accepted *yes*, because some lines are close to the limit, and *no*, because optical fibre is used. The **reason** earned the mark.

### The ocean institute {#case-4}

**4.** An institute for ocean research has its head office in Kochi. It builds a campus in Visakhapatnam, more than 1000 km away, with three sections: Laboratory, Records and Offices. *(5 marks; based on CBSE 2026 (supplementary))*

| From | To | Distance |
| --- | --- | --- |
| Laboratory | Records | 270 m |
| Records | Offices | 310 m |
| Offices | Laboratory | 240 m |

| Section | Computers |
| --- | --- |
| Laboratory | 90 |
| Records | 55 |
| Offices | 140 |

(i) Suggest a device for each section, to which the cables of all its computers are connected.

??? success "Answer (i)"

    **Switch.**

    *Marks:* 1. *Hub* was also accepted.

(ii) Suggest the best section for the server. Justify your answer.

??? success "Answer (ii)"

    **Offices**, because it has the maximum number of computers (140).

    *Marks:* ½ for the section, ½ for the reason. *Also accepted:* the Laboratory, because a layout from there needs the least cable (240 + 270 = 510 m).

(iii) Draw a cable layout that joins the three sections reliably.

??? success "Answer (iii)"

    ![The cable layout: a star from Offices](../../assets/images/ch09/c09-col-case-4.png){ width="620" }

    A star from the Offices, 310 + 240 = 550 m. The shortest layout, from the Laboratory, needs 510 m. Both are correct.

    *Marks:* 1 for any valid drawing.

(iv) Which type of network joins the head office in Kochi and the new campus: PAN, LAN, MAN or WAN?

??? success "Answer (iv)"

    **WAN**, because the two cities are far apart.

    *Marks:* 1.

(v) (a) Which secure **wired** medium with a high bandwidth should join Kochi and the campus? **OR** (b) The researchers of both places hold video meetings. Which protocol is used?

??? success "Answer (v)"

    (a) **Optical fibre cable. OR** (b) **VoIP**, Voice over Internet Protocol.

    *Marks:* 1.

### The film festival {#case-5}

**5.** A film festival has its head office in Goa. It plans a campus in Bhubaneswar, more than 1000 km away, with four buildings: Office, Kitchen, Press and Decoration. *(5 marks; based on CBSE sample paper 2024–25)*

| From | To | Distance |
| --- | --- | --- |
| Office | Kitchen | 45 m |
| Office | Press | 90 m |
| Office | Decoration | 55 m |
| Kitchen | Press | 60 m |
| Kitchen | Decoration | 45 m |
| Press | Decoration | 40 m |

| Building | Computers |
| --- | --- |
| Office | 32 |
| Kitchen | 16 |
| Press | 24 |
| Decoration | 21 |
| Head office, Goa | 20 |

(i) Suggest the best building in Bhubaneswar for the server. Justify your choice.

??? success "Answer (i)"

    **Office**, because it has the maximum number of computers (32).

    *Marks:* 1.

(ii) Which device joins all the computers within each building?

??? success "Answer (ii)"

    **Switch.**

    *Marks:* 1.

(iii) Draw a cable layout that joins the buildings efficiently. Which cable gives the **most efficient** data transfer?

??? success "Answer (iii)"

    ![The cable layout: a star from Office](../../assets/images/ch09/c09-col-case-5.png){ width="620" }

    A star from the Office, 45 + 90 + 55 = 190 m. The shortest layout, Office – Kitchen – Decoration – Press, needs 45 + 45 + 40 = 130 m. Both are correct. Cable: **optical fibre cable**.

    *Marks:* ½ for the drawing, ½ for the cable. **Look at the note below.**

(iv) Does your layout need a repeater? Why, or why not?

??? success "Answer (iv)"

    **No.** The longest line is 90 m, so no line is longer than 100 m. If optical fibre is used, the distance does not matter at all on a campus.

    *Marks:* 1, for the answer with its reason.

(v) (a) The people in the Office and in Goa want to see and hear each other live. Choose: video conferencing, e-mail, telephony or instant messaging. **OR** (b) Which type of network do the computers of the campus form: PAN, LAN, MAN or WAN?

??? success "Answer (v)"

    (a) **Video conferencing. OR** (b) **LAN**, because all the buildings are on one campus.

    *Marks:* 1. In (a) the question gives a list, so choose from the list. If it asks for the **protocol**, write VoIP.

!!! note "Two cables in one official answer"

    The marking scheme of this sample paper names *coaxial cable* in part (iii). In part (iv) it says that the campus uses *optical fibre*. The two do not fit together. For the most efficient or the fastest cable, write **optical fibre**: this is the answer in the board papers.

### The toy maker {#case-6}

**6.** A toy maker has its head office in Chandigarh and plans a new campus in Surat, more than 900 km away. The campus has four buildings: Planning, Accounts, Machines and Packing. *(5 marks; based on CBSE sample paper 2025–26)*

| From | To | Distance |
| --- | --- | --- |
| Planning | Accounts | 50 m |
| Planning | Machines | 115 m |
| Planning | Packing | 90 m |
| Accounts | Machines | 70 m |
| Accounts | Packing | 70 m |
| Machines | Packing | 60 m |

| Building | Computers |
| --- | --- |
| Planning | 65 |
| Accounts | 42 |
| Machines | 95 |
| Packing | 38 |

(i) Suggest the best building for the server and explain your choice.

??? success "Answer (i)"

    **Machines**, because it has the maximum number of computers (95).

    *Marks:* 1.

(ii) Where do you place (a) a repeater (b) a switch?

??? success "Answer (ii)"

    (a) Between **Machines and Planning**, because this line of the star is 115 m long, more than 100 m. (b) A switch in **every** building.

    *Marks:* 1 for both parts.

(iii) Suggest and draw a cable layout for the four buildings.

??? success "Answer (iii)"

    ![The cable layout: a star from Machines](../../assets/images/ch09/c09-col-case-6.png){ width="620" }

    A star from Machines, 115 + 70 + 60 = 245 m. The shortest layout, Planning – Accounts – Machines – Packing, needs 50 + 70 + 60 = 180 m, and no line of it needs a repeater. The official answer to this paper draws the **star**, and so its repeater fits.

    *Marks:* 1.

(iv) Which cable is best for a high-speed **wired** link with the head office?

??? success "Answer (iv)"

    **Optical fibre cable.**

    *Marks:* 1.

(v) (a) What is the use of VoIP? **OR** (b) Which type of network joins the campus in Surat and the head office: PAN, LAN, MAN or WAN?

??? success "Answer (v)"

    (a) People make phone calls and hold online meetings over the Internet, in the place of a telephone line. **OR** (b) **WAN**, because the two cities are far apart.

    *Marks:* 1.

## What the six papers show {#together}

| Often accepted | Never enough |
| --- | --- |
| any layout that joins all the blocks | the name of the topology without a drawing |
| another block for the server, if the reason is good | a block without a reason |
| "no repeater", with the reason | "yes" or "no" alone, when the question says *why* |
