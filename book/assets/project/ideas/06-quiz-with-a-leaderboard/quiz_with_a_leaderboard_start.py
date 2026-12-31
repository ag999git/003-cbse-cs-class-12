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
