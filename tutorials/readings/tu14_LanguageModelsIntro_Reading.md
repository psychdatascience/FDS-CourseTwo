# AI with Python: background reading

*Reading for Tutorial 14: AI with Python: language models, prompts and data. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

This reading goes with the pre-class tutorial, [tu14_LanguageModelsIntro_PreClass.ipynb](../tu14_LanguageModelsIntro_PreClass.ipynb), and its in-class exercise, [tu14_LanguageModelsIntro_InClass.ipynb](../tu14_LanguageModelsIntro_InClass.ipynb). It takes about 25 minutes to read, a little longer if you run the examples.

## Why read this?

In this tutorial you call a large language model (LLM) from Python, not to chat with it, but to use it as a **research instrument**: you give it short texts, ask for ratings in a fixed format, and turn its answers into a data set you can analyze. That is a new use for a very old kind of work. Psychologists have turned words into numbers for as long as there has been psychology: coding interview transcripts, scoring open-ended answers, counting emotion words in diaries.

This reading tells the story of how computers learned to handle language, from a thought experiment in 1950 to the chat assistants of today. It explains, with small programs you can run on your own computer without any account or key, what a language model actually does: tokens, next-token prediction, probabilities, temperature, embeddings. It then shows how a call to a model is put together in Python, how to turn the model's text into clean data, and how to check whether those data mean anything, which is the part where your psychology training matters most. It ends with worked examples for the in-class exercise, on different data.

Every example in this reading was run, and its output is shown below the code. The only exception is the one cell that would contact the model: it runs only if you have an API key, and otherwise prints a short message.

**A word about course rules.** The tutorial and its exercise use a language model deliberately, as the object of study and as a measurement tool, from your own Python code. That is the only place in this course where AI is used. The course rule still applies everywhere else: please do not use AI tools to write, fix or explain your code or your answers. Learning to program is like learning an instrument: nobody else can practice for you.

## A short history of machines and language

### Can machines think? (1950s)

In 1950 the British mathematician **Alan Turing** published "Computing Machinery and Intelligence" in the journal *Mind*. Instead of trying to define "thinking", he proposed a game, the **imitation game**, now usually called the **Turing test**: a judge exchanges typed messages with a person and a machine, and tries to tell which is which. If the judge cannot reliably tell them apart, Turing argued, we have no better grounds to deny the machine intelligence than we have for other people. Notice that the test is entirely about **language**. For Turing, conversation was the natural window into a mind, much as it is for a clinical interview.

A few years later, in 1956, **John McCarthy** and colleagues organized a summer workshop at Dartmouth College; their proposal coined the term **artificial intelligence**. For the next decades most AI was built from hand-written rules and logic, the "traditional AI" you met in the tutorial's weather example.

### Predicting the next letter: Claude Shannon (1948 and 1951)

The central idea of today's language models comes from a different place: the mathematics of communication. In 1948 **Claude Shannon**, an engineer at Bell Labs, published "A Mathematical Theory of Communication", the paper that founded **information theory**. To show how much structure there is in English, he generated text by chance, choosing each next letter, and then each next word, according to how often it follows the previous ones in real English. The more context he used, the more the random text started to look like English. That is a **statistical language model**: a probability for each possible next word given the words before it.

In 1951, in "Prediction and Entropy of Printed English", Shannon turned this into an experiment with people. He showed participants a passage one letter at a time and asked them to guess the next letter, counting how many guesses they needed. People were very good at it, because they know the language, and from their guesses Shannon estimated that English carries only about one bit of information per letter: most letters are predictable from what came before. In a sense, this was the first measurement of how well a "language model", here a human one, predicts the next symbol. Today's LLMs are trained on exactly that task.

### ELIZA and the ELIZA effect (1966)

Psychology entered the story early. In the mid-1960s **Joseph Weizenbaum** at MIT wrote **ELIZA**, described in a 1966 paper in *Communications of the ACM*. ELIZA held typed conversations by matching keywords and turning the user's sentences into questions. Its most famous script, DOCTOR, imitated a Rogerian psychotherapist, who reflects the client's own words back as open-ended questions: "I am unhappy" might come back as "Why do you say you are unhappy?" ELIZA understood nothing, yet many people who used it felt understood. Weizenbaum later wrote, in his 1976 book *Computer Power and Human Reason*, that his own secretary asked him to leave the room so that she could talk with it in private. He was troubled by this and became a lifelong critic of handing human judgment to computers.

The tendency to attribute understanding to a program that only produces plausible text is still called the **ELIZA effect**. Keep it in mind whenever a model's answer *sounds* thoughtful: fluency is evidence that the model has seen a lot of fluent text, not that it has checked anything.

### Counting words: statistical language models (1970s to 2000s)

Shannon's idea became practical once computers could count words in large collections of text. A model that predicts the next word from the one word before it is a **bigram** model; from the two words before, a **trigram** model; in general an **n-gram** model. From the 1970s, researchers at IBM led by Frederick Jelinek used such models for **speech recognition**: when the sound is ambiguous between "recognize speech" and "wreck a nice beach", a language model tells you which word sequence is more probable. N-gram models later powered statistical machine translation, spelling correction and the word suggestions on early phone keyboards.

Their weakness is that they look back only a few words, and that most word combinations never appear even in a huge collection of text, so the model has no idea what to do with them. You will see both problems in the toy bigram model below.

### Meaning from company: embeddings (1950s to 2013)

A second idea also has roots in the 1950s: the **distributional hypothesis**. The linguist J. R. Firth summed it up in 1957 as "You shall know a word by the company it keeps." Words that appear in similar contexts (*anxious*, *nervous*, *worried*) tend to have similar meanings. Psychologists turned this into a theory of how people learn word meanings: **latent semantic analysis**, published by Thomas Landauer and Susan Dumais in *Psychological Review* in 1997, represented each word as a list of numbers computed from which documents it appears in, and showed that these representations could answer vocabulary test questions surprisingly well.

In 2003 **Yoshua Bengio** and colleagues published "A Neural Probabilistic Language Model", which learned such number lists, now called **embeddings** or word vectors, inside a neural network trained to predict the next word. The idea took off in 2013 when **Tomas Mikolov** and colleagues at Google released **word2vec**, a fast method for learning embeddings from billions of words. Its most famous demonstration was arithmetic on meanings: the vector for *king*, minus *man*, plus *woman*, lands close to the vector for *queen*. In 2017, Aylin Caliskan, Joanna Bryson and Arvind Narayanan showed in *Science* that the same kind of embeddings also reproduce human-like biases measured by the Implicit Association Test, for example associating some names and groups more strongly with pleasant words than others. That paper is a good reminder for this whole topic: models learn from text written by people, and they learn our biases along with our grammar.

