*Reading for Tutorial 20: Neural networks V, attention and transformers. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Neural Networks V: Attention, from the Cocktail Party to the Transformer

Large language models such as the GPT family are **transformers**, networks built around a single mechanism called **attention**. In Tutorial 20 you build attention by hand in NumPy, watch the ambiguous word *bank* take on the meaning of its neighbours, and see why a transformer needs to be told the order of the words. This reading tells the remarkable story of how an idea from the psychology of listening became the core of modern AI, and helps you prepare for the in-class exercise.

## Attention in psychology

In 1953 the British scientist **Colin Cherry** described the **cocktail party effect**: in a noisy room full of conversations we can follow one voice and tune out the others, yet we may still notice when someone across the room says our name. Cherry studied it with *dichotic listening*: participants heard a different message in each ear and repeated one of them aloud.

Psychologists then asked *how* we select. **Donald Broadbent** (1958) proposed a **filter** model: unattended messages are blocked early, based on simple physical features like which ear they come from. **Anne Treisman** (1964) proposed that unattended messages are **attenuated**, turned down rather than switched off, which explains why your own name can still get through. **Michael Posner** (1980) described visual attention as a **spotlight** that enhances processing wherever it is pointed.

The attention of a transformer is a mathematical cousin of these ideas: each word decides how much to "listen" to every other word, turning some up and others down.

## Words as vectors

To compute with words, a network represents each word as a list of numbers, an **embedding**. The idea that a word's meaning can be captured by numbers has roots in psychology too: **Charles Osgood** and colleagues (1957) had people rate words on scales such as *good–bad* and *strong–weak* and found that a few dimensions explain much of their meaning. The linguist **J. R. Firth** (1957) summarised the idea behind learned embeddings: "You shall know a word by the company it keeps." In 2013 **Tomas Mikolov** and colleagues at Google released **word2vec**, which learned such vectors from billions of words; words used in similar contexts ended up with similar vectors.

In the tutorial, each word has just two numbers: how much it is about *water* and how much about *money*. Two vectors that point in a similar direction have a large **dot product**, which is how attention measures how related two words are.

## Attention arrives in AI

Before transformers, machine translation used recurrent networks (Tutorial 19) that squeezed a whole sentence into one hidden state before translating it. Long sentences suffered. In 2014 **Dzmitry Bahdanau, Kyunghyun Cho and Yoshua Bengio** let the translating network **look back** at all the input words and decide, for each output word, which input words to attend to. Their attention maps, showing which English words each French word attended to, became a standard way to look inside these models.

In 2017 a team at Google led by **Ashish Vaswani** published *Attention is all you need*. They dropped the recurrence entirely: the **transformer** is built almost only from attention, plus small feed-forward networks. Because every word can attend to every other word at once, transformers can be trained in parallel on enormous amounts of text. In 2018 came **BERT** (Google) and the first **GPT** (OpenAI); **GPT-3** (2020) had 175 billion parameters. Within a few years transformers dominated language, and then vision and speech too.

## Next-word prediction is an old idea

GPT-style models are trained to do one thing: predict the next word. That task has a history in psychology and information theory. In 1951 **Claude Shannon** measured how well people can guess the next letter of English text, as a way to estimate how predictable (and how compressible) language is. Psycholinguists use the same idea when they measure how *surprising* a word is in context and relate it to reading times.

## Order matters

Attention, by itself, treats a sentence as a bag of words: shuffle the words and each word receives the same mixture. Yet *dog bites man* and *man bites dog* mean different things. The psychologist **Karl Lashley** (1951) called this *the problem of serial order in behavior*. Transformers solve it by adding a **positional encoding** to each word's embedding. The original transformer used sine and cosine waves of different wavelengths, so every position gets a unique pattern and nearby positions get similar ones.

## The tools

In NumPy, self-attention takes about five lines: queries, keys and values (matrix products), scores (`Q @ K.T / np.sqrt(d)`), the softmax, and the weighted mix (`A @ V`). PyTorch offers the same at several levels: `F.scaled_dot_product_attention` (added in PyTorch 2.0) computes those lines in one call, `nn.MultiheadAttention` adds the learned projections and several "heads", and `nn.TransformerEncoderLayer` is a full transformer block. Dividing by $\sqrt{d}$, the "scaled" in the name, keeps the scores from growing too large when vectors are long.

## More code examples

**Similar words, similar vectors.** The dot product and its normalised version, the **cosine similarity**, measure how much two word vectors point the same way. Here are tiny made-up embeddings with two dimensions, *animal* and *vehicle*:

```python
import numpy as np

emb = {'cat':   np.array([0.9, 0.1]),
       'dog':   np.array([0.8, 0.2]),
       'truck': np.array([0.1, 0.9])}

def cosine(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))

for w1, w2 in [('cat', 'dog'), ('cat', 'truck'), ('dog', 'truck')]:
    print(f'{w1:5s} - {w2:5s}: dot = {emb[w1] @ emb[w2]:.2f}, cosine = {cosine(emb[w1], emb[w2]):.2f}')
```

**Attention ignores order.** If you shuffle the words, plain self-attention gives each word exactly the same output, just in the new order. That is why positional encodings are needed.

