# Background reading: NumPy and Matplotlib

*Reading for Tutorial 04: NumPy and Matplotlib review: arrays, and plotting them. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

Almost every data set in psychology and neuroscience is, underneath, a grid of numbers: reaction times with one row per participant and one column per condition, EEG voltages with one row per electrode and one column per time point, or an image of the brain made of millions of voxels. **NumPy** is the Python library for storing and computing with such grids, and **Matplotlib** is the library for turning them into pictures. Tutorial 04 reviews both. This reading tells you where they came from, why they work the way they do, and how to prepare for the in-class exercise.

## NumPy: numbers in bulk

### Where NumPy came from

Python's built-in lists can hold numbers, but they were not designed for heavy math: each number in a list is a separate Python object, and doing arithmetic on a list means looping over it in Python, which is slow. In the mid-1990s, scientists who liked Python built a package called **Numeric** (first written by Jim Hugunin) that added fast arrays of numbers. A second package, **Numarray**, later appeared with different strengths, and for a while the scientific Python community was split between the two.

In 2005 and 2006, **Travis Oliphant** combined the best ideas of both into a single new package, **NumPy** ("Numerical Python"), and NumPy 1.0 was released in 2006. NumPy quickly became the foundation of scientific computing in Python. pandas, SciPy, scikit-learn, Matplotlib and many brain-imaging packages are all built on NumPy arrays. In 2020 the NumPy developers described the project in the journal *Nature*, in a paper titled "Array programming with NumPy", and NumPy 2.0, the first major new version in many years, came out in 2024.

### What makes an array different from a list

A NumPy **array** (type `ndarray`, for "n-dimensional array") differs from a list in three important ways:

- **One type for all elements.** Every value in an array has the same type (for example, all 64-bit floating-point numbers). This lets NumPy store the values packed together in memory.
- **A shape.** An array knows its dimensions. A table of 30 participants by 4 conditions has shape `(30, 4)`. You can check it with `.shape`.
- **Vectorized operations.** Arithmetic is applied to every element at once, by fast compiled code, without you writing a loop. `rts / 1000` converts every reaction time from milliseconds to seconds in one step.

Vectorized comparisons work the same way: `rts > 600` gives an array of `True`/`False` values of the same shape. Because `True` counts as 1 and `False` as 0, summing that array counts how many values meet the condition.

### Indexing and axes

You pick values out of a 2D array with `[row, column]`, counting from 0. A colon `:` on its own means "everything along this dimension", and a slice `start:stop` stops *before* `stop`. So `data[:, 0]` is the whole first column and `data[1:3, :]` is the second and third rows.

Summary methods such as `.mean()`, `.std()`, `.sum()`, `.min()` and `.max()` reduce an array to one number. The **`axis`** argument tells them which direction to collapse: `axis=0` collapses the rows, giving one result per *column*; `axis=1` collapses the columns, giving one result per *row*. A good way to remember it: the axis you name is the one that disappears.

### Random numbers and seeds

Computers produce "random" numbers with algorithms that are completely determined by a starting value called a **seed**. Setting the seed (for example with `np.random.seed(371)`, or with a generator made by `np.random.default_rng(371)`) makes the same "random" numbers come out every time, which is essential for reproducible simulations and for checking work. `np.random.randn()` draws from the standard normal (bell-shaped) distribution, with mean 0 and standard deviation 1; `np.random.rand()` draws uniformly between 0 and 1.

## Matplotlib: pictures of data

### A neuroscientist's plotting library

Matplotlib was created by **John D. Hunter**, a neurobiologist who was analysing EEG recordings in the early 2000s. He had been using MATLAB, a commercial program, but as his analysis software grew, he found MATLAB limiting as a programming language and moved his work to Python. Python had no 2D plotting package that suited him, so, as he later wrote, he did "what any self-respecting Python programmer would do: rolled up my sleeves and dived in." He deliberately copied the style of MATLAB's plotting commands, so that the many scientists who already knew MATLAB could switch easily, and he aimed for "publication quality" figures. Matplotlib appeared in 2003 and became the standard plotting library for Python. Hunter died in 2012; the scientific Python community honours him with a fellowship in his name.

