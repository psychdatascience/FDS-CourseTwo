*Reading for Tutorial 18: Neural networks III, autoencoders. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Neural Networks III: Autoencoders, Compression and Hidden Variables

In Tutorial 18 you train a network whose only job is to **copy** its input: a damaged drawing goes in, and the same drawing should come out. The catch is that the information must squeeze through a narrow middle, a **bottleneck** of just two numbers. To copy well through such a small opening, the network has to discover what really matters about the pictures. This reading explains where that idea came from, how it connects to ideas psychologists have used for over a century, and how to prepare for the in-class exercise.

## Learning without a teacher

The networks of Tutorials 16 and 17 learned with a teacher: each example came with a label (yellow or blue, cat or dog), and the network learned to predict it. This is **supervised learning**. An autoencoder needs no labels. The input itself is the target, so the network can learn from any collection of data. This is a kind of **unsupervised learning**, like the clustering and dimensionality reduction of Tutorial 13. Because there is so much more unlabelled data than labelled data in the world, learning without labels has become one of the main ideas of modern AI.

## Why can a picture be squeezed at all?

A picture of 20 × 20 pixels is a list of 400 numbers. If you chose those 400 numbers at random, you would get noise, never a cat. Real pictures are extremely special: they occupy a tiny, structured corner of the space of all possible pictures. Neighbouring pixels tend to have similar values, edges continue, and in the tutorial's data, every picture is really one of three animals at some level of darkness. That structure is what makes compression possible.

The mathematics of compression was founded by **Claude Shannon** in *A mathematical theory of communication* (1948): the more predictable a message is, the fewer numbers you need to send it. Later, **Jorma Rissanen's** *minimum description length* principle (1978) turned this into a rule for science: the best explanation of the data is the one that lets you describe the data most compactly.

## A short history of the autoencoder

- **1986.** In the work that made backpropagation famous, **Rumelhart, Hinton and Williams** trained a network to pass 8 patterns through only 3 hidden units and reproduce them at the output, the "encoder problem". The network invented its own compact code.
- **1987.** **Garrison Cottrell, Paul Munro and David Zipser** used the same idea to compress photographs.
- **1989.** **Pierre Baldi and Kurt Hornik** proved that an autoencoder with only linear units learns the same subspace as **principal component analysis (PCA)**. The ReLU folds are what let a deeper autoencoder do better than PCA.
- **2006.** **Geoffrey Hinton and Ruslan Salakhutdinov** showed in *Science* that deep autoencoders draw much clearer two-dimensional maps of images and documents than PCA.
- **2008.** **Pascal Vincent** and colleagues introduced **denoising autoencoders**, trained to rebuild clean inputs from corrupted ones.
- **2013.** **Diederik Kingma and Max Welling** introduced the **variational autoencoder**, whose decoder is a generator of new pictures.
- **2022.** The image generator **Stable Diffusion** (Rombach and colleagues) runs its diffusion process (Tutorial 22) in the code space of an autoencoder.

The tutorial also uses the **Adam** optimiser (Kingma & Ba, 2015), which combines momentum (an idea going back to Boris Polyak in 1964) with a separate step size for every weight. Adam is now the default optimiser of deep learning.

## Links to psychology: latent variables

Psychologists have been building "autoencoders" by hand for more than a century. In 1904 **Charles Spearman** noticed that children's scores on different school subjects were all positively correlated and proposed that a single hidden variable, *general intelligence* or *g*, explained much of them. This is the start of **factor analysis**: many observed variables (test items) are explained by a few **latent variables** (factors). The two-number code of the tutorial plays the same role: 400 pixels explained by two hidden numbers.

Other links:

- **Multidimensional scaling.** **Roger Shepard** (1962) turned judgements of similarity into maps where similar items lie close together, much like the code space of the tutorial, where similar drawings land near each other.
- **Novelty and surprise.** The tutorial uses the **reconstruction error** to spot unusual pictures. Psychologists know a similar effect as the *orienting response* (Sokolov, 1963): we react to stimuli that do not match what the brain expects.
- **Predictive coding.** Some theories of perception propose that the brain constantly predicts its own input and pays most attention to the errors, an idea close in spirit to an autoencoder.

## The tools

You build the encoder and decoder from NumPy matrix products, ReLUs and a sigmoid, and train them with backpropagation and Adam. In PyTorch (section 10) the same hourglass is a small `nn.Module`, the loss is `nn.MSELoss`, and `torch.optim.Adam` replaces the hand-written Adam update. PCA, which the tutorial compares with the autoencoder, is available in scikit-learn (Tutorial 13) and can also be computed with NumPy's singular value decomposition, as in the first example below.

## More code examples

**Spearman in miniature: a linear autoencoder on questionnaire data.** Six questionnaire items are generated from two hidden traits plus noise. PCA, the best linear autoencoder, compresses each person's six answers into two numbers and rebuilds them. Two numbers are enough to rebuild the answers well, because there were really only two hidden traits.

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
for k in [1, 2, 3]:
    code = centered @ Vt[:k].T          # encoder: 6 numbers -> k numbers
    rebuilt = code @ Vt[:k]             # decoder: k numbers -> 6 numbers
    print(f'k = {k}: mean squared reconstruction error = {np.mean((rebuilt - centered) ** 2):.3f}')
```

**The reconstruction error as an alarm.** Using the two-component model of the previous example, a new person whose answers do not follow the usual pattern (high on one item of a trait, low on the others) is rebuilt badly. A large error flags an unusual response pattern, for example a careless respondent.

```python
import numpy as np

