*Reading for Tutorial 22: Neural networks VII, diffusion models. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Neural Networks VII: Diffusion Models, Creating from Noise

The networks of the previous tutorials **recognise**: is this a cat, which word comes next, how good is this move? Image generators such as DALL·E, Midjourney and Stable Diffusion **create** pictures that never existed. Almost all of them are **diffusion models**. In Tutorial 22 you build one in NumPy on points that form a spiral: you dissolve the data into noise, train a network to predict the noise, and then run the process backwards to create new points from pure noise. This reading tells where the idea came from, how it connects to psychology, and how to prepare for the in-class exercise.

## Diffusion in physics

The word *diffusion* comes from physics. In 1827 the botanist **Robert Brown** saw tiny particles from pollen grains jiggling endlessly in water, now called **Brownian motion**. In 1905 **Albert Einstein** explained it: the particles are pushed around by countless collisions with water molecules, so they wander randomly. A drop of ink in water spreads out the same way, until it is evenly mixed. Diffusion destroys structure: a sharp drop becomes a uniform haze.

The key idea of diffusion models is that if you understand this destruction step by step, you can learn to run it **in reverse**.

## A short history of generative networks

Networks that *generate* data are almost as old as backpropagation:

- **1985.** The **Boltzmann machine** of Geoffrey Hinton and Terrence Sejnowski (with David Ackley) could "dream" patterns similar to those it was trained on.
- **1995.** The **Helmholtz machine** (Dayan, Hinton, Neal & Zemel) paired a recognition network with a generative network, named after Hermann von Helmholtz's idea that perception is a kind of unconscious inference.
- **2013–2014.** The **variational autoencoder** (Kingma & Welling; Tutorial 18) and **generative adversarial networks** (GANs; Goodfellow and colleagues) produced the first convincing generated images.
- **2015.** **Jascha Sohl-Dickstein** and colleagues introduced diffusion models, inspired by non-equilibrium thermodynamics: slowly destroy the structure of the data with noise, then learn a reverse process that restores it.
- **2019.** **Yang Song and Stefano Ermon** built a generator from learned **scores**, arrows that point toward where the data are more likely. This builds on **score matching** (Aapo Hyvärinen, 2005) and on Pascal Vincent's (2011) result that a denoising autoencoder implicitly learns these arrows.
- **2020.** **Jonathan Ho, Ajay Jain and Pieter Abbeel** showed that simply training a network to **predict the added noise** works remarkably well. Their **DDPM** (denoising diffusion probabilistic model) recipe is the one you use in the tutorial.
- **2021.** **Prafulla Dhariwal and Alex Nichol** showed that guided diffusion models beat GANs on image quality.
- **2022.** Text-to-image generators reached the public: DALL·E 2, Midjourney and **Stable Diffusion**, which runs diffusion in the compact code space of an autoencoder (Rombach and colleagues) so it works on ordinary graphics cards.

In just a few years, diffusion models went from a paper on toy data like the tutorial's spiral to tools used by millions of people.

## How it works, in three sentences

1. **Forward process.** Take real data and add a little Gaussian noise many times (100 steps in the tutorial), until nothing of the original is left. A handy shortcut lets you jump straight to any step $t$: $x_t = \sqrt{\bar\alpha_t}\, x_0 + \sqrt{1 - \bar\alpha_t}\, \varepsilon$, where $\bar\alpha_t$ is the fraction of the signal's variance that is left.
2. **Training.** Show the network a noisy point and its step number, and ask it to predict the noise $\varepsilon$ that was added. The loss is the squared difference between predicted and true noise.
3. **Reverse process.** Start from pure noise. At each step, use the network's guess to remove a little noise, then add a small amount of fresh noise, and repeat until step 0.

**Steering** works by giving the network an extra input, such as a label ("spiral" or "ring"). Replace the label with the output of a language model and you have a **text prompt**.

## Links to psychology and neuroscience

- **Perception as inference.** Helmholtz argued in the 19th century that what we see is the brain's best guess about the causes of the light on our retina. Modern theories, including predictive coding, describe the brain as running a **generative model** of the world, and diffusion models are one way of building such a model.
- **Imagery and dreaming.** Generating from a learned model has often been compared with mental imagery and dreaming. The Helmholtz machine was trained with a *wake-sleep* algorithm, whose "sleep" phase lets the model generate its own fantasies and learn from them.
- **Creativity and originality.** Because the model learns the *shape* of the data rather than storing each example, it can produce new examples. Whether a model has copied its training data is an active research and legal question.

