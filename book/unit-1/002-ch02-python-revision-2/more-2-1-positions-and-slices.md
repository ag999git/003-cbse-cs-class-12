# Online for 2.1: positions and slices

*Chapter 2 · section 2.1. The book has one figure and the three steps for a negative step; this page has twenty slices of the papers' kind, each worked out in the three steps, ten of them drawn*

![Positions and slices](../../assets/images/ch02/c02-positions-slices-v1.png){ width="680" }

*Figure 2.1 of the book, larger: one numbering for every sequence.*

## See it: Slice explorer

The interactive page **[See it: the Slice explorer](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/see-it-slice-explorer/)** of the Class XI site lets you choose a string, a start, a stop and a step, and shows which items Python takes, in order. It opens in the Class XI book's website.

## Practice: Negative steps

Twenty slices of the shape the papers ask most: a negative step, often from a negative start. For each, use the three steps of the book: **(1)** turn a negative start into `len + start`; **(2)** take the item there, then move by the step, taking each item on the way; **(3)** stop **before** the stop. Write your answer, then open it.

**1.** What is `print("Festive Offer"[-2::-2])`?

??? success "Answer"

    `ef vte`. `"Festive Offer"` has 13 characters (each space counts); the start -2 is position 13 − 2 = 11; it takes positions 11, 9, 7, 5, 3, 1; with no stop, it goes on to the first position.

    ![The slice "Festive Offer"[-2::-2]](../../assets/images/ch02/c02-web-slice-01.png){ width="680" }

    *The items taken by `"Festive Offer"[-2::-2]`, in the order taken.*

**2.** What is `print("Festive Offer"[-1:3:-3])`?

??? success "Answer"

    `rfe`. `"Festive Offer"` has 13 characters (each space counts); the start -1 is position 13 − 1 = 12; it takes positions 12, 9, 6; the next would be 3, which is past the stop 3, so the slice ends.

    ![The slice "Festive Offer"[-1:3:-3]](../../assets/images/ch02/c02-web-slice-02.png){ width="680" }

    *The items taken by `"Festive Offer"[-1:3:-3]`, in the order taken.*

**3.** What is `print("Kurta Set 2026"[-5::-1])`?

??? success "Answer"

    ` teS atruK`. `"Kurta Set 2026"` has 14 characters (each space counts); the start -5 is position 14 − 5 = 9; it takes positions 9, 8, 7, 6, 5, 4, 3, 2, 1, 0; with no stop, it goes on to the first position.

**4.** What is `print("Kurta Set 2026"[-1:5:-2])`?

??? success "Answer"

    `60 e`. `"Kurta Set 2026"` has 14 characters (each space counts); the start -1 is position 14 − 1 = 13; it takes positions 13, 11, 9, 7; the next would be 5, which is past the stop 5, so the slice ends.

    ![The slice "Kurta Set 2026"[-1:5:-2]](../../assets/images/ch02/c02-web-slice-04.png){ width="680" }

    *The items taken by `"Kurta Set 2026"[-1:5:-2]`, in the order taken.*

**5.** What is `print("SALE-SUMMER"[-3::-3])`?

??? success "Answer"

    `MSL`. `"SALE-SUMMER"` has 11 characters; the start -3 is position 11 − 3 = 8; it takes positions 8, 5, 2; with no stop, it goes on to the first position.

    ![The slice "SALE-SUMMER"[-3::-3]](../../assets/images/ch02/c02-web-slice-05.png){ width="680" }

    *The items taken by `"SALE-SUMMER"[-3::-3]`, in the order taken.*

**6.** What is `print("SALE-SUMMER"[::-2])`?

??? success "Answer"

    `RMU-LS`. `"SALE-SUMMER"` has 11 characters; with no start and a negative step, it starts at position 10; it takes positions 10, 8, 6, 4, 2, 0; with no stop, it goes on to the first position.

**7.** What is `print("Free Delivery"[-4:1:-4])`?

??? success "Answer"

    `vD`. `"Free Delivery"` has 13 characters (each space counts); the start -4 is position 13 − 4 = 9; it takes positions 9, 5; the next would be 1, which is past the stop 1, so the slice ends.

    ![The slice "Free Delivery"[-4:1:-4]](../../assets/images/ch02/c02-web-slice-07.png){ width="680" }

    *The items taken by `"Free Delivery"[-4:1:-4]`, in the order taken.*

**8.** What is `print("Order#4471"[-1:-6:-1])`?

??? success "Answer"

    `1744#`. `"Order#4471"` has 10 characters; the start -1 is position 10 − 1 = 9; the stop -6 is position 4; it takes positions 9, 8, 7, 6, 5; the next would be 4, which is past the stop 4, so the slice ends.

**9.** What is `print("Denim Jacket"[-6::-1])`?

??? success "Answer"

    `J mineD`. `"Denim Jacket"` has 12 characters (each space counts); the start -6 is position 12 − 6 = 6; it takes positions 6, 5, 4, 3, 2, 1, 0; with no stop, it goes on to the first position.

**10.** What is `print("Gift Card 500"[-1:2:-3])`?

??? success "Answer"

    `0 at`. `"Gift Card 500"` has 13 characters (each space counts); the start -1 is position 13 − 1 = 12; it takes positions 12, 9, 6, 3; the next would be 0, which is past the stop 2, so the slice ends.

    ![The slice "Gift Card 500"[-1:2:-3]](../../assets/images/ch02/c02-web-slice-10.png){ width="680" }

    *The items taken by `"Gift Card 500"[-1:2:-3]`, in the order taken.*

**11.** What is `print("Cotton Saree"[8:2:-2])`?

