# Machine Learning I: background reading

*Reading for Tutorial 15: Machine Learning I. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

## Why read this?

Machine learning sounds like something only tech companies do, but its central idea is one you already know from the last two tutorials: fit a model to data, then check how well it predicts. What machine learning adds is a strict rule about *how* to check, and a large toolbox of models that can find patterns too complex to write down by hand. Psychologists and neuroscientists use these tools to ask questions such as: can we tell patients from healthy controls from their brain scans? Can we tell which picture a person is looking at from their brain activity? Can we predict who will drop out of a study? This reading gives you the history of the field, the vocabulary, the logic of training and test sets, background on the k-nearest-neighbors classifier and the iris data, and worked examples for the in-class exercise.

## A short history

In 1950 the British mathematician **Alan Turing** published a paper, "Computing Machinery and Intelligence", that opens with the question "Can machines think?" and proposes what is now called the Turing test. In it he also suggested that, rather than programming an adult mind, one might build a "child machine" and *teach* it.

In 1958 the psychologist **Frank Rosenblatt**, working at the Cornell Aeronautical Laboratory, introduced the **perceptron**, a simple model of a neuron that adjusted its connection weights from examples. It is worth noting that one of the founding ideas of machine learning came from a psychologist trying to understand how brains learn. In 1959 **Arthur Samuel** at IBM described a program that learned to play checkers better than he could, and he popularized the phrase "machine learning".

Progress was uneven for decades, because computers were slow and data were scarce. From the 1990s onward, faster computers, large digital data sets and better algorithms (support vector machines, random forests, and later deep neural networks) turned machine learning into a central method in science and industry.

## The vocabulary of machine learning

- A **task** is what we want to learn. The two most common are **classification** (predict a category: survived or not, which species, which stimulus) and **regression** (predict a number: house value, reaction time). Two others you will meet later are **clustering** (find groups without being told the categories) and **dimensionality reduction** (summarize many variables with a few).
- A **model** is the recipe that turns inputs into a prediction. We do not hand the computer a finished recipe: we give it examples, and it learns the recipe from them. Linear regression, which you already know, is a model.
- **Features** (the predictors, stored in `X`) are the inputs, and the **target** (`y`) is what we want to predict. In **supervised learning** the training examples come with the right answers, the **labels**.
- **Hyperparameters** are settings you choose *before* fitting, such as the number of neighbors `k`.

Think of teaching a friend to recognize birds in your backyard. You show them photos labelled "robin" or "cardinal", and they gradually notice patterns in shape and color. That is training. Then you test them on photos they have *never* seen. If you only tested them with the same photos, you could not tell whether they learned the patterns or simply memorized the pictures.

## Training and test sets

That last point is the single most important rule in machine learning: **a model must be judged on data it has not seen**. In the optimization tutorial you saw that a flexible model can fit its own data beautifully and still predict new data badly (overfitting). So we split the data:

- the **training set** is used to fit the model;
- the **test set** is held back and used only once, at the end, to measure performance.

scikit-learn's `train_test_split()` does the split at random. Setting `random_state` to a fixed number makes the split reproducible, just like a seed in a simulation.

A single split can be lucky or unlucky. **Cross-validation** repeats the idea: it divides the data into, say, five parts ("folds"), and each fold takes a turn as the test set while the model is trained on the other four. The five scores are averaged. You do not need it for this tutorial, but you will see it in research papers.

```python
import numpy as np
from sklearn.datasets import make_classification
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import cross_val_score

X, y = make_classification(n_samples=200, n_features=2, n_informative=2,
                           n_redundant=0, random_state=0)
scores = cross_val_score(KNeighborsClassifier(n_neighbors=5), X, y, cv=5)
print("accuracy in each fold:", scores.round(2))
print("mean accuracy:", scores.mean().round(3))
```

## k-nearest neighbors

The **k-nearest-neighbors** (k-NN) classifier is one of the oldest and simplest machine learning methods. It was described by Evelyn Fix and Joseph Hodges in a 1951 report and analyzed by Thomas Cover and Peter Hart in 1967. Its logic is "you are like your neighbors": to classify a new point, find the `k` training points closest to it and let them vote.

