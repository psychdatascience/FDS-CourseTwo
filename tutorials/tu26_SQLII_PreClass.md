## Tutorial 26: SQL II: Further SQL Queries

**Before you start (optional):** the [background reading for this tutorial](readings/tu26_SQLII_Reading.md) tells the history of the ideas and tools, adds extra code examples, and helps you prepare for the exercises.

*Optional self-study: this tutorial is not covered in class and nothing is handed in.*

> **Rules for this tutorial and its exercise.**
>
> - **No AI tools.** Please do not use ChatGPT, Claude, Gemini, GitHub Copilot, or AI features built into an editor, notebook or browser to write, fix or explain your code or your answers.
> - **Only the tools this tutorial asks for.** Use Letos (and, where the tutorial says so, Jupyter in your web browser). IDEs and code editors (such as VS Code, PyCharm, Spyder or Cursor) are not allowed.
> - **Nothing else open.** Keep only this tutorial and the tools it asks you to use open on your computer, and please close all other windows and browser tabs.
>
> Working through these problems yourself is how the skills stick, and the instructor and TAs are always glad to help, in class and in office hours.

### 1. Introduction

In this tutorial, we will expand on the basic `SELECT - FROM - WHERE` SQL statements. Specifically, we will learn to

* do a whole lot more with the `WHERE` clause
* use `CASE - WHEN` to make new columns based on existing columns
* define “aliases” to make code more descriptive or more concise
* use `JOIN` to integrate information across tables

We’ll be using 2 databases in this tutorial, `rexon_metals.db` and a new database, `weather_stations.db`. Both are in the `data` folder of the datasets zip on Canvas (*Start here* module). As in Tutorial 25, copy them to a folder of your own and add the copies to Letos, so the originals stay unchanged.

- `rexon_metals.db` - 3 tables: CUSTOMER, CUSTOMER_ORDER, PRODUCT
- `weather_stations.db` - a single table: STATION_DATA

### 2. More WHERE Clause Use

#### WHERE on text data

The following should make sense to you (run it anyway, just to confirm).

```sqlite
SELECT *
FROM customer
WHERE state = 'TX';
```

Notice the **single quotes** around `'TX'`: in SQL, single quotes mark text values, and a single `=` tests for equality.

No surprise there. But what if we wanted all the rows in which part of a text column matched a pattern? To do this, we can use the `LIKE` keyword with a text pattern containing one or both of the wildcards `%` and `_`. The percent sign matches any number of characters (including none), and the underscore matches exactly one character. So

* `'%'` - matches, for example, `'hello'`, `'h'`, `'World'`, or `'yada123blah456yada'`
* `'_'` - matches, for example, `'a'`, `'K'`, `'1'` but **not** `'apple'`, `'King'`, or `'11'`

Perhaps the name of the company we want to look at is on the tip of our tongue, but we’re pretty sure it starts with “R”. To select the customers whose name starts with “R”, we could make a query like this

```sqlite
SELECT *
FROM customer
WHERE name LIKE 'R%';
```

Or perhaps we want to search in a fairly tight geographical region. We could filter on the first three digits of the ZIP code. To do this, we `CAST` the integer column `zip` to text with `CAST(zip AS TEXT)` before the `LIKE` comparison.

```sqlite
SELECT *
FROM customer
WHERE CAST(zip AS TEXT) LIKE '750%';
```

Finally, if we wanted all the weather records in which the 2nd letter of the `report_code` was “F”, we could do this (in `weather_stations.db`).

```sqlite
SELECT *
FROM station_data
WHERE report_code LIKE '_F%';
```

This matches any single character in the first position, an “F” in the second position, and then anything of any length afterwards.

---

**Try it:** List the customers whose name contains the word “Construction” anywhere in it.

---

#### WHERE Clauses with Booleans and AND

We can, of course, filter on true/false (Boolean) columns too, for example on weather conditions.

```sqlite
SELECT *
FROM station_data
WHERE precipitation > 0 AND fog = 1;
```

You’re probably thinking something like “Wait, why do we have to test for `fog = 1`? Since it’s Boolean, can’t we just do something like this?”

```sqlite
SELECT *
FROM station_data
WHERE precipitation > 0 AND fog;
```

Try it! It works in SQLite, which stores true and false as the integers 1 and 0, but some other databases accept only one of the two forms.

#### WHERE Clauses using BETWEEN, AND, OR, and IN

These work exactly like we’d expect. So, for example, getting products within a certain price range goes like this (`BETWEEN` includes both ends)

```sqlite
SELECT * FROM product
WHERE price BETWEEN 5 AND 10;
```

