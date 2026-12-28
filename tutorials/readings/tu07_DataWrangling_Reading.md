# Background reading: data wrangling

*Reading for Tutorial 07: Data wrangling. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

Imagine you receive a spreadsheet from a study. Some participants skipped questions, so there are blank cells. A column of numbers contains a stray question mark, so the computer treats the whole column as text. Names are written in different ways. The demographic information is in a separate file. Before you can compute a single mean, you have to clean and organize all of this. That process is called **data wrangling** (also data cleaning, data munging or data preparation), and it is a large part of every real analysis. Tutorial 07 practises it on a real medical data set using **pandas**. This reading explains the ideas behind the techniques, with extra examples and tips for the in-class exercise.

## Why wrangling matters

It is tempting to think of cleaning as a chore before the "real" work, but the decisions you make while cleaning can change your results. Dropping every participant with one missing answer might remove a whole group of people. Filling in a missing value with an average makes the data look less variable than they really are. Treating a column of numbers as text silently breaks every calculation that uses it. Careful researchers therefore treat cleaning as part of the analysis: they do it in code (not by hand in a spreadsheet), so that every step is written down, can be checked by others, and can be rerun from the raw data. Keeping the original file untouched and producing a cleaned copy with a script is one of the most important habits in reproducible research.

### Tidy data

In 2014 the statistician **Hadley Wickham** published an influential paper called "Tidy Data". He argued that most data sets are easiest to analyse when they follow three rules:

1. each variable is a column,
2. each observation is a row,
3. each type of observational unit is a table.

Much of wrangling is moving messy data towards this tidy shape. pandas, seaborn and most statistics software work most smoothly with tidy tables.

## The data set in the tutorial

Tutorial 07 uses a version of a well-known public data set of breast tissue samples from the University of Wisconsin Hospitals, collected by Dr. William H. Wolberg and shared through the UCI Machine Learning Repository, a long-running public collection of data sets for research and teaching. For each sample, a specialist scored nine properties of the cells under the microscope on a scale from 1 to 10, and each sample has a diagnosis of benign or malignant. The data set has been used in a great many studies and courses, partly because it contains realistic problems: a few missing values recorded as `?`, and patients who appear more than once. The course version adds a doctor's name for each sample so you can practise working with text.

## The main techniques

### Checking what you have

`df.shape`, `df.columns` and `df.dtypes` tell you the size of the table, its column names and the type pandas chose for each column. A column of numbers stored as text (type `object`, or `str` in the newest pandas versions) is a warning sign: somewhere in that column there is a value pandas could not read as a number.

### Working with text columns

pandas gives every text column a `.str` **accessor**, which applies string methods to every value at once. `df['name'].str.split()` splits each value into a list of words, and `.str[1]` picks the second word of each list. Others include `.str.lower()`, `.str.strip()` (remove spaces at the ends) and `.str.replace()`.

### Fixing column types

`.astype('int64')` converts a column to another type but stops with an error if any value cannot be converted, which is useful because it tells you something is wrong. `.replace('?', ...)` swaps a specific bad value for something else, and `pd.to_numeric()` converts text to numbers. With `errors='coerce'`, `pd.to_numeric()` turns anything it cannot read into a missing value instead of stopping.

### Missing values

pandas marks missing numbers as **NaN**, "not a number", a special floating-point value defined by the IEEE 754 standard for computer arithmetic. `df.isna()` (also spelled `isnull()`) gives `True` wherever a value is missing; adding `.sum()` counts them per column, and `.sum(axis=1)` counts them per row.

Once you know where the gaps are, you have three main choices:

- **Ignore them.** pandas summary methods such as `.mean()` skip missing values by default.
- **Remove them.** `.dropna()` removes rows (or, with `axis=1`, columns) that contain missing values; `how='all'` removes only rows that are completely empty.
- **Fill them in** (**imputation**). `.fillna(value)` replaces missing values, for example with the column's mean or median.

Which choice is right depends on *why* the values are missing. The statistician **Donald Rubin** laid out the classic framework in 1976: values can be missing completely at random (a page of a questionnaire got lost), missing at random given other information you have, or missing *because* of the value itself (people with the most severe symptoms skip the questions about symptoms). Simple fixes are reasonable in the first case and can mislead in the last. The **median** is often preferred to the mean for filling skewed variables such as age or income, because it is not pulled around by a few extreme values. Whatever you choose, report it.

### Turning numbers into categories

Researchers often recode a continuous score into categories, such as "low", "moderate" and "high" anxiety. One way is to write a small function that takes *one* value and returns a label, and then call `.apply()` on the column, which runs the function once for every value. Another is `pd.cut()`, which sorts values into bins you define.

### Combining tables

Information about the same people is often stored in separate tables, such as responses in one file and demographics in another. `pd.merge(left, right, on='id')` lines up the rows that share the same value in the `id` column, much like a join in a database.

## More examples to try

Each example builds its own small data frame, so it runs as it is.

**Example 1: finding the culprit in a "numeric" column.** One bad entry makes pandas read a whole column as text. `pd.to_numeric()` with `errors='coerce'` turns it into a missing value, which you can then count.

```python
import pandas as pd

raw = pd.DataFrame({"id": [1, 2, 3, 4],
                    "hours_slept": ["7", "6.5", "n/a", "8"]})
print(raw.dtypes)                                  # object or str: text
raw["hours_slept"] = pd.to_numeric(raw["hours_slept"], errors="coerce")
print(raw.dtypes)                                  # now float64
print(raw)
print("missing:", raw["hours_slept"].isna().sum())
```

**Example 2: cleaning text with the `.str` accessor.** Messy names often have extra spaces and inconsistent capitals.

