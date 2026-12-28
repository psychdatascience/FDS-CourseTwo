# Background reading: multi-panel figures

*Reading for Tutorial 05: Multi-panel figures: subplot, subplots and subplot_mosaic. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

Open almost any paper in a psychology or neuroscience journal and look at Figure 1. It will probably have several panels, labelled A, B, C and so on: a diagram of the experiment, a plot of the behavioural results, a brain image, a summary statistic. One view of the data is rarely enough, and a well-arranged figure lets the reader compare views at a glance instead of flipping between pages. Tutorial 05 teaches you to build such figures with Matplotlib. This reading explains the ideas behind them, the history of the tools, and how to prepare for the in-class exercise.

## Why put several plots in one figure?

The statistician and designer **Edward Tufte** popularized the term **small multiples** in the 1980s: a series of small plots that share the same design, so that the eye can compare them easily. The idea is simple and powerful. When panels share the same scales and layout, differences between them stand out; when they don't, the reader has to do the work of lining them up mentally.

Multi-panel figures serve several purposes:

- **Comparing groups or conditions**, such as one panel per experimental condition, all with the same axes.
- **Showing different views of the same data**, such as the distribution of each variable *and* how the variables relate to each other.
- **Telling a story in order**, from the design of a study to its main result.

Two classic designs appear in Tutorial 05 and its exercise:

- A **scatter plot matrix** (also called a correlation plot or pairs plot) shows every pair of variables in a grid: histograms on the diagonal, scatter plots below it and correlation values above it. It is one of the first figures many researchers make when they meet a new data set.
- A **scatter plot with marginal histograms** puts the distribution of each variable along the edge (the "margin") of the scatter plot, so you see each variable on its own and both together.

### A word about correlation

Both designs often report **Pearson's correlation coefficient**, *r*, which measures how closely two variables follow a straight-line relationship. It goes from -1 (perfect negative relationship) through 0 (no straight-line relationship) to +1 (perfect positive relationship). The idea grew out of Francis Galton's studies of heredity in the 1880s, and Karl Pearson gave it its modern mathematical form in the 1890s. Correlation is everywhere in psychology, from the reliability of a questionnaire to the relationship between brain activity and behaviour. A scatter plot next to the number is a good habit: very different patterns of data can produce the same *r*.

## Three tools in Matplotlib, three eras

Matplotlib has grown over twenty years, and its multi-panel tools reflect its history.

**`plt.subplot(rows, cols, index)`** is the oldest. It comes straight from MATLAB, which Matplotlib was designed to imitate. It makes one panel at a time in an imagined grid and makes it the "current" axes, so that the next `plt.` commands draw into it. Its panels are numbered **from 1**, left to right and top to bottom, because MATLAB counts from 1, unlike Python, which counts from 0. This is a common source of confusion.

**`fig, axs = plt.subplots(nrows, ncols)`** makes the whole grid at once and returns a NumPy array of axes objects, indexed from 0 like any array (`axs[0, 1]` is the first row, second column). You draw with methods such as `axs[0, 1].plot()` and `axs[0, 1].set_xlabel()`. Useful options include `figsize=(width, height)` in inches, `sharex=True` or `sharey=True` to give panels the same axis range, and `layout="constrained"` to space panels so labels don't overlap. Looping over `axs.flat` visits every panel in turn.

**`fig, axd = plt.subplot_mosaic(layout)`** arrived in Matplotlib 3.3, in 2020, as a "provisional" feature for "composing semantic axes layouts from text or nested lists", and quickly became popular. You describe the layout as a list of lists of names (or even as a little text picture), and you get back a *dictionary* of axes, so you draw with `axd['scatter'].plot()` instead of remembering row and column numbers. Repeating a name makes a panel span several cells; a `'.'` leaves a cell empty. The `gridspec_kw` argument, with `width_ratios` and `height_ratios`, makes some rows or columns bigger than others.

