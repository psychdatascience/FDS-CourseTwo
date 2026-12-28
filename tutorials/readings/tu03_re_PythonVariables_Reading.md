# Background reading: Python objects, types, ifs, loops and functions

*Reading for Tutorial 03: Python review: objects, types, ifs, loops and functions. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

Tutorial 03 is a review of the core of Python: the objects your programs work with, the types of those objects, and the three structures that every program is built from, namely decisions (`if`), repetition (loops) and reusable pieces of code (functions). This reading gives you some background on Python itself, a friendly tour of the ideas, extra examples, and tips for the in-class exercise.

## A short history of Python

Python was created by the Dutch programmer **Guido van Rossum**. He started working on it in late 1989, as a hobby project over the Christmas holidays, while working at a research institute in Amsterdam, and released the first public version in 1991. The name has nothing to do with snakes: van Rossum was a fan of the British comedy series *Monty Python's Flying Circus*.

From the start, Python was designed to be easy to read. It uses indentation (spaces at the start of a line) to show which lines belong together, where many other languages use curly braces. Its community summarized its philosophy in a short poem by Tim Peters called *The Zen of Python*, which you can read by running `import this`. Two of its lines are "Readability counts" and "Errors should never pass silently."

Python 3, released in 2008, cleaned up many old inconsistencies, and the older Python 2 was officially retired in 2020. Everything in this course is Python 3.

### Why Python in psychology and neuroscience?

Python is free, runs on every operating system, and has a huge collection of libraries for science, many of which you will meet this semester (NumPy, Matplotlib, pandas, seaborn, scikit-learn). Psychologists use it at every stage of research. **PsychoPy**, created by Jonathan Peirce and first described in a 2007 paper, is a Python package for running experiments that present stimuli and record responses with precise timing. Neuroscientists analyse brain recordings with Python packages such as MNE-Python (for EEG and MEG data). And of course Python is used to clean data, run statistics and make figures. Learning the basics well pays off in all of these.

## Everything is an object

In Python, every piece of data, whether a number, a piece of text or a list, is an **object**. Each object has:

- a **type**, which decides what you can do with it (you can divide numbers, but not words);
- a **value**, the data itself;
- an **identity**, a number that tells objects apart while your program runs, which you can see with `id()`.

A **variable** (or **name**) is like a sticky label attached to an object. Writing `rt = 512` creates an integer object with the value 512 and sticks the label `rt` on it. Python is **dynamically typed**: labels have no fixed type, so the same name can later be stuck on a string or a list. The type belongs to the object, not to the name.

Names must start with a letter or an underscore and can contain letters, digits and underscores, but no spaces or symbols such as `@` or `#`. Choose names that say what they hold: `mean_rt` is clearer than `x`.

### The main built-in types

| Type | What it holds | Example |
|---|---|---|
| `bool` | True or False | `True` |
| `int` | whole numbers | `42`, `-7` |
| `float` | numbers with decimals | `3.14`, `0.512` |
| `str` | text | `"hello"` |
| `tuple` | an ordered collection that cannot change | `(1, "a", 2.5)` |
| `list` | an ordered collection that can change | `[1, "a", 2.5]` |
| `dict` | values stored under keys | `{"age": 21}` |
| `NoneType` | "no value" | `None` |

Python has a few more (such as `set` for unordered collections of unique items, and `complex` for complex numbers), but these are the ones you will use most.

### Mutable and immutable objects

Some objects can be changed after they are made; others cannot. Think of a **mutable** object as a backpack: you can open it and add or remove items, and it is still the same backpack. Lists and dictionaries are mutable. An **immutable** object is like a sealed jar: to "change" it, you make a new jar. Numbers, strings and tuples are immutable.

This matters because two names can be stuck on the *same* object. If that object is mutable, a change made through one name is visible through the other. With immutable objects, this surprise cannot happen, because "changing" one always creates a new object.

## Ifs, loops and functions: the backbone of programs

**`if` statements** let a program choose. A condition (something that is `True` or `False`) decides which block of indented code runs. `elif` ("else if") and `else` handle the other cases. A cousin of `if` is `try`/`except`, which lets a program attempt something that might fail and decide what to do if it does.

**Loops** repeat work. A `for` loop goes through the items of a collection (or a `range` of numbers) one at a time. A `while` loop keeps going as long as a condition stays `True`, which is useful when you do not know in advance how many repetitions you need. Inside any loop, `break` stops it early.

**Functions** package code under a name so you can reuse it. You define one with `def`, give it **parameters** (its inputs), and send a result back with `return`. A short description in triple quotes on the first line of the body, called a **docstring**, tells users (and `help()`) what the function does.

Together these let you write code such as: "for every participant (loop), if their accuracy is below chance (if), exclude them, and compute their mean reaction time (function)".

## More examples to try

All of these run in a notebook cell as they are.

**Example 1: two names, one list.** Because lists are mutable, changing the list through one name changes what the other name sees. The `is` operator asks "are these the same object?", and `.copy()` makes a separate object.

```python
session_a = [512, 498, 530]
session_b = session_a          # a second label on the same list
session_b.append(601)
print(session_a)               # the new value shows up here too
print(session_a is session_b)  # True: one object, two names

session_c = session_a.copy()   # a new, separate list
session_c.append(999)
print(session_a)               # unchanged this time
print(session_a is session_c)  # False
```

**Example 2: types decide what operations mean.** The same symbol can do different jobs depending on the types involved, and Python stops with an error when a combination makes no sense.

