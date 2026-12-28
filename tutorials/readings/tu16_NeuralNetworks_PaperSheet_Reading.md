*Reading for Tutorial 16: Neural networks I, a multilayer perceptron from scratch. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Neural Networks I: From Model Neurons to the Multilayer Perceptron

In Tutorial 16 you build a small neural network with nothing but NumPy and watch it learn to separate yellow points from blue points, like a sheet of paper folding itself around the data. This reading tells the story behind that network: where the idea of an artificial neuron came from, why psychologists played such a large part in it, and which tools we use to build networks today. It ends with a few extra code examples and some tips for the in-class exercise.

## A neuron as a tiny logic machine

The story starts in 1943, when the neurophysiologist **Warren McCulloch** and the logician **Walter Pitts** published *A logical calculus of the ideas immanent in nervous activity*. They described a simplified neuron: it adds up its inputs, each multiplied by a weight, and it "fires" (outputs 1) only if that sum is larger than a threshold. With the right weights, such a unit can compute simple logical operations like AND and OR, and networks of them can compute more complex ones.

McCulloch and Pitts did not give their neurons a way to learn: the weights were set by hand. Still, the idea that a brain-like device could be described with a few numbers and a rule was a turning point. Every neuron in Tutorial 16 is a descendant of this one: a weighted sum, followed by a simple function.

## Rosenblatt's perceptron: a neuron that learns

In 1958 the psychologist **Frank Rosenblatt**, working at the Cornell Aeronautical Laboratory, published *The perceptron: a probabilistic model for information storage and organization in the brain* in *Psychological Review*. His perceptron could **learn** its weights from examples: when it made a mistake, it nudged its weights a little toward the right answer. Rosenblatt also built it as a machine, the *Mark I Perceptron*, with a grid of 400 photocells as its "retina" and weights stored in motor-driven potentiometers.

The perceptron caused great excitement, but it had a limit. In their 1969 book *Perceptrons*, **Marvin Minsky** and **Seymour Papert** showed that a single layer of these units can only separate classes with a straight line (a flat plane in more dimensions). A famous example it cannot solve is **XOR** ("one or the other, but not both"). Interest in neural networks cooled for more than a decade.

## Hidden layers and backpropagation

The way out was already known in principle: add a **hidden layer** of neurons between the input and the output. Each hidden neuron makes one fold, and the output neuron combines the folds, which is exactly the "sheet of paper" picture of Tutorial 16. The hard part was training: how do you know how much each hidden weight is to blame for an error?

The answer is **backpropagation**, which uses the chain rule of calculus to pass the error backward through the network, layer by layer. The underlying method (reverse-mode differentiation) was described by Seppo Linnainmaa in 1970, and Paul Werbos proposed using it for neural networks in his 1974 PhD thesis. It became widely known in 1986, when the cognitive psychologist **David Rumelhart**, together with **Geoffrey Hinton** and **Ronald Williams**, published *Learning representations by back-propagating errors* in *Nature*. In the same year Rumelhart, **James McClelland** and the PDP Research Group published the two volumes of *Parallel Distributed Processing*, which used networks like these as models of human memory, language and perception. For a while, neural networks were as much a part of cognitive psychology as of computer science.

In 1989 George Cybenko, and separately Kurt Hornik, Maxwell Stinchcombe and Halbert White, proved what is now called the **universal approximation theorem**: a network with one hidden layer and enough neurons can approximate any reasonable function as closely as you like. In the paper picture: with enough folds, the sheet can take almost any shape. The theorem says nothing about how many neurons you need, or whether training will find the right weights, which is why the tutorial asks *how many folds do you need?*

## From ReLU to deep learning

The early networks used smooth, S-shaped activation functions such as the sigmoid. The **ReLU** (rectified linear unit), `max(0, x)`, which is the "fold" of Tutorial 16, became the standard much later (Nair & Hinton, 2010; Glorot, Bordes & Bengio, 2011), because it makes deep networks much easier to train. In 2012 a deep network by Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton won the ImageNet image-recognition competition by a wide margin, and the era of "deep learning" began. You will meet that network, AlexNet, in Tutorial 17.

