# Optimization and linear regression: background reading

*Reading for Tutorial 13: Optimization and linear regression. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

## Why read this?

In Tutorial 11, *Computer Simulations*, you started from a model and *generated* data. In this one you go the other way: you start from data and search for the model that describes it best. That search is called **optimization**, and fitting a straight line to data by optimization is called **linear regression**. Almost every number a psychologist or neuroscientist reports from a model, such as how much reaction time slows with each extra item held in memory, or how strongly a brain area responds to a stimulus, comes from these two steps: define how wrong a model is, then search for the parameters that make it least wrong. This reading gives you the history behind these ideas, the intuition behind the key terms, and practice with the NumPy tools you will use.

## What optimization means

**Optimization** is the process of finding the best possible solution to a problem, given some rules. In data analysis, "best" almost always means "least wrong", so optimization means **minimizing** a number that measures how badly a model fits.

Think of an archer. The first arrows land off-center, so the archer adjusts the aim a little after each shot, using where the last arrow landed. Each adjustment reduces the error. Fitting a model works the same way: we try values for the model's parameters (for a line, its slope and intercept), measure how far the predictions are from the data, and adjust.

The tutorial uses three words for this:

- **Error**: for one data point, the data value minus the model's prediction.
- **Cost** (also called *loss* or *objective function*): one number that summarizes all the errors. In this course it is usually the **sum of squared errors (SSE)**: square every error and add them up. Dividing the SSE by the number of points gives the **mean squared error (MSE)**, which you will meet in later tutorials.
- **Optimal**: the parameter values with the lowest cost.

Why square the errors? Squaring makes every error positive (so misses above and below the line cannot cancel out), and it punishes large misses much more than small ones. It also makes the mathematics convenient, which is one reason the method became so popular.

## A short history: from calculus to least squares

People have looked for maxima and minima since antiquity, for example the shape that encloses the largest area for a given perimeter. A general tool arrived in the late 17th century, when **Isaac Newton** and **Gottfried Wilhelm Leibniz** independently developed calculus. Calculus gives the **derivative**, the slope of a curve at a point. At the bottom of a U-shaped curve the slope is zero, so setting the derivative to zero is a classic way to find a minimum.

The method of **least squares**, choosing the line that makes the sum of squared errors as small as possible, was published by the French mathematician **Adrien-Marie Legendre** in 1805. The German mathematician **Carl Friedrich Gauss** published it in 1809 and said he had been using it since the 1790s. Gauss had famously used this kind of calculation to predict where the newly discovered dwarf planet Ceres would reappear after it was lost behind the glare of the Sun in 1801, and astronomers found it close to where he said. Astronomy was the first great use of least squares; psychology, economics and biology followed in the 19th and 20th centuries.

Another important idea is **gradient descent**, usually credited to **Augustin-Louis Cauchy** in 1847. Imagine you are on a foggy hill and want to reach the valley: you cannot see the bottom, but you can feel which way the ground slopes under your feet, so you take a small step downhill, feel again, and repeat. Gradient descent does this with the derivative of the cost. Versions of it train almost every modern machine learning model, including the neural networks behind language models.

## Brute force, smart search, and exact answers

The tutorial starts with the simplest search there is, **brute force** (also called a *grid search*): make a list of candidate values, compute the cost of each one, and keep the cheapest. It is easy to understand and always works, but it has two weaknesses:

1. **Precision.** The answer can only be as precise as the grid. If candidates are 0.1 apart, the best you can do is land within 0.05 of the true minimum. "Zooming in", that is searching again with a finer grid around the best value, improves this.
2. **Cost in time.** With one parameter and 100 candidates you compute 100 costs. With two parameters you need 100 × 100 = 10,000; with five, ten billion. Smarter methods, such as gradient descent, follow the slope instead of checking every point.

For a straight line (and for polynomials) there is a third option: the least-squares solution can be computed **exactly** with a formula, which is what NumPy's `np.polyfit()` does for you in a fraction of a second.

```python
import numpy as np

# Reaction times (ms) of one participant on 8 trials
rts = np.array([512, 498, 530, 610, 545, 502, 488, 575])

# Brute force: which single number c makes the SSE of "predict c every time" smallest?
candidates = np.linspace(400, 700, 301)          # 1 ms apart
costs = np.array([np.sum((rts - c) ** 2) for c in candidates])
best = candidates[np.argmin(costs)]

print("best constant by brute force:", best)
print("mean of the data:            ", rts.mean())
```

