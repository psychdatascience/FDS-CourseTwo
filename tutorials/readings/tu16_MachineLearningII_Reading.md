# Machine Learning II: background reading

*Reading for Tutorial 16: Machine Learning II. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

## Why read this?

In Machine Learning I you learned the workflow that every supervised machine learning project follows: split the data, fit a model on the training set, predict the test set, and evaluate. In this tutorial you use the same workflow with three new tools: **support vector machines** (SVMs), **principal component analysis** (PCA) and the **Gaussian naive Bayes** classifier. Each comes from a different tradition: SVMs from statistical learning theory, PCA from early 20th-century statistics (and psychology!), naive Bayes from 18th-century probability. This reading tells their stories, explains the intuition behind each one, and shows them on data different from the tutorial's, so that you arrive at the in-class exercise ready to compare two classifiers yourself.

## Support vector machines: drawing the widest street

Picture two kinds of marbles scattered on a table. You want to lay a ruler between them so that one kind is on each side. Many positions would work, but which is best? An SVM's answer: the one that leaves the **widest empty street** between the two groups. The edges of that street touch a few training points, the **support vectors**, and only those points determine where the boundary goes. Moving any other point a little changes nothing.

The idea has a long history. The Soviet mathematicians **Vladimir Vapnik** and **Alexey Chervonenkis** developed the theory behind it in the 1960s and 1970s, asking a deep question: when can a rule learned from a sample be trusted to work on new cases? The modern SVM came together at AT&T Bell Laboratories in the United States. In 1992 Bernhard Boser, Isabelle Guyon and Vapnik showed how to use the **kernel trick** to draw curved boundaries, and in 1995 Corinna Cortes and Vapnik introduced the **soft margin**, which lets a few training points sit on the wrong side of the street when the groups overlap. Through the late 1990s and 2000s SVMs were among the most accurate classifiers available, for problems from handwritten digits to gene expression.

Two settings in scikit-learn's `SVC` (*support vector classifier*) come straight from this history:

- `kernel` chooses the shape of the boundary: `'linear'` for a straight line (or flat plane), `'rbf'` or `'poly'` for curved ones. The kernel trick computes distances *as if* the data had been mapped into a space with more dimensions, where a flat boundary can separate groups that look tangled in the original space.
- `C` controls the soft margin. A large `C` punishes every training mistake heavily (a narrow street that tries to classify every training point correctly); a small `C` tolerates some mistakes in exchange for a wider street, which often generalizes better.

scikit-learn's `SVC` is built on **LIBSVM**, a widely used library written by Chih-Chung Chang and Chih-Jen Lin at National Taiwan University.

```python
import numpy as np
from sklearn.datasets import make_circles
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

# One group forms a ring around the other: no straight line can separate them
X, y = make_circles(n_samples=300, noise=0.1, factor=0.4, random_state=0)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.3, random_state=0)

for kernel in ['linear', 'rbf']:
    svm = SVC(kernel=kernel, C=1).fit(X_tr, y_tr)
    print(f"{kernel:6s} kernel: test accuracy {svm.score(X_te, y_te):.2f}, "
          f"{len(svm.support_vectors_)} support vectors")
```

The straight boundary does no better than guessing on rings, while the curved one separates them almost perfectly. `support_vectors_` holds the training points that define the street.

**SVMs in neuroscience.** In 2001 James Haxby and colleagues showed that the pattern of fMRI activity across a region of the temporal lobe could reveal which category of object (faces, houses, cats, chairs and others) a person was viewing. This launched **multivariate pattern analysis**, often called "brain decoding". Linear SVMs became one of the standard tools for it: the features are the activity levels of many voxels, and the classifier learns to tell the conditions apart.

## Principal component analysis: summarizing many variables with a few

Psychological and neuroscientific data often have many variables that go up and down together: forty questionnaire items, hundreds of voxels, dozens of neurons. **PCA** finds new variables, the **principal components**, that are weighted combinations of the originals. The first component points in the direction in which the data are most spread out (most variance), the second in the next most spread-out direction at right angles to the first, and so on. Keeping just the first few components often preserves most of the information in far fewer numbers. Think of photographing a car: from the side, a flat picture shows almost everything important; from directly above, much less. PCA picks the best camera angle.

