*Reading for Tutorial 24: Neural networks VII, diffusion models (optional self-study: this tutorial is not covered in class). Optional: this reading is not required, but it will help you understand the material and prepare for the practice exercise.*

# Neural Networks VII: Diffusion Models, Creating from Noise

The networks of the previous tutorials **recognise**: is this a cat, which word comes next, how good is this move? Image generators such as DALL·E, Midjourney and Stable Diffusion **create** pictures that never existed. Most of them are **diffusion models**. In [Tutorial 24](../tu24_DiffusionModels_PreClass.ipynb), an optional self-study tutorial, you build one in NumPy on points that form a spiral: you dissolve the data into noise, train a network to predict the noise, and then run the process backwards to create new points from pure noise.

This reading is the long version of the story. It tells where the idea came from, explains the forward and reverse processes a little more slowly than the tutorial can, shows how generation is steered by labels and text, and connects diffusion models to psychology: perception as inference, filling in missing information, imagery, and how people judge generated faces. It ends with the ethical questions that generated images raise. Every code example was run, and its printed output is shown under it. The last section, *Getting ready for the practice exercise*, is the most practical. The reading takes about 20 minutes.

## 1. Diffusion in physics

The word *diffusion* comes from physics. In 1827 the botanist **Robert Brown** watched tiny particles from pollen grains jiggling endlessly in water under his microscope, a motion now called **Brownian motion**. In 1905 **Albert Einstein** explained it: each particle is pushed around by countless collisions with water molecules, so it wanders at random, and the average distance it has wandered grows with the square root of time. A drop of ink in a glass of water spreads out the same way, until the water is evenly coloured. Diffusion **destroys structure**: a sharp drop becomes a uniform haze.

A diffusion model does this to data on purpose, in many small steps, and then learns to run the film **backwards**. Here is the forward direction for a clean 1-D signal (20 numbers on a sine curve), using the tutorial's 100-step noise schedule. At every step the signal is shrunk a tiny bit and a tiny bit of random noise is added:

```python
import numpy as np

rng = np.random.default_rng(0)
x0 = np.sin(np.linspace(0, 2 * np.pi, 20)) * 1.5          # a clean 1-D signal of 20 numbers
betas = np.linspace(1e-4, 0.1, 100)                        # the tutorial's 100-step schedule
x = x0.copy()
for t, beta in enumerate(betas, start=1):
    x = np.sqrt(1 - beta) * x + np.sqrt(beta) * rng.normal(size=x.shape)   # one small step of noise
    if t in (1, 10, 30, 60, 100):
        r = np.corrcoef(x0, x)[0, 1]
        print(f'step {t:3d}: correlation with the clean signal {r:+.2f}, first values {np.round(x[:4], 2)}')
```

Output:

```text
step   1: correlation with the clean signal +1.00, first values [0.   0.49 0.93 1.26]
step  10: correlation with the clean signal +0.98, first values [0.08 0.53 1.05 0.98]
step  30: correlation with the clean signal +0.83, first values [-0.1   0.28  0.42  1.32]
step  60: correlation with the clean signal +0.59, first values [-1.85 -0.13 -1.07  1.18]
step 100: correlation with the clean signal +0.20, first values [-0.9  -1.51  0.02 -1.02]
```

After 10 steps the signal is barely changed (correlation 0.98 with the original). After 60 steps it is hard to see by eye, though still correlated with the original (0.59). By step 100 little of the sine curve is left (0.20), and with a longer schedule the correlation would go all the way to 0. Destroying structure is easy and needs no learning at all. The whole difficulty lies in undoing it.

## 2. A short history of generative networks

Networks that *generate* data are almost as old as backpropagation:

- **1985.** The **Boltzmann machine** of **David Ackley, Geoffrey Hinton and Terrence Sejnowski** could "dream" patterns similar to those it was trained on.
- **1995.** The **Helmholtz machine** (Peter Dayan, Geoffrey Hinton, Radford Neal and Richard Zemel) paired a recognition network with a generative network, named after Hermann von Helmholtz's idea that perception is a kind of unconscious inference. Its training method, the **wake–sleep algorithm** (Hinton, Dayan, Frey and Neal, 1995, *Science*), had a "sleep" phase in which the network generated its own fantasies and learned from them.
- **2013–2014.** The **variational autoencoder** (Diederik Kingma and Max Welling; Tutorial 22) and **generative adversarial networks** (GANs; Ian Goodfellow and colleagues) produced the first convincing generated images.
- **2015.** **Jascha Sohl-Dickstein, Eric Weiss, Niru Maheswaranathan and Surya Ganguli** introduced diffusion models, inspired by non-equilibrium thermodynamics: slowly destroy the structure of the data with noise, then learn a reverse process that restores it.
- **2019.** **Yang Song and Stefano Ermon** built a generator from learned **scores**, arrows that point toward where the data are more likely. This builds on **score matching** (Aapo Hyvärinen, 2005) and on Pascal Vincent's (2011) result that a network trained to remove noise implicitly learns these arrows.
- **2020.** **Jonathan Ho, Ajay Jain and Pieter Abbeel** showed that simply training a network to **predict the added noise** works remarkably well. Their **DDPM** (denoising diffusion probabilistic model) recipe is the one you use in the tutorial. The same year, Jiaming Song, Chenlin Meng and Stefano Ermon's **DDIM** showed how to generate with far fewer steps.
- **2021.** **Prafulla Dhariwal and Alex Nichol** showed that guided diffusion models beat GANs on image quality, and **Jonathan Ho and Tim Salimans** introduced **classifier-free guidance** (section 5).
- **2022.** Text-to-image generators reached the public: **DALL·E 2** (Aditya Ramesh and colleagues at OpenAI), **Imagen** (Google), Midjourney, and **Stable Diffusion**, which runs diffusion in the compact code space of an autoencoder (Robin Rombach and colleagues) so that it works on ordinary graphics cards.

In a few years, diffusion models went from a paper on toy data like the tutorial's spiral to tools used by millions of people, and the same recipe now generates audio, video and molecules.

## 3. The forward process

The forward process takes a data point $x_0$ and adds noise in $T$ small steps (here $T = 100$). Step $t$ uses a small number $\beta_t$, the amount of noise added at that step; together the betas are the **noise schedule**. With $\alpha_t = 1 - \beta_t$ and fresh standard-normal noise $\varepsilon_t$ at each step,

$$x_t = \sqrt{\alpha_t}\, x_{t-1} + \sqrt{\beta_t}\, \varepsilon_t.$$

Why shrink the point by $\sqrt{\alpha_t}$ before adding the noise, instead of just adding noise? Because just adding noise makes the numbers grow without limit, while the shrinking exactly balances the added noise, so data with spread 1 keep spread 1 at every step:

```python
import numpy as np

rng = np.random.default_rng(1)
x_plain = rng.normal(0, 1, 10_000)        # data with spread (std) 1
x_ddpm = x_plain.copy()
beta = 0.05
for t in range(1, 201):
    noise = rng.normal(size=x_plain.shape)
    x_plain = x_plain + np.sqrt(beta) * noise                        # just add noise
    x_ddpm = np.sqrt(1 - beta) * x_ddpm + np.sqrt(beta) * noise      # shrink a little, then add noise
    if t in (10, 50, 200):
        print(f'step {t:3d}: std when just adding noise {x_plain.std():.2f}; with the DDPM recipe {x_ddpm.std():.2f}')
```

Output:

```text
step  10: std when just adding noise 1.24; with the DDPM recipe 1.01
step  50: std when just adding noise 1.88; with the DDPM recipe 0.99
step 200: std when just adding noise 3.32; with the DDPM recipe 1.00
```

After 200 steps, plain added noise has more than tripled the spread; the DDPM recipe keeps it at 1.00. This means that at the end of the forward process the data have become noise with a known, fixed shape (a standard normal distribution), which is exactly where the reverse process can start.

Because each step adds independent Gaussian noise, the steps can be combined into a single **shortcut** that jumps straight from $x_0$ to any step $t$. With $\bar\alpha_t = \alpha_1 \alpha_2 \cdots \alpha_t$ (computed with `np.cumprod`), the share of the signal's variance that is left,

