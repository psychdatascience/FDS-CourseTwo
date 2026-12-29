*Reading for Tutorial 17: Neural networks I, a multilayer perceptron from scratch. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Neural Networks I: From Model Neurons to the Multilayer Perceptron

In [Tutorial 17](../tu17_NeuralNetworks_PaperSheet_PreClass.ipynb) you build a small neural network with nothing but NumPy and watch it learn to separate yellow points from blue points, like a sheet of paper folding itself around the data. This reading tells the story behind that network: where the idea of an artificial neuron came from, why psychologists played such a large part in it, and how the learning really works, one small piece of arithmetic at a time. It ends with tips for the in-class exercise.

**How to use this reading.** It takes about 25 minutes to read, a bit longer if you run the examples. Every code example below is small, uses only NumPy (one also uses SciPy) and was run before it was printed here, so the output you see is the output you will get. You can copy any example into a new notebook cell and change the numbers to see what happens: that is the best way to make the ideas your own. Nothing here is graded.

## 1. A neuron as a tiny logic machine

The story starts in 1943, when the neurophysiologist **Warren McCulloch** and the logician **Walter Pitts** published *A logical calculus of the ideas immanent in nervous activity*. They knew that a real neuron receives signals from many others, some exciting it and some inhibiting it, and that it fires an all-or-nothing spike when its input is strong enough. They boiled this down to a very simple rule: the model neuron adds up its inputs, each multiplied by a **weight**, and it "fires" (outputs 1) only if that sum reaches a **threshold**; otherwise it outputs 0.

In symbols, with inputs $x_1, \dots, x_n$, weights $w_1, \dots, w_n$ and threshold $\theta$:

$$\text{output} = \begin{cases} 1 & \text{if } w_1 x_1 + \dots + w_n x_n \ge \theta \\ 0 & \text{otherwise} \end{cases}$$

With the right weights and threshold, one such unit computes simple logical operations like AND, OR and NOT, and networks of them can compute any logical function at all. That was the startling claim of the paper: a brain-like device built from very simple parts can, in principle, compute anything a logic circuit can.

**Example 1: a McCulloch–Pitts neuron.** With weights set by hand, one threshold unit computes AND or OR; only the threshold changes between the two. A negative weight turns the unit into NOT.

```python
import numpy as np

inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
w = np.array([1, 1])

def mp_neuron(x, w, threshold):
    return int(x @ w >= threshold)

for x in inputs:
    print(x, 'AND:', mp_neuron(x, w, 2), ' OR:', mp_neuron(x, w, 1))

# NOT: one input with a negative weight, threshold 0
for x in [0, 1]:
    print('NOT', x, '=', mp_neuron(np.array([x]), np.array([-1]), 0))
```

Output:

```text
[0 0] AND: 0  OR: 0
[0 1] AND: 0  OR: 1
[1 0] AND: 0  OR: 1
[1 1] AND: 1  OR: 1
NOT 0 = 1
NOT 1 = 0
```

McCulloch and Pitts did not give their neurons a way to learn: the weights were set by hand, like the wiring of a circuit. Still, the idea that a brain-like device could be described with a few numbers and a rule was a turning point. Every neuron in Tutorial 17 is a descendant of this one: a weighted sum, followed by a simple function. The only differences are that the tutorial's neurons use a smooth or bent function (the sigmoid or the ReLU) instead of a hard threshold, and that their weights are **learned**.

## 2. Hebb: learning by changing connections

Where could learning live in such a network? In 1949 the Canadian psychologist **Donald Hebb** proposed an answer in his book *The Organization of Behavior*: when one neuron repeatedly helps to fire another, the connection between them grows stronger. Memory and learning, in this view, are stored in the **strengths of connections**, not in any single cell. The idea is often summarised (in a phrase coined later, not by Hebb himself) as "cells that fire together wire together".

Hebb's proposal gave neural-network models their central assumption: **knowledge is in the weights**. When the network of Tutorial 17 "learns" the blob, nothing is written down anywhere except the numbers in `W`, `b`, `v` and `c`. Neuroscientists later found real mechanisms of this kind, such as long-term potentiation at synapses, though real synapses are much more complicated than a single number.

## 3. Rosenblatt's perceptron: a neuron that learns

In 1958 the psychologist **Frank Rosenblatt**, working at the Cornell Aeronautical Laboratory, published *The perceptron: a probabilistic model for information storage and organization in the brain* in *Psychological Review*. His perceptron could **learn** its weights from examples, with a rule of striking simplicity:

1. Show the perceptron an example and let it answer (0 or 1).
2. If the answer is right, change nothing.
3. If it said 0 but should have said 1, **add** the input to the weights; if it said 1 but should have said 0, **subtract** it.

In one line: $w \leftarrow w + (\text{target} - \text{output}) \times x$, and the same for the bias (the threshold moved to the other side of the inequality, with its sign flipped). Rosenblatt also built the perceptron as a machine, the *Mark I Perceptron*, with a grid of 400 photocells as its "retina" and weights stored in motor-driven potentiometers, and it was proved in the early 1960s, by Rosenblatt and others, that if any set of weights can separate the examples perfectly, the rule will find one in a finite number of steps. This is the **perceptron convergence theorem**.

**Example 2: the perceptron learns AND, but never learns XOR.** We run the learning rule for up to 20 passes through the four examples and count the mistakes in each pass. For AND, the mistakes drop to zero. XOR ("one or the other, but not both") keeps making mistakes forever.

```python
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])

def train_perceptron(X, target, passes=20):
    w, b = np.zeros(2), 0.0
    history = []
    for _ in range(passes):
        mistakes = 0
        for x, t in zip(X, target):
            out = int(x @ w + b > 0)
            error = t - out                # +1, 0 or -1
            w = w + error * x
            b = b + error
            mistakes += abs(error)
        history.append(int(mistakes))
        if mistakes == 0:
            break
    return w, b, history

for name, target in [('AND', [0, 0, 0, 1]), ('XOR', [0, 1, 1, 0])]:
    w, b, history = train_perceptron(X, np.array(target))
    print(f'{name}: mistakes per pass = {history}')
    print(f'     final w = {w}, b = {b}')
```

