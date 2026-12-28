---
robots: noindex
---

# From the Class XI book: the figures

*Chapter 2 · From the Class XI book. 32 figures of the Class XI chapters 12 to 16, for topics this chapter revises in words, from *Computer Science with Python, Class XI* (Trividya), the first book of this series. Each keeps its Class XI caption; a section or chapter number in it is one of the Class XI book. They are grouped by the section of this chapter that revises their topic.*

## 2.1 Sequences: positions and slices {#s2-1}

<figure markdown="span">
  ![The cut lines 0 to 14 between the characters of code = "TSH-BLU-M-0499", and four slices: two cuts each, and a step of 2 shown as hops](../../../assets/images/class-xi/c12-slicing-v1.png){ style="max-width:726px" }
  <figcaption>The cut lines 0 to 14 between the characters of <code>code = "TSH-BLU-M-0499"</code>, and four slices: two cuts each, and a step of 2 shown as hops<br><em>Class XI, Chapter 12 (Strings), section 12.6: Slicing.</em></figcaption>
</figure>

<figure markdown="span">
  ![A negative step on the positions of code: code[6:3:-1], code[-1:-5:-1] and code[::-1], each taken from right to left, the stop not taken](../../../assets/images/class-xi/c12-negstep-v5-2.png){ style="max-width:726px" }
  <figcaption>A negative step on the positions of <code>code</code>: <code>code[6:3:-1]</code>, <code>code[-1:-5:-1]</code> and <code>code[::-1]</code>, each taken from right to left, the stop not taken<br><em>Class XI, Chapter 12 (Strings), section 12.6: Slicing.</em></figcaption>
</figure>

<figure markdown="span">
  ![A negative step on L = [10, 20, … , 100]: L[7::-2], L[8:2:-2] and L[::-2], each taken from right to left, two places at a time, the stop not taken](../../../assets/images/class-xi/c13-negstep-v5-2.png){ style="max-width:726px" }
  <figcaption>A negative step on <code>L = [10, 20, … , 100]</code>: <code>L[7::-2]</code>, <code>L[8:2:-2]</code> and <code>L[::-2]</code>, each taken from right to left, two places at a time, the stop not taken<br><em>Class XI, Chapter 13 (Lists), section 13.2: Positions and slices.</em></figcaption>
</figure>

## 2.2 Strings {#s2-2}

<figure markdown="span">
  ![After line 2 the names code and old are tied to one string; after line 3 code is tied to a new string, and the old string is unchanged](../../../assets/images/class-xi/c12-name-moves-v5-2.png){ style="max-width:726px" }
  <figcaption>After line 2 the names <code>code</code> and <code>old</code> are tied to one string; after line 3 <code>code</code> is tied to a new string, and the old string is unchanged<br><em>Class XI, Chapter 12 (Strings), section 12.3: A string cannot change.</em></figcaption>
</figure>

<figure markdown="span">
  !["TSH-BLU-M".partition("-"): the first - splits; the second stays inside the part after; three strings](../../../assets/images/class-xi/c14-partition-v1.png){ style="max-width:539px" }
  <figcaption><code>"TSH-BLU-M".partition("-")</code>: the first <code>-</code> splits; the second stays inside the part after; three strings<br><em>Class XI, Chapter 14 (Tuples), section 14.8: <code>partition()</code>.</em></figcaption>
</figure>

## 2.3 Lists {#s2-3}

<figure markdown="span">
  ![Two names, wish and cart: (a) cart = ["Belt"] ties cart to a new list, and wish keeps the old one; (b) cart.append("Belt") changes the one list, and the change is seen through both names](../../../assets/images/class-xi/c13-two-ways-v1.png){ style="max-width:726px" }
  <figcaption>Two names, <code>wish</code> and <code>cart</code>: (a) <code>cart = ["Belt"]</code> ties <code>cart</code> to a new list, and <code>wish</code> keeps the old one; (b) <code>cart.append("Belt")</code> changes the one list, and the change is seen through both names<br><em>Class XI, Chapter 13 (Lists), section 13.4: Two names and copies.</em></figcaption>
</figure>

<figure markdown="span">
  ![cart.insert(1, "Belt"): "Jeans" and "Cap" move one place right; del cart[1]: the later items move one place left](../../../assets/images/class-xi/c13-shift-v1.png){ style="max-width:363px" }
  <figcaption><code>cart.insert(1, "Belt")</code>: <code>"Jeans"</code> and <code>"Cap"</code> move one place right; <code>del cart[1]</code>: the later items move one place left<br><em>Class XI, Chapter 13 (Lists), section 13.7: Functions and methods for lists.</em></figcaption>
