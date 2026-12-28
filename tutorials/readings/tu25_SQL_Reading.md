*Reading for Tutorial 25: SQL I, databases and queries (optional self-study). Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# SQL I: Conceptual Foundations of Databases and SQL

Tutorial 25 introduces SQL as a practical tool for getting data out of a database. This reading steps back to explain why databases exist, how they organise knowledge, where SQL and SQLite came from, and what role databases play in behavioural data science. It ends with a few extra examples you can run in Python and some tips for the exercise.

## From data files to data systems

Early in training, most of us think of data as a single table: a spreadsheet, a CSV file, or a pandas DataFrame. Rows are observations (trials, participants) and columns are variables (reaction time, condition, accuracy). That picture matches how we design experiments, but it becomes awkward as data grow.

Consider a moderately complex study: participants, sessions, stimuli, responses, questionnaires and experimental conditions are all different kinds of things. If you store all of them in one table, the same information is repeated on many rows (a participant's age on every one of their 2,000 trials). Repetition wastes space, and worse, it invites inconsistencies: if one copy is corrected and another is not, which is right?

A **database** is better thought of as a **data system**: a set of linked tables, each describing one kind of thing, plus rules that keep them consistent.

## Codd's relational model

The modern database began with a 1970 paper by **Edgar F. Codd**, a mathematician working at IBM: *A Relational Model of Data for Large Shared Data Banks*, in *Communications of the ACM*. Codd proposed that data should be stored as **relations**, a concept from set theory, and that users should describe *what* data they want, not *how* the computer should find it. Codd received the Turing Award in 1981 for this work.

The vocabulary from the tutorial comes straight from Codd:

| everyday word | relational word |
|---|---|
| table | relation |
| row | tuple |
| column | attribute |

Tables are linked through **keys**. A **primary key** uniquely identifies each row of a table (a participant ID in a Participants table). A **foreign key** is a column in another table that refers to that primary key (the participant ID stored with each trial). Following keys from table to table is how you answer a question like "which courses is this student taking?" in the tutorial.

Splitting data so that each fact is stored in exactly one place is called **normalisation**. When a new course is offered, only the Courses table changes; when a student registers, only the Enrollment table changes.

## SQL: a language of inquiry

At IBM in the early 1970s, **Donald Chamberlin** and **Raymond Boyce** designed a language for Codd's model called **SEQUEL** (Structured English Query Language). Because "SEQUEL" was already a trademark of another company, the name was shortened to **SQL**. That is why you will hear both "ess-cue-ell" and "sequel". The first commercial SQL database was released in 1979 by Relational Software, Inc., the company now called Oracle. SQL became an ANSI standard in 1986 and an ISO standard in 1987, and it remains one of the most widely used languages in data work.

SQL is a **declarative** language. In Python you write step-by-step instructions: loop over the rows, check a condition, collect the results. In SQL you **declare** what you want:

```sql
SELECT Name FROM Students WHERE Year = 2;
```

and the database engine decides how to find it efficiently. This is why a small vocabulary (`SELECT`, `FROM`, `WHERE`) gives so much power, and why the same query works on ten rows or ten million.

## Queries and views: reproducible data access

A **query** never changes the tables. It produces a new, temporary table in memory, the result. If you want to keep a query, you can save it as a **view**: the saved SQL code, which produces an up-to-date result every time it runs. This matters for science: a saved query is not just a dataset, it is a **procedure** for producing the dataset, so you can recreate your analysis table exactly, even after the database has been updated. In practice, the typical workflow is: query the database with SQL, load the result into pandas, then analyse and visualise it in Python.

## SQLite and Letos (formerly SQLiteStudio)

SQL comes in many dialects (Oracle, PostgreSQL, MySQL, Microsoft SQL Server). They share the same core, so what you learn in one carries over. In this course we use **SQLite**, created by **D. Richard Hipp**. He designed it in 2000 while working on software for the US Navy, and version 1.0 was released in August 2000. SQLite is unusual in three ways:

- It is **serverless**: the whole database lives in a **single ordinary file** (for example `rexon_metals.db`), with no separate database server to install or run.
- It is in the **public domain**: free for any use.
- It is everywhere. Its developers describe it as the most widely deployed database engine: it is built into web browsers, phones and operating systems, and it comes with Python as the `sqlite3` module (Tutorial 27).

**Letos**, the program used in the tutorial, was called **SQLiteStudio** until its recent renaming. It is a free, open-source graphical program for browsing and querying SQLite databases, written by **Paweł Salawa** and released under the GPL licence. It runs on Windows, macOS and Linux. The project has since been renamed **Letos** ("formerly known as SQLiteStudio", as its website says), so if you look for it online, you may find it under that name at [letos.org](https://letos.org/).

## Beyond relational databases

Relational databases are not the only kind. Over the past two decades, systems grouped under the label **NoSQL** ("not only SQL") have been developed for data that don't fit neatly into tables:

- **Document databases** such as **MongoDB** store flexible, nested records (JSON-like documents) whose fields can differ from record to record, convenient for complex logs from online experiments.
- **Key-value stores** such as **Redis** retrieve a value very quickly when you know its key; they are often used for caching.
- **Graph databases** such as **Neo4j** store nodes and edges, useful for social networks or semantic networks.
- **Column-oriented** analytical databases store data by column, which makes large aggregations fast.

These systems complement relational databases rather than replace them, and one project may use several. Relational databases remain the clearest foundation for understanding structured data, filtering, joining and reproducible queries.

## Links to behavioural science

Large behavioural datasets are almost always relational: cohort studies with repeated visits, neuroimaging archives with participants, scans and derived measures, online experiments with sessions, trials and responses. Database **constraints** act as safeguards for scientific validity: for example, a trial cannot refer to a participant ID that does not exist. Knowing SQL lets you get exactly the subset you need from such resources, and documents how you got it.

## More code examples

You can practise SQL without any extra program: Python's built-in `sqlite3` module can create a database **in memory** (it disappears when the program ends). The examples below build a tiny study database with two linked tables.

**Creating linked tables.** `participant_id` is the primary key of `participants` and a foreign key in `trials`.

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.executescript('''
CREATE TABLE participants (participant_id INTEGER PRIMARY KEY, age INTEGER, group_name TEXT);
CREATE TABLE trials (trial_id INTEGER PRIMARY KEY, participant_id INTEGER
                     REFERENCES participants(participant_id), rt REAL, correct INTEGER);
INSERT INTO participants VALUES (1, 19, 'control'), (2, 22, 'training'), (3, 20, 'training');
INSERT INTO trials (participant_id, rt, correct) VALUES
  (1, 512, 1), (1, 640, 0), (2, 455, 1), (2, 470, 1), (3, 701, 0), (3, 498, 1);
''')
for row in con.execute('SELECT * FROM participants'):
    print(row)
con.close()
```

**Selecting columns and rows.** `SELECT` chooses columns, `WHERE` chooses rows, and conditions can be combined with `AND` and `OR`.

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.execute('CREATE TABLE trials (participant_id INTEGER, rt REAL, correct INTEGER)')
con.executemany('INSERT INTO trials VALUES (?, ?, ?)',
                [(1, 512, 1), (1, 640, 0), (2, 455, 1), (2, 470, 1), (3, 701, 0), (3, 498, 1)])
query = 'SELECT participant_id, rt FROM trials WHERE correct = 1 AND rt < 500'
print(con.execute(query).fetchall())
con.close()
```

**One fact, one place.** Changing a participant's group in the normalised design is a single update, and every query that joins the tables sees the change at once.

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.executescript('''
CREATE TABLE participants (participant_id INTEGER PRIMARY KEY, group_name TEXT);
CREATE TABLE trials (participant_id INTEGER, rt REAL);
INSERT INTO participants VALUES (1, 'control'), (2, 'training');
INSERT INTO trials VALUES (1, 512), (1, 640), (2, 455), (2, 470);
UPDATE participants SET group_name = 'training' WHERE participant_id = 1;
''')
query = '''SELECT p.group_name, t.rt FROM trials t
           JOIN participants p ON p.participant_id = t.participant_id'''
print(con.execute(query).fetchall())
con.close()
```

## Getting ready for the in-class exercise

The exercise is done in Letos with the `rexon_metals.db` database. Here are the ideas you need, shown on a different, made-up table of books.

**Look before you query.** Start by looking at a whole table (`SELECT * FROM ...`) and at the list of its columns in the Databases pane. Column names must be spelled exactly; SQL keywords and names are not case-sensitive, but spelling mistakes cause "no such column" errors.

**Choosing columns, filtering rows and computing new columns.** A **derived column** is computed from other columns, and `AS` gives it a name:

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.execute('CREATE TABLE books (title TEXT, pages INTEGER, price REAL)')
con.executemany('INSERT INTO books VALUES (?, ?, ?)',
                [('Memory', 320, 18.5), ('Attention', 210, 12.0), ('Emotion', 450, 25.0)])
query = '''SELECT title, price, price / pages * 100 AS price_per_100_pages
           FROM books
           WHERE pages > 250'''
for row in con.execute(query):
    print(row)
con.close()
```

**Ranges.** To keep rows between two values, combine two comparisons with `AND` (or use `BETWEEN low AND high`, which includes both ends).

**Quotes in SQL.** In standard SQL, **single quotes** mark text values (`'Memory'`), and double quotes mark names of tables or columns. A word without quotes is read as a name. SQLite is lenient and tries to make sense of mixed-up quotes, which is why some queries "work" in surprising ways. When you experiment with numbers written in different ways in the tutorial, think about whether SQLite reads each one as a number, as text, or as a column name.

**Saving and reusing queries.** A view stores the query, not the result:

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.execute('CREATE TABLE books (title TEXT, price REAL)')
con.executemany('INSERT INTO books VALUES (?, ?)', [('Memory', 18.5), ('Attention', 12.0)])
con.execute('CREATE VIEW cheap_books AS SELECT title FROM books WHERE price < 15')
print(con.execute('SELECT * FROM cheap_books').fetchall())
con.execute("INSERT INTO books VALUES ('Language', 9.0)")
print(con.execute('SELECT * FROM cheap_books').fetchall())   # the view is up to date
con.close()
```

**From SQL to pandas through a CSV file.** Letos can export a result as a `.csv` file, which pandas reads with `pd.read_csv`. Here the export is imitated with Python's `csv` module:

```python
import csv
import sqlite3
import pandas as pd

con = sqlite3.connect(':memory:')
con.execute('CREATE TABLE books (title TEXT, price REAL)')
con.executemany('INSERT INTO books VALUES (?, ?)', [('Memory', 18.5), ('Attention', 12.0)])
cur = con.execute('SELECT title, price FROM books')
with open('books.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow([col[0] for col in cur.description])   # the column names
    writer.writerows(cur.fetchall())
con.close()
print(pd.read_csv('books.csv'))
```

## Key ideas

- A database is a data system: linked tables, each describing one kind of thing, kept consistent by keys and constraints.
- Codd's relational model (1970) stores data as relations (tables) linked by primary and foreign keys.
- SQL (from IBM's SEQUEL) is declarative: you say what you want, and the engine decides how to get it.
- Queries never change the tables; a view saves the query so the result can be reproduced at any time.
- SQLite (D. Richard Hipp, 2000) stores a whole database in one file and comes with Python; SQLiteStudio (now Letos) is a free graphical program for working with it.
- NoSQL systems (document, key-value, graph, column) complement relational databases for other kinds of data.

## Further reading

- Codd, E. F. (1970). A relational model of data for large shared data banks. *Communications of the ACM*, 13(6), 377–387. https://doi.org/10.1145/362384.362685
- SQLite home page and documentation: https://www.sqlite.org/
- SQLite's own guide to when to use it: https://www.sqlite.org/whentouse.html
- SQL as understood by SQLite: https://www.sqlite.org/lang.html
- Letos (formerly SQLiteStudio): https://letos.org/
