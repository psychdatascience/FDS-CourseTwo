*Reading for Tutorial 19: Neural networks V, attention and transformers. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Neural Networks V: Attention, from the Cocktail Party to the Transformer

Large language models such as the GPT family are **transformers**, networks built around a single mechanism called **attention**. In [Tutorial 19](../tu19_Transformers_PreClass.ipynb) you build attention by hand in NumPy, watch the ambiguous word *bank* take on the meaning of its neighbours, and see why a transformer needs to be told the order of the words.

This reading is the long version of the story. It follows the word *attention* from the psychology of listening to the core of modern AI, explains queries, keys, values, multi-head attention and positional encodings a little more slowly than the tutorial can, and connects language models back to psychology: prediction, surprise and reading. It also gives many small NumPy examples, each of which was run, with its printed output shown underneath. The last section, *Getting ready for the in-class exercise*, is the most practical. The whole reading takes about 25 minutes, and the sections can be read separately.

## 1. Attention in psychology

"Everyone knows what attention is," wrote **William James** in *The Principles of Psychology* (1890): "the taking possession by the mind, in clear and vivid form, of one out of what seem several simultaneously possible objects or trains of thought." For the next half-century, though, behaviourist psychology had little to say about it. Attention came back with the cognitive revolution of the 1950s, partly because of practical problems, such as air traffic controllers who had to follow several pilots' voices over the same loudspeaker.

In 1953 the British scientist **Colin Cherry** described the **cocktail party effect**: in a noisy room full of conversations we can follow one voice and tune out the others. He studied it with **dichotic listening**: participants heard a different message in each ear and repeated one of them aloud (*shadowing*). They could report almost nothing about the other message, not even when it switched language, but they noticed when its voice changed from male to female.

Psychologists then argued about **where** selection happens:

- **Donald Broadbent** (1958, *Perception and Communication*) proposed an **early filter**: unattended messages are blocked on the basis of simple physical features, such as which ear they come from or the pitch of the voice.
- **Anne Treisman** (1960s) noticed that the filter leaks: people sometimes notice their own name, or follow a story when it jumps to the unattended ear. She proposed that unattended messages are **attenuated**, turned down rather than switched off, so that very relevant words can still get through.
- **J. Anthony Deutsch and Diana Deutsch** (1963) proposed **late selection**: everything is analysed for meaning, and selection happens only at the point of response.
- **Daniel Kahneman** (*Attention and Effort*, 1973) described attention as a limited **capacity** that can be spread over tasks.
- **Michael Posner** (1980) described visual attention as a **spotlight** that can be moved to a location, even without moving the eyes, and that speeds up processing wherever it points.
- **Anne Treisman and Garry Gelade** (1980) proposed **feature integration theory**: attention is the "glue" that binds colour, shape and location into one object.

Neuroscience followed. **Jeffrey Moran and Robert Desimone** (1985) recorded neurons in a visual area of monkey cortex while two stimuli were inside a neuron's receptive field; the neuron's response was dominated by whichever stimulus the monkey attended, as if the unattended one had been turned down. Desimone and **John Duncan** (1995) summarised such results as **biased competition**: stimuli compete for representation, and attention biases the competition.

Keep two features of this psychological attention in mind, because the transformer's version keeps one and drops the other. First, attention **weights** information: some inputs are turned up, others turned down. Second, attention exists because the brain has **limited capacity**: it selects because it cannot process everything. The transformer keeps the weighting and largely drops the scarcity.

## 2. Words as vectors

To compute with words, a network represents each word as a list of numbers, an **embedding**. The idea that a word's meaning can be captured by numbers has roots in psychology. **Charles Osgood, George Suci and Percy Tannenbaum** (*The Measurement of Meaning*, 1957) had people rate words on many scales such as *good–bad*, *strong–weak* and *active–passive*, and found that three dimensions (evaluation, potency and activity) explain much of the variation.

Learned embeddings rest on a different idea, the **distributional hypothesis**. The linguist **Zellig Harris** (1954) argued that words that occur in similar contexts have similar meanings, and **J. R. Firth** (1957) summarised it as "You shall know a word by the company it keeps." In 1997 **Thomas Landauer and Susan Dumais** published *latent semantic analysis* in *Psychological Review* as a theory of how people could acquire word meanings from text; it built vectors from counts of which words appear in which documents. In 2013 **Tomas Mikolov** and colleagues at Google released **word2vec**, which learned vectors by predicting neighbouring words in billions of words of text, and in 2014 the **GloVe** vectors of Jeffrey Pennington, Richard Socher and Christopher Manning built them from co-occurrence counts.

You can see the distributional idea at work with a six-sentence "corpus". The code counts which words appear within two words of each other (ignoring *the*) and compares the rows of counts with the **cosine similarity**, the dot product divided by the lengths of the two vectors, which is 1 when they point the same way and 0 when they have nothing in common:

```python
import numpy as np

# "You shall know a word by the company it keeps": build word vectors from co-occurrence counts.
corpus = ['the cat drinks milk', 'the dog drinks water', 'the cat chases the dog',
          'the bank pays interest', 'the bank lends money', 'money pays the rent']
vocab = sorted({w for s in corpus for w in s.split()})
idx = {w: i for i, w in enumerate(vocab)}
C = np.zeros((len(vocab), len(vocab)))
for s in corpus:
    words = s.split()
    for i, w in enumerate(words):
        for j in range(max(0, i - 2), min(len(words), i + 3)):   # neighbours within 2 words
            if j != i and words[j] != 'the':           # skip the self-pair and 'the'
                C[idx[w], idx[words[j]]] += 1

def cosine(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

for w1, w2 in [('cat', 'dog'), ('bank', 'money'), ('cat', 'bank'), ('milk', 'water')]:
    print(f'{w1:5s} - {w2:5s}: cosine similarity {cosine(C[idx[w1]], C[idx[w2]]):.2f}')
```

Output:

```text
cat   - dog  : cosine similarity 0.67
bank  - money: cosine similarity 0.58
cat   - bank : cosine similarity 0.00
milk  - water: cosine similarity 0.50
```

*Cat* and *dog* keep similar company (both *drink* and *chase*), and so do *bank* and *money* (both *pay*). *Cat* and *bank* share no neighbours at all. Real embeddings are learned from billions of words and have hundreds of dimensions, but the principle is the same. In the tutorial each word has just two numbers, how much it is about *water* and how much about *money*, so you can see every step.

## 3. Attention arrives in AI

Before transformers, machine translation used recurrent networks (the optional self-study Tutorial 23). In the **sequence-to-sequence** models of **Ilya Sutskever, Oriol Vinyals and Quoc Le** (2014) and of **Kyunghyun Cho** and colleagues (2014), one network read the source sentence word by word into a hidden state, and a second network produced the translation from that state. The whole sentence had to be squeezed into one vector of numbers, and long sentences suffered.

In 2014 **Dzmitry Bahdanau, Kyunghyun Cho and Yoshua Bengio** let the translating network **look back** at the hidden states of all the input words and decide, for each output word, how much to weight each of them. Their attention maps, showing which English words each French word attended to, became a standard way to look inside these models. The weighting was learned from the translation task alone; nobody told the network which words correspond.

In 2017 a team at Google, with **Ashish Vaswani** as first author, published *Attention is all you need*. They dropped the recurrence entirely. The **transformer** is built from attention plus small feed-forward networks, stacked in layers. Because every word can attend to every other word at once, the computation for a whole sentence can run in parallel, which made it possible to train on far more text than recurrent networks could handle. In 2018 came **BERT** (Jacob Devlin and colleagues at Google), trained to fill in words that had been masked out of a sentence, and the first **GPT** (Alec Radford and colleagues at OpenAI), trained to predict the next word. GPT-2 (2019) had 1.5 billion parameters and GPT-3 (2020) 175 billion. Within a few years transformers dominated language, and then spread to images (the *vision transformer*, 2020), speech, and the prediction of protein structure.

## 4. Queries, keys and values

Attention can be understood as a **soft dictionary lookup**. In a Python dictionary you look up a **key** and get back its **value**, all or nothing. In attention, each word sends out a **query** ("what am I looking for?"), compares it with the **key** of every word ("what do I contain?"), and gets back a **mixture of the values** of all the words, weighted by how well each key matched. The tutorial's party analogy says the same thing: every guest decides how much to listen to every other guest, and hears a mixture of their stories.

In symbols, the rows of the matrix $X$ are the word vectors of a sentence. Three learned matrices turn them into queries, keys and values:

$$Q = X W_Q, \qquad K = X W_K, \qquad V = X W_V.$$

Then **scaled dot-product attention** is

$$\text{Attention}(Q, K, V) = \text{softmax}\!\left(\frac{Q K^\top}{\sqrt{d_k}}\right) V,$$

where $d_k$ is the length of the keys and the softmax is applied to each row. Row $i$ of $QK^\top$ holds the dot products of word $i$'s query with every key: the **scores**. The softmax turns each row into **weights** that are positive and add up to 1. Multiplying by $V$ **mixes** the values with those weights. In the tutorial's first sections, $Q = K = V = X$ (no learned matrices); in section 5 the network learns $W_Q$, $W_K$ and $W_V$.

Why separate queries, keys and values? Because what a word is looking for is not the same as what it offers. A pronoun such as *it* might look for a noun; a noun offers its meaning. The example below has three words, hand-set projection matrices, and a **causal mask**, which a next-word model such as GPT needs: a word may attend only to itself and to earlier words, never to the future. The mask sets the scores above the diagonal to minus infinity, so that their weights become exactly 0:

```python
import numpy as np

def softmax_rows(S):
    E = np.exp(S - S.max(axis=1, keepdims=True))
    return E / E.sum(axis=1, keepdims=True)

words = ['she', 'ate', 'it']
X = np.array([[1.0, 0.0, 1.0],      # she
              [0.0, 1.0, 0.0],      # ate
              [1.0, 0.0, 0.0]])     # it
# Hand-set projections (a trained model learns these): queries, keys and values differ.
Wq = np.array([[1, 0], [0, 1], [0, 0]], dtype=float)
Wk = np.array([[1, 0], [0, 1], [1, 0]], dtype=float)
Wv = np.array([[0, 1], [1, 0], [1, 1]], dtype=float)
Q, K, V = X @ Wq, X @ Wk, X @ Wv
d_k = K.shape[1]

S = Q @ K.T / np.sqrt(d_k)                         # scaled dot products
mask = np.triu(np.ones((3, 3), dtype=bool), k=1)   # True above the diagonal = the future
S_causal = np.where(mask, -np.inf, S)
A = softmax_rows(S_causal)
print('attention weights (row = word that listens):')
for w, row in zip(words, A):
    print(f'  {w:4s}', row.round(3))
print('outputs, one row per word:')
print((A @ V).round(3))
```