The best constant is the mean (to the precision of the grid). That is a small but beautiful fact: **the mean is the least-squares summary of a set of numbers**. Every time you report an average, you are reporting the solution of an optimization problem.

## The NumPy tools: `polyfit` and `polyval`

A **polynomial** is a sum of powers of *x*: a line is `b1*x + b0` (degree 1), a parabola `b2*x**2 + b1*x + b0` (degree 2), and so on. NumPy gives you two functions:

- `np.polyfit(x, y, deg)` finds the least-squares coefficients of a polynomial of degree `deg`. It returns them with the **highest power first**: for a line, slope then intercept.
- `np.polyval(coeffs, x_new)` evaluates that polynomial at any values you like, giving predictions.

```python
import numpy as np

# Practice sessions and accuracy (%) on a new task: learning slows down over time
sessions = np.array([1, 2, 3, 4, 5, 6, 7, 8])
accuracy = np.array([52, 63, 71, 76, 80, 82, 83, 84])

line = np.polyfit(sessions, accuracy, 1)
curve = np.polyfit(sessions, accuracy, 2)
print("line coefficients (slope, intercept):", np.round(line, 2))
print("parabola coefficients:", np.round(curve, 2))
print("prediction of each model for session 4.5:",
      np.round(np.polyval(line, 4.5), 1), np.round(np.polyval(curve, 4.5), 1))
```

## Choosing a model: underfitting and overfitting

Fitting the parameters is only half the job. You also have to choose the **model**: a line, a parabola, something more flexible? A more flexible model (a higher polynomial degree) has more parameters, so it can always bend closer to the data points. Its SSE on the data you fitted will be **the same or lower**, never higher. That does not mean it is better.

- A model that is too simple **underfits**: it misses the real pattern (a straight line through a clearly curved relationship).
- A model that is too flexible **overfits**: it fits the random noise as well as the pattern. It looks wonderful on the data it was fitted to and predicts new data poorly.

The physicist Freeman Dyson recalled Enrico Fermi quoting John von Neumann: "With four parameters I can fit an elephant, and with five I can make him wiggle his trunk." The point is that a model with enough parameters can fit almost anything, so a good fit alone proves little. High-degree polynomials are a classic example: in 1901 the mathematician Carl Runge showed that they can swing wildly between and beyond the points they are fitted to, an effect now called *Runge's phenomenon*.

The cure is to judge a model on data it has **not** seen. That idea, held-out test data, is the heart of machine learning, which begins in Tutorial 15.

In psychology and neuroscience, choosing between models is also a scientific question: does forgetting follow a power curve or an exponential curve? Does a learning model need one learning rate or two? Researchers fit each model by minimizing a cost and then compare them using methods that reward good predictions and penalize unnecessary parameters.

## Getting ready for the in-class exercise

The in-class exercise asks you to find minimums by brute force, compute a cost curve for a model with one parameter, compare polynomial models with the SSE, and look at what a too-flexible model does outside the range of the data and across many data sets. Here are the techniques, on different examples.

**The "keep the best so far" loop.** Start with an impossibly bad best value (`float('inf')`, infinity, is larger than any number) and replace it whenever you find something better. This is what `np.argmin()` does for you in one line.

```python
import numpy as np

def g(t):
    return (t - 2.5) ** 2 + 1          # a U-shaped curve with its lowest point at t = 2.5

best_t, best_g = None, float('inf')
for t in np.linspace(0, 5, 11):        # candidates 0.5 apart
    value = g(t)
    if value < best_g:
        best_t, best_g = t, value
print(f"best t = {best_t}, g(t) = {best_g}")
```

Check the spacing of your grid: `np.linspace(start, stop, num)` includes both ends, so the step is `(stop - start) / (num - 1)`. With 11 points from 0 to 5 the step is 0.5. A finer grid needs more points.

**A cost curve for one parameter.** Write a small function that returns the cost for one parameter value, call it for every candidate, and plot cost against parameter. The example below fits a forgetting curve, in which the percentage of words recalled drops exponentially with time and a single parameter, the forgetting rate, controls how fast. It is a different model from the exercise, but the pattern is the same.

