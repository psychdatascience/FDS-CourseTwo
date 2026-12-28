*Reading for Tutorial 12: Inference by resampling: bootstrap confidence intervals, permutation tests and effect sizes. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Inference by Resampling: Background Reading

In [Tutorial 12](../tu12_InferenceResampling_PreClass.ipynb) you answer the three big questions of statistical inference (how precise is my estimate, could it be chance, and how big is the effect?) by letting the computer reshuffle and resample your data thousands of times. This reading tells the story behind those methods: a cup of tea in an English research station, a statistician who found that the computer could replace pages of formulas, and a crisis that made psychologists rethink how they report results. It also adds examples you can run yourself, and it ends with a section that prepares you for the in-class exercise.

**How to use this reading.** It takes about 25 minutes to read, a bit longer if you run the examples. Every code example below is small, uses NumPy (a few also use SciPy, pandas or Matplotlib) and was run before it was printed here, so the output you see is the output you will get. To run an example that reads a data file, start it from the `tutorials` folder, as you do with the tutorials. Nothing here is graded.

## 1. A lady, some tea, and the idea of a permutation test

In the 1920s, the statistician **Ronald A. Fisher** worked at Rothamsted Experimental Station, an agricultural research institute north of London. The story goes that at an afternoon tea a colleague declined a cup that Fisher had poured, because the milk had been put in first: she said she could taste whether the tea or the milk had gone into the cup first. According to Fisher's daughter and biographer, Joan Fisher Box, the colleague was the biologist Muriel Bristol. How could anyone test a claim like that?

Fisher used the question to open his book *The Design of Experiments* (1935). His design: prepare eight cups, four with milk first and four with tea first, present them in a random order, and tell the lady that there are four of each. She must pick the four milk-first cups. Then Fisher asked the question that every permutation test asks: **if she cannot taste the difference at all, how likely is a result this good just by luck?** If she is guessing, every way of picking four cups out of eight is equally likely, so the answer is a matter of counting.

**Example 1: counting the ways.**

```python
from itertools import combinations
from math import comb

cups = range(8)                                     # cups 0-7
ways = list(combinations(cups, 4))                  # every way to pick 4 cups as "milk first"
print('number of ways to choose 4 of 8 cups:', len(ways), '=', comb(8, 4))
print('P(all 8 correct by pure guessing) = 1 /', len(ways), '=', round(1 / len(ways), 4))

# at least 3 of the 4 milk-first cups right: 1 way with all 4, 4 * 4 = 16 ways with exactly 3
print('P(3 or more of the 4 right by guessing) =', round((1 + comb(4, 3) * comb(4, 1)) / 70, 4))
```

Output:

```text
number of ways to choose 4 of 8 cups: 70 = 70
P(all 8 correct by pure guessing) = 1 / 70 = 0.0143
P(3 or more of the 4 right by guessing) = 0.2429
```

Only one of the 70 possible choices is entirely right, so a guesser gets all eight cups right with probability 1/70, about 0.014. Notice also that getting "three of the four" right is not impressive at all: a guesser does that or better about a quarter of the time. That is why Fisher wanted the test to be strict.

The deep idea here is that the **random assignment** in the experiment is what creates the chance model. Nobody needs to assume that taste perceptions follow a normal distribution. If the treatment (here, milk first) does nothing, then the labels are arbitrary, and every relabelling of the data is equally likely. This is exactly the logic you use in the tutorial when you shuffle "sleep" and "wake" labels. With small data you can even list **every** relabelling, as Fisher did, and get an exact *p*-value:

**Example 2: an exact permutation test, and random shuffles that approximate it.**

