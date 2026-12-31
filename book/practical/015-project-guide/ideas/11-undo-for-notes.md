# Idea 11: Undo for notes, a start

*Chapter 15 · Section 15.3 · Idea 11 of Table 15.3 (for anyone who keeps notes; Chapters 5, 7). Steps 1 and 2 of its plan on [Twelve ideas](../twelve-ideas.md#11-undo-for-notes) are written and run here; every other part is yours. Every output was made by running the program with Python 3.12.*

!!! warning "A start, not a project"
    This page solves only the first two steps, so that you see how a project begins. The marks are for your own work (section 15.1): change the idea for a real user you have met, write every other step yourself, and say in the report (heading 8, Sources) that you started from this page.

**Downloads.** [undo_for_notes_start.py](../../../assets/project/ideas/11-undo-for-notes/undo_for_notes_start.py){ download="undo_for_notes_start.py" }, [Notes.txt](../../../assets/project/ideas/11-undo-for-notes/Notes.txt){ download="Notes.txt" }. Put them in one folder and run the program (F5 in IDLE).

## Step 1

`load()` reads the lines of `Notes.txt` into a list and `save()` writes the list back with `"w"`; `show()` prints the notes with their numbers.

## Step 2

`add_note()` pushes a copy of the list (`notes[:]`) before it changes anything; `undo()` pops the last copy, saves it and gives it back. The stack is Chapter 7's list with `append()` and `pop()`.

## The start program

Steps 1 and 2 in full, with the menu. The choices not written yet say so.

```python
# Undo for notes: a start for the project (section 15.3)
# Steps 1 and 2 of the plan are done; the rest is your own work.
# Notes.txt: one note a line. While the program runs, a stack
# (a list) keeps a copy of the notes before each change.

FILE = "Notes.txt"

# ---- Step 1: read the notes into a list, and write them back
def load():
    """The notes of the file, one a line, in a list."""
    notes = []
    with open(FILE) as f:
        for line in f:
            notes.append(line.rstrip("\n"))
    return notes

def save(notes):
    """Write the list back to the file, one note a line."""
    with open(FILE, "w") as f:          # "w": the file made new
        for note in notes:
            f.write(note + "\n")

def show(notes):
    """Print the notes with their numbers."""
    for i in range(len(notes)):
        print(i + 1, notes[i])

# ---- Step 2: a copy pushed before a change; Undo pops it
def add_note(notes, stack):
    """Push a copy of the notes, then add one."""
    stack.append(notes[:])              # push: the notes as they were
    note = input("Note: ")
    notes.append(note)
    save(notes)

def undo(notes, stack):
    """Pop the notes as they were before the last change."""
    if len(stack) == 0:                 # the stack is empty
        print("Nothing to undo")
        return notes
    notes = stack.pop()                 # pop: the last copy pushed
    save(notes)
    print("Undone")
    return notes

# ---- the menu: choice 2 is yours to write (push first!)
notes = load()
stack = []                              # the copies, newest on top
while True:
    print("1 Add a note  2 Delete a note  3 Undo  4 Show  5 Exit")
    choice = input("Choice: ")
    if choice == "1":
        add_note(notes, stack)
    elif choice == "3":
        notes = undo(notes, stack)
    elif choice == "4":
        show(notes)
    elif choice == "2":
        print("Not written yet: this part is yours")
    elif choice == "5":
        break
    else:
        print("Choose 1 to 5")
```

## A run

What was typed is shown after each prompt, as on the screen.

```text
1 Add a note  2 Delete a note  3 Undo  4 Show  5 Exit
Choice: 4
1 Buy a kurta for Diwali
2 Return the library book
1 Add a note  2 Delete a note  3 Undo  4 Show  5 Exit
Choice: 1
Note: Pay the phone bill
1 Add a note  2 Delete a note  3 Undo  4 Show  5 Exit
Choice: 4
1 Buy a kurta for Diwali
2 Return the library book
3 Pay the phone bill
1 Add a note  2 Delete a note  3 Undo  4 Show  5 Exit
Choice: 3
Undone
1 Add a note  2 Delete a note  3 Undo  4 Show  5 Exit
Choice: 4
1 Buy a kurta for Diwali
2 Return the library book
1 Add a note  2 Delete a note  3 Undo  4 Show  5 Exit
Choice: 3
Nothing to undo
1 Add a note  2 Delete a note  3 Undo  4 Show  5 Exit
Choice: 5
```

`Notes.txt` after the run:

```text
Buy a kurta for Diwali
Return the library book
```

## The flowchart of `undo(notes, stack)`

Drawn from the program above, one box for each step, and walked box by box with the tests of the table below: it prints what `undo()` prints and leaves the same files. The orange path is the first test.

![Flowchart of undo(notes, stack)](../../../assets/images/ch15/c15-idea-11.png){ width="420" }

## The test table

Rows 1 to 5 test the start; each was run on its own from the data of the start. Run them yourself and fill in the last column; then add a row for each step you write, before you write the next one (section 15.2).

| | Test | Typed | Expected | Got |
|---|---|---|---|---|
| 1 | Show | `4 · 5` | Two notes, numbered | |
| 2 | Add a note | `1 · Pay the phone bill · 4 · 5` | A third note; the file has three lines | |
| 3 | Add, then Undo | `1 · Pay the phone bill · 3 · 4 · 5` | `Undone`; two notes again, in the file too | |
| 4 | Undo at the start | `3 · 5` | `Nothing to undo` | |
| 5 | Choice `2` | `2 · 5` | `Not written yet`: your Step 3 | |
| 6 | *Your Step 3* | | | |
| 7 | *Your Step 3* | | | |
| 8 | *Your Step 4* | | | |

## What is left for you

**The rest of the menu.** The whole menu of the plan is 1 Add a note · 2 Delete a note · 3 Undo · 4 Show · 5 Exit. Not written yet: *2 Delete a note*.

**Make it yours.** Redo, with a second stack.

Then write the report under the eight headings of section 15.4, and keep the test table with it.

---

**© Anurag Gupta. Not to be reproduced without permission.** From the online companion of *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 15, section 15.3.
