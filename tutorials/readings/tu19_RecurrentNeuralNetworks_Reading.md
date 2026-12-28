*Reading for Tutorial 19: Neural networks IV, recurrent networks. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Neural Networks IV: Networks with a Memory

Much of what psychologists study unfolds in time: speech, reading, sequences of choices, a series of reaction times. To understand the fifth word of a sentence you need to remember the first four. In Tutorial 19 you build a **recurrent neural network (RNN)**, a network that reads a sequence one step at a time and carries a memory, its **hidden state**, from one step to the next. You repeat a famous experiment by Jeffrey Elman, watch the memory fade, and meet the **LSTM**, the gated memory that fixed the problem. This reading gives the background.

## Memory as reverberation

The idea that memory could be kept alive by activity circulating in loops of neurons is old. In *The Organization of Behavior* (1949), the psychologist **Donald Hebb** proposed that a thought or short-term memory is held by activity **reverberating** in closed loops of neurons, which he called *cell assemblies*. (The same book contains the famous learning rule often summarised as "neurons that fire together wire together".)

In 1982 the physicist **John Hopfield** showed that a network with recurrent connections can store patterns and recall a whole pattern from a part of it, like remembering a song from its first notes. Hopfield shared the 2024 Nobel Prize in Physics with Geoffrey Hinton for foundational work on artificial neural networks.

## Jordan, Elman and the PDP group

The recurrent networks used today descend from models built by cognitive scientists. **Michael Jordan** (1986) and **Jeffrey Elman** (1990), both working with the Parallel Distributed Processing group at UC San Diego, built networks that fed their own activity back as input at the next step. Elman's version, the **simple recurrent network**, copies the hidden layer into a set of "context units" that are read together with the next input. This is the network of Tutorial 19.

In *Finding structure in time* (1990, *Cognitive Science*), Elman trained his network on a continuous stream of letters with no spaces between words, asking it only to predict the next letter. The network's **error** (its surprise) was high at the start of each word and dropped inside the word. Word boundaries appeared on their own, from nothing but the statistics of the stream. In a second experiment, trained on simple sentences, the network's hidden states grouped words into nouns and verbs, and animate and inanimate nouns, although it had never been told about grammar. It became one of the most cited papers in cognitive science.

## The infant connection

Six years later, **Jenny Saffran, Richard Aslin and Elissa Newport** (1996, *Science*) showed that 8-month-old infants do something similar. After two minutes of listening to a continuous stream of made-up words (such as *bidaku* and *padoti*) with no pauses, the infants listened differently to the "words" than to syllable sequences that crossed word boundaries. Within a word, each syllable strongly predicts the next; across a boundary, it doesn't. The infants used these **transitional probabilities** to find words. This line of research on **statistical learning** goes back to Arthur Reber's artificial grammars (1967) and is still very active in psycholinguistics.

## Training through time, and why memory fades

An RNN uses the **same weights at every step**. To train it, you "unroll" it into one long network with one copy of the layer per time step and apply backpropagation, an approach called **backpropagation through time** (described by Rumelhart, Hinton and Williams in 1986 and set out in detail by Paul Werbos in 1990).

There is a problem. The error signal that travels back from step 100 to step 1 is multiplied by the same weights, and by the slope of the tanh, at every step. If those factors are smaller than 1, the signal shrinks exponentially, so the network cannot learn that something early mattered for something much later. This is the **vanishing gradient** problem, analysed by **Sepp Hochreiter** in his 1991 diploma thesis and by **Yoshua Bengio, Patrice Simard and Paolo Frasconi** in 1994. (If the factors are larger than 1, the signal can explode instead.)

## The LSTM: a memory with gates

In 1997 **Sepp Hochreiter and Jürgen Schmidhuber** introduced the **long short-term memory (LSTM)**. Its core is a **cell** whose content is carried forward by *adding*, not by repeated multiplication, so information and gradients can survive many steps. **Gates**, small sigmoid units with values between 0 and 1, decide what to write into the cell, what to read out, and (after Felix Gers, Jürgen Schmidhuber and Fred Cummins added it in 2000) what to **forget**. A simpler gated unit, the **GRU**, was proposed by Kyunghyun Cho and colleagues in 2014.