## Links to psychology

Neural networks are part of psychology's own history, not only of computer science:

- Rosenblatt published the perceptron in a psychology journal and saw it as a model of perception and memory.
- Rumelhart and McClelland were cognitive psychologists; their *Parallel Distributed Processing* models of word recognition and past-tense learning were debated for years in the study of language.
- The output neuron of Tutorial 16, a sigmoid applied to a weighted sum, is the same model as **logistic regression**, which you may know from statistics courses: a one-neuron network is a logistic regression.

## The tools: NumPy and PyTorch

**NumPy** is the library you use to build the network from scratch. It grew out of an earlier library called Numeric and was unified by **Travis Oliphant** in 2006; its design is described in Harris et al. (2020), *Array programming with NumPy*, in *Nature*. Everything in the tutorial, from `X @ W + b` (a matrix product plus a bias) to `np.maximum(0, H)` (the ReLU), works on whole arrays at once, so a network with hundreds of neurons still takes only a few lines.

**PyTorch**, which you meet in section 8 of the tutorial, was released in 2016 by a team at Facebook AI Research (now Meta AI), building on an older library called Torch. Its key feature is **autograd**: you write the forward computation, and PyTorch works out all the gradients for you using the same reverse-mode differentiation as backpropagation. Building the network by hand first means that when PyTorch does it for you, you know exactly what it is doing.

## More code examples

These short examples use only NumPy and run in a second. They are different from the tutorial's examples and are meant to help you play with the ideas.

**A McCulloch–Pitts neuron.** With weights set by hand, one threshold unit computes AND or OR. Only the threshold changes between the two.

```python
import numpy as np

inputs = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
w = np.array([1, 1])

def mp_neuron(x, w, threshold):
    return int(x @ w >= threshold)

for x in inputs:
    print(x, 'AND:', mp_neuron(x, w, 2), ' OR:', mp_neuron(x, w, 1))
```

**Rosenblatt's learning rule.** The perceptron starts with zero weights and, after each mistake, adds the error times the input to its weights. It learns OR in a few passes. Try replacing `target` with the XOR labels `[0, 1, 1, 0]`: it never gets all four right, as Minsky and Papert proved.

```python
import numpy as np

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
target = np.array([0, 1, 1, 1])          # OR
w, b = np.zeros(2), 0.0

for epoch in range(10):
    mistakes = 0
    for x, t in zip(X, target):
        out = int(x @ w + b > 0)
        error = t - out                    # +1, 0 or -1
        w = w + error * x
        b = b + error
        mistakes += abs(error)
    print(f'pass {epoch}: mistakes = {mistakes}, w = {w}, b = {b}')
    if mistakes == 0:
        break
```

**XOR with one hidden layer.** Two ReLU folds, chosen by hand, are enough for XOR. The first neuron counts how many inputs are on; the second only switches on when both are.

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

**Checking a gradient with tiny nudges.** Backpropagation computes a derivative with the chain rule. You can check any derivative by nudging a weight a tiny amount and seeing how much the loss changes. Here a single sigmoid neuron with cross-entropy loss confirms the rule the tutorial uses: the derivative of the loss with respect to the height is `p - y`.

```python
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def loss(z, y):
    p = sigmoid(z)
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))

z, y, h = 0.8, 1, 1e-6
numeric = (loss(z + h, y) - loss(z - h, y)) / (2 * h)
print('numeric derivative :', round(numeric, 6))
print('p - y              :', round(sigmoid(z) - y, 6))
```

## Getting ready for the in-class exercise

The exercise asks you to experiment with the network of the tutorial. Here are the ideas and techniques you will need, each shown on different data.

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

