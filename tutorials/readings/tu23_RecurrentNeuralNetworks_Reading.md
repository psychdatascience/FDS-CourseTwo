*Reading for Tutorial 23: Neural networks IV, recurrent networks (optional self-study: this tutorial is not covered in class). Optional: this reading is not required, but it will help you understand the material and prepare for the practice exercise.*

# Neural Networks IV: Networks with a Memory

Much of what psychologists study unfolds in time: speech, reading, a melody, a sequence of choices, a series of reaction times, the rise and fall of an EEG signal. To understand the fifth word of a sentence you need to remember the first four. In [Tutorial 23](../tu23_RecurrentNeuralNetworks_PreClass.ipynb) you build a **recurrent neural network (RNN)**, a network that reads a sequence one step at a time and carries a memory, its **hidden state**, from one step to the next. You repeat a famous experiment by Jeffrey Elman, watch the memory fade, and meet the **LSTM**, the gated memory that fixed the problem.

This reading is the long version of the story. It tells where recurrent networks came from (much of it is psychology), explains the mathematics a little more slowly than the tutorial can, connects the ideas to working memory and language learning, and gives many small code examples that you can paste into a notebook and run. Every example below was run, and its printed output is shown under it. You do not need to read it all at once: the sections are fairly independent, and the last one, *Getting ready for the practice exercise*, is the most practical. It takes about 25 minutes.

## 1. Why sequences are special

The networks of Tutorials 17, 18 and 22 take one fixed-size input and give one output: two numbers in, a class out; a picture in, a label out. Nothing in those networks depends on **when** an input arrived, or on what came before it. That is fine for a photograph, but most behaviour is not like a photograph:

- **Language** arrives one sound or one word at a time. *The dog that chased the cats* **was** *tired*: the verb *was* agrees with *dog*, several words back, not with the nearer *cats*.
- **Skilled action** is a sequence. Typing, speaking, playing the piano and making coffee are chains of movements whose order matters.
- **Learning experiments** are sequences of trials. What a participant does on trial 40 depends on what happened on trials 1 to 39.
- **Physiological signals** (EEG, heart rate, eye position, the firing of a neuron) are time series, where the next value is related to the last few.

The psychologist **Karl Lashley** made this point in a famous 1951 lecture, *The problem of serial order in behavior*. He argued that simple chains, in which each action triggers the next, cannot explain fluent behaviour such as speech, and that the brain must hold some kind of plan or internal state that organises the whole sequence. A recurrent network is one concrete answer to Lashley's question: the hidden state is an internal state, carried forward in time, that summarises what has happened and shapes what comes next.

## 2. Memory as reverberation: Hebb and Hopfield

The idea that memory could be kept alive by activity circulating in loops of neurons is old. In *The Organization of Behavior* (1949), the Canadian psychologist **Donald Hebb** proposed that a thought or a short-term memory is held by activity **reverberating** in closed loops of neurons, which he called *cell assemblies*. The same book contains the learning rule often summarised as "neurons that fire together wire together": when one neuron repeatedly helps to fire another, the connection between them grows stronger.

In 1982 the physicist **John Hopfield** put these two ideas together in a network that is now named after him. Every neuron is connected to every other one, the connections are set with Hebb's rule, and the network's activity is updated again and again until it settles. Patterns stored in the connections become stable states, **attractors**, and a damaged or partial cue rolls downhill into the nearest stored pattern. That is **content-addressable memory**, the kind you use when the first notes of a song bring back the whole song. Hopfield shared the 2024 Nobel Prize in Physics with Geoffrey Hinton for foundational work on artificial neural networks.

Here is a tiny Hopfield network. It stores two patterns of ten units (each +1 or -1) with Hebb's rule, receives a cue in which three units of pattern A have been flipped, and updates its units one at a time.

```python
import numpy as np

# Store two patterns of +1/-1 with Hebb's rule, then recall from a damaged cue.
A = np.array([1, 1, 1, 1, -1, -1, -1, -1, 1, -1])
B = np.array([1, -1, 1, -1, 1, -1, 1, -1, 1, 1])
W = np.outer(A, A) + np.outer(B, B)        # "fire together, wire together"
np.fill_diagonal(W, 0)

cue = A.copy()
cue[[0, 5, 7]] *= -1                        # flip 3 of the 10 units
state = cue.copy()
for sweep in range(3):
    for i in range(len(state)):             # update one unit at a time
        state[i] = 1 if W[i] @ state >= 0 else -1
print('cue      :', cue)
print('recalled :', state)
print('pattern A:', A)
print('recalled A exactly?', np.array_equal(state, A))
```

Output:

```text
cue      : [-1  1  1  1 -1  1 -1  1  1 -1]
recalled : [ 1  1  1  1 -1 -1 -1 -1  1 -1]
pattern A: [ 1  1  1  1 -1 -1 -1 -1  1 -1]
recalled A exactly? True
```

The network repaired the cue. Notice what kind of memory this is: it *completes* a pattern, but it does not read a sequence. A Hopfield network settles into a state; it does not keep track of what came first and what came second. The recurrent networks of Tutorial 23 use the same ingredient (connections that loop back) for a different job: carrying information **forward in time** while new inputs keep arriving.

## 3. Jordan, Elman and the PDP group

The recurrent networks used today descend from models built by cognitive scientists in the 1980s. The **Parallel Distributed Processing (PDP)** group, with David Rumelhart and James McClelland at its centre, published its two famous volumes in 1986, and the same year Rumelhart, Hinton and Williams published backpropagation in *Nature*. Two members of that community at UC San Diego asked how such networks could deal with time.