```python
import numpy as np
from itertools import combinations

treated = np.array([12, 15, 14, 17])   # a tiny made-up experiment: 4 people per group
control = np.array([10, 11, 13, 9])
pooled = np.concatenate([treated, control])
observed = treated.mean() - control.mean()

diffs = []
for idx in combinations(range(8), 4):                # all 70 ways to choose who is "treated"
    mask = np.zeros(8, dtype=bool)
    mask[list(idx)] = True
    diffs.append(pooled[mask].mean() - pooled[~mask].mean())
diffs = np.array(diffs)

print('observed difference:', observed)
print('exact two-sided p = ', np.sum(np.abs(diffs) >= abs(observed)), '/ 70 =', round(np.mean(np.abs(diffs) >= abs(observed)), 4))

rng = np.random.default_rng(0)
null = np.array([(lambda s: s[:4].mean() - s[4:].mean())(rng.permutation(pooled)) for _ in range(10000)])
print('random shuffles:   p =', round((np.sum(np.abs(null) >= abs(observed)) + 1) / 10001, 4))
```

Output:

```text
observed difference: 3.75
exact two-sided p =  4 / 70 = 0.0571
random shuffles:   p = 0.0571
```

The *p*-value of 4/70 is exact, because we listed all 70 ways of splitting 8 people into two groups of 4. With 36 people, as in the tutorial's sleep study, there are more than 9 billion ways to split them into two groups of 18, far too many to list, so we take a large random sample of shuffles instead, and the answer is very close to the exact one.

In the same book Fisher analysed data that Charles Darwin had collected on 15 pairs of plants, one cross-fertilized and one self-fertilized in each pair. For paired data like these he imagined swapping the two members of each pair, which changes the sign of their difference, and counted all 2<sup>15</sup> = 32,768 possible sign patterns by hand. That is the **sign-flip test** of Part 4 of the tutorial, and Fisher found that it gave nearly the same answer as the *t*-test. In 1937 the Australian mathematician **E. J. G. Pitman** published a series of papers titled "Significance tests which may be applied to samples from any populations", which worked out the theory of these tests carefully for differences between groups and for correlations.

There was one big problem: for anything but tiny data sets, listing every rearrangement by hand was impossible. For decades, permutation tests were admired in theory and used mainly to justify the formula-based tests (such as the *t*-test, published by William Gosset under the pen name "Student" in 1908) that approximate them. Only when computers became fast and cheap could people simply *do* the shuffling. Today, 10,000 shuffles take a fraction of a second.

## 2. Efron's bootstrap

The permutation test answers "could it be chance?". It does not tell you how precise an estimate is. For that, statisticians traditionally used formulas for the **standard error**, such as $s/\sqrt{n}$ for a mean. But many useful statistics have no simple formula: the median, a ratio of two means, a correlation in a skewed sample, the difference between two medians.

In 1979 **Bradley Efron**, a statistician at Stanford University, published "Bootstrap methods: another look at the jackknife" in the *Annals of Statistics*. (The *jackknife* was an older resampling method, introduced by Maurice Quenouille and named by John Tukey, that leaves out one observation at a time.) Efron's idea was startlingly simple: treat the sample as if it were the population, draw new samples from it **with replacement**, compute the statistic on each, and use the spread of those values as the standard error. The name comes from the phrase "to pull oneself up by one's bootstraps": the data are used to judge their own precision. At first many statisticians found it hard to believe that something so simple could work, but theory and thousands of simulations showed that, for a wide range of statistics and reasonable sample sizes, it does.

**Example 3: a standard error for the median, with no formula.** Reaction times are usually right-skewed, so researchers often summarize them with the median. The bootstrap gives the median's standard error as easily as the mean's:

```python
import numpy as np

rng = np.random.default_rng(1)
rts = np.round(rng.lognormal(mean=6.3, sigma=0.4, size=25))   # 25 made-up reaction times (ms), right-skewed
boot_medians = np.median(rng.choice(rts, size=(10000, len(rts))), axis=1)

print('median RT:', np.median(rts), 'ms')
print('bootstrap SE of the median:', round(boot_medians.std(), 1), 'ms')
print('bootstrap SE of the mean:  ', round(rng.choice(rts, size=(10000, len(rts))).mean(axis=1).std(), 1), 'ms')
print('formula SE of the mean:    ', round(rts.std(ddof=1) / np.sqrt(len(rts)), 1), 'ms')
```

