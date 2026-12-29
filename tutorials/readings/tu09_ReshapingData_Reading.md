# Background reading: reshaping and combining data

*Reading for Tutorial 09: Reshaping and combining data: merge, melt, pivot and groupby. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

In [Tutorial 09](../tu09_ReshapingData_PreClass.ipynb) you take a made-up Stroop study that arrives in five files (participants, two sessions of trials, a session log and a questionnaire) and turn it into one tidy table and one figure. Along the way you reshape tables with `melt()` and `pivot()`, combine them with `concat()` and `merge()`, and summarize them with `groupby()`. This reading tells where these ideas came from (they are older than pandas, and older than most of the computers they now run on), explains why psychology data so often need reshaping, gives extra examples that you can run, and ends with tips for the in-class exercise.

**How to use this reading.** It takes about 20 minutes to read, a little longer if you run the examples. Every example below is short, builds its own tiny data frame, and was run with pandas 3 before it was printed here, so the output you see is the output you will get. Copy any of them into a notebook cell and change the numbers to see what happens. Nothing here is graded.

## Tables, relations and joins: Codd's idea

In 1970 **Edgar F. Codd**, a computer scientist working at IBM, published a paper called "A Relational Model of Data for Large Shared Data Banks" in the journal *Communications of the ACM*. At the time, data in large computer systems were usually stored in structures that mirrored how a program would walk through them: a customer record pointed to its orders, which pointed to their items. To ask a new question, a programmer often had to write a new program that followed the pointers in a new way.

Codd proposed something simpler and more general: store everything as **tables** (he called them *relations*), where each row is one fact and each column one attribute, and let people ask questions with a small set of operations on tables. One of these operations is the **join**: combine two tables by matching the values of a column they share, such as a customer number. Another is selecting rows, another selecting columns. Because each operation takes tables and returns a table, they can be chained to answer almost any question, without knowing how the data are stored on disk.

Codd's paper led to the **relational databases** that still hold most of the world's structured data, and to the language used to query them, **SQL**, first developed at IBM in the 1970s (the optional tutorials 25 to 27 of this course introduce it). SQL's `JOIN ... ON` is the ancestor of `pd.merge(..., on=...)`, and SQL's `GROUP BY` is where pandas' `groupby()` got its name. The vocabulary of joins, *inner*, *left outer*, *right outer* and *full outer*, comes straight from the database world: pandas' `how='inner'`, `'left'`, `'right'` and `'outer'` mean exactly the same things.

Codd also described rules for organizing a database so that each fact is stored in exactly one place, which he called **normal forms**. The idea behind them is easy to state: a participant's age belongs in a participants table, stored once, and not copied onto every one of that participant's 96 trials. If it were copied, a correction made in one place could miss the others. Instead, you keep separate tables and **join them when you need them**. That is exactly why the made-up Stroop study in the tutorial comes in several files, and why merging is a daily task.

## Tidy data

In 2014 the statistician **Hadley Wickham** published a paper called "Tidy Data" in the *Journal of Statistical Software*. He noticed that most of the time spent "cleaning" data is really spent changing their *shape*, and that the target shape is almost always the same. He called it **tidy**:

1. each variable is a column,
2. each observation is a row,
3. each type of observational unit is a table.

Wickham pointed out that these rules are closely related to Codd's normal forms, restated in the language of statistics (variables and observations instead of attributes and relations). He also listed the most common ways real data sets break the rules: column headers that are *values* rather than variable names (a column for each condition, or for each questionnaire item), several variables stored in one column name (`rt_session1`, `acc_session1`, ...), variables stored in both rows and columns, and one type of observational unit spread over several tables, or several types squeezed into one. Each kind of mess is fixed by one or two reshaping operations, which is what makes the idea so useful: a short list of tools covers most real cases.

Tidy data are the shape that `groupby()`, seaborn's `hue=`, `col=` and `row=` arguments, and statistical model formulas expect. If you can say "split by *X*" or "colour by *X*", then *X* has to be a column.