**Michael Jordan** (1986) built a network for producing sequences of actions. Its **output** at each step was copied back and given to the network, together with a plan, at the next step, so the network always knew what it had just done. **Jeffrey Elman** (1990) made a small but important change: he copied back the **hidden layer** instead of the output. In his **simple recurrent network**, a set of "context units" holds a copy of the previous hidden state, and the hidden layer reads the new input and the context together. Because the hidden layer is free to represent whatever is useful, the context can carry information that never appears in the output. This is the network of Tutorial 23.

Elman's paper, *Finding structure in time* (1990, *Cognitive Science*), is one of the most cited papers in cognitive science, and it is worth knowing what it actually showed. He gave his network one task only, **predict the next item**, and then looked at what it had learned to do so.

- In one simulation, the input was a stream of consonants and vowels in which *b* was always followed by one *a*, *d* by two *i*'s and *g* by three *u*'s. The consonants were chosen at random, so they could not be predicted, but the vowels could. The network's error was high at each consonant and low on the vowels that followed: it had learned how many vowels follow each consonant, which requires remembering both the consonant and how many vowels have already appeared. This is the *badiiguuu* stream of the tutorial.
- In another, the input was a stream of letters from sentences, with no spaces between the words. The error was high at the first letter of each word and fell inside the word. The word boundaries were never marked, yet they appeared in the network's surprise.
- In a third, the input was a stream of words from simple two- and three-word sentences made by a small grammar (sentences of the kind *man eats cookie* or *dog chases cat*). When Elman grouped the words by the hidden states they produced, nouns and verbs formed separate clusters, and animate nouns separated from inanimate ones. The network had never been told what a noun is. The categories emerged because words of the same category are followed by similar things.

Elman's work became a centrepiece of a long debate about how much of language must be built in and how much can be learned from the statistics of experience. In a later paper, *Learning and development in neural networks: the importance of starting small* (1993, *Cognition*), he reported that his networks learned complex sentences better when their memory started out limited and grew during training, an idea he connected to the limited working memory of young children.

## 4. The infant connection: statistical learning

Six years after Elman's paper, **Jenny Saffran, Richard Aslin and Elissa Newport** (1996, *Science*) showed that 8-month-old infants do something similar. The infants listened for two minutes to a continuous, monotone stream of made-up three-syllable words (such as *bidaku* and *padoti*), with no pauses between them. Afterwards they listened for different amounts of time to the "words" than to three-syllable sequences that spanned a boundary between words. Inside a word, each syllable perfectly predicts the next; across a boundary, it does not. The infants had picked up these **transitional probabilities**.

This line of research on **statistical learning** goes back to Arthur Reber's work on artificial grammars (1967), and it is still very active: adults and infants pick up regularities in sequences of tones, shapes and actions, often without being able to say what they learned. The quantity infants seem to track is easy to compute. The code below builds a syllable stream from three made-up words and counts which syllable follows which:

```python
import numpy as np
from collections import Counter

rng = np.random.default_rng(0)
words = [['tu', 'pi', 'ro'], ['go', 'la', 'bu'], ['bi', 'da', 'ku']]
stream = [syl for _ in range(300) for syl in words[rng.integers(3)]]

pairs = Counter(zip(stream[:-1], stream[1:]))
firsts = Counter(stream[:-1])

def p_next(a, b):
    return pairs[(a, b)] / firsts[a]

for a, b in [('tu', 'pi'), ('pi', 'ro'), ('ro', 'go'), ('ro', 'bi'), ('ro', 'tu')]:
    p = p_next(a, b)
    where = 'inside a word ' if p == 1.0 else 'across a boundary'
    print(f'P({b} | {a}) = {p:.2f}   surprise = {-np.log(p) + 0.0:.2f}   ({where})')
```

Output:

```text
P(pi | tu) = 1.00   surprise = 0.00   (inside a word )
P(ro | pi) = 1.00   surprise = 0.00   (inside a word )
P(go | ro) = 0.32   surprise = 1.13   (across a boundary)
P(bi | ro) = 0.37   surprise = 1.00   (across a boundary)
P(tu | ro) = 0.31   surprise = 1.17   (across a boundary)
```

Inside a word the next syllable is certain ($p = 1$, surprise 0). At a boundary, any of the three words can come next, so the probability is about 1/3 and the surprise is about $\log 3 \approx 1.10$. The surprise of a letter or syllable is $-\log p$, where $p$ is the probability the learner gave to what actually came. It is zero when the learner was certain and right, and grows without limit as $p$ approaches 0. Elman's network, trained with cross-entropy, is minimising exactly this quantity, averaged over the stream. Counting pairs works for syllables that follow each other directly; a recurrent network can do the same job for patterns that stretch over several steps, which simple counting cannot.

## 5. How a recurrent network works

### The simplest memory

Before the full network, consider the simplest possible memory: one number that keeps a fraction of its old value and adds the new input, $m_t = k\, m_{t-1} + x_t$. A single event at step 0 echoes for a while and then fades. How fast it fades depends on $k$:

```python
import numpy as np

# A leaky memory keeps a fraction of its old value: m_t = keep * m_{t-1} + x_t
inputs = np.zeros(8); inputs[0] = 1.0       # one event, then nothing
for keep in [0.3, 0.6, 0.9]:
    m, trace = 0.0, []
    for x in inputs:
        m = keep * m + x
        trace.append(m)
    print(f'keep = {keep}:', np.round(trace, 3))
```

Output:

```text
keep = 0.3: [1.    0.3   0.09  0.027 0.008 0.002 0.001 0.   ]
keep = 0.6: [1.    0.6   0.36  0.216 0.13  0.078 0.047 0.028]
keep = 0.9: [1.    0.9   0.81  0.729 0.656 0.59  0.531 0.478]
```

