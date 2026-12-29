*Reading for Tutorial 22: Neural networks III, autoencoders (optional self-study: this tutorial is not covered in class). Optional: this reading is not required, but it will help you understand the material and prepare for the practice exercise.*

# Neural Networks III: Autoencoders, Compression and Hidden Variables

In [Tutorial 22](../tu22_Autoencoders_PreClass.ipynb) you train a network whose only job is to **copy** its input: a damaged drawing goes in, and the same drawing should come out. The catch is that the information must squeeze through a narrow middle, a **bottleneck** of just two numbers. To copy well through such a small opening, the network has to discover what really matters about the pictures. This reading explains where that idea came from, how it connects to ideas psychologists have used for over a century, how it relates to principal component analysis, and how to prepare for the practice exercise.

**How to use this reading.** It takes about 25 minutes to read, a bit longer if you run the examples. Every code example uses only NumPy and was run before it was printed here, so the output you see is the output you will get. Many examples use small made-up questionnaire data, because the ideas of this tutorial (hidden variables, compression, unusual responses) are ones psychologists meet every day. Nothing here is graded.

## 1. Learning without a teacher

The networks of Tutorials 17 and 18 learned with a teacher: each example came with a label (yellow or blue, cat or dog), and the network learned to predict it. This is **supervised learning**. An autoencoder needs no labels. The input itself is the target, so the network can learn from any collection of data. This is a kind of **unsupervised learning**, like the clustering and dimensionality reduction of Tutorial 16. Because there is so much more unlabelled data than labelled data in the world, learning without labels has become one of the main ideas of modern AI.

An autoencoder has three parts:

- the **encoder**, which turns the input $x$ (say, 400 pixels) into a short **code** $z$ (say, 2 numbers);
- the **bottleneck**, the narrow layer that holds the code (the code is also called the **latent** representation, from the Latin for "hidden");
- the **decoder**, which turns the code back into a full-size **reconstruction** $\hat{x}$.

Training adjusts the weights of both halves to make the **reconstruction error** small, usually the mean squared difference $\frac{1}{n}\sum_i (\hat{x}_i - x_i)^2$ over all pixels. Backpropagation and gradient descent work exactly as in Tutorial 17; only the loss is different.

## 2. Why can a picture be squeezed at all?

A picture of 20 × 20 pixels is a list of 400 numbers. If you chose those 400 numbers at random, you would get noise, never a cat. Real pictures are extremely special: they occupy a tiny, structured corner of the space of all possible pictures. Neighbouring pixels tend to have similar values, edges continue, and in the tutorial's data, every picture is really one of three animals at some level of darkness. That structure is what makes compression possible.

The mathematics of compression was founded by **Claude Shannon** in *A mathematical theory of communication* (1948). Shannon measured information in **bits**: the number of yes/no questions needed, on average, to pin down a message. The more predictable a message is, the fewer bits it carries, and the more it can be compressed. For a sequence of independent symbols with probabilities $p_i$, the average is the **entropy**, $H = -\sum_i p_i \log_2 p_i$ bits per symbol.

**Example 1: how many bits does a symbol really carry?** For pixels that are ink with probability $p$ and paper otherwise, the entropy tells us how many bits per pixel a perfect compressor would need.

```python
import numpy as np

def entropy_bits(p):
    probs = np.array([p, 1 - p])
    probs = probs[probs > 0]
    return -np.sum(probs * np.log2(probs))

for p in [0.5, 0.2, 0.05, 0.01]:
    H = entropy_bits(p)
    print(f'ink probability {p:4}: {H:.3f} bits per pixel -> 400 pixels need about {400 * H:5.0f} bits')
```

Output:

```text
ink probability  0.5: 1.000 bits per pixel -> 400 pixels need about   400 bits
ink probability  0.2: 0.722 bits per pixel -> 400 pixels need about   289 bits
ink probability 0.05: 0.286 bits per pixel -> 400 pixels need about   115 bits
ink probability 0.01: 0.081 bits per pixel -> 400 pixels need about    32 bits
```

A random 50/50 pixel cannot be compressed at all: it needs one full bit. A mostly-blank drawing needs far fewer. And entropy counts pixels as if they were independent; real pixels are also predictable from their neighbours, which squeezes them further. Later, **Jorma Rissanen's** *minimum description length* principle (1978) turned this into a rule for science: the best explanation of the data is the one that lets you describe the data most compactly. An autoencoder is a machine for finding such a compact description.

## 3. Psychology's first autoencoder: latent variables

Psychologists have been building "autoencoders" by hand for more than a century. In 1904 **Charles Spearman** noticed that children's scores on different school subjects were all positively correlated (the "positive manifold") and proposed that a single hidden variable, *general intelligence* or *g*, explained much of them. This is the start of **factor analysis**: many observed variables (test items) are explained by a few **latent variables** (factors). Louis Thurstone extended it to several factors in the 1930s, and personality psychology later used it to arrive at a handful of broad traits from hundreds of adjectives.

The analogy is direct. The latent factor is the code. The **loadings**, which say how strongly each test depends on each factor, are the decoder: given a person's factor scores, they predict all the test scores. The two-number code of the tutorial plays the same role as two factors: 400 pixels explained by two hidden numbers.