## Where `melt` and `pivot` come from

The words come from R, the statistics language. In 2007 Wickham published the R package **reshape** (described in another *Journal of Statistical Software* paper, "Reshaping Data with the reshape Package"). Its two main functions were `melt()`, which turns a wide table into a long one by "melting" the columns into rows, and `cast()`, which "casts" the long, molten data into any wide shape you want, summarizing on the way if needed. A faster rewrite, **reshape2**, followed, and later the **tidyr** package, where the same operations are now called `pivot_longer()` and `pivot_wider()`.

The word **pivot** has a different history. Spreadsheet programs made "pivot tables" popular: you drag a variable to the rows, another to the columns, and choose a summary for the cells, then "pivot" the view by swapping them. pandas kept both words: `melt()` from R, and `pivot()` and `pivot_table()` from the spreadsheet tradition, with `pivot_table()` doing the summarizing that `cast()` did in R. Statistics programs that psychologists use have the same operations under other names: Stata has the `reshape long` and `reshape wide` commands, and SPSS has a Restructure Data Wizard.

## pandas

**pandas** was started in 2008 by **Wes McKinney**, then working in quantitative finance, who wanted the convenience of R's data frames in Python. It was released as open source soon after, and McKinney described its design in a 2010 paper at the SciPy conference, "Data Structures for Statistical Computing in Python". His book *Python for Data Analysis* (first published in 2012, now in its third edition, which is free to read online) is still one of the best introductions. The name comes from *panel data*, a term from economics for repeated measurements of the same units over time: exactly the kind of data that constantly need reshaping between wide and long.

pandas borrowed from both of the traditions above: `merge()`, `concat()` and `groupby()` from relational databases, `melt()` from R, `pivot_table()` from spreadsheets, and the **split-apply-combine** view of grouped calculations that Wickham named in a 2011 paper (you met it in the reading for tu08). Named aggregation, `agg(new_name=(column, function))`, was added much later, in pandas 0.25 (2019); it gives flat, readable column names instead of the two-level ones you met in tu08. pandas 3, which this course uses, made **Copy-on-Write** the rule and gave text its own data type (`str`), which you will see in `dtypes`.

## Why psychology data are wide *and* long

Psychology produces both shapes, for good reasons.

**Wide data** come from the way people *enter* and *collect* data. A questionnaire has one row per respondent and one column per item, because that is how a survey tool or a person typing into a spreadsheet naturally records it. Many classic analyses also want wide data: SPSS's repeated-measures ANOVA, for example, expects one column per condition, and a pre-post design is often stored as `score_pre` and `score_post`. A difference score, such as a Stroop or flanker effect, is easiest to compute on a wide table: one column minus another.

**Long data** come from the way experiments *run*. An experiment program writes one line per trial as the trial happens, so trial-level data are long from the start. Eye-tracking, EEG event files and smartphone studies with many measurements per day are long too. The large open-data standards in neuroscience use the same split as Codd: the Brain Imaging Data Structure (BIDS), for example, keeps one `participants.tsv` file with a row per participant, and separate long event files for each run of each task. Modern analyses also prefer long data: mixed-effects models, which handle missing trials and unequal numbers of observations gracefully, take one row per observation, and so do seaborn and `groupby()`.

So a single study usually needs both shapes, and moves between them several times: questionnaire items are melted to long form to check them item by item, trial data are pivoted to wide form to compute an effect per participant, and the per-participant table is merged with the questionnaire scores to correlate them. Being fluent in these moves is a large part of being fluent in data analysis.

## The traps

Reshaping and joining are where analyses most often go wrong *silently*, so it is worth naming the traps.

