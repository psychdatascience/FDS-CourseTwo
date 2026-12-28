# Background reading: groups, duplicates and transformations

*Reading for Tutorial 08: Data wrangling II: groups, duplicates and transformations. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

Once a data set is clean, the questions begin. Do patients differ from controls? Does performance change across conditions? Did one testing site, or one experimenter, measure things differently from the others? Almost all of these questions have the same shape: split the data into groups, compute something within each group, and put the results side by side. Tutorial 08 teaches the pandas tools for doing exactly that, along with two other everyday tasks: finding duplicate entries and transforming data (for example, converting scores to z-scores or taking logarithms). This reading gives you the background, extra examples and tips for the in-class exercise.

## Split, apply, combine

In 2011 the statistician **Hadley Wickham** published a paper called "The Split-Apply-Combine Strategy for Data Analysis". He gave a name to a pattern that analysts use all the time:

1. **Split** the data into groups according to one or more variables (for example, by condition).
2. **Apply** a calculation to each group separately (for example, the mean reaction time).
3. **Combine** the results into a new, smaller table.

The idea is older than the name. Databases have offered it since the 1970s through the `GROUP BY` clause of SQL, the query language developed at IBM, and spreadsheet users know it as the **pivot table**, which spreadsheet programs made popular in the 1990s. pandas brings all of these into Python with `groupby()` and `pivot_table()`.

### groupby() and agg()

`df.groupby('condition')` splits the rows but does not compute anything yet; it returns a "grouped" object waiting for instructions. You then apply something:

- a single statistic, as in `.mean()`, `.std()`, `.count()` or `.size()`;
- several at once with `.agg(['mean', 'std', 'count'])`;
- something that keeps the original shape with `.transform()` (more below).

You can group by **several** columns at once by passing a list, as in `df.groupby(['site', 'condition'])`, which gives one result for every combination.

### MultiIndex: labels with levels

When you group by two columns, or compute two statistics for two columns, pandas labels the result with a **MultiIndex**: labels that have levels, like a table with a two-row header. For example, the columns might be `('rt', 'mean')`, `('rt', 'sem')`, `('accuracy', 'mean')` and `('accuracy', 'sem')`. You select from the outer level first, `summary['rt']`, and then from the inner one, `summary['rt']['mean']`, or both at once with `.loc[row, ('rt', 'mean')]`.

### Pivot tables

`df.pivot_table(index=..., columns=..., values=..., aggfunc=...)` is a split-apply-combine that lays out the result as a grid: one grouping variable down the rows, another across the columns, and a summary of a third variable in each cell. It is a compact way to see, for example, the mean score for every site in every condition.

### Being fair when comparing groups

Group comparisons can mislead when groups differ in more than one way. If one hospital happens to see more severe cases, its average test score will be higher even if it measures in exactly the same way as the others. Comparing *within* a subgroup (for example, within each diagnosis) removes that difference. Statisticians call a variable that is tangled up with the comparison like this a **confounding** variable. Every mean also needs a measure of its precision, such as the **standard error of the mean** (SEM): a difference between two groups is only convincing if it is large compared with their standard errors, and a mean based on 20 people is much less certain than one based on 300.

## Duplicates

Real data sets contain repeated rows. Some are genuine (a patient who came back for a second visit, a participant tested twice), and some are mistakes (a row typed in twice). pandas helps you find both:

- `.duplicated()` marks every row that repeats an earlier row anywhere in the table, and `.drop_duplicates()` removes them;
- `.nunique()` counts how many *different* values a column has, for example how many different patients there are, as opposed to how many rows;
- `.shift()` moves a column (or a whole table) down by one row, so you can compare each row with the one just above it.

Which rows count as "duplicates" is a decision you have to make and write down, not something pandas can decide for you.

## Transformations

To **transform** data means to apply the same function to every value, producing a new value for each. Two families matter most in psychology.

