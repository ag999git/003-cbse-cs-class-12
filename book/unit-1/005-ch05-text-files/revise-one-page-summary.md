---
robots: noindex
---

# Chapter 5: Files and text files: one-page summary

*Chapter 5 · Practise and revise. The whole chapter on one page: the ten points to learn by heart, the "In one line" sentences, the tables of 5.4, 5.6 and 5.8, the method of the text-file function, and what the papers ask. These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 5.*

## Ten points to learn by heart

- **Text file**: characters in lines, each (but perhaps the last) ended by `\n`. **Binary file**: bytes for a program.
- **Absolute path** from the drive; **relative path** from the working folder.
- **`open(name, mode)`**: gives a file object; the default mode is `r`.
- **`w`, `w+`** empty the file; **`a`, `a+`** write at the end; **`r`, `r+`** need the file.
- **`with`** closes the file by itself, even after an error.
- **`write(s)`** gives the length; **`writelines(L)`** gives `None`; neither adds `\n`.
- **`read()`** a string; **`readline()`** a line; **`readlines()`** a list; each keeps `\n`.
- **At the end of the file**: `''`, or `[]` for `readlines()`.
- **`tell()`**: the pointer's place in bytes; **`seek(0)`**: back to the start.
- **In a text file** only `seek(n)`, `seek(0, 1)` and `seek(0, 2)`.

## In one line

| Section | In one line |
| --- | --- |
| 5.1 Why files | a file keeps data after the program ends; a text file holds lines of characters that people can read, a binary file holds bytes that only a program can read, and a CSV file is a text file of comma-separated rows. |
| 5.2 Paths | an absolute path starts at the drive and works from anywhere; a relative path starts at the working folder (from IDLE, the program's folder); write a Windows path as `r"C:\Store\Stock.txt"` or with `/`. |
| 5.3 Opening and closing a file | `open(name, mode)` gives a file object, `r` is the default mode, and `close()` sends the buffer to the disk; a `with` block closes the file by itself, even after an error. |
| 5.4 The six modes | `r` reads a file that must exist, `w` empties or makes a file to write, `a` adds at the end; a `+` adds the other action, and only `w` and `w+` empty the file. |
| 5.5 Writing to a text file | `write()` writes one string and gives its length, `writelines()` writes a list of strings and gives `None`; neither adds a line end, and a number must be turned into a string by `str()` first. |
| 5.6 Reading | `read()` gives the rest of the file as one string, `readline()` the rest of one line, `readlines()` a list of lines; each keeps the line ends, and at the end of the file each gives an empty result. |
| 5.7 `seek()` and `tell()` | `tell()` gives the pointer's place in bytes from the start; `seek(offset, from)` moves it, and in a text file `from` 1 and 2 work only with an offset of 0. |
| 5.8 Working with the data in a text file | the text-file function opens the file, reads it as characters, words or lines, tests each piece in a loop, counts or displays the ones that pass, and then displays or returns the count. |


## The six modes (section 5.4)

| Mode | The file must exist? | What happens to its contents | The pointer starts at | Read? | Write? |
|:-:|---|---|---|:-:|:-:|
| `r` | yes: else `FileNotFoundError` | kept | the start | yes | no |
| `r+` | yes: else `FileNotFoundError` | kept; writing replaces from the pointer | the start | yes | yes |
| `w` | no: it is made | **emptied** | the start | no | yes |
| `w+` | no: it is made | **emptied** | the start | yes | yes |
| `a` | no: it is made | kept | the end | no | yes, at the end |
| `a+` | no: it is made | kept | the end | yes | yes, at the end |

## The ways to read (section 5.6, on `Stock.txt`)

| Call | What it gives | Its type | At the end of the file |
|---|---|---|---|
| `read()` | the rest of the file | `str` | `''` |
| `read(n)` | the next n characters at most | `str` | `''` |
| `readline()` | the rest of the current line, with its `\n` if it has one | `str` | `''` |
| `readline(n)` | at most n characters of the current line | `str` | `''` |
| `readlines()` | the rest of the lines, each with its `\n` | `list` of `str` | `[]` |
| `for line in f:` | one line on each turn, with its `\n` | `str` | the loop ends |

## The text-file function (section 5.8)

| The question is about | Read the file as | The loop | Each turn gives |
|---|---|---|---|
| characters: letters, digits, vowels, `@` | one string | `for ch in f.read():` | one character |
| words | a list of words | `for word in f.read().split():` | one word, without spaces or line ends |
| lines | the lines | `for line in f:` (or `f.readlines()`) | one line, with its `\n` |

- **Underline the last words of the question:** characters, words or lines. They choose the loop (Table 5.9).
- **Write the five steps:** open with `with`; read; loop; test; count or display. Then display or return the count.
- **Write the test from the question's words,** and check it on the example file: a line keeps its `\n`, a word from `split()` does not.
- **"Write and call"** means a call after the function, too.

## What the exam asks

| Topic | Typical question | Marks | How often |
|---|---|:-:|:-:|
| The text-file function | Count or display the lines, words or characters of a file that pass a test | 3 | ★★★ |
| Reading and the pointer | The output of `read(5)`, `readline(4)`, `read(3)`; the statement that goes back to the start; an invalid `seek()` | 1 | ★★ |
| The modes | `w` and `a`; `r+` and `w+`; the mode for a task | 2 | ★★ |
| `seek()` and `tell()` | Their purpose, the difference, an example | 1–2 | ★★ |
| Writing | `write()` and `writelines()`; numbers turned into strings; what a program leaves in a file | 1–2 | ★ |
| Kinds of file | Text and binary files; "a sequence of bytes" | 1–2 | ★ |

The stars: ★★★ asked in most papers, ★★ often, ★ sometimes.

**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 5.
