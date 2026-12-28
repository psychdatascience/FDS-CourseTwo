# Computer Simulations: background reading

*Reading for Tutorial 11: Computer Simulations. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

## Why read this?

In the tutorial you will make NumPy flip coins and hold elections thousands of times. That can feel like a game, but it is one of the most useful habits a researcher can learn. When a question about chance is too hard to answer with a formula, or when you do not trust the formula, you can let the computer *pretend* to run the study many times and simply count what happens. This reading tells you where that idea came from, what "random" means on a computer, how psychologists use simulations, and which tools you will meet in the tutorial. It ends with a section that prepares you for the in-class exercise.

## A short history of simulation

The idea of learning about probability by repeating a random experiment is old. In the 18th century the French naturalist Georges-Louis Leclerc, Comte de Buffon, described a puzzle now known as *Buffon's needle*: if you drop a needle on a floor made of parallel wooden boards, how likely is it to cross a line between two boards? The answer involves the number π, which means that, in principle, you could estimate π by dropping a needle many times and counting. People did try this by hand. It works, but slowly.

The method only became practical with electronic computers. In the 1940s, at the Los Alamos laboratory in New Mexico, the mathematician **Stanislaw Ulam** and the mathematician and computer pioneer **John von Neumann** worked on problems about how neutrons travel through material. The equations were too hard to solve exactly. Ulam, who had been thinking about the chances of winning a game of solitaire, realized that it could be easier to *play out* many random cases and count the results than to calculate the probability. Von Neumann helped turn this into a computer method, run on some of the first electronic computers, such as ENIAC. Their colleague **Nicholas Metropolis** suggested the code name **Monte Carlo**, after the famous casino in Monaco, and Metropolis and Ulam published a paper titled "The Monte Carlo Method" in 1949. The name stuck: today any method that uses repeated random sampling to estimate an answer is called a Monte Carlo method.

Monte Carlo methods are now everywhere: in physics, weather forecasting, finance, engineering, and, as you will see, in psychology and neuroscience.

## What "random" means on a computer

A computer follows instructions exactly, so how can it produce random numbers? Usually it doesn't. It uses a **pseudorandom number generator** (PRNG): a small algorithm that produces a long sequence of numbers that *look* random and pass many statistical tests of randomness, but that is completely determined by its starting value, the **seed**. Von Neumann himself proposed one of the first such methods (the "middle-square" method), which turned out to have serious flaws. Better generators followed. For many years NumPy used the **Mersenne Twister**, published in 1998 by Makoto Matsumoto and Takuji Nishimura. NumPy's newer interface, `np.random.default_rng()`, uses a generator called **PCG64**, from the PCG family designed by Melissa O'Neill.

Two facts matter for you:

1. **The same seed gives the same numbers.** That is what makes a simulation reproducible: your classmate, your instructor or your future self can rerun your notebook and get exactly your results.
2. **A different seed gives different numbers, but with the same statistical behavior.** Changing the seed is like running the same study with new participants.

```python
import numpy as np

rng = np.random.default_rng(2027)
print(rng.integers(1, 7, size=5))   # five rolls of a six-sided die

rng = np.random.default_rng(2027)   # same seed again...
print(rng.integers(1, 7, size=5))   # ...exactly the same five rolls

rng = np.random.default_rng(7)      # a different seed
print(rng.integers(1, 7, size=5))   # different rolls, still fair dice
```

Notice that `rng.integers(1, 7)` never returns 7: as with Python's `range()`, the upper end is excluded.

## The tools: NumPy's random generator and seaborn

**NumPy** (short for *Numerical Python*) grew out of two earlier libraries, Numeric and Numarray, which Travis Oliphant merged into NumPy in the mid-2000s. It is the foundation that pandas, scikit-learn, SciPy and most other scientific Python libraries are built on. Its `random` module can draw numbers from dozens of probability distributions. The modern way to use it, and the one the tutorial uses, is to make a **generator object** once and then call its methods:

- `rng = np.random.default_rng(seed)` makes the generator;
- `rng.random(size)` gives numbers spread evenly between 0 and 1 (a *uniform* distribution);
- `rng.integers(low, high, size)` gives whole numbers;
- `rng.binomial(n, p, size)` gives the number of "successes" in `n` yes/no trials, each with probability `p`, repeated `size` times;
- `rng.normal(mean, sd, size)` gives numbers from a bell curve.