- "Closest" usually means the ordinary straight-line (Euclidean) distance in the space of the features.
- A small `k` follows the training data closely and can be fooled by noise; a large `k` smooths over local detail. `k` is a hyperparameter.
- k-NN does almost no work when fitting (it just stores the training data) and all its work when predicting.

Because k-NN uses distances, **the units of the features matter**. If one feature ranges from 0 to 500 and another from 0 to 1, the first one dominates every distance. A common fix is to **standardize** each feature (subtract its mean and divide by its standard deviation) so that all features are on the same scale.

```python
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

rng = np.random.default_rng(3)
n = 400
group = rng.integers(0, 2, n)                           # two groups of participants
anxiety = rng.normal(10 + 6 * group, 3, n)              # informative, small range
reaction_ms = rng.normal(600, 120, n)                   # not informative, large range
X = np.column_stack([anxiety, reaction_ms])

X_tr, X_te, y_tr, y_te = train_test_split(X, group, test_size=0.25, random_state=0)
raw = KNeighborsClassifier(n_neighbors=5).fit(X_tr, y_tr).score(X_te, y_te)

scaler = StandardScaler().fit(X_tr)                     # learn mean and SD from training data only
scaled = KNeighborsClassifier(n_neighbors=5).fit(scaler.transform(X_tr), y_tr).score(scaler.transform(X_te), y_te)
print(f"accuracy without scaling: {raw:.2f}, with scaling: {scaled:.2f}")
```

Without scaling, the reaction times, measured in hundreds of milliseconds, swamp the anxiety scores, and the classifier mostly ignores the feature that actually carries the information.

## The iris data

The tutorial classifies flowers from the **iris data set**: 150 flowers of three species (*setosa*, *versicolor*, *virginica*), with four measurements each (sepal length and width, petal length and width, in centimeters). The measurements were collected by the botanist Edgar Anderson and made famous by the statistician **R. A. Fisher**, who used them in a 1936 paper to demonstrate a classification method (linear discriminant analysis). That paper appeared in the *Annals of Eugenics*, and Fisher, like Galton and Pearson, supported eugenics, which is one reason some teachers now prefer other example data sets. The data themselves are just flower measurements, small and well understood, which is why they have been a "hello world" of classification for decades.

## Meet scikit-learn again

You met scikit-learn in Linear Regression II. Its consistent interface is what makes it easy to swap models:

1. **create** a model, for example `KNeighborsClassifier(n_neighbors=3)`;
2. **fit** it on the training data, `model.fit(X_train, y_train)`;
3. **predict** the test data, `model.predict(X_test)`.

Changing to a different classifier usually means changing only the first line. The evaluation tools are in `sklearn.metrics`.

## Judging a classifier

- **Accuracy** is the proportion of test cases classified correctly.
- **Chance level** is the accuracy you would get without using the features. With three equally common classes it is about 33%. When classes are *not* equally common, a lazy "classifier" that always guesses the most common class already scores the proportion of that class, which can be well above 50%. That is the bar a real classifier has to beat. This is the **base-rate** idea that psychologists know from diagnosis: if a condition affects 5% of people, a test that always says "healthy" is 95% accurate and completely useless.
- The **confusion matrix** is a table with one row per **true** class and one column per **predicted** class. The diagonal counts the correct answers; everything off the diagonal is a mistake, and *where* it sits tells you which classes get confused.
- **Precision** for a class: of the cases *predicted* to be in that class, what proportion really were? **Recall** for a class: of the cases *really* in that class, what proportion did the classifier find? These terms come from information retrieval (finding relevant documents in a library or a search engine). `classification_report()` prints them for every class.

## Getting ready for the in-class exercise

The in-class exercise asks you to load a CSV file, organize it into `X` and `y`, split it, fit a k-NN classifier, evaluate it against chance, make a scatter plot colored by category, and compare the effect of choosing different features. Here is the full workflow on a different, made-up data set: predicting whether a participant completed a study from two questionnaire scores.

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

rng = np.random.default_rng(7)
n = 500
motivation = rng.uniform(0, 10, n)
distance_km = rng.uniform(0, 30, n)
p_complete = 1 / (1 + np.exp(-(0.6 * motivation - 0.12 * distance_km)))
df = pd.DataFrame({'motivation': motivation, 'distance_km': distance_km,
                   'completed': rng.binomial(1, p_complete)})