Output:

```text
attention weights (row = word that listens):
  she  [1. 0. 0.]
  ate  [0.33 0.67 0.  ]
  it   [0.576 0.14  0.284]
outputs, one row per word:
[[1.    2.   ]
 [1.    0.66 ]
 [0.716 1.436]]
```

*She*, the first word, can only attend to itself. *Ate* splits its attention between *she* and itself. *It* attends mostly to *she* (0.576), because with these projections its query matches *she*'s key best. Every row adds up to 1, and the zeros above the diagonal are the mask at work. Each output row is a different mixture of the value vectors.

### Why divide by $\sqrt{d_k}$?

If the numbers in queries and keys are random with variance 1, a dot product of two vectors of length $d$ is a sum of $d$ products, so its variance grows like $d$ and its spread like $\sqrt{d}$. Large scores push the softmax towards putting nearly all the weight on one word, where its gradients are tiny and learning stalls. Dividing by $\sqrt{d}$ keeps the spread of the scores near 1 whatever the length of the vectors:

```python
import numpy as np

rng = np.random.default_rng(0)
for d in [4, 64, 512]:
    q = rng.normal(size=d)
    K = rng.normal(size=(10, d))                  # 10 keys with random numbers
    scores = K @ q
    for name, s in [('unscaled', scores), ('scaled  ', scores / np.sqrt(d))]:
        w = np.exp(s - s.max()); w /= w.sum()
        print(f'd = {d:3d} {name}: std of scores {s.std():6.2f}, largest weight {w.max():.3f}')
```

Output:

```text
d =   4 unscaled: std of scores   0.63, largest weight 0.205
d =   4 scaled  : std of scores   0.31, largest weight 0.150
d =  64 unscaled: std of scores   6.42, largest weight 0.951
d =  64 scaled  : std of scores   0.80, largest weight 0.248
d = 512 unscaled: std of scores  22.56, largest weight 0.750
d = 512 scaled  : std of scores   1.00, largest weight 0.195
```

Without scaling, the spread of the scores grows from 0.6 to over 22 as the vectors get longer, and the softmax becomes very peaked (one weight 0.95 for $d = 64$). With scaling, the spread stays around 1 and the weights stay moderate. This is the "scaled" in *scaled dot-product attention*. In the tutorial the **sharpness** multiplies the scores on purpose, so you can see what happens when attention is made softer or sharper.

## 5. Multi-head attention

One set of weights per word can express only one kind of relation at a time. The original transformer therefore runs several attentions side by side, called **heads**, each with its own $W_Q$, $W_K$ and $W_V$ that project the words into a smaller space. The outputs of the heads are placed side by side (concatenated) and multiplied by one more matrix $W_O$:

$$\text{MultiHead}(X) = [\,\text{head}_1, \dots, \text{head}_h\,]\, W_O, \qquad \text{head}_i = \text{Attention}(X W_Q^{(i)}, X W_K^{(i)}, X W_V^{(i)}).$$

The base model of Vaswani et al. had 8 heads, vectors of length 512, and 6 layers in each of its two halves. In the toy example below, each word has four features, and two hand-set heads look at different ones: head 1 only at *what kind of thing* a word is, head 2 only at its *properties*:

```python
import numpy as np

def softmax_rows(S):
    E = np.exp(S - S.max(axis=1, keepdims=True))
    return E / E.sum(axis=1, keepdims=True)

words = ['red', 'car', 'blue', 'bike']
X = np.array([[1, 0, 1, 0],     # dims: (is colour, is vehicle, reddish, motorised)
              [0, 1, 1, 1],
              [1, 0, 0, 0],
              [0, 1, 0, 0]], dtype=float)
# Head 1 compares the "kind" dimensions, head 2 the "property" dimensions.
heads = {'head 1 (kind)    ': np.array([[1, 0], [0, 1], [0, 0], [0, 0]], dtype=float),
         'head 2 (property)': np.array([[0, 0], [0, 0], [1, 0], [0, 1]], dtype=float)}
outs = []
for name, W in heads.items():
    Q = K = V = X @ W                       # each head projects into its own small space
    A = softmax_rows(2 * Q @ K.T / np.sqrt(2))
    outs.append(A @ V)
    print(name, '"car" attends to', {w: float(a) for w, a in zip(words, A[1].round(2))})
print('concatenated output for "car":', np.concatenate([o[1] for o in outs]).round(2))
```

Output:

```text
head 1 (kind)     "car" attends to {'red': 0.1, 'car': 0.4, 'blue': 0.1, 'bike': 0.4}
head 2 (property) "car" attends to {'red': 0.18, 'car': 0.73, 'blue': 0.04, 'bike': 0.04}
concatenated output for "car": [0.2  0.8  0.91 0.73]
```

