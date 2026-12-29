*Reading for Tutorial 21: Neural networks VI, reinforcement learning. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Neural Networks VI: Reinforcement Learning, from Puzzle Boxes to Dopamine

There is a third way to learn, besides learning with a teacher (supervised) and finding structure without one (unsupervised): learning from **rewards**. Nobody tells the learner the right answer; it tries things and finds out what works. In [Tutorial 21](../tu21_ReinforcementLearning_PreClass.ipynb) you build agents that learn this way (a gambler choosing between two slot machines, a rat finding food in a maze, and a model of the dopamine neurons in your own brain) and then turn the gambler's learning rule around, fitting it to choices to measure how a (simulated) participant learns.

Reinforcement learning is the clearest example of an idea that psychology gave to AI and that AI then gave back to psychology and neuroscience. This reading tells that story in more detail than the tutorial can, explains the main quantities (states, actions, rewards, values, discounting and the prediction error) slowly, and connects them to conditioning, dopamine, decision making and the difference between habits and goals. It also gives many small NumPy examples; every one was run, and its printed output is shown under it. The last section, *Getting ready for the in-class exercise*, is the most practical. The reading takes about 25 minutes, and its sections can be read separately.

## 1. Psychology's learning laws

In 1898 **Edward Thorndike** put hungry cats in *puzzle boxes* that opened when the cat pressed a lever or pulled a loop, with food waiting outside. At first the cats escaped by accident, after much scratching and pushing. Over many trials the useless movements dropped out and the cats escaped faster and faster. Thorndike did not see sudden insight; he saw a gradual strengthening of whatever had worked. He later (1911) stated it as the **law of effect**: responses followed by a satisfying outcome become more likely in that situation, and responses followed by discomfort become less likely. That is reinforcement learning in one sentence.

Around the same time, **Ivan Pavlov** in St Petersburg studied **classical conditioning**: a dog that repeatedly hears a sound before food comes to salivate at the sound itself. Pavlov's dogs did not have to do anything; they learned what **predicts** food. Thorndike's cats learned what to **do**. Reinforcement learning has kept both halves: learning to predict (values) and learning to act (choices).

In the 1930s **B. F. Skinner** built the operant chamber (the "Skinner box"), in which an animal presses a lever or pecks a key and rewards are delivered by a programmed schedule. With **Charles Ferster** he documented in *Schedules of Reinforcement* (1957) how the timing and probability of rewards shape behaviour in remarkably regular ways. In 1961 **Richard Herrnstein** described the **matching law**: when two options pay off at different rates, animals divide their responses roughly in proportion to the rewards each option provides.

## 2. Learning from surprise: Bush, Mosteller, Rescorla and Wagner

Psychologists also wrote learning down as mathematics. In 1951 **Robert Bush and Frederick Mosteller** proposed that on each trial the probability of a response moves a fixed fraction of the way towards its maximum. In 1972 **Robert Rescorla and Allan Wagner** proposed the model of conditioning that is still the starting point of the field. On every trial, the expectation $V$ moves a fraction $\alpha$ of the way towards what actually happened:

$$\delta = r - V, \qquad V \leftarrow V + \alpha\,\delta.$$

The quantity $\delta$ is the **prediction error**: positive when things turn out better than expected, negative when worse, zero when the outcome was fully predicted. The **learning rate** $\alpha$, between 0 and 1, sets how big a step each error causes. Here is the rule on 15 trials in which a cue is always followed by food:

```python
import numpy as np

alpha, V = 0.2, 0.0                  # learning rate; the expectation starts at 0
for trial in range(1, 16):
    r = 1.0                          # the cue is followed by food on every trial
    delta = r - V                    # prediction error
    V += alpha * delta
    if trial in (1, 2, 3, 5, 10, 15):
        print(f'trial {trial:2d}: error {delta:.3f}, expectation now {V:.3f}')
```

Output:

```text
trial  1: error 1.000, expectation now 0.200
trial  2: error 0.800, expectation now 0.360
trial  3: error 0.640, expectation now 0.488
trial  5: error 0.410, expectation now 0.672
trial 10: error 0.134, expectation now 0.893
trial 15: error 0.044, expectation now 0.965
```

The expectation rises quickly at first and then more and more slowly, because each step is proportional to the remaining error. This **negatively accelerated** learning curve is what conditioning experiments typically show. After $n$ trials the remaining error is $(1 - \alpha)^n$, here $0.8^{15} \approx 0.035$, the same exponential fading that reappears in the leaky memory of recurrent networks (the optional Tutorial 23).

The key insight of Rescorla and Wagner is that learning is driven by **surprise**, not by mere pairing. When several cues are present, they **share** one prediction error: their predictions add up, and all of them are corrected by the same error. A striking consequence is **blocking**, discovered by **Leon Kamin** (1969). If a light already predicts food perfectly, then adding a tone alongside the light teaches the animal almost nothing about the tone, even though the tone is paired with food many times:

```python
import numpy as np

def rescorla_wagner(trials, alpha=0.3):
    V = {'light': 0.0, 'tone': 0.0}
    for cues, r in trials:
        prediction = sum(V[c] for c in cues)   # the cues present add up their predictions
        error = r - prediction                 # one shared prediction error
        for c in cues:
            V[c] += alpha * error
    return V

phase1 = [(['light'], 1.0)] * 30
phase2 = [(['light', 'tone'], 1.0)] * 30
blocked = rescorla_wagner(phase1 + phase2)
control = rescorla_wagner(phase2)
print(f"tone value after blocking : {blocked['tone']:.2f}")
print(f"tone value in the control : {control['tone']:.2f}  (light {control['light']:.2f})")
```

Output:

```text
tone value after blocking : 0.00
tone value in the control : 0.50  (light 0.50)
```

After blocking, the tone's value is 0.00; in the control group, where the light and tone are trained together from the start, they share the prediction and each gets 0.50. The tone was paired with food 30 times in both groups. The difference is that in the blocking group there was **no surprise left to learn from**. A few years earlier, Rescorla (1968) had shown a related result: what matters for conditioning is not how often a cue and an outcome occur together, but whether the cue makes the outcome **more likely than it would be otherwise**.

## 3. The language of reinforcement learning

Computer scientists turned these ideas into a general framework. An **agent** interacts with an **environment** in steps. At each step $t$:

- the environment is in a **state** $s_t$ (for the rat: which square it is on);
- the agent chooses an **action** $a_t$ (up, down, left, right);
- the environment moves to a new state $s_{t+1}$ and gives a **reward** $r_{t+1}$ (food, a small cost, nothing).

The agent's way of choosing actions is its **policy**. Its goal is not the next reward but the **return**, the sum of all future rewards, usually **discounted** so that rewards further in the future count less:

$$G_t = r_{t+1} + \gamma\, r_{t+2} + \gamma^2 r_{t+3} + \dots, \qquad 0 \le \gamma \le 1.$$

The **discount factor** $\gamma$ sets how patient the agent is. A reward $k$ steps away is worth $\gamma^k$ of a reward now:

```python
import numpy as np

print('value now of a reward of 1 that arrives k steps later, gamma ** k:')
for gamma in [0.5, 0.9, 0.99]:
    print(f'  gamma {gamma}:', [round(gamma ** k, 3) for k in (1, 5, 10, 50)])

# 10 dollars at day d versus 15 dollars at day d + 5
def exponential(amount, delay, gamma=0.95):
    return amount * gamma ** delay
def hyperbolic(amount, delay, k=0.2):
    return amount / (1 + k * delay)

for d in [0, 30]:
    for name, f in [('exponential', exponential), ('hyperbolic ', hyperbolic)]:
        choice = '10 sooner' if f(10, d) > f(15, d + 5) else '15 later'
        print(f'choice made {d:2d} days ahead, {name}: prefers {choice}')
```

Output:

```text
value now of a reward of 1 that arrives k steps later, gamma ** k:
  gamma 0.5: [0.5, 0.031, 0.001, 0.0]
  gamma 0.9: [0.9, 0.59, 0.349, 0.005]
  gamma 0.99: [0.99, 0.951, 0.904, 0.605]
choice made  0 days ahead, exponential: prefers 15 later
choice made  0 days ahead, hyperbolic : prefers 10 sooner
choice made 30 days ahead, exponential: prefers 15 later
choice made 30 days ahead, hyperbolic : prefers 15 later
```

With $\gamma = 0.5$ a reward ten steps away is worth almost nothing; with $\gamma = 0.99$ it is still worth 90%. The second part of the output connects discounting with a classic finding in the psychology of choice. People and animals do not seem to discount exponentially ($\gamma^k$), but more steeply for short delays than for long ones, a pattern described well by a **hyperbola**, $1/(1 + k\,D)$ for a delay $D$ (George Ainslie, 1975; James Mazur, 1987). The code compares a choice between 10 dollars on some day and 15 dollars five days later. The exponential discounter always prefers 15 later. The hyperbolic discounter prefers 15 later when both rewards are a month away, but switches to 10 now when the sooner reward is immediate. Such **preference reversals** are a formal model of impulsivity and of failures of self-control, and they are studied in addiction research.

Two quantities sit at the centre of reinforcement learning:

- the **value** of a state, $V(s)$: the expected return when starting from $s$ and following the policy;
- the **action value**, $Q(s, a)$: the expected return when taking action $a$ in state $s$ and following the policy afterwards. The tutorial's maze stores one $Q$ for every square and move.

**Richard Bellman's** dynamic programming (1950s) gave these values a recursive form, the **Bellman equation**: the value of a state is the reward you expect next plus the discounted value of where you expect to end up,

$$V(s) = \mathbb{E}\big[\, r_{t+1} + \gamma\, V(s_{t+1}) \mid s_t = s \,\big].$$

If you know the environment's rules completely, you can solve this equation by computation alone. The interesting question for psychology is how to *learn* values from experience, when you do not know the rules.

## 4. Temporal-difference learning

The Rescorla–Wagner rule learns about rewards that arrive right away. But in a maze, the food comes only at the end of a long path. How does the first turn get credit for food that arrives ten steps later? **Marvin Minsky** (1961) called this the **credit assignment problem**. An early answer came from **Arthur Samuel's** checkers program (1959), which improved its evaluation of a board position by comparing it with its evaluation a few moves later.

**Richard Sutton** turned this idea into a general learning rule, **temporal-difference (TD) learning** (1988). It uses the Bellman equation as a target: after one step, compare the current prediction $V(s_t)$ with the reward received plus the discounted **next** prediction,

