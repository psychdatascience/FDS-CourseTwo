*Reading for Tutorial 21: Neural networks VI, reinforcement learning. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Neural Networks VI: Reinforcement Learning, from Puzzle Boxes to Dopamine

There is a third way to learn, besides learning with a teacher (supervised) and finding structure without one (unsupervised): learning from **rewards**. Nobody tells the learner the right answer; it tries things and finds out what works. In Tutorial 21 you build agents that learn this way: a gambler choosing between two slot machines, a rat finding food in a maze, and a model of the dopamine neurons in your own brain. Reinforcement learning is the clearest example of an idea that psychology gave to AI and that AI then gave back to psychology and neuroscience. This reading tells that story and helps you prepare for the in-class exercise.

## Psychology's learning laws

In 1898 **Edward Thorndike** put hungry cats in *puzzle boxes* that opened when the cat pressed a lever or pulled a loop. At first the cats escaped by chance; over many trials they escaped faster and faster. Thorndike's **law of effect** says that actions followed by satisfying outcomes become more likely. Around the same time **Ivan Pavlov** studied **classical conditioning**: a dog learns that a sound predicts food and starts to salivate at the sound. Later, **B. F. Skinner** studied how rewards shape behaviour in great detail.

In 1951 **Robert Bush and Frederick Mosteller** wrote down learning as a simple mathematical rule. In 1972 **Robert Rescorla and Allan Wagner** proposed their famous model of conditioning: on every trial, the expectation $V$ moves a fraction $\alpha$ of the way toward what actually happened,

$$V \leftarrow V + \alpha\,(r - V).$$

The quantity $r - V$ is the **prediction error**: positive when things turn out better than expected, negative when worse, zero when the outcome was fully predicted. The key insight is that learning is driven by **surprise**. A beautiful demonstration is **blocking** (Leon Kamin, 1969): if a light already predicts food perfectly, adding a tone alongside the light teaches the animal almost nothing about the tone, because there is no surprise left to learn from. The first code example below shows the Rescorla–Wagner model reproducing blocking.

## Exploring or exploiting?

A learner that always picks the option it currently thinks is best may never discover that another option is better. Trying alternatives is called **exploring**; using what you know is **exploiting**. The mathematician **Herbert Robbins** (1952) formalised this dilemma as the **multi-armed bandit problem**, named after slot machines ("one-armed bandits"). In the tutorial the agent explores with a **softmax** whose **temperature** sets how random its choices are; the maze agent uses **epsilon-greedy**: with a small probability it makes a random move. Brain-imaging studies suggest that people's exploratory choices in bandit tasks engage different brain regions than their exploitative ones (Daw and colleagues, 2006).

## From rewards now to rewards later

Rescorla–Wagner learns about rewards that arrive right away. But in a maze, the food comes only at the end of a long path. How can the first step get credit? In 1948 **Edward Tolman** had already shown that rats build a **cognitive map** of a maze. In computer science, **Richard Bellman's** dynamic programming (1950s) showed how the value of a situation can be defined by the reward you get plus the value of where you end up next.

**Richard Sutton** turned this into a learning rule, **temporal-difference (TD) learning** (1988): the prediction error compares the reward plus the *next* prediction with the *current* prediction. **Christopher Watkins** (1989, PhD thesis) introduced **Q-learning**, which learns a value for every action in every situation, the Q-table of the tutorial's maze; with **Peter Dayan** he later proved that it converges (1992). Sutton and **Andrew Barto** wrote the textbook that defined the field, *Reinforcement Learning: An Introduction*, and they received the 2024 ACM Turing Award, often called the Nobel Prize of computing.

## Dopamine: the brain's prediction error

In the 1990s **Wolfram Schultz** recorded dopamine neurons in monkeys. Early in training the neurons fired when juice arrived. After the monkeys learned that a light predicted the juice, the neurons fired at the **light** and no longer at the juice. And when the expected juice was withheld, their activity **dipped** below baseline at the moment the juice should have come. This is exactly the pattern of a TD prediction error. In 1997 Schultz, Dayan and **Read Montague** published this connection in *Science*: one of the most celebrated meetings of AI, psychology and neuroscience. Today, fitting reinforcement-learning models to people's choices (for example to estimate their learning rates) is a standard method in **computational psychiatry**, used to study conditions such as depression and addiction.

## Deep reinforcement learning