</figure>

<figure markdown="span">
  ![append() adds the list [40, 50] as one item, a list inside the list: 4 items; extend() adds its items one by one: 5 items](../../../assets/images/class-xi/c13-append-extend-v2.png){ style="max-width:363px" }
  <figcaption><b><code>append()</code></b> adds the list <code>[40, 50]</code> as one item, a list inside the list: 4 items; <b><code>extend()</code></b> adds its items one by one: 5 items<br><em>Class XI, Chapter 13 (Lists), section 13.7: Functions and methods for lists.</em></figcaption>
</figure>

<figure markdown="span">
  ![L = [5, 2, 9, 2]: L.pop(2) and del L[2] remove the item at position 2, the 9; L.remove(2) removes the first item equal to 2, at position 1](../../../assets/images/class-xi/c13-pop-remove-del-v5-2.png){ style="max-width:726px" }
  <figcaption><code>L = [5, 2, 9, 2]</code>: <code>L.pop(2)</code> and <code>del L[2]</code> remove the item at position 2, the 9; <code>L.remove(2)</code> removes the first item equal to 2, at position 1<br><em>Class XI, Chapter 13 (Lists), section 13.7: Functions and methods for lists.</em></figcaption>
</figure>

<figure markdown="span">
  ![The list marks as a grid: rows 0 to 2, columns 0 to 2; row 1 shaded, marks[1][2] ringed](../../../assets/images/class-xi/c13-grid-v1.png){ style="max-width:363px" }
  <figcaption>The list <code>marks</code> as a grid: rows 0 to 2, columns 0 to 2; row 1 shaded, <code>marks[1][2]</code> ringed<br><em>Class XI, Chapter 13 (Lists), section 13.8: Nested lists.</em></figcaption>
</figure>

<figure markdown="span">
  ![Which method do I need? Start from what you want to do with the list](../../../assets/images/class-xi/c13-choose-v2.png){ style="max-width:726px" }
  <figcaption>Which method do I need? Start from what you want to do with the list<br><em>Class XI, Chapter 13 (Lists), section 13.10: Programs with lists.</em></figcaption>
</figure>

## 2.4 Tuples {#s2-4}

<figure markdown="span">
  ![A new tuple, not a changed one: (a) after marks = marks + (90,), marks is tied to a new tuple and old still shows the first; (b) for a list, marks += [90] changes the one list, and both names show 90](../../../assets/images/class-xi/c14-new-or-same-v1.png){ style="max-width:726px" }
  <figcaption>A new tuple, not a changed one: (a) after <code>marks = marks + (90,)</code>, <code>marks</code> is tied to a new tuple and <code>old</code> still shows the first; (b) for a list, <code>marks += [90]</code> changes the one list, and both names show 90<br><em>Class XI, Chapter 14 (Tuples), section 14.4: A tuple cannot change.</em></figcaption>
</figure>

<figure markdown="span">
  ![A list inside a tuple, t = (10, [20, 30], 40): (a) t[1].append(50) is allowed: the three slots of t stay and the list in slot 1 grows; (b) t[1] = [1] is refused: a slot cannot be given another value](../../../assets/images/class-xi/c14-list-inside-v5-2.png){ style="max-width:726px" }
  <figcaption>A list inside a tuple, <code>t = (10, [20, 30], 40)</code>: (a) <code>t[1].append(50)</code> is allowed: the three slots of <code>t</code> stay and the list in slot 1 grows; (b) <code>t[1] = [1]</code> is refused: a slot cannot be given another value<br><em>Class XI, Chapter 14 (Tuples), section 14.4: A tuple cannot change.</em></figcaption>
</figure>

<figure markdown="span">
  ![A tuple in descending order in three steps: T, then sorted(T, reverse=True), a list, then tuple(sorted(T, reverse=True)), a tuple; T unchanged](../../../assets/images/class-xi/c14-descending-v5-2.png){ style="max-width:726px" }
  <figcaption>A tuple in descending order in three steps: <code>T</code>, then <code>sorted(T, reverse=True)</code>, a list, then <code>tuple(sorted(T, reverse=True))</code>, a tuple; <code>T</code> unchanged<br><em>Class XI, Chapter 14 (Tuples), section 14.5: Functions and methods.</em></figcaption>
</figure>