- **An inner join drops rows without telling you.** Any id that is spelled differently in two files (`P07`, `p7`, `P07 `) simply disappears. The defence is `indicator=True`, which labels every row as `both`, `left_only` or `right_only`, and the habit of counting rows and participants before and after every merge.
- **A join on too few columns multiplies rows.** If the right-hand table has more than one row per key, every matching row on the left is repeated. This is the **many-to-one trap** from the tutorial. The defence is `validate=`, which makes pandas check the relationship you expect.
- **Columns that do not line up.** `concat()` matches columns by name, so `rt_ms` and `RT_ms` become two half-empty columns.
- **Text sorts as text.** `'q10'` comes before `'q2'`, and `'S10'` before `'S9'` (which is one reason to write ids with leading zeros, `S09`).
- **Wrong unit of analysis.** Averaging trials across all participants at once lets participants with more trials count more, and treats trials as if they were independent people. Average within participants first.

## More examples to try

Each example builds its own small data frame, so it runs as it is.

**Example 1: wide to long with `melt()`.** Three participants' mean reaction times, one column per condition, become one row per participant and condition.

```python
import pandas as pd

wide = pd.DataFrame({"id": ["A", "B", "C"],
                     "congruent": [512, 640, 588],
                     "incongruent": [601, 702, 650]})
long = wide.melt(id_vars="id", var_name="condition", value_name="rt_ms")
print(long)
```

Output:

```text
  id    condition  rt_ms
0  A    congruent    512
1  B    congruent    640
2  C    congruent    588
3  A  incongruent    601
4  B  incongruent    702
5  C  incongruent    650
```

**Example 2: `pivot()` refuses duplicates; `pivot_table()` summarizes them.** Each participant has two trials per condition. `pivot()` cannot put two values in one cell, so it raises an error; `pivot_table()` combines them, with the mean by default or any other function you name in `aggfunc` (here also `count`, a quick way to check how many trials went into each cell).

```python
import pandas as pd

trials = pd.DataFrame({"id": ["A", "A", "A", "A", "B", "B", "B", "B"],
                       "condition": ["con", "inc"] * 4,
                       "rt_ms": [500, 610, 520, 590, 650, 700, 630, 720]})
try:
    trials.pivot(index="id", columns="condition", values="rt_ms")
except ValueError as err:
    print("pivot failed:", err)

print(trials.pivot_table(index="id", columns="condition", values="rt_ms", aggfunc="mean"))
print(trials.pivot_table(index="id", columns="condition", values="rt_ms", aggfunc="count"))
```

Output:

```text
pivot failed: Index contains duplicate entries, cannot reshape
condition    con    inc
id                     
A          510.0  600.0
B          640.0  710.0
condition  con  inc
id                 
A            2    2
B            2    2
```

**Example 3: two variables hidden in the column names.** This is one of Wickham's classic kinds of mess: each column name holds a measure *and* a session. Melt everything, split the old column name into its two parts with `.str.split(..., expand=True)`, which returns the pieces as separate columns, then pivot the measures back out into their own columns. The result is tidy: one row per participant and session, one column per measure. (Notice that `rt` became a decimal number: while `rt` and `acc` shared one `value` column, they had to share one data type.)

```python
import pandas as pd

# two variables (measure and session) hidden in each column name
wide = pd.DataFrame({"id": ["A", "B"],
                     "rt_s1": [640, 590], "rt_s2": [610, 575],
                     "acc_s1": [0.91, 0.95], "acc_s2": [0.93, 0.96]})
long = wide.melt(id_vars="id", var_name="column", value_name="value")
parts = long["column"].str.split("_s", expand=True)   # 'rt_s1' -> 'rt', '1'
long["measure"] = parts[0]
long["session"] = parts[1].astype(int)
tidy = long.pivot(index=["id", "session"], columns="measure", values="value").reset_index()
print(tidy)
```

Output:

```text
measure id  session   acc     rt
0        A        1  0.91  640.0
1        A        2  0.93  610.0
2        B        1  0.95  590.0
3        B        2  0.96  575.0
```

**Example 4: `concat()` with `keys=`.** Instead of adding a label column to each table yourself, you can give `concat()` a list of `keys`, which become an extra level of the index. `reset_index()` then turns that level into an ordinary column.

