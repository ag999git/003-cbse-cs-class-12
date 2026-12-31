# Online for 9.3: which protocol?

*Chapter 9 · section 9.3. Watch three messages travel, then find the right protocol for twenty jobs.*

## Visualise: three messages at the same time {#three-messages}

Carol is busy. She calls Frank, sends an e-mail to Bob and opens a page of the store's website, all at the same time. Press **Next** and follow the three.

<div class="c11box" id="c09-three">
<noscript>This part needs JavaScript. The rest of the page works without it.</noscript>
</div>

**What to look for:** each job has its own protocol. The e-mail needs **two**: SMTP as long as it is being sent, and POP3 when Bob fetches it. Below them all, IP takes the packets of all three to the right address.

## The way of an e-mail in colour {#email}

![The way of an e-mail from Alice to Bob: SMTP sends it, POP3 fetches it](../../assets/images/ch09/c09-col-email.png){ width="680" }

*Figure 9.5 of the book, in colour: blue for sending, green for fetching.*

## Practice: match twenty jobs {#practice}

What is the **job**? Look for the words that tell you. Then choose one of the nine protocols.

<div class="c11box" id="c09-jobs" data-options="HTTP|HTTPS|FTP|SMTP|POP3|TCP/IP|PPP|VoIP|TELNET" markdown="1">

<div class="c09job" data-answer="SMTP" data-clue="an e-mail is sent" markdown="1">

**1.** Carol presses *Send*, and her e-mail goes to her mail server.

??? success "Answer"

    **SMTP.** SMTP sends an e-mail. It does not fetch it.

</div>

<div class="c09job" data-answer="HTTPS" data-clue="a website, and nobody must be able to read the data" markdown="1">

**2.** Dave pays for his train ticket on a website. Nobody must be able to read his card number on the way.

??? success "Answer"

    **HTTPS.** The S stands for *Secure*: the data is encrypted.

</div>

<div class="c09job" data-answer="VoIP" data-clue="talking over the Internet" markdown="1">

**3.** Judy talks to her sister in Canada over the Internet, without a telephone line.

??? success "Answer"

    **VoIP.** The voice travels in packets, like any other data.

</div>

<div class="c09job" data-answer="FTP" data-clue="files are copied from computer to computer" markdown="1">

**4.** A film studio copies 40 large video files to a computer in another city.

??? success "Answer"

    **FTP.** Copying files is the one job of FTP.

</div>

<div class="c09job" data-answer="POP3" data-clue="e-mails are collected from the mail server" markdown="1">

**5.** Heidi comes home and switches on her laptop. It collects the five e-mails that are waiting on the mail server.

??? success "Answer"

    **POP3.** Think of **P**OP3: **p**ick up.

</div>

<div class="c09job" data-answer="TELNET" data-clue="he logs in to a far-away computer and works on it" markdown="1">

**6.** Ivan sits in Jaipur. He logs in to a computer in Kochi, types commands and works on it as if he sat there.

??? success "Answer"

    **TELNET.** You type here, and the command runs there.

</div>

<div class="c09job" data-answer="PPP" data-clue="a direct connection between two devices" markdown="1">

**7.** A line joins exactly two routers. A protocol sets up the direct connection between them.

??? success "Answer"

    **PPP.** The name says it: *Point-to-Point*.

</div>

<div class="c09job" data-answer="HTTP" data-clue="a web page, not encrypted" markdown="1">

**8.** The browser asks a web server for a page about birds. The page is not encrypted.

??? success "Answer"

    **HTTP.** With encryption it would be HTTPS.

</div>

<div class="c09job" data-answer="TCP/IP" data-clue="packets in the right order" markdown="1">

**9.** A long message is cut into packets, and at the other end they are put in the right order.

??? success "Answer"

    **TCP/IP.** This is the part of TCP. IP finds the way.

</div>

<div class="c09job" data-answer="FTP" data-clue="files are uploaded to another computer" markdown="1">

**10.** A web designer has finished a website on her computer. She uploads all its files to the web server.

??? success "Answer"

    **FTP.** **A trap:** the word *web server* is there, but no page is opened. Files are copied.

</div>

<div class="c09job" data-answer="SMTP" data-clue="an e-mail is passed on, not fetched" markdown="1">