A Q-table needs one row per situation, which is impossible for a game of Go or a video game seen as pixels. The solution is to replace the table with a **neural network** that estimates Q-values. Gerald Tesauro's **TD-Gammon** learned backgammon at a very high level by playing against itself (1990s). In 2015 a team at DeepMind (Mnih and colleagues) trained a **deep Q-network** that learned to play dozens of Atari video games from the screen pixels, and in 2016 **AlphaGo** defeated the Go champion Lee Sedol. Reinforcement learning from human feedback is also one of the steps used to fine-tune large language models.

## The tools

The tutorial's agents are written in NumPy: a few lines for the bandit, a Q-table of shape `(rows, columns, moves)` for the maze, and a TD rule for the dopamine model. In section 7 you replace the Q-table with a small **PyTorch** network, the same idea as a deep Q-network, and let autograd compute the gradients.

## More code examples

**Blocking with Rescorla–Wagner.** In phase 1 a light alone predicts food. In phase 2 a light and a tone appear together, followed by food. With one shared prediction error, the tone learns almost nothing, because the light already predicts the food. A control group that never had phase 1 learns about the tone normally.

```python
import numpy as np

def rescorla_wagner(trials, alpha=0.3):
    V = {'light': 0.0, 'tone': 0.0}
    for cues, r in trials:
        prediction = sum(V[c] for c in cues)
        error = r - prediction                 # one shared prediction error
        for c in cues:
            V[c] += alpha * error
    return V

phase1 = [(['light'], 1.0)] * 30
phase2 = [(['light', 'tone'], 1.0)] * 30
blocked = rescorla_wagner(phase1 + phase2)
control = rescorla_wagner(phase2)
print(f"tone value after blocking : {blocked['tone']:.2f}")
print(f"tone value in the control : {control['tone']:.2f}")
```

**Q-learning in a corridor.** Five squares in a row, food at the right end. Each step costs a little. After training, the value of moving right grows toward the food, and it is discounted by $\gamma$ for every extra step needed.

```python
import numpy as np

rng = np.random.default_rng(0)
N, alpha, gamma, epsilon = 5, 0.5, 0.9, 0.2
Q = np.zeros((N, 2))                     # actions: 0 = left, 1 = right

for episode in range(200):
    s = 0
    while s != N - 1:
        a = rng.integers(2) if rng.random() < epsilon else int(np.argmax(Q[s]))
        s2 = max(0, s - 1) if a == 0 else s + 1
        r = 1.0 if s2 == N - 1 else -0.01
        target = r + (0 if s2 == N - 1 else gamma * Q[s2].max())
        Q[s, a] += alpha * (target - Q[s, a])
        s = s2

print('value of moving right from each square:', Q[:-1, 1].round(2))
```

**Optimism encourages exploration.** An agent that always chooses greedily, starting with low expectations, can get stuck on the first option that pays anything. Starting with *high* expectations makes every option disappointing until tried, so the agent samples them all. (This idea, *optimism in the face of uncertainty*, is a standard bandit strategy.)

```python
import numpy as np

def greedy_run(start, seed):
    rng = np.random.default_rng(seed)
    p_win = np.array([0.3, 0.7])            # option 1 is better
    V = np.array([start, start])
    for t in range(100):
        a = int(np.argmax(V))               # always exploit, no randomness
        r = float(rng.random() < p_win[a])
        V[a] += 0.1 * (r - V[a])
    return a

for start in [0.0, 1.0]:
    picks = [greedy_run(start, s) for s in range(200)]
    print(f'start value {start}: ends on the better option in {np.mean(picks) * 100:.0f}% of runs')
```

## Getting ready for the in-class exercise

**The update rule by hand.** For each trial, compute the prediction error $\delta = r - V$ of the option that was **chosen**, then $V \leftarrow V + \alpha\,\delta$. Options that were not chosen are not updated. Here is a different example, with $\alpha = 0.25$ and a value starting at 0:

```python
alpha, V = 0.25, 0.0
for r in [1, 1, 0]:
    delta = r - V
    V = V + alpha * delta
    print(f'reward {r}: error {delta:+.3f}, new value {V:.3f}')
```

**From values to choice probabilities.** With two options, the softmax reduces to the logistic function of the **difference** in values, divided by the temperature: $P(A) = 1 / (1 + e^{-(V_A - V_B)/T})$. A low temperature makes choices nearly deterministic, a high one nearly random. Here with values 0.6 and 0.4:

```python
import numpy as np

VA, VB = 0.6, 0.4
for T in [0.05, 0.2, 1.0, 5.0]:
    print(f'temperature {T:4}: P(A) = {1 / (1 + np.exp(-(VA - VB) / T)):.3f}')
```

**Epsilon-greedy.** With probability $\varepsilon$ the agent picks a random action from **all** actions, which can include the best one by chance; otherwise it picks the best action. A quick simulation shows how often it ends up on its best action, here with three actions and $\varepsilon = 0.3$. Before running it, try to predict the number by reasoning about both ways the best action can be chosen.

```python
import numpy as np

rng = np.random.default_rng(0)
epsilon, n_actions, best = 0.3, 3, 0
choices = [rng.integers(n_actions) if rng.random() < epsilon else best for _ in range(100_000)]
print('fraction of best-action choices:', np.mean(np.array(choices) == best).round(3))
```

**Averaging over runs.** One learner's choices are noisy, because rewards are random. To see the typical behaviour, run the same learner with many seeds, collect the results in a list, turn it into an array of shape `(runs, trials)` and average down the runs with `.mean(axis=0)`:

```python
import numpy as np

runs = []
for seed in range(50):
    rng = np.random.default_rng(seed)
    runs.append(np.cumsum(rng.random(10) < 0.7))     # wins so far, on each of 10 trials
runs = np.array(runs)
print(runs.shape)
print('average wins so far:', runs.mean(axis=0).round(2))
```

**Changing the world by redefining a function.** In a notebook, if you define a function again with the same name, the new definition replaces the old one, and any function that calls it **by name** will use the new version from then on. Copy the original first, change only what you need, and keep everything else the same:

```python
def reward(x):
    return 1.0 if x == 3 else 0.0

def total(xs):
    return sum(reward(x) for x in xs)

print(total([1, 3, 3]))
def reward(x):                     # a new rule: 2 is now dangerous
    if x == 2:
        return -1.0
    return 1.0 if x == 3 else 0.0
print(total([1, 2, 3]))            # total() now uses the new reward
```

**Following a schedule.** To present some trials with a reward and some without, pass a list of `True`/`False` values and loop over it with `for k, rewarded in enumerate(schedule):`, giving the reward only when `rewarded` is `True`. Then look at the prediction error at two moments: when the cue appears and when the reward is (or should be) delivered.

**Explaining in your own words.** Say what the agent keeps track of, how a surprise changes its expectations, and why it should sometimes try the option it believes is worse.

## Key ideas

- Learning from rewards has deep roots in psychology: Thorndike's law of effect, Pavlov's conditioning, and the Rescorla–Wagner rule (1972).
- Learning is driven by the **prediction error**, the difference between what happened and what was expected; blocking shows that without surprise there is no learning.
- Exploration versus exploitation is the bandit dilemma; softmax temperature and epsilon-greedy are two ways to explore.
- TD learning (Sutton, 1988) and Q-learning (Watkins, 1989) extend prediction errors to rewards that come later.
- Dopamine neurons signal a TD-like prediction error (Schultz, Dayan & Montague, 1997).
- Replacing the Q-table with a neural network gives deep reinforcement learning (TD-Gammon, DQN, AlphaGo).

## Further reading

- Sutton, R. S., & Barto, A. G. (2018). *Reinforcement Learning: An Introduction* (2nd ed.). MIT Press. Free online: http://incompleteideas.net/book/the-book-2nd.html
- Schultz, W., Dayan, P., & Montague, P. R. (1997). A neural substrate of prediction and reward. *Science*, 275, 1593–1599. https://doi.org/10.1126/science.275.5306.1593
- Rescorla, R. A., & Wagner, A. R. (1972). A theory of Pavlovian conditioning: variations in the effectiveness of reinforcement and nonreinforcement. In A. H. Black & W. F. Prokasy (Eds.), *Classical Conditioning II* (pp. 64–99). Appleton-Century-Crofts.
- Niv, Y. (2009). Reinforcement learning in the brain. *Journal of Mathematical Psychology*, 53, 139–154. https://doi.org/10.1016/j.jmp.2008.12.005
- Mnih, V., et al. (2015). Human-level control through deep reinforcement learning. *Nature*, 518, 529–533. https://doi.org/10.1038/nature14236