The same word, *car*, attends in two different ways at once: head 1 groups it with *bike* (both vehicles), head 2 with *red* (it shares the reddish property) and hardly at all with *bike*. In trained models, researchers have found heads that track grammatical relations, such as linking a verb with its subject, or that copy earlier parts of the text, though many heads have no simple interpretation.

## 6. Order matters: positional encodings

Attention by itself treats a sentence as a **bag of words**. If you shuffle the words, each word gets exactly the same output as before, just in a new place. Yet *dog bites man* and *man bites dog* mean different things:

```python
import numpy as np

def softmax_rows(S):
    E = np.exp(S - S.max(axis=1, keepdims=True))
    return E / E.sum(axis=1, keepdims=True)

def attend(X):
    A = softmax_rows(X @ X.T / np.sqrt(X.shape[1]))
    return A @ X

X = np.array([[1.0, 0.0], [0.0, 1.0], [0.6, 0.4]])   # 'dog', 'bites', 'man'
order = [2, 1, 0]                                    # 'man', 'bites', 'dog'
print('outputs in the original order:\n', attend(X).round(3))
print('outputs after reversing the words:\n', attend(X[order]).round(3))
print('same outputs, just reordered?', np.allclose(attend(X)[order], attend(X[order])))
```

Output:

```text
outputs in the original order:
 [[0.646 0.354]
 [0.412 0.588]
 [0.557 0.443]]
outputs after reversing the words:
 [[0.557 0.443]
 [0.412 0.588]
 [0.646 0.354]]
same outputs, just reordered? True
```

The outputs are the same three rows in a different order. The psychologist **Karl Lashley** (1951) called this *the problem of serial order in behavior*, and recurrent networks solve it by reading the words one at a time (optional Tutorial 23). Transformers instead **add a positional encoding** to each word's embedding before the first layer, so the same word at two positions becomes two different vectors.

The original transformer used sine and cosine waves of different wavelengths. Dimension pairs $2i$ and $2i+1$ at position $p$ are

$$PE_{p,\,2i} = \sin\!\big(p / 10000^{2i/d}\big), \qquad PE_{p,\,2i+1} = \cos\!\big(p / 10000^{2i/d}\big).$$

The first pairs oscillate quickly and tell neighbours apart; the last oscillate slowly and tell the beginning of a long text from its end. The tutorial shows the waves as a picture. The code below shows two quieter properties that made this choice attractive:

```python
import numpy as np

def sinusoidal(T, d):
    pos = np.arange(T)[:, None]
    freq = 1 / 10000 ** (np.arange(0, d, 2) / d)    # one frequency per sine/cosine pair
    P = np.zeros((T, d))
    P[:, 0::2] = np.sin(pos * freq)
    P[:, 1::2] = np.cos(pos * freq)
    return P

P = sinusoidal(200, 16)
print('every position has length', np.linalg.norm(P[0]).round(3), 'and', np.linalg.norm(P[137]).round(3))
for p in [0, 50, 120]:
    sims = [P[p] @ P[p + k] for k in (1, 5, 20)]
    print(f'position {p:3d} with the positions 1, 5 and 20 later:', np.round(sims, 3))
```

Output:

```text
every position has length 2.828 and 2.828
position   0 with the positions 1, 5 and 20 later: [7.485 6.137 5.776]
position  50 with the positions 1, 5 and 20 later: [7.485 6.137 5.776]
position 120 with the positions 1, 5 and 20 later: [7.485 6.137 5.776]
```

Every position vector has the same length (here $\sqrt{8} \approx 2.83$, because each sine–cosine pair contributes $\sin^2 + \cos^2 = 1$), so no position is "louder" than another. And the similarity between two positions depends only on **how far apart** they are, not on where they are: position 0 and position 50 relate to the positions 1, 5 and 20 steps later in exactly the same way. Vaswani et al. suggested that this would make it easy for the model to attend by relative position. Many later models instead **learn** a vector for each position, or build relative position directly into the attention scores; the idea is the same.

## 7. Inside a transformer block

A transformer layer, or **block**, has two parts. First, multi-head self-attention lets every word gather information from the others. Second, a small two-layer **feed-forward network** (an MLP like those of Tutorial 17, with 2048 hidden units in the original model) is applied to each word separately. Two more ingredients make deep stacks of blocks trainable:

- A **residual connection** adds each part's output to its input, $x + \text{Attention}(x)$, so information and gradients can flow straight through many layers. Residual connections were introduced for image networks by Kaiming He and colleagues (2015); notice how similar this is to the LSTM's trick of carrying memory forward by *adding* (optional Tutorial 23).
- **Layer normalisation** (Jimmy Ba, Jamie Kiros and Geoffrey Hinton, 2016) rescales each word's vector to mean 0 and standard deviation 1 (followed by a learned scale and shift), which keeps the numbers in a good range.

```python
import numpy as np

def layer_norm(v, eps=1e-5):
    return (v - v.mean()) / np.sqrt(v.var() + eps)

x = np.array([2.0, -1.0, 0.5, 3.5])            # a word's vector entering the block
attn_out = np.array([0.4, 0.3, -0.2, 0.1])      # what attention added for this word
y = layer_norm(x + attn_out)                    # residual connection, then layer norm
print('x + attention :', x + attn_out)
print('after norm    :', y.round(3), ' mean', y.mean().round(3), ' std', y.std().round(3))
```

