# Online for 9.2: break a cable

*Chapter 9 · section 9.2. Break any part of a bus, a star or a tree, and see who is cut off.*

## Break a cable {#break-a-cable}

Choose a shape. Then click on a cable or a switch: it breaks. Click on it again to repair it. You can break more than one part.

<div class="c11box" id="c09-break">
<noscript>This part needs JavaScript. The rest of the page works without it.</noscript>
</div>

**What to look for:** which **one** part stops the whole network? In a bus it is the main cable, and in a star it is the switch.

## Try these four {#try}

Say what will happen **before** you click.

**1.** **Bus.** Break the cable of Dave's computer. Repair it. Now break the main cable. What is the difference?

??? success "Answer"

    Dave's cable is used by Dave only, so only he is cut off. The main cable is used by everybody, so the whole network stops.

**2.** **Star.** How many cables must you break until nobody can reach anybody? And how many switches?

??? success "Answer"

    **Four cables:** then only one computer is still joined to the switch, and it has nobody to talk to. **One switch** is enough. That is why the switch is the weak point of a star.

**3.** **Tree.** Break the main cable. Can Carol still send a file to Dave? And to Grace?

??? success "Answer"

    To Dave: yes, through switch 1. To Grace: no, because the way to her goes over the main cable.

**4.** **Tree.** Repair everything. Then break switch 2. Who is cut off? How is this different from a broken switch in a star?

??? success "Answer"

    Grace, Heidi and Ivan are cut off. Carol, Dave and Frank go on working. In a star there is only one switch, so everybody stops.

## The three shapes in colour {#colour}

![Bus, star and tree; the cross marks the part whose failure does the most harm](../../assets/images/ch09/c09-col-topologies.png){ width="680" }

*Figure 9.2 of the book, in colour. The cross marks the part whose failure does the most harm.*

| Topology | The weak point | What still works when it breaks? |
| --- | --- | --- |
| **Bus** | the main cable | nothing |
| **Star** | the switch | nothing |
| **Tree** | the main cable (backbone) | each group by itself |

!!! note "For the exam: a broken main cable in a tree"

    The answer to one CBSE sample paper says that a break of the backbone "can bring down the entire network". Write both: *the groups are cut off from each other, so the network as a whole is broken; inside each group the switch still works.*

<script src="../../../assets/javascripts/ch09-net.js"></script>
