# AI with Python: background reading

*Reading for Tutorial 14: AI with Python: language models, prompts and data. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

## Why read this?

In this tutorial you call a large language model (LLM) from Python, not to chat with it, but to use it as a **research instrument**: you give it short texts, ask for ratings in a fixed format, and turn its answers into a data set you can analyze. This reading explains where language models came from, what they actually do, how the Python library you will use works, and why a psychologist should treat an AI rating like any other measurement, with questions about validity and reliability. It ends with worked examples for the in-class exercise.

**A word about course rules.** The tutorial and its exercise use a language model deliberately, as the object of study and as a measurement tool, from your own Python code. That is the only place in this course where AI is used. The course rule still applies everywhere else: please do not use AI tools to write, fix or explain your code or your answers. Learning to program is like learning an instrument: nobody else can practice for you.

## A short history of AI and language

The question of whether machines could think was posed by **Alan Turing** in 1950. The term **artificial intelligence** was coined by **John McCarthy** and colleagues in their proposal for a summer workshop at Dartmouth College in 1956, which is often called the founding event of the field.

Psychology was involved early. In the mid-1960s **Joseph Weizenbaum** at MIT wrote **ELIZA**, first released in 1966,, a program that held typed conversations by matching keywords and turning the user's sentences into questions. Its most famous script, DOCTOR, imitated a Rogerian psychotherapist, reflecting the user's own words back as open-ended questions. ELIZA understood nothing, yet many people who used it felt understood; Weizenbaum reported that his own secretary asked him to leave the room so she could talk with it in private. Weizenbaum was troubled by this and became a lifelong critic of trusting computers with human judgment. The tendency to attribute understanding to a program that only produces plausible text is still called the **ELIZA effect**, and it is worth remembering whenever an LLM sounds confident.

The idea at the heart of today's language models is older still. In his 1948 paper that founded information theory, **Claude Shannon** showed that you could generate surprisingly English-like text by choosing each next word according to how often it followed the previous words in real text. Such **n-gram** models (a "bigram" looks at one previous word, a "trigram" at two) were the backbone of speech recognition and machine translation for decades. Their weakness: they only look a few words back, and they need enormous amounts of text to have seen enough word combinations.

**Neural networks** improved on this. *Recurrent* neural networks read a sentence one word at a time while carrying a kind of memory, and **long short-term memory** (LSTM) networks, introduced by Sepp Hochreiter and Jürgen Schmidhuber in 1997, made that memory last longer. But they still processed words one after another, which was slow to train.

In 2017 a team at Google published "Attention Is All You Need" (Vaswani and colleagues), introducing the **transformer**. Its key idea, **self-attention**, lets every word in a passage look directly at every other word to decide which ones matter for its meaning. In "The cat, which was small, chased the mouse", the model can link "cat" to "chased" in one step. Because transformers process a whole passage in parallel, they can be trained on vast amounts of text on modern hardware. OpenAI's first GPT model (*Generative Pre-trained Transformer*) appeared in 2018, and ChatGPT, released in late 2022, brought LLMs to the general public.

## What a language model actually does

An LLM is trained in two broad phases.

