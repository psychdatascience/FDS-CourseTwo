*Reading for Tutorial 18: Neural networks II, convolutional neural networks from scratch. Optional: this reading is not required, but it will help you understand the material and prepare for the in-class exercise.*

# Neural Networks II: How Brains and Machines Learned to See

In [Tutorial 18](../tu18_ConvolutionalNeuralNetworks_PreClass.ipynb) you build a **convolutional neural network (CNN)** that tells cats, dogs and birds apart in small pictures. Every piece of it, the sliding filters, the pooling and the softmax, has a history that starts in a neuroscience laboratory. This reading tells that story, explains the arithmetic of each piece slowly, with many small examples you can run, and prepares you for the in-class exercise.

**How to use this reading.** It takes about 25 minutes to read, a bit longer if you run the examples. Every code example uses only NumPy and was run before it was printed here, so the output you see is the output you will get. Copy any of them into a notebook cell and change the numbers: that is the quickest way to build an intuition for filters. Several examples reuse the same small `convolve` function, written out each time so that every example runs on its own. Nothing here is graded.

## 1. Pictures are grids of numbers

A digital picture is a grid of numbers, one per pixel. The first digital image was scanned in 1957 by **Russell Kirsch** at the US National Bureau of Standards: a small photograph of his infant son. For a grey-scale picture, each number says how bright (or, in the tutorial, how inky) that pixel is. A colour picture has three grids, one each for red, green and blue, called **channels**.

**Example 1: a picture you can read in the terminal.** A 7 × 7 plus sign, stored as 0s and 1s. Printing the array *is* looking at the picture.

```python
import numpy as np

img = np.zeros((7, 7), dtype=int)
img[3, 1:6] = 1      # the horizontal bar
img[1:6, 3] = 1      # the vertical bar
print(img)
print('shape:', img.shape, ' pixels:', img.size, ' ink pixels:', img.sum())
```

Output:

```text
[[0 0 0 0 0 0 0]
 [0 0 0 1 0 0 0]
 [0 0 0 1 0 0 0]
 [0 1 1 1 1 1 0]
 [0 0 0 1 0 0 0]
 [0 0 0 1 0 0 0]
 [0 0 0 0 0 0 0]]
shape: (7, 7)  pixels: 49  ink pixels: 9
```

The trouble for an ordinary network (the multilayer perceptron of Tutorial 17) is that it would treat these 49 numbers as an unordered list. It has no idea that pixel `[3, 3]` is next to pixel `[3, 4]`, and if the plus sign moved one pixel to the right, every input number would change and the network would have to learn the shifted plus sign all over again. Real pictures have hundreds of thousands of pixels, so an ordinary network would need an enormous number of weights and examples. CNNs solve both problems with one idea borrowed from the brain: **look at small neighbourhoods, and use the same detector everywhere**.

## 2. Hubel and Wiesel: neurons that see edges

In the late 1950s and early 1960s the neurophysiologists **David Hubel** and **Torsten Wiesel**, working at Johns Hopkins and then Harvard, recorded the activity of single neurons in the visual cortex of cats while showing them simple patterns of light on a screen. Their key discoveries (Hubel & Wiesel, 1959 and 1962, in the *Journal of Physiology*) were:

- Each neuron responds only to light in one small region of the visual field: the neuron's **receptive field**.
- **Simple cells** respond to an edge or bar of one **orientation** (say, vertical) at one position within their receptive field.
- **Complex cells** respond to an edge of the same orientation anywhere within a larger region: they care *what* is there more than exactly *where*.
- Neighbouring neurons prefer similar orientations, and the cortex covers every location with detectors of every orientation, in an orderly map.

Even earlier, **Stephen Kuffler** (1953) had described **centre-surround** cells in the cat's retina, excited by light in a small centre and inhibited by light in the ring around it (or the reverse). Such a cell ignores uniform light and responds to spots and contrasts. Hubel and Wiesel shared the 1981 Nobel Prize in Physiology or Medicine (with Roger Sperry) for their discoveries about information processing in the visual system.

The story of a CNN is the story of these cells: a **filter** that slides over the picture is a simple cell copied to every location; **pooling** is a complex cell; stacking them gives detectors for more and more complex shapes.

**Example 2: a centre-surround cell as a 3 × 3 filter.** The kernel has $+8$ in the centre and $-1$ in the eight surrounding pixels, so its numbers add up to 0. We place it on three 3 × 3 patches: uniform light, a single bright spot, and an edge.

```python
import numpy as np

center_surround = -np.ones((3, 3))
center_surround[1, 1] = 8

patches = {
    'uniform light': np.ones((3, 3)),
    'bright spot  ': np.array([[0, 0, 0], [0, 1, 0], [0, 0, 0]]),
    'edge         ': np.array([[0, 1, 1], [0, 1, 1], [0, 1, 1]]),
}
for name, patch in patches.items():
    print(name, '-> response', np.sum(patch * center_surround))
```

Output:

```text
uniform light -> response 0.0
bright spot   -> response 8.0
edge          -> response 3.0
```

Uniform light gives exactly 0, however bright it is: the cell reports **contrast**, not light. The spot gives the biggest response, and the edge a smaller one. Your visual system is full of cells like this, which is one reason a grey square looks lighter on a dark background than on a light one.

## 3. Convolution: one small detector, slid everywhere

A **convolution** slides a small grid of numbers, the **kernel** or **filter**, over the picture. At each position it multiplies the kernel element by element with the patch of picture underneath and adds up the products. That single number is the filter's response at that position, and the grid of all responses is the **feature map**. In symbols, for a 3 × 3 kernel $K$ and picture $I$:

$$S[i, j] = \sum_{a=0}^{2} \sum_{b=0}^{2} I[i + a,\, j + b]\; K[a, b]$$