<figure markdown="span">
  ![Names and items counted: (a) X, Y, Z = (10, 20, 30, 40) leaves the 40 without a name; (b) a, b, c = (1, 2) leaves c without an item](../../../assets/images/class-xi/c14-unpack-count-v5-2.png){ style="max-width:726px" }
  <figcaption>Names and items counted: (a) <code>X, Y, Z = (10, 20, 30, 40)</code> leaves the 40 without a name; (b) <code>a, b, c = (1, 2)</code> leaves <code>c</code> without an item<br><em>Class XI, Chapter 14 (Tuples), section 14.6: Tuple assignment.</em></figcaption>
</figure>

<figure markdown="span">
  ![students as a grid: rows are records, columns are fields; row 1 shaded, students[1][2] ringed](../../../assets/images/class-xi/c14-grid-v1.png){ style="max-width:396px" }
  <figcaption><code>students</code> as a grid: rows are records, columns are fields; row 1 shaded, <code>students[1][2]</code> ringed<br><em>Class XI, Chapter 14 (Tuples), section 14.7: Nested tuples.</em></figcaption>
</figure>

## 2.5 Dictionaries {#s2-5}

<figure markdown="span">
  ![A list reaches an item by its position; a dictionary reaches a value by its key](../../../assets/images/class-xi/c15-list-box-v3.png){ style="max-width:693px" }
  <figcaption>A list reaches an item by its position; a dictionary reaches a value by its key<br><em>Class XI, Chapter 15 (Dictionaries), section 15.1: Why a dictionary?.</em></figcaption>
</figure>

<figure markdown="span">
  ![prices before, after prices["Wallet"] = 399 (a new pair at the end) and after prices["Cap"] = 249 (the same place, a new value)](../../../assets/images/class-xi/c15-add-modify-v2.png){ style="max-width:682px" }
  <figcaption><code>prices</code> before, after <code>prices["Wallet"] = 399</code> (a new pair at the end) and after <code>prices["Cap"] = 249</code> (the same place, a new value)<br><em>Class XI, Chapter 15 (Dictionaries), section 15.4: Changing a dictionary.</em></figcaption>
</figure>

<figure markdown="span">
  ![Five ways to remove: what each does and what it gives back, each from the same dictionary](../../../assets/images/class-xi/c15-remove-v3.png){ style="max-width:704px" }
  <figcaption>Five ways to remove: what each does and what it gives back, each from the same dictionary<br><em>Class XI, Chapter 15 (Dictionaries), section 15.4: Changing a dictionary.</em></figcaption>
</figure>

<figure markdown="span">
  ![The dictionary prices taken apart: keys(), values() and items()](../../../assets/images/class-xi/c15-views-box-v2.png){ style="max-width:693px" }
  <figcaption>The dictionary <code>prices</code> taken apart: <code>keys()</code>, <code>values()</code> and <code>items()</code><br><em>Class XI, Chapter 15 (Dictionaries), section 15.5: Traversing a dictionary.</em></figcaption>
</figure>

<figure markdown="span">
  ![The tags after line 5: prices and same on one dictionary; sale on the copy](../../../assets/images/class-xi/c15-copy-tags-v1.png){ style="max-width:352px" }
  <figcaption>The tags after line 5: <code>prices</code> and <code>same</code> on one dictionary; <code>sale</code> on the copy<br><em>Class XI, Chapter 15 (Dictionaries), section 15.7: Copying a dictionary.</em></figcaption>
</figure>

<figure markdown="span">
  ![The dictionary marks of the program above: each roll number points to a record, a tuple; marks[103][1] read in two steps](../../../assets/images/class-xi/c15-record-v5-2.png){ style="max-width:726px" }
  <figcaption>The dictionary <code>marks</code> of the program above: each roll number points to a record, a tuple; <code>marks[103][1]</code> read in two steps<br><em>Class XI, Chapter 15 (Dictionaries), section 15.8: Records as values.</em></figcaption>
</figure>

<figure markdown="span">
  ![The counting pattern of count.py, lines 3 to 7, with its boxes numbered; under it the same in one line with get()](../../../assets/images/class-xi/c15-count-flow-v5-2.png){ style="max-width:726px" }
  <figcaption>The counting pattern of <code>count.py</code>, lines 3 to 7, with its boxes numbered; under it the same in one line with <code>get()</code><br><em>Class XI, Chapter 15 (Dictionaries), section 15.9: Programs with dictionaries.</em></figcaption>
</figure>

<figure markdown="span">
  ![List, tuple or dictionary: two questions about the values, with a store example for each answer](../../../assets/images/class-xi/c15-choose-v5-2.png){ style="max-width:726px" }
  <figcaption>List, tuple or dictionary: two questions about the values, with a store example for each answer<br><em>Class XI, Chapter 15 (Dictionaries), section 15.10: Dictionary or list?.</em></figcaption>
