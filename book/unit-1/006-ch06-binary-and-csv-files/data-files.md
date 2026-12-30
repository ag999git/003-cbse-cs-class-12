# The data files of Chapter 6

*Chapter 6 · the whole chapter. Every file of the chapter, of its questions and of the online practice sets, to download, with the program that reads it.*

Every program of this chapter reads a file: `Customers.dat`, `Sales.csv` and the rest. To run a program, the file must be in the **same folder** as the program (Chapter 5, section 5.2).

- **A CSV file** you can type yourself in a text editor, as in the practical examination.
- **A binary file** cannot be typed: it is made by `pickle.dump()`. Download it here, or make it with the program of the book that creates it (section 6.3).

**All the files at once:** [ch06-data-files.zip](../../assets/data/ch06/ch06-data-files.zip) (29 files). Unzip it into the folder where you save the programs.

**One file:** right-click its link and choose "Save link as", keeping the name.

## The files of the book

| File | Holds | First used in the book |
| --- | :-: | --- |
| [`Customers.dat`](../../assets/data/ch06/Customers.dat) | 3 records | section 6.2, the program *load() four times* |
| [`Students.dat`](../../assets/data/ch06/Students.dat) | 3 records | section 6.5, the program *The practical* |
| [`Sales.csv`](../../assets/data/ch06/Sales.csv) | 4 lines | section 6.7, the program *Every row as a list* |
| [`Scores.dat`](../../assets/data/ch06/Scores.dat) | 3 records | Q12 |
| [`Gadgets.csv`](../../assets/data/ch06/Gadgets.csv) | 3 lines | Q13 |
| [`Quiz.csv`](../../assets/data/ch06/Quiz.csv) | 3 lines | Q14 |
| [`Clinic.csv`](../../assets/data/ch06/Clinic.csv) | 3 lines | Q15 |
| [`Gym.csv`](../../assets/data/ch06/Gym.csv) | 2 lines | Q16 |
| [`Cities.csv`](../../assets/data/ch06/Cities.csv) | 5 lines | Q17 |
| [`Bookings.csv`](../../assets/data/ch06/Bookings.csv) | 3 lines | Q18 |
| [`Survey.csv`](../../assets/data/ch06/Survey.csv) | 3 lines | Q20 |
| [`Bikes.csv`](../../assets/data/ch06/Bikes.csv) | 2 lines | Q21 |
| [`GIFTS.DAT`](../../assets/data/ch06/GIFTS.DAT) | 1 record | Q22 |
| [`STAFF.DAT`](../../assets/data/ch06/STAFF.DAT) | 3 records | Q23 |
| [`EVENTS.DAT`](../../assets/data/ch06/EVENTS.DAT) | 3 records | Q24 |
| [`TRAINERS.DAT`](../../assets/data/ch06/TRAINERS.DAT) | 2 records | Q27 |
| [`WORKSHOPS.DAT`](../../assets/data/ch06/WORKSHOPS.DAT) | 2 records | Q28 |
| [`CLUBS.DAT`](../../assets/data/ch06/CLUBS.DAT) | 3 records | Q30 |
| [`SHOWS.DAT`](../../assets/data/ch06/SHOWS.DAT) | 3 records | Q31 |
| [`CANDIDATES.DAT`](../../assets/data/ch06/CANDIDATES.DAT) | 2 records | Q32 |
| [`ITEMS.DAT`](../../assets/data/ch06/ITEMS.DAT) | 2 records | Q33 |

## The files of the online practice

| File | Holds | Used on |
| --- | :-: | --- |
| [`Goods.dat`](../../assets/data/ch06/Goods.dat) | 3 records | [Online for 6.3, Practice](more-6-3-create-add-show.md) |
| [`Books.dat`](../../assets/data/ch06/Books.dat) | 4 records | [Online for 6.4, Practice](more-6-4-search.md) |
| [`Tours.dat`](../../assets/data/ch06/Tours.dat) | 4 records | [Online for 6.4 and 6.5, Practice](more-6-4-search.md) |
| [`Marks.dat`](../../assets/data/ch06/Marks.dat) | 3 records | [Online for 6.5, Practice](more-6-5-update.md) |
| [`Staff.csv`](../../assets/data/ch06/Staff.csv) | 4 lines | [Online for 6.6, Practice](more-6-6-csv-and-writer.md) |
| [`Day.csv`](../../assets/data/ch06/Day.csv) | 6 lines | [Online for 6.7](more-6-7-csv-reader.md) |
| [`Marks.csv`](../../assets/data/ch06/Marks.csv) | 5 lines | [Online for 6.7, Practice](more-6-7-csv-reader.md) |
| [`Rentals.csv`](../../assets/data/ch06/Rentals.csv) | 4 lines | [Online for 6.7, Practice](more-6-7-csv-reader.md) |

**Two things to know.**

- A program that adds or updates changes its file: download the file again for a fresh copy. The `.dat` files are the same on every computer; the line ends of the CSV files are one byte, which `csv.reader()` reads the same on Windows.
- Open a `.dat` file only with `pickle.load()`, and only a file you trust (the 6.1 page says why). These files hold only lists, dictionaries, strings and numbers.

---

*Every output and every file on this page was made by running Python 3.12.0 on Windows, in a folder of its own.*