And here is how to get the weather data from April and May when there was rain or hail.

```sqlite
SELECT * FROM station_data
WHERE month IN (4, 5) AND (rain = 1 OR hail = 1);
```

Note that the first set of parentheses is needed for the `IN`, and the second set makes sure the comparisons are combined in the right order.

#### Grouping and Sorting: GROUP BY and ORDER BY

##### GROUP BY

`GROUP BY` is used when you need to *aggregate* data, like counting the number of observations or computing the average within each group listed after `GROUP BY`. For example, let’s group by year and calculate the average temperature.

```sqlite
SELECT year, AVG(temperature)
FROM station_data
GROUP BY year;
```

An **aggregate function** turns many rows into one number. `COUNT`, `SUM`, `AVG`, `MIN` and `MAX` are in every SQL dialect, and SQLite also has a few more, such as `group_concat` (which glues text values together) and `total`.

##### ORDER BY

We can sort data by any column in ascending (`ASC`, the default) or descending (`DESC`) order. To sort the station data by temperature in descending order, do

```sqlite
SELECT * FROM station_data
ORDER BY temperature DESC;
```

---

**Try it:** Count the number of weather reports for each year with `COUNT(*)`, and sort the result by year. Which year has the most reports?

---

### 3. CASE

SQL has a `CASE - WHEN - ELSE` construct that works like an `if`/`elif`/`else` chain in Python: the conditions are checked in order, and the first one that is true wins. So we can make a new column to categorize days based on temperature like this

```sqlite
SELECT station_number, temperature,
CASE
    WHEN temperature > 80 THEN 'Hot'
    WHEN temperature BETWEEN 50 AND 80 THEN 'Mild'
    ELSE 'Cold'
END AS weather_condition
FROM station_data;
```

### 4. Aliases

#### Table Aliases

A table alias is a temporary name given to a table in a SQL query. The alias is used for the duration of the query and does not change the table's name outside of that query.

##### Why Use Table Aliases?

1. **Simplification**: When table names are long or complex, aliases can simplify their references in the query.
2. **Clarification**: In queries involving multiple tables, aliases help clarify which columns are coming from which tables.
3. **Necessity**: In self-joins, where a table joins to itself, aliases are necessary to distinguish the different instances of the table.

##### Syntax

The syntax to define a table alias is straightforward. After the table name, you place the keyword `AS` followed by the alias name. The `AS` keyword is optional but can make the query clearer. Here’s the general syntax:

```sqlite
SELECT column1, column2
FROM table_name AS alias_name
WHERE alias_name.column1 = condition;
```

Note the dot syntax to refer to a column through the alias.

#### Column Aliases

You can also create aliases for columns, either to shorten their names or to give more descriptive names to the columns of the result.

##### Syntax

The syntax for column aliases follows a similar pattern. After the column name, you place the `AS` keyword followed by the alias name for the column:

```sqlite
SELECT column_name AS alias_name FROM table_name;
```

##### Example

Assign aliases to some columns in `rexon_metals.db` to make the view more descriptive:

```sqlite
SELECT description AS product_material,
price AS product_price
FROM product;
```

In this example, `product_material` and `product_price` are aliases for the `description` and `price` columns of the `product` table, making the output more understandable.

### 5. JOINs

Joining information from multiple tables is a fundamental part of SQL. After all, why have a relational database with multiple logically organized tables if there is no way to integrate the data across tables? There are four basic join types, but we mostly use just two of them, the “inner join” and the “left join”.

#### Explanation of JOIN Types

- **INNER JOIN**: Returns rows when there is a match in both tables.
- **LEFT JOIN**: Returns all rows from the left table, and the matched rows from the right table.
- **RIGHT JOIN** and **FULL JOIN**: A right join keeps all rows of the right table; a full join keeps all rows of both tables. SQLite has supported both since version 3.39.0 (2022); older versions did not. A `RIGHT JOIN` is always the same as a `LEFT JOIN` with the tables swapped, so you never strictly need it.

Here is a diagram showing the four types of joins. A represents the left table and B represents the right table.

<img src="data/SQL-Join-Types.png" alt="SQL JOIN explained - IONOS" style="zoom:50%;" />

Most often, we want an inner join; in SQL, you can write this as `INNER JOIN`, but it is also the default if you just write `JOIN`.

#### INNER JOIN

Let’s say we want to look at just the customers who have actually ordered something. To do this, we “join” the tables and get the names from the `customer` table of the customers whose `customer_id` appears in the `customer_order` table:

```sqlite
SELECT c.name
FROM customer_order AS co
INNER JOIN customer AS c ON co.customer_id = c.customer_id;
```

Note the use of aliases to shorten the comparison. (Re-Barre Construction appears three times, once for each of its orders; `SELECT DISTINCT c.name` would list each customer only once.)

Since `JOIN` alone defaults to `INNER JOIN` and the `AS`'s are optional here, this also works:

```sqlite
SELECT c.name
FROM customer_order co
JOIN customer c ON co.customer_id = c.customer_id;
```

Now let’s add another join to get some product information for the companies that actually ordered something. To find all orders along with their product descriptions and customer information, we could do this:

```sqlite
SELECT c.name, p.description, p.price
FROM customer_order AS co
INNER JOIN customer AS c ON co.customer_id = c.customer_id
INNER JOIN product p ON co.product_id = p.product_id;
```

#### LEFT JOIN

To list all customers and their orders, *including those who have not placed any orders*, we can use a left join:

```sqlite
SELECT c.name, p.description, p.price
FROM customer c
LEFT JOIN customer_order co ON c.customer_id = co.customer_id
LEFT JOIN product p ON co.product_id = p.product_id;
```

This will produce a view with “NULL” values for the description and price if a company has yet to order anything.

---

**Try it:** Starting from the left join above, list only the customers who have never placed an order. (Hint: a missing value is tested with `IS NULL`, not with `= NULL`.)

---

#### Aggregating Data with JOINs

We can use `GROUP BY` to compute aggregations after the join. We can also use `ORDER BY` to sort the output. Here, we compute the total amount of money spent by each of our customers, and sort the output from highest to lowest, so we can see who our big spenders are!

```sqlite
SELECT c.name, SUM(p.price * co.order_qty) AS total_spent
FROM customer c
JOIN customer_order co ON c.customer_id = co.customer_id
JOIN product p ON co.product_id = p.product_id
GROUP BY c.name
ORDER BY total_spent DESC;
```

So Marsh Lane Metal Works is our biggest customer by money spent. They only ordered one time, but it was a fair amount of steel, one of the more expensive products.

#### Using Aliases with JOIN

Aliases are completely optional. They can make columns in a view more descriptive, as we saw above, or you can use them to make the `SELECT` clause and the comparisons following a `JOIN` a bit shorter.

Consider a query on the `rexon_metals.db` database where we need to join the `customer`, `product`, and `customer_order` tables. Without aliases, it looks like this:

```sqlite
SELECT customer.name, product.description, product.price
FROM customer_order
JOIN customer ON customer_order.customer_id = customer.customer_id
JOIN product ON customer_order.product_id = product.product_id;
```

Here’s the same query using aliases to make it more concise:

```sqlite
SELECT c.name, p.description, p.price
FROM customer_order co
JOIN customer c ON co.customer_id = c.customer_id
JOIN product p ON co.product_id = p.product_id;
```

In this example, `co` is an alias for `customer_order`, `c` for `customer`, and `p` for `product`. These are used to refer to the respective tables in the `JOIN` conditions and when selecting columns, to make everything more compact.

Whether you use aliases or not is totally up to you (or your boss or team leader…).

### 6. Exercises

These two exercises are for practice; nothing is handed in. Write each query in Letos, check its result, and save it as a view (in your copy of the database).

#### Exercise A: Wet and dry stations

In `weather_stations.db`, make a view with three columns: 1) `station_number`, 2) `days_with_rain`, the number of days on which the station reported rain (`rain = 1`), counted with an aggregation after a `WHERE` filter and a `GROUP BY`, and 3) `station_type`, which is “Wet Station” if the station had more than 6 days with rain and “Dry Station” otherwise. Order the view by `days_with_rain`, from most to fewest.

Hint: Since the weather station data is a single table, we won’t need a join, but we will need an aggregation and a `CASE - WHEN - ELSE`. Stations that never reported rain will not appear in the view; that is fine here.

#### Exercise B: What each order cost

Use `JOIN` to create a view from `rexon_metals.db` showing the customer name (`customer.name`) and the price paid (`customer_order.order_qty * product.price`) for each order.

### 7. Summary

We have learned quite a bit in this tutorial. Specifically, we have learned to

* do more with `WHERE` filtering
* summarize groups with `GROUP BY` and sort with `ORDER BY`
* make new informative or summary columns with `CASE`
* use aliases for tables or columns if desired
* `JOIN` columns from different tables, integrating information across the database tables

With that, we actually have a fairly complete, albeit basic, SQL mental toolbox! The rest is just practice, practice, practice. In Tutorial 27 we will run the same kind of queries from Python.
