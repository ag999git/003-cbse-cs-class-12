---
robots: noindex
---

# Chapter 6: Binary files and CSV files: glossary

*Chapter 6 · Practise and revise. The 18 words of the "New words" lists, in alphabetical order, with the section that teaches each. The six binary modes are in the table of the [one-page summary](revise-one-page-summary.md) and on the [flashcards](flashcards.md). These are the book's own words, from *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 6.*

| Word | Meaning | Section |
| --- | --- | :-: |
| **Append** | add records at the end of a file, with `ab`; the records already in it stay. | 6.3 |
| **Binary mode** | a mode with `b`, such as `rb` or `wb`: the file is read and written as bytes, not as characters. | 6.1 |
| **Create** | make a new file of records, with `wb`; a file of that name that was there is emptied first. | 6.3 |
| **Delimiter** | the character between the fields: in a CSV file, the comma. | 6.6 |
| **`EOFError`** | the error `load()` raises when no object is left to read (EOF: end of file). | 6.2 |
| **Field** | one value of a row, such as the item of an order. | 6.6 |
| **Flag** | a variable, such as `found`, that starts `False` and becomes `True` when something happens; tested after the loop. | 6.4 |
| **Header row** | the first row, with the names of the columns, such as `order_id,item,qty,amount`. | 6.6 |
| **In place** | written over the old bytes, at the same place in the file. | 6.5 |
| **`next(reader)`** | takes the next row from the reader; used once before the loop, it skips the header row. | 6.7 |
| **`pickle` module** | Python's module that pickles and unpickles; `import pickle` comes before its use. | 6.1 |
| **Pickling** (serialization) | turning a Python object, such as a list, into a stream of bytes that can be written to a file. | 6.1 |
| **Reader object** | what `csv.reader(f)` gives; a loop over it gives the rows of `f`, one list each. | 6.7 |
| **Record** | the data of one thing, kept together: here one customer, as the list `[cust_id, name, points]`. | 6.2 |
| **Search** | read every record and work only on those that pass a test, such as "points above 100". | 6.4 |
| **Unpickling** (deserialization) | turning those bytes back into a Python object equal to the first. | 6.1 |
| **Update** | to change a record that is already in a file, keeping the others as they are. | 6.5 |
| **Writer object** | what `csv.writer(f)` gives; its `writerow()` and `writerows()` write rows to the file `f`. | 6.6 |


**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, CBSE Class XII* (Trividya), Chapter 6.
