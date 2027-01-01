## Tutorial 25 exercise (self-study): Introduction to Letos and SQL

*Optional self-study: this tutorial is not covered in class and nothing is handed in.*

This exercise goes with [Tutorial 25: SQL I](tu25_SQL_PreClass.md). Work through it on your own, at your own pace.

> **Rules for this tutorial and its exercise.**
>
> - **No AI tools.** Please do not use ChatGPT, Claude, Gemini, GitHub Copilot, or AI features built into an editor, notebook or browser to write, fix or explain your code or your answers.
> - **Only the tools this tutorial asks for.** Use Letos (and, where the tutorial says so, Jupyter in your web browser). IDEs and code editors (such as VS Code, PyCharm, Spyder or Cursor) are not allowed.
> - **Nothing else open.** Keep only this tutorial and the tools it asks you to use open on your computer, and please close all other windows and browser tabs.
>
> Working through these problems yourself is how the skills stick, and the instructor and TAs are always glad to help, in class and in office hours.

If you haven’t already downloaded and installed [Letos](https://letos.org/), do so now (see Tutorial 25). Then start Letos.

### Tour of Letos

Letos is a free graphical program for working with SQLite databases (the widely used SQLite dialect of SQL). It used to be called SQLiteStudio, and the screenshot below was taken under that old name. The menu and button names in this exercise are the ones the program used then; if a name looks slightly different in your version, look for the command that does the same thing.

#### Panes

This is the main window.

<img src="images/SQLiteStudioWindow.png" alt="The main window, with the Databases pane, the SQL editor and the Status pane" style="zoom:50%;" />

*(screenshot from SQLiteStudio, the earlier name of Letos; the window looks very similar)*

It is divided into a few main panes. On the left is the Databases pane. It shows any databases that you have added. Yours is probably empty at the moment (we’ll fix that soon!).

To the right of the Databases pane are two panes, an upper one that has “Query | History” at the top, and a lower one that has “Grid view | Form view” at the top. If you look closely, you’ll see that these 2 panes are actually part of a window called “SQL editor 1” that lives within the main application window.

At the bottom of everything is the Status pane. It shows how long your query took to execute, or an error message if there was an error in your code when you tried to run it. If you don’t see the Status pane, you can turn it on or off in the View menu in the top menu bar. You can also turn other parts of the window on and off there.

#### Accessing a database

In order to access the data in a database, we need to “add” the database and then “connect” to it. We’ll use this idea of connecting to a database again in Tutorial 27, when we use SQL from Python. For this exercise, we’re going to use the ***rexon_metals.db*** database, which is in the `data` folder of the datasets zip on Canvas (*Start here* module). As we’ll soon see for ourselves, it contains customer, order, and product information for the fictional Rexon Metals company.

> **Work on a copy.** SQL commands can change a database (for example when you save a view). Copy `rexon_metals.db` to a folder of your own and add that copy, so the original in your `FDS2` folder stays unchanged.

##### Add a database

To add the database, use the Databases menu in the menu bar (or the “Add a database” button just above the Databases pane). Once you add the database, it will appear in your Databases pane every time you open Letos, until you remove it.

* Databases -> Add a database
* Navigate to your copy of the database file and open it

##### Connect to the database

Now it’s time to connect to the database. This is somewhat like reading a file into Pandas (or Excel or R); it opens the file so that you can interact with it. To connect to the database, first select it in the Databases pane. Then use “Connect to the database” in the Databases menu (or the matching button just above the Databases pane).

* Select the database in the Databases pane
* Databases -> Connect to the database

The database stays connected until you disconnect it, even if you quit and restart Letos, so you can pick up right where you left off.

##### Looking at the database structure

You can explore the structure of the database in the Databases pane. If you have successfully added and connected the rexon_metals.db file, you will see a little expand/collapse arrow next to its icon in the Databases pane. If you click it, you’ll see that the database contains *Tables* and *Views*.

###### Tables

Tables contain the permanent data in the database. The data in the tables are considered sacred and, in many situations, only certain users are given permission to modify them. Regular users can look but can’t touch. The databases we’ll play with are not locked in this way but, for now, we will only query the tables, not modify them.

If you expand the Tables icon, you’ll see that this database contains 3 tables. You can further expand each table to see that it has Columns, Indexes, and Triggers. We’ll ignore the indexes and triggers for now. If you expand the Columns under any table, you can see the column names. Thus, using the Databases pane, you can get a good picture of the structure of the entire database.

###### Views (and Triggers)

Views represent subsets of the data we wish to look at. The word “View” is used to mean both

* A new table – a table in memory only – that shows you a subset of the data
* The SQL code that makes that table

If you double-click the “BEHIND_SCHEDULE” view, a new window opens showing you some SQL code. At the top of this window there are tabs such as “Query” and “Data”, with “Query” selected. If you click “Data”, you’ll see the table generated by the query!

Take a minute to go back to the “Query” and see if you can generally understand what the code is doing.

Once you are finished, close the view’s window (the window of the view, not the whole Letos window!), for example with View -> Close current window in the top menu bar.

Triggers are an important part of SQL, but are beyond our scope for now. Briefly, triggers are SQL code statements that run when something happens to the database. For example, if a company goes out of business, we’d want to delete them from the CUSTOMER table and we’d probably want to delete their orders from the CUSTOMER_ORDER table. Rather than trying to keep track of what all to change when one thing changes, triggers are used to automatically do this. So, in this situation, we could have a trigger that deletes the correct rows from CUSTOMER_ORDER whenever a customer is deleted from the CUSTOMER table.

---

### Basic SQL

Because SQL is a special purpose language, its use is quite limited. Specifically, it is used only to *interact with database files*. Here, “database files” does not refer to “a file that somebody called a ‘data base’ in a meeting”, but rather to a specific file type that follows the specifications of an actual *database file*. For us, these will have the extension “.db” or “.sqlite”.

#### `SELECT` and `FROM`

Now that we’ve connected a database, let’s do some SQL! Let’s see what products Rexon Metals offers – you never know what you might need!

Type this in the SQL editor pane

```sqlite
SELECT * FROM PRODUCT;
```

and run it with the “Execute query” button (in the screenshot, the small blue arrow pointing right, above the editor pane).

And – poof! – the product table appears in the pane beneath the editor pane. Just like a Pandas dataframe, the table has column names across the top to label the variables, and variable values running down the rows.

In the statement above, the asterisk (`*`) is shorthand for “all the columns”. So an English version of the above query would be “Give me all the columns from the product table.” Letos will run a single statement even without the semicolon, but *a semicolon is what ends a statement* in SQL, so it’s better to keep in the habit of writing it.

Let’s just get a couple of columns. To do this, we list the column names after the `SELECT` keyword (instead of the asterisk).

```sqlite
SELECT DESCRIPTION, PRICE
FROM PRODUCT;
```

Now you should see only the description and the price of each product.

Take a minute to play around with the formatting in the above statement. Can you put each word on a separate line? Can you put them all on one line? What happens if you omit the comma?

---

**Try it:**

* Look at the whole customer table.
* Look at just the names and home states in the customer table.

---

#### `WHERE`

By using the `WHERE` keyword, we can specify criteria for the rows. Like this:

```sqlite
SELECT DESCRIPTION, PRICE
FROM PRODUCT
WHERE PRICE > 10;
```

And now you should just see the products that cost more than $10.

---

**Try it:**

* Make the 10 into a decimal number. What happens?
* Use, in turn, `ten`, `'10'` (single quotes) and `'ten'` instead of `10`. What works and what doesn’t?

---

So, as long as a number is written with digits, SQLite can compare it with `PRICE`, even inside single quotes. A word such as `ten` without quotes is read as the name of a column, which does not exist. `'ten'` is text, and SQLite sorts all text after all numbers, so no price is greater than it. (Double quotes, as in `"10"`, are meant for names of tables and columns. Depending on how it was built, SQLite either treats `"10"` as text when no column has that name or reports “no such column”, so always use single quotes for text.)

You can specify more than one logical condition for `WHERE`.

---

**Try it:** Get the product description and price of the items that cost more than \$5 and less than \$10.

---

#### Derived Columns

You can make new columns in your view based on existing columns. For example, let’s say that sales tax is 8%. We could see how much tax would be charged for each item like this:

```sqlite
SELECT PRICE, PRICE * 0.08 AS TAX
FROM PRODUCT;
```

---

**Try it:** Make a view that shows the price and a total price (the price plus the tax).

---

#### Exporting View Data

You can export the results of your queries to a .csv file with the “Export results” button just above the editor pane. This brings up a dialog that lets you name the file to be exported and pick its format (CSV, for reading into a Pandas dataframe).

---

**Try it:** Export the data from one of the above queries, and then read it into a Pandas dataframe in Jupyter with `pd.read_csv()`.

---

#### Saving a View

Once you have a query the way you want it, you can save it as a view for later use. In other words, if the data in the tables get updated, you don’t have to re-write your query to get an updated table, you just re-run your saved view! To save your current SQL code as a view, use the “Create view from query” button at the top of the editor pane. Once saved, your view is there for evermore or until you delete it (whichever comes first). (This changes the database file, which is why we work on a copy.)

### Summary

We should now be able to use Letos to accomplish a few basic tasks:

* access a database
* write simple SQL queries
* export query results to a .csv file
* save a query as a view for future use

And that’s a pretty good start for gaining a functional understanding of SQL!