A strict mathematician would call this a **cross-correlation**: a true convolution flips the kernel first. Deep learning libraries, including PyTorch's `nn.Conv2d`, do not flip, and call it a convolution anyway. For learned filters it makes no difference: the network simply learns the flipped kernel.

Convolution is not only for pictures. It is the basic operation of signal processing, and you can see it most simply in one dimension.

**Example 3: convolution in one dimension, smoothing reaction times.** Sliding an averaging filter along a series of reaction times smooths out trial-to-trial noise. The output is shorter than the input, because the filter must fit entirely inside the data. NumPy's `np.convolve` with `mode='valid'` gives the same result (for this symmetric kernel the flip does not matter).

```python
import numpy as np

rng = np.random.default_rng(0)
rt = 450 + 30 * np.sin(np.arange(20) / 3) + rng.normal(0, 25, 20)   # 20 trials, ms
kernel = np.ones(5) / 5                                             # average of 5 trials

smooth = np.array([np.sum(rt[i:i + 5] * kernel) for i in range(len(rt) - 5 + 1)])
print('raw    :', rt.round(0)[:8])
print('smooth :', smooth.round(0)[:8])
print('lengths:', len(rt), '->', len(smooth))
print('same as np.convolve?', np.allclose(smooth, np.convolve(rt, kernel, mode='valid')))
```

Output:

```text
raw    : [453. 457. 485. 478. 466. 489. 510. 495.]
smooth : [468. 475. 485. 488. 481. 473. 461. 446.]
lengths: 20 -> 16
same as np.convolve? True
```

**Example 4: a 2-D convolution by hand, finding an edge.** A 6 × 6 picture that is dark (0) on the left and bright (1) on the right, and the **Prewitt** kernel, a close cousin of the Sobel kernel of the tutorial (with 1s instead of a 2 in the middle row). It has negative numbers on the left and positive on the right, so it responds where brightness increases from left to right.

```python
import numpy as np

def convolve(img, kernel):
    kh, kw = kernel.shape
    out = np.zeros((img.shape[0] - kh + 1, img.shape[1] - kw + 1))
    for i in range(out.shape[0]):
        for j in range(out.shape[1]):
            out[i, j] = np.sum(img[i:i + kh, j:j + kw] * kernel)
    return out

img = np.zeros((6, 6), dtype=int); img[:, 3:] = 1   # dark left half, bright right half
prewitt = np.array([[-1, 0, 1],
                    [-1, 0, 1],
                    [-1, 0, 1]])

print('picture:\n', img)
print('patch at (0, 1):\n', img[0:3, 1:4])
print('products:\n', img[0:3, 1:4] * prewitt, ' sum =', np.sum(img[0:3, 1:4] * prewitt))
print('feature map:\n', convolve(img, prewitt))
```

Output:

```text
picture:
 [[0 0 0 1 1 1]
 [0 0 0 1 1 1]
 [0 0 0 1 1 1]
 [0 0 0 1 1 1]
 [0 0 0 1 1 1]
 [0 0 0 1 1 1]]
patch at (0, 1):
 [[0 0 1]
 [0 0 1]
 [0 0 1]]
products:
 [[0 0 1]
 [0 0 1]
 [0 0 1]]  sum = 3
feature map:
 [[0. 3. 3. 0.]
 [0. 3. 3. 0.]
 [0. 3. 3. 0.]
 [0. 3. 3. 0.]]
```

The feature map is 0 wherever the picture is flat (on the dark side and on the bright side) and 3 in the two columns where the kernel straddles the edge. It is 4 × 4, smaller than the 6 × 6 picture, because the 3 × 3 window must fit entirely inside the picture. If the edge went from bright to dark instead, the responses would be $-3$: the sign tells you the direction of the change. That is why the tutorial follows each convolution with a ReLU, which keeps only one direction.

## 4. Padding and stride

Two settings change the size of a feature map.

- **Padding** adds a border of zeros around the picture before sliding, so the window can also be centred on the edge pixels. With a 3 × 3 kernel and a 1-pixel border, the output has the same size as the input ("same" padding). Without padding ("valid"), each 3 × 3 convolution trims one pixel from every side.
- **Stride** is the step between window positions. Stride 1 visits every position; stride 2 visits every other one, halving the size of the output.

For a picture of width $n$, kernel width $k$, padding $p$ and stride $s$, the output width is

$$\left\lfloor \frac{n + 2p - k}{s} \right\rfloor + 1$$

where $\lfloor \cdot \rfloor$ means rounding down.

**Example 5: padding and stride in action.** A general convolution function with both settings, checked against the formula on a 7 × 7 picture.

```python
import numpy as np

def conv2d(img, kernel, stride=1, pad=0):
    img = np.pad(img, pad)                       # a border of zeros
    k = kernel.shape[0]
    n_out = (img.shape[0] - k) // stride + 1
    out = np.zeros((n_out, n_out))
    for i in range(n_out):
        for j in range(n_out):
            r, c = i * stride, j * stride
            out[i, j] = np.sum(img[r:r + k, c:c + k] * kernel)
    return out

img = np.arange(49, dtype=float).reshape(7, 7)
kernel = np.ones((3, 3)) / 9                     # a blur
for stride, pad in [(1, 0), (1, 1), (2, 0), (2, 1)]:
    out = conv2d(img, kernel, stride, pad)
    formula = (7 + 2 * pad - 3) // stride + 1
    print(f'stride {stride}, padding {pad}: output {out.shape}, formula says {formula}')
```

Output:

```text
stride 1, padding 0: output (5, 5), formula says 5
stride 1, padding 1: output (7, 7), formula says 7
stride 2, padding 0: output (3, 3), formula says 3
stride 2, padding 1: output (4, 4), formula says 4
```

The tutorial's CNN uses stride 1 and no padding, so each convolution trims a 1-pixel border. Large modern networks usually pad, so that many layers can be stacked without the pictures shrinking away.

## 5. What a filter's numbers mean