### Two ways to use Matplotlib

Because of its MATLAB heritage, Matplotlib can be used in two styles:

- **The `pyplot` style:** `plt.plot()`, `plt.xlabel()`, `plt.title()` and so on act on the "current" figure and axes. It is quick for simple plots.
- **The object-oriented style:** `fig, ax = plt.subplots()` gives you named objects, and you call methods on them, such as `ax.plot()` and `ax.set_xlabel()`. This style is clearer when a figure has several panels, which is the topic of Tutorial 05.

A **figure** is the whole window or page; an **axes** is one plotting area inside it, with its own x and y axis, labels and title. (Note the confusing name: one "axes" contains two "axis" lines.)

### Choosing a plot

- A **line plot** (`plot`) shows how something changes along an ordered dimension, such as time or task difficulty.
- **Points** (`plot` with a marker such as `'o'`, or `scatter`) show individual measurements.
- A **histogram** (`hist`) shows a distribution: it splits the range of values into equal-width **bins** and counts how many values fall in each.

A figure for others needs **axis labels with units**, a **title** if it stands alone, and a **legend** whenever more than one thing is plotted.

## More examples to try

Run these in a notebook. Each starts with its own imports so it can run on its own.

**Example 1: a participants-by-conditions table, summarized along each axis.**

```python
import numpy as np

# 4 participants (rows) x 3 conditions (columns), reaction times in ms
rts = np.array([[512, 545, 601],
                [480, 530, 590],
                [455, 470, 520],
                [530, 560, 640]])
print(rts.shape)                 # (4, 3)
print(rts.mean(axis=0))          # one mean per condition (column)
print(rts.mean(axis=1))          # one mean per participant (row)
print(rts[:, 2])                 # every participant, third condition
print(rts[1:3, :])               # second and third participants
```

**Example 2: vectorized arithmetic and counting with a condition.** No loops are needed to convert units or count values.

```python
import numpy as np

rts_ms = np.array([455, 512, 610, 498, 702, 530])
rts_s = rts_ms / 1000                 # every value converted at once
slow = rts_ms > 600                   # True/False for every value
print(rts_s)
print(slow)
print("number of slow trials:", slow.sum())
print("proportion of slow trials:", slow.mean())
print("the slow RTs themselves:", rts_ms[slow])
```

**Example 3: how adding and multiplying change a mean and a spread.** Adding a constant moves every value, so the mean moves but the spread stays the same. Multiplying stretches the distances between values, so the spread is multiplied too.

```python
import numpy as np

rng = np.random.default_rng(seed=7)
temps_c = rng.normal(20, 2, size=10000)   # mean 20, SD 2 (degrees Celsius)
print(f"original:   mean {temps_c.mean():6.2f}, SD {temps_c.std():5.2f}")

plus_ten = temps_c + 10
print(f"plus 10:    mean {plus_ten.mean():6.2f}, SD {plus_ten.std():5.2f}")

times_three = temps_c * 3
print(f"times 3:    mean {times_three.mean():6.2f}, SD {times_three.std():5.2f}")
```

Look at which numbers changed and which did not. The same logic explains the formula for converting Celsius to Fahrenheit (multiply by 1.8, then add 32).

**Example 4: a labelled figure with a model and data, in the object-oriented style.**

```python
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=1)
hours = np.linspace(0, 24, 100)                 # a smooth x axis
alertness = 5 + 3 * np.sin(2 * np.pi * (hours - 9) / 24)
sample_hours = np.arange(0, 25, 3)              # times we "measured"
measured = 5 + 3 * np.sin(2 * np.pi * (sample_hours - 9) / 24) \
           + rng.normal(0, 0.5, sample_hours.size)

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(hours, alertness, color="gray", linewidth=3, alpha=0.6,
        label="model")
ax.plot(sample_hours, measured, "o", color="darkorange", markersize=8,
        label="measurements")
ax.set_xlabel("Time of day (hours)")
ax.set_ylabel("Alertness rating (0-10)")
ax.set_title("A simulated daily rhythm in alertness")
ax.legend()
plt.show()
```