??? success "Answer"

    `a o`. `"Cotton Saree"` has 12 characters (each space counts); it takes positions 8, 6, 4; the next would be 2, which is past the stop 2, so the slice ends.

    ![The slice "Cotton Saree"[8:2:-2]](../../assets/images/ch02/c02-web-slice-11.png){ width="680" }

    *The items taken by `"Cotton Saree"[8:2:-2]`, in the order taken.*

**12.** What is `print("Track Pants"[-2:-9:-2])`?

??? success "Answer"

    `ta c`. `"Track Pants"` has 11 characters (each space counts); the start -2 is position 11 − 2 = 9; the stop -9 is position 2; it takes positions 9, 7, 5, 3; the next would be 1, which is past the stop 2, so the slice ends.

**13.** What is `print("Size Chart"[::-3])`?

??? success "Answer"

    `theS`. `"Size Chart"` has 10 characters (each space counts); with no start and a negative step, it starts at position 9; it takes positions 9, 6, 3, 0; with no stop, it goes on to the first position.

    ![The slice "Size Chart"[::-3]](../../assets/images/ch02/c02-web-slice-13.png){ width="680" }

    *The items taken by `"Size Chart"[::-3]`, in the order taken.*

**14.** What is `print("Size Chart"[-3:0:-1])`?

??? success "Answer"

    `ahC ezi`. `"Size Chart"` has 10 characters (each space counts); the start -3 is position 10 − 3 = 7; it takes positions 7, 6, 5, 4, 3, 2, 1; the next would be 0, which is past the stop 0, so the slice ends.

**15.** What is `print("Kurta"[1:4:-1])`?

??? success "Answer"

    an empty line (the empty string, `""`). `"Kurta"` has 5 characters; the step -1 walks left, but the stop is on the other side of the start, so nothing is taken, and there is no error.

    ![The slice "Kurta"[1:4:-1]](../../assets/images/ch02/c02-web-slice-15.png){ width="680" }

    *The items taken by `"Kurta"[1:4:-1]`, in the order taken.*

**16.** What is `print("Summer Camp"[-7:-2])`?

??? success "Answer"

    `er Ca`. `"Summer Camp"` has 11 characters (each space counts); the start -7 is position 11 − 7 = 4; the stop -2 is position 9; it takes positions 4, 5, 6, 7, 8; the next would be 9, which is past the stop 9, so the slice ends.

**17.** What is `print("Summer Camp"[-7:-2:2])`?

??? success "Answer"

    `e a`. `"Summer Camp"` has 11 characters (each space counts); the start -7 is position 11 − 7 = 4; the stop -2 is position 9; it takes positions 4, 6, 8; the next would be 10, which is past the stop 9, so the slice ends.

**18.** What is `print(['Tee', 'Cap', 'Bag', 'Belt', 'Tie'][-1::-2])`?

??? success "Answer"

    `['Tie', 'Bag', 'Tee']`. `['Tee', 'Cap', 'Bag', 'Belt', 'Tie']` has 5 items; the start -1 is position 5 − 1 = 4; it takes positions 4, 2, 0; with no stop, it goes on to the first position.

    ![The slice ['Tee', 'Cap', 'Bag', 'Belt', 'Tie'][-1::-2]](../../assets/images/ch02/c02-web-slice-18.png){ width="680" }

    *The items taken by `['Tee', 'Cap', 'Bag', 'Belt', 'Tie'][-1::-2]`, in the order taken.*

**19.** What is `print((36, 38, 40, 42, 44, 46)[-2:0:-2])`?

??? success "Answer"

    `(44, 40)`. `(36, 38, 40, 42, 44, 46)` has 6 items; the start -2 is position 6 − 2 = 4; it takes positions 4, 2; the next would be 0, which is past the stop 0, so the slice ends.

**20.** What is `print(['S', 'M', 'L', 'XL'][-1:-5:-1])`?

??? success "Answer"

    `['XL', 'L', 'M', 'S']`. `['S', 'M', 'L', 'XL']` has 4 items; the start -1 is position 4 − 1 = 3; the stop -5 is position -1; it takes positions 3, 2, 1, 0; the next would be -1, which is past the stop -1, so the slice ends.

## From the Class XI book

The Class XI book's own Exam Bytes and mistake boxes on positions and slices, in its words: [Exam Bytes](from-class-xi/exam-bytes.md#s2-1) and [common mistakes](from-class-xi/common-mistakes.md#s2-1).

## Class XI: Chapter 12

The Class XI book teaches all of this in full, and its online pages are kept: **[Class XI, Chapter 12: Strings](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/)**. The sections named in the book: [Online for 12.2: positions](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/more-12-2-indexing/), [Online for 12.6: slicing](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/012-ch12-strings/more-12-6-slicing/). Lists and tuples have the same positions and slices: Chapter 13, section 13.2, and Chapter 14, section 14.3.

## From Class XI

**From the Class XI book:** [its 4 Exam Bytes](from-class-xi/exam-bytes.md#s2-1), [its 2 common mistakes](from-class-xi/common-mistakes.md#s2-1) and [its 3 figures](from-class-xi/figures.md#s2-1) on the topics of this section, in the book's own words.

The Class XI pages on the topics of this section, to go deeper:

- **[Online for 13.2: positions and slices](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/013-ch13-lists/more-13-2-positions-and-slices/)**: the same rules on a list.
- **[Online for 14.3: positions, slices and operations](https://ag999git.github.io/002-cbse-cs-class-11/unit-2/014-ch14-tuples/more-14-3-positions-and-operations/)**: and on a tuple.

---

*Every output and every error message on this page was made by running Python 3.12.0.*