### Memory and attention: from LSTMs to the transformer (1997 to 2017)

**Recurrent neural networks** read a sentence one word at a time while carrying a kind of memory from word to word. **Long short-term memory** networks (LSTMs), introduced by Sepp Hochreiter and Jürgen Schmidhuber in 1997, made that memory last longer, and by the mid-2010s they powered machine translation and speech recognition. In 2014, Dzmitry Bahdanau, Kyunghyun Cho and Yoshua Bengio added **attention** to translation networks: while producing each word of the translation, the network learns which words of the original sentence to "look at".

In 2017 a team at Google published "Attention Is All You Need" (Vaswani and colleagues), introducing the **transformer**, which drops the word-by-word recurrence entirely and keeps only attention. In **self-attention**, every token in a passage looks directly at every other token to decide which ones matter for its meaning. In "The dog chased the ball because it was rolling", the model can link "it" to "ball" in one step. Because a transformer processes a whole passage in parallel, it can be trained on vastly more text than a recurrent network on modern graphics processors. You will build a small transformer yourself in Tutorial 20.

### Pretraining and scaling: GPT, BERT and their successors (2018 to 2020)

In 2018 OpenAI released the first **GPT** (*Generative Pre-trained Transformer*), and Google released **BERT**. Both are transformers first **pretrained** on large collections of text and then adapted to particular tasks. They differ in the pretraining task: GPT models predict the next token, while BERT fills in words that were hidden in the middle of a sentence. GPT-2 (2019) had 1.5 billion **parameters** (the adjustable numbers inside the network), and GPT-3 (2020, described in the paper "Language Models are Few-Shot Learners" by Tom Brown and colleagues) had 175 billion.

GPT-3 showed something unexpected: a model trained only to predict the next token could do new tasks from a few examples written into the prompt, without any further training. This is called **few-shot** or **in-context learning**. Around the same time, Jared Kaplan and colleagues at OpenAI reported **scaling laws** (2020): the prediction error of language models falls smoothly and predictably as the model, the amount of training text and the amount of computation grow. That finding encouraged companies to build ever larger models.

### Following instructions: instruction tuning and RLHF (2022)

A model that only predicts the next token is not yet a helpful assistant. Ask a pretrained model "What is classical conditioning?" and it may continue with three more exam questions, because that is what often follows such a line on the web. To make models follow instructions, developers train them further on examples of instructions and good answers (**instruction tuning**) and then with **reinforcement learning from human feedback** (RLHF): people compare several answers to the same prompt, a second model learns to predict which answers people prefer, and the language model is adjusted toward answers that score well. OpenAI described this recipe in the **InstructGPT** paper (Long Ouyang and colleagues, 2022). Other developers use related methods, for example training a model to critique and revise its own answers according to a written set of principles.

RLHF is, at heart, a psychology experiment repeated at scale: human raters judging pairs of texts. It also explains some of the habits of chat models: their polite tone, their tendency to agree with the user, and their eagerness to give *some* answer rather than say "I don't know".

### Chat assistants and APIs (2022 to today)

**ChatGPT**, released by OpenAI on 30 November 2022, put an instruction-tuned model behind a simple chat window and brought LLMs to the general public. Many companies now offer such models, among them OpenAI's GPT models, Anthropic's Claude and Google's Gemini, and some companies, such as Meta with its Llama models, release "open-weight" models that anyone can download and run on their own computer. Most providers also offer an **API** (*application programming interface*), so that programs, not only people, can send prompts and receive answers. That is how you use a model in the tutorial: from Python, through the `openai` package. Models are updated and retired often, which is why the tutorial keeps the model name in one variable, `MODEL`.

## What a language model actually does

### Tokens

Models do not read letters or words, but **tokens**: pieces of text, each with an ID number. Splitting text into tokens is called **tokenization**. The tutorial showed the simplest possible tokenizer, Python's `.split()`. Here it is next to an even simpler one, which makes every character a token:

```python
sentence = "Participants weren't sure: the re-test felt unfamiliar."

word_tokens = sentence.split()          # split at spaces
char_tokens = list(sentence)            # one token per character

print(word_tokens)
print(len(word_tokens), "word tokens,", len(char_tokens), "character tokens")
print(char_tokens[:12])
```

```
['Participants', "weren't", 'sure:', 'the', 're-test', 'felt', 'unfamiliar.']
7 word tokens, 55 character tokens
['P', 'a', 'r', 't', 'i', 'c', 'i', 'p', 'a', 'n', 't', 's']
```

Both have problems. Word tokens keep punctuation glued on (`'sure:'`, `'unfamiliar.'`), and a model that knows only whole words is stuck when it meets a word it has never seen. Character tokens can spell anything, but a sentence becomes very long, and long inputs are slow and expensive. Real LLM tokenizers sit in between: they use **subword** pieces. A common method, **byte-pair encoding**, starts from single characters (more precisely, bytes) and repeatedly merges the most frequent neighboring pair into a new piece, until it has a vocabulary of tens of thousands of pieces. Frequent words end up as one token; rare words are split into several.

The next example is a **simplified toy**, not how a real tokenizer is built: it uses a tiny vocabulary written by hand and always takes the longest piece that matches. It shows the result you get from subword tokenization, not the way the vocabulary is learned.

```python
# A toy subword tokenizer. Real tokenizers (such as byte-pair encoding)
# learn tens of thousands of pieces from data; this one uses a tiny
# hand-made vocabulary, just to show the idea of splitting words into pieces.
vocab = ['neuro', 'plastic', 'ity', 'un', 'familiar', 're', 'test',
         'the', 'brain', 'is', 'very', 's', 'ing']

def toy_subword_tokenize(word):
    pieces = []
    start = 0
    while start < len(word):
        # take the longest vocabulary piece that matches here
        for end in range(len(word), start, -1):
            if word[start:end] in vocab:
                pieces.append(word[start:end])
                start = end
                break
        else:                       # no piece matched: fall back to one character
            pieces.append(word[start])
            start += 1
    return pieces

for word in ['neuroplasticity', 'unfamiliar', 'retesting', 'brain', 'xyz']:
    print(f"{word:16} -> {toy_subword_tokenize(word)}")
```

