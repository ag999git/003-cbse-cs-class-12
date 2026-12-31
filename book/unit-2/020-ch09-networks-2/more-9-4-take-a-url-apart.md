# Online for 9.4: take a URL apart

*Chapter 9 · section 9.4. Cut an address into its parts, and follow a click to the page.*

## Interactive: take a URL apart {#url}

Type an address, or choose one. The page shows its parts. What you type stays in your browser; nothing is sent or stored.

<div class="c11box" id="c09-url">
<noscript>This part needs JavaScript. The rest of the page works without it.</noscript>
</div>

**What to look for:** the domain name ends at the first single slash. Everything after it is the path.

![The parts of a URL](../../assets/images/ch09/c09-col-url.png){ width="680" }

*Figure 9.6 of the book, in colour. The colours are the same as in the boxes above.*

### Change one part

Here is the page of the store once more: `https://www.example.com/shirts/blue.html`. In each question one thing has been changed. What opens now?

**1.** `https://www.example.com/shirts/red.html`

<p class="c08pick" data-options="another website|another page of this website|the same page" data-answer="another page of this website"></p>

??? success "Answer"

    **another page of this website.** Only the path is different. The domain name is the same, so it is the same website.

**2.** `https://www.example.org/shirts/blue.html`

<p class="c08pick" data-options="another website|another page of this website|the same page" data-answer="another website"></p>

??? success "Answer"

    **another website.** `.org` in the place of `.com`: this is another domain name. That the path looks the same does not matter.

**3.** `https://www.example.com/`

<p class="c08pick" data-options="another website|another page of this website|the same page" data-answer="another page of this website"></p>

??? success "Answer"

    **another page of this website.** The path is gone. The web server sends the home page of the same website.

**4.** `http://www.example.com/shirts/blue.html`

<p class="c08pick" data-options="another website|another page of this website|the same page" data-answer="the same page"></p>

??? success "Answer"

    **the same page.** Only the protocol is different: HTTP, without encryption. The domain name and the path are the same. *Today many websites then change over to HTTPS by themselves.*

**What to remember:** a new path → another page. A new domain name → another website.

## Visualise: from the click to the page {#click}

Alice wants to see the blue shirt. Go through the steps with **Next**. Then do it again with a spelling mistake in the name.

<div class="c11box" id="c09-click">
<noscript>This part needs JavaScript. The rest of the page works without it.</noscript>
</div>

**What to look for:** two different computers answer. The DNS server knows only the **number**. The web server has the **page**.

??? success "And if the mistake is in the path, not in the name? Does the web server get the request?"

    Yes. The DNS server only looks at the **name**, and the name is right. The web server gets the request, but it has no page with this path. It answers that the page was not found.

## HTML and XML in colour {#html-xml}

![The same product in HTML and in XML](../../assets/images/ch09/c09-col-html-xml.png){ width="680" }

*Figure 9.8 of the book, in colour. HTML shows the shirt; XML carries its data to other programs.*

## Read: the Internet of Things {#iot}

<div class="syl-box syl-box--further" markdown="1">
<p class="syl-box__label">Not needed for the exam</p>

This is for reading only. It is not in the syllabus, and none of the ten recent papers asks about it.

In the evening Judy is on the way home. She opens a program on her phone and switches on the light and the fan. At the door, the lock knows her phone and opens.

The light, the fan and the lock are not computers. But each of them has a small network card inside, so it can send and receive data like a computer. This is the **Internet of Things** (IoT): everyday things that are joined to a network and can be watched or controlled from far away.

You know everything that is needed for it: a **Wi-Fi card** in the thing, the **router** of the house, the **Internet**, and a **server** that passes Judy's command on.

**One question to think about:** a door lock on the Internet is useful. But what if somebody else learns the password? Things on a network need the same care as computers.

</div>

<script src="../../../assets/javascripts/ch08-net.js"></script>

<script src="../../../assets/javascripts/ch09-net.js"></script>