</figure>

## 2.6 Modules {#s2-6}

<figure markdown="span">
  ![Which module? The names of the syllabus in their three modules, and the functions that need no import. pow() is in both: built in, pow(3, 2) is 9; math.pow(3, 2) is 9.0](../../../assets/images/class-xi/c16-which-module-v10-2.png){ style="max-width:726px" }
  <figcaption>Which module? The names of the syllabus in their three modules, and the functions that need no <code>import</code>. <code>pow()</code> is in both: built in, <code>pow(3, 2)</code> is 9; <code>math.pow(3, 2)</code> is 9.0<br><em>Class XI, Chapter 16 (Python modules), section 16.1: Why modules?.</em></figcaption>
</figure>

<figure markdown="span">
  ![What import does. Left: import math adds one name, math, tied to the module; the dot reaches inside. Right: from math import sqrt, pi adds the two names sqrt and pi, and no name math. The names a program knows are called its namespace.](../../../assets/images/class-xi/c16-import-tags-v1.png){ style="max-width:682px" }
  <figcaption>What <code>import</code> does. Left: <code>import math</code> adds one name, <code>math</code>, tied to the module; the dot reaches inside. Right: <code>from math import sqrt, pi</code> adds the two names <code>sqrt</code> and <code>pi</code>, and no name <code>math</code>. The names a program knows are called its <b>namespace</b>.<br><em>Class XI, Chapter 16 (Python modules), section 16.2: Importing a module.</em></figcaption>
</figure>

<figure markdown="span">
  ![A module of your own in four steps; the orange line traces prices from bill.py to store_info.py.](../../../assets/images/class-xi/c16-two-files-v50.png){ style="max-width:726px" }
  <figcaption>A module of your own in four steps; the orange line traces <code>prices</code> from <code>bill.py</code> to <code>store_info.py</code>.<br><em>Class XI, Chapter 16 (Python modules), section 16.3: A module of your own.</em></figcaption>
</figure>

<figure markdown="span">
  ![ceil() goes up and floor() goes down on the number line; int() goes towards 0](../../../assets/images/class-xi/c16-ceil-floor-v1.png){ style="max-width:341px" }
  <figcaption><code>ceil()</code> goes up and <code>floor()</code> goes down on the number line; <code>int()</code> goes towards 0<br><em>Class XI, Chapter 16 (Python modules), section 16.4: The <code>math</code> module.</em></figcaption>
</figure>

<figure markdown="span">
  ![27 items in bags of 6: four full bags and a fifth for the 3 left over](../../../assets/images/class-xi/c16-bags-v50.png){ style="max-width:341px" }
  <figcaption>27 items in bags of 6: four full bags and a fifth for the 3 left over<br><em>Class XI, Chapter 16 (Python modules), section 16.4: The <code>math</code> module.</em></figcaption>
</figure>

<figure markdown="span">
  ![The method for "What possible outputs?" as a flowchart: Steps 1 to 4 are those of the list below; Step 3 is repeated for every option](../../../assets/images/class-xi/c16-flow-possible-v2.png){ style="max-width:726px" }
  <figcaption>The method for "What possible outputs?" as a flowchart: Steps 1 to 4 are those of the list below; Step 3 is repeated for every option<br><em>Class XI, Chapter 16 (Python modules), section 16.6: "What possible outputs?".</em></figcaption>
</figure>

<figure markdown="span">
  ![The week's sales on a number line, the mean and the median marked. Below: the third day's 15 replaced by 200. The mean moves from about 10.43 to about 36.86; the median stays 11](../../../assets/images/class-xi/c16-mean-median-v10-2.png){ style="max-width:726px" }
  <figcaption>The week's sales on a number line, the mean and the median marked. Below: the third day's 15 replaced by 200. The mean moves from about 10.43 to about 36.86; the median stays 11<br><em>Class XI, Chapter 16 (Python modules), section 16.7: The <code>statistics</code> module.</em></figcaption>
</figure>

<figure markdown="span">
  ![The median: the middle of the sorted values; for an even count, the mean of the middle two](../../../assets/images/class-xi/c16-median-v1.png){ style="max-width:330px" }
  <figcaption>The median: the middle of the sorted values; for an even count, the mean of the middle two<br><em>Class XI, Chapter 16 (Python modules), section 16.7: The <code>statistics</code> module.</em></figcaption>
</figure>


**© Anurag Gupta. Not to be reproduced without permission.** From *Computer Science with Python, Class XI* (Trividya).