```
neuroplasticity  -> ['neuro', 'plastic', 'ity']
unfamiliar       -> ['un', 'familiar']
retesting        -> ['re', 'test', 'ing']
brain            -> ['brain']
xyz              -> ['x', 'y', 'z']
```

(The `for ... else` construction may be new to you: the `else` block runs only if the loop finished without hitting `break`.)

Tokens matter in practice for three reasons. First, **you pay per token**, for the prompt and for the answer. As a rule of thumb, OpenAI says that one token is about four characters of English text, roughly three quarters of a word; other languages often need more tokens for the same meaning. Second, a model can only read a limited number of tokens at once (its **context window**, below). Third, tokens explain some odd mistakes: a model that sees "neuroplasticity" as three pieces does not directly see its letters, which is one reason models have long been unreliable at tasks such as counting the letters in a word.

### Next-token prediction

A language model is a function that takes the tokens so far and returns a **probability for every possible next token**. To generate text, you pick a next token, add it to the text, and ask again, one token at a time. Shannon's bigram idea is the smallest possible version. Here is one trained on a tiny, made-up text:

```python
import random
from collections import Counter, defaultdict

text = ("i feel calm today . i feel tired but calm . today i feel hopeful . "
        "i am tired today . i am hopeful but tired . i feel calm and hopeful .")
words = text.split()

# count how often each word follows each other word
counts = defaultdict(Counter)
for current, following in zip(words[:-1], words[1:]):
    counts[current][following] += 1

def next_word_probabilities(word):
    total = sum(counts[word].values())
    return {w: round(c / total, 2) for w, c in counts[word].items()}

print("after 'i':   ", next_word_probabilities('i'))
print("after 'feel':", next_word_probabilities('feel'))

def generate(start, n_words, seed):
    random.seed(seed)
    word, out = start, [start]
    for _ in range(n_words):
        options = list(counts[word].keys())
        weights = list(counts[word].values())
        word = random.choices(options, weights=weights)[0]
        out.append(word)
    return ' '.join(out)

for seed in [1, 2, 3]:
    print(generate('i', 8, seed))
```

```
after 'i':    {'feel': 0.67, 'am': 0.33}
after 'feel': {'calm': 0.5, 'tired': 0.25, 'hopeful': 0.25}
i feel hopeful but calm . i feel hopeful
i am hopeful . i am hopeful but calm
i feel tired today . i feel calm and
```

A `defaultdict(Counter)` is a dictionary that creates an empty counter the first time you use a new key, so we can count word pairs without checking whether we have seen the first word before. `random.choices(options, weights=weights)` picks an option with probability proportional to its weight.

Look at what the model can and cannot do. It produces new sentences that never appeared in the training text ("i am hopeful but calm"), because it recombines pairs it has seen. But it has no idea about anything beyond the previous word, and it can never produce a word pair it has not seen. A modern LLM does the same basic job, a probability for the next token, but it computes that probability with a transformer that looks at thousands of previous tokens, has billions of parameters, and was trained on a large part of the text publicly available on the internet, plus books, code and more.

**Pretraining** is this task repeated on an enormous scale: the model sees a piece of text, predicts each next token, and its parameters are nudged so that the token that actually came next gets a higher probability. Nobody labels the data; the text itself provides the right answers. To predict well, the model has to pick up grammar, facts, styles of writing and patterns of reasoning, which is why next-token prediction turns out to be such a powerful training task.

### Probabilities, softmax and temperature

Inside, a model does not output probabilities directly but a **score** (called a *logit*) for each token in its vocabulary. A function called **softmax** turns scores into probabilities: it takes the exponential of each score and divides by the total, so all values are positive and add up to 1. Before the softmax, the scores are divided by the **temperature**. Here is softmax with temperature on a toy vocabulary of five words, with made-up scores for the word after "Today I feel":

```python
import numpy as np

tokens = ['happy', 'calm', 'tired', 'anxious', 'banana']
scores = np.array([3.0, 2.5, 1.5, 1.0, -2.0])   # made-up model scores ("logits")

def softmax(scores, temperature=1.0):
    z = scores / temperature
    z = z - z.max()                  # subtract the max to avoid huge numbers
    e = np.exp(z)
    return e / e.sum()

for t in [0.2, 1.0, 2.0]:
    p = softmax(scores, t)
    print(f"T={t}: " + "  ".join(f"{tok}={prob:.2f}" for tok, prob in zip(tokens, p)))
```

```
T=0.2: happy=0.92  calm=0.08  tired=0.00  anxious=0.00  banana=0.00
T=1.0: happy=0.51  calm=0.31  tired=0.11  anxious=0.07  banana=0.00
T=2.0: happy=0.37  calm=0.29  tired=0.17  anxious=0.14  banana=0.03
```

A low temperature sharpens the distribution: the top token takes almost all the probability. A high temperature flattens it: unlikely tokens, even "banana", get a real chance. Subtracting the largest score before taking exponentials does not change the result (it cancels out in the division) but prevents numbers from becoming too large for the computer.

Now let's **sample**, as a model does when it generates text, 1,000 times at each temperature:

```python
import numpy as np
import pandas as pd

tokens = ['happy', 'calm', 'tired', 'anxious', 'banana']
scores = np.array([3.0, 2.5, 1.5, 1.0, -2.0])

def softmax(scores, temperature=1.0):
    z = scores / temperature
    e = np.exp(z - z.max())
    return e / e.sum()

rng = np.random.default_rng(0)
table = {}
for t in [0.2, 1.0, 2.0]:
    draws = rng.choice(tokens, size=1000, p=softmax(scores, t))
    table[f"T={t}"] = pd.Series(draws).value_counts().reindex(tokens, fill_value=0)

print("How often each word was picked in 1,000 samples:")
print(pd.DataFrame(table))
```

```
How often each word was picked in 1,000 samples:
         T=0.2  T=1.0  T=2.0
happy      923    537    370
calm        76    277    299
tired        1    113    164
anxious      0     72    139
banana       0      1     28
```

This is the main reason **the same prompt can give different answers**: generation involves random sampling, and one different early token sends the rest of the answer down a different path. At temperature 0, models pick (nearly) the most likely token every time, so answers become much more repeatable. Even then they are not always identical, for technical reasons inside the provider's computers that you cannot control, and providers may update a model behind the same name. Many APIs also offer other sampling settings, such as `top_p`, which restricts the choice to the most likely tokens that together reach a given probability. For measurement, the usual advice is simple: use a low temperature, and check repeatability yourself (an example is in the measurement section below).

