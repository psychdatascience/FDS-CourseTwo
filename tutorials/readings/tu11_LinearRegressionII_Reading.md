# Linear Regression II: background reading

*Reading for Tutorial 11: Linear Regression II. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

## Why read this?

In the last tutorial you fitted lines with NumPy and saw that "best" means "smallest sum of squared errors". In this tutorial you fit the same kind of model with **scikit-learn**, measure how good a fit is with numbers such as $R^2$, and move from one predictor to many (**multiple linear regression**). In the in-class exercise you will also use **correlations** to decide which predictors matter. This reading tells the story of where regression and correlation came from, explains what the quality-of-fit numbers mean, introduces scikit-learn and the California housing data, and gives you worked examples on other data.

## Where the word "regression" comes from

The method of least squares, as you read last time, was published by Legendre in 1805 and by Gauss in 1809 to fit orbits of planets and comets. The *word* "regression" came later, from the study of heredity.

**Francis Galton**, a Victorian scientist and a cousin of Charles Darwin, collected the heights of parents and their adult children. In an 1886 paper he reported that children of very tall parents tended to be tall, but on average *less* extreme than their parents, and children of very short parents tended to be short, but less extreme too. He called this "regression towards mediocrity"; today we call it **regression to the mean**. The line he drew through the cloud of points to describe the relationship became the "regression line", and the name stuck to the whole method, even though most regressions today have nothing to do with heredity.

Galton also introduced the idea of measuring how closely two variables "co-relate". His colleague **Karl Pearson** gave it the precise mathematical form in the 1890s that we still use: the **Pearson correlation coefficient**, written $r$. Pearson's student **George Udny Yule** extended regression to several predictors at once around the same time, the beginning of multiple regression.

It is worth knowing that Galton, Pearson and their colleague R. A. Fisher were also leading advocates of **eugenics**, a movement that used statistics to promote ranking and controlling human "fitness", with harmful consequences. In 2020 University College London, where Galton and Pearson worked, removed their names from buildings and lecture theatres. The mathematics they developed is sound and is used everywhere; their history is a reminder that data analysis is never automatically neutral and that how we use it matters.

Regression to the mean is also a trap that researchers still fall into. If you select people because they scored unusually high or low (for example, the most anxious patients in a clinic), their next measurement will tend to be closer to average **even if nothing was done to them**. A study without a control group can mistake this for a treatment effect.

## Correlation: one number for a relationship

The correlation coefficient $r$ is a number between −1 and +1 that says how well a **straight line** describes the relationship between two variables:

- $r = +1$: all points lie exactly on a rising line;
- $r = -1$: all points lie exactly on a falling line;
- $r = 0$: no *linear* relationship (there could still be a curved one).

The **sign** tells the direction and the **size** (the absolute value $|r|$) tells the strength. A correlation of −0.6 is a *stronger* relationship than one of +0.3. Two classic warnings: correlation does not imply causation (ice cream sales and drownings both rise in summer), and a single outlier can create or destroy a correlation.

```python
import numpy as np

rng = np.random.default_rng(0)
x = rng.normal(0, 1, 200)
print("rising line + noise :", round(np.corrcoef(x, 2 * x + rng.normal(0, 1, 200))[0, 1], 2))
print("falling line + noise:", round(np.corrcoef(x, -2 * x + rng.normal(0, 1, 200))[0, 1], 2))
print("no relationship     :", round(np.corrcoef(x, rng.normal(0, 1, 200))[0, 1], 2))
print("perfect U shape     :", round(np.corrcoef(x, x ** 2)[0, 1], 2))
```

The last line is a useful surprise: $y = x^2$ is perfectly predictable from $x$, yet $r$ is close to zero, because the relationship is not a straight line.

## How good is a fit? MAE, MSE, RMSE and $R^2$

Once a model makes predictions, several numbers summarize how close they are to the data:

- **MAE**, the mean absolute error: the average size of the errors, in the units of the data.
- **MSE**, the mean squared error: the average squared error (the SSE divided by the number of points).
- **RMSE**, the square root of the MSE: back in the units of the data, but more sensitive to large errors than the MAE.
- **$R^2$**, the *coefficient of determination*: $R^2 = 1 - \frac{RSS}{TSS}$, where RSS is the sum of squared errors of the model and TSS the sum of squared differences between the data and their mean. In words, it is the **proportion of the variance** of the outcome that the model explains. $R^2 = 0$ means the model does no better than predicting the mean every time; $R^2 = 1$ means perfect predictions.

For a straight line with **one** predictor, fitted by least squares, there is a neat link between the two ideas: $R^2 = r^2$. A correlation of 0.5 means the line explains 25% of the variance.

## Meet scikit-learn

**scikit-learn** is the most widely used machine learning library for Python. It began in 2007 as a Google Summer of Code project by David Cournapeau, and a team at INRIA, the French national research institute for computer science, made the first public release in 2010 and described it in a 2011 paper led by Fabian Pedregosa. It is built on NumPy and SciPy and is developed by volunteers around the world. Its great strength is a **consistent interface**: almost every model, from linear regression to support vector machines, is used with the same three steps.

1. **Create** the model: `model = LinearRegression()`.
2. **Fit** it to data: `model.fit(X, y)`. `X` must be **two-dimensional** (rows are observations, columns are features), and `y` one-dimensional.
3. **Predict**: `y_pred = model.predict(X)`.

After fitting, `model.coef_` holds one slope per feature and `model.intercept_` the intercept. The metrics live in `sklearn.metrics`: `mean_absolute_error`, `mean_squared_error` and `r2_score`, each called with the **true values first**, then the predictions.

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error

rng = np.random.default_rng(1)
study_hours = rng.uniform(0, 20, 100)
exam_score = 55 + 1.8 * study_hours + rng.normal(0, 8, 100)

X = study_hours.reshape(-1, 1)        # 2D: 100 rows, 1 column
model = LinearRegression().fit(X, exam_score)
pred = model.predict(X)

print("slope:", round(model.coef_[0], 2), " intercept:", round(model.intercept_, 2))
print("np.polyfit gives:", np.round(np.polyfit(study_hours, exam_score, 1), 2))
print("R^2:", round(r2_score(exam_score, pred), 3), " MAE:", round(mean_absolute_error(exam_score, pred), 2))
```

NumPy and scikit-learn find the same line, because both minimize the same sum of squared errors.

## Multiple regression

With several predictors, the model becomes $\hat{y} = b_0 + b_1 x_1 + b_2 x_2 + \dots$. Each slope now means "how much the prediction changes when this feature goes up by one unit, **holding the other features constant**". This is why multiple regression is so useful in psychology: it lets you ask whether sleep still predicts mood once exercise is taken into account. In scikit-learn nothing changes except that `X` has more columns.

## The California housing data

The tutorial uses a classic data set that ships with scikit-learn. It comes from the 1990 US census and was published by the statisticians R. Kelley Pace and Ronald Barry in 1997. Each row is one **block group** (a small neighborhood), with eight features such as the median income (`MedInc`, in tens of thousands of dollars), the median house age, the average number of rooms and the location, and the target is the median house value in hundreds of thousands of dollars. It is not psychology data, but it is large, clean and real, which makes it ideal for practicing.

## Getting ready for the in-class exercise

The in-class exercise asks you to compute the correlation of each feature with the target, pick features based on those correlations, fit models with one, all, and all-but-one features, and compare their $R^2$. Here are the techniques on a different, made-up data set about student well-being.

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 300
wellbeing = pd.DataFrame({
    'sleep_hours': rng.normal(7, 1, n),
    'exercise_min': rng.normal(30, 15, n),
    'screen_hours': rng.normal(5, 2, n),
    'shoe_size': rng.normal(40, 3, n),
})
mood = (2 * wellbeing['sleep_hours'] + 0.05 * wellbeing['exercise_min']
        - 0.8 * wellbeing['screen_hours'] + rng.normal(0, 1.5, n))

# Correlation of every column with the target, as a Series labeled by column name
r = wellbeing.corrwith(mood)
print(r.round(3))
print("sorted by strength:")
print(r.abs().sort_values(ascending=False).round(3))
print("strongest:", r.abs().idxmax(), " weakest:", r.abs().idxmin())
```