rng = np.random.default_rng(0)
traits = rng.normal(size=(500, 2))
loadings = np.array([[0.9, 0.8, 0.7, 0.0, 0.1, 0.0],
                     [0.0, 0.1, 0.0, 0.9, 0.8, 0.7]])
items = traits @ loadings + 0.3 * rng.normal(size=(500, 6))
mean = items.mean(axis=0)
Vt = np.linalg.svd(items - mean, full_matrices=False)[2][:2]

def error(x):
    c = x - mean
    return np.mean((c @ Vt.T @ Vt - c) ** 2)

typical = np.array([1.0, 0.9, 0.8, 0.0, 0.1, 0.0])
odd = np.array([2.0, -2.0, 0.0, 2.0, -2.0, 0.0])
print(f'typical person: {error(typical):.3f}')
print(f'odd pattern   : {error(odd):.3f}')
```

**Why the bottleneck matters.** If the middle layer is as wide as the input, a network can just copy, and it learns nothing about the structure. Here the "decoder" undoes the "encoder" exactly with a square matrix and its inverse, for random numbers that have no structure at all:

```python
import numpy as np

rng = np.random.default_rng(3)
noise = rng.uniform(size=(4, 5))          # 4 random "pictures" of 5 pixels
E = rng.normal(size=(5, 5))               # a code as wide as the input
rebuilt = (noise @ E) @ np.linalg.inv(E)
print('perfect copy of pure noise?', np.allclose(rebuilt, noise))
```

## Getting ready for the in-class exercise

**Adding noise and clipping.** To damage data on purpose, add random numbers from `rng.normal(0, spread, shape)`. Pixel values must stay between 0 and 1, and `np.clip(A, low, high)` sets everything below `low` to `low` and everything above `high` to `high`:

```python
import numpy as np

rng = np.random.default_rng(9)
clean = np.array([0.0, 0.2, 0.5, 0.9, 1.0])
noisy = clean + rng.normal(0, 0.3, clean.shape)
print('noisy  :', noisy.round(2))
print('clipped:', np.clip(noisy, 0, 1).round(2))
```

For a denoising autoencoder, the **input** is the damaged version and the **target** is the clean one. Keep the two straight: training with the noisy pictures as both input and target just teaches the network to copy the noise.

**Following shapes through the network.** When a computation goes wrong, print `.shape` after every step. A single picture of 6 pixels passing through a 6 → 4 → 1 encoder looks like this (random weights, shapes only):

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

`np.sum(H1 == 0)` counts the neurons that are off, because each `True` counts as 1. To check that two computations agree, use `np.allclose(a, b)` rather than `==`: tiny rounding differences in the last decimal places are normal.

**Measuring the error.** The reconstruction error is the mean of the squared differences, `np.mean((r - x) ** 2)`. Its square root is roughly the typical error of one pixel on the 0-to-1 scale.

**Showing one number per item.** With a one-number code, every picture becomes a single value. A **strip plot** shows them on one axis, with a separate row per group and a little random vertical jitter so the dots don't sit on top of each other. And to see what the decoder does along that one number, feed it evenly spaced values from the smallest to the largest code with `np.linspace(lo, hi, 10)`, reshaped to a column with `[:, None]`.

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

All rows of your drawing must have the same number of characters, or NumPy cannot make a grid.

**Counting what it costs to send data.** When you compare "sending every pixel" with "sending the codes plus the decoder", count both sides honestly: the codes for every picture **and** every weight and bias the receiver needs to decode them. As a different example, sending 50 songs of 1,000 numbers each takes 50,000 numbers; sending 50 codes of 10 numbers plus a decoder of 12,000 weights takes 12,500. The saving depends strongly on how many items share the same decoder.

**Explaining in your own words.** Say what goes in, what comes out, why the narrow middle forces the network to learn something useful, and what number it tries to make small during training.

## Key ideas

- An autoencoder learns to copy its input through a narrow bottleneck; it needs no labels.
- Real data are compressible because they are highly structured (Shannon, 1948).
- A linear autoencoder learns the same subspace as PCA (Baldi & Hornik, 1989); nonlinear folds let deep autoencoders do better (Hinton & Salakhutdinov, 2006).
- The code is a set of **latent variables**, the same idea as the factors of factor analysis (Spearman, 1904).
- A large reconstruction error flags unusual inputs (anomaly detection).
- Denoising and variational autoencoders lead directly to today's image generators.

## Further reading

- Hinton, G. E., & Salakhutdinov, R. R. (2006). Reducing the dimensionality of data with neural networks. *Science*, 313, 504–507. https://doi.org/10.1126/science.1127647
- Baldi, P., & Hornik, K. (1989). Neural networks and principal component analysis: learning from examples without local minima. *Neural Networks*, 2, 53–58.
- Vincent, P., Larochelle, H., Bengio, Y., & Manzagol, P.-A. (2008). Extracting and composing robust features with denoising autoencoders. *Proceedings of ICML*.
- Kingma, D. P., & Welling, M. (2013). Auto-encoding variational Bayes. https://arxiv.org/abs/1312.6114
- Kingma, D. P., & Ba, J. (2015). Adam: a method for stochastic optimization. https://arxiv.org/abs/1412.6980
- Spearman, C. (1904). "General intelligence," objectively determined and measured. *American Journal of Psychology*, 15, 201–292.