**Logarithms.** Reaction times, incomes and many biological measurements are right-skewed: most values are modest and a few are very large. Taking logarithms compresses large values and often makes such data more symmetric. Logarithms have deep roots in psychology itself: in 1860 Gustav Fechner, a founder of psychophysics, proposed that perceived intensity grows roughly with the logarithm of physical intensity, building on Ernst Weber's earlier work on just-noticeable differences.

**z-scores (standardizing).** Subtracting the mean and dividing by the standard deviation turns any variable into **z-scores**, which have mean 0 and standard deviation 1. A z-score says how many standard deviations a value is above or below the mean, so variables measured on different scales become comparable.

In pandas, `.transform()` applies a function and returns a result with the **same shape** as its input. Combined with `groupby()`, it computes something *within each group* but gives back one value per original row, for example each participant's score centred on their own group's mean. `.apply()` is more general: it can return any shape. A **lambda** is a short, unnamed, one-line function, as in `lambda x: x - x.mean()`. The name comes from the lambda calculus, a mathematical theory of functions developed by Alonzo Church in the 1930s.

## More examples to try

Each example builds its own data, so it runs on its own.

**Example 1: counting rows versus counting unique people.** `.size()` counts rows per group; `.nunique()` counts different IDs per group.

```python
import pandas as pd

visits = pd.DataFrame({
    "clinic": ["North", "North", "North", "South", "South", "South", "South"],
    "patient": ["a", "a", "b", "c", "d", "d", "d"],
})
print(visits.groupby("clinic").size())                  # rows per clinic
print(visits.groupby("clinic")["patient"].nunique())    # different patients
print(visits["patient"].nunique(), "different patients in total")
```

**Example 2: grouping by two columns, several statistics, and a MultiIndex.**

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(seed=21)
n = 120
memory = pd.DataFrame({
    "site": rng.choice(["Austin", "Boston"], n),
    "condition": rng.choice(["sleep", "no_sleep"], n),
})
memory["recall"] = np.where(memory["condition"] == "sleep", 14, 11) \
                   + rng.normal(0, 2, n)
memory["confidence"] = rng.integers(1, 8, n)

summary = memory.groupby(["site", "condition"])[["recall", "confidence"]] \
                .agg(["mean", "sem"])
print(summary.round(2))
print(summary["recall"]["mean"])                         # outer, then inner
print(summary.loc[("Boston", "sleep"), ("recall", "sem")])
```

**Example 3: a proportion and its standard error from a True/False column.** The mean of a Boolean column is the proportion of `True` values, and `'sem'` works on it just like on numbers.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(seed=6)
survey = pd.DataFrame({
    "year": rng.choice(["first-year", "senior"], 200),
    "hours_online": rng.normal(4, 1.5, 200).round(1),
})
survey["heavy_user"] = survey["hours_online"] > 5
print(survey.groupby("year")["heavy_user"].agg(["mean", "sem", "count"]))
```

**Example 4: a pivot table and a grouped plot of the same data.**

```python
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=13)
ratings = pd.DataFrame({
    "rater": np.repeat(["R1", "R2", "R3"], 40),
    "image": np.tile(np.repeat(["happy", "sad"], 20), 3),
})
ratings["valence"] = np.where(ratings["image"] == "happy", 7, 3) \
                     + rng.normal(0, 1, len(ratings))
print(ratings.pivot_table(index="rater", columns="image",
                          values="valence", aggfunc="mean").round(2))

fig, ax = plt.subplots(figsize=(6, 3.5))
sns.boxplot(data=ratings, x="rater", y="valence", hue="image", ax=ax)
ax.set_xlabel("Rater")
ax.set_ylabel("Valence rating (1-9)")
plt.show()
```

**Example 5: transforming within groups with `transform()` and a lambda.** Each value is turned into a z-score *within its own group*; the result has one value per original row.

```python
import pandas as pd

scores = pd.DataFrame({
    "class": ["A", "A", "A", "B", "B", "B"],
    "score": [70, 80, 90, 40, 50, 60],
})
scores["z_within_class"] = scores.groupby("class")["score"].transform(
    lambda s: (s - s.mean()) / s.std()
)
scores["class_mean"] = scores.groupby("class")["score"].transform("mean")
print(scores)
```