## The tools

The tutorial's diffusion model is a small multilayer perceptron (Tutorial 16) that takes a noisy point plus a **time code**, the step number written as sines and cosines, like the positional encodings of Tutorial 20. NumPy's `np.cumprod` turns the per-step noise amounts (the **betas**) into $\bar\alpha_t$. In PyTorch (section 9), the noise predictor is an `nn.Module` and training uses `torch.optim.Adam`. Real image generators use the same recipe with a large convolutional network (a *U-Net*) or a transformer as the noise predictor.

## More code examples

**Ink spreading in water.** One thousand numbers clustered in two tight groups are noised step by step with the DDPM recipe. Their spread moves to 1 and the empty gap between the two groups fills up: the structure dissolves into a standard Gaussian (where about 68% of points lie between -1 and 1).

```python
import numpy as np

rng = np.random.default_rng(0)
x = np.concatenate([rng.normal(-2, 0.1, 500), rng.normal(2, 0.1, 500)])
betas = np.linspace(1e-4, 0.1, 100)
for t, beta in enumerate(betas):
    x = np.sqrt(1 - beta) * x + np.sqrt(beta) * rng.normal(size=x.shape)
    if t in (0, 9, 29, 99):
        in_gap = np.mean(np.abs(x) < 1)          # share of points between -1 and 1
        print(f'step {t + 1:3d}: mean {x.mean():+.2f}, std {x.std():.2f}, share between -1 and 1: {in_gap:.2f}')
```

**The shortcut matches the slow way.** Noising step by step and jumping straight to step $t$ with $\bar\alpha_t$ give the same distribution. Here both are applied to many copies of the same starting value, and their means and spreads agree.

```python
import numpy as np

rng = np.random.default_rng(1)
betas = np.linspace(1e-4, 0.1, 100)
alpha_bar = np.cumprod(1 - betas)
t, x0 = 20, 1.5

slow = np.full(100_000, x0)
for beta in betas[:t + 1]:
    slow = np.sqrt(1 - beta) * slow + np.sqrt(beta) * rng.normal(size=slow.shape)
fast = np.sqrt(alpha_bar[t]) * x0 + np.sqrt(1 - alpha_bar[t]) * rng.normal(size=100_000)
print(f'step by step: mean {slow.mean():.3f}, std {slow.std():.3f}')
print(f'shortcut    : mean {fast.mean():.3f}, std {fast.std():.3f}')
```

**Following the arrows.** If you know the **score** of a distribution (the direction in which it gets more likely), you can create samples by taking small steps along the arrows **plus a little noise** (*Langevin dynamics*). Here the score of a two-bump distribution is written by hand; a diffusion model learns such arrows from data instead.

```python
import numpy as np

def score(x, centres=(-2.0, 2.0), s=0.5):
    w = np.array([np.exp(-(x - c) ** 2 / (2 * s ** 2)) for c in centres])
    grads = np.array([-(x - c) / s ** 2 for c in centres])
    return (w * grads).sum(axis=0) / w.sum(axis=0)

rng = np.random.default_rng(2)
x = rng.normal(0, 3, size=2000)                   # start from wide noise
step = 0.01
for _ in range(500):
    x = x + step * score(x) + np.sqrt(2 * step) * rng.normal(size=x.shape)
print('share near -2:', np.mean(np.abs(x + 2) < 1).round(2))
print('share near +2:', np.mean(np.abs(x - 2) < 1).round(2))
```

## Getting ready for the in-class exercise

**Noise schedules.** A schedule is a list of betas, the amount of noise added at each step. `np.cumprod` multiplies the alphas $1 - \beta$ cumulatively, giving $\bar\alpha_t$, how much of the signal is left after $t$ steps. A schedule with fewer steps needs bigger betas to reach about the same amount of noise. Here are two made-up schedules that end with about the same signal left:

```python
import numpy as np

for name, betas in [('5 steps ', np.linspace(0.4, 0.7, 5)),
                    ('50 steps', np.linspace(0.005, 0.15, 50))]:
    alpha_bar = np.cumprod(1 - betas)
    print(f'{name}: biggest single step {betas.max():.2f}, signal left at the end {alpha_bar[-1]:.4f}')
```