```python
import pandas as pd

site_a = pd.DataFrame({"id": ["A1", "A2"], "score": [12, 15]})
site_b = pd.DataFrame({"id": ["B1", "B2", "B3"], "score": [9, 14, 11]})
both = pd.concat([site_a, site_b], keys=["austin", "boston"], names=["site", "row"])
print(both)
print(both.reset_index(level="site").reset_index(drop=True))
```

Output:

```text
            id  score
site   row           
austin 0    A1     12
       1    A2     15
boston 0    B1      9
       1    B2     14
       2    B3     11
     site  id  score
0  austin  A1     12
1  austin  A2     15
2  boston  B1      9
3  boston  B2     14
4  boston  B3     11
```

**Example 5: an outer join with `indicator=True`.** `s1` has a score but no age, `s5` an age but no score. Notice that `score` became a decimal column: pandas needed `NaN` for `s5`, and `NaN` is a floating-point value.

```python
import pandas as pd

scores = pd.DataFrame({"id": ["s1", "s2", "s3", "s4"], "score": [20, 25, 18, 30]})
ages = pd.DataFrame({"id": ["s2", "s3", "s4", "s5"], "age": [19, 22, 20, 21]})
check = pd.merge(scores, ages, on="id", how="outer", indicator=True)
print(check)
print(check["_merge"].value_counts())
```

Output:

```text
   id  score   age      _merge
0  s1   20.0   NaN   left_only
1  s2   25.0  19.0        both
2  s3   18.0  22.0        both
3  s4   30.0  20.0        both
4  s5    NaN  21.0  right_only
_merge
both          3
left_only     1
right_only    1
Name: count, dtype: int64
```

**Example 6: `validate=` catches a duplicated key.** The participant information lists `s2` twice, with two different handedness values. Without `validate=`, the merge would quietly give `s2`'s visit two rows. With it, the merge stops, and `duplicated(keep=False)` shows the offending rows.

```python
import pandas as pd

visits = pd.DataFrame({"id": ["s1", "s1", "s2"], "visit": [1, 2, 1]})
info = pd.DataFrame({"id": ["s1", "s2", "s2"], "handedness": ["right", "left", "right"]})
try:
    pd.merge(visits, info, on="id", validate="many_to_one")
except pd.errors.MergeError as err:
    print("MergeError:", str(err).splitlines()[0])
print(info[info["id"].duplicated(keep=False)])
```

Output:

```text
MergeError: Merge keys are not unique in right dataset; not a many-to-one merge
   id handedness
1  s2       left
2  s2      right
```

**Example 7: columns with the same name in both tables.** When both tables have a column that is not part of the key, pandas keeps both and adds `_x` and `_y` to their names. `suffixes=` lets you choose clearer ones.

```python
import pandas as pd

screening = pd.DataFrame({"id": ["s1", "s2"], "anxiety": [14, 9]})
followup = pd.DataFrame({"id": ["s1", "s2"], "anxiety": [11, 10]})
print(pd.merge(screening, followup, on="id"))
print(pd.merge(screening, followup, on="id", suffixes=("_pre", "_post")))
```

Output:

```text
   id  anxiety_x  anxiety_y
0  s1         14         11
1  s2          9         10
   id  anxiety_pre  anxiety_post
0  s1           14            11
1  s2            9            10
```

**Example 8: named aggregation, including your own function.** The function can be a name in quotes (`'median'`), or any function that takes a column of one group and returns one number, such as a `lambda`. Notice the difference between `size` (rows, 4) and `count` (non-missing values, 3 for `A`), and that the missing reaction time counts as "not slow" in `prop_slow`, because `NaN > 1000` is `False`. Decide whether that is what you want.

```python
import pandas as pd

trials = pd.DataFrame({"id": ["A"] * 4 + ["B"] * 4,
                       "rt_ms": [480, 1250, 530, None, 700, 690, 1410, 720]})
summary = trials.groupby("id").agg(
    median_rt=("rt_ms", "median"),
    n_rows=("rt_ms", "size"),
    n_rt=("rt_ms", "count"),
    prop_slow=("rt_ms", lambda x: (x > 1000).mean()),
)
print(summary)
```

