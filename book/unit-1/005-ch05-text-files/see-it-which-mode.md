# See it: which mode?

*Chapter 5 · See it, section 5.4. Answer the questions of Figure 5.3 one at a time; see the mode they lead to, its path through the figure, and a program in that mode run on a real file, made by running Python when this page was made*

**How to use it.** Think of a job for a file: a new bill, a stock list to read, a log that grows. Answer each question with **Yes** or **No**. At the end the page shows:

- the mode, and the path through Figure 5.3 in orange, with its steps by number as the book numbers them;
- a short program in that mode, run on `Note.txt`, which holds one line, `Hello`: its screen and the file after it.

Then press **Start again** and try another job. All six modes can be reached; each by one path only.

<div class="ch03-lab" markdown="0">
<div id="m05-asked"></div>
<p id="m05-question"></p>
<p><button type="button" id="m05-yes">Yes</button> <button type="button" id="m05-no">No</button> <button type="button" id="m05-again">Start again</button></p>
<div id="m05-answer"></div>
<div id="m05-pics"></div>
</div>

<div class="c05-pic" id="m05-pic-w" markdown="1">

![Figure 5.3: the path to w](../../assets/images/ch05/c05-which-mode-v2-path-w.png){ width="560" }

*Figure 5.3, the path to `w`.*

</div>

<div class="c05-pic" id="m05-pic-wplus" markdown="1">

![Figure 5.3: the path to w+](../../assets/images/ch05/c05-which-mode-v2-path-wplus.png){ width="560" }

*Figure 5.3, the path to `w+`.*

</div>

<div class="c05-pic" id="m05-pic-r" markdown="1">

![Figure 5.3: the path to r](../../assets/images/ch05/c05-which-mode-v2-path-r.png){ width="560" }

*Figure 5.3, the path to `r`.*

</div>

<div class="c05-pic" id="m05-pic-rplus" markdown="1">

![Figure 5.3: the path to r+](../../assets/images/ch05/c05-which-mode-v2-path-rplus.png){ width="560" }

*Figure 5.3, the path to `r+`.*

</div>

<div class="c05-pic" id="m05-pic-a" markdown="1">

![Figure 5.3: the path to a](../../assets/images/ch05/c05-which-mode-v2-path-a.png){ width="560" }

*Figure 5.3, the path to `a`.*

</div>

<div class="c05-pic" id="m05-pic-aplus" markdown="1">

![Figure 5.3: the path to a+](../../assets/images/ch05/c05-which-mode-v2-path-aplus.png){ width="560" }

*Figure 5.3, the path to `a+`.*

</div>

<script id="m05-data" type="application/json">{"questions": {"2": {"text": "Keep what is in the file?", "yes": 3, "no": 4}, "3": {"text": "Write only at the end?", "yes": 6, "no": 5}, "4": {"text": "Read it as well?", "yes": 8, "no": 7}, "5": {"text": "Write it as well?", "yes": 10, "no": 9}, "6": {"text": "Read it as well?", "yes": 12, "no": 11}}, "leaves": {"7": "w", "8": "w+", "9": "r", "10": "r+", "11": "a", "12": "a+"}, "modes": {"r": {"steps": [[1, "Start", ""], [2, "Keep what is in the file?", "Yes"], [3, "Write only at the end?", "No"], [5, "Write it as well?", "No"], [9, "r: the file must exist", ""], [13, "Open it", ""]], "lines": ["# r: read only", "with open(\"Note.txt\", \"r\") as f:", "    print(repr(f.read()))"], "out": "'Hello\\n'", "after": "Hello\n", "note": "It reads the file; a `write()` here would throw `io.UnsupportedOperation`.", "pic": "r"}, "r+": {"steps": [[1, "Start", ""], [2, "Keep what is in the file?", "Yes"], [3, "Write only at the end?", "No"], [5, "Write it as well?", "Yes"], [10, "r+: the file must exist", ""], [13, "Open it", ""]], "lines": ["# r+: read and write, the file kept", "with open(\"Note.txt\", \"r+\") as f:", "    f.write(\"XY\")", "    f.seek(0)", "    print(repr(f.read()))"], "out": "'XYllo\\n'", "after": "XYllo\n", "note": "The write goes over the start of the file; `seek(0)` goes back to read it.", "pic": "rplus"}, "w": {"steps": [[1, "Start", ""], [2, "Keep what is in the file?", "No"], [4, "Read it as well?", "No"], [7, "w: empties the file", ""], [13, "Open it", ""]], "lines": ["# w: write only, the file emptied", "with open(\"Note.txt\", \"w\") as f:", "    f.write(\"XY\")", "print(\"Written\")"], "out": "Written", "after": "XY", "note": "`Hello` is gone as soon as the file is opened; a `read()` here would throw `io.UnsupportedOperation`.", "pic": "w"}, "w+": {"steps": [[1, "Start", ""], [2, "Keep what is in the file?", "No"], [4, "Read it as well?", "Yes"], [8, "w+: empties the file", ""], [13, "Open it", ""]], "lines": ["# w+: write and read, the file emptied", "with open(\"Note.txt\", \"w+\") as f:", "    f.write(\"XY\")", "    f.seek(0)", "    print(repr(f.read()))"], "out": "'XY'", "after": "XY", "note": "The file is emptied, then written; `seek(0)` goes back to read what was written.", "pic": "wplus"}, "a": {"steps": [[1, "Start", ""], [2, "Keep what is in the file?", "Yes"], [3, "Write only at the end?", "Yes"], [6, "Read it as well?", "No"], [11, "a: adds at the end", ""], [13, "Open it", ""]], "lines": ["# a: write at the end only", "with open(\"Note.txt\", \"a\") as f:", "    f.write(\"XY\")", "print(\"Written\")"], "out": "Written", "after": "Hello\nXY", "note": "`XY` goes after `Hello` and its line end; a `read()` here would throw `io.UnsupportedOperation`.", "pic": "a"}, "a+": {"steps": [[1, "Start", ""], [2, "Keep what is in the file?", "Yes"], [3, "Write only at the end?", "Yes"], [6, "Read it as well?", "Yes"], [12, "a+: adds at the end", ""], [13, "Open it", ""]], "lines": ["# a+: write at the end, and read", "with open(\"Note.txt\", \"a+\") as f:", "    f.write(\"XY\")", "    f.seek(0)", "    print(repr(f.read()))"], "out": "'Hello\\nXY'", "after": "Hello\nXY", "note": "The write goes to the end; `seek(0)` lets `read()` start at the beginning.", "pic": "aplus"}}, "before": "Hello\n"}</script>
<script>document.addEventListener("DOMContentLoaded", function () { var d = JSON.parse(document.getElementById("m05-data").textContent); Ch05.modePage(d); });</script>

*Only `w` and `w+` empty the file; only `r` and `r+` need it to be there already. The `+` always means "read and write".*

*Back to [Online for 5.4](more-5-4-the-six-modes.md).*

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