**Example 2: one hidden factor makes every correlation positive.** We simulate 1,000 children whose scores on five tests all depend on one hidden ability, each with its own loading, plus independent noise. Nobody told the tests to correlate, yet all ten correlations come out positive, the pattern Spearman saw.

```python
import numpy as np

rng = np.random.default_rng(1)
g = rng.normal(size=1000)                          # the hidden ability
loadings = np.array([0.8, 0.7, 0.6, 0.5, 0.4])     # how much each test depends on it
scores = g[:, None] * loadings + rng.normal(size=(1000, 5)) * np.sqrt(1 - loadings ** 2)

R = np.corrcoef(scores, rowvar=False)
print(R.round(2))
print('smallest correlation:', R[np.triu_indices(5, 1)].min().round(2))
print('predicted from loadings (0.5 x 0.4):', 0.5 * 0.4)
```

Output:

```text
[[1.   0.55 0.47 0.36 0.31]
 [0.55 1.   0.39 0.33 0.3 ]
 [0.47 0.39 1.   0.31 0.21]
 [0.36 0.33 0.31 1.   0.18]
 [0.31 0.3  0.21 0.18 1.  ]]
smallest correlation: 0.18
predicted from loadings (0.5 x 0.4): 0.2
```

Each correlation is close to the product of the two tests' loadings, which is what a one-factor model predicts. The single number $g$ is an encoding of each child; the loadings decode it back into five scores.

## 4. PCA: the best linear autoencoder

**Principal component analysis** (PCA), which you met in Tutorial 16, was introduced by **Karl Pearson** in 1901 as the problem of finding "lines and planes of closest fit" to a cloud of points, and developed further by **Harold Hotelling** in 1933. In autoencoder language, PCA with $k$ components is a **linear** encoder and decoder:

- encode: project the centred data onto the first $k$ principal directions, $z = (x - \bar{x})\, V_k^\top$;
- decode: go back along the same directions, $\hat{x} = z\, V_k + \bar{x}$.

In 1936 Carl Eckart and Gale Young proved that, for a given $k$, no other $k$-dimensional linear projection gives a smaller squared reconstruction error. PCA is the **best possible linear autoencoder**.

**Example 3: a questionnaire squeezed through k numbers.** Six questionnaire items are generated from two hidden traits plus noise. PCA compresses each person's six answers into $k$ numbers and rebuilds them. Going from one number to two cuts the error sharply (from about 0.36 to 0.06), and a third number adds little, because there were really only two hidden traits: what is left is mostly the noise.

```python
import numpy as np

rng = np.random.default_rng(0)
n = 500
traits = rng.normal(size=(n, 2))                  # two hidden traits per person
loadings = np.array([[0.9, 0.8, 0.7, 0.0, 0.1, 0.0],
                     [0.0, 0.1, 0.0, 0.9, 0.8, 0.7]])
items = traits @ loadings + 0.3 * rng.normal(size=(n, 6))

centered = items - items.mean(axis=0)
U, S, Vt = np.linalg.svd(centered, full_matrices=False)
for k in [1, 2, 3, 6]:
    code = centered @ Vt[:k].T          # encoder: 6 numbers -> k numbers
    rebuilt = code @ Vt[:k]             # decoder: k numbers -> 6 numbers
    print(f'k = {k}: mean squared reconstruction error = {np.mean((rebuilt - centered) ** 2):.3f}')
print('noise variance per item:', 0.3 ** 2)
```

Output:

```text
k = 1: mean squared reconstruction error = 0.362
k = 2: mean squared reconstruction error = 0.060
k = 3: mean squared reconstruction error = 0.044
k = 6: mean squared reconstruction error = 0.000
noise variance per item: 0.09
```

With all six components the copy is perfect, but then nothing has been compressed. The interesting setting is the smallest $k$ that still rebuilds well: here, 2.

## 5. A short history of the autoencoder

- **1986.** In the work that made backpropagation famous, **Rumelhart, Hinton and Williams** trained a network to pass 8 patterns through only 3 hidden units and reproduce them at the output, the "encoder problem". The network invented its own compact code, close to a 3-bit binary code.
- **1987.** **Garrison Cottrell, Paul Munro and David Zipser** used the same idea to compress photographs.
- **1989.** **Pierre Baldi and Kurt Hornik** proved that an autoencoder with only linear units, trained to minimise squared error, learns the same subspace as PCA. Nonlinear units (like the ReLU folds) are what let a deeper autoencoder do better than PCA.
- **2006.** **Geoffrey Hinton and Ruslan Salakhutdinov** showed in *Science* that deep autoencoders draw much clearer two-dimensional maps of images and documents than PCA. Training such deep networks was hard at the time, and they started the weights with a layer-by-layer "pretraining" trick.
- **2008.** **Pascal Vincent** and colleagues introduced **denoising autoencoders**, trained to rebuild clean inputs from corrupted ones.
- **2013.** **Diederik Kingma and Max Welling** introduced the **variational autoencoder**, whose decoder is a generator of new pictures (section 10).
- **2022.** The image generator **Stable Diffusion** (Rombach and colleagues) runs its diffusion process (Tutorial 24) in the code space of an autoencoder, which makes it much cheaper to train and run.