$$x_t = \sqrt{\bar\alpha_t}\, x_0 + \sqrt{1 - \bar\alpha_t}\, \varepsilon, \qquad \varepsilon \sim \mathcal{N}(0, 1).$$

The code applies both versions to 100 000 copies of the same starting value and compares them with the formula:

```python
import numpy as np

rng = np.random.default_rng(1)
betas = np.linspace(1e-4, 0.1, 100)
alpha_bar = np.cumprod(1 - betas)
t, x0 = 20, 1.5

slow = np.full(100_000, x0)                          # 100 000 copies of the same starting value
for beta in betas[:t + 1]:
    slow = np.sqrt(1 - beta) * slow + np.sqrt(beta) * rng.normal(size=slow.shape)
fast = np.sqrt(alpha_bar[t]) * x0 + np.sqrt(1 - alpha_bar[t]) * rng.normal(size=100_000)
print(f'step by step: mean {slow.mean():.3f}, std {slow.std():.3f}')
print(f'shortcut    : mean {fast.mean():.3f}, std {fast.std():.3f}')
print(f'formula     : mean {np.sqrt(alpha_bar[t]) * x0:.3f}, std {np.sqrt(1 - alpha_bar[t]):.3f}')
```

Output:

```text
step by step: mean 1.349, std 0.442
shortcut    : mean 1.346, std 0.439
formula     : mean 1.347, std 0.440
```

The step-by-step noising and the shortcut give the same distribution, with the mean and spread the formula predicts. The shortcut is what makes training fast: to make a training example at step 70, you do not need to run 70 steps.

## 4. Learning to undo the noise

**Denoising before deep learning.** Removing noise is an old problem in signal and image processing. The simplest method replaces each value by the average of its neighbours. It works because noise jumps around while the signal changes slowly, but it has a price:

```python
import numpy as np

rng = np.random.default_rng(2)
clean = np.r_[np.zeros(10), np.ones(10)]                 # a sharp step from 0 to 1
noisy = clean + 0.3 * rng.normal(size=20)
window = np.ones(5) / 5
smooth = np.convolve(noisy, window, mode='same')         # replace each value by the mean of 5 neighbours

def err(a):
    return np.sqrt(np.mean((a - clean) ** 2))

print('error of the noisy signal   :', err(noisy).round(3))
print('error after smoothing       :', err(smooth).round(3))
print('around the step, clean      :', clean[7:13])
print('around the step, smoothed   :', smooth[7:13].round(2))
```

Output:

```text
error of the noisy signal   : 0.265
error after smoothing       : 0.215
around the step, clean      : [0. 0. 0. 1. 1. 1.]
around the step, smoothed   : [0.08 0.27 0.47 0.6  0.74 1.  ]
```

Smoothing reduced the error, but it also blurred the sharp step from 0 to 1 into a ramp. A fixed rule cannot tell an edge that belongs to the signal from a jump caused by noise. A network that has **learned what the data look like** can do much better, because it knows which edges are typical.

**The training task.** DDPM trains a network $\hat\varepsilon_\theta(x_t, t)$ to look at a noisy point and its step number and guess the noise that was added. Each training example is made on the fly: pick a real point $x_0$, a random step $t$ and fresh noise $\varepsilon$, compute $x_t$ with the shortcut, and minimise the squared error

$$L = \big\lVert\, \varepsilon - \hat\varepsilon_\theta(x_t, t) \,\big\rVert^2.$$

The step number tells the network how much noise to expect; the tutorial gives it as a **time code** of sines and cosines, like the positional encodings of Tutorial 19. Predicting the noise is equivalent to predicting the clean point, since one can be computed from the other with the shortcut formula, but in Ho, Jain and Abbeel's experiments predicting the noise worked better.

**Arrows towards the data.** A network that predicts the noise has also learned, at every place and noise level, the direction in which the data become more likely: the **score**. Section 5 of the tutorial draws these arrows. If you know the score, you can generate samples by taking many small steps along the arrows **plus a little random noise**, a method from physics called **Langevin dynamics**. Here the score of a two-bump distribution is written by hand, and 2000 points start from wide noise:

```python
import numpy as np

def score(x, centres=(-2.0, 2.0), s=0.5):
    '''The direction in which a two-bump distribution gets more likely, at every x.'''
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
print('spread within the right bump:', x[x > 0].std().round(2), '(the bump was made with 0.5)')
```

Output:

```text
share near -2: 0.49
share near +2: 0.47
spread within the right bump: 0.5 (the bump was made with 0.5)
```

Half the points end up in each bump, and the spread inside a bump (0.5) matches the bump the score came from. A diffusion model learns such arrows from data instead of being given them, and it learns a separate set for every noise level, from very noisy (coarse arrows that know only the overall layout of the data) to almost clean (arrows that point to fine details).

**The reverse process.** DDPM generates by starting from pure noise $x_T$ and stepping back one step at a time:

$$x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\left(x_t - \frac{\beta_t}{\sqrt{1 - \bar\alpha_t}}\, \hat\varepsilon_\theta(x_t, t)\right) + \sqrt{\beta_t}\, z, \qquad z \sim \mathcal{N}(0, 1),$$

where the fresh noise $z$ is left out at the very last step. The first part removes a little of the predicted noise; the second part adds a little new randomness, like the noise term in Langevin dynamics. Why the reverse process needs that fresh randomness is one of the questions of the practice exercise.

## 5. Steering: labels, guidance and text

A model that generates "anything like the training data" is not yet very useful. To ask for something specific, the network is given an extra input, a **condition** $c$: a class label ("spiral" or "ring", as in section 6 of the tutorial) or, in a text-to-image model, a description of the image produced by a language model. The noise predictor becomes $\hat\varepsilon_\theta(x_t, t, c)$.

In practice, simply adding the condition gives images that follow the prompt only loosely. **Classifier-free guidance** (Ho and Salimans) trains one network both with and without the condition (by sometimes hiding it during training), and at generation time **exaggerates** the difference between the two predictions:

$$\hat\varepsilon_{\text{guided}} = \hat\varepsilon(x_t, t) + w\,\big[\hat\varepsilon(x_t, t, c) - \hat\varepsilon(x_t, t)\big].$$

With $w = 0$ the condition is ignored; with $w = 1$ you get the plain conditional model; with $w > 1$ the samples are pushed further towards what is typical of the condition. The same formula works with scores. Here are two overlapping classes in 1-D, centred at -1 and +1, generated with Langevin dynamics and guidance towards the right class:

```python
import numpy as np

S = 1.0                                            # the two classes overlap a lot
def gauss_score(x, c):
    return -(x - c) / S ** 2

def mixture_score(x, centres=(-1.0, 1.0)):
    w = np.array([np.exp(-(x - c) ** 2 / (2 * S ** 2)) for c in centres])
    g = np.array([gauss_score(x, c) for c in centres])
    return (w * g).sum(axis=0) / w.sum(axis=0)

rng = np.random.default_rng(3)
for w in [0.0, 1.0, 3.0]:                          # guidance strength
    x = rng.normal(0, 3, size=4000)
    for _ in range(1000):
        uncond = mixture_score(x)                  # "any data"
        cond = gauss_score(x, 1.0)                 # "data with the label 'right class'"
        guided = uncond + w * (cond - uncond)      # classifier-free guidance
        x = x + 0.01 * guided + np.sqrt(0.02) * rng.normal(size=x.shape)
    print(f'guidance {w}: mean {x.mean():+.2f}, spread {x.std():.2f}, share above 0 {np.mean(x > 0):.2f}')
```

Output:

```text
guidance 0.0: mean +0.03, spread 1.42, share above 0 0.51
guidance 1.0: mean +1.01, spread 0.98, share above 0 0.85
guidance 3.0: mean +1.44, spread 0.81, share above 0 0.97
```

Without guidance, the samples come from both classes (mean near 0, half above 0). With $w = 1$ they come from the right class. With $w = 3$ they move further from the other class and become less spread out: more clearly "right class", but less **varied**. Image generators show the same trade-off: strong guidance gives pictures that match the prompt closely but look more alike and more exaggerated.