After $n$ steps the event has been multiplied by $k^n$. With $k = 0.9$ about half of it is left after 7 steps; with $k = 0.3$ it is almost gone after 4. This **exponential fading** will come back when we look at how RNNs are trained.

### The recurrent update

An RNN's hidden state is a learned, many-dimensional version of that memory. At every step $t$ it reads an input vector $x_t$ and the previous state $h_{t-1}$, and computes

$$h_t = \tanh(x_t W_x + h_{t-1} W_h + b), \qquad \hat y_t = \text{softmax}(h_t W_y + b_y).$$

- $x_t W_x$ is the contribution of the **new input**. With a one-hot input, this simply picks out one row of $W_x$.
- $h_{t-1} W_h$ is the contribution of the **memory**: every neuron's old value, passed through the recurrent weights.
- The **tanh** squashes each sum into the range -1 to 1.
- The output $\hat y_t$ is a probability for each possible next symbol, exactly as in the classifiers of Tutorial 18.

The crucial detail is that $W_x$, $W_h$ and $b$ are the **same at every step**. The network does not have a separate set of weights for the first word and for the fifth word; it applies one rule over and over. Here is a forward pass written out by hand for a network with two symbols and three hidden neurons:

```python
import numpy as np

# A tiny RNN: 2 input symbols (one-hot), 3 hidden neurons, no training.
Wx = np.array([[ 0.8, -0.3,  0.1],     # how symbol 'p' enters the 3 neurons
               [-0.2,  0.9,  0.4]])    # how symbol 'q' enters the 3 neurons
Wh = np.array([[ 0.5,  0.0, -0.4],
               [ 0.2,  0.3,  0.0],
               [ 0.0, -0.6,  0.5]])    # how the memory feeds back
b = np.zeros(3)

onehot = {'p': np.array([1.0, 0.0]), 'q': np.array([0.0, 1.0])}
h = np.zeros(3)                        # the memory starts empty
for t, sym in enumerate('ppqp', start=1):
    h = np.tanh(onehot[sym] @ Wx + h @ Wh + b)
    print(f'step {t}, read {sym}: h = {np.round(h, 3)}')
```

Output:

```text
step 1, read p: h = [ 0.664 -0.291  0.1  ]
step 2, read p: h = [ 0.791 -0.42  -0.115]
step 3, read q: h = [0.111 0.688 0.026]
step 4, read p: h = [ 0.759 -0.109  0.068]
```

Look at steps 1 and 2. The input is the same symbol, *p*, both times, but the state is different, because at step 2 the memory of the first *p* is added in. The state after step 4 depends on everything the network has read.

### Order matters

That last point is what makes recurrent networks different from a network that only counts. The code below gives a small network several sequences. Some contain exactly the same symbols in a different order:

```python
import numpy as np

Wx = np.array([[1.0, -0.5],
               [-0.5, 1.0]])
Wh = np.array([[0.6, 0.4],
               [-0.4, 0.6]])
onehot = {'p': np.array([1.0, 0.0]), 'q': np.array([0.0, 1.0])}

def last_state(seq):
    h = np.zeros(2)
    for sym in seq:
        h = np.tanh(onehot[sym] @ Wx + h @ Wh)
    return h

for seq in ['pq', 'qp', 'ppq', 'pqp', 'qpp']:
    counts = sum(onehot[s] for s in seq)          # a "bag of symbols" ignores order
    print(f'{seq:4s} counts = {counts}  final state = {np.round(last_state(seq), 3)}')
```

Output:

```text
pq   counts = [1. 1.]  final state = [0.141 0.773]
qp   counts = [1. 1.]  final state = [ 0.395 -0.224]
ppq  counts = [2. 1.]  final state = [0.229 0.803]
pqp  counts = [2. 1.]  final state = [0.65 0.02]
qpp  counts = [2. 1.]  final state = [ 0.868 -0.443]
```

*pq* and *qp* contain the same two symbols, but end in quite different states; so do *ppq*, *pqp* and *qpp*. A "bag of symbols" (the counts) cannot tell these sequences apart, but the recurrent network can. As you saw in Tutorial 19, attention on its own has the opposite property: it treats a sentence as a bag of words until positions are added.

## 6. Training through time

How do you train weights that are used at every step? The trick is to **unroll** the network: draw one copy of the layer for each time step, with arrows from each copy to the next. The unrolled network is an ordinary deep feed-forward network, one layer per time step, in which all the layers happen to share the same weights. You can run backpropagation on it as in Tutorial 17. Because the "depth" is the length of the sequence, this is called **backpropagation through time (BPTT)**. The idea appears in Rumelhart, Hinton and Williams (1986), and **Paul Werbos** set it out in detail in 1990 (*Backpropagation through time: what it does and how to do it*).

Two facts make BPTT a little different from ordinary backpropagation:

1. Because the same $W_h$ is used at every step, its gradient is the **sum** of the contributions from every step.
2. The error at step $t$ is sent back to step $t-1$ through the same weights, so going back $k$ steps multiplies it by $k$ similar factors.

For a single neuron, $h_t = \tanh(w\, h_{t-1} + x_t)$, the second fact can be written exactly. The effect of an earlier state $h_j$ on a later state $h_t$ is

$$\frac{\partial h_t}{\partial h_j} = \prod_{s=j+1}^{t} w\,\big(1 - h_s^2\big),$$

because the derivative of $\tanh$ is $1 - \tanh^2$. The code below runs BPTT by hand for one neuron and a five-step sequence, then checks the answer the way you checked gradients in Tutorial 17: by nudging $w$ a tiny amount and seeing how much the loss changes.