The pattern of numbers in a kernel decides what it responds to: a filter responds most strongly to a patch that **looks like the filter itself** (positive numbers where the patch is bright, negative where it is dark). Formally, the response is a dot product between the patch and the kernel, and a dot product is largest when the two point in the same direction.

**Example 6: a diagonal-line detector.** This kernel has positive numbers on its main diagonal and negative numbers elsewhere, so it responds most strongly to a line running from top left to bottom right. Its mirror image responds to the other diagonal.

```python
import numpy as np

def convolve(img, kernel):
    kh, kw = kernel.shape
    out = np.zeros((img.shape[0] - kh + 1, img.shape[1] - kw + 1))
    for i in range(out.shape[0]):
        for j in range(out.shape[1]):
            out[i, j] = np.sum(img[i:i + kh, j:j + kw] * kernel)
    return out

img = np.eye(6)                     # a diagonal line of ink
diag = 2 * np.eye(3) - 1            # +1 on the diagonal, -1 elsewhere
anti = np.fliplr(diag)              # the other diagonal
print('diagonal detector:\n', convolve(img, diag))
print('other-diagonal detector:\n', convolve(img, anti))
```

Output:

```text
diagonal detector:
 [[ 3. -2. -1.  0.]
 [-2.  3. -2. -1.]
 [-1. -2.  3. -2.]
 [ 0. -1. -2.  3.]]
other-diagonal detector:
 [[-1. -2.  1.  0.]
 [-2. -1. -2.  1.]
 [ 1. -2. -1. -2.]
 [ 0.  1. -2. -1.]]
```

The matching detector gives 3 all along the line, its strongest possible answer. The other one never gets above 1 and is mostly negative, so after a ReLU it would be nearly silent.

Simple cells in the visual cortex are well described by **Gabor functions**: a striped pattern (a sine wave) fading out under a bell-shaped (Gaussian) envelope. The physicist Dennis Gabor introduced these functions in 1946 for signal analysis; vision scientists in the 1980s showed that they fit the receptive fields of simple cells closely. Remarkably, the first-layer filters that AlexNet learned from photographs (section 11) look like Gabor patches too: nobody told the network to make them.

**Example 7: an orientation tuning curve.** We build a 9 × 9 Gabor filter with vertical stripes and show it striped patterns (gratings) at six orientations, recording the strongest response to each, exactly as Hubel and Wiesel recorded a neuron's firing for bars at different angles.

```python
import numpy as np

def convolve(img, kernel):
    kh, kw = kernel.shape
    out = np.zeros((img.shape[0] - kh + 1, img.shape[1] - kw + 1))
    for i in range(out.shape[0]):
        for j in range(out.shape[1]):
            out[i, j] = np.sum(img[i:i + kh, j:j + kw] * kernel)
    return out

r = np.arange(-4, 5)
XX, YY = np.meshgrid(r, r)
gabor = np.exp(-(XX ** 2 + YY ** 2) / 8) * np.cos(2 * np.pi * XX / 6)   # vertical stripes
gabor -= gabor.mean()                                                   # ignore uniform light

R = np.arange(30)
GX, GY = np.meshgrid(R, R)
for angle in [0, 30, 60, 90, 120, 150]:
    t = np.deg2rad(angle)
    grating = np.cos(2 * np.pi * (GX * np.cos(t) + GY * np.sin(t)) / 6)  # stripes at this angle
    response = np.maximum(0, convolve(grating, gabor)).max()
    print(f'grating at {angle:3d} degrees: response {response:5.1f}  ' + '#' * int(response))
```

Output:

```text
grating at   0 degrees: response  12.6  ############
grating at  30 degrees: response   7.4  #######
grating at  60 degrees: response   1.6  #
grating at  90 degrees: response   0.8  
grating at 120 degrees: response   1.6  #
grating at 150 degrees: response   7.4  #######
```

The row of `#` signs is a sideways bar chart: a peak at 0 degrees (stripes that match the filter), falling off on both sides to almost nothing at 90 degrees. Real simple cells have tuning curves of just this shape.

## 6. Moving pictures: equivariance and pooling

Because the same kernel is used at every position, a convolution treats every part of the picture the same way. If the picture shifts, the feature map shifts by the same amount; it does not change in any other way. This property is called **translation equivariance**.

**Example 8: shift the picture, the feature map shifts too.** A small vertical bar, detected with the Prewitt kernel, then the same bar two pixels to the right.

```python
import numpy as np

def convolve(img, kernel):
    kh, kw = kernel.shape
    out = np.zeros((img.shape[0] - kh + 1, img.shape[1] - kw + 1))
    for i in range(out.shape[0]):
        for j in range(out.shape[1]):
            out[i, j] = np.sum(img[i:i + kh, j:j + kw] * kernel)
    return out

prewitt = np.array([[-1, 0, 1]] * 3)
a = np.zeros((5, 8)); a[1:4, 2] = 1        # a short bar
b = np.roll(a, 2, axis=1)                  # the same bar, 2 pixels to the right
fa, fb = convolve(a, prewitt), convolve(b, prewitt)
print(fa); print(fb)
print('second map = first map shifted by 2?', np.array_equal(np.roll(fa, 2, axis=1), fb))
```

Output:

```text
[[ 2.  0. -2.  0.  0.  0.]
 [ 3.  0. -3.  0.  0.  0.]
 [ 2.  0. -2.  0.  0.  0.]]
[[ 0.  0.  2.  0. -2.  0.]
 [ 0.  0.  3.  0. -3.  0.]
 [ 0.  0.  2.  0. -2.  0.]]
second map = first map shifted by 2? True
```

Equivariance means the network does not need to learn "vertical edge on the left" and "vertical edge on the right" separately. But for deciding *cat or dog* we want more: the answer should not change at all when the cat moves a little. That is the job of **pooling**, the complex cell of the CNN. **Max pooling** cuts the feature map into small blocks (usually 2 × 2) and keeps only the largest value in each block. The map gets four times smaller, and a feature that moves around *within* a block gives the same pooled value.