```python
import numpy as np
import matplotlib.pyplot as plt

days = np.array([0, 1, 2, 4, 7, 14])
recalled = np.array([98, 70, 55, 38, 22, 9])       # % of words recalled

def cost(rate):
    prediction = 100 * np.exp(-rate * days)
    errors = recalled - prediction
    return np.sum(errors ** 2)

rates = np.linspace(0, 1, 201)
costs = [cost(r) for r in rates]
best_rate = rates[np.argmin(costs)]

fig, ax = plt.subplots()
ax.plot(rates, costs)
ax.axvline(best_rate, linestyle='--')
ax.set_xlabel('forgetting rate')
ax.set_ylabel('SSE')
print("best forgetting rate:", round(best_rate, 3))
```

A curve that falls to a single lowest point and rises again is what a healthy cost curve usually looks like. The forgetting curve itself goes back to Hermann Ebbinghaus, who measured his own memory for nonsense syllables and published the results in 1885.

**Comparing models with the SSE.** Fit each candidate with `np.polyfit()`, predict with `np.polyval()`, and compute the SSE with a small helper. Writing the helper once and reusing it prevents typos.

```python
import numpy as np

def sse(y_hat, y):
    return np.sum((y - y_hat) ** 2)

rng = np.random.default_rng(10)
hours = np.linspace(0, 10, 25)                       # hours of sleep deprivation
lapses = 3 + 0.8 * hours + rng.normal(0, 1.5, 25)    # attention lapses (a linear truth)

for deg in [1, 2, 6]:
    coeffs = np.polyfit(hours, lapses, deg)
    print(f"degree {deg}: {len(coeffs)} coefficients, SSE = {sse(np.polyval(coeffs, hours), lapses):.1f}")
```

The SSE goes down as the degree goes up, even though the truth here is a straight line. That is exactly why the SSE on the fitted data cannot, on its own, tell you which model is best.

**Predicting outside the data (extrapolation).** Evaluate each fitted model on a wider range of *x* than the data cover and plot them together. Compare the curves inside the data range and outside it.

```python
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(10)
hours = np.linspace(0, 10, 25)
lapses = 3 + 0.8 * hours + rng.normal(0, 1.5, 25)
x_wide = np.linspace(-5, 15, 200)

fig, ax = plt.subplots()
ax.scatter(hours, lapses, color='k', label='data')
for deg in [1, 6]:
    coeffs = np.polyfit(hours, lapses, deg)
    ax.plot(x_wide, np.polyval(coeffs, x_wide), label=f'degree {deg}')
ax.set_ylim(-20, 40)
ax.set_xlabel('hours awake beyond normal')
ax.set_ylabel('attention lapses')
ax.legend()
```

**Many data sets, one table of results.** To see how a model behaves *typically*, repeat the whole fit on many simulated data sets and store the results in a 2D array, one row per data set and one column per model. `.mean(axis=0)` and `.std(axis=0)` then summarize each column. Remember to set the seed *before* generating each data set.

```python
import numpy as np

results = np.zeros((5, 2))               # 5 data sets, 2 numbers per data set
for i in range(5):
    np.random.seed(i)
    sample = np.random.normal(100, 15, size=30)   # older NumPy interface, as in the exercise
    results[i, 0] = sample.mean()
    results[i, 1] = sample.std()
print(results.round(1))
print("column means:", results.mean(axis=0).round(1))
print("column SDs:  ", results.std(axis=0).round(1))
```

**Common mistakes to avoid.** Mixing up the order of `np.polyfit()`'s output (highest power first); comparing SSEs of models fitted to different data; forgetting that a finer grid may change your answer in the last decimals; and concluding that the lowest SSE means the best model.

## Key ideas

- Optimization means searching for the parameter values that minimize a cost; in this course the cost is usually the sum of squared errors.
- Least squares was published by Legendre (1805) and Gauss (1809); gradient descent goes back to Cauchy (1847).
- Brute-force search is simple but limited by its grid and slow with many parameters; `np.polyfit()` finds the least-squares polynomial exactly.
- The mean is the least-squares summary of a set of numbers.
- More flexible models always fit the data they were trained on at least as well, but can predict new data worse: that is overfitting.

## Further reading

- `numpy.polyfit` documentation: <https://numpy.org/doc/stable/reference/generated/numpy.polyfit.html>
- `numpy.polyval` documentation: <https://numpy.org/doc/stable/reference/generated/numpy.polyval.html>
- Least squares (Wikipedia): <https://en.wikipedia.org/wiki/Least_squares>
- Gradient descent (Wikipedia): <https://en.wikipedia.org/wiki/Gradient_descent>
- Overfitting (Wikipedia): <https://en.wikipedia.org/wiki/Overfitting>