Output:

```text
median RT: 553.0 ms
bootstrap SE of the median: 46.5 ms
bootstrap SE of the mean:   32.0 ms
formula SE of the mean:     32.6 ms
```

For the mean, the bootstrap and the formula agree (32.0 against 32.6 ms). For the median there is no simple formula, but the bootstrap does not care. In these data the median is less precise than the mean; with data containing a few extreme values it is often the other way round.

Efron later refined the bootstrap confidence interval. The **percentile interval** you use in the tutorial is the simplest. His **BCa** ("bias-corrected and accelerated") interval, published in 1987, adjusts the percentiles for bias and skew, and it is what `scipy.stats.bootstrap()` uses by default. Tim Hesterberg's article for statistics teachers (see Further reading) shows that the percentile interval tends to be too narrow in small samples, which is one reason to prefer BCa there, and why the optional last question of the in-class exercise is worth trying.

## 3. Monte Carlo noise, and why we add 1

Resampling answers are themselves random. Run a permutation test twice with different seeds and you get two slightly different *p*-values. This **Monte Carlo noise** shrinks as you use more shuffles, as the next example shows: the same test, on the same data, repeated 30 times at three different numbers of shuffles.

**Example 4: how many shuffles is enough?**

```python
import numpy as np

rng = np.random.default_rng(3)
x = rng.normal(0.5, 1, 20)          # made-up group A
y = rng.normal(0.0, 1, 20)          # made-up group B
pooled, obs = np.concatenate([x, y]), x.mean() - y.mean()

for n_perm in [100, 1000, 10000]:
    ps = []
    for rep in range(30):                                   # repeat the whole test 30 times
        sh = rng.permuted(np.tile(pooled, (n_perm, 1)), axis=1)
        null = sh[:, :20].mean(axis=1) - sh[:, 20:].mean(axis=1)
        ps.append((np.sum(np.abs(null) >= abs(obs)) + 1) / (n_perm + 1))
    print(f'{n_perm:6d} shuffles: p ranges from {min(ps):.4f} to {max(ps):.4f}')
```

Output:

```text
   100 shuffles: p ranges from 0.2871 to 0.4752
  1000 shuffles: p ranges from 0.3836 to 0.4466
 10000 shuffles: p ranges from 0.4009 to 0.4216
```

With 100 shuffles, the *p*-value of the same data ranged from about 0.29 to 0.48; with 10,000 it was stable to about the second decimal place. A few thousand shuffles are usually enough for a *p*-value near 0.05; more are needed to pin down very small *p*-values. Always report the number of shuffles and the seed.

The tutorial computes the *p*-value as (count + 1) / (shuffles + 1). Belinda Phipson and Gordon Smyth explained the reason in a 2010 paper titled "Permutation p-values should never be zero": the observed data are themselves one of the possible arrangements, and leaving them out makes the test raise false alarms too often when the number of shuffles is small. You can check this claim by simulation, as in Tutorial 11: create thousands of data sets in which the null hypothesis is **true**, and count how often each version of the test says "significant at 0.05". A good test should do so at most 5% of the time.

**Example 5: the +1 correction keeps the false-alarm rate honest.** We use only 20 shuffles per test, far too few for real work, to make the difference easy to see.

```python
import numpy as np

rng = np.random.default_rng(5)
n_sims, n_perm = 4000, 20
false_alarms_plus1 = 0
false_alarms_plain = 0
for s in range(n_sims):
    x, y = rng.normal(0, 1, 10), rng.normal(0, 1, 10)   # the null is TRUE: same population
    obs = x.mean() - y.mean()
    sh = rng.permuted(np.tile(np.concatenate([x, y]), (n_perm, 1)), axis=1)
    count = np.sum(np.abs(sh[:, :10].mean(1) - sh[:, 10:].mean(1)) >= abs(obs))
    false_alarms_plus1 += (count + 1) / (n_perm + 1) <= 0.05
    false_alarms_plain += count / n_perm <= 0.05
print('false-alarm rate with the +1 correction:', false_alarms_plus1 / n_sims)
print('false-alarm rate without it:            ', false_alarms_plain / n_sims)
```