You may also see older code that calls `np.random.seed(42)` and then `np.random.normal(...)` directly. That older interface still works and you will meet it in the next tutorial, but NumPy's documentation recommends the generator object for new code.

**seaborn**, written by Michael Waskom, is a plotting library built on top of Matplotlib that makes statistical plots, such as histograms, with very little code. The tutorial uses `sns.displot()` to look at the distribution of simulated results.

## Binomial and normal: two distributions you will meet

A **Bernoulli trial** is a single event with two outcomes: a coin lands heads or not, a participant answers correctly or not, a voter chooses candidate A or not. If you repeat a Bernoulli trial `n` times, always with the same probability `p`, the number of successes follows a **binomial distribution**. Its average is `n × p` and its standard deviation is `√(n × p × (1 − p))`.

In 1733 Abraham de Moivre showed that when `n` is large, the binomial distribution has almost exactly the shape of a bell curve, the **normal distribution**. That result, later generalized by Pierre-Simon Laplace, is one of the first steps toward the *central limit theorem*, which explains why bell curves appear so often in data. The tutorial lets you check de Moivre's result by simulation.

```python
import numpy as np

rng = np.random.default_rng(1)
n_items, p_guess = 40, 0.25          # a 40-item test with four answer options
scores = rng.binomial(n_items, p_guess, size=100_000)   # 100,000 pure guessers

print("simulated mean:", scores.mean())
print("formula mean:  ", n_items * p_guess)
print("simulated SD:  ", round(scores.std(), 3))
print("formula SD:    ", round(np.sqrt(n_items * p_guess * (1 - p_guess)), 3))
```

The simulated and formula values agree closely, because every simulated test really is a set of 40 independent trials with the same probability. Keep that condition in mind: a formula is only as good as its assumptions.

## How researchers use simulations

Psychologists and neuroscientists use simulations all the time, often without calling them "Monte Carlo":

- **Chance performance.** How many correct answers could a participant get by guessing? If a patient scores 14 out of 40 on a four-choice memory test, is that better than guessing? A simulation of many guessers answers this directly.
- **Planning studies (power analysis).** Before collecting data, researchers simulate their planned experiment many times with a realistic effect size, and count how often the analysis would detect the effect. If it would succeed only 30% of the time, they need more participants.
- **Permutation tests and the bootstrap.** Shuffling labels or resampling data thousands of times gives p-values and confidence intervals without strong assumptions about the shape of the data. The bootstrap was introduced by the statistician Bradley Efron in 1979.
- **Models of the mind.** Many models of decision making, such as the drift-diffusion model of reaction times, describe a noisy process that accumulates evidence over time. Simulating the model shows what reaction-time distributions it predicts, which researchers compare with real data.
- **Polls and forecasts.** Election forecasters simulate thousands of possible elections from the polls, and report the fraction their candidate wins. That is exactly what you will build in the tutorial.

A famous lesson about polls comes from the 1936 US presidential election. The magazine *Literary Digest* collected millions of mail-in ballots and predicted that Alf Landon would beat Franklin Roosevelt. A much smaller poll by George Gallup, chosen to be more representative, correctly predicted Roosevelt's win. A huge sample cannot fix a *biased* one. Simulation helps with the other kind of error, the random wobble of a fair sample, which shrinks as the sample grows.

```python
import numpy as np

rng = np.random.default_rng(3)
true_support = 0.52
for n in [100, 400, 1600, 6400]:
    poll_results = rng.binomial(n, true_support, size=20_000) / n   # 20,000 polls of size n
    print(f"poll of {n:5d}: SD of the poll result = {poll_results.std():.4f}")
```

Each time the sample is four times larger, the spread of the poll results is cut roughly in half. The spread shrinks with the *square root* of the sample size.

## Getting ready for the in-class exercise

The in-class exercise asks you to write a small reusable function, run many simulated "experiments" at once, turn the results into probabilities, compare simulated spreads with a formula, and replace copy-and-paste code with a loop. Here are the techniques you will need, shown on different examples.

**Functions with a default argument, and `return`.** A default value is used when the caller gives no argument. A function hands its result back with `return`; anything created inside a function and not returned disappears when the function ends.

```python
def make_greeting(name="friend"):
    message = f"Hello, {name}!"
    return message          # without this line, the caller would get None

print(make_greeting())        # uses the default
print(make_greeting("Ada"))   # uses the argument
```