Three things to notice. First, `corrwith()` gives one $r$ per column in one line (`df.corr()` gives the full table between all pairs of columns, and `np.corrcoef(a, b)[0, 1]` one pair at a time). Second, to rank by **strength** you need the absolute value, `.abs()`, otherwise a strong negative correlation would look like the weakest. Third, `.idxmax()` and `.idxmin()` return the **label** of the largest or smallest value, not the value itself.

Next, build `X` in three ways. Double brackets keep a single column as a 2D table, and `.drop(columns=...)` returns a copy without the columns you name.

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

rng = np.random.default_rng(42)
n = 300
wellbeing = pd.DataFrame({
    'sleep_hours': rng.normal(7, 1, n),
    'exercise_min': rng.normal(30, 15, n),
    'screen_hours': rng.normal(5, 2, n),
    'shoe_size': rng.normal(40, 3, n),
})
mood = (2 * wellbeing['sleep_hours'] + 0.05 * wellbeing['exercise_min']
        - 0.8 * wellbeing['screen_hours'] + rng.normal(0, 1.5, n))

def fit_r2(X, y):
    model = LinearRegression().fit(X, y)
    return r2_score(y, model.predict(X))

X_one = wellbeing[['screen_hours']]              # one feature, still 2D
X_all = wellbeing                                 # every feature
X_some = wellbeing.drop(columns='exercise_min')   # all but one

print(X_one.shape, X_all.shape, X_some.shape)
print(f"R^2 one feature : {fit_r2(X_one, mood):.4f}")
print(f"R^2 all features: {fit_r2(X_all, mood):.4f}")
print(f"R^2 all but one : {fit_r2(X_some, mood):.4f}")
print("check: r squared =", round(np.corrcoef(wellbeing['screen_hours'], mood)[0, 1] ** 2, 4))
```

A small helper function such as `fit_r2()` saves you from repeating the create, fit, predict and score steps for every model. The last line checks the $R^2 = r^2$ rule for the one-feature model, a good habit whenever you fit a single predictor.

When you compare models, print $R^2$ with enough decimals (`:.4f`) to see small differences, and then translate them into words: "the screen-time model explains about 36% of the variance in mood; using all four features raises this to about 75%". Also think about *why* a feature adds little: it may be unrelated to the outcome (like shoe size here), or it may carry information that other features already provide.

**Common mistakes to avoid.**

- Leaving the target inside `X`. If you add the target as a column to compute correlations, drop it again before fitting. An $R^2$ of exactly 1.0 is the warning sign.
- Passing a single column with single brackets (`df['col']`), which gives a 1D Series; scikit-learn wants 2D `X`.
- Ranking correlations by their signed value instead of their absolute value.
- Calling `r2_score(pred, y)` instead of `r2_score(y, pred)`: the order matters for $R^2$.
- Forgetting that all these $R^2$ values are computed on the same data the model was fitted to, so they can only go up as you add features. The next tutorial shows a fairer test.

## Key ideas

- "Regression" comes from Galton's 1886 study of heights and regression to the mean; Pearson formalized the correlation coefficient in the 1890s.
- $r$ measures the strength and direction of a *linear* relationship; its absolute value gives the strength.
- $R^2$ is the proportion of variance explained; for one predictor fitted by least squares, $R^2 = r^2$.
- scikit-learn models follow the same create, fit, predict steps; `X` must be 2D.
- In multiple regression each slope describes the effect of one feature holding the others constant.

## Further reading

- scikit-learn `LinearRegression`: <https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LinearRegression.html>
- scikit-learn regression metrics: <https://scikit-learn.org/stable/modules/model_evaluation.html#regression-metrics>
- California housing data set: <https://scikit-learn.org/stable/modules/generated/sklearn.datasets.fetch_california_housing.html>
- pandas `DataFrame.corrwith`: <https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.corrwith.html>
- Regression toward the mean (Wikipedia): <https://en.wikipedia.org/wiki/Regression_toward_the_mean>