Output:

```text
AND: mistakes per pass = [1, 3, 3, 2, 1, 0]
     final w = [2. 1.], b = -2.0
XOR: mistakes per pass = [2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4]
     final w = [-1.  0.], b = 1.0
```

For AND the perceptron is done after a handful of passes. For XOR it cycles: it fixes one example and breaks another, again and again.

## 4. Minsky and Papert: what one layer cannot do

The perceptron caused great excitement, and some very optimistic newspaper stories. In their 1969 book *Perceptrons*, **Marvin Minsky** and **Seymour Papert** of MIT analysed carefully what such machines can and cannot compute. The central limit is easy to see in a picture. A single unit fires when $w_1 x_1 + w_2 x_2 + b > 0$; the points where it switches, $w_1 x_1 + w_2 x_2 + b = 0$, form a **straight line** (a flat plane in three dimensions, a "hyperplane" in more). So a single unit can only separate two classes that lie on opposite sides of a straight line. Classes like that are called **linearly separable**.

The four XOR points are not: $(0,1)$ and $(1,0)$ must be on one side, $(0,0)$ and $(1,1)$ on the other, and they sit on the corners of a square in a crossed pattern. No straight line does it. Draw it on paper and try!

**Example 3: searching for a line that solves XOR.** Instead of a proof, a brute-force search. We try every combination of two weights and a bias on a grid from $-3$ to $3$ (about 29,000 lines) and count how many classify all four points correctly, for AND, OR and XOR.

```python
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
targets = {'AND': [0, 0, 0, 1], 'OR': [0, 1, 1, 1], 'XOR': [0, 1, 1, 0]}
values = np.linspace(-3, 3, 31)

for name, t in targets.items():
    t = np.array(t)
    n_good = 0
    for w1 in values:
        for w2 in values:
            for b in values:
                out = (X @ np.array([w1, w2]) + b > 0).astype(int)
                n_good += np.all(out == t)
    print(f'{name}: {n_good} of {len(values) ** 3} lines classify all four points')
```

Output:

```text
AND: 629 of 29791 lines classify all four points
OR: 1423 of 29791 lines classify all four points
XOR: 0 of 29791 lines classify all four points
```

Thousands of lines solve AND and OR; not a single one solves XOR, and no finer grid would find one. Minsky and Papert knew that networks with more layers could escape this limit, but nobody had a good way to **train** them, and their book is often blamed (perhaps unfairly) for a long cooling of interest and funding in neural networks during the 1970s.

## 5. Hidden layers: XOR with two folds

The way out is to add a **hidden layer** of neurons between the input and the output. Each hidden neuron makes one fold (one straight line), and the output neuron combines the folds, which is exactly the "sheet of paper" picture of Tutorial 17. Two folds are enough for XOR.

**Example 4: XOR with one hidden layer, weights set by hand.** The first ReLU neuron counts how many inputs are on; the second only switches on when both are. The output takes the first and subtracts twice the second.

```python
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
W = np.array([[1.0, 1.0],
              [1.0, 1.0]])     # 2 inputs x 2 hidden neurons
b = np.array([0.0, -1.0])
v = np.array([1.0, -2.0])      # how the output combines the two folds

H = np.maximum(0, X @ W + b)   # the folds
print('hidden values:\n', H)
print('output:', H @ v)        # 0, 1, 1, 0: XOR
```

Output:

```text
hidden values:
 [[0. 0.]
 [1. 0.]
 [1. 0.]
 [2. 1.]]
output: [0. 1. 1. 0.]
```

Look at the hidden values: the four points, which were in a crossed pattern in the input, are now at $(0, 0)$, $(1, 0)$, $(1, 0)$ and $(2, 1)$. In this new space, the XOR points *are* separable by a straight line. That is the deep idea behind every neural network: **the hidden layer re-describes the input so that a simple rule can finish the job.** Rumelhart and his colleagues called this "learning internal representations".

The hard part, which held the field back for more than a decade, was this: we set these weights by thinking. How could a network find them by itself, when nobody tells the hidden neurons what they should be doing?

## 6. How a network learns: loss, gradient and the chain rule

The modern answer has three ingredients, the same three you meet in section 5 of the tutorial.

**A loss.** One number that says how wrong the network is on the training examples. For yes/no labels we use the **cross-entropy**: for a point with label $y$ (1 or 0) and predicted probability $p$, the cost is $-\log p$ if $y = 1$ and $-\log(1-p)$ if $y = 0$. The loss is the average cost over all points. A confident right answer costs almost nothing; a confident wrong answer costs a lot.

**Gradient descent.** The loss depends on every weight. The **gradient** collects the derivatives of the loss with respect to each weight: the derivative $\partial L / \partial w$ says how much the loss would change if we nudged $w$ up by a tiny amount. To lower the loss we move each weight a little in the opposite direction:

$$w \;\leftarrow\; w - \text{lr} \times \frac{\partial L}{\partial w}$$

where `lr`, the **learning rate**, sets the size of the step. Gradient descent is old: it goes back to Augustin-Louis Cauchy in 1847.

**The chain rule.** How do we get $\partial L / \partial w$ for a weight deep inside the network? The weight changes a neuron's input, which changes its output, which changes the next layer, which changes the probability, which changes the loss. The **chain rule** of calculus says that the total effect of a chain of effects is the **product** of the effects of each link:

$$\frac{\partial L}{\partial w} = \frac{\partial L}{\partial p} \cdot \frac{\partial p}{\partial z} \cdot \frac{\partial z}{\partial w}$$