**Example 9: max pooling forgives small shifts.** Moving a feature by one pixel changes the feature map, but often leaves the pooled map unchanged. The reshape trick, the same one the tutorial uses, groups the pixels into blocks so that one `.max()` summarises all blocks at once.

```python
import numpy as np

def pool(fmap, size=2):
    r, c = fmap.shape[0] // size, fmap.shape[1] // size
    return fmap[:r * size, :c * size].reshape(r, size, c, size).max(axis=(1, 3))

a = np.zeros((4, 4)); a[0, 0] = 1     # a feature at the top-left
b = np.zeros((4, 4)); b[1, 1] = 1     # the same feature, one pixel down and right
c = np.zeros((4, 4)); c[2, 2] = 1     # two pixels down and right: into the next block
print('maps equal?        ', np.array_equal(a, b))
print('pooled a and b equal?', np.array_equal(pool(a), pool(b)))
print('pooled a and c equal?', np.array_equal(pool(a), pool(c)))
print('pooled c:\n', pool(c))
```

Output:

```text
maps equal?         False
pooled a and b equal? True
pooled a and c equal? False
pooled c:
 [[0. 0.]
 [0. 1.]]
```

Pooling forgives shifts within a block, not across blocks. Real networks stack several rounds of convolution and pooling, so that by the top of the network a feature can move quite far without changing the result, in the same way that neurons higher up the visual pathway have larger receptive fields and care less about position.

## 7. From features to probabilities: softmax and cross-entropy

After the convolutions and pooling, the CNN **flattens** the pooled feature maps into one long list and passes it through a fully connected layer (exactly like the output neuron of Tutorial 17), which gives one **score** per class. The **softmax** turns these scores into probabilities:

$$p_c = \frac{e^{s_c}}{\sum_{d} e^{s_d}}$$

Each score is made positive with the exponential, and then divided by the total, so the probabilities add up to 1. This formula has the same form as **Luce's choice axiom** from mathematical psychology (Luce, 1959): the probability of choosing an option is its strength divided by the total strength of all options. With strengths equal to $e^{\text{score}}$, Luce's rule is the softmax.

**Example 10: softmax and its temperature.** Adding the same amount to every score does not change the probabilities; multiplying the scores by a larger number makes the choice more confident, and by a smaller number more uncertain. Dividing scores by a number called the **temperature** is how this is usually written.

```python
import numpy as np

def softmax(s):
    e = np.exp(s - s.max())        # subtracting the max avoids huge numbers
    return e / e.sum()

scores = np.array([2.0, 1.0, 0.1])   # cat, dog, bird
print('softmax         :', softmax(scores).round(3))
print('scores + 10     :', softmax(scores + 10).round(3))
for T in [0.25, 1, 4]:
    print(f'temperature {T:4}:', softmax(scores / T).round(3))
```

Output:

```text
softmax         : [0.659 0.242 0.099]
scores + 10     : [0.659 0.242 0.099]
temperature 0.25: [0.982 0.018 0.   ]
temperature    1: [0.659 0.242 0.099]
temperature    4: [0.417 0.324 0.259]
```

At low temperature the softmax is almost a "winner takes all" choice; at high temperature it approaches equal probabilities, guessing at random. Researchers fitting choice data in psychology use exactly this form, with the temperature measuring how consistently a person picks the best option.

The loss is again the **cross-entropy**: $-\log p_{\text{correct}}$, the surprise at the right answer. And once more the chain rule simplifies beautifully: the derivative of the loss with respect to each score is $p_c - y_c$, where $y$ is the **one-hot** label (1 for the right class, 0 for the others). It is the same "prediction minus truth" you met in Tutorial 17.

**Example 11: cross-entropy for three classes, and its gradient checked by nudges.**

```python
import numpy as np

def softmax(s):
    e = np.exp(s - s.max())
    return e / e.sum()

def loss(s, correct):
    return -np.log(softmax(s)[correct])

scores = np.array([2.0, 1.0, 0.1])
for correct, name in enumerate(['cat', 'dog', 'bird']):
    print(f'true class {name:4}: loss {loss(scores, correct):.3f}')

correct = 1                                   # say the picture is a dog
onehot = np.eye(3)[correct]
h = 1e-6
numeric = [(loss(scores + h * np.eye(3)[c], correct) - loss(scores - h * np.eye(3)[c], correct)) / (2 * h)
           for c in range(3)]
print('p - y  :', (softmax(scores) - onehot).round(4))
print('nudges :', np.round(numeric, 4))
```

Output:

```text
true class cat : loss 0.417
true class dog : loss 1.417
true class bird: loss 2.317
p - y  : [ 0.659  -0.7576  0.0986]
nudges : [ 0.659  -0.7576  0.0986]
```

The network was most confident in *cat*, so it pays little if the picture really is a cat and a lot if it is a bird. The gradient says: lower the cat score (positive gradient), raise the dog score (negative gradient), lower the bird score a little.

## 8. Why sharing weights matters

An ordinary fully connected layer gives every hidden neuron its own weight for every pixel. A convolutional layer gives each filter only a handful of weights, and **shares** them across every position. This is a strong assumption, that a detector useful in one place is useful everywhere, and for pictures it is a good one: an edge is an edge wherever it appears.

**Example 12: counting weights for a digit picture.** The handwritten digits of the MNIST dataset (section 11) are 28 × 28 pixels. Compare 32 fully connected neurons with 32 convolutional filters of size 5 × 5 (each with a bias).

```python
import numpy as np

n_pixels = 28 * 28
dense = n_pixels * 32 + 32             # 32 neurons, each with a weight per pixel and a bias
conv = 5 * 5 * 32 + 32                 # 32 filters of 5 x 5, each with a bias
print('fully connected layer:', dense, 'numbers')
print('convolutional layer  :', conv, 'numbers')
print(f'ratio: {dense / conv:.0f} times fewer with shared filters')

# and the convolutional layer does not care how big the picture is
for side in [28, 100, 1000]:
    print(f'{side:4d} x {side:<4d} picture: dense {side * side * 32 + 32:>10,d}   conv {conv}')
```