Output:

```text
false-alarm rate with the +1 correction: 0.0435
false-alarm rate without it:             0.09325
```

With the +1 correction the test raises a false alarm in about 4% of the null data sets, below the promised 5%. Without it, the rate is about 9%, almost double. With 10,000 shuffles the two versions give nearly the same *p*-value, but the corrected one is never wrong in this way, and it never reports an impossible *p* = 0.

## 4. The replication crisis, and why effect sizes and intervals matter

For most of the 20th century, psychology papers reported results mainly as "significant" or "not significant". Critics warned early on that this was not enough. In 1962 the psychologist **Jacob Cohen** reviewed a year of studies in the *Journal of Abnormal and Social Psychology* and found that, for effects of medium size, the typical study had less than a 50% chance of detecting them: the studies were too small. Cohen spent much of his career promoting **statistical power** and **effect sizes**. His book *Statistical Power Analysis for the Behavioral Sciences* (second edition 1988) introduced the *d* you use in the tutorial and the rough labels 0.2, 0.5 and 0.8 for small, medium and large, which he described as a fallback for when nothing better is known. His 1994 article "The earth is round (*p* < .05)" is a famous, funny and sharp critique of significance testing.

In 1999, a Task Force on Statistical Inference of the American Psychological Association, led by Leland Wilkinson, published guidelines asking researchers to always report effect sizes and to use confidence intervals. The APA *Publication Manual*, which sets the style of most psychology journals, now asks for effect sizes and confidence intervals as well.

Around 2011 the problem became impossible to ignore. Several events shook the field, including a paper in a leading journal that claimed evidence for precognition, and an article by Joseph Simmons, Leif Nelson and Uri Simonsohn, "False-positive psychology", which showed how common flexible analysis choices can make almost any result "significant". In 2015 the **Open Science Collaboration**, a group of about 270 researchers, published an attempt to replicate 100 studies from three psychology journals. Almost all of the original studies had reported significant results; only about a third of the replications did, and the replication effects were on average about half the size of the original ones. In 2016 the American Statistical Association published a statement on *p*-values that says, among other things, that a *p*-value does not measure the size of an effect or the importance of a result.

Why do *p*-values alone mislead? One reason is that they vary enormously from one replication to the next, even when nothing about the true effect changes. The psychologist Geoff Cumming calls this the "dance of the *p*-values".

**Example 6: twelve identical studies, twelve very different *p*-values.** Each study has 20 people per group and the same true effect, *d* = 0.5, a typical size in psychology.

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(2016)
ps = []
for study in range(12):                           # 12 replications of the SAME study
    a = rng.normal(0.5, 1, 20)                    # true effect: d = 0.5, 20 people per group
    b = rng.normal(0.0, 1, 20)
    ps.append(stats.ttest_ind(a, b).pvalue)
print([f'{p:.4f}' for p in ps])
print('significant at .05 in', np.sum(np.array(ps) < 0.05), 'of 12 studies')
```

Output:

```text
['0.1281', '0.0058', '0.1599', '0.0002', '0.7395', '0.9502', '0.0002', '0.3136', '0.0593', '0.1124', '0.0156', '0.9536']
significant at .05 in 4 of 12 studies
```

The same study, with the same true effect, gave *p*-values from 0.0002 to 0.95, and was "significant" only 4 times out of 12. A reader who saw only one of these *p*-values would learn very little. A confidence interval for the effect size shows the uncertainty directly: for each of these studies it would be wide, telling the reader honestly that 20 people per group cannot pin down a medium effect.

Effect sizes also let you compare and combine studies, which is the basis of **meta-analysis**. If a paper reports only a *t* statistic and the group sizes, you can still recover Cohen's *d*, because for two independent groups $d = t\sqrt{1/n_1 + 1/n_2}$:

**Example 7: Cohen's *d* from a *t*-test.**

```python
import numpy as np
from scipy import stats