Both classes end up with z-scores of -1, 0 and 1, even though their raw scores are very different: each score is now expressed relative to its own class.

**Example 6: comparing each value with the one just before it.** `.shift()` moves a column down one row, lining each value up with its predecessor. Here we find trials where a participant gave the same response as on the previous trial.

```python
import pandas as pd

responses = pd.Series(["left", "left", "right", "right", "right", "left"])
same_as_previous = responses == responses.shift()
print(pd.DataFrame({"response": responses,
                    "previous": responses.shift(),
                    "repeat": same_as_previous}))
print("repeat positions:", list(responses.index[same_as_previous]))
```

Notice that the first row has no previous value (`NaN`), so it is never counted as a repeat.

## Getting ready for the in-class exercise

In the in-class exercise you investigate whether four doctors in the breast cancer data set measure and diagnose in the same way, write a short report for a hospital administrator, and then write code that removes accidental back-to-back duplicate rows. Here is what helps.

**Count the right thing.** "How many patients" and "how many rows" are different questions when patients return for several visits (Example 1).

**Group by two variables when a third thing differs between groups.** If groups might differ in the mix of cases they see, compare within each type of case by grouping on both columns (Example 2). Expect a table with one row per combination and two levels of column labels; practise selecting from it.

**Proportions with standard errors.** Make a True/False column first, then group and aggregate it with `'mean'` and `'sem'` (Example 3).

**Grouped plots.** In seaborn, put the grouping variable on one axis, the measurement on the other, and use `hue=` for the second grouping variable (Example 4). Box plots, strip plots and bar plots all work; choose one that shows the spread, not just the mean. Make the figure with `fig, ax = plt.subplots()` and pass `ax=ax` so you keep a handle on it. Label both axes.

**Writing the report.** Your reader is not a data scientist. Use plain words ("clump thickness", not a column name), give real numbers with their standard errors, compare differences with the size of the standard errors, and end with a clear, careful conclusion and, if needed, a sensible next step. Avoid claiming more certainty than the numbers support.

**Removing back-to-back duplicates.** Work on the tiny example first, where you can check the answer by eye. Display `tiny.shift()` to see what it does (Example 6 shows the idea on a single column). Remember that a *row* matches only if *every* column matches, and that a repeat which is not directly below its twin must be kept. To keep rows, use logical indexing; `~` flips `True` and `False`. `.reset_index(drop=True)` renumbers the rows from 0 without keeping the old numbers as a column.

**Common mistakes:** counting rows instead of unique IDs, comparing groups without considering the case mix, forgetting the standard errors, and dropping every repeated row with `.drop_duplicates()` when only back-to-back repeats should go.

## Key ideas

- Split-apply-combine (named by Wickham in 2011; long familiar from SQL's `GROUP BY` and spreadsheet pivot tables) is the core pattern of group comparisons; in pandas it is `groupby()` followed by a calculation.
- Grouping by several columns or computing several statistics produces a MultiIndex; select the outer level first.
- Fair comparisons account for confounding variables and report standard errors.
- Duplicates can be genuine or mistakes; `.duplicated()`, `.nunique()` and `.shift()` help you find them, but the rule is your decision.
- Transformations (logs, z-scores) change every value with the same function; `transform()` keeps the original shape, even within groups.

## Further reading

- Group by: split-apply-combine, in the pandas user guide: <https://pandas.pydata.org/docs/user_guide/groupby.html>
- Reshaping and pivot tables, in the pandas user guide: <https://pandas.pydata.org/docs/user_guide/reshaping.html>
- MultiIndex and advanced indexing, in the pandas user guide: <https://pandas.pydata.org/docs/user_guide/advanced.html>
- Wickham, "The Split-Apply-Combine Strategy for Data Analysis", *Journal of Statistical Software* (2011): <https://www.jstatsoft.org/article/view/v040i01>
- seaborn's categorical plots tutorial: <https://seaborn.pydata.org/tutorial/categorical.html>
