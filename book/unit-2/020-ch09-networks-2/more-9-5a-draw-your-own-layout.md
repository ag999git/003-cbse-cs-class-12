# Draw your own layout

*Chapter 9 · section 9.5. Draw the cables of a campus yourself. The page tells you what your layout can do.*

## Draw and break {#draw}

These are the five campuses of the book, not drawn to scale. Every grey line is a **possible** cable. Click on the lines that you want to draw; click again to take one away.

<div class="c11box" id="c09-layout" data-campus="[{&quot;name&quot;: &quot;The clothing brand (9.5)&quot;, &quot;pcs&quot;: {&quot;Store&quot;: 120, &quot;Office&quot;: 40, &quot;Studio&quot;: 30, &quot;Warehouse&quot;: 25}, &quot;m&quot;: [[&quot;Store&quot;, &quot;Office&quot;, 60], [&quot;Store&quot;, &quot;Studio&quot;, 80], [&quot;Store&quot;, &quot;Warehouse&quot;, 130], [&quot;Office&quot;, &quot;Studio&quot;, 50], [&quot;Studio&quot;, &quot;Warehouse&quot;, 90], [&quot;Office&quot;, &quot;Warehouse&quot;, 135]]}, {&quot;name&quot;: &quot;The hospital (Q38)&quot;, &quot;pcs&quot;: {&quot;Reception&quot;: 130, &quot;Wards&quot;: 60, &quot;Laboratory&quot;: 25, &quot;Pharmacy&quot;: 40}, &quot;m&quot;: [[&quot;Reception&quot;, &quot;Wards&quot;, 50], [&quot;Reception&quot;, &quot;Laboratory&quot;, 120], [&quot;Reception&quot;, &quot;Pharmacy&quot;, 110], [&quot;Wards&quot;, &quot;Laboratory&quot;, 80], [&quot;Wards&quot;, &quot;Pharmacy&quot;, 70], [&quot;Laboratory&quot;, &quot;Pharmacy&quot;, 110]]}, {&quot;name&quot;: &quot;The animal care centre (Q39)&quot;, &quot;pcs&quot;: {&quot;Office&quot;: 15, &quot;Clinic&quot;: 45, &quot;Shelter&quot;: 20, &quot;Training&quot;: 18}, &quot;m&quot;: [[&quot;Office&quot;, &quot;Clinic&quot;, 65], [&quot;Office&quot;, &quot;Shelter&quot;, 60], [&quot;Office&quot;, &quot;Training&quot;, 70], [&quot;Clinic&quot;, &quot;Shelter&quot;, 100], [&quot;Clinic&quot;, &quot;Training&quot;, 50], [&quot;Shelter&quot;, &quot;Training&quot;, 125]]}, {&quot;name&quot;: &quot;The publishing house (Q40)&quot;, &quot;pcs&quot;: {&quot;Editing&quot;: 105, &quot;Design&quot;: 70, &quot;Printing&quot;: 45, &quot;Studio&quot;: 15}, &quot;m&quot;: [[&quot;Editing&quot;, &quot;Design&quot;, 55], [&quot;Editing&quot;, &quot;Printing&quot;, 90], [&quot;Editing&quot;, &quot;Studio&quot;, 50], [&quot;Design&quot;, &quot;Printing&quot;, 55], [&quot;Design&quot;, &quot;Studio&quot;, 47], [&quot;Printing&quot;, &quot;Studio&quot;, 45]]}, {&quot;name&quot;: &quot;The college (Q41)&quot;, &quot;pcs&quot;: {&quot;Classes&quot;: 500, &quot;Hostel&quot;: 140, &quot;Sports&quot;: 45, &quot;Office&quot;: 30}, &quot;m&quot;: [[&quot;Office&quot;, &quot;Classes&quot;, 55], [&quot;Office&quot;, &quot;Hostel&quot;, 100], [&quot;Office&quot;, &quot;Sports&quot;, 85], [&quot;Classes&quot;, &quot;Hostel&quot;, 45], [&quot;Classes&quot;, &quot;Sports&quot;, 115], [&quot;Hostel&quot;, &quot;Sports&quot;, 145]]}]">
<noscript>This part needs JavaScript. The rest of the page works without it.</noscript>
</div>

**What to look for:** the repeater depends on **your** lines, not on the table of distances.

## Try these five {#try}

**1.** **The clothing brand.** Draw a star from the Store. How many metres of cable do you need, and where is the repeater?

??? success "Answer"

    60 + 80 + 130 = 270 m. The repeater is on Store – Warehouse, because this line is 130 m long.

**2.** **The clothing brand.** Now find a layout with less cable and without a repeater.

??? success "Answer"

    Store – Office – Studio – Warehouse: 60 + 50 + 90 = 200 m. No line is longer than 100 m.

**3.** Choose *Break a line* and break Store – Office in this short layout. Who loses the server? Then do the same in the star.

??? success "Answer"

    In the short layout all three others lose the server: Office, Studio and Warehouse. In the star only the Office loses it. The short layout is cheaper, and the star is safer.

**4.** **The hospital.** Are the repeaters of the star needed in the shortest layout too?

??? success "Answer"

    No. The star has two lines above 100 m: 120 m and 110 m. The shortest layout goes over the Wards, 50 + 70 + 80 = 200 m, and its longest line is 80 m.

**5.** **The college.** Draw **four** lines. What do you gain, and what does it cost?

??? success "Answer"

    Three lines are enough for four blocks. A fourth line costs more cable. But if the four lines form a ring, any one of them can break, and every block still reaches the server.

!!! tip "In the exam"

    Draw the **star** from the block with the server. It is quick, it is always accepted, and you cannot forget a block.

<script src="../../../assets/javascripts/ch09-net.js"></script>