### Context windows and memory

A model's **context window** is the maximum number of tokens it can take into account at once: your instructions, the conversation so far, any documents you paste in, and its own answer. Modern models have windows of many thousands of tokens, but they are still finite, and long inputs cost more.

The model itself has **no memory between requests**. As the tutorial's optional chat loop showed, a conversation "remembers" earlier turns only because your code sends the whole history every time. This is useful for research: each rating request starts fresh, so one text cannot influence the rating of the next one, unless you put both in the same prompt.

### Meaning as numbers: embeddings

Inside the model, every token is turned into an **embedding**, a long list of numbers, and the layers of the transformer refine these lists using attention. Texts with similar meanings end up with similar lists. "Similar" is usually measured with **cosine similarity**: the cosine of the angle between two vectors, which is 1 when they point in the same direction, 0 when they are unrelated (at a right angle) and -1 when they point in opposite directions. Here it is with tiny, hand-made vectors (real embeddings have hundreds or thousands of dimensions and are learned, not written by hand):

```python
import numpy as np

# Hand-made 4-dimensional "embeddings" (real ones have hundreds or thousands
# of dimensions and are learned from text, not written by hand).
# The made-up dimensions: [emotion, positive, negative, food]
vectors = {
    'happy':   np.array([0.9,  0.8, -0.7, 0.0]),
    'joyful':  np.array([0.9,  0.9, -0.8, 0.1]),
    'anxious': np.array([0.9, -0.6,  0.8, 0.0]),
    'worried': np.array([0.8, -0.5,  0.9, 0.0]),
    'banana':  np.array([0.0,  0.2, -0.1, 0.9]),
}

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

for w1, w2 in [('happy', 'joyful'), ('anxious', 'worried'),
               ('happy', 'anxious'), ('happy', 'banana')]:
    print(f"{w1:8} vs {w2:8}: {cosine_similarity(vectors[w1], vectors[w2]): .2f}")
```

```
happy    vs joyful  :  1.00
anxious  vs worried :  0.99
happy    vs anxious : -0.12
happy    vs banana  :  0.18
```

`np.dot()` multiplies two vectors element by element and adds up the results, and `np.linalg.norm()` gives a vector's length, so the formula is the dot product divided by the two lengths. Notice that *happy* and *anxious* are not opposites here: they share the "emotion" dimension. Real embeddings are similarly multi-dimensional; similarity depends on which aspects of meaning you care about.

Providers also offer **embedding models** that turn a whole sentence into one vector. Researchers use them to find similar open-ended answers, cluster responses into themes, or feed the vectors into the classifiers you met in Tutorials 12 and 13. With a whole table of vectors, you can compute every pair's similarity at once by first making each row length 1:

```python
import numpy as np
import pandas as pd

# Three made-up sentence embeddings (3 dimensions, for illustration only)
sentences = ["I can't stop worrying about the exam.",
             "I'm nervous about tomorrow's test.",
             "The cafeteria had good soup today."]
emb = np.array([[0.8, 0.1, 0.2],
                [0.7, 0.2, 0.3],
                [0.1, 0.9, 0.1]])

unit = emb / np.linalg.norm(emb, axis=1, keepdims=True)   # make every row length 1
similarity = unit @ unit.T                                   # all cosine similarities at once
print(pd.DataFrame(similarity.round(2), index=['s1', 's2', 's3'], columns=['s1', 's2', 's3']))
```

```
      s1    s2    s3
s1  1.00  0.98  0.25
s2  0.98  1.00  0.39
s3  0.25  0.39  1.00
```

The `@` operator is matrix multiplication: each entry of `unit @ unit.T` is the dot product of one row with another, which for length-1 rows is exactly the cosine similarity. The two exam sentences share no important words, yet (in this made-up example) their vectors are almost identical, which is what a good embedding model achieves for real sentences: similarity of meaning, not of spelling.

## Talking to a model from Python

### Messages and roles

The Chat Completions interface you use in the tutorial, `client.chat.completions.create(...)`, takes a list of **messages**. Each message is a dictionary with a `role` and a `content`:

- **system**: instructions about how the model should behave for the whole conversation (its "job description"), such as the rating scale and the answer format;
- **user**: what the person (or your program) says or asks;
- **assistant**: the model's replies. You can also write assistant messages yourself, to show the model examples of the answers you want.

Putting a few worked examples into the prompt is **few-shot prompting**, the in-context learning that surprised everyone with GPT-3. For a rating task, examples work like the anchor examples in a coding manual for human raters. Because the messages list is plain Python, you can build it with a function:

```python
def build_messages(instructions, text, examples=None):
    """Build a messages list: one system message, optional worked
    examples (user + assistant pairs), then the text to rate."""
    messages = [{'role': 'system', 'content': instructions}]
    for example_text, example_answer in (examples or []):
        messages.append({'role': 'user', 'content': example_text})
        messages.append({'role': 'assistant', 'content': example_answer})
    messages.append({'role': 'user', 'content': text})
    return messages

instructions = ("You rate how polite a short request is, from 1 (rude) to 5 (very polite). "
                'Answer with JSON only, for example {"politeness": 3}.')
examples = [("Give me the report.", '{"politeness": 1}'),
            ("Could you send me the report when you have a moment? Thank you!", '{"politeness": 5}')]

messages = build_messages(instructions, "Please send the report by Friday.", examples)
for m in messages:
    print(f"{m['role']:>9}: {m['content']}")
```

```
   system: You rate how polite a short request is, from 1 (rude) to 5 (very polite). Answer with JSON only, for example {"politeness": 3}.
     user: Give me the report.
assistant: {"politeness": 1}
     user: Could you send me the report when you have a moment? Thank you!
assistant: {"politeness": 5}
     user: Please send the report by Friday.
```

`(examples or [])` uses an empty list when no examples are given, so the loop simply does nothing. `f"{m['role']:>9}"` right-aligns the role in 9 characters, which lines up the output. Choose your examples with care: if both examples are about reports, the model may learn something about reports rather than about politeness, just as a human coder can over-learn from a narrow set of training examples.

### Sending the messages

The call itself is short. The cell below contacts the model only if the environment variable `OPENAI_API_KEY` exists; otherwise it prints a message, so it is safe to run anywhere. As in the tutorial, the key is never written into the code: when you create `OpenAI()` without arguments, the library reads `OPENAI_API_KEY` from the environment by itself.

