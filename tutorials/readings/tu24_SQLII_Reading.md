*Reading for Tutorial 24: SQL II, SQLiteStudio and advanced queries (optional self-study). Optional: this reading is not required, but it will help you understand the material and prepare for the exercises.*

# SQL II: Filtering, Grouping, Categorising and Joining

Tutorial 23 introduced `SELECT`, `FROM` and `WHERE`. Tutorial 24 adds the tools that make SQL a real analysis language: pattern matching with `LIKE`, summaries with `GROUP BY`, categories with `CASE`, short names with aliases, and, most importantly, **joins**, which put the related tables of a database back together. This reading explains where these ideas come from, gives some background on SQLite and SQLiteStudio, adds runnable examples, and helps you prepare for the tutorial's exercises.

## Where joins come from

When **Edgar F. Codd** proposed the relational model in 1970, he also described a small set of operations on tables, now called **relational algebra**: choose rows (*selection*), choose columns (*projection*), and combine tables (*join*), among others. Every SQL query is a way of writing these operations. `WHERE` is selection, the column list after `SELECT` is projection, and `JOIN` is the join.

Early SQL wrote joins by listing several tables after `FROM` and putting the matching condition in `WHERE`. The explicit `JOIN ... ON ...` syntax used in the tutorial was added to the SQL standard in 1992 (SQL-92). It makes the join condition easier to see and makes outer joins (such as `LEFT JOIN`) possible to express clearly.

## Why splitting and joining are two halves of one idea

In a well-designed database, each kind of thing lives in its own table: customers in one, products in another, orders in a third. This avoids storing the same fact many times. The price of that tidiness is that most real questions need information from several tables at once ("how much did each customer pay?"). A **join** answers such questions by matching rows that share a key, such as a customer ID. Splitting (normalisation) and joining are the two halves of the relational idea.

The two joins you use most:

- **INNER JOIN** keeps only rows that have a match in both tables.
- **LEFT JOIN** keeps every row of the left table, filling in missing values (`NULL`) where the right table has no match. This is how you find, for example, customers who never placed an order.

The tutorial mentions that SQLite does not support `RIGHT JOIN` and `FULL JOIN`. That was true for a long time, but SQLite added both in version 3.39.0 (2022), so recent versions accept them. A `RIGHT JOIN` is always the same as a `LEFT JOIN` with the tables swapped, so you never strictly need it.

## Summaries: aggregate functions and GROUP BY

An **aggregate function** turns many rows into one number: `COUNT`, `SUM`, `AVG`, `MIN` and `MAX` are in every SQL dialect, and SQLite also has a few more, such as `group_concat` (glues text values together) and `total`. `GROUP BY` splits the rows into groups and computes the aggregate within each group, the same idea as `groupby` in pandas. Two rules help:

- Filter **rows** with `WHERE` (before grouping); filter **groups** with `HAVING` (after grouping, for example `HAVING COUNT(*) > 5`).
- Every column in the `SELECT` list should either be in the `GROUP BY` or inside an aggregate. (SQLite is lenient here, but other databases will refuse such a query.)

The order in which you write the clauses is fixed: `SELECT ... FROM ... JOIN ... WHERE ... GROUP BY ... HAVING ... ORDER BY ...`.

## Categories with CASE

`CASE WHEN ... THEN ... ELSE ... END` creates a new column whose value depends on conditions, checked in order; the first condition that is true wins. It is the SQL equivalent of an `if`/`elif`/`else` chain in Python. Common uses in behavioural data: labelling reaction times as fast or slow, grouping ages into bands, or recoding questionnaire answers.

## Text patterns with LIKE

`LIKE` compares text with a pattern: `%` matches any number of characters (including none), and `_` matches exactly one. In SQLite, `LIKE` ignores the difference between upper- and lower-case for ordinary English letters. To use `LIKE` on a number, such as a ZIP code, first convert it to text with `CAST(zip AS TEXT)`.

SQLite has no separate Boolean type: true and false are stored as the integers 1 and 0. That is why `WHERE fog = 1` and `WHERE fog` both work in SQLite, while some other databases accept only one form.

## SQLiteStudio (now Letos)