Text prompts need a way to turn words into vectors that are related to images. **CLIP** (Alec Radford and colleagues, 2021) was trained on hundreds of millions of image–caption pairs from the internet to give matching images and captions similar vectors, and versions of this idea provide the condition in several text-to-image systems. The connection with your earlier tutorials is direct: the prompt is encoded by a transformer (Tutorial 19), and the noise predictor in image models is usually a convolutional network with a U shape, the **U-Net** (Olaf Ronneberger, Philipp Fischer and Thomas Brox, 2015; Tutorial 18), or a transformer.

## 6. Links to psychology and neuroscience

- **Perception as inference.** In the 19th century **Hermann von Helmholtz** argued that what we see is the brain's best guess about the causes of the light reaching our eyes, an *unconscious inference*. Modern theories such as **predictive coding** (Rajesh Rao and Dana Ballard, 1999) describe the brain as running a **generative model** of the world and comparing its predictions with the input. Diffusion models are one way of building a generative model, and their denoiser is a kind of learned best guess about what clean input could have produced a noisy one.
- **Filling in what is missing.** **Richard Warren** (1970, *Science*) replaced a speech sound in a sentence with a cough. Listeners reported hearing the missing sound, and could not say where the cough had been: **phonemic restoration**. The visual system similarly fills in the blind spot. Like a denoiser, perception uses knowledge of what is typical to restore what is missing, and it can be fooled when the typical answer is wrong.
- **Imagery and dreaming.** Generating from a learned model has often been compared with mental imagery and dreaming, and the wake–sleep algorithm made the comparison explicit. These are analogies, not evidence that the brain runs a diffusion process.
- **How people judge generated images.** **Sophie Nightingale and Hany Farid** (2022, *PNAS*) showed participants real faces and faces made by a generative network (a GAN). Participants could not tell them apart better than chance, and rated the generated faces as slightly **more trustworthy** on average. Such results matter for research on face perception, and for the ethics below.

## 7. Ethics of generated images

Generated images raise questions that every user of these tools should think about.

- **Deception and harm.** Realistic images of events that never happened can spread misinformation, and fake images of real people, including sexual images made without consent, cause serious harm. Many platforms and some laws now restrict them.
- **Training data, consent and credit.** Image generators were trained on very large collections of pictures gathered from the internet, often without the consent of the artists and photographers who made them. Whether this is lawful is the subject of ongoing lawsuits and debate, and many artists object to models that imitate their style.
- **Memorisation.** Usually a diffusion model generates new images, but **Nicholas Carlini** and colleagues (2023) showed that diffusion models can sometimes reproduce images from their training data almost exactly, especially images that appeared many times. One way to check is to compare each generated example with its **nearest training example** (see the code below).
- **Bias.** A model reproduces the patterns of its training data. Prompts for professions, for example, can produce images that exaggerate stereotypes about gender and ethnicity.
- **Telling real from generated.** Because people cannot reliably tell the difference, researchers and companies are developing invisible watermarks and standards for attaching a record of how an image was made. None of these is foolproof yet.

Here is the nearest-neighbour check for memorisation on toy data. The code compares a "generator" that copies its training points with one that produces new points of the same shape (a ring):

```python
import numpy as np

rng = np.random.default_rng(4)
def ring(n):
    a = rng.uniform(0, 2 * np.pi, n)
    return np.c_[np.cos(a), np.sin(a)] + 0.05 * rng.normal(size=(n, 2))

train = ring(500)
copier = train[rng.integers(500, size=300)] + 0.001 * rng.normal(size=(300, 2))   # copies training points
fresh = ring(300)                                                                  # new points, same shape

def nearest(a, b):
    d = np.sqrt(((a[:, None, :] - b[None, :, :]) ** 2).sum(axis=2))
    return d.min(axis=1)

for name, pts in [('copier', copier), ('fresh ', fresh)]:
    nd = nearest(pts, train)
    print(f'{name}: median distance to the nearest training point {np.median(nd):.4f}, '
          f'share closer than 0.005: {np.mean(nd < 0.005):.2f}')
```