rng = np.random.default_rng(7)
x, y = rng.normal(11, 2, 30), rng.normal(10, 2, 25)
nx, ny = len(x), len(y)
s_pooled = np.sqrt(((nx - 1) * x.var(ddof=1) + (ny - 1) * y.var(ddof=1)) / (nx + ny - 2))
d = (x.mean() - y.mean()) / s_pooled
t = stats.ttest_ind(x, y).statistic
print('d from the definition:   ', round(d, 4))
print('d from t * sqrt(1/nx + 1/ny):', round(t * np.sqrt(1 / nx + 1 / ny), 4))
```

Output:

```text
d from the definition:    0.1983
d from t * sqrt(1/nx + 1/ny): 0.1983
```

## 5. The tools

All of today's methods need only two NumPy tools you already know from Tutorial 11, plus one new one:

- `rng.choice(a, size, replace=True)` draws with replacement: the **bootstrap**. Giving `size` two numbers, `(n_boot, n)`, makes all resamples at once, one per row.
- `rng.permutation(a)` returns a shuffled copy of a 1-D array: one **permutation** for a test. To shuffle every row of a 2-D array independently, use `rng.permuted(a, axis=1)`.
- `rng.choice([-1, 1], size=...)` draws random signs for a **sign-flip** test.

**SciPy**, the scientific library built on NumPy, collects these methods in `scipy.stats`: `ttest_ind()` and `ttest_rel()` for the classic *t*-tests, `permutation_test()` for permutation and sign-flip tests, and `bootstrap()` for bootstrap confidence intervals. In SciPy versions before 1.15, the seed argument of the last two was called `random_state` rather than `rng`.

## Getting ready for the in-class exercise

The in-class exercise asks you to bootstrap a confidence interval for a median, run a permutation test between two groups and draw its null distribution, compute Cohen's *d* with a bootstrap confidence interval, run a sign-flip test on paired data, and write up your results. Here are the techniques, shown on different data: the penguin measurements in `data/penguins.csv`, which you know from earlier tutorials, and a tiny made-up data set.

**A bootstrap CI for a median.** Pull the column out as a NumPy array (dropping missing values), resample rows of a 2-D array, and take the median of each row with `axis=1`:

```python
import numpy as np
import pandas as pd

penguins = pd.read_csv('data/penguins.csv')
gentoo_mass = penguins.loc[penguins['species'] == 'Gentoo', 'body_mass_g'].dropna().to_numpy()

rng = np.random.default_rng(11)
boot = np.median(rng.choice(gentoo_mass, size=(10000, len(gentoo_mass)), replace=True), axis=1)
print('n =', len(gentoo_mass), ' median =', np.median(gentoo_mass), 'g')
print('95% CI:', np.percentile(boot, [2.5, 97.5]))
```

Output:

```text
n = 123  median = 5000.0 g
95% CI: [4900. 5200.]
```

Notice that the interval is not symmetric around the median (100 g below, 200 g above), and that its ends are round numbers: with many tied values, bootstrap medians can only take a few values. Both are normal.

**A permutation test between two groups.** Here we ask whether Adelie and Chinstrap penguins differ in bill depth:

```python
import numpy as np
import pandas as pd

penguins = pd.read_csv('data/penguins.csv')
adelie = penguins.loc[penguins['species'] == 'Adelie', 'bill_depth_mm'].dropna().to_numpy()
chinstrap = penguins.loc[penguins['species'] == 'Chinstrap', 'bill_depth_mm'].dropna().to_numpy()