LSTMs powered speech recognition and machine translation in the 2010s. Then **attention**, first added to recurrent networks by Bahdanau, Cho and Bengio in 2014, led to the transformer (Tutorial 20), which has replaced RNNs in most language applications. RNN ideas remain central to models of time series and to computational models of working memory.

## The tools

You build the RNN in NumPy with a `for` loop over time steps: at each step, `h = np.tanh(x_t @ Wx + h @ Wh + b)`. In PyTorch (section 9), `nn.RNN` and `nn.LSTM` run that loop for you, and autograd performs backpropagation through time. One detail catches many people: PyTorch's recurrent layers expect the time axis first unless you pass `batch_first=True`.

## More code examples

**Transitional probabilities, as an infant might count them.** A syllable stream built from three made-up words. Counting which syllable follows which gives high probabilities inside words and low ones across word boundaries. The "surprise" $-\log p$ is low inside words and high at the boundaries, the same pattern Elman's network found.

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

for a, b in [('tu', 'pi'), ('pi', 'ro'), ('ro', 'go'), ('ro', 'bi')]:
    p = p_next(a, b)
    print(f'P({b} | {a}) = {p:.2f}   surprise = {0.0 - np.log(p):.2f}')
```

**The simplest memory: a leaky average.** A single number that is updated with each new input, keeping a fraction of its old value, already remembers the past. Notice how a single input fades away step by step. An RNN's hidden state is a learned, multi-dimensional version of this.

```python
import numpy as np

inputs = np.zeros(10); inputs[0] = 1.0     # one event, then nothing
keep = 0.6
m = 0.0
for t, x in enumerate(inputs):
    m = keep * m + x
    print(f'step {t}: memory = {m:.3f}')
```

**Watching a gradient vanish.** Backpropagation through time multiplies one factor per step. With a recurrent weight of 0.9 and the slope of the tanh (at most 1), the product falls quickly toward 0. Try a recurrent weight of 1.5 to see the opposite problem.

```python
import numpy as np

w = 0.9
h, factor = 0.5, 1.0
for step in range(1, 51):
    h = np.tanh(w * h + 0.3)
    factor *= w * (1 - h ** 2)        # derivative of this step with respect to the previous h
    if step in (1, 5, 10, 25, 50):
        print(f'after {step:2d} steps the signal is multiplied by {factor:.2e}')
```

**A gate is a soft switch.** An LSTM's forget gate multiplies the cell content by a number between 0 and 1. Close to 1, the memory is kept almost unchanged for many steps; at 0.5, it is gone within a few.

```python
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

for gate_input in [5.0, 0.0]:
    f = sigmoid(gate_input)
    cell = 1.0
    for _ in range(20):
        cell = f * cell              # no new input, only forgetting
    print(f'forget gate {f:.3f}: after 20 steps the cell holds {cell:.3f}')
```

## Getting ready for the in-class exercise

**One-hot coding and lookup tables.** Each letter becomes a vector with a single 1. A dictionary maps each letter to its position, and rows of an identity matrix give the vectors. If you change the list of symbols, you must **rebuild** the dictionary too, or old positions will be wrong:

```python
import numpy as np

SYMBOLS = ['x', 'y', 'z']
POS = {s: i for i, s in enumerate(SYMBOLS)}
print(np.eye(len(SYMBOLS))[[POS[s] for s in 'zyx']])

SYMBOLS = SYMBOLS + ['w']                      # a new symbol...
POS = {s: i for i, s in enumerate(SYMBOLS)}    # ...so rebuild the lookup
print(np.eye(len(SYMBOLS))[[POS[s] for s in 'wx']])
```

**Surprise and guessing.** If the next item is one of $n$ equally likely options, the best possible prediction gives each probability $1/n$, and the surprise is $-\log(1/n) = \log n$. More equally likely options mean more surprise. Compare a network's surprise with this value to tell whether it has learned everything that *can* be predicted:

```python
import numpy as np

