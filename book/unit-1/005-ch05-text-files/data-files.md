# The data files of Chapter 5

*Chapter 5 · the whole chapter. Every file of the chapter and of its questions, to download, with the program of the book that reads it.*

Every program of this chapter reads a file that the book shows in a box: `Stock.txt`, `Motto.txt`, `Notice.txt` and the rest. To run a program, the file must be in the **same folder** as the program (section 5.2). You can type each file yourself in a text editor, as you will in the practical examination; or download it here.

**All the files at once:** [ch05-data-files.zip](../../assets/data/ch05/ch05-data-files.zip) (25 files). Unzip it into the folder where you save the programs.

**One file:** open its link, then save the page as a file with the same name (in most browsers, right-click the link and choose "Save link as").

| File | Lines | First used in the book |
| --- | :-: | --- |
| [`Stock.txt`](../../assets/data/ch05/Stock.txt) | 3 | section 5.3, the program *Open read close* |
| [`Note.txt`](../../assets/data/ch05/Note.txt) | 1 | section 5.4, the program *r+ writes over* |
| [`Motto.txt`](../../assets/data/ch05/Motto.txt) | 2 | section 5.8, the program *Practical 1* |
| [`Sale.txt`](../../assets/data/ch05/Sale.txt) | 2 | section 5.8, the program *Practical 2* |
| [`Items.txt`](../../assets/data/ch05/Items.txt) | 5 | section 5.8, the program *Practical 3* |
| [`Notice.txt`](../../assets/data/ch05/Notice.txt) | 4 | Q14 |
| [`Words.txt`](../../assets/data/ch05/Words.txt) | 2 | Q15 |
| [`Offers.txt`](../../assets/data/ch05/Offers.txt) | 2 | Q16 |
| [`Posts.txt`](../../assets/data/ch05/Posts.txt) | 4 | Q17 |
| [`Help.txt`](../../assets/data/ch05/Help.txt) | 4 | Q18 |
| [`Report.txt`](../../assets/data/ch05/Report.txt) | 2 | Q19 |
| [`Reviews.txt`](../../assets/data/ch05/Reviews.txt) | 4 | Q20 |
| [`Bill.txt`](../../assets/data/ch05/Bill.txt) | 2 | Q21 |
| [`Feedback.txt`](../../assets/data/ch05/Feedback.txt) | 3 | Q22 |
| [`Range.txt`](../../assets/data/ch05/Range.txt) | 2 | Q23 |
| [`AppLog.txt`](../../assets/data/ch05/AppLog.txt) | 5 | Q24 |
| [`Offer.txt`](../../assets/data/ch05/Offer.txt) | 2 | Q25 |
| [`Messages.txt`](../../assets/data/ch05/Messages.txt) | 4 | Q26 |
| [`Tagline.txt`](../../assets/data/ch05/Tagline.txt) | 2 | Q27 |
| [`Emails.txt`](../../assets/data/ch05/Emails.txt) | 2 | Q28 |
| [`Catalogue.txt`](../../assets/data/ch05/Catalogue.txt) | 2 | Q29 |
| [`Course.txt`](../../assets/data/ch05/Course.txt) | 2 | Q30 |
| [`Stories.txt`](../../assets/data/ch05/Stories.txt) | 4 | Q31 |
| [`History.txt`](../../assets/data/ch05/History.txt) | 5 | Q32 |
| [`News.txt`](../../assets/data/ch05/News.txt) | 2 | Q34 |

**Two things to know.**

- The files here end each line with one byte, as on Linux and Colab. Python reads them the same way on Windows: only `tell()` and the file's size in bytes differ from the book's Windows numbers (the 5.7 page). A file you type and save on Windows has two-byte line ends, as in the book.
- A file whose last line has no line end is kept that way, as the book shows it. To make a fresh copy of a file a program has changed (5.5 writes over `Stock.txt`), download it again.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