**Example 4: Rumelhart's encoder problem.** Eight patterns, each a single 1 among eight 0s, must pass through 3 sigmoid units and come out unchanged. Three numbers are just enough: three yes/no answers can tell 8 patterns apart ($2^3 = 8$). The network below starts from random weights and learns with backpropagation, exactly as in Tutorial 17, only now the target is the input itself.

```python
import numpy as np

rng = np.random.default_rng(0)
X = np.eye(8)                                   # 8 patterns, each with a single 1
sig = lambda z: 1 / (1 + np.exp(-z))
W1 = rng.normal(0, 0.5, (8, 3)); b1 = np.zeros(3)
W2 = rng.normal(0, 0.5, (3, 8)); b2 = np.zeros(8)

for step in range(20001):
    H = sig(X @ W1 + b1)                        # encoder: 8 -> 3
    R = sig(H @ W2 + b2)                        # decoder: 3 -> 8
    E = (R - X) / len(X)                        # cross-entropy error at the output
    dH = (E @ W2.T) * H * (1 - H)               # chain rule back through the code
    W2 -= 2.0 * H.T @ E;  b2 -= 2.0 * E.sum(0)
    W1 -= 2.0 * X.T @ dH; b1 -= 2.0 * dH.sum(0)
    if step in (0, 2000, 20000):
        print(f'step {step:5d}: patterns copied correctly: {np.sum(R.argmax(1) == np.arange(8))} of 8')
print('the 3-number code of each pattern:')
print(H.round(1))
```

Output:

```text
step     0: patterns copied correctly: 1 of 8
step  2000: patterns copied correctly: 8 of 8
step 20000: patterns copied correctly: 8 of 8
the 3-number code of each pattern:
[[1.  0.2 0. ]
 [0.9 0.  1. ]
 [0.7 1.  0. ]
 [0.  0.1 1. ]
 [0.  0.6 0. ]
 [0.2 0.  0. ]
 [0.  1.  1. ]
 [1.  1.  1. ]]
```

The network copies all eight patterns after a couple of thousand steps. Look at the codes: most of the numbers are close to 0 or 1, so the network has invented something like a 3-bit binary code on its own, though it also uses a few in-between values (a sigmoid unit is not limited to two states). Every pattern gets a different code; nobody told the network what code to use.

**Example 5: why the bottleneck matters.** If the middle layer is as wide as the input, a network can just copy, and it learns nothing about the structure. Here the "decoder" undoes the "encoder" exactly with a square matrix and its inverse, for random numbers that have no structure at all:

```python
import numpy as np

rng = np.random.default_rng(3)
noise = rng.uniform(size=(4, 5))          # 4 random "pictures" of 5 pixels
E = rng.normal(size=(5, 5))               # a code as wide as the input
rebuilt = (noise @ E) @ np.linalg.inv(E)
print('perfect copy of pure noise?', np.allclose(rebuilt, noise))
```

Output:

```text
perfect copy of pure noise? True
```

A perfect copy of noise teaches nothing. The bottleneck forces a choice about what to keep, and the training data decide that choice.

**Example 6: a linear autoencoder trained by gradient descent finds PCA's answer.** Baldi and Hornik's result, checked numerically. We train a tiny linear autoencoder (6 → 2 → 6, no activation functions) on the questionnaire data of Example 3, with plain gradient descent, and compare it with PCA. The reconstruction errors match. The weights themselves are not the principal directions, but they span the **same plane**: we check this by comparing the projections onto the two planes.

```python
import numpy as np

rng = np.random.default_rng(0)
traits = rng.normal(size=(500, 2))
loadings = np.array([[0.9, 0.8, 0.7, 0.0, 0.1, 0.0],
                     [0.0, 0.1, 0.0, 0.9, 0.8, 0.7]])
items = traits @ loadings + 0.3 * rng.normal(size=(500, 6))
Xc = items - items.mean(axis=0)

# PCA with 2 components
Vt = np.linalg.svd(Xc, full_matrices=False)[2][:2]
err_pca = np.mean((Xc @ Vt.T @ Vt - Xc) ** 2)

# linear autoencoder: encoder E (6 x 2), decoder D (2 x 6)
E = rng.normal(0, 0.1, size=(6, 2)); D = rng.normal(0, 0.1, size=(2, 6))
lr = 0.05
for step in range(3001):
    Z = Xc @ E                         # encode
    R = Z @ D                          # decode
    G = 2 * (R - Xc) / Xc.size         # derivative of the mean squared error
    grad_D = Z.T @ G                   # chain rule, as in Tutorial 17
    grad_E = Xc.T @ (G @ D.T)
    D -= lr * grad_D; E -= lr * grad_E
    if step in (0, 100, 1000, 3000):
        print(f'step {step:4d}: autoencoder error {np.mean((R - Xc) ** 2):.4f}')
print(f'PCA error              {err_pca:.4f}')

P_pca = Vt.T @ Vt                                  # projection onto PCA's plane
Q, _ = np.linalg.qr(D.T)                           # an orthonormal basis of the decoder's plane
P_ae = Q @ Q.T
print('same plane?', np.allclose(P_pca, P_ae, atol=1e-3))
```

Output:

```text
step    0: autoencoder error 0.7173
step  100: autoencoder error 0.3622
step 1000: autoencoder error 0.0603
step 3000: autoencoder error 0.0602
PCA error              0.0602
same plane? True
```

So for linear networks, gradient descent rediscovers a method from 1901. The reason to use a neural network is what happens when you add the folds.

## 6. Why nonlinear folds help

PCA can only squeeze data onto a **flat** plane (or line). Real data often lie on a **curved** surface. Picture a set of drawings of a clock hand pointing in different directions: there is just one hidden number (the angle), but as pixels, the drawings trace out a closed curve, not a straight line. A linear code cannot follow a curve; a nonlinear encoder and decoder can.

**Example 7: points on a circle.** 200 points lie on a circle of radius 1 (with a little noise). There is really only **one** hidden number, the angle. PCA with one component squashes the circle onto a line and loses half of it. A nonlinear code of one number, the angle computed with `np.arctan2`, rebuilds every point almost perfectly. An autoencoder with ReLU folds can learn an encoder and decoder like this from the data.

```python
import numpy as np

rng = np.random.default_rng(2)
angle = rng.uniform(0, 2 * np.pi, 200)
X = np.column_stack([np.cos(angle), np.sin(angle)]) + rng.normal(0, 0.03, (200, 2))
Xc = X - X.mean(axis=0)

# linear code of 1 number: PCA
v = np.linalg.svd(Xc, full_matrices=False)[2][:1]
err_pca = np.mean((Xc @ v.T @ v - Xc) ** 2)

# nonlinear code of 1 number: the angle
z = np.arctan2(X[:, 1], X[:, 0])                     # encoder
rebuilt = np.column_stack([np.cos(z), np.sin(z)])    # decoder
err_angle = np.mean((rebuilt - X) ** 2)

print(f'PCA, 1 number      : error {err_pca:.4f}')
print(f'angle, 1 number    : error {err_angle:.4f}')
print(f'noise variance     : {0.03 ** 2:.4f}')
```

Output:

```text
PCA, 1 number      : error 0.2366
angle, 1 number    : error 0.0005
noise variance     : 0.0009
```

The angle code's error is about the size of the noise; PCA's is hundreds of times larger. Methods for such curved data, called **manifold learning**, include Isomap and locally linear embedding (both published in *Science* in 2000) and t-SNE (van der Maaten and Hinton, 2008), which you may meet in papers that map brain or single-cell data in two dimensions. A deep autoencoder is a neural-network way to do the same job.

## 7. Training faster: the Adam optimiser

The tutorial trains its autoencoder with **Adam** (Kingma & Ba, 2015), the optimiser introduced in Tutorial 17, rather than plain gradient descent. As a reminder, Adam makes two changes. **Momentum**, an idea going back to Boris Polyak in 1964, keeps a running average of recent gradients, so steps that keep pointing the same way build up speed and zig-zags cancel out. And Adam gives **every weight its own step size**, scaled by a running average of the size of that weight's recent gradients, so weights with tiny gradients still move. Adam is now the default optimiser of deep learning.

**Example 8: a long, narrow valley.** The loss $L = 0.5\,(w_1^2 + 100\, w_2^2)$ is a valley 100 times more sharply curved in one direction than in the other, a common situation in real networks. Plain gradient descent must use a small step to avoid bouncing across the steep direction, and then crawls along the gentle one. Adam's per-weight step sizes fix this.

```python
import numpy as np

def grad(w):
    return np.array([1.0, 100.0]) * w        # gradient of 0.5 * (w1**2 + 100 * w2**2)

def plain(lr=0.019, steps=200):
    w = np.array([5.0, 1.0])
    for _ in range(steps):
        w = w - lr * grad(w)
    return w

def adam(lr=0.1, steps=200, b1=0.9, b2=0.999, eps=1e-8):
    w = np.array([5.0, 1.0]); m = np.zeros(2); s = np.zeros(2)
    for t in range(1, steps + 1):
        g = grad(w)
        m = b1 * m + (1 - b1) * g            # momentum: running average of gradients
        s = b2 * s + (1 - b2) * g ** 2       # running average of squared gradients
        m_hat, s_hat = m / (1 - b1 ** t), s / (1 - b2 ** t)
        w = w - lr * m_hat / (np.sqrt(s_hat) + eps)
    return w

print('start            : [5. 1.]   (best is [0, 0])')
print('plain, 200 steps :', plain().round(4))
print('Adam,  200 steps :', adam().round(4) + 0.0)
print('plain, lr = 0.021:', plain(lr=0.021).astype(int), '  (a slightly bigger step blows up)')
```

Output:

```text
start            : [5. 1.]   (best is [0, 0])
plain, 200 steps : [0.1078 0.    ]
Adam,  200 steps : [-0.0001  0.    ]
plain, lr = 0.021: [        0 189905276]   (a slightly bigger step blows up)
```

The steep direction limits plain gradient descent to a step below 0.02: after 200 such steps it is still on its way down the gentle direction (0.108), and a step only slightly larger makes it explode along the steep one. Adam, with a separate step size for each weight, reaches the bottom in both directions. In a network with thousands of weights, each with its own steepness, this difference adds up.

## 8. The code space: a map of the data