```python
import numpy as np

# One neuron, h_t = tanh(w * h_{t-1} + x_t), loss = (h_T - target)^2 / 2.
x = np.array([1.0, 0.0, 0.0, 0.0, 0.0])    # one input at the start, then nothing
target = 0.5

def forward(w):
    hs = [0.0]
    for xt in x:
        hs.append(np.tanh(w * hs[-1] + xt))
    return np.array(hs)

def loss(w):
    return 0.5 * (forward(w)[-1] - target) ** 2

w = 0.8
hs = forward(w)
# Backpropagation through time: walk back from the last step to the first.
grad_h = hs[-1] - target          # dLoss / dh_T
grad_w = 0.0
for t in range(len(x), 0, -1):
    slope = 1 - hs[t] ** 2                     # derivative of tanh at step t
    grad_w += grad_h * slope * hs[t - 1]       # this step's share of the gradient
    grad_h = grad_h * slope * w                # send the error one step further back
print('BPTT gradient     :', round(grad_w, 6))

eps = 1e-6                                     # check by nudging w a tiny bit
print('numerical gradient:', round((loss(w + eps) - loss(w - eps)) / (2 * eps), 6))
```

Output:

```text
BPTT gradient     : -0.255086
numerical gradient: -0.255086
```

The two numbers agree to six decimal places, so the backward loop is right. Read the loop slowly: `grad_w` collects one share per step (fact 1), and `grad_h` is multiplied by `slope * w` every time it moves one step back (fact 2). PyTorch's autograd does exactly this bookkeeping for you, for any number of neurons and steps.