**Estimating a probability by counting.** A comparison on a NumPy array gives an array of `True`/`False`. `np.sum()` counts the `True` values and `np.mean()` gives their proportion, because Python treats `True` as 1 and `False` as 0.

```python
import numpy as np

rng = np.random.default_rng(5)
n_sims = 50_000
correct = rng.binomial(30, 0.5, size=n_sims)   # 30 true/false questions, pure guessing

print("P(exactly 20):", np.mean(correct == 20))
print("P(20 or more):", np.mean(correct >= 20))
print("P(more than 20):", np.mean(correct > 20))
```

Read the operators carefully: `>=` includes the boundary value and `>` does not. Words such as "at least", "more than", "fewer than" and "at most" each map to one operator, and choosing the wrong one is the most common mistake. A useful check is that two **complementary** outcomes, which together cover every case exactly once, have probabilities that add up to 1 (perhaps as 0.9999999999999999, a harmless rounding effect).

**Simulated spread versus formula spread.** `np.std()` measures the spread of your simulated results. The formula `√(n × p × (1 − p))` was derived for one specific situation: a fixed number of trials that all share the same probability. The example below, about students taking a 50-question test, simulates that situation and one that breaks it, where each student has their own skill level.

```python
import numpy as np

rng = np.random.default_rng(11)
n_q, n_students = 50, 20_000

same_skill = rng.binomial(n_q, 0.7, size=n_students)        # everyone has p = 0.7
skills = rng.uniform(0.5, 0.9, size=n_students)              # each student has their own p
mixed_skill = rng.binomial(n_q, skills)                      # an array of p's: one per student

print("formula SD:   ", round(np.sqrt(n_q * 0.7 * 0.3), 2))
print("same p SD:    ", round(same_skill.std(), 2))
print("different p SD:", round(mixed_skill.std(), 2))
```

Notice that `rng.binomial()` accepts an *array* of probabilities and then uses a different one for each draw. Run the code and compare the three numbers. Before you read them, ask yourself which of the two simulations matches the situation the formula was built for.

**Loops instead of copy and paste.** When you need the same calculation for several values, put the values in a list, loop over them, and collect the results in a second list in the same order.

```python
import numpy as np

rng = np.random.default_rng(8)
test_lengths = [10, 20, 40, 80]
sds = []
for n_q in test_lengths:
    scores = rng.binomial(n_q, 0.6, size=10_000)
    sds.append(scores.std())
for n_q, sd in zip(test_lengths, sds):
    print(f"{n_q:3d} questions: SD = {sd:.2f}")
```

**Weighted averages.** A weighted average gives some values more influence than others: multiply each value by its weight, add them up, and divide by the sum of the weights. NumPy's `np.average()` does this for you, which is a handy way to check a loop you write yourself.

```python
import numpy as np

ratings = np.array([4.0, 3.0, 5.0])     # three reviewers' ratings of a study
weights = np.array([1, 2, 1])           # the second reviewer counts double
by_hand = np.sum(ratings * weights) / np.sum(weights)
print(by_hand, np.average(ratings, weights=weights))
```

**Common mistakes to avoid.** Forgetting to reset the generator before a simulation you want to reproduce; reporting a count when a proportion is asked for (divide by the number of simulations, or use `np.mean()`); mixing up `>` and `>=`; and copying a block of code three times and then editing only two of the copies.

## Key ideas

- A Monte Carlo simulation answers questions about chance by running a random process many times and counting outcomes. The method was developed by Ulam, von Neumann and Metropolis in the 1940s.
- Computers use pseudorandom number generators; a seed makes the sequence reproducible.
- `np.random.default_rng()` creates NumPy's modern generator; `rng.binomial()` simulates counts of yes/no outcomes.
- A binomial distribution with large `n` looks like a normal distribution (de Moivre), but only if every trial has the same probability.
- The spread of a sampling distribution shrinks with the square root of the sample size.

## Further reading

- NumPy random generator documentation: <https://numpy.org/doc/stable/reference/random/generator.html>
- NumPy project page: <https://numpy.org/>
- seaborn documentation: <https://seaborn.pydata.org/>
- Monte Carlo method (Wikipedia): <https://en.wikipedia.org/wiki/Monte_Carlo_method>
- Binomial distribution (Wikipedia): <https://en.wikipedia.org/wiki/Binomial_distribution>