When you plot loss curves over thousands of steps, a **logarithmic x-axis** shows the early and the late steps equally well. The log of 0 is undefined, so number the steps from 1: `steps = np.arange(1, len(losses) + 1)`, then `ax.plot(steps, losses)` and `ax.set(xscale='log')`.

**Accuracy.** A network outputs probabilities. To turn them into decisions, compare with 0.5; the accuracy is the fraction of decisions that match the labels. Because `True` counts as 1, the mean of a comparison is a fraction:

```python
import numpy as np

p = np.array([0.9, 0.2, 0.6, 0.4, 0.7])   # predicted probabilities
y = np.array([1,   0,   0,   0,   1  ])   # true labels
decisions = (p > 0.5).astype(int)
print('decisions:', decisions)
print('accuracy :', np.mean(decisions == y))
```

**Training and test sets.** A flexible network can bend around every training point, including unlucky ones, so accuracy on the training points is too optimistic. The honest check uses **new points from the same source** that the network never saw. A simple way to get them is to call the same data-making function with a different random seed. Compare the two accuracies: a big gap between training and test accuracy is the signature of **overfitting**.

**Making a dataset with a shape.** Labels can be any rule you can write about the coordinates. Here, as an example different from the exercise's ring, points are labelled 1 inside a diagonal stripe:

```python
import numpy as np

rng = np.random.default_rng(42)
P = rng.uniform(-1, 1, size=(8, 2))
labels = (np.abs(P[:, 0] - P[:, 1]) < 0.3).astype(int)
for point, lab in zip(P.round(2), labels):
    print(point, lab)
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

Keep this in mind when you remove the ReLU in the exercise and think about what kind of coastline is left.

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

pre = x @ W + b;   print('neuron inputs:', pre)
H = np.maximum(0, pre); print('folded:', H)
z = H @ v + c;     print('height:', z)
print('probability:', sigmoid(z))
```

A single point has shape `(3,)`; functions written for tables of points expect shape `(1, 3)`. `x[None, :]` adds that extra dimension.

**Counting parameters.** Every weight matrix and bias vector holds numbers the network learns. `.size` tells you how many numbers an array holds, so you can always count by adding up the sizes; then try to write the count as a formula and check it against the arrays.

```python
import numpy as np

W1 = np.zeros((3, 5)); b1 = np.zeros(5)   # 3 inputs, 5 hidden neurons
W2 = np.zeros((5, 4)); b2 = np.zeros(4)   # 4 outputs
print(sum(a.size for a in (W1, b1, W2, b2)))
```

**Explaining in your own words.** The last question asks for a plain-language explanation. A good recipe: say what the network does with one point, how it finds out it was wrong, and what it changes. Write it for someone who has never seen code.

## Key ideas

- An artificial neuron is a weighted sum followed by a simple function (McCulloch & Pitts, 1943).
- Rosenblatt's perceptron (1958) learned its weights from mistakes, but a single layer can only draw straight boundaries (Minsky & Papert, 1969).
- Hidden layers plus backpropagation (made famous in 1986) let networks learn curved boundaries; with enough neurons they can approximate almost any function.
- The ReLU is a "fold"; without it, stacked layers collapse into one linear step.
- NumPy lets you write a network as a few array operations; PyTorch computes the gradients for you with autograd.
- Learning rate, network size and a separate test set decide whether training succeeds and whether the result generalizes.

## Further reading

- McCulloch, W. S., & Pitts, W. (1943). A logical calculus of the ideas immanent in nervous activity. *Bulletin of Mathematical Biophysics*, 5, 115–133.
- Rosenblatt, F. (1958). The perceptron: a probabilistic model for information storage and organization in the brain. *Psychological Review*, 65, 386–408. https://doi.org/10.1037/h0042519
- Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. *Nature*, 323, 533–536. https://doi.org/10.1038/323533a0
- Harris, C. R., et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362. https://doi.org/10.1038/s41586-020-2649-2
- NumPy documentation: https://numpy.org/doc/stable/
- PyTorch documentation: https://pytorch.org/docs/stable/