Think about what the network has to undo in a single step when steps are large.

**Jumping to step $t$ by hand.** The shortcut $x_t = \sqrt{\bar\alpha_t}\, x_0 + \sqrt{1 - \bar\alpha_t}\, \varepsilon$ mixes the original point and the noise. Here it is for a different point and noise, and for a made-up value of $\bar\alpha$, so you can check the arithmetic with a calculator:

```python
import numpy as np

x0 = np.array([2.0, -1.0])
eps = np.array([0.3, 0.6])
a_bar = 0.64                                 # sqrt is 0.8; sqrt(1 - 0.64) is 0.6
xt = np.sqrt(a_bar) * x0 + np.sqrt(1 - a_bar) * eps
print(xt)                                    # 0.8 * x0 + 0.6 * eps
```

Printing a schedule entry, such as `alpha_bar[10]`, before you compute by hand avoids mistakes. Remember that Python counts steps from 0.

**Copying a function and removing a line.** When an exercise asks for a variant of a function, copy the original into your cell, give it a **new name**, and change only the lines mentioned. If you delete an `if` line, also remove the indentation of the line(s) that belonged to it, or delete those lines too, as the exercise says. Then compare the outputs of the old and new versions side by side.

**Building your own shapes.** `np.c_[a, b]` puts two arrays side by side as columns, giving one point per row. `np.vstack` stacks several groups of points into one array. Here are two made-up shapes, a square outline and a short line, built this way:

```python
import numpy as np

rng = np.random.default_rng(4)
u = rng.uniform(-1, 1, 250)
square = np.vstack([np.c_[u, np.full(250, 1.0)], np.c_[u, np.full(250, -1.0)],
                    np.c_[np.full(250, 1.0), u], np.c_[np.full(250, -1.0), u]])
line = np.c_[np.linspace(-2, 2, 200), np.zeros(200)] + [0, 1.8]
data = np.vstack([square, line]) + 0.05 * rng.normal(size=(1200, 2))
print(data.shape, data.min(axis=0).round(2), data.max(axis=0).round(2))
```

Keep your shape about the size the noise schedule was designed for, and add a little noise so the outline has some thickness.

**Counting parameters.** The noise predictor is an MLP: each layer has a weight matrix of shape (inputs, outputs) and a bias of length (outputs). Remember that its input includes the time code (and the label, if any), not only the two coordinates. Write each shape, multiply, add, and check with `sum(p.size for p in P)`. Then compare that number with the number of training points.

**Explaining in your own words.** Say what happens to the training data, what the network learns from that, and how it uses what it learned to go from pure noise to a new example.

## Key ideas

- Diffusion, from Brownian motion to ink in water, destroys structure step by step; diffusion models learn to reverse it.
- The forward process adds Gaussian noise; a shortcut jumps straight to any step $t$ using $\bar\alpha_t$ from `np.cumprod`.
- The network is trained only to predict the added noise (Ho, Jain & Abbeel, 2020); predicting the noise is equivalent to learning arrows (scores) that point toward the data.
- The reverse process starts from pure noise, removes a little predicted noise at each step and adds a little fresh noise.
- Extra inputs (labels, or text from a language model) steer what is generated.
- Diffusion models connect to ideas about perception as inference and the brain as a generative model.

## Further reading

- Sohl-Dickstein, J., Weiss, E., Maheswaranathan, N., & Ganguli, S. (2015). Deep unsupervised learning using nonequilibrium thermodynamics. https://arxiv.org/abs/1503.03585
- Ho, J., Jain, A., & Abbeel, P. (2020). Denoising diffusion probabilistic models. https://arxiv.org/abs/2006.11239
- Song, Y., & Ermon, S. (2019). Generative modeling by estimating gradients of the data distribution. https://arxiv.org/abs/1907.05600
- Rombach, R., Blattmann, A., Lorenz, D., Esser, P., & Ommer, B. (2022). High-resolution image synthesis with latent diffusion models. https://arxiv.org/abs/2112.10752
- Dhariwal, P., & Nichol, A. (2021). Diffusion models beat GANs on image synthesis. https://arxiv.org/abs/2105.05233