**SQLiteStudio** is a free and open-source graphical program for SQLite, written by the Polish software engineer **Paweł Salawa**. The project began in 2007; it was first written in Tcl/Tk and was rewritten in C++ with the Qt toolkit for version 3. It is released under the GNU GPL licence and runs on Windows, macOS and Linux. It has since been renamed **Letos**: its website, [letos.org](https://letos.org/), says "Letos was formerly known as SQLiteStudio". Whichever name you see, the program works the same way: add a database file, connect to it, write a query, and look at the result grid. It includes its own copy of SQLite, so the SQL features available to you depend on its version.

## More code examples

These examples use Python's built-in `sqlite3` module with a small made-up database of a memory experiment, so you can try every clause without any extra program. The same SQL works in SQLiteStudio.

**Setting up a tiny study database.** The setup is repeated in every example so each one runs on its own.

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.executescript('''
CREATE TABLE participants (pid INTEGER PRIMARY KEY, name TEXT, age INTEGER);
CREATE TABLE recalls (pid INTEGER, list_no INTEGER, words_recalled INTEGER);
INSERT INTO participants VALUES (1, 'P-Alpha', 19), (2, 'P-Beta', 23), (3, 'P-Gamma', 31), (4, 'P-Delta', 20);
INSERT INTO recalls VALUES (1, 1, 7), (1, 2, 9), (2, 1, 5), (2, 2, 4), (3, 1, 11), (3, 2, 10);
''')
print(con.execute('SELECT COUNT(*) FROM recalls').fetchone())
con.close()
```

**Pattern matching, ranges and lists.**

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.executescript('''
CREATE TABLE participants (pid INTEGER PRIMARY KEY, name TEXT, age INTEGER);
INSERT INTO participants VALUES (1, 'P-Alpha', 19), (2, 'P-Beta', 23), (3, 'P-Gamma', 31), (4, 'P-Delta', 20);
''')
# a lower-case p still matches: LIKE ignores case for English letters
print(con.execute("SELECT name FROM participants WHERE name LIKE 'p-%a'").fetchall())
print(con.execute("SELECT name FROM participants WHERE name LIKE 'P-_eta'").fetchall())
print(con.execute('SELECT name FROM participants WHERE age BETWEEN 19 AND 23').fetchall())
print(con.execute('SELECT name FROM participants WHERE pid IN (2, 4)').fetchall())
con.close()
```

**LEFT JOIN finds who is missing.** Participant 4 has no recall data. An inner join drops them; a left join keeps them with `NULL` (`None` in Python).

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.executescript('''
CREATE TABLE participants (pid INTEGER PRIMARY KEY, name TEXT, age INTEGER);
CREATE TABLE recalls (pid INTEGER, list_no INTEGER, words_recalled INTEGER);
INSERT INTO participants VALUES (1, 'P-Alpha', 19), (2, 'P-Beta', 23), (3, 'P-Gamma', 31), (4, 'P-Delta', 20);
INSERT INTO recalls VALUES (1, 1, 7), (1, 2, 9), (2, 1, 5), (2, 2, 4), (3, 1, 11), (3, 2, 10);
''')
inner = 'SELECT p.name, r.words_recalled FROM participants p JOIN recalls r ON p.pid = r.pid'
left = 'SELECT p.name, r.words_recalled FROM participants p LEFT JOIN recalls r ON p.pid = r.pid'
print('inner:', len(con.execute(inner).fetchall()), 'rows')
print('left :', len(con.execute(left).fetchall()), 'rows')
print(con.execute(left + ' WHERE r.pid IS NULL').fetchall())
con.close()
```

Notice `IS NULL`: a missing value is never equal to anything, not even to another missing value, so `= NULL` does not work.

## Getting ready for the exercises

The tutorial ends with two exercises: one on a single weather table that needs a filter, an aggregation, a `CASE` and a sort, and one that joins three tables of the `rexon_metals.db` database and computes a value from columns of different tables. Here are the same techniques on the memory-experiment data.

**Filter, group, count, label and sort in one query.** Count, for each participant, the lists on which they recalled at least 6 words, label each participant, and sort. Read the clauses in the order the database applies them: `FROM`, then `WHERE` (which rows count), then `GROUP BY` (one row per participant), then `SELECT` with the aggregate and the `CASE`, then `ORDER BY`.

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.executescript('''
CREATE TABLE recalls (pid INTEGER, list_no INTEGER, words_recalled INTEGER);
INSERT INTO recalls VALUES (1, 1, 7), (1, 2, 9), (1, 3, 5), (2, 1, 5), (2, 2, 4), (3, 1, 11), (3, 2, 10), (3, 3, 12);
''')
query = '''
SELECT pid,
       COUNT(*) AS good_lists,
       CASE WHEN COUNT(*) >= 3 THEN 'Strong recaller' ELSE 'Typical recaller' END AS label
FROM recalls
WHERE words_recalled >= 6
GROUP BY pid
ORDER BY good_lists DESC
'''
for row in con.execute(query):
    print(row)
con.close()
```

Notice that participant 2 does not appear at all: none of their rows passed the `WHERE` filter, so there was no group to count. Think about whether that matters for your question. A `CASE` can use an aggregate such as `COUNT(*)`, and you can refer to a column alias in `ORDER BY`.

**Computing across joined tables.** Once tables are joined, columns from all of them can be combined in arithmetic, and table aliases keep the query short. Here a made-up payment for each session is the number of minutes (from one table) times a rate (from another):

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.executescript('''
CREATE TABLE people (pid INTEGER PRIMARY KEY, name TEXT);
CREATE TABLE studies (sid INTEGER PRIMARY KEY, title TEXT, rate_per_minute REAL);
CREATE TABLE sessions (pid INTEGER, sid INTEGER, minutes INTEGER);
INSERT INTO people VALUES (1, 'P-Alpha'), (2, 'P-Beta');
INSERT INTO studies VALUES (10, 'Memory', 0.20), (20, 'Attention', 0.25);
INSERT INTO sessions VALUES (1, 10, 30), (1, 20, 20), (2, 10, 45);
''')
query = '''
SELECT pe.name, st.title, se.minutes * st.rate_per_minute AS payment
FROM sessions AS se
JOIN people  AS pe ON se.pid = pe.pid
JOIN studies AS st ON se.sid = st.sid
'''
for row in con.execute(query):
    print(row)
con.close()
```

Start from the table that has one row per event you want to describe (here, sessions), then join each table that adds the information you need, one `JOIN ... ON ...` per table. If your result has far more rows than you expect, a join condition is probably missing or wrong.

**Saving a result as a view.** In SQLiteStudio, a finished query can be saved with the "Create view from query" button; in SQL it is `CREATE VIEW name AS SELECT ...`. Check the view by opening its data tab.

**Debugging tips.** Build a query a clause at a time and run it after each addition. Write keywords in capitals and put each clause on its own line so mistakes stand out. Use single quotes for text values.

## Key ideas

- SQL clauses implement Codd's relational algebra: `WHERE` selects rows, `SELECT` picks columns, `JOIN` combines tables.
- `LIKE` matches text patterns with `%` (any characters) and `_` (one character).
- `GROUP BY` with aggregate functions summarises groups; `WHERE` filters rows before grouping and `HAVING` filters groups after.
- `CASE WHEN ... THEN ... ELSE ... END` creates category columns, like `if`/`elif`/`else`.
- Inner joins keep matching rows; left joins keep every row of the left table and fill gaps with `NULL`.
- Aliases (`AS`) shorten table names and give result columns readable names.
- SQLiteStudio, now called Letos, is a free graphical program for SQLite by Paweł Salawa.

## Further reading

- SQLite documentation of `SELECT`, including joins, `GROUP BY` and `HAVING`: https://www.sqlite.org/lang_select.html
- SQLite expressions, including `CASE`, `LIKE` and `CAST`: https://www.sqlite.org/lang_expr.html
- SQLite aggregate functions: https://www.sqlite.org/lang_aggfunc.html
- Letos (formerly SQLiteStudio): https://letos.org/
- Codd, E. F. (1970). A relational model of data for large shared data banks. *Communications of the ACM*, 13(6), 377–387. https://doi.org/10.1145/362384.362685