print(df.head())
print(df['completed'].value_counts())

X = df[['motivation', 'distance_km']]     # 2D: double brackets
y = df['completed']                       # 1D
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=1)
print("shapes:", X_train.shape, X_test.shape)

knn = KNeighborsClassifier(n_neighbors=5).fit(X_train, y_train)
y_pred = knn.predict(X_test)

print("accuracy:", round(accuracy_score(y_test, y_pred), 3))
print("always-guess-the-majority baseline:", round(y_test.value_counts(normalize=True).max(), 3))
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))
```

Read the output in order. `value_counts()` tells you whether the classes are balanced. The shapes confirm the split. The accuracy only means something next to the baseline. The confusion matrix (true classes in rows, in sorted order: 0 then 1) shows which kind of mistake is more common. The report gives precision and recall for each class.

**A scatter plot colored by category.** Looking at the data is the best way to predict how well any classifier can do: groups that sit in separate regions are easy to classify, groups that overlap are not. Here are two ways to make it; the loop gives you full control over colors and legend labels.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
df = pd.DataFrame({'motivation': rng.uniform(0, 10, 300),
                   'distance_km': rng.uniform(0, 30, 300)})
df['completed'] = (df['motivation'] - 0.2 * df['distance_km'] + rng.normal(0, 1.5, 300) > 2).astype(int)

fig, ax = plt.subplots()
for value, label in [(0, 'dropped out'), (1, 'completed')]:
    mask = df['completed'] == value
    ax.scatter(df.loc[mask, 'motivation'], df.loc[mask, 'distance_km'], alpha=0.5, label=label)
ax.set_xlabel('motivation score')
ax.set_ylabel('distance to the lab (km)')
ax.set_title('Study completion')
ax.legend()

# The same idea in one line with matplotlib's color argument:
# plt.scatter(df['motivation'], df['distance_km'], c=df['completed'], alpha=0.5)
```

**Choosing features fairly.** When you compare two sets of features, change *only* the features: keep the same split proportions, the same `random_state` and the same `k`. Otherwise you cannot tell whether a difference comes from the features or from luck. A loop over candidate feature pairs makes this easy; here it uses scikit-learn's built-in wine data set (three grape cultivars, thirteen chemical measurements).

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

wine = load_wine()
for cols in ([0, 1], [6, 9], [9, 12]):
    X = wine.data[:, cols]
    X_tr, X_te, y_tr, y_te = train_test_split(X, wine.target, test_size=0.3, random_state=42)
    acc = KNeighborsClassifier(n_neighbors=5).fit(X_tr, y_tr).score(X_te, y_te)
    names = [wine.feature_names[c] for c in cols]
    print(f"{names}: accuracy {acc:.2f}")
```

`model.score(X_test, y_test)` is a shortcut that predicts and computes accuracy in one step. Columns of a NumPy array are selected by number, `data[:, [i, j]]`; the list `feature_names` tells you which number is which.

**Common mistakes to avoid.** Fitting on the test data, or on all the data; passing the predictions first to a metric (always `accuracy_score(y_test, y_pred)`, true labels first); single brackets when selecting one column for `X`; judging accuracy without a baseline; and forgetting `random_state`, which makes your numbers change every run.

## Key ideas

- Machine learning grew from Turing's question (1950), Rosenblatt's perceptron (1958) and Samuel's learning programs (1959).
- Supervised learning fits a model on labelled training data and judges it on a held-out test set.
- k-NN classifies a point by the majority vote of its nearest training points; feature scales affect its distances.
- Always compare accuracy with a baseline: chance, or the proportion of the most common class.
- The confusion matrix, precision and recall show *which* mistakes a classifier makes.

## Further reading

- scikit-learn user guide, nearest neighbors: <https://scikit-learn.org/stable/modules/neighbors.html>
- scikit-learn `train_test_split`: <https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html>
- scikit-learn classification metrics: <https://scikit-learn.org/stable/modules/model_evaluation.html#classification-metrics>
- scikit-learn cross-validation: <https://scikit-learn.org/stable/modules/cross_validation.html>
- Iris flower data set (Wikipedia): <https://en.wikipedia.org/wiki/Iris_flower_data_set>