Output:

```text
copier: median distance to the nearest training point 0.0012, share closer than 0.005: 1.00
fresh : median distance to the nearest training point 0.0255, share closer than 0.005: 0.03
```

The copier's points sit almost exactly on training points (median distance 0.001, all closer than 0.005); new points are typically 20 times further away. Real checks on images use better measures of similarity than the distance between pixels, but the logic is the same.

## 8. Getting ready for the practice exercise

The exercise changes one ingredient of the diffusion model at a time and asks you to add and remove noise by hand. Here are the techniques it uses, shown on **different** examples. None of these are the exercise's answers.

**Noise schedules.** A schedule is a list of betas, the amount of noise added at each step. `np.cumprod` multiplies the alphas $1 - \beta$ cumulatively, giving $\bar\alpha_t$, how much of the signal is left after $t$ steps. A schedule with fewer steps needs bigger betas to reach about the same amount of noise. Here are two made-up schedules that end with about the same signal left:

```python
import numpy as np

for name, betas in [('5 steps ', np.linspace(0.4, 0.7, 5)),
                    ('50 steps', np.linspace(0.005, 0.15, 50))]:
    alpha_bar = np.cumprod(1 - betas)
    print(f'{name}: biggest single step {betas.max():.2f}, signal left at the end {alpha_bar[-1]:.4f}')
```

Output:

```text
5 steps : biggest single step 0.70, signal left at the end 0.0159
50 steps: biggest single step 0.15, signal left at the end 0.0168
```

Think about what the network has to undo in a single step when steps are large.

**Jumping to step $t$ by hand.** The shortcut $x_t = \sqrt{\bar\alpha_t}\, x_0 + \sqrt{1 - \bar\alpha_t}\, \varepsilon$ mixes the original point and the noise. Here it is for a made-up value of $\bar\alpha$ chosen so that the square roots are easy (0.8 and 0.6), so you can check the arithmetic with a calculator:

```python
import numpy as np

x0 = np.array([2.0, -1.0])
eps = np.array([0.3, 0.6])
a_bar = 0.64                                 # sqrt is 0.8; sqrt(1 - 0.64) is 0.6
xt = np.sqrt(a_bar) * x0 + np.sqrt(1 - a_bar) * eps
print(xt)                                    # 0.8 * x0 + 0.6 * eps
```

Output:

```text
[ 1.78 -0.44]
```

**One step back by hand.** The reverse step without its fresh noise is $x_{t-1} = \big(x_t - \frac{\beta_t}{\sqrt{1 - \bar\alpha_t}}\, \hat\varepsilon\big) / \sqrt{\alpha_t}$. Here it is with a made-up three-step schedule, pretending the network guessed the noise perfectly. Printing the schedule first, and computing distances with `np.linalg.norm`, makes it easy to see what the step did:

```python
import numpy as np

# A made-up 3-step schedule, a point, and the noise that was added.
betas = np.array([0.1, 0.2, 0.3])
alphas = 1 - betas
alpha_bar = np.cumprod(alphas)
print('alpha_bar:', alpha_bar.round(4))

x0 = np.array([-1.0, 2.0])
eps = np.array([1.0, 0.5])
t = 2                                                      # the last step (Python counts from 0)
xt = np.sqrt(alpha_bar[t]) * x0 + np.sqrt(1 - alpha_bar[t]) * eps
eps_hat = eps                                              # pretend the guess is perfect
x_prev = (xt - betas[t] / np.sqrt(1 - alpha_bar[t]) * eps_hat) / np.sqrt(alphas[t])
print('x_t      :', xt.round(3), ' distance to x0', np.linalg.norm(xt - x0).round(3))
print('one back :', x_prev.round(3), ' distance to x0', np.linalg.norm(x_prev - x0).round(3))
```

Output:

```text
alpha_bar: [0.9   0.72  0.504]
x_t      : [-0.006  1.772]  distance to x0 1.02
one back : [-0.516  1.863]  distance to x0 0.503
```