**Example 5: the chain rule for one neuron, link by link.** One input $x = 2$, one weight $w = 0.5$, a bias $b = -0.5$, a sigmoid output and a true label $y = 1$. We compute each link of the chain separately and multiply. A very useful fact appears at the end: for a sigmoid followed by cross-entropy, the first two links multiply out to simply $p - y$.

```python
import numpy as np

x, w, b, y = 2.0, 0.5, -0.5, 1.0

z = w * x + b                     # the neuron's input
p = 1 / (1 + np.exp(-z))          # sigmoid
L = -np.log(p)                    # cross-entropy for y = 1

dL_dp = -1 / p                    # derivative of -log(p)
dp_dz = p * (1 - p)               # derivative of the sigmoid
dz_dw = x                         # derivative of w*x + b with respect to w

print(f'z = {z:.3f}, p = {p:.3f}, loss = {L:.3f}')
print(f'links: dL/dp = {dL_dp:.3f}, dp/dz = {dp_dz:.3f}, dz/dw = {dz_dw:.3f}')
print(f'dL/dz = dL/dp * dp/dz = {dL_dp * dp_dz:.3f}   (compare p - y = {p - y:.3f})')
print(f'dL/dw = {dL_dp * dp_dz * dz_dw:.3f}')
print(f'after one step with lr = 0.5: w = {w - 0.5 * dL_dp * dp_dz * dz_dw:.3f}')
```

Output:

```text
z = 0.500, p = 0.622, loss = 0.474
links: dL/dp = -1.607, dp/dz = 0.235, dz/dw = 2.000
dL/dz = dL/dp * dp/dz = -0.378   (compare p - y = -0.378)
dL/dw = -0.755
after one step with lr = 0.5: w = 0.878
```

The gradient is negative, so the step *increases* $w$, which raises $z$ and $p$: the neuron becomes more confident that the label is 1, which is right. This is the line `e = (p - y) / len(y)` in the tutorial's training loop: the "error" $p - y$ is exactly the derivative of the loss with respect to the height of the sheet.

**Example 6: checking a gradient with tiny nudges.** Calculus mistakes are easy to make, so practitioners check their gradients numerically: nudge one weight up by a tiny amount $h$, nudge it down by $h$, and see how much the loss changes. The slope $(L(w+h) - L(w-h)) / 2h$ should match the derivative. Here we check every weight of a small network with 3 hidden ReLU neurons, comparing the backpropagation formulas (the same ones as in the tutorial) with the nudges.

```python
import numpy as np

rng = np.random.default_rng(0)
X = rng.normal(size=(6, 2))
y = np.array([0, 1, 1, 0, 1, 0], dtype=float)
W = rng.normal(size=(2, 3)); b = rng.normal(size=3)
v = rng.normal(size=3);      c = 0.1

def loss(W, b, v, c):
    H = np.maximum(0, X @ W + b)
    p = 1 / (1 + np.exp(-(H @ v + c)))
    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))

# backpropagation, as in the tutorial
H = np.maximum(0, X @ W + b)
p = 1 / (1 + np.exp(-(H @ v + c)))
e = (p - y) / len(y)
G = np.outer(e, v) * (H > 0)
grad_W = X.T @ G

# numerical check for each of the 6 weights in W
h = 1e-6
numeric_W = np.zeros_like(W)
for i in range(2):
    for j in range(3):
        Wp, Wm = W.copy(), W.copy()
        Wp[i, j] += h; Wm[i, j] -= h
        numeric_W[i, j] = (loss(Wp, b, v, c) - loss(Wm, b, v, c)) / (2 * h)

print('backprop:\n', grad_W.round(6))
print('nudges:\n', numeric_W.round(6))
print('largest difference:', np.abs(grad_W - numeric_W).max())
```

Output:

```text
backprop:
 [[-0.086166  0.015422 -0.02525 ]
 [-0.00903  -0.039372  0.000918]]
nudges:
 [[-0.086166  0.015422 -0.02525 ]
 [-0.00903  -0.039372  0.000918]]
largest difference: 1.3200442594476364e-10
```

The two agree to about nine decimal places. Backpropagation gives the same answer as nudging, but much faster: nudging needs two runs of the network **per weight**, while backpropagation gets all the derivatives from one forward run and one backward run. For a network with millions of weights, that difference is everything.

## 7. Backpropagation: the 1986 breakthrough

Computing all these derivatives efficiently, by passing the error backward through the network layer by layer, is **backpropagation**. The underlying mathematics (reverse-mode differentiation) was described by Seppo Linnainmaa in 1970, and Paul Werbos proposed using it to train neural networks in his 1974 PhD thesis. It became widely known in 1986, when the cognitive psychologist **David Rumelhart**, together with **Geoffrey Hinton** and **Ronald Williams**, published *Learning representations by back-propagating errors* in *Nature*. Their key demonstration was that the hidden neurons, never told what to do, discovered useful features on their own.

In the same year Rumelhart, **James McClelland** and the PDP Research Group published the two volumes of *Parallel Distributed Processing* (PDP), which used networks like these as models of human memory, language and perception. For a while, neural networks (then often called **connectionist** models) were as much a part of cognitive psychology as of computer science.

**Example 7: a network learns XOR by itself.** Here is the whole story in one cell: a network with 2 inputs, 4 hidden sigmoid neurons and one sigmoid output, starting from random weights, learning XOR by backpropagation and gradient descent. Each backward line is one link of the chain rule.

