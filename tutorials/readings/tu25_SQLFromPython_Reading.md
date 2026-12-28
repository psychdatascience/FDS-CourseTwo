*Reading for Tutorial 25: SQL III, SQLite from Python (optional self-study). Optional: this reading is not required, but it will help you understand the material and prepare for the exercises.*

# SQL III: SQLite from Python with sqlite3 and pandas

In Tutorials 23 and 24 you wrote SQL in SQLiteStudio. Tutorial 25 brings SQL into Jupyter: you connect to a database from Python, send queries, and load the results straight into a pandas DataFrame, without exporting CSV files by hand. This reading explains the tools that make this possible, where they came from, why query parameters matter, and how to prepare for the tutorial's tasks.

## Why query a database from Python?

A typical data-science workflow has three steps: get the data you need from where it is stored, analyse it, and report the results. Databases are built for the first step: storing, linking and retrieving data reliably. Python is built for the other two: statistics, models and figures. Running SQL from Python joins the two in one notebook, and it makes the whole path from raw database to figure **reproducible**: anyone who runs the notebook gets the same table from the same query.

## The sqlite3 module

Python comes with **SQLite** built in. The `sqlite3` module was written by **Gerhard Häring** (originally as a separate package called *pysqlite*) and became part of Python's standard library in Python 2.5, in 2006. Because SQLite stores a whole database in one file and needs no server (Tutorial 23), `import sqlite3` is all you need: there is nothing else to install.

The module follows a standard interface shared by most Python database libraries, the **Python Database API Specification v2.0** (PEP 249). Learning it once helps you with other databases too, such as PostgreSQL or MySQL, whose Python libraries use the same pattern:

1. **Connect**: `con = sqlite3.connect('file.db')` opens the file (and creates it if it does not exist, so a typo in the path silently creates an empty database).
2. **Cursor**: `cur = con.cursor()` creates an object that sends queries and holds their results.
3. **Execute**: `cur.execute('SELECT ...')` runs a query.
4. **Fetch**: `cur.fetchall()` returns all result rows as a list of tuples; `cur.fetchone()` returns the next row.
5. **Commit** changes if you modified the database: `con.commit()`.
6. **Close**: `con.close()`.

## Parameters and SQL injection

It is tempting to build a query by pasting a Python value into a string, for example with an f-string. Don't. If the value comes from a user or a file, it can contain SQL that changes what the query does. This is called **SQL injection**, and it is one of the most common security problems in software; the web comic *xkcd* made it famous with a student nicknamed "Little Bobby Tables" (https://xkcd.com/327/). The Python documentation is direct: always use **placeholders** instead of string formatting to put Python values into SQL statements. In `sqlite3` the placeholder is a question mark, and the values are passed separately as a tuple:

```python
import sqlite3

con = sqlite3.connect(':memory:')
cur = con.cursor()
cur.execute('CREATE TABLE product (description TEXT, price REAL)')
cur.executemany('INSERT INTO product VALUES (?, ?)', [('Pen', 1.5), ('Lamp', 24.0)])
max_price = 10
cur.execute('SELECT * FROM product WHERE price < ?', (max_price,))
print(cur.fetchall())
con.close()
```