Output:

```text
x + attention : [ 2.4 -0.7  0.3  3.6]
after norm    : [ 0.591 -1.241 -0.65   1.3  ]  mean 0.0  std 1.0
```

A large language model is many such blocks stacked on top of each other (dozens in today's large models), an embedding table at the bottom, and, at the top, a layer that turns the last word's vector into a probability for every word in the vocabulary.

## 8. Two ways to train, and how a model writes

The original transformer had two halves: an **encoder** that read the source sentence, with every word attending to every other word, and a **decoder** that wrote the translation one word at a time, attending to the words it had already written (with a causal mask) and to the encoder's output. The two most famous descendants each kept one half.

- **BERT** kept the encoder. During training, about 15% of the words of each sentence were hidden, and the model had to fill them in from the words on **both** sides. A model trained this way is good at *understanding* tasks, such as deciding whether a review is positive or finding the answer to a question in a paragraph, after a little extra training on that task.
- **GPT** kept the decoder. It is trained only to predict the **next** word from the words before it, so every word can attend only to the past. A model trained this way can *write*: give it the start of a text, ask for a probability for every possible next word, pick one, add it to the text, and repeat.

How the next word is picked matters a great deal. Always taking the most likely word (**greedy** decoding) gives the same, often repetitive, text every time. **Sampling** in proportion to the probabilities gives variety. A **temperature** divides the scores before the softmax, exactly like the inverse of the tutorial's sharpness: a low temperature makes the choice almost greedy, a high one makes unlikely words more likely. Here is a made-up next-word model that knows only seven words:

```python
import numpy as np

# A made-up next-word model: for each word, scores for the words that may follow it.
vocab = ['the', 'cat', 'dog', 'sat', 'ran', 'down', 'away', '.']
scores = {'the': [0, 2.0, 1.8, 0, 0, 0, 0, 0], 'cat': [0, 0, 0, 2.0, 1.0, 0, 0, 0],
          'dog': [0, 0, 0, 1.0, 2.0, 0, 0, 0], 'sat': [0, 0, 0, 0, 0, 2.0, 0, 1.0],
          'ran': [0, 0, 0, 0, 0, 0.5, 2.0, 1.0], 'down': [0, 0, 0, 0, 0, 0, 0, 3.0],
          'away': [0, 0, 0, 0, 0, 0, 0, 3.0]}

def generate(temperature, seed):
    rng = np.random.default_rng(seed)
    words = ['the']
    while words[-1] != '.':
        s = np.array(scores[words[-1]]) / temperature
        allowed = np.array(scores[words[-1]]) > 0          # only words this toy model knows can follow
        p = np.where(allowed, np.exp(s - s.max()), 0)
        p = p / p.sum()
        if temperature < 0.05:
            nxt = vocab[int(np.argmax(p))]                 # greedy: always the most likely word
        else:
            nxt = vocab[rng.choice(len(vocab), p=p)]       # sample in proportion to p
        words.append(nxt)
    return ' '.join(words)

print('greedy        :', generate(0.01, seed=0))
for seed in range(3):
    print(f'T = 1, seed {seed}:', generate(1.0, seed))
for seed in range(3):
    print(f'T = 3, seed {seed}:', generate(3.0, seed))
```

Output:

```text
greedy        : the cat sat down .
T = 1, seed 0: the dog ran down .
T = 1, seed 1: the cat ran away .
T = 1, seed 2: the cat sat .
T = 3, seed 0: the dog sat down .
T = 3, seed 1: the cat ran down .
T = 3, seed 2: the cat sat .
```

Greedy decoding always writes *the cat sat down*. Sampling at temperature 1 gives different sentences on different runs. A higher temperature flattens the probabilities, so less likely continuations, such as *the dog sat down*, become more common (three runs are too few to show this reliably: count the sentences over a few hundred runs to see it). Chat assistants are GPT-style models that have been further trained on examples of helpful answers and on human ratings of their answers, a method called *reinforcement learning from human feedback*, which uses the ideas of Tutorial 21.

## 9. Next-word prediction, Shannon and the psychology of reading

GPT-style models are trained to do one thing: **predict the next word** (more exactly, the next *token*, a word or a piece of a word). That task has a long history. In 1951 **Claude Shannon**, the founder of information theory, asked people to guess English text one letter at a time, as a way of measuring how predictable, and therefore how compressible, the language is. He estimated that with enough context English carries roughly one bit of information per letter, far less than the almost 5 bits needed to choose among 27 symbols at random.

You can see the effect of context even with a tiny text and only one letter of context. The code measures the average uncertainty (**entropy**, in bits) of the next character, first with no context and then knowing the previous character:

```python
import numpy as np
from collections import Counter

text = ('the cat sat on the mat and the dog sat on the log then the cat saw the dog '
        'and the dog saw the cat and they sat together on the mat in the sun')
letters = Counter(text)
n = sum(letters.values())
H1 = -sum(c / n * np.log2(c / n) for c in letters.values())

pairs = Counter(zip(text[:-1], text[1:]))
firsts = Counter(text[:-1])
H2 = -sum(c / (n - 1) * np.log2(c / firsts[a]) for (a, b), c in pairs.items())
print(f'{len(letters)} different characters; guessing uniformly would cost {np.log2(len(letters)):.2f} bits per character')
print(f'knowing nothing about context  : {H1:.2f} bits per character')
print(f'knowing the previous character : {H2:.2f} bits per character')
```

Output:

```text
18 different characters; guessing uniformly would cost 4.17 bits per character
knowing nothing about context  : 3.46 bits per character
knowing the previous character : 1.32 bits per character
```

Each extra piece of context removes uncertainty. A transformer uses up to thousands of previous tokens of context, which is why its predictions can be so good.

Psychology uses the same idea. The **surprisal** of a word, $-\log p(\text{word} \mid \text{context})$, is the surprise measured by the cross-entropy (Tutorials 17 and 18), applied to words. **John Hale** (2001) and **Roger Levy** (2008) proposed that the difficulty of reading a word reflects its surprisal, and **Nathaniel Smith and Roger Levy** (2013) found that reading times grow with surprisal across a large range of words. In the brain, **Marta Kutas and Steven Hillyard** (1980) discovered the **N400**, a negative EEG wave about 400 ms after a word that is larger for unexpected words (*He spread the warm bread with socks*). Language models are now routinely used to estimate surprisal for psycholinguistic experiments, and several studies, such as that of **Martin Schrimpf** and colleagues (2021, *PNAS*), have found that models that predict the next word better also predict brain activity during language comprehension better.

## 10. Is it really attention?

The word *attention* in "transformer attention" is a metaphor, and it helps to be precise about where it fits.

- **What is shared.** Both are a form of **selective weighting**: some information is turned up and some turned down, depending on what is currently relevant. Treisman's attenuation and the softmax weights are close cousins. The query also plays the role of a "top-down" goal, as in biased competition.
- **What is different.** Psychological attention is **limited**: we attend because we cannot process everything, and attending to one thing costs us others. In a transformer, every word attends to every other word in parallel, in every head and every layer; there is no shortage. The only budget is that each word's weights add up to 1. Psychological attention is also tied to **awareness** and to **voluntary control**; nothing in a transformer corresponds to either.
- **A closer relative: memory.** A query that retrieves a mixture of stored values whose keys match it is very like the content-addressable memory of Hopfield networks (optional Tutorial 23). In fact, **Hubert Ramsauer** and colleagues (2020) showed that the attention update is mathematically the update rule of a modern version of the Hopfield network.

The computational neuroscientist **Grace Lindsay** (2020) wrote a helpful review of these connections, *Attention in psychology, neuroscience, and machine learning*. A related caution comes from AI itself: attention weights are tempting to read as explanations ("the model decided because it looked at this word"), but **Sarthak Jain and Byron Wallace** (2019) showed that very different attention patterns can lead to the same prediction, and the question of how far attention weights explain a model's decisions is still debated.

## 11. Limitations

- **Cost grows with the square of the length.** Every token scores every other token, so a text twice as long needs four times as many scores, in every head of every layer (see the code below). This is why language models have a limited **context window**, and why many researchers work on cheaper forms of attention.
- **Prediction is not understanding.** A model trained to predict text learns the statistics of text. It can produce fluent sentences that are false (**hallucinations**), because fluent and true are not the same thing.
- **Biases in, biases out.** The model learns the associations present in its training text, including stereotypes.
- **Data and energy.** Large models are trained on enormous amounts of text with a great deal of computation, far more language than any child hears, which is one reason the comparison with human language learning has to be made carefully.

Here is how quickly the number of scores grows with the length of the text:

```python
for T in [10, 1_000, 100_000]:
    print(f'{T:>7,} tokens: {T * T:>15,} attention scores per head and layer;'
          f' with a causal mask about {T * (T + 1) // 2:>14,} are used')
```

Output:

```text
     10 tokens:             100 attention scores per head and layer; with a causal mask about             55 are used
  1,000 tokens:       1,000,000 attention scores per head and layer; with a causal mask about        500,500 are used
100,000 tokens:  10,000,000,000 attention scores per head and layer; with a causal mask about  5,000,050,000 are used
```

## 12. The tools

In NumPy, self-attention takes about five lines: queries, keys and values (matrix products), scores (`Q @ K.T / np.sqrt(d)`), the softmax, and the weighted mix (`A @ V`). For a batch of sentences, `np.einsum` or `@` on three-dimensional arrays does the same for every sentence at once. In the optional section 10 of the tutorial, PyTorch offers the same at several levels: `F.scaled_dot_product_attention` (added in PyTorch 2.0) computes those lines in one call, `nn.MultiheadAttention` adds the learned projections and several heads, and `nn.TransformerEncoderLayer` is a full block with the feed-forward network, residual connections and layer normalisation.

## 13. Getting ready for the in-class exercise

The exercise changes one thing at a time about attention, asks you to compute it by hand and count what a transformer learns, and (optionally) asks what a text classifier's word weights tell you. Here are the techniques it uses, shown on **different** examples. None of these are the exercise's answers.

**Adding words to a dictionary of embeddings.** Embeddings are often stored in a dictionary from word to vector. To add a word, give it a vector whose numbers match its meaning on each dimension. Every word in a sentence must be in the dictionary, or Python raises a `KeyError`. Stacking the vectors of a sentence gives one row per word:

```python
import numpy as np

E = {'hot':  np.array([0.9, 0.0]),     # dimensions: (temperature, colour)
     'cold': np.array([0.8, 0.1]),
     'red':  np.array([0.1, 0.9])}
E['blue'] = np.array([0.0, 0.8])        # a new colour word
sentence = ['red', 'hot', 'blue']
X = np.array([E[w] for w in sentence])
print(X.shape)
print(X)
try:
    X2 = np.array([E[w] for w in ['red', 'warm']])
except KeyError as err:
    print('KeyError: this word is missing from the dictionary:', err)
```

Output:

```text
(3, 2)
[[0.1 0.9]
 [0.9 0. ]
 [0.  0.8]]
KeyError: this word is missing from the dictionary: 'warm'
```

**Sharp and soft attention.** Multiplying scores by a number before the softmax changes how concentrated the weights are. Small multipliers spread the weights almost evenly; large ones put nearly all the weight on the best match. Every row still adds up to 1. Here is the effect on one row of made-up scores:

```python
import numpy as np

scores = np.array([1.0, 0.8, 0.2])
for m in [0.1, 1, 10]:
    w = np.exp(m * scores)
    w = w / w.sum()
    print(f'multiplier {m:4}: weights = {w.round(3)}, sum = {w.sum():.1f}')
```

Output:

```text
multiplier  0.1: weights = [0.344 0.338 0.318], sum = 1.0
multiplier    1: weights = [0.441 0.361 0.198], sum = 1.0
multiplier   10: weights = [0.881 0.119 0.   ], sum = 1.0
```

Before the exercise, think about what this means when one word needs to combine information from *several* others, and look at what happens to the second-best word as the multiplier grows.

**Self-attention by hand.** For one word, the recipe is: (1) a score for every word, its dot product with the query divided by $\sqrt{d}$; (2) the softmax: $e^{\text{score}}$ for each, divided by their sum; (3) the weighted sum of the value vectors. Here it is for the word *cat* in a three-word example, with $d = 2$ and query = key = value = the word's own vector, printing each step:

```python
import numpy as np

X = np.array([[0.9, 0.1],    # cat
              [0.8, 0.2],    # dog
              [0.1, 0.9]])   # truck
q = X[0]                                         # the query of 'cat'
scores = X @ q / np.sqrt(2)
print('scores :', scores.round(3))
weights = np.exp(scores) / np.exp(scores).sum()
print('weights:', weights.round(3), ' sum', weights.sum().round(3))
mix = weights @ X
print('cat hears:', mix.round(3))
```

Output:

```text
scores : [0.58  0.523 0.127]
weights: [0.387 0.366 0.246]  sum 1.0
cat hears: [0.666 0.334]
```

Notice that the weights depend only on the **differences** between scores: adding the same number to every score leaves the softmax unchanged. If two scores are equal, their weights are equal. When checking a hand calculation against a function, compare the right row (`A[0]` is the first word's row) and use `np.allclose`.

**Reading an attention matrix.** Each **row** belongs to the word that is listening; each **column** to the word being listened to; every row adds up to 1. `np.argsort` finds the columns with the most weight in a row:

```python
import numpy as np

words = ['a', 'cold', 'icy', 'lake']
A = np.array([[0.40, 0.25, 0.15, 0.20],
              [0.05, 0.45, 0.40, 0.10],
              [0.05, 0.35, 0.50, 0.10],
              [0.10, 0.30, 0.30, 0.30]])        # a made-up attention matrix
print('row sums:', A.sum(axis=1))
for w, row in zip(words, A):
    top = np.argsort(row)[::-1][:2]             # the two columns with most weight
    print(f'{w:5s} listens most to {words[top[0]]!r} ({row[top[0]]:.2f}) and {words[top[1]]!r} ({row[top[1]]:.2f})')
```

Output:

```text
row sums: [1. 1. 1. 1.]
a     listens most to 'a' (0.40) and 'cold' (0.25)
cold  listens most to 'cold' (0.45) and 'icy' (0.40)
icy   listens most to 'icy' (0.50) and 'cold' (0.35)
lake  listens most to 'lake' (0.30) and 'icy' (0.30)
```

When you compare two trained networks, look at one row at a time (for example the row of a special token) and ask which columns get most of the weight in each.

**Counting parameters.** Write the shape of each learned array, multiply to get its size, add the sizes, and check with `sum(p.size for p in params)`. Here it is for a **different**, simpler model than the exercise's: it averages the embeddings of a sentence and applies a linear output layer:

```python
import numpy as np

# A different, simpler model: average the embeddings of a sentence, then a linear output layer.
def make_params(vocab, d, outputs, seed=0):
    rng = np.random.default_rng(seed)
    return [rng.normal(size=(vocab, d)),        # embedding table: one row per word
            rng.normal(size=(d, outputs)),      # output weights
            np.zeros(outputs)]                  # output bias

def count(vocab, d, outputs):
    return vocab * d + d * outputs + outputs

for vocab, d in [(20, 4), (20, 8)]:
    P = make_params(vocab, d, outputs=2)
    print(f'vocab {vocab}, d {d}: by hand {count(vocab, d, 2)}, by .size {sum(p.size for p in P)}')
```

Output:

```text
vocab 20, d 4: by hand 90, by .size 90
vocab 20, d 8: by hand 178, by .size 178
```

Then ask three questions of any count. Does any shape include the **sentence length**? Is every array **learned**, or are some computed by a formula (like the sine-wave positions above)? And which shapes include the **vocabulary size**, so that they would grow if the vocabulary grew? Printing each array's size separately answers the last question.

**Reading the weight of one word in a bag-of-words model.** scikit-learn's `CountVectorizer` turns texts into word counts, and a logistic regression fitted to the counts has one weight per word. A `pd.Series` with the words as its index makes any word's weight easy to read. Here it is on made-up one-line film reviews, in which some reviews mention rain, a word that has nothing to do with the film; the simulation makes rain more common in the reviews of people who did not like the film:

```python
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression


def make_reviews(n, p_rain_liked=0.2, p_rain_disliked=0.6, seed=0):
    '''Made-up one-line film reviews, liked (1) or not (0). Some mention rain, which has nothing to do with the film.'''
    rng = np.random.default_rng(seed)
    rows = []
    for i in range(n):
        liked = int(rng.random() < 0.5)
        opinion = rng.choice(['loved the', 'enjoyed the', 'saw the'] if liked else ['hated the', 'dull', 'saw the'])
        rain = rng.random() < (p_rain_liked if liked else p_rain_disliked)
        rows.append({'review': f"{opinion} film" + (' in the rain' if rain else ''), 'liked': liked})
    return pd.DataFrame(rows)


reviews = make_reviews(400)
print(reviews.head(4))
vectorizer = CountVectorizer(token_pattern=r'\S+')        # a word = anything between spaces
counts = vectorizer.fit_transform(reviews['review'])      # one row per review, one column per word
model = LogisticRegression().fit(counts, reviews['liked'])
weights = pd.Series(model.coef_[0], index=vectorizer.get_feature_names_out())
print(weights.sort_values().round(2))
print('weight of rain:', round(weights['rain'], 2))
```

Output:

```text
review  liked
0  dull film in the rain      0
1         loved the film      1
2              dull film      0
3              dull film      0
hated     -3.12
dull      -2.29
in        -1.16
rain      -1.16
saw       -0.37
film       0.00
the        1.13
loved      2.77
enjoyed    3.01
dtype: float64
weight of rain: -1.16
```

The model gives *rain* a clearly negative weight: in this sample, reviews that mention rain are more often negative. (*in* gets exactly the same weight, because it always appears together with *rain*.) Changing the probabilities in `make_reviews` and fitting again is a direct way to see how much of a weight comes from the way the data were collected.

**Explaining in your own words.** Say how each word is represented, how one word collects information from the others, and why the network also needs to know where each word sits in the sentence. A friend should be able to follow it without any formula.

## Key ideas

- Psychology studied attention long before AI: James (1890), Cherry's cocktail party (1953), Broadbent's filter (1958), Treisman's attenuation, Posner's spotlight (1980), biased competition (Desimone & Duncan, 1995).
- Words become vectors (embeddings); words used in similar contexts get similar vectors (Harris, Firth, latent semantic analysis, word2vec).
- Attention is a soft lookup: queries are compared with keys, the scaled scores are turned into weights by a softmax, and the values are mixed with those weights. Dividing by $\sqrt{d_k}$ keeps the softmax from becoming too peaked.
- Multi-head attention runs several attentions side by side, each free to track a different relation.
- Attention ignores word order, so transformers add positional encodings; sine-wave encodings make similarity depend on the distance between positions.
- Bahdanau, Cho and Bengio (2014) added attention to translation; Vaswani et al. (2017) built the transformer from attention, feed-forward networks, residual connections and layer normalisation. BERT and GPT followed in 2018.
- Next-word prediction connects to Shannon (1951), surprisal, reading times and the N400. Transformer attention shares selective weighting with psychological attention, but not its limited capacity.

## Further reading

- Vaswani, A., Shazeer, N., Parmar, N., Uszkoreit, J., Jones, L., Gomez, A. N., Kaiser, Ł., & Polosukhin, I. (2017). Attention is all you need. *Advances in Neural Information Processing Systems*, 30. https://arxiv.org/abs/1706.03762
- Bahdanau, D., Cho, K., & Bengio, Y. (2014). Neural machine translation by jointly learning to align and translate. https://arxiv.org/abs/1409.0473
- Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2018). BERT: Pre-training of deep bidirectional transformers for language understanding. https://arxiv.org/abs/1810.04805
- Cherry, E. C. (1953). Some experiments on the recognition of speech, with one and with two ears. *Journal of the Acoustical Society of America*, 25, 975–979.
- Shannon, C. E. (1951). Prediction and entropy of printed English. *Bell System Technical Journal*, 30, 50–64.
- Lindsay, G. W. (2020). Attention in psychology, neuroscience, and machine learning. *Frontiers in Computational Neuroscience*, 14, 29. https://doi.org/10.3389/fncom.2020.00029
- Mikolov, T., Chen, K., Corrado, G., & Dean, J. (2013). Efficient estimation of word representations in vector space. https://arxiv.org/abs/1301.3781
- Alammar, J. (2018). The illustrated transformer. https://jalammar.github.io/illustrated-transformer/
- PyTorch documentation for `nn.MultiheadAttention`: https://pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html