Output:

```text
fully connected layer: 25120 numbers
convolutional layer  : 832 numbers
ratio: 30 times fewer with shared filters
  28 x 28   picture: dense     25,120   conv 832
 100 x 100  picture: dense    320,032   conv 832
1000 x 1000 picture: dense 32,000,032   conv 832
```

Fewer numbers to learn means less data needed and less overfitting. This, much more than speed, is why CNNs beat ordinary networks on pictures.

## 9. Filters can be learned

In the first part of the tutorial you used the Sobel filter, designed by hand by **Irwin Sobel** and **Gary Feldman** in 1968. For decades, computer vision was built on hand-designed filters like this. The CNN's great advance was to **learn** its filters by gradient descent, just like the weights of Tutorial 17. The gradient of the loss with respect to each kernel number is computed by backpropagation, and because each kernel number is used at every position, its gradient adds up the contributions of every position.

**Example 13: recovering a hidden filter from examples.** We make 30 random 10 × 10 pictures and their feature maps from a "secret" 3 × 3 kernel. Then we start from a kernel of zeros and nudge it downhill on the squared error between our feature maps and the secret ones. `sliding_window_view` (also used in the tutorial's fast convolution) lists every 3 × 3 window at once.

```python
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

rng = np.random.default_rng(0)
secret = np.array([[ 1.,  2.,  1.],
                   [ 0.,  0.,  0.],
                   [-1., -2., -1.]])
pictures = rng.normal(size=(30, 10, 10))
windows = sliding_window_view(pictures, (3, 3), axis=(1, 2))     # 30 x 8 x 8 windows of 3 x 3
targets = np.einsum('nijab,ab->nij', windows, secret)             # the secret feature maps

K = np.zeros((3, 3))
for step in range(201):
    maps = np.einsum('nijab,ab->nij', windows, K)                 # our feature maps
    err = maps - targets
    grad = np.einsum('nij,nijab->ab', err, windows) / err.size    # every position contributes
    K -= 0.5 * grad
    if step in (0, 1, 2, 5, 10, 200):
        print(f'step {step:3d}: mean squared error {np.mean(err ** 2):.4f}')
print('learned kernel:\n', K.round(2) + 0.0)   # + 0.0 tidies -0.0 into 0.0
```

Output:

```text
step   0: mean squared error 11.5663
step   1: mean squared error 3.0969
step   2: mean squared error 0.8362
step   5: mean squared error 0.0173
step  10: mean squared error 0.0000
step 200: mean squared error 0.0000
learned kernel:
 [[ 1.  2.  1.]
 [ 0.  0.  0.]
 [-1. -2. -1.]]
```

(`np.einsum` is a compact way to write "multiply matching positions and add up"; you do not need it for the course.) The error collapses within a few steps, and the learned kernel is the secret one. In a real CNN there is no secret target feature map, only the final cat/dog/bird answer, and backpropagation carries the error from that answer all the way back to the filters. The filters that emerge are whatever detectors make the classification easiest.

## 10. Layers on layers: from edges to objects

One convolutional layer finds edges. The power of a CNN comes from **stacking**: the second layer's filters slide over the first layer's feature maps, so they detect combinations of edges (corners, curves, small textures); the third layer detects combinations of those (an eye, a wheel), and so on. With colour pictures, or with many feature maps from the layer below, each filter is a small **stack** of kernels, one per input channel, and its response adds up all of them.

Each layer, especially each pooling layer, also widens the patch of the original picture that one unit "sees", its **receptive field**. This mirrors the visual pathway of the primate brain. Neurons in the primary visual cortex (V1) have small receptive fields and respond to edges; along the **ventral stream** (V2, V4 and the inferior temporal cortex) receptive fields grow larger and neurons respond to more complex shapes, until some neurons in the inferior temporal cortex respond to whole objects such as faces, over a large part of the visual field.

**Example 14: how much of the picture does one unit see?** Starting from one pixel, each 3 × 3 convolution (stride 1) widens the receptive field by 2 times the current spacing between neighbouring units, and each 2 × 2 pooling widens it by one spacing and then doubles the spacing. We follow three blocks of convolution, convolution, pooling.

```python
layers = ['conv3', 'conv3', 'pool2'] * 3
size, spacing = 1, 1          # receptive field width and distance between neighbouring units, in pixels
for name in layers:
    if name == 'conv3':
        size += 2 * spacing
    else:                     # 2 x 2 max pooling, stride 2
        size += spacing
        spacing *= 2
    print(f'after {name}: each unit sees {size:2d} x {size:<2d} pixels')
```

Output:

```text
after conv3: each unit sees  3 x 3  pixels
after conv3: each unit sees  5 x 5  pixels
after pool2: each unit sees  6 x 6  pixels
after conv3: each unit sees 10 x 10 pixels
after conv3: each unit sees 14 x 14 pixels
after pool2: each unit sees 16 x 16 pixels
after conv3: each unit sees 24 x 24 pixels
after conv3: each unit sees 32 x 32 pixels
after pool2: each unit sees 36 x 36 pixels
```

After three blocks a single unit sees a 36 × 36 patch, enough to cover a whole small object, even though no filter is larger than 3 × 3. Small detectors stacked deep, rather than large detectors, is the design both of modern CNNs and, it seems, of the visual cortex.


## 11. From the Neocognitron to AlexNet

In 1980 **Kunihiko Fukushima** turned Hubel and Wiesel's two cell types into a computer model, the **Neocognitron**: alternating layers of local feature detectors ("S-cells", after simple cells) and pooling units ("C-cells", after complex cells), stacked so that later layers respond to more complex shapes, with tolerance to shifts in position. The Neocognitron learned, but not with backpropagation.

That step came from **Yann LeCun** and colleagues at Bell Labs. In 1989 they trained a convolutional network with backpropagation to read handwritten ZIP codes for the US Postal Service. Their later network, **LeNet-5** (LeCun, Bottou, Bengio & Haffner, 1998), read handwritten digits, and versions of it were used to read bank cheques. The same group released **MNIST**, a dataset of 70,000 handwritten digits (60,000 for training and 10,000 for testing), each 28 × 28 pixels, which became the standard first test for image classifiers.

Still, through the 2000s most computer-vision systems used hand-designed features. Learned filters needed two things: lots of labelled pictures and fast hardware. The pictures came from **ImageNet**, a dataset of millions of labelled photographs organised by **Fei-Fei Li** and colleagues (Deng et al., 2009). Its yearly competition asked programs to sort about 1.2 million training photographs into 1,000 categories. The hardware came from graphics cards (GPUs), built for video games, which turned out to be very good at the many multiplications a CNN needs.

In 2012 **AlexNet**, a deep CNN by Alex Krizhevsky, Ilya Sutskever and Geoffrey Hinton, trained on two gaming GPUs, won the ImageNet competition with far fewer errors than any other entry. It used ReLUs (Tutorial 17) and a trick called **dropout**, which switches off random neurons during training to reduce overfitting. That result is usually taken as the start of the deep-learning era. LeNet-5 had about 60,000 weights; AlexNet had about 60 million. Later networks went much deeper: **ResNet** (He and colleagues, 2015) had 152 layers, made trainable by "skip connections" that let the error flow around layers. The CNN of the tutorial has about 2,500 weights, but the ingredients are the same.

## 12. Links to psychology and neuroscience

The influence has flowed in both directions.

- **Models of the visual cortex.** Before AlexNet, Maximilian Riesenhuber and Tomaso Poggio (1999) proposed HMAX, a model of object recognition in the brain built from alternating simple-cell and complex-cell layers, very much in Fukushima's spirit. After AlexNet, trained CNNs themselves became models of the brain: Yamins and colleagues (2014) showed that the inner layers of a CNN trained to recognise objects predict the responses of neurons in the monkey's ventral visual stream remarkably well, with early layers matching early visual areas and later layers matching later ones.
- **Efficient coding.** Why would the brain use oriented edge detectors at all? One answer is that edges are where the information is: within a flat region, neighbouring pixels are nearly identical, so describing a picture by its edges removes redundancy. You will meet this idea, **efficient coding**, again in Tutorial 22.
- **Different strategies.** Psychologists also compare CNNs with people, and find differences. Many standard CNNs rely more on **texture** than on **shape** (a cat-shaped outline filled with elephant skin is often called an elephant), while people rely more on shape (Geirhos and colleagues, 2019). And tiny changes to a picture, invisible to people, can make a CNN change its answer completely: these **adversarial examples** were described by Szegedy and colleagues (2014). A network can agree with people on the answer and still get there in a very different way.
- **Perceptual learning.** Training a CNN on many examples gradually tunes its filters to the features that matter for the task, much as practice tunes human observers, for example radiologists learning to spot a tumour in a scan.

## 13. Limitations

- **Data.** CNNs trained from scratch need many labelled pictures. In practice researchers often start from a network already trained on a large dataset and fine-tune it (**transfer learning**).
- **Interpretability.** You can look at the first-layer filters, as in the tutorial, but deeper filters respond to combinations of combinations, and explaining a particular decision is hard.
- **Shortcuts and bias.** A CNN learns whatever separates the classes in its training data, including accidents: a watermark that appears only on pictures of one class, or the type of scanner used in one hospital. If some groups of people are rare in the training pictures, the network can work worse for them, as has been found for some face-analysis systems.
- **Brittleness.** Performance can drop sharply on pictures that differ from the training pictures (different lighting, drawings instead of photographs), and adversarial examples show how fragile the decisions can be.

## 14. The tools

You build the CNN in **NumPy**: a convolution is a pair of loops over positions, with an element-by-element product and a sum at each position, and `sliding_window_view` lets you do all positions at once. In section 9 of the tutorial you use the same NumPy code, and `np.convolve`, for data analysis. In the optional section 8 you rebuild the CNN in **PyTorch**, whose `nn.Conv2d` and `nn.MaxPool2d` layers do the same arithmetic, much faster, and whose autograd computes the gradients. PyTorch stores a batch of pictures as an array with four axes, (pictures, channels, height, width), which is why the tutorial adds a channel axis of size 1 to its black-and-white drawings.

## 15. Convolution as a data-analysis tool

Long before neural networks, convolution was a standard tool for cleaning and exploring measurements. Any series of numbers, a time series, an EEG trace, the reaction times of an experiment, can be convolved with a small kernel: slide the kernel along, multiply and add. Section 9 of the tutorial does this with `np.convolve`. Three things are worth knowing about it.

**Example 15: the three modes of `np.convolve`.** A kernel of three weights of 1/3 is a three-point **moving average**. The `mode` decides what happens at the ends of the series:

```python
import numpy as np

signal = np.array([2., 4., 3., 8., 9., 7., 3., 2., 4.])
kernel = np.ones(3) / 3                        # a 3-point moving average
for mode in ['valid', 'same', 'full']:
    out = np.convolve(signal, kernel, mode=mode)
    print(f'{mode:5s} length {len(out):2d}:', out.round(2))
```

Output:

```text
valid length  7: [3.   5.   6.67 8.   6.33 4.   3.  ]
same  length  9: [2.   3.   5.   6.67 8.   6.33 4.   3.   2.  ]
full  length 11: [0.67 2.   3.   5.   6.67 8.   6.33 4.   3.   2.   1.33]
```

`'valid'` keeps only the positions where the whole kernel fits (the length shrinks by `len(kernel) - 1`, like the tutorial's `convolve`); `'same'` keeps the length of the series by letting the kernel hang over the ends, where the missing values count as zeros, so the first and last values are pulled toward 0; `'full'` keeps every position where the kernel touches the series at all. For analysis, `'valid'` is the honest choice, because it never invents values beyond the data.

**Example 16: `np.convolve` flips the kernel.** A true convolution reverses the kernel before sliding it (section 3). For a symmetric kernel, like the moving average, this changes nothing. For an asymmetric one it reverses the sign of the answer. `np.correlate` slides without flipping, like the tutorial's `convolve` and like deep-learning libraries:

```python
import numpy as np

steps = np.array([0., 0., 0., 1., 1., 1.])     # a step up
kernel = np.array([-1., 1.])                   # meant as: -1 x this value + 1 x the next value
print('np.convolve :', np.convolve(steps, kernel, mode='valid'))
print('np.correlate:', np.correlate(steps, kernel, mode='valid'))
print('np.convolve with the kernel flipped by hand:', np.convolve(steps, kernel[::-1], mode='valid'))
```

Output:

```text
np.convolve : [ 0.  0. -1.  0.  0.]
np.correlate: [0. 0. 1. 0. 0.]
np.convolve with the kernel flipped by hand: [0. 0. 1. 0. 0.]
```

So if you design a kernel as *"-1 times this value plus 1 times the next"*, use `np.correlate`, or flip the kernel with `[::-1]` before giving it to `np.convolve`.

**Example 17: finding a change point.** A kernel with a positive half and a negative half compares the mean of the next few values with the mean of the last few, the 1-D version of an edge detector. Here it finds the trial at which simulated reaction times suddenly slow down:

```python
import numpy as np

rng = np.random.default_rng(1)
rt = np.concatenate([rng.normal(450, 40, 60),     # 60 trials at about 450 ms
                     rng.normal(540, 40, 60)])    # then 60 trials at about 540 ms (tired?)
w = 10
step = np.concatenate([np.ones(w), -np.ones(w)]) / w   # after np.convolve's flip: next 10 minus last 10
change = np.convolve(rt, step, mode='valid')
first_trial_after = np.arange(len(change)) + w          # the first trial of the "next 10" window
k = np.argmax(change)
print(f'largest rise: {change[k]:.0f} ms, starting at trial {first_trial_after[k]}')
print('true change point: trial 60')
```

Output:

```text
largest rise: 85 ms, starting at trial 60
true change point: trial 60
```

The width of the windows is a trade-off: wider windows average out more noise, so small, lasting changes stand out, but they blur the exact moment of the change and miss short events. The kernel does not explain the change; it tells you where to look.

## Getting ready for the in-class exercise

**Reading a kernel.** Before you use a kernel, print it and look at where its negative and positive numbers are (sections 3 and 5). Where the image matches the pattern of positive numbers, the response is large and positive; where it matches the negative pattern, large and negative; on a flat region, a kernel whose numbers add up to 0 gives 0. A kernel whose numbers are all positive and add up to 1 computes a weighted **average** of the neighbourhood. NumPy helps you turn kernels: `K.T` swaps rows and columns, and `np.rot90(K)` rotates by 90 degrees. Try them on a kernel that is not the Sobel kernel, and notice that the two results are not the same:

```python
import numpy as np

K = np.array([[ 3,  2,  1],
              [ 0,  0,  0],
              [-1, -2, -3]])
print(K.T)
print(np.rot90(K))
print('sum of K:', K.sum())
```

Output:

```text
[[ 3  0 -1]
 [ 2  0 -2]
 [ 1  0 -3]]
[[ 1  0 -3]
 [ 2  0 -2]
 [ 3  0 -1]]
sum of K: 0
```

For a feature map with positive and negative values, a diverging colour map such as `cmap='RdBu_r'` shows the two signs in different colours.

**Element-by-element versus matrix product.** In a convolution, `patch * kernel` multiplies matching positions and `np.sum(...)` adds the products. This is not `patch @ kernel`, the matrix product, which gives a different result:

```python
import numpy as np

patch = np.array([[1, 2], [3, 4]])
k = np.array([[0, 1], [1, 0]])
print('patch * k:\n', patch * k, '\nsum:', np.sum(patch * k))
print('patch @ k:\n', patch @ k)
```

Output:

```text
patch * k:
 [[0 2]
 [3 0]] 
sum: 5
patch @ k:
 [[2 1]
 [4 3]]
```

**How big is the output?** A 3 × 3 window fits in a picture only where all nine of its pixels are inside. In a 6 × 6 picture the window's top-left corner can be in rows 0 to 3 and columns 0 to 3, so the output is 4 × 4 (Example 4). Work out the number of positions the same way for any picture and kernel size, make an array of zeros of that size, fill it in a double loop, and compare with a function you trust using `np.allclose(a, b)`, which prints `True` when two arrays agree up to tiny rounding differences.

**Summarising blocks with `axis`.** NumPy's `.max()` and `.mean()` accept `axis=`, which says which directions to summarise over. After the reshape trick of Example 9, axes 1 and 3 run *inside* each block. Here is the effect of `axis` on a small table of scores:

```python
import numpy as np

t = np.array([[1, 5, 2],
              [7, 0, 3]])
print('max of each column:', t.max(axis=0))
print('mean of each row  :', t.mean(axis=1))
print('max of everything :', t.max())
```

Output:

```text
max of each column: [7 5 3]
mean of each row  : [2.66666667 3.33333333]
max of everything : 7
```

When you compare two ways of summarising a block, think about a block where only one pixel is bright: what does each summary report?

**Comparing models fairly.** When you train networks of different sizes, compare each **test** accuracy (on pictures the network never saw) with **chance**, the accuracy of random guessing. A `for` loop that stores results in a dictionary keeps this tidy. Here, as a stand-in for training, random guesses are scored for problems with different numbers of classes, which shows what "chance" looks like:

```python
import numpy as np

rng = np.random.default_rng(1)
chance = {}
for n_classes in [2, 3, 10]:
    labels = rng.integers(0, n_classes, size=3000)
    guesses = rng.integers(0, n_classes, size=3000)
    chance[n_classes] = np.mean(guesses == labels)
for n, acc in chance.items():
    print(f'{n:2d} classes: guessing is right {acc:.2f} of the time (1/{n} = {1/n:.2f})')
```

Output:

```text
 2 classes: guessing is right 0.49 of the time (1/2 = 0.50)
 3 classes: guessing is right 0.33 of the time (1/3 = 0.33)
10 classes: guessing is right 0.10 of the time (1/10 = 0.10)
```

**Counting parameters.** A filter's weights do not depend on the size of the picture (Example 12). The fully connected layer is different: it needs one weight for every number in the flattened feature maps, for every output. When you count, write the shape of each array, multiply to get its size, and check with `.size`. As a different example, a filter bank of 5 filters of size 4 × 4 and a dense layer from a 6 × 6 × 5 stack to 2 outputs:

```python
import numpy as np

K = np.zeros((4, 4, 5)); kb = np.zeros(5)
W = np.zeros((6 * 6 * 5, 2)); b = np.zeros(2)
print('filters:', K.size + kb.size, ' dense:', W.size + b.size)
```

Output:

```text
filters: 85  dense: 362
```

A function can return two numbers at once (`return a, b`), and you unpack them with `x, y = f(...)`.

**Choosing some filters, and reading a confusion matrix.** A dictionary with only some of the entries of another can be written out by hand, `{'name': other['name'], ...}`. To find which category a classifier confuses with which, compute the confusion matrix (rows: true category, columns: prediction), set its diagonal, the correct answers, to 0 on a copy, and look for its largest number. `np.unravel_index` turns the position of the largest number in the flattened table into a (row, column) pair. Here with made-up mood labels for twelve people:

```python
import numpy as np
from sklearn.metrics import confusion_matrix

true = np.array([0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 2])     # made-up moods: 0 calm, 1 happy, 2 sad
said = np.array([0, 0, 2, 1, 1, 0, 1, 2, 0, 0, 2, 2])     # a model's guesses
cm = confusion_matrix(true, said)
print(cm)
mistakes = cm.copy()
np.fill_diagonal(mistakes, 0)                             # keep only the mistakes
row, col = np.unravel_index(mistakes.argmax(), mistakes.shape)
print('most common mistake: true', int(row), 'taken for', int(col), '-', mistakes.max(), 'times')
```

Output:

```text
[[2 0 1]
 [1 3 0]
 [2 0 3]]
most common mistake: true 2 taken for 0 - 2 times
```

`ConfusionMatrixDisplay(cm).plot(ax=ax, colorbar=False)` draws such a table as a coloured grid on an axis you made with `plt.subplots()`. When you compare feature sets, write down how many features each one has next to its test accuracy: fewer features that do almost as well can be worth it.

**Explaining in your own words (optional question).** Follow one picture through the network in order: pixels, filters, feature maps, pooling, the final scores and the softmax, and say in one plain sentence what each step adds.

## Key ideas

- Hubel and Wiesel found simple cells (oriented edge detectors with small receptive fields) and complex cells (the same detectors, tolerant to position); Kuffler found centre-surround cells in the retina.
- A convolution slides a small kernel over an image, multiplying element by element and summing; a kernel responds most to patches that look like it. Padding and stride set the size of the output.
- Convolution is equivariant to shifts; pooling adds tolerance to small shifts, like a complex cell.
- Softmax turns scores into probabilities, like Luce's choice rule; with cross-entropy, the gradient is again prediction minus truth.
- Shared filters need far fewer weights than fully connected layers, and they can be learned by gradient descent.
- Fukushima's Neocognitron (1980), LeCun's networks (1989, 1998), and ImageNet with GPUs (AlexNet, 2012) mark the road to modern CNNs, which are now also models of the visual cortex.
- CNNs need much data, can take shortcuts, and may solve a task differently from people.
- Convolution is also a general data-analysis tool: hand-made filters give compact features for a simple classifier, a kernel of equal weights is a moving average, and a kernel with a positive and a negative half detects changes; `np.convolve` flips the kernel, `np.correlate` does not.

## Further reading

- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press. Chapter 9 is about convolutional networks, including their links to neuroscience. https://www.deeplearningbook.org/
- Nielsen, M. (2015). *Neural Networks and Deep Learning*. Determination Press. Chapter 6 introduces convolutional networks on MNIST. http://neuralnetworksanddeeplearning.com/
- Hubel, D. H., & Wiesel, T. N. (1962). Receptive fields, binocular interaction and functional architecture in the cat's visual cortex. *Journal of Physiology*, 160, 106–154. https://doi.org/10.1113/jphysiol.1962.sp006837
- Fukushima, K. (1980). Neocognitron: a self-organizing neural network model for a mechanism of pattern recognition unaffected by shift in position. *Biological Cybernetics*, 36, 193–202.
- LeCun, Y., Bottou, L., Bengio, Y., & Haffner, P. (1998). Gradient-based learning applied to document recognition. *Proceedings of the IEEE*, 86, 2278–2324. https://doi.org/10.1109/5.726791
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *Advances in Neural Information Processing Systems* 25.
- Yamins, D. L. K., et al. (2014). Performance-optimized hierarchical models predict neural responses in higher visual cortex. *PNAS*, 111, 8619–8624. https://doi.org/10.1073/pnas.1403112111
- Luce, R. D. (1959). *Individual Choice Behavior: A Theoretical Analysis*. Wiley.
- NumPy documentation for `np.convolve`: https://numpy.org/doc/stable/reference/generated/numpy.convolve.html
- PyTorch documentation for `nn.Conv2d`: https://pytorch.org/docs/stable/generated/torch.nn.Conv2d.html
