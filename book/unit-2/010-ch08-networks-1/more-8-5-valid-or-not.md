# Online for 8.5: valid or not?

*Chapter 8 · section 8.5. Twenty addresses. Decide, and see the reason.*

## Valid or not? {#practice}

Is it a valid **IPv4** address? Ask the two questions of the book each time:

1. Are there exactly **four** numbers, with dots between them?
2. Is every number from **0 to 255**?

**1.** `192.168.10.4`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Valid"></p>

??? success "Answer"

    **Valid.** Four numbers, all from 0 to 255.

**2.** `192.168.10.400`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** 400 is more than 255.

**3.** `10.0.0.1`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Valid"></p>

??? success "Answer"

    **Valid.** Zeros are allowed: 0 is inside the range from 0 to 255.

**4.** `172.16.300.12`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** 300 is more than 255. Look at **every** number, not only at the first and the last.

**5.** `203.0.113`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** Only three numbers.

**6.** `255.255.255.0`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Valid"></p>

??? success "Answer"

    **Valid.** 255 is the largest number that is allowed.

**7.** `256.255.254.253`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** 256 is one too many. Eight bits can count from 0 to 255.

**8.** `8.8.8.8.8`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** Five numbers.

**9.** `1.2.3.4`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Valid"></p>

??? success "Answer"

    **Valid.** The numbers may be small.

**10.** `192,168,1,7`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** There are commas in the place of the dots.

**11.** `198.51.100.77`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Valid"></p>

??? success "Answer"

    **Valid.** Four numbers, all from 0 to 255.

**12.** `172.16.-4.9`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** No number can be less than 0.

**13.** `100.200.250.255`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Valid"></p>

??? success "Answer"

    **Valid.** Large numbers, but none above 255.

**14.** `192.168.1.A7`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** A letter has no place in an IPv4 address. Hexadecimal digits belong to IPv6 and to MAC addresses.

**15.** `19216815`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** One number without dots. It must have four parts.

**16.** `250.251.252.260`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** The last number, 260, is more than 255. The first three make you careless.

**17.** `9.99.199.249`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Valid"></p>

??? success "Answer"

    **Valid.** Every number is below 256.

**18.** `4A:0B:12:9F:33:C7`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** This is a **MAC address**: 12 hexadecimal digits with colons.

**19.** `2001:0DB8:0000:0000:0000:0000:0000:0042`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Not valid"></p>

??? success "Answer"

    **Not valid.** As an IPv4 address it is not valid. It is an **IPv6** address: 8 groups of hexadecimal digits.

**20.** `0.255.0.255`

<p class="c08pick" data-options="Valid|Not valid" data-answer="Valid"></p>

??? success "Answer"

    **Valid.** Both ends of the range, 0 and 255, are allowed.

## If you made a mistake {#mistakes}

- **You accepted 256, 260 or 300:** look once more at Figure 8.4 below. Eight bits cannot hold more than 255.
- **You refused 0 or 255:** both ends of the range are allowed.
- **You accepted three or five numbers:** count the dots. There must be **three**.

![The address 192.168.1.25 in four boxes of 8 bits](../../assets/images/ch08/c08-octets-v1.png){ width="680" }

*Figure 8.4 of the book, larger.*


<script src="../../../assets/javascripts/ch08-net.js"></script>