Because similar inputs must be rebuilt from similar codes, an autoencoder tends to place similar inputs **near each other** in its code space. With two code numbers you can draw every input as a point on a flat map, as in section 4 of the tutorial. Nobody gave the network the labels, yet the cats, dogs and birds end up in different regions: the code has discovered the categories.

The **decoder** can also be used on its own. Feed it any point of the map, including points where there was no training picture, and it draws the picture that "belongs" there. Walking along a line in code space and decoding each step shows what each direction of the code controls.

**Example 9: walking along each code number.** Using PCA on the questionnaire data of Example 3 as our (linear) autoencoder, we decode three values of the first code number (low, middle, high) with the second held at 0, and then the other way round. Watch which items change.

```python
import numpy as np

rng = np.random.default_rng(0)
traits = rng.normal(size=(500, 2))
loadings = np.array([[0.9, 0.8, 0.7, 0.0, 0.1, 0.0],
                     [0.0, 0.1, 0.0, 0.9, 0.8, 0.7]])
items = traits @ loadings + 0.3 * rng.normal(size=(500, 6))
mean = items.mean(axis=0)
Vt = np.linalg.svd(items - mean, full_matrices=False)[2][:2]

print('code         item1  item2  item3  item4  item5  item6')
for which in [0, 1]:
    for value in [-2, 0, 2]:
        code = np.zeros(2); code[which] = value      # walk along one code number
        decoded = code @ Vt + mean
        print(f'z{which + 1} = {value:2d}   ', '  '.join(f'{v:5.2f}' for v in decoded))
```

Output:

```text
code         item1  item2  item3  item4  item5  item6
z1 = -2     0.83   0.79   0.62   0.86   0.88   0.65
z1 =  0    -0.07  -0.08  -0.08   0.00  -0.01  -0.02
z1 =  2    -0.97  -0.94  -0.77  -0.85  -0.90  -0.68
z2 = -2     0.84   0.65   0.69  -0.95  -0.77  -0.77
z2 =  0    -0.07  -0.08  -0.08   0.00  -0.01  -0.02
z2 =  2    -0.98  -0.81  -0.85   0.96   0.74   0.74
```

Along the first code number all six items rise or fall **together**: it encodes a person's overall level, much like a general factor. Along the second, items 1 to 3 move one way and items 4 to 6 the other: it encodes which of the two traits is stronger. The code has found the structure of the questionnaire without being told which items belong together. Two cautions: the sign of a code direction is arbitrary (another run could flip "low" and "high"), and the code directions need not line up one-to-one with the traits that generated the data, just as factor analysts often rotate their factors to make them easier to name. In the exercise you will take a similar walk with a network's decoder and drawings instead of numbers.

## 9. Denoising: learning what data usually look like

A **denoising autoencoder** (Vincent and colleagues, 2008) is given a **damaged** input and trained to produce the **clean** original. To do that, it must learn what clean data usually look like and pull each damaged input back toward that. Even a plain bottleneck does some denoising: noise spreads in all directions, while the code keeps only the few directions the data really vary in, so most of the noise is thrown away.

**Example 10: cleaning noisy curves with a bottleneck.** We make 300 smooth "response curves" of 50 time points (think of average brain responses that differ in the size of two components) and add strong noise. Then we fit a 2-number PCA code to the noisy training curves and squeeze 100 **new** noisy curves through it.

```python
import numpy as np

rng = np.random.default_rng(5)
t = np.linspace(0, 1, 50)
bump1 = np.exp(-((t - 0.3) / 0.08) ** 2)              # an early component
bump2 = -np.exp(-((t - 0.6) / 0.12) ** 2)             # a later, negative component

def make_curves(n):
    amps = rng.normal(1, 0.4, size=(n, 2))           # each curve has its own two sizes
    return amps[:, :1] * bump1 + amps[:, 1:] * bump2

clean_train, clean_test = make_curves(300), make_curves(100)
noisy_train = clean_train + rng.normal(0, 0.3, clean_train.shape)
noisy_test = clean_test + rng.normal(0, 0.3, clean_test.shape)

mean = noisy_train.mean(axis=0)
Vt = np.linalg.svd(noisy_train - mean, full_matrices=False)[2][:2]
restored = (noisy_test - mean) @ Vt.T @ Vt + mean    # squeeze through 2 numbers

print(f'error of the noisy curves   : {np.mean((noisy_test - clean_test) ** 2):.4f}')
print(f'error after the bottleneck  : {np.mean((restored - clean_test) ** 2):.4f}')
```

Output:

```text
error of the noisy curves   : 0.0903
error after the bottleneck  : 0.0045
```

The bottleneck removes almost all of the noise from curves it has never seen, because 48 of the 50 directions it throws away contained only noise. A trained denoising autoencoder with nonlinear folds can do the same for pictures, where clean data do not lie on a flat plane. Note the order of the pair: the **input** is damaged, the **target** is clean.

## 10. Variational autoencoders: from copying to generating

The decoder of an ordinary autoencoder can draw a picture for any code, but codes far from the training data tend to give nonsense, because the network never learned what lives there. The **variational autoencoder** (VAE) of Kingma and Welling (2013) fixes this. Its encoder does not output one code but a small cloud: a mean $\mu$ and a spread $\sigma$ for each code number. During training a code is drawn at random from that cloud, $z = \mu + \sigma \cdot \varepsilon$ with $\varepsilon$ from a standard normal distribution (the "reparameterisation trick", which lets backpropagation pass through the random draw). A second term in the loss, the **KL divergence**, pulls every cloud toward a standard normal distribution. The result is a code space with no holes: any code drawn from a standard normal decodes into a plausible picture. The decoder has become a **generator**.