1. **Pretraining.** The model reads a huge collection of text and learns one task: predict the next **token** (a word or piece of a word) given everything before it. Doing that well forces it to pick up grammar, facts, styles of writing and patterns of reasoning that appear in the text. (Some other models, such as Google's BERT from 2018, are instead trained to fill in masked-out words in the middle of a sentence; GPT-style models predict the next token.)
2. **Fine-tuning.** The model is then trained further to follow instructions and to give helpful, safe answers. A well-known method is **reinforcement learning from human feedback** (RLHF): people rank several answers, and the model is adjusted toward the kind of answers people prefer. Developers also use other methods, such as training the model to follow a written set of principles.

When you send a prompt, the model produces its answer one token at a time, each time choosing among likely next tokens. A setting called **temperature** controls how adventurous that choice is: near 0 the model almost always picks the most likely token, so answers vary little between runs; higher values give more varied answers. This is why **the same prompt can give different answers**, which matters a lot when you use the model to measure something.

The basic idea, predicting the next word from the previous ones, can be shown with a tiny Shannon-style bigram model in plain Python:

```python
import random
from collections import defaultdict

text = ("i feel calm today . i feel tired but calm . today i feel hopeful . "
        "i am tired today . i am hopeful but tired .").split()

next_words = defaultdict(list)
for current, following in zip(text[:-1], text[1:]):
    next_words[current].append(following)

print("after 'feel':", next_words['feel'])
random.seed(3)
word, sentence = 'i', ['i']
for _ in range(6):
    word = random.choice(next_words[word])   # pick a next word seen in the text
    sentence.append(word)
print(' '.join(sentence))
```

A real LLM does the same kind of thing with billions of parameters, a context of thousands of tokens instead of one word, and vastly more training text.

**Tokens.** Models do not see words or letters but tokens, pieces produced by a method such as **byte-pair encoding**, which merges frequent character sequences into single units. Common words are one token; rare words are split into several. As a rule of thumb, OpenAI says that one token is about four characters of English text, roughly three quarters of a word. Tokens matter because API usage is **billed by tokens**, and because a model can only read a limited number of them at once.

## The tools: the OpenAI Python library, JSON and pandas

An **API** (*application programming interface*) is a way for one program to ask another for a service. The tutorial uses OpenAI's API through the official `openai` Python package. You create a **client** object once (it reads your secret key, which must never be written into a notebook), and then call methods on it. The tutorial shows both the older **Chat Completions** interface, `client.chat.completions.create(...)`, and the newer **Responses** interface, `client.responses.create(model=..., input=...)`, whose answer text is in `response.output_text`.

Here is the pattern, written so that it runs safely without a key. It only contacts the model when the environment variable `OPENAI_API_KEY` exists; otherwise it prints a message.

```python
import os

api_key = os.environ.get('OPENAI_API_KEY')
if api_key:
    from openai import OpenAI
    client = OpenAI(api_key=api_key)
    response = client.responses.create(
        model='gpt-4.1-mini',
        input='In one sentence, what is a Likert scale?',
    )
    print(response.output_text)
else:
    print("No OPENAI_API_KEY found: skipping the API call.")
```

Three facts from the tutorial are worth repeating: every call **costs money**; everything you send **leaves your computer**, so never send real participant data, names or anything personal; and the answers **can be wrong**.

To turn free text into data, the tutorial asks the model to answer in **JSON** (*JavaScript Object Notation*), a plain-text format for structured data that the programmer Douglas Crockford popularized in the early 2000s and that is now used by almost every web API. A JSON object looks like a Python dictionary, and Python's built-in `json` module converts between the two. **pandas** then turns a list of dictionaries into a table.

## AI as a measurement tool

Psychologists have long turned open-ended text into numbers. Trained research assistants follow a **coding scheme** to rate interview transcripts or diary entries, and researchers check that two coders agree, for example with **Cohen's kappa** (introduced by Jacob Cohen in 1960). Since the 1990s, programs such as **LIWC** (*Linguistic Inquiry and Word Count*), developed by James Pennebaker and colleagues, have counted words from dictionaries of emotional and psychological categories.

Asking an LLM to rate texts is a new way to do the same job, and it raises the same scientific questions:

- **Reliability.** Does the model give the same rating to the same text on different runs, or with slightly different wording of the prompt?
- **Validity.** Do its ratings agree with trained human coders, and with other measures of the same construct?
- **Bias.** Does it rate texts differently depending on dialect, culture or topic?
- **Transparency.** Exactly which model, prompt and settings produced the data? Models are updated over time, so record the model name.

A useful way to think about it: **a prompt is an experimental stimulus, and a prompt template is a measurement instrument.** Change the wording of the instrument and you may change what it measures, just as rewording a questionnaire item can change people's answers.

## Getting ready for the in-class exercise

The in-class exercise asks you to write a function that rates texts on several dimensions and returns a dictionary, test it on one item, run it over two conditions, build a DataFrame, compare condition means, and count how many dimensions are rated high. Here are the techniques, shown on made-up data that need no API key.

**Turning model text into a dictionary, safely.** Models sometimes wrap JSON in extra words. Try `json.loads()` first; if that fails, cut out the text between the first `{` and the last `}` and try again; if that fails too, return a dictionary with the expected keys set to `None`, so later code still finds every key.

```python
import json

KEYS = ['clarity', 'politeness']

def parse_ratings(raw_text):
    try:
        return json.loads(raw_text)
    except json.JSONDecodeError:
        print("Could not parse directly:", raw_text)
        try:
            start, end = raw_text.find('{'), raw_text.rfind('}') + 1
            return json.loads(raw_text[start:end])
        except json.JSONDecodeError:
            return {key: None for key in KEYS}

print(parse_ratings('{"clarity": 4, "politeness": 5}'))
print(parse_ratings('Sure! Here you go: {"clarity": 2, "politeness": 3} Hope this helps.'))
print(parse_ratings('I am not able to rate this.'))
```

The dictionary comprehension `{key: None for key in KEYS}` builds the safety-net dictionary from a list of keys, so you only list the keys once.

**Collecting results in a list of dictionaries.** Add the extra information (the text, the condition) to each result dictionary before appending it. In a real loop that calls an API, a short `time.sleep(1)` between calls helps you stay under the service's **rate limit**.

```python
import pandas as pd

fake_ratings = {   # pretend these came back from a rating function
    "Please send the form by Friday.": {'clarity': 5, 'politeness': 3},
    "Could you kindly send it soon?": {'clarity': 3, 'politeness': 5},
    "Send it.": {'clarity': 4, 'politeness': 1},
    "Would you mind sending the signed form by Friday?": {'clarity': 5, 'politeness': 5},
}
groups = {'short': ["Send it.", "Please send the form by Friday."],
          'long': ["Could you kindly send it soon?", "Would you mind sending the signed form by Friday?"]}

results = []
for group_name, texts in groups.items():
    for text in texts:
        ratings = fake_ratings[text]            # in the exercise: a call to your function
        row = dict(ratings)                     # copy, so the original is not changed
        row['text'] = text
        row['group'] = group_name
        results.append(row)

df = pd.DataFrame(results)
print(df)
print(df.columns.tolist())
print(df.dtypes)
```

**Check the data types.** Rating columns should be numeric (`int64`). If one shows `float64`, `object` or `str`, some ratings are probably `None` or came back as text; look at those rows before analyzing.

**Group means and a grouped bar plot.** `groupby()` splits the rows by a column, and selecting the rating columns before `.mean()` gives one mean per group and rating. When you plot a DataFrame with `.plot(kind='bar')`, pandas draws one *group of bars* per **row** and one bar per **column**, so you may need to transpose the table with `.T` to put the categories you want on the x-axis.

```python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({'group': ['short', 'short', 'long', 'long'],
                   'clarity': [4, 5, 3, 5], 'politeness': [1, 3, 5, 5]})
means = df.groupby('group')[['clarity', 'politeness']].mean()
print(means)

fig, ax = plt.subplots()
means.plot(kind='bar', ax=ax)          # try means.T.plot(kind='bar', ax=ax) and compare
ax.set_ylabel('mean rating (1 to 5)')
ax.set_title('Ratings by group')
```

**Counting across columns.** Comparing a table with a number gives a table of `True`/`False`, and summing counts the `True` values. The direction matters: `axis=0` sums *down* each column (one count per column), `axis=1` sums *across* each row (one count per row). Here, made-up sleep diaries for three people over four nights:

```python
import pandas as pd

sleep = pd.DataFrame({'night1': [7.5, 5.0, 8.0], 'night2': [6.0, 5.5, 8.5],
                      'night3': [7.0, 4.5, 7.5], 'night4': [8.0, 6.5, 9.0]},
                     index=['Person A', 'Person B', 'Person C'])
enough = sleep >= 7
print(enough)
print("people with enough sleep, per night:\n", enough.sum(axis=0))
print("nights with enough sleep, per person:\n", enough.sum(axis=1))
```

Decide which question you are asking (per person or per night) and pick the axis that answers it.

**Common mistakes to avoid.** Writing your API key into the notebook; creating a new client inside a function instead of reusing the one from the setup cell; returning a dictionary whose keys differ from the ones later code expects; re-running an expensive loop many times; and interpreting averages of eight AI ratings as if they were facts about the world rather than the output of one instrument on one day.

## Key ideas

- Language models grew from Shannon's n-grams (1948), through neural networks and LSTMs (1997), to the transformer (2017) and GPT-style models (from 2018).
- An LLM generates text one token at a time by predicting likely continuations; temperature controls how variable the answers are.
- The `openai` package sends prompts from Python through a client object; calls cost money and send your text to another company's servers.
- Asking for JSON turns free text into structured data that pandas can analyze.
- An AI rating is a measurement: check its reliability, validity and bias, and document the model and prompt.

## Further reading

- OpenAI Python library: <https://github.com/openai/openai-python>
- OpenAI API documentation: <https://platform.openai.com/docs>
- Python `json` module: <https://docs.python.org/3/library/json.html>
- pandas `DataFrame.groupby`: <https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html>
- ELIZA (Wikipedia): <https://en.wikipedia.org/wiki/ELIZA>
- Transformer architecture (Wikipedia): <https://en.wikipedia.org/wiki/Transformer_(deep_learning)>