Output:

```text
    median_rt  n_rows  n_rt  prop_slow
id                                    
A       530.0       4     3       0.25
B       710.0       4     4       0.25
```

**Example 9: `unstack()`, the quick pivot of a grouped result.** Grouping by two columns gives a Series with a two-level index. `unstack()` moves the inner level into the columns: the same wide table that `pivot_table()` would give.

```python
import pandas as pd

trials = pd.DataFrame({"id": ["A", "A", "A", "B", "B", "B"],
                       "condition": ["con", "inc", "inc", "con", "con", "inc"],
                       "rt_ms": [500, 610, 590, 650, 630, 700]})
means = trials.groupby(["id", "condition"])["rt_ms"].mean()
print(means)
print(means.unstack())
```

Output:

```text
id  condition
A   con          500.0
    inc          600.0
B   con          640.0
    inc          700.0
Name: rt_ms, dtype: float64
condition    con    inc
id                     
A          500.0  600.0
B          640.0  700.0
```

**Example 10: `transform()` keeps the shape.** Two raters judge the same three faces, but rater `r2` uses higher numbers overall. Subtracting each rater's own mean (a within-rater centring) shows that they agree perfectly on the *order* of the faces. `transform('size')` puts the group size on every row, which is handy for flagging groups with too few observations.

```python
import pandas as pd

ratings = pd.DataFrame({"rater": ["r1", "r1", "r1", "r2", "r2", "r2"],
                        "face": ["f1", "f2", "f3", "f1", "f2", "f3"],
                        "rating": [2, 3, 4, 5, 6, 7]})
g = ratings.groupby("rater")["rating"]
ratings["centered"] = ratings["rating"] - g.transform("mean")
ratings["n_faces"] = g.transform("size")
print(ratings)
```

Output:

```text
  rater face  rating  centered  n_faces
0    r1   f1       2      -1.0        3
1    r1   f2       3       0.0        3
2    r1   f3       4       1.0        3
3    r2   f1       5      -1.0        3
4    r2   f2       6       0.0        3
5    r2   f3       7       1.0        3
```

**Example 11: `filter()`, and the same thing with a mask.** `filter()` keeps whole groups. A Boolean mask built with `transform()` gives exactly the same rows, and is often faster on large tables.

```python
import pandas as pd

answers = pd.DataFrame({"id": ["s1", "s1", "s2", "s2", "s3", "s3"],
                        "correct": [1, 1, 0, 1, 0, 0]})
kept = answers.groupby("id").filter(lambda d: d["correct"].mean() >= 0.5)
print(kept)

mask = answers.groupby("id")["correct"].transform("mean") >= 0.5
print(answers[mask].equals(kept))
```

Output:

```text
   id  correct
0  s1        1
1  s1        1
2  s2        0
3  s2        1
True
```

## Getting ready for the in-class exercise

The in-class exercise uses a different made-up study, a flanker experiment, with three session files, a hand-typed participants file and a short questionnaire. You stack the sessions, clean the ids and check the merge, reverse-score and melt the questionnaire, summarize per participant and condition, compute within-participant z-scores, and make one figure. The tips below use other examples, so they help without giving the answers away.

**Read the files before you combine them.** Print `.shape`, `.columns` and `.head()` of every file. Before stacking, compare the column names; before merging, look at the id column of both tables, and ask whether each table should have one row per id or many.

**Label before you stack.** Suppose a memory study saved one file per testing day, `day1.csv` and `day2.csv`. Add a `day` column to each table *before* `pd.concat()`, because afterwards nothing tells the rows apart. A loop that reads each file, adds the label and appends the table to a list, followed by one `pd.concat(the_list, ignore_index=True)`, scales to any number of files.

**Clean ids in small, checkable steps.** For ids like `'m3'`, `' M12'` and `'M07 '` in a study whose ids should look like `M03`, the steps are: remove spaces (`.str.strip()`), fix the case (`.str.upper()`), split off the number (`.str[1:]`), pad it (`.str.zfill(2)`), and glue the letter back on. Print `.tolist()` after cleaning and read it: it is short, and your eyes are a good test.