```python
import os

MODEL = 'gpt-6-luna'       # the model the tutorial uses

messages = [
    {'role': 'system', 'content': 'You rate how polite a short request is, from 1 (rude) to 5 '
                                  '(very polite). Answer with JSON only, for example {"politeness": 3}.'},
    {'role': 'user', 'content': 'Please send the report by Friday.'},
]

if os.environ.get('OPENAI_API_KEY'):
    from openai import OpenAI
    client = OpenAI()        # reads OPENAI_API_KEY from the environment by itself
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0,       # as repeatable as possible
    )
    print(response.choices[0].message.content)
    print(response.usage)    # how many tokens the call used (what you are billed for)
else:
    print("No OPENAI_API_KEY found: skipping the API call.")
```

Run without a key (as here), it prints:

```
No OPENAI_API_KEY found: skipping the API call.
```

With a key, you would see the model's reply, a short JSON object, and a `usage` line with the numbers of prompt and completion tokens. We do not show a reply here, because it depends on the model and the day. The answer text lives at `response.choices[0].message.content`: `choices` is a list because the API can return several alternative answers, and we ask for one. The tutorial also shows the newer Responses interface, `client.responses.create(model=MODEL, input=...)`, whose answer is at `response.output_text`; both come from the same library.

## From text to data

### Parsing JSON robustly

A model's answer is always a string. To analyze it, you ask for **JSON** and convert it with `json.loads()`. In practice, replies are not always clean: models add a friendly sentence, wrap the JSON in three backticks (Markdown formatting for code), return a number as text (`"3"`), use a value outside your scale, or leave a key out. A robust parser handles all of these and returns a dictionary with **exactly the keys you expect**, using `None` for anything it cannot trust. Here it is on a list of hard-coded example replies, so no model is needed:

```python
import json

KEYS = ['politeness', 'clarity']

def parse_reply(raw_text, keys=KEYS):
    """Turn a model's reply into a dictionary with exactly `keys`.
    Values that are missing or not whole numbers from 1 to 5 become None."""
    data = None
    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError:
        start, end = raw_text.find('{'), raw_text.rfind('}') + 1
        if start != -1 and end > start:
            try:
                data = json.loads(raw_text[start:end])
            except json.JSONDecodeError:
                pass
    if not isinstance(data, dict):
        return {key: None for key in keys}

    clean = {}
    for key in keys:
        value = data.get(key)
        if isinstance(value, str) and value.strip().isdigit():
            value = int(value)                 # "4" -> 4
        clean[key] = value if isinstance(value, int) and 1 <= value <= 5 else None
    return clean

replies = [
    '{"politeness": 4, "clarity": 5}',
    'Sure! Here is my rating: {"politeness": 2, "clarity": 4} Let me know if you need more.',
    '```json\n{"politeness": "3", "clarity": 5}\n```',
    '{"politeness": 7, "clarity": 4}',
    '{"politeness": 3}',
    'I cannot rate this text.',
]
for r in replies:
    print(parse_reply(r))
```

```
{'politeness': 4, 'clarity': 5}
{'politeness': 2, 'clarity': 4}
{'politeness': 3, 'clarity': 5}
{'politeness': None, 'clarity': 4}
{'politeness': 3, 'clarity': None}
{'politeness': None, 'clarity': None}
```

A few details: `.find('{')` returns -1 when there is no brace, which is why we check `start != -1`; `data.get(key)` returns `None` instead of raising an error when a key is missing; `isinstance(value, int)` checks the type. The out-of-range 7 becomes `None` rather than being silently clipped to 5: you want to *see* such failures as missing values and count them, not hide them. Some APIs also offer a "structured output" or "JSON mode" setting that makes valid JSON much more likely; it is still wise to check.

### Rate limits and retries

Providers limit how many requests (and tokens) you may send per minute. Go over the limit and you get an error, in the `openai` library a `RateLimitError`. The library already retries some failed requests on its own, but in a long loop it is good practice to add a short pause between calls (the tutorial uses `time.sleep(1)`) and to handle failures yourself. A common pattern is **exponential backoff**: after each failure, wait twice as long before trying again, and give up after a few tries. Here it is with a fake "service" that fails at random, so it runs offline and costs nothing:

```python
import random
import time

class FakeRateLimitError(Exception):
    pass

random.seed(4)
def flaky_service(text):
    """Stands in for a model call: fails at random, like a busy server."""
    if random.random() < 0.5:
        raise FakeRateLimitError("too many requests")
    return '{"politeness": 4}'

def call_with_retries(func, text, max_tries=5, first_wait=0.1):
    wait = first_wait
    for attempt in range(1, max_tries + 1):
        try:
            return func(text)
        except FakeRateLimitError as error:
            print(f"  attempt {attempt} failed ({error}); waiting {wait:.1f} s")
            time.sleep(wait)
            wait *= 2                    # wait twice as long next time
    return None                          # give up, and let the caller record a missing value

for text in ["Please send the form.", "Thanks so much for your help!"]:
    print(text, "->", call_with_retries(flaky_service, text))
```

```
  attempt 1 failed (too many requests); waiting 0.1 s
  attempt 2 failed (too many requests); waiting 0.2 s
  attempt 3 failed (too many requests); waiting 0.4 s
  attempt 4 failed (too many requests); waiting 0.8 s
  attempt 5 failed (too many requests); waiting 1.6 s
Please send the form. -> None
  attempt 1 failed (too many requests); waiting 0.1 s
Thanks so much for your help! -> {"politeness": 4}
```

`class FakeRateLimitError(Exception): pass` creates our own kind of error, so that `except` catches only that one and not, say, a typo in our code. With a real model you would catch the library's error instead (`from openai import RateLimitError`) and start with a wait of a second or more. Testing your loop on a fake function like this, before spending any money, is a good habit in general.

### What will it cost?

Before running a loop over many texts, estimate the cost. Prices differ between models and change often, so keep them in variables and look them up on the provider's pricing page. Output tokens usually cost more than input tokens. The prices below are **placeholders**, not real prices:

```python
# Rough cost estimate before running a big loop.
# The prices change: look them up on the provider's pricing page and put them here.
PRICE_PER_MILLION_INPUT = 0.50     # dollars per 1,000,000 input tokens (placeholder value)
PRICE_PER_MILLION_OUTPUT = 2.00    # dollars per 1,000,000 output tokens (placeholder value)

def estimate_tokens(text):
    return len(text) / 4           # rule of thumb for English: about 4 characters per token

prompt_template = ("Rate the request below for politeness and clarity, "
                   "each from 1 to 5. Return JSON only.\nRequest: ")
typical_response = "Could you please send me the signed consent template by the end of the week?"
typical_reply = '{"politeness": 5, "clarity": 4}'

n_texts = 10_000
tokens_in = estimate_tokens(prompt_template + typical_response) * n_texts
tokens_out = estimate_tokens(typical_reply) * n_texts
cost = (tokens_in * PRICE_PER_MILLION_INPUT + tokens_out * PRICE_PER_MILLION_OUTPUT) / 1_000_000

print(f"about {tokens_in:,.0f} input and {tokens_out:,.0f} output tokens")
print(f"estimated cost for {n_texts:,} texts: ${cost:.2f} (one run; repeat runs cost the same again)")
```

```
about 430,000 input and 77,500 output tokens
estimated cost for 10,000 texts: $0.37 (one run; repeat runs cost the same again)
```

The underscores in `10_000` are only for readability, and `:,.0f` prints a number with thousands separators and no decimals. After a real call, `response.usage` tells you the exact token counts, so you can replace the rule of thumb with measured numbers from your first two or three items. Three things multiply costs quickly: longer prompts (few-shot examples are sent again with *every* text), larger models, and re-running a loop. Setting a monthly spending limit in your account protects you from a bug.

## Language models as measurement tools in psychology

### An old job with a new tool

Turning text into numbers is a long tradition in psychology. In **content analysis**, trained research assistants follow a written **coding manual** to rate transcripts, diaries or open-ended answers, and the researcher checks that independent coders agree. Agreement between two coders on categories is often measured with **Cohen's kappa** (Jacob Cohen, 1960), which corrects for the agreement you would expect by chance. From the 1990s, **James Pennebaker** and colleagues developed **LIWC** (*Linguistic Inquiry and Word Count*), a program that counts the words in a text that belong to dictionaries of psychological categories, such as positive emotion, negative emotion or first-person pronouns. Dictionary methods are transparent and perfectly repeatable, but they miss context: "not happy" counts as happy.

Language models promise to combine some of the context-sensitivity of a human coder with the speed of a program. Researchers now use them to rate the emotion or sentiment of texts, classify open-ended answers into themes, score the quality of explanations, and more. Whether a particular use works is an **empirical question** that has to be answered with data, every time.

### A prompt is a measurement instrument

A useful way to think about it: **the prompt is a questionnaire item, the model is a rater, and the prompt plus the model plus its settings together form your measurement instrument.** Everything you know from psychometrics applies:

- **Validity.** Do the ratings measure the construct you care about? A model's "anxiety" rating may track the presence of words like *nervous* rather than anxiety as your field defines it. Check how it handles negation ("I'm not worried at all"), sarcasm, and different ways people from different backgrounds describe feelings.
- **Reliability.** Does the same text get the same rating on different runs? With slightly reworded prompts? After the provider updates the model?
- **Bias.** Models learn from human text and inherit its biases, as the embedding study described in the history section showed. A model may rate the same feeling differently depending on dialect, the names in the text, or the topic. If your participants differ in how they write, check whether ratings differ for reasons that have nothing to do with the construct.
- **Sensitivity to wording.** Small changes in a prompt, the order of the rating dimensions, the labels on the scale, or the examples you include can shift ratings, just as rewording a survey item can shift people's answers. Fix the prompt before collecting data, and report it in full.

### Validating model ratings against human ratings

The most important check is to compare the model with people. Have two or more trained coders rate a sample of the texts by hand, following the same instructions as the prompt, without seeing the model's ratings. Then ask three questions: do the humans agree with each other, does the model agree with the humans about as well, and is the model systematically higher or lower? The numbers below are **made up**, for illustration only:

```python
import pandas as pd
from scipy.stats import pearsonr, spearmanr
from sklearn.metrics import cohen_kappa_score

# MADE-UP numbers, for illustration only: anxiety ratings (1 to 5) of ten
# invented sentences by two human coders and by a model.
ratings = pd.DataFrame({
    'coder_A': [5, 4, 1, 2, 3, 5, 1, 2, 4, 3],
    'coder_B': [4, 4, 1, 2, 3, 5, 2, 1, 4, 3],
    'model':   [5, 5, 1, 1, 4, 5, 1, 2, 3, 4],
})
ratings['human_mean'] = ratings[['coder_A', 'coder_B']].mean(axis=1)

r_humans, _ = pearsonr(ratings['coder_A'], ratings['coder_B'])
r_model, _ = pearsonr(ratings['human_mean'], ratings['model'])
rho_model, _ = spearmanr(ratings['human_mean'], ratings['model'])
mae = (ratings['model'] - ratings['human_mean']).abs().mean()
kappa_humans = cohen_kappa_score(ratings['coder_A'], ratings['coder_B'], weights='quadratic')
kappa_model_A = cohen_kappa_score(ratings['coder_A'], ratings['model'], weights='quadratic')

print(f"coder A vs coder B:  r = {r_humans:.2f}, weighted kappa = {kappa_humans:.2f}")
print(f"model vs human mean: r = {r_model:.2f}, Spearman rho = {rho_model:.2f}")
print(f"model vs coder A:    weighted kappa = {kappa_model_A:.2f}")
print(f"mean absolute difference, model vs human mean: {mae:.2f} scale points")
print(f"mean rating: humans {ratings['human_mean'].mean():.2f}, model {ratings['model'].mean():.2f}")
```

```
coder A vs coder B:  r = 0.92, weighted kappa = 0.92
model vs human mean: r = 0.90, Spearman rho = 0.88
model vs coder A:    weighted kappa = 0.89
mean absolute difference, model vs human mean: 0.65 scale points
mean rating: humans 2.95, model 3.10
```

`pearsonr()` and `spearmanr()` from SciPy return the correlation and a p-value; the `r, _ =` keeps the correlation and ignores the p-value. Spearman's rho uses only the rank order, which suits rating scales. A **weighted kappa** (`weights='quadratic'`) treats a disagreement of 4 versus 5 as less serious than 1 versus 5, which makes sense for ordered ratings. A correlation alone can hide a systematic shift (a model that always rates one point higher correlates perfectly with the humans), which is why we also look at the mean absolute difference and the means.

With only ten made-up sentences none of these numbers would be trustworthy; in a real study you would rate many more, chosen to cover the range of texts in your data, and read the texts where the model and the humans disagree most. Those disagreements tell you where your instructions are unclear, for people and for the model.

