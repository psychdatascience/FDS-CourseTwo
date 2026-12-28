# Background reading: pandas and seaborn

*Reading for Tutorial 06: Pandas and Seaborn review: tables, and plotting them. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

Most data in psychology arrive as a **table**: one row per participant (or per trial), one column per variable, such as age, condition, reaction time, accuracy or questionnaire score. NumPy arrays are great for grids of numbers, but real tables mix numbers, text and dates, and their columns have names. **pandas** is the Python library for such tables, and **seaborn** is a plotting library designed to turn them into statistical graphics with very little code. Tutorial 06 reviews both. This reading tells their stories, explains the main ideas, and helps you prepare for the in-class exercise.

## pandas: tables in Python

### Where pandas came from

pandas was created by **Wes McKinney**, who started writing it in 2008 while working at AQR Capital Management, an investment firm. He needed to analyse financial data quickly and flexibly, and the tools available in Python at the time made this awkward. He persuaded his employer to let him release pandas as **open-source** software, which happened in 2009. The name comes from "**pan**el **da**ta", a term from economics and statistics for data sets that follow many individuals over time (McKinney has also described it as a play on "Python data analysis").

The central idea, a table of named columns that can each hold a different type of data, was not new: the statistical languages S and R had long offered a "data frame", and pandas brought that idea to Python, built on top of NumPy. McKinney's book *Python for Data Analysis* (first published in 2012) helped many scientists learn it. pandas reached version 1.0 in 2020 and is now developed by a large volunteer community. It is one of the most widely used Python libraries in data science, and psychologists use it daily to load, clean, combine and summarize data.

### The two building blocks

- A **Series** is one labelled column: a sequence of values plus an **index** (the row labels, by default 0, 1, 2, ...).
- A **DataFrame** is a table: several Series that share the same index, each with a column name.

Selecting a single column with `df['age']` gives a Series; selecting several with a *list* of names, `df[['age', 'score']]`, gives a smaller DataFrame (hence the double brackets). `.loc[]` selects by label and `.iloc[]` by position.

### What pandas does for you

- **Input and output.** `pd.read_csv()` reads a comma-separated file; `df.to_csv()` writes one. pandas also reads and writes Excel files, JSON and databases.
- **Inspecting.** `.head()`, `.tail()`, `.info()`, `.dtypes`, `.shape` and `.describe()` tell you what you have loaded.
- **Selecting rows with conditions** (Boolean or logical indexing): `df[df['age'] >= 18]` keeps only the rows where the condition is `True`. Combine conditions with `&` (and) and `|` (or), with each condition in parentheses.
- **New columns** from old ones: `df['total'] = df['item1'] + df['item2']` works on whole columns at once, row by row, just like NumPy.
- **Group statistics**: `df.groupby('condition')['rt'].mean()` splits the rows by condition, computes a mean for each group and combines the results into a small table. `.agg()` computes several statistics at once.

## seaborn: statistical graphics made simple

### Where seaborn came from

seaborn was created by **Michael Waskom**, who began it while a graduate student in cognitive neuroscience. He found that making clear statistical graphics with Matplotlib alone took a lot of repetitive code, so he wrote a library on top of Matplotlib that works directly with pandas DataFrames and does the grouping and the statistics for you. Its first public versions appeared in 2013, and Waskom described it in the *Journal of Open Source Software* in 2021. A newer "objects" interface, `seaborn.objects`, was added in version 0.12 (2022), but the classic functions used in this course remain the main way most people use seaborn. Ever wondered why everyone types `import seaborn as sns`? The official seaborn FAQ explains that `sns` is "an obscure reference to the namesake of the library".

### How seaborn thinks

You give seaborn a DataFrame and say which **column** goes where: `x=`, `y=`, and `hue=` for colour (plus `col=` and `row=` for separate panels). seaborn then groups the rows, computes summaries such as means and error bars, picks colours and draws a legend. This works best when the data are in **long** (or "tidy") format: one row per observation, one column per variable. The statistician Hadley Wickham described these "tidy data" principles in a 2014 paper, and they underlie both seaborn and much of modern data analysis.

seaborn's functions come in two kinds:

- **Axes-level** functions, such as `sns.histplot()`, `sns.scatterplot()` and `sns.boxplot()`, draw into one Matplotlib axes and return it, so you can customize it with methods such as `ax.set_xlabel()`.
- **Figure-level** functions, `sns.relplot()`, `sns.displot()` and `sns.catplot()`, create a whole figure (possibly with several panels) and return a `FacetGrid` object, customized with methods such as `.set_axis_labels()`.

Each figure-level function has a `kind=` argument: for example `sns.catplot(kind='box')`, `kind='violin'`, `kind='strip'` or `kind='bar'`.

### Error bars: what are they showing?

Many seaborn plots draw error bars or shaded bands automatically. It is always worth knowing *which* measure of uncertainty is shown, because different ones answer different questions:

- the **standard deviation** (SD) describes how spread out the individual observations are;
- the **standard error of the mean** (SEM, the SD divided by the square root of the number of observations) describes how precisely the mean is estimated, and shrinks as the sample grows;
- a **confidence interval** gives a range of plausible values for the true mean.

Each seaborn function's documentation explains its `errorbar` argument and its default. A figure caption should always say which one is shown.

## More examples to try

These examples make their own small data sets, so they run without any files or internet connection.

**Example 1: a DataFrame, selecting columns and rows, and a new column.**

```python
import pandas as pd

sleep = pd.DataFrame({
    "participant": ["P1", "P2", "P3", "P4", "P5"],
    "group": ["student", "worker", "student", "worker", "student"],
    "weeknight_h": [6.5, 7.0, 5.5, 7.5, 6.0],
    "weekend_h": [9.0, 8.0, 8.5, 8.0, 9.5],
})
print(sleep[["participant", "weekend_h"]])   # two columns
print(sleep.iloc[2])                         # third row, by position
print(sleep.loc[2, "participant"])           # one value, by label

sleep["catch_up_h"] = sleep["weekend_h"] - sleep["weeknight_h"]
either = sleep[(sleep["catch_up_h"] >= 3) | (sleep["group"] == "worker")]
print(either)                                  # big catch-up OR a worker
print(sleep["group"].isin(["worker"]).sum(), "workers")
```

**Example 2: saving and reloading, and the index pitfall.** By default `to_csv()` also writes the index as an unnamed first column. Passing `index=False` keeps the file clean, and reloading is the best way to check what you saved.

```python
import pandas as pd

scores = pd.DataFrame({"id": [101, 102, 103], "anxiety": [12, 7, 15]})
scores.to_csv("with_index.csv")
scores.to_csv("without_index.csv", index=False)
print(pd.read_csv("with_index.csv").columns.tolist())
print(pd.read_csv("without_index.csv").columns.tolist())
```

**Example 3: statistics by group with `groupby()` and `agg()`.** The mean of a column of 0s and 1s is a proportion. `'sem'` gives the standard error of the mean.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(seed=4)
trials = pd.DataFrame({
    "condition": np.repeat(["congruent", "incongruent"], 50),
    "correct": np.concatenate([rng.binomial(1, 0.95, 50),
                               rng.binomial(1, 0.80, 50)]),
    "rt": np.concatenate([rng.normal(520, 60, 50),
                          rng.normal(600, 80, 50)]),
})
print(trials.groupby("condition")["correct"].agg(["mean", "sem", "count"]))
print(trials.groupby("condition")[["correct", "rt"]].mean())
```

**Example 4: comparing distributions with `hue`, and a log scale for skewed data.** Incomes, reaction times and prices are often *skewed*: most values are small and a few are very large. A log scale spreads out the crowded small values.

```python
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=8)
spending = pd.DataFrame({
    "dollars": np.concatenate([rng.lognormal(3.0, 0.8, 300),
                               rng.lognormal(3.6, 0.8, 300)]),
    "shopper": ["online"] * 300 + ["in store"] * 300,
})
fig, axs = plt.subplots(1, 2, figsize=(9, 3.5), layout="constrained")
sns.histplot(data=spending, x="dollars", hue="shopper", ax=axs[0])
ax = sns.histplot(data=spending, x="dollars", hue="shopper",
                  log_scale=True, element="step", ax=axs[1])