observed = adelie.mean() - chinstrap.mean()
pooled = np.concatenate([adelie, chinstrap])
rng = np.random.default_rng(12)
shuffled = rng.permuted(np.tile(pooled, (10000, 1)), axis=1)
null = shuffled[:, :len(adelie)].mean(axis=1) - shuffled[:, len(adelie):].mean(axis=1)
p = (np.sum(np.abs(null) >= np.abs(observed)) + 1) / (10000 + 1)
print('difference in bill depth (Adelie - Chinstrap):', round(observed, 3), 'mm')
print('two-sided p =', round(p, 4))
```

Output:

```text
difference in bill depth (Adelie - Chinstrap): -0.074 mm
two-sided p = 0.6689
```

A *p*-value of 0.67 means that differences at least this large are very common when the labels are shuffled. That is **not** evidence that the two species have the same bill depth: it means these data cannot detect a difference, if there is one. To say how large a difference could still be hiding, report a confidence interval for it.

**A figure of a null distribution.** Make the figure and axes first with `plt.subplots()`, draw on the axes, and keep the figure in a name so it can be checked. This example uses a made-up stand-in for a null distribution, so we can focus on the plotting:

```python
import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(15)
null = rng.normal(0, 1, 10000)     # stand-in for a null distribution
observed = 1.8

fig, ax = plt.subplots()
ax.hist(null, bins=50, color='lightgray')
ax.axvline(observed, color='red', label='observed')
ax.axvline(-observed, color='red', linestyle=':', label='as extreme, other side')
ax.set_xlabel('statistic under the null hypothesis (units)')
ax.set_title('Null distribution')
ax.legend()
print(len(fig.axes), 'axes;', 'x label:', ax.get_xlabel())
```

Output:

```text
1 axes; x label: statistic under the null hypothesis (units)
```

Label the x-axis with what is plotted and its units, and add a legend so a reader knows what each line means.

**Cohen's *d* with a bootstrap CI.** Resample **each group separately**, keeping its size, because that is how the data were collected:

```python
import numpy as np
import pandas as pd

penguins = pd.read_csv('data/penguins.csv')
gentoo = penguins[penguins['species'] == 'Gentoo']
males = gentoo.loc[gentoo['sex'] == 'Male', 'flipper_length_mm'].to_numpy()
females = gentoo.loc[gentoo['sex'] == 'Female', 'flipper_length_mm'].to_numpy()

def pooled_sd(x, y):
    nx, ny = len(x), len(y)
    return np.sqrt(((nx - 1) * np.var(x, ddof=1) + (ny - 1) * np.var(y, ddof=1)) / (nx + ny - 2))

d = (males.mean() - females.mean()) / pooled_sd(males, females)

rng = np.random.default_rng(13)
boot_d = np.zeros(5000)
for i in range(5000):
    bm = rng.choice(males, size=len(males))       # resample each group separately
    bf = rng.choice(females, size=len(females))
    boot_d[i] = (bm.mean() - bf.mean()) / pooled_sd(bm, bf)
print('n males =', len(males), ' n females =', len(females))
print("Cohen's d =", round(d, 2), ' 95% CI =', np.round(np.percentile(boot_d, [2.5, 97.5]), 2))
```

Output:

```text
n males = 61  n females = 58
Cohen's d = 1.81  95% CI = [1.42 2.3 ]
```

A *d* of 1.81 is huge by Cohen's labels: male Gentoo penguins have much longer flippers than females, by almost two pooled standard deviations. With about 60 birds per group the interval is still fairly wide, but every value in it is large.

**A sign-flip test for paired data.** Compute one difference per participant, then flip signs at random:

```python
import numpy as np

# made-up scores of 8 students on two quizzes, before and after a review session
before = np.array([6, 7, 5, 8, 6, 7, 4, 6])
after = np.array([7, 7, 6, 9, 5, 8, 6, 7])
gains = after - before
print('gains:', gains, ' mean gain:', gains.mean())

