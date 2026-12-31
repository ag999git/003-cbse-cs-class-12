# Online for 8.6: two ways to send a message

*Chapter 8 · section 8.6. Send Alice's photo to Bob in both ways, then break a line. After that, do it once with four slips of paper.*

## See it: two ways to send a message {#see-it}

Alice and Bob are joined by four nodes, P, Q, R and S. The photo has four parts. Choose a way, and press **Next step** until the photo has arrived.

<div class="c11box" id="c08-net">
<noscript>This part needs JavaScript. The rest of the page works without it.</noscript>
</div>

**Try these three**

**1.** Choose *Packet switching* and go to the end. In which order do the packets reach Bob?

??? success "Answer"

    **2, 1, 3, 4.** Packet 1 had to wait at Q, and packet 2 passed it on the other route. Bob's phone puts them in order.

**2.** Start again with *Packet switching*. After three steps press *Break the line Q–S*. What happens to the photo?

??? success "Answer"

    It arrives. The packets that wanted to use the line Q–S take the way over R.

**3.** Choose *Circuit switching*. After four steps press *Break the line Q–S*. What is different?

??? success "Answer"

    The connection ends at once. A new path must be reserved first, and the parts that had not arrived must be sent again.

**What to look for:** in circuit switching one path is kept, and it is kept even while nothing moves on it. In packet switching no line is kept for Alice, so other people can use the same lines in between.

![Circuit switching and packet switching side by side](../../assets/images/ch08/c08-switching-v2.png){ width="680" }

*Figure 8.5 of the book, larger.*

## Do it: four slips of paper {#four-slips}

You need a sheet of paper, a pen and a friend.

1. Write a message of four words. Tear the paper into four slips, with **one word** on each.
2. On every slip write three more things: **to** (your friend's name), **from** (your name) and the **number** of the slip, "1 of 4" to "4 of 4". This is the **header**.
3. Mix the slips and give them to your friend one by one. Your friend puts them in order.
4. Do it once more, but keep one slip back. How does your friend know that something is missing, and which slip it is?

??? success "What you find out"

    The numbers tell it. If 1, 2 and 4 of 4 are there, then number 3 is missing. Your friend can ask you for slip 3 only: you need not send the whole message again. Two devices do the same, if their protocol says so.

**And without numbers?** Try it with the words *not*, *is*, *it*, *late*. Two different messages can be made: "it is not late" and "is it not late".

## Look further: follow a packet {#follow}

![A packet with its two addresses, and the answer with the two changed over](../../assets/images/ch08/c08-packet-v1.png){ width="680" }

*Figure 8.6 of the book, larger.*

The website of our Class XI book has a page on which you follow one packet and its answer: [Follow a packet](https://ag999git.github.io/002-cbse-cs-class-11/unit-3/017-ch17-digital-footprints-and-netiquette/see-it-follow-a-packet/). Watch the two addresses. The step in which a name becomes a number comes in Chapter 9.

<script src="../../../assets/javascripts/ch08-net.js"></script>