```python
import numpy as np

rng = np.random.default_rng(1)
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y = np.array([0, 1, 1, 0], dtype=float)
sig = lambda z: 1 / (1 + np.exp(-z))

W = rng.normal(0, 1, size=(2, 4)); b = np.zeros(4)
v = rng.normal(0, 1, size=4);      c = 0.0
lr = 2.0

for step in range(3001):
    # forward
    H = sig(X @ W + b)                 # hidden layer
    p = sig(H @ v + c)                 # output probability
    # backward (chain rule, one link per line)
    e = (p - y) / len(y)               # dL/d(height)
    grad_v, grad_c = H.T @ e, e.sum()
    dH = np.outer(e, v)                # error sent back to each hidden neuron
    dZ = dH * H * (1 - H)              # through each hidden sigmoid
    grad_W, grad_b = X.T @ dZ, dZ.sum(0)
    # downhill step
    v -= lr * grad_v; c -= lr * grad_c
    W -= lr * grad_W; b -= lr * grad_b
    if step in (0, 100, 500, 1000, 3000):
        L = -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
        print(f'step {step:4d}: loss {L:.3f}  outputs {p.round(2)}')
```

Output:

```text
step    0: loss 0.745  outputs [0.65 0.69 0.63 0.67]
step  100: loss 0.619  outputs [0.44 0.68 0.43 0.49]
step  500: loss 0.014  outputs [0.01 0.99 0.99 0.02]
step 1000: loss 0.005  outputs [0.   0.99 1.   0.01]
step 3000: loss 0.001  outputs [0. 1. 1. 0.]
```

At first the outputs are all close to 0.5: the network has no idea. After a few thousand small steps the outputs are close to 0, 1, 1, 0. No one told the hidden neurons what to compute; they found their folds because the error, sent backward, told each of them which way to move.

## 8. How many folds? The universal approximation theorem

In 1989 George Cybenko, and separately Kurt Hornik, Maxwell Stinchcombe and Halbert White, proved what is now called the **universal approximation theorem**: a network with one hidden layer and enough neurons can approximate any reasonable (continuous) function on a bounded region as closely as you like. In the paper picture: with enough folds, the sheet can take almost any shape.

The idea is easy to see in one dimension. A ReLU neuron, $\max(0, x - t)$, is a "hinge": flat up to the point $t$ and then rising. A weighted sum of hinges at different points is a curve made of straight pieces, and with enough pieces it can follow any smooth curve.

**Example 8: approximating a curve with more and more folds.** We try to match $f(x) = \sin(3x)$ on the interval from $-1$ to $1$ with a sum of hinges placed at evenly spaced points. To keep things simple we do not train the hinge positions; we only find the best output weights $v$ by least squares (the regression of Tutorial 14), and measure the largest error.

```python
import numpy as np

x = np.linspace(-1, 1, 400)
target = np.sin(3 * x)

for k in [2, 4, 8, 16, 32]:
    knots = np.linspace(-1, 1, k, endpoint=False)          # where the folds are
    H = np.maximum(0, x[:, None] - knots[None, :])         # 400 points x k hinges
    H = np.column_stack([H, np.ones_like(x)])              # plus a constant (the bias c)
    v, *_ = np.linalg.lstsq(H, target, rcond=None)         # best weights for the output
    approx = H @ v
    print(f'{k:2d} folds: largest error = {np.abs(approx - target).max():.4f}')
```

Output:

```text
 2 folds: largest error = 0.8892
 4 folds: largest error = 0.1733
 8 folds: largest error = 0.0468
16 folds: largest error = 0.0111
32 folds: largest error = 0.0026
```

If you plotted `approx` against `x`, you would see a jagged line of 2 segments hugging the sine curve badly, then 4, then 8 segments, until with 32 segments the line and the curve are almost indistinguishable. Each doubling of the number of folds cuts the largest error by roughly a factor of four.

The theorem is reassuring but also modest. It says a good sheet **exists**; it does not say how many folds you need for a given problem, nor that gradient descent will find the right ones, nor that the result will work on new data. That is why the tutorial asks *how many folds do you need?*, and why in practice we answer it by experiment.

## 9. Activation functions and the trouble with depth

The early networks used smooth, S-shaped activation functions: the **sigmoid**, $1 / (1 + e^{-z})$, and its cousin **tanh**, which runs from $-1$ to $1$. They are gentle versions of McCulloch and Pitts's hard threshold, and, unlike the threshold, they have a useful derivative everywhere, which gradient descent needs.

They have a problem in deep networks, though. The derivative of the sigmoid is at most 0.25. Backpropagation **multiplies** one such derivative per layer, so in a network with many layers the error signal reaching the first layers shrinks toward zero and those layers barely learn. This **vanishing gradient problem** was analysed in the early 1990s by Sepp Hochreiter and by Yoshua Bengio and colleagues.

**Example 9: four activation functions and the shrinking gradient.** First the values and slopes of four activation functions at a few points; then the product of the slopes along a chain of layers, as backpropagation would compute it, for the sigmoid (at its steepest point, the best case) and for the ReLU (on its rising side).

```python
import numpy as np

z = np.array([-2.0, -0.5, 0.0, 0.5, 2.0])
sig = 1 / (1 + np.exp(-z))
acts = {
    'step   ': ((z >= 0).astype(float), np.zeros_like(z)),
    'sigmoid': (sig, sig * (1 - sig)),
    'tanh   ': (np.tanh(z), 1 - np.tanh(z) ** 2),
    'ReLU   ': (np.maximum(0, z), (z > 0).astype(float)),
}
print('z      :', z)
for name, (value, slope) in acts.items():
    print(f'{name}: value {value.round(2)}  slope {slope.round(2)}')

print()
for layers in [2, 5, 10, 20]:
    print(f'{layers:2d} layers: sigmoid chain {0.25 ** layers:.2e}   ReLU chain {1.0 ** layers:.0f}')
```

Output:

```text
z      : [-2.  -0.5  0.   0.5  2. ]
step   : value [0. 0. 1. 1. 1.]  slope [0. 0. 0. 0. 0.]
sigmoid: value [0.12 0.38 0.5  0.62 0.88]  slope [0.1  0.24 0.25 0.24 0.1 ]
tanh   : value [-0.96 -0.46  0.    0.46  0.96]  slope [0.07 0.79 1.   0.79 0.07]
ReLU   : value [0.  0.  0.  0.5 2. ]  slope [0. 0. 0. 1. 1.]

 2 layers: sigmoid chain 6.25e-02   ReLU chain 1
 5 layers: sigmoid chain 9.77e-04   ReLU chain 1
10 layers: sigmoid chain 9.54e-07   ReLU chain 1
20 layers: sigmoid chain 9.09e-13   ReLU chain 1
```

The step function has slope 0 everywhere it is defined, so gradient descent gets no signal from it at all: that is why the perceptron needed its own special rule. The sigmoid's best-case product after 20 layers is about $10^{-12}$: the first layers would learn a trillion times more slowly than the last. The ReLU passes the error back unchanged wherever it is active. Making the **ReLU** (rectified linear unit), `max(0, z)`, the standard (Nair & Hinton, 2010; Glorot, Bordes & Bengio, 2011) was one of several changes, along with better ways to choose the starting weights, that made deep networks trainable. The price is the **dead neuron** you met in the tutorial: a ReLU that is off for every input gets no error signal at all and never recovers.

## 10. One neuron is a logistic regression

If you remove the hidden layer, the network of Tutorial 17 becomes $p = \sigma(w_1 x_1 + w_2 x_2 + b)$, which is exactly **logistic regression** (Tutorial 15). Statisticians and neural-network researchers arrived at the same model from opposite directions: one from the statistics of yes/no outcomes, the other from a model of a neuron.

**Example 10: a one-neuron network is a logistic regression.** We train a single sigmoid neuron with plain gradient descent on 200 noisy points and compare its weights with the logistic-regression weights found by SciPy's general-purpose optimizer, `minimize`, which knows nothing about neurons: it just searches for the weights with the smallest cross-entropy (the logistic-regression loss).

```python
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(4)
X = rng.normal(size=(200, 2))
y = (X @ np.array([1.5, -1.0]) + 0.3 + rng.normal(0, 0.8, 200) > 0).astype(float)

w, b = np.zeros(2), 0.0
for step in range(20000):
    p = 1 / (1 + np.exp(-(X @ w + b)))
    e = (p - y) / len(y)
    w -= 1.0 * X.T @ e
    b -= 1.0 * e.sum()

def cross_entropy(params):               # the loss as a function of (w1, w2, b)
    p = 1 / (1 + np.exp(-(X @ params[:2] + params[2])))
    return -np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))
best = minimize(cross_entropy, np.zeros(3)).x  # SciPy's general-purpose optimizer
print('one neuron (gradient descent):', w.round(3), round(b, 3))
print('SciPy minimize                :', best[:2].round(3), round(best[2], 3))
```

Output:

```text
one neuron (gradient descent): [ 3.894 -2.375] 0.859
SciPy minimize                : [ 3.894 -2.375] 0.859
```

The numbers agree to three decimals. So a neural network is, in a sense, **logistic regression on features the network invents for itself**: the hidden folds. Everything you know about logistic regression, including overfitting and the log-odds reading of the output, carries over.

## 11. From connectionism to deep learning

Interest in neural networks rose with PDP in the late 1980s and fell again in the late 1990s, when other methods, such as support vector machines, often worked as well on the small datasets of the time and were easier to analyse. A small group of researchers kept going. In 2012 a deep network by Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton won the ImageNet image-recognition competition by a wide margin, and the era of "deep learning" began. You will meet that network, AlexNet, in Tutorial 18. Three things had changed since 1986: far more data, far faster computers (graphics cards), and a collection of practical tricks such as the ReLU.

In 2018, Yoshua Bengio, Geoffrey Hinton and Yann LeCun received the Turing Award, often called the Nobel Prize of computing, for their work on deep learning. In 2024 the Nobel Prize in Physics went to **John Hopfield** and **Geoffrey Hinton** for foundational work on machine learning with artificial neural networks. Hinton's undergraduate degree was in experimental psychology.

## 12. Links to psychology and neuroscience

Neural networks are part of psychology's own history, not only of computer science.

- **Perception and learning.** Rosenblatt published the perceptron in a psychology journal and saw it as a model of how an organism learns to recognise patterns. In **perceptual learning**, people get better with practice at telling apart stimuli that at first look the same (two tones, two textures, two X-ray images). A network that slowly adjusts its weights to separate two classes is a simple model of exactly this kind of gradual, experience-driven improvement.
- **Parallel distributed processing.** Rumelhart and McClelland were cognitive psychologists. Their PDP models treated knowledge as patterns of connection strengths spread over many simple units, not as rules stored in one place. Their 1986 model of how children learn the **English past tense** (*walk, walked*; *go, went*) produced over-regularisation errors like *goed*, which children also make. It was sharply criticised by Steven Pinker and Alan Prince in 1988, and the debate about whether the mind uses rules or learned associations shaped cognitive science for years.
- **Graceful degradation.** Because knowledge is spread over many weights, damaging a few of them makes a network a little worse rather than suddenly useless. PDP researchers compared this with the gradual decline seen in some patients with brain damage.
- **Real neurons are different.** A real neuron is far more complex than a weighted sum: it has a branching tree of dendrites, it communicates with timed spikes, and its synapses change in many ways. Also, backpropagation needs the error to travel backward through the same connections, with exactly the same weights, and it is not known whether the brain does anything like that. How the brain could learn as efficiently as backpropagation without doing it literally is an active research question. The artificial neuron is a useful abstraction, not a description of a cell.
- **Psychology as a test.** Psychologists now use neural networks as candidate models of the mind and test them against human data: do the network's errors look like people's errors, does it learn in the same order children do, does it find the same things hard?