```python
import pandas as pd

labs = pd.Series(["  Smith Lab", "jones lab ", "SMITH LAB", "Lee lab"])
clean = labs.str.strip().str.lower()
print(clean)
print(clean.str.split().str[0])       # first word only
print(clean.value_counts())
```

**Example 3: counting, dropping and filling missing values.** Notice that `dropna()` and `fillna()` return a *new* data frame: you have to assign the result to keep it.

```python
import numpy as np
import pandas as pd

mood = pd.DataFrame({
    "id": [1, 2, 3, 4, 5],
    "morning": [6, np.nan, 7, 5, np.nan],
    "evening": [5, 4, np.nan, 6, np.nan],
})
print(mood.isna().sum())            # missing per column
print(mood.isna().sum(axis=1))      # missing per row
print(mood.dropna())                # only complete rows
print(mood.dropna(subset=["morning"]))
filled = mood.copy()
filled["morning"] = filled["morning"].fillna(filled["morning"].median())
print(filled)
print(mood["evening"].mean())       # NaN values are skipped
```

**Example 4: categories with a function and `.apply()`, and with `pd.cut()`.** Both give the same labels; the function is more flexible, and `pd.cut()` is shorter.

```python
import pandas as pd

sleep = pd.DataFrame({"id": [1, 2, 3, 4, 5],
                      "hours": [4.5, 6.0, 7.5, 9.5, 7.0]})

def sleep_label(hours):
    if hours < 6:
        return "short"
    elif hours < 9:
        return "typical"
    else:
        return "long"

sleep["label_apply"] = sleep["hours"].apply(sleep_label)
sleep["label_cut"] = pd.cut(sleep["hours"], bins=[0, 6, 9, 24],
                            right=False, labels=["short", "typical", "long"])
print(sleep)
print(sleep[sleep["label_apply"] == "typical"])   # select by a text label
```

**Example 5: merging two tables, then a new column from two columns.** `idxmax()` and `idxmin()` give the row label of the largest and smallest value, and `.loc` then fetches the whole row.

```python
import pandas as pd

sessions = pd.DataFrame({"id": [1, 2, 3, 4],
                         "pre_score": [12, 15, 9, 14],
                         "post_score": [16, 15, 13, 20]})
info = pd.DataFrame({"id": [4, 3, 2, 1],
                     "site": ["Austin", "Dallas", "Austin", "Houston"]})
both = pd.merge(sessions, info, on="id")
both["gain"] = both["post_score"] - both["pre_score"]
print(both)
print("largest gain:\n", both.loc[both["gain"].idxmax()])
print("smallest gain, id:", both.loc[both["gain"].idxmin(), "id"])
```

## Getting ready for the in-class exercise

The in-class exercise uses a small simulated psychology survey with missing ages, stress levels and anxiety scores. You read and run four worked examples (filling missing values, creating categories with `.apply()`, filtering and merging), then answer two questions: one on filtering by a category, and one on creating a combined well-being score from two questionnaires. Here is what helps.

**Run cells in order.** Each example changes the data frame, and the questions use the data frame as the examples leave it. If something looks strange, restart the kernel and run all cells from the top.

**Assign the result back.** `df['col'] = df['col'].fillna(...)` keeps the change; `df['col'].fillna(...)` on its own only shows a changed copy. Older code online often uses `inplace=True` on a single column; in recent pandas versions that style no longer changes your data frame, so use assignment.

**Filtering on text.** A comparison such as `df['label'] == 'typical'` works on text just as on numbers (Example 4). Use two equals signs and match the exact spelling and capitals of the label. Check your result by comparing it with the full table: every row you kept should have the label, and no row with the label should be missing.

**Arithmetic on columns is element by element.** `df['a'] / 10` divides every value in the column at once, and `df['a'] + df['b']` adds the two columns row by row (Example 5). Create a new column simply by assigning to a new name. Use parentheses to make the order of operations explicit: `1 - (a + b) / 2` is not the same as `1 - a + b / 2`.

**Check one row by hand.** After you compute a new column, pick one participant, do the calculation yourself with their numbers, and compare. This catches most mistakes.

**Find the extremes with `idxmax()` and `idxmin()`** (Example 5), then use `.loc` to see who that is. Sorting with `.sort_values()` is another way.

**Think about scales when you interpret.** When you write your interpretation, look at the range each variable can take and ask what that means for a combined score.

**Common mistakes:** forgetting to assign the result of `fillna()` or `dropna()`, comparing with `=` instead of `==`, misspelling a category label, and leaving `NaN` values in a column before categorizing it (every comparison with `NaN` is `False`, so it can end up in the wrong category).

## Key ideas

- Data wrangling (cleaning, reshaping and combining data) is part of the analysis and should be done in code, from the raw data.
- Tidy data (Wickham, 2014): each variable a column, each observation a row.
- Check types first: a numeric column stored as text means a bad value is hiding in it.
- Missing values (NaN) can be ignored, dropped or filled; the right choice depends on why they are missing (Rubin, 1976), and should be reported.
- `.apply()` runs a function on every value; `pd.cut()` bins numbers into categories; `pd.merge()` joins tables on a shared ID.

## Further reading

- Working with missing data, in the pandas user guide: <https://pandas.pydata.org/docs/user_guide/missing_data.html>
- Working with text data, in the pandas user guide: <https://pandas.pydata.org/docs/user_guide/text.html>
- Merge, join and concatenate, in the pandas user guide: <https://pandas.pydata.org/docs/user_guide/merging.html>
- Wickham, "Tidy Data", *Journal of Statistical Software* (2014): <https://www.jstatsoft.org/article/view/v059i10>
- The Breast Cancer Wisconsin (Original) data set at the UCI Machine Learning Repository: <https://archive.ics.uci.edu/dataset/15/breast+cancer+wisconsin+original>