**Karl Pearson**, whom you met in Linear Regression II, described the geometry of PCA in 1901, and the economist and statistician **Harold Hotelling** developed it further and named it "principal components" in 1933. Psychology was there from the start: in 1904 **Charles Spearman** noticed that children's scores on different school subjects were all positively correlated and proposed a single "general intelligence" factor, *g*, to explain this. His method, **factor analysis**, is a close relative of PCA, and it is how the "Big Five" personality traits were later identified from many descriptive words and questionnaire items.

Two practical facts about scikit-learn's `PCA`:

- It **centers** each variable (subtracts the mean) but does not divide by the standard deviation. With variables in different units, standardize first with `StandardScaler`, otherwise the variable with the largest numbers dominates.
- After fitting, `explained_variance_ratio_` gives the proportion of variance captured by each component, which is a bit like $R^2$ for each one.

```python
import numpy as np
from sklearn.datasets import load_wine
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

wine = load_wine()                                   # 178 wines, 13 chemical measurements
X_std = StandardScaler().fit_transform(wine.data)

pca = PCA(n_components=5).fit(X_std)
print("variance explained by each component:", pca.explained_variance_ratio_.round(3))
print("cumulative:", np.cumsum(pca.explained_variance_ratio_).round(3))
X_2d = PCA(n_components=2).fit_transform(X_std)
print("shape before:", wine.data.shape, " after:", X_2d.shape)
```

Thirteen measurements shrink to two components that keep more than half of the variance, enough to make a useful 2D scatter plot.

## Gaussian naive Bayes: reasoning with probabilities

**Thomas Bayes**, an English minister and mathematician, worked out a rule for updating a belief in light of new evidence. It was published in 1763, after his death, by his friend Richard Price, and the French mathematician **Pierre-Simon Laplace** developed the same idea independently and much further. Bayes' theorem says, in words: how likely a class is *given* the evidence depends on how likely the evidence is *for* that class, multiplied by how common the class is to begin with (its **prior**, the base rate you met in Machine Learning I).