**Example 11: the two ingredients of a VAE.** First, drawing codes from a cloud with the reparameterisation trick; then the KL penalty for a few clouds, which is 0 only for the standard normal ($\mu = 0$, $\sigma = 1$).

```python
import numpy as np

rng = np.random.default_rng(0)
mu, sigma = 1.5, 0.2
eps = rng.normal(size=10000)
z = mu + sigma * eps                         # reparameterisation: randomness enters through eps
print(f'codes drawn: mean {z.mean():.3f}, spread {z.std():.3f}')

def kl_to_standard_normal(mu, sigma):
    return 0.5 * (mu ** 2 + sigma ** 2 - 1 - np.log(sigma ** 2))

for mu, sigma in [(0, 1), (1.5, 1), (0, 0.2), (1.5, 0.2)]:
    print(f'cloud mu={mu:3}, sigma={sigma:3}: KL penalty {kl_to_standard_normal(mu, sigma):.3f}')
```

Output:

```text
codes drawn: mean 1.501, spread 0.200
cloud mu=  0, sigma=  1: KL penalty 0.000
cloud mu=1.5, sigma=  1: KL penalty 1.125
cloud mu=  0, sigma=0.2: KL penalty 1.129
cloud mu=1.5, sigma=0.2: KL penalty 2.254
```

The penalty grows when a cloud moves away from the centre or shrinks to a point, so the encoder cannot simply give every picture its own private, tiny spot. The reconstruction error pulls the other way, asking for codes precise enough to rebuild each picture. Balancing the two is what makes a VAE's code space smooth.

## 11. Spotting the unusual: anomaly detection

An autoencoder rebuilds well only the kind of input it was trained on. An input unlike any training example is rebuilt badly, so a large reconstruction error is an **alarm**. To turn it into a decision you need a **threshold**: a common choice is a high percentile of the errors on the training data (for example the 99th), so that only about 1% of ordinary inputs raise the alarm.

**Example 12: catching careless respondents.** Careless respondents answer questionnaire items at random, which breaks the pattern linking items of the same trait. We fit a 2-number PCA code on 500 ordinary respondents, set the threshold at the 99th percentile of their errors, and test it on 200 new ordinary respondents and 20 careless ones.

```python
import numpy as np

rng = np.random.default_rng(0)
loadings = np.array([[0.9, 0.8, 0.7, 0.0, 0.1, 0.0],
                     [0.0, 0.1, 0.0, 0.9, 0.8, 0.7]])
def respondents(n):
    return rng.normal(size=(n, 2)) @ loadings + 0.3 * rng.normal(size=(n, 6))

train = respondents(500)
mean = train.mean(axis=0)
Vt = np.linalg.svd(train - mean, full_matrices=False)[2][:2]
def error(A):
    C = A - mean
    return np.mean((C @ Vt.T @ Vt - C) ** 2, axis=1)    # one error per person

threshold = np.percentile(error(train), 99)
new_ordinary = respondents(200)
careless = rng.normal(0, 1.2, size=(20, 6))             # random answers, no pattern

print(f'threshold (99th percentile of training errors): {threshold:.3f}')
print(f'ordinary respondents flagged: {np.mean(error(new_ordinary) > threshold):.2f}')
print(f'careless respondents flagged: {np.mean(error(careless) > threshold):.2f}')
```

Output:

```text
threshold (99th percentile of training errors): 0.189
ordinary respondents flagged: 0.01
careless respondents flagged: 0.90
```

Most careless respondents are flagged (18 of 20), and only about 1% of ordinary ones, as designed. The two careless respondents who were missed happened, by chance, to give answers that fit the pattern. Notice what the alarm measures: not whether a person's answers are extreme, but whether they **fit the pattern** the model learned. A person who is very high on both traits is rebuilt well; a person whose answers contradict each other is not. The same logic is used to flag unusual brain scans, faulty sensor recordings or fraudulent transactions.

## 12. Links to psychology and neuroscience

- **Efficient coding.** In 1954 Fred Attneave pointed out that visual images are highly redundant, and in 1961 **Horace Barlow** proposed that a goal of the early visual system is to **reduce redundancy**: to recode the input so that it is carried by fewer, more independent signals. This is the autoencoder's idea, stated for the brain. In 1996 **Bruno Olshausen and David Field** showed in *Nature* that if you ask a model to rebuild patches of natural photographs from a code in which only a few units are active at a time (a **sparse code**), the units develop oriented, localised receptive fields much like the simple cells of Tutorial 18. Efficient coding offers a reason *why* the visual cortex looks the way it does.
- **Latent variables.** Factor analysis (section 3) and structural equation models are the psychologist's linear autoencoders. Deep autoencoders and VAEs are now used in the same spirit, to find a few hidden dimensions behind brain recordings or behaviour, with the caution that their codes are harder to interpret than factor loadings.
- **Multidimensional scaling.** **Roger Shepard** (1962) turned judgements of similarity into maps where similar items lie close together, much like the code space of the tutorial, where similar drawings land near each other.
- **Novelty and surprise.** The reconstruction error flags unusual inputs. Psychologists know a similar effect as the *orienting response* (Sokolov, 1963): we react to stimuli that do not match what the nervous system expects, and the response fades as a repeated stimulus becomes expected.
- **Predictive coding.** Rao and Ballard (1999) proposed a model of the visual cortex in which higher areas predict the activity of lower areas and only the **prediction errors** are passed upward. This is close in spirit to an autoencoder whose reconstruction error is the signal that matters.
- **Memory as reconstruction.** Since Frederic Bartlett's *Remembering* (1932), psychologists have described memory as reconstructive: we store a compressed gist and rebuild the details, often filling them in with what is typical. An autoencoder's blurry, typical-looking reconstructions are a striking analogy.