```python
print(3 * 4)           # multiplication of numbers: 12
print("ab" * 3)        # repetition of a string: ababab
print([0, 1] * 2)      # repetition of a list: [0, 1, 0, 1]
print(type(7 / 2))     # dividing two ints gives a float
print(float("2.75") + 1)

try:
    print("ten" / 2)
except TypeError as err:
    print("TypeError:", err)
```

**Example 3: an experiment stored as a dictionary of dictionaries.** Real data are often nested. Each pair of square brackets reaches one level deeper, read from left to right.

```python
study = {
    "title": "Face memory",
    "sessions": {
        "day1": {"n_trials": 120, "rts": [455, 512, 498]},
        "day2": {"n_trials": 100, "rts": [430, 470]},
    },
}
day1 = study["sessions"]["day1"]
print(day1["n_trials"])
print(study["sessions"]["day2"]["rts"][-1])   # last RT of day 2
print(list(study["sessions"].keys()))
```

**Example 4: a loop that builds up a result.** Starting with an empty container and adding to it inside a loop is one of the most useful patterns in programming. `enumerate()` gives you both the position and the item.

```python
responses = ["yes", "no", "yes", "yes", "no"]
yes_positions = []
for position, answer in enumerate(responses):
    if answer == "yes":
        yes_positions.append(position)
print(yes_positions)
print(f"{len(yes_positions)} of {len(responses)} answers were yes")
```

**Example 5: a `while` loop that stops on a condition.** Here we halve a learning rate until it drops below a threshold, without knowing in advance how many halvings it takes. The `%` (modulo) operator gives the remainder of a division; here it tells us whether the step number is even.

```python
rate = 1.0
step = 0
while rate >= 0.01:
    rate = rate / 2
    step += 1
    parity = "even" if step % 2 == 0 else "odd"
    print(f"step {step} ({parity}): rate = {rate:.4f}")
print(f"It took {step} halvings.")
```

**Example 6: a function with a docstring, a default argument and a friendly check.** This function returns a result instead of printing it, so other code can use the result. It checks its input first and handles a wrong type gracefully instead of crashing.

```python
def mean_rt(rts, unit="ms"):
    """Return the mean of a list of reaction times.

    rts  : a list of numbers
    unit : "ms" (default) or "s"; with "s" the result is in seconds
    Returns None, with a message, if rts is not a non-empty list.
    """
    if not isinstance(rts, list) or len(rts) == 0:
        print("Please give me a non-empty list of reaction times.")
        return None
    mean = sum(rts) / len(rts)
    if unit == "s":
        mean = mean / 1000
    return mean

print(mean_rt([500, 520, 480]))
print(mean_rt([500, 520, 480], unit="s"))
print(mean_rt("fast"))
help(mean_rt)
```

## Getting ready for the in-class exercise

The in-class exercise has three parts: objects and names, types and collections, and small programs with ifs, loops and functions. Here is what will help most.

**Compare, don't memorize.** When you use `id()`, the numbers themselves are meaningless and change every time you restart the kernel. What matters is whether two ids are the *same* or *different* at a given moment. Print them side by side with an f-string, such as `print(f"{id(a)} {id(b)}")`, so they are easy to compare. `%whos` lists every name you have made, with its type and value.

**Predict, then run.** For questions that ask you to discover a rule, write down what you expect *before* running each line, then compare. The interesting cases are the ones where you were wrong. Try a wide variety of inputs, including unusual ones.

**Know the conversion functions.** `int()`, `float()`, `str()` and `bool()` each try to make a new object of their type from what you give them. Some conversions always work, some depend on the value, and some raise an error. Check the result with `type()` whenever you are not sure what you have.

**Let errors be informative, not fatal.** When you expect a line to fail, wrap it in `try`/`except` (as in Example 2) and print the error's name and message. That way the notebook keeps running from top to bottom, and you can read exactly what Python objected to. The *last* line of a red error message is usually the most useful one.

**Index nested collections one level at a time.** If `data[...][...]` gives you something unexpected, split it: store the first step in a variable, display it, and only then index again (as with `day1` in Example 3). Remember that list positions start at 0.

**Build programs in small, tested steps.** For the function and loop questions, first get the core idea working on one input you can check by hand, then wrap it in a loop, then in a function. Some tips:

- `return` sends a value back; `print` only shows it. A function that should give a result must `return` it.
- Make sure every `while` loop changes something that will eventually make its condition `False`, or it will run forever. If that happens, use **Kernel > Interrupt**.
- Variables that a loop must start fresh for each new item need to be reset *inside* the outer loop.
- Test with inputs whose answers you already know, including edge cases (the smallest allowed value, a wrong type, a very large number).
- Don't call `input()` inside a function that should run without anyone typing.

## Key ideas

- Python was created by Guido van Rossum (first released in 1991) and was designed to be readable.
- Everything in Python is an object with a type, a value and an identity; names are labels on objects.
- Mutable objects (lists, dicts) can change in place; immutable ones (numbers, strings, tuples) cannot.
- `if` chooses, loops repeat, and functions package reusable code; `return` hands back a result.
- Test small pieces first, read error messages from the bottom, and use `try`/`except` for lines you expect to fail.

## Further reading

- The official Python tutorial: <https://docs.python.org/3/tutorial/>
- Built-in types, in the Python documentation: <https://docs.python.org/3/library/stdtypes.html>
- Defining functions, in the Python tutorial: <https://docs.python.org/3/tutorial/controlflow.html#defining-functions>
- The Zen of Python (PEP 20): <https://peps.python.org/pep-0020/>
- The PEP 8 style guide for Python code: <https://peps.python.org/pep-0008/>
- PsychoPy, for running experiments in Python: <https://www.psychopy.org>