**11.** Two mail servers are in different countries. The first one passes an e-mail on to the second one.

??? success "Answer"

    **SMTP.** From server to server the e-mail is still being sent.

</div>

<div class="c09job" data-answer="HTTPS" data-clue="a page in the browser, in a secret code" markdown="1">

**12.** Grace looks at her bank account in the browser. The page comes to her in a secret code.

??? success "Answer"

    **HTTPS.** A page in a secret code means encrypted, and encrypted means HTTPS.

</div>

<div class="c09job" data-answer="VoIP" data-clue="they hear each other over the Internet" markdown="1">

**13.** Six managers in six cities hold a meeting over the Internet and hear each other.

??? success "Answer"

    **VoIP.** A meeting over the Internet is a call with more than two people.

</div>

<div class="c09job" data-answer="TCP/IP" data-clue="addresses for the packets" markdown="1">

**14.** Every device gets an address, and each packet finds its way to the right one.

??? success "Answer"

    **TCP/IP.** This is the part of IP, the *Internet Protocol*.

</div>

<div class="c09job" data-answer="PPP" data-clue="a line between two devices: the computer and the ISP" markdown="1">

**15.** A home computer is joined to its ISP by a telephone line and a modem. Which protocol sets up this connection?

??? success "Answer"

    **PPP.** One line, two ends: point to point.

</div>

<div class="c09job" data-answer="HTTP" data-clue="a link, a page, and others could read it" markdown="1">

**16.** Frank clicks on a link. A request goes to the web server, and the page comes back as plain text that others could read on the way.

??? success "Answer"

    **HTTP.** Request and response, without a secret code.

</div>

<div class="c09job" data-answer="POP3" data-clue="the program asks the mail server for e-mails" markdown="1">

**17.** An e-mail program asks the mail server: "Is there anything new for Alice?" The new e-mails come to her computer.

??? success "Answer"

    **POP3.** The one who **asks** for e-mails uses POP3.

</div>

<div class="c09job" data-answer="TELNET" data-clue="a far-away computer, text commands, no encryption" markdown="1">

**18.** A technician in the office starts a program on a computer in the warehouse, 300 km away. She types only text commands, and even her password is not encrypted.

??? success "Answer"

    **TELNET.** Because nothing is encrypted, TELNET is hardly used today.

</div>

<div class="c09job" data-answer="FTP" data-clue="many files are copied, after a name and a password" markdown="1">

**19.** A photographer gives a name and a password and then downloads 80 pictures, file by file, from the computer of a newspaper.

??? success "Answer"

    **FTP.** *Upload* or *download*: both directions are FTP.

</div>

<div class="c09job" data-answer="HTTPS" data-clue="a website, and the data must stay secret" markdown="1">

**20.** Oscar fills in a form with his address and his date of birth on a website. The data must stay secret.

??? success "Answer"

    **HTTPS.** A form with personal data should only be filled in on a page with `https`.

</div>

</div>

## Why is the word "download" not enough? {#download}

*Download* only means: something comes from another computer to yours. **What** comes decides the protocol.

| The question says | What comes? | Protocol |
| --- | --- | --- |
| "A web page is downloaded to the browser." | a web page | HTTP or HTTPS |
| "Files are downloaded from another computer." | files | FTP |
| "E-mails are downloaded from the mail server." | e-mails | POP3 |

So do not stop at *download*. Read on until you know what is downloaded.

## The laptop is asleep {#asleep}

At 9 in the morning Alice sends an e-mail to Bob. His laptop is switched off until 6 in the evening.

**1.** Does Alice get an error, because Bob's laptop is off?

??? success "Answer"

    No. Her e-mail does not go to the laptop. It goes to Bob's **mail server**, which is always on.

**2.** Where is the e-mail at noon?

??? success "Answer"

    On Bob's mail server. It waits there.

**3.** Which protocol brought it there, and which one brings it to the laptop in the evening?

??? success "Answer"

    **SMTP** brought it there. **POP3** brings it to the laptop, when the laptop asks for it.

**4.** Alice switches off her own computer at 10 in the morning. Does Bob still get the e-mail?

??? success "Answer"

    Yes. At 10 it was already on Bob's mail server. Alice's computer is no longer needed.


<script src="../../../assets/javascripts/ch09-net.js"></script>