## 13. Limitations

- **What is kept depends on the loss.** The squared error cares about big blocks of pixels, not about small details that may matter to people, so reconstructions are often blurry. Two pictures that look very different to us can be close in pixel error, and vice versa.
- **The code is not automatically meaningful.** Unlike a factor analysis with a few named factors, the code numbers of a deep autoencoder can mix several properties together, and a different random start can give a different (rotated or bent) map. Interpreting them takes care.
- **Anomaly detection has blind spots.** "Unusual" only means unlike the training data. If the training data contain errors or unusual cases, the model learns to rebuild them too; and a new kind of input that happens to be easy to rebuild (a blank picture, for example) may not raise the alarm.
- **Data and bias.** An autoencoder trained on one population learns what is "normal" for that population. Used on another group, it may flag ordinary members of that group as anomalies, which is a real risk if such a system is used to screen people.

## 14. The tools

You build the encoder and decoder from NumPy matrix products, ReLUs and a sigmoid, and train them with backpropagation and Adam. In PyTorch (the optional section 10 of the tutorial) the same hourglass is a small `nn.Module`, the loss is `nn.BCEWithLogitsLoss` (the target is the input itself), and `torch.optim.Adam` replaces the hand-written Adam update. PCA, which the tutorial compares with the autoencoder, is available in scikit-learn (Tutorial 16) and can also be computed with NumPy's singular value decomposition, `np.linalg.svd`, as in the examples above.

## Getting ready for the practice exercise

**Adding noise and clipping.** To damage data on purpose, add random numbers from `rng.normal(0, spread, shape)`. Pixel values must stay between 0 and 1, and `np.clip(A, low, high)` sets everything below `low` to `low` and everything above `high` to `high`:

```python
import numpy as np

rng = np.random.default_rng(9)
clean = np.array([0.0, 0.2, 0.5, 0.9, 1.0])
noisy = clean + rng.normal(0, 0.3, clean.shape)
print('noisy  :', noisy.round(2))
print('clipped:', np.clip(noisy, 0, 1).round(2))
```

Output:

```text
noisy  : [-0.24  0.27  0.    1.1   1.34]
clipped: [0.   0.27 0.   1.   1.  ]
```

For a denoising autoencoder, the **input** is the damaged version and the **target** is the clean one (section 9). Keep the two straight: training with the noisy pictures as both input and target just teaches the network to copy the noise. Each call to `rng.normal` continues the generator's stream of random numbers, so the order of your calls matters if you want results others can reproduce.

**Following shapes through the network.** When a computation goes wrong, print `.shape` after every step. A single item of 6 numbers passing through a 6 → 4 → 1 encoder looks like this (random weights, shapes only):

```python
import numpy as np

rng = np.random.default_rng(0)
x = rng.uniform(size=6)
W1, b1 = rng.normal(size=(6, 4)), np.zeros(4)
W2, b2 = rng.normal(size=(4, 1)), np.zeros(1)

H1 = np.maximum(0, x @ W1 + b1); print('H1', H1.shape, ' neurons off:', np.sum(H1 == 0))
z = H1 @ W2 + b2;                print('z ', z.shape)
print('as a table of one row:', x[None, :].shape)
```

Output:

```text
H1 (4,)  neurons off: 3
z  (1,)
as a table of one row: (1, 6)
```

`np.sum(H1 == 0)` counts the neurons that are off, because each `True` counts as 1. A network stored as a list of arrays can be unpacked into names in one line, `W1, b1, W2, b2 = net`. To check that two computations agree, use `np.allclose(a, b)` rather than `==`: tiny rounding differences in the last decimal places are normal.

**Measuring the error.** The reconstruction error is the mean of the squared differences, `np.mean((r - x) ** 2)`. Its square root is roughly the typical error of one pixel on the 0-to-1 scale.

**Showing one number per item.** With a one-number code, every item becomes a single value. A **strip plot** shows them on one axis, with a separate row per group and a little random vertical jitter so the dots don't sit on top of each other. Here the "codes" are made-up scores for three groups:

```python
import numpy as np

rng = np.random.default_rng(4)
group = np.repeat([0, 1, 2], 4)                      # 4 items in each of 3 groups
code = rng.normal(loc=group * 1.5, scale=0.6)        # one number per item
row = group + 0.1 * rng.normal(size=len(group))      # the y position: group plus jitter
for g, c, r in zip(group, code.round(2), row.round(2)):
    print(f'group {g}: code {c:5.2f} -> drawn at height {r:5.2f}')
# plt.scatter(code, row) would draw three horizontal bands of points
```