Remember that Python counts steps from 0, so `alpha_bar[2]` is the third step. A real network does not know the noise that was added; it only sees the noisy point and the step number. Before the exercise, ask yourself what that means for how good its guess can be.

**Copying a function and removing a line.** When an exercise asks for a variant of a function, copy the original into your cell, give it a **new name**, and change only the lines mentioned. If you delete an `if` line, also remove the indentation of the line(s) that belonged to it, or delete those lines too, as the exercise says. Then compare the outputs of the old and new versions side by side, with the same seed.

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

Output:

```text
(1200, 2) [-2.   -1.14] [2.01 1.93]
```

Keep your shape about the size the noise schedule was designed for, and add a little noise so the outline has some thickness. Printing the shape and the minimum and maximum of each column, as here, is a quick check.

**Counting parameters.** An MLP has, for each layer, a weight matrix of shape (inputs, outputs) and a bias of length (outputs). Print each array's shape and size, add them up by hand, and check with `sum(p.size for p in P)`. Here it is for a small MLP that is **not** the tutorial's:

```python
import numpy as np

# A different MLP: 3 inputs, one hidden layer of 10 neurons, 1 output.
rng = np.random.default_rng(0)
P = [rng.normal(size=(3, 10)), np.zeros(10),      # W1, b1
     rng.normal(size=(10, 1)), np.zeros(1)]       # W2, b2
for p in P:
    print(p.shape, '->', p.size, 'numbers')
print('by hand :', 3 * 10 + 10 + 10 * 1 + 1)
print('by .size:', sum(p.size for p in P))
```

Output:

```text
(3, 10) -> 30 numbers
(10,) -> 10 numbers
(10, 1) -> 10 numbers
(1,) -> 1 numbers
by hand : 51
by .size: 51
```

For a noise predictor, remember that the input includes the time code (and the label, if any), not only the coordinates of the point. When you compare a count with the size of the training data, also count how many **different noisy examples** the network sees during training.

**Explaining in your own words.** Say what happens to the training data, what the network learns from that, and how it uses what it learned to go from pure noise to a new example. A friend should be able to follow it without any formula.

## Key ideas

- Diffusion, from Brownian motion to ink in water, destroys structure step by step; diffusion models learn to reverse it (Sohl-Dickstein et al., 2015).
- The forward process shrinks the data a little and adds Gaussian noise at each step, keeping the spread fixed; a shortcut jumps straight to any step $t$ using $\bar\alpha_t$ from `np.cumprod`.
- The network is trained only to predict the added noise (Ho, Jain & Abbeel, 2020); in doing so it learns arrows (scores) that point toward the data, at every noise level.
- The reverse process starts from pure noise, removes a little predicted noise at each step and adds a little fresh noise.
- Extra inputs (labels, or text encoded by a language model) steer what is generated; classifier-free guidance strengthens the steering at the cost of variety.
- Diffusion models connect to perception as inference, filling in, and imagery; people cannot reliably tell generated faces from real ones.
- Generated images raise questions of deception, consent, credit, memorisation and bias.

## Further reading

- Sohl-Dickstein, J., Weiss, E., Maheswaranathan, N., & Ganguli, S. (2015). Deep unsupervised learning using nonequilibrium thermodynamics. https://arxiv.org/abs/1503.03585
- Ho, J., Jain, A., & Abbeel, P. (2020). Denoising diffusion probabilistic models. https://arxiv.org/abs/2006.11239
- Song, Y., & Ermon, S. (2019). Generative modeling by estimating gradients of the data distribution. https://arxiv.org/abs/1907.05600
- Dhariwal, P., & Nichol, A. (2021). Diffusion models beat GANs on image synthesis. https://arxiv.org/abs/2105.05233
- Rombach, R., Blattmann, A., Lorenz, D., Esser, P., & Ommer, B. (2022). High-resolution image synthesis with latent diffusion models. https://arxiv.org/abs/2112.10752
- Nightingale, S. J., & Farid, H. (2022). AI-synthesized faces are indistinguishable from real faces and more trustworthy. *PNAS*, 119(8), e2120481119.
- Warren, R. M. (1970). Perceptual restoration of missing speech sounds. *Science*, 167, 392–393.