A **naive Bayes** classifier applies this rule to every class and picks the most probable one. It is "naive" because it assumes that, within each class, the features are **independent** of each other, so it can simply multiply their probabilities. The assumption is rarely true (a person's height and weight are not independent), yet the classifier often works surprisingly well, and it is very fast. In the late 1990s and early 2000s naive Bayes became famous as the engine of many email **spam filters**, which learned how often words such as "free" appear in spam and in normal mail.

The **Gaussian** version assumes that each feature follows a bell curve within each class. Fitting the model means estimating, for every class and every feature, a mean and a variance. You can look at them after fitting: `theta_` holds the means and `var_` the variances. `predict_proba()` shows how confident the classifier is.

```python
import numpy as np
from sklearn.naive_bayes import GaussianNB

rng = np.random.default_rng(0)
# Reaction times (ms) in two task conditions, 100 trials each
easy = rng.normal(450, 60, 100)
hard = rng.normal(560, 80, 100)
X = np.concatenate([easy, hard]).reshape(-1, 1)
y = np.array([0] * 100 + [1] * 100)              # 0 = easy, 1 = hard

gnb = GaussianNB().fit(X, y)
print("class means:", gnb.theta_.ravel().round(1))
print("class variances:", gnb.var_.ravel().round(0))
for rt in [420, 505, 640]:
    p = gnb.predict_proba([[rt]])[0]
    print(f"RT {rt} ms -> P(easy) = {p[0]:.2f}, P(hard) = {p[1]:.2f}")
```

A reaction time near the middle of the two bell curves gets probabilities close to 50/50: the classifier is honestly unsure.

## Why overlap limits every classifier

When two groups occupy separate regions of feature space, almost any sensible classifier gets almost everything right. When they **overlap**, some points of one class sit exactly where the other class is common, and no boundary, straight or curved, can classify them all correctly. Keeping this picture in mind will help you think about the in-class questions that ask you to predict and explain how well the classifiers will do.

## Getting ready for the in-class exercise

The in-class exercise asks you to make a simulated data set, split it, fit an SVM and a Gaussian naive Bayes classifier on the *same* split, compare their confusion matrices, and explore what happens with other data sets. Here are the techniques on a different data set, the "two moons" from `make_moons()`.

**One split, two classifiers, two clearly named sets of predictions.**

```python
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import confusion_matrix

X, y = make_moons(n_samples=200, noise=0.25, random_state=1)
print("X shape:", X.shape, " y shape:", y.shape)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=1)
print("train:", X_train.shape, " test:", X_test.shape)

svm_model = SVC(kernel='linear', C=1)
svm_model.fit(X_train, y_train)
pred_svm = svm_model.predict(X_test)           # predict receives X_test only

nb_model = GaussianNB()
nb_model.fit(X_train, y_train)
pred_nb = nb_model.predict(X_test)

cm_svm = confusion_matrix(y_test, pred_svm)    # true labels first
cm_nb = confusion_matrix(y_test, pred_nb)
print("SVM:\n", cm_svm, "\nsum =", cm_svm.sum())
print("Naive Bayes:\n", cm_nb, "\nsum =", cm_nb.sum())
print("points where the two classifiers disagree:", (pred_svm != pred_nb).sum())
```

A few habits shown here are worth copying. `train_test_split()` always returns four things in the same order: training features, test features, training labels, test labels. Check the shapes: with 200 points and `test_size=0.25` you get 150 and 50. Give each classifier's predictions their own name so the second does not overwrite the first. A confusion matrix should add up to the size of the test set. And comparing the predictions directly, `pred_svm != pred_nb`, tells you whether the two classifiers make the *same* mistakes or different ones.

**Reading a 2 by 2 confusion matrix.** Rows are true classes, columns predicted classes, both in sorted order (0, then 1). Top left and bottom right are correct; top right counts class 0 mistaken for 1, bottom left class 1 mistaken for 0.

**Exploring without breaking your answers.** When you want to try other settings, make new data under *new names* in new cells, and wrap the whole pipeline in a function so that one call runs everything. That way the cells you hand in keep their original values.

```python
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import confusion_matrix

def compare_on_moons(seed):
    X_play, y_play = make_moons(n_samples=200, noise=0.25, random_state=seed)
    Xtr, Xte, ytr, yte = train_test_split(X_play, y_play, test_size=0.25, random_state=seed)
    errors = {}
    for name, model in [('SVM', SVC(kernel='linear', C=1)), ('GNB', GaussianNB())]:
        cm = confusion_matrix(yte, model.fit(Xtr, ytr).predict(Xte))
        errors[name] = int(cm[0, 1] + cm[1, 0])     # off-diagonal = mistakes
    return errors

for seed in [3, 4, 5]:
    print(seed, compare_on_moons(seed))
```

**Look before you classify.** Before fitting, plot the data colored by class (`plt.scatter(X[:, 0], X[:, 1], c=y)`) and make a guess: are the groups clearly separated or do they overlap? Then check your guess against the confusion matrices. Making a prediction first, and then testing it, is the scientific method in miniature.

**Common mistakes to avoid.** Giving `y_test` to `.predict()`; fitting the second classifier on a different split; overwriting the first set of predictions; changing the seed in the cell that your graded answers depend on; and forgetting that the confusion matrix wants the true labels first.

## Key ideas

- An SVM finds the boundary with the widest margin; only the support vectors matter. Vapnik and colleagues developed it, with kernels (1992) and soft margins (1995).
- PCA re-expresses many correlated variables as a few components that keep most of the variance; Pearson (1901) and Hotelling (1933) created it, and Spearman's factor analysis (1904) is its psychological cousin.
- Gaussian naive Bayes uses Bayes' rule with a bell curve for each feature in each class, assuming the features are independent within a class.
- Every scikit-learn classifier uses the same create, fit, predict steps, so comparing them on the same split is easy and fair.
- When classes overlap, no classifier can be perfect.

## Further reading

- scikit-learn user guide, support vector machines: <https://scikit-learn.org/stable/modules/svm.html>
- scikit-learn user guide, PCA: <https://scikit-learn.org/stable/modules/decomposition.html#pca>
- scikit-learn user guide, naive Bayes: <https://scikit-learn.org/stable/modules/naive_bayes.html>
- LIBSVM project page: <https://www.csie.ntu.edu.tw/~cjlin/libsvm/>
- Bayes' theorem (Wikipedia): <https://en.wikipedia.org/wiki/Bayes%27_theorem>