## 13. Limitations: what to watch for

Neural networks are powerful, which makes their weaknesses easy to overlook. Four matter most for a psychologist reading or doing research.

**Overfitting.** A network with more adjustable numbers than data points can memorise its training data, including the noise. It then looks perfect on the training set and does badly on new data. The cure is always the same: judge a model on a **test set** it has never seen.

**Example 11: a flexible model memorises random labels.** We give 60 random points completely random labels, so there is nothing to learn. A model with 200 random ReLU folds (only the output weights are fitted, by least squares) still gets every training label right, and on new points it is at chance.

```python
import numpy as np

rng = np.random.default_rng(7)
def features(X, W, b):
    return np.maximum(0, X @ W + b)

W = rng.normal(size=(2, 200)); b = rng.normal(size=200)       # 200 random folds
X_train = rng.normal(size=(60, 2)); y_train = rng.integers(0, 2, 60)
X_test = rng.normal(size=(1000, 2)); y_test = rng.integers(0, 2, 1000)

v, *_ = np.linalg.lstsq(features(X_train, W, b), y_train - 0.5, rcond=None)
acc = lambda X, y: np.mean((features(X, W, b) @ v > 0) == y)
print(f'training accuracy: {acc(X_train, y_train):.2f}')
print(f'test accuracy    : {acc(X_test, y_test):.2f}')
```

Output:

```text
training accuracy: 1.00
test accuracy    : 0.50
```

A perfect training score on labels that are pure noise: this is why a high training accuracy, on its own, proves nothing.

**Data needs.** Networks learn from examples, and flexible ones need many. A study with 40 participants rarely has enough data to train a large network from scratch.

**Interpretability.** In Tutorial 17 you can look at every fold. In a network with millions of weights, it is hard to say *why* it made a decision, which matters when decisions affect people (a diagnosis, a hiring decision).

**Bias.** A network learns whatever patterns are in its training data, including unfair ones. If one group of people is rare in the training data, the network may work worse for them. A network trained on past decisions will reproduce the biases in those decisions.

## 14. The tools: NumPy, scikit-learn and PyTorch

**NumPy** is the library you use to build the network from scratch. It grew out of an earlier library called Numeric and was unified by **Travis Oliphant** in 2006; its design is described in Harris et al. (2020), *Array programming with NumPy*, in *Nature*. Everything in the tutorial, from `X @ W + b` (a matrix product plus a bias) to `np.maximum(0, H)` (the ReLU), works on whole arrays at once, so a network with hundreds of neurons still takes only a few lines.

**scikit-learn**, which you use in section 9 of the tutorial, offers the same network ready-made as `MLPClassifier` (for categories) and `MLPRegressor` (for numbers), with the create, `fit`, `predict` interface of Tutorial 15. By default it trains with **Adam**, the optimizer of section 5 of the tutorial, introduced by Diederik Kingma and Jimmy Ba in 2015: gradient descent with momentum and a step size adapted to every weight.

**PyTorch**, which you can meet in the optional section 8 of the tutorial, was released in 2016 by a team at Facebook AI Research (now Meta AI), building on an older library called Torch. Its key feature is **autograd**: you write the forward computation, and PyTorch works out all the gradients for you using the same reverse-mode differentiation as backpropagation. In other words, it does for you what Examples 5 to 7 did by hand. Building the network by hand first means that when PyTorch does it for you, you know exactly what it is doing.

## 15. A network on real data: is it worth it?

In research, the useful question is rarely *"can a neural network do this?"* but *"does it do better than a simpler model, on data it has not seen?"*. Two habits answer it. First, always fit a simple **baseline**, such as logistic regression, on the same training data and score both on the same test data. Second, put the features on a common scale first: a network starts from small random weights and takes steps of similar size for every weight, so a feature measured in hundreds swamps one measured in fractions. scikit-learn's `make_pipeline(StandardScaler(), model)` rescales with the means and standard deviations of the training data only, then applies the same rescaling to the test data.

**Example 12: a curved boundary.** scikit-learn's `make_moons` makes two interleaved half-moons of points, a standard test for curved boundaries.

```python
import numpy as np
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier

X, y = make_moons(n_samples=400, noise=0.1, random_state=0)   # two interleaved half-moons
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=0)
for name, model in [('logistic regression', LogisticRegression()),
                    ('MLP, 16 neurons', MLPClassifier(hidden_layer_sizes=(16,), max_iter=3000, random_state=0))]:
    pipe = make_pipeline(StandardScaler(), model).fit(X_train, y_train)
    print(f'{name:20s} test accuracy {pipe.score(X_test, y_test):.3f}')
```

Output:

```text
logistic regression  test accuracy 0.917
MLP, 16 neurons      test accuracy 0.975
```

A straight line already separates most of the two moons; the network is better because it can also bend around their tips. How much a network gains depends on how curved the real boundary is.

**Example 13: a straight boundary, and why scaling matters.** The wine data that come with scikit-learn hold 13 chemical measurements of 178 Italian wines from three grape varieties. Their scales differ enormously: one measurement averages about 0.36, another (proline) about 747.

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier

wine = load_wine()                       # 178 wines, 13 chemical measurements, 3 grape varieties
X_train, X_test, y_train, y_test = train_test_split(wine.data, wine.target, test_size=0.3,
                                                    random_state=0, stratify=wine.target)
models = {
    'logistic regression': make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    'MLP, scaled': make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=(16,), max_iter=3000, random_state=0)),
    'MLP, not scaled': MLPClassifier(hidden_layer_sizes=(16,), max_iter=3000, random_state=0),
}
for name, model in models.items():
    model.fit(X_train, y_train)
    print(f'{name:20s} test accuracy {model.score(X_test, y_test):.3f}')