Under the hood, all three use the same machinery, called a **GridSpec**, that divides a figure into rows and columns. You can use it directly for full control, but the mosaic is usually easier to read.

## More examples to try

Each example is complete and runs on its own in a notebook cell.

**Example 1: one panel per condition, with shared axes.** `sharey=True` gives all panels the same y range, so the eye can compare heights across panels honestly.

```python
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=11)
conditions = ["easy", "medium", "hard"]
means = [450, 520, 610]

fig, axs = plt.subplots(1, 3, figsize=(9, 3), sharey=True,
                        layout="constrained")
for ax, cond, m in zip(axs, conditions, means):
    ax.hist(rng.normal(m, 60, 200), bins=20, color="tab:green")
    ax.set_title(cond)
    ax.set_xlabel("Reaction time (ms)")
axs[0].set_ylabel("Number of trials")
fig.suptitle("Reaction times by task difficulty")
plt.show()
```

**Example 2: a correlation coefficient, computed and written into a panel.** `np.corrcoef()` returns a 2 by 2 matrix; the off-diagonal entries hold the correlation between the two variables. `ax.text()` writes text, and with `transform=ax.transAxes` the position is given as a fraction of the panel (0 to 1), whatever the data range. `ax.axis('off')` hides the frame and ticks of a panel used only for text.

```python
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=5)
sleep_hours = rng.normal(7, 1, 80)
mood = 2 + 0.8 * sleep_hours + rng.normal(0, 1, 80)

r_matrix = np.corrcoef(sleep_hours, mood)
print(r_matrix)
r = r_matrix[0, 1]

fig, (ax_left, ax_right) = plt.subplots(1, 2, figsize=(7, 3))
ax_left.scatter(sleep_hours, mood, s=15)
ax_left.set_xlabel("Hours of sleep")
ax_left.set_ylabel("Mood rating")
ax_right.text(0.5, 0.5, f"r = {r:.2f}", fontsize=24,
              ha="center", va="center", transform=ax_right.transAxes)
ax_right.axis("off")
plt.show()
```

**Example 3: a mosaic with panels of different sizes.** This layout has a wide time-course panel on the left and a narrow summary panel on the right that shares its y range. The `width_ratios` make the left column three times as wide as the right one.

```python
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(seed=2)
trials = np.arange(1, 101)
accuracy = 0.6 + 0.3 * (1 - np.exp(-trials / 25)) + rng.normal(0, 0.04, 100)

fig, axd = plt.subplot_mosaic([["timecourse", "summary"]],
                              gridspec_kw={"width_ratios": [3, 1]},
                              figsize=(8, 3), layout="constrained")
axd["timecourse"].plot(trials, accuracy, ".", color="tab:purple")
axd["timecourse"].set_xlabel("Trial")
axd["timecourse"].set_ylabel("Proportion correct")
axd["summary"].boxplot([accuracy[:20], accuracy[-20:]])
axd["summary"].set_xticks([1, 2], ["first 20", "last 20"])
axd["summary"].set_ylim(axd["timecourse"].get_ylim())  # same y range
axd["summary"].set_yticklabels([])                      # avoid repeating
fig.suptitle("Learning across a session")
plt.show()
```

**Example 4: empty cells, a spanning panel and panel letters.** A `'.'` in the layout leaves a gap; repeating a name makes a panel span two cells. Letters in the corner of each panel help readers follow your text.

```python
import numpy as np
import matplotlib.pyplot as plt

layout = [["A", "A"],
          ["B", "."]]
fig, axd = plt.subplot_mosaic(layout, figsize=(6, 5), layout="constrained")
x = np.linspace(0, 10, 200)
axd["A"].plot(x, np.sin(x))
axd["B"].plot(x, np.cos(x), color="tab:orange")
for name, ax in axd.items():
    ax.text(-0.1, 1.05, name, transform=ax.transAxes,
            fontsize=14, fontweight="bold")
plt.show()
```