**Let `indicator=True` tell you what does not match.** Do an outer merge with `indicator=True`, then look at `value_counts()` of `_merge`, and at the ids of the `left_only` and `right_only` rows (`.unique()` lists each once; `sorted()` puts them in order). Only then decide which join to use for the analysis, and add `validate=`.

**Reverse-scoring depends on the scale.** On a scale from 1 to *k*, the reversed answer is `(k + 1) - answer`, so on a 1 to 4 scale it is `5 - answer`, and on a 0 to 10 scale (which starts at 0) it is `10 - answer`. Check one participant by hand: the lowest answer should become the highest. Do it on a copy, so the raw answers stay available.

**Keep grouping columns as columns.** `groupby([...], as_index=False)` (or `.reset_index()` afterwards) gives a flat, tidy table that seaborn and `merge()` can use directly.

**`agg()` shrinks, `transform()` keeps the shape.** If your new column should sit next to every original row, you want `transform()`. If the result should have one row per group, you want `agg()`. If you get an error about lengths, or a column full of `NaN`, check which one you used.

**Plot participants, not trials.** Average within each participant (and condition, and session) first, then let seaborn average across participants: the error bars then describe people, which is what you want to generalize to.

**Common mistakes:** stacking files with different column names; forgetting the label column; merging on uncleaned ids; joining on `id` alone when the other table has one row per id *and* session; reverse-scoring with the wrong constant; using `'count'` when you meant `'size'` (or the other way round); and forgetting `as_index=False`, so that the grouping columns end up in the index.

## Key ideas

- Codd's relational model (1970): data as tables, combined with joins. SQL's `JOIN` and `GROUP BY` are the ancestors of `merge()` and `groupby()`.
- Tidy data (Wickham, 2014): each variable a column, each observation a row, each type of observational unit a table.
- `melt()` (wide to long) comes from R's reshape package; `pivot()` and `pivot_table()` (long to wide) from the spreadsheet tradition. pandas was started by Wes McKinney in 2008.
- Psychology data are wide when entered (questionnaires, pre-post designs) and long when recorded (trials); one study usually needs both.
- Check every merge: count rows before and after, use `indicator=True` to find mismatches, and `validate=` to avoid the many-to-one trap.
- `agg()` returns one row per group, `transform()` one value per original row, `filter()` keeps or drops whole groups, `apply()` runs any function per group.

## Further reading

- Codd, E. F. (1970). A relational model of data for large shared data banks. *Communications of the ACM*, 13(6), 377–387. https://doi.org/10.1145/362384.362685
- Wickham, H. (2014). Tidy data. *Journal of Statistical Software*, 59(10). https://doi.org/10.18637/jss.v059.i10
- Wickham, H. (2007). Reshaping data with the reshape package. *Journal of Statistical Software*, 21(12). https://doi.org/10.18637/jss.v021.i12
- Wickham, H. (2011). The split-apply-combine strategy for data analysis. *Journal of Statistical Software*, 40(1). https://doi.org/10.18637/jss.v040.i01
- McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*.
- McKinney, W. (2022). *Python for Data Analysis* (3rd ed.). O'Reilly. Free online edition: https://wesmckinney.com/book/
- Merge, join, concatenate and compare, in the pandas user guide: https://pandas.pydata.org/docs/user_guide/merging.html
- Reshaping and pivot tables, in the pandas user guide: https://pandas.pydata.org/docs/user_guide/reshaping.html
- Group by: split-apply-combine, in the pandas user guide: https://pandas.pydata.org/docs/user_guide/groupby.html
- Stroop, J. R. (1935). Studies of interference in serial verbal reactions. *Journal of Experimental Psychology*, 18(6), 643–662.
- Eriksen, B. A., & Eriksen, C. W. (1974). Effects of noise letters upon the identification of a target letter in a nonsearch task. *Perception & Psychophysics*, 16(1), 143–149.