print('smallest and largest feature means:', wine.data.mean(axis=0).min().round(2), wine.data.mean(axis=0).max().round(0))
```

Output:

```text
logistic regression  test accuracy 1.000
MLP, scaled          test accuracy 0.981
MLP, not scaled      test accuracy 0.278
smallest and largest feature means: 0.36 747.0
```

Logistic regression classifies every test wine correctly, and the network is no better: the three varieties can be separated almost perfectly by flat boundaries in the 13 measurements, so a hidden layer has nothing to add. Without scaling, the same network fails completely (0.278, below the one-in-three of guessing): the large proline numbers dominate its weighted sums and its steps. When a simple model does as well as a network, prefer the simple one: it is faster, gives the same answer every time, and its weights can be read and explained.

## Getting ready for the in-class exercise

The exercise asks you to experiment with the network of the tutorial, and ends with a comparison of an MLP and logistic regression on real data. Here are the ideas and techniques you will need, each shown on different data.

**The learning rate.** Gradient descent moves the weights a step of size `lr` times the gradient. Too small and learning crawls; too large and each step overshoots, so the loss can jump around or even grow. You can see all three behaviours on the simplest possible "loss", a parabola with its lowest point at 3:

```python
import numpy as np

def descend(lr, steps=20):
    w = 0.0
    for _ in range(steps):
        grad = 2 * (w - 3)       # derivative of (w - 3)**2
        w = w - lr * grad
    return w

for lr in [0.01, 0.3, 1.1]:
    print(f'lr = {lr:4}: w after 20 steps = {descend(lr):10.3f}  (best is 3)')
```

Output:

```text
lr = 0.01: w after 20 steps =      0.997  (best is 3)
lr =  0.3: w after 20 steps =      3.000  (best is 3)
lr =  1.1: w after 20 steps =   -112.013  (best is 3)
```

When you plot loss curves over thousands of steps, a **logarithmic x-axis** shows the early and the late steps equally well. The log of 0 is undefined, so number the steps from 1: `steps = np.arange(1, len(losses) + 1)`, then `ax.plot(steps, losses, label=...)`, `ax.set(xscale='log')` and `ax.legend()`. If NumPy prints a `RuntimeWarning` such as *overflow in exp*, some number became too large to store: a clue about what the step size did, not a bug in your code.

**Accuracy and the base rate.** A network outputs probabilities. To turn them into decisions, compare with 0.5; the accuracy is the fraction of decisions that match the labels. Because `True` counts as 1, the mean of a comparison is a fraction. Always compare the accuracy with the **base rate**, the accuracy of always guessing the most common label:

```python
import numpy as np

p = np.array([0.9, 0.2, 0.6, 0.4, 0.7, 0.1, 0.3])   # predicted probabilities
y = np.array([1,   0,   0,   0,   1,   0,   0  ])   # true labels
decisions = (p > 0.5).astype(int)
print('decisions:', decisions)
print('accuracy :', round(np.mean(decisions == y), 3))
print('base rate (always guess 0):', round(np.mean(y == 0), 3))
```

Output:

```text
decisions: [1 0 1 0 1 0 0]
accuracy : 0.857
base rate (always guess 0): 0.714
```

**Training and test sets.** A flexible network can bend around every training point, including unlucky ones, so accuracy on the training points is too optimistic (Example 11 above). The honest check uses **new points from the same source** that the network never saw. A simple way to get them is to call the same data-making function with a different random seed. Compare the two accuracies: a big gap between training and test accuracy is the signature of **overfitting**.

**Noisy labels.** Real labels are never perfect: a few participants end up in the wrong group, a few answers are typed wrongly. You can simulate this by flipping a random part of the labels. `rng.random(n) < 0.2` is `True` for about 20% of the positions, and `np.where(condition, a, b)` takes `a` where the condition is true and `b` elsewhere:

```python
import numpy as np

rng = np.random.default_rng(0)
labels = rng.integers(0, 2, size=20)           # 20 made-up yes/no labels
flip = rng.random(20) < 0.2                    # pick about 20% of them
noisy = np.where(flip, 1 - labels, labels)     # flip those: 0 -> 1, 1 -> 0
print('labels:', labels)
print('noisy :', noisy)
print('flipped:', flip.sum(), 'of', len(labels))
```

Output:

```text
labels: [1 1 1 0 0 0 0 0 0 1 1 1 1 1 1 1 1 1 1 1]
noisy : [1 0 1 1 0 1 0 0 0 1 0 0 1 1 1 1 1 1 1 1]
flipped: 5 of 20
```

A flexible network trained on few points with flipped labels can bend around the wrong ones too; a test set with clean labels shows whether that helped or hurt.

**Making a dataset with a shape.** Labels can be any rule you can write about the coordinates. Here, as an example different from the exercise, points are labelled 1 inside a diagonal stripe. Conditions combine with `&` (both true) or `|` (either true), each in its own parentheses:

```python
import numpy as np

rng = np.random.default_rng(42)
P = rng.uniform(-1, 1, size=(8, 2))
labels = ((P[:, 0] - P[:, 1] > -0.5) & (P[:, 0] - P[:, 1] < 0.5)).astype(int)
for point, lab in zip(P.round(2), labels):
    print(point, lab)
```

Output:

```text
[ 0.55 -0.12] 0
[0.72 0.39] 1
[-0.81  0.95] 0
[0.52 0.57] 1
[-0.74 -0.1 ] 0
[-0.26  0.85] 0
[0.29 0.65] 1
[-0.11 -0.55] 1
```

`np.hypot(a, b)` computes $\sqrt{a^2 + b^2}$, the distance from the origin, which is handy for round shapes.

**What the fold adds.** Without the ReLU, every layer is just "multiply and add". Doing "multiply and add" twice is the same as doing it once with different numbers, which you can check on a single number:

```python
import numpy as np