### Checking repeatability

To check test-retest reliability, rate the same texts several times (at your chosen temperature) and see how much the ratings move. Again the numbers are **made up**:

```python
import pandas as pd

# MADE-UP data: the same 6 sentences rated 3 times by a model at a high temperature.
runs = pd.DataFrame({
    'run1': [4, 2, 5, 1, 3, 3],
    'run2': [4, 3, 5, 1, 2, 3],
    'run3': [5, 2, 5, 1, 3, 4],
}, index=[f"sentence {i}" for i in range(1, 7)])

runs['spread'] = runs[['run1', 'run2', 'run3']].max(axis=1) - runs[['run1', 'run2', 'run3']].min(axis=1)
runs['all_same'] = runs['spread'] == 0
print(runs)
print("\nproportion of sentences with identical ratings on all runs:", round(runs['all_same'].mean(), 2))
print("correlations between runs:")
print(runs[['run1', 'run2', 'run3']].corr().round(2))
```

```
            run1  run2  run3  spread  all_same
sentence 1     4     4     5       1     False
sentence 2     2     3     2       1     False
sentence 3     5     5     5       0      True
sentence 4     1     1     1       0      True
sentence 5     3     2     3       1     False
sentence 6     3     3     4       1     False

proportion of sentences with identical ratings on all runs: 0.33
correlations between runs:
      run1  run2  run3
run1  1.00  0.90  0.95
run2  0.90  1.00  0.87
run3  0.95  0.87  1.00
```

The mean of a True/False column is the proportion of `True` values. Here the runs correlate well, yet only a third of the sentences got the same rating every time. Whether that is good enough depends on your question. If the variation matters, you can lower the temperature, or rate each text several times and average, as you would average several items of a questionnaire.

### Hallucinations, privacy and reproducibility

**Hallucinations.** A model can state wrong facts and invent references, quotes and statistics, with the same confident tone it uses for correct ones. In rating tasks the risk looks different but is real: a model may "justify" a rating with details that are not in the text. Never use a model as a source; use it only for tasks whose output you can check.

**Privacy.** Everything you send goes to a company's servers. **Never send identifiable participant data to an outside service**: no names, emails, student IDs, health information or recordings, and nothing covered by a consent form or an ethics (IRB) approval that does not explicitly allow it. Removing names is often not enough, because the details of an open-ended answer can identify a person. In this course, use only made-up text. For real research, talk to your supervisor and your ethics board first; some labs run open-weight models on their own computers for exactly this reason.

**Reproducibility.** Providers update and retire models. A result obtained with one model may not be reproducible a year later with the "same" model name. Record everything needed to repeat the measurement next to your data: the exact model name, the full prompt (including examples), the temperature and other settings, the date of the run, and how many texts failed to parse. Keep the raw replies too, not only the parsed numbers, so that you can re-check the parsing later without paying for new calls.

**Cost.** Every call is billed. Test on two or three texts, estimate the total, and run the full loop once.

## Getting ready for the in-class exercise

The in-class exercise asks you to write a function that rates texts on several dimensions and returns a dictionary, test it on one item, run it over two groups of texts, build a DataFrame, compare group means, and (optionally) plot the comparison and count how many dimensions are rated high. Here are the techniques, shown on different, made-up data that need no API key. Please work out the exercise itself on your own.

**A rating function with a safety net.** Your function will build a prompt, call the model, and parse the reply. The parsing part is the same idea as `parse_reply()` above; the key rule is that the function always returns a dictionary with the same keys, even when something goes wrong. To develop and test the rest of your code without spending money, you can write a stand-in that returns replies in the shape you asked for:

```python
import json
import pandas as pd

def fake_rate_politeness(text):
    """Stands in for a function that would call the model. It returns a
    reply in the shape we asked for, so the rest of the code can be tested
    offline, for free."""
    if 'please' in text.lower() or 'could you' in text.lower():
        reply = '{"politeness": 4, "clarity": 3}'
    else:
        reply = 'Here you go: {"politeness": 2, "clarity": 4}'
    try:
        return json.loads(reply)
    except json.JSONDecodeError:
        start, end = reply.find('{'), reply.rfind('}') + 1
        try:
            return json.loads(reply[start:end])
        except json.JSONDecodeError:
            return {'politeness': None, 'clarity': None}

print(fake_rate_politeness("Could you check this?"))
print(fake_rate_politeness("Check this now."))
```

```
{'politeness': 4, 'clarity': 3}
{'politeness': 2, 'clarity': 4}
```

The second reply has extra words before the JSON, so the first `json.loads()` fails and the "text between the braces" rescue recovers it. Note that the stand-in is only for testing your code; its "ratings" are not data.

**Collecting results with a group label.** Loop over each group of texts, rate each text, add the extra information (the text and its group) to the result dictionary, and append it to a list. In a real loop that calls an API, add a short `time.sleep(1)` between calls.

```python
import pandas as pd

def fake_rate(text):
    """Pretend rating function: in real work this would call the model."""
    made_up = {"Send it.":                                          {'politeness': 1, 'clarity': 4},
               "Please send the form by Friday.":                   {'politeness': 3, 'clarity': 5},
               "Could you kindly send it soon?":                    {'politeness': 5, 'clarity': 2},
               "Would you mind sending the signed form by Friday?": {'politeness': 5, 'clarity': 5}}
    return made_up[text]

groups = {'short': ["Send it.", "Please send the form by Friday."],
          'long':  ["Could you kindly send it soon?", "Would you mind sending the signed form by Friday?"]}

results = []
for group_name, texts in groups.items():
    for text in texts:
        row = dict(fake_rate(text))     # a copy, so the original dictionary is not changed
        row['text'] = text
        row['group'] = group_name
        results.append(row)

requests = pd.DataFrame(results)
print(requests[['group', 'politeness', 'clarity']])
print()
print(requests.dtypes)
```

```
   group  politeness  clarity
0  short           1        4
1  short           3        5
2   long           5        2
3   long           5        5

politeness    int64
clarity       int64
text            str
group           str
dtype: object
```

`groups.items()` gives the pairs of key and value, so the outer loop gets the group name and its list of texts together.

**Check the data types.** Rating columns should be numeric (`int64`). Text columns show as `object` or `str`, depending on your pandas version. If a *rating* column shows `float64` or `object`, some ratings are probably `None` or came back as text; look at those rows before you compute anything.