## Getting ready for the in-class exercise

In class you make two figures from simulated data: a 2 by 2 correlation plot built with `plt.subplot()`, and a scatter plot with marginal histograms built with `plt.subplot_mosaic()`. There is no single right answer: the goal is a clear, complete, good-looking figure. Here is what helps.

**Simulate data you understand.** A relationship such as "y equals a slope times x, plus noise" is easy to control. Changing the amount of noise changes the correlation: more noise pulls *r* towards 0. Use a seeded generator (`np.random.default_rng(seed)`) so your figure stays the same when you rerun the notebook.

**Remember what `np.corrcoef()` returns.** It is a matrix, not a single number (Example 2). The diagonal always holds 1s; the number you want is off the diagonal.

**Numbering in `plt.subplot()` starts at 1.** In a 2 by 2 grid, the locations are 1 (top left), 2 (top right), 3 (bottom left) and 4 (bottom right). Call `plt.subplot()` *before* the drawing commands for that panel. If you need to change a panel later, keep it in a variable: `ax = plt.subplot(2, 2, 2)`.

**Text inside a panel.** `plt.text(x, y, "text")` (or `ax.text`) places text at data coordinates; adding `transform=ax.transAxes` places it at a fraction of the panel instead, which is often easier (Example 2). An f-string with `:.2f` rounds a number to two decimals.

**Line up axes that show the same variable.** In a scatter plot matrix or a marginal histogram layout, panels in the same column usually show the same x variable, and panels in the same row the same y variable. Make the matching axes cover the same range, either by sharing them or by copying the limits with `get_xlim()`/`set_xlim()` or `get_ylim()`/`set_ylim()` (Example 3). Then a bar in a histogram sits exactly next to the points it counts.

**Turn a histogram sideways** with `orientation="horizontal"`; its bars then run along the x axis and its values along the y axis, so it can share a y axis with a neighbouring scatter plot.

**Plan the mosaic on paper first.** Sketch the grid, give each panel a meaningful name (`"scatter"`, `"hist_x"`), repeat names for panels that span cells, and use `'.'` for empty corners. Every row of the layout must have the same number of entries. Then use `width_ratios` and `height_ratios` to make the main panel big and the side panels thin.

**Polish.** Label every axis that carries information, with units; remove tick labels that only repeat the neighbouring panel; add an overall title with `fig.suptitle()`; and use `layout="constrained"` (or `plt.tight_layout()`) if labels overlap. A good final test: could someone who has not seen your code say what each panel shows?

**Common mistakes:** drawing into the wrong panel because a different one was "current", using index 0 with `plt.subplot()`, and histograms whose ranges don't match the scatter plot next to them.

## Key ideas

- Multi-panel figures let readers compare views; panels that share design and scales ("small multiples") are easiest to compare.
- Pearson's *r* summarizes straight-line relationships; always show the scatter plot too.
- `plt.subplot()` (MATLAB-style, numbered from 1) makes one panel at a time; `plt.subplots()` makes a grid as an array of axes; `plt.subplot_mosaic()` (Matplotlib 3.3, 2020) makes named panels in flexible layouts.
- Share or copy axis limits so panels that show the same variable line up.
- Label axes, remove repeated ticks, and use constrained layout to avoid overlap.

## Further reading

- Arranging multiple axes in a figure, in the Matplotlib documentation: <https://matplotlib.org/stable/users/explain/axes/arranging_axes.html>
- Complex and semantic figure composition (`subplot_mosaic`): <https://matplotlib.org/stable/users/explain/axes/mosaic.html>
- Constrained layout guide: <https://matplotlib.org/stable/users/explain/axes/constrainedlayout_guide.html>
- `numpy.corrcoef` reference: <https://numpy.org/doc/stable/reference/generated/numpy.corrcoef.html>
- Edward Tufte's website, with material on small multiples and graphic design: <https://www.edwardtufte.com>