Unrolling has a practical cost: the computer must store every hidden state of the sequence to send the error back through them, so memory use grows with the length of the sequence. In practice, long recordings are cut into **windows** of a fixed length (as in the tutorial's rhythm task), and the network is trained on each window separately. An alternative that learns online without unrolling, *real-time recurrent learning*, was described by Ronald Williams and David Zipser in 1989, but it is too slow for large networks.

## 7. Why memory fades: vanishing and exploding gradients

Go back to the product of factors above. If each factor $w\,(1 - h^2)$ is a little smaller than 1, the product shrinks exponentially, like the leaky memory of section 5. After 50 steps almost nothing is left, so the network gets almost no training signal saying "what you saw 50 steps ago mattered". This is the **vanishing gradient** problem, analysed by **Sepp Hochreiter** in his 1991 diploma thesis in Munich and, independently, by **Yoshua Bengio, Patrice Simard and Paolo Frasconi** in 1994 (*Learning long-term dependencies with gradient descent is difficult*).

The next code example follows a single neuron with no new input and multiplies one factor per step back in time, for four different recurrent weights:

```python
import numpy as np

# The error signal sent back k steps is multiplied by w * tanh'(.) once per step.
for w in [0.5, 0.9, 1.5, 3.0]:
    h, factor, report = 0.1, 1.0, []
    for step in range(1, 51):
        h = np.tanh(w * h)                  # the neuron, with no new input
        factor *= w * (1 - h ** 2)          # one factor per step back in time
        if step in (1, 10, 50):
            report.append(f'{factor:9.2e}')
    print(f'w = {w}: after 1, 10, 50 steps the signal is multiplied by', *report)
```

Output:

```text
w = 0.5: after 1, 10, 50 steps the signal is multiplied by  4.99e-01  9.73e-04  8.85e-16
w = 0.9: after 1, 10, 50 steps the signal is multiplied by  8.93e-01  3.36e-01  4.94e-03
w = 1.5: after 1, 10, 50 steps the signal is multiplied by  1.47e+00  1.23e-01  8.60e-18
w = 3.0: after 1, 10, 50 steps the signal is multiplied by  2.75e+00  2.03e-11  4.87e-72
```

With $w = 0.5$ the signal is smaller than a millionth after 50 steps. With $w = 0.9$, the neuron's state drifts towards 0, where the slope of tanh is about 1, so the factor is about 0.9 per step and the product after 50 steps is close to $0.9^{50} \approx 0.005$. The surprise is the large weights. You might expect $w = 1.5$ or $w = 3$ to make the signal **grow**, but it still vanishes, even faster. The reason is the tanh: with a large weight the neuron is pushed towards -1 or +1, where the tanh is flat (it **saturates**) and its slope $1 - h^2$ is close to 0. A saturated neuron passes almost no gradient, whatever its weight.

With many neurons, the factor at each step is a matrix (the recurrent weights times the slopes), and what matters is how much that matrix stretches or shrinks vectors when it is applied again and again. For a linear network, this is set by the largest **eigenvalue** of $W_h$ (its absolute value is called the *spectral radius*). The code rescales a random $20 \times 20$ matrix so that its largest eigenvalue has size 0.8, 1.0 or 1.2, and sends an error signal back 40 steps:

```python
import numpy as np

# With many neurons the factor is a matrix; its biggest eigenvalue decides.
rng = np.random.default_rng(1)
W = rng.normal(size=(20, 20))
radius = np.abs(np.linalg.eigvals(W)).max()

for r in [0.8, 1.0, 1.2]:
    Wh = W * (r / radius)                  # rescale so the biggest |eigenvalue| is r
    g = np.ones(20)                        # an error signal at the last step
    sizes = []
    for k in range(1, 41):
        g = g @ Wh.T                       # one step back (linear network, no tanh)
        if k in (10, 20, 40):
            sizes.append(f'{np.linalg.norm(g):10.3g}')
    print(f'largest eigenvalue {r}: size of the signal after 10, 20, 40 steps', *sizes)
```

Output:

```text
largest eigenvalue 0.8: size of the signal after 10, 20, 40 steps       0.11     0.0163   0.000182
largest eigenvalue 1.0: size of the signal after 10, 20, 40 steps       1.02       1.41       1.37
largest eigenvalue 1.2: size of the signal after 10, 20, 40 steps       6.32       54.1   2.02e+03
```

Below 1 the signal **vanishes**; above 1 it **explodes**, growing by thousands within 40 steps; only right at 1 does it stay roughly the same size. Exploding gradients are the easier problem to fix. The standard remedy, popularised by Razvan Pascanu, Tomas Mikolov and Yoshua Bengio (2013), is **gradient clipping**: if the gradient is longer than some maximum, shrink it to that length before taking the step, keeping its direction:

```python
import numpy as np

def clip(grad, max_norm=5.0):
    norm = np.linalg.norm(grad)
    return grad * (max_norm / norm) if norm > max_norm else grad

for g in [np.array([0.3, -0.4]), np.array([300.0, -400.0])]:
    c = clip(g)
    print(f'gradient {g} (length {np.linalg.norm(g):6.1f}) -> {np.round(c, 2)} (length {np.linalg.norm(c):.1f})')
```

Output:

```text
gradient [ 0.3 -0.4] (length    0.5) -> [ 0.3 -0.4] (length 0.5)
gradient [ 300. -400.] (length  500.0) -> [ 3. -4.] (length 5.0)
```

A small gradient passes through unchanged; a huge one keeps its direction but is cut down to length 5. Clipping stops a single bad step from throwing the weights far away, but it cannot rescue a gradient that has **vanished**: there is nothing to scale up. For that, the network itself had to change.

Notice that the vanishing gradient is a problem of **learning**, not of storage. A network can, in principle, hold information for a long time (a neuron with a recurrent weight close to 1 does), but gradient descent struggles to *discover* weights that do so, because the signal that would teach it is too weak by the time it reaches the early steps.

## 8. The LSTM and the GRU: memories with gates

In 1997 **Sepp Hochreiter and Jürgen Schmidhuber** introduced the **long short-term memory (LSTM)**. Its central idea is a **cell** $c_t$ whose content is carried forward by **adding**, not by being squashed and multiplied at every step. Around the cell sit **gates**, small sigmoid units with values between 0 and 1 that act as soft switches:

$$
\begin{aligned}
i_t &= \sigma(\cdot) && \text{input gate: how much new content to write}\\
f_t &= \sigma(\cdot) && \text{forget gate: how much old content to keep}\\
o_t &= \sigma(\cdot) && \text{output gate: how much of the cell to show}\\
g_t &= \tanh(\cdot) && \text{the candidate new content}\\
c_t &= f_t\, c_{t-1} + i_t\, g_t, \qquad h_t = o_t \tanh(c_t)
\end{aligned}
$$

Each $(\cdot)$ is a weighted sum of the input $x_t$ and the previous output $h_{t-1}$, with its own weights. The forget gate was not in the 1997 paper; **Felix Gers, Jürgen Schmidhuber and Fred Cummins** added it in 2000 (*Learning to forget*), and it is part of every LSTM used today.

Why does this help? Look at how the cell depends on its past: $\partial c_t / \partial c_{t-1} = f_t$. Going back many steps multiplies only the **forget gates**, with no weight matrix and no tanh slope in between. If the network learns to keep its forget gate near 1 while something needs remembering, the signal can travel back over many steps almost undamaged. Here is one LSTM unit with hand-set weights that stores a value at step 1 and then just holds it:

```python
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

# One LSTM unit with hand-set weights. Input: a 'store' signal s and a value v.
# The input gate opens only when s = 1; the forget gate stays almost fully open.
def lstm_step(c, h, s, v):
    i = sigmoid(10 * s - 5)        # input gate: write only on 'store'
    f = sigmoid(4.0)               # forget gate: keep about 98% per step
    o = sigmoid(2.0)               # output gate: mostly open
    g = np.tanh(2 * v)             # the candidate content
    c = f * c + i * g              # ADD to the cell instead of overwriting it
    h = o * np.tanh(c)
    return c, h, f

c, h, keep = 0.0, 0.0, 1.0
for t in range(1, 31):
    s, v = (1, 0.8) if t == 1 else (0, 0.0)   # store 0.8 at step 1, then silence
    c, h, f = lstm_step(c, h, s, v)
    if t > 1:
        keep *= f                  # d c_t / d c_1 is just the product of forget gates
    if t in (1, 2, 10, 30):
        print(f'step {t:2d}: cell = {c:.3f}, output h = {h:.3f}, signal kept since step 1 = {keep:.3f}')
```

Output:

```text
step  1: cell = 0.915, output h = 0.637, signal kept since step 1 = 1.000
step  2: cell = 0.899, output h = 0.630, signal kept since step 1 = 0.982
step 10: cell = 0.778, output h = 0.574, signal kept since step 1 = 0.849
step 30: cell = 0.541, output h = 0.435, signal kept since step 1 = 0.591
```

With the forget gate at $\sigma(4) \approx 0.982$, about 59% of the signal is still there after 30 steps, and about 40% would be left after 50 ($0.982^{50} \approx 0.40$). Compare this with the plain neuron above, whose signal was down to 0.005 after 50 steps even with its best weight. The gates themselves are learned, so the network decides from the data when to write, when to hold and when to clear.

A simpler gated unit, the **gated recurrent unit (GRU)**, was proposed by **Kyunghyun Cho** and colleagues in 2014. It has no separate cell; an **update gate** $z_t$ blends the old state with a new candidate, $h_t = (1 - z_t)\, h_{t-1} + z_t\, \tilde h_t$, and a **reset gate** decides how much of the past the candidate may use. Here is one GRU unit stepping through six inputs:

```python
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

# A GRU step for one unit: the update gate z blends old memory and a new candidate.
def gru_step(h, x, wz=(3.0, -1.0), wr=(1.0, 1.0), wc=(2.0, 1.0)):
    z = sigmoid(wz[0] * x + wz[1] * h)          # how much to update
    r = sigmoid(wr[0] * x + wr[1] * h)          # how much of the past to use
    cand = np.tanh(wc[0] * x + wc[1] * r * h)   # the proposed new memory
    return (1 - z) * h + z * cand, z

h = 0.0
for t, x in enumerate([1.0, 0.0, 0.0, 0.0, -1.0, 0.0], start=1):
    h, z = gru_step(h, x)
    print(f'step {t}: input {x:+.0f}, update gate {z:.2f}, memory {h:+.3f}')
```

Output:

```text
step 1: input +1, update gate 0.95, memory +0.918
step 2: input +0, update gate 0.29, memory +0.821
step 3: input +0, update gate 0.31, memory +0.727
step 4: input +0, update gate 0.33, memory +0.638
step 5: input -1, update gate 0.03, memory +0.598
step 6: input +0, update gate 0.35, memory +0.516
```

When an input arrives, the update gate opens (0.95) and the memory jumps. In the quiet steps the gate is about 0.3, so the memory changes only slowly. At step 5 the negative input happens to close the gate almost completely (0.03), so the unit mostly ignores that input and keeps what it had. Which inputs get written in and which are ignored is exactly what training adjusts. LSTMs and GRUs usually perform similarly; the GRU has fewer weights.

## 9. Recurrent networks and the mind

RNNs are not only an engineering tool. They are among the oldest and most used **models of cognition and of the brain**.

**Working memory.** In 1956 **George Miller** wrote about *the magical number seven, plus or minus two*, the limited number of items people can hold in mind at once, and in 1974 **Alan Baddeley and Graham Hitch** proposed their multi-component model of **working memory**. In the brain, **Joaquín Fuster and Garrett Alexander** (1971) and later **Shintaro Funahashi, Charles Bruce and Patricia Goldman-Rakic** (1989) recorded neurons in the prefrontal cortex of monkeys that kept firing during a delay, after a cue had disappeared and before the animal had to respond. That **persistent activity** looks very much like Hebb's reverberation, and like the hidden state of an RNN holding a symbol over a delay, the task of section 6 of the tutorial. RNNs with attractors are standard models of how such activity could be kept stable.

**Sequential action.** **Matthew Botvinick and David Plaut** (2004, *Psychological Review*) trained a simple recurrent network to perform everyday routines such as making coffee and tea, step by step. Adding noise to its hidden state produced errors resembling those of people who are distracted, and of patients with certain kinds of brain damage, such as skipping or repeating a step. The network had no explicit list of steps; the sequence lived in its recurrent dynamics.

**Trained networks as models of cortex.** A newer approach trains an RNN on the same task as an animal and then compares the network with the brain. **Valerio Mante, David Sussillo, Krishna Shenoy and William Newsome** (2013, *Nature*) trained monkeys and an RNN on a task in which the same visual stimulus had to be judged by its motion or by its colour, depending on context. The trained network and the monkeys' prefrontal neurons showed strikingly similar population dynamics. Sussillo and Omri Barak (2013) showed how to "open the black box" of such networks by finding their fixed points, much as you looked inside the hidden states with PCA in section 4 of the tutorial. Guangyu Robert Yang and colleagues (2019, *Nature Neuroscience*) trained one network on many cognitive tasks at once and found clusters of units specialised for different kinds of computation.

**Fixed random networks.** A different family of models, **echo state networks** (Herbert Jaeger, 2001) and **liquid state machines** (Wolfgang Maass, Thomas Natschläger and Henry Markram, 2002), keeps the recurrent weights random and fixed and trains only the output weights. The rich "echoes" of past inputs in the random network are enough for many tasks, and this avoids backpropagation through time altogether. Some researchers see this as closer to how parts of the brain might work.

## 10. From RNNs to transformers, and back

LSTMs powered a wave of applications in the 2010s. **Alex Graves, Abdel-rahman Mohamed and Geoffrey Hinton** (2013) used deep LSTMs for speech recognition; **Ilya Sutskever, Oriol Vinyals and Quoc Le** (2014) used one LSTM to read a sentence in one language and another to write it in another language (*sequence to sequence learning*); in 2016 Google's translation service switched to an LSTM-based system. Andrej Karpathy's 2015 blog post *The unreasonable effectiveness of recurrent neural networks*, which showed character-level LSTMs writing fake Shakespeare and fake computer code, introduced many people to the field.

The weak point of the sequence-to-sequence approach was that the whole input sentence had to be squeezed into one final hidden state. In 2014 **Dzmitry Bahdanau, Kyunghyun Cho and Yoshua Bengio** let the network **look back** at all the hidden states of the input, weighting them by relevance: the first **attention** mechanism in translation. Three years later the transformer (Tutorial 19) dropped the recurrence altogether. Because a transformer looks at all words at once, it can be trained in parallel on enormous amounts of text, while an RNN must process a sequence one step after another. Transformers have replaced RNNs in most language applications.

The story is not over. Recurrent networks remain central to modelling time series, to real-time settings such as decoding signals from the brain as they arrive, and to computational models of memory. Recent "state-space" models, such as **Mamba** (Albert Gu and Tri Dao, 2023), revisit the idea of a hidden state updated step by step, designed so that it can be trained efficiently, because a fixed-size memory makes generating long sequences cheaper than attending to everything that came before.

## 11. Limitations to keep in mind

- **A fixed-size memory.** Everything the network knows about the past must fit in the hidden state. A long, detailed history has to be compressed, and something is lost.
- **Slow to train on long sequences.** Steps must be computed one after another, and the gradient has to travel back through all of them.
- **Hard to learn long delays**, for plain RNNs especially, because of the vanishing gradient. Gating helps a great deal but does not remove the problem completely.
- **Hard to interpret.** The hidden state is a vector of numbers with no labels. Tools such as PCA and fixed-point analysis help, but understanding what a trained network does takes real work.
- **A model is not a mind.** An RNN that reproduces a pattern in human data shows that the pattern *can* arise from prediction and a recurrent memory. It does not show that people learn in the same way. Elman was careful about this, and so should we be.

## 12. The tools

You build the RNN in NumPy with a `for` loop over time steps: at each step, `h = np.tanh(x_t @ Wx + h @ Wh + b)`. In the optional section 9 of the tutorial, PyTorch's `nn.RNN` and `nn.LSTM` run that loop for you, and autograd performs backpropagation through time. One detail catches many people: PyTorch's recurrent layers expect the time axis **first**, with shape (steps, sequences, features), unless you pass `batch_first=True`. In NumPy we store a batch of sequences with shape `(sequences, steps, symbols)`, so that `X[:, t]` is step $t$ of every sequence.

## 13. Getting ready for the practice exercise

The exercise changes the tutorial's experiments one thing at a time and asks you to follow the memory by hand. Here are the techniques it uses, shown on **different** examples. None of these are the exercise's answers.

**One-hot coding and lookup tables.** Each symbol becomes a vector with a single 1. A dictionary maps each symbol to its position, and rows of an identity matrix give the vectors. If you change the list of symbols, you must **rebuild** the dictionary too, or the old positions will be wrong and the vectors too short:

```python
import numpy as np

SYMBOLS = ['x', 'y', 'z']
POS = {s: i for i, s in enumerate(SYMBOLS)}
print(np.eye(len(SYMBOLS))[[POS[s] for s in 'zyx']])

SYMBOLS = SYMBOLS + ['w']                      # a new symbol...
POS = {s: i for i, s in enumerate(SYMBOLS)}    # ...so rebuild the lookup
print(np.eye(len(SYMBOLS))[[POS[s] for s in 'wx']])
```

Output:

```text
[[0. 0. 1.]
 [0. 1. 0.]
 [1. 0. 0.]]
[[0. 0. 0. 1.]
 [1. 0. 0. 0.]]
```

**Surprise and guessing.** If the next item is one of $n$ equally likely options, the best any learner can do is to give each option probability $1/n$, and its surprise is then $-\log(1/n) = \log n$, whatever actually comes. A learner that is confident and right is less surprised:

```python
import numpy as np

for n in [2, 5, 10]:
    print(f'{n:2d} equally likely options: best possible surprise = log({n}) = {np.log(n):.2f}')

# A predictor that is not yet sure: probabilities for 5 options when the truth is option 0
for p in [np.array([0.2, 0.2, 0.2, 0.2, 0.2]), np.array([0.6, 0.1, 0.1, 0.1, 0.1])]:
    print('prediction', p, '-> surprise at option 0:', round(-np.log(p[0]), 2))
```

Output:

```text
 2 equally likely options: best possible surprise = log(2) = 0.69
 5 equally likely options: best possible surprise = log(5) = 1.61
10 equally likely options: best possible surprise = log(10) = 2.30
prediction [0.2 0.2 0.2 0.2 0.2] -> surprise at option 0: 1.61
prediction [0.6 0.1 0.1 0.1 0.1] -> surprise at option 0: 0.51
```

To judge a trained network, compare its average surprise at a kind of item with these values: if it is close to $\log n$, the network is guessing among $n$ options, which is the best possible when those options really are equally likely. Then ask: how many options are equally likely at that point of the stream?

**A recurrent step by hand.** Each step combines the new input and the old state: $h_t = \tanh(x_t W_x + h_{t-1} W_h + b)$. Print the two parts separately so you can follow every number. Here are two steps for a network with **three** input symbols and **two** hidden neurons (different numbers and a different sequence from the exercise):

```python
import numpy as np

Wx = np.array([[ 0.3, 0.0],     # symbol 0 -> 2 neurons
               [-0.6, 0.4],     # symbol 1
               [ 0.0, 1.0]])    # symbol 2
Wh = np.array([[0.2, -0.5],
               [0.7,  0.1]])
b = np.zeros(2)

h = np.zeros(2)                                  # empty memory
for x in [np.array([0, 0, 1]), np.array([0, 1, 0])]:
    from_input, from_memory = x @ Wx, h @ Wh
    h = np.tanh(from_input + from_memory + b)
    print('from input:', from_input, ' from memory:', np.round(from_memory, 3), ' new state:', np.round(h, 3))

seq = np.array([[[0, 0, 1], [0, 1, 0]]])        # the same 2 steps as one array
print('shape (sequences, steps, symbols):', seq.shape)
```

Output:

```text
from input: [0. 1.]  from memory: [0. 0.]  new state: [0.    0.762]
from input: [-0.6  0.4]  from memory: [0.533 0.076]  new state: [-0.067  0.443]
shape (sequences, steps, symbols): (1, 2, 3)
```

At the first step the memory is empty, so only the input counts. At the second, the memory adds (0.533, 0.076) to what the input brings. That second term is the only way the past enters the present. To check a hand calculation against a function, put the sequence into an array of shape `(sequences, steps, symbols)` as in the last line, and compare with `np.allclose`.

**Averaging over random starts.** A network's result depends on its random starting weights. When you train several networks from different seeds, report each result **and** their mean (`.mean()`), and compare the mean with chance. Here are made-up results for two settings:

```python
import numpy as np

# Pretend these are the recalls of 4 networks trained from different random starts.
results = {'setting A': np.array([0.36, 0.31, 0.40, 0.33]),
           'setting B': np.array([0.35, 0.30, 0.34, 0.37])}
chance = 1 / 3
for name, r in results.items():
    print(f'{name}: each = {r}, mean = {r.mean():.3f}, mean - chance = {r.mean() - chance:+.3f}')
```

Output:

```text
setting A: each = [0.36 0.31 0.4  0.33], mean = 0.350, mean - chance = +0.017
setting B: each = [0.35 0.3  0.34 0.37], mean = 0.340, mean - chance = +0.007
```

Both means are within a few hundredths of chance (1/3), so neither setting has learned much. A difference of 0.01 between two such means is smaller than the spread between seeds, so it should not be taken as a real difference. When you compare networks of different sizes, think about two separate things: how much the network could **store**, and whether training can **find** weights that store it (section 7).

**Window length and slow patterns.** A network trained on windows of $T$ steps only ever sees $T$ consecutive values at a time. For a sine wave, the **period** is the number of steps one full cycle takes. It helps to work out what fraction of a cycle fits in one window:

```python
import numpy as np

t = np.arange(60)
wave = np.sin(2 * np.pi * t / 16)      # period 16: repeats every 16 steps
print(np.round(wave[[0, 4, 8, 12, 16, 20]], 2) + 0.0)
for window in [10, 16, 40]:
    print(f'a window of {window} steps sees {window / 16:.2f} of one cycle')
```

Output:

```text
[ 0.  1.  0. -1.  0.  1.]
a window of 10 steps sees 0.62 of one cycle
a window of 16 steps sees 1.00 of one cycle
a window of 40 steps sees 2.50 of one cycle
```

**Counting weights.** To count a network's learned numbers, write the shape of each array, multiply to get its size, and add them up; then check with `sum(p.size for p in params)`. Here it is for a **different** network from the exercise's: an MLP that reads a fixed window of 5 symbols, with separate weights for every position, and predicts the next symbol:

```python
import numpy as np

# A different network: an MLP that reads a fixed window of 5 symbols (4 possible symbols),
# has 10 hidden neurons and predicts the next symbol. No recurrence, no sharing.
window, symbols, hidden = 5, 4, 10
rng = np.random.default_rng(0)
params = [rng.normal(size=(window * symbols, hidden)),   # W1: every position has its own weights
          np.zeros(hidden),                              # b1
          rng.normal(size=(hidden, symbols)),            # W2
          np.zeros(symbols)]                             # b2
by_hand = window * symbols * hidden + hidden + hidden * symbols + symbols
print('by hand :', by_hand)
print('by .size:', sum(p.size for p in params))
for window in [5, 20, 100]:
    print(f'window {window:3d}: {window * symbols * hidden + hidden + hidden * symbols + symbols} numbers')
```

Output:

```text
by hand : 254
by .size: 254
window   5: 254 numbers
window  20: 854 numbers
window 100: 4054 numbers
```

Because this MLP has separate weights for each position in its window, its count grows with the window length. Ask yourself which arrays of an RNN would grow if the sequences got longer, and what happens to that count when the same weights are used at every step.

**Explaining in your own words.** Say what the network carries from one item to the next, what it predicts, why some items are predictable and others are not, and what happens to things it saw long ago. A friend should be able to follow it without any formula.

## Key ideas

- Behaviour unfolds in time, and order matters (Lashley, 1951). A recurrent network reads a sequence step by step and keeps a **hidden state**, its memory.
- The idea of memory as activity in loops goes back to Hebb (1949) and Hopfield (1982); Jordan (1986) and Elman (1990) built the recurrent networks used today.
- Trained only to predict the next letter, Elman's network discovered word boundaries and word categories; 8-month-old infants track similar transitional probabilities (Saffran et al., 1996).
- The **same weights** are used at every step, so the number of learned numbers does not depend on the length of the sequence.
- **Backpropagation through time** unrolls the network; the error is multiplied by one factor per step on its way back, so gradients **vanish** (or explode) over long delays. Saturated tanh units make vanishing worse; clipping fixes exploding but not vanishing.
- The **LSTM** (Hochreiter & Schmidhuber, 1997) and the **GRU** (Cho et al., 2014) carry memory forward by adding, controlled by gates, so information and gradients survive many steps.
- RNNs model working memory, sequential action and cortical dynamics; in language they were overtaken by transformers, which grew out of attention added to RNNs.

## Further reading

- Elman, J. L. (1990). Finding structure in time. *Cognitive Science*, 14, 179–211. https://doi.org/10.1207/s15516709cog1402_1
- Saffran, J. R., Aslin, R. N., & Newport, E. L. (1996). Statistical learning by 8-month-old infants. *Science*, 274, 1926–1928. https://doi.org/10.1126/science.274.5294.1926
- Hochreiter, S., & Schmidhuber, J. (1997). Long short-term memory. *Neural Computation*, 9, 1735–1780. https://doi.org/10.1162/neco.1997.9.8.1735
- Hopfield, J. J. (1982). Neural networks and physical systems with emergent collective computational abilities. *PNAS*, 79, 2554–2558. https://doi.org/10.1073/pnas.79.8.2554
- Bengio, Y., Simard, P., & Frasconi, P. (1994). Learning long-term dependencies with gradient descent is difficult. *IEEE Transactions on Neural Networks*, 5, 157–166.
- Lashley, K. S. (1951). The problem of serial order in behavior. In L. A. Jeffress (Ed.), *Cerebral Mechanisms in Behavior*. Wiley.
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*, chapter 10, *Sequence modeling: recurrent and recursive nets*. MIT Press. Free online: https://www.deeplearningbook.org/
- Olah, C. (2015). Understanding LSTM networks. https://colah.github.io/posts/2015-08-Understanding-LSTMs/
- PyTorch documentation for `nn.RNN`: https://pytorch.org/docs/stable/generated/torch.nn.RNN.html