**Group means, and which way round to plot them.** `groupby()` splits the rows by a column, and selecting the rating columns before `.mean()` gives one mean per group and rating. When you plot a DataFrame with `.plot(kind='bar')`, pandas draws one *group of bars* per **row** and one bar (with a legend entry) per **column**. The `.T` attribute swaps rows and columns, so you can choose what goes on the x-axis:

```python
import pandas as pd
import matplotlib.pyplot as plt

requests = pd.DataFrame({'group': ['short', 'short', 'long', 'long'],
                         'politeness': [1, 3, 5, 5], 'clarity': [4, 5, 2, 5]})
means = requests.groupby('group')[['politeness', 'clarity']].mean()
print(means)
print()
print(means.T)

fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
means.plot(kind='bar', ax=axes[0], title='means: groups on the x-axis')
means.T.plot(kind='bar', ax=axes[1], title='means.T: ratings on the x-axis')
for ax in axes:
    ax.set_ylabel('mean rating (1 to 5)')
    ax.tick_params(axis='x', rotation=0)
fig.tight_layout()
```

```
       politeness  clarity
group                     
long          5.0      3.5
short         2.0      4.5

group       long  short
politeness   5.0    2.0
clarity      3.5    4.5
```

The left panel has the two groups on the x-axis with one bar per rating; the right panel has the two ratings on the x-axis with one bar per group. Both show the same numbers; pick the one that makes your comparison easiest to see, and give it axis labels and a title. Notice also that `groupby()` sorts the groups alphabetically (`long` before `short`).

**Counting across columns.** Comparing a table with a number gives a table of `True`/`False`, and summing counts the `True` values. The direction matters: `axis=0` sums *down* each column (one count per column), `axis=1` sums *across* each row (one count per row). Here, made-up sleep diaries for three people over four nights:

```python
import pandas as pd

# Made-up sleep diaries: hours slept by three people over four nights
sleep = pd.DataFrame({'night1': [7.5, 5.0, 8.0], 'night2': [6.0, 5.5, 8.5],
                      'night3': [7.0, 4.5, 7.5], 'night4': [8.0, 6.5, 9.0]},
                     index=['Person A', 'Person B', 'Person C'])
enough = sleep >= 7
print(enough)
print("\nPeople with enough sleep, per night (axis=0):")
print(enough.sum(axis=0))
print("\nNights with enough sleep, per person (axis=1):")
print(enough.sum(axis=1))
```

```
          night1  night2  night3  night4
Person A    True   False    True    True
Person B   False   False   False   False
Person C    True    True    True    True

People with enough sleep, per night (axis=0):
night1    2
night2    1
night3    2
night4    2
dtype: int64

Nights with enough sleep, per person (axis=1):
Person A    3
Person B    0
Person C    4
dtype: int64
```

Decide which question you are asking (per person or per night) and pick the axis that answers it. A per-row count can be stored as a new column with `df['new_name'] = ...` and then grouped and averaged like any other column.

**Common mistakes to avoid.** Writing your API key into the notebook; creating a new client inside your function instead of reusing the one from the setup cell; returning a dictionary whose keys differ from the ones later code expects; running the full loop before testing one item; re-running an expensive loop many times; and reading the averages of a handful of model ratings as facts about the world, rather than as the output of one instrument, with one prompt, on one day.

## Key ideas

- The idea behind language models is old: Shannon (1948, 1951) modeled English by predicting the next letter or word. N-gram models (from the 1970s), embeddings (word2vec, 2013), LSTMs (1997), attention (2014) and the transformer (2017) led to GPT-style models (from 2018), scaling (GPT-3, 2020), instruction tuning and RLHF (2022), and ChatGPT (November 2022).
- An LLM turns text into tokens and, one token at a time, computes a probability for every possible next token. Temperature reshapes those probabilities; sampling from them is the main reason answers vary.
- Embeddings represent meaning as vectors; cosine similarity compares them. They learn human biases along with meaning.
- From Python, you send a list of system, user and assistant messages and read the reply text. The model has no memory between calls; a conversation is the history you send.
- Ask for JSON, parse defensively, keep the expected keys, and turn failures into visible missing values. Plan for rate limits and estimate costs before a big loop.
- A prompt plus a model is a measurement instrument. Check its validity against human coders, its reliability across runs and wordings, and its biases. Never send identifiable participant data to an outside service, and record the model, prompt, settings and date.

## Further reading

All optional. The papers are classics that are easy to find by title.

- Turing, A. M. (1950). Computing machinery and intelligence. *Mind*, 59, 433–460.
- Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal*, 27.
- Shannon, C. E. (1951). Prediction and entropy of printed English. *Bell System Technical Journal*, 30.
- Weizenbaum, J. (1966). ELIZA: a computer program for the study of natural language communication between man and machine. *Communications of the ACM*, 9(1), 36–45.
- Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement*, 20, 37–46.
- Landauer, T. K., & Dumais, S. T. (1997). A solution to Plato's problem: the latent semantic analysis theory of acquisition, induction, and representation of knowledge. *Psychological Review*, 104, 211–240.
- Mikolov, T., Chen, K., Corrado, G., & Dean, J. (2013). Efficient estimation of word representations in vector space. arXiv preprint.
- Caliskan, A., Bryson, J. J., & Narayanan, A. (2017). Semantics derived automatically from language corpora contain human-like biases. *Science*, 356, 183–186.
- Vaswani, A., et al. (2017). Attention is all you need. *Advances in Neural Information Processing Systems*.
- Brown, T. B., et al. (2020). Language models are few-shot learners. *Advances in Neural Information Processing Systems*.
- Ouyang, L., et al. (2022). Training language models to follow instructions with human feedback. *Advances in Neural Information Processing Systems*.
- Jurafsky, D., & Martin, J. H. *Speech and Language Processing* (3rd edition draft, free online): <https://web.stanford.edu/~jurafsky/slp3/>. Chapters on n-gram language models, embeddings, transformers and large language models.
- OpenAI Python library: <https://github.com/openai/openai-python>
- OpenAI API documentation: <https://platform.openai.com/docs>
- Python `json` module: <https://docs.python.org/3/library/json.html>
- pandas `DataFrame.groupby`: <https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html>
- ELIZA (Wikipedia): <https://en.wikipedia.org/wiki/ELIZA>
- Transformer architecture (Wikipedia): <https://en.wikipedia.org/wiki/Transformer_(deep_learning)>