Placeholders also avoid quoting mistakes (a name such as *O'Brien* contains a quote) and let the database handle numbers and text correctly. Note the comma in `(max_price,)`: a tuple with one item needs it.

## pandas and SQL

**pandas** was created by **Wes McKinney**, who started it in 2008 for financial data analysis and released it as open source soon after. Its function `pd.read_sql_query(query, con)` runs a query on a connection and returns the result as a DataFrame, with the column names from the query. It accepts `params=` for placeholders, just like `execute`. The reverse direction also exists: `df.to_sql('table_name', con)` writes a DataFrame into a database table.

A useful rule of thumb: let SQL do the filtering and joining that databases are good at (especially on large tables, where you don't want to load everything), and let pandas do the statistics, reshaping and plotting.

## Closing connections, and what `with` does

An open connection can keep the database file locked, and changes that were not committed are lost when the program ends. Close connections when you are done. One detail surprises many people: using a connection in a `with` block **commits** (or rolls back, on an error) the changes made inside it, but it does **not** close the connection; the Python documentation says so explicitly. To close automatically, wrap the connection in `contextlib.closing`, as in the examples below.

## More code examples

All examples use an in-memory database (`':memory:'`), so they run anywhere and leave no files behind.

**The full cycle: connect, create, insert, query, close.** `executemany` inserts many rows with one statement and placeholders.

```python
import sqlite3

con = sqlite3.connect(':memory:')
cur = con.cursor()
cur.execute('CREATE TABLE sessions (pid INTEGER, condition TEXT, score REAL)')
rows = [(1, 'music', 14.5), (2, 'silence', 17.0), (3, 'music', 12.0), (4, 'silence', 16.5)]
cur.executemany('INSERT INTO sessions VALUES (?, ?, ?)', rows)
con.commit()

cur.execute('SELECT condition, AVG(score) FROM sessions GROUP BY condition')
print(cur.fetchall())
con.close()
```

**Why placeholders matter.** A harmless-looking search box receives a cleverly written value. Pasted into the query string, it changes the meaning of the query and returns every row. Passed as a parameter, it is treated as plain text and matches nothing.

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.execute('CREATE TABLE patients (name TEXT, diagnosis TEXT)')
con.executemany('INSERT INTO patients VALUES (?, ?)', [('A', 'anxiety'), ('B', 'insomnia')])

user_input = "x' OR '1'='1"
unsafe = f"SELECT * FROM patients WHERE name = '{user_input}'"
print('pasted into the string:', con.execute(unsafe).fetchall())
print('passed as a parameter :', con.execute('SELECT * FROM patients WHERE name = ?', (user_input,)).fetchall())
con.close()
```

**From DataFrame to database and back.** `to_sql` stores a DataFrame as a table; `read_sql_query` with `params=` brings back a filtered subset as a DataFrame.

```python
import sqlite3
import pandas as pd

df = pd.DataFrame({'pid': [1, 2, 3, 4, 5],
                   'age': [19, 24, 31, 22, 45],
                   'anxiety': [12, 18, 9, 15, 7]})
con = sqlite3.connect(':memory:')
df.to_sql('survey', con, index=False)
young = pd.read_sql_query('SELECT * FROM survey WHERE age < ?', con, params=(25,))
print(young)
con.close()
```

**Closing automatically.** `contextlib.closing` closes the connection at the end of the block, and the inner `with con:` commits the changes.

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(':memory:')) as con:
    with con:                                   # commits on success
        con.execute('CREATE TABLE t (x INTEGER)')
        con.execute('INSERT INTO t VALUES (42)')
    print(con.execute('SELECT x FROM t').fetchone())
# here the connection is closed
```

## Getting ready for the exercises

Tutorial 25 walks you through connecting to `rexon_metals.db`, running queries with a cursor, using placeholders, loading results into pandas (including a three-table join), exploring the DataFrame, and closing the connection. Here are the techniques on a different, made-up database.

**Paths.** `sqlite3.connect('./data/rexon_metals.db')` looks for the file relative to the folder the notebook is running in. If you get an error such as "no such table", check the path first: connecting to a file that does not exist creates a new, empty database rather than raising an error. Running `SELECT name FROM sqlite_master WHERE type = 'table'` lists the tables in a database and is a quick way to check you opened the right file:

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.execute('CREATE TABLE stimuli (id INTEGER, word TEXT)')
con.execute('CREATE TABLE responses (stim_id INTEGER, rt REAL)')
print(con.execute("SELECT name FROM sqlite_master WHERE type = 'table'").fetchall())
con.close()
```

**Several placeholders.** Each `?` is filled, in order, by the items of the tuple. Patterns for `LIKE` are passed as parameters too:

```python
import sqlite3

con = sqlite3.connect(':memory:')
con.execute('CREATE TABLE words (word TEXT, length INTEGER, frequency REAL)')
con.executemany('INSERT INTO words VALUES (?, ?, ?)',
                [('cat', 3, 120.0), ('castle', 6, 15.0), ('cart', 4, 30.0), ('dog', 3, 110.0)])
query = 'SELECT * FROM words WHERE length BETWEEN ? AND ? AND word LIKE ?'
print(con.execute(query, (3, 4, 'ca%')).fetchall())
con.close()
```

**Joins into a DataFrame, then pandas.** A join written in SQL arrives in pandas as an ordinary DataFrame. Computed columns need an alias (`AS`) to get a readable column name. After that, `describe`, `sort_values` and `groupby` work as usual. Select the numeric column you want to summarise before calling `.sum()` or `.mean()` on groups, because text columns cannot be added up:

```python
import sqlite3
import pandas as pd

con = sqlite3.connect(':memory:')
con.executescript('''
CREATE TABLE stimuli (id INTEGER PRIMARY KEY, word TEXT, emotional INTEGER);
CREATE TABLE responses (pid INTEGER, stim_id INTEGER, rt REAL);
INSERT INTO stimuli VALUES (1, 'joy', 1), (2, 'table', 0), (3, 'fear', 1);
INSERT INTO responses VALUES (1, 1, 540), (1, 2, 610), (1, 3, 580), (2, 1, 500), (2, 2, 650), (2, 3, 530);
''')
query = '''
SELECT r.pid, s.word, s.emotional, r.rt / 1000.0 AS rt_seconds
FROM responses AS r
JOIN stimuli AS s ON r.stim_id = s.id
'''
df = pd.read_sql_query(query, con)
con.close()

print(df.sort_values(by='rt_seconds', ascending=False).head(3))
print(df.groupby('emotional')['rt_seconds'].mean())
print(df['rt_seconds'].describe().round(3))
```

Notice that the connection could be closed right after `read_sql_query`: the DataFrame is a copy of the result and no longer needs the database.

**Cursor results are tuples.** `fetchall()` returns a list of tuples, and `fetchone()` a single tuple (or `None` when there are no more rows). To get one value, take the first item: `cur.fetchone()[0]`. The column names are in `cur.description`.

## Key ideas

- Python's built-in `sqlite3` module (part of the standard library since Python 2.5) lets you work with SQLite databases without installing anything.
- The pattern is the same for most databases (PEP 249): connect, cursor, execute, fetch, commit, close.
- Always pass values with `?` placeholders, never by pasting them into the query string, to avoid SQL injection and quoting errors.
- `pd.read_sql_query` turns a query result into a DataFrame; `df.to_sql` writes a DataFrame into a table.
- Let SQL filter and join; let pandas analyse and plot.
- A `with` block on a connection commits but does not close it; close connections yourself or use `contextlib.closing`.

## Further reading

- Python documentation for `sqlite3`: https://docs.python.org/3/library/sqlite3.html
- PEP 249, the Python Database API Specification v2.0: https://peps.python.org/pep-0249/
- pandas documentation for `read_sql_query`: https://pandas.pydata.org/docs/reference/api/pandas.read_sql_query.html
- pandas documentation for `DataFrame.to_sql`: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.to_sql.html
- SQLite home page: https://www.sqlite.org/