Output:

```text
group 0: code -0.39 -> drawn at height  0.03
group 0: code -0.10 -> drawn at height  0.05
group 0: code  1.00 -> drawn at height -0.15
group 0: code  0.40 -> drawn at height  0.23
group 1: code  0.52 -> drawn at height  0.81
group 1: code  1.50 -> drawn at height  1.11
group 1: code  1.13 -> drawn at height  0.97
group 1: code  1.59 -> drawn at height  0.91
group 2: code  2.04 -> drawn at height  1.93
group 2: code  3.15 -> drawn at height  1.93
group 2: code  3.14 -> drawn at height  2.04
group 2: code  3.95 -> drawn at height  1.99
```

To see what a decoder does along that one number, feed it evenly spaced values from the smallest to the largest code with `np.linspace(lo, hi, 10)`, reshaped to a column with `[:, None]` (Example 9 takes the same kind of walk).

**Drawing pixel art.** A picture can be typed as rows of `#` (ink) and `.` (paper), turned into 0s and 1s, and padded with a border of zeros using `np.pad`. Here is a small 4 × 4 example:

```python
import numpy as np

art = '''
#..#
.##.
.##.
#..#
'''
pic = np.array([[ch == '#' for ch in row] for row in art.strip().splitlines()], dtype=float)
padded = np.pad(pic, 1)
print(padded)
print('shape', padded.shape, '-> as one row of', padded.reshape(1, -1).shape[1], 'pixels')
```

Output:

```text
[[0. 0. 0. 0. 0. 0.]
 [0. 1. 0. 0. 1. 0.]
 [0. 0. 1. 1. 0. 0.]
 [0. 0. 1. 1. 0. 0.]
 [0. 1. 0. 0. 1. 0.]
 [0. 0. 0. 0. 0. 0.]]
shape (6, 6) -> as one row of 36 pixels
```

All rows of your drawing must have the same number of characters, or NumPy cannot make a grid. When you compare the reconstruction errors of different inputs, think back to Example 12: an input is flagged not for being "different" in some everyday sense, but for not fitting the patterns the model learned.

**Counting what it costs to send data.** When you compare "sending every value" with "sending the codes plus the decoder", count both sides honestly: the codes for every item **and** every weight and bias the receiver needs to decode them. Count the weights of each layer as (inputs × outputs) plus one bias per output, and check with `.size`. As a different example, sending 50 songs of 1,000 numbers each takes 50,000 numbers; sending 50 codes of 10 numbers plus a decoder of 12,000 weights takes 12,500. The saving depends strongly on how many items share the same decoder.

**Explaining in your own words.** Say what goes in, what comes out, why the narrow middle forces the network to learn something useful, and what number it tries to make small during training.

## Key ideas

- An autoencoder learns to copy its input through a narrow bottleneck; it needs no labels.
- Real data are compressible because they are highly structured (Shannon, 1948).
- Latent variables are an old idea in psychology: Spearman's *g* (1904) is a one-number code, factor loadings are a decoder.
- PCA is the best linear autoencoder (Pearson, 1901; Eckart & Young, 1936), and a linear autoencoder trained by gradient descent learns the same subspace (Baldi & Hornik, 1989); nonlinear folds let deep autoencoders follow curved data (Hinton & Salakhutdinov, 2006).
- Adam speeds up training with momentum and a step size for every weight.
- Denoising autoencoders learn what clean data look like; variational autoencoders turn the decoder into a generator.
- A large reconstruction error flags inputs that do not fit the learned pattern (anomaly detection), with a threshold chosen from the training errors.
- Efficient coding, predictive coding and reconstructive memory link autoencoders to the brain and the mind.

## Further reading

- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press. Chapter 14 is about autoencoders. https://www.deeplearningbook.org/
- Hinton, G. E., & Salakhutdinov, R. R. (2006). Reducing the dimensionality of data with neural networks. *Science*, 313, 504–507. https://doi.org/10.1126/science.1127647
- Baldi, P., & Hornik, K. (1989). Neural networks and principal component analysis: learning from examples without local minima. *Neural Networks*, 2, 53–58.
- Vincent, P., Larochelle, H., Bengio, Y., & Manzagol, P.-A. (2008). Extracting and composing robust features with denoising autoencoders. *Proceedings of ICML*.
- Kingma, D. P., & Welling, M. (2013). Auto-encoding variational Bayes. https://arxiv.org/abs/1312.6114
- Kingma, D. P., & Ba, J. (2015). Adam: a method for stochastic optimization. https://arxiv.org/abs/1412.6980
- Olshausen, B. A., & Field, D. J. (1996). Emergence of simple-cell receptive field properties by learning a sparse code for natural images. *Nature*, 381, 607–609. https://doi.org/10.1038/381607a0
- Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal*, 27, 379–423.
- Spearman, C. (1904). "General intelligence," objectively determined and measured. *American Journal of Psychology*, 15, 201–292.
- Pearson, K. (1901). On lines and planes of closest fit to systems of points in space. *Philosophical Magazine*, 2, 559–572.