```python
import numpy as np

def softmax_rows(S):
    E = np.exp(S - S.max(axis=1, keepdims=True))
    return E / E.sum(axis=1, keepdims=True)

def attend(X):
    A = softmax_rows(X @ X.T / np.sqrt(X.shape[1]))
    return A @ X

X = np.array([[1.0, 0.0], [0.0, 1.0], [0.6, 0.4]])   # three words
order = [2, 0, 1]                                    # shuffle them
print('same outputs, just reordered?', np.allclose(attend(X)[order], attend(X[order])))
```

**Sine-wave positions.** Each position gets a pattern of sines and cosines, here computed with the formula of the original transformer paper. Nearby positions have similar patterns (a high dot product), and the similarity falls as positions get further apart.

```python
import numpy as np

def positions(T, d):
    pos = np.arange(T)[:, None]
    freq = 1 / 10000 ** (np.arange(0, d, 2) / d)
    P = np.zeros((T, d))
    P[:, 0::2] = np.sin(pos * freq)
    P[:, 1::2] = np.cos(pos * freq)
    return P

P = positions(50, 64)          # 50 positions, 64 numbers each
for j in [0, 1, 2, 5, 10, 20, 40]:
    print(f'similarity of position 0 with position {j:2d}: {P[0] @ P[j]:.1f}')
```

**No peeking at the future.** A next-word model must not attend to words that come later. A **causal mask** sets those scores to minus infinity before the softmax, so their weights become exactly 0, and every row still adds up to 1.

```python
import numpy as np

rng = np.random.default_rng(0)
S = rng.normal(size=(4, 4))                       # scores for 4 words
mask = np.triu(np.ones((4, 4), dtype=bool), k=1)  # True above the diagonal = the future
S[mask] = -np.inf
A = np.exp(S - S.max(axis=1, keepdims=True))
A = A / A.sum(axis=1, keepdims=True)
print(A.round(2))
print('row sums:', A.sum(axis=1))
```

## Getting ready for the in-class exercise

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
```

**Sharp and soft attention.** Multiplying scores by a number before the softmax changes how concentrated the weights are. Small multipliers spread the weights almost evenly; large ones put nearly all the weight on the best match. Here is the effect on one row of made-up scores:

```python
import numpy as np

scores = np.array([1.0, 0.8, 0.2])
for m in [0.1, 1, 10]:
    w = np.exp(m * scores)
    print(f'multiplier {m:4}: weights = {(w / w.sum()).round(3)}')
```

Think about what this means when one word needs to combine information from *several* others.

**Self-attention by hand.** For one word, the recipe is: (1) a score for every word, its dot product with the query divided by $\sqrt{d}$; (2) the softmax: $e^{\text{score}}$ for each, divided by their sum; (3) the weighted sum of the value vectors. Here it is for the word *cat* in the three-word example above, with $d = 2$ and query = key = value = the word's own vector, printing each step:

```python
import numpy as np

X = np.array([[0.9, 0.1],    # cat
              [0.8, 0.2],    # dog
              [0.1, 0.9]])   # truck
q = X[0]
scores = X @ q / np.sqrt(2);        print('scores :', scores.round(3))
weights = np.exp(scores) / np.exp(scores).sum(); print('weights:', weights.round(3), 'sum', weights.sum().round(3))
mix = weights @ X;                   print('cat hears:', mix.round(3))
```

When checking your hand calculation against a function, compare the right row (`A[0]` is the first word's row) and use `np.allclose`.

**Looking at an attention matrix.** Each **row** belongs to the word that is listening; each **column** to the word being listened to; every row adds up to 1. When you compare two trained networks, look at one row at a time and ask: which columns get most of the weight?

**Counting parameters.** Learned arrays usually include an embedding table (one row per word in the vocabulary), the query, key and value matrices, and an output matrix. Their sizes depend on the vocabulary size and the vector length $d$, not on how long a sentence is. Write each shape, multiply, add, and check with `sum(p.size for p in params)`. Fixed sine-wave positional encodings are computed, not learned, so ask yourself whether they belong in the count.

**Explaining in your own words.** Say how each word is represented, how one word collects information from the others, and why the network also needs to know where each word sits in the sentence.

## Key ideas

- Psychology studied attention long before AI: Cherry's cocktail party (1953), Broadbent's filter (1958), Treisman's attenuation (1964), Posner's spotlight (1980).
- Words become vectors (embeddings); related words have vectors with large dot products.
- Attention scores every pair of words, turns the scores into weights with a softmax, and mixes the value vectors with those weights.
- Bahdanau, Cho and Bengio (2014) added attention to translation; Vaswani et al. (2017) built the transformer from attention alone.
- Attention ignores word order, so transformers add positional encodings.
- Large language models are transformers trained to predict the next word, an idea Shannon explored with people in 1951.

## Further reading

- Cherry, E. C. (1953). Some experiments on the recognition of speech, with one and with two ears. *Journal of the Acoustical Society of America*, 25, 975–979.
- Bahdanau, D., Cho, K., & Bengio, Y. (2014). Neural machine translation by jointly learning to align and translate. https://arxiv.org/abs/1409.0473
- Vaswani, A., et al. (2017). Attention is all you need. https://arxiv.org/abs/1706.03762
- Mikolov, T., et al. (2013). Efficient estimation of word representations in vector space. https://arxiv.org/abs/1301.3781
- PyTorch documentation for `nn.MultiheadAttention`: https://pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html
