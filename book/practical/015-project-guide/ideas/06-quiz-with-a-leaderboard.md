# Idea 6: Quiz with a leaderboard, a start

*Chapter 15 · Section 15.3 · Idea 6 of Table 15.3 (for a class quiz; Chapters 4, 5, 6). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#6-quiz-with-a-leaderboard) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [quiz_with_a_leaderboard_start.py](../../../assets/project/ideas/06-quiz-with-a-leaderboard/quiz_with_a_leaderboard_start.py){ download="quiz_with_a_leaderboard_start.py" }, [Questions.txt](../../../assets/project/ideas/06-quiz-with-a-leaderboard/Questions.txt){ download="Questions.txt" }. Put them in one folder and run the program (F5 in IDLE).

## Step 1

`questions()` reads `Questions.txt` and splits each line at `|` into a list of five strings: the question, three choices and the answer.

## Step 2

`play()` asks each question, counts the right answers (spaces and capitals do not matter), and adds `[name, score]` to `Scores.csv` with mode `"a"`; the first game makes the file.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
# Quiz with a leaderboard: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# Questions.txt: each line is a question, three choices and the
# answer, separated by |. Scores.csv: a row [name, score]
# for each game; play() makes the file the first time.
import csv

QUESTIONS = "Questions.txt"
SCORES = "Scores.csv"

# ---- Step 1: the questions of the file, as lists
def questions():
    """A list with one list for each line of the file."""
    out = []
    with open(QUESTIONS) as f:
        for line in f:
            out.append(line.rstrip("\n").split("|"))
    return out

# ---- Step 2: play the quiz, and keep the score
def play():
    """Ask every question; add the name and score to the file."""
    name = input("Your name: ")
    score = 0
    for q in questions():
        print(q[0])
        print("  ", q[1], "/", q[2], "/", q[3])
        answer = input("Answer: ")
        if answer.strip().lower() == q[4].lower():
            score = score + 1
    print(name, "scored", score)
    with open(SCORES, "a", newline="") as f:   # "a": at the end
        csv.writer(f).writerow([name, score])

# ---- the menu: choice 2 is yours to write
while True:
    print("1 Play  2 The top five  3 Exit")
    print("0 Show the questions (a test: take it out at the end)")
    choice = input("Choice: ")
    if choice == "1":
        play()
    elif choice == "0":
        for q in questions():
            print(q)
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "3":
        break
    else:
        print("Choose 0 to 3")
```

## A run

What was typed is shown after each prompt, as on the screen.

```text
1 Play  2 The top five  3 Exit
0 Show the questions (a test: take it out at the end)
Choice: 1
Your name: Ira
Which file mode adds at the end?
   r / w / a
Answer: a
What does pop() take?
   the first / the top / every one
Answer: the first
Ira scored 1
1 Play  2 The top five  3 Exit
0 Show the questions (a test: take it out at the end)
Choice: 1
Your name: Om
Which file mode adds at the end?
   r / w / a
Answer: a
What does pop() take?
   the first / the top / every one
Answer: the top
Om scored 2
1 Play  2 The top five  3 Exit
0 Show the questions (a test: take it out at the end)
Choice: 2
Not written yet: this part is yours
1 Play  2 The top five  3 Exit
0 Show the questions (a test: take it out at the end)
Choice: 3
```

`Questions.txt` after the run:

```text
Which file mode adds at the end?|r|w|a|a
What does pop() take?|the first|the top|every one|the top
```

`Scores.csv` after the run:

```text
Ira,1
Om,2
```

## The flowchart of `play()`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `play()` prints and leaves the same files. The orange path is the first test.

![Flowchart of play()](../../../assets/images/ch15/c15-idea-06.png){ width="420" }

## The test table

Rows 1 to 4 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | Show the questions | `0 · 3` | Two lists of five strings | |
| 2 | Ira: both right | `1 · Ira · a · the top · 3` | `Ira scored 2`; a row `Ira,2` | |
| 3 | Answer ` The Top` (spaces, capitals) | `1 · Om · w ·  The Top · 3` | `Om scored 1` | |
| 4 | Choice `2` | `2 · 3` | `Not written yet`: your Step 3 | |
| 5 | *Your Step 3* | | | |
| 6 | *Your Step 3* | | | |
| 7 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Play · 2 The top five · 3 Exit. Not written yet: *2 The top five*.

**Make it yours.** A time limit for each answer, and the questions in a random order (`random.shuffle()`).

Then take out the test choice `0` of the menu, write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