for n in [2, 5, 10]:
    print(f'{n:2d} equally likely options: surprise = log({n}) = {np.log(n):.2f}')
```

**A recurrent step by hand.** Each step combines the new input and the old state: $h_t = \tanh(x_t W_x + h_{t-1} W_h + b)$. Print the two parts separately so you can follow every number. Here is one step for a network with **three** input symbols and **one** hidden neuron (different numbers from the exercise):

```python
import numpy as np

Wx = np.array([[0.2], [-0.4], [1.0]])   # 3 symbols -> 1 neuron
Wh = np.array([[0.5]])
b = np.zeros(1)
h = np.array([0.3])                     # the previous state
x = np.array([0, 0, 1])                 # the third symbol

from_input, from_memory = x @ Wx, h @ Wh
print('from input :', from_input, ' from memory:', from_memory)
print('new state  :', np.tanh(from_input + from_memory + b))
```

Sequences for a whole network are usually stored with shape `(sequences, steps, symbols)`; a single sequence of 3 steps becomes shape `(1, 3, symbols)` with `x[None]` or `np.array([seq])`.

**Bigger is not always longer.** Adding neurons gives the network more room to *store* things, but it does not change the fact that the training signal is multiplied once per step on its way back. When you test bigger networks, think about which of these two limits you are pushing against. With several random starts, report each result **and** their mean (`.mean()`), and compare the mean with chance.

**Window length and slow patterns.** A network trained on windows of $T$ steps never sees anything longer than $T$ steps. A pattern that takes longer than the window to repeat is hard to learn from such windows. For a sine wave, the **period** is the number of steps one full cycle takes:

```python
import numpy as np

t = np.arange(40)
wave = np.sin(2 * np.pi * t / 16)      # period 16: repeats every 16 steps
print(np.round(wave[[0, 4, 8, 12, 16, 20]], 2) + 0.0)
print('a window of 10 steps sees', 10 / 16, 'of one cycle')
```

**Counting shared weights.** Because an RNN uses the same matrices at every step, its parameter count does not depend on the sequence length. Write the shape of each array, multiply to get its size, and add them up; check with `sum(p.size for p in params)`. Then imagine a network with separate weights for every step: its count would be multiplied by the number of steps.

**Explaining in your own words.** Say what the network carries from one item to the next, what it predicts, why some items are predictable and others are not, and what happens to things it saw long ago.

## Key ideas

- A recurrent network reads a sequence step by step and keeps a hidden state, its memory (Hebb's reverberation, Hopfield, Jordan, Elman).
- Trained only to predict the next letter, Elman's network discovered word boundaries; infants use similar transitional probabilities (Saffran et al., 1996).
- The same weights are used at every step, so the number of parameters does not depend on sequence length.
- Backpropagation through time multiplies one factor per step, so gradients vanish (or explode) over long delays.
- The LSTM's additive cell and gates (input, output, forget) let information survive many steps.
- RNNs were overtaken in language by transformers, but remain important models of time and memory.

## Further reading

- Elman, J. L. (1990). Finding structure in time. *Cognitive Science*, 14, 179–211. https://doi.org/10.1207/s15516709cog1402_1
- Saffran, J. R., Aslin, R. N., & Newport, E. L. (1996). Statistical learning by 8-month-old infants. *Science*, 274, 1926–1928. https://doi.org/10.1126/science.274.5294.1926
- Hochreiter, S., & Schmidhuber, J. (1997). Long short-term memory. *Neural Computation*, 9, 1735–1780. https://doi.org/10.1162/neco.1997.9.8.1735
- Hopfield, J. J. (1982). Neural networks and physical systems with emergent collective computational abilities. *PNAS*, 79, 2554–2558. https://doi.org/10.1073/pnas.79.8.2554
- Olah, C. (2015). Understanding LSTM networks. https://colah.github.io/posts/2015-08-Understanding-LSTMs/
- PyTorch documentation for `nn.RNN`: https://pytorch.org/docs/stable/generated/torch.nn.RNN.html