$$\delta_t = r_{t+1} + \gamma\, V(s_{t+1}) - V(s_t), \qquad V(s_t) \leftarrow V(s_t) + \alpha\, \delta_t.$$

This is Rescorla–Wagner with one change: the target is no longer just the reward $r$, but the reward **plus what you now expect for the future**. The prediction at one moment is corrected by the prediction at the next moment, so predictions can be learned before any reward arrives. Sutton and **Andrew Barto** had already proposed, in a 1981 *Psychological Review* paper, a model of classical conditioning built on this idea.

Here is TD(0) on a chain of five states, walked from left to right, with a reward of 1 on leaving the last state:

```python
import numpy as np

# A chain of 5 states, walked from left to right; a reward of 1 on leaving the last state.
n, alpha, gamma = 5, 0.1, 0.9
V = np.zeros(n + 1)                       # V[5] is the end: its value stays 0
for episode in range(300):
    for s in range(n):
        r = 1.0 if s == n - 1 else 0.0
        delta = r + gamma * V[s + 1] - V[s]   # the TD error
        V[s] += alpha * delta
    if episode + 1 in (1, 10, 300):
        print(f'after {episode + 1:3d} episodes: V =', V[:n].round(3))
print('true values gamma ** (steps to go):', np.array([gamma ** (n - 1 - s) for s in range(n)]).round(3))
```

Output:

```text
after   1 episodes: V = [0.  0.  0.  0.  0.1]
after  10 episodes: V = [0.001 0.009 0.057 0.238 0.651]
after 300 episodes: V = [0.656 0.729 0.81  0.9   1.   ]
true values gamma ** (steps to go): [0.656 0.729 0.81  0.9   1.   ]
```

After one episode only the last state has learned anything (0.1): it was the only one followed by a reward. After ten episodes the value has started to spread **backwards** along the chain, one step at a time, because each state learns from the value of the state after it. After 300 episodes the values match the true values $\gamma^{\text{steps to go}}$ exactly. Watch for this backward spread: it is the same thing that happens to the dopamine response in section 6.

## 5. Q-learning and the exploration–exploitation dilemma

To **act**, an agent needs values for actions. **Christopher Watkins** introduced **Q-learning** in his 1989 PhD thesis at Cambridge, *Learning from Delayed Rewards*, and with **Peter Dayan** proved in 1992 that it converges to the best action values, provided every action in every state keeps being tried. Its update is the TD rule for action values, with a target that assumes the **best** action will be taken next:

$$Q(s, a) \leftarrow Q(s, a) + \alpha \big[\, r + \gamma \max_{a'} Q(s', a') - Q(s, a) \,\big].$$

Here it is on a grid of only two rows and three columns, with food in the top right corner. Arrows show the best move in each square and the numbers are the best values:

```python
import numpy as np

# A 2 x 3 grid with food at the top right (0, 2). Each episode starts on a random other square.
ROWS, COLS, GOAL = 2, 3, (0, 2)
MOVES = {0: (-1, 0), 1: (1, 0), 2: (0, -1), 3: (0, 1)}      # up, down, left, right
ARROWS = '^v<>'

def step(s, a):
    r, c = s[0] + MOVES[a][0], s[1] + MOVES[a][1]
    if not (0 <= r < ROWS and 0 <= c < COLS):
        r, c = s                                            # bumped into the edge
    return (r, c), (1.0 if (r, c) == GOAL else 0.0), (r, c) == GOAL

rng = np.random.default_rng(3)
Q = np.zeros((ROWS, COLS, 4))
alpha, gamma, epsilon = 0.5, 0.9, 0.2
starts = [(0, 0), (0, 1), (1, 0), (1, 1), (1, 2)]
for episode in range(300):
    s = starts[rng.integers(len(starts))]                   # start anywhere except the food
    while True:
        a = rng.integers(4) if rng.random() < epsilon else int(np.argmax(Q[s]))
        s2, r, done = step(s, a)
        target = r if done else r + gamma * Q[s2].max()
        Q[s][a] += alpha * (target - Q[s][a])
        s = s2
        if done:
            break

for row in range(ROWS):
    print(' '.join('G' if (row, c) == GOAL else ARROWS[int(np.argmax(Q[row, c]))] for c in range(COLS)),
          '   best values:', Q[row].max(axis=1).round(2))
```

Output:

```text
> > G    best values: [0.9 1.  0. ]
^ ^ ^    best values: [0.81 0.9  1.  ]
```

Every square points along a shortest path to the food. The values fall by a factor $\gamma = 0.9$ for every extra step needed: 1 next to the food, 0.9 one step further, 0.81 two steps further. The tutorial's maze is the same idea with more squares, walls and a small cost for every step.

Notice the condition in Watkins and Dayan's proof: every action must keep being **tried**. An agent that always picks the action it currently believes is best (**exploiting**) may never discover that another action is better. Trying alternatives is **exploring**. The mathematician **Herbert Robbins** (1952) formalised this dilemma as the **multi-armed bandit problem**, named after slot machines ("one-armed bandits"). A simple strategy is **epsilon-greedy**: with a small probability $\varepsilon$, choose an action at random; otherwise exploit. Here are three slot machines that pay with probabilities 0.2, 0.5 and 0.8, and agents with different values of $\varepsilon$, each averaged over 200 runs of 500 trials:

```python
import numpy as np

p_win = np.array([0.2, 0.5, 0.8])             # three slot machines; the third is best

def run(epsilon, seed, n_trials=500, alpha=0.1):
    rng = np.random.default_rng(seed)
    V = np.zeros(3)
    total = 0.0
    for t in range(n_trials):
        if rng.random() < epsilon:
            a = rng.integers(3)               # explore: any machine
        else:
            a = int(np.argmax(V))             # exploit: the best so far (ties: the first)
        r = float(rng.random() < p_win[a])
        V[a] += alpha * (r - V[a])
        total += r
    return total / n_trials

for eps in [0.0, 0.01, 0.1, 0.3]:
    rewards = [run(eps, s) for s in range(200)]
    print(f'epsilon {eps:4}: average reward per trial {np.mean(rewards):.3f}')
```

Output:

```text
epsilon  0.0: average reward per trial 0.200
epsilon 0.01: average reward per trial 0.456
epsilon  0.1: average reward per trial 0.700
epsilon  0.3: average reward per trial 0.692
```

The purely greedy agent ($\varepsilon = 0$) earns 0.2 per trial: it starts on the first machine, never tries the others, and stays stuck on the worst one. A tiny amount of exploration already helps, and $\varepsilon = 0.1$ comes close to the best possible 0.8 minus the cost of exploring. With $\varepsilon = 0.3$ the agent explores so much that it gives back some reward on bad machines. The best amount of exploration depends on how long you will play and how quickly the world changes.

The tutorial's bandit agent explores in a different way, with a **softmax** whose **temperature** sets how random its choices are: options with higher values are chosen more often, but not always. People seem to do something similar. **Nathaniel Daw** and colleagues (2006, *Nature*) had participants play a four-armed bandit in a brain scanner and found that a softmax model described their choices well, and that exploratory choices engaged frontal brain regions differently from exploitative ones.

## 6. Dopamine: the brain's prediction error

In the late 1980s and 1990s **Wolfram Schultz** and colleagues in Switzerland recorded **dopamine neurons** in the midbrain of monkeys. Early in training the neurons fired a burst when juice arrived unexpectedly. After the monkeys learned that a light predicted the juice, the neurons fired at the **light** and no longer at the juice. When the expected juice was withheld, their activity **dipped** below baseline at the moment the juice should have come.

This is exactly the pattern of a TD prediction error: positive for an unexpected reward, transferred backwards to the earliest reliable predictor, and negative when a predicted reward fails to appear. **Read Montague, Peter Dayan and Terrence Sejnowski** (1996) proposed a TD model of the dopamine system, and in 1997 Schultz, Dayan and Montague set out the connection in *Science*, in *A neural substrate of prediction and reward*. It is one of the most celebrated meetings of AI, psychology and neuroscience, and section 5 of the tutorial reproduces it.

The match goes beyond those three observations. **Christopher Fiorillo, Philippe Tobler and Wolfram Schultz** (2003) trained monkeys with cues that predicted juice with different probabilities. A prediction-error model makes clear predictions: after learning, a cue's value is the probability $p$ of juice, so the response to the cue should grow with $p$, the response to juice when it comes should be $1 - p$, and the dip when it does not come should be $-p$:

```python
import numpy as np

# A cue predicts juice with probability p. After learning, the cue's value V is close to p.
rng = np.random.default_rng(0)
for p in [0.25, 0.5, 0.75, 1.0]:
    V, history = 0.0, []
    for trial in range(3000):
        r = float(rng.random() < p)
        V += 0.02 * (r - V)
        history.append(V)
    V = np.mean(history[-1000:])         # average over the last 1000 trials, to smooth out luck
    print(f'p = {p:4}: error at the cue {V:+.2f}, when juice comes {1 - V:+.2f}, when it does not {-V:+.2f}')
```

Output:

```text
p = 0.25: error at the cue +0.25, when juice comes +0.75, when it does not -0.25
p =  0.5: error at the cue +0.50, when juice comes +0.50, when it does not -0.50
p = 0.75: error at the cue +0.75, when juice comes +0.25, when it does not -0.75
p =  1.0: error at the cue +1.00, when juice comes +0.00, when it does not -1.00
```

The dopamine responses they recorded followed this pattern closely. Later, **Elizabeth Steinberg** and colleagues (2013, *Nature Neuroscience*) used optogenetics to stimulate dopamine neurons in rats at the moment the (fully predicted) reward arrived in a blocking experiment, adding an artificial "surprise". The rats then learned about the cue that would otherwise have been blocked, strong evidence that dopamine prediction errors do not just accompany learning but can cause it.

Today, fitting reinforcement-learning models to people's choices is a standard method in cognitive neuroscience and in **computational psychiatry**, which uses such models to study conditions like depression, addiction and schizophrenia. The idea is simple: write down a model with a few parameters (for example the learning rate $\alpha$ and the temperature), and find the parameters under which the participant's actual choices are most likely. Here is a simulated "participant" with $\alpha = 0.3$, and a search over $\alpha$ for the value that makes their 300 choices most likely:

```python
import numpy as np

def simulate(alpha, temperature=0.2, n=300, seed=0):
    rng = np.random.default_rng(seed)
    V, choices, rewards = np.array([0.5, 0.5]), [], []
    for t in range(n):
        p_a = 1 / (1 + np.exp(-(V[0] - V[1]) / temperature))
        a = 0 if rng.random() < p_a else 1
        r = float(rng.random() < (0.7, 0.3)[a])
        V[a] += alpha * (r - V[a])
        choices.append(a); rewards.append(r)
    return choices, rewards

def log_likelihood(alpha, choices, rewards, temperature=0.2):
    V, ll = np.array([0.5, 0.5]), 0.0
    for a, r in zip(choices, rewards):
        p_a = 1 / (1 + np.exp(-(V[0] - V[1]) / temperature))
        ll += np.log(p_a if a == 0 else 1 - p_a)   # how likely was the choice actually made?
        V[a] += alpha * (r - V[a])
    return ll

choices, rewards = simulate(alpha=0.3)            # a "participant" whose alpha we pretend not to know
grid = np.round(np.arange(0.05, 1.0, 0.05), 2)
lls = [log_likelihood(a, choices, rewards) for a in grid]
for a, ll in zip(grid[::3], lls[::3]):
    print(f'alpha {a:.2f}: log-likelihood {ll:8.2f}')
print('best-fitting alpha:', grid[int(np.argmax(lls))])
```

Output:

```text
alpha 0.05: log-likelihood  -115.83
alpha 0.20: log-likelihood  -101.82
alpha 0.35: log-likelihood  -100.26
alpha 0.50: log-likelihood  -106.73
alpha 0.65: log-likelihood  -118.22
alpha 0.80: log-likelihood  -133.30
alpha 0.95: log-likelihood  -152.05
best-fitting alpha: 0.3
```

The best-fitting learning rate is 0.3, the value used to simulate the choices. With real participants the fit is noisier, and researchers must check that their parameters can be recovered like this before interpreting them, but this is how statements such as "patients learned more from losses than from gains" are made.

A grid works for one parameter, but the temperature is usually unknown too, and a grid over several parameters quickly becomes enormous. In practice an optimizer searches for the best values. Continuing the example above, `scipy.optimize.minimize` fits the learning rate and the inverse temperature $\beta = 1/\text{temperature}$ together, by minimising the **negative** log-likelihood:

```python
from scipy.optimize import minimize

def neg_log_likelihood(params, choices, rewards):
    alpha, beta = params                       # beta = 1 / temperature
    return -log_likelihood(alpha, choices, rewards, temperature=1 / beta)

res = minimize(neg_log_likelihood, x0=(0.5, 2.0), args=(choices, rewards),
               method='L-BFGS-B', bounds=[(0.01, 1.0), (0.1, 30.0)])
print(f'fitted alpha = {res.x[0]:.3f}, beta = {res.x[1]:.2f}  (true: 0.3 and 5)')
print(f'negative log-likelihood {res.fun:.2f}, coin flipping {len(choices) * np.log(2):.2f}')
```

Output:

```text
fitted alpha = 0.299, beta = 4.77  (true: 0.3 and 5)
negative log-likelihood 99.59, coin flipping 207.94
```

Both parameters land close to the values used in the simulation, and the fitted model makes the 300 choices far more probable than coin flipping would. Section 3 of the tutorial runs this whole workflow, including parameter recovery and a comparison of two groups of simulated participants.

## 7. Habits and goals

Suppose a rat has learned to press a lever for food. Then, away from the lever, the food is made unpleasant (for example by pairing it with mild nausea). Will the rat still press? **Christopher Adams and Anthony Dickinson** (1981) used this **outcome devaluation** procedure and found that rats pressed less: their pressing was **goal-directed**, guided by the current value of the outcome. Later work by Adams (1982) and by Dickinson showed that this depends on training: after extensive training, rats kept pressing for the devalued food. The action had become a **habit**, triggered by the situation regardless of the outcome's current value.

Reinforcement learning gives a precise way to describe this difference. A **model-free** learner, like the Q-learning and TD agents above, stores a cached value for each action, learned from experience; when the outcome changes elsewhere, the cached value stays the same until the action is tried again. A **model-based** learner has a model of the world ("pressing gives food with probability 0.9; food is worth this much") and computes values when needed, so it responds to devaluation immediately:

```python
import numpy as np

# Pressing a lever gives food with probability 0.9. Then the food is devalued (made worthless).
p_food = 0.9
food_value = 1.0

# A habit (model-free) agent caches the value of pressing, learned from experience.
Q_press = 0.0
for trial in range(200):
    Q_press += 0.1 * (food_value * p_food - Q_press)

food_value = 0.0                          # devaluation, outside the training situation

# A goal-directed (model-based) agent recomputes from what it knows about the world.
model_based = p_food * food_value
print(f'habit agent    : value of pressing {Q_press:.2f}  -> keeps pressing')
print(f'goal-directed  : value of pressing {model_based:.2f}  -> stops at once')
```

Output:

```text
habit agent    : value of pressing 0.90  -> keeps pressing
goal-directed  : value of pressing 0.00  -> stops at once
```

**Nathaniel Daw, Yael Niv and Peter Dayan** (2005) proposed that the brain has both systems and arbitrates between them according to which is more reliable at the moment. This idea links back to **Edward Tolman** (1948), who argued that rats in mazes learn a **cognitive map** of their environment, not just a chain of responses, and showed that they can take a short cut they had never been rewarded for. Model-free learning is fast to use but slow to adapt; model-based learning is flexible but costly to compute. Compulsive behaviour and addiction have been described as an imbalance that favours habits.

## 8. Deep reinforcement learning

A Q-table needs one entry for each state and action, which is impossible for a game of Go or for a video game seen as pixels. The solution is to replace the table with a **neural network** that takes the state as input and outputs an estimate of each action's value, trained to reduce the TD error.

- **TD-Gammon.** In the early 1990s **Gerald Tesauro** at IBM trained a neural network with TD learning to play backgammon by playing against itself. It reached the level of the best human players and even changed how experts played some opening moves.
- **DQN.** In 2015 a team at DeepMind led by **Volodymyr Mnih** published a **deep Q-network** that learned to play 49 Atari video games from the screen pixels and the score alone, reaching human-level play on many of them, with one network design and one set of settings for all games. Two tricks made it stable: **experience replay** (storing past steps and learning from random samples of them, loosely compared with the replay of experiences in the hippocampus during rest) and a slowly updated copy of the network for computing targets.
- **AlphaGo.** In March 2016 **AlphaGo** (David Silver and colleagues) defeated **Lee Sedol**, one of the world's strongest Go players, by four games to one. It combined networks trained on human games and then by self-play with a search through possible future moves. Its successor, AlphaGo Zero (2017), learned from self-play alone, without human games.
- **Language models.** **Reinforcement learning from human feedback** is one of the steps used to turn a next-word predictor (Tutorial 19) into the kind of assistant you call through an API in Tutorial 20: people rate the model's answers, a network learns to predict their ratings, and the language model is trained to produce answers with high predicted ratings.

Sutton and Barto wrote the textbook that defined the field, *Reinforcement Learning: An Introduction*, and received the 2024 ACM Turing Award, often called the Nobel Prize of computing, for their foundational work on reinforcement learning.

## 9. Limitations

- **Rewards must be designed.** An agent maximises exactly the reward it is given, which may not be what its designer meant. Game-playing agents have famously found loopholes in their scoring rules.
- **Learning is slow and needs many tries.** DQN played each game for the equivalent of weeks of play; a person learns to play an Atari game reasonably well in minutes. Animals and people bring prior knowledge, models of the world, and the ability to learn from instruction and observation.
- **Exploration is hard.** In large worlds, random exploration rarely stumbles on a distant reward.
- **Models of the mind are simplifications.** The Rescorla–Wagner rule fails to explain some conditioning results (for example, that a pre-exposed cue is learned about more slowly, *latent inhibition*), and dopamine neurons do more than signal reward prediction errors. The models are best seen as precise hypotheses, useful because they can be tested and found wrong.

## 10. The tools

The tutorial's agents are written in NumPy: a few lines for the bandit, a Q-table of shape `(rows, columns, moves)` for the maze, and a TD rule for the dopamine model. `rng.choice(2, p=probs)` picks an option with given probabilities, and `rng.random() < p` is a win with probability `p`. To fit a model to choices, the tutorial writes the negative log-likelihood as a Python function and hands it to `scipy.optimize.minimize`, which searches for the parameters that make it smallest; pandas `groupby` then fits every participant of a data set in turn. In the optional section 8 of the tutorial you replace the Q-table with a small **PyTorch** network, the same idea as a deep Q-network, and let autograd compute the gradients of the squared TD error.

## 11. Getting ready for the in-class exercise

The exercise runs the model-fitting workflow of the tutorial on new data: scoring choices by hand, fitting a participant, checking parameter recovery, and summarising choices without a model. Here are the techniques it uses, shown on **different** examples (other numbers, and often a simpler model: a biased coin). None of these are the exercise's answers.

**Scoring choices by hand.** For each trial, use the values **before** the choice to compute the probability of the option that was actually chosen, $1/(1 + e^{-\beta (Q_{\text{chosen}} - Q_{\text{other}})})$; then update only the chosen value with the reward. The negative log-likelihood is minus the sum of the logs of these probabilities. Here with two trials, $\alpha = 0.25$ and $\beta = 2$:

```python
import numpy as np

alpha, beta = 0.25, 2
Q = np.array([0.5, 0.5])                     # values of options 0 and 1
probs = []
for c, r in [(0, 0), (1, 1)]:                # (choice, reward) on two trials
    p = 1 / (1 + np.exp(-beta * (Q[c] - Q[1 - c])))
    probs.append(p)
    print(f'values before {Q}, chose option {c}: probability {p:.4f}')
    Q[c] += alpha * (r - Q[c])
print('negative log-likelihood:', round(-np.sum(np.log(probs)), 4))
```

Output:

```text
values before [0.5 0.5], chose option 0: probability 0.5000
values before [0.375 0.5  ], chose option 1: probability 0.5622
negative log-likelihood: 1.2691
```

On the first trial both values are equal, so the probability is exactly 0.5. Writing the values before each trial next to the probability makes each step easy to check with a calculator, and a function that loops over trials should give the same total.

**Maximum likelihood with `minimize`.** The same recipe works for any model that gives a probability to each observation. For a biased coin with probability $p$ of heads, the probability of a flip is $p$ for heads and $1 - p$ for tails. `minimize` needs a function whose **first argument holds the parameters**, a starting guess, the data in `args`, and, with `method='L-BFGS-B'`, the allowed range of each parameter in `bounds`. Starting from more than one guess and keeping the best result protects against a search that stops early:

```python
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(5)
flips = (rng.random(80) < 0.65).astype(int)        # 80 flips of a coin that lands heads (1) 65% of the time

def coin_nll(params, flips):
    p = params[0]
    return -np.sum(flips * np.log(p) + (1 - flips) * np.log(1 - p))

best = None
for x0 in [(0.2,), (0.8,)]:                         # two starting guesses; keep the better result
    res = minimize(coin_nll, x0, args=(flips,), method='L-BFGS-B', bounds=[(0.01, 0.99)])
    print(f'start {x0[0]}: p = {res.x[0]:.3f}, NLL = {res.fun:.3f}, success: {res.success}')
    if best is None or res.fun < best.fun:
        best = res
print('proportion of heads:', flips.mean())
```

Output:

```text
start 0.2: p = 0.588, NLL = 54.220, success: True
start 0.8: p = 0.587, NLL = 54.220, success: True
proportion of heads: 0.5875
```

Both starts reach the same answer, and for a coin the maximum-likelihood estimate is simply the proportion of heads, a useful check that the machinery works. For a learning model there is no such shortcut, which is why the optimizer is needed. Before fitting, it also helps to compute a reference NLL, such as that of pure guessing.

**Parameter recovery, and how much data it needs.** To learn whether a fit can be trusted, simulate data with **known** parameters, fit them, and compare fitted with true values, for example with a correlation and the median absolute error. Here with the coin, for 15 coins of known bias and two amounts of data:

```python
import numpy as np

rng = np.random.default_rng(7)
true_p = rng.uniform(0.2, 0.8, 15)                 # 15 coins with known biases
for n in [5, 500]:
    estimated = np.array([(np.random.default_rng(100 + k).random(n) < true_p[k]).mean() for k in range(15)])
    r = np.corrcoef(true_p, estimated)[0, 1]
    print(f'{n:3d} flips per coin: r = {r:.2f}, median |error| = {np.median(np.abs(estimated - true_p)):.3f}')
```

Output:

```text
  5 flips per coin: r = 0.50, median |error| = 0.175
500 flips per coin: r = 0.99, median |error| = 0.012
```

The more observations, the closer the estimates come to the truth. Before you run such a study, predict how much the amount of data should matter, and which parameter of a model is likely to need more of it. When you plot fitted against true values, add the diagonal ($y = x$) as a dashed line: points on it are perfectly recovered.

**The previous trial, per person, with `groupby` and `shift`.** Many summaries of behaviour compare each trial with the one before. `df.groupby('person')['column'].shift()` moves a column down by one row **within each person**, so a person's first row gets `NaN` and nothing leaks from one person to the next. Here with a made-up log of which key two people pressed and whether it was correct:

```python
import pandas as pd

log = pd.DataFrame({'person':   ['p1', 'p1', 'p1', 'p1', 'p2', 'p2', 'p2', 'p2'],
                    'key':      ['left', 'left', 'right', 'right', 'right', 'left', 'left', 'right'],
                    'correct':  [1, 0, 1, 1, 0, 1, 1, 0]})
log['previous_key'] = log.groupby('person')['key'].shift()
log['previous_correct'] = log.groupby('person')['correct'].shift()
log['repeat'] = log['key'] == log['previous_key']
print(log)
first_dropped = log.dropna(subset=['previous_key'])
print(first_dropped.groupby(['person', 'previous_correct'])['repeat'].mean().unstack())
```

Output:

```text
  person    key  correct previous_key  previous_correct  repeat
0     p1   left        1          NaN               NaN   False
1     p1   left        0         left               1.0    True
2     p1  right        1         left               0.0   False
3     p1  right        1        right               1.0    True
4     p2  right        0          NaN               NaN   False
5     p2   left        1        right               0.0   False
6     p2   left        1         left               1.0    True
7     p2  right        0         left               1.0   False
previous_correct  0.0  1.0
person                    
p1                0.0  1.0
p2                0.0  0.5
```

`dropna` removes each person's first trial, and `groupby` on two columns followed by `.unstack()` turns the second grouping column into columns of a table: here the proportion of repeated keys after an incorrect (0.0) and after a correct (1.0) response. To attach each person's group to such a table, `df.groupby('person')['group'].first()` gives one value per person, aligned on the same index.

**Comparing models with AIC.** A model with an extra parameter always fits at least as well, so comparing raw NLLs always favours the bigger model. The **Akaike information criterion**, $\text{AIC} = 2k + 2\,\text{NLL}$ with $k$ free parameters, adds a penalty. The model with the lower AIC is preferred. A fair coin (no free parameter) against a fitted coin (one parameter), on the flips above:

```python
import numpy as np

rng = np.random.default_rng(5)
flips = (rng.random(80) < 0.65).astype(int)
p_hat = flips.mean()
nll_fair = -np.sum(flips * np.log(0.5) + (1 - flips) * np.log(0.5))          # no free parameter: k = 0
nll_fitted = -np.sum(flips * np.log(p_hat) + (1 - flips) * np.log(1 - p_hat))  # one free parameter: k = 1
print(f'fair coin:   NLL {nll_fair:.2f}, AIC {2 * 0 + 2 * nll_fair:.2f}')
print(f'fitted coin: NLL {nll_fitted:.2f}, AIC {2 * 1 + 2 * nll_fitted:.2f}')
```

Output:

```text
fair coin:   NLL 55.45, AIC 110.90
fitted coin: NLL 54.22, AIC 110.44
```

Here the fitted coin wins only narrowly: its better fit is just larger than the penalty for its extra parameter.

**Following a schedule.** To present some trials with a reward and some without, pass a list of `True`/`False` values and loop over it with `enumerate`, giving the reward only when the entry is `True`. Store the errors of every trial in a list, turn it into an array, and pick out the trials you want with slicing such as `errors[-3:]`. Here is a single-cue learner on a mixed schedule:

```python
import numpy as np

schedule = [True, True, False, True, False, True]     # which trials are rewarded
alpha, V = 0.5, 0.0
errors = []
for k, rewarded in enumerate(schedule):
    r = 1.0 if rewarded else 0.0
    delta = r - V
    V += alpha * delta
    errors.append(delta)
    print(f'trial {k + 1}: rewarded={rewarded!s:5}  error {delta:+.3f}  value {V:.3f}')
errors = np.array(errors)
print('errors on the last 3 trials:', errors[-3:].round(3))
```

Output:

```text
trial 1: rewarded=True   error +1.000  value 0.500
trial 2: rewarded=True   error +0.500  value 0.750
trial 3: rewarded=False  error -0.750  value 0.375
trial 4: rewarded=True   error +0.625  value 0.688
trial 5: rewarded=False  error -0.688  value 0.344
trial 6: rewarded=True   error +0.656  value 0.672
errors on the last 3 trials: [ 0.625 -0.688  0.656]
```

In a TD model there is one error per **time step** of every trial, so the stored errors form a table with one row per trial and one column per time step. Then, for example, `errors[-3:, 2]` would be column 2 of the last three rows. Before you run such an experiment, predict what should happen to the **value** the agent has learned, and then to the errors that depend on it.

**Explaining in your own words.** Say what the model predicts on each trial, how the best parameters are found, and why you would test the method on simulated people first. A friend should be able to follow it without any formula.

## Key ideas

- Learning from rewards has deep roots in psychology: Thorndike's law of effect, Pavlov's conditioning, Skinner's schedules, and the Rescorla–Wagner rule (1972).
- Learning is driven by the **prediction error**, the difference between what happened and what was expected; blocking (Kamin, 1969) shows that without surprise there is no learning.
- Agents choose **actions** in **states** to maximise the discounted sum of future **rewards**; values $V(s)$ and action values $Q(s, a)$ estimate that sum, and the Bellman equation links each value to the next.
- TD learning (Sutton, 1988) corrects each prediction with the next one, so value spreads backwards from rewards; Q-learning (Watkins, 1989) learns action values the same way.
- Exploration versus exploitation is the bandit dilemma; epsilon-greedy and softmax temperature are two ways to explore.
- Dopamine neurons signal a TD-like prediction error (Schultz, Dayan & Montague, 1997).
- Fitting learning models to choices by maximum likelihood, after checking parameter recovery on simulated data, is a standard method in cognitive neuroscience and computational psychiatry.
- Habits behave like cached, model-free values and goal-directed actions like model-based planning (Adams & Dickinson, 1981; Adams, 1982; Daw, Niv & Dayan, 2005).
- Replacing the Q-table with a neural network gives deep reinforcement learning (TD-Gammon, DQN on Atari in 2015, AlphaGo in 2016).

## Further reading

- Sutton, R. S., & Barto, A. G. (2018). *Reinforcement Learning: An Introduction* (2nd ed.). MIT Press. Free online: http://incompleteideas.net/book/the-book-2nd.html
- Schultz, W., Dayan, P., & Montague, P. R. (1997). A neural substrate of prediction and reward. *Science*, 275, 1593–1599. https://doi.org/10.1126/science.275.5306.1593
- Rescorla, R. A., & Wagner, A. R. (1972). A theory of Pavlovian conditioning: variations in the effectiveness of reinforcement and nonreinforcement. In A. H. Black & W. F. Prokasy (Eds.), *Classical Conditioning II* (pp. 64–99). Appleton-Century-Crofts.
- Niv, Y. (2009). Reinforcement learning in the brain. *Journal of Mathematical Psychology*, 53, 139–154. https://doi.org/10.1016/j.jmp.2008.12.005
- Daw, N. D., Niv, Y., & Dayan, P. (2005). Uncertainty-based competition between prefrontal and dorsolateral striatal systems for behavioral control. *Nature Neuroscience*, 8, 1704–1711.
- Mnih, V., et al. (2015). Human-level control through deep reinforcement learning. *Nature*, 518, 529–533. https://doi.org/10.1038/nature14236
- Silver, D., et al. (2016). Mastering the game of Go with deep neural networks and tree search. *Nature*, 529, 484–489.