rng = np.random.default_rng(14)
signs = rng.choice([-1, 1], size=(10000, len(gains)))
null = (signs * gains).mean(axis=1)
p = (np.sum(np.abs(null) >= abs(gains.mean())) + 1) / (10000 + 1)
print('sign-flip two-sided p =', round(p, 4))
print('distinct sign patterns possible:', 2 ** len(gains))
```

Output:

```text
gains: [ 1  0  1  1 -1  1  2  1]  mean gain: 0.75
sign-flip two-sided p = 0.1151
distinct sign patterns possible: 256
```

With 8 people there are only 256 possible sign patterns, so 10,000 random flips repeat many patterns; that is fine. A participant whose difference is 0 contributes nothing either way. Here the result is uncertain: most students improved, but with only 8 people, chance cannot be ruled out.

**Writing it up.** A good results sentence names the effect in its units, gives the effect size with its CI, and gives the *p*-value with the test used, for example: "Male Gentoo penguins had longer flippers than females (Cohen's *d* = 1.81, 95% CI [1.42, 2.30]; permutation test, *p* < .001)." When the CI is wide and includes zero, say that the data are **inconclusive**, not that there is no effect.

**Common mistakes to avoid.** Creating the generator with a different seed than the question asks for, or creating it in a different cell from the one that uses it; using `replace=False` in a bootstrap; resampling the two groups together when the bootstrap should resample each group separately; subtracting in the opposite order from the one asked for (which flips the sign of a difference or of *d*); forgetting `np.abs()` on one side of a two-sided comparison; and reporting a count of shuffles instead of a proportion.

## Key ideas

- Fisher's tea-tasting experiment (1935) introduced the logic of the permutation test: random assignment makes every relabelling of the data equally likely under the null hypothesis. Pitman (1937) developed the theory; computers made it practical.
- Efron's bootstrap (1979) estimates the precision of almost any statistic by resampling the data with replacement. BCa intervals (1987) refine the simple percentile interval.
- Resampling answers have Monte Carlo noise: use thousands of resamples, report the seed, and add 1 to the count and to the number of shuffles.
- Cohen showed in 1962 that many psychology studies were too small; the replication crisis of the 2010s showed the cost. Report effect sizes with confidence intervals, not *p*-values alone.

## Further reading

- Fisher, R. A. (1935). *The Design of Experiments*. Oliver and Boyd. Chapter 2 is the tea-tasting experiment.
- Efron, B. (1979). Bootstrap methods: another look at the jackknife. *The Annals of Statistics*, 7(1), 1–26. https://doi.org/10.1214/aos/1176344552
- Efron, B., & Tibshirani, R. J. (1993). *An Introduction to the Bootstrap*. Chapman & Hall.
- Hesterberg, T. C. (2015). What teachers should know about the bootstrap: resampling in the undergraduate statistics curriculum. *The American Statistician*, 69(4), 371–386.
- Phipson, B., & Smyth, G. K. (2010). Permutation p-values should never be zero: calculating exact p-values when permutations are randomly drawn. *Statistical Applications in Genetics and Molecular Biology*, 9(1), Article 39.
- Cohen, J. (1988). *Statistical Power Analysis for the Behavioral Sciences* (2nd ed.). Lawrence Erlbaum Associates.
- Cohen, J. (1994). The earth is round (p < .05). *American Psychologist*, 49(12), 997–1003. https://doi.org/10.1037/0003-066X.49.12.997
- Wilkinson, L., & the Task Force on Statistical Inference (1999). Statistical methods in psychology journals: guidelines and explanations. *American Psychologist*, 54(8), 594–604. https://doi.org/10.1037/0003-066X.54.8.594
- Open Science Collaboration (2015). Estimating the reproducibility of psychological science. *Science*, 349(6251), aac4716. https://doi.org/10.1126/science.aac4716
- Wasserstein, R. L., & Lazar, N. A. (2016). The ASA statement on p-values: context, process, and purpose. *The American Statistician*, 70(2), 129–133. https://doi.org/10.1080/00031305.2016.1154108
- Cumming, G. (2014). The new statistics: why and how. *Psychological Science*, 25(1), 7–29. https://doi.org/10.1177/0956797613504966
- SciPy documentation for `scipy.stats.permutation_test` and `scipy.stats.bootstrap`: https://docs.scipy.org/doc/scipy/reference/stats.html