**Example 5: comparing two distributions with overlapping histograms.** Transparency (`alpha`) lets both sets of bars show through, and a shared set of bin edges makes the bars line up.

```python
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=3)
young = rng.normal(450, 50, 300)   # simulated RTs, younger adults
older = rng.normal(550, 70, 300)   # simulated RTs, older adults
edges = np.linspace(250, 800, 30)  # the same bins for both groups

fig, ax = plt.subplots()
ax.hist(young, bins=edges, color="tab:blue", alpha=0.5, label="younger")
ax.hist(older, bins=edges, color="tab:red", alpha=0.5, label="older")
ax.set_xlabel("Reaction time (ms)")
ax.set_ylabel("Number of trials")
ax.legend()
plt.show()
```

## Getting ready for the in-class exercise

The in-class exercise has a NumPy part (making arrays, indexing, looping, shifting and scaling, counting and column summaries) and a Matplotlib part (lines, noisy data, a presentation-quality figure and histograms). Here is what helps.

**Keep the seed.** The exercise fixes the random seed in its first cell. Run that cell first, and run the notebook from the top, so that your random numbers are the ones expected.

**Check shapes constantly.** After you make or slice an array, display its `.shape`. Many mistakes show up immediately as a wrong shape, such as `(3,)` when you expected `(2, 3)`.

**Count from zero, stop before the end.** The "second" row has index 1. A slice `a:b` includes `a` but not `b`, so it contains `b - a` items.

**Nested loops for rows and columns.** To visit every element of a 2D array, the outer loop goes over row indexes and the inner loop over column indexes; `range(array.shape[0])` and `range(array.shape[1])` give you those indexes. In real analyses you rarely need such loops, because vectorized operations do the same work faster, but writing one once helps you understand indexing.

**Think about what each operation does to the mean and the spread** (Example 3). Multiplying changes the spread; adding moves the center. Then check your result with `.mean()` and `.std()`, using `axis` to get one number per column. With a small array, the results will be close to, but not exactly, the values you aimed for: that is sampling variability, not a mistake.

**Counting with a condition is a sum of Booleans** (Example 2).

**For the straight line,** remember that `np.linspace(start, stop, num)` gives evenly spaced x values, and the formula *y = a + b·x* can be computed for all of them at once. To simulate noisy data, add random numbers of the same size to the y values.

**Plot data as points, models as lines.** A format string such as `'o'` draws markers without connecting lines. Give every plotted thing a `label=` so `legend()` can describe it.

**Histograms:** try several `bins` values; too few hides the shape and too many makes it jagged. When you overlay two histograms, use `alpha` below 1 and, if their ranges differ, think about using the same bin edges for both.

**Common mistakes:** confusing `rand` (uniform) with `randn` (normal), forgetting axis labels, and plotting points with a connecting line so that data look like a model.

## Key ideas

- NumPy (Travis Oliphant, 2006, building on Numeric and Numarray) provides fast, typed, n-dimensional arrays; it underlies nearly all scientific Python.
- Arrays have a shape; operations and comparisons are vectorized; `axis` chooses the direction a summary collapses.
- Seeds make random numbers reproducible.
- Matplotlib was created by neurobiologist John D. Hunter, inspired by MATLAB; figures contain axes.
- Good figures have labelled axes with units, a legend when needed, and show data as points and models as lines.

## Further reading

- NumPy, the absolute basics for beginners: <https://numpy.org/doc/stable/user/absolute_beginners.html>
- Harris and colleagues, "Array programming with NumPy", *Nature* (2020): <https://www.nature.com/articles/s41586-020-2649-2>
- Matplotlib quick start guide: <https://matplotlib.org/stable/users/explain/quick_start.html>
- Matplotlib's history, in John Hunter's own words: <https://matplotlib.org/stable/project/history.html>
- NumPy's random number generators: <https://numpy.org/doc/stable/reference/random/index.html>
