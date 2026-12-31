# Online for 8.4: capacity and time

*Chapter 8 · section 8.4. Change the file or the line and see the time. Then do twelve sums, each with its steps.*

## How long will it take? {#time}

Choose the size of a file and the speed of a line. The two steps are those of the worked example in the book.

<div class="c11box" id="c08-time">
<noscript>This part needs JavaScript. The sums below work without it.</noscript>
</div>

**What to look for**

- **Twice the speed, half the time.** Twice the file, twice the time.
- **The step that is often forgotten is the first one.** The file is measured in **bytes**, the line in **bits**. Without "× 8" your answer is eight times too small.
- In real life it takes a little longer: other people use the same line, and the packets carry addresses too.

## Practice: twelve sums {#practice}

This book uses 1000: 1 kbps = 1000 bps. Where NCERT's 1024 gives another answer, both are shown.

### Units

**1.** How many bits per second are 8 Mbps?

??? success "Answer"

    8 × 1000 × 1000 = **8,000,000 bps**.

    With 1024: 8 × 1024 × 1024 = 8,388,608 bps.

**2.** Write 2500 kbps in Mbps.

??? success "Answer"

    From a small unit to a larger one, divide: 2500 ÷ 1000 = **2.5 Mbps**.

    With 1024: 2500 ÷ 1024 = 2.44 Mbps.

**3.** An office changes from a line of 300 Mbps to one of 3 Gbps. How many times as fast is the new line?

??? success "Answer"

    First the same unit: 3 Gbps = 3 × 1000 = 3000 Mbps. Then 3000 ÷ 300 = **10 times**.

    With 1024: 3072 ÷ 300 = about 10.2 times.

### Bandwidth

**4.** A line carries all frequencies from 500 Hz to 4500 Hz. What is its bandwidth?

??? success "Answer"

    Highest − lowest = 4500 − 500 = **4000 Hz**, or 4 kHz.

**5.** FM radio uses the frequencies from 88 MHz to 108 MHz. How wide is this range?

??? success "Answer"

    108 − 88 = **20 MHz**.

**6.** A signal contains frequencies from 900 kHz to 2.4 MHz. What is its bandwidth?

??? success "Answer"

    **The units differ.** First the same unit: 2.4 MHz = 2400 kHz. Then 2400 − 900 = **1500 kHz**, or 1.5 MHz.

**7.** A channel has a bandwidth of 6 MHz. Its lowest frequency is 54 MHz. What is its highest?

??? success "Answer"

    Bandwidth = highest − lowest, so highest = lowest + bandwidth = 54 + 6 = **60 MHz**.

### Time and rate

**8.** A program of 25 MB is loaded over a line of 50 Mbps. How long does it take?

??? success "Answer"

    **Step 1.** 25 × 8 = 200 megabits.

    **Step 2.** 200 ÷ 50 = **4 seconds**.

**9.** How long does a film of 1.5 GB take on a line of 100 Mbps?

??? success "Answer"

    **Step 1.** 1.5 GB = 1500 MB, and 1500 × 8 = 12,000 megabits.

    **Step 2.** 12,000 ÷ 100 = **120 seconds**, which is 2 minutes.

**10.** A file of 90 MB arrives in 12 seconds. What is the data transfer rate?

??? success "Answer"

    **Step 1.** 90 × 8 = 720 megabits.

    **Step 2.** 720 ÷ 12 = **60 Mbps**.

**11.** A line of 40 Mbps is used for half a minute. How many megabytes arrive?

??? success "Answer"

    **Step 1.** Half a minute is 30 seconds: 40 × 30 = 1200 megabits.

    **Step 2.** This time from bits to bytes, so divide by 8: 1200 ÷ 8 = **150 MB**.

**12.** A report of 24 pages is sent in 8 seconds. A page has 2500 characters, and a character is 8 bits. Find the data transfer rate in kbps.

??? success "Answer"

    **Step 1.** All the bits: 24 × 2500 × 8 = 480,000 bits.

    **Step 2.** 480,000 ÷ 8 seconds = 60,000 bps = **60 kbps**.

**Three habits that save marks:** write the units in every line; bring both numbers to the same unit first; change bytes to bits before you divide.

<script src="../../../assets/javascripts/ch08-net.js"></script>
