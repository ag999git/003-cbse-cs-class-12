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