x = np.linspace(-2, 2, 5)
two_steps = 3 * (2 * x + 1) - 4     # one linear step, then another
one_step = 6 * x - 1                # a single linear step
print(two_steps)
print(one_step)
```

Output:

```text
[-13.  -7.  -1.   5.  11.]
[-13.  -7.  -1.   5.  11.]
```

The same is true for matrices: `(X @ A) @ B` equals `X @ (A @ B)`. Keep this in mind when you remove the ReLU in the exercise and think about what kind of coastline is left.

**A forward pass by hand.** For a single point, the network does four things: neuron inputs `x @ W + b`, folds `np.maximum(0, ...)`, height `H @ v + c`, probability `sigmoid(height)`. Here is the same recipe for a network with **three** inputs and **two** hidden neurons, printing every step so you can follow it with a calculator:

```python
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

x = np.array([1.0, 0.0, 1.0])
W = np.array([[ 0.5, -1.0],
              [ 1.0,  1.0],
              [-0.5,  0.5]])    # 3 inputs x 2 neurons
b = np.array([0.2, 0.0])
v = np.array([1.5, -0.5])
c = 0.1

pre = x @ W + b;        print('neuron inputs:', pre)
H = np.maximum(0, pre); print('folded:', H)
z = H @ v + c;          print('height:', z)
print('probability:', sigmoid(z))
print('shape of x:', x.shape, ' as a one-row table:', x[None, :].shape)
```

Output:

```text
neuron inputs: [ 0.2 -0.5]
folded: [0.2 0. ]
height: 0.4
probability: 0.598687660112452
shape of x: (3,)  as a one-row table: (1, 3)
```

A single point has shape `(3,)`; functions written for tables of points expect shape `(1, 3)`, and `x[None, :]` adds that extra dimension. A neuron whose input is negative is folded flat at that point: the point lies on the flat side of its fold line.

**Counting parameters.** Every weight matrix and bias vector holds numbers the network learns. `.size` tells you how many numbers an array holds, so you can always count by adding up the sizes; then try to write the count as a formula and check it against the arrays.

```python
import numpy as np

W1 = np.zeros((3, 5)); b1 = np.zeros(5)   # 3 inputs, 5 hidden neurons
W2 = np.zeros((5, 4)); b2 = np.zeros(4)   # 4 outputs
print(sum(a.size for a in (W1, b1, W2, b2)))
```

Output:

```text
44
```

When a model has more numbers to adjust than there are data points, remember Example 11.

**Keeping complete rows.** Real data have missing values. `df.dropna(subset=[...])` drops only the rows that are missing one of the columns you name, and keeps the others, so you lose as few rows as possible. A scatter plot made with seaborn can show two groupings at once: `hue=` sets the colour and `style=` the marker shape, which helps you see whether a boundary between two groups is the same in every subgroup.

**Comparing a network with logistic regression.** Follow Examples 12 and 13: one split with a fixed `random_state`, two pipelines that start with `StandardScaler()`, and `model.score(X_test, y_test)` for each. When you explain the result, look at a plot of the data: is there one straight line that separates the groups?

**Explaining in your own words (optional question).** One question asks for a plain-language explanation. A good recipe: say what the network does with one point, how it finds out it was wrong, and what it changes. Write it for someone who has never seen code.

## Key ideas

- An artificial neuron is a weighted sum followed by a simple function (McCulloch & Pitts, 1943); knowledge lives in the connection weights (Hebb, 1949).
- Rosenblatt's perceptron (1958) learned its weights from mistakes, but a single layer can only draw straight boundaries and cannot solve XOR (Minsky & Papert, 1969).
- A hidden layer re-describes the input so that a simple rule can finish the job.
- Training means walking downhill on the loss; backpropagation (made famous in 1986) uses the chain rule to get every gradient in one backward pass, and a numerical check confirms it.
- With enough folds a network can approximate almost any function; the ReLU avoids the vanishing gradients of sigmoids in deep networks.
- A one-neuron network is logistic regression.
- Overfitting, data needs, interpretability and bias are the main limitations; always test on data the network has never seen.
- On real data, compare a network with a simple baseline such as logistic regression, with scaled features and the same test set; the network wins only when the boundary is curved, and otherwise the simpler model is easier to trust and explain.

## Further reading

- Nielsen, M. (2015). *Neural Networks and Deep Learning*. Determination Press. A free online book that builds a network from scratch in Python, very close in spirit to Tutorial 17. http://neuralnetworksanddeeplearning.com/
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press. Chapter 6 covers multilayer networks and backpropagation. https://www.deeplearningbook.org/
- McCulloch, W. S., & Pitts, W. (1943). A logical calculus of the ideas immanent in nervous activity. *Bulletin of Mathematical Biophysics*, 5, 115–133.
- Hebb, D. O. (1949). *The Organization of Behavior*. Wiley.
- Rosenblatt, F. (1958). The perceptron: a probabilistic model for information storage and organization in the brain. *Psychological Review*, 65, 386–408. https://doi.org/10.1037/h0042519
- Minsky, M., & Papert, S. (1969). *Perceptrons*. MIT Press.
- Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. *Nature*, 323, 533–536. https://doi.org/10.1038/323533a0
- Rumelhart, D. E., McClelland, J. L., & the PDP Research Group (1986). *Parallel Distributed Processing: Explorations in the Microstructure of Cognition* (2 volumes). MIT Press.
- Harris, C. R., et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362. https://doi.org/10.1038/s41586-020-2649-2
- NumPy documentation: https://numpy.org/doc/stable/
- scikit-learn user guide, *Neural network models (supervised)*: https://scikit-learn.org/stable/modules/neural_networks_supervised.html
- Kingma, D. P., & Ba, J. (2015). Adam: a method for stochastic optimization. *International Conference on Learning Representations*. https://arxiv.org/abs/1412.6980
- PyTorch documentation: https://pytorch.org/docs/stable/
