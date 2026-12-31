/* The practical workbook of the Class XII book (Part D, Chapter 14; plan part-d-online-plan-v1.md, 3.1; 31 Dec 2026).
   Made from the Class XI workbook (Anurag Gupta's own), changed for the three parts of the Class XII report file:
   Python programs, SQL sets, and Python-MySQL programs (Table 14.2 of the book).
   One page per entry: the 15 programs of Table 14.2, 9 more programs, 6 case programs (one set of the store's data
   with several small tasks), the 5 SQL sets S1-S5 and the 4 Python-MySQL programs C1-C4. The student types the parts
   B to G of each entry (Table 14.3); part A is the entry's number, title and date, part H is left for the teacher.
   Everything is kept only in this browser (localStorage): no sign-in, nothing is sent anywhere.
   "Print my file" opens the student's own file (cover, certificate page, index with the columns of Table 14.4 in the
   three parts, one entry a sheet) in a new window and prints it; the browser saves it as a PDF. No model answer is
   ever printed. Tested by tools/workbook_test.js. */
(function (root) {
  'use strict';

  var KEY = 'cbse12-practical-workbook';
  var VERSION = 1;

  /* group: 'table' = Table 14.2, programs 1-15; 'more' = 16-24; 'case' = case programs 25-30; 'sql' = S1-S5;
     'conn' = C1-C4. syl: the aim is the syllabus's own words. book: where the book works it (by section, never by
     page: the book's pages are not fixed yet). url: an online page that works it, relative to the entry's page.
     tries: the inputs to test with, a normal one, a boundary one, and a wrong or unusual one. */
  var CH11 = '../../../../unit-3/020-ch11-sql-1/report-file-sets/';
  var CH12 = '../../../../unit-3/030-ch12-sql-2/report-file-sets/';
  var CH13 = '../../../../unit-3/040-ch13-python-with-mysql/report-file-programs/';
  var PROGRAMS = [
    { id: 't01', group: 'table', num: 1, syl: true, short: 'Each word separated by #', page: 't01-words-separated-by-hash',
      title: 'Read a text file line by line and display each word separated by a #',
      book: 'Chapter 5, section 5.8, Practical 1',
      tries: { normal: ['a file of three lines of the store’s notice'], boundary: ['a line with two spaces between two words', 'an empty file'], wrong: ['a file name that does not exist: what does Python say?'] } },
    { id: 't02', group: 'table', num: 2, syl: true, short: 'Vowels, consonants, capitals, small letters', page: 't02-vowels-consonants-cases',
      title: 'Read a text file and display the number of vowels/consonants/uppercase/lowercase characters in the file',
      book: 'Chapter 5, section 5.8, Practical 2',
      tries: { normal: ['a file of two lines, such as Sale on Kurtas and Jeans'], boundary: ['a file with digits, spaces and a comma: are they consonants?'], wrong: ['an empty file: every count should be 0'] } },
    { id: 't03', group: 'table', num: 3, syl: true, short: 'The lines without the letter a, to another file', page: 't03-lines-without-a',
      title: 'Remove all the lines that contain the character \'a\' in a file and write it to another file',
      book: 'Chapter 5, section 5.8, Practical 3',
      tries: { normal: ['a file of five lines, two without a'], boundary: ['a line with a capital A only: is it removed?'], wrong: ['a file in which every line has an a: what is left?'] } },
    { id: 't04', group: 'table', num: 4, syl: true, short: 'Binary file: search a roll number', page: 't04-binary-search-roll',
      title: 'Create a binary file with name and roll number. Search for a given roll number and display the name, if not found display appropriate message',
      book: 'Chapter 6, section 6.4, the practical',
      tries: { normal: ['three students, then a roll number that is there'], boundary: ['the roll number of the last record'], wrong: ['a roll number that is not there', 'a roll number typed as a word'] } },
    { id: 't05', group: 'table', num: 5, syl: true, short: 'Binary file: update the marks', page: 't05-binary-update-marks',
      title: 'Create a binary file with roll number, name and marks. Input a roll number and update the marks',
      book: 'Chapter 6, section 6.5, the practical',
      tries: { normal: ['the roll number of the second record, new marks 88'], boundary: ['the first record', 'marks of 0 and of 100'], wrong: ['a roll number that is not there: the file must not change'] } },
    { id: 't06', group: 'table', num: 6, syl: true, short: 'A dice', page: 't06-dice',
      title: 'Write a random number generator that generates random numbers between 1 and 6 (simulates a dice)',
      book: 'Chapter 14, section 14.3, the dice',
      tries: { normal: ['ten throws, then n'], boundary: ['one throw only'], wrong: ['an answer of Y or yes in place of y'] } },
    { id: 't07', group: 'table', num: 7, syl: true, short: 'A stack using a list', page: 't07-stack-using-list',
      title: 'Write a Python program to implement a stack using list',
      book: 'Chapter 7, section 7.4, the practical',
      tries: { normal: ['push three items, show, pop one, show'], boundary: ['pop until the stack is empty, then pop once more'], wrong: ['a menu choice of 9, and of a letter'] } },
    { id: 't08', group: 'table', num: 8, syl: true, short: 'CSV file: user id and password', page: 't08-csv-user-password',
      title: 'Create a CSV file by entering user-id and password, read and search the password for given userid',
      book: 'Chapter 6, section 6.7, the practical',
      tries: { normal: ['three users, then a user id that is there'], boundary: ['the first user id'], wrong: ['a user id that is not there', 'the right id in other capitals'] } },
    { id: 't09', group: 'table', num: 9, short: 'Push the keys that pass a test', page: 't09-push-keys-pop',
      title: 'Push the keys of a dictionary whose value passes a test onto a stack; pop and display them until the stack is empty',
      book: 'Chapter 7, section 7.5',
      tries: { normal: ['a dictionary of five orders, three of them above the limit'], boundary: ['an amount exactly at the limit'], wrong: ['no amount above the limit: what does the pop part print?'] } },
    { id: 't10', group: 'table', num: 10, short: 'Count and total the rows of a CSV file', page: 't10-csv-count-total',
      title: 'Count the rows of a CSV file and total one of its columns',
      book: 'Chapter 6, section 6.7, “Count and total”',
      tries: { normal: ['a file of four orders'], boundary: ['a file with only a header row'], wrong: ['an amount written as a word in one row'] } },
    { id: 't11', group: 'table', num: 11, short: 'Show the records that pass a test', page: 't11-binary-records-test',
      title: 'Display the records of a binary file that pass a test',
      book: 'Chapter 6, section 6.4, “Search with a test”',
      tries: { normal: ['a file of five products, two of them under the limit'], boundary: ['a product exactly at the limit'], wrong: ['an empty file: the program must not stop with an error'] } },
    { id: 't12', group: 'table', num: 12, short: 'A function on a list', page: 't12-function-on-list',
      title: 'Write a function that takes a list and adds up, counts or picks out its items',
      book: 'Chapter 3, section 3.11, Programs 1 to 4',
      tries: { normal: ['a list of six numbers, some negative'], boundary: ['a list of one item'], wrong: ['an empty list'] } },
    { id: 't13', group: 'table', num: 13, short: 'The bill-split app', page: 't13-bill-split',
      title: 'The bill-split app: try, except, else and finally',
      book: 'Chapter 4, section 4.6',
      tries: { normal: ['a bill of 1200 split among 4'], boundary: ['a bill split among 1'], wrong: ['0 people, and a word for the amount'] } },
    { id: 't14', group: 'table', num: 14, short: 'Case: the product dictionary', page: 't14-case-product-dictionary',
      title: 'Case program: the store’s product dictionary, four functions',
      book: 'Chapter 14, section 14.2, worked in full',
      tries: { normal: ['the code j204'], boundary: ['a product whose stock is 0'], wrong: ['the code X999'] } },
    { id: 't15', group: 'table', num: 15, short: 'Case: the order ID', page: 't15-case-order-id',
      title: 'Case program: an order ID (a string), eight tasks',
      book: 'this part online, Program 15 in full',
      tries: { normal: ['task 8: WEB-2027-BOM-0012-M'], boundary: ['task 8: WEB-2027-BOM-12-M (an order number of two digits)'], wrong: ['task 8: hello'] } },

    { id: 'm16', group: 'more', num: 16, short: 'Count a word in a text file', page: 'm16-count-a-word',
      title: 'Count how many times a word the user types occurs in a text file',
      book: 'Chapter 5, section 5.8',
      tries: { normal: ['the word Kurta in a file of three lines'], boundary: ['Kurta. with a full stop, and kurta in small letters'], wrong: ['a word that is not in the file'] } },
    { id: 'm17', group: 'more', num: 17, short: 'The longest line of a text file', page: 'm17-longest-line',
      title: 'Display the longest line of a text file, with its number and its length',
      book: 'Chapter 5, sections 5.6 and 5.8',
      tries: { normal: ['a file of four lines of different lengths'], boundary: ['two lines of the same, longest length'], wrong: ['an empty file'] } },
    { id: 'm18', group: 'more', num: 18, short: 'Append orders to a binary file', page: 'm18-append-orders',
      title: 'Append orders to a binary file, then display the number of orders and the total of their amounts',
      book: 'Chapter 6, section 6.3',
      tries: { normal: ['two orders, then two more in a second run'], boundary: ['the first run, when the file does not exist yet'], wrong: ['an amount typed as a word'] } },
    { id: 'm19', group: 'more', num: 19, short: 'Copy some rows to another CSV file', page: 'm19-copy-csv-rows',
      title: 'Copy the rows of a CSV file whose price is above a number the user types to another CSV file',
      book: 'Chapter 6, sections 6.6 and 6.7',
      tries: { normal: ['a limit of 1000 on a file of six products'], boundary: ['a limit equal to one of the prices'], wrong: ['a limit above every price: what is in the new file?'] } },
    { id: 'm20', group: 'more', num: 20, short: 'A CSV file with a header row', page: 'm20-csv-header-row',
      title: 'Write a CSV file with a header row, then display its rows as a table, without the header',
      book: 'Chapter 6, sections 6.6 and 6.7',
      tries: { normal: ['three rows of customers'], boundary: ['a name with a comma in it, such as Rao, Asha'], wrong: ['the program run twice: is the header written twice?'] } },
    { id: 'm21', group: 'more', num: 21, short: 'Reverse a string with a stack', page: 'm21-reverse-with-stack',
      title: 'Reverse a string the user types with a stack',
      book: 'Chapter 7, section 7.4',
      tries: { normal: ['KURTA'], boundary: ['a string of one letter', 'level, a palindrome'], wrong: ['an empty string'] } },
    { id: 'm22', group: 'more', num: 22, short: 'Push the even numbers', page: 'm22-push-even-numbers',
      title: 'Push the even numbers of a list onto a stack; pop and display them until the stack is empty',
      book: 'Chapter 7, sections 7.4 and 7.5',
      tries: { normal: ['[12, 7, 30, 15, 8]'], boundary: ['a list with 0 and negative even numbers'], wrong: ['a list with no even number'] } },
    { id: 'm23', group: 'more', num: 23, short: 'A bill with a default GST rate', page: 'm23-default-gst',
      title: 'Write a function bill(amount, gst=5) that returns the amount with GST, and call it with and without the rate',
      book: 'Chapter 3, sections 3.6 and 3.7',
      tries: { normal: ['bill(1000) and bill(1000, 12)'], boundary: ['bill(0)'], wrong: ['bill(gst=12, 1000): what does Python say?'] } },
    { id: 'm24', group: 'more', num: 24, short: 'A file that may not be there', page: 'm24-file-not-found',
      title: 'Read a file name, display the number of lines in the file, and give a message if the file is not there',
      book: 'Chapter 4, sections 4.2 and 4.3, and Chapter 5, section 5.6',
      tries: { normal: ['the name of a file of four lines'], boundary: ['an empty file'], wrong: ['a name that does not exist', 'a name in other capitals'] } },

    { id: 'k25', group: 'case', num: 25, short: 'Case: the price tags', page: 'k25-case-price-tags',
      title: 'Case program: the price tags (two tuples), eight tasks',
      book: 'Chapter 2, sections 2.1 and 2.4',
      tries: { normal: ['task 8: Belt'], boundary: ['task 8: belt, in small letters'], wrong: ['task 8: Socks, which the store does not sell'] } },
    { id: 'k26', group: 'case', num: 26, short: 'Case: the staff', page: 'k26-case-staff',
      title: 'Case program: the staff (a dictionary of lists), eight tasks',
      book: 'Chapter 2, section 2.5',
      tries: { normal: ['task 7: E03'], boundary: ['task 7: E06, added in task 6'], wrong: ['task 7: e03, and E09'] } },
    { id: 'k27', group: 'case', num: 27, short: 'Case: the sizes sold', page: 'k27-case-sizes',
      title: 'Case program: the sizes sold in a day (a list), seven tasks',
      book: 'Chapter 2, sections 2.3 and 2.5',
      tries: { normal: ['task 7: L'], boundary: ['task 7: XXL (sold once)'], wrong: ['task 7: l, in a small letter', 'task 7: XS'] } },
    { id: 'k28', group: 'case', num: 28, short: 'Case: two weeks of footfall', page: 'k28-case-footfall',
      title: 'Case program: two weeks of footfall (a list), seven tasks',
      book: 'Chapter 2, sections 2.1 and 2.3',
      tries: { normal: ['task 7: 3'], boundary: ['task 7: 1 and 14'], wrong: ['task 7: 0, 15 and a word'] } },
    { id: 'k29', group: 'case', num: 29, short: 'Case: the festival coupon', page: 'k29-case-coupon',
      title: 'Case program: a festival coupon (a string), eight tasks',
      book: 'Chapter 2, section 2.2',
      tries: { normal: ['task 8: FEST10-JEANS-JAN2027'], boundary: ['task 8: FEST-JEANS (two parts)'], wrong: ['task 8: SALE10-JEANS-JAN2027'] } },
    { id: 'k30', group: 'case', num: 30, short: 'Case: a customer’s e-mail ID', page: 'k30-case-email',
      title: 'Case program: a customer’s e-mail ID (a string), seven tasks',
      book: 'Chapter 2, section 2.2',
      tries: { normal: ['task 7: kabir@shopmail.in'], boundary: ['task 7: kabir@shop (no dot after @)'], wrong: ['task 7: kabir.shopmail.in and kabir@shop@mail.in'] } },

    { id: 's1', group: 'sql', num: 'S1', syl: true, short: 'The student table', page: 's1-student-table',
      title: 'Create a student table and insert data. Implement the following SQL commands on the student table: ALTER table to add new attributes / modify data type / drop attribute; UPDATE table to modify data; ORDER By to display data in ascending / descending order; DELETE to remove tuple(s); GROUP BY and find the min, max, sum, count and average',
      book: 'Chapter 14, section 14.3, the student table',
      tries: { normal: ['six students in three streams'], boundary: ['two students with the same marks, for ORDER BY'], wrong: ['a student whose marks are NULL: what do COUNT(Marks) and AVG(Marks) do with it?'] } },
    { id: 's2', group: 'sql', num: 'S2', short: 'A set on one table', page: 's2-one-table-set-a',
      title: 'An SQL set on one table of your choice (one of the five sets of Chapter 11 online)',
      book: 'Chapter 11 online, report-file sets 1 to 5', url: CH11,
      tries: { normal: ['a query that finds several rows'], boundary: ['a query that finds no row: MySQL says Empty set'], wrong: ['a row with a NULL: does WHERE col = NULL find it?'] } },
    { id: 's3', group: 'sql', num: 'S3', short: 'Another set on one table', page: 's3-one-table-set-b',
      title: 'A second SQL set on one table (another of the five sets of Chapter 11 online)',
      book: 'Chapter 11 online, report-file sets 1 to 5', url: CH11,
      tries: { normal: ['a query with ORDER BY on two columns'], boundary: ['LIKE with _ and with %'], wrong: ['an UPDATE without WHERE: what does it change?'] } },
    { id: 's4', group: 'sql', num: 'S4', short: 'A set on two tables', page: 's4-two-table-set-a',
      title: 'An SQL set on two tables: a join (one of the five sets of Chapter 12 online)',
      book: 'Chapter 12 online, report-file sets 6 to 10', url: CH12,
      tries: { normal: ['an equi-join with a condition'], boundary: ['a row of one table with no match in the other'], wrong: ['the two tables without a join condition: how many rows?'] } },
    { id: 's5', group: 'sql', num: 'S5', short: 'Another set on two tables', page: 's5-two-table-set-b',
      title: 'A second SQL set on two tables: GROUP BY and a join (another of the sets of Chapter 12 online)',
      book: 'Chapter 12 online, report-file sets 6 to 10', url: CH12,
      tries: { normal: ['GROUP BY with COUNT(*) on the joined rows'], boundary: ['HAVING that keeps one group only'], wrong: ['a column in SELECT that is not in GROUP BY'] } },

    { id: 'c1', group: 'conn', num: 'C1', syl: true, short: 'Display and search', page: 'c1-display-and-search',
      title: 'Integrate SQL with Python: display the rows of a table and search a row by its key',
      book: 'Chapter 13, section 13.6, and Chapter 13 online, Program 1', url: CH13 + '#program-1-display-and-search',
      tries: { normal: ['a key that is there'], boundary: ['the first row of the table'], wrong: ['a key that is not there: fetchone() gives None'] } },
    { id: 'c2', group: 'conn', num: 'C2', short: 'Add records', page: 'c2-add-records',
      title: 'Integrate SQL with Python: add records typed by the user, with %s and commit()',
      book: 'Chapter 13, section 13.6, and Chapter 13 online, Program 2', url: CH13 + '#program-2-add-records',
      tries: { normal: ['two new rows'], boundary: ['a name with an apostrophe, such as D’Souza'], wrong: ['a key that is already there: what does MySQL say?'] } },
    { id: 'c3', group: 'conn', num: 'C3', short: 'Change a record', page: 'c3-change-a-record',
      title: 'Integrate SQL with Python: change a record and display rowcount',
      book: 'Chapter 13, section 13.6, and Chapter 13 online, Program 3', url: CH13 + '#program-3-change-a-record',
      tries: { normal: ['a key that is there, a new value'], boundary: ['the same value as before: what is rowcount?'], wrong: ['a key that is not there'] } },
    { id: 'c4', group: 'conn', num: 'C4', short: 'Delete a record', page: 'c4-delete-a-record',
      title: 'Integrate SQL with Python: delete a record after asking the user to confirm',
      book: 'Chapter 13, section 13.6, and Chapter 13 online, Program 4', url: CH13 + '#program-4-delete-a-record',
      tries: { normal: ['a key that is there, then y'], boundary: ['a key that is there, then n'], wrong: ['a key that is not there'] } }
  ];
  var GROUPS = [
    { k: 'table', part: 1, label: 'The 15 programs of Table 14.2 of the book' },
    { k: 'more', part: 1, label: 'More programs from the chapters' },
    { k: 'case', part: 1, label: 'Case programs: one set of data, several small tasks' },
    { k: 'sql', part: 2, label: 'SQL sets: S1, the student table, and four sets of Chapters 11 and 12' },
    { k: 'conn', part: 3, label: 'Python–MySQL programs: the four of Chapter 13' }
  ];
  var PARTS = [
    { n: 1, label: 'Part 1 · Python programs (at least 15)', entry: 'Program' },
    { n: 2, label: 'Part 2 · SQL sets (at least 5)', entry: 'SQL set' },
    { n: 3, label: 'Part 3 · Python–MySQL programs (at least 4)', entry: 'Python–MySQL program' }
  ];
  /* The parts B to G of an entry (Table 14.3). An SQL set has the same parts, with the queries in E and MySQL's
     output in F; a connectivity program shows the table before and after the run (section 14.2 of the book). */
  var FIELDS = [
    { k: 'aim', part: 'B', pl: 'Aim', rows: 3,
      label: 'B · Aim, in my own words (explain any term the program uses)' },
    { k: 'io', part: 'C', pl: 'Input and output', rows: 3,
      label: 'C · Input and output: what the user types, and what the program shows',
      sql: { pl: 'The table', label: 'C · The table: its CREATE TABLE and INSERT statements, so every row of the output can be traced', code: true, rows: 10 },
      conn: { pl: 'The table before the run', label: 'C · The table before the run, and what the user types' } },
    { k: 'steps', part: 'D', pl: 'Steps', rows: 6,
      label: 'D · Steps: the method in numbered steps, written before the program',
      sql: { pl: 'The tasks', label: 'D · The tasks: what each query must do, in words, numbered' } },
    { k: 'program', part: 'E', pl: 'Program', rows: 12, code: true,
      label: 'E · Program (typed or pasted from IDLE), with a comment at the top',
      sql: { pl: 'The queries', label: 'E · The queries, numbered as the tasks' },
      conn: { label: 'E · Program, with a comment at the top and your_password in connect()' } },
    { k: 'output', part: 'F', pl: 'Output', rows: 8, code: true,
      label: 'F · Output: copied from real runs, a normal input, another, and an unusual one',
      sql: { pl: 'MySQL’s output', label: 'F · MySQL’s output of each query, copied from the screen' },
      conn: { pl: 'Output, and the table after the run', label: 'F · Output of real runs, and the table after the run' } },
    { k: 'learnt', part: 'G', pl: 'What I learnt', rows: 3,
      label: 'G · What I learnt, or what went wrong and how I fixed it' }
  ];
  var STUDENT = [
    { k: 'name', label: 'Name' }, { k: 'cls', label: 'Class and section' }, { k: 'roll', label: 'Roll number' },
    { k: 'school', label: 'School' }, { k: 'session', label: 'Session (for example 2026–27)' }
  ];

  /* ------------------------------------------------------------------ the store (pure: tested in node) */
  function empty() { return { version: VERSION, student: {}, entries: {} }; }
  function byId(id) { for (var i = 0; i < PROGRAMS.length; i++) if (PROGRAMS[i].id === id) return PROGRAMS[i]; return null; }
  function partOf(p) { for (var i = 0; i < GROUPS.length; i++) if (GROUPS[i].k === p.group) return GROUPS[i].part; return 1; }
  function kind(p) { return p.group === 'sql' ? 'sql' : p.group === 'conn' ? 'conn' : 'py'; }
  function field(f, p) {                     /* the field as this kind of entry shows it */
    var o = f[kind(p)] || {}, r = {};
    ['k', 'part', 'pl', 'label', 'rows', 'code'].forEach(function (a) { r[a] = a in o ? o[a] : f[a]; });
    return r;
  }
  function clean(obj) {                      /* keep only known fields, as strings; refuse anything else */
    if (!obj || typeof obj !== 'object' || obj.version !== VERSION || obj.book !== undefined && obj.book !== 'XII')
      throw new Error('This is not a workbook file made by this page.');
    var out = empty();
    STUDENT.forEach(function (f) { if (typeof (obj.student || {})[f.k] === 'string') out.student[f.k] = obj.student[f.k].slice(0, 200); });
    Object.keys(obj.entries || {}).forEach(function (id) {
      if (!byId(id)) return;
      var e = obj.entries[id], o = {};
      FIELDS.concat([{ k: 'date' }]).forEach(function (f) { if (typeof (e || {})[f.k] === 'string') o[f.k] = e[f.k].slice(0, 20000); });
      out.entries[id] = o;
    });
    return out;
  }
  function done(e) { return !!(e && e.program && e.program.trim() && e.output && e.output.trim()); }
  function started(e) { return !!(e && FIELDS.some(function (f) { return e[f.k] && e[f.k].trim(); })); }
  function load(storage) {
    try { var s = storage.getItem(KEY); return s ? clean(JSON.parse(s)) : empty(); } catch (err) { return empty(); }
  }
  function save(storage, data) { storage.setItem(KEY, JSON.stringify(data)); }
  function exported(data) { var d = JSON.parse(JSON.stringify(data)); d.book = 'XII'; return d; }

  /* ------------------------------------------------------------------ the printed file (pure: tested in node) */
  function esc(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function day(s) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(s || ''); return m ? m[3] + '-' + m[2] + '-' + m[1] : (s || ''); }
  /* the file's own order: the parts 1, 2, 3, and in each part the workbook's order; numbered 1, 2, 3 ... through the file */
  function fileList(data) {
    var out = [];
    PARTS.forEach(function (pt) {
      PROGRAMS.forEach(function (p) { if (partOf(p) === pt.n && started(data.entries[p.id])) out.push(p); });
    });
    return out;
  }
  function printHTML(data, opts) {
    opts = opts || {};
    var st = data.student || {}, list = fileList(data);
    var line = function (v) { return v ? esc(v) : '<span class="blank"></span>'; };
    var h = [];
    h.push('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Practical file' + (st.name ? ' – ' + esc(st.name) : '') + '</title><style>' +
      '@page{margin:18mm 16mm 20mm;@bottom-center{content:counter(page);font-family:Calibri,Arial,sans-serif;font-size:10pt}}' +
      'body{font-family:Calibri,"Segoe UI",Arial,sans-serif;font-size:11pt;color:#000;margin:0}' +
      'h1{font-size:24pt;color:#C55A11;margin:0 0 6mm}h2{font-size:15pt;color:#C55A11;margin:0 0 3mm;border-bottom:1px solid #C55A11;padding-bottom:1mm}' +
      'h3{font-size:11pt;margin:4mm 0 1mm}.sheet{page-break-after:always;break-after:page}.sheet:last-child{page-break-after:auto;break-after:auto}' +
      '.cover{text-align:center;padding-top:50mm}.cover table{margin:12mm auto 0;font-size:13pt;border-collapse:collapse}' +
      '.cover td{padding:2.5mm 4mm;text-align:left}.cover td:first-child{color:#555}.blank{display:inline-block;min-width:60mm;border-bottom:1px solid #000}' +
      'table.idx{width:100%;border-collapse:collapse}table.idx th,table.idx td{border:1px solid #888;padding:2mm;text-align:left;vertical-align:top}' +
      'table.idx th{background:#FBE5D6}table.idx td.c{text-align:center}table.idx td.pt{background:#F2F2F2;font-weight:bold}' +
      'pre{font-family:Consolas,"Courier New",monospace;font-size:9.5pt;white-space:pre-wrap;margin:0;' +
      'border:1px solid #bbb;padding:2mm}.txt{white-space:pre-wrap}.sign{margin-top:10mm;display:flex;justify-content:space-between}' +
      '.sign span{border-top:1px solid #000;padding-top:1mm;min-width:55mm;text-align:center}.cert{padding-top:30mm;font-size:13pt;line-height:2}' +
      '.parta{background:#FBE5D6;padding:2mm 3mm;display:flex;justify-content:space-between;gap:4mm}.none{color:#777;font-style:italic}' +
      '.parth{margin-top:6mm;border:1px solid #888;padding:2mm 3mm;min-height:16mm}.note{color:#555;font-size:9.5pt}</style></head><body>');
    h.push('<div class="sheet cover"><h1>Practical File</h1><div style="font-size:15pt">Computer Science (083) · Class XII</div><table>' +
      STUDENT.map(function (f) { return '<tr><td>' + esc(f.label.replace(/ \(.*\)$/, '')) + '</td><td>' + line(st[f.k]) + '</td></tr>'; }).join('') +
      '</table></div>');
    if (opts.certificate !== false) {
      h.push('<div class="sheet cert"><h2>Certificate</h2><p>This is to certify that ' + line(st.name) + ', roll number ' + line(st.roll) +
        ', of Class ' + line(st.cls) + ', has carried out the practical work in Computer Science (083) recorded in this file during the session ' +
        line(st.session) + '.</p><div class="sign"><span>Teacher</span><span>Examiner</span></div></div>');
    }
    var rows = [], n = 0;
    PARTS.forEach(function (pt) {
      var inPart = list.filter(function (p) { return partOf(p) === pt.n; });
      if (!inPart.length) return;
      rows.push('<tr><td colspan="6" class="pt">' + esc(pt.label) + '</td></tr>');
      inPart.forEach(function (p) {
        n++;
        rows.push('<tr><td class="c">' + n + '</td><td>' + esc(p.title) + '</td><td></td><td class="c">' + esc(day((data.entries[p.id] || {}).date)) + '</td><td></td><td></td></tr>');
      });
    });
    h.push('<div class="sheet"><h2>Index</h2><table class="idx"><thead><tr><th>S. No.</th><th>Program</th><th>Page</th><th>Date</th><th>Remark</th><th>Teacher’s sign</th></tr></thead><tbody>' +
      (rows.length ? rows.join('') : '<tr><td colspan="6" class="none">No entry has been written yet.</td></tr>') + '</tbody></table>' +
      (rows.length ? '<p class="note">The pages are numbered at the foot: write each entry’s first page in the Page column.</p>' : '') + '</div>');
    list.forEach(function (p, i) {
      var e = data.entries[p.id] || {}, name = PARTS[partOf(p) - 1].entry;
      h.push('<div class="sheet entry" data-id="' + p.id + '"><h2>' + esc(name) + ' ' + (i + 1) + '</h2><p class="parta"><span><b>A · ' + esc(name) + ' ' + (i + 1) + ':</b> ' + esc(p.title) +
        '</span><span><b>Date:</b> ' + esc(day(e.date)) + '</span></p>' +
        FIELDS.map(function (f0) {
          var f = field(f0, p), v = e[f.k] && e[f.k].trim() ? e[f.k] : '';
          return '<h3>' + f.part + ' · ' + esc(f.pl) + '</h3>' +
            (v ? (f.code ? '<pre>' + esc(v) + '</pre>' : '<div class="txt">' + esc(v) + '</div>') : '<p class="none">(not written)</p>');
        }).join('') +
        '<div class="parth"><b>H · Teacher’s remark and sign</b></div></div>');
    });
    h.push('</body></html>');
    return h.join('');
  }

  /* ------------------------------------------------------------------ the pages (browser only) */
  function el(tag, attrs, html) {
    var x = document.createElement(tag);
    Object.keys(attrs || {}).forEach(function (k) { x.setAttribute(k, attrs[k]); });
    if (html != null) x.innerHTML = html;
    return x;
  }
  function storage() { return root.localStorage; }
  function note(box, msg) { box.textContent = msg; }

  /* An entry's page: <div class="wb-entry" data-wb="t04"></div> */
  function entry(div) {
    var p = byId(div.getAttribute('data-wb')); if (!p) return;
    var data = load(storage()), e = data.entries[p.id] || {}, timer = null;
    div.innerHTML = '';
    var status = el('p', { 'class': 'wb-status', 'aria-live': 'polite' });
    div.appendChild(el('label', { 'for': 'wb-' + p.id + '-date', 'class': 'wb-label' }, 'A · Date (the file puts in the entry’s number and title)'));
    var d = el('input', { id: 'wb-' + p.id + '-date', type: 'date', 'class': 'wb-date' }); d.value = e.date || '';
    d.addEventListener('change', keep); div.appendChild(d);
    FIELDS.forEach(function (f0) {
      var f = field(f0, p), id = 'wb-' + p.id + '-' + f.k;
      div.appendChild(el('label', { 'for': id, 'class': 'wb-label' }, esc(f.label)));
      var t = el('textarea', { id: id, rows: f.rows, 'class': 'wb-box' + (f.code ? ' wb-code' : ''), spellcheck: f.code ? 'false' : 'true' });
      t.value = e[f.k] || '';
      t.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(keep, 400); note(status, 'Saving…'); });
      if (f.code) t.addEventListener('keydown', function (ev) {      /* the Tab key types four spaces, as IDLE does */
        if (ev.key === 'Tab' && !ev.shiftKey) { ev.preventDefault(); var a = t.selectionStart; t.value = t.value.slice(0, a) + '    ' + t.value.slice(t.selectionEnd); t.selectionStart = t.selectionEnd = a + 4; keep(); }
      });
      div.appendChild(t);
    });
    div.appendChild(el('p', { 'class': 'wb-label' }, 'H · Teacher’s remark and sign: left empty in your file, for the teacher.'));
    var clear = el('button', { 'class': 'md-button', type: 'button' }, 'Clear this entry');
    clear.addEventListener('click', function () {
      if (!root.confirm('Clear everything you typed for this entry?')) return;
      FIELDS.forEach(function (f) { document.getElementById('wb-' + p.id + '-' + f.k).value = ''; }); d.value = ''; keep();
    });
    var bar = el('p', { 'class': 'wb-bar' }); bar.appendChild(clear); div.appendChild(bar); div.appendChild(status);
    note(status, started(e) ? 'Your work is saved in this browser.' : 'Nothing typed yet. What you type is saved in this browser as you type.');
    function keep() {
      var all = load(storage()), o = {};
      FIELDS.forEach(function (f) { o[f.k] = document.getElementById('wb-' + p.id + '-' + f.k).value; });
      o.date = d.value; all.entries[p.id] = o;
      try { save(storage(), all); note(status, 'Saved in this browser at ' + new Date().toLocaleTimeString() + '.'); }
      catch (err) { note(status, 'Could not save: this browser does not allow it (private window?). Use Export on the start page to keep a copy.'); }
    }
  }

  /* The start page: <div class="wb-start"></div> */
  function start(div) {
    var data = load(storage());
    div.innerHTML = '';
    var form = el('div', { 'class': 'wb-student' });
    STUDENT.forEach(function (f) {
      var id = 'wb-s-' + f.k;
      form.appendChild(el('label', { 'for': id, 'class': 'wb-label' }, esc(f.label)));
      var i = el('input', { id: id, type: 'text', 'class': 'wb-field', maxlength: '200' }); i.value = data.student[f.k] || '';
      i.addEventListener('input', function () { var all = load(storage()); all.student[f.k] = i.value; save(storage(), all); list(); });
      form.appendChild(i);
    });
    div.appendChild(el('h2', {}, 'Your details'));
    div.appendChild(form);
    div.appendChild(el('h2', {}, 'Your entries'));
    var tbl = el('div', { id: 'wb-list' }); div.appendChild(tbl);
    div.appendChild(el('h2', {}, 'Print, keep a copy, start again'));
    var cert = el('label', { 'class': 'wb-check' }, '<input type="checkbox" id="wb-cert" checked> Include a certificate page (leave it out if your school gives its own)');
    div.appendChild(cert);
    var bar = el('p', { 'class': 'wb-bar' });
    var pr = el('button', { 'class': 'md-button md-button--primary', type: 'button', id: 'wb-print' }, 'Print my file');
    var ex = el('button', { 'class': 'md-button', type: 'button', id: 'wb-export' }, 'Export my work');
    var imL = el('label', { 'class': 'md-button', 'for': 'wb-import' }, 'Import');
    var im = el('input', { type: 'file', id: 'wb-import', accept: '.json,application/json', style: 'display:none' });
    var cl = el('button', { 'class': 'md-button', type: 'button', id: 'wb-clear' }, 'Clear everything');
    [pr, ex, imL, im, cl].forEach(function (b) { bar.appendChild(b); bar.appendChild(document.createTextNode(' ')); });
    div.appendChild(bar);
    var msg = el('p', { 'class': 'wb-status', 'aria-live': 'polite' }); div.appendChild(msg);

    pr.addEventListener('click', function () {
      var w = root.open('', '_blank');
      if (!w) { note(msg, 'The browser blocked the new window: allow pop-ups for this site and press Print my file again.'); return; }
      w.document.open(); w.document.write(printHTML(load(storage()), { certificate: document.getElementById('wb-cert').checked })); w.document.close();
      w.focus(); setTimeout(function () { w.print(); }, 300);
    });
    ex.addEventListener('click', function () {
      var blob = new Blob([JSON.stringify(exported(load(storage())), null, 1)], { type: 'application/json' });
      var a = el('a', { href: URL.createObjectURL(blob), download: 'my-practical-file-xii.json' });
      document.body.appendChild(a); a.click(); a.remove();
      note(msg, 'Saved as my-practical-file-xii.json in your Downloads folder. Use Import on another computer to bring it back.');
    });
    im.addEventListener('change', function () {
      var f = im.files[0]; if (!f) return;
      var r = new FileReader();
      r.onload = function () {
        try {
          var raw = JSON.parse(r.result);
          if (!raw || raw.book !== 'XII') throw new Error('this is not a file exported by the Class XII workbook.');
          var d = clean(raw);
          if (!root.confirm('Replace the work in this browser by the work in ' + f.name + '?')) return;
          save(storage(), d); start(div); note(div.querySelector('.wb-status'), 'Imported ' + f.name + '.');
        } catch (err) { note(msg, 'Could not import ' + f.name + ': ' + err.message); }
      };
      r.readAsText(f); im.value = '';
    });
    cl.addEventListener('click', function () {
      if (!root.confirm('Delete your details and every entry you typed, from this browser? Export a copy first if you want to keep it.')) return;
      storage().removeItem(KEY); start(div); note(div.querySelector('.wb-status'), 'Everything was cleared.');
    });
    function list() {
      var d = load(storage());
      tbl.innerHTML = GROUPS.map(function (g) {
        return '<h3>' + esc(g.label) + '</h3><table><thead><tr><th>No.</th><th>Entry</th><th>Your work</th></tr></thead><tbody>' +
          PROGRAMS.filter(function (p) { return p.group === g.k; }).map(function (p) {
            var e = d.entries[p.id];
            return '<tr><td>' + p.num + '</td><td><a href="' + p.page + '/">' + esc(p.short) + '</a></td><td>' +
              (done(e) ? (kind(p) === 'sql' ? 'Queries and output written' : 'Program and output written') : started(e) ? 'Started' : 'Not started') + '</td></tr>';
          }).join('') + '</tbody></table>';
      }).join('');
    }
    list();
  }

  /* The aim, the inputs to test with and the book's place, above the boxes: <div class="wb-aim" data-wb="t04"></div> */
  function aimHTML(p) {
    var t = p.tries, sql = kind(p) === 'sql';
    var where = p.url ? '<a href="' + esc(p.url) + '">' + esc(p.book) + '</a>' : esc(p.book);
    return '<p><b>' + (p.syl ? 'Aim (the syllabus’s words):' : 'Aim:') + '</b> ' + esc(p.title) + '.</p>' +
      '<p><b>' + (sql ? 'Test your queries with' : 'Test it with') + '</b> a normal input: ' + t.normal.map(esc).join('; ') +
      '. A boundary input: ' + t.boundary.map(esc).join('; ') + '. A wrong or unusual input: ' + t.wrong.map(esc).join('; ') + '.</p>' +
      '<p><b>Stuck?</b> The book works this ' + (sql ? 'set' : 'program') + ' in ' + where + '. Read it there, close the book, and write your own.</p>';
  }
  function aim(div) { var p = byId(div.getAttribute('data-wb')); if (p) div.innerHTML = aimHTML(p); }

  var api = { KEY: KEY, PROGRAMS: PROGRAMS, GROUPS: GROUPS, PARTS: PARTS, FIELDS: FIELDS, STUDENT: STUDENT, empty: empty,
              clean: clean, load: load, save: save, exported: exported, done: done, started: started, field: field,
              fileList: fileList, printHTML: printHTML, aimHTML: aimHTML, entry: entry, start: start, aim: aim };
  if (typeof module !== 'undefined' && module.exports) module.exports = api;
  root.Workbook = api;
  if (typeof document !== 'undefined') {
    var go = function () {
      Array.prototype.forEach.call(document.querySelectorAll('.wb-aim'), aim);
      Array.prototype.forEach.call(document.querySelectorAll('.wb-entry'), entry);
      Array.prototype.forEach.call(document.querySelectorAll('.wb-start'), start);
    };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
  }
})(typeof window !== 'undefined' ? window : globalThis);