ax.set_xlabel("Amount spent (US dollars, log scale)")
axs[0].set_xlabel("Amount spent (US dollars)")
plt.show()
```

**Example 5: wide to long with `melt()`, then one plot for many measures.** Questionnaire data usually come *wide* (one column per item). `melt()` stacks those columns into two, one saying which item it is and one holding the value, which is the long format seaborn prefers.

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

wide = pd.DataFrame({
    "person": ["A", "B", "C", "D", "E", "F"],
    "group": ["control", "control", "control", "training", "training", "training"],
    "memory": [10, 12, 11, 14, 15, 13],
    "attention": [20, 18, 21, 24, 22, 25],
})
long = wide.melt(id_vars=["person", "group"],
                 var_name="test", value_name="score")
print(long.head(8))
grid = sns.catplot(data=long, x="test", y="score", hue="group",
                   kind="strip", height=3.5)
grid.set_axis_labels("Test", "Score")
plt.show()
```

## Getting ready for the in-class exercise

The in-class exercise uses the passenger list of the RMS Titanic (the ship that sank on its first voyage in 1912) for pandas and seaborn practice, plus an optional penguins question. Here is what helps.

**Look before you leap.** After loading a file, run `.head()` and `.info()` to see the column names, their types and any missing values. Column names are case-sensitive: `'Pclass'` is not `'pclass'`.

**Rows are numbered from 0.** The fourth row has index 3. Use `.iloc[3]` for "the fourth row by position", and `.loc[3, 'column']` for one value by label (Example 1).

**Single versus double brackets.** One name in single brackets gives a Series; a list of names in double brackets gives a DataFrame.

**Combining conditions.** Wrap each comparison in parentheses and join them with `|` (or) or `&` (and); Python's words `or` and `and` do not work on whole columns. `.isin([...])` is a tidy alternative when one column may take several values. A quick check: if two selections should together cover every row, their lengths should add up to the total.

**True/False columns are numbers in disguise.** Summing a Boolean column counts the `True`s; its mean is the proportion of `True`s. The same is true for a 0/1 column such as one that records survival or a correct response (Example 3).

**`groupby()` then `agg()`.** Select the column you want to summarize, group by the variable that defines the groups, and pass `agg()` a list of statistic names as strings (Example 3). Read the result as a small table: one row per group, one column per statistic. When you interpret it, compare the differences between groups with the size of their standard errors.

**Saving files.** Use `index=False` with `to_csv()` unless you want the index saved as an extra column (Example 2), and reload the file to check it.

**Comparing distributions in seaborn.** Put both groups in the same panel with `hue=` so they share the same axis, and consider `log_scale=True` for skewed variables (Example 4). Replace raw column names with clear axis labels and units.

**Bar plots and error bars.** `sns.catplot(kind='bar')` shows the mean of each group; check the documentation of its `errorbar` argument to see which measure of uncertainty the default error bars show, and say so in your answer.

**Writing a plotting function.** Choose a default for `kind`, write a docstring that explains every argument and what the function returns, `return` the object that `sns.catplot()` gives you, and test the function with each kind. If the data are wide, `melt()` them first (Example 5).

## Key ideas

- pandas (Wes McKinney, started in 2008, open-sourced in 2009) brings labelled tables, the DataFrame and the Series, to Python, building on NumPy and on the data frames of S and R.
- Select columns by name, rows by condition, and compute new columns from whole columns at once.
- `groupby()` with `agg()` summarizes by group; the mean of a 0/1 column is a proportion.
- seaborn (Michael Waskom, first released in 2013) builds on Matplotlib and works directly with DataFrames, mapping columns to `x`, `y`, `hue` and panels.
- Long ("tidy") data suit seaborn; `melt()` converts wide to long.
- Always know whether error bars show the SD, the SEM or a confidence interval.

## Further reading

- 10 minutes to pandas: <https://pandas.pydata.org/docs/user_guide/10min.html>
- pandas getting started tutorials: <https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html>
- An introduction to seaborn: <https://seaborn.pydata.org/tutorial/introduction.html>
- Statistical estimation and error bars in seaborn: <https://seaborn.pydata.org/tutorial/error_bars.html>
- Waskom, "seaborn: statistical data visualization", *Journal of Open Source Software* (2021): <https://joss.theoj.org/papers/10.21105/joss.03021>
- Wickham, "Tidy Data", *Journal of Statistical Software* (2014): <https://www.jstatsoft.org/article/view/v059i10>
