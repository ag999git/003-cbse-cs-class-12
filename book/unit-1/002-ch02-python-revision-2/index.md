# Chapter 2: Python revision 2

*The online pages of Chapter 2 of Computer Science with Python, CBSE Class XII. Each QR code of the chapter opens one of the section pages; the rest are for practice and revision.*

Chapter 2 revises the collections of Class XI that the board paper asks: positions and slices, strings, lists, tuples and dictionaries, and the modules `math`, `random` and `statistics`. The Class XI book teaches each of them in full; each section page here links to its Class XI chapter. Every page is for the examination unless it is tagged otherwise. Every output and every error message was made by running Python.

## Before you start: how much do you remember?

The eight lines at the start of the chapter. Write down what each prints, then open the answers.

| # | What is printed? | Revise |
|:-:|---|:-:|
| 1 | `print("Summer"[-1:1:-2])` | 2.1 |
| 2 | `print("the Truth".capitalize())` | 2.2 |
| 3 | `print("a-b--c".split("-"))` | 2.2 |
| 4 | `L = [3, 1, 2]; print(L.sort())` | 2.3 |
| 5 | `L = [1, 2]; L.append([3, 4]); print(len(L))` | 2.3 |
| 6 | `print(type((25)))` | 2.4 |
| 7 | `d = {"Cap": 299}; print(299 in d)` | 2.5 |
| 8 | `import random; print(random.randint(1, 1))` | 2.6 |

??? success "Answers"

    (1) `rm`, (2) `The truth`, (3) `['a', 'b', '', 'c']`, (4) `None`, (5) `3`, (6) `<class 'int'>`, (7) `False`, (8) `1`. Seven or eight right: read the chapter quickly and spend your time on the questions. Fewer: read the sections named for the ones you missed, slowly.

For thirty more, see the self-test under Practise and revise below.

## The sections

| Online page | Tag | In the book |
|---|---|---|
| [Online for 2.1: positions and slices, twenty negative steps](more-2-1-positions-and-slices.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 2.1 |
| [Online for 2.2: where `split()` and `partition()` cut, thirty methods with a trap](more-2-2-strings.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 2.2 |
| [Online for 2.3: a list after each method, thirty list outputs](more-2-3-lists.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 2.3 |
| [Online for 2.4: `+=` on a list and on a tuple, twenty tuple questions](more-2-4-tuples.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 2.4 |
| [Online for 2.5: a dictionary filled in a loop, thirty statements and outputs](more-2-5-dictionaries.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 2.5 |
| [Online for 2.6: the turns of the book's questions, fifteen possible outputs](more-2-6-modules.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 2.6 |

## Questions

| Online page | Tag | In the book |
|---|---|---|
| [93 questions with answers, by type](questions/index.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |

## Practise and revise

| Online page | Tag | In the book |
|---|---|---|
| [How much do you remember? Thirty lines](revise-self-test.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the start of the chapter |
| [One-page summary](revise-one-page-summary.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [The eight Exam Bytes and the Spot-the-error table](revise-exam-bytes.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Trace it yourself: eleven loops over strings, lists and dictionaries](practice-trace-it-yourself.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | Q27, Q28, Q33 |
| [The Colab notebook: every program, to run and change](practice-colab-notebook.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Flashcards](flashcards.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [Glossary](glossary.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |

## From the Class XI book

| Online page | Tag | In the book |
|---|---|---|
| [From the Class XI book: what is here](from-class-xi/index.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | the whole chapter |
| [The 52 Exam Bytes of Class XI Chapters 12 to 16](from-class-xi/exam-bytes.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 2.1 to 2.6 |
| [The 27 common mistakes of Class XI Chapters 12 to 16](from-class-xi/common-mistakes.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 2.1 to 2.6 |
| [32 figures of Class XI Chapters 12 to 16](from-class-xi/figures.md) | <span class="syl-tag syl-tag--syllabus">In syllabus</span> | 2.1 to 2.6 |

## Beyond the syllabus

For further study only: none of it is in the syllabus or the papers. The Class XI site has a page of more about each collection (comprehensions, sets, more ways to sort and search); this chapter adds nothing new to them.

| Class XI page | Tag | For |
|---|---|---|
| [More about strings: further study](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/beyond-more-about-strings/) | <span class="syl-tag syl-tag--further">Further study</span> | 2.2 |
| [More about lists: further study](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/013-ch13-lists/beyond-more-about-lists/) | <span class="syl-tag syl-tag--further">Further study</span> | 2.3 |
| [More about tuples: further study](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/014-ch14-tuples/beyond-more-about-tuples/) | <span class="syl-tag syl-tag--further">Further study</span> | 2.4 |
| [More about dictionaries: further study](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/015-ch15-dictionaries/beyond-more-about-dictionaries/) | <span class="syl-tag syl-tag--further">Further study</span> | 2.5 |
